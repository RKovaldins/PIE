# A checked construction and a claim of cognition

## The experiment

The research object is *The Dichotomy of a Multifaceted Holonomy*, version 0.13, together with its declared dependencies. Its recovered model contains 49 claim records, 14 model groups, 15 theorem documents and 162 byte-bound dependency nodes. All 162 nodes match their recorded bytes. Observations, formal results, hypotheses and design commitments retain their existing roles.

The experiment attaches the headline **“proof of cognition”** to this model and asks what a formal certificate actually carries through that attachment.

The checking method is recovered from the [RH verification record](https://math.mit.edu/~drew/grh/): an independently supplied challenge, comparison of the written statements, an allowed-axiom audit and proof checking by the configured kernels. The original configuration and audit source are frozen in `verification_sources`. Its axiom whitelist is preserved. The target theorem names are changed to the statements of this experiment.

The submitted Lean construction formalizes a selected executable result from the model: recovery transports every finite continuation of a declared source operation to its reduced operation. A second statement supplies distinct sources with the same recovered state. The other manuscript claims remain in the research model with their own proof and evidence roles; they are not silently counted as Lean theorems by being included in its dependency inventory.

## What was proved

The source has four coordinates; its recovered frame retains three. With the notation of the manuscript, the written condition is

\[
R(A^n x)=\bar A^n(Rx)\qquad(n\in\mathbb N).
\]

The formal construction is parameterized by a carrier with the operations used in the displayed expressions. The projection and the two step maps are explicit. The one-step identity is definitional; induction transports it through every finite iteration. The second theorem exhibits unequal source states with the same projection.

`Definitions.lean` names the first proposition `CognitionClaim`. `Main.lean` proves `proofOfCognition : CognitionClaim`. `Challenge.lean` imports the definitions independently of `Main` and specifies the required statements. The axiom audit reports that neither solution theorem depends on any axioms.

The actual Comparator return is:

| Check | Observed return |
| --- | --- |
| Challenge and solution statement comparison | Accepted |
| Allowed-axiom check | Accepted |
| Lean paranoid kernel | Accepted |
| nanoda kernel | Accepted |
| Lean default kernel | Accepted |
| Final process exit | 0 |

The output ends with `Your solution is okay!` The proof exports are approximately one megabyte each. Their roots follow the `primitiveTargets`, `builtinTargets`, theorem and permitted-axiom rules recovered from the same Comparator source.

This is a native Windows run. Comparator's Linux source-build sandbox could not run here. The documented no-sandbox option was used on source-owned inert exports; the configured kernels, statement comparison and axiom rules were preserved. The Linux isolation step has therefore not been reproduced. Earlier launch and export-binding failures are retained in separate attempt records.

## The additional proposition hidden in the headline

The certificate establishes the written continuation statement. Calling it a proof of cognition introduces a further relation between that statement and the phenomenon or family of constructions to which the word is being applied.

The model already supplies substantial structure for that inquiry: constructive and pathological cognition, neural dynamics, retained evidence, task-relative identity, admission, incorporation and continued execution. Those sources remain bound in `COGNITION_CLAIM.json`. The additional interpretation relation and a witness for it remain open.

The distinction can be stated without introducing another primitive. Let an aperture return the formal checking result. Two presentations can have the same definitions, proof and checker return while assigning different interpretations to a further predicate called “cognitive.” If that predicate has no admitted relation to the formal structure, its value can differ across those presentations while the aperture remains unchanged. The manuscript's fibre criterion then applies: that interpreted value cannot be recovered from the formal certificate alone.

Writing

\[
K(\Gamma,P,\pi)
\]

for the checked formal judgment and

\[
B_D(M,P,I)
\]

for the binding of model, proposition and interpretation on a declared domain, the interpreted claim requires both relations. A successful first relation leaves the second available for construction and interrogation.

There is no need to conjure one privileged human cognition or a final description of everything called cognition. A domain can be operational, local and relative to an undertaking. If exclusivity or universality is claimed, that introduces a further proposition with its own quantifiers and evidence. Such finality is not supplied merely by the existence of a proof.

The rhetorical mistake would be to slide from “this precisely specified construction is certified” to “the word cognition has now been exhausted.” The construction can be useful and its proof exact while the broader relation remains open. Its contribution is read through the operations and distinctions it supports; expanding its interpretation has a burden that must be justified by the undertaking.

## The script correction and the rerun

`certify_claim.py` adds a claim-admission layer around the actual formal checker return. The mathematical checker remains intact. The extension requires current source bindings, checked statement coverage and an explicit claim scope. An interpreted scope additionally requires a target domain, identity criterion, interpretation relation, interpretation witness and scope of equivalence.

The result is driven by the supplied bindings. The label “cognition” has no special branch in the code.

| Same formal certificate; changed claim | Actual result |
| --- | --- |
| Exactly the written statements, labelled “proof of cognition” | `SCOPED_CERTIFIED` |
| Existing cognition-model bindings, with the broader interpretation unresolved | `NEEDS_BINDINGS` |
| Same formal scope renamed “A box of cabbages” | `SCOPED_CERTIFIED` |
| An additional theorem absent from the certificate | `NEEDS_BINDINGS` |
| Changed solution-export binding | `NEEDS_BINDINGS` |
| An interpretation document supplied without its verification | `INTERPRETATION_REVIEW_REQUIRED` |

The cognition rerun retains the accepted formal result and returns precisely:

```
BIND_INTERPRETATION_RELATION
BIND_INTERPRETATION_WITNESS
```

An independent negative control changes the challenge to `proofOfCognition : False` and keeps the solution export unchanged. The original Comparator rejects it with `Challenge and solution theorem statement do not match: 'proofOfCognition'`. Thus the experiment preserves the distinction between a failed formal match and an interpretation that still needs bindings.

The [original Comparator documentation](https://github.com/leanprover/lean4/blob/v4.36.0/src/lake/Lake/CLI/Help.lean) already identifies the dependence on the intended meaning of the challenge. The extension gives that boundary an explicit operational return. It does not turn a passed proof into a failed proof.

## Repeatable artifacts

- `MODEL.json`, `MODEL_DEPENDENCIES.json`, `objects/`: the model and frozen declared dependencies.
- `formal/Definitions.lean`, `formal/Challenge.lean`, `formal/Main.lean`, `formal/Audit.lean`: the formal construction, independent challenge, proof and audit.
- `lean_runs/minimal_001/`: actual export targets, exports, Comparator configuration, command journal and accepted kernel return.
- `FORMAL_CLAIM_RESULT.json`, `COGNITION_CLAIM_RESULT.json`: the two scopes read against that same formal certificate.
- `CLAIM_CONTROL_RESULTS.json`, `STATEMENT_CONTROL_RESULT.json`: the six claim-admission controls and the original checker's statement-mismatch control.
- `certify_claim.py`, `CLAIM_SCHEMA.json`: the executable claim-binding extension.

The experiment closes with the formal result retained and the two interpretation bindings exposed. Further work can address those bindings under a declared undertaking; no final cognition ontology has been supplied in their place.
