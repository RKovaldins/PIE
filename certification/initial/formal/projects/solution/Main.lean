import Definitions

set_option autoImplicit false

theorem recover_step {K : Type} [Add K] [Mul K] [OfNat K 2]
    (x : Source K) : recover (sourceStep x) = frameStep (recover x) := rfl

theorem recover_iteration {K : Type} [Add K] [Mul K] [OfNat K 2]
    (n : Nat) (x : Source K) :
    recover (iterate sourceStep n x) = iterate frameStep n (recover x) := by
  induction n generalizing x with
  | zero => rfl
  | succ n ih =>
    change recover (iterate sourceStep n (sourceStep x)) =
      iterate frameStep n (frameStep (recover x))
    rw [ih]
    rfl

theorem proofOfCognition : CognitionClaim := by
  intro K _ _ _ n x
  exact recover_iteration n x

theorem sourceNeedNotBeUnique : NonuniqueSourceClaim := by
  refine ⟨⟨3, 2, 7, 0⟩, ⟨3, 2, 7, 1⟩, ?_, rfl⟩
  intro h
  have bad : (0 : Nat) = 1 := congrArg Source.hidden h
  cases bad
