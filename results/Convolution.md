# Convolution

Area `PaperLib.Analysis.Convolution` of DeepMind's PaperLib: 35 modules, 1,465 public theorems, 184 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BellShaped/Basic` | 55 | Bell-Shaped Functions, Sign Changes, and Variation Diminution |
| `BellShaped/GammaConvolution` | 4 | Kwaśnicki's Bell-Shape Theorem for Generalized Gamma Convolutions |
| `BoundaryHolder` | 48 | Boundary-to-Global Hölder Regularity via Radial Mollification |
| `ChenMangasarian/AbsSmoothing` | 45 | Symmetric Chen–Mangasarian Absolute-Value Smoothing and Single-Crossing Order |
| `ChenMangasarian/Basic` | 66 | Chen–Mangasarian Smoothing Densities and Plus-Function Calculus |
| `ChenMangasarian/CanonicalKernels` | 57 | Canonical Chen–Mangasarian Smoothing Kernels and Closed-Form Convolutions |
| `ChenMangasarian/KernelDominance` | 14 | Dominance Ordering of Canonical Chen–Mangasarian Smoothing Kernels |
| `Commutator` | 48 | Higher-Order Mollifier Blowup, Symmetric Approximation, and Quadratic Commutators |
| `CutoffMollifier/FriedrichsMollifier` | 59 | Friedrichs Mollifiers and Smooth Approximation in $L^p(\mathbb{R}^d)$ |
| `CutoffMollifier/HeavisidePosPart` | 83 | Heaviside Step Functions and Real Positive/Negative Part Calculus |
| `CutoffMollifier/SmoothCutoff` | 72 | Smooth Radial Ball and Annular Cutoffs |
| `DampedConvolution/Basic` | 48 | Exponentially Damped Geometric Convolutions and Polyak's Contractive Inequality |
| `DiscreteConvolution/MatrixFrame` | 36 | Matrix Convolution Frames, Dual Frames, and Riesz Bases on $\ell^2(\Lambda)^N$ |
| `DiscreteConvolution/MatrixInvertibility` | 9 | Invertibility of Matrix Discrete Convolution Operators on $\ell^2(\Lambda)^N$ |
| `DiscreteConvolution/MatrixOperator` | 51 | Matrix Discrete Convolution Operators on $\ell^2(\Lambda)^N$ |
| `DiscreteConvolution/SymplecticSeries` | 46 | Symplectic Fourier Series and Discrete Convolution on $\ell^2(\Lambda)$ |
| `DomainCompactness/Basic` | 23 | Spatial Domain Convolution Operators and Schur `L²` Self-Adjointness |
| `DomainCompactness/Compactness` | 10 | Compactness of Spatial Domain Convolution Operators and Finite-Rank Projector Splitting |
| `DomainCompactness/Kernels` | 23 | Concrete Convolution Kernels, Sharpness Thresholds, and Non-Vacuity Witnesses |
| `DomainCompactness/OpenBox` | 9 | Euclidean Open Boxes, Difference Sets, and Automatic `2^d k₁` `L¹` Integrability |
| `FiniteGroupYoung` | 25 | Young's Convolution Inequality on Finite Abelian Groups |
| `HalfSpaceMollifier` | 36 | Half-Space Physical-Space Mollifier, `C¹` `L²` Regularity, and `C³` Hölder Derivative Bounds |
| `HolderMollifier` | 88 | McShane–Whitney Hölder Envelopes and Quantitative Radial Mollifier Blowup |
| `Mellin` | 50 | Logarithmic Weight Spaces and Unit-Interval Mellin Convolutions |
| `MellinApproximateIdentity` | 16 | Extended-Real Mellin Approximate Identities and Parametric Upper Semicontinuity |
| `MollifierRate` | 50 | Quantitative $L^2$ and Sobolev Mollification Rates and Moment Saturation |
| `PiecewiseSmoothing` | 61 | Half-Line Jump-Discontinuous Convolutions and Piecewise-$C^1$ Smoothing |
| `RadialMonotoneConvolution` | 30 | Radial Monotonicity under Convolution and Universal Density Bounds |
| `SupNormMollifier` | 87 | Product Smooth Mollification in the Sup-Norm and Constant-Shift Calculus |
| `TemporalMultiplier` | 83 | Neumann Invertibility of Spatial-Multiplier Temporal Convolutions |
| `Titchmarsh/Complex` | 50 | Complex-Valued Causal Convolutions and Left-Supported Whole-Line Kernels |
| `Titchmarsh/InitialZero` | 42 | Forward Convolution Bridges and Initial-Vanishing Length |
| `Titchmarsh/Phragmen` | 2 | Phragmén's Exponential Moment Theorem and Self-Convolution Vanishing |
| `Titchmarsh/Uniqueness` | 8 | Mikusiński's Multiplier Theorem, Titchmarsh's Convolution Theorems, and Volterra Uniqueness |
| `WeightedMollification` | 31 | Locally Absolutely Continuous Derivative Commutation and Weighted One-Dimensional Mollification |

### Bell-Shaped Functions, Sign Changes, and Variation Diminution

`PaperLib.Analysis.Convolution.BellShaped.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Convolution/BellShaped/Basic.lean) · 55 public theorems · 5 definitions · 1,476 lines

Flags: 1 formalization caveat

Foundational real-analytic infrastructure for counting sign changes of functions on `ℝ`, bell-shaped functions (Schoenberg–Kwaśnicki), variation diminution under exponential convolution, Gaussian mollification of compactly supported completely monotone densities, and exclusion of tangential critical points for real-analytic bell-shaped functions.

**Main definitions**

- `PaperLib.Real.signChanges`: sign-change counting in `ℕ∞`.
- `PaperLib.Real.IsBellShaped`: smooth, nonnegative, vanishing functions whose `n`-th derivative has exactly `n` sign changes.
- `PaperLib.Real.expConv`, `PaperLib.Real.gaussKernel`, `PaperLib.Real.gaussHalfConv`: exponential convolution, Gaussian heat kernel, and half-line Gaussian convolution.

**Main results**

- `PaperLib.Real.natCast_le_signChanges_iff_exists_strictMono`, `PaperLib.Real.signChanges_le_of_tendsto`, `PaperLib.Real.signChanges_le_deriv_add_one`, `PaperLib.Real.signChanges_add_one_le_deriv`, `PaperLib.Real.signChanges_iteratedDeriv_eq_of_le`: lower semicontinuity and Rolle/mean-value bounds for sign changes.
- `PaperLib.Real.isBellShaped_of_signChanges_le`, `PaperLib.Real.signChanges_expConv_le`, `PaperLib.Real.signChanges_iteratedDeriv_expConv_le`, `PaperLib.Real.signChanges_iteratedDeriv_gaussHalfConv_le`, `PaperLib.Real.IsBellShaped.existsUnique_deriv_eq_zero_of_analyticOnNhd`, `PaperLib.Real.IsBellShaped.strictMonoOn_Ioc_and_strictAntiOn_Ici_of_analyticOnNhd`: variation diminution and exclusion of tangential critical points for real-analytic bell-shaped functions.

**Literature-linked results**

- *theorem, close match* — Proves variation-diminishing sign-change bounds under exponential and Gaussian convolutions and characterizes zeros and monotonicity of analytic bell-shaped functions. (55 declarations; Schoenberg 1951; Curry & Schoenberg 1966; Efron 1965)

**Sources**: [Bondesson 1992](https://doi.org/10.1007/978-1-4612-2948-3), *Generalized Gamma Convolutions and Related Classes of Distributions and Densities*; [DeVore & Lorentz 1993](https://doi.org/10.1007/978-3-662-02888-9), *Constructive Approximation*; [Schoenberg 1951](https://doi.org/10.1007/bf02790092), *On Polya frequency functions*; [Curry & Schoenberg 1966](https://doi.org/10.1007/bf02788653), *On Pólya frequency functions IV: The fundamental spline functions and their limits*; [Efron 1965](https://doi.org/10.1214/aoms/1177700288), *Increasing Properties of Polya Frequency Function*


### Kwaśnicki's Bell-Shape Theorem for Generalized Gamma Convolutions

`PaperLib.Analysis.Convolution.BellShaped.GammaConvolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Convolution/BellShaped/GammaConvolution.lean) · 4 public theorems · 1 definitions · 1,418 lines

Pure-proof under standard Lean axioms that every smooth vanishing density of a generalized gamma convolution (`IsGGC`) is bell-shaped (`PaperLib.Real.IsBellShaped`), following Kwaśnicki's quantile-factorization and variation diminution method:

1. **Quantile factorization**: for a finite gamma convolution `ν` with total shape `M > 0`, set `N = ⌈M⌉₊ - 1` and quantile rates `μ₀ ≤ … ≤ μ_{N-1}`. The ratio `(∏ (1 + s / λⱼ)^(-αⱼ)) · (∏ (1 + s / μₖ))` is Stieltjes with zero constant and drift terms and no atom at `0`, factoring `ν` into `N` exponential laws and a completely monotone density.
2. **Gaussian mollification & limits**: truncating `σ` to `[1/(k+1), k+1]`, applying `PaperLib.Real.signChanges_iteratedDeriv_gaussHalfConv_le` and `N`-fold `PaperLib.Real.signChanges_iteratedDeriv_expConv_le`, and passing to weak and `ε ↓ 0` mollifier limits proves `PaperLib.Real.IsBellShaped f`.

**Main results**

- `PaperLib.ProbabilityTheory.IsFiniteGammaConv.signChanges_iteratedDeriv_gaussConv_le`: sign-change bound for Gaussian mollifications of finite gamma convolutions.
- `PaperLib.ProbabilityTheory.IsGGC.isBellShaped_of_withDensity`, `PaperLib.ProbabilityTheory.IsGGC.isBellShaped_of_const_mul_withDensity`: Kwaśnicki's bell-shape theorem for smooth vanishing densities of generalized gamma convolutions.
- `PaperLib.ProbabilityTheory.signChanges_iteratedDeriv_gaussConv_expMeasure_one_le`: concrete witness.

**Literature-linked results**

- *theorem, close match* — Proves the bell-shape property for generalized gamma convolutions via exponential-factor approximation and Gaussian mollification. (4 declarations; Bondesson 1992; Schoenberg 1951; Brenti 1989)

**Sources**: [Magnus, Oberhettinger & Soni 1966](https://doi.org/10.1007/978-3-662-11761-3), *Formulas and Theorems for the Special Functions of Mathematical Physics*; [DeVore & Lorentz 1993](https://doi.org/10.1007/978-3-662-02888-9), *Constructive Approximation*; [Bondesson 1992](https://doi.org/10.1007/978-1-4612-2948-3), *Generalized Gamma Convolutions and Related Classes of Distributions and Densities*; [Schoenberg 1951](https://doi.org/10.1007/bf02790092), *On Polya frequency functions*; [Brenti 1989](https://doi.org/10.1090/memo/0413), *Unimodal, log-concave and Pólya frequency sequences in combinatorics*


### Boundary-to-Global Hölder Regularity via Radial Mollification

`PaperLib.Analysis.Convolution.BoundaryHolder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Convolution/BoundaryHolder.lean) · 48 public theorems · 3 definitions · 1,034 lines

Flags: 1 formalization caveat

Interior $\delta$-shrunk subdomains, closed-ball supremum translations, and near-boundary $(\kappa, \alpha)$-Hölder continuity (`Metric`), culminating in the Guedj–Kołodziej–Zeriahi boundary-to-global $C^\alpha(\overline{\Omega})$ equivalence via radial convolution mollification (`MeasureTheory`).

**Main declarations**

- `Metric.shrunkDomain`, `Metric.ballSupTranslate`, `Metric.HasBoundaryHolderOnWith`, `IsOpen.shrunkDomain`, `Metric.closedBall_subset_of_mem_shrunkDomain`, `Metric.infDist_compl_eq_infDist_frontier`, `Metric.ballSupTranslate_sub_le_of_holderOnWith`, `Metric.hasBoundaryHolderOnWith_iff_forall_ball_le`, `Metric.hasBoundaryHolderOnWith_iff_sSup_le`, `HolderOnWith.closure_of_hasBoundaryHolderOnWith`.
- `MeasureTheory.exists_holderOnWith_closure_of_radialMollification_sub_le`, `MeasureTheory.holderOnWith_closure_tfae_of_hasBoundaryHolderOnWith`, `MeasureTheory.norm_sq_lt_radialMollification_normalizedRadialBump`, `MeasureTheory.exists_strict_submean_boundaryHolder_witness`, `Metric.not_hasBoundaryHolderOnWith_indicator_ball`, `Metric.hasBoundaryHolderOnWith_indicator_ball_iff`.

**Sources**: [Evans & Gariepy 2015](https://doi.org/10.1201/b18333), *Measure Theory and Fine Properties of Functions, Revised Edition*; [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Harrington 2008](https://doi.org/10.4310/mrl.2008.v15.n3.a8), *The Order of Plurisubharmonicity on Pseudoconvex Domains with Lipschitz Boundaries*; [McShane 1934](https://doi.org/10.1090/s0002-9904-1934-05978-0), *Extension of range of functions*; [Friedrichs 1944](https://doi.org/10.1090/s0002-9947-1944-0009701-0), *The identity of weak and strong extensions of differential operators*


### Symmetric Chen–Mangasarian Absolute-Value Smoothing and Single-Crossing Order

`PaperLib.Analysis.Convolution.ChenMangasarian.AbsSmoothing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Convolution/ChenMangasarian/AbsSmoothing.lean) · 45 public theorems · 2 definitions · 911 lines

This module develops the symmetric Chen–Mangasarian calculus for $\phi_\rho(\mu, x)$ and single-crossing stochastic dominance order:

1. **Symmetric identities and absolute-value smoothing calculus**: half-mass and zero-mean identities, sharp `BoxProjection.IsMaxZeroSmoothingWith` constant $\kappa(\rho) / 2$, decomposition $\phi_\rho(\mu, x) = \widehat{\phi}_\rho(\mu, x) + \widehat{\phi}_\rho(\mu, -x)$, evenness, strict positivity, uniform approximation $0 \le \phi_\rho(\mu, x) - |x| \le \kappa(\rho)\mu$, derivative formula $\partial_x \phi_\rho(\mu, x) = 2\,\mathrm{sign}(x) \int_0^{|x|/\mu} \rho(s)\,\mathrm{d}s$ with range bounds `[-1, 1]` and `(-1, 1)`, $C^1$/$C^2$ regularity, second derivative formulas, gradient-consistency and kernel-concentration limits, and an FTC uniqueness characterization for even smooth functions matching the origin value and positive-half-line derivative of `cmAbsSmooth ρ μ`.
2. **Single-crossing dominance and smoothing order**: CDF dominance on $[0, \infty)$ induced by a single crossing threshold $s_0 \ge 0$ and the resulting pointwise ordering of `cmAbsSmooth` and first moments.
3. **Symmetric and dominance witnesses**: `unitTentKernel`, `wideBoxKernel`, `isSymmetricSmoothingDensity_unitTentKernel`, `isSymmetricSmoothingDensity_wideBoxKernel`, and `cmAbsSmooth_unitTentKernel_le_wideBoxKernel`.

**Main declarations**

