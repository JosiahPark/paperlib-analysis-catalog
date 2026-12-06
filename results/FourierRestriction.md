# Fourier Restriction

Area `PaperLib.Analysis.FourierRestriction` of DeepMind's PaperLib: 18 modules, 314 public theorems, 54 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AnnularCancelChart` | 1 | Single-Chart Dyadic Cancellation Bounds and Sokhotski–Plemelj Limits |
| `AnnularCancelKernel` | 28 | Dyadic Cancellation Kernels and Away-from-Hypersurface Estimates |
| `AnnularFourierCancel` | 14 | Dyadic Annular Fourier Cancellation Bounds around Regular Level Hypersurfaces |
| `DyadicInterpolation` | 9 | Dyadic Annulus Convolution Interpolation and Pentagon Bounds |
| `LatticeNonvanishing` | 4 | Evéquoz–Weth Lattice Non-Vanishing Lemma for Convolution Bilinear Forms |
| `LevelHypersurface` | 46 | Regular Level Hypersurfaces, Shape Operators, Local Graphs, and Normal Flows |
| `LevelHypersurfaceIntegral` | 14 | Local Parametric Graph Integration on Regular Level Hypersurfaces |
| `PentagonGeometry` | 25 | Dyadic-Annulus Interpolation Pentagon Geometry |
| `ShearResolvent` | 27 | Regularized Resolvent Integrals and Measure-Preserving Shear Coordinates |
| `SokhotskiPlemelj` | 38 | Sokhotski--Plemelj Estimate and Principal Value on Bounded Intervals |
| `StationaryPhase` | 17 | Multidimensional Stationary Phase and Partial-Rank Oscillatory Integrals |
| `StationaryPhaseJet` | 10 | Exterior Power Integrals and Jet Bounds for Iterated Non-Stationary Phase Operators |
| `SteinTomas` | 9 | Endpoint Stein–Tomas / Bak–Seeger Fourier Restriction Theorem |
| `SteinTomasConv` | 11 | Gamma–Laplace Vertical Bounds and `L²` Convolution Operators |
| `SteinTomasGraph` | 5 | Uniform Partial-Rank Graph Stationary Phase, `TT*` Duality, and Graph Fourier Restriction |
| `SteinTomasKernel` | 28 | Analytic Family of Oscillatory Convolution Kernels for the Stein–Tomas Theorem |
| `SurfaceFourier` | 25 | Surface Fourier Transform and Littman Decay on Regular Level Hypersurfaces |
| `TubularResolventDecay` | 3 | Tubular Principal-Value and Limiting-Absorption Oscillatory Decay |

### Single-Chart Dyadic Cancellation Bounds and Sokhotski–Plemelj Limits

`PaperLib.Analysis.FourierRestriction.AnnularCancelChart` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FourierRestriction/AnnularCancelChart.lean) · 1 public theorems · 0 definitions · 1,486 lines

Sharp pointwise bounds `O((2 ^ (-k) + |F ξ|)⁻¹)` and `ε → 0⁺` Sokhotski–Plemelj limits for dyadically localized regularized, imaginary, and surface-layer convolutions supported inside a single `LocalGraphChart F` around a regular zero of `F`.

**Main declarations**

- `MeasureTheory.chart_piece_bounds_and_limits`: uniform sharp pointwise bounds, `ε → 0⁺` convergence of `regDyadicConv` and `imagDyadicConv` (with limit `π * surfaceDyadicConv`), and surface-measure integrability for a smooth compactly supported weight `ψ` with `tsupport ψ ⊆ ch.dom`.

**Literature-linked results**

- *theorem, close match* — Uniform single-chart pointwise dyadic bounds and ε → 0+ Sokhotski–Plemelj limits near regular zeros. (1 declaration; Littman 1963; Nguyen 2016)

