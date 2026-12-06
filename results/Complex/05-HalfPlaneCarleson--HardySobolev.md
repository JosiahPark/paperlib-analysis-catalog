# Complex — HalfPlaneCarleson – HardySobolev

Area `PaperLib.Analysis.Complex` of DeepMind's PaperLib: 910 modules, 28,757 public theorems, 4,356 definitions. This file is part 5 of 12 (33 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `HalfPlaneCarleson/Blaschke` | 32 | Half-Plane Blaschke Sequences, Blaschke Products, and Hardy Zero Theorems |
| `HalfPlaneCarleson/CarlesonEmbedding` | 54 | Half-Plane Carleson Measures and the $\mathcal{H}^2(\mathbb{C}_+)$ Carleson Embedding Theorem |
| `HalfPlaneCarleson/HilbertSpace` | 47 | Bundled Right Half-Plane Hardy Hilbert Space and Canonical Extension |
| `HalfPlaneCarleson/ReproducingKernel` | 19 | Cauchy Reproducing Kernels and Weak Boundary Vanishing on `HalfPlaneH2Space` |
| `HalfPlaneCarleson/Smirnov` | 31 | Right Half-Plane Smirnov Class, Boundary-`L²` Principle, and Uniqueness |
| `HalfPlaneCarleson/VanishingCarleson` | 27 | Vanishing Half-Plane Carleson Measures and Compactness of the Carleson Embedding |
| `HalfPlaneCarleson/VerticalHardy` | 14 | Intrinsic Vertical-`L²` Characterization of the Right Half-Plane Hardy Space |
| `HalfPlaneHardy/Basic` | 62 | Cayley Transform, Poisson Kernel, and Logarithmic Variational Bounds on Right Half-Planes |
| `HalfPlaneHardy/BochnerHardy` | 61 | Vector-Valued Upper-Half-Plane Hardy Spaces, Fourier–Laplace Transform, and Cauchy Transform |
| `HalfPlaneHardy/BoundaryValues` | 15 | Upper-Half-Plane Hardy Space Boundary Traces, Cauchy Representations, and Kramers–Kronig Relations |
| `HalfPlaneHardy/CartwrightLevinson` | 9 | Cartwright–Levinson Logarithmic Integrability Theorem |
| `HalfPlaneHardy/HardySpace` | 13 | Right-Half-Plane Hardy Class and Shifted-Slice Boundedness |
| `HalfPlaneHardy/KramersKronig` | 69 | Dispersion Hilbert Transforms, Poisson Limits, and $L^p$ Kramers–Kronig Relations |
| `HalfPlaneHardy/SzegoJensen` | 5 | Cayley Pullback, Boundary Uniqueness, and Szegő--Jensen Inequality |
| `HalfPlaneRigidity` | 51 | Shifted Half-Plane Schwarz Reflection and Liouville Rigidity |
| `HalfPlaneSpace/Bloch` | 91 | Upper Half-Plane Bloch Space $B_\infty(\Pi_+)$ and Boundary Rigidity |
| `HalfPlaneSpace/Hardy` | 76 | Upper Half-Plane Hardy Space $H^2(\Pi_+)$ |
| `HalfPlaneSpace/VerticalHalfStrip` | 8 | Phragmén–Lindelöf Principle on Vertical Half-Strips |
| `HalfPlaneSpace/Volterra` | 95 | Volterra-Type Integral Operators $J_g$ and $I_g$ from $H^2(\Pi_+)$ to $B_\infty(\Pi_+)$ |
| `HalfPlaneSpace/WeightedBergman` | 45 | Weighted Bergman Spaces $\mathcal{A}^2_{\alpha}(\mathbb{C}_+)$ on the Right Half-Plane |
| `HalfPlaneSpace/WeightedBergmanLaplace` | 21 | Paley–Wiener Representation and Reproducing Kernels for Weighted Bergman Spaces |
| `HalfPlaneStability/Basic` | 96 | Algebraic and Analytic Foundations of Half-Plane Stability |
| `HalfPlaneStability/Homogenization` | 19 | Borcea--Brändén--Liggett Nonnegative Homogenization |
| `HalfPlaneStability/InterlacingFamily` | 5 | Interlacing Family Min-Max Root Selection for Mixed Characteristic Polynomials |
| `HalfPlaneStability/JumpSystem` | 19 | Jump-System, Same-Phase, and Binomial Classification Theorems for Half-Plane Stability |
| `HalfPlaneStability/MixedCharpoly` | 28 | Symmetric Rank-One Pencils and Binary Mixed Characteristic Polynomials |
| `HalfPlaneStability/Polarization` | 38 | Walsh One-Step and Symmetric Multi-Affine Polarization |
| `HalfPlaneStability/Preservers` | 70 | Hurwitz-Based Stability Preservers for Multivariate Complex Polynomials |
| `HalfPlaneStability/Rayleigh` | 4 | Borcea--Brändén Rayleigh Inequality for Real-Coefficient Stable Polynomials |
| `HardySobolev/Algebra` | 37 | Banach-Algebra Structure, Polynomial Density, and Volterra Similarity on $\mathcal{S}^2$ |
| `HardySobolev/Basic` | 43 | The Analytic Hardy–Sobolev Space $\mathcal{S}^2(\mathbb{D})$ and Complex Volterra Operator |
| `HardySobolev/DerivativeHardy` | 20 | Derivative-Hardy Weight Equivalence on $\mathcal{S}^2(\mathbb{D})$ |
| `HardySobolev/Korenblum` | 20 | Korenblum's Closed-Ideal Classification in $\mathcal{S}^2(\mathbb{D})$ and $\mathcal{S}_0^2$ |

### Half-Plane Blaschke Sequences, Blaschke Products, and Hardy Zero Theorems

`PaperLib.Analysis.Complex.HalfPlaneCarleson.Blaschke` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Complex/HalfPlaneCarleson/Blaschke.lean) · 32 public theorems · 3 definitions · 754 lines

Half-plane Blaschke sequences `Complex.IsHalfPlaneBlaschkeSeq`, normalized Blaschke factors `Complex.halfPlaneBlaschkeFactor` and products `Complex.halfPlaneBlaschkeProduct` (with `b_1(s) = (1 - s) / (1 + s)` matching `rightHalfPlaneCayleyInv 0 1`), local uniform convergence and zero-locus realization in `Complex.HalfPlaneH2Space`, single-zero Blaschke division, Blaschke zero necessity, and non-Blaschke criteria on arithmetic sequences and subsets of `ℕ`.

**Public declarations** (extracted from source; the module docstring lists none)

`IsHalfPlaneBlaschkeSeq`, `isHalfPlaneBlaschkeSeq_def`, `isHalfPlaneBlaschkeSeq_iff`, `IsHalfPlaneBlaschkeSeq.mem_openRightHalfPlane`, `IsHalfPlaneBlaschkeSeq.summable`, `isHalfPlaneBlaschkeSeq_of_isEmpty`, `isHalfPlaneBlaschkeSeq_of_finite`, `IsHalfPlaneBlaschkeSeq.comp_injective`, `IsHalfPlaneBlaschkeSeq.countable`, `halfPlaneBlaschkeFactor`, `halfPlaneBlaschkeFactor_def`, `halfPlaneBlaschkeFactor_one`, `halfPlaneBlaschkeFactor_of_ne_one`, `halfPlaneBlaschkeFactor_eq_normalizedBlaschkeFactor`, `norm_halfPlaneBlaschkeFactor_eq_one_of_mem_imagAxisSet`, `norm_halfPlaneBlaschkeFactor_lt_one`, `norm_halfPlaneBlaschkeFactor_le_one`, `halfPlaneBlaschkeFactor_eq_zero_iff`, `differentiableOn_halfPlaneBlaschkeFactor`, `isBlaschkeSeq_rightHalfPlaneCayleyInv_of_isHalfPlaneBlaschkeSeq`, `halfPlaneBlaschkeProduct`, `halfPlaneBlaschkeProduct_def`, `halfPlaneBlaschkeProduct_apply`, `halfPlaneBlaschkeProduct_eq_blaschkeSeqMap`, `hasProdLocallyUniformlyOn_halfPlaneBlaschkeFactor`, `differentiableOn_halfPlaneBlaschkeProduct`, `norm_halfPlaneBlaschkeProduct_le_one`, `halfPlaneBlaschkeProduct_eq_zero_iff`, `exists_hardy_zeros_of_isHalfPlaneBlaschkeSeq`, `exists_div_blaschkeFactor`, `isHalfPlaneBlaschkeSeq_of_forall_eval_eq_zero`, `eq_zero_of_not_isHalfPlaneBlaschkeSeq`, `not_isHalfPlaneBlaschkeSeq_of_subset`, `not_isHalfPlaneBlaschkeSeq_nat_add_half`, `isHalfPlaneBlaschkeSeq_pow_half`

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and analytical estimates for right half-plane Blaschke sequences, convergent Blaschke products, and boundary modulus one. (32 declarations; Kim 1984; Daepp, Gorkin & Mortini 2002; Cargo 1962)

**Sources**: [Garnett 2007](https://doi.org/10.1007/0-387-49763-3), *Bounded Analytic Functions*; [Koosis 1988](https://doi.org/10.1017/cbo9780511566196), *The Logarithmic Integral I*; [Garcia, Mashreghi & Ross 2018](https://doi.org/10.1007/978-3-319-78247-8), *Finite Blaschke Products and Their Connections*; [Kim 1984](https://doi.org/10.2140/pjm.1984.114.175), *Derivatives of Blaschke products*; [Daepp, Gorkin & Mortini 2002](https://doi.org/10.1080/00029890.2002.11919914), *Ellipses and Finite Blaschke Products*; [Cargo 1962](https://doi.org/10.4153/cjm-1962-026-2), *Angular and Tangential Limits of Blaschke Products and their Successive Derivatives*


### Half-Plane Carleson Measures and the $\mathcal{H}^2(\mathbb{C}_+)$ Carleson Embedding Theorem

`PaperLib.Analysis.Complex.HalfPlaneCarleson.CarlesonEmbedding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Complex/HalfPlaneCarleson/CarlesonEmbedding.lean) · 54 public theorems · 5 definitions · 1,398 lines

Defines closed half-plane Carleson squares `Complex.halfPlaneCarlesonSquare`, half-plane Carleson measures (`Complex.IsHalfPlaneCarlesonMeasureWith`, `Complex.IsHalfPlaneCarlesonMeasure`) on `ℂ` supported on `Complex.closedRightHalfPlane`, proves the forward Carleson `H²` embedding inequality by splitting into the boundary measure on `Complex.imagAxisSet` and the interior measure on `Complex.openRightHalfPlane` via Poisson majorization and the doubling-space Carleson embedding theorem, establishes the converse via Cauchy reproducing kernels, packages the bounded linear operator `Complex.HalfPlaneH2Space.carlesonEmbedding`, and provides positive and negative witnesses.

**Main declarations**

- Carleson squares & measures: `Complex.halfPlaneCarlesonSquare`, `Complex.halfPlaneCarlesonSquare_def`, `Complex.mem_halfPlaneCarlesonSquare_iff`, `Complex.isClosed_halfPlaneCarlesonSquare`, `Complex.measurableSet_halfPlaneCarlesonSquare`, `Complex.isCompact_halfPlaneCarlesonSquare`, `Complex.halfPlaneCarlesonSquare_subset_closedRightHalfPlane`, `Complex.IsHalfPlaneCarlesonMeasureWith`, `Complex.isHalfPlaneCarlesonMeasureWith_def`, `Complex.isHalfPlaneCarlesonMeasureWith_iff`, `Complex.IsHalfPlaneCarlesonMeasure`, `Complex.isHalfPlaneCarlesonMeasure_def`, `Complex.isHalfPlaneCarlesonMeasure_iff`, `Complex.IsHalfPlaneCarlesonMeasureWith.measure_closedBall_lt_top`, `Complex.IsHalfPlaneCarlesonMeasureWith.isFiniteMeasure_restrict_halfPlaneCarlesonSquare`.
- Carleson `H²` embedding theorem & operator: `Complex.IsHalfPlaneCarlesonMeasureWith.restrict_imagAxisSet_le`, `Complex.IsHalfPlaneCarlesonMeasureWith.lintegral_canonicalExt_sq_le`, `Complex.isHalfPlaneCarlesonMeasureWith_of_lintegral_canonicalExt_sq_le`, `Complex.isHalfPlaneCarlesonMeasure_iff_exists_lintegral_le`, `Complex.HalfPlaneH2Space.memLp_canonicalExt_of_isHalfPlaneCarlesonMeasure`, `Complex.HalfPlaneH2Space.carlesonEmbedding`, `Complex.HalfPlaneH2Space.carlesonEmbedding_def`, `Complex.HalfPlaneH2Space.carlesonEmbedding_coeFn_ae`, `Complex.HalfPlaneH2Space.norm_carlesonEmbedding_sq_eq_integral`, `Complex.HalfPlaneH2Space.isHalfPlaneCarlesonMeasureWith_of_carlesonEmbedding`, `Complex.HalfPlaneH2Space.isHalfPlaneCarlesonMeasure_iff_exists_carlesonEmbedding`.
- Concrete witnesses: `Complex.isHalfPlaneCarlesonMeasureWith_one_dirac_one`, `Complex.isHalfPlaneCarlesonMeasureWith_imagAxisMeasure`, `Complex.exists_isHalfPlaneCarlesonMeasure`, `Complex.not_isHalfPlaneCarlesonMeasureWith_volume_restrict`, `Complex.not_isHalfPlaneCarlesonMeasure_volume_restrict`, `Complex.exists_not_isHalfPlaneCarlesonMeasure`.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and analytical estimates for half-plane Carleson square measures and bounded H2(C+) Carleson embeddings. (54 declarations; Carleson 1962; Carleson 1958; Jacob, Partington & Pott 2012)

**Sources**: [Garnett 2007](https://doi.org/10.1007/0-387-49763-3), *Bounded Analytic Functions*; [Koosis 1988](https://doi.org/10.1017/cbo9780511566196), *The Logarithmic Integral I*; [Zhu 2007](https://doi.org/10.1090/surv/138), *Operator Theory in Function Spaces*; [Carleson 1962](https://doi.org/10.2307/1970375), *Interpolations by Bounded Analytic Functions and the Corona Problem*; [Carleson 1958](https://doi.org/10.2307/2372840), *An Interpolation Problem for Bounded Analytic Functions*; [Jacob, Partington & Pott 2012](https://doi.org/10.1016/j.jfa.2012.11.016), *On Laplace–Carleson embedding theorems*


### Bundled Right Half-Plane Hardy Hilbert Space and Canonical Extension

`PaperLib.Analysis.Complex.HalfPlaneCarleson.HilbertSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Complex/HalfPlaneCarleson/HilbertSpace.lean) · 47 public theorems · 7 definitions · 966 lines

Packages `Complex.HalfPlaneH2Space` as a closed complex Hilbert subspace of `Lp ℂ 2 Complex.imagAxisMeasure` isometrically isomorphic to `L²(0, ∞)` via the unilateral Laplace transform (`Complex.laplaceToHardyEquiv`), develops interior evaluation `eval`, vertical-bound constructors, bounded holomorphic multiplication `mulBoundedHolomorphic`, and constructs the Borel measurable canonical extension `canonicalExt` on `ℂ` with Cauchy and Poisson integral representations.

**Main declarations**

- Bundled Hilbert space & constructors: `Complex.HalfPlaneH2Space`, `Complex.halfPlaneH2Space_def`, `Complex.mem_halfPlaneH2Space_iff`, `Complex.laplaceToHardyEquiv`, `Complex.laplaceToHardyEquiv_def`, `Complex.isClosed_halfPlaneH2Space`, `Complex.HalfPlaneH2Space.eval`, `Complex.HalfPlaneH2Space.mkOfIsInHalfPlaneHardy`, `Complex.HalfPlaneH2Space.mkOfIsInHalfPlaneHardy_def`, `Complex.HalfPlaneH2Space.mkOfVerticalBound`, `Complex.HalfPlaneH2Space.mkOfVerticalBound_def`.
- Bounded holomorphic multipliers: `Complex.HalfPlaneH2Space.mulBoundedHolomorphic`, `Complex.HalfPlaneH2Space.mulBoundedHolomorphic_def`, `Complex.HalfPlaneH2Space.norm_mulBoundedHolomorphic_le`, `Complex.HalfPlaneH2Space.norm_mulBoundedHolomorphic_apply_le`.
- Canonical measurable extension & integral formulas: `Complex.HalfPlaneH2Space.canonicalExt`, `Complex.HalfPlaneH2Space.measurable_canonicalExt`, `Complex.HalfPlaneH2Space.canonicalExt_ae_eq_coeLp`, `Complex.HalfPlaneH2Space.norm_sq_eq_integral_canonicalExt`, `Complex.HalfPlaneH2Space.inner_eq_integral_canonicalExt`, `Complex.HalfPlaneH2Space.eval_eq_integral_inv_sub_canonicalExt`, `Complex.HalfPlaneH2Space.eval_eq_poisson_integral_canonicalExt`, `Complex.HalfPlaneH2Space.canonicalExt_eq_of_continuousOn`.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and analytical estimates for bundled right half-plane Hardy Hilbert space and Paley-Wiener Fourier-Laplace isometry. (47 declarations; Jacob, Partington & Pott 2012; Duren, Gallardo-Gutiérrez & Montes-Rodríguez 2007; Carmichael & Hayashi 1980)

