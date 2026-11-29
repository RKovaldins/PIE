import ClaimDefs
import InquirySemantics

set_option autoImplicit false

namespace CertificationSuccessor
open Matrix

def executeWord {n : ℕ} {Act : Type} (A : Act → Matrix (Fin n) (Fin n) ℚ) :
    List Act → (Fin n → ℚ) → (Fin n → ℚ)
  | [], x => x
  | a :: w, x => executeWord A w ((A a).mulVec x)

def executeTrace {n : ℕ} {Act : Type} (A : Act → Matrix (Fin n) (Fin n) ℚ)
    (q : Fin n → ℚ) : List Act → (Fin n → ℚ) → List ℚ
  | [], x => [dotProduct q x]
  | a :: w, x => dotProduct q x :: executeTrace A q w ((A a).mulVec x)

-- Output certificates for an arbitrary rational-linear constructor. The
-- constructor may search by any method; these equalities are its proof seats.
structure LinearCertificate (n r : ℕ) (Act Query : Type) where
  sourceActions : Act → Matrix (Fin n) (Fin n) ℚ
  reducedActions : Act → Matrix (Fin r) (Fin r) ℚ
  frame : Matrix (Fin r) (Fin n) ℚ
  sourceQueries : Query → Fin n → ℚ
  reducedQueries : Query → Fin r → ℚ
  intertwines : ∀ a, frame * sourceActions a = reducedActions a * frame
  query_factors : ∀ q, sourceQueries q = Matrix.vecMul (reducedQueries q) frame

theorem certificate_step {n r : ℕ} {Act Query : Type}
    (C : LinearCertificate n r Act Query) (a : Act) (x : Fin n → ℚ) :
    C.frame.mulVec ((C.sourceActions a).mulVec x) =
      (C.reducedActions a).mulVec (C.frame.mulVec x) := by
  simp only [Matrix.mulVec_mulVec]
  rw [C.intertwines]

theorem certificate_continuation {n r : ℕ} {Act Query : Type}
    (C : LinearCertificate n r Act Query) (word : List Act) (x : Fin n → ℚ) :
    C.frame.mulVec (executeWord C.sourceActions word x) =
      executeWord C.reducedActions word (C.frame.mulVec x) := by
  induction word generalizing x with
  | nil => rfl
  | cons a w ih =>
    simp only [executeWord]
    rw [ih, certificate_step]

theorem certificate_read {n r : ℕ} {Act Query : Type}
    (C : LinearCertificate n r Act Query) (q : Query) (x : Fin n → ℚ) :
    dotProduct (C.sourceQueries q) x = dotProduct (C.reducedQueries q) (C.frame.mulVec x) := by
  rw [C.query_factors]
  exact (Matrix.dotProduct_mulVec _ _ _).symm

theorem certificate_all_trace {n r : ℕ} {Act Query : Type}
    (C : LinearCertificate n r Act Query) (q : Query) (word : List Act) (x : Fin n → ℚ) :
    executeTrace C.sourceActions (C.sourceQueries q) word x =
      executeTrace C.reducedActions (C.reducedQueries q) word (C.frame.mulVec x) := by
  induction word generalizing x with
  | nil => simp only [executeTrace, certificate_read]
  | cons a w ih =>
    simp only [executeTrace]
    rw [certificate_read, ih, certificate_step]

theorem observations_determine_frame {n r m : ℕ}
    (R : Matrix (Fin r) (Fin n) ℚ) (M : Matrix (Fin m) (Fin n) ℚ)
    (K : Matrix (Fin r) (Fin m) ℚ) (b : Fin m → ℚ)
    (supported : R = K*M) (x : Fin n → ℚ) (observed : M.mulVec x = b) :
    R.mulVec x = K.mulVec b := by
  rw [supported, ← Matrix.mulVec_mulVec, observed]

theorem supported_successor_for_every_source {n r m : ℕ} {Act Query : Type}
    (C : LinearCertificate n r Act Query)
    (M : Matrix (Fin m) (Fin n) ℚ) (K : Matrix (Fin r) (Fin m) ℚ)
    (b : Fin m → ℚ) (supported : C.frame = K*M) :
    ∀ x, M.mulVec x = b → ∀ q word,
      executeTrace C.sourceActions (C.sourceQueries q) word x =
        executeTrace C.reducedActions (C.reducedQueries q) word (K.mulVec b) := by
  intro x hx q word
  rw [certificate_all_trace, observations_determine_frame _ _ _ _ supported x hx]

-- An unknown source direction is retained in the evidence fibre. The theorem
-- above applies to every consistent source, rather than selecting one as real.
theorem observation_fibre_keeps_null_direction {n m : ℕ}
    (M : Matrix (Fin m) (Fin n) ℚ) (x d : Fin n → ℚ) (hd : M.mulVec d = 0) :
    M.mulVec (x+d) = M.mulVec x := by
  rw [Matrix.mulVec_add, hd, add_zero]

#print axioms certificate_continuation
#print axioms supported_successor_for_every_source
#print axioms observation_fibre_keeps_null_direction
end CertificationSuccessor
