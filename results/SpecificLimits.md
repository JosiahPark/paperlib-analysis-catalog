# Specific Limits

Area `PaperLib.Analysis.SpecificLimits` of DeepMind's PaperLib: 16 modules, 498 public theorems, 46 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AbelDini` | 16 | The Abel–Dini Convergence and Divergence Theorem |
| `CesaroTauberian` | 20 | Cesàro Series Means, Hardy–Landau Tauberian Theorems, and Frobenius's Theorem |
| `ContractiveRecurrence` | 10 | Asymptotically Contractive Linear Recurrences, Discrete Tail Sums, and Simple-Pole Ratios |
| `DeGiorgiIteration` | 17 | Restricted-Step De Giorgi Extinction and Sublevel Lower Bounds |
| `IntegralKronecker` | 14 | Continuous Kronecker Lemma, Power-Weighted Averaging, and Integrating-Factor Decay |
| `KummerRaabe` | 36 | Kummer's Universal Convergence Test, Raabe's Test, Bertrand's Series, and Gauss's Ratio Test |
| `Lacunary` | 38 | Lacunary and Hyper-Lacunary Positive Real Sequences |
| `LacunaryDifference` | 46 | Bounded-Ratio Interval Cardinality and Zygmund's Uniform Difference Lemma |
| `LogPowerSeries` | 28 | Logarithmic Power-Series Tail Integrals and Integral-Comparison Sum Bounds |
| `NestedRadical` | 25 | Affine Nested Power Radicals and Fixed-Point Convergence Criteria |
| `NonlinearIteration` | 36 | Multi-Scale Stampacchia–De Giorgi Iteration, Simultaneous Absorption, and Discrete Bihari–LaSalle |
| `PowerSeriesMethod` | 87 | Power Series Summability Methods, $P$-Density, and $P$-Statistical Convergence |
| `QuadraticRecurrence` | 33 | Quadratic Recurrence Decay, Logarithmic Scale Interpolation, and Fatou Lower-Limit Finiteness |
| `RiemannRearrangement` | 48 | Conditional Convergence and the Riemann Series Rearrangement Theorem |
| `StolzCesaro` | 37 | Silverman–Toeplitz Summability, Stolz–Cesàro Theorems, and Multiplicative Limits |
| `SubsumDensity` | 7 | Density of Finite Subsums of Divergent Null Sequences |

### The Abel–Dini Convergence and Divergence Theorem

`PaperLib.Analysis.SpecificLimits.AbelDini` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SpecificLimits/AbelDini.lean) · 16 public theorems · 0 definitions · 437 lines

Given a sequence `x` of nonnegative real numbers whose series diverges (`¬ Summable x`), write `s n` for its inclusive partial sums (`∑ i ∈ Finset.range (n + 1), x i` in the 0-indexed convention, `∑ i ∈ Finset.Icc 1 n, x i` for 1-indexed sequences on `ℕ`, or `∑ i ∈ Finset.Iic n, x i` on `ℕ+`). The **Abel–Dini theorem** (1828 / 1867) gives the exact convergence/divergence dichotomy for the normalized power-weighted series `∑' n, x n / s n ^ α`:

- For `α ≤ 1`, the series `∑' n, x n / s n ^ α` **diverges** (`¬ Summable`). In particular, `∑' n, x n / s n` always diverges (`α = 1`).
- For `1 < α`, the series `∑' n, x n / s n ^ α` **converges** (`Summable`).

**Main declarations**

- `Real.not_summable_div_sum_range_succ_rpow_of_le_one`, `Real.not_summable_div_sum_range_succ`: divergence of `∑' n, x n / (∑ i ∈ Finset.range (n + 1), x i) ^ α` for `α ≤ 1` and at `α = 1`.
- `Real.summable_div_sum_range_succ_rpow_of_one_lt`: convergence for `1 < α`.
- `Real.summable_div_sum_range_succ_rpow_iff`: full Abel–Dini equivalence (`↔ 1 < α`) in the 0-indexed `Finset.range (n + 1)` formulation.
- `Real.not_summable_div_sum_Icc_rpow_of_le_one`, `Real.not_summable_div_sum_Icc`, `Real.summable_div_sum_Icc_rpow_of_one_lt`, `Real.summable_div_sum_Icc_rpow_iff`: 1-indexed `Finset.Icc 1 n` variants on `ℕ`.
- `Real.not_summable_div_sum_pnat_rpow_of_le_one`, `Real.not_summable_div_sum_pnat`, `Real.summable_div_sum_pnat_rpow_of_one_lt`, `Real.summable_div_sum_pnat_rpow_iff`: `ℕ+` variants with partial sums `∑ i ∈ Finset.Iic n, x i`.
- `Real.summable_one_div_sum_range_succ_iff`, `Real.not_summable_one_div_sum_range_succ`, `Real.summable_one_div_sum_range_succ_sq`, `Real.summable_harmonic_div_sum_rpow_iff`: corollaries for `x n = 1` (recovering the `p`-series threshold) and `x n = 1 / (n + 1)` (the harmonic partial sums).

**Literature-linked results**

- *theorem, close match* — Abel-Dini convergence/divergence dichotomy at exponent threshold alpha = 1 for partial-sum-weighted divergent nonnegative series. (17 declarations; Weniger 1989; Hardy & Littlewood 1914; Stoller 1977)

