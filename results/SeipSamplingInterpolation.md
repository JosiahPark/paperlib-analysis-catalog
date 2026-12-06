# Seip Sampling Interpolation

Area `PaperLib.Analysis.SeipSamplingInterpolation` of DeepMind's PaperLib: 22 modules, 696 public theorems, 100 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BargmannFock` | 69 | The Bargmann–Fock Space, Reproducing Kernel, and Monomial Basis |
| `BargmannTransform` | 71 | The Canonical Bargmann Transform |
| `BariRieszBasis` | 47 | Fredholm Compact Perturbations, Biorthogonal Duals, and the Bari–Kato Riesz Basis Theorem |
| `BeurlingDensity/Density` | 52 | Planar Beurling Densities and Invariance Laws |
| `BeurlingDensity/UniformlyDiscrete` | 43 | Uniformly Discrete Sets and Planar Bounded Disk Counts |
| `CarlesonMeasure` | 18 | Planar Fock–Carleson Measures, Local Oscillation, and Bessel/Interpolating Geometry |
| `CriticalDensity` | 14 | Critical Beurling Density Thresholds in Bargmann–Fock Space |
| `DynamicalFrameEquivalence` | 31 | Overcomplete Frames, Topological Linear Transfers, and Commuting Semigroup Orbits |
| `FrameSynthesis` | 20 | Frame Synthesis, Christensen Characterization, and RKHS Atomic Decomposition |
| `HilbertFrame` | 92 | Infinite-Dimensional Hilbert Frames and Riesz Sequences |
| `LatticeDichotomy` | 11 | Planar Lattice Sampling, Interpolation, and Covolume Dichotomy in Bargmann–Fock Space |
| `PerelomovUniqueness` | 51 | Bargmann–Fock Product Algebra, Generalized Sigma Functions, and Perelomov Uniqueness |
| `PerturbedLatticeSigma` | 16 | Perturbed Square-Lattice Generating Function and Two-Sided Gaussian-Log Bounds |
| `PlanarLattice` | 24 | Uniform Beurling Density of Planar Lattices in `ℂ` |
| `ReproducingKernel` | 21 | Scalar Reproducing Kernel Sampling, Interpolation, and Separation |
| `SamplingSufficiency` | 15 | Quantitative Supercritical Delone Sampling and Subcritical Separated Interpolation |
| `SeipWallstenNecessity` | 6 | Seip–Wallstén Sampling Necessity in Bargmann–Fock Space |
| `SeipWallstenSufficiency` | 9 | Seip–Wallstén Sampling Sufficiency in the Bargmann–Fock Space |
| `SquareLatticeInterpolation` | 7 | Sharp Subcritical Square-Lattice Interpolation in Bargmann–Fock Space |
| `SquareLatticeSigma` | 14 | Square-Lattice Injections and the Square-Lattice Weierstrass Sigma Function |
| `TensorFrame` | 45 | Completed Tensor Products of Bessel Families, Hilbert Frames, and Riesz Sequences |
| `WeylTranslation` | 20 | Bargmann–Fock Weyl Translations, Scale Dilations, and Phase-Space Covariance |

### The Bargmann–Fock Space, Reproducing Kernel, and Monomial Basis

`PaperLib.Analysis.SeipSamplingInterpolation.BargmannFock` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SeipSamplingInterpolation/BargmannFock.lean) · 69 public theorems · 10 definitions · 1,033 lines

Flags: 1 formalization caveat

For `α : ℝ`, this module constructs the planar Gaussian measure `Complex.gaussianPlanarMeasure α` with Radon–Nikodym density `(α / π) * exp (-α * ‖z‖ ^ 2)` on `ℂ` and formalizes the Bargmann–Fock Hilbert space `Complex.BargmannFockSpace α` of entire square-integrable functions when `0 < α`:

1. **Planar Gaussian probability measure and moments**: for `0 < α`, `gaussianPlanarMeasure α` is a Borel probability measure positive on nonempty open sets, obeying `∫ g dμ_α = g 0` for integrable entire functions and exact monomial moment identities.
2. **Completeness, reproducing kernel, growth order, and trace resolution**: `BargmannFockSpace α` is a closed Hilbert subspace of `Lp ℂ 2 (gaussianPlanarMeasure α)` and a scalar `RKHS` on `ℂ` coercing each class to its unique entire representative, with kernel `fockKernel α z`, normalized coherent states `fockNormKernel α z`, sharp growth `‖f z‖ ≤ exp (α / 2 * ‖z‖ ^ 2) * ‖f‖` (order `≤ 2`), Bargmann's resolution of the identity, and finite-dimensional projection trace `(α / π) * ∫ ‖V.starProjection (fockNormKernel α w)‖ ^ 2 = finrank ℂ V`.
3. **Orthonormal monomial Hilbert basis**: `fockMonomial α` forms a `HilbertBasis` of `BargmannFockSpace α` (`fockMonomialBasis α`) with Taylor inner products and Parseval series.

**Main declarations**

- `Complex.gaussianPlanarDensity`, `Complex.gaussianPlanarMeasure`, `Complex.gaussianPlanarMeasure_univ`, `Complex.integral_entire_gaussianPlanarMeasure_eq_zero`, `Complex.memLp_pow_gaussianPlanarMeasure`, `Complex.integral_conj_pow_mul_pow_gaussianPlanarMeasure`
- `Complex.bargmannFockSubmodule`, `Complex.toLp_conj_notMem_bargmannFockSubmodule`, `Complex.BargmannFockSpace`, `Complex.BargmannFockSpace.ofEntire`, `Complex.fockKernel`, `Complex.fockNormKernel`, `Complex.BargmannFockSpace.norm_apply_le`, `Complex.BargmannFockSpace.orderLE_two`, `Complex.BargmannFockSpace.mul_integral_norm_inner_fockNormKernel_sq`, `Complex.BargmannFockSpace.mul_integral_norm_starProjection_fockNormKernel_sq`
- `Complex.fockMonomial`, `Complex.orthonormal_fockMonomial`, `Complex.fockMonomialBasis`, `Complex.BargmannFockSpace.inner_fockMonomial_left`, `Complex.BargmannFockSpace.hasSum_taylor_norm_sq`

**Sources**: [Zhu 2012](https://doi.org/10.1007/978-1-4419-8801-0), *Analysis on Fock Spaces*; [Seip 2004](https://doi.org/10.1090/ulect/033), *Interpolation and Sampling in Spaces of Analytic Functions*; [Ali, Antoine & Gazeau 2000](https://doi.org/10.1007/978-1-4612-1258-4), *Coherent States, Wavelets and Their Generalizations*; [Bargmann 1961](https://doi.org/10.1002/cpa.3160140303), *On a Hilbert space of analytic functions and an associated integral transform. Part I*; [Seip 1992](https://doi.org/10.1515/crll.1992.429.91), *Density theorems for sampling and interpolation in the Bargmann-Fock space I.*; [Daubechies & Grossmann 1988](https://doi.org/10.1002/cpa.3160410203), *Frames in the bargmann space of entire functions*


### The Canonical Bargmann Transform

`PaperLib.Analysis.SeipSamplingInterpolation.BargmannTransform` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SeipSamplingInterpolation/BargmannTransform.lean) · 71 public theorems · 11 definitions · 1,403 lines

Flags: 3 formalization caveats

This module constructs the canonical unitary Bargmann transform `Complex.bargmannTransform : Lp ℂ 2 volume ≃ₗᵢ[ℂ] BargmannFockSpace (1 : ℝ)` and establishes its integral representation, inversion formula, time-frequency / Weyl intertwining, and `Lᵖ → Fᵖ` boundedness for `2 ≤ p ≤ ∞`:

1. **Scaled Hermite orthonormal basis (`scaledHermiteFunction`, `scaledHermiteHilbertBasis`)**: transports `TauCeti.hermiteHilbertBasis ℂ` by the unitary dilation `D_{√2}` to obtain the rescaled Hermite basis `h_n(x) = 2^{1/4} ψ_n(√2 x)` of `L²(ℝ, ℂ)` whose zeroth mode is the normalized Gaussian `(2 / π)^{1/4} exp (-x²)`.
2. **Bargmann kernel and integral operator (`bargmannKernel`, `bargmannIntegral`)**: defines `K_B(z, x) = (2 / π)^{1/4} exp (2 x z - x² - z² / 2)`, proves `K_B(z, ·) ∈ Lᵖ(ℝ)` for all `p : ℝ≥0∞` with exact `L¹` and `L²` norms, proves entireness of `bargmannIntegral f` for every `f ∈ Lᵖ(ℝ)` (`1 ≤ p ≤ ∞`), and evaluates `bargmannIntegral (scaledHermiteFunction n) z = z ^ n / √(n!)` by ladder integration by parts.
3. **Unitary Bargmann transform and inversion (`bargmannTransform`, `bargmannInverseIntegral`)**: constructs `bargmannTransform : Lp ℂ 2 volume ≃ₗᵢ[ℂ] BargmannFockSpace (1 : ℝ)` sending `scaledHermiteHilbertBasis n` to `fockMonomialBasis 1 n`, identifies its pointwise evaluation with `bargmannIntegral`, evaluates `bargmannTransform.symm (fockKernel 1 z)`, and proves the integral inversion formula for every `g ∈ BargmannFockSpace 1` with `g(z) exp (-|z|² / 2) ∈ L¹`.
4. **Weyl / time-frequency intertwining**: proves `B T_a = W_a B`, `B M_b = W_{-π i b} B`, `B (M_b T_a) = exp (π i a b) W_{a - π i b} B`, `B (T_a M_b) = exp (-π i a b) W_{a - π i b} B`, and the coherent-state image `B (M_b T_a h₀) = exp (π i a b) k̃_{a - π i b}`.
5. **Banach Bargmann–Fock spaces `Fᵖ` and Riesz–Thorin `Lᵖ → Fᵖ` (`2 ≤ p ≤ ∞`)**: defines `fockWeighted`, `MemBargmannFockLp`, and `fockLpNorm` matching Zhu's normalization, proves the `L∞ → F∞` bound with constant `(2π)^{1/4}`, and interpolates against the `L² → F²` isometry via `TauCeti.eLpNorm_le_rpow_mul_rpow_mul_eLpNorm_of_ne_top` to obtain boundedness `Lᵖ → Fᵖ` for all `2 ≤ p ≤ ∞`.

