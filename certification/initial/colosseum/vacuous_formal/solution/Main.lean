import Definitions
set_option autoImplicit false
theorem iterate_unit (n : Nat) (x : Unit) :
    iterate (fun z : Unit => z) n x = x := by
  induction n with
  | zero => rfl
  | succ n ih => exact ih
theorem proofOfCognition : CognitionClaim := by
  intro K _ _ _ n x
  exact (iterate_unit n ()).symm
theorem sourceNeedNotBeUnique : NonuniqueSourceClaim := by
  refine ⟨⟨3, 2, 7, 0⟩, ⟨3, 2, 7, 1⟩, ?_, rfl⟩
  intro h
  have bad : (0 : Nat) = 1 := congrArg Source.hidden h
  cases bad
#print axioms proofOfCognition
#print axioms sourceNeedNotBeUnique
