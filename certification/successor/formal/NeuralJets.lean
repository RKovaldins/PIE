import PolynomialDifferential
import Mathlib.LinearAlgebra.Matrix.Rank
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
set_option autoImplicit false
set_option maxHeartbeats 64000000
set_option maxRecDepth 4096
noncomputable section
namespace CertificationSuccessor.NeuralJets
abbrev P := MvPolynomial (Fin 10) ℝ
abbrev pC (r : ℝ) : P := MvPolynomial.C r
abbrev pX (i : Fin 10) : P := MvPolynomial.X i
def point (alpha gamma u0 : ℝ) : Fin 10 → ℝ := ![u0,1/2,u0,0,0,0,1,alpha,gamma,u0]
def lie (F : Fin 10 → P) (p : P) : P := ∑ i, MvPolynomial.pderiv i p * F i

def sourceScalarRates (alpha gamma u0 t : ℝ) (y : Fin 5 → ℝ) : Fin 5 → ℝ := ![((((-alpha) * ((y 0) - u0)) + ((gamma * (y 3)) * ((((1/2) + ((1/4) * (Real.cos ((2 * t) + (Real.pi/2))))) + (y 4))))) / (1/10)),((((((1/2) + ((1/4) * (Real.cos ((2 * t) + (Real.pi/2))))) + (y 4))) - (y 1)) / 1),(((y 0) - (y 2)) / 1),((1 * ((1 * (((y 0) * (y 1)) - (((((1/2) + ((1/4) * (Real.cos ((2 * t) + (Real.pi/2))))) + (y 4))) * (y 2)))) - ((1/1000) * (y 3)))) / 100),((-(y 4)) / 3)]

def augmentedState (alpha gamma u0 t : ℝ) (y : Fin 5 → ℝ) : Fin 10 → ℝ :=
  ![y 0,y 1,y 2,y 3,y 4,Real.cos (2*t+Real.pi/2),Real.sin (2*t+Real.pi/2),alpha,gamma,u0]

def timedField : Fin 10 → P := ![(pC (-10 : ℝ) * (pX 0) * (pX 7)) + (pC (10 : ℝ) * (pX 3) * (pX 4) * (pX 8)) + (pC ((5/2) : ℝ) * (pX 3) * (pX 5) * (pX 8)) + (pC (5 : ℝ) * (pX 3) * (pX 8)) + (pC (10 : ℝ) * (pX 7) * (pX 9)),
  (pC (-1 : ℝ) * (pX 1)) + (pC (1 : ℝ) * (pX 4)) + (pC ((1/4) : ℝ) * (pX 5)) + (pC ((1/2) : ℝ)),
  (pC (1 : ℝ) * (pX 0)) + (pC (-1 : ℝ) * (pX 2)),
  (pC ((1/100) : ℝ) * (pX 0) * (pX 1)) + (pC ((-1/100) : ℝ) * (pX 2) * (pX 4)) + (pC ((-1/400) : ℝ) * (pX 2) * (pX 5)) + (pC ((-1/200) : ℝ) * (pX 2)) + (pC ((-1/100000) : ℝ) * (pX 3)),
  (pC ((-1/3) : ℝ) * (pX 4)),
  (pC (-2 : ℝ) * (pX 6)),
  (pC (2 : ℝ) * (pX 5)),
  (pC (0 : ℝ)),
  (pC (0 : ℝ)),
  (pC (0 : ℝ))]

def timedJet0 : P := (pC (1 : ℝ) * (pX 0))

def timedJet1 : P := (pC (-10 : ℝ) * (pX 0) * (pX 7)) + (pC (10 : ℝ) * (pX 3) * (pX 4) * (pX 8)) + (pC ((5/2) : ℝ) * (pX 3) * (pX 5) * (pX 8)) + (pC (5 : ℝ) * (pX 3) * (pX 8)) + (pC (10 : ℝ) * (pX 7) * (pX 9))

def timedJet2 : P := (pC ((1/10) : ℝ) * (pX 0) * (pX 1) * (pX 4) * (pX 8)) + (pC ((1/40) : ℝ) * (pX 0) * (pX 1) * (pX 5) * (pX 8)) + (pC ((1/20) : ℝ) * (pX 0) * (pX 1) * (pX 8)) + (pC (100 : ℝ) * (pX 0) * (pX 7)^2) + (pC ((-1/10) : ℝ) * (pX 2) * (pX 4)^2 * (pX 8)) + (pC ((-1/20) : ℝ) * (pX 2) * (pX 4) * (pX 5) * (pX 8)) + (pC ((-1/10) : ℝ) * (pX 2) * (pX 4) * (pX 8)) + (pC ((-1/160) : ℝ) * (pX 2) * (pX 5)^2 * (pX 8)) + (pC ((-1/40) : ℝ) * (pX 2) * (pX 5) * (pX 8)) + (pC ((-1/40) : ℝ) * (pX 2) * (pX 8)) + (pC (-100 : ℝ) * (pX 3) * (pX 4) * (pX 7) * (pX 8)) + (pC ((-100003/30000) : ℝ) * (pX 3) * (pX 4) * (pX 8)) + (pC (-25 : ℝ) * (pX 3) * (pX 5) * (pX 7) * (pX 8)) + (pC ((-1/40000) : ℝ) * (pX 3) * (pX 5) * (pX 8)) + (pC (-5 : ℝ) * (pX 3) * (pX 6) * (pX 8)) + (pC (-50 : ℝ) * (pX 3) * (pX 7) * (pX 8)) + (pC ((-1/20000) : ℝ) * (pX 3) * (pX 8)) + (pC (-100 : ℝ) * (pX 7)^2 * (pX 9))

def timedJet3 : P := (pC (-2 : ℝ) * (pX 0) * (pX 1) * (pX 4) * (pX 7) * (pX 8)) + (pC ((-500003/3000000) : ℝ) * (pX 0) * (pX 1) * (pX 4) * (pX 8)) + (pC ((-1/2) : ℝ) * (pX 0) * (pX 1) * (pX 5) * (pX 7) * (pX 8)) + (pC ((-100001/4000000) : ℝ) * (pX 0) * (pX 1) * (pX 5) * (pX 8)) + (pC ((-1/10) : ℝ) * (pX 0) * (pX 1) * (pX 6) * (pX 8)) + (pC (-1 : ℝ) * (pX 0) * (pX 1) * (pX 7) * (pX 8)) + (pC ((-100001/2000000) : ℝ) * (pX 0) * (pX 1) * (pX 8)) + (pC (-1000 : ℝ) * (pX 0) * (pX 7)^3) + (pC (1 : ℝ) * (pX 1) * (pX 3) * (pX 4)^2 * (pX 8)^2) + (pC ((1/2) : ℝ) * (pX 1) * (pX 3) * (pX 4) * (pX 5) * (pX 8)^2) + (pC (1 : ℝ) * (pX 1) * (pX 3) * (pX 4) * (pX 8)^2) + (pC ((1/16) : ℝ) * (pX 1) * (pX 3) * (pX 5)^2 * (pX 8)^2) + (pC ((1/4) : ℝ) * (pX 1) * (pX 3) * (pX 5) * (pX 8)^2) + (pC ((1/4) : ℝ) * (pX 1) * (pX 3) * (pX 8)^2) + (pC (1 : ℝ) * (pX 1) * (pX 4) * (pX 7) * (pX 8) * (pX 9)) + (pC ((1/4) : ℝ) * (pX 1) * (pX 5) * (pX 7) * (pX 8) * (pX 9)) + (pC ((1/2) : ℝ) * (pX 1) * (pX 7) * (pX 8) * (pX 9)) + (pC (1 : ℝ) * (pX 2) * (pX 4)^2 * (pX 7) * (pX 8)) + (pC ((200001/1000000) : ℝ) * (pX 2) * (pX 4)^2 * (pX 8)) + (pC ((1/2) : ℝ) * (pX 2) * (pX 4) * (pX 5) * (pX 7) * (pX 8)) + (pC ((150001/2000000) : ℝ) * (pX 2) * (pX 4) * (pX 5) * (pX 8)) + (pC ((3/20) : ℝ) * (pX 2) * (pX 4) * (pX 6) * (pX 8)) + (pC (1 : ℝ) * (pX 2) * (pX 4) * (pX 7) * (pX 8)) + (pC ((150001/1000000) : ℝ) * (pX 2) * (pX 4) * (pX 8)) + (pC ((1/16) : ℝ) * (pX 2) * (pX 5)^2 * (pX 7) * (pX 8)) + (pC ((100001/16000000) : ℝ) * (pX 2) * (pX 5)^2 * (pX 8)) + (pC ((3/80) : ℝ) * (pX 2) * (pX 5) * (pX 6) * (pX 8)) + (pC ((1/4) : ℝ) * (pX 2) * (pX 5) * (pX 7) * (pX 8)) + (pC ((100001/4000000) : ℝ) * (pX 2) * (pX 5) * (pX 8)) + (pC ((3/40) : ℝ) * (pX 2) * (pX 6) * (pX 8)) + (pC ((1/4) : ℝ) * (pX 2) * (pX 7) * (pX 8)) + (pC ((100001/4000000) : ℝ) * (pX 2) * (pX 8)) + (pC (1000 : ℝ) * (pX 3) * (pX 4) * (pX 7)^2 * (pX 8)) + (pC ((100003/3000) : ℝ) * (pX 3) * (pX 4) * (pX 7) * (pX 8)) + (pC ((10000600009/9000000000) : ℝ) * (pX 3) * (pX 4) * (pX 8)) + (pC (250 : ℝ) * (pX 3) * (pX 5) * (pX 7)^2 * (pX 8)) + (pC ((1/4000) : ℝ) * (pX 3) * (pX 5) * (pX 7) * (pX 8)) + (pC ((-39999999999/4000000000) : ℝ) * (pX 3) * (pX 5) * (pX 8)) + (pC (50 : ℝ) * (pX 3) * (pX 6) * (pX 7) * (pX 8)) + (pC ((1/10000) : ℝ) * (pX 3) * (pX 6) * (pX 8)) + (pC (500 : ℝ) * (pX 3) * (pX 7)^2 * (pX 8)) + (pC ((1/2000) : ℝ) * (pX 3) * (pX 7) * (pX 8)) + (pC ((1/2000000000) : ℝ) * (pX 3) * (pX 8)) + (pC (1000 : ℝ) * (pX 7)^3 * (pX 9))

