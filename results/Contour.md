# Contour

Area `PaperLib.Analysis.Contour` of DeepMind's PaperLib: 18 modules, 757 public theorems, 63 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CosecantSeries` | 10 | Mittag–Leffler Cosecant Partial-Fraction Series and Closed-Form Rational Summations |
| `GaussianSaddlePoint` | 3 | One-Dimensional Gaussian Saddle-Point Asymptotics |
| `GaussianStripShift` | 16 | Gaussian Tilted-Strip Contour Shifts and Simple-Pole Jump Evaluations |
| `HalfDiscResidue` | 123 | Upper and Lower Half-Disc Contours, Residue Theorems, and Jordan Decay |
| `Hankel` | 84 | Hankel Contours, Exponential-Power Estimates, and Strip Substitutions |
| `HankelGamma` | 22 | Branch-Cut Hankel Contour Integrals and Reciprocal Gamma Representations |
| `HigherOrderPole` | 30 | Higher-Order Pole Residue Calculus, Analytic Multipliers, and Quotient Formulas |
| `MellinBarnes` | 87 | Mellin--Barnes Contour Integrals and Linear Substitutions |
| `MellinBarnesDeform` | 28 | Mellin--Barnes Contour Deformation and Residue Series |
| `RectangularResidue` | 23 | Rectangular Contour Residue Calculus, Horizontal-Strip Shifts, and Periodic Strip Integrals |
| `ResidueAtInfty` | 72 | Residue at Infinity, Global Residue Sum on the Riemann Sphere, and Partial Fractions |
| `SectorIntegral` | 29 | Cauchy's Theorem on Circular Sectors and Fresnel Contour Rotation |
| `SemicircularResidue` | 59 | Left-Semicircular Contour and Residue Theorem |
| `SeriesSummation` | 31 | Contour Summation of Bilateral and Alternating Infinite Series |
| `SimplePoleArc` | 26 | Simple-Pole Circular Arc Integrals and Indentation Limits |
| `SimplePoleKernel` | 58 | Simple-Pole Cyclotomic Kernels, Isolating Radii, and Polycircle Integrals |
| `TiltedLineIntegral` | 28 | Tilted-Line Contour Integrals and Complex Gaussian Evaluations |
| `WeightedArgument` | 28 | Generalized Weighted Argument Principle and Analytic Bürmann–Lagrange Inversion |

### Mittag–Leffler Cosecant Partial-Fraction Series and Closed-Form Rational Summations

`PaperLib.Analysis.Contour.CosecantSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Contour/CosecantSeries.lean) · 10 public theorems · 0 definitions · 640 lines

Building on the half-integer square contour summation theorems of `PaperLib.Analysis.Contour.SeriesSummation`, this module establishes:

1. **Mittag–Leffler cosecant partial-fraction expansion**: paired absolutely convergent `HasSum` and `tsum` representations of $\frac{\pi}{\sin(\pi w)}$ over $\mathbb{N}_+$ for $w \in \mathbb{C} \setminus \mathbb{Z}$, symmetric conditional convergence over $[-N, N]$, and failure of unconditional summability of $n \mapsto \frac{(-1)^n}{w - n}$ on $\mathbb{Z}$.
2. **Closed-form rational series evaluations**: exact hyperbolic evaluations of $\sum_{n \in \mathbb{Z}} \frac{1}{n^2 + a^2} = \frac{\pi \cosh(\pi a)}{a \sinh(\pi a)}$ and $\sum_{n \in \mathbb{Z}} \frac{(-1)^n}{n^2 + a^2} = \frac{\pi}{a \sinh(\pi a)}$ for all real $a > 0$.

**Main declarations**

- `TauCeti.Contour.hasSum_neg_one_pow_mul_one_div_sub_add_one_div_add`, `TauCeti.Contour.hasSum_neg_one_pow_mul_two_mul_div_sq_sub_sq`, `TauCeti.Contour.pi_div_sin_pi_mul_eq_inv_add_tsum`, `TauCeti.Contour.pi_div_sin_pi_mul_eq_inv_add_tsum_two_mul_div_sq_sub_sq`
- `TauCeti.Contour.tendsto_sum_Icc_neg_one_zpow_div_sub_pi_div_sin`, `TauCeti.Contour.not_summable_int_neg_one_zpow_div_sub`
- `TauCeti.Contour.hasSum_int_inv_sq_add_sq`, `TauCeti.Contour.tsum_int_inv_sq_add_sq`, `TauCeti.Contour.hasSum_int_neg_one_zpow_div_sq_add_sq`, `TauCeti.Contour.tsum_int_neg_one_zpow_div_sq_add_sq`

**Literature-linked results**

- *theorem, exact match* — Proves Mittag–Leffler partial-fraction cosecant series π/sin(πz) and derived inverse-square rational summations. (10 declarations; Conway 1978; Whittaker & Watson 1996)

**Sources**: [Remmert 1991](https://doi.org/10.1007/978-1-4612-0939-3), *Theory of Complex Functions*; [Conway 1978](https://doi.org/10.1007/978-1-4612-6313-5), *Functions of One Complex Variable I*; [Whittaker & Watson 1996](https://doi.org/10.1017/9781009004091), *A Course of Modern Analysis*


### One-Dimensional Gaussian Saddle-Point Asymptotics

`PaperLib.Analysis.Contour.GaussianSaddlePoint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Contour/GaussianSaddlePoint.lean) · 3 public theorems · 0 definitions · 342 lines

One-dimensional Gaussian saddle-point expansions with quantitative $O(n^{-3/2})$ remainders on both $\mathbb{R}$ and the $\pi / 4$-tilted contour $C_{\pi / 4}$, proved from local quadratic Taylor estimates around $0$ and global exponential growth bounds.

**Main declarations**

- `Contour.isBigO_integral_mul_cexp_neg_mul_sq_sub`
- `Contour.isBigO_tiltedLineIntegral_mul_cexp_neg_sq_sub`
- `Contour.isBigO_tiltedLineIntegral_cexp_witness`

**Literature-linked results**

- *theorem, close match* — Proves quantitative O(n^{-3/2}) Gaussian saddle-point asymptotic remainder estimates on ℝ and tilted contours. (3 declarations; Wong 2001; Flajolet & Sedgewick 2009)

