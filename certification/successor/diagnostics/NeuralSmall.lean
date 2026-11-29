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
#eval do IO.println "START point"; (← IO.getStdout).flush
def point (alpha gamma u0 : ℝ) : Fin 10 → ℝ := ![u0,1/2,u0,0,0,0,1,alpha,gamma,u0]
#eval do IO.println "START lie"; (← IO.getStdout).flush
def lie (F : Fin 10 → P) (p : P) : P := ∑ i, MvPolynomial.pderiv i p * F i

#eval do IO.println "START sourceScalarRates"; (← IO.getStdout).flush
def sourceScalarRates (alpha gamma u0 t : ℝ) (y : Fin 5 → ℝ) : Fin 5 → ℝ := ![((((-alpha) * ((y 0) - u0)) + ((gamma * (y 3)) * ((((1/2) + ((1/4) * (Real.cos ((2 * t) + (Real.pi/2))))) + (y 4))))) / (1/10)),((((((1/2) + ((1/4) * (Real.cos ((2 * t) + (Real.pi/2))))) + (y 4))) - (y 1)) / 1),(((y 0) - (y 2)) / 1),((1 * ((1 * (((y 0) * (y 1)) - (((((1/2) + ((1/4) * (Real.cos ((2 * t) + (Real.pi/2))))) + (y 4))) * (y 2)))) - ((1/1000) * (y 3)))) / 100),((-(y 4)) / 3)]

#eval do IO.println "START augmentedState"; (← IO.getStdout).flush
def augmentedState (alpha gamma u0 t : ℝ) (y : Fin 5 → ℝ) : Fin 10 → ℝ :=
  ![y 0,y 1,y 2,y 3,y 4,Real.cos (2*t+Real.pi/2),Real.sin (2*t+Real.pi/2),alpha,gamma,u0]

#eval do IO.println "START timedField"; (← IO.getStdout).flush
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

#eval do IO.println "START timedJet0"; (← IO.getStdout).flush
def timedJet0 : P := (pC (1 : ℝ) * (pX 0))

#eval do IO.println "START timedJet1"; (← IO.getStdout).flush
def timedJet1 : P := (pC (-10 : ℝ) * (pX 0) * (pX 7)) + (pC (10 : ℝ) * (pX 3) * (pX 4) * (pX 8)) + (pC ((5/2) : ℝ) * (pX 3) * (pX 5) * (pX 8)) + (pC (5 : ℝ) * (pX 3) * (pX 8)) + (pC (10 : ℝ) * (pX 7) * (pX 9))

#eval do IO.println "START timedJet2"; (← IO.getStdout).flush
def timedJet2 : P := (pC ((1/10) : ℝ) * (pX 0) * (pX 1) * (pX 4) * (pX 8)) + (pC ((1/40) : ℝ) * (pX 0) * (pX 1) * (pX 5) * (pX 8)) + (pC ((1/20) : ℝ) * (pX 0) * (pX 1) * (pX 8)) + (pC (100 : ℝ) * (pX 0) * (pX 7)^2) + (pC ((-1/10) : ℝ) * (pX 2) * (pX 4)^2 * (pX 8)) + (pC ((-1/20) : ℝ) * (pX 2) * (pX 4) * (pX 5) * (pX 8)) + (pC ((-1/10) : ℝ) * (pX 2) * (pX 4) * (pX 8)) + (pC ((-1/160) : ℝ) * (pX 2) * (pX 5)^2 * (pX 8)) + (pC ((-1/40) : ℝ) * (pX 2) * (pX 5) * (pX 8)) + (pC ((-1/40) : ℝ) * (pX 2) * (pX 8)) + (pC (-100 : ℝ) * (pX 3) * (pX 4) * (pX 7) * (pX 8)) + (pC ((-100003/30000) : ℝ) * (pX 3) * (pX 4) * (pX 8)) + (pC (-25 : ℝ) * (pX 3) * (pX 5) * (pX 7) * (pX 8)) + (pC ((-1/40000) : ℝ) * (pX 3) * (pX 5) * (pX 8)) + (pC (-5 : ℝ) * (pX 3) * (pX 6) * (pX 8)) + (pC (-50 : ℝ) * (pX 3) * (pX 7) * (pX 8)) + (pC ((-1/20000) : ℝ) * (pX 3) * (pX 8)) + (pC (-100 : ℝ) * (pX 7)^2 * (pX 9))

