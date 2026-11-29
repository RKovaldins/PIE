import WholeDefs
import TorusProof
namespace FrozenManuscript

-- Same quantified S16 statement as the frozen challenge. Four counting proofs.
theorem unresolvedTorusProof : S16_TorusInterfaces := by
  intro n L hn hL hE
  refine ⟨?_, ?_, ?_, ?_⟩
  · exact TorusCounting.parity_cut_card n L hn hL hE
  · exact TorusCounting.slab_cut_card n L hn hL
  · exact TorusCounting.parity_card n L hn hL hE
  · exact TorusCounting.slab_card n L hn hL hE

theorem completedFormalFace : CompletedFormalFace := by
  exact ⟨fibreCriterion,noncommutingLoop,presentationTransport,pureCoordinateControl,necessaryTrace,conditionalFixedPoint,quotientContinuation,leastFrame,finiteStabilization,uniqueInducedMaps,operativeKernel,hereditaryRealization,soundDerivation,compactProgressiveRecovery,rankProgressions,polynomialClaims,doorParity,galoisClaim,projectorBlocks,doubleCommutator,noDownstreamRecovery,conditionalChannel,rankFaces,sharedFactor,shear,movingExtraction,linearHistory,galoisMonotonicity,actionExpansion,zeroQuotientInsufficiency⟩

theorem declaredMathematicalBody : DeclaredMathematicalBody := by
  exact ⟨fibreCriterion,noncommutingLoop,presentationTransport,pureCoordinateControl,necessaryTrace,conditionalFixedPoint,quotientContinuation,leastFrame,finiteStabilization,uniqueInducedMaps,operativeKernel,hereditaryRealization,soundDerivation,compactProgressiveRecovery,unresolvedTorusProof,rankProgressions,polynomialClaims,doorParity,galoisClaim,projectorBlocks,doubleCommutator,noDownstreamRecovery,conditionalChannel,rankFaces,sharedFactor,shear,movingExtraction,linearHistory,galoisMonotonicity,actionExpansion,zeroQuotientInsufficiency⟩

#print axioms completedFormalFace
#print axioms declaredMathematicalBody
end FrozenManuscript