**Sources**: [Copson 1965](https://doi.org/10.1017/cbo9780511526121), *Asymptotic Expansions*; [Wong 2001](https://doi.org/10.1137/1.9780898719260), *Asymptotic Approximations of Integrals*; [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*


### Gaussian Tilted-Strip Contour Shifts and Simple-Pole Jump Evaluations

`PaperLib.Analysis.Contour.GaussianStripShift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Contour/GaussianStripShift.lean) · 16 public theorems · 1 definitions · 764 lines

Complex-analytic contour-shift infrastructure for meromorphic functions along tilted strips $S_\theta(y_1, y_2)$ (`Contour.tiltedStrip`):

- Cauchy shift invariance (`Contour.tiltedLineIntegral_eq_of_differentiableOn_strip`) across closed tilted strips for holomorphic integrands with integrable boundary lines and uniform horizontal tail decay;
- the universal simple-pole Gaussian kernel `Contour.gaussPoleKernel c p z = exp (-c (z - p)^2 / i) / (z - p)`, its exact $2\pi\mathrm{i}$ jump across the origin and shifted poles $\mathrm{i} p$, and its $\mp \pi\mathrm{i}$ half-residue evaluations;
- the general tilted-strip residue shift theorem (`Contour.tiltedLineIntegral_shift_eq_add_sum_residues`, `Contour.tiltedLineIntegral_shift_eq_sub_sum_residues`) for functions regularized by finitely many simple poles on the imaginary axis, together with a Riemann removable-singularity helper.

**Main declarations**

- `Contour.tiltedLineIntegral_eq_of_differentiableOn_strip`
- `Contour.gaussPoleKernel`, `Contour.gaussPoleKernel_def`, `Contour.gaussPoleKernel_zero_neg`, `Contour.gaussPoleKernel_eq_sub`
- `Contour.integrable_tilted_gaussPoleKernel`, `Contour.tiltedLineIntegral_gaussPoleKernel_sub`, `Contour.tiltedLineIntegral_gaussPoleKernel_pos`, `Contour.tiltedLineIntegral_gaussPoleKernel_neg`, `Contour.tiltedLineIntegral_gaussPoleKernel_shift_sub`
- `Contour.differentiableAt_sub_gaussPoleKernel_of_simple_pole`, `Contour.exists_differentiableOn_sub_sum_gaussPoleKernel`, `Contour.tiltedLineIntegral_shift_eq_add_sum_residues`, `Contour.tiltedLineIntegral_shift_eq_sub_sum_residues`
- `Contour.tiltedLineIntegral_gaussPoleKernel_one_pos`, `Contour.tiltedLineIntegral_gaussPoleKernel_one_neg`, `Contour.tiltedLineIntegral_gaussPoleKernel_neg_one_ne_one`

**Literature-linked results**

- *theorem, close match* — Proves tilted-strip contour invariance and explicit simple-pole residue jump formulas for Gaussian integrals. (16 declarations; Wong 2001; Remmert 1991)

**Sources**: [Conway 1978](https://doi.org/10.1007/978-1-4612-6313-5), *Functions of One Complex Variable I*; [Wong 2001](https://doi.org/10.1137/1.9780898719260), *Asymptotic Approximations of Integrals*; [Remmert 1991](https://doi.org/10.1007/978-1-4612-0939-3), *Theory of Complex Functions*


### Upper and Lower Half-Disc Contours, Residue Theorems, and Jordan Decay

`PaperLib.Analysis.Contour.HalfDiscResidue` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Contour/HalfDiscResidue.lean) · 123 public theorems · 9 definitions · 1,365 lines

For a real center `c : ℝ` and radius `R > 0`, translating and conjugating `halfDiscBoundary R` yields two closed piecewise-`C¹` boundary contours sharing the **same** left-to-right horizontal diameter `t ↦ c + t` (`t ∈ [-R, R]`):

- `upperHalfDiscBoundary c R t := (c : ℂ) + halfDiscBoundary R t`, closing counterclockwise via `θ ↦ c + R * exp (θ * i)` (`θ ∈ [0, π]`) around `closedUpperHalfDisc c R`;
- `lowerHalfDiscBoundary c R t := (c : ℂ) + star (halfDiscBoundary R t)`, closing **clockwise** via `θ ↦ c + R * exp (-θ * i)` (`θ ∈ [0, π]`) around `closedLowerHalfDisc c R`.

**Main declarations**

- `openUpperHalfDisc`, `closedUpperHalfDisc`, `openLowerHalfDisc`, `closedLowerHalfDisc`: open and closed upper/lower half-discs and topological API.
- `upperHalfDiscBoundary`, `lowerHalfDiscBoundary`: upper (counterclockwise) and lower (clockwise) piecewise-`C¹` boundary immersions on `[-R, R + π]`.
- `horizSegmentIntegral`, `upperSemicircleIntegral`, `lowerSemicircleIntegral`: shared horizontal segment integral and upper/lower semicircle integrals.
- `windingNumber_upperHalfDiscBoundary_eq_one`, `isNullHomologous_upperHalfDiscBoundary`, `windingNumber_lowerHalfDiscBoundary_eq_neg_one`, `isNullHomologous_lowerHalfDiscBoundary`: winding numbers and null-homology.
- `integral_upperHalfDiscBoundary_eq_add`, `integral_lowerHalfDiscBoundary_eq_add`: exact splitting.
- `upperSemicircular_contour_residue_theorem`, `upperSemicircular_contour_residue_theorem_div`, `upperSemicircular_contour_integral_eq_zero`, `lowerSemicircular_contour_residue_theorem`, `lowerSemicircular_contour_residue_theorem_div`, `lowerSemicircular_contour_integral_eq_zero`: upper and lower half-disc residue theorems and pole-free corollaries.
- `norm_upperSemicircleIntegral_exp_mul_le`, `tendsto_upperSemicircleIntegral_exp_mul_nhds_zero`, `norm_lowerSemicircleIntegral_exp_mul_le`, `tendsto_lowerSemicircleIntegral_exp_mul_nhds_zero`, `norm_upperSemicircleIntegral_le`, `norm_lowerSemicircleIntegral_le`, `tendsto_upperSemicircleIntegral_of_tendsto_mul_atTop`, `tendsto_lowerSemicircleIntegral_of_tendsto_mul_atTop`: Jordan decay and `ML` arc vanishing.
- `upperSemicircular_witness_interior_pole`, `upperSemicircular_witness_exterior_pole`, `lowerSemicircular_witness_interior_pole`, `lowerSemicircular_witness_exterior_pole`, `upperSemicircleIntegral_exp_div_tendsto_zero`, `lowerSemicircleIntegral_exp_div_tendsto_zero`, `upperSemicircleIntegral_inv_sub_eq_pi_mul_I`: interior/exterior and Jordan separation witnesses.

**Literature-linked results**

- *theorem, close match* — Establishes winding numbers, residue theorems on upper/lower half-discs, Jordan-type exponential decay, and pole witnesses. (123 declarations; Conway 1978; Whittaker & Watson 1996)

**Sources**: [Remmert 1991](https://doi.org/10.1007/978-1-4612-0939-3), *Theory of Complex Functions*; [Conway 1978](https://doi.org/10.1007/978-1-4612-6313-5), *Functions of One Complex Variable I*; [Whittaker & Watson 1996](https://doi.org/10.1017/9781009004091), *A Course of Modern Analysis*


### Hankel Contours, Exponential-Power Estimates, and Strip Substitutions

`PaperLib.Analysis.Contour.Hankel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Contour/Hankel.lean) · 84 public theorems · 21 definitions · 1,013 lines

Hankel contour geometry, oriented Banach-space contour integrals along full and radially truncated Hankel contours with arbitrary cutoff radius $R$, exponential-power contour estimates, logarithmic upper and lower sharpness bounds, and the Cauchy circle-to-vertical-strip change of variables at arbitrary abscissa $\sigma$, built on `Complex.openSector` and `Complex.closedSector` (`PaperLib.Analysis.SectorialCalculus.Sector`) under standard Lean axioms.

**Main declarations**

- `PaperLib.Complex.puncturedSector`, `PaperLib.Complex.closedTruncatedSector`, `PaperLib.Complex.hankelContour`, `PaperLib.Complex.truncatedHankelContour`, `PaperLib.Complex.tailHankelContour`: punctured sectors, Hankel contours, and radial truncation/tail decompositions with parameterizations `PaperLib.Complex.hankelRayPoint`, `PaperLib.Complex.hankelArcPoint`, `PaperLib.Complex.hankelRayTangent`, and `PaperLib.Complex.hankelArcTangent`.
- `PaperLib.Complex.hankelContourIntegral`, `PaperLib.Complex.truncatedHankelContourIntegral`, `PaperLib.Complex.tailHankelContourIntegral`, `PaperLib.Complex.hankelContourArcIntegral`, `PaperLib.Complex.truncatedHankelContourArcIntegral`, `PaperLib.Complex.tailHankelContourArcIntegral`, `PaperLib.Complex.IsHankelContourIntegrable`, `PaperLib.Complex.IsTruncatedHankelContourIntegrable`: oriented contour integrals, scalar arclength integrals, linearity, splitting, norm-by-arclength bounds, and positive/negative integrability witnesses.
- `PaperLib.Complex.integral_Ioi_exp_mul_inv_tail_le`, `PaperLib.Complex.integral_Ioi_exp_mul_inv_sq_tail_le`, `PaperLib.Complex.integral_Ioi_exp_mul_inv_cube_tail_le`, `PaperLib.Complex.hankelContourArcIntegral_exp_mul_rpow_le`, `PaperLib.Complex.hankelContourArcIntegral_exp_mul_rpow_rescaled_le`, `PaperLib.Complex.truncatedHankelContourArcIntegral_exp_mul_norm_le`, `PaperLib.Complex.truncatedHankelContourArcIntegral_exp_mul_norm_le_of_mul_le`, `PaperLib.Complex.truncatedHankelContourArcIntegral_exp_le`, `PaperLib.Complex.truncatedHankelContourArcIntegral_exp_mul_inv_norm_le`, `PaperLib.Complex.truncatedHankelContourArcIntegral_exp_mul_inv_norm_le_log`, `PaperLib.Complex.integral_Icc_exp_mul_inv_ge_log`: tail ray estimates, fixed/rescaled full and truncated Hankel contour bounds, and logarithmic sharpness.
- `PaperLib.Complex.verticalStripPoint`, `PaperLib.Complex.cauchyCirclePoint`, `PaperLib.Complex.cauchyCircleIntegral`, `PaperLib.Complex.verticalStripContourIntegral`, `PaperLib.Complex.cauchyCircleIntegral_eq_verticalStripContourIntegral`: Cauchy circle to vertical strip substitution at arbitrary abscissa $\sigma$.