def timedJet4 : P := (pC ((1/100) : ℝ) * (pX 0) * (pX 1)^2 * (pX 4)^2 * (pX 8)^2) + (pC ((1/200) : ℝ) * (pX 0) * (pX 1)^2 * (pX 4) * (pX 5) * (pX 8)^2) + (pC ((1/100) : ℝ) * (pX 0) * (pX 1)^2 * (pX 4) * (pX 8)^2) + (pC ((1/1600) : ℝ) * (pX 0) * (pX 1)^2 * (pX 5)^2 * (pX 8)^2) + (pC ((1/400) : ℝ) * (pX 0) * (pX 1)^2 * (pX 5) * (pX 8)^2) + (pC ((1/400) : ℝ) * (pX 0) * (pX 1)^2 * (pX 8)^2) + (pC (30 : ℝ) * (pX 0) * (pX 1) * (pX 4) * (pX 7)^2 * (pX 8)) + (pC ((700003/150000) : ℝ) * (pX 0) * (pX 1) * (pX 4) * (pX 7) * (pX 8)) + (pC ((70000600003/300000000000) : ℝ) * (pX 0) * (pX 1) * (pX 4) * (pX 8)) + (pC ((15/2) : ℝ) * (pX 0) * (pX 1) * (pX 5) * (pX 7)^2 * (pX 8)) + (pC ((150001/200000) : ℝ) * (pX 0) * (pX 1) * (pX 5) * (pX 7) * (pX 8)) + (pC ((-109999899999/400000000000) : ℝ) * (pX 0) * (pX 1) * (pX 5) * (pX 8)) + (pC ((5/2) : ℝ) * (pX 0) * (pX 1) * (pX 6) * (pX 7) * (pX 8)) + (pC ((300003/2000000) : ℝ) * (pX 0) * (pX 1) * (pX 6) * (pX 8)) + (pC (15 : ℝ) * (pX 0) * (pX 1) * (pX 7)^2 * (pX 8)) + (pC ((150001/100000) : ℝ) * (pX 0) * (pX 1) * (pX 7) * (pX 8)) + (pC ((10000100001/200000000000) : ℝ) * (pX 0) * (pX 1) * (pX 8)) + (pC (-1 : ℝ) * (pX 0) * (pX 4)^2 * (pX 7) * (pX 8)) + (pC ((1/30) : ℝ) * (pX 0) * (pX 4)^2 * (pX 8)) + (pC ((-1/2) : ℝ) * (pX 0) * (pX 4) * (pX 5) * (pX 7) * (pX 8)) + (pC ((1/120) : ℝ) * (pX 0) * (pX 4) * (pX 5) * (pX 8)) + (pC ((1/20) : ℝ) * (pX 0) * (pX 4) * (pX 6) * (pX 8)) + (pC (-1 : ℝ) * (pX 0) * (pX 4) * (pX 7) * (pX 8)) + (pC ((1/60) : ℝ) * (pX 0) * (pX 4) * (pX 8)) + (pC ((-1/16) : ℝ) * (pX 0) * (pX 5)^2 * (pX 7) * (pX 8)) + (pC ((1/80) : ℝ) * (pX 0) * (pX 5) * (pX 6) * (pX 8)) + (pC ((-1/4) : ℝ) * (pX 0) * (pX 5) * (pX 7) * (pX 8)) + (pC ((1/40) : ℝ) * (pX 0) * (pX 6) * (pX 8)) + (pC (10000 : ℝ) * (pX 0) * (pX 7)^4) + (pC ((-1/4) : ℝ) * (pX 0) * (pX 7) * (pX 8)) + (pC ((-1/100) : ℝ) * (pX 1) * (pX 2) * (pX 4)^3 * (pX 8)^2) + (pC ((-3/400) : ℝ) * (pX 1) * (pX 2) * (pX 4)^2 * (pX 5) * (pX 8)^2) + (pC ((-3/200) : ℝ) * (pX 1) * (pX 2) * (pX 4)^2 * (pX 8)^2) + (pC ((-3/1600) : ℝ) * (pX 1) * (pX 2) * (pX 4) * (pX 5)^2 * (pX 8)^2) + (pC ((-3/400) : ℝ) * (pX 1) * (pX 2) * (pX 4) * (pX 5) * (pX 8)^2) + (pC ((-3/400) : ℝ) * (pX 1) * (pX 2) * (pX 4) * (pX 8)^2) + (pC ((-1/6400) : ℝ) * (pX 1) * (pX 2) * (pX 5)^3 * (pX 8)^2) + (pC ((-3/3200) : ℝ) * (pX 1) * (pX 2) * (pX 5)^2 * (pX 8)^2) + (pC ((-3/1600) : ℝ) * (pX 1) * (pX 2) * (pX 5) * (pX 8)^2) + (pC ((-1/800) : ℝ) * (pX 1) * (pX 2) * (pX 8)^2) + (pC (-20 : ℝ) * (pX 1) * (pX 3) * (pX 4)^2 * (pX 7) * (pX 8)^2) + (pC ((-500003/150000) : ℝ) * (pX 1) * (pX 3) * (pX 4)^2 * (pX 8)^2) + (pC (-10 : ℝ) * (pX 1) * (pX 3) * (pX 4) * (pX 5) * (pX 7) * (pX 8)^2) + (pC ((-400003/300000) : ℝ) * (pX 1) * (pX 3) * (pX 4) * (pX 5) * (pX 8)^2) + (pC (-2 : ℝ) * (pX 1) * (pX 3) * (pX 4) * (pX 6) * (pX 8)^2) + (pC (-20 : ℝ) * (pX 1) * (pX 3) * (pX 4) * (pX 7) * (pX 8)^2) + (pC ((-400003/150000) : ℝ) * (pX 1) * (pX 3) * (pX 4) * (pX 8)^2) + (pC ((-5/4) : ℝ) * (pX 1) * (pX 3) * (pX 5)^2 * (pX 7) * (pX 8)^2) + (pC ((-100001/800000) : ℝ) * (pX 1) * (pX 3) * (pX 5)^2 * (pX 8)^2) + (pC ((-1/2) : ℝ) * (pX 1) * (pX 3) * (pX 5) * (pX 6) * (pX 8)^2) + (pC (-5 : ℝ) * (pX 1) * (pX 3) * (pX 5) * (pX 7) * (pX 8)^2) + (pC ((-100001/200000) : ℝ) * (pX 1) * (pX 3) * (pX 5) * (pX 8)^2) + (pC (-1 : ℝ) * (pX 1) * (pX 3) * (pX 6) * (pX 8)^2) + (pC (-5 : ℝ) * (pX 1) * (pX 3) * (pX 7) * (pX 8)^2) + (pC ((-100001/200000) : ℝ) * (pX 1) * (pX 3) * (pX 8)^2) + (pC (-20 : ℝ) * (pX 1) * (pX 4) * (pX 7)^2 * (pX 8) * (pX 9)) + (pC ((-300001/100000) : ℝ) * (pX 1) * (pX 4) * (pX 7) * (pX 8) * (pX 9)) + (pC (-5 : ℝ) * (pX 1) * (pX 5) * (pX 7)^2 * (pX 8) * (pX 9)) + (pC ((-200001/400000) : ℝ) * (pX 1) * (pX 5) * (pX 7) * (pX 8) * (pX 9)) + (pC ((-3/2) : ℝ) * (pX 1) * (pX 6) * (pX 7) * (pX 8) * (pX 9)) + (pC (-10 : ℝ) * (pX 1) * (pX 7)^2 * (pX 8) * (pX 9)) + (pC ((-200001/200000) : ℝ) * (pX 1) * (pX 7) * (pX 8) * (pX 9)) + (pC (-10 : ℝ) * (pX 2) * (pX 4)^2 * (pX 7)^2 * (pX 8)) + (pC ((-200001/100000) : ℝ) * (pX 2) * (pX 4)^2 * (pX 7) * (pX 8)) + (pC ((-310002100009/900000000000) : ℝ) * (pX 2) * (pX 4)^2 * (pX 8)) + (pC (-5 : ℝ) * (pX 2) * (pX 4) * (pX 5) * (pX 7)^2 * (pX 8)) + (pC ((-150001/200000) : ℝ) * (pX 2) * (pX 4) * (pX 5) * (pX 7) * (pX 8)) + (pC ((534998499991/1800000000000) : ℝ) * (pX 2) * (pX 4) * (pX 5) * (pX 8)) + (pC ((-3/2) : ℝ) * (pX 2) * (pX 4) * (pX 6) * (pX 7) * (pX 8)) + (pC ((-175001/500000) : ℝ) * (pX 2) * (pX 4) * (pX 6) * (pX 8)) + (pC (-10 : ℝ) * (pX 2) * (pX 4) * (pX 7)^2 * (pX 8)) + (pC ((-150001/100000) : ℝ) * (pX 2) * (pX 4) * (pX 7) * (pX 8)) + (pC ((-185001500009/900000000000) : ℝ) * (pX 2) * (pX 4) * (pX 8)) + (pC ((-5/8) : ℝ) * (pX 2) * (pX 5)^2 * (pX 7)^2 * (pX 8)) + (pC ((-100001/1600000) : ℝ) * (pX 2) * (pX 5)^2 * (pX 7) * (pX 8)) + (pC ((149999899999/1600000000000) : ℝ) * (pX 2) * (pX 5)^2 * (pX 8)) + (pC ((-3/8) : ℝ) * (pX 2) * (pX 5) * (pX 6) * (pX 7) * (pX 8)) + (pC ((-125001/2000000) : ℝ) * (pX 2) * (pX 5) * (pX 6) * (pX 8)) + (pC ((-5/2) : ℝ) * (pX 2) * (pX 5) * (pX 7)^2 * (pX 8)) + (pC ((-100001/400000) : ℝ) * (pX 2) * (pX 5) * (pX 7) * (pX 8)) + (pC ((69999899999/400000000000) : ℝ) * (pX 2) * (pX 5) * (pX 8)) + (pC ((-3/40) : ℝ) * (pX 2) * (pX 6)^2 * (pX 8)) + (pC ((-3/4) : ℝ) * (pX 2) * (pX 6) * (pX 7) * (pX 8)) + (pC ((-125001/1000000) : ℝ) * (pX 2) * (pX 6) * (pX 8)) + (pC ((-5/2) : ℝ) * (pX 2) * (pX 7)^2 * (pX 8)) + (pC ((-100001/400000) : ℝ) * (pX 2) * (pX 7) * (pX 8)) + (pC ((-10000100001/400000000000) : ℝ) * (pX 2) * (pX 8)) + (pC (1 : ℝ) * (pX 3) * (pX 4)^3 * (pX 8)^2) + (pC ((3/4) : ℝ) * (pX 3) * (pX 4)^2 * (pX 5) * (pX 8)^2) + (pC ((3/2) : ℝ) * (pX 3) * (pX 4)^2 * (pX 8)^2) + (pC ((3/16) : ℝ) * (pX 3) * (pX 4) * (pX 5)^2 * (pX 8)^2) + (pC ((3/4) : ℝ) * (pX 3) * (pX 4) * (pX 5) * (pX 8)^2) + (pC (-10000 : ℝ) * (pX 3) * (pX 4) * (pX 7)^3 * (pX 8)) + (pC ((-100003/300) : ℝ) * (pX 3) * (pX 4) * (pX 7)^2 * (pX 8)) + (pC ((-10000600009/900000000) : ℝ) * (pX 3) * (pX 4) * (pX 7) * (pX 8)) + (pC ((3/4) : ℝ) * (pX 3) * (pX 4) * (pX 8)^2) + (pC ((-1000090002700027/2700000000000000) : ℝ) * (pX 3) * (pX 4) * (pX 8)) + (pC ((1/64) : ℝ) * (pX 3) * (pX 5)^3 * (pX 8)^2) + (pC ((3/32) : ℝ) * (pX 3) * (pX 5)^2 * (pX 8)^2) + (pC (-2500 : ℝ) * (pX 3) * (pX 5) * (pX 7)^3 * (pX 8)) + (pC ((-1/400) : ℝ) * (pX 3) * (pX 5) * (pX 7)^2 * (pX 8)) + (pC ((39999999999/400000000) : ℝ) * (pX 3) * (pX 5) * (pX 7) * (pX 8)) + (pC ((3/16) : ℝ) * (pX 3) * (pX 5) * (pX 8)^2) + (pC ((119999999999/400000000000000) : ℝ) * (pX 3) * (pX 5) * (pX 8)) + (pC (-500 : ℝ) * (pX 3) * (pX 6) * (pX 7)^2 * (pX 8)) + (pC ((-1/1000) : ℝ) * (pX 3) * (pX 6) * (pX 7) * (pX 8)) + (pC ((39999999997/2000000000) : ℝ) * (pX 3) * (pX 6) * (pX 8)) + (pC (-5000 : ℝ) * (pX 3) * (pX 7)^3 * (pX 8)) + (pC ((-1/200) : ℝ) * (pX 3) * (pX 7)^2 * (pX 8)) + (pC ((-1/200000000) : ℝ) * (pX 3) * (pX 7) * (pX 8)) + (pC ((1/8) : ℝ) * (pX 3) * (pX 8)^2) + (pC ((-1/200000000000000) : ℝ) * (pX 3) * (pX 8)) + (pC (1 : ℝ) * (pX 4)^2 * (pX 7) * (pX 8) * (pX 9)) + (pC ((1/2) : ℝ) * (pX 4) * (pX 5) * (pX 7) * (pX 8) * (pX 9)) + (pC (1 : ℝ) * (pX 4) * (pX 7) * (pX 8) * (pX 9)) + (pC ((1/16) : ℝ) * (pX 5)^2 * (pX 7) * (pX 8) * (pX 9)) + (pC ((1/4) : ℝ) * (pX 5) * (pX 7) * (pX 8) * (pX 9)) + (pC (-10000 : ℝ) * (pX 7)^4 * (pX 9)) + (pC ((1/4) : ℝ) * (pX 7) * (pX 8) * (pX 9))

