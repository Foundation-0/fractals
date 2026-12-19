import OrderPrefix

/-!
# Dyadic Sabra equal-flux prime-factor corollary

For the algebraic Sabra continuation with unit fluxes, k₀ = 1, λ = 2,
the shell law `3 k_n Σ_n = ε - δ (-1/2)^n` with ε = δ = 1 gives

  Σ_n = (1 - (-1/2)^n) / (3·2^n) = (2^n - (-1)^n) / (3·4^n) = J_n / 4^n,

where J_n = (2^n - (-1)^n)/3 is the Jacobsthal sequence. Since J_n is
odd for n ≥ 1, the fraction J_n / 4^n is reduced: no power of two
cancels the numerator. Slope-two abc then forces the largest prime
factor of J_n above n^(2-η) eventually for every η > 0.

This is a theorem about the exact rational coefficients of a specified
shell-model continuation. It supplies no measured turbulence scaling
exponent, dynamical stability criterion, or black-hole selection rule.
-/
open Filter Erdos977
namespace Sabra

/-! ## Slope-two abc -/

theorem slopeTwo : AbcAt 2 := by
  refine ⟨Real.exp ((2 : ℝ) ^ (2^70 : ℕ)), ?_⟩
  intro x y z hx hy hxy hadd
  rw [Real.rpow_two]
  exact Abc.Sharp70.abc_explicit hx hy hxy hadd

/-! ## The shell numerator and its divisibility by three -/

/-- `shell n = 2^n - (-1)^n`: the neighbour power with sign fixed by parity. -/
def shell (n : ℕ) := neighbor 2 n (decide (n % 2 = 1))

/-- The reduced numerator `J_n = shell n / 3`. -/
def numerator (n : ℕ) := shell n / 3

