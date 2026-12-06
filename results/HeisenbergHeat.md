# Heisenberg Heat

Area `PaperLib.Analysis.HeisenbergHeat` of DeepMind's PaperLib: 14 modules, 436 public theorems, 71 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `DuhamelConvolution` | 14 | Duhamel Space-Time Weight Convolution on Upper Ahlfors Regular Spaces |
| `GaveauHulanicki` | 40 | Gaveau–Hulanicki Heat Kernel on the $n$-Dimensional Heisenberg Group |
| `Group` | 94 | The $n$-Dimensional Heisenberg Group, Korányi Metric, and Sub-Laplacian |
| `HeatKernelBounds` | 5 | Unconditional Two-Sided Gaussian–Korányi Bounds and Heat-Semigroup Bridge |
| `HeatKernelEquation` | 19 | Smoothness, Heat Equation, Unit Mass, and Minimum Principle for the Gaveau–Hulanicki Kernel |
| `HeatKernelPositivity` | 10 | Carnot–Carathéodory Word Factorization, Strict Positivity, and Two-Sided Gaussian Bounds |
| `HeatKernelSemigroup` | 10 | Nonnegativity, Convolution Semigroup, and Heat Semigroup for the Gaveau–Hulanicki Kernel |
| `KoranyiMixedLp` | 67 | Mixed Radial–Angular Lebesgue Spaces on $\mathbf{H}_n$ |
| `KoranyiMixedWitnesses` | 5 | Korányi Surface Measure Regularity and Mixed $L^p_{∣x∣_h} L^{\bar p}_\theta$ Separation Witnesses |
| `KoranyiPolar` | 50 | Korányi Polar Coordinates and Exact Unit-Ball Volume on $\mathbf{H}_n$ |
| `LpSemigroup` | 31 | $L^p$ Semigroup, Ultracontractive Dispersive Decay, and $C_0$ Smoothing on $\mathbf{H}_n$ |
| `SchwartzSemigroup` | 21 | Schwartz Heat Kernel and $C_0$ Contraction Semigroup on $\mathbf{H}_n$ |
| `WeightConvolution` | 37 | Gaussian Heat-Kernel Weight Convolution on Upper Ahlfors Regular Spaces |
| `WeightedPicard` | 33 | Weighted Measurable Bounded Spaces, Power-Law Contractions, and Volterra Uniqueness |

### Duhamel Space-Time Weight Convolution on Upper Ahlfors Regular Spaces

