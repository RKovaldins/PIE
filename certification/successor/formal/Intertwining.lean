import FiniteFrameProof
import Mathlib.LinearAlgebra.Isomorphisms

set_option autoImplicit false
set_option maxHeartbeats 4000000

namespace FrozenManuscript

def UniqueInducedMapsClaim : Prop :=
  ∀ (K V W Act : Type) [Field K] [AddCommGroup V] [Module K V]
    [AddCommGroup W] [Module K W] (Q : Set (Module.Dual K V))
    (A : Act → V →ₗ[K] V) (R : V →ₗ[K] W),
    Function.Surjective R → LinearMap.range R.dualMap = taskFrame Q A →
    (∀ a, ∃! B : W →ₗ[K] W, B.comp R = R.comp (A a)) ∧
    ∀ q ∈ Q, ∃! b : Module.Dual K W, b.comp R = q

theorem uniqueLift {K V W Z : Type} [Field K] [AddCommGroup V] [Module K V]
    [AddCommGroup W] [Module K W] [AddCommGroup Z] [Module K Z]
    (R : V →ₗ[K] W) (hR : Function.Surjective R) (T : V →ₗ[K] Z)
    (hker : LinearMap.ker R ≤ LinearMap.ker T) :
    ∃! B : W →ₗ[K] Z, B.comp R = T := by
  refine ⟨R.liftOfSurjective hR ⟨T,hker⟩, ?_, ?_⟩
  · ext x
    exact R.equivOfSurjective_apply hR hker
  · intro B hB
    ext y
    obtain ⟨x,rfl⟩ := hR y
    have hx := congrArg (fun f : V →ₗ[K] Z => f x) hB
    simpa using hx

theorem uniqueInducedMaps : UniqueInducedMapsClaim := by
  intro K V W Act _ _ _ _ _ Q A R hR hrows
  have laws := leastFrame K V Act Q A
  constructor
  · intro a
    apply uniqueLift R hR (R.comp (A a))
    intro x hx
    change R (A a x) = 0
    apply (Module.forall_dual_apply_eq_zero_iff K _).mp
    intro f
    have hr : f.comp R ∈ taskFrame Q A := by
      rw [← hrows]
      exact ⟨f,rfl⟩
    have ha := laws.2.1 a _ hr
    rw [← hrows] at ha
    obtain ⟨g,hg⟩ := ha
    have he := congrArg (fun p : Module.Dual K V => p x) hg
    simpa [LinearMap.mem_ker.mp hx] using he.symm
  · intro q hq
    apply uniqueLift R hR q
    intro x hx
    have hr := laws.1 hq
    rw [← hrows] at hr
    obtain ⟨g,hg⟩ := hr
    have he := congrArg (fun p : Module.Dual K V => p x) hg
    simpa [LinearMap.mem_ker.mp hx] using he.symm

end FrozenManuscript