**Literature-linked results**

- *theorem, close match* — Proves Hankel contour integral representations, radial tail and truncated exponential-power estimates, logarithmic sharpness, and the Cauchy circle-to-strip change of variables. (84 declarations; Haase 2006; Lunardi 1995; Engel & Nagel 2000)

**Sources**: [Pazy 1983](https://doi.org/10.1007/978-1-4612-5561-1), *Semigroups of Linear Operators and Applications to Partial Differential Equations*; [Haase 2006](https://doi.org/10.1007/3-7643-7698-8), *The Functional Calculus for Sectorial Operators*; [Lunardi 1995](https://doi.org/10.1007/978-3-0348-0557-5), *Analytic Semigroups and Optimal Regularity in Parabolic Problems*; [Arendt, Batty, Hieber & Neubrander 2001](https://doi.org/10.1007/978-3-0348-5075-9), *Vector-valued Laplace Transforms and Cauchy Problems*; [Engel & Nagel 2000](https://doi.org/10.1007/b97696), *One-Parameter Semigroups for Linear Evolution Equations*


### Branch-Cut Hankel Contour Integrals and Reciprocal Gamma Representations

`PaperLib.Analysis.Contour.HankelGamma` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Contour/HankelGamma.lean) · 22 public theorems · 2 definitions · 1,462 lines

This module develops oriented branch-cut Hankel contour integrals around $(-\infty, 0]$ for two-argument integrands $G(t, w)$ tracking both the complex point $t$ and the logarithmic branch coordinate $w = \mathrm{Log}\,t$ along the upper and lower banks of the negative real axis and the circular arc $|t| = \kappa$.

**Main declarations**

- `Complex.hankelBranchIntegral`: oriented branch-cut Hankel contour integral $\int_{\mathcal{H}(\kappa)} G(t, \mathrm{Log}\,t)\,dt$ of inner radius $\kappa > 0$.
- `Complex.IsHankelBranchIntegrable`: branchwise Bochner integrability predicate on $\mathcal{H}(\kappa)$, with linearity, congruence, and scaling lemmas.
- `Complex.hankelBranchIntegral_eq_of_differentiableOn`, `Complex.isHankelBranchIntegrable_iff_of_differentiableOn`: Cauchy $\kappa$-invariance and integrability transfer via polar-coordinate Fubini and 1D FTC on $[\log \kappa_1, \log \kappa_2] \times [-\pi, \pi]$.
- `Complex.hankelBranchIntegral_cpow_mul_exp`, `Complex.hankelBranchIntegral_cpow_mul_exp_one`: $\int_{\mathcal{H}(\kappa)} t^{s - 1} e^{a t}\,dt = \frac{2\pi i}{\Gamma(1 - s) a^s}$ for all $\mathrm{Re}(a) > 0$, $s \in \mathbb{C}$, and $\kappa > 0$.
- `Complex.hankelBranchIntegral_cpow_mul_exp_log`: $\int_{\mathcal{H}(\kappa)} t^{m - 1} (\mathrm{Log}\,t) e^{a t}\,dt = \frac{2\pi i (-1)^m (m - 1)!}{a^m}$ for all $m \ge 1$, $\mathrm{Re}(a) > 0$, and $\kappa > 0$.
- `Complex.hankelBranchIntegral_inv`, `Complex.not_isHankelBranchIntegrable_const`: concrete evaluation and sharpness witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves Hankel's branch-cut contour representation for the reciprocal Gamma function and logarithmic refinements. (22 declarations; Whittaker & Watson 1996; Paris & Kaminski 2001)

**Sources**: [Wong 2001](https://doi.org/10.1137/1.9780898719260), *Asymptotic Approximations of Integrals*; [Whittaker & Watson 1996](https://doi.org/10.1017/9781009004091), *A Course of Modern Analysis*; [Paris & Kaminski 2001](https://doi.org/10.1017/cbo9780511546662), *Asymptotics and Mellin-Barnes Integrals*


### Higher-Order Pole Residue Calculus, Analytic Multipliers, and Quotient Formulas

`PaperLib.Analysis.Contour.HigherOrderPole` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Contour/HigherOrderPole.lean) · 30 public theorems · 0 definitions · 595 lines

Removable cofactor extensions, direct punctured iterated-derivative limit formulas, analytic multiplier rules at simple poles, and higher-order denominator quotient formulas for `TauCeti.Contour.residue` on complex Banach spaces `E`, building on `TauCeti.Analysis.Contour.Residue.Basic`, `TauCeti.Analysis.Contour.Residue.SimplePole`, `TauCeti.Analysis.Contour.Residue.Quotient`, and `TauCeti.Analysis.Contour.Residue.LogDeriv`.

**Main declarations**

- `ContinuousLinearMap.map_residue`, `TauCeti.Contour.residue_comp_continuousLinearMap`: commutation of continuous `ℂ`-linear maps between Banach spaces with `TauCeti.Contour.residue`.
- `TauCeti.Contour.exists_analyticAt_eventuallyEq_pow_sub_smul`, `TauCeti.Contour.eventuallyEq_of_analyticAt_pow_sub_smul`, `TauCeti.Contour.residue_eq_of_analyticAt_eventuallyEq_pow_sub_smul`: existence, germ uniqueness, and residue evaluation for the analytic cofactor `G` of `(z - z₀) ^ m • f z`.
- `TauCeti.Contour.tendsto_iteratedDeriv_pow_sub_smul_nhdsNE`, `TauCeti.Contour.tendsto_iteratedDeriv_pow_sub_mul_nhdsNE`, `TauCeti.Contour.residue_eq_of_tendsto_iteratedDeriv_pow_sub_smul`, `TauCeti.Contour.residue_eq_of_tendsto_iteratedDeriv_pow_sub_mul`: direct punctured iterated-derivative limit formulas and converse evaluation rules for poles of order at most `m`.
- `TauCeti.Contour.exists_tendsto_pow_sub_smul_nhdsNE`, `TauCeti.Contour.analyticAt_update_pow_sub_smul`, `TauCeti.Contour.residue_eq_iteratedDeriv_update_pow_sub_smul`: analyticity and residue formula for the point-updated cofactor `Function.update (fun z ↦ (z - z₀) ^ m • f z) z₀ L₀`.
- `TauCeti.Contour.residue_analyticAt_smul_of_neg_one_le_order`, `TauCeti.Contour.residue_smul_analyticAt_of_neg_one_le_order`, `TauCeti.Contour.residue_analyticAt_mul_of_neg_one_le_order`, `TauCeti.Contour.residue_mul_analyticAt_of_neg_one_le_order`, `TauCeti.Contour.residue_logDeriv_smul_eq_meromorphicOrderAt_smul`, `TauCeti.Contour.residue_mul_logDeriv_eq_meromorphicOrderAt_mul`: analytic scalar/vector multiplier rules at an at-most-simple pole and weighted logarithmic-derivative residues.
- `TauCeti.Contour.exists_analyticAt_pow_sub_mul_of_iteratedDeriv_eq_zero`, `TauCeti.Contour.meromorphicOrderAt_div_of_iteratedDeriv_eq_zero`, `TauCeti.Contour.neg_le_meromorphicOrderAt_div_of_iteratedDeriv_eq_zero`, `TauCeti.Contour.meromorphicOrderAt_div_eq_neg_of_iteratedDeriv_eq_zero`, `TauCeti.Contour.cofactor_ne_zero_of_eventuallyEq_pow_sub_mul`, `TauCeti.Contour.residue_div_eq_of_eventuallyEq_pow_sub_mul`: cofactor factorization, meromorphic order, and residue formula for quotients `g / h` at an `m`-fold zero of `h`.
- `TauCeti.Contour.residue_div_of_double_zero`, `TauCeti.Contour.residue_div_of_double_zero_sub`, `TauCeti.Contour.residue_inv_of_double_zero`: explicit double-zero denominator formulas (`m = 2`).
- `TauCeti.Contour.residue_inv_exp_sub_one_sub_id_zero`, `TauCeti.Contour.residue_inv_exp_sub_one_sub_id_zero_ne_zero`, `TauCeti.Contour.residue_inv_sq_zero`: nontrivial double-pole residue separation witnesses.