`PaperLib.Analysis.HeisenbergHeat.DuhamelConvolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HeisenbergHeat/DuhamelConvolution.lean) · 14 public theorems · 0 definitions · 1,139 lines

Space-time integrability and Duhamel convolution decay estimates for Gaussian-bounded kernels on upper Ahlfors $Q$-regular metric measure spaces $(X, d, \mu)$, together with a priori weighted forcing bounds in the supercritical, subcritical, and critical regimes and sharp 1D Euclidean heat-kernel witnesses.

**Main declarations**

- `MeasureTheory.integrableOn_duhamel_gaussianKernel_weight`, `MeasureTheory.intervalIntegrable_duhamel_gaussianKernel_weight`: integrability on $(0, t)$ and $[0, t]$ of $s \mapsto \int_X K(t - s, x, y)(1 + s + d(x_0, y)^2)^{-\alpha}\,d\mu(y)$ ($\alpha \ge 0$).
- `MeasureTheory.exists_integral_duhamel_gaussianKernel_weight_le_of_lt`, `MeasureTheory.exists_intervalIntegral_duhamel_gaussianKernel_weight_le_of_lt`: sub-critical and supercritical Duhamel bound ($0 < \alpha < 1 + Q / 2$) of order $C t (1 + t + d(x_0, x)^2)^{-\alpha}$.
- `MeasureTheory.exists_integral_duhamel_gaussianKernel_weight_le_of_eq`, `MeasureTheory.exists_intervalIntegral_duhamel_gaussianKernel_weight_le_of_eq`: critical Duhamel bound ($\alpha = 1 + Q / 2$) of order $C t (1 + t + d(x_0, x)^2)^{-(1 + Q / 2)} \log(e + t)$.
- `MeasureTheory.integrable_gaussianKernel_mul_forcing`, `MeasureTheory.intervalIntegrable_duhamel_gaussianKernel_mul_forcing`, `MeasureTheory.abs_intervalIntegral_duhamel_gaussianKernel_mul_forcing_le`: integrability and comparison bounds for Duhamel integrals with polynomially weighted measurable forcing $F(s, y)$.
- `MeasureTheory.exists_duhamel_apriori_supercritical`, `MeasureTheory.exists_duhamel_apriori_subcritical`, `MeasureTheory.exists_duhamel_apriori_critical`: uniform a priori weighted forcing bounds.
- `MeasureTheory.exists_intervalIntegral_duhamel_heatKernel_real_critical`, `MeasureTheory.not_exists_intervalIntegral_duhamel_heatKernel_real_critical_without_log`: concrete 1D Euclidean heat-kernel instantiation ($Q = 1$, $\alpha = 3 / 2$) and sharpness of $\log(e + t)$.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for Duhamel space-time weight convolution estimates on upper Ahlfors regular spaces. (14 declarations; Gaveau 1977; Driver & Melcher 2004; Bakry, Baudoin, Bonnefont & Chafaï 2008)

**Sources**: [Gaveau 1977](https://doi.org/10.1007/bf02392235), *Principe de moindre action, propagation de la chaleur et estimees sous elliptiques sur certains groupes nilpotents*; [Driver & Melcher 2004](https://doi.org/10.1016/j.jfa.2004.06.012), *Hypoelliptic heat kernel inequalities on the Heisenberg group*; [Bakry, Baudoin, Bonnefont & Chafaï 2008](https://doi.org/10.1016/j.jfa.2008.09.002), *On gradient bounds for the heat kernel on the Heisenberg group*; [Stein 1993](https://doi.org/10.1515/9781400883929), *Harmonic Analysis (PMS-43)*; [Heinonen 2001](https://doi.org/10.1007/978-1-4613-0131-8), *Lectures on Analysis on Metric Spaces*


### Gaveau–Hulanicki Heat Kernel on the $n$-Dimensional Heisenberg Group

`PaperLib.Analysis.HeisenbergHeat.GaveauHulanicki` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HeisenbergHeat/GaveauHulanicki.lean) · 40 public theorems · 7 definitions · 1,131 lines

Flags: 1 formalization caveat

This module constructs the concrete Gaveau–Hulanicki heat kernel $h_t(\eta)$ on the $n$-dimensional real Heisenberg group `HeisenbergGroupN n` ($n \ge 1$) via the central Fourier integral of the $2n$-dimensional Mehler kernel: $$h_t(x, y, \tau) = \frac{1}{2(4\pi t)^{n+1}} \mathrm{Re}\!\int_{-\infty}^{\infty} \exp\!\left(\frac{i s \tau}{4t} - \frac{s \coth s}{4t}(\|x\|^2 + \|y\|^2)\right) \left(\frac{s}{\sinh s}\right)^n ds \qquad (t > 0),$$ extended by $0$ for $t \le 0$, and establishes its cosine integral representation, inversion and coordinate-swap symmetries, parabolic dilation scaling, strict positivity at the identity, horizontal-strip contour shift, Gaussian–Korányi upper bound, continuity, and Lebesgue integrability.

**Main declarations**

- `HeisenbergGroupN.sinhRatioR`, `HeisenbergGroupN.sCothR`, `HeisenbergGroupN.integrable_pow_mul_sinhRatioR_pow`, `HeisenbergGroupN.integrable_poly_mul_sinhRatioR_pow`
- `HeisenbergGroupN.ghIntegrand`, `HeisenbergGroupN.heisenbergHeatKernel`, `HeisenbergGroupN.heisenbergHeatKernel_def`, `HeisenbergGroupN.heisenbergHeatKernel_eq_gh`, `HeisenbergGroupN.heisenbergHeatKernel_of_nonpos`, `HeisenbergGroupN.heisenbergHeatKernel_eq_cos_integral`
- `HeisenbergGroupN.heisenbergHeatKernel_inv`, `HeisenbergGroupN.heisenbergHeatKernel_swapXY`, `HeisenbergGroupN.heisenbergHeatKernel_scaling`, `HeisenbergGroupN.heisenbergHeatKernel_eq_unit`, `HeisenbergGroupN.heisenbergHeatKernel_one_pos`
- `HeisenbergGroupN.abs_heisenbergHeatKernel_le`, `HeisenbergGroupN.continuous_heisenbergHeatKernel`, `HeisenbergGroupN.integrable_exp_neg_mul_koranyiNorm_sq`, `HeisenbergGroupN.integrable_heisenbergHeatKernel`

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for Gaveau-Hulanicki subelliptic heat kernel on the Heisenberg group. (40 declarations; Gaveau 1977; Hulanicki 1976; Beals, Gaveau & Greiner 2000)

**Sources**: [Gaveau 1977](https://doi.org/10.1007/bf02392235), *Principe de moindre action, propagation de la chaleur et estimees sous elliptiques sur certains groupes nilpotents*; [Hulanicki 1976](https://doi.org/10.4064/sm-56-2-165-173), *The distribution of energy in the Brownian motion in the Gaussian field and analytic-hypoellipticity of certain subelliptic operators on the Heisenberg group*; [Beals, Gaveau & Greiner 2000](https://doi.org/10.1016/s0021-7824(00)00169-0), *Hamilton–Jacobi theory and the heat kernel on Heisenberg groups*; [Thangavelu 1998](https://doi.org/10.1007/978-1-4612-1772-5), *Harmonic Analysis on the Heisenberg Group*; [Stein 1993](https://doi.org/10.1515/9781400883929), *Harmonic Analysis (PMS-43)*


### The $n$-Dimensional Heisenberg Group, Korányi Metric, and Sub-Laplacian

`PaperLib.Analysis.HeisenbergHeat.Group` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HeisenbergHeat/Group.lean) · 94 public theorems · 21 definitions · 1,378 lines

This module develops the $n$-dimensional real Heisenberg group $\mathbf{H}_n = \mathbb{R}^{2n+1}$ (`HeisenbergGroupN n`), its Carnot dilations, the Korányi–Cygan gauge and left-invariant metric, bi-invariant Lebesgue Haar measure, `SmoothHomogeneousGroup` and Ahlfors $(2n + 2)$-regular metric measure space structures, left-invariant horizontal vector fields, and sub-Laplacian $\Delta_{\mathrm{H}}$.

**Main declarations**

- `HeisenbergGroupN`, `equivProd`, `mulEquivTauCeti`, `swapXY`, `homDimNat`, `dilation`, `dilationMulAut`
- `koranyiNorm`, `koranyiNorm_mul_le`, `abs_koranyiNorm_sub_le`, `koranyiNorm_sq_le_sum`, `sum_le_sqrt_two_mul_koranyiNorm_sq`, `instMetricSpace`, `isometry_mul_left`, `dist_dilation`
- `homeomorphProd`, `instIsTopologicalGroup`, `measurableEquivProd`, `instMeasureSpace`, `instSmoothHomogeneousGroup`, `map_dilation_volume`, `lintegral_comp_dilation`, `integral_comp_dilation`
- `unitKoranyiBallVol`, `volume_closedBall_eq`, `isUpperAhlforsRegularWith_volume`, `isAhlforsRegularWith_volume`, `instIsAhlforsRegularVolume`
- `leftFieldX`, `leftFieldY`, `centralDeriv`, `subLaplacian`, `leftFieldX_leftFieldY_sub_leftFieldY_leftFieldX`, `subLaplacian_eq_fderiv`, `subLaplacian_comp_dilation`, `subLaplacian_nonneg_of_isLocalMin`
- `nontrivial_heisenbergGroupN`, `exists_mul_ne_mul_comm`, `mul_comm_zero`, `homDim_heisenbergGroupN_one`

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for n-dimensional Heisenberg group, Koranyi metric, and horizontal sub-Laplacian. (94 declarations; Gaveau 1977; Jerison 1981; Chang & Tie 2000)

**Sources**: [Gaveau 1977](https://doi.org/10.1007/bf02392235), *Principe de moindre action, propagation de la chaleur et estimees sous elliptiques sur certains groupes nilpotents*; [Jerison 1981](https://doi.org/10.1016/0022-1236(81)90040-9), *The Dirichlet problem for the Kohn Laplacian on the Heisenberg group, I*; [Chang & Tie 2000](https://doi.org/10.1007/bf02921990), *Estimates for powers of sub-Laplacian on the non-isotropic Heisenberg group*; [Stein 1993](https://doi.org/10.1515/9781400883929), *Harmonic Analysis (PMS-43)*; [Folland 1989](https://doi.org/10.1515/9781400882427), *Harmonic Analysis in Phase Space*


### Unconditional Two-Sided Gaussian–Korányi Bounds and Heat-Semigroup Bridge

`PaperLib.Analysis.HeisenbergHeat.HeatKernelBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HeisenbergHeat/HeatKernelBounds.lean) · 5 public theorems · 0 definitions · 93 lines

