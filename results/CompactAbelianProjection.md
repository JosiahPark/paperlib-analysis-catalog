# Compact Abelian Projection

Area `PaperLib.Analysis.CompactAbelianProjection` of DeepMind's PaperLib: 8 modules, 260 public theorems, 35 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BesselEllOne` | 48 | Bessel Generating Functions and the Projection Constant of $\ell_1^n(\mathbb{C})$ |
| `LebesgueConstant` | 67 | Symmetric and Analytic Lebesgue Constants and Lozinski–Kharshiladze Polytorus Cube Formulas |
| `PolytorusAsymptotics` | 31 | Polytorus Spherical Lebesgue Constants and Szász / Bohnenblust–Hille Sidon Bounds |
| `PolytorusSidon` | 5 | Hypercontractive Bohnenblust–Hille Polytorus Sidon Upper Bound |
| `PolytorusSidonLower` | 1 | Hypercontractive Bohnenblust–Hille Polytorus Sidon Lower Bound |
| `RudinAveraging` | 20 | Rudin's Averaging Theorem and Minimal Equivariant Projections |
| `SidonMonomial` | 44 | Sidon Spectra, Rudin–Shapiro Obstructions, and Fejér–Zadoff–Chu Monomial Bounds |
| `Weissler` | 44 | Weissler's Hypercontractive Inequality and Polytorus Multi-Index Combinatorics |

### Bessel Generating Functions and the Projection Constant of $\ell_1^n(\mathbb{C})$

`PaperLib.Analysis.CompactAbelianProjection.BesselEllOne` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CompactAbelianProjection/BesselEllOne.lean) · 48 public theorems · 4 definitions · 1,355 lines

This module develops Jacobi–Anger Laurent generating expansions of integer-order Bessel functions $J_k(t)$ (`Real.besselJ (k : ℝ) t`) on `Circle` and proves the Rutovitz–König–Schütt–Tomczak-Jaegermann Bessel-integral formula and $\frac{\sqrt{\pi}}{2}\sqrt{n}$ asymptotic for the projection constant of $\ell_1^n(\mathbb{C})$ (`PiLp 1 (fun _ : Fin n ↦ ℂ)`).

**Main declarations**

- `Real.ofReal_besselJ_intCast`, `Real.besselJ_neg_intCast`, `Real.besselJ_intCast_neg`, `Real.abs_besselJ_intCast_le_one`, `Real.summable_abs_besselJ_intCast`, `Real.besselJ_natCast_bounds_of_mem_Icc`, `Real.besselJ_zero_bounds_of_abs_le_two`, `Real.besselJ_zero_eq_integral_cos_cos`, `Real.tendsto_besselJ_zero_div_sqrt_pow`: integer-order Bessel reflection identities, Laurent summability, alternating-series bounds on $[0, 2]$, cosine integral of $J_0$, and $J_0(s/\sqrt{n})^n \to e^{-s^2/4}$.
- `Circle.besselSineGen`, `Circle.besselCosineGen`, `Circle.hasSum_besselSineGen`, `Circle.hasSum_besselCosineGen_neg`, `Circle.integral_besselSineGen_mul_zpow_neg`, `Circle.integral_besselCosineGen_mul_zpow`, `Circle.integral_zpow_add_neg_one_pow_mul_besselSineGen_neg`: uniform Jacobi–Anger Laurent series in `C(Circle, ℂ)` and Haar Fourier extractions.
- `PontryaginDual.torusCoordSpectrum`, `PontryaginDual.piLpOneEquivCoordTrigPoly`, `PontryaginDual.projectionConstant_piLp_one_complex`, `PontryaginDual.projectionConstant_piLp_one_complex_one`, `PontryaginDual.one_lt_projectionConstant_piLp_one_complex_two`, `Real.integral_one_sub_exp_neg_sq_div_four_div_sq_Ioi`, `PontryaginDual.tendsto_toReal_projectionConstant_piLp_one_complex_div_sqrt`: linear isometric identification $\ell_1^n(\mathbb{C}) \simeq_{\mathrm{li}} C_{\{e_1,\dots,e_n\}}(\mathbb{T}^n)$, Bessel integral $\int_0^\infty \frac{1 - J_0(t)^n}{t^2}\,dt$, separating witnesses at $n = 1, 2$, and $\lim_{n \to \infty} \lambda_{\mathbb{C}}(\ell_1^n(\mathbb{C})) / \sqrt{n} = \sqrt{\pi} / 2$.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for Jacobi-Anger Bessel generating expansions and finite-dimensional projection constants. (48 declarations; König, Schütt & Tomczak-Jaegermann 1999; Isbell & Semadeni 1963; Grunbaum 1960)

