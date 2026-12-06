# Fractional Sobolev — MixedOperator – WeightedSpace

Area `PaperLib.Analysis.FractionalSobolev` of DeepMind's PaperLib: 119 modules, 3,327 public theorems, 616 definitions. This file is part 2 of 2 (43 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `MixedOperator` | 61 | Mixed Local-Nonlocal Operator $-\Delta + \alpha (-\Delta)^s$ on $H^1(E)$ |
| `MoserIteration` | 1 | Fractional Moser `L^∞` Iteration for Nonnegative Weak Subsolutions |
| `NarrowBarrier` | 14 | Chen--Wu Unbounded Narrow-Region Barrier Estimate |
| `NonlocalIMS` | 33 | Nonlocal IMS Localization, Trigonometric Partition of Unity, and Persson Threshold |
| `NonlocalMeanCurvature` | 29 | Fractional Sobolev Seminorms on Hypersurfaces and Nonlocal Mean Curvature |
| `OneDimPoisson` | 12 | The 1D Interval Fractional Poisson Pole Kernel |
| `OneDimRegularity` | 30 | One-Dimensional Fractional Sobolev Regularity, Differentiation, and Algebra Closure |
| `OverdeterminedRigidity` | 5 | Fractional Overdetermined Rigidity, Parallel-Surface Torsion Stability, and Ball Torsion |
| `ParallelSurfaceBarriers` | 25 | Kneser Collar Volume Bound, Ball Torsion Barrier, and Quantitative Nonlocal Hopf Lemmas |
| `ParallelSurfaceGeometry` | 8 | Geometric Preliminaries for Fractional Parallel-Surface Stability |
| `ParallelSurfaceStability` | 3 | Fractional Parallel-Surface Torsion Stability via Quantitative Moving Planes |
| `PointwiseC11` | 30 | Pointwise Fractional Laplacian on Locally `C^{1,1}` Functions |
| `PoissonKernel` | 44 | Fractional Poisson Kernel, Weighted Tail Space, and Approximate Identity |
| `PolyaSzego` | 24 | Fractional Pólya–Szegő Inequality and Radial Strauss-Type Pointwise Decay |
| `RealHilbertTransform` | 26 | Real-Valued Hilbert Transform, Half-Laplacian on `H¹(ℝ)`, and Schur's Test |
| `RealSobolev` | 33 | Real Bessel-Potential Hilbert Spaces and the $H^2 \to L^2$ Laplacian |
| `RealSpace` | 75 | Real Fractional Sobolev Hilbert Spaces |
| `ResolventGradient` | 5 | Convolution Gradient Regularity and Decay for the Fractional Resolvent |
| `ResolventKernel` | 32 | Subordinated Fractional Heat and Resolvent Kernels on Fractional Sobolev Spaces |
| `ResolventKernelDeriv` | 15 | First-Order Gradient Regularity and Bounds for the Fractional Heat and Resolvent Kernels |
| `ResolventPDE` | 35 | Fractional Resolvent Fourier Multiplier, Weak Comparison, and Convolution Decay |
| `RestrictedDirichlet` | 47 | Restricted Dirichlet Fractional Laplacian, Rellich Compactness, and Ground State |
| `RieszChoquard` | 50 | Riesz Potentials, Hardy–Littlewood–Sobolev Choquard Forms, and Nemytskii `L^r` Bounds |
| `RieszPotentialLp` | 29 | General `L^q`-to-`L^r` Hardy–Littlewood–Sobolev Theory for Riesz Potentials |
| `SchrodingerRunge` | 42 | Fractional Schrödinger Exterior Dirichlet Problem and `L²(Ω)` Runge Approximation |
| `SingularConvergence` | 9 | Power-Difference Superposition Continuity and Singular Weighted Convergence |
| `SingularNemytskii` | 11 | Singular Power Energy and Nemytskii Dual Operators |
| `SingularNemytskiiC1` | 9 | `C¹` Fréchet Differentiability and Complete Continuity of Singular Power Operators |
| `SingularWeighted` | 11 | Singular Norm-Weighted Power Integrability and Fractional Sobolev `L^m` Embedding |
| `SmoothCutoff` | 16 | Smooth Cutoff Fractional Gagliardo Estimates |
| `SmoothHarmonicRunge` | 5 | Smooth `C^k` Fractional Harmonic Runge Approximation |
| `SmoothOpenSet` | 11 | Smooth Open Sets in Finite-Dimensional Real Inner Product Spaces |
| `SpectralLaplacian` | 76 | Spectral Fractional Laplacians, Radial Fourier Multipliers, and Supercritical C₀ Embeddings |
| `StepHarmonic` | 19 | The 1D Odd Exterior-Step Fractional Harmonic Profile |
| `SupercriticalAlgebra` | 37 | Supercritical `L^∞` Embedding and Banach Algebra Structure for Real Fractional Sobolev Spaces |
| `Torsion` | 21 | Fractional Torsion Identities |
| `TrappingCompactness` | 78 | Trapping Potentials, Compact Embeddings, and Fractional Schrödinger Form |
| `TrappingSpectrum` | 28 | Spectral Gap and Fredholm Splitting for Trapping Fractional Schrödinger Operators |
| `Truncation` | 54 | Positive-Part Level Truncations and Fractional Dirichlet Monotonicity |
| `UniqueContinuation` | 9 | Unique Continuation Principle for the Fractional Laplacian on `L_s(E)` |
| `UnitStepHarmonic` | 14 | Regularity of the Unit-Interval 1D Step-Data Fractional Poisson Profile |
| `VectorSpace` | 81 | Vector-Valued Fractional Sobolev Spaces, Gelfand Triples, and Global Rellich--Poincaré Theory |
| `WeightedSpace` | 48 | Weighted Fractional Sobolev Hilbert Spaces and Zero-Outside Subspaces |

### Mixed Local-Nonlocal Operator $-\Delta + \alpha (-\Delta)^s$ on $H^1(E)$

`PaperLib.Analysis.FractionalSobolev.MixedOperator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalSobolev/MixedOperator.lean) · 61 public theorems · 9 definitions · 937 lines

Bridges `TauCeti.W1p volume ⊤ 2` (`H¹(E)`) and `PaperLib.RealFracSobolev E s` (`H^s(E)`), and develops the variational theory of $-\Delta + \alpha (-\Delta)^s$ (`0 ≤ s ≤ 1`, `α ∈ ℝ`).

**Main declarations**

- `TauCeti.W1p.toRealFracSobolevOne`: isometry `H¹(E) ≃ₗᵢ[ℝ] RealFracSobolev E 1` matching `.value`/`.toLp`, `‖∇u‖²`/`fracSeminormSq`, and `⟪∇u, ∇v⟫_ℝ`/`fracDirichletForm`.
- `TauCeti.W1p.toRealFracSobolev`: continuous embedding `H¹(E) →L[ℝ] RealFracSobolev E s`.
- `TauCeti.mixedDirichletForm`, `TauCeti.mixedSeminormSq`: mixed form and quadratic seminorm.
- `TauCeti.mixedAlphaThreshold`, `TauCeti.mixedAlphaThreshold_mul_fracSeminormSq_le`, `TauCeti.fracSeminormSq_le_mixedAlphaThreshold_inv_mul`: sharp Fourier-Young interpolation.
- `TauCeti.mixedCoercivityConst`, `TauCeti.mixedCoercivityConst_mul_norm_sq_le`, `TauCeti.mixedSeminormSq_add_mul_norm_sq_le`, `TauCeti.convexOn_mixedSeminormSq_add`, `TauCeti.isWeakSeqLowerSemicontinuous_mixedSeminormSq_add`, `TauCeti.mixedSeminormSq_add_le_liminf_of_tendsto_weak`: coercivity, convexity, and weak LSC.
- `TauCeti.mixedEnergy`, `TauCeti.mixedEnergyDeriv`, `TauCeti.hasFDerivAt_mixedEnergy`: Fréchet differentiability of the mixed quadratic energy functional.
- `TauCeti.RealFracSobolev.compLinearIsometry`, `TauCeti.W1p.fracDirichletForm_compAffineIsometryEquivL`, `TauCeti.mixedDirichletForm_compAffineIsometryEquivL`: orthogonal `O(E)` invariance.

**Sources**: [Biagi, Dipierro, Valdinoci & Vecchi 2021](https://doi.org/10.1080/03605302.2021.1998908), *Mixed local and nonlocal elliptic operators: regularity and maximum principles*; [Bucur & Valdinoci 2016](https://doi.org/10.1007/978-3-319-28739-3), *Nonlocal Diffusion and Applications*; [Leoni 2023](https://doi.org/10.1090/gsm/229), *A First Course in Fractional Sobolev Spaces*


### Fractional Moser `L^∞` Iteration for Nonnegative Weak Subsolutions

`PaperLib.Analysis.FractionalSobolev.MoserIteration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalSobolev/MoserIteration.lean) · 1 public theorems · 3 definitions · 900 lines

This module establishes the uniform fractional Moser `L^∞` bootstrap for nonnegative weak subsolutions `w : PaperLib.RealFracSobolev E s` of `(-Δ)^s w ≤ c * w` on a finite-dimensional real inner product space `E` of dimension `N = Module.finrank ℝ E`:

**Main declarations**

- `TauCeti.RealFracSobolev.exists_eLpNorm_top_le_of_subsolution`: uniform fractional Moser `L^∞` iteration bound for nonnegative weak subsolutions.