This module combines `HeatKernelSemigroup` (nonnegativity and semigroup convolution of the Gaveau–Hulanicki kernel `HeisenbergGroupN.heisenbergHeatKernel`) with `HeatKernelPositivity` (Carnot–Carathéodory horizontal ball-chaining) to export the unconditional strict positivity, two-sided Gaussian–Korányi bounds, and `MeasureTheory.HasGaussianKernelUpperBound` instance for `HeisenbergGroupN n` ($n \ge 1$).

**Main declarations**

- `HeisenbergGroupN.exists_heisenbergHeatKernel_lower_bound`
- `HeisenbergGroupN.heisenbergHeatKernel_pos`
- `HeisenbergGroupN.exists_heisenbergHeatKernel_two_sided_bounds`
- `HeisenbergGroupN.exists_heisenbergHeatKernel_two_sided_rpow_bounds`
- `HeisenbergGroupN.exists_hasGaussianKernelUpperBound`

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for two-sided Gaussian-Koranyi bounds for the Heisenberg heat kernel. (5 declarations; Gaveau 1977; Beals, Gaveau & Greiner 2000; Driver & Melcher 2004)

**Sources**: [Gaveau 1977](https://doi.org/10.1007/bf02392235), *Principe de moindre action, propagation de la chaleur et estimees sous elliptiques sur certains groupes nilpotents*; [Beals, Gaveau & Greiner 2000](https://doi.org/10.1016/s0021-7824(00)00169-0), *Hamilton–Jacobi theory and the heat kernel on Heisenberg groups*; [Driver & Melcher 2004](https://doi.org/10.1016/j.jfa.2004.06.012), *Hypoelliptic heat kernel inequalities on the Heisenberg group*; [Thangavelu 1998](https://doi.org/10.1007/978-1-4612-1772-5), *Harmonic Analysis on the Heisenberg Group*; [Stein 1993](https://doi.org/10.1515/9781400883929), *Harmonic Analysis (PMS-43)*


### Smoothness, Heat Equation, Unit Mass, and Minimum Principle for the Gaveau–Hulanicki Kernel

`PaperLib.Analysis.HeisenbergHeat.HeatKernelEquation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HeisenbergHeat/HeatKernelEquation.lean) · 19 public theorems · 6 definitions · 1,400 lines

This module establishes the first half of the analytic theory of the Gaveau–Hulanicki heat kernel `HeisenbergGroupN.heisenbergHeatKernel` on the $n$-dimensional Heisenberg group ($n \ge 1$):

1. frequency-variable integral representation ($s = 4 t \lambda$);
2. joint $C^\infty$ smoothness on $(0, \infty) \times \mathbf{H}_n$ and joint measurability;
3. exact heat equation $\partial_t h_t = \Delta_{\mathrm{H}} h_t$ on $(0, \infty) \times \mathbf{H}_n$;
4. unit mass $\int_{\mathbf{H}_n} h_t(\eta)\,d\eta = 1$ via Gaussian Fubini and 1D Fourier inversion;
5. parabolic minimum principle on $\mathbf{H}_n$ and left-to-right convolution symmetry.

**Main declarations**

- `HeisenbergGroupN.heisenbergHeatKernel_eq_freq_integral`, `HeisenbergGroupN.heisenbergHeatKernel_eq_freq_cos_integral`
- `HeisenbergGroupN.contDiffOn_heisenbergHeatKernel`, `HeisenbergGroupN.contDiffAt_heisenbergHeatKernel`, `HeisenbergGroupN.contDiff_heisenbergHeatKernel_space`, `HeisenbergGroupN.contDiffOn_heisenbergHeatKernel_time`, `HeisenbergGroupN.continuousOn_heisenbergHeatKernel_prod`, `HeisenbergGroupN.measurable_heisenbergHeatKernel_prod`, `HeisenbergGroupN.measurable_heisenbergHeatKernel_shift`
- `HeisenbergGroupN.heatEq_heisenbergHeatKernel`, `HeisenbergGroupN.integral_heisenbergHeatKernel`
- `HeisenbergGroupN.parabolic_nonneg_of_heatEq`, `HeisenbergGroupN.integral_mul_heisenbergHeatKernel_eq_right`

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for smoothness, subelliptic heat equation, unit mass, and minimum principle for the heat kernel. (19 declarations; Gaveau 1977; Hulanicki 1976)

**Sources**: [Gaveau 1977](https://doi.org/10.1007/bf02392235), *Principe de moindre action, propagation de la chaleur et estimees sous elliptiques sur certains groupes nilpotents*; [Hulanicki 1976](https://doi.org/10.4064/sm-56-2-165-173), *The distribution of energy in the Brownian motion in the Gaussian field and analytic-hypoellipticity of certain subelliptic operators on the Heisenberg group*; [Thangavelu 1998](https://doi.org/10.1007/978-1-4612-1772-5), *Harmonic Analysis on the Heisenberg Group*; [Pazy 1983](https://doi.org/10.1007/978-1-4612-5561-1), *Semigroups of Linear Operators and Applications to Partial Differential Equations*


### Carnot–Carathéodory Word Factorization, Strict Positivity, and Two-Sided Gaussian Bounds

`PaperLib.Analysis.HeisenbergHeat.HeatKernelPositivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HeisenbergHeat/HeatKernelPositivity.lean) · 10 public theorems · 3 definitions · 655 lines

This module proves the horizontal commutator word factorization on `HeisenbergGroupN n`, the iterated Korányi ball-chaining Gaussian–Korányi lower bound, strict positivity, two-sided Gaussian–Korányi bounds, and `MeasureTheory.HasGaussianKernelUpperBound` for the Gaveau–Hulanicki heat kernel `HeisenbergGroupN.heisenbergHeatKernel`.

**Main declarations**

- `HeisenbergGroupN.homDim`, `HeisenbergGroupN.homDim_def`, `HeisenbergGroupN.homDim_apply`, `HeisenbergGroupN.homDim_eq_homogeneousGroup`, `HeisenbergGroupN.homDim_pos`
- `HeisenbergGroupN.exists_horizontal_word_factorization`
- `HeisenbergGroupN.exists_heisenbergHeatKernel_lower_bound_of_conv`
- `HeisenbergGroupN.heisenbergHeatKernel_pos_of_conv`
- `HeisenbergGroupN.exists_heisenbergHeatKernel_two_sided_bounds_of_conv`
- `HeisenbergGroupN.exists_heisenbergHeatKernel_two_sided_rpow_bounds_of_conv`
- `HeisenbergGroupN.exists_hasGaussianKernelUpperBound_of_nonneg`

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for Carnot-Caratheodory word factorization, strict positivity, and Gaussian lower bounds. (10 declarations; Gaveau 1977; Beals, Gaveau & Greiner 2000; Jerison 1981)

