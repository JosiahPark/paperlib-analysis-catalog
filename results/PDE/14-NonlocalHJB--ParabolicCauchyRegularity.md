# PDE — NonlocalHJB – ParabolicCauchyRegularity

Area `PaperLib.Analysis.PDE` of DeepMind's PaperLib: 1,823 modules, 47,452 public theorems, 9,470 definitions. This file is part 14 of 21 (95 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `NonlocalHJB/ErgodicSolution` | 11 | Stationary Ergodic Nonlocal Hamilton–Jacobi–Bellman Solutions |
| `NonlocalHJB/LevyOperator` | 48 | Pure-Jump Lévy Integro-Differential Operators and Confining Drifts |
| `NonlocalHJB/MeanFieldGame` | 62 | Hamiltonians, Mean-Field Couplings, and Nonlocal Mean Field Game Systems |
| `NonlocalHJB/ParabolicSpaces` | 38 | Parabolic Domain Cylinders, Weighted Function Spaces, Duality, and Radial Cutoffs |
| `NonlocalHJB/ViscositySolution` | 33 | Viscosity and Classical Solutions for Parabolic Nonlocal Hamilton–Jacobi–Bellman Equations |
| `NonlocalPorousMedium/AsymptoticRate` | 50 | Fractional Fast Diffusion Asymptotic Profiles and Optimal Convergence Rate Conjecture |
| `NonlocalPorousMedium/ExpTimeMollifier` | 66 | Exponential Time Mollifiers and Convex-Primitive ODE Bounds |
| `NonlocalPorousMedium/MultiplicativeSobolev` | 40 | Multiplicative Fractional Sobolev Inequalities and Cutoff Localization |
| `NonlocalPorousMedium/PowerNonlinearity` | 150 | Signed Power Nonlinearities, Convex Energy Primitives, and Cozzi Commutators |
| `NonlocalPorousMedium/TailSpace` | 68 | Open Cubes, Smooth Cutoffs, Tail Spaces, and Nonlocal Jump Isoperimetry |
| `NonlocalPorousMedium/TimeTrapezoid` | 16 | Trapezoidal Time Cutoffs and Caccioppoli Passage Lower Bounds |
| `NonlocalPropagation/Barrier` | 1 | Subadditive Slow-Growth Barriers for Lévy Tails |
| `NonlocalPropagation/Cauchy` | 25 | Semicontinuous Envelopes, Half-Relaxed Limits, and Perron Stability |
| `NonlocalPropagation/CauchyBarriers` | 3 | Smooth Pointwise Barriers and Antitone Short-Time Bounds |
| `NonlocalPropagation/CauchyExistence` | 6 | Cauchy Problem Existence, Uniqueness, and Perturbation Bounds |
| `NonlocalPropagation/Comparison` | 10 | Comparison Principles for Nonlocal Dispersal Viscosity Solutions |
| `NonlocalPropagation/HairTrigger` | 5 | Hair-Trigger Half-Line Invasion and Positive Traveling-Wave Speed Lower Bounds |
| `NonlocalPropagation/Kernel` | 95 | Symmetric Lévy Dispersal Kernels and Principal-Value Operators |
| `NonlocalPropagation/TravelingWave` | 7 | Monostable Nonlocal Traveling-Wave Existence and Minimal-Speed Dichotomy |
| `NonlocalPropagation/TravelingWaveLimit` | 21 | Antitone Traveling-Wave Regularity, Helly Selection, and Limit Passage |
| `NonlocalPropagation/Viscosity` | 66 | Viscosity Solutions for One-Dimensional Nonlocal Dispersal Equations |
| `NonlocalTransport/CharacteristicPicard` | 2 | Characteristic Picard Contraction and Smooth Velocity Cutoffs for Nonlocal Transport |
| `NonlocalTransport/Defs` | 32 | Nonlocal Parameter-Preserving One-Dimensional Transport: Definitions and Moment Evolution |
| `NonlocalTransport/Existence` | 4 | Existence and Uniqueness for Nonlocal Parameter-Preserving One-Dimensional Transport Equations |
| `NonlocalTransport/LiouvilleJacobian` | 5 | Liouville Determinant Formula, Change of Variables, and Jacobian PDE for 1D Transport |
| `NonlocalTransport/ParametricRegularity` | 6 | Parametric Regularity for Interval Integrals, Liouville Jacobians, and Flow Integrals |
| `NonlocalVectorCalculus` | 67 | Nonlocal Vector Calculus, Divergence Theorems, Green Identities, and Balance Laws |
| `NormalizedPLaplace/BallGehring` | 2 | Real-Valued Concentric-Ball Gehring Reverse Hölder Self-Improvement |
| `NormalizedPLaplace/Defs` | 32 | Definitions and Matrix Invariants for Normalized $p(\cdot)$-Laplace Equations |
| `NormalizedPLaplace/HessianAlgebra` | 23 | Hessian Algebra, Hessian–Gradient Inequalities, and $\sigma_2$ Power-Gradient Identities |
| `NormalizedPLaplace/RegularityPillars` | 5 | Published PDE Regularity Pillars for Regularized Normalized $p(\cdot)$-Laplace Equations |
| `NormalizedPLaplace/Sigma2Continuity` | 5 | $\sigma_2$ Cauchy–Schwarz Absorption Bounds and Weak-$L^2$ Continuity |
| `NormalizedPLaplace/Sigma2IBP` | 4 | Divergence-Structure $\sigma_2$ Integration by Parts in $W^{1,2}_{\mathrm{loc}}$ |
| `NormalizedPLaplace/SobolevPoincare` | 3 | Vector-Valued Sobolev–Poincaré Inequality on Euclidean Balls |
| `NormalizedPLaplace/Viscosity` | 18 | Regularized Operators and Crandall–Lions Viscosity Solutions for Normalized $p(\cdot)$-Laplacians |
| `NormalizedPLaplace/WeakJacobian` | 12 | Weak Jacobian Matrices, Hilbert–Schmidt Identification, and Local Sobolev Bridges |
| `ObliqueBoundaryGradient` | 11 | A Priori Gradient Bounds for Planar Drift-Diffusion Equations with Oblique Boundary Conditions |
| `ObliqueCornerAsymptotics` | 7 | Oblique-Derivative Elliptic Corner Asymptotics in the Half-Plane |
| `ObliqueCornerVekua` | 1 | Bers--Vekua Factorization and Corner Asymptotics for Pure Oblique Boundary Problems |
| `ObliquePuncturedGradient` | 1 | Punctured Half-Disk Gradient Bounds for Two-Sided Oblique Boundary Value Problems |
| `OnePhaseStefan/BarrierEstimates` | 5 | Parabolic Supersolution Barrier Estimates and Horizon Continuation for Stefan Volterra Pairs |
| `OnePhaseStefan/Defs` | 78 | One-Dimensional One-Phase Stefan Free-Boundary Problem: Domains, Fluxes, and Traveling Waves |
| `OnePhaseStefan/HeatKernelBounds` | 34 | One-Dimensional Causal Gaussian Heat Kernel Bounds and Jump Integrals |
| `OnePhaseStefan/InitialPotential` | 28 | Even Compactly Supported Initial Heat Potential for the One-Phase Stefan Problem |
| `OnePhaseStefan/LayerRepresentation` | 26 | Layer-Potential Representation, Jump Traces, and Exterior Vanishing for Volterra Pairs |
| `OnePhaseStefan/MaximumPrinciple` | 24 | Parabolic Minimum Principle, Interface Monotonicity, and Enthalpy Conservation |
| `OnePhaseStefan/MonotoneUniqueness` | 5 | Monotone Comparison, Data Regularization, and Uniqueness for the One-Phase Stefan Problem |
| `OnePhaseStefan/SingleLayerPotential` | 25 | Single-Layer Heat Potentials on Moving Curves and Unified Normal-Derivative Jump |
| `OnePhaseStefan/VolterraContraction` | 7 | Volterra Integral Operator, Square-Root Contraction Estimate, and Horizon Uniqueness |
| `OnePhaseStefan/VolterraExistence` | 2 | Uniform Step Continuation and Global Normalized Stefan Existence |
| `OnePhaseStefan/WellPosedness` | 13 | Global Classical Well-Posedness for the One-Phase Stefan Problem |
| `OrliczElliptic/BoundaryTruncation` | 23 | Stampacchia Truncations, Compact Support, and Essential Boundary Limits in `W1Phi` |
| `OrliczElliptic/DomainSpace` | 38 | Inhomogeneous Orlicz–Sobolev Spaces on Open Domains |
| `OrliczElliptic/LiebermanProfile` | 71 | Lieberman $(PC)$–$(QC)$ Orlicz Profiles and Nonlinear $g$-Laplacian Flux Vector Fields |
| `OrliczElliptic/ReifenbergFlat` | 73 | Exterior Reifenberg-Flat Domains, Conical Comparison, and Shifted Half-Ball Geometry |
| `OrnsteinUhlenbeck/Basic` | 61 | Normalized Gaussian, Gaussian Integral Identities, and Weighted Spaces `X_θ` |
| `OrnsteinUhlenbeck/Duhamel` | 27 | Gradient Smoothing and Duhamel Integrals for the Ornstein–Uhlenbeck Semigroup |
| `OrnsteinUhlenbeck/GaussianIBP` | 59 | Ornstein–Uhlenbeck Drift Operator, Gaussian Integration by Parts, and Shifted Gaussian Norms |
| `OrnsteinUhlenbeck/LambOseen` | 78 | The Two-Dimensional Lamb–Oseen Vortex, Gaussian-Weighted Spaces, and Linearized Operators |
| `OrnsteinUhlenbeck/ParabolicComparison` | 7 | Parabolic Maximum Principle and Duhamel Comparison for the Ornstein–Uhlenbeck Equation |
| `OrnsteinUhlenbeck/Semigroup` | 47 | Ornstein–Uhlenbeck Semigroup on `GaussianWeightedSpace` |
| `OrnsteinUhlenbeck/ShiftedGaussianCalculus` | 13 | Shifted-Gaussian Norm Calculus |
| `OrnsteinUhlenbeck/ShiftedGaussianCutoff` | 7 | Smooth Outer Cutoff and Large-Time Thresholds for Shifted-Gaussian Estimates |
| `OrnsteinUhlenbeck/ShiftedGaussianNorm` | 12 | Shifted Gaussian Norms $L^{q, r}_\rho$ on $\mathbb{R}^n$ |
| `OrnsteinUhlenbeck/ShiftedGaussianSemigroup` | 5 | Shifted-Gaussian Semigroup Contraction, Smoothing, and Hypercontractivity |
| `OseenEvolution/EvolutionOperator` | 44 | Generalized Oseen Evolution Operators, Duhamel Regularity Spaces, and Navier--Stokes Perturbation |
| `OseenEvolution/HelmholtzStokes` | 64 | Sobolev Spaces, Helmholtz--Weyl Decomposition, Stokes Operator, and Generalized Oseen Operator |
| `OseenEvolution/RigidLift` | 39 | Three-Dimensional Curl, Rigid-Motion Stream Potential, and Compactly Supported Solenoidal Lift |
| `OseenEvolution/RigidMotion` | 130 | Rigid-Body Kinematics, Weighted Hölder Classes, and Derivative Embedding |
| `OseenEvolution/WeightedSolenoidal` | 86 | Exterior Obstacle Geometry, Radially Weighted $L^q_\alpha$ Spaces, and Oseen Regularity Spaces |
| `OverdeterminedBallDefect` | 20 | Ball Defect Functional, Fractional Normal Derivatives, and Classical Ball Torsion |
| `OverdeterminedHarmonic` | 17 | Overdetermined Annular Harmonic Boundary Value Problems |
| `OverdeterminedSerrinStability` | 5 | Quantitative Stability for Classical Serrin and Parallel-Surface Overdetermined PDEs |
| `PLaplaceHarnack/Caccioppoli` | 6 | Power Caccioppoli, Logarithmic BMO, and Crossover Estimates for the `p`-Laplacian |
| `PLaplaceHarnack/IterationCore` | 6 | Moser Iteration Core, Subcritical Sobolev Embedding, and Affine Rescaling for the $p$-Laplacian |
| `PLaplaceHarnack/MoserIteration` | 6 | Moser Iteration and Unit-Ball Normalized Serrin Harnack Inequality for the `p`-Laplacian |
| `ParabolicBMO/Basic` | 65 | Symmetric Parabolic Cylinders and Parabolic BMO Spaces |
| `ParabolicBMO/DampedPropagator` | 3 | Chapman–Kolmogorov Semigroup Identity and Mild-Solution Representation |
| `ParabolicBMO/InteriorEstimate` | 10 | Scale-Invariant Interior $L^p \to L^\infty$ Parabolic Estimates |
| `ParabolicBMO/JohnNirenberg` | 19 | The Parabolic John–Nirenberg Inequality |
| `ParabolicBMO/ParabolicRegularity` | 21 | Classical $C^{2,1}$ Parabolic Regularity and Interior Heat Constant |
| `ParabolicBMO/PropagatorPositivity` | 4 | Positivity and Free-Heat Domination for Linear Parabolic Potential Propagators |
| `ParabolicBMO/PropagatorSeries` | 22 | Volterra Dyson Series for Linear Parabolic Potential Propagators |
| `ParabolicBMO/UnitCylinderEstimate` | 1 | Unit Backward-Cylinder $L^p \to L^\infty$ Parabolic Estimate |
| `ParabolicBackstepping/Basic` | 77 | Domains, Function Spaces, and PDE Carriers for 1D Parabolic Backstepping |
| `ParabolicBackstepping/BesselKernel` | 23 | Explicit Modified Bessel Backstepping Kernel |
| `ParabolicBackstepping/Stabilization` | 5 | Explicit Backstepping Modes, Base-Case Stabilization, and Sharpness |
| `ParabolicCapacity/CriticalCutoffs` | 24 | Critical Logarithmic Radial Cutoffs for Parabolic Capacity |
| `ParabolicCapacity/Cutoffs` | 71 | Rescaled Time and Subcritical Radial Spatial Cutoffs for Parabolic Capacity |
| `ParabolicCapacity/Defs` | 73 | Local `Lᵖ` Spaces, Parabolic Test Functions, and Capacity Functionals |
| `ParabolicCapacity/Estimate` | 8 | Parabolic Capacity A Priori Estimate, Factorization, and Steady-State Bridge |
| `ParabolicCapacity/Nonexistence` | 4 | Positive-Mass Nonexistence for Global Weak Semilinear Heat Solutions |
| `ParabolicCapacity/Witnesses` | 40 | Positive and Negative Global Weak-Solution Witnesses for Semilinear Heat Equations |
| `ParabolicCauchyRegularity/LiYauHarnack` | 19 | Li–Yau Differential and Path-Integrated Parabolic Harnack Inequalities |
| `ParabolicCauchyRegularity/SemigroupSmoothing` | 19 | Instantaneous Parabolic Hölder Smoothing of the Heat Semigroup |

### Stationary Ergodic Nonlocal Hamilton–Jacobi–Bellman Solutions

`PaperLib.Analysis.PDE.NonlocalHJB.ErgodicSolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/NonlocalHJB/ErgodicSolution.lean) · 11 public theorems · 4 definitions · 305 lines

This module defines viscosity and classical solution predicates for stationary ergodic nonlocal Hamilton–Jacobi–Bellman equations driven by pure-jump Lévy operators on real Hilbert spaces: \[ \lambda - \mathcal{L} u(x) + H(x, D u(x)) + \langle b(x), D u(x) \rangle = f(x) \qquad (x \in E), \] together with unfolding equations (`_def`, `_iff`), positive constant-function sanity checks, and a negative constant-function sharpness witness.

**Public declarations** (extracted from source; the module docstring lists none)

`IsNonlocalErgodicHJBSubsolution`, `isNonlocalErgodicHJBSubsolution_def`, `isNonlocalErgodicHJBSubsolution_iff`, `IsNonlocalErgodicHJBSupersolution`, `isNonlocalErgodicHJBSupersolution_def`, `isNonlocalErgodicHJBSupersolution_iff`, `IsNonlocalErgodicHJBSolution`, `isNonlocalErgodicHJBSolution_def`, `isNonlocalErgodicHJBSolution_iff`, `IsNonlocalErgodicHJBClassicalSolution`, `isNonlocalErgodicHJBClassicalSolution_def`, `isNonlocalErgodicHJBClassicalSolution_iff`, `isNonlocalErgodicHJBSolution_const`, `isNonlocalErgodicHJBClassicalSolution_const`, `not_isNonlocalErgodicHJBSolution_const_of_ne`

**Sources**: [Fleming & Soner 2006](https://doi.org/10.1007/0-387-31071-1), *Controlled Markov Processes and Viscosity Solutions*; [Bardi & Capuzzo-Dolcetta 1997](https://doi.org/10.1007/978-0-8176-4755-1), *Optimal Control and Viscosity Solutions of Hamilton-Jacobi-Bellman Equations*; [Barles & Imbert 2007](https://doi.org/10.1016/j.anihpc.2007.02.007), *Second-order elliptic integro-differential equations: viscosity solutions' theory revisited*; [Alvarez & Tourin 1996](https://doi.org/10.1016/s0294-1449(16)30106-8), *Viscosity solutions of nonlinear integro-differential equations*; [Crandall, Ishii & Lions 1992](https://doi.org/10.1090/s0273-0979-1992-00266-5), *User’s guide to viscosity solutions of second order partial differential equations*


### Pure-Jump Lévy Integro-Differential Operators and Confining Drifts

`PaperLib.Analysis.PDE.NonlocalHJB.LevyOperator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/NonlocalHJB/LevyOperator.lean) · 48 public theorems · 12 definitions · 679 lines

This module develops foundational analytical objects for nonlocal elliptic and parabolic Hamilton–Jacobi–Bellman equations driven by pure-jump Lévy operators and confining drifts on real inner product spaces and Euclidean spaces:

1. **Pure-jump Lévy operators**: the compensated jump integrand `levyIntegrand`, the $r$-splitting `levyOperatorSmall` + `levyOperatorLarge` = `levyOperatorAt`, `levyOperator`, linearity, and maximum-principle monotonicity.
2. **Fractional Lévy measures**: `IsFractionalLevyMeasure`, `IsSubcriticalFractionalLevyMeasure`, the canonical witness `fractionalLaplacianMeasure`, positivity `1 ≤ c`, zero mass at `0`, and the Lévy integrability theorem `IsFractionalLevyMeasure.isLevyMeasure`.
3. **Confining and dissipative drifts**: `IsConfiningDrift`, `IsLocallyLipschitzDrift`, `IsOutwardConfiningDrift`, `IsOneSidedRegularDrift`, continuity, radial coercivity, outward confinement, one-sided regularity, and the Ornstein–Uhlenbeck witness `x ↦ α • x`.

**Public declarations** (extracted from source; the module docstring lists none)

`levyIntegrand`, `levyIntegrand_def`, `levyIntegrand_apply`, `levyIntegrand_zero`, `levyIntegrand_const`, `levyIntegrand_add`, `levyIntegrand_smul`, `levyIntegrand_neg`, `levyOperatorSmall`, `levyOperatorSmall_def`, `levyOperatorLarge`, `levyOperatorLarge_def`, `levyOperatorAt`, `levyOperatorAt_def`, `levyOperator`, `levyOperator_def`, `levyOperatorAt_eq_small_add_large`, `levyOperatorAt_zero`, `levyOperatorAt_const`, `levyOperatorAt_add`, `levyOperatorAt_smul`, `levyOperatorSmall_const`, `levyOperatorLarge_const`, `levyOperatorSmall_add`, `levyOperatorLarge_add`, `levyOperatorLarge_mono_of_sub_le`, `levyOperatorAt_mono_of_sub_le`, `IsFractionalLevyMeasure`, `isFractionalLevyMeasure_def`, `isFractionalLevyMeasure_iff`, `IsSubcriticalFractionalLevyMeasure`, `isSubcriticalFractionalLevyMeasure_def`, `isSubcriticalFractionalLevyMeasure_iff`, `IsFractionalLevyMeasure.one_le_const`, `IsFractionalLevyMeasure.measure_singleton_zero`, `fractionalLaplacianMeasure`, `fractionalLaplacianMeasure_def`, `isFractionalLevyMeasure_fractionalLaplacianMeasure`, `isSubcriticalFractionalLevyMeasure_fractionalLaplacianMeasure`, `IsFractionalLevyMeasure.isLevyMeasure` …

**Sources**: [Bucur & Valdinoci 2016](https://doi.org/10.1007/978-3-319-28739-3), *Nonlocal Diffusion and Applications*; [Fleming & Soner 2006](https://doi.org/10.1007/0-387-31071-1), *Controlled Markov Processes and Viscosity Solutions*; [Barles & Imbert 2007](https://doi.org/10.1016/j.anihpc.2007.02.007), *Second-order elliptic integro-differential equations: viscosity solutions' theory revisited*; [Jakobsen & Karlsen 2006](https://doi.org/10.1007/s00030-005-0031-6), *A “maximum principle for semicontinuous functions” applicable to integro-partial differential equations*; [Caffarelli & Silvestre 2009](https://doi.org/10.1002/cpa.20274), *Regularity theory for fully nonlinear integro-differential equations*


### Hamiltonians, Mean-Field Couplings, and Nonlocal Mean Field Game Systems

`PaperLib.Analysis.PDE.NonlocalHJB.MeanFieldGame` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/NonlocalHJB/MeanFieldGame.lean) · 62 public theorems · 19 definitions · 1,418 lines

This module provides reusable, universe-polymorphic definitions and foundational properties for nonlocal Mean Field Game (MFG) systems driven by pure-jump Lévy operators on real Hilbert spaces:

1. **Hamiltonian growth, Lipschitz, convexity, and higher-regularity predicates**: `HasLinearGrowthHamiltonian`, `IsMomentumLipschitzHamiltonian`, `IsStateLipschitzHamiltonian`, `IsLocallyUniformlyConvexHamiltonian`, and `IsC3LocallyBoundedHamiltonian`, together with the smooth pseudo-Huber Hamiltonian `pseudoHuberHamiltonian` satisfying all five properties and the negative witness `not_hasLinearGrowthHamiltonian_norm_sq`.
2. **Mean-field coupling predicates and separable witness**: Lasry–Lions monotonicity (`IsLasryLionsMonotone`), bounded-Lipschitz continuity with respect to the Kantorovich–Rubinstein / bounded-Lipschitz metric (`IsBoundedLipschitzCoupling`), and weighted total variation Lipschitz regularity (`IsWeightedTVRegularCoupling`), together with the separable mean-field coupling `separableCoupling`, the smooth bounded test profile `invOneAddNormSq`, and the negative monotonicity witness `not_isLasryLionsMonotone_neg_separableCoupling_invOneAddNormSq`.
3. **Nonlocal Fokker–Planck duality solutions**: weak-$*$ continuous measure-valued curves (`IsWeakStarContinuousMeasureCurve`), evolutionary duality solutions (`IsNonlocalFokkerPlanckSolution`, `IsNonlocalFokkerPlanckProbSolution`), and stationary duality solutions (`IsNonlocalStationaryFokkerPlanckSolution`, `IsNonlocalStationaryFokkerPlanckProbSolution`).
4. **Evolutionary and stationary ergodic nonlocal MFG systems**: `IsNonlocalEvolutionaryMFGSolution` and `IsNonlocalErgodicMFGSolution`.

**Public declarations** (extracted from source; the module docstring lists none)

`HasLinearGrowthHamiltonian`, `hasLinearGrowthHamiltonian_def`, `hasLinearGrowthHamiltonian_iff`, `IsMomentumLipschitzHamiltonian`, `isMomentumLipschitzHamiltonian_def`, `isMomentumLipschitzHamiltonian_iff`, `IsStateLipschitzHamiltonian`, `isStateLipschitzHamiltonian_def`, `isStateLipschitzHamiltonian_iff`, `IsLocallyUniformlyConvexHamiltonian`, `isLocallyUniformlyConvexHamiltonian_def`, `isLocallyUniformlyConvexHamiltonian_iff`, `IsC3LocallyBoundedHamiltonian`, `isC3LocallyBoundedHamiltonian_def`, `isC3LocallyBoundedHamiltonian_iff`, `pseudoHuberHamiltonian`, `pseudoHuberHamiltonian_def`, `pseudoHuberHamiltonian_apply`, `hasLinearGrowthHamiltonian_pseudoHuberHamiltonian`, `isMomentumLipschitzHamiltonian_pseudoHuberHamiltonian`, `isStateLipschitzHamiltonian_pseudoHuberHamiltonian`, `isLocallyUniformlyConvexHamiltonian_pseudoHuberHamiltonian`, `isC3LocallyBoundedHamiltonian_pseudoHuberHamiltonian`, `not_hasLinearGrowthHamiltonian_norm_sq`, `IsLasryLionsMonotone`, `isLasryLionsMonotone_def`, `isLasryLionsMonotone_iff`, `isLasryLionsMonotone_zero`, `IsBoundedLipschitzCoupling`, `isBoundedLipschitzCoupling_def`, `isBoundedLipschitzCoupling_iff`, `IsBoundedLipschitzCoupling.abs_le`, `IsBoundedLipschitzCoupling.abs_sub_le`, `isBoundedLipschitzCoupling_zero`, `IsWeightedTVRegularCoupling`, `isWeightedTVRegularCoupling_def`, `isWeightedTVRegularCoupling_iff`, `isWeightedTVRegularCoupling_zero`, `separableCoupling`, `separableCoupling_def` …

**Sources**: [Fleming & Soner 2006](https://doi.org/10.1007/0-387-31071-1), *Controlled Markov Processes and Viscosity Solutions*; [Bardi & Capuzzo-Dolcetta 1997](https://doi.org/10.1007/978-0-8176-4755-1), *Optimal Control and Viscosity Solutions of Hamilton-Jacobi-Bellman Equations*; [Lasry & Lions 2007](https://doi.org/10.1007/s11537-007-0657-8), *Mean field games*; [Barles & Imbert 2007](https://doi.org/10.1016/j.anihpc.2007.02.007), *Second-order elliptic integro-differential equations: viscosity solutions' theory revisited*


### Parabolic Domain Cylinders, Weighted Function Spaces, Duality, and Radial Cutoffs

`PaperLib.Analysis.PDE.NonlocalHJB.ParabolicSpaces` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/NonlocalHJB/ParabolicSpaces.lean) · 38 public theorems · 10 definitions · 572 lines

This module provides reusable analytical infrastructure for nonlocal parabolic PDEs on normed and real Hilbert spaces:

1. **Zero-mass weighted oscillation duality**: `NonlocalPDE.abs_signedIntegral_le_weightedOscSeminorm_mul_weightedTVNorm` bounds the signed pairing `|∫ u dm|` of a zero-mass signed measure `m` against a function `u` of finite `w`-oscillation by `weightedOscSeminorm w u * m.weightedTVNorm w`.
2. **Parabolic domain cylinders and test neighborhoods**: `parabolicCylinder`, `closedParabolicCylinder`, and `parabolicTestNbhd`, with openness and inclusion lemmas.
3. **Bounded continuous and Lipschitz–Sobolev function spaces**: `IsBoundedContinuousOn`, `MemW1Infty`, `MemW2Infty`, `MemW1InftyLoc`, and `MemW2InftyLoc`, together with inclusion, continuity, constant-function, and non-membership witnesses.
4. **Smooth radial cutoffs**: `IsSmoothCutoff` and the constructive existence theorem `exists_isSmoothCutoff`.

**Public declarations** (extracted from source; the module docstring lists none)

`abs_signedIntegral_le_weightedOscSeminorm_mul_weightedTVNorm`, `parabolicCylinder`, `parabolicCylinder_def`, `mem_parabolicCylinder_iff`, `closedParabolicCylinder`, `closedParabolicCylinder_def`, `mem_closedParabolicCylinder_iff`, `parabolicCylinder_subset_closedParabolicCylinder`, `parabolicTestNbhd`, `parabolicTestNbhd_def`, `mem_parabolicTestNbhd_iff`, `isOpen_parabolicTestNbhd`, `mem_parabolicTestNbhd_self`, `parabolicTestNbhd_subset_parabolicCylinder`, `IsBoundedContinuousOn`, `isBoundedContinuousOn_def`, `isBoundedContinuousOn_iff`, `isBoundedContinuousOn_const`, `MemW1Infty`, `memW1Infty_def`, `memW1Infty_iff`, `MemW2Infty`, `memW2Infty_def`, `memW2Infty_iff`, `MemW1InftyLoc`, `memW1InftyLoc_def`, `memW1InftyLoc_iff`, `MemW2InftyLoc`, `memW2InftyLoc_def`, `memW2InftyLoc_iff`, `MemW2Infty.memW1Infty`, `MemW1Infty.memW1InftyLoc`, `MemW2Infty.memW2InftyLoc`, `MemW1Infty.continuous`, `MemW1InftyLoc.continuous`, `memW1Infty_const`, `memW2Infty_const`, `not_memW1Infty_id`, `IsSmoothCutoff`, `isSmoothCutoff_def` …

**Sources**: [Fleming & Soner 2006](https://doi.org/10.1007/0-387-31071-1), *Controlled Markov Processes and Viscosity Solutions*; [Lieberman 1996](https://doi.org/10.1142/3302), *Second Order Parabolic Differential Equations*; [Jakobsen & Karlsen 2006](https://doi.org/10.1007/s00030-005-0031-6), *A “maximum principle for semicontinuous functions” applicable to integro-partial differential equations*; [Barles & Imbert 2007](https://doi.org/10.1016/j.anihpc.2007.02.007), *Second-order elliptic integro-differential equations: viscosity solutions' theory revisited*


### Viscosity and Classical Solutions for Parabolic Nonlocal Hamilton–Jacobi–Bellman Equations

`PaperLib.Analysis.PDE.NonlocalHJB.ViscositySolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/NonlocalHJB/ViscositySolution.lean) · 33 public theorems · 14 definitions · 917 lines

This module develops foundational viscosity and classical solution predicates for parabolic nonlocal Hamilton–Jacobi–Bellman (HJB) equations driven by pure-jump Lévy operators on real Hilbert spaces:

1. **Parabolic nonlocal HJB viscosity and classical solutions**: forward nonlinear parabolic HJB (`∂_t u - ℒ u + H(x, Du) + ⟨b(x), Du⟩ = f(t, x)`), backward nonlinear parabolic HJB (`-∂_t u - ℒ u + H(x, Du) + ⟨b(x), Du⟩ = f(t, x)`), backward linear time-dependent drift parabolic equations (`-∂_t u - ℒ u + ⟨B(t, x), Du⟩ = f(t, x)`), classical solutions, and the exact time-reversal equivalence `isNonlocalBackwardParabolicHJBClassicalSolution_iff_timeReverse`.
2. **Constant-function viscosity sanity checks and sharpness**: verification that constant functions are viscosity solutions of the forward parabolic, backward parabolic, and backward linear nonlocal equations whenever the zero-gradient equation holds, and a negative sharpness witness when it fails.

**Public declarations** (extracted from source; the module docstring lists none)

`IsNonlocalParabolicHJBSubsolution`, `isNonlocalParabolicHJBSubsolution_def`, `isNonlocalParabolicHJBSubsolution_iff`, `IsNonlocalParabolicHJBSupersolution`, `isNonlocalParabolicHJBSupersolution_def`, `isNonlocalParabolicHJBSupersolution_iff`, `IsNonlocalParabolicHJBSolution`, `isNonlocalParabolicHJBSolution_def`, `isNonlocalParabolicHJBSolution_iff`, `IsNonlocalParabolicHJBIVPSolution`, `isNonlocalParabolicHJBIVPSolution_def`, `isNonlocalParabolicHJBIVPSolution_iff`, `IsNonlocalBackwardParabolicHJBSubsolution`, `isNonlocalBackwardParabolicHJBSubsolution_def`, `isNonlocalBackwardParabolicHJBSubsolution_iff`, `IsNonlocalBackwardParabolicHJBSupersolution`, `isNonlocalBackwardParabolicHJBSupersolution_def`, `isNonlocalBackwardParabolicHJBSupersolution_iff`, `IsNonlocalBackwardParabolicHJBSolution`, `isNonlocalBackwardParabolicHJBSolution_def`, `isNonlocalBackwardParabolicHJBSolution_iff`, `IsNonlocalBackwardParabolicHJBTerminalSolution`, `isNonlocalBackwardParabolicHJBTerminalSolution_def`, `isNonlocalBackwardParabolicHJBTerminalSolution_iff`, `IsNonlocalBackwardLinearSubsolution`, `isNonlocalBackwardLinearSubsolution_def`, `isNonlocalBackwardLinearSubsolution_iff`, `IsNonlocalBackwardLinearSupersolution`, `isNonlocalBackwardLinearSupersolution_def`, `isNonlocalBackwardLinearSupersolution_iff`, `IsNonlocalBackwardLinearSolution`, `isNonlocalBackwardLinearSolution_def`, `isNonlocalBackwardLinearSolution_iff`, `IsNonlocalBackwardLinearTerminalSolution`, `isNonlocalBackwardLinearTerminalSolution_def`, `isNonlocalBackwardLinearTerminalSolution_iff`, `IsNonlocalParabolicHJBClassicalSolution`, `isNonlocalParabolicHJBClassicalSolution_def`, `isNonlocalParabolicHJBClassicalSolution_iff`, `IsNonlocalBackwardParabolicHJBClassicalSolution` …

**Sources**: [Bardi & Capuzzo-Dolcetta 1997](https://doi.org/10.1007/978-0-8176-4755-1), *Optimal Control and Viscosity Solutions of Hamilton-Jacobi-Bellman Equations*; [Fleming & Soner 2006](https://doi.org/10.1007/0-387-31071-1), *Controlled Markov Processes and Viscosity Solutions*; [Crandall, Ishii & Lions 1992](https://doi.org/10.1090/s0273-0979-1992-00266-5), *User’s guide to viscosity solutions of second order partial differential equations*; [Barles & Imbert 2007](https://doi.org/10.1016/j.anihpc.2007.02.007), *Second-order elliptic integro-differential equations: viscosity solutions' theory revisited*; [Jakobsen & Karlsen 2006](https://doi.org/10.1007/s00030-005-0031-6), *A “maximum principle for semicontinuous functions” applicable to integro-partial differential equations*; [Alvarez & Tourin 1996](https://doi.org/10.1016/s0294-1449(16)30106-8), *Viscosity solutions of nonlinear integro-differential equations*


### Fractional Fast Diffusion Asymptotic Profiles and Optimal Convergence Rate Conjecture

`PaperLib.Analysis.PDE.NonlocalPorousMedium.AsymptoticRate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/NonlocalPorousMedium/AsymptoticRate.lean) · 50 public theorems · 10 definitions · 1,317 lines

Flags: states conjecture(s)

For a finite-dimensional real inner product space `E`, fractional differentiation order `0 < θ < 1`, nonempty bounded open domain `Ω : Set E`, subcritical fast-diffusion exponent `q > 2` (with `q < RealFracSobolev.critExp E θ` when `2 * θ < Module.finrank ℝ E`), and extinction time `tStar > 0` (`λ_q := (q - 1) / (q - 2)`), this module formalizes the stationary fractional Lane–Emden–Fowler asymptotic profile problem, its weighted linearization, the weak fast-diffusion flow and its logarithmic time-rescaled counterpart, and the canonical open conjecture predicting the sharp exponential convergence rate toward nondegenerate profiles (Hivert–Salin 2024; cf. Bonforte–Figalli 2021 and Akagi 2023 for the local case `θ = 1`):

1. **Logarithmic extinction-time rescaling (`rescaleTime`, `rescaleFactor`, `rescaledFlow`)**: `rescaleTime tStar s = tStar * (1 - Real.exp (-s / tStar))` maps `[0, ∞)` monotonically onto `[0, tStar)` with inverse `s = tStar * log (tStar / (tStar - t))`, and `rescaleFactor q tStar s = Real.exp (s / ((q - 2) * tStar)) = (1 - t / tStar) ^ (-1 / (q - 2))` rescales `u : ℝ → FractionalSobolev.tildeSubmodule E θ Ω` via `rescaledFlow q tStar u s = rescaleFactor q tStar s • u (rescaleTime tStar s)`.
2. **Stationary Lane–Emden profiles, nondegeneracy, and weighted eigenvalues**:
- `IsFractionalLaneEmdenProfile q tStar φ`: weak positive solution in `tildeSubmodule E θ Ω` to `(-Δ)^θ φ = (λ_q / tStar) * φ ^ (q - 1)` on `Ω`.
- `IsNondegenerateFractionalProfile q tStar φ`: triviality of the kernel of the linearized operator `ℒ_{φ,θ} h = (-Δ)^θ h - (q - 1) * (λ_q / tStar) * φ ^ (q - 2) * h`.
- `IsFractionalWeightedEigenvalue q tStar φ ν`: weak eigenpair condition `ℒ_{φ,θ} h = ν * φ ^ (q - 2) * h` for a nonzero `h : tildeSubmodule E θ Ω`.
3. **Weak fast-diffusion flows, rescaled flows, and separation-of-variables profiles**: `IsFastDiffusionWeakFlow` and `IsRescaledFastDiffusionFlow` formulate the Cauchy–Dirichlet evolution `∂_t (porosityPhi (q - 1) (u t)) + (-Δ)^θ (u t) = 0` and its rescaled form via `TauCeti.HasWeakLineDerivOn` in time against spatial test functions in `tildeSubmodule E θ Ω`. Every `IsFastDiffusionWeakFlow` maps under `rescaledFlow` to an `IsRescaledFastDiffusionFlow`, and every Lane–Emden profile `φ` generates both a stationary rescaled flow and an explicit separation-of-variables solution `sepVarFlow q tStar φ`.
4. **Canonical open conjecture (`FractionalFastDiffusionOptimalRateConjecture`)**: pure `Prop` statement (under standard Lean axioms; no `axiom`, `opaque`, or `megatheorem`) asserting exponential convergence `‖(rescaledFlow q tStar u s).1 - φ.1‖ ≤ C * Real.exp (-(ν₀ / (q - 1)) * s)` whenever the rescaled flow converges in `RealFracSobolev E θ` to a nondegenerate profile `φ` with smallest positive weighted eigenvalue `ν₀ > 0`.
5. **Unconditional theorems (under standard Lean axioms)**: `isFractionalWeightedEigenvalue_first`, `isNondegenerateFractionalProfile_iff_not_eigenvalue_zero`, `memLp_of_subcritical`, `integrableOn_abs_rpow_of_subcritical`, `integrableOn_weighted_triple_of_subcritical`, `fracSeminormSq_eq_of_isFractionalLaneEmdenProfile`, and `IsFractionalLaneEmdenProfile.pos_fracSeminormSq_and_integral`.

**Main declarations**

- `PaperLib.NonlocalPorousMedium.rescaleTime`, `PaperLib.NonlocalPorousMedium.rescaleFactor`, `PaperLib.NonlocalPorousMedium.rescaledFlow`, `PaperLib.NonlocalPorousMedium.sepVarFlow`: logarithmic extinction-time rescaling and separation-of-variables flow.
- `PaperLib.NonlocalPorousMedium.IsFractionalLaneEmdenProfile`, `PaperLib.NonlocalPorousMedium.IsNondegenerateFractionalProfile`, `PaperLib.NonlocalPorousMedium.IsFractionalWeightedEigenvalue`: stationary fractional Lane–Emden profiles, nondegeneracy, and weighted linearized eigenvalues.
- `PaperLib.NonlocalPorousMedium.IsFastDiffusionWeakFlow`, `PaperLib.NonlocalPorousMedium.IsRescaledFastDiffusionFlow`, `PaperLib.NonlocalPorousMedium.IsFastDiffusionWeakFlow.isRescaledFastDiffusionFlow`, `PaperLib.NonlocalPorousMedium.IsFractionalLaneEmdenProfile.sepVarFlow_isFastDiffusionWeakFlow`: weak fast-diffusion flows, rescaling theorem, and separation-of-variables witness.
- `PaperLib.NonlocalPorousMedium.isFractionalWeightedEigenvalue_first`, `PaperLib.NonlocalPorousMedium.isNondegenerateFractionalProfile_iff_not_eigenvalue_zero`, `PaperLib.NonlocalPorousMedium.fracSeminormSq_eq_of_isFractionalLaneEmdenProfile`, `PaperLib.NonlocalPorousMedium.IsFractionalLaneEmdenProfile.pos_fracSeminormSq_and_integral`: unconditional spectral, integrability, and energy identities.
- `PaperLib.NonlocalPorousMedium.FractionalFastDiffusionOptimalRateConjecture`, `PaperLib.NonlocalPorousMedium.FractionalFastDiffusionOptimalRateConjecture.optimal_rate_decay`: canonical open conjecture and conditional decay projection.

**Sources**: [Vázquez 2006](https://doi.org/10.1093/acprof:oso/9780199202973.001.0001), *Smoothing and Decay Estimates for Nonlinear Diffusion Equations*; [Vázquez 2006](https://doi.org/10.1093/acprof:oso/9780198569039.001.0001), *The Porous Medium Equation: Mathematical Theory*; [Bonforte, Sire & Vázquez 2015](https://doi.org/10.3934/dcds.2015.35.5725), *Existence, uniqueness and asymptotic behaviour for fractional porous medium equations on bounded domains*; [Bonforte & Figalli 2020](https://doi.org/10.1002/cpa.21887), *Sharp Extinction Rates for Fast Diffusion Equations on Generic Bounded Domains*; [Bonforte & Vázquez 2013](https://doi.org/10.1016/j.aim.2013.09.018), *Quantitative local and global a priori estimates for fractional nonlinear diffusion equations*


### Exponential Time Mollifiers and Convex-Primitive ODE Bounds

`PaperLib.Analysis.PDE.NonlocalPorousMedium.ExpTimeMollifier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/NonlocalPorousMedium/ExpTimeMollifier.lean) · 66 public theorems · 2 definitions · 1,314 lines

For `(a, b) ⊆ ℝ` (`a < b`) and scale `h > 0`, this module develops the Liao–Naumann forward and backward exponential time mollifiers (`expTimeMollifier` and `expTimeMollifierBack`), their exact first-order ODE and FTC identities, adjoint duality and zero-boundary integration by parts, `L¹` and `L²` contractions and `h → 0⁺` convergence, and the convex-primitive Jensen and Lipschitz-cutoff time-derivative bounds underlying parabolic and nonlocal porous-medium Caccioppoli inequalities.

**Main declarations**

- `PaperLib.PDE.expTimeMollifier`, `PaperLib.PDE.expTimeMollifierBack`: forward and backward exponential time mollifiers on `(a, b)`.
- `PaperLib.PDE.hasDerivAt_expTimeMollifier`, `PaperLib.PDE.expTimeMollifier_sub_eq_integral`: pointwise, a.e., and FTC first-order ODE identities (and `expTimeMollifierBack` twins).
- `PaperLib.PDE.integral_mul_expTimeMollifierBack_eq`: adjoint duality and zero-boundary IBP.
- `PaperLib.PDE.tendsto_expTimeMollifier_nhds`: `L¹`/`L²` contractions and `h → 0⁺` convergence.
- `PaperLib.PDE.apply_expTimeMollifier_le`, `PaperLib.PDE.neg_integral_deriv_mul_le_of_lipschitzOnWith`: convex-primitive Jensen and compactly supported Lipschitz time-cutoff bounds.

**Sources**: [Vázquez 2006](https://doi.org/10.1093/acprof:oso/9780198569039.001.0001), *The Porous Medium Equation: Mathematical Theory*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Liao 2021](https://doi.org/10.1016/j.matpur.2021.01.008), *Regularity of weak supersolutions to elliptic and parabolic equations: Lower semicontinuity and pointwise behavior*; [de Pablo, Quirós, Rodríguez & Vázquez 2012](https://doi.org/10.1002/cpa.21408), *A General Fractional Porous Medium Equation*


### Multiplicative Fractional Sobolev Inequalities and Cutoff Localization

`PaperLib.Analysis.PDE.NonlocalPorousMedium.MultiplicativeSobolev` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/NonlocalPorousMedium/MultiplicativeSobolev.lean) · 40 public theorems · 3 definitions · 1,498 lines

For fractional order `0 < s < 1` on `EuclideanSpace ℝ (Fin n)`, this module develops (under standard Lean axioms) the local and zero-exterior Gagliardo fractional Sobolev spaces `W^{s,2}(U)` and `W^{s,2}_0(U)`, their exact Fourier--Gagliardo identification with `PaperLib.RealFracSobolev (EuclideanSpace ℝ (Fin n)) s`, the homogeneous full-space Gagliardo critical Sobolev inequality, parabolic multiplicative fractional Sobolev embeddings in both full-space and zero-exterior `U`-restricted forms (`L^2`-in-time-sup and `L^1`-in-time-sup regimes), interior product-cutoff localization bounds, and a general sharpness counterexample for strictly interior `K_ρ(x₀) × K_ρ(x₀)` Gagliardo energies (`n ≥ 2`, `0 < s < 1`, and `0 < s < 1 / 2` for `MemFracSobolevZero`).

**Main declarations**

- `PaperLib.PDE.gagliardoEnergyOn`, `PaperLib.PDE.MemFracSobolevOn`, `PaperLib.PDE.MemFracSobolevZero`: Gagliardo double `lintegral` energy on `U × U`, local fractional Sobolev predicate `W^{s,2}(U)`, zero-exterior predicate `W^{s,2}_0(U)`, and `1`-Lipschitz level-truncation contractions.
- `PaperLib.PDE.gagliardoEnergyOn_univ_eq_gagliardoLIntegral`, `PaperLib.PDE.exists_realFracSobolev_of_memFracSobolevOn_univ`, `PaperLib.PDE.exists_lintegral_critExp_le_gagliardoEnergyOn_univ`: Fourier--Gagliardo bridge to `PaperLib.RealFracSobolev` and homogeneous fractional Sobolev inequality (`n ≥ 2`, `0 < s < 1`).
- `PaperLib.PDE.exists_parabolic_multiplicative_sobolev_l2`, `PaperLib.PDE.exists_parabolic_multiplicative_sobolev_l2_toReal`, `PaperLib.PDE.exists_parabolic_multiplicative_sobolev_l2_of_memFracSobolevZero`, `PaperLib.PDE.exists_parabolic_multiplicative_sobolev_l2_of_memFracSobolevZero_toReal`, `PaperLib.PDE.exists_parabolic_multiplicative_sobolev_l1`, `PaperLib.PDE.exists_parabolic_multiplicative_sobolev_l1_toReal`, `PaperLib.PDE.exists_parabolic_multiplicative_sobolev_l1_of_memFracSobolevZero`, `PaperLib.PDE.exists_parabolic_multiplicative_sobolev_l1_of_memFracSobolevZero_toReal`: parabolic multiplicative fractional Sobolev inequalities (`2(n + 2s)/n` and `2(n + s)/n`) in full-space and `MemFracSobolevZero s U` / `U`-restricted forms (`ℝ≥0∞` and `toReal`).
- `PaperLib.PDE.exists_gagliardoEnergyOn_univ_mul_cutoff_le`, `PaperLib.PDE.exists_gagliardoEnergyOn_univ_mul_cutoff_le_gagliardoEnergyOn`: product-with-cutoff full-space Gagliardo localization estimates (sharp `min (ψ x ^ 2) (ψ y ^ 2)` form and `gagliardoEnergyOn s K v` corollary).
- `PaperLib.PDE.gagliardoEnergyOn_indicator_openCube_eq_zero`, `PaperLib.PDE.gagliardoEnergyOn_univ_indicator_openCube_lt_top`, `PaperLib.PDE.memFracSobolevZero_indicator_openCube`, `PaperLib.PDE.restricted_gagliardo_counterexample`: general sharpness counterexample on `openCube x₀ ρ` (`n ≥ 2`, `0 < s < 1`, `x₀ ∈ ℝ^n`, `ρ > 0`; and `MemFracSobolevZero` membership for `0 < s < 1 / 2`) refuting strictly interior `K × K` Sobolev and parabolic multiplicative inequalities without exterior or lower-order terms.

**Sources**: [Bucur & Valdinoci 2016](https://doi.org/10.1007/978-3-319-28739-3), *Nonlocal Diffusion and Applications*; [Vázquez 2006](https://doi.org/10.1093/acprof:oso/9780198569039.001.0001), *The Porous Medium Equation: Mathematical Theory*; [Di Nezza, Palatucci & Valdinoci 2011](https://doi.org/10.1016/j.bulsci.2011.12.004), *Hitchhiker's guide to the fractional Sobolev spaces*; [Cozzi 2017](https://doi.org/10.1016/j.jfa.2017.02.016), *Regularity results and Harnack inequalities for minimizers and solutions of nonlocal problems: A unified approach via fractional De Giorgi classes*; [Di Castro, Kuusi & Palatucci 2015](https://doi.org/10.1016/j.anihpc.2015.04.003), *Local behavior of fractional p-minimizers*


### Signed Power Nonlinearities, Convex Energy Primitives, and Cozzi Commutators

`PaperLib.Analysis.PDE.NonlocalPorousMedium.PowerNonlinearity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/NonlocalPorousMedium/PowerNonlinearity.lean) · 150 public theorems · 8 definitions · 1,499 lines

Pointwise analytical and algebraic foundations for the signed power nonlinearity `porosityPhi m x = |x| ^ (m - 1) * x` (`m > 0`) governing nonlocal porous medium (`m > 1`) and fast diffusion (`0 < m < 1`) equations:

1. **Signed power nonlinearity (`porosityPhi`)**: oddness, multiplicativity, sign and modulus laws, strict monotonicity, continuity, differentiability (`x ≠ 0 ∨ 1 ≤ m`), `C¹` regularity on `{0}ᶜ` (and on `ℝ` when `1 ≤ m`), inversion `porosityPhi m⁻¹ (porosityPhi m x) = x`, order isomorphism `porosityPhiOrderIso`, and homeomorphism `porosityPhiHomeomorph`.
2. **Level truncations (`posTrunc`, `negTrunc`) and two-sided algebraic monotonicity**: explicit constant `porosityEquivConst m ≥ 1` comparing `(porosityPhi m a - porosityPhi m b) * (a - b)` with `(|a| + |b|) ^ (m - 1) * (a - b) ^ 2`, mean-value Lipschitz bounds, non-degenerate lower Lipschitz bounds on `[-M, M]` and minimum-weight bounds for `0 < m ≤ 1`, and sharp Hölder truncation bounds (`2 ^ (1 - m)` globally and `1` on one-sided levels).
3. **Convex energy primitives (`porosityPrimitivePos`, `porosityPrimitiveNeg`)**: half-line vanishing, strict positivity, reflection duality, derivatives, convexity subgradient bounds, level-comparison lower bounds, two-sided polynomial equivalence bounds, and `(m + 1)`-power upper bounds for `0 < m ≤ 1`.
4. **Cozzi algebraic kernel inequalities and truncated coercivity**: nonnegativity of truncated power products, quadratic and nonlinear Cozzi commutators, nonlocal tail bounds, and all four clamped level coercivity estimates for `max · L` and `min · (-L)` (`L ≥ 0`).

**Main declarations**

- `PaperLib.PDE.porosityPhi`, `PaperLib.PDE.porosityPhiOrderIso`, `PaperLib.PDE.porosityPhiHomeomorph`: signed power nonlinearity and its order isomorphism `ℝ ≃o ℝ` and homeomorphism `ℝ ≃ₜ ℝ` for `0 < m`.
- `PaperLib.PDE.posTrunc`, `PaperLib.PDE.negTrunc`: positive and negative level-truncation operators.
- `PaperLib.PDE.porosityEquivConst`, `PaperLib.PDE.exists_porosityPhi_monotone_equiv`: explicit two-sided algebraic monotonicity constant and equivalence theorem.
- `PaperLib.PDE.porosityPrimitivePos`, `PaperLib.PDE.porosityPrimitiveNeg`, `PaperLib.PDE.exists_porosityPrimitive_equiv`: convex energy primitives and their two-sided polynomial equivalence theorem.
- `PaperLib.PDE.cozzi_quadratic_porosityPhi_posTrunc`, `PaperLib.PDE.cozzi_nonlinear_posTrunc_of_one_le`, `PaperLib.PDE.cozzi_nonlinear_posTrunc_of_le_one` (and `negTrunc` twins): Cozzi commutators.
- `PaperLib.PDE.truncated_coercivity_max_posTrunc`, `PaperLib.PDE.truncated_coercivity_max_negTrunc`, `PaperLib.PDE.truncated_coercivity_min_posTrunc`, `PaperLib.PDE.truncated_coercivity_min_negTrunc`: clamped level coercivity inequalities.

**Sources**: [Vázquez 2006](https://doi.org/10.1093/acprof:oso/9780198569039.001.0001), *The Porous Medium Equation: Mathematical Theory*; [Vázquez 2006](https://doi.org/10.1093/acprof:oso/9780199202973.001.0001), *Smoothing and Decay Estimates for Nonlinear Diffusion Equations*; [de Pablo, Quirós, Rodríguez & Vázquez 2010](https://doi.org/10.1016/j.aim.2010.07.017), *A fractional porous medium equation*; [de Pablo, Quirós, Rodríguez & Vázquez 2012](https://doi.org/10.1002/cpa.21408), *A General Fractional Porous Medium Equation*; [Cozzi 2017](https://doi.org/10.1016/j.jfa.2017.02.016), *Regularity results and Harnack inequalities for minimizers and solutions of nonlocal problems: A unified approach via fractional De Giorgi classes*


### Open Cubes, Smooth Cutoffs, Tail Spaces, and Nonlocal Jump Isoperimetry

`PaperLib.Analysis.PDE.NonlocalPorousMedium.TailSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/NonlocalPorousMedium/TailSpace.lean) · 68 public theorems · 10 definitions · 1,396 lines

Flags: 1 formalization caveat

Foundational geometric and measure-theoretic infrastructure on `EuclideanSpace ℝ (Fin n)` for nonlocal porous medium and fast diffusion equations: open coordinate `ℓ^∞`-cubes, exterior and near-diagonal fractional power integrals, smooth spatial cube and temporal cutoffs, nonlocal tail spaces and functionals with geometric annulus telescoping bounds, and the nonlocal De Giorgi isoperimetric jump inequality.

**Main declarations**

- `PaperLib.PDE.openCube`: open coordinate `ℓ^∞`-cube centered at `x₀` with half-sidelength `ρ`.
- `PaperLib.PDE.smoothCubeCutoff`, `PaperLib.PDE.smoothTimeCutoff`: smooth spatial cube and temporal cutoff functions with explicit Lipschitz and derivative bounds.
- `PaperLib.PDE.MemTailSpace`, `PaperLib.PDE.MemParabolicTailSpace`: spatial and parabolic nonlocal tail spaces on `EuclideanSpace ℝ (Fin n)`.
- `PaperLib.PDE.nonlocalTailPow`, `PaperLib.PDE.nonlocalTail`: space-time nonlocal tail functionals.
- `PaperLib.PDE.exists_nonlocalTailPow_geometric_telescoping`: geometric annulus telescoping bound for `nonlocalTailPow` across dyadic/geometric cube scales and levels.
- `PaperLib.PDE.mul_measure_openCube_le_lintegral_jump`, `PaperLib.PDE.mul_volume_real_openCube_le_jump`: nonlocal De Giorgi isoperimetric jump inequality.

**Sources**: [Bucur & Valdinoci 2016](https://doi.org/10.1007/978-3-319-28739-3), *Nonlocal Diffusion and Applications*; [Vázquez 2006](https://doi.org/10.1093/acprof:oso/9780198569039.001.0001), *The Porous Medium Equation: Mathematical Theory*; [Di Castro, Kuusi & Palatucci 2014](https://doi.org/10.1016/j.jfa.2014.05.023), *Nonlocal Harnack inequalities*; [Di Castro, Kuusi & Palatucci 2015](https://doi.org/10.1016/j.anihpc.2015.04.003), *Local behavior of fractional p-minimizers*; [Cozzi 2017](https://doi.org/10.1016/j.jfa.2017.02.016), *Regularity results and Harnack inequalities for minimizers and solutions of nonlocal problems: A unified approach via fractional De Giorgi classes*


### Trapezoidal Time Cutoffs and Caccioppoli Passage Lower Bounds

`PaperLib.Analysis.PDE.NonlocalPorousMedium.TimeTrapezoid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/NonlocalPorousMedium/TimeTrapezoid.lean) · 16 public theorems · 1 definitions · 535 lines

Piecewise-linear trapezoidal time cutoffs `timeTrapezoid t₁ t₂ ε` supported in `[t₁ - ε, t₂ + ε]` and the combined `h → 0⁺`, `ε → 0⁺` Caccioppoli convex-primitive lower bounds (`sub_sub_integral_deriv_mul_le`, `sub_le_of_timeTrapezoid_eventually_le`) at continuity points `t₁ < t₂` on `(a, b)`.

**Main declarations**

- `PaperLib.PDE.timeTrapezoid`: piecewise-linear trapezoid time cutoff supported on `[t₁ - ε, t₂ + ε]`, equal to `1` on `[t₁, t₂]`.
- `PaperLib.PDE.tendsto_neg_integral_deriv_mul_timeTrapezoid`: `ε → 0⁺` limit of the trapezoid-weighted derivative integral at continuity points `t₁ < t₂`.
- `PaperLib.PDE.sub_sub_integral_deriv_mul_le_of_tendsto`, `PaperLib.PDE.sub_sub_integral_deriv_mul_le`, `PaperLib.PDE.sub_le_of_timeTrapezoid_eventually_le`: combined `h → 0⁺` and `ε → 0⁺` Caccioppoli convex-primitive lower bounds.

**Sources**: [Vázquez 2006](https://doi.org/10.1093/acprof:oso/9780198569039.001.0001), *The Porous Medium Equation: Mathematical Theory*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [de Pablo, Quirós, Rodríguez & Vázquez 2012](https://doi.org/10.1002/cpa.21408), *A General Fractional Porous Medium Equation*; [Liao 2021](https://doi.org/10.1016/j.matpur.2021.01.008), *Regularity of weak supersolutions to elliptic and parabolic equations: Lower semicontinuity and pointwise behavior*


### Subadditive Slow-Growth Barriers for Lévy Tails

`PaperLib.Analysis.PDE.NonlocalPropagation.Barrier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/NonlocalPropagation/Barrier.lean) · 1 public theorems · 2 definitions · 546 lines

Construction of smooth even coercive subadditive slow-growth barriers $\psi \in C^\infty(\mathbb{R})$ adapted to arbitrary symmetric nonnegative Lévy jump kernels $J \colon \mathbb{R} \to [0, \infty)$. Summing dyadic-tail translates $\chi(\sqrt{1 + x^2} - R_n)$ of a smooth transition function along rapidly growing radii $R_n$ chosen so that $\int_{|y| \ge R_n - 1} J(y)\,\mathrm{d}y \le 2^{-n}$ yields a globally Lipschitz barrier with bounded second derivative, subadditivity up to $+1$, uniformly bounded principal-value dispersal $|\mathcal{D}_J[\psi](x)| \le C_J$, and uniformly integrable outer tail increments $\int_{|y| \ge 1} |\psi(x - y) - \psi(x)| J(y)\,\mathrm{d}y \le C_J$.

**Main declarations**

- `NonlocalPropagation.exists_subadditive_levy_barrier`: smooth even coercive subadditive slow-growth barrier $\psi \in C^\infty(\mathbb{R})$ with bounded first and second derivatives, uniform principal-value dispersal bound, and uniform outer tail variation bound.

**Sources**: [Bucur & Valdinoci 2016](https://doi.org/10.1007/978-3-319-28739-3), *Nonlocal Diffusion and Applications*; [Andreu-Vaillo, Mazón, Rossi & Toledo-Melero 2010](https://doi.org/10.1090/surv/165), *Nonlocal Diffusion Problems*; [Cabré & Roquejoffre 2013](https://doi.org/10.1007/s00220-013-1682-5), *The Influence of Fractional Diffusion in Fisher-KPP Equations*; [Berestycki, Coville & Vo 2015](https://doi.org/10.1007/s00285-015-0911-2), *Persistence criteria for populations with non-local dispersion*


### Semicontinuous Envelopes, Half-Relaxed Limits, and Perron Stability

`PaperLib.Analysis.PDE.NonlocalPropagation.Cauchy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/NonlocalPropagation/Cauchy.lean) · 25 public theorems · 4 definitions · 1,060 lines

Flags: 4 formalization caveats

Upper and lower semicontinuous envelopes on $[0, T] \times \mathbb{R}$, Barles--Imbert half-relaxed limits, half-relaxed limit stability, and Perron supremum and infimum stability for one-dimensional nonlocal reaction-dispersal equations $\partial_t u - \mathcal{D}_J[u] - \tilde{f}(u) = 0$ with symmetric nonnegative Lévy kernel $J$ and continuous reaction $f$ on $[0, 1]$.

**Main declarations**

- `NonlocalPropagation.uscEnvelopeOn`, `NonlocalPropagation.lscEnvelopeOn`: upper and lower semicontinuous envelopes on $[0, T] \times \mathbb{R}$ and their order, uniform bound, semicontinuity, and continuity characterizations.
- `NonlocalPropagation.limsupStar`, `NonlocalPropagation.liminfStar`: upper and lower half-relaxed limits of uniformly bounded sequences on $[0, T] \times \mathbb{R}$ and their bound and semicontinuity properties.
- `NonlocalPropagation.isNonlocalViscositySubsol_limsupStar`, `NonlocalPropagation.isNonlocalViscositySupersol_liminfStar`: half-relaxed limit stability for uniformly bounded sequences of viscosity subsolutions and supersolutions.
- `NonlocalPropagation.isNonlocalViscositySubsol_uscEnvelopeOn_sSup`, `NonlocalPropagation.isNonlocalViscositySupersol_lscEnvelopeOn_sInf`: Perron supremum and infimum stability for nonempty uniformly bounded families of viscosity subsolutions and supersolutions.

**Sources**: [Bardi & Capuzzo-Dolcetta 1997](https://doi.org/10.1007/978-0-8176-4755-1), *Optimal Control and Viscosity Solutions of Hamilton-Jacobi-Bellman Equations*; [Andreu-Vaillo, Mazón, Rossi & Toledo-Melero 2010](https://doi.org/10.1090/surv/165), *Nonlocal Diffusion Problems*; [Crandall, Ishii & Lions 1992](https://doi.org/10.1090/s0273-0979-1992-00266-5), *User’s guide to viscosity solutions of second order partial differential equations*; [Barles & Souganidis 1991](https://doi.org/10.3233/asy-1991-4305), *Convergence of approximation schemes for fully nonlinear second order equations*; [Barles & Imbert 2007](https://doi.org/10.1016/j.anihpc.2007.02.007), *Second-order elliptic integro-differential equations: viscosity solutions' theory revisited*


### Smooth Pointwise Barriers and Antitone Short-Time Bounds

`PaperLib.Analysis.PDE.NonlocalPropagation.CauchyBarriers` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/NonlocalPropagation/CauchyBarriers.lean) · 3 public theorems · 0 definitions · 374 lines

Smooth radial bowl upper and lower viscosity barriers at arbitrary spatial points and levels, together with uniform short-time two-sided shift bounds for global Barles--Imbert viscosity solutions with antitone $[0, 1]$-valued initial data for one-dimensional nonlocal reaction-dispersal equations $\partial_t u - \mathcal{D}_J[u] - \tilde{f}(u) = 0$.

**Main declarations**

- `NonlocalPropagation.smooth_upper_barrier_at`, `NonlocalPropagation.smooth_lower_barrier_at`: smooth $C^\infty_b$ radial bowl barriers at any spatial point $x_0$ and level $a \in [0, 1]$ with uniform linear growth rate $C > 0$.
- `NonlocalPropagation.IsGlobalNonlocalViscositySol.antitone_short_time_bounds`: uniform short-time two-sided shift bounds for global viscosity solutions with antitone $[0, 1]$-valued initial data.

**Sources**: [Bucur & Valdinoci 2016](https://doi.org/10.1007/978-3-319-28739-3), *Nonlocal Diffusion and Applications*; [Andreu-Vaillo, Mazón, Rossi & Toledo-Melero 2010](https://doi.org/10.1090/surv/165), *Nonlocal Diffusion Problems*; [Cabré & Roquejoffre 2013](https://doi.org/10.1007/s00220-013-1682-5), *The Influence of Fractional Diffusion in Fisher-KPP Equations*; [Mellet, Roquejoffre & Sire 2009](https://doi.org/10.3934/dcds.2010.26.303), *Generalized fronts for one-dimensional reaction-diffusion equations*


### Cauchy Problem Existence, Uniqueness, and Perturbation Bounds

`PaperLib.Analysis.PDE.NonlocalPropagation.CauchyExistence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/NonlocalPropagation/CauchyExistence.lean) · 6 public theorems · 2 definitions · 1,306 lines

Finite-horizon Perron existence via the local bump lemma, global Cauchy existence and uniqueness on $[0, \infty) \times \mathbb{R}$, exponential-Lipschitz comparison, spatial uniform continuity propagation, and monostable constant-datum growth for one-dimensional nonlocal reaction-dispersal equations $\partial_t u - \mathcal{D}_J[u] - \tilde{f}(u) = 0$ with symmetric nonnegative Lévy kernel $J$ and reaction $f$ that is Lipschitz on $[0, 1]$ with $f(0) = f(1) = 0$.

**Main declarations**

- `NonlocalPropagation.exists_nonlocalViscositySol_Icc`: finite-horizon existence of a continuous $[0, 1]$-valued viscosity solution on $[0, T] \times \mathbb{R}$ via Perron's method.
- `NonlocalPropagation.exists_isGlobalNonlocalViscositySol`, `NonlocalPropagation.existsUnique_isGlobalNonlocalViscositySol`: global Cauchy existence and uniqueness on $[0, \infty) \times \mathbb{R}$ for arbitrary continuous $u_0 \colon \mathbb{R} \to [0, 1]$.
- `NonlocalPropagation.IsGlobalNonlocalViscositySol.le_add_exp_mul`: additive exponential-Lipschitz comparison between global viscosity solutions.
- `NonlocalPropagation.IsGlobalNonlocalViscositySol.uniformContinuous_x`: propagation of spatial uniform continuity for global viscosity solutions.
- `NonlocalPropagation.IsGlobalNonlocalViscositySol.exists_const_growth_of_monostable`: uniform finite-time upward growth from constant lower bounds under monostable reactions.

**Sources**: [Andreu-Vaillo, Mazón, Rossi & Toledo-Melero 2010](https://doi.org/10.1090/surv/165), *Nonlocal Diffusion Problems*; [Bucur & Valdinoci 2016](https://doi.org/10.1007/978-3-319-28739-3), *Nonlocal Diffusion and Applications*; [Barles & Imbert 2007](https://doi.org/10.1016/j.anihpc.2007.02.007), *Second-order elliptic integro-differential equations: viscosity solutions' theory revisited*; [Cabré & Roquejoffre 2013](https://doi.org/10.1007/s00220-013-1682-5), *The Influence of Fractional Diffusion in Fisher-KPP Equations*; [Mellet, Roquejoffre & Sire 2009](https://doi.org/10.3934/dcds.2010.26.303), *Generalized fronts for one-dimensional reaction-diffusion equations*


### Comparison Principles for Nonlocal Dispersal Viscosity Solutions

`PaperLib.Analysis.PDE.NonlocalPropagation.Comparison` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/NonlocalPropagation/Comparison.lean) · 10 public theorems · 0 definitions · 1,091 lines

Parabolic comparison principles for Barles--Imbert viscosity subsolutions and supersolutions of one-dimensional nonlocal reaction-dispersal equations $\partial_t u - \mathcal{D}_J[u] - \tilde{f}(u) = 0$ associated with a symmetric nonnegative Lévy kernel $J \colon \mathbb{R} \to [0, \infty)$ and a reaction $f$ that is Lipschitz on $[0, 1]$, together with global uniqueness, order preservation, invariant range $[0, 1]$, spatial antitonicity, spatial translation invariance, and forward time-shift invariance.

**Main declarations**

- `NonlocalPropagation.nonlocal_viscosity_comparison_on`: parabolic comparison principle on any relatively open parabolic domain $\Omega \subseteq (0, T] \times \mathbb{R}$.
- `NonlocalPropagation.nonlocal_viscosity_comparison`: whole-space parabolic comparison principle on $(0, T] \times \mathbb{R}$.
- `NonlocalPropagation.IsGlobalNonlocalViscositySol.le_of_init_le`: comparison between global viscosity solutions with ordered initial data and reactions.
- `NonlocalPropagation.IsGlobalNonlocalViscositySol.unique`: uniqueness of global viscosity solutions.
- `NonlocalPropagation.IsGlobalNonlocalViscositySol.mem_Icc_zero_one`: $[0, 1]$-invariance when $f(0) = f(1) = 0$.
- `NonlocalPropagation.IsGlobalNonlocalViscositySol.translate_space`: spatial translation invariance of global viscosity solutions.
- `NonlocalPropagation.IsGlobalNonlocalViscositySol.shift_time`: forward time-shift invariance of global viscosity solutions.
- `NonlocalPropagation.IsGlobalNonlocalViscositySol.antitone_x`: preservation of spatial antitonicity.
- `NonlocalPropagation.IsGlobalNonlocalViscositySol.le_of_supersol_on`, `NonlocalPropagation.IsGlobalNonlocalViscositySol.ge_of_subsol_on`: domain comparison wrappers against viscosity supersolutions and subsolutions.

**Sources**: [Bardi & Capuzzo-Dolcetta 1997](https://doi.org/10.1007/978-0-8176-4755-1), *Optimal Control and Viscosity Solutions of Hamilton-Jacobi-Bellman Equations*; [Andreu-Vaillo, Mazón, Rossi & Toledo-Melero 2010](https://doi.org/10.1090/surv/165), *Nonlocal Diffusion Problems*; [Barles & Imbert 2007](https://doi.org/10.1016/j.anihpc.2007.02.007), *Second-order elliptic integro-differential equations: viscosity solutions' theory revisited*; [Jakobsen & Karlsen 2006](https://doi.org/10.1007/s00030-005-0031-6), *A “maximum principle for semicontinuous functions” applicable to integro-partial differential equations*; [Crandall, Ishii & Lions 1992](https://doi.org/10.1090/s0273-0979-1992-00266-5), *User’s guide to viscosity solutions of second order partial differential equations*


### Hair-Trigger Half-Line Invasion and Positive Traveling-Wave Speed Lower Bounds

`PaperLib.Analysis.PDE.NonlocalPropagation.HairTrigger` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/NonlocalPropagation/HairTrigger.lean) · 5 public theorems · 4 definitions · 1,054 lines

Hair-trigger spreading and positive minimal-speed lower bounds for global Barles--Imbert viscosity solutions of one-dimensional nonlocal monostable reaction-dispersal equations $\partial_t u - \mathcal{D}_J[u] - \tilde{f}(u) = 0$ associated with an arbitrary nontrivial symmetric nonnegative Lévy kernel $J \colon \mathbb{R} \to [0, \infty)$ (covering both integrable dispersal kernels and singular fractional-Laplacian kernels) and a monostable reaction $f$ that is Lipschitz on $[0, 1]$ with $f(0) = f(1) = 0$ and $f(s) > 0$ on $(0, 1)$ (allowing degenerate reactions with $f'(0) = 0$).

**Main declarations**

- `NonlocalPropagation.exists_halfline_boost`: leftward-drifting amplitude boost raising any positive half-line lower bound $\eta > 0$ to any target level $\lambda' \in (\eta, 1)$ in finite time.
- `NonlocalPropagation.exists_uniform_spreading_speed`: uniform positive spreading speed $c_0 > 0$ and lag $R > 0$ (depending only on $J, f, \lambda'$) preserving any half-line lower bound $\lambda' \in (0, 1)$ along moving fronts $x \le b_1 + c_0 t - R$.
- `NonlocalPropagation.exists_pos_speed_halfline_invasion`: positive-speed half-line invasion from any positive half-line lower bound $\eta > 0$ to any target level $\lambda \in (0, 1)$.
- `NonlocalPropagation.halfline_invasion`: eventual half-line invasion above any $\lambda \in (0, 1)$ on every half-line $(-\infty, X]$.
- `NonlocalPropagation.exists_pos_lower_bound_travelingWave_speed`: uniform strictly positive lower bound $c_0 > 0$ on the wave speed $c$ of every $(1 \to 0)$ traveling-wave viscosity solution $(t, x) \mapsto \varphi(x - c t)$.

**Sources**: [Volpert, Volpert, Volpert & Heyda 1994](https://doi.org/10.1090/mmono/140), *Traveling Wave Solutions of Parabolic Systems*; [Andreu-Vaillo, Mazón, Rossi & Toledo-Melero 2010](https://doi.org/10.1090/surv/165), *Nonlocal Diffusion Problems*; [Aronson & Weinberger 1978](https://doi.org/10.1016/0001-8708(78)90130-5), *Multidimensional nonlinear diffusion arising in population genetics*; [Cabré & Roquejoffre 2013](https://doi.org/10.1007/s00220-013-1682-5), *The Influence of Fractional Diffusion in Fisher-KPP Equations*; [Berestycki, Coville & Vo 2015](https://doi.org/10.1007/s00285-015-0911-2), *Persistence criteria for populations with non-local dispersion*


### Symmetric Lévy Dispersal Kernels and Principal-Value Operators

`PaperLib.Analysis.PDE.NonlocalPropagation.Kernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/NonlocalPropagation/Kernel.lean) · 95 public theorems · 8 definitions · 1,144 lines

Flags: 1 formalization caveat

One-dimensional nonlocal dispersal calculus for symmetric nonnegative Lévy jump kernels $J \colon \mathbb{R} \to [0, \infty)$ satisfying $\int_{[-1, 1]} y^2 J(y)\,\mathrm{d}y < \infty$ and $\int_{|y| \ge 1} J(y)\,\mathrm{d}y < \infty$: truncated, inner second-difference, outer tail, and principal-value operators; principal-value convergence, scale invariance, $L^1$ representations, pointwise maximum/contact principles, translation equivariance, and $C^2$ bounds; and positive and negative kernel benchmarks.

**Main declarations**

- `NonlocalPropagation.IsSymmetricLevyKernel`, `NonlocalPropagation.IsNontrivialSymmetricLevyKernel`: symmetric nonnegative Lévy kernels, $\min(y^2, 1) J(y)$ integrability, shifted-scale integrability, and positive-measure nontriviality characterizations.
- `NonlocalPropagation.nonlocalTruncOp`, `NonlocalPropagation.nonlocalInnerOp`, `NonlocalPropagation.nonlocalOuterOp`, `NonlocalPropagation.nonlocalPVOp`: truncated, inner singular, outer tail, and principal-value nonlocal dispersal operators, tail splittings, linearity, and translation equivariance.
- `NonlocalPropagation.IsSymmetricLevyKernel.tendsto_nonlocalTruncOp_nhdsGT_zero`, `NonlocalPropagation.IsSymmetricLevyKernel.nonlocalPVOp_eq_add_scale`, `NonlocalPropagation.IsSymmetricLevyKernel.nonlocalPVOp_eq_integral_of_integrable`, `NonlocalPropagation.IsSymmetricLevyKernel.nonlocalPVOp_mono_of_contact`, `NonlocalPropagation.IsSymmetricLevyKernel.abs_nonlocalPVOp_le`: principal-value limit, scale invariance, $L^1$ representation, contact-point monotonicity, and global $C^2_b$ bounds.
- `NonlocalPropagation.gaussianLevyKernel`, `NonlocalPropagation.fractionalLevyKernel`, `NonlocalPropagation.isNontrivialSymmetricLevyKernel_gaussianLevyKernel`, `NonlocalPropagation.isNontrivialSymmetricLevyKernel_fractionalLevyKernel`, `NonlocalPropagation.not_isNontrivialSymmetricLevyKernel_zero`, `NonlocalPropagation.not_isSymmetricLevyKernel_id`, `NonlocalPropagation.not_isSymmetricLevyKernel_abs_rpow_neg_three`: Gaussian and fractional ($0 < s < 1$) benchmarks alongside non-examples.

**Sources**: [Bucur & Valdinoci 2016](https://doi.org/10.1007/978-3-319-28739-3), *Nonlocal Diffusion and Applications*; [Andreu-Vaillo, Mazón, Rossi & Toledo-Melero 2010](https://doi.org/10.1090/surv/165), *Nonlocal Diffusion Problems*; [Di Nezza, Palatucci & Valdinoci 2011](https://doi.org/10.1016/j.bulsci.2011.12.004), *Hitchhiker's guide to the fractional Sobolev spaces*; [Caffarelli & Silvestre 2009](https://doi.org/10.1002/cpa.20274), *Regularity theory for fully nonlinear integro-differential equations*; [Cabré & Roquejoffre 2013](https://doi.org/10.1007/s00220-013-1682-5), *The Influence of Fractional Diffusion in Fisher-KPP Equations*


### Monostable Nonlocal Traveling-Wave Existence and Minimal-Speed Dichotomy

`PaperLib.Analysis.PDE.NonlocalPropagation.TravelingWave` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/NonlocalPropagation/TravelingWave.lean) · 7 public theorems · 2 definitions · 1,273 lines

Existence, continuity, and minimal-speed dichotomy for $(1 \to 0)$ traveling-wave viscosity solutions of one-dimensional nonlocal monostable reaction-dispersal equations $\partial_t u - \mathcal{D}_J[u] - \tilde{f}(u) = 0$ associated with an arbitrary nontrivial symmetric nonnegative Lévy kernel $J \colon \mathbb{R} \to [0, \infty)$ and a monostable reaction $f$ Lipschitz on $[0, 1]$ with $f(0) = f(1) = 0$ and $f(s) > 0$ on $(0, 1)$.

**Main declarations**

- `NonlocalPropagation.IsNonlocalTravelingWave`: definition of a $(1 \to 0)$ traveling-wave global viscosity solution $(c, \varphi)$, with `isNonlocalTravelingWave_def`, `isNonlocalTravelingWave_iff`, `IsNonlocalTravelingWave.continuous`, and `IsNonlocalTravelingWave.translate`.
- `NonlocalPropagation.isNonlocalViscositySupersol_travelingWave_of_classical`: classical-to-viscosity bridge for $C^2$ $[0, 1]$-valued traveling-wave supersolutions.
- `NonlocalPropagation.exists_monostable_travelingWave_of_supersol`: minimal-speed dichotomy and existence of antitone traveling waves for all $c \ge c^* > 0$.
- `NonlocalPropagation.exists_travelingWave_gaussian_kpp`: concrete base-case witness for the Gaussian Fisher--KPP equation.

**Sources**: [Volpert, Volpert, Volpert & Heyda 1994](https://doi.org/10.1090/mmono/140), *Traveling Wave Solutions of Parabolic Systems*; [Andreu-Vaillo, Mazón, Rossi & Toledo-Melero 2010](https://doi.org/10.1090/surv/165), *Nonlocal Diffusion Problems*; [Schumacher 1980](https://doi.org/10.1515/crll.1980.316.54), *Travelling-front solutions for integro-differential equations. I*; [Carr & Chmaj 2004](https://doi.org/10.1090/s0002-9939-04-07432-5), *Uniqueness of travelling waves for nonlocal monostable equations*; [Gui & Huan 2014](https://doi.org/10.1007/s00526-014-0785-y), *Traveling wave solutions to some reaction diffusion equations with fractional Laplacians*


### Antitone Traveling-Wave Regularity, Helly Selection, and Limit Passage

`PaperLib.Analysis.PDE.NonlocalPropagation.TravelingWaveLimit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/NonlocalPropagation/TravelingWaveLimit.lean) · 21 public theorems · 2 definitions · 802 lines

Flags: 2 formalization caveats

Regularity and compactness tools for antitone $(1 \to 0)$ traveling-wave viscosity solutions of one-dimensional nonlocal monostable reaction-dispersal equations $\partial_t u - \mathcal{D}_J[u] - \tilde{f}(u) = 0$ associated with an arbitrary symmetric nonnegative Lévy kernel $J \colon \mathbb{R} \to [0, \infty)$ and a reaction $f$ continuous (or Lipschitz) on $[0, 1]$.

**Main declarations**

- `NonlocalPropagation.leftLimFun`, `NonlocalPropagation.rightLimFun`: one-sided limit envelopes $\varphi^*(z) = \inf_{y < z} \varphi(y)$ and $\varphi_*(z) = \sup_{y > z} \varphi(y)$ of a real function $\varphi$, which are respectively upper semicontinuous (left-continuous) and lower semicontinuous (right-continuous) whenever $\varphi$ is antitone and $[0, 1]$-valued.
- `NonlocalPropagation.continuous_of_antitone_subsol_travelingWave`: every antitone $[0, 1]$-valued profile $\varphi$ whose left-continuous envelope $(t, x) \mapsto \varphi^*(x - c t)$ is a viscosity subsolution at strictly positive speed $c > 0$ is automatically continuous on $\mathbb{R}$.
- `NonlocalPropagation.exists_antitone_helly_limit`: Helly selection principle for sequences of antitone $[0, 1]$-valued functions on $\mathbb{R}$, extracting a subsequence with uniform one-sided neighborhood bounds relative to $\varphi^*$ and $\varphi_*$.
- `NonlocalPropagation.isGlobalNonlocalViscositySol_travelingWave_of_halfRelaxed_sandwich`: passes a family of viscosity sub- and supersolutions sandwiched between $\varphi_*(x - c t)$ and $\varphi^*(x - c t)$ to a continuous global traveling-wave viscosity solution with limits $\varphi(-\infty) = 1$ and $\varphi(+\infty) = 0$.

**Sources**: [Volpert, Volpert, Volpert & Heyda 1994](https://doi.org/10.1090/mmono/140), *Traveling Wave Solutions of Parabolic Systems*; [Andreu-Vaillo, Mazón, Rossi & Toledo-Melero 2010](https://doi.org/10.1090/surv/165), *Nonlocal Diffusion Problems*; [Schumacher 1980](https://doi.org/10.1515/crll.1980.316.54), *Travelling-front solutions for integro-differential equations. I*; [Carr & Chmaj 2004](https://doi.org/10.1090/s0002-9939-04-07432-5), *Uniqueness of travelling waves for nonlocal monostable equations*; [Gui & Huan 2014](https://doi.org/10.1007/s00526-014-0785-y), *Traveling wave solutions to some reaction diffusion equations with fractional Laplacians*


### Viscosity Solutions for One-Dimensional Nonlocal Dispersal Equations

`PaperLib.Analysis.PDE.NonlocalPropagation.Viscosity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/NonlocalPropagation/Viscosity.lean) · 66 public theorems · 7 definitions · 1,144 lines

Barles--Imbert viscosity subsolutions, supersolutions, and global viscosity solutions for one-dimensional nonlocal reaction-dispersal equations $\partial_t u - \mathcal{D}_J[u] - \tilde{f}(u) = 0$ with symmetric nonnegative Lévy dispersal kernel $J$ and clamped reaction extension $\tilde{f}(s) = f(\max(0, \min(1, s)))$.

**Main declarations**

- `NonlocalPropagation.reactionExt`: clamped reaction extension $s \mapsto f(\max(0, \min(1, s)))$, preserving continuity, Lipschitz constants, and uniform bounds from $[0, 1]$.
- `NonlocalPropagation.IsViscosityTestFn`: $C^{1,2}$ parabolic test functions on $[0, T] \times \mathbb{R}$ with algebraic, time-weight, translation, reparametrization, and smooth closure properties.
- `NonlocalPropagation.IsNonlocalViscositySubsolOn`, `NonlocalPropagation.IsNonlocalViscositySupersolOn`, `NonlocalPropagation.IsNonlocalViscositySubsol`, `NonlocalPropagation.IsNonlocalViscositySupersol`, `NonlocalPropagation.IsGlobalNonlocalViscositySol`, `NonlocalPropagation.isNonlocalViscositySupersolOn_iff_subsol_one_sub`: open-domain, whole-space, and global viscosity solutions and the $1 - v$ subsolution-supersolution duality.
- `NonlocalPropagation.isNonlocalViscositySubsolOn_of_classical`, `NonlocalPropagation.isNonlocalViscositySupersolOn_of_classical`: classical-to-viscosity bridges for upper- and lower-semicontinuous functions that are locally $C^{1,2}$ on $\Omega$.
- `NonlocalPropagation.IsNonlocalViscositySubsolOn.sup`, `NonlocalPropagation.IsNonlocalViscositySupersolOn.inf`, `NonlocalPropagation.IsNonlocalViscositySubsol.max_zero`, `NonlocalPropagation.IsNonlocalViscositySupersol.min_one`, `NonlocalPropagation.IsNonlocalViscositySubsol.shift_time`, `NonlocalPropagation.IsNonlocalViscositySupersol.shift_time`, `NonlocalPropagation.IsNonlocalViscositySubsolOn.mono_time_of_subset_Ioo`, `NonlocalPropagation.IsNonlocalViscositySupersolOn.mono_time_of_subset_Ioo`, `NonlocalPropagation.IsNonlocalViscositySubsolOn.sub_exp_mul`, `NonlocalPropagation.IsNonlocalViscositySupersolOn.add_exp_mul`: lattice, clipping, translation, time-shift, time-restriction, reaction-monotonicity, and exponential-perturbation stability.

**Sources**: [Bardi & Capuzzo-Dolcetta 1997](https://doi.org/10.1007/978-0-8176-4755-1), *Optimal Control and Viscosity Solutions of Hamilton-Jacobi-Bellman Equations*; [Bucur & Valdinoci 2016](https://doi.org/10.1007/978-3-319-28739-3), *Nonlocal Diffusion and Applications*; [Crandall, Ishii & Lions 1992](https://doi.org/10.1090/s0273-0979-1992-00266-5), *User’s guide to viscosity solutions of second order partial differential equations*; [Barles & Imbert 2007](https://doi.org/10.1016/j.anihpc.2007.02.007), *Second-order elliptic integro-differential equations: viscosity solutions' theory revisited*


### Characteristic Picard Contraction and Smooth Velocity Cutoffs for Nonlocal Transport

`PaperLib.Analysis.PDE.NonlocalTransport.CharacteristicPicard` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/NonlocalTransport/CharacteristicPicard.lean) · 2 public theorems · 0 definitions · 782 lines

Bielecki-weighted Banach contraction mapping for characteristic trajectories of nonlocal parameter-preserving one-dimensional conservation laws on finite time horizons $[0, T]$, together with smooth compactly supported spatial velocity cutoffs.

**Main results**

- `PaperLib.KineticTransport.exists_unique_characteristic_fixedPoint`: existence, uniqueness, and uniform trajectory bounds for the characteristic Picard fixed-point operator on $[0, T] \times (K_P \times [-R_0, R_0])$.
- `PaperLib.KineticTransport.exists_smooth_cutoff_vel`: smooth compactly supported spatial cutoff of a $C^1$ velocity field $V$, agreeing with $V$ on $[0, T] \times K_P \times [-(R_T + 1), R_T + 1]$ and globally Lipschitz in $r$.

**Sources**: [Hartman 2002](https://doi.org/10.1137/1.9780898719222), *Ordinary Differential Equations*; [Teschl 2012](https://doi.org/10.1090/gsm/140), *Ordinary Differential Equations and Dynamical Systems*; [Dobrushin 1979](https://doi.org/10.1007/bf01077243), *Vlasov equations*; [Colombo, Herty & Mercier 2010](https://doi.org/10.1051/cocv/2010007), *Control of the continuity equation with a non local flow*; [Crippa & Lécureux-Mercier 2012](https://doi.org/10.1007/s00030-012-0164-3), *Existence and uniqueness of measure solutions for a system of continuity equations with non-local flow*


### Nonlocal Parameter-Preserving One-Dimensional Transport: Definitions and Moment Evolution

`PaperLib.Analysis.PDE.NonlocalTransport.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/NonlocalTransport/Defs.lean) · 32 public theorems · 4 definitions · 1,083 lines

Reusable definitions, compact-support integration by parts, conservation laws, and general moment time-derivative identities for parameter-preserving one-dimensional nonlocal conservation laws $\partial_t f(t, \eta, r) + \partial_r(a[f](t, \eta, r)\, f(t, \eta, r)) = 0$ on $I \times P \times \mathbb{R}$, where $\eta \in P$ lies in a finite-dimensional real normed vector space and transport acts in the scalar variable $r \in \mathbb{R}$.

**Main declarations**

- `KineticTransport.nonlocalDrift`: the nonlocal velocity operator $a[f](t, \eta, r) = \int_{P \times \mathbb{R}} \mathcal{K}(\eta, r, \eta', r')\, f(t, \eta', r')\, d\eta'\, dr'$.
- `KineticTransport.nonlocalMoment`: weighted observable integral $M_\psi[f](t) = \int_{P \times \mathbb{R}} \psi(\eta, r)\, f(t, \eta, r)\, d\eta\, dr$.
- `KineticTransport.IsClassicalNonlocalTransportOn` and `KineticTransport.IsGlobalClassicalNonlocalTransport`: classical $C^1$ solutions on a nontrivial convex interval $I \ni 0$ (respectively $[0, \infty)$) with locally compact spatial support.
- `KineticTransport.integral_deriv_eq_zero_of_hasCompactSupport` and `KineticTransport.integral_mul_deriv_eq_neg_of_hasCompactSupport`: one-dimensional compact-support integration by parts on $\mathbb{R}$.
- `KineticTransport.IsClassicalNonlocalTransportOn.hasDerivWithinAt_nonlocalMoment`: master weak moment differentiation identity for arbitrary $C^1$ observables $\psi(\eta, r)$.
- `KineticTransport.IsClassicalNonlocalTransportOn.integral_slice_eq_init`, `KineticTransport.IsClassicalNonlocalTransportOn.integral_eq_init`, `KineticTransport.IsClassicalNonlocalTransportOn.integral_param_mul_eq_init`, and `KineticTransport.IsClassicalNonlocalTransportOn.integral_r_mul_eq_init`: slice-wise conservation, total mass conservation, general $\eta$-moment conservation, and first $r$-moment conservation under antisymmetric interaction kernels.
- `KineticTransport.IsClassicalNonlocalTransportOn.hasDerivWithinAt_secondMomentR` and `KineticTransport.IsClassicalNonlocalTransportOn.hasDerivWithinAt_sq_sub_param`: exact and antisymmetrized time derivatives of $m_{2,r}(t)$ and the relative energy $\int (r - \alpha(\eta))^2 f(t, \eta, r)\, d\eta\, dr$.

**Sources**: [Villani 2003](https://doi.org/10.1090/gsm/058), *Topics in Optimal Transportation*; [Villani 2008](https://doi.org/10.1007/978-3-540-71050-9), *Optimal Transport*; [Dobrushin 1979](https://doi.org/10.1007/bf01077243), *Vlasov equations*; [Colombo, Herty & Mercier 2010](https://doi.org/10.1051/cocv/2010007), *Control of the continuity equation with a non local flow*; [Crippa & Lécureux-Mercier 2012](https://doi.org/10.1007/s00030-012-0164-3), *Existence and uniqueness of measure solutions for a system of continuity equations with non-local flow*


### Existence and Uniqueness for Nonlocal Parameter-Preserving One-Dimensional Transport Equations

`PaperLib.Analysis.PDE.NonlocalTransport.Existence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/NonlocalTransport/Existence.lean) · 4 public theorems · 1 definitions · 1,451 lines

Global-in-time existence, uniqueness, compact-support preservation, and nonnegativity preservation for classical $C^1$ solutions of the parameter-preserving nonlocal conservation law \[ \partial_t f(t, \eta, r) + \partial_r \bigl(a[f](t, \eta, r)\, f(t, \eta, r)\bigr) = 0, \qquad f(0, \eta, r) = f_0(\eta, r) \] on $[0, \infty) \times P \times \mathbb{R}$, where $\eta \in P$ lies in a finite-dimensional real normed space and $a[f](t, \eta, r) = \int_{P \times \mathbb{R}} \mathcal{K}(\eta, r, \eta', r')\, f(t, \eta', r')\, d\eta'\, dr'$.

**Main definitions**

- `PaperLib.KineticTransport.HasNonlocalTransportKernelHyp`: hypotheses `(i)–(iii)` on the interaction kernel $\mathcal{K}$ ($C^1$ regularity of $\mathcal{K}$ and $\partial_r \mathcal{K}$, plus uniform boundedness on compact parameter slices).

**Main results**

- `PaperLib.KineticTransport.exists_unique_classicalNonlocalTransportOn`: existence and uniqueness of a classical $C^1$ solution on $[0, T]$ (for any $T > 0$) for compactly supported $C^1$ initial data.
- `PaperLib.KineticTransport.exists_unique_globalClassicalNonlocalTransport`: existence, uniqueness, and positivity preservation of the global classical $C^1$ solution on $[0, \infty)$.

**Sources**: [Villani 2003](https://doi.org/10.1090/gsm/058), *Topics in Optimal Transportation*; [Villani 2008](https://doi.org/10.1007/978-3-540-71050-9), *Optimal Transport*; [Colombo, Herty & Mercier 2010](https://doi.org/10.1051/cocv/2010007), *Control of the continuity equation with a non local flow*; [Crippa & Lécureux-Mercier 2012](https://doi.org/10.1007/s00030-012-0164-3), *Existence and uniqueness of measure solutions for a system of continuity equations with non-local flow*; [Dobrushin 1979](https://doi.org/10.1007/bf01077243), *Vlasov equations*


### Liouville Determinant Formula, Change of Variables, and Jacobian PDE for 1D Transport

`PaperLib.Analysis.PDE.NonlocalTransport.LiouvilleJacobian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/NonlocalTransport/LiouvilleJacobian.lean) · 5 public theorems · 0 definitions · 650 lines

Spatial Jacobian determinant evolution along characteristics, strict positivity, one-dimensional change of variables along backward characteristic maps, and the continuity PDE satisfied by the spatial Jacobian for parameter-preserving one-dimensional transport $\partial_t f(t, \eta, r) + \partial_r(V(t, \eta, r)\, f(t, \eta, r)) = 0$.

**Main results**

- `PaperLib.KineticTransport.deriv_nonautFlow_frozen_eq_exp`: Liouville determinant formula for the frozen-parameter flow $\partial_r \mathrm{nonautFlow}(\tau \mapsto V(\tau, \eta, \cdot), 0, T, t_0, r, s) = \exp\bigl(\int_{t_0}^s (\partial_r V)(\tau, \eta, \mathrm{nonautFlow}(\tau' \mapsto V(\tau', \eta, \cdot), 0, T, t_0, r, \tau))\, d\tau\bigr)$.
- `PaperLib.KineticTransport.deriv_backwardChar_eq_exp` and `PaperLib.KineticTransport.deriv_backwardChar_pos`: Liouville Jacobian formula $\partial_r r_0(t, \eta, r) = \exp\bigl(-\int_0^t (\partial_r V)(s, \eta, \mathrm{nonautFlow}(\tau \mapsto V(\tau, \eta, \cdot), 0, T, t, r, s))\, ds\bigr)$ and its strict positivity $\partial_r r_0(t, \eta, r) > 0$.
- `PaperLib.KineticTransport.integral_comp_backwardChar_mul_deriv`: one-dimensional change-of-variables identity $\int_{\mathbb{R}} g(r_0(t, \eta, r))\, \partial_r r_0(t, \eta, r)\, dr = \int_{\mathbb{R}} g(y)\, dy$.
- `PaperLib.KineticTransport.hasDerivWithinAt_jacobian_time`: continuity equation for the Jacobian $J(t, \eta, r) \coloneqq \partial_r r_0(t, \eta, r)$, namely $\partial_t\big|_{[0, T]} J(t, \eta, r) + \partial_r(V(t, \eta, r)\, J(t, \eta, r)) = 0$.

**Sources**: [Hartman 2002](https://doi.org/10.1137/1.9780898719222), *Ordinary Differential Equations*; [Teschl 2012](https://doi.org/10.1090/gsm/140), *Ordinary Differential Equations and Dynamical Systems*; [DiPerna & Lions 1989](https://doi.org/10.1007/bf01393835), *Ordinary differential equations, transport theory and Sobolev spaces*; [Ambrosio 2004](https://doi.org/10.1007/s00222-004-0367-2), *Transport equation and Cauchy problem for BV vector fields*


### Parametric Regularity for Interval Integrals, Liouville Jacobians, and Flow Integrals

`PaperLib.Analysis.PDE.NonlocalTransport.ParametricRegularity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/NonlocalTransport/ParametricRegularity.lean) · 6 public theorems · 0 definitions · 1,273 lines

Joint $C^1$ regularity theorems for variable-limit parameter-dependent interval integrals, the spatial Liouville Jacobian $(t, \eta, r) \mapsto \partial_r r_0(t, \eta, r)$ along backward characteristics, and nonlocal kernel integrals evaluated along characteristic flows under standard Lean axioms.

**Main results**

- `PaperLib.KineticTransport.contDiffOn_intervalIntegral_param`: joint $C^1$ regularity of $q \mapsto \int_0^{\tau(q)} H(s, q)\, ds$ on closed convex sets with unique derivatives.
- `PaperLib.KineticTransport.contDiffOn_of_hasDerivWithinAt_hasFDerivAt`: joint $C^1$ regularity on $[0, T] \times U$ from continuous partial time derivatives and spatial Fréchet derivatives.
- `PaperLib.KineticTransport.contDiffOn_deriv_backwardChar`: joint $C^1$ regularity of the Liouville Jacobian $(t, \eta, r) \mapsto \partial_r r_0(t, \eta, r)$ on $[0, T] \times P \times \mathbb{R}$.
- `PaperLib.KineticTransport.contDiffOn_kernel_flow_integral`: joint $C^1$ regularity of parametric kernel flow integrals $(t, \eta, r) \mapsto \int M((\eta, r), (\eta', \Phi(t, \eta', r_0')))\, f_0(\eta', r_0')\, d\eta'\, dr_0'$.
- `PaperLib.KineticTransport.continuousOn_fderiv_space_of_contDiffOn` and `PaperLib.KineticTransport.continuousOn_forwardFlow`: joint continuity of spatial Fréchet derivatives and forward characteristic flows on $[0, T] \times P \times \mathbb{R}$.

**Sources**: [Hartman 2002](https://doi.org/10.1137/1.9780898719222), *Ordinary Differential Equations*; [Teschl 2012](https://doi.org/10.1090/gsm/140), *Ordinary Differential Equations and Dynamical Systems*; [DiPerna & Lions 1989](https://doi.org/10.1007/bf01393835), *Ordinary differential equations, transport theory and Sobolev spaces*; [Crippa & Lécureux-Mercier 2012](https://doi.org/10.1007/s00030-012-0164-3), *Existence and uniqueness of measure solutions for a system of continuity equations with non-local flow*


### Nonlocal Vector Calculus, Divergence Theorems, Green Identities, and Balance Laws

`PaperLib.Analysis.PDE.NonlocalVectorCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/NonlocalVectorCalculus.lean) · 67 public theorems · 8 definitions · 1,377 lines

This module develops measure-theoretic nonlocal vector calculus on a measure space $(X, \mu)$ with values in a real inner product space $H$, driven by an antisymmetric two-point interaction kernel $\alpha : X \times X \to H$ satisfying $\alpha(x, y) = -\alpha(y, x)$. It introduces the nonlocal divergence $\mathcal{D}_\mu$, the confined nonlocal divergence $\mathcal{D}_{\mu, S}$ on a subset $S \subseteq X$, and the nonlocal gradient (adjoint operator) $\mathcal{D}^\ast_\alpha$, proves the global and confined nonlocal divergence theorems, establishes the nonlocal adjoint and Green identities, connects $\mathcal{D}_{\mu, S}(-\Theta \mathcal{D}^\ast_\alpha u)$ and $\langle \mathcal{D}^\ast_\alpha v, \Theta \mathcal{D}^\ast_\alpha u \rangle_H$ to the scalar nonlocal operators and Dirichlet forms of `PaperLib.Analysis.PDE.Nonlocal`, proves the four-way equivalence of nonlocal balance laws, and supplies concrete positive and negative witnesses on $\mathbb{R}$.

**Main declarations**

- `PDE.IsAntisymKernel`: antisymmetric two-point vector kernels $\alpha(x, y) = -\alpha(y, x)$, with closure properties and a non-antisymmetry witness.
- `PDE.nonlocalDiv`, `PDE.nonlocalDivOn`: global and $S$-confined nonlocal divergence operators $\mathcal{D}_\mu(f)$ and $\mathcal{D}_{\mu, S}(f)$, annihilating the antisymmetric part of $f$ and agreeing when $\alpha$ is supported on $S \times S$.
- `PDE.nonlocalGrad`: nonlocal gradient $(\mathcal{D}^\ast_\alpha u)(x, y) = -(u(y) - u(x)) \alpha(x, y)$, symmetric in $(x, y)$ whenever $\alpha$ is antisymmetric.
- `PDE.IsAntisymKernel.integral_nonlocalDiv_eq_zero`, `PDE.IsAntisymKernel.setIntegral_nonlocalDiv_eq_neg_compl`, `PDE.IsAntisymKernel.setIntegral_compl_nonlocalDiv_eq_diff`, `PDE.IsAntisymKernel.setIntegral_nonlocalDivOn_eq_zero`, `PDE.IsAntisymKernel.setIntegral_nonlocalDivOn_eq_neg_diff`: global and confined nonlocal divergence theorems.
- `PDE.IsAntisymKernel.integral_mul_nonlocalDiv_eq`, `PDE.IsAntisymKernel.setIntegral_mul_nonlocalDivOn_eq`, `PDE.IsAntisymKernel.setIntegral_mul_nonlocalDiv_eq_of_support`, `PDE.IsAntisymKernel.setIntegral_mul_nonlocalDivOn_nonlocalGrad_eq`: nonlocal adjoint and Green integration-by-parts identities.
- `PDE.IsAntisymKernel.inner_nonlocalGrad_clm_eq`, `PDE.IsAntisymKernel.nonlocalDivOn_neg_clm_nonlocalGrad_eq`, `PDE.IsAntisymKernel.setIntegral_inner_nonlocalGrad_clm_eq_nonlocalDirichletForm`: bridge identities relating $(\mathcal{D}_{\mu, S}, \mathcal{D}^\ast_\alpha)$ with tensor conductivities $\Theta$ to `TauCeti.PDE.nonlocalOperator` and `TauCeti.PDE.nonlocalDirichletForm`.
- `PDE.IsAntisymBalanceIntegrand`, `PDE.HasNoSelfInteraction`, `PDE.SatisfiesActionReaction`, `PDE.IsAdditiveInteraction`, `PDE.balanceLaw_tfae`: four-way equivalence of antisymmetry, no self-interaction, action--reaction, and additivity for integrable two-point balance densities on second-countable Hausdorff spaces with $\sigma$-finite atomless measures.
- `PDE.exists_witness_nonlocalVectorCalculus_real`, `PDE.not_isAntisymBalanceIntegrand_indicator_square`: active concrete witness and sharpness counterexample on $(\mathbb{R}, \mathrm{volume})$.

**Literature-linked results**

- *theorem, exact match* — Nonlocal Gauss divergence theorem, adjointness between nonlocal gradient and divergence, Green identities, and conservation balance laws. (67 declarations; Du, Gunzburger, Lehoucq & Zhou 2012; Gunzburger & Lehoucq 2010; Du, Gunzburger, Lehoucq & Zhou 2012)

**Sources**: [Andreu-Vaillo, Mazón, Rossi & Toledo-Melero 2010](https://doi.org/10.1090/surv/165), *Nonlocal Diffusion Problems*; [Du, Gunzburger, Lehoucq & Zhou 2012](https://doi.org/10.1142/s0218202512500546), *A nonlocal vector calculus, nonlocal volume-constrained problems, and nonlocal balance laws*; [Gunzburger & Lehoucq 2010](https://doi.org/10.1137/090766607), *A Nonlocal Vector Calculus with Application to Nonlocal Boundary Value Problems*; [Du, Gunzburger, Lehoucq & Zhou 2012](https://doi.org/10.1137/110833294), *Analysis and Approximation of Nonlocal Diffusion Problems with Volume Constraints*


### Real-Valued Concentric-Ball Gehring Reverse Hölder Self-Improvement

`PaperLib.Analysis.PDE.NormalizedPLaplace.BallGehring` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/NormalizedPLaplace/BallGehring.lean) · 2 public theorems · 0 definitions · 434 lines

Real-valued concentric-ball reverse Hölder self-improvement (Gehring's lemma) on $\mathbb{R}^n$, bridging `TauCeti.exists_setLAverage_rpow_add_le` with Bochner set-average inequalities on Euclidean balls:

- `NormalizedPLaplace.gehring_reverseHolder_ball`: quantitative higher-integrability exponent $\delta \in (0, s - r)$ and constant $C \ge 1$ depending only on $(n, r, s, K)$ for nonnegative functions satisfying a concentric-ball reverse Hölder inequality on open sets $U \subseteq \mathbb{R}^n$.
- `NormalizedPLaplace.gehring_reverseHolder_ball_of_memLp`: specialization under global restricted `MemLp` hypotheses on $U$.

**Main declarations**

- `NormalizedPLaplace.gehring_reverseHolder_ball`
- `NormalizedPLaplace.gehring_reverseHolder_ball_of_memLp`

**Sources**: [Giaquinta 1984](https://doi.org/10.1515/9781400881628), *Multiple Integrals in the Calculus of Variations and Nonlinear Elliptic Systems*; [Malý & Ziemer 1997](https://doi.org/10.1090/surv/051), *Fine Regularity of Solutions of Elliptic Partial Differential Equations*; [Gehring 1973](https://doi.org/10.1007/bf02392268), *The Lp-integrability of the partial derivatives of A quasiconformal mapping*; [Giaquinta & Modica 1979](https://doi.org/10.1515/crll.1979.311-312.145), *Regularity results for some classes of higher order non linear elliptic systems*


### Definitions and Matrix Invariants for Normalized $p(\cdot)$-Laplace Equations

`PaperLib.Analysis.PDE.NormalizedPLaplace.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/NormalizedPLaplace/Defs.lean) · 32 public theorems · 6 definitions · 529 lines

Flags: 1 formalization caveat

Foundational definitions and matrix/Sobolev APIs for normalized variable-exponent $p(\cdot)$-Laplace equations on Euclidean spaces and real normed spaces, built on canonical `Curvilinear`, `TauCeti.PDE`, and `TauCeti` carriers:

- Critical integrability threshold $\beta_\star(n, t) = -1 + \frac{n - 2}{2(n - 1)}(t - 1)$ (`NormalizedPLaplace.betaStar`) and the subcritical domain $\Omega_n^\ast$ (`NormalizedPLaplace.subcriticalNormalizedSet`).
- Nonlinear power-weighted gradient map $F_{\beta, \varepsilon}(q) = (\|q\|^2 + \varepsilon)^{\beta/2} q$ (`NormalizedPLaplace.powerGradient`), Hessian-Jacobian and Frobenius-trace identities (`NormalizedPLaplace.jacobianMatrix_gradient_eq_hessianMatrix`, `NormalizedPLaplace.frobeniusNorm_sq_eq_trace_transpose_mul`), and the signed second elementary symmetric matrix invariant $\sigma_2(M)$ (`NormalizedPLaplace.sigma2Matrix`).
- Local scalar second-order Sobolev predicate (`NormalizedPLaplace.MemScalarW2pLoc`) and canonical weak Jacobian matrix (`NormalizedPLaplace.weakJacobianMatrix`), complementing `PaperLib.MemW1pLoc` and `PaperLib.MemLpLocOn`.

**Main declarations**

- `NormalizedPLaplace.betaStar`, `NormalizedPLaplace.subcriticalNormalizedSet`.
- `NormalizedPLaplace.powerGradient`, `NormalizedPLaplace.jacobianMatrix_gradient_eq_hessianMatrix`, `NormalizedPLaplace.frobeniusNorm_sq_eq_trace_transpose_mul`, `NormalizedPLaplace.sigma2Matrix`.
- `NormalizedPLaplace.MemScalarW2pLoc`, `NormalizedPLaplace.weakJacobianMatrix`.

**Sources**: [Lindqvist 2019](https://doi.org/10.1007/978-3-030-14501-9), *Notes on the Stationary p-Laplace Equation*; [Diening, Harjulehto, Hästö & Ruzicka 2011](https://doi.org/10.1007/978-3-642-18363-8), *Lebesgue and Sobolev Spaces with Variable Exponents*; [Peres & Sheffield 2008](https://doi.org/10.1215/00127094-2008-048), *Tug-of-war with noise: A game-theoretic view of the p-Laplacian*; [Manfredi, Parviainen & Rossi 2009](https://doi.org/10.1090/s0002-9939-09-10183-1), *An asymptotic mean value characterization for p-harmonic functions*; [Attouchi, Parviainen & Ruosteenoja 2017](https://doi.org/10.1016/j.matpur.2017.05.003), *C1,alpha regularity for the normalized p-Poisson problem*; [Banerjee & Garofalo 2013](https://doi.org/10.1512/iumj.2013.62.4969), *Gradient bounds and monotonicity of the energy for some nonlinear singular diffusion equations*


### Hessian Algebra, Hessian–Gradient Inequalities, and $\sigma_2$ Power-Gradient Identities

`PaperLib.Analysis.PDE.NormalizedPLaplace.HessianAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/NormalizedPLaplace/HessianAlgebra.lean) · 23 public theorems · 0 definitions · 731 lines

Matrix-algebraic and differential identities for Hessian matrices, the Frobenius norm, the signed second elementary symmetric invariant $\sigma_2$, and the regularized power-weighted gradient field $F_{\beta, \varepsilon}(q) = (\|q\|^2 + \varepsilon)^{\beta/2} q$:

- Symmetry and trace bridge connecting `TauCeti.PDE.euclidHessian`, `TauCeti.hessianOperator`, `Δ`, and `TauCeti.PDE.infinityLaplacian` under $C^2$ regularity at a point.
- Trace and Cauchy–Schwarz bounds for `TauCeti.PDE.frobeniusNorm` and `NormalizedPLaplace.sigma2Matrix`.
- Exact two-dimensional Hessian–gradient identity and general $n \ge 2$ Hessian–gradient inequality for real symmetric matrices and $C^2$ functions.
- Fréchet derivative of `NormalizedPLaplace.powerGradient`, Jacobian matrix of $y \mapsto F_{\beta, \varepsilon}(\nabla v(y))$, exact and upper Frobenius norm formulas, and the structural $\sigma_2$ identity for $D[(\|\nabla v\|^2 + \varepsilon)^{\beta/2} \nabla v]$.

**Main declarations**

- `NormalizedPLaplace.isSymmetric_hessianMatrix`, `NormalizedPLaplace.isHermitian_hessianMatrix`, `NormalizedPLaplace.trace_hessianMatrix_eq_trace_hessianOperator`, `NormalizedPLaplace.trace_hessianMatrix_eq_laplacian`, `NormalizedPLaplace.mulVec_hessianMatrix_gradient`, `NormalizedPLaplace.sum_mulVec_hessianMatrix_gradient_mul`.
- `NormalizedPLaplace.frobeniusNorm_sq_eq_trace_mul_self_of_isHermitian`, `NormalizedPLaplace.sigma2Matrix_eq_half_frobeniusNorm_sq_sub_trace_sq_of_isHermitian`, `NormalizedPLaplace.sum_mulVec_sq_le_frobeniusNorm_sq_mul_norm_sq`, `NormalizedPLaplace.abs_inner_mulVec_le_frobeniusNorm_mul_norm_sq`, `NormalizedPLaplace.trace_sq_le_dim_mul_frobeniusNorm_sq`.
- `NormalizedPLaplace.sq_mulVec_norm_sq_sub_inner_sq_nonneg`, `NormalizedPLaplace.hessian_gradient_eq_fin_two_of_isHermitian`, `NormalizedPLaplace.hessian_gradient_ineq_of_isHermitian`, `NormalizedPLaplace.hessian_gradient_eq_fin_two`, `NormalizedPLaplace.hessian_gradient_ineq_of_three_le`.
- `NormalizedPLaplace.hasFDerivAt_powerGradient`, `NormalizedPLaplace.fderiv_powerGradient_apply`, `NormalizedPLaplace.jacobianMatrix_powerGradient_gradient`, `NormalizedPLaplace.jacobianMatrix_powerGradient_gradient_apply`, `NormalizedPLaplace.frobeniusNorm_sq_jacobianMatrix_powerGradient_eq`, `NormalizedPLaplace.frobeniusNorm_sq_jacobianMatrix_powerGradient_le`, `NormalizedPLaplace.sigma2Matrix_jacobianMatrix_powerGradient_gradient`.

**Sources**: [Caffarelli & Cabré 1995](https://doi.org/10.1090/coll/043), *Fully Nonlinear Elliptic Equations*; [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Banerjee & Garofalo 2013](https://doi.org/10.1512/iumj.2013.62.4969), *Gradient bounds and monotonicity of the energy for some nonlinear singular diffusion equations*; [Attouchi, Parviainen & Ruosteenoja 2017](https://doi.org/10.1016/j.matpur.2017.05.003), *C1,alpha regularity for the normalized p-Poisson problem*


### Published PDE Regularity Pillars for Regularized Normalized $p(\cdot)$-Laplace Equations

`PaperLib.Analysis.PDE.NormalizedPLaplace.RegularityPillars` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/NormalizedPLaplace/RegularityPillars.lean) · 5 public theorems · 0 definitions · 1,197 lines

Flags: **2 megatheorems** (stated, not proved)

Canonical PDE pillars and base-case / sharpness witnesses (under standard Lean axioms) for the approximation and regularity theory of normalized variable-exponent $p(\cdot)$-Laplace equations:

- `PaperLib.NormalizedPLaplace.gilbargTrudinger_regNormalizedPLaplace_dirichlet`: Classical Dirichlet solvability in $C^\infty(B(z, R)) \cap C(\overline{B(z, R)})$ for the uniformly elliptic regularized equation $-\Delta v - (p(x) - 2)\frac{\Delta_\infty v}{\|\nabla v\|^2 + \varepsilon} + v = g$ with continuous boundary datum on $\partial B(z, R)$ (Gilbarg–Trudinger, 2001, Theorems 15.18 and 6.17).
- `PaperLib.NormalizedPLaplace.siltakoski_normalizedPLaplace_comparison`: Viscosity comparison principle for $-\Delta^N_{p(\cdot)} v + v = h$ on bounded open domains with Lipschitz exponent $p$ (Siltakoski, 2022, Appendix; proved under standard Lean axioms).
- `PaperLib.NormalizedPLaplace.siltakoski_regNormalizedPLaplace_holder_grad`: Uniform interior $L^\infty$ and $C^{0,\alpha}$ gradient estimate independent of $\varepsilon \in (0, 1]$ for classical regularized solutions (Siltakoski, 2022, Theorem 1.1 and Section 3).
- `PaperLib.NormalizedPLaplace.siltakoski_normalizedPLaplace_eq_of_eqOn_frontier`: Uniqueness corollary for viscosity solutions sharing boundary values (proved under standard Lean axioms).
- Base case (under standard Lean axioms) (`PaperLib.NormalizedPLaplace.isClassicalRegNormalizedPLaplaceSolution_half_norm_sq_add_const`) and hypothesis-sharpness counterexamples (`PaperLib.NormalizedPLaplace.not_comparison_on_univ_without_bounded`, `PaperLib.NormalizedPLaplace.not_uniform_grad_bound_without_rhs_bound`).

**Megatheorems (literature results taken as axioms)**

- `gilbargTrudinger_regNormalizedPLaplace_dirichlet` — Classical Dirichlet solvability in $C^\infty(B(z, R)) \cap C(\overline{B(z, R)})$ for the regularized normalized $p(\cdot)$-Laplace equation $-\Delta v - (p(x)  [Gilbarg & Trudinger 2001]
- `siltakoski_regNormalizedPLaplace_holder_grad` — Uniform interior $L^\infty$ and $C^{0,\alpha}$ gradient estimate (independent of $\varepsilon \in (0, 1]$ and ball center $z \in \mathbb{R}^n$) for classical so [Siltakoski 2022; Attouchi, Parviainen & Ruosteenoja 2017]

**Main results**

- `PaperLib.NormalizedPLaplace.gilbargTrudinger_regNormalizedPLaplace_dirichlet`
- `PaperLib.NormalizedPLaplace.siltakoski_normalizedPLaplace_comparison`
- `PaperLib.NormalizedPLaplace.siltakoski_regNormalizedPLaplace_holder_grad`
- `PaperLib.NormalizedPLaplace.siltakoski_normalizedPLaplace_eq_of_eqOn_frontier`
- `PaperLib.NormalizedPLaplace.isClassicalRegNormalizedPLaplaceSolution_half_norm_sq_add_const`
- `PaperLib.NormalizedPLaplace.not_comparison_on_univ_without_bounded`
- `PaperLib.NormalizedPLaplace.not_uniform_grad_bound_without_rhs_bound`

**Sources**: [Lindqvist 2019](https://doi.org/10.1007/978-3-030-14501-9), *Notes on the Stationary p-Laplace Equation*; [Caffarelli & Cabré 1995](https://doi.org/10.1090/coll/043), *Fully Nonlinear Elliptic Equations*; [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Siltakoski 2022](https://doi.org/10.1016/j.jmaa.2022.126187), *Hölder gradient regularity for the inhomogeneous normalized p(x)-Laplace equation*; [Juutinen, Lindqvist & Manfredi 2001](https://doi.org/10.1137/s0036141000372179), *On the Equivalence of Viscosity Solutions and Weak Solutions for a Quasi-Linear Equation*; [Attouchi, Parviainen & Ruosteenoja 2017](https://doi.org/10.1016/j.matpur.2017.05.003), *C1,alpha regularity for the normalized p-Poisson problem*


### $\sigma_2$ Cauchy–Schwarz Absorption Bounds and Weak-$L^2$ Continuity

`PaperLib.Analysis.PDE.NormalizedPLaplace.Sigma2Continuity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/NormalizedPLaplace/Sigma2Continuity.lean) · 5 public theorems · 0 definitions · 800 lines

Quantitative Cauchy–Schwarz and Young absorption inequalities and weak-$L^2$ continuity for $\int_U \sigma_2(DF) \psi\,dx$ on $W^{1,2}_{\mathrm{loc}}(U)$ vector fields.

**Main declarations**

- `NormalizedPLaplace.abs_setIntegral_sigma2Matrix_weakJacobianMatrix_mul_le`
- `NormalizedPLaplace.abs_setIntegral_sigma2Matrix_weakJacobianMatrix_mul_sq_le`
- `NormalizedPLaplace.abs_setIntegral_sigma2Matrix_powerGradient_mul_sq_le`
- `NormalizedPLaplace.tendsto_setIntegral_sigma2Matrix_weakJacobianMatrix_mul_of_bdd`
- `NormalizedPLaplace.tendsto_setIntegral_sigma2Matrix_weakJacobianMatrix_mul`

**Sources**: [Giaquinta 1984](https://doi.org/10.1515/9781400881628), *Multiple Integrals in the Calculus of Variations and Nonlinear Elliptic Systems*; [Evans & Gariepy 2015](https://doi.org/10.1201/b18333), *Measure Theory and Fine Properties of Functions, Revised Edition*; [Banerjee & Garofalo 2013](https://doi.org/10.1512/iumj.2013.62.4969), *Gradient bounds and monotonicity of the energy for some nonlinear singular diffusion equations*; [Attouchi, Parviainen & Ruosteenoja 2017](https://doi.org/10.1016/j.matpur.2017.05.003), *C1,alpha regularity for the normalized p-Poisson problem*


### Divergence-Structure $\sigma_2$ Integration by Parts in $W^{1,2}_{\mathrm{loc}}$

`PaperLib.Analysis.PDE.NormalizedPLaplace.Sigma2IBP` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/NormalizedPLaplace/Sigma2IBP.lean) · 4 public theorems · 0 definitions · 725 lines

Divergence-type integration by parts for the signed second elementary symmetric invariant $\sigma_2(DF)$ of $W^{1,2}_{\mathrm{loc}}$ vector fields $F : \mathbb{R}^n \to \mathbb{R}^n$ and regularized power-weighted gradient fields $y \mapsto (\|\nabla v(y)\|^2 + \varepsilon)^{\beta/2} \nabla v(y)$:

- Divergence-structure integration by parts for $\int_U \sigma_2(DF) \psi\,dx$ against compactly supported $C^1$ multipliers (`NormalizedPLaplace.setIntegral_sigma2Matrix_weakJacobianMatrix_mul_eq`) proved via local test-function approximation in $W^{1,2}$.
- $C^1$ local Sobolev bridge (`NormalizedPLaplace.contDiffOn_powerGradient_gradient`, `NormalizedPLaplace.memW1pLoc_powerGradient_gradient`) and classical $C^2$ `powerGradient` specialization (`NormalizedPLaplace.setIntegral_sigma2Matrix_powerGradient_mul_eq`).

**Main declarations**

- `NormalizedPLaplace.setIntegral_sigma2Matrix_weakJacobianMatrix_mul_eq`
- `NormalizedPLaplace.contDiffOn_powerGradient_gradient`
- `NormalizedPLaplace.memW1pLoc_powerGradient_gradient`
- `NormalizedPLaplace.setIntegral_sigma2Matrix_powerGradient_mul_eq`

**Sources**: [Giaquinta 1984](https://doi.org/10.1515/9781400881628), *Multiple Integrals in the Calculus of Variations and Nonlinear Elliptic Systems*; [Evans & Gariepy 2015](https://doi.org/10.1201/b18333), *Measure Theory and Fine Properties of Functions, Revised Edition*; [Banerjee & Garofalo 2013](https://doi.org/10.1512/iumj.2013.62.4969), *Gradient bounds and monotonicity of the energy for some nonlinear singular diffusion equations*; [Attouchi, Parviainen & Ruosteenoja 2017](https://doi.org/10.1016/j.matpur.2017.05.003), *C1,alpha regularity for the normalized p-Poisson problem*


### Vector-Valued Sobolev–Poincaré Inequality on Euclidean Balls

`PaperLib.Analysis.PDE.NormalizedPLaplace.SobolevPoincare` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/NormalizedPLaplace/SobolevPoincare.lean) · 3 public theorems · 1 definitions · 426 lines

Concentric-ball vector-valued Sobolev–Poincaré oscillation inequality at exponent $\frac{2n}{n + 1}$ for local Sobolev vector fields `PaperLib.MemW1pLoc volume ⟨U, hU⟩ 2 F`:

- `NormalizedPLaplace.sobolevPoincareVecConst`: explicit dimensional Sobolev–Poincaré constant $C_{\mathrm{SP}}(n) > 0$.
- `NormalizedPLaplace.setAverage_norm_sub_setAverage_le_sobolevPoincare`: $L^2$ ball-oscillation bound controlled by the $\frac{2n}{n+1}$-average of the weak Jacobian Frobenius norm.

**Main declarations**

- `NormalizedPLaplace.sobolevPoincareVecConst`
- `NormalizedPLaplace.sobolevPoincareVecConst_def`
- `NormalizedPLaplace.sobolevPoincareVecConst_pos`
- `NormalizedPLaplace.setAverage_norm_sub_setAverage_le_sobolevPoincare`

**Sources**: [Ziemer 1989](https://doi.org/10.1007/978-1-4612-1015-3), *Weakly Differentiable Functions*; [Evans & Gariepy 2015](https://doi.org/10.1201/b18333), *Measure Theory and Fine Properties of Functions, Revised Edition*; [Maz'ja 1985](https://doi.org/10.1007/978-3-662-09922-3), *Sobolev Spaces*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*


### Regularized Operators and Crandall–Lions Viscosity Solutions for Normalized $p(\cdot)$-Laplacians

`PaperLib.Analysis.PDE.NormalizedPLaplace.Viscosity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/NormalizedPLaplace/Viscosity.lean) · 18 public theorems · 7 definitions · 550 lines

Regularized quasilinear operators, Crandall–Lions envelopes, degenerate ellipticity, and viscosity subsolutions, supersolutions, and solutions for normalized variable-exponent $p(\cdot)$-Laplace equations on finite-dimensional real inner product spaces, using the canonical extremal Rayleigh eigenvalues `TauCeti.PDE.symmMinEigenvalue` and `TauCeti.PDE.symmMaxEigenvalue`:

- Regularized normalized $p$-Laplace operator (`PaperLib.NormalizedPLaplace.regNormalizedPLaplaceOp`) and classical regularized solutions (`PaperLib.NormalizedPLaplace.IsClassicalRegNormalizedPLaplaceSolution`).
- Crandall–Lions upper and lower envelopes (`PaperLib.NormalizedPLaplace.negNormalizedPLaplaceUpper`, `PaperLib.NormalizedPLaplace.negNormalizedPLaplaceLower`) and degenerate ellipticity for $p > 1$ (`PaperLib.NormalizedPLaplace.isDegenerateElliptic_negNormalizedPLaplaceUpper`).
- Viscosity supersolutions, subsolutions, and solutions (`PaperLib.NormalizedPLaplace.IsNormalizedPLaplaceViscositySupersolution`, `PaperLib.NormalizedPLaplace.IsNormalizedPLaplaceViscositySubsolution`, `PaperLib.NormalizedPLaplace.IsNormalizedPLaplaceViscositySolution`), classical-to-viscosity consistency (`PaperLib.NormalizedPLaplace.isNormalizedPLaplaceViscositySolution_of_contDiffOn`), and quadratic benchmark verifications.

**Main definitions**

- `PaperLib.NormalizedPLaplace.regNormalizedPLaplaceOp`, `PaperLib.NormalizedPLaplace.IsClassicalRegNormalizedPLaplaceSolution`.
- `PaperLib.NormalizedPLaplace.negNormalizedPLaplaceUpper`, `PaperLib.NormalizedPLaplace.negNormalizedPLaplaceLower`.
- `PaperLib.NormalizedPLaplace.IsNormalizedPLaplaceViscositySupersolution`, `PaperLib.NormalizedPLaplace.IsNormalizedPLaplaceViscositySubsolution`, `PaperLib.NormalizedPLaplace.IsNormalizedPLaplaceViscositySolution`.

**Main results**

- `PaperLib.NormalizedPLaplace.isDegenerateElliptic_negNormalizedPLaplaceUpper`.
- `PaperLib.NormalizedPLaplace.isNormalizedPLaplaceViscositySupersolution_iff_isLocalMin`, `PaperLib.NormalizedPLaplace.isNormalizedPLaplaceViscositySubsolution_iff_localMax`.
- `PaperLib.NormalizedPLaplace.isNormalizedPLaplaceViscositySolution_of_contDiffOn`.
- `PaperLib.NormalizedPLaplace.isNormalizedPLaplaceViscositySolution_half_norm_sq_fin_two`, `PaperLib.NormalizedPLaplace.not_isNormalizedPLaplaceViscositySolution_norm_sq_fin_two`.

**Sources**: [Caffarelli & Cabré 1995](https://doi.org/10.1090/coll/043), *Fully Nonlinear Elliptic Equations*; [Lindqvist 2019](https://doi.org/10.1007/978-3-030-14501-9), *Notes on the Stationary p-Laplace Equation*; [Crandall, Ishii & Lions 1992](https://doi.org/10.1090/s0273-0979-1992-00266-5), *User’s guide to viscosity solutions of second order partial differential equations*; [Juutinen, Lindqvist & Manfredi 2001](https://doi.org/10.1137/s0036141000372179), *On the Equivalence of Viscosity Solutions and Weak Solutions for a Quasi-Linear Equation*; [Manfredi, Parviainen & Rossi 2009](https://doi.org/10.1090/s0002-9939-09-10183-1), *An asymptotic mean value characterization for p-harmonic functions*


### Weak Jacobian Matrices, Hilbert–Schmidt Identification, and Local Sobolev Bridges

`PaperLib.Analysis.PDE.NormalizedPLaplace.WeakJacobian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/NormalizedPLaplace/WeakJacobian.lean) · 12 public theorems · 0 definitions · 384 lines

Hilbert–Schmidt norm formulas and local Sobolev weak-derivative bridges for `NormalizedPLaplace.weakJacobianMatrix` and `PaperLib.MemW1pLoc`:

- Hilbert–Schmidt norm identification (`NormalizedPLaplace.hilbertSchmidtNorm_toEuclideanCLM`, `NormalizedPLaplace.frobeniusNorm_sq_toEuclideanCLM`) and almost-everywhere agreement of `NormalizedPLaplace.weakJacobianMatrix` with `Curvilinear.jacobianMatrix` for $C^1$ vector fields (`NormalizedPLaplace.weakJacobianMatrix_ae_eq_jacobianMatrix`).
- Global weak Fréchet differentiability (`NormalizedPLaplace.exists_hasWeakFDerivOn_of_memW1pLoc`), coordinate weak-gradient identification (`NormalizedPLaplace.weakJacobianMatrix_apply_ae_eq_gradient`, `NormalizedPLaplace.gradient_ae_eq_weakJacobianMatrix_of_memW1pLoc`), local matrix $L^q$ membership (`NormalizedPLaplace.memLpLocOn_weakJacobianMatrix_of_memW1pLoc`), and compact integrability of $|DF|_F^2$ and $\sigma_2(DF)$ for $W^{1,2}_{\mathrm{loc}}$ fields.

**Main declarations**

- `NormalizedPLaplace.hilbertSchmidtNorm_toEuclideanCLM`, `NormalizedPLaplace.frobeniusNorm_sq_toEuclideanCLM`, `NormalizedPLaplace.hasWeakFDerivOn_of_contDiffOn_jacobianMatrix`, `NormalizedPLaplace.weakJacobianMatrix_ae_eq_jacobianMatrix`, `NormalizedPLaplace.frobeniusNorm_sq_weakJacobianMatrix_eq`, `NormalizedPLaplace.frobeniusNorm_sq_weakJacobianMatrix_ae_eq_jacobianMatrix`.
- `NormalizedPLaplace.exists_hasWeakFDerivOn_of_memW1pLoc`, `NormalizedPLaplace.weakJacobianMatrix_apply_ae_eq_gradient`, `NormalizedPLaplace.memLpLocOn_weakJacobianMatrix_of_memW1pLoc`, `NormalizedPLaplace.integrableOn_frobeniusNorm_sq_weakJacobianMatrix`, `NormalizedPLaplace.integrableOn_sigma2Matrix_weakJacobianMatrix`, `NormalizedPLaplace.gradient_ae_eq_weakJacobianMatrix_of_memW1pLoc`.

**Sources**: [Evans & Gariepy 2015](https://doi.org/10.1201/b18333), *Measure Theory and Fine Properties of Functions, Revised Edition*; [Ziemer 1989](https://doi.org/10.1007/978-1-4612-1015-3), *Weakly Differentiable Functions*; [Giaquinta 1984](https://doi.org/10.1515/9781400881628), *Multiple Integrals in the Calculus of Variations and Nonlinear Elliptic Systems*; [Maz'ja 1985](https://doi.org/10.1007/978-3-662-09922-3), *Sobolev Spaces*


### A Priori Gradient Bounds for Planar Drift-Diffusion Equations with Oblique Boundary Conditions

`PaperLib.Analysis.PDE.ObliqueBoundaryGradient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/ObliqueBoundaryGradient.lean) · 11 public theorems · 5 definitions · 1,498 lines

This module constructs an explicit `C¹` radial polynomial averaging kernel on `ℂ`, establishes its regularity, bounds, normalization, and holomorphic mean-value property, and combines it with the Bers--Vekua similarity principle from `PaperLib.Analysis.PDE.BersVekuaSimilarity` and a weighted maximum absorption argument to derive quantitative local gradient bounds in terms of interior and boundary `L¹` norms for `C²` solutions of the planar constant-drift elliptic equation `(1 / 2) Δv - μ₁ ∂_x v + μ₂ ∂_y v = 0`, on arbitrary disks in the interior and up to a flat boundary segment carrying a homogeneous oblique derivative condition `∂_y^+ v - r₀ ∂_x v = 0`, for arbitrary radius `R > 0`, center, and drift bound `M : ℝ`.

**Main definitions**

- `PaperLib.Analysis.PDE.polyRadialKernel`: explicit `C¹` radial polynomial kernel `φ₁(z) = (3 / π) * max(0, 1 - ‖z‖²)²` supported in the closed unit disk.

**Main results**

- `PaperLib.Analysis.PDE.contDiff_polyRadialKernel`, `PaperLib.Analysis.PDE.polyRadialKernel_nonneg`, `PaperLib.Analysis.PDE.polyRadialKernel_eq_zero_of_one_le`, `PaperLib.Analysis.PDE.polyRadialKernel_le_one`, `PaperLib.Analysis.PDE.polyRadialKernel_fderiv_bounds`, `PaperLib.Analysis.PDE.integral_polyRadialKernel`, and `PaperLib.Analysis.PDE.holomorphic_polyRadialKernel_average`: `C¹` regularity, support, sup and gradient bounds, unit integral, and the holomorphic mean-value identity for `polyRadialKernel`.
- `PaperLib.Analysis.PDE.disk_interior_gradient_bound`: interior gradient bound on an arbitrary disk `D(p₀, R)` under arbitrary drift bound `M`.
- `PaperLib.Analysis.PDE.unitDisk_interior_gradient_bound`: unit-disk small-drift corollary.
- `PaperLib.Analysis.PDE.halfDisk_oblique_gradient_bound`: oblique-boundary gradient bound on an arbitrary half-disk `D⁺(x₀, R)` under arbitrary drift bound `M`.
- `PaperLib.Analysis.PDE.unitHalfDisk_oblique_gradient_bound`: unit-half-disk small-drift corollary.

**Sources**: [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*


### Oblique-Derivative Elliptic Corner Asymptotics in the Half-Plane

`PaperLib.Analysis.PDE.ObliqueCornerAsymptotics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/ObliqueCornerAsymptotics.lean) · 7 public theorems · 6 definitions · 1,182 lines

This module formalizes the homogeneous holomorphic slit-plane corner modes, higher-eigenmode sharpness counterexamples, and the Kondratiev--Costabel--Dauge corner expansion at the two-ray discontinuity `(0, 0)` of a second-order elliptic drift-diffusion boundary value problem on the upper half-plane `ℝ × [0, ∞)` with two-sided oblique boundary conditions:

1. **Holomorphic slit-plane oblique corner modes (`PaperLib.PDE.obliqueCornerExponent`, `PaperLib.PDE.obliqueCornerAnglePos`, `PaperLib.PDE.obliqueCornerMode`, `PaperLib.PDE.obliqueCornerMode_polar_and_bvp`)**: for `rPos < rNeg`, exponent `α = (arctan rNeg - arctan rPos) / π ∈ (0, 1)`, and right angle `δPos = π / 2 - arctan rPos ∈ (0, π)`, the mode `Φ_β(u, v) = Im(exp(i(δPos - β π / 2)) (v - i u)^{-β})` at `β = α` equals `r^{-α} sin(δPos - α θ)` in polar coordinates `r > 0, θ ∈ [0, π]`, is `C²` and strictly positive on `{p | 0 ≤ p.2} \ {(0, 0)}`, solves `(1 / 2) Δ Φ_α = 0` on `{v > 0}` and both oblique boundary equations `(∂_v - r_± ∂_u) Φ_α(u, 0) = 0` on `±u > 0`, and is integrable on bounded half-plane neighborhoods `{p | 0 < p.2 ∧ ‖p‖ < R}` and boundary intervals `(0, R)`, `(-R, 0)`.
2. **Higher-eigenmode and inward-derivative sharpness (`PaperLib.PDE.obliqueCornerMode_higher_eigenmode_sharpness`, `PaperLib.PDE.poissonKernel_fails_inward_oblique_bc`)**: at the second Kondratiev corner exponent `β = 1 + α`, `Φ_{1 + α}` also solves the homogeneous Laplace equation and both oblique boundary equations away from `(0, 0)`, yet changes sign between `θ = 0` (`> 0`) and `θ = π` (`< 0`), fails boundary integrability on `(0, R)`, and blows up under `r^α` rescaling as `r → 0+`, demonstrating that nonnegativity and local integrability in the principal corner expansion cannot be dropped. Furthermore, the upper half-plane Poisson kernel `y / (x^2 + y^2)` (extended by `0` on `{y ≤ 0}`) has nonzero inward normal derivative `(x^2)⁻¹` along `y = 0` (`x ≠ 0`) and therefore fails the inward oblique boundary condition.
3. **Half-plane truncation witness (`PaperLib.PDE.obliqueCornerMode_halfPlane_truncation_bvp`)**: the upper-half-plane truncation `q ↦ if 0 ≤ q.2 then Φ_α q else 0` jointly satisfies all hypotheses of the Kondratiev--Costabel--Dauge expansion (including the one-sided inward normal boundary conditions `derivWithin (fun r ↦ u (x, r)) (Ici 0) 0`) with `C₀ = 1`.
4. **Kondratiev--Costabel--Dauge oblique corner expansion (`PaperLib.PDE.kondratiev_costabel_dauge_oblique_corner_expansion`)**: any nonnegative locally integrable `C²` solution of the drift-oblique elliptic boundary value problem near `(0, 0)` (with inward normal derivative `derivWithin (fun r ↦ u (x, r)) (Ici 0) 0`) admits a nonnegative principal corner coefficient `C₀ ≥ 0` such that `r^α u(r cos θ, r sin θ) → C₀ sin(δPos - α θ)` uniformly for `θ ∈ [0, π]` as `r → 0+`.

**Main definitions**

- `PaperLib.PDE.obliqueCornerExponent`, `PaperLib.PDE.obliqueCornerAnglePos`, `PaperLib.PDE.obliqueCornerMode`.

**Main results**

- `PaperLib.PDE.obliqueCornerMode_polar`, `PaperLib.PDE.obliqueCornerMode_polar_and_bvp`.
- `PaperLib.PDE.obliqueCornerMode_higher_eigenmode_sharpness`, `PaperLib.PDE.poissonKernel_fails_inward_oblique_bc`.
- `PaperLib.PDE.obliqueCornerMode_halfPlane_truncation_bvp`.
- `PaperLib.PDE.kondratiev_costabel_dauge_oblique_corner_expansion`.

**Literature-linked results**

- *theorem, exact match* — Polar eigenmode BVP verification, higher-eigenmode sharpness counterexamples, and Poisson-kernel failure under inward oblique BCs. (6 declarations; Costabel & Dauge 1993; Grisvard 2011)
- *theorem, exact match* — Kondratiev-Costabel-Dauge oblique-derivative corner expansion decomposing solutions near an angular boundary jump into explicit singular corner modes plus regular remainder. (1 declaration; Costabel & Dauge 1993; Grisvard 2011)

**Sources**: [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Hörmander 2007](https://doi.org/10.1007/978-3-540-49938-1), *The Analysis of Linear Partial Differential Operators III*; [Costabel & Dauge 1993](https://doi.org/10.1002/mana.19931620117), *Construction of Corner Singularities for Agmon‐Douglis‐Nirenberg Elliptic Systems*; [Grisvard 2011](https://doi.org/10.1137/1.9781611972030), *Elliptic Problems in Nonsmooth Domains*


### Bers--Vekua Factorization and Corner Asymptotics for Pure Oblique Boundary Problems

`PaperLib.Analysis.PDE.ObliqueCornerVekua` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/ObliqueCornerVekua.lean) · 1 public theorems · 2 definitions · 1,492 lines

This module establishes the principal corner asymptotic expansion for nonnegative locally integrable $C^2$ solutions of the planar constant-drift elliptic equation $\frac{1}{2} \Delta v - \mu_1 \partial_x v + \mu_2 \partial_y v = 0$ on a punctured half-plane neighborhood with pure two-sided homogeneous oblique boundary conditions $\partial_y^+ v(x, 0) - r_\pm \partial_x v(x, 0) = 0$ ($r_+ < r_-$).

**Main results**

- `PaperLib.PDE.obliqueCorner_pureOblique_expansion`: existence of $C_0 \ge 0$ such that $r^\alpha v(r \cos \theta, r \sin \theta) \to C_0 \sin(\delta_+ - \alpha \theta)$ uniformly for $\theta \in [0, \pi]$ as $r \to 0^+$, where $\alpha = (\arctan r_- - \arctan r_+) / \pi$ and $\delta_+ = \pi / 2 - \arctan r_+$.

**Sources**: [Varadhan & Williams 1985](https://doi.org/10.1002/cpa.3160380405), *Brownian motion in a wedge with oblique reflection*


### Punctured Half-Disk Gradient Bounds for Two-Sided Oblique Boundary Value Problems

`PaperLib.Analysis.PDE.ObliquePuncturedGradient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/ObliquePuncturedGradient.lean) · 1 public theorems · 0 definitions · 508 lines

This module scales the unit-disk interior and unit-half-disk flat oblique boundary gradient bounds from `PaperLib.Analysis.PDE.ObliqueBoundaryGradient` down to a punctured half-disk around a two-ray oblique boundary discontinuity, yielding an explicit `O(r⁻³)` gradient bound in terms of the interior and boundary `L¹` norms.

**Main results**

- `PaperLib.PDE.puncturedHalfDisk_oblique_gradient_bound`: `O(r⁻³)` gradient bound on a punctured half-disk with two-sided homogeneous oblique boundary conditions.

**Sources**: [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*


### Parabolic Supersolution Barrier Estimates and Horizon Continuation for Stefan Volterra Pairs

`PaperLib.Analysis.PDE.OnePhaseStefan.BarrierEstimates` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/OnePhaseStefan/BarrierEstimates.lean) · 5 public theorems · 1 definitions · 873 lines

Flags: 1 formalization caveat

Finite-horizon parabolic supersolution minimum principle, uniform horizon-independent front-gradient estimates via linear barriers, and global continuation across nested horizons into a classical solution `PDE.IsOnePhaseStefanSolution 1 1 1 0 s₀ u₀ q u s` (under standard Lean axioms):

1. **Supersolution minimum principle and positivity** (`stefanSlab_nonneg_of_supersolution`, `stefanLayerTemp_nonneg_and_monotone`): under `u₀ ≥ 0` and `q ≥ 0`, `stefanLayerTemp ≥ 0` on `PDE.stefanSlab s 0 T`, `v ≤ 0`, and `s ≥ s₀` on `[0, T]`.
2. **Global time-independent front-gradient bound** (`abs_v_le_of_volterraPair`): comparing against `M₁ * (s t - x)` (`M₁ = max G (max B 0)`) bounds `|v t| ≤ M₁` uniformly on `[0, T]` with zero dependence on `T`.
3. **Global horizon continuation** (`stefanLayerGradient`, `exists_isOnePhaseStefanSolution_of_volterraFamily`): extending compatible finite-horizon Volterra pairs `(v_n, s_n)` across `[0, n + 1]` to `[0, ∞)`.

**Main declarations**

- `PaperLib.PDE.stefanLayerGradient`, `PaperLib.PDE.stefanSlab_nonneg_of_supersolution`.
- `PaperLib.PDE.stefanLayerTemp_nonneg_and_monotone`, `PaperLib.PDE.abs_v_le_of_volterraPair`.
- `PaperLib.PDE.exists_isOnePhaseStefanSolution_of_volterraFamily`.

**Literature-linked results**

- *theorem, close match* — Proves finite-horizon parabolic minimum principles, horizon-independent front-velocity bounds, and global Volterra continuation. (5 declarations; Fasano & Primicerio 1977; Cannon & Primicerio 1971)

**Sources**: [Fasano & Primicerio 1977](https://doi.org/10.1016/0022-247x(77)90239-6), *General free-boundary problems for the heat equation, II*; [Cannon & Primicerio 1971](https://doi.org/10.1016/0022-247x(71)90223-x), *Remarks on the one-phase Stefan problem for the heat equation with the flux prescribed on the fixed boundary*; [Rubinšteĭn 2016](https://doi.org/10.1090/mmono/027), *The Stefan Problem*; [Meirmanov 1992](https://doi.org/10.1515/9783110846720), *The Stefan Problem*


### One-Dimensional One-Phase Stefan Free-Boundary Problem: Domains, Fluxes, and Traveling Waves

`PaperLib.Analysis.PDE.OnePhaseStefan.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/OnePhaseStefan/Defs.lean) · 78 public theorems · 10 definitions · 967 lines

Foundational definitions, regularity projections, enthalpy continuity, and explicit traveling-wave solutions for the classical one-dimensional one-phase Stefan free-boundary problem on $[0, \infty)$ under Neumann heat-flux actuation at $x = 0$, formalized under standard Lean axioms:

1. **Moving-boundary space-time domains**: `PDE.stefanClosedDomain`, `PDE.stefanOpenDomain`, `PDE.stefanPosTimeDomain`, and `PDE.stefanRightLateralDomain`, with membership APIs, inclusions, and openness.
2. **Piecewise continuous boundary fluxes on $[0, \infty)$**: `PDE.IsPiecewiseContinuousOnIci`, $[0, \infty)$-invariance, continuity bridge, vector-space and ring closure, compact-interval boundedness, Lebesgue interval integrability, Zero-Order Hold (ZOH) realization on unbounded event schedules, and benchmark witnesses.
3. **Classical one-phase Stefan solutions and total enthalpy**: `PDE.IsOnePhaseStefanSolution`, $C^1$ interface regularity, continuous-flux gradient extension, `PDE.stefanTotalEnthalpy`, and enthalpy continuity on $[0, \infty)$.
4. **Explicit exponential traveling-wave profiles and compatibility obstruction**: `PDE.stefanTravelingWaveInterface`, `PDE.stefanTravelingWaveTemp`, `PDE.stefanTravelingWaveFlux`, classical solvability for $c \ge 0$, strict positivity for $c > 0$, and nonexistence when $T_0(s_0) \ne T_{\mathrm{m}}$ or $s_0 \le 0$.

**Main declarations**

- `PDE.stefanClosedDomain`, `PDE.stefanOpenDomain`, `PDE.stefanPosTimeDomain`, `PDE.stefanRightLateralDomain`: curvilinear space-time domains associated with a moving interface $s : \mathbb{R} \to \mathbb{R}$.
- `PDE.IsPiecewiseContinuousOnIci`, `PDE.IsPiecewiseContinuousOnIci.exists_abs_le_on_Icc`, `PDE.IsPiecewiseContinuousOnIci.intervalIntegrable`, `PDE.IsPiecewiseContinuousOnIci.of_eventSchedule_zoh`: piecewise continuous fluxes on $[0, \infty)$, compact boundedness, Lebesgue interval integrability, and ZOH realization.
- `PDE.IsOnePhaseStefanSolution`, `PDE.IsOnePhaseStefanSolution.exists_derivatives_of_continuousOn_q`, `PDE.stefanTotalEnthalpy`, `PDE.IsOnePhaseStefanSolution.continuousOn_stefanTotalEnthalpy`: classical one-phase Stefan solutions, boundary-gradient extension for continuous fluxes, and enthalpy continuity.
- `PDE.stefanTravelingWaveInterface`, `PDE.stefanTravelingWaveTemp`, `PDE.stefanTravelingWaveFlux`, `PDE.isOnePhaseStefanSolution_travelingWave`, `PDE.isOnePhaseStefanSolution_stationary`, `PDE.stefanTravelingWave_strict_pos`, `PDE.not_exists_isOnePhaseStefanSolution_of_ne`: exact exponential traveling-wave classical solutions and initial-compatibility nonexistence.

**Sources**: [Rubinšteĭn 2016](https://doi.org/10.1090/mmono/027), *The Stefan Problem*; [Meirmanov 1992](https://doi.org/10.1515/9783110846720), *The Stefan Problem*; [Fasano & Primicerio 1977](https://doi.org/10.1016/0022-247x(77)90256-6), *General free-boundary problems for the heat equation, I*; [Fasano & Primicerio 1977](https://doi.org/10.1016/0022-247x(77)90239-6), *General free-boundary problems for the heat equation, II*; [Cannon & Browder 1984](https://doi.org/10.1017/cbo9781139086967), *The One-Dimensional Heat Equation*


### One-Dimensional Causal Gaussian Heat Kernel Bounds and Jump Integrals

`PaperLib.Analysis.PDE.OnePhaseStefan.HeatKernelBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/OnePhaseStefan/HeatKernelBounds.lean) · 34 public theorems · 3 definitions · 1,177 lines

Flags: 3 formalization caveats

Foundational one-dimensional Gaussian heat kernel calculus, off-diagonal smoothness across `σ = 0`, singular derivative bounds, `L¹` spatial gradient norm, and flat single-layer jump integrals for the Volterra thermal layer-potential theory of the one-phase Stefan problem (under standard Lean axioms):

1. **Causal 1D Gaussian heat kernel** (`causalHeatKernel`, `causalHeatKernelX`, `causalHeatKernelXX`): spatial and temporal derivatives, agreement with `TauCeti.heatKernel`, and full-line mass normalization.
2. **Off-diagonal smoothness and bounds across `σ = 0`**: super-polynomial vanishing as `σ → 0⁺` for `|x| ≥ δ > 0`, joint continuity away from `(0, 0)`, and the global temporal heat equation `∂_σ K(x, σ) = K_{xx}(x, σ)` for all `σ ∈ ℝ` whenever `x ≠ 0`.
3. **Singular derivative bounds and jump integrals**: chord-controlled `O(σ^(-1/2))` bound on `K_x`, global `O(σ^(-3/2))` bound on `K_{xx}`, exact spatial `L¹` norm `∫ |K_x(·, σ)| = 1 / √(π σ)`, and flat jump integral convergence `∫_0^d (-2 K_x(h, σ)) dσ → 1` as `h → 0⁺`.

**Main declarations**

- `PaperLib.PDE.causalHeatKernel`, `PaperLib.PDE.causalHeatKernelX`, `PaperLib.PDE.causalHeatKernelXX`, `PaperLib.PDE.causalHeatKernel_le_inv_abs_mul`.
- `PaperLib.PDE.exists_causalHeatKernel_offDiag_bounds`, `PaperLib.PDE.continuousAt_causalHeatKernel_of_pos`, `PaperLib.PDE.continuousAt_causalHeatKernel_offDiag`, `PaperLib.PDE.hasDerivAt_causalHeatKernel_t_of_ne_zero`.
- `PaperLib.PDE.abs_causalHeatKernelX_le_of_abs_le`, `PaperLib.PDE.abs_causalHeatKernelXX_le`, `PaperLib.PDE.integral_abs_causalHeatKernelX`, `PaperLib.PDE.causalHeatKernelX_jump_integral_bounds`.

**Literature-linked results**

- *theorem, close match* — Proves 1D causal Gaussian heat kernel bounds, off-diagonal smoothness across sigma = 0, and integrable derivative estimates. (34 declarations; Fasano & Primicerio 1977; Cannon & Hill 1967)

**Sources**: [Fasano & Primicerio 1977](https://doi.org/10.1016/0022-247x(77)90256-6), *General free-boundary problems for the heat equation, I*; [Cannon & Hill 1967](https://doi.org/10.1512/iumj.1968.17.17001), *Existence, Uniqueness, Stability, and Monotone Dependence in a Stefan Problem for the Heat Equation*; [Cannon & Browder 1984](https://doi.org/10.1017/cbo9781139086967), *The One-Dimensional Heat Equation*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*


### Even Compactly Supported Initial Heat Potential for the One-Phase Stefan Problem

`PaperLib.Analysis.PDE.OnePhaseStefan.InitialPotential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/OnePhaseStefan/InitialPotential.lean) · 28 public theorems · 4 definitions · 1,312 lines

Flags: 4 formalization caveats

Even reflection across `x = 0` with compact support on `[-s₀, s₀]` for `C¹([0, s₀])` initial profiles `u₀` vanishing at `s₀`, and the resulting Cauchy heat potential `initPotential` (under standard Lean axioms):

1. **Even compactly supported extension** (`evenSupportExt`): global continuity from `u₀(s₀) = 0`, evenness, nonnegativity, and uniform boundedness.
2. **Initial heat potential and derivatives** (`initPotential`, `initPotentialX`, `initPotentialXX`): global joint continuity on `ℝ × ℝ` via `TauCeti.heatCauchyPotential`, compact-interval integral formula for `t > 0`, homogeneous Neumann symmetry at `x = 0`, spatial decay uniform in `t ∈ ℝ`, and the `C^{2,1}` heat equation on `ℝ × (0, ∞)`.
3. **`C¹([0, s₀])` gradient representation and parabolic front trace**: integration-by-parts identity `initPotentialX_eq_integral_derivWithin`, uniform `4 G` front-gradient bound, `O(t^(-1/2))` spatial Lipschitz estimate, and parabolic front limit `2 * initPotentialX s₀ u₀ (s t) t → derivWithin u₀ (Icc 0 s₀) s₀` as `t → 0⁺`.

**Main declarations**

- `PaperLib.PDE.evenSupportExt`, `PaperLib.PDE.continuous_evenSupportExt`.
- `PaperLib.PDE.initPotential`, `PaperLib.PDE.initPotentialX`, `PaperLib.PDE.initPotentialXX`.
- `PaperLib.PDE.continuous_initPotential`, `PaperLib.PDE.abs_initPotential_le_div_sub`, `PaperLib.PDE.hasDerivAt_initPotential_pos`.
- `PaperLib.PDE.initPotentialX_eq_integral_derivWithin`, `PaperLib.PDE.abs_two_mul_initPotentialX_sub_le`, `PaperLib.PDE.tendsto_two_mul_initPotentialX_at_zero`.

**Literature-linked results**

- *theorem, close match* — Proves global space-time continuity, spatial decay, homogeneous Neumann symmetry U_{0,x}(0, t) = 0 from spatial oddness, uniform x-derivative bounds, and the t -> 0+ parabolic front-gradient trace 2 U_{0,x}(s(t), t) -> u_0'(s_0) along moving curves x = s(t). (28 declarations; Cannon & Primicerio 1971; Fasano & Primicerio 1977)

**Sources**: [Cannon & Primicerio 1971](https://doi.org/10.1016/0022-247x(71)90223-x), *Remarks on the one-phase Stefan problem for the heat equation with the flux prescribed on the fixed boundary*; [Fasano & Primicerio 1977](https://doi.org/10.1016/0022-247x(77)90256-6), *General free-boundary problems for the heat equation, I*; [Cannon & Browder 1984](https://doi.org/10.1017/cbo9781139086967), *The One-Dimensional Heat Equation*; [Rubinšteĭn 2016](https://doi.org/10.1090/mmono/027), *The Stefan Problem*


### Layer-Potential Representation, Jump Traces, and Exterior Vanishing for Volterra Pairs

`PaperLib.Analysis.PDE.OnePhaseStefan.LayerRepresentation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/OnePhaseStefan/LayerRepresentation.lean) · 26 public theorems · 4 definitions · 918 lines

Flags: 4 formalization caveats

Combined single-layer and initial heat potential representation for the normalized (`α = β = k = 1`, `Tm = 0`) one-phase Stefan problem on `[0, T]`, equivalence with boundary/exterior jump traces, and exact exterior vanishing on `{t ∈ [0, T], x ≥ s t}` (under standard Lean axioms):

1. **Combined Stefan layer potential and horizon Volterra predicate** (`stefanLayerTemp`, `stefanLayerTempX`, `stefanLayerTempXX`, `IsHorizonVolterraPair`): regularity and Lipschitz bounds on `s`, `HasDerivWithinAt s (-v t)`, and horizon congruence.
2. **Off-curve heat equation, two-sided jump limits, and exterior vanishing**: `C^{2,1}` interior and exterior heat equation, boundary traces at `x = s t` and `x = 0`, 1D slope-limit boundary differentiability, and exact vanishing `stefanLayerTemp = 0` on `{t ∈ [0, T], x ≥ s t}`.

**Main declarations**

- `PaperLib.PDE.stefanLayerTemp`, `PaperLib.PDE.stefanLayerTempX`, `PaperLib.PDE.stefanLayerTempXX`, `PaperLib.PDE.IsHorizonVolterraPair`.
- `PaperLib.PDE.offCurve_c21_stefanLayerTemp`, `PaperLib.PDE.tendsto_stefanLayerTempX_interface`, `PaperLib.PDE.boundary_derivs_stefanLayerTemp`, `PaperLib.PDE.stefanLayerTemp_eq_zero_of_ge`.

**Literature-linked results**

- *theorem, close match* — Proves exterior vanishing, free-boundary temperature vanishing, Stefan flux balance, and ODE boundary traces from Volterra pairs. (26 declarations; Fasano & Primicerio 1977; Friedman 1968)

**Sources**: [Fasano & Primicerio 1977](https://doi.org/10.1016/0022-247x(77)90239-6), *General free-boundary problems for the heat equation, II*; [Friedman 1968](https://doi.org/10.1090/s0002-9947-1968-0227625-7), *The Stefan problem in several space variables*; [Cannon & Browder 1984](https://doi.org/10.1017/cbo9781139086967), *The One-Dimensional Heat Equation*; [Meirmanov 1992](https://doi.org/10.1515/9783110846720), *The Stefan Problem*


### Parabolic Minimum Principle, Interface Monotonicity, and Enthalpy Conservation

`PaperLib.Analysis.PDE.OnePhaseStefan.MaximumPrinciple` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/OnePhaseStefan/MaximumPrinciple.lean) · 24 public theorems · 1 definitions · 1,211 lines

Core qualitative and conservation laws for classical solutions of the one-dimensional one-phase Stefan free-boundary problem under standard Lean axioms (zero megatheorem dependencies):

1. **Curvilinear slab compactness and retracted moving-boundary Leibniz integration**: `PDE.stefanSlab`, `PDE.isCompact_stefanSlab`, and `PDE.integral_retracted_upper_sub_eq`.
2. **Weak parabolic minimum principle** (`PDE.IsOnePhaseStefanSolution.le_temp_of_nonneg_flux`): under $\alpha > 0$, $k > 0$, $T_0 \ge T_{\mathrm{m}}$ on $[0, s_0]$, and piecewise continuous $q \ge 0$ on $[0, \infty)$, every classical solution satisfies $T \ge T_{\mathrm{m}}$ on $\overline{\Omega}_s$.
3. **Boundary gradient sign and interface monotonicity**: `PDE.IsOnePhaseStefanSolution.derivWithin_T_interface_nonpos`, `PDE.IsOnePhaseStefanSolution.derivWithin_s_nonneg`, `PDE.IsOnePhaseStefanSolution.monotoneOn_s`, and `PDE.IsOnePhaseStefanSolution.le_s`.
4. **Global integral and differential enthalpy conservation**: `PDE.IsOnePhaseStefanSolution.stefanTotalEnthalpy_sub_zero_eq_integral`, `PDE.IsOnePhaseStefanSolution.hasDerivWithinAt_stefanTotalEnthalpy`, `PDE.IsOnePhaseStefanSolution.hasDerivAt_stefanTotalEnthalpy`, and `PDE.IsOnePhaseStefanSolution.s_le_linear_of_flux_le`.
5. **Unconditional stationary-equilibrium uniqueness and negative-flux sharpness**: `PDE.eq_stationary_of_zero_flux` and `PDE.not_temp_ge_of_const_neg_flux`.

**Main declarations**

- `PDE.stefanSlab`, `PDE.isCompact_stefanSlab`, `PDE.integral_retracted_upper_sub_eq`.
- `PDE.IsOnePhaseStefanSolution.le_temp_of_nonneg_flux`: weak parabolic minimum principle.
- `PDE.IsOnePhaseStefanSolution.derivWithin_T_interface_nonpos`, `PDE.IsOnePhaseStefanSolution.derivWithin_s_nonneg`, `PDE.IsOnePhaseStefanSolution.monotoneOn_s`, `PDE.IsOnePhaseStefanSolution.le_s`: interface gradient sign and monotonicity.
- `PDE.IsOnePhaseStefanSolution.stefanTotalEnthalpy_sub_zero_eq_integral`, `PDE.IsOnePhaseStefanSolution.hasDerivWithinAt_stefanTotalEnthalpy`, `PDE.IsOnePhaseStefanSolution.hasDerivAt_stefanTotalEnthalpy`, `PDE.IsOnePhaseStefanSolution.s_le_linear_of_flux_le`: global enthalpy balance and linear interface upper bound.
- `PDE.eq_stationary_of_zero_flux`, `PDE.not_temp_ge_of_const_neg_flux`: stationary equilibrium uniqueness and negative-flux sharpness witness.

**Sources**: [Rubinšteĭn 2016](https://doi.org/10.1090/mmono/027), *The Stefan Problem*; [Cannon & Browder 1984](https://doi.org/10.1017/cbo9781139086967), *The One-Dimensional Heat Equation*; [Fasano & Primicerio 1977](https://doi.org/10.1016/0022-247x(77)90256-6), *General free-boundary problems for the heat equation, I*; [Meirmanov 1992](https://doi.org/10.1515/9783110846720), *The Stefan Problem*; [Fasano & Primicerio 1977](https://doi.org/10.1016/0022-247x(77)90239-6), *General free-boundary problems for the heat equation, II*; [Caffarelli 1977](https://doi.org/10.1007/bf02392236), *The regularity of free boundaries in higher dimensions*


### Monotone Comparison, Data Regularization, and Uniqueness for the One-Phase Stefan Problem

`PaperLib.Analysis.PDE.OnePhaseStefan.MonotoneUniqueness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/OnePhaseStefan/MonotoneUniqueness.lean) · 5 public theorems · 0 definitions · 1,404 lines

Affine nondimensionalization, strict monotone comparison via a tilted-sine parabolic barrier, quadratic `C¹` initial-data majorants, and global classical well-posedness for the one-phase Stefan problem (under standard Lean axioms):

1. **Affine nondimensionalization and general existence** (`exists_isOnePhaseStefanSolution_general`): transfers normalized existence from `(1, 1, 1, 0)` to arbitrary positive parameters `(α, β, k, Tm)`.
2. **Strict monotone comparison** (`strict_comparison_normalized`): for `0 < s₀₁ < s₀₂`, `0 ≤ u₀₁ ≤ u₀₂`, and `0 ≤ q₁ ≤ q₂`, proves `s₁ t < s₂ t` and `u₁ · t ≤ u₂ · t` on `[0, s₁ t]` for all `t ≥ 0` via enthalpy conservation and a tilted-sine Hopf barrier at any hypothetical first interface contact time.
3. **`C¹([0, s₀ + δ])` majorants and uniqueness** (`isOnePhaseStefanSolution_normalized_unique`, `isOnePhaseStefanSolution_general_unique`, `exists_unique_isOnePhaseStefanSolution`): regularizing `(s₀, u₀)` from above by `(s₀ + δ, u₀_δ)` (`δ → 0⁺`) proves physical-domain uniqueness and completes Cannon–Fasano–Primicerio global classical well-posedness.

**Main declarations**

- `PaperLib.PDE.strict_comparison_normalized`.
- `PaperLib.PDE.exists_isOnePhaseStefanSolution_general`, `PaperLib.PDE.isOnePhaseStefanSolution_normalized_unique`, `PaperLib.PDE.isOnePhaseStefanSolution_general_unique`, `PaperLib.PDE.exists_unique_isOnePhaseStefanSolution`.

**Literature-linked results**

- *theorem, close match* — Proves affine nondimensionalization, strict monotone comparison, uniqueness, and well-posedness of classical one-phase Stefan solutions. (5 declarations; Cannon & Hill 1967; Cannon & Primicerio 1971; Fasano & Primicerio 1977)

**Sources**: [Cannon & Hill 1967](https://doi.org/10.1512/iumj.1968.17.17001), *Existence, Uniqueness, Stability, and Monotone Dependence in a Stefan Problem for the Heat Equation*; [Cannon & Primicerio 1971](https://doi.org/10.1016/0022-247x(71)90223-x), *Remarks on the one-phase Stefan problem for the heat equation with the flux prescribed on the fixed boundary*; [Fasano & Primicerio 1977](https://doi.org/10.1016/0022-247x(77)90239-6), *General free-boundary problems for the heat equation, II*; [Rubinšteĭn 2016](https://doi.org/10.1090/mmono/027), *The Stefan Problem*; [Meirmanov 1992](https://doi.org/10.1515/9783110846720), *The Stefan Problem*


### Single-Layer Heat Potentials on Moving Curves and Unified Normal-Derivative Jump

`PaperLib.Analysis.PDE.OnePhaseStefan.SingleLayerPotential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/OnePhaseStefan/SingleLayerPotential.lean) · 25 public theorems · 3 definitions · 1,423 lines

Flags: 3 formalization caveats

Single-layer heat potentials `curvePotential T γ μ` along moving curves `γ` with bounded measurable densities `μ` on `[0, T]`, off-curve `C^{2,1}` regularity via causal kernel vanishing across `t = τ`, and the unified two-sided normal-derivative jump formula along Lipschitz curves (under standard Lean axioms):

1. **Weakly singular square-root integrals** (`intervalIntegrable_inv_sqrt_sub`, `integral_inv_sqrt_sub`) and Lipschitz spatial difference bound for `causalHeatKernelX`.
2. **Causal single-layer curve potential and derivatives** (`curvePotential`, `curvePotentialX`, `curvePotentialXX`): horizon truncation `[0, T] → [0, t]`, horizon invariance, reflection symmetry, joint continuity on `ℝ × (-∞, T]`, and uniform spatial decay as `x → +∞`.
3. **Off-curve `C^{2,1}` smoothness and heat equation**: at every `(x₀, t₀)` with `x₀ ≠ γ(t₀)`, `curvePotentialX` and `curvePotentialXX` are jointly continuous and `∂_t S = ∂_{xx} S`.
4. **Unified normal-derivative jump along Lipschitz curves** (`tendsto_curvePotentialX_gt`, `tendsto_curvePotentialX_lt`): joint non-tangential/parabolic limits `∓(1/2) μ(t₀) + S_x(γ(t₀), t₀)` from `{x > γ(t)}` and `{x < γ(t)}` at continuity points `t₀ ∈ (0, T]` of `μ`.

**Main declarations**

- `PaperLib.PDE.integral_inv_sqrt_sub`.
- `PaperLib.PDE.curvePotential`, `PaperLib.PDE.curvePotentialX`, `PaperLib.PDE.curvePotentialXX`.
- `PaperLib.PDE.continuousOn_curvePotential`, `PaperLib.PDE.abs_curvePotential_le_div_sub`, `PaperLib.PDE.offCurve_c21_curvePotential`.
- `PaperLib.PDE.tendsto_curvePotentialX_gt`, `PaperLib.PDE.tendsto_curvePotentialX_lt`.

**Literature-linked results**

- *theorem, close match* — Proves off-curve smoothness, heat-equation satisfaction, and normal-derivative jump relations across moving Stefan interfaces. (25 declarations; Fasano & Primicerio 1977; Sherman 1970)

**Sources**: [Fasano & Primicerio 1977](https://doi.org/10.1016/0022-247x(77)90256-6), *General free-boundary problems for the heat equation, I*; [Sherman 1970](https://doi.org/10.1090/qam/282082), *A general one-phase Stefan problem*; [Cannon & Browder 1984](https://doi.org/10.1017/cbo9781139086967), *The One-Dimensional Heat Equation*; [Caffarelli & Salsa 2005](https://doi.org/10.1090/gsm/068), *A Geometric Approach to Free Boundary Problems*


### Volterra Integral Operator, Square-Root Contraction Estimate, and Horizon Uniqueness

`PaperLib.Analysis.PDE.OnePhaseStefan.VolterraContraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/OnePhaseStefan/VolterraContraction.lean) · 7 public theorems · 2 definitions · 1,096 lines

Flags: 2 formalization caveats

Volterra free-boundary integral operator, on-curve continuity, unified `O(√(t - t_s))` contraction estimate, and finite-horizon uniqueness for `IsHorizonVolterraPair` (under standard Lean axioms):

1. **Volterra curve and integral operator** (`volterraCurve`, `volterraIntegralOp`): Lipschitz/boundedness properties (`volterraCurve_lip_and_bdd`), weakly singular history integral (`integral_inv_mul_sqrt_sub_le`), on-curve continuity (`continuousOn_onCurve_curvePotentialX`), and full `[0, T]` continuity (`continuousOn_volterraIntegralOp`).
2. **Unified `O(√(t - t_s))` Volterra Lipschitz estimate** (`abs_volterraIntegralOp_sub_le`) and **horizon Volterra uniqueness** (`volterraPair_unique`).

**Main declarations**

- `PaperLib.PDE.volterraCurve`, `PaperLib.PDE.volterraIntegralOp`.
- `PaperLib.PDE.volterraCurve_lip_and_bdd`, `PaperLib.PDE.continuousOn_onCurve_curvePotentialX`, `PaperLib.PDE.continuousOn_volterraIntegralOp`.
- `PaperLib.PDE.abs_volterraIntegralOp_sub_le`, `PaperLib.PDE.volterraPair_unique`.

**Literature-linked results**

- *theorem, close match* — Proves on-curve continuity, O(sqrt(t - t_s)) contraction estimates, and local uniqueness of Volterra integral pairs. (7 declarations; Fasano & Primicerio 1977; Sherman 1971)

**Sources**: [Fasano & Primicerio 1977](https://doi.org/10.1016/0022-247x(77)90256-6), *General free-boundary problems for the heat equation, I*; [Sherman 1971](https://doi.org/10.1137/0120058), *General One-Phase Stefan Problems and Free Boundary Problems for the Heat Equation with Cauchy Data Prescribed on the Free Boundary*; [Cannon & Browder 1984](https://doi.org/10.1017/cbo9781139086967), *The One-Dimensional Heat Equation*; [Rubinšteĭn 2016](https://doi.org/10.1090/mmono/027), *The Stefan Problem*


### Uniform Step Continuation and Global Normalized Stefan Existence

`PaperLib.Analysis.PDE.OnePhaseStefan.VolterraExistence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/OnePhaseStefan/VolterraExistence.lean) · 2 public theorems · 0 definitions · 669 lines

Global finite-horizon Volterra existence by uniform step continuation and global classical existence for the normalized (`α = β = k = 1`, `Tm = 0`) one-phase Stefan problem (under standard Lean axioms):

1. **Elementary geometric contraction** (`exists_fixed_of_half_contraction`): fixed-point existence for `(1 / 2)`-contractive operators preserving past history on `[0, t₀]` and a closed uniform ball on `[0, T₁]`.
2. **Uniform horizon continuation and global normalized existence** (`exists_volterraPair_horizon`, `exists_isOnePhaseStefanSolution_normalized`): resetting `s ≥ s₀` and `|v| ≤ max G (max B 0)` at every step via `BarrierEstimates` advances across `[0, T_max]` in fixed steps `Δ ≤ η_step`, and continuation across `T_max = n + 1` yields `PDE.IsOnePhaseStefanSolution 1 1 1 0 s₀ u₀ q u s`.

**Main declarations**

- `PaperLib.PDE.exists_volterraPair_horizon`, `PaperLib.PDE.exists_isOnePhaseStefanSolution_normalized`.

**Literature-linked results**

- *theorem, close match* — Proves uniform step continuation for finite-horizon Volterra pairs and global classical existence for normalized one-phase Stefan problems. (2 declarations; Fasano & Primicerio 1977; Cannon & Primicerio 1971; Sherman 1971)

**Sources**: [Fasano & Primicerio 1977](https://doi.org/10.1016/0022-247x(77)90088-9), *General free-boundary problems for the heat equation, III*; [Cannon & Primicerio 1971](https://doi.org/10.1016/0022-247x(71)90223-x), *Remarks on the one-phase Stefan problem for the heat equation with the flux prescribed on the fixed boundary*; [Sherman 1971](https://doi.org/10.1137/0120058), *General One-Phase Stefan Problems and Free Boundary Problems for the Heat Equation with Cauchy Data Prescribed on the Free Boundary*; [Rubinšteĭn 2016](https://doi.org/10.1090/mmono/027), *The Stefan Problem*; [Cannon & Browder 1984](https://doi.org/10.1017/cbo9781139086967), *The One-Dimensional Heat Equation*


### Global Classical Well-Posedness for the One-Phase Stefan Problem

`PaperLib.Analysis.PDE.OnePhaseStefan.WellPosedness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/OnePhaseStefan/WellPosedness.lean) · 13 public theorems · 2 definitions · 376 lines

Flags: 2 formalization caveats

This module establishes the canonical Cannon–Fasano–Primicerio global classical existence and uniqueness theorem for the one-dimensional one-phase Stefan free-boundary problem on $[0, \infty)$ under $C^1([0, s_0])$ compatible superheated initial profiles and piecewise continuous bounded nonnegative boundary fluxes, derives its qualitative consequences and canonical solution selectors, and records base cases and hypothesis-sharpness witnesses under standard Lean axioms:

1. **Global classical well-posedness theorem**: `PDE.cannon_fasano_primicerio_onePhaseStefan_wellPosed` (Cannon 1984, Ch. 17, Thms. 17.3.1 & 17.4.1; Fasano–Primicerio 1977; Friedman 1964, Ch. 8; Gupta 2017, Ch. 3–4).
2. **Coherent canonical selectors (under standard Lean axioms)**: `PDE.onePhaseStefanTemp` and `PDE.onePhaseStefanInterface` select a compatible pair `(T, s)` from a single witness choice whenever a classical solution exists, defaulting to `(fun _ _ ↦ Tm, fun _ ↦ s₀)` otherwise.
3. **Qualitative well-posedness and selector consequences**: `PDE.exists_isOnePhaseStefanSolution_with_bounds`, `PDE.exists_isOnePhaseStefanSolution_of_continuousOn`, `PDE.isOnePhaseStefanSolution_onePhaseStefan`, and `PDE.onePhaseStefan_unique`.
4. **Explicit base cases and sharpness counterexamples**: `PDE.exists_unique_isOnePhaseStefanSolution_stationary` proves global existence and physical-domain uniqueness directly for $(T_0 \equiv T_{\mathrm{m}}, q \equiv 0)$; `PDE.isOnePhaseStefanSolution_onePhaseStefan_travelingWave` instantiates the selectors on speed-$c$ traveling waves ($c \ge 0$); and `PDE.not_exists_nonneg_isOnePhaseStefanSolution_of_neg_flux` (alongside `PDE.not_exists_isOnePhaseStefanSolution_of_ne` in `Defs`) establish sharpness of $q \ge 0$ and $T_0(s_0) = T_{\mathrm{m}}$.

**Main declarations**

- `PDE.cannon_fasano_primicerio_onePhaseStefan_wellPosed`: canonical global classical existence and physical-domain uniqueness theorem.
- `PDE.onePhaseStefanTemp`, `PDE.onePhaseStefanInterface`: coherent canonical temperature and interface selectors.
- `PDE.exists_isOnePhaseStefanSolution_with_bounds`, `PDE.exists_isOnePhaseStefanSolution_of_continuousOn`: well-posedness with positivity, interface monotonicity, enthalpy balance, and linear interface bounds.
- `PDE.isOnePhaseStefanSolution_onePhaseStefan`, `PDE.onePhaseStefan_unique`: specification and uniqueness for the canonical selectors.
- `PDE.exists_unique_isOnePhaseStefanSolution_stationary`, `PDE.isOnePhaseStefanSolution_onePhaseStefan_travelingWave`, `PDE.not_exists_nonneg_isOnePhaseStefanSolution_of_neg_flux`: explicit base cases and hypothesis-sharpness witnesses.

**Literature-linked results**

- *theorem, exact match* — Global classical existence, physical-domain uniqueness, positivity, enthalpy balance, and linear interface bounds for the 1D one-phase Stefan problem under prescribed nonnegative boundary flux. (5 declarations; Cannon & Primicerio 1971; Fasano & Primicerio 1977; Fasano & Primicerio 1977; Cannon & Browder 1984)
- *theorem, close match* — Definitional unfoldings, specification, uniqueness, and traveling-wave instantiation for the Classical.choose Stefan solution selectors. (6 declarations; Cannon & Primicerio 1971; Fasano & Primicerio 1977; Fasano & Primicerio 1977; Cannon & Browder 1984)
- *theorem, narrower than source* — Explicit stationary-equilibrium uniqueness base case and negative-flux nonexistence counterexample demonstrating sharpness of the q ≥ 0 hypothesis. (2 declarations; Cannon & Primicerio 1971; Cannon & Browder 1984)

**Sources**: [Rubinšteĭn 2016](https://doi.org/10.1090/mmono/027), *The Stefan Problem*; [Meirmanov 1992](https://doi.org/10.1515/9783110846720), *The Stefan Problem*; [Cannon & Browder 1984](https://doi.org/10.1017/cbo9781139086967), *The One-Dimensional Heat Equation*; [Cannon & Primicerio 1971](https://doi.org/10.1016/0022-247x(71)90223-x), *Remarks on the one-phase Stefan problem for the heat equation with the flux prescribed on the fixed boundary*; [Fasano & Primicerio 1977](https://doi.org/10.1016/0022-247x(77)90256-6), *General free-boundary problems for the heat equation, I*; [Fasano & Primicerio 1977](https://doi.org/10.1016/0022-247x(77)90239-6), *General free-boundary problems for the heat equation, II*


### Stampacchia Truncations, Compact Support, and Essential Boundary Limits in `W1Phi`

`PaperLib.Analysis.PDE.OrliczElliptic.BoundaryTruncation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/OrliczElliptic/BoundaryTruncation.lean) · 23 public theorems · 7 definitions · 793 lines

This module develops Stampacchia truncations `PaperLib.MeasureTheory.W1Phi.posPartAbove`, `PaperLib.MeasureTheory.W1Phi.posPart`, and `PaperLib.MeasureTheory.W1Phi.negPart` on `PaperLib.MeasureTheory.W1Phi E Φ μ Ω`, gradient vanishing on level sets, compact-support and continuity criteria for membership in `PaperLib.MeasureTheory.W1Phi0 E Φ μ Ω`, and the essential boundary limit predicates `PaperLib.MeasureTheory.HasEssBoundaryUpperLimitOn`, `PaperLib.MeasureTheory.HasEssBoundaryLowerLimitOn`, and `PaperLib.MeasureTheory.HasEssBoundaryLimitOn` bridging to `PaperLib.MeasureTheory.W1Phi0`.

**Main declarations**

- `PaperLib.MeasureTheory.W1Phi.hasWeakFDerivOn_posPartAbove`, `PaperLib.MeasureTheory.W1Phi.posPartAbove`, `PaperLib.MeasureTheory.W1Phi.posPart`, `PaperLib.MeasureTheory.W1Phi.negPart`, `PaperLib.MeasureTheory.W1Phi.value_posPartAbove_ae`, `PaperLib.MeasureTheory.W1Phi.gradient_posPartAbove_ae`, `PaperLib.MeasureTheory.W1Phi.value_posPart_ae`, `PaperLib.MeasureTheory.W1Phi.gradient_posPart_ae`, `PaperLib.MeasureTheory.W1Phi.gradient_ae_eq_zero_on_level_set`.
- `PaperLib.MeasureTheory.W1Phi.mem_w1Phi0Submodule_of_isCompact`, `PaperLib.MeasureTheory.W1Phi.continuous_posPartAbove`, `PaperLib.MeasureTheory.W1Phi.posPartAbove_mem_w1Phi0Submodule`, `PaperLib.MeasureTheory.W1Phi.posPart_mem_w1Phi0Submodule`.
- `PaperLib.MeasureTheory.HasEssBoundaryUpperLimitOn`, `PaperLib.MeasureTheory.HasEssBoundaryLowerLimitOn`, `PaperLib.MeasureTheory.HasEssBoundaryLimitOn`, `PaperLib.MeasureTheory.HasEssBoundaryLimitOn.upper`, `PaperLib.MeasureTheory.HasEssBoundaryLimitOn.lower`, `PaperLib.MeasureTheory.HasEssBoundaryLimitOn.neg`, `PaperLib.MeasureTheory.HasEssBoundaryLimitOn.sub_const`, `PaperLib.MeasureTheory.W1Phi.posPartAbove_mem_w1Phi0Submodule_of_essBoundaryUpperLimit`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for Stampacchia truncations, gradient vanishing on level sets, compact-support criteria for W^{1,Phi}_0, and essential boundary limits. (23 declarations; Donaldson 1971; Cianchi 2009; Fuchs & Gongbao 1999; Ziemer 1989)

**Sources**: [Kinderlehrer & Stampacchia 2000](https://doi.org/10.1137/1.9780898719451), *An Introduction to Variational Inequalities and Their Applications*; [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Donaldson 1971](https://doi.org/10.1016/0022-0396(71)90009-x), *Nonlinear elliptic boundary value problems in Orlicz-Sobolev spaces*; [Cianchi 2009](https://doi.org/10.1007/s00209-009-0578-8), *Orlicz–Sobolev boundary trace embeddings*; [Fuchs & Gongbao 1999](https://doi.org/10.1007/s000130050335), *L^infty-bounds for elliptic equations on Orlicz-Sobolev spaces*; [Ziemer 1989](https://doi.org/10.1007/978-1-4612-1015-3), *Weakly Differentiable Functions*


### Inhomogeneous Orlicz–Sobolev Spaces on Open Domains

`PaperLib.Analysis.PDE.OrliczElliptic.DomainSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/OrliczElliptic/DomainSpace.lean) · 38 public theorems · 11 definitions · 1,274 lines

This module develops the inhomogeneous Orlicz–Sobolev Banach spaces `PaperLib.MeasureTheory.W1Phi E Φ μ Ω` and their homogeneous-Dirichlet closed subspaces `PaperLib.MeasureTheory.W1Phi0 E Φ μ Ω` on an open subset `Ω` of a finite-dimensional real inner product space `E`, together with reflexivity under two-sided Simonenko scaling bounds, the continuous embedding into `TauCeti.W1p μ Ω 1`, and the sharp Orlicz–Poincaré modular inequality on bounded Euclidean domains. Stampacchia truncations, compact-support approximation, and essential boundary limit criteria are developed in `PaperLib.Analysis.PDE.OrliczElliptic.BoundaryTruncation`.

**Main declarations**

- `PaperLib.MeasureTheory.luxemburgNorm_le_max_rpow_integral`, `PaperLib.MeasureTheory.OrliczSpace.surjective_inclusionInDoubleDual`: modular-to-Luxemburg upper bound and reflexivity of `OrliczSpace E Φ ν` under `1 < ℓ ≤ m`.
- `PaperLib.MeasureTheory.W1Phi`, `PaperLib.MeasureTheory.W1Phi.ext`, `PaperLib.MeasureTheory.W1Phi.norm_def`, `PaperLib.MeasureTheory.W1Phi.instNormedAddCommGroup`, `PaperLib.MeasureTheory.W1Phi.instNormedSpace`, `PaperLib.MeasureTheory.W1Phi.instCompleteSpace`, `PaperLib.MeasureTheory.W1Phi.surjective_inclusionInDoubleDual`, `PaperLib.MeasureTheory.W1Phi.valueL`, `PaperLib.MeasureTheory.W1Phi.gradientL`, `PaperLib.MeasureTheory.W1Phi.ofTestFunctionₗ`, `PaperLib.MeasureTheory.W1Phi.const`, `PaperLib.MeasureTheory.W1Phi.restrict`, `PaperLib.MeasureTheory.W1Phi.ofContDiffOn`, `PaperLib.MeasureTheory.w1Phi0Submodule`, `PaperLib.MeasureTheory.W1Phi0`, `PaperLib.MeasureTheory.w1Phi0Submodule_subset_of_isClosed`.
- `PaperLib.MeasureTheory.W1Phi.toW1pOneCLM`, `PaperLib.MeasureTheory.W1Phi.toW1pOneCLM_mem_w1p0Submodule`, `PaperLib.MeasureTheory.W1Phi.integral_div_diam_le_integral_gradient`, `PaperLib.MeasureTheory.nontrivial_w1Phi0_unitBall_fin2`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for inhomogeneous Orlicz-Sobolev Banach spaces W^{1,Phi} and homogeneous-Dirichlet subspaces W^{1,Phi}_0 on open domains and reflexivity. (38 declarations; Donaldson 1974; Donaldson 1971; Donaldson & Trudinger 1971; Méndez & Lang 2019)

**Sources**: [Harjulehto & Hästö 2019](https://doi.org/10.1007/978-3-030-15100-3), *Orlicz Spaces and Generalized Orlicz Spaces*; [Chlebicka, Gwiazda, Świerczewska-Gwiazda & Wróblewska-Kamińska 2021](https://doi.org/10.1007/978-3-030-88856-5), *Partial Differential Equations in Anisotropic Musielak-Orlicz Spaces*; [Donaldson 1974](https://doi.org/10.1016/0022-0396(74)90012-6), *Inhomogeneous Orlicz-Sobolev spaces and nonlinear parabolic initial value problems*; [Donaldson 1971](https://doi.org/10.1016/0022-0396(71)90009-x), *Nonlinear elliptic boundary value problems in Orlicz-Sobolev spaces*; [Donaldson & Trudinger 1971](https://doi.org/10.1016/0022-1236(71)90018-8), *Orlicz-Sobolev spaces and imbedding theorems*; [Méndez & Lang 2019](https://doi.org/10.1201/9781498762618), *Analysis on Function Spaces of Musielak-Orlicz Type*


### Lieberman $(PC)$–$(QC)$ Orlicz Profiles and Nonlinear $g$-Laplacian Flux Vector Fields

`PaperLib.Analysis.PDE.OrliczElliptic.LiebermanProfile` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/OrliczElliptic/LiebermanProfile.lean) · 71 public theorems · 4 definitions · 1,187 lines

Flags: 1 formalization caveat

Structural theory of Lieberman's primitive and quotient conditions $(PC)$–$(QC)$ for real-valued Krasnosel'skii–Rutickii $N$-functions `G : ℝ → ℝ` with right-derivative density `g : ℝ → ℝ` and exponents `0 < δ₀ ≤ g₀`, together with the associated nonlinear flux vector field `orliczFlux g ξ = (g ‖ξ‖ / ‖ξ‖) • ξ` on real inner product spaces.

**Main declarations**

- `PaperLib.MeasureTheory.IsLiebermanProfile`, `PaperLib.MeasureTheory.isLiebermanProfile_def`, `PaperLib.MeasureTheory.isLiebermanProfile_iff`, `PaperLib.MeasureTheory.IsLiebermanProfile.map_zero_deriv`, `PaperLib.MeasureTheory.IsLiebermanProfile.pos_of_pos`, `PaperLib.MeasureTheory.IsLiebermanProfile.strictMonoOn_Ici`, `PaperLib.MeasureTheory.IsLiebermanProfile.hasDerivAt_all`, `PaperLib.MeasureTheory.IsLiebermanProfile.tendsto_deriv_atTop`.
- `PaperLib.MeasureTheory.IsLiebermanProfile.deriv_scaling_bounds`, `PaperLib.MeasureTheory.IsLiebermanProfile.contDiff_one`, `PaperLib.MeasureTheory.IsLiebermanProfile.contDiffOn_two_compl_zero`, `PaperLib.MeasureTheory.isLiebermanProfile_rpow_three_halves`, `PaperLib.MeasureTheory.not_contDiffAt_two_rpow_three_halves`, `PaperLib.MeasureTheory.IsLiebermanProfile.mul_div_le_and_le_mul_div`, `PaperLib.MeasureTheory.IsLiebermanProfile.hasScalingBounds`, `PaperLib.MeasureTheory.IsLiebermanProfile.hasScalingBounds_nComplement`, `PaperLib.MeasureTheory.IsLiebermanProfile.nComplement_deriv_eq`, `PaperLib.MeasureTheory.IsLiebermanProfile.le_nComplement_deriv`, `PaperLib.MeasureTheory.IsLiebermanProfile.nComplement_deriv_le`, `PaperLib.MeasureTheory.IsLiebermanProfile.nComplement_one_le`.
- `PaperLib.MeasureTheory.IsLiebermanProfile.const_mul`, `PaperLib.MeasureTheory.IsLiebermanProfile.comp_mul_right`, `PaperLib.MeasureTheory.IsLiebermanProfile.add_smul`, `PaperLib.MeasureTheory.isLiebermanProfile_rpow`, `PaperLib.MeasureTheory.isLiebermanProfile_rpow_mul_log`, `PaperLib.MeasureTheory.twoSlopeDensity`, `PaperLib.MeasureTheory.twoSlopeNFunction`, `PaperLib.MeasureTheory.isLiebermanProfile_twoSlope`, `PaperLib.MeasureTheory.convexOn_Ici_twoSlopeDensity`, `PaperLib.MeasureTheory.twoSlopeDensity_lt_sq`.
- `PaperLib.MeasureTheory.orliczFlux`, `PaperLib.MeasureTheory.norm_orliczFlux`, `PaperLib.MeasureTheory.continuous_orliczFlux`, `PaperLib.MeasureTheory.memOrlicz_nComplement_orliczFlux`, `PaperLib.MeasureTheory.IsLiebermanProfile.inner_orliczFlux_sub_nonneg`, `PaperLib.MeasureTheory.IsLiebermanProfile.inner_orliczFlux_sub_pos`, `PaperLib.MeasureTheory.IsLiebermanProfile.inner_orliczFlux_sub_ge_of_one_le`, `PaperLib.MeasureTheory.not_exists_orliczFlux_coercivity_independent_of_g0`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for Lieberman (PC)-(QC) Orlicz profile conditions for Krasnosel'skii-Rutickii N-functions and nonlinear g-Laplacian flux vector fields. (70 declarations; Lieberman 1992; Chlebicka, Gwiazda, Świerczewska-Gwiazda & Wróblewska-Kamińska 2021; Harjulehto & Hästö 2019; Fuchs & Gongbao 1999)

**Sources**: [Bensoussan & Frehse 2002](https://doi.org/10.1007/978-3-662-12905-0), *Regularity Results for Nonlinear Elliptic Systems and Applications*; [Han 2016](https://doi.org/10.1090/gsm/171), *Nonlinear Elliptic Equations of the Second Order*; [Lieberman 1992](https://doi.org/10.4064/-27-2-295-308), *On the natural generalization of the natural conditions of Ladyzhenskaya and Ural'tseva*; [Chlebicka, Gwiazda, Świerczewska-Gwiazda & Wróblewska-Kamińska 2021](https://doi.org/10.1007/978-3-030-88856-5), *Partial Differential Equations in Anisotropic Musielak-Orlicz Spaces*; [Harjulehto & Hästö 2019](https://doi.org/10.1007/978-3-030-15100-3), *Orlicz Spaces and Generalized Orlicz Spaces*; [Fuchs & Gongbao 1999](https://doi.org/10.1007/s000130050335), *L^infty-bounds for elliptic equations on Orlicz-Sobolev spaces*


### Exterior Reifenberg-Flat Domains, Conical Comparison, and Shifted Half-Ball Geometry

`PaperLib.Analysis.PDE.OrliczElliptic.ReifenbergFlat` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/OrliczElliptic/ReifenbergFlat.lean) · 73 public theorems · 9 definitions · 975 lines

This module develops exterior $\delta$-Reifenberg flatness at boundary points of subsets $\Omega \subseteq \mathbb{R}^n$, its equivalence with scale-by-scale unit-normal half-space traps via Householder reflections, its comparison with the local exterior cone condition, the shifted half-ball geometry used in iterative barrier arguments, and positive and negative geometric benchmarks.

**Main declarations**

- `PaperLib.Metric.lastFin`, `PaperLib.Metric.lastBasisVec`, `PaperLib.Metric.norm_lastBasisVec`, `PaperLib.Metric.inner_lastBasisVec`: the vertical coordinate index $n - 1$ in `Fin n` and the unit vertical basis vector $e_n$ in `EuclideanSpace ℝ (Fin n)`.
- `PaperLib.Metric.IsExteriorReifenbergFlatAtWithin`, `PaperLib.Metric.IsExteriorReifenbergFlatAt`: fixed-scale and local exterior $\delta$-Reifenberg flatness at $x_0 \in \partial \Omega$ via isometric Euclidean coordinate charts `EuclideanSpace ℝ (Fin n) ≃ᵃⁱ[ℝ] EuclideanSpace ℝ (Fin n)`, with monotonicity, affine-isometric invariance, dilation invariance, and the unit-normal characterizations `PaperLib.Metric.isExteriorReifenbergFlatAtWithin_iff_unitNormal` and `PaperLib.Metric.isExteriorReifenbergFlatAt_iff_unitNormal`.
- `PaperLib.Metric.HasExteriorConeConditionAtWithin`, `PaperLib.Metric.HasExteriorConeConditionAt`, `PaperLib.Metric.HasExteriorConeConditionAtWithin.isExteriorReifenbergFlatAtWithin`, `PaperLib.Metric.HasExteriorConeConditionAtWithin.isExteriorReifenbergFlatAtWithin_of_isOpen`, `PaperLib.Metric.HasExteriorConeConditionAt.isExteriorReifenbergFlatAt`: local exterior cone condition of slope $\delta$ and its implication of exterior $\delta$-Reifenberg flatness.
- `PaperLib.Metric.shiftedHalfBallCenter`, `PaperLib.Metric.shiftedHalfBall`, `PaperLib.Metric.shiftedFlatBottom`, `PaperLib.Metric.frontier_shiftedHalfBall_subset`, `PaperLib.Metric.closure_shiftedHalfBall_subset_ball`, `PaperLib.Metric.frontier_inter_shiftedHalfBall_subset`, `PaperLib.Metric.mem_shiftedHalfBall_of_vertical`: vertically shifted half-balls and boundary decompositions for barrier iteration.
- `PaperLib.Metric.hasExteriorConeConditionAtWithin_upperHalfSpace`, `PaperLib.Metric.isExteriorReifenbergFlatAtWithin_upperHalfSpace`, `PaperLib.Metric.isExteriorReifenbergFlatAt_ball`, `PaperLib.Metric.not_isExteriorReifenbergFlatAt_punctured_unitBall`, `PaperLib.Metric.not_isExteriorReifenbergFlatAt_threeQuarterPlane_half`: positive benchmarks on upper half-spaces and open Euclidean balls, and negative witnesses on the punctured disk and planar three-quarter space.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for exterior delta-Reifenberg-flat domains, scale-by-scale half-space traps via Householder reflections, exterior cone comparison, and shifted half-balls. (73 declarations; Reifenberg 1960; Byun & Wang 2004; Mengesha & Phuc 2011; Jia, Li & Wang 2007)

**Sources**: [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Maz'ya 2011](https://doi.org/10.1007/978-3-642-15564-2), *Sobolev Spaces*; [Reifenberg 1960](https://doi.org/10.1007/bf02547186), *Solution of the Plateau problem for m-dimensional surfaces of varying topological type*; [Byun & Wang 2004](https://doi.org/10.1002/cpa.20037), *Elliptic equations with BMO coefficients in Reifenberg domains*; [Mengesha & Phuc 2011](https://doi.org/10.1007/s00205-011-0446-7), *Global Estimates for Quasilinear Elliptic Equations on Reifenberg Flat Domains*; [Jia, Li & Wang 2007](https://doi.org/10.1016/j.jmaa.2006.12.081), *Regularity theory in Orlicz spaces for elliptic equations in Reifenberg domains*; [Lemenant, Milakis & Spinolo 2014](https://doi.org/10.5186/aasfm.2014.3907), *On the extension property of Reifenberg-flat domains*


### Normalized Gaussian, Gaussian Integral Identities, and Weighted Spaces `X_θ`

`PaperLib.Analysis.PDE.OrnsteinUhlenbeck.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/OrnsteinUhlenbeck/Basic.lean) · 61 public theorems · 10 definitions · 785 lines

Foundational infrastructure for the Ornstein–Uhlenbeck semigroup on `ℝ^N` (`EuclideanSpace ℝ (Fin N)`) and the Gaussian-weighted Banach spaces `X_θ`:

- the normalized Gaussian `ouGaussian N y = (4π)^{-N/2} exp(-‖y‖² / 4)`, identified with the unit-time heat kernel `TauCeti.heatKernel 1 y`,
- the multidimensional shifted Gaussian integral identity (completing the square) and its Mehler and power-integral specializations,
- the Gaussian-weighted Banach space `GaussianWeightedSpace N θ` (`X_θ`), realized isometrically via the linear isometry equivalence `GaussianWeightedSpace.toBCFLIE` with bounded continuous functions `EuclideanSpace ℝ (Fin N) →ᵇ ℝ`, together with monotonicity embeddings `inclusionL`, `L^1`/`L^r` bounds, the continuous integral functional `integralCLM`, and the normalized Gaussian element `ouGaussianX`,
- the complementary spectral projections `ouProjP` (`f ↦ (∫ f) ρ`) and `ouProjQ` (`I - P`) on `X_θ` for `0 < θ ≤ 1`, with their operator-norm bounds and algebraic projection identities.

**Main declarations**

- `TauCeti.PDE.ouGaussian`, `TauCeti.PDE.ouGaussian_eq_heatKernel_one`, `TauCeti.PDE.ouGaussian_pos`, `TauCeti.PDE.contDiff_ouGaussian`, `TauCeti.PDE.integrable_ouGaussian`, `TauCeti.PDE.integral_ouGaussian_eq_one`: normalized Gaussian and its basic regularity and mass properties.
- `TauCeti.PDE.integrable_exp_neg_mul_norm_sq`, `TauCeti.PDE.integral_exp_neg_mul_norm_sq`, `TauCeti.PDE.integrable_gaussian_shifted`, `TauCeti.PDE.integral_gaussian_shifted`, `TauCeti.PDE.integral_gaussian_mehler`, `TauCeti.PDE.integral_ouGaussian_rpow`, `TauCeti.PDE.integral_ouGaussian_fujita`: multidimensional Gaussian integral identities and power integrals.
- `TauCeti.PDE.GaussianWeightedSpace`, `TauCeti.PDE.GaussianWeightedSpace.toBCFLIE`, `TauCeti.PDE.GaussianWeightedSpace.mkOfBound`, `TauCeti.PDE.GaussianWeightedSpace.inclusionL`, `TauCeti.PDE.GaussianWeightedSpace.integralCLM`, `TauCeti.PDE.ouGaussianX`: Gaussian-weighted Banach space `X_θ`, isometric equivalence with `C_b(ℝ^N)`, monotonicity embedding, integral estimates, and normalized Gaussian element.
- `TauCeti.PDE.ouProjP`, `TauCeti.PDE.ouProjQ`, `TauCeti.PDE.norm_ouProjP_le`, `TauCeti.PDE.norm_ouProjQ_le`: complementary spectral projections `P` and `Q = I - P` on `X_θ`.

**Sources**: [Bogachev 1998](https://doi.org/10.1090/surv/062), *Gaussian Measures*; [Da Prato & Zabczyk 2002](https://doi.org/10.1017/cbo9780511543210), *Second Order Partial Differential Equations in Hilbert Spaces*; [Gallay & Wayne 2002](https://doi.org/10.1007/s002050200200), *Invariant Manifolds and the Long-Time Asymptotics of the Navier-Stokes and Vorticity Equations on R²*; [Gross 1975](https://doi.org/10.2307/2373688), *Logarithmic Sobolev Inequalities*


### Gradient Smoothing and Duhamel Integrals for the Ornstein–Uhlenbeck Semigroup

`PaperLib.Analysis.PDE.OrnsteinUhlenbeck.Duhamel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/OrnsteinUhlenbeck/Duhamel.lean) · 27 public theorems · 7 definitions · 1,475 lines

Gradient smoothing estimates and infinite-horizon / finite-horizon Duhamel integral theory for the Ornstein–Uhlenbeck semigroup on `GaussianWeightedSpace N θ` (`X_θ`):

- spatial differentiation under the integral sign `hasFDerivAt_ouSemigroupFun` and `C¹` regularity `contDiff_one_ouSemigroupFun`,
- the gradient smoothing estimate `exists_ouSemigroup_grad_bound` and its `gradient` equivalent `exists_ouSemigroup_gradient_bound` with kernel weight `ouGradKernelWeight`,
- pointwise Duhamel integrals from `-∞` (`ouDuhamelInfFun`) and from a finite horizon `τ₀` (`ouDuhamelFinFun`),
- bundled `GaussianWeightedSpace N θ`-valued infinite-horizon and finite-horizon Duhamel integrals `ouDuhamelInfX` and `ouDuhamelFinX` for mean-zero continuous sources `g : ℝ → X_{θ₁}` (`0 < θ < θ₁ < 1`), with zero-mean preservation, exponential weighted norm bounds via `ouSpectralGapConst`, time continuity, and semigroup restart identities.

**Main declarations**

- `TauCeti.PDE.ouGradKernelWeight`, `TauCeti.PDE.mehlerKernelFDerivY`, `TauCeti.PDE.hasFDerivAt_ouSemigroupFun`, `TauCeti.PDE.contDiff_one_ouSemigroupFun`, `TauCeti.PDE.exists_ouSemigroup_grad_bound`, `TauCeti.PDE.exists_ouSemigroup_gradient_bound`: spatial differentiability and gradient smoothing on `Q(X_{θ₁})`.
- `TauCeti.PDE.ouDuhamelInfFun`, `TauCeti.PDE.ouDuhamelFinFun`: pointwise infinite-horizon and finite-horizon Duhamel integrals.
- `TauCeti.PDE.ouDuhamelInfX`, `TauCeti.PDE.integral_ouDuhamelInfX_eq_zero`, `TauCeti.PDE.norm_ouDuhamelInfX_le`, `TauCeti.PDE.continuous_ouDuhamelInfX`, `TauCeti.PDE.continuousOn_ouDuhamelInfX`, `TauCeti.PDE.ouDuhamelInfFun_restart`: infinite-horizon Duhamel integral in `X_θ` on `(-∞, T_top]`.
- `TauCeti.PDE.ouDuhamelFinX`, `TauCeti.PDE.integral_ouDuhamelFinX_eq_zero`, `TauCeti.PDE.norm_ouDuhamelFinX_le`, `TauCeti.PDE.continuous_ouDuhamelFinX`, `TauCeti.PDE.continuousOn_ouDuhamelFinX`, `TauCeti.PDE.ouDuhamelFinFun_restart`: finite-horizon Duhamel integral in `X_θ` on `[T_bot, T_top]`.

**Sources**: [Lunardi 1995](https://doi.org/10.1007/978-3-0348-9234-6), *Analytic Semigroups and Optimal Regularity in Parabolic Problems*; [Da Prato & Zabczyk 2002](https://doi.org/10.1017/cbo9780511543210), *Second Order Partial Differential Equations in Hilbert Spaces*; [Gallay & Wayne 2002](https://doi.org/10.1007/s002050200200), *Invariant Manifolds and the Long-Time Asymptotics of the Navier-Stokes and Vorticity Equations on R²*; [Lunardi 1997](https://doi.org/10.1090/s0002-9947-97-01802-3), *On the Ornstein-Uhlenbeck operator in L² spaces with respect to invariant measures*; [Metafune, Pallara & Priola 2002](https://doi.org/10.1006/jfan.2002.3978), *Spectrum of Ornstein-Uhlenbeck Operators in Lp Spaces with Respect to Invariant Measures*


### Ornstein–Uhlenbeck Drift Operator, Gaussian Integration by Parts, and Shifted Gaussian Norms

`PaperLib.Analysis.PDE.OrnsteinUhlenbeck.GaussianIBP` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/OrnsteinUhlenbeck/GaussianIBP.lean) · 59 public theorems · 7 definitions · 1,285 lines

Differential, spectral, and shifted-norm calculus for the normalized Gaussian weight `ρ(y) = (4π)^{-n/2} exp(-‖y‖² / 4)` (`TauCeti.PDE.ouGaussian n`) on `EuclideanSpace ℝ (Fin n)`, proved under standard Lean axioms:

- **Operators**: `ornsteinUhlenbeckDriftOp u y = Δ u y - (1 / 2) * ⟪y, ∇ u y⟫_ℝ` and `ornsteinUhlenbeckShiftOp u y = ornsteinUhlenbeckDriftOp u y + u y`, with linearity and orthogonal invariance under `LinearIsometryEquiv`.
- **Gaussian integration by parts**: `HasModerateGaussianGrowth`, closure laws, integrability against `ouGaussian n`, and `∫ (ornsteinUhlenbeckDriftOp u) v ρ = -∫ ⟪∇u, ∇v⟫_ℝ ρ`, yielding the self-energy identity and `L^2_ρ` symmetry of `ornsteinUhlenbeckShiftOp`.
- **Rescaled Hermite eigenfunctions**: `rescaledHermite`, `rescaledHermite_eq_hermiteℝ`, the 1D Hermite ODE, `mvRescaledHermite`, `ornsteinUhlenbeckShiftOp_mvRescaledHermite`, `L^2_ρ` orthogonality `integral_mvRescaledHermite_mul_eq_zero_of_ne`, and squared-norm positivity.
- **Shifted Gaussian norms `L^{q, r}_ρ`**: `shiftedGaussianNorm`, radius-zero reduction, monotonicity, `L^∞` bounds, action on constants, and `continuousOn_shiftedGaussianNorm_two`.

**Main declarations**

- `MeasureTheory.ornsteinUhlenbeckDriftOp`, `MeasureTheory.ornsteinUhlenbeckShiftOp`.
- `MeasureTheory.HasModerateGaussianGrowth`, `MeasureTheory.integral_ornsteinUhlenbeckDriftOp_mul_ouGaussian`, `MeasureTheory.integral_ornsteinUhlenbeckDriftOp_self_mul_ouGaussian`, `MeasureTheory.integral_ornsteinUhlenbeckShiftOp_symm`.
- `MeasureTheory.rescaledHermite`, `MeasureTheory.rescaledHermite_eq_hermiteℝ`, `MeasureTheory.mvRescaledHermite`, `MeasureTheory.ornsteinUhlenbeckShiftOp_mvRescaledHermite`, `MeasureTheory.integral_mvRescaledHermite_mul_eq_zero_of_ne`, `MeasureTheory.integral_mvRescaledHermite_sq_pos`.
- `MeasureTheory.shiftedGaussianNorm_zero_radius` (bridging `PaperLib.MeasureTheory.shiftedGaussianNorm` from `PaperLib.Analysis.PDE.OrnsteinUhlenbeck.ShiftedGaussianNorm` to `TauCeti.PDE.ouGaussian`).

**Sources**: [Bogachev 1998](https://doi.org/10.1090/surv/062), *Gaussian Measures*; [Da Prato & Zabczyk 2002](https://doi.org/10.1017/cbo9780511543210), *Second Order Partial Differential Equations in Hilbert Spaces*; [Gallay & Wayne 2002](https://doi.org/10.1007/s002050200200), *Invariant Manifolds and the Long-Time Asymptotics of the Navier-Stokes and Vorticity Equations on R²*; [Gross 1975](https://doi.org/10.2307/2373688), *Logarithmic Sobolev Inequalities*; [Lunardi 1997](https://doi.org/10.1090/s0002-9947-97-01802-3), *On the Ornstein-Uhlenbeck operator in L² spaces with respect to invariant measures*


### The Two-Dimensional Lamb–Oseen Vortex, Gaussian-Weighted Spaces, and Linearized Operators

`PaperLib.Analysis.PDE.OrnsteinUhlenbeck.LambOseen` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/OrnsteinUhlenbeck/LambOseen.lean) · 78 public theorems · 20 definitions · 1,458 lines

This module formalizes the self-similar two-dimensional Lamb–Oseen vortex profile, the inverse-Gaussian weighted Hilbert space $\mathcal{Y}$, the smooth polynomial-growth and rapid-Gaussian-decay spaces $\mathcal{S}_*(\mathbb{R}^N)$ and $\mathcal{Z}(\mathbb{R}^N)$, the self-similar Fokker–Planck diffusion and linearized Euler advection operators, and uniform parameter-dependent asymptotic classes on $\mathbb{R}^N = \mathrm{EuclideanSpace}\;\mathbb{R}\; (\mathrm{Fin}\;N)$:

1. **Lamb–Oseen vortex profiles**: the vorticity profile $G(\xi) = \frac{1}{4\pi} e^{-\|\xi\|^2 / 4}$ (`lambOseenVorticity`), the azimuthal velocity field $U_0(\xi) = \frac{1}{2\pi} \frac{\xi^\perp}{\|\xi\|^2}(1 - e^{-\|\xi\|^2 / 4})$ (`lambOseenVelocity`), the streamfunction $\Psi_0(\xi) = \frac{1}{4\pi}(\mathrm{Ein}(\|\xi\|^2 / 4) - \gamma_E)$ (`lambOseenStream`), and the radial weight ratio $A(\xi) = \frac{4}{\|\xi\|^2}(e^{\|\xi\|^2 / 4} - 1)$ (`lambOseenWeight`), together with exact unit mass, vanishing first moments, angular impulse $4$, global $C^1$ differentiability of $\Psi_0$, the Biot–Savart relation $\nabla^\perp \Psi_0 = U_0$, the global Poisson equation $\Delta \Psi_0 = G$, and the radial gradient identity $\nabla \Psi_0(\xi) = -A(\xi) \nabla G(\xi)$.
2. **Inverse-Gaussian Hilbert space $\mathcal{Y}$**: the weight $w(\xi) = e^{\|\xi\|^2 / 4}$ (`gaussianInvWeight`), weighted measure `gaussianInvMeasure N`, Hilbert space `GaussianInvL2 N := Lp ℝ 2 (gaussianInvMeasure N)`, unitary equivalence `gaussianInvL2ToL2 N : GaussianInvL2 N ≃ₗᵢ[ℝ] Lp ℝ 2 volume`, inner-product formula, and membership of $G$ in `GaussianInvL2 2`.
3. **Smooth polynomial-growth & rapid-decay spaces and linearized operators**: `HasPolyGrowthDeriv N` ($\mathcal{S}_*(\mathbb{R}^N)$), bridged via `hasPolyGrowthDeriv_iff_hasTemperateGrowth` to `Function.HasTemperateGrowth`, `IsRapidGaussianSchwartz N` ($\mathcal{Z}(\mathbb{R}^N)$), inclusion of `IsRapidGaussianSchwartz` into $L^1$ and `GaussianInvL2`, the self-similar Fokker–Planck operator `fokkerPlanckDiv N f ξ = Δ f ξ + (1/2) ⟪ξ, ∇ f ξ⟫ + (N/2) f ξ` satisfying `fokkerPlanckDiv 2 lambOseenVorticity = 0`, and the linearized Euler advection operator `eulerAdvectLambOseen` satisfying `eulerAdvectLambOseen lambOseenVorticity = 0`.
4. **Uniform parameter-dependent asymptotic classes**: `IsUniformOrder` ($\mathcal{O}_X(\varepsilon^k)$ on $t \le T_{\mathrm{adv}}(\delta) \delta^{-\sigma}$), `IsUniformPolyOrder` ($\mathcal{O}_{\mathcal{S}_*}(\varepsilon^M)$), and `IsUniformRapidOrder` ($\mathcal{O}_{\mathcal{Z}}(\varepsilon^M)$), with closure laws and nontrivial positive and negative witnesses.

**Main declarations**

- `LambOseenVortex.lambOseenVorticity`, `LambOseenVortex.lambOseenVelocity`, `LambOseenVortex.lambOseenStream`, `LambOseenVortex.lambOseenWeight`, and their `_def` / `@[simp, grind =]` `_apply` / `_zero` API lemmas, `LambOseenVortex.angularImpulse_lambOseenVorticity`, `LambOseenVortex.perpGrad2D_lambOseenStream_eq`, `LambOseenVortex.laplacian_lambOseenStream`, `LambOseenVortex.gradient_lambOseenVorticity`, `LambOseenVortex.gradient_lambOseenStream_eq_neg_lambOseenWeight_smul_gradient`.
- `LambOseenVortex.gaussianInvWeight`, `LambOseenVortex.gaussianInvMeasure`, `LambOseenVortex.GaussianInvL2`, `LambOseenVortex.gaussianInvL2ToL2`, `LambOseenVortex.coeFn_gaussianInvL2ToL2`, `LambOseenVortex.coeFn_gaussianInvL2ToL2_symm`, `LambOseenVortex.GaussianInvL2.inner_eq_integral_volume`, `LambOseenVortex.lambOseenVorticity_memLp_gaussianInv`.
- `LambOseenVortex.HasPolyGrowthDeriv`, `LambOseenVortex.hasPolyGrowthDeriv_iff_hasTemperateGrowth`, `LambOseenVortex.IsRapidGaussianSchwartz`, `LambOseenVortex.fokkerPlanckDiv`, `LambOseenVortex.fokkerPlanckDiv_lambOseenVorticity`, `LambOseenVortex.eulerAdvectLambOseen`, `LambOseenVortex.eulerAdvectLambOseen_lambOseenVorticity`.
- `LambOseenVortex.IsUniformOrder`, `LambOseenVortex.IsUniformPolyOrder`, `LambOseenVortex.IsUniformRapidOrder`, with algebraic closure and positive/negative witnesses.

**Sources**: [Majda & Bertozzi 2001](https://doi.org/10.1017/cbo9780511613203), *Vorticity and Incompressible Flow*; [Bogachev 1998](https://doi.org/10.1090/surv/062), *Gaussian Measures*; [Gallay & Wayne 2002](https://doi.org/10.1007/s002050200200), *Invariant Manifolds and the Long-Time Asymptotics of the Navier-Stokes and Vorticity Equations on R²*; [Gallay & Wayne 2005](https://doi.org/10.1007/s00220-004-1254-9), *Global Stability of Vortex Solutions of the Two-Dimensional Navier-Stokes Equation*


### Parabolic Maximum Principle and Duhamel Comparison for the Ornstein–Uhlenbeck Equation

`PaperLib.Analysis.PDE.OrnsteinUhlenbeck.ParabolicComparison` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/OrnsteinUhlenbeck/ParabolicComparison.lean) · 7 public theorems · 3 definitions · 1,488 lines

Phragmén–Lindelöf maximum principle for bounded subsolutions of the Ornstein–Uhlenbeck drift equation $\partial_s u \le \mathcal{L}_0 u = \Delta u - \frac{1}{2} \langle y, \nabla u \rangle$ on $\mathbb{R}^n \times [t_0, t_1]$, together with a pointwise Duhamel comparison theorem for bounded classical solutions of the perturbed shifted Ornstein–Uhlenbeck equation $\partial_s q = \mathcal{L} q + \alpha q + N$, proved under standard Lean axioms.

**Main definitions**

- `PaperLib.OrnsteinUhlenbeck.ouDriftSemigroup`: the Ornstein–Uhlenbeck drift semigroup $(\mathcal{S}_0(\Delta) f)(y) = \int \rho(w)\, f(e^{-\Delta / 2} y - \sqrt{1 - e^{-\Delta}} w) \, dw$.

**Main results**

- `PaperLib.OrnsteinUhlenbeck.ou_maximum_principle_of_subsol`: Phragmén–Lindelöf maximum principle for bounded subsolutions of $\partial_s u \le \mathcal{L}_0 u$ on $\mathbb{R}^n \times [t_0, t_1]$.
- `PaperLib.OrnsteinUhlenbeck.ou_duhamel_comparison`: pointwise Duhamel comparison bound for bounded classical solutions of $\partial_s q = \mathcal{L} q + \alpha q + N$ with $\alpha \le \Lambda$ and $|N| \le F + C_q (\|y\|^2 + 1)$.

**Sources**: [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Velázquez 1992](https://doi.org/10.1080/03605309208820896), *Higher Dimensional Blow Up for Semilinear Parabolic Equations*; [Quittner & Souplet 2019](https://doi.org/10.1007/978-3-030-18222-9), *Superlinear Parabolic Problems*


### Ornstein–Uhlenbeck Semigroup on `GaussianWeightedSpace`

`PaperLib.Analysis.PDE.OrnsteinUhlenbeck.Semigroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/OrnsteinUhlenbeck/Semigroup.lean) · 47 public theorems · 7 definitions · 1,294 lines

The Ornstein–Uhlenbeck semigroup `\mathcal{S}(s)` on `ℝ^N` (`EuclideanSpace ℝ (Fin N)`) and its mapping, conjugation, continuity, spectral-gap, and optimality properties on `GaussianWeightedSpace`.

**Main declarations**

- `TauCeti.PDE.mehlerKernel`: Mehler kernel `K_ω(y, x)`, positivity, mass-one property, weighted decay bounds, and identification with `TauCeti.heatKernel (1 - ω ^ 2) (y - ω • x)`.
- `TauCeti.PDE.ouSemigroupFun`: pointwise Ornstein–Uhlenbeck semigroup `S(s) f`, conjugation identity `ouSemigroupFun_conj`, positivity, mass preservation, Gaussian invariance, and semigroup property `ouSemigroupFun_add`.
- `TauCeti.PDE.ouSemigroupL`: bundled continuous linear map `X_{θ₁} →L[ℝ] X_θ` for `0 < θ ≤ θ₁ < 1` and `0 ≤ s`, with operator-norm bound `norm_ouSemigroupL_le`, projection commutation identities, and weight-loss strong continuity `continuousOn_ouSemigroupL`.
- `TauCeti.PDE.exists_ouSemigroup_spectralGap`, `TauCeti.PDE.exists_ouSemigroup_spectralGap_twoWeight`, `TauCeti.PDE.ouSpectralGapConst`: exponential spectral gap on `Q(X_θ)` and `Q(X_{θ₁})` with extracted positive constant.
- `TauCeti.PDE.ouGaussianDeriv`, `TauCeti.PDE.ouGaussianDerivX`, `TauCeti.PDE.ouSemigroupFun_ouGaussianDeriv`: sharpness of the spectral-gap exponent `1 / 2` via the first-order Hermite eigenfunctions `∂_{y_i} ρ`.

**Sources**: [Da Prato & Zabczyk 2002](https://doi.org/10.1017/cbo9780511543210), *Second Order Partial Differential Equations in Hilbert Spaces*; [Lunardi 1995](https://doi.org/10.1007/978-3-0348-9234-6), *Analytic Semigroups and Optimal Regularity in Parabolic Problems*; [Lunardi 1997](https://doi.org/10.1090/s0002-9947-97-01802-3), *On the Ornstein-Uhlenbeck operator in L² spaces with respect to invariant measures*; [Metafune, Pallara & Priola 2002](https://doi.org/10.1006/jfan.2002.3978), *Spectrum of Ornstein-Uhlenbeck Operators in Lp Spaces with Respect to Invariant Measures*; [Gallay & Wayne 2002](https://doi.org/10.1007/s002050200200), *Invariant Manifolds and the Long-Time Asymptotics of the Navier-Stokes and Vorticity Equations on R²*


### Shifted-Gaussian Norm Calculus

`PaperLib.Analysis.PDE.OrnsteinUhlenbeck.ShiftedGaussianCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/OrnsteinUhlenbeck/ShiftedGaussianCalculus.lean) · 13 public theorems · 0 definitions · 1,239 lines

Minkowski and integral Minkowski inequalities, quadratic moment bounds, and Duhamel norm projections in the shifted Gaussian $L^{q, r}_\rho$ norms.

**Main results**

- `PaperLib.OrnsteinUhlenbeck.shiftedGaussianNorm_two_le_of_duhamel_bound`: shifted $L^{2, r}_\rho$ projection of a Duhamel-plus-quadratic pointwise comparison bound.
- `PaperLib.OrnsteinUhlenbeck.shiftedGaussianNorm_four_le_of_duhamel_bound`: shifted $L^{4, r}_\rho$ projection of a Duhamel-plus-quadratic pointwise comparison bound.

**Sources**: [Velázquez 1992](https://doi.org/10.1080/03605309208820896), *Higher Dimensional Blow Up for Semilinear Parabolic Equations*; [Nguyen 2015](https://doi.org/10.3934/dcds.2015.35.3585), *On the blow-up results for a class of strongly perturbed semilinear heat equations*


### Smooth Outer Cutoff and Large-Time Thresholds for Shifted-Gaussian Estimates

`PaperLib.Analysis.PDE.OrnsteinUhlenbeck.ShiftedGaussianCutoff` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/OrnsteinUhlenbeck/ShiftedGaussianCutoff.lean) · 7 public theorems · 1 definitions · 368 lines

Smooth exponential outer cutoff dominating the tail indicator $\mathbf{1}_{\|y\| \ge 2 K_0 \sqrt{s}}$, together with its shifted-Gaussian $L^{q, r}_\rho$ tail bounds, Ornstein-Uhlenbeck semigroup pointwise decay estimates, and large-time threshold selection.

**Main results**

- `PaperLib.OrnsteinUhlenbeck.outerCutoff`: smooth exponential outer cutoff dominating $\mathbf{1}_{\|y\| \ge 2 K_0 \sqrt{s}}$.
- `PaperLib.OrnsteinUhlenbeck.outerCutoff_shiftedGaussianNorm_le`: exponential tail bound in shifted Gaussian $L^{q, r}_\rho$ norms.
- `PaperLib.OrnsteinUhlenbeck.ouDriftSemigroup_outerCutoff_pointwise_le`: pointwise exponential tail bound after applying the OU drift semigroup.
- `PaperLib.OrnsteinUhlenbeck.exists_large_s1`: large-time threshold ensuring all asymptotic inequalities needed for the shifted-Gaussian parabolic estimates.

**Sources**: [Velázquez 1992](https://doi.org/10.1080/03605309208820896), *Higher Dimensional Blow Up for Semilinear Parabolic Equations*; [Nguyen 2015](https://doi.org/10.3934/dcds.2015.35.3585), *On the blow-up results for a class of strongly perturbed semilinear heat equations*


### Shifted Gaussian Norms $L^{q, r}_\rho$ on $\mathbb{R}^n$

`PaperLib.Analysis.PDE.OrnsteinUhlenbeck.ShiftedGaussianNorm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/OrnsteinUhlenbeck/ShiftedGaussianNorm.lean) · 12 public theorems · 1 definitions · 436 lines

Functional-analytic bounds and varying-radius continuity for the shifted Gaussian norms $$\|f\|_{L^{q, r}_\rho} = \sup_{|\xi| \le r} \Bigl(\int_{\mathbb{R}^n} |f(y)|^q \rho(y - \xi)\,dy\Bigr)^{1 / q}$$ defined directly against the unit-time Euclidean heat kernel $\rho(y) = (4\pi)^{-n/2} e^{-|y|^2 / 4}$ (`TauCeti.heatKernel 1`), proved under standard Lean axioms.

**Main definitions**

- `PaperLib.MeasureTheory.shiftedGaussianNorm`: the shifted Gaussian norm $L^{q, r}_\rho$ on $\mathbb{R}^n$ relative to `TauCeti.heatKernel 1`.

**Main results**

- `PaperLib.MeasureTheory.shiftedGaussianNorm_def`, `PaperLib.MeasureTheory.shiftedGaussianNorm_abs`: definitional unfolding and invariance under pointwise absolute value.
- `PaperLib.MeasureTheory.shiftedGaussianNorm_zero_radius_heatKernel`: evaluation at radius $r = 0$.
- `PaperLib.MeasureTheory.shiftedGaussianNorm_nonneg`: nonnegativity for $r \ge 0$.
- `PaperLib.MeasureTheory.shiftedGaussianNorm_mono_radius`: monotonicity in the shift radius $0 \le r_1 \le r_2$.
- `PaperLib.MeasureTheory.bddAbove_shiftedGaussianNorm_of_bdd`: boundedness above of the shifted $L^q_\rho$ family for uniformly bounded measurable functions.
- `PaperLib.MeasureTheory.shiftedGaussianNorm_le_of_bdd`: uniform $L^\infty$ upper bound.
- `PaperLib.MeasureTheory.shiftedGaussianNorm_const`: exact value on constant functions.
- `PaperLib.MeasureTheory.shiftedGaussianNorm_const_mul`: nonnegative scalar homogeneity.
- `PaperLib.MeasureTheory.shiftedGaussianNorm_comp_linearIsometryEquiv`: invariance under orthogonal linear isometry equivalences.
- `PaperLib.MeasureTheory.continuousOn_shiftedGaussianNorm_two`: time-continuity of `τ ↦ shiftedGaussianNorm 2 (r τ) (fun y ↦ q y τ)` along a continuous nonnegative shift radius.
- `PaperLib.MeasureTheory.intervalIntegrable_exp_mul_sq_div_one_sub_exp_rpow`: interval integrability of weakly singular Volterra kernels $e^{b - t} g(t)^2 / (1 - e^{-(b - t)})^\theta$ for $0 < \theta < 1$.

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Shifted Gaussian Norms $L^{q, r}_\rho$ on $\mathbb{R}^n$. (10 declarations; Rudin 1987; Evans & Gariepy 2025)

**Sources**: Rudin 1987, *Real and Complex Analysis*; [Evans & Gariepy 2025](https://doi.org/10.1201/9781003583004), *Measure Theory and Fine Properties of Functions*


### Shifted-Gaussian Semigroup Contraction, Smoothing, and Hypercontractivity

`PaperLib.Analysis.PDE.OrnsteinUhlenbeck.ShiftedGaussianSemigroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/OrnsteinUhlenbeck/ShiftedGaussianSemigroup.lean) · 5 public theorems · 0 definitions · 876 lines

Shifted-Gaussian $L^2$ and $L^4$ contractions, pointwise $L^\infty \leftarrow L^{2, r}_\rho$ smoothing, shift-radius creation, and $L^{4, 2r}_\rho \leftarrow L^{2, r}_\rho$ hypercontractivity bounds for the Ornstein–Uhlenbeck drift semigroup $\mathcal{S}_0(\Delta)$, proved under standard Lean axioms.

**Main results**

- `PaperLib.OrnsteinUhlenbeck.ouDriftSemigroup_shiftedGaussianNorm_two_le`: shifted $L^{2, r}_\rho$ contraction of $\mathcal{S}_0(\Delta)$ with radius expansion $r \mapsto e^{\Delta / 2} r$.
- `PaperLib.OrnsteinUhlenbeck.ouDriftSemigroup_shiftedGaussianNorm_four_le`: shifted $L^{4, r}_\rho$ contraction of $\mathcal{S}_0(\Delta)$.
- `PaperLib.OrnsteinUhlenbeck.ouDriftSemigroup_one_pointwise_le`: pointwise $L^\infty \leftarrow L^{2, e^{-1/2}|y|}_\rho$ smoothing bound for $\mathcal{S}_0(1)$.
- `PaperLib.OrnsteinUhlenbeck.ouDriftSemigroup_one_shiftedGaussianNorm_le`: shift-radius creation bound $\|\mathcal{S}_0(1) f\|_{L^{2, K_0}_\rho} \le C(n, K_0) \|f\|_{L^{2, 0}_\rho}$.
- `PaperLib.OrnsteinUhlenbeck.ouDriftSemigroup_log4_shiftedGaussianNorm_four_le`: hypercontractive bound $\|\mathcal{S}_0(\log 4) f\|_{L^{4, 2r}_\rho} \le C(n) \|f\|_{L^{2, r}_\rho}$.

**Sources**: [Velázquez 1992](https://doi.org/10.1080/03605309208820896), *Higher Dimensional Blow Up for Semilinear Parabolic Equations*; [Nguyen 2015](https://doi.org/10.3934/dcds.2015.35.3585), *On the blow-up results for a class of strongly perturbed semilinear heat equations*


### Generalized Oseen Evolution Operators, Duhamel Regularity Spaces, and Navier--Stokes Perturbation

`PaperLib.Analysis.PDE.OseenEvolution.EvolutionOperator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/OseenEvolution/EvolutionOperator.lean) · 44 public theorems · 19 definitions · 1,163 lines

Flags: 3 formalization caveats

Equations

**Public declarations** (extracted from source; the module docstring lists none)

`IsRigidMotionBoundOn`, `isRigidMotionBoundOn_def`, `isRigidMotionBoundOn_iff`, `IsOseenStrongSolutionOn`, `isOseenStrongSolutionOn_def`, `isOseenStrongSolutionOn_iff`, `IsOseenEvolutionOperator`, `isOseenEvolutionOperator_def`, `isOseenEvolutionOperator_iff`, `IsOseenEvolutionOperator.isEvolutionFamily`, `weightedTimeForcingSup`, `weightedTimeForcingSup_def`, `weightedTimeForcingSup_nonneg`, `MemWeightedTimeForcing`, `memWeightedTimeForcing_def`, `memWeightedTimeForcing_iff`, `MemWeightedTimeForcing.aestronglyMeasurable_solenoidal`, `MemWeightedTimeForcing.aestronglyMeasurable_weightedLp`, `MemWeightedTimeForcing.weightedLpNorm_le`, `weightedTimeHolderSeminorm`, `weightedTimeHolderSeminorm_def`, `weightedTimeHolderSeminorm_nonneg`, `IsTimeHolderForcing`, `isTimeHolderForcing_def`, `isTimeHolderForcing_iff`, `IsTimeHolderForcing.norm_sub_le`, `duhamelTerm`, `duhamelTerm_def`, `duhamelTerm_self`, `IsInhomogeneousOseenStrongSolutionOn`, `isInhomogeneousOseenStrongSolutionOn_def`, `isInhomogeneousOseenStrongSolutionOn_iff`, `oseenLiftForceZero`, `oseenLiftForceZero_def`, `timeDerivVec3C`, `timeDerivVec3C_def`, `timeDerivVec3C_apply`, `oseenLiftForce`, `oseenLiftForce_def`, `nsPerturbationForcing` …

**Sources**: [Galdi 2011](https://doi.org/10.1007/978-0-387-09620-9), *An Introduction to the Mathematical Theory of the Navier-Stokes Equations*; [Sohr 2001](https://doi.org/10.1007/978-3-0348-8255-2), *The Navier-Stokes Equations*; [Hansel & Rhandi 2013](https://doi.org/10.1515/crelle-2012-0113), *The Oseen–Navier–Stokes flow in the exterior of a rotating obstacle: The non-autonomous case*; [Hishida 1999](https://doi.org/10.1007/s002050050190), *An Existence Theorem for the Navier-Stokes Flow in the Exterior of a Rotating Obstacle*; [Fujita & Kato 1964](https://doi.org/10.1007/bf00276188), *On the Navier-Stokes initial value problem. I*


### Sobolev Spaces, Helmholtz--Weyl Decomposition, Stokes Operator, and Generalized Oseen Operator

`PaperLib.Analysis.PDE.OseenEvolution.HelmholtzStokes` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/OseenEvolution/HelmholtzStokes.lean) · 64 public theorems · 20 definitions · 998 lines

Flags: 1 formalization caveat

This module develops the spatial Sobolev spaces, solenoidal Banach space $L^q_\sigma(G)$, Helmholtz--Weyl decomposition and Fujita--Kato projection $P_G$, Stokes operator $A$, and time-dependent generalized Oseen operators $\mathcal{L}(t)$ and $L(t) = P_G \mathcal{L}(t)$ on three-dimensional domains $G \subseteq \mathbb{R}^3$:

1. **Sobolev spaces $W^{1,q}(G)$, $W^{1,q}_0(G)$, and $W^{2,q}(G)$**: defines `OseenEvolution.MemSobolevW1q`, `OseenEvolution.MemSobolevW1qZero`, `OseenEvolution.MemSobolevW2q`, and `OseenEvolution.sobolevW2qNorm`, together with embeddings from the weighted Oseen space `OseenEvolution.MemOseenWeightedY`.
2. **Solenoidal Banach space $L^q_\sigma(G)$, Helmholtz--Weyl decomposition, and Fujita--Kato projection**: constructs the closed solenoidal subspace `OseenEvolution.solenoidalSubmodule` and Banach space `OseenEvolution.SolenoidalLp G q`, defines `OseenEvolution.IsHelmholtzDecompOn`, `OseenEvolution.HasHelmholtzDecompOn`, `OseenEvolution.helmholtzProj`, and `OseenEvolution.IsBoundedHelmholtzProjOn`, and proves almost-everywhere uniqueness of the Helmholtz decomposition on exterior $C^{1,1}$ obstacle domains (`OseenEvolution.IsHelmholtzDecompOn.ae_eq_of_isExteriorObstacleDomain`) as well as invariance $P_D w = w$ on $L^q_\sigma(D)$ under standard Lean axioms.
3. **Stokes operator $A$ and generalized Oseen operator $\mathcal{L}(t), L(t)$**: defines `OseenEvolution.MemStokesDomain`, `OseenEvolution.stokesOp`, `OseenEvolution.convectVec3C`, `OseenEvolution.oseenDriftOp`, `OseenEvolution.oseenDiffOp`, `OseenEvolution.MemOseenDomain`, and `OseenEvolution.oseenOp`, proving the continuous domain inclusion $Y_q(G) \subseteq D_q(L(t))$ (`OseenEvolution.MemOseenWeightedY.memOseenDomain`), $L^q(G)$ integrability of $\mathcal{L}(t)u$, and the operator splitting $L(t)u = Au + P\,\mathrm{drift}(t)u$.

**Public declarations** (extracted from source; the module docstring lists none)

`MemSobolevW1q`, `memSobolevW1q_def`, `memSobolevW1q_iff`, `MemSobolevW1qZero`, `memSobolevW1qZero_def`, `memSobolevW1qZero_iff`, `MemSobolevW2q`, `memSobolevW2q_def`, `memSobolevW2q_iff`, `sobolevW2qNorm`, `sobolevW2qNorm_def`, `sobolevW2qNorm_apply`, `sobolevW2qNorm_nonneg`, `sobolevW2qNorm_zero`, `sobolevW2qNorm_congr_ae`, `MemSobolevW2q.memSobolevW1q`, `sobolevW1qNormOn_le_sobolevW2qNorm`, `MemOseenWeightedY.memSobolevW2q`, `MemOseenWeightedY.memSobolevW1qZero`, `sobolevW2qNorm_le_oseenWeightedYNorm`, `fact_one_le_ofReal`, `solenoidalSubmodule`, `mem_solenoidalSubmodule_iff`, `SolenoidalLp`, `isClosed_solenoidalSubmodule`, `toSolenoidalLp`, `toSolenoidalLp_def`, `coeFn_toSolenoidalLp_ae`, `norm_solenoidalLp_eq`, `norm_toSolenoidalLp`, `IsHelmholtzDecompOn`, `isHelmholtzDecompOn_def`, `isHelmholtzDecompOn_iff`, `MemSolenoidalLp.isHelmholtzDecompOn`, `isHelmholtzDecompOn_grad`, `IsHelmholtzDecompOn.ae_eq_of_isExteriorObstacleDomain`, `HasHelmholtzDecompOn`, `hasHelmholtzDecompOn_def`, `hasHelmholtzDecompOn_iff`, `MemSolenoidalLp.hasHelmholtzDecompOn` …

**Sources**: [Galdi 2011](https://doi.org/10.1007/978-0-387-09620-9), *An Introduction to the Mathematical Theory of the Navier-Stokes Equations*; [Sohr 2001](https://doi.org/10.1007/978-3-0348-8255-2), *The Navier-Stokes Equations*; [Geissert, Heck & Hieber 2006](https://doi.org/10.1515/crelle.2006.051), *Lp-theory of the Navier-Stokes flow in the exterior of a moving or rotating obstacle*; [Hishida 1999](https://doi.org/10.1007/s002050050190), *An Existence Theorem for the Navier-Stokes Flow in the Exterior of a Rotating Obstacle*; [Farwig & Hishida 2011](https://doi.org/10.1007/s00229-011-0479-0), *Asymptotic profile of steady Stokes flow around a rotating obstacle*


### Three-Dimensional Curl, Rigid-Motion Stream Potential, and Compactly Supported Solenoidal Lift

`PaperLib.Analysis.PDE.OseenEvolution.RigidLift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/OseenEvolution/RigidLift.lean) · 39 public theorems · 4 definitions · 770 lines

This module develops the three-dimensional classical curl operator on complex vector fields `Vec3C`, the quadratic stream potential $\Psi_{\eta,\omega}(x) = \eta \times x - \|x\|^2 \omega$ whose half-curl recovers the rigid-body velocity field $\eta + \omega \times x$, and the truncated compactly supported solenoidal rigid-motion lift $\mathbf{U}(t, x) = \frac{1}{2} \nabla \times (\varphi(x) \Psi_{\eta(t), \omega(t)}(x))$ for exterior Oseen evolution problems:

1. **Classical 3D curl operator**: defines `OseenEvolution.curlVec3C` with `@[simp]` coordinate lemmas, smoothness preservation, product rule $\nabla \times (\varphi v) = \varphi (\nabla \times v) + (\nabla \varphi) \times v$, and everywhere trace-divergence annihilation `OseenEvolution.divOfGrad_classicalGrad_curlVec3C`.
2. **Rigid-motion stream potential**: defines `OseenEvolution.rigidVelocityVec3C` and `OseenEvolution.rigidStreamPotential`, proving coordinate formulas, norm bounds, $C^\infty$ regularity, and $\frac{1}{2} \nabla \times (\eta \times x - \|x\|^2 \omega) = \eta + \omega \times x$ (`OseenEvolution.half_curlVec3C_rigidStreamPotential`).
3. **Truncated solenoidal rigid-motion lift**: defines `OseenEvolution.rigidMotionLift`, proving everywhere trace-divergence vanishing (`OseenEvolution.divOfGrad_classicalGrad_rigidMotionLift`), agreement with the rigid velocity on open sets where $\varphi \equiv 1$ (`OseenEvolution.rigidMotionLift_eq_rigidVelocity_of_eqOn`), compact support inheritance inside $B(0, 2)$ (`OseenEvolution.tsupport_rigidMotionLift_subset`), and Lipschitz-in-motion difference bounds (`OseenEvolution.norm_rigidMotionLift_sub_le`).
4. **Non-degenerate positive and negative witnesses**: constructs a smooth compactly supported cutoff on $B(0, 2)$ equal to $1$ on $B(0, 1)$ yielding a non-vanishing divergence-free lift on $B(0, 1)$, and verifies that the radial field $x \mapsto x^{\mathbb{C}}$ has trace divergence $3 \ne 0$.

**Main declarations**

- `OseenEvolution.curlVec3C`, `OseenEvolution.divOfGrad_classicalGrad_curlVec3C`, `OseenEvolution.curlVec3C_real_smul_field`.
- `OseenEvolution.rigidVelocityVec3C`, `OseenEvolution.rigidStreamPotential`, `OseenEvolution.half_curlVec3C_rigidStreamPotential`.
- `OseenEvolution.rigidMotionLift`, `OseenEvolution.divOfGrad_classicalGrad_rigidMotionLift`, `OseenEvolution.rigidMotionLift_eq_rigidVelocity_of_eqOn`, `OseenEvolution.tsupport_rigidMotionLift_subset`, `OseenEvolution.norm_rigidMotionLift_sub_le`.
- `OseenEvolution.exists_smoothCutoff_rigidMotionLift_witness`, `OseenEvolution.not_divOfGrad_classicalGrad_radialField`.

**Sources**: [Galdi 2011](https://doi.org/10.1007/978-0-387-09620-9), *An Introduction to the Mathematical Theory of the Navier-Stokes Equations*; [Sohr 2001](https://doi.org/10.1007/978-3-0348-8255-2), *The Navier-Stokes Equations*; [Galdi & Silvestre 2004](https://doi.org/10.1007/s00205-004-0348-z), *Strong Solutions to the Navier-Stokes Equations Around a Rotating Obstacle*; [Hishida 1999](https://doi.org/10.1007/s002050050190), *An Existence Theorem for the Navier-Stokes Flow in the Exterior of a Rotating Obstacle*


### Rigid-Body Kinematics, Weighted Hölder Classes, and Derivative Embedding

`PaperLib.Analysis.PDE.OseenEvolution.RigidMotion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/OseenEvolution/RigidMotion.lean) · 130 public theorems · 26 definitions · 1,487 lines

Flags: 12 formalization caveats

This module develops three-dimensional Euclidean rigid-body kinematics, the linear radial weight $x \mapsto 1 + \|x\|$, general normed- and Banach-space Hölder and singular weighted $C^{1,\vartheta}_\gamma$ spaces on $[0, \infty)$, the fundamental-theorem embedding $C^{1,\vartheta}_\gamma \hookrightarrow C^{0,1-\gamma}$, and its specialization to time-dependent rigid motions $(\eta, \omega) \colon [0, \infty) \to \mathbb{R}^3 \times \mathbb{R}^3$ via the $\ell^1$-product norm $\|(\eta, \omega)\|_{\ell^1} = \|\eta\| + \|\omega\|$. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.OseenEvolution.crossEuclid3`, `PaperLib.OseenEvolution.rigidVelocity`, `PaperLib.OseenEvolution.radialLinearWeight`: 3D real cross product, rigid-body velocity field $\eta + \omega \times x$, and linear radial weight $1 + \|x\|$.
- `PaperLib.OseenEvolution.timeSupNorm`, `PaperLib.OseenEvolution.timeHolderSeminorm`, `PaperLib.OseenEvolution.timeHolderNorm`, `PaperLib.OseenEvolution.IsTimeHolderOn`, `PaperLib.OseenEvolution.IsTimeBoundedHolder`: normed-space supremum norm, $\theta$-Hölder seminorm and norm on $[0, T]$, and local/global Hölder classes on $[0, \infty)$.
- `PaperLib.OseenEvolution.IsTimeC1HolderOn`, `PaperLib.OseenEvolution.timeDerivWeightedSup`, `PaperLib.OseenEvolution.timeDerivHolderSeminorm`, `PaperLib.OseenEvolution.timeC1GammaNorm`, `PaperLib.OseenEvolution.timeC1HolderNorm`: singular weighted $C^{1,\vartheta}_\gamma$ class and horizon-parameterized norms.
- `PaperLib.OseenEvolution.rigidMotionSupNorm`, `PaperLib.OseenEvolution.rigidMotionHolderSeminorm`, `PaperLib.OseenEvolution.IsRigidMotionHolderOn`, `PaperLib.OseenEvolution.IsRigidMotionBoundedHolder`, `PaperLib.OseenEvolution.IsRigidMotionC1HolderOn`, `PaperLib.OseenEvolution.rigidMotionDerivWeightedSup`, `PaperLib.OseenEvolution.rigidMotionDerivHolderSeminorm`, `PaperLib.OseenEvolution.rigidMotionC1HolderNorm`: $\ell^1$-product specialization to time-dependent rigid motions $(\eta, \omega)$.

**Main results**

- `PaperLib.OseenEvolution.norm_crossEuclid3_le`, `PaperLib.OseenEvolution.radialLinearWeight_rpow_le`, `PaperLib.OseenEvolution.norm_rigidVelocity_le_mul_radialLinearWeight`.
- `PaperLib.OseenEvolution.IsTimeHolderOn.exists_holderOnWith`, `PaperLib.OseenEvolution.IsTimeC1HolderOn.timeHolderSeminorm_le`, `PaperLib.OseenEvolution.IsTimeC1HolderOn.isTimeHolderOn`, `PaperLib.OseenEvolution.IsTimeC1HolderOn.timeHolderNorm_le_timeC1GammaNorm`, `PaperLib.OseenEvolution.IsTimeC1HolderOn.timeHolderNorm_le_timeC1HolderNorm`.
- `PaperLib.OseenEvolution.IsRigidMotionC1HolderOn.rigidMotionHolderSeminorm_le`, `PaperLib.OseenEvolution.IsRigidMotionC1HolderOn.isRigidMotionHolderOn`, `PaperLib.OseenEvolution.IsRigidMotionC1HolderOn.supNorm_add_holderSeminorm_le`, `PaperLib.OseenEvolution.IsRigidMotionC1HolderOn.supNorm_add_holderSeminorm_le_c1HolderNorm`.
- `PaperLib.OseenEvolution.isTimeC1HolderOn_linear`, `PaperLib.OseenEvolution.not_isTimeHolderOn_step`, `PaperLib.OseenEvolution.not_isTimeHolderOn_theta_two`, `PaperLib.OseenEvolution.isRigidMotionC1HolderOn_linear`, `PaperLib.OseenEvolution.not_isRigidMotionHolderOn_step`, `PaperLib.OseenEvolution.not_isRigidMotionHolderOn_theta_two`.

**Literature-linked results**

- *theorem, close match* — Proves cross-product and radial-weight inequalities, general Banach-space Hölder bounds and the C^{1,ϑ}_γ ↪ C^{0,1-γ} embedding (including horizon C^1_γ and C^{1,ϑ}_γ norm bounds), ℝ³ × ℝ³ rigid-motion specializations, and positive/negative regularity witnesses. (130 declarations; Hansel & Rhandi 2013; Galdi & Silvestre 2004)

**Sources**: [Galdi 2011](https://doi.org/10.1007/978-0-387-09620-9), *An Introduction to the Mathematical Theory of the Navier-Stokes Equations*; [Lunardi 1995](https://doi.org/10.1007/978-3-0348-9234-6), *Analytic Semigroups and Optimal Regularity in Parabolic Problems*; [Hansel & Rhandi 2013](https://doi.org/10.1515/crelle-2012-0113), *The Oseen–Navier–Stokes flow in the exterior of a rotating obstacle: The non-autonomous case*; [Galdi & Silvestre 2004](https://doi.org/10.1007/s00205-004-0348-z), *Strong Solutions to the Navier-Stokes Equations Around a Rotating Obstacle*


### Exterior Obstacle Geometry, Radially Weighted $L^q_\alpha$ Spaces, and Oseen Regularity Spaces

`PaperLib.Analysis.PDE.OseenEvolution.WeightedSolenoidal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/OseenEvolution/WeightedSolenoidal.lean) · 86 public theorems · 16 definitions · 1,297 lines

This module develops exterior obstacle domain geometry, radially weighted Lebesgue spaces $L^q_\alpha(G; F)$ with weight $\rho(x)^\alpha = (1 + \|x\|)^\alpha$, divergence-free test fields and solenoidal spaces $L^q_\sigma(G)$ and $L^q_{\alpha,\sigma}(G)$ (including weak divergence vanishing and normal trace vanishing via integration by parts and Hölder's inequality), and the weighted Oseen spatial regularity spaces $Y_q(G)$, $Z_{q,\alpha}(G)$, and $Z_q(G)$, together with non-degenerate positive and negative witnesses.

**Main declarations**

- `OseenEvolution.IsExteriorObstacleDomain`, `OseenEvolution.exteriorTrunc`, `OseenEvolution.exteriorShell`: exterior $C^{1,1}$ obstacle domains $D \subset \mathbb{R}^3$ satisfying $D^c \subseteq B(0, 1)$, truncated domains $D_R$, and exterior shells $D_{R_2} \setminus \overline{D_{R_1}}$, with spherical shell inclusion and positive/negative domain witnesses.
- `OseenEvolution.weightPow`, `OseenEvolution.weightedField`, `OseenEvolution.MemWeightedLp`, `OseenEvolution.weightedLpNorm`: radial power weight $(1 + \|x\|)^\alpha$, weighted field $(1 + \|x\|)^\alpha u(x)$, weighted $L^q_\alpha(G; F)$ membership and norm, exponent monotonicity, unweighted $L^q$ embedding, domain monotonicity, and bounded-domain inclusion.
- `OseenEvolution.IsSmoothCompactSolenoidalTestOn`, `OseenEvolution.MemSolenoidalLp`, `OseenEvolution.MemWeightedSolenoidalLp`: smooth compactly supported solenoidal test fields $C_{c,\sigma}^\infty(G)$, completion $L^q_\sigma(G)$, weak divergence and normal trace vanishing `OseenEvolution.MemSolenoidalLp.integral_inner_grad_eq_zero`, and weighted solenoidal spaces $L^q_{\alpha,\sigma}(G)$.
- `OseenEvolution.MemOseenWeightedY`, `OseenEvolution.oseenWeightedYNorm`, `OseenEvolution.MemOseenWeightedOrderZ`, `OseenEvolution.oseenWeightedOrderZNorm`, `OseenEvolution.MemOseenWeightedZ`, `OseenEvolution.oseenWeightedZNorm`: weighted second-order and first-order Oseen velocity spaces $Y_q(G)$, $Z_{q,\alpha}(G)$, and $Z_q(G)$, embedding $Y_q(G) \hookrightarrow Z_q(G)$, and smooth solenoidal test-field membership.
- Positive and negative non-degeneracy witnesses (`OseenEvolution.exists_not_ae_zero_memOseenWeightedY`, `OseenEvolution.exists_not_ae_zero_memWeightedSolenoidalLp`, `OseenEvolution.not_memWeightedLp_const_e0_univ`, `OseenEvolution.not_memSolenoidalLp_const_e0_exterior`, `OseenEvolution.not_hasZeroDirichletTraceOn_const_e0_ball`, `OseenEvolution.not_memSolenoidalLp_grad_bump`).

**Sources**: [Galdi 2011](https://doi.org/10.1007/978-0-387-09620-9), *An Introduction to the Mathematical Theory of the Navier-Stokes Equations*; [Sohr 2001](https://doi.org/10.1007/978-3-0348-8255-2), *The Navier-Stokes Equations*; [Farwig & Hishida 2011](https://doi.org/10.1007/s00229-011-0479-0), *Asymptotic profile of steady Stokes flow around a rotating obstacle*; [Geissert, Heck & Hieber 2006](https://doi.org/10.1515/crelle.2006.051), *Lp-theory of the Navier-Stokes flow in the exterior of a moving or rotating obstacle*; [Hishida 1999](https://doi.org/10.1007/s002050050190), *An Existence Theorem for the Navier-Stokes Flow in the Exterior of a Rotating Obstacle*


### Ball Defect Functional, Fractional Normal Derivatives, and Classical Ball Torsion

`PaperLib.Analysis.PDE.OverdeterminedBallDefect` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/OverdeterminedBallDefect.lean) · 20 public theorems · 5 definitions · 706 lines

This module develops shared geometric and analytic carriers for local and nonlocal Serrin-type overdetermined boundary value problems:

1. **Concentric ball-annulus defect (`Metric.ballDefect`)**: measures how close a subset `Ω ⊆ E` is to a metric ball via `ρ(Ω) = inf {R - r | 0 ≤ r ≤ R, ∃ x ∈ Ω, ball x r ⊆ Ω ⊆ ball x R}`, proving nonnegativity, vanishing on nonempty open balls, the diameter upper bound `ρ(Ω) ≤ diam Ω`, the rigidity equivalence `ρ(Ω) = 0 ↔ ∃ x₀ R, 0 < R ∧ Ω = ball x₀ R` for nonempty bounded open sets in nontrivial proper normed spaces, and the exact lower bound `‖c₁ - c₂‖ ≤ ρ(B_r(c₁) ∪ B_r(c₂))` on separated two-ball unions.
2. **Fractional normal derivative (`Metric.fracNormalDeriv`, `Metric.HasFracNormalDerivAt`)**: formalizes the boundary limit `∂_ν^s u(x) = lim_{t → 0⁺} (u(x) - u(x - t ν(x))) / t^s` alongside its convergence predicate and evaluates it explicitly on the unit-normalized ball torsion profile `(max (R² - ‖x - x₀‖²) 0)^s` along `sphere x₀ R`.
3. **Outward unit normals & classical ball torsion (`TauCeti.PDE.HasOutwardUnitNormalAt`, `TauCeti.PDE.classicalBallTorsion`)**: pairs `HasInwardUnitNormalAt Ω (-ν) x` with exterior ray separation, verifies round-ball outward normals, and proves that `u(x) = (R² - ‖x - x₀‖²) / (2 n)` solves `-Δ u = 1` in `B_R(x₀)`, `u = 0` on `∂B_R(x₀)`, `u > 0` in `B_R(x₀)`, and `-∂_ν u = R / n` on `∂B_R(x₀)`.

**Main declarations**

- `Metric.ballDefect`
- `Metric.ballDefect_nonneg`
- `Metric.ballDefect_ball_eq_zero`
- `Metric.ballDefect_le_diam`
- `Metric.ballDefect_eq_zero_iff_exists_ball`
- `Metric.norm_sub_le_ballDefect_union_balls`
- `Metric.fracNormalDeriv`
- `Metric.HasFracNormalDerivAt`
- `Metric.hasFracNormalDerivAt_rpow_quad_sphere`
- `TauCeti.PDE.HasOutwardUnitNormalAt`
- `TauCeti.PDE.hasOutwardUnitNormalAt_ball`
- `TauCeti.PDE.classicalBallTorsion`
- `TauCeti.PDE.neg_laplacian_classicalBallTorsion`
- `TauCeti.PDE.outwardNormalDeriv_classicalBallTorsion_sphere`

**Literature-linked results**

- *theorem, exact match* — Zero-defect rigidity iff a metric ball, triangle/concentric ball bounds, and exact normal-derivative formula for classical ball torsion. (20 declarations; Serrin 1971; Aftalion, Busca & Reichel 1999; Ciraolo, Magnanini & Sakaguchi 2015)

**Sources**: [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Isakov 1998](https://doi.org/10.1007/978-1-4899-0030-2), *Inverse Problems for Partial Differential Equations*; [Serrin 1971](https://doi.org/10.1007/bf00250468), *A symmetry problem in potential theory*; [Aftalion, Busca & Reichel 1999](https://doi.org/10.57262/ade/1366030751), *Approximate radial symmetry for overdetermined boundary value problems*; [Ciraolo, Magnanini & Sakaguchi 2015](https://doi.org/10.4171/jems/571), *Symmetry of minimizers with a level surface parallel to the boundary*


### Overdetermined Annular Harmonic Boundary Value Problems

`PaperLib.Analysis.PDE.OverdeterminedHarmonic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/OverdeterminedHarmonic.lean) · 17 public theorems · 1 definitions · 1,355 lines

Identifiability and qualitative positivity properties for the overdetermined annular harmonic problem on `D \ closure ω` in `EuclideanSpace ℝ (Fin n)` (`n ≥ 1`), proved under standard Lean axioms:

1. **Overdetermined annular solution predicate** (`EllipticPDE.IsOverdeterminedAnnularSol`): `u` is harmonic on `D \ closure ω`, admits continuous gradient extension `grad_u` on `closure (D \ closure ω)`, vanishes on the inner boundary `frontier ω`, and satisfies both `u = f` and outward normal flux `⟪grad_u, ν_D⟫_ℝ = g` on the outer boundary `frontier D`.
2. **Bourgeois–Dardé identifiability theorem** (`EllipticPDE.annular_bourgeois_darde_uniqueness`): for `C¹` inclusions `ω₁, ω₂` inside a bounded `C¹` domain `D` (`closure ωᵢ ⊆ D`, connected annular regions `D \ closure ωᵢ`) admitting overdetermined solutions `(u₁, grad_u₁)` and `(u₂, grad_u₂)` for the same nontrivial Cauchy pair `(f, g) ≠ (0, 0)` on `frontier D`, `ω₁ = ω₂` and `(u₁, grad_u₁) = (u₂, grad_u₂)` on `closure (D \ closure ω₁)` (without assuming connectivity of `D \ (closure ω₁ ∪ closure ω₂)`).
3. **Hopf boundary-point lemma for continuous-up-to-closure gradients** (`EllipticPDE.hopf_grad_pos_of_harmonicOnNhd_of_lt_closedBall`, `EllipticPDE.hopf_grad_neg_of_harmonicOnNhd_of_gt_closedBall`) and **positivity from outer Neumann data** (`EllipticPDE.annular_nonneg_of_neumann_nonneg`, `EllipticPDE.annular_pos_of_neumann_pos`): on a connected `C^{1,1}`/`C¹` annular domain, nonnegative (resp. strictly positive) outer normal flux `⟪grad_u, ν_D⟫_ℝ` forces `u ≥ 0` (resp. `u > 0`) in `D \ closure ω`.
4. **Positivity and boundary gradient norm identity** (`EllipticPDE.overdetermined_annular_pos_grad_norm`, `EllipticPDE.overdetermined_annular_pos_grad_norm_strict`): when `f ≥ 0` on `frontier D` and `f x₀ > 0` at some outer boundary point, a solution satisfies `u > 0` on `D \ closure ω`, `0 ≤ ⟪grad_u, ν_ω⟫_ℝ` on `frontier ω` (and strictly `0 < ⟪grad_u, ν_ω⟫_ℝ` when `ω` is `C^{1,1}`), and `‖grad_u x‖ = ⟪grad_u x, ν_ω x⟫_ℝ` for every `x ∈ frontier ω`.

**Main declarations**

- `EllipticPDE.IsOverdeterminedAnnularSol`, `EllipticPDE.isOverdeterminedAnnularSol_def`, `EllipticPDE.isOverdeterminedAnnularSol_iff`
- `EllipticPDE.annular_bourgeois_darde_uniqueness`
- `EllipticPDE.hopf_grad_pos_of_harmonicOnNhd_of_lt_closedBall`
- `EllipticPDE.hopf_grad_neg_of_harmonicOnNhd_of_gt_closedBall`
- `EllipticPDE.harmonicOnNhd_pos_of_frontier_nonneg_of_outer_pos`
- `EllipticPDE.annular_nonneg_of_neumann_nonneg`, `EllipticPDE.annular_pos_of_neumann_pos`
- `EllipticPDE.overdetermined_annular_pos_grad_norm`
- `EllipticPDE.overdetermined_annular_pos_grad_norm_strict`
- `EllipticPDE.exists_overdetermined_annular_concentricBalls2D`
- `EllipticPDE.not_isOverdeterminedAnnularSol_const_one`

**Literature-linked results**

- *theorem, exact match* — Bourgeois-Dardé annular obstacle identifiability theorem and qualitative sign rigidity. (17 declarations; Bourgeois & Dardé 2010; Serrin 1971)

**Sources**: [Isakov 1998](https://doi.org/10.1007/978-1-4899-0030-2), *Inverse Problems for Partial Differential Equations*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Bourgeois & Dardé 2010](https://doi.org/10.3934/ipi.2010.4.351), *A quasi-reversibility approach to solve the inverse obstacle problem*; [Serrin 1971](https://doi.org/10.1007/bf00250468), *A symmetry problem in potential theory*


### Quantitative Stability for Classical Serrin and Parallel-Surface Overdetermined PDEs

`PaperLib.Analysis.PDE.OverdeterminedSerrinStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/OverdeterminedSerrinStability.lean) · 5 public theorems · 0 definitions · 451 lines

This module formalizes the classical second-order elliptic quantitative stability pillars for Serrin's overdetermined Neumann problem and the parallel-surface overdetermined problem on connected bounded `C^{2,α}` domains in `ℝᵈ` (`d ≥ 2`), together with standard-Lean-axiom base cases on round balls and a genuine `C^∞` disconnected two-ball counterexample proving the sharpness of the connectedness hypothesis `IsPreconnected Ω` in the local problem:

1. **Aftalion–Busca–Reichel Logarithmic Serrin Stability** (`TauCeti.PDE.aftalion_busca_reichel_serrin_stability`): Aftalion, Busca, and Reichel (1999), *Advances in Differential Equations* **4**, no. 6, 907–932, Theorem 1.
2. **Ciraolo–Magnanini–Sakaguchi Linear Parallel-Surface Stability** (`TauCeti.PDE.ciraolo_magnanini_sakaguchi_parallel_surface_stability`): Ciraolo, Magnanini, and Sakaguchi (2016), *Journal d'Analyse Mathématique* **128**, 337–353, Theorem 1.1.
3. **Standard-Lean-axiom Minkowski ball identity, parallel-surface zero-defect base case, and disconnected two-ball sharpness counterexample** (`TauCeti.PDE.minkowskiSum_balls_eq_ball`, `TauCeti.PDE.classicalBallTorsion_parallel_surface_zero_defect`, `TauCeti.PDE.exists_disconnected_two_balls_constant_neumann`).

**Main declarations**

- `TauCeti.PDE.aftalion_busca_reichel_serrin_stability`
- `TauCeti.PDE.ciraolo_magnanini_sakaguchi_parallel_surface_stability`
- `TauCeti.PDE.minkowskiSum_balls_eq_ball`
- `TauCeti.PDE.classicalBallTorsion_parallel_surface_zero_defect`
- `TauCeti.PDE.exists_disconnected_two_balls_constant_neumann`

**Literature-linked results**

- *theorem, exact match* — Aftalion-Busca-Reichel Serrin stability, Ciraolo-Magnanini-Sakaguchi parallel-surface stability, and disconnected two-ball examples. (5 declarations; Aftalion, Busca & Reichel 1999; Ciraolo, Magnanini & Sakaguchi 2015; Serrin 1971)

**Sources**: [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Aftalion, Busca & Reichel 1999](https://doi.org/10.57262/ade/1366030751), *Approximate radial symmetry for overdetermined boundary value problems*; [Ciraolo, Magnanini & Sakaguchi 2015](https://doi.org/10.4171/jems/571), *Symmetry of minimizers with a level surface parallel to the boundary*; [Serrin 1971](https://doi.org/10.1007/bf00250468), *A symmetry problem in potential theory*


### Power Caccioppoli, Logarithmic BMO, and Crossover Estimates for the `p`-Laplacian

`PaperLib.Analysis.PDE.PLaplaceHarnack.Caccioppoli` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/PLaplaceHarnack/Caccioppoli.lean) · 6 public theorems · 1 definitions · 1,144 lines

This module establishes the foundational a priori estimates needed for Moser iteration and the Harnack inequality for normalized weak solutions `u ∈ W^{1,p}(Ω)` (`1 < p < ∞`) of `-Δ_p u = g` with `1 ≤ u ≤ M_u` and `|g| ≤ 1` almost everywhere on a finite-measure open domain `Ω ⊆ ℝ^N`:

**Main results**

- `PaperLib.NonlinearPotentialPDE.pLaplace_weakEq_of_mem_w1p0`: extends the weak `p`-Laplace equation from smooth compactly supported test functions `𝓓(Ω, ℝ)` to `W^{1,p}_0(Ω)`.
- `PaperLib.NonlinearPotentialPDE.exists_w1p_rpow_of_bounds`: Sobolev chain rule for real powers `u^α` (`α ∈ ℝ`) of bounded positive `W^{1,p}(Ω)` functions.
- `PaperLib.NonlinearPotentialPDE.exists_w1p0_pow_mul_rpow`: constructs compactly supported test functions `ψ^m u^β ∈ W^{1,p}_0(Ω)` with explicit value and weak gradient.
- `PaperLib.NonlinearPotentialPDE.pLaplace_power_caccioppoli`: the master power Caccioppoli inequality for any nonzero exponent `β : ℝ` and cutoff power `m ≥ p`.
- `PaperLib.NonlinearPotentialPDE.pLaplace_log_bmo_on_ball`: uniform BMO bound on `log u` via `β = 1 - p`, Poincaré–Wirtinger, and Jensen's inequality.
- `PaperLib.NonlinearPotentialPDE.pLaplace_crossover_on_ball`: John–Nirenberg crossover estimate linking positive and negative moments `⨍ u^{p₀}` and `⨍ u^{-p₀}` on an inner ball.

**Sources**: [Malý & Ziemer 1997](https://doi.org/10.1090/surv/051), *Fine Regularity of Solutions of Elliptic Partial Differential Equations*; [Lindqvist 2019](https://doi.org/10.1007/978-3-030-14501-9), *Notes on the Stationary p-Laplace Equation*; [Serrin 1964](https://doi.org/10.1007/bf02391014), *Local behavior of solutions of quasi-linear equations*; [Trudinger 1967](https://doi.org/10.1002/cpa.3160200406), *On Harnack type inequalities and their application to quasilinear elliptic equations*; [John & Nirenberg 1961](https://doi.org/10.1002/cpa.3160140317), *On functions of bounded mean oscillation*


### Moser Iteration Core, Subcritical Sobolev Embedding, and Affine Rescaling for the $p$-Laplacian

`PaperLib.Analysis.PDE.PLaplaceHarnack.IterationCore` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/PLaplaceHarnack/IterationCore.lean) · 6 public theorems · 0 definitions · 795 lines

This module provides reusable analytic foundations for Moser iteration and Harnack inequalities for weak solutions of $p$-Laplace equations on Euclidean balls:

**Main results**

- `PaperLib.NonlinearPotentialPDE.exists_subcritical_sobolev_ball`: a strict integrability gain $\chi > 1$ and Sobolev constant $S > 0$ on $W^{1,p}_0(B_r(0))$ for every $N \ge 1$, $p > 1$, and $r > 0$.
- `PaperLib.NonlinearPotentialPDE.moser_geom_product_bound`: closed-form geometric-product bound for Moser-type multiplicative recurrences.
- `PaperLib.NonlinearPotentialPDE.le_of_tendsto_setIntegral_rpow_le`: $L^q \to L^\infty$ passage for continuous nonnegative functions on Euclidean balls.
- `PaperLib.NonlinearPotentialPDE.giaquinta_mult_iter_bound`: Giaquinta multiplicative radius-iteration lemma eliminating singular $(R - r)^{-\alpha}$ factors.
- `PaperLib.NonlinearPotentialPDE.pLaplace_affine_rescale`: affine change-of-variables rescaling of weak $p$-Laplace solutions from $B_R(x_0)$ to the unit ball $B_1(0)$.
- `PaperLib.NonlinearPotentialPDE.harnack_chain_ball_half`: convex Harnack chain lemma propagating local comparability across $B_{1/2}(0)$.

**Sources**: [Giaquinta 1984](https://doi.org/10.1515/9781400881628), *Multiple Integrals in the Calculus of Variations and Nonlinear Elliptic Systems*; [Malý & Ziemer 1997](https://doi.org/10.1090/surv/051), *Fine Regularity of Solutions of Elliptic Partial Differential Equations*; [Serrin 1964](https://doi.org/10.1007/bf02391014), *Local behavior of solutions of quasi-linear equations*; [Trudinger 1967](https://doi.org/10.1002/cpa.3160200406), *On Harnack type inequalities and their application to quasilinear elliptic equations*; [Moser 1961](https://doi.org/10.1002/cpa.3160140329), *On Harnack's theorem for elliptic differential equations*


### Moser Iteration and Unit-Ball Normalized Serrin Harnack Inequality for the `p`-Laplacian

`PaperLib.Analysis.PDE.PLaplaceHarnack.MoserIteration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/PLaplaceHarnack/MoserIteration.lean) · 6 public theorems · 0 definitions · 1,306 lines

This module combines the power Caccioppoli and John–Nirenberg crossover estimates from `Caccioppoli.lean` with the iteration and affine-rescaling machinery from `IterationCore.lean` to establish the Moser iteration estimates and the normalized unit-ball Serrin Harnack inequality for weak solutions of `-Δ_p u = g` (`1 < p < ∞`):

**Main results**

- `PaperLib.NonlinearPotentialPDE.pLaplace_moser_one_step`: one-step reverse Hölder / Moser gain from `L^q(B_R(0))` to `L^{qχ}(B_r(0))` for any `0 < r < R ≤ 3 / 4` and `q ≠ 0, p - 1`.
- `PaperLib.NonlinearPotentialPDE.pLaplace_upper_Lp_to_Linf`: upper Moser iteration `L^p → L^∞` with explicit `(R - r)^{-α}` singular radius dependence.
- `PaperLib.NonlinearPotentialPDE.pLaplace_upper_Lsmall_to_Linf`: Giaquinta-interpolated upper bound `L^{p₀} → L^∞` for any `0 < p₀ < p`.
- `PaperLib.NonlinearPotentialPDE.pLaplace_lower_Lneg_to_Linf`: negative-exponent Moser iteration `L^{-p₀} → L^{-∞}` for any `0 < p₀`.
- `PaperLib.NonlinearPotentialPDE.serrin_harnack_normalized_smallBall`: normalized Harnack inequality on the inner ball `B_{1 / (16 √N)}(0) ⊂ B_1(0)`.
- `PaperLib.NonlinearPotentialPDE.serrin_harnack_normalized_ball_one`: full normalized unit-ball Serrin Harnack inequality on `B_{1/2}(0) ⊂ B_1(0)` via affine rescaling and a Harnack chain.

**Sources**: [Malý & Ziemer 1997](https://doi.org/10.1090/surv/051), *Fine Regularity of Solutions of Elliptic Partial Differential Equations*; [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Serrin 1964](https://doi.org/10.1007/bf02391014), *Local behavior of solutions of quasi-linear equations*; [Trudinger 1967](https://doi.org/10.1002/cpa.3160200406), *On Harnack type inequalities and their application to quasilinear elliptic equations*; [Moser 1961](https://doi.org/10.1002/cpa.3160140329), *On Harnack's theorem for elliptic differential equations*


### Symmetric Parabolic Cylinders and Parabolic BMO Spaces

`PaperLib.Analysis.PDE.ParabolicBMO.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/ParabolicBMO/Basic.lean) · 65 public theorems · 7 definitions · 866 lines

For space-time `ℝ × EuclideanSpace ℝ (Fin d)` written with the time coordinate first as `(t, x)`, this module defines symmetric parabolic cylinders `symParabolicCylinder r (t₀, x₀) = (t₀ - r ^ 2, t₀ + r ^ 2) × B_r(x₀)` and backward parabolic cylinders `backwardParabolicCylinder r (t₀, x₀) = (t₀ - r ^ 2, t₀) × B_r(x₀)`, together with the domain-localized and global symmetric parabolic BMO seminorms `parabolicBMOSeminormOn` and `parabolicBMOSeminorm`.

**Main declarations**

- `PaperLib.ParabolicBMO.symParabolicCylinder`: symmetric open parabolic cylinder `(t₀ - r ^ 2, t₀ + r ^ 2) × B_r(x₀)`.
- `PaperLib.ParabolicBMO.backwardParabolicCylinder`: backward open parabolic cylinder `(t₀ - r ^ 2, t₀) × B_r(x₀)`.
- `PaperLib.ParabolicBMO.parabolicBMOSeminormOn`, `PaperLib.ParabolicBMO.parabolicBMOSeminorm`: domain-localized and global symmetric parabolic BMO seminorms in `ℝ≥0∞`.
- `PaperLib.ParabolicBMO.parabolicBMOSeminormOn_add_le`, `PaperLib.ParabolicBMO.parabolicBMOSeminormOn_le_two_mul_of_abs_le`: subadditivity and `L^∞` bound `‖f‖_{pBMO(Ω)} ≤ 2 B`.
- `PaperLib.ParabolicBMO.toParabolicPoint`, `PaperLib.ParabolicBMO.setLAverage_symParabolicCylinder_le_of_closedBall_parabolicPoint`: measure-preserving bridge from closed parabolic balls on `ParabolicPoint (Fin d)` to symmetric parabolic cylinders.
- `PaperLib.ParabolicBMO.setLAverage_symParabolicCylinder_le_of_tendsto_of_nonneg_le`, `PaperLib.ParabolicBMO.setLAverage_symParabolicCylinder_le_of_monotone_tendsto`: stability of cylinder mean-oscillation bounds under dominated nonnegative and monotone pointwise limits.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for symmetric and backward parabolic cylinders and parabolic bounded mean oscillation spaces on Euclidean spacetime. (65 declarations; John & Nirenberg 1961; Fabes & Garofalo 1985; Moser 1964; Fabes & Stroock 1986)

**Sources**: [Lieberman 1996](https://doi.org/10.1142/3302), *Second Order Parabolic Differential Equations*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [John & Nirenberg 1961](https://doi.org/10.1002/cpa.3160140317), *On functions of bounded mean oscillation*; [Fabes & Garofalo 1985](https://doi.org/10.1090/s0002-9939-1985-0796447-6), *Parabolic B.M.O. and Harnack's Inequality*; [Moser 1964](https://doi.org/10.1002/cpa.3160170106), *A Harnack inequality for parabolic differential equations*; [Fabes & Stroock 1986](https://doi.org/10.1007/bf00251802), *A new proof of Moser's parabolic harnack inequality using the old ideas of Nash*


### Chapman–Kolmogorov Semigroup Identity and Mild-Solution Representation

`PaperLib.Analysis.PDE.ParabolicBMO.DampedPropagator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/ParabolicBMO/DampedPropagator.lean) · 3 public theorems · 0 definitions · 1,268 lines

For the whole-space linear parabolic potential propagator `PaperLib.ParabolicBMO.dampedHeatPropagator` of `∂ₜ w - ν Δ w + a(t, x) w = 0`, this module proves the termwise and summed Chapman–Kolmogorov semigroup identities across intermediate times `s < r₀ < t` and establishes the integral representation `u t x = ∫ y, dampedHeatPropagator ν a t x s y * u s y` for bounded mild solutions.

**Main declarations**

- `PaperLib.ParabolicBMO.propagatorTerm_chapman_kolmogorov`: Cauchy-convolution identity for Volterra Dyson iterates across an intermediate time `r₀ ∈ (s, t)`.
- `PaperLib.ParabolicBMO.dampedHeatPropagator_chapman_kolmogorov`: Chapman–Kolmogorov semigroup identity `Γ(t, x; s, y) = ∫ z, Γ(t, x; r₀, z) * Γ(r₀, z; s, y)`.
- `PaperLib.ParabolicBMO.mild_eq_integral_dampedHeatPropagator`: integral representation of bounded mild solutions on `(s, t]`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for Chapman-Kolmogorov semigroup identities and mild-solution representations for whole-space linear damped heat propagators. (3 declarations; Aronson 1967; Varadhan 1967; Dressel 1940; Dressel 1946)

**Sources**: [Eidelman, Kochubei & Ivasyshen 2004](https://doi.org/10.1007/978-3-0348-7844-9), *Analytic Methods in the Theory of Differential and Pseudo-Differential Equations of Parabolic Type*; [Stroock & Varadhan 1997](https://doi.org/10.1007/3-540-28999-2), *Multidimensional Diffusion Processes*; [Aronson 1967](https://doi.org/10.1090/s0002-9904-1967-11830-5), *Bounds for the fundamental solution of a parabolic equation*; [Varadhan 1967](https://doi.org/10.1002/cpa.3160200210), *On the behavior of the fundamental solution of the heat equation with variable coefficients*; [Dressel 1940](https://doi.org/10.1215/s0012-7094-40-00711-6), *The fundamental solution of the parabolic equation*; [Dressel 1946](https://doi.org/10.1215/s0012-7094-46-01307-5), *The fundamental solution of the parabolic equation, II*


### Scale-Invariant Interior $L^p \to L^\infty$ Parabolic Estimates

`PaperLib.Analysis.PDE.ParabolicBMO.InteriorEstimate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/ParabolicBMO/InteriorEstimate.lean) · 10 public theorems · 3 definitions · 437 lines

For classical $C^{2,1}$ solutions $w$ of $\partial_t w - \kappa \Delta w = f$ ($\kappa > 0$) on a backward parabolic cylinder $Q_r^-(t_0, x_0) = (t_0 - r^2, t_0) \times B_r(x_0)$ in $\mathbb{R} \times \mathbb{R}^d$ ($d \ge 1$) with $p > (d + 2) / 2$, this module proves the scale-invariant interior $L^p \to L^\infty$ estimates (pointwise and essential-supremum forms), caloric specializations, universal constant lower bound `1 ≤ interiorHeatConst d p κ`, and concrete non-constant quadratic caloric polynomial benchmark `quadraticCaloric`.

**Main declarations**

- `PaperLib.ParabolicBMO.abs_le_interiorHeatConst_mul_of_isParabolicC21On`: pointwise interior $L^p \to L^\infty$ estimate on $Q_{r/2}^-(t_0, x_0)$.
- `PaperLib.ParabolicBMO.eLpNorm_top_le_interiorHeatConst_mul_of_isParabolicC21On`: essential-supremum (`eLpNorm · ⊤`) interior $L^p \to L^\infty$ estimate on $Q_{r/2}^-(t_0, x_0)$.
- `PaperLib.ParabolicBMO.abs_le_interiorHeatConst_mul_of_caloric`, `PaperLib.ParabolicBMO.eLpNorm_top_le_interiorHeatConst_mul_of_caloric`: homogeneous caloric ($f = 0$) interior $L^p$ mean-value bounds.
- `PaperLib.ParabolicBMO.one_le_interiorHeatConst`: universal sharpness lower bound `1 ≤ interiorHeatConst d p κ`.
- `PaperLib.ParabolicBMO.quadraticCaloric`, `PaperLib.ParabolicBMO.abs_quadraticCaloric_le_interiorHeatConst_mul`: non-constant quadratic caloric polynomial benchmark.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for scale-invariant interior L^p to L^infty bounds for classical parabolic solutions on backward parabolic cylinders. (10 declarations; Moser 1964; Nash 1958; Fabes & Stroock 1986; Aronson 1967)

**Sources**: [Ladyzhenskaya, Solonnikov & Ural'tseva 1968](https://doi.org/10.1090/mmono/023), *Linear and Quasi-linear Equations of Parabolic Type*; [Lieberman 1996](https://doi.org/10.1142/3302), *Second Order Parabolic Differential Equations*; [Moser 1964](https://doi.org/10.1002/cpa.3160170106), *A Harnack inequality for parabolic differential equations*; [Nash 1958](https://doi.org/10.2307/2372841), *Continuity of Solutions of Parabolic and Elliptic Equations*; [Fabes & Stroock 1986](https://doi.org/10.1007/bf00251802), *A new proof of Moser's parabolic harnack inequality using the old ideas of Nash*; [Aronson 1967](https://doi.org/10.1090/s0002-9904-1967-11830-5), *Bounds for the fundamental solution of a parabolic equation*


### The Parabolic John–Nirenberg Inequality

`PaperLib.Analysis.PDE.ParabolicBMO.JohnNirenberg` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/ParabolicBMO/JohnNirenberg.lean) · 19 public theorems · 6 definitions · 1,462 lines

This module proves the **Parabolic John–Nirenberg Inequality** and exponential integrability on backward parabolic cylinders in `(0, ∞) × ℝ^d` and `ℝ × ℝ^d` for functions of bounded symmetric parabolic mean oscillation, entirely in Lean with standard axioms.

**Main declarations**

- `PaperLib.ParabolicBMO.parabolicCube`: half-open anisotropic parabolic cube `[a, a + 4 h ^ 2) × ∏ᵢ [cᵢ - h, cᵢ + h)`.
- `PaperLib.ParabolicBMO.parabolicJNConst`, `PaperLib.ParabolicBMO.parabolicJNExp`: explicit positive dimensional constants in the parabolic John–Nirenberg inequality.
- `PaperLib.ParabolicBMO.measure_gt_abs_sub_setAverage_backwardParabolicCylinder_le`: the Parabolic John–Nirenberg Inequality on `(0, ∞) × ℝ^d`.
- `measure_gt_abs_sub_setAverage_backwardParabolicCylinder_le_of_parabolicBMOSeminorm`: whole-space Parabolic John–Nirenberg Inequality on `ℝ × ℝ^d`.
- `PaperLib.ParabolicBMO.parabolicJNExpIntConst`, `PaperLib.ParabolicBMO.integrableOn_exp_mul_abs_sub_setAverage_backwardParabolicCylinder`, `PaperLib.ParabolicBMO.setAverage_exp_mul_abs_sub_setAverage_backwardParabolicCylinder_le`: exponential integrability on backward parabolic cylinders for `0 ≤ σ` with `σ * M ≤ parabolicJNExp d / 2`.
- `PaperLib.ParabolicBMO.parabolicBMOSeminorm_indicator_le_two`, `PaperLib.ParabolicBMO.one_half_le_parabolicBMOSeminorm_indicator_Ioi`, `PaperLib.ParabolicBMO.parabolicBMOSeminormOn_indicator_Ioo_inv_eq_top`, `PaperLib.ParabolicBMO.integrableOn_symParabolicCylinder_abs_rpow_neg_half`, `PaperLib.ParabolicBMO.parabolicBMOSeminormOn_abs_rpow_neg_half_eq_top`: positive and negative sharpness benchmarks for symmetric parabolic BMO.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for the parabolic John-Nirenberg inequality and exponential integrability on backward parabolic cylinders. (19 declarations; John & Nirenberg 1961; Fabes & Garofalo 1985; Aimar 1988; Saari 2016)

**Sources**: [Lieberman 1996](https://doi.org/10.1142/3302), *Second Order Parabolic Differential Equations*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [John & Nirenberg 1961](https://doi.org/10.1002/cpa.3160140317), *On functions of bounded mean oscillation*; [Fabes & Garofalo 1985](https://doi.org/10.1090/s0002-9939-1985-0796447-6), *Parabolic B.M.O. and Harnack's Inequality*; [Aimar 1988](https://doi.org/10.1090/s0002-9947-1988-0927690-8), *Elliptic and Parabolic BMO and Harnack's Inequality*; [Saari 2016](https://doi.org/10.4171/rmi/906), *Parabolic BMO and global integrability of supersolutions to doubly nonlinear parabolic equations*; [Kim, Kim & Lim 2015](https://doi.org/10.1016/j.jmaa.2015.02.065), *Parabolic BMO estimates for pseudo-differential operators of arbitrary order*


### Classical $C^{2,1}$ Parabolic Regularity and Interior Heat Constant

`PaperLib.Analysis.PDE.ParabolicBMO.ParabolicRegularity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/ParabolicBMO/ParabolicRegularity.lean) · 21 public theorems · 3 definitions · 336 lines

This module defines classical $C^{2,1}$ parabolic regularity `PaperLib.ParabolicBMO.IsParabolicC21On` on spacetime subsets of `ℝ × EuclideanSpace ℝ (Fin d)`, proves its closure under linear operations, parabolic scaling, and translation, and defines the explicit positive constant `PaperLib.ParabolicBMO.interiorHeatConst` governing interior $L^p \to L^\infty$ estimates for $\partial_t w - \kappa \Delta w = f$ when $p > (d + 2) / 2$.

**Main declarations**

- `PaperLib.ParabolicBMO.IsParabolicC21On`: classical $C^{2,1}$ parabolic regularity on spacetime subsets.
- `PaperLib.ParabolicBMO.isParabolicC21On_iff`: `@[grind =]` characterization of `IsParabolicC21On`.
- `PaperLib.ParabolicBMO.IsParabolicC21On.continuousOn_laplacian`: joint continuity of $(t, x) \mapsto \Delta(w\,t)\,x$.
- `PaperLib.ParabolicBMO.IsParabolicC21On.comp_parabolicScale`, `PaperLib.ParabolicBMO.IsParabolicC21On.comp_translate`: stability under parabolic rescaling and translation.
- `PaperLib.ParabolicBMO.interiorHeatConst`, `PaperLib.ParabolicBMO.interiorHeatConst_pos`: explicit positive constant in the interior $L^p \to L^\infty$ parabolic estimate.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for classical C^(2,1) parabolic regularity, closure under scaling and translation, and explicit interior heat constants. (21 declarations; Moser 1964; Nash 1958; Il'in, Kalashnikov & Oleinik 1962; Fabes 1966)

**Sources**: [Krylov 1996](https://doi.org/10.1090/gsm/012), *Lectures on Elliptic and Parabolic Equations in Hölder Spaces*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Moser 1964](https://doi.org/10.1002/cpa.3160170106), *A Harnack inequality for parabolic differential equations*; [Nash 1958](https://doi.org/10.2307/2372841), *Continuity of Solutions of Parabolic and Elliptic Equations*; [Il'in, Kalashnikov & Oleinik 1962](https://doi.org/10.1070/rm1962v017n03abeh004115), *Linear Equations of the Second Order of Parabolic Type*; [Fabes 1966](https://doi.org/10.4064/sm-28-1-81-131), *Singular integrals and partial differential equations of parabolic type*


### Positivity and Free-Heat Domination for Linear Parabolic Potential Propagators

`PaperLib.Analysis.PDE.ParabolicBMO.PropagatorPositivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/ParabolicBMO/PropagatorPositivity.lean) · 4 public theorems · 0 definitions · 1,113 lines

This module proves Volterra kernel-collapse identities, strict positivity / nonnegativity `0 ≤ Γ(t, x; s, y)`, free-heat domination `Γ(t, x; s, y) ≤ G_ν(t - s, x - y)` for nonnegative potentials `0 ≤ a ≤ M`, and the quadratic Duhamel deficit lower bound `dampedHeatPropagator_duhamel_sub_ge` via Volterra uniqueness against the screened perturbation series.

**Main declarations**

- `PaperLib.ParabolicBMO.heatKernel_volterra_collapse`: spatial heat-kernel collapse of nested Volterra integrals.
- `PaperLib.ParabolicBMO.dampedHeatPropagator_nonneg`: nonnegativity `0 ≤ Γ(t, x; s, y)` for bounded measurable potentials.
- `PaperLib.ParabolicBMO.dampedHeatPropagator_le_heatKernel`: free-heat domination `Γ(t, x; s, y) ≤ G_ν(t - s, x - y)` when `0 ≤ a ≤ M`.
- `PaperLib.ParabolicBMO.dampedHeatPropagator_duhamel_sub_ge`: quadratic Duhamel lower bound for nonnegative potentials.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for Volterra kernel-collapse identities, nonnegativity, free-heat domination, and Duhamel lower bounds for linear parabolic potential propagators. (4 declarations; Aronson 1967; Dressel 1940; Dressel 1946; Varadhan 1967)

**Sources**: [Protter & Weinberger 1984](https://doi.org/10.1007/978-1-4612-5282-5), *Maximum Principles in Differential Equations*; [Eidelman, Kochubei & Ivasyshen 2004](https://doi.org/10.1007/978-3-0348-7844-9), *Analytic Methods in the Theory of Differential and Pseudo-Differential Equations of Parabolic Type*; [Aronson 1967](https://doi.org/10.1090/s0002-9904-1967-11830-5), *Bounds for the fundamental solution of a parabolic equation*; [Dressel 1940](https://doi.org/10.1215/s0012-7094-40-00711-6), *The fundamental solution of the parabolic equation*; [Dressel 1946](https://doi.org/10.1215/s0012-7094-46-01307-5), *The fundamental solution of the parabolic equation, II*; [Varadhan 1967](https://doi.org/10.1002/cpa.3160200210), *On the behavior of the fundamental solution of the heat equation with variable coefficients*


### Volterra Dyson Series for Linear Parabolic Potential Propagators

`PaperLib.Analysis.PDE.ParabolicBMO.PropagatorSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/ParabolicBMO/PropagatorSeries.lean) · 22 public theorems · 2 definitions · 645 lines

Flags: 1 formalization caveat

For diffusivity `ν > 0` and a jointly measurable potential `a : ℝ → EuclideanSpace ℝ (Fin d) → ℝ`, this module constructs the Volterra Dyson iterates `propagatorTerm ν a k` and full evolution kernel `dampedHeatPropagator ν a` (`Γ(t, x; s, y)`) for the whole-space linear damped heat equation `∂ₜ w - ν Δ w + a(t, x) w = 0`, establishes the Gaussian bridge completion-of-squares identity, proves joint measurability and factorial Gaussian bounds, evaluates the constant-potential benchmark, and derives the Duhamel Volterra integral equation.

**Main declarations**

- `PaperLib.ParabolicBMO.heatKernel_mul_heatKernel_eq_bridge`: Gaussian bridge factorization identity.
- `PaperLib.ParabolicBMO.integrable_heatKernel_mul_heatKernel`, `PaperLib.ParabolicBMO.integral_heatKernel_mul_heatKernel`: two-time Gaussian convolution identity.
- `PaperLib.ParabolicBMO.propagatorTerm`: `k`-th Volterra Dyson iterate.
- `PaperLib.ParabolicBMO.dampedHeatPropagator`: the evolution kernel `Γ(t, x; s, y)`.
- `PaperLib.ParabolicBMO.measurable_propagatorTerm`, `PaperLib.ParabolicBMO.measurable_dampedHeatPropagator`: joint measurability in `(t, x, s, y)`.
- `PaperLib.ParabolicBMO.abs_propagatorTerm_le`, `PaperLib.ParabolicBMO.abs_dampedHeatPropagator_le`: factorial and exponential Gaussian bounds.
- `PaperLib.ParabolicBMO.dampedHeatPropagator_const`: closed-form benchmark for constant damping potential.
- `PaperLib.ParabolicBMO.dampedHeatPropagator_duhamel_sub`: Duhamel Volterra integral equation.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for Volterra Dyson series iterates and evolution kernel construction for whole-space linear damped parabolic equations. (22 declarations; Dressel 1940; Dressel 1946; Friedman 1957; Fabes 1966)

**Sources**: [Pazy 1983](https://doi.org/10.1007/978-1-4612-5561-1), *Semigroups of Linear Operators and Applications to Partial Differential Equations*; [Eidelman, Kochubei & Ivasyshen 2004](https://doi.org/10.1007/978-3-0348-7844-9), *Analytic Methods in the Theory of Differential and Pseudo-Differential Equations of Parabolic Type*; [Dressel 1940](https://doi.org/10.1215/s0012-7094-40-00711-6), *The fundamental solution of the parabolic equation*; [Dressel 1946](https://doi.org/10.1215/s0012-7094-46-01307-5), *The fundamental solution of the parabolic equation, II*; [Friedman 1957](https://doi.org/10.1215/s0012-7094-57-02450-x), *Classes of solutions of linear systems of partial differential equations of parabolic type*; [Fabes 1966](https://doi.org/10.4064/sm-28-1-81-131), *Singular integrals and partial differential equations of parabolic type*


### Unit Backward-Cylinder $L^p \to L^\infty$ Parabolic Estimate

`PaperLib.Analysis.PDE.ParabolicBMO.UnitCylinderEstimate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/ParabolicBMO/UnitCylinderEstimate.lean) · 1 public theorems · 7 definitions · 1,438 lines

This module establishes the cutoff Duhamel representation and off-diagonal Gaussian kernel bounds on the unit backward parabolic cylinder $Q_1^-(0, 0) = (-1, 0) \times B_1(0)$, culminating in the unit-scale interior $L^p \to L^\infty$ estimate `PaperLib.ParabolicBMO.abs_le_interiorHeatConst_mul_unit` for $p > (d + 2) / 2$.

**Main declarations**

- `PaperLib.ParabolicBMO.abs_le_interiorHeatConst_mul_unit`: unit backward-cylinder $L^p \to L^\infty$ estimate on $(-1/2, 0) \times B_{1/2}(0)$ for classical $C^{2,1}$ solutions of $\partial_t w - \kappa \Delta w = f$ on $(-1, 0) \times B_1(0)$.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for cutoff Duhamel representation, off-diagonal Gaussian kernel bounds, and unit backward-cylinder L^p to L^infty parabolic estimates. (1 declaration; Moser 1964; Fabes & Stroock 1986; Aronson 1967; Fabes 1966)

**Sources**: [Ladyzhenskaya, Solonnikov & Ural'tseva 1968](https://doi.org/10.1090/mmono/023), *Linear and Quasi-linear Equations of Parabolic Type*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Moser 1964](https://doi.org/10.1002/cpa.3160170106), *A Harnack inequality for parabolic differential equations*; [Fabes & Stroock 1986](https://doi.org/10.1007/bf00251802), *A new proof of Moser's parabolic harnack inequality using the old ideas of Nash*; [Aronson 1967](https://doi.org/10.1090/s0002-9904-1967-11830-5), *Bounds for the fundamental solution of a parabolic equation*; [Fabes 1966](https://doi.org/10.4064/sm-28-1-81-131), *Singular integrals and partial differential equations of parabolic type*


### Domains, Function Spaces, and PDE Carriers for 1D Parabolic Backstepping

`PaperLib.Analysis.PDE.ParabolicBackstepping.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/ParabolicBackstepping/Basic.lean) · 77 public theorems · 34 definitions · 787 lines

Defines the canonical geometric domains, classical/Sobolev/Hölder function spaces, spatial `L^p` and classical `W^{1,p}` norms, modular coefficient hypotheses, kernel PDE equations, feedback boundary laws, and closed-loop classical solution predicates for 1D linear space-time-varying parabolic PIDEs on `(0, 1) × (0, T)`.

**Main declarations**

- `ParabolicBackstepping.triangleD`, `ParabolicBackstepping.openQ`, `ParabolicBackstepping.closedQ`, `ParabolicBackstepping.closedQInf`, `ParabolicBackstepping.parabolicClosedQ`, `ParabolicBackstepping.parabolicClosedQInf`.
- `ParabolicBackstepping.partialX`, `ParabolicBackstepping.partialXX`, `ParabolicBackstepping.partialT`, `ParabolicBackstepping.InC21`.
- `ParabolicBackstepping.partialKX`, `ParabolicBackstepping.partialKY`, `ParabolicBackstepping.partialKXX`, `ParabolicBackstepping.partialKYY`, `ParabolicBackstepping.InC1D`, `ParabolicBackstepping.InC2D`.
- `ParabolicBackstepping.InW212`, `ParabolicBackstepping.InParabolicHolderInf`, `ParabolicBackstepping.InParabolicHolderSlab`, `ParabolicBackstepping.InH2Theta`.
- `ParabolicBackstepping.lpNorm01`, `ParabolicBackstepping.w1pNorm`.
- `ParabolicBackstepping.muCoeff`, `ParabolicBackstepping.underlineLambda`, `ParabolicBackstepping.underlineLambda_pos_of_sSup_lt`, `ParabolicBackstepping.underlineLambda_le_of_bddAbove`, `ParabolicBackstepping.HasCoeffDecomposition`, `ParabolicBackstepping.HasDecayingSpatialOscillation`, `ParabolicBackstepping.HasReactionGap`, `ParabolicBackstepping.HasStandingCoeffAssumptions`, `ParabolicBackstepping.IsKernelPDE`, `ParabolicBackstepping.IsClassicalKernelSolution`, `ParabolicBackstepping.controlLaw`, `ParabolicBackstepping.InInitialSetW0`, `ParabolicBackstepping.IsPlantSolution`, `ParabolicBackstepping.IsClosedLoopSolution`.

**Literature-linked results**

- *theorem, close match* — Geometric domain properties, derivative linearity, L^p/W^{1,p} scaling and comparisons, positivity of the lower spectral reaction margin underlineLambda, and structural equivalences. (67 declarations; Smyshlyaev & Krstic 2004; Krylov 1996)

**Sources**: [Smyshlyaev & Krstic 2004](https://doi.org/10.1109/tac.2004.838495), *Closed-Form Boundary State Feedbacks for a Class of 1-D Partial Integro-Differential Equations*; [Krylov 1996](https://doi.org/10.1090/gsm/012), *Lectures on Elliptic and Parabolic Equations in Hölder Spaces*; [Krstic & Smyshlyaev 2008](https://doi.org/10.1137/1.9780898718607), *Boundary Control of PDEs*


### Explicit Modified Bessel Backstepping Kernel

`PaperLib.Analysis.PDE.ParabolicBackstepping.BesselKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/ParabolicBackstepping/BesselKernel.lean) · 23 public theorems · 5 definitions · 662 lines

Constructs the explicit modified Bessel kernel of Smyshlyaev and Krstic for constant-in-space reaction coefficients, `k(x, y) = (λ₀ x / 2) I₁(√(λ₀(x² - y²))) / √(λ₀(x² - y²))`, via the entire power series `besselSeries1` and `besselSeries2`, establishes analyticity, the Bessel ODE identity, positivity on `[0, ∞)`, `C^2(D)` regularity, and verification of the kernel PDE `(IsKernelPDE lam0 0 0)` on the kernel triangle `D`.

**Main declarations**

- `ParabolicBackstepping.besselSeries1`, `ParabolicBackstepping.besselSeries2`.
- `ParabolicBackstepping.analyticOnNhd_besselSeries1`, `ParabolicBackstepping.analyticOnNhd_besselSeries2`, `ParabolicBackstepping.contDiff_besselSeries1`, `ParabolicBackstepping.contDiff_besselSeries2`.
- `ParabolicBackstepping.besselI_one_div_eq_besselSeries1`, `ParabolicBackstepping.besselI_two_div_sq_eq_besselSeries2`, `ParabolicBackstepping.tendsto_besselI_one_div`, `ParabolicBackstepping.tendsto_besselI_two_div_sq`.
- `ParabolicBackstepping.hasDerivAt_besselSeries1`, `ParabolicBackstepping.besselSeries2_ode`, `ParabolicBackstepping.one_le_besselSeries1_of_nonneg`, `ParabolicBackstepping.half_le_besselSeries2_of_nonneg`.
- `ParabolicBackstepping.besselKernel`, `ParabolicBackstepping.inC2D_besselKernel`, `ParabolicBackstepping.partialKX_partialKY_besselKernel`, `ParabolicBackstepping.isKernelPDE_besselKernel`, `ParabolicBackstepping.partialKX_besselKernel_pos_on_boundary`.

**Literature-linked results**

- *theorem, close match* — Analyticity, positivity, Bessel ODE identities, C^2(D) regularity, verification of the kernel PDE on the kernel triangle, and boundary-derivative positivity. (23 declarations; Smyshlyaev & Krstic 2004; Krstic & Smyshlyaev 2008)

**Sources**: [Smyshlyaev & Krstic 2004](https://doi.org/10.1109/tac.2004.838495), *Closed-Form Boundary State Feedbacks for a Class of 1-D Partial Integro-Differential Equations*; [Krstic & Smyshlyaev 2008](https://doi.org/10.1137/1.9780898718607), *Boundary Control of PDEs*; [Whittaker & Watson 1996](https://doi.org/10.1017/9781009004091), *A Course of Modern Analysis*


### Explicit Backstepping Modes, Base-Case Stabilization, and Sharpness

`PaperLib.Analysis.PDE.ParabolicBackstepping.Stabilization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/ParabolicBackstepping/Stabilization.lean) · 5 public theorems · 4 definitions · 847 lines

Establishes an explicit trigonometric backstepping mode for the modified Bessel kernel, an unconditional base-case exponential stabilization result in spatial `L^p(0, 1)` and `W^{1,p}(0, 1)` (`1 ≤ p ≤ ∞`), and sharpness counterexamples for the spectral-margin and boundary-compatibility hypotheses in 1D parabolic backstepping, proved strictly under standard Lean axioms.

**Main results**

- `PaperLib.ParabolicBackstepping.hasDerivAt_integral_upper_diag`: Leibniz rule for differentiating `x ↦ ∫ y in a..x, φ x y`.
- `PaperLib.ParabolicBackstepping.bessel_cos_mode_backstepping_identity`: exact backstepping transformation and Robin boundary compatibility of `cos(√λ₀ x)` for `besselKernel lam0`.
- `PaperLib.ParabolicBackstepping.baseCase_bessel_cos_stabilization`: explicit exponentially decaying classical closed-loop solution `e^{-λ₀ t} cos(√λ₀ x)` in `L^p(0, 1)` and `W^{1,p}(0, 1)`.
- `PaperLib.ParabolicBackstepping.sharpness_sSup_c_lt_lam0_necessary`: counterexample showing exponential decay fails when `sup c < λ₀` is violated (`c ≡ λ₀ = 1`).
- `PaperLib.ParabolicBackstepping.sharpness_boundaryCompatibility_necessary`: counterexample showing no classical closed-loop solution exists when Robin compatibility at `x = 1` fails.

**Literature-linked results**

- *theorem, close match* — Explicit Bessel cosine-mode backstepping stabilization base cases and necessity of standing spectral-margin and boundary-compatibility assumptions. (4 declarations; Krstic & Smyshlyaev 2008; Smyshlyaev & Krstic 2004)
- *theorem, close match* — Differentiation under the integral sign with upper limit equal to the differentiation variable. (1 declaration; Bogachev 2007)

**Sources**: [Krstic & Smyshlyaev 2008](https://doi.org/10.1137/1.9780898718607), *Boundary Control of PDEs*; [Smyshlyaev & Krstic 2004](https://doi.org/10.1109/tac.2004.838495), *Closed-Form Boundary State Feedbacks for a Class of 1-D Partial Integro-Differential Equations*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Lieberman 1996](https://doi.org/10.1142/3302), *Second Order Parabolic Differential Equations*


### Critical Logarithmic Radial Cutoffs for Parabolic Capacity

`PaperLib.Analysis.PDE.ParabolicCapacity.CriticalCutoffs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/ParabolicCapacity/CriticalCutoffs.lean) · 24 public theorems · 2 definitions · 714 lines

Piecewise-defined smooth logarithmic radial cutoff profiles `logRadialProfile` and `criticalLogRadialCutoff` on a finite-dimensional real inner product space `E`, together with regularity, compact support, harmonicity outside the transition annulus, $K_0$ mass bound, and the $K_2$ logarithmic decay estimate in dimensions $N \ge 3$ at the critical exponent $p = N / (N - 2)$.

**Main declarations**

- `TauCeti.PDE.logRadialProfile`, `TauCeti.PDE.criticalLogRadialCutoff`: critical logarithmic radial profile and power-cutoff test function $\bar{\theta}_R$.
- `TauCeti.PDE.contDiff_logRadialProfile`, `TauCeti.PDE.contDiff_criticalLogRadialCutoff`, `TauCeti.PDE.hasCompactSupport_criticalLogRadialCutoff`: smoothness and compact support.
- `TauCeti.PDE.spaceProfileCapK0_criticalLogRadialCutoff_le`: upper bound $K_0(\bar{\theta}_R) \le \omega_N R^N$.
- `TauCeti.PDE.exists_spaceProfileCapK2_criticalLogRadialCutoff_le`, `TauCeti.PDE.exists_spaceProfileCapK2_criticalLogRadialCutoff_le_of_exp_le`, `TauCeti.PDE.spaceProfileCapK2_criticalLogRadialCutoff_lt_top`: logarithmic decay estimates and finiteness for $K_2(\bar{\theta}_R)$ when $N \ge 3$, $p = N / (N - 2)$, and $k > N$.

**Literature-linked results**

- *theorem, close match* — Support, smoothness, exterior harmonicity, K0 mass bounds, and logarithmic K2 capacity decay estimates for critical radial cutoffs. (24 declarations; D'Ambrosio & Mitidieri 2010; Quittner & Souplet 2007)

**Sources**: [D'Ambrosio & Mitidieri 2010](https://doi.org/10.1016/j.aim.2009.12.017), *A priori estimates, positivity results, and nonexistence theorems for quasilinear degenerate elliptic inequalities*; [Quittner & Souplet 2007](https://doi.org/10.1007/978-3-7643-8442-5), *Superlinear Parabolic Problems*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*


### Rescaled Time and Subcritical Radial Spatial Cutoffs for Parabolic Capacity

`PaperLib.Analysis.PDE.ParabolicCapacity.Cutoffs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/ParabolicCapacity/Cutoffs.lean) · 71 public theorems · 8 definitions · 914 lines

Explicit smooth bump and transition profiles, power-rescaled time cutoffs, radial power-cutoff Laplacian factorizations, and subcritical algebraic radial cutoffs for the Mitidieri--Pohozaev parabolic capacity method on a finite-dimensional real inner product space `E`.

**Main declarations**

- `TauCeti.PDE.parabolicCapBumpUnit`, `TauCeti.PDE.radialCutoffProfile`, `TauCeti.PDE.logCutoffProfile`: explicit smooth bump on `[5/4, 7/4] ⊂ (1, 2)` and smooth transition step cutoffs on `[1, 2]` and `[0, 1]`.
- `TauCeti.PDE.timePowerCutoff`, `TauCeti.PDE.timeProfileCapI0_timePowerCutoff`, `TauCeti.PDE.setIntegral_Ioo_pow_pos`, `TauCeti.PDE.timeProfileCapI1_timePowerCutoff`: power-rescaled time cutoffs $\eta(t / T)^k$, positivity, and exact scaling of $I_0$ and $I_1$.
- `TauCeti.PDE.radialPowerProfile`, `TauCeti.PDE.radialPowerQuadFactor`, `TauCeti.PDE.radialPowerCapConst`, `TauCeti.PDE.laplacian_radialPowerProfile`, `TauCeti.PDE.capDensity_radialPowerProfile`, `TauCeti.PDE.capDensity_radialPowerProfile_le`: Laplacian factorization and pointwise capacity density bound for $\rho(|x|^2)^k$.
- `TauCeti.PDE.subcriticalRadialCutoff`, `TauCeti.PDE.spaceProfileCapK0_subcriticalRadialCutoff`, `TauCeti.PDE.spaceProfileCapK2_subcriticalRadialCutoff`: subcritical radial cutoffs $\xi(|x|^2 / R^2)^k$ with $K_0$ and $K_2$ scaling.

**Literature-linked results**

- *theorem, close match* — Compact support, derivative factorization, capacity-density scaling, I0/I1 temporal capacity estimates, and K0/K2 spatial capacity bounds for subcritical cutoffs. (71 declarations; D'Ambrosio & Mitidieri 2010; Quittner & Souplet 2019)

**Sources**: [D'Ambrosio & Mitidieri 2010](https://doi.org/10.1016/j.aim.2009.12.017), *A priori estimates, positivity results, and nonexistence theorems for quasilinear degenerate elliptic inequalities*; [Quittner & Souplet 2019](https://doi.org/10.1007/978-3-030-18222-9), *Superlinear Parabolic Problems*; [Ladyzhenskaya, Solonnikov & Ural'tseva 1968](https://doi.org/10.1090/mmono/023), *Linear and Quasi-linear Equations of Parabolic Type*


### Local `Lᵖ` Spaces, Parabolic Test Functions, and Capacity Functionals

`PaperLib.Analysis.PDE.ParabolicCapacity.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/ParabolicCapacity/Defs.lean) · 73 public theorems · 18 definitions · 1,055 lines

Foundational definitions, algebraic and Fubini--Tonelli equivalences, and capacity functionals for the nonlinear parabolic capacity method applied to the inhomogeneous semilinear heat equation $$\partial_t u - \Delta_x u = |u|^p + w(x) \qquad \text{in } (0, \infty) \times E$$ on a finite-dimensional real inner product space `E`.

**Main declarations**

- `MeasureTheory.MemLpLoc`: local `L^p(U, μ)` membership on an arbitrary topological measure space via `MemLp f p (μ.restrict K)` on every compact subset `K ⊆ U`, with `_def`, `_iff`, monotonicity, `ContinuousOn.memLpLoc_of_isFiniteMeasureOnCompacts`, and `MemLpLoc.locallyIntegrableOn`.
- `TauCeti.PDE.IsParabolicTestFun`, `TauCeti.PDE.parabolicTimeDeriv`, `TauCeti.PDE.parabolicSpatialDeriv`, `TauCeti.PDE.parabolicSpatialFDeriv2`, `TauCeti.PDE.parabolicSpatialLaplacian`: compactly supported $C_c^{1,2}((0, \infty) \times E)$ test functions and their partial time derivative, spatial derivatives, and spatial Laplacian.
- `TauCeti.PDE.separableTest`: tensor-product test functions $(\eta \otimes \phi)(t, x) = \eta(t)\,\phi(x)$ with regularity, support, derivative, and nonnegativity API.
- `TauCeti.PDE.IsGlobalWeakSemilinearHeat`: global weak solutions in $L^p_{\mathrm{loc}}((0, \infty) \times E)$ of $\partial_t u - \Delta_x u = |u|^p + w(x)$ for $p > 1$ and $w \in L^1_{\mathrm{loc}}(E)$, together with product-space integrability and Fubini--Tonelli identities.
- `TauCeti.PDE.youngCapacityConst`, `TauCeti.PDE.parabolicTimeCapDensity`, `TauCeti.PDE.parabolicSpaceCapDensity`, `TauCeti.PDE.parabolicTimeCapJ1`, `TauCeti.PDE.parabolicSpaceCapJ2`, `TauCeti.PDE.timeProfileCapI0`, `TauCeti.PDE.timeProfileCapI1`, `TauCeti.PDE.spaceProfileCapK0`, `TauCeti.PDE.spaceProfileCapK2`: the Young capacity constant $c_p$ and the extended nonnegative parabolic capacity functionals $J_1, J_2$ and $1\mathrm{D}$/spatial factors $I_0, I_1, K_0, K_2$.
- `TauCeti.PDE.exists_contDiff_hasCompactSupport_integral_mul_pos_of_not_ae_zero`: existence of a smooth compactly supported test function pairing positively with any nonzero locally integrable forcing.

**Literature-linked results**

- *theorem, close match* — Vector-space and compactness properties of MemLpLoc, support and differential properties of separable parabolic test functions, and measurability and positivity properties of nonlinear capacity densities. (73 declarations; Quittner & Souplet 2007; D'Ambrosio & Mitidieri 2010; Ziemer 1989)

**Sources**: [Ziemer 1989](https://doi.org/10.1007/978-1-4612-1015-3), *Weakly Differentiable Functions*; [Maz'ya 2011](https://doi.org/10.1007/978-3-642-15564-2), *Sobolev Spaces*; [Quittner & Souplet 2007](https://doi.org/10.1007/978-3-7643-8442-5), *Superlinear Parabolic Problems*; [D'Ambrosio & Mitidieri 2010](https://doi.org/10.1016/j.aim.2009.12.017), *A priori estimates, positivity results, and nonexistence theorems for quasilinear degenerate elliptic inequalities*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*


### Parabolic Capacity A Priori Estimate, Factorization, and Steady-State Bridge

`PaperLib.Analysis.PDE.ParabolicCapacity.Estimate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/ParabolicCapacity/Estimate.lean) · 8 public theorems · 0 definitions · 623 lines

This module establishes the core analytic estimates for the nonlinear parabolic capacity method applied to global weak solutions of $\partial_t u - \Delta_x u = |u|^p + w(x)$ in $(0, \infty) \times E$, where $p > 1$, $w \in L^1_{\mathrm{loc}}(E)$, and $E$ is a finite-dimensional real inner product space:

1. **Null-set compatibility and a priori forcing bound**: finiteness of $J_1(\varphi)$ or $J_2(\varphi)$ forces $\partial_t \varphi = 0$ or $\Delta_x \varphi = 0$ almost everywhere on $\{\varphi = 0\}$, and combining Young's inequality with the weak formulation yields $$\iint_{(0,\infty)\times E} w(x)\,\varphi(t,x)\,dx\,dt \le c_p\bigl(J_1(\varphi) + J_2(\varphi)\bigr).$$
2. **Product capacity factorization**: for separable test functions $\eta \otimes \phi$, $J_1(\eta \otimes \phi) = I_1(\eta)\,K_0(\phi)$ and $J_2(\eta \otimes \phi) = I_0(\eta)\,K_2(\phi)$, yielding the separated forcing estimate $$\int_E w(x)\,\phi(x)\,dx \le c_p\left(\frac{I_1(\eta)}{I_0(\eta)}\,K_0(\phi) + K_2(\phi)\right).$$
3. **Green's second identity and steady-state bridge**: integration by parts against $C_c^2(E)$ test functions shows that every $C^2(E)$ steady-state solution of $-\Delta v = |v|^p + w$ a.e. lifts to a global weak solution $u(t, x) = v(x)$ of $\partial_t u - \Delta_x u = |u|^p + w$.

**Main declarations**

- `TauCeti.PDE.parabolicTimeDeriv_ae_eq_zero_of_J1_lt_top`: a.e. vanishing of `parabolicTimeDeriv φ` on `{φ = 0}` when `parabolicTimeCapJ1 p φ < ⊤`.
- `TauCeti.PDE.parabolicSpatialLaplacian_ae_eq_zero_of_J2_lt_top`: a.e. vanishing of `parabolicSpatialLaplacian φ` on `{φ = 0}` when `parabolicSpaceCapJ2 p φ < ⊤`.
- `TauCeti.PDE.IsGlobalWeakSemilinearHeat.integral_forcing_mul_le`: the general parabolic capacity a priori forcing estimate.
- `TauCeti.PDE.parabolicTimeCapJ1_separableTest`, `TauCeti.PDE.parabolicSpaceCapJ2_separableTest`: factorization of $J_1(\eta \otimes \phi)$ and $J_2(\eta \otimes \phi)$.
- `TauCeti.PDE.IsGlobalWeakSemilinearHeat.integral_forcing_mul_le_separable`: the separable a priori forcing estimate on $E$.
- `TauCeti.PDE.integral_mul_laplacian_eq_integral_laplacian_mul`: Green's second identity `∫ v Δψ = ∫ (Δv) ψ` for `v ∈ C^2(E)` and `ψ ∈ C_c^2(E)`.
- `TauCeti.PDE.isGlobalWeakSemilinearHeat_of_steady`: steady-state bridge lifting classical `C^2(E)` solutions of `-Δv = |v|^p + w` a.e. to global weak solutions on `(0, ∞) × E`.

**Literature-linked results**

- *theorem, close match* — A priori parabolic capacity forcing bounds J1/J2, null-set compatibility, separable test-function factorization, and the steady-state to parabolic weak-solution bridge. (8 declarations; D'Ambrosio & Mitidieri 2010; Weissler 1981)

**Sources**: [D'Ambrosio & Mitidieri 2010](https://doi.org/10.1016/j.aim.2009.12.017), *A priori estimates, positivity results, and nonexistence theorems for quasilinear degenerate elliptic inequalities*; [Weissler 1981](https://doi.org/10.1007/bf02761845), *Existence and non-existence of global solutions for a semilinear heat equation*; [Quittner & Souplet 2007](https://doi.org/10.1007/978-3-7643-8442-5), *Superlinear Parabolic Problems*


### Positive-Mass Nonexistence for Global Weak Semilinear Heat Solutions

`PaperLib.Analysis.PDE.ParabolicCapacity.Nonexistence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/ParabolicCapacity/Nonexistence.lean) · 4 public theorems · 0 definitions · 484 lines

Nonexistence of global weak solutions $u \in L^p_{\mathrm{loc}}((0, \infty) \times E)$ to $$\partial_t u - \Delta_x u = |u|^p + w(x) \qquad \text{in } (0, \infty) \times E$$ via the Mitidieri--Pohozaev parabolic capacity method, establishing sharpness of the Fujita-type critical threshold $p_c(N) = N / (N - 2)$ for $N \ge 3$ and unconditional nonexistence for $\dim E \le 2$ or constant positive forcing:

1. **Subcritical positive-mass nonexistence**: when $w \in L^1(E)$ has $\int_E w > 0$, $p > 1$, and $N < 2p'$, testing with $\eta_{R^2} \otimes \theta_R$ yields $\int_E w \theta_R \le C_* R^{N - 2p'} \to 0$, contradicting $\int_E w \theta_R \to \int_E w > 0$.
2. **Critical positive-mass nonexistence**: when $N \ge 3$, $p = N / (N - 2)$ ($2p' = N$), and $w \in L^1(E)$ has $\int_E w > 0$, testing with $\eta_{R^2 \ln R} \otimes \bar{\theta}_R$ for $R \ge e$ yields $\int_E w \bar{\theta}_R \le C_1 (\ln R)^{-p'} + C_2 (\ln R)^{1 - p'} \to 0$, contradicting $\int_E w \bar{\theta}_R \to \int_E w > 0$.
3. **Unified positive-mass nonexistence**: combines the subcritical and critical regimes when either $\dim E \le 2$ with $p > 1$, or $\dim E \ge 3$ with $1 < p \le \dim E / (\dim E - 2)$.
4. **Constant positive forcing nonexistence**: on any finite-dimensional real inner product space $E$, for $p > 1$ and $c > 0$, the infinite-mass constant forcing $w \equiv c$ admits no global weak solution.

**Main declarations**

- `TauCeti.PDE.not_isGlobalWeakSemilinearHeat_of_integral_pos_subcritical`: nonexistence for integrable positive-mass forcing when $p > 1$ and $\dim E < 2p'$.
- `TauCeti.PDE.not_isGlobalWeakSemilinearHeat_of_integral_pos_critical`: nonexistence for integrable positive-mass forcing at the critical exponent $p = N / (N - 2)$ ($N \ge 3$).
- `TauCeti.PDE.not_isGlobalWeakSemilinearHeat_of_integral_pos`: unified positive-mass nonexistence theorem when $\dim E \le 2$ with $p > 1$, or $\dim E \ge 3$ with $1 < p \le \dim E / (\dim E - 2)$.
- `TauCeti.PDE.not_isGlobalWeakSemilinearHeat_const_pos`: nonexistence for constant positive forcing $w \equiv c > 0$ on any finite-dimensional real inner product space $E$ for $p > 1$.

**Literature-linked results**

- *theorem, close match* — Nonexistence of global weak solutions for u_t - Delta u = |u|^p + w(x) under nonnegative-mass forcing for dim E &lt;= 2, subcritical and critical exponents p &lt;= N/(N-2), and constant positive forcing. (4 declarations; D'Ambrosio & Mitidieri 2010; Weissler 1981)

**Sources**: [D'Ambrosio & Mitidieri 2010](https://doi.org/10.1016/j.aim.2009.12.017), *A priori estimates, positivity results, and nonexistence theorems for quasilinear degenerate elliptic inequalities*; [Weissler 1981](https://doi.org/10.1007/bf02761845), *Existence and non-existence of global solutions for a semilinear heat equation*; [Quittner & Souplet 2019](https://doi.org/10.1007/978-3-030-18222-9), *Superlinear Parabolic Problems*


### Positive and Negative Global Weak-Solution Witnesses for Semilinear Heat Equations

`PaperLib.Analysis.PDE.ParabolicCapacity.Witnesses` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/ParabolicCapacity/Witnesses.lean) · 40 public theorems · 4 definitions · 933 lines

Explicit global weak-solution and nonexistence witnesses for the inhomogeneous semilinear heat equation $$\partial_t u - \Delta_x u = |u|^p + w(x) \qquad \text{in } (0, \infty) \times E$$ on a finite-dimensional real inner product space `E`:

1. **Divergence-free Laplacian integral**: for every $\psi \in C_c^2(E)$, $\int_E \Delta \psi(x)\,dx = 0$.
2. **Positive steady witnesses**:
- the trivial solution $(w, u) = (0, 0)$ for $p > 1$;
- constant negative forcings $w \equiv -c$ ($c \ge 0$) with steady solutions $u \equiv \pm c^{1/p}$;
- a compactly supported negative-mass forcing $w \in C_c(E)$ with $\int_E w < 0$ admitting a compactly supported smooth steady global weak solution;
- in dimension $N \ge 3$ and supercritical exponent $p > N / (N - 2)$, the radial profile $v_0(x) = (1 + |x|^2)^{-(N - 2)/2}$ with $-\Delta v_0 \in L^1(E)$, $v_0^p \in L^1(E)$, and continuous integrable positive-mass forcings $w_\varepsilon = \varepsilon(-\Delta v_0) - |\varepsilon v_0|^p$ ($\int_E w_\varepsilon > 0$ for small $\varepsilon > 0$) admitting global weak solutions $u_\varepsilon(t, x) = \varepsilon v_0(x)$.
3. **Negative witnesses**:
- for $w \equiv 0$, the constant $u \equiv 1$ is not a global weak solution for any $p > 1$;
- for any $w \in L^1_{\mathrm{loc}}(E)$ with $w \ge 0$ a.e. and $w \not\equiv 0$ a.e. (in particular $w \equiv c > 0$), $u \equiv 0$ is not a global weak solution for any $p > 1$.

**Main declarations**

- `TauCeti.PDE.integral_laplacian_eq_zero_of_hasCompactSupport`: vanishing of $\int_E \Delta\psi$ for $\psi \in C_c^2(E)$.
- `TauCeti.PDE.isGlobalWeakSemilinearHeat_zero`, `TauCeti.PDE.isGlobalWeakSemilinearHeat_const_neg_pos`, `TauCeti.PDE.isGlobalWeakSemilinearHeat_const_neg_neg`: trivial and constant negative forcing global weak solutions.
- `TauCeti.PDE.bumpSpatialTest`, `TauCeti.PDE.negMassSteadyForcing`, `TauCeti.PDE.integral_negMassSteadyForcing_neg`, `TauCeti.PDE.isGlobalWeakSemilinearHeat_negMassSteadyForcing`: compactly supported negative-mass steady forcing and global weak solution.
- `TauCeti.PDE.supercriticalSteadyProfile`, `TauCeti.PDE.supercriticalSteadyForcing`, `TauCeti.PDE.laplacian_supercriticalSteadyProfile`, `TauCeti.PDE.integrable_one_add_norm_sq_rpow_neg`, `TauCeti.PDE.integral_supercriticalSteadyForcing_pos`, `TauCeti.PDE.isGlobalWeakSemilinearHeat_supercriticalSteadyForcing`, `TauCeti.PDE.exists_supercritical_positiveMass_globalWeakSemilinearHeat`: supercritical steady positive-mass global weak solutions when $N \ge 3$ and $p > N / (N - 2)$.
- `TauCeti.PDE.not_isGlobalWeakSemilinearHeat_const_one_zero`, `TauCeti.PDE.not_isGlobalWeakSemilinearHeat_zero_of_ae_nonneg_of_not_ae_zero`, `TauCeti.PDE.not_isGlobalWeakSemilinearHeat_zero_const_pos`: negative global weak-solution witnesses.

**Literature-linked results**

- *theorem, close match* — Global weak-solution witnesses for zero, negative-constant, and negative-mass forcings, supercritical positive-mass global solutions above N/(N-2), and zero-solution nonexistence sharpness. (40 declarations; Quittner & Souplet 2007; Weissler 1981)

**Sources**: [Quittner & Souplet 2007](https://doi.org/10.1007/978-3-7643-8442-5), *Superlinear Parabolic Problems*; [Weissler 1981](https://doi.org/10.1007/bf02761845), *Existence and non-existence of global solutions for a semilinear heat equation*; [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*


### Li–Yau Differential and Path-Integrated Parabolic Harnack Inequalities

`PaperLib.Analysis.PDE.ParabolicCauchyRegularity.LiYauHarnack` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/ParabolicCauchyRegularity/LiYauHarnack.lean) · 19 public theorems · 1 definitions · 627 lines

On any real inner product space `E`, if a strictly positive `C¹` space-time profile `u : ℝ → E → ℝ` on `(0, T] × E` satisfies the Li–Yau differential Harnack inequality `‖Dₓu(t, x)‖² - u(t, x) ∂ₜu(t, x) ≤ (ν / (2 t)) u(t, x)²` (equivalently `‖Dₓ(log u)(t, x)‖² - ∂ₜ(log u)(t, x) ≤ ν / (2 t)`), integrating `s ↦ log u(s, γ(s))` along the affine space-time segment between `(t₁, x₁)` and `(t₂, x₂)` yields the sharp parabolic Harnack inequality `u(t₁, x₁) ≤ u(t₂, x₂) * (t₂ / t₁) ^ (ν / 2) * exp (‖x₂ - x₁‖² / (4 * (t₂ - t₁)))`. On `EuclideanSpace ℝ ι`, `TauCeti.heatKernel` achieves exact equality with dimension parameter `ν = Fintype.card ι`. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.Analysis.PDE.SatisfiesLiYauHarnackOn`: the `C¹`-guarded Li–Yau differential Harnack predicate on `(0, T] × E`.

**Main results**

- `PaperLib.Analysis.PDE.satisfiesLiYauHarnackOn_iff`, `PaperLib.Analysis.PDE.satisfiesLiYauHarnackOn_iff_log`: polynomial and logarithmic `iff` characterizations of `SatisfiesLiYauHarnackOn`.
- `PaperLib.Analysis.PDE.SatisfiesLiYauHarnackOn.tensor_mul`: `WithLp 2` tensor-product additivity (`ν₁ + ν₂`).
- `PaperLib.Analysis.PDE.norm_fderiv_heatKernel_sq_sub_mul_deriv`, `PaperLib.Analysis.PDE.satisfiesLiYauHarnackOn_heatKernel`: exact Li–Yau saturation on the Euclidean heat kernel with dimension parameter `Fintype.card ι`.
- `PaperLib.Analysis.PDE.le_mul_rpow_div_mul_exp_of_satisfiesLiYauHarnackOn`, `PaperLib.Analysis.PDE.le_mul_rpow_div_of_satisfiesLiYauHarnackOn`: path-integrated Li–Yau parabolic Harnack inequality on `(0, T] × E`.

**Literature-linked results**

- *theorem, close match* — Logarithmic reformulation, scaling, tensorization, exact verification for the Euclidean heat kernel, counterexamples, and the path-integrated parabolic Harnack inequality. (19 declarations; Li & Yau 1986)

**Sources**: [Li & Yau 1986](https://doi.org/10.1007/bf02399203), *On the parabolic kernel of the Schrödinger operator*; [Grigor’yan 2012](https://doi.org/10.1090/amsip/047), *Heat Kernel and Analysis on Manifolds*


### Instantaneous Parabolic Hölder Smoothing of the Heat Semigroup

`PaperLib.Analysis.PDE.ParabolicCauchyRegularity.SemigroupSmoothing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PDE/ParabolicCauchyRegularity/SemigroupSmoothing.lean) · 19 public theorems · 8 definitions · 586 lines

On a finite-dimensional real inner product space `E` equipped with Lebesgue measure and a real Banach space `F`, convolution with the Euclidean heat kernel regularizes rough initial data on any positive closed time slab `E × [a, b]` (`0 < a < b`) into the global order-two parabolic Hölder space `ParabolicC2HolderSpace α E F hab` (`C_b^{2+α, 1+α/2}(E × [a, b]; F)`) for every `α ≤ 1`.

**Main declarations**

- `PDE.heatCauchyPotentialBCFC2HolderL`: positive-time spatial smoothing operator `(E →ᵇ F) →L[ℝ] CkHolderSpace 2 α E F`.
- `PDE.heatCauchyPotentialBCFL`: positive-slab parabolic smoothing operator `(E →ᵇ F) →L[ℝ] ParabolicC2HolderSpace α E F hab`, together with `PDE.timeDerivL_heatCauchyPotentialBCFL_eq_laplacian` and `PDE.euclideanParabolicOperatorL_heatCauchyPotentialBCFL`.
- `PDE.heatKernelConvolutionLpBCFL`: positive-time ultracontractive heat convolution operator `Lp F p volume →L[ℝ] (E →ᵇ F)` for `1 ≤ p < ∞`.
- `PDE.heatSemigroupParabolicHolderL`: positive-slab `Lᵖ` parabolic smoothing operator `Lp F p volume →L[ℝ] ParabolicC2HolderSpace α E F hab`, together with `PDE.timeDerivL_heatSemigroupParabolicHolderL_eq_laplacian`, `PDE.euclideanParabolicOperatorL_heatSemigroupParabolicHolderL`, and `PDE.heatSemigroup_ae_eq_heatSemigroupParabolicHolderL`.
- `PDE.exists_heatCauchyPotentialBCFL_and_heatSemigroupParabolicHolderL_ne_zero`: non-vacuity witness on nontrivial spaces `E` and `F`.

**Literature-linked results**

- *theorem, close match* — Instantaneous regularization of bounded and L^p initial data under Euclidean heat-kernel convolution into order-two parabolic Holder classical heat solutions. (19 declarations; Krylov 1996; Lunardi 1995)

**Sources**: [Krylov 1996](https://doi.org/10.1090/gsm/012), *Lectures on Elliptic and Parabolic Equations in Hölder Spaces*; [Lunardi 1995](https://doi.org/10.1007/978-3-0348-0557-5), *Analytic Semigroups and Optimal Regularity in Parabolic Problems*; [Davies 1989](https://doi.org/10.1017/cbo9780511566158), *Heat Kernels and Spectral Theory*


