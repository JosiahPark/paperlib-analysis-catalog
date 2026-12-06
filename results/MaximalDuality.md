# Maximal Duality

Area `PaperLib.Analysis.MaximalDuality` of DeepMind's PaperLib: 8 modules, 211 public theorems, 31 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AbstractHilbert` | 10 | Abstract Hilbert-Space $r$-Variational and $\lambda$-Jump Inequalities |
| `ConvolutionLCA` | 46 | Measure Convolutions and Bochner Spectral Representation on LCA Groups |
| `ErgodicMaximal` | 49 | Maximal Ergodic Theorem via Dualization |
| `OffZeroMarcinkiewicz` | 2 | Off-Zero Marcinkiewicz Interpolation from Finite $p_0 > 0$ to $\infty$ |
| `PositiveOperator` | 43 | Positive Operators, Maximal Inequality, and Energy Bounds on Hilbert Spaces |
| `RadonCommutator` | 13 | Frequency Separation, Averaged Translations, and Commutator Estimates for Radon Convolutions |
| `RadonMaximal` | 4 | Maximal Estimates for Convolutions with Radon Measures on LCA Groups |
| `SupremumDuality` | 44 | Exact $L^p$ Duality for Suprema, $r$-Variations, and Jump Counts |

### Abstract Hilbert-Space $r$-Variational and $\lambda$-Jump Inequalities

`PaperLib.Analysis.MaximalDuality.AbstractHilbert` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MaximalDuality/AbstractHilbert.lean) · 10 public theorems · 1 definitions · 1,475 lines

This module completes the abstract Hilbert-space theorem (`thm:abstract-hilbert-inequalities`) for antitone sequences of positive, positivity-preserving operators `0 ≤ T (n + 1) ≤ T n ≤ 1` on `Lp ℂ 2 μ`, building on the maximal inequality and energy estimates in `PaperLib.Analysis.MaximalDuality.PositiveOperator` and the exact `L²` dualization identities in `PaperLib.Analysis.MaximalDuality.SupremumDuality`:

1. **$r$-variational inequality (`2 < r`)** via dyadic amplitude shell decomposition and the `L²` energy estimate, with explicit constant `√33 · (1 - 2^{-(r - 2) / (2 (r - 1))})⁻¹`.
2. **$\lambda$-jump inequality** under a uniform `L∞` operator bound `K ≥ 0`, with constant `√(1 + 4 K)`, specializing under the sub-Markov condition `IsSubMarkov` to constant `√5`.
3. **Shifted self-adjoint contraction remark**: dropping `0 ≤ T n` in favor of self-adjointness and `‖T n‖ ≤ 1`, applying the theorem to `S n = (1 / 2) • (1 + T n)` yields the `r`-variational and sub-Markov jump inequalities with constants `2 √33 · (1 - 2^{-(r - 2) / (2 (r - 1))})⁻¹` and `2 √5`.

**Main declarations**

- `MeasureTheory.Lp.eLpNorm_eRVariation_Icc_le`, `MeasureTheory.Lp.eLpNorm_eRVariation_int_le`
- `MeasureTheory.Lp.iSup_eLpNorm_eJumpCount_Icc_le_of_Linfty`, `MeasureTheory.Lp.iSup_eLpNorm_eJumpCount_int_le_of_Linfty`, `MeasureTheory.Lp.eLpNorm_eJumpCount_int_le_of_Linfty`, `MeasureTheory.Lp.iSup_eLpNorm_eJumpCount_int_le`, `MeasureTheory.Lp.eLpNorm_eJumpCount_int_le`
- `MeasureTheory.Lp.eLpNorm_eRVariation_int_le_of_isSelfAdjoint_contraction`, `MeasureTheory.Lp.iSup_eLpNorm_eJumpCount_int_le_of_isSelfAdjoint_contraction`, `MeasureTheory.Lp.eLpNorm_eJumpCount_int_le_of_isSelfAdjoint_contraction`