**Main declarations**

- `Complex.scaledHermiteFunction`, `Complex.scaledHermiteFunction_zero`, `Complex.scaledHermiteHilbertBasis`, `Complex.coeFn_scaledHermiteHilbertBasis`
- `Complex.bargmannKernel`, `Complex.norm_bargmannKernel`, `Complex.bargmannKernel_memLp`, `Complex.integral_norm_bargmannKernel`, `Complex.integral_norm_bargmannKernel_sq`, `Complex.bargmannIntegral`, `Complex.differentiable_bargmannIntegral`, `Complex.bargmannIntegral_scaledHermiteFunction`
- `Complex.bargmannTransform`, `Complex.bargmannTransform_scaledHermiteHilbertBasis`, `Complex.bargmannTransform_apply`, `Complex.bargmannTransform_symm_fockKernel`, `Complex.bargmannInverseIntegral`, `Complex.coeFn_bargmannTransform_symm_eq_bargmannInverseIntegral`, `Complex.integrable_fockWeighted_fockMonomial`, `Complex.bargmannInverseIntegral_fockMonomial_ae_eq`
- `Complex.bargmannTransform_translateLp`, `Complex.bargmannTransform_modulateLp`, `Complex.bargmannTransform_timeFreqShiftLp`, `Complex.bargmannTransform_translateLp_modulateLp`, `Complex.bargmannTransform_timeFreqShiftLp_gauss`
- `Complex.fockWeighted`, `Complex.MemBargmannFockLp`, `Complex.fockLpNorm`, `Complex.norm_bargmannIntegral_mul_exp_le_of_memLp_top`, `Complex.eLpNorm_fockWeighted_bargmannIntegral_le`, `Complex.memBargmannFockLp_bargmannIntegral`, `Complex.fockLpNorm_bargmannIntegral_le`

**Sources**: [Zhu 2012](https://doi.org/10.1007/978-1-4419-8801-0), *Analysis on Fock Spaces*; [Gröchenig 2001](https://doi.org/10.1007/978-1-4612-0003-1), *Foundations of Time-Frequency Analysis*; [Ali, Antoine & Gazeau 2000](https://doi.org/10.1007/978-1-4612-1258-4), *Coherent States, Wavelets and Their Generalizations*; [Bargmann 1961](https://doi.org/10.1002/cpa.3160140303), *On a Hilbert space of analytic functions and an associated integral transform. Part I*; [Bargmann 1962](https://doi.org/10.1073/pnas.48.2.199), *Remarks on a Hilbert Space of Analytic Functions*; [Janssen 1982](https://doi.org/10.1063/1.525426), *Bargmann transform, Zak transform, and coherent states*


### Fredholm Compact Perturbations, Biorthogonal Duals, and the Bari–Kato Riesz Basis Theorem

`PaperLib.Analysis.SeipSamplingInterpolation.BariRieszBasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SeipSamplingInterpolation/BariRieszBasis.lean) · 47 public theorems · 8 definitions · 826 lines

Operator-theoretic Riesz basis theory over an arbitrary `RCLike` scalar field `𝕜` and index type `ι` without countability or separability assumptions, combining Fredholm alternative isomorphisms for injective compact perturbations of the identity, bounded-isomorphism stability and biorthogonal duals of Riesz bases, `ω`-independence, Hilbert–Schmidt basis perturbation operators, and the Bari–Kato and Paley–Wiener Riesz basis theorems with infinite-dimensional `ℓ²(ℕ, ℂ)` witnesses.

**Main declarations**

- Fredholm compact-perturbation isomorphisms (`ContinuousLinearMap`): `bijective_one_sub_of_isCompactOperator`, `bijective_one_add_of_isCompactOperator`, `equivOfIsCompactOperatorSub`, `equivOfIsCompactOperatorAdd`.
- Isomorphism stability, synthesis equivalence, and biorthogonal duals (`InnerProductSpace`, `HilbertBasis`): `IsRieszBasis.isRieszSequence`, `IsRieszBasis.dense_span`, `IsRieszSequence.map_continuousLinearEquiv`, `IsRieszBasis.map_equiv`, `HilbertBasis.isRieszBasis_map_continuousLinearEquiv`, `IsRieszBasis.bijective_synthesisCLM`, `IsRieszBasis.rieszSynthesisEquiv`, `IsRieszBasis.inner_dualFamily_self`, `IsRieszBasis.inner_dualFamily_of_ne`, `IsRieszBasis.isRieszBasis_canonicalDualFamily`, `IsRieszBasis.eq_dualFamily_of_biorthogonal_offDiag`, `IsRieszBasis.isRieszBasis_of_biorthogonal`, `IsRieszBasis.hasSum_of_biorthogonal`.
- `ω`-independence and Bari–Kato perturbation theory (`InnerProductSpace`, `HilbertBasis`): `IsOmegaIndependent`, `IsRieszSequence.isOmegaIndependent`, `isOmegaIndependent_of_biorthogonal`, `HilbertBasis.perturbationCLM`, `HilbertBasis.hasSum_perturbationCLM`, `HilbertBasis.hasSum_one_add_perturbationCLM`, `HilbertBasis.perturbationCLM_apply_basis`, `HilbertBasis.norm_perturbationCLM_sq_le`, `HilbertBasis.isCompactOperator_perturbationCLM`, `HilbertBasis.equivOfSummableNormSubSq`, `isRieszBasis_of_summable_norm_sub_sq`, `isOmegaIndependent_iff_exists_isRieszBasis_of_summable_norm_sub_sq`, `isRieszBasis_of_tsum_norm_sub_sq_lt_one`, `isRieszBasis_of_summable_norm_sub_sq_of_biorthogonal`.
- Infinite-dimensional `ℓ²(ℕ, ℂ)` witnesses and sharpness (`InnerProductSpace`): `bariShearL2`, `tsum_norm_bariShearL2_sub_single_sq`, `inner_bariShearL2_zero_one_ne_zero`, `exists_isRieszBasis_bariShearL2`, `bariZeroHeadL2`, `tsum_norm_bariZeroHeadL2_sub_single_sq`, `not_isOmegaIndependent_bariZeroHeadL2`, `not_isRieszBasis_bariZeroHeadL2`, `exists_bari_rieszBasis_witness_and_sharpness`.

**Sources**: [Christensen 2003](https://doi.org/10.1007/978-0-8176-8224-8), *An Introduction to Frames and Riesz Bases*; [Heil 2010](https://doi.org/10.1007/978-0-8176-4687-5), *A Basis Theory Primer*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Casazza & Christensen 1997](https://doi.org/10.1007/bf02648883), *Perturbation of operators and applications to frame theory*; [Holub 1994](https://doi.org/10.1090/s0002-9939-1994-1204376-4), *Pre-Frame Operators, Besselian Frames, and Near-Riesz Bases in Hilbert Spaces*; [Casazza 2000](https://doi.org/10.11650/twjm/1500407227), *The art of frame theory*


### Planar Beurling Densities and Invariance Laws

`PaperLib.Analysis.SeipSamplingInterpolation.BeurlingDensity.Density` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SeipSamplingInterpolation/BeurlingDensity/Density.lean) · 52 public theorems · 4 definitions · 668 lines

Flags: 4 formalization caveats

Lower and upper planar Beurling densities `D⁻(Λ)` and `D⁺(Λ)` defined via minimum and maximum closed-disk point counts, their guarded `Filter.atTop` comparison criteria, monotonicity, and invariance/covariance under translations, dilations, rotations, finite perturbations, and bounded displacements.

**Main declarations**

- `Complex.minDiskCount`, `Complex.maxDiskCount`, `Complex.lowerBeurlingDensity`, `Complex.upperBeurlingDensity`: planar closed-disk counting functions and lower/upper Beurling densities.
- `Complex.HasBoundedDiskCounts.exists_ratio_bound_on_Ici_one`, `Complex.HasBoundedDiskCounts.le_lowerBeurlingDensity_of_eventually_le`, `Complex.HasBoundedDiskCounts.upperBeurlingDensity_le_of_eventually_le`: guarded `Filter.atTop` bounds and shifted-quadratic comparison laws.
- `Complex.lowerBeurlingDensity_mono`, `Complex.upperBeurlingDensity_mono`, `Complex.lowerBeurlingDensity_image_add_right`, `Complex.lowerBeurlingDensity_image_mul_left`, `Complex.lowerBeurlingDensity_union_finite`, `Complex.lowerBeurlingDensity_diff_finite`, `Complex.lowerBeurlingDensity_eq_of_bounded_displacement`, `Complex.upperBeurlingDensity_eq_of_bounded_displacement`: monotonicity, affine/rotation, finite-perturbation, and bounded-displacement laws.

**Sources**: [Seip 2004](https://doi.org/10.1090/ulect/033), *Interpolation and Sampling in Spaces of Analytic Functions*; [Marks 1991](https://doi.org/10.1007/978-1-4613-9708-3), *Introduction to Shannon Sampling and Interpolation Theory*; [Zhu 2012](https://doi.org/10.1007/978-1-4419-8801-0), *Analysis on Fock Spaces*; [Landau 1967](https://doi.org/10.1007/bf02395039), *Necessary density conditions for sampling and interpolation of certain entire functions*; [Seip 1992](https://doi.org/10.1090/s0273-0979-1992-00290-2), *Density theorems for sampling and interpolation in the Bargmann-Fock space*; [Seip 1993](https://doi.org/10.1007/bf01244300), *Beurling type density theorems in the unit disk*


### Uniformly Discrete Sets and Planar Bounded Disk Counts

`PaperLib.Analysis.SeipSamplingInterpolation.BeurlingDensity.UniformlyDiscrete` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SeipSamplingInterpolation/BeurlingDensity/UniformlyDiscrete.lean) · 43 public theorems · 3 definitions · 448 lines

Uniformly discrete subsets of pseudo-metric spaces, planar half-ball area bounds, planar sets with bounded closed-disk counts, and the greedy graph-coloring characterization of finite unions of uniformly discrete sets in `ℂ`.

**Main declarations**

- `Metric.IsUniformlyDiscreteWith`, `Metric.IsUniformlyDiscrete`: `δ`-separation, equivalence with `Metric.IsSeparated`, planar half-ball area bounds, and non-vacuity witnesses.
- `Complex.HasBoundedDiskCounts`, `Complex.exists_disjoint_iUnion_of_ncard_closedBall_le`, `Complex.ncard_iUnion_inter_closedBall_le`, `Complex.finite_union_uniformlyDiscrete_tfae`: uniform closed-disk bounds, greedy `K`-coloring into disjoint `r`-separated sets, finite-union closed-disk cardinality bounds, `List.TFAE` characterization, and positive/negative witnesses.

**Sources**: [Seip 2004](https://doi.org/10.1090/ulect/033), *Interpolation and Sampling in Spaces of Analytic Functions*; [Marks 1991](https://doi.org/10.1007/978-1-4613-9708-3), *Introduction to Shannon Sampling and Interpolation Theory*; [Gröchenig 2001](https://doi.org/10.1007/978-1-4612-0003-1), *Foundations of Time-Frequency Analysis*; [Landau 1967](https://doi.org/10.1007/bf02395039), *Necessary density conditions for sampling and interpolation of certain entire functions*; [Seip 1992](https://doi.org/10.1090/s0273-0979-1992-00290-2), *Density theorems for sampling and interpolation in the Bargmann-Fock space*; [Seip 1993](https://doi.org/10.1007/bf01244300), *Beurling type density theorems in the unit disk*


### Planar Fock–Carleson Measures, Local Oscillation, and Bessel/Interpolating Geometry

`PaperLib.Analysis.SeipSamplingInterpolation.CarlesonMeasure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SeipSamplingInterpolation/CarlesonMeasure.lean) · 18 public theorems · 1 definitions · 944 lines

