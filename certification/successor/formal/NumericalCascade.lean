import ClaimDefs
import Mathlib.Analysis.SpecialFunctions.Log.Basic

set_option autoImplicit false
noncomputable section
namespace CertificationSuccessor.NumericalCascade

def selected (k : ℝ) := k^2
def interface (k : ℝ) := 2*k*(11-k)
def reservoir (k : ℝ) := (11-k)^2

theorem block_total (k : ℝ) : selected k + interface k + reservoir k = 121 := by
  unfold selected interface reservoir; ring

theorem conjugate_blocks (k : ℝ) :
    selected (11-k) = reservoir k ∧ reservoir (11-k) = selected k ∧
      interface (11-k) = interface k := by
  unfold selected interface reservoir
  constructor; rfl
  constructor <;> ring

theorem pythagorean_faces (k : ℝ) :
    (selected k - reservoir k)^2 + (interface k)^2 =
      (selected k + reservoir k)^2 := by
  unfold selected interface reservoir; ring

theorem rank_cut (k : ℝ) (hk : k = 5 ∨ k = 6) :
    interface k = 60 ∧ selected k + reservoir k = 61 ∧
      |selected k - reservoir k| = 11 := by
  rcases hk with rfl | rfl <;> norm_num [interface,selected,reservoir]

def beta : ℝ := 1/60
def lambdaA : ℝ := 11/4
def lambdaB : ℝ := 11/5
def massA : ℝ := 121/lambdaA
def totalM : ℝ := massA*60
def theta : ℝ := totalM+1
def omega : ℝ := totalM/theta
def residue : ℝ := 1/theta

theorem exact_cascade :
    lambdaA = 11/4 ∧ lambdaB = 11/5 ∧ massA = 44 ∧ totalM = 2640 ∧
      theta = 2641 ∧ omega = 2640/2641 ∧ residue = 1/2641 ∧
      omega+residue=1 ∧ 0<omega ∧ omega≤1 ∧ 0<residue := by
  norm_num [lambdaA,lambdaB,massA,totalM,theta,omega,residue]

def alpha (u b o : ℝ) := 11*b/(4*u*o)
def massRatio (oq eps b s : ℝ) := oq/eps*(1+b/4)*(1+s*b/44)
def planckMass (hbar c grav : ℝ) := Real.sqrt (hbar*c/grav)
def bridge (mp mpl referenceRatio : ℝ) := (mp/mpl)/referenceRatio
def constructedForce (a ratio q : ℝ) := a/(ratio*q)^2
def referenceForce (ke charge grav mp : ℝ) := ke*charge^2/(grav*mp^2)
def referenceAlpha (ke charge hbar c : ℝ) := ke*charge^2/(hbar*c)
def candidateLog (k : ℝ) := 36+11/(2*interface k)+Real.log (1+8*beta^2/5)/Real.log 10
def constantsNormalization (eps : ℝ) := 1-(beta^2/120-2*eps^2/16)

theorem intended_pullback (u b o : ℝ) (hu : u≠0) (hb : b≠0) (ho : o≠0) :
    (11/(4*alpha u b o))/(u/b)=o := by
  unfold alpha
  field_simp
  <;> ring

theorem omega_is_not_constants_normalization :
    omega ≠ constantsNormalization (6631455962162305/10^19) := by
  norm_num [omega,totalM,theta,massA,lambdaA,constantsNormalization,beta]

theorem common_beta_omega_scale (u b o t : ℝ) (ht : t≠0) :
    alpha u (t*b) (t*o)=alpha u b o := by
  unfold alpha
  field_simp
  <;> ring

theorem reciprocal_mass_bridge (a ratio q t : ℝ) (ht : t≠0) :
    constructedForce a (t*ratio) (q/t)=constructedForce a ratio q := by
  unfold constructedForce
  congr 1
  field_simp

theorem normalize_both_changes_force (a ratio q t : ℝ) :
    constructedForce (t*a) (t*ratio) q =
      (t*a)/(t^2*(ratio*q)^2) := by
  unfold constructedForce
  congr 1
  ring

theorem planck_mass_square (hbar c grav : ℝ) (h : 0≤hbar*c/grav) :
    (planckMass hbar c grav)^2=hbar*c/grav := Real.sq_sqrt h

-- Coherent mass-unit transport is algebraic. The fixed empirical constants
-- and the independent mass-branch coordinate retain their source roles.
theorem unit_transport_reference (ke charge grav mp t : ℝ) (ht : t≠0) :
    referenceForce (t*ke) charge (grav/t) (t*mp)=referenceForce ke charge grav mp := by
  unfold referenceForce
  field_simp
  <;> ring

theorem unit_transport_alpha (ke charge hbar c t : ℝ) (ht : t≠0) :
    referenceAlpha (t*ke) charge (t*hbar) c=referenceAlpha ke charge hbar c := by
  unfold referenceAlpha
  field_simp
  <;> ring

theorem planck_mass_unit_transport (hbar c grav t : ℝ)
    (ht : 0≤t) :
    planckMass (t*hbar) c (grav/t) = t*planckMass hbar c grav := by
  unfold planckMass
  by_cases hz : t=0
  · subst t; simp
  have he : t*hbar*c/(grav/t)=t^2*(hbar*c/grav) := by field_simp <;> ring
  rw [he,Real.sqrt_mul (sq_nonneg t),Real.sqrt_sq ht]

theorem bridge_unit_transport (mp mpl referenceRatio t : ℝ) (ht : t≠0) :
    bridge (t*mp) (t*mpl) referenceRatio=bridge mp mpl referenceRatio := by
  unfold bridge
  field_simp

theorem fixed_candidate_under_complement (k : ℝ) :
    candidateLog (11-k)=candidateLog k := by
  unfold candidateLog
  rw [(conjugate_blocks k).2.2]

def Face : Prop :=
  (∀ k : ℝ, selected k+interface k+reservoir k=121 ∧
    (selected k-reservoir k)^2+(interface k)^2=(selected k+reservoir k)^2) ∧
  (massA=44 ∧ totalM=2640 ∧ theta=2641 ∧ omega=2640/2641 ∧ residue=1/2641 ∧
    omega+residue=1) ∧
  (∀ u b o : ℝ, u≠0 → b≠0 → o≠0 → (11/(4*alpha u b o))/(u/b)=o) ∧
  (∀ u b o t : ℝ, t≠0 → alpha u (t*b) (t*o)=alpha u b o) ∧
  (∀ a ratio q t : ℝ, t≠0 →
    constructedForce a (t*ratio) (q/t)=constructedForce a ratio q) ∧
  (∀ ke charge grav mp t : ℝ, t≠0 →
    referenceForce (t*ke) charge (grav/t) (t*mp)=referenceForce ke charge grav mp) ∧
  (∀ k : ℝ, candidateLog (11-k)=candidateLog k)

theorem cascadeFace : Face := by
  refine ⟨fun k => ⟨block_total k,pythagorean_faces k⟩, ?_,
    intended_pullback,common_beta_omega_scale,reciprocal_mass_bridge,
    unit_transport_reference,fixed_candidate_under_complement⟩
  norm_num [massA,lambdaA,totalM,theta,omega,residue]

#print axioms cascadeFace
end CertificationSuccessor.NumericalCascade
