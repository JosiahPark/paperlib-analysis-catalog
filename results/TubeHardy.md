# Tube Hardy

Area `PaperLib.Analysis.TubeHardy` of DeepMind's PaperLib: 11 modules, 270 public theorems, 45 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BoundaryExtension` | 15 | Tube Hardy Shift Continuity, Closure Slice Convexity, and Closed Boundary Range |
| `BoundaryIsometry` | 9 | Tube Hardy Exact $L^p$ Boundary Isometry and Inverse Cayley Equivalence |
| `CayleyMeasure` | 46 | Tube–Polydisc Cayley Maps and Weighted Lebesgue–Haar Pullback Measure |
| `CayleyTransfer` | 24 | Tube–Polydisc Cayley Transfer, Boundary Values, and $L^p(\mathbb{R}^n)$ Convergence |
| `Defs` | 93 | Tube Domains, Octant Cones, and the Tube Hardy Predicate $H^p(T_B)$ ($0 < p < \infty$) |
| `DiskNontangential` | 15 | Circle and Polydisc Stolz Maximal Inequalities on $\mathbb{T}^d$ |
| `InteriorBounds` | 9 | Subharmonic Area Bounds, Completeness, and Slice Continuity on Tube Hardy Spaces |
| `PolydiscBoundary` | 10 | Multivariate Polydisc Radial Convergence, Boundary $L^p$ Isometry, and Unrestricted NTBL |
| `PolydiscRadial` | 4 | Polydisc Polynomial Approximation, Stolz Oscillation, and 1D Radial Limits |
| `SliceConvexity` | 3 | Convexity and Monotonicity of Tube Hardy Horizontal Slice Integrals |
| `Space` | 42 | The Bundled Tube Hardy Space `Complex.TubeHardy p B` ($0 < p < \infty$) |

### Tube Hardy Shift Continuity, Closure Slice Convexity, and Closed Boundary Range

`PaperLib.Analysis.TubeHardy.BoundaryExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TubeHardy/BoundaryExtension.lean) · 15 public theorems · 5 definitions · 1,105 lines

Flags: 1 formalization caveat

This module establishes vertical-shift continuity, the full closure slice convexity and boundary supremum theorem on $\overline{\Gamma_\sigma}$, and closedness of the non-tangential boundary value subspace in `Lp ℂ (ENNReal.ofReal p) volume` for `Complex.TubeHardy p (octantCone σ)` (`0 < p < ∞`):

- `Complex.TubeHardy.tubeExtSlice` and `Complex.TubeHardy.tubeExtSliceIntegral`;
- `Complex.TubeHardy.continuous_shiftOp` and `Complex.TubeHardy.tendsto_shiftOp`;
- `Complex.TubeHardy.continuousOn_tubeExtSliceIntegral`, `Complex.TubeHardy.convexOn_tubeExtSliceIntegral`, and `Complex.TubeHardy.tubeExtSliceIntegral_eq_norm_rpow_of_closure`;
- `Complex.TubeHardy.lpClosure`, `Complex.TubeHardy.tubeBoundaryLp`, `Complex.TubeHardy.coeFn_tubeBoundaryLp`, `Complex.TubeHardy.norm_tubeBoundaryLp`, `Complex.TubeHardy.tubeBoundaryRange`, and `Complex.TubeHardy.mem_tubeBoundaryRange_of_lpClosure`.

**Public declarations** (extracted from source; the module docstring lists none)

`tubeExtSlice`, `tubeExtSliceIntegral`, `tubeExtSlice_zero`, `tubeExtSlice_ae_eq_tubeSlice`, `tubeExtSliceIntegral_eq_norm_rpow_shiftOp`, `tubeExtSliceIntegral_eq_of_mem`, `tubeExtSliceIntegral_zero`, `continuous_shiftOp`, `tendsto_shiftOp`, `continuousOn_tubeExtSliceIntegral`, `convexOn_tubeExtSliceIntegral`, `tubeExtSliceIntegral_eq_norm_rpow_of_closure`, `lpClosure`, `mem_lpClosure_iff`, `tubeBoundaryLp`, `coeFn_tubeBoundaryLp`, `norm_tubeBoundaryLp`, `tubeBoundaryRange`, `mem_tubeBoundaryRange_iff`, `mem_tubeBoundaryRange_of_lpClosure`

**Literature-linked results**

- *theorem, exact match* — Vertical-shift continuity, closure slice convexity, boundary supremum equality, and closedness of the boundary-value range in Lᵖ(ℝⁿ). (15 declarations; Bochner 1944; Stein & Weiss 1960; Koranyi 1965)

**Sources**: [Stein & Weiss 1972](https://doi.org/10.1515/9781400883899), *Introduction to Fourier Analysis on Euclidean Spaces (PMS-32)*; [Garnett 2007](https://doi.org/10.1007/0-387-49763-3), *Bounded Analytic Functions*; [Bochner 1944](https://doi.org/10.2307/1969298), *Boundary Values of Analytic Functions in Several Variables and of Almost Periodic Functions*; [Stein & Weiss 1960](https://doi.org/10.1007/bf02546524), *On the theory of harmonic functions of several variables: I. The theory of Hp-spaces*; [Koranyi 1965](https://doi.org/10.2307/1970645), *The Poisson Integral for Generalized Half-Planes and Bounded Symmetric Domains*


### Tube Hardy Exact $L^p$ Boundary Isometry and Inverse Cayley Equivalence

`PaperLib.Analysis.TubeHardy.BoundaryIsometry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TubeHardy/BoundaryIsometry.lean) · 9 public theorems · 2 definitions · 680 lines

