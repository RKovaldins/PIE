# TRANSLATION_CORRECTION_LEDGER_v0_1

Over-burdened English tokens used as executable labels in PIE, each with its
seated equation and its primitive Latin instantiation.

These are not comments. In this repo the label is the binding — `ACTION_CLASS`
keys, `INLINE_EXECUTORS` keys, executor function names — so a token that
quotients its faces quotients the operation that dispatches on it.

Read by `Vertere`:

```
T(w) = ( rho(w), tau(w) )

rho in {valere, equivalentia, esse}      relation, in the lexeme
tau in {+1, 0, -1}                       position, in the morphology

  +1  the thing that forces      Pi X Pi
   0  can be no other way        I_X
  -1  the thing forced upon      Q X Q
```

Latin carries both coordinates. English carries `rho` and drops `tau`.

---

## Seated

### 1. forced → *valere*

```
tau(Pi X Pi) = +1    tau(I_X) = 0    tau(Q X Q) = -1
```

| face | tau | Latin |
|---|---|---|
| the thing that forces | +1 | *cogens* |
| can be no other way | 0 | *necesse* |
| the thing forced upon | -1 | *coactum* |

*valere* — to have force, to be worth. One English participle for all three.

### 2. equal → *equi* + *valentia*

```
Eq_alpha  ∧  ¬Sep_alpha  ⟹  ¬Promote_id
```

`equivalent` decomposes to **equally forced** — same root as entry 1. English
hears "the same", which is the identity face, not the force face.

| face | Latin |
|---|---|
| of equal force with | *aequivalens* |
| the same one as | *idem* |
| level with, even | *aequum* |

### 3. is → OPEN

```
esse    holds
N(e) = 0  =/=>  e = 0
```

*esse* takes no patient. Its `tau = -1` face reads zero, and a zero reading is
not an absence, so the slot is a null face and not a gap. Writing a value into it
would be identity promotion from comparator equivalence.

| face | tau | Latin |
|---|---|---|
| that which holds | +1 | *ens* |
| the holding | 0 | *est* |
| — | -1 | **null face, carried open** |

---

## Derived

### 4. class

```
S: D → D/~                      equivalence class
ACTION_CLASS[primary]           obstruction class
PrimitiveIsRoleNotObjectClass   object class — forbidden as a promotion target
```

*genus* (class by descent) · *species* (class by form) · *classis* (class by assignment)

### 5. promote

```
BLOCKED ≺ OBSERVE_ONLY ≺ PROPOSAL_ONLY ≺ SHADOW_COMPARE ≺ RECEIPTED_CANDIDATE
Eq_alpha ∧ ¬Sep_alpha ⟹ ¬Promote_id
```

Two opposite valences under one token: lawful stage advance, and the illegal
collapse. *provehere* (carry forward) · *aequare* (make equal — the defect)

### 6. state

```
State(m_k) ∈ {SEATED, CARRIED_UNSEATED_DESCENDANT}
tau ∈ {+1, 0, -1}
K_n^frozen → R_n → K_{n+1}
```