**Sources**: [Gaveau 1977](https://doi.org/10.1007/bf02392235), *Principe de moindre action, propagation de la chaleur et estimees sous elliptiques sur certains groupes nilpotents*; [Beals, Gaveau & Greiner 2000](https://doi.org/10.1016/s0021-7824(00)00169-0), *Hamilton–Jacobi theory and the heat kernel on Heisenberg groups*; [Jerison 1981](https://doi.org/10.1016/0022-1236(81)90040-9), *The Dirichlet problem for the Kohn Laplacian on the Heisenberg group, I*; [Thangavelu 1998](https://doi.org/10.1007/978-1-4612-1772-5), *Harmonic Analysis on the Heisenberg Group*; [Folland 1989](https://doi.org/10.1515/9781400882427), *Harmonic Analysis in Phase Space*


### Nonnegativity, Convolution Semigroup, and Heat Semigroup for the Gaveau–Hulanicki Kernel

`PaperLib.Analysis.HeisenbergHeat.HeatKernelSemigroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HeisenbergHeat/HeatKernelSemigroup.lean) · 10 public theorems · 4 definitions · 987 lines

This module completes the analytic semigroup theory of the Gaveau–Hulanicki heat kernel `HeisenbergGroupN.heisenbergHeatKernel` on the $n$-dimensional Heisenberg group ($n \ge 1$):

1. definition and basic API of the Heisenberg heat semigroup `HeisenbergGroupN.heisenbergHeatSemigroup`, including right-convolution equivalence and preservation of constants;
2. approximate-identity continuity, uniform spatial vanishing, $C^2$ spatial regularity, and the exact heat equation for convolutions of `heisenbergHeatKernel` with compactly supported continuous data;
3. pointwise nonnegativity $h_t(\eta) \ge 0$ and unit $L^1$ mass $\int_{\mathbf{H}_n} |h_t(\eta)|\,d\eta = 1$;
4. the exact convolution semigroup identity $\int_{\mathbf{H}_n} h_s(\zeta)\, h_t(\zeta^{-1} \eta)\, d\zeta = h_{s+t}(\eta)$.

**Main declarations**

- `HeisenbergGroupN.heisenbergHeatSemigroup`, `HeisenbergGroupN.heisenbergHeatSemigroup_def`, `HeisenbergGroupN.heisenbergHeatSemigroup_of_nonpos`, `HeisenbergGroupN.heisenbergHeatSemigroup_zero`, `HeisenbergGroupN.heisenbergHeatSemigroup_of_pos`, `HeisenbergGroupN.heisenbergHeatSemigroup_apply_zero`, `HeisenbergGroupN.heisenbergHeatSemigroup_eq_right`, `HeisenbergGroupN.heisenbergHeatSemigroup_const`
- `HeisenbergGroupN.heisenbergHeatKernel_nonneg`, `HeisenbergGroupN.integral_abs_heisenbergHeatKernel_eq_one`
- `HeisenbergGroupN.heisenbergHeatKernel_conv`

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for nonnegativity, Chapman-Kolmogorov convolution semigroup, and heat semigroup identities. (10 declarations; Hulanicki 1976; Gaveau 1977)

**Sources**: [Hulanicki 1976](https://doi.org/10.4064/sm-56-2-165-173), *The distribution of energy in the Brownian motion in the Gaussian field and analytic-hypoellipticity of certain subelliptic operators on the Heisenberg group*; [Gaveau 1977](https://doi.org/10.1007/bf02392235), *Principe de moindre action, propagation de la chaleur et estimees sous elliptiques sur certains groupes nilpotents*; [Thangavelu 1998](https://doi.org/10.1007/978-1-4612-1772-5), *Harmonic Analysis on the Heisenberg Group*; [Pazy 1983](https://doi.org/10.1007/978-1-4612-5561-1), *Semigroups of Linear Operators and Applications to Partial Differential Equations*


### Mixed Radial–Angular Lebesgue Spaces on $\mathbf{H}_n$

`PaperLib.Analysis.HeisenbergHeat.KoranyiMixedLp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HeisenbergHeat/KoranyiMixedLp.lean) · 67 public theorems · 9 definitions · 1,140 lines

This module develops the core theory of mixed radial–angular Lebesgue spaces $L^p_{|x|_h} L^{\bar p}_\theta(\mathbf{H}_n)$ on `HeisenbergGroupN n` via the Korányi polar-coordinate decomposition $\mathbf{H}_n \setminus \{1\} \simeq \mathbf{S}_{\mathbf{H}_n} \times (0, \infty)$ with product measure $\sigma_n \otimes \nu_{2n+1}$.

**Main declarations**