**Sources**: [Garnett 2007](https://doi.org/10.1007/0-387-49763-3), *Bounded Analytic Functions*; [Koosis 1988](https://doi.org/10.1017/cbo9780511566196), *The Logarithmic Integral I*; [Conway 1995](https://doi.org/10.1007/978-1-4612-0817-4), *Functions of One Complex Variable II*; [Jacob, Partington & Pott 2012](https://doi.org/10.1016/j.jfa.2012.11.016), *On Laplace–Carleson embedding theorems*; [Duren, Gallardo-Gutiérrez & Montes-Rodríguez 2007](https://doi.org/10.1112/blms/bdm026), *A Paley-Wiener theorem for Bergman spaces with application to invariant subspaces*; [Carmichael & Hayashi 1980](https://doi.org/10.2140/pjm.1980.90.51), *Analytic functions in tubes which are representable by Fourier-Laplace integrals*


### Cauchy Reproducing Kernels and Weak Boundary Vanishing on `HalfPlaneH2Space`

`PaperLib.Analysis.Complex.HalfPlaneCarleson.ReproducingKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Complex/HalfPlaneCarleson/ReproducingKernel.lean) · 19 public theorems · 3 definitions · 346 lines

Flags: 1 formalization caveat

Defines the Cauchy reproducing kernels `k_w(s) = (s + conj w)⁻¹` (`reproducingKernel w`), the evaluation continuous linear functional `evalCLM w`, proves norm density of the linear span of reproducing kernels, continuity of `canonicalExt` on finite spans, and weak boundary vanishing of normalized reproducing kernels `normalizedReproducingKernel w` near `iℝ` and `∞`.

**Main declarations**

- Reproducing kernels & density: `Complex.HalfPlaneH2Space.reproducingKernel`, `Complex.HalfPlaneH2Space.reproducingKernel_def`, `Complex.HalfPlaneH2Space.reproducingKernel_canonicalExt`, `Complex.HalfPlaneH2Space.inner_reproducingKernel_left`, `Complex.HalfPlaneH2Space.inner_reproducingKernel_right`, `Complex.HalfPlaneH2Space.norm_reproducingKernel_sq`, `Complex.HalfPlaneH2Space.norm_reproducingKernel`, `Complex.HalfPlaneH2Space.reproducingKernel_ne_zero`, `Complex.HalfPlaneH2Space.evalCLM`, `Complex.HalfPlaneH2Space.evalCLM_def`, `Complex.HalfPlaneH2Space.norm_evalCLM`, `Complex.HalfPlaneH2Space.topologicalClosure_span_reproducingKernel`, `Complex.HalfPlaneH2Space.continuousOn_canonicalExt_of_mem_span_reproducingKernel`, `Complex.HalfPlaneH2Space.normalizedReproducingKernel`, `Complex.HalfPlaneH2Space.normalizedReproducingKernel_def`, `Complex.HalfPlaneH2Space.norm_normalizedReproducingKernel`, `Complex.HalfPlaneH2Space.exists_norm_inner_normalizedReproducingKernel_lt`.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and analytical estimates for Cauchy reproducing kernels in H2(C+) and weak boundary-vanishing properties. (19 declarations; Aronszajn 1950; Carleson 1962)

**Sources**: [Garnett 2007](https://doi.org/10.1007/0-387-49763-3), *Bounded Analytic Functions*; [Zhu 2007](https://doi.org/10.1090/surv/138), *Operator Theory in Function Spaces*; [Duren & Schuster 2004](https://doi.org/10.1090/surv/100), *Bergman Spaces*; [Aronszajn 1950](https://doi.org/10.1090/s0002-9947-1950-0051437-7), *Theory of reproducing kernels*; [Carleson 1962](https://doi.org/10.2307/1970375), *Interpolations by Bounded Analytic Functions and the Corona Problem*


### Right Half-Plane Smirnov Class, Boundary-`L²` Principle, and Uniqueness

`PaperLib.Analysis.Complex.HalfPlaneCarleson.Smirnov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Complex/HalfPlaneCarleson/Smirnov.lean) · 31 public theorems · 1 definitions · 1,034 lines

Develops the right half-plane Smirnov class `Complex.IsInHalfPlaneSmirnov` (`N⁺(ℂ_+)` equipped with its boundary trace on `iℝ`), algebraic and bounded-multiplier closure rules, rational-growth and Hardy-space membership criteria, exponential non-membership (`Complex.not_isInHalfPlaneSmirnov_exp`), Smirnov's boundary-`L²` maximum principle (`Complex.isInHalfPlaneSmirnov_div_add_one_of_memLp_boundary` and `Complex.hasHalfPlaneVerticalL2Bound_of_isInHalfPlaneSmirnov_of_integrable`), and interior uniqueness along injective non-Blaschke sequences (`Complex.eqOn_of_isInHalfPlaneSmirnov_of_not_isHalfPlaneBlaschkeSeq`).

**Public declarations** (extracted from source; the module docstring lists none)

`IsInHalfPlaneSmirnov`, `isInHalfPlaneSmirnov_def`, `isInHalfPlaneSmirnov_iff`, `IsInHalfPlaneSmirnov.differentiableOn`, `IsInHalfPlaneSmirnov.aestronglyMeasurable_boundary`, `IsInHalfPlaneSmirnov.tendsto_boundary`, `IsInHalfPlaneSmirnov.exists_multipliers`, `IsInHalfPlaneSmirnov.ae_eq_boundary_of_eqOn`, `IsInHalfPlaneSmirnov.congr_ae`, `IsInHalfPlaneSmirnov.congr`, `isInHalfPlaneSmirnov_zero`, `isInHalfPlaneSmirnov_const`, `IsInHalfPlaneSmirnov.smul`, `IsInHalfPlaneSmirnov.neg`, `IsInHalfPlaneSmirnov.add`, `IsInHalfPlaneSmirnov.sub`, `IsInHalfPlaneSmirnov.mul_of_bounded_holomorphic`, `IsInHalfPlaneSmirnov.mul_of_ae_tendsto_of_norm_le`, `IsInHalfPlaneSmirnov.mul_of_continuousOn_of_norm_le`, `IsInHalfPlaneSmirnov.div_add_one`, `IsInHalfPlaneSmirnov.of_rational_hasHalfPlaneVerticalL2Bound`, `IsInHalfPlaneSmirnov.of_ae_tendsto_of_rational_hasHalfPlaneVerticalL2Bound`, `isInHalfPlaneSmirnov_of_hasHalfPlaneVerticalL2Bound`, `IsInHalfPlaneHardy.isInHalfPlaneSmirnov`, `isInHalfPlaneSmirnov_canonicalExt`, `isInHalfPlaneSmirnov_div_add_one_of_memLp_boundary`, `hasHalfPlaneVerticalL2Bound_of_isInHalfPlaneSmirnov_of_integrable`, `integral_norm_sq_vertical_le_of_isInHalfPlaneSmirnov_of_integrable`, `exists_halfPlaneH2Space_of_isInHalfPlaneSmirnov_of_integrable`, `not_isInHalfPlaneSmirnov_exp`, `eqOn_zero_of_isInHalfPlaneSmirnov_of_not_isHalfPlaneBlaschkeSeq`, `eqOn_of_isInHalfPlaneSmirnov_of_not_isHalfPlaneBlaschkeSeq`

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and analytical estimates for right half-plane Smirnov class, outer denominators, and boundary-L2 maximum principles. (31 declarations; Aleman, Hartz, McCarthy & Richter 2017; Hartmann, Massaneda, Nicolau & Thomas 2004)

**Sources**: [Garnett 2007](https://doi.org/10.1007/0-387-49763-3), *Bounded Analytic Functions*; [Koosis 1988](https://doi.org/10.1017/cbo9780511566196), *The Logarithmic Integral I*; [Aleman, Hartz, McCarthy & Richter 2017](https://doi.org/10.1112/jlms.12060), *The Smirnov class for spaces with the complete Pick property*; [Hartmann, Massaneda, Nicolau & Thomas 2004](https://doi.org/10.1016/j.jfa.2004.02.015), *Interpolation in the Nevanlinna and Smirnov classes and harmonic majorants*


### Vanishing Half-Plane Carleson Measures and Compactness of the Carleson Embedding

`PaperLib.Analysis.Complex.HalfPlaneCarleson.VanishingCarleson` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Complex/HalfPlaneCarleson/VanishingCarleson.lean) · 27 public theorems · 7 definitions · 1,252 lines

Defines the boundary-infinity region `Complex.vanishingCarlesonRegion` near the imaginary axis and infinity in the open right half-plane, introduces vanishing half-plane Carleson measures (`Complex.IsVanishingHalfPlaneCarlesonMeasure`), proves the compact-exhaustion equivalence and the unconditional half-plane Carleson bound, establishes the Pang–Perälä–Wang characterization of compactness of `Complex.HalfPlaneH2Space.carlesonEmbedding` via Cauchy reproducing kernels and Arzelà–Ascoli precompactness on compact interior subsets, and provides positive and negative witnesses separating vanishing from general half-plane Carleson measures.

**Main declarations**

- Boundary-infinity region & vanishing Carleson measures: `Complex.vanishingCarlesonRegion`, `Complex.vanishingCarlesonRegion_def`, `Complex.mem_vanishingCarlesonRegion_iff`, `Complex.vanishingCarlesonRegion_subset_openRightHalfPlane`, `Complex.isOpen_vanishingCarlesonRegion`, `Complex.vanishingCarlesonRegion_mono`, `Complex.IsVanishingHalfPlaneCarlesonMeasure`, `Complex.isVanishingHalfPlaneCarlesonMeasure_def`, `Complex.isVanishingHalfPlaneCarlesonMeasure_iff`, `Complex.isVanishingHalfPlaneCarlesonMeasure_zero`, `Complex.IsVanishingHalfPlaneCarlesonMeasure.support_compl_eq_zero`, `Complex.IsVanishingHalfPlaneCarlesonMeasure.mono_measure`, `Complex.IsVanishingHalfPlaneCarlesonMeasure.smul`, `Complex.IsVanishingHalfPlaneCarlesonMeasure.add`.
- Compact-exhaustion equivalence, unconditional Carleson bound & embedding compactness: `Complex.isVanishingHalfPlaneCarlesonMeasure_iff_forall_isCompact`, `Complex.IsVanishingHalfPlaneCarlesonMeasure.isHalfPlaneCarlesonMeasure`, `Complex.IsVanishingHalfPlaneCarlesonMeasure.isLocallyFiniteMeasure`, `Complex.IsVanishingHalfPlaneCarlesonMeasure.measure_compact_lt_top`, `Complex.IsVanishingHalfPlaneCarlesonMeasure.of_isCompactOperator_carlesonEmbedding`, `Complex.HalfPlaneH2Space.isCompactOperator_carlesonEmbedding_restrict_of_isCompact`, `Complex.IsVanishingHalfPlaneCarlesonMeasure.isCompactOperator_carlesonEmbedding`, `Complex.HalfPlaneH2Space.isCompactOperator_carlesonEmbedding_iff`.
- Concrete witnesses: `Complex.isVanishingHalfPlaneCarlesonMeasure_restrict_of_isCompact`, `Complex.isVanishingHalfPlaneCarlesonMeasure_dirac_of_mem_openRightHalfPlane`, `Complex.HalfPlaneH2Space.isCompactOperator_carlesonEmbedding_dirac`, `Complex.exists_isVanishingHalfPlaneCarlesonMeasure`, `Complex.not_isVanishingHalfPlaneCarlesonMeasure_imagAxisMeasure`, `Complex.HalfPlaneH2Space.not_isCompactOperator_carlesonEmbedding_imagAxisMeasure`, `Complex.exists_isHalfPlaneCarlesonMeasure_and_not_isVanishingHalfPlaneCarlesonMeasure`.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and analytical estimates for vanishing half-plane Carleson measures and compact Carleson embeddings. (27 declarations; Power 1980; Carleson 1962; Jacob, Partington & Pott 2012)

**Sources**: [Garnett 2007](https://doi.org/10.1007/0-387-49763-3), *Bounded Analytic Functions*; [Zhu 2007](https://doi.org/10.1090/surv/138), *Operator Theory in Function Spaces*; [Power 1980](https://doi.org/10.1112/blms/12.3.207), *Vanishing Carleson Measures*; [Carleson 1962](https://doi.org/10.2307/1970375), *Interpolations by Bounded Analytic Functions and the Corona Problem*; [Jacob, Partington & Pott 2012](https://doi.org/10.1016/j.jfa.2012.11.016), *On Laplace–Carleson embedding theorems*


### Intrinsic Vertical-`L²` Characterization of the Right Half-Plane Hardy Space

`PaperLib.Analysis.Complex.HalfPlaneCarleson.VerticalHardy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Complex/HalfPlaneCarleson/VerticalHardy.lean) · 14 public theorems · 1 definitions · 649 lines

Develops the intrinsic vertical-`L²` Paley–Wiener characterization `HasHalfPlaneVerticalL2Bound` and `exists_memLp_halfPlaneLaplace_of_vertical_bound` on `Complex.openRightHalfPlane`, closure under addition, scalar multiplication, and bounded holomorphic multipliers, and almost-everywhere boundary identification on `Complex.imagAxisMeasure`.

**Main declarations**

- Boundary and `L²(imagAxisMeasure)` bridge: `Complex.ae_imagAxisMeasure_iff`, `Complex.isInHalfPlaneHardy_ae_eq_of_eqOn`, `Complex.memLp_of_isInHalfPlaneHardy`.
- Vertical-`L²` characterization & multipliers: `Complex.HasHalfPlaneVerticalL2Bound`, `Complex.hasHalfPlaneVerticalL2Bound_def`, `Complex.hasHalfPlaneVerticalL2Bound_iff`, `Complex.hasHalfPlaneVerticalL2Bound_zero`, `Complex.HasHalfPlaneVerticalL2Bound.congr`, `Complex.HasHalfPlaneVerticalL2Bound.mul_of_norm_le`, `Complex.HasHalfPlaneVerticalL2Bound.smul`, `Complex.HasHalfPlaneVerticalL2Bound.neg`, `Complex.HasHalfPlaneVerticalL2Bound.add`, `Complex.HasHalfPlaneVerticalL2Bound.sub`, `Complex.IsInHalfPlaneHardy.hasHalfPlaneVerticalL2Bound`, `Complex.exists_memLp_halfPlaneLaplace_of_vertical_bound`.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and analytical estimates for intrinsic vertical L2 line bounds characterizing right half-plane Hardy functions. (14 declarations; Jacob, Partington & Pott 2012; Carmichael & Hayashi 1980; Carleson 1958)

**Sources**: [Garnett 2007](https://doi.org/10.1007/0-387-49763-3), *Bounded Analytic Functions*; [Koosis 1988](https://doi.org/10.1017/cbo9780511566196), *The Logarithmic Integral I*; [Jacob, Partington & Pott 2012](https://doi.org/10.1016/j.jfa.2012.11.016), *On Laplace–Carleson embedding theorems*; [Carmichael & Hayashi 1980](https://doi.org/10.2140/pjm.1980.90.51), *Analytic functions in tubes which are representable by Fourier-Laplace integrals*; [Carleson 1958](https://doi.org/10.2307/2372840), *An Interpolation Problem for Bounded Analytic Functions*


### Cayley Transform, Poisson Kernel, and Logarithmic Variational Bounds on Right Half-Planes

`PaperLib.Analysis.Complex.HalfPlaneHardy.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Complex/HalfPlaneHardy/Basic.lean) · 62 public theorems · 5 definitions · 1,399 lines

This module develops the analytic and measure-theoretic foundation for Hardy analysis on open right half-planes `{s : ℂ | σ₀ < s.re}`:

1. **Generalized right-half-plane Cayley transform & Poisson kernel**: `Complex.rightHalfPlaneCayley`, `Complex.rightHalfPlaneCayleyInv`, and `Real.poissonKernelRight`, together with the biholomorphic correspondence between `Metric.ball 0 1` and `{s : ℂ | σ₀ < s.re}`, boundary parametrization `θ ↦ -D * Real.tan (θ / 2)`, change-of-variables between normalized circle measure and `poissonKernelRight D`, and short-interval lower bounds.
2. **Stepwise Poisson--`L²` discretization via the hyperbolic tangent series**: `Complex.integrable_norm_sq_mul_poissonKernelRight_and_integral_le` (proved via `TauCeti.hasSum_pi_div_two_mul_tanh`), its `β = 1` specialization, and explicit numerical bounds `0.13 < (1 / 2) * Real.log (Real.tanh Real.pi + Real.pi⁻¹) < 0.14`.
3. **Guarded negative logarithm, concave half-log envelope, and dual variational inequality**: `Real.negLog`, `Real.halfPosLogEnvelope`, concavity and probability-measure Jensen inequality for `Real.posLog ‖F ω‖`, and the general & specialized dual variational bounds linking `∫ ω, Real.posLog (w ω) ∂μ`, `∫ ω, (w ω) ^ 2 ∂μ`, and `∫ ω, Real.log (w ω) ∂μ`.