This module establishes the exact $L^p$ boundary isometry and inverse Cayley equivalence for `Complex.TubeHardy p (octantCone σ)` for all `0 < p < ∞`:

- `Complex.TubeHardy.integral_norm_tubeBoundaryValue_rpow`: $\int_{\mathbb{R}^n} |f_\sigma(x)|^p\,dx = \|f\|_{H^p}^p$;
- `Complex.TubeHardy.norm_toPolydisc_rpow` and `Complex.TubeHardy.norm_toPolydisc`;
- `Complex.TubeHardy.fromPolydisc`, `Complex.TubeHardy.tubeHardyEquivPolydisc`, and `Complex.TubeHardy.norm_fromPolydisc`.

**Public declarations** (extracted from source; the module docstring lists none)

`integral_norm_tubeBoundaryValue_rpow`, `integral_norm_tubeBoundaryValue_rpow_firstOctant`, `norm_toPolydisc_rpow`, `norm_toPolydisc`, `isTubeHardy_fromPolydiscRaw`, `fromPolydisc`, `fromPolydisc_apply_of_mem`, `toPolydisc_fromPolydisc`, `fromPolydisc_toPolydisc`, `tubeHardyEquivPolydisc`, `norm_fromPolydisc`

**Literature-linked results**

- *theorem, exact match* — Exact Lᵖ(ℝⁿ) boundary-value norm isometry and full inverse Cayley equivalence for octant tube Hardy spaces Hᵖ(T_{Γ_σ}) (0 &lt; p &lt; ∞). (9 declarations; Bochner 1944; Koranyi 1965; Stein & Weiss 1960)