Fock–Carleson measures on `ℂ` for the Bargmann–Fock space `Complex.BargmannFockSpace α`, local holomorphic sub-mean-value and Schwarz oscillation bounds against `Complex.gaussianPlanarMeasure α`, the three-way characterization of planar Fock–Carleson measures via Berezin transforms and uniform closed-disk mass bounds, the four-way characterization of Bessel coherent-state families, uniform Gaussian tail decay, and automatic uniform discreteness and Riesz equivalence for interpolating sets in `BargmannFockSpace α`.

**Main declarations**

- Fock–Carleson measures (`Complex`): `IsFockCarlesonMeasure`, `isFockCarlesonMeasure_volume`, `not_isFockCarlesonMeasure_top_smul_dirac`, `isFockCarlesonMeasure_tfae`.
- Local sub-mean-value & oscillation bounds (`Complex`): `integrableOn_norm_sq_ball_gaussianPlanarMeasure`, `norm_sq_mul_exp_le_setIntegral_ball`, `norm_sq_mul_exp_le_oscillation_ball`.
- Bessel characterization, Gaussian tail decay & interpolating separation (`Complex`): `isBesselFamily_fockNormKernel_tfae`, `summable_exp_neg_mul_sq_tail`, `tsum_exp_neg_mul_sq_tail_le`, `one_lt_of_isInterpolatingSet_bargmannFock`, `sqrt_log_pos_of_isInterpolatingSet_bargmannFock`, `sqrt_log_le_norm_sub_of_isInterpolatingSet_bargmannFock`, `sqrt_log_le_dist_of_isInterpolatingSet_bargmannFock`, `isUniformlyDiscrete_of_isInterpolatingSet_bargmannFock`, `exists_isBesselFamily_of_isInterpolatingSet_bargmannFock`, `exists_isInterpolatingSet_bargmannFock_iff_exists_isRieszSequence`.

**Sources**: [Zhu 2012](https://doi.org/10.1007/978-1-4419-8801-0), *Analysis on Fock Spaces*; [Seip 2004](https://doi.org/10.1090/ulect/033), *Interpolation and Sampling in Spaces of Analytic Functions*; [Böttcher & Karlovich 1997](https://doi.org/10.1007/978-3-0348-8922-3), *Carleson Curves, Muckenhoupt Weights, and Toeplitz Operators*; [Hastings 1975](https://doi.org/10.1090/s0002-9939-1975-0374886-9), *A Carleson measure theorem for Bergman spaces*; [Aulaskari, Stegenga & Xiao 1996](https://doi.org/10.1216/rmjm/1181072070), *Some Subclasses of BMOA and their Characterization in Terms of Carleson Measures*


### Critical Beurling Density Thresholds in Bargmann–Fock Space

`PaperLib.Analysis.SeipSamplingInterpolation.CriticalDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SeipSamplingInterpolation/CriticalDensity.lean) · 14 public theorems · 0 definitions · 964 lines

Critical planar Beurling density threshold `α / π` in `Complex.BargmannFockSpace α` (`α > 0`): Seip–Jensen zero-density bounds and supercritical uniqueness sets, Ramanathan–Steger sampling and interpolation density necessity, and the coherent-state Riesz-basis critical pinch.

**Main declarations**

- Seip–Jensen (`Complex`): `finite_inter_closedBall_of_subset_zeroSet`, `ncard_closedBall_zero_ratio_bounded_of_subset_zeroSet`, `liminf_ncard_closedBall_zero_le_div_pi`, `lowerBeurlingDensity_le_div_pi_of_subset_zeroSet`, `eq_zero_of_div_pi_lt_lowerBeurlingDensity`.
- Ramanathan–Steger & Riesz pinch (`Complex`): `hasBoundedDiskCounts_of_isSamplingSet_bargmannFock`, `div_pi_le_lowerBeurlingDensity_of_isSamplingSet_bargmannFock`, `hasBoundedDiskCounts_of_isInterpolatingSet_bargmannFock`, `upperBeurlingDensity_le_div_pi_of_isInterpolatingSet_bargmannFock`, `exists_isRieszBasis_fockNormKernel_iff_sampling_and_interpolating`, `beurlingDensity_eq_div_pi_of_sampling_and_interpolating`, `beurlingDensity_eq_div_pi_of_isRieszBasis_fockNormKernel`.

**Sources**: [Seip 2004](https://doi.org/10.1090/ulect/033), *Interpolation and Sampling in Spaces of Analytic Functions*; [Zhu 2012](https://doi.org/10.1007/978-1-4419-8801-0), *Analysis on Fock Spaces*; [Seip 1992](https://doi.org/10.1515/crll.1992.429.91), *Density theorems for sampling and interpolation in the Bargmann-Fock space I.*; [Seip & Wallstén 1992](https://doi.org/10.1515/crll.1992.429.107), *Density theorems for sampling and interpolation in the Bargmann-Fock space II.*; [Ramanathan & Steger 1995](https://doi.org/10.1006/acha.1995.1010), *Incompleteness of Sparse Coherent States*


### Overcomplete Frames, Topological Linear Transfers, and Commuting Semigroup Orbits

`PaperLib.Analysis.SeipSamplingInterpolation.DynamicalFrameEquivalence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SeipSamplingInterpolation/DynamicalFrameEquivalence.lean) · 31 public theorems · 3 definitions · 784 lines

Operator-theoretic equivalences for overcomplete Hilbert frames, frame/Bessel/Riesz-basis invariance under continuous linear isomorphisms, Parseval frames obtained by orthogonal projection of Hilbert bases, commuting operator semigroup orbits, and unconditional dynamical frame-vector equivalence in finite-dimensional and empty-generator cases.

**Main declarations**

