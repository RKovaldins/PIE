# Published mathematical undertaking → executable consequence

This experiment binds the published quotient readout to an explicit typed
mathematical expression, invokes the existing PIE_math_code constructor and
independent scorer, and tests the resulting Python operation against exact
polynomial division on 243 polynomials.

The undertaking is the value at two of the remainder modulo z²(z−1). The
observations are f(0), f′(0), f(1). The generated operation recovers that quotient
answer while unresolved source coordinates remain available to change raw f(2).
Differentiation exposes an erased direction and prevents treating the old
observation class as sufficient for the expanded operation family.

`BINDINGS.json` identifies the public source revision, exact equation and variable
roles. `SPECIFICATION.json` is the actual typed mathematical input.
`generated_quotient.py` is the tool's generated code. `SCORER.json` is a portable
projection of its actual diagnostic return, with the original receipt digest.
`test_recovery_roundtrip.py` supplies independent consequences and counterexamples.

The equation transcription and role mapping are explicit bindings. Automatic
reconstruction of arbitrary prose intent remains NEEDS_BINDINGS. This preliminary
trial uses the tool's diagnostic-only exit; it requests no new Lean certificate,
changes no manuscript claim and edits none of the frozen certification experiment.

```sh
python -m pip install sympy==1.13.1
python -m unittest discover -s reproduce/polynomial_recovery_roundtrip -p 'test_*.py' -v
```