**Main declarations**

- `Complex.rightHalfPlaneCayley`, `Complex.rightHalfPlaneCayleyInv`, `Real.poissonKernelRight`, `Real.integral_poissonKernelRight`, `Real.integral_Ioo_neg_pi_pi_comp_tan`, `Real.intervalIntegral_le_poissonKernelRight`: Cayley transform and Poisson kernel calculus.
- `Complex.integrable_norm_sq_mul_poissonKernelRight_and_integral_le`, `Complex.integral_norm_sq_mul_poissonKernelRight_le_unit`, `Real.half_log_tanh_pi_add_pi_inv_gt`, `Real.half_log_tanh_pi_add_pi_inv_lt`: stepwise Poisson--`L²` discretization and numerical bounds.
- `Real.negLog`, `Real.halfPosLogEnvelope`, `Real.concaveOn_halfPosLogEnvelope`, `Real.integral_posLog_norm_le_halfPosLogEnvelope`, `Real.integral_posLog_le_dual_variational`, `Real.integral_posLog_le_half_log_add_one_twelfth`: guarded negative logarithm, concave majorant, and dual variational inequalities.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and analytical estimates for right half-plane Cayley conformal equivalence, Poisson kernel, and logarithmic bounds. (62 declarations; Carleson 1958; Doob 1932; Royden 1962)

**Sources**: [Garnett 2007](https://doi.org/10.1007/0-387-49763-3), *Bounded Analytic Functions*; [Koosis 1988](https://doi.org/10.1017/cbo9780511566196), *The Logarithmic Integral I*; [Conway 1978](https://doi.org/10.1007/978-1-4612-6313-5), *Functions of One Complex Variable I*; [Carleson 1958](https://doi.org/10.2307/2372840), *An Interpolation Problem for Bounded Analytic Functions*; [Doob 1932](https://doi.org/10.1090/s0002-9947-1932-1501633-3), *The Boundary Values of Analytic Functions*; [Royden 1962](https://doi.org/10.1007/bf01195147), *The boundary values of analytic and harmonic functions*


### Vector-Valued Upper-Half-Plane Hardy Spaces, Fourier–Laplace Transform, and Cauchy Transform

`PaperLib.Analysis.Complex.HalfPlaneHardy.BochnerHardy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Complex/HalfPlaneHardy/BochnerHardy.lean) · 61 public theorems · 5 definitions · 1,445 lines

This module develops the vector-valued upper-half-plane Hardy spaces $H^p_+(\mathbb{H}_+; E)$ on $\mathbb{H}_+ = \{z \in \mathbb{C} : 0 < \mathrm{Im}\, z\}$, the upper-half-plane Fourier–Laplace transform, and the vector-valued Cauchy transform over complex normed spaces:

1. **Vector-valued upper-half-plane Hardy space (`Complex.uhpHardyENorm`, `Complex.uhpHardyNorm`, `Complex.MemUHPHardy`)**: horizontal-slice $L^p(\mathbb{R}; E)$ supremum seminorms, holomorphicity and analyticity on $\mathbb{H}_+$, vector-space closure for $1 \le p \le \infty$, functoriality under continuous linear maps, and finite-dimensional coordinate/functional characterizations with explicit norm equivalence.
2. **Upper-half-plane Fourier–Laplace transform (`Complex.uhpFourierLaplace`)**: exact scalar Laplace kernel evaluation on $(0, \infty)$, vertical-decay and holomorphicity estimates for essentially bounded positive-half-line profiles, and $L^1(0, \infty)$ boundary continuity.
3. **Vector-valued Cauchy transform (`Complex.uhpCauchyTransform`)**: holomorphicity on $\mathbb{H}_+$, Riemann–Lebesgue decay of Fourier integral kernels, Fubini Laplace-to-Cauchy identity, $L^1 \cap L^{p_0}$ exponent interpolation, and M. Riesz Hardy-space placement in $H^p_+(\mathbb{H}_+; E)$ for all $1 < p \le p_0 < \infty$ when $E$ is finite-dimensional.
4. **Benchmark witnesses**: $(z + i)^{-1} \in H^p_+(\mathbb{H}_+; \mathbb{C})$ for $1 < p \le \infty$, $(z + i)^{-1} \notin H^1_+(\mathbb{H}_+; \mathbb{C})$, $(z + i)^{-2} \in H^1_+(\mathbb{H}_+; \mathbb{C})$, and $(z - i)^{-1} \notin H^p_+(\mathbb{H}_+; \mathbb{C})$ for all $p$.

**Main declarations**

- `Complex.uhpHardyENorm`, `Complex.uhpHardyNorm`, `Complex.MemUHPHardy`: vector-valued upper-half-plane Hardy norm and membership predicate with algebraic and coordinate API.
- `Complex.uhpFourierLaplace`, `Complex.integral_Ioi_exp_I_mul_sub`, `Complex.differentiableOn_uhpFourierLaplace_of_ae_norm_le`, `Complex.tendsto_uhpFourierLaplace_boundary`: upper-half-plane Fourier–Laplace transform API.
- `Complex.uhpCauchyTransform`, `Complex.uhpFourierLaplace_eq_uhpCauchyTransform`, `Complex.memUHPHardy_uhpCauchyTransform`, `Complex.exists_uhpHardyNorm_uhpCauchyTransform_le`: vector-valued Cauchy transform, Laplace–Cauchy Fubini identity, and $H^p_+$ placement.
- `Complex.memUHPHardy_inv_add_I`, `Complex.not_memUHPHardy_one_inv_add_I`, `Complex.memUHPHardy_one_inv_add_I_sq`, `Complex.not_memUHPHardy_inv_sub_I`: benchmark witnesses.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and analytical estimates for Banach-space-valued upper half-plane Hardy spaces and vector-valued Fourier-Laplace transforms. (61 declarations; Jacob, Partington & Pott 2012; Carmichael & Hayashi 1980; Nazarov, Treil & Volberg 1997)

**Sources**: [Hytönen, van Neerven, Veraar & Weis 2016](https://doi.org/10.1007/978-3-319-48520-1), *Analysis in Banach Spaces*; [Garnett 2007](https://doi.org/10.1007/0-387-49763-3), *Bounded Analytic Functions*; [Taylor 2010](https://doi.org/10.1007/978-1-4419-7055-8), *Partial Differential Equations I*; [Jacob, Partington & Pott 2012](https://doi.org/10.1016/j.jfa.2012.11.016), *On Laplace–Carleson embedding theorems*; [Carmichael & Hayashi 1980](https://doi.org/10.2140/pjm.1980.90.51), *Analytic functions in tubes which are representable by Fourier-Laplace integrals*; [Nazarov, Treil & Volberg 1997](https://doi.org/10.1016/s0764-4442(97)85621-2), *Counterexample to the infinite dimensional carleson embedding theorem*


### Upper-Half-Plane Hardy Space Boundary Traces, Cauchy Representations, and Kramers–Kronig Relations

`PaperLib.Analysis.Complex.HalfPlaneHardy.BoundaryValues` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Complex/HalfPlaneHardy/BoundaryValues.lean) · 15 public theorems · 1 definitions · 1,339 lines

This module establishes the boundary-value theory for vector-valued upper-half-plane Hardy spaces $H^p_+(\mathbb{H}_+; E)$ ($1 < p < \infty$) over complex Banach and finite-dimensional spaces, using only standard Lean axioms:

1. **Vertical boundary trace (`Complex.uhpBoundaryTrace`)**: vertical limit $\lim_{y \to 0^+} F(\omega + i y)$ with definitional unfolding, uniqueness from convergence, agreement with closed-half-plane boundary values under continuity, upper-half-plane congruence, and commutation with continuous $\mathbb{C}$-linear maps.
2. **Uniform half-plane bounds (`Complex.exists_norm_le_of_memUHPHardy`)**: every $F \in H^p_+(\mathbb{H}_+; E)$ ($1 < p < \infty$) is uniformly bounded on every shifted half-plane $\{\mathrm{Im}\, w \ge y\}$ ($y > 0$), proved via the 2D mean-value property on discs, polar coordinates, and Tonelli/Hölder slice estimates.
3. **Shifted Cauchy representation and lower-half-plane orthogonality (`Complex.uhp_cauchy_and_orthogonal_shift_of_memUHPHardy`)**: for every $y > 0$ and $z \in \mathbb{H}_+$, the shifted slice $t \mapsto F(t + i y)$ reproduces $F(z + i y)$ by the Cauchy integral and annihilates $(t - \overline{z})^{-1}$, proved via damped rectangular Cauchy–Goursat integration and dominated convergence.
4. **Scalar weak-$*$ boundary extraction (`Complex.exists_memLp_cauchy_orthogonal_of_memUHPHardy_scalar`)**: Banach–Alaoglu compactness in the weak-$*$ dual of $L^q(\mathbb{R}; \mathbb{C})$ paired with the $L^p$–$L^q$ Riesz isometry yields an $L^p(\mathbb{R}; \mathbb{C})$ boundary function with norm bounded by $\|F\|_{H^p_+}$ satisfying both the Cauchy integral representation and lower-half-plane orthogonality.
5. **Finite-dimensional Hardy boundary traces and Kramers–Kronig relations (`Complex.uhpBoundaryTrace_memLp_cauchy_orthogonal_of_memUHPHardy`, `Complex.memUHPHardy_kramersKronig_involution`, `Complex.memUHPHardy_kramersKronig_scalar`)**: coordinate recombination and the Cauchy-orthogonal Plemelj theorem identify the $L^p$ boundary representative a.e. with `Complex.uhpBoundaryTrace F`, yielding a.e. vertical convergence, standard and once-subtracted involution-split Kramers–Kronig relations, and scalar dispersion relations.
6. **Inverse-decay $H^2_+$ criterion (`Complex.memUHPHardy_two_of_continuousOn_closedUHP_inv_decay`)**: any function continuous on $\{\mathrm{Im}\, w \ge 0\}$, holomorphic on $\mathbb{H}_+$, and decaying as $O(\|w\|^{-1})$ belongs to $H^2_+(\mathbb{H}_+; E)$ with pointwise boundary trace equal to $F|_{\mathbb{R}}$.

**Main declarations**

- `Complex.uhpBoundaryTrace`, `Complex.uhpBoundaryTrace_def`, `Complex.uhpBoundaryTrace_apply`, `Complex.uhpBoundaryTrace_eq_of_tendsto`, `Complex.uhpBoundaryTrace_of_continuousWithinAt`, `Complex.uhpBoundaryTrace_congr_uhp`, `Complex.uhpBoundaryTrace_comp_continuousAt`, `Complex.uhpBoundaryTrace_comp_continuousLinearMap`: vertical boundary trace and its basic API.
- `Complex.enorm_le_of_memUHPHardy`, `Complex.exists_norm_le_of_memUHPHardy`: quantitative and uniform norm bounds on $\{\mathrm{Im}\, w \ge y\}$.
- `Complex.uhp_cauchy_and_orthogonal_shift_of_memUHPHardy`: shifted Cauchy formula and lower-half-plane orthogonality for $F \in H^p_+(\mathbb{H}_+; E)$.
- `Complex.exists_memLp_cauchy_orthogonal_of_memUHPHardy_scalar`: weak-$*$ boundary extraction for scalar $H^p_+(\mathbb{H}_+; \mathbb{C})$.
- `Complex.uhpBoundaryTrace_memLp_cauchy_orthogonal_of_memUHPHardy`: $L^p$ boundary trace, a.e. vertical convergence, Cauchy representation, and orthogonality in finite dimensions.
- `Complex.memUHPHardy_kramersKronig_involution`, `Complex.memUHPHardy_kramersKronig_scalar`: vector-valued involution-split and scalar Kramers–Kronig dispersion relations on $H^p_+$.
- `Complex.memUHPHardy_two_of_continuousOn_closedUHP_inv_decay`: sufficient $O(\|w\|^{-1})$ criterion for membership in $H^2_+(\mathbb{H}_+; E)$.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and analytical estimates for upper half-plane Hardy boundary traces, Cauchy projections, and L2 boundary orthogonality. (13 declarations; Doob 1932; Royden 1962)

**Sources**: [Garnett 2007](https://doi.org/10.1007/0-387-49763-3), *Bounded Analytic Functions*; [Koosis 1988](https://doi.org/10.1017/cbo9780511566196), *The Logarithmic Integral I*; [Hytönen, van Neerven, Veraar & Weis 2016](https://doi.org/10.1007/978-3-319-48520-1), *Analysis in Banach Spaces*; [Doob 1932](https://doi.org/10.1090/s0002-9947-1932-1501633-3), *The Boundary Values of Analytic Functions*; [Royden 1962](https://doi.org/10.1007/bf01195147), *The boundary values of analytic and harmonic functions*


### Cartwright–Levinson Logarithmic Integrability Theorem

`PaperLib.Analysis.Complex.HalfPlaneHardy.CartwrightLevinson` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Complex/HalfPlaneHardy/CartwrightLevinson.lean) · 9 public theorems · 0 definitions · 479 lines

Establishes the Cartwright–Levinson theorem (after Koosis, *The Logarithmic Integral I*, Section III.G) for univariate entire functions of exponential type (`Complex.IsExponentialType1`) that are bounded on the real axis:

1. **Phragmén–Lindelöf half-plane bound & Hardy transfer (`Complex.IsExponentialType1.isRightHalfPlaneHardy_exp_rotate`)**: if `g` has exponential type `≤ a` and `‖g x‖ ≤ M` on `ℝ`, then `z ↦ g z * exp (I * a * z)` is bounded by `max M C` on the closed upper half-plane (via `PhragmenLindelof.quadrant_I` and `quadrant_II`), so `s ↦ g (I * s) * exp (-a * s)` lies in `Complex.IsRightHalfPlaneHardy` at abscissa `0`.
2. **Cartwright–Levinson logarithmic integrability (`Complex.IsExponentialType1.integrable_log_norm_div_one_add_sq`)**: if `g` is entire of exponential type, bounded on `ℝ`, and not identically zero, then `g` is nonzero almost everywhere on `ℝ` and `(y ↦ Real.log ‖g y‖ / (1 + y ^ 2))` (as well as its `posLog` and `negLog` parts) is integrable on `ℝ`.
3. **Gaussian-decay uniqueness (`Complex.IsExponentialType1.eq_zero_of_le_exp_neg_sq`)**: any entire function of exponential type bounded by `C * Real.exp (-y ^ 2)` on `ℝ` vanishes identically.
4. **Sharpness and base-case witnesses**: `z ↦ Complex.exp (I * z)` realizes the hypothesis, while `z ↦ Complex.exp (-z ^ 2)` shows that the exponential-type hypothesis cannot be dropped.

**Main declarations**

- `Complex.IsExponentialType1.norm_mul_exp_I_le_on_upperHalfPlane`: uniform upper-half-plane Phragmén–Lindelöf bound.
- `Complex.IsExponentialType1.isRightHalfPlaneHardy_exp_rotate`: membership in `Complex.IsRightHalfPlaneHardy`.
- `Complex.IsExponentialType1.ae_ne_zero_of_bounded_real`: almost-everywhere real nonvanishing.
- `Complex.IsExponentialType1.integrable_log_norm_div_one_add_sq`, `Complex.IsExponentialType1.integrable_posLog_norm_div_one_add_sq`, `Complex.IsExponentialType1.integrable_negLog_norm_div_one_add_sq`: Cartwright–Levinson logarithmic integrability.
- `Complex.IsExponentialType1.eq_zero_of_le_exp_neg_sq`: vanishing under Gaussian decay on `ℝ`.
- `Complex.exp_I_mul_isExponentialType1_witness`, `Complex.not_isExponentialType1_exp_neg_sq`: base-case and sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and analytical estimates for Cartwright-Levinson logarithmic integrability on the real axis for exponential-type functions. (9 declarations; Rademacher 1959; Ahlfors & Heins 1949)

**Sources**: [Levinson 1940](https://doi.org/10.1090/coll/026), *Gap and Density Theorems*; [Koosis 1988](https://doi.org/10.1017/cbo9780511566196), *The Logarithmic Integral I*; [Levin 1964](https://doi.org/10.1090/mmono/005), *Distribution of Zeros of Entire Functions*; [Rademacher 1959](https://doi.org/10.1007/bf01162949), *On the Phragmén-Lindelöf theorem and some applications*; [Ahlfors & Heins 1949](https://doi.org/10.2307/1969459), *Questions of Regularity Connected with the Phragmen-Lindelof Principle*


### Right-Half-Plane Hardy Class and Shifted-Slice Boundedness

`PaperLib.Analysis.Complex.HalfPlaneHardy.HardySpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Complex/HalfPlaneHardy/HardySpace.lean) · 13 public theorems · 1 definitions · 721 lines

This module defines the right-half-plane Hardy class `Complex.IsRightHalfPlaneHardy` on open right half-planes `{s : ℂ | σ₀ < s.re}` and proves its structural closure properties, uniform boundedness on shifted right half-planes, and nontrivial positive/negative witnesses:

