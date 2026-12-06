# Vortex Filament

Area `PaperLib.Analysis.VortexFilament` of DeepMind's PaperLib: 16 modules, 816 public theorems, 167 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Defs` | 151 | Foundational Orthonormal Frame and Hasimoto Evolution Carriers |
| `FlowWellPosedness` | 9 | Periodic Da Rios Binormal Flow: Uniqueness and Well-Posedness |
| `HasimotoAsymptotics` | 28 | Hasimoto Frame Conservation, Two-Sided Spatial Asymptotics, and Plancherel Bounds |
| `PeriodicBinormalExistence` | 1 | Global $H^4$ Existence for Periodic Da Rios Binormal Curvature Flow |
| `PeriodicCubicNLS` | 4 | Global $H^4$ Well-Posedness and Uniform $H^2$ Approximation for Periodic 1D Cubic NLS |
| `PeriodicCurve` | 165 | 3D Euclidean Algebra and Real Periodic Sobolev Curves on $\mathbb{T}_L$ |
| `PeriodicCurveImpulse` | 42 | Sobolev Cross Products, Arclength Periodic Curves, Fluid Impulse, and Circles |
| `PeriodicFlow` | 37 | Periodic Da Rios Binormal Flow: Conservation Laws, Equivariance, and Circular Filaments |
| `PeriodicHasimotoFrame` | 50 | Periodic Hasimoto Lax Pair Matrices, Frame Algebra, and Galilean Boost |
| `PeriodicHasimotoInit` | 17 | Periodic Forward Hasimoto Transform and Matrix Dyson ODE Infrastructure |
| `PeriodicHasimotoTransform` | 1 | Periodic Zero-Curvature Lax Pair Frame Reconstruction |
| `PeriodicSchrodingerGroup` | 35 | Periodic 1D Free Schr\"odinger Group, Cubic NLS Nonlinearity, and Tame Sobolev Estimates |
| `PeriodicSobolevTools` | 53 | Periodic Sobolev Bilinear Operations, Unit-Sphere Curves, and 1D Interpolation |
| `SelfSimilarProfiles` | 68 | Self-Similar Hasimoto Profiles and Binormal Flow Corners |
| `SingularScattering` | 31 | Gutiérrez–Rivas–Vega Corner Law and Singular Scattering Realizations |
| `SobolevSpaces` | 124 | Sobolev Spaces, Perturbation Spaces, and Distributional Derivative Fourier Transforms |

### Foundational Orthonormal Frame and Hasimoto Evolution Carriers

`PaperLib.Analysis.VortexFilament.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/VortexFilament/Defs.lean) · 151 public theorems · 28 definitions · 1,096 lines

Flags: 6 formalization caveats

Canonical Euclidean and complexified 3-vector frame algebra, special-orthogonal equivariance of cross products and right-handed oriented frames, the spacetime Hasimoto frame system, the Schrödinger map onto $\mathbb{S}^2$, the Da Rios binormal curvature flow, and the $t = 0$ singular trace differential system.

**Main declarations**

- **Euclidean & complexified 3D vector and frame algebra**: `VortexFilament.reVec`, `VortexFilament.imVec`, `VortexFilament.conjVec`, `VortexFilament.ofRealVec`, `VortexFilament.mulVecComplex`, `VortexFilament.norm_sq_toLp_real`, `VortexFilament.norm_toLp_real`, `VortexFilament.norm_sq_toLp_complex`, `VortexFilament.norm_toLp_complex`, `VortexFilament.dotProduct_mulVec_of_mem_orthogonalGroup`, `VortexFilament.norm_toLp_mulVec_of_mem_orthogonalGroup`, `VortexFilament.cross_mulVec_of_mem_specialOrthogonalGroup`, `VortexFilament.IsComplexOrthonormalPair`, `VortexFilament.IsOrthonormalFrame`, `VortexFilament.IsOrientedOrthonormalFrame`, `VortexFilament.modulationPhase`, `VortexFilament.modulatedNormal`.
- **Hasimoto frame system, Schrödinger map, binormal flow, and trace ODE**: `VortexFilament.hasDerivAt_dotProduct`, `VortexFilament.hasDerivAt_crossProduct`, `VortexFilament.hasDerivAt_normSq`, `VortexFilament.tangentSpaceRHS`, `VortexFilament.normalSpaceRHS`, `VortexFilament.tangentTimeRHS`, `VortexFilament.normalTimeRHS`, `VortexFilament.SatisfiesHasimotoSpaceSystem`, `VortexFilament.SatisfiesHasimotoTimeSystem`, `VortexFilament.SatisfiesHasimotoFrameSystem`, `VortexFilament.SatisfiesSchrodingerMap`, `VortexFilament.SatisfiesBinormalFlow`, `VortexFilament.IsArclengthParametrized`, `VortexFilament.traceCurvatureCoeff`, `VortexFilament.traceTangentRHS`, `VortexFilament.traceNormalRHS`, `VortexFilament.SatisfiesTraceSystem`.

**Sources**: [Majda & Bertozzi 2001](https://doi.org/10.1017/cbo9780511613203), *Vorticity and Incompressible Flow*; [Hasimoto 1972](https://doi.org/10.1017/s0022112072002307), *A soliton on a vortex filament*; [Gutiérrez, Rivas & Vega 2003](https://doi.org/10.1081/pde-120021181), *Formation of Singularities and Self-Similar Vortex Motion Under the Localized Induction Approximation*; [Cazenave 2003](https://doi.org/10.1090/cln/010), *Semilinear Schrödinger Equations*; [Sulem & Sulem 2004](https://doi.org/10.1007/b98958), *The Nonlinear Schrödinger Equation: Self-Focusing and Wave Collapse*


### Periodic Da Rios Binormal Flow: Uniqueness and Well-Posedness

`PaperLib.Analysis.VortexFilament.FlowWellPosedness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/VortexFilament/FlowWellPosedness.lean) · 9 public theorems · 4 definitions · 1,113 lines