**Sources**: [Conway 1985](https://doi.org/10.1007/978-1-4757-3828-5), *A Course in Functional Analysis*; [Sz.-Nagy, Foias, Bercovici & Kérchy 2010](https://doi.org/10.1007/978-1-4419-6094-8), *Harmonic Analysis of Operators on Hilbert Space*; [Lépingle 1976](https://doi.org/10.1007/bf00532696), *La variation d'ordre p des semi-martingales*; [Pisier & Xu 1988](https://doi.org/10.1007/bf00959613), *The strong p-variation of martingales and orthogonal series*; [Jones, Kaufman, Rosenblatt & Wierdl 1998](https://doi.org/10.1017/s0143385798108349), *Oscillation in ergodic theory*; [Bourgain 1989](https://doi.org/10.1007/bf02698838), *Pointwise ergodic theorems for arithmetic sets*


### Measure Convolutions and Bochner Spectral Representation on LCA Groups

`PaperLib.Analysis.MaximalDuality.ConvolutionLCA` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MaximalDuality/ConvolutionLCA.lean) · 46 public theorems · 3 definitions · 1,377 lines

This module develops convolution with finite and probability Radon measures on locally compact abelian (LCA) groups, together with the Bochner spectral representation on $L^2$ that replaces dual Haar Plancherel without requiring a dual Haar measure or second countability.

**Main declarations**

- `MeasureTheory.measureConv`: pointwise convolution `(f * ν)(x) = ∫ y, f (x - y) ∂ν`.
- `MeasureTheory.eLpNorm_measureConv_le`: $L^p$ contractivity of probability measure convolution for all $1 \le p \le \infty$.
- `MeasureTheory.norm_measureConv_sq_le`: pointwise Jensen inequality for probability convolutions.
- `MeasureTheory.ae_nonneg_measureConv`, `MeasureTheory.ae_le_one_measureConv`: positivity preservation and sub-Markov upper bound.
- `MeasureTheory.lintegral_measureConv_eq`: $L^1$ norm preservation for nonnegative integrable functions.
- `MeasureTheory.integral_measureConv_mul`: transpose identity with the reflected measure `ν.map Neg.neg`.
- `MeasureTheory.measureConvLp`: the bounded linear convolution operator on $L^p(G, m; \mathbb{C})$ for $1 \le p < \infty$, with `MeasureTheory.measureConvLp_ae_eq_measureConv` and `MeasureTheory.adjoint_measureConvLp`.
- `MeasureTheory.measureFourier`: Fourier–Stieltjes transform $\widehat{\nu}(\chi)$ of a measure on an additive topological group, with `MeasureTheory.norm_measureFourier_le_one` and `MeasureTheory.measureFourier_map_neg`.
- `MeasureTheory.exists_spectralMeasure_l2_translate`: Bochner spectral measure of an $L^2$ function on an LCA group.
- `MeasureTheory.inner_measureConvLp_eq_integral_measureFourier`: spectral inner-product representation for measure convolutions.
- `MeasureTheory.integral_norm_sub_translate_measureConvLp_sq`: Bochner averaged translation $L^2$ identity.
- `MeasureTheory.isSelfAdjoint_measureConvLp_of_im_measureFourier_eq_zero`, `MeasureTheory.measureConvLp_nonneg_of_measureFourier_nonneg`, `MeasureTheory.measureConvLp_le_of_measureFourier_le`, `MeasureTheory.measureConvLp_le_one`: self-adjointness and Loewner order criteria.