**Sources**: [Stein & Weiss 1972](https://doi.org/10.1515/9781400883899), *Introduction to Fourier Analysis on Euclidean Spaces (PMS-32)*; [Garnett 2007](https://doi.org/10.1007/0-387-49763-3), *Bounded Analytic Functions*; [Bochner 1944](https://doi.org/10.2307/1969298), *Boundary Values of Analytic Functions in Several Variables and of Almost Periodic Functions*; [Koranyi 1965](https://doi.org/10.2307/1970645), *The Poisson Integral for Generalized Half-Planes and Bounded Symmetric Domains*; [Stein & Weiss 1960](https://doi.org/10.1007/bf02546524), *On the theory of harmonic functions of several variables: I. The theory of Hp-spaces*


### Tube–Polydisc Cayley Maps and Weighted Lebesgue–Haar Pullback Measure

`PaperLib.Analysis.TubeHardy.CayleyMeasure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TubeHardy/CayleyMeasure.lean) · 46 public theorems · 8 definitions · 684 lines

This module provides the coordinatewise upper-half-plane–to–polydisc Cayley transform $\beta(z) = (i - z)/(i + z)$ and proves the exact Jacobian pushforward identity between the normalized Haar measure `polydiscTorusMeasure n` on $\mathbb{T}^n$ and Lebesgue measure on $\mathbb{R}^n$ weighted by $\prod_{i=1}^n (\pi (1 + x_i^2))^{-1}$:

1. **Cayley maps**: `Complex.cayleyUHP`, `Complex.cayleyDisc`, `Complex.tubeCayley`, `Complex.tubeCayleyInv`, algebraic/holomorphic properties, and the boundary identity `Complex.cayleyUHP_ofReal_eq_circleChar`.
2. **Boundary Jacobian and measure transport**: `Complex.realToTorus`, `Complex.torusToReal`, `Complex.cayleyWeightNN`, `Complex.measurableEmbedding_realToTorus`, `Complex.measurePreserving_realToTorus`, `Complex.ae_polydiscTorusMeasure_iff_ae_real`, `Complex.integrable_polydiscTorusMeasure_iff`, and `Complex.integral_polydiscTorusMeasure_eq`.

**Public declarations** (extracted from source; the module docstring lists none)

`cayleyUHP`, `cayleyDisc`, `tubeCayley`, `tubeCayleyInv`, `cayleyUHP_def`, `cayleyDisc_def`, `tubeCayley_apply`, `tubeCayleyInv_apply`, `one_add_ne_zero_of_norm_lt_one`, `one_add_mem_slitPlane_of_norm_lt_one`, `one_add_reg_mem_slitPlane`, `norm_cayleyUHP_lt_one_iff`, `norm_cayleyUHP_le_one_iff`, `one_add_cayleyUHP`, `one_sub_cayleyUHP`, `one_add_reg_cayleyUHP`, `one_add_cayleyUHP_ofReal_mem_slitPlane`, `cayleyDisc_cayleyUHP`, `cayleyUHP_cayleyDisc`, `add_I_cayleyDisc_ne_zero`, `cayleyDisc_im_nonneg`, `cayleyDisc_im_pos`, `differentiableOn_cayleyUHP`, `differentiableOn_cayleyDisc`, `differentiableOn_tubeCayley`, `differentiableOn_tubeCayleyInv`, `cayleyUHP_ofReal_eq_circleChar`, `one_add_cayleyUHP_ofReal_norm_sq`, `one_add_reg_cayleyUHP_ofReal_norm_ge`, `realToTorus`, `realToTorus_apply`, `circleChar_realToTorus`, `torusToReal`, `cayleyWeightNN`, `cayleyWeight`, `cayleyWeightNN_apply`, `cayleyWeight_pos`, `continuous_realToTorus`, `measurable_realToTorus`, `continuous_cayleyWeightNN` …

**Literature-linked results**

- *theorem, exact match* — Bijectivity, holomorphy, and exact Jacobian pushforward identity relating normalized Haar measure on 𝕋ⁿ to weighted Lebesgue measure on ℝⁿ. (46 declarations; Koranyi 1965; Bochner 1944)

**Sources**: [Stein & Weiss 1972](https://doi.org/10.1515/9781400883899), *Introduction to Fourier Analysis on Euclidean Spaces (PMS-32)*; [Garnett 2007](https://doi.org/10.1007/0-387-49763-3), *Bounded Analytic Functions*; [Conway 1978](https://doi.org/10.1007/978-1-4612-6313-5), *Functions of One Complex Variable I*; [Koranyi 1965](https://doi.org/10.2307/1970645), *The Poisson Integral for Generalized Half-Planes and Bounded Symmetric Domains*; [Bochner 1944](https://doi.org/10.2307/1969298), *Boundary Values of Analytic Functions in Several Variables and of Almost Periodic Functions*


### Tube–Polydisc Cayley Transfer, Boundary Values, and $L^p(\mathbb{R}^n)$ Convergence

`PaperLib.Analysis.TubeHardy.CayleyTransfer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TubeHardy/CayleyTransfer.lean) · 24 public theorems · 5 definitions · 1,373 lines

Flags: 1 formalization caveat

This module transfers `Complex.TubeHardy p (octantCone σ)` to `PolydiscHardy p n` via the Cayley transform and proves unrestricted product nontangential boundary limits and $L^p(\mathbb{R}^n)$ boundary convergence for all $0 < p < \infty$:

1. **Cayley pullback into `PolydiscHardy p n`**: `Complex.TubeHardy.toPolydisc` constructed via Fatou regularization $(1 + w_i + \eta(1 - w_i))^{-2/p}$ ($\eta \to 0^+$) and vertical shifts $z + i \delta$ ($\delta \to 0^+$), with `Complex.TubeHardy.norm_toPolydisc_rpow_le` ($\|\mathrm{toPolydisc}\, f\|^p \le (4\pi)^{-n} \|f\|^p$).
2. **Intrinsic boundary limit, unrestricted NTBL, and $L^p(\mathbb{R}^n)$ convergence**: `Complex.tubeStolzCone`, `Complex.TubeHardy.tubeBoundaryValue`, `Complex.TubeHardy.ae_tendsto_tubeNTBL`, `Complex.TubeHardy.integrable_norm_tubeBoundaryValue_rpow`, and `Complex.TubeHardy.tendsto_tubeSlice_sub_tubeBoundaryValue`.

**Public declarations** (extracted from source; the module docstring lists none)

`toPolydiscRaw`, `differentiableOn_toPolydiscRaw`, `polydiscRadialMean_toPolydiscRaw_le`, `toPolydiscRaw_norm_bound`, `toPolydisc`, `toPolydisc_apply_of_mem`, `tubeCayley_reconstruct`, `norm_toPolydisc_rpow_le`, `tubeStolzCone`, `mem_tubeStolzCone_iff`, `tubePoint_mem_tubeStolzCone`, `octantReflect_mem_tubeStolzCone_iff`, `cayleyUHP_stolz_bound`, `tubeCayley_mem_productStolzCone_of_firstOctant`, `tubeCayley_tubePoint_mem_productStolzCone`, `firstOctantEquiv`, `firstOctantEquiv_apply`, `firstOctantEquiv_symm_apply`, `norm_firstOctantEquiv`, `tubeBoundaryValue`, `tubeBoundaryValue_octantEquiv`, `tubeBoundaryValue_firstOctant_ae_eq`, `ae_tendsto_tubeNTBL_firstOctant`, `ae_tendsto_tubeNTBL`, `aestronglyMeasurable_tubeBoundaryValue`, `integral_norm_tubeBoundaryValue_rpow_eq_toPolydisc`, `integrable_norm_tubeBoundaryValue_rpow`, `integral_norm_tubeBoundaryValue_rpow_le`, `tendsto_tubeSlice_sub_tubeBoundaryValue`