Unconditional $H^4$ forward-in-time uniqueness and global well-posedness under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`) for the periodic Da Rios binormal curvature flow $\partial_t x = \partial_s x \wedge \partial_s^2 x$ on $\mathbb{T}_L$: direct $H^2(\mathbb{T}_L)$ energy estimates and Grönwall comparison for uniqueness, circular vortex filament base-case and reality-sharpness witnesses, and the Tani–Nishiyama global $H^4$ existence theorem proved unconditionally via the periodic Hasimoto transform and 1D periodic focusing cubic NLS.

**Main declarations**

- **Unconditional uniqueness (under standard Lean axioms)**: `VortexFilament.IsPeriodicBinormalSolution.eq_of_nonneg`, `VortexFilament.IsPeriodicBinormalSolution.eqOn_Ici`.
- **Circular base case and reality sharpness (under standard Lean axioms)**: `VortexFilament.exists_unique_circular_periodicBinormalSolution`, `VortexFilament.not_isRealPeriodic_i_smul_circularProfile`, `VortexFilament.not_exists_periodicBinormalSolution_of_not_isRealPeriodic`.
- **Tani–Nishiyama global existence and well-posedness (under standard Lean axioms)**: `VortexFilament.taniNishiyama_exists_periodicBinormalSolution`, `VortexFilament.exists_unique_periodicBinormalSolution`, `VortexFilament.taniNishiyamaSolution`, `VortexFilament.isPeriodicBinormalSolution_taniNishiyamaSolution`, `VortexFilament.eq_taniNishiyamaSolution`.

**Sources**: [Saffman 1993](https://doi.org/10.1017/cbo9780511624063), *Vortex Dynamics*; [Tani & Nishiyama 1997](https://doi.org/10.2977/prims/1195145146), *Solvability of Equations for Motion of a Vortex Filament with or without Axial Flow*; [Nishiyama & Tani 1996](https://doi.org/10.1137/s0036141094273799), *Initial and Initial-Boundary Value Problems for a Vortex Filament with or without Axial Flow*; [Nishiyama & Tani 1994](https://doi.org/10.1007/bf02101741), *Solvability of the localized induction equation for vortex motion*; [Majda & Bertozzi 2001](https://doi.org/10.1017/cbo9780511613203), *Vorticity and Incompressible Flow*


### Hasimoto Frame Conservation, Two-Sided Spatial Asymptotics, and Plancherel Bounds

`PaperLib.Analysis.VortexFilament.HasimotoAsymptotics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/VortexFilament/HasimotoAsymptotics.lean) · 28 public theorems · 7 definitions · 1,442 lines

Global non-circular conservation of frame orthonormality and right-handed orientation along convex spatial and temporal intervals for the Hasimoto and $t = 0$ trace differential systems, existence of two-sided spatial asymptotic limits $\lim_{x \to \pm\infty} T(x)$ and $\lim_{x \to \pm\infty} e^{i \Phi(a, t, x)} N(x)$ for pseudo-conformal profiles with $u(1 / t) \in H^1(\mathbb{R})$ via oscillatory normal-form subtraction, and Plancherel weighted $H^1$ Fourier identities together with non-vacuous Gaussian witnesses in $H^{4,2}(\mathbb{R})$.

**Main declarations**

- **Global conservation of frame orthonormality and orientation**: `VortexFilament.isOrthonormalFrame_of_satisfiesHasimotoSpaceSystem_convex`, `VortexFilament.isOrthonormalFrame_of_satisfiesHasimotoSpaceSystem`, `VortexFilament.isOrientedOrthonormalFrame_of_satisfiesHasimotoSpaceSystem_convex`, `VortexFilament.isOrientedOrthonormalFrame_of_satisfiesHasimotoSpaceSystem`, `VortexFilament.isOrthonormalFrame_of_satisfiesHasimotoTimeSystem_convex`, `VortexFilament.isOrientedOrthonormalFrame_of_satisfiesHasimotoTimeSystem_convex`, `VortexFilament.isOrthonormalFrame_of_satisfiesTraceSystem_Ioi`, `VortexFilament.isOrthonormalFrame_of_satisfiesTraceSystem_Iio`, `VortexFilament.isOrientedOrthonormalFrame_of_satisfiesTraceSystem_Ioi`, `VortexFilament.isOrientedOrthonormalFrame_of_satisfiesTraceSystem_Iio`.
- **Two-sided spatial asymptotic limits of Hasimoto frames**: `VortexFilament.exists_tendsto_hasimoto_frame_atTop_atBot`, `VortexFilament.exists_tendsto_oriented_hasimoto_frame_atTop_atBot`.
- **Plancherel weighted $H^1$ Fourier identities and $H^{4,2}(\mathbb{R})$ Gaussian witnesses**: `VortexFilament.spatialFourierTransform_deriv_of_integrable`, `VortexFilament.integrable_norm_spatialFourierTransform_sq`, `VortexFilament.integral_norm_spatialFourierTransform_sq`, `VortexFilament.integrable_one_add_sq_mul_norm_spatialFourierTransform_sq`, `VortexFilament.integral_one_add_sq_mul_norm_spatialFourierTransform_sq`, `VortexFilament.integrable_norm_spatialFourierTransform_div_two`, `VortexFilament.integral_norm_spatialFourierTransform_div_two_le`, `VortexFilament.IsWeightedSobolevH4.integrable`, `VortexFilament.IsWeightedSobolevH4.integrable_deriv`, `VortexFilament.IsWeightedSobolevH4.integrable_one_add_sq_mul_norm_spatialFourierTransform_sq`, `VortexFilament.IsWeightedSobolevH4.integral_one_add_sq_mul_norm_spatialFourierTransform_sq_le`, `VortexFilament.IsWeightedSobolevH4.integrable_norm_spatialFourierTransform_div_two`, `VortexFilament.IsWeightedSobolevH4.integral_norm_spatialFourierTransform_div_two_le`, `VortexFilament.isWeightedSobolevH4_const_mul_gaussian`, `VortexFilament.weightedSobolevH4Norm_const_mul_gaussian`, `VortexFilament.exists_isWeightedSobolevH4_ne_zero_norm_lt`.

**Sources**: [Sulem & Sulem 2004](https://doi.org/10.1007/b98958), *The Nonlinear Schrödinger Equation: Self-Focusing and Wave Collapse*; [Hasimoto 1972](https://doi.org/10.1017/s0022112072002307), *A soliton on a vortex filament*; [Gutiérrez, Rivas & Vega 2003](https://doi.org/10.1081/pde-120021181), *Formation of Singularities and Self-Similar Vortex Motion Under the Localized Induction Approximation*; [Banica & Vega 2011](https://doi.org/10.4171/jems/300), *Scattering for 1D cubic NLS and singular vortex dynamics*; [Banica & Vega 2015](https://doi.org/10.24033/asens.2273), *The initial value problem for the Binormal Flow with rough data*


### Global $H^4$ Existence for Periodic Da Rios Binormal Curvature Flow

`PaperLib.Analysis.VortexFilament.PeriodicBinormalExistence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/VortexFilament/PeriodicBinormalExistence.lean) · 1 public theorems · 3 definitions · 835 lines

Unconditional proof under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`) of global $H^4(\mathbb{T}_L; \mathbb{R}^3)$ existence for the periodic Da Rios binormal curvature flow $$\partial_t x = \partial_s x \wedge \partial_s^2 x$$ on $\mathbb{T}_L = \mathbb{R} / L\mathbb{Z}$ ($L > 0$) starting from any real-valued arclength-parametrized periodic initial datum $x_0 \in H^4(\mathbb{T}_L; \mathbb{R}^3)$.

