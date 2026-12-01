# PIE and Letta research pilot

This example tests whether a correction can change what a controller does next. It uses PIE's published rational-linear quotient example and a synthetic source with four coordinates. The original task uses three coordinates. A newly admitted action exposes the fourth, and the old generated program fails the expanded test. The controller incorporates the evaluator's counterexample, requests the other needed observations, and writes and validates a successor.

## Replay

With [uv](https://docs.astral.sh/uv/) installed, run this from this directory:

```text
uv run --script replay.py
```

The runner checks the source hashes, uses a disposable workspace, and compares its result with `expected-trace.json`. The fixture and grant are in `fixture.json`. No account, server credentials, or model invocation is required for this replay.

The original program has rank 3 and evaluates two `move` operations as `3, 4, 18`. In the expanded task, `expose` makes the fourth coordinate observable. The two synthetic worlds agree on the first three coordinates. Their actual returned counterexamples expose `5` and `8`, respectively. The controller produces distinct rank-4 programs with traces `3, 5, 8` and `3, 8, 14` for `expose, move`. Each successor passes independent exact-arithmetic checks over every action word through length three.

Each trace event includes the controller's recorded admitted actions and selected action, followed by the executor's observed consequence. In the expanded task, the last probe takes the observation rank from 3 to 4. The next selection writes the supported program, and the two worlds select different program hashes. This gives a concrete trace for testing how a persisted correction becomes consequential in a Letta integration.

## How to read the evidence

| Layer | Evidence |
| --- | --- |
| Manuscript construction | The finite quotient argument and the proposed semantic relational transport construction are mathematical claims with their stated assumptions. [Manuscript source](https://github.com/RKovaldins/PIE/blob/1feb74ed718a055c202f6ddc56cffb2217deb218/manuscript_source/dichotomy_of_a_multifaceted_holonomy.tex) |
| Frozen certification | Published cases R01 and R06 supply the matrices and source states. [Original trial field](https://github.com/RKovaldins/PIE/blob/1feb74ed718a055c202f6ddc56cffb2217deb218/certification/initial/colosseum/TRIAL_FIELD.json) |
| Published controller source | `source-manifest.json` binds each vendored file to commit `1feb74ed718a055c202f6ddc56cffb2217deb218`, its Git blob, and its SHA-256. `replay.py` supplies a local subprocess adapter in place of the OpenCode transport. Controller selection, admission, consequence absorption, and persistence use the vendored code. |
| Current packaged source | `release-witness/` starts from the published release archive and checks its SHA-256. The disclosure records byte-identical public source matches separately from the release inventory. |
| Installation-time assembly | The receiver witness creates an extraction, research field, and data root at different synthetic paths. The disclosure retains path-normalized generated configuration and separates host declarations from live MCP registration. |
| Actual runtime behavior | The release witness exercises a rebinding and a four-stage collision. The additional readout experiment compares the same two synthetic sources through the installed gateway. The offline controller replay above independently exercises effect absorption and program construction. |

## What maps to the proposed semantic transport?

| Proposed role | Concrete code in the replay |
| --- | --- |
| Retain the operative state | `CodingController.save` persists the current task, observations, refutations, contract, and recorded effects. |
| Determine admissible operations | `quotient_domain.candidates` derives available operations from the contract and observed coordinates. `CodingController.admit` checks the current binding. |
| Incorporate an actual consequence | `CodingController.finish` calls `quotient_domain.absorb`. An actual counterexample supplies a row and value, and the new state determines the next eligible operations. |

The correspondence is demonstrated for a declared rational-linear domain. Compiling free-form corrections into sound executable policies remains an open research problem. [Pinned semantic transport proposal](https://github.com/RKovaldins/PIE/blob/1feb74ed718a055c202f6ddc56cffb2217deb218/source/workspace/LLMs%20and%20cognition/LLM_semantic_relational_transport_repair.md)

The copied PIE source is MIT licensed. The replay's Python dependencies are pinned in its script metadata. Their upstream licenses are distributed with their packages.