**Sources**: [Deitmar & Echterhoff 2014](https://doi.org/10.1007/978-3-319-05792-7), *Principles of Harmonic Analysis*; [Graham & McGehee 1979](https://doi.org/10.1007/978-1-4612-9976-9), *Essays in Commutative Harmonic Analysis*; [Folland 2015](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*; [Rudin 1990](https://doi.org/10.1002/9781118165621), *Fourier Analysis on Groups*


### Maximal Ergodic Theorem via Dualization

`PaperLib.Analysis.MaximalDuality.ErgodicMaximal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MaximalDuality/ErgodicMaximal.lean) · 49 public theorems · 8 definitions · 1,268 lines

Flags: 2 formalization caveats

This module develops the symmetric ergodic averages $A_N f(x) = \frac{1}{2N+1} \sum_{n=-N}^N f(T^n x)$ associated with an invertible measure-preserving transformation $T : \alpha \simeq^m \alpha$ on a measure space $(\alpha, \mu)$, and proves the $L^p(\mu)$ maximal ergodic inequality for all $p \in (1, \infty]$ via the dualization method of Langowski, Mirek, Wright, and Wróbel.

**Main declarations**

- `MeasureTheory.MeasurableEquiv.zpow`: integer iterates $T^n : \alpha \simeq^m \alpha$ of a measurable automorphism `T : α ≃ᵐ α`.
- `MeasureTheory.symmErgodicAvg`, `MeasureTheory.symmErgodicAvgReal`, `MeasureTheory.symmErgodicAvgENNReal`, `MeasureTheory.symmErgodicAvgLp`: symmetric ergodic averages on `ℂ`, `ℝ`, `ℝ≥0∞`, and `Lp ℂ p μ` (`1 ≤ p ≤ ∞`).
- `MeasureTheory.integral_symmErgodicAvg_mul`: self-adjointness / transpose identity $\int (A_N f) g \, d\mu = \int f (A_N g) \, d\mu$.
- `MeasureTheory.eLpNorm_symmErgodicAvg_le`: $L^p(\mu)$ contractivity for all $1 \le p \le \infty$.
- `MeasureTheory.lintegral_symmErgodicAvgENNReal_mul_prod_le` and `MeasureTheory.integral_symmErgodicAvgReal_mul_prod_le`: $k$-fold engulfing inequalities.
- `MeasureTheory.eLpNorm_sum_symmErgodicAvg_le`: vector-valued $L^k$ bound for $k \ge 2$.
- `MeasureTheory.eLpNorm_iSup_symmErgodicAvg_conjNat_le`: maximal ergodic inequality at conjugate exponents $p_k = k / (k - 1)$ ($k \ge 2$) with explicit constant $k 2^{k-1}$.
- `MeasureTheory.eLpNorm_iSup_symmErgodicAvg_le`: maximal ergodic inequality on $L^p(\mu)$ for every $1 < p \le \infty$ with a universal constant depending only on $p$.
- `MeasureTheory.exists_symmErgodicAvg_int_witness`: nontrivial witness on $\mathbb{Z}$ with counting measure.

**Sources**: [Einsiedler & Ward 2011](https://doi.org/10.1007/978-0-85729-021-2), *Ergodic Theory*; [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Eisner, Farkas, Haase & Nagel 2015](https://doi.org/10.1007/978-3-319-16898-2), *Operator Theoretic Aspects of Ergodic Theory*; [Stein 1961](https://doi.org/10.1073/pnas.47.12.1894), *On the maximal ergodic theorem*; [Bourgain 1989](https://doi.org/10.1007/bf02698838), *Pointwise ergodic theorems for arithmetic sets*


### Off-Zero Marcinkiewicz Interpolation from Finite $p_0 > 0$ to $\infty$

`PaperLib.Analysis.MaximalDuality.OffZeroMarcinkiewicz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MaximalDuality/OffZeroMarcinkiewicz.lean) · 2 public theorems · 0 definitions · 200 lines

Marcinkiewicz interpolation for subadditive operators from an arbitrary finite exponent $p_0 > 0$ to $\infty$, in both weak-type layer-cake form and strong-type `eLpNorm` form with explicit interpolated constants.

**Main declarations**

- `MeasureTheory.lintegral_rpow_le_of_rpow_mul_meas_lt_le_of_le_eLpNormEssSup`: weak-type Marcinkiewicz interpolation from any finite $p_0 > 0$ to $\infty$.
- `MeasureTheory.eLpNorm_le_of_strongType_and_top`: strong-type `eLpNorm` Marcinkiewicz interpolation from any finite $p_0 > 0$ to $\infty$ with explicit constant.