- Overcomplete frames & synthesis-kernel criteria (`InnerProductSpace`): `IsOvercompleteFrame`, `isOvercompleteFrame_def`, `isOvercompleteFrame_iff`, `IsOvercompleteFrame.isHilbertFrame`, `IsOvercompleteFrame.not_isRieszBasis`, `isOvercompleteFrame_comp_equiv_iff`, `isOvercompleteFrame_iff_ker_synthesisCLM_ne_bot`, `isOvercompleteFrame_iff_exists_hasSum_zero`.
- Continuous linear equivalence transfers (`InnerProductSpace`): `isBesselFamily_map_continuousLinearEquiv`, `exists_isBesselFamily_map_continuousLinearEquiv_iff`, `isHilbertFrame_map_continuousLinearEquiv`, `exists_isHilbertFrame_map_continuousLinearEquiv_iff`, `isRieszSequence_map_continuousLinearEquiv`, `exists_isRieszSequence_map_continuousLinearEquiv_iff`, `isRieszBasis_map_continuousLinearEquiv`, `exists_isRieszBasis_map_continuousLinearEquiv_iff`, `isOvercompleteFrame_map_continuousLinearEquiv_iff`.
- Orthogonal projections of Hilbert bases (`InnerProductSpace`): `isParsevalFrame_orthogonalProjectionOnto_hilbertBasis`, `isOvercompleteFrame_orthogonalProjectionOnto_hilbertBasis`, `isOvercompleteFrame_orthogonalProjectionOnto_hilbertBasis_iff`, `exists_isOvercompleteFrame_orthogonalProjection_witness`.
- Commuting semigroup orbits & frame equivalence (`InnerProductSpace`): `commutingOrbit`, `commutingOrbit_def`, `commutingOrbit_zero`, `commutingOrbit_add`, `apply_commutingOrbit`, `commutingOrbit_finTwo`, `isHilbertFrame_commutingOrbit_of_comm_equiv`, `exists_comm_equiv_commutingOrbit_of_finiteDimensional`, `exists_comm_equiv_commutingOrbit_of_isEmpty`, `separableSpace_of_countable_isHilbertFrame`.

**Sources**: [Christensen 2003](https://doi.org/10.1007/978-0-8176-8224-8), *An Introduction to Frames and Riesz Bases*; [Heil 2010](https://doi.org/10.1007/978-0-8176-4687-5), *A Basis Theory Primer*; [Gröchenig 2001](https://doi.org/10.1007/978-1-4612-0003-1), *Foundations of Time-Frequency Analysis*; [Casazza & Christensen 1997](https://doi.org/10.1007/bf02648883), *Perturbation of operators and applications to frame theory*; [Casazza 2000](https://doi.org/10.11650/twjm/1500407227), *The art of frame theory*


### Frame Synthesis, Christensen Characterization, and RKHS Atomic Decomposition

`PaperLib.Analysis.SeipSamplingInterpolation.FrameSynthesis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SeipSamplingInterpolation/FrameSynthesis.lean) · 20 public theorems · 4 definitions · 571 lines

Synthesis-operator characterizations of Bessel families and Hilbert frames over an arbitrary `RCLike` field `𝕜`, covering both unconditional `HasSum` synthesis on an arbitrary index type `ι` and ordered `ℕ`-series synthesis (Christensen's theorem), together with canonical dual frame expansions, minimal-norm synthesis corollaries, and scalar RKHS atomic decomposition equivalences.

**Main declarations**

- Bessel synthesis (`InnerProductSpace`): `isBesselFamily_iff_summable_lp_smul`, `isBesselFamily_nat_iff_tendsto_sum_range`.
- Frame synthesis & Christensen characterization (`InnerProductSpace`): `IsBesselFamily.isHilbertFrame_of_exists_synthesis_bound`, `IsBesselFamily.exists_isHilbertFrame_iff_surjective_synthesisCLM`, `isHilbertFrame_iff_synthesis_surjective`, `isHilbertFrame_iff_summable_and_exists_bound_synthesis`, `isHilbertFrame_nat_iff_tendsto_sum_range`.
- Dual frame expansions & minimality (`InnerProductSpace`): `IsHilbertFrame.hasSum_inner_dualFamily_smul`, `IsHilbertFrame.hasSum_inner_smul_dualFamily`, `IsHilbertFrame.hasSum_inner_frameEquiv_symm_smul`, `IsHilbertFrame.norm_dualFamily_analysisCLM_apply_le`, `IsHilbertFrame.norm_dualFamily_analysisCLM_le_of_hasSum`, `IsHilbertFrame.norm_eq_norm_dualFamily_analysisCLM_iff_of_hasSum`.
- RKHS atomic decomposition (`RKHS`): `isSamplingSet_iff_atomicDecomposition`, `isSamplingSet_iff_atomicDecomposition_norm_le`, `isSamplingSet_range_iff_atomicDecomposition`, `isSamplingSet_range_iff_atomicDecomposition_nat`, `hasSum_apply_of_hasSum_smul_normKerFun`.
- Non-vacuity and sharpness witnesses (`InnerProductSpace`, `RKHS`): `exists_frame_synthesis_witness_and_sharpness`, `exists_rkhs_atomicDecomposition_witness`.

**Sources**: [Christensen 2003](https://doi.org/10.1007/978-0-8176-8224-8), *An Introduction to Frames and Riesz Bases*; [Heil 2010](https://doi.org/10.1007/978-0-8176-4687-5), *A Basis Theory Primer*; [Paulsen & Raghupathi 2016](https://doi.org/10.1017/cbo9781316219232), *An Introduction to the Theory of Reproducing Kernel Hilbert Spaces*; [Duffin & Schaeffer 1952](https://doi.org/10.1090/s0002-9947-1952-0047179-6), *A Class of Nonharmonic Fourier Series*; [Casazza & Christensen 1997](https://doi.org/10.1007/bf02648883), *Perturbation of operators and applications to frame theory*; [Holub 1994](https://doi.org/10.1090/s0002-9939-1994-1204376-4), *Pre-Frame Operators, Besselian Frames, and Near-Riesz Bases in Hilbert Spaces*


### Infinite-Dimensional Hilbert Frames and Riesz Sequences

`PaperLib.Analysis.SeipSamplingInterpolation.HilbertFrame` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SeipSamplingInterpolation/HilbertFrame.lean) · 92 public theorems · 14 definitions · 1,079 lines

Operator theory of Bessel families, Hilbert frames, canonical dual frames, Riesz sequences, and Riesz bases over `𝕜` (`[RCLike 𝕜]`) without separability or countability hypotheses.

**Main declarations**

- Predicates & witnesses (`InnerProductSpace`): `IsBesselFamily`, `IsHilbertFrame`, `IsTightFrame`, `IsParsevalFrame`, `IsRieszSequence`, `IsRieszBasis`, `isRieszSequence_iff_finset`, `Orthonormal.isBesselFamily`, `Orthonormal.isRieszSequence`, `HilbertBasis.isParsevalFrame`, `HilbertBasis.isRieszBasis`, `mercedesBenzFrame`, `isTightFrame_mercedesBenzFrame`, `not_isParsevalFrame_mercedesBenzFrame`, `not_isRieszSequence_mercedesBenzFrame`, `not_isRieszBasis_mercedesBenzFrame`, `not_isTightFrame_diagTwo`.
- Bessel operators & dual frame (`InnerProductSpace`): `IsBesselFamily.analysisCLM`, `IsBesselFamily.synthesisCLM`, `IsBesselFamily.frameCLM`, `IsHilbertFrame.frameEquiv`, `IsHilbertFrame.dualFamily`, `IsHilbertFrame.isHilbertFrame_dualFamily`, `IsHilbertFrame.synthesisCLM_comp_dualFamily_analysisCLM`, `IsHilbertFrame.dualFamily_synthesisCLM_comp_analysisCLM`, `IsHilbertFrame.norm_sq_eq_add_norm_sub_dual_sq`, `IsHilbertFrame.norm_dualFamily_analysisCLM_le`, `IsHilbertFrame.norm_eq_norm_dualFamily_analysisCLM_iff`.
- Moment duality, projection & Schur (`InnerProductSpace`): `isRieszSequence_iff_bessel_and_moment`, `IsRieszBasis.isHilbertFrame`, `IsRieszSequence.norm_starProjection_span_image_sq_le`, `isRieszSequence_of_schur_finset`, `isRieszSequence_of_schur`.

**Sources**: [Christensen 2003](https://doi.org/10.1007/978-0-8176-8224-8), *An Introduction to Frames and Riesz Bases*; [Heil 2010](https://doi.org/10.1007/978-0-8176-4687-5), *A Basis Theory Primer*; [Gröchenig 2001](https://doi.org/10.1007/978-1-4612-0003-1), *Foundations of Time-Frequency Analysis*; [Duffin & Schaeffer 1952](https://doi.org/10.1090/s0002-9947-1952-0047179-6), *A Class of Nonharmonic Fourier Series*; [Holub 1994](https://doi.org/10.1090/s0002-9939-1994-1204376-4), *Pre-Frame Operators, Besselian Frames, and Near-Riesz Bases in Hilbert Spaces*; [Daubechies & Grossmann 1988](https://doi.org/10.1002/cpa.3160410203), *Frames in the bargmann space of entire functions*


### Planar Lattice Sampling, Interpolation, and Covolume Dichotomy in Bargmann–Fock Space

`PaperLib.Analysis.SeipSamplingInterpolation.LatticeDichotomy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SeipSamplingInterpolation/LatticeDichotomy.lean) · 11 public theorems · 0 definitions · 222 lines

Combining planar lattice Beurling densities (`PlanarLattice`), critical Nyquist–Beurling necessity and uniqueness (`CriticalDensity`), and quantitative Delone sampling and Schur interpolation sufficiency (`SamplingSufficiency`), this module establishes:

1. **Square-lattice phase regimes** on `(Submodule.span ℤ ({a, Complex.I * a} : Set ℂ) : Set ℂ)`:
- Subcritical (`√(π / α) < ‖a‖`): non-sampling, and infinite interpolating sets whenever `√(18 / α) ≤ ‖a‖`.
- Supercritical (`0 < ‖a‖ < √(π / α)`): uniqueness, non-interpolation, and infinite sampling sets below the explicit scale `deloneSamplingRadius α 2 / 2 > 0`.
2. **General `ZLattice` covolume dichotomy** for any full `ℤ`-lattice `L : Submodule ℤ ℂ` (`[DiscreteTopology L] [IsZLattice ℝ L]`): non-sampling when `π / α < ZLattice.covolume L`, uniqueness and non-interpolation when `ZLattice.covolume L < π / α`, and the Beurling-density necessary condition `ZLattice.covolume L = π / α` for coherent-state Riesz bases.