1. **Right-half-plane Hardy class (`Complex.IsRightHalfPlaneHardy`)**: pairs `(F, f)` where `F` is analytic on `{s : ℂ | σ₀ < s.re}` and `f : ℝ → ℂ` is its locally `L²`-convergent vertical boundary limit with uniform unit-interval `L²` bounds across `[0, ∞) × ℝ`, together with a.e. boundary congruence (`congr_ae`), vertical translation (`comp_add_mul_I`), and right-abscissa shift (`shift_right`).
2. **Uniform boundedness on shifted half-planes (`exists_norm_le_on_re_ge`)**: mean value property on circles plus polar area integration on disks inside `{s : ℂ | σ₀ < s.re}` gives a uniform supremum bound on every closed shifted half-plane `{s : ℂ | σ₀ + ε ≤ s.re}` (`ε > 0`).
3. **`[Nontrivial]` witnesses**: `Complex.isRightHalfPlaneHardy_exp_neg_sub` (the decaying exponential `s ↦ exp (-(s - σ₀))`) and `Complex.not_isRightHalfPlaneHardy_sub` (the unbounded linear map `s ↦ s - σ₀`).

**Main declarations**

- `Complex.IsRightHalfPlaneHardy`, `Complex.isRightHalfPlaneHardy_def`, `Complex.isRightHalfPlaneHardy_iff`: right-half-plane Hardy class and unfolding API.
- `Complex.IsRightHalfPlaneHardy.congr_ae`, `Complex.IsRightHalfPlaneHardy.comp_add_mul_I`, `Complex.IsRightHalfPlaneHardy.shift_right`: boundary congruence, vertical shift, and right-abscissa shift closure.
- `Complex.IsRightHalfPlaneHardy.exists_norm_le_on_re_ge`: uniform boundedness on every shifted half-plane `{s : ℂ | σ₀ + ε ≤ s.re}` (`ε > 0`).
- `Complex.isRightHalfPlaneHardy_exp_neg_sub`, `Complex.not_isRightHalfPlaneHardy_sub`: `[Nontrivial]` positive and negative witnesses.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and analytical estimates for right half-plane Hardy class and shifted vertical slice boundedness. (13 declarations; Carleson 1958; Carleson 1962; Royden 1962)

**Sources**: [Garnett 2007](https://doi.org/10.1007/0-387-49763-3), *Bounded Analytic Functions*; [Koosis 1988](https://doi.org/10.1017/cbo9780511566196), *The Logarithmic Integral I*; [Carleson 1958](https://doi.org/10.2307/2372840), *An Interpolation Problem for Bounded Analytic Functions*; [Carleson 1962](https://doi.org/10.2307/1970375), *Interpolations by Bounded Analytic Functions and the Corona Problem*; [Royden 1962](https://doi.org/10.1007/bf01195147), *The boundary values of analytic and harmonic functions*


### Dispersion Hilbert Transforms, Poisson Limits, and $L^p$ Kramers–Kronig Relations

`PaperLib.Analysis.Complex.HalfPlaneHardy.KramersKronig` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Complex/HalfPlaneHardy/KramersKronig.lean) · 69 public theorems · 11 definitions · 1,480 lines

This module develops principal-value dispersion Hilbert transforms (standard and once-subtracted), vector-valued Kramers–Kronig dispersion relations under continuous conjugate-linear involutions, pointwise and almost-everywhere Lebesgue-point Poisson and conjugate-Poisson boundary limits, and the Cauchy-orthogonal $L^p$ Plemelj/Kramers–Kronig theorem.

**Main declarations**

- `Complex.uhpDispersionTrunc`, `Complex.HasUHPDispersionPV`, `Complex.uhpDispersionPV`: truncated dispersion Hilbert transform and principal-value limit on $\mathbb{R}$.
- `Complex.uhpSubtractedDispersionTrunc`, `Complex.HasUHPSubtractedDispersionPV`, `Complex.uhpSubtractedDispersionPV`, `Complex.HasUHPDispersionPV.sub_point`, `Complex.hasUHPSubtractedDispersionPV_iff_single_excision`: two-point once-subtracted dispersion transform, algebraic subtraction law, and single-excision equivalence.
- `Complex.involutionRe`, `Complex.involutionIm`, `Complex.HasUHPDispersionPV.kramersKronig_involution`, `Complex.HasUHPDispersionPV.subtracted_kramersKronig_involution`, `Complex.HasUHPDispersionPV.kramersKronig_scalar`, `Complex.HasUHPDispersionPV.subtracted_kramersKronig_scalar`: real/imaginary splitting under a continuous conjugate-linear involution and reciprocal Kramers–Kronig relations.
- `Complex.uhpDispersionDiffKernel`, `Complex.abs_uhpDispersionDiffKernel_le`, `Complex.tendsto_poissonIntegral_and_dispersionDiff_of_tendsto_average`, `Complex.ae_tendsto_poissonIntegral_uhp`, `Complex.ae_tendsto_uhpDispersionTrunc_sub_conjPoisson`, `Complex.cauchy_orthogonal_kramersKronig_of_continuousAt`, `Complex.cauchy_orthogonal_kramersKronig_ae`: Lebesgue-point Poisson and conjugate-Poisson kernel approximations and Cauchy-orthogonal $L^p$ Plemelj/Kramers–Kronig theorems.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and analytical estimates for Kramers-Kronig dispersion Hilbert transforms, subtracted dispersion relations, and Poisson limits. (69 declarations; Hu 1989; Khuri 1957; Royden 1962)

**Sources**: [King 2009](https://doi.org/10.1017/cbo9780511735271), *Hilbert Transforms*; [Muskhelishvili 1977](https://doi.org/10.1007/978-94-009-9994-7), *Singular Integral Equations*; [Garnett 2007](https://doi.org/10.1007/0-387-49763-3), *Bounded Analytic Functions*; [Hu 1989](https://doi.org/10.1119/1.15901), *Kramers–Kronig in two lines*; [Khuri 1957](https://doi.org/10.1103/physrev.107.1148), *Analyticity of the Schrödinger Scattering Amplitude and Nonrelativistic Dispersion Relations*; [Royden 1962](https://doi.org/10.1007/bf01195147), *The boundary values of analytic and harmonic functions*


### Cayley Pullback, Boundary Uniqueness, and Szegő--Jensen Inequality

`PaperLib.Analysis.Complex.HalfPlaneHardy.SzegoJensen` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Complex/HalfPlaneHardy/SzegoJensen.lean) · 5 public theorems · 1 definitions · 1,443 lines

This module transfers right-half-plane Hardy functions (`Complex.IsRightHalfPlaneHardy`) to the unit-disk Hardy space `TauCeti.HardySpace` via the generalized Cayley transform `Complex.rightHalfPlaneCayley`, and deduces half-plane boundary uniqueness, almost-everywhere nonvanishing, and the Szegő--Jensen logarithmic integral inequality:

1. **Cayley pullback (`Complex.IsRightHalfPlaneHardy.exists_hardySpace_pullback`)**: for `(F, f)` in `IsRightHalfPlaneHardy` at abscissa `σ₀` and any `D > 0`, constructs `h : TauCeti.HardySpace` whose disk function satisfies `h.diskFunction z = F (rightHalfPlaneCayley σ₀ D z)` on `Metric.ball 0 1` and whose boundary trace equals `θ ↦ f (-D * Real.tan (θ / 2))` almost everywhere on `(-π, π)`.
2. **Boundary uniqueness and almost-everywhere nonvanishing**: `Complex.IsRightHalfPlaneHardy.ae_ne_zero`, `Complex.IsRightHalfPlaneHardy.eqOn_zero_of_ae_eq_zero_on_pos_measure`, and `Complex.IsRightHalfPlaneHardy.eqOn_zero_of_eq_zero_on_Ioo`.
3. **Szegő--Jensen inequality (`Complex.IsRightHalfPlaneHardy.szego_jensen_inequality`)**: for `D > 0` and `y₀ : ℝ` with `F ((σ₀ + D : ℝ) + y₀ * I) ≠ 0`, the Poisson-weighted functions `log ‖f t‖`, `posLog ‖f t‖`, and `negLog ‖f t‖` are integrable against `Real.poissonKernelRight D (t - y₀)` and satisfy `Real.log ‖F ((σ₀ + D : ℝ) + y₀ * I)‖ ≤ ∫ t, Real.log ‖f t‖ * Real.poissonKernelRight D (t - y₀)`.

**Main declarations**

- `Complex.IsRightHalfPlaneHardy.exists_hardySpace_pullback`: Cayley pullback from `IsRightHalfPlaneHardy` to `TauCeti.HardySpace`.
- `Complex.IsRightHalfPlaneHardy.ae_ne_zero`: almost-everywhere boundary nonvanishing.
- `Complex.IsRightHalfPlaneHardy.eqOn_zero_of_ae_eq_zero_on_pos_measure`, `Complex.IsRightHalfPlaneHardy.eqOn_zero_of_eq_zero_on_Ioo`: half-plane boundary uniqueness on sets of positive measure and nonempty open intervals.
- `Complex.IsRightHalfPlaneHardy.szego_jensen_inequality`: Poisson-weighted Szegő--Jensen logarithmic integral inequality on open right half-planes.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and analytical estimates for Cayley unit-disk pullback, boundary vanishing uniqueness, and the Szegő-Jensen inequality. (5 declarations; Carleson 1958; Doob 1932; Royden 1962)

**Sources**: [Garnett 2007](https://doi.org/10.1007/0-387-49763-3), *Bounded Analytic Functions*; [Koosis 1988](https://doi.org/10.1017/cbo9780511566196), *The Logarithmic Integral I*; [Carleson 1958](https://doi.org/10.2307/2372840), *An Interpolation Problem for Bounded Analytic Functions*; [Doob 1932](https://doi.org/10.1090/s0002-9947-1932-1501633-3), *The Boundary Values of Analytic Functions*; [Royden 1962](https://doi.org/10.1007/bf01195147), *The boundary values of analytic and harmonic functions*


### Shifted Half-Plane Schwarz Reflection and Liouville Rigidity

`PaperLib.Analysis.Complex.HalfPlaneRigidity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Complex/HalfPlaneRigidity.lean) · 51 public theorems · 5 definitions · 1,117 lines

Flags: 2 formalization caveats

This module develops shifted horizontal Schwarz reflection and Liouville-type rigidity theorems on closed upper and lower half-planes `{z : ℂ | y₀ ≤ z.im}` and `{z : ℂ | z.im ≤ y₀}`:

1. **Linear-growth Liouville theorem on `ℂ`**: `Complex.eq_deriv_zero_mul_add_of_norm_le`, `Complex.deriv_eq_deriv_zero_of_norm_le`, `Complex.fderiv_eq_fderiv_zero_of_norm_le`, `Complex.exists_affine_eq_of_norm_le`, and its horizontal-line boundary specialization `Complex.exists_real_affine_eq_of_norm_le_of_im_eq`.
2. **Shifted conjugation and horizontal Schwarz reflection**: `Complex.conjShift`, the horizontal-line reflection extensions `Complex.schwarzReflectionShift` and `Complex.schwarzReflectionShiftLower` (built on `TauCeti.differentiableOn_lineSchwarzReflection_of_symmetric`), and the unit-circle reflection extensions `Complex.circleReflectionShift` and `Complex.circleReflectionShiftLower` (built on `TauCeti.differentiableOn_of_continuousOn_of_differentiableOn_diff_im_eq`).
3. **Half-plane rigidity theorems**:
- Single-function bounded-away-from-zero constant rigidity on upper and lower half-planes (`Complex.exists_const_eq_of_bounded_of_norm_eq_one_on_im_ge`, `Complex.exists_const_eq_of_bounded_of_norm_eq_one_on_im_le`).
- Unit-product bounded half-plane rigidity for `Fintype`-indexed families on upper and lower half-planes (`Complex.exists_prod_eq_one_const_of_bounded_on_im_ge`, `Complex.exists_prod_eq_one_const_of_bounded_on_im_le`).
- Affine half-plane rigidity under linear growth and constant-imaginary-part boundary values on upper and lower half-planes (`Complex.exists_real_affine_eq_of_im_eq_on_im_ge`, `Complex.exists_real_affine_eq_of_im_eq_on_im_le`).
4. **Positive witnesses and sharpness counterexamples**: Positive witnesses for both rigidity theorems, the Blaschke factor `z ↦ (z - I) / (z + I)` and exponential `z ↦ exp (I * z)` showing sharpness of the uniform positive lower bound, and `z ↦ z ^ 2` showing sharpness of the linear-growth hypothesis.

**Main declarations**

- `Complex.eq_deriv_zero_mul_add_of_norm_le`, `Complex.deriv_eq_deriv_zero_of_norm_le`, `Complex.fderiv_eq_fderiv_zero_of_norm_le`, `Complex.exists_affine_eq_of_norm_le`, `Complex.exists_real_affine_eq_of_norm_le_of_im_eq`
- `Complex.conjShift`, `Complex.schwarzReflectionShift`, `Complex.schwarzReflectionShiftLower`, `Complex.circleReflectionShift`, `Complex.circleReflectionShiftLower`
- `Complex.differentiableOn_schwarzReflectionShift_of_symmetric`, `Complex.differentiable_schwarzReflectionShift_of_im_eq`, `Complex.differentiableOn_schwarzReflectionShiftLower_of_symmetric`, `Complex.differentiable_schwarzReflectionShiftLower_of_im_eq`, `Complex.differentiableOn_circleReflectionShift_of_symmetric`, `Complex.differentiable_circleReflectionShift_of_norm_eq_one`, `Complex.differentiableOn_circleReflectionShiftLower_of_symmetric`, `Complex.differentiable_circleReflectionShiftLower_of_norm_eq_one`
- `Complex.exists_const_eq_of_bounded_of_norm_eq_one_on_im_ge`, `Complex.exists_const_eq_of_bounded_of_norm_eq_one_on_im_le`, `Complex.exists_prod_eq_one_const_of_bounded_on_im_ge`, `Complex.exists_prod_eq_one_const_of_bounded_on_im_le`, `Complex.exists_real_affine_eq_of_im_eq_on_im_ge`, `Complex.exists_real_affine_eq_of_im_eq_on_im_le`
- `Complex.unitProduct_halfPlaneRigidity_witness`, `Complex.affine_halfPlaneRigidity_witness`, `Complex.blaschkeFactor_not_const_witness`, `Complex.exp_I_mul_not_const_witness`, `Complex.sq_not_real_affine_witness`

**Literature-linked results**

- *theorem, close match* — Analytic continuation across horizontal symmetry lines and affine/Blaschke rigidity theorems for bounded-growth half-plane maps. (51 declarations; Contreras & Díaz-Madrigal 2005; Sarason 1988)

**Sources**: [Conway 1973](https://doi.org/10.1007/978-1-4615-9972-2), *Functions of One Complex Variable*; [Burckel 1979](https://doi.org/10.1007/978-3-0348-9374-9), *An Introduction to Classical Complex Analysis*; [Contreras & Díaz-Madrigal 2005](https://doi.org/10.2140/pjm.2005.222.253), *Analytic flows on the unit disk: angular derivatives and boundary fixed points*; [Sarason 1988](https://doi.org/10.1080/17476938808814282), *Angular derivatives via hilbert space*


### Upper Half-Plane Bloch Space $B_\infty(\Pi_+)$ and Boundary Rigidity

`PaperLib.Analysis.Complex.HalfPlaneSpace.Bloch` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Complex/HalfPlaneSpace/Bloch.lean) · 91 public theorems · 12 definitions · 1,001 lines

Develops the functional-analytic framework for the upper half-plane Bloch space $B_\infty(\Pi_+)$ on $\Pi_+ = \{z \in \mathbb{C} : 0 < \mathrm{Im}\, z\}$ (`UpperHalfPlane.upperHalfPlaneSet`), bridging `Complex.IsBlochUHP` to the extended Bloch seminorm/norm, constructing the complex Banach space `Complex.HalfPlaneBlochSpace` with norm $\|f\|_{B_\infty(\Pi_+)} = |f(i)| + B(f)$, embedding $H^\infty(\Pi_+) \hookrightarrow B_\infty(\Pi_+)$ with constant $3$, establishing concrete witnesses including $z \mapsto \exp(i z)$, and proving boundary-vanishing Schwarz reflection rigidity on $\Pi_+$.

**Main declarations**

- `Complex.halfPlaneBlochESeminorm`, `Complex.halfPlaneBlochENorm`, `Complex.halfPlaneBlochESeminorm_lt_top_iff_isBlochUHP`: extended Bloch seminorm/norm and equivalence with `Complex.IsBlochUHP`.
- `Complex.HalfPlaneBlochSpace`, `Complex.HalfPlaneBlochSpace.mkOfDifferentiableOn`, `Complex.HalfPlaneBlochSpace.seminorm`, `Complex.HalfPlaneBlochSpace.norm_def`, `Complex.HalfPlaneBlochSpace.coe_norm_eq_halfPlaneBlochENorm`: Banach space $B_\infty(\Pi_+)$ normalized to `0` outside $\Pi_+$.
- `Complex.HalfPlaneBlochSpace.instNormedAddCommGroup`, `Complex.HalfPlaneBlochSpace.instNormedSpaceComplex`, `Complex.HalfPlaneBlochSpace.instNormedSpaceReal`, `Complex.HalfPlaneBlochSpace.instCompleteSpace`, `Complex.HalfPlaneBlochSpace.instNontrivial`: Banach space and nontriviality instances.
- `Complex.HalfPlaneBlochSpace.norm_sub_I_le`, `Complex.HalfPlaneBlochSpace.norm_apply_le`, `Complex.HalfPlaneBlochSpace.norm_apply_le_of_mem_compact`, `Complex.HalfPlaneBlochSpace.evalCLM`, `Complex.HalfPlaneBlochSpace.derivEvalCLM`: pointwise/compact-set uniform bounds and continuous evaluation functionals.
- `Complex.IsBoundedHolomorphicOn.isBlochUHP`, `Complex.HalfPlaneBlochSpace.ofBoundedHolomorphic`, `Complex.HalfPlaneBlochSpace.norm_ofBoundedHolomorphic_le`: embedding $H^\infty(\Pi_+) \hookrightarrow B_\infty(\Pi_+)$.
- `Complex.HalfPlaneBlochSpace.const`, `Complex.isBoundedHolomorphicOn_exp_I_mul`, `Complex.HalfPlaneBlochSpace.expIMul`: positive and non-constant concrete witnesses.
- `Complex.eqOn_zero_of_tendsto_nhdsWithin_uhp_real`, `Complex.eqOn_zero_of_norm_le_mul_sqrt_im_of_im_lt`, `Complex.eqOn_zero_of_norm_le_mul_sqrt_im`: boundary-vanishing Schwarz reflection rigidity on $\Pi_+$.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and analytical estimates for upper half-plane Bloch seminorm, bounded holomorphic inclusion, and derivative evaluation. (91 declarations; Pommerenke, Clunie & Anderson 1974; Pommerenke 1970; Madigan & Matheson 1995)

**Sources**: [Zhu 2007](https://doi.org/10.1090/surv/138), *Operator Theory in Function Spaces*; [Pommerenke 1992](https://doi.org/10.1007/978-3-662-02770-7), *Boundary Behaviour of Conformal Maps*; [Garnett 2007](https://doi.org/10.1007/0-387-49763-3), *Bounded Analytic Functions*; [Pommerenke, Clunie & Anderson 1974](https://doi.org/10.1515/crll.1974.270.12), *On Bloch functions and normal functions.*; [Pommerenke 1970](https://doi.org/10.1112/jlms/2.part_4.689), *On Bloch Functions*; [Madigan & Matheson 1995](https://doi.org/10.1090/s0002-9947-1995-1273508-x), *Compact composition operators on the Bloch space*


### Upper Half-Plane Hardy Space $H^2(\Pi_+)$

`PaperLib.Analysis.Complex.HalfPlaneSpace.Hardy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Complex/HalfPlaneSpace/Hardy.lean) · 76 public theorems · 8 definitions · 1,448 lines

