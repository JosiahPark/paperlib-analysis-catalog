# Cylinder Function

Area `PaperLib.Analysis.CylinderFunction` of DeepMind's PaperLib: 8 modules, 176 public theorems, 23 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ComplexDecay` | 15 | Upper-Half-Plane Macdonald Connection and Exponential Decay for Hankel Functions |
| `ComplexLargeArg` | 3 | Complex Right-Half-Plane Asymptotics for Cylinder Functions |
| `GrafAddition` | 25 | Graf's Addition Theorem for Zero-Order Cylinder Functions |
| `HalfPlaneBounds` | 7 | Right-Half-Plane Origin Limits and Global Modulus Bounds for Cylinder Functions |
| `Hankel` | 63 | Weber–Bessel and Hankel Functions of General Complex Order |
| `HankelBridge` | 18 | Integer-Order Bridges, Large-Order Hankel Asymptotics, and Annular Decay |
| `OrderAsymptotics` | 26 | Order Holomorphicity, Order Derivatives, and Large-Order Asymptotics of Bessel Functions |
| `ProductAsymptotics` | 19 | Large-Order Product and Calderón Cross-Product Asymptotics for Cylinder Functions |

### Upper-Half-Plane Macdonald Connection and Exponential Decay for Hankel Functions

`PaperLib.Analysis.CylinderFunction.ComplexDecay` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CylinderFunction/ComplexDecay.lean) · 15 public theorems · 0 definitions · 376 lines

This module develops the upper-half-plane Macdonald connection formulas and uniform exponential decay estimates linking `Complex.hankelH1` on `{z : ℂ | 0 < z.im}` with `Complex.besselK` on `{w : ℂ | 0 < w.re}` and `Real.besselK` on `(0, ∞)`:

1. **Upper-half-plane domain embeddings and Macdonald connection**: `Complex.upperHalfPlane_subset_slitPlane`, `Complex.neg_I_mul_mem_rightHalfPlane`, the rotated modified Bessel identity `I_ν(-i z) = exp(-i π ν / 2) J_ν(z)` (`Complex.besselI_neg_I_mul`), and the reciprocal connection formulas `Complex.hankelH1_eq_besselK` and `Complex.besselK_neg_I_mul_eq_hankelH1` valid for all real orders `ν : ℝ` and `0 < z.im` (extended across integer orders by dominated convergence on Schläfli's integral).
2. **Exponential decay bounds**: horizontal-strip exponential decay `Real.besselK_le_exp_neg_mul`, `Complex.norm_besselK_le_exp_neg_re`, `Complex.norm_hankelH1_le_besselK_im`, `Complex.norm_hankelH1_le_exp_neg_im`, and `Complex.exists_norm_hankelH1_le_exp_neg_im` on `{z : ℂ | y₀ ≤ z.im}` for any `0 < y₀`.
3. **Holomorphy and imaginary-axis evaluations**: `Complex.analyticOnNhd_hankelH1_upperHalfPlane`, `Complex.hankelH1_I_mul_pos`, `Complex.hankelH1_I_mul_ne_zero`, `Complex.hankelH1_zero_I_mul_pos`, and `Complex.hankelH1_zero_I_ne_zero`.

**Main declarations**

- `Complex.upperHalfPlane_subset_slitPlane`, `Complex.neg_I_mul_mem_rightHalfPlane`, `Complex.besselI_neg_I_mul`, `Complex.hankelH1_eq_besselK`, `Complex.besselK_neg_I_mul_eq_hankelH1`.
- `Real.besselK_le_exp_neg_mul`, `Complex.norm_besselK_le_exp_neg_re`, `Complex.norm_hankelH1_le_besselK_im`, `Complex.norm_hankelH1_le_exp_neg_im`, `Complex.exists_norm_hankelH1_le_exp_neg_im`.
- `Complex.analyticOnNhd_hankelH1_upperHalfPlane`, `Complex.hankelH1_I_mul_pos`, `Complex.hankelH1_I_mul_ne_zero`, `Complex.hankelH1_zero_I_mul_pos`, `Complex.hankelH1_zero_I_ne_zero`.

**Sources**: [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*; [Temme 1996](https://doi.org/10.1002/9781118032572), *Special Functions*; [Olver 1954](https://doi.org/10.1098/rsta.1954.0021), *The asymptotic expansion of Bessel functions of large order*; [Dunster 1990](https://doi.org/10.1137/0521055), *Bessel Functions of Purely Imaginary Order, with an Application to Second-Order Linear Differential Equations Having a Large Parameter*


### Complex Right-Half-Plane Asymptotics for Cylinder Functions

`PaperLib.Analysis.CylinderFunction.ComplexLargeArg` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CylinderFunction/ComplexLargeArg.lean) · 3 public theorems · 7 definitions · 1,417 lines

This module establishes complex right-half-plane (`0 < z.re`) large-argument asymptotics for the Hankel functions `Complex.hankelH2`, `Complex.hankelH1`, and the Bessel function of the first kind `Complex.besselJ` across general complex orders `ν : ℂ`:

- **Large-`|z|` right-half-plane asymptotics**: for every `ν : ℂ`, uniform `O(e^{± Im z} |z|^{-3/2})` and `O(e^{|Im z|} |z|^{-3/2})` remainder bounds for `Complex.hankelH2 ν z`, `Complex.hankelH1 ν z`, and `Complex.besselJ ν z` on `{z : ℂ | 0 < z.re ∧ 1 ≤ ‖z‖}`, proved via Olver's horizontal-ray Volterra Neumann series, Wronskian identification on `(R, ∞)` for `ν ∈ (0, 1 / 2)`, analytic continuation in `z` and `ν`, and Schwarz reflection.

**Main declarations**

- `Complex.exists_norm_hankelH2_sub_lead_le`: large-`|z|` right-half-plane asymptotic bound for `Complex.hankelH2`.
- `Complex.exists_norm_hankelH1_sub_lead_le`: large-`|z|` right-half-plane asymptotic bound for `Complex.hankelH1`.
- `Complex.exists_norm_besselJ_sub_cos_le`: large-`|z|` right-half-plane cosine asymptotic bound for `Complex.besselJ`.

**Sources**: [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*; [Temme 1996](https://doi.org/10.1002/9781118032572), *Special Functions*; [Olver 1954](https://doi.org/10.1098/rsta.1954.0021), *The asymptotic expansion of Bessel functions of large order*; [Dunster 1990](https://doi.org/10.1137/0521055), *Bessel Functions of Purely Imaginary Order, with an Application to Second-Order Linear Differential Equations Having a Large Parameter*


### Graf's Addition Theorem for Zero-Order Cylinder Functions

`PaperLib.Analysis.CylinderFunction.GrafAddition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CylinderFunction/GrafAddition.lean) · 25 public theorems · 10 definitions · 1,332 lines

This module proves Graf's zero-order addition theorem for Bessel, Weber–Bessel, and Hankel cylinder functions on concentric regimes `0 ≤ x < y` (and unconditionally for `Real.besselJ` across all `x, y, θ ∈ ℝ`), together with large-order geometric decay `O((x / y) ^ |n|)`, absolute two-sided summability on `ℤ`, complex-order cylinder bridges, and two-dimensional Euclidean two-point multipole expansions.

**Main declarations**

- `Complex.isBigO_besselJ_mul_hankelH2Int`, `Complex.isBigO_besselJ_mul_hankelH1Int`, `Real.isBigO_besselJ_mul_besselYInt`: large-order geometric decay `O((x / y) ^ |n|)` along `Filter.cofinite` for `0 ≤ x < y`.
- `Complex.summable_norm_besselJ_mul_hankelH2Int`, `Complex.summable_besselJ_mul_hankelH2Int`, `Complex.summable_norm_besselJ_mul_hankelH1Int`, `Complex.summable_besselJ_mul_hankelH1Int`, `Real.summable_abs_besselJ_mul_besselYInt`, `Real.summable_besselJ_mul_besselYInt`: absolute summability over `n : ℤ` for `0 ≤ x < y`.
- `Complex.hasSum_graf_hankelH2Int`, `Complex.tsum_graf_hankelH2Int`, `Complex.hasSum_graf_hankelH1Int`, `Complex.tsum_graf_hankelH1Int`, `Complex.hasSum_graf_besselJ`, `Real.hasSum_graf_besselJ`, `Real.tsum_graf_besselJ`, `Real.hasSum_graf_besselYInt`, `Real.tsum_graf_besselYInt`: Graf's zero-order addition theorems for integer-order Hankel, Bessel, and Weber–Bessel functions.
- `Complex.hasSum_graf_hankelH2`, `Complex.hasSum_graf_hankelH1`, `Complex.hasSum_graf_besselY`: complex-order cylinder bridges along `(0, ∞)`.
- `Complex.hasSum_planar_graf_hankelH2Int`, `Complex.tsum_planar_graf_hankelH2Int`, `Complex.hasSum_planar_graf_hankelH1Int`, `Complex.tsum_planar_graf_hankelH1Int`: planar Euclidean two-point Graf expansions at wavenumber `k > 0`.

**Sources**: [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*; [Temme 1996](https://doi.org/10.1002/9781118032572), *Special Functions*; [Rahman 1988](https://doi.org/10.4153/cjm-1988-051-7), *An Addition Theorem and Some Product Formulas for q-Bessel Functions*; [Olver 1954](https://doi.org/10.1098/rsta.1954.0021), *The asymptotic expansion of Bessel functions of large order*


### Right-Half-Plane Origin Limits and Global Modulus Bounds for Cylinder Functions

`PaperLib.Analysis.CylinderFunction.HalfPlaneBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CylinderFunction/HalfPlaneBounds.lean) · 7 public theorems · 0 definitions · 934 lines

This module establishes punctured right-half-plane (`0 < z.re`) origin limits as `z → 0` and uniform global modulus bounds across the entire open right half-plane `{z : ℂ | 0 < z.re}` for the Hankel function `Complex.hankelH2`, the Bessel function of the first kind `Complex.besselJ`, their complex derivatives, and the leading cosine asymptotic remainder of `Complex.besselJ`:

- **Origin limits (`z → 0` in `{0 < z.re}`)**:
- `Complex.tendsto_besselJ_nhdsWithin_zero_re_pos`: `J_ν(z) → 0` for `0 < ν.re`.
- `Complex.tendsto_cpow_half_mul_hankelH2_nhdsWithin_zero_re_pos`: `z^{1/2} H_ν^{(2)}(z) → 0` for `0 ≤ ν.re < 1 / 2` (including the logarithmic case `ν = 0`).
- **Global right-half-plane bounds (`0 < z.re`)**:
- `Complex.exists_norm_hankelH2_le_of_re_pos`: `‖H_ν^{(2)}(z)‖ ≤ C / √‖z‖ * e^{Im z}` for `0 ≤ ν.re < 1 / 2`.
- `Complex.exists_norm_deriv_hankelH2_le_of_re_pos`: `‖(H_ν^{(2)})'(z)‖ ≤ D * (1 / √‖z‖ + 1 / ‖z‖^{3/2}) * e^{Im z}` for `0 ≤ ν.re < 1 / 2`.
- `Complex.exists_norm_besselJ_le_of_re_pos`: `‖J_ν(z)‖ ≤ D / √‖z‖ * e^{|Im z|}` for `1 / 2 ≤ ν.re`.
- `Complex.exists_norm_deriv_besselJ_le_of_re_pos`: `‖J_ν'(z)‖ ≤ E / √‖z‖ * e^{|Im z|}` for `1 / 2 < ν.re`.
- `Complex.exists_norm_besselJ_sub_cos_le_rpow_five_fourths`: `‖J_ν(z) - (2 / (π z))^{1/2} cos(z - π ν / 2 - π / 4)‖ ≤ C / ‖z‖^{5/4} * e^{|Im z|}` for `1 / 2 < ν.re`.

**Main declarations**

- `Complex.tendsto_besselJ_nhdsWithin_zero_re_pos`
- `Complex.tendsto_cpow_half_mul_hankelH2_nhdsWithin_zero_re_pos`
- `Complex.exists_norm_hankelH2_le_of_re_pos`
- `Complex.exists_norm_deriv_hankelH2_le_of_re_pos`
- `Complex.exists_norm_besselJ_le_of_re_pos`
- `Complex.exists_norm_deriv_besselJ_le_of_re_pos`
- `Complex.exists_norm_besselJ_sub_cos_le_rpow_five_fourths`

**Sources**: [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*; [Temme 1996](https://doi.org/10.1002/9781118032572), *Special Functions*; [Krasikov 2006](https://doi.org/10.1515/jaa.2006.83), *Uniform Bounds for Bessel Functions*; [Olver 1954](https://doi.org/10.1098/rsta.1954.0021), *The asymptotic expansion of Bessel functions of large order*


### Weber–Bessel and Hankel Functions of General Complex Order

`PaperLib.Analysis.CylinderFunction.Hankel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CylinderFunction/Hankel.lean) · 63 public theorems · 3 definitions · 1,273 lines

Flags: 3 formalization caveats

This module develops the general complex-order theory of the Bessel functions of the second kind (Weber–Bessel functions) `Complex.besselY` and the Hankel functions of the first and second kinds `Complex.hankelH1` and `Complex.hankelH2`:

1. **Definitions and connection formulas**: `Complex.besselY`, `Complex.hankelH1`, `Complex.hankelH2` (totalized to `0` at `z = 0`), integer-order limit evaluation via order derivatives of `Complex.besselJ`, and non-integer exponential-sine formulas.
2. **Entireness in complex order `ν`**: for any fixed `z ≠ 0`, `ν ↦ besselY ν z`, `ν ↦ hankelH1 ν z`, and `ν ↦ hankelH2 ν z` are entire on `ℂ`, proved at integer orders via Riemann's removable singularity theorem.
3. **Symmetries and contiguous recurrences**: negative-order reflections `hankelH1 (-ν) z = exp (I * π * ν) * hankelH1 ν z`, `hankelH2 (-ν) z = exp (-I * π * ν) * hankelH2 ν z`, integer reflection `besselY (-k) z`, and three-term recurrences for all `ν : ℂ` and `z : ℂ`.
4. **Holomorphicity, derivatives, and ODE on `Complex.slitPlane`**: joint continuity of `Complex.besselJ`, Cauchy-integral locally uniform approximation of `Complex.besselY`, differentiability and analyticity on `Complex.slitPlane`, derivative recurrences (including along `L ↦ 2 * L` for `L > 0`), and Bessel's differential equation.
5. **Lommel's cross-product Wronskians and half-integer witnesses**: the `J_ν` cross-product identity `J_ν(z) J_{-(ν + 1)}(z) + J_{ν + 1}(z) J_{-ν}(z) = -2 sin(π ν) / (π z)`, Lommel's Wronskians `J_ν Y_{ν + 1} - J_{ν + 1} Y_ν = -2 / (π z)` and `J_ν H_{ν + 1}^{(1)} - J_{ν + 1} H_ν^{(1)} = -2 i / (π z)` for all `ν : ℂ` and `z ∈ Complex.slitPlane`, the normalized `z = 2 L` form, and half-integer closed forms.

**Main declarations**

- `Complex.besselY`, `Complex.hankelH1`, `Complex.hankelH2` (with `_def`, `_zero` lemmas).
- `Complex.analyticOnNhd_besselY_order`, `Complex.differentiable_besselY_order`, `Complex.differentiable_hankelH1_order`, `Complex.differentiable_hankelH2_order`.
- `Complex.hankelH1_neg_order`, `Complex.hankelH2_neg_order`, `Complex.besselY_neg_int`, `Complex.two_mul_self_mul_besselY`, `Complex.two_mul_self_mul_hankelH1`, `Complex.two_mul_self_mul_hankelH2`.
- `Complex.differentiableOn_besselY`, `Complex.analyticOnNhd_besselY`, `Complex.hasDerivAt_besselY_div`, `Complex.hasDerivAt_besselY`, `Complex.differentiableOn_hankelH1`, `Complex.hasDerivAt_hankelH1_div`, `Complex.hasDerivAt_hankelH1`, `Complex.hasDerivAt_hankelH1_two_mul`, `Complex.differentiableOn_hankelH2`, `Complex.hasDerivAt_hankelH2_div`, `Complex.hasDerivAt_hankelH2`.
- `Complex.besselJ_mul_besselJ_neg_add_one_add`, `Complex.besselJ_mul_besselY_sub`, `Complex.besselJ_mul_hankelH1_sub`, `Complex.besselJ_mul_hankelH2_sub`, `Complex.I_mul_pi_mul_besselJ_mul_hankelH1_sub`.

**Sources**: [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*; [Temme 1996](https://doi.org/10.1002/9781118032572), *Special Functions*; [Olver 1954](https://doi.org/10.1098/rsta.1954.0021), *The asymptotic expansion of Bessel functions of large order*; [Brychkov & Geddes 2005](https://doi.org/10.1080/10652460410001727572), *On the derivatives of the Bessel and Struve functions with respect to the order*; [Dunster 1990](https://doi.org/10.1137/0521055), *Bessel Functions of Purely Imaginary Order, with an Application to Second-Order Linear Differential Equations Having a Large Parameter*


### Integer-Order Bridges, Large-Order Hankel Asymptotics, and Annular Decay

`PaperLib.Analysis.CylinderFunction.HankelBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CylinderFunction/HankelBridge.lean) · 18 public theorems · 1 definitions · 925 lines

This module connects the complex-order cylinder functions `Complex.besselY`, `Complex.hankelH1`, and `Complex.hankelH2` at integer orders along `(0, ∞)` to Neumann's real Weber–Bessel function `Real.besselYInt` and the cylindrical Hankel functions `Complex.hankelH1Int` and `Complex.hankelH2Int`, establishes large-order factorial-power asymptotics for `Real.besselYInt`, `deriv (Real.besselYInt m)`, `deriv (Real.besselJ m)`, `Complex.hankelH2Int`, and `deriv (Complex.hankelH2Int m)`, and proves exponential decay of incoming cylindrical Robin reflection-transfer ratios on concentric annuli `0 < x₁ < x₂`.

**Main declarations**

- `Real.besselYInt_eq_deriv_order_besselJ`, `Complex.besselY_intCast_ofReal_eq_besselYInt`, `Complex.hankelH1_intCast_ofReal_eq_hankelH1Int`, `Complex.hankelH2_intCast_ofReal_eq_hankelH2Int`, `Complex.deriv_besselY_intCast_ofReal_eq_deriv_besselYInt`, `Complex.deriv_hankelH1_intCast_ofReal_eq_deriv_hankelH1Int`, `Complex.deriv_hankelH2_intCast_ofReal_eq_deriv_hankelH2Int`: integer-order real-complex bridges on `(0, ∞)`.
- `Real.isBigO_besselYInt_div_factorial_pow_sub_one`, `Real.tendsto_besselYInt_div_factorial_pow`, `Real.isBigO_deriv_besselYInt_div_factorial_pow_sub_one`, `Real.tendsto_deriv_besselYInt_div_factorial_pow`, `Real.isBigO_deriv_besselJ_natCast_div_pow_div_factorial_sub_one`, `Complex.isBigO_hankelH2Int_div_factorial_pow_sub_one`, `Complex.tendsto_hankelH2Int_div_factorial_pow`, `Complex.isBigO_deriv_hankelH2Int_div_factorial_pow_sub_one`, `Complex.tendsto_deriv_hankelH2Int_div_factorial_pow`: large-order asymptotics and limits.
- `Complex.isBigO_robin_besselJ_div_hankelH2Int_mul_sq`, `Complex.isBigO_robin_deriv_besselJ_div_hankelH2Int_mul_deriv_sq`: annular Robin-ratio exponential decay across all `η_sh : ℂ`.

**Sources**: [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*; [Temme 1996](https://doi.org/10.1002/9781118032572), *Special Functions*; [Olver 1954](https://doi.org/10.1098/rsta.1954.0021), *The asymptotic expansion of Bessel functions of large order*; [Krasikov 2006](https://doi.org/10.1515/jaa.2006.83), *Uniform Bounds for Bessel Functions*


### Order Holomorphicity, Order Derivatives, and Large-Order Asymptotics of Bessel Functions

`PaperLib.Analysis.CylinderFunction.OrderAsymptotics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CylinderFunction/OrderAsymptotics.lean) · 26 public theorems · 1 definitions · 1,182 lines

This module develops the order-variable analytic theory and large-order asymptotics of the Bessel functions of the first kind `Complex.besselJ` and `Real.besselJ`:

1. **Order holomorphicity and termwise `ν`-derivatives**: for any fixed `z ≠ 0`, `ν ↦ besselJ ν z` is entire (`Complex.differentiable_besselJ_order`, `Complex.analyticOnNhd_besselJ_order`), and for `x > 0`, `κ ↦ Real.besselJ κ x` is `ℝ`-analytic and differentiable, with termwise differentiated series `Complex.hasSum_deriv_order_besselJ` and `Real.hasSum_deriv_order_besselJ`.
2. **Explicit integer-order derivatives**: evaluations of `(Gamma ·)⁻¹` derivatives at `m + 1` and `-m` (`Complex.hasDerivAt_inv_Gamma_nat_add_one`, `Real.hasDerivAt_inv_Gamma_nat_add_one`, `Real.hasDerivAt_inv_Gamma_neg_nat`) yield explicit series for `∂_ν J_ν(z)|_{ν = ±k}` at natural orders `k : ℕ`.
3. **Integer factorial bound**: `Real.abs_besselJ_int_le_pow_div_factorial`, giving `|J_k(2 L)| ≤ L^{|k|} / |k|!` for all `k : ℤ` and `L ≥ 0`.
4. **Large-order asymptotics at fixed argument `2 * L` (`L > 0`)**: as `k : ℕ → ∞`, sharp `1 + O(1 / k)` and `1 + O(1 / log k)` relative asymptotics in both exact factorial ratio form and Stirling `(e L / k)^k` form for `J_k(2 L)`, `∂_κ J_κ(2 L)|_{κ = k}`, `J_{-k}(2 L)`, and `∂_κ J_κ(2 L)|_{κ = -k}`.

**Main declarations**

- `Complex.differentiable_besselJ_order`, `Complex.analyticOnNhd_besselJ_order`, `Real.differentiable_besselJ_order`, `Real.analyticOnNhd_besselJ_order`.
- `Complex.hasSum_deriv_order_besselJ`, `Complex.hasSum_deriv_order_besselJ_natCast`, `Complex.hasSum_deriv_order_besselJ_neg_natCast`, `Real.hasSum_deriv_order_besselJ`, `Real.hasSum_deriv_order_besselJ_natCast`, `Real.hasSum_deriv_order_besselJ_neg_natCast`.
- `Real.abs_besselJ_int_le_pow_div_factorial`.
- `Real.isBigO_besselJ_natCast_div_pow_div_factorial_sub_one`, `Real.isBigO_besselJ_natCast_div_stirling_sub_one`, `Real.isBigO_deriv_order_besselJ_natCast_div_add_log`, `Real.isBigO_deriv_order_besselJ_natCast_sub_one`, `Real.isBigO_deriv_order_besselJ_natCast_stirling_sub_one`, `Real.isBigO_besselJ_neg_natCast_div_pow_div_factorial_sub_one`, `Real.isBigO_besselJ_neg_natCast_div_stirling_sub_one`, `Real.isBigO_deriv_order_besselJ_neg_natCast_sub_one`, `Real.isBigO_deriv_order_besselJ_neg_natCast_stirling_sub_one`.

**Sources**: [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*; [Temme 1996](https://doi.org/10.1002/9781118032572), *Special Functions*; [Brychkov 2016](https://doi.org/10.1080/10652469.2016.1164156), *Higher derivatives of the Bessel functions with respect to the order*; [Brychkov & Geddes 2005](https://doi.org/10.1080/10652460410001727572), *On the derivatives of the Bessel and Struve functions with respect to the order*; [Olver 1954](https://doi.org/10.1098/rsta.1954.0021), *The asymptotic expansion of Bessel functions of large order*


### Large-Order Product and Calderón Cross-Product Asymptotics for Cylinder Functions

`PaperLib.Analysis.CylinderFunction.ProductAsymptotics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CylinderFunction/ProductAsymptotics.lean) · 19 public theorems · 1 definitions · 1,053 lines

Building on `PaperLib.Analysis.CylinderFunction.HankelBridge`, this module proves sharp large-order Wronskian product asymptotics, derivative-product expansions, and Calderón cross-product limits for both oscillatory cylinder functions `(J_n, H_n^{(2)})` and modified Bessel functions `(I_n, K_n)`:

1. **Oscillatory Wronskian product and Calderón cross-product asymptotics** (`0 < x`): `π m J_m(x) Y_m(x) + 1 = O(1 / m^2)`, cofinite asymptotic expansions for `-(π x / 2) J_n(x) H_n^{(2)}(x)` and `-(π x / 2) J_n'(x) (H_n^{(2)})'(x)`, and the Calderón cross-product asymptotic `1 / 4 + O((1 + |n|)^(-1))`.
2. **Modified Bessel strict signs and large-order product asymptotics** (`0 < y`, `n : ℤ`): unconditional strict signs `0 < I_n(y)`, `0 < K_n(y)`, `0 < I_n'(y)`, `K_n'(y) < 0`, together with `2 m I_m(y) K_m(y) - 1 = O(1 / m^2)` and cofinite expansions for `-y I_n(y) K_n(y)`, `y I_n'(y) K_n'(y)`, and their Calderón cross-product `1 / 4 + O((1 + |n|)^(-1))`.

**Main declarations**

- `Real.isBigO_pi_mul_besselJ_mul_besselYInt_add_one`, `Complex.isBigO_besselJ_mul_hankelH2Int_sub`, `Complex.tendsto_abs_mul_besselJ_mul_hankelH2Int`, `Complex.isBigO_deriv_besselJ_mul_deriv_hankelH2Int_sub`, `Complex.tendsto_deriv_besselJ_mul_deriv_hankelH2Int_div_abs`, `Complex.isBigO_calderon_hankelH2Int_sub_quarter`, `Complex.tendsto_calderon_hankelH2Int`.
- `Real.besselI_intCast_pos`, `Real.besselK_intCast_pos`, `Real.deriv_besselI_intCast_pos`, `Real.deriv_besselK_neg`, `Real.deriv_besselK_intCast_neg`, `Real.isBigO_two_mul_besselI_mul_besselK_sub_one`, `Real.isBigO_besselI_mul_besselK_sub`, `Real.tendsto_abs_mul_besselI_mul_besselK`, `Real.isBigO_deriv_besselI_mul_deriv_besselK_sub`, `Real.tendsto_deriv_besselI_mul_deriv_besselK_div_abs`, `Real.isBigO_calderon_besselI_besselK_sub_quarter`, `Real.tendsto_calderon_besselI_besselK`.

**Sources**: [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*; [Temme 1996](https://doi.org/10.1002/9781118032572), *Special Functions*; [Olver 1954](https://doi.org/10.1098/rsta.1954.0021), *The asymptotic expansion of Bessel functions of large order*; [Lorch 1980](https://doi.org/10.1137/0511021), *Turánians and Wronskians for the Zeros of Bessel Functions*