#eval do IO.println "START timedJet3"; (← IO.getStdout).flush
def timedJet3 : P := (pC (-2 : ℝ) * (pX 0) * (pX 1) * (pX 4) * (pX 7) * (pX 8)) + (pC ((-500003/3000000) : ℝ) * (pX 0) * (pX 1) * (pX 4) * (pX 8)) + (pC ((-1/2) : ℝ) * (pX 0) * (pX 1) * (pX 5) * (pX 7) * (pX 8)) + (pC ((-100001/4000000) : ℝ) * (pX 0) * (pX 1) * (pX 5) * (pX 8)) + (pC ((-1/10) : ℝ) * (pX 0) * (pX 1) * (pX 6) * (pX 8)) + (pC (-1 : ℝ) * (pX 0) * (pX 1) * (pX 7) * (pX 8)) + (pC ((-100001/2000000) : ℝ) * (pX 0) * (pX 1) * (pX 8)) + (pC (-1000 : ℝ) * (pX 0) * (pX 7)^3) + (pC (1 : ℝ) * (pX 1) * (pX 3) * (pX 4)^2 * (pX 8)^2) + (pC ((1/2) : ℝ) * (pX 1) * (pX 3) * (pX 4) * (pX 5) * (pX 8)^2) + (pC (1 : ℝ) * (pX 1) * (pX 3) * (pX 4) * (pX 8)^2) + (pC ((1/16) : ℝ) * (pX 1) * (pX 3) * (pX 5)^2 * (pX 8)^2) + (pC ((1/4) : ℝ) * (pX 1) * (pX 3) * (pX 5) * (pX 8)^2) + (pC ((1/4) : ℝ) * (pX 1) * (pX 3) * (pX 8)^2) + (pC (1 : ℝ) * (pX 1) * (pX 4) * (pX 7) * (pX 8) * (pX 9)) + (pC ((1/4) : ℝ) * (pX 1) * (pX 5) * (pX 7) * (pX 8) * (pX 9)) + (pC ((1/2) : ℝ) * (pX 1) * (pX 7) * (pX 8) * (pX 9)) + (pC (1 : ℝ) * (pX 2) * (pX 4)^2 * (pX 7) * (pX 8)) + (pC ((200001/1000000) : ℝ) * (pX 2) * (pX 4)^2 * (pX 8)) + (pC ((1/2) : ℝ) * (pX 2) * (pX 4) * (pX 5) * (pX 7) * (pX 8)) + (pC ((150001/2000000) : ℝ) * (pX 2) * (pX 4) * (pX 5) * (pX 8)) + (pC ((3/20) : ℝ) * (pX 2) * (pX 4) * (pX 6) * (pX 8)) + (pC (1 : ℝ) * (pX 2) * (pX 4) * (pX 7) * (pX 8)) + (pC ((150001/1000000) : ℝ) * (pX 2) * (pX 4) * (pX 8)) + (pC ((1/16) : ℝ) * (pX 2) * (pX 5)^2 * (pX 7) * (pX 8)) + (pC ((100001/16000000) : ℝ) * (pX 2) * (pX 5)^2 * (pX 8)) + (pC ((3/80) : ℝ) * (pX 2) * (pX 5) * (pX 6) * (pX 8)) + (pC ((1/4) : ℝ) * (pX 2) * (pX 5) * (pX 7) * (pX 8)) + (pC ((100001/4000000) : ℝ) * (pX 2) * (pX 5) * (pX 8)) + (pC ((3/40) : ℝ) * (pX 2) * (pX 6) * (pX 8)) + (pC ((1/4) : ℝ) * (pX 2) * (pX 7) * (pX 8)) + (pC ((100001/4000000) : ℝ) * (pX 2) * (pX 8)) + (pC (1000 : ℝ) * (pX 3) * (pX 4) * (pX 7)^2 * (pX 8)) + (pC ((100003/3000) : ℝ) * (pX 3) * (pX 4) * (pX 7) * (pX 8)) + (pC ((10000600009/9000000000) : ℝ) * (pX 3) * (pX 4) * (pX 8)) + (pC (250 : ℝ) * (pX 3) * (pX 5) * (pX 7)^2 * (pX 8)) + (pC ((1/4000) : ℝ) * (pX 3) * (pX 5) * (pX 7) * (pX 8)) + (pC ((-39999999999/4000000000) : ℝ) * (pX 3) * (pX 5) * (pX 8)) + (pC (50 : ℝ) * (pX 3) * (pX 6) * (pX 7) * (pX 8)) + (pC ((1/10000) : ℝ) * (pX 3) * (pX 6) * (pX 8)) + (pC (500 : ℝ) * (pX 3) * (pX 7)^2 * (pX 8)) + (pC ((1/2000) : ℝ) * (pX 3) * (pX 7) * (pX 8)) + (pC ((1/2000000000) : ℝ) * (pX 3) * (pX 8)) + (pC (1000 : ℝ) * (pX 7)^3 * (pX 9))

