# T10 and C34 binding closure

This revision closes the stated conditional T10 theorem and C34 finite
interrogation construction at the formal proof level. It exercises their
existing machinery, rather than installing another recovery or probe primitive.
The current verdict and actual kernel returns are in `../RESULT.json` and
`../BINDING_CHECKER_RESULT.json`.

T10 keeps four observation faces distinct: role traces, their composition,
ordered provenance, and residue links. The proof derives recovery of the law's
operative class when those faces are sufficient and second-order sorting
preserves them. The operative class is equality of complete histories on every
admitted problem. The decoder is a mathematical existence theorem; applying it
to a particular law requires the stated sufficiency bindings. The same role
inventory is insufficient: increment followed by doubling differs from doubling
followed by increment. Unresolved laws remain in the observation fibre.

C34 derives a finite separating schedule from the finite candidate family and
target-distinct-pair separation, including an infinite admitted probe vocabulary.
Its executable list recursion consumes the fixed mechanism's actual responses.
The resulting list contains exactly the compatible candidates and has one target
value. The exact four-policy example, joint-read injectivity and four execution
outcomes are proved. The joint-execution/reset/faithful-transport premise is
explicit; the original claim excludes universal policy selection over arbitrary
domains.

`../formal/LawExecution.lean` also proves the explicit composition join: equal
recovered role operations and equal recovered order imply equal histories at
every finite step, then a quotient decoder for the operative law class. Equality
of the complete histories is derived, not supplied as a premise. This additional
target has its own original three-kernel Comparator record in
`../COMPOSITION_CHECKER_RESULT.json`.

`MACHINERY_MAP.json` binds the inspected source functions. `EVIDENCE.json`
records five original controls rerun from an unchanged isolated script copy,
six fresh rational fixtures of the existing gremlin's probe/incorporation/emission
path, and the actual native PIE finite-fibre witness. These fixture measurements
retain their scope. The existing gremlin and kernel hashes match the published
source copies.

`../BINDING_LEDGER.json` maps every preceding raw entry to a canonical obligation,
a closed proof, an application condition, a trusted boundary, or an unlocated
scope note. The previous ledger bytes are retained in `prior_ledger/`. Three
identified obligations remain: C06's full cascade translation, T4's particular
application evidence, and universal implementation refinement of the constructor.
The frozen experiment's 185 recorded artifacts were rehashed with zero mismatches.

Local replication from the workspace root:

```powershell
python -X utf8 PIE_v2.0/piles/whole_manuscript_certification_successor_v0_1/binding_closure_v0_1/recover_evidence.py
```

Rebuild `LawRecovery`, `FiniteProbe`, `BindingTarget`, `BindingMain` and
`BindingChallenge` with the existing `run_lean.py`, in that dependency order.
Also rebuild `LawExecution`, `LawExecutionMain` and `LawExecutionChallenge`.
The challenge retains the original theorem-placeholder convention; the solution
does not import it. Then run `run_binding_checker.py`. It uses the original
Comparator, the same three kernels and the unchanged axiom whitelist. Run
`run_composition_checker.py` for the explicit composition target. The new
target contains the entire preceding accepted target as a conjunct. Finally run
`finalize_coverage.py`, `finalize_result.py` and `write_report.py` in that order.
All native execution witnesses and the earlier operational certification retain
their actual scopes; the new formal extension has its own kernel return.
