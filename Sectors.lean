import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith

/-! Finite scalar steps in the conductivity bounds. No PDE, spectral,
    compactness or homogenization claim is formalized. -/
namespace SectorCheck

theorem weightedAngle (w k n a b : ℝ) (hn : n = k + 1/k - w) :
    k*a + (1/k)*b - (w*a+n*b) = (k-w)*(a-b) := by rw [hn]; ring

theorem maximumUnique (w k n a b : ℝ) (hn : n = k + 1/k - w)
    (h : w*a+n*b = k*a + (1/k)*b) (hs : b < a) : w = k := by
  have v := weightedAngle w k n a b hn
  rw [h, sub_self] at v
  have g := (mul_eq_zero.mp v.symm).resolve_right (sub_ne_zero.mpr (ne_of_gt hs))
  exact (sub_eq_zero.mp g).symm

theorem binaryInverse (k w : ℝ) (hw : w = k ∨ w = 1/k) :
    1/w = k + 1/k - w := by
  rcases hw with h | h
  · rw [h]; ring
  · rw [h]; simp

theorem dualLower (n u v : ℝ) (hn : 0 < n) :
    2*u*v - n*v^2 ≤ u^2/n := by
  apply (le_div_iff₀ hn).mpr
  nlinarith [sq_nonneg (u - n*v)]

theorem drop (c γ C H : ℝ) :
    -c*C + 2*c*γ*H = -c*(C-2*γ*H) := by ring

theorem radialMismatch (δ γ A : ℝ) (h1 : 0 < δ) (h2 : 0 < γ)
    (he : γ*δ*A = -γ*δ*A) : A = 0 := by
  have v : γ*δ*A = 0 := by linarith
  exact (mul_eq_zero.mp v).resolve_left (ne_of_gt (mul_pos h2 h1))

theorem laminateDerivative (k c : ℝ) (hk : 1 < k) (hc : 0 < c) :
    0 < c * (k - 1/k) := by
  apply mul_pos hc
  apply sub_pos.mpr
  apply (div_lt_iff₀ (by linarith : 0 < k)).mpr
  nlinarith

theorem crossThreshold (c k y : ℝ) (hk : 0 < k)
    (hc : c ≤ 1/(k+1/k)) (hy : y < c*(k+1/k)/2) : 1/2 < 1-y := by
  have g := (le_div_iff₀ (add_pos hk (one_div_pos.mpr hk))).mp hc
  linarith

theorem phaseSwap (q t H : ℝ) (hq : q ≠ 0) (ht : t ≠ 0)
    :
    q * (1/q) / (1/q+t) * H = (q/t) / (q+1/t) * H := by
  field_simp
  rw [add_comm (1:ℝ)]

#print axioms weightedAngle
#print axioms maximumUnique
#print axioms binaryInverse
#print axioms dualLower
#print axioms drop
#print axioms radialMismatch
#print axioms laminateDerivative
#print axioms crossThreshold
#print axioms phaseSwap
end SectorCheck