**Literature-linked results**

- *theorem, exact match* — Holomorphy, radial-mean bounds, unrestricted product nontangential a.e. boundary limits, and Lᵖ(ℝⁿ) boundary convergence for octant tube Hardy spaces. (24 declarations; Bochner 1944; Koranyi 1965; Stein & Weiss 1960)

**Sources**: [Stein & Weiss 1972](https://doi.org/10.1515/9781400883899), *Introduction to Fourier Analysis on Euclidean Spaces (PMS-32)*; [Garnett 2007](https://doi.org/10.1007/0-387-49763-3), *Bounded Analytic Functions*; [Bochner 1944](https://doi.org/10.2307/1969298), *Boundary Values of Analytic Functions in Several Variables and of Almost Periodic Functions*; [Koranyi 1965](https://doi.org/10.2307/1970645), *The Poisson Integral for Generalized Half-Planes and Bounded Symmetric Domains*; [Stein & Weiss 1960](https://doi.org/10.1007/bf02546524), *On the theory of harmonic functions of several variables: I. The theory of Hp-spaces*


### Tube Domains, Octant Cones, and the Tube Hardy Predicate $H^p(T_B)$ ($0 < p < \infty$)

`PaperLib.Analysis.TubeHardy.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TubeHardy/Defs.lean) · 93 public theorems · 13 definitions · 861 lines

This module establishes the geometric and measure-theoretic foundations for multidimensional tube Hardy spaces $H^p(T_B)$ ($0 < p < \infty$) over open bases $B \subseteq \mathbb{R}^n$:

1. **Tube domains and coordinates**: `Complex.imagTubeDomain B` ($T_B = \{z = x + i y \in \mathbb{C}^n : y \in B\}$), `Complex.tubePoint x y` ($x + i y$), and horizontal slices `Complex.tubeSlice F y x = F (x + i y)`.
2. **Octant cones and reflections**: `Complex.octantSign` ($\pm 1$), `Complex.octantCone σ` ($\Gamma_\sigma = \{y \in \mathbb{R}^n : \sigma_i y_i > 0\}$), `Complex.firstOctant n`, and the involutive coordinate reflection `Complex.octantReflect σ` together with Lebesgue measure preservation `Complex.measurePreserving_octantRealReflect`.
3. **Tube Hardy functionals and predicate**: `Complex.tubeHardyLIntegral`, `Complex.tubeHardyNormPow`, `Complex.tubeHardyNorm`, `Complex.tubeSliceIntegral`, and `Complex.IsTubeHardy p B F` with uniform-bound characterization, algebraic/shift closure, and exact octant-reflection invariance.

**Public declarations** (extracted from source; the module docstring lists none)

`imagTubeDomain`, `imagTubeDomain_def`, `mem_imagTubeDomain_iff`, `isOpen_imagTubeDomain`, `imagTubeDomain_mono`, `imagTubeDomain_empty`, `imagTubeDomain_univ`, `closure_imagTubeDomain`, `tubePoint`, `tubePoint_def`, `tubePoint_apply`, `tubePoint_re`, `tubePoint_im`, `tubePoint_re_im`, `mem_imagTubeDomain_tubePoint_iff`, `tubePoint_zero_right`, `tubePoint_add_imag`, `continuous_tubePoint`, `continuous_tubePoint_left`, `continuous_tubePoint_right`, `tubeSlice`, `tubeSlice_def`, `tubeSlice_apply`, `octantSign`, `octantSign_def`, `octantSign_true`, `octantSign_false`, `octantSign_ne_zero`, `octantSign_sq`, `abs_octantSign`, `octantCone`, `octantCone_def`, `mem_octantCone_iff`, `isOpen_octantCone`, `convex_octantCone`, `nonempty_octantCone`, `firstOctant`, `firstOctant_def`, `mem_firstOctant_iff`, `isOpen_firstOctant` …

**Literature-linked results**

- *theorem, exact match* — Openness, monotonicity, convexity, scaling, and basic slice-integrability properties of tube domains, octant cones, and tube Hardy predicates. (93 declarations; Bochner 1944; Stein & Weiss 1960; Fefferman & Stein 1972)

**Sources**: [Stein & Weiss 1972](https://doi.org/10.1515/9781400883899), *Introduction to Fourier Analysis on Euclidean Spaces (PMS-32)*; [Stein 1971](https://doi.org/10.1515/9781400883882), *Singular Integrals and Differentiability Properties of Functions*; [Bochner 1944](https://doi.org/10.2307/1969298), *Boundary Values of Analytic Functions in Several Variables and of Almost Periodic Functions*; [Stein & Weiss 1960](https://doi.org/10.1007/bf02546524), *On the theory of harmonic functions of several variables: I. The theory of Hp-spaces*; [Fefferman & Stein 1972](https://doi.org/10.1007/bf02392215), *Hp spaces of several variables*


### Circle and Polydisc Stolz Maximal Inequalities on $\mathbb{T}^d$

`PaperLib.Analysis.TubeHardy.DiskNontangential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TubeHardy/DiskNontangential.lean) · 15 public theorems · 4 definitions · 946 lines