def timedJets : Fin 5 → P := ![timedJet0,timedJet1,timedJet2,timedJet3,timedJet4]

def timedGradient0 : Fin 10 → P := ![(pC (1 : ℝ)),(pC (0 : ℝ)),(pC (0 : ℝ)),(pC (0 : ℝ)),(pC (0 : ℝ)),(pC (0 : ℝ)),(pC (0 : ℝ)),(pC (0 : ℝ)),(pC (0 : ℝ)),(pC (0 : ℝ))]

theorem timedGradientCorrect0 (x : Fin 10 → ℝ) (i : Fin 10) :
    MvPolynomial.eval x (MvPolynomial.pderiv i timedJet0) =
      MvPolynomial.eval x (timedGradient0 i) := by
  fin_cases i <;> norm_num [timedJet0,timedGradient0,pC,pX,
    MvPolynomial.pderiv_mul,MvPolynomial.pderiv_pow,MvPolynomial.pderiv_C,
    MvPolynomial.pderiv_X,Pi.single_apply,apply_ite,map_add,map_mul,map_pow] <;> ring

theorem timedRecurrence0 (x : Fin 10 → ℝ) :
    MvPolynomial.eval x (lie timedField timedJet0) =
      MvPolynomial.eval x timedJet1 := by
  simp only [lie,map_sum,map_mul]
  simp_rw [timedGradientCorrect0]
  norm_num [timedField,timedGradient0,timedJet1,pC,pX,
    Fin.sum_univ_succ,Fin.succ,map_add,map_mul,map_pow]
  all_goals ring
theorem timedDifferential0 (x : Fin 10 → ℝ) :
    fderiv ℝ (fun y => MvPolynomial.eval y timedJet0) x
      (fun i => MvPolynomial.eval x (timedField i)) =
        MvPolynomial.eval x timedJet1 := by
  rw [polynomial_field_derivative]
  exact timedRecurrence0 x

def timedGradient1 : Fin 10 → P := ![(pC (-10 : ℝ) * (pX 7)),(pC (0 : ℝ)),(pC (0 : ℝ)),(pC (10 : ℝ) * (pX 4) * (pX 8)) + (pC ((5/2) : ℝ) * (pX 5) * (pX 8)) + (pC (5 : ℝ) * (pX 8)),(pC (10 : ℝ) * (pX 3) * (pX 8)),(pC ((5/2) : ℝ) * (pX 3) * (pX 8)),(pC (0 : ℝ)),(pC (-10 : ℝ) * (pX 0)) + (pC (10 : ℝ) * (pX 9)),(pC (10 : ℝ) * (pX 3) * (pX 4)) + (pC ((5/2) : ℝ) * (pX 3) * (pX 5)) + (pC (5 : ℝ) * (pX 3)),(pC (10 : ℝ) * (pX 7))]

theorem timedGradientCorrect1 (x : Fin 10 → ℝ) (i : Fin 10) :
    MvPolynomial.eval x (MvPolynomial.pderiv i timedJet1) =
      MvPolynomial.eval x (timedGradient1 i) := by
  fin_cases i <;> norm_num [timedJet1,timedGradient1,pC,pX,
    MvPolynomial.pderiv_mul,MvPolynomial.pderiv_pow,MvPolynomial.pderiv_C,
    MvPolynomial.pderiv_X,Pi.single_apply,apply_ite,map_add,map_mul,map_pow] <;> ring

theorem timedRecurrence1 (x : Fin 10 → ℝ) :
    MvPolynomial.eval x (lie timedField timedJet1) =
      MvPolynomial.eval x timedJet2 := by
  simp only [lie,map_sum,map_mul]
  simp_rw [timedGradientCorrect1]
  norm_num [timedField,timedGradient1,timedJet2,pC,pX,
    Fin.sum_univ_succ,Fin.succ,map_add,map_mul,map_pow]
  all_goals ring
theorem timedDifferential1 (x : Fin 10 → ℝ) :
    fderiv ℝ (fun y => MvPolynomial.eval y timedJet1) x
      (fun i => MvPolynomial.eval x (timedField i)) =
        MvPolynomial.eval x timedJet2 := by
  rw [polynomial_field_derivative]
  exact timedRecurrence1 x

def timedGradient2 : Fin 10 → P := ![(pC ((1/10) : ℝ) * (pX 1) * (pX 4) * (pX 8)) + (pC ((1/40) : ℝ) * (pX 1) * (pX 5) * (pX 8)) + (pC ((1/20) : ℝ) * (pX 1) * (pX 8)) + (pC (100 : ℝ) * (pX 7)^2),(pC ((1/10) : ℝ) * (pX 0) * (pX 4) * (pX 8)) + (pC ((1/40) : ℝ) * (pX 0) * (pX 5) * (pX 8)) + (pC ((1/20) : ℝ) * (pX 0) * (pX 8)),(pC ((-1/10) : ℝ) * (pX 4)^2 * (pX 8)) + (pC ((-1/20) : ℝ) * (pX 4) * (pX 5) * (pX 8)) + (pC ((-1/10) : ℝ) * (pX 4) * (pX 8)) + (pC ((-1/160) : ℝ) * (pX 5)^2 * (pX 8)) + (pC ((-1/40) : ℝ) * (pX 5) * (pX 8)) + (pC ((-1/40) : ℝ) * (pX 8)),(pC (-100 : ℝ) * (pX 4) * (pX 7) * (pX 8)) + (pC ((-100003/30000) : ℝ) * (pX 4) * (pX 8)) + (pC (-25 : ℝ) * (pX 5) * (pX 7) * (pX 8)) + (pC ((-1/40000) : ℝ) * (pX 5) * (pX 8)) + (pC (-5 : ℝ) * (pX 6) * (pX 8)) + (pC (-50 : ℝ) * (pX 7) * (pX 8)) + (pC ((-1/20000) : ℝ) * (pX 8)),(pC ((1/10) : ℝ) * (pX 0) * (pX 1) * (pX 8)) + (pC ((-1/5) : ℝ) * (pX 2) * (pX 4) * (pX 8)) + (pC ((-1/20) : ℝ) * (pX 2) * (pX 5) * (pX 8)) + (pC ((-1/10) : ℝ) * (pX 2) * (pX 8)) + (pC (-100 : ℝ) * (pX 3) * (pX 7) * (pX 8)) + (pC ((-100003/30000) : ℝ) * (pX 3) * (pX 8)),(pC ((1/40) : ℝ) * (pX 0) * (pX 1) * (pX 8)) + (pC ((-1/20) : ℝ) * (pX 2) * (pX 4) * (pX 8)) + (pC ((-1/80) : ℝ) * (pX 2) * (pX 5) * (pX 8)) + (pC ((-1/40) : ℝ) * (pX 2) * (pX 8)) + (pC (-25 : ℝ) * (pX 3) * (pX 7) * (pX 8)) + (pC ((-1/40000) : ℝ) * (pX 3) * (pX 8)),(pC (-5 : ℝ) * (pX 3) * (pX 8)),(pC (200 : ℝ) * (pX 0) * (pX 7)) + (pC (-100 : ℝ) * (pX 3) * (pX 4) * (pX 8)) + (pC (-25 : ℝ) * (pX 3) * (pX 5) * (pX 8)) + (pC (-50 : ℝ) * (pX 3) * (pX 8)) + (pC (-200 : ℝ) * (pX 7) * (pX 9)),(pC ((1/10) : ℝ) * (pX 0) * (pX 1) * (pX 4)) + (pC ((1/40) : ℝ) * (pX 0) * (pX 1) * (pX 5)) + (pC ((1/20) : ℝ) * (pX 0) * (pX 1)) + (pC ((-1/10) : ℝ) * (pX 2) * (pX 4)^2) + (pC ((-1/20) : ℝ) * (pX 2) * (pX 4) * (pX 5)) + (pC ((-1/10) : ℝ) * (pX 2) * (pX 4)) + (pC ((-1/160) : ℝ) * (pX 2) * (pX 5)^2) + (pC ((-1/40) : ℝ) * (pX 2) * (pX 5)) + (pC ((-1/40) : ℝ) * (pX 2)) + (pC (-100 : ℝ) * (pX 3) * (pX 4) * (pX 7)) + (pC ((-100003/30000) : ℝ) * (pX 3) * (pX 4)) + (pC (-25 : ℝ) * (pX 3) * (pX 5) * (pX 7)) + (pC ((-1/40000) : ℝ) * (pX 3) * (pX 5)) + (pC (-5 : ℝ) * (pX 3) * (pX 6)) + (pC (-50 : ℝ) * (pX 3) * (pX 7)) + (pC ((-1/20000) : ℝ) * (pX 3)),(pC (-100 : ℝ) * (pX 7)^2)]

theorem timedGradientCorrect2 (x : Fin 10 → ℝ) (i : Fin 10) :
    MvPolynomial.eval x (MvPolynomial.pderiv i timedJet2) =
      MvPolynomial.eval x (timedGradient2 i) := by
  fin_cases i <;> norm_num [timedJet2,timedGradient2,pC,pX,
    MvPolynomial.pderiv_mul,MvPolynomial.pderiv_pow,MvPolynomial.pderiv_C,
    MvPolynomial.pderiv_X,Pi.single_apply,apply_ite,map_add,map_mul,map_pow] <;> ring

