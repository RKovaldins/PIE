import LawRecovery

set_option autoImplicit false
namespace CertificationSuccessor.LawExecution

-- The carrier contains the full typed execution state, including provenance
-- and residue when those roles are declared. All seven source roles can occur
-- in the recovered ordered program, rather than merely in a name inventory.
inductive Role where
  | generate | sortSecond | recover | compose | compile | provenance | carryResidue
  deriving DecidableEq

structure Law (R X : Type) where
  operation : R → X → X
  program : List R

def execute {R X : Type} (op : R → X → X) : List R → X → X
  | [], x => x
  | r :: rs, x => execute op rs (op r x)

def step {R X : Type} (law : Law R X) : X → X := execute law.operation law.program

def history {R X : Type} (law : Law R X) : ℕ → X → X
  | 0, x => x
  | n+1, x => step law (history law n x)

theorem equal_roles_and_order_equal_step {R X : Type} (a b : Law R X)
    (roles : ∀ r x, a.operation r x = b.operation r x)
    (order : a.program = b.program) : step a = step b := by
  have h : a.operation = b.operation := funext fun r => funext (roles r)
  unfold step
  rw [h,order]

theorem equal_roles_and_order_equal_histories {R X : Type} (a b : Law R X)
    (roles : ∀ r x, a.operation r x = b.operation r x)
    (order : a.program = b.program) : ∀ n x, history a n x = history b n x := by
  have hs := equal_roles_and_order_equal_step a b roles order
  intro n
  induction n with
  | zero => intro x; rfl
  | succ n ih => intro x; simp only [history,ih,hs]

-- Local role recovery and recovered composition order imply complete operative
-- history recovery. No premise assumes equality of the histories being proved.
theorem recovered_components_recover_histories {R X S : Type}
    (observe : Law R X → S) (decodeRole : S → R → X → X)
    (decodeOrder : S → List R)
    (role_fidelity : ∀ law r x, decodeRole (observe law) r x = law.operation r x)
    (order_fidelity : ∀ law, decodeOrder (observe law) = law.program)
    (a b : Law R X) (same : observe a = observe b) :
    ∀ n x, history a n x = history b n x := by
  apply equal_roles_and_order_equal_histories a b
  · intro r x
    rw [← role_fidelity a r x, ← role_fidelity b r x,same]
  · rw [← order_fidelity a, ← order_fidelity b,same]

theorem component_decoder_recovers_law_class {R X S : Type}
    (observe : Law R X → S) (decodeRole : S → R → X → X)
    (decodeOrder : S → List R)
    (role_fidelity : ∀ law r x, decodeRole (observe law) r x = law.operation r x)
    (order_fidelity : ∀ law, decodeOrder (observe law) = law.program) :
    ∃ decode : Set.range observe → Quotient
      (LawRecovery.operativeSetoid (fun law (p : ℕ × X) => history law p.1 p.2)),
      ∀ law, decode ⟨observe law,⟨law,rfl⟩⟩ = Quotient.mk _ law := by
  apply CertificationSuccessor.recover_class_from_evidence
  intro a b h p
  exact recovered_components_recover_histories observe decodeRole decodeOrder
    role_fidelity order_fidelity a b h p.1 p.2

def Face : Prop :=
  ∀ (R X S : Type) (observe : Law R X → S) (decodeRole : S → R → X → X)
    (decodeOrder : S → List R),
    (∀ law r x, decodeRole (observe law) r x = law.operation r x) →
    (∀ law, decodeOrder (observe law) = law.program) →
    ∃ decode : Set.range observe → Quotient
      (LawRecovery.operativeSetoid (fun law (p : ℕ × X) => history law p.1 p.2)),
      ∀ law, decode ⟨observe law,⟨law,rfl⟩⟩ = Quotient.mk _ law

theorem componentFace : Face := @component_decoder_recovers_law_class

#print axioms componentFace
end CertificationSuccessor.LawExecution