This module constructs the canonical Banach space `Complex.HalfPlaneHardyTwoSpace` representing the Hardy space $H^2(\Pi_+)$ of holomorphic functions on the open upper half-plane $\Pi_+ = \{z \in \mathbb{C} : 0 < \mathrm{Im}\, z\}$ (`UpperHalfPlane.upperHalfPlaneSet`) whose horizontal $L^2(\mathbb{R})$ slice norms are uniformly bounded in $y > 0$: $$ \|f\|_{H^2(\Pi_+)}^2 = \sup_{y > 0} \int_{-\infty}^{\infty} |f(x + i y)|^2 \, \mathrm{d}x &lt; \infty. $$

**Main declarations**

- `Complex.halfPlaneHardyTwoENormSq`, `Complex.IsHalfPlaneHardyTwo`: extended squared Hardy norm and membership predicate with algebraic closure and `const_one` non-membership.
- `Complex.HalfPlaneHardyTwoSpace`: Banach space (`FunLike`, `@[ext]`, `mkOfDifferentiableOn`, `NormedAddCommGroup`, `NormedSpace ℂ`, `NormedSpace ℝ`, `CompleteSpace`).
- `Complex.HalfPlaneHardyTwoSpace.norm_apply_le`, `Complex.HalfPlaneHardyTwoSpace.norm_iteratedDeriv_le`, `Complex.HalfPlaneHardyTwoSpace.exists_uniform_deriv_bound_le_two`, `Complex.HalfPlaneHardyTwoSpace.norm_deriv_le`, `Complex.HalfPlaneHardyTwoSpace.norm_deriv_deriv_le`: pointwise and higher-derivative Cauchy/harmonic growth bounds of order $O((\mathrm{Im}\, z)^{-(n + 1/2)})$.
- `Complex.HalfPlaneHardyTwoSpace.exists_norm_lt_of_abs_re_gt`, `Complex.HalfPlaneHardyTwoSpace.tendsto_cobounded_strip`: uniform horizontal-strip decay $\|f(z)\| \to 0$ as $|\mathrm{Re}\, z| \to \infty$ within $\{z \in \Pi_+ : a \le \mathrm{Im}\, z \le b\}$.
- `Complex.integral_inv_add_sq_sq`, `Complex.halfPlaneTestKernel`, `Complex.halfPlaneTestFun`, `Complex.norm_halfPlaneTestFun_sq`, `Complex.norm_halfPlaneTestFun`, `Complex.halfPlaneTestFun_self_norm`, `Complex.deriv_halfPlaneTestFun_self_norm`, `Complex.tendstoLocallyUniformlyOn_halfPlaneTestFun_zero_of_im`, `Complex.tendstoLocallyUniformlyOn_halfPlaneTestFun_zero_of_norm`, `Complex.halfPlaneShiftFun`, `Complex.norm_halfPlaneShiftFun`, `Complex.tendstoLocallyUniformlyOn_halfPlaneShiftFun_zero`: explicit test functions, exact norm/evaluation identities, and locally uniform vanishing witnesses.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and analytical estimates for upper half-plane H2(Pi+) Hilbert space norm and vertical-slice L2 estimates. (76 declarations; Carleson 1962; Jacob, Partington & Pott 2012; Duren, Gallardo-Gutiérrez & Montes-Rodríguez 2007)

**Sources**: [Garnett 2007](https://doi.org/10.1007/0-387-49763-3), *Bounded Analytic Functions*; [Koosis 1988](https://doi.org/10.1017/cbo9780511566196), *The Logarithmic Integral I*; [Zhu 2007](https://doi.org/10.1090/surv/138), *Operator Theory in Function Spaces*; [Carleson 1962](https://doi.org/10.2307/1970375), *Interpolations by Bounded Analytic Functions and the Corona Problem*; [Jacob, Partington & Pott 2012](https://doi.org/10.1016/j.jfa.2012.11.016), *On Laplace–Carleson embedding theorems*; [Duren, Gallardo-Gutiérrez & Montes-Rodríguez 2007](https://doi.org/10.1112/blms/bdm026), *A Paley-Wiener theorem for Bergman spaces with application to invariant subspaces*


### Phragmén–Lindelöf Principle on Vertical Half-Strips

`PaperLib.Analysis.Complex.HalfPlaneSpace.VerticalHalfStrip` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Complex/HalfPlaneSpace/VerticalHalfStrip.lean) · 8 public theorems · 0 definitions · 423 lines

This module extends `PhragmenLindelof` with the Phragmén–Lindelöf maximum principle on upper and lower vertical half-strips `{z : ℂ | a < z.re ∧ z.re < b ∧ d < z.im}` and `{z : ℂ | a < z.re ∧ z.re < b ∧ z.im < d}` for functions valued in any complex normed space `E : Type*`, assuming double-exponential growth of inner exponential rate strictly less than `π / (b - a)` as the imaginary part tends to `+∞` (respectively `-∞`) and uniform norm bounds on the three boundary components (the two vertical rays and the horizontal base segment).

**Main declarations**

- `PhragmenLindelof.vertical_half_strip_upper_of_isBigO`: Phragmén–Lindelöf norm bound on a closed upper vertical half-strip under a `=O` double-exponential growth hypothesis as `z.im → +∞`.
- `PhragmenLindelof.vertical_half_strip_upper`: Phragmén–Lindelöf norm bound on a closed upper vertical half-strip under an explicit pointwise bound `‖f z‖ ≤ A * Real.exp (B * Real.exp (K * |z.im|))` with `K < π / (b - a)`.
- `PhragmenLindelof.eq_zero_on_vertical_half_strip_upper`, `PhragmenLindelof.eqOn_vertical_half_strip_upper`: vanishing and coincidence criteria on a closed upper vertical half-strip.
- `PhragmenLindelof.vertical_half_strip_lower_of_isBigO`, `PhragmenLindelof.vertical_half_strip_lower`, `PhragmenLindelof.eq_zero_on_vertical_half_strip_lower`, `PhragmenLindelof.eqOn_vertical_half_strip_lower`: analogous principles on a closed lower vertical half-strip, deduced by reflection `z ↦ -z`.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and analytical estimates for Phragmén-Lindelöf maximum and vanishing principles on vertical half-strips. (8 declarations; Rademacher 1959; Ahlfors & Heins 1949)

**Sources**: [Conway 1978](https://doi.org/10.1007/978-1-4612-6313-5), *Functions of One Complex Variable I*; [Lang 1999](https://doi.org/10.1007/978-1-4757-3083-8), *Complex Analysis*; [Rademacher 1959](https://doi.org/10.1007/bf01162949), *On the Phragmén-Lindelöf theorem and some applications*; [Ahlfors & Heins 1949](https://doi.org/10.2307/1969459), *Questions of Regularity Connected with the Phragmen-Lindelof Principle*


### Volterra-Type Integral Operators $J_g$ and $I_g$ from $H^2(\Pi_+)$ to $B_\infty(\Pi_+)$

`PaperLib.Analysis.Complex.HalfPlaneSpace.Volterra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Complex/HalfPlaneSpace/Volterra.lean) · 95 public theorems · 10 definitions · 1,444 lines

Develops `Complex.uhpVolterraJ` ($J_g$), `Complex.uhpVolterraI` ($I_g$), and `Complex.uhpMult` ($M_g$) on $\Pi_+ = \{z \in \mathbb{C} : 0 < \mathrm{Im}\, z\}$ (`UpperHalfPlane.upperHalfPlaneSet`), holomorphy and integration by parts $J_g f + I_g f = M_g f - f(z_0) g(z_0)$, the Montel sequential compactness criterion, sharp boundedness and compactness criteria, and explicit examples `exp (I * z)` and `(z + I)⁻¹`.

**Main declarations**

- `Complex.uhpVolterraJ`, `Complex.uhpVolterraI`, `Complex.uhpMult`, `Complex.hasDerivAt_uhpSegmentIntegral`, `Complex.hasDerivAt_uhpVolterraJ`, `Complex.hasDerivAt_uhpVolterraI`, `Complex.uhpVolterraJ_add_uhpVolterraI`.
- `Complex.IsBoundedHardyToBloch`, `Complex.IsCompactHardyToBloch`, `Complex.isBoundedHardyToBloch_iff_exists_clm`, `Complex.isCompactOperator_iff_tendsto_zero_of_weak_continuous`, `Complex.isCompactHardyToBloch_uhpVolterraJ_iff_tendsto_zero`, `Complex.isCompactHardyToBloch_uhpVolterraI_iff_tendsto_zero`.
- `Complex.uhpVolterraJWeightNorm`, `Complex.uhpVolterraIWeightNorm`, `Complex.isBoundedHardyToBloch_uhpVolterraJ_iff`, `Complex.uhpVolterraJ_opNorm_bounds`, `Complex.isBoundedHardyToBloch_uhpVolterraI_tfae`, `Complex.uhpVolterraJSmallImSup`, `Complex.uhpVolterraJLargeNormSup`, `Complex.uhpVolterraISmallImSup`, `Complex.isCompactHardyToBloch_uhpVolterraJ_iff`, `Complex.isCompactHardyToBloch_uhpVolterraI_tfae`, `Complex.not_isCompactHardyToBloch_uhpVolterraJ_exp_I_mul`, `Complex.isCompactHardyToBloch_uhpVolterraJ_inv_add_I`.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and analytical estimates for Volterra-type integral operators J_g and I_g between upper half-plane Hardy and Bloch spaces. (95 declarations; Miihkinen, Pau, Perälä & Wang 2020; Hu 2002; Stević 2008)

**Sources**: [Zhu 2007](https://doi.org/10.1090/surv/138), *Operator Theory in Function Spaces*; [Hedenmalm, Korenblum & Zhu 2000](https://doi.org/10.1007/978-1-4612-0497-8), *Theory of Bergman Spaces*; [Duren & Schuster 2004](https://doi.org/10.1090/surv/100), *Bergman Spaces*; [Miihkinen, Pau, Perälä & Wang 2020](https://doi.org/10.1016/j.jfa.2020.108564), *Volterra type integration operators from Bergman spaces to Hardy spaces*; [Hu 2002](https://doi.org/10.1090/s0002-9939-02-06777-1), *Extended Cesàro operators on mixed norm spaces*; [Stević 2008](https://doi.org/10.1016/j.bulsci.2008.10.005), *On an integral operator between Bloch-type spaces on the unit ball*


### Weighted Bergman Spaces $\mathcal{A}^2_{\alpha}(\mathbb{C}_+)$ on the Right Half-Plane

`PaperLib.Analysis.Complex.HalfPlaneSpace.WeightedBergman` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Complex/HalfPlaneSpace/WeightedBergman.lean) · 45 public theorems · 8 definitions · 1,156 lines

This module constructs the weighted Bergman Hilbert space $\mathcal{A}^2_{\alpha}(\mathbb{C}_+)$ for $\alpha > -1$ on the open right half-plane $\mathbb{C}_+ = \{z \in \mathbb{C} : 0 < \mathrm{Re}\, z\}$ (`Complex.openRightHalfPlane`), consisting of holomorphic functions $f : \mathbb{C}_+ \to \mathbb{C}$ satisfying $$ \|f\|_{\mathcal{A}^2_{\alpha}(\mathbb{C}_+)}^2 = \frac{1}{\pi} \int_{-\infty}^{\infty} \int_{0}^{\infty} |f(x + i y)|^2 x^{\alpha} \, \mathrm{d}x \, \mathrm{d}y &lt; \infty. $$

**Main declarations**

- `Complex.weightedHalfPlaneAreaMeasure`: the weighted area measure $\pi^{-1} (\mathrm{Re}\, z)^{\alpha} \, \mathrm{d}A(z)$ on `openRightHalfPlane`.
- `Complex.HalfPlaneWeightedBergmanSpace`: the Hilbert space $\mathcal{A}^2_{\alpha}(\mathbb{C}_+)$ with `FunLike`, `AddCommGroup`, `Module ℂ`, `InnerProductSpace ℂ`, `CompleteSpace`, and the isometric embedding `toLp`.
- `Complex.HalfPlaneWeightedBergmanSpace.norm_apply_sq_le` and `Complex.HalfPlaneWeightedBergmanSpace.integrable_and_integral_norm_sq_vertical_slice_le`: area mean-value pointwise and vertical-line $L^2$ bounds.
- `Complex.HalfPlaneWeightedBergmanSpace.IsCompositionOp`, `Complex.HalfPlaneWeightedBergmanSpace.HasBoundedCompOp`, `Complex.HalfPlaneWeightedBergmanSpace.compOp`: bounded composition operators on $\mathcal{A}^2_{\alpha}(\mathbb{C}_+)$.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and analytical estimates for weighted half-plane Bergman spaces A^2_alpha and bounded composition operators. (45 declarations; Elliott & Wynn 2011; Hu 2004; Duren, Gallardo-Gutiérrez & Montes-Rodríguez 2007)

**Sources**: [Hedenmalm, Korenblum & Zhu 2000](https://doi.org/10.1007/978-1-4612-0497-8), *Theory of Bergman Spaces*; [Duren & Schuster 2004](https://doi.org/10.1090/surv/100), *Bergman Spaces*; [Zhu 2007](https://doi.org/10.1090/surv/138), *Operator Theory in Function Spaces*; [Elliott & Wynn 2011](https://doi.org/10.1017/s0013091509001412), *Composition operators on weighted Bergman spaces of a half-plane*; [Hu 2004](https://doi.org/10.1016/j.jmaa.2004.01.045), *Extended Cesàro operators on Bergman spaces*; [Duren, Gallardo-Gutiérrez & Montes-Rodríguez 2007](https://doi.org/10.1112/blms/bdm026), *A Paley-Wiener theorem for Bergman spaces with application to invariant subspaces*


### Paley–Wiener Representation and Reproducing Kernels for Weighted Bergman Spaces

`PaperLib.Analysis.Complex.HalfPlaneSpace.WeightedBergmanLaplace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Complex/HalfPlaneSpace/WeightedBergmanLaplace.lean) · 21 public theorems · 9 definitions · 1,305 lines

This module establishes the Paley–Wiener isometric equivalence between the weighted $L^2$ space $L^2((0, \infty), \mu_{\alpha})$ and the right half-plane weighted Bergman space $\mathcal{A}^2_{\alpha}(\mathbb{C}_+)$ for $\alpha > -1$, together with explicit reproducing kernels and the log-coordinate unitary equivalence with $L^2(\mathbb{R})$.

**Main declarations**