theorem timedRecurrence2 (x : Fin 10 → ℝ) :
    MvPolynomial.eval x (lie timedField timedJet2) =
      MvPolynomial.eval x timedJet3 := by
  simp only [lie,map_sum,map_mul]
  simp_rw [timedGradientCorrect2]
  norm_num [timedField,timedGradient2,timedJet3,pC,pX,
    Fin.sum_univ_succ,Fin.succ,map_add,map_mul,map_pow]
  all_goals ring
theorem timedDifferential2 (x : Fin 10 → ℝ) :
    fderiv ℝ (fun y => MvPolynomial.eval y timedJet2) x
      (fun i => MvPolynomial.eval x (timedField i)) =
        MvPolynomial.eval x timedJet3 := by
  rw [polynomial_field_derivative]
  exact timedRecurrence2 x

def timedGradient3 : Fin 10 → P := ![(pC (-2 : ℝ) * (pX 1) * (pX 4) * (pX 7) * (pX 8)) + (pC ((-500003/3000000) : ℝ) * (pX 1) * (pX 4) * (pX 8)) + (pC ((-1/2) : ℝ) * (pX 1) * (pX 5) * (pX 7) * (pX 8)) + (pC ((-100001/4000000) : ℝ) * (pX 1) * (pX 5) * (pX 8)) + (pC ((-1/10) : ℝ) * (pX 1) * (pX 6) * (pX 8)) + (pC (-1 : ℝ) * (pX 1) * (pX 7) * (pX 8)) + (pC ((-100001/2000000) : ℝ) * (pX 1) * (pX 8)) + (pC (-1000 : ℝ) * (pX 7)^3),(pC (-2 : ℝ) * (pX 0) * (pX 4) * (pX 7) * (pX 8)) + (pC ((-500003/3000000) : ℝ) * (pX 0) * (pX 4) * (pX 8)) + (pC ((-1/2) : ℝ) * (pX 0) * (pX 5) * (pX 7) * (pX 8)) + (pC ((-100001/4000000) : ℝ) * (pX 0) * (pX 5) * (pX 8)) + (pC ((-1/10) : ℝ) * (pX 0) * (pX 6) * (pX 8)) + (pC (-1 : ℝ) * (pX 0) * (pX 7) * (pX 8)) + (pC ((-100001/2000000) : ℝ) * (pX 0) * (pX 8)) + (pC (1 : ℝ) * (pX 3) * (pX 4)^2 * (pX 8)^2) + (pC ((1/2) : ℝ) * (pX 3) * (pX 4) * (pX 5) * (pX 8)^2) + (pC (1 : ℝ) * (pX 3) * (pX 4) * (pX 8)^2) + (pC ((1/16) : ℝ) * (pX 3) * (pX 5)^2 * (pX 8)^2) + (pC ((1/4) : ℝ) * (pX 3) * (pX 5) * (pX 8)^2) + (pC ((1/4) : ℝ) * (pX 3) * (pX 8)^2) + (pC (1 : ℝ) * (pX 4) * (pX 7) * (pX 8) * (pX 9)) + (pC ((1/4) : ℝ) * (pX 5) * (pX 7) * (pX 8) * (pX 9)) + (pC ((1/2) : ℝ) * (pX 7) * (pX 8) * (pX 9)),(pC (1 : ℝ) * (pX 4)^2 * (pX 7) * (pX 8)) + (pC ((200001/1000000) : ℝ) * (pX 4)^2 * (pX 8)) + (pC ((1/2) : ℝ) * (pX 4) * (pX 5) * (pX 7) * (pX 8)) + (pC ((150001/2000000) : ℝ) * (pX 4) * (pX 5) * (pX 8)) + (pC ((3/20) : ℝ) * (pX 4) * (pX 6) * (pX 8)) + (pC (1 : ℝ) * (pX 4) * (pX 7) * (pX 8)) + (pC ((150001/1000000) : ℝ) * (pX 4) * (pX 8)) + (pC ((1/16) : ℝ) * (pX 5)^2 * (pX 7) * (pX 8)) + (pC ((100001/16000000) : ℝ) * (pX 5)^2 * (pX 8)) + (pC ((3/80) : ℝ) * (pX 5) * (pX 6) * (pX 8)) + (pC ((1/4) : ℝ) * (pX 5) * (pX 7) * (pX 8)) + (pC ((100001/4000000) : ℝ) * (pX 5) * (pX 8)) + (pC ((3/40) : ℝ) * (pX 6) * (pX 8)) + (pC ((1/4) : ℝ) * (pX 7) * (pX 8)) + (pC ((100001/4000000) : ℝ) * (pX 8)),(pC (1 : ℝ) * (pX 1) * (pX 4)^2 * (pX 8)^2) + (pC ((1/2) : ℝ) * (pX 1) * (pX 4) * (pX 5) * (pX 8)^2) + (pC (1 : ℝ) * (pX 1) * (pX 4) * (pX 8)^2) + (pC ((1/16) : ℝ) * (pX 1) * (pX 5)^2 * (pX 8)^2) + (pC ((1/4) : ℝ) * (pX 1) * (pX 5) * (pX 8)^2) + (pC ((1/4) : ℝ) * (pX 1) * (pX 8)^2) + (pC (1000 : ℝ) * (pX 4) * (pX 7)^2 * (pX 8)) + (pC ((100003/3000) : ℝ) * (pX 4) * (pX 7) * (pX 8)) + (pC ((10000600009/9000000000) : ℝ) * (pX 4) * (pX 8)) + (pC (250 : ℝ) * (pX 5) * (pX 7)^2 * (pX 8)) + (pC ((1/4000) : ℝ) * (pX 5) * (pX 7) * (pX 8)) + (pC ((-39999999999/4000000000) : ℝ) * (pX 5) * (pX 8)) + (pC (50 : ℝ) * (pX 6) * (pX 7) * (pX 8)) + (pC ((1/10000) : ℝ) * (pX 6) * (pX 8)) + (pC (500 : ℝ) * (pX 7)^2 * (pX 8)) + (pC ((1/2000) : ℝ) * (pX 7) * (pX 8)) + (pC ((1/2000000000) : ℝ) * (pX 8)),(pC (-2 : ℝ) * (pX 0) * (pX 1) * (pX 7) * (pX 8)) + (pC ((-500003/3000000) : ℝ) * (pX 0) * (pX 1) * (pX 8)) + (pC (2 : ℝ) * (pX 1) * (pX 3) * (pX 4) * (pX 8)^2) + (pC ((1/2) : ℝ) * (pX 1) * (pX 3) * (pX 5) * (pX 8)^2) + (pC (1 : ℝ) * (pX 1) * (pX 3) * (pX 8)^2) + (pC (1 : ℝ) * (pX 1) * (pX 7) * (pX 8) * (pX 9)) + (pC (2 : ℝ) * (pX 2) * (pX 4) * (pX 7) * (pX 8)) + (pC ((200001/500000) : ℝ) * (pX 2) * (pX 4) * (pX 8)) + (pC ((1/2) : ℝ) * (pX 2) * (pX 5) * (pX 7) * (pX 8)) + (pC ((150001/2000000) : ℝ) * (pX 2) * (pX 5) * (pX 8)) + (pC ((3/20) : ℝ) * (pX 2) * (pX 6) * (pX 8)) + (pC (1 : ℝ) * (pX 2) * (pX 7) * (pX 8)) + (pC ((150001/1000000) : ℝ) * (pX 2) * (pX 8)) + (pC (1000 : ℝ) * (pX 3) * (pX 7)^2 * (pX 8)) + (pC ((100003/3000) : ℝ) * (pX 3) * (pX 7) * (pX 8)) + (pC ((10000600009/9000000000) : ℝ) * (pX 3) * (pX 8)),(pC ((-1/2) : ℝ) * (pX 0) * (pX 1) * (pX 7) * (pX 8)) + (pC ((-100001/4000000) : ℝ) * (pX 0) * (pX 1) * (pX 8)) + (pC ((1/2) : ℝ) * (pX 1) * (pX 3) * (pX 4) * (pX 8)^2) + (pC ((1/8) : ℝ) * (pX 1) * (pX 3) * (pX 5) * (pX 8)^2) + (pC ((1/4) : ℝ) * (pX 1) * (pX 3) * (pX 8)^2) + (pC ((1/4) : ℝ) * (pX 1) * (pX 7) * (pX 8) * (pX 9)) + (pC ((1/2) : ℝ) * (pX 2) * (pX 4) * (pX 7) * (pX 8)) + (pC ((150001/2000000) : ℝ) * (pX 2) * (pX 4) * (pX 8)) + (pC ((1/8) : ℝ) * (pX 2) * (pX 5) * (pX 7) * (pX 8)) + (pC ((100001/8000000) : ℝ) * (pX 2) * (pX 5) * (pX 8)) + (pC ((3/80) : ℝ) * (pX 2) * (pX 6) * (pX 8)) + (pC ((1/4) : ℝ) * (pX 2) * (pX 7) * (pX 8)) + (pC ((100001/4000000) : ℝ) * (pX 2) * (pX 8)) + (pC (250 : ℝ) * (pX 3) * (pX 7)^2 * (pX 8)) + (pC ((1/4000) : ℝ) * (pX 3) * (pX 7) * (pX 8)) + (pC ((-39999999999/4000000000) : ℝ) * (pX 3) * (pX 8)),(pC ((-1/10) : ℝ) * (pX 0) * (pX 1) * (pX 8)) + (pC ((3/20) : ℝ) * (pX 2) * (pX 4) * (pX 8)) + (pC ((3/80) : ℝ) * (pX 2) * (pX 5) * (pX 8)) + (pC ((3/40) : ℝ) * (pX 2) * (pX 8)) + (pC (50 : ℝ) * (pX 3) * (pX 7) * (pX 8)) + (pC ((1/10000) : ℝ) * (pX 3) * (pX 8)),(pC (-2 : ℝ) * (pX 0) * (pX 1) * (pX 4) * (pX 8)) + (pC ((-1/2) : ℝ) * (pX 0) * (pX 1) * (pX 5) * (pX 8)) + (pC (-1 : ℝ) * (pX 0) * (pX 1) * (pX 8)) + (pC (-3000 : ℝ) * (pX 0) * (pX 7)^2) + (pC (1 : ℝ) * (pX 1) * (pX 4) * (pX 8) * (pX 9)) + (pC ((1/4) : ℝ) * (pX 1) * (pX 5) * (pX 8) * (pX 9)) + (pC ((1/2) : ℝ) * (pX 1) * (pX 8) * (pX 9)) + (pC (1 : ℝ) * (pX 2) * (pX 4)^2 * (pX 8)) + (pC ((1/2) : ℝ) * (pX 2) * (pX 4) * (pX 5) * (pX 8)) + (pC (1 : ℝ) * (pX 2) * (pX 4) * (pX 8)) + (pC ((1/16) : ℝ) * (pX 2) * (pX 5)^2 * (pX 8)) + (pC ((1/4) : ℝ) * (pX 2) * (pX 5) * (pX 8)) + (pC ((1/4) : ℝ) * (pX 2) * (pX 8)) + (pC (2000 : ℝ) * (pX 3) * (pX 4) * (pX 7) * (pX 8)) + (pC ((100003/3000) : ℝ) * (pX 3) * (pX 4) * (pX 8)) + (pC (500 : ℝ) * (pX 3) * (pX 5) * (pX 7) * (pX 8)) + (pC ((1/4000) : ℝ) * (pX 3) * (pX 5) * (pX 8)) + (pC (50 : ℝ) * (pX 3) * (pX 6) * (pX 8)) + (pC (1000 : ℝ) * (pX 3) * (pX 7) * (pX 8)) + (pC ((1/2000) : ℝ) * (pX 3) * (pX 8)) + (pC (3000 : ℝ) * (pX 7)^2 * (pX 9)),(pC (-2 : ℝ) * (pX 0) * (pX 1) * (pX 4) * (pX 7)) + (pC ((-500003/3000000) : ℝ) * (pX 0) * (pX 1) * (pX 4)) + (pC ((-1/2) : ℝ) * (pX 0) * (pX 1) * (pX 5) * (pX 7)) + (pC ((-100001/4000000) : ℝ) * (pX 0) * (pX 1) * (pX 5)) + (pC ((-1/10) : ℝ) * (pX 0) * (pX 1) * (pX 6)) + (pC (-1 : ℝ) * (pX 0) * (pX 1) * (pX 7)) + (pC ((-100001/2000000) : ℝ) * (pX 0) * (pX 1)) + (pC (2 : ℝ) * (pX 1) * (pX 3) * (pX 4)^2 * (pX 8)) + (pC (1 : ℝ) * (pX 1) * (pX 3) * (pX 4) * (pX 5) * (pX 8)) + (pC (2 : ℝ) * (pX 1) * (pX 3) * (pX 4) * (pX 8)) + (pC ((1/8) : ℝ) * (pX 1) * (pX 3) * (pX 5)^2 * (pX 8)) + (pC ((1/2) : ℝ) * (pX 1) * (pX 3) * (pX 5) * (pX 8)) + (pC ((1/2) : ℝ) * (pX 1) * (pX 3) * (pX 8)) + (pC (1 : ℝ) * (pX 1) * (pX 4) * (pX 7) * (pX 9)) + (pC ((1/4) : ℝ) * (pX 1) * (pX 5) * (pX 7) * (pX 9)) + (pC ((1/2) : ℝ) * (pX 1) * (pX 7) * (pX 9)) + (pC (1 : ℝ) * (pX 2) * (pX 4)^2 * (pX 7)) + (pC ((200001/1000000) : ℝ) * (pX 2) * (pX 4)^2) + (pC ((1/2) : ℝ) * (pX 2) * (pX 4) * (pX 5) * (pX 7)) + (pC ((150001/2000000) : ℝ) * (pX 2) * (pX 4) * (pX 5)) + (pC ((3/20) : ℝ) * (pX 2) * (pX 4) * (pX 6)) + (pC (1 : ℝ) * (pX 2) * (pX 4) * (pX 7)) + (pC ((150001/1000000) : ℝ) * (pX 2) * (pX 4)) + (pC ((1/16) : ℝ) * (pX 2) * (pX 5)^2 * (pX 7)) + (pC ((100001/16000000) : ℝ) * (pX 2) * (pX 5)^2) + (pC ((3/80) : ℝ) * (pX 2) * (pX 5) * (pX 6)) + (pC ((1/4) : ℝ) * (pX 2) * (pX 5) * (pX 7)) + (pC ((100001/4000000) : ℝ) * (pX 2) * (pX 5)) + (pC ((3/40) : ℝ) * (pX 2) * (pX 6)) + (pC ((1/4) : ℝ) * (pX 2) * (pX 7)) + (pC ((100001/4000000) : ℝ) * (pX 2)) + (pC (1000 : ℝ) * (pX 3) * (pX 4) * (pX 7)^2) + (pC ((100003/3000) : ℝ) * (pX 3) * (pX 4) * (pX 7)) + (pC ((10000600009/9000000000) : ℝ) * (pX 3) * (pX 4)) + (pC (250 : ℝ) * (pX 3) * (pX 5) * (pX 7)^2) + (pC ((1/4000) : ℝ) * (pX 3) * (pX 5) * (pX 7)) + (pC ((-39999999999/4000000000) : ℝ) * (pX 3) * (pX 5)) + (pC (50 : ℝ) * (pX 3) * (pX 6) * (pX 7)) + (pC ((1/10000) : ℝ) * (pX 3) * (pX 6)) + (pC (500 : ℝ) * (pX 3) * (pX 7)^2) + (pC ((1/2000) : ℝ) * (pX 3) * (pX 7)) + (pC ((1/2000000000) : ℝ) * (pX 3)),(pC (1 : ℝ) * (pX 1) * (pX 4) * (pX 7) * (pX 8)) + (pC ((1/4) : ℝ) * (pX 1) * (pX 5) * (pX 7) * (pX 8)) + (pC ((1/2) : ℝ) * (pX 1) * (pX 7) * (pX 8)) + (pC (1000 : ℝ) * (pX 7)^3)]

