# /// script
# requires-python = ">=3.12"
# dependencies = ["sympy==1.13.1", "mpmath==1.3.0"]
# ///
"""Replay the published quotient case with the unchanged PIE controller."""

import copy
from hashlib import file_digest, sha256
import json
from pathlib import Path
import runpy
import subprocess
import sys
from tempfile import TemporaryDirectory


ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "vendor/PIE_v2.0/Fin"))
from pie_runtime.thought_gremlin.coding import CodingController  # noqa: E402
from pie_runtime.thought_gremlin.opencode import confined  # noqa: E402


def load_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def bind(path):
    with path.open("rb") as stream:
        return {"path": str(path.resolve()), "sha256": file_digest(stream, "sha256").hexdigest()}


class SubprocessExecutor:
    """The offline transport adapter for PIE's executor methods."""

    def __init__(self, directory):
        self.directory = directory
        self.jobs = {}

    def write(self, relative, content):
        path = confined(self.directory, relative)
        with path.open("xb") as stream:
            stream.write(content)
        return {"bytes": len(content), "sha256": sha256(content).hexdigest()}

    def read(self, relative):
        return confined(self.directory, relative).read_bytes()

    def launch(self, argv, operation_id, *, timeout):
        run = subprocess.run(argv, cwd=self.directory, capture_output=True,
                             encoding="utf-8", timeout=timeout / 1000, check=False)
        if run.returncode not in (0, 1) or run.stderr:
            raise RuntimeError(f"Executor returned {run.returncode}: {run.stderr}")
        job = {"id": operation_id, "metadata": {"pie_operation": operation_id},
               "status": "completed", "exit": run.returncode}
        self.jobs[operation_id] = (job, {"truncated": False, "output": run.stdout})
        return job

    def job(self, job_id):
        return self.jobs[job_id][0]

    def output(self, job_id):
        return self.jobs[job_id][1]


def action_readout(action):
    result = {"kind": action["kind"]}
    if "row" in action:
        result["row"] = action["row"]
    if "hypothesis" in action:
        result["program_sha256"] = action["hypothesis"]["id"]
    return result


def advance_until_complete(controller, task_id):
    task = controller.data["tasks"][task_id]
    events = []
    while task["status"] == "running":
        returned = controller.step([0.0])
        if returned is None:
            raise RuntimeError("The synchronous executor failed to return an event")
        if returned["kind"] == "coding_dispatched":
            continue
        if returned["kind"] != "actual_return":
            raise RuntimeError(returned)
        decision = next(event["choice"] for event in reversed(controller.data["recent"])
                        if event["kind"] == "operation_selected" and event["task"] == task_id)
        result = returned["result"]
        value = result.get("value", {})
        events.append({
            "operation": returned["operation"],
            "admitted_actions": [action_readout(action) for action in decision["admitted"]],
            "selected_action": action_readout(decision["selected"]),
            "outcome": returned["outcome"],
            "observation_rank": [returned["before"]["rank"], returned["after"]["rank"]],
            **{name: value[name] for name in ("row", "value", "counterexample", "scope") if name in value},
        })
    if task["status"] != "completed":
        raise RuntimeError({"status": task["status"], "fault": task["fault"]})
    return events


def trace_solution(task_directory, solution, word):
    path = confined(task_directory, solution["path"])
    if bind(path)["sha256"] != solution["id"]:
        raise RuntimeError("Generated successor binding changed")
    program = runpy.run_path(str(path))
    program["reset"]()
    trace = [str(program["read"]("task"))]
    for action in word:
        program["apply"](action)
        trace.append(str(program["read"]("task")))
    return {"program_sha256": solution["id"], "frame_rank": solution["frame"]["rank"],
            "readouts": trace, "validation": solution["scope"]}


def run_world(root, fixture, epoch):
    task_dir = root / "PIE_v2.0/workspaces/relational_construction_v0_5/task"
    task_dir.mkdir(parents=True)
    world = task_dir / "world.json"
    world.write_text(json.dumps(fixture), encoding="utf-8")
    executor_binding = task_dir / "executor.json"
    executor_binding.write_text(json.dumps({"transport": "local subprocess", "fixture": bind(world)}), encoding="utf-8")
    evaluator = bind(ROOT / "synthetic_world.py")
    grant = {
        **fixture["grant_policy"], "grant_id": "synthetic-original",
        "epoch": "original", "execution_authorized": True,
        "directory": str(task_dir), "python": bind(Path(sys.executable)),
        "evaluator": evaluator, "executor_binding": bind(executor_binding),
    }
    state = root / "controller"
    controller = CodingController(state, root)
    try:
        task_id = controller.start(grant)
        controller.clients[task_id] = SubprocessExecutor(task_dir)
        original_events = advance_until_complete(controller, task_id)
        original = trace_solution(task_dir, controller.data["tasks"][task_id]["solution"], ["move", "move"])
    finally:
        controller.close()

    controller = CodingController(state, root)
    try:
        controller.perturb({"task_id": task_id, "execution_authorized": True,
                            "grant_id": "synthetic-" + epoch, "epoch": epoch, "evaluator": evaluator})
        controller.clients[task_id] = SubprocessExecutor(task_dir)
        events = advance_until_complete(controller, task_id)
        solution = controller.data["tasks"][task_id]["solution"]
        successor = trace_solution(task_dir, solution, fixture["comparison_word"])
        observations = controller.data["tasks"][task_id]["observations"]
        signature = [{"row": item["row"], "value": item["value"]} for item in observations]
        return {"original": original, "original_events": original_events,
                "successor": successor, "events": events, "observations": signature}
    finally:
        controller.close()


def main():
    manifest = load_json(ROOT / "source-manifest.json")
    for relative, expected in manifest["files"].items():
        if bind(ROOT / relative)["sha256"] != expected["sha256"]:
            raise RuntimeError(f"Pinned source changed: {relative}")
    fixture = load_json(ROOT / "fixture.json")
    with TemporaryDirectory(prefix="pie-letta-replay-") as temporary:
        root = Path(temporary)
        worlds = {name: run_world(root / name, copy.deepcopy(fixture), name)
                  for name in ("expanded", "alternate")}
    left, right = worlds.values()
    assert left["original"] == right["original"]
    assert left["original"]["frame_rank"] == 3
    assert left["successor"]["frame_rank"] == right["successor"]["frame_rank"] == 4
    assert left["successor"]["program_sha256"] != right["successor"]["program_sha256"]
    assert [left["successor"]["readouts"], right["successor"]["readouts"]] == [["3", "5", "8"], ["3", "8", "14"]]
    for report in worlds.values():
        events = report["events"]
        operations = [event["operation"] for event in events]
        assert operations == ["describe", "challenge_parent", "probe", "probe", "probe",
                              "write", "read", "compile", "validate"]
        assert all(action["kind"] == "probe" for action in events[4]["admitted_actions"])
        assert events[4]["observation_rank"] == [3, 4]
        assert events[5]["selected_action"]["program_sha256"] == report["successor"]["program_sha256"]
    trace = {"scope": "offline published PIE controller with synthetic subprocess executor",
             "source_commit": manifest["source_commit"], "comparison_word": fixture["comparison_word"],
             "worlds": worlds}
    expected = ROOT / "expected-trace.json"
    if expected.is_file() and trace != load_json(expected):
        raise RuntimeError("The replay did not reproduce the expected trace")
    print(json.dumps(trace, indent=2))


if __name__ == "__main__":
    main()