#eval do IO.println "START timedJet4"; (← IO.getStdout).flush
def timedJet4 : P := (pC ((1/100) : ℝ) * (pX 0) * (pX 1)^2 * (pX 4)^2 * (pX 8)^2) + (pC ((1/200) : ℝ) * (pX 0) * (pX 1)^2 * (pX 4) * (pX 5) * (pX 8)^2) + (pC ((1/100) : ℝ) * (pX 0) * (pX 1)^2 * (pX 4) * (pX 8)^2) + (pC ((1/1600) : ℝ) * (pX 0) * (pX 1)^2 * (pX 5)^2 * (pX 8)^2) + (pC ((1/400) : ℝ) * (pX 0) * (pX 1)^2 * (pX 5) * (pX 8)^2) + (pC ((1/400) : ℝ) * (pX 0) * (pX 1)^2 * (pX 8)^2) + (pC (30 : ℝ) * (pX 0) * (pX 1) * (pX 4) * (pX 7)^2 * (pX 8)) + (pC ((700003/150000) : ℝ) * (pX 0) * (pX 1) * (pX 4) * (pX 7) * (pX 8)) + (pC ((70000600003/300000000000) : ℝ) * (pX 0) * (pX 1) * (pX 4) * (pX 8)) + (pC ((15/2) : ℝ) * (pX 0) * (pX 1) * (pX 5) * (pX 7)^2 * (pX 8)) + (pC ((150001/200000) : ℝ) * (pX 0) * (pX 1) * (pX 5) * (pX 7) * (pX 8)) + (pC ((-109999899999/400000000000) : ℝ) * (pX 0) * (pX 1) * (pX 5) * (pX 8)) + (pC ((5/2) : ℝ) * (pX 0) * (pX 1) * (pX 6) * (pX 7) * (pX 8)) + (pC ((300003/2000000) : ℝ) * (pX 0) * (pX 1) * (pX 6) * (pX 8)) + (pC (15 : ℝ) * (pX 0) * (pX 1) * (pX 7)^2 * (pX 8)) + (pC ((150001/100000) : ℝ) * (pX 0) * (pX 1) * (pX 7) * (pX 8)) + (pC ((10000100001/200000000000) : ℝ) * (pX 0) * (pX 1) * (pX 8)) + (pC (-1 : ℝ) * (pX 0) * (pX 4)^2 * (pX 7) * (pX 8)) + (pC ((1/30) : ℝ) * (pX 0) * (pX 4)^2 * (pX 8)) + (pC ((-1/2) : ℝ) * (pX 0) * (pX 4) * (pX 5) * (pX 7) * (pX 8)) + (pC ((1/120) : ℝ) * (pX 0) * (pX 4) * (pX 5) * (pX 8)) + (pC ((1/20) : ℝ) * (pX 0) * (pX 4) * (pX 6) * (pX 8)) + (pC (-1 : ℝ) * (pX 0) * (pX 4) * (pX 7) * (pX 8)) + (pC ((1/60) : ℝ) * (pX 0) * (pX 4) * (pX 8)) + (pC ((-1/16) : ℝ) * (pX 0) * (pX 5)^2 * (pX 7) * (pX 8)) + (pC ((1/80) : ℝ) * (pX 0) * (pX 5) * (pX 6) * (pX 8)) + (pC ((-1/4) : ℝ) * (pX 0) * (pX 5) * (pX 7) * (pX 8)) + (pC ((1/40) : ℝ) * (pX 0) * (pX 6) * (pX 8)) + (pC (10000 : ℝ) * (pX 0) * (pX 7)^4) + (pC ((-1/4) : ℝ) * (pX 0) * (pX 7) * (pX 8)) + (pC ((-1/100) : ℝ) * (pX 1) * (pX 2) * (pX 4)^3 * (pX 8)^2) + (pC ((-3/400) : ℝ) * (pX 1) * (pX 2) * (pX 4)^2 * (pX 5) * (pX 8)^2) + (pC ((-3/200) : ℝ) * (pX 1) * (pX 2) * (pX 4)^2 * (pX 8)^2) + (pC ((-3/1600) : ℝ) * (pX 1) * (pX 2) * (pX 4) * (pX 5)^2 * (pX 8)^2) + (pC ((-3/400) : ℝ) * (pX 1) * (pX 2) * (pX 4) * (pX 5) * (pX 8)^2) + (pC ((-3/400) : ℝ) * (pX 1) * (pX 2) * (pX 4) * (pX 8)^2) + (pC ((-1/6400) : ℝ) * (pX 1) * (pX 2) * (pX 5)^3 * (pX 8)^2) + (pC ((-3/3200) : ℝ) * (pX 1) * (pX 2) * (pX 5)^2 * (pX 8)^2) + (pC ((-3/1600) : ℝ) * (pX 1) * (pX 2) * (pX 5) * (pX 8)^2) + (pC ((-1/800) : ℝ) * (pX 1) * (pX 2) * (pX 8)^2) + (pC (-20 : ℝ) * (pX 1) * (pX 3) * (pX 4)^2 * (pX 7) * (pX 8)^2) + (pC ((-500003/150000) : ℝ) * (pX 1) * (pX 3) * (pX 4)^2 * (pX 8)^2) + (pC (-10 : ℝ) * (pX 1) * (pX 3) * (pX 4) * (pX 5) * (pX 7) * (pX 8)^2) + (pC ((-400003/300000) : ℝ) * (pX 1) * (pX 3) * (pX 4) * (pX 5) * (pX 8)^2) + (pC (-2 : ℝ) * (pX 1) * (pX 3) * (pX 4) * (pX 6) * (pX 8)^2) + (pC (-20 : ℝ) * (pX 1) * (pX 3) * (pX 4) * (pX 7) * (pX 8)^2) + (pC ((-400003/150000) : ℝ) * (pX 1) * (pX 3) * (pX 4) * (pX 8)^2) + (pC ((-5/4) : ℝ) * (pX 1) * (pX 3) * (pX 5)^2 * (pX 7) * (pX 8)^2) + (pC ((-100001/800000) : ℝ) * (pX 1) * (pX 3) * (pX 5)^2 * (pX 8)^2) + (pC ((-1/2) : ℝ) * (pX 1) * (pX 3) * (pX 5) * (pX 6) * (pX 8)^2) + (pC (-5 : ℝ) * (pX 1) * (pX 3) * (pX 5) * (pX 7) * (pX 8)^2) + (pC ((-100001/200000) : ℝ) * (pX 1) * (pX 3) * (pX 5) * (pX 8)^2) + (pC (-1 : ℝ) * (pX 1) * (pX 3) * (pX 6) * (pX 8)^2) + (pC (-5 : ℝ) * (pX 1) * (pX 3) * (pX 7) * (pX 8)^2) + (pC ((-100001/200000) : ℝ) * (pX 1) * (pX 3) * (pX 8)^2) + (pC (-20 : ℝ) * (pX 1) * (pX 4) * (pX 7)^2 * (pX 8) * (pX 9)) + (pC ((-300001/100000) : ℝ) * (pX 1) * (pX 4) * (pX 7) * (pX 8) * (pX 9)) + (pC (-5 : ℝ) * (pX 1) * (pX 5) * (pX 7)^2 * (pX 8) * (pX 9)) + (pC ((-200001/400000) : ℝ) * (pX 1) * (pX 5) * (pX 7) * (pX 8) * (pX 9)) + (pC ((-3/2) : ℝ) * (pX 1) * (pX 6) * (pX 7) * (pX 8) * (pX 9)) + (pC (-10 : ℝ) * (pX 1) * (pX 7)^2 * (pX 8) * (pX 9)) + (pC ((-200001/200000) : ℝ) * (pX 1) * (pX 7) * (pX 8) * (pX 9)) + (pC (-10 : ℝ) * (pX 2) * (pX 4)^2 * (pX 7)^2 * (pX 8)) + (pC ((-200001/100000) : ℝ) * (pX 2) * (pX 4)^2 * (pX 7) * (pX 8)) + (pC ((-310002100009/900000000000) : ℝ) * (pX 2) * (pX 4)^2 * (pX 8)) + (pC (-5 : ℝ) * (pX 2) * (pX 4) * (pX 5) * (pX 7)^2 * (pX 8)) + (pC ((-150001/200000) : ℝ) * (pX 2) * (pX 4) * (pX 5) * (pX 7) * (pX 8)) + (pC ((534998499991/1800000000000) : ℝ) * (pX 2) * (pX 4) * (pX 5) * (pX 8)) + (pC ((-3/2) : ℝ) * (pX 2) * (pX 4) * (pX 6) * (pX 7) * (pX 8)) + (pC ((-175001/500000) : ℝ) * (pX 2) * (pX 4) * (pX 6) * (pX 8)) + (pC (-10 : ℝ) * (pX 2) * (pX 4) * (pX 7)^2 * (pX 8)) + (pC ((-150001/100000) : ℝ) * (pX 2) * (pX 4) * (pX 7) * (pX 8)) + (pC ((-185001500009/900000000000) : ℝ) * (pX 2) * (pX 4) * (pX 8)) + (pC ((-5/8) : ℝ) * (pX 2) * (pX 5)^2 * (pX 7)^2 * (pX 8)) + (pC ((-100001/1600000) : ℝ) * (pX 2) * (pX 5)^2 * (pX 7) * (pX 8)) + (pC ((149999899999/1600000000000) : ℝ) * (pX 2) * (pX 5)^2 * (pX 8)) + (pC ((-3/8) : ℝ) * (pX 2) * (pX 5) * (pX 6) * (pX 7) * (pX 8)) + (pC ((-125001/2000000) : ℝ) * (pX 2) * (pX 5) * (pX 6) * (pX 8)) + (pC ((-5/2) : ℝ) * (pX 2) * (pX 5) * (pX 7)^2 * (pX 8)) + (pC ((-100001/400000) : ℝ) * (pX 2) * (pX 5) * (pX 7) * (pX 8)) + (pC ((69999899999/400000000000) : ℝ) * (pX 2) * (pX 5) * (pX 8)) + (pC ((-3/40) : ℝ) * (pX 2) * (pX 6)^2 * (pX 8)) + (pC ((-3/4) : ℝ) * (pX 2) * (pX 6) * (pX 7) * (pX 8)) + (pC ((-125001/1000000) : ℝ) * (pX 2) * (pX 6) * (pX 8)) + (pC ((-5/2) : ℝ) * (pX 2) * (pX 7)^2 * (pX 8)) + (pC ((-100001/400000) : ℝ) * (pX 2) * (pX 7) * (pX 8)) + (pC ((-10000100001/400000000000) : ℝ) * (pX 2) * (pX 8)) + (pC (1 : ℝ) * (pX 3) * (pX 4)^3 * (pX 8)^2) + (pC ((3/4) : ℝ) * (pX 3) * (pX 4)^2 * (pX 5) * (pX 8)^2) + (pC ((3/2) : ℝ) * (pX 3) * (pX 4)^2 * (pX 8)^2) + (pC ((3/16) : ℝ) * (pX 3) * (pX 4) * (pX 5)^2 * (pX 8)^2) + (pC ((3/4) : ℝ) * (pX 3) * (pX 4) * (pX 5) * (pX 8)^2) + (pC (-10000 : ℝ) * (pX 3) * (pX 4) * (pX 7)^3 * (pX 8)) + (pC ((-100003/300) : ℝ) * (pX 3) * (pX 4) * (pX 7)^2 * (pX 8)) + (pC ((-10000600009/900000000) : ℝ) * (pX 3) * (pX 4) * (pX 7) * (pX 8)) + (pC ((3/4) : ℝ) * (pX 3) * (pX 4) * (pX 8)^2) + (pC ((-1000090002700027/2700000000000000) : ℝ) * (pX 3) * (pX 4) * (pX 8)) + (pC ((1/64) : ℝ) * (pX 3) * (pX 5)^3 * (pX 8)^2) + (pC ((3/32) : ℝ) * (pX 3) * (pX 5)^2 * (pX 8)^2) + (pC (-2500 : ℝ) * (pX 3) * (pX 5) * (pX 7)^3 * (pX 8)) + (pC ((-1/400) : ℝ) * (pX 3) * (pX 5) * (pX 7)^2 * (pX 8)) + (pC ((39999999999/400000000) : ℝ) * (pX 3) * (pX 5) * (pX 7) * (pX 8)) + (pC ((3/16) : ℝ) * (pX 3) * (pX 5) * (pX 8)^2) + (pC ((119999999999/400000000000000) : ℝ) * (pX 3) * (pX 5) * (pX 8)) + (pC (-500 : ℝ) * (pX 3) * (pX 6) * (pX 7)^2 * (pX 8)) + (pC ((-1/1000) : ℝ) * (pX 3) * (pX 6) * (pX 7) * (pX 8)) + (pC ((39999999997/2000000000) : ℝ) * (pX 3) * (pX 6) * (pX 8)) + (pC (-5000 : ℝ) * (pX 3) * (pX 7)^3 * (pX 8)) + (pC ((-1/200) : ℝ) * (pX 3) * (pX 7)^2 * (pX 8)) + (pC ((-1/200000000) : ℝ) * (pX 3) * (pX 7) * (pX 8)) + (pC ((1/8) : ℝ) * (pX 3) * (pX 8)^2) + (pC ((-1/200000000000000) : ℝ) * (pX 3) * (pX 8)) + (pC (1 : ℝ) * (pX 4)^2 * (pX 7) * (pX 8) * (pX 9)) + (pC ((1/2) : ℝ) * (pX 4) * (pX 5) * (pX 7) * (pX 8) * (pX 9)) + (pC (1 : ℝ) * (pX 4) * (pX 7) * (pX 8) * (pX 9)) + (pC ((1/16) : ℝ) * (pX 5)^2 * (pX 7) * (pX 8) * (pX 9)) + (pC ((1/4) : ℝ) * (pX 5) * (pX 7) * (pX 8) * (pX 9)) + (pC (-10000 : ℝ) * (pX 7)^4 * (pX 9)) + (pC ((1/4) : ℝ) * (pX 7) * (pX 8) * (pX 9))