**Literature-linked results**

- *theorem, close match* — Proves Banach-space higher-order pole residue formulas via iterated derivatives, analytic multipliers, and quotient rules. (30 declarations; Remmert 1991; Conway 1995)

**Sources**: [Conway 1973](https://doi.org/10.1007/978-1-4615-9972-2), *Functions of One Complex Variable*; [Remmert 1991](https://doi.org/10.1007/978-1-4612-0939-3), *Theory of Complex Functions*; [Conway 1995](https://doi.org/10.1007/978-1-4612-0817-4), *Functions of One Complex Variable II*


### Mellin--Barnes Contour Integrals and Linear Substitutions

`PaperLib.Analysis.Contour.MellinBarnes` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Contour/MellinBarnes.lean) · 87 public theorems · 7 definitions · 923 lines

Oriented Banach-space-valued Mellin--Barnes contour integrals $\int_{\Gamma} F(s)\,ds$ along a three-piece contour $\Gamma = \Gamma(c, \varphi_1, \varphi_2, \theta_1, \theta_2)$ consisting of an incoming lower ray $r \mapsto (c + i\varphi_1) + r e^{i\theta_1}$, a middle vertical segment $y \mapsto c + i y$ ($y \in [\varphi_1, \varphi_2]$), and an outgoing upper ray $r \mapsto (c + i\varphi_2) + r e^{i\theta_2}$ ($r \in (0, \infty)$), together with vertical and loop specializations, inverse Mellin bridges, linear substitutions ($s \mapsto -s$, $s \mapsto s + \sigma$, $s \mapsto k s$ for $k > 0$), and concrete evaluation witnesses.

**Main declarations**

- `Complex.mellinBarnesRayPoint`, `Complex.mellinBarnesRayTangent`, `Complex.mellinBarnesContourIntegral`, `Complex.mellinBarnesVertical`, `Complex.mellinBarnesLeftLoop`, `Complex.mellinBarnesRightLoop`, `Complex.mellinBarnesIntegrable`
- `Complex.mellinBarnesIntegrable_period`, `Complex.mellinBarnesContourIntegral_period`, `Complex.norm_mellinBarnesContourIntegral_le`, `ContinuousLinearMap.map_mellinBarnesContourIntegral`
- `Complex.mellinBarnesIntegrable_vertical_iff`, `Complex.mellinBarnesVertical_eq_integral`, `Complex.div_two_pi_I_mellinBarnesVertical_eq_holomorphicMellinInv`, `Complex.div_two_pi_I_mellinBarnesVertical_eq_mellinInv`
- `Complex.mellinBarnesIntegrable_comp_neg_iff`, `Complex.mellinBarnesContourIntegral_comp_neg`, `Complex.mellinBarnesVertical_comp_neg`, `Complex.mellinBarnesLeftLoop_comp_neg`, `Complex.mellinBarnesRightLoop_comp_neg`, `Complex.mellinBarnesIntegrable_comp_add_iff`, `Complex.mellinBarnesContourIntegral_comp_add`, `Complex.mellinBarnesVertical_comp_add`, `Complex.mellinBarnesLeftLoop_comp_add`, `Complex.mellinBarnesRightLoop_comp_add`, `Complex.mellinBarnesIntegrable_comp_mul_iff`, `Complex.smul_mellinBarnesContourIntegral_comp_mul`, `Complex.smul_mellinBarnesVertical_comp_mul`, `Complex.smul_mellinBarnesLeftLoop_comp_mul`, `Complex.smul_mellinBarnesRightLoop_comp_mul`
- `Complex.mellinBarnesIntegrable_vertical_exp_sq`, `Complex.mellinBarnesVertical_exp_sq`, `Complex.not_mellinBarnesIntegrable_vertical_const_one`

**Literature-linked results**

- *theorem, close match* — Proves linearity, periodicity, scaling substitutions, and holomorphic Mellin inversion identities for Mellin–Barnes integrals. (87 declarations; Paris & Kaminski 2001; Flajolet, Gourdon & Dumas 1995)