**Sources**: [Bergh & Löfström 1976](https://doi.org/10.1007/978-3-642-66451-9), *Interpolation Spaces*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Stein & Weiss 1959](https://doi.org/10.1512/iumj.1959.8.58019), *An Extension of a Theorem of Marcinkiewicz and Some of Its Applications*; [Stein 1971](https://doi.org/10.1515/9781400883882), *Singular Integrals and Differentiability Properties of Functions*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1230-8), *Modern Fourier Analysis*


### Positive Operators, Maximal Inequality, and Energy Bounds on Hilbert Spaces

`PaperLib.Analysis.MaximalDuality.PositiveOperator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MaximalDuality/PositiveOperator.lean) · 43 public theorems · 7 definitions · 1,405 lines

This module develops Hilbert-space and `L²` positive-operator inequalities used in the duality approach to maximal, variational, and jump estimates:

1. **Operator Cauchy–Schwarz and quadratic difference identities** on any inner product space over `𝕜` (`[RCLike 𝕜]`): semi-inner-product Cauchy–Schwarz for a positive operator, finite-sum operator Cauchy–Schwarz for positive operators summing to at most `1`, and the quadratic difference identity for symmetric and self-adjoint operators.
2. **Positivity-preserving and sub-Markov operators on `Lp ℂ 2 μ`**: the modulus lift `MeasureTheory.Lp.normLpPositiveOperator`, the predicates `MeasureTheory.Lp.IsPositivityPreserving` and `MeasureTheory.Lp.IsSubMarkov` with closure laws, `[Nontrivial]` witnesses on `Fin 2` with counting measure, pointwise domination `‖T h x‖ ≤ (T (normLpPositiveOperator h) x).re`, and the `L∞` contraction bound for positivity-preserving sub-Markov operators.
3. **Quadratic difference bound** for self-adjoint positivity-preserving operators on `Lp ℂ 2 μ`.
4. **Sharp maximal inequality with constant `2`** for antitone sequences `0 ≤ T (n + 1) ≤ T n ≤ 1` of positivity-preserving operators on `Lp ℂ 2 μ`, proved via self-contained `L²` finite-supremum dualization, summation by parts, and monotone convergence.
5. **Energy bounds for monotone increments** `D k = T (k - 1) - T k`, in both `L²` form and under a uniform `L∞` bound `K ≥ 0` (specializing to `K = 1` for sub-Markov operators).

**Main declarations**

- `ContinuousLinearMap.IsPositive.norm_inner_sq_le`, `ContinuousLinearMap.IsPositive.norm_apply_le_of_le_one`, `ContinuousLinearMap.norm_sum_sq_le_sum_re_inner`, `ContinuousLinearMap.IsSymmetric.re_inner_sub_re_inner`, `ContinuousLinearMap.IsSelfAdjoint.re_inner_sub_re_inner`
- `MeasureTheory.Lp.normLpPositiveOperator`, `MeasureTheory.Lp.IsPositivityPreserving`, `MeasureTheory.Lp.IsPositivityPreserving.ae_norm_le_apply_normLp`, `MeasureTheory.Lp.IsPositivityPreserving.ae_norm_le_apply_of_ae_norm_le`, `MeasureTheory.Lp.IsSubMarkov`, `MeasureTheory.Lp.IsPositivityPreserving.eLpNorm_top_le_one_of_isSubMarkov`, `MeasureTheory.Lp.IsPositivityPreserving.eLpNorm_top_le_of_isSubMarkov`
- `MeasureTheory.Lp.abs_re_inner_sub_le_two_mul_integral`
- `MeasureTheory.Lp.exists_dual_family_eLpNorm_biSup`, `MeasureTheory.Lp.eLpNorm_iSup_Icc_le_two_mul`, `MeasureTheory.Lp.eLpNorm_iSup_int_le_two_mul`
- `MeasureTheory.Lp.norm_sum_diff_sq_le_energy`, `MeasureTheory.Lp.norm_sum_diff_sq_le_bounded_energy_of_Linfty`, `MeasureTheory.Lp.norm_sum_diff_sq_le_bounded_energy`

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Yosida 1965](https://doi.org/10.1007/978-3-642-52814-9), *Functional Analysis*; [Schaefer 1974](https://doi.org/10.1007/978-3-642-65970-6), *Banach Lattices and Positive Operators*; [Arendt, Grabosch, Greiner et al. 1986](https://doi.org/10.1007/bfb0074922), *One-parameter Semigroups of Positive Operators*; [Sz.-Nagy, Foias, Bercovici & Kérchy 2010](https://doi.org/10.1007/978-1-4419-6094-8), *Harmonic Analysis of Operators on Hilbert Space*; [Davies 1989](https://doi.org/10.1017/cbo9780511566158), *Heat Kernels and Spectral Theory*


### Frequency Separation, Averaged Translations, and Commutator Estimates for Radon Convolutions

`PaperLib.Analysis.MaximalDuality.RadonCommutator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MaximalDuality/RadonCommutator.lean) · 13 public theorems · 1 definitions · 1,440 lines