- `MeasureTheory.cmAbsSmooth_zero`, `MeasureTheory.IsSymmetricSmoothingDensity.isMaxZeroSmoothingWith_cmPlusSmooth`, `MeasureTheory.IsSymmetricSmoothingDensity.cmAbsSmooth_eq_add`, `MeasureTheory.IsSymmetricSmoothingDensity.cmAbsSmooth_neg`, `MeasureTheory.IsSymmetricSmoothingDensity.cmAbsSmooth_sub_abs_mem_Icc`, `MeasureTheory.IsSymmetricSmoothingDensity.cmAbsSmooth_pos`, `MeasureTheory.IsSymmetricSmoothingDensity.hasDerivAt_cmAbsSmooth`, `MeasureTheory.IsSymmetricSmoothingDensity.deriv_cmAbsSmooth_eq`, `MeasureTheory.IsSymmetricSmoothingDensity.deriv_cmAbsSmooth_zero`, `MeasureTheory.IsSymmetricSmoothingDensity.abs_deriv_cmAbsSmooth_le_one`, `MeasureTheory.IsSymmetricSmoothingDensity.abs_deriv_cmAbsSmooth_lt_one`, `MeasureTheory.IsSymmetricSmoothingDensity.contDiff_one_cmAbsSmooth`, `MeasureTheory.IsSymmetricSmoothingDensity.convexOn_cmAbsSmooth`, `MeasureTheory.IsSymmetricSmoothingDensity.hasDerivAt_deriv_cmAbsSmooth`, `MeasureTheory.IsSymmetricSmoothingDensity.iteratedDeriv_two_cmAbsSmooth`, `MeasureTheory.IsSymmetricSmoothingDensity.iteratedDeriv_two_cmAbsSmooth_of_continuousOn`, `MeasureTheory.IsSymmetricSmoothingDensity.contDiff_two_cmAbsSmooth`, `MeasureTheory.IsSymmetricSmoothingDensity.tendsto_cmAbsSmooth`, `MeasureTheory.IsSymmetricSmoothingDensity.tendsto_deriv_cmAbsSmooth_of_ne_zero`, `MeasureTheory.IsSymmetricSmoothingDensity.tendsto_iteratedDeriv_two_cmAbsSmooth_of_ne_zero`, `MeasureTheory.IsSymmetricSmoothingDensity.cmAbsSmooth_eq_of_hasDerivAt`.
- `MeasureTheory.IsSymmetricSmoothingDensity.setIntegral_Icc_le_of_singleCrossing`, `MeasureTheory.IsSymmetricSmoothingDensity.cmAbsSmooth_le_of_setIntegral_Icc_le`, `MeasureTheory.IsSymmetricSmoothingDensity.cmFirstMoment_le_of_setIntegral_Icc_le`, `MeasureTheory.IsSymmetricSmoothingDensity.cmAbsSmooth_le_of_singleCrossing`, `MeasureTheory.IsSymmetricSmoothingDensity.cmFirstMoment_le_of_singleCrossing`.
- `MeasureTheory.unitTentKernel`, `MeasureTheory.wideBoxKernel`, `MeasureTheory.isSymmetricSmoothingDensity_unitTentKernel`, `MeasureTheory.isSymmetricSmoothingDensity_wideBoxKernel`, `MeasureTheory.cmAbsSmooth_unitTentKernel_le_wideBoxKernel`.

**Sources**: [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Scholtes 2012](https://doi.org/10.1007/978-1-4614-4340-7), *Introduction to Piecewise Differentiable Equations*; [Chen & Mangasarian 1996](https://doi.org/10.1007/bf00249052), *A class of smoothing functions for nonlinear and mixed complementarity problems*; [Chen & Mangasarian 1995](https://doi.org/10.1007/bf01592244), *Smoothing methods for convex inequalities and linear complementarity problems*; [Nesterov 2004](https://doi.org/10.1007/s10107-004-0552-5), *Smooth minimization of non-smooth functions*


### Chen–Mangasarian Smoothing Densities and Plus-Function Calculus

`PaperLib.Analysis.Convolution.ChenMangasarian.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Convolution/ChenMangasarian/Basic.lean) · 66 public theorems · 9 definitions · 779 lines

Flags: 1 formalization caveat

This module develops the foundational definitions and general plus-function convolution calculus for one-dimensional Chen–Mangasarian smoothing with respect to a first-moment probability density $\rho \in L^1(\mathbb{R})$ ($\rho \ge 0$, $\int \rho = 1$, $\int |x|\rho(x)\,\mathrm{d}x < \infty$):

1. **First-moment and symmetric smoothing densities**: `MeasureTheory.IsFirstMomentDensity`, `MeasureTheory.IsSymmetricSmoothingDensity`, moment invariants `cmFirstMoment`, `cmLowerMoment`, `cmPosMeanExcess`, rescaled kernels `cmRescaledKernel`, and Chen–Mangasarian smoothings `cmPlusSmooth` and `cmAbsSmooth`.
2. **General plus-function calculus**: representation via `lowerTruncLinearIntegral`, $C^1$ regularity and convexity, exact two-sided uniform error bounds $-D_2(\rho)\mu \le \widehat{\phi}_\rho(\mu, x) - \max(x, 0) \le D_1(\rho)\mu$, $C^2$ regularity for continuous densities, positivity of the first moment $\kappa(\rho) > 0$, gradient-consistency limits as $\mu \to 0^+$, and realization of `BoxProjection.IsMaxZeroSmoothing` / `BoxProjection.IsMaxZeroSmoothingWith`.
3. **Asymmetric and heavy-tailed witnesses**: strict asymmetry separation (`causalExpDensity`) and a heavy-tailed unit-integral probability density lacking a finite first moment (`paretoTwoDensity`).

**Main declarations**

- `MeasureTheory.IsFirstMomentDensity`, `MeasureTheory.IsSymmetricSmoothingDensity`, `MeasureTheory.cmFirstMoment`, `MeasureTheory.cmLowerMoment`, `MeasureTheory.cmPosMeanExcess`, `MeasureTheory.cmRescaledKernel`, `MeasureTheory.cmPlusSmooth`, `MeasureTheory.cmAbsSmooth`.
- `MeasureTheory.cmPlusSmooth_eq_lowerTruncLinearIntegral`, `MeasureTheory.cmPlusSmooth_eq_integral_max`, `MeasureTheory.cmPlusSmooth_eq_mul_integral_Iic`, `MeasureTheory.IsFirstMomentDensity.hasDerivAt_cmPlusSmooth_div`, `MeasureTheory.IsFirstMomentDensity.contDiff_one_cmPlusSmooth`, `MeasureTheory.IsFirstMomentDensity.convexOn_cmPlusSmooth`, `MeasureTheory.IsFirstMomentDensity.cmPlusSmooth_sub_max_mem_Icc`, `MeasureTheory.IsFirstMomentDensity.contDiff_two_cmPlusSmooth`, `MeasureTheory.IsFirstMomentDensity.cmFirstMoment_pos`, `MeasureTheory.IsFirstMomentDensity.isMaxZeroSmoothingWith_cmPlusSmooth`, `MeasureTheory.IsFirstMomentDensity.isMaxZeroSmoothing_cmPlusSmooth`.
- `MeasureTheory.isFirstMomentDensity_causalExpDensity`, `MeasureTheory.not_isSymmetricSmoothingDensity_causalExpDensity`, `MeasureTheory.paretoTwoDensity`, `MeasureTheory.paretoTwoDensity_integral_eq_one`, `MeasureTheory.not_isFirstMomentDensity_paretoTwoDensity`.

**Sources**: [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Scholtes 2012](https://doi.org/10.1007/978-1-4614-4340-7), *Introduction to Piecewise Differentiable Equations*; [Chen & Mangasarian 1996](https://doi.org/10.1007/bf00249052), *A class of smoothing functions for nonlinear and mixed complementarity problems*; [Chen & Mangasarian 1995](https://doi.org/10.1007/bf01592244), *Smoothing methods for convex inequalities and linear complementarity problems*; [Nesterov 2004](https://doi.org/10.1007/s10107-004-0552-5), *Smooth minimization of non-smooth functions*


### Canonical Chen–Mangasarian Smoothing Kernels and Closed-Form Convolutions

`PaperLib.Analysis.Convolution.ChenMangasarian.CanonicalKernels` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Convolution/ChenMangasarian/CanonicalKernels.lean) · 57 public theorems · 8 definitions · 1,242 lines

This module formalizes the six canonical symmetric Chen–Mangasarian smoothing densities and evaluates their first absolute moments, half-line cumulative integrals, and closed-form convolutions with $|x|$:

1. **Positivity helper**: any symmetric smoothing density that is antitone on $[0, \infty)$ is strictly positive at $0$ (`MeasureTheory.IsSymmetricSmoothingDensity.pos_at_zero_of_antitone`).
2. **Compactly supported polynomial kernels on $[-1, 1]$**: `MeasureTheory.triweightKernel`, `MeasureTheory.biweightKernel`, and `MeasureTheory.epanechnikovKernel`, with support `(-1, 1)`, closed support `[-1, 1]`, first moments $35/128$, $5/16$, $3/8$, and piecewise polynomial closed forms for $\phi_{\rho_i}(\mu, x)$.
3. **Standard Gaussian kernel**: `ProbabilityTheory.gaussianPDFReal 0 1`, with first moment $\sqrt{2/\pi}$, half-line integral $\mathrm{erf}(S/\sqrt{2})/2$, and closed form $x\,\mathrm{erf}(x/(\sqrt{2}\mu)) + \sqrt{2/\pi}\,\mu\,e^{-x^2/(2\mu^2)}$.
4. **Standard logistic kernel**: `TauCeti.Probability.logisticPDFReal 0 1`, identified with the derivative of `Real.sigmoid`, with first moment $2\log 2$, half-line integral $\frac{1}{2}\tanh(S/2) = \frac{1 - e^{-S}}{2(1 + e^{-S})}$, and softplus-sum closed form $\mu(\log(1 + e^{-x/\mu}) + \log(1 + e^{x/\mu}))$.
5. **Algebraic ($\sqrt{2}$-rescaled Student-$t_2$) kernel**: `MeasureTheory.algebraicKernel`, defined by $2 / (x^2 + 4)^{3/2}$ (a $\sqrt{2}$-rescaling of the standard Student-$t_2$ density $(x^2 + 2)^{-3/2}$), with first moment $2$, half-line integral $\frac{S}{2\sqrt{S^2 + 4}}$, and closed form $\sqrt{4\mu^2 + x^2}$.

**Main declarations**

- `MeasureTheory.IsSymmetricSmoothingDensity.pos_at_zero_of_antitone`, `MeasureTheory.triweightKernel`, `MeasureTheory.biweightKernel`, `MeasureTheory.epanechnikovKernel`, `MeasureTheory.algebraicKernel`, `MeasureTheory.gaussianPDFReal_zero_one_apply`, `MeasureTheory.continuous_gaussianPDFReal_zero_one`, `MeasureTheory.antitoneOn_gaussianPDFReal_zero_one_Ici`, `MeasureTheory.logisticPDFReal_zero_one_apply`, `MeasureTheory.logisticPDFReal_zero_one_eq_deriv_sigmoid`, `MeasureTheory.continuous_logisticPDFReal_zero_one`, `MeasureTheory.antitoneOn_logisticPDFReal_zero_one_Ici`, `MeasureTheory.isSymmetricSmoothingDensity_triweightKernel`, `MeasureTheory.isSymmetricSmoothingDensity_biweightKernel`, `MeasureTheory.isSymmetricSmoothingDensity_epanechnikovKernel`, `MeasureTheory.isSymmetricSmoothingDensity_gaussianPDFReal_zero_one`, `MeasureTheory.isSymmetricSmoothingDensity_logisticPDFReal_zero_one`, `MeasureTheory.isSymmetricSmoothingDensity_algebraicKernel`, `MeasureTheory.cmFirstMoment_triweightKernel`, `MeasureTheory.cmFirstMoment_biweightKernel`, `MeasureTheory.cmFirstMoment_epanechnikovKernel`, `MeasureTheory.cmFirstMoment_gaussianPDFReal`, `MeasureTheory.cmFirstMoment_logisticPDFReal`, `MeasureTheory.cmFirstMoment_algebraicKernel`, `MeasureTheory.two_mul_setIntegral_Icc_triweightKernel`, `MeasureTheory.two_mul_setIntegral_Icc_biweightKernel`, `MeasureTheory.two_mul_setIntegral_Icc_epanechnikovKernel`, `MeasureTheory.two_mul_setIntegral_Icc_gaussianPDFReal`, `MeasureTheory.two_mul_setIntegral_Icc_logisticPDFReal`, `MeasureTheory.two_mul_setIntegral_Icc_logisticPDFReal_eq_exp`, `MeasureTheory.two_mul_setIntegral_Icc_algebraicKernel`, `MeasureTheory.two_mul_setIntegral_Icc_algebraicKernel_eq_sqrt`, `MeasureTheory.cmAbsSmooth_triweightKernel_eq`, `MeasureTheory.cmAbsSmooth_biweightKernel_eq`, `MeasureTheory.cmAbsSmooth_epanechnikovKernel_eq`, `MeasureTheory.cmAbsSmooth_gaussianPDFReal_eq`, `MeasureTheory.cmAbsSmooth_logisticPDFReal_eq`, `MeasureTheory.cmAbsSmooth_algebraicKernel_eq`.

**Sources**: [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Scholtes 2012](https://doi.org/10.1007/978-1-4614-4340-7), *Introduction to Piecewise Differentiable Equations*; [Chen & Mangasarian 1996](https://doi.org/10.1007/bf00249052), *A class of smoothing functions for nonlinear and mixed complementarity problems*; [Chen & Mangasarian 1995](https://doi.org/10.1007/bf01592244), *Smoothing methods for convex inequalities and linear complementarity problems*


### Dominance Ordering of Canonical Chen–Mangasarian Smoothing Kernels

`PaperLib.Analysis.Convolution.ChenMangasarian.KernelDominance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Convolution/ChenMangasarian/KernelDominance.lean) · 14 public theorems · 0 definitions · 528 lines

This module proves the canonical half-line cumulative distribution dominance chain, pointwise absolute-value smoothing dominance chain, and first-moment dominance chain across the six canonical symmetric Chen–Mangasarian smoothing densities from `CanonicalKernels`:

1. **Half-line CDF dominance chain** for all $S \ge 0$: $$1 - \frac{4}{4 + S^2} \le \sqrt{1 - \frac{4}{4 + S^2}} = 2 \int_{[0, S]} \rho_6(s)\,\mathrm{d}s \le 2 \int_{[0, S]} \rho_5(s)\,\mathrm{d}s \le 2 \int_{[0, S]} \rho_4(s)\,\mathrm{d}s \le 2 \int_{[0, S]} \rho_3(s)\,\mathrm{d}s \le 2 \int_{[0, S]} \rho_2(s)\,\mathrm{d}s \le 2 \int_{[0, S]} \rho_1(s)\,\mathrm{d}s.$$
2. **Induced smoothing order** for all $\mu > 0$ and $x \in \mathbb{R}$: $$|x| \le \phi_{\rho_1}(\mu, x) \le \phi_{\rho_2}(\mu, x) \le \phi_{\rho_3}(\mu, x) \le \phi_{\rho_4}(\mu, x) \le \phi_{\rho_5}(\mu, x) \le \phi_{\rho_6}(\mu, x).$$
3. **First-moment dominance chain**: $$\kappa(\rho_1) \le \kappa(\rho_2) \le \kappa(\rho_3) \le \kappa(\rho_4) \le \kappa(\rho_5) \le \kappa(\rho_6).$$

**Main declarations**

- `MeasureTheory.one_sub_four_div_le_two_mul_setIntegral_Icc_algebraicKernel`, `MeasureTheory.two_mul_setIntegral_Icc_algebraicKernel_le_logisticPDFReal`, `MeasureTheory.two_mul_setIntegral_Icc_logisticPDFReal_le_gaussianPDFReal`, `MeasureTheory.two_mul_setIntegral_Icc_gaussianPDFReal_le_epanechnikovKernel`, `MeasureTheory.two_mul_setIntegral_Icc_epanechnikovKernel_le_biweightKernel`, `MeasureTheory.two_mul_setIntegral_Icc_biweightKernel_le_triweightKernel`, `MeasureTheory.two_mul_setIntegral_Icc_canonical_chain`.
- `MeasureTheory.cmAbsSmooth_triweightKernel_le_biweightKernel`, `MeasureTheory.cmAbsSmooth_biweightKernel_le_epanechnikovKernel`, `MeasureTheory.cmAbsSmooth_epanechnikovKernel_le_gaussianPDFReal`, `MeasureTheory.cmAbsSmooth_gaussianPDFReal_le_logisticPDFReal`, `MeasureTheory.cmAbsSmooth_logisticPDFReal_le_algebraicKernel`, `MeasureTheory.cmAbsSmooth_canonical_chain`.
- `MeasureTheory.cmFirstMoment_canonical_chain`.