#eval do IO.println "START timedJets"; (← IO.getStdout).flush
def timedJets : Fin 5 → P := ![timedJet0,timedJet1,timedJet2,timedJet3,timedJet4]

#eval do IO.println "START timedGradient0"; (← IO.getStdout).flush
def timedGradient0 : Fin 10 → P := ![(pC (1 : ℝ)),(pC (0 : ℝ)),(pC (0 : ℝ)),(pC (0 : ℝ)),(pC (0 : ℝ)),(pC (0 : ℝ)),(pC (0 : ℝ)),(pC (0 : ℝ)),(pC (0 : ℝ)),(pC (0 : ℝ))]

#eval do IO.println "START timedGradientCorrect0"; (← IO.getStdout).flush
theorem timedGradientCorrect0 (x : Fin 10 → ℝ) (i : Fin 10) :
    MvPolynomial.eval x (MvPolynomial.pderiv i timedJet0) =
      MvPolynomial.eval x (timedGradient0 i) := by
  fin_cases i <;> norm_num [timedJet0,timedGradient0,pC,pX,
    MvPolynomial.pderiv_mul,MvPolynomial.pderiv_pow,MvPolynomial.pderiv_C,
    MvPolynomial.pderiv_X,Pi.single_apply,apply_ite,map_add,map_mul,map_pow] <;> ring

