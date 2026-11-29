import BindingTarget
import SuccessorMain

namespace CertificationSuccessor
theorem lawRecoveryFace : LawRecoveryFace :=
  ⟨@LawRecovery.recover_law_class, @LawRecovery.essential_role_requires_trace,
    LawRecovery.inventory_is_insufficient, @LawRecovery.residue_descent⟩

theorem finiteProbeFace : FiniteProbeFace :=
  ⟨@FiniteProbe.finite_target_isolation, @FiniteProbe.finite_separating_schedule,
    @FiniteProbe.mem_run, FiniteProbe.policy_joint_read_injective,
    FiniteProbe.policy_execution⟩

theorem bindingClosureFace : BindingClosureFace :=
  ⟨successorFormalFace,lawRecoveryFace,finiteProbeFace⟩

#print axioms bindingClosureFace
end CertificationSuccessor