**Sources**: [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Shaked & Shanthikumar 2007](https://doi.org/10.1007/978-0-387-34675-5), *Stochastic Orders*; [Chen & Mangasarian 1996](https://doi.org/10.1007/bf00249052), *A class of smoothing functions for nonlinear and mixed complementarity problems*; [Chen & Mangasarian 1995](https://doi.org/10.1007/bf01592244), *Smoothing methods for convex inequalities and linear complementarity problems*


### Higher-Order Mollifier Blowup, Symmetric Approximation, and Quadratic Commutators

`PaperLib.Analysis.Convolution.Commutator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Convolution/Commutator.lean) · 48 public theorems · 4 definitions · 1,218 lines

Higher-order iterated Fréchet derivative blowup rates for Haar-rescaled radial mollification, symmetric/even mollifier approximation errors including the $C^{1,\gamma}$ super-linear rate $O(\ell^{1 + \gamma})$, and the Conti–De Lellis–Székelyhidi quadratic commutator estimate on finite-dimensional real inner product spaces (`MeasureTheory`).

**Main declarations**

- `MeasureTheory.mollifierDerivConst`, `MeasureTheory.mollifierDerivConst_nonneg`, `MeasureTheory.mollifierDerivConst_pos`: $L^1$ norm constants $C_m(\varphi) = \int_E \|D^m \varphi(y)\|\,\mathrm{d}y$ of all orders $m \in \mathbb{N}$ and strict positivity on nontrivial spaces when $\varphi(0) \neq 0$.
- `MeasureTheory.iteratedFDeriv_convolution_rescaledMollifier_eq_integral`, `MeasureTheory.iteratedFDeriv_radialMollification_eq_integral`, `MeasureTheory.norm_iteratedFDeriv_convolution_rescaledMollifier_le`, `MeasureTheory.norm_iteratedFDeriv_radialMollification_le`, `MeasureTheory.norm_iteratedFDeriv_radialMollification_le_of_forall_abs_le`: integral representation and local/global $O(\ell^{-m})$ higher-derivative blowup bounds for mollifications.
- `MeasureTheory.integral_id_smul_rescaledMollifier_eq_zero`, `MeasureTheory.integral_clm_smul_rescaledMollifier_eq_zero`: vanishing first moment of even rescaled mollifiers.
- `MeasureTheory.norm_convolution_rescaledMollifier_sub_le_of_holderOnWith`, `MeasureTheory.norm_convolution_rescaledMollifier_sub_le_of_norm_fderiv_le`, `MeasureTheory.norm_convolution_rescaledMollifier_sub_le_of_holderOnWith_fderiv`, `MeasureTheory.norm_convolution_rescaledMollifier_sub_le_of_norm_iteratedFDeriv_two_le`, `MeasureTheory.abs_radialMollification_sub_le_of_norm_fderiv_le`, `MeasureTheory.abs_radialMollification_sub_le_of_holderOnWith_fderiv`, `MeasureTheory.abs_radialMollification_sub_le_of_norm_iteratedFDeriv_two_le`, `MeasureTheory.abs_radialMollification_sub_le_min`: $O(\ell^\beta)$, $O(\ell)$, $O(\ell^{1+\gamma})$ ($C^{1,\gamma}$), and $O(\ell^2)$ mollifier approximation bounds for even kernels.
- `MeasureTheory.convolutionCommutator`, `MeasureTheory.mollifierCommutator`, `MeasureTheory.mollifierCommutatorConst`, `MeasureTheory.convolutionCommutator_sub_const`, `MeasureTheory.mollifierCommutator_sub_const`, `MeasureTheory.contDiff_mollifierCommutator`, `MeasureTheory.hasCompactSupport_mollifierCommutator`, `MeasureTheory.norm_iteratedFDeriv_convolutionCommutator_le`, `MeasureTheory.norm_iteratedFDeriv_mollifierCommutator_le`, `MeasureTheory.mollifierCommutator_self_nonneg`, `MeasureTheory.mollifierCommutator_const_left`, `MeasureTheory.exists_mollifierCommutator_pos`: bilinear and scalar quadratic mollifier commutators, shift invariance, $O(\ell^{2-m} M_1 M_2)$ Conti–De Lellis–Székelyhidi estimates, and non-vacuity witnesses.

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Conti, De Lellis & Székelyhidi 2012](https://doi.org/10.1007/978-3-642-25361-4_5), *h-Principle and Rigidity for C 1,α Isometric Embeddings*; [De Lellis & Székelyhidi 2012](https://doi.org/10.1007/s00222-012-0429-9), *Dissipative continuous Euler flows*; [Friedrichs 1944](https://doi.org/10.1090/s0002-9947-1944-0009701-0), *The identity of weak and strong extensions of differential operators*


### Friedrichs Mollifiers and Smooth Approximation in $L^p(\mathbb{R}^d)$

`PaperLib.Analysis.Convolution.CutoffMollifier.FriedrichsMollifier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Convolution/CutoffMollifier/FriedrichsMollifier.lean) · 59 public theorems · 3 definitions · 824 lines

Standard radial Friedrichs mollifiers $\eta \in C_c^\infty(\mathbb{R}^d)$, their mass-preserving dilations $\eta_\varepsilon(x) = \varepsilon^{-d}\,\eta(x / \varepsilon)$, and the Friedrichs mollification operator $J_\varepsilon f = \eta_\varepsilon * f$ for Banach-space-valued functions on Euclidean space `EuclideanSpace ℝ (Fin d)` under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.Analysis.Convolution.stdRadialMollifier`: standard normalized radial smooth bump on $\mathbb{R}^d$, supported on the open unit ball $B(0, 1)$ with unit mass.
- `PaperLib.Analysis.Convolution.rescaledMollifier`: mass-preserving $\varepsilon$-dilation $\eta_\varepsilon(x) = \varepsilon^{-d}\eta(\varepsilon^{-1} x)$, bridged to `MeasureTheory.rescaledMollifier`.
- `PaperLib.Analysis.Convolution.friedrichsMollify`: Friedrichs mollification $J_\varepsilon f = \eta_\varepsilon * f$ for Banach-space-valued functions on $\mathbb{R}^d$.

**Main results**

- `PaperLib.Analysis.Convolution.stdRadialMollifier_nonneg`, `PaperLib.Analysis.Convolution.stdRadialMollifier_pos_of_norm_lt_one`, `PaperLib.Analysis.Convolution.support_stdRadialMollifier`, `PaperLib.Analysis.Convolution.contDiff_stdRadialMollifier`, `PaperLib.Analysis.Convolution.integral_stdRadialMollifier`, `PaperLib.Analysis.Convolution.eLpNorm_stdRadialMollifier_one`: support, $C^\infty$ regularity, orthogonal invariance, and unit $L^1$ norm of $\eta$.
- `PaperLib.Analysis.Convolution.support_rescaledMollifier`, `PaperLib.Analysis.Convolution.contDiff_rescaledMollifier`, `PaperLib.Analysis.Convolution.rescaledMollifier_comp_linearIsometryEquiv`, `PaperLib.Analysis.Convolution.integral_rescaledMollifier`, `PaperLib.Analysis.Convolution.eLpNorm_rescaledMollifier_one`: exact $B(0, \varepsilon)$ support, smoothness, radial symmetry, and unit $L^1$ norm of $\eta_\varepsilon$.
- `PaperLib.Analysis.Convolution.contDiff_friedrichsMollify`, `PaperLib.Analysis.Convolution.hasFDerivAt_friedrichsMollify`, `PaperLib.Analysis.Convolution.iteratedFDeriv_friedrichsMollify_eq`, `PaperLib.Analysis.Convolution.fderiv_friedrichsMollify_eq_friedrichsMollify_fderiv`: $C^\infty$ smoothing, derivatives under the mollifier, and commutation with $D$ on $C^1$.
- `PaperLib.Analysis.Convolution.support_friedrichsMollify_subset`, `PaperLib.Analysis.Convolution.tsupport_friedrichsMollify_subset`, `PaperLib.Analysis.Convolution.hasCompactSupport_friedrichsMollify`, `PaperLib.Analysis.Convolution.friedrichsMollify_eq_zero_of_eq_zero_on_closedBall`, `PaperLib.Analysis.Convolution.friedrichsMollify_eq_of_eq_on_ball`: support containment and locality of $J_\varepsilon$.
- `PaperLib.Analysis.Convolution.tendsto_friedrichsMollify_of_continuousAt`, `PaperLib.Analysis.Convolution.tendstoUniformlyOn_friedrichsMollify_of_continuous`, `PaperLib.Analysis.Convolution.tendstoUniformly_friedrichsMollify_of_uniformContinuous`: pointwise, compact-uniform, and global uniform convergence as $\varepsilon \to 0^+$.
- `PaperLib.Analysis.Convolution.eLpNorm_friedrichsMollify_le`, `PaperLib.Analysis.Convolution.memLp_friedrichsMollify`, `PaperLib.Analysis.Convolution.tendsto_eLpNorm_friedrichsMollify_sub`: Young $L^p$ contraction and strong $L^p$ convergence for $1 \le p < \infty$.

**Sources**: [Evans & Gariepy 2025](https://doi.org/10.1201/9781003583004), *Measure Theory and Fine Properties of Functions*; [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; Rudin 1987, *Real and Complex Analysis*


### Heaviside Step Functions and Real Positive/Negative Part Calculus

`PaperLib.Analysis.Convolution.CutoffMollifier.HeavisidePosPart` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Convolution/CutoffMollifier/HeavisidePosPart.lean) · 83 public theorems · 5 definitions · 829 lines

Right- and left-continuous Heaviside step functions on $\mathbb{R}$, their distributional derivative identities against compactly supported $C^1$ test functions, real positive and negative part calculus (`max x 0` and `max (-x) 0`), almost-everywhere chain rule for `posPart ∘ u` with $u \in C^1(\mathbb{R})$, and integration by parts via absolute continuity on compact intervals.

**Main declarations**

- `CutoffMollifier.heavisideStep`, `CutoffMollifier.heavisideLeft`: right-continuous and left-continuous Heaviside step functions $\mathbf{1}_{[0,\infty)}$ and $\mathbf{1}_{(0,\infty)}$ with algebraic, order, measurability, one-sided continuity, and jump-discontinuity API.
- `CutoffMollifier.integral_heavisideStep_mul_deriv`, `CutoffMollifier.integral_heavisideLeft_mul_deriv`, `CutoffMollifier.integral_heavisideStep_sub_mul_deriv`: distributional derivative identities $\int_{\mathbb{R}} H(x - a)\,\varphi'(x)\,\mathrm{d}x = -\varphi(a)$ for compactly supported $C^1$ test functions $\varphi$.
- `CutoffMollifier.posPart`, `CutoffMollifier.negPart`: real positive and negative parts $x_+ = \max(x, 0)$ and $x_- = \max(-x, 0)$ with algebraic decompositions, monotonicity, $1$-Lipschitz continuity, measurability, and convexity.
- `CutoffMollifier.hasDerivAt_posPart_of_pos`, `CutoffMollifier.hasDerivAt_posPart_of_neg`, `CutoffMollifier.not_differentiableAt_posPart_zero`, `CutoffMollifier.deriv_posPart_comp_ae_eq`: pointwise differentiability away from $0$, non-differentiability at $0$, and almost-everywhere derivative of $x \mapsto (u(x))_+$ for $u \in C^1(\mathbb{R})$.
- `CutoffMollifier.integral_posPart_comp_mul_deriv`, `CutoffMollifier.integral_negPart_comp_mul_deriv`, `CutoffMollifier.integral_posPart_id_mul_deriv`: integration by parts for $(u)_+$ and $(u)_-$ against compactly supported $C^1$ test functions.
- `CutoffMollifier.unitTestBump`, `CutoffMollifier.integral_heavisideStep_mul_deriv_unitTestBump`, `CutoffMollifier.integral_posPart_id_mul_deriv_unitTestBump`, `CutoffMollifier.integral_posPart_id_mul_deriv_unitTestBump_lt_zero`: explicit smooth bump non-vacuity witnesses.

**Sources**: [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Evans & Gariepy 2015](https://doi.org/10.1201/b18333), *Measure Theory and Fine Properties of Functions, Revised Edition*; [Friedrichs 1944](https://doi.org/10.1090/s0002-9947-1944-0009701-0), *The identity of weak and strong extensions of differential operators*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*


### Smooth Radial Ball and Annular Cutoffs

`PaperLib.Analysis.Convolution.CutoffMollifier.SmoothCutoff` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Convolution/CutoffMollifier/SmoothCutoff.lean) · 72 public theorems · 5 definitions · 1,096 lines

Flags: 1 formalization caveat

This module develops smooth radial cutoff functions on real inner product spaces from the canonical smooth transition function `Real.smoothTransition`, together with uniform bounds on all iterated derivatives of the transition profile, exact inverse-width first- and second-order Fréchet derivative estimates for radial ball and annular cutoffs, and dyadic Littlewood--Paley telescoping partitions of unity.

**Main declarations**

- `CutoffMollifier.smoothTransition`: canonical `C^∞` monotone transition from `0` on `(-∞, 0]` to `1` on `[1, ∞)`, with reflection symmetry `smoothTransition (1 - x) = 1 - smoothTransition x`.
- `CutoffMollifier.smoothTransitionDerivBound`: explicit uniform supremum bound on the `k`-th iterated derivative of `smoothTransition`.
- `CutoffMollifier.ballRadialCutoff`: globally `C^∞` radial cutoff equal to `1` on `Metric.closedBall 0 R₁`, supported in `Metric.ball 0 R₂`, invariant under linear isometries and dilations, with exact `O((R₂ - R₁)⁻¹)` gradient/Fréchet derivative and `O((R₂ - R₁)⁻²)` second Fréchet derivative bounds.
- `CutoffMollifier.annularRadialCutoff`: globally `C^∞` radial annular cutoff supported in `{x | r₁ ≤ ‖x‖ ∧ ‖x‖ ≤ R₂}` and equal to `1` on `{x | r₂ ≤ ‖x‖ ∧ ‖x‖ ≤ R₁}`, with sharp first- and second-order derivative scaling bounds.
- `CutoffMollifier.dyadic_ballRadialCutoff_add_sum_annular` and `CutoffMollifier.dyadic_sum_annular_Ico_eq_one`: inhomogeneous and homogeneous dyadic Littlewood--Paley telescoping partitions of unity.

**Sources**: [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Friedrichs 1944](https://doi.org/10.1090/s0002-9947-1944-0009701-0), *The identity of weak and strong extensions of differential operators*; [Lang 1993](https://doi.org/10.1007/978-1-4612-0897-6), *Real and Functional Analysis*


### Exponentially Damped Geometric Convolutions and Polyak's Contractive Inequality

`PaperLib.Analysis.Convolution.DampedConvolution.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Convolution/DampedConvolution/Basic.lean) · 48 public theorems · 4 definitions · 796 lines

Flags: 1 formalization caveat

This module develops discrete exponentially damped geometric convolutions, Toeplitz regularity of the associated geometric damping kernel (Sundhar Ram–Nedić–Veeravalli Lemma 3), and Polyak's contractive recursive linear inequality (Polyak Lemma 3):

1. **Exponentially damped geometric convolutions and shifted variants** (`PaperLib.Filter.geomConv`, `PaperLib.Filter.geomConvShiftOne`, `PaperLib.Filter.geomConvShiftTwo`): basic recursive, linear, and nonnegativity APIs for `∑ l ∈ Finset.range (k + 1), τ ^ (k - l) • γ l` and its `1`- and `2`-step shifted forms.
2. **Sundhar Ram–Nedić–Veeravalli (2010) Lemma 3 (a) & (b)** (`PaperLib.Filter.geomKernel`, `PaperLib.Filter.isRegularMatrix_geomKernel`, `PaperLib.Filter.tendsto_geomConv_of_tendsto`, `PaperLib.Real.summable_geomConv_of_summable`): Toeplitz regularity of `(1 - τ) * τ ^ (n - 1 - l)` for `0 ≤ τ < 1`, vector-valued and scalar limit preservation (`γ k → l` implies `geomConv τ γ k → (1 - τ)⁻¹ • l`), shifted limit corollaries, and exact series summability and evaluation `∑' k, geomConv τ γ k = (1 - τ)⁻¹ * ∑' k, γ k` for nonnegative summable `γ`.
3. **Polyak (1987) Lemma 3** (`PaperLib.Real.tendsto_zero_of_contractive_ratio_le`, `PaperLib.Real.tendsto_zero_of_contractive_le_mul`): convergence `u k → 0` for nonnegative sequences satisfying `u (k + 1) ≤ q k * u k + ν k` with `0 ≤ q k ≤ 1` and `¬ Summable (fun k ↦ 1 - q k)`, both in ratio-guarded form (`∀ᶠ k, q k < 1` and `ν k / (1 - q k) → 0`) and in division-free multiplicative form (`ν k ≤ (1 - q k) * β k` with `β k → 0`), deduced from `ProbabilityTheory.tendsto_zero_of_contraction_perturbation`.
4. **Witnesses and sharpness counterexamples**: concrete convergent and summable geometric convolution witnesses (`τ = 1 / 2`), divergence at the critical boundary `τ = 1`, failure of Polyak's lemma when `Summable (fun k ↦ 1 - q k)`, and necessity of `∀ᶠ k in atTop, q k < 1` against Lean's totalized division `x / 0 = 0`.