**Sources**: [Pólya & Szegö 1972](https://doi.org/10.1007/978-3-642-61983-0), *Problems and Theorems in Analysis I*; [Mitrinović 1970](https://doi.org/10.1007/978-3-642-99970-3), *Analytic Inequalities*; [Boos & Cass 2000](https://doi.org/10.1093/oso/9780198501657.001.0001), *Classical and Modern Methods in Summability*; [Weniger 1989](https://doi.org/10.1016/0167-7977(89)90011-7), *Nonlinear sequence transformations for the acceleration of convergence and the summation of divergent series*; [Hardy & Littlewood 1914](https://doi.org/10.1112/plms/s2-13.1.174), *Tauberian Theorems Concerning Power Series and Dirichlet's Series whose Coefficients are Positive*; [Stoller 1977](https://doi.org/10.2140/pjm.1977.73.227), *The convergence-preserving rearrangements of real infinite series*


### Cesàro Series Means, Hardy–Landau Tauberian Theorems, and Frobenius's Theorem

`PaperLib.Analysis.SpecificLimits.CesaroTauberian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SpecificLimits/CesaroTauberian.lean) · 20 public theorems · 1 definitions · 679 lines

Given a series $\sum_{k=0}^{\infty} a_k$ in a real seminormed vector space $E$ with $N$-term partial sums $S_N = \sum_{k=0}^{N-1} a_k$, the order-one Cesàro series mean $\sigma_N(a)$ averages the inclusive partial sums $\sum_{k=0}^{m} a_k$ over $0 \le m < N$. Because `HasSum` over `ℕ` in Mathlib expresses unconditional summability, ordinary series convergence is formulated directly via partial sums `Tendsto (fun N : ℕ ↦ ∑ k ∈ Finset.range N, a k) atTop (𝓝 L)`, and infinite power series `∑'` are paired with explicit summability lemmas on `(-1, 1)`.

**Main declarations**

- `Filter.cesaroSeriesMean`: order-one Cesàro series mean `N⁻¹ • ∑ m ∈ Finset.range N, ∑ k ∈ Finset.range (m + 1), a k`, with `_def` and `@[simp, grind =]` evaluation and linearity lemmas (`_zero`, `_one`, `_const_zero`, `_add`, `_smul`, `_neg`, `_sub`).
- `Filter.sum_range_sum_range_succ`, `Filter.sum_range_sub_cesaroSeriesMean`: double-sum linear multiplicity identity and Kronecker–Cesàro defect formula `(∑ k ∈ Finset.range N, a k) - cesaroSeriesMean a N = N⁻¹ • ∑ k ∈ Finset.range N, (k : ℝ) • a k`.
- `Filter.tendsto_inv_smul_sum_range`, `Filter.tendsto_sum_range_iff_tendsto_cesaroSeriesMean_and_zero`, `Filter.tendsto_sum_range_iff_tendsto_cesaroSeriesMean_of_tendsto_nsmul_zero`: Cesàro regularity in real seminormed spaces, Kronecker–Cesàro convergence criterion, and $o(1/n)$ Cesàro equivalence.
- `Filter.tendsto_sum_range_of_tendsto_cesaroSeriesMean_of_neg_div_le`, `Filter.tendsto_sum_range_of_tendsto_cesaroSeriesMean_of_norm_le_div`: Landau's one-sided real $O(1/n)$ and Hardy's vector-valued $O(1/n)$ Cesàro Tauberian theorems.
- `Filter.hasSum_pow_smul_of_sum_range_succ`, `Filter.summable_norm_pow_smul_of_tendsto_cesaro`, `Filter.tendsto_one_sub_smul_tsum_pow_of_tendsto_cesaro`, `Filter.summable_norm_pow_smul_of_tendsto_cesaroSeriesMean`, `Filter.tendsto_tsum_pow_of_tendsto_cesaroSeriesMean`: Abel summation-by-parts identity for power series, absolute summability on `(-1, 1)`, Abelian power-series limit theorem for Cesàro averages, and Frobenius's Cesàro-to-Abel theorem in complete real seminormed spaces.

**Literature-linked results**

- *theorem, close match* — Cesaro regularity, Hardy-Landau O(1/n) Tauberian converse theorem, and Frobenius power-series boundary continuity theorem. (20 declarations; Hardy & Littlewood 1914; Weniger 1989)

**Sources**: [Boos & Cass 2000](https://doi.org/10.1093/oso/9780198501657.001.0001), *Classical and Modern Methods in Summability*; [Zygmund 2003](https://doi.org/10.1017/cbo9781316036587), *Trigonometric Series*; [Mitschi & Sauzin 2016](https://doi.org/10.1007/978-3-319-28736-2), *Divergent Series, Summability and Resurgence I*; [Hardy & Littlewood 1914](https://doi.org/10.1112/plms/s2-13.1.174), *Tauberian Theorems Concerning Power Series and Dirichlet's Series whose Coefficients are Positive*; [Weniger 1989](https://doi.org/10.1016/0167-7977(89)90011-7), *Nonlinear sequence transformations for the acceleration of convergence and the summation of divergent series*


### Asymptotically Contractive Linear Recurrences, Discrete Tail Sums, and Simple-Pole Ratios

`PaperLib.Analysis.SpecificLimits.ContractiveRecurrence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SpecificLimits/ContractiveRecurrence.lean) · 10 public theorems · 0 definitions · 497 lines

This module develops three reusable limit tools for sequences and real functions:

1. **Asymptotically contractive linear recurrences in real seminormed spaces**: any sequence `u : ℕ → E` eventually satisfying an order-`d` linear recurrence `u (m + d) = ∑ j : Fin d, a m j • u (m + j) + c m` with `a m j → La j`, `c m → Lc`, and strict `ℓ¹`-contraction `∑ j : Fin d, |La j| < 1` converges automatically (with no prior boundedness assumption on `u`) to `(1 - ∑ j : Fin d, La j)⁻¹ • Lc`. Explicit scalar specializations are provided for orders `1`, `2`, and `4`, together with a sharpness counterexample at `|La| = 1`.
2. **Discrete tail-sum expectation identities**: finite summation-by-parts identities relating `∑ k ∈ Finset.range (N + 1), (k : R) * p k` to finite tail sums in any ring `R`, and their infinite real counterpart showing `HasSum (fun k ↦ S - ∑ j ∈ Finset.range (k + 1), p j)` with sum `∑' k : ℕ, (k : ℝ) * p k` whenever `p ≥ 0`, `HasSum p S`, and `fun k : ℕ ↦ (k : ℝ) * p k` is summable.
3. **Simple-pole left-limit ratio**: if `(r - z) * f z → Lf` and `(r - z) * g z → Lg ≠ 0` as `z → r⁻`, then `f z / g z → Lf / Lg`.

**Main declarations**

- `Filter.tendsto_of_contractive_linear_recurrence`: convergence of order-`d` asymptotically contractive linear recurrences in a real seminormed space without a priori boundedness.
- `Filter.tendsto_of_contractive_recurrence_one`, `Filter.tendsto_of_contractive_recurrence_two`, `Filter.tendsto_of_contractive_recurrence_four`: scalar specializations on `ℝ` for orders `1`, `2`, and `4`.
- `Filter.exists_divergent_unit_recurrence`: sharpness counterexample `u m = (m : ℝ)` satisfying `u (m + 1) = 1 * u m + 1` at the critical boundary `|La| = 1`.
- `Finset.sum_range_mul_diff_eq_sum_sub`, `Finset.sum_range_mul_eq_sum_range_tail`: finite discrete tail-sum identities in any ring `R`.
- `Real.hasSum_tail_sum_of_summable_mul`, `Real.tsum_mul_eq_tsum_one_sub_partial_sum`: infinite nonnegative discrete tail-sum expectation identities over `ℝ`.
- `Filter.tendsto_div_of_mul_sub_tendsto`: left-limit ratio of functions sharing a simple pole factor `r - z`.

**Literature-linked results**

- *theorem, close match* — Unconditional equilibrium convergence of asymptotically l1-contractive linear recurrences in seminormed spaces and discrete tail-sum bounds. (10 declarations; Weniger 1989; Attouch, Chbani, Peypouquet & Redont 2016)

**Sources**: [Boos & Cass 2000](https://doi.org/10.1093/oso/9780198501657.001.0001), *Classical and Modern Methods in Summability*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Weniger 1989](https://doi.org/10.1016/0167-7977(89)90011-7), *Nonlinear sequence transformations for the acceleration of convergence and the summation of divergent series*; [Attouch, Chbani, Peypouquet & Redont 2016](https://doi.org/10.1007/s10107-016-0992-8), *Fast convergence of inertial dynamics and algorithms with asymptotic vanishing viscosity*


### Restricted-Step De Giorgi Extinction and Sublevel Lower Bounds

`PaperLib.Analysis.SpecificLimits.DeGiorgiIteration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SpecificLimits/DeGiorgiIteration.lean) · 17 public theorems · 1 definitions · 439 lines

This module develops two quantitative De Giorgi nonlinear iteration lemmas for monotone functions on real intervals that complement `PaperLib.Analysis.SpecificLimits.Stampacchia`:

1. **Restricted-step right-tail De Giorgi extinction (Kołodziej / Eyssidieux–Guedj–Zeriahi)**: a nonnegative antitone function `φ : ℝ → ℝ` on `[s₀, ∞)` satisfying the step-capped superlinear inequality `t * φ (s + t) ≤ C₀ * φ s ^ (1 + δ₀)` for `s ≥ s₀` and `t ∈ (0, τ]` vanishes identically on `[s₀ + deGiorgiExtinctionShift C₀ δ₀ (φ s₀), ∞)` whenever the initial value satisfies the smallness threshold `2 * C₀ * φ s₀ ^ δ₀ ≤ τ`.
2. **Left-interval De Giorgi extinction and upper bound (Guo–Phong)**: a nonnegative monotone function `φ : ℝ → ℝ` on `(0, s₀]` satisfying `t * φ (s - t) ≤ C₀ * φ s ^ (1 + δ₀)` for all `s ∈ (0, s₀]` and `t ∈ (0, s)` vanishes on `(0, s₀ - deGiorgiExtinctionShift C₀ δ₀ (φ s₀)]` whenever `deGiorgiExtinctionShift C₀ δ₀ (φ s₀) < s₀`. In particular, strict positivity of `φ` on `(0, s₀]` forces the quantitative bound `s₀ ≤ deGiorgiExtinctionShift C₀ δ₀ (φ s₀)`.

**Main declarations**

- `TauCeti.deGiorgiExtinctionShift`, `TauCeti.deGiorgiExtinctionShift_def`, `TauCeti.deGiorgiExtinctionShift_zero`, `TauCeti.deGiorgiExtinctionShift_zero_left`, `TauCeti.deGiorgiExtinctionShift_zero_mid`, `TauCeti.deGiorgiExtinctionShift_nonneg`, `TauCeti.deGiorgiExtinctionShift_pos`, `TauCeti.deGiorgiExtinctionShift_mono_right`: explicit geometric De Giorgi extinction shift `2 * C₀ * P ^ δ₀ / (1 - 2 ^ (-δ₀))` and its API.
- `TauCeti.apply_add_deGiorgiExtinctionShift_eq_zero`, `TauCeti.apply_eq_zero_of_add_deGiorgiExtinctionShift_le`, `TauCeti.apply_add_deGiorgiExtinctionShift_eq_zero_of_step_one`: restricted-step right-tail De Giorgi finite-extinction theorems.
- `TauCeti.apply_sub_deGiorgiExtinctionShift_eq_zero`, `TauCeti.apply_eq_zero_of_le_sub_deGiorgiExtinctionShift`, `TauCeti.le_deGiorgiExtinctionShift_of_mul_apply_sub_le`: left-interval De Giorgi extinction and sublevel upper-bound theorems.
- `TauCeti.exists_sharp_right_deGiorgi_extinction_witness`, `TauCeti.exists_sharp_left_deGiorgi_bound_witness`, `TauCeti.exists_critical_exponent_deGiorgi_nonextinction`, `TauCeti.exists_unrestricted_initial_deGiorgi_nonextinction`: exact-equality active witnesses and hypothesis-sharpness counterexamples.

**Literature-linked results**

- *theorem, close match* — Step-capped Kolodziej-Eyssidieux-Guedj-Zeriahi right-tail extinction and bounded-interval sublevel De Giorgi lower bounds. (17 declarations; Kołodziej 1998; Eyssidieux, Guedj & Zeriahi 2009; Simon 1977; Moser 1960)

**Sources**: [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Kołodziej 1998](https://doi.org/10.1007/bf02392879), *The complex Monge-Ampère equation*; [Eyssidieux, Guedj & Zeriahi 2009](https://doi.org/10.1090/s0894-0347-09-00629-8), *Singular Kähler-Einstein metrics*; [Simon 1977](https://doi.org/10.1007/bf01214218), *On a theorem of de Giorgi and Stampacchia*; [Moser 1960](https://doi.org/10.1002/cpa.3160130308), *A new proof of de Giorgi's theorem concerning the regularity problem for elliptic differential equations*


### Continuous Kronecker Lemma, Power-Weighted Averaging, and Integrating-Factor Decay

`PaperLib.Analysis.SpecificLimits.IntegralKronecker` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SpecificLimits/IntegralKronecker.lean) · 14 public theorems · 0 definitions · 680 lines

This module develops continuous and shifted discrete Kronecker lemmas, power-weighted continuous and discrete Cesàro decay theorems, and first-order differential and discrete integrating-factor bounds and asymptotic decay criteria:

1. **Continuous Kronecker's lemma (Attouch–Chbani–Riahi)**: if `φ ∈ L¹((δ, ∞))` and `ψ` is positive, monotone on `[δ, ∞)`, and diverges to `+∞`, then `ψ * φ` is interval-integrable on `[δ, t]` (`MeasureTheory.intervalIntegrable_mul_of_monotoneOn`) and `(ψ t)⁻¹ * ∫ s in δ..t, ψ s * φ s → 0` as `t → +∞` (`Filter.tendsto_inv_mul_integral_kronecker`).
2. **Power-weighted continuous Cesàro decay**: for `p > 0`, `T > 0`, and `h` continuous on `[T, ∞)` with `h t → 0`, one has `t ^ (-p) * ∫ s in T..t, s ^ (p - 1) * h s → 0` as `t → +∞` (`Filter.tendsto_rpow_neg_mul_integral_rpow_mul_zero`).
3. **Shifted discrete Kronecker lemmas and power-weighted sum decay**: shifted `Ico` and `Icc` versions of Kronecker's lemma deduced from `Filter.tendsto_inv_smul_sum_kronecker` (`Filter.tendsto_inv_mul_sum_Ico_kronecker`, `Filter.tendsto_inv_mul_sum_Icc_kronecker`), and discrete power-weighted Cesàro decay `(k : ℝ) ^ (-p) * ∑ i ∈ Finset.Ico K k, (i : ℝ) ^ (p - 1) * h i → 0` (`Filter.tendsto_rpow_neg_mul_sum_Ico_rpow_mul_zero`).
4. **Differential and discrete integrating-factor decay and boundedness**: asymptotic decay for nonnegative solutions of `w' + c * w ≤ c * h` when `∫ c = +∞` and `h → 0` (`ODE.tendsto_zero_of_deriv_add_mul_le`), explicit power-law and uniform bounds for `E' + (c / t) * E ≤ C / t` (`ODE.le_of_deriv_add_div_le`, `ODE.le_max_of_deriv_add_div_le`), and exact product and uniform bounds for the implicit discrete analogue `E (k + 1) - E k + (c / (k + 1)) * E (k + 1) ≤ C / (k + 1)` (`Filter.le_prod_add_of_diff_add_div_succ_le`, `Filter.le_of_diff_add_div_succ_le`).
5. **Non-vacuity and sharpness witnesses**: active witness `φ(s) = s⁻²`, `ψ(t) = t` on `[1, ∞)` (`Filter.tendsto_inv_mul_integral_rpow_neg_two`), bounded-weight sharpness counterexample `ψ ≡ 1` (`Filter.not_tendsto_inv_mul_integral_kronecker_of_const`), and integrable-damping sharpness counterexample `c(t) = t⁻²`, `w(t) = exp(t⁻¹)` (`ODE.not_tendsto_zero_of_integrable_damping`).

**Main declarations**

- `MeasureTheory.intervalIntegrable_mul_of_monotoneOn`: interval integrability of `ψ * φ` on `δ..t` (`δ ≤ t`) for monotone `ψ` on `[δ, ∞)` and `φ ∈ L¹((δ, ∞))`.
- `Filter.tendsto_inv_mul_integral_kronecker`: continuous Kronecker's lemma for `L¹((δ, ∞))` functions and diverging positive monotone weights.
- `Filter.tendsto_rpow_neg_mul_integral_rpow_mul_zero`: power-weighted continuous Cesàro decay.
- `Filter.tendsto_inv_mul_sum_Ico_kronecker`, `Filter.tendsto_inv_mul_sum_Icc_kronecker`: shifted discrete Kronecker lemmas on `Finset.Ico` and `Finset.Icc`.
- `Filter.tendsto_rpow_neg_mul_sum_Ico_rpow_mul_zero`: power-weighted discrete Cesàro decay.
- `ODE.tendsto_zero_of_deriv_add_mul_le`: integrating-factor asymptotic decay for `w' + c * w ≤ c * h`.
- `ODE.le_of_deriv_add_div_le`, `ODE.le_max_of_deriv_add_div_le`: power-law and uniform integrating-factor bounds for `E' + (c / t) * E ≤ C / t`.
- `Filter.le_prod_add_of_diff_add_div_succ_le`, `Filter.le_of_diff_add_div_succ_le`: exact product and uniform bounds for implicit first-order discrete damping inequalities.
- `Filter.tendsto_inv_mul_integral_rpow_neg_two`, `Filter.not_tendsto_inv_mul_integral_kronecker_of_const`, `ODE.not_tendsto_zero_of_integrable_damping`: active non-vacuity and sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Continuous Kronecker lemma for L1 functions, power-weighted Cesaro decay, and first-order differential/discrete integrating-factor bounds. (14 declarations; Attouch, Chbani, Peypouquet & Redont 2016; Móricz 1981)

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Boos & Cass 2000](https://doi.org/10.1093/oso/9780198501657.001.0001), *Classical and Modern Methods in Summability*; [Attouch, Chbani, Peypouquet & Redont 2016](https://doi.org/10.1007/s10107-016-0992-8), *Fast convergence of inertial dynamics and algorithms with asymptotic vanishing viscosity*; [Móricz 1981](https://doi.org/10.1007/bf01904871), *The Kronecker lemmas for multiple series and some applications*


### Kummer's Universal Convergence Test, Raabe's Test, Bertrand's Series, and Gauss's Ratio Test

`PaperLib.Analysis.SpecificLimits.KummerRaabe` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SpecificLimits/KummerRaabe.lean) · 36 public theorems · 3 definitions · 810 lines

When consecutive ratios `a (n + 1) / a n` of a strictly positive real series `∑' n, a n` tend to `1`, d'Alembert's ratio test is inconclusive. Comparing consecutive ratios against an auxiliary positive multiplier sequence `d : ℕ → ℝ` via the Kummer defect `Real.kummerDefect d a n = d n * (a n / a (n + 1)) - d (n + 1)` yields a universal necessary and sufficient criterion for summability together with an explicit quantitative tail bound, and a companion divergence criterion when `∑' n, (d n)⁻¹` diverges.

**Main declarations**

- `Real.kummerDefect`, `Real.kummerDefect_def`, `Real.kummerDefect_apply`, `Real.kummerDefect_mul_succ`, `Real.kummerDefect_const_mul_left`, `Real.kummerDefect_const_mul_right`, `Real.kummerDefect_natCast_add_one`: Kummer's consecutive ratio defect `d n * (a n / a (n + 1)) - d (n + 1)` and its telescoping and scaling identities.
- `Real.HasKummerWitness`, `Real.hasKummerWitness_def`, `Real.hasKummerWitness_iff`, `Real.HasKummerWitness.of_kummer`, `Real.HasKummerWitness.const_mul_pos`: typeclass predicate asserting existence of a positive multiplier sequence with a uniform positive Kummer margin.
- `Real.sum_range_nat_add_le_of_kummer`, `Real.summable_of_kummer`, `Real.tsum_nat_add_le_of_kummer`, `Real.summable_iff_hasKummerWitness`, `Real.not_summable_of_kummer_nonpos`: Kummer's quantitative tail bound, universal summability equivalence, and divergence criterion for strictly positive real series.
- `Real.hasKummerWitness_inv_succ_sq`, `Real.not_hasKummerWitness_inv_succ`, `Real.exists_hasKummerWitness_and_not_hasKummerWitness`: domain-authentic positive and negative witnesses for `Real.HasKummerWitness` on shifted `p`-series and harmonic series.
- `Real.summable_of_raabe`, `Real.tsum_nat_add_le_of_raabe`, `Real.summable_of_tendsto_raabe`, `Real.not_summable_of_raabe_le_one`, `Real.not_summable_of_tendsto_raabe_lt_one`: Raabe's quantitative tail bound, eventual and limit convergence tests, and eventual and limit divergence tests.
- `Real.summable_bertrand_iff`, `Real.not_summable_one_div_add_two_mul_log`: sharp `1 < p` summability equivalence for Bertrand's logarithmic `p`-series and divergence at `p = 1`.
- `Real.summable_iff_one_lt_of_gauss_ratio`: Gauss's hypergeometric ratio test characterizing summability via `1 < μ` under an `O((n + 1) ^ (-p))` remainder (`1 < p`).
- `Real.risingFactorialRatio`, `Real.risingFactorialRatio_def`, `Real.risingFactorialRatio_zero`, `Real.risingFactorialRatio_succ`, `Real.risingFactorialRatio_pos`, `Real.risingFactorialRatio_div_succ`, `Real.summable_risingFactorialRatio_iff`: rising-factorial ratio products `∏ k ∈ Finset.range n, ((k + α) / (k + β))` and their `1 < β - α` summability threshold.
- `Real.catalan_div_four_pow_eq_risingFactorialRatio`, `Real.summable_catalan_div_four_pow`, `Real.tsum_catalan_div_four_pow`, `Real.hasSum_catalan_div_four_pow`: rising-factorial representation, summability, and exact value `2` of the critical Catalan series `∑' n, (catalan n : ℝ) / 4 ^ n`.

**Literature-linked results**

- *theorem, close match* — Universal necessary and sufficient Kummer convergence/divergence tests together with Raabe, Bertrand, and Gauss refined ratio tests. (36 declarations; Tong 1994; Weniger 1989)

**Sources**: [Boos & Cass 2000](https://doi.org/10.1093/oso/9780198501657.001.0001), *Classical and Modern Methods in Summability*; [Pólya & Szegö 1972](https://doi.org/10.1007/978-3-642-61983-0), *Problems and Theorems in Analysis I*; [Tong 1994](https://doi.org/10.1080/00029890.1994.11996971), *Kummer's Test Gives Characterizations for Convergence or Divergence of all Positive Series*; [Weniger 1989](https://doi.org/10.1016/0167-7977(89)90011-7), *Nonlinear sequence transformations for the acceleration of convergence and the summation of divergent series*


### Lacunary and Hyper-Lacunary Positive Real Sequences

`PaperLib.Analysis.SpecificLimits.Lacunary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SpecificLimits/Lacunary.lean) · 38 public theorems · 2 definitions · 616 lines

A strictly positive real sequence `a : ℕ → ℝ` is *lacunary* (`Real.IsLacunarySeq a`) if its consecutive ratios `a (m + 1) / a m` are uniformly bounded below by some `q > 1`, and *hyper-lacunary* (`Real.IsHyperLacunarySeq a`) if `a (m + 1) / a m → +∞` as `m → ∞`.

**Main declarations**

- `Real.IsLacunarySeq`, `Real.isLacunarySeq_def`, `Real.isLacunarySeq_iff`, `Real.isLacunarySeq_iff_div`, `Real.IsLacunarySeq.pos`, `Real.IsLacunarySeq.strictMono`, `Real.IsLacunarySeq.shift`, `Real.IsLacunarySeq.const_mul`, `Real.IsLacunarySeq.pow`, `Real.IsLacunarySeq.tendsto_atTop`: lacunary positive real sequences and their closure and divergence API.
- `Real.IsHyperLacunarySeq`, `Real.isHyperLacunarySeq_def`, `Real.isHyperLacunarySeq_iff`, `Real.IsHyperLacunarySeq.pos`, `Real.IsHyperLacunarySeq.shift`, `Real.IsHyperLacunarySeq.const_mul`, `Real.IsHyperLacunarySeq.pow`, `Real.IsHyperLacunarySeq.eventually_mul_le`, `Real.IsHyperLacunarySeq.exists_shift_isLacunarySeq`, `Real.IsHyperLacunarySeq.tendsto_atTop`, `Real.IsHyperLacunarySeq.isLacunarySeq_of_lt_succ`: hyper-lacunary positive real sequences and their bridge to lacunary sequences.
- `Real.sum_range_succ_le_div_mul_of_mul_le`, `Real.sum_Icc_le_div_mul_of_mul_le`, `Real.IsHyperLacunarySeq.tendsto_sum_Ico_div`, `Real.IsHyperLacunarySeq.tendsto_sum_Icc_div`, `Real.IsHyperLacunarySeq.tendsto_sum_Icc_sq_div`, `Real.IsHyperLacunarySeq.tendsto_sqrt_sum_Icc_sq_div`: geometric prefix-sum bounds and hyper-lacunary $\ell^1$ and $\ell^2$ last-term dominance.
- `Real.sum_Icc_sq_nat_eq`, `Real.one_third_mul_sq_mul_le_sum_Icc_sq`, `Real.IsHyperLacunarySeq.eventually_mul_sq_sum_Icc_sq_le`, `Real.IsHyperLacunarySeq.exists_pos_mul_sq_sum_Icc_sq_le`, `Real.IsHyperLacunarySeq.eventually_le_last`, `Real.IsHyperLacunarySeq.eventually_sup'_Icc_eq`: classical square-sum identity, hyper-lacunary second-moment lower bounds, and eventual prefix maximality.
- `Real.isLacunarySeq_pow`, `Real.not_isHyperLacunarySeq_pow`, `Real.tendsto_sum_Icc_two_pow_div`, `Real.isHyperLacunarySeq_two_pow_two_pow`, `Real.isLacunarySeq_two_pow_two_pow`, `Real.half_mul_sq_sum_Icc_sq_le_two_pow_two_pow`, `Real.not_isLacunarySeq_const_one`: concrete examples, strict separation, and sharpness.

**Literature-linked results**

- *theorem, close match* — Geometric prefix-sum domination, weighted second-moment bounds, and last-term asymptotic equivalence for hyper-lacunary sequences. (38 declarations; Salem & Zygmund 1947; Weiss 1959)

**Sources**: [Zygmund 2003](https://doi.org/10.1017/cbo9781316036587), *Trigonometric Series*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Salem & Zygmund 1947](https://doi.org/10.1073/pnas.33.11.333), *On Lacunary Trigonometric Series*; [Weiss 1959](https://doi.org/10.1090/s0002-9947-1959-0108681-8), *The law of the iterated logarithm for lacunary trigonometric series.*


### Bounded-Ratio Interval Cardinality and Zygmund's Uniform Difference Lemma

`PaperLib.Analysis.SpecificLimits.LacunaryDifference` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SpecificLimits/LacunaryDifference.lean) · 46 public theorems · 1 definitions · 1,029 lines

Let `a : ℕ → ℝ` be a positive sequence satisfying the Hadamard lacunarity condition `q * a k ≤ a (k + 1)` with `1 < q`. This module formalizes two classical counting pillars of lacunary analysis (Zygmund, *Trigonometric Series*, Vol. I):

1. **Bounded-ratio interval cardinality**: on `[K₀, ∞)`, the indices `k` landing in `[A, B]` (`0 < A ≤ B`) form a finite set of cardinality at most `⌊Real.log (B / A) / Real.log q⌋₊ + 1`, yielding global bounds on `ℕ` for eventually lacunary sequences (`K₀ + ⌊Real.log (B / A) / Real.log q⌋₊ + 1`) and `A`-independent bounds on `[A, C * A]` (`1 ≤ C`).
2. **Zygmund's uniform difference lemma**: for every `c ≥ 0`, the off-diagonal difference fiber `{p : ℕ × ℕ | p.1 ≠ p.2 ∧ a p.1 - a p.2 = c}` is finite and uniformly bounded in cardinality by `Real.zygmundDiffBound q = ⌊Real.log (q / (q - 1)) / Real.log q⌋₊ + 1` (or `K₀ + Real.zygmundDiffBound q` when `a` is strictly increasing and eventually `q`-lacunary from `K₀`), with `1`-indexed and natural/integer-sequence specializations, the dyadic positive witness `2 ^ k`, and the arithmetic progression sharpness counterexample `k`.

**Main declarations**

- `Real.zygmundDiffBound`, `Real.zygmundDiffBound_def`, `Real.zygmundDiffBound_pos`, `Real.zygmundDiffBound_two`: explicit `q`-only bound `⌊Real.log (q / (q - 1)) / Real.log q⌋₊ + 1` in Zygmund's uniform difference lemma.
- `Real.finite_setOf_ge_and_mem_Icc_of_mul_le`, `Real.ncard_setOf_ge_and_mem_Icc_le_of_mul_le`, `Real.card_filter_mem_Icc_le_of_mul_le`, `Real.finite_setOf_mem_Icc_of_mul_le`, `Real.ncard_setOf_mem_Icc_le_of_mul_le`, `Real.card_filter_mem_Icc_le_add_of_mul_le`, `Real.finite_setOf_ge_and_le_mul_le_of_mul_le`, `Real.ncard_setOf_ge_and_le_mul_le_of_mul_le`, `Real.card_filter_le_mul_le_of_mul_le`, `Real.finite_setOf_le_mul_le_of_mul_le`, `Real.ncard_setOf_le_mul_le_of_mul_le`, `Real.IsLacunarySeq.finite_setOf_mem_Icc`, `Real.IsLacunarySeq.exists_ncard_setOf_le_mul_le`: bounded-ratio interval cardinality bounds.
- `Real.finite_offDiag_sub_eq_of_strictMono_of_mul_le`, `Real.ncard_offDiag_sub_eq_le_of_strictMono_of_mul_le`, `Real.card_filter_offDiag_sub_eq_le_of_strictMono_of_mul_le`, `Real.finite_offDiag_Ici_one_sub_eq_of_strictMonoOn_of_mul_le`, `Real.ncard_offDiag_Ici_one_sub_eq_le_of_strictMonoOn_of_mul_le`, `Real.card_filter_Icc_one_offDiag_sub_eq_le_of_strictMonoOn_of_mul_le`, `Real.finite_offDiag_sub_eq_of_mul_le`, `Real.ncard_offDiag_sub_eq_le_of_mul_le`, `Real.card_filter_offDiag_sub_eq_le_of_mul_le`, `Real.finite_offDiag_Ici_one_sub_eq_of_mul_le`, `Real.ncard_offDiag_Ici_one_sub_eq_le_of_mul_le`, `Real.card_filter_Icc_one_offDiag_sub_eq_le_of_mul_le`, `Real.IsLacunarySeq.finite_offDiag_sub_eq`, `Real.IsLacunarySeq.exists_ncard_offDiag_sub_eq_le`: Zygmund's uniform difference lemma for real sequences.
- `Nat.finite_offDiag_Ici_one_intCast_sub_eq_of_mul_le`, `Nat.ncard_offDiag_Ici_one_intCast_sub_eq_le_of_mul_le`, `Nat.card_filter_Icc_one_offDiag_intCast_sub_eq_le_of_mul_le`, `Nat.finite_offDiag_Ici_one_eq_add_of_mul_le`, `Nat.ncard_offDiag_Ici_one_eq_add_le_of_mul_le`, `Nat.card_filter_Icc_one_offDiag_eq_add_le_of_mul_le`, `Nat.finite_offDiag_intCast_sub_eq_of_strictMono_of_mul_le`, `Nat.ncard_offDiag_intCast_sub_eq_le_of_strictMono_of_mul_le`, `Nat.card_filter_offDiag_intCast_sub_eq_le_of_strictMono_of_mul_le`, `Nat.finite_offDiag_eq_add_of_strictMono_of_mul_le`, `Nat.ncard_offDiag_eq_add_le_of_strictMono_of_mul_le`, `Nat.card_filter_offDiag_eq_add_le_of_strictMono_of_mul_le`: integer-difference and natural-addition corollaries for `m : ℕ → ℕ`.
- `Nat.ncard_offDiag_Ici_one_two_pow_intCast_sub_eq_le`, `Nat.ncard_offDiag_two_pow_intCast_sub_eq_one`, `Nat.card_filter_Icc_one_offDiag_id_intCast_sub_eq_one`, `Nat.not_exists_bound_card_filter_Icc_one_offDiag_id_intCast_sub_eq_one`: geometric witness and arithmetic-progression sharpness counterexample.

**Literature-linked results**

- *theorem, close match* — Finite interval-counting estimates and Zygmund's uniform difference bound separating exponential lacunary sums. (46 declarations; Salem & Zygmund 1947; Weiss 1959)

**Sources**: [Zygmund 2003](https://doi.org/10.1017/cbo9781316036587), *Trigonometric Series*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Salem & Zygmund 1947](https://doi.org/10.1073/pnas.33.11.333), *On Lacunary Trigonometric Series*; [Weiss 1959](https://doi.org/10.1090/s0002-9947-1959-0108681-8), *The law of the iterated logarithm for lacunary trigonometric series.*


### Logarithmic Power-Series Tail Integrals and Integral-Comparison Sum Bounds

`PaperLib.Analysis.SpecificLimits.LogPowerSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SpecificLimits/LogPowerSeries.lean) · 28 public theorems · 1 definitions · 665 lines

This module develops the closed-form improper tail integral `Real.logPowerIntegralTail a b s = (Real.log (a * b) * s + 1) / (s ^ 2 * b ^ s)` for the logarithmic power-law integrand `x ↦ Real.log (a * x) / x ^ (s + 1)` on `(b, ∞)`, together with its exact antiderivative, integrability and improper integral evaluation, sharp antitonicity thresholds, finite-horizon and uniform discrete sum upper bounds, strict monotonicity in the exponent `s`, and sharpness counterexamples.

**Main declarations**

- `Real.logPowerIntegralTail`, `Real.logPowerIntegralTail_def`, `Real.logPowerIntegralTail_one_right`, `Real.logPowerIntegralTail_zero_right`, `Real.logPowerIntegralTail_eq_add`, `Real.logPowerIntegralTail_pos`, `Real.logPowerIntegralTail_nonneg`: explicit closed-form tail integral function `(Real.log (a * b) * s + 1) / (s ^ 2 * b ^ s)` and its algebraic and positivity API.
- `Real.hasDerivAt_neg_logPowerIntegralTail`, `Real.tendsto_logPowerIntegralTail_atTop`, `Real.intervalIntegral_log_mul_div_rpow`, `Real.integrableOn_log_mul_div_rpow_Ioi`, `Real.integral_Ioi_log_mul_div_rpow`: exact antiderivative, vanishing at `atTop`, finite-interval FTC evaluation, improper integrability on `(b, ∞)`, and exact improper integral evaluation for all `0 < a`, `0 < b`, and `0 < s`.
- `Real.hasDerivAt_log_mul_div_rpow`, `Real.antitoneOn_log_mul_div_rpow`, `Real.antitoneOn_log_mul_div_rpow_Ici_two`: derivative formula and sharp antitonicity of `x ↦ Real.log (a * x) / x ^ (s + 1)` on `[x₀, ∞)` under `1 ≤ (s + 1) * Real.log (a * x₀)`, with specialization to `[2, ∞)` for `1 ≤ a` and `1 ≤ s`.
- `Real.sum_Icc_succ_log_mul_div_rpow_le_sub`, `Real.sum_Icc_succ_log_mul_div_rpow_le`, `Real.log_add_sum_Icc_three_log_mul_div_rpow_le`, `Real.sum_Icc_one_log_mul_div_rpow_le`, `Real.sum_Icc_one_log_mul_div_rpow_le_of_one_le`, `Real.sum_Icc_one_log_mul_div_rpow_le_tail_one`, `Real.summable_log_mul_div_rpow`: integral comparison bounds for finite partial sums (including the exact bound on `{1} ∪ [3, T]`, the complete bound retaining the `t = 2` term, and the `[1, ∞)` bound when `1 ≤ (s + 1) * log a`) and summability of the shifted logarithmic power series.
- `Real.strictAntiOn_logPowerIntegralTail`, `Real.logPowerIntegralTail_lt_of_lt`, `Real.logPowerIntegralTail_le_of_le`: strict antitonicity of `s ↦ Real.logPowerIntegralTail a b s` on `(0, ∞)` whenever `1 ≤ a * b` and `1 ≤ b`.
- `Real.logPowerIntegralTail_two_two_three`, `Real.logPowerIntegralTail_two_two_three_pos`, `Real.log_add_logPowerIntegralTail_two_two_three_lt_sum_Icc`, `Real.not_sum_Icc_log_mul_div_rpow_le_log_add_tail_two`: concrete numerical evaluation and sharpness counterexample demonstrating that omitting the `t = 2` term breaks the `[2, ∞)` tail bound at `a = 2`, `s = 3`, `T = 2`.

**Literature-linked results**

- *theorem, close match* — Antiderivative evaluation, improper integrability, sharp antitonicity thresholds, and integral-comparison bounds for logarithmic power sums. (28 declarations; Weniger 1989; Qi 2010)

**Sources**: [Pólya & Szegö 1972](https://doi.org/10.1007/978-3-642-61983-0), *Problems and Theorems in Analysis I*; [Mitrinović 1970](https://doi.org/10.1007/978-3-642-99970-3), *Analytic Inequalities*; [Weniger 1989](https://doi.org/10.1016/0167-7977(89)90011-7), *Nonlinear sequence transformations for the acceleration of convergence and the summation of divergent series*; [Qi 2010](https://doi.org/10.1155/2010/493058), *Bounds for the Ratio of Two Gamma Functions*


### Affine Nested Power Radicals and Fixed-Point Convergence Criteria

`PaperLib.Analysis.SpecificLimits.NestedRadical` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SpecificLimits/NestedRadical.lean) · 25 public theorems · 2 definitions · 524 lines

This module develops a reusable analytic framework for finite and infinite nested radicals of the form `(a₀ + b₀ * (a₁ + b₁ * (⋯ (a_{N-1} + b_{N-1} * t) ^ α ⋯)) ^ α) ^ α` on `ℝ` for exponents `0 < α < 1`, together with the square-root specialization using `Real.sqrt`. Given a positive trajectory `x : ℕ → ℝ` solving the one-step functional relation `x k = (a k + b k * x (k + 1)) ^ α`, formal substitution gives exact finite identities `nestedRadical α a b N (x N) = x 0` at every depth `N`, whereas analytic convergence of the truncated approximants `nestedRadical α a b N 0` (or `nestedRadical α a b N (t N)` for `0 ≤ t N ≤ x N`) requires asymptotic control of `(a N ^ α / x N) ^ (α ^ N) → 1`.

**Main declarations**

- `Real.nestedRadical`: depth-`N` nested `α`-power radical on sequences `a, b : ℕ → ℝ` with terminal value `t : ℝ`.
- `Real.nestedSqrt`: depth-`N` nested square-root radical built from `Real.sqrt`.
- `Real.nestedRadical_shift`, `Real.nestedSqrt_shift`: inner-step unfolding identities appending a single radical layer at depth `N`.
- `Real.nestedRadical_nonneg`, `Real.nestedRadical_mono_tail`, `Real.nestedRadical_mono_depth`: positivity and monotonicity properties for nonnegative coefficients.
- `Real.nestedRadical_le_of_fixedPoint`, `Real.nestedSqrt_le_of_fixedPoint`: exactness at `t = x N` and upper bound `≤ x 0` for `0 ≤ t ≤ x N`.
- `Real.rpow_pow_le_nestedRadical_div`: normalized ratio lower bound `(t / x N) ^ (α ^ N) ≤ nestedRadical α a b N t / x 0`.
- `Real.tendsto_nestedRadical_of_fixedPoint`, `Real.tendsto_nestedRadical_zero_of_fixedPoint`, `Real.tendsto_nestedSqrt_of_fixedPoint`, `Real.tendsto_nestedSqrt_zero_of_fixedPoint`: convergence of truncated nested radicals to `x 0` when `(a N ^ α / x N) ^ (α ^ N) → 1`.
- `Real.exists_nestedSqrt_lt_fixedPoint`: Vijayaraghavan-type superexponential sharpness witness with `a k > 0`, `b k > 0`, `x k > 0`, and `x k = √(a k + b k * x (k + 1))` whose zero-terminated approximants converge to a finite limit `≤ (2 / 3) * x 0 < x 0`.

**Literature-linked results**

- *theorem, close match* — Depth monotonicity, exact finite-step recurrence identities, and contractive fixed-point convergence of infinite nested radicals. (25 declarations; Landau 1992; Landau 1994)

**Sources**: [Pólya & Szegö 1972](https://doi.org/10.1007/978-3-642-61983-0), *Problems and Theorems in Analysis I*; [Beckenbach & Bellman 1961](https://doi.org/10.1007/978-3-642-64971-4), *Inequalities*; [Landau 1992](https://doi.org/10.1137/0221009), *Simplification of Nested Radicals*; [Landau 1994](https://doi.org/10.1007/bf03024284), *How to tangle with a nested radical*


### Multi-Scale Stampacchia–De Giorgi Iteration, Simultaneous Absorption, and Discrete Bihari–LaSalle

`PaperLib.Analysis.SpecificLimits.NonlinearIteration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SpecificLimits/NonlinearIteration.lean) · 36 public theorems · 3 definitions · 846 lines

Flags: 2 formalization caveats

Extending `TauCeti.Analysis.SpecificLimits.{Stampacchia, FastGeometric, Absorption}`, this module establishes multi-term Stampacchia finite-extinction bounds, coupled vector De Giorgi superlinear recurrences, explicit-constant and simultaneous multi-exponent concentric-radii absorption, and discrete sublinear Bihari–LaSalle and Ou-Iang inequalities, with active `Fin 2` and `ℕ` witnesses.

**Main declarations**

- `SpecificLimits.multiStampacchiaShift`, `SpecificLimits.multiStampacchiaShift_eq_of_unique`, `SpecificLimits.apply_add_multiStampacchiaShift_eq_zero`: multi-scale Stampacchia shift, singleton reduction, and finite-extinction theorem.
- `SpecificLimits.sum_le_geom_of_le_mul_pow_mul_sum_rpow`, `SpecificLimits.le_geom_of_le_mul_pow_mul_sum_rpow`, `SpecificLimits.sum_le_rpow_neg_inv_pow_mul_of_le_mul_pow_mul_sum_rpow`, `SpecificLimits.le_rpow_neg_inv_pow_mul_of_le_mul_pow_mul_sum_rpow`, `SpecificLimits.tendsto_sum_atTop_zero_of_le_mul_pow_mul_sum_rpow`, `SpecificLimits.tendsto_atTop_zero_of_le_mul_pow_mul_sum_rpow`: coupled vector De Giorgi recurrences.
- `SpecificLimits.absorptionRatio`, `SpecificLimits.absorptionConst`, `SpecificLimits.absorptionRatio_mem_Ioo`, `SpecificLimits.mul_absorptionRatio_rpow_neg_mem_Ico`, `SpecificLimits.absorptionConst_pos`, `SpecificLimits.le_absorptionConst_mul_rpow_add_of_le_mul_add`, `SpecificLimits.exists_le_mul_sum_mul_rpow_add_of_le_mul_add`: explicit and multi-exponent absorption.
- `SpecificLimits.rpow_one_sub_le_of_le_add_mul_rpow`, `SpecificLimits.le_rpow_one_div_sub_of_le_add_mul_rpow`, `SpecificLimits.le_prod_mul_rpow_of_le_one_add_mul_add_mul_rpow`, `SpecificLimits.le_sqrt_add_sum_of_sq_le_sq_add_add_two_mul`: discrete Bihari–LaSalle and Ou-Iang.
- `SpecificLimits.exists_fin_two_multiStampacchia_eq_zero`, `SpecificLimits.exists_fin_two_coupled_deGiorgi_tendsto_zero`, `SpecificLimits.exists_pos_bihari_lasalle_and_ou_iang`: active non-vacuity witnesses on `Fin 2` and `ℕ`.

**Literature-linked results**

- *theorem, close match* — Multi-term Stampacchia-De Giorgi finite extinction, simultaneous multi-scale absorption, and discrete Bihari-LaSalle inequalities. (36 declarations; Simon 1977; Bihari 1956; Yang 1983; Moser 1960)

**Sources**: [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Mitrinović 1970](https://doi.org/10.1007/978-3-642-99970-3), *Analytic Inequalities*; [Simon 1977](https://doi.org/10.1007/bf01214218), *On a theorem of de Giorgi and Stampacchia*; [Bihari 1956](https://doi.org/10.1007/bf02022967), *A generalization of a lemma of bellman and its application to uniqueness problems of differential equations*; [Yang 1983](https://doi.org/10.1016/0362-546x(83)90055-x), *On some new discrete inequalities of the Bellman-Bihari type*; [Moser 1960](https://doi.org/10.1002/cpa.3160130308), *A new proof of de Giorgi's theorem concerning the regularity problem for elliptic differential equations*


### Power Series Summability Methods, $P$-Density, and $P$-Statistical Convergence

`PaperLib.Analysis.SpecificLimits.PowerSeriesMethod` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SpecificLimits/PowerSeriesMethod.lean) · 87 public theorems · 15 definitions · 1,407 lines

Nonnegative power series summability methods $P = (s_j)_{j \in \mathbb{N}}$ with positive radius of convergence $0 < R \le \infty$, Boos's regularity characterization, $P$-density on $\mathbb{N}$, $P$-statistical convergence (`PaperLib.PowerSeriesMethod.TendstoPStat`) on pseudometric and normed spaces, the full Šalát-type decomposition theorem characterization over arbitrary finite or infinite radius of convergence, and concrete Abel, Borel, and parity power series witnesses.

**Main declarations**

- `PaperLib.PowerSeriesMethod`, `PaperLib.PowerSeriesMethod.ofZeroPos`, `PaperLib.PowerSeriesMethod.ofSummablePos`, `PaperLib.PowerSeriesMethod.radius`, `PaperLib.PowerSeriesMethod.tendstoFilter`, `PaperLib.PowerSeriesMethod.eval`, `PaperLib.PowerSeriesMethod.indicatorEval`: canonical power series method carrier and its monotone evaluation and subset-indicator sums inside the radius of convergence.
- `PaperLib.PowerSeriesMethod.IsPConvergent`, `PaperLib.PowerSeriesMethod.IsRegular`, `PaperLib.PowerSeriesMethod.isRegular_iff_forall_tendsto_div`, `PaperLib.PowerSeriesMethod.IsRegular.isPConvergent_of_tendsto`: $P$-convergence, Boos's necessary and sufficient criterion for regularity, and extension to real Banach spaces.
- `PaperLib.PowerSeriesMethod.HasPDensity`, Boolean zero-density and complement calculus, and `PaperLib.PowerSeriesMethod.IsRegular.infinite_compl_of_hasPDensity_zero`: $P$-density of subsets of `ℕ`.
- `PaperLib.PowerSeriesMethod.TendstoPStat`, `PaperLib.PowerSeriesMethod.TendstoPStat.unique`, `PaperLib.PowerSeriesMethod.tendstoPStat_iff_exists_hasPDensity_zero_tendsto`: $P$-statistical convergence, algebraic closure, squeeze bounds, and the Šalát-type decomposition theorem for arbitrary $0 < R \le \infty$.
- `PaperLib.PowerSeriesMethod.abelMethod`, `PaperLib.PowerSeriesMethod.borelMethod`, `PaperLib.PowerSeriesMethod.parityMethod`, `PaperLib.PowerSeriesMethod.parityMethodZeroPos`: concrete regular power series methods and non-convergent $P$-statistically convergent sequences.

**Literature-linked results**

- *theorem, close match* — Boos regularity characterization and Salat-type decomposition theorem for power-series statistical convergence over finite or infinite radius. (87 declarations; Ünver & Orhan 2019; Şahin Bayram 2021; Borwein & Kratz 1989; Borwein & Kratz 1994)

**Sources**: [Boos & Cass 2000](https://doi.org/10.1093/oso/9780198501657.001.0001), *Classical and Modern Methods in Summability*; [Loday-Richaud 2016](https://doi.org/10.1007/978-3-319-29075-1), *Divergent Series, Summability and Resurgence II*; [Mitschi & Sauzin 2016](https://doi.org/10.1007/978-3-319-28736-2), *Divergent Series, Summability and Resurgence I*; [Ünver & Orhan 2019](https://doi.org/10.1080/01630563.2018.1561467), *Statistical Convergence with Respect to Power Series Methods and Applications to Approximation Theory*; [Şahin Bayram 2021](https://doi.org/10.1007/s11117-020-00801-6), *Criteria for statistical convergence with respect to power series methods*; [Borwein & Kratz 1989](https://doi.org/10.1016/0022-247x(89)90236-9), *On relations between weighted mean and power series methods of summability*; [Borwein & Kratz 1994](https://doi.org/10.1017/s0305004100072133), *An O-Tauberian theorem and a high indices theorem for power series methods of summability*; [Jakimovski, Meyer-König & Zeller 1981](https://doi.org/10.1090/s0002-9947-1981-0613798-7), *Power Series Methods of Summability: Positivity and Gap Perfectness*


### Quadratic Recurrence Decay, Logarithmic Scale Interpolation, and Fatou Lower-Limit Finiteness

`PaperLib.Analysis.SpecificLimits.QuadraticRecurrence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SpecificLimits/QuadraticRecurrence.lean) · 33 public theorems · 1 definitions · 658 lines

This module develops three reusable analytical tools:

1. **Quadratic step map and $O(1/k)$ recurrence decay**: for `c > 0`, `TauCeti.quadraticStep c x = x - c⁻¹ * x ^ 2` is strictly increasing on `[0, c / 2]`, bounded by `c / 4`, and maps `c / k` strictly below `c / (k + 1)` for `k ≥ 1`. Nonnegative sequences with `a (k + 1) ≤ a k - c⁻¹ * (a k) ^ 2` and `a 0 < c`, `a 1 < c / 2` (or `a 0 ≤ c / 2`) obey `a k < c / (k + 1)`, with 1-indexed, finite-horizon, and `a k → 0` forms.
2. **Discrete-to-logarithmic scale interpolation**: monotone functions `g` on `(0, r₀]` with `g (r₀ / b ^ n) ≤ C / n` (`b > 1`, `C ≥ 0`) satisfy `g δ ≤ (2 * C * Real.log b) / Real.log (r₀ / δ)` on `(0, r₀ / b]`, with unit-scale and shifted `C / (n + 1)` variants.
3. **Fatou scaled lower-limit finiteness**: on any measure space `(Ω, μ)`, `ℝ≥0∞`-valued `∫⁻ ω, (n : ℝ≥0∞) * f n ω ∂μ ≤ C` (`C ≠ ⊤`) yields `∫⁻ ω, liminf ... ∂μ ≤ C` and a.e. finiteness; for nonnegative integrable real `g n` with `∫ ω, g n ω ∂μ ≤ C / n`, the real lower limit `liminf (fun n ↦ (n : ℝ) * g n ω) atTop` is a.e. bounded/cobounded, a.e. nonnegative, integrable, and has integral `≤ C`, with frequent pointwise bounds.

**Main declarations**

- `TauCeti.quadraticStep`, `TauCeti.quadraticStep_def`, `TauCeti.quadraticStep_zero`, `TauCeti.quadraticStep_self`, `TauCeti.quadraticStep_nonneg`, `TauCeti.quadraticStep_le_self`, `TauCeti.quadraticStep_le_div_four`, `TauCeti.strictMonoOn_quadraticStep`, `TauCeti.monotoneOn_quadraticStep`, `TauCeti.quadraticStep_div_nat_lt`, `TauCeti.quadraticStep_div_nat_succ_lt`.
- `TauCeti.lt_div_nat_add_one_of_quadraticStep_le`, `TauCeti.lt_div_nat_add_one_of_le_half`, `TauCeti.lt_div_nat_of_quadraticStep_le`, `TauCeti.le_div_nat_of_quadraticStep_le`, `TauCeti.lt_div_nat_of_quadraticStep_le_horizon`, `TauCeti.tendsto_zero_of_quadraticStep_le`.
- `TauCeti.le_two_mul_log_div_log_of_geom_scale_le`, `TauCeti.le_two_mul_log_div_log_inv_of_geom_scale_le`, `TauCeti.le_mul_log_div_log_inv_of_geom_scale_le_succ`.
- `MeasureTheory.lintegral_liminf_nat_mul_le`, `MeasureTheory.ae_liminf_nat_mul_lt_top`, `MeasureTheory.lintegral_liminf_ofReal_nat_mul_le`, `MeasureTheory.ae_liminf_ofReal_nat_mul_lt_top`, `MeasureTheory.ae_isBoundedUnder_ge_nat_mul`, `MeasureTheory.ae_isCoboundedUnder_ge_nat_mul`, `MeasureTheory.ae_liminf_nat_mul_nonneg`, `MeasureTheory.ae_exists_nonneg_frequently_nat_mul_le`, `MeasureTheory.integrable_liminf_nat_mul`, `MeasureTheory.integral_liminf_nat_mul_le`.
- `TauCeti.exists_quadraticStep_recurrence_witness`, `TauCeti.not_monotoneOn_quadraticStep_Icc`, `MeasureTheory.exists_dirac_liminf_nat_mul_witness`, `MeasureTheory.exists_volume_Icc_liminf_nat_mul_witness`.

**Literature-linked results**

- *theorem, close match* — Explicit O(1/k) decay from discrete quadratic dissipation, logarithmic scale interpolation, and Fatou lower-limit integrability. (33 declarations; Simon 1977; Moser 1960; Yang 1983)

**Sources**: [Mitrinović 1970](https://doi.org/10.1007/978-3-642-99970-3), *Analytic Inequalities*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Simon 1977](https://doi.org/10.1007/bf01214218), *On a theorem of de Giorgi and Stampacchia*; [Moser 1960](https://doi.org/10.1002/cpa.3160130308), *A new proof of de Giorgi's theorem concerning the regularity problem for elliptic differential equations*; [Yang 1983](https://doi.org/10.1016/0362-546x(83)90055-x), *On some new discrete inequalities of the Bellman-Bihari type*


### Conditional Convergence and the Riemann Series Rearrangement Theorem

`PaperLib.Analysis.SpecificLimits.RiemannRearrangement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SpecificLimits/RiemannRearrangement.lean) · 48 public theorems · 11 definitions · 1,127 lines

In `Mathlib`, `Summable` and `HasSum` over `ℕ` express unconditional summability with respect to the `atTop` filter of finite subsets of `ℕ`. For signed or vector-valued series whose partial sums converge only because of cancellation in the natural order of summation, one must distinguish ordinary ordered partial-sum convergence from absolute and unconditional summability.

**Main declarations**

- `Filter.IsSeriesConvergent`, `Filter.isSeriesConvergent_def`, `Filter.isSeriesConvergent_iff`: ordinary ordered convergence of `∑ k, a k` via `Tendsto (fun N ↦ ∑ k ∈ Finset.range N, a k) atTop (𝓝 l)`, together with algebraic closure lemmas, vanishing of the general term (`Filter.IsSeriesConvergent.tendsto_zero`), and `Filter.isSeriesConvergent_of_hasSum` / `Filter.isSeriesConvergent_of_summable`.
- `Filter.IsAbsolutelyConvergent`, `Filter.isAbsolutelyConvergent_def`, `Filter.isAbsolutelyConvergent_iff`, `Filter.isAbsolutelyConvergent_iff_summable_norm`, `Filter.IsAbsolutelyConvergent.summable`, `Filter.isAbsolutelyConvergent_iff_summable`, `Filter.IsAbsolutelyConvergent.isSeriesConvergent`, `Filter.IsAbsolutelyConvergent.hasSum_comp_perm`, `Filter.IsAbsolutelyConvergent.tendsto_sum_range_comp_perm`: absolute series convergence and invariance under arbitrary permutations `Equiv.Perm ℕ`.
- `Filter.IsConditionallyConvergent`, `Filter.isConditionallyConvergent_def`, `Filter.isConditionallyConvergent_iff`, `Filter.IsConditionallyConvergent.not_summable_posPart`, `Filter.IsConditionallyConvergent.not_summable_negPart`, `Filter.IsConditionallyConvergent.tendsto_sum_posPart_atTop`, `Filter.IsConditionallyConvergent.tendsto_sum_negPart_atTop`, `Filter.IsConditionallyConvergent.infinite_pos`, `Filter.IsConditionallyConvergent.infinite_neg`: conditional series convergence and divergence of positive and negative parts.
- `Filter.IsConditionallyConvergent.exists_perm_tendsto_sum_range`, `Filter.IsConditionallyConvergent.exists_perm_tendsto_atTop`, `Filter.IsConditionallyConvergent.exists_perm_tendsto_atBot`, `Filter.IsConditionallyConvergent.exists_perm_not_tendsto`, `Filter.IsConditionallyConvergent.riemann_rearrangement`: Riemann's series rearrangement theorem over `ℕ`.
- `Filter.IsConditionallyConvergent.exists_perm_pnat_tendsto`, `Filter.IsConditionallyConvergent.exists_perm_pnat_tendsto_atTop`, `Filter.IsConditionallyConvergent.exists_perm_pnat_tendsto_atBot`, `Filter.IsConditionallyConvergent.exists_perm_pnat_not_tendsto`, `Filter.IsConditionallyConvergent.riemann_rearrangement_pnat`: `1`-indexed `ℕ+` bridge via `Nat.succPNat`.
- `Filter.isConditionallyConvergent_alternating_harmonic`, `Filter.exists_isSeriesConvergent_not_summable`: conditional convergence of the alternating harmonic series `(-1)^n / (n + 1)` and strict separation between `Filter.IsSeriesConvergent` and `Summable`.

**Literature-linked results**

- *theorem, close match* — Riemann's rearrangement theorem for conditionally convergent real series achieving arbitrary extended-real partial-sum limit behavior. (48 declarations; Stoller 1977; Schaefer 1981; Smith 1975)

**Sources**: [Pólya & Szegö 1972](https://doi.org/10.1007/978-3-642-61983-0), *Problems and Theorems in Analysis I*; [Conway 1978](https://doi.org/10.1007/978-1-4612-6313-5), *Functions of One Complex Variable I*; [Stoller 1977](https://doi.org/10.2140/pjm.1977.73.227), *The convergence-preserving rearrangements of real infinite series*; [Schaefer 1981](https://doi.org/10.1080/00029890.1981.11995179), *Sum-Preserving Rearrangements of Infinite Series*; [Smith 1975](https://doi.org/10.1090/s0002-9939-1975-0352772-8), *Rearrangements of Conditionally Convergent Real Series with Preassigned Cycle Type*


### Silverman–Toeplitz Summability, Stolz–Cesàro Theorems, and Multiplicative Limits

`PaperLib.Analysis.SpecificLimits.StolzCesaro` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SpecificLimits/StolzCesaro.lean) · 37 public theorems · 5 definitions · 910 lines

Triangular matrix summability transforms on real modules and real seminormed spaces, the Silverman–Toeplitz characterization of regular summability matrices via uniform row `ℓ¹`-bounds, weighted Riesz means, Kronecker's summation-by-parts lemma, vector-valued and order-theoretic Stolz–Cesàro theorems in divergent-denominator (`· / ∞`) and vanishing-denominator (`0 / 0`) regimes, Cauchy's multiplicative root-ratio and geometric-mean limit theorems, and sharpness witnesses.

**Main declarations**

- `Filter.toeplitzTransform`, `Filter.IsRegularMatrix`: triangular Toeplitz transform and Toeplitz regularity of `W : ℕ → ℕ → ℝ`.
- `Filter.tendsto_toeplitzTransform_zero_of_row_l1_le`, `Filter.IsRegularMatrix.tendsto_toeplitzTransform`, `Filter.isRegularMatrix_iff_forall_tendsto`: the Silverman–Toeplitz theorem and its necessary and sufficient characterization.
- `Filter.rieszKernel`, `Filter.rieszMean`, `Filter.isRegularMatrix_rieszKernel`, `Filter.Tendsto.rieszMean`, `Filter.tendsto_inv_smul_sum_kronecker`: weighted Riesz summability means and Kronecker's lemma in real seminormed spaces.
- `Filter.tendsto_stolz_cesaro_atTop`, `Filter.stolz_cesaro_liminf_limsup_bounds`, `Filter.tendsto_stolz_cesaro_zero`: vector-valued Stolz–Cesàro theorems and `liminf`/`limsup` oscillation bounds.
- `Real.tendsto_rpow_inv_of_tendsto_div`, `Real.tendsto_rpow_inv_atTop_of_tendsto_div_atTop`, `Real.tendsto_geomMean_of_tendsto`: Cauchy's root-ratio and geometric Cesàro mean theorems.
- `Filter.cesaroKernel`, `Filter.isRegularMatrix_cesaroKernel`, `Filter.not_isRegularMatrix_zero`, `Filter.exists_isRegularMatrix_and_not_isRegularMatrix`, `Filter.exists_not_tendsto_and_tendsto_cesaroKernel`, `Real.exists_tendsto_rpow_inv_and_not_tendsto_div`: non-vacuity and converse-sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Silverman-Toeplitz regularity criterion, Kronecker summation by parts, and vector/order-theoretic Stolz-Cesaro and Cauchy root-ratio theorems. (37 declarations; Hardy & Littlewood 1914; Borwein & Kratz 1989; Ünver & Orhan 2019)

**Sources**: [Boos & Cass 2000](https://doi.org/10.1093/oso/9780198501657.001.0001), *Classical and Modern Methods in Summability*; [Pólya & Szegö 1972](https://doi.org/10.1007/978-3-642-61983-0), *Problems and Theorems in Analysis I*; [Hardy & Littlewood 1914](https://doi.org/10.1112/plms/s2-13.1.174), *Tauberian Theorems Concerning Power Series and Dirichlet's Series whose Coefficients are Positive*; [Borwein & Kratz 1989](https://doi.org/10.1016/0022-247x(89)90236-9), *On relations between weighted mean and power series methods of summability*; [Ünver & Orhan 2019](https://doi.org/10.1080/01630563.2018.1561467), *Statistical Convergence with Respect to Power Series Methods and Applications to Approximation Theory*


### Density of Finite Subsums of Divergent Null Sequences

`PaperLib.Analysis.SpecificLimits.SubsumDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SpecificLimits/SubsumDensity.lean) · 7 public theorems · 0 definitions · 246 lines

If $(x_n)_{n \in \mathbb{N}}$ is a nonnegative sequence of real numbers converging to $0$ whose series $\sum_{n=0}^\infty x_n$ diverges, then for every cutoff $N \in \mathbb{N}$ the set of nonempty finite tail subsums $\sum_{n \in I} x_n$ ($I \subseteq \mathbb{N}_{\ge N}$ finite and nonempty) is dense in $[0, \infty)$, with closure equal to $[0, \infty)$. In particular, the set of all finite subsums and the set of finite positive-index subsums are both dense in $[0, \infty)$. Includes concrete harmonic verification and sharpness counterexamples for both the null-limit and divergence hypotheses.

**Main declarations**

- `Real.closure_finset_sum_ge_eq_Ici`, `Real.closure_finset_sum_ge_one_eq_Ici`, `Real.closure_finset_sum_eq_Ici`: closure equalities $\overline{S} = [0, \infty)$ for tail-restricted nonempty, positive-index nonempty, and unrestricted finite subsums.
- `Real.dense_finset_sum_ge_Ici`, `Real.dense_finset_sum_Ici`: subspace density in `Set.Ici (0 : ℝ)`.
- `Real.closure_finset_sum_harmonic_eq_Ici`, `Real.not_dense_finset_sum_const_one`, `Real.not_dense_finset_sum_geom_half`: harmonic series witness and sharpness counterexamples showing both $x_n \to 0$ and $\sum x_n = \infty$ are necessary.

**Literature-linked results**

- *theorem, close match* — Topological density of nonempty finite tail subsums of nonnegative divergent null series on the nonnegative reals. (7 declarations; Stoller 1977; Schaefer 1981; Smith 1975)

**Sources**: [Pólya & Szegö 1972](https://doi.org/10.1007/978-3-642-61983-0), *Problems and Theorems in Analysis I*; [Mitrinović 1970](https://doi.org/10.1007/978-3-642-99970-3), *Analytic Inequalities*; [Stoller 1977](https://doi.org/10.2140/pjm.1977.73.227), *The convergence-preserving rearrangements of real infinite series*; [Schaefer 1981](https://doi.org/10.1080/00029890.1981.11995179), *Sum-Preserving Rearrangements of Infinite Series*; [Smith 1975](https://doi.org/10.1090/s0002-9939-1975-0352772-8), *Rearrangements of Conditionally Convergent Real Series with Preassigned Cycle Type*