theorem cancel (n : ℕ) : 3 * numerator n = shell n := by
  unfold numerator
  apply Nat.mul_div_cancel'
  induction n with
  | zero => simp [shell, neighbor]
  | succ n ih =>
    have hp : 1 ≤ 2^n := Nat.one_le_pow n 2 (by decide)
    have par : n % 2 = 0 ∨ n % 2 = 1 := by omega
    rcases par with h | h
    · have h' : (n+1) % 2 = 1 := by omega
      simp [shell, neighbor, h, h', pow_succ] at ih ⊢
      omega
    · have h' : (n+1) % 2 = 0 := by omega
      simp [shell, neighbor, h, h', pow_succ] at ih ⊢
      omega

/-! ## Closed form in ℤ: `shell n = 2^n - (-1)^n` -/

/-- The shell value as an integer: `(shell n : ℤ) = 2^n - (-1)^n`. -/
theorem shell_eq_int (n : ℕ) : (shell n : ℤ) = (2 : ℤ) ^ n - (-1 : ℤ) ^ n := by
  unfold shell neighbor
  have par : n % 2 = 0 ∨ n % 2 = 1 := by omega
  rcases par with h | h
  · have hdec : decide (n % 2 = 1) = false := by simp [h]
    have heven : Even n := by rwa [Nat.even_iff]
    simp [hdec, heven.neg_one_pow]
  · have hdec : decide (n % 2 = 1) = true := by simp [h]
    have hodd : Odd n := by rwa [Nat.odd_iff]
    simp [hdec, hodd.neg_one_pow]

/-! ## Jacobsthal recurrence and closed form -/

/-- The Jacobsthal sequence: J₀ = 0, J₁ = 1, J_{n+2} = J_{n+1} + 2J_n. -/
def jacobsthal : ℕ → ℕ
  | 0 => 0
  | 1 => 1
  | n+2 => jacobsthal (n+1) + 2 * jacobsthal n

/-- The shell values satisfy the same two-step recurrence as the Jacobsthal sequence. -/
private theorem shell_recurrence (n : ℕ) : shell (n+2) = shell (n+1) + 2 * shell n := by
  have h : (shell (n+2) : ℤ) = (shell (n+1) : ℤ) + 2 * (shell n : ℤ) := by
    rw [shell_eq_int (n+2), shell_eq_int (n+1), shell_eq_int n]
    ring
  exact_mod_cast h

/-- Closed form: `3 * J_n = 2^n - (-1)^n = shell n`. -/
theorem jacobsthal_closed_form (n : ℕ) : 3 * jacobsthal n = shell n := by
  induction n using Nat.twoStepInduction with
  | zero => simp [jacobsthal, shell, neighbor]
  | one => simp [jacobsthal, shell, neighbor]
  | more n ih0 ih1 =>
    rw [jacobsthal, shell_recurrence n]
    rw [show (3 : ℕ) * (jacobsthal (n+1) + 2 * jacobsthal n) =
      3 * jacobsthal (n+1) + 2 * (3 * jacobsthal n) by ring]
    rw [ih0, ih1]

/-- The Jacobsthal sequence equals the reduced numerator. -/
theorem jacobsthal_eq_numerator (n : ℕ) : jacobsthal n = numerator n := by
  apply Nat.eq_of_mul_eq_mul_left (by norm_num : 0 < 3)
  rw [jacobsthal_closed_form, cancel]

/-! ## Oddness: no power of two cancels J_n -/

/-- For n ≥ 1, J_n is odd. -/
theorem jacobsthal_odd {n : ℕ} (hn : 1 ≤ n) : jacobsthal n % 2 = 1 := by
  revert hn
  induction n using Nat.twoStepInduction with
  | zero => intro hn; omega
  | one => intro hn; simp [jacobsthal]
  | more n ih0 ih1 =>
    intro hn
    rw [jacobsthal]
    rw [Nat.add_mod]
    have h2 : (2 * jacobsthal n) % 2 = 0 := by simp
    rw [h2, add_zero, Nat.mod_mod]
    apply ih1
    omega

/-- For n ≥ 1, J_n is coprime to every power of two. -/
theorem jacobsthal_coprime_two_pow {n k : ℕ} (hn : 1 ≤ n) :
    Nat.Coprime (jacobsthal n) (2 ^ k) := by
  rcases k with (rfl | k)
  · simp
  · have hpos : 0 < k.succ := Nat.zero_lt_succ k
    rw [Nat.coprime_pow_right_iff hpos (jacobsthal n) 2]
    rw [Nat.coprime_comm, Nat.coprime_two_left, Nat.odd_iff]
    exact jacobsthal_odd hn


/-! ## Exact rational shell coefficient -/

/-- Equal-flux solution for dyadic spacing and unit initial wavenumber. -/
def sigma (n : ℕ) : ℚ := (1 - (-1 / 2 : ℚ)^n) / (3 * (2 : ℚ)^n)

/-- Both unit-flux equations in the sign convention of the shell law. -/
theorem sigma_fluxes (n : ℕ) :
    2 * (2 : ℚ)^(n+1) * sigma (n+1) + (2 : ℚ)^n * sigma n = 1 ∧
    2 * (-2 : ℚ)^n * ((2 : ℚ)^(n+1) * sigma (n+1) -
      (2 : ℚ)^n * sigma n) = 1 := by
  have h (k : ℕ) : (2 : ℚ)^k * sigma k = (1 - (-1 / 2 : ℚ)^k) / 3 := by
    unfold sigma
    field_simp
  have hp : (-2 : ℚ)^n * (-1 / 2 : ℚ)^n = 1 := by
    rw [← mul_pow]
    norm_num
  constructor
  · rw [mul_assoc, h, h, pow_succ]
    ring
  · rw [h, h, pow_succ]
    calc
      _ = (-2 : ℚ)^n * (-1 / 2 : ℚ)^n := by ring
      _ = 1 := hp

/-- The exact coefficient is the Jacobsthal integer divided by the dyadic denominator. -/
theorem sigma_closed_form (n : ℕ) : sigma n = (jacobsthal n : ℚ) / (4 : ℚ)^n := by
  have hi : (3 : ℤ) * (jacobsthal n : ℤ) = (2 : ℤ)^n - (-1 : ℤ)^n := by
    rw [← shell_eq_int]
    exact_mod_cast jacobsthal_closed_form n
  have hq : (3 : ℚ) * (jacobsthal n : ℚ) = (2 : ℚ)^n - (-1 : ℚ)^n := by
    exact_mod_cast hi
  unfold sigma
  rw [div_pow, show (4 : ℚ) = 2 * 2 by norm_num, mul_pow]
  field_simp
  linear_combination -hq

/-- The rational two-step recurrence inherited from Jacobsthal. -/
theorem sigma_recurrence (n : ℕ) :
    sigma (n+2) = sigma (n+1) / 4 + sigma n / 8 := by
  rw [sigma_closed_form, sigma_closed_form, sigma_closed_form, jacobsthal]
  push_cast
  simp only [pow_succ]
  field_simp
  ring

/-- Rat's canonical numerator and denominator coincide with the displayed fraction. -/
theorem sigma_reduced {n : ℕ} (hn : 1 ≤ n) :
    (sigma n).num = (jacobsthal n : ℤ) ∧ (sigma n).den = 4^n := by
  have hc : Nat.Coprime (jacobsthal n) (4^n) := by
    rw [show (4 : ℕ) = 2^2 by norm_num, ← pow_mul]
    exact jacobsthal_coprime_two_pow hn
  have hp : (0 : ℤ) < (4^n : ℕ) := by positivity
  have hc' : Nat.Coprime (jacobsthal n : ℤ).natAbs ((4^n : ℕ) : ℤ).natAbs := by
    simpa using hc
  rw [sigma_closed_form]
  push_cast at hp ⊢
  constructor
  · simpa using Rat.num_div_eq_of_coprime hp hc'
  · apply Int.ofNat_inj.mp
    simpa using Rat.den_div_eq_of_coprime hp hc'

/-! ## Prime-factor lower bound -/

theorem prime_bound {η : ℝ} (hη : 0 < η) :
    ∀ᶠ n : ℕ in atTop, (n : ℝ) ^ (2 - η) < (numerator n).maxPrimeFac := by
  have bound (b : Bool) := maxPrimeFac_of_abc_two slopeTwo (a := 2) le_rfl b hη
  have big (b : Bool) := maxPrimeFac_of_abc_two slopeTwo (a := 2) le_rfl b
    (η := 1) (by norm_num)
  filter_upwards [bound true, bound false, big true, big false, eventually_gt_atTop 3]
    with n ht hf bt bf hn
  have h : (n : ℝ) ^ (2 - η) < (shell n).maxPrimeFac := by
    unfold shell
    cases decide (n % 2 = 1)
    · exact hf
    · exact ht
  have b : (n : ℝ) ^ (2 - (1 : ℝ)) < (shell n).maxPrimeFac := by
    unfold shell
    cases decide (n % 2 = 1)
    · exact bf
    · exact bt
  norm_num at b
  have hh : n < (shell n).maxPrimeFac := by exact_mod_cast b
  rw [← cancel n] at hh h
  have nz : numerator n ≠ 0 := by
    intro hz
    simp [hz] at hh
  rw [Nat.maxPrimeFac_mul (by decide) nz] at hh h
  have small : Nat.maxPrimeFac 3 ≤ 3 := Nat.maxPrimeFac_le
  rw [max_eq_right (by omega : Nat.maxPrimeFac 3 ≤ (numerator n).maxPrimeFac)] at h
  exact h

/-- The eventual bound on the canonical reduced numerator of the rational coefficient. -/
theorem sigma_prime_bound {η : ℝ} (hη : 0 < η) :
    ∀ᶠ n : ℕ in atTop, (n : ℝ) ^ (2 - η) < (sigma n).num.natAbs.maxPrimeFac := by
  filter_upwards [prime_bound hη, eventually_ge_atTop (1 : ℕ)] with n h hn
  rw [(sigma_reduced hn).1, Int.natAbs_natCast, jacobsthal_eq_numerator]
  exact h

#print axioms slopeTwo
#print axioms cancel
#print axioms shell_eq_int
#print axioms jacobsthal_closed_form
#print axioms jacobsthal_eq_numerator
#print axioms jacobsthal_odd
#print axioms jacobsthal_coprime_two_pow
#print axioms sigma_fluxes
#print axioms sigma_closed_form
#print axioms sigma_recurrence
#print axioms sigma_reduced
#print axioms prime_bound
#print axioms sigma_prime_bound
end Sabra