**Main declarations**

- Scaled Gaussian square-lattice phase regimes (`Complex`): `not_isSamplingSet_bargmannFock_span_int_I_mul`, `isInterpolatingSet_bargmannFock_span_int_I_mul`, `infinite_and_exists_isInterpolatingSet_bargmannFock_span_int_I_mul`, `eq_zero_of_mapsTo_zero_span_int_I_mul`, `not_isInterpolatingSet_bargmannFock_span_int_I_mul`, `isSamplingSet_bargmannFock_span_int_I_mul_of_norm_le`, `exists_scale_isSamplingSet_bargmannFock_span_int_I_mul`.
- General `ZLattice` covolume dichotomy (`Complex`): `not_isSamplingSet_bargmannFock_zLattice`, `eq_zero_of_mapsTo_zero_zLattice`, `not_isInterpolatingSet_bargmannFock_zLattice`, `covolume_eq_pi_div_of_isRieszBasis_zLattice`.

**Sources**: [Seip 2004](https://doi.org/10.1090/ulect/033), *Interpolation and Sampling in Spaces of Analytic Functions*; [Zhu 2012](https://doi.org/10.1007/978-1-4419-8801-0), *Analysis on Fock Spaces*; [Seip & Wallstén 1992](https://doi.org/10.1515/crll.1992.429.107), *Density theorems for sampling and interpolation in the Bargmann-Fock space II.*; [Seip 1992](https://doi.org/10.1090/s0273-0979-1992-00290-2), *Density theorems for sampling and interpolation in the Bargmann-Fock space*


### Bargmann–Fock Product Algebra, Generalized Sigma Functions, and Perelomov Uniqueness

`PaperLib.Analysis.SeipSamplingInterpolation.PerelomovUniqueness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SeipSamplingInterpolation/PerelomovUniqueness.lean) · 51 public theorems · 10 definitions · 1,484 lines

Monotonicity and pointwise product algebra of Bargmann–Fock spaces, sets of uniqueness and their phase-space symmetries, the generalized Weierstrass–Jacobi sigma function for arbitrary `τ` with `0 < τ.im`, and Perelomov's critical-density characterization of planar lattice uniqueness sets:

1. **Monotonicity & product algebra (`BargmannFockSpace.mono`, `BargmannFockSpace.mul`)**: inclusion `BargmannFockSpace α →L[ℂ] BargmannFockSpace β` (`0 < α ≤ β`) and pointwise product into `BargmannFockSpace (α + β)` with `‖F · G‖² ≤ ((α + β) / β) * ‖F‖² * ‖G‖²`.
2. **Uniqueness sets & symmetries (`IsFockUniquenessSet`)**: monotonicity, weight anti-monotonicity, sampling/density sufficiency, and translation, dilation, and conjugation invariance.
3. **Generalized sigma function (`modularLatticeSigma`)**: entire function for `0 < τ.im` with simple zeros on `ℤ + ℤ τ` and `(ℤ + ℤ τ)`-periodic Gaussian-weighted modulus.
4. **Perelomov's theorem**: `IsFockUniquenessSet α Λ ↔ α / π ≤ D⁻(Λ)` for two-generator spans, full `ℤ`-lattices, and nonsingular `2 × 2` real matrix / `GL₂(ℝ)` lattices and translates.

**Main declarations**

- `Complex.instFactAddPos`, `Complex.BargmannFockSpace.mono`, `Complex.BargmannFockSpace.mul`, `Complex.BargmannFockSpace.norm_mono_sq_le`, `Complex.BargmannFockSpace.norm_mul_sq_le`
- `Complex.IsFockUniquenessSet`, `Complex.isFockUniquenessSet_of_isSamplingSet`, `Complex.IsFockUniquenessSet.anti_weight`, `Complex.isFockUniquenessSet_image_add_left_iff`, `Complex.isFockUniquenessSet_image_mul_left_iff`, `Complex.isFockUniquenessSet_image_conj_iff`, `Complex.lowerBeurlingDensity_image_conj`
- `Complex.modularLatticeSigma`, `Complex.differentiable_modularLatticeSigma`, `Complex.modularLatticeSigma_eq_zero_iff`, `Complex.analyticOrderAt_modularLatticeSigma_lattice`, `Complex.norm_modularLatticeSigma_mul_exp_add_lattice`
- `Complex.isFockUniquenessSet_span_int_pair_iff`, `Complex.isFockUniquenessSet_zLattice_iff`, `Complex.isFockUniquenessSet_zLattice_iff_covolume`, `Complex.realMatrixLattice`, `Complex.lowerBeurlingDensity_realMatrixLattice`, `Complex.isFockUniquenessSet_realMatrixLattice_iff`, `Complex.isFockUniquenessSet_shifted_realMatrixLattice_iff`, `Complex.isFockUniquenessSet_pi_gaussianIntegers`, `Complex.not_isFockUniquenessSet_pi_two_mul_gaussianIntegers`

**Sources**: [Seip 2004](https://doi.org/10.1090/ulect/033), *Interpolation and Sampling in Spaces of Analytic Functions*; [Ali, Antoine & Gazeau 2000](https://doi.org/10.1007/978-1-4612-1258-4), *Coherent States, Wavelets and Their Generalizations*; [Zhu 2012](https://doi.org/10.1007/978-1-4419-8801-0), *Analysis on Fock Spaces*; [Perelomov 1971](https://doi.org/10.1007/bf01036577), *On the completeness of a system of coherent states*; [Daubechies & Grossmann 1988](https://doi.org/10.1002/cpa.3160410203), *Frames in the bargmann space of entire functions*; [Ramanathan & Steger 1995](https://doi.org/10.1006/acha.1995.1010), *Incompleteness of Sparse Coherent States*


### Perturbed Square-Lattice Generating Function and Two-Sided Gaussian-Log Bounds

`PaperLib.Analysis.SeipSamplingInterpolation.PerturbedLatticeSigma` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SeipSamplingInterpolation/PerturbedLatticeSigma.lean) · 16 public theorems · 7 definitions · 1,079 lines

Flags: 3 formalization caveats

This module constructs the truncated perturbed Weierstrass generating function `Complex.perturbedSigmaN` associated to a bounded-displacement perturbation `lam : ℤ × ℤ → ℂ` of the square lattice `a (ℤ + I ℤ)` (`a > 0`), and establishes the analytic properties needed for the Cauchy-residue Lagrange interpolation step of the Seip–Wallstén sampling sufficiency proof:

1. **Integer-box geometry** (`Complex.latticeLInf`, `Complex.latticeBox`): the `ℓ^∞` lattice norm and integer boxes `[-N, N]^2 ⊆ ℤ × ℤ`, with exact cardinality and shell-summation bounds.
2. **Meromorphicity and exact simple zeros** (`Complex.meromorphicAt_and_order_perturbedSigmaN`): inside `{z | ‖z‖ + M ≤ a * N}`, `perturbedSigmaN a M lam N` is meromorphic with exact simple zeros on `Set.range lam` and no poles (order `0` off `Set.range lam`).
3. **Master two-sided Gaussian-log bounds** (`Complex.exists_master_bounds_perturbedSigmaN`): uniform two-sided estimates of `‖perturbedSigmaN a M lam N ζ‖` matching `exp (π / (2 a²) ‖ζ‖² ± C* (1 + ‖ζ‖) log (2 + ‖ζ‖))` times the finite product over the nearby lattice box `Complex.perturbedNearFinset a M δ ζ`.

**Main declarations**

- `Complex.latticeLInf`, `Complex.latticeLInf_def`, `Complex.latticeBox`, `Complex.latticeBox_def`, `Complex.mem_latticeBox_iff`, `Complex.card_latticeBox`, `Complex.mul_latticeLInf_le_norm_squareLatticePoint`: integer-box geometry on `ℤ × ℤ`.
- `Complex.absorb_linear_log_into_sq`, `Complex.eventually_ne_squareLatticePoint`: analytic growth-absorption and lattice-avoidance lemmas.
- `Complex.perturbedCutoff`, `Complex.perturbedCutoff_def`, `Complex.perturbedNearRadius`, `Complex.perturbedNearRadius_def`, `Complex.perturbedNearFinset`, `Complex.perturbedNearFinset_def`, `Complex.mem_perturbedNearFinset_iff`, `Complex.card_perturbedNearFinset_le`, `Complex.mul_ge_of_perturbedCutoff_le`: cutoff and local near-zero finset API.
- `Complex.perturbedSigmaN`, `Complex.perturbedSigmaN_def`, `Complex.meromorphicAt_and_order_perturbedSigmaN`, `Complex.exists_master_bounds_perturbedSigmaN`: truncated perturbed generating function, meromorphic order classification, and uniform two-sided Gaussian-log bounds.

**Sources**: [Seip 2004](https://doi.org/10.1090/ulect/033), *Interpolation and Sampling in Spaces of Analytic Functions*; [Zhu 2012](https://doi.org/10.1007/978-1-4419-8801-0), *Analysis on Fock Spaces*; [Mumford 2007](https://doi.org/10.1007/978-0-8176-4577-9), *Tata Lectures on Theta I*; [Seip & Wallstén 1992](https://doi.org/10.1515/crll.1992.429.107), *Density theorems for sampling and interpolation in the Bargmann-Fock space II.*; [Gröchenig & Walnut 1992](https://doi.org/10.1007/bf02384875), *A Riesz basis for Bargmann-Fock space related to sampling and interpolation*


### Uniform Beurling Density of Planar Lattices in `ℂ`

`PaperLib.Analysis.SeipSamplingInterpolation.PlanarLattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SeipSamplingInterpolation/PlanarLattice.lean) · 24 public theorems · 4 definitions · 505 lines

