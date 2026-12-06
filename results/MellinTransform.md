# Mellin Transform

Area `PaperLib.Analysis.MellinTransform` of DeepMind's PaperLib: 17 modules, 868 public theorems, 102 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Asymptotics` | 52 | Harmonic Sums, Singular Meromorphic Continuation, and Canonical Mellin Kernels |
| `BandLimited` | 56 | Multidimensional Mellin Band-Limited Spaces and Reproducing Kernels |
| `ConstantTerm` | 73 | Truncated Mellin Integrals and Constant Terms at Zero |
| `Convolution` | 74 | Multiplicative Haar Integral and Bilinear Mellin Convolution |
| `CutoffRegularization` | 14 | Holomorphic Dependence, Cutoff Limits, and Witnesses for Mellin Zeta Regularization |
| `Differential` | 54 | Euler Homogeneity Calculus, Vertical Decay, and Classical Mellin Inversion |
| `EulerSystem` | 76 | Commuting Partial Euler Operators and Mellin--Barnes Differential Systems |
| `Inversion` | 24 | Contour Shifting, Forward-of-Inverse Mellin Inversion, and Sectorial Analyticity |
| `Landau` | 19 | Landau's Real-Singularity Theorem for Laplace and Mellin Integrals |
| `LanguidScreen` | 82 | Truncated Mellin Transforms, Languid Screens, and Distributional Asymptotics |
| `Multivariate` | 62 | Multivariate Mellin Transform, Euclidean Fourier Inversion, and Sectorial Holomorphicity |
| `MultivariatePlancherel` | 52 | Multidimensional Mellin Transform, Fourier Bridge, and Mellin--Plancherel Isometry |
| `Plancherel` | 50 | Weighted Multiplicative $L^2$ Spaces, Mellin--Plancherel Isometry, and Parseval Duality |
| `Sampling` | 24 | Multidimensional Exponential Sampling and Cardinal Truncation Bounds |
| `Strip` | 45 | Convergence Strips, Logarithmic Pullback, and Uniqueness for the Mellin Transform |
| `WeightedSpace` | 64 | Multidimensional Mellin Product Measures and Power-Weighted $X_c^p(\mathbb{R}_+^n)$ Spaces |
| `ZetaRegularization` | 47 | Gamma-Normalized Split Mellin Zeta Regularization |

### Harmonic Sums, Singular Meromorphic Continuation, and Canonical Mellin Kernels

`PaperLib.Analysis.MellinTransform.Asymptotics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MellinTransform/Asymptotics.lean) · 52 public theorems · 8 definitions · 957 lines

This module develops harmonic-sum factorizations, singular meromorphic continuation, and canonical kernels for `mellin f s = ∫ t in Set.Ioi 0, (t : ℂ) ^ (s - 1) • f t`:

1. **Banach-space harmonic sums and Dirichlet `LSeries`**: unconditional superpositions `F t = ∑' i, lam i • g (mu i * t)` on `(0, ∞)` inherit `MellinConvergent`, obey an $L^1$ bound, and factor `mellin F s` into a generalized Dirichlet series (or `LSeries a s`) times `mellin g s`.
2. **Truncated logarithmic power monomials**: polar formulas on `(0, 1]` and `(1, ∞)`.
3. **Flajolet--Gourdon--Dumas Direct Mapping Theorem**: leftward (`mellinMeromorphicLeft`) and rightward (`mellinMeromorphicRight`) meromorphic continuations across punctured vertical strips.
4. **Canonical Mellin kernels and witnesses**: Euler Beta, Cauchy, Bose--Einstein, and Fermi--Dirac kernels, with concrete evaluations at `s = 1 / 2`, `s = 2`, and `Fin 2` continuation.

**Main declarations**

- **Harmonic sums**: `mellinConvergent_of_hasSum_smul_comp_mul`, `mellinL1Norm_le_tsum_mul_mellinL1Norm`, `hasSum_mellin_of_hasSum_smul_comp_mul`, `mellin_eq_tsum_smul_mellin_of_hasSum_smul_comp_mul`, `hasMellin_tsum_nat_smul_eq_lSeries_smul`, `mellin_tsum_nat_smul_eq_lSeries_smul`.
- **Truncated monomials**: `hasMellin_indicator_Ioc_cpow_mul_log_pow`, `mellin_indicator_Ioc_cpow_mul_log_pow`, `hasMellin_indicator_Ioi_cpow_neg_mul_log_pow`, `mellin_indicator_Ioi_cpow_neg_mul_log_pow`.
- **Direct Mapping**: `mellinSingularRemZero`, `mellinPolarSumZero`, `mellinMeromorphicLeft`, `mellinLeftStripThreshold`, `analyticOnNhd_mellinMeromorphicLeft_regularPart`, `analyticOnNhd_mellinMeromorphicLeft`, `hasMellin_mellinMeromorphicLeft_on_strip`, `mellinMeromorphicLeft_eq_mellin`, `mellinSingularRemTop`, `mellinPolarSumTop`, `mellinMeromorphicRight`, `mellinRightStripThreshold`, `analyticOnNhd_mellinMeromorphicRight_regularPart`, `analyticOnNhd_mellinMeromorphicRight`, `hasMellin_mellinMeromorphicRight_on_strip`, `mellinMeromorphicRight_eq_mellin`.
- **Canonical kernels and witnesses**: `betaIntegral_sub_eq_Gamma_mul_Gamma_div_Gamma`, `hasMellin_one_add_cpow_neg_eq_betaIntegral`, `hasMellin_one_add_cpow_neg`, `mellin_one_add_cpow_neg`, `hasMellin_one_add_inv`, `mellin_one_add_inv`, `hasMellin_exp_sub_one_inv`, `mellin_exp_sub_one_inv`, `hasMellin_exp_add_one_inv`, `mellin_exp_add_one_inv`, `hasMellin_one_add_inv_half`, `mellin_one_add_inv_half_ne_zero`, `hasMellin_exp_sub_one_inv_two`, `mellin_exp_sub_one_inv_two_eq`, `mellin_exp_sub_one_inv_two_ne_zero`, `analyticOnNhd_mellinMeromorphicLeft_fin2`.

**Sources**: [Doetsch 1974](https://doi.org/10.1007/978-3-642-65690-3), *Introduction to the Theory and Application of the Laplace Transformation*; [Oberhettinger 1974](https://doi.org/10.1007/978-3-642-65975-1), *Tables of Mellin Transforms*; [Flajolet, Gourdon & Dumas 1995](https://doi.org/10.1016/0304-3975(95)00002-e), *Mellin transforms and asymptotics: Harmonic sums*; [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*; [Paris & Kaminski 2001](https://doi.org/10.1017/cbo9780511546662), *Asymptotics and Mellin-Barnes Integrals*


### Multidimensional Mellin Band-Limited Spaces and Reproducing Kernels

`PaperLib.Analysis.MellinTransform.BandLimited` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MellinTransform/BandLimited.lean) · 56 public theorems · 9 definitions · 1,257 lines

Multidimensional Mellin band-limited spaces on `MeasureTheory.mellinPosOrthant n = (0, ∞)^n` with respect to `MeasureTheory.mellinMeasurePi c` and `MeasureTheory.mellinVerticalPiMeasure n`:

1. **Normalized sinc and Mellin sampling kernels**: `MeasureTheory.mellinSincPi`, `MeasureTheory.mellinLin`, and shifted cardinal kernels `MeasureTheory.mellinLinShift`.
2. **Band-limited subspaces**: `MeasureTheory.Lp.IsMellinBandLimitedPi`, closed Hilbert submodule `MeasureTheory.Lp.mellinBandLimitedSubspace`, and `MeasureTheory.IsMellinBandLimitedPi`.
3. **Continuous representative, sharp bound, and `RKHS` instance**: `MeasureTheory.Lp.mellinBandLimitedRep`, continuous representatives on `mellinPosOrthant n`, sharp bound `(T / π)^(n / 2) (∏ i, x_i^(-c_i)) ‖f‖`, Mathlib's `RKHS` instance, and the closed-form reproducing kernel.
4. **Witnesses**: `MeasureTheory.exists_nonzero_isMellinBandLimitedPi` and `MeasureTheory.not_isMellinBandLimitedPi_logGaussian`.

**Main declarations**

- `MeasureTheory.mellinSincPi`, `MeasureTheory.mellinLin`, `MeasureTheory.mellinLinShift`, `MeasureTheory.mellinSincPi_int`, `MeasureTheory.mellinLinShift_eq_of_mem_mellinPosOrthant`, `MeasureTheory.mellinLinShift_exp`
- `MeasureTheory.Lp.IsMellinBandLimitedPi`, `MeasureTheory.Lp.mellinBandLimitedSubspace`, `MeasureTheory.Lp.isClosed_mellinBandLimitedSubspace`, `MeasureTheory.Lp.instCompleteSpaceMellinBandLimitedSubspace`, `MeasureTheory.IsMellinBandLimitedPi`, `MeasureTheory.isMellinBandLimitedPi_iff_mellinPi`
- `MeasureTheory.Lp.mellinBandLimitedRep`, `MeasureTheory.Lp.continuousOn_mellinBandLimitedRep`, `MeasureTheory.Lp.IsMellinBandLimitedPi.coeFn_ae_eq_mellinBandLimitedRep`, `MeasureTheory.IsMellinBandLimitedPi.eq_mellinBandLimitedRep_of_continuousOn`, `MeasureTheory.Lp.IsMellinBandLimitedPi.norm_mellinBandLimitedRep_le`, `MeasureTheory.IsMellinBandLimitedPi.norm_apply_le`, `MeasureTheory.IsMellinBandLimitedPi.exists_continuousOn_ae_eq`, `MeasureTheory.eqOn_posOrthant_of_xWeightedNormPi_eq_zero`, `MeasureTheory.instRKHSMellinBandLimitedSubspace`, `MeasureTheory.kernel_mellinBandLimitedSubspace`
- `MeasureTheory.exists_nonzero_isMellinBandLimitedPi`, `MeasureTheory.not_isMellinBandLimitedPi_logGaussian`