**Main definitions**

- `PaperLib.Filter.geomConv`, `PaperLib.Filter.geomConvShiftOne`, `PaperLib.Filter.geomConvShiftTwo`: discrete exponentially damped geometric convolution and its `1`- and `2`-step shifted versions.
- `PaperLib.Filter.geomKernel`: the geometric damping kernel `(1 - τ) * τ ^ (n - 1 - l)`.

**Main results**

- `PaperLib.Filter.isRegularMatrix_geomKernel`, `PaperLib.Filter.tendsto_geomConv_of_tendsto`, `PaperLib.Filter.tendsto_geomConv_zero_of_tendsto_zero`, `PaperLib.Filter.tendsto_geomConvShiftOne_of_tendsto`, `PaperLib.Filter.tendsto_geomConvShiftTwo_of_tendsto`, `PaperLib.Real.tendsto_geomConv_of_tendsto`: Toeplitz regularity and limit preservation for geometric convolutions and shifts.
- `PaperLib.Real.summable_geomConv_of_summable`, `PaperLib.Real.summable_geomConvShiftOne_of_summable`, `PaperLib.Real.summable_geomConvShiftTwo_of_summable`: summability and exact series formula for nonnegative summable inputs.
- `PaperLib.Real.tendsto_zero_of_contractive_ratio_le`, `PaperLib.Real.tendsto_zero_of_contractive_le_mul`: ratio-guarded and division-free multiplicative forms of Polyak's contractive recursive inequality.
- `PaperLib.Filter.tendsto_geomConv_half_const_one`, `PaperLib.Real.summable_geomConv_half_inv_three_pow`, `PaperLib.Filter.exists_not_tendsto_geomConv_one`, `PaperLib.Real.exists_summable_contractive_not_tendsto_zero`, `PaperLib.Real.exists_contractive_div_zero_not_tendsto_zero`: active witnesses and sharpness counterexamples.

**Sources**: [Pedregal 2004](https://doi.org/10.1007/b97412), *Introduction to Optimization*; [Zeidler 1986](https://doi.org/10.1007/978-1-4612-4838-5), *Nonlinear Functional Analysis and its Applications*; [Sundhar Ram, Nedić & Veeravalli 2010](https://doi.org/10.1007/s10957-010-9737-7), *Distributed Stochastic Subgradient Projection Algorithms for Convex Optimization*; [Nedic, Olshevsky, Ozdaglar & Tsitsiklis 2008](https://doi.org/10.1109/cdc.2008.4738860), *Distributed subgradient methods and quantization effects*


### Matrix Convolution Frames, Dual Frames, and Riesz Bases on $\ell^2(\Lambda)^N$

`PaperLib.Analysis.Convolution.DiscreteConvolution.MatrixFrame` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Convolution/DiscreteConvolution/MatrixFrame.lean) · 36 public theorems · 13 definitions · 1,429 lines

This file establishes the frame-theoretic characterization of matrix discrete convolution systems on $\ell^2(\Lambda)^N$: Bessel families, Hilbert frames, dual frames via left-inverse transfer matrices and the algebraic Moore–Penrose pseudo-inverse, infinity of dual frames in the strictly rectangular case $M > N$, and square Riesz bases with unique biorthogonal duals when $M = N$.

**Main declarations**

- `PaperLib.DiscreteConvolution.seqProdEquivLpProd`: canonical Hilbert-space flattening `SeqProd κ ι ≃ₗᵢ[ℂ] lp (fun _ : κ × ι ↦ ℂ) 2`.
- `PaperLib.DiscreteConvolution.convRowFamily`, `PaperLib.DiscreteConvolution.convColFamily`, `PaperLib.DiscreteConvolution.convColFamily_eq_convRowFamily_matrixAdjoint`, `PaperLib.DiscreteConvolution.inner_convRowFamily_eq_matrixConvApply`: convolution-generated families.
- `PaperLib.DiscreteConvolution.isBesselFamily_convRowFamily`, `PaperLib.DiscreteConvolution.analysisCLM_convRowFamily`, `PaperLib.DiscreteConvolution.isBesselFamily_convRowFamily_iff`: Bessel characterization.
- `PaperLib.DiscreteConvolution.isHilbertFrame_convRowFamily`, `PaperLib.DiscreteConvolution.isHilbertFrame_convRowFamily_iff`, `PaperLib.DiscreteConvolution.isHilbertFrame_convRowFamily_of_isEmpty`: Hilbert frame characterization.
- `PaperLib.DiscreteConvolution.comp_matrixConvCLM_eq_id_iff`, `PaperLib.DiscreteConvolution.hasSum_convRowFamily_smul_convColFamily_iff`, `PaperLib.DiscreteConvolution.dual_frames_of_comp_matrixConvCLM_eq_id`, `PaperLib.DiscreteConvolution.kernelOfTransfer`, `PaperLib.DiscreteConvolution.moorePenroseKernel`, `PaperLib.DiscreteConvolution.leftInverseKernelOfParam`, `PaperLib.DiscreteConvolution.infinite_dual_frames_of_card_lt`: dual frames and Moore–Penrose inverse.
- `PaperLib.DiscreteConvolution.isRieszBasis_convRowFamily`, `PaperLib.DiscreteConvolution.isRieszBasis_convRowFamily_iff`, `PaperLib.DiscreteConvolution.isRieszBasis_convRowFamily_of_isEmpty`, `PaperLib.DiscreteConvolution.convColFamily_moorePenroseKernel_eq_dualFamily`: square Riesz basis and unique dual characterization.

**Literature-linked results**

- *theorem, close match* — Proved results on lattice convolution operators, shift-invariant matrix frames, Wiener-type invertibility, and symplectic Fourier series in PaperLib.DiscreteConvolution.MatrixFrame (Matrix Convolution Frames, Dual Frames, and Riesz Bases on). (15 declarations; Ron & Shen 1997; Bownik 2000; Rieffel 1988)
- *theorem, close match* — Proved results on lattice convolution operators, shift-invariant matrix frames, Wiener-type invertibility, and symplectic Fourier series in PaperLib.DiscreteConvolution.MatrixFrame (Matrix Convolution Frames, Dual Frames, and Riesz Bases on). (15 declarations; Ron & Shen 1997; Bownik 2000; Rieffel 1988)
- *theorem, close match* — Proved results on lattice convolution operators, shift-invariant matrix frames, Wiener-type invertibility, and symplectic Fourier series in PaperLib.DiscreteConvolution.MatrixFrame (Matrix Convolution Frames, Dual Frames, and Riesz Bases on). (6 declarations; Ron & Shen 1997; Bownik 2000; Rieffel 1988)

**Sources**: [Gröchenig 2001](https://doi.org/10.1007/978-1-4612-0003-1), *Foundations of Time-Frequency Analysis*; [Folland 2015](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*; [Ron & Shen 1997](https://doi.org/10.1006/jfan.1996.3079), *Affine Systems in L^2(R^d): The Analysis of the Analysis Operator*; [Bownik 2000](https://doi.org/10.1006/jfan.2000.3635), *The Structure of Shift-Invariant Subspaces of L^2(R^n)*; [Rieffel 1988](https://doi.org/10.4153/cjm-1988-012-9), *Projective Modules over Higher-Dimensional Non-Commutative Tori*


### Invertibility of Matrix Discrete Convolution Operators on $\ell^2(\Lambda)^N$

`PaperLib.Analysis.Convolution.DiscreteConvolution.MatrixInvertibility` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Convolution/DiscreteConvolution/MatrixInvertibility.lean) · 9 public theorems · 4 definitions · 676 lines

This file establishes closed-range injectivity, Gram unit equivalence, and square/rectangular invertibility characterizations for bounded matrix discrete convolution operators on $\ell^2(\Lambda)^N$, together with concrete examples on `stdLattice2` / `sympRot2`.

**Main declarations**

- `PaperLib.DiscreteConvolution.norm_matrixConvCLM_sq_ge`: lower frame bound in terms of `alphaBound`.
- `PaperLib.DiscreteConvolution.injective_and_isClosed_range_matrixConvCLM_iff_alphaBound_pos`, `PaperLib.DiscreteConvolution.isUnit_adjoint_comp_matrixConvCLM_iff`, `PaperLib.DiscreteConvolution.injective_and_isClosed_range_matrixConvCLM_tfae`, `PaperLib.DiscreteConvolution.injective_and_isClosed_range_matrixConvCLM_iff`: closed-range injectivity, Gram unit, `alphaBound > 0`, and `detGramBound > 0` equivalences.
- `PaperLib.DiscreteConvolution.bijective_matrixConvCLM_iff`, `PaperLib.DiscreteConvolution.bijective_matrixConvCLM_fin_iff`: square and rectangular bijectivity characterizations via `absDetBound > 0`.

**Literature-linked results**

- *theorem, close match* — Proved results on lattice convolution operators, shift-invariant matrix frames, Wiener-type invertibility, and symplectic Fourier series in PaperLib.DiscreteConvolution.MatrixInvertibility (Invertibility of Matrix Discrete Convolution Operators on). (9 declarations; Ron & Shen 1997; Bownik 2000; Rieffel 1988)

**Sources**: [Gröchenig 2001](https://doi.org/10.1007/978-1-4612-0003-1), *Foundations of Time-Frequency Analysis*; [Folland 2015](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*; [Ron & Shen 1997](https://doi.org/10.1006/jfan.1996.3079), *Affine Systems in L^2(R^d): The Analysis of the Analysis Operator*; [Bownik 2000](https://doi.org/10.1006/jfan.2000.3635), *The Structure of Shift-Invariant Subspaces of L^2(R^n)*; [Rieffel 1988](https://doi.org/10.4153/cjm-1988-012-9), *Projective Modules over Higher-Dimensional Non-Commutative Tori*


### Matrix Discrete Convolution Operators on $\ell^2(\Lambda)^N$

`PaperLib.Analysis.Convolution.DiscreteConvolution.MatrixOperator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Convolution/DiscreteConvolution/MatrixOperator.lean) · 51 public theorems · 15 definitions · 1,368 lines

This file develops the matrix discrete convolution operator theory on $\ell^2(\Lambda)^N$ associated with a full lattice $\Lambda$ in a finite-dimensional real inner product space $E$ equipped with a skew-adjoint linear isometry $J$.

**Main declarations**

- `PaperLib.DiscreteConvolution.SeqProd`, `PaperLib.DiscreteConvolution.seqProdTranslate`: product Hilbert space $\ell^2(\iota)^\kappa$ and coordinatewise lattice translation.
- `PaperLib.DiscreteConvolution.matrixConvApply`, `PaperLib.DiscreteConvolution.matrixRowConj`, `PaperLib.DiscreteConvolution.matrixAdjoint`: matrix discrete convolution and formal adjoint kernel.
- `PaperLib.DiscreteConvolution.transferMatrix`, `PaperLib.DiscreteConvolution.maxGramEig`, `PaperLib.DiscreteConvolution.minGramEig`: matrix transfer symbol and Gram spectral extrema.
- `PaperLib.DiscreteConvolution.betaBound`, `PaperLib.DiscreteConvolution.alphaBound`, `PaperLib.DiscreteConvolution.detGramBound`, `PaperLib.DiscreteConvolution.absDetBound`, `PaperLib.DiscreteConvolution.absDetSup`: essential spectral and determinant bounds on the dual torus.
- `PaperLib.DiscreteConvolution.memℓp_matrixConvApply_iff_memLp_top`, `PaperLib.DiscreteConvolution.matrixConvCLM`, `PaperLib.DiscreteConvolution.norm_matrixConvCLM_sq_eq`, `PaperLib.DiscreteConvolution.adjoint_matrixConvCLM`: boundedness, operator norm equality, and adjointness of matrix discrete convolution operators.

**Literature-linked results**

- *theorem, close match* — Proved results on lattice convolution operators, shift-invariant matrix frames, Wiener-type invertibility, and symplectic Fourier series in PaperLib.DiscreteConvolution.MatrixOperator (Matrix Discrete Convolution Operators on). (15 declarations; Ron & Shen 1997; Bownik 2000; Rieffel 1988)
- *theorem, close match* — Proved results on lattice convolution operators, shift-invariant matrix frames, Wiener-type invertibility, and symplectic Fourier series in PaperLib.DiscreteConvolution.MatrixOperator (Matrix Discrete Convolution Operators on). (15 declarations; Ron & Shen 1997; Bownik 2000; Rieffel 1988)
- *theorem, close match* — Proved results on lattice convolution operators, shift-invariant matrix frames, Wiener-type invertibility, and symplectic Fourier series in PaperLib.DiscreteConvolution.MatrixOperator (Matrix Discrete Convolution Operators on). (15 declarations; Ron & Shen 1997; Bownik 2000; Rieffel 1988)
- *theorem, close match* — Proved results on lattice convolution operators, shift-invariant matrix frames, Wiener-type invertibility, and symplectic Fourier series in PaperLib.DiscreteConvolution.MatrixOperator (Matrix Discrete Convolution Operators on). (6 declarations; Ron & Shen 1997; Bownik 2000; Rieffel 1988)

**Sources**: [Gröchenig 2001](https://doi.org/10.1007/978-1-4612-0003-1), *Foundations of Time-Frequency Analysis*; [Folland 2015](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*; [Ron & Shen 1997](https://doi.org/10.1006/jfan.1996.3079), *Affine Systems in L^2(R^d): The Analysis of the Analysis Operator*; [Bownik 2000](https://doi.org/10.1006/jfan.2000.3635), *The Structure of Shift-Invariant Subspaces of L^2(R^n)*; [Rieffel 1988](https://doi.org/10.4153/cjm-1988-012-9), *Projective Modules over Higher-Dimensional Non-Commutative Tori*


### Symplectic Fourier Series and Discrete Convolution on $\ell^2(\Lambda)$

`PaperLib.Analysis.Convolution.DiscreteConvolution.SymplecticSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Convolution/DiscreteConvolution/SymplecticSeries.lean) · 46 public theorems · 12 definitions · 1,251 lines

Flags: 1 formalization caveat

Let `E` be a finite-dimensional real inner product space, `J : E ≃ₗᵢ[ℝ] E` a skew-adjoint isometry (`∀ x y, ⟪J x, y⟫_ℝ = -⟪x, J y⟫_ℝ`), and `Λ : Submodule ℤ E` a full lattice. This file constructs the symplectic annihilator lattice `annihilatorLattice Λ J`, the compact dual torus `LatticeDualTorus Λ J` equipped with its canonical Haar probability measure `dualTorusMeasure Λ J`, the unitary symplectic Fourier series `sympFourierSeries Λ J hJ`, and the discrete convolution theory on $\ell^2(\Lambda)$.

**Main declarations**

- `PaperLib.DiscreteConvolution.annihilatorLattice`: symplectic annihilator lattice `Λ^∘`.
- `PaperLib.DiscreteConvolution.LatticeDualTorus`: compact dual torus `E ⧸ Λ^∘`.
- `PaperLib.DiscreteConvolution.dualTorusMeasure`: canonical Haar probability measure on `LatticeDualTorus`.
- `PaperLib.DiscreteConvolution.measurePreserving_quotientMk_fundamentalDomainMeasure`: measure preservation from any fundamental domain of `Λ^∘` to `LatticeDualTorus Λ J`.
- `PaperLib.DiscreteConvolution.latticeDualChar`, `PaperLib.DiscreteConvolution.latticeDualCharBasis`: symplectic characters and orthonormal Hilbert basis of `L²(dualTorusMeasure Λ J)`.
- `PaperLib.DiscreteConvolution.sympFourierSeries`: unitary symplectic Fourier series `ℓ²(Λ) ≃ₗᵢ[ℂ] L²(dualTorusMeasure Λ J)`.
- `PaperLib.DiscreteConvolution.ae_eq_zero_of_forall_integral_mul_latticeDualChar_eq_zero`: `L¹` uniqueness for symplectic Fourier coefficients.
- `PaperLib.DiscreteConvolution.seqTranslate`, `PaperLib.DiscreteConvolution.seqStar`, `PaperLib.DiscreteConvolution.seqConvPointwise`: translation, involution, and discrete convolution on `ℓ²(ι)`.
- `PaperLib.DiscreteConvolution.sympFourierSeries_seqConv_of_memℓp`, `PaperLib.DiscreteConvolution.memℓp_seqConv_of_memLp_mul`, `PaperLib.DiscreteConvolution.memℓp_seqConv_of_memLp_top`: Fourier convolution multiplicativity.
- `PaperLib.DiscreteConvolution.sympRot2`, `PaperLib.DiscreteConvolution.stdLattice2`, `PaperLib.DiscreteConvolution.covolume_annihilatorLattice_stdLattice2`: standard 2D symplectic lattice example on `EuclideanSpace ℝ (Fin 2)`.