**Sources**: [Sogge 2017](https://doi.org/10.1017/9781316341186), *Fourier Integrals in Classical Analysis*; [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Littman 1963](https://doi.org/10.1090/s0002-9904-1963-11025-3), *Fourier transforms of surface-carried measures and differentiability of surface averages*; [Nguyen 2016](https://doi.org/10.1016/j.matpur.2016.02.013), *Limiting absorption principle and well-posedness for the Helmholtz equation with sign changing coefficients*


### Dyadic Cancellation Kernels and Away-from-Hypersurface Estimates

`PaperLib.Analysis.FourierRestriction.AnnularCancelKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FourierRestriction/AnnularCancelKernel.lean) · 28 public theorems · 6 definitions · 635 lines

Definitions of dyadic Schwartz kernels and regularized / principal-value / surface-layer convolutions around a level hypersurface `M = F ⁻¹' {0}` in `EuclideanSpace ℝ (Fin N)`, together with 1D cancellation helpers and away-from-`M` pointwise bounds and `ε → 0⁺` limits.

**Main declarations**

- `MeasureTheory.dyadicKernel`, `MeasureTheory.regDyadicConv`, `MeasureTheory.imagDyadicConv`, `MeasureTheory.resolventDyadicConv`, `MeasureTheory.pvDyadicConv`, `MeasureTheory.surfaceDyadicConv`: dyadic kernel, regularized symmetric/imaginary/one-sided resolvent convolutions, principal-value limit, and surface-layer convolution.
- `MeasureTheory.resolventDyadicConv_eq_reg_add_imag`: algebraic splitting of the one-sided resolvent convolution into symmetric and imaginary parts.
- `MeasureTheory.away_piece_bounds_and_limits`: uniform bounds and `ε → 0⁺` limits for weights supported strictly away from `F ⁻¹' {0}`.

**Literature-linked results**

- *theorem, close match* — Away-from-hypersurface decay, single-chart uniform bounds, and ε → 0+ Sokhotski–Plemelj limits. (28 declarations; Nguyen 2016; Royer 2010)

**Sources**: [Sogge 2017](https://doi.org/10.1017/9781316341186), *Fourier Integrals in Classical Analysis*; [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Nguyen 2016](https://doi.org/10.1016/j.matpur.2016.02.013), *Limiting absorption principle and well-posedness for the Helmholtz equation with sign changing coefficients*; [Royer 2010](https://doi.org/10.1080/03605302.2010.490287), *Limiting Absorption Principle for the Dissipative Helmholtz Equation*


### Dyadic Annular Fourier Cancellation Bounds around Regular Level Hypersurfaces

`PaperLib.Analysis.FourierRestriction.AnnularFourierCancel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FourierRestriction/AnnularFourierCancel.lean) · 14 public theorems · 0 definitions · 513 lines

Uniform sharp pointwise bounds, `ε → 0⁺` Sokhotski–Plemelj limits, and integrated `L²`-in-level estimates for dyadically localized principal-value, one-sided resolvent, and surface-layer convolutions around a smooth regular level hypersurface `M = F ⁻¹' {0}` in `EuclideanSpace ℝ (Fin N)` (`2 ≤ N`).

**Main declarations**

- `MeasureTheory.exists_norm_regDyadicConv_le`: uniform sharp `O((2 ^ (-k) + |F ξ|)⁻¹)` bound for the regularized symmetric-resolvent dyadic convolution `regDyadicConv`.
- `MeasureTheory.exists_norm_imagDyadicConv_le`: uniform sharp `O((2 ^ (-k) + |F ξ|)⁻¹)` bound for the regularized Poisson dyadic convolution `imagDyadicConv`.
- `MeasureTheory.exists_norm_resolventDyadicConv_le`: uniform sharp `O((2 ^ (-k) + |F ξ|)⁻¹)` bound for the one-sided resolvent dyadic convolution `resolventDyadicConv` (`σ ^ 2 = 1`).
- `MeasureTheory.tendsto_regDyadicConv`: `ε → 0⁺` convergence of `regDyadicConv` to `pvDyadicConv`.
- `MeasureTheory.tendsto_imagDyadicConv`: `ε → 0⁺` convergence of `imagDyadicConv` to `π * surfaceDyadicConv`.
- `MeasureTheory.tendsto_resolventDyadicConv`: `ε → 0⁺` Sokhotski–Plemelj convergence of `resolventDyadicConv` to `pvDyadicConv + i σ π * surfaceDyadicConv`.
- `MeasureTheory.exists_norm_pvDyadicConv_le`: sharp `O((2 ^ (-k) + |F ξ|)⁻¹)` bound for `pvDyadicConv`.
- `MeasureTheory.exists_norm_surfaceDyadicConv_le`: sharp `O((2 ^ (-k) + |F ξ|)⁻¹)` bound for `surfaceDyadicConv`.
- `MeasureTheory.integral_inv_add_abs_sq_le`, `MeasureTheory.lintegral_iSup_sq_le_of_bound`, `MeasureTheory.lintegral_fiber_sq_mul_le_of_bound`, `MeasureTheory.exists_lintegral_iSup_pvDyadicConv_sq_le`, `MeasureTheory.exists_lintegral_iSup_surfaceDyadicConv_sq_le`: integrated `L²`-in-level bounds.
- `MeasureTheory.unitSphere_annularFourierCancel_witness`: non-vacuity witness on the unit sphere `S^{N - 1}` (`2 ≤ N`).

**Literature-linked results**

- *theorem, close match* — Uniform dyadic pointwise estimates, Sokhotski–Plemelj limits, and integrated L2-in-level cancellation bounds. (14 declarations; Littman 1963; Royer 2010)

**Sources**: [Sogge 2017](https://doi.org/10.1017/9781316341186), *Fourier Integrals in Classical Analysis*; [Demeter 2020](https://doi.org/10.1017/9781108584401), *Fourier Restriction, Decoupling, and Applications*; [Littman 1963](https://doi.org/10.1090/s0002-9904-1963-11025-3), *Fourier transforms of surface-carried measures and differentiability of surface averages*; [Royer 2010](https://doi.org/10.1080/03605302.2010.490287), *Limiting Absorption Principle for the Dissipative Helmholtz Equation*


### Dyadic Annulus Convolution Interpolation and Pentagon Bounds

`PaperLib.Analysis.FourierRestriction.DyadicInterpolation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FourierRestriction/DyadicInterpolation.lean) · 9 public theorems · 2 definitions · 1,102 lines

`L^p → L^q` convolution estimates for dyadically localized kernels `K j : E → ℂ` on a finite-dimensional real inner product space `E` of dimension `N` with curvature parameter `1 ≤ k < N`, across the interpolation pentagon from `PentagonGeometry`.

**Main declarations**

- `MeasureTheory.eLpNorm_dyadic_convolution_young_le`, `MeasureTheory.eLpNorm_dyadic_convolution_gammaRegion_le`, `MeasureTheory.eLpNorm_dyadic_convolution_gammaRegionDual_le`, `MeasureTheory.eLpNorm_dyadic_piece_pentagon_le`, `MeasureTheory.dyadic_pentagon_convolution_bound`, `MeasureTheory.dyadic_pentagon_clm`: Young, geometric-decay, finite-sum, and bounded limit operator bounds on the full pentagon.
- `MeasureTheory.eLpNorm_dyadic_convolution_selfDual_endpoint_le`, `MeasureTheory.eLpNorm_dyadic_convolution_conj_decay_le`, `MeasureTheory.exists_dyadic_tail_clm`: quantitative self-dual piece and tail decay estimates.

**Literature-linked results**

- *theorem, close match* — Dyadic annulus convolution interpolation bounds across the full endpoint-pentagon exponent geometry. (9 declarations; Tomas 1975; Bak & Seeger 2011)

**Sources**: [Demeter 2020](https://doi.org/10.1017/9781108584401), *Fourier Restriction, Decoupling, and Applications*; [Sogge 1993](https://doi.org/10.1017/cbo9780511530029), *Fourier Integrals in Classical Analysis*; [Tomas 1975](https://doi.org/10.1090/s0002-9904-1975-13790-6), *A restriction theorem for the Fourier transform*; [Bak & Seeger 2011](https://doi.org/10.4310/mrl.2011.v18.n4.a14), *Extensions of the Stein–Tomas Theorem*


### Evéquoz–Weth Lattice Non-Vanishing Lemma for Convolution Bilinear Forms

`PaperLib.Analysis.FourierRestriction.LatticeNonvanishing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FourierRestriction/LatticeNonvanishing.lean) · 4 public theorems · 0 definitions · 785 lines

Lattice-covering non-vanishing estimates on `EuclideanSpace ℝ (Fin N)` showing that for `2 < p` with Hölder conjugate `p' = p / (p - 1)` and any sequence `(v_n)` bounded in `L^{p'}(ℝ^N)` that vanishes uniformly on balls of every fixed radius, the convolution quadratic form `∫ conj(v_n) * (K ⋆ v_n)` tends to `0` whenever `K` is bounded and compactly supported, and more generally whenever `K ∈ L^{p/2}(ℝ^N)`.

**Main declarations**

- `MeasureTheory.tendsto_integral_conj_mul_conv_zero_of_vanishing`: Evéquoz–Weth `ℤ^N` lattice-covering lemma for bounded compactly supported convolution kernels.
- `MeasureTheory.tendsto_integral_conj_mul_conv_zero_of_memLp_of_vanishing`: extension to general kernels `K ∈ L^{p/2}(ℝ^N)` via truncation, dominated convergence, and Young's inequality.
- `MeasureTheory.not_tendsto_integral_conj_mul_conv_zero_of_nonvanishing`: sharpness witness showing that dropping the vanishing hypothesis fails for an indicator kernel and constant sequence in `L^{4/3}(ℝ)`.
- `MeasureTheory.tendsto_integral_conj_mul_conv_zero_spreading_witness`: active witness of a spreading sequence with constant positive `L^{4/3}(ℝ)` norm satisfying vanishing and zero limit.

**Literature-linked results**

- *theorem, close match* — Lattice-covering non-vanishing estimates and spreading witnesses for Lp' sequences with bilinear convolution forms. (4 declarations; Evequoz & Weth 2015; Nguyen 2016)

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Sogge 2017](https://doi.org/10.1017/9781316341186), *Fourier Integrals in Classical Analysis*; [Evequoz & Weth 2015](https://doi.org/10.1016/j.aim.2015.04.017), *Dual variational methods and nonvanishing for the nonlinear Helmholtz equation*; [Nguyen 2016](https://doi.org/10.1016/j.matpur.2016.02.013), *Limiting absorption principle and well-posedness for the Helmholtz equation with sign changing coefficients*


### Regular Level Hypersurfaces, Shape Operators, Local Graphs, and Normal Flows

`PaperLib.Analysis.FourierRestriction.LevelHypersurface` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FourierRestriction/LevelHypersurface.lean) · 46 public theorems · 10 definitions · 1,482 lines

Flags: 2 formalization caveats

Differential geometry of regular level hypersurfaces `M = F ⁻¹' {0}` in `EuclideanSpace ℝ (Fin N)`:

1. Tangent space `levelTangentSpace F ξ := (ℝ ∙ gradient F ξ)ᗮ`, unit normal `levelUnitNormal`, ambient Hessian `levelHessian`, shape operator `levelShapeOperator`, and nonzero principal curvature count `principalCurvatureCount`, with symmetry, eigenvalue counting, and exact rank-one perturbation formulas.
2. Local parametric graph coordinates (`exists_local_parametric_graph`) around regular points (`2 ≤ N`) via the implicit function theorem, with uniform vertical-derivative bounds and exact identification of the graph Hessian with `-levelShapeOperator F ξ₀`.
3. Compact tubular normal-flow parametrizations (`exists_compact_normal_flow`) for compact regular level hypersurfaces `M = F ⁻¹' {0}` with uniform positivity and `C¹` bounds.
4. Nontrivial curvature witnesses on `EuclideanSpace ℝ (Fin N)` (`2 ≤ N`): unit sphere (`N - 1` nonzero principal curvatures) and coordinate hyperplane (`0` nonzero curvatures).

**Public declarations** (extracted from source; the module docstring lists none)

`levelTangentSpace`, `levelTangentSpace_def`, `mem_levelTangentSpace_iff`, `levelUnitNormal`, `levelUnitNormal_def`, `norm_levelUnitNormal`, `inner_levelUnitNormal_self`, `inner_gradient_levelUnitNormal`, `inner_levelUnitNormal_of_mem_levelTangentSpace`, `levelHessian`, `levelHessian_def`, `levelShapeOperator`, `levelShapeOperator_def`, `coe_levelShapeOperator_apply`, `principalCurvatureCount`, `principalCurvatureCount_def`, `HasNonzeroPrincipalCurvatures`, `hasNonzeroPrincipalCurvatures_iff`, `finrank_levelTangentSpace`, `inner_levelShapeOperator_left`, `inner_levelHessian_eq_fderiv_fderiv`, `isSymmetric_levelHessian`, `isSymmetric_levelShapeOperator`, `principalCurvatureCount_eq_card_eigenvalues_ne_zero`, `levelShapeOperator_eq_smul_id_of_rankOne_mem`, `principalCurvatureCount_of_rankOne_mem`, `levelShapeOperator_apply_of_rankOne`, `levelShapeOperator_apply_proj_of_rankOne`, `levelShapeOperator_apply_of_rankOne_of_inner_eq_zero`, `principalCurvatureCount_of_rankOne_not_mem`, `appendCoord`, `appendCoord_def`, `appendCoord_apply_of_lt`, `appendCoord_apply_last`, `dropLastCoord`, `dropLastCoord_def`, `dropLastCoord_apply`, `dropLastCoord_zero`, `dropLastCoord_appendCoord`, `appendCoord_dropLastCoord` …

**Literature-linked results**

- *theorem, close match* — Normal orthogonality, symmetric shape operator identities, and local Euclidean coordinate projections. (46 declarations; Littman 1963; Stein 1993)

**Sources**: [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Sogge 2017](https://doi.org/10.1017/9781316341186), *Fourier Integrals in Classical Analysis*; [Littman 1963](https://doi.org/10.1090/s0002-9904-1963-11025-3), *Fourier transforms of surface-carried measures and differentiability of surface averages*; [Stein 1993](https://doi.org/10.1515/9781400883929), *Harmonic Analysis (PMS-43)*


### Local Parametric Graph Integration on Regular Level Hypersurfaces

`PaperLib.Analysis.FourierRestriction.LevelHypersurfaceIntegral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FourierRestriction/LevelHypersurfaceIntegral.lean) · 14 public theorems · 6 definitions · 900 lines

Volume and `(N - 1)`-dimensional Euclidean Hausdorff surface-measure change-of-variables formulas, exact Jacobian-gradient identities, compact-support chart weight estimates, and finite smooth partition-of-unity decompositions around regular level hypersurfaces `M = F ⁻¹' {0}` in `EuclideanSpace ℝ (Fin N)`.

**Main declarations**

- `MeasureTheory.LocalGraphChart`: bundled local parametric graph chart around a regular zero of a smooth function `F : EuclideanSpace ℝ (Fin N) → ℝ`, with parameterization `LocalGraphChart.Phi` and open chart domain `LocalGraphChart.dom`.
- `MeasureTheory.norm_dropLastCoord_le_norm_sub_chart`: tangential projection distance bound in chart coordinates.
- `MeasureTheory.integral_eq_localGraph_iterated`: volume change of variables into local parametric graph coordinates `(y, t) ↦ ch.Phi y t`.
- `MeasureTheory.sqrt_one_add_norm_fderiv_div_norm_gradient`: exact Jacobian identity `√(1 + ‖D_y ϕ(y, 0)‖²) / ‖∇F(Φ(y, 0))‖ = ∂_t ϕ(y, 0)`.
- `MeasureTheory.surfaceIntegral_eq_localGraph`: surface integral change of variables on `F ⁻¹' {0}` with respect to `μHE[N - 1]`.
- `MeasureTheory.exists_smooth_chart_decomposition`: finite smooth partition of unity splitting a smooth compactly supported weight into pieces supported either away from `F ⁻¹' {0}` or inside a single `LocalGraphChart F`.
- `MeasureTheory.chart_weight_bounds`: compact-support shrinkage and uniform `C¹`/Lipschitz estimates for the chart weight `∂_t ϕ(y, t) · ψ(Φ(y, t))` and `F`.

**Literature-linked results**

- *theorem, close match* — Exact Jacobian-gradient surface-measure formulas, chart weight bounds, and smooth partitions of unity. (14 declarations; Littman 1963; Cowling & Mauceri 1987)

**Sources**: [Sogge 2017](https://doi.org/10.1017/9781316341186), *Fourier Integrals in Classical Analysis*; [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Littman 1963](https://doi.org/10.1090/s0002-9904-1963-11025-3), *Fourier transforms of surface-carried measures and differentiability of surface averages*; [Cowling & Mauceri 1987](https://doi.org/10.1090/s0002-9947-1987-0906805-0), *Oscillatory integrals and Fourier transforms of surface carried measures*


### Dyadic-Annulus Interpolation Pentagon Geometry

`PaperLib.Analysis.FourierRestriction.PentagonGeometry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FourierRestriction/PentagonGeometry.lean) · 25 public theorems · 8 definitions · 520 lines

Pure exponent geometry for the dyadic-annulus interpolation pentagon in reciprocal coordinates `(1/p, 1/q) ∈ [0, 1]^2` and extended Lebesgue exponents `(p, q) ∈ [1, ∞]^2` in dimension `N` with curvature parameter `1 ≤ k < N`.

**Main declarations**

- `MeasureTheory.PentagonAdmissible`, `MeasureTheory.PentagonAdmissibleExp`, `MeasureTheory.GammaRegion`, `MeasureTheory.GammaRegionDual`: pentagon and primary/dual quadrilateral regions.
- `MeasureTheory.pentagonAdmissible_dual_iff`, `MeasureTheory.pentagonAdmissibleExp_dual_iff`, `MeasureTheory.pentagonAdmissible_convex`, `MeasureTheory.gammaRegion_subset_pentagonAdmissible`, `MeasureTheory.gammaRegionDual_subset_pentagonAdmissible`, `MeasureTheory.pentagonAdmissible_convex_hull_iff`, `MeasureTheory.pentagonAdmissible_duality_line_iff`, `MeasureTheory.pentagonAdmissibleExp_conj_iff`, `MeasureTheory.pentagonAdmissibleExp_ne_top_and_one_lt`: symmetry, convexity, convex-hull decomposition, and duality-line characterizations.
- `MeasureTheory.pentagonAdmissible_three_two_witness`, `MeasureTheory.pentagonAdmissibleExp_three_two_witness`, `MeasureTheory.gammaRegion_three_two_witness`, `MeasureTheory.not_pentagonAdmissible_three_two_sharpness`, `MeasureTheory.not_pentagonAdmissibleExp_three_two_sharpness`, `MeasureTheory.not_pentagonAdmissible_three_two_vertexR`, `MeasureTheory.not_gammaRegion_three_two_witness`, `MeasureTheory.not_pentagonLiteral_at_three_two`: positive, sharpness, and erratum witnesses.

**Literature-linked results**

- *theorem, close match* — Duality, symmetry, interpolation convexity, and strict admissibility equivalences on the pentagon region. (25 declarations; Tomas 1975; Bak & Seeger 2011)

**Sources**: [Demeter 2020](https://doi.org/10.1017/9781108584401), *Fourier Restriction, Decoupling, and Applications*; [Sogge 2017](https://doi.org/10.1017/9781316341186), *Fourier Integrals in Classical Analysis*; [Tomas 1975](https://doi.org/10.1090/s0002-9904-1975-13790-6), *A restriction theorem for the Fourier transform*; [Bak & Seeger 2011](https://doi.org/10.4310/mrl.2011.v18.n4.a14), *Extensions of the Stein–Tomas Theorem*


### Regularized Resolvent Integrals and Measure-Preserving Shear Coordinates

`PaperLib.Analysis.FourierRestriction.ShearResolvent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FourierRestriction/ShearResolvent.lean) · 27 public theorems · 6 definitions · 1,183 lines

Defines signed and symmetric regularized resolvent oscillatory integrals near a regular level hypersurface $M = F^{-1}(0) \subset \mathbb{R}^N$, establishes measure-preserving shear coordinates $(y, v) \mapsto \xi_0 + Q(y, \phi(y) + v)$ with smooth Hadamard factorization $F(S(y, v)) = v\,q(y, v)$, and proves local-chart limiting absorption and $O((1+\|x\|)^{-k/2})$ decay for the principal-value limit `EuclideanSpace.shearPVLimit`.

**Main declarations**

- `EuclideanSpace.signedResolventOscillatoryIntegral`, `EuclideanSpace.symmetricResolventOscillatoryIntegral`, `EuclideanSpace.symmetricResolventOscillatoryIntegral_eq_half_add`.
- `EuclideanSpace.shearMap`, `EuclideanSpace.shearHomeomorph`, `EuclideanSpace.integral_eq_integral_integral_shearMap`, `EuclideanSpace.shearFactor`, `EuclideanSpace.hadamard_shear_factorization`, `EuclideanSpace.norm_gradient_eq_normal_mul_sqrt_graph`.
- `EuclideanSpace.shearPVLimit`, `EuclideanSpace.local_shear_limiting_absorption`, `EuclideanSpace.local_shear_cauchyPV_decay`.

**Literature-linked results**

- *theorem, close match* — Shear change-of-variables formulas and regularized resolvent principal-value limits near regular hypersurfaces. (27 declarations; Nguyen 2016; Jensen & Kato 1979)

**Sources**: [Sogge 2017](https://doi.org/10.1017/9781316341186), *Fourier Integrals in Classical Analysis*; [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Nguyen 2016](https://doi.org/10.1016/j.matpur.2016.02.013), *Limiting absorption principle and well-posedness for the Helmholtz equation with sign changing coefficients*; [Jensen & Kato 1979](https://doi.org/10.1215/s0012-7094-79-04631-3), *Spectral properties of Schrödinger operators and time-decay of the wave functions*


### Sokhotski--Plemelj Estimate and Principal Value on Bounded Intervals

`PaperLib.Analysis.FourierRestriction.SokhotskiPlemelj` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FourierRestriction/SokhotskiPlemelj.lean) · 38 public theorems · 1 definitions · 1,425 lines

Quantitative 1D Sokhotski--Plemelj estimates for $a : \mathbb{R} \to \mathbb{C}$ satisfying $\|a(\lambda + t) - a(\lambda)\| \le \omega(|t|)$ with $\omega(t)/t \in L^1(0, \rho)$ (Mandel 2019, Proposition 7), together with scale- and frequency-uniform bounds for 1D oscillatory Cauchy principal values $\mathrm{p.v.}\int b(u)e^{i\lambda u}/u\,du$.

**Main declarations**

- `CauchyPVModulus`: `integrableOn_sub_div_of_modulus`, `intervalIntegrable_sub_div_of_modulus`, `integrableOn_of_modulus`, `intervalIntegrable_div_sub_I_mul_of_modulus`, `hasCauchyPV_div_sub_of_modulus`, `cauchyPV_div_sub_of_modulus_eq`, `norm_cauchyPV_div_sub_of_modulus_le`.
- `QuantitativeBounds`, `SymmetricResolvent`, `LimitingAbsorption`: `integral_inv_sub_I_mul_symm`, `norm_integral_div_sub_I_mul_sub_cauchyPV_le`, `norm_integral_div_sub_I_mul_le`, `tendsto_integral_div_sub_I_mul`, `half_inv_sub_add_inv_add`, `intervalIntegrable_symmetric_resolvent_of_modulus`, `integral_symmetric_resolvent_eq_half_add`, `norm_integral_symmetric_resolvent_sub_cauchyPV_le`, `norm_integral_symmetric_resolvent_le`, `tendsto_integral_symmetric_resolvent`.
- `HolderCorollaries`: `hasCauchyPV_div_sub_of_holder`, `norm_integral_div_sub_I_mul_le_of_holder`, `norm_integral_div_sub_I_mul_sub_cauchyPV_le_of_holder`, `norm_integral_div_sub_I_mul_sub_cauchyPV_le_of_holder_of_le`, `norm_integral_symmetric_resolvent_sub_cauchyPV_le_of_holder`.
- `OscillatoryPV`: `HasCauchyPV.const_mul`, `indicator_Icc_cutoffScale_eq`, `hasCauchyPV_cutoffScale_exp_div`, `norm_cauchyPV_cutoffScale_exp_div_le`, `hasCauchyPV_indicator_cutoffScale_exp_div`, `norm_cauchyPV_indicator_cutoffScale_exp_div_le`, `integrable_sub_mul_cutoffScale_div`, `hasCauchyPV_oscillatory_div_of_contDiff`, `cauchyPV_oscillatory_div_of_contDiff_eq`, `norm_cauchyPV_oscillatory_div_of_contDiff_le`.
- `Witnesses`: `integral_const_one_div_sub_I_mul_eq`, `hasCauchyPV_const_one_div_sub_zero`, `tendsto_integral_const_one_div_sub_I_mul`, `not_integrableOn_inv_Ioo`, `not_integrableOn_modulus_of_heaviside`, `not_exists_hasCauchyPV_heaviside_div`.

**Literature-linked results**

- *theorem, close match* — Dini-modulus Cauchy principal-value estimates and uniform oscillatory Sokhotski–Plemelj bounds on bounded intervals. (38 declarations; Royer 2010; Nguyen 2016)

**Sources**: [King 2009](https://doi.org/10.1017/cbo9780511735271), *Hilbert Transforms*; [Sogge 2017](https://doi.org/10.1017/9781316341186), *Fourier Integrals in Classical Analysis*; [Royer 2010](https://doi.org/10.1080/03605302.2010.490287), *Limiting Absorption Principle for the Dissipative Helmholtz Equation*; [Nguyen 2016](https://doi.org/10.1016/j.matpur.2016.02.013), *Limiting absorption principle and well-posedness for the Helmholtz equation with sign changing coefficients*


### Multidimensional Stationary Phase and Partial-Rank Oscillatory Integrals

`PaperLib.Analysis.FourierRestriction.StationaryPhase` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FourierRestriction/StationaryPhase.lean) · 17 public theorems · 1 definitions · 1,215 lines

This module establishes the parametric multidimensional stationary phase upper bound $O((1 + |w|)^{-k/2})$ on a finite-dimensional real inner product space $E$ of dimension $k \ge 1$ via smooth ball cutoff at scale $\delta = |w|^{-1/2}$ and iterated integration by parts (`Microlocal.nonstationaryPhaseOp`, building on `PaperLib.Analysis.FourierRestriction.StationaryPhaseJet`) without invoking the Morse lemma, and extends it by Fubini slicing to graph oscillatory integrals of partially nondegenerate phases whose Hessian has rank at least $k$.

**Main declarations**

- `Microlocal.graphOscillatoryIntegral`: the graph-hypersurface oscillatory integral $\int_E e^{i (\langle x', y \rangle + x_N \phi(y))} a(y)\,dy$.
- `Microlocal.exists_norm_oscillatoryPhaseIntegral_le_of_gradient_lower_bound`, `Microlocal.exists_norm_oscillatoryPhaseIntegral_le_of_linear_gradient_lower_bound`: uniform non-stationary $O((1 + |w|)^{-m})$ and stationary $O((1 + |w|)^{-k/2})$ decay bounds.
- `Microlocal.isSymmetric_fderiv_gradient`, `Microlocal.exists_linear_gradient_lower_bound_of_hessian_lower_bound`: symmetry of the Hessian and uniform linear gradient lower bound across all linear tilts of a nondegenerate phase.
- `Microlocal.exists_subspace_hessian_lower_bound_of_finrank_range`, `Microlocal.exists_norm_graphOscillatoryIntegral_le_of_subspace_hessian_lower_bound`, `Microlocal.exists_norm_graphOscillatoryIntegral_le`, `Microlocal.exists_norm_graphOscillatoryIntegral_le_prod_norm`: partial-rank Littman-type decay $O((1 + \|x'\| + |x_N|)^{-k/2})$ and $O((1 + \|x\|)^{-k/2})$ for rank-$\ge k$ graph phases.
- `Microlocal.exists_oscillatoryPhaseIntegral_quadratic_decay`, `Microlocal.exists_oscillatoryPhaseIntegral_zero_phase_no_decay`: positive quadratic-phase and negative zero-phase sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Parametric O((1 + |w|)^(-k/2)) stationary-phase upper bounds via smooth cutoffs and iterated integration by parts. (17 declarations; Jones & Kline 1958; Stein 1993)

**Sources**: [Sogge 2017](https://doi.org/10.1017/9781316341186), *Fourier Integrals in Classical Analysis*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1230-8), *Modern Fourier Analysis*; [Jones & Kline 1958](https://doi.org/10.1002/sapm19583711), *Asymptotic Expansion of Multiple Integrals and the Method of Stationary Phase*; [Stein 1993](https://doi.org/10.1515/9781400883929), *Harmonic Analysis (PMS-43)*


### Exterior Power Integrals and Jet Bounds for Iterated Non-Stationary Phase Operators

`PaperLib.Analysis.FourierRestriction.StationaryPhaseJet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FourierRestriction/StationaryPhaseJet.lean) · 10 public theorems · 2 definitions · 597 lines

This module establishes the exterior power-integral estimate on finite-dimensional real inner product spaces and the recursive pointwise jet bounds for iterates of `Microlocal.nonstationaryPhaseOp` in terms of negative powers of a gradient lower-bound profile $\rho(y) \le \|\nabla \Phi(y)\|$, together with finite-regularity integration by parts for `Microlocal.oscillatoryPhaseIntegral`. These estimates supply the quantitative exterior tail input for the multidimensional stationary phase theorem in `PaperLib.Analysis.FourierRestriction.StationaryPhase`.

**Main declarations**

- `Microlocal.setIntegral_norm_rpow_le`, `Microlocal.setIntegral_norm_sub_rpow_le`: exterior power-integral bounds $\int_{\{\delta \le \|y - y_0\|\}} \|y - y_0\|^{-2M}\,dy \le \frac{k\,\mathrm{vol}(B_1(0))}{2M - k}\,\delta^{k - 2M}$ for $1 \le k < 2M$.
- `Microlocal.phaseVecFieldJetConst`, `Microlocal.phaseOpIterConst`: explicit universal recursive constants controlling derivatives of `phaseVectorField` and iterated `nonstationaryPhaseOp`.
- `Microlocal.contDiff_iterate_nonstationaryPhaseOp_nat`, `Microlocal.norm_iterate_nonstationaryPhaseOp_le`: finite-$C^n$ regularity and pointwise jet bound $\|D^n ((L_\Phi)^m u)(y)\| \le C(k, B, m, n)\,A\,\rho(y)^{-(a + 2m + n)}$.
- `Microlocal.abs_pow_mul_norm_oscillatoryPhaseIntegral_le_nat`: $N$-fold integration-by-parts $L^1$ bound $|w|^N \|I(\Phi, u, w)\| \le \int_E \|((L_\Phi)^N u)(x)\|\,dx$ under finite $C^{N+1}$ phase regularity.
- `Microlocal.exists_oscillatoryPhaseIntegral_linear_phase_jet_bound`: non-vacuity witness on $\mathbb{R}$ verifying decay of a linear phase under finite regularity.

**Literature-linked results**

- *theorem, close match* — Weighted exterior-power integral bounds and recursive jet bounds on iterates of non-stationary phase operators. (10 declarations; Erdélyi 1955; Jones & Kline 1958)

**Sources**: [Sogge 1993](https://doi.org/10.1017/cbo9780511530029), *Fourier Integrals in Classical Analysis*; [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Erdélyi 1955](https://doi.org/10.1137/0103002), *Asymptotic Representations of Fourier Integrals and the Method of Stationary Phase*; [Jones & Kline 1958](https://doi.org/10.1002/sapm19583711), *Asymptotic Expansion of Multiple Integrals and the Method of Stationary Phase*


### Endpoint Stein–Tomas / Bak–Seeger Fourier Restriction Theorem

`PaperLib.Analysis.FourierRestriction.SteinTomas` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FourierRestriction/SteinTomas.lean) · 9 public theorems · 1 definitions · 1,003 lines

This module proves the full endpoint Stein–Tomas (Bak–Seeger) $L^p(\mathbb{R}^N) \to L^2(M, d\sigma)$ Fourier restriction theorem for compact regular hypersurfaces $M = F^{-1}\{0\} \subset \mathbb{R}^N$ ($N \ge 2$) with at least $k \ge 1$ nonzero principal curvatures and every $1 \le p \le p_c(k) = \frac{2(k+2)}{k+4}$, together with uniform constants across nearby level hypersurfaces $M_\tau = F^{-1}\{\tau\}$ ($|\tau| \le \tau_0$).

**Main declarations**

- `Microlocal.exists_steinTomas_tube_uniform` and `Microlocal.exists_steinTomas_tube_uniform_integral`: uniform Stein–Tomas Fourier restriction on a tubular neighborhood $U \supseteq F^{-1}\{0\}$ across nearby level sets $F^{-1}\{\tau\} \cap U$.
- `Microlocal.exists_steinTomas_levelSet`: global Stein–Tomas restriction on $F^{-1}\{0\}$.
- `Microlocal.exists_steinTomas_levelSet_uniform`, `Microlocal.exists_steinTomas_levelSet_uniform_integral`, and `Microlocal.exists_isCompact_preimage_Icc_of_tendsto_cocompact`: global uniform-in-$\tau$ Stein–Tomas Fourier restriction on $F^{-1}\{\tau\}$ when a thin slab $F^{-1}[-\delta, \delta]$ is compact.
- `Microlocal.euclideanHausdorffMeasure_unitSphere_pos` and `Microlocal.exists_steinTomas_unitSphere`: positive non-vacuity witness on the unit sphere $S^{N-1} \subset \mathbb{R}^N$ ($k = N - 1$, $p_c = \frac{2(N+1)}{N+3}$).
- `Microlocal.not_exists_steinTomas_two_unitSphere`: sharpness counterexample showing that the $L^2(\mathbb{R}^N) \to L^2(S^{N-1}, d\sigma)$ restriction inequality fails for every $N \ge 2$.

**Literature-linked results**

- *theorem, close match* — Full endpoint Stein–Tomas / Bak–Seeger restriction theorems on compact regular hypersurfaces and the unit sphere. (9 declarations; Tomas 1975; Bak & Seeger 2011)

**Sources**: [Demeter 2020](https://doi.org/10.1017/9781108584401), *Fourier Restriction, Decoupling, and Applications*; [Sogge 2017](https://doi.org/10.1017/9781316341186), *Fourier Integrals in Classical Analysis*; [Tomas 1975](https://doi.org/10.1090/s0002-9904-1975-13790-6), *A restriction theorem for the Fourier transform*; [Bak & Seeger 2011](https://doi.org/10.4310/mrl.2011.v18.n4.a14), *Extensions of the Stein–Tomas Theorem*


### Gamma–Laplace Vertical Bounds and `L²` Convolution Operators

`PaperLib.Analysis.FourierRestriction.SteinTomasConv` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FourierRestriction/SteinTomasConv.lean) · 11 public theorems · 1 definitions · 595 lines

This module provides two domain-agnostic analytic building blocks used by the Stein–Tomas interpolation kernel in `PaperLib.Analysis.FourierRestriction.SteinTomasKernel`:

1. **Gamma–Laplace identity and vertical inverse-Gamma bound**: `inv_norm_Gamma_one_add_mul_I_le` (`‖Γ(1 + i s)‖⁻¹ ≤ exp(π |s| / 2)` for all `s ∈ ℝ`), `norm_one_sub_two_pi_mul_I_cpow_le`, and `integral_Ioi_cexp_neg_mul_cpow_mul_I` (`∫_{u > 0} e^{-w u} u^{i s} du = Γ(1 + i s) w^{-(1 + i s)}` for `Re w > 0`), proved by analytic continuation from the positive real axis.
2. **Convolution operators on `L²(X, ℂ)`**: `convCLM` packages convolution with an `L¹` kernel as a continuous linear operator on `Lp ℂ 2` with `L¹ → L^∞` bound, Young `L² → L²` bound, Plancherel `L² → L²` bound via `‖𝓕 K‖_∞`, and exact inner-product kernel formula `⟪g, convCLM K f⟫ = ∫ K(t) (∫ conj(g(x)) f(x - t) dx) dt`.

**Main declarations**

- `Microlocal.inv_norm_Gamma_one_add_mul_I_le`
- `Microlocal.norm_one_sub_two_pi_mul_I_cpow_le`
- `Microlocal.integrableOn_cexp_neg_mul_cpow_mul_I`
- `Microlocal.integral_Ioi_cexp_neg_mul_cpow_mul_I`
- `Microlocal.convCLM`, `Microlocal.convCLM_apply_ae`, `Microlocal.norm_convCLM_le_integral_norm`, `Microlocal.eLpNorm_convCLM_top_le`, `Microlocal.norm_convCLM_le_of_fourier_le`, `Microlocal.norm_integral_conj_mul_sub_le`, `Microlocal.inner_convCLM_eq_integral`

**Literature-linked results**

- *theorem, close match* — Vertical inverse-Gamma exponential bounds, complex-power integrals, and L2-to-L∞ convolution estimates. (11 declarations; Stein 1993; Tomas 1975)

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1230-8), *Modern Fourier Analysis*; [Sogge 2017](https://doi.org/10.1017/9781316341186), *Fourier Integrals in Classical Analysis*; [Stein 1993](https://doi.org/10.1515/9781400883929), *Harmonic Analysis (PMS-43)*; [Tomas 1975](https://doi.org/10.1090/s0002-9904-1975-13790-6), *A restriction theorem for the Fourier transform*


### Uniform Partial-Rank Graph Stationary Phase, `TT*` Duality, and Graph Fourier Restriction

`PaperLib.Analysis.FourierRestriction.SteinTomasGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FourierRestriction/SteinTomasGraph.lean) · 5 public theorems · 1 definitions · 934 lines

This module provides the uniform-in-phase partial-rank graph oscillatory decay estimate, the exact `TT*` duality identity, and the full-range (`1 ≤ p ≤ 2(k + 2)/(k + 4)`) uniform graph Fourier restriction theorem on `WithLp 2 (E × ℝ)` and rotated/translated Euclidean graphs in `ℝ^N`.

**Main declarations**

- `Microlocal.exists_norm_graphOscillatoryIntegral_le_uniform`: uniform-in-phase partial-rank graph oscillatory integral decay on a bounded `C^{k+2}` ball with uniform subspace Hessian bound.
- `Microlocal.integral_norm_fourier_sq_mul_eq_re_integral_conv`: exact `TT*` duality identity.
- `Microlocal.exists_graph_fourierRestriction_le`: uniform `L^p → L²` graph Fourier restriction.
- `Microlocal.appendCoordLI`: linear isometry equivalence `WithLp 2 (E' × ℝ) ≃ₗᵢ[ℝ] ℝ^N`.
- `Microlocal.exists_euclidean_graph_fourierRestriction_uniform`: uniform rotated/translated Euclidean graph Fourier restriction.

**Literature-linked results**

- *theorem, close match* — Uniform graph oscillatory decay, TT* duality identity, and full-range graph Fourier restriction inequalities. (5 declarations; Tomas 1975; Bak & Seeger 2011)

**Sources**: [Sogge 2017](https://doi.org/10.1017/9781316341186), *Fourier Integrals in Classical Analysis*; [Demeter 2020](https://doi.org/10.1017/9781108584401), *Fourier Restriction, Decoupling, and Applications*; [Tomas 1975](https://doi.org/10.1090/s0002-9904-1975-13790-6), *A restriction theorem for the Fourier transform*; [Bak & Seeger 2011](https://doi.org/10.4310/mrl.2011.v18.n4.a14), *Extensions of the Stein–Tomas Theorem*


### Analytic Family of Oscillatory Convolution Kernels for the Stein–Tomas Theorem

`PaperLib.Analysis.FourierRestriction.SteinTomasKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FourierRestriction/SteinTomasKernel.lean) · 28 public theorems · 7 definitions · 1,308 lines

This module constructs the analytic family of Gaussian-damped graph oscillatory convolution kernels and applies Stein complex interpolation (`TauCeti.steinInterpolation_clm_eLpNorm_le_of_expBoundary`) to prove the exact endpoint and subcritical `TT*` convolution estimates for the Stein–Tomas (Bak–Seeger) Fourier restriction theorem on `X = WithLp 2 (E × ℝ)`.

**Main declarations**

- `Microlocal.steinTomasExponent`, `Microlocal.steinTomasExponent_def`, `Microlocal.steinTomasExponent_zero`, `Microlocal.one_le_steinTomasExponent`, `Microlocal.one_lt_steinTomasExponent`, `Microlocal.steinTomasExponent_lt_two`, `Microlocal.steinTomasExponent_ne_top`
- `Microlocal.graphFourierKernel`, `Microlocal.graphFourierKernel_def`, `Microlocal.graphFourierKernel_zero`, `Microlocal.graphFourierKernel_zero_pt`, `Microlocal.graphFourierKernel_const_smul`, `Microlocal.continuous_graphFourierKernel`
- `Microlocal.steinTomasKernel`, `Microlocal.steinTomasKernel_def`, `Microlocal.steinTomasKernel_zero`, `Microlocal.steinTomasKernel_zero_pt`, `Microlocal.steinTomasKernel_const_smul`, `Microlocal.steinTomasKernel_zero_zero`, `Microlocal.steinTomasKernel_endpoint`
- `Microlocal.steinTomasDampedKernel`, `Microlocal.steinTomasDampedKernel_def`, `Microlocal.steinTomasDampedKernel_zero_eps`, `Microlocal.steinTomasDampedKernel_zero`, `Microlocal.steinTomasDampedKernel_zero_pt`, `Microlocal.steinTomasDampedKernel_const_smul`
- `Microlocal.steinTomasEndpointConst`, `Microlocal.steinTomasEndpointConst_zero_left`, `Microlocal.steinTomasEndpointConst_zero_right`, `Microlocal.steinTomasEndpointConst_nonneg`, `Microlocal.steinTomasEndpointConst_pos`
- `Microlocal.eLpNorm_graphFourierKernel_conv_le_endpoint`
- `Microlocal.exists_eLpNorm_graphFourierKernel_conv_le`

**Literature-linked results**

- *theorem, close match* — Exact endpoint and subcritical TT* convolution estimates proved via Stein complex interpolation. (28 declarations; Tomas 1975; Stein 1993)

**Sources**: [Sogge 2017](https://doi.org/10.1017/9781316341186), *Fourier Integrals in Classical Analysis*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1230-8), *Modern Fourier Analysis*; [Tomas 1975](https://doi.org/10.1090/s0002-9904-1975-13790-6), *A restriction theorem for the Fourier transform*; [Stein 1993](https://doi.org/10.1515/9781400883929), *Harmonic Analysis (PMS-43)*


### Surface Fourier Transform and Littman Decay on Regular Level Hypersurfaces

`PaperLib.Analysis.FourierRestriction.SurfaceFourier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FourierRestriction/SurfaceFourier.lean) · 25 public theorems · 2 definitions · 1,492 lines

Defines the Euclidean surface Fourier transform on regular level hypersurfaces $M_\tau = F^{-1}(\{\tau\}) \subset \mathbb{R}^N$ with respect to $\mu_{HE}^{N-1}$, establishes the local graph area formula via `TauCeti.integral_image_eq_integral_normDet_fderiv_smul`, constructs finite smooth partitions of unity and cutoffs on compact sets, and proves Littman's $O((1 + \|x\|)^{-k/2})$ decay theorem on $M_0$ and uniformly across nearby levels $M_\tau$.

**Main declarations**

- `EuclideanSpace.surfaceFourierTransform`, `EuclideanSpace.integrableOn_exp_inner_mul_iff`, `EuclideanSpace.norm_surfaceFourierTransform_le_integral_norm`.
- `EuclideanSpace.appendCoordL2`, `EuclideanSpace.integrableOn_localGraph_image_iff`, `EuclideanSpace.integral_localGraph_image_eq`, `EuclideanSpace.euclideanHausdorffMeasure_localGraph_image_eq`, `EuclideanSpace.surfaceFourierTransform_eq_exp_mul_graphOscillatoryIntegral`.
- `EuclideanSpace.exists_smooth_partition_of_unity_of_isCompact`, `EuclideanSpace.exists_smooth_cutoff_of_isCompact_subset_isOpen`.
- `EuclideanSpace.exists_tubular_norm_surfaceFourierTransform_le`, `EuclideanSpace.exists_norm_surfaceFourierTransform_le`, `EuclideanSpace.exists_norm_surfaceFourierTransform_uniform_le_of_isCompact_slab`.
- `EuclideanSpace.unitSphere_surfaceFourierTransform_decay`, `EuclideanSpace.hyperplane_surfaceFourierTransform_no_decay`.

**Literature-linked results**

- *theorem, close match* — Local graph area decompositions and Littman's O((1 + |x|)^(-k/2)) decay for compact curved level surfaces. (25 declarations; Littman 1963; Cowling & Mauceri 1987)

**Sources**: [Sogge 2017](https://doi.org/10.1017/9781316341186), *Fourier Integrals in Classical Analysis*; [Mattila 2015](https://doi.org/10.1017/cbo9781316227619), *Fourier Analysis and Hausdorff Dimension*; [Littman 1963](https://doi.org/10.1090/s0002-9904-1963-11025-3), *Fourier transforms of surface-carried measures and differentiability of surface averages*; [Cowling & Mauceri 1987](https://doi.org/10.1090/s0002-9947-1987-0906805-0), *Oscillatory integrals and Fourier transforms of surface carried measures*


### Tubular Principal-Value and Limiting-Absorption Oscillatory Decay

`PaperLib.Analysis.FourierRestriction.TubularResolventDecay` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FourierRestriction/TubularResolventDecay.lean) · 3 public theorems · 0 definitions · 688 lines

Establishes pointwise limiting absorption and far-field oscillatory decay $O((1 + \|x\|)^{-k/2})$ for regularized resolvent oscillatory integrals supported in a tubular neighborhood of a compact regular level hypersurface $M = F^{-1}(0) \subset \mathbb{R}^N$ ($N \ge 2$) with at least $k \ge 1$ nonzero principal curvatures everywhere.

**Main declarations**

- Re-exports `PaperLib.Analysis.FourierRestriction.ShearResolvent` (signed and symmetric resolvent integrals, shear coordinates, Hadamard factorization, and local shear estimates).
- `EuclideanSpace.exists_tubular_resolvent_limiting_absorption_decay`: pointwise limiting absorption as $\varepsilon \to 0^+$ with exact Sokhotski--Plemelj surface-measure residue and far-field decay $O((1 + \|x\|)^{-k/2})$.
- `EuclideanSpace.unitSphere_tubularResolvent_decay` (positive witness on $S^{N-1}$) and `EuclideanSpace.hyperplane_tubularResolvent_no_decay` (negative witness on a hyperplane).

**Literature-linked results**

- *theorem, close match* — Far-field O((1 + |x|)^(-k/2)) decay on curved hypersurfaces versus non-decay on flat hyperplanes. (3 declarations; Nguyen 2016; Jensen & Kato 1979)

**Sources**: [Sogge 2017](https://doi.org/10.1017/9781316341186), *Fourier Integrals in Classical Analysis*; [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Nguyen 2016](https://doi.org/10.1016/j.matpur.2016.02.013), *Limiting absorption principle and well-posedness for the Helmholtz equation with sign changing coefficients*; [Jensen & Kato 1979](https://doi.org/10.1215/s0012-7094-79-04631-3), *Spectral properties of Schrödinger operators and time-decay of the wave functions*