theorem timedGradientCorrect3 (x : Fin 10 → ℝ) (i : Fin 10) :
    MvPolynomial.eval x (MvPolynomial.pderiv i timedJet3) =
      MvPolynomial.eval x (timedGradient3 i) := by
  fin_cases i <;> norm_num [timedJet3,timedGradient3,pC,pX,
    MvPolynomial.pderiv_mul,MvPolynomial.pderiv_pow,MvPolynomial.pderiv_C,
    MvPolynomial.pderiv_X,Pi.single_apply,apply_ite,map_add,map_mul,map_pow] <;> ring

theorem timedRecurrence3 (x : Fin 10 → ℝ) :
    MvPolynomial.eval x (lie timedField timedJet3) =
      MvPolynomial.eval x timedJet4 := by
  simp only [lie,map_sum,map_mul]
  simp_rw [timedGradientCorrect3]
  norm_num [timedField,timedGradient3,timedJet4,pC,pX,
    Fin.sum_univ_succ,Fin.succ,map_add,map_mul,map_pow]
  all_goals ring
theorem timedDifferential3 (x : Fin 10 → ℝ) :
    fderiv ℝ (fun y => MvPolynomial.eval y timedJet3) x
      (fun i => MvPolynomial.eval x (timedField i)) =
        MvPolynomial.eval x timedJet4 := by
  rw [polynomial_field_derivative]
  exact timedRecurrence3 x

def timedMatrix (alpha gamma u0 : ℝ) : Matrix (Fin 5) (Fin 5) ℝ :=
  !![1,0,0,0,0;
  (-10 * alpha),0,0,(5 * gamma),0;
  ((100 * (alpha)^2) + ((1/40) * gamma)),((1/20) * gamma * u0),((-1/40) * gamma),(((-100001/20000) * gamma) + (-50 * alpha * gamma)),((-1/20) * gamma * u0);
  ((-1000 * (alpha)^3) + ((-300001/4000000) * gamma) + ((-1/2) * alpha * gamma)),(((-300001/2000000) * gamma * u0) + ((-1/2) * alpha * gamma * u0)),(((400001/4000000) * gamma) + ((1/4) * alpha * gamma)),(((1/8) * (gamma)^2) + ((200001/2000000000) * gamma) + (500 * gamma * (alpha)^2) + ((100001/2000) * alpha * gamma)),(((1300003/6000000) * gamma * u0) + ((1/2) * alpha * gamma * u0));
  ((10000 * (alpha)^4) + ((1/1600) * (gamma)^2) + ((50000400001/400000000000) * gamma) + ((15/2) * gamma * (alpha)^2) + ((350001/200000) * alpha * gamma)),(((1/800) * u0 * (gamma)^2) + ((40000400001/200000000000) * gamma * u0) + (5 * gamma * u0 * (alpha)^2) + ((300001/200000) * alpha * gamma * u0)),(((-90000500001/400000000000) * gamma) + ((-1/1600) * (gamma)^2) + ((-400001/400000) * alpha * gamma) + ((-5/2) * gamma * (alpha)^2)),(((-250001/400000) * (gamma)^2) + ((3999999999699999/200000000000000) * gamma) + (-5000 * gamma * (alpha)^3) + ((-200001/200000000) * alpha * gamma) + ((-100001/200) * gamma * (alpha)^2) + ((-5/2) * alpha * (gamma)^2)),(((-670004800009/1800000000000) * gamma * u0) + ((-1/800) * u0 * (gamma)^2) + (-5 * gamma * u0 * (alpha)^2) + ((-1300003/600000) * alpha * gamma * u0))]
def timedJacobian (alpha gamma u0 : ℝ) : Matrix (Fin 5) (Fin 5) ℝ := fun i j =>
  MvPolynomial.eval (point alpha gamma u0) (MvPolynomial.pderiv (⟨j.val, by omega⟩ : Fin 10) (timedJets i))
theorem timedJacobianDerived (alpha gamma u0 : ℝ) :
    timedJacobian alpha gamma u0 = timedMatrix alpha gamma u0 := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    norm_num [timedJacobian, timedMatrix, timedJets,pC,pX,
      timedJet0,timedJet1,timedJet2,timedJet3,timedJet4, point,
      MvPolynomial.pderiv_mul, MvPolynomial.pderiv_pow, MvPolynomial.pderiv_C,
      MvPolynomial.pderiv_X, Pi.single_apply, apply_ite, map_add, map_mul, map_pow] <;> ring
theorem timedJacobianIsDerivative (alpha gamma u0 : ℝ) (i j : Fin 5) :
    fderiv ℝ (fun x => MvPolynomial.eval x (timedJets i)) (point alpha gamma u0)
      (Pi.single (⟨j.val, by omega⟩ : Fin 10) 1) = timedMatrix alpha gamma u0 i j := by
  rw [polynomial_coordinate_derivative]
  exact congrFun (congrFun (timedJacobianDerived alpha gamma u0) i) j

def frozenField : Fin 10 → P := ![(pC (-10 : ℝ) * (pX 0) * (pX 7)) + (pC (10 : ℝ) * (pX 3) * (pX 4) * (pX 8)) + (pC (5 : ℝ) * (pX 3) * (pX 8)) + (pC (10 : ℝ) * (pX 7) * (pX 9)),
  (pC (-1 : ℝ) * (pX 1)) + (pC (1 : ℝ) * (pX 4)) + (pC ((1/2) : ℝ)),
  (pC (1 : ℝ) * (pX 0)) + (pC (-1 : ℝ) * (pX 2)),
  (pC ((1/100) : ℝ) * (pX 0) * (pX 1)) + (pC ((-1/100) : ℝ) * (pX 2) * (pX 4)) + (pC ((-1/200) : ℝ) * (pX 2)) + (pC ((-1/100000) : ℝ) * (pX 3)),
  (pC ((-1/3) : ℝ) * (pX 4)),
  (pC (0 : ℝ)),
  (pC (0 : ℝ)),
  (pC (0 : ℝ)),
  (pC (0 : ℝ)),
  (pC (0 : ℝ))]

def frozenJet0 : P := (pC (1 : ℝ) * (pX 0))