- `Complex.bergmanLaplaceMeasure`: the weighted measure $\mathrm{d}\mu_{\alpha}(t) = \Gamma(\alpha + 1) (2^{\alpha} t^{\alpha + 1})^{-1} \, \mathrm{d}t$ on $(0, \infty)$.
- `Complex.HalfPlaneWeightedBergmanSpace.laplaceEquiv`: the Paley–Wiener linear isometry equivalence $L^2((0, \infty), \mu_{\alpha}) \simeq_{\mathrm{li}} \mathcal{A}^2_{\alpha}(\mathbb{C}_+)$.
- `Complex.HalfPlaneWeightedBergmanSpace.reproducingKernelLaplace` and `Complex.HalfPlaneWeightedBergmanSpace.reproducingKernel`: reproducing kernels in $\mathcal{A}^2_{\alpha}(\mathbb{C}_+)$ with explicit formula $K_u(z) = 2^{\alpha}(\alpha + 1) (z + \bar{u})^{-(\alpha + 2)}$, norm identity $\|K_u\|^2 = (\alpha + 1) / (4 (\mathrm{Re}\, u)^{\alpha + 2})$, and composition-operator adjoint action.
- `Complex.bergmanLogEquiv`: the unitary equivalence $L^2(\mathbb{R}) \simeq_{\mathrm{li}} L^2((0, \infty), \mu_{\alpha})$ in logarithmic coordinates.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and analytical estimates for Paley-Wiener weighted Laplace representation and explicit reproducing kernels on Bergman spaces. (21 declarations; Duren, Gallardo-Gutiérrez & Montes-Rodríguez 2007; Elliott & Wynn 2011; Aronszajn 1950)

**Sources**: [Hedenmalm, Korenblum & Zhu 2000](https://doi.org/10.1007/978-1-4612-0497-8), *Theory of Bergman Spaces*; [Duren & Schuster 2004](https://doi.org/10.1090/surv/100), *Bergman Spaces*; [Zhu 2007](https://doi.org/10.1090/surv/138), *Operator Theory in Function Spaces*; [Duren, Gallardo-Gutiérrez & Montes-Rodríguez 2007](https://doi.org/10.1112/blms/bdm026), *A Paley-Wiener theorem for Bergman spaces with application to invariant subspaces*; [Elliott & Wynn 2011](https://doi.org/10.1017/s0013091509001412), *Composition operators on weighted Bergman spaces of a half-plane*; [Aronszajn 1950](https://doi.org/10.1090/s0002-9947-1950-0051437-7), *Theory of reproducing kernels*


### Algebraic and Analytic Foundations of Half-Plane Stability

`PaperLib.Analysis.Complex.HalfPlaneStability.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Complex/HalfPlaneStability/Basic.lean) · 96 public theorems · 8 definitions · 922 lines

Core algebraic and analytic theory of upper-half-plane stability for univariate (`Polynomial ℂ`) and multivariate (`MvPolynomial ι ℂ`) complex polynomials, independent of Hurwitz's theorem. A nonzero polynomial is *(upper) half-plane stable* if it has no zero with all coordinates in the open upper half-plane `{z : ℂ | 0 < z.im}`.

**Main declarations**

- **Univariate (`Polynomial`)**: `Polynomial.IsHalfPlaneStable`, `isHalfPlaneStable_iff_forall`, `isHalfPlaneStable_iff_roots_im_nonpos`, `isHalfPlaneStable_mul_iff`, `isHalfPlaneStable_pow_iff`.
- **Logarithmic derivative & Gauss--Lucas**: `Polynomial.eval_derivative_div_eval_eq_sum_roots`, `IsHalfPlaneStable.im_eval_derivative_div_eval_nonpos`, `IsHalfPlaneStable.im_eval_derivative_div_eval_neg`, `IsHalfPlaneStable.derivative`, `IsHalfPlaneStable.add_C_mul_derivative`.
- **Degree-1 & real-rootedness**: `isHalfPlaneStable_linear_iff`, `isHalfPlaneStable_linear_iff_div`, `IsHalfPlaneStable.roots_im_eq_zero_of_real`, `isHalfPlaneStable_map_real_iff`.
- **Univariate inversion & affine maps**: `Polynomial.negInvRev`, `eval_negInvRev`, `IsHalfPlaneStable.negInvRev`, `IsHalfPlaneStable.comp_affine`, `isHalfPlaneStable_comp_affine_iff`.
- **Multivariate (`MvPolynomial`)**: `MvPolynomial.IsHalfPlaneStable`, `isHalfPlaneStable_unique_iff`, `isHalfPlaneStable_pUnit_iff`, `isHalfPlaneStable_finOne_iff`.
- **Elementary preservers**: `IsHalfPlaneStable.rename`, `isHalfPlaneStable_rename_equiv_iff`, `MvPolynomial.coordAffine`, `isHalfPlaneStable_coordAffine_iff`, `MvPolynomial.coordSpecialize`, `MvPolynomial.coordInvert`, `eval_coordInvert`, `IsHalfPlaneStable.coordInvert`.
- **Slicing & Lieb--Sokal lift**: `MvPolynomial.lineSlice`, `isHalfPlaneStable_iff_forall_lineSlice`, `MvPolynomial.coordSlice`, `derivative_coordSlice`, `IsHalfPlaneStable.im_eval_pderiv_div_eval_nonpos`, `IsHalfPlaneStable.add_C_mul_pderiv`, `IsHalfPlaneStable.add_X_none_mul_pderiv`.
- **Nontrivial witnesses**: `Polynomial.isHalfPlaneStable_X_add_one`, `Polynomial.not_isHalfPlaneStable_X_sub_I`, `MvPolynomial.isHalfPlaneStable_X_add_X_finTwo`, `MvPolynomial.not_isHalfPlaneStable_X_sub_X_finTwo`.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and analytical estimates for univariate and multivariate upper half-plane stability, closure under specialization, and slicing. (96 declarations; Borcea & Brändén 2009; Borcea & Brändén 2009; Wagner 2010)

**Sources**: [Marden 1949](https://doi.org/10.1090/surv/003), *Geometry of Polynomials*; [Rahman & Schmeisser 2002](https://doi.org/10.1093/oso/9780198534938.001.0001), *Analytic Theory of Polynomials*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Borcea & Brändén 2009](https://doi.org/10.1007/s00222-009-0189-3), *The Lee-Yang and Pólya-Schur programs. I. Linear operators preserving stability*; [Borcea & Brändén 2009](https://doi.org/10.1002/cpa.20295), *The Lee-Yang and Pólya-Schur programs. II. Theory of stable polynomials and applications*; [Wagner 2010](https://doi.org/10.1090/s0273-0979-2010-01321-5), *Multivariate stable polynomials: theory and applications*


### Borcea--Brändén--Liggett Nonnegative Homogenization

`PaperLib.Analysis.Complex.HalfPlaneStability.Homogenization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Complex/HalfPlaneStability/Homogenization.lean) · 19 public theorems · 1 definitions · 936 lines

This module develops the Borcea--Brändén--Liggett homogenization theory for multivariate upper-half-plane stable polynomials (`MvPolynomial.IsHalfPlaneStable`) and combines it with Walsh multi-affine polarization (`PaperLib.Analysis.Complex.HalfPlaneStability.Polarization`):

1. **Single-variable homogenization (`MvPolynomial.optionHomogenize`)**: degree-`d` homogenization using `none : Option ι`, exact coefficient formula, projective scaling and boundary evaluation identities, and stability of the top homogeneous component (`MvPolynomial.IsHalfPlaneStable.homogeneousComponent_totalDegree`).
2. **Nonnegative homogenization** (`MvPolynomial.IsHalfPlaneStable.optionHomogenize_of_nonneg_coeff`): if `f : MvPolynomial ι ℝ` has nonnegative coefficients, half-plane stable complexification, and `f.totalDegree ≤ d`, then `(optionHomogenize d f).map (algebraMap ℝ ℂ)` is half-plane stable, proved via diagonal real-part positivity, root-free homotopy on `[0, 1]`, and Hurwitz closure.
3. **Combined multi-affine homogeneous lift**: `MvPolynomial.IsHalfPlaneStable.symmPolarize_optionHomogenize` and `MvPolynomial.IsHalfPlaneStable.map_symmPolarizeReal_optionHomogenize`, lifting any nonnegative real-coefficient half-plane stable polynomial of degree `≤ d` to a degree-`d` homogeneous polynomial multi-affine in `Fin d` with diagonal restitution.

**Main declarations**

- Homogenization infrastructure: `optionHomogenize`, `coeff_optionHomogenize`, `map_optionHomogenize`, `rename_optionHomogenize`, `isHomogeneous_optionHomogenize`, `degreeOf_optionHomogenize_none_le`, `degreeOf_optionHomogenize_some_le`, `optionHomogenize_eq_mul_X_none_pow`, `eval_optionHomogenize_one`, `eval_optionHomogenize_of_ne_zero`, `eval_optionHomogenize_zero`.
- Stability theorems: `IsHalfPlaneStable.homogeneousComponent_totalDegree`, `IsHalfPlaneStable.optionHomogenize_of_nonneg_coeff`, `IsHalfPlaneStable.symmPolarize_optionHomogenize`, `IsHalfPlaneStable.map_symmPolarizeReal_optionHomogenize`.
- Witnesses and sharpness counterexamples: `not_isHalfPlaneStable_optionHomogenize_signed_witness`, `isHalfPlaneStable_symmPolarize_optionHomogenize_witness`.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and analytical estimates for Borcea-Brändén-Liggett homogenization and degree-one preservation for nonnegative stable polynomials. (19 declarations; Borcea, Brändén & Liggett 2008; Borcea & Brändén 2009)

**Sources**: [Marden 1949](https://doi.org/10.1090/surv/003), *Geometry of Polynomials*; [Rahman & Schmeisser 2002](https://doi.org/10.1093/oso/9780198534938.001.0001), *Analytic Theory of Polynomials*; [Borcea, Brändén & Liggett 2008](https://doi.org/10.1090/s0894-0347-08-00618-8), *Negative dependence and the geometry of polynomials*; [Borcea & Brändén 2009](https://doi.org/10.1002/cpa.20295), *The Lee-Yang and Pólya-Schur programs. II. Theory of stable polynomials and applications*


### Interlacing Family Min-Max Root Selection for Mixed Characteristic Polynomials

`PaperLib.Analysis.Complex.HalfPlaneStability.InterlacingFamily` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Complex/HalfPlaneStability/InterlacingFamily.lean) · 5 public theorems · 1 definitions · 453 lines

This module proves the Marcus–Spielman–Srivastava interlacing-families min-max root selection principle for binary mixed characteristic polynomials (`Matrix.binaryMixedCharpoly`) of real symmetric matrices perturbed by sums of rank-one outer products under standard Lean axioms.

**Main declarations**

- `Matrix.IsSymm.orderedRootRe_last_mem_roots_binaryMixedCharpoly`, `Matrix.IsSymm.le_orderedRootRe_last_of_mem_roots_binaryMixedCharpoly`, `Matrix.IsSymm.exists_bool_maxEigenvalue_le_orderedRootRe_binaryMixedCharpoly`, `Matrix.IsSymm.exists_bool_maxEigenvalue_le_root_binaryMixedCharpoly`, `Matrix.IsSymm.exists_bool_forall_root_charpoly_le_root_binaryMixedCharpoly`.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and analytical estimates for interlacing family root selection and Kadison-Singer min-max eigenvalue bounds for mixed polynomials. (5 declarations; Marcus, Spielman & Srivastava 2015; Marcus, Spielman & Srivastava 2018; Borcea, Brändén & Liggett 2008)

**Sources**: [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Rahman & Schmeisser 2002](https://doi.org/10.1093/oso/9780198534938.001.0001), *Analytic Theory of Polynomials*; [Marcus, Spielman & Srivastava 2015](https://doi.org/10.4007/annals.2015.182.1.8), *Interlacing families II: Mixed characteristic polynomials and the Kadison–Singer problem*; [Marcus, Spielman & Srivastava 2018](https://doi.org/10.1137/16m106176x), *Interlacing Families IV: Bipartite Ramanujan Graphs of All Sizes*; [Borcea, Brändén & Liggett 2008](https://doi.org/10.1090/s0894-0347-08-00618-8), *Negative dependence and the geometry of polynomials*


### Jump-System, Same-Phase, and Binomial Classification Theorems for Half-Plane Stability

`PaperLib.Analysis.Complex.HalfPlaneStability.JumpSystem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Complex/HalfPlaneStability/JumpSystem.lean) · 19 public theorems · 2 definitions · 1,254 lines

Combinatorial structure theorems for multivariate upper-half-plane stable polynomials (`MvPolynomial.IsHalfPlaneStable`), proved via an elementary univariate Vieta reciprocal-root-sum argument (without Grace--Walsh--Szegő convolution):

1. **Brändén's jump-system theorem**: for `[Fintype ι]`, `PaperLib.MvPolynomial.exponentSupportInt f` is a jump system.
2. **Choe--Oxley--Sokal--Wagner same-phase theorem**: for arbitrary `ι`, any two nonzero coefficients of a homogeneous half-plane stable polynomial are positive real multiples.
3. **Coprime stable binomial classification**: exact `iff` and set-form characterization of half-plane stable binomials `monomial α cα + monomial β cβ` with disjoint supports and `α ≠ β`.

**Main declarations**

- Support calculus: `mem_support_multiPDeriv_iff`, `mem_support_coordInvert_iff`.
- Brändén's jump-system theorem: `IsHalfPlaneStable.isJumpSystem_exponentSupportInt`, `IsHalfPlaneStable.exchange_of_isHomogeneous`.
- Same-phase theorem: `isHalfPlaneStable_linear_two_iff`, `IsHalfPlaneStable.same_phase_of_isHomogeneous_one`, `IsHalfPlaneStable.exists_pos_real_coeff_eq_mul`, `IsHalfPlaneStable.arg_coeff_eq_arg_coeff`, `IsHalfPlaneStable.exists_unit_coeff_eq_pos_mul`.
- Stable binomial classification: `IsHalfPlaneStable.binomial_l1Dist_le_two`, `isHalfPlaneStable_C_add_C_mul_X_iff`, `isHalfPlaneStable_C_add_C_mul_X_mul_X_iff`, `isHalfPlaneStable_coprime_binomial_iff`, `IsHalfPlaneStable.coprime_binomial_classification`.
- Witnesses & sharpness counterexamples: `isHalfPlaneStable_X_sq_sub_one_finTwo`, `not_isHalfPlaneStable_X_mul_X_add_one_finTwo`, `not_isHalfPlaneStable_X_cube_add_one_finTwo`, `isJumpSystem_witness_finTwo`, `same_phase_witness_finTwo`.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and analytical estimates for Brändén jump-system exponent support condition, same-phase coefficients, and binomial stability. (19 declarations; Brändén 2007; Choe, Oxley, Sokal & Wagner 2003; Wagner 2010)

**Sources**: [Marden 1949](https://doi.org/10.1090/surv/003), *Geometry of Polynomials*; [Rahman & Schmeisser 2002](https://doi.org/10.1093/oso/9780198534938.001.0001), *Analytic Theory of Polynomials*; [Brändén 2007](https://doi.org/10.1016/j.aim.2007.05.011), *Polynomials with the half-plane property and matroid theory*; [Choe, Oxley, Sokal & Wagner 2003](https://doi.org/10.1016/s0196-8858(03)00078-2), *Homogeneous multivariate polynomials with the half-plane property*; [Wagner 2010](https://doi.org/10.1090/s0273-0979-2010-01321-5), *Multivariate stable polynomials: theory and applications*


### Symmetric Rank-One Pencils and Binary Mixed Characteristic Polynomials

`PaperLib.Analysis.Complex.HalfPlaneStability.MixedCharpoly` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Complex/HalfPlaneStability/MixedCharpoly.lean) · 28 public theorems · 5 definitions · 1,311 lines

This module develops multivariate stability and univariate real-rootedness for binary mixed characteristic polynomials of real symmetric matrices perturbed by rank-one outer products, following Marcus--Spielman--Srivastava's method of interlacing families and mixed characteristic polynomials:

1. **Symmetric rank-one matrix pencils (`Matrix.rankOnePencilPoly`)**: the determinant polynomial `det (z I - B + ∑ i ∈ s, x_i v_i v_iᵀ) : MvPolynomial (Option ι) ℂ` for a real matrix `B` and vectors `v : ι → n → ℝ`, its evaluation and coordinate specializations at `0` and `-1`, upper-half-plane stability when `B` is symmetric (`Matrix.IsSymm.isHalfPlaneStable_rankOnePencilPoly`), and multiaffine degree bound `degreeOf (some k) ≤ 1` (`Matrix.degreeOf_rankOnePencilPoly_le_one`) via Schur complements (`Matrix.det_fromBlocks_one₁₁`).
2. **Multiaffine binary Lieb--Sokal lemma (`MvPolynomial.subsetSpecialize_pderiv_binary_eq`, `MvPolynomial.IsHalfPlaneStable.binary_specialize_eq_zero_or_isHalfPlaneStable`)**: for a half-plane stable polynomial `f` of degree at most `1` in distinct variables `i₀ ≠ i₁` and `0 ≤ p ≤ 1`, the convex specialization `p f|_{i₀=-1, i₁=0} + (1 - p) f|_{i₀=0, i₁=-1}` coincides with setting `{i₀, i₁}` to `0` in `f - p ∂_{i₀} f - (1 - p) ∂_{i₁} f`, hence is either `0` or half-plane stable.
3. **Binary mixed characteristic polynomials (`Matrix.binaryMixedCharpoly`)**: the convex combination of characteristic polynomials `∑ σ : (s → Bool), C (∏ i : s, if σ i then p i.1 else 1 - p i.1) *` `(B + ∑ i : s, vecMulVec (r i.1 (σ i)) (r i.1 (σ i))).charpoly`, base and insertion recurrences, unconditional monicity (`Matrix.monic_binaryMixedCharpoly`) and degree (`Matrix.natDegree_binaryMixedCharpoly`), complex half-plane stability (`Matrix.IsSymm.isHalfPlaneStable_map_binaryMixedCharpoly`), real splitting (`Matrix.IsSymm.splits_binaryMixedCharpoly`), and ordered real root realization (`Matrix.IsSymm.isRoot_orderedRootRe_binaryMixedCharpoly`).
4. **Concrete `[Nontrivial]` and sharpness witnesses** on `Fin 1` and `Fin 2`.

**Main declarations**

- `Matrix.IsSymm.add_vecMulVec_self`, `Matrix.IsSymm.add_sum_vecMulVec_self`, `Matrix.rankOnePencilPoly`, `Matrix.rankOnePencilPoly_def`, `Matrix.rankOnePencilPoly_empty`, `Matrix.eval_rankOnePencilPoly`, `Matrix.aeval_optionElim_X_zero_rankOnePencilPoly`, `Matrix.coordSpecialize_rankOnePencilPoly_of_notMem`, `Matrix.coordSpecialize_rankOnePencilPoly_of_mem`, `Matrix.coordSpecialize_rankOnePencilPoly_zero`, `Matrix.coordSpecialize_rankOnePencilPoly_neg_one`, `Matrix.IsSymm.isHalfPlaneStable_rankOnePencilPoly`, `Matrix.degreeOf_rankOnePencilPoly_le_one`.
- `MvPolynomial.subsetSpecialize_pderiv_binary_eq`, `MvPolynomial.IsHalfPlaneStable.binary_specialize_eq_zero_or_isHalfPlaneStable`.
- `Matrix.binaryMixedCharpoly`, `Matrix.binaryMixedCharpoly_def`, `Matrix.binaryMixedCharpoly_empty`, `Matrix.binaryMixedCharpoly_insert`, `Matrix.sum_binaryWeights_eq_one`, `Matrix.monic_binaryMixedCharpoly`, `Matrix.natDegree_binaryMixedCharpoly`, `Matrix.binaryMixedCharpoly_ne_zero`, `Matrix.IsSymm.isHalfPlaneStable_map_binaryMixedCharpoly`, `Matrix.IsSymm.splits_binaryMixedCharpoly`, `Matrix.IsSymm.isRoot_orderedRootRe_binaryMixedCharpoly`.
- `Matrix.rankOnePencilPoly_one_finOne`, `Matrix.binaryMixedCharpoly_finOne_witness`, `Matrix.binaryMixedCharpoly_finTwo_witness`, `Matrix.not_splits_binaryMixedCharpoly_finTwo_out_of_range`.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and analytical estimates for rank-one Hermitian matrix pencils and stability of binary mixed characteristic polynomials. (28 declarations; Marcus, Spielman & Srivastava 2015; Marcus, Spielman & Srivastava 2018; Borcea, Brändén & Liggett 2008)

**Sources**: [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Marden 1949](https://doi.org/10.1090/surv/003), *Geometry of Polynomials*; [Marcus, Spielman & Srivastava 2015](https://doi.org/10.4007/annals.2015.182.1.8), *Interlacing families II: Mixed characteristic polynomials and the Kadison–Singer problem*; [Marcus, Spielman & Srivastava 2018](https://doi.org/10.1137/16m106176x), *Interlacing Families IV: Bipartite Ramanujan Graphs of All Sizes*; [Borcea, Brändén & Liggett 2008](https://doi.org/10.1090/s0894-0347-08-00618-8), *Negative dependence and the geometry of polynomials*


### Walsh One-Step and Symmetric Multi-Affine Polarization

`PaperLib.Analysis.Complex.HalfPlaneStability.Polarization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Complex/HalfPlaneStability/Polarization.lean) · 38 public theorems · 8 definitions · 1,167 lines