This module establishes the 1D and multivariate product Stolz nontangential maximal inequalities on `PolydiscHardy p d` ($0 < p < \infty$, $d \in \mathbb{N}$):

1. **1D Stolz-cone Poisson and maximal bounds (`PolydiscHardyMaximal`)**:
- `PolydiscHardyMaximal.norm_circleChar_sub_le` and `PolydiscHardyMaximal.exists_circleChar_eq`: chord–arc Lipschitz bound and polar factorization on `AddCircle (1 : ℝ)`.
- `PolydiscHardyMaximal.poissonKernel_stolz_le`: for `w = r * circleChar φ` (`0 ≤ r < 1`) satisfying `‖w - circleChar θ‖ ≤ β * (1 - r)`, the Poisson kernel satisfies `P_r(φ - ψ) ≤ (1 + 2 * β) ^ 2 * P_r(θ - ψ)`.
- `PolydiscHardyMaximal.stolzMaximalE`, `PolydiscHardyMaximal.stolzOpenMaximalE`, `PolydiscHardyMaximal.measurable_stolzOpenMaximalE`, `PolydiscHardyMaximal.stolzOpenMaximalE_rpow_le_uncenteredMaximal`, and `PolydiscHardyMaximal.lintegral_stolzOpenMaximalE_rpow_le`: 1D Stolz nontangential maximal function and its $L^s(\mathbb{T})$ Hardy–Littlewood maximal bound for all `s > 0`.
2. **Product Stolz maximal inequality on $\mathbb{T}^d$ (`PolydiscHardy`)**:
- `PolydiscHardy.productStolzCone` and `PolydiscHardy.productStolzMaximalE`, together with `measurable_productStolzMaximalE` and `polydiscRadialPoint_mem_productStolzCone`;
- `PolydiscHardy.lintegral_productStolzMaximalE_rpow_le_of_continuousOn`: product $L^s$ Stolz maximal bound on the closed polydisc via coordinate-by-coordinate Fubini induction on `d` after slight radial dilation;
- `PolydiscHardy.lintegral_productStolzMaximalE_rpow_le`: global $L^p$ product Stolz maximal inequality for every `f : PolydiscHardy p d` (`0 < p < ∞`).

**Public declarations** (extracted from source; the module docstring lists none)

`norm_circleChar_sub_le`, `exists_circleChar_eq`, `poissonKernel_stolz_le`, `stolzMaximalE`, `enorm_apply_le_stolzMaximalE`, `stolzOpenMaximalE`, `stolzMaximalE_le_stolzOpenMaximalE`, `measurable_stolzOpenMaximalE`, `stolzOpenMaximalE_rpow_le_uncenteredMaximal`, `lintegral_stolzOpenMaximalE_rpow_le`, `productStolzCone`, `productStolzCone_def`, `mem_productStolzCone_iff`, `productStolzMaximalE`, `enorm_apply_le_productStolzMaximalE`, `measurable_productStolzMaximalE`, `polydiscRadialPoint_mem_productStolzCone`, `lintegral_productStolzMaximalE_rpow_le_of_continuousOn`, `lintegral_productStolzMaximalE_rpow_le`

**Literature-linked results**

- *theorem, exact match* — Poisson kernel Stolz bounds, measurability, and Lᵖ(𝕋ᵈ) maximal inequalities for 1D and product Stolz nontangential maximal operators (0 &lt; p &lt; ∞). (15 declarations; Marcinkiewicz & Zygmund 1939; Burkholder, Gundy & Silverstein 1971; Fefferman & Stein 1972)