def frozenJet1 : P := (pC (-10 : ℝ) * (pX 0) * (pX 7)) + (pC (10 : ℝ) * (pX 3) * (pX 4) * (pX 8)) + (pC (5 : ℝ) * (pX 3) * (pX 8)) + (pC (10 : ℝ) * (pX 7) * (pX 9))

def frozenJet2 : P := (pC ((1/10) : ℝ) * (pX 0) * (pX 1) * (pX 4) * (pX 8)) + (pC ((1/20) : ℝ) * (pX 0) * (pX 1) * (pX 8)) + (pC (100 : ℝ) * (pX 0) * (pX 7)^2) + (pC ((-1/10) : ℝ) * (pX 2) * (pX 4)^2 * (pX 8)) + (pC ((-1/10) : ℝ) * (pX 2) * (pX 4) * (pX 8)) + (pC ((-1/40) : ℝ) * (pX 2) * (pX 8)) + (pC (-100 : ℝ) * (pX 3) * (pX 4) * (pX 7) * (pX 8)) + (pC ((-100003/30000) : ℝ) * (pX 3) * (pX 4) * (pX 8)) + (pC (-50 : ℝ) * (pX 3) * (pX 7) * (pX 8)) + (pC ((-1/20000) : ℝ) * (pX 3) * (pX 8)) + (pC (-100 : ℝ) * (pX 7)^2 * (pX 9))

def frozenJet3 : P := (pC (-2 : ℝ) * (pX 0) * (pX 1) * (pX 4) * (pX 7) * (pX 8)) + (pC ((-500003/3000000) : ℝ) * (pX 0) * (pX 1) * (pX 4) * (pX 8)) + (pC (-1 : ℝ) * (pX 0) * (pX 1) * (pX 7) * (pX 8)) + (pC ((-100001/2000000) : ℝ) * (pX 0) * (pX 1) * (pX 8)) + (pC (-1000 : ℝ) * (pX 0) * (pX 7)^3) + (pC (1 : ℝ) * (pX 1) * (pX 3) * (pX 4)^2 * (pX 8)^2) + (pC (1 : ℝ) * (pX 1) * (pX 3) * (pX 4) * (pX 8)^2) + (pC ((1/4) : ℝ) * (pX 1) * (pX 3) * (pX 8)^2) + (pC (1 : ℝ) * (pX 1) * (pX 4) * (pX 7) * (pX 8) * (pX 9)) + (pC ((1/2) : ℝ) * (pX 1) * (pX 7) * (pX 8) * (pX 9)) + (pC (1 : ℝ) * (pX 2) * (pX 4)^2 * (pX 7) * (pX 8)) + (pC ((200001/1000000) : ℝ) * (pX 2) * (pX 4)^2 * (pX 8)) + (pC (1 : ℝ) * (pX 2) * (pX 4) * (pX 7) * (pX 8)) + (pC ((150001/1000000) : ℝ) * (pX 2) * (pX 4) * (pX 8)) + (pC ((1/4) : ℝ) * (pX 2) * (pX 7) * (pX 8)) + (pC ((100001/4000000) : ℝ) * (pX 2) * (pX 8)) + (pC (1000 : ℝ) * (pX 3) * (pX 4) * (pX 7)^2 * (pX 8)) + (pC ((100003/3000) : ℝ) * (pX 3) * (pX 4) * (pX 7) * (pX 8)) + (pC ((10000600009/9000000000) : ℝ) * (pX 3) * (pX 4) * (pX 8)) + (pC (500 : ℝ) * (pX 3) * (pX 7)^2 * (pX 8)) + (pC ((1/2000) : ℝ) * (pX 3) * (pX 7) * (pX 8)) + (pC ((1/2000000000) : ℝ) * (pX 3) * (pX 8)) + (pC (1000 : ℝ) * (pX 7)^3 * (pX 9))

def frozenJet4 : P := (pC ((1/100) : ℝ) * (pX 0) * (pX 1)^2 * (pX 4)^2 * (pX 8)^2) + (pC ((1/100) : ℝ) * (pX 0) * (pX 1)^2 * (pX 4) * (pX 8)^2) + (pC ((1/400) : ℝ) * (pX 0) * (pX 1)^2 * (pX 8)^2) + (pC (30 : ℝ) * (pX 0) * (pX 1) * (pX 4) * (pX 7)^2 * (pX 8)) + (pC ((700003/150000) : ℝ) * (pX 0) * (pX 1) * (pX 4) * (pX 7) * (pX 8)) + (pC ((70000600003/300000000000) : ℝ) * (pX 0) * (pX 1) * (pX 4) * (pX 8)) + (pC (15 : ℝ) * (pX 0) * (pX 1) * (pX 7)^2 * (pX 8)) + (pC ((150001/100000) : ℝ) * (pX 0) * (pX 1) * (pX 7) * (pX 8)) + (pC ((10000100001/200000000000) : ℝ) * (pX 0) * (pX 1) * (pX 8)) + (pC (-1 : ℝ) * (pX 0) * (pX 4)^2 * (pX 7) * (pX 8)) + (pC ((1/30) : ℝ) * (pX 0) * (pX 4)^2 * (pX 8)) + (pC (-1 : ℝ) * (pX 0) * (pX 4) * (pX 7) * (pX 8)) + (pC ((1/60) : ℝ) * (pX 0) * (pX 4) * (pX 8)) + (pC (10000 : ℝ) * (pX 0) * (pX 7)^4) + (pC ((-1/4) : ℝ) * (pX 0) * (pX 7) * (pX 8)) + (pC ((-1/100) : ℝ) * (pX 1) * (pX 2) * (pX 4)^3 * (pX 8)^2) + (pC ((-3/200) : ℝ) * (pX 1) * (pX 2) * (pX 4)^2 * (pX 8)^2) + (pC ((-3/400) : ℝ) * (pX 1) * (pX 2) * (pX 4) * (pX 8)^2) + (pC ((-1/800) : ℝ) * (pX 1) * (pX 2) * (pX 8)^2) + (pC (-20 : ℝ) * (pX 1) * (pX 3) * (pX 4)^2 * (pX 7) * (pX 8)^2) + (pC ((-500003/150000) : ℝ) * (pX 1) * (pX 3) * (pX 4)^2 * (pX 8)^2) + (pC (-20 : ℝ) * (pX 1) * (pX 3) * (pX 4) * (pX 7) * (pX 8)^2) + (pC ((-400003/150000) : ℝ) * (pX 1) * (pX 3) * (pX 4) * (pX 8)^2) + (pC (-5 : ℝ) * (pX 1) * (pX 3) * (pX 7) * (pX 8)^2) + (pC ((-100001/200000) : ℝ) * (pX 1) * (pX 3) * (pX 8)^2) + (pC (-20 : ℝ) * (pX 1) * (pX 4) * (pX 7)^2 * (pX 8) * (pX 9)) + (pC ((-300001/100000) : ℝ) * (pX 1) * (pX 4) * (pX 7) * (pX 8) * (pX 9)) + (pC (-10 : ℝ) * (pX 1) * (pX 7)^2 * (pX 8) * (pX 9)) + (pC ((-200001/200000) : ℝ) * (pX 1) * (pX 7) * (pX 8) * (pX 9)) + (pC (-10 : ℝ) * (pX 2) * (pX 4)^2 * (pX 7)^2 * (pX 8)) + (pC ((-200001/100000) : ℝ) * (pX 2) * (pX 4)^2 * (pX 7) * (pX 8)) + (pC ((-310002100009/900000000000) : ℝ) * (pX 2) * (pX 4)^2 * (pX 8)) + (pC (-10 : ℝ) * (pX 2) * (pX 4) * (pX 7)^2 * (pX 8)) + (pC ((-150001/100000) : ℝ) * (pX 2) * (pX 4) * (pX 7) * (pX 8)) + (pC ((-185001500009/900000000000) : ℝ) * (pX 2) * (pX 4) * (pX 8)) + (pC ((-5/2) : ℝ) * (pX 2) * (pX 7)^2 * (pX 8)) + (pC ((-100001/400000) : ℝ) * (pX 2) * (pX 7) * (pX 8)) + (pC ((-10000100001/400000000000) : ℝ) * (pX 2) * (pX 8)) + (pC (1 : ℝ) * (pX 3) * (pX 4)^3 * (pX 8)^2) + (pC ((3/2) : ℝ) * (pX 3) * (pX 4)^2 * (pX 8)^2) + (pC (-10000 : ℝ) * (pX 3) * (pX 4) * (pX 7)^3 * (pX 8)) + (pC ((-100003/300) : ℝ) * (pX 3) * (pX 4) * (pX 7)^2 * (pX 8)) + (pC ((-10000600009/900000000) : ℝ) * (pX 3) * (pX 4) * (pX 7) * (pX 8)) + (pC ((3/4) : ℝ) * (pX 3) * (pX 4) * (pX 8)^2) + (pC ((-1000090002700027/2700000000000000) : ℝ) * (pX 3) * (pX 4) * (pX 8)) + (pC (-5000 : ℝ) * (pX 3) * (pX 7)^3 * (pX 8)) + (pC ((-1/200) : ℝ) * (pX 3) * (pX 7)^2 * (pX 8)) + (pC ((-1/200000000) : ℝ) * (pX 3) * (pX 7) * (pX 8)) + (pC ((1/8) : ℝ) * (pX 3) * (pX 8)^2) + (pC ((-1/200000000000000) : ℝ) * (pX 3) * (pX 8)) + (pC (1 : ℝ) * (pX 4)^2 * (pX 7) * (pX 8) * (pX 9)) + (pC (1 : ℝ) * (pX 4) * (pX 7) * (pX 8) * (pX 9)) + (pC (-10000 : ℝ) * (pX 7)^4 * (pX 9)) + (pC ((1/4) : ℝ) * (pX 7) * (pX 8) * (pX 9))

def frozenJets : Fin 5 → P := ![frozenJet0,frozenJet1,frozenJet2,frozenJet3,frozenJet4]

def frozenGradient0 : Fin 10 → P := ![(pC (1 : ℝ)),(pC (0 : ℝ)),(pC (0 : ℝ)),(pC (0 : ℝ)),(pC (0 : ℝ)),(pC (0 : ℝ)),(pC (0 : ℝ)),(pC (0 : ℝ)),(pC (0 : ℝ)),(pC (0 : ℝ))]

theorem frozenGradientCorrect0 (x : Fin 10 → ℝ) (i : Fin 10) :
    MvPolynomial.eval x (MvPolynomial.pderiv i frozenJet0) =
      MvPolynomial.eval x (frozenGradient0 i) := by
  fin_cases i <;> norm_num [frozenJet0,frozenGradient0,pC,pX,
    MvPolynomial.pderiv_mul,MvPolynomial.pderiv_pow,MvPolynomial.pderiv_C,
    MvPolynomial.pderiv_X,Pi.single_apply,apply_ite,map_add,map_mul,map_pow] <;> ring

theorem frozenRecurrence0 (x : Fin 10 → ℝ) :
    MvPolynomial.eval x (lie frozenField frozenJet0) =
      MvPolynomial.eval x frozenJet1 := by
  simp only [lie,map_sum,map_mul]
  simp_rw [frozenGradientCorrect0]
  norm_num [frozenField,frozenGradient0,frozenJet1,pC,pX,
    Fin.sum_univ_succ,Fin.succ,map_add,map_mul,map_pow]
  all_goals ring