- `HeisenbergGroupN.koranyiPolarPullback`, `HeisenbergGroupN.koranyiPolarPullback_def`, `HeisenbergGroupN.koranyiPolarPullback_apply`, `HeisenbergGroupN.aestronglyMeasurable_koranyiPolarPullback_iff`.
- `HeisenbergGroupN.eKoranyiMixedLpNorm`, `HeisenbergGroupN.koranyiMixedLpNorm`, `HeisenbergGroupN.MemKoranyiMixedLp`, `HeisenbergGroupN.koranyiMixedLpSubmodule`, and their congruence, homogeneity, Minkowski, and monotonicity API.
- `HeisenbergGroupN.eKoranyiMixedLpNorm_rpow_eq_lintegral`, `HeisenbergGroupN.eKoranyiMixedLpNorm_eq_lintegral`, `HeisenbergGroupN.eKoranyiMixedLpNorm_same`, `HeisenbergGroupN.koranyiMixedLpNorm_same`, `HeisenbergGroupN.memKoranyiMixedLp_same_iff`, `HeisenbergGroupN.eKoranyiMixedLpNorm_comp_dilation`, `HeisenbergGroupN.koranyiMixedLpNorm_comp_dilation`, `HeisenbergGroupN.MemKoranyiMixedLp.comp_dilation`, `HeisenbergGroupN.eKoranyiMixedLpNorm_comp_koranyiNorm`, `HeisenbergGroupN.koranyiMixedLpNorm_comp_koranyiNorm`, `HeisenbergGroupN.koranyiPolarTensor`, `HeisenbergGroupN.eKoranyiMixedLpNorm_koranyiPolarTensor`, `HeisenbergGroupN.memKoranyiMixedLp_koranyiPolarTensor`, `HeisenbergGroupN.koranyiMixedLpNorm_koranyiPolarTensor`.
- `HeisenbergGroupN.eKoranyiMixedLpNorm_mono_exponent_right`, `HeisenbergGroupN.koranyiMixedLpNorm_le_of_le_exponent_right`, `HeisenbergGroupN.MemKoranyiMixedLp.mono_exponent_right`, `HeisenbergGroupN.koranyiSphericalMean`, `HeisenbergGroupN.aestronglyMeasurable_koranyiSphericalMean`, `HeisenbergGroupN.eKoranyiMixedLpNorm_koranyiSphericalMean_le`, `HeisenbergGroupN.koranyiMixedLpNorm_koranyiSphericalMean_le`, `HeisenbergGroupN.MemKoranyiMixedLp.koranyiSphericalMean`.
- `HeisenbergGroupN.MemKoranyiMixedLp.integrableOn_ball`, `HeisenbergGroupN.MemKoranyiMixedLp.integrableOn_compl_ball_koranyiNorm_neg`, `HeisenbergGroupN.MemKoranyiMixedLp.ae_integrable_koranyiSurface`, `HeisenbergGroupN.eKoranyiMixedLpNorm_mul_le`, `HeisenbergGroupN.MemKoranyiMixedLp.mul`, `HeisenbergGroupN.koranyiMixedLpNorm_mul_le`, `HeisenbergGroupN.abs_integral_mul_le_koranyiMixedLpNorm_mul`.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for mixed radial-angular Lebesgue spaces on the Heisenberg group. (67 declarations; Jerison 1981; Jerison 1981)

**Sources**: [Jerison 1981](https://doi.org/10.1016/0022-1236(81)90040-9), *The Dirichlet problem for the Kohn Laplacian on the Heisenberg group, I*; [Jerison 1981](https://doi.org/10.1016/0022-1236(81)90031-8), *The Dirichlet problem for the Kohn Laplacian on the Heisenberg group, II*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Thangavelu 1998](https://doi.org/10.1007/978-1-4612-1772-5), *Harmonic Analysis on the Heisenberg Group*


### Korányi Surface Measure Regularity and Mixed $L^p_{|x|_h} L^{\bar p}_\theta$ Separation Witnesses

`PaperLib.Analysis.HeisenbergHeat.KoranyiMixedWitnesses` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HeisenbergHeat/KoranyiMixedWitnesses.lean) · 5 public theorems · 1 definitions · 693 lines

This module establishes regularity properties of the Korányi polar surface measure $\sigma_n$ (`IsOpenPosMeasure`, `NullSingletonClass` for $n \ge 1$, exact atomicity at $n = 0$), radial non-emptiness witnesses, $n = 0$ angular-exponent equivalence, and $n \ge 1$ strict angular-nesting separation witnesses for `HeisenbergGroupN.MemKoranyiMixedLp`.

**Main declarations**

- `HeisenbergGroupN.instIsOpenPosMeasureKoranyiSurfaceMeasure`
- `HeisenbergGroupN.instNullSingletonClassKoranyiSurfaceMeasure`
- `HeisenbergGroupN.exists_isOpen_koranyiSurfaceMeasure_pos_lt`
- `HeisenbergGroupN.koranyiMixedLpRadialWitness`
- `HeisenbergGroupN.memKoranyiMixedLp_koranyiMixedLpRadialWitness`
- `HeisenbergGroupN.koranyiSurfaceMeasure_zero_singleton`
- `HeisenbergGroupN.memKoranyiMixedLp_zero_iff_memKoranyiMixedLp`
- `HeisenbergGroupN.exists_memKoranyiMixedLp_not_memKoranyiMixedLp`

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for Koranyi surface measure regularity and mixed Lebesgue separation witnesses. (5 declarations; Jerison 1981; Stein & Weiss 1972)