**Main declarations**

- **Global $H^4$ existence**: `VortexFilament.exists_periodicBinormalSolution`.

**Sources**: [Majda & Bertozzi 2001](https://doi.org/10.1017/cbo9780511613203), *Vorticity and Incompressible Flow*; [Tani & Nishiyama 1997](https://doi.org/10.2977/prims/1195145146), *Solvability of Equations for Motion of a Vortex Filament with or without Axial Flow*; [Nishiyama & Tani 1996](https://doi.org/10.1137/s0036141094273799), *Initial and Initial-Boundary Value Problems for a Vortex Filament with or without Axial Flow*; [Jerrard & Smets 2015](https://doi.org/10.4171/jems/536), *On the motion of a curve by its binormal curvature*; [Saffman 1993](https://doi.org/10.1017/cbo9780511624063), *Vortex Dynamics*


### Global $H^4$ Well-Posedness and Uniform $H^2$ Approximation for Periodic 1D Cubic NLS

`PaperLib.Analysis.VortexFilament.PeriodicCubicNLS` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/VortexFilament/PeriodicCubicNLS.lean) · 4 public theorems · 6 definitions · 1,439 lines

Global classical $H^4(\mathbb{T}_L; \mathbb{C})$ well-posedness and uniform $H^2$ approximation by global classical $H^4$ solutions for the one-dimensional periodic focusing cubic nonlinear Schr\"odinger equation $$u_t = \mathrm{i} \partial_s^2 u + \frac{\mathrm{i}}{2} |u|^2 u$$ on $\mathbb{T}_L$ ($L > 0$). All results are proved under standard Lean axioms.

**Main declarations**

- **Classical solution predicate**: `VortexFilament.IsPeriodicCubicNLSClassicalSolution`, `VortexFilament.isPeriodicCubicNLSClassicalSolution_def`, `VortexFilament.isPeriodicCubicNLSClassicalSolution_iff`.
- **Global classical $H^4$ existence**: `VortexFilament.exists_periodicCubicNLS_classical`.
- **Global $H^2$ solution via uniform $H^4$ approximation**: `VortexFilament.exists_periodicCubicNLS_h2_approx`.

**Sources**: [Cazenave 2003](https://doi.org/10.1090/cln/010), *Semilinear Schrödinger Equations*; [Bourgain 1993](https://doi.org/10.1007/bf01895688), *Fourier transform restriction phenomena for certain lattice subsets and applications to nonlinear evolution equations*; [Bourgain 1994](https://doi.org/10.1007/bf02099299), *Periodic nonlinear Schrödinger equation and invariant measures*; [Sulem & Sulem 2004](https://doi.org/10.1007/b98958), *The Nonlinear Schrödinger Equation: Self-Focusing and Wave Collapse*; [Linares & Ponce 2014](https://doi.org/10.1007/978-1-4939-2181-2), *Introduction to Nonlinear Dispersive Equations*


### 3D Euclidean Algebra and Real Periodic Sobolev Curves on $\mathbb{T}_L$

`PaperLib.Analysis.VortexFilament.PeriodicCurve` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/VortexFilament/PeriodicCurve.lean) · 165 public theorems · 27 definitions · 1,139 lines

Complexified 3D Euclidean algebra (`conjVec3`, `ofRealE3`, `reE3`, `imE3`, `e3Basis`, `e3CBasis`, `crossC3`, `crossR3`, `matMulR3`, `matMulC3`, `rotZ`, `rotY`) and real-valued periodic Sobolev curves $u \in H^s(\mathbb{T}_L, \mathbb{R}^3)$ via `TauCeti.CircleSobolev` on `EuclideanSpace ℂ (Fin 3)` (`IsRealPeriodic`, `realRep`, `matMulSobolevC3`), together with normalized $L^2(\mathbb{T}_L)$ and $H^m(\mathbb{T}_L)$ norms, iterated derivatives `derivIter`, and frequency projections `projSet`, `projZero`, `projPm1`, `projHigh`, `projLe1`.

**Main declarations**

- **3D real/complex Euclidean algebra**: `VortexFilament.conjVec3`, `VortexFilament.ofRealE3`, `VortexFilament.reE3`, `VortexFilament.imE3`, `VortexFilament.e3Basis`, `VortexFilament.e3CBasis`, `VortexFilament.crossC3`, `VortexFilament.crossR3`, `VortexFilament.hermitian_lagrange_crossC3`, `VortexFilament.matMulR3`, `VortexFilament.matMulC3`, `VortexFilament.rotZ`, `VortexFilament.rotY`.
- **Real periodic Sobolev curves**: `VortexFilament.IsRealPeriodic`, `VortexFilament.isRealPeriodic_iff_forall_im_eq_zero`, `VortexFilament.realRep`, `VortexFilament.matMulSobolevC3`.
- **Normalized $L^2(\mathbb{T}_L)$ / $H^m(\mathbb{T}_L)$ norms and frequency projections**: `VortexFilament.l2Norm`, `VortexFilament.l2Inner`, `VortexFilament.l2Inner_derivative_right`, `VortexFilament.derivIter`, `VortexFilament.sobolevJet`, `VortexFilament.hmNorm`, `VortexFilament.hmInner`, `VortexFilament.norm_le_mul_hmNorm`, `VortexFilament.hmNorm_le_mul_norm`, `VortexFilament.projSet`, `VortexFilament.projMode`, `VortexFilament.projZero`, `VortexFilament.projPm1`, `VortexFilament.projHigh`, `VortexFilament.projLe1`, `VortexFilament.hmNorm_sq_eq_projZero_add_projPm1_add_projHigh_two`.

**Sources**: [Katznelson 2004](https://doi.org/10.1017/cbo9781139165372), *An Introduction to Harmonic Analysis*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Taylor 2010](https://doi.org/10.1007/978-1-4419-7055-8), *Partial Differential Equations I*; [Majda & Bertozzi 2001](https://doi.org/10.1017/cbo9780511613203), *Vorticity and Incompressible Flow*; [Bourgain 1993](https://doi.org/10.1007/bf01895688), *Fourier transform restriction phenomena for certain lattice subsets and applications to nonlinear evolution equations*


### Sobolev Cross Products, Arclength Periodic Curves, Fluid Impulse, and Circles

`PaperLib.Analysis.VortexFilament.PeriodicCurveImpulse` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/VortexFilament/PeriodicCurveImpulse.lean) · 42 public theorems · 8 definitions · 823 lines