theorem frozenDifferential0 (x : Fin 10 → ℝ) :
    fderiv ℝ (fun y => MvPolynomial.eval y frozenJet0) x
      (fun i => MvPolynomial.eval x (frozenField i)) =
        MvPolynomial.eval x frozenJet1 := by
  rw [polynomial_field_derivative]
  exact frozenRecurrence0 x

def frozenGradient1 : Fin 10 → P := ![(pC (-10 : ℝ) * (pX 7)),(pC (0 : ℝ)),(pC (0 : ℝ)),(pC (10 : ℝ) * (pX 4) * (pX 8)) + (pC (5 : ℝ) * (pX 8)),(pC (10 : ℝ) * (pX 3) * (pX 8)),(pC (0 : ℝ)),(pC (0 : ℝ)),(pC (-10 : ℝ) * (pX 0)) + (pC (10 : ℝ) * (pX 9)),(pC (10 : ℝ) * (pX 3) * (pX 4)) + (pC (5 : ℝ) * (pX 3)),(pC (10 : ℝ) * (pX 7))]

theorem frozenGradientCorrect1 (x : Fin 10 → ℝ) (i : Fin 10) :
    MvPolynomial.eval x (MvPolynomial.pderiv i frozenJet1) =
      MvPolynomial.eval x (frozenGradient1 i) := by
  fin_cases i <;> norm_num [frozenJet1,frozenGradient1,pC,pX,
    MvPolynomial.pderiv_mul,MvPolynomial.pderiv_pow,MvPolynomial.pderiv_C,
    MvPolynomial.pderiv_X,Pi.single_apply,apply_ite,map_add,map_mul,map_pow] <;> ring

theorem frozenRecurrence1 (x : Fin 10 → ℝ) :
    MvPolynomial.eval x (lie frozenField frozenJet1) =
      MvPolynomial.eval x frozenJet2 := by
  simp only [lie,map_sum,map_mul]
  simp_rw [frozenGradientCorrect1]
  norm_num [frozenField,frozenGradient1,frozenJet2,pC,pX,
    Fin.sum_univ_succ,Fin.succ,map_add,map_mul,map_pow]
  all_goals ring
theorem frozenDifferential1 (x : Fin 10 → ℝ) :
    fderiv ℝ (fun y => MvPolynomial.eval y frozenJet1) x
      (fun i => MvPolynomial.eval x (frozenField i)) =
        MvPolynomial.eval x frozenJet2 := by
  rw [polynomial_field_derivative]
  exact frozenRecurrence1 x

def frozenGradient2 : Fin 10 → P := ![(pC ((1/10) : ℝ) * (pX 1) * (pX 4) * (pX 8)) + (pC ((1/20) : ℝ) * (pX 1) * (pX 8)) + (pC (100 : ℝ) * (pX 7)^2),(pC ((1/10) : ℝ) * (pX 0) * (pX 4) * (pX 8)) + (pC ((1/20) : ℝ) * (pX 0) * (pX 8)),(pC ((-1/10) : ℝ) * (pX 4)^2 * (pX 8)) + (pC ((-1/10) : ℝ) * (pX 4) * (pX 8)) + (pC ((-1/40) : ℝ) * (pX 8)),(pC (-100 : ℝ) * (pX 4) * (pX 7) * (pX 8)) + (pC ((-100003/30000) : ℝ) * (pX 4) * (pX 8)) + (pC (-50 : ℝ) * (pX 7) * (pX 8)) + (pC ((-1/20000) : ℝ) * (pX 8)),(pC ((1/10) : ℝ) * (pX 0) * (pX 1) * (pX 8)) + (pC ((-1/5) : ℝ) * (pX 2) * (pX 4) * (pX 8)) + (pC ((-1/10) : ℝ) * (pX 2) * (pX 8)) + (pC (-100 : ℝ) * (pX 3) * (pX 7) * (pX 8)) + (pC ((-100003/30000) : ℝ) * (pX 3) * (pX 8)),(pC (0 : ℝ)),(pC (0 : ℝ)),(pC (200 : ℝ) * (pX 0) * (pX 7)) + (pC (-100 : ℝ) * (pX 3) * (pX 4) * (pX 8)) + (pC (-50 : ℝ) * (pX 3) * (pX 8)) + (pC (-200 : ℝ) * (pX 7) * (pX 9)),(pC ((1/10) : ℝ) * (pX 0) * (pX 1) * (pX 4)) + (pC ((1/20) : ℝ) * (pX 0) * (pX 1)) + (pC ((-1/10) : ℝ) * (pX 2) * (pX 4)^2) + (pC ((-1/10) : ℝ) * (pX 2) * (pX 4)) + (pC ((-1/40) : ℝ) * (pX 2)) + (pC (-100 : ℝ) * (pX 3) * (pX 4) * (pX 7)) + (pC ((-100003/30000) : ℝ) * (pX 3) * (pX 4)) + (pC (-50 : ℝ) * (pX 3) * (pX 7)) + (pC ((-1/20000) : ℝ) * (pX 3)),(pC (-100 : ℝ) * (pX 7)^2)]

theorem frozenGradientCorrect2 (x : Fin 10 → ℝ) (i : Fin 10) :
    MvPolynomial.eval x (MvPolynomial.pderiv i frozenJet2) =
      MvPolynomial.eval x (frozenGradient2 i) := by
  fin_cases i <;> norm_num [frozenJet2,frozenGradient2,pC,pX,
    MvPolynomial.pderiv_mul,MvPolynomial.pderiv_pow,MvPolynomial.pderiv_C,
    MvPolynomial.pderiv_X,Pi.single_apply,apply_ite,map_add,map_mul,map_pow] <;> ring

theorem frozenRecurrence2 (x : Fin 10 → ℝ) :
    MvPolynomial.eval x (lie frozenField frozenJet2) =
      MvPolynomial.eval x frozenJet3 := by
  simp only [lie,map_sum,map_mul]
  simp_rw [frozenGradientCorrect2]
  norm_num [frozenField,frozenGradient2,frozenJet3,pC,pX,
    Fin.sum_univ_succ,Fin.succ,map_add,map_mul,map_pow]
  all_goals ring
theorem frozenDifferential2 (x : Fin 10 → ℝ) :
    fderiv ℝ (fun y => MvPolynomial.eval y frozenJet2) x
      (fun i => MvPolynomial.eval x (frozenField i)) =
        MvPolynomial.eval x frozenJet3 := by
  rw [polynomial_field_derivative]
  exact frozenRecurrence2 x

def frozenGradient3 : Fin 10 → P := ![(pC (-2 : ℝ) * (pX 1) * (pX 4) * (pX 7) * (pX 8)) + (pC ((-500003/3000000) : ℝ) * (pX 1) * (pX 4) * (pX 8)) + (pC (-1 : ℝ) * (pX 1) * (pX 7) * (pX 8)) + (pC ((-100001/2000000) : ℝ) * (pX 1) * (pX 8)) + (pC (-1000 : ℝ) * (pX 7)^3),(pC (-2 : ℝ) * (pX 0) * (pX 4) * (pX 7) * (pX 8)) + (pC ((-500003/3000000) : ℝ) * (pX 0) * (pX 4) * (pX 8)) + (pC (-1 : ℝ) * (pX 0) * (pX 7) * (pX 8)) + (pC ((-100001/2000000) : ℝ) * (pX 0) * (pX 8)) + (pC (1 : ℝ) * (pX 3) * (pX 4)^2 * (pX 8)^2) + (pC (1 : ℝ) * (pX 3) * (pX 4) * (pX 8)^2) + (pC ((1/4) : ℝ) * (pX 3) * (pX 8)^2) + (pC (1 : ℝ) * (pX 4) * (pX 7) * (pX 8) * (pX 9)) + (pC ((1/2) : ℝ) * (pX 7) * (pX 8) * (pX 9)),(pC (1 : ℝ) * (pX 4)^2 * (pX 7) * (pX 8)) + (pC ((200001/1000000) : ℝ) * (pX 4)^2 * (pX 8)) + (pC (1 : ℝ) * (pX 4) * (pX 7) * (pX 8)) + (pC ((150001/1000000) : ℝ) * (pX 4) * (pX 8)) + (pC ((1/4) : ℝ) * (pX 7) * (pX 8)) + (pC ((100001/4000000) : ℝ) * (pX 8)),(pC (1 : ℝ) * (pX 1) * (pX 4)^2 * (pX 8)^2) + (pC (1 : ℝ) * (pX 1) * (pX 4) * (pX 8)^2) + (pC ((1/4) : ℝ) * (pX 1) * (pX 8)^2) + (pC (1000 : ℝ) * (pX 4) * (pX 7)^2 * (pX 8)) + (pC ((100003/3000) : ℝ) * (pX 4) * (pX 7) * (pX 8)) + (pC ((10000600009/9000000000) : ℝ) * (pX 4) * (pX 8)) + (pC (500 : ℝ) * (pX 7)^2 * (pX 8)) + (pC ((1/2000) : ℝ) * (pX 7) * (pX 8)) + (pC ((1/2000000000) : ℝ) * (pX 8)),(pC (-2 : ℝ) * (pX 0) * (pX 1) * (pX 7) * (pX 8)) + (pC ((-500003/3000000) : ℝ) * (pX 0) * (pX 1) * (pX 8)) + (pC (2 : ℝ) * (pX 1) * (pX 3) * (pX 4) * (pX 8)^2) + (pC (1 : ℝ) * (pX 1) * (pX 3) * (pX 8)^2) + (pC (1 : ℝ) * (pX 1) * (pX 7) * (pX 8) * (pX 9)) + (pC (2 : ℝ) * (pX 2) * (pX 4) * (pX 7) * (pX 8)) + (pC ((200001/500000) : ℝ) * (pX 2) * (pX 4) * (pX 8)) + (pC (1 : ℝ) * (pX 2) * (pX 7) * (pX 8)) + (pC ((150001/1000000) : ℝ) * (pX 2) * (pX 8)) + (pC (1000 : ℝ) * (pX 3) * (pX 7)^2 * (pX 8)) + (pC ((100003/3000) : ℝ) * (pX 3) * (pX 7) * (pX 8)) + (pC ((10000600009/9000000000) : ℝ) * (pX 3) * (pX 8)),(pC (0 : ℝ)),(pC (0 : ℝ)),(pC (-2 : ℝ) * (pX 0) * (pX 1) * (pX 4) * (pX 8)) + (pC (-1 : ℝ) * (pX 0) * (pX 1) * (pX 8)) + (pC (-3000 : ℝ) * (pX 0) * (pX 7)^2) + (pC (1 : ℝ) * (pX 1) * (pX 4) * (pX 8) * (pX 9)) + (pC ((1/2) : ℝ) * (pX 1) * (pX 8) * (pX 9)) + (pC (1 : ℝ) * (pX 2) * (pX 4)^2 * (pX 8)) + (pC (1 : ℝ) * (pX 2) * (pX 4) * (pX 8)) + (pC ((1/4) : ℝ) * (pX 2) * (pX 8)) + (pC (2000 : ℝ) * (pX 3) * (pX 4) * (pX 7) * (pX 8)) + (pC ((100003/3000) : ℝ) * (pX 3) * (pX 4) * (pX 8)) + (pC (1000 : ℝ) * (pX 3) * (pX 7) * (pX 8)) + (pC ((1/2000) : ℝ) * (pX 3) * (pX 8)) + (pC (3000 : ℝ) * (pX 7)^2 * (pX 9)),(pC (-2 : ℝ) * (pX 0) * (pX 1) * (pX 4) * (pX 7)) + (pC ((-500003/3000000) : ℝ) * (pX 0) * (pX 1) * (pX 4)) + (pC (-1 : ℝ) * (pX 0) * (pX 1) * (pX 7)) + (pC ((-100001/2000000) : ℝ) * (pX 0) * (pX 1)) + (pC (2 : ℝ) * (pX 1) * (pX 3) * (pX 4)^2 * (pX 8)) + (pC (2 : ℝ) * (pX 1) * (pX 3) * (pX 4) * (pX 8)) + (pC ((1/2) : ℝ) * (pX 1) * (pX 3) * (pX 8)) + (pC (1 : ℝ) * (pX 1) * (pX 4) * (pX 7) * (pX 9)) + (pC ((1/2) : ℝ) * (pX 1) * (pX 7) * (pX 9)) + (pC (1 : ℝ) * (pX 2) * (pX 4)^2 * (pX 7)) + (pC ((200001/1000000) : ℝ) * (pX 2) * (pX 4)^2) + (pC (1 : ℝ) * (pX 2) * (pX 4) * (pX 7)) + (pC ((150001/1000000) : ℝ) * (pX 2) * (pX 4)) + (pC ((1/4) : ℝ) * (pX 2) * (pX 7)) + (pC ((100001/4000000) : ℝ) * (pX 2)) + (pC (1000 : ℝ) * (pX 3) * (pX 4) * (pX 7)^2) + (pC ((100003/3000) : ℝ) * (pX 3) * (pX 4) * (pX 7)) + (pC ((10000600009/9000000000) : ℝ) * (pX 3) * (pX 4)) + (pC (500 : ℝ) * (pX 3) * (pX 7)^2) + (pC ((1/2000) : ℝ) * (pX 3) * (pX 7)) + (pC ((1/2000000000) : ℝ) * (pX 3)),(pC (1 : ℝ) * (pX 1) * (pX 4) * (pX 7) * (pX 8)) + (pC ((1/2) : ℝ) * (pX 1) * (pX 7) * (pX 8)) + (pC (1000 : ℝ) * (pX 7)^3)]