*status* (standing) · *situs* (position on the triad) · *constitutio* (the system's constitution)

### 7. face

```
N_parent_face(F) = 4 - tau(F) → 3, 4, 5
Render_face,  Face_cat
```

*facies* (aspect) · *latus* (side of a solid) · *frons* (surface presented)

### 8. read

```
Read_Y(E) = Pi_Y(E) / ~_Y
```

*legere* (the act) · *lectio* (the rule of reading) · *lectum* (what was read)

### 9. close

```
Close_one
F = RuntimeClosure(O_ring; I)
closure: OPEN_CARRIED | ACCEPTED_WITH_RESIDUE | ACCEPTED
```

*claudere* (shut) · *clausura* (the closing) · *clausula* (the concluding verdict)

### 10. carry

```
Carry_iter(r) = 1 iff r changes the next legal operation
Transport_nonerase
rho ≠ 0 ⟹ carry, never refuse
```

*ferre* (bear) · *portare* (transport without erasing) · *debere* (owe)

### 11. recover

```
R: D/~ → [A]
InternalReconstruction([G]) ⟹ SufficientRecovery(D(G))
Delta Recov ≥ 0
```

*recuperare* (get back) · *restituere* (restore to standing) · *recolligere* (gather again)

### 12. force

```
force: 0.995        numeric field on a proposition
valere              the relation
```

*vis* (force as quantity) · *valere* (to have force) · *cogere* (to compel)

The numeric field and the relation share no root. Reading one as the other is
the score-for-state conflation.

### 13. open

```
OPEN_CARRIED,  rho_open,  gate open
NullAperture_A
```

*aperire* (the act) · *apertus* (opened) · *patens* (standing open)

`aperture` is already this word. The system named it in Latin and kept using the
English elsewhere.

### 14. seat

```
SEATED
"Seat the exact missing role before continuing the route."
```

*sedere* (to sit) · *sedes* (the seat) · *collocare* (to place)

### 15. route

```
PrimitiveRecoveryPath
ACTION_CLASS_SURFACE_ROUTE[action_class] = (mode, verb)
```

*via* (the way) · *iter* (the going) · *ratio* (the method)

### 16. witness

```
WITNESS_PROBES,  witness_family
SeatableResult_Y(E) = 1 iff Indep(E) = 1 and Recurs_Y(E) = 1
```

*testis* (the one witnessing) · *testimonium* (the evidence) · *testari* (to bear witness)

### 17. owner

```
operator_owner,  runtime_owner
O in A_adm, or it is an orphan
```

*dominus* (master) · *auctor* (originator) · *possessor* (holder)

### 18. parent

```
Parent(m_k) = F
frozen_parent
N_parent_face(I_X) = 4
```

*parens* (progenitor) · *auctor* (the authorizing one) · *origo* (origin)

### 19. key

```
K* = argmin{ |K| : rho(K) = 0 }
ACTION_CLASS[primary]        dispatch key
key_size
```

*clavis* (what opens) · *index* (what points) · *summa* (the minimal total)

### 20. cut

```
P_local_cut
StrongerCutDemotesWeakerPrimitive
"cut-shaped holes"
```

*secare* (to cut) · *sectio* (the cut made) · *caesura* (the gap left)

A cut-shaped hole is a *caesura*.

### 21. derive / generate

```
Derive(P|_{Y=separator})
GeneratePrimitiveFamilyForRole(Y_10)
```

*derivare* — to lead off from a source; presupposes the parent.
*generare* — to beget; brings the child into being.

Already distinct in Latin, already distinct in the tools, collapsed only in English.

### 22. primitive

```
P = R|_primitive
P_Y in Im(P) subseteq Im(R)
PrimitiveIsRoleNotObjectClass
```

*primus* (first in order) · *primitivus* (first-formed) · *principium* (the source)

### 23. pressure

```
I = legality pressure / admissibility pressure
next_legality_pressure
external_pressure
```

*vis* (applied force) · *necessitas* (the compelling) · *onus* (the burden borne)

### 24. residue

```
rho,  residue_packet,  carried_residue
rho ≠ 0 ⟹ carry, never refuse
```

*residuum* (what remains) · *reliquum* (what is left over) · *debitum* (what is owed)

### 25. failure

```
FailureReintegrate(rho) = typed obstruction → next lawful pressure
failure_kind ∈ {wrong_face, zero_illusion, label_collapse}
```

*deficere* (to fall short) · *defectus* (the deficiency) · **indicium** (the sign that shows what next)

PIE's failure is *indicium*, not *culpa*. The English word carries fault; the
operation carries direction.

### 26. ancestor

```
ancestry_parent
m_k ≺ F
GeneratePrimitiveFamilyForRole(Y_10)     the missing-ancestor role
```

*maior* (the elder) · *auctor* (the originator) · *stirps* (the stock)

### 27. what

```
"wtf is going on?"          the non-linear frame
```

*quid* (interrogative) · *quod* (relative — that which) · *aliquid* (indefinite — something)

Three-way, and English has exactly one token. The frame question and the thing
named are the same word.

### 28. identity

```
¬Promote_id
initial_misunderstanding = illegal identity promotion from comparator equivalence
```

*idem* (the same one as another) · *ipse* (the very self) · *aequum* (level with)

### 29. operation

```
"separation is an act, not an object"
Z/2 graded by return-arity
```

*operari* (to work — the act) · *opus* (the work done) · *operatio* (the working)

The seated law is exactly *operari* against *opus*.

### 30. run

```
runs/                    the receipt
obstruction_run          a consecutive sequence
```

*currere* (to run) · *cursus* (the course run) · *series* (the consecutive sequence)

### 31. law

```
package_rules
Pi_n K_{n+1} = K_n
```

*lex* (enacted) · *ius* (the standing body of right) · *norma* (the measuring standard)

### 32. axiom

```
standing axiom      procedural, the owner's
seated axiom        structural, the system's
```

*axioma* (self-evident) · *postulatum* (what is demanded) · *principium* (starting point)

### 33. constraint

```
constraints carried into the change
```

*constringere* (to bind — act) · *vinculum* (the bond) · *terminus* (the boundary)

### 34. invariant

```
invariant_pack
I = invariants selecting admissible routes
new_invariant_family_candidate
```

*manens* (remaining) · *constans* (standing firm) · *immutabile* (unchangeable)

### 35. field

```
domain_fields[].state ∈ {SEATED, REQUIRED_UNSEATED, ...}
curvature field,  E = v^T H v
```

*locus* (the slot) · *campus* (the extended field) · *ager* (the worked domain)

Four-way in the repo: a record slot, a domain of definition, a physics field,
and a database column all take the same token.

### 36. receipt

```
candidates/     what is to be done
runs/           what was done
```

The repo already separated these by directory and kept one word for both. Latin
separates them inside the verb — gerundive against perfect participle — so the
aspect rides in the morphology rather than in the folder.

| face | tau | Latin |
|---|---|---|
| what is to be done | +1 | *agendum* |
| the acknowledgment that binds them | 0 | *apocha* |
| what was done | -1 | *actum* |

A hand-seated receipt is an *agendum* written into the *acta* directory. It must
declare that — `hand_seated: true` plus a `measured_from` list — or it reads as
an *actum* and its provenance disappears into the folder it sits in.

---

## Open

- `is` — entry 3, null face at `tau = -1`, carried unwritten
- `equivalentia` — its `+1` and `-1` faces may still be same-same under every
  seated witness, since the relation reads symmetric