**Sources**: [Garnett 2007](https://doi.org/10.1007/0-387-49763-3), *Bounded Analytic Functions*; [Stein 1971](https://doi.org/10.1515/9781400883882), *Singular Integrals and Differentiability Properties of Functions*; [Zygmund 2003](https://doi.org/10.1017/cbo9781316036587), *Trigonometric Series*; [Marcinkiewicz & Zygmund 1939](https://doi.org/10.4064/fm-32-1-122-132), *On the summability of double Fourier series*; [Burkholder, Gundy & Silverstein 1971](https://doi.org/10.1090/s0002-9947-1971-0274767-6), *A maximal function characterization of the class Hᵖ*; [Fefferman & Stein 1972](https://doi.org/10.1007/bf02392215), *Hp spaces of several variables*


### Subharmonic Area Bounds, Completeness, and Slice Continuity on Tube Hardy Spaces

`PaperLib.Analysis.TubeHardy.InteriorBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TubeHardy/InteriorBounds.lean) · 9 public theorems · 0 definitions · 945 lines

This module establishes the interior pointwise estimates, completeness, and slice-integral continuity properties of `Complex.TubeHardy p B` ($0 < p < \infty$):

1. **1D and polydisc subharmonic area bounds**: `Complex.norm_rpow_le_circleAverage_of_ball`, `Complex.mul_norm_rpow_le_disc_lintegral`, and `Complex.mul_norm_rpow_le_polydisc_lintegral`.
2. **Tube strip and shifted-octant pointwise bounds**:
- `Complex.TubeHardy.norm_apply_le_of_box_subset` and `Complex.TubeHardy.norm_apply_le_of_ball_subset` (interior bound on subsets $B_0 \subseteq B$ at positive distance $\varepsilon > 0$ from $B^c$);
- `Complex.TubeHardy.norm_apply_le_firstOctant` and `Complex.TubeHardy.norm_shift_le_firstOctant` with the sharp constant $(2/\pi)^{n/p}$;
- `Complex.TubeHardy.norm_shift_le_octantCone` for general octant cones.
3. **Completeness of `Complex.TubeHardy p B`** (`instCompleteSpace`) for every open base $B$ and $0 < p < \infty$, via uniform Cauchyness on compactly contained balls, `TendstoUniformlyOn` holomorphy, and Fatou's lemma on horizontal slices.
4. **Continuity of horizontal slice integrals** (`Complex.TubeHardy.continuousOn_tubeSliceIntegral`) on any open base $B$ via a subharmonic polydisc area majorant and Fubini's theorem.

**Public declarations** (extracted from source; the module docstring lists none)

`norm_rpow_le_circleAverage_of_ball`, `mul_norm_rpow_le_disc_lintegral`, `mul_norm_rpow_le_polydisc_lintegral`, `norm_apply_le_of_box_subset`, `norm_apply_le_of_ball_subset`, `norm_apply_le_firstOctant`, `norm_shift_le_firstOctant`, `norm_shift_le_octantCone`, `continuousOn_tubeSliceIntegral`

**Literature-linked results**

- *theorem, exact match* — 1D and polydisc subharmonic area bounds, interior pointwise estimates on boxes and balls, completeness, and slice-integral continuity for Hᵖ(T_B). (9 declarations; Stein & Weiss 1960; Stein 1961; Bochner 1944)

**Sources**: [Stein & Weiss 1972](https://doi.org/10.1515/9781400883899), *Introduction to Fourier Analysis on Euclidean Spaces (PMS-32)*; [Garnett 2007](https://doi.org/10.1007/0-387-49763-3), *Bounded Analytic Functions*; [Stein & Weiss 1960](https://doi.org/10.1007/bf02546524), *On the theory of harmonic functions of several variables: I. The theory of Hp-spaces*; [Stein 1961](https://doi.org/10.1007/bf02545785), *On the theory of harmonic functions of several variables: II. Behavior near the boundary*; [Bochner 1944](https://doi.org/10.2307/1969298), *Boundary Values of Analytic Functions in Several Variables and of Almost Periodic Functions*


### Multivariate Polydisc Radial Convergence, Boundary $L^p$ Isometry, and Unrestricted NTBL

`PaperLib.Analysis.TubeHardy.PolydiscBoundary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TubeHardy/PolydiscBoundary.lean) · 10 public theorems · 2 definitions · 890 lines

Flags: 1 formalization caveat

This module extends the one-dimensional and polynomial-approximation machinery of `PaperLib.Analysis.TubeHardy.PolydiscRadial` to all dimensions `d : ℕ` and all exponents `0 < p < ∞`:

1. **Multidimensional slice reduction and radial convergence**: `PolydiscHardy.radOsc` and `PolydiscHardy.ae_tendsto_radial` via diagonal torus slices and Haar translation invariance.
2. **Boundary value, strong radial convergence, monomial density, $L^p$ isometry, and unrestricted product NTBL**:
- `PolydiscHardy.boundaryValue`, `PolydiscHardy.ae_tendsto_radial_boundaryValue`, and `PolydiscHardy.aestronglyMeasurable_boundaryValue`;
- `PolydiscHardy.tendsto_integral_radialSlice_sub_boundaryValue` ($L^p(\mathbb{T}^d)$ boundary convergence) and `PolydiscHardy.integral_norm_boundaryValue_rpow` (`∫ θ, ‖boundaryValue f θ‖ ^ p = ‖f‖ ^ p`);
- `PolydiscHardy.tendsto_radDil` and `PolydiscHardy.dense_span_monomial`;
- `PolydiscHardy.ae_exists_nontangential_limit` (simultaneous unrestricted product nontangential boundary limit across every aperture `β : Fin d → ℝ` with `0 < β i`).