**Sources**: [Di Castro, Kuusi & Palatucci 2015](https://doi.org/10.1016/j.anihpc.2015.04.003), *Local behavior of fractional p-minimizers*; [Björn & Marola 2006](https://doi.org/10.1007/s00229-006-0040-8), *Moser iteration for (quasi)minimizers on metric spaces*; [Marino & Winkert 2018](https://doi.org/10.1016/j.na.2018.10.002), *Moser iteration applied to elliptic equations with critical growth on the boundary*; [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Bucur & Valdinoci 2016](https://doi.org/10.1007/978-3-319-28739-3), *Nonlocal Diffusion and Applications*


### Chen--Wu Unbounded Narrow-Region Barrier Estimate

`PaperLib.Analysis.FractionalSobolev.NarrowBarrier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalSobolev/NarrowBarrier.lean) · 14 public theorems · 3 definitions · 1,093 lines

For `EuclideanSpace ℝ (Fin n)` (`n ≠ 0`), `0 < s < 1`, and `0 < β < 2 * s`, this module constructs the Chen--Wu unbounded narrow-region barrier `h = chenWuBarrier s β lam a b` and establishes its membership in `L_s(ℝ^n)`, smoothness on the open strip `{lam - 2 * a < x 0 < lam}`, monotonicity under reflection across `{x 0 = lam}`, and uniform fractional Laplacian lower bound:

- `h(x) = ((max (1 - ((x 0 - (lam - a)) / a)^2) 0)^s + 1) * (1 + b^2 * ‖x'‖^2)^(β / 2)` satisfies `h ≥ 1`, `h ∈ L_s(ℝ^n)`, `h ∈ C^∞({lam - 2 * a < x 0 < lam})`, `h(x^lam) ≤ h(x)` for `x 0 < lam`, and `(-Δ)^s h(x) / h(x) ≥ C₁ / a^(2 * s) - C₀ * b^(2 * s)` on `{lam - 2 * a < x 0 < lam}` with constants `C₁ > 0` and `C₀ ≥ 0` independent of `lam`, `a`, `b`, and `x`.

**Main declarations**

- `MeasureTheory.tangentialNormSq`, `MeasureTheory.tangentialNormSq_def`, `MeasureTheory.tangentialNormSq_nonneg`, `MeasureTheory.tangentialNormSq_le_norm_sq`, `MeasureTheory.tangentialNormSq_zero`, `MeasureTheory.tangentialNormSq_neg`, `MeasureTheory.tangentialNormSq_hyperplaneReflect`: squared tangential Euclidean norm and basic API.
- `MeasureTheory.chenWuBarrier`, `MeasureTheory.chenWuBarrier_def`, `MeasureTheory.one_le_chenWuBarrier`, `MeasureTheory.chenWuBarrier_pos`, `MeasureTheory.chenWuBarrier_le_two_mul_weight`, `MeasureTheory.chenWuBarrier_reflect_le`, `MeasureTheory.memWeightedLs_chenWuBarrier`, `MeasureTheory.contDiffOn_chenWuBarrier`, `MeasureTheory.exists_chenWuBarrier_fracLaplacian_lower`: the Chen--Wu narrow-region barrier and its uniform fractional Laplacian lower bound.

**Sources**: [Chen, Li & Li 2017](https://doi.org/10.1016/j.aim.2016.11.038), *A direct method of moving planes for the fractional Laplacian*; [Gidas, Ni & Nirenberg 1979](https://doi.org/10.1007/bf01221125), *Symmetry and related properties via the maximum principle*; [Bucur & Valdinoci 2016](https://doi.org/10.1007/978-3-319-28739-3), *Nonlocal Diffusion and Applications*; [Molica Bisci, Radulescu & Servadei 2016](https://doi.org/10.1017/cbo9781316282397), *Variational Methods for Nonlocal Fractional Problems*


### Nonlocal IMS Localization, Trigonometric Partition of Unity, and Persson Threshold

`PaperLib.Analysis.FractionalSobolev.NonlocalIMS` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalSobolev/NonlocalIMS.lean) · 33 public theorems · 7 definitions · 1,210 lines

For a finite-dimensional real inner product space `E`, fractional order `0 < s < 1`, and an open set `Ω ⊆ E` with null boundary (`volume (frontier Ω) = 0`), this module develops:

1. **Nonlocal IMS localization formula and lower bound** (`nonlocal_ims_identity_pointwise`, `sum_norm_sq_mulBoundedLipschitz`, `nonlocal_ims_lower_bound`, `mulBoundedLipschitz_mem_supportedInClosureSubmodule`, `mulBoundedLipschitz_mem_zeroOutsideSubmodule_inter`): for any finite quadratic partition of unity `∑ j : Fin m, (η j x) ^ 2 = 1` with `η j` `L`-Lipschitz and `|η j x| ≤ 1`, `∑ j, ‖η_j u‖_{L²}² = ‖u‖_{L²}²` and `∑ j, [η_j u]_{H^s}² ≤ [u]_{H^s}² + m * cutoffGagliardoConst E s * L^{2s} * ‖u‖_{L²}²`.
2. **Explicit 3-piece trigonometric Lipschitz partition of unity on `ℝ` and 1-Lipschitz pullbacks** (`rampPos`, `rampNeg`, `imsCutoffPos`, `imsCutoffNeg`, `imsCutoffMid`): `imsCutoffMid R z ^ 2 + imsCutoffPos R z ^ 2 + imsCutoffNeg R z ^ 2 = 1`, each piece bounded in `[-1, 1]`, `((π / 2) / R)`-Lipschitz, and supported in `[-2R, 2R]`, `[R, ∞)`, `(-∞, -R]`.
3. **Persson-type essential-spectrum lower bound** (`le_of_mem_realNonDiscreteSpectrum_restrictedFracLaplacian`): if for every `ε > 0` there is a finite quadratic partition of unity whose interior piece `η 0` has bounded support `K`, commutator error `≤ ε`, and whose exterior pieces satisfy the Rayleigh lower bound `Λ * ‖η_j u‖_{L²}² ≤ [η_j u]_{H^s}²` on `supportedInClosureSubmodule E s Ω`, then `∀ μ ∈ (restrictedFracLaplacian E s Ω hΩ hfr).realNonDiscreteSpectrum, Λ ≤ μ`.
4. **Linear isometry invariance of `fracSeminormSq`** (`fracSeminormSq_compLinearIsometryEquiv`): orthogonal/isometric coordinate changes preserve `RealFracSobolev.fracSeminormSq` and `L²` norm.

**Main declarations**

- `TauCeti.RealFracSobolev.nonlocal_ims_identity_pointwise`, `TauCeti.RealFracSobolev.sum_norm_sq_mulBoundedLipschitz`, `TauCeti.RealFracSobolev.nonlocal_ims_lower_bound`, `TauCeti.RealFracSobolev.mulBoundedLipschitz_mem_supportedInClosureSubmodule`, `TauCeti.RealFracSobolev.mulBoundedLipschitz_mem_zeroOutsideSubmodule_inter`, `TauCeti.RealFracSobolev.mulBoundedLipschitz_mem_supportedInClosureSubmodule_inter`
- `TauCeti.RealFracSobolev.rampPos`, `TauCeti.RealFracSobolev.rampNeg`, `TauCeti.RealFracSobolev.imsCutoffPos`, `TauCeti.RealFracSobolev.imsCutoffNeg`, `TauCeti.RealFracSobolev.imsCutoffMid`, `TauCeti.RealFracSobolev.imsCutoff_sq_sum`, `TauCeti.RealFracSobolev.lipschitzWith_imsCutoffPos`, `TauCeti.RealFracSobolev.lipschitzWith_imsCutoffNeg`, `TauCeti.RealFracSobolev.lipschitzWith_imsCutoffMid`, `TauCeti.RealFracSobolev.imsCutoffPartition`
- `TauCeti.RealFracSobolev.le_of_mem_realNonDiscreteSpectrum_restrictedFracLaplacian`
- `TauCeti.RealFracSobolev.compLinearIsometryEquiv`, `TauCeti.RealFracSobolev.compLinearIsometryEquiv_toLp_ae`, `TauCeti.RealFracSobolev.norm_compLinearIsometryEquiv_toLp`, `TauCeti.RealFracSobolev.fracSeminormSq_compLinearIsometryEquiv`

**Sources**: [Almog & Helffer 2015](https://doi.org/10.1080/03605302.2015.1025978), *On the Spectrum of Non-Selfadjoint Schrödinger Operators with Compact Resolvent*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Iwatsuka 1986](https://doi.org/10.1215/kjm/1250520872), *Magnetic Schrödinger operators with compact resolvent*; [Yosida 1965](https://doi.org/10.1007/978-3-642-52814-9), *Functional Analysis*; [Ambrosio 2021](https://doi.org/10.1007/978-3-030-60220-8), *Nonlinear Fractional Schrödinger Equations in R^N*


### Fractional Sobolev Seminorms on Hypersurfaces and Nonlocal Mean Curvature

`PaperLib.Analysis.FractionalSobolev.NonlocalMeanCurvature` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalSobolev/NonlocalMeanCurvature.lean) · 29 public theorems · 7 definitions · 1,330 lines

This module defines the fractional Gagliardo--Sobolev seminorm on a hypersurface `M ⊆ EuclideanSpace ℝ (Fin (n + 1))` with respect to the `n`-dimensional Euclidean Hausdorff measure `μHE[n]`, together with the nonlocal `α`-mean curvature `nonlocalMeanCurvature` of a domain `Ω ⊆ EuclideanSpace ℝ (Fin (n + 1))`.

**Main declarations**

- `PaperLib.MeasureTheory.gagliardoEnergy`, `PaperLib.MeasureTheory.gagliardoSeminorm`, `PaperLib.MeasureTheory.MemFractionalSobolev`: fractional Gagliardo energy, seminorm, and `W^{s,p}(M)` membership on a hypersurface `M ⊆ EuclideanSpace ℝ (Fin (n + 1))`, together with contraction under `|·|` and truncation, scaling, and translation formulas.
- `PaperLib.MeasureTheory.nonlocalMeanCurvatureTrunc`, `PaperLib.MeasureTheory.nonlocalMeanCurvatureSymm`, `PaperLib.MeasureTheory.nonlocalMeanCurvature`: truncated principal-value integral, symmetrized nonnegative `ℝ≥0∞`-valued form, and principal-value nonlocal `α`-mean curvature.
- `PaperLib.MeasureTheory.nonlocalMeanCurvatureTrunc_eq_symm_of_convex`, `PaperLib.MeasureTheory.tendsto_nonlocalMeanCurvatureTrunc_of_convex`, `PaperLib.MeasureTheory.nonlocalMeanCurvature_eq_symm_of_convex`: symmetrization, monotonicity, and existence of the principal-value limit for open convex sets.
- `PaperLib.MeasureTheory.nonlocalMeanCurvature_smul`, `PaperLib.MeasureTheory.nonlocalMeanCurvature_translate`, `PaperLib.MeasureTheory.measurable_nonlocalMeanCurvatureSymm`, `PaperLib.MeasureTheory.aemeasurable_nonlocalMeanCurvature`: scaling, translation invariance, and measurability.
- `PaperLib.MeasureTheory.nonlocalMeanCurvature_ge_of_volume_inter_ball_le`, `PaperLib.MeasureTheory.volume_inter_ball_le_mul_hausdorffMeasure_frontier_inter_ball`: geometric volume-density and projection-area bounds for open convex sets.
- `PaperLib.MeasureTheory.nonlocalMeanCurvature_halfSpace_zero`, `PaperLib.MeasureTheory.nonlocalMeanCurvature_unitBall_pos`: non-vacuity witnesses on a half-space and the unit ball.

**Literature-linked results**

- *theorem, close match* — Proves reflection symmetrization and principal-value convergence of nonlocal mean curvature on boundaries of open convex sets, Euclidean scaling and translation laws, and geometric volume-density bounds. (29 declarations; Caffarelli, Roquejoffre & Savin 2010; Caffarelli & Valdinoci 2010; Caffarelli & Valdinoci 2013)

**Sources**: [Schneider 2013](https://doi.org/10.1017/cbo9781139003858), *Convex Bodies: The Brunn-Minkowski Theory*; [Evans & Gariepy 2025](https://doi.org/10.1201/9781003583004), *Measure Theory and Fine Properties of Functions*; [Caffarelli, Roquejoffre & Savin 2010](https://doi.org/10.1002/cpa.20331), *Nonlocal minimal surfaces*; [Caffarelli & Valdinoci 2010](https://doi.org/10.1007/s00526-010-0359-6), *Uniform estimates and limiting arguments for nonlocal minimal surfaces*; [Di Nezza, Palatucci & Valdinoci 2011](https://doi.org/10.1016/j.bulsci.2011.12.004), *Hitchhiker's guide to the fractional Sobolev spaces*; [Caffarelli & Valdinoci 2013](https://doi.org/10.1016/j.aim.2013.08.007), *Regularity properties of nonlocal minimal surfaces via limiting arguments*


### The 1D Interval Fractional Poisson Pole Kernel

`PaperLib.Analysis.FractionalSobolev.OneDimPoisson` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalSobolev/OneDimPoisson.lean) · 12 public theorems · 2 definitions · 1,420 lines

For `0 < s < 1` and exterior pole `t > 1`, this module computes the exact pointwise fractional Laplacian `(-Δ)^s` on `(-1, 1)` of the one-dimensional interval boundary pole profile `P_{s, t}(y) = (1 - y^2)_+^s / (t - y)` under standard Lean axioms. Via the involutive Möbius diffeomorphism `M(w) = (1 - t w) / (t - w)` of `(-1, 1)`, Cauchy principal-value sliver bounds of order `O(ε^{2 - 2s})`, and explicit antiderivative evaluation canceling the exterior integral on `ℝ \ (-1, 1)`, `fracLaplacianPointwise s P_{s, t} x` reduces to `fracLaplacianPointwise_oneDimTorsion` at `ξ = M(x)` and equals `c_{1, 2s} (sin (π s) / π)⁻¹ (t^2 - 1)^s / (t - x)^{1 + 2s}`.

**Main declarations**

- `TauCeti.RealFracSobolev.oneDimPoissonConst`
- `TauCeti.RealFracSobolev.oneDimPoissonPole`
- `TauCeti.RealFracSobolev.fracLaplacianPointwise_oneDimPoissonPole`
- `TauCeti.RealFracSobolev.fracLaplacianPointwise_oneDimPoissonPole_neg`
- `TauCeti.RealFracSobolev.not_fracLaplacianPointwise_oneDimPoissonPole_const`

**Sources**: [Bucur 2016](https://doi.org/10.3934/cpaa.2016.15.657), *Some observations on the Green function for the ball in the fractional Laplace framework*; [Bogdan 1999](https://doi.org/10.4064/sm-133-1-53-92), *Potential theory for the α-stable Schrödinger operator on bounded Lipschitz domains*; [Bucur & Valdinoci 2016](https://doi.org/10.1007/978-3-319-28739-3), *Nonlocal Diffusion and Applications*; [Bogdan, Byczkowski, Kulczycki et al. 2009](https://doi.org/10.1007/978-3-642-02141-1), *Potential Analysis of Stable Processes and its Extensions*


### One-Dimensional Fractional Sobolev Regularity, Differentiation, and Algebra Closure

`PaperLib.Analysis.FractionalSobolev.OneDimRegularity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalSobolev/OneDimRegularity.lean) · 30 public theorems · 4 definitions · 521 lines

This module develops the one-dimensional `C¹` Sobolev embedding, bounded spatial derivative operator `derivCLM : RealFracSobolev ℝ s →L[ℝ] RealFracSobolev ℝ (s - 1)` for `1 ≤ s`, time-differentiation exchange along Sobolev paths, `±∞` decay and `L²` integrability of `C¹` functions in `H^s(ℝ)` (`3 / 2 < s`), pointwise algebra and positive-power closure above the critical exponent `s = 1 / 2`, and the smooth positive inverse Japanese bracket witness `x ↦ (1 + x²)^{-1/2}` lying in `H^s(ℝ)` for all `s : ℝ` while failing `L¹(ℝ)` integrability.

**Main declarations**

- `FractionalSobolev.finrank_real_lt_two_mul`, `FractionalSobolev.contDiff_one_toZeroAtInfty`, `FractionalSobolev.deriv_mem_realSobolevFunctions`, `FractionalSobolev.derivCLM`, `FractionalSobolev.toTemperedDistribution_derivCLM`, `FractionalSobolev.inclusion_derivCLM`, `FractionalSobolev.derivCLM_coe_ae_of_contDiff`, `FractionalSobolev.toZeroAtInfty_derivCLM_apply`, `FractionalSobolev.derivCLM_reflectCLM`, `FractionalSobolev.hasDerivWithinAt_toZeroAtInfty_eval`, `FractionalSobolev.hasDerivAt_toZeroAtInfty_eval`, `FractionalSobolev.continuousOn_uncurry_deriv_toZeroAtInfty`: one-dimensional `C¹` regularity for `3 / 2 < s`, bounded spatial differentiation `derivCLM` for `1 ≤ s`, reflection anti-commutation, time-derivative exchange, and joint spacetime continuity.
- `FractionalSobolev.tendsto_atTop_of_mem_realSobolevFunctions`, `FractionalSobolev.tendsto_atBot_of_mem_realSobolevFunctions`, `FractionalSobolev.contDiff_one_of_mem_realSobolevFunctions`, `FractionalSobolev.memLp_deriv_of_mem_realSobolevFunctions`, `FractionalSobolev.tendsto_deriv_atTop_of_mem_realSobolevFunctions`, `FractionalSobolev.tendsto_deriv_atBot_of_mem_realSobolevFunctions`, `FractionalSobolev.c1_decay_of_mem_realSobolevFunctions`: decay at `±∞` and `L²(ℝ)` integrability of continuous `H^s(ℝ)` functions and their derivatives.
- `FractionalSobolev.pow_mem_realSobolevFunctions`, `FractionalSobolev.mul_mem_realSobolevFunctions_of_half_lt`, `FractionalSobolev.pow_mem_realSobolevFunctions_of_half_lt`: pointwise product and positive integer power closure in `realSobolevFunctions` above the critical exponent.
- `FractionalSobolev.invJapaneseBracket_mem_realSobolevFunctions`, `FractionalSobolev.invJapaneseBracket`, `FractionalSobolev.invJapaneseBracket_def`, `FractionalSobolev.invJapaneseBracket_coe_ae`, `FractionalSobolev.toZeroAtInfty_invJapaneseBracket_apply`, `FractionalSobolev.invJapaneseBracket_pos_ae`, `FractionalSobolev.invJapaneseBracket_ne_zero`, `FractionalSobolev.not_integrable_one_add_sq_rpow_neg_half`, `FractionalSobolev.not_integrable_invJapaneseBracket`, `FractionalSobolev.eLpNorm_invJapaneseBracket_one_eq_top`: the smooth positive profile `x ↦ (1 + x²)^{-1/2}` lies in `H^s(ℝ)` for every `s : ℝ` while failing `L¹(ℝ)` integrability.

**Sources**: [Di Nezza, Palatucci & Valdinoci 2011](https://doi.org/10.1016/j.bulsci.2011.12.004), *Hitchhiker's guide to the fractional Sobolev spaces*; [Runst & Sickel 1996](https://doi.org/10.1515/9783110812411), *Sobolev Spaces of Fractional Order, Nemytskij Operators, and Nonlinear Partial Differential Equations*; [Leoni 2023](https://doi.org/10.1090/gsm/229), *A First Course in Fractional Sobolev Spaces*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*


### Fractional Overdetermined Rigidity, Parallel-Surface Torsion Stability, and Ball Torsion

`PaperLib.Analysis.FractionalSobolev.OverdeterminedRigidity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalSobolev/OverdeterminedRigidity.lean) · 5 public theorems · 1 definitions · 324 lines

Flags: **1 megatheorem** (stated, not proved)

This module formalizes the nonlocal (`(-Δ)^s`, `0 < s < 1`) overdetermined boundary value pillar on bounded open subsets of `ℝⁿ`, together with the direct standard-axiom proof of fractional parallel-surface torsion stability and the explicit fractional ball torsion solution and sharpness checks proved strictly under standard Lean axioms:

1. **Fall–Jarohs Fractional Serrin Overdetermined Rigidity** (`PaperLib.FractionalSobolev.fall_jarohs_overdetermined_rigidity`): Fall and Jarohs (2015), *ESAIM: Control, Optimisation and Calculus of Variations* **21**, no. 4, 924–938, Theorem 1.2 (notably requiring no connectedness assumption on `Ω` thanks to nonlocal component interaction).
2. **Ciraolo–Dipierro–Poggesi–Pollastro–Valdinoci Fractional Parallel-Surface Torsion Stability** (`PaperLib.FractionalSobolev.ciraolo_parallel_surface_torsion_stability`): Ciraolo et al. (2023), *Transactions of the American Mathematical Society* **376**, no. 5, 3515–3540, Theorem 1.2, proved directly under standard Lean axioms via `ParallelSurfaceStability`.
3. **Explicit fractional ball torsion solution, parallel-surface zero-defect base case, and positivity sharpness** (`PaperLib.FractionalSobolev.fracBallTorsion`, `PaperLib.FractionalSobolev.fracBallTorsion_solves_overdetermined`, `PaperLib.FractionalSobolev.fracBallTorsion_parallel_surface_zero_defect`, `PaperLib.FractionalSobolev.exists_nonball_zero_fracNormalDeriv_without_positivity`).

**Megatheorems (literature results taken as axioms)**

- `fall_jarohs_overdetermined_rigidity` — Fall–Jarohs Fractional Serrin Overdetermined Rigidity [Fall & Jarohs 2015]

**Main declarations**

- `PaperLib.FractionalSobolev.fall_jarohs_overdetermined_rigidity`
- `PaperLib.FractionalSobolev.ciraolo_parallel_surface_torsion_stability`
- `PaperLib.FractionalSobolev.fracBallTorsion`
- `PaperLib.FractionalSobolev.fracBallTorsion_solves_overdetermined`
- `PaperLib.FractionalSobolev.fracBallTorsion_parallel_surface_zero_defect`
- `PaperLib.FractionalSobolev.exists_nonball_zero_fracNormalDeriv_without_positivity`

**Literature-linked results**

- *theorem, exact match* — Axiomatized Fall-Jarohs fractional Serrin overdetermined rigidity theorem forcing bounded C2 domains with constant fractional normal derivative to be balls. (1 declaration; Fall & Jarohs 2015)
- *theorem, exact match* — Proves the quantitative parallel-surface fractional torsion stability theorem directly under standard Lean axioms via ParallelSurfaceStability. (1 declaration; Ciraolo, Dipierro, Poggesi et al. 2023)

**Sources**: [Fall & Jarohs 2015](https://doi.org/10.1051/cocv/2014048), *Overdetermined problems with fractional laplacian*; [Ros-Oton & Serra 2013](https://doi.org/10.1016/j.matpur.2013.06.003), *The Dirichlet problem for the fractional Laplacian: Regularity up to the boundary*; [Ciraolo, Dipierro, Poggesi et al. 2023](https://doi.org/10.1090/tran/8837), *Symmetry and quantitative stability for the parallel surface fractional torsion problem*; [Molica Bisci, Radulescu & Servadei 2016](https://doi.org/10.1017/cbo9781316282397), *Variational Methods for Nonlocal Fractional Problems*; [Bucur & Valdinoci 2016](https://doi.org/10.1007/978-3-319-28739-3), *Nonlocal Diffusion and Applications*


### Kneser Collar Volume Bound, Ball Torsion Barrier, and Quantitative Nonlocal Hopf Lemmas

`PaperLib.Analysis.FractionalSobolev.ParallelSurfaceBarriers` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalSobolev/ParallelSurfaceBarriers.lean) · 25 public theorems · 5 definitions · 1,397 lines

This module provides the analytical building blocks for the quantitative stability of the nonlocal parallel-surface torsion problem (`(-Δ)^s u = 1` in `Ω = G + B_R(0)`, `0 < s < 1`, `n ≥ 1`):

1. **Kneser collar volume bound** (`PaperLib.FractionalSobolev.volume_add_ball_le_rpow_mul`, `PaperLib.FractionalSobolev.volume_add_ball_sdiff_le`): via the nearest-point contraction to `closure G` and `n`-dimensional Hausdorff measure scaling (`Kneser 1955`).
2. **Pointwise minimum principle & ball torsion lower bound** (`PaperLib.FractionalSobolev.nonneg_of_fracLaplacianPointwise_nonneg`, `PaperLib.FractionalSobolev.ball_torsion_lower_bound`, `PaperLib.FractionalSobolev.parallel_interior_lower_bound`).
3. **Smooth compactly supported `C³` antisymmetric barriers and linear-in-distance `(-Δ)^s` bounds** (`PaperLib.FractionalSobolev.nearBarrier`, `PaperLib.FractionalSobolev.farBarrier`, `PaperLib.FractionalSobolev.exists_nearBarrier_fracLap_bound`, `PaperLib.FractionalSobolev.exists_farBarrier_fracLap_bound`).
4. **Quantitative antisymmetric nonlocal Hopf lower bound** (`PaperLib.FractionalSobolev.antisymm_hopf_lower_bound`).

**Main declarations**

- `PaperLib.FractionalSobolev.volume_add_ball_le_rpow_mul`
- `PaperLib.FractionalSobolev.volume_add_ball_sdiff_le`
- `PaperLib.FractionalSobolev.nonneg_of_fracLaplacianPointwise_nonneg`
- `PaperLib.FractionalSobolev.ball_torsion_lower_bound`
- `PaperLib.FractionalSobolev.parallel_interior_lower_bound`
- `PaperLib.FractionalSobolev.unitBump4`
- `PaperLib.FractionalSobolev.scaledBump4`
- `PaperLib.FractionalSobolev.nearBarrier`
- `PaperLib.FractionalSobolev.farBarrier`
- `PaperLib.FractionalSobolev.exists_nearBarrier_fracLap_bound`
- `PaperLib.FractionalSobolev.exists_farBarrier_fracLap_bound`
- `PaperLib.FractionalSobolev.antisymm_hopf_lower_bound`

**Literature-linked results**

- *theorem, close match* — Direct Lean proofs under standard axioms of the Kneser collar volume estimate, interior ball-comparison lower bound for fractional torsion, and quantitative antisymmetric nonlocal Hopf barrier inequality. (3 declarations; Ciraolo, Dipierro, Poggesi et al. 2023)

**Sources**: [Ciraolo, Dipierro, Poggesi et al. 2023](https://doi.org/10.1090/tran/8837), *Symmetry and quantitative stability for the parallel surface fractional torsion problem*


### Geometric Preliminaries for Fractional Parallel-Surface Stability

`PaperLib.Analysis.FractionalSobolev.ParallelSurfaceGeometry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalSobolev/ParallelSurfaceGeometry.lean) · 8 public theorems · 3 definitions · 794 lines

This module provides the purely geometric tools for quantitative moving planes on parallel domains `Ω = G + B_R(0)`:

1. **Householder coordinate rotation** (`PaperLib.FractionalSobolev.orthoToFirstCoord`): maps any unit vector `e ∈ ℝⁿ` to `e₀ = EuclideanSpace.single 0 1`, intertwining `reflectPlane e lam` with `hyperplaneReflect lam`.
2. **`C¹` outward normal and exterior-ball rigidity** (`PaperLib.FractionalSobolev.c1_hasOutwardUnitNormalAt`, `PaperLib.FractionalSobolev.ext_ball_normal_eq_neg_inward_c1`): constructs inward/outward rays and boundary tangent curves from `HasCkHolderBoundary 1 0 r₀ M G`, and shows an exterior tangent ball to `G` at `q ∈ ∂G` determines the unique outward normal `-ν_in`.
3. **Purely geometric critical touching point** (`PaperLib.FractionalSobolev.interior_closure_eq_of_hasOutwardUnitNormal`, `PaperLib.FractionalSobolev.exists_critical_touching_point_geom`): for any bounded `C²` domain `Ω` with uniform interior ball radius `r_in`, shows `reflectPlane e (critLevel Ω e)` maps the critical cap into `Ω` and locates a critical touching point `p ∈ ∂Ω` (either internal boundary tangency or orthogonal-normal tangency) using only the `C²` exterior quadratic trap.

**Public declarations** (extracted from source; the module docstring lists none)

`orthoToFirstCoord`, `orthoToFirstCoord_apply_self`, `orthoToFirstCoord_apply_zero`, `orthoToFirstCoord_reflectPlane`, `orthoToFirstCoord_symm_hyperplaneReflect`, `c1_hasOutwardUnitNormalAt`, `ext_ball_normal_eq_neg_inward_c1`, `interior_closure_eq_of_hasOutwardUnitNormal`, `exists_critical_touching_point_geom`

**Literature-linked results**

- *theorem, close match* — Direct Lean proofs under standard axioms of coordinate-rotation reflection conjugacy, C1 outward normal geometry, and the critical moving-planes touching alternative. (3 declarations; Ciraolo, Dipierro, Poggesi et al. 2023)

**Sources**: [Ciraolo, Dipierro, Poggesi et al. 2023](https://doi.org/10.1090/tran/8837), *Symmetry and quantitative stability for the parallel surface fractional torsion problem*


### Fractional Parallel-Surface Torsion Stability via Quantitative Moving Planes

`PaperLib.Analysis.FractionalSobolev.ParallelSurfaceStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalSobolev/ParallelSurfaceStability.lean) · 3 public theorems · 0 definitions · 1,074 lines

This module completes the direct standard-axiom proof of the Ciraolo–Dipierro–Poggesi–Pollastro– Valdinoci fractional parallel-surface torsion stability theorem (Ciraolo, Dipierro, Poggesi, Pollastro, and Valdinoci, *Trans. Amer. Math. Soc.* **376** (2023), no. 5, 3515–3540, Thm. 1.2) without any `megatheorem` dependencies.

**Main Declarations**

- `PaperLib.FractionalSobolev.directional_weighted_sdiff_bound`: applies `antisymm_hopf_lower_bound` with `nearBarrier (R / 2)` (near-hyperplane and orthogonal-normal cases) and `farBarrier (R / 8)` (far-from-hyperplane case) to bound the weighted symmetric difference integral `∫_{(Ω \ Ω₁) ∩ (G + B_{R - ρ})} (⟪x, e⟫ - critLevel Ω e) ≤ C_dir ρ^{-s} L`.
- `PaperLib.FractionalSobolev.critLevel_gap_eq_weighted_sdiff`: exact barycenter identity relating `volume.real Ω * (-critLevel Ω (-e) - critLevel Ω e)` to the sum of the two opposite-direction weighted symmetric-difference integrals.
- `PaperLib.FractionalSobolev.ciraolo_parallel_surface_torsion_stability_aux`: combines the directional weighted symmetric-difference bound with the Kneser collar volume estimate `volume_add_ball_sdiff_le`, optimizes `ρ = L ^ (1 / (s + 1))`, and applies `ballDefect_le_of_critLevel_gap` (and `Metric.ballDefect_le_diam` for large `L`) to conclude `Metric.ballDefect (G + ball 0 R) ≤ C * (lipSeminormOn (frontier G) u) ^ (1 / (s + 2))`.

**Literature-linked results**

- *theorem, exact match* — Direct Lean proof under standard axioms of the Ciraolo-Dipierro-Poggesi-Pollastro-Valdinoci quantitative stability theorem for the parallel-surface fractional torsion problem. (3 declarations; Ciraolo, Dipierro, Poggesi et al. 2023)

**Sources**: [Ciraolo, Dipierro, Poggesi et al. 2023](https://doi.org/10.1090/tran/8837), *Symmetry and quantitative stability for the parallel surface fractional torsion problem*


### Pointwise Fractional Laplacian on Locally `C^{1,1}` Functions

`PaperLib.Analysis.FractionalSobolev.PointwiseC11` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalSobolev/PointwiseC11.lean) · 30 public theorems · 1 definitions · 686 lines

For a real normed space `E` and (for fractional integral calculus) a finite-dimensional real inner product space `E` with fractional order `0 < s < 1`, this module develops the pointwise theory of `TauCeti.RealFracSobolev.fracLaplacianPointwise` on locally `C^{1,1}` functions in `L_s(E)`:

1. **Local `C^{1,1}` regularity (`MeasureTheory.IsLocC11On`)**: functions differentiable on `Ω` whose Fr\'echet derivative `fderiv ℝ u` is locally Lipschitz on balls inside `Ω`, with algebraic closure, containment of `C^2` functions on open sets, isometry invariance (Mazur--Ulam), and the quadratic second-difference estimate `|u(x + h) + u(x - h) - 2 u(x)| ≤ 2 L ‖h‖²`.
2. **Integrability and Cauchy principal value equivalence**: for `u ∈ C^{1,1}_{\mathrm{loc}}(Ω) ∩ L_s(E)` (`0 < s < 1`) and `x ∈ Ω`, the symmetric second-difference kernel is integrable and `fracLaplacianPointwise s u x` equals the Cauchy principal value `lim_{ε → 0⁺} c_{n, 2s} ∫_{B(x, ε)ᶜ} (u(x) - u(y)) / ‖x - y‖^{n + 2s} dy`.
3. **Linearity, symmetries, scaling, exterior formula, and global minimum principle**: additivity, scalar linearity, translation/isometry equivariance, `r^{2s}` scaling homogeneity, the exterior kernel formula on vanishing balls, and the global strong minimum principle.

**Main declarations**

- `MeasureTheory.IsLocC11On`, `MeasureTheory.isLocC11On_iff`, `MeasureTheory.isLocC11On_const`, `MeasureTheory.IsLocC11On.isOpen`, `MeasureTheory.IsLocC11On.mono`, `MeasureTheory.IsLocC11On.add`, `MeasureTheory.IsLocC11On.sub`, `MeasureTheory.IsLocC11On.neg`, `MeasureTheory.IsLocC11On.const_mul`, `MeasureTheory.IsLocC11On.mul`, `MeasureTheory.IsLocC11On.continuousOn`, `MeasureTheory.IsLocC11On.of_contDiffOn_two`, `MeasureTheory.IsLocC11On.comp_isometryEquiv`, `MeasureTheory.abs_second_diff_le_of_lipschitzOn_fderiv`.
- `MeasureTheory.integrable_second_diff_of_isLocC11On`, `MeasureTheory.integrableOn_diff_compl_closedBall`, `MeasureTheory.tendsto_cauchyPV_fracLaplacianPointwise`.
- `MeasureTheory.fracLaplacianPointwise_add`, `MeasureTheory.fracLaplacianPointwise_sub`, `MeasureTheory.fracLaplacianPointwise_neg`, `MeasureTheory.fracLaplacianPointwise_const_mul`, `MeasureTheory.fracLaplacianPointwise_const`, `MeasureTheory.fracLaplacianPointwise_comp_add_right`, `MeasureTheory.fracLaplacianPointwise_comp_sub_right`, `MeasureTheory.fracLaplacianPointwise_comp_linearIsometryEquiv`, `MeasureTheory.fracLaplacianPointwise_comp_isometryEquiv`, `MeasureTheory.fracLaplacianPointwise_comp_smul`, `MeasureTheory.fracLaplacianPointwise_comp_inv_smul`, `MeasureTheory.fracLaplacianPointwise_eq_exterior_of_eq_zero_on_ball`, `MeasureTheory.fracLaplacianPointwise_nonpos_of_le`, `MeasureTheory.ae_eq_of_fracLaplacianPointwise_eq_zero_of_le`.

**Sources**: [Silvestre 2006](https://doi.org/10.1002/cpa.20153), *Regularity of the obstacle problem for a fractional power of the laplace operator*; [Kwaśnicki 2017](https://doi.org/10.1515/fca-2017-0002), *Ten Equivalent Definitions of the Fractional Laplace Operator*; [Bucur & Valdinoci 2016](https://doi.org/10.1007/978-3-319-28739-3), *Nonlocal Diffusion and Applications*; [Leoni 2023](https://doi.org/10.1090/gsm/229), *A First Course in Fractional Sobolev Spaces*


### Fractional Poisson Kernel, Weighted Tail Space, and Approximate Identity

`PaperLib.Analysis.FractionalSobolev.PoissonKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalSobolev/PoissonKernel.lean) · 44 public theorems · 5 definitions · 1,476 lines

For a finite-dimensional real inner product space `E` of dimension `n = Module.finrank ℝ E` and fractional order `0 < s < 1`, this module develops the weighted tail space `L_s(E)` and the Caffarelli--Silvestre fractional Poisson convolution extension `U(x, y) = (P_y^s * g)(x)`:

1. **Weighted tail space `MemWeightedLs s g`**: consists of Lebesgue measurable functions `g : E → ℝ` satisfying `∫ x, |g x| / (1 + ‖x‖^{n + 2s}) < ∞`, with norm `weightedLsNorm s g`. We establish local integrability (`0 < s`), vector-space and lattice closure properties, inclusion of bounded measurable functions and of every Lebesgue space `L^p(E)` (`1 ≤ p ≤ ∞`), and domain-authentic nontrivial witnesses separating `L_s(E)` from `L^2(E)` and from `L^0(E)`.
2. **Fractional Poisson kernel `fracPoissonKernel s y` and exact constant identities**: `P_y^s(x) = p_{n, s} y^{2s} / (‖x‖² + y²)^{(n + 2s) / 2}` with `p_{n, s} = Γ(n / 2 + s) / (π^{n / 2} Γ(s))`. Using Gamma subordination of Gaussians and Tonelli's theorem, we prove the exact mass-one normalization `∫ x, P_y^s(x) dx = 1` for all `s > 0, y > 0`, the classical half-order identity `p_{1, 1 / 2} = π⁻¹`, the Gamma-reflection formula `fractionalKernelConst_two_mul_eq_paper_const`, the boundary-flux ratio `two_mul_mul_fracPoissonConst_div_fractionalKernelConst`, and the exact Fourier--Gagliardo proportionality identity `gagliardoConst E s = ENNReal.ofReal (2 / fractionalKernelConst n (2s))` via `fourier_gaussian_innerProductSpace`.
3. **Caffarelli--Silvestre Poisson extension `csPoissonExtension s g` and trace recovery**: pointwise tail bounds for `P_y^s(x - z)`, absolute integrability for all `g ∈ L_s(E)` and `y > 0`, `L^1_{\mathrm{loc}}` approximate-identity convergence `(P_y^s * g) → g` on every ball as `y → 0⁺`, and uniqueness of the boundary trace (`ae_eq_zero_of_csPoissonExtension_eq_zero`).

**Main declarations**

- `TauCeti.RealFracSobolev.MemWeightedLs`, `TauCeti.RealFracSobolev.memWeightedLs_iff`, `TauCeti.RealFracSobolev.MemWeightedLs.locallyIntegrable`, `TauCeti.RealFracSobolev.MemWeightedLs.of_bounded`, `TauCeti.RealFracSobolev.memWeightedLs_of_memLp`, `TauCeti.RealFracSobolev.exists_memWeightedLs_not_memLp`, `TauCeti.RealFracSobolev.not_memWeightedLs_one_add_norm_rpow`, `TauCeti.RealFracSobolev.weightedLsNorm`, `TauCeti.RealFracSobolev.weightedLsNorm_def`: weighted tail space `L_s(E)`, embeddings, witnesses, and weighted `L^1` norm.
- `TauCeti.RealFracSobolev.fracPoissonConst`, `TauCeti.RealFracSobolev.fracPoissonConst_pos`, `TauCeti.RealFracSobolev.fracPoissonConst_one_half_one`, `TauCeti.RealFracSobolev.fracPoissonKernel`, `TauCeti.RealFracSobolev.fracPoissonKernel_scaling`, `TauCeti.RealFracSobolev.integral_fracPoissonKernel`: fractional Poisson kernel, scaling invariance, and mass-one normalization.
- `TauCeti.RealFracSobolev.fractionalKernelConst_two_mul_eq_paper_const`, `TauCeti.RealFracSobolev.two_mul_mul_fracPoissonConst_div_fractionalKernelConst`, `TauCeti.RealFracSobolev.gagliardoConst_eq_two_div_fractionalKernelConst`: exact Gamma identities for `MeasureTheory.fractionalKernelConst` and `gagliardoConst`.
- `TauCeti.RealFracSobolev.csPoissonExtension`, `TauCeti.RealFracSobolev.integrable_fracPoissonKernel_mul`, `TauCeti.RealFracSobolev.tendsto_setIntegral_norm_csPoissonExtension_sub`, `TauCeti.RealFracSobolev.ae_eq_zero_of_csPoissonExtension_eq_zero`: Caffarelli--Silvestre convolution extension, `L^1_{\mathrm{loc}}` convergence, and trace uniqueness.

**Sources**: [Caffarelli & Silvestre 2007](https://doi.org/10.1080/03605300600987306), *An Extension Problem Related to the Fractional Laplacian*; [Bucur 2016](https://doi.org/10.3934/cpaa.2016.15.657), *Some observations on the Green function for the ball in the fractional Laplace framework*; [Bogdan 1999](https://doi.org/10.4064/sm-133-1-53-92), *Potential theory for the α-stable Schrödinger operator on bounded Lipschitz domains*; [Bucur & Valdinoci 2016](https://doi.org/10.1007/978-3-319-28739-3), *Nonlocal Diffusion and Applications*; [Stein 1971](https://doi.org/10.1515/9781400883882), *Singular Integrals and Differentiability Properties of Functions*


### Fractional Pólya–Szegő Inequality and Radial Strauss-Type Pointwise Decay

`PaperLib.Analysis.FractionalSobolev.PolyaSzego` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalSobolev/PolyaSzego.lean) · 24 public theorems · 3 definitions · 930 lines

For a finite-dimensional real inner product space `E` of dimension `N = Module.finrank ℝ E` and fractional order `0 < s < 1`, this module establishes the symmetric decreasing (Schwarz) rearrangement on `PaperLib.RealFracSobolev E s`, the fractional Pólya–Szegő seminorm and norm inequalities, the Hardy–Littlewood rearrangement inequality against singular radial power weights, and radial Strauss-type `L^q` pointwise decay estimates.

**Main declarations**

- `TauCeti.RealFracSobolev.symmRearrFun`, `TauCeti.RealFracSobolev.symmRearrFun_def`, `TauCeti.RealFracSobolev.symmRearrFun_apply`, `TauCeti.RealFracSobolev.measurable_symmRearrFun`, `TauCeti.RealFracSobolev.symmRearrFun_nonneg`, `TauCeti.RealFracSobolev.symmRearrFun_eq_of_norm_eq`, `TauCeti.RealFracSobolev.symmRearrFun_le_of_norm_le_of_ne_zero`, `TauCeti.RealFracSobolev.symmRearrFun_le_of_norm_le`, `TauCeti.RealFracSobolev.eLpNorm_symmRearrFun`, `TauCeti.RealFracSobolev.memLp_symmRearrFun_iff`, `TauCeti.RealFracSobolev.memLp_two_symmRearrFun`, `TauCeti.RealFracSobolev.lintegral_norm_rpow_mul_symmRearrFun_le`, `TauCeti.RealFracSobolev.integral_norm_rpow_mul_symmRearrFun_le`: pointwise symmetric decreasing rearrangement of `|u.toLp|`, radiality, monotonicity, `L^p` norm preservation, and Hardy–Littlewood increase of singular radial power integrals.
- `TauCeti.RealFracSobolev.symmRearr`, `TauCeti.RealFracSobolev.symmRearr_toLp`, `TauCeti.RealFracSobolev.symmRearr_toLp_ae`, `TauCeti.RealFracSobolev.norm_symmRearr_toLp`, `TauCeti.RealFracSobolev.fracSeminormSq_symmRearr_le`, `TauCeti.RealFracSobolev.norm_symmRearr_le`: bundled symmetric decreasing rearrangement in `RealFracSobolev E s` (`0 < s < 1`) and fractional Pólya–Szegő inequality `[u*]_{H^s}² ≤ [u]_{H^s}²`.
- `TauCeti.RealFracSobolev.rpow_mul_volume_ball_le_integral_rpow`, `TauCeti.RealFracSobolev.exists_radial_decay_of_memLp`, `TauCeti.RealFracSobolev.symmRearrFun_sq_mul_volume_ball_le`, `TauCeti.RealFracSobolev.exists_radial_decay_symmRearrFun`: radial Strauss-type `L^q` ball-volume and power-law decay bounds and specialization to `symmRearrFun u`.
- `TauCeti.RealFracSobolev.exists_nonzero_symmRearr_fin2`: domain-authentic non-vacuity witness on `EuclideanSpace ℝ (Fin 2)`.

**Sources**: [Almgren & Lieb 1989](https://doi.org/10.1090/s0894-0347-1989-1002633-4), *Symmetric Decreasing Rearrangement Is Sometimes Continuous*; [Haberl, Schuster & Xiao 2011](https://doi.org/10.1007/s00208-011-0640-9), *An asymmetric affine Pólya-Szegö principle*; [Frank, Lenzmann & Silvestre 2015](https://doi.org/10.1002/cpa.21591), *Uniqueness of Radial Solutions for the Fractional Laplacian*; [Lieb & Loss 2001](https://doi.org/10.1090/gsm/014), *Analysis*; [Leoni 2023](https://doi.org/10.1090/gsm/229), *A First Course in Fractional Sobolev Spaces*


### Real-Valued Hilbert Transform, Half-Laplacian on `H¹(ℝ)`, and Schur's Test

`PaperLib.Analysis.FractionalSobolev.RealHilbertTransform` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalSobolev/RealHilbertTransform.lean) · 26 public theorems · 7 definitions · 737 lines

This module develops the real-valued `L²(ℝ)` Hilbert transform, its isometric lift to whole-line Sobolev spaces `W^{k,2}(ℝ)`, the one-dimensional half-Laplacian `(-Δ)^{1/2} = H ∘ ∂_x` bridging `W1p` (`H¹(ℝ)`) with `RealFracSobolev ℝ (1 / 2)` (`H^{1/2}(ℝ)`), and the universe-polymorphic bilinear `L²` Schur test on `σ`-finite product measure spaces.

**Main declarations**

- `MeasureTheory.realHilbertTransform`, `MeasureTheory.realHilbertTransformCLM`: isometric equivalence `H : L²(ℝ) ≃ₗᵢ[ℝ] L²(ℝ)` with Fourier symbol `-i sgn(ξ)`, anti-involution `H² = -id`, skew-adjointness, off-support kernel `(π(x - y))⁻¹`, and translation/dilation/reflection laws.
- `MeasureTheory.wkpHilbertTransform`: isometric Sobolev lift `W^{k,2}(ℝ) →L[ℝ] W^{k,2}(ℝ)` commuting with weak spatial differentiation.
- `MeasureTheory.fracDerivOne1D`: the 1D fractional derivative `H ∘ ∂_x : H¹(ℝ) →L[ℝ] L²(ℝ)` with Fourier symbol `2π|ξ|` and exact `H^{1/2}(ℝ)` Dirichlet-form pairing.
- `MeasureTheory.abs_integral_bilin_le_of_lintegral_schur`, `MeasureTheory.abs_integral_bilin_le_of_schur`: universe-polymorphic bilinear `L²` Schur test.

**Sources**: [King 2009](https://doi.org/10.1017/cbo9780511735271), *Hilbert Transforms*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Stein 1971](https://doi.org/10.1515/9781400883882), *Singular Integrals and Differentiability Properties of Functions*; [Wiener & Paley 1934](https://doi.org/10.1090/coll/019), *Fourier Transforms in the Complex Domain*


### Real Bessel-Potential Hilbert Spaces and the $H^2 \to L^2$ Laplacian

`PaperLib.Analysis.FractionalSobolev.RealSobolev` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalSobolev/RealSobolev.lean) · 33 public theorems · 10 definitions · 917 lines

Constructs the real-valued Bessel-potential Hilbert space `PaperLib.BesselPotentialSpace.realSubmodule E s` as a closed real submodule of Mathlib's `H^{s}(E) = BesselPotentialSpace E ℂ s 2`, bridges it to `Lp ℝ 2 volume`, `TemperedDistribution.realSobolevSubmodule E s 2`, and real Schwartz functions `𝓢(E, ℝ)`, establishes Plancherel weight identities on `H^{s}(E)` (especially `H^{2}(E)`), and constructs the bounded Laplacian operators `PaperLib.BesselPotentialSpace.laplacianCLM : H^{2}(E) →L[ℂ] Lp ℂ 2 volume` and `PaperLib.BesselPotentialSpace.realLaplacianCLM : realSubmodule E 2 →L[ℝ] Lp ℝ 2 volume` via `TemperedDistribution.besselPotential_two_eq_sub_laplacian`.

**Main definitions**

- `PaperLib.BesselPotentialSpace.realSubmodule`, `PaperLib.BesselPotentialSpace.instInnerProductSpaceRealSubmodule`, `PaperLib.BesselPotentialSpace.instCompleteSpaceRealSubmodule`: closed real Bessel-potential Hilbert subspace `H_ℝ^s(E) ⊆ H^{s}(E)`.
- `PaperLib.BesselPotentialSpace.realInclusion`, `PaperLib.BesselPotentialSpace.realToLpCLM`, `PaperLib.BesselPotentialSpace.realZeroEquivLp`, `PaperLib.BesselPotentialSpace.realSobolevEquiv`: real Sobolev inclusion, physical `L²(E; ℝ)` embedding, and equivalences with `Lp ℝ 2 volume` and `TemperedDistribution.realSobolevSubmodule E s 2`.
- `PaperLib.SchwartzMap.toRealBesselCLM`, `PaperLib.SchwartzMap.stdRealGaussian`, `PaperLib.BesselPotentialSpace.realGaussian`, `PaperLib.BesselPotentialSpace.instNontrivialRealSubmodule`: real Schwartz embedding and standard Gaussian inhabitant.
- `PaperLib.BesselPotentialSpace.laplacianCLM`, `PaperLib.BesselPotentialSpace.realLaplacianCLM`: continuous `H² → L²` Laplacian operators.

**Main results**

- `PaperLib.BesselPotentialSpace.mem_realSubmodule_iff`, `PaperLib.BesselPotentialSpace.isClosed_realSubmodule`, `PaperLib.BesselPotentialSpace.inner_realSubmodule_apply`, `PaperLib.BesselPotentialSpace.coe_realInclusion`, `PaperLib.BesselPotentialSpace.norm_realInclusion_apply_le`: characterization, closedness, and contractive inclusion properties of `H_ℝ^s(E)`.
- `PaperLib.BesselPotentialSpace.coe_toLp_of_nonneg_realSubmodule`, `PaperLib.BesselPotentialSpace.ofReal_compLp_realToLpCLM`, `PaperLib.BesselPotentialSpace.toDistr_realToLpCLM`, `PaperLib.BesselPotentialSpace.realToLpCLM_injective`, `PaperLib.BesselPotentialSpace.norm_realToLpCLM_le`, `PaperLib.BesselPotentialSpace.realZeroEquivLp_apply`, `PaperLib.BesselPotentialSpace.coe_realSobolevEquiv`, `PaperLib.BesselPotentialSpace.realToLpCLM_realSobolevEquiv`, `PaperLib.BesselPotentialSpace.realSobolevEquiv_symm_apply`: physical `L²(E; ℝ)` representations and distributional Sobolev equivalence for `s ≥ 0`.
- `PaperLib.SchwartzMap.coe_toRealBesselCLM`, `PaperLib.SchwartzMap.toDistr_toRealBesselCLM`, `PaperLib.SchwartzMap.realToLpCLM_toRealBesselCLM`, `PaperLib.SchwartzMap.stdRealGaussian_apply`, `PaperLib.SchwartzMap.postcompCLM_ofRealCLM_stdRealGaussian`, `PaperLib.BesselPotentialSpace.realGaussian_ne_zero`: real Schwartz embeddings and nonvanishing of the real Gaussian.
- `PaperLib.BesselPotentialSpace.coeFn_fourier_toLp_of_nonneg`, `PaperLib.BesselPotentialSpace.norm_eq_eLpNorm_fourier_of_nonneg`, `PaperLib.BesselPotentialSpace.norm_two_eq_eLpNorm_fourier`: Plancherel Fourier-weight characterization of the `H^s` and `H^2` norms.
- `PaperLib.BesselPotentialSpace.laplacianCLM_apply`, `PaperLib.BesselPotentialSpace.toDistr_laplacianCLM`, `PaperLib.BesselPotentialSpace.coeFn_fourier_laplacianCLM`, `PaperLib.BesselPotentialSpace.laplacianCLM_toBesselPotentialSpaceCLM`, `PaperLib.BesselPotentialSpace.realLaplacianCLM_apply`, `PaperLib.BesselPotentialSpace.ofReal_compLp_realLaplacianCLM`, `PaperLib.BesselPotentialSpace.toDistr_realLaplacianCLM`, `PaperLib.BesselPotentialSpace.inner_realToLp_realLaplacianCLM_nonpos`: distributional and Fourier characterizations of `Δ : H² → L²` and its nonpositivity in `L²`.

**Literature-linked results**

- *theorem, close match* — Proves completeness, physical L^2(E; R) representation, equivalence with real distributional Sobolev spaces, Plancherel Fourier-weight norm identities, and boundedness, Fourier symbol, and L^2-dissipativity of the H^2 -> L^2 Laplacian operators. (33 declarations; Aronszajn & Smith 1961; Triebel 1983)

**Sources**: [Adams & Hedberg 1996](https://doi.org/10.1007/978-3-662-03282-4), *Function Spaces and Potential Theory*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1230-8), *Modern Fourier Analysis*; [Aronszajn & Smith 1961](https://doi.org/10.5802/aif.116), *Theory of Bessel potentials. I*; [Triebel 1983](https://doi.org/10.1007/978-3-0346-0416-1), *Theory of Function Spaces*


### Real Fractional Sobolev Hilbert Spaces

`PaperLib.Analysis.FractionalSobolev.RealSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalSobolev/RealSpace.lean) · 75 public theorems · 13 definitions · 1,154 lines

Flags: 1 formalization caveat

For a finite-dimensional real inner product space `E` and order `s : ℝ`, `PaperLib.RealFracSobolev` is the real fractional Sobolev Hilbert space built on `TemperedDistribution.realSobolevSubmodule`, namely real `L²` functions whose complexification lies in Mathlib's `H^{s,2}(E, ℂ)`.

**Main declarations**

- `PaperLib.RealFracSobolev`, `PaperLib.RealFracSobolev.toRealSobolevSubmoduleEquiv`, `PaperLib.RealFracSobolev.toBessel`, `PaperLib.RealFracSobolev.fourierLp`: carrier, equivalence with `realSobolevSubmodule`, Bessel embedding, and `L²` Fourier transform.
- `PaperLib.RealFracSobolev.fourier_toBessel_toLp_ae`, `PaperLib.RealFracSobolev.memSobolev_iff_memLp_japaneseBracket_smul_fourier`, `PaperLib.RealFracSobolev.memSobolev_iff_memLp_rpow_smul_fourier`: Fourier-weight characterizations of real `H^{s,2}` membership.
- `PaperLib.RealFracSobolev.weightedFourier`, `PaperLib.RealFracSobolev.fracDirichletForm`, `PaperLib.RealFracSobolev.fracSeminormSq`, `PaperLib.RealFracSobolev.fracDirichletForm_eq_integral`, `PaperLib.RealFracSobolev.fracSeminormSq_eq_integral`: homogeneous fractional Dirichlet bilinear form and seminorm.
- `PaperLib.RealFracSobolev.instInnerProductSpace`, `PaperLib.RealFracSobolev.instCompleteSpace`, `PaperLib.RealFracSobolev.norm_toBessel_le`, `PaperLib.RealFracSobolev.norm_le_norm_toBessel`, `PaperLib.RealFracSobolev.toLpCLM`, `PaperLib.RealFracSobolev.toBesselCLM`, `PaperLib.RealFracSobolev.weightedFourierCLM`: real Hilbert space structure, completeness, Bessel norm equivalence, and continuous linear maps.
- `PaperLib.RealFracSobolev.ofCompactSupport`, `PaperLib.RealFracSobolev.exists_nonzero_supported_in_open`, `PaperLib.RealFracSobolev.exists_weak_tendsto_subseq`, `PaperLib.RealFracSobolev.tendsto_fracSeminormSq_sub_of_weak`, `PaperLib.RealFracSobolev.tendsto_toLp_norm_sq_sub_of_weak`, `PaperLib.RealFracSobolev.tendsto_setIntegral_sq_sub_zero_of_weak`, `PaperLib.RealFracSobolev.exists_subseq_ae_tendsto_of_weak`: compactly supported elements, nontriviality, weak compactness, splitting, and Rellich compactness.

**Sources**: [Di Nezza, Palatucci & Valdinoci 2011](https://doi.org/10.1016/j.bulsci.2011.12.004), *Hitchhiker's guide to the fractional Sobolev spaces*; [Kwaśnicki 2017](https://doi.org/10.1515/fca-2017-0002), *Ten Equivalent Definitions of the Fractional Laplace Operator*; [Leoni 2023](https://doi.org/10.1090/gsm/229), *A First Course in Fractional Sobolev Spaces*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*


### Convolution Gradient Regularity and Decay for the Fractional Resolvent

`PaperLib.Analysis.FractionalSobolev.ResolventGradient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalSobolev/ResolventGradient.lean) · 5 public theorems · 0 definitions · 795 lines

Let `E` be a finite-dimensional real inner product space of dimension `N = Module.finrank ℝ E` equipped with Lebesgue measure, and let `1 / 2 < s < 1`, `2 * s < N`, and `0 < η`. Building on `PaperLib.Analysis.FractionalSobolev.ResolventKernelDeriv`, this module establishes `C¹(E \ {0})` differentiability, continuity of the gradient, and exterior `O(‖x‖^{-N - 1})` gradient decay for fractional resolvent convolutions `fracResolventConv s η f`:

1. **Pointwise `C¹` differentiability away from `0`**: for `f ∈ L¹(E)` with `|f y| ≤ M` a.e. outside `ball 0 r₀` (`r₀ < ‖x‖`), `fracResolventConv s η f` is Fréchet differentiable at `x` with `fderiv ℝ (fracResolventConv s η f) x = ∫ y, f y • fderiv ℝ (fracResolventKernel s η) (x - y)`.
2. **`C¹(E \ {0})` continuity**: if `f ∈ L¹(E)` is locally essentially bounded outside every ball around `0`, then `fderiv ℝ (fracResolventConv s η f)` is continuous on `{0}ᶜ`.
3. **Exterior `O(‖x‖^{-N - 1})` gradient decay**: if `|f y| ≤ C_f * ‖y‖^{-N - 1}` a.e. for `r₀ ≤ ‖y‖` (`r₀ > 0`), then `‖fderiv ℝ (fracResolventConv s η f) x‖ ≤ C * ‖x‖^{-N - 1}` for all `2 * r₀ ≤ ‖x‖`.

**Main declarations**

- `TauCeti.RealFracSobolev.hasFDerivAt_fracResolventConv_of_integrable`, `TauCeti.RealFracSobolev.differentiableAt_fracResolventConv_of_integrable`, `TauCeti.RealFracSobolev.fderiv_fracResolventConv_of_integrable`, `TauCeti.RealFracSobolev.continuousOn_fderiv_fracResolventConv_of_integrable`, `TauCeti.RealFracSobolev.exists_norm_fderiv_fracResolventConv_le_rpow`.

**Sources**: [Schilling, Song & Vondracek 2012](https://doi.org/10.1515/9783110269338), *Bernstein Functions*; [Kwaśnicki 2017](https://doi.org/10.1515/fca-2017-0002), *Ten Equivalent Definitions of the Fractional Laplace Operator*; [Pazy 1983](https://doi.org/10.1007/978-1-4612-5561-1), *Semigroups of Linear Operators and Applications to Partial Differential Equations*; [Yosida 1965](https://doi.org/10.1007/978-3-642-52814-9), *Functional Analysis*; [Bogdan, Byczkowski, Kulczycki et al. 2009](https://doi.org/10.1007/978-3-642-02141-1), *Potential Analysis of Stable Processes and its Extensions*


### Subordinated Fractional Heat and Resolvent Kernels on Fractional Sobolev Spaces

`PaperLib.Analysis.FractionalSobolev.ResolventKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalSobolev/ResolventKernel.lean) · 32 public theorems · 3 definitions · 1,265 lines

Flags: 2 formalization caveats

Let `E` be a finite-dimensional real inner product space of dimension `N = Module.finrank ℝ E` equipped with Lebesgue measure, and let `0 < s < 1` and `η > 0`.

**Main declarations**

- `TauCeti.RealFracSobolev.fracSubordinatorMeasure`, `TauCeti.RealFracSobolev.fracSubordinatorMeasure_def`, `TauCeti.RealFracSobolev.isFiniteMeasure_fracSubordinatorMeasure`, `TauCeti.RealFracSobolev.isProbabilityMeasure_fracSubordinatorMeasure`, `TauCeti.RealFracSobolev.laplaceTransform_fracSubordinatorMeasure`, `TauCeti.RealFracSobolev.fracSubordinatorMeasure_tail_le`, `TauCeti.RealFracSobolev.lintegral_enorm_rpow_neg_fracSubordinatorMeasure`, `TauCeti.RealFracSobolev.fracSubordinatorMeasure_singleton_zero`, `TauCeti.RealFracSobolev.lintegral_rpow_neg_fracSubordinatorMeasure_eq`, `TauCeti.RealFracSobolev.lintegral_rpow_neg_fracSubordinatorMeasure_le`: `s`-stable subordinator measure `μ_{s,t}`, Laplace transform, Pareto tail bound, exact negative-moment identities and bounds, and atomlessness at `0`.
- `TauCeti.RealFracSobolev.fracHeatKernel`, `TauCeti.RealFracSobolev.fracHeatKernel_def`, `TauCeti.RealFracSobolev.fracHeatKernel_of_pos`, `TauCeti.RealFracSobolev.fracHeatKernel_of_not_pos`, `TauCeti.RealFracSobolev.fracHeatKernel_neg`, `TauCeti.RealFracSobolev.fracHeatKernel_nonneg`, `TauCeti.RealFracSobolev.fracHeatKernel_pos`, `TauCeti.RealFracSobolev.exists_fracHeatKernel_onDiag_le`, `TauCeti.RealFracSobolev.exists_fracHeatKernel_tail_le`, `TauCeti.RealFracSobolev.integrable_fracHeatKernel`, `TauCeti.RealFracSobolev.integral_fracHeatKernel`: subordinated fractional heat kernel with `_def`, `_of_pos`, symmetry, strict positivity, on-diagonal and polynomial tail bounds, and unit `L¹` mass.
- `TauCeti.RealFracSobolev.fracResolventKernel`, `TauCeti.RealFracSobolev.fracResolventKernel_def`, `TauCeti.RealFracSobolev.fracResolventKernel_of_pos`, `TauCeti.RealFracSobolev.fracResolventKernel_of_not_pos`, `TauCeti.RealFracSobolev.fracResolventKernel_neg`, `TauCeti.RealFracSobolev.fracResolventKernel_nonneg`, `TauCeti.RealFracSobolev.fracResolventKernel_pos`, `TauCeti.RealFracSobolev.exists_fracResolventKernel_tail_le`, `TauCeti.RealFracSobolev.tendsto_fracResolventKernel_cobounded_zero`, `TauCeti.RealFracSobolev.exists_pos_le_fracResolventKernel_closedBall`, `TauCeti.RealFracSobolev.exists_pos_ae_le_fracResolventKernel_closedBall`, `TauCeti.RealFracSobolev.exists_fracResolventKernel_riesz_le`, `TauCeti.RealFracSobolev.integrable_fracResolventKernel`, `TauCeti.RealFracSobolev.integral_fracResolventKernel`, `TauCeti.RealFracSobolev.memLp_fracResolventKernel`: subordinated fractional resolvent kernel with `_def`, `_of_pos`, symmetry, strict positivity and uniform compact-ball lower bounds, tail and Riesz singular upper bounds, vanishing at infinity, exact `L¹` mass `η⁻¹`, and `L^q` integrability for `1 ≤ q < N / (N - 2s)`.

**Sources**: [Schilling, Song & Vondracek 2012](https://doi.org/10.1515/9783110269338), *Bernstein Functions*; [Bogdan 1999](https://doi.org/10.4064/sm-133-1-53-92), *Potential theory for the α-stable Schrödinger operator on bounded Lipschitz domains*; [Kwaśnicki 2017](https://doi.org/10.1515/fca-2017-0002), *Ten Equivalent Definitions of the Fractional Laplace Operator*; [Bogdan, Byczkowski, Kulczycki et al. 2009](https://doi.org/10.1007/978-3-642-02141-1), *Potential Analysis of Stable Processes and its Extensions*; [Pazy 1983](https://doi.org/10.1007/978-1-4612-5561-1), *Semigroups of Linear Operators and Applications to Partial Differential Equations*


### First-Order Gradient Regularity and Bounds for the Fractional Heat and Resolvent Kernels

`PaperLib.Analysis.FractionalSobolev.ResolventKernelDeriv` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalSobolev/ResolventKernelDeriv.lean) · 15 public theorems · 0 definitions · 1,007 lines

Let `E` be a finite-dimensional real inner product space of dimension `N = Module.finrank ℝ E` equipped with Lebesgue measure, and let `0 < s < 1` and `0 < η`. This module establishes `C¹` regularity away from the origin, sharp gradient bounds, and global `L¹` gradient integrability when `1 / 2 < s < 1` for the Gaussian heat kernel `TauCeti.heatKernel`, the subordinated heat kernel `fracHeatKernel s t`, and the fractional resolvent kernel `fracResolventKernel s η`:

1. **Heat kernel first derivative**: exact Fréchet derivative `fderiv ℝ (TauCeti.heatKernel u) x = (-(2 * u)⁻¹ * TauCeti.heatKernel u x) • innerSL ℝ x`, exact operator norm `(2 * u)⁻¹ * ‖x‖ * TauCeti.heatKernel u x`, off-diagonal polynomial bounds `O(‖x‖^{-N - 1 - 2α} u^α)` for `α ≥ 0`, and on-diagonal bound `O(u^{-(N + 1) / 2})`.
2. **Fractional heat and resolvent kernel gradients**: `C¹(E \ {0})` differentiability of `fracHeatKernel s t` and `fracResolventKernel s η`, continuity of `fderiv` on `{0}ᶜ`, off-diagonal tail bound `O(‖x‖^{-N - 2s - 1})`, Riesz singular bound `O(‖x‖^{2s - 1 - N})` for `2s < N + 1`, and global `L¹(E)` integrability of `fderiv ℝ (fracResolventKernel s η)` when `1 / 2 < s < 1`.

**Main declarations**

- `TauCeti.RealFracSobolev.hasFDerivAt_heatKernel`, `TauCeti.RealFracSobolev.fderiv_heatKernel`, `TauCeti.RealFracSobolev.norm_fderiv_heatKernel`, `TauCeti.RealFracSobolev.norm_fderiv_heatKernel_le_rpow_mul_norm_rpow`, `TauCeti.RealFracSobolev.norm_fderiv_heatKernel_onDiag_le`.
- `TauCeti.RealFracSobolev.hasFDerivAt_fracHeatKernel`, `TauCeti.RealFracSobolev.norm_fderiv_fracHeatKernel_tail_le`, `TauCeti.RealFracSobolev.norm_fderiv_fracHeatKernel_onDiag_le`.
- `TauCeti.RealFracSobolev.hasFDerivAt_fracResolventKernel`, `TauCeti.RealFracSobolev.differentiableAt_fracResolventKernel`, `TauCeti.RealFracSobolev.continuousOn_fderiv_fracResolventKernel`, `TauCeti.RealFracSobolev.exists_norm_fderiv_fracResolventKernel_tail_le`, `TauCeti.RealFracSobolev.exists_norm_fderiv_fracResolventKernel_riesz_le`, `TauCeti.RealFracSobolev.integrable_fderiv_fracResolventKernel`, `TauCeti.RealFracSobolev.integrable_norm_fderiv_fracResolventKernel`.

**Sources**: [Schilling, Song & Vondracek 2012](https://doi.org/10.1515/9783110269338), *Bernstein Functions*; [Bogdan 1999](https://doi.org/10.4064/sm-133-1-53-92), *Potential theory for the α-stable Schrödinger operator on bounded Lipschitz domains*; [Bogdan, Byczkowski, Kulczycki et al. 2009](https://doi.org/10.1007/978-3-642-02141-1), *Potential Analysis of Stable Processes and its Extensions*; [Stein 1971](https://doi.org/10.1515/9781400883882), *Singular Integrals and Differentiability Properties of Functions*


### Fractional Resolvent Fourier Multiplier, Weak Comparison, and Convolution Decay

`PaperLib.Analysis.FractionalSobolev.ResolventPDE` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalSobolev/ResolventPDE.lean) · 35 public theorems · 5 definitions · 1,473 lines

Let `E` be a finite-dimensional real inner product space of dimension `N = Module.finrank ℝ E` equipped with Lebesgue measure, and let `0 < s < 1` and `0 < η`. This module develops the Fourier-multiplier representation, weak elliptic PDE theory, weak subsolution comparison principles, Young `L^p`--`L^r` convolution regularity, `C₀(E)` continuity, and uniform cobounded decay for `fracHeatKernel s t` and `fracResolventKernel s η` on `PaperLib.RealFracSobolev E s`:

1. **Parameter monotonicity and Fourier symbols**: `fracResolventKernel_anti_right` proves `G_{s,η₂}(x) ≤ G_{s,η₁}(x)` for `0 < η₁ ≤ η₂`, and Fubini's theorem gives `𝓕 (fracHeatKernel s t) ξ = exp (-t (2π ‖ξ‖)^{2s})` and `𝓕 (fracResolventKernel s η) ξ = ((2π ‖ξ‖)^{2s} + η)⁻¹`.
2. **Weak resolvent operator and `H^{2s}` regularity**: `fracResolvent s η : Lp ℝ 2 volume →L[ℝ] RealFracSobolev E s` (with `H^{2s}` lift `fracResolventTwoS`) agrees a.e. with `fracResolventConv s η f`, preserves positivity, and uniquely solves `u.fracDirichletForm v + η * ⟪u.toLp, v.toLp⟫_ℝ = ⟪f, v.toLp⟫_ℝ` (`eq_fracResolvent_iff`).
3. **Weak subsolution comparison and exterior decay**: duality testing against `fracResolvent s η (indicatorConstLp 2 hA hA_fin.ne 1) ≥ 0` proves `u.toLp ≤ᵐ[volume] fracResolventConv s η f` for every `f ∈ L^p(E)` (`1 ≤ p ≤ ∞`) without requiring `f ∈ L²(E)` or `2s < N`, yielding `O(‖x‖^{-N - 2s})` exterior decay for `L¹` sources.
4. **Young bounds, `C₀(E)` continuity, and uniform cobounded decay**: for `2s < N`, Young's inequality bounds `fracResolventConv s η f` in `L^r`, and for `N / (2s) < m < ∞`, Hölder's inequality and `LocallyCompact` density give continuity and uniform cobounded decay (`η_a ≥ η₀`).

**Main declarations**

- `TauCeti.RealFracSobolev.fracResolventKernel_anti_right`, `TauCeti.RealFracSobolev.eLpNorm_one_fracResolventKernel`, `TauCeti.RealFracSobolev.fourier_fracHeatKernel`, `TauCeti.RealFracSobolev.fourier_fracResolventKernel`.
- `TauCeti.RealFracSobolev.fracResolventConv`, `TauCeti.RealFracSobolev.fracResolvent`, `TauCeti.RealFracSobolev.fracResolventTwoS`, `TauCeti.RealFracSobolev.fracResolvent_toLp_ae`, `TauCeti.RealFracSobolev.fourierLp_fracResolvent_ae`, `TauCeti.RealFracSobolev.fracDirichletForm_fracResolvent_add_inner`, `TauCeti.RealFracSobolev.eq_fracResolvent_iff`.
- `TauCeti.RealFracSobolev.fracResolvent_le_conv_of_subsolution_bdd`, `TauCeti.RealFracSobolev.fracResolvent_le_conv_of_subsolution`, `TauCeti.RealFracSobolev.fracResolvent_le_of_subsolution`, `TauCeti.RealFracSobolev.fracResolventConv_le_rpow_of_ae_zero_compl_closedBall`, `TauCeti.RealFracSobolev.exists_ae_le_rpow_of_subsolution_closedBall`.
- `TauCeti.RealFracSobolev.eLpNorm_fracResolventConv_le_inv_mul`, `TauCeti.RealFracSobolev.eLpNorm_fracResolventConv_le`, `TauCeti.RealFracSobolev.memLp_fracResolventConv`, `TauCeti.RealFracSobolev.abs_fracResolventConv_le`, `TauCeti.RealFracSobolev.eLpNorm_fracResolventConv_top_le`, `TauCeti.RealFracSobolev.continuous_fracResolventConv`, `TauCeti.RealFracSobolev.tendsto_conv_fracResolventKernel_cobounded_zero`, `TauCeti.RealFracSobolev.tendsto_uniform_conv_fracResolventKernel_cobounded_zero`, `TauCeti.RealFracSobolev.tendsto_uniform_conv_fracResolventKernel_of_le_eta`.

**Sources**: [Schilling, Song & Vondracek 2012](https://doi.org/10.1515/9783110269338), *Bernstein Functions*; [Kwaśnicki 2017](https://doi.org/10.1515/fca-2017-0002), *Ten Equivalent Definitions of the Fractional Laplace Operator*; [Pazy 1983](https://doi.org/10.1007/978-1-4612-5561-1), *Semigroups of Linear Operators and Applications to Partial Differential Equations*; [Yosida 1965](https://doi.org/10.1007/978-3-642-52814-9), *Functional Analysis*; [Bogdan, Byczkowski, Kulczycki et al. 2009](https://doi.org/10.1007/978-3-642-02141-1), *Potential Analysis of Stable Processes and its Extensions*


### Restricted Dirichlet Fractional Laplacian, Rellich Compactness, and Ground State

`PaperLib.Analysis.FractionalSobolev.RestrictedDirichlet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalSobolev/RestrictedDirichlet.lean) · 47 public theorems · 14 definitions · 1,201 lines

For a finite-dimensional real inner product space `E`, fractional order `0 < s < 1`, and an open set `Ω ⊆ E` with null boundary (`volume (frontier Ω) = 0`), this module develops the Hilbert-space form domain, self-adjoint operator, Courant--Fischer--Weyl minimax theory below the essential spectrum, compact-resolvent ground-state theory on bounded domains, and bi-Lipschitz domain isomorphisms for the restricted Dirichlet fractional Laplacian `𝒜_s^Ω`.

**Main declarations**

- `TauCeti.RealFracSobolev.supportedInClosureSubmodule`, `TauCeti.RealFracSobolev.supportedInClosureSubmodule_eq_zeroOutsideSubmodule`, `TauCeti.RealFracSobolev.ComplexRestrictedFracSpace`, `TauCeti.RealFracSobolev.restrictedFracToL2CLM`, `TauCeti.RealFracSobolev.injective_restrictedFracToL2CLM`, `TauCeti.RealFracSobolev.denseRange_restrictedFracToL2CLM`, `TauCeti.RealFracSobolev.restrictedFracForm`, `TauCeti.RealFracSobolev.restrictedFracLaplacian`, `TauCeti.RealFracSobolev.restrictedFracResolvent`: form domain `H̃^s(Ω)`, complexification, dense `L²(Ω; ℂ)` embedding, sesquilinear Dirichlet form, self-adjoint restricted fractional Laplacian, and unit-shifted resolvent.
- `MagneticSchrodinger.formEssentialInf`, `MagneticSchrodinger.formMinimax`, `MagneticSchrodinger.formEigenvalueCountBelow`, `MagneticSchrodinger.formMinimax_lt_iff_courantMinimax_lt`, `MagneticSchrodinger.courantMinimax_neg_formResolvent_eq`, `MagneticSchrodinger.exists_discreteSpectrum_of_form_lt`, `MagneticSchrodinger.exists_orthonormal_eigenfunctions_of_formMinimax_lt`, `MagneticSchrodinger.formMinimax_strictMono_of_l2Isometry`, `TauCeti.RealFracSobolev.restrictedFracEigval`: general spectral / Courant--Fischer--Weyl minimax bridge for nonnegative Kato form operators and strict monotonicity under `L²`-isometric energy-decreasing maps.
- `TauCeti.RealFracSobolev.isCompactOperator_restrictedFracToL2CLM`, `TauCeti.RealFracSobolev.hasCompactResolvent_restrictedFracLaplacian`, `TauCeti.RealFracSobolev.realNonDiscreteSpectrum_restrictedFracLaplacian_eq_empty`, `TauCeti.RealFracSobolev.firstRestrictedFracEigval`, `TauCeti.RealFracSobolev.firstRestrictedFracEigval_pos`, `TauCeti.RealFracSobolev.exists_real_groundState_eigenfunction`: compact resolvent, empty essential spectrum, positive ground-state energy, and nonnegative real ground-state eigenfunction on bounded open sets.

**Sources**: [Servadei & Valdinoci 2012](https://doi.org/10.3934/dcds.2013.33.2105), *Variational methods for non-local operators of elliptic type*; [Molica Bisci & Rădulescu 2014](https://doi.org/10.5186/aasfm.2014.3921), *Mountain pass solutions for nonlocal equations*; [Bucur & Valdinoci 2016](https://doi.org/10.1007/978-3-319-28739-3), *Nonlocal Diffusion and Applications*; [Ambrosio 2021](https://doi.org/10.1007/978-3-030-60220-8), *Nonlinear Fractional Schrödinger Equations in R^N*


### Riesz Potentials, Hardy–Littlewood–Sobolev Choquard Forms, and Nemytskii `L^r` Bounds

`PaperLib.Analysis.FractionalSobolev.RieszChoquard` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalSobolev/RieszChoquard.lean) · 50 public theorems · 9 definitions · 1,037 lines

Let `E` be a finite-dimensional real normed space of dimension `N = Module.finrank ℝ E` equipped with its Borel `σ`-algebra and an additive Haar measure `μ`, and let `0 < α < N`.

**Main declarations**

- `TauCeti.hlsExp`, `TauCeti.hlsExp_def`, `TauCeti.one_lt_hlsExp`, `TauCeti.hlsExp_lt_two`, `TauCeti.hlsExp_ne_zero`, `TauCeti.hlsExp_ne_top`, `TauCeti.hlsExp_toReal`.
- `TauCeti.rieszPotentialConst`, `TauCeti.rieszPotentialConst_def`, `TauCeti.rieszPotentialConst_pos`, `TauCeti.rieszConst_three_two`.
- `TauCeti.rieszBochner`, `TauCeti.rieszBochner_def`, `TauCeti.rieszBochner_zero`, `TauCeti.rieszBochner_nonneg`, `TauCeti.rieszBochner_add`, `TauCeti.rieszBochner_smul`, `TauCeti.rieszBochner_congr_ae`.
- `TauCeti.choquardPairing`, `TauCeti.choquardPairing_def`, `TauCeti.choquardPairing_zero_left`, `TauCeti.choquardPairing_zero_right`, `TauCeti.choquardPairing_nonneg`, `TauCeti.choquardPairing_congr_ae`, `TauCeti.choquardPairing_smul_left`, `TauCeti.choquardPairing_smul_right`.
- `TauCeti.ae_integrable_rieszKernel_mul`, `TauCeti.integrable_prod_rieszKernel_mul`, `TauCeti.integrable_mul_rieszBochner`, `TauCeti.choquardPairing_symm`, `TauCeti.choquardPairing_add_left`, `TauCeti.choquardPairing_add_right`, `TauCeti.exists_hls_const`.
- `TauCeti.choquardBilinCLM`, `TauCeti.choquardBilinCLM_apply`, `TauCeti.choquardBilinCLM_symm`, `TauCeti.choquardBilinCLM_nonneg`, `TauCeti.choquardQuad`, `TauCeti.choquardQuad_def`, `TauCeti.hasFDerivAt_choquardQuad`, `TauCeti.contDiff_choquardQuad`.
- `TauCeti.choquardBilinCLM_indicator_ball_pos`, `TauCeti.choquardBilinCLM_nontrivial`.
- `TauCeti.primitiveFromZero`, `TauCeti.primitiveFromZero_def`, `TauCeti.primitiveFromZero_zero`, `TauCeti.hasDerivAt_primitiveFromZero`, `TauCeti.continuous_primitiveFromZero`, `TauCeti.primitiveFromZero_neg_of_odd`, `TauCeti.primitiveFromZero_sub_eq_integral`, `TauCeti.abs_primitiveFromZero_le`.
- `TauCeti.eLpNorm_primitiveFromZero_comp_le`, `TauCeti.memLp_primitiveFromZero_comp`, `TauCeti.eLpNorm_mul_comp_le`, `TauCeti.memLp_mul_comp`.

**Sources**: [Lieb 1983](https://doi.org/10.2307/2007032), *Sharp Constants in the Hardy-Littlewood-Sobolev and Related Inequalities*; [Moroz & Van Schaftingen 2013](https://doi.org/10.1016/j.jfa.2013.04.007), *Groundstates of nonlinear Choquard equations: Existence, qualitative properties and decay asymptotics*; [Moroz & Van Schaftingen 2016](https://doi.org/10.1007/s11784-016-0373-1), *A guide to the Choquard equation*; [Lieb & Loss 2001](https://doi.org/10.1090/gsm/014), *Analysis*; [Stein 1971](https://doi.org/10.1515/9781400883882), *Singular Integrals and Differentiability Properties of Functions*


### General `L^q`-to-`L^r` Hardy–Littlewood–Sobolev Theory for Riesz Potentials

`PaperLib.Analysis.FractionalSobolev.RieszPotentialLp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalSobolev/RieszPotentialLp.lean) · 29 public theorems · 3 definitions · 753 lines

Let `E` be a finite-dimensional real normed space of dimension `N = Module.finrank ℝ E` equipped with its Borel `σ`-algebra and an additive Haar measure `μ`. For `0 < α < N`, `1 < q < N / α`, and the Hardy–Littlewood–Sobolev scaling exponent `r` satisfying `r⁻¹ = q⁻¹ - α / N`, this module develops the general `L^q(μ) → L^r(μ)` mapping theory for both the Bochner Riesz potential `TauCeti.rieszBochner` and the classically normalized Riesz potential `TauCeti.normalizedRieszPotential`:

1. **Normalized Riesz potential (`MeasureTheory.normalizedRieszPotential`)**: `I_α^{norm} g (x) = A_{N,α} ∫ y, ‖x - y‖ ^ (α - N) * g y ∂μ`, where `A_{N,α} = TauCeti.rieszPotentialConst N α`, with definitional unfolding, zero, nonnegativity, scalar homogeneity, `μ`-a.e. congruence, and pointwise additivity/subtractivity under integrability.
2. **General Hardy–Littlewood–Sobolev `L^q → L^r` theorems (`1 < q < N / α`)**: almost-everywhere integrability of `y ↦ ‖x - y‖ ^ (α - N) * g y` for `g ∈ L^q(μ)`, almost-everywhere linearity (`add_ae`, `sub_ae`) on `L^q(μ)`, and the `L^q → L^r` `eLpNorm`, `MemLp`, and `toReal` bounds for both `TauCeti.rieszBochner` and `MeasureTheory.normalizedRieszPotential`.
3. **Continuous linear operators on `Lp` spaces**: `MeasureTheory.rieszBochnerCLM` and `MeasureTheory.normalizedRieszPotentialCLM` mapping `Lp ℝ (ENNReal.ofReal q) μ →L[ℝ] Lp ℝ (ENNReal.ofReal r) μ`, together with almost-everywhere evaluation formulas and positivity preservation.
4. **Domain-authentic non-vacuity and endpoint sharpness on `(ℝ, volume)`**: for `α = 1 / 2` and `g = (Metric.ball (0 : ℝ) 1).indicator 1`, `g ∈ L^{4/3}(ℝ)` maps into `L⁴(ℝ)` with strictly positive `L⁴` norm (`MeasureTheory.normalizedRieszPotential_indicator_ball_memLp_four`), while at the critical lower endpoint `q = 1`, `r = 2`, `g ∈ L¹(ℝ)` yet `normalizedRieszPotential volume (1 / 2) g ∉ L²(ℝ)` (`MeasureTheory.not_memLp_normalizedRieszPotential_endpoint_one`).

**Main declarations**

- `MeasureTheory.normalizedRieszPotential`, `MeasureTheory.normalizedRieszPotential_def`, `MeasureTheory.normalizedRieszPotential_zero`, `MeasureTheory.normalizedRieszPotential_nonneg`, `MeasureTheory.normalizedRieszPotential_smul`, `MeasureTheory.normalizedRieszPotential_congr_ae`, `MeasureTheory.normalizedRieszPotential_add`, `MeasureTheory.normalizedRieszPotential_sub`.
- `MeasureTheory.ae_integrable_rieszKernel_mul_of_memLp`, `MeasureTheory.rieszBochner_add_ae`, `MeasureTheory.rieszBochner_sub_ae`, `MeasureTheory.normalizedRieszPotential_add_ae`, `MeasureTheory.normalizedRieszPotential_sub_ae`.
- `MeasureTheory.exists_eLpNorm_rieszBochner_le`, `MeasureTheory.memLp_rieszBochner_of_memLp`, `MeasureTheory.toReal_eLpNorm_rieszBochner_le`, `MeasureTheory.exists_eLpNorm_normalizedRieszPotential_le`, `MeasureTheory.memLp_normalizedRieszPotential_of_memLp`, `MeasureTheory.toReal_eLpNorm_normalizedRieszPotential_le`.
- `MeasureTheory.rieszBochnerCLM`, `MeasureTheory.rieszBochnerCLM_coeFn_ae`, `MeasureTheory.rieszBochnerCLM_toLp_ae`, `MeasureTheory.rieszBochnerCLM_nonneg`, `MeasureTheory.normalizedRieszPotentialCLM`, `MeasureTheory.normalizedRieszPotentialCLM_eq_smul`, `MeasureTheory.normalizedRieszPotentialCLM_apply`, `MeasureTheory.normalizedRieszPotentialCLM_coeFn_ae`, `MeasureTheory.normalizedRieszPotentialCLM_toLp_ae`, `MeasureTheory.normalizedRieszPotentialCLM_nonneg`.
- `MeasureTheory.normalizedRieszPotential_indicator_ball_memLp_four`, `MeasureTheory.normalizedRieszPotentialCLM_indicator_ball_ne_zero`, `MeasureTheory.not_memLp_normalizedRieszPotential_endpoint_one`.

**Sources**: [Lieb 1983](https://doi.org/10.2307/2007032), *Sharp Constants in the Hardy-Littlewood-Sobolev and Related Inequalities*; [Stein 1971](https://doi.org/10.1515/9781400883882), *Singular Integrals and Differentiability Properties of Functions*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1230-8), *Modern Fourier Analysis*; [Lieb & Loss 2001](https://doi.org/10.1090/gsm/014), *Analysis*


### Fractional Schrödinger Exterior Dirichlet Problem and `L²(Ω)` Runge Approximation

`PaperLib.Analysis.FractionalSobolev.SchrodingerRunge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalSobolev/SchrodingerRunge.lean) · 42 public theorems · 8 definitions · 882 lines

For a finite-dimensional real inner product space `E` of dimension `n = Module.finrank ℝ E` and fractional order `s : ℝ`, this module develops the weak variational theory of the fractional Schrödinger operator `(-Δ)^s + q` on bounded domains `Ω ⊆ E` with essentially bounded nonnegative potentials `q ∈ L^∞(E; ℝ)`, the exterior Dirichlet-to-Neumann (DN) continuous linear map on `PaperLib.FractionalSobolev.ExteriorTraceSpace`, and the `L²(Ω)` Runge approximation theorem from smooth compactly supported exterior sources in a nonempty open set `W ⊆ (closure Ω)ᶜ`:

1. **Fractional Schrödinger bilinear form (`schrodingerForm`, `schrodingerFormCLM`)**: `schrodingerForm s Ω q u v = u.fracDirichletForm v + ∫ x in Ω, q x * u.toLp x * v.toLp x` is symmetric, real-bilinear, bounded by `(1 + (eLpNorm q ⊤ volume).toReal) * ‖u‖ * ‖v‖` when `MemLp q ⊤ volume`, bounded below by `u.fracSeminormSq` when `0 ≤ᵐ[volume.restrict Ω] q`, and coercive on `(exteriorTraceCLM E s Ω).ker = tildeSubmodule E s Ω` for `[Nontrivial E]`, `0 < s < 1`, bounded `Ω`, `MemLp q ⊤ volume`, and `0 ≤ᵐ[volume] q`.
2. **Exterior Dirichlet weak solution (`schrodingerSol`) and DN map (`schrodingerDNMap`)**: via `IsCoercive.harmonicLift` and `IsCoercive.dirichletToNeumann`, every exterior datum `ψ ∈ RealFracSobolev E s` admits a unique weak solution `v_ψ = schrodingerSol ... ψ` satisfying `v_ψ - ψ ∈ tildeSubmodule E s Ω` and `schrodingerForm s Ω q v_ψ w = 0` for all `w ∈ tildeSubmodule E s Ω`, depending linearly and continuously on `ψ` and inducing the symmetric positive-semidefinite DN map `schrodingerDNMap`.
3. **`L²(Ω)` Runge approximation (`restrictToDomainLp`, `schrodingerRungeSet`, `dense_schrodingerRungeSet`)**: for open bounded `Ω ⊆ E` and nonempty open `W ⊆ (closure Ω)ᶜ`, the Runge set of domain restrictions `{v_ψ|_Ω : ψ ∈ C_c^∞(W)}` forms a linear subspace of `Lp ℝ 2 (volume.restrict Ω)` whose orthogonal complement vanishes by Lax--Milgram duality on `tildeSubmodule E s Ω` combined with the fractional Sobolev unique continuation principle (`eq_zero_of_ucp`), proving density in `Lp ℝ 2 (volume.restrict Ω)` alongside active `[Nontrivial E]` and `W = ∅` sharpness witnesses.

**Main declarations**

- `PaperLib.FractionalSobolev.schrodingerForm`, `PaperLib.FractionalSobolev.schrodingerForm_def`, `PaperLib.FractionalSobolev.schrodingerForm_symm`, `PaperLib.FractionalSobolev.integrableOn_pot_mul`, `PaperLib.FractionalSobolev.abs_schrodingerForm_le`, `PaperLib.FractionalSobolev.fracSeminormSq_le_schrodingerForm_self_of_restrict`, `PaperLib.FractionalSobolev.fracSeminormSq_le_schrodingerForm_self`, `PaperLib.FractionalSobolev.schrodingerFormCLM`, `PaperLib.FractionalSobolev.isCoercive_zeroTraceForm_schrodingerFormCLM`: fractional Schrödinger bilinear form, `L^∞` continuity, seminorm lower bound, and zero-trace coercivity on `H̃^s(Ω)`.
- `PaperLib.FractionalSobolev.schrodingerSol`, `PaperLib.FractionalSobolev.schrodingerSol_sub_mem_tildeSubmodule`, `PaperLib.FractionalSobolev.schrodingerForm_schrodingerSol_eq_zero`, `PaperLib.FractionalSobolev.existsUnique_schrodingerSol`, `PaperLib.FractionalSobolev.schrodingerDNMap`, `PaperLib.FractionalSobolev.schrodingerDNMap_apply_trace`, `PaperLib.FractionalSobolev.schrodingerDNMap_symm`, `PaperLib.FractionalSobolev.schrodingerDNMap_self_nonneg`: weak exterior Dirichlet solver, linearity, unique variational solvability, and exterior DN map.
- `PaperLib.FractionalSobolev.restrictToDomainLp`, `PaperLib.FractionalSobolev.schrodingerRungeSubmodule`, `PaperLib.FractionalSobolev.schrodingerRungeSet`, `PaperLib.FractionalSobolev.dense_schrodingerRungeSet`, `PaperLib.FractionalSobolev.exists_dense_schrodingerRungeSet_balls`, `PaperLib.FractionalSobolev.schrodingerRungeSet_empty`, `PaperLib.FractionalSobolev.not_dense_schrodingerRungeSet_empty`: `L²(Ω)` restriction map, Runge subspace and set, density theorem, active `[Nontrivial E]` ball-pair witness, and empty-exterior sharpness counterexample.

**Sources**: [Dipierro, Savin & Valdinoci 2017](https://doi.org/10.4171/jems/684), *All functions are locally s-harmonic up to a small error*; [Ghosh, Salo & Uhlmann 2020](https://doi.org/10.2140/apde.2020.13.455), *The Calderón problem for the fractional Schrödinger equation*; [Ghosh, Rüland, Salo & Uhlmann 2020](https://doi.org/10.1016/j.jfa.2020.108505), *Uniqueness and reconstruction for the fractional Calderón problem with a single measurement*; [Bucur & Valdinoci 2016](https://doi.org/10.1007/978-3-319-28739-3), *Nonlocal Diffusion and Applications*; [Leoni 2023](https://doi.org/10.1090/gsm/229), *A First Course in Fractional Sobolev Spaces*


### Power-Difference Superposition Continuity and Singular Weighted Convergence

`PaperLib.Analysis.FractionalSobolev.SingularConvergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalSobolev/SingularConvergence.lean) · 9 public theorems · 0 definitions · 1,290 lines

For a finite-dimensional real inner product space `E` of dimension `N = Module.finrank ℝ E` and fractional order `s`, this module establishes the strong `L^m` superposition continuity, weak sequential continuity of singular power integrals, and weighted `L^m` convergence under uniform essential bounds on `PaperLib.RealFracSobolev E s`:

1. **Power-difference `L^m` superposition continuity**: strong `L^{p m}(μ)` convergence implies `L^m(μ)` convergence of `|u_n| ^ p - |u₀| ^ p` for `1 ≤ p` and `1 ≤ m` (`tendsto_eLpNorm_abs_rpow_sub_zero`), specialized to subcritical (`2 * s < N`, `tendsto_eLpNorm_abs_rpow_sub_zero_of_strong`) and multi-exponent (`tendsto_eLpNorm_abs_rpow_sub_zero_of_forall_ge_two`) regimes.
2. **Singular integral bounds and weak sequential continuity**: for `0 < s`, `2 * s < N`, `0 < b`, and `2 ≤ p < (2 * N - 2 * b) / (N - 2 * s)`, every `u : RealFracSobolev E s` has integrable singular power `‖x‖ ^ (-b) * |u x| ^ p` bounded by `C * ‖u‖ ^ p`, and weak convergence `u_n ⇀ u₀` in `RealFracSobolev E s` implies `∫ x, ‖x‖ ^ (-b) * |u_n x| ^ p → ∫ x, ‖x‖ ^ (-b) * |u₀ x| ^ p`.
3. **Weighted `L^m(E)` convergence under uniform essential bounds and resolvent exponents**: strong `H^s` convergence under a uniform essential bound `|w_n x| ≤ M` and scalar convergence `a_n → a₀` implies `L^m(E)` convergence of `a_n * ‖x‖ ^ (-b) * |w_n x| ^ r` whenever `1 ≤ m < N / b` and `2 * N / (N * r + 2 * b) < m`, together with existence of Hölder-conjugate resolvent exponents `(m, q)` for `0 < b < 2 * s < N`.

**Main declarations**

- `TauCeti.RealFracSobolev.tendsto_eLpNorm_abs_rpow_sub_zero`, `TauCeti.RealFracSobolev.massCriticalSingularExp_bounds`, `TauCeti.RealFracSobolev.tendsto_eLpNorm_abs_rpow_sub_zero_of_strong`, `TauCeti.RealFracSobolev.tendsto_eLpNorm_abs_rpow_sub_zero_of_forall_ge_two`: `L^m` superposition continuity for `|u| ^ p` and fractional Sobolev specializations.
- `TauCeti.RealFracSobolev.exists_integral_norm_neg_rpow_mul_abs_rpow_le`, `TauCeti.RealFracSobolev.integrable_norm_neg_rpow_mul_abs_rpow`, `TauCeti.RealFracSobolev.tendsto_integral_norm_neg_rpow_mul_abs_rpow_of_weak`: uniform singular integral bound, integrability, and weak sequential continuity on `H^s(E)`.
- `TauCeti.RealFracSobolev.tendsto_eLpNorm_smul_norm_neg_rpow_mul_abs_rpow`, `TauCeti.RealFracSobolev.exists_resolvent_holderConjugate_exponents`: weighted `L^m(E)` convergence under uniform essential bounds and Hölder-conjugate resolvent exponent existence.

**Sources**: [Chang & Wang 2013](https://doi.org/10.1088/0951-7715/26/2/479), *Ground state of scalar field equations involving a fractional Laplacian with general nonlinearity*; [Herbst 1977](https://doi.org/10.1007/bf01609852), *Spectral theory of the operator (p 2+m 2)1/2−Ze 2/r*; [Ambrosio 2016](https://doi.org/10.5186/aasfm.2016.4147), *Ground states for superlinear fractional Schrödinger equations in R^N*; [Ambrosio 2021](https://doi.org/10.1007/978-3-030-60220-8), *Nonlinear Fractional Schrödinger Equations in R^N*; [Molica Bisci, Radulescu & Servadei 2016](https://doi.org/10.1017/cbo9781316282397), *Variational Methods for Nonlocal Fractional Problems*


### Singular Power Energy and Nemytskii Dual Operators

`PaperLib.Analysis.FractionalSobolev.SingularNemytskii` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalSobolev/SingularNemytskii.lean) · 11 public theorems · 2 definitions · 1,368 lines

For a finite-dimensional real inner product space `E` of dimension `N = Module.finrank ℝ E`, fractional order `0 < s` with `2 * s < N`, singular weight `0 < b`, and subcritical exponent `max 1 (2 - 2 * b / N) < m < (2 * N - 2 * b) / (N - 2 * s)`, this module constructs the singular weighted power energy functional `singularPowerEnergy`, its gradient operator `singularPowerDual` into `(RealFracSobolev E s) →L[ℝ] ℝ`, and the Hölder/Lipschitz difference bound `norm_singularPowerDual_sub_le` on bounded balls.

**Main declarations**

- `TauCeti.RealFracSobolev.singularPowerEnergy`, `TauCeti.RealFracSobolev.singularPowerEnergy_def`, `TauCeti.RealFracSobolev.singularPowerEnergy_apply`, `TauCeti.RealFracSobolev.singularPowerEnergy_nonneg`, `TauCeti.RealFracSobolev.singularPowerEnergy_zero`, `TauCeti.RealFracSobolev.singularPowerEnergy_smul`, `TauCeti.RealFracSobolev.singularPowerEnergy_pos_of_ne_zero`: singular weighted power energy functional `m⁻¹ * ∫ ‖x‖ ^ (-b) * |u x| ^ m` and basic API.
- `TauCeti.RealFracSobolev.singularPowerDual`, `TauCeti.RealFracSobolev.singularPowerDual_integrable`, `TauCeti.RealFracSobolev.singularPowerDual_apply`, `TauCeti.RealFracSobolev.singularPowerDual_smul`, `TauCeti.RealFracSobolev.singularPowerDual_self`, `TauCeti.RealFracSobolev.norm_singularPowerDual_sub_le`: singular power Nemytskii dual operator `v ↦ ∫ ‖x‖ ^ (-b) * |u x| ^ (m - 2) * u x * v x` and Hölder/Lipschitz difference estimates on `H^s(E)`.

**Sources**: [Chang & Wang 2013](https://doi.org/10.1088/0951-7715/26/2/479), *Ground state of scalar field equations involving a fractional Laplacian with general nonlinearity*; [Herbst 1977](https://doi.org/10.1007/bf01609852), *Spectral theory of the operator (p 2+m 2)1/2−Ze 2/r*; [Runst & Sickel 1996](https://doi.org/10.1515/9783110812411), *Sobolev Spaces of Fractional Order, Nemytskij Operators, and Nonlinear Partial Differential Equations*; [Ambrosio 2021](https://doi.org/10.1007/978-3-030-60220-8), *Nonlinear Fractional Schrödinger Equations in R^N*; [Molica Bisci, Radulescu & Servadei 2016](https://doi.org/10.1017/cbo9781316282397), *Variational Methods for Nonlocal Fractional Problems*


### `C¹` Fréchet Differentiability and Complete Continuity of Singular Power Operators

`PaperLib.Analysis.FractionalSobolev.SingularNemytskiiC1` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalSobolev/SingularNemytskiiC1.lean) · 9 public theorems · 2 definitions · 1,477 lines

For a finite-dimensional real inner product space `E` of dimension `N = Module.finrank ℝ E`, fractional order `0 < s` with `2 * s < N`, singular weight `0 < b`, and subcritical exponent `max 1 (2 - 2 * b / N) < m < (2 * N - 2 * b) / (N - 2 * s)`, this module completes the `C¹` calculus for `singularPowerEnergy` and `singularPowerDual` introduced in `PaperLib.Analysis.FractionalSobolev.SingularNemytskii`:

1. **Continuity and weak-to-norm complete continuity of `singularPowerDual`**: `continuous_singularPowerDual` and `tendsto_singularPowerDual_of_weak`.
2. **`C¹` Fréchet differentiability of `singularPowerEnergy`**: `hasFDerivAt_singularPowerEnergy` and `contDiff_singularPowerEnergy`.
3. **Second Fréchet derivative and `C¹` regularity of `singularPowerDual` (`2 < m`)**: `singularPowerDualDeriv_integrable`, `singularPowerDualDeriv`, `singularPowerDualDeriv_apply`, `continuous_singularPowerDualDeriv`, `hasFDerivAt_singularPowerDual`, and `contDiff_singularPowerDual`.

**Main declarations**

- `TauCeti.RealFracSobolev.continuous_singularPowerDual`, `TauCeti.RealFracSobolev.tendsto_singularPowerDual_of_weak`: norm continuity and weak-to-norm complete continuity of `singularPowerDual`.
- `TauCeti.RealFracSobolev.hasFDerivAt_singularPowerEnergy`, `TauCeti.RealFracSobolev.contDiff_singularPowerEnergy`: `C¹` Fréchet differentiability of `singularPowerEnergy`.
- `TauCeti.RealFracSobolev.singularPowerDualDeriv_integrable`, `TauCeti.RealFracSobolev.singularPowerDualDeriv`, `TauCeti.RealFracSobolev.singularPowerDualDeriv_apply`, `TauCeti.RealFracSobolev.continuous_singularPowerDualDeriv`, `TauCeti.RealFracSobolev.hasFDerivAt_singularPowerDual`, `TauCeti.RealFracSobolev.contDiff_singularPowerDual`: bilinear second derivative and `C¹` regularity of `singularPowerDual` when `2 < m`.

**Sources**: [Chang & Wang 2013](https://doi.org/10.1088/0951-7715/26/2/479), *Ground state of scalar field equations involving a fractional Laplacian with general nonlinearity*; [Runst & Sickel 1996](https://doi.org/10.1515/9783110812411), *Sobolev Spaces of Fractional Order, Nemytskij Operators, and Nonlinear Partial Differential Equations*; [Ambrosio 2016](https://doi.org/10.5186/aasfm.2016.4147), *Ground states for superlinear fractional Schrödinger equations in R^N*; [Ambrosio 2021](https://doi.org/10.1007/978-3-030-60220-8), *Nonlinear Fractional Schrödinger Equations in R^N*; [Cazenave 2003](https://doi.org/10.1090/cln/010), *Semilinear Schrödinger Equations*


### Singular Norm-Weighted Power Integrability and Fractional Sobolev `L^m` Embedding

`PaperLib.Analysis.FractionalSobolev.SingularWeighted` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalSobolev/SingularWeighted.lean) · 11 public theorems · 0 definitions · 490 lines

For a finite-dimensional real inner product space `E` of dimension `N = Module.finrank ℝ E` and fractional order `s`, this module develops the local/exterior integrability of singular radial power weights `x ↦ ‖x‖ ^ (-b)` and the singular weighted power `L^m` embedding on `PaperLib.RealFracSobolev E s`:

1. **Singular power local and exterior integrability, plus global non-integrability witnesses**: local integrability of `x ↦ ‖x‖ ^ (-α)` on `Metric.ball 0 R` for `α < N` (and `L^p` ball membership when `b * p < N`), exterior integrability on `(Metric.ball 0 R)ᶜ` for `N < α` (and `L^p` exterior membership when `N < b * p`), together with global failure of integrability on any nontrivial finite-dimensional space `E` (and concretely on `EuclideanSpace ℝ (Fin 2)`) for every real exponent and failure of `L^m(E)` membership at zero power `q = 0` for every `0 < m < ∞`.
2. **Singular weighted power `L^m` embedding**: splitting estimates across `Metric.ball 0 1` and `(Metric.ball 0 1)ᶜ` (`eLpNorm_le_add_restrict_ball_compl`), weighted Hölder bounds (`eLpNorm_abs_rpow_mul_weight_restrict_le`), and for `0 < s`, `2 * s < N`, `0 < b`, `0 < q`, and `2 * N / (N * q + 2 * b) < m < critExp E s * N / (N * q + critExp E s * b)`, membership `x ↦ |w x| ^ q * ‖x‖ ^ (-b) ∈ L^m(E)` for every `w : RealFracSobolev E s` with uniform norm bound `(eLpNorm (fun x ↦ |w x| ^ q * ‖x‖ ^ (-b)) (ENNReal.ofReal m) volume).toReal ≤ C * ‖w‖ ^ q`.

**Main declarations**

- `TauCeti.RealFracSobolev.integrableOn_norm_neg_rpow_ball`, `TauCeti.RealFracSobolev.memLp_norm_neg_rpow_ball`, `TauCeti.RealFracSobolev.integrableOn_norm_neg_rpow_compl_ball`, `TauCeti.RealFracSobolev.memLp_norm_neg_rpow_compl_ball`, `TauCeti.RealFracSobolev.not_integrable_norm_neg_rpow`, `TauCeti.RealFracSobolev.not_integrable_norm_neg_rpow_fin2`, `TauCeti.RealFracSobolev.not_memLp_zero_rpow_mul_norm_neg_rpow`: local/exterior singular power integrability and sharpness witnesses.
- `TauCeti.RealFracSobolev.eLpNorm_le_add_restrict_ball_compl`, `TauCeti.RealFracSobolev.eLpNorm_abs_rpow_mul_weight_restrict_le`, `TauCeti.RealFracSobolev.exists_eLpNorm_abs_rpow_mul_norm_neg_rpow_le`, `TauCeti.RealFracSobolev.memLp_abs_rpow_mul_norm_neg_rpow`: ball/exterior `L^m` splitting, weighted Hölder bound, singular weighted power `L^m` embedding, and uniform `‖w‖ ^ q` norm bound.

**Sources**: [Chang & Wang 2013](https://doi.org/10.1088/0951-7715/26/2/479), *Ground state of scalar field equations involving a fractional Laplacian with general nonlinearity*; [Herbst 1977](https://doi.org/10.1007/bf01609852), *Spectral theory of the operator (p 2+m 2)1/2−Ze 2/r*; [Ambrosio 2021](https://doi.org/10.1007/978-3-030-60220-8), *Nonlinear Fractional Schrödinger Equations in R^N*; [Leoni 2023](https://doi.org/10.1090/gsm/229), *A First Course in Fractional Sobolev Spaces*


### Smooth Cutoff Fractional Gagliardo Estimates

`PaperLib.Analysis.FractionalSobolev.SmoothCutoff` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalSobolev/SmoothCutoff.lean) · 16 public theorems · 3 definitions · 1,105 lines

This module develops bounded Lipschitz multiplier theory, rescaled smooth cutoff approximations, bilinear localization commutators, and smooth radial bump existence in `PaperLib.RealFracSobolev E s`.

**Main declarations**

- `TauCeti.RealFracSobolev.cutoffGagliardoConst`, `TauCeti.RealFracSobolev.cutoffGagliardoConst_def`, `TauCeti.RealFracSobolev.cutoffGagliardoConst_pos`, `TauCeti.RealFracSobolev.cutoffGagliardoConst_pos_of_finrank_pos`: scale-invariant cutoff Gagliardo constant and strict positivity.
- `TauCeti.RealFracSobolev.memLp_mul_bounded_continuous`, `TauCeti.RealFracSobolev.mulBoundedLipschitz`, `TauCeti.RealFracSobolev.mulBoundedLipschitz_def`, `TauCeti.RealFracSobolev.mulBoundedLipschitz_toLp_ae`, `TauCeti.RealFracSobolev.mulBoundedLipschitz_zero`, `TauCeti.RealFracSobolev.fracSeminormSq_mulBoundedLipschitz_le`, `TauCeti.RealFracSobolev.lipschitzWith_sq_of_bdd`, `TauCeti.RealFracSobolev.abs_fracSeminormSq_mulBoundedLipschitz_sub_fracDirichletForm_le`: bounded Lipschitz multipliers and bilinear localization commutator in `RealFracSobolev E s`.
- `TauCeti.RealFracSobolev.lipschitzWith_rescale`, `TauCeti.RealFracSobolev.fracSeminormSq_mulRescaledLipschitz_le`, `TauCeti.RealFracSobolev.tendsto_mulRescaledLipschitz_self`, `TauCeti.RealFracSobolev.exists_smoothCutoff_ball_one_two`: rescaled cutoff seminorm bounds, `H^s(E)` convergence, and smooth radial bump existence.

**Sources**: [Di Nezza, Palatucci & Valdinoci 2011](https://doi.org/10.1016/j.bulsci.2011.12.004), *Hitchhiker's guide to the fractional Sobolev spaces*; [Palatucci & Pisante 2013](https://doi.org/10.1007/s00526-013-0656-y), *Improved Sobolev embeddings, profile decomposition, and concentration-compactness for fractional Sobolev spaces*; [Leoni 2023](https://doi.org/10.1090/gsm/229), *A First Course in Fractional Sobolev Spaces*; [Maz'ya 2011](https://doi.org/10.1007/978-3-642-15564-2), *Sobolev Spaces*


### Smooth `C^k` Fractional Harmonic Runge Approximation

`PaperLib.Analysis.FractionalSobolev.SmoothHarmonicRunge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalSobolev/SmoothHarmonicRunge.lean) · 5 public theorems · 0 definitions · 1,161 lines

For a nontrivial finite-dimensional real inner product space `E` and fractional order `0 < s < 1`, this module upgrades the `L²(Ω)` fractional Runge theorem (`dense_schrodingerRungeSet`) via smooth radial mollification and Fubini commutativity with the fractional Laplacian to establish the full smooth `C^k` local `s`-harmonic approximation theorem of Dipierro, Savin, and Valdinoci (*J. Eur. Math. Soc.* **19** (2017), 957–966, Theorem 1.1) purely under standard Lean axioms, together with its reflection-antisymmetric refinement and exterior-radius sharpness:

1. **Higher-order convolution derivatives (`iteratedFDeriv_lsmul_convolution_right`)**: for `f : E → ℝ` locally integrable and `g : E → F` of class `C^m` with compact support, `iteratedFDeriv ℝ m (f ⋆[lsmul ℝ ℝ, volume] g) = f ⋆[lsmul ℝ ℝ, volume] iteratedFDeriv ℝ m g`.
2. **Mollification of weak `s`-harmonic Sobolev functions (`fracLaplacianPointwise_convolution_eq_zero`)**: convolving a weak `s`-harmonic function `u ∈ H^s(E)` on an open set `Ω` with a smooth bump `η` supported in `closedBall 0 δ` produces a smooth function `w = u.toLp ⋆ η` satisfying `(-Δ)^s w(x) = 0` pointwise at every `x` with `tsupport (y ↦ η (x - y)) ⊆ Ω`.
3. **Dipierro–Savin–Valdinoci smooth `C^k` `s`-harmonic Runge approximation (`exists_smooth_sharmonic_approx_ball`, `exists_antisymm_smooth_sharmonic_approx_ball`, `not_exists_sharmonic_approx_zero_outside_same_ball`)**: every `f ∈ C^k(closedBall 0 r)` can be approximated within `< ε` in all derivatives of order `m ≤ k` on `ball 0 r` by `v ∈ C_c^∞(ball 0 R)` (`R > r`) satisfying `(-Δ)^s v = 0` pointwise on `ball 0 r`, preserving antisymmetry `u(Q x) = -u(x)` under any involutive linear isometry `Q`, while `R > r` is sharp.

**Main declarations**

- `TauCeti.RealFracSobolev.iteratedFDeriv_lsmul_convolution_right`
- `TauCeti.RealFracSobolev.fracLaplacianPointwise_convolution_eq_zero`
- `TauCeti.RealFracSobolev.exists_smooth_sharmonic_approx_ball`
- `TauCeti.RealFracSobolev.exists_antisymm_smooth_sharmonic_approx_ball`
- `TauCeti.RealFracSobolev.not_exists_sharmonic_approx_zero_outside_same_ball`

**Sources**: [Dipierro, Savin & Valdinoci 2017](https://doi.org/10.4171/jems/684), *All functions are locally s-harmonic up to a small error*; [Dipierro, Savin & Valdinoci 2018](https://doi.org/10.1007/s12220-018-0045-z), *Local Approximation of Arbitrary Functions by Solutions of Nonlocal Equations*; [Bucur & Valdinoci 2016](https://doi.org/10.1007/978-3-319-28739-3), *Nonlocal Diffusion and Applications*; [Molica Bisci, Radulescu & Servadei 2016](https://doi.org/10.1017/cbo9781316282397), *Variational Methods for Nonlocal Fractional Problems*


### Smooth Open Sets in Finite-Dimensional Real Inner Product Spaces

`PaperLib.Analysis.FractionalSobolev.SmoothOpenSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalSobolev/SmoothOpenSet.lean) · 11 public theorems · 1 definitions · 279 lines

For a finite-dimensional real inner product space `E`, this module defines smooth open subsets `PaperLib.FractionalSobolev.IsSmoothOpenSet` via local `C^∞` boundary defining functions with nonvanishing gradient along `frontier U`, without imposing boundedness. This covers both bounded smooth domains (such as open balls) and unbounded smooth exterior sets (such as complements of closed balls, open half-spaces, and the whole space `Set.univ`), as required in nonlocal exterior Calderón and unique continuation problems.

**Main declarations**

- `PaperLib.FractionalSobolev.IsSmoothOpenSet`, `PaperLib.FractionalSobolev.isSmoothOpenSet_def`, `PaperLib.FractionalSobolev.isSmoothOpenSet_iff`, `PaperLib.FractionalSobolev.IsSmoothOpenSet.isOpen`: predicate for smooth open subsets of `E`, unfolding lemmas, and openness projection.
- `PaperLib.FractionalSobolev.isSmoothOpenSet_empty`, `PaperLib.FractionalSobolev.isSmoothOpenSet_univ`, `PaperLib.FractionalSobolev.isSmoothOpenSet_of_global_defining`, `PaperLib.FractionalSobolev.isSmoothOpenSet_ball`, `PaperLib.FractionalSobolev.isSmoothOpenSet_compl_closedBall`, `PaperLib.FractionalSobolev.isSmoothOpenSet_halfSpace`, `PaperLib.FractionalSobolev.isSmoothOpenSet_union_of_disjoint_closure`: basic constructors, global sublevel criterion, open balls, exterior complements of closed balls, open half-spaces, and unions with disjoint closures.
- `PaperLib.FractionalSobolev.not_isSmoothOpenSet_compl_singleton`: negative sharpness witness showing that punctured spaces `{x₀}ᶜ` fail `IsSmoothOpenSet` in any nontrivial finite-dimensional real inner product space.

**Sources**: [Grubb 2014](https://doi.org/10.1016/j.aim.2014.09.018), *Fractional Laplacians on domains, a development of Hörmander's theory of μ-transmission pseudodifferential operators*; [Ros-Oton & Serra 2013](https://doi.org/10.1016/j.matpur.2013.06.003), *The Dirichlet problem for the fractional Laplacian: Regularity up to the boundary*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*


### Spectral Fractional Laplacians, Radial Fourier Multipliers, and Supercritical C₀ Embeddings

`PaperLib.Analysis.FractionalSobolev.SpectralLaplacian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalSobolev/SpectralLaplacian.lean) · 76 public theorems · 10 definitions · 1,490 lines

For a finite-dimensional real inner product space `E` equipped with Lebesgue measure `volume`, this module develops real radial Fourier multipliers, spectral fractional and weak Laplacians, and supercritical `C₀` embeddings on `PaperLib.RealFracSobolev`.

**Main declarations**

- `TauCeti.fourierInv_lp_eq_dilate_fourier`, `TauCeti.fourierInv_lp_eq_fourier_dilate`, `TauCeti.star_fourier_lp_eq`, `TauCeti.star_fourierInv_lp_eq`, `TauCeti.realRadialMultiplierLp`, `TauCeti.ofReal_compLp_realRadialMultiplierLp`, `TauCeti.RealFracSobolev.ofRealRadialMultiplier`.
- `TauCeti.RealFracSobolev.spectralRieszLp`, `TauCeti.RealFracSobolev.fracLapLp`, `TauCeti.RealFracSobolev.weakLaplacianLp`, `TauCeti.RealFracSobolev.integral_mul_laplacian_eq_weakLaplacianLp`, `TauCeti.RealFracSobolev.fracLaplacianPairing_eq_integral_fracLapLp`.
- `TauCeti.HasSpectralFracLaplacianL2`, `TauCeti.HasSpectralFracLaplacianL2.unique`, `TauCeti.hasSpectralFracLaplacianL2_iff_of_memLp_two`, `TauCeti.hasSpectralFracLaplacianL2_iff_memLp_bochnerFourier_of_integrable`, `TauCeti.HasSpectralFracLaplacianL2.memLp_two_of_integrable`, `TauCeti.HasSpectralFracLaplacianL2.existsUnique_realFracSobolev_of_integrable`, `TauCeti.HasSpectralFracLaplacianL2.norm_toLp_sq_le_of_integrable`.
- `TauCeti.RealFracSobolev.sobolevSupConst`, `TauCeti.RealFracSobolev.toZeroAtInftyCLM`, `TauCeti.RealFracSobolev.norm_toZeroAtInftyCLM_le`, `TauCeti.RealFracSobolev.ae_abs_le_sobolevSupConst_mul_norm`, `TauCeti.RealFracSobolev.eLpNorm_toLp_top_le`, `MeasureTheory.bochnerFourier_gaussian_innerProductSpace`, `TauCeti.exists_nonzero_hasSpectralFracLaplacianL2_gaussian`, `TauCeti.RealFracSobolev.not_integrable_inv_one_add_rpow_two_pi_norm_finrank`.

**Sources**: [Kwaśnicki 2017](https://doi.org/10.1515/fca-2017-0002), *Ten Equivalent Definitions of the Fractional Laplace Operator*; [Servadei & Valdinoci 2012](https://doi.org/10.3934/dcds.2013.33.2105), *Variational methods for non-local operators of elliptic type*; [Di Nezza, Palatucci & Valdinoci 2011](https://doi.org/10.1016/j.bulsci.2011.12.004), *Hitchhiker's guide to the fractional Sobolev spaces*; [Triebel 1983](https://doi.org/10.1007/978-3-0346-0416-1), *Theory of Function Spaces*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*


### The 1D Odd Exterior-Step Fractional Harmonic Profile

`PaperLib.Analysis.FractionalSobolev.StepHarmonic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalSobolev/StepHarmonic.lean) · 19 public theorems · 3 definitions · 1,163 lines

For `0 < s < 1` and `R > 0`, this module proves that the rescaled odd exterior-step profile `ζ_R(x) = R * ζ₁(x / R)` (`oneDimStepHarmonic s R`) solves `(-Δ)^s ζ_R = 0` pointwise on `(-R, R)` and establishes the continuity and locally uniform convergence `q_R(x) = ζ_R(x) / x → c₀(s) > 0` in `C_loc(ℝ)` as `R → ∞` under standard Lean axioms.

**Main declarations**

- `TauCeti.RealFracSobolev.oneDimStepHarmonic`
- `TauCeti.RealFracSobolev.oneDimStepSlopeConst`
- `TauCeti.RealFracSobolev.oneDimStepSlope`
- `TauCeti.RealFracSobolev.fracLaplacianPointwise_oneDimStepHarmonicUnit`
- `TauCeti.RealFracSobolev.continuous_oneDimStepHarmonic`
- `TauCeti.RealFracSobolev.isLocC11On_oneDimStepHarmonic`
- `TauCeti.RealFracSobolev.memWeightedLs_oneDimStepHarmonic`
- `TauCeti.RealFracSobolev.fracLaplacianPointwise_oneDimStepHarmonic`
- `TauCeti.RealFracSobolev.oneDimStepSlopeConst_pos`
- `TauCeti.RealFracSobolev.continuous_oneDimStepSlope`
- `TauCeti.RealFracSobolev.tendsto_oneDimStepSlope_uniformOn_compact`
- `TauCeti.RealFracSobolev.not_tendstoUniformly_oneDimStepSlope_univ`

**Sources**: [Bucur 2016](https://doi.org/10.3934/cpaa.2016.15.657), *Some observations on the Green function for the ball in the fractional Laplace framework*; [Bogdan 1999](https://doi.org/10.4064/sm-133-1-53-92), *Potential theory for the α-stable Schrödinger operator on bounded Lipschitz domains*; [Bucur & Valdinoci 2016](https://doi.org/10.1007/978-3-319-28739-3), *Nonlocal Diffusion and Applications*; [Stein 1971](https://doi.org/10.1515/9781400883882), *Singular Integrals and Differentiability Properties of Functions*


### Supercritical `L^∞` Embedding and Banach Algebra Structure for Real Fractional Sobolev Spaces

`PaperLib.Analysis.FractionalSobolev.SupercriticalAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalSobolev/SupercriticalAlgebra.lean) · 37 public theorems · 5 definitions · 603 lines

For a finite-dimensional real inner product space `E` and fractional order `s : ℝ` in the supercritical regime `dim E < 2s`, every element `u : PaperLib.RealFracSobolev E s` admits a unique continuous representative vanishing at infinity `toZeroAtInftyCLM hs u : C₀(E, ℝ)`.

**Main declarations**

- `TauCeti.RealFracSobolev.toLpTopCLM`, `TauCeti.RealFracSobolev.toLpTopCLM_def`: supercritical continuous linear embedding `RealFracSobolev E s →L[ℝ] Lp ℝ ∞ volume`.
- `TauCeti.RealFracSobolev.coeFn_toLpTopCLM_ae`, `TauCeti.RealFracSobolev.toLp_ae_eq_toLpTopCLM`, `TauCeti.RealFracSobolev.memLp_top_toLp`, `TauCeti.RealFracSobolev.toLpTopCLM_injective`, `TauCeti.RealFracSobolev.norm_toLpTopCLM_apply_eq`, `TauCeti.RealFracSobolev.eLpNorm_top_toLp_eq`, `TauCeti.RealFracSobolev.norm_toLpTopCLM_apply_le`, `TauCeti.RealFracSobolev.abs_toZeroAtInftyCLM_le_opNorm_mul`, `TauCeti.RealFracSobolev.ae_abs_toLp_le`, `TauCeti.RealFracSobolev.norm_toLpTopCLM_eq`, `TauCeti.RealFracSobolev.norm_toZeroAtInftyCLM_pos`, `TauCeti.RealFracSobolev.norm_toLpTopCLM_pos`: almost-everywhere compatibility, exact `L^∞` / `C₀` norm equalities, uniform and a.e. pointwise bounds, and strict positivity of the embedding operator norm.
- `TauCeti.RealFracSobolev.instNormedAddCommGroupCLMEnd`, `TauCeti.RealFracSobolev.instNormedSpaceCLMEnd`, `TauCeti.RealFracSobolev.memLp_mul_toLp`, `TauCeti.RealFracSobolev.mulCLM`, `TauCeti.RealFracSobolev.mulCLM_def`, `TauCeti.RealFracSobolev.toZeroAtInftyCLM_mulCLM`, `TauCeti.RealFracSobolev.toZeroAtInftyCLM_mulCLM_eq`, `TauCeti.RealFracSobolev.toLp_mulCLM_ae`, `TauCeti.RealFracSobolev.toLpTopCLM_mulCLM_ae`, `TauCeti.RealFracSobolev.mulCLM_comm`, `TauCeti.RealFracSobolev.mulCLM_assoc`, `TauCeti.RealFracSobolev.mulCLM_ofCompactSupport`, `TauCeti.RealFracSobolev.mono_mulCLM`, `TauCeti.RealFracSobolev.norm_mulCLM_apply_le`, `TauCeti.RealFracSobolev.norm_mulCLM_pos`: supercritical continuous bilinear multiplication on `RealFracSobolev E s` and its algebraic and analytic API.
- `TauCeti.RealFracSobolev.mulPow`, `TauCeti.RealFracSobolev.mulPow_def`, `TauCeti.RealFracSobolev.mulPow_zero`, `TauCeti.RealFracSobolev.mulPow_one`, `TauCeti.RealFracSobolev.mulPow_add_two`, `TauCeti.RealFracSobolev.mulPow_succ_of_pos`, `TauCeti.RealFracSobolev.mulPow_zero_left`, `TauCeti.RealFracSobolev.mulPow_add`, `TauCeti.RealFracSobolev.toZeroAtInftyCLM_mulPow`, `TauCeti.RealFracSobolev.toLp_mulPow_ae`, `TauCeti.RealFracSobolev.toLpTopCLM_mulPow_ae`, `TauCeti.RealFracSobolev.mono_mulPow`, `TauCeti.RealFracSobolev.norm_mulPow_le`: iterated supercritical `m`-fold product on `RealFracSobolev E s`, representative compatibility, and quantitative power norm bound for `1 ≤ m`.

**Sources**: [Runst & Sickel 1996](https://doi.org/10.1515/9783110812411), *Sobolev Spaces of Fractional Order, Nemytskij Operators, and Nonlinear Partial Differential Equations*; [Bahouri, Chemin & Danchin 2011](https://doi.org/10.1007/978-3-642-16830-7), *Fourier Analysis and Nonlinear Partial Differential Equations*; [Di Nezza, Palatucci & Valdinoci 2011](https://doi.org/10.1016/j.bulsci.2011.12.004), *Hitchhiker's guide to the fractional Sobolev spaces*; [Triebel 1983](https://doi.org/10.1007/978-3-0346-0416-1), *Theory of Function Spaces*; [Leoni 2023](https://doi.org/10.1090/gsm/229), *A First Course in Fractional Sobolev Spaces*


### Fractional Torsion Identities

`PaperLib.Analysis.FractionalSobolev.Torsion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalSobolev/Torsion.lean) · 21 public theorems · 3 definitions · 1,285 lines

This module computes the exact pointwise fractional Laplacian `(-Δ)^s` (`0 < s < 1`) of the one-dimensional and `n`-dimensional unit-ball torsion profiles `(1 - ‖y‖^2)_+^s`:

1. **Exact 1D fractional torsion identity (`oneDimTorsion`, `fracLaplacianPointwise_oneDimTorsion`)**: for `φ(y) = (max (1 - y^2) 0)^s` and every `x ∈ (-1, 1)`, the symmetric second-difference integrand is absolutely integrable and satisfies `(-Δ)^s φ(x) = c_{1, 2s} * (π / sin (π * s))`, proved by a pure-real principal-value computation via the Möbius substitution `y = x ± R / z`, Tonelli cancellation, integration by parts, and Euler's beta reflection integral.
2. **Exact `n`-dimensional ball torsion identity (`ballTorsion`, `fracLaplacianPointwise_ballTorsion`, `fracLaplacianPointwise_ballTorsion_rescaled`)**: for `ψ(y) = (max (1 - ‖y‖^2) 0)^s` on any nontrivial finite-dimensional real inner product space `E`, polar coordinates reduce every radial slice through `x ∈ ball 0 1` to the 1D torsion identity, yielding the constant `ballTorsionConst (Module.finrank ℝ E) s` and its rescaled version on arbitrary balls `ball x₀ r`.

**Main declarations**

- `MeasureTheory.oneDimTorsion`, `MeasureTheory.oneDimTorsion_def`, `MeasureTheory.oneDimTorsion_nonneg`, `MeasureTheory.oneDimTorsion_le_one`, `MeasureTheory.oneDimTorsion_neg`, `MeasureTheory.oneDimTorsion_zero`, `MeasureTheory.oneDimTorsion_eq_zero_of_one_le_abs`, `MeasureTheory.continuous_oneDimTorsion`, `MeasureTheory.memWeightedLs_oneDimTorsion`, `MeasureTheory.integrable_second_diff_oneDimTorsion`, `MeasureTheory.fracLaplacianPointwise_oneDimTorsion`: the 1D torsion profile, basic API, integrability, and exact constant fractional Laplacian.
- `MeasureTheory.ballTorsion`, `MeasureTheory.ballTorsion_def`, `MeasureTheory.ballTorsionConst`, `MeasureTheory.ballTorsionConst_def`, `MeasureTheory.ballTorsionConst_pos`, `MeasureTheory.ballTorsion_nonneg`, `MeasureTheory.ballTorsion_le_one`, `MeasureTheory.ballTorsion_zero`, `MeasureTheory.ballTorsion_eq_zero_of_one_le_norm`, `MeasureTheory.continuous_ballTorsion`, `MeasureTheory.memWeightedLs_ballTorsion`, `MeasureTheory.fracLaplacianPointwise_ballTorsion`, `MeasureTheory.fracLaplacianPointwise_ballTorsion_rescaled`: the `n`-dimensional ball torsion profile, positivity of its constant, and exact/rescaled fractional Laplacian identities.

**Sources**: [Ros-Oton & Serra 2013](https://doi.org/10.1016/j.matpur.2013.06.003), *The Dirichlet problem for the fractional Laplacian: Regularity up to the boundary*; [Bucur 2016](https://doi.org/10.3934/cpaa.2016.15.657), *Some observations on the Green function for the ball in the fractional Laplace framework*; [Bucur & Valdinoci 2016](https://doi.org/10.1007/978-3-319-28739-3), *Nonlocal Diffusion and Applications*; [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*


### Trapping Potentials, Compact Embeddings, and Fractional Schrödinger Form

`PaperLib.Analysis.FractionalSobolev.TrappingCompactness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalSobolev/TrappingCompactness.lean) · 78 public theorems · 20 definitions · 1,341 lines

For a finite-dimensional real inner product space `E` (`N = Module.finrank ℝ E`) and `0 < s`, this module develops the weighted Sobolev spaces, global compact-embedding theory, and fractional Schrödinger bilinear form for `(-Δ)^s + V` with coercive locally bounded trapping potentials:

1. **Coercive locally bounded trapping potentials (`IsTrappingPotential`) and inhomogeneous weighted fractional Sobolev space (`InhomogWeightedFracSobolev`, `2 * s < N`)**: a.e.-strongly measurable `V ≥ 0` bounded above on balls with `Tendsto V (cobounded E) atTop`, finite sublevel measure, unconditional Hilbert completeness, equivalence with `Integrable (V * u²)`, and smooth compact-support lifts.
2. **Global compact embeddings into `L^q(E)` for `2 ≤ q < 2^*_s`**: weak-to-strong convergence, sequential compactness, and `IsCompactOperator` of `toLpQCLM` and `toL2CLM` under `Tendsto V (cobounded E) atTop`, together with Euclidean witnesses.
3. **Fractional Schrödinger form and shifted dual operators**: `schrodingerForm`, `schrodingerEnergy`, `rieszBilin`, `l2DualEmbed`, `shiftedSchrodingerOp`.
4. **Dimension-free inhomogeneous energy space (`InhomogFracSobolev`, all `N`)**: unconditional Hilbert completeness, linear isometry equivalence with `InhomogWeightedFracSobolev` when `2 * s < N`, global `L²` weak-to-strong convergence, and compact embeddings into `L^q(E)` for every `2 ≤ q < ∞` when `N ≤ 2 * s` (`[Nontrivial E]`).

**Main declarations**

- `PaperLib.RealFracSobolev.IsTrappingPotential`, `measure_sublevel_lt_top`, `measure_one_add_sublevel_lt_top`, `isTrappingPotential_norm_sq_euclidean`, `not_isTrappingPotential_zero_euclidean`.
- `PaperLib.RealFracSobolev.InhomogWeightedFracSobolev`, `integrable_one_add_mul_sq_iff`, `mkOfIntegrablePotential`, `instCompleteSpace`, `toL2CLM`, `toLpQCLM`, `ofCompactSupport`.
- `PaperLib.RealFracSobolev.InhomogWeightedFracSobolev.tendsto_integral_sq_sub_zero_of_weak`, `tendsto_integral_abs_sub_rpow_zero_of_weak`, `tendsto_toLpQCLM_of_weak`, `exists_subseq_tendsto_toLpQCLM`, `isCompactOperator_toLpQCLM`, `isCompactOperator_toL2CLM`.
- `PaperLib.RealFracSobolev.InhomogWeightedFracSobolev.schrodingerForm`, `schrodingerEnergy`, `rieszBilin`, `l2DualEmbed`, `shiftedSchrodingerOp`.
- `PaperLib.RealFracSobolev.InhomogFracSobolev`, `InhomogFracSobolev.instCompleteSpace`, `InhomogFracSobolev.toFracSobolevCLM`, `InhomogFracSobolev.toL2CLM`, `InhomogFracSobolev.equivInhomogWeightedFracSobolev`, `InhomogFracSobolev.exists_weak_tendsto_subseq`, `InhomogFracSobolev.tendsto_integral_sq_sub_zero_of_weak`, `InhomogFracSobolev.toLpQCLMOfFinrankLe`, `InhomogFracSobolev.tendsto_toLpQCLMOfFinrankLe_of_weak`, `InhomogFracSobolev.exists_subseq_tendsto_toLpQCLMOfFinrankLe`, `InhomogFracSobolev.isCompactOperator_toLpQCLMOfFinrankLe`.

**Sources**: [Frank & Lenzmann 2013](https://doi.org/10.1007/s11511-013-0095-9), *Uniqueness of non-linear ground states for fractional Laplacians in R*; [Chang & Wang 2013](https://doi.org/10.1088/0951-7715/26/2/479), *Ground state of scalar field equations involving a fractional Laplacian with general nonlinearity*; [Zhang 2000](https://doi.org/10.1007/pl00001512), *Stability of standing waves for nonlinear Schrödinger equations with unbounded potentials*; [Ambrosio 2021](https://doi.org/10.1007/978-3-030-60220-8), *Nonlinear Fractional Schrödinger Equations in R^N*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*


### Spectral Gap and Fredholm Splitting for Trapping Fractional Schrödinger Operators

`PaperLib.Analysis.FractionalSobolev.TrappingSpectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalSobolev/TrappingSpectrum.lean) · 28 public theorems · 6 definitions · 1,040 lines

Flags: 2 formalization caveats

For a finite-dimensional real inner product space `E` (`N = Module.finrank ℝ E`), `0 < s < 1` with `2 * s < N`, and a coercive locally bounded trapping potential `V : E → ℝ` (`IsTrappingPotential`), this module develops the principal spectral theory and Fredholm alternative for the fractional Schrödinger operator `(-Δ)^s + V` on `InhomogWeightedFracSobolev`:

1. **Principal eigenvalue `μ₁` and nonnegative normalized eigenfunction `φ₁`**: positive Rayleigh minimum `principalEigval`, nonnegative `L²`-normalized `principalEigfun`, weak eigenfunction equation `schrodingerForm_principalEigfun`, and Gagliardo sign-rigidity and simplicity `principalEigenspace_iff`.
2. **Spectral gap `μ₂ > μ₁` and Fredholm splitting**: orthogonal complement `principalOrthogonal = (ℝ ∙ φ₁)ᗮ`, second Rayleigh eigenvalue `secondEigval`, strict spectral gap `principalEigval_lt_secondEigval`, coercivity on `principalOrthogonal` (`exists_coercive_on_principalOrthogonal`), closed codimension-`1` range `{ℓ | ℓ φ₁ = 0}`, and the augmented continuous linear isomorphism `augmentedFredholmEquiv : principalOrthogonal × ℝ ≃L[ℝ] StrongDual ℝ ℋ`.

**Main declarations**

- `TauCeti.RealFracSobolev.InhomogWeightedFracSobolev.principalEigval`, `TauCeti.RealFracSobolev.InhomogWeightedFracSobolev.principalEigfun`, `TauCeti.RealFracSobolev.InhomogWeightedFracSobolev.principalEigval_pos`, `TauCeti.RealFracSobolev.InhomogWeightedFracSobolev.principalEigval_mul_norm_toL2_sq_le`, `TauCeti.RealFracSobolev.InhomogWeightedFracSobolev.schrodingerForm_principalEigfun`, `TauCeti.RealFracSobolev.InhomogWeightedFracSobolev.sign_ae_of_principalEigenfunction`, `TauCeti.RealFracSobolev.InhomogWeightedFracSobolev.principalEigenspace_iff`.
- `TauCeti.RealFracSobolev.InhomogWeightedFracSobolev.principalOrthogonal`, `TauCeti.RealFracSobolev.InhomogWeightedFracSobolev.mem_principalOrthogonal_iff`, `TauCeti.RealFracSobolev.InhomogWeightedFracSobolev.secondEigval`, `TauCeti.RealFracSobolev.InhomogWeightedFracSobolev.secondEigval_mul_norm_toL2_sq_le`, `TauCeti.RealFracSobolev.InhomogWeightedFracSobolev.principalEigval_lt_secondEigval`, `TauCeti.RealFracSobolev.InhomogWeightedFracSobolev.exists_coercive_on_principalOrthogonal`, `TauCeti.RealFracSobolev.InhomogWeightedFracSobolev.ker_shiftedSchrodingerOp_principalEigval`, `TauCeti.RealFracSobolev.InhomogWeightedFracSobolev.l2DualEmbed_principalEigfun_not_mem_image`, `TauCeti.RealFracSobolev.InhomogWeightedFracSobolev.range_shiftedSchrodingerOp_eq_map`, `TauCeti.RealFracSobolev.InhomogWeightedFracSobolev.coe_range_shiftedSchrodingerOp`, `TauCeti.RealFracSobolev.InhomogWeightedFracSobolev.isClosed_range_shiftedSchrodingerOp`, `TauCeti.RealFracSobolev.InhomogWeightedFracSobolev.finrank_quotient_range_shiftedSchrodingerOp`, `TauCeti.RealFracSobolev.InhomogWeightedFracSobolev.augmentedFredholmEquiv`.

**Sources**: [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Zhang 2000](https://doi.org/10.1007/pl00001512), *Stability of standing waves for nonlinear Schrödinger equations with unbounded potentials*; [Chang & Wang 2013](https://doi.org/10.1088/0951-7715/26/2/479), *Ground state of scalar field equations involving a fractional Laplacian with general nonlinearity*; [Yosida 1965](https://doi.org/10.1007/978-3-642-52814-9), *Functional Analysis*; [Cazenave 2003](https://doi.org/10.1090/cln/010), *Semilinear Schrödinger Equations*


### Positive-Part Level Truncations and Fractional Dirichlet Monotonicity

`PaperLib.Analysis.FractionalSobolev.Truncation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalSobolev/Truncation.lean) · 54 public theorems · 2 definitions · 773 lines

For nonnegative level thresholds `0 ≤ c`, this module develops the shifted positive-part level truncation `(u - c)_+ = max (u - c) 0` on `L^p`, `L^2`, and the real fractional Sobolev Hilbert space `PaperLib.RealFracSobolev E s` (`0 < s < 1`):

1. **Pointwise real inequalities**: nonnegativity, modulus contraction (`0 ≤ c`, together with sharpness for `c < 0`), `1`-Lipschitz continuity, monotonicity `(max (a - c) 0 - max (b - c) 0)² ≤ (a - b)(max (a - c) 0 - max (b - c) 0)`, square splitting `((a - b) - ((a - c)_+ - (b - c)_+))² + ((a - c)_+ - (b - c)_+)² ≤ (a - b)²`, quadratic Markov domination `(a - c)_+ ≤ a² / c` (`0 < c`), multiplicative coercivity, and relative level-shift stability `|(a - c)_+ - (a - d)_+| ≤ (|c - d| / min c d) |a|` (`0 < c, d`).
2. **Measure-agnostic `L^p` and `L^2` level truncation (`posPartSubLp`)**: `eLpNorm` and `MemLp` stability for arbitrary `p : ℝ≥0∞` and measures `μ`, `1`-Lipschitz norm contraction, tower composition `((f - c)_+ - d)_+ = (f - (c + d))_+`, characterization of essential upper bounds `(f - c)_+ = 0 ↔ f ≤ c` almost everywhere, joint Lipschitz stability and continuity in `(f, c)` for `0 < c, d`, `L^1` integrability and Markov bound `∫ (f - c)_+ dμ ≤ ‖f‖² / c` (`0 < c`) on `L^2(μ)`, and `L^2(μ)` inner product coercivity `0 ≤ ‖(f - c)_+‖² ≤ ⟪f, (f - c)_+⟫_ℝ`.
3. **Fractional Sobolev level truncation (`posPartSub`) and Dirichlet form monotonicity**: Gagliardo difference-quotient subadditivity `G_s(f - (f - c)_+) + G_s((f - c)_+) ≤ G_s(f)`, closure of `RealFracSobolev E s` (`0 < s < 1`) under `posPartSub`, seminorm splitting `[u - v]_{H^s}² + [v]_{H^s}² ≤ [u]_{H^s}²`, and polarization coercivity `0 ≤ [v]_{H^s}² ≤ B_s(u, v)` and `0 ≤ ‖v‖_{H^s}² ≤ ⟪u, v⟫_{H^s}` for `v = u.posPartSub`.
4. **Strict seminorm positivity and domain-authentic witnesses**: strict positive definiteness `fracSeminormSq u = 0 ↔ u = 0` for `[Nontrivial E]` and `0 ≤ s`, a concrete smooth bump witness on `EuclideanSpace ℝ (Fin 1)` at `s = 1 / 2` with `c > 0`, `v ≠ 0`, `v ≠ u`, and `0 < fracDirichletForm u v`, and failure of `MemLp` for `x ↦ max (0 - c) 0` whenever `c < 0` on nontrivial Euclidean spaces.

**Main declarations**

- `TauCeti.RealFracSobolev.sub_posPart_sub_sq_add_sq_le`, `TauCeti.RealFracSobolev.posPart_sub_le_sq_div`, `TauCeti.RealFracSobolev.abs_posPart_sub_level_sub_le`: pointwise square-splitting, quadratic Markov, and relative level-shift inequalities.
- `TauCeti.RealFracSobolev.eLpNorm_posPart_sub_le`, `MeasureTheory.MemLp.posPart_sub`, `TauCeti.RealFracSobolev.posPartSubLp`, `TauCeti.RealFracSobolev.norm_posPartSubLp_sub_le`, `TauCeti.RealFracSobolev.continuousOn_posPartSubLp_of_pos`, `TauCeti.RealFracSobolev.integral_posPartSubLp_le`, `TauCeti.RealFracSobolev.posPartSubLp_eq_zero_iff_ae_le`, `TauCeti.RealFracSobolev.inner_posPartSubLp_nonneg`: `L^p` and `L^2` level truncation operator, joint stability, Markov `L^1` bound, and coercivity.
- `TauCeti.RealFracSobolev.posPartSub`, `TauCeti.RealFracSobolev.toLp_posPartSub`, `TauCeti.RealFracSobolev.fracSeminormSq_sub_posPartSub_add_le`, `TauCeti.RealFracSobolev.fracSeminormSq_posPartSub_le_fracDirichletForm`, `TauCeti.RealFracSobolev.fracDirichletForm_posPartSub_nonneg`, `TauCeti.RealFracSobolev.norm_posPartSub_le`: fractional Sobolev level truncation and nonlocal Dirichlet form monotonicity (`0 < s < 1`).
- `TauCeti.RealFracSobolev.fracSeminormSq_eq_zero_iff`, `TauCeti.RealFracSobolev.exists_posPartSub_pos_fracDirichletForm`, `TauCeti.RealFracSobolev.not_memLp_posPart_sub_zero_oneDim`: strict seminorm positivity and positive/negative witnesses on Euclidean spaces.

**Sources**: [Di Castro, Kuusi & Palatucci 2015](https://doi.org/10.1016/j.anihpc.2015.04.003), *Local behavior of fractional p-minimizers*; [Di Nezza, Palatucci & Valdinoci 2011](https://doi.org/10.1016/j.bulsci.2011.12.004), *Hitchhiker's guide to the fractional Sobolev spaces*; [Leoni 2023](https://doi.org/10.1090/gsm/229), *A First Course in Fractional Sobolev Spaces*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*


### Unique Continuation Principle for the Fractional Laplacian on `L_s(E)`

`PaperLib.Analysis.FractionalSobolev.UniqueContinuation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalSobolev/UniqueContinuation.lean) · 9 public theorems · 0 definitions · 1,253 lines

For a nontrivial finite-dimensional real inner product space `E` of dimension `n = Module.finrank ℝ E` and fractional order `0 < s < 1`, this module proves the Unique Continuation Principle (UCP) for the distributional fractional Laplacian `(-Δ)^s` on the weighted tail space `L_s(E)` via an elementary (under standard Lean axioms) analytic-continuation argument, together with its corollaries on `L^p(E)` (`1 ≤ p ≤ ∞`), bounded measurable functions, 1D half-order bounded data (`s = 1 / 2`), and the real fractional Sobolev space `RealFracSobolev E s`:

1. **Exterior moment vanishing**: if `g ∈ L_s(E)` vanishes a.e. on a nonempty open set `V` and `IsFracLaplacianZeroOn s g V`, then `∫ z in Vᶜ, g z * (‖x - z‖²)^{-(β + m)} dz = 0` for all `m : ℕ` and all `x` in a ball `ball x₀ r` well inside `V`, where `β = (n + 2s) / 2`. This is proved by induction on `m`, applying the Euclidean Laplacian under the integral sign along `stdOrthonormalBasis ℝ E`.
2. **Holomorphic continuation in the extension variable `ζ = y²`**: for fixed `x ∈ ball x₀ r`, the exterior integral `ζ ↦ ∫ z in Vᶜ, g(z) (‖x - z‖² + ζ)^{-β} dz` is holomorphic on the half-plane `{ζ : ℂ | -(r² / 2) < ζ.re}` and has all derivatives vanishing at `ζ = 0`, whence `csPoissonExtension s g x y = 0` for all `x ∈ ball x₀ r` and `y > 0`.
3. **Spatial holomorphic continuation and trace recovery**: for fixed `y > 0` and any `x₁ ∈ E`, complexifying the line `x₀ + τ (x₁ - x₀)` on a horizontal strip `{τ : ℂ | |τ.im| < δ}` extends `csPoissonExtension s g · y = 0` to all of `E`, and `ae_eq_zero_of_csPoissonExtension_eq_zero` concludes `g =ᵐ[volume] 0`.
4. **Corollaries and sharpness witnesses**: UCP on `volume.restrict V`, `L^p(E)` (`1 ≤ p ≤ ∞`), bounded measurable functions, 1D half-Laplacian (`s = 1 / 2`), and `RealFracSobolev E s` (both in distributional and Dirichlet-form formulations), plus sharpness witnesses showing neither local vanishing of `g` nor local vanishing of `(-Δ)^s g` may be omitted.

**Main declarations**

- `TauCeti.RealFracSobolev.ae_eq_zero_of_memWeightedLs_of_isFracLaplacianZeroOn`: unique continuation principle for `(-Δ)^s` on `L_s(E)` (`0 < s < 1`).
- `TauCeti.RealFracSobolev.ae_eq_zero_of_memWeightedLs_of_ae_restrict_of_isFracLaplacianZeroOn`: restriction-measure variant of UCP on `L_s(E)`.
- `TauCeti.RealFracSobolev.ae_eq_zero_of_memLp_of_isFracLaplacianZeroOn`: UCP on `L^p(E)` for all `1 ≤ p ≤ ∞`.
- `TauCeti.RealFracSobolev.ae_eq_zero_of_bounded_of_isFracLaplacianZeroOn`: UCP for essentially bounded a.e. strongly measurable functions on `E`.
- `TauCeti.RealFracSobolev.ae_eq_zero_of_bounded_of_isFracLaplacianZeroOn_real_half`: one-dimensional half-Laplacian (`s = 1 / 2`) UCP for `L^∞(ℝ)`.
- `TauCeti.RealFracSobolev.eq_zero_of_isFracLaplacianZeroOn`, `TauCeti.RealFracSobolev.eq_zero_of_ucp`: UCP in `RealFracSobolev E s` (distributional and fractional Dirichlet-form versions).
- `TauCeti.RealFracSobolev.exists_nonzero_const_isFracLaplacianZeroOn`, `TauCeti.RealFracSobolev.exists_nonzero_memWeightedLs_ae_zero_on_ball`: hypothesis-sharpness witnesses showing both UCP hypotheses are essential.

**Sources**: [Fall & Felli 2014](https://doi.org/10.1080/03605302.2013.825918), *Unique Continuation Property and Local Asymptotics of Solutions to Fractional Elliptic Equations*; [Ghosh, Salo & Uhlmann 2020](https://doi.org/10.2140/apde.2020.13.455), *The Calderón problem for the fractional Schrödinger equation*; [Rüland 2016](https://doi.org/10.1090/tran/6758), *On quantitative unique continuation properties of fractional Schrödinger equations: Doubling, vanishing order and nodal domain estimates*; [Bucur & Valdinoci 2016](https://doi.org/10.1007/978-3-319-28739-3), *Nonlocal Diffusion and Applications*; [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*


### Regularity of the Unit-Interval 1D Step-Data Fractional Poisson Profile

`PaperLib.Analysis.FractionalSobolev.UnitStepHarmonic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalSobolev/UnitStepHarmonic.lean) · 14 public theorems · 1 definitions · 764 lines

For `0 < s < 1`, this module defines the one-dimensional odd exterior-step fractional Poisson profile `ζ₁` (`oneDimStepHarmonicUnit s`) on `(-1, 1)` with exterior values `±1` on `ℝ \ (-1, 1)`, derives its Beta-type integral representation via `u = (t^2 - 1) / (t^2 - x^2)`, and proves global boundedness `|ζ₁| ≤ 1`, global continuity, local `C^{1,1}` regularity on `(-1, 1)`, strict monotonicity on `[-1, 1]`, and weighted fractional integrability `ζ₁ ∈ L^1_s(ℝ)` under standard Lean axioms.

**Main declarations**

- `TauCeti.RealFracSobolev.oneDimStepHarmonicUnit`
- `TauCeti.RealFracSobolev.integrableOn_step_kernel`
- `TauCeti.RealFracSobolev.abs_oneDimStepHarmonicUnit_le_one`
- `TauCeti.RealFracSobolev.hasDerivAt_oneDimStepHarmonicUnit`
- `TauCeti.RealFracSobolev.continuous_oneDimStepHarmonicUnit`
- `TauCeti.RealFracSobolev.isLocC11On_oneDimStepHarmonicUnit`
- `TauCeti.RealFracSobolev.strictMonoOn_oneDimStepHarmonicUnit`
- `TauCeti.RealFracSobolev.not_strictMono_oneDimStepHarmonicUnit`
- `TauCeti.RealFracSobolev.memWeightedLs_of_bounded_aestronglyMeasurable`
- `TauCeti.RealFracSobolev.memWeightedLs_oneDimStepHarmonicUnit`

**Sources**: [Bucur 2016](https://doi.org/10.3934/cpaa.2016.15.657), *Some observations on the Green function for the ball in the fractional Laplace framework*; [Ros-Oton & Serra 2013](https://doi.org/10.1016/j.matpur.2013.06.003), *The Dirichlet problem for the fractional Laplacian: Regularity up to the boundary*; [Bucur & Valdinoci 2016](https://doi.org/10.1007/978-3-319-28739-3), *Nonlocal Diffusion and Applications*; [Leoni 2023](https://doi.org/10.1090/gsm/229), *A First Course in Fractional Sobolev Spaces*


### Vector-Valued Fractional Sobolev Spaces, Gelfand Triples, and Global Rellich--Poincaré Theory

`PaperLib.Analysis.FractionalSobolev.VectorSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalSobolev/VectorSpace.lean) · 81 public theorems · 21 definitions · 1,026 lines

For a finite-dimensional real inner product space `E`, target multiplicity `m : ℕ`, and fractional order `s : ℝ`, `FractionalSobolev.VecFracSobolev E m s` models `H^s(E; ℝ^m)` as an `ℓ²`-product of scalar `PaperLib.RealFracSobolev E s` components, equipped with its canonical `L²(E; ℝ^m)` embedding, homogeneous fractional Dirichlet form, zero-exterior subspace `zeroOutsideSubmodule E m s Ω`, Gelfand triple operators, global Rellich compactness, and unconditional fractional Poincaré inequalities for **all** `0 < s` on bounded domains.

**Main declarations**

- `FractionalSobolev.lpEuclideanEquivLpPi`, `FractionalSobolev.restrictL2CLM`, `FractionalSobolev.extendZeroL2CLM`, `FractionalSobolev.VecFracSobolev`, `FractionalSobolev.VecFracSobolev.coordₗᵢ`, `FractionalSobolev.VecFracSobolev.toLp`, `FractionalSobolev.VecFracSobolev.toLpCLM`, `FractionalSobolev.VecFracSobolev.fracDirichletForm`, `FractionalSobolev.VecFracSobolev.fracDirichletFormCLM`, `FractionalSobolev.VecFracSobolev.fracSeminormSq`, `FractionalSobolev.VecFracSobolev.fracSeminorm`, `FractionalSobolev.VecFracSobolev.inner_eq`, `FractionalSobolev.VecFracSobolev.norm_sq_eq`, `FractionalSobolev.VecFracSobolev.fracSeminormSq_eq_integral`, `FractionalSobolev.VecFracSobolev.fracSeminormSq_eq_zero_iff`, `FractionalSobolev.VecFracSobolev.ofCompactSupport`.
- `FractionalSobolev.VecFracSobolev.zeroOutsideSubmodule`, `FractionalSobolev.VecFracSobolev.zeroOutsideInclusionCLM`, `FractionalSobolev.VecFracSobolev.toL2DomainCLM`, `FractionalSobolev.VecFracSobolev.denseRange_toL2DomainCLM`, `FractionalSobolev.VecFracSobolev.l2ToDualCLM`, `FractionalSobolev.VecFracSobolev.injective_l2ToDualCLM`, `FractionalSobolev.VecFracSobolev.isCompactOperator_toL2DomainCLM`, `FractionalSobolev.VecFracSobolev.isCompactOperator_l2ToDualCLM`, `FractionalSobolev.VecFracSobolev.exists_toLp_norm_sq_le_fracSeminormSq_on_zeroOutside`, `FractionalSobolev.VecFracSobolev.exists_norm_sq_le_fracSeminormSq_on_zeroOutside`, `FractionalSobolev.VecFracSobolev.exists_nonzero_mem_zeroOutsideSubmodule`, `FractionalSobolev.VecFracSobolev.exists_not_mem_zeroOutsideSubmodule_ball`, `FractionalSobolev.VecFracSobolev.not_exists_poincare_on_univ`.

**Sources**: [Di Nezza, Palatucci & Valdinoci 2011](https://doi.org/10.1016/j.bulsci.2011.12.004), *Hitchhiker's guide to the fractional Sobolev spaces*; [Buffa & Ortner 2008](https://doi.org/10.1093/imanum/drn038), *Compact embeddings of broken Sobolev spaces and applications*; [Leoni 2023](https://doi.org/10.1090/gsm/229), *A First Course in Fractional Sobolev Spaces*; [Albiac & Kalton 2016](https://doi.org/10.1007/978-3-319-31557-7), *Topics in Banach Space Theory*


### Weighted Fractional Sobolev Hilbert Spaces and Zero-Outside Subspaces

`PaperLib.Analysis.FractionalSobolev.WeightedSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalSobolev/WeightedSpace.lean) · 48 public theorems · 10 definitions · 1,131 lines

For a finite-dimensional real inner product space `E` of dimension `N = Module.finrank ℝ E`, fractional order `0 < s` with `2 * s < N`, a nonnegative measurable potential `V : E → ℝ`, and a coupling parameter `0 < lam`, this module constructs the weighted fractional Sobolev Hilbert space `PaperLib.RealFracSobolev.WeightedFracSobolev` and the closed zero-outside subspace `PaperLib.RealFracSobolev.zeroOutsideSubmodule` on top of `PaperLib.RealFracSobolev E s`:

1. **Weighted fractional Sobolev inner product space (`WeightedFracSobolev`)**: elements `u ∈ RealFracSobolev E s` satisfying `∫ V(x) u(x)² dx < ∞`, equipped with the symmetric bilinear potential form `weightedPotentialForm u v = ∫ V(x) u(x) v(x) dx` and real inner product `⟪u, v⟫_ℝ = fracDirichletForm u v + lam * weightedPotentialForm u v`. Positive definiteness holds unconditionally for every nonnegative potential `V` by the homogeneous critical fractional Sobolev inequality (`exists_eLpNorm_critExp_le_fracSeminormSq`).
2. **Uniform Sobolev embeddings and Hilbert completeness under finite sublevel measure**: whenever `{x : E | V x ≤ M}` has finite Lebesgue measure for some `M > 0`, splitting `E` into the sublevel set (bounded via Hölder and `L^{2^*_s}`) and its complement (bounded via the potential energy) yields a constant `C > 0` independent of `lam ≥ lamStar > 0` such that `‖u.toFracSobolev.toLp‖² ≤ C * ‖u‖²` and `‖u.toFracSobolev‖² ≤ (1 + C) * ‖u‖²`. Consequently, `WeightedFracSobolev` embeds continuously into `RealFracSobolev E s` and `L^q(E)` (`2 ≤ q ≤ 2^*_s`), is a complete real Hilbert space (`completeSpace_of_finite_sublevel`), and enjoys weak sequential compactness and Hilbert norm splitting.
3. **Closed zero-outside subspace (`zeroOutsideSubmodule E s Ω`) and potential-well inclusion**: the submodule `{u : RealFracSobolev E s | ∀ᵐ x, x ∉ Ω → u.toLp x = 0}` is closed in `RealFracSobolev E s` (hence complete), preserved by pointwise absolute value (`0 < s < 1`), satisfies a fractional Poincaré inequality on finite-measure sets, and embeds continuously into `WeightedFracSobolev` with norm squared equal to `fracSeminormSq` whenever `V = 0` on `Ω`.

**Main declarations**

- `PaperLib.RealFracSobolev.WeightedFracSobolev`, `PaperLib.RealFracSobolev.WeightedFracSobolev.weightedPotentialForm`, `PaperLib.RealFracSobolev.WeightedFracSobolev.integrable_weightedPotential`, `PaperLib.RealFracSobolev.WeightedFracSobolev.abs_weightedPotentialForm_le`, `PaperLib.RealFracSobolev.WeightedFracSobolev.instInnerProductSpace`, `PaperLib.RealFracSobolev.WeightedFracSobolev.inner_eq`, `PaperLib.RealFracSobolev.WeightedFracSobolev.norm_sq_eq`: carrier, potential bilinear form, and real inner product space structure.
- `PaperLib.RealFracSobolev.WeightedFracSobolev.exists_toLp_norm_sq_le`, `PaperLib.RealFracSobolev.WeightedFracSobolev.toFracSobolevCLM`, `PaperLib.RealFracSobolev.WeightedFracSobolev.completeSpace_of_finite_sublevel`, `PaperLib.RealFracSobolev.WeightedFracSobolev.exists_weak_tendsto_subseq`, `PaperLib.RealFracSobolev.WeightedFracSobolev.tendsto_weak_toFracSobolev`, `PaperLib.RealFracSobolev.WeightedFracSobolev.tendsto_norm_sq_sub_of_weak`, `PaperLib.RealFracSobolev.WeightedFracSobolev.toLpQCLM`, `PaperLib.RealFracSobolev.WeightedFracSobolev.toLpQCLM_ae`, `PaperLib.RealFracSobolev.WeightedFracSobolev.exists_eLpNorm_le_mul_norm`: uniform `λ`-independent embeddings, Hilbert completeness, weak compactness, and `L^q` maps.
- `PaperLib.RealFracSobolev.zeroOutsideSubmodule`, `PaperLib.RealFracSobolev.mem_zeroOutsideSubmodule_iff`, `PaperLib.RealFracSobolev.isClosed_zeroOutsideSubmodule`, `PaperLib.RealFracSobolev.instCompleteSpace_zeroOutsideSubmodule`, `PaperLib.RealFracSobolev.exists_nonzero_mem_zeroOutsideSubmodule`, `PaperLib.RealFracSobolev.abs_mem_zeroOutsideSubmodule`, `PaperLib.RealFracSobolev.exists_norm_sq_le_fracSeminormSq_on_zeroOutside`, `PaperLib.RealFracSobolev.ofZeroOutside`, `PaperLib.RealFracSobolev.weightedPotentialForm_ofZeroOutside_eq_zero`, `PaperLib.RealFracSobolev.weightedPotentialForm_ofZeroOutside_right`, `PaperLib.RealFracSobolev.inner_ofZeroOutside_left`, `PaperLib.RealFracSobolev.norm_sq_ofZeroOutside`: closed zero-outside subspace, fractional Poincaré inequality, and potential-well embedding.
- `PaperLib.RealFracSobolev.exists_not_mem_zeroOutsideSubmodule_ball`, `PaperLib.RealFracSobolev.exists_confining_potential_witness`: domain-authentic positive and negative witnesses on nontrivial Euclidean spaces.

**Sources**: [Zhang 2000](https://doi.org/10.1007/pl00001512), *Stability of standing waves for nonlinear Schrödinger equations with unbounded potentials*; [Palatucci & Pisante 2013](https://doi.org/10.1007/s00526-013-0656-y), *Improved Sobolev embeddings, profile decomposition, and concentration-compactness for fractional Sobolev spaces*; [Ambrosio 2021](https://doi.org/10.1007/978-3-030-60220-8), *Nonlinear Fractional Schrödinger Equations in R^N*; [Cazenave 2003](https://doi.org/10.1090/cln/010), *Semilinear Schrödinger Equations*