**Sources**: [Doetsch 1974](https://doi.org/10.1007/978-3-642-65690-3), *Introduction to the Theory and Application of the Laplace Transformation*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Aronszajn 1950](https://doi.org/10.1090/s0002-9947-1950-0051437-7), *Theory of reproducing kernels*; [Butzer & Jansche 1997](https://doi.org/10.1007/bf02649101), *A direct approach to the Mellin transform*; [Bardaro, Butzer & Mantellini 2015](https://doi.org/10.1080/10652469.2015.1087401), *The Mellin–Parseval formula and its interconnections with the exponential sampling theorem of optical physics*; [Bardaro, Mantellini & Schmeisser 2019](https://doi.org/10.1007/s00025-019-1044-5), *Exponential Sampling Series: Convergence in Mellin–Lebesgue Spaces*


### Truncated Mellin Integrals and Constant Terms at Zero

`PaperLib.Analysis.MellinTransform.ConstantTerm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MellinTransform/ConstantTerm.lean) · 73 public theorems · 3 definitions · 868 lines

Flags: 1 formalization caveat

Mellin constant terms at `ρ = 0` (from `{ρ : ℂ | 0 < ρ.re}`) and upper-tail truncated Mellin integrals `truncMellin f ρ = ∫ t in Ioi 1, f t * t ^ (-ρ)`.

**Main declarations**

- `HasMellinConstantTerm` and `mellinConstantTerm`: uniqueness, right half-plane congruence, linearity, evaluation at continuity points, and vanishing on pure poles `c / ρ ^ (n + 1)`.
- `truncMellin`: identification with `mellin ((Ioi 1).indicator f) (1 - ρ)`, analyticity on `{1 - β < ρ.re}` under power decay `‖f t‖ ≤ C * t ^ (-β)`, and entirety under exponential decay.
- Elementary integrals on `(1, ∞)` (`t ^ (-ρ - 1)`, `log t * t ^ (-ρ - 1)`, `t ^ (-ρ - 1 - α)`), integration-by-parts constant-term theorem `mellinConstantTerm (truncMellin F') = c₀ - F 1` under `F t = c₀ + c₁ * log t + r t` (`‖r t‖ ≤ C * t ^ (-ε)`), `c₀ = 0` and real-valued corollaries, and positive/negative sharpness witnesses.

**Sources**: [Oberhettinger 1974](https://doi.org/10.1007/978-3-642-65975-1), *Tables of Mellin Transforms*; [Doetsch 1974](https://doi.org/10.1007/978-3-642-65690-3), *Introduction to the Theory and Application of the Laplace Transformation*; [Lapidus & van Frankenhuijsen 2006](https://doi.org/10.1007/978-0-387-35208-4), *Fractal Geometry, Complex Dimensions and Zeta Functions*; [Paris & Kaminski 2001](https://doi.org/10.1017/cbo9780511546662), *Asymptotics and Mellin-Barnes Integrals*; [Lapidus, Radunović & Žubrinić 2017](https://doi.org/10.1007/978-3-319-44706-3), *Fractal Zeta Functions and Fractal Drums*


### Multiplicative Haar Integral and Bilinear Mellin Convolution

`PaperLib.Analysis.MellinTransform.Convolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MellinTransform/Convolution.lean) · 74 public theorems · 4 definitions · 914 lines

This module develops invariance of the multiplicative Haar integral $\int_0^\infty h(t)\,\frac{dt}{t}$ on $(0, \infty)$, bilinear multiplicative Mellin convolution and weighted multiplicative cross-correlation for Banach-space-valued functions, the logarithmic pullback bridge to additive convolution on $\mathbb{R}$, weighted $L^1$ Young inequalities, and the bilinear Mellin convolution and cross-correlation theorems.

**Main declarations**

- **Multiplicative Haar invariance and logarithmic pullback on `(0, ∞)`**: `MeasureTheory.integral_Ioi_inv_smul_comp_mul_left`, `MeasureTheory.integral_Ioi_inv_smul_comp_mul_right`, `MeasureTheory.integral_Ioi_inv_smul_comp_inv`, `MeasureTheory.integral_Ioi_inv_smul_div`, `MeasureTheory.integrableOn_Ioi_inv_smul_comp_mul_left_iff`, `MeasureTheory.integrableOn_Ioi_inv_smul_comp_mul_right_iff`, `MeasureTheory.integrableOn_Ioi_inv_smul_comp_inv_iff`, `MeasureTheory.integrableOn_Ioi_inv_smul_div_iff`, `MeasureTheory.integral_Ioi_inv_smul_eq_integral_exp_neg`, `MeasureTheory.integrableOn_Ioi_inv_smul_iff_integrable_exp_neg`.
- **Bilinear multiplicative Mellin convolution and specializations**: `MeasureTheory.mellinConv`, `MeasureTheory.mellinSMulConv`, `MeasureTheory.mellinMulConv`, `MeasureTheory.mellinCorr`, together with evaluation, zero, negation, scalar-action, congruence, flip (`MeasureTheory.mellinConv_flip`, `MeasureTheory.mellinMulConv_comm`), dilation (`MeasureTheory.mellinConv_comp_mul_left`, `MeasureTheory.mellinConv_right_comp_mul_left`), inversion (`MeasureTheory.mellinConv_comp_inv`), power-twist (`MeasureTheory.cpow_smul_mellinConv`), and cross-correlation reduction (`MeasureTheory.mellinCorr_eq_mellinConv`) identities.
- **Logarithmic pullback bridge to additive convolution**: `MeasureTheory.mellinConv_exp_neg`, `MeasureTheory.exp_neg_mul_smul_mellinConv_exp_neg`.
- **Weighted $L^1$ Young inequality and Mellin convergence**: `MellinConvergent.mellinConv`, `MellinConvergent.mellinSMulConv`, `MellinConvergent.mellinMulConv`, `MellinConvergent.mellinCorr`, `MeasureTheory.integral_norm_cpow_smul_mellinConv_le`, `MeasureTheory.norm_mellin_mellinConv_le`, `MeasureTheory.integral_norm_cpow_smul_mellinSMulConv_le`, `MeasureTheory.integral_norm_cpow_smul_mellinMulConv_le`.
- **Bilinear Mellin convolution and cross-correlation theorems and concrete witnesses**: `MeasureTheory.hasMellin_mellinConv`, `MeasureTheory.mellin_mellinConv`, `MeasureTheory.hasMellin_mellinSMulConv`, `MeasureTheory.mellin_mellinSMulConv`, `MeasureTheory.hasMellin_mellinMulConv`, `MeasureTheory.mellin_mellinMulConv`, `MeasureTheory.hasMellin_mellinCorr`, `MeasureTheory.mellin_mellinCorr`, `MeasureTheory.mellinMulConv_indicator_Ioc_one_eq_neg_log`, `MeasureTheory.hasMellin_mellinMulConv_indicator_Ioc_one`, `MeasureTheory.hasMellin_mellinMulConv_indicator_Ioc_one_at_one`, `MeasureTheory.mellin_mellinMulConv_indicator_Ioc_one_ne_zero`, `MeasureTheory.mellinMulConv_one_indicator_Ioc_one_two`, `MeasureTheory.not_mellinConvergent_mellinMulConv_one_indicator_Ioc`.

**Sources**: [Folland 2015](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*; [Deitmar & Echterhoff 2014](https://doi.org/10.1007/978-3-319-05792-7), *Principles of Harmonic Analysis*; [Butzer & Jansche 1997](https://doi.org/10.1007/bf02649101), *A direct approach to the Mellin transform*; [Oberhettinger 1974](https://doi.org/10.1007/978-3-642-65975-1), *Tables of Mellin Transforms*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*


### Holomorphic Dependence, Cutoff Limits, and Witnesses for Mellin Zeta Regularization

`PaperLib.Analysis.MellinTransform.CutoffRegularization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MellinTransform/CutoffRegularization.lean) · 14 public theorems · 0 definitions · 670 lines

This module continues `PaperLib.Analysis.MellinTransform.ZetaRegularization` with:

1. **Holomorphic parameter dependence**: differentiability and complex analyticity of `z ↦ mellinRegularizedIntegral (f z) ...` on open subsets of `ℂ` under local dominated derivative bounds on `(0, 1]` and `(1, ∞)`.
2. **Two-step cutoff regularization (`A → +∞`, then `a → 0⁺`)**: iterated upper and lower cutoff limits recovering `mellinRegularizedIntegral f c_neg1 c_0 c_top - Real.eulerMascheroniConstant • (c_0 - c_top)`.
3. **Concrete witnesses and sharpness**: explicit evaluations on `u ↦ (Real.exp (-u) : ℂ)` (recovering the classical Euler--Mascheroni integral identity) and `u ↦ (((u⁻¹ + 1) * Real.exp (-u) : ℝ) : ℂ)` (giving nonzero regularized integral `-1`), plus a sharpness witness showing failure of integrability when `c_0` is not subtracted.

**Main declarations**

- **Holomorphic parameter dependence**: `MeasureTheory.hasDerivAt_mellinRegularizedIntegral`, `MeasureTheory.differentiableOn_mellinRegularizedIntegral`, `MeasureTheory.analyticOnNhd_mellinRegularizedIntegral`.
- **Two-step cutoff limits**: `MeasureTheory.tendsto_cutoff_atTop_of_c_top_zero`, `MeasureTheory.tendsto_cutoff_atTop`, `MeasureTheory.tendsto_cutoff_nhdsGT_zero`, `MeasureTheory.tendsto_cutoff_nhdsGT_zero_of_c_top_zero`.
- **Concrete witnesses and sharpness**: `MeasureTheory.mellinGammaZeta_exp_neg`, `MeasureTheory.mellinRegularizedIntegral_exp_neg`, `MeasureTheory.integral_exp_neg_sub_one_add_exp_neg_eq_neg_eulerMascheroni`, `MeasureTheory.mellinGammaZeta_inv_add_one_mul_exp_neg`, `MeasureTheory.mellinRegularizedIntegral_inv_add_one_mul_exp_neg`, `MeasureTheory.mellinRegularizedIntegral_inv_add_one_mul_exp_neg_ne_zero`, `MeasureTheory.not_integrableOn_inv_smul_exp_neg_Ioc`.

**Sources**: [Conway 1978](https://doi.org/10.1007/978-1-4612-6313-5), *Functions of One Complex Variable I*; [Doetsch 1974](https://doi.org/10.1007/978-3-642-65690-3), *Introduction to the Theory and Application of the Laplace Transformation*; [Lapidus & van Frankenhuijsen 2006](https://doi.org/10.1007/978-0-387-35208-4), *Fractal Geometry, Complex Dimensions and Zeta Functions*; [Lapidus, Radunović & Žubrinić 2017](https://doi.org/10.1007/978-3-319-44706-3), *Fractal Zeta Functions and Fractal Drums*; [Paris & Kaminski 2001](https://doi.org/10.1017/cbo9780511546662), *Asymptotics and Mellin-Barnes Integrals*


### Euler Homogeneity Calculus, Vertical Decay, and Classical Mellin Inversion

`PaperLib.Analysis.MellinTransform.Differential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MellinTransform/Differential.lean) · 54 public theorems · 1 definitions · 884 lines

This module develops the scale-invariant differential calculus of Euler's homogeneity operator `ϑ = t (d / dt)` on `(0, ∞)`, its operational identities under the Mellin transform, polynomial vertical decay along lines `Re s = σ`, and universal second-order classical pointwise Mellin inversion for functions `f : ℝ → E` valued in a complex normed or Banach space `E`:

1. **Euler's homogeneity operator and its iterates**: `MeasureTheory.eulerHomogOp f t = t • deriv f t` acts on `f : ℝ → E` for any real normed space `E` (taking the value `0` where `f` is not real-differentiable or at `t = 0`), together with local neighborhood/open-set congruence and canonical function iterates `eulerHomogOp^[n] f`.
2. **Algebraic rules, power eigenfunctions, multiplicative symmetries, and logarithmic pullback**: pointwise linearity (`eulerHomogOp_add`, `eulerHomogOp_sub`, `eulerHomogOp_linear_comb`), scalar-vector and algebra Leibniz rules (`eulerHomogOp_smul`, `eulerHomogOp_mul`), complex and real power eigenfunction laws (`eulerHomogOp_cpow`, `eulerHomogOp_iterate_cpow`, `eulerHomogOp_rpow`, `eulerHomogOp_iterate_rpow`), dilation invariance and inversion skew-symmetry (`eulerHomogOp_comp_mul_left`, `eulerHomogOp_comp_inv`, and iterates), and the logarithmic pullback derivative `deriv (mellinLogPullback σ f) u = -mellinLogPullback σ (σ • f + eulerHomogOp f) u`.
3. **Integration by parts and Mellin--Euler operational identities**: compact-interval integration by parts `intervalIntegral_cpow_smul_eulerHomogOp` on `[a, b] ⊂ (0, ∞)` (for complete `E`), the global identity `mellin (eulerHomogOp f) s = -s • mellin f s`, its ordinary-derivative shift `mellin (deriv f) (s + 1) = -s • mellin f s`, and the iterated operational formula `mellin (eulerHomogOp^[n] f) s = (-s) ^ n • mellin f s`.
4. **Vertical polynomial decay and classical $C^2$ pointwise Mellin inversion**: order-`n` vertical decay `‖(σ : ℂ) + y * I‖ ^ n * ‖mellin f (σ + y * I)‖ ≤ mellinL1Norm (eulerHomogOp^[n] f) σ`, the universal non-vanishing quadratic weight estimate `(1 + y ^ 2) * ‖mellin f (σ + y * I)‖ ≤ mellinL1Norm ((1 - σ) ^ 2 • f - (2 * (1 - σ)) • eulerHomogOp f + eulerHomogOp^[2] f) σ`, vertical integrability `Complex.VerticalIntegrable (mellin f) σ`, and everywhere-pointwise classical inversion `mellinInv σ (mellin f) x = f x` (`0 < x`, complete `E`).
5. **Non-vacuity and sharpness witnesses**: explicit verification on `t ↦ (Real.exp (-t) : ℂ)` at `σ = 1` with nonzero recovered value `Real.exp (-1) ≠ 0` at `x = 1`, alongside a jump-indicator witness on `(0, 1]` showing that `DifferentiableOn ℝ f (Set.Ioi 0)` cannot be omitted from `mellin_eulerHomogOp`.

**Main declarations**

- `MeasureTheory.eulerHomogOp`, `MeasureTheory.eulerHomogOp_def`, `MeasureTheory.eulerHomogOp_apply`, `MeasureTheory.eulerHomogOp_zero`, `MeasureTheory.eulerHomogOp_const`, `MeasureTheory.eulerHomogOp_neg`, `MeasureTheory.eulerHomogOp_fun_neg`, `MeasureTheory.eulerHomogOp_const_smul`, `MeasureTheory.eulerHomogOp_fun_const_smul`, `MeasureTheory.eulerHomogOp_eq_zero_of_not_differentiableAt`, `MeasureTheory.eulerHomogOp_congr_nhds`, `MeasureTheory.eulerHomogOp_congr_open`, `MeasureTheory.eulerHomogOp_iterate_zero`, `MeasureTheory.eulerHomogOp_iterate_one`, `MeasureTheory.eulerHomogOp_iterate_succ`, `MeasureTheory.eulerHomogOp_iterate_succ'`, `MeasureTheory.eulerHomogOp_iterate_neg`, `MeasureTheory.eulerHomogOp_iterate_const_smul`, `MeasureTheory.eulerHomogOp_iterate_congr_open`: Euler's homogeneity operator and iterate API.
- `MeasureTheory.eulerHomogOp_add`, `MeasureTheory.eulerHomogOp_sub`, `MeasureTheory.eulerHomogOp_linear_comb`, `MeasureTheory.eulerHomogOp_smul`, `MeasureTheory.eulerHomogOp_mul`, `MeasureTheory.eulerHomogOp_cpow`, `MeasureTheory.eulerHomogOp_iterate_cpow`, `MeasureTheory.eulerHomogOp_rpow`, `MeasureTheory.eulerHomogOp_iterate_rpow`, `MeasureTheory.eulerHomogOp_comp_mul_left`, `MeasureTheory.eulerHomogOp_comp_mul_right`, `MeasureTheory.eulerHomogOp_iterate_comp_mul_left`, `MeasureTheory.eulerHomogOp_comp_inv`, `MeasureTheory.eulerHomogOp_iterate_comp_inv`, `MeasureTheory.hasDerivAt_mellinLogPullback`, `MeasureTheory.differentiableAt_mellinLogPullback`, `MeasureTheory.deriv_mellinLogPullback`: algebraic calculus laws and logarithmic pullback derivative.
- `MeasureTheory.intervalIntegral_cpow_smul_eulerHomogOp`, `MeasureTheory.hasMellin_eulerHomogOp`, `MeasureTheory.mellin_eulerHomogOp`, `MeasureTheory.mellinConvergent_deriv_add_one_iff`, `MeasureTheory.mellin_deriv_add_one_eq_mellin_eulerHomogOp`, `MeasureTheory.hasMellin_deriv_add_one`, `MeasureTheory.mellin_deriv_add_one`, `MeasureTheory.hasMellin_eulerHomogOp_iterate`, `MeasureTheory.mellin_eulerHomogOp_iterate`: integration by parts and Mellin--Euler identities.
- `MeasureTheory.norm_pow_mul_norm_mellin_vertical_le`, `MeasureTheory.one_add_sq_mul_norm_mellin_vertical_le`, `MeasureTheory.verticalIntegrable_mellin_of_eulerHomogOp_two`, `MeasureTheory.mellinInv_mellin_eq_of_eulerHomogOp_two`: polynomial vertical decay, vertical integrability, and classical pointwise Mellin inversion.
- `MeasureTheory.eulerHomogOp_exp_neg`, `MeasureTheory.eulerHomogOp_iterate_two_exp_neg`, `MeasureTheory.mellinInv_mellin_exp_neg_eq`, `MeasureTheory.mellinInv_mellin_exp_neg_one_ne_zero`, `MeasureTheory.exists_eulerHomogOp_two_mellinInv_ne_zero`, `MeasureTheory.exists_mellin_eulerHomogOp_ne_neg_smul`: non-vacuity and sharpness witnesses.

**Sources**: [Doetsch 1974](https://doi.org/10.1007/978-3-642-65690-3), *Introduction to the Theory and Application of the Laplace Transformation*; [Oberhettinger 1974](https://doi.org/10.1007/978-3-642-65975-1), *Tables of Mellin Transforms*; [Butzer & Jansche 1997](https://doi.org/10.1007/bf02649101), *A direct approach to the Mellin transform*; [Paris & Kaminski 2001](https://doi.org/10.1017/cbo9780511546662), *Asymptotics and Mellin-Barnes Integrals*


### Commuting Partial Euler Operators and Mellin--Barnes Differential Systems

`PaperLib.Analysis.MellinTransform.EulerSystem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MellinTransform/EulerSystem.lean) · 76 public theorems · 7 definitions · 1,477 lines

Scale-invariant differential algebra of the commuting partial Euler homogeneity operators `ϑ_j = x_j ∂_{x_j}` on `posOrthant p = (0, ∞)^p ⊆ (Fin p → ℝ)` and the Mellin--Barnes hypergeometric PDE system theorem translating polynomial difference relations into linear PDEs:

1. **Partial derivatives, partial Euler operators, and multivariate polynomial Euler action**: `piPartialDeriv`, `piPartialDeriv_eq_fderiv`, `partialEulerOp`, `negPartialEulerOp`, `multiEulerIter`, `evalNegPartialEuler`, 1D bridge to `eulerHomogOp`, and `@[simp]` API.
2. **Falling-factorial expansion of iterated Euler operators**: `fallingEulerOp`, `fallingEulerOp_complex`, `fallingEulerOp_eq_pow_smul_iteratedDeriv`, `fallingEulerOp_eq_pow_mul_iteratedDeriv_complex`, `fallingPartialEulerOp`, `fallingPartialEulerOp_eq_pow_smul_iteratedDeriv`.
3. **Commutativity, polynomial algebra homomorphism, and monomial eigenfunctions**: `ContDiffOn ℝ ⊤` preservation, `partialEulerOp_comm`, `negPartialEulerOp_comm`, `evalNegPartialEuler_{add,smul,mul,finset_prod}`, `negPartialEulerOp_cpow_monomial`, `evalNegPartialEuler_cpow_monomial`.
4. **Mellin--Barnes hypergeometric PDE system**: `evalNegPartialEuler_mvMellinInv_of_exp_decay`, `evalNegPartialEuler_mvMellinInv_pde`, `evalNegPartialEuler_mvMellinInv_pde_complex`.
5. **Non-vacuity and sharpness witnesses**: `negPartialEulerOp_exp_neg_witness`, `evalNegPartialEuler_gamma_pde_witness`, `exists_negPartialEulerOp_mul_coord_ne`.

**Public declarations** (extracted from source; the module docstring lists none)

`piPartialDeriv`, `piPartialDeriv_def`, `piPartialDeriv_apply`, `piPartialDeriv_eq_fderiv`, `piPartialDeriv_zero`, `piPartialDeriv_const`, `piPartialDeriv_neg`, `piPartialDeriv_const_smul`, `piPartialDeriv_congr_nhds`, `partialEulerOp`, `negPartialEulerOp`, `partialEulerOp_def`, `partialEulerOp_apply`, `negPartialEulerOp_def`, `negPartialEulerOp_apply`, `partialEulerOp_zero`, `partialEulerOp_const`, `partialEulerOp_neg`, `partialEulerOp_const_smul`, `negPartialEulerOp_zero`, `negPartialEulerOp_const`, `negPartialEulerOp_neg`, `negPartialEulerOp_const_smul`, `partialEulerOp_add`, `negPartialEulerOp_add`, `partialEulerOp_congr_nhds`, `partialEulerOp_congr_open`, `negPartialEulerOp_congr_nhds`, `negPartialEulerOp_congr_open`, `partialEulerOp_eq_eulerHomogOp_slice`, `partialEulerOp_fin_one`, `multiEulerIter`, `multiEulerIter_def`, `multiEulerIter_zero_index`, `multiEulerIter_zero_fun`, `multiEulerIter_neg`, `multiEulerIter_const_smul`, `multiEulerIter_congr_open`, `evalNegPartialEuler`, `evalNegPartialEuler_def` …

**Sources**: [Doetsch 1974](https://doi.org/10.1007/978-3-642-65690-3), *Introduction to the Theory and Application of the Laplace Transformation*; [Oberhettinger 1974](https://doi.org/10.1007/978-3-642-65975-1), *Tables of Mellin Transforms*; [Paris & Kaminski 2001](https://doi.org/10.1017/cbo9780511546662), *Asymptotics and Mellin-Barnes Integrals*; [Butzer & Jansche 1997](https://doi.org/10.1007/bf02649101), *A direct approach to the Mellin transform*


### Contour Shifting, Forward-of-Inverse Mellin Inversion, and Sectorial Analyticity

`PaperLib.Analysis.MellinTransform.Inversion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MellinTransform/Inversion.lean) · 24 public theorems · 1 definitions · 770 lines

Flags: 1 formalization caveat

Complex-analytic Mellin inversion on open vertical strips and sectorial analytic continuation of the inverse Mellin integral for functions `φ : ℂ → E` valued in a complex normed or Banach space `E`:

1. **Complex-plane inverse Mellin integral**: `holomorphicMellinInv c φ z` extends `mellinInv c φ x` from `(0, ∞)` to the principal-branch cut plane `Complex.slitPlane`.
2. **Vertical-line norm bounds, symmetric truncation limits, and continuity**: `norm_mellinInv_le`, `tendsto_intervalIntegral_mellinInv`, `tendsto_verticalSegmentIntegral_mellinInv`, `continuousAt_mellinInv`, and `continuousOn_mellinInv`.
3. **Cauchy contour shifting across vertical strips**: `mellinInv_eq_of_differentiableOn_strip` shifts `mellinInv` between `c₁, c₂ ∈ (a, b)` via Cauchy--Goursat on rectangles.
4. **Mellin convergence and forward-of-inverse Mellin inversion (no derivative hypothesis)**: `mellinConvergent_mellinInv_of_strip`, `hasMellin_mellinInv_of_strip`, and `mellin_mellinInv_eq_of_strip` prove `HasMellin (mellinInv c φ) s (φ s)` via contour shifting and Fourier inversion (`Integrable.fourier_fourierInv_eq`).
5. **Sectorial holomorphic continuation and identity principles on `(0, ∞)`**: under `AEStronglyMeasurable` and exponential decay `‖φ (c + i t)‖ ≤ M * exp (-θ₀ * |t|)`, `holomorphicMellinInv c φ` is analytic on `{z ∈ Complex.slitPlane ∧ |z.arg| < θ₀}` (coinciding with `{z ≠ 0 ∧ |z.arg| < θ₀}` for `θ₀ ≤ π`), `mellinInv c φ` is real-analytic on `(0, ∞)` for `0 < θ₀`, and identity principles extend agreement on `(0, r)` to `(0, ∞)`.
6. **Non-vacuity witnesses**: `φ(z) = exp(z ^ 2)` discharges all strip inversion and sectorial analyticity hypotheses with `mellin (mellinInv 0 (fun z ↦ Complex.exp (z ^ 2))) 0 = 1`.

**Main declarations**

- `holomorphicMellinInv`, `holomorphicMellinInv_def`, `holomorphicMellinInv_apply`, `holomorphicMellinInv_zero`, `holomorphicMellinInv_neg`, `holomorphicMellinInv_ofReal_eq_mellinInv`
- `norm_mellinInv_le`, `tendsto_intervalIntegral_mellinInv`, `tendsto_verticalSegmentIntegral_mellinInv`, `continuousAt_mellinInv`, `continuousOn_mellinInv`
- `mellinInv_eq_of_differentiableOn_strip`
- `mellinConvergent_mellinInv_of_strip`, `hasMellin_mellinInv_of_strip`, `mellin_mellinInv_eq_of_strip`
- `integrable_holomorphicMellinInv_integrand_of_exp_decay`, `analyticOnNhd_holomorphicMellinInv_of_exp_decay`, `analyticOnNhd_holomorphicMellinInv_of_exp_decay_of_le_pi`, `analyticOnNhd_real_of_analyticOnNhd_complex`, `analyticOnNhd_real_mellinInv_of_exp_decay`
- `eqOn_Ioi_of_analyticOnNhd_real_of_eqOn_Ioo`, `eqOn_Ioi_of_analyticOnNhd_complex_of_eqOn_Ioo`
- `hasMellin_mellinInv_exp_sq`, `mellin_mellinInv_exp_sq_zero`, `analyticOnNhd_holomorphicMellinInv_exp_sq`

**Sources**: [Conway 1978](https://doi.org/10.1007/978-1-4612-6313-5), *Functions of One Complex Variable I*; [Doetsch 1974](https://doi.org/10.1007/978-3-642-65690-3), *Introduction to the Theory and Application of the Laplace Transformation*; [Butzer & Jansche 1997](https://doi.org/10.1007/bf02649101), *A direct approach to the Mellin transform*; [Oberhettinger 1974](https://doi.org/10.1007/978-3-642-65975-1), *Tables of Mellin Transforms*; [Paris & Kaminski 2001](https://doi.org/10.1017/cbo9780511546662), *Asymptotics and Mellin-Barnes Integrals*


### Landau's Real-Singularity Theorem for Laplace and Mellin Integrals

`PaperLib.Analysis.MellinTransform.Landau` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MellinTransform/Landau.lean) · 19 public theorems · 0 definitions · 968 lines

This module formalizes Landau's real-singularity theorem for Laplace integrals on `(0, ∞)` and upper-tail Mellin integrals on `(A, ∞)` (`0 < A`) of nonnegative Borel-measurable functions (Widder, *The Laplace Transform*, Theorem II.5b; Montgomery and Vaughan, *Multiplicative Number Theory I: Classical Theory*, Lemma 15.1), for arbitrary real abscissae regardless of sign:

1. **Monotonicity, iterated derivatives, and local push-past**: for measurable `w ≥ 0` on `[0, ∞)`, real-abscissa integrability of `v ↦ w v * Real.exp (-σ * v)` propagates rightward and controls iterated complex derivatives on open right half-planes; agreement along `(σ₀, ∞)` with `F` analytic at `σ₀ : ℝ` pushes integrability and analyticity past `σ₀` to some `σ' < σ₀` (`MeasureTheory.laplace_integrableOn_lt_of_analyticAt`).
2. **Global real-ray propagation and meromorphic pole-freeness**: analyticity of `F` along `(σ_star, ∞) ⊂ ℝ` forces integrability and holomorphicity of the Laplace integral on `{z : ℂ | σ_star < z.re}` (`MeasureTheory.laplace_integrableOn_of_analyticOn_Ioi`), and for meromorphic `F` yields `F =ᶠ[𝓝[≠] z] L` and `0 ≤ meromorphicOrderAt F z` everywhere in `{z : ℂ | σ_star < z.re}` (`MeasureTheory.meromorphicOrderAt_nonneg_of_laplace_nonneg`).
3. **Upper-tail Mellin integrals on `(A, ∞)` (`0 < A`)**: `u = A * Real.exp v` transports `(A, ∞)` to `(0, ∞)`, giving `MeasureTheory.mellin_tail_integrableOn_of_analyticOn_Ioi`, `MeasureTheory.mellin_tail_meromorphicOrderAt_nonneg_of_analyticOn_Ioi`, and `MeasureTheory.mellin_tail_analyticAt_of_analyticOn_Ioi`.
4. **Explicit positive and oscillatory examples**: `g = 1` on `(1, ∞)` has a simple pole at `z = 1`, while `w v = Real.sin v` has continuation `(z ^ 2 + 1)⁻¹` analytic at every real `s ∈ ℝ` despite `Real.sin` failing to be integrable on `(0, ∞)`.

**Main declarations**

- `MeasureTheory.integrableOn_laplace_of_le`, `MeasureTheory.integrableOn_complex_laplace_of_re_ge`, `MeasureTheory.iteratedDeriv_laplace_of_re_gt`, `MeasureTheory.analyticOnNhd_laplace_re_gt`, `MeasureTheory.laplace_integrableOn_lt_of_analyticAt`.
- `MeasureTheory.laplace_integrableOn_of_analyticOn_Ioi`, `MeasureTheory.eventuallyEq_nhdsNE_of_laplace_nonneg`, `MeasureTheory.meromorphicOrderAt_nonneg_of_laplace_nonneg`, `MeasureTheory.analyticAt_of_laplace_nonneg`.
- `MeasureTheory.integrableOn_mellin_tail_iff_laplace`, `MeasureTheory.integral_mellin_tail_eq_cpow_mul_laplace`, `MeasureTheory.mellin_tail_integrableOn_of_analyticOn_Ioi`, `MeasureTheory.mellin_tail_eventuallyEq_nhdsNE_of_analyticOn_Ioi`, `MeasureTheory.mellin_tail_meromorphicOrderAt_nonneg_of_analyticOn_Ioi`, `MeasureTheory.mellin_tail_analyticAt_of_analyticOn_Ioi`.
- `MeasureTheory.integral_Ioi_one_cpow_neg_eq_sub_one_inv`, `MeasureTheory.meromorphicOrderAt_sub_one_inv_eq_neg_one`, `MeasureTheory.integral_Ioi_sin_mul_cexp_neg`, `MeasureTheory.analyticAt_sq_add_one_inv_ofReal_and_not_integrableOn_sin`.

**Sources**: [Conway 1978](https://doi.org/10.1007/978-1-4612-6313-5), *Functions of One Complex Variable I*; [Remmert 1998](https://doi.org/10.1007/978-1-4757-2956-6), *Classical Topics in Complex Function Theory*; [Doetsch 1974](https://doi.org/10.1007/978-3-642-65690-3), *Introduction to the Theory and Application of the Laplace Transformation*; [Arendt, Batty, Hieber & Neubrander 2011](https://doi.org/10.1007/978-3-0348-0087-7), *Vector-valued Laplace Transforms and Cauchy Problems*


### Truncated Mellin Transforms, Languid Screens, and Distributional Asymptotics

`PaperLib.Analysis.MellinTransform.LanguidScreen` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MellinTransform/LanguidScreen.lean) · 82 public theorems · 26 definitions · 888 lines

This module develops foundational complex-analytic and distributional definitions used in explicit-formula Mellin inversion, fractal zeta function theory (Lapidus--van Frankenhuijsen, Lapidus--Radunović--Žubrinić), and self-similar scaling laws:

1. **Complex half-planes and vertical strips**: `MeasureTheory.halfPlane`, `MeasureTheory.openVerticalStrip`, and `MeasureTheory.closedVerticalStrip`, together with openness, closedness, and inclusion lemmas.
2. **Doubly-truncated Mellin transforms**: `MeasureTheory.truncatedMellin` on bounded half-open intervals `(α, β]`, its identification with `mellin` of an indicator function for `0 ≤ α`, linearity, congruence, and interval splitting.
3. **Languid screens and windows**: `MeasureTheory.LanguidScreen`, its contour `curve`, closed right-hand `window`, supremum abscissa `supVal`, and constant vertical screen `LanguidScreen.constScreen`.
4. **Admissible height sequences and languidity**: `MeasureTheory.IsAdmissibleHeightSeq`, horizontal and vertical polynomial-growth bounds `MeasureTheory.SatisfiesLanguidL1` and `MeasureTheory.SatisfiesLanguidL2`, `MeasureTheory.IsLanguidOn`, `MeasureTheory.IsStronglyLanguid`, `MeasureTheory.IsJointlyLanguid`, and `MeasureTheory.IsAdmissibleRemainder`, together with monotonicity in the growth exponent and the deduction of languidity on arbitrarily far-left screens from strong languidity.
5. **Scaling equations, iterated primitives, Pochhammer symbols, interval Schwartz spaces, and symmetric residue sums**: `MeasureTheory.HasAlphaScalingLaw`, `MeasureTheory.HasInducedDecomposition`, `MeasureTheory.iteratedPrim`, `MeasureTheory.pochhammerComplex`, `MeasureTheory.IsIntervalSchwartz`, `MeasureTheory.rescaleTestFn`, `MeasureTheory.IsDistBigO`, `MeasureTheory.HasSymmetricSum`, and `MeasureTheory.HasSymmetricResidueSum`.
6. **Non-vacuity witnesses**: explicit verification on `LanguidScreen.constScreen`, `MeasureTheory.standardHeightSeq`, the constant function `1`, the zero test function, and compactly supported smooth bump functions (`ContDiffBump`) in `IsIntervalSchwartz`.

**Main declarations**

- `MeasureTheory.halfPlane`, `MeasureTheory.openVerticalStrip`, `MeasureTheory.closedVerticalStrip`: half-planes and vertical strips in `ℂ`.
- `MeasureTheory.truncatedMellin`: doubly-truncated Mellin transform on `Set.Ioc α β`.
- `MeasureTheory.LanguidScreen`, `MeasureTheory.LanguidScreen.constScreen`: bounded Lipschitz screens with associated curves, windows, and supremum abscissae.
- `MeasureTheory.IsAdmissibleHeightSeq`, `MeasureTheory.SatisfiesLanguidL1`, `MeasureTheory.SatisfiesLanguidL2`, `MeasureTheory.IsLanguidOn`, `MeasureTheory.IsStronglyLanguid`, `MeasureTheory.IsJointlyLanguid`, `MeasureTheory.IsAdmissibleRemainder`: languidity conditions for meromorphic Mellin transforms.
- `MeasureTheory.HasAlphaScalingLaw`, `MeasureTheory.HasInducedDecomposition`, `MeasureTheory.iteratedPrim`, `MeasureTheory.pochhammerComplex`, `MeasureTheory.IsIntervalSchwartz`, `MeasureTheory.rescaleTestFn`, `MeasureTheory.IsDistBigO`, `MeasureTheory.HasSymmetricSum`, `MeasureTheory.HasSymmetricResidueSum`: scaling laws, primitives, Pochhammer quotients, interval test functions, distributional asymptotics, and symmetric residue sums.

**Sources**: [Doetsch 1974](https://doi.org/10.1007/978-3-642-65690-3), *Introduction to the Theory and Application of the Laplace Transformation*; [Conway 1978](https://doi.org/10.1007/978-1-4612-6313-5), *Functions of One Complex Variable I*; [Lapidus & van Frankenhuijsen 2006](https://doi.org/10.1007/978-0-387-35208-4), *Fractal Geometry, Complex Dimensions and Zeta Functions*; [Lapidus, Radunović & Žubrinić 2017](https://doi.org/10.1007/978-3-319-44706-3), *Fractal Zeta Functions and Fractal Drums*


### Multivariate Mellin Transform, Euclidean Fourier Inversion, and Sectorial Holomorphicity

`PaperLib.Analysis.MellinTransform.Multivariate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MellinTransform/Multivariate.lean) · 62 public theorems · 9 definitions · 1,447 lines

Flags: 1 formalization caveat

This module develops the multivariate Mellin transform and its complex-analytic inverse integral on the $p$-dimensional positive orthant `posOrthant p = (0, ∞)^p ⊆ (Fin p → ℝ)` for functions valued in a complex normed or Banach space `E`:

1. **Positive orthant and measure-zero boundary**: Re-exports `PaperLib.MeasureTheory.posOrthant`, `PaperLib.MeasureTheory.isOpen_posOrthant`, and `PaperLib.MeasureTheory.measurableSet_posOrthant` from `PaperLib.MeasureTheory.Integral.OrthantSpherical.Coords`, and proves `posOrthant_def`, `mem_posOrthant_iff`, `posOrthant_nonempty`, `volume_Ici_sdiff_posOrthant`, and `ae_eq_posOrthant_Ici`, establishing that `(0, ∞)^p` and `[0, ∞)^p` differ by a null set.
2. **Multivariate Mellin transform on `(0, ∞)^p`**: Defines `MvMellinConvergent`, `mvMellin`, and `HasMvMellin`, together with linearity, `[0, ∞)^p` set-integral equivalence (`mvMellinConvergent_iff_integrableOn_Ici`, `mvMellin_eq_setIntegral_Ici`), real-part convergence invariance (`mvMellinConvergent_iff_re`), exact `p = 0` and `p = 1` bridges (`mvMellin_fin_zero`, `mvMellin_fin_one_eq_mellin`), the weighted $L^1$ norm estimate `norm_mvMellin_le`, and separable product factorization (`mvMellinConvergent_prod`, `mvMellin_prod`, `hasMvMellin_prod`).
3. **Multivariate Mellin inversion via `EuclideanSpace ℝ (Fin p)` Fourier inversion**: Defines `MvVerticalIntegrable`, `mvMellinInv`, and the principal-branch complex extension `holomorphicMvMellinInv`, proves the scalar contour-prefactor identity `mvMellinInv_eq_contour_prefactor` and positive-orthant compatibility `holomorphicMvMellinInv_ofReal_eq_mvMellinInv`, builds the logarithmic pullback dictionary (`mvMellinLogPullback`, `mvMellin_eq_fourier`, `mvMellinInv_eq_fourierInv`), and proves the pointwise multivariate Mellin inversion theorem `mvMellinInv_mvMellin_eq`.
4. **Coordinate Cauchy contour shift and polysectorial holomorphicity**: Lifts univariate Cauchy contour shifting via Fubini along `MeasurableEquiv.piFinSuccAbove` to single-coordinate vertical strips (`mvMellinInv_eq_of_differentiableOn_coord_strip`, `mvMellinInv_coord_shift_of_exp_decay`), and combines univariate differentiation under the integral sign with Osgood's theorem in several complex variables to establish polysectorial complex analyticity and differentiability (`analyticOnNhd_holomorphicMvMellinInv_of_exp_decay`, `differentiableOn_holomorphicMvMellinInv_of_exp_decay`) as well as real analyticity and `ContDiffOn ℝ ⊤` smoothness of `mvMellinInv` on `posOrthant p` (`analyticOnNhd_real_mvMellinInv_of_exp_decay`, `contDiffOn_mvMellinInv_of_exp_decay`).
5. **Concrete benchmarks and non-vacuity witnesses**: Evaluates `x ↦ ∏ i, exp (-x i)` as `∏ i, Γ (u i)` on `∀ i, 0 < (u i).re` (`hasMvMellin_prod_exp_neg`), proves divergence of `1` on `posOrthant p` for `1 ≤ p` (`not_mvMellinConvergent_const_one`), and verifies `u ↦ exp (∑ i, (u i) ^ 2)`.

**Main declarations**

- `MeasureTheory.posOrthant_def`, `MeasureTheory.mem_posOrthant_iff`, `MeasureTheory.posOrthant_nonempty`, `MeasureTheory.volume_Ici_sdiff_posOrthant`, `MeasureTheory.ae_eq_posOrthant_Ici`
- `MeasureTheory.MvMellinConvergent`, `MeasureTheory.mvMellin`, `MeasureTheory.HasMvMellin`, `MeasureTheory.mvMellinConvergent_iff`, `MeasureTheory.hasMvMellin_iff`, `MeasureTheory.mvMellin_zero`, `MeasureTheory.mvMellin_neg`, `MeasureTheory.mvMellin_add`, `MeasureTheory.mvMellin_const_smul`, `MeasureTheory.mvMellinConvergent_iff_integrableOn_Ici`, `MeasureTheory.mvMellin_eq_setIntegral_Ici`, `MeasureTheory.mvMellin_fin_zero`, `MeasureTheory.mvMellin_fin_one_eq_mellin`, `MeasureTheory.norm_mvMellin_le`, `MeasureTheory.mvMellin_prod`, `MeasureTheory.hasMvMellin_prod`
- `MeasureTheory.MvVerticalIntegrable`, `MeasureTheory.mvMellinInv`, `MeasureTheory.mvMellinInv_eq_contour_prefactor`, `MeasureTheory.holomorphicMvMellinInv`, `MeasureTheory.holomorphicMvMellinInv_eq_cpow`, `MeasureTheory.holomorphicMvMellinInv_ofReal_eq_mvMellinInv`, `MeasureTheory.mvMellinLogPullback`, `MeasureTheory.mvMellin_eq_fourier`, `MeasureTheory.mvMellinInv_eq_fourierInv`, `MeasureTheory.mvMellinInv_mvMellin_eq`
- `MeasureTheory.mvMellinInv_eq_of_differentiableOn_coord_strip`, `MeasureTheory.mvMellinInv_coord_shift_of_exp_decay`, `MeasureTheory.mvVerticalIntegrable_of_exp_decay`, `MeasureTheory.analyticOnNhd_holomorphicMvMellinInv_slitPlane_of_exp_decay`, `MeasureTheory.analyticOnNhd_holomorphicMvMellinInv_of_exp_decay`, `MeasureTheory.differentiableOn_holomorphicMvMellinInv_of_exp_decay`, `MeasureTheory.analyticOnNhd_real_mvMellinInv_of_exp_decay`, `MeasureTheory.contDiffOn_mvMellinInv_of_exp_decay`
- `MeasureTheory.hasMvMellin_prod_exp_neg`, `MeasureTheory.not_mvMellinConvergent_const_one`, `MeasureTheory.differentiableOn_holomorphicMvMellinInv_exp_sum_sq`

**Sources**: [Doetsch 1974](https://doi.org/10.1007/978-3-642-65690-3), *Introduction to the Theory and Application of the Laplace Transformation*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Butzer & Jansche 1997](https://doi.org/10.1007/bf02649101), *A direct approach to the Mellin transform*; [Paris & Kaminski 2001](https://doi.org/10.1017/cbo9780511546662), *Asymptotics and Mellin-Barnes Integrals*; [Acar, Kursun & Turgay 2022](https://doi.org/10.2989/16073606.2021.1992033), *Multidimensional Kantorovich modifications of exponential sampling series*


### Multidimensional Mellin Transform, Fourier Bridge, and Mellin--Plancherel Isometry

`PaperLib.Analysis.MellinTransform.MultivariatePlancherel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MellinTransform/MultivariatePlancherel.lean) · 52 public theorems · 7 definitions · 1,201 lines

This module develops the $n$-dimensional Mellin transform `MeasureTheory.mellinPi` and inverse Mellin integral `MeasureTheory.mellinInvPi` on `MeasureTheory.mellinPosOrthant n`, their $L^1$ convergence domain `MeasureTheory.MellinConvergentPi`, the logarithmic Fourier bridge to `EuclideanSpace ℝ (Fin n)`, and the unitary multidimensional Mellin--Plancherel isometry `MeasureTheory.mellinPlancherelPiₗᵢ`.

**Main declarations**

- `MeasureTheory.mellinPi`, `MeasureTheory.mellinPi_def`, `MeasureTheory.MellinConvergentPi`, `MeasureTheory.mellinConvergentPi_def`, `MeasureTheory.mellinInvPi`, `MeasureTheory.mellinInvPi_def`
- `MeasureTheory.mellinConvergentPi_iff_re`, `MeasureTheory.MellinConvergentPi.re`, `MeasureTheory.MellinConvergentPi.of_re`, `MeasureTheory.mellinConvergentPi_add_mul_I_iff`, `MeasureTheory.MellinConvergentPi.add`, `MeasureTheory.MellinConvergentPi.sub`, `MeasureTheory.MellinConvergentPi.const_smul`, `MeasureTheory.mellinPi_add`, `MeasureTheory.mellinPi_sub`
- `MeasureTheory.memXWeightedLpPi_one_iff_mellinConvergentPi`, `MeasureTheory.mellinConvergentPi_iff_integrable_mellinLogPullbackPi`, `MeasureTheory.mellinConvergentPi_iff_integrable_euclideanSpace`, `MeasureTheory.mellinPi_eq_fourier_mellinLogPullbackPi`, `MeasureTheory.mellinInvPi_eq_fourierInv`
- `MeasureTheory.integrableOn_rpow_smul_inner_of_memLp_mellinMeasurePi`, `MeasureTheory.memLp_mellinPi_vertical_two_mellinVerticalPiMeasure`, `MeasureTheory.memLp_mellinPi_vertical_two`, `MeasureTheory.integrable_inner_mellinPi_vertical`, `MeasureTheory.mellinPlancherelPi_inner`, `MeasureTheory.mellinPlancherelPi_norm_sq`, `MeasureTheory.mellinPlancherelPi_norm_sq_eq_xWeightedNormPi`
- `MeasureTheory.mellinLogPullbackPiL2ₗᵢ`, `MeasureTheory.coeFn_mellinLogPullbackPiL2ₗᵢ`, `MeasureTheory.coeFn_mellinLogPullbackPiL2ₗᵢ_symm_posOrthant`, `MeasureTheory.coeFn_mellinLogPullbackPiL2ₗᵢ_symm`, `MeasureTheory.mellinLogPullbackPiL2ₗᵢ_toLp`
- `MeasureTheory.mellinVerticalScalePiL2ₗᵢ`, `MeasureTheory.coeFn_mellinVerticalScalePiL2ₗᵢ_mellinVerticalPiMeasure`, `MeasureTheory.coeFn_mellinVerticalScalePiL2ₗᵢ`, `MeasureTheory.coeFn_mellinVerticalScalePiL2ₗᵢ_symm`
- `MeasureTheory.mellinPlancherelPiₗᵢ`, `MeasureTheory.mellinPlancherelPiₗᵢ_def`, `MeasureTheory.norm_mellinPlancherelPiₗᵢ`, `MeasureTheory.inner_mellinPlancherelPiₗᵢ`, `MeasureTheory.coeFn_mellinPlancherelPiₗᵢ_toLp_mellinVerticalPiMeasure`, `MeasureTheory.coeFn_mellinPlancherelPiₗᵢ_toLp`, `MeasureTheory.coeFn_mellinPlancherelPiₗᵢ_symm_toLp`, `MeasureTheory.coeFn_mellinPlancherelPiₗᵢ_symm_toLp_mellinMeasurePi`, `MeasureTheory.eq_mellinPlancherelPi_of_ae_eq_mellinPi`, `MeasureTheory.eq_mellinPlancherelPiₗᵢ_of_ae_eq_mellinPi`, `MeasureTheory.existsUnique_mellinPlancherelPiₗᵢ`
- `MeasureTheory.mellinConvergentPi_indicator_Ioc_one_fin_two`, `MeasureTheory.memLp_two_mellinMeasurePi_indicator_Ioc_one_fin_two`, `MeasureTheory.memXWeightedLpPi_two_indicator_Ioc_one_fin_two`, `MeasureTheory.xWeightedNormPi_two_indicator_Ioc_one_fin_two`, `MeasureTheory.mellinPlancherelPi_norm_sq_indicator_Ioc_one_fin_two`, `MeasureTheory.not_memLp_two_mellinMeasurePi_const_one`, `MeasureTheory.not_memLp_two_mellinMeasurePi_const_one_fin_two`

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Deitmar & Echterhoff 2014](https://doi.org/10.1007/978-3-319-05792-7), *Principles of Harmonic Analysis*; [Butzer & Jansche 1997](https://doi.org/10.1007/bf02649101), *A direct approach to the Mellin transform*; [Bardaro, Butzer & Mantellini 2015](https://doi.org/10.1080/10652469.2015.1087401), *The Mellin–Parseval formula and its interconnections with the exponential sampling theorem of optical physics*; [Acar, Kursun & Turgay 2022](https://doi.org/10.2989/16073606.2021.1992033), *Multidimensional Kantorovich modifications of exponential sampling series*


### Weighted Multiplicative $L^2$ Spaces, Mellin--Plancherel Isometry, and Parseval Duality

`PaperLib.Analysis.MellinTransform.Plancherel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MellinTransform/Plancherel.lean) · 50 public theorems · 7 definitions · 982 lines

Along each vertical line $\mathrm{Re}\,s = \sigma$, `mellinLogPullback σ` identifies the weighted multiplicative Bochner space `Lp F 2 (mellinMeasure σ)` on `(0, ∞)` isometrically with `Lp F 2 volume` on `ℝ`. Composing with `Lp.fourierTransformₗᵢ` and the $2\pi$-rescaling isometry onto `Lp F 2 mellinVerticalMeasure` extends `mellin` from $L^1 \cap L^2$ to the unitary Mellin--Plancherel equivalence `mellinPlancherelₗᵢ`, yielding dual-line Parseval product formulas.

**Main declarations**

- `MeasureTheory.mellinMeasure`, `MeasureTheory.mellinVerticalMeasure`, `MeasureTheory.instSigmaFiniteMellinMeasure`, `MeasureTheory.instSigmaFiniteMellinVerticalMeasure`
- `MeasureTheory.memLp_two_mellinMeasure_iff_rpow_smul`, `MeasureTheory.memLp_two_mellinMeasure_iff_mellinLogPullback`, `MeasureTheory.memLp_two_mellinVerticalMeasure_iff`, `MeasureTheory.eLpNorm_two_mellinMeasure_eq_rpow_smul`, `MeasureTheory.eLpNorm_two_mellinMeasure_eq_mellinLogPullback`, `MeasureTheory.integral_norm_sq_mellinMeasure`, `MeasureTheory.integral_norm_sq_rpow_smul_Ioi`, `MeasureTheory.integral_norm_sq_mellinLogPullback`
- `MeasureTheory.memLp_mellin_vertical_two`, `MeasureTheory.memLp_mellin_vertical_two_mellinVerticalMeasure`, `MeasureTheory.integrable_inner_mellin_vertical`, `MeasureTheory.integrableOn_rpow_smul_inner_of_memLp_mellinMeasure`, `MeasureTheory.mellin_plancherel_inner`, `MeasureTheory.mellin_plancherel_norm_sq`
- `MeasureTheory.mellinLogPullbackL2ₗᵢ`, `MeasureTheory.mellinVerticalScaleL2ₗᵢ`, `MeasureTheory.mellinPlancherelₗᵢ`, `MeasureTheory.coeFn_mellinPlancherelₗᵢ_toLp`, `MeasureTheory.coeFn_mellinPlancherelₗᵢ_symm_toLp`, `MeasureTheory.eq_mellinPlancherelₗᵢ_of_ae_eq_mellin`, `MeasureTheory.existsUnique_mellinPlancherelₗᵢ`
- `MeasureTheory.integrableOn_cpow_mul_of_memLp_mellinMeasure`, `MeasureTheory.integrable_mellin_mul_mellin_sub`, `MeasureTheory.integral_cpow_mul_eq_mellin_parseval`
- `MeasureTheory.memLp_two_mellinMeasure_indicator_Ioc_one`, `MeasureTheory.not_memLp_two_mellinMeasure_const_one`, `MeasureTheory.mellin_parseval_indicator_Ioc_one`, `MeasureTheory.mellin_parseval_indicator_Ioc_one_ne_zero`

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Folland 2015](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*; [Butzer & Jansche 1997](https://doi.org/10.1007/bf02649101), *A direct approach to the Mellin transform*; [Oberhettinger 1974](https://doi.org/10.1007/978-3-642-65975-1), *Tables of Mellin Transforms*; [Bardaro, Butzer & Mantellini 2015](https://doi.org/10.1080/10652469.2015.1087401), *The Mellin–Parseval formula and its interconnections with the exponential sampling theorem of optical physics*


### Multidimensional Exponential Sampling and Cardinal Truncation Bounds

`PaperLib.Analysis.MellinTransform.Sampling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MellinTransform/Sampling.lean) · 24 public theorems · 6 definitions · 1,449 lines

This module develops multidimensional exponential sampling on `MeasureTheory.mellinPosOrthant n`, Parseval sampling identities, quantitative sinc-series tail and truncation error bounds, and non-vacuity and strict-bandwidth witnesses:

1. **Normalized sinc Parseval identities and tail bounds**: `MeasureTheory.hasSum_sq_sinc_pi_sub`, `MeasureTheory.hasSum_sq_mellinSincPi_sub`, `MeasureTheory.tsum_sq_sinc_pi_sub_tail_nat_le`, `MeasureTheory.tsum_sq_sinc_pi_sub_tail_le`, `MeasureTheory.tsum_sq_mellinSincPi_sub_tail_nat_le`, and `MeasureTheory.tsum_sq_mellinSincPi_sub_tail_le`.
2. **Mellin membership and `L²`-orthogonality of shifted `lin` kernels**: `MeasureTheory.memLp_two_mellinMeasurePi_mellinLinShift`, `MeasureTheory.isMellinBandLimitedPi_mellinLinShift`, `MeasureTheory.isMellinBandLimitedPi_mellinLinShift_div_pi`, `MeasureTheory.inner_mellinLinShift`, and `MeasureTheory.xWeightedNormPi_mellinLinShift`.
3. **Exponential sampling expansion, Parseval frame identity, and truncation bounds**: `MeasureTheory.Lp.hasSum_sampling_norm_sq`, `MeasureTheory.IsMellinBandLimitedPi.hasSum_sampling_norm_sq`, `MeasureTheory.Lp.hasSum_mellinBandLimitedRep_sampling`, `MeasureTheory.IsMellinBandLimitedPi.hasSum_sampling`, `MeasureTheory.IsMellinBandLimitedPi.norm_sub_sampling_sum_nat_le`, `MeasureTheory.IsMellinBandLimitedPi.norm_sub_sampling_sum_le`, along with Nyquist (`W / π`) and oversampled (`W ≤ π * T`) specializations for `IsMellinBandLimitedPi c W`.
4. **Non-vacuity and strict-bandwidth witnesses**: `MeasureTheory.exists_nontrivial_mellin_sampling_witness` and `MeasureTheory.not_isMellinBandLimitedPi_mellinLinShift_strict`.

**Main declarations**

- `MeasureTheory.hasSum_sq_sinc_pi_sub`, `MeasureTheory.hasSum_sq_mellinSincPi_sub`, `MeasureTheory.tsum_sq_sinc_pi_sub_tail_nat_le`, `MeasureTheory.tsum_sq_sinc_pi_sub_tail_le`, `MeasureTheory.tsum_sq_mellinSincPi_sub_tail_nat_le`, `MeasureTheory.tsum_sq_mellinSincPi_sub_tail_le`
- `MeasureTheory.memLp_two_mellinMeasurePi_mellinLinShift`, `MeasureTheory.isMellinBandLimitedPi_mellinLinShift`, `MeasureTheory.isMellinBandLimitedPi_mellinLinShift_div_pi`, `MeasureTheory.inner_mellinLinShift`, `MeasureTheory.xWeightedNormPi_mellinLinShift`
- `MeasureTheory.Lp.hasSum_sampling_norm_sq`, `MeasureTheory.IsMellinBandLimitedPi.hasSum_sampling_norm_sq`, `MeasureTheory.Lp.hasSum_mellinBandLimitedRep_sampling`, `MeasureTheory.IsMellinBandLimitedPi.hasSum_sampling`, `MeasureTheory.IsMellinBandLimitedPi.norm_sub_sampling_sum_nat_le`, `MeasureTheory.IsMellinBandLimitedPi.norm_sub_sampling_sum_le`, `MeasureTheory.IsMellinBandLimitedPi.hasSum_sampling_nyquist`, `MeasureTheory.IsMellinBandLimitedPi.hasSum_sampling_norm_sq_nyquist`, `MeasureTheory.IsMellinBandLimitedPi.norm_sub_sampling_sum_nyquist_nat_le`, `MeasureTheory.IsMellinBandLimitedPi.hasSum_sampling_oversampled`, `MeasureTheory.IsMellinBandLimitedPi.hasSum_sampling_norm_sq_oversampled`
- `MeasureTheory.exists_nontrivial_mellin_sampling_witness`, `MeasureTheory.not_isMellinBandLimitedPi_mellinLinShift_strict`
- All results in this module hold under the standard Lean axioms.

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Doetsch 1974](https://doi.org/10.1007/978-3-642-65690-3), *Introduction to the Theory and Application of the Laplace Transformation*; [Bardaro, Butzer & Mantellini 2015](https://doi.org/10.1080/10652469.2015.1087401), *The Mellin–Parseval formula and its interconnections with the exponential sampling theorem of optical physics*; [Bardaro, Mantellini & Schmeisser 2019](https://doi.org/10.1007/s00025-019-1044-5), *Exponential Sampling Series: Convergence in Mellin–Lebesgue Spaces*; [Acar, Kursun & Turgay 2022](https://doi.org/10.2989/16073606.2021.1992033), *Multidimensional Kantorovich modifications of exponential sampling series*; [Butzer & Jansche 1997](https://doi.org/10.1007/bf02649101), *A direct approach to the Mellin transform*


### Convergence Strips, Logarithmic Pullback, and Uniqueness for the Mellin Transform

`PaperLib.Analysis.MellinTransform.Strip` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MellinTransform/Strip.lean) · 45 public theorems · 3 definitions · 749 lines

This module develops the functional-analytic and complex-analytic strip theory of the Mellin transform `mellin f s = ∫ t in Set.Ioi 0, (t : ℂ) ^ (s - 1) • f t` for functions `f : ℝ → E` valued in a complex normed space `E`:

1. **Logarithmic pullback, weighted $L^1$ seminorms, and convergence domains**: `MeasureTheory.mellinLogPullback σ f u = Real.exp (-σ * u) • f (Real.exp (-u))` identifies the multiplicative half-line `(0, ∞)` with additive `ℝ`, equating `MellinConvergent f s` to Lebesgue integrability of `mellinLogPullback s.re f`, rewriting `mellin f s` as the Fourier transform `𝓕 (mellinLogPullback s.re f) (s.im / (2 * π))`, and bounding `‖mellin f s‖` by the real-abscissa seminorm `MeasureTheory.mellinL1Norm f s.re`.
2. **Strip convexity and Hölder log-convexity**: `MeasureTheory.mellinDomain f = {s : ℂ | MellinConvergent f s}` depends only on `s.re`, is invariant under vertical shifts, and is convex over `ℝ`. Moreover, `mellinL1Norm f` is log-convex across every closed interval `[σ₁, σ₂]` of convergence abscissae.
3. **Vertical continuity and Riemann--Lebesgue decay**: along any convergent vertical line `σ + i y`, `y ↦ mellin f (σ + y * I)` is continuous and vanishes along `Filter.cocompact ℝ` (hence as `y → +∞` and `y → -∞`).
4. **Almost-everywhere Mellin inversion and vertical-line uniqueness**: for complete `E`, distributional Fourier inversion on `L¹(ℝ, E) ↪ 𝓢'(ℝ, E)` yields `mellinInv σ (mellin f) =ᵐ[volume.restrict (Set.Ioi 0)] f` whenever `MellinConvergent f σ` and `Complex.VerticalIntegrable (mellin f) σ`, without assuming continuity of `f`. Moreover, agreement of `mellin f` and `mellin g` along a single convergent vertical line forces almost-everywhere equality on `(0, ∞)` (and pointwise equality under `ContinuousOn`).
5. **Iterated complex derivatives and analyticity on open vertical strips**: under power-law bounds `f =O[atTop] (· ^ (-a))` and `f =O[𝓝[>] 0] (· ^ (-b))`, every iterated derivative `iteratedDeriv n (mellin f) s` on `Complex.HadamardThreeLines.verticalStrip b a` equals `mellin (fun t ↦ (Real.log t) ^ n • f t) s`, and `mellin f` is `C^ω` (`ContDiffOn ℂ ⊤`) and complex analytic (`AnalyticOnNhd ℂ`) on the open strip.

**Main declarations**

- `MeasureTheory.mellinLogPullback`: exponential-logarithmic pullback `u ↦ Real.exp (-σ * u) • f (Real.exp (-u))` from `(0, ∞)` to `ℝ`.
- `MeasureTheory.mellinL1Norm`: weighted $L^1$ seminorm `∫ t in Set.Ioi 0, t ^ (σ - 1) * ‖f t‖` at real abscissa `σ`.
- `MeasureTheory.mellinDomain`: convergence domain `{s : ℂ | MellinConvergent f s}`.
- `MeasureTheory.mellinConvergent_iff_re`, `MeasureTheory.mellinConvergent_iff_integrable_mellinLogPullback`, `MeasureTheory.mellin_eq_fourier_mellinLogPullback`, `MeasureTheory.norm_mellin_le_mellinL1Norm`: logarithmic-pullback Fourier dictionary and vertical $L^1$ norm bound.
- `MellinConvergent.mono_strip`, `MeasureTheory.convex_mellinDomain`, `MeasureTheory.mellinL1Norm_le_rpow_mul_rpow`, `MeasureTheory.norm_mellin_le_rpow_mul_rpow`: strip convexity and Hölder log-convexity.
- `MeasureTheory.continuous_mellin_vertical`, `MeasureTheory.tendsto_mellin_vertical_cocompact`, `MeasureTheory.tendsto_mellin_vertical_atTop`, `MeasureTheory.tendsto_mellin_vertical_atBot`: vertical continuity and Riemann--Lebesgue decay.
- `MeasureTheory.mellinInv_mellin_ae_eq`, `MeasureTheory.ae_eq_zero_of_mellin_vertical_eq_zero`, `MeasureTheory.ae_eq_of_mellin_vertical_eq`, `MeasureTheory.eqOn_Ioi_of_mellin_vertical_eq`: almost-everywhere Mellin inversion and vertical-line uniqueness on `(0, ∞)`.
- `MeasureTheory.mellinConvergent_log_pow_smul_of_isBigO_rpow`, `MeasureTheory.iteratedDeriv_mellin_of_isBigO_rpow`, `MeasureTheory.contDiffOn_mellin_verticalStrip`, `MeasureTheory.analyticOnNhd_mellin_verticalStrip`: iterated logarithmic-moment derivatives, smoothness, and complex analyticity on open vertical strips.
- `MeasureTheory.exists_mem_mellinDomain_one`, `MeasureTheory.exists_notMem_mellinDomain_one`: non-vacuity and non-tautology witnesses for `mellinDomain` on `ℝ → ℂ`.

**Sources**: [Doetsch 1974](https://doi.org/10.1007/978-3-642-65690-3), *Introduction to the Theory and Application of the Laplace Transformation*; [Oberhettinger 1974](https://doi.org/10.1007/978-3-642-65975-1), *Tables of Mellin Transforms*; [Butzer & Jansche 1997](https://doi.org/10.1007/bf02649101), *A direct approach to the Mellin transform*; [Paris & Kaminski 2001](https://doi.org/10.1017/cbo9780511546662), *Asymptotics and Mellin-Barnes Integrals*


### Multidimensional Mellin Product Measures and Power-Weighted $X_c^p(\mathbb{R}_+^n)$ Spaces

`PaperLib.Analysis.MellinTransform.WeightedSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MellinTransform/WeightedSpace.lean) · 64 public theorems · 7 definitions · 832 lines

Flags: 1 formalization caveat

This module provides the measure-theoretic foundations for the multidimensional Mellin transform on the open positive orthant `MeasureTheory.mellinPosOrthant n = (0, ∞)^n` inside `Fin n → ℝ`, together with the power-weighted spaces $X_c^p(\mathbb{R}_+^n)$ and logarithmic-pullback $L^2$ equivalences to `EuclideanSpace ℝ (Fin n)`.

**Main declarations**

- `MeasureTheory.mellinPosOrthant`, `MeasureTheory.mellinPosOrthant_def`, `MeasureTheory.mem_mellinPosOrthant`, `MeasureTheory.isOpen_mellinPosOrthant`, `MeasureTheory.measurableSet_mellinPosOrthant`
- `MeasureTheory.mellinMeasurePi`, `MeasureTheory.mellinMeasurePi_def`, `MeasureTheory.instSigmaFiniteMellinMeasurePi`, `MeasureTheory.mellinMeasurePi_pi`, `MeasureTheory.mellinMeasurePi_eq_withDensity`, `MeasureTheory.mellinMeasurePi_apply`, `MeasureTheory.mellinMeasurePi_compl_posOrthant`, `MeasureTheory.ae_mellinMeasurePi_iff`
- `MeasureTheory.mellinVerticalPiMeasure`, `MeasureTheory.mellinVerticalPiMeasure_def`, `MeasureTheory.instSigmaFiniteMellinVerticalPiMeasure`, `MeasureTheory.mellinVerticalPiMeasure_eq_smul`, `MeasureTheory.mellinVerticalPiMeasure_apply`, `MeasureTheory.ae_mellinVerticalPiMeasure_iff`
- `MeasureTheory.measurePreserving_two_pi_mul_mellinVerticalPiMeasure`, `MeasureTheory.measurableEmbedding_two_pi_mul_mellinVerticalPiMeasure`, `MeasureTheory.measurePreserving_div_two_pi_mellinVerticalPiMeasure`, `MeasureTheory.measurePreserving_exp_neg_mellinMeasurePi_zero`, `MeasureTheory.measurableEmbedding_exp_neg_mellinMeasurePi_zero`, `MeasureTheory.measurePreserving_neg_log_mellinMeasurePi_zero`
- `MeasureTheory.mellinLogPullbackPi`, `MeasureTheory.mellinLogPullbackPi_def`, `MeasureTheory.mellinLogPullbackPi_apply`, `MeasureTheory.norm_mellinLogPullbackPi`
- `MeasureTheory.integral_norm_sq_mellinMeasurePi`, `MeasureTheory.integral_norm_sq_rpow_smul_mellinPosOrthant`, `MeasureTheory.eLpNorm_two_mellinVerticalPiMeasure`, `MeasureTheory.memLp_two_mellinVerticalPiMeasure_iff`, `MeasureTheory.integral_norm_sq_mellinVerticalPiMeasure`
- `MeasureTheory.MemXWeightedLpPi`, `MeasureTheory.memXWeightedLpPi_def`, `MeasureTheory.memXWeightedLpPi_iff`, `MeasureTheory.xWeightedNormPi`, `MeasureTheory.xWeightedNormPi_def`, `MeasureTheory.memXWeightedLpPi_one_iff`, `MeasureTheory.xWeightedNormPi_one_eq`, `MeasureTheory.eLpNorm_two_mellinMeasurePi_eq_rpow_smul`, `MeasureTheory.memLp_two_mellinMeasurePi_iff_rpow_smul`, `MeasureTheory.memXWeightedLpPi_two_iff`, `MeasureTheory.xWeightedNormPi_two_eq_eLpNorm`, `MeasureTheory.xWeightedNormPi_two_eq`, `MeasureTheory.xWeightedNormPi_two_toLp_eq`, `MeasureTheory.xWeightedNormPi_two_sq_eq`, `MeasureTheory.memXWeightedLpPi_top_iff`, `MeasureTheory.xWeightedNormPi_top_eq`, `MeasureTheory.ae_norm_le_xWeightedNormPi_top`, `MeasureTheory.eLpNorm_two_mellinMeasurePi_eq_mellinLogPullbackPi`, `MeasureTheory.memLp_two_mellinMeasurePi_iff_mellinLogPullbackPi`, `MeasureTheory.memLp_two_mellinMeasurePi_iff_euclideanSpace`, `MeasureTheory.integral_norm_sq_mellinLogPullbackPi`, `MeasureTheory.memLp_two_mellinVerticalPiMeasure_iff_euclideanSpace`

**Sources**: [Doetsch 1974](https://doi.org/10.1007/978-3-642-65690-3), *Introduction to the Theory and Application of the Laplace Transformation*; [Folland 2015](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*; [Butzer & Jansche 1997](https://doi.org/10.1007/bf02649101), *A direct approach to the Mellin transform*; [Bardaro, Mantellini & Schmeisser 2019](https://doi.org/10.1007/s00025-019-1044-5), *Exponential Sampling Series: Convergence in Mellin–Lebesgue Spaces*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*


### Gamma-Normalized Split Mellin Zeta Regularization

`PaperLib.Analysis.MellinTransform.ZetaRegularization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MellinTransform/ZetaRegularization.lean) · 47 public theorems · 4 definitions · 1,263 lines

This module develops the Gamma-normalized split Mellin zeta function and its regularized multiplicative Haar integral for functions `f : ℝ → E` valued in a complex normed or Banach space `E` with small-`u` asymptotics `f u = u⁻¹ • c_neg1 + c_0 + O(u ^ δ₀)` and large-`u` asymptotics `f u = c_top + O(u ^ (-δ_top))`:

1. **Gamma-normalized split Mellin zeta functions and regularized integral**: `MeasureTheory.mellinZetaLeftExt`, `MeasureTheory.mellinZetaRightExt`, `MeasureTheory.mellinGammaZeta`, and `MeasureTheory.mellinRegularizedIntegral`, together with their algebraic, congruence, constant-shift, `u⁻¹`-cancellation, and continuous linear map commutation APIs.
2. **Half-plane representations, analytic continuation, and derivative at `s = 0`**: on `1 < s.re` (`mellinZetaLeftExt`) and `s.re < 0` (or `s ≠ 0` when `c_top = 0`, `mellinZetaRightExt`), the split extensions recover `(Complex.Gamma s)⁻¹ • mellin (...) s`; under power-law remainder bounds, `mellinGammaZeta` is analytic on `Complex.HadamardThreeLines.verticalStrip (-δ₀) δ_top \ {1}` with value `c_0 - c_top` and complex derivative `mellinRegularizedIntegral f c_neg1 c_0 c_top` at `s = 0`.
3. **Euler-derivative transgression, inversion, and multiplicative rescaling**: for `u • g' u`, the regularized integral equals `g_top - g_0`, yielding operator transgression across continuous linear maps `L : E →L[ℂ] F`; inversion `u ↦ u⁻¹` (for `c_neg1 = 0`) shifts by `-(2 * Real.eulerMascheroniConstant) • (c_0 - c_top)`; dilation `u ↦ f (a * u)` (`0 < a`) scales `mellinGammaZeta` by `(a : ℂ) ^ (-s)` and shifts `mellinRegularizedIntegral` by `-Real.log a • (c_0 - c_top)`.

**Main declarations**

- **Core definitions and algebraic API**: `MeasureTheory.mellinZetaLeftExt`, `MeasureTheory.mellinZetaRightExt`, `MeasureTheory.mellinGammaZeta`, `MeasureTheory.mellinRegularizedIntegral`, `MeasureTheory.mellinRegularizedIntegral_eq_sub_deriv_Gamma_one`, `MeasureTheory.mellinGammaZeta_zero`, `MeasureTheory.mellinGammaZeta_sub_const`, `MeasureTheory.mellinRegularizedIntegral_sub_const`, `MeasureTheory.mellinGammaZeta_const`, `MeasureTheory.mellinRegularizedIntegral_const`, `MeasureTheory.mellinGammaZeta_inv_smul_const`, `MeasureTheory.mellinRegularizedIntegral_inv_smul_const`, `MeasureTheory.map_mellinZetaLeftExt`, `MeasureTheory.map_mellinZetaRightExt`, `MeasureTheory.map_mellinGammaZeta`, `MeasureTheory.map_mellinRegularizedIntegral`.
- **Half-plane representations, analyticity, and derivative at `0`**: `MeasureTheory.mellinZetaLeftExt_eq_inv_Gamma_smul_mellin`, `MeasureTheory.mellinZetaRightExt_eq_inv_Gamma_smul_mellin`, `MeasureTheory.mellinZetaRightExt_zero_eq_inv_Gamma_smul_mellin`, `MeasureTheory.mellinGammaZeta_eq_inv_Gamma_smul_mellin`, `MeasureTheory.analyticOnNhd_mellinZetaLeftExt`, `MeasureTheory.analyticOnNhd_mellinZetaRightExt`, `MeasureTheory.analyticOnNhd_mellinGammaZeta`, `MeasureTheory.hasDerivAt_mellinZetaLeftExt_zero`, `MeasureTheory.hasDerivAt_mellinZetaRightExt_zero`, `MeasureTheory.hasDerivAt_mellinGammaZeta_zero_of_continuousAt`, `MeasureTheory.hasDerivAt_mellinGammaZeta_zero`, `MeasureTheory.deriv_mellinGammaZeta_zero`.
- **Transgression, inversion, and multiplicative rescaling**: `MeasureTheory.mellinRegularizedIntegral_mul_deriv`, `MeasureTheory.map_mellinRegularizedIntegral_eq_sub_of_transgression`, `MeasureTheory.mellinRegularizedIntegral_comp_inv`, `MeasureTheory.mellinRegularizedIntegral_comp_mul_left`, `MeasureTheory.mellinGammaZeta_comp_mul_left`.

**Sources**: [Doetsch 1974](https://doi.org/10.1007/978-3-642-65690-3), *Introduction to the Theory and Application of the Laplace Transformation*; [Oberhettinger 1974](https://doi.org/10.1007/978-3-642-65975-1), *Tables of Mellin Transforms*; [Lapidus & van Frankenhuijsen 2006](https://doi.org/10.1007/978-0-387-35208-4), *Fractal Geometry, Complex Dimensions and Zeta Functions*; [Lapidus, Radunović & Žubrinić 2017](https://doi.org/10.1007/978-3-319-44706-3), *Fractal Zeta Functions and Fractal Drums*; [Paris & Kaminski 2001](https://doi.org/10.1017/cbo9780511546662), *Asymptotics and Mellin-Barnes Integrals*