**Sources**: [Jerison 1981](https://doi.org/10.1016/0022-1236(81)90031-8), *The Dirichlet problem for the Kohn Laplacian on the Heisenberg group, II*; [Stein & Weiss 1972](https://doi.org/10.1515/9781400883899), *Introduction to Fourier Analysis on Euclidean Spaces (PMS-32)*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Thangavelu 1998](https://doi.org/10.1007/978-1-4612-1772-5), *Harmonic Analysis on the Heisenberg Group*


### Korányi Polar Coordinates and Exact Unit-Ball Volume on $\mathbf{H}_n$

`PaperLib.Analysis.HeisenbergHeat.KoranyiPolar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HeisenbergHeat/KoranyiPolar.lean) · 50 public theorems · 6 definitions · 1,180 lines

This module develops Korányi polar coordinates on the $n$-dimensional real Heisenberg group `HeisenbergGroupN n` for every $n \in \mathbb{N}$ (including $n = 0$), constructs the homogeneous Korányi polar surface measure `HeisenbergGroupN.koranyiSurfaceMeasure` on the unit Korányi sphere $\mathbf{S}_{\mathbf{H}_n} = \{\eta \in \mathbf{H}_n : |\eta|_{\mathbf{H}_n} = 1\}$, proves the polar-coordinate measure-preservation and Tonelli/Fubini integration formulas in both orders, and evaluates the closed-form Gamma formulas for `HeisenbergGroupN.unitKoranyiBallVol n` and `HeisenbergGroupN.koranyiSphereArea n`.

**Main declarations**

- `HeisenbergGroupN.mem_sphere_one_iff`, `HeisenbergGroupN.koranyiNorm_pos_of_ne_one`, `HeisenbergGroupN.instCompactSpaceSphereOne`, `HeisenbergGroupN.measurable_koranyiNorm`, `HeisenbergGroupN.continuous_dilation_prod`
- `HeisenbergGroupN.koranyiDirection`, `HeisenbergGroupN.koranyiDirection_def`, `HeisenbergGroupN.measurable_koranyiDirection`, `HeisenbergGroupN.koranyiDirection_dilation_of_pos`, `HeisenbergGroupN.koranyiDirection_eq_of_mem_sphere`, `HeisenbergGroupN.dilation_koranyiNorm_mul_koranyiDirection`, `HeisenbergGroupN.homeomorphKoranyiSphereProd`, `HeisenbergGroupN.measurableEquivKoranyiSphereProd`
- `HeisenbergGroupN.koranyiSurfaceMeasure`, `HeisenbergGroupN.koranyiSurfaceMeasure_def`, `HeisenbergGroupN.volume_ball_eq_closedBall`, `HeisenbergGroupN.volume_ball_one_one_eq`, `HeisenbergGroupN.koranyiSurfaceMeasure_apply`, `HeisenbergGroupN.koranyiSurfaceMeasure_univ`, `HeisenbergGroupN.instIsFiniteMeasureKoranyiSurfaceMeasure`, `HeisenbergGroupN.koranyiSurfaceMeasure_ne_zero`, `HeisenbergGroupN.koranyiSurfaceMeasure_pos`, `HeisenbergGroupN.koranyiSphereArea`, `HeisenbergGroupN.koranyiSphereArea_eq`, `HeisenbergGroupN.koranyiSphereArea_pos`
- `HeisenbergGroupN.measurePreserving_homeomorphKoranyiSphereProd`, `HeisenbergGroupN.lintegral_eq_lintegral_koranyiSurface_lintegral_Ioi`, `HeisenbergGroupN.lintegral_eq_lintegral_koranyiSurface_lintegral_Ioi_of_aemeasurable`, `HeisenbergGroupN.lintegral_eq_lintegral_Ioi_lintegral_koranyiSurface`, `HeisenbergGroupN.lintegral_eq_lintegral_Ioi_lintegral_koranyiSurface_of_aemeasurable`, `HeisenbergGroupN.integrable_and_integral_eq_integral_prod_koranyiSurface`, `HeisenbergGroupN.integrable_iff_integrable_prod_koranyiSurface`, `HeisenbergGroupN.integral_eq_integral_koranyiSurface_integral_Ioi`, `HeisenbergGroupN.integral_eq_integral_Ioi_integral_koranyiSurface`, `HeisenbergGroupN.setLIntegral_ball_eq_lintegral_Ioo`, `HeisenbergGroupN.setLIntegral_compl_ball_eq_lintegral_Ioi`, `HeisenbergGroupN.setIntegral_ball_eq_integral_Ioo`, `HeisenbergGroupN.ae_koranyiSurface_prod_volumeIoiPow_of_ae`, `HeisenbergGroupN.ae_koranyiSurface_ae_Ioi_of_ae`, `HeisenbergGroupN.ae_Ioi_ae_koranyiSurface_of_ae`
- `HeisenbergGroupN.unitKoranyiBallVol_zero`, `HeisenbergGroupN.unitKoranyiBallVol_toReal_zero`, `HeisenbergGroupN.koranyiSphereArea_zero`, `HeisenbergGroupN.unitKoranyiBallVol_toReal_eq_gamma`, `HeisenbergGroupN.koranyiSphereArea_eq_gamma`, `HeisenbergGroupN.unitKoranyiBallVol_toReal_one`, `HeisenbergGroupN.koranyiSphereArea_one`, `HeisenbergGroupN.setLIntegral_ball_one_koranyiNorm_neg_two`

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for Koranyi polar coordinates and exact unit-ball volume on the Heisenberg group. (50 declarations; Jerison 1981; Stein 1993)

**Sources**: [Jerison 1981](https://doi.org/10.1016/0022-1236(81)90040-9), *The Dirichlet problem for the Kohn Laplacian on the Heisenberg group, I*; [Stein 1993](https://doi.org/10.1515/9781400883929), *Harmonic Analysis (PMS-43)*; [Folland 2015](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*; [Thangavelu 1998](https://doi.org/10.1007/978-1-4612-1772-5), *Harmonic Analysis on the Heisenberg Group*


### $L^p$ Semigroup, Ultracontractive Dispersive Decay, and $C_0$ Smoothing on $\mathbf{H}_n$

`PaperLib.Analysis.HeisenbergHeat.LpSemigroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HeisenbergHeat/LpSemigroup.lean) · 31 public theorems · 3 definitions · 1,008 lines

Flags: 1 formalization caveat

This module develops the $L^p$ and $L^p$–$L^q$ theory of `HeisenbergGroupN.heisenbergHeatSemigroup` on `HeisenbergGroupN n` ($n \ge 1$, homogeneous dimension $Q = 2n + 2$): $L^r$ kernel bounds, convolution integrability, linearity, monotonicity, $L^p$ contractivity, the semigroup law, ultracontractive $L^p$–$L^q$ dispersive bounds ($1 \le p \le q \le \infty$), $L^p \to C_0$ smoothing, strong $L^p$ continuity ($p < \infty$), bundled `Lp` operators, and small-time vanishing.

**Main declarations**

- `HeisenbergGroupN.eLpNorm_heisenbergHeatKernel_one`, `HeisenbergGroupN.memLp_heisenbergHeatKernel`
- `HeisenbergGroupN.integrable_mul_heisenbergHeatKernel_of_memLp`
- `HeisenbergGroupN.heisenbergHeatSemigroup_add_of_memLp`, `HeisenbergGroupN.heisenbergHeatSemigroup_sub_of_memLp`, `HeisenbergGroupN.heisenbergHeatSemigroup_const_mul`, `HeisenbergGroupN.abs_heisenbergHeatSemigroup_le_of_memLp`, `HeisenbergGroupN.heisenbergHeatSemigroup_mono_of_memLp`
- `MeasureTheory.MemLp.heisenbergHeatSemigroup`, `HeisenbergGroupN.eLpNorm_heisenbergHeatSemigroup_le`, `HeisenbergGroupN.heisenbergHeatSemigroup_heisenbergHeatSemigroup_of_memLp`
- `HeisenbergGroupN.exists_eLpNorm_heisenbergHeatSemigroup_ennreal_le`, `HeisenbergGroupN.exists_eLpNorm_heisenbergHeatSemigroup_rpow_le`, `HeisenbergGroupN.exists_abs_heisenbergHeatSemigroup_le_of_memLp`, `HeisenbergGroupN.heisenbergHeatSemigroupToZeroAtInftyOfMemLp`, `HeisenbergGroupN.exists_norm_heisenbergHeatSemigroupToZeroAtInftyOfMemLp_le`
- `HeisenbergGroupN.tendsto_eLpNorm_heisenbergHeatSemigroup_sub`, `HeisenbergGroupN.heisenbergHeatSemigroupLp`, `HeisenbergGroupN.heisenbergHeatSemigroupLp_add`, `HeisenbergGroupN.continuous_heisenbergHeatSemigroupLp`, `HeisenbergGroupN.heisenbergHeatSemigroupToLp`, `HeisenbergGroupN.tendsto_rpow_mul_eLpNorm_heisenbergHeatSemigroup_zero`, `HeisenbergGroupN.tendsto_rpow_mul_norm_heisenbergHeatSemigroupToLp_zero`

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for Lp semigroup, ultracontractive dispersive decay, and C0 smoothing on the Heisenberg group. (31 declarations; Driver & Melcher 2004; Bakry, Baudoin, Bonnefont & Chafaï 2008; Lust-Piquard 2003)

