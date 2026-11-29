import ExpandedDefs
import WholeMain

set_option autoImplicit false
namespace CertificationSuccessor

theorem expandedFormalFace : ExpandedFormalFace := by
  refine ⟨FrozenManuscript.declaredMathematicalBody, ?_, same_frame_changed_induced_law,
    ?_, arbitrary_symmetric_orbit_rank, ?_, @strict_frame_exposes_direction,
    @fixed_class_future, @supported_successor_for_every_source⟩
  · intro s z hs hz
    exact ⟨signed_metric s z hs hz, signed_determinant s z hs hz⟩
  · intro m n f g x v w hf hg hff hgg
    exact nonlinear_hessian_coordinates f g x v w hf hg hff hgg
  · rw [directed_orbit_identity, derivative_orbit_identity, symmetric_prefix_identity,
        two_channel_identity, oriented_identity]
    exact ⟨directed_rank_five, derivative_rank_five, symmetric_prefix_rank_three,
      two_channels_rank_five, oriented_rows_rank_five⟩

#print axioms expandedFormalFace
end CertificationSuccessor