**Public declarations** (extracted from source; the module docstring lists none)

`radOsc`, `ae_tendsto_radial`, `boundaryValue`, `boundaryValue_def`, `ae_tendsto_radial_boundaryValue`, `aestronglyMeasurable_boundaryValue`, `integrable_norm_boundaryValue_rpow`, `tendsto_integral_radialSlice_sub_boundaryValue`, `integral_norm_boundaryValue_rpow`, `tendsto_radDil`, `dense_span_monomial`, `ae_exists_nontangential_limit`

**Literature-linked results**

- *theorem, exact match* — Almost-everywhere radial and unrestricted nontangential boundary convergence, measurability, and Lᵖ(𝕋ᵈ) boundary norm isometry for PolydiscHardy p d. (10 declarations; Marcinkiewicz & Zygmund 1939; Bochner 1944)

**Sources**: [Garnett 2007](https://doi.org/10.1007/0-387-49763-3), *Bounded Analytic Functions*; [Zygmund 2003](https://doi.org/10.1017/cbo9781316036587), *Trigonometric Series*; [Marcinkiewicz & Zygmund 1939](https://doi.org/10.4064/fm-32-1-122-132), *On the summability of double Fourier series*; [Bochner 1944](https://doi.org/10.2307/1969298), *Boundary Values of Analytic Functions in Several Variables and of Almost Periodic Functions*


### Polydisc Polynomial Approximation, Stolz Oscillation, and 1D Radial Limits

`PaperLib.Analysis.TubeHardy.PolydiscRadial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TubeHardy/PolydiscRadial.lean) · 4 public theorems · 1 definitions · 1,427 lines

This module proves the one-dimensional and polynomial-approximation ingredients for `PolydiscHardy p d` (`0 < p < ∞`):

1. **Monomial approximation and Stolz oscillation**: `PolydiscHardy.exists_monomial_sum_approx_radDil`, `PolydiscHardy.stolzOsc`, and `PolydiscHardy.ae_nontangential_of_mem_closure_span_monomial`.
2. **One-dimensional Parseval and Blaschke–Montel radial limits**: `PolydiscHardy.tendsto_radDil_two_oneD` and `PolydiscHardy.ae_tendsto_radial_oneD` for all `0 < p < ∞`.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_monomial_sum_approx_radDil`, `stolzOsc`, `ae_nontangential_of_mem_closure_span_monomial`, `tendsto_radDil_two_oneD`, `ae_tendsto_radial_oneD`

**Literature-linked results**

- *theorem, exact match* — Monomial approximation of radial dilations, vanishing Stolz oscillation on closures of monomial spans, and 1D a.e. radial limit existence. (4 declarations; Marcinkiewicz & Zygmund 1939; Burkholder, Gundy & Silverstein 1971)

**Sources**: [Garnett 2007](https://doi.org/10.1007/0-387-49763-3), *Bounded Analytic Functions*; [Zygmund 2003](https://doi.org/10.1017/cbo9781316036587), *Trigonometric Series*; [Marcinkiewicz & Zygmund 1939](https://doi.org/10.4064/fm-32-1-122-132), *On the summability of double Fourier series*; [Burkholder, Gundy & Silverstein 1971](https://doi.org/10.1090/s0002-9947-1971-0274767-6), *A maximal function characterization of the class Hᵖ*


### Convexity and Monotonicity of Tube Hardy Horizontal Slice Integrals

`PaperLib.Analysis.TubeHardy.SliceConvexity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TubeHardy/SliceConvexity.lean) · 3 public theorems · 0 definitions · 608 lines

This module establishes the subharmonic convexity and octant monotonicity of horizontal $L^p$ slice integrals for `Complex.TubeHardy p B` ($0 < p < \infty$):

1. `Complex.TubeHardy.convexOn_tubeSliceIntegral`: on any open convex base $B \subseteq \mathbb{R}^n$, the slice integral $\varphi(y) = \int_{\mathbb{R}^n} |F(x+iy)|^p\,dx$ is convex on $B$.
2. `Complex.TubeHardy.tubeSliceIntegral_mono_firstOctant` and `Complex.TubeHardy.tubeSliceIntegral_mono_octantCone`: boundedness on an octant cone implies coordinatewise monotonicity toward the boundary (`φ y₁ ≤ φ y₂` when `σᵢ y₂ᵢ ≤ σᵢ y₁ᵢ`).

**Public declarations** (extracted from source; the module docstring lists none)

`convexOn_tubeSliceIntegral`, `tubeSliceIntegral_mono_firstOctant`, `tubeSliceIntegral_mono_octantCone`

**Literature-linked results**

- *theorem, exact match* — Convexity of horizontal Lᵖ slice integrals over open convex bases and monotonicity along octant cones for Hᵖ(T_B). (3 declarations; Bochner 1944; Stein & Weiss 1960; Stein 1961)

**Sources**: [Stein & Weiss 1972](https://doi.org/10.1515/9781400883899), *Introduction to Fourier Analysis on Euclidean Spaces (PMS-32)*; [Garnett 2007](https://doi.org/10.1007/0-387-49763-3), *Bounded Analytic Functions*; [Bochner 1944](https://doi.org/10.2307/1969298), *Boundary Values of Analytic Functions in Several Variables and of Almost Periodic Functions*; [Stein & Weiss 1960](https://doi.org/10.1007/bf02546524), *On the theory of harmonic functions of several variables: I. The theory of Hp-spaces*; [Stein 1961](https://doi.org/10.1007/bf02545785), *On the theory of harmonic functions of several variables: II. Behavior near the boundary*


### The Bundled Tube Hardy Space `Complex.TubeHardy p B` ($0 < p < \infty$)

`PaperLib.Analysis.TubeHardy.Space` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TubeHardy/Space.lean) · 42 public theorems · 5 definitions · 839 lines

Flags: 1 formalization caveat

This module packages `Complex.TubeHardy p B`, the space of holomorphic functions on `Complex.imagTubeDomain B` (normalized to `0` outside `imagTubeDomain B`) with finite $H^p(T_B)$ supremum:

1. **Bundled type and extensionality**: `Complex.TubeHardy`, `FunLike`, `@[ext]`, and `TubeHardy.mkOfIsTubeHardy`.
2. **Vector space, quasi-norm, and topology**: `AddCommGroup`, `Module ℂ`, `Module ℝ`, `IsScalarTower ℝ ℂ`, `Norm`, quasi-triangle inequalities (`norm_add_rpow_le`, `norm_add_le`, `norm_add_le_of_one_le`, `norm_add_le_general`, `norm_sub_le_general`), `UniformSpace`, `IsUniformAddGroup`, `ContinuousAdd`, `ContinuousSMul`, `T2Space`, and `Bornology`.
3. **Octant symmetry and vertical shifts**: norm-preserving complex-linear equivalence `TubeHardy.octantEquiv σ` and contraction operator `TubeHardy.shiftOp σ hδ`.
4. **Nontrivial positive and negative witnesses**: `Complex.tubeHardyTestFun`, `Complex.isTubeHardy_tubeHardyTestFun`, `Complex.TubeHardy.instNontrivialFirstOctant`, and `Complex.not_isTubeHardy_const_one`.

**Public declarations** (extracted from source; the module docstring lists none)

`TubeHardy`, `eq_zero_of_notMem`, `ext`, `isTubeHardy`, `differentiableOn`, `continuousOn`, `analyticOnNhd`, `tubeHardyNormPow_lt_top`, `mkOfIsTubeHardy`, `mkOfIsTubeHardy_apply_of_mem`, `mkOfIsTubeHardy_apply_of_notMem`, `zero_apply`, `neg_apply`, `add_apply`, `sub_apply`, `smul_apply`, `real_smul_apply`, `norm_def`, `norm_nonneg`, `norm_rpow_eq_toReal`, `tubeHardyNormPow_eq_ofReal_norm_rpow`, `tubeSliceIntegral_le_norm_rpow`, `norm_zero`, `norm_neg`, `norm_sub_rev`, `norm_smul`, `norm_real_smul`, `norm_eq_zero`, `norm_add_rpow_le`, `norm_add_le`, `norm_add_le_of_one_le`, `norm_add_le_general`, `norm_sub_le_general`, `uniformity_hasBasis`, `nhds_hasBasis`, `isBounded_iff`, `octantEquiv`, `octantEquiv_apply_of_mem`, `octantEquiv_symm_apply_of_mem`, `norm_octantEquiv` …

**Literature-linked results**

- *theorem, exact match* — Extensionality, holomorphy, vector-space and quasinorm properties, octant symmetries, and shift operator identities on TubeHardy p B. (42 declarations; Bochner 1944; Stein & Weiss 1960; Fefferman & Stein 1972)

**Sources**: [Stein & Weiss 1972](https://doi.org/10.1515/9781400883899), *Introduction to Fourier Analysis on Euclidean Spaces (PMS-32)*; [Garnett 2007](https://doi.org/10.1007/0-387-49763-3), *Bounded Analytic Functions*; [Bochner 1944](https://doi.org/10.2307/1969298), *Boundary Values of Analytic Functions in Several Variables and of Almost Periodic Functions*; [Stein & Weiss 1960](https://doi.org/10.1007/bf02546524), *On the theory of harmonic functions of several variables: I. The theory of Hp-spaces*; [Fefferman & Stein 1972](https://doi.org/10.1007/bf02392215), *Hp spaces of several variables*