**Sources**: [Driver & Melcher 2004](https://doi.org/10.1016/j.jfa.2004.06.012), *Hypoelliptic heat kernel inequalities on the Heisenberg group*; [Bakry, Baudoin, Bonnefont & Chafaï 2008](https://doi.org/10.1016/j.jfa.2008.09.002), *On gradient bounds for the heat kernel on the Heisenberg group*; [Lust-Piquard 2003](https://doi.org/10.4064/cm97-2-9), *A simple-minded computation of heat kernels on Heisenberg groups*; [Thangavelu 1998](https://doi.org/10.1007/978-1-4612-1772-5), *Harmonic Analysis on the Heisenberg Group*; [Pazy 1983](https://doi.org/10.1007/978-1-4612-5561-1), *Semigroups of Linear Operators and Applications to Partial Differential Equations*


### Schwartz Heat Kernel and $C_0$ Contraction Semigroup on $\mathbf{H}_n$

`PaperLib.Analysis.HeisenbergHeat.SchwartzSemigroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HeisenbergHeat/SchwartzSemigroup.lean) · 21 public theorems · 6 definitions · 1,082 lines

This module establishes the Heisenberg group convolution representation of the heat semigroup, Schwartz-class rapid decay of all spatial derivatives of the unit-time Gaveau–Hulanicki heat kernel $h_1 \in \mathcal{S}(\mathbb{R}^n \times \mathbb{R}^n \times \mathbb{R}, \mathbb{R})$, and the strongly continuous contraction semigroup `HeisenbergGroupN.heisenbergHeatSemigroupZeroAtInfty` on $C_0(\mathbf{H}_n, \mathbb{R})$, together with pointwise Bochner-integral evaluation lemmas.

**Main declarations**

- `HeisenbergGroupN.heisenbergConv`, `HeisenbergGroupN.heisenbergConv_def`, `HeisenbergGroupN.heisenbergConv_eq_right`, `HeisenbergGroupN.heisenbergHeatSemigroup_eq_heisenbergConv`, `HeisenbergGroupN.heisenbergHeatKernel_heisenbergConv`
- `HeisenbergGroupN.heisenbergHeatSchwartz`, `HeisenbergGroupN.heisenbergHeatSchwartz_apply`
- `HeisenbergGroupN.zeroAtInftyEvalCLM`, `HeisenbergGroupN.zeroAtInftyEvalCLM_apply`, `HeisenbergGroupN.zeroAtInfty_intervalIntegral_apply`, `HeisenbergGroupN.zeroAtInfty_setIntegral_Ioo_apply`
- `HeisenbergGroupN.continuous_heisenbergHeatSemigroup_zeroAtInfty`, `HeisenbergGroupN.vanish_heisenbergHeatSemigroup_zeroAtInfty`, `HeisenbergGroupN.heisenbergHeatSemigroupZeroAtInfty`, `HeisenbergGroupN.heisenbergHeatSemigroupZeroAtInfty_apply`, `HeisenbergGroupN.heisenbergHeatSemigroupZeroAtInfty_of_nonpos`, `HeisenbergGroupN.heisenbergHeatSemigroupZeroAtInfty_zero`, `HeisenbergGroupN.norm_heisenbergHeatSemigroupZeroAtInfty_le`, `HeisenbergGroupN.opNorm_heisenbergHeatSemigroupZeroAtInfty_le`, `HeisenbergGroupN.heisenbergHeatSemigroupZeroAtInfty_mono`, `HeisenbergGroupN.heisenbergHeatSemigroupZeroAtInfty_nonneg`, `HeisenbergGroupN.heisenbergHeatSemigroupZeroAtInfty_pos`, `HeisenbergGroupN.heisenbergHeatSemigroupZeroAtInfty_add`, `HeisenbergGroupN.continuous_heisenbergHeatSemigroupZeroAtInfty`, `HeisenbergGroupN.continuous_uncurry_heisenbergHeatSemigroupZeroAtInfty`

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for Schwartz heat kernel convolution and C0 contraction semigroup on the Heisenberg group. (21 declarations; Hulanicki 1976; Krötz, Thangavelu & Xu 2005)

**Sources**: [Hulanicki 1976](https://doi.org/10.4064/sm-56-2-165-173), *The distribution of energy in the Brownian motion in the Gaussian field and analytic-hypoellipticity of certain subelliptic operators on the Heisenberg group*; [Krötz, Thangavelu & Xu 2005](https://doi.org/10.1016/j.jfa.2005.03.019), *The heat kernel transform for the Heisenberg group*; [Thangavelu 1998](https://doi.org/10.1007/978-1-4612-1772-5), *Harmonic Analysis on the Heisenberg Group*; [Pazy 1983](https://doi.org/10.1007/978-1-4612-5561-1), *Semigroups of Linear Operators and Applications to Partial Differential Equations*


### Gaussian Heat-Kernel Weight Convolution on Upper Ahlfors Regular Spaces

`PaperLib.Analysis.HeisenbergHeat.WeightConvolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HeisenbergHeat/WeightConvolution.lean) · 37 public theorems · 1 definitions · 1,284 lines

This module develops dyadic-shell integrability bounds and linear heat-semigroup polynomial weight decay estimates for measurable heat-type kernels satisfying a Gaussian upper bound on general upper Ahlfors $Q$-regular metric measure spaces $(X, d, \mu)$.

**Main declarations**