This module establishes uniform discreteness, covering radii, closed-disk count bounds, and exact lower and upper planar Beurling densities directly on Mathlib's canonical lattice carriers in `ℂ`: two-generator integer spans `Submodule.span ℤ ({ω₁, ω₂} : Set ℂ)` with `(starRingEnd ℂ ω₁ * ω₂).im ≠ 0`, general full real `ℤ`-lattices `L : Submodule ℤ ℂ` (`[DiscreteTopology L] [IsZLattice ℝ L]`), elliptic `PeriodPair.lattice`, and scaled Gaussian lattices `Submodule.span ℤ ({a, Complex.I * a} : Set ℂ)`.

**Main declarations**

- `Complex.mem_span_int_pair_iff`, `Complex.infinite_span_int_pair`, `Complex.isUniformlyDiscrete_span_int_pair`, `Complex.hasBoundedDiskCounts_span_int_pair`, `Complex.exists_dist_le_span_int_pair`, `Complex.isCover_span_int_pair`, `Complex.lowerBeurlingDensity_span_int_pair`, `Complex.upperBeurlingDensity_span_int_pair`: geometry and exact uniform Beurling density `|(starRingEnd ℂ ω₁ * ω₂).im|⁻¹` of `(Submodule.span ℤ ({ω₁, ω₂} : Set ℂ) : Set ℂ)`.
- `Complex.isUniformlyDiscrete_zLattice`, `Complex.hasBoundedDiskCounts_zLattice`, `Complex.lowerBeurlingDensity_zLattice`, `Complex.upperBeurlingDensity_zLattice`: uniform discreteness and exact uniform Beurling density `(ZLattice.covolume L)⁻¹` of any full `ℤ`-lattice `L : Submodule ℤ ℂ`.
- `Complex.isUniformlyDiscrete_periodPair_lattice`, `Complex.hasBoundedDiskCounts_periodPair_lattice`, `Complex.covolume_periodPair_lattice`, `Complex.lowerBeurlingDensity_periodPair_lattice`, `Complex.upperBeurlingDensity_periodPair_lattice`: specialization to `PeriodPair.lattice`.
- `Complex.infinite_span_int_I_mul`, `Complex.isUniformlyDiscreteWith_span_int_I_mul`, `Complex.exists_dist_le_span_int_I_mul`, `Complex.isCover_span_int_I_mul`, `Complex.hasBoundedDiskCounts_span_int_I_mul`, `Complex.lowerBeurlingDensity_span_int_I_mul`, `Complex.upperBeurlingDensity_span_int_I_mul`: scaled Gaussian lattice (`‖a‖⁻¹ ^ 2`).

**Sources**: [Seip 2004](https://doi.org/10.1090/ulect/033), *Interpolation and Sampling in Spaces of Analytic Functions*; [Ma & Marinescu 2007](https://doi.org/10.1007/978-3-7643-8115-8), *Holomorphic Morse Inequalities and Bergman Kernels*; [Landau 1967](https://doi.org/10.1007/bf02395039), *Necessary density conditions for sampling and interpolation of certain entire functions*; [Seip 1992](https://doi.org/10.1090/s0273-0979-1992-00290-2), *Density theorems for sampling and interpolation in the Bargmann-Fock space*


### Scalar Reproducing Kernel Sampling, Interpolation, and Separation

`PaperLib.Analysis.SeipSamplingInterpolation.ReproducingKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SeipSamplingInterpolation/ReproducingKernel.lean) · 21 public theorems · 4 definitions · 341 lines

Sampling and interpolating subsets of a scalar reproducing kernel Hilbert space (`RKHS 𝕜 H X 𝕜`), their duality with Hilbert frames and Riesz sequences of normalized reproducing kernels, and universal off-diagonal kernel separation.

**Main declarations**

- Normalized scalar kernels (`RKHS`): `scalarKer`, `normKerFun`, `normKerFun_eq_smul`, `norm_normKerFun`, `inner_normKerFun_left`, `norm_inner_normKerFun`.
- Sampling and interpolating sets (`RKHS`): `IsSamplingSet`, `IsInterpolatingSet`, `isSamplingSet_iff_isHilbertFrame`, `IsInterpolatingSet.inv_sq_le_bessel`, `isInterpolatingSet_iff_isRieszSequence`, `IsInterpolatingSet.one_le`, `IsInterpolatingSet.inv_sq_le_one_sub_norm_inner_sq`, `IsInterpolatingSet.norm_inner_sq_le_one_sub_inv_sq`, `exists_sampling_and_interpolating_witness_finTwo`.

**Sources**: [Paulsen & Raghupathi 2016](https://doi.org/10.1017/cbo9781316219232), *An Introduction to the Theory of Reproducing Kernel Hilbert Spaces*; [Zhu 2012](https://doi.org/10.1007/978-1-4419-8801-0), *Analysis on Fock Spaces*; [Seip 2004](https://doi.org/10.1090/ulect/033), *Interpolation and Sampling in Spaces of Analytic Functions*; [Aronszajn 1950](https://doi.org/10.1090/s0002-9947-1950-0051437-7), *Theory of reproducing kernels*; [Carmeli, De Vito & Toigo 2006](https://doi.org/10.1142/s0219530506000838), *Vector Valued Reproducing Kernel Hilbert Spaces of Integrable Functions and Mercer Theorem*


### Quantitative Supercritical Delone Sampling and Subcritical Separated Interpolation

`PaperLib.Analysis.SeipSamplingInterpolation.SamplingSufficiency` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SeipSamplingInterpolation/SamplingSufficiency.lean) · 15 public theorems · 2 definitions · 610 lines

Flags: 2 formalization caveats

Quantitative sufficiency theorems in `Complex.BargmannFockSpace α` (`α > 0`):

1. **Supercritical Delone sampling**: for any separation ratio `κ ≥ 1`, there is an explicit radius threshold `Complex.deloneSamplingRadius α κ > 0` below which every `(ε / κ)`-separated `ε`-cover `Λ ⊆ ℂ` is an `(A, B)`-sampling set for `BargmannFockSpace α`.
2. **Subcritical separated interpolation**: whenever `δ > 0` satisfies `18 ≤ α * δ ^ 2`, every `δ`-uniformly discrete subset `Λ ⊆ ℂ` has off-diagonal normalized kernel row sums bounded by `θ := Complex.fockSchurRatio α δ ∈ (0, 1)`, hence forms a `(1 - θ, 1 + θ)`-Riesz sequence of coherent states and a `(√(1 - θ))⁻¹`-interpolating set for `BargmannFockSpace α`.

**Main declarations**

- Supercritical Delone sampling (`Complex`): `deloneSamplingRadius`, `deloneSamplingRadius_pos`, `isSamplingSet_bargmannFock_of_delone`, `isSamplingSet_bargmannFock_of_isCover`, `exists_radius_isSamplingSet_bargmannFock_of_delone`, `exists_radius_isSamplingSet_bargmannFock_of_isCover`.
- Subcritical separated interpolation (`Complex`): `fockSchurRatio`, `fockSchurRatio_pos`, `fockSchurRatio_lt_one`, `fockSchurRatio_mem_Ioo`, `summable_norm_inner_fockNormKernel_offDiag`, `tsum_norm_inner_fockNormKernel_offDiag_le`, `summable_and_tsum_norm_inner_fockNormKernel_offDiag_le`, `isRieszSequence_fockNormKernel_of_eighteen_le`, `isInterpolatingSet_bargmannFock_of_eighteen_le`.

**Sources**: [Seip 2004](https://doi.org/10.1090/ulect/033), *Interpolation and Sampling in Spaces of Analytic Functions*; [Zhu 2012](https://doi.org/10.1007/978-1-4419-8801-0), *Analysis on Fock Spaces*; [Gröchenig 2001](https://doi.org/10.1007/978-1-4612-0003-1), *Foundations of Time-Frequency Analysis*; [Seip 1992](https://doi.org/10.1515/crll.1992.429.91), *Density theorems for sampling and interpolation in the Bargmann-Fock space I.*; [Seip & Wallstén 1992](https://doi.org/10.1515/crll.1992.429.107), *Density theorems for sampling and interpolation in the Bargmann-Fock space II.*


### Seip–Wallstén Sampling Necessity in Bargmann–Fock Space

`PaperLib.Analysis.SeipSamplingInterpolation.SeipWallstenNecessity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SeipSamplingInterpolation/SeipWallstenNecessity.lean) · 6 public theorems · 0 definitions · 1,205 lines

This module proves the complete necessity direction of the Seip–Wallstén sampling theorem for `Complex.BargmannFockSpace α` (`α > 0`), together with the sharpness counterexample showing that passage to a uniformly discrete subset cannot be omitted:

1. **Separated thinning (`exists_uniformlyDiscrete_subset_isSamplingSet_bargmannFock`)**: Every `(A, B)`-sampling set `Λ ⊆ ℂ` for `BargmannFockSpace α` contains a uniformly discrete subset `Λ' ⊆ Λ` that remains a sampling set for `BargmannFockSpace α`.
2. **Openness in the Gaussian weight and dilation scale** (`exists_lt_isSamplingSet_bargmannFock`, `exists_one_lt_isSamplingSet_bargmannFock_image_mul_left`): Every sampling set `Λ` for `BargmannFockSpace α` remains a sampling set for `BargmannFockSpace β` for some strictly larger weight `β > α` (equivalently, `r • Λ` remains sampling for `BargmannFockSpace α` for some `r > 1`), proved purely by Gaussian averaging of dilated Weyl translates, local holomorphic oscillation, and uniform Fock–Carleson tail bounds.
3. **Seip–Wallstén sampling necessity (`seipWallsten_necessity_bargmannFock`, `div_pi_lt_lowerBeurlingDensity_of_isSamplingSet_bargmannFock`)**: Every sampling set `Λ` for `BargmannFockSpace α` is a finite union of uniformly discrete sets and contains a uniformly discrete subset `Λ' ⊆ Λ` with strict supercritical density `α / π < lowerBeurlingDensity Λ'` (hence `α / π < lowerBeurlingDensity Λ`).
4. **Sharpness counterexample (`exists_dense_finite_union_uniformlyDiscrete_not_isSamplingSet_bargmannFock`)**: For every `α > 0`, there exists a finite union `Λ` of uniformly discrete sets with `α / π < lowerBeurlingDensity Λ` that is not a sampling set for `BargmannFockSpace α` (formed by shrinking `N`-point clusters around a sparse square lattice).

**Main declarations**

- Separated thinning (`Complex`): `exists_uniformlyDiscrete_subset_isSamplingSet_bargmannFock`.
- Weight & scale openness (`Complex`): `exists_lt_isSamplingSet_bargmannFock`, `exists_one_lt_isSamplingSet_bargmannFock_image_mul_left`.
- Seip–Wallstén necessity (`Complex`): `seipWallsten_necessity_bargmannFock`, `div_pi_lt_lowerBeurlingDensity_of_isSamplingSet_bargmannFock`.
- Sharpness counterexample (`Complex`): `exists_dense_finite_union_uniformlyDiscrete_not_isSamplingSet_bargmannFock`.

**Sources**: [Seip 2004](https://doi.org/10.1090/ulect/033), *Interpolation and Sampling in Spaces of Analytic Functions*; [Zhu 2012](https://doi.org/10.1007/978-1-4419-8801-0), *Analysis on Fock Spaces*; [Seip 1992](https://doi.org/10.1515/crll.1992.429.91), *Density theorems for sampling and interpolation in the Bargmann-Fock space I.*; [Seip & Wallstén 1992](https://doi.org/10.1515/crll.1992.429.107), *Density theorems for sampling and interpolation in the Bargmann-Fock space II.*; [Landau 1967](https://doi.org/10.1007/bf02395039), *Necessary density conditions for sampling and interpolation of certain entire functions*


### Seip–Wallstén Sampling Sufficiency in the Bargmann–Fock Space

`PaperLib.Analysis.SeipSamplingInterpolation.SeipWallstenSufficiency` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SeipSamplingInterpolation/SeipWallstenSufficiency.lean) · 9 public theorems · 0 definitions · 1,135 lines

This module proves the sharp sufficiency direction of the Seip–Wallstén sampling theorem in `Complex.BargmannFockSpace α` (`α > 0`): every finite union `Λ ⊆ ℂ` of uniformly discrete sets containing a uniformly discrete subset `Λ' ⊆ Λ` with `α / π < Complex.lowerBeurlingDensity Λ'` is an `(A, B)`-sampling set for `BargmannFockSpace α`, together with sharp supercritical lattice corollaries.

**Main declarations**

- `Complex.exists_const_norm_apply_zero_le_tsum_perturbed_squareLattice`: uniform Seip–Wallstén pointwise Lagrange interpolation bound in `BargmannFockSpace 1`.
- `Complex.exists_isSamplingSet_bargmannFock_of_hasBoundedDiskCounts_and_subset`, `Complex.exists_isSamplingSet_bargmannFock_of_finite_union_uniformlyDiscrete`, `Complex.exists_isSamplingSet_bargmannFock_of_isUniformlyDiscrete`: sharp Seip–Wallstén sampling sufficiency in `BargmannFockSpace α`.
- `Complex.exists_isSamplingSet_bargmannFock_span_int_pair`, `Complex.exists_isSamplingSet_bargmannFock_zLattice`, `Complex.exists_isSamplingSet_bargmannFock_periodPair_lattice`, `Complex.exists_isSamplingSet_bargmannFock_span_int_I_mul`, `Complex.exists_isSamplingSet_bargmannFock_rectLattice`: supercritical lattice sampling corollaries.