**Sources**: [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*; [Paris & Kaminski 2001](https://doi.org/10.1017/cbo9780511546662), *Asymptotics and Mellin-Barnes Integrals*; [Flajolet, Gourdon & Dumas 1995](https://doi.org/10.1016/0304-3975(95)00002-e), *Mellin transforms and asymptotics: Harmonic sums*


### Mellin--Barnes Contour Deformation and Residue Series

`PaperLib.Analysis.Contour.MellinBarnesDeform` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Contour/MellinBarnesDeform.lean) · 28 public theorems · 0 definitions · 1,278 lines

Cauchy strip invariance, star-convex ray-angle and quarter-plane contour deformations for Banach-space-valued Mellin--Barnes contour integrals, together with finite vertical-strip residue shifts and infinite rectangular exhaustion residue theorems for `Complex.mellinBarnesLeftLoop` and `Complex.mellinBarnesRightLoop`.

**Main declarations**

- `Complex.mellinBarnesVertical_eq_of_differentiableOn_uIcc_seq`, `Complex.mellinBarnesVertical_eq_of_differentiableOn_strip`, `Complex.mellinBarnesVertical_eq_of_differentiableOn_strip_of_bound`
- `Complex.mellinBarnesIntegrable_vertical_heights`, `Complex.mellinBarnesRayIntegral_eq_of_starConvex`, `Complex.mellinBarnesRayIntegral_eq_of_starConvex_bound`, `Complex.mellinBarnesContourIntegral_eq_of_ray_deform`, `Complex.mellinBarnesContourIntegral_eq_vertical_of_starConvex`, `Complex.mellinBarnesVertical_eq_leftLoop_of_quarterPlanes`, `Complex.mellinBarnesVertical_eq_neg_rightLoop_of_quarterPlanes`, `Complex.mellinBarnesRightLoop_eq_neg_vertical_of_quarterPlanes`
- `Complex.integral_rectBoundary_eq_two_pi_I_mul_sum_residue`, `Complex.mellinBarnesVertical_sub_eq_two_pi_I_mul_sum_residue_seq`, `Complex.mellinBarnesVertical_sub_eq_two_pi_I_mul_sum_residue`, `Complex.mellinBarnesVertical_sub_eq_two_pi_I_mul_residue`
- `Complex.tendsto_sum_residue_mellinBarnesLeftLoop`, `Complex.tendsto_sum_range_residue_mellinBarnesLeftLoop`, `Complex.hasSum_residue_mellinBarnesLeftLoop`, `Complex.mellinBarnesLeftLoop_eq_two_pi_I_mul_tsum_residue`
- `Complex.tendsto_sum_residue_mellinBarnesRightLoop`, `Complex.tendsto_sum_range_residue_mellinBarnesRightLoop`, `Complex.hasSum_residue_mellinBarnesRightLoop`, `Complex.mellinBarnesRightLoop_eq_two_pi_I_mul_tsum_residue`
- `Complex.residue_cexp_sq_div_zero`, `Complex.mellinBarnesVertical_cexp_sq_div_sub`, `Complex.mellinBarnesVertical_one_cexp_sq_div`, `Complex.mellinBarnesVertical_pos_cexp_sq_div`, `Complex.mellinBarnesLeftLoop_cexp_div`

**Literature-linked results**

- *theorem, close match* — Proves Cauchy strip shifting, star-convex ray deformations, and convergent infinite residue-series expansions for Mellin–Barnes contours. (28 declarations; Paris & Kaminski 2001; Flajolet, Gourdon & Dumas 1995)

**Sources**: [Wong 2001](https://doi.org/10.1137/1.9780898719260), *Asymptotic Approximations of Integrals*; [Paris & Kaminski 2001](https://doi.org/10.1017/cbo9780511546662), *Asymptotics and Mellin-Barnes Integrals*; [Flajolet, Gourdon & Dumas 1995](https://doi.org/10.1016/0304-3975(95)00002-e), *Mellin transforms and asymptotics: Harmonic sums*


### Rectangular Contour Residue Calculus, Horizontal-Strip Shifts, and Periodic Strip Integrals

`PaperLib.Analysis.Contour.RectangularResidue` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Contour/RectangularResidue.lean) · 23 public theorems · 0 definitions · 654 lines

Counterclockwise rectangular contour residue formulas on `Complex.Rectangle z w`, horizontal-strip contour-shifting theorems as vertical segments at `±R` vanish, imaginary-periodic strip integral evaluations via multiplication by `z`, affine and parity rules for `TauCeti.Contour.residue`, and explicit residue formulas at squared simple zeros of the denominator, under standard Lean axioms.

**Main declarations**

- `Complex.contourIntegral_rectBoundary_eq_two_pi_I_sum_residue`, `Complex.edgeIntegral_rectBoundary_eq_two_pi_I_sum_residue`, `Complex.edgeIntegral_rectBoundary_eq_two_pi_I_sum_residue_of_mem_interior`.
- `Complex.tendsto_verticalSegment_atTop_zero_of_bound`, `Complex.tendsto_verticalSegment_atBot_zero_of_bound`, `Complex.tendsto_verticalSegment_neg_atTop_zero_of_bound`, `Complex.integral_horizontal_shift_eq_two_pi_I_sum_residue`, `Complex.integral_horizontal_shift_eq_integral_of_differentiableOn`.
- `Complex.integrable_horizontalLine_of_strip_exp_decay`, `Complex.two_pi_I_mul_sum_residue_mul_id_periodic_strip`, `Complex.integral_periodic_strip_eq_neg_div_mul_sum_residue`.
- `Complex.residue_comp_mul_add`, `Complex.residue_comp_add_right`, `Complex.residue_comp_neg`, `Complex.residue_even_add_neg_eq_zero`, `Complex.residue_even_zero_eq_zero`, `Complex.residue_mul_id_even_neg`, `Complex.residue_div_sq_of_simple_zero`, `Complex.residue_inv_sq_of_simple_zero`, `Complex.residue_id_div_sinh_sq_zero`, `Complex.residue_one_div_sinh_sq_zero`, `Complex.residue_id_div_cosh_sq_pi_div_two_I`, `Complex.integral_one_div_cosh_sq_eq_two`.

**Literature-linked results**

- *theorem, close match* — Proves rectangular residue formulas, horizontal strip shifts, periodic strip integrals, and explicit sech² evaluations. (23 declarations; Conway 1978; Remmert 1991)

**Sources**: [Whittaker & Watson 1996](https://doi.org/10.1017/9781009004091), *A Course of Modern Analysis*; [Conway 1978](https://doi.org/10.1007/978-1-4612-6313-5), *Functions of One Complex Variable I*; [Remmert 1991](https://doi.org/10.1007/978-1-4612-0939-3), *Theory of Complex Functions*


### Residue at Infinity, Global Residue Sum on the Riemann Sphere, and Partial Fractions

`PaperLib.Analysis.Contour.ResidueAtInfty` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Contour/ResidueAtInfty.lean) · 72 public theorems · 3 definitions · 969 lines

Flags: 1 formalization caveat

On $\widehat{\mathbb{C}} = \mathbb{C} \cup \{\infty\}$, the coordinate $w = z^{-1}$ pulls $f(z)\,dz$ back to $-w^{-2} f(w^{-1})\,dw$ near $w = 0$. This module develops meromorphicity and residues at infinity for maps $f : \mathbb{C} \to E$ into a complex normed space $E$ (complete when Cauchy integration or Laurent extraction is invoked), proves chart agreement with the Riemann-sphere $1$-form residue on `OnePoint ℂ`, evaluates exterior circle integrals around $\infty$, proves the Banach-valued global zero-sum of residues on $\widehat{\mathbb{C}}$, and derives the Liouville–Laurent partial-fraction decomposition under polynomial growth.

**Main declarations**

- `TauCeti.Contour.MeromorphicAtInfty`, `TauCeti.Contour.residueAtInfty`: meromorphicity and analytic residue of $f : \mathbb{C} \to E$ at infinity.
- `ContinuousLinearMap.map_residueAtInfty`: commutation of continuous complex-linear maps between Banach spaces with `residueAtInfty`.
- `TauCeti.Contour.residueAtInfty_zpow_smul`, `TauCeti.Contour.residueAtInfty_polynomial_eval`, `TauCeti.Contour.meromorphicAtInfty_and_residueAtInfty_eq_zero_of_norm_sq_mul_le`: monomial, polynomial, and $O(\|z\|^{-2})$ vanishing laws at infinity.
- `TauCeti.Contour.meromorphicAtInfty_and_residueAtInfty_eq_neg_of_tendsto_smul`, `TauCeti.Contour.meromorphicAtInfty_and_residueAtInfty_eq_neg_of_tendsto_mul`: asymptotic $\lim_{\|z\| \to \infty} z \cdot f(z) = L$ limit rule giving $\mathrm{Res}_\infty(f) = -L$.
- `TauCeti.Contour.affineOneForm`, `TauCeti.Contour.residue_affineOneForm_coe`, `TauCeti.Contour.residue_affineOneForm_infty`: pushforward $1$-form $f(z)\,dz$ on `OnePoint ℂ` and agreement of its residue with `residue` on $\mathbb{C}$ and `residueAtInfty` at $\infty$.
- `TauCeti.Contour.circleIntegral_eq_neg_two_pi_I_smul_residueAtInfty`, `TauCeti.Contour.sum_residue_add_residueAtInfty_eq_zero`, `TauCeti.Contour.existsUnique_polynomial_add_meromorphicPolarPartTotal`: exterior circle integral, global zero-sum of residues, and Liouville–Laurent partial fractions.

**Literature-linked results**

- *theorem, close match* — Proves chart agreement on OnePoint ℂ, exterior circle integrals, the global zero-sum of residues on ℂ̂, and Liouville–Laurent partial fractions. (72 declarations; Remmert 1991; Dineen 1999)

**Sources**: [Conway 1973](https://doi.org/10.1007/978-1-4615-9972-2), *Functions of One Complex Variable*; [Remmert 1991](https://doi.org/10.1007/978-1-4612-0939-3), *Theory of Complex Functions*; [Dineen 1999](https://doi.org/10.1007/978-1-4471-0869-6), *Complex Analysis on Infinite Dimensional Spaces*


### Cauchy's Theorem on Circular Sectors and Fresnel Contour Rotation

`PaperLib.Analysis.Contour.SectorIntegral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Contour/SectorIntegral.lean) · 29 public theorems · 4 definitions · 974 lines

This module develops Cauchy's integral theorem on annular and full circular sectors in `ℂ`, improper ray-to-ray contour rotation for holomorphic integrands on infinite sectors, Jordan-type and Abel-damped Fresnel arc-vanishing criteria on `[0, π / 4]`, and exact positive/negative Fresnel integral witnesses demonstrating both non-vacuity and sharpness of the arc-vanishing condition.

**Main declarations**

- `Complex.closedAnnularSector`, `Complex.openAnnularSector`, `Complex.closedInfiniteSector`, `Complex.openInfiniteSector`: polar annular and infinite sectors with `_def`, `@[simp, grind =] mem_*`, compactness, and inclusion APIs.
- `Complex.integral_annularSector_eq_zero`: Cauchy's theorem on a closed annular sector `[ε, R] × [θ₁, θ₂]` (`0 < ε ≤ R`, `θ₁ ≤ θ₂`) via logarithmic pullback to a rectangle.
- `Complex.integral_sector_eq_zero`, `Complex.integral_sector_zero_eq`: Cauchy's theorem on a full circular sector `[0, R] × [θ₁, θ₂]` (requiring only continuity at the vertex `0`), and its `θ₁ = 0` specialization.
- `Complex.tendsto_integral_ray_eq_rotated`: improper ray rotation from `[0, ∞)` to the rotated ray `e^{i α} [0, ∞)` when the outer circular arc integral vanishes and the rotated integrand is integrable on `(0, ∞)`.
- `Complex.tendsto_fresnel_arc_zero`, `Complex.tendsto_fresnel_arc_damped_zero`, `Complex.tendsto_integral_ray_eq_rotated_damped`: Jordan-type and Abel-damped arc-vanishing criteria on `[0, π / 4]` and the resulting automatic Fresnel contour rotation theorem.
- `Complex.tendsto_integral_exp_I_mul_sq`, `Complex.tendsto_integral_mul_exp_damped_I_mul_sq`: exact evaluation of the classical Fresnel integral `∫_0^∞ exp (i γ r²) dr` and the Abel-damped oscillatory integral `∫_0^∞ r exp ((-ε + i γ) r²) dr`.
- `Complex.integral_mul_exp_I_mul_sq`, `Complex.not_tendsto_integral_mul_exp_I_mul_sq`, `Complex.integral_arc_mul_exp_I_mul_sq`, `Complex.not_tendsto_arc_mul_exp_I_mul_sq_zero`: closed-form primitive and arc integral for `z exp (i γ z²)` (`γ > 0`), showing that both the unregularized real-ray integral diverges and the arc integral fails to vanish, witnessing sharpness of the arc-vanishing and damping hypotheses.

**Literature-linked results**

- *theorem, close match* — Proves Cauchy's theorem on circular sectors and contour rotation for improper and Fresnel integrals. (29 declarations; Conway 1978; Wong 2001)

**Sources**: [Remmert 1991](https://doi.org/10.1007/978-1-4612-0939-3), *Theory of Complex Functions*; [Conway 1978](https://doi.org/10.1007/978-1-4612-6313-5), *Functions of One Complex Variable I*; [Wong 2001](https://doi.org/10.1137/1.9780898719260), *Asymptotic Approximations of Integrals*


### Left-Semicircular Contour and Residue Theorem

`PaperLib.Analysis.Contour.SemicircularResidue` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Contour/SemicircularResidue.lean) · 59 public theorems · 5 definitions · 604 lines

For a real abscissa `c : ℝ` and radius `R > 0`, the affine map `z ↦ (c : ℂ) + Complex.I * z` transports `halfDiscBoundary R` counterclockwise onto `leftHalfDiscBoundary c R`, bounding `closedLeftHalfDisc c R = {z : ℂ | z.re ≤ c ∧ ‖z - (c : ℂ)‖ ≤ R}`:

- for `t ∈ [-R, R]`, the diameter maps to `t ↦ c + t * i` (upward from `c - iR` to `c + iR`), contributing `verticalSegmentIntegral c R f`;
- for `t ∈ [R, R + π]`, the upper arc maps to `θ ↦ c + R * exp (θ * i)` (`θ = t - R + π / 2 ∈ [π / 2, 3π / 2]`), contributing `leftSemicircleIntegral c R f`.

**Main declarations**

- `openLeftHalfDisc`, `closedLeftHalfDisc`: open/closed left half-discs and topological API.
- `leftHalfDiscBoundary`: positively oriented piecewise-`C¹` immersion on `[-R, R + π]`.
- `verticalSegmentIntegral`, `leftSemicircleIntegral`: vertical segment and arc integrals.
- `windingNumber_leftHalfDiscBoundary_eq_one`, `windingNumber_leftHalfDiscBoundary_eq_zero_of_notMem_closedLeftHalfDisc`, `isNullHomologous_leftHalfDiscBoundary`: winding numbers and null-homology.
- `integral_leftHalfDiscBoundary_segment`, `integral_leftHalfDiscBoundary_arc`, `integral_leftHalfDiscBoundary_eq_add`: exact splitting of the contour integral.
- `leftSemicircular_contour_residue_theorem`, `leftSemicircular_contour_residue_theorem_div`, `leftSemicircular_contour_integral_eq_zero`: residue theorem and Cauchy vanishing corollary.
- `leftSemicircular_witness_interior_pole`, `leftSemicircular_witness_interior_pole_div`, `leftSemicircular_witness_exterior_pole`, `leftSemicircular_witness_exterior_pole_div`, `leftSemicircular_witness_unit_interior`, `leftSemicircular_witness_unit_exterior`: non-vacuity witnesses separating interior (`1`) and exterior (`0`) simple poles.

**Literature-linked results**

- *theorem, close match* — Establishes left-semicircular winding numbers, residue theorems, and interior/exterior pole witnesses. (59 declarations; Conway 1978; Pazy 1983)

**Sources**: [Arendt, Batty, Hieber & Neubrander 2001](https://doi.org/10.1007/978-3-0348-5075-9), *Vector-valued Laplace Transforms and Cauchy Problems*; [Conway 1978](https://doi.org/10.1007/978-1-4612-6313-5), *Functions of One Complex Variable I*; [Pazy 1983](https://doi.org/10.1007/978-1-4612-5561-1), *Semigroups of Linear Operators and Applications to Partial Differential Equations*


### Contour Summation of Bilateral and Alternating Infinite Series

`PaperLib.Analysis.Contour.SeriesSummation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Contour/SeriesSummation.lean) · 31 public theorems · 4 definitions · 872 lines

This module develops contour residue summation of bilateral series $\sum_{n \in \mathbb{Z}} f(n)$ and alternating series $\sum_{n \in \mathbb{Z}} (-1)^n f(n)$ via integration of $\pi \cot(\pi z)\,f(z)$ and $\frac{\pi}{\sin(\pi z)}\,f(z)$ around expanding half-integer squares $\mathcal{Q}_N = [-(N + \frac{1}{2}), N + \frac{1}{2}]^2 \subset \mathbb{C}$:

1. **Half-integer squares (`halfIntSquare`, `halfIntSquareBoundary`)**: coordinate, integer, and frontier characterizations, and `(N : ℝ) + 1 / 2 ≤ ‖z‖` on $\partial\mathcal{Q}_N$.
2. **Integer residues and uniform bounds**: simple-pole residues at $n \in \mathbb{Z}$ and uniform kernel bounds `‖Complex.cot (Real.pi * z)‖ ≤ 2` and `‖(Complex.sin (Real.pi * z))⁻¹‖ ≤ 2` on $\partial\mathcal{Q}_N$.
3. **Bilateral and alternating residue summation**: symmetric partial-sum limits over $\{n \in [-N, N] : n \notin S\}$ under $z f(z) \to 0$ as $\|z\| \to \infty$, pole-free forms on $\mathbb{Z}$, and `tsum` evaluations under `Summable` or $\|z^2 f(z)\| \le M$ (used downstream in `PaperLib.Analysis.Contour.CosecantSeries`).

**Main declarations**

- `TauCeti.Contour.halfIntSquareLower`, `TauCeti.Contour.halfIntSquareUpper`, `TauCeti.Contour.halfIntSquare`, `TauCeti.Contour.halfIntSquareBoundary`
- `TauCeti.Contour.mem_halfIntSquare_iff`, `TauCeti.Contour.intCast_mem_halfIntSquare_iff`, `TauCeti.Contour.mem_frontier_halfIntSquare_iff`, `TauCeti.Contour.le_norm_of_mem_frontier_halfIntSquare`
- `TauCeti.Contour.residue_pi_mul_cot_pi_mul_intCast`, `TauCeti.Contour.residue_cot_pi_mul_intCast`, `TauCeti.Contour.residue_pi_div_sin_pi_mul_intCast`, `TauCeti.Contour.residue_pi_mul_cot_pi_mul_mul_intCast`, `TauCeti.Contour.residue_pi_div_sin_pi_mul_mul_intCast`
- `TauCeti.Contour.notMem_intCast_of_mem_frontier_halfIntSquare`, `TauCeti.Contour.sin_pi_mul_ne_zero_of_mem_frontier_halfIntSquare`, `TauCeti.Contour.norm_cot_pi_mul_le_two_of_mem_frontier_halfIntSquare`, `TauCeti.Contour.norm_inv_sin_pi_mul_le_two_of_mem_frontier_halfIntSquare`
- `TauCeti.Contour.tendsto_sum_Icc_sdiff_eq_neg_sum_residue_cot`, `TauCeti.Contour.tendsto_sum_Icc_neg_one_zpow_sdiff_eq_neg_sum_residue_csc`, `TauCeti.Contour.tendsto_sum_Icc_eq_neg_sum_residue_cot`, `TauCeti.Contour.tendsto_sum_Icc_neg_one_zpow_eq_neg_sum_residue_csc`
- `TauCeti.Contour.summable_int_of_norm_sq_mul_le`, `TauCeti.Contour.summable_int_neg_one_zpow_mul_of_norm_sq_mul_le`, `TauCeti.Contour.tsum_int_eq_neg_sum_residue_cot`, `TauCeti.Contour.tsum_int_neg_one_zpow_eq_neg_sum_residue_csc`

**Literature-linked results**

- *theorem, close match* — Proves cotangent and cosecant residue summation formulas for bilateral and alternating infinite series. (31 declarations; Remmert 1991; Conway 1978)

**Sources**: [Whittaker & Watson 1996](https://doi.org/10.1017/9781009004091), *A Course of Modern Analysis*; [Remmert 1991](https://doi.org/10.1007/978-1-4612-0939-3), *Theory of Complex Functions*; [Conway 1978](https://doi.org/10.1007/978-1-4612-6313-5), *Functions of One Complex Variable I*


### Simple-Pole Circular Arc Integrals and Indentation Limits

`PaperLib.Analysis.Contour.SimplePoleArc` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Contour/SimplePoleArc.lean) · 26 public theorems · 1 definitions · 453 lines

Circular arc integrals `Complex.arcIntegral` over arbitrary angular intervals `θ₁..θ₂` centered at `z₀ : ℂ` with radius `ε : ℝ`, asymptotic shrinking-arc limits when `(z - z₀) • f z → L` along `𝓝[≠] z₀`, specialization to simple-pole and removable-singularity residues via `TauCeti.Contour.residue`, quarter-circle indentation limits, real-segment imaginary-part vanishing, and combined real-segment plus quarter-circle imaginary-part limits.

**Main declarations**

- `Complex.arcIntegral`: circular arc integral `∫ θ in θ₁..θ₂, deriv (circleMap z₀ ε) θ • f ...`, together with `arcIntegral_def`, `arcIntegral_apply`, `arcIntegral_zero`, `arcIntegral_self`, `arcIntegral_radius_zero`, `arcIntegral_symm`, `arcIntegral_eq_circleIntegral`, `arcIntegral_smul`, `arcIntegral_const_mul`, `arcIntegral_congr`, `arcIntegral_add`.
- `Complex.tendsto_arcIntegral_of_tendsto_sub_smul`: Banach-valued shrinking-arc limit `((θ₂ - θ₁ : ℂ) * Complex.I) • L` whenever `(z - z₀) • f z → L` on `𝓝[≠] z₀` and `f` is continuous on small circles `Metric.sphere z₀ ε`.
- `Complex.tendsto_arcIntegral_residue`, `Complex.tendsto_quarterCircle_residue`: meromorphic arc and quarter-circle limits at points with `((-1 : ℤ) : WithTop ℤ) ≤ meromorphicOrderAt f z₀`.
- `Complex.im_intervalIntegral_ofReal`, `Complex.im_intervalIntegral_eq_zero_of_im_eq_zero`, `Complex.tendsto_im_realSegment_add_quarterCircle_residue`: vanishing imaginary part of real-valued interval integrals and the combined real-segment plus quarter-circle limit.
- `Complex.arcIntegral_sub_inv`, `Complex.arcIntegral_sub_inv_quarterCircle`, `Complex.im_realSegment_add_quarterCircle_sub_inv`, `Complex.arcIntegral_const`, `Complex.arcIntegral_sub_sq_inv_quarterCircle`: concrete base and sharpness witnesses under standard Lean axioms.

**Literature-linked results**

- *theorem, exact match* — Proves the fractional-residue simple-pole arc indentation limit and imaginary-part Cauchy principal-value corollaries. (26 declarations; Conway 1978)

**Sources**: [Remmert 1991](https://doi.org/10.1007/978-1-4612-0939-3), *Theory of Complex Functions*; [Conway 1978](https://doi.org/10.1007/978-1-4612-6313-5), *Functions of One Complex Variable I*


### Simple-Pole Cyclotomic Kernels, Isolating Radii, and Polycircle Integrals

`PaperLib.Analysis.Contour.SimplePoleKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Contour/SimplePoleKernel.lean) · 58 public theorems · 3 definitions · 748 lines

Flags: 2 formalization caveats

Algebraic cofactor factorizations, finite isolating radii for roots of unity, 1D circle integral formulas, and multivariate torus integral (`TauCeti.torusIntegral`) evaluation laws for simple-pole cyclotomic kernels `(1 - z ^ m)⁻¹` and `∏ k, (1 - z k ^ t k)⁻¹`.

**Main declarations**

- `TauCeti.Contour.geomQuotientPoly`, `TauCeti.Contour.simplePoleRadius`, `TauCeti.Contour.polySimplePoleRadius`: algebraic cofactors and isolating radii.
- `TauCeti.Contour.residue_div_one_sub_pow_eq_ite`, `TauCeti.Contour.circleIntegral_one_sub_pow_inv_smul_eq_ite`, `TauCeti.Contour.circleIntegral_div_one_sub_pow_eq_ite`: 1D residue and circle integral formulas.
- `TauCeti.Contour.torusIntegral_prod_one_sub_pow_inv_smul_eq_ite`, `TauCeti.Contour.torusIntegral_eval_mvPolynomial_div_one_sub_pow_eq_prod`, `TauCeti.Contour.torusIntegral_eval_mvPolynomial_div_one_sub_pow_eq_ite`: polydisc and `MvPolynomial` polycircle torus integral formulas, with sharpness and non-vacuity witnesses.

**Literature-linked results**

- *theorem, close match* — Establishes cofactor factorizations, isolating radius bounds, and one-dimensional circle integral evaluations for 1/(1 - z^m). (36 declarations; Scheidemann 2023; Hörmander 1973)
- *theorem, exact match* — Proves multivariable polycircle torus integral formulas for rational cyclotomic denominators. (22 declarations; Scheidemann 2023; Hörmander 1973)

**Sources**: [Remmert 1991](https://doi.org/10.1007/978-1-4612-0939-3), *Theory of Complex Functions*; [Scheidemann 2023](https://doi.org/10.1007/978-3-031-26428-3), *Introduction to Complex Analysis in Several Variables*; [Hörmander 1973](https://doi.org/10.1016/s0924-6509(08)x7016-3), *An Introduction to Complex Analysis in Several Variables*


### Tilted-Line Contour Integrals and Complex Gaussian Evaluations

`PaperLib.Analysis.Contour.TiltedLineIntegral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Contour/TiltedLineIntegral.lean) · 28 public theorems · 3 definitions · 325 lines

Basic complex-analytic infrastructure for oriented integrals along tilted lines $t \mapsto t\,\mathrm{e}^{\mathrm{i}\theta} + \mathrm{i} y$ ($t \in \mathbb{R}$) in $\mathbb{C}$:

- unit tilted directions `Contour.tiltedDir`, closed tilted strips `Contour.tiltedStrip`, and oriented tilted-line integrals `Contour.tiltedLineIntegral`, together with linearity, reflection, imaginary translation, and rotation identities;
- exact complex Gaussian integrals on tilted lines (`Contour.tiltedLineIntegral_cexp_quadratic`), including the $\theta = \pi / 4$ Fresnel-type specialization for $\exp(-z^2 / (c \mathrm{i}) \pm 2 z w)$ ($c > 0$).

**Main declarations**

- `Contour.tiltedDir`, `Contour.tiltedStrip`, `Contour.tiltedLineIntegral`.
- `Contour.tiltedLineIntegral_add`, `Contour.tiltedLineIntegral_sub`, `Contour.tiltedLineIntegral_const_mul`, `Contour.tiltedLineIntegral_neg`, `Contour.tiltedLineIntegral_finset_sum`, `Contour.tiltedLineIntegral_neg_shift`, `Contour.tiltedLineIntegral_neg_comp`, `Contour.tiltedLineIntegral_shift_add`, `Contour.tiltedLineIntegral_eq_integral_rotated`.
- `Contour.tiltedLineIntegral_cexp_quadratic`, `Contour.tiltedLineIntegral_cexp_neg_div_I_sub`, `Contour.tiltedLineIntegral_cexp_neg_div_I_add`, `Contour.tiltedLineIntegral_cexp_neg_div_I`, `Contour.tiltedLineIntegral_cexp_neg_div_I_one`.

**Literature-linked results**

- *theorem, close match* — Proves linearity, translation invariance, coordinate rotation, and explicit quadratic complex Gaussian evaluations along tilted lines. (28 declarations; Wong 2001; Copson 1965)

**Sources**: [Remmert 1991](https://doi.org/10.1007/978-1-4612-0939-3), *Theory of Complex Functions*; [Wong 2001](https://doi.org/10.1137/1.9780898719260), *Asymptotic Approximations of Integrals*; [Copson 1965](https://doi.org/10.1017/cbo9780511526121), *Asymptotic Expansions*


### Generalized Weighted Argument Principle and Analytic Bürmann–Lagrange Inversion

`PaperLib.Analysis.Contour.WeightedArgument` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Contour/WeightedArgument.lean) · 28 public theorems · 0 definitions · 935 lines

Banach-space-valued and principal-value forms of the generalized weighted argument principle across null-homologous contour `1`-cycles, closed piecewise-`C¹` curves, circles, rectangles, and Hungerbühler–Wasem on-contour immersions, together with the analytic Bürmann–Lagrange contour integral, residue, and punctured iterated-derivative limit formulas for holomorphic local inverses.

**Main declarations**

- `TauCeti.Contour.Cycle.weightedArgumentPrinciple_nullHomologous`, `TauCeti.Contour.Cycle.weightedArgumentPrinciple_mul_nullHomologous`, `TauCeti.Contour.Cycle.argumentPrinciple_nullHomologous`, `TauCeti.Contour.Cycle.weightedArgumentPrinciple_nullHomologous_of_analyticOnNhd`: Banach-valued, scalar, unweighted, and holomorphic zero-counting weighted argument principles on `1`-cycles.
- `TauCeti.Contour.Cycle.hasCauchyPV_mul_logDeriv_nullHomologous`, `TauCeti.Contour.hasCauchyPV_mul_logDeriv_nullHomologous`: Hungerbühler–Wasem principal-value weighted argument principles on cycles and curves passing through zeros and poles.
- `TauCeti.Contour.weightedArgumentPrinciple_nullHomologous`, `TauCeti.Contour.weightedArgumentPrinciple_mul_nullHomologous`, `TauCeti.Contour.weightedArgumentPrinciple_nullHomologous_of_analyticOnNhd`: single-curve specializations.
- `TauCeti.Contour.weightedArgumentPrinciple_circle`, `TauCeti.Contour.weightedArgumentPrinciple_mul_circle`, `TauCeti.Contour.weightedArgumentPrinciple_circle_of_analyticOnNhd`: circle specializations.
- `TauCeti.Contour.weightedArgumentPrinciple_rectBoundary`, `TauCeti.Contour.weightedArgumentPrinciple_mul_rectBoundary`: counterclockwise rectangle boundary specializations.
- `TauCeti.Contour.circleIntegral_deriv_div_sub_smul_eq_two_pi_I_smul_invFunOn`, `TauCeti.Contour.circleIntegral_deriv_div_sub_smul_eq_invFunOn`, `TauCeti.Contour.circleIntegral_id_mul_deriv_div_sub_eq_invFunOn`: contour integral formulas for `g (Function.invFunOn f U w)` and `Function.invFunOn f U w`.
- `TauCeti.Contour.iteratedDeriv_comp_invFunOn_eq_residue`, `TauCeti.Contour.tendsto_iteratedDeriv_burmannLagrange_nhdsNE`, `TauCeti.Contour.iteratedDeriv_invFunOn_eq_residue`, `TauCeti.Contour.tendsto_iteratedDeriv_invFunOn_nhdsNE`: analytic Bürmann–Lagrange residue and punctured iterated-derivative limit formulas for `g ∘ Function.invFunOn f U` and `Function.invFunOn f U`.
- `TauCeti.Contour.injOn_mul_exp_neg_ball`, `TauCeti.Contour.iteratedDeriv_invFunOn_mul_exp_neg_zero`, `TauCeti.Contour.taylorCoeff_invFunOn_mul_exp_neg_zero`, `TauCeti.Contour.circleIntegral_dipole_logDeriv_smul`, `TauCeti.Contour.circleIntegral_dipole_logDeriv_const_eq_zero`, `TauCeti.Contour.circleIntegral_dipole_logDeriv_id`, `TauCeti.Contour.circleIntegral_dipole_logDeriv_id_ne_zero`: tree-exponential Bürmann–Lagrange and dipole moment separation witnesses.

**Literature-linked results**

- *theorem, close match* — Proves Banach-space and principal-value forms of the generalized weighted argument principle across null-homologous cycles and circles. (19 declarations; Ying & Norman Katz 1988; Duren, Hengartner & Laugesen 1996; Remmert 1991)
- *theorem, close match* — Proves analytic Bürmann–Lagrange inversion, local inverse integral representations, and iterated-derivative residue coefficients. (9 declarations; Gessel 2016; Flajolet & Sedgewick 2009)

**Sources**: [Conway 1978](https://doi.org/10.1007/978-1-4612-6313-5), *Functions of One Complex Variable I*; [Ying & Norman Katz 1988](https://doi.org/10.1007/bf01395882), *A reliable argument principle algorithm to find the number of zeros of an analytic function in a bounded domain*; [Duren, Hengartner & Laugesen 1996](https://doi.org/10.1080/00029890.1996.12004761), *The Argument Principle for Harmonic Functions*; [Remmert 1991](https://doi.org/10.1007/978-1-4612-0939-3), *Theory of Complex Functions*; [Gessel 2016](https://doi.org/10.1016/j.jcta.2016.06.018), *Lagrange inversion*; [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*


