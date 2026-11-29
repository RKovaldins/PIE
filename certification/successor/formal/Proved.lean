import ClaimDefs

set_option autoImplicit false
set_option maxHeartbeats 4000000

namespace FrozenManuscript

theorem fibreCriterion : S03_FibreCriterion := by
  intro X Y Z E q
  constructor
  · rintro ⟨g, hg⟩ x y hxy
    rw [← hg x, ← hg y]
    congr 1
    exact Subtype.ext hxy
  · intro h
    classical
    refine ⟨fun y => q (Classical.choose y.property), ?_⟩
    intro x
    exact h _ _ (Classical.choose_spec (show ∃ y, E y = E x from ⟨x, rfl⟩))

theorem noncommutingLoop : S06_NoncommutingLoop := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩
  · intro x
    ext i
    fin_cases i <;> simp [loopH, inverseB, inverseA, turnB, turnA]
  all_goals norm_num [loopH, inverseB, inverseA, turnB, turnA, squaredNorm3]

theorem presentationTransport : S07_PresentationTransport := by
  intro V W C edge n x
  induction n with
  | zero => rfl
  | succ n ih => simp [path, conjugatedEdge, ih]

theorem pureCoordinateControl : S07_PureCoordinateControl := by
  intro V B h n x
  have stage : ∀ n, path (coordinateEdge h) n x = h n ((h 0).symm x) := by
    intro n
    induction n with
    | zero => simp [path]
    | succ n ih => simp [path, coordinateEdge, ih]
  simp [stage]

theorem necessaryTrace : S08_NecessaryTrace := by
  intro G D C evidence classes recover h x y hxy
  rw [← h x, ← h y, hxy]

theorem conditionalFixedPoint : S09_ConditionalFixedPoint := by
  intro B _ _ _ f c hf
  refine ⟨hf.fixedPoint f, hf.fixedPoint_isFixedPt, ?_, ?_⟩
  · intro y hy
    exact hf.fixedPoint_unique hy
  · intro n x
    have h := (hf.toLipschitzWith.iterate n).dist_le_mul x (hf.fixedPoint f)
    have fixedn : f^[n] (hf.fixedPoint f) = hf.fixedPoint f := by
      clear h
      induction n with
      | zero => rfl
      | succ n ih => rw [Function.iterate_succ_apply, hf.fixedPoint_isFixedPt, ih]
    simpa only [fixedn, NNReal.coe_pow] using h

theorem quotientContinuation : S11_QuotientContinuation := by
  intro K V W _ _ _ _ _ E A
  rw [fibreCriterion V W W E (fun x => E (A x))]
  constructor
  · intro h n hn
    have h' := h n 0 (by simpa using hn)
    simpa using h'
  · intro h x y hxy
    have he : E (x-y) = 0 := by simp [map_sub, hxy]
    have ha := h (x-y) he
    apply sub_eq_zero.mp
    simpa only [map_sub] using ha

theorem leastFrame : S12_LeastFrame := by
  intro K V Act _ _ _ Q A
  refine ⟨?_, ?_, ?_⟩
  · intro q hq
    exact Submodule.subset_span ⟨q, hq, [], rfl⟩
  · intro a r hr
    induction hr using Submodule.span_induction with
    | mem q hq =>
        rcases hq with ⟨q, hq, w, rfl⟩
        exact Submodule.subset_span ⟨q, hq, a::w, rfl⟩
    | zero => simpa using (taskFrame Q A).zero_mem
    | add r s hr hs ihr ihs =>
        rw [show (r+s).comp (A a) = r.comp (A a) + s.comp (A a) by ext x; rfl]
        exact (taskFrame Q A).add_mem ihr ihs
    | smul c r hr ih =>
        rw [show (c • r).comp (A a) = c • r.comp (A a) by ext x; rfl]
        exact (taskFrame Q A).smul_mem c ih
  · intro T hQ hclosed
    apply Submodule.span_le.mpr
    rintro r ⟨q, hq, w, rfl⟩
    induction w with
    | nil => exact hQ hq
    | cons a w ih => exact hclosed a _ ih

theorem operativeKernel : S12_OperativeKernel := by
  intro K V Act _ _ _ Q A x y
  constructor
  · intro h q hq w
    exact h _ (Submodule.subset_span ⟨q, hq, w, rfl⟩)
  · intro h r hr
    let T : Submodule K (Module.Dual K V) :=
      { carrier := {r | r x = r y}
        zero_mem' := by simp
        add_mem' := by intro a b ha hb; simpa using congrArg₂ (·+·) ha hb
        smul_mem' := by intro c a ha; simpa using congrArg (c • ·) ha }
    have hs : taskFrame Q A ≤ T := by
      apply Submodule.span_le.mpr
      rintro r ⟨q, hq, w, rfl⟩
      exact h q hq w
    exact hs hr

theorem hereditaryRealization : S13_HereditaryRealization := by
  intro G equiv generation h n
  induction n with
  | zero => exact equiv.iseqv.refl _
  | succ n ih => exact equiv.iseqv.trans (h n) ih

theorem soundDerivation : S14_SoundDerivation := by
  intro N predecessor claim hw hs n
  exact hw.induction n hs

theorem polynomialClaims : PolynomialClaims := by
  intro a b
  refine ⟨?_,?_,?_,?_,?_,?_⟩ <;>
    dsimp [polynomialValue, derivativeCoefficients, familyCoefficients, remainderQuery] <;> ring

theorem doorParity : DoorParityClaim := by
  unfold DoorParityClaim
  decide

theorem compactProgressiveRecovery : S15_CompactProgressiveRecovery := by
  intro K _ _ Y _ _ e hc hs p
  have intersection : (⋂ n, evidenceSet e p n) = {p} := by
    ext x
    simp only [Set.mem_iInter, Set.mem_singleton_iff, evidenceSet, Set.mem_setOf_eq]
    constructor
    · intro h
      exact hs x p (fun i => h i i le_rfl)
    · intro h
      subst x
      simp
  refine ⟨intersection, ?_⟩
  intro U hU
  have closed : ∀ n, IsClosed (evidenceSet e p n) := by
    intro n
    simp only [evidenceSet, Set.setOf_forall]
    exact isClosed_iInter (fun i => isClosed_iInter (fun _ => isClosed_eq (hc i) continuous_const))
  have directed : Directed (· ⊇ ·) (evidenceSet e p) := by
    intro i j
    refine ⟨max i j, ?_, ?_⟩
    · intro x hx k hk
      exact hx k (hk.trans (le_max_left i j))
    · intro x hx k hk
      exact hx k (hk.trans (le_max_right i j))
  have hn : U ∈ nhdsSet (⋂ n, evidenceSet e p n) := by
    simpa [intersection] using hU
  obtain ⟨N, hN⟩ := exists_subset_nhds_of_isCompact' directed
    (fun n => (closed n).isCompact) closed hn
  refine ⟨N, ?_⟩
  intro n hNn x hx
  exact hN (fun i hi => hx i (hi.trans hNn))

theorem galoisClaim : GaloisClaim := by
  intro X C R xs cs
  refine ⟨?_, ?_, ?_⟩
  · constructor
    · intro h c hc x hx
      exact h hx c hc
    · intro h x hx c hc
      exact h hc x hx
  · ext x
    constructor
    · intro h c hc
      exact h c (fun z hz => hz c hc)
    · intro h c hc
      exact hc x h
  · ext c
    constructor
    · intro h x hx
      exact h x (fun d hd => hd x hx)
    · intro h x hx
      exact hx c h

end FrozenManuscript