**Literature-linked results**

- *theorem, close match* — Proved results on lattice convolution operators, shift-invariant matrix frames, Wiener-type invertibility, and symplectic Fourier series in PaperLib.DiscreteConvolution.SymplecticSeries (Symplectic Fourier Series and Discrete Convolution on). (15 declarations; Ron & Shen 1997; Bownik 2000; Rieffel 1988)
- *theorem, close match* — Proved results on lattice convolution operators, shift-invariant matrix frames, Wiener-type invertibility, and symplectic Fourier series in PaperLib.DiscreteConvolution.SymplecticSeries (Symplectic Fourier Series and Discrete Convolution on). (15 declarations; Ron & Shen 1997; Bownik 2000; Rieffel 1988)
- *theorem, close match* — Proved results on lattice convolution operators, shift-invariant matrix frames, Wiener-type invertibility, and symplectic Fourier series in PaperLib.DiscreteConvolution.SymplecticSeries (Symplectic Fourier Series and Discrete Convolution on). (15 declarations; Ron & Shen 1997; Bownik 2000; Rieffel 1988)
- *theorem, close match* — Proved results on lattice convolution operators, shift-invariant matrix frames, Wiener-type invertibility, and symplectic Fourier series in PaperLib.DiscreteConvolution.SymplecticSeries (Symplectic Fourier Series and Discrete Convolution on). (1 declaration; Ron & Shen 1997; Bownik 2000; Rieffel 1988)

**Sources**: [Gröchenig 2001](https://doi.org/10.1007/978-1-4612-0003-1), *Foundations of Time-Frequency Analysis*; [Folland 2015](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*; [Ron & Shen 1997](https://doi.org/10.1006/jfan.1996.3079), *Affine Systems in L^2(R^d): The Analysis of the Analysis Operator*; [Bownik 2000](https://doi.org/10.1006/jfan.2000.3635), *The Structure of Shift-Invariant Subspaces of L^2(R^n)*; [Rieffel 1988](https://doi.org/10.4153/cjm-1988-012-9), *Projective Modules over Higher-Dimensional Non-Commutative Tori*


### Spatial Domain Convolution Operators and Schur `L²` Self-Adjointness

`PaperLib.Analysis.Convolution.DomainCompactness.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Convolution/DomainCompactness/Basic.lean) · 23 public theorems · 4 definitions · 360 lines

This module establishes the foundations of spatial domain convolution operators $(K_\Omega v)(x) = \int_\Omega k(x - y)\,v(y)\,\mathrm{d}\mu_E(y)$ on subsets $\Omega \subseteq E$ of a finite-dimensional real inner product space $E$ with canonical Haar measure $\mu_E$: the essential-supremum kernel slice condition `MeasureTheory.HasBoundedKernelSlice`, $L^\infty(\Omega)$ preservation, and the self-adjoint Schur $L^2(\Omega) \to L^2(\Omega)$ operator `MeasureTheory.domainConvL2CLM`.

**Main declarations**

- `MeasureTheory.domainConv`, `MeasureTheory.domainConv_def`, `MeasureTheory.domainConv_apply`, `MeasureTheory.domainConv_eq_convolution`: spatial domain convolution and identification with `MeasureTheory.convolution` against `volume.restrict Ω`.
- `MeasureTheory.HasBoundedKernelSlice`, `MeasureTheory.hasBoundedKernelSlice_iff`, `MeasureTheory.HasBoundedKernelSlice.sliceBound`, `MeasureTheory.hasBoundedKernelSlice_of_integrableOn_sub`, `MeasureTheory.Integrable.hasBoundedKernelSlice`: essential-supremum slice condition and sufficient $L^1(\Omega - \Omega)$ / $L^1(E)$ criteria.
- `MeasureTheory.eLpNorm_top_domainConv_le`, `MeasureTheory.memLp_top_domainConv`: $L^\infty(\Omega)$ norm bound and preservation.
- `MeasureTheory.domainConvL2CLM`, `MeasureTheory.domainConvL2CLM_def`, `MeasureTheory.coeFn_domainConvL2CLM`, `MeasureTheory.norm_domainConvL2CLM_le`, `MeasureTheory.isSelfAdjoint_domainConvL2CLM`, `MeasureTheory.inner_domainConvL2CLM_eq`: Schur $L^2(\Omega)$ operator, norm bound, self-adjointness, and symmetry.

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Lieb & Loss 2001](https://doi.org/10.1090/gsm/014), *Analysis*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Lang 1993](https://doi.org/10.1007/978-1-4612-0897-6), *Real and Functional Analysis*


### Compactness of Spatial Domain Convolution Operators and Finite-Rank Projector Splitting

`PaperLib.Analysis.Convolution.DomainCompactness.Compactness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Convolution/DomainCompactness/Compactness.lean) · 10 public theorems · 2 definitions · 522 lines

This module establishes compactness of spatial domain convolution operators on bounded open and bounded measurable subsets $\Omega \subseteq E$ of a finite-dimensional real inner product space $E$: continuity on $\overline{\Omega}$ and Arzelà--Ascoli compactness of $\mathcal{K}_{\Omega, \infty} \colon L^\infty(\Omega) \to C(\overline{\Omega}, \mathbb{R})$ via $L^1(E)$ translation continuity, norm-limit $L^2(\Omega) \to L^2(\Omega)$ compactness of `MeasureTheory.domainConvL2CLM`, open-box specializations using `MeasureTheory.HasBoundedKernelSlice` (and `Function.Even` in $L^2$), and finite-rank orthogonal projector norm-square splitting for compact Hilbert-space operators.

**Main declarations**

- `MeasureTheory.continuousOn_closure_domainConv`, `MeasureTheory.domainConvTopLinearMap`, `MeasureTheory.domainConvTopLinearMap_apply`, `MeasureTheory.norm_domainConvTopLinearMap_le`, `MeasureTheory.domainConvTopCLM`, `MeasureTheory.domainConvTopCLM_def`, `MeasureTheory.domainConvTopCLM_apply`: continuous linear operator $L^\infty(\Omega) \to C(\overline{\Omega}, \mathbb{R})$ and uniform norm bound.
- `MeasureTheory.isCompactOperator_domainConvTopCLM`, `MeasureTheory.isCompactOperator_domainConvL2CLM`: compactness on $L^\infty(\Omega) \to C(\overline{\Omega}, \mathbb{R})$ and $L^2(\Omega) \to L^2(\Omega)$.
- `MeasureTheory.isCompactOperator_domainConvTopCLM_euclideanOpenBox`, `MeasureTheory.isCompactOperator_domainConvL2CLM_euclideanOpenBox`: open-box compactness specializations.
- `IsCompactOperator.exists_finiteDimensional_norm_sq_le_add_starProjection`: finite-rank orthogonal projector norm-square splitting for compact Hilbert-space operators.

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Lieb & Loss 2001](https://doi.org/10.1090/gsm/014), *Analysis*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Lang 1993](https://doi.org/10.1007/978-1-4612-0897-6), *Real and Functional Analysis*


### Concrete Convolution Kernels, Sharpness Thresholds, and Non-Vacuity Witnesses

`PaperLib.Analysis.Convolution.DomainCompactness.Kernels` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Convolution/DomainCompactness/Kernels.lean) · 23 public theorems · 2 definitions · 330 lines

Flags: 1 formalization caveat

This module specializes the spatial domain convolution and compactness theory to two canonical families of radial kernels on finite-dimensional real inner product spaces $E$—the smooth isotropic Gaussian kernel `MeasureTheory.gaussianKernel` and the weakly singular Riesz power kernel `MeasureTheory.weakSingularPowerKernel`—together with the $L^2(\Omega)$ finite-rank projector splitting corollary, sharp $s < \dim_{\mathbb{R}} E$ local integrability threshold, and nontrivial positive and negative slice-condition witnesses.

**Main declarations**

- `MeasureTheory.gaussianKernel`, `MeasureTheory.gaussianKernel_def`, `MeasureTheory.gaussianKernel_apply`, `MeasureTheory.even_gaussianKernel`, `MeasureTheory.integrable_gaussianKernel`, `MeasureTheory.hasBoundedKernelSlice_gaussianKernel`, `MeasureTheory.isSelfAdjoint_domainConvL2CLM_gaussianKernel`, `MeasureTheory.isCompactOperator_domainConvL2CLM_gaussianKernel`, `MeasureTheory.isCompactOperator_domainConvTopCLM_gaussianKernel`: Gaussian kernel definition, integrability, self-adjointness, and compactness.
- `MeasureTheory.weakSingularPowerKernel`, `MeasureTheory.weakSingularPowerKernel_def`, `MeasureTheory.weakSingularPowerKernel_apply`, `MeasureTheory.even_weakSingularPowerKernel`, `MeasureTheory.integrableOn_ball_weakSingularPowerKernel`, `MeasureTheory.integrableOn_ball_weakSingularPowerKernel_iff`, `MeasureTheory.integrableOn_of_isBounded_weakSingularPowerKernel`, `MeasureTheory.hasBoundedKernelSlice_weakSingularPowerKernel`, `MeasureTheory.isSelfAdjoint_domainConvL2CLM_weakSingularPowerKernel`, `MeasureTheory.isCompactOperator_domainConvL2CLM_weakSingularPowerKernel`, `MeasureTheory.isCompactOperator_domainConvTopCLM_weakSingularPowerKernel`: weakly singular Riesz power kernel definition, sharp $s < \dim_{\mathbb{R}} E$ integrability threshold, self-adjointness, and compactness.
- `MeasureTheory.exists_finiteDimensional_norm_sq_domainConvL2CLM_le`: finite-rank projector norm-square splitting for `MeasureTheory.domainConvL2CLM`.
- `MeasureTheory.hasBoundedKernelSlice_const_of_measure_lt_top`, `MeasureTheory.not_hasBoundedKernelSlice_const_univ`, `MeasureTheory.exists_not_hasBoundedKernelSlice`, `MeasureTheory.exists_hasBoundedKernelSlice_and_domainConvL2CLM_ne_zero`: constant-kernel criteria and nontrivial negative and positive witnesses.

**Sources**: [Stein 1971](https://doi.org/10.1515/9781400883882), *Singular Integrals and Differentiability Properties of Functions*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Beckenbach & Bellman 1961](https://doi.org/10.1007/978-3-642-64971-4), *Inequalities*


### Euclidean Open Boxes, Difference Sets, and Automatic `2^d k₁` `L¹` Integrability

`PaperLib.Analysis.Convolution.DomainCompactness.OpenBox` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Convolution/DomainCompactness/OpenBox.lean) · 9 public theorems · 1 definitions · 322 lines

This module develops axis-aligned open Euclidean boxes $\Omega = \prod_{i=1}^d (a_i, b_i) \subseteq \mathbb{R}^d$, their difference sets $\Omega - \Omega$, the automatic upgrade from the essential-supremum slice bound `MeasureTheory.HasBoundedKernelSlice` to $k \in L^1(\Omega - \Omega)$ with sharp orthant constant $\int_{\Omega - \Omega} |k(z)|\,\mathrm{d}z \le 2^d k_1$, and the open-set closure identity $\overline{\Omega} - \Omega = \Omega - \Omega$.

**Main declarations**

- `MeasureTheory.euclideanOpenBox`, `MeasureTheory.euclideanOpenBox_def`, `MeasureTheory.mem_euclideanOpenBox`: axis-aligned open Euclidean boxes and membership API.
- `MeasureTheory.isOpen_euclideanOpenBox`, `MeasureTheory.isBounded_euclideanOpenBox`, `MeasureTheory.nonempty_euclideanOpenBox`, `MeasureTheory.euclideanOpenBox_sub_self_eq`: topological, boundedness, nonemptiness, and exact difference-set properties.
- `MeasureTheory.integrableOn_sub_of_hasBoundedKernelSlice_euclideanOpenBox`, `MeasureTheory.setIntegral_abs_sub_le_two_pow_of_hasBoundedKernelSlice`: automatic $2^d k_1$ $L^1(\Omega - \Omega)$ upgrade on nonempty open boxes.
- `MeasureTheory.closure_sub_self_eq`: open-set closure-difference identity $\overline{\Omega} - \Omega = \Omega - \Omega$ in a seminormed additive commutative group.

**Sources**: [Leoni 2017](https://doi.org/10.1090/gsm/181), *A First Course in Sobolev Spaces*; [Evans & Gariepy 2015](https://doi.org/10.1201/b18333), *Measure Theory and Fine Properties of Functions, Revised Edition*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Lang 1993](https://doi.org/10.1007/978-1-4612-0897-6), *Real and Functional Analysis*


### Young's Convolution Inequality on Finite Abelian Groups

`PaperLib.Analysis.Convolution.FiniteGroupYoung` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Convolution/FiniteGroupYoung.lean) · 25 public theorems · 4 definitions · 678 lines

Flags: 1 formalization caveat

This module develops discrete group convolution, reflection, finite $\ell^p$ norm inequalities, and Young's convolution inequality on a finite additive abelian group $G$:

1. **Discrete group convolution and reflection** (`MeasureTheory.discreteGroupConv`, `MeasureTheory.reflectVec`): defines $(x \star y)(k) = \sum_{i \in G} x(i)\,y(k - i)$ and $\tilde{x}(i) = x(-i)$, and proves commutativity $x \star y = y \star x$ together with the trilinear adjoint inner product identities relating $x \star z$ and $\tilde{x} \star y$.
2. **Finite $\ell^p$ norm lemmas** (`PiLp.norm_toLp_reflectVec`, `PiLp.norm_toLp_le_of_le`, `PiLp.card_rpow_mul_norm_toLp_le_of_le`, `PiLp.norm_toLp_const_one`, `PiLp.norm_toLp_single`, `PiLp.abs_sum_mul_le_norm_toLp`): proves reflection isometry, counting-measure $\ell^p$ monotonicity $\|x\|_{\ell^q} \le \|x\|_{\ell^p}$ for $1 \le p \le q$, normalized counting-measure monotonicity $|\iota|^{-1/p}\|x\|_{\ell^p} \le |\iota|^{-1/q}\|x\|_{\ell^q}$ via H\"older's inequality, exact norms of constant and indicator vectors, and discrete H\"older's inequality.
3. **Young's convolution inequality on finite abelian groups** (`MeasureTheory.norm_toLp_discreteGroupConv_le`, `MeasureTheory.normalizedLpNorm_normalizedGroupConv_le`): bridges `MeasureTheory.Measure.count` on $G$ to `PiLp` norms and applies `MeasureTheory.eLpNorm_lconvolution_le` to establish $\|x \star y\|_{\ell^c} \le \|x\|_{\ell^a}\,\|y\|_{\ell^b}$ whenever $1 \le a, b, c \le \infty$ satisfy $a^{-1} + b^{-1} = 1 + c^{-1}$, as well as the normalized counting-measure corollary.

**Main declarations**

- `MeasureTheory.discreteGroupConv`, `MeasureTheory.reflectVec`, `MeasureTheory.discreteGroupConv_comm`, `MeasureTheory.sum_mul_discreteGroupConv`, `MeasureTheory.sum_mul_discreteGroupConv_reflectVec`: discrete group convolution, reflection, commutativity, and trilinear inner product identities.
- `PiLp.norm_toLp_reflectVec`, `PiLp.norm_toLp_le_of_le`, `PiLp.card_rpow_mul_norm_toLp_le_of_le`, `PiLp.norm_toLp_const_one`, `PiLp.norm_toLp_single`, `PiLp.abs_sum_mul_le_norm_toLp`: finite $\ell^p$ norm identities, H\"older's inequality, and counting / normalized counting monotonicity.
- `MeasureTheory.eLpNorm_count_eq_ofReal_norm_toLp`, `MeasureTheory.enorm_discreteGroupConv_le_lconvolution`, `MeasureTheory.eLpNorm_discreteGroupConv_count_le`, `MeasureTheory.norm_toLp_discreteGroupConv_le`: counting-measure bridge and Young's convolution inequality on finite abelian groups.
- `MeasureTheory.normalizedGroupConv`, `MeasureTheory.normalizedLpNorm`, `MeasureTheory.normalizedLpNorm_le_of_le`, `MeasureTheory.normalizedLpNorm_const_one`, `MeasureTheory.normalizedLpNorm_normalizedGroupConv_le`: normalized group convolution and uniform probability measure Young inequality.

