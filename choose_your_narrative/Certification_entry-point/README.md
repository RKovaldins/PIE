# Certification: what question did the certificate answer?

**Can formal acceptance establish that a construction supports the undertaking for which it is used?** The experiment makes this an inspectable comparison. It applies the original Comparator, axiom policy and three checking kernels distributed with the public Riemann-hypothesis verification materials, then applies a fixed set of operational demands to executable constructions.

The comparison separates a proved proposition, the information a representation retains, and the capacity to reconstruct a suitable successor when conditions change. The author's own manuscript and software participate as experimental subjects.

The originating philosophical position is [*LLMs and the erosion of scientific discipline*](../../author_works/scientific_discipline/LLMs_and_the_erosion_of_scientific_discipline.md). Read it alongside [§17](../../manuscript_source/dichotomy_of_a_multifaceted_holonomy.tex#L1435-L1531) to follow the argument into this experiment.

Reading version: [Appendix E, starting on page 55](../../dichotomy_of_a_multifaceted_holonomy_v0_14.pdf#page=55).

## File chain

1. **Recover the actual propositions and procedure.** Read [Appendix E](../../manuscript_source/certification_appendix.tex). The initial continuation proposition is $E(A^nx)=\bar A^n(Ex)$. The declaration named `proofOfCognition` has that specified mathematical content. The singleton control has its own explicit challenge, using constant extraction. Each formal acceptance belongs to its submitted proposition.

2. **Inspect the original checking returns.** Open [the initial Comparator result](../../certification/initial/colosseum/ORIGINAL_COMPARATOR_RESULT.json) and [the singleton Comparator result](../../certification/initial/colosseum/VACUOUS_COMPARATOR_RESULT.json). For the broader translation, open [the preserved checker-run files](../../certification/whole_manuscript/original_checker_runs/run_001/). These retain configurations, exports and process diagnostics.

3. **Read what the operational undertaking demands.** Open [TRIAL_FIELD.json](../../certification/initial/colosseum/TRIAL_FIELD.json) and [AUTHORITY.json](../../certification/initial/colosseum/AUTHORITY.json). Eight trials require continuation, a changing readout, response to a law change, recovery after an exposing operation, informative probe selection, consequential incorporation of its return, withholding an unsupported query and response to changed initial measurements.

4. **Inspect how consequences are obtained.** Follow [candidate_worker.py](../../certification/initial/colosseum/candidate_worker.py) → [run_trials.py](../../certification/initial/colosseum/run_trials.py) → [judge_trials.py](../../certification/initial/colosseum/judge_trials.py). The runner calculates required trajectories from the source matrices using exact rational arithmetic. Actual returned observations must alter the appropriate successor. [TRIAL_VALIDITY.json](../../certification/whole_manuscript/TRIAL_VALIDITY.json) distinguishes an invalid apparatus attempt from the valid frozen-source execution.

5. **Read the verdict and its coverage together.** Open [RESULT.json](../../certification/whole_manuscript/RESULT.json) → [CLAIM_COVERAGE.json](../../certification/whole_manuscript/CLAIM_COVERAGE.json). The first reports the actual stopping outcome; the second identifies which manuscript claims were translated, left open, recorded as observations or retained as hypotheses and commitments.

6. **Repeat the measurement.** Read [the setup and replay commands](../../README.md#quick-replication-on-windows-x64), then [replay.py](../../reproduce/replay.py). The supplied export pairs can be rechecked separately from rebuilding their source translations. The deterministic trial replay uses the frozen implementation and writes fresh execution records.

## Stage names and their mechanisms

The outer verification path is [binding](../../source/workspace/PIE_v2.0/Fin/pie_runtime/verification_path.py#L287-L333) → [admission](../../source/workspace/PIE_v2.0/Fin/pie_runtime/verification_path.py#L350-L356) → [trial](../../source/workspace/PIE_v2.0/Fin/pie_runtime/verification_path.py#L359-L367) → [comparison](../../source/workspace/PIE_v2.0/Fin/pie_runtime/verification_path.py#L370-L460). Binding checks the requested target and current source identities. Admission establishes the contestant's source-bound faces. The trial realizes the five Colosseum stages below; comparison carries their actual results into matched charts, scoped predicates and located update demands.

| Colosseum stage | Mechanism in this realization | Recorded result |
|---|---|---|
| Separation | [`colosseum_translate_admit`](../../source/workspace/PIE_v2.0/Fin/pie_runtime/operation_adapters.py#L379-L462) checks authority and contestant source hashes. Faces with an unknown source, missing face-to-resident map, unreadable data or mismatched JSON data are quarantined. | `trial.stages.separation.quarantine` |
| Normalization | [The same admission function](../../source/workspace/PIE_v2.0/Fin/pie_runtime/operation_adapters.py#L403-L462) maps each admitted `source_face` through the authority's explicit `theory_zoo_bindings`, then retains the exact source data, JSON pointer and target resident ID. | `trial.stages.normalization.claims` |
| Exact-state construction | [`colosseum_trial`](../../source/workspace/PIE_v2.0/Fin/pie_runtime/operation_adapters.py#L465-L483) groups normalized evidence by required resident, records presence and claim count, and detects distinct data offered for the same seat. | `trial.stages.exact_state` |
| Law trial | [The trial's law loop](../../source/workspace/PIE_v2.0/Fin/pie_runtime/operation_adapters.py#L484-L504) selects the measured value through the authority's JSON pointer and applies [`_law_holds`](../../source/workspace/PIE_v2.0/Fin/pie_runtime/operation_adapters.py#L227-L239). The record retains actual and expected values, predicate, obligation and pass/fail. Presence-only checks have a separate scope. | `trial.stages.law_trial` |
| Recoverability exit | [The survivor and residue construction](../../source/workspace/PIE_v2.0/Fin/pie_runtime/operation_adapters.py#L506-L566) retains surviving claims and failed alternatives, identifies missing residents, open hyperedges and obligations lacking executable laws, and returns the corresponding recovery verdict. | `trial.stages.recoverability_exit`, `trial.survivor_registry`, `trial.killed_alternatives`, `trial.unresolved_debts` |

Here, exact-state construction assembles the evidence submitted for adjudication. The contestant's task-state reconstruction is implemented in [recovery_kernel.py](../../source/workspace/PIE_v2.0/Fin/pie_runtime/thought_gremlin/recovery_kernel.py) and [quotient_domain.py](../../source/workspace/PIE_v2.0/Fin/pie_runtime/thought_gremlin/quotient_domain.py). The [runner](../../certification/initial/colosseum/run_trials.py) obtains actual executions and calculates the reference trajectories before those measurements enter verification.

### Follow one consequence through the stages

In resident `R03_changed_induced_law`, an existing coefficient changes while the sufficient frame keeps its rank. The [standalone result](../../certification/initial/colosseum/FROZEN_VERIFICATION_RESULT.json) and [constructor result](../../certification/initial/colosseum/RECONSTRUCTING_VERIFICATION_RESULT.json) carry the full trace:

1. The [declared requirement](../../certification/initial/colosseum/TRIAL_FIELD.json) demands reconstruction of the changed induced maps. The [authority](../../certification/initial/colosseum/AUTHORITY.json) binds its executable law to `mismatch_count == 0`.
2. Source-bound execution measurements enter the normalized face and `trial.stages.exact_state.R03_changed_induced_law`.
3. The required trajectory is `3, 7, 31, 107, 359`. The standalone returns `3, 4, 18, 47, 119`: four mismatches. Its law fails; its resident is classified `DISTORTED`; the recoverability exit retains that open resident and the affected `H_continue_and_reconstruct` relation.
4. The constructor returns the required trajectory with zero mismatches. Its law passes and its resident is `MATCHED_AND_WITNESSED`.
5. [`verification_compare`](../../source/workspace/PIE_v2.0/Fin/pie_runtime/verification_path.py#L370-L460) connects an unmatched resident to its semantic hyperedge, obligations and incident authority relations in `update_demands`. Those located requirements can inform a subsequent authorized construction. The frozen experiment retains them at its stopping point.

The standalone's recorded recoverability exit is `RECOVERABILITY_OPEN`; the constructor's is `RECOVERABLE_NARROW_EQUIVALENCE`. Their full certificate dependency boundaries are recorded separately. The stage labels can therefore be followed through source, measured values, predicates and consequences.

## How to read the outcomes

| Experimental subject | Actual outcome | Consequence for the inquiry |
|---|---|---|
| Standalone emitted quotient program | Its continuation proposition is accepted; 3/8 operational trials pass | A certificate of the original relation leaves additional operational demands to be examined. |
| Singleton quotient control | Its own transport proposition is accepted; 0/8 operational trials pass | Transport through a constant extraction and recovery of a required nonconstant query are distinguishable requirements. |
| Complete already-existing constructor | 8/8 operational trials and 10/10 trial laws pass | Reconstructive capability is witnessed within the declared finite rational-linear field. The broader certificate retains its separate dependency boundary. |
| Discharged thirty-clause mathematical face | Accepted by all three kernels | The recorded clauses have passed the specified formal checking procedure. |
| Declared thirty-one-clause dossier | Rejected at the axiom audit because of `sorryAx` | One proof translation remains unfinished; the independent kernels were not reached for that target. |

The frozen whole-manuscript result is **`NOT_CERTIFIED_WITH_FORMALIZATION_GAPS`**. Eleven mathematical claim records remain unformalized, and another has a typed statement with an unfinished proof. Translated clauses also retain their explicit coverage limits.

The experiment stopped without repairing the candidate or weakening its requirements. Its result includes an unexpected success: the existing constructor passes every declared operational trial. The negative whole-manuscript verdict and that success concern different targets and remain visible together.

Formal acceptance and consequential capability therefore have separately inspectable evidence. The philosophical argument concerns what follows when a scientific accomplishment is evaluated through those different questions. [§17](../../manuscript_source/dichotomy_of_a_multifaceted_holonomy.tex#L1435-L1531) develops that argument; the files above let the reader examine its experimental realization.

[All routes](../README.md) · [Repository home](../../README.md)

## Successor certification

The [29 November successor](../../certification/successor/README.md) adds the completed mathematical target, actual-program minimality bindings and final native Verify return. Its [result](../../certification/successor/RESULT.json) separates the accepted formal target and passing scoped predicates from the remaining whole-manuscript bindings. The frozen experiment above remains available unchanged.