This module establishes Steps 1–2 of the dualization proof for maximal estimates of convolutions with inner regular Borel probability measures on locally compact abelian (LCA) groups:

1. **Frequency separation**: the low-frequency approximation and high-frequency decay bounds at lacunary scales $s_k, s_n$ ($k < n$) combine into $|1 - \widehat{\mu_k}(\chi)|\,|\widehat{\mu_n}(\chi)| \le C_0 C_\infty \lambda^{-\kappa(n-k)}$ with $\kappa = \min\{\alpha, \beta\}$.
2. **Averaged translation estimates (Step 1)**: Bochner's spectral representation (`MeasureTheory.integral_norm_sub_translate_measureConvLp_sq`) yields the $L^2$ averaged translation bound, and Riesz–Thorin interpolation (`TauCeti.eLpNorm_le_rpow_mul_rpow_mul_eLpNorm_of_ne_top`) extends it to $L^r$ for all $r \in [2, \infty)$ with the exact constant $A_r = 2^{1 - 2/r} (2 C_0 C_\infty)^{1/r}$.
3. **Commutator estimates (Step 2)**: bounding the commutator $C_{k, n}(f, g) = T_k f \, T_n g - T_k(f \, T_n g)$ at gap $j = n - k \ge 1$ via Hölder's inequality and the averaged translation estimate, and summing over $j \ge 1$, yields the total $L^{r/2}$ commutator bound in terms of the finite-index vector-valued constant `MeasureTheory.radonSumConst`.

**Main declarations**

- `MeasureTheory.highFreq_bound_iff`: equivalence between the division-free high-frequency bound pair and the piecewise negative-power formulation.
- `MeasureTheory.lacunary_scale_pow_mul_le`: lacunary scale growth $\lambda^{n-k} s_k \le s_n$.
- `MeasureTheory.norm_one_sub_measureFourier_mul_le`: frequency separation estimate for $k < n$.
- `MeasureTheory.eLpNorm_sub_translate_measureConv_le`: $L^r$ averaged translation estimate for $k < n$ and $r \in [2, \infty)$.
- `MeasureTheory.radonSumConst`: best finite-index vector-valued $L^q$ convolution constant $D_{q, \mathbb{I}}$.
- `MeasureTheory.eLpNorm_commutator_gap_le`: fixed-gap $L^{r/2}$ commutator bound.
- `MeasureTheory.eLpNorm_commutator_sum_le`: total $L^{r/2}$ commutator bound summed over $k < n$.