**Sources**: [Stein & Weiss 1972](https://doi.org/10.1515/9781400883899), *Introduction to Fourier Analysis on Euclidean Spaces (PMS-32)*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Beckner 1975](https://doi.org/10.2307/1970980), *Inequalities in Fourier Analysis*; [Brascamp & Lieb 1976](https://doi.org/10.1016/0022-1236(76)90004-5), *On extensions of the Brunn-Minkowski and Prékopa-Leindler theorems, including inequalities for log concave functions, and with an application to the diffusion equation*


### Half-Space Physical-Space Mollifier, `C¹` `L²` Regularity, and `C³` Hölder Derivative Bounds

`PaperLib.Analysis.Convolution.HalfSpaceMollifier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Convolution/HalfSpaceMollifier.lean) · 36 public theorems · 13 definitions · 1,450 lines

Flags: 4 formalization caveats

This module constructs the canonical half-space boundary mollifier on `WithLp 2 (ℝ × E)` for any finite-dimensional real inner product space `E`, combining:

1. Standard smooth spatial and temporal bump functions `stdSpatialBump`, `stdTimeBump`, and the normalized spatial mollifier `stdSpatialMollifier E` supported in `closedBall 0 1`.
2. Reusable `L²` and Haar-measure shear/scaling helpers together with the scaled kernel `stdSpatialKernel`, its exact Fréchet derivative `stdSpatialKernelDeriv`, the uncut mollifier `halfSpaceMollifierCore`, and the temporally cut-off mollifier `halfSpaceMollifierRaw`.
3. `C¹` regularity of `halfSpaceMollifierCore f` and `halfSpaceMollifierRaw f` on `normalHalfSpace 0` for `f ∈ L²(E)`, with an explicit difference cancellation formula for the Fréchet derivative.
4. Higher-order (`C³`) regularity and sharp singular derivative estimates `‖D^j (halfSpaceMollifierCore g₀) x‖ ≤ C_j H x.fst ^ (α - j)` (`j = 1, 2, 3`) for bounded continuous `α`-Hölder boundary data `g₀ : E → ℝ`.

**Main definitions**

- `PaperLib.Analysis.Convolution.stdSpatialBump`: smooth bump on `E` supported in `closedBall 0 1`.
- `PaperLib.Analysis.Convolution.stdTimeBump`: smooth cutoff on `ℝ` equal to `1` on `[-1/2, 1/2]`.
- `PaperLib.Analysis.Convolution.stdSpatialMollifier`: normalized spatial mollifier on `E`.
- `PaperLib.Analysis.Convolution.stdSpatialKernel`: scaled kernel `t^{-d} ρ(t⁻¹ • (y - w))`.
- `PaperLib.Analysis.Convolution.stdSpatialKernelDeriv`: exact Fréchet derivative of the kernel.
- `PaperLib.Analysis.Convolution.halfSpaceMollifierCore`: uncut half-space boundary mollifier.
- `PaperLib.Analysis.Convolution.halfSpaceMollifierRaw`: temporally cut-off half-space mollifier.

**Main results**

- `PaperLib.Analysis.Convolution.contDiffOn_one_halfSpaceMollifierCore`: `C¹` regularity of `halfSpaceMollifierCore f` on `normalHalfSpace 0` for `f ∈ L²(E)`.
- `PaperLib.Analysis.Convolution.contDiffOn_one_halfSpaceMollifierRaw`: `C¹` regularity of `halfSpaceMollifierRaw f` on `normalHalfSpace 0` for `f ∈ L²(E)`.
- `PaperLib.Analysis.Convolution.fderiv_halfSpaceMollifierCore_eq_diff`: cancellation formula for the Fréchet derivative of `halfSpaceMollifierCore f`.
- `PaperLib.Analysis.Convolution.exists_halfSpaceMollifierCore_holder_bounds`: `C³` regularity, uniform and boundary approximation bounds, and singular derivative estimates `O(t^{α - j})` (`j = 1, 2, 3`) for `halfSpaceMollifierCore g₀` on bounded continuous `α`-Hölder boundary data.

**Literature-linked results**

- *theorem, close match* — Proves bump, L², Haar-shear, kernel derivative, C¹ regularity, and derivative cancellation results for the half-space mollifier. (35 declarations; Ding 1996; Di Nezza, Palatucci & Valdinoci 2011)
- *theorem, close match* — Proves C³ regularity, boundary approximation, and singular normal-derivative bounds O(t^{α-j}) (j = 1, 2, 3) for the half-space boundary mollifier on bounded continuous α-Hölder data. (1 declaration; Gilbarg & Trudinger 2001; Agmon, Douglis & Nirenberg 1959)

**Sources**: [Leoni 2017](https://doi.org/10.1090/gsm/181), *A First Course in Sobolev Spaces*; [Tartar 2007](https://doi.org/10.1007/978-3-540-71483-5), *An Introduction to Sobolev Spaces and Interpolation Spaces*; [Krylov 1996](https://doi.org/10.1090/gsm/012), *Lectures on Elliptic and Parabolic Equations in Hölder Spaces*; [Ding 1996](https://doi.org/10.1090/s0002-9939-96-03132-2), *A proof of the trace theorem of Sobolev spaces on Lipschitz domains*; [Di Nezza, Palatucci & Valdinoci 2011](https://doi.org/10.1016/j.bulsci.2011.12.004), *Hitchhiker's guide to the fractional Sobolev spaces*; [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Agmon, Douglis & Nirenberg 1959](https://doi.org/10.1002/cpa.3160120405), *Estimates near the boundary for solutions of elliptic partial differential equations satisfying general boundary conditions. I*


### McShane–Whitney Hölder Envelopes and Quantitative Radial Mollifier Blowup

`PaperLib.Analysis.Convolution.HolderMollifier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Convolution/HolderMollifier.lean) · 88 public theorems · 9 definitions · 965 lines

Flags: 4 formalization caveats

Global McShane–Whitney $\alpha$-Hölder envelope extensions on pseudo-metric spaces (`Metric`) and Haar-rescaled radial convolution mollification with quantitative $C^0$, $C^1$, and $C^2$ Hölder blowup rates and quadratic Hessian compensation on finite-dimensional real inner product spaces (`MeasureTheory`).

**Main declarations**

- `Metric.holderSupEnvelope`, `Metric.holderInfEnvelope`, `Metric.clippedHolderSupEnvelope`, `Metric.holderWith_holderSupEnvelope`, `Metric.holderWith_holderInfEnvelope`, `Metric.holderWith_clippedHolderSupEnvelope`: McShane–Whitney $(\kappa, \alpha)$-Hölder envelopes and global $(\kappa, \alpha)$-Hölder extension ($0 \le \alpha \le 1$).
- `MeasureTheory.rescaledMollifier`, `MeasureTheory.radialMollification`, `MeasureTheory.radialSmoothBump`, `MeasureTheory.normalizedRadialBump`, `MeasureTheory.integral_rescaledMollifier`, `MeasureTheory.radialMollification_comm`: Haar-rescaled radial mollification, normalized bump, mass conservation, orthogonal invariance, $L\delta$ Lipschitz rate, and double-mollification commutativity on $L^1(E)$.
- `HasCompactSupport.integral_fderiv_eq_zero`, `MeasureTheory.mollifierFirstDerivConst`, `MeasureTheory.mollifierSecondDerivConst`, `MeasureTheory.mollifierFirstDerivConst_pos`, `MeasureTheory.mollifierSecondDerivConst_pos`: vanishing integrated derivative under compact support and strict positivity $C_1(\varphi), C_2(\varphi) > 0$ on nontrivial spaces.
- `MeasureTheory.abs_radialMollification_sub_le_of_holderOnWith`, `MeasureTheory.fderiv_radialMollification_eq_integral_sub`, `MeasureTheory.norm_fderiv_radialMollification_le_of_holderOnWith`, `MeasureTheory.fderiv_fderiv_radialMollification_eq_integral_sub`, `MeasureTheory.norm_iteratedFDeriv_two_radialMollification_le_of_holderOnWith`, `MeasureTheory.iteratedFDeriv_two_radialMollification_add_norm_sq_nonneg`: quantitative $O(\delta^\alpha)$, $O(\delta^{\alpha - 1})$, $O(\delta^{\alpha - 2})$ bounds and Hessian compensation.

**Sources**: [Evans & Gariepy 2015](https://doi.org/10.1201/b18333), *Measure Theory and Fine Properties of Functions, Revised Edition*; [Stein 1971](https://doi.org/10.1515/9781400883882), *Singular Integrals and Differentiability Properties of Functions*; [McShane 1934](https://doi.org/10.1090/s0002-9904-1934-05978-0), *Extension of range of functions*; [Friedrichs 1944](https://doi.org/10.1090/s0002-9947-1944-0009701-0), *The identity of weak and strong extensions of differential operators*; [Conti, De Lellis & Székelyhidi 2012](https://doi.org/10.1007/978-3-642-25361-4_5), *h-Principle and Rigidity for C 1,α Isometric Embeddings*


### Logarithmic Weight Spaces and Unit-Interval Mellin Convolutions

`PaperLib.Analysis.Convolution.Mellin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Convolution/Mellin.lean) · 50 public theorems · 5 definitions · 926 lines

Flags: 2 formalization caveats

This module develops logarithmic Gamma integrals and super-exponential factorial-type decay of `Real.Gamma`, the family of logarithmically weighted function spaces $\Phi_p$ (`MemLogWeightSpace` and `logWeightNorm`) on $(0, 1)$, and the multiplicative unit-interval Mellin convolution (`mellinUnitConv`) together with its iterated convolution powers (`mellinUnitConvPow`).

**Main declarations**

- `MeasureTheory.integrableOn_Ioo_neg_log_rpow`, `MeasureTheory.integral_Ioo_neg_log_rpow`: logarithmic Gamma integrability and $\int_{(0, 1)} (-\log t)^{p - 1}\,\mathrm{d}t = \Gamma(p)$ for $p > 0$.
- `MeasureTheory.summable_abs_pow_succ_div_Gamma_mul`, `MeasureTheory.tendstoUniformlyOn_pow_div_Gamma_mul`, `MeasureTheory.tendsto_pow_div_Gamma_mul`: super-exponential convergence of $\sum_{n=0}^\infty |x|^{n+1} / \Gamma((n+1)p)$ and compact-uniform decay $x^n / \Gamma(n p) \to 0$ for $p > 0$.
- `MeasureTheory.MemLogWeightSpace`, `MeasureTheory.logWeightNorm`, `MeasureTheory.integrableOn_Ioo_of_memLogWeightSpace`, `MeasureTheory.integral_Ioo_abs_le_Gamma_mul_logWeightNorm`, `MeasureTheory.tendsto_abs_log_rpow_mul_inv_atTop`, `MeasureTheory.not_memLogWeightSpace_inv`: logarithmic weight space $\Phi_p$, seminorm $\|\varphi\|_{\Phi_p}$, positive/negative witnesses, and $L^1(0, 1)$ embedding.
- `MeasureTheory.mellinUnitConv`, `MeasureTheory.mellinUnitConvPow`, `MeasureTheory.continuousOn_mellinUnitConv`, `MeasureTheory.memLogWeightSpace_mellinUnitConv`, `MeasureTheory.logWeightNorm_mellinUnitConv_le`, `MeasureTheory.integral_Ioo_mellinUnitConv`, `MeasureTheory.tendstoUniformlyOn_Ico_mellinUnitConvPow`, `MeasureTheory.tendstoUniformlyOn_Icc_mellinUnitConvPow`: unit-interval Mellin convolution, continuity on $(0, 1)$, Euler Beta submultiplicativity, Fubini product rule, and uniform decay of iterated powers away from $0$.

**Sources**: [Stein & Weiss 1972](https://doi.org/10.1515/9781400883899), *Introduction to Fourier Analysis on Euclidean Spaces (PMS-32)*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Bardaro & Mantellini 2013](https://doi.org/10.1080/10652469.2013.838755), *On Mellin convolution operators: a direct approach to the asymptotic formulae*; [Bardaro & Mantellini 2007](https://doi.org/10.1007/s00025-006-0231-3), *Voronovskaya-Type Estimates for Mellin Convolution Operators*; [Wong 1979](https://doi.org/10.1016/0022-247x(79)90261-0), *Explicit error terms for asymptotic expansions of Mellin convolutions*


### Extended-Real Mellin Approximate Identities and Parametric Upper Semicontinuity

`PaperLib.Analysis.Convolution.MellinApproximateIdentity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Convolution/MellinApproximateIdentity.lean) · 16 public theorems · 1 definitions · 652 lines

This module develops extended-real Lebesgue set integrals (`MeasureTheory.erealSetIntegral`), semicontinuous approximate-identity concentration at $0^+$ for iterated unit-interval Mellin convolution powers (`MeasureTheory.mellinUnitConvPow`), and parametric and radial upper semicontinuity via reverse Fatou's lemma.

**Main declarations**

- `MeasureTheory.erealSetIntegral`, `MeasureTheory.erealSetIntegral_of_integrableOn`, `MeasureTheory.erealSetIntegral_mono_ae`: extended-real Lebesgue set integral $\int_S^{\overline{\mathbb{R}}} h\,\mathrm{d}\mu \in [-\infty, \infty]$, compatibility with Bochner set integrals, and guarded almost-everywhere monotonicity.
- `MeasureTheory.limsup_erealSetIntegral_mellinUnitConvPow_le`, `MeasureTheory.limsup_integral_mellinUnitConvPow_le`, `MeasureTheory.le_liminf_erealSetIntegral_mellinUnitConvPow`, `MeasureTheory.le_liminf_integral_mellinUnitConvPow`: upper- and lower-semicontinuous approximate-identity concentration at $0^+$ for normalized Mellin convolution powers.
- `MeasureTheory.upperSemicontinuousOn_erealSetIntegral_mul_of_nonneg`, `MeasureTheory.upperSemicontinuousOn_integral_mul_of_nonneg`, `MeasureTheory.upperSemicontinuousOn_radial_erealSetIntegral_Ioo`, `MeasureTheory.upperSemicontinuousOn_radial_integral_Ioo`: parametric and radial upper semicontinuity via reverse Fatou's lemma.

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Evans & Gariepy 2015](https://doi.org/10.1201/b18333), *Measure Theory and Fine Properties of Functions, Revised Edition*; [Bardaro & Mantellini 2013](https://doi.org/10.1080/10652469.2013.838755), *On Mellin convolution operators: a direct approach to the asymptotic formulae*; [Bardaro & Mantellini 2010](https://doi.org/10.1007/s00009-010-0062-z), *A Quantitative Voronovskaya Formula for Mellin Convolution Operators*; [Bardaro & Mantellini 2007](https://doi.org/10.1007/s00025-006-0231-3), *Voronovskaya-Type Estimates for Mellin Convolution Operators*


### Quantitative $L^2$ and Sobolev Mollification Rates and Moment Saturation

`PaperLib.Analysis.Convolution.MollifierRate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Convolution/MollifierRate.lean) · 50 public theorems · 6 definitions · 1,468 lines

Domain zero-extension mollification, $L^2$ contraction and convergence, Lebesgue-point almost everywhere convergence, mollifier moments, quantitative $W^{k,2} \to W^{s,2}$ convergence rates of order $O(\xi^{\min(k - s, 2)})$ on the whole space, zero-boundary Sobolev spaces $W_0^{k,2}(\Omega)$, and interior subdomains, together with boundary and moment-saturation lower bounds (`MeasureTheory`).

**Main declarations**

- `MeasureTheory.domainMollify`, `MeasureTheory.domainMollify_def`, `MeasureTheory.domainMollify_apply`, `MeasureTheory.contDiff_domainMollify`, `MeasureTheory.hasCompactSupport_domainMollify`: zero-extension domain mollification, $C^n$ regularity, and compact support on bounded domains.
- `MeasureTheory.eLpNorm_radialMollification_le`, `MeasureTheory.eLpNorm_domainMollify_le`, `MeasureTheory.eLpNorm_domainMollify_restrict_le`: $L^2$ contraction estimates on whole space and measurable domains.
- `MeasureTheory.ae_tendsto_radialMollification_nhdsGT`, `MeasureTheory.ae_tendsto_domainMollify_nhdsGT`, `MeasureTheory.tendsto_eLpNorm_radialMollification_sub`, `MeasureTheory.tendsto_eLpNorm_domainMollify_sub`: almost everywhere Lebesgue-point convergence and $L^2$ strong convergence as $\xi \to 0^+$.
- `MeasureTheory.mollifierFirstMoment`, `MeasureTheory.mollifierSecondMoment`, `MeasureTheory.mollifierSecondMoment_normalizedRadialBump_pos`: first and second radial mollifier moments and strict positivity of the second moment for `MeasureTheory.normalizedRadialBump`.
- `MeasureTheory.eLpNorm_radialMollification_sub_le_of_w1p`, `MeasureTheory.eLpNorm_radialMollification_sub_le_of_w2p`, `MeasureTheory.wkpLowerOrderL`, `MeasureTheory.radialMollifyWkp`, `MeasureTheory.norm_sub_radialMollify_wkp_le`, `MeasureTheory.norm_sub_domainMollify_wkp_le_of_mem_wkp0Submodule`, `MeasureTheory.exists_domainMollify_wkp_interior_rate`: quantitative $O(\xi)$, $O(\xi^2)$, and $O(\xi^{\min(k - s, 2)})$ rates in $W^{k,2} \to W^{s,2}$ on whole space, $W_0^{k,2}(\Omega)$, and interior subdomains.
- `MeasureTheory.exists_boundary_obstruction_domainMollify`, `MeasureTheory.exists_moment_saturation_lower_bound`: sharpness counterexamples on $(0, 1)$ ($\gtrsim \xi^{1/2}$ boundary mismatch) and $\mathbb{R}$ ($\gtrsim \xi^2$ moment saturation).

**Sources**: [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Leoni 2017](https://doi.org/10.1090/gsm/181), *A First Course in Sobolev Spaces*; [Friedrichs 1944](https://doi.org/10.1090/s0002-9947-1944-0009701-0), *The identity of weak and strong extensions of differential operators*; [Lasry & Lions 1986](https://doi.org/10.1007/bf02765025), *A remark on regularization in Hilbert spaces*


### Half-Line Jump-Discontinuous Convolutions and Piecewise-$C^1$ Smoothing

`PaperLib.Analysis.Convolution.PiecewiseSmoothing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Convolution/PiecewiseSmoothing.lean) · 61 public theorems · 10 definitions · 1,042 lines