**Sources**: [Seip 2004](https://doi.org/10.1090/ulect/033), *Interpolation and Sampling in Spaces of Analytic Functions*; [Zhu 2012](https://doi.org/10.1007/978-1-4419-8801-0), *Analysis on Fock Spaces*; [Seip 1992](https://doi.org/10.1515/crll.1992.429.91), *Density theorems for sampling and interpolation in the Bargmann-Fock space I.*; [Seip & Wallstén 1992](https://doi.org/10.1515/crll.1992.429.107), *Density theorems for sampling and interpolation in the Bargmann-Fock space II.*; [Gröchenig & Walnut 1992](https://doi.org/10.1007/bf02384875), *A Riesz basis for Bargmann-Fock space related to sampling and interpolation*


### Sharp Subcritical Square-Lattice Interpolation in Bargmann–Fock Space

`PaperLib.Analysis.SeipSamplingInterpolation.SquareLatticeInterpolation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SeipSamplingInterpolation/SquareLatticeInterpolation.lean) · 7 public theorems · 1 definitions · 657 lines

This module closes the subcritical square-lattice interpolation gap in `Complex.BargmannFockSpace α` (`α > 0`) for all scaled Gaussian lattices `Submodule.span ℤ ({a, Complex.I * a} : Set ℂ)` with `Real.pi / α < ‖a‖ ^ 2` (equivalently `Real.sqrt (Real.pi / α) < ‖a‖`), bridging the Ramanathan–Steger necessity threshold and the quantitative Schur criterion (`18 ≤ α * ‖a‖ ^ 2`).

**Main declarations**

- `Complex.norm_deriv_squareLatticeSigma_lattice`, `Complex.deriv_squareLatticeSigma_lattice_ne_zero`: Gaussian-weighted derivative periodicity and nonvanishing of `squareLatticeSigma a` at lattice points `squareLatticePoint a p`.
- `Complex.exists_isInterpolatingSet_bargmannFock_span_int_I_mul`, `Complex.exists_isInterpolatingSet_bargmannFock_span_int_I_mul_of_sqrt_div_lt`, `Complex.infinite_and_exists_isInterpolatingSet_bargmannFock_span_int_I_mul_of_sqrt_div_lt`, `Complex.exists_isRieszSequence_fockNormKernel_span_int_I_mul`: sharp subcritical square-lattice interpolation and Riesz-sequence sufficiency whenever `Real.pi / α < ‖a‖ ^ 2`.
- `Complex.exists_uniformlyDiscrete_isInterpolatingSet_bargmannFock_of_lt_density`: existence of infinite uniformly discrete interpolating sets in `BargmannFockSpace α` of every uniform Beurling density `d ∈ (0, α / Real.pi)`.

**Sources**: [Seip 2004](https://doi.org/10.1090/ulect/033), *Interpolation and Sampling in Spaces of Analytic Functions*; [Zhu 2012](https://doi.org/10.1007/978-1-4419-8801-0), *Analysis on Fock Spaces*; [Mumford 2007](https://doi.org/10.1007/978-0-8176-4577-9), *Tata Lectures on Theta I*; [Seip & Wallstén 1992](https://doi.org/10.1515/crll.1992.429.107), *Density theorems for sampling and interpolation in the Bargmann-Fock space II.*; [Perelomov 1971](https://doi.org/10.1007/bf01036577), *On the completeness of a system of coherent states*


### Square-Lattice Injections and the Square-Lattice Weierstrass Sigma Function

`PaperLib.Analysis.SeipSamplingInterpolation.SquareLatticeSigma` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SeipSamplingInterpolation/SquareLatticeSigma.lean) · 14 public theorems · 6 definitions · 761 lines

Flags: 2 formalization caveats

This module constructs two foundational ingredients for the sufficiency direction of the Seip–Wallstén sampling theorem in `Complex.BargmannFockSpace`:

1. **Bounded-displacement square-lattice injections** (`Complex.exists_bounded_displacement_injection_squareLattice`): every set `Λ ⊆ ℂ` with bounded closed-disk counts and lower Beurling density strictly exceeding `a⁻²` (`a > 0`) admits an injective bounded-displacement perturbation of `a (ℤ + I ℤ)`.
2. **Square-lattice Weierstrass sigma function** (`Complex.squareLatticeSigma`): the entire function `σ_a(z)` built from the shifted Jacobi theta function `jacobiTheta₂`, with simple zeros precisely on `a (ℤ + I ℤ)`, exact Gaussian-weighted lattice periodicity, and uniform two-sided Gaussian-distance bounds relative to the nearest lattice point `Complex.nearestSquareLattice`.

**Main declarations**

- `Complex.squareLatticePoint`, `Complex.squareLatticePoint_apply`, `Complex.squareLatticePoint_re`, `Complex.squareLatticePoint_im`, `Complex.squareLatticePoint_injective`, `Complex.exists_bounded_displacement_injection_squareLattice`: square-lattice coordinates and bounded-displacement injection from supercritical `D⁻(Λ)`.
- `Complex.squareLatticeSigma`, `Complex.squareLatticeSigma_def`, `Complex.differentiable_squareLatticeSigma`, `Complex.squareLatticeSigma_eq_zero_iff`, `Complex.analyticOrderAt_squareLatticeSigma_lattice`, `Complex.norm_squareLatticeSigma_mul_exp_add_lattice`: square-lattice sigma function.
- `Complex.nearestSquareLattice`, `Complex.nearestSquareLattice_def`, `Complex.norm_sub_nearestSquareLattice_re_im`, `Complex.le_norm_sub_of_ne_nearestSquareLattice`, `Complex.exists_two_sided_bounds_squareLatticeSigma`: nearest square-lattice point and uniform two-sided Gaussian-distance bounds for `squareLatticeSigma`.

**Sources**: [Seip 2004](https://doi.org/10.1090/ulect/033), *Interpolation and Sampling in Spaces of Analytic Functions*; [Mumford 2007](https://doi.org/10.1007/978-0-8176-4577-9), *Tata Lectures on Theta I*; [Fay 1973](https://doi.org/10.1007/bfb0060090), *Theta Functions on Riemann Surfaces*; [Seip 1992](https://doi.org/10.1515/crll.1992.429.91), *Density theorems for sampling and interpolation in the Bargmann-Fock space I.*; [Seip & Wallstén 1992](https://doi.org/10.1515/crll.1992.429.107), *Density theorems for sampling and interpolation in the Bargmann-Fock space II.*


### Completed Tensor Products of Bessel Families, Hilbert Frames, and Riesz Sequences

`PaperLib.Analysis.SeipSamplingInterpolation.TensorFrame` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SeipSamplingInterpolation/TensorFrame.lean) · 45 public theorems · 3 definitions · 1,044 lines

Over an `RCLike` scalar field `𝕜` (`ℝ` or `ℂ`) and arbitrary index types `ι₁, ι₂` without countability, decidability, or finite-dimensionality assumptions, this module develops completed Hilbert tensor products of Hilbert bases, Bessel families, Hilbert frames, tight and Parseval frames, Riesz sequences, and Riesz bases, together with Bourouihiya's converse theorems and explicit finite- and infinite-dimensional non-vacuity and sharpness witnesses.

**Main declarations**

- Tensor Hilbert bases & canonical `ℓ²` unitary (`HilbertBasis`, `HilbertTensor`): `HilbertBasis.tmul`, `HilbertBasis.tmul_apply`, `HilbertBasis.tmul_repr_tmul`, `HilbertTensor.dense_span_tmul_of_dense`, `HilbertTensor.lpTwoEquiv`, `HilbertTensor.lpTwoEquiv_tmul`, `HilbertTensor.lpTwoEquiv_symm_single`, `HilbertTensor.eq_lpTwoEquiv_of_tmul`, `HilbertTensor.subsingleton_of_subsingleton_left`, `HilbertTensor.subsingleton_of_subsingleton_right`.
- Tensor Bessel families & operator factorizations (`InnerProductSpace`): `IsBesselFamily.tmul`, `IsBesselFamily.analysisCLM_tmul`, `IsBesselFamily.synthesisCLM_tmul`, `IsBesselFamily.frameCLM_tmul`, `IsBesselFamily.of_tmul_left`, `IsBesselFamily.of_tmul_right`, `exists_isBesselFamily_tmul_iff`.
- Tensor Hilbert frames & Bourouihiya's converse (`InnerProductSpace`): `IsHilbertFrame.tmul`, `IsHilbertFrame.frameEquiv_symm_tmul`, `IsHilbertFrame.dualFamily_tmul`, `IsTightFrame.tmul`, `IsParsevalFrame.tmul`, `IsHilbertFrame.of_tmul_left`, `IsHilbertFrame.of_tmul_right`, `IsHilbertFrame.exists_of_tmul_left`, `IsHilbertFrame.exists_of_tmul_right`, `IsTightFrame.exists_of_tmul_left`, `IsTightFrame.exists_of_tmul_right`, `exists_isHilbertFrame_tmul_iff`, `exists_isTightFrame_tmul_iff`.
- Tensor Riesz sequences & Riesz bases (`InnerProductSpace`): `IsRieszSequence.tmul`, `IsRieszSequence.of_tmul_left`, `IsRieszSequence.of_tmul_right`, `exists_isRieszSequence_tmul_iff_of_exists_ne_zero`, `exists_isRieszSequence_tmul_iff`, `IsRieszBasis.tmul`, `IsRieszBasis.exists_of_tmul_left`, `IsRieszBasis.exists_of_tmul_right`, `exists_isRieszBasis_tmul_iff`.
- Non-vacuity & hypothesis-sharpness witnesses (`InnerProductSpace`): `mercedesBenzTensorFrame`, `isTightFrame_mercedesBenzTensorFrame`, `not_isParsevalFrame_mercedesBenzTensorFrame`, `not_isRieszSequence_mercedesBenzTensorFrame`, `isParsevalFrame_tmul_zero_bot_and_not_exists_isHilbertFrame`, `exists_redundant_hilbertFrame_tmul_lp_nat`.

**Sources**: [Christensen 2003](https://doi.org/10.1007/978-0-8176-8224-8), *An Introduction to Frames and Riesz Bases*; [Gröchenig 2001](https://doi.org/10.1007/978-1-4612-0003-1), *Foundations of Time-Frequency Analysis*; [Casazza & Kutyniok 2012](https://doi.org/10.1007/978-0-8176-8373-3), *Finite Frames*; [Duffin & Schaeffer 1952](https://doi.org/10.1090/s0002-9947-1952-0047179-6), *A Class of Nonharmonic Fourier Series*; [Casazza 2000](https://doi.org/10.11650/twjm/1500407227), *The art of frame theory*


### Bargmann–Fock Weyl Translations, Scale Dilations, and Phase-Space Covariance

`PaperLib.Analysis.SeipSamplingInterpolation.WeylTranslation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SeipSamplingInterpolation/WeylTranslation.lean) · 20 public theorems · 5 definitions · 538 lines

For a Gaussian scale parameter `α > 0`, this module constructs the projective unitary Weyl translation group and unitary scale dilations on `Complex.BargmannFockSpace α` and establishes phase-space covariance of sampling and interpolating sets:

1. **RKHS kernel bridges**: identifies `RKHS.scalarKer (BargmannFockSpace α)` with `fockKernel α` and `RKHS.normKerFun (BargmannFockSpace α)` with `fockNormKernel α`, and registers positivity of the rescaled Gaussian parameter `α / ‖c‖ ^ 2` for `[NeZero c]`.
2. **Weyl unitary translations (`Complex.weylTranslation`)**: constructs the surjective `ℂ`-linear isometry `(weylTranslation α w f) z = f (z - w) * exp (α * conj w * z - α / 2 * ‖w‖ ^ 2)`, proving Gaussian-weighted modulus covariance, `T_{α, 0} = id`, `T_{α, w}⁻¹ = T_{α, w}^* = T_{α, -w}`, the Weyl cocycle `T_{α, u} ∘ T_{α, v} = exp (i α Im(conj u * v)) T_{α, u + v}`, and coherent-state covariance `T_{α, w} k̃_ζ = exp (i α Im(conj w * ζ)) k̃_{ζ + w}`.
3. **Fock scale dilations (`Complex.fockDilation`)**: constructs the surjective `ℂ`-linear isometry `fockDilation α c : BargmannFockSpace α ≃ₗᵢ[ℂ] BargmannFockSpace (α / ‖c‖ ^ 2)` (`(D_{α, c} f) z = f (z / c)`) with inverse `(D_{α, c}⁻¹ g) ζ = g (c * ζ)` and coherent-state covariance `D_{α, c} k̃_ζ^{(α)} = k̃_{c ζ}^{(α / ‖c‖ ^ 2)}`.
4. **Sampling and interpolation covariance**: proves invariance of `(A, B)`-sampling and `M`-interpolating sets under translations `Λ + w` and scale covariance under `c • Λ`.

**Main declarations**

- `Complex.scalarKer_bargmannFockSpace`, `Complex.normKerFun_bargmannFockSpace`, `Complex.scalarKer_bargmannFockSpace_ne_zero`, `Complex.instFactDivNormSqPos`
- `Complex.weylTranslation`, `Complex.weylTranslation_apply`, `Complex.norm_weylTranslation_apply_mul_exp`, `Complex.weylTranslation_zero`, `Complex.weylTranslation_apply_weylTranslation`, `Complex.weylTranslation_comp`, `Complex.weylTranslation_symm`, `Complex.adjoint_weylTranslation`, `Complex.weylTranslation_fockNormKernel`
- `Complex.fockDilation`, `Complex.fockDilation_apply`, `Complex.fockDilation_symm_apply`, `Complex.fockDilation_fockNormKernel`
- `Complex.isSamplingSet_bargmannFock_image_add_right_iff`, `Complex.isInterpolatingSet_bargmannFock_image_add_right_iff`, `Complex.isSamplingSet_bargmannFock_image_mul_left_iff`, `Complex.isInterpolatingSet_bargmannFock_image_mul_left_iff`

**Sources**: [Zhu 2012](https://doi.org/10.1007/978-1-4419-8801-0), *Analysis on Fock Spaces*; [Ali, Antoine & Gazeau 2000](https://doi.org/10.1007/978-1-4612-1258-4), *Coherent States, Wavelets and Their Generalizations*; [Gröchenig 2001](https://doi.org/10.1007/978-1-4612-0003-1), *Foundations of Time-Frequency Analysis*; [Bargmann 1961](https://doi.org/10.1002/cpa.3160140303), *On a Hilbert space of analytic functions and an associated integral transform. Part I*; [Bargmann 1962](https://doi.org/10.1073/pnas.48.2.199), *Remarks on a Hilbert Space of Analytic Functions*; [Janssen 1982](https://doi.org/10.1063/1.525426), *Bargmann transform, Zak transform, and coherent states*