Pointwise cross product `crossPeriodic` on periodic curves $H^s(\mathbb{T}_L, \mathbb{R}^3)$, arclength-parametrized periodic filaments `IsArclengthPeriodicCurve` with Parseval identities, the periodic fluid impulse functional `fluidImpulse` and its $H^1$ quadratic stability estimate, and the canonical circular vortex filament profile `circularProfile`.

**Main declarations**

- **Sobolev cross products**: `VortexFilament.crossPeriodic`, `VortexFilament.crossPeriodic_isRealPeriodic`, `VortexFilament.derivative_crossPeriodic`, `VortexFilament.matMulSobolevC3_crossPeriodic_of_mem_specialOrthogonalGroup`.
- **Arclength curves**: `VortexFilament.IsArclengthPeriodicCurve`, `VortexFilament.hasSum_arclength_coeff`, `VortexFilament.re_inner_deriv_deriv2_eq_zero`, `VortexFilament.sum_deriv_mul_deriv2_eq_zero`.
- **Fluid impulse**: `VortexFilament.l2CrossIntegral`, `VortexFilament.fluidImpulseBilC`, `VortexFilament.fluidImpulseC`, `VortexFilament.fluidImpulse`, `VortexFilament.fluidImpulseC_eq_intervalIntegral`, `VortexFilament.fluidImpulse_eq_intervalIntegral`, `VortexFilament.fluidImpulse_matMulSobolevC3`, `VortexFilament.fluidImpulse_rotate`, `VortexFilament.fluidImpulse_eq_projPm1_add_projHigh`, `VortexFilament.norm_fluidImpulse_sub_le`.
- **Circular vortex filament**: `VortexFilament.circularVecC1`, `VortexFilament.circularProfile`, `VortexFilament.toContinuousMap_circularProfile`, `VortexFilament.isArclengthPeriodicCurve_circularProfile`, `VortexFilament.matMulSobolevC3_rotZ_circularProfile`, `VortexFilament.fluidImpulse_circularProfile`.

**Sources**: [Majda & Bertozzi 2001](https://doi.org/10.1017/cbo9780511613203), *Vorticity and Incompressible Flow*; [Saffman 1993](https://doi.org/10.1017/cbo9780511624063), *Vortex Dynamics*; [Ricca 1996](https://doi.org/10.1016/0169-5983(96)82495-6), *The contributions of Da Rios and Levi-Civita to asymptotic potential theory and vortex filament dynamics*; [Hasimoto 1972](https://doi.org/10.1017/s0022112072002307), *A soliton on a vortex filament*; [Jerrard & Smets 2015](https://doi.org/10.4171/jems/536), *On the motion of a curve by its binormal curvature*


### Periodic Da Rios Binormal Flow: Conservation Laws, Equivariance, and Circular Filaments

`PaperLib.Analysis.VortexFilament.PeriodicFlow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/VortexFilament/PeriodicFlow.lean) · 37 public theorems · 4 definitions · 1,213 lines

Flags: 2 formalization caveats

Solution predicate `IsPeriodicBinormalSolution` for the periodic Da Rios binormal curvature flow $\partial_t x = \partial_s x \wedge \partial_s^2 x$ on $\mathbb{T}_L$ in the regularity class $C([0, \infty); H^2(\mathbb{T}_L, \mathbb{R}^3)) \cap L^\infty_{\mathrm{loc}}([0, \infty); H^4(\mathbb{T}_L, \mathbb{R}^3)) \cap C^1((0, \infty); H^2(\mathbb{T}_L, \mathbb{R}^3))$, together with unconditional proofs under standard Lean axioms of arclength preservation, fluid impulse conservation, curvature $L^2$-energy conservation, relative energy conservation around the translating circular filament `circularEvolution` at $L = 2\pi R$, $\mathrm{SO}(3)$ / shift / translation equivariance, explicit circular filament solutions, and sharpness counterexamples.

**Main declarations**

- **Flow predicate and $L^2$ integral bridge**: `VortexFilament.IsPeriodicBinormalSolution`, `VortexFilament.isPeriodicBinormalSolution_iff`, `VortexFilament.l2Inner_eq_intervalIntegral`.
- **Unconditional conservation laws**: `VortexFilament.IsPeriodicBinormalSolution.isArclengthPeriodicCurve`, `VortexFilament.IsPeriodicBinormalSolution.fluidImpulse_eq`, `VortexFilament.IsPeriodicBinormalSolution.l2Norm_deriv2_eq`.
- **Relative energy and circular vortex filament evolution**: `VortexFilament.relativeEnergyBil`, `VortexFilament.relativeEnergy`, `VortexFilament.relativeEnergy_eq_tsum`, `VortexFilament.relativeEnergy_nonneg`, `VortexFilament.relativeEnergy_projHigh_two`, `VortexFilament.circularEvolution`, `VortexFilament.IsPeriodicBinormalSolution.l2Norm_deriv2_sq_eq_add_relativeEnergy`, `VortexFilament.IsPeriodicBinormalSolution.relativeEnergy_eq`.
- **Equivariance, circular base case, and sharpness counterexamples**: `VortexFilament.IsPeriodicBinormalSolution.matMulSobolevC3_rotate_add`, `VortexFilament.isPeriodicBinormalSolution_circularEvolution`, `VortexFilament.not_isPeriodicBinormalSolution_reflection_circularEvolution`, `VortexFilament.not_isArclengthPeriodicCurve_two_smul_circularProfile`, `VortexFilament.not_isPeriodicBinormalSolution_two_smul_circularEvolution`.

**Sources**: [Saffman 1993](https://doi.org/10.1017/cbo9780511624063), *Vortex Dynamics*; [Ricca 1996](https://doi.org/10.1016/0169-5983(96)82495-6), *The contributions of Da Rios and Levi-Civita to asymptotic potential theory and vortex filament dynamics*; [Hasimoto 1972](https://doi.org/10.1017/s0022112072002307), *A soliton on a vortex filament*; [Majda & Bertozzi 2001](https://doi.org/10.1017/cbo9780511613203), *Vorticity and Incompressible Flow*; [Tani & Nishiyama 1997](https://doi.org/10.2977/prims/1195145146), *Solvability of Equations for Motion of a Vortex Filament with or without Axial Flow*; [Widnall 1972](https://doi.org/10.1017/s0022112072000928), *The stability of a helical vortex filament*


### Periodic Hasimoto Lax Pair Matrices, Frame Algebra, and Galilean Boost

`PaperLib.Analysis.VortexFilament.PeriodicHasimotoFrame` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/VortexFilament/PeriodicHasimotoFrame.lean) · 50 public theorems · 7 definitions · 460 lines

Lax pair matrices (`hasimotoSpaceMat`, `hasimotoTimeMat`, `hasimotoTimeMatDeriv`), normal-plane frame rotations (`rotFrame`), conjugation equivariance, the algebraic zero-curvature identity (`hasimoto_zero_curvature`), column and complex-normal extraction (`frameCol`, `frameNormal`, `frameCol_mul_hasimotoTimeMat_zero_eq_crossR3`), and the unitary Galilean boost (`galileanBoost`) on `TauCeti.CircleSobolev` over $\mathbb{T}_L$ ($L > 0$).

**Main declarations**

- **Lax pair matrices and frame algebra**: `VortexFilament.hasimotoSpaceMat`, `VortexFilament.hasimotoTimeMat`, `VortexFilament.hasimotoTimeMatDeriv`, `VortexFilament.rotFrame`, `VortexFilament.rotFrame_mul_hasimotoSpaceMat_mul_rotFrame_neg`, `VortexFilament.rotFrame_mul_hasimotoTimeMat_mul_rotFrame_neg`, `VortexFilament.hasimoto_zero_curvature`, `VortexFilament.frameCol`, `VortexFilament.frameNormal`, `VortexFilament.frameCol_mul_hasimotoTimeMat_zero_eq_crossR3`.
- **Galilean boost**: `VortexFilament.galileanBoost`, `VortexFilament.norm_galileanBoost`, `VortexFilament.toContinuousMap_galileanBoost`.

**Sources**: [Fibich 2015](https://doi.org/10.1007/978-3-319-12748-4), *The Nonlinear Schrödinger Equation*; [Hasimoto 1972](https://doi.org/10.1017/s0022112072002307), *A soliton on a vortex filament*; [Nishiyama & Tani 1996](https://doi.org/10.1137/s0036141094273799), *Initial and Initial-Boundary Value Problems for a Vortex Filament with or without Axial Flow*; [Jerrard & Smets 2015](https://doi.org/10.4171/jems/536), *On the motion of a curve by its binormal curvature*; [Cazenave 2003](https://doi.org/10.1090/cln/010), *Semilinear Schrödinger Equations*


### Periodic Forward Hasimoto Transform and Matrix Dyson ODE Infrastructure

`PaperLib.Analysis.VortexFilament.PeriodicHasimotoInit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/VortexFilament/PeriodicHasimotoInit.lean) · 17 public theorems · 4 definitions · 828 lines