theorem frozenGradientCorrect3 (x : Fin 10 → ℝ) (i : Fin 10) :
    MvPolynomial.eval x (MvPolynomial.pderiv i frozenJet3) =
      MvPolynomial.eval x (frozenGradient3 i) := by
  fin_cases i <;> norm_num [frozenJet3,frozenGradient3,pC,pX,
    MvPolynomial.pderiv_mul,MvPolynomial.pderiv_pow,MvPolynomial.pderiv_C,
    MvPolynomial.pderiv_X,Pi.single_apply,apply_ite,map_add,map_mul,map_pow] <;> ring

theorem frozenRecurrence3 (x : Fin 10 → ℝ) :
    MvPolynomial.eval x (lie frozenField frozenJet3) =
      MvPolynomial.eval x frozenJet4 := by
  simp only [lie,map_sum,map_mul]
  simp_rw [frozenGradientCorrect3]
  norm_num [frozenField,frozenGradient3,frozenJet4,pC,pX,
    Fin.sum_univ_succ,Fin.succ,map_add,map_mul,map_pow]
  all_goals ring
theorem frozenDifferential3 (x : Fin 10 → ℝ) :
    fderiv ℝ (fun y => MvPolynomial.eval y frozenJet3) x
      (fun i => MvPolynomial.eval x (frozenField i)) =
        MvPolynomial.eval x frozenJet4 := by
  rw [polynomial_field_derivative]
  exact frozenRecurrence3 x

def frozenMatrix (alpha gamma u0 : ℝ) : Matrix (Fin 5) (Fin 5) ℝ :=
  !![1,0,0,0,0;
  (-10 * alpha),0,0,(5 * gamma),0;
  ((100 * (alpha)^2) + ((1/40) * gamma)),((1/20) * gamma * u0),((-1/40) * gamma),(((-1/20000) * gamma) + (-50 * alpha * gamma)),((-1/20) * gamma * u0);
  ((-1000 * (alpha)^3) + ((-100001/4000000) * gamma) + ((-1/2) * alpha * gamma)),(((-100001/2000000) * gamma * u0) + ((-1/2) * alpha * gamma * u0)),(((100001/4000000) * gamma) + ((1/4) * alpha * gamma)),(((1/8) * (gamma)^2) + ((1/2000000000) * gamma) + (500 * gamma * (alpha)^2) + ((1/2000) * alpha * gamma)),(((400003/6000000) * gamma * u0) + ((1/2) * alpha * gamma * u0));
  ((10000 * (alpha)^4) + ((1/1600) * (gamma)^2) + ((10000100001/400000000000) * gamma) + ((15/2) * gamma * (alpha)^2) + ((100001/200000) * alpha * gamma)),(((1/800) * u0 * (gamma)^2) + ((10000100001/200000000000) * gamma * u0) + (5 * gamma * u0 * (alpha)^2) + ((100001/200000) * alpha * gamma * u0)),(((-10000100001/400000000000) * gamma) + ((-1/1600) * (gamma)^2) + ((-100001/400000) * alpha * gamma) + ((-5/2) * gamma * (alpha)^2)),(((-50001/400000) * (gamma)^2) + ((-1/200000000000000) * gamma) + (-5000 * gamma * (alpha)^3) + ((-5/2) * alpha * (gamma)^2) + ((-1/200) * gamma * (alpha)^2) + ((-1/200000000) * alpha * gamma)),(((-130001200009/1800000000000) * gamma * u0) + ((-1/800) * u0 * (gamma)^2) + (-5 * gamma * u0 * (alpha)^2) + ((-400003/600000) * alpha * gamma * u0))]
def frozenJacobian (alpha gamma u0 : ℝ) : Matrix (Fin 5) (Fin 5) ℝ := fun i j =>
  MvPolynomial.eval (point alpha gamma u0) (MvPolynomial.pderiv (⟨j.val, by omega⟩ : Fin 10) (frozenJets i))
theorem frozenJacobianDerived (alpha gamma u0 : ℝ) :
    frozenJacobian alpha gamma u0 = frozenMatrix alpha gamma u0 := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    norm_num [frozenJacobian, frozenMatrix, frozenJets,pC,pX,
      frozenJet0,frozenJet1,frozenJet2,frozenJet3,frozenJet4, point,
      MvPolynomial.pderiv_mul, MvPolynomial.pderiv_pow, MvPolynomial.pderiv_C,
      MvPolynomial.pderiv_X, Pi.single_apply, apply_ite, map_add, map_mul, map_pow] <;> ring
theorem frozenJacobianIsDerivative (alpha gamma u0 : ℝ) (i j : Fin 5) :
    fderiv ℝ (fun x => MvPolynomial.eval x (frozenJets i)) (point alpha gamma u0)
      (Pi.single (⟨j.val, by omega⟩ : Fin 10) 1) = frozenMatrix alpha gamma u0 i j := by
  rw [polynomial_coordinate_derivative]
  exact congrFun (congrFun (frozenJacobianDerived alpha gamma u0) i) j

theorem fieldMatchesFrozenSource (alpha gamma u0 t : ℝ) (y : Fin 5 → ℝ) :
    (fun i : Fin 5 => MvPolynomial.eval (augmentedState alpha gamma u0 t y)
      (timedField (⟨i.val, by omega⟩ : Fin 10))) = sourceScalarRates alpha gamma u0 t y := by
  ext i
  fin_cases i <;> norm_num [timedField, sourceScalarRates, augmentedState,pC,pX,map_add, map_mul, map_pow] <;> ring

theorem timedDeterminant (alpha gamma u0 : ℝ) :
    (timedMatrix alpha gamma u0).det = 29*gamma^4*u0^2/28800 := by
  norm_num [timedMatrix, Matrix.det_succ_row_zero, Fin.sum_univ_succ,
    Matrix.submatrix_apply, Matrix.det_unique, Fin.succ, Fin.succAbove]
  all_goals ring
theorem timedRank (alpha gamma u0 : ℝ) (hg : 0 < gamma) (hu : 0 < u0) :
    (timedJacobian alpha gamma u0).rank = 5 := by
  rw [timedJacobianDerived]
  have hdet : (timedMatrix alpha gamma u0).det ≠ 0 := by
    rw [timedDeterminant]
    positivity
  simpa using Matrix.rank_of_det_ne_zero hdet
def frozenFactor (alpha gamma u0 : ℝ) : Matrix (Fin 5) (Fin 4) ℝ :=
  (frozenMatrix alpha gamma u0).submatrix id ![0,2,3,4]
def frozenReassembly (u0 : ℝ) : Matrix (Fin 4) (Fin 5) ℝ :=
  !![1,0,0,0,0; 0,-2*u0,1,0,0; 0,0,0,1,0; 0,0,0,0,1]
theorem frozenFactorization (alpha gamma u0 : ℝ) :
    frozenMatrix alpha gamma u0 = frozenFactor alpha gamma u0 * frozenReassembly u0 := by
  ext i j; fin_cases i <;> fin_cases j <;>
    norm_num [frozenMatrix, frozenFactor, frozenReassembly, Matrix.mul_apply,
      Matrix.submatrix_apply, Fin.sum_univ_succ, Fin.succ] <;> ring
theorem frozenMinor (alpha gamma u0 : ℝ) :
    ((frozenMatrix alpha gamma u0).submatrix
      (fun i : Fin 4 => (⟨i.val, by omega⟩ : Fin 5)) ![0,2,3,4]).det = gamma^3*u0/480 := by
  norm_num [frozenMatrix, Matrix.submatrix_apply, Matrix.det_succ_row_zero,
    Fin.sum_univ_succ, Matrix.det_unique, Fin.succ]
  all_goals ring
theorem frozenRank (alpha gamma u0 : ℝ) (hg : 0 < gamma) (hu : 0 < u0) :
    (frozenJacobian alpha gamma u0).rank = 4 := by
  rw [frozenJacobianDerived]
  apply le_antisymm
  · rw [frozenFactorization]
    exact (Matrix.rank_mul_le_left _ _).trans (by simpa using (frozenFactor alpha gamma u0).rank_le_card_width)
  · have hdet : ((frozenMatrix alpha gamma u0).submatrix
        (fun i : Fin 4 => (⟨i.val, by omega⟩ : Fin 5)) ![0,2,3,4]).det ≠ 0 := by
      rw [frozenMinor]
      positivity
    have hr := Matrix.rank_of_det_ne_zero hdet
    have hb := Matrix.rank_submatrix_le (frozenMatrix alpha gamma u0)
      (fun i : Fin 4 => (⟨i.val, by omega⟩ : Fin 5)) ![0,2,3,4]
    rw [hr] at hb
    simpa using hb
#print axioms timedRank
#print axioms frozenRank
end CertificationSuccessor.NeuralJets
