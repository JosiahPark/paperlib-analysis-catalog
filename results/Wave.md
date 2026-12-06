# Wave

Area `PaperLib.Analysis.Wave` of DeepMind's PaperLib: 47 modules, 1,211 public theorems, 230 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AcousticOperator` | 27 | Distributional Acoustic Wave Operator and Point-Source Impulse |
| `Asgeirsson` | 12 | Asgeirsson's Mean Value Theorem on Two-Plane Pairs |
| `CausalEnergy` | 8 | Moving Backward-Cone Energy Identities and Differential Inequalities |
| `CausalGeometry` | 70 | Minkowski Causal Cylinders, Causal Diamonds, Null Segments, and Truncated Light-Ray Integrals |
| `CausalSupport` | 4 | Linear Wave Uniqueness, Forward-Cone Propagation, and Support Enclosure |
| `CubicForwardMap` | 55 | Cubic Semilinear Wave Equation and Source-to-Solution Forward Map |
| `CubicProductAlgebra` | 12 | Cubic Spacetime Sobolev Product Algebra with Smooth Coefficient |
| `CylinderTrace` | 9 | Point-Source Initial-Value Problem and Microlocal Smooth Gluing |
| `Duhamel` | 15 | Duhamel's Formula for the One-Dimensional Inhomogeneous Wave Equation |
| `Duhamel1D` | 29 | The One-Dimensional Retarded Duhamel Wave Operator and Characteristic Regularity |
| `EuclideanWave` | 37 | Kirchhoff Waves, Archimedes Cap Measure, and Sharp Huygens Decay in Euclidean Three-Space |
| `FourierBridge` | 16 | Fourier–Sobolev Equivalence, Multipliers, and Higher-Order Weak Laplacians |
| `FourierWavePropagators` | 20 | Fourier Free-Wave Propagators on Real Fractional and Integer Sobolev Spaces |
| `FreeConeEstimate` | 1 | Free-Wave `L²` Backward Causal-Cone Energy Estimate |
| `FreeWaveFourier` | 15 | Higher-Regularity Free-Wave Duhamel Solution Operator |
| `HelmholtzEigenfunction` | 46 | Positive Radial Entire Helmholtz Eigenfunctions on Euclidean Space |
| `HyperbolicMean` | 35 | Hyperbolic Geodesic Spherical Means and the Hyperbolic Darboux Equation |
| `HyperbolicWave` | 53 | Hyperbolic Conformal Waves, Geodesic Cap Decay, and Sharp Huygens Principle on `ℍ³` |
| `KirchhoffUniqueness` | 10 | Kirchhoff Representation, Uniqueness, and Light-Cone Domain of Dependence in 3D |
| `LateralUniqueness` | 11 | Matrix-Metric Null-Cone Wavefront, Early-Time Agreement, and Window Sharpness |
| `LienardWiechert/CausalUniqueness` | 20 | Constant-Speed Wave Operator and Causal Distributional Uniqueness |
| `LienardWiechert/Potential` | 42 | Causal Liénard–Wiechert Potentials of Subsonic Moving Point Sources |
| `LienardWiechert/RetardedTime` | 78 | Retarded Time, Subsonic Contraction, and Regularity off the Worldline |
| `LightCone1D` | 7 | Converse Duhamel Representation, Backward Light-Cone Uniqueness, and 1D Huygens Wake |
| `LinearForwardMap` | 57 | Linearized Variable-Coefficient Wave Operators and Compact Coefficient Bounds |
| `LinearWaveCauchy` | 4 | Linear Variable-Coefficient Wave Cauchy Problem via Volterra Picard Iteration |
| `LorentzianEnergyMomentum` | 74 | Lorentzian Wave Energy-Momentum Formalism and Forward Timelike Symbols |
| `MovingConeCutoff` | 18 | Smooth Moving Backward-Cone Cutoff and Eikonal Boundary-Flux Identity |
| `NullCone` | 5 | Wavefront Set of the Euclidean Point-Source Wave Distribution |
| `Planar/Agemi` | 11 | Agemi's Spherical Mean Lower Bound and Characteristic Coordinates |
| `Planar/Duhamel` | 18 | Planar Wave Duhamel Operator, Inhomogeneous PDE, and Light-Cone Uniqueness |
| `Planar/LinearEstimate` | 4 | Hörmander–Lindblad–IKTW Pointwise Decay Estimate for Planar Linear Waves |
| `Planar/Poisson` | 27 | Planar Poisson Wave Operator, Method of Descent, and Classical Cauchy Problem |
| `PointSource` | 14 | Retarded Euclidean Point-Source Wave Distribution |
| `PoissonDisk2D` | 54 | Two-Dimensional Poisson Disk Means and Exact Biquadratic Acoustic Wave Evolution |
| `ProgressingWave` | 6 | Progressing Step-Wave Jump Calculus |
| `PuncturedSphericalMean` | 26 | Punctured Spherical Means, Superharmonic Monotonicity, and Jensen Bounds |
| `RetardedWave` | 36 | Constant-Slowness Wave Operator and Retarded Spherical Point-Source Wavelets |
| `SemilinearWellPosedness` | 25 | Observation-Cylinder Wave Geometry, Active-Source Inclusions, and Duhamel–Born Response |
| `SpacetimeCompleteness` | 4 | Banach Completeness of Bochner–Sobolev Spacetime Spaces |
| `SpacetimeProduct` | 8 | Spacetime Sobolev Bilinear Product Algebra |
| `SpacetimeSobolev` | 76 | Bochner-Sobolev Spacetime Spaces, Restriction, Zero Extension, and Continuous Representatives |
| `SphericalMean` | 32 | Euclidean Spherical Means and the Darboux Equation |
| `TricomiProfile` | 54 | Decaying Macdonald Mode Profile for the Generalized Tricomi Equation |
| `WeakLaplacianIBP` | 7 | Global and Localized `W^{2,2} × W^{1,2}` Laplacian–Gradient Integration by Parts |
| `WkpProductAlgebra` | 9 | Spatial Whole-Space Sobolev Bilinear Product Algebra |
| `WkpSmoothMul` | 10 | Exterior-Vanishing Spatial Sobolev Multiplication by Smooth Coefficients |

### Distributional Acoustic Wave Operator and Point-Source Impulse

`PaperLib.Analysis.Wave.AcousticOperator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Wave/AcousticOperator.lean) · 27 public theorems · 10 definitions · 1,386 lines

For any spatial dimension `n : ℕ`, this module defines the distributional second-order acoustic wave operator `ℒ_{A,b,c} U = ∂_t^2 U - ∑_{i,j} a_{ij}(x) ∂_i ∂_j U - ∑_i b_i(x) ∂_i U - c(x) U` on Euclidean spacetime `PaperLib.Spacetime n := WithLp 2 (EuclideanSpace ℝ (Fin n) × ℝ)`, proves its linearity, support locality, wavefront microlocality, and agreement with the classical operator `PaperLib.acousticWaveOpClassical` on smooth open regions, and establishes the support and exact wavefront set `PaperLib.sourceAxisWaveFront p` of the Heaviside distribution `PaperLib.heavisideDist` and canonical point-source impulse `H(t) δ(x - p)`.

**Main definitions**

- `PaperLib.Spacetime`, `PaperLib.spacetimeBasisSpatial`, `PaperLib.spacetimeBasisTime`: Euclidean spacetime `(1 + n)`-dimensional carrier and standard basis directions.
- `PaperLib.acousticWaveOpDist`, `PaperLib.acousticWaveOpClassical`: distributional and classical second-order variable-coefficient acoustic wave operators.
- `PaperLib.heavisideDist`, `PaperLib.pointSourceImpulse`, `PaperLib.sourceAxisWaveFront`: one-dimensional Heaviside step distribution, canonical spacetime point-source impulse `H(t) δ(x - p)`, and its source-axis wavefront set.

**Main results**

- `PaperLib.acousticWaveOpDist_apply`, `PaperLib.acousticWaveOpClassical_apply`: pointwise evaluations of the distributional and classical acoustic wave operators.
- `PaperLib.acousticWaveOpDist_zero`, `PaperLib.acousticWaveOpDist_add`, `PaperLib.acousticWaveOpDist_smul`, `PaperLib.acousticWaveOpDist_neg`, `PaperLib.acousticWaveOpDist_sub`: `ℝ`-linearity of `acousticWaveOpDist`.
- `PaperLib.dsupport_acousticWaveOpDist_subset`, `PaperLib.waveFrontSet_acousticWaveOpDist_subset`: support locality and microlocality.
- `PaperLib.acousticWaveOpDist_apply_of_eq_integral_contDiffOn`, `PaperLib.isVanishingOn_acousticWaveOpDist_iff_of_eq_integral_contDiffOn`: classical agreement on smooth open regions.
- `PaperLib.lineDerivOp_heavisideDist`, `PaperLib.dsupport_heavisideDist`, `PaperLib.waveFrontSet_heavisideDist`: derivative, support, and wavefront set of `heavisideDist`.
- `PaperLib.pointSourceImpulse_apply`, `PaperLib.dsupport_pointSourceImpulse`, `PaperLib.waveFrontSet_pointSourceImpulse`, `PaperLib.pointSourceImpulse_ne_zero`, `PaperLib.notMem_dsupport_pointSourceImpulse_of_lt_zero`: pairing, support, exact wavefront set, and causal non-vacuity of `pointSourceImpulse`.

**Sources**: [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Taylor 2010](https://doi.org/10.1007/978-1-4419-7055-8), *Partial Differential Equations I*; [Courant & Hilbert 1954](https://doi.org/10.1002/9783527617234), *Methods of Mathematical Physics*


### Asgeirsson's Mean Value Theorem on Two-Plane Pairs

`PaperLib.Analysis.Wave.Asgeirsson` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Wave/Asgeirsson.lean) · 12 public theorems · 4 definitions · 1,264 lines

This module proves Asgeirsson's mean value theorem for ultrahyperbolic equations `Δ_x u(x, y) = Δ_y u(x, y)` on product inner product spaces `E₁ × E₂`:

1. **Iterated spherical means and 3D Asgeirsson theorem** (`PDE.iteratedSphericalMean`, `PDE.sphericalMean_fst_eq_snd_of_finrank_three`): when `dim_ℝ V₁ = 3` and `dim_ℝ V₂ = 3`, the rescaled iterated mean `N(r, s) := (r * s) • iteratedSphericalMean u r s x y` solves the 1D wave equation `∂_r² N = ∂_s² N` by the 3D Darboux factorization; integrating `τ ↦ (∂_r N + ∂_s N)(R - τ, τ)` from `0` to `R` yields `M₁(R) = M₂(R)` for all `R : ℝ`.
2. **Cylinder lift and 3D-to-2D Abel identity** (`PDE.laplacian_comp_euclideanDropLast`, `PDE.smul_sphericalMean_comp_euclideanDropLast`): lifting `2`-dimensional functions to `EuclideanSpace ℝ (Fin 3)` via `MeasureTheory.euclideanDropLast 2` preserves the Laplacian unconditionally and transforms the 3D spherical mean into an Abel integral of the 2D spherical mean.
3. **Abel integral uniqueness and 2D Asgeirsson theorem** (`PDE.eq_zero_of_abel_integral_eq_zero`, `PDE.sphericalMean_fst_eq_snd_of_finrank_two`): inverting the Abel transform via Bochner Fubini on `0 < ρ < r < t` and the fundamental theorem of calculus proves Asgeirsson's theorem on arbitrary `2`-dimensional real inner product spaces `E₁, E₂`.
4. **Circle interval-integral representation and 4D coordinate Asgeirsson theorem** (`PDE.sphericalMean_finTwo_eq_intervalIntegral`, `PDE.intervalIntegral_asgeirsson_finFour`): bridging `volume.toSphere` on `ℝ²` to `[0, 2π]` via `TauCeti.circleSphereHomeomorph` and `AddCircle.haarAddCircle` yields the classical coordinate circle-average theorem for `u_{00} + u_{11} - u_{22} - u_{33} = 0`, verified with quadratic positive and non-ultrahyperbolic sharpness witnesses.

**Main declarations**

- `PDE.iteratedSphericalMean`, `PDE.iteratedSphericalMean_def`, `PDE.iteratedSphericalMean_zero_left`, `PDE.iteratedSphericalMean_zero_right`
- `PDE.sphericalMean_fst_eq_snd_of_finrank_three`
- `PDE.laplacian_comp_euclideanDropLast`, `PDE.smul_sphericalMean_comp_euclideanDropLast`
- `PDE.eq_zero_of_abel_integral_eq_zero`, `PDE.sphericalMean_fst_eq_snd_of_finrank_two`
- `PDE.sphericalMean_finTwo_eq_intervalIntegral`, `PDE.intervalIntegral_asgeirsson_finFour`
- `PDE.asgeirsson_witness_finFour_quad`, `PDE.asgeirsson_counterexample_non_ultrahyperbolic`

**Sources**: [Courant & Hilbert 1954](https://doi.org/10.1002/9783527617234), *Methods of Mathematical Physics*; [Ásgeirsson 1937](https://doi.org/10.1007/bf01571637), *Über eine Mittelwertseigenschaft von Lösungen homogener linearer partieller Differentialgleichungen 2. Ordnung mit konstanten Koeffizienten*; [John 1971](https://doi.org/10.1007/978-1-4615-9966-1), *Partial Differential Equations*; [Folland 1976](https://doi.org/10.1515/9780691213033), *Introduction to Partial Differential Equations*


### Moving Backward-Cone Energy Identities and Differential Inequalities

`PaperLib.Analysis.Wave.CausalEnergy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Wave/CausalEnergy.lean) · 8 public theorems · 5 definitions · 646 lines

This module develops the smoothly localized moving-cone kinetic+gradient and full wave energy functionals on whole-space Bochner–Sobolev wave fields `TauCeti.SpacetimeSobolev ⊤ s T` (`2 ≤ s`) and proves their differential inequalities along `[0, max 0 T]`:

1. **Moving-Cone Energy Functionals (`kineticGradConeEnergy`, `movingConeEnergy`)**: packages $$\mathcal{E}_{\mathrm{kg}}(t) = \frac{1}{2} \int_{\mathbb{R}^3} \chi(t, x) \bigl((\partial_t u(t, x))^2 + \|\nabla u(t, x)\|^2\bigr)\,dx$$ and $\mathcal{E}(t) = \mathcal{E}_{\mathrm{kg}}(t) + \frac{1}{2}\int_{\mathbb{R}^3} \chi(t, x)\, u(t, x)^2\,dx$, proving time continuity and nonnegativity.
2. **Differential Inequalities (`hasDerivWithinAt_kineticGradConeEnergy_le`, `hasDerivWithinAt_movingConeL2_le`)**: differentiates the smoothly weighted `L²` pairings via `HasDerivWithinAt.clm_apply` and `WeakLaplacianIBP.integral_weakLaplacianL_mul_cutoff_eq`, cancelling the lateral cone boundary flux against `‖∇_x χ‖ = -∂_t χ`.

**Main declarations**

- `HyperbolicWave.kineticGradConeEnergy`
- `HyperbolicWave.movingConeEnergy`
- `HyperbolicWave.continuous_kineticGradConeEnergy`
- `HyperbolicWave.continuous_movingConeEnergy`
- `HyperbolicWave.kineticGradConeEnergy_nonneg`
- `HyperbolicWave.movingConeEnergy_nonneg`
- `HyperbolicWave.hasDerivWithinAt_kineticGradConeEnergy_le`
- `HyperbolicWave.hasDerivWithinAt_movingConeL2_le`