Sobolev derivative-lift estimates on `TauCeti.CircleSobolev`, $3 \times 3$ real matrix Dyson ODE infrastructure via `EuclideanSpace ℝ (Fin 3) →L[ℝ] EuclideanSpace ℝ (Fin 3)`, and the forward periodic parallel-frame Hasimoto transform (`exists_periodicHasimoto_init`) on $H^4(\mathbb{T}_L; \mathbb{R}^3)$ arclength-parametrized curves.

**Main declarations**

- **Sobolev derivative lift and norm estimate**: `VortexFilament.norm_le_of_derivative_circleSobolev`, `VortexFilament.exists_circleSobolev_succ_of_derivative`.
- **Matrix Dyson ODE infrastructure**: `VortexFilament.matCLMEquiv`, `VortexFilament.matDyson`, `VortexFilament.hasDerivAt_matDyson`, `VortexFilament.continuous_parametric_matDyson`, `VortexFilament.eq_of_hasDerivAt_mul_mat`, `VortexFilament.mem_specialOrthogonalGroup_of_hasDerivAt_mul_skew`, `VortexFilament.norm_le_of_hasDerivAt_linear_bound`.
- **Forward periodic parallel-frame Hasimoto transform**: `VortexFilament.exists_periodicHasimoto_init`.

**Sources**: [Sulem & Sulem 2004](https://doi.org/10.1007/b98958), *The Nonlinear Schrödinger Equation: Self-Focusing and Wave Collapse*; [Hasimoto 1972](https://doi.org/10.1017/s0022112072002307), *A soliton on a vortex filament*; [Tani & Nishiyama 1997](https://doi.org/10.2977/prims/1195145146), *Solvability of Equations for Motion of a Vortex Filament with or without Axial Flow*; [Nishiyama & Tani 1996](https://doi.org/10.1137/s0036141094273799), *Initial and Initial-Boundary Value Problems for a Vortex Filament with or without Axial Flow*; [Cazenave 2003](https://doi.org/10.1090/cln/010), *Semilinear Schrödinger Equations*


### Periodic Zero-Curvature Lax Pair Frame Reconstruction

`PaperLib.Analysis.VortexFilament.PeriodicHasimotoTransform` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/VortexFilament/PeriodicHasimotoTransform.lean) · 1 public theorems · 3 definitions · 1,264 lines

Zero-curvature Lax pair frame reconstruction and $k \to \infty$ limiting with holonomy preservation (`exists_periodicHasimoto_frame_evolution`) for $H^2$ periodic cubic NLS curves approximated by global classical $H^4$ cubic NLS solutions on $\mathbb{T}_L$ ($L > 0$).

**Main declarations**

- **Zero-curvature Lax pair frame reconstruction**: `VortexFilament.exists_periodicHasimoto_frame_evolution`.

