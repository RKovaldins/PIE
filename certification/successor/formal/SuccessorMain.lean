import SuccessorTarget
import SuccessorComponents
namespace CertificationSuccessor
theorem actualProgramFace : ActualProgramFace :=
  ⟨@ActualPrograms.case0EveryConsistentSource,@ActualPrograms.case0Minimal,@ActualPrograms.case1EveryConsistentSource,@ActualPrograms.case1Minimal,@ActualPrograms.case2EveryConsistentSource,@ActualPrograms.case2Minimal,@ActualPrograms.case3EveryConsistentSource,@ActualPrograms.case3Minimal,@ActualPrograms.case4EveryConsistentSource,@ActualPrograms.case4Minimal,@ActualPrograms.case5EveryConsistentSource,@ActualPrograms.case5Minimal,@ActualPrograms.case6EveryConsistentSource,@ActualPrograms.case6Minimal,@ActualPrograms.case7EveryConsistentSource,@ActualPrograms.case7Minimal⟩
theorem successorFormalFace : SuccessorFormalFace :=
  ⟨expandedFormalFace,stochasticFace,neuralJetFace,recoveryAndProbeFace,actualProgramFace,
    fun E F C fine coarse coarsen compatible reference =>
      ⟨ResolutionReference.reference_transport fine coarse coarsen compatible reference,
       ResolutionReference.null_fibre_inclusion fine coarse coarsen compatible reference⟩⟩
#print axioms successorFormalFace
end CertificationSuccessor