**Sources**: [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Shatah & Struwe 2000](https://doi.org/10.1090/cln/002), *Geometric Wave Equations*; [Taylor 2010](https://doi.org/10.1007/978-1-4419-7049-7), *Partial Differential Equations III*; [John 1971](https://doi.org/10.1007/978-1-4615-9966-1), *Partial Differential Equations*


### Minkowski Causal Cylinders, Causal Diamonds, Null Segments, and Truncated Light-Ray Integrals

`PaperLib.Analysis.Wave.CausalGeometry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Wave/CausalGeometry.lean) · 70 public theorems · 10 definitions · 1,101 lines

Flags: 1 formalization caveat

This module develops the $(1 + 3)$-dimensional Minkowski causal domain geometry on `TauCeti.Spacetime3 := WithLp 2 (EuclideanSpace ℝ (Fin 3) × ℝ)` and the truncated light-ray integral transform along future-pointing unit-time-speed null segments:

1. **Observation Cylinders and Causal Diamonds**: `obsCylinder`, `causalDiamond`, `innerObsCylinder`, and `innerCausalDiamond`, together with non-emptiness, nestedness, explicit closure identities (`closure_innerCausalDiamond_eq`, `closure_causalDiamond_eq`), compactness of closed causal diamonds, convexity of observation cylinders, and causal convexity between causally related endpoints.
2. **Future-Pointing Light-Like Pairs, Null Segments, and Broken Light-Ray Triples**: `IsLightlikePair`, `lightlikeSegment`, `IsBrokenRayTriple`, Euclidean velocity norm `‖γ'(s)‖ = √2` (`hasDerivAt_lightlikeSegment`, `norm_deriv_lightlikeSegment`), affine segment reparametrization, and inward radial light-like reachability from `closure (𝔻ᵢ) \ ℧` into `closure (℧ᵢ)` (`exists_inward_lightlike_to_closure_innerObsCylinder`).
3. **Truncated Light-Ray Integral Transform**: `truncatedRayIntegral`, its linearity (`truncatedRayIntegral_zero`, `truncatedRayIntegral_neg`, `truncatedRayIntegral_add`, `truncatedRayIntegral_sub`, `truncatedRayIntegral_smul`), uniform supremum bounds (`abs_truncatedRayIntegral_le`, `abs_truncatedRayIntegral_le_mul_time`), adjacent interval splitting along null segments (`truncatedRayIntegral_split`, `truncatedRayIntegral_split_endpoint`), and vanishing of exterior tail integrals for functions vanishing on `obsCylinder` (`truncatedRayIntegral_eq_of_support_outside_obsCylinder`).

**Main declarations**

- `TauCeti.mkSpacetime`, `TauCeti.obsCylinder`, `TauCeti.causalDiamond`, `TauCeti.innerObsCylinder`, `TauCeti.innerCausalDiamond`
- `TauCeti.closure_innerCausalDiamond_eq`, `TauCeti.closure_causalDiamond_eq`, `TauCeti.isCompact_closure_innerCausalDiamond`, `TauCeti.isCompact_closure_causalDiamond`, `TauCeti.mem_closure_innerCausalDiamond_of_causal_between`, `TauCeti.mem_closure_causalDiamond_of_causal_between`, `TauCeti.convex_obsCylinder`
- `TauCeti.IsLightlikePair`, `TauCeti.lightlikeSegment`, `TauCeti.IsBrokenRayTriple`, `TauCeti.hasDerivAt_lightlikeSegment`, `TauCeti.norm_deriv_lightlikeSegment`, `TauCeti.exists_inward_lightlike_to_closure_innerObsCylinder`
- `TauCeti.truncatedRayIntegral`, `TauCeti.abs_truncatedRayIntegral_le`, `TauCeti.abs_truncatedRayIntegral_le_mul_time`, `TauCeti.truncatedRayIntegral_split`, `TauCeti.truncatedRayIntegral_split_endpoint`, `TauCeti.truncatedRayIntegral_eq_of_support_outside_obsCylinder`

**Sources**: [Hörmander 2009](https://doi.org/10.1007/978-3-642-00136-9), *The Analysis of Linear Partial Differential Operators IV*; [Taylor 2010](https://doi.org/10.1007/978-1-4419-7055-8), *Partial Differential Equations I*; [Shatah & Struwe 2000](https://doi.org/10.1090/cln/002), *Geometric Wave Equations*; [John 1971](https://doi.org/10.1007/978-1-4615-9966-1), *Partial Differential Equations*


### Linear Wave Uniqueness, Forward-Cone Propagation, and Support Enclosure

`PaperLib.Analysis.Wave.CausalSupport` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Wave/CausalSupport.lean) · 4 public theorems · 0 definitions · 637 lines

This module applies the moving backward-cone energy differential inequalities from `PaperLib.Analysis.Wave.CausalEnergy` together with Grönwall's inequality to establish uniqueness, finite propagation speed, and observation-cylinder support enclosure for strong solutions of linear variable-coefficient wave equations `□u + V u = F` with continuous potential `V : Spacetime3 → ℝ`:

1. **Localized Moving-Cone Vanishing (`isLinearWaveSolution_vanish_movingBall`)**: if `(□ + V) u = F` and `F(t)` vanishes a.e. inside `closedBall x₀ (r₁ + t₁ - t)` for `t ∈ (0, t₁)`, then `u` vanishes throughout the closed cone `‖x - x₀‖ ≤ r₁ / 2 + t₁ - t`.
2. **Global Homogeneous Uniqueness (`eq_zero_of_isLinearWaveSolution_continuous`)**: every solution `w` of `(□ + V) w = 0` for continuous `V` vanishes identically (`w = 0`).
3. **Finite Propagation Speed & Active-Source Enclosure (`isLinearWaveSolution_vanish_forwardCone`, `mem_obsSourceSubmodule_of_isLinearWaveSolution`)**: if `F : obsSourceSubmodule R s T` vanishes on `(-∞, t₀]`, then `u` vanishes for `t ≤ t₀` and for `R + (t - t₀) < ‖x‖`, and every active linear wave solution lies in `obsSourceSubmodule (R + T) s T`.

**Main declarations**

- `HyperbolicWave.isLinearWaveSolution_vanish_movingBall`
- `HyperbolicWave.eq_zero_of_isLinearWaveSolution_continuous`
- `HyperbolicWave.isLinearWaveSolution_vanish_forwardCone`
- `HyperbolicWave.mem_obsSourceSubmodule_of_isLinearWaveSolution`

**Sources**: [John 1971](https://doi.org/10.1007/978-1-4615-9966-1), *Partial Differential Equations*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Taylor 2010](https://doi.org/10.1007/978-1-4419-7055-8), *Partial Differential Equations I*; [Shatah & Struwe 2000](https://doi.org/10.1090/cln/002), *Geometric Wave Equations*


### Cubic Semilinear Wave Equation and Source-to-Solution Forward Map

`PaperLib.Analysis.Wave.CubicForwardMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Wave/CubicForwardMap.lean) · 55 public theorems · 15 definitions · 1,157 lines

Flags: 1 formalization caveat

This module develops the strong d'Alembertian operator on spacetime Sobolev spaces `SpacetimeSobolev Ω s T`, the whole-space cubic semilinear initial-value problem `□u + V u + h u^3 = f` on `ℝ^{1+3}` with vanishing past data `u ≡ 0` for `t ≤ 0`, the active observation-cylinder source space and closed source ball `sourceBall ρ s T ϱ`, and the source-to-solution forward map `cubicSourceToSolutionMap` together with its measurement discrepancy bound:

1. **Weak Spatial Laplacian & Strong d'Alembertian Slice (`Wkp.weakLaplacianL`, `SpacetimeSobolev.boxSlice`)**: packages `x ↦ tr(D∇w(x))` on `W^{2,p}(Ω)` as the continuous linear operator `Wkp.weakLaplacianL : Wkp mu Omega p 2 →L[ℝ] Lp ℝ p (mu.restrict Omega)` with distributional pairing `∫ Δφ · w = ∫ φ · weakLaplacianL w`, and defines the strong slice-wise d'Alembertian `u.boxSlice hs t := ∂_t^2 u(t) - Δ_{x'} u(t) ∈ L²(Ω)` for `u : SpacetimeSobolev Ω s T` (`2 ≤ s`).
2. **Cubic Semilinear Wave Equation (`IsAdmissibleCubicWavePair`, `IsCubicWaveSolution`, `SpacetimeSobolev.ofTimeProfile`)**: formulates `□u + V u + h u^3 = F` on `(0, T) × ℝ³` with `u(0) = ∂_t u(0) = 0` (hence `u ≡ 0` for all `t ≤ 0`), builds separable smooth-in-time profiles `ofTimeProfile g hg w` at arbitrary Sobolev order `s : ℕ`, and constructs an explicit nonzero genuinely time-evolving solution `u(t, x) = t^3 ψ(x)` of the admissible cubic wave equation `□u + u^3 = F` (`V = 0`, `h = 1`) for every `s ≥ 2` (including the paper's `s ≥ 4` regime).
3. **Active Observation Source Space, Source Ball & Forward Map (`obsSourceSubmodule`, `sourceBall`, `cubicWaveSolution`, `cubicSourceToSolutionMap`, `HasForwardMapDiscrepancyLe`)**: defines the closed subspace `obsSourceSubmodule ρ s T ≤ SpacetimeSobolev ⊤ s T` of whole-space Sobolev sources supported in `closedBall 0 ρ` (with isometric embedding `liftCompactBallSource` from compactly supported fields on `spatialBallOpens ρ`), its closed radius-`ϱ` ball `sourceBall ρ s T ϱ`, the forward wave selector `cubicWaveSolution`, the observation-restricted source-to-solution operator `cubicSourceToSolutionMap ρ V h hs`, and the absolute operator discrepancy predicate `HasForwardMapDiscrepancyLe` (`‖(𝒫_{V,h} - 𝒫_{V',h'})(f)‖ ≤ δ` on `sourceBall ρ s T ϱ`).

**Main declarations**

- `TauCeti.Wkp.weakLaplacianL`
- `TauCeti.Wkp.integral_laplacian_smul_eq_weakLaplacianL`
- `TauCeti.SpacetimeSobolev.spatialLaplacianSlice`
- `TauCeti.SpacetimeSobolev.boxSlice`
- `TauCeti.SpacetimeSobolev.integral_boxSlice_mul_testFunction`
- `TauCeti.SpacetimeSobolev.ofTimeProfile`
- `TauCeti.IsAdmissibleCubicWavePair`
- `TauCeti.IsCubicWaveSolution`
- `TauCeti.HasUniqueCubicWaveSolution`
- `TauCeti.obsSourceSubmodule`
- `TauCeti.liftCompactBallSource`
- `TauCeti.sourceBall`
- `TauCeti.cubicWaveSolution`
- `TauCeti.cubicSourceToSolutionMap`
- `TauCeti.IsWellPosedCubicWaveOnBall`
- `TauCeti.HasForwardMapDiscrepancyLe`
- `TauCeti.exists_nonzero_admissible_cubicWaveSolution`

**Sources**: [Taylor 2010](https://doi.org/10.1007/978-1-4419-7049-7), *Partial Differential Equations III*; [Shatah & Struwe 2000](https://doi.org/10.1090/cln/002), *Geometric Wave Equations*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Bahouri, Chemin & Danchin 2011](https://doi.org/10.1007/978-3-642-16830-7), *Fourier Analysis and Nonlinear Partial Differential Equations*


### Cubic Spacetime Sobolev Product Algebra with Smooth Coefficient

`PaperLib.Analysis.Wave.CubicProductAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Wave/CubicProductAlgebra.lean) · 12 public theorems · 9 definitions · 1,263 lines

This module combines the spatial smooth-coefficient multiplication `HyperbolicWave.wkpKerSmoothMul` and the bilinear spacetime Sobolev product `HyperbolicWave.spacetimeMulSub` to construct the symmetric continuous trilinear multiplication operator `(u₀, u₁, u₂) ↦ h · u₀ · u₁ · u₂` on `TauCeti.obsSourceSubmodule R s T` (`3 ≤ s`, `0 ≤ T`):

1. **Temporal Derivative Slices of Smooth Coefficients (`timeSliceDeriv`)**: iterates Fréchet differentiation along `PaperLib.spacetimeBasisTime` and bounds `‖D^a_x (∂_t^j h(t, ·))(x)‖ ≤ ‖D^{a+j} h(t, x)‖` together with the exact time-derivative `HasDerivAt (fun σ ↦ D^a_x (timeSliceDeriv h j σ) x) (D^a_x (timeSliceDeriv h (j + 1) σ) x) σ`.
2. **Smooth-Coefficient Multiplication on Active Sources (`obsSourceSmoothMul`)**: packages `u ↦ h · u` on `obsSourceSubmodule R s T` via Leibniz's rule across time slices, with operator norm bounded by `((s : ℝ) + 1) * 2 ^ (s + 1) * M_h` whenever `HasCompactCkBound s (spacetimeCylinderCompact T R) M_h h`.
3. **Symmetric Trilinear Cubic Operator (`cubicProdOp`)**: composes `obsSourceSmoothMul` with two applications of `spacetimeMulSub`, proves full `S₃`-permutation symmetry (`cubicProdOp_perm`) when `0 < T`, pointwise continuous representative agreement (`continuousRep_cubicProdOp`), and the sharp `cubicProdBound s * M_h` operator norm bound (`norm_cubicProdOp_le`).

**Main declarations**

- `HyperbolicWave.timeSliceDeriv`
- `HyperbolicWave.contDiff_timeSliceDeriv`
- `HyperbolicWave.norm_iteratedFDeriv_timeSliceDeriv_le`
- `HyperbolicWave.obsSourceSmoothMul`
- `HyperbolicWave.norm_obsSourceSmoothMul_le`
- `HyperbolicWave.norm_slice_obsSourceSmoothMul_le`
- `HyperbolicWave.continuousRep_obsSourceSmoothMul`
- `HyperbolicWave.cubicProdBound`
- `HyperbolicWave.cubicProdBound_pos`
- `HyperbolicWave.cubicProdOp`
- `HyperbolicWave.cubicProdOp_perm`
- `HyperbolicWave.norm_cubicProdOp_le`
- `HyperbolicWave.continuousRep_cubicProdOp`

**Sources**: [Taylor 2010](https://doi.org/10.1007/978-1-4419-7049-7), *Partial Differential Equations III*; [Bahouri, Chemin & Danchin 2011](https://doi.org/10.1007/978-3-642-16830-7), *Fourier Analysis and Nonlinear Partial Differential Equations*; [Shatah & Struwe 2000](https://doi.org/10.1090/cln/002), *Geometric Wave Equations*; [Taylor 2010](https://doi.org/10.1007/978-1-4419-7055-8), *Partial Differential Equations I*


### Point-Source Initial-Value Problem and Microlocal Smooth Gluing

`PaperLib.Analysis.Wave.CylinderTrace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Wave/CylinderTrace.lean) · 9 public theorems · 1 definitions · 421 lines

This module formalizes the distributional retarded point-source initial-value problem, global smooth-representative gluing via partitions of unity outside the wavefront projection, and integral step-wave assembly across Lebesgue-null arrival hypersurfaces:

1. **Retarded Point-Source IVP (`IsPointSourceIVPSolution`)**: characterizes distributional solutions of `ℒ_{A,b} U = 4π H(t) δ(x - p)` vanishing on `{t < 0}`, proves the microlocal source-axis inclusion `sourceAxisWaveFront p ⊆ U.waveFrontSet` and non-vanishing `U ≠ 0`, and verifies the Euclidean fundamental solution `euclPointSourceDist p` unconditionally.
2. **Global Microlocal Smooth Gluing & Arrival-Graph Assembly**: `exists_real_smooth_ae_eq_of_forall_notMem_waveFrontSet` glues local smooth representatives on any open set disjoint from the wavefront projection of a locally integrable real distribution, `measure_arrivalGraph_eq_zero` shows the arrival hypersurface `{t = α(x)}` has Lebesgue measure zero, and `integral_eq_stepWaveFun_of_ae_regions` assembles `stepWaveFun v α` across `{t = α}`.

**Main declarations**

- `TauCeti.IsPointSourceIVPSolution`, `TauCeti.isPointSourceIVPSolution_euclPointSourceDist`, `TauCeti.sourceAxisWaveFront_subset_waveFrontSet_of_isPointSourceIVPSolution`, `TauCeti.not_isPointSourceIVPSolution_zero`
- `TauCeti.exists_real_smooth_ae_eq_of_forall_notMem_waveFrontSet`, `TauCeti.measure_arrivalGraph_eq_zero`, `TauCeti.integral_eq_stepWaveFun_of_ae_regions`

**Sources**: [Hörmander 2009](https://doi.org/10.1007/978-3-642-00136-9), *The Analysis of Linear Partial Differential Operators IV*; [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Sogge 2017](https://doi.org/10.1017/9781316341186), *Fourier Integrals in Classical Analysis*; [Hörmander 2007](https://doi.org/10.1007/978-3-540-49938-1), *The Analysis of Linear Partial Differential Operators III*


### Duhamel's Formula for the One-Dimensional Inhomogeneous Wave Equation

`PaperLib.Analysis.Wave.Duhamel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Wave/Duhamel.lean) · 15 public theorems · 1 definitions · 702 lines

This module defines the Duhamel operator `TauCeti.PDE.waveDuhamel` for the one-dimensional inhomogeneous wave equation

**Main declarations**

- `TauCeti.PDE.waveDuhamel`, `TauCeti.PDE.waveDuhamel_def`, `TauCeti.PDE.waveDuhamel_zero_time`, `TauCeti.PDE.waveDuhamel_zero`, `TauCeti.PDE.waveDuhamel_neg_time`, `TauCeti.PDE.waveDuhamel_congr`, `TauCeti.PDE.waveDuhamel_congr_cone`, `TauCeti.PDE.waveDuhamel_const`, `TauCeti.PDE.waveDuhamel_nonneg`, `TauCeti.PDE.waveDuhamel_mono`, `TauCeti.PDE.waveDuhamel_add`, `TauCeti.PDE.waveDuhamel_smul`
- `TauCeti.PDE.eq_dAlembert_add_waveDuhamel_of_Ico`, `TauCeti.PDE.eq_dAlembert_add_waveDuhamel_of_Ico_deriv`, `TauCeti.PDE.eq_dAlembert_add_waveDuhamel`
- `TauCeti.PDE.waveDuhamel_poly_witness`

**Sources**: [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Taylor 2010](https://doi.org/10.1007/978-1-4419-7055-8), *Partial Differential Equations I*; [John 1971](https://doi.org/10.1007/978-1-4615-9966-1), *Partial Differential Equations*; [Courant & Hilbert 1954](https://doi.org/10.1002/9783527617234), *Methods of Mathematical Physics*


### The One-Dimensional Retarded Duhamel Wave Operator and Characteristic Regularity

`PaperLib.Analysis.Wave.Duhamel1D` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Wave/Duhamel1D.lean) · 29 public theorems · 2 definitions · 1,426 lines

For a real normed (or Banach) space `E` and a spacetime forcing field `F : ℝ → ℝ → E` (taking time `t` first and space `x` second, matching `TauCeti.PDE.dAlembert`), the **one-dimensional retarded Duhamel wave operator** is the iterated oriented interval integral over the solid backward light-cone `Δ(t, x) = {(s, y) | s ∈ uIcc 0 t ∧ y ∈ uIcc (x - (t - s)) (x + (t - s))}`:

**Main declarations**

- `PDE.waveDuhamel1D`, `PDE.waveDuhamel1D_def`
- `PDE.waveDuhamel1D_zero_left`, `PDE.waveDuhamel1D_zero_forcing`, `PDE.waveDuhamel1D_congr`, `PDE.waveDuhamel1D_neg`, `PDE.waveDuhamel1D_smul`, `PDE.waveDuhamel1D_add`, `PDE.waveDuhamel1D_sub`, `PDE.waveDuhamel1D_neg_space`, `PDE.waveDuhamel1D_const`, `PDE.norm_waveDuhamel1D_le`, `PDE.waveDuhamel1D_nonneg`, `PDE.waveDuhamel1D_mono`, `PDE.waveDuhamel1D_eq_zero_of_lt_abs`
- `PDE.waveDuhamel1D_eq_nullIntegral`
- `PDE.hasDerivWithinAt_waveDuhamel1D_time`, `PDE.derivWithin_waveDuhamel1D_time`, `PDE.derivWithin_waveDuhamel1D_zero`, `PDE.hasDerivAt_waveDuhamel1D_space`, `PDE.deriv_waveDuhamel1D_space`, `PDE.contDiffOn_one_waveDuhamel1D`, `PDE.hasDerivAt_waveDuhamel1D_time`, `PDE.contDiff_one_waveDuhamel1D`, `PDE.contDiff_one_waveDuhamel1D_abs_sub`, `PDE.not_contDiffAt_two_waveDuhamel1D_abs_sub`
- `PDE.contDiffOn_two_waveDuhamel1D`, `PDE.derivWithin_derivWithin_waveDuhamel1D_sub_deriv_deriv`, `PDE.contDiffOn_two_of_eq_dAlembert_add_waveDuhamel1D`

**Sources**: [John 1971](https://doi.org/10.1007/978-1-4615-9966-1), *Partial Differential Equations*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Whitham 1999](https://doi.org/10.1002/9781118032954), *Linear and Nonlinear Waves*; [Taylor 2010](https://doi.org/10.1007/978-1-4419-7055-8), *Partial Differential Equations I*


### Kirchhoff Waves, Archimedes Cap Measure, and Sharp Huygens Decay in Euclidean Three-Space

`PaperLib.Analysis.Wave.EuclideanWave` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Wave/EuclideanWave.lean) · 37 public theorems · 3 definitions · 1,027 lines

Flags: 1 formalization caveat

In a three-dimensional real inner product space `E` (`Module.finrank ℝ E = 3`), the 3D Darboux factorization `∂_r² (r • M_f(r, x)) = r • Δ_x M_f(r, x)` yields Kirchhoff's explicit solution of the Cauchy problem `∂_τ² u - Δ_x u = 0` in a real Banach space `F`, its `2`-dimensional Hausdorff surface integral form, `C^k` regularity, singular-time Cauchy limits, Archimedes' spherical cap measure `σ(C(u, t)) = 2π(1 - t)`, sphere-ball intersection area bounds, uniform `O(|τ - τ₀|⁻¹)` compact-support decay, and the sharp Huygens principle.

**Main declarations**

- `TauCeti.toSphere_univ_of_finrank_three`, `TauCeti.volume_toSphere_univ_of_finrank_three`, `TauCeti.sphericalMean_eq_surfaceIntegral_of_finrank_three`
- `TauCeti.kirchhoffWaveOp`, `TauCeti.kirchhoffWaveOpExpanded`, `TauCeti.kirchhoffWaveOpSurface`, `TauCeti.kirchhoffWaveOp_eq_expanded`, `TauCeti.kirchhoffWaveOp_eq_surface`, `TauCeti.kirchhoffWaveOp_shift`, `TauCeti.kirchhoffWaveOp_self`
- `TauCeti.contDiff_radialDerivSphericalMean`, `TauCeti.contDiff_kirchhoffWaveOp`, `TauCeti.deriv_kirchhoffWaveOp`, `TauCeti.deriv_kirchhoffWaveOp_self`, `TauCeti.laplacian_radialDerivSphericalMean`, `TauCeti.kirchhoffWaveOp_waveEq`, `TauCeti.kirchhoffWaveOp_zero_waveEq`, `TauCeti.tendsto_kirchhoffWaveOp_initialTime`, `TauCeti.tendsto_deriv_kirchhoffWaveOp_initialTime`, `TauCeti.tendsto_kirchhoffWaveOp_zero_right`, `TauCeti.tendsto_deriv_kirchhoffWaveOp_zero_right`
- `TauCeti.toSphere_closedSphericalCap_of_finrank_three`, `TauCeti.toSphere_real_closedSphericalCap_of_finrank_three`, `TauCeti.euclideanHausdorffMeasure_closedSphericalCap_of_finrank_three`, `TauCeti.toSphere_sphere_inter_closedBall_le`, `TauCeti.toSphere_real_sphere_inter_closedBall_le`, `TauCeti.euclideanHausdorffMeasure_sphere_inter_closedBall_le`, `TauCeti.norm_kirchhoffWaveOp_le_of_support_subset`, `TauCeti.kirchhoffWaveOp_eq_zero_of_disjoint_sphere`, `TauCeti.kirchhoffWaveOp_eq_zero_of_lt_abs_sub`, `TauCeti.kirchhoffWaveOp_eq_zero_of_abs_sub_lt`, `TauCeti.kirchhoffWaveOp_witness_norm_sq_fin3`

**Sources**: [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [John 1971](https://doi.org/10.1007/978-1-4615-9966-1), *Partial Differential Equations*; [Folland 1976](https://doi.org/10.1515/9780691213033), *Introduction to Partial Differential Equations*; [Courant & Hilbert 1954](https://doi.org/10.1002/9783527617234), *Methods of Mathematical Physics*; [Sogge 2017](https://doi.org/10.1017/9781316341186), *Fourier Integrals in Classical Analysis*


### Fourier–Sobolev Equivalence, Multipliers, and Higher-Order Weak Laplacians

`PaperLib.Analysis.Wave.FourierBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Wave/FourierBridge.lean) · 16 public theorems · 8 definitions · 853 lines

This module bridges the weak-derivative Sobolev hierarchy `TauCeti.Wkp volume ⊤ 2 k` (`k : ℕ`) and the Fourier-analytic fractional Sobolev Hilbert spaces `PaperLib.RealFracSobolev E r` (`r : ℝ`) over any finite-dimensional real inner product space `E`:

1. **Inclusion & Bounded Even Fourier Multipliers on `RealFracSobolev E r`**: constructs the continuous inclusion `realFracInclusion` (`‖realFracInclusion‖ ≤ √2` for `0 ≤ r₁ ≤ r₂`), bounded zero-order even multiplier operators `evenMultiplierCLM` (`|m ξ| ≤ B ⇒ ‖M‖ ≤ B`), derivative-loss even multiplier operators `evenDerivMultiplierCLM` (`|m ξ| ≤ C (2π‖ξ‖)^d ⇒ ‖M‖ ≤ √2 * C` from `H^{r+d}` into `H^r`), and the Sobolev weak Laplacian `weakLaplacianRealFrac : H^{r+2} →L[ℝ] H^r`.
2. **Whole-Space Calderón Equivalence `wkpToRealFracSobolevCLE`**: via Calderón's identification `MeasureTheory.Lp.memSobolev_natCast_iff_exists_wkp_value_eq`, the closed graph theorem, and Banach's bounded inverse theorem, constructs the canonical continuous linear equivalence `Wkp volume ⊤ 2 k ≃L[ℝ] RealFracSobolev E k` commuting with `Wkp.lowerOrderIter` and `realFracInclusion`.
3. **Arbitrary-Order `Wkp` Weak Laplacian `wkpLaplacianGeneral`**: transfers `weakLaplacianRealFrac` to `Wkp volume ⊤ 2 a →L[ℝ] Wkp volume ⊤ 2 b` for any `b + 2 ≤ a` without dependent `ℕ`-casts, and proves distributional agreement of `Wkp.value b` with `TauCeti.Wkp.weakLaplacianL` by pairing against compactly supported smooth test functions.

**Main declarations**

- `HyperbolicWave.realFracInclusion`
- `HyperbolicWave.norm_realFracInclusion_le`
- `HyperbolicWave.evenMultiplierCLM`
- `HyperbolicWave.norm_evenMultiplierCLM_le`
- `HyperbolicWave.evenDerivMultiplierCLM`
- `HyperbolicWave.norm_evenDerivMultiplierCLM_le`
- `HyperbolicWave.weakLaplacianRealFrac`
- `HyperbolicWave.norm_weakLaplacianRealFrac_le`
- `HyperbolicWave.wkpToRealFracSobolevCLE`
- `HyperbolicWave.wkpLaplacianGeneral`
- `HyperbolicWave.value_wkpLaplacianGeneral`
- `HyperbolicWave.lowerOrderIter_wkpLaplacianGeneral`

**Sources**: [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Taylor 2010](https://doi.org/10.1007/978-1-4419-7055-8), *Partial Differential Equations I*; [Bahouri, Chemin & Danchin 2011](https://doi.org/10.1007/978-3-642-16830-7), *Fourier Analysis and Nonlinear Partial Differential Equations*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*


### Fourier Free-Wave Propagators on Real Fractional and Integer Sobolev Spaces

`PaperLib.Analysis.Wave.FourierWavePropagators` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Wave/FourierWavePropagators.lean) · 20 public theorems · 6 definitions · 785 lines

This module constructs the whole-space free-wave Fourier propagators `(cos(t√(-Δ)), sin(t√(-Δ))/√(-Δ))` on `PaperLib.RealFracSobolev E r` (`r ≥ 0`) over any finite-dimensional real inner product space `E`, and transfers them via `HyperbolicWave.wkpToRealFracSobolevCLE` to `TauCeti.Wkp volume ⊤ 2 k` on `ℝ³`:

1. **Scalar Wave Symbols (`cosSymbol`, `sinSymbol`)**: proves evenness, uniform bounds `|cosSymbol t ξ| ≤ 1` and `|sinSymbol t ξ| ≤ |t|`, time differentiation `d/dt sinSymbol = cosSymbol` and `d/dt cosSymbol = -(2π‖ξ‖)² sinSymbol`, and Lipschitz bounds via MVT.
2. **Fractional-Sobolev Propagators (`waveCosOp`, `waveSinOp`)**: packages `C(t), S(t) : RealFracSobolev E r →L[ℝ] RealFracSobolev E r`, proves joint continuity `(t, u) ↦ (waveCosOp hr t u, waveSinOp hr t u)` and Fréchet time derivatives via dominated convergence (`d/dt waveSinOp = waveCosOp` in `H^r`, and `d/dt waveCosOp = weakLaplacianRealFrac ∘ waveSinOp` from `H^{r₂}` into `H^{r₁}` whenever `r₁ + 2 ≤ r₂`).
3. **`Wkp` Propagators on `ℝ³` (`waveCosWkp`, `waveSinWkp`)**: conjugates `waveCosOp`, `waveSinOp` across `wkpToRealFracSobolevCLE`, inheriting joint continuity, operator norm bounds, and `Wkp`-valued Fréchet time derivatives.

**Main declarations**

- `HyperbolicWave.cosSymbol`
- `HyperbolicWave.sinSymbol`
- `HyperbolicWave.cosSymbol_zero`
- `HyperbolicWave.sinSymbol_zero`
- `HyperbolicWave.waveCosOp`
- `HyperbolicWave.waveSinOp`
- `HyperbolicWave.waveCosOp_zero`
- `HyperbolicWave.waveSinOp_zero`
- `HyperbolicWave.fourierLp_waveCosOp_ae`
- `HyperbolicWave.fourierLp_waveSinOp_ae`
- `HyperbolicWave.norm_waveCosOp_le`
- `HyperbolicWave.norm_waveSinOp_le`
- `HyperbolicWave.continuous_waveCosOp`
- `HyperbolicWave.continuous_waveSinOp`
- `HyperbolicWave.hasDerivAt_waveSinOp`
- `HyperbolicWave.hasDerivAt_realFracInclusion_waveCosOp`
- `HyperbolicWave.waveCosWkp`
- `HyperbolicWave.waveSinWkp`
- `HyperbolicWave.waveCosWkp_zero`
- `HyperbolicWave.waveSinWkp_zero`
- `HyperbolicWave.norm_waveCosWkp_le`
- `HyperbolicWave.norm_waveSinWkp_le`
- `HyperbolicWave.continuous_waveCosWkp`
- `HyperbolicWave.continuous_waveSinWkp`
- `HyperbolicWave.hasDerivAt_waveSinWkp`
- `HyperbolicWave.hasDerivAt_lowerOrderIter_waveCosWkp`

**Sources**: [Taylor 2010](https://doi.org/10.1007/978-1-4419-7055-8), *Partial Differential Equations I*; [Bahouri, Chemin & Danchin 2011](https://doi.org/10.1007/978-3-642-16830-7), *Fourier Analysis and Nonlinear Partial Differential Equations*; [Shatah & Struwe 2000](https://doi.org/10.1090/cln/002), *Geometric Wave Equations*; [Strichartz 1977](https://doi.org/10.1215/s0012-7094-77-04430-1), *Restrictions of Fourier transforms to quadratic surfaces and decay of solutions of wave equations*


### Free-Wave `L²` Backward Causal-Cone Energy Estimate

`PaperLib.Analysis.Wave.FreeConeEstimate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Wave/FreeConeEstimate.lean) · 1 public theorems · 1 definitions · 926 lines

This module establishes the quantitative `L²` causal-cone energy inequality for solutions of the whole-space free wave equation `□w = G` (`V = 0`, `w(0) = ∂_t w(0) = 0`) on an interior observation cylinder `innerObsCylinder T t₁ ρ₁`:

**Main declarations**

- `HyperbolicWave.freeWave_l2_cone_energy_le`

**Sources**: [Shatah & Struwe 2000](https://doi.org/10.1090/cln/002), *Geometric Wave Equations*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Taylor 2010](https://doi.org/10.1007/978-1-4419-7049-7), *Partial Differential Equations III*; [Strichartz 1977](https://doi.org/10.1215/s0012-7094-77-04430-1), *Restrictions of Fourier transforms to quadratic surfaces and decay of solutions of wave equations*


### Higher-Regularity Free-Wave Duhamel Solution Operator

`PaperLib.Analysis.Wave.FreeWaveFourier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Wave/FreeWaveFourier.lean) · 15 public theorems · 5 definitions · 877 lines

This module packages the whole-space free-wave Duhamel solution operator `freeWaveDuhamel s T` on `TauCeti.SpacetimeSobolev ⊤ s T` using the Fourier `Wkp` cosine/sine propagators `HyperbolicWave.waveCosWkp` and `HyperbolicWave.waveSinWkp`:

1. **Duhamel Slice Recursion & Continuity (`duhamelSlice`, `freeWaveDuhamel`)**: defines `w(t) = ∫₀ᵗ waveSinWkp s (t - τ) (G(τ)) dτ` at order `0`, `∂_t w(t) = ∫₀ᵗ lowerOrderIter (waveCosWkp s (t - τ) (G(τ))) dτ` at order `1`, and closes all higher time-derivative slices `k + 2 ≤ s` recursively via `∂_t^{k+2} w = ∂_t^k G + Δ ∂_t^k w` using `HyperbolicWave.wkpLaplacianGeneral` and moving-boundary Leibniz differentiation.
2. **Whole-Space Free-Wave Well-Posedness & Slice Integral Bounds**: proves `IsLinearWaveSolution 0 hs G (freeWaveDuhamel s T G)` (`2 ≤ s`), operator norm bound `‖freeWaveDuhamel s T‖ ≤ freeWaveDuhamelBound s T`, Volterra slice-wise integral bounds for Picard contraction on variable-coefficient problems, and non-vacuity for every `0 < T`.

**Main declarations**

- `HyperbolicWave.freeWaveDuhamelBound`
- `HyperbolicWave.freeWaveDuhamelBound_def`
- `HyperbolicWave.freeWaveDuhamel`
- `HyperbolicWave.freeWaveDuhamel_slice_zero`
- `HyperbolicWave.freeWaveDuhamel_slice_one`
- `HyperbolicWave.freeWaveDuhamel_slice_add_two`
- `HyperbolicWave.freeWaveDuhamel_evalTime`
- `HyperbolicWave.freeWaveDuhamel_evalTime_zero`
- `HyperbolicWave.freeWaveDuhamel_dt1`
- `HyperbolicWave.freeWaveDuhamel_dt1_zero`
- `HyperbolicWave.freeWaveDuhamel_dt2`
- `HyperbolicWave.isLinearWaveSolution_freeWaveDuhamel`
- `HyperbolicWave.norm_freeWaveDuhamel_le`
- `HyperbolicWave.norm_slice_freeWaveDuhamel_zero_le`
- `HyperbolicWave.norm_slice_freeWaveDuhamel_one_le`
- `HyperbolicWave.norm_slice_freeWaveDuhamel_add_two_le`
- `HyperbolicWave.exists_nonzero_freeWaveDuhamel`

**Sources**: [Bahouri, Chemin & Danchin 2011](https://doi.org/10.1007/978-3-642-16830-7), *Fourier Analysis and Nonlinear Partial Differential Equations*; [Shatah & Struwe 2000](https://doi.org/10.1090/cln/002), *Geometric Wave Equations*; [Taylor 2010](https://doi.org/10.1007/978-1-4419-7055-8), *Partial Differential Equations I*; [Ginibre & Velo 1995](https://doi.org/10.1006/jfan.1995.1119), *Generalized Strichartz Inequalities for the Wave Equation*


### Positive Radial Entire Helmholtz Eigenfunctions on Euclidean Space

`PaperLib.Analysis.Wave.HelmholtzEigenfunction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Wave/HelmholtzEigenfunction.lean) · 46 public theorems · 3 definitions · 1,155 lines

For `N : ℕ`, the canonical **spherical Helmholtz eigenfunction** on `ℝ^N` is the normalized unit-sphere average `sphericalHelmholtz N x := ⨍ ω : sphere 0 1, exp ⟪x, ω⟫_ℝ ∂volume.toSphere`, with rescaling `sphericalHelmholtzScaled N lam x := sphericalHelmholtz N (lam • x)`. For `N ≥ 1`, it is positive (`≥ 1`), bounded above by `exp ‖x‖`, orthogonally invariant, real analytic (`ContDiff ℝ ⊤`), and solves `Δ φ = φ` (`Δ φ_λ = λ² φ_λ`). It equals `cosh (x 0)` when `N = 1`, admits a codimension-1 polar-slice integral for `N ≥ 2`, satisfies two-sided global Yordanov–Zhang bounds `(1 + ‖x‖)^(-(N-1)/2) exp ‖x‖`, and yields scaled ball `L^θ` bounds.

**Main declarations**

- `TauCeti.sphericalHelmholtz`, `TauCeti.sphericalHelmholtzScaled`, and `@[simp]`/`_def` API
- `TauCeti.sphericalHelmholtz_pos`, `TauCeti.one_le_sphericalHelmholtz`, `TauCeti.sphericalHelmholtz_le_exp_norm`, `TauCeti.sphericalHelmholtz_comp_linearIsometryEquiv`, `TauCeti.abs_sphericalHelmholtzScaled_sub_one_le_on_closedBall`, `TauCeti.tendsto_sSup_sphericalHelmholtzScaled_closedBall_nhdsWithin_zero`
- `TauCeti.sphericalHelmholtz_dim_one`, `TauCeti.sphericalHelmholtz_dim_one_eq_add_exp_div_two`
- `TauCeti.analyticOnNhd_sphericalHelmholtz`, `TauCeti.contDiff_sphericalHelmholtz`, `TauCeti.contDiff_sphericalHelmholtzScaled`, `TauCeti.laplacian_sphericalHelmholtz`, `TauCeti.laplacian_sphericalHelmholtzScaled`
- `TauCeti.sphericalHelmholtz_eq_polarSlice_integral`, `TauCeti.sphericalHelmholtzScaled_eq_polarSlice_integral`
- `TauCeti.exists_sphericalHelmholtz_bounds`, `TauCeti.exists_sphericalHelmholtzScaled_bounds`
- `TauCeti.integrableOn_sphericalHelmholtzScaled_rpow`, `TauCeti.exists_integral_closedBall_sphericalHelmholtzScaled_rpow_le_scaleInvariant`, `TauCeti.exists_integral_ball_sphericalHelmholtzScaled_rpow_le_scaleInvariant`, `TauCeti.exists_integral_closedBall_sphericalHelmholtzScaled_rpow_le`, `TauCeti.exists_integral_ball_sphericalHelmholtzScaled_rpow_le`, `TauCeti.exists_radius_integral_ball_sphericalHelmholtzScaled_rpow_le`
- Witnesses: `TauCeti.sphericalHelmholtz_dim_one_witness`, `TauCeti.sphericalHelmholtz_dim_three_zero_witness`, `TauCeti.not_sphericalHelmholtz_eq_unnormalized_polarSlice`, `TauCeti.not_laplacian_sphericalHelmholtzScaled_eq_sq_mul_sphericalHelmholtz`

**Sources**: [Taylor 1996](https://doi.org/10.1007/978-1-4419-7052-7), *Partial Differential Equations II*; [Chavel 1984](https://doi.org/10.1016/s0079-8169(08)x6051-9), *Eigenvalues in Riemannian Geometry*; [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*; [Courant & Hilbert 1954](https://doi.org/10.1002/9783527617234), *Methods of Mathematical Physics*; [Folland 1976](https://doi.org/10.1515/9780691213033), *Introduction to Partial Differential Equations*


### Hyperbolic Geodesic Spherical Means and the Hyperbolic Darboux Equation

`PaperLib.Analysis.Wave.HyperbolicMean` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Wave/HyperbolicMean.lean) · 35 public theorems · 8 definitions · 923 lines

On hyperbolic `(m + 1)`-space `HypSpace m` (`m : ℕ`) in global hyperboloid graph coordinates with sectional curvature `-1`, geodesics from `p : HypSpace m` are transported from `hypOrigin m` by `LorentzGroup.boostTo p.ofWithMetric`. This module defines `hypSphericalMean` and `hypRadialDerivMean`, proves their frame-independent exponential characterizations, Lorentz equivariance, evenness, joint `C^k` regularity, radial differentiation, Laplace–Beltrami commutation, the hyperbolic Euler–Poisson–Darboux equation, the 3D conformal shift identity on `HypSpace 2`, and a non-vacuity witness via `hypTime`.

**Main declarations**

- `TauCeti.Mostow.hypOriginIso`, `hypOriginFrame`, `riemannianExp_hypOriginFrame`
- `TauCeti.Mostow.hypSphericalMean`, `hypRadialDerivMean`, `hypSphericalMean_def`, `hypRadialDerivMean_def`, `hypSphericalMean_eq_exp`, `hypRadialDerivMean_eq_deriv_exp`, `hypRadialDerivMean_eq_mfderiv_exp`
- `TauCeti.Mostow.hypSphericalMean_zero`, `hypRadialDerivMean_zero`, `hypSphericalMean_neg`, `hypSphericalMean_smul`, `hypSphericalMean_add`, `hypSphericalMean_sub`, `hypSphericalMean_zero_radius`, `hypSphericalMean_const`, `hypSphericalMean_hypOrigin`, `hypRadialDerivMean_hypOrigin`
- `TauCeti.Mostow.hypSphericalMean_comp_smul`, `hypSphericalMean_neg_radius`, `contDiff_hypSphericalMean_coords`, `contMDiff_hypSphericalMean`, `hasDerivAt_hypSphericalMean`, `deriv_hypSphericalMean`, `deriv_hypSphericalMean_zero`, `hypRadialDerivMean_neg_radius`, `hypRadialDerivMean_zero_radius`, `laplaceBeltrami_hypSphericalMean`
- `TauCeti.Mostow.deriv_deriv_hypSphericalMean_add`, `hasDerivAt_sinh_pow_mul_deriv_hypSphericalMean`, `deriv_sinh_pow_mul_deriv_hypSphericalMean`, `hasDerivAt_deriv_sinh_mul_hypSphericalMean_three`, `deriv_deriv_sinh_mul_hypSphericalMean_three`
- `TauCeti.Mostow.hypSphericalMean_hypTime`, `laplaceBeltrami_hypTime`, `hypDarboux_witness_hypTime_three`

**Sources**: [Lee 2018](https://doi.org/10.1007/978-3-319-91755-9), *Introduction to Riemannian Manifolds*; [Helgason 1992](https://doi.org/10.1016/0022-1236(92)90108-u), *Huygens' principle for wave equations on symmetric spaces*; [Tataru 2000](https://doi.org/10.1090/s0002-9947-00-02750-1), *Strichartz estimates in the hyperbolic space and global existence for the semilinear wave equation*; [Chavel 1984](https://doi.org/10.1016/s0079-8169(08)x6051-9), *Eigenvalues in Riemannian Geometry*


### Hyperbolic Conformal Waves, Geodesic Cap Decay, and Sharp Huygens Principle on `ℍ³`

`PaperLib.Analysis.Wave.HyperbolicWave` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Wave/HyperbolicWave.lean) · 53 public theorems · 7 definitions · 1,339 lines

In three-dimensional hyperbolic space `HypSpace 2 = ℍ³`, the conformal shift identity `∂_r² (sinh r * M^H_f(r, x)) = sinh r * (Δ_H M^H_f(r, x) + M^H_f(r, x))` yields the Klainerman–Sarnak spherical-means propagator `hypWaveOp f g τ₀ τ x` solving the shifted conformal wave equation `∂_τ² u - Δ_H u - u = 0` with prescribed Cauchy data `(f, g)` at initial time `τ₀`.

**Main declarations**

- `TauCeti.Mostow.hypClosedBall`, `TauCeti.Mostow.hypGeodesicSphere`, `TauCeti.Mostow.hypDist_riemannianExp_hypOriginFrame`
- `TauCeti.Mostow.hypWaveOp`, `TauCeti.Mostow.hypWaveOpExpanded`, `TauCeti.Mostow.hypGeodesicSphereMeasure`, `TauCeti.Mostow.hypGeodesicSphereMeasure_eq_map_frame`, `TauCeti.Mostow.hypGeodesicSphereMeasure_apply_frame`, `TauCeti.Mostow.hypGeodesicSphereMeasure_univ`, `TauCeti.Mostow.hypSphericalMean_eq_geodesicSphereIntegral`
- `TauCeti.Mostow.hypWaveOp_zero`, `TauCeti.Mostow.hypWaveOp_neg`, `TauCeti.Mostow.hypWaveOp_shift`, `TauCeti.Mostow.hypWaveOp_eq_expanded`, `TauCeti.Mostow.hypWaveOp_smul`, `TauCeti.Mostow.hypWaveOp_add`, `TauCeti.Mostow.hypWaveOp_self`, `TauCeti.Mostow.hypWaveOp_even_pos`, `TauCeti.Mostow.hypWaveOp_odd_vel`
- `TauCeti.Mostow.contDiff_hypRadialDerivMean_coords`, `TauCeti.Mostow.contMDiff_hypRadialDerivMean`, `TauCeti.Mostow.contMDiff_hypWaveOp`, `TauCeti.Mostow.hasDerivAt_hypWaveOp`, `TauCeti.Mostow.deriv_hypWaveOp`, `TauCeti.Mostow.deriv_hypWaveOp_self`, `TauCeti.Mostow.laplaceBeltrami_hypRadialDerivMean`, `TauCeti.Mostow.hypWaveOp_waveEq`, `TauCeti.Mostow.hypWaveOp_zero_waveEq`, `TauCeti.Mostow.tendsto_hypWaveOp_initialTime`, `TauCeti.Mostow.tendsto_deriv_hypWaveOp_initialTime`, `TauCeti.Mostow.tendsto_hypWaveOp_zero`, `TauCeti.Mostow.tendsto_hypWaveOp_zero_right`, `TauCeti.Mostow.tendsto_deriv_hypWaveOp_zero`, `TauCeti.Mostow.tendsto_deriv_hypWaveOp_zero_right`
- `TauCeti.Mostow.toSphere_hypGeodesicSphere_inter_hypClosedBall_le`, `TauCeti.Mostow.toSphere_real_hypGeodesicSphere_inter_hypClosedBall_le`, `TauCeti.Mostow.hypGeodesicSphereMeasure_hypClosedBall_le`, `TauCeti.Mostow.hypGeodesicSphereMeasure_real_hypClosedBall_le`, `TauCeti.Mostow.abs_hypWaveOp_le_of_support_subset`, `TauCeti.Mostow.exists_abs_hypWaveOp_le_exp_neg`, `TauCeti.Mostow.hypWaveOp_eq_zero_of_disjoint_sphere`, `TauCeti.Mostow.hypWaveOp_eq_zero_of_lt_abs_sub`, `TauCeti.Mostow.hypWaveOp_eq_zero_of_abs_sub_lt`, `TauCeti.Mostow.hypWaveOp_witness_hypTime`

**Sources**: [Chavel 1984](https://doi.org/10.1016/s0079-8169(08)x6051-9), *Eigenvalues in Riemannian Geometry*; [Helgason 1992](https://doi.org/10.1016/0022-1236(92)90108-u), *Huygens' principle for wave equations on symmetric spaces*; [Tataru 2000](https://doi.org/10.1090/s0002-9947-00-02750-1), *Strichartz estimates in the hyperbolic space and global existence for the semilinear wave equation*; [Jean 1997](https://doi.org/10.1080/03605309708821277), *A semilinear wave equation on hyperbolic spaces*; [Shatah & Struwe 2000](https://doi.org/10.1090/cln/002), *Geometric Wave Equations*


### Kirchhoff Representation, Uniqueness, and Light-Cone Domain of Dependence in 3D

`PaperLib.Analysis.Wave.KirchhoffUniqueness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Wave/KirchhoffUniqueness.lean) · 10 public theorems · 0 definitions · 711 lines

For a three-dimensional real inner product space `E` (`Module.finrank ℝ E = 3`) and a real Banach space `F`, every classical `C^2` solution `u : ℝ × E → F` of the homogeneous wave equation `∂_t² u - Δ_x u = 0` reduces via spherical means `M(τ, r) = r • M_{u(t₀ + τ, ·)}(r, x)` and the three-dimensional Darboux identity (`PaperLib.Analysis.Wave.SphericalMean`) to an odd `C^2` solution of the one-dimensional wave equation `∂_τ² M = ∂_r² M`.

**Main declarations**

- `HyperbolicWave.eq_dalembert_of_waveEq_1d`
- `HyperbolicWave.deriv_zero_eq_of_odd_waveEq_1d`
- `HyperbolicWave.eq_kirchhoffWaveOp_of_waveEq`
- `HyperbolicWave.eq_zero_of_waveEq_of_init_eq_zero`
- `HyperbolicWave.eq_of_waveEq_of_init_eq`
- `HyperbolicWave.eq_zero_in_lightCone_of_waveEq`
- `HyperbolicWave.eq_zero_outside_lightCone_of_waveEq`
- `HyperbolicWave.hasCompactSupport_slice_of_waveEq`
- `HyperbolicWave.kirchhoffUniqueness_quadratic_witness`
- `HyperbolicWave.kirchhoffUniqueness_velocity_sharpness`

**Sources**: [John 1971](https://doi.org/10.1007/978-1-4615-9966-1), *Partial Differential Equations*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Folland 1976](https://doi.org/10.1515/9780691213033), *Introduction to Partial Differential Equations*; [Courant & Hilbert 1954](https://doi.org/10.1002/9783527617234), *Methods of Mathematical Physics*


### Matrix-Metric Null-Cone Wavefront, Early-Time Agreement, and Window Sharpness

`PaperLib.Analysis.Wave.LateralUniqueness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Wave/LateralUniqueness.lean) · 11 public theorems · 4 definitions · 488 lines

This module formalizes the Riemannian null-cone wavefront bundle for smooth positive-definite matrix metrics on `ℝ³`, verifies Euclidean specialization and early-time fundamental-solution agreement for `euclPointSourceDist`, and constructs an explicit Kirchhoff counterexample proving sharpness of Tataru's `2 R` lateral observation window on `Spacetime3 = ℝ³ × ℝ`:

1. **Riemannian Null-Cone Wavefront Bundle (`HyperbolicWave.matrixGeodesic`, `HyperbolicWave.matrixGeodesicInterval`, `HyperbolicWave.matrixNullConeWaveFront`)**: maximal geodesics `γ_{p,ω}(t)` on their maximal existence interval `I_{p,ω}` and punctured forward null bicharacteristic cotangent rays `((γ_{p,ω}(t), t), (r g(γ_{p,ω}(t)) γ̇_{p,ω}(t), -r))` with unit `g(p)`-norm initial velocity `⟪g(p) ω, ω⟫ = 1` and `t ∈ I_{p,ω} ∩ (0, ∞)` for any smooth positive-definite matrix metric `g : ℝ³ → M₃(ℝ)`, together with `g(p) = 1` sphere reduction (`mem_matrixNullConeWaveFront_iff_of_eq_one`) and exact Euclidean specialization (`matrixGeodesicInterval_const_one`, `matrixGeodesic_const_one`, `matrixNullConeWaveFront_const_one`).
2. **Early-Time Exterior Agreement, Euclidean Forward Verification, and Window Sharpness**: `isVanishingOn_acousticWaveOpDist_euclPointSourceDist_sub` proves that whenever `A = 1` and `b = 0` outside `ball 0 R`, `ℒ_{A,b}(euclPointSourceDist p)` agrees with `pointSourceImpulse p` on `{t < ‖p‖ - R}`; `euclPointSourceDist_forward_properties` verifies the forward IVP, causal support, local `L²` regularity, and exact null-cone wavefront set for `(A, b) = (1, 0)`; and `exists_kirchhoff_counterexample_short_window` constructs a smooth nonzero classical wave on `ℝ³ × ℝ` vanishing on `{1 ≤ ‖x‖} × (-1/2, 1/2)` with `w 0 = 1`, showing sharpness of the `2 R` observation window.

**Main declarations**

- `HyperbolicWave.matrixGeodesic`, `HyperbolicWave.matrixGeodesic_def`, `HyperbolicWave.matrixGeodesicInterval`, `HyperbolicWave.matrixGeodesicInterval_def`, `HyperbolicWave.matrixNullConeWaveFront`, `HyperbolicWave.matrixNullConeWaveFront_def`, `HyperbolicWave.mem_matrixNullConeWaveFront_iff`, `HyperbolicWave.mem_matrixNullConeWaveFront_iff_of_eq_one`
- `HyperbolicWave.matrixGeodesicInterval_const_one`, `HyperbolicWave.matrixGeodesic_const_one`, `HyperbolicWave.matrixNullConeWaveFront_const_one`
- `HyperbolicWave.isVanishingOn_acousticWaveOpDist_euclPointSourceDist_sub`, `HyperbolicWave.euclPointSourceDist_forward_properties`, `HyperbolicWave.exists_kirchhoff_counterexample_short_window`

**Sources**: [Hörmander 2009](https://doi.org/10.1007/978-3-642-00136-9), *The Analysis of Linear Partial Differential Operators IV*; [Daniel 1995](https://doi.org/10.1080/03605309508821117), *Unique continuation for solutions to pde's; between hörmander's theorem and holmgren' theorem*; [Hörmander 2007](https://doi.org/10.1007/978-3-540-49938-1), *The Analysis of Linear Partial Differential Operators III*; [Taylor 1996](https://doi.org/10.1007/978-1-4419-7052-7), *Partial Differential Equations II*


### Constant-Speed Wave Operator and Causal Distributional Uniqueness

`PaperLib.Analysis.Wave.LienardWiechert.CausalUniqueness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Wave/LienardWiechert/CausalUniqueness.lean) · 20 public theorems · 9 definitions · 974 lines

Flags: 4 formalization caveats

This module defines the constant-speed wave operators `waveOpTestFunReal`, `waveOpTestFun`, `waveOpDist`, and `waveOpClassical` representing `□_c = c⁻² ∂_t² - Δ_x` on Euclidean spacetime `Spacetime 3 := WithLp 2 (EuclideanSpace ℝ (Fin 3) × ℝ)`, proves formal self-adjointness on real and complex test functions, classical smooth agreement, compatibility at `c = 1` with `acousticWaveOpDist`, and support locality, constructs a smooth compactly supported backward Duhamel–Kirchhoff test-function approximate inverse via three-dimensional spherical means and Darboux's identity, deduces local-in-time and global causal distributional uniqueness for distributions vanishing on `{z | z.snd < 0}`, and exhibits a nonzero constant-function distributional kernel witness showing that past vanishing cannot be omitted.

**Main declarations**

- `LienardWiechert.waveOpTestFunReal`, `LienardWiechert.waveOpTestFun`, `LienardWiechert.waveOpDist`, `LienardWiechert.waveOpClassical`: constant-speed wave operators on real test functions, complex test functions, complex distributions, and classical spacetime functions.
- `LienardWiechert.waveOpTestFunReal_def`, `LienardWiechert.waveOpTestFun_def`, `LienardWiechert.waveOpDist_def`, `LienardWiechert.waveOpClassical_def`, `LienardWiechert.waveOpDist_apply`, `LienardWiechert.complexPairing_waveOpDist`, `LienardWiechert.waveOpDist_one_eq_acousticWaveOpDist`, `LienardWiechert.waveOpTestFunReal_apply_eq_waveOpClassical`, `LienardWiechert.dsupport_waveOpDist_subset`, `LienardWiechert.isVanishingOn_waveOpDist`: formal self-adjointness, operator bridges, and support locality.
- `LienardWiechert.exists_testFunReal_tsupport_subset_sub_waveOpTestFunReal`, `LienardWiechert.exists_testFun_tsupport_subset_sub_waveOpTestFun`: backward Duhamel–Kirchhoff test-function solver on `{z | z.snd < S}` pushing the wave residual into `{z | z.snd < 0}`.
- `LienardWiechert.isVanishingOn_of_waveOpDist_isVanishingOn`, `LienardWiechert.eq_zero_of_waveOpDist_eq_zero`, `LienardWiechert.eq_of_waveOpDist_eq`, `LienardWiechert.isVanishingOn_sub_of_isVanishingOn_waveOpDist_sub`: local-in-time and global causal distributional uniqueness.
- `LienardWiechert.exists_ne_zero_waveOpDist_eq_zero`: sharpness witness under standard Lean axioms `W ≠ 0` with `waveOpDist c W = 0` for all `c : ℝ`.

**Sources**: [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Courant & Hilbert 1954](https://doi.org/10.1002/9783527617234), *Methods of Mathematical Physics*; [John 1971](https://doi.org/10.1007/978-1-4615-9966-1), *Partial Differential Equations*


### Causal Liénard–Wiechert Potentials of Subsonic Moving Point Sources

`PaperLib.Analysis.Wave.LienardWiechert.Potential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Wave/LienardWiechert/Potential.lean) · 42 public theorems · 4 definitions · 1,266 lines

Flags: 2 formalization caveats

This module constructs the velocity-clamped $C^1$ interval extension `tangentExtendIcc`, the causal moving point-source impulse `movingPointSourceImpulse` representing $\lambda H(t)\delta(x - b(t))$ on `Spacetime 3`, and the causal Liénard–Wiechert scalar field `lienardWiechertFun` and distribution `lienardWiechertDist` radiated by a subsonic point source at wave speed $c > 0$. We establish retarded-to-instantaneous distance comparability, local $L^1$ and $L^2$ integrability, continuity of $t \mapsto \phi_{c,\lambda,b}(\cdot, t)$ into $L^2(K)$ on compact $K \subseteq \mathbb{R}^3$, classical $C^1$ regularity off the wavefront and worldline contrasted with the spherical wavefront jump at $t = \|x - b(0)\| / c$, and $\square_c \Phi_{c,\lambda,b} = \lambda H(t)\delta(x - b(t))$ with global and local-in-time causal uniqueness.

**Main declarations**

- `LienardWiechert.tangentExtendIcc`, `LienardWiechert.eqOn_tangentExtendIcc`, `LienardWiechert.hasDerivAt_tangentExtendIcc_of_mem_Icc`, `LienardWiechert.contDiff_one_tangentExtendIcc`, `LienardWiechert.norm_deriv_tangentExtendIcc_le`, `LienardWiechert.lipschitzWith_tangentExtendIcc`, `LienardWiechert.dopplerFactor_tangentExtendIcc_eq_within`, `LienardWiechert.retardedTime_tangentExtendIcc_eq_clampIcc`.
- `LienardWiechert.movingPointSourceImpulse`, `LienardWiechert.lienardWiechertFun`, `LienardWiechert.lienardWiechertFun_const_one`, `LienardWiechert.lienardWiechertDist`.
- `LienardWiechert.norm_sub_retardedTime_ge`, `LienardWiechert.norm_sub_retardedTime_le`, `LienardWiechert.abs_lienardWiechertFun_le`, `LienardWiechert.locallyIntegrable_lienardWiechertFun`, `LienardWiechert.memLp_two_lienardWiechertFun_of_isCompact`, `LienardWiechert.continuous_timeSlice_memLp_two`, `LienardWiechert.isVanishingOn_lienardWiechertDist_lt_zero`, `LienardWiechert.contDiffOn_lienardWiechertFun`, `LienardWiechert.contDiffOn_lienardWiechertFun_tangentExtendIcc`, `LienardWiechert.not_continuousAt_lienardWiechertFun_wavefront`.
- `LienardWiechert.waveOpDist_lienardWiechertDist`, `LienardWiechert.eq_lienardWiechertDist_of_waveOpDist_eq`, `LienardWiechert.existsUnique_waveOpDist_eq_movingPointSourceImpulse`, `LienardWiechert.isVanishingOn_sub_lienardWiechertDist_of_waveOpDist`.

**Sources**: [Whitham 1999](https://doi.org/10.1002/9781118032954), *Linear and Nonlinear Waves*; [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Courant & Hilbert 1954](https://doi.org/10.1002/9783527617234), *Methods of Mathematical Physics*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*


### Retarded Time, Subsonic Contraction, and Regularity off the Worldline

`PaperLib.Analysis.Wave.LienardWiechert.RetardedTime` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Wave/LienardWiechert/RetardedTime.lean) · 78 public theorems · 9 definitions · 1,007 lines

Flags: 6 formalization caveats

For wave speed $c > 0$, trajectory $b : \mathbb{R} \to E$, observation point $x \in E$, and time $t \in \mathbb{R}$, the *retarded time* $r = t_{\mathrm{ret}}(x, t)$ solves $r + \|x - b(r)\| / c = t$, equivalently $r = t - \|x - b(r)\| / c$. When $b$ is $K$-Lipschitz with $K < c$, the fixed-point map $s \mapsto t - \|x - b(s)\| / c$ contracts on $\mathbb{R}$ with factor $K / c < 1$, giving unique retarded times, global order homeomorphism invertibility with $s \mapsto s + \|x - b(s)\| / c$, global space-time Lipschitz and perturbation bounds, and $C^1$ regularity off the worldline $x = b(t_{\mathrm{ret}}(x, t))$ governed by the Doppler factor $\kappa(x, r) = 1 - \langle b'(r), x - b(r) \rangle / (c \|x - b(r)\|)$. We also provide interval clamping `LienardWiechert.clampIcc` for compact-interval $C^1$ curves and a supersonic non-uniqueness witness when $K > c$.

**Main declarations**

- `LienardWiechert.arrivalTimeMap`, `LienardWiechert.retardedFixedPointMap`, `LienardWiechert.retardedTime`: arrival time, retarded fixed-point operator, and proof-argument-free retarded time.
- `LienardWiechert.contractingWith_retardedFixedPointMap`, `LienardWiechert.existsUnique_retardedFixedPoint`, `LienardWiechert.retardedTime_eq_self_iff`, `LienardWiechert.eq_worldline_retardedTime_iff`, `LienardWiechert.arrivalTimeMap_sub_bounds`, `LienardWiechert.retardedTimeHomeomorph`: Banach contraction, worldline coincidence, two-sided arrival bounds, uniqueness, and homeomorphism `ℝ ≃ₜ ℝ`.
- `LienardWiechert.abs_retardedTime_sub_le`, `LienardWiechert.abs_retardedTime_sub_le_time`, `LienardWiechert.abs_retardedTime_sub_le_space`, `LienardWiechert.continuous_retardedTime_uncurry`, `LienardWiechert.setOf_ne_worldline_eq`, `LienardWiechert.abs_retardedTime_sub_le_of_eq_sub_norm_div`, `LienardWiechert.abs_retardedTime_sub_retardedTime_le`: global Lipschitz regularity, joint continuity, worldline complement identity, and general trajectory-perturbation bounds.
- `LienardWiechert.dopplerFactor`, `LienardWiechert.dopplerFactorWithin`, `LienardWiechert.hasDerivAt_arrivalTimeMap`, `LienardWiechert.hasDerivAt_retardedTime`, `LienardWiechert.hasFDerivAt_retardedTime_uncurry`, `LienardWiechert.contDiffOn_retardedTime_uncurry`: Doppler bounds and $C^1$ calculus off the worldline.
- `LienardWiechert.clampIcc`, `LienardWiechert.lipschitzWith_clampIcc`, `LienardWiechert.retardedTime_clampIcc_mem_Icc_iff`, `LienardWiechert.retardedTime_clampIcc_mem_Icc`, `LienardWiechert.contDiffOn_retardedTime_clampIcc`, `LienardWiechert.contDiffOn_dopplerFactorWithin`: closed-interval clamping and $C^1$ retarded-time calculus on compact emission intervals.
- `LienardWiechert.exists_ne_fixedPoint_of_supersonic`: supersonic non-uniqueness sharpness witness.

**Sources**: [Whitham 1999](https://doi.org/10.1002/9781118032954), *Linear and Nonlinear Waves*; [Courant & Hilbert 1954](https://doi.org/10.1002/9783527617234), *Methods of Mathematical Physics*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Taylor 2010](https://doi.org/10.1007/978-1-4419-7055-8), *Partial Differential Equations I*


### Converse Duhamel Representation, Backward Light-Cone Uniqueness, and 1D Huygens Wake

`PaperLib.Analysis.Wave.LightCone1D` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Wave/LightCone1D.lean) · 7 public theorems · 0 definitions · 642 lines

This module continues `PaperLib.Analysis.Wave.Duhamel1D` by establishing the converse representation theory, backward light-cone unique continuation, and one-dimensional Huygens wake phenomena for the 1D wave operator `∂_t² - ∂_x²`:

1. **Converse Duhamel representation** (`PDE.eq_dAlembert_add_waveDuhamel1D_of_contDiffOn`): every `C²` function `u` on `[0, T) × ℝ` (`0 < T`) satisfies `u t x = dAlembert (u 0) v₀ t x + waveDuhamel1D box t x`, where `v₀ y = ∂_t u(0, y)` within `[0, T)` and `box s y = ∂_t² u(s, y) - ∂_x² u(s, y)`.
2. **Backward light-cone unique continuation** (`PDE.eq_zero_on_lightCone_of_norm_waveOp_le`): if `u ∈ C²([0, T) × ℝ; E)` vanishes with its initial velocity on `[x₀ - t₀, x₀ + t₀]` and satisfies `‖□u s y‖ ≤ K * ‖u s y‖` throughout the backward light-cone `Δ(t₀, x₀)`, then `u s y = 0` throughout `Δ(t₀, x₀)` via factorial Volterra iteration `B * (K * t₀ * s) ^ n / n!`.
3. **Exterior support vanishing, interior wake plateau, conditional Huygens principle, and tent-velocity persistent wake** (`PDE.dAlembert_eq_zero_of_lt_abs`, `PDE.dAlembert_eq_half_integral_of_le_sub_abs`, `PDE.dAlembert_eq_zero_of_integral_eq_zero`, `PDE.dAlembert_eq_zero_outside_characteristics`, `PDE.dAlembert_tent_eq_half_of_le_sub_abs`).

**Main declarations**

- `PDE.eq_dAlembert_add_waveDuhamel1D_of_contDiffOn`
- `PDE.eq_zero_on_lightCone_of_norm_waveOp_le`
- `PDE.dAlembert_eq_zero_of_lt_abs`
- `PDE.dAlembert_eq_half_integral_of_le_sub_abs`
- `PDE.dAlembert_eq_zero_of_integral_eq_zero`
- `PDE.dAlembert_eq_zero_outside_characteristics`
- `PDE.dAlembert_tent_eq_half_of_le_sub_abs`

**Sources**: [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [John 1971](https://doi.org/10.1007/978-1-4615-9966-1), *Partial Differential Equations*; [Whitham 1999](https://doi.org/10.1002/9781118032954), *Linear and Nonlinear Waves*; [Courant & Hilbert 1954](https://doi.org/10.1002/9783527617234), *Methods of Mathematical Physics*


### Linearized Variable-Coefficient Wave Operators and Compact Coefficient Bounds

`PaperLib.Analysis.Wave.LinearForwardMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Wave/LinearForwardMap.lean) · 57 public theorems · 6 definitions · 1,203 lines

Flags: 1 formalization caveat

This module develops the whole-space linear variable-coefficient wave Cauchy problem `□u + V u = F` on `(0, T) × ℝ³` with vanishing past data `u ≡ 0` for `t ≤ 0`, its superposition and Duhamel/potential-perturbation algebra relative to `IsCubicWaveSolution`, the linear forward selector and active-observation source-to-solution operator, compact spacetime cylinder inclusions and uniform `C^k` / non-vanishing bounds on compact subsets of Minkowski spacetime, and explicit standard Lean axioms manufactured solutions and initial-velocity sharpness counterexamples:

1. **Linear Variable-Coefficient Wave Solutions & Duhamel Perturbation Algebra (`IsLinearWaveSolution`, `IsCubicWaveSolution.isLinearWaveSolution_duhamel_defect`, `IsLinearWaveSolution.sub_free_eq_rem`)**: characterizes `IsLinearWaveSolution V hs F u` as the `h = 0` specialization of `IsCubicWaveSolution V 0 hs F u`, proves vector-space closure (`add`, `neg`, `sub`, `smul`, `sub_of_same_source`), past vanishing on `{t ≤ 0}`, the Duhamel defect PDE identity showing that `u - (u_lin - u_nl)` solves the homogeneous linear equation `(□ + V) w = 0` whenever `u` solves `□u + V u + h u^3 = F`, `(□ + V) u_lin = F`, and `(□ + V) u_nl = h u^3`, and the potential perturbation remainder identity `(□ + V)(u - u_fre) = (F - F_fre) - V u_fre` against a free wave `□u_fre = F_fre`.
2. **Uniqueness, Linear Forward Selector, Observation Map & Exterior Support Vanishing (`HasUniqueLinearWaveSolution`, `linearWaveSolution`, `linearSourceToSolutionMap`, `obsSourceSubmodule_continuousRep_eq_zero`)**: reduces inhomogeneous uniqueness to homogeneous uniqueness `(□ + V) w = 0 ⇒ w = 0`, defines `linearWaveSolution` and the observation-restricted operator `linearSourceToSolutionMap`, proves their linearity under homogeneous uniqueness, and establishes pointwise vanishing `u.1.continuousRep hs p = 0` outside `closedBall 0 R` (`R < ‖p.fst‖`) for active sources `u : obsSourceSubmodule R s T`.
3. **Compact Spacetime Cylinders & `C^k` / Admissibility Bounds (`spacetimeCylinderCompact`, `HasCompactCkBound`, `exists_hasCompactCkBound_of_contDiff`, `exists_pos_lower_bound_of_isAdmissibleCubicWavePair`)**: proves compactness of `[0, T] × closedBall 0 R` in `Spacetime3`, shows that `closure (causalDiamond T ρ) ⊆ spacetimeCylinderCompact T (ρ + T)`, establishes finite positive uniform `C^k` bounds on compact sets for smooth functions, and proves uniform positive lower bounds `c_h ≤ |h p|` on compact sets for admissible cubic wave pairs.
4. **Manufactured Constant-Potential Base Case & Initial-Velocity Sharpness Counterexample (`exists_nonzero_linearWaveSolution_constPotential`, `exists_nonzero_zeroInitialPos_homogeneous_wave`)**: constructs for every `ρ > 0`, `T > 0`, `s ≥ 2`, and `V₀ : ℝ` a nonzero active source `F ∈ obsSourceSubmodule ρ s T` and nonzero wave `u` solving `(□ + V₀) u = F`, and constructs a smooth potential `V ∈ C^∞(ℝ^{1+3})` and nonzero standing Gaussian wave `u(t, x) = sin(t) e^{-‖x‖²}` solving `(□ + V) u = 0` with `u(0) = 0` and `∂_t u(0) ≠ 0`, proving sharpness of the initial velocity hypothesis in homogeneous wave uniqueness.

**Main declarations**

- `TauCeti.IsLinearWaveSolution`
- `TauCeti.isLinearWaveSolution_iff_isCubicWaveSolution_zero`
- `TauCeti.IsCubicWaveSolution.isLinearWaveSolution_duhamel_defect`
- `TauCeti.IsLinearWaveSolution.sub_free_eq_rem`
- `TauCeti.HasUniqueLinearWaveSolution`
- `TauCeti.IsLinearWaveSolution.eq_of_unique_homogeneous`
- `TauCeti.linearWaveSolution`
- `TauCeti.linearSourceToSolutionMap`
- `TauCeti.obsSourceSubmodule_continuousRep_eq_zero`
- `TauCeti.spacetimeCylinderCompact`
- `TauCeti.isCompact_spacetimeCylinderCompact`
- `TauCeti.closure_causalDiamond_subset_spacetimeCylinderCompact`
- `TauCeti.HasCompactCkBound`
- `TauCeti.exists_hasCompactCkBound_of_contDiff`
- `TauCeti.exists_pos_lower_bound_of_isAdmissibleCubicWavePair`
- `TauCeti.exists_nonzero_linearWaveSolution_constPotential`
- `TauCeti.exists_nonzero_zeroInitialPos_homogeneous_wave`

**Sources**: [Taylor 1996](https://doi.org/10.1007/978-1-4419-7052-7), *Partial Differential Equations II*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Taylor 2010](https://doi.org/10.1007/978-1-4419-7055-8), *Partial Differential Equations I*; [Hörmander 2007](https://doi.org/10.1007/978-3-540-49938-1), *The Analysis of Linear Partial Differential Operators III*


### Linear Variable-Coefficient Wave Cauchy Problem via Volterra Picard Iteration

`PaperLib.Analysis.Wave.LinearWaveCauchy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Wave/LinearWaveCauchy.lean) · 4 public theorems · 9 definitions · 951 lines

This module solves the whole-space inhomogeneous variable-coefficient wave Cauchy problem `(□ + V) u = F`, `u(0) = ∂_t u(0) = 0` on `(0, T) × ℝ³` under standard Lean axioms for every `0 < T`, `2 ≤ s`, smooth potential `V ∈ C^∞(ℝ^{1+3})` bounded in `C^s` on `spacetimeCylinderCompact T (R + T)`, and active source `F : TauCeti.obsSourceSubmodule R s T`:

1. **Causal Cone Submodule (`HyperbolicWave.causalConeSubmodule`)**: packages the closed Banach subspace of `TauCeti.obsSourceSubmodule (R + T) s T` consisting of fields vanishing continuously outside the speed-`1` forward light cone `‖x‖ ≤ R + t` on `[0, T]`.
2. **Weighted Bielecki Norm Contraction & Picard Existence (`HyperbolicWave.exists_isLinearWaveSolution_norm_le`)**: recovers `u = freeWaveDuhamel s T F - freeWaveDuhamel s T (V · u)` via Picard iteration in the weighted norm `∑_{k = 0}^s μ^k sup_{t ∈ [0, T]} e^{-λ t} ‖∂_t^k u(t)‖_{H^{s-k}(ℝ³)}`, with moving-ball causal cone invariance and an explicit linear energy constant `C_lin(T, M_V, s) > 0`.

**Main declarations**

- `HyperbolicWave.causalConeSubmodule`
- `HyperbolicWave.mem_causalConeSubmodule_iff`
- `HyperbolicWave.isClosed_causalConeSubmodule`
- `HyperbolicWave.completeSpace_causalConeSubmodule`
- `HyperbolicWave.exists_isLinearWaveSolution_norm_le`

**Sources**: [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Taylor 1996](https://doi.org/10.1007/978-1-4419-7052-7), *Partial Differential Equations II*; [Taylor 2010](https://doi.org/10.1007/978-1-4419-7055-8), *Partial Differential Equations I*; [Shatah & Struwe 2000](https://doi.org/10.1090/cln/002), *Geometric Wave Equations*


### Lorentzian Wave Energy-Momentum Formalism and Forward Timelike Symbols

`PaperLib.Analysis.Wave.LorentzianEnergyMomentum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Wave/LorentzianEnergyMomentum.lean) · 74 public theorems · 16 definitions · 1,255 lines

Flags: 2 formalization caveats

This module develops the dimension-polymorphic `(1 + n)`-dimensional Lorentzian wave energy-momentum tensor, divergence-form multiplier identity, forward time-like symbol positivity equivalence, and Tataru's nonlinear null condition on `Fin (n + 1) → ℝ`:

1. **Minkowski and Symmetric Dual Lorentzian Metrics**: canonical dual Minkowski metric `TauCeti.minkowskiDual`, principal symbol `TauCeti.principalSymbol`, and cotangent Poisson bracket `TauCeti.symbolPoissonBracket`.
2. **Divergence-Form Wave Operator and Energy-Momentum Tensor**: divergence and non-divergence second-order operators (`TauCeti.divWaveOp`, `TauCeti.nonDivWaveOp`), stress-energy tensor `TauCeti.energyMomentumTensor`, contracted energy density `TauCeti.contractedEnergyDensity`, symbol-level energy density `TauCeti.energyDensitySymbol`, flux symbol `TauCeti.energyFluxSymbol`, and pointwise multiplier identity `TauCeti.two_mul_divWaveOp_mul_dirDeriv_eq`.
3. **Forward Time-Like Symbols and Root Decomposition**: quadratic symbol `TauCeti.quadSymbol`, discriminant `TauCeti.quadDiscriminant`, characteristic sheet roots `TauCeti.charRootNeg` and `TauCeti.charRootPos`, predicate `TauCeti.IsForwardTimelikeSymbol`, root decomposition `TauCeti.quadEnergyDensitySymbol_eq_root_decomp`, and positivity equivalence `TauCeti.energyDensitySymbol_pos_iff_isForwardTimelikeSymbol`.
4. **Tataru's Nonlinear Null Condition and Witnesses**: `TauCeti.HasNonlinearNullCondition`, Minkowski time-like positivity witnesses, spatial and space-like counterexamples, and constant vs perturbed null-condition witnesses.

**Main declarations**

- `TauCeti.minkowskiDual`, `TauCeti.principalSymbol`, `TauCeti.symbolPoissonBracket`.
- `TauCeti.divWaveOp`, `TauCeti.nonDivWaveOp`, `TauCeti.divWaveOp_eq_nonDivWaveOp`, `TauCeti.energyMomentumTensor`, `TauCeti.contractedEnergyDensity`, `TauCeti.energyDensitySymbol`, `TauCeti.contractedEnergyDensity_eq_energyDensitySymbol`, `TauCeti.energyFluxSymbol`, `TauCeti.two_mul_divWaveOp_mul_dirDeriv_eq`, `TauCeti.div_energyCurrent_eq`.
- `TauCeti.quadSymbol`, `TauCeti.quadDiscriminant`, `TauCeti.charRootNeg`, `TauCeti.charRootPos`, `TauCeti.IsForwardTimelikeSymbol`, `TauCeti.quadEnergyDensitySymbol`, `TauCeti.quadEnergyDensitySymbol_eq_root_decomp`, `TauCeti.quadEnergyDensitySymbol_pos_iff_isForwardTimelikeSymbol`, `TauCeti.energyDensitySymbol_pos_iff_isForwardTimelikeSymbol`.
- `TauCeti.HasNonlinearNullCondition`, `TauCeti.hasNonlinearNullCondition_iff_fderiv`.
- `TauCeti.isForwardTimelikeSymbol_minkowskiDual_time`, `TauCeti.energyDensitySymbol_minkowskiDual_time`, `TauCeti.not_isForwardTimelikeSymbol_zero`, `TauCeti.not_isForwardTimelikeSymbol_spacelike`, `TauCeti.hasNonlinearNullCondition_const`, `TauCeti.not_hasNonlinearNullCondition_perturb`.

**Sources**: [Shatah & Struwe 2000](https://doi.org/10.1090/cln/002), *Geometric Wave Equations*; [Taylor 2010](https://doi.org/10.1007/978-1-4419-7049-7), *Partial Differential Equations III*; [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Lee 2018](https://doi.org/10.1007/978-3-319-91755-9), *Introduction to Riemannian Manifolds*


### Smooth Moving Backward-Cone Cutoff and Eikonal Boundary-Flux Identity

`PaperLib.Analysis.Wave.MovingConeCutoff` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Wave/MovingConeCutoff.lean) · 18 public theorems · 4 definitions · 395 lines

Flags: 2 formalization caveats

This module constructs the radially symmetric smooth moving-cone cutoff $$\chi(t, x) := \psi\!\left(\frac{R_0 - t - \|x - x_0\|}{\delta}\right)$$ built from `Real.smoothTransition` on an inner product space `E`, establishes its uniform-norm Fréchet time differentiability in `E →ᵇ ℝ`, spatial `C^∞` regularity when `δ < R₀ - t`, and the exact pointwise eikonal balance `‖∇_x χ(t, x)‖ = -∂_t χ(t, x)`:

1. **Pointwise Bounds, Monotonicity & Compact Support**: `movingConeCutoff`, `movingConeCutoffTimeDeriv`, `movingConeCutoff_nonneg`, `movingConeCutoff_le_one`, `movingConeCutoffTimeDeriv_nonpos`, `movingConeCutoff_eq_one_of_le`, `movingConeCutoff_eq_zero_of_le`, `movingConeCutoff_antitone_time`, `hasCompactSupport_movingConeCutoff`, `hasCompactSupport_movingConeCutoffTimeDeriv`.
2. **Bounded Continuous Packaging & Sup-Norm Time Derivative**: `movingConeCutoffBcf`, `movingConeCutoffTimeDerivBcf`, `hasDerivAt_movingConeCutoffBcf`.
3. **Spatial Smoothness & Eikonal Flux Balance**: `contDiff_movingConeCutoff`, `norm_gradient_movingConeCutoff_eq`.

**Main declarations**

- `HyperbolicWave.movingConeCutoff`
- `HyperbolicWave.movingConeCutoffTimeDeriv`
- `HyperbolicWave.movingConeCutoffBcf`
- `HyperbolicWave.movingConeCutoffTimeDerivBcf`
- `HyperbolicWave.hasDerivAt_movingConeCutoffBcf`
- `HyperbolicWave.contDiff_movingConeCutoff`
- `HyperbolicWave.norm_gradient_movingConeCutoff_eq`

**Sources**: [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Shatah & Struwe 2000](https://doi.org/10.1090/cln/002), *Geometric Wave Equations*; [John 1971](https://doi.org/10.1007/978-1-4615-9966-1), *Partial Differential Equations*; [Taylor 2010](https://doi.org/10.1007/978-1-4419-7049-7), *Partial Differential Equations III*


### Wavefront Set of the Euclidean Point-Source Wave Distribution

`PaperLib.Analysis.Wave.NullCone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Wave/NullCone.lean) · 5 public theorems · 1 definitions · 1,008 lines

This module defines the punctured forward Euclidean null-cone cotangent bundle `euclNullConeWaveFront p` over `Spacetime 3` and proves the exact microlocal wavefront formula `(euclPointSourceDist p).waveFrontSet = euclNullConeWaveFront p ∪ sourceAxisWaveFront p` by combining constant-coefficient principal-symbol propagation, interior smoothness, time-derivative vanishing inside the forward cone, nonstationary-phase decay along non-conormal directions on the cone mantle, and jump singularity propagation along null rays.

**Main declarations**

- `TauCeti.euclNullConeWaveFront`, `TauCeti.mem_euclNullConeWaveFront_iff`, `TauCeti.exists_mem_euclNullConeWaveFront`, `TauCeti.exists_notMem_euclNullConeWaveFront`: punctured forward Euclidean null-cone cotangent bundle and non-vacuity / non-tautology witnesses.
- `TauCeti.waveFrontSet_euclPointSourceDist`: exact wavefront set `WF(euclPointSourceDist p) = euclNullConeWaveFront p ∪ sourceAxisWaveFront p`.

**Sources**: [Hörmander 2009](https://doi.org/10.1007/978-3-642-00136-9), *The Analysis of Linear Partial Differential Operators IV*; [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Sogge 2017](https://doi.org/10.1017/9781316341186), *Fourier Integrals in Classical Analysis*; [Taylor 2010](https://doi.org/10.1007/978-1-4419-7055-8), *Partial Differential Equations I*


### Agemi's Spherical Mean Lower Bound and Characteristic Coordinates

`PaperLib.Analysis.Wave.Planar.Agemi` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Wave/Planar/Agemi.lean) · 11 public theorems · 2 definitions · 1,463 lines

In two spatial dimensions `EuclideanSpace ℝ (Fin 2)`, taking the origin-centered spherical mean `TauCeti.sphericalMean` of the planar wave Duhamel operator `PlanarWave.waveDuhamel2D v · t` over a circle of radius `r` yields a radial-time lower bound over the characteristic triangle `PlanarWave.agemiCharDomain k r t`:

**Main declarations**

- `PlanarWave.agemiCharDomain`, `PlanarWave.agemiCharDomain_def`, `PlanarWave.mem_agemiCharDomain`, `PlanarWave.measurableSet_agemiCharDomain`, `PlanarWave.agemiCharDomain_subset_prod_Icc`, `PlanarWave.isBounded_agemiCharDomain`: definition, measurability, and boundedness of the characteristic triangle `T_{r,t}(k)`.
- `PlanarWave.sphericalMean_sq_le`: Cauchy--Schwarz inequality `(M_u(r, x)) ^ 2 ≤ M_{u ^ 2}(r, x)` for continuous functions on any nontrivial finite-dimensional real inner product space.
- `PlanarWave.setIntegral_agemiCharDomain`, `PlanarWave.setIntegral_agemiCharDomain_of_continuous`: characteristic null-coordinate integral formula over `agemiCharDomain k r t`.
- `PlanarWave.sphericalMean_waveDuhamel2D_ge`: Agemi's spherical mean lower bound for `waveDuhamel2D` with nonnegative continuous sources on `ℝ² × [0, t]`.

**Sources**: [Sogge 2017](https://doi.org/10.1017/9781316341186), *Fourier Integrals in Classical Analysis*; [Katayama 1993](https://doi.org/10.2977/prims/1195166427), *Global Existence for Systems of Nonlinear Wave Equations in Two Space Dimensions*; [Katayama 1995](https://doi.org/10.2977/prims/1195163919), *Global Existence for Systems of Nonlinear Wave Equations in Two Space Dimensions, II*; [Lindblad 1990](https://doi.org/10.1002/cpa.3160430403), *On the lifespan of solutions of nonlinear wave equations with small initial data*


### Planar Wave Duhamel Operator, Inhomogeneous PDE, and Light-Cone Uniqueness

`PaperLib.Analysis.Wave.Planar.Duhamel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Wave/Planar/Duhamel.lean) · 18 public theorems · 1 definitions · 1,480 lines

In two spatial dimensions `EuclideanSpace ℝ (Fin 2)`, the inhomogeneous Cauchy problem `∂ₜ² u - Δₓ u = v` with vanishing initial data at `t = 0` is solved by the planar Duhamel operator

**Main declarations**

- `PlanarWave.waveDuhamel2D`, `PlanarWave.waveDuhamel2D_def`, `PlanarWave.waveDuhamel2D_zero_time`, `PlanarWave.waveDuhamel2D_zero`, `PlanarWave.waveDuhamel2D_neg`, `PlanarWave.waveDuhamel2D_smul`, `PlanarWave.waveDuhamel2D_add`, `PlanarWave.waveDuhamel2D_sub`, `PlanarWave.waveDuhamel2D_eq_integral_wavePoisson2D`, `PlanarWave.waveDuhamel2D_nonneg`, `PlanarWave.waveDuhamel2D_mono`, `PlanarWave.waveDuhamel2D_eq_closedBall`
- `PlanarWave.contDiffOn_waveDuhamel2D`, `PlanarWave.derivWithin_waveDuhamel2D_zero`, `PlanarWave.waveDuhamel2D_waveEq`
- `PlanarWave.eq_zero_of_abs_waveOp_le`, `PlanarWave.eq_wavePoisson2D_add_waveDuhamel2D`, `PlanarWave.eq_zero_of_waveOp_eq_sq_of_lt`
- `PlanarWave.waveDuhamel2D_witness_const_one`

**Sources**: [John 1971](https://doi.org/10.1007/978-1-4615-9966-1), *Partial Differential Equations*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Lindblad 1990](https://doi.org/10.1002/cpa.3160430403), *On the lifespan of solutions of nonlinear wave equations with small initial data*; [Courant & Hilbert 1954](https://doi.org/10.1002/9783527617234), *Methods of Mathematical Physics*


### Hörmander–Lindblad–IKTW Pointwise Decay Estimate for Planar Linear Waves

`PaperLib.Analysis.Wave.Planar.LinearEstimate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Wave/Planar/LinearEstimate.lean) · 4 public theorems · 0 definitions · 1,152 lines

In two spatial dimensions `EuclideanSpace ℝ (Fin 2)`, solutions `wavePoisson2D f g t x` to the homogeneous linear wave equation `∂ₜ² u - Δₓ u = 0` with compactly supported `C¹ × C⁰` Cauchy data `(f, g)` supported inside `closedBall 0 k` (`k ≥ 1`) satisfy the sharp forward-light-cone asymptotic

**Main declarations**

- `PlanarWave.abs_wavePoisson2D_sub_le_of_support_subset`: Hörmander–Lindblad–IKTW linear wave decay estimate with explicit constant `D₁ = (2π)⁻¹`.
- `PlanarWave.exists_abs_wavePoisson2D_sub_le_of_support_subset`: existential-constant (`∃ D₁ > 0, ∃ D₂ > 0, ...`) form of the linear wave decay estimate.
- `PlanarWave.abs_wavePoisson2D_sub_le_of_contDiffBump`, `PlanarWave.exists_wavePoisson2D_linearEstimate_witness`: concrete non-vacuity witnesses built from compactly supported `ContDiffBump` Cauchy data with `∫ g > 0`.

**Sources**: [Sogge 2017](https://doi.org/10.1017/9781316341186), *Fourier Integrals in Classical Analysis*; [Lindblad 1990](https://doi.org/10.1002/cpa.3160430403), *On the lifespan of solutions of nonlinear wave equations with small initial data*; [Ginibre & Velo 1995](https://doi.org/10.1006/jfan.1995.1119), *Generalized Strichartz Inequalities for the Wave Equation*; [Shatah & Struwe 2000](https://doi.org/10.1090/cln/002), *Geometric Wave Equations*


### Planar Poisson Wave Operator, Method of Descent, and Classical Cauchy Problem

`PaperLib.Analysis.Wave.Planar.Poisson` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Wave/Planar/Poisson.lean) · 27 public theorems · 3 definitions · 985 lines

In two spatial dimensions `EuclideanSpace ℝ (Fin 2)`, the Cauchy problem for the linear wave equation `∂ₜ² u - Δₓ u = 0` with initial position `f` and initial velocity `g` is solved by Poisson's explicit formula

**Main declarations**

- `PlanarWave.integrableOn_ball_inv_sqrt_one_sub_norm_sq`, `PlanarWave.integral_ball_inv_sqrt_one_sub_norm_sq`, `PlanarWave.integrableOn_ball_inv_sqrt_smul_of_continuousOn`
- `PlanarWave.wavePoisson2D`, `PlanarWave.wavePoisson2D_def`, `PlanarWave.wavePoisson2D_zero`, `PlanarWave.wavePoisson2D_neg`, `PlanarWave.wavePoisson2D_smul`, `PlanarWave.wavePoisson2D_add`, `PlanarWave.wavePoisson2D_sub`
- `PlanarWave.wavePoisson2D_eq_kirchhoffWaveOp`, `PlanarWave.kirchhoffWaveOp_comp_euclideanDropLast`
- `PlanarWave.contDiff_wavePoisson2D`, `PlanarWave.wavePoisson2D_self`, `PlanarWave.deriv_wavePoisson2D_self`, `PlanarWave.wavePoisson2D_waveEq`, `PlanarWave.wavePoisson2D_zero_waveEq`
- `PlanarWave.integrableOn_closedBall_inv_sqrt_smul`, `PlanarWave.wavePoisson2D_zero_eq_integral_closedBall`, `PlanarWave.wavePoisson2D_eq_zero_of_eqOn_closedBall`, `PlanarWave.wavePoisson2D_eq_zero_of_eqOn_ball`, `PlanarWave.wavePoisson2D_eq_zero_of_support_subset`
- `PlanarWave.wavePoisson2D_const`, `PlanarWave.wavePoisson2D_witness_norm_sq`

**Sources**: [Folland 1976](https://doi.org/10.1515/9780691213033), *Introduction to Partial Differential Equations*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [John 1971](https://doi.org/10.1007/978-1-4615-9966-1), *Partial Differential Equations*; [Courant & Hilbert 1954](https://doi.org/10.1002/9783527617234), *Methods of Mathematical Physics*


### Retarded Euclidean Point-Source Wave Distribution

`PaperLib.Analysis.Wave.PointSource` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Wave/PointSource.lean) · 14 public theorems · 2 definitions · 973 lines

Flags: 1 formalization caveat

This module defines the retarded three-dimensional Euclidean point-source Green's function `euclPointSourceFun p z = 1_{‖z.fst - p‖ ≤ z.snd} ‖z.fst - p‖⁻¹` on `Spacetime 3` and its associated distribution `euclPointSourceDist p`, establishes local `L¹` and `L²` integrability, causal vanishing for `t < 0`, exact forward light-cone support `{z | ‖z.fst - p‖ ≤ z.snd}`, and proves the global distributional fundamental-solution equation `ℒ_{I,0,0}(euclPointSourceDist p) = 4π • pointSourceImpulse p` via three-dimensional spherical means and Darboux's identity.

**Main declarations**

- `TauCeti.euclPointSourceFun`, `TauCeti.locallyIntegrable_euclPointSourceFun`, `TauCeti.memLp_two_euclPointSourceFun_of_isCompact`: retarded point-source Green's function on `Spacetime 3` and its local `L¹` and `L²` integrability.
- `TauCeti.euclPointSourceDist`, `TauCeti.isVanishingOn_euclPointSourceDist_lt_zero`, `TauCeti.dsupport_euclPointSourceDist`, `TauCeti.euclPointSourceDist_ne_zero`: retarded point-source distribution, vanishing on `{t < 0}`, exact solid light-cone support, and nonvanishing witness.
- `TauCeti.acousticWaveOpDist_euclPointSourceDist`: global distributional wave equation `□ U_{p,Eucl} = 4π H(t) δ(x - p)` on `Spacetime 3`.

**Sources**: [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Courant & Hilbert 1954](https://doi.org/10.1002/9783527617234), *Methods of Mathematical Physics*; [Folland 1976](https://doi.org/10.1515/9780691213033), *Introduction to Partial Differential Equations*


### Two-Dimensional Poisson Disk Means and Exact Biquadratic Acoustic Wave Evolution

`PaperLib.Analysis.Wave.PoissonDisk2D` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Wave/PoissonDisk2D.lean) · 54 public theorems · 12 definitions · 1,166 lines

Hadamard's method of descent reduces the three-dimensional Kirchhoff spherical-mean wave formula to the two-dimensional Poisson disk-mean representation by parameterizing the upper unit hemisphere in spherical coordinates `(R sin φ cos θ, R sin φ sin θ, R cos φ)` for `φ ∈ [0, π / 2]`, which desingularizes the radial weight `r / √(R² - r²) dr` into `R sin φ dφ` (see Courant and Hilbert, *Methods of Mathematical Physics*, Vol. II, Ch. VI; John, *Partial Differential Equations*, 4th ed., Ch. 5; Evans, *Partial Differential Equations*, 2nd ed., §2.4).

**Main declarations**

- `AcousticWave.poissonWedgeMean`, `AcousticWave.poissonRightHalfMean`, `AcousticWave.poissonLeftHalfMean`, `AcousticWave.poissonFullDiskMean`
- `AcousticWave.poissonWedgeMean_add`, `AcousticWave.poissonWedgeMean_smul`, `AcousticWave.poissonRightHalfMean_add`, `AcousticWave.poissonRightHalfMean_smul`, `AcousticWave.poissonLeftHalfMean_add`, `AcousticWave.poissonLeftHalfMean_smul`, `AcousticWave.poissonFullDiskMean_add`, `AcousticWave.poissonFullDiskMean_smul`, `AcousticWave.poissonLeftHalfMean_add_poissonRightHalfMean`
- `AcousticWave.poissonWedgeMean_monomial`, `AcousticWave.poissonFullDiskMean_one`, `AcousticWave.poissonRightHalfMean_one`, `AcousticWave.poissonLeftHalfMean_one`, `AcousticWave.poissonFullDiskMean_monomial_fin3`, `AcousticWave.poissonRightHalfMean_monomial_fin3`, `AcousticWave.poissonLeftHalfMean_monomial_fin3`
- `AcousticWave.q2Eval`, `AcousticWave.q2Dx`, `AcousticWave.q2Dy`, `AcousticWave.q2Lap`, `AcousticWave.hasDerivAt_q2Eval_x`, `AcousticWave.hasDerivAt_q2Eval_y`, `AcousticWave.deriv_q2Eval_x`, `AcousticWave.deriv_q2Eval_y`, `AcousticWave.q2Dx_q2Lap`, `AcousticWave.q2Dy_q2Lap`, `AcousticWave.q2Lap_q2Lap_eval`
- `AcousticWave.poissonDiskOp`, `AcousticWave.poissonAcousticPi`, `AcousticWave.poissonAcousticU`, `AcousticWave.poissonAcousticV`
- `AcousticWave.poissonDiskOp_q2Eval`, `AcousticWave.poissonAcousticPi_q2Eval`, `AcousticWave.poissonAcousticU_q2Eval`, `AcousticWave.poissonAcousticV_q2Eval`, `AcousticWave.poissonAcoustic_pde_q2Eval`
- `AcousticWave.poissonDiskOp_const`, `AcousticWave.poissonAcousticPi_const`, `AcousticWave.poissonAcousticU_const`, `AcousticWave.poissonAcousticV_const`, `AcousticWave.poissonAcousticPi_biquadratic_monomial`, `AcousticWave.poissonAcousticPi_biquadratic_origin`, `AcousticWave.poissonAcousticPi_biquadratic_origin_pos`

**Sources**: [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [John 1971](https://doi.org/10.1007/978-1-4615-9966-1), *Partial Differential Equations*; [Folland 1976](https://doi.org/10.1515/9780691213033), *Introduction to Partial Differential Equations*; [Courant & Hilbert 1954](https://doi.org/10.1002/9783527617234), *Methods of Mathematical Physics*


### Progressing Step-Wave Jump Calculus

`PaperLib.Analysis.Wave.ProgressingWave` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Wave/ProgressingWave.lean) · 6 public theorems · 2 definitions · 805 lines

This module develops the distributional jump calculus for progressing Heaviside step waves `stepWaveFun v α` (`(x, t) ↦ 1_{α(x) ≤ t} v(x)`) under the variable-coefficient acoustic wave operator `acousticWaveOpDist`:

- For smooth spatial amplitude `v` and arrival-time phase `α` on an open set `Ω ⊆ ℝ³`, if a distribution `U` agrees with `stepWaveFun v α` against test functions supported in `{(x, t) | x ∈ Ω ∧ t < T}` and solves `ℒ_{A,b} U = 0` distributionally there, then at every `x ∈ Ω` with `α(x) < T` we have the elliptic equations `ℰ_{A,b} v(x) = 0` and `ℰ_{A,b}(α · v)(x) = 0` together with the first-order transport equation `2 ⟨∇_A α(x), ∇_A v(x)⟩ + (ℰ_{A,b} α)(x) v(x) = 0`.

**Main declarations**

- `TauCeti.stepWaveFun`, `TauCeti.stepWaveFun_def`, `TauCeti.stepWaveFun_apply`, `TauCeti.stepWaveFun_of_le`, `TauCeti.stepWaveFun_of_lt`
- `TauCeti.stepWave_elliptic_and_transport_of_isVanishingOn`

**Sources**: [Whitham 1999](https://doi.org/10.1002/9781118032954), *Linear and Nonlinear Waves*; [Courant & Hilbert 1954](https://doi.org/10.1002/9783527617234), *Methods of Mathematical Physics*; [Hörmander 2009](https://doi.org/10.1007/978-3-642-00136-9), *The Analysis of Linear Partial Differential Operators IV*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*


### Punctured Spherical Means, Superharmonic Monotonicity, and Jensen Bounds

`PaperLib.Analysis.Wave.PuncturedSphericalMean` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Wave/PuncturedSphericalMean.lean) · 26 public theorems · 0 definitions · 823 lines

This module extends `PaperLib.Analysis.Wave.SphericalMean` from globally `C^k` functions to functions defined and regular on concentric open annuli `{y : E | a < ‖y - x‖ ∧ ‖y - x‖ < b}` (`0 ≤ a`) and punctured neighborhoods `({x}ᶜ : Set E)` or `ball x R \ {x}`. Using smooth radial cutoffs built from `Real.smoothTransition` on `‖y - x‖ ^ 2`, global `C^k` spherical-mean regularity, radial differentiation, and the Euclidean Darboux equation localize directly to annular and punctured domains.

**Main declarations**

- `InnerProductSpace.sphericalMean_contDiffOn_Ioo`, `InnerProductSpace.sphericalMean_contDiffOn_Ioi`
- `InnerProductSpace.hasDerivAt_sphericalMean_of_contDiffOn_annulus`, `InnerProductSpace.deriv_sphericalMean_of_contDiffOn_annulus`, `InnerProductSpace.hasDerivAt_sphericalMean_of_contDiffOn_compl`, `InnerProductSpace.deriv_sphericalMean_of_contDiffOn_compl`
- `InnerProductSpace.hasDerivAt_pow_mul_deriv_sphericalMean_of_contDiffOn_annulus`, `InnerProductSpace.hasDerivAt_pow_mul_deriv_sphericalMean_of_contDiffOn_compl`, `InnerProductSpace.deriv_deriv_sphericalMean_add_of_contDiffOn_annulus`, `InnerProductSpace.deriv_deriv_sphericalMean_add_of_contDiffOn_compl`
- `InnerProductSpace.tendsto_sphericalMean_zero_of_continuousAt`, `InnerProductSpace.continuousOn_sphericalMean_Icc_of_continuousOn`, `InnerProductSpace.continuous_sphericalMean_of_continuous`
- `InnerProductSpace.antitoneOn_pow_mul_deriv_sphericalMean_of_laplacian_nonpos`, `InnerProductSpace.pow_mul_deriv_sphericalMean_nonpos_of_laplacian_nonpos`, `InnerProductSpace.antitoneOn_sphericalMean_of_laplacian_nonpos`, `InnerProductSpace.sphericalMean_le_of_laplacian_nonpos`, `InnerProductSpace.antitoneOn_pow_mul_deriv_sphericalMean_of_laplacian_nonpos_compl`, `InnerProductSpace.pow_mul_deriv_sphericalMean_nonpos_of_laplacian_nonpos_compl`, `InnerProductSpace.antitoneOn_sphericalMean_of_laplacian_nonpos_compl`, `InnerProductSpace.sphericalMean_le_of_laplacian_nonpos_compl`
- `InnerProductSpace.convexOn_map_sphericalMean_le`, `InnerProductSpace.concaveOn_le_map_sphericalMean`
- `InnerProductSpace.newtonian_punctured_witness_fin3`, `InnerProductSpace.newtonian_ball_witness_fin3`, `InnerProductSpace.norm_sharpness_witness_fin1`

**Sources**: [John 1971](https://doi.org/10.1007/978-1-4615-9966-1), *Partial Differential Equations*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Folland 1976](https://doi.org/10.1515/9780691213033), *Introduction to Partial Differential Equations*; [Ásgeirsson 1937](https://doi.org/10.1007/bf01571637), *Über eine Mittelwertseigenschaft von Lösungen homogener linearer partieller Differentialgleichungen 2. Ordnung mit konstanten Koeffizienten*


### Constant-Slowness Wave Operator and Retarded Spherical Point-Source Wavelets

`PaperLib.Analysis.Wave.RetardedWave` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Wave/RetardedWave.lean) · 36 public theorems · 6 definitions · 1,493 lines

Flags: 1 formalization caveat

This module develops the three-dimensional constant-slowness acoustic wave operator `P_m U = m² ∂_t² U - Δ_x U` on `Spacetime 3 := WithLp 2 (EuclideanSpace ℝ (Fin 3) × ℝ)` and the retarded point-source wavelet solution generated by an arbitrary locally integrable time-dependent source intensity `w ∈ L¹_loc(ℝ)` located at `p ∈ ℝ³`:

**Main declarations**

- `AcousticWave.constantSlownessWaveOpDist`, `AcousticWave.constantSlownessWaveOpClassical`, `AcousticWave.constantSlownessWaveOpDist_one`, `AcousticWave.constantSlownessWaveOpDist_eq_smul_acousticWaveOpDist`, `AcousticWave.dsupport_constantSlownessWaveOpDist_subset`, `AcousticWave.waveFrontSet_constantSlownessWaveOpDist_subset`.
- `AcousticWave.waveletDist`, `AcousticWave.pointSourceWaveletImpulse`, `AcousticWave.pointSourceWaveletImpulse_smul_heaviside`, `AcousticWave.dsupport_pointSourceWaveletImpulse_subset`.
- `AcousticWave.retardedWaveletFun`, `AcousticWave.retardedWaveletFun_eval_receiver`, `AcousticWave.locallyIntegrable_retardedWaveletFun`, `AcousticWave.memLp_two_retardedWaveletFun_of_isCompact`, `AcousticWave.retardedWaveletDist`, `AcousticWave.smul_retardedWaveletDist_one_heaviside`, `AcousticWave.isVanishingOn_retardedWaveletDist_of_vanishing_lt`, `AcousticWave.dsupport_retardedWaveletDist_subset`.
- `AcousticWave.constantSlownessWaveOpDist_retardedWaveletDist`, `AcousticWave.memLp_two_retardedWaveletFun_slice`, `AcousticWave.integral_sq_retardedWaveletFun_slice`, `AcousticWave.eLpNorm_two_retardedWaveletFun_slice`.
- `AcousticWave.bumpWavelet_retardedWaveletDist_spec`, `AcousticWave.retardedWaveletFun_slice_origin_zero`: non-vacuity and degeneracy witnesses.

**Sources**: [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Courant & Hilbert 1954](https://doi.org/10.1002/9783527617234), *Methods of Mathematical Physics*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Whitham 1999](https://doi.org/10.1002/9781118032954), *Linear and Nonlinear Waves*


### Observation-Cylinder Wave Geometry, Active-Source Inclusions, and Duhamel–Born Response

`PaperLib.Analysis.Wave.SemilinearWellPosedness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Wave/SemilinearWellPosedness.lean) · 25 public theorems · 4 definitions · 610 lines

Building on the canonical wave Cauchy layer `PaperLib.Analysis.PDE.Wave.SemilinearCauchy`, this module establishes under standard Lean axioms the observation-cylinder and causal-diamond geometry on `TauCeti.Spacetime3`, isometric active-source submodule inclusions, bounded observation-cylinder linear and symmetric trilinear wave response operators, small-ball cubic local well-posedness for smooth and admissible coefficient pairs, the uniform `O(‖f‖⁵)` Duhamel–Born cubic expansion on `sourceBall ρ s T ϱ`, and the free-wave `L²` energy estimate on inner observation cylinders.

**Main declarations**

- `PaperLib.isCompact_closure_innerObsCylinder`, `PaperLib.closure_innerObsCylinder_eq`, `PaperLib.backwardCausalConeSlab_closure_innerObsCylinder_eq`, `PaperLib.mem_closure_innerCausalDiamond_of_mem_backwardCausalConeSlab`, `PaperLib.zero_mem_backwardCausalConeSlab_notMem_closure_innerCausalDiamond`
- `PaperLib.obsSourceSubmodule_mono`, `PaperLib.obsSourceSubmoduleInclusion`, `PaperLib.obsSourceSubmoduleInclusion_def`, `PaperLib.coe_obsSourceSubmoduleInclusion`, `PaperLib.norm_obsSourceSubmoduleInclusion_apply`, `PaperLib.norm_obsSourceSubmoduleInclusion_le`
- `PaperLib.linearSourceToSolutionOp`, `PaperLib.linearSourceToSolutionOp_apply`, `PaperLib.norm_linearSourceToSolutionOp_le`, `PaperLib.cubicTrilinearResponseFullOp`, `PaperLib.isSymmetric_cubicTrilinearResponseFullOp`, `PaperLib.cubicTrilinearResponseOp`, `PaperLib.isSymmetric_cubicTrilinearResponseOp`, `PaperLib.isLinearWaveSolution_cubicTrilinearResponseFullOp`, `PaperLib.norm_cubicTrilinearResponseOp_le`
- `PaperLib.isWellPosedCubicWaveOnBall_of_contDiff`, `PaperLib.isWellPosedCubicWaveOnBall_of_admissible`, `PaperLib.cubicSourceToSolutionMap_born_expansion_uniform`, `PaperLib.freeWave_l2_innerObsCylinder_le`

**Sources**: [Shatah & Struwe 2000](https://doi.org/10.1090/cln/002), *Geometric Wave Equations*; [Taylor 2010](https://doi.org/10.1007/978-1-4419-7049-7), *Partial Differential Equations III*; [Bahouri, Chemin & Danchin 2011](https://doi.org/10.1007/978-3-642-16830-7), *Fourier Analysis and Nonlinear Partial Differential Equations*; [Ginibre & Velo 1995](https://doi.org/10.1006/jfan.1995.1119), *Generalized Strichartz Inequalities for the Wave Equation*


### Banach Completeness of Bochner–Sobolev Spacetime Spaces

`PaperLib.Analysis.Wave.SpacetimeCompleteness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Wave/SpacetimeCompleteness.lean) · 4 public theorems · 0 definitions · 365 lines

This module proves Banach completeness (`CompleteSpace`) of the Bochner–Sobolev spacetime hierarchy `TauCeti.SpacetimeSobolev Ω s T` and of its active-source closed subspace `TauCeti.obsSourceSubmodule R s T` (as well as arbitrary closed subsets thereof), together with a uniform-slice convergence characterization `HyperbolicWave.tendsto_spacetimeSobolev_iff`:

1. **Uniform Slice Convergence (`HyperbolicWave.tendsto_spacetimeSobolev_iff`)**: convergence in `SpacetimeSobolev Ω s T` along an arbitrary filter `l` is equivalent to uniform convergence on `[0, max 0 T]` of every time-derivative slice `k ≤ s` in `W^{s - k, 2}(Ω)`.
2. **Banach Completeness (`HyperbolicWave.completeSpace_spacetimeSobolev`, `HyperbolicWave.completeSpace_obsSourceSubmodule`, `HyperbolicWave.completeSpace_closedSubset_obsSourceSubmodule`)**: Cauchy sequences in `SpacetimeSobolev Ω s T` yield uniform limits of all time-derivative slices; the fundamental theorem of calculus for Banach-valued interval integrals transfers the weak time-derivative coupling `hasDerivWithinAt_slice` to the limit, and completeness of the spatial Sobolev fibers `TauCeti.Wkp` closes the argument. Scoped instances are provided inside `HyperbolicWave`.

**Main declarations**

- `HyperbolicWave.tendsto_spacetimeSobolev_iff`
- `HyperbolicWave.completeSpace_spacetimeSobolev`
- `HyperbolicWave.completeSpace_obsSourceSubmodule`
- `HyperbolicWave.completeSpace_closedSubset_obsSourceSubmodule`
- `HyperbolicWave.instCompleteSpaceSpacetimeSobolev`
- `HyperbolicWave.instCompleteSpaceObsSourceSubmodule`

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Taylor 2010](https://doi.org/10.1007/978-1-4419-7055-8), *Partial Differential Equations I*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Taylor 2010](https://doi.org/10.1007/978-1-4419-7049-7), *Partial Differential Equations III*


### Spacetime Sobolev Bilinear Product Algebra

`PaperLib.Analysis.Wave.SpacetimeProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Wave/SpacetimeProduct.lean) · 8 public theorems · 7 definitions · 647 lines

This module constructs the continuous bilinear pointwise product on whole-space Bochner–Sobolev spacetime fields `TauCeti.SpacetimeSobolev ⊤ s T` for integer Sobolev order `3 ≤ s`, together with its restriction to the active compactly supported source submodule `TauCeti.obsSourceSubmodule R s T`:

1. **Bilinear Spacetime Product (`spacetimeMul`)**: packages the Leibniz-rule time-derivative slices `∂_t^k (u₀ u₁)(t) = ∑_{i ≤ k} binom(k, i) ∂_t^i u₀(t) · ∂_t^{k - i} u₁(t)` using the spatial bilinear product `HyperbolicWave.wkpMul` (whose order condition `(s - (k + 1)) + 3 ≤ (s - i) + (s - (k - i + 1))` holds whenever `3 ≤ s`, including the critical `H¹ * H² → L²` pairing at `s = 3`), yielding a continuous bilinear map `spacetimeMul : SpacetimeSobolev ⊤ s T →L[ℝ] SpacetimeSobolev ⊤ s T →L[ℝ] SpacetimeSobolev ⊤ s T` with norm bound `‖spacetimeMul hs‖ ≤ spacetimeMulBound s` independent of `T`.
2. **Active-Source Closure and Pointwise Representative (`spacetimeMulSub`, `continuousRep_spacetimeMul`)**: proves that exterior vanishing on `closedBall 0 Rᶜ` transfers across `spacetimeMul` on either factor, packages `spacetimeMulSub : obsSourceSubmodule R s T →L[ℝ] ... →L[ℝ] ...`, and identifies `(spacetimeMul hs u₀ u₁).continuousRep hs2 p = u₀.continuousRep hs2 p * u₁.continuousRep hs2 p`.

**Main declarations**

- `HyperbolicWave.spacetimeMulBound`, `HyperbolicWave.spacetimeMulBound_pos`
- `HyperbolicWave.spacetimeMul`, `HyperbolicWave.norm_spacetimeMul_le`
- `HyperbolicWave.evalTime_spacetimeMul`, `HyperbolicWave.continuousRep_spacetimeMul`
- `HyperbolicWave.spacetimeMul_mem_obsSourceSubmodule`
- `HyperbolicWave.spacetimeMulSub`, `HyperbolicWave.norm_spacetimeMulSub_le`

**Sources**: [Taylor 2010](https://doi.org/10.1007/978-1-4419-7049-7), *Partial Differential Equations III*; [Bahouri, Chemin & Danchin 2011](https://doi.org/10.1007/978-3-642-16830-7), *Fourier Analysis and Nonlinear Partial Differential Equations*; [Taylor 2010](https://doi.org/10.1007/978-1-4419-7055-8), *Partial Differential Equations I*; [Triebel 1983](https://doi.org/10.1007/978-3-0346-0416-1), *Theory of Function Spaces*


### Bochner-Sobolev Spacetime Spaces, Restriction, Zero Extension, and Continuous Representatives

`PaperLib.Analysis.Wave.SpacetimeSobolev` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Wave/SpacetimeSobolev.lean) · 76 public theorems · 14 definitions · 1,476 lines

This module constructs the genuine Bochner-Sobolev spacetime hierarchy $$\mathscr{H}^s(\Omega, T) = \bigcap_{k = 0}^s C^k([0, T]; H^{s - k}(\Omega))$$ over open spatial domains `Ω : Opens (EuclideanSpace ℝ (Fin 3))` using `TauCeti.Wkp`:

1. **Spatial Ball Open Domains and Iterated Lower-Order `Wkp` Projections**: `spatialBallOpens ρ`, `Wkp.lowerOrderIterL`, and `Wkp.lowerOrderIter`, together with norm contraction (`Wkp.norm_lowerOrderIter_le`) and commutation with spatial restriction (`Wkp.restrictL_lowerOrderIter`).
2. **Bochner-Sobolev Carrier `SpacetimeSobolev Ω s T` and Normed-Space Structure**: `SpacetimeSobolev`, its `AddCommGroup`, `Module ℝ`, `NormedAddCommGroup`, and `NormedSpace ℝ` instances under the norm `∑_{k = 0}^s sup_{t ∈ [0, max 0 T]} ‖∂_t^k u(t)‖_{H^{s - k}(Ω)}`, together with time-slice evaluation (`evalTime`, `dt1`, `dt2`), interior Fréchet time differentiation (`hasDerivAt_evalTime_of_mem_Ioo`, `hasDerivAt_dt1_of_mem_Ioo`), and uniqueness from time-zero-order slices (`SpacetimeSobolev.ext_evalTime`).
3. **Spatial Restriction, Compact-Support Zero Extension, and `C⁰` Representatives**: `SpacetimeSobolev.restrictSpatial`, isometric extension by zero `SpacetimeSobolev.extendByZeroSpatial` across compactly contained spatial supports via open-cover gluing (`TauCeti.Wkp.exists_glue_of_restrictL_eq`), and the jointly continuous whole-space representative `SpacetimeSobolev.continuousRep` for `s ≥ 2` via Morrey's embedding `TauCeti.Wkp.toZeroAtInfty` ($2 \cdot 2 > 3$).

**Main declarations**

- `TauCeti.spatialBallOpens`
- `TauCeti.Wkp.lowerOrderIterL`, `TauCeti.Wkp.lowerOrderIter`
- `TauCeti.SpacetimeSobolev`, `TauCeti.SpacetimeSobolev.evalTime`, `TauCeti.SpacetimeSobolev.dt1`, `TauCeti.SpacetimeSobolev.dt2`, `TauCeti.SpacetimeSobolev.const`
- `TauCeti.SpacetimeSobolev.restrictSpatial`, `TauCeti.SpacetimeSobolev.extendByZeroSpatial`, `TauCeti.SpacetimeSobolev.norm_extendByZeroSpatial`, `TauCeti.SpacetimeSobolev.value_evalTime_extendByZeroSpatial`, `TauCeti.SpacetimeSobolev.restrictSpatial_extendByZeroSpatial`
- `TauCeti.SpacetimeSobolev.continuousRep`, `TauCeti.SpacetimeSobolev.continuous_continuousRep`, `TauCeti.SpacetimeSobolev.abs_continuousRep_le`, `TauCeti.SpacetimeSobolev.evalTime_ae_eq_continuousRep`, `TauCeti.exists_nonzero_spacetimeSobolev_ball`

**Sources**: [Taylor 2010](https://doi.org/10.1007/978-1-4419-7055-8), *Partial Differential Equations I*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Leoni 2017](https://doi.org/10.1090/gsm/181), *A First Course in Sobolev Spaces*


### Euclidean Spherical Means and the Darboux Equation

`PaperLib.Analysis.Wave.SphericalMean` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Wave/SphericalMean.lean) · 32 public theorems · 2 definitions · 742 lines

For a finite-dimensional real inner product space `E` of dimension `d = dim_ℝ E`, equipped with its canonical additive Haar measure `volume` and spherical surface measure `volume.toSphere` on `sphere (0 : E) 1`, and a real normed (or Banach) space `F`, the **spherical mean** of `f : E → F` at radius `r : ℝ` and center `x : E` is

**Main declarations**

- `TauCeti.sphericalMean`, `TauCeti.radialDerivSphericalMean`
- `TauCeti.sphericalMean_def`, `TauCeti.sphericalMean_eq_integral`, `TauCeti.sphericalMean_eq_zero_of_subsingleton`, `TauCeti.sphericalMean_zero_radius`, `TauCeti.sphericalMean_zero`, `TauCeti.sphericalMean_const`, `TauCeti.sphericalMean_add`, `TauCeti.sphericalMean_smul`, `TauCeti.sphericalMean_neg`, `TauCeti.sphericalMean_sub`
- `TauCeti.radialDerivSphericalMean_def`, `TauCeti.radialDerivSphericalMean_eq_integral`, `TauCeti.radialDerivSphericalMean_zero`
- `TauCeti.sphericalMean_comp_linearIsometryEquiv`, `TauCeti.sphericalMean_neg_radius`, `TauCeti.deriv_sphericalMean_zero`, `TauCeti.contDiff_sphericalMean`, `TauCeti.hasDerivAt_sphericalMean`, `TauCeti.deriv_sphericalMean`, `TauCeti.radialDerivSphericalMean_neg_radius`, `TauCeti.radialDerivSphericalMean_zero_radius`, `TauCeti.laplacian_sphericalMean`
- `TauCeti.hasDerivAt_pow_mul_deriv_sphericalMean`, `TauCeti.deriv_pow_mul_deriv_sphericalMean`, `TauCeti.deriv_deriv_sphericalMean_add`, `TauCeti.smul_deriv_deriv_sphericalMean_add`, `TauCeti.hasDerivAt_deriv_mul_sphericalMean_three`, `TauCeti.deriv_deriv_mul_sphericalMean_three`
- `TauCeti.sphericalMean_norm_sq`, `TauCeti.darboux_witness_norm_sq_fin3`

**Sources**: [Folland 1976](https://doi.org/10.1515/9780691213033), *Introduction to Partial Differential Equations*; [John 1971](https://doi.org/10.1007/978-1-4615-9966-1), *Partial Differential Equations*; [Courant & Hilbert 1954](https://doi.org/10.1002/9783527617234), *Methods of Mathematical Physics*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*


### Decaying Macdonald Mode Profile for the Generalized Tricomi Equation

`PaperLib.Analysis.Wave.TricomiProfile` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Wave/TricomiProfile.lean) · 54 public theorems · 6 definitions · 1,010 lines

Flags: 4 formalization caveats

For `m ≥ 0` and `lam > 0`, the generalized Tricomi ODE `y''(t) - lam ^ 2 * t ^ m * y(t) = 0` on `[0, ∞)` has a canonical positive decaying solution `tricomiModeProfile m lam` with `y(0) = 1` and `lim_{t → ∞} y(t) = 0`, given on `(0, ∞)` via `Real.besselK` of order `ν = 1 / (m + 2)` and phase `z = (2 / (m + 2)) * lam * t ^ ((m + 2) / 2)`, extended affinely on `(-∞, 0]` so that it is `C¹(ℝ)`, `C²([0, ∞))` (`C²(ℝ)` for `m > 0`), and `C^∞((0, ∞))`.

**Main declarations**

- `TauCeti.tricomiModeOrder`, `TauCeti.tricomiPhaseExp`, `TauCeti.tricomiModeNormConst`, `TauCeti.tricomiModeInitSlope`, `TauCeti.tricomiModeProfile`: parameters, profile, scaling, and the `m = 0` closed form `Real.exp (-lam * t)`.
- `TauCeti.hasDerivAt_tricomiModeProfile_pos`, `TauCeti.deriv_tricomiModeProfile_pos`, `TauCeti.continuous_tricomiModeProfile`, `TauCeti.hasDerivAt_tricomiModeProfile_zero`, `TauCeti.deriv_tricomiModeProfile_zero`, `TauCeti.deriv_tricomiModeProfile_of_nonpos`, `TauCeti.deriv_tricomiModeProfile_scaling`, `TauCeti.contDiff_one_tricomiModeProfile`, `TauCeti.contDiffOn_tricomiModeProfile_Ioi`: first-order calculus and `C¹(ℝ)` / `C^∞(0, ∞)`.
- `TauCeti.hasDerivAt_deriv_tricomiModeProfile_pos`, `TauCeti.deriv_deriv_tricomiModeProfile_pos`, `TauCeti.hasDerivWithinAt_deriv_tricomiModeProfile_Ici`, `TauCeti.iteratedDerivWithin_two_tricomiModeProfile_Ici`, `TauCeti.continuousOn_iteratedDerivWithin_two_tricomiModeProfile_Ici`, `TauCeti.contDiffOn_two_tricomiModeProfile_Ici`, `TauCeti.hasDerivAt_deriv_tricomiModeProfile_zero`, `TauCeti.continuousOn_deriv_deriv_tricomiModeProfile_Ici`, `TauCeti.contDiff_two_tricomiModeProfile`: second-order ODE and `C²` regularity.
- `TauCeti.deriv_tricomiModeProfile_neg`, `TauCeti.tricomiModeProfile_strictAnti`, `TauCeti.tricomiModeProfile_strictAntiOn`, `TauCeti.tricomiModeProfile_le_one`, `TauCeti.deriv_tricomiModeProfile_strictMonoOn`, `TauCeti.abs_deriv_tricomiModeProfile_le`, `TauCeti.tendsto_tricomiModeProfile_atTop`, `TauCeti.tendsto_deriv_tricomiModeProfile_atTop`: monotonicity, convexity, uniform derivative bound, and decay at infinity.
- `TauCeti.exists_tricomiModeProfile_bounds`, `TauCeti.exists_deriv_tricomiModeProfile_bounds`, `TauCeti.exists_tricomiModeProfile_highPhase_bounds`, `TauCeti.exists_abs_deriv_tricomiModeProfile_ratio_bounds`, `TauCeti.exists_abs_deriv_tricomiModeProfile_highPhase_bounds`: global and high-phase bounds.

**Sources**: [Smirnov 1978](https://doi.org/10.1090/mmono/051), *Equations of Mixed Type*; [Weinstein 1954](https://doi.org/10.1002/cpa.3160070108), *The singular solutions and the cauchy problem for generalized Tricomi equations*; [Nikiforov & Uvarov 1988](https://doi.org/10.1007/978-1-4757-1595-8), *Special Functions of Mathematical Physics*; [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*


### Global and Localized `W^{2,2} × W^{1,2}` Laplacian–Gradient Integration by Parts

`PaperLib.Analysis.Wave.WeakLaplacianIBP` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Wave/WeakLaplacianIBP.lean) · 7 public theorems · 2 definitions · 590 lines

This module proves whole-space `W^{2,2} × W^{1,2}` integration by parts for the weak Laplacian `TauCeti.Wkp.weakLaplacianL` against test-function density on `TauCeti.Wkp mu ⊤ 2 2`:

1. **`L²` Bounded-Continuous Multiplication Helpers (`bcfSmulL2`, `bcfOfHasCompactSupport`)**: packages pointwise multiplication by a bounded continuous function `g : E →ᵇ ℝ` as a continuous bilinear action `(E →ᵇ ℝ) →L[ℝ] Lp F 2 (mu.restrict ⊤) →L[ℝ] Lp F 2 (mu.restrict ⊤)` and upgrades compactly supported continuous functions to `E →ᵇ F`.
2. **Global and Cutoff Laplacian–Gradient Integration by Parts (`integral_weakLaplacianL_value_eq_neg_integral_inner_gradient`, `integral_weakLaplacianL_mul_cutoff_eq`)**: pairs `Wkp.weakLaplacianL u` (`u ∈ W^{2,2}(E)`) against `W1p.value v` (`v ∈ W^{1,2}(E)`) with and without a compactly supported `C¹` cutoff `g`, reducing to directional `W^{1,2}` integration by parts on smooth test functions in `W^{2,2}(E)`.

**Main declarations**

- `HyperbolicWave.bcfSmulL2`
- `HyperbolicWave.bcfSmulL2_ae`
- `HyperbolicWave.inner_bcfSmulL2_eq_integral`
- `HyperbolicWave.bcfOfHasCompactSupport`
- `HyperbolicWave.integral_weakLaplacianL_value_eq_neg_integral_inner_gradient`
- `HyperbolicWave.integral_weakLaplacianL_mul_cutoff_eq`

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Taylor 2010](https://doi.org/10.1007/978-1-4419-7055-8), *Partial Differential Equations I*


### Spatial Whole-Space Sobolev Bilinear Product Algebra

`PaperLib.Analysis.Wave.WkpProductAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Wave/WkpProductAlgebra.lean) · 9 public theorems · 6 definitions · 790 lines

This module establishes the 3D spatial Sobolev bilinear product algebra on `TauCeti.Wkp (volume : Measure E3) ⊤ 2`:

1. **Higher-Derivative Sup Estimates (`wkp_smooth_norm_iteratedFDeriv_le`)**: via Morrey's embedding `TauCeti.Wkp.toZeroAtInfty` (`H²(ℝ³) ↪ C₀(ℝ³)`) and testing against fixed multilinear evaluation maps, every smooth representative `f ∈ C^∞(ℝ³)` of `u : Wkp volume ⊤ 2 m` satisfies pointwise bounds `‖D^a f(x)‖ ≤ C_sob * ‖u‖` for `a + 2 ≤ m`.
2. **Continuous Bilinear Product (`wkpMul`)**: whenever `k ≤ m₀`, `k ≤ m₁`, and `k + 3 ≤ m₀ + m₁`, every pair of derivative indices in the Leibniz expansion satisfies `i + 2 ≤ m₀ ∨ (n - i) + 2 ≤ m₁`, yielding a continuous bilinear map `wkpMul : Wkp volume ⊤ 2 m₀ →L[ℝ] Wkp volume ⊤ 2 m₁ →L[ℝ] Wkp volume ⊤ 2 k` preserving almost-everywhere pointwise values, `Wkp.lowerOrderIter`, and vanishing on exterior open sets `extComplOpens ⊤ (isClosed_closedBall (x := 0) (ε := R))`.

**Main declarations**

- `HyperbolicWave.wkp_smooth_norm_iteratedFDeriv_le`
- `HyperbolicWave.wkpMulBound`
- `HyperbolicWave.wkpMul`
- `HyperbolicWave.norm_wkpMul_le`
- `HyperbolicWave.value_wkpMul_ae`
- `HyperbolicWave.lowerOrderIter_wkpMul_left`
- `HyperbolicWave.lowerOrderIter_wkpMul_right`
- `HyperbolicWave.restrictL_extCompl_wkpMul_left`
- `HyperbolicWave.restrictL_extCompl_wkpMul_right`

**Sources**: [Taylor 2010](https://doi.org/10.1007/978-1-4419-7055-8), *Partial Differential Equations I*; [Taylor 2010](https://doi.org/10.1007/978-1-4419-7049-7), *Partial Differential Equations III*; [Bahouri, Chemin & Danchin 2011](https://doi.org/10.1007/978-3-642-16830-7), *Fourier Analysis and Nonlinear Partial Differential Equations*; [Triebel 1983](https://doi.org/10.1007/978-3-0346-0416-1), *Theory of Function Spaces*


### Exterior-Vanishing Spatial Sobolev Multiplication by Smooth Coefficients

`PaperLib.Analysis.Wave.WkpSmoothMul` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Wave/WkpSmoothMul.lean) · 10 public theorems · 1 definitions · 788 lines

Flags: 1 formalization caveat

This module establishes sharp localized bounds for multiplying exterior-vanishing spatial Sobolev fields `w ∈ ker (Wkp.restrictL (extComplOpens_le ⊤ isClosed_closedBall) m)` by smooth functions `g ∈ C^∞(ℝ³)`:

1. **Sharp Localized Estimate (`exists_wkp_smoothMul_of_ker`)**: via approximate-identity mollification of width `1/(n+1)` and splitting `F_i = S.indicator F_i + Sᶜ.indicator F_i` across `S = closedBall 0 R`, any global `C^m` bound on `closedBall 0 (R + 1)` vanishes in the limit, leaving the sharp interior estimate `‖g · w‖ ≤ 2^(m + 1) * M_g * ‖w‖` depending only on `M_g := sup_{x ∈ closedBall 0 R, j ≤ m} ‖D^j g(x)‖`.
2. **Canonical Multiplication Operator (`wkpKerSmoothMul`)**: packages `w ↦ g · w` on `ker (restrictL ...)` with exterior vanishing, almost-everywhere pointwise value identity, sharp `2^(m + 1) * M_g * ‖w‖` bound, linearity in `g` and `w`, and commutation with `Wkp.lowerOrderIter`.

**Main declarations**

- `HyperbolicWave.exists_wkp_smoothMul_of_ker`
- `HyperbolicWave.wkpKerSmoothMul`
- `HyperbolicWave.wkpKerSmoothMul_spec`
- `HyperbolicWave.norm_wkpKerSmoothMul_le`
- `HyperbolicWave.wkpKerSmoothMul_sub_coeff`
- `HyperbolicWave.wkpKerSmoothMul_smul_coeff`
- `HyperbolicWave.wkpKerSmoothMul_add`
- `HyperbolicWave.wkpKerSmoothMul_sub`
- `HyperbolicWave.wkpKerSmoothMul_smul`
- `HyperbolicWave.lowerOrderIter_wkpKerSmoothMul`

**Sources**: [Taylor 2010](https://doi.org/10.1007/978-1-4419-7055-8), *Partial Differential Equations I*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Leoni 2017](https://doi.org/10.1090/gsm/181), *A First Course in Sobolev Spaces*; [Triebel 1983](https://doi.org/10.1007/978-3-0346-0416-1), *Theory of Function Spaces*


