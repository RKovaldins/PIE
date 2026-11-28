# Multi-Faceted Holonomy
### the observed reservoir, its inferred generator, and the product of its cut

## Status

**CORRECTED SPEC — `QXQ` is the observed reservoir/world at `0`. `PiXPi` and
`I_X` are the two nonzero faces and may exchange `+1/-1` under observer
orientation. `I_X` is the multi-part product of a cut, not the cut itself.
`PiXPi` is an inferred, residue-bearing generator sufficient for the observation,
never an absolute generator or final truth. The cut is inferred from the relation
among the three seats.**

> A thing looking like one object does not make it one-faced. Observation may
> expose the generator, expose the interface product, or preserve enough of both
> that the cut which produced them can be inferred.

---

## 1. The triad has one fixed seat and two conjugate faces

| local sign | occupant | status |
|---|---|---|
| **0** | **`QXQ` — reservoir/world** | what is observed and forced upon; the common chart on which recovery is tested |
| **+1 or -1** | **`PiXPi` — inferred generator** | a generator sufficient to account for the observation, always inferred and always carrying residue |
| **-1 or +1** | **`I_X` — product of the cut** | the multi-faceted remainder produced by the cut: partitions, relations, interfaces, omissions, and debt |

The signs of the two nonzero faces are local coordinates, not identities. An
observer may orient `PiXPi` as `+1` and `I_X` as `-1`; another valid observer may
see the opposite. `QXQ = 0` is the shared observed reservoir against which those
two accounts are aligned.

The cut itself is not installed in one seat. It is inferred when the relation
between the observed world, the proposed generator, and the interface product is
recoverable. If only one face survives observation, the missing face and the cut
remain explicit residue.

## 2. Multi-faceted means the cut product is not a scalar

`I_X` may render as one object while containing several inseparable faces:

```
I_X(cut) = {
  selected partition,
  excluded partition,
  relations crossing the cut,
  lost or preserved causal paths,
  provenance,
  typed residue
}
```

Collapsing that packet to one reward, one class label, or one embedding before
recovery destroys the very distinctions needed to infer the cut. This is why
typed Factorio postconditions and model provenance must survive beside the scalar
training signal.

## 3. The holonomy

Start from one observed world `QXQ = 0`. Transport an account around its two
nonzero faces and return to the same world chart:

```
QXQ world (0)
  -> infer a sufficient PiXPi (one local sign)
  -> enact / expose the I_X cut-product (the conjugate sign)
  -> recover onto the same QXQ world chart
  -> measure the carried twist
```

The holonomy is the residue accumulated around that closed comparison:

```
Hol = recovered_return(QXQ) - QXQ, with every component compared through R
```

It is not lawful to subtract the two nonzero faces directly merely because they
share a tensor shape. First align them through the common observed world and the
declared recovery map `R`.

- `Hol = 0` forever: every exposed distinction has disappeared; passive or frozen.
- bounded, nonzero, recurrent `Hol`: the cut is carried and reopened; living oscillation.
- divergent `Hol`: the inferred generator cannot stably recover its own world; runaway.

## 4. The sign flip is perspectival, not ontological

Under a changed observer/projector,

```
Pi_(t+1) = U_t Pi_t U_t^-1
```

the local signs of `PiXPi` and `I_X` may swap. This does not turn the world into
the generator or make the generator absolute. It changes which nonzero face the
observer sees as forcing and which it sees as forced-from. The world/reservoir
remains the zero comparison chart.

Three partial observations must therefore remain distinguishable:

1. **Generator-only:** an observer sees an apparent rule but not the interface
   product that conditioned it.
2. **Interface-only:** an observer sees the structured residue but cannot yet
   recover a sufficient generator.
3. **Cut-inferred:** both faces and their relation to the same world survive, so
   a cut sufficient to generate the pair can be recovered.

The third is stronger. The first two must not be promoted to it by prose.

## 4a. Information runs opposite to action

The two nonzero faces are conjugate in **direction**, not only in sign. Action and
information traverse the triad in opposite senses through the same cut:

```
ACTION  (forward):    PiXPi  ->  I_X  ->  QXQ      the generator writes the world
INFO    (backward):   QXQ  ->  I_X  ->  PiXPi      the world corrects the generator
```

The sign flip of §4 *is* this reversal: reading `PiXPi` as `+1` reads the action
direction; reading it as `-1` reads the information direction. Same face, opposite
arrow. `QXQ = 0` is where the two directions meet and are compared.

- The recovery map `R` is the **information** direction — it carries world
  consequence back to align the prediction. "Compare through `R`" means compare
  along info, against the grain of action; `R` is the return path, not a metric on
  the action.
- The holonomy is the failure of `info ∘ action` to be the identity. If
  information exactly recovers what action wrote, `Hol = 0` (flat, dead). The tax
  is precisely the non-invertibility of the two directions.
- **Certifying one direction does not certify the other.** Recovering `G_0` from
  `G_F` (byte-identical parent, full selector agreement) certifies the
  *information* direction — the return path is exact. It says nothing about the
  *action* direction — whether `G_F` actually plays. Play is action-forward;
  recovery is info-backward; they are opposite and separately earned.

This is why the seam stays thin and reversible: a thin seam is a clean two-way
street — action down, information up. A dense merge fuses the directions and world
information can no longer be told from generator action; orientation is lost —
the merged potato.

## 5. Temporal pullback in Fin

The local role assignment can flip across time:

- Forward observation: the scratch PIE parent helps infer a `PiXPi` candidate;
  Factorio exposes the multi-part `I_X` produced when that candidate meets the
  world.
- Pullback observation: a Factorio failure becomes the visible forcing face;
  the parent is now what must absorb the residue and be re-instantiated through
  a removable continuation.

Neither orientation is globally privileged. They are comparable only because
both transactions retain the same world identity, pressure, candidate,
postcondition, provenance, and recovery route.

## 6. Recoverable model continuation

For the 617,600-parameter scratch proposer `G_0` and removable Factorio adapter
`A_F`:

```
G_F = G_0 + A_F
R_F(G_F) = G_0
R_F o i_F = id_G0
```

`G_0` is frozen. The adapter transports the observed Factorio candidate chart
through the parent in two conjugate orientations. Candidate scoring uses only
swap-invariant combinations of those faces. Deleting the adapter recovers the
byte-identical parent.

This is not a claim that either transport is globally `PiXPi` or globally `I_X`.
The labels are assigned only inside a particular pressure/candidate/world
receipt. The implementation verifies that swapping the two nonzero faces leaves
the score unchanged.

## 7. Functional constraint

Every learning transaction must retain:

- `QXQ`: exact before/after Factorio world charts;
- `PiXPi`: the proposed generator and its declared sufficiency domain;
- `I_X`: the complete cut product, not only its scalar reward;
- `R`: the map aligning prediction and world consequence;
- orientation: which local face was called `+1/-1`, explicitly non-global;
- holonomy/tax: the residual after the return;
- provenance and unresolved alternatives.

A thin, removable model/world seam is recoverable. A dense undifferentiated
parameter merge destroys the orientation, the cut product, and the route to the
parent—the merged potato.

## 8. The one line

**Multi-faceted holonomy is the residue obtained when an inferred generator and
the multi-part product of its cut are transported around one observed world and
recovered back onto that same world; `QXQ` is zero, `PiXPi/I_X` exchange local
signs, and the cut exists as a recoverable relation, not as a preassigned seat.**

QEC.
