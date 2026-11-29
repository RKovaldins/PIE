"""Write the successor entry point from its completed, source-bound returns."""
from finalize_coverage import HERE,load

def main():
    r=load(HERE/'RESULT.json')
    if r['status']!='CERTIFICATION_RUN_COMPLETED':raise ValueError('Finish adjudication before writing the report')
    if not r['formal_target_accepted_all_three_kernels']:raise ValueError('Report requires actual three-kernel acceptance')
    text=fr'''# Certification successor

Ričards Kovaldins · 29 November 2026

The certification run is complete. The scoped formal target passed the original
Comparator through Lean paranoid, nanoda and the Lean default kernel. The whole
manuscript verdict is **{r['verdict']}**. The remaining source and implementation
bindings are enumerated in [RESULT.json](RESULT.json).

The original frozen experiment remains in `../whole_manuscript/`, including its
original failed target and unchanged software. This successor adds proofs and
bindings. It leaves the original candidate code and eight operational cases intact.

## What the kernels checked

[SuccessorTarget.lean](formal/SuccessorTarget.lean) states the submitted proposition.
[SuccessorDefs.lean](formal/SuccessorDefs.lean) supplies its additional component
statements. [SUCCESSOR_CHECKER_RESULT.json](SUCCESSOR_CHECKER_RESULT.json) binds
the actual challenge/solution exports, configurations, compiler sources and
three kernel returns. The original axiom whitelist is unchanged:
`propext`, `Classical.choice`, `Quot.sound`.

The target contains the original 31 clauses, including the four general torus
counts for positive dimension and even side length at least four. It also includes
signed producer metrics, changed induced laws, nonlinear Hessian transport,
cycle observation ranks, strict frame expansion, conditional recovery results,
and the following new bindings.

For T3, the probability model yields the covariance recurrence and its limit
under the original spectral-radius condition:

$$
\Sigma=A\Sigma A^T+N=\sum_{{j\ge0}}A^jN(A^T)^j,\qquad \rho(A)<1.
$$

The source translation includes finite second moments and state/noise
independence on general probability spaces, the diagonal mode formula
and the separate estimator covariance formula. See
[CovarianceDynamics.lean](formal/CovarianceDynamics.lean),
[Lyapunov.lean](formal/Lyapunov.lean) and
[StochasticModes.lean](formal/StochasticModes.lean).

For C25, the checked steps run from the frozen field's real-arithmetic equations
through successive Fréchet/Lie derivatives to the actual five-column observation
matrices. At the declared point, frozen drive gives rank four and timed drive
gives rank five, with

$$
\det\mathcal O=\frac{{29\gamma^4u_0^2}}{{28800}}.
$$

[NeuralJets.lean](formal/NeuralJets.lean) contains the derivative and matrix
identities. [NeuralClock.lean](formal/NeuralClock.lean) binds the known oscillator.
This differential model uses the exact real denotation of the source equations;
IEEE floating-point rounding remains outside that denotation.

For T12, one upstream reference fixes the null reading at every resolution:

$$
0_\delta=N_\delta(e_0),\qquad
c_{{\delta\leftarrow\varepsilon}}(0_\varepsilon)=0_\delta.
$$

Compatibility therefore carries the fine null fibre into the coarse null fibre.
[ResolutionReference.lean](formal/ResolutionReference.lean) also constructs the
centered additive readouts and proves that centering preserves every evidence
fibre. The updated theorem source and the original frozen source retain distinct
hashes in [THEOREM_12_REFERENCE_BINDING.json](THEOREM_12_REFERENCE_BINDING.json).

## Binding actual programs

The eight actual emitted programs retain their original source bytes. Their
rational payloads are checked against the frozen AST template and bound to
Lean certificates satisfying

$$
RA_a=\bar A_aR,\qquad q=\bar qR,\qquad R=KM.
$$

These certificates prove the emitted program's task trace for every finite
operation word and every source satisfying the actual observation packet
`Mx=b`. A separate checked span of query/operation words proves each emitted
frame's minimality among sufficient linear representations.

See [ACTUAL_PROGRAM_BINDINGS.json](ACTUAL_PROGRAM_BINDINGS.json),
[ACTUAL_MINIMALITY_BINDINGS.json](ACTUAL_MINIMALITY_BINDINGS.json),
[ActualPrograms.lean](formal/ActualPrograms.lean) and
[ActualMinimality.lean](formal/ActualMinimality.lean).

The universal refinement of the frozen Python/SymPy constructor remains open.
Python/Fraction execution and the translation adapter are declared trusted
boundaries. Output certificates establish
the particular emitted programs' stated properties. The implementation boundary
is explicit in [IMPLEMENTATION_BINDINGS.json](IMPLEMENTATION_BINDINGS.json).

## Operational certification

The unchanged original field produced:

| Contestant | Trials | Laws |
|---|---:|---:|
| Standalone emitted program | 3/8 | 3/10 |
| Singleton control | 0/8 | 0/10 |
| Complete existing constructor | 8/8 | 10/10 |

The additional independent field passed eight cases over 38 isolated worker
calls, using a separate exact-rational oracle. It includes dimensions one to
six, noncommuting laws, oblique measurements, a constant task and a proper quotient.

The final native Verify return retains separation, normalization, exact state,
law trial, recoverability exit and matched Hessians.
[VERIFICATION_RESULT.json](VERIFICATION_RESULT.json) gives its exact predicates,
target and dependency boundary. Its dependency status is
`{r['colosseum']['dependency_status']}` and its predicate verdict is
`{r['colosseum']['predicate_verdict']}`.

[CLAIM_COVERAGE.json](CLAIM_COVERAGE.json) retains all 49 claim records.
[SCOPED_COVERAGE_AUDIT.json](SCOPED_COVERAGE_AUDIT.json) audits the sixteen
previously scoped translations. Definitions, conditional theorems, observations,
hypotheses and design commitments keep their respective roles. Open source and
implementation bindings remain in the final verdict.

## Replication

From the publication checkout, after the existing dependency setup:

```powershell
python reproduce/successor.py hashes
python reproduce/successor.py trials
python reproduce/successor.py adversarial
python reproduce/successor.py ancestral
python reproduce/successor.py formal --lean-bin local_tooling/lean-4.36.0-windows/bin --mathlib-root local_tooling/mathlib-v4.36.0
```

Each command creates a fresh output directory. The formal command rebuilds the
local sources and runs the original Comparator on the original and successor
targets. Use Lean 4.36.0 and Mathlib commit
`fc4f59e577feb1a4956671bc04ac18aaaf8cd842`. The pinned Mathlib compiled cache or
its source build must include covariance, Gelfand's formula, matrix norms and
multivariate polynomial differentiation. All those dependencies belong to the
same pinned source revision.

The proof exports are stored as `.export.gz`. Decompression restores their exact
checked bytes; the manifest records the uncompressed SHA-256 for each export.
The original Windows no-sandbox invocation is retained. The original Linux
source-build isolation is a separate environment property.

`PUBLICATION_MANIFEST.json` binds copied file bytes. `RELOCATION.json` maps
historical evidence locators to this checkout. The runnable entry point resolves
the publication root and toolchain from current arguments, so replay does not
require the author's drive or username.
'''
    if (HERE/'BINDING_LEDGER.json').exists():
        ledger=load(HERE/'BINDING_LEDGER.json')
        text=text.replace('[SuccessorTarget.lean](formal/SuccessorTarget.lean)',
                          '[BindingTarget.lean](formal/BindingTarget.lean)')
        text=text.replace('[SUCCESSOR_CHECKER_RESULT.json](SUCCESSOR_CHECKER_RESULT.json)',
                          '[BINDING_CHECKER_RESULT.json](BINDING_CHECKER_RESULT.json)')
        insertion='''## T10 and C34 closure

The stronger target retains the entire preceding accepted target and adds the
actual conditional law-recovery theorem and the finite probe-isolation theorem.
[LawRecovery.lean](formal/LawRecovery.lean) keeps role traces, composition,
ordered provenance and residue links distinct. When those traces are sufficient
and sorting preserves them, a quotient decoder recovers the operative law class.
The same role inventory can support different compositions; a concrete
increment/double example proves that difference. All indistinguishable law
alternatives remain in the surviving fibre.

[LawExecution.lean](formal/LawExecution.lean) supplies the explicit composition
join: locally recovered role operations and a recovered ordered program imply
equal execution histories at every finite step, and hence recovery of the law
class. This proof derives history equality from the component semantics.
Its additional original three-kernel return is
[COMPOSITION_CHECKER_RESULT.json](COMPOSITION_CHECKER_RESULT.json).

[FiniteProbe.lean](formal/FiniteProbe.lean) constructs a finite separating
schedule from a finite target-distinct candidate family, even when the admitted
probe vocabulary is infinite. Its executable list recursion retains exactly
the candidates compatible with the actual returns and isolates the target
under the stated separation and joint-execution premises. The four-policy
table, injective joint reading and four execution outcomes are proved.

The original five controls passed again from an unchanged isolated script copy.
The existing gremlin selected and incorporated probes and emitted programs in
six further exact-rational fixture cases; their observed traces matched the
independent source calculations. PIE's native finite-fibre operation also
registered the same role inventory together with separating composition and
history coordinates. These are scoped execution witnesses in
[EVIDENCE.json](binding_closure_v0_1/EVIDENCE.json).

The preceding eleven raw entries are reconciled in
[BINDING_LEDGER.json](BINDING_LEDGER.json). Three unique obligations remain:
the complete C06 numerical-cascade translation, the particular T4 blinded
application's evidence, and universal refinement of the existing constructor.
The T2 adequacy relation is an application premise. Interpreter/adapter layers
are explicit trusted boundaries. The old T12 bucket did not identify another
failed inference and is retained as a scope note. Every prior entry has a
recorded disposition; the original ledger is preserved under
`binding_closure_v0_1/prior_ledger/`.

The native Colosseum result continues to describe the unchanged constructor and
the original operational predicates. The new formal extension has a separate
actual return from the original three-kernel Comparator.

'''
        text=text.replace('## Replication\n',insertion+'## Replication\n')
    if (HERE/'FINAL_CHECKER_RESULT.json').exists():
        text=text.replace('[BindingTarget.lean](formal/BindingTarget.lean)',
                          '[FinalTarget.lean](formal/FinalTarget.lean)')
        text=text.replace('[BINDING_CHECKER_RESULT.json](BINDING_CHECKER_RESULT.json)',
                          '[FINAL_CHECKER_RESULT.json](FINAL_CHECKER_RESULT.json)')
        text=text.replace('Three unique obligations remain:\nthe complete C06 numerical-cascade translation, the particular T4 blinded\napplication\'s evidence, and universal refinement of the existing constructor.',
                          'The first reconciliation identified three obligations. The current pass binds C06 and the fixed T4 application. Universal implementation refinement of the existing constructor remains open.')
        final_section='''## C06, T4 and the remaining implementation binding

[NumericalCascade.lean](formal/NumericalCascade.lean) formalizes the complete
declared algebraic cascade: rank counts, conjugate faces, retained/residual
normalization, fine-structure pullback, mass/force definitions and coherent
unit/compensating-scale transformations. Native ResearchDiscovery reran the
eleven original constructions and the inverse four-condition/deletion trials.
The source-bound native witness is
[C06_NATIVE_WITNESS.json](final_bindings_v0_1/C06_NATIVE_WITNESS.json).

The fixed Epoch-5 T4 application now has two isolated 16-item recovery processes,
committed before comparison, sixteen held-out replays, twenty-six registered
decoy/boundary separations, deletion controls, alpha-renaming transport and
withheld-channel noninterference. Unexported ancestry remains a raw ghost fibre.
The historically excluded null-operator-to-CORE ownership claim retains its
original scope. See [T4_EVIDENCE.json](final_bindings_v0_1/T4_EVIDENCE.json).

[ConstructorRefinement.lean](formal/ConstructorRefinement.lean) proves that the
increasing-subspace loop stops within the declared dimension bound, that its
equal-rank stop is the least task frame, and that the right-inverse construction
produces an idempotent projector. The existing all-word output and eight-program
minimality certificates remain in the full target.

The complete constructor's universal code/model correspondence has not been
proved. The actual SymPy row reduction, nullspace, solve and inverse calls, and
the complete Python admission/emission paths, still require their refinement
binding. They have not been added to the trusted base. Consequently the final
whole-manuscript verdict remains **NEEDS_BINDINGS**, with one canonical open
obligation, B03. Its exact source call graph and proof boundary are in
[CONSTRUCTOR_REFINEMENT.json](final_bindings_v0_1/CONSTRUCTOR_REFINEMENT.json).

The original eight operational cases and the independent eight-case field were
rerun. Their complete actual returns and the native Verify_2 comparison accompany
the final result. All ten operational predicates pass, and the matched-parent
Hessian difference is zero. The original frozen experiment is preserved byte for byte.

The `ancestral` replication command runs the original T4 recovery functions
against the included operative descendants in two isolated receiver processes.
The registered inputs, commitments, held-out results and decoys are retained in
`final_bindings_v0_1/`. C06's original producer, inputs and case definition are
copied under `final_bindings_v0_1/source_dependencies/C06/`; the native execution
witness records the complete ResearchDiscovery composition and its returns.

'''
        text=text.replace('## Replication\n',final_section+'## Replication\n')
    (HERE/'README.md').write_text(text,encoding='utf-8')
    (HERE/'REPRODUCE.md').write_text(text,encoding='utf-8')

if __name__=='__main__':main()
