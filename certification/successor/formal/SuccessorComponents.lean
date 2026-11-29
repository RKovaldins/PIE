import SuccessorDefs
import ExpandedMain

set_option autoImplicit false
namespace CertificationSuccessor

theorem stochasticFace : StochasticFace := by
  refine ⟨?_,?_,?_,?_⟩
  · exact @stochastic_covariance_convergence
  · intro n A N hA
    exact ⟨covariance_terms_summable A N hA,stationary_covariance_law A N hA⟩
  · exact @diagonal_stationary_modes
  · exact @estimator_covariance

theorem neuralJetFace : NeuralJetFace := by
  refine ⟨?_,?_,?_,NeuralJets.timedJacobianIsDerivative,
    NeuralJets.frozenJacobianIsDerivative,NeuralJets.fieldMatchesFrozenSource,?_⟩
  · intro alpha gamma u0 hg hu
    exact ⟨NeuralJets.timedRank alpha gamma u0 hg hu,
      NeuralJets.frozenRank alpha gamma u0 hg hu,NeuralJets.timedDeterminant alpha gamma u0⟩
  · intro x k
    fin_cases k
    · exact NeuralJets.timedDifferential0 x
    · exact NeuralJets.timedDifferential1 x
    · exact NeuralJets.timedDifferential2 x
    · exact NeuralJets.timedDifferential3 x
  · intro x k
    fin_cases k
    · exact NeuralJets.frozenDifferential0 x
    · exact NeuralJets.frozenDifferential1 x
    · exact NeuralJets.frozenDifferential2 x
    · exact NeuralJets.frozenDifferential3 x
  · intro t
    exact ⟨NeuralJets.cosine_clock_derivative t,NeuralJets.sine_clock_derivative t⟩

theorem recoveryAndProbeFace : RecoveryAndProbeFace :=
  ⟨@participation_iff_route,@recover_class_from_evidence,@faithful_recovery_compile,
    @lineage_pair_distinguishes,@universe_future_closed,
    (fun X Q P Z => @informative_probe_exists X Z Q P),
    (fun X Q P Z => @useful_probe_refines X Z Q P),@incorporation_preserves_all_compatible⟩

end CertificationSuccessor