**Sources**: [Folland 2015](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*; [Deitmar & Echterhoff 2014](https://doi.org/10.1007/978-3-319-05792-7), *Principles of Harmonic Analysis*; [Duoandikoetxea 2000](https://doi.org/10.1090/gsm/029), *Fourier Analysis*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Sogge 1993](https://doi.org/10.1017/cbo9780511530029), *Fourier Integrals in Classical Analysis*; [Havin & Jöricke 1994](https://doi.org/10.1007/978-3-642-78377-7), *The Uncertainty Principle in Harmonic Analysis*


### Maximal Estimates for Convolutions with Radon Measures on LCA Groups

`PaperLib.Analysis.MaximalDuality.RadonMaximal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MaximalDuality/RadonMaximal.lean) · 4 public theorems · 1 definitions · 1,479 lines

This module completes Steps 3–4 and proves the main $L^p$ maximal inequality for sequences of convolutions with inner regular Borel probability measures on locally compact abelian (LCA) groups whose Fourier–Stieltjes multipliers obey lacunary low-frequency approximation and high-frequency decay bounds.

**Main declarations**

- `MeasureTheory.radonSumConst_sq_le`: Step 3 bootstrap inequality for `radonSumConst`.
- `MeasureTheory.radonVectorConst`, `MeasureTheory.radonVectorConst_pos`: explicit uniform vector-valued constant in $L^r$ ($r \ge 2$).
- `MeasureTheory.eLpNorm_sum_measureConv_le_of_radon`: uniform vector-valued convolution estimate on $L^r$ ($r \in [2, \infty)$) for finite index sets $I \subset \mathbb{Z}$.
- `MeasureTheory.eLpNorm_iSup_measureConv_le_of_radon`: maximal estimate $\|\sup_{n \in \mathbb{Z}} |f * \mu_n|\|_{L^p(m)} \le C \|f\|_{L^p(m)}$ for all $p \in (1, \infty]$.

**Sources**: [Folland 2015](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*; [Deitmar & Echterhoff 2014](https://doi.org/10.1007/978-3-319-05792-7), *Principles of Harmonic Analysis*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1230-8), *Modern Fourier Analysis*; [Duoandikoetxea 2000](https://doi.org/10.1090/gsm/029), *Fourier Analysis*; [Bourgain 1989](https://doi.org/10.1007/bf02698838), *Pointwise ergodic theorems for arithmetic sets*; [Stein 1971](https://doi.org/10.1515/9781400883882), *Singular Integrals and Differentiability Properties of Functions*


### Exact $L^p$ Duality for Suprema, $r$-Variations, and Jump Counts

`PaperLib.Analysis.MaximalDuality.SupremumDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MaximalDuality/SupremumDuality.lean) · 44 public theorems · 10 definitions · 1,424 lines

Exact $L^p$ duality for finite suprema, $r$-variational seminorms (`eRVariation`, reusing `ePVariationOn`), and linearly-ordered $\lambda$-jump counts (`eJumpCount`, `IsAdmissibleJumpWeight`).

**Main declarations**

- `MeasureTheory.eLpNorm_iSup_eq_iSup_sum_integral`, `MeasureTheory.eLpNorm_iSup_op_le_of_sum_adjoint_le`, `MeasureTheory.eLpNorm_iSup_op_le_of_sum_adjoint_two_le`, `MeasureTheory.iSup_eLpNorm_iSup_op_eq_iSup_sum_adjoint`.
- `MeasureTheory.eRVariation`, `MeasureTheory.StrictChain`, `MeasureTheory.eRVariation_eq_iSup_strictChain`, `MeasureTheory.aemeasurable_eRVariation`, `MeasureTheory.eLpNorm_eRVariation_eq_iSup_sum_integral`, `MeasureTheory.eLpNorm_eRVariation_op_le_of_sum_adjoint_le`, `MeasureTheory.eLpNorm_eRVariation_op_le_of_sum_adjoint_two_le`, `MeasureTheory.iSup_eLpNorm_eRVariation_op_eq_iSup_sum_adjoint`.
- `MeasureTheory.IsOrderedJumpChain`, `MeasureTheory.eJumpCount`, `MeasureTheory.JumpChain`, `MeasureTheory.jumpChainSet`, `MeasureTheory.IsAdmissibleJumpWeight`, `MeasureTheory.eLpNorm_eJumpCount_rpow_half_eq_iSup_weight`, `MeasureTheory.eLpNorm_mul_eJumpCount_rpow_half_eq_mul_iSup_weight`, `MeasureTheory.eLpNorm_eJumpCount_op_le_iff_weight_le`.

**Sources**: [Dudley & Norvaiša 2010](https://doi.org/10.1007/978-1-4419-6950-7), *Concrete Functional Calculus*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Lépingle 1976](https://doi.org/10.1007/bf00532696), *La variation d'ordre p des semi-martingales*; [Pisier & Xu 1988](https://doi.org/10.1007/bf00959613), *The strong p-variation of martingales and orthogonal series*; [Jones, Kaufman, Rosenblatt & Wierdl 1998](https://doi.org/10.1017/s0143385798108349), *Oscillation in ergodic theory*