- `MeasureTheory.HasGaussianKernelUpperBound`, `MeasureTheory.hasGaussianKernelUpperBound_def`, `MeasureTheory.hasGaussianKernelUpperBound_iff`: predicate for measurable nonnegative kernels on $(0, \infty) \times X \times X$ with uniform $L^1$ bound and Gaussian pointwise upper bound $C_K t^{-Q/2} \exp(-c_K d(x,y)^2 / t)$, together with accessor and monotonicity lemmas.
- `MeasureTheory.IsUpperAhlforsRegularWith.measure_closedBall_zero`, `MeasureTheory.IsUpperAhlforsRegularWith.sigmaFinite`: zero-radius nullity ($Q > 0$) and $\sigma$-finiteness of upper Ahlfors $Q$-regular measures.
- `MeasureTheory.lintegral_one_add_dist_sq_rpow_le`, `MeasureTheory.integrable_one_add_dist_sq_rpow`, `MeasureTheory.lintegral_dist_rpow_closedBall_le`, `MeasureTheory.lintegral_exp_neg_dist_sq_le`, `MeasureTheory.integrable_exp_neg_dist_sq`, `MeasureTheory.lintegral_one_add_dist_sq_rpow_closedBall_eq_le`: dyadic-shell integrability estimates for inhomogeneous polynomial weights ($\kappa > Q$ and $\kappa = Q$), homogeneous singular weights ($0 < \kappa < Q$), and Gaussians.
- `MeasureTheory.integrable_gaussianKernel_weight`, `MeasureTheory.exists_integral_gaussianKernel_weight_le_of_gt`, `MeasureTheory.integrable_gaussianKernel_hom_weight_of_lt`, `MeasureTheory.exists_integral_gaussianKernel_hom_weight_le_of_lt`, `MeasureTheory.exists_integral_gaussianKernel_weight_le_of_lt`, `MeasureTheory.exists_integral_gaussianKernel_weight_le_of_eq`: linear heat-semigroup decay estimates in the super-dimensional ($\kappa > Q$), sub-dimensional ($0 < \kappa < Q$, both homogeneous and inhomogeneous), and critical ($\kappa = Q$) regimes.
- `MeasureTheory.hasGaussianKernelUpperBound_heatKernel_real`, `MeasureTheory.not_hasGaussianKernelUpperBound_const_one_real`, `MeasureTheory.exists_hasGaussianKernelUpperBound_real`, `MeasureTheory.exists_not_hasGaussianKernelUpperBound_real`: nontrivial positive and negative witnesses on $(\mathbb{R}, \mathrm{volume})$ with $Q = 1$.
- `MeasureTheory.exists_one_add_rpow_mul_exp_neg_le`, `MeasureTheory.exists_rpow_mul_exp_neg_le`, `MeasureTheory.rpow_neg_le_mul`, `MeasureTheory.integrable_and_integral_le_of_lintegral_le`, `MeasureTheory.setLIntegral_kernel_mul_le_of_weight_le`, `MeasureTheory.setLIntegral_kernel_mul_le_of_kernel_le`: elementary polynomial-exponential decay, negative-power comparison, and `lintegral`-to-Bochner / set-`lintegral` helper bounds.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for Gaussian heat-kernel weight convolution on upper Ahlfors regular spaces. (37 declarations; Driver & Melcher 2004; Lust-Piquard 2003)

**Sources**: [Driver & Melcher 2004](https://doi.org/10.1016/j.jfa.2004.06.012), *Hypoelliptic heat kernel inequalities on the Heisenberg group*; [Lust-Piquard 2003](https://doi.org/10.4064/cm97-2-9), *A simple-minded computation of heat kernels on Heisenberg groups*; [Stein 1993](https://doi.org/10.1515/9781400883929), *Harmonic Analysis (PMS-43)*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*


### Weighted Measurable Bounded Spaces, Power-Law Contractions, and Volterra Uniqueness

`PaperLib.Analysis.HeisenbergHeat.WeightedPicard` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HeisenbergHeat/WeightedPicard.lean) · 33 public theorems · 4 definitions · 891 lines

Domain-agnostic functional-analytic infrastructure for Picard iteration in weighted $L^\infty$ spaces of measurable real-valued functions, mean-value Lipschitz bounds for superlinear power nonlinearities, closed-ball Banach fixed-point theorems in supercritical, subcritical, and critical lifespan regimes, and measurability-free iterated Volterra uniqueness.

**Main declarations**

- `MeasureTheory.IsPosWeight`: typeclass asserting pointwise positivity `∀ x, 0 < w x` of a real weight `w : Ω → ℝ`, with `isPosWeight_iff` and `isPosWeight_pos`.
- `MeasureTheory.WeightedBoundedFun`: bundled space of measurable functions `f : Ω → ℝ` satisfying `∃ C ≥ 0, ∀ x, w x * |f x| ≤ C`, equipped with `FunLike`, `AddCommGroup`, `Module ℝ`, `NormedAddCommGroup`, `NormedSpace ℝ`, and `CompleteSpace` (for `[IsPosWeight w]`), together with `ofFun`, `norm_def`, `weight_mul_abs_le_norm`, `norm_le_iff`, and `abs_le_norm_div_weight`.
- `Real.abs_rpow_sub_rpow_le_of_nonneg`, `Real.abs_abs_rpow_sub_abs_rpow_le`: Lagrange mean-value Lipschitz inequalities for `x ↦ x ^ p` and `a ↦ |a| ^ p` with `1 < p`.
- `existsUnique_fixedPoint_closedBall_of_power_bound`: closed-ball Banach contraction for operators satisfying superlinear power growth and Lipschitz bounds.
- `exists_eps_fixedPoint_supercritical`, `exists_time_fixedPoint_subcritical`, `exists_time_fixedPoint_critical`: parameter-regime specializations yielding global small-data existence, algebraic subcritical lifespan `T ≤ C * ε ^ (-(p - 1) / (1 - θ))`, and exponential critical lifespan `T ≤ exp (C * ε ^ (-(p - 1)))`.
- `MeasureTheory.eq_zero_of_volterra_poly_bound`, `MeasureTheory.eq_zero_of_volterra_poly_bound_Ici`: measurability-free iterated-polynomial Volterra uniqueness on `[0, T)` and `[0, ∞)`.
- Concrete positive and negative witnesses on `ℝ`: `MeasureTheory.isPosWeight_one_add_sq`, `MeasureTheory.not_isPosWeight_sq`, `MeasureTheory.invOneAddSqWeightedFun`, `MeasureTheory.norm_invOneAddSqWeightedFun`, `MeasureTheory.not_weightedBounded_const_one`, and `existsUnique_fixedPoint_real_power_witness`.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for weighted measurable bounded spaces, power-law contractions, and Volterra uniqueness. (33 declarations; Driver & Melcher 2004; Bakry, Baudoin, Bonnefont & Chafaï 2008)

**Sources**: [Driver & Melcher 2004](https://doi.org/10.1016/j.jfa.2004.06.012), *Hypoelliptic heat kernel inequalities on the Heisenberg group*; [Bakry, Baudoin, Bonnefont & Chafaï 2008](https://doi.org/10.1016/j.jfa.2008.09.002), *On gradient bounds for the heat kernel on the Heisenberg group*; [Pazy 1983](https://doi.org/10.1007/978-1-4612-5561-1), *Semigroups of Linear Operators and Applications to Partial Differential Equations*; [Hytönen, van Neerven, Veraar & Weis 2016](https://doi.org/10.1007/978-3-319-48520-1), *Analysis in Banach Spaces*


