"""Verify a release, replay synthetic observations through MCP, and export public evidence."""

import argparse
import asyncio
from collections import defaultdict
from datetime import timedelta
import hashlib
from importlib.metadata import PackageNotFoundError, version
import json
import os
from pathlib import Path
import re
import subprocess
import sys

from verify_receiver import decode


HERE = Path(__file__).resolve().parent
REPLAY_ROOT = HERE.parent
RELEASE_SHA256 = "efb8193d17dabeff22b8ef312668bfe5f8109dd8d84e87a082adba53a0d54d54"
SOURCE_COMMIT = "1feb74ed718a055c202f6ddc56cffb2217deb218"
ARCHIVE_NAME = "PIE_plugin_20261128_02.zip"


def load(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def save(path, data):
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def source_reference(path):
    return {"path": str(path.resolve()), "sha256": digest(path)}


def check(condition, message):
    if not condition:
        raise RuntimeError(message)


def public_paths(repo):
    tree = subprocess.check_output([
        "git", "-C", str(repo), "ls-tree", "-rz", SOURCE_COMMIT,
        "plugin/source", "plugin/verify_receiver.py", "plugin/verify_rebinding.py",
        "source/workspace", "certification/initial/colosseum",
    ])
    by_blob = defaultdict(list)
    for row in tree.split(b"\0"):
        if not row:
            continue
        object_id, path = row.split(b"\t", 1)
        _, kind, sha = object_id.decode("ascii").split()
        if kind == "blob":
            by_blob[sha].append(path.decode("utf-8"))
    return by_blob


def installed_manifest(root, repo):
    published_paths = public_paths(repo)
    manifest = []
    links = []
    for path in sorted(p for p in root.rglob("*") if p.is_file()):
        relative = path.relative_to(root).as_posix()
        size = path.stat().st_size
        raw_hash = hashlib.sha256()
        git_blob = hashlib.sha1(f"blob {size}\0".encode("ascii"))
        with path.open("rb") as file:
            for block in iter(lambda: file.read(1024 * 1024), b""):
                raw_hash.update(block)
                if size < 2 * 1024 * 1024:
                    git_blob.update(block)
        manifest.append({"path": relative, "bytes": size, "sha256": raw_hash.hexdigest()})
        sources = published_paths.get(git_blob.hexdigest()) if size < 2 * 1024 * 1024 else None
        if sources:
            curated = [source for source in sources if source.startswith("plugin/")]
            candidates = curated or sources
            same_name = [source for source in candidates if Path(source).name == path.name]
            links.append({"installed": relative, "public_paths": same_name or candidates,
                          "git_blob": git_blob.hexdigest()})
    return manifest, links


def packaged_trace(work):
    path = work / "rebinding/FULL_CHAIN_ACTUAL.json"
    actual = load(path)
    final = actual["actual_results"][-1]
    stages = final["stage_receipts"]
    check(actual["passed"] and actual["executed_step_count"] == 4,
          "Packaged comparison did not execute all four stages")
    check([item["stage"] for item in stages] == ["freeze", "transport", "comparator", "hessian"],
          "Packaged comparison returned an unexpected sequence")
    return {
        "actual_return_sha256": digest(path),
        "contract": actual["contract_identity"],
        "steps": [{"stage": item["stage"], "output_sha256": item["output_sha256"]} for item in stages],
        "binding_mode": final["binding_mode"],
        "hessian_verdict": final["hessian"]["verdict"],
        "scope": final["scope"],
    }


def make_sanitizer(paths):
    tokens = sorted(((str(path), label) for label, path in paths.items()),
                    key=lambda item: len(item[0]), reverse=True)
    secret_key = re.compile(r"(?:secret|token|password|credential|api.?key|authorization)", re.I)
    absolute = re.compile(r"(?<![a-z0-9+.-])[a-z]:[\\/]|(?:^|\s)/(?:Users|home|tmp|var|mnt)/|^\\\\", re.I)

    def sanitize(value):
        if isinstance(value, dict):
            return {key: "<REDACTED>" if secret_key.search(key) else sanitize(item)
                    for key, item in value.items()}
        if isinstance(value, list):
            return [sanitize(item) for item in value]
        if not isinstance(value, str):
            return value
        for path, label in tokens:
            for variant in (path, path.replace("\\", "/")):
                value = re.sub(re.escape(variant), lambda _: label, value, flags=re.I)
        if absolute.search(value):
            return "<HOST_PATH_REDACTED>"
        return value

    return sanitize


async def inspect_mcp(plugin, mcp, scratch, environment):
    from mcp import ClientSession, StdioServerParameters
    from mcp.client.stdio import stdio_client

    config = mcp["mcpServers"]["pie-host-runtime"]
    parameters = StdioServerParameters(
        command=config["command"], args=config["args"], cwd=str(plugin),
        env=environment,
    )
    fixture_path = scratch / "synthetic-fixture.json"
    fixture_path.write_bytes((REPLAY_ROOT / "fixture.json").read_bytes())
    fixture = load(fixture_path)
    axes = ["x1", "x2", "x3", "x4"]
    identity = [[int(i == j) for j in range(4)] for i in range(4)]

    async with stdio_client(parameters) as (read, write):
        async with ClientSession(read, write, read_timeout_seconds=timedelta(seconds=150)) as session:
            await session.initialize()

            async def tool(name, args):
                result = await session.call_tool(name, args)
                if result.isError:
                    raise RuntimeError(f"{name} returned {result.content}")
                return decode(result)

            status = await tool("pie_status", {})
            check(status["state"] == "READY", "The isolated release backend was not ready")
            tools = []
            page = await session.list_tools()
            tools.extend(item.name for item in page.tools)
            while page.nextCursor:
                page = await session.list_tools(cursor=page.nextCursor)
                tools.extend(item.name for item in page.tools)
            semantic = await tool("pie_tools", {"action": "describe", "identity": "SemanticPacketProposal"})

            traces = {}
            for name in ("original", "expanded"):
                visible = [0, 1, 2] if name == "original" else [0, 1, 2, 3]
                residue = [3] if name == "original" else [4]
                matrix = identity if name == "original" else identity + [[0, 0, 0, 0]]
                labels = axes if name == "original" else axes + ["empty_residue"]
                case_file = scratch / f"{name}-readout.json"
                save(case_file, {
                    "schema": "pie-readout-transport-case-v0.1",
                    "scope": {"domain": "synthetic quotient fixture", "basis": "x1 through x4", "units": "dimensionless"},
                    "sources": [source_reference(fixture_path)], "input_axes": axes,
                    "stages": [{"id": name, "input_axes": axes, "output_axes": labels, "matrix": matrix}],
                    "visible_rows": visible, "residue_rows": residue,
                    "states": [{"id": world, "values": fixture["worlds"][world]}
                               for world in ("expanded", "alternate")],
                })
                args = {"question": "ReadoutTransport", "scope": f"letta_disclosure_{name}",
                        "context": {"intake": {"schema_id": "pie.intake.readouttransport",
                                               "values": {"case_source": source_reference(case_file)}}}}
                prepared = await tool("pie_prepare_request", args)
                next_action = prepared["next_action"]
                check(next_action["tool"] == "pie_route_task", "Readout preparation did not produce a route")
                routed = await tool(next_action["tool"], next_action["arguments"])
                next_action = routed["next_action"]
                check(next_action["tool"] == "pie_execute_contract", "Readout route did not admit execution")
                next_action["arguments"]["context"]["execution_authorized"] = True
                receipt = await tool(next_action["tool"], next_action["arguments"])
                consequence = receipt["routed_action"]["actual_consequence"]
                check(consequence["passed"], f"{name} readout did not pass")
                returned = await session.call_tool("pie_return_result", {
                    "active_cell_identity": receipt["current_scope"]["active_cell_identity"],
                    "files_changed": [], "result": consequence, "unexpected_residue": [],
                    "completion_role": "CURRENT_OPERATION",
                })
                check(not returned.isError and (
                    (returned.structuredContent or {}).get("outcome") == "CLOSE_CURRENT"
                    or any(getattr(item, "text", "") == "CLOSE_CURRENT" for item in returned.content)
                ), f"{name} cell did not close")
                output = consequence["output"]
                traces[name] = {
                    "rank": output["visible_rank"], "pair": output["comparisons"][0],
                    "execution_witness_sha256": consequence["execution_witness"]["sha256"],
                }
            check(traces["original"]["rank"] == 3 and traces["original"]["pair"]["visible_equal"],
                  "Original readout should identify the two worlds")
            check(traces["expanded"]["rank"] == 4 and not traces["expanded"]["pair"]["visible_equal"],
                  "Expanded readout should distinguish the two worlds")
            operation = semantic["operation"]
            return {"registered_tools": sorted(set(tools)), "status": status,
                    "declared_semantic_operation": {
                        "identity": operation["identity"], "intake": operation["intake"]["description"],
                        "ancestry": operation.get("ancestry", []), "executed": False,
                    }, "synthetic_installed_readout": traces}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archive", type=Path, required=True)
    parser.add_argument("--serena", type=Path, required=True)
    parser.add_argument("--public-repo", type=Path, required=True)
    parser.add_argument("--work", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--use-existing-witness", action="store_true")
    args = parser.parse_args()
    archive, work, serena = args.archive.resolve(), args.work.resolve(), args.serena.resolve()
    output = args.output.resolve()
    check(digest(archive) == RELEASE_SHA256, f"Input differs from the pinned {ARCHIVE_NAME}")
    if not args.use_existing_witness:
        subprocess.run([sys.executable, str(HERE / "verify_receiver.py"), "--archive", str(archive),
                        "--work", str(work), "--serena", str(serena)], check=True)
    result = load(work / "RESULT.json")
    check(result["verdict"] == "PASS" and result["archive_sha256"] == RELEASE_SHA256,
          "Packaged verification did not pass for the pinned archive")

    root, = (work / "arbitrary installation with spaces").iterdir()
    plugin = root / "plugin"
    config, local = load(plugin / ".mcp.json"), load(plugin / "runtime.local.json")
    host = config["mcpServers"]["pie-host-runtime"]
    inherited = {key: value for key, value in os.environ.items()
                 if not key.upper().startswith(("PIE_", "PLUGIN_", "OPENAI_", "CODEX_", "ANTHROPIC_"))
                 and not re.search(r"(?:secret|token|password|credential|api.?key)", key, re.I)}
    environment = {**inherited, **host.get("env", {}), "PYTHONDONTWRITEBYTECODE": "1", "PYTHONUTF8": "1"}
    environment["PIE_BUNDLE_DIGEST"] = load(plugin / "BUNDLE_MANIFEST.json")["content_set_sha256"]
    launcher = plugin / "runtime/PIE_v1.0/PIE_v2.0/Fin/tools/run_pie_development_assistant_v0_1.py"
    run_root = Path(local["data_root"]) / "backend"
    port = next(value for key, value in host["env"].items() if key == "PIE_ASSISTANT_PORT")

    def service(action):
        return subprocess.run([sys.executable, str(launcher), action, "--port", str(port),
                               "--run-root", str(run_root)], cwd=plugin, env=environment,
                              capture_output=True, encoding="utf-8", check=True, timeout=220)

    try:
        service("start")
        live = asyncio.run(inspect_mcp(plugin, config, work, environment))
    finally:
        service("stop")
    sanitize = make_sanitizer({"<INSTALL>": root, "<WORK>": work, "<PYTHON>": Path(sys.executable),
                               "<SERENA>": serena, "<REVIEW_PACKET>": REPLAY_ROOT})
    manifest, mappings = installed_manifest(root, args.public_repo)
    output.mkdir(parents=True, exist_ok=False)
    save(output / "installed-files.json", {"release_archive_sha256": RELEASE_SHA256, "files": manifest})
    save(output / "public-source-mappings.json", {"source_commit": SOURCE_COMMIT, "byte_identical": mappings,
         "scope": "Git blobs under plugin/source, public witness scripts, source/workspace, and the original Colosseum directory. Unmapped files retain their installed hashes."})
    descriptors = {}
    for name in (".mcp.json", "runtime.local.json", "hooks/hooks.json", ".codex-plugin/plugin.json"):
        path = plugin / name
        if path.is_file():
            descriptors[name] = load(path)
    for name in ("OPENCODE_CONFIG_ADDITIONS.json", "hosts/opencode/opencode.binding.json"):
        path = root / name
        if path.is_file():
            descriptors[name] = load(path)
    workspace_file = Path(local["repository_root"]) / "WORKSPACE.json"
    if workspace_file.is_file():
        workspace = load(workspace_file)
        descriptors["generated_workspace_roots"] = {key: value for key, value in workspace.items()
                                                     if key in ("schema", "roots", "roles")}
    save(output / "installation-configuration.json", sanitize(descriptors))
    catalogue_path = plugin / "runtime/PIE_v1.0/PIE_v2.0/Fin/spec/tool_operations_v0_1.json"
    catalogue = load(catalogue_path)
    operations = catalogue.get("operations", [])
    save(output / "registered-components.json", sanitize({
        "live_native_mcp_tools": live["registered_tools"],
        "configured_mcp_servers": sorted(config["mcpServers"]),
        "installed_operation_catalogue": {"sha256": digest(catalogue_path),
                                          "identities": sorted(item["identity"] for item in operations)},
        "hook_declarations": descriptors.get("hooks/hooks.json", {}),
        "packaged_skills": sorted(path.relative_to(plugin).as_posix() for path in plugin.glob("skills/*/SKILL.md")),
        "desktop_host_global_registration": "not performed in isolated receiver witness",
    }))
    save(output / "representative-execution-trace.json", sanitize(packaged_trace(work)))
    dependencies = {}
    for package in ("mcp", "sympy", "z3-solver", "torch", "numpy", "transformers", "serena-agent"):
        try:
            dependencies[package] = version(package)
        except PackageNotFoundError:
            continue
    save(output / "runtime-evidence.json", sanitize({
        "packaged_witness": result, "live_status": live["status"],
        "observed_python": sys.version.split()[0], "observed_dependencies": dependencies,
        "quotient_controller_present_in_release": any(
            item["path"].endswith("/thought_gremlin/coding.py") for item in manifest
        ),
        "declared_semantic_operation": live["declared_semantic_operation"],
        "synthetic_installed_readout": live["synthetic_installed_readout"],
    }))
    print(f"Saved {len(manifest)} installed file hashes, {len(mappings)} source mappings, and live MCP evidence.")


if __name__ == "__main__":
    main()