#eval do IO.println "START timedRecurrence0"; (← IO.getStdout).flush
theorem timedRecurrence0 (x : Fin 10 → ℝ) :
    MvPolynomial.eval x (lie timedField timedJet0) =
      MvPolynomial.eval x timedJet1 := by
  simp only [lie,map_sum,map_mul]
  simp_rw [timedGradientCorrect0]
  norm_num [timedField,timedGradient0,timedJet1,pC,pX,
    Fin.sum_univ_succ,Fin.succ,map_add,map_mul,map_pow]
  all_goals ring
#eval do IO.println "START timedDifferential0"; (← IO.getStdout).flush
theorem timedDifferential0 (x : Fin 10 → ℝ) :
    fderiv ℝ (fun y => MvPolynomial.eval y timedJet0) x
      (fun i => MvPolynomial.eval x (timedField i)) =
        MvPolynomial.eval x timedJet1 := by
  rw [polynomial_field_derivative]
  exact timedRecurrence0 x

#eval do IO.println "START timedGradient1"; (← IO.getStdout).flush
def timedGradient1 : Fin 10 → P := ![(pC (-10 : ℝ) * (pX 7)),(pC (0 : ℝ)),(pC (0 : ℝ)),(pC (10 : ℝ) * (pX 4) * (pX 8)) + (pC ((5/2) : ℝ) * (pX 5) * (pX 8)) + (pC (5 : ℝ) * (pX 8)),(pC (10 : ℝ) * (pX 3) * (pX 8)),(pC ((5/2) : ℝ) * (pX 3) * (pX 8)),(pC (0 : ℝ)),(pC (-10 : ℝ) * (pX 0)) + (pC (10 : ℝ) * (pX 9)),(pC (10 : ℝ) * (pX 3) * (pX 4)) + (pC ((5/2) : ℝ) * (pX 3) * (pX 5)) + (pC (5 : ℝ) * (pX 3)),(pC (10 : ℝ) * (pX 7))]

#eval do IO.println "START timedGradientCorrect1"; (← IO.getStdout).flush
theorem timedGradientCorrect1 (x : Fin 10 → ℝ) (i : Fin 10) :
    MvPolynomial.eval x (MvPolynomial.pderiv i timedJet1) =
      MvPolynomial.eval x (timedGradient1 i) := by
  fin_cases i <;> norm_num [timedJet1,timedGradient1,pC,pX,
    MvPolynomial.pderiv_mul,MvPolynomial.pderiv_pow,MvPolynomial.pderiv_C,
    MvPolynomial.pderiv_X,Pi.single_apply,apply_ite,map_add,map_mul,map_pow] <;> ring


end CertificationSuccessor.NeuralJets