Quantitative Lipschitz smoothing and Leibniz differentiation for one-dimensional convolutions of jump-discontinuous causal profiles with bounded or clamped piecewise-$C^1$ functions, together with truncated linear Leibniz identities and perturbed strong convexity criteria on compact intervals.

**Main declarations**

- `MeasureTheory.intervalClamp`, `LipschitzOnWith.intervalClamp`, `MeasureTheory.IsPiecewiseLipDerivDecomp`, `MeasureTheory.HasPiecewiseLipDerivOn`, `MeasureTheory.piecewiseClampDeriv`, `MeasureTheory.posPartExpectation`, `MeasureTheory.upperTruncLinearIntegral`, `MeasureTheory.lowerTruncLinearIntegral`, `MeasureTheory.twoSidedTruncLinear`.
- `MeasureTheory.abs_convolution_sub_le_of_halfLine_lipschitz`, `MeasureTheory.IsPiecewiseLipDerivDecomp.lipschitzWith_intervalClamp`, `MeasureTheory.IsPiecewiseLipDerivDecomp.hasDerivAt_convolution_intervalClamp`, `MeasureTheory.HasPiecewiseLipDerivOn.lipschitzWith_convolution_deriv_intervalClamp`.
- `MeasureTheory.hasDerivAt_twoSidedTruncLinear`, `MeasureTheory.strongConvexOn_Icc_of_deriv2_ge`, `MeasureTheory.strongConvexOn_twoSidedTruncLinear`, `MeasureTheory.strongConvexOn_perturbed_posPartExpectation`, `MeasureTheory.convexOn_perturbed_posPartExpectation`, `MeasureTheory.causalExpDensity`, `MeasureTheory.strongConvexOn_causalExpDensity_witness`.

**Sources**: [Scholtes 2012](https://doi.org/10.1007/978-1-4614-4340-7), *Introduction to Piecewise Differentiable Equations*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Chen & Mangasarian 1996](https://doi.org/10.1007/bf00249052), *A class of smoothing functions for nonlinear and mixed complementarity problems*; [Chen & Mangasarian 1995](https://doi.org/10.1007/bf01592244), *Smoothing methods for convex inequalities and linear complementarity problems*


### Radial Monotonicity under Convolution and Universal Density Bounds

`PaperLib.Analysis.Convolution.RadialMonotoneConvolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Convolution/RadialMonotoneConvolution.lean) · 30 public theorems · 2 definitions · 649 lines

This module studies radially decreasing functions valued in `ℝ≥0∞` and `ℝ` on finite-dimensional real inner product spaces, proving that radial monotonicity is preserved under Lebesgue and Bochner convolution, extending this to iterated convolutions and sums of independent random vectors, and deriving universal pointwise and ball-integral upper bounds for normalized radially decreasing densities.

**Main declarations**

- `MeasureTheory.IsRadiallyDecreasingENNReal`: radial decreasing predicate for `ℝ≥0∞`-valued functions, with `_def`/`_iff` API, lift from real-valued `IsRadiallyDecreasing`, Borel measurability, ball indicators, and linear-isometry invariance.
- `MeasureTheory.isRadiallyDecreasingENNReal_lconvolution`, `MeasureTheory.isRadiallyDecreasing_convolution`, `MeasureTheory.isRadiallyDecreasing_convolution_real`: preservation of radial monotonicity under Lebesgue convolution (`f ⋆ₗ[μ] g`) and real Bochner convolution against an additive Haar measure.
- `MeasureTheory.hasLaw_add_withDensity_lconvolution`, `MeasureTheory.iterLConvolution`, `MeasureTheory.isRadiallyDecreasingENNReal_iterLConvolution`, `MeasureTheory.hasLaw_sum_withDensity_iterLConvolution`: convolution-density law of sums of independent random vectors and iterated convolutions of i.i.d. sums.
- `MeasureTheory.IsRadiallyDecreasingENNReal.le_inv_volume_closedBall`, `MeasureTheory.IsRadiallyDecreasingENNReal.lintegral_closedBall_le_origin`, `MeasureTheory.IsRadiallyDecreasingENNReal.lintegral_closedBall_le_ratio_pow`, `MeasureTheory.IsRadiallyDecreasingENNReal.le_three_div_four_pi_norm_cube`, `MeasureTheory.IsRadiallyDecreasing.le_three_div_four_pi_norm_cube`, `MeasureTheory.IsRadiallyDecreasingENNReal.lintegral_closedBall_le_inv_cube`, `MeasureTheory.IsRadiallyDecreasingENNReal.lintegral_closedBall_one_le_inv_cube`: universal pointwise and ball-integral upper bounds for normalized radially decreasing densities in general dimension and in `EuclideanSpace ℝ (Fin 3)`.
- `MeasureTheory.exists_not_isRadiallyDecreasingENNReal`, `MeasureTheory.exists_isRadiallyDecreasingENNReal_lconvolution_witness`: concrete non-tautology and non-vacuity witnesses.

**Sources**: [Lieb & Loss 2001](https://doi.org/10.1090/gsm/014), *Analysis*; [Stein & Weiss 1972](https://doi.org/10.1515/9781400883899), *Introduction to Fourier Analysis on Euclidean Spaces (PMS-32)*; [Anderson 1955](https://doi.org/10.1090/s0002-9939-1955-0069229-1), *The Integral of a Symmetric Unimodal Function over a Symmetric Convex Set and Some Probability Inequalities*; [Brascamp & Lieb 1976](https://doi.org/10.1016/0022-1236(76)90004-5), *On extensions of the Brunn-Minkowski and Prékopa-Leindler theorems, including inequalities for log concave functions, and with an application to the diffusion equation*


### Product Smooth Mollification in the Sup-Norm and Constant-Shift Calculus

`PaperLib.Analysis.Convolution.SupNormMollifier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Convolution/SupNormMollifier.lean) · 87 public theorems · 12 definitions · 843 lines

Flags: 1 formalization caveat

This module constructs a compactly supported, permutation-invariant, unit-normalized $C^\infty$ product mollifier on finite-dimensional coordinate spaces $\iota \to \mathbb{R}$ equipped with the canonical $\ell_\infty$ sup-norm, together with constant-shift equivariance and coordinate partial derivative calculus.

**Main declarations**

- `MeasureTheory.onesVec`, `MeasureTheory.norm_onesVec`, `MeasureTheory.norm_onesVec_le`: the all-ones vector $\mathbf{1}_\iota$ and its sup-norm bounds.
- `MeasureTheory.IsPermInvariant`, `MeasureTheory.permCLM`, `MeasureTheory.norm_comp_perm`, `MeasureTheory.fderiv_comp_perm`, `MeasureTheory.fderiv_two_comp_perm`, `MeasureTheory.fderiv_two_comp_perm_diag`: coordinate permutation invariance, the continuous linear permutation operator, and unconditional first- and second-order chain rules.
- `MeasureTheory.IsConstShiftEquivariant`, `MeasureTheory.IsConstShiftEquivariant.sub_const_smul`, `MeasureTheory.lipschitzWith_one_of_monotone_of_isConstShiftEquivariant`: additive constant-shift equivariance $f(x + c\mathbf{1}_\iota) = f(x) + c$ and $1$-Lipschitz continuity in the sup-norm.
- `MeasureTheory.coordCLM`, `MeasureTheory.coordPartial`, `MeasureTheory.coordPartial2`, `MeasureTheory.clm_apply_eq_sum_pi_single`, `MeasureTheory.clm2_apply_eq_sum_pi_single`, `MeasureTheory.fderiv_apply_eq_sum_coordPartial`, `Monotone.coordPartial_nonneg`, `MeasureTheory.IsConstShiftEquivariant.fderiv_onesVec`, `MeasureTheory.IsConstShiftEquivariant.sum_coordPartial`, `MeasureTheory.IsConstShiftEquivariant.fderiv_add_smul_onesVec`, `MeasureTheory.IsConstShiftEquivariant.fderiv_two_onesVec_left`, `MeasureTheory.IsConstShiftEquivariant.fderiv_two_onesVec_right`, `MeasureTheory.IsConstShiftEquivariant.sum_coordPartial2_eq_zero`: coordinate partial derivatives and directional derivative identities along $\mathbf{1}_\iota$.
- `MeasureTheory.bump1D`, `MeasureTheory.mollifier1D`, `MeasureTheory.prodMollifier`, `MeasureTheory.contDiff_prodMollifier`, `MeasureTheory.hasCompactSupport_prodMollifier`, `MeasureTheory.integral_prodMollifier`, `MeasureTheory.support_prodMollifier_subset_ball`, `MeasureTheory.tsupport_prodMollifier_subset_closedBall`: unit-normalized $C^\infty$ product bump kernel supported in the sup-norm ball of radius $\sigma$.
- `MeasureTheory.supNormMollify`, `MeasureTheory.contDiff_supNormMollify`, `MeasureTheory.abs_supNormMollify_sub_self_le`, `Monotone.supNormMollify`, `MeasureTheory.IsPermInvariant.supNormMollify`, `MeasureTheory.IsConstShiftEquivariant.supNormMollify`, `LipschitzWith.supNormMollify`, `MeasureTheory.supNormMollify_mono_of_le_on_closedBall`, `MeasureTheory.norm_fderiv_supNormMollify_le_of_lipschitzWith`, `MeasureTheory.exists_uniform_norm_iteratedFDeriv_supNormMollify_le`, `MeasureTheory.exists_uniform_norm_fderiv_two_supNormMollify_le`, `MeasureTheory.exists_uniform_norm_fderiv_three_supNormMollify_le`: sup-norm mollification, structure preservation, comparison, and uniform higher-order derivative bounds.

**Sources**: [Cannarsa & Sinestrari 2004](https://doi.org/10.1007/b138356), *Semiconcave Functions, Hamilton—Jacobi Equations, and Optimal Control*; [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Crandall, Ishii & Lions 1992](https://doi.org/10.1090/s0273-0979-1992-00266-5), *User’s guide to viscosity solutions of second order partial differential equations*; [Lasry & Lions 1986](https://doi.org/10.1007/bf02765025), *A remark on regularization in Hilbert spaces*; [Friedrichs 1944](https://doi.org/10.1090/s0002-9947-1944-0009701-0), *The identity of weak and strong extensions of differential operators*


### Neumann Invertibility of Spatial-Multiplier Temporal Convolutions

`PaperLib.Analysis.Convolution.TemporalMultiplier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Convolution/TemporalMultiplier.lean) · 83 public theorems · 12 definitions · 838 lines

This module develops Banach-space Neumann continuous linear equivalences over nontrivially normed fields together with space-time $L^1(\mathbb{R}) * L^2(\mathbb{R} \times Y)$ boundedness, contractive Neumann invertibility, causal viscoelastic memory representations, and exponential kernel threshold sharpness on space-time cylinders $\mathbb{R} \times Y$:

1. **Banach Neumann isomorphism (`ContinuousLinearMap.oneSubCLE`)**: for $\|G\| < 1$ on a Banach space $X$, $1 - G$ is a continuous linear equivalence with inverse $\sum_{n=0}^\infty G^n$, norm bound $\|(1 - G)^{-1}\| \le (1 - \|G\|)^{-1}$, and $\|x\| \le (1 - \|G\|)^{-1}\|(1 - G)x\|$.
2. **Temporal convolutions (`MeasureTheory.causalHalfLineExt`, `MeasureTheory.temporalConv`, `MeasureTheory.spatialMultiplierTemporalConv`)**: causal extensions, history rewrites, and `MeasureTheory.IsContractiveTemporalMultiplier`.
3. **Space-time Young $L^1 * L^2$ operator and viscoelastic invertibility**: on $\mathrm{volume} \otimes \nu$ for $s$-finite $\nu$, Young's inequality induces `MeasureTheory.spatialMultiplierTemporalConvL2CLM`, `MeasureTheory.oneSubSpatialMultiplierTemporalConvCLE`, and `MeasureTheory.oneSubViscoelasticMemoryCLE`.
4. **Exponential memory kernels (`MeasureTheory.expMemoryKernel`)**: $\int_0^\infty \alpha e^{-s} \mathrm{d}s = \alpha$, giving an isomorphism at $\alpha = 1/2$ and failure at $\alpha = 2$.

**Main declarations**

- `ContinuousLinearMap.oneSubCLE`, `ContinuousLinearMap.coe_oneSubCLE_symm`, `ContinuousLinearMap.hasSum_oneSubCLE_symm`, `ContinuousLinearMap.norm_oneSubCLE_symm_le`, `ContinuousLinearMap.norm_le_inv_one_sub_mul_norm_one_sub`
- `MeasureTheory.causalHalfLineExt`, `MeasureTheory.temporalConv`, `MeasureTheory.spatialMultiplierTemporalConv`, `MeasureTheory.IsContractiveTemporalMultiplier`
- `MeasureTheory.eLpNorm_two_temporalConv_le`, `MeasureTheory.spatialMultiplierTemporalConvL2CLM`, `MeasureTheory.oneSubSpatialMultiplierTemporalConvCLE`, `MeasureTheory.viscoelasticMemoryL2CLM`, `MeasureTheory.oneSubViscoelasticMemoryCLE`, `MeasureTheory.expMemoryKernel`

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Yosida 1984](https://doi.org/10.1007/978-1-4612-1118-1), *Operational Calculus*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Lang 1993](https://doi.org/10.1007/978-1-4612-0897-6), *Real and Functional Analysis*


### Complex-Valued Causal Convolutions and Left-Supported Whole-Line Kernels

`PaperLib.Analysis.Convolution.Titchmarsh.Complex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Convolution/Titchmarsh/Complex.lean) · 50 public theorems · 2 definitions · 1,449 lines

This module develops the complex-valued forward causal convolution `posConvolution f g (ContinuousLinearMap.mul ℝ ℂ) volume` and the whole-line left-supported complex convolution `f ⋆[ContinuousLinearMap.mul ℂ ℂ, volume] g`:

