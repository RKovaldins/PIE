# Constructor refinement: checked components and open source join

30 November 2026

**B03 remains open. This checkpoint does not certify universal correctness of the Python/SymPy constructor.** The existing whole-manuscript verdict remains `NEEDS_BINDINGS`.

The two new Lean modules compile with Lean 4.36.0 and the existing pinned Mathlib. The printed axiom dependencies are `propext`, `Classical.choice` and `Quot.sound`. The successful compiler returns bind the exact source hashes.

## Checked mathematics

[`SymPyRowSemantics.lean`](../formal/SymPyRowSemantics.lean) proves, for arbitrary fields and row families:

- Invertible row scaling, row permutation and nonzero-pivot cross-cancellation preserve row span.
- Every finite program of these row operations preserves row span and its homogeneous equations.
- The fraction-free common-denominator update becomes the ordinary Gauss–Jordan update when normalized by its nonzero denominator.

[`SymPyAffineSemantics.lean`](../formal/SymPyAffineSemantics.lean) proves the formulas used by `gauss_jordan_solve` with free variables set to zero and by `nullspace`. Its explicit premise is that the supplied reduced matrix has an identity pivot block. Under that premise, the constructed representative solves the system, the constructed directions span its homogeneous freedom, and a query is identifiable exactly when it vanishes on every such direction. A nonzero direction reading gives two sources with identical old observations and different query values.

These are general component theorems. **The premise about the reduced matrix is not a proof that native SymPy always produces that matrix.** Likewise, a theorem about a row-operation program does not establish that the native implementation always realizes such a program.

## Actual source bindings

[`SOURCE_INDEX.json`](SOURCE_INDEX.json) binds 34 selected function/module entries: the existing three PIE constructor/domain/affine sources and the selected rational arithmetic and dispatch functions in eight SymPy 1.13.1 source files. Original file bytes are copied under `sources/`. Function AST hashes and source line locations are recorded. This is a selected source index, not a claim of exhaustive transitive program coverage.

The rational dispatcher can select sparse Gauss–Jordan elimination, sparse fraction-free elimination, and row-wise denominator clearing. Native rank computation also uses the separate `_row_reduce_list` path and small-matrix cases. Inversion uses augmented-system reduction. The source inventory preserves these alternatives.

## Remaining proof

The universal source theorem still has to establish:

1. Native sparse pivot maps, reduced/unreduced partitions and column caches preserve their invariants, including each zero-pivot and denominator branch. The returned pivot data and row maps must satisfy the mathematical reduction premises.
2. Native rank, augmented solve, inverse and nullspace calls satisfy their full interfaces on every admitted rational input, including consistency, refusal and free-coordinate handling.
3. The actual Python admission, observation incorporation and emitted-source construction implement the formal execution model for every admitted input. A faithful source-semantics relation must cover the relevant calls and control flow.

The existing external AST adapter checks emitted program templates and payloads. It has not been turned into an assumed correctness contract for the whole constructor or for SymPy. The trusted boundaries and original claims are retained.

The 185-artifact frozen experiment is unchanged. The constructor implementation is unchanged. The existing original Comparator and Colosseum results remain attached to their original targets; no new whole-constructor certification is asserted here.