**Sources**: [Cazenave 2003](https://doi.org/10.1090/cln/010), *Semilinear Schrödinger Equations*; [Hasimoto 1972](https://doi.org/10.1017/s0022112072002307), *A soliton on a vortex filament*; [Tani & Nishiyama 1997](https://doi.org/10.2977/prims/1195145146), *Solvability of Equations for Motion of a Vortex Filament with or without Axial Flow*; [Sulem & Sulem 2004](https://doi.org/10.1007/b98958), *The Nonlinear Schrödinger Equation: Self-Focusing and Wave Collapse*


### Periodic 1D Free Schr\"odinger Group, Cubic NLS Nonlinearity, and Tame Sobolev Estimates

`PaperLib.Analysis.VortexFilament.PeriodicSchrodingerGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/VortexFilament/PeriodicSchrodingerGroup.lean) · 35 public theorems · 5 definitions · 1,088 lines

Pointwise complex conjugation `conjSobolev`, the unitary free Schr\"odinger group `schrodingerGroup` on the periodic Sobolev scale $H^s(\mathbb{T}_L; \mathbb{C})$ ($L > 0$), the focusing cubic NLS nonlinearity `cubicNLSRHS`, tame product and cubic Sobolev estimates for $s \ge 1$, and the scalar 1D periodic Gagliardo--Nirenberg inequality on $H^1(\mathbb{T}_L; \mathbb{C})$. All results are proved under standard Lean axioms.

**Main declarations**

- **Complex conjugation**: `VortexFilament.conjSobolev`, `VortexFilament.toContinuousMap_conjSobolev`, `VortexFilament.conjSobolev_mul`.
- **Free Schr\"odinger group**: `VortexFilament.schrodingerGroup`, `VortexFilament.continuous_schrodingerGroup`, `VortexFilament.hasDerivAt_inclusion_schrodingerGroup`.
- **Focusing cubic nonlinearity and tame estimates**: `VortexFilament.cubicNLSRHS`, `VortexFilament.toContinuousMap_cubicNLSRHS`, `VortexFilament.norm_cubicNLSRHS_sub_le`, `VortexFilament.tame_norm_mul_le`, `VortexFilament.tame_norm_cubicNLSRHS_le`.
- **Scalar $L^2$/$L^4$ identities and 1D Gagliardo--Nirenberg**: `VortexFilament.intervalIntegral_norm_toContinuousMap_scalar_sq`, `VortexFilament.intervalIntegral_norm_toContinuousMap_scalar_pow_four`, `VortexFilament.norm_toContinuousMap_scalar_sq_le`.

**Sources**: [Cazenave 2003](https://doi.org/10.1090/cln/010), *Semilinear Schrödinger Equations*; [Bourgain 1993](https://doi.org/10.1007/bf01895688), *Fourier transform restriction phenomena for certain lattice subsets and applications to nonlinear evolution equations*; [Linares & Ponce 2014](https://doi.org/10.1007/978-1-4939-2181-2), *Introduction to Nonlinear Dispersive Equations*; [Sulem & Sulem 2004](https://doi.org/10.1007/b98958), *The Nonlinear Schrödinger Equation: Self-Focusing and Wave Collapse*; [Katznelson 2004](https://doi.org/10.1017/cbo9781139165372), *An Introduction to Harmonic Analysis*


### Periodic Sobolev Bilinear Operations, Unit-Sphere Curves, and 1D Interpolation

`PaperLib.Analysis.VortexFilament.PeriodicSobolevTools` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/VortexFilament/PeriodicSobolevTools.lean) · 53 public theorems · 10 definitions · 1,168 lines

Pointwise $\mathbb{C}$-bilinear dot product `dotPeriodic` and scalar multiplication `smulPeriodic` on `TauCeti.CircleSobolev`, real-periodic scalar Sobolev functions `IsRealPeriodicScalar`, unit-sphere periodic curves `IsUnitSpherePeriodicCurve`, the $H^1 \times H^0 \to H^0$ cross product `crossH1H0`, 1D periodic Gagliardo--Nirenberg and midpoint Sobolev interpolation inequalities, and the Volterra integral Gr\"onwall inequality.

**Main declarations**

- **Pointwise bilinear algebra and real scalars**: `VortexFilament.dotC3`, `VortexFilament.smulC3`, `VortexFilament.IsRealPeriodicScalar`, `VortexFilament.realRepScalar`, `VortexFilament.dotPeriodic`, `VortexFilament.smulPeriodic`, `VortexFilament.derivative_dotPeriodic`, `VortexFilament.derivative_smulPeriodic`.
- **Unit-sphere periodic curves and $H^1 \times H^0 \to H^0$ cross product**: `VortexFilament.IsUnitSpherePeriodicCurve`, `VortexFilament.isUnitSpherePeriodicCurve_derivative_iff_isArclengthPeriodicCurve`, `VortexFilament.dotPeriodic_self_eq_one_iff`, `VortexFilament.crossH1H0`.
- **1D periodic Gagliardo--Nirenberg, Sobolev interpolation, and Volterra Gr\"onwall**: `VortexFilament.norm_toContinuousMap_sq_le_of_coeff_zero`, `VortexFilament.l2Norm_deriv_sq_le`, `VortexFilament.norm_inclusion_midpoint_sq_le`, `VortexFilament.norm_inclusion_h2_pow_four_le`, `VortexFilament.volterra_le_exp`.

**Sources**: [Katznelson 2004](https://doi.org/10.1017/cbo9781139165372), *An Introduction to Harmonic Analysis*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Taylor 2010](https://doi.org/10.1007/978-1-4419-7055-8), *Partial Differential Equations I*; [Bourgain 1993](https://doi.org/10.1007/bf01895688), *Fourier transform restriction phenomena for certain lattice subsets and applications to nonlinear evolution equations*; [Cazenave 2003](https://doi.org/10.1090/cln/010), *Semilinear Schrödinger Equations*


### Self-Similar Hasimoto Profiles and Binormal Flow Corners

`PaperLib.Analysis.VortexFilament.SelfSimilarProfiles` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/VortexFilament/SelfSimilarProfiles.lean) · 68 public theorems · 17 definitions · 1,352 lines

Flags: 8 formalization caveats

Global existence and uniqueness of the self-similar Hasimoto orthonormal frame $(P_a, Q_a)$ for every curvature parameter $a \in \mathbb{R}$ via Picard–Lindelöf theory, conservation of orientation and parity symmetries, two-sided asymptotic corner limits $(A_a^\pm, B_a^\pm)$, the integrated self-similar vortex filament $\chi_a(t, x)$ solving the Da Rios binormal flow $\chi_t = \chi_x \wedge \chi_{xx}$ for $t \neq 0$ and converging to the polygonal corner $\chi_a(0, x) = x A_a^{\mathrm{sgn}(x)}$ as $t \to 0^+$, together with low-frequency perturbation sharpness counterexamples.

**Main declarations**

- **Self-similar NLS calculus and sharpness**: `VortexFilament.normSq_selfSimilarNLS`, `VortexFilament.hasDerivAt_selfSimilarNLS_x`, `VortexFilament.hasDerivAt_deriv_selfSimilarNLS_x`, `VortexFilament.hasDerivAt_selfSimilarNLS_t`, `VortexFilament.linearSchrodinger_selfSimilarNLS`, `VortexFilament.satisfiesSelfSimilarGaugeNLS_selfSimilarNLS`, `VortexFilament.exists_memLp_two_not_memSpaceX`, `VortexFilament.not_satisfiesHasimotoSpaceSystem_const_one`.
- **Global self-similar Hasimoto frame $(P_a, Q_a)$**: `VortexFilament.selfSimilarP`, `VortexFilament.selfSimilarQ`, `VortexFilament.selfSimilarP_zero`, `VortexFilament.selfSimilarQ_zero`, `VortexFilament.hasDerivAt_selfSimilarP`, `VortexFilament.hasDerivAt_selfSimilarQ`, `VortexFilament.satisfiesHasimotoSpaceSystem_selfSimilarP_Q`, `VortexFilament.selfSimilarPQ_unique`, `VortexFilament.isOrientedOrthonormalFrame_selfSimilarP_Q`, `VortexFilament.selfSimilarP_zero_param`, `VortexFilament.selfSimilarQ_zero_param`.
- **Corner limits, spacetime frame, and binormal flow curve**: `VortexFilament.selfSimilarAsymptoticTangentPlus`, `VortexFilament.selfSimilarAsymptoticTangentMinus`, `VortexFilament.selfSimilarAsymptoticNormalPlus`, `VortexFilament.selfSimilarAsymptoticNormalMinus`, `VortexFilament.selfSimilarFrameT`, `VortexFilament.selfSimilarFrameN`, `VortexFilament.selfSimilarModulatedTrace`, `VortexFilament.selfSimilarCornerCurve`, `VortexFilament.not_differentiableAt_selfSimilarCornerCurve_zero`, `VortexFilament.selfSimilarProfileG`, `VortexFilament.selfSimilarCurve`, `VortexFilament.isArclengthParametrized_selfSimilarCurve_of_pos`, `VortexFilament.satisfiesBinormalFlow_selfSimilarCurve_of_pos`, `VortexFilament.tendsto_selfSimilarCurve_zero_right`.

**Sources**: [Sulem & Sulem 2004](https://doi.org/10.1007/b98958), *The Nonlinear Schrödinger Equation: Self-Focusing and Wave Collapse*; [Gutiérrez, Rivas & Vega 2003](https://doi.org/10.1081/pde-120021181), *Formation of Singularities and Self-Similar Vortex Motion Under the Localized Induction Approximation*; [Banica & Vega 2008](https://doi.org/10.1007/s00220-008-0682-3), *On the Stability of a Singular Vortex Dynamics*; [Banica & Vega 2011](https://doi.org/10.4171/jems/300), *Scattering for 1D cubic NLS and singular vortex dynamics*; [Banica & Vega 2013](https://doi.org/10.1007/s00205-013-0660-6), *Stability of the Self-similar Dynamics of a Vortex Filament*


### Gutiérrez–Rivas–Vega Corner Law and Singular Scattering Realizations

`PaperLib.Analysis.VortexFilament.SingularScattering` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/VortexFilament/SingularScattering.lean) · 31 public theorems · 3 definitions · 938 lines

Unconditional proofs under standard Lean axioms of the Gutiérrez–Rivas–Vega self-similar corner cosine formula and its orthogonal-equivariant corner jump norm corollaries, forward-Cauchy small-time $L^2$ radiation predicates, $H^1$ $L^2$-Plancherel identities, base-case realizations, and hypothesis-sharpness counterexamples for the self-similar vortex filament:

1. **Gutiérrez–Rivas–Vega self-similar corner cosine formula** (`grv_selfSimilar_corner_cosine`, proved under standard Lean axioms via the Cornu–Bloch $SU(2)$ spinor propagator and Weber parabolic-cylinder integral asymptotics): $A_{a, 1}^+ = e^{-\pi a^2 / 2}$ for every curvature parameter $a \in \mathbb{R}$.
2. **Forward-Cauchy $O(t^{1/4 - \gamma - \delta})$ small-time $L^2$ radiation predicate** (`HasForwardCauchyL2SmallTimeScatteringBound`) and its unconditional comparison and self-similar profile realization lemmas.
3. **Corner jump Euclidean norms and non-differentiability** (`norm_toLp_selfSimilarAsymptoticTangent_sub`, `norm_toLp_selfSimilarAsymptoticNormal_sub`, `norm_toLp_mulVec_selfSimilarAsymptoticTangent_sub`, `norm_toLp_mulVecComplex_selfSimilarAsymptoticNormal_sub`, `norm_toLp_selfSimilarAsymptoticTangent_sub_lt`, `norm_toLp_mulVec_selfSimilarAsymptoticTangent_sub_lt`, `selfSimilarAsymptoticTangentPlus_ne_minus`, `selfSimilarAsymptoticNormalPlus_ne_minus`, `not_differentiableAt_selfSimilarCurve_zero_of_ne_zero`).
4. **Unconditional $H^1$ $L^2$-Plancherel identities, algebraic reductions, base-case realizations, and sharpness**: `aestronglyMeasurable_pdeFourierL2`, `integrable_norm_pdeFourierL2_sq`, `integral_norm_pdeFourierL2_sq`, `pdeFourierL2_deriv_ae_eq`, `integrable_one_add_sq_mul_norm_pdeFourierL2_sq`, `integral_one_add_sq_mul_norm_pdeFourierL2_sq`, `integrable_norm_pdeFourierL2_div_two`, `integral_norm_pdeFourierL2_div_two_le`, `norm_toLp_selfSimilarAsymptoticTangent_sub_eq_of_first`, `norm_toLp_selfSimilarAsymptoticNormal_sub_eq_of_first`, `grv_selfSimilar_corner_cosine_zero`, `exists_wave_operator_realization_at_zero`, `exists_selfSimilar_scattering_realization`, `exists_not_mem_orthogonalGroup_norm_ne`, `not_isWeightedSobolevH4_const_one`.

**Main definitions**

- `VortexFilament.HasForwardCauchyL2SmallTimeScatteringBound`: forward-Cauchy $O(t^{1/4 - \gamma - \delta})$ small-time $L^2$ scattering bound around the self-similar profile.

**Main results**

- **Gutiérrez–Rivas–Vega corner cosine law and jump norms**: `VortexFilament.grv_selfSimilar_corner_cosine`, `VortexFilament.norm_toLp_selfSimilarAsymptoticTangent_sub`, `VortexFilament.norm_toLp_selfSimilarAsymptoticNormal_sub`, `VortexFilament.norm_toLp_mulVec_selfSimilarAsymptoticTangent_sub`, `VortexFilament.norm_toLp_mulVecComplex_selfSimilarAsymptoticNormal_sub`, `VortexFilament.norm_toLp_selfSimilarAsymptoticTangent_sub_lt`, `VortexFilament.norm_toLp_mulVec_selfSimilarAsymptoticTangent_sub_lt`, `VortexFilament.selfSimilarAsymptoticTangentPlus_ne_minus`, `VortexFilament.selfSimilarAsymptoticNormalPlus_ne_minus`, `VortexFilament.not_differentiableAt_selfSimilarCurve_zero_of_ne_zero`.
- **Forward-Cauchy small-time $L^2$ scattering reductions**: `VortexFilament.hasForwardCauchyL2SmallTimeScatteringBound_iff`, `VortexFilament.HasNormalizedL2SmallTimeScatteringBound.to_hasForwardCauchy`, `VortexFilament.hasForwardCauchyL2SmallTimeScatteringBound_selfSimilarNLS`.
- **$H^1$ $L^2$-Plancherel, reductions, realizations, and sharpness**: `VortexFilament.aestronglyMeasurable_pdeFourierL2`, `VortexFilament.integrable_norm_pdeFourierL2_sq`, `VortexFilament.integral_norm_pdeFourierL2_sq`, `VortexFilament.pdeFourierL2_deriv_ae_eq`, `VortexFilament.integrable_one_add_sq_mul_norm_pdeFourierL2_sq`, `VortexFilament.integral_one_add_sq_mul_norm_pdeFourierL2_sq`, `VortexFilament.integrable_norm_pdeFourierL2_div_two`, `VortexFilament.integral_norm_pdeFourierL2_div_two_le`, `VortexFilament.norm_toLp_selfSimilarAsymptoticTangent_sub_eq_of_first`, `VortexFilament.norm_toLp_selfSimilarAsymptoticNormal_sub_eq_of_first`, `VortexFilament.grv_selfSimilar_corner_cosine_zero`, `VortexFilament.norm_toLp_selfSimilarAsymptoticTangent_sub_zero`, `VortexFilament.norm_toLp_selfSimilarAsymptoticNormal_sub_zero`, `VortexFilament.exists_wave_operator_realization_at_zero`, `VortexFilament.exists_selfSimilar_scattering_realization`, `VortexFilament.exists_not_mem_orthogonalGroup_norm_ne`, `VortexFilament.not_isSobolevH1_const_one`, `VortexFilament.not_isWeightedSobolevH4_const_one`.

**Sources**: [Cazenave 2003](https://doi.org/10.1090/cln/010), *Semilinear Schrödinger Equations*; [Gutiérrez, Rivas & Vega 2003](https://doi.org/10.1081/pde-120021181), *Formation of Singularities and Self-Similar Vortex Motion Under the Localized Induction Approximation*; [Banica & Vega 2011](https://doi.org/10.4171/jems/300), *Scattering for 1D cubic NLS and singular vortex dynamics*; [Banica & Vega 2015](https://doi.org/10.24033/asens.2273), *The initial value problem for the Binormal Flow with rough data*; [Banica & Vega 2008](https://doi.org/10.1007/s00220-008-0682-3), *On the Stability of a Singular Vortex Dynamics*; [Banica & Vega 2013](https://doi.org/10.1007/s00205-013-0660-6), *Stability of the Self-similar Dynamics of a Vortex Filament*


### Sobolev Spaces, Perturbation Spaces, and Distributional Derivative Fourier Transforms

`PaperLib.Analysis.VortexFilament.SobolevSpaces` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/VortexFilament/SobolevSpaces.lean) · 124 public theorems · 31 definitions · 1,369 lines

Flags: 9 formalization caveats

Spatial Fourier transforms in partial differential equations convention, classical 1D Sobolev spaces $H^1(\mathbb{R})$ through $H^4(\mathbb{R})$, the weighted scattering space $H^{4,2}(\mathbb{R})$, low-frequency Fourier perturbation spaces $X^\gamma$ and $Y^{\gamma,\delta}$, the self-similar gauge-modulated cubic nonlinear Schrödinger equation and pseudo-conformal lens transform, and the canonical distributional spatial-derivative Fourier transform uniting origin jumps with symmetric improper oscillatory integrals.

**Main declarations**

- **Spatial Fourier transform and classical / weighted 1D Sobolev spaces**: `VortexFilament.spatialFourierTransform`, `VortexFilament.integrable_of_integrable_one_add_sq_mul_norm_sq`, `VortexFilament.integral_norm_le_sqrt_pi_mul_sqrt`, `VortexFilament.integrable_comp_div_two_of_integrable_one_add_sq_mul_norm_sq`, `VortexFilament.integral_norm_comp_div_two_le`, `VortexFilament.IsSobolevH1`, `VortexFilament.IsSobolevH2`, `VortexFilament.IsSobolevH3`, `VortexFilament.IsSobolevH4`, `VortexFilament.IsWeightedSobolevH4`, `VortexFilament.weightedSobolevH4Norm`.
- **Self-similar gauge NLS, perturbation spaces, and small-time scattering**: `VortexFilament.selfSimilarGaugeNLSResidual`, `VortexFilament.SatisfiesSelfSimilarGaugeNLS`, `VortexFilament.selfSimilarNLS`, `VortexFilament.pdeFourierL2`, `VortexFilament.weightedLowFreqFourierL2`, `VortexFilament.spaceXNorm`, `VortexFilament.MemSpaceX`, `VortexFilament.spaceYTimeSliceNorm`, `VortexFilament.MemSpaceY`, `VortexFilament.pseudoConformalNLS`, `VortexFilament.memLp_conj`, `VortexFilament.correctedScatteringTerm`, `VortexFilament.normalizedL2ScatteringTerm`, `VortexFilament.normalizedScatteringTerm`, `VortexFilament.HasCorrectedSmallTimeScatteringBound`, `VortexFilament.HasNormalizedL2SmallTimeScatteringBound`, `VortexFilament.HasNormalizedSmallTimeScatteringBound`.
- **Symmetric improper integrals and distributional derivative Fourier transform**: `VortexFilament.realVecFourierTransform`, `VortexFilament.complexVecFourierTransform`, `VortexFilament.HasImproperIntegral`, `VortexFilament.improperIntegral`, `VortexFilament.originJump`, `VortexFilament.improperFourierIntegral`, `VortexFilament.distributionalDerivFourier`, `VortexFilament.realDistributionalDerivFourier`, `VortexFilament.distributionalDerivFourier_eq_I_mul_complexVecFourierTransform`, `VortexFilament.aestronglyMeasurable_distributionalDerivFourier_of_continuousAt`.

**Sources**: [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Banica & Vega 2011](https://doi.org/10.4171/jems/300), *Scattering for 1D cubic NLS and singular vortex dynamics*; [Banica & Vega 2015](https://doi.org/10.24033/asens.2273), *The initial value problem for the Binormal Flow with rough data*; [Cazenave 2003](https://doi.org/10.1090/cln/010), *Semilinear Schrödinger Equations*