This module develops Walsh's multi-affine polarization theory for multivariate upper-half-plane stable polynomials (`MvPolynomial.IsHalfPlaneStable`) via an elementary shifted Cauchy-kernel disc identity on the open upper half-plane, without invoking Grace's apolarity theorem:

1. **One-step Walsh polarization**: `MvPolynomial.oneStepPolarize`, coordinate degree bounds, total-degree homogeneity preservation, diagonal restitution, and stability preservation (`MvPolynomial.IsHalfPlaneStable.oneStepPolarize`).
2. **Symmetric multi-affine polarization**: `MvPolynomial.elemSymmInr`, `MvPolynomial.elemSymmInrReal`, `MvPolynomial.symmPolarize` (over `ℂ`), and `MvPolynomial.symmPolarizeReal` (over `ℝ`), closed-form coefficient formulas, multi-affinity in the `Fin d` polarization coordinates, diagonal restitution, and stability preservation (`MvPolynomial.IsHalfPlaneStable.symmPolarize`).

**Main declarations**

- Walsh one-step polarization: `oneStepPolarize`, `eval_oneStepPolarize`, `eval_oneStepPolarize_diag`, `degreeOf_oneStepPolarize_none_le`, `degreeOf_oneStepPolarize_some_none_le`, `degreeOf_oneStepPolarize_some_some_le`, `isHomogeneous_oneStepPolarize`, `IsHalfPlaneStable.oneStepPolarize`.
- Walsh symmetric multi-affine polarization: `elemSymmInr`, `elemSymmInrReal`, `symmPolarize`, `symmPolarizeReal`, `map_symmPolarizeReal`, `coeff_symmPolarize`, `coeff_symmPolarizeReal`, `coeff_symmPolarizeReal_nonneg`, `degreeOf_symmPolarize_inr_le`, `degreeOf_symmPolarize_inl_le`, `isHomogeneous_symmPolarize`, `degreeOf_symmPolarizeReal_inr_le`, `degreeOf_symmPolarizeReal_inl_le`, `isHomogeneous_symmPolarizeReal`, `eval_symmPolarize_diag`, `eval_symmPolarizeReal_diag`, `IsHalfPlaneStable.symmPolarize`.
- Witnesses and sharpness counterexamples: `isHalfPlaneStable_symmPolarize_witness`, `not_isHalfPlaneStable_oneStepPolarize_degree_lt_witness`.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and analytical estimates for Walsh one-step and symmetric multiaffine polarization preserving multivariate half-plane stability. (38 declarations; Walsh 1922; Szegő 1922; Borcea & Brändén 2009)

**Sources**: [Marden 1949](https://doi.org/10.1090/surv/003), *Geometry of Polynomials*; [Rahman & Schmeisser 2002](https://doi.org/10.1093/oso/9780198534938.001.0001), *Analytic Theory of Polynomials*; [Walsh 1922](https://doi.org/10.1090/s0002-9947-1922-1501220-0), *On The Location of the Roots of Certain Types of Polynomials*; [Szegő 1922](https://doi.org/10.1007/bf01485280), *Bemerkungen zu einem Satz von J. H. Grace über die Wurzeln algebraischer Gleichungen*; [Borcea & Brändén 2009](https://doi.org/10.1007/s00222-009-0189-3), *The Lee-Yang and Pólya-Schur programs. I. Linear operators preserving stability*


### Hurwitz-Based Stability Preservers for Multivariate Complex Polynomials

`PaperLib.Analysis.Complex.HalfPlaneStability.Preservers` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Complex/HalfPlaneStability/Preservers.lean) · 70 public theorems · 3 definitions · 951 lines

Closure properties of upper-half-plane stability (`MvPolynomial.IsHalfPlaneStable`) derived from the multivariate Hurwitz zero-free theorem (`HurwitzZeroFree`), elementary algebraic preservers (`HalfPlaneStability.Basic`), and real-weighted initial forms (`RealWeightInitial`).

**Main declarations**

- **Polydomain & Hurwitz closure**: `upperHalfPolydomain`, `isOpen_upperHalfPolydomain`, `convex_upperHalfPolydomain`, `isPreconnected_upperHalfPolydomain`, `isConnected_upperHalfPolydomain`, `isHalfPlaneStable_iff_forall_upperHalfPolydomain`, `isHalfPlaneStable_rename_iff_of_injective`, `eq_zero_or_isHalfPlaneStable_of_tendstoLocallyUniformlyOn`, `eq_zero_or_isHalfPlaneStable_of_tendstoUniformlyOn`, `eq_zero_or_isHalfPlaneStable_of_totalDegree_le`, `eq_zero_or_isHalfPlaneStable_of_support_subset`.
- **Boundary specialization**: `coordSpecialize_monomial`, `support_coordSpecialize_subset`, `totalDegree_coordSpecialize_le`, `continuous_coeff_coordSpecialize`, `IsHalfPlaneStable.coordSpecialize_eq_zero_or_isHalfPlaneStable`, `IsHalfPlaneStable.coordSpecialize_real_eq_zero_or_isHalfPlaneStable`, `subsetSpecialize`, `IsHalfPlaneStable.subsetSpecialize_eq_zero_or_isHalfPlaneStable`, `IsHalfPlaneStable.eval_optionEquivLeft_eq_zero_or_isHalfPlaneStable`, `IsHalfPlaneStable.eval_option_zero_eq_zero_or_isHalfPlaneStable`.
- **Differentiation**: `IsHalfPlaneStable.pderiv_eq_zero_or_isHalfPlaneStable`, `IsHalfPlaneStable.iterate_pderiv_eq_zero_or_isHalfPlaneStable`, `multiPDeriv`, `multiPDeriv_zero`, `multiPDeriv_single`, `multiPDeriv_add`, `multiPDeriv_comm`, `coeff_multiPDeriv`, `IsHalfPlaneStable.multiPDeriv_eq_zero_or_isHalfPlaneStable`, `IsHalfPlaneStable.hasseDeriv_eq_zero_or_isHalfPlaneStable`.
- **Lieb--Sokal lemma**: `isHalfPlaneStable_add_X_none_mul_iff`, `IsHalfPlaneStable.coeff_X_none_eq_zero_or_isHalfPlaneStable`, `IsHalfPlaneStable.const_of_add_X_none_mul_eq_zero_or_isHalfPlaneStable`, `IsHalfPlaneStable.im_eval_sum_pderiv_div_eval_nonpos`, `lieb_sokal_lift_sum`, `lieb_sokal_sum`, `lieb_sokal_lift`, `lieb_sokal_C_mul`, `lieb_sokal`.
- **Initial forms**: `coeff_coordAffine_zero`, `realWeightedDeg_rename_of_injective`, `realWeightInitialForm_rename_of_injective`, `IsHalfPlaneStable.realWeightInitialForm`.
- **Witnesses**: `isHalfPlaneStable_X_mul_X_sub_one_finTwo`, `not_isHalfPlaneStable_coordSpecialize_lower_half_plane`, `coordSpecialize_real_eq_zero_witness`, `lieb_sokal_high_degree_witness`, `realWeightInitialForm_witness_finTwo`, `multiPDeriv_witness_finTwo`.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and analytical estimates for Hurwitz-limit closure and Borcea-Brändén-Lieb-Sokal multivariate stability preservers. (70 declarations; Borcea & Brändén 2009; Lieb & Sokal 1981; Borcea & Brändén 2009; Borcea & Brändén 2010)

**Sources**: [Marden 1949](https://doi.org/10.1090/surv/003), *Geometry of Polynomials*; [Rahman & Schmeisser 2002](https://doi.org/10.1093/oso/9780198534938.001.0001), *Analytic Theory of Polynomials*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Borcea & Brändén 2009](https://doi.org/10.1007/s00222-009-0189-3), *The Lee-Yang and Pólya-Schur programs. I. Linear operators preserving stability*; [Lieb & Sokal 1981](https://doi.org/10.1007/bf01213009), *A general Lee-Yang theorem for one-component and multicomponent ferromagnets*; [Borcea & Brändén 2009](https://doi.org/10.4007/annals.2009.170.465), *Pólya-Schur master theorems for circular domains and their boundaries*; [Borcea & Brändén 2010](https://doi.org/10.1112/plms/pdp049), *Multivariate Pólya-Schur classification problems in the Weyl algebra*


### Borcea--Brändén Rayleigh Inequality for Real-Coefficient Stable Polynomials

`PaperLib.Analysis.Complex.HalfPlaneStability.Rayleigh` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Complex/HalfPlaneStability/Rayleigh.lean) · 4 public theorems · 0 definitions · 428 lines

This module establishes the Borcea--Brändén Rayleigh negative-dependence inequality for real multivariate polynomials with upper-half-plane stable complexifications:

1. **Two-variable multi-affine coefficient form**: `MvPolynomial.IsHalfPlaneStable.rayleigh_finTwo_coeff`.
2. **Global multivariate pointwise form**: `MvPolynomial.IsHalfPlaneStable.rayleigh_eval_le`, valid for every real polynomial `f : MvPolynomial ι ℝ` with half-plane stable complexification and coordinate degrees at most `1` in two distinct coordinates `i ≠ j`, evaluated at any `x : ι → ℝ`.

**Main declarations**

- Rayleigh inequality: `IsHalfPlaneStable.rayleigh_finTwo_coeff`, `IsHalfPlaneStable.rayleigh_eval_le`.
- Witnesses and sharpness counterexamples: `rayleigh_strict_witness_finTwo`, `not_isHalfPlaneStable_rayleigh_witness_finTwo`.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and analytical estimates for Brändén Rayleigh difference nonnegativity for real-coefficient half-plane stable polynomials. (4 declarations; Brändén 2007; Choe, Oxley, Sokal & Wagner 2003; Borcea, Brändén & Liggett 2008)

**Sources**: [Rahman & Schmeisser 2002](https://doi.org/10.1093/oso/9780198534938.001.0001), *Analytic Theory of Polynomials*; [Marden 1949](https://doi.org/10.1090/surv/003), *Geometry of Polynomials*; [Brändén 2007](https://doi.org/10.1016/j.aim.2007.05.011), *Polynomials with the half-plane property and matroid theory*; [Choe, Oxley, Sokal & Wagner 2003](https://doi.org/10.1016/s0196-8858(03)00078-2), *Homogeneous multivariate polynomials with the half-plane property*; [Borcea, Brändén & Liggett 2008](https://doi.org/10.1090/s0894-0347-08-00618-8), *Negative dependence and the geometry of polynomials*


### Banach-Algebra Structure, Polynomial Density, and Volterra Similarity on $\mathcal{S}^2$

`PaperLib.Analysis.Complex.HardySobolev.Algebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Complex/HardySobolev/Algebra.lean) · 37 public theorems · 11 definitions · 1,042 lines

This module develops the Banach-algebra structure of `PaperLib.Complex.HardySobolevSpace` ($\mathcal{S}^2(\mathbb{D})$), its continuous injective embedding into `Complex.DiskAlgebra` ($A(\mathbb{D})$) and `Complex.HInftyBanachAlg (Metric.ball 0 1)` ($H^\infty(\mathbb{D})$), polynomial density in $\mathcal{S}^2(\mathbb{D})$ and in the closed codimension-one ideal $\mathcal{S}_0^2(\mathbb{D})$, cyclicity of the coordinate element $z \in \mathcal{S}_0^2(\mathbb{D})$, the bounded linear Volterra isomorphism $\mathcal{V} : H^2(\mathbb{D}) \xrightarrow{\sim} \mathcal{S}_0^2(\mathbb{D})$, and the shift-plus-Volterra similarity identity $\mathcal{V}(M_z + \mathcal{V}) = M_z \mathcal{V}$.

**Main declarations**

- `PaperLib.Complex.HardySobolevSpace.norm_diskFunction_sub_zero_le`, `PaperLib.Complex.HardySobolevSpace.summable_norm_hardyBasis_repr`, `PaperLib.Complex.HardySobolevSpace.toDiskAlgebra`, `PaperLib.Complex.HardySobolevSpace.norm_toDiskAlgebra_le`, `PaperLib.Complex.HardySobolevSpace.toDiskAlgebra_injective`, `PaperLib.Complex.HardySobolevSpace.toHardyMultiplier`, `PaperLib.Complex.HardySobolevSpace.toHardyMultiplier_spec`: continuous embedding $\mathcal{S}^2(\mathbb{D}) \hookrightarrow A(\mathbb{D}) \hookrightarrow H^\infty(\mathbb{D})$.
- `PaperLib.Complex.HardySobolevSpace.instCommRing`, `PaperLib.Complex.HardySobolevSpace.instAlgebraComplex`, `PaperLib.Complex.HardySobolevSpace.norm_mul_le`, `PaperLib.Complex.HardySobolevSpace.instContinuousMul`, `PaperLib.Complex.HardySobolevSpace.toDiskAlgebraAlgHom`, `PaperLib.Complex.HardySobolevSpace.toHInftyAlgHom`, `PaperLib.Complex.HardySobolevSpace.dense_span_monomial`: commutative Banach-algebra structure and polynomial density in $\mathcal{S}^2(\mathbb{D})$.
- `PaperLib.Complex.HardySobolevSpace.evalZeroAlgHom`, `PaperLib.Complex.HardySobolevSpace.zeroSubspace`, `PaperLib.Complex.HardySobolevSpace.isClosed_zeroSubspace`, `PaperLib.Complex.HardySobolevSpace.isCompl_span_one_zeroSubspace`, `PaperLib.Complex.HardySobolevSpace.coordZero`, `PaperLib.Complex.HardySobolevSpace.isCyclicElement_coordZero`, `PaperLib.Complex.HardySobolevSpace.volterraEquiv`, `PaperLib.Complex.HardySobolevSpace.mulCoordZeroCLM`, `PaperLib.Complex.HardySobolevSpace.volterraEquiv_shift_add_volterra`: the closed codimension-one ideal $\mathcal{S}_0^2(\mathbb{D})$, cyclicity of $z$, the Volterra isomorphism $H^2(\mathbb{D}) \simeq \mathcal{S}_0^2(\mathbb{D})$, and similarity $\mathcal{V}(M_z + \mathcal{V}) = M_z \mathcal{V}$.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and analytical estimates for Banach-algebra multiplication, disk-algebra embedding, and polynomial density in Hardy-Sobolev spaces. (37 declarations; Rudin 1957; Korenblum 1972)

**Sources**: [Zhu 2007](https://doi.org/10.1090/surv/138), *Operator Theory in Function Spaces*; [Conway 1995](https://doi.org/10.1007/978-1-4612-0817-4), *Functions of One Complex Variable II*; [Garnett 2007](https://doi.org/10.1007/0-387-49763-3), *Bounded Analytic Functions*; [Rudin 1957](https://doi.org/10.4153/cjm-1957-050-0), *The Closed Ideals in an Algebra of Analytic Functions*; [Korenblum 1972](https://doi.org/10.1007/bf01077876), *Closed ideals in the ring An*


### The Analytic Hardy–Sobolev Space $\mathcal{S}^2(\mathbb{D})$ and Complex Volterra Operator

`PaperLib.Analysis.Complex.HardySobolev.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Complex/HardySobolev/Basic.lean) · 43 public theorems · 9 definitions · 893 lines