1. **Evaluation, continuity, Young bounds, and associativity**: interval-integral evaluation, commutativity, truncation bridges to `f ⋆[mul ℂ ℂ, volume] g`, `C([0, T])` continuity and supremum bounds when one factor is continuous and the other is integrable, `Lᵖ([0, T])` Young estimates, and associative laws on `(0, T)` and `[0, T]`.
2. **Complex Phragmén theorem, self-convolution vanishing, and Mikusiński's multiplier**: bounded exponential moments over `ℂ`, self-convolution vanishing on `[0, a]` from `[0, 2a]`, Mikusiński's `s ↦ s * f s` bootstrap, and continuous product vanishing for `u + v ≤ T`.
3. **Complex finite-interval, iterated, and half-line Titchmarsh theorems**: norm-based initial-vanishing characterizations, finite-horizon `L¹(0, T)` equivalence and exact `min(T, ℓ_T(‖f‖) + ℓ_T(‖g‖))` additivity, `m`-fold iterated causal convolution vanishing, and the half-line domain-of-integrity theorem on `L¹_loc([0, ∞); ℂ)`.
4. **Whole-line left-supported `LocallyIntegrable` convolutions and witnesses**: shift identification with `posConvolution`, causal support propagation to `(-∞, a + b)`, local integrability, commutativity, almost-everywhere associativity, whole-line Titchmarsh uniqueness, and concrete sharpness and oscillatory exponential witnesses.

**Main declarations**

- `posConvolution_mul_complex_apply_of_pos`, `posConvolution_mul_complex_comm`, `posConvolution_mul_complex_eq_convolution_of_nonpos`, `posConvolution_mul_complex_eq_convolution_indicator_Ioo`, `continuousOn_posConvolution_mul_complex_of_continuousOn_of_integrableOn`, `norm_posConvolution_mul_complex_le_of_norm_le`, `eLpNorm_posConvolution_mul_complex_Icc_le`, `memLp_posConvolution_mul_complex_Icc`, `posConvolution_mul_complex_assoc_ae_Ioo`, `posConvolution_mul_complex_assoc_eqOn_Icc`
- `eqOn_zero_of_norm_integral_exp_mul_complex_le`, `eqOn_zero_of_posConvolution_self_complex_eq_zero`, `posConvolution_mul_id_left_complex_eq_zero`, `mul_eq_zero_of_posConvolution_complex_eq_zero_of_continuousOn`
- `min_le_initialZeroLen_norm_posConvolution_complex`, `posConvolution_complex_ae_eq_zero_Ioo_iff`, `initialZeroLen_norm_posConvolution_complex_eq_min`, `iteratedPosConvolutionComplex`, `initialZeroLen_norm_iteratedPosConvolutionComplex_eq_min`, `iteratedPosConvolutionComplex_ae_eq_zero_Ioo_iff`, `le_sum_initialZeroLen_of_iteratedPosConvolutionComplex_ae_eq_zero`, `ae_eq_zero_or_ae_eq_zero_of_posConvolution_complex_ae_eq_zero_Ioi`, `posConvolution_complex_ae_eq_zero_Ioi_iff`
- `leftSupported_convolution_mul_complex_eq_posConvolution`, `leftSupported_convolution_mul_complex_eqOn_zero_Iio`, `leftSupported_convolution_mul_complex_ae_eq_zero_Iio`, `locallyIntegrable_leftSupported_convolution_mul_complex`, `leftSupported_convolution_mul_complex_assoc_ae`, `ae_eq_zero_or_ae_eq_zero_of_leftSupported_convolution_complex_ae_eq_zero`, `leftSupported_convolution_complex_ae_eq_zero_iff`, `half_horizon_indicator_complex_self_posConvolution_witness`, `initialZeroLen_norm_exp_I_mul_ofReal`, `posConvolution_exp_I_mul_ofReal_self`, `posConvolution_exp_I_mul_ofReal_ae_eq_zero_Ioo_iff`

**Sources**: [Yosida 1984](https://doi.org/10.1007/978-1-4612-1118-1), *Operational Calculus*; [Stein & Weiss 1972](https://doi.org/10.1515/9781400883899), *Introduction to Fourier Analysis on Euclidean Spaces (PMS-32)*; [Titchmarsh 1926](https://doi.org/10.1112/plms/s2-25.1.283), *The Zeros of Certain Integral Functions*; [Kalisch 1962](https://doi.org/10.1016/s0022-247x(62)80002-x), *A functional analysis proof of titchmarsh's theorem on convolution*; [Domar 1983](https://doi.org/10.1112/plms/s3-46.2.288), *Extensions of the Titchmarsh Convolution Theorem with Applications in the Theory of Invariant Subspaces*


### Forward Convolution Bridges and Initial-Vanishing Length

`PaperLib.Analysis.Convolution.Titchmarsh.InitialZero` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Convolution/Titchmarsh/InitialZero.lean) · 42 public theorems · 2 definitions · 576 lines

Flags: 1 formalization caveat

This module develops the forward-convolution bridges and initial-vanishing calculus near `0` on `(0, T)` for Mathlib's causal convolution `MeasureTheory.posConvolution`:

1. **Forward convolution bridges**: interval-integral evaluation, commutativity, whole-line convolution truncation identities, `L¹(0, T)` integrability, and `C([0, T])` continuity for `posConvolution f g (mul ℝ ℝ) volume`.
2. **Initial-vanishing set and length**: `MeasureTheory.initialZeroSet` and `MeasureTheory.initialZeroLen`, sharp almost-everywhere vanishing on `(0, initialZeroLen T f)`, order characterization `ℓ ≤ initialZeroLen T f ↔ f =ᵐ[...] 0`, multiplier invariance, horizon restriction, and causal sufficiency.
3. **Regularity criteria and witnesses**: step-function evaluation, right-hand iterated derivative and real-analytic vanishing criteria, and flat `C^∞` Cauchy witnesses realizing any prescribed initial-vanishing length and exact causal additivity.

**Main declarations**

- `MeasureTheory.posConvolution_zero`, `MeasureTheory.posConvolution_apply_of_nonpos`, `MeasureTheory.posConvolution_apply_of_pos`, `MeasureTheory.posConvolution_mul_apply_of_pos`, `MeasureTheory.posConvolution_mul_eq_intervalIntegral_of_nonneg`, `MeasureTheory.posConvolution_mul_eq_intervalIntegral_swap_of_nonneg`, `MeasureTheory.posConvolution_mul_comm`, `MeasureTheory.posConvolution_mul_eq_convolution_of_nonpos`, `MeasureTheory.convolution_mul_eq_zero_of_nonpos`, `MeasureTheory.posConvolution_mul_eq_convolution_indicator_Ioo`, `MeasureTheory.continuous_convolution_mul_of_integrable_of_bdd`, `MeasureTheory.integrable_and_bdd_indicator_Ioo_of_continuousOn`, `MeasureTheory.integrableOn_posConvolution_Ioo`, `MeasureTheory.continuousOn_posConvolution_Icc`
- `MeasureTheory.initialZeroSet`, `MeasureTheory.initialZeroLen`, `MeasureTheory.ae_eq_zero_on_initialZeroLen`, `MeasureTheory.le_initialZeroLen_iff`, `MeasureTheory.min_le_initialZeroLen_posConvolution`, `MeasureTheory.initialZeroLen_indicator_Ioi`, `MeasureTheory.initialZeroLen_eq_zero_of_iteratedDerivWithin_ne_zero`, `MeasureTheory.initialZeroLen_eq_zero_of_analyticOnNhd_Ico`, `MeasureTheory.initialZeroLen_expNegInvGlue_sub`, `MeasureTheory.exists_contDiff_initialZeroLen_eq`, `MeasureTheory.posConvolution_expNegInvGlue_sub_pos`, `MeasureTheory.initialZeroLen_posConvolution_expNegInvGlue_sub`

**Sources**: [Yosida 1984](https://doi.org/10.1007/978-1-4612-1118-1), *Operational Calculus*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Titchmarsh 1926](https://doi.org/10.1112/plms/s2-25.1.283), *The Zeros of Certain Integral Functions*; [Kalisch 1962](https://doi.org/10.1016/s0022-247x(62)80002-x), *A functional analysis proof of titchmarsh's theorem on convolution*; [Domar 1983](https://doi.org/10.1112/plms/s3-46.2.288), *Extensions of the Titchmarsh Convolution Theorem with Applications in the Theory of Invariant Subspaces*


### Phragmén's Exponential Moment Theorem and Self-Convolution Vanishing

`PaperLib.Analysis.Convolution.Titchmarsh.Phragmen` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Convolution/Titchmarsh/Phragmen.lean) · 2 public theorems · 0 definitions · 367 lines

This module proves Phragmén's real exponential moment theorem on a compact interval `[0, a]` and deduces the finite-interval self-convolution vanishing theorem for Mathlib's forward convolution `MeasureTheory.posConvolution`:

1. **Phragmén's exponential moment theorem**: if `0 < a`, `g` is continuous on `[0, a]`, and the real exponential moments `∫ u in 0..a, Real.exp (σ * u) * g u` are uniformly bounded for `σ ≥ 0`, then `g` vanishes identically on `[0, a]`.
2. **Self-convolution vanishing**: if `0 < a`, `f` is continuous on `[0, 2a]`, and `posConvolution f f (mul ℝ ℝ) volume` vanishes on `[0, 2a]`, then `f` vanishes on `[0, a]`.

**Main declarations**

- `MeasureTheory.eqOn_zero_of_abs_integral_exp_mul_le`
- `MeasureTheory.eqOn_zero_of_posConvolution_self_eq_zero`

**Sources**: [Yosida 1984](https://doi.org/10.1007/978-1-4612-1118-1), *Operational Calculus*; [Stein & Weiss 1972](https://doi.org/10.1515/9781400883899), *Introduction to Fourier Analysis on Euclidean Spaces (PMS-32)*; [Titchmarsh 1926](https://doi.org/10.1112/plms/s2-25.1.283), *The Zeros of Certain Integral Functions*; [Kalisch 1962](https://doi.org/10.1016/s0022-247x(62)80002-x), *A functional analysis proof of titchmarsh's theorem on convolution*; [Domar 1983](https://doi.org/10.1112/plms/s3-46.2.288), *Extensions of the Titchmarsh Convolution Theorem with Applications in the Theory of Invariant Subspaces*


### Mikusiński's Multiplier Theorem, Titchmarsh's Convolution Theorems, and Volterra Uniqueness

`PaperLib.Analysis.Convolution.Titchmarsh.Uniqueness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Convolution/Titchmarsh/Uniqueness.lean) · 8 public theorems · 1 definitions · 622 lines

This module proves Mikusiński's `t`-multiplier bootstrap, Titchmarsh's finite-interval and half-line causal convolution theorems on Mathlib's `MeasureTheory.posConvolution`, and the associated Volterra uniqueness corollaries:

1. **Mikusiński's `t`-multiplier theorem and continuous product vanishing**: invariance of causal convolution vanishing on `[0, T]` under `s ↦ s * f s`, yielding `f u * g v = 0` for all `u, v ≥ 0` with `u + v ≤ T`.
2. **Titchmarsh's convolution theorems**: the finite-interval `L¹(0, T)` equivalence `posConvolution f g (mul ℝ ℝ) volume =ᵐ[...] 0 ↔ T ≤ initialZeroLen T f + initialZeroLen T g` and the half-line domain-of-integrity theorem on `(0, ∞)` for `L¹_loc([0, ∞))`.
3. **Volterra uniqueness**: homogeneous Volterra second-kind uniqueness via Bielecki's weighted norm (in arbitrary real normed spaces and scalar specialization) and smooth-kernel Volterra first-kind uniqueness for kernels with a nonvanishing right-hand jet at `0`.

**Main declarations**

- `MeasureTheory.posConvolution_mul_id_left_eq_zero`
- `MeasureTheory.mul_eq_zero_of_posConvolution_eq_zero_of_continuousOn`
- `MeasureTheory.posConvolution_ae_eq_zero_Ioo_iff`
- `MeasureTheory.ae_eq_zero_or_ae_eq_zero_of_posConvolution_ae_eq_zero_Ioi`
- `MeasureTheory.posConvolution_ae_eq_zero_Ioi_iff`
- `MeasureTheory.eqOn_zero_of_smul_add_posConvolution_eq_zero`
- `MeasureTheory.eqOn_zero_of_mul_add_posConvolution_eq_zero`
- `MeasureTheory.ae_eq_zero_of_posConvolution_ae_eq_zero_of_contDiffOn`

**Sources**: [Yosida 1984](https://doi.org/10.1007/978-1-4612-1118-1), *Operational Calculus*; [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Titchmarsh 1926](https://doi.org/10.1112/plms/s2-25.1.283), *The Zeros of Certain Integral Functions*; [Kalisch 1962](https://doi.org/10.1016/s0022-247x(62)80002-x), *A functional analysis proof of titchmarsh's theorem on convolution*; [Domar 1983](https://doi.org/10.1112/plms/s3-46.2.288), *Extensions of the Titchmarsh Convolution Theorem with Applications in the Theory of Invariant Subspaces*


### Locally Absolutely Continuous Derivative Commutation and Weighted One-Dimensional Mollification

`PaperLib.Analysis.Convolution.WeightedMollification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Convolution/WeightedMollification.lean) · 31 public theorems · 3 definitions · 922 lines

Flags: 1 formalization caveat

This module develops local absolute continuity on open subsets $U \subseteq \mathbb{R}$, integration-by-parts derivative commutation $(\varphi * u)' = \varphi * u'$ for locally absolutely continuous functions, and weighted $L^r(\omega\,\mathrm{d}x)$ convergence of one-dimensional smooth bump mollifications for both bounded and $L^r$ Banach-space-valued profiles and for weighted derivatives.

**Main declarations**

- `MeasureTheory.LocallyAbsolutelyContinuousOn`, `MeasureTheory.locallyAbsolutelyContinuousOn_iff`, `MeasureTheory.LocallyAbsolutelyContinuousOn.of_tsupport_subset`, `MeasureTheory.LocallyAbsolutelyContinuousOn.locallyIntegrable_deriv`: local absolute continuity on open subsets $U \subseteq \mathbb{R}$, zero-extension upgrade from $\mathrm{tsupp}(u) \subseteq U$ to $\mathbb{R}$, and $u' \in L^1_{\mathrm{loc}}(\mathbb{R})$.
- `MeasureTheory.hasDerivAt_convolution_of_locallyAbsolutelyContinuous`, `MeasureTheory.deriv_convolution_of_locallyAbsolutelyContinuous`: integration-by-parts derivative commutation $(\varphi * u)'(x) = (\varphi * u')(x)$ for every $\varphi \in C_c^1(\mathbb{R})$.
- `MeasureTheory.rescaledBump1D`, `MeasureTheory.intervalMollify`, `MeasureTheory.hasDerivAt_intervalMollify_of_locallyAbsolutelyContinuousOn`, `MeasureTheory.deriv_intervalMollify_of_locallyAbsolutelyContinuousOn`: rescaled one-dimensional kernel $\eta_\varepsilon(x) = \varepsilon^{-1}\eta(x/\varepsilon)$, mollification $u_\varepsilon = \eta_\varepsilon * u$, and $(u_\varepsilon)' = (u')_\varepsilon$.
- `MeasureTheory.tendsto_setIntegral_norm_rpow_intervalMollify_sub_of_memLp_top`, `MeasureTheory.tendsto_setIntegral_norm_rpow_intervalMollify_sub_of_memLp`, `MeasureTheory.memLp_deriv_of_locallyAbsolutelyContinuousOn_of_integrableOn_mul_weight`, `MeasureTheory.tendsto_setIntegral_abs_rpow_deriv_intervalMollify_sub`: weighted $L^r(\omega\,\mathrm{d}x)$ convergence $\lim_{\varepsilon \to 0^+} \int_S \|v_\varepsilon - v\|^r \omega = 0$ in both $L^\infty$ and $L^r$ regimes and weighted derivative convergence $\lim_{\varepsilon \to 0^+} \int_S |(u_\varepsilon)' - u'|^r \omega = 0$.

**Sources**: [Evans & Gariepy 2015](https://doi.org/10.1201/b18333), *Measure Theory and Fine Properties of Functions, Revised Edition*; [Leoni 2017](https://doi.org/10.1090/gsm/181), *A First Course in Sobolev Spaces*; [Muckenhoupt 1972](https://doi.org/10.4064/sm-44-1-31-38), *Hardy's inequality with weights*; [Friedrichs 1944](https://doi.org/10.1090/s0002-9947-1944-0009701-0), *The identity of weak and strong extensions of differential operators*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*