**Sources**: [König, Schütt & Tomczak-Jaegermann 1999](https://doi.org/10.1515/crll.1999.511.1), *Projection constants of symmetric spaces and variants of Khintchine's inequality*; [Isbell & Semadeni 1963](https://doi.org/10.1090/s0002-9947-1963-0146649-7), *Projection constants and spaces of continuous functions*; [Grunbaum 1960](https://doi.org/10.2307/1993567), *Projection Constants*; [Wojtaszczyk 1991](https://doi.org/10.1017/cbo9780511608735), *Banach Spaces for Analysts*; [König 1986](https://doi.org/10.1007/978-3-0348-6278-3), *Eigenvalue Distribution of Compact Operators*


### Symmetric and Analytic Lebesgue Constants and Lozinski–Kharshiladze Polytorus Cube Formulas

`PaperLib.Analysis.CompactAbelianProjection.LebesgueConstant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CompactAbelianProjection/LebesgueConstant.lean) · 67 public theorems · 8 definitions · 1,443 lines

This module develops angular Haar integration on `Circle`, canonical character-spectrum embeddings from `ℤ` and `Fin n → ℤ` into `PontryaginDual Circle` and `PontryaginDual (Fin n → Circle)`, the classical symmetric and analytic Dirichlet kernels and Lebesgue constants $L_m$ and $L_m^+$ on `Circle` (identified with the Banach-space projection constants of the corresponding trigonometric polynomial subspaces via the Berman–Marcinkiewicz–Rudin formula), Fejér's quantitative two-sided logarithmic bounds and exact $\frac{4}{\pi^2}\log(m + 1)$ asymptotics, and the Lozinski–Kharshiladze anisotropic and isotropic cube formulas on `Fin n → Circle`.

**Main declarations**

- `Circle.measurePreserving_homeomorphCircle'`, `Circle.integral_haarProb_eq_intervalIntegral`, `Circle.integral_haarProb_eq_zero_two_pi`, `Circle.integral_haarProb_eq_neg_pi_pi`: angular representation of normalized Haar probability integration on `Circle`.
- `PontryaginDual.circleSpectrum`, `PontryaginDual.torusSpectrum`, `PontryaginDual.dirichletKernel_circleSpectrum_apply`, `PontryaginDual.dirichletKernel_torusSpectrum_apply`, `PontryaginDual.relativeProjectionConstant_trigPolySubmodule_circleSpectrum`, `PontryaginDual.projectionConstant_trigPolySubmodule_circleSpectrum`, `PontryaginDual.relativeProjectionConstant_trigPolySubmodule_torusSpectrum`, `PontryaginDual.projectionConstant_trigPolySubmodule_torusSpectrum`: canonical character-spectrum embeddings on `Circle` and `Fin n → Circle` and projection-constant formulas.
- `Circle.symDirichletKernel`, `Circle.analyticDirichletKernel`, `Circle.lebesgueConst`, `Circle.analyticLebesgueConst`, `Circle.lebesgueConst_eq_integral_neg_pi_pi`, `Circle.lebesgueConst_eq_integral`, `PontryaginDual.projectionConstant_symCircle`, `PontryaginDual.projectionConstant_analyticCircle`: symmetric and analytic Dirichlet kernels, Lebesgue constants, sine-quotient integral representations, and projection-constant bridges.
- `Circle.analyticDirichletKernel_two_mul`, `Circle.analyticLebesgueConst_two_mul`, `Circle.abs_analyticLebesgueConst_two_mul_add_one_sub_le`, `Circle.abs_analyticLebesgueConst_sub_lebesgueConst_div_two_le`: exact even-degree identity $L_{2m}^+ = L_m$ and odd-degree discrepancy bound $|L_{2m+1}^+ - L_m| \le 1$.
- `Circle.lebesgueConst_gt_four_div_pi_sq_mul_log`, `Circle.lebesgueConst_gt_four_div_pi_sq_mul_one_add_log`, `Circle.lebesgueConst_le_three_add_four_div_pi_sq_mul_log`, `Circle.abs_analyticLebesgueConst_sub_four_div_pi_sq_mul_log_le`, `Circle.isBounded_range_analyticLebesgueConst_sub_log`, `Circle.analyticLebesgueConst_two_mul_sub_log_gt`, `Circle.analyticLebesgueConst_two_mul_sub_log_pos`, `Circle.not_tendsto_analyticLebesgueConst_sub_log_zero`: Fejér's quantitative two-sided bounds and non-convergence of $L_m^+ - \frac{4}{\pi^2}\log(m + 1)$ to $0$.
- `Circle.tendsto_lebesgueConst_div_log`, `Circle.tendsto_analyticLebesgueConst_div_log`: exact logarithmic asymptotics $\lim_{m \to \infty} L_m / \log(m + 1) = 4 / \pi^2$ and $\lim_{m \to \infty} L_m^+ / \log(m + 1) = 4 / \pi^2$.
- `torusSymBox`, `torusAnalyticBox`, `MeasureTheory.integral_norm_torusSymBox`, `MeasureTheory.integral_norm_torusAnalyticBox`, `MeasureTheory.integral_norm_torusSymLInfBall`, `MeasureTheory.integral_norm_torusAnalyticLInfBall`, `PontryaginDual.projectionConstant_torusSymBox`, `PontryaginDual.projectionConstant_torusAnalyticBox`, `PontryaginDual.projectionConstant_torusSymLInfBall`, `PontryaginDual.projectionConstant_torusAnalyticLInfBall`, `MeasureTheory.tendsto_integral_norm_torusSymLInfBall_div_log_pow`, `MeasureTheory.tendsto_integral_norm_torusAnalyticLInfBall_div_log_pow`: Lozinski–Kharshiladze polytorus box and cube formulas and $(4 / \pi^2)^n$ asymptotics.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for symmetric and analytic Lebesgue constants and Lozinski-Kharshiladze polytorus cube formulas. (67 declarations; Trigub & Bellinsky 2004; Liflyand 2006; König 1986)

**Sources**: [Trigub & Bellinsky 2004](https://doi.org/10.1007/978-1-4020-2876-2), *Fourier Analysis and Approximation of Functions*; [Liflyand 2006](https://doi.org/10.61091/ojac-105), *Lebesgue constants of multiple Fourier series*; [König 1986](https://doi.org/10.1007/978-3-0348-6278-3), *Eigenvalue Distribution of Compact Operators*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Wojtaszczyk 1991](https://doi.org/10.1017/cbo9780511608735), *Banach Spaces for Analysts*


### Polytorus Spherical Lebesgue Constants and Szász / Bohnenblust–Hille Sidon Bounds

`PaperLib.Analysis.CompactAbelianProjection.PolytorusAsymptotics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CompactAbelianProjection/PolytorusAsymptotics.lean) · 31 public theorems · 3 definitions · 1,114 lines

This module formalizes the closed Euclidean lattice ball $J_2(\le m, n) \subseteq \mathbb{Z}^n$, Babenko's two-sided power-law spherical Lebesgue-constant theorem on $\mathbb{T}^n$ ($n \ge 2$, proved unconditionally under standard Lean axioms) with its base cases and $n = 1$ logarithmic counterexample, Szász's Sidon upper bound on $\{0, \dots, d\} \subseteq \widehat{\mathbb{T}}$ with exact small-degree values, and the Defant–Frerick–Ortega-Cerdà–Ounaïes–Seip hypercontractive Bohnenblust–Hille Sidon constant theorem on $\mathbb{T}^n$ (proved unconditionally under standard Lean axioms) together with degree-$1$ exactness and hypercontractive equivalence with degree-$(m - 1)$ analytic projection constants.

**Main declarations**

- `PontryaginDual.torusEuclideanBall`, `PontryaginDual.mem_torusEuclideanBall`, `PontryaginDual.torusEuclideanBall_subset_torusSymLInfBall`, `PontryaginDual.torusEuclideanBall_zero`, `PontryaginDual.integral_norm_torusEuclideanBall_zero`, `PontryaginDual.projectionConstant_torusEuclideanBall_zero`, `PontryaginDual.integral_norm_torusEuclideanBall_le`, `PontryaginDual.integral_norm_torusEuclideanBall_dim_one`, `PontryaginDual.not_exists_spherical_upper_bound_dim_one`: Euclidean lattice balls on `Fin n → ℤ`, base cases under standard Lean axioms, universal $(2m + 1)^{n/2}$ $L^2$ upper bound, $n = 1$ identity with `Circle.lebesgueConst`, and refutation of the $m^{(n-1)/2}$ upper bound at $n = 1$.
- `PontryaginDual.babenko_spherical_lebesgue_bounds`, `PontryaginDual.projectionConstant_torusEuclideanBall_bounds`: Babenko's two-sided $\Theta_n(m^{(n-1)/2})$ spherical Lebesgue and projection-constant bounds for $n \ge 2$.
- `PontryaginDual.analyticCircleSpectrumZero`, `PontryaginDual.sidonConstant_analyticCircleSpectrumZero_zero`, `PontryaginDual.sidonConstant_analyticCircleSpectrumZero_one`, `PontryaginDual.sidonConstant_analyticCircleSpectrumZero_elementary_bounds`, `PontryaginDual.sidonConstant_analyticCircleSpectrumZero_le_sqrt`: analytic univariate spectrum $\{0, \dots, d\}$, exact small-degree Sidon constants, elementary two-sided bounds, and Szász's $\sqrt{d}$ upper bound proved under standard Lean axioms via Fejér–Riesz.
- `PontryaginDual.sidonConstant_torusAnalyticL1Sphere_one`, `PontryaginDual.sidonConstant_torusAnalyticL1Ball_one`, `PontryaginDual.not_exists_sqrt_choose_le_sidonConstant_torusAnalyticL1Ball_one`, `PontryaginDual.choose_torusAnalyticL1Ball_pred_bounds`, `PontryaginDual.choose_succ_div_choose_le_two_pow`, `PontryaginDual.bohnenblust_hille_polytorus_sidon_bounds`, `PontryaginDual.bohnenblust_hille_polytorus_sidon_chain`, `PontryaginDual.sidonConstant_torusAnalyticL1Ball_equiv_sqrt_choose`, `PontryaginDual.sidonConstant_torusAnalyticL1Ball_equiv_integral_pred`: degree-$1$ polytorus Sidon constants, binomial comparisons, and hypercontractive Bohnenblust–Hille Sidon bounds proved under standard Lean axioms.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for polytorus spherical Lebesgue constants, Babenko lower and upper bounds, and Szasz Sidon estimates. (29 declarations; Trigub & Bellinsky 2004; Defant, Frerick, Ortega-Cerdà et al. 2011; Shapiro 1975)
- *theorem, exact match* — Verified Babenko two-sided spherical polytorus Lebesgue-constant power-law theorem in dimension at least two. (1 declaration; Babenko 1973; Liflyand 2006)
- *theorem, close match* — Relative projection constant two-sided bounds for trigonometric polynomials on Euclidean lattice balls deduced from Babenko's spherical Lebesgue-constant theorem. (1 declaration; Babenko 1973; Liflyand 2006)

**Sources**: [Trigub & Bellinsky 2004](https://doi.org/10.1007/978-1-4020-2876-2), *Fourier Analysis and Approximation of Functions*; [Defant, Frerick, Ortega-Cerdà et al. 2011](https://doi.org/10.4007/annals.2011.174.1.13), *The Bohnenblust-Hille inequality for homogeneous polynomials is hypercontractive*; [Shapiro 1975](https://doi.org/10.1016/0021-9045(75)90012-x), *Lebesgue constants for spherical partial sums*; [Babenko 1973](https://doi.org/10.1070/sm1973v020n02abeh001868), *On Summability and Convergence of Eigenfunction Expansions of a Differential Operator*; [Liflyand 2006](https://doi.org/10.61091/ojac-105), *Lebesgue constants of multiple Fourier series*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Wojtaszczyk 1991](https://doi.org/10.1017/cbo9780511608735), *Banach Spaces for Analysts*


### Hypercontractive Bohnenblust–Hille Polytorus Sidon Upper Bound

`PaperLib.Analysis.CompactAbelianProjection.PolytorusSidon` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CompactAbelianProjection/PolytorusSidon.lean) · 5 public theorems · 3 definitions · 1,434 lines

Flags: 1 formalization caveat

This module gives a self-contained proof under standard Lean axioms of the homogeneous hypercontractive $\ell_{2m/(m+1)}$ Bohnenblust–Hille inequality and the upper bound on `sidonConstant (torusSpectrum (torusAnalyticL1Ball m n))` for polytori `Fin n → Circle`:

**Main declarations**

- `PontryaginDual.evalTorusPoly`, `PontryaginDual.evalTorusPoly_def`, `PontryaginDual.evalTorusPoly_circle`: evaluation on `Fin n → ℂ` and specialization to `Fin n → Circle` of a finite analytic polynomial with frequencies in `S : Finset (Fin n → ℤ)`.
- `PontryaginDual.norm_evalTorusPoly_le_of_ball`: polydisc maximum principle on `‖u j‖ ≤ 1` via the univariate Poisson kernel on `Circle`.
- `PontryaginDual.homogeneous_polytorus_bohnenblust_hille`: hypercontractive homogeneous $\ell_{2m/(m+1)}$ Bohnenblust–Hille inequality with constant `16 ^ m`.
- `PontryaginDual.sidonConstant_torusAnalyticL1Ball_le`: hypercontractive Sidon upper bound on `torusAnalyticL1Ball m n` with explicit constant `(32 * Real.exp 1) ^ m`.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for hypercontractive Bohnenblust-Hille inequality and polytorus Sidon upper bounds. (5 declarations; Defant, Frerick, Ortega-Cerdà et al. 2011; Bohnenblust & Hille 1931; Weissler 1980)

**Sources**: [Defant, Frerick, Ortega-Cerdà et al. 2011](https://doi.org/10.4007/annals.2011.174.1.13), *The Bohnenblust-Hille inequality for homogeneous polynomials is hypercontractive*; [Bohnenblust & Hille 1931](https://doi.org/10.2307/1968255), *On the Absolute Convergence of Dirichlet Series*; [Weissler 1980](https://doi.org/10.1016/0022-1236(80)90042-7), *Logarithmic Sobolev inequalities and hypercontractive estimates on the circle*; [Wojtaszczyk 1991](https://doi.org/10.1017/cbo9780511608735), *Banach Spaces for Analysts*; [Rudin 1990](https://doi.org/10.1002/9781118165621), *Fourier Analysis on Groups*


### Hypercontractive Bohnenblust–Hille Polytorus Sidon Lower Bound

`PaperLib.Analysis.CompactAbelianProjection.PolytorusSidonLower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CompactAbelianProjection/PolytorusSidonLower.lean) · 1 public theorems · 2 definitions · 668 lines

This module gives a self-contained proof under standard Lean axioms of the Kahane–Salem–Zygmund lower bound on `sidonConstant (torusSpectrum (torusAnalyticL1Sphere m n))` for polytori `Fin n → Circle`:

**Main declarations**

- `PontryaginDual.le_sidonConstant_torusAnalyticL1Sphere`: explicit hypercontractive lower bound `500 ^ (-(m : ℤ)) * (((n : ℝ) + m) / m) ^ ((m - 1 : ℝ) / 2)` for `m ≥ 1`, `n ≥ 1`.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for Kahane-Salem-Zygmund probabilistic lower bound for polytorus Sidon constants. (1 declaration; Defant, Frerick, Ortega-Cerdà et al. 2011; Bohnenblust & Hille 1931; Rudin 1990)

**Sources**: [Defant, Frerick, Ortega-Cerdà et al. 2011](https://doi.org/10.4007/annals.2011.174.1.13), *The Bohnenblust-Hille inequality for homogeneous polynomials is hypercontractive*; [Bohnenblust & Hille 1931](https://doi.org/10.2307/1968255), *On the Absolute Convergence of Dirichlet Series*; [Rudin 1990](https://doi.org/10.1002/9781118165621), *Fourier Analysis on Groups*; [Wojtaszczyk 1991](https://doi.org/10.1017/cbo9780511608735), *Banach Spaces for Analysts*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*


### Rudin's Averaging Theorem and Minimal Equivariant Projections

`PaperLib.Analysis.CompactAbelianProjection.RudinAveraging` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CompactAbelianProjection/RudinAveraging.lean) · 20 public theorems · 1 definitions · 1,018 lines

This module formalizes Rudin's Haar-averaging theorem for bounded linear operators onto $G$-invariant closed (complete) subspaces of Banach spaces carrying strongly continuous actions of compact topological groups, together with the coincidence of relative and absolute projection constants for finite-dimensional subspaces of $C(K, \mathbb{K})$ on compact spaces $K$.

**Main declarations**

- `ContRepresentation.exists_norm_le_of_compactSpace`, `ContRepresentation.bddAbove_range_norm`, `ContRepresentation.continuous_uncurry_of_compactSpace`: Banach–Steinhaus uniform operator-norm boundedness and automatic joint continuity of strongly continuous representations of compact topological monoids/groups on Banach spaces.
- `ContRepresentation.rudinAverage`, `ContRepresentation.rudinAverage_def`, `ContRepresentation.rudinAverage_apply`, `ContRepresentation.coe_rudinAverage_apply`: Rudin's Haar-averaged continuous linear operator $Y \to_L[\mathbb{K}] X$.
- `ContRepresentation.rudinAverage_retraction`, `ContRepresentation.rudinAverage_equivariant`, `ContRepresentation.coe_rudinAverage_equivariant`, `ContRepresentation.norm_rudinAverage_le`, `ContRepresentation.norm_rudinAverage_le_of_bound`, `ContRepresentation.norm_rudinAverage_le_of_isometry`: retraction preservation, $G$-equivariance, and operator-norm bounds for `rudinAverage`.
- `ContRepresentation.norm_le_of_unique_equivariant_retraction`, `Submodule.relativeProjectionConstant_eq_of_unique_equivariant`: norm minimality of a unique $G$-equivariant retraction under an isometric action and exact evaluation `X.relativeProjectionConstant = ‖P₀‖ₑ`.
- `ContinuousMap.projectionConstant_submodule_eq_relativeProjectionConstant`: exact equality `NormedSpace.projectionConstant 𝕜 M = M.relativeProjectionConstant` for every finite-dimensional subspace $M \subseteq C(K, \mathbb{K})$ on a compact topological space $K$.
- `ContRepresentation.exists_nontrivial_rudinAverage_witness`, `ContRepresentation.exists_nontrivial_relativeProjectionConstant_eq_four_thirds`: active `[Nontrivial]` witnesses demonstrating equivariant symmetrization from a non-equivariant retraction ($\lambda = 1$ on $\ell_\infty^2(\mathbb{C})$) and exact non-unit relative projection constant ($\lambda = 4/3$ on the zero-sum hyperplane in $\ell_1^3(\mathbb{R})$).

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for Rudin Haar-averaging theorem and minimal equivariant projections on invariant subspaces. (20 declarations; Rudin 1962; Wojtaszczyk 1991; Rudin 1990)

**Sources**: [Rudin 1962](https://doi.org/10.1090/s0002-9939-1962-0138012-4), *Projections on Invariant Subspaces*; [Wojtaszczyk 1991](https://doi.org/10.1017/cbo9780511608735), *Banach Spaces for Analysts*; [Rudin 1990](https://doi.org/10.1002/9781118165621), *Fourier Analysis on Groups*; [Folland 2015](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*; [Conway 1985](https://doi.org/10.1007/978-1-4757-3828-5), *A Course in Functional Analysis*


### Sidon Spectra, Rudin–Shapiro Obstructions, and Fejér–Zadoff–Chu Monomial Bounds

`PaperLib.Analysis.CompactAbelianProjection.SidonMonomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CompactAbelianProjection/SidonMonomial.lean) · 44 public theorems · 8 definitions · 1,472 lines

This module establishes the fourth-moment, Sidon, Rudin–Shapiro, and unconditional monomial-basis estimates for finite trigonometric polynomial subspaces $C_\Lambda(G) \subseteq C(G, \mathbb{C})$ on compact commutative topological groups $G$:

1. **$\Lambda(2)$-Set & $N$-Representation Bounds, $L^1$–$L^2$–$L^4$ Interpolation, and Rudin's $\Theta(\sqrt{|\Lambda|})$ Sidon Bounds**: $\Lambda(2)$ lower bounds on $\int_G \|D_\Lambda\|\,d\mu_G$ and $\lambda_{\mathbb{C}}(C_\Lambda(G))$; polynomial $L^1$–$L^2$–$L^4$ interpolation $(\int g^2)^3 \le (\int g)^2 (\int g^4)$; exact fourth-moment fiberwise identity and $N$-representation $L^4$ bound; identity $\int_G \|D_\Lambda\|^4\,d\mu_G = E_{\mathrm{m}}[\Lambda]$; exact Sidon fourth moment $2|\Lambda|^2 - |\Lambda|$; sharp lower bound $\sqrt{|\Lambda|^2 / (2|\Lambda| - 1)}$ (for $\Lambda \neq \emptyset$) and unconditional $\sqrt{|\Lambda|/2}$ bound; and non-vacuity witnesses on `Circle`.
2. **Analytic Sidon Sets & the Rudin–Shapiro Obstruction**: `PontryaginDual.IsAnalyticSidon`, explicit $\sqrt{|\Lambda_0|}$ bound on arbitrary finite character sets, and the Rudin–Shapiro proof that `Set.univ : Set (PontryaginDual Circle)` is not an analytic Sidon set.
3. **Finite Sidon Constant, `UnconditionalSchauderBasis` Monomial Constant, and the Fejér–Zadoff–Chu $\sqrt{d/2}$ Bound**: canonical `UnconditionalSchauderBasis` structure `PontryaginDual.trigPolyUnconditionalBasis Λ` on `trigPolySubmodule Λ`, operator-norm finite Sidon constant `PontryaginDual.sidonConstant Γ`, exact `iSup` and multiplier-duality formulas `sidonConstant Γ = ‖(trigPolyUnconditionalBasis Γ).multiplier‖`, and the sharp universal Fejér–Zadoff–Chu bounds $\sqrt{d}/\sqrt{2} \le \mathrm{Sid}(\Gamma_d) \le \sqrt{d}$ on `Circle`.

**Main declarations**

- `PontryaginDual.sqrt_card_div_le_integral_norm_dirichletKernel_of_lambdaTwo`, `PontryaginDual.ofReal_sqrt_card_div_le_projectionConstant_of_lambdaTwo`: $\Lambda(2)$-set lower bounds on $\int_G \|D_\Lambda\|\,d\mu_G$ and $\lambda_{\mathbb{C}}(C_\Lambda(G))$.
- `PontryaginDual.integral_sq_pow_three_le_integral_sq_mul_integral_pow_four`: polynomial $L^1$–$L^2$–$L^4$ interpolation on $(G, \mu_G)$.
- `PontryaginDual.integral_norm_pow_four_sum_smul_toContinuousMap`, `PontryaginDual.integral_norm_pow_four_le_of_card_mul_fiber_le`, `PontryaginDual.ofReal_sqrt_card_div_sqrt_le_projectionConstant_of_card_mul_fiber_le`: exact fourth-moment fiberwise formula and $N$-representation $L^4$ and projection-constant bounds.
- `PontryaginDual.integral_norm_pow_four_dirichletKernel_eq_mulEnergy`, `PontryaginDual.integral_norm_pow_four_dirichletKernel_of_isMulSidon`, `PontryaginDual.ofReal_sqrt_div_two_mul_sub_one_le_projectionConstant_of_isMulSidon`, `PontryaginDual.ofReal_sqrt_card_div_two_le_projectionConstant_of_isMulSidon`, `PontryaginDual.circle_isMulSidon_witness`, `PontryaginDual.circle_not_isMulSidon_witness`: multiplicative-energy and Sidon fourth-moment identities, sharp and unconditional Rudin bounds, and positive/negative witnesses on `Circle`.
- `PontryaginDual.IsAnalyticSidon`, `PontryaginDual.isAnalyticSidon_coe_finset`, `PontryaginDual.not_isAnalyticSidon_univ_circle`: analytic Sidon sets, finite-set bound, and Rudin–Shapiro obstruction on $\widehat{\mathbb{T}}$.
- `PontryaginDual.trigPolyUnconditionalBasis`, `PontryaginDual.fourierCoeffL1CLM`, `PontryaginDual.sidonConstant`, `PontryaginDual.sidonConstant_eq_iSup`, `PontryaginDual.sidonConstant_eq_norm_multiplier`, `PontryaginDual.sidonConstant_eq_iSup_unimodular_multiplier`: unconditional monomial basis, finite Sidon constant, and exact multiplier duality.
- `PontryaginDual.analyticCircleSpectrum`, `PontryaginDual.sqrt_div_sqrt_two_le_sidonConstant_analyticCircleSpectrum`, `PontryaginDual.sidonConstant_analyticCircleSpectrum_bounds`: Fejér–Zadoff–Chu bounds on `Circle`.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for Sidon spectra, Rudin-Shapiro obstructions, and unconditional monomial basis estimates. (44 declarations; Brillhart, Erdős & Morton 1983; Allouche & Liardet 1991; König 1985)

**Sources**: [Brillhart, Erdős & Morton 1983](https://doi.org/10.2140/pjm.1983.107.39), *On sums of Rudin-Shapiro coefficients. II*; [Allouche & Liardet 1991](https://doi.org/10.4064/aa-60-1-1-27), *Generalized Rudin-Shapiro sequences*; [König 1985](https://doi.org/10.1007/bf02761398), *Spaces with large projection constants*; [Rudin 1990](https://doi.org/10.1002/9781118165621), *Fourier Analysis on Groups*; [Wojtaszczyk 1991](https://doi.org/10.1017/cbo9780511608735), *Banach Spaces for Analysts*


### Weissler's Hypercontractive Inequality and Polytorus Multi-Index Combinatorics

`PaperLib.Analysis.CompactAbelianProjection.Weissler` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CompactAbelianProjection/Weissler.lean) · 44 public theorems · 6 definitions · 1,480 lines

This module develops normalized Haar probability integration on `Circle` and `Fin n → Circle`, defines the six canonical symmetric and analytic multi-index spheres and balls in `Fin n → ℤ` with their exact combinatorial cardinalities, and proves Weissler's hypercontractive inequality on `Circle` and `Fin n → Circle` with explicit two-sided $L^1$ bounds for analytic spectra.

**Main declarations**

- `Circle.integral_zpow_haarProb`, `Circle.haarProb_pi_eq`, `Circle.integral_haarProb_pi_fin_succ`, `Circle.integral_haarProb_pi_prod`, `Circle.integral_haarProb_pi_prod_eq`, `Circle.integral_pi_zpow_haarProb`, `Circle.integral_norm_sq_trigPoly_pi`, `Circle.integral_norm_dirichlet_le_sqrt_card`: Haar character and product integration.
- `torusSymLInfBall`, `torusAnalyticLInfBall`, `torusSymL1Ball`, `torusSymL1Sphere`, `torusAnalyticL1Ball`, `torusAnalyticL1Sphere`, `card_torusSymLInfBall`, `card_torusAnalyticLInfBall`, `card_torusAnalyticL1Sphere`, `card_torusAnalyticL1Ball`, `choose_torusAnalyticL1Sphere_le_exp_mul_pow`, `card_torusSymL1Sphere_zero`, `card_torusSymL1Ball_eq_sum`, `card_torusSymL1Sphere`: multi-index balls, spheres, and counts.
- `Circle.weissler_one_dim`, `Circle.not_forall_weissler_gt_inv_two`, `Circle.weissler_pi`, `Circle.weissler_pi_zpow`, `Circle.analytic_l1_subset_bounds`, `Circle.torusAnalyticL1Sphere_norm_bounds`, `Circle.torusAnalyticL1Ball_norm_bounds`: univariate/multivariate Weissler inequalities, sharpness, and analytic $L^1$ bounds.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for Weissler hypercontractive inequality on the circle and polytorus multi-index combinatorics. (44 declarations; Weissler 1980; Defant, Frerick, Ortega-Cerdà et al. 2011)

**Sources**: [Weissler 1980](https://doi.org/10.1016/0022-1236(80)90042-7), *Logarithmic Sobolev inequalities and hypercontractive estimates on the circle*; [Defant, Frerick, Ortega-Cerdà et al. 2011](https://doi.org/10.4007/annals.2011.174.1.13), *The Bohnenblust-Hille inequality for homogeneous polynomials is hypercontractive*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Folland 2015](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*