This module develops the complex Volterra operator on `TauCeti.HardySpace` ($H^2(\mathbb{D})$) and constructs the analytic Hardy–Sobolev Hilbert space $\mathcal{S}^2(\mathbb{D}) = \{f \in \mathrm{Hol}(\mathbb{D}) : Df \in H^2(\mathbb{D})\}$ with its exact Hilbert inner product and norm $\|f\|_{\mathcal{S}^2}^2 = \|f\|_{H^2}^2 + \|Df\|_{H^2}^2$. The Banach-algebra embedding into $A(\mathbb{D}) \subseteq H^\infty(\mathbb{D})$, polynomial density, zero-at-origin ideal $\mathcal{S}_0^2(\mathbb{D})$, and Volterra similarity theorem are built on top of this core in `PaperLib.Analysis.Complex.HardySobolev.Algebra`.

**Main declarations**

- `PaperLib.HardySpace.volterraOp`, `PaperLib.HardySpace.hardyBasis_repr_volterraOp_zero`, `PaperLib.HardySpace.hardyBasis_repr_volterraOp_succ`, `PaperLib.HardySpace.volterraOp_hardyBasis`, `PaperLib.HardySpace.norm_volterraOp_apply_le`, `PaperLib.HardySpace.norm_volterraOp`, `PaperLib.HardySpace.volterraOp_injective`, `PaperLib.HardySpace.volterraOp_diskFunction_zero`, `PaperLib.HardySpace.volterraOp_diskFunction_eq_integral`, `PaperLib.HardySpace.hasDerivAt_volterraOp_diskFunction`, `PaperLib.HardySpace.eq_const_add_volterraOp_of_deriv_eq`: the complex Volterra operator $(\mathcal{V} f)(z) = \int_0^z f(w)\,dw$ on $H^2(\mathbb{D})$.
- `PaperLib.Complex.HardySobolevSpace`, `PaperLib.Complex.HardySobolevSpace.instInnerProductSpace`, `PaperLib.Complex.HardySobolevSpace.instCompleteSpace`, `PaperLib.Complex.HardySobolevSpace.inner_eq`, `PaperLib.Complex.HardySobolevSpace.norm_sq_eq`, `PaperLib.Complex.HardySobolevSpace.ofZeroDeriv`, `PaperLib.Complex.HardySobolevSpace.monomial`, `PaperLib.Complex.HardySobolevSpace.norm_monomial_sq`, `PaperLib.Complex.HardySobolevSpace.toHardyCLM`, `PaperLib.Complex.HardySobolevSpace.derivCLM`: Hilbert-space structure of $\mathcal{S}^2(\mathbb{D})$.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and analytical estimates for analytic Hardy-Sobolev space S^2(D) of derivatives in H^2 and bounded Volterra integration. (43 declarations; Korenblum 1972; Douglas, Shapiro & Shields 1970; Rudin 1957)

**Sources**: [Zhu 2007](https://doi.org/10.1090/surv/138), *Operator Theory in Function Spaces*; [Hedenmalm, Korenblum & Zhu 2000](https://doi.org/10.1007/978-1-4612-0497-8), *Theory of Bergman Spaces*; [Duren & Schuster 2004](https://doi.org/10.1090/surv/100), *Bergman Spaces*; [Korenblum 1972](https://doi.org/10.1070/sm1972v018n01abeh001617), *Invariant Subspaces of the Shift Operator in Weighted Hilbert Space*; [Douglas, Shapiro & Shields 1970](https://doi.org/10.5802/aif.338), *Cyclic vectors and invariant subspaces for the backward shift operator*; [Rudin 1957](https://doi.org/10.4153/cjm-1957-050-0), *The Closed Ideals in an Algebra of Analytic Functions*


### Derivative-Hardy Weight Equivalence on $\mathcal{S}^2(\mathbb{D})$

`PaperLib.Analysis.Complex.HardySobolev.DerivativeHardy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Complex/HardySobolev/DerivativeHardy.lean) · 20 public theorems · 10 definitions · 748 lines

This module defines the derivative-Hardy weight $w_m = (m + 1)(m + 2) / 2$ on $\mathbb{N}$, proves that it is an admissible disc weight (`PaperLib.Complex.isDiscWeight_derivativeHardy`), embeds the complex derivative of every function in `PaperLib.Complex.HardySobolevSpace` ($\mathcal{S}^2(\mathbb{D})$) into the Bergman space `Complex.DiskBergmanSpace 2` ($A^2(\mathbb{D})$), and constructs the canonical value- and coefficient-preserving continuous linear equivalence `PaperLib.Complex.HardySobolevSpace.derivativeHardyEquiv : HardySobolevSpace ≃L[ℂ]` `WeightedHardySpace derivativeHardyWeight`.

**Main declarations**

- `PaperLib.Complex.derivativeHardyWeight`, `PaperLib.Complex.derivativeHardyWeight_def`, `PaperLib.Complex.derivativeHardyWeight_apply`, `PaperLib.Complex.derivativeHardyWeight_pos`, `PaperLib.Complex.derivativeHardyWeight_inv_eq`, `PaperLib.Complex.isDiscWeight_derivativeHardy`, `PaperLib.Complex.instIsDiscWeightDerivativeHardy`: the derivative-Hardy weight $w_m = (m + 1)(m + 2)/2$ and its disc-weight admissibility.
- `PaperLib.Complex.HardySobolevSpace.derivBergman`, `PaperLib.Complex.HardySobolevSpace.derivBergman_def`, `PaperLib.Complex.HardySobolevSpace.derivBergmanCLM`, `PaperLib.Complex.HardySobolevSpace.derivBergmanCLM_apply`, `PaperLib.Complex.HardySobolevSpace.derivBergman_apply_of_mem`, `PaperLib.Complex.HardySobolevSpace.coeff_derivBergman`: continuous embedding $f \mapsto f'$ from $\mathcal{S}^2(\mathbb{D})$ into $A^2(\mathbb{D})$.
- `PaperLib.Complex.HardySobolevSpace.derivativeHardyEquiv`, `PaperLib.Complex.HardySobolevSpace.derivativeHardyEquiv_def`, `PaperLib.Complex.HardySobolevSpace.derivativeHardyEquiv_apply_of_mem`, `PaperLib.Complex.HardySobolevSpace.derivativeHardyEquiv_symm_apply_of_mem`, `PaperLib.Complex.HardySobolevSpace.coeff_derivativeHardyEquiv`, `PaperLib.Complex.HardySobolevSpace.coeff_derivativeHardyEquiv_symm`, `PaperLib.Complex.HardySobolevSpace.derivativeHardyEquiv_monomial`, `PaperLib.Complex.HardySobolevSpace.inner_derivativeHardyEquiv_eq_bergmanInner`, `PaperLib.Complex.HardySobolevSpace.inner_derivativeHardyEquiv`, `PaperLib.Complex.HardySobolevSpace.norm_sq_derivativeHardyEquiv`: continuous linear equivalence $\mathcal{S}^2(\mathbb{D}) \simeq H^2(w)$ and exact inner-product and norm decomposition.
- `PaperLib.Complex.WeightedHardySpace.reproducingKernel_derivativeHardy_coeff`, `PaperLib.Complex.WeightedHardySpace.derivReproducingKernel_derivativeHardy_coeff`: Taylor coefficients of the reproducing and derivative-reproducing kernels in $H^2(w)$.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and analytical estimates for derivative-Hardy weighted Bergman norm equivalence on S^2(D). (20 declarations; Korenblum 1972; Koskela & Saksman 2008; Duren, Gallardo-Gutiérrez & Montes-Rodríguez 2007)

**Sources**: [Hedenmalm, Korenblum & Zhu 2000](https://doi.org/10.1007/978-1-4612-0497-8), *Theory of Bergman Spaces*; [Duren & Schuster 2004](https://doi.org/10.1090/surv/100), *Bergman Spaces*; [Zhu 2007](https://doi.org/10.1090/surv/138), *Operator Theory in Function Spaces*; [Korenblum 1972](https://doi.org/10.1070/sm1972v018n01abeh001617), *Invariant Subspaces of the Shift Operator in Weighted Hilbert Space*; [Koskela & Saksman 2008](https://doi.org/10.4310/mrl.2008.v15.n4.a11), *Pointwise characterizations of Hardy-Sobolev functions*; [Duren, Gallardo-Gutiérrez & Montes-Rodríguez 2007](https://doi.org/10.1112/blms/bdm026), *A Paley-Wiener theorem for Bergman spaces with application to invariant subspaces*


### Korenblum's Closed-Ideal Classification in $\mathcal{S}^2(\mathbb{D})$ and $\mathcal{S}_0^2$

`PaperLib.Analysis.Complex.HardySobolev.Korenblum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Complex/HardySobolev/Korenblum.lean) · 20 public theorems · 4 definitions · 759 lines

Flags: **1 megatheorem** (stated, not proved) · 2 results depend on megatheorems

This module formalizes inner functions associated with a closed subset $K \subseteq \partial\mathbb{D}$ (`PaperLib.Complex.IsAssociatedInner`), the Korenblum ideals $I_{\mathcal{S}^2}(G; K)$ and $I_{\mathcal{S}_0^2}(G; K)$ (`PaperLib.Complex.HardySobolevSpace.korenblumIdeal`, `PaperLib.Complex.HardySobolevSpace.korenblumZeroSubmodule`), unconditional proofs under standard Lean axioms that every $I_{\mathcal{S}^2}(G; K)$ and $I_{\mathcal{S}_0^2}(G; K)$ is a closed ideal, the boundary-uniqueness vanishing theorem when $K$ has positive arc-length measure (together with a concrete nonzero witness when $K = \{1\}$ has arc-length measure zero), and the canonical missing-pillar `megatheorem` for Korenblum's 1972 characterization of closed ideals of $\mathcal{S}^2(\mathbb{D})$ together with its `@[megatheorem_corollary]` consequences for $\mathcal{S}_0^2(\mathbb{D})$.

**Megatheorems (literature results taken as axioms)**

- `korenblum_closed_ideals` — Korenblum's Closed-Ideal Classification Theorem [Korenblum 1972; Korenblum 1972; Douglas, Shapiro & Shields 1970]

**Main definitions**

- `PaperLib.Complex.IsAssociatedInner`: inner functions $G \in H^\infty(\mathbb{T})$ associated with a closed set $K \subseteq \partial\mathbb{D}$.
- `PaperLib.Complex.HardySobolevSpace.korenblumSubmodule`, `PaperLib.Complex.HardySobolevSpace.korenblumIdeal`, `PaperLib.Complex.HardySobolevSpace.korenblumZeroSubmodule`: Korenblum ideals in $\mathcal{S}^2(\mathbb{D})$ and $\mathcal{S}_0^2(\mathbb{D})$.

**Main results**

- `PaperLib.Complex.isAssociatedInner_def`, `PaperLib.Complex.isAssociatedInner_iff`, `PaperLib.Complex.isAssociatedInner_one`, `PaperLib.Complex.isAssociatedInner_fourierLp_one`, `PaperLib.Complex.IsAssociatedInner.mono`, `PaperLib.Complex.not_isAssociatedInner_zero`: characterization, monotonicity, and basic positive/negative witnesses for `IsAssociatedInner`.
- `PaperLib.Complex.HardySobolevSpace.mem_korenblumSubmodule_iff`, `PaperLib.Complex.HardySobolevSpace.mul_mem_korenblumSubmodule`, `PaperLib.Complex.HardySobolevSpace.mem_korenblumIdeal_iff`, `PaperLib.Complex.HardySobolevSpace.isClosed_korenblumSubmodule`, `PaperLib.Complex.HardySobolevSpace.isClosedIdeal_korenblumSubmodule`, `PaperLib.Complex.HardySobolevSpace.mem_korenblumZeroSubmodule_iff`, `PaperLib.Complex.HardySobolevSpace.isClosedIdeal_korenblumZeroSubmodule`, `PaperLib.Complex.HardySobolevSpace.korenblumSubmodule_one_empty`, `PaperLib.Complex.HardySobolevSpace.korenblumSubmodule_eq_bot_of_measure_pos`, `PaperLib.Complex.HardySobolevSpace.korenblumSubmodule_one_sphere`: unconditional closed-ideal, whole-space, and positive-measure vanishing properties of Korenblum ideals.
- `PaperLib.Complex.HardySobolevSpace.korenblum_closed_ideals`: Korenblum's 1972 classification theorem (`megatheorem`) for closed ideals of $\mathcal{S}^2(\mathbb{D})$.
- `PaperLib.Complex.HardySobolevSpace.isClosedIdeal_iff_exists_korenblumSubmodule`, `PaperLib.Complex.HardySobolevSpace.isClosedIdeal_zeroSubspace_iff_exists_korenblumZeroSubmodule`: standard `@[megatheorem_corollary]` consequences.
- `PaperLib.Complex.HardySobolevSpace.korenblumZeroSubmodule_one_singleton_ne_bot`, `PaperLib.Complex.HardySobolevSpace.not_isClosed_span_monomial_sharpness`: unmarked base-case and sharpness witnesses proved under standard Lean axioms.

**Literature-linked results**

- *theorem, exact match* — Axiomatized Korenblum closed-ideal classification theorem in the analytic Hardy-Sobolev space S^2(D). (1 declaration; Korenblum 1972; Korenblum 1972; Douglas, Shapiro & Shields 1970)
- *theorem, close match* — Megatheorem corollary statement for isClosedIdeal_iff_exists_korenblumSubmodule. (1 declaration; Korenblum 1972; Korenblum 1972; Douglas, Shapiro & Shields 1970)
- *theorem, close match* — Megatheorem corollary statement for isClosedIdeal_zeroSubspace_iff_exists_korenblumZeroSubmodule. (1 declaration; Korenblum 1972; Korenblum 1972; Douglas, Shapiro & Shields 1970)
- *theorem, close match* — Formalized theorems, structural lemmas, and analytical estimates for associated inner factors, boundary zero sets, and Korenblum closed ideals in Hardy-Sobolev spaces. (18 declarations; Korenblum 1972; Korenblum 1972; Douglas, Shapiro & Shields 1970)

**Sources**: [Hedenmalm, Korenblum & Zhu 2000](https://doi.org/10.1007/978-1-4612-0497-8), *Theory of Bergman Spaces*; [Zhu 2007](https://doi.org/10.1090/surv/138), *Operator Theory in Function Spaces*; [Garnett 2007](https://doi.org/10.1007/0-387-49763-3), *Bounded Analytic Functions*; [Korenblum 1972](https://doi.org/10.1070/sm1972v018n01abeh001617), *Invariant Subspaces of the Shift Operator in Weighted Hilbert Space*; [Korenblum 1972](https://doi.org/10.1007/bf01077876), *Closed ideals in the ring An*; [Douglas, Shapiro & Shields 1970](https://doi.org/10.5802/aif.338), *Cyclic vectors and invariant subspaces for the backward shift operator*


