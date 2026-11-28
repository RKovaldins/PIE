# Software: from observations to a revisable executable

**How does a mathematical obstruction become a measurement request, then a changed program?** Follow the smallest generated artifact back to its constructor and out through the executor.

The [typeset software description starts on page 29](../../dichotomy_of_a_multifaceted_holonomy_v0_14.pdf#page=29). The chain below opens the executable sources directly.

## File chain

1. **The generated result.** Open [generated_quotient_display.py](../../manuscript_source/generated_quotient_display.py). It contains exact rational coordinates, a reduced transition matrix and the `reset`, `apply` and `read` interface. Calling `read('task')`, applying `move` and reading again produces the initial sequence $3,4,18$.

2. **The mathematical kernel.** Open [recovery_kernel.py](../../source/workspace/PIE_v2.0/Fin/pie_runtime/thought_gremlin/recovery_kernel.py). `construct_frame` derives the task-sufficient row space; `recover_coordinates` tests its recoverability from observations. [§6](../../manuscript_source/dichotomy_of_a_multifaceted_holonomy.tex#L565-L647) supplies the mathematical argument.

3. **The revisable task.** Open [quotient_domain.py](../../source/workspace/PIE_v2.0/Fin/pie_runtime/thought_gremlin/quotient_domain.py). Follow contract admission, candidate selection, observation incorporation and retained distinctions. Compare this with [the constructor listing](../../manuscript_source/quotient_constructor_source.py) and [the primary controller](../../manuscript_source/primary_controller_source.py).

4. **Execution and independently calculated answers.** Read [candidate_worker.py](../../certification/initial/colosseum/candidate_worker.py), [run_trials.py](../../certification/initial/colosseum/run_trials.py) and [judge_trials.py](../../certification/initial/colosseum/judge_trials.py), in that order. The worker runs the contestant; the runner calculates reference consequences; adjudication binds the measurements to declared requirements.

5. **The experiment's actual outcome.** Read [the certification explanation](../Certification_entry-point/README.md), then [RESULT.json](../../certification/whole_manuscript/RESULT.json). This identifies what the three contestants were asked to do and how their results differ.

6. **Replay it.** Follow [the repository's setup and replay commands](../../README.md#quick-replication-on-windows-x64), then inspect [replay.py](../../reproduce/replay.py). The `trials` command executes the copied deterministic experiment; each invocation writes a fresh result directory.

## The wider software setting

To use the current runtime, follow [Install PIE](../../plugin/README.md). The release includes receiver setup and a live relocation witness with independent installation, workspace and data roots.

[§15](../../manuscript_source/dichotomy_of_a_multifaceted_holonomy.tex#L1199-L1368) describes the runtime boundaries, coding host and restart handling. [SOFTWARE_DEPENDENCIES.json](../../dependencies/SOFTWARE_DEPENDENCIES.json) identifies the OpenCode source, PIE plugin reference archive, Serena and MCP-solver roles. The fixed replay uses the readable frozen implementation copies; the reference archives supply the wider implementation context.

After this chain, a useful independent experiment is to supply a different finite action/observation contract and inspect which frame, probe and successor it produces. The declared rational-linear carrier and available measurements determine the present constructor's operating domain.

[All routes](../README.md) · [Repository home](../../README.md)
