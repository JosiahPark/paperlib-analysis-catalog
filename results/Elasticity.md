# Elasticity

Area `PaperLib.Analysis.Elasticity` of DeepMind's PaperLib: 30 modules, 1,833 public theorems, 292 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BettiReciprocity` | 26 | Isotropic Hooke Tensor Bridge, Clapeyron's Theorem, and Betti's Reciprocity |
| `BiotPoroelasticity` | 90 | Linear Biot Poroelasticity, Continuum Weak Identities, and Monolithic Time Stepping |
| `ComplianceTrace` | 10 | Fourth-Order Hooke Compliance-Trace Bounds and Drained Bulk Modulus |
| `CompressibleNeoHookean` | 29 | Three-Dimensional Compressible Neo-Hookean Hyperelasticity |
| `Eigenstrain` | 72 | Linear Anelasticity: Eigenstrain Equilibrium, Spectral Positivity, and Metric KKT Solvers |
| `EigenstrainTomography/Basic` | 82 | Eigenstrain Equilibrium, Maxwell Stress Potentials, and Three-Component Uniqueness |
| `EigenstrainTomography/PoorlyFields` | 33 | Killing, Conformal Killing, and Poorly Vector Fields |
| `FiniteKinematics` | 53 | Finite-Strain Kinematics and Dimension-Generic Matrix Calculus |
| `FrictionalContact` | 55 | Frictional Contact Complementarity and Barton–Bandis Fracture Elasticity |
| `GreenSymbol` | 57 | Fourier-Space Isotropic Elastostatic Green Tensor Symbol and Walpole Decomposition |
| `HashinShtrikman` | 103 | Isotropic Engineering Moduli, Plane-Stress Reduction, and Hashin–Shtrikman / Mori–Tanaka Bounds |
| `HyperelasticPotential` | 12 | Hyperelastic Potentials, Convex-Segment Monotonicity, and Jacobian Matrices |
| `IncompressibleKinematics` | 77 | Incompressible Kinematics, Jacobi Determinant Variation, and Nanson Surface Calculus |
| `IsotropicMonotonicity` | 12 | Isotropic Tensor Monotonicity: Domains, Weak and Strict Equivalence |
| `IsotropicStrongMonotonicity` | 3 | Isotropic Tensor Strong Monotonicity and Hyperelastic Potential Bridges |
| `IsotropicTensor` | 75 | Isotropic Tensor Functions, Spectral Invertibility, and Hilbert Monotonicity |
| `J2Plasticity` | 47 | Associative $J_2$ (von Mises) Plasticity and Exact Radial Return Mapping |
| `KirchhoffPlate` | 76 | Poisson-Kirchhoff Plate Constitutive Tensors, Rayleigh Bounds, and Square-Root Factorization |
| `NitscheContact` | 76 | Nitsche Unilateral Contact Formulation, Traction Splitting, and von Mises Stress |
| `Orthotropic` | 105 | Orthotropic Linear Elasticity, Voigt Isomorphism, and Sylvester Positive Definiteness |
| `PlanarPolar` | 50 | Planar Verchery Polar Representation for Second- and Fourth-Order Elasticity Tensors |
| `PlaneStress` | 81 | Two-Dimensional Voigt Isomorphism and Orthotropic Plane-Stress Elasticity |
| `PlaneStressHooke` | 67 | Curvilinear Plane-Stress Hooke Tensors, Static Condensation, and Congruence |
| `PlaneVoigt` | 121 | Two-Dimensional Voigt Elasticity, Frame Rotations, and Plane-Stress Isotropy |
| `Poromechanics` | 56 | Continuum Poromechanics: Tensor Divergence, Anisotropic Biot–Skempton Theory, and Return Mapping |
| `RigidMotion` | 20 | General Stress Divergence Integration by Parts and Infinitesimal Rigid Motion Rigidity |
| `TensorCompliance` | 82 | Fourth-Order Elasticity Tensor Inversion, Coercivity, and Ellipticity |
| `TensorInvariants` | 60 | Symmetric Tensor Invariants, Acoustic Tensors, and Isotropic Frame Invariance |
| `TensorShermanMorrison` | 35 | Fourth-Order Tensor Sherman–Morrison Inversion |
| `WalpoleProjector` | 168 | Walpole Projectors and Isotropic Fourth-Order Tensor Algebra |

### Isotropic Hooke Tensor Bridge, Clapeyron's Theorem, and Betti's Reciprocity

`PaperLib.Analysis.Elasticity.BettiReciprocity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Elasticity/BettiReciprocity.lean) · 26 public theorems · 2 definitions · 777 lines

Reusable mathematical theory bridging the fourth-order Walpole isotropic tensor algebra (`Elasticity.isotropicTensor`) to isotropic linear Hooke elasticity (`Elasticity.hookeStress`), and establishing the Principle of Virtual Work, Clapeyron's theorem, and Betti's reciprocal theorem on bounded sets of locally finite perimeter via the De Giorgi–Gauss–Green divergence calculus.

**Main declarations**

- `Elasticity.hookeIsoTensor`, `Elasticity.hookeIsoTensor_def`, `Elasticity.hookeIsoTensor_apply`, `Elasticity.hasMinorSymm_hookeIsoTensor`, `Elasticity.hasMajorSymm_hookeIsoTensor`, `Elasticity.isHookeTensor_hookeIsoTensor`, `Elasticity.isIsotropicTensor_hookeIsoTensor`, `Elasticity.applyMatrix_hookeIsoTensor`, `Elasticity.applyMatrix_hookeIsoTensor_of_isSymm`, `Elasticity.hookeStoredEnergy_hookeIsoTensor_of_isSymm`.
- `Elasticity.tensorStressField`, `Elasticity.tensorStressField_def`, `Elasticity.tensorStressField_apply`, `Elasticity.tensorStressField_hookeIsoTensor`, `Elasticity.isSymm_tensorStressField_of_hasMinorSymm`, `Elasticity.contDiffOn_tensorStressField`, `Elasticity.integral_inner_stress_symmGrad_eq_virtual_work`, `Elasticity.integral_inner_stress_symmGrad_eq_boundary_traction`, `Elasticity.integral_inner_tensorStressField_symmGrad_eq_virtual_work`, `Elasticity.integral_inner_tensorStressField_symmGrad_eq_boundary_work`.
- `Elasticity.integral_hookeStoredEnergy_eq_half_boundary_work`, `Elasticity.potentialEnergy_eq_neg_half_traction_work`.
- `Elasticity.inner_tensorStressField_symmGrad_comm`, `Elasticity.betti_reciprocity_volume`, `Elasticity.betti_reciprocity_of_divMatrix_add_eq_zero`, `Elasticity.betti_reciprocity_boundary`.
- `Elasticity.clapeyron_and_betti_witness_ball_fin_two`, `Elasticity.betti_reciprocity_counterexample_nonMajorSymm_fin_two`.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for isotropic Hooke tensor bridge, Clapeyron energy identity, and Betti reciprocity. (26 declarations; Walpole 1984; Friedrichs 1947)

**Sources**: [Walpole 1984](https://doi.org/10.1098/rspa.1984.0008), *Fourth-rank tensors of the thirty-two crystal classes: multiplication tables*; [Friedrichs 1947](https://doi.org/10.2307/1969180), *On the Boundary-Value Problems of the Theory of Elasticity and Korn's Inequality*; [Muskhelishvili 1977](https://doi.org/10.1007/978-94-017-3034-1), *Some Basic Problems of the Mathematical Theory of Elasticity*; [Knops & Payne 1971](https://doi.org/10.1007/978-3-642-65101-4), *Uniqueness Theorems in Linear Elasticity*


### Linear Biot Poroelasticity, Continuum Weak Identities, and Monolithic Time Stepping

`PaperLib.Analysis.Elasticity.BiotPoroelasticity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Elasticity/BiotPoroelasticity.lean) · 90 public theorems · 14 definitions · 1,356 lines

Mathematical theory for linear Biot poroelasticity on finite-dimensional Euclidean domains and abstract real Hilbert spaces:

1. **Isotropic linear elasticity and Biot constitutive laws**: Lamé shear modulus `shearModulus`, Lamé first parameter `lameFirstParam`, Skempton storativity `skemptonStorativity`, hydraulic mobility `hydraulicMobility`, linear Hooke stress `hookeStress`, Biot effective total stress `biotStress`, symmetry, linearity, trace, engineering-constant representation, and Frobenius strain-energy identity.
2. **Continuum Biot poroelastic differential operators and weak integration by parts**: `hookeStressField`, `biotStressField`, and `darcyVelocity` on `EuclideanSpace ℝ (Fin d)` built on `PaperLib.Analysis.PDE` operators, pointwise divergence/Darcy-Laplacian identities, and De Giorgi–Gauss–Green weak identities on bounded sets of locally finite perimeter (pressure–divergence skew duality, symmetric stress–strain integration by parts, and Darcy diffusion Green identity).
3. **Monolithic coupled Biot variational formulation, time stepping, and Rodrigo stabilization**: first- and second-order backward difference quotients `backwardDiff1` and `backwardDiff2`, the antisymmetric coupled block monolithic form `biotMonolithicBilin` built via `ContinuousLinearMap.coupledBlockForm`, the Biot energy quadratic functional `biotEnergyNormSq`, exact diagonal cancellation, energy lower bounds, coercivity, Lax–Milgram unique solvability and stability estimates, split-row backward-Euler variational equivalence, and Rodrigo pressure-Laplacian stabilization `biotStabilizedMonolithicBilin` with coercivity at vanishing storativity/permeability and quantitative perturbation error bounds.
4. **Nontrivial `[Nontrivial]` witnesses**: concrete `EuclideanSpace ℝ (Fin 2)` and `EuclideanSpace ℝ (Fin 3)` pure-shear stress computations, coercive Biot monolithic form solvability, and unstabilized degeneracy versus Rodrigo stabilization coercivity.

**Main declarations**

- `Elasticity.shearModulus`, `Elasticity.lameFirstParam`, `Elasticity.skemptonStorativity`, `Elasticity.hydraulicMobility`, `Elasticity.shearModulus_pos`, `Elasticity.lameFirstParam_pos`, `Elasticity.lameFirstParam_nonneg`, `Elasticity.skemptonStorativity_pos`, `Elasticity.hydraulicMobility_pos`, `Elasticity.two_mul_shearModulus_eq`.
- `Elasticity.hookeStress`, `Elasticity.biotStress`, `Elasticity.hookeStress_engineering`, `Elasticity.isSymm_hookeStress`, `Elasticity.isSymm_biotStress`, `Elasticity.frobenius_inner_hookeStress_self`, `Elasticity.frobenius_inner_biotStress_self`.
- `Elasticity.hookeStressField`, `Elasticity.biotStressField`, `Elasticity.darcyVelocity`, `Elasticity.divMatrix_biotStressField`, `Elasticity.spatialDiv_darcyVelocity`, `Elasticity.darcyVelocity_add_const`, `Elasticity.darcyVelocity_smul`.
- `Elasticity.integral_inner_spatialGrad_add_mul_spatialDiv`, `Elasticity.integral_inner_spatialGrad_eq_neg_integral_mul_spatialDiv`, `Elasticity.neg_integral_inner_divMatrix_eq_integral_inner_symmGrad`, `Elasticity.neg_integral_inner_divMatrix_eq_integral_inner_symmGrad_of_zero_bdy`, `Elasticity.integral_mul_spatialDiv_darcyVelocity_eq_zero_bdy`.
- `Elasticity.backwardDiff1`, `Elasticity.backwardDiff2`, `Elasticity.biotMonolithicBilin`, `Elasticity.biotEnergyNormSq`, `Elasticity.biotMonolithicBilin_self`, `Elasticity.biotEnergyNormSq_le_biotMonolithicBilin_self`, `Elasticity.isCoercive_biotMonolithicBilin`, `Elasticity.existsUnique_biotMonolithicBilin`, `Elasticity.norm_solution_biotMonolithicBilin_le`, `Elasticity.forall_biotMonolithicBilin_eq_iff`, `Elasticity.forall_biotMonolithicBilin_backwardEuler_iff`.
- `Elasticity.biotStabilizedMonolithicBilin`, `Elasticity.isCoercive_biotStabilizedMonolithicBilin`, `Elasticity.isCoercive_biotStabilizedMonolithicBilin_of_degenerate`, `Elasticity.existsUnique_biotStabilizedMonolithicBilin`, `Elasticity.norm_sub_biotStabilizedMonolithicBilin_le`.
- `Elasticity.hookeStress_pureShear_fin_two`, `Elasticity.hookeStress_pureShear_fin_three`, `Elasticity.biotMonolithicWitness_fin_two_solvable`, `Elasticity.biotStabilizedWitness_fin_two_coercive_vs_degenerate`, `Elasticity.biotStabilizedWitness_fin_three_coercive_vs_degenerate`.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for linear Biot poroelasticity, weak continuum identities, and monolithic time stepping. (90 declarations; Badia, Quaini & Quarteroni 2009; Sherwood 1993; Altay & Dökmeci 1998)

**Sources**: [Badia, Quaini & Quarteroni 2009](https://doi.org/10.1016/j.jcp.2009.07.019), *Coupling Biot and Navier–Stokes equations for modelling fluid–poroelastic media interaction*; [Sherwood 1993](https://doi.org/10.1098/rspa.1993.0021), *Biot poroelasticity of a chemically active shale*; [Altay & Dökmeci 1998](https://doi.org/10.1007/pl00001489), *A uniqueness theorem in Biot's poroelasticity theory*; [Temam & Miranville 2005](https://doi.org/10.1017/cbo9780511755422), *Mathematical Modeling in Continuum Mechanics*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*


### Fourth-Order Hooke Compliance-Trace Bounds and Drained Bulk Modulus

`PaperLib.Analysis.Elasticity.ComplianceTrace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Elasticity/ComplianceTrace.lean) · 10 public theorems · 1 definitions · 226 lines

For a major-symmetric, positive-semidefinite fourth-order elasticity tensor `C` on symmetric matrices over a finite index type `ι` together with a symmetric matrix `X` satisfying `applyMatrix C X = 1` (representing $\mathbb{C}^{-1} : I$), this module proves `0 ≤ X.trace` and the compliance-trace inequality `E.trace ^ 2 ≤ X.trace * ⟪applyMatrix C E, E⟫_ℝ` for every symmetric strain matrix `E`. It also defines the drained isotropic bulk modulus `drainedBulkModulus d lam μs = lam + 2 * μs / d` and specializes the bound to `hookeStress lam μs`, including negative Lamé first parameters `lam` satisfying `0 < lam + 2 * μs / d`.

**Main declarations**

- `Elasticity.trace_nonneg_of_applyMatrix_eq_one`, `Elasticity.trace_sq_le_trace_inv_mul_inner_applyMatrix`.
- `Elasticity.drainedBulkModulus`, `Elasticity.drainedBulkModulus_def`, `Elasticity.drainedBulkModulus_pos`, `Elasticity.drainedBulkModulus_pos_of_nonneg_of_pos`.
- `Elasticity.hookeStress_inv_one`, `Elasticity.trace_inv_one_eq_inv_drainedBulkModulus`, `Elasticity.frobenius_inner_hookeStress_self_eq_drainedBulkModulus`, `Elasticity.frobenius_inner_hookeStress_self_nonneg_of_drainedBulkModulus`, `Elasticity.trace_sq_le_inv_drainedBulkModulus_mul_hookeStress`.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for fourth-order Hooke compliance-trace bounds and drained bulk modulus estimates. (10 declarations; Walpole 1984; Truesdell 1952)

**Sources**: [Walpole 1984](https://doi.org/10.1098/rspa.1984.0008), *Fourth-rank tensors of the thirty-two crystal classes: multiplication tables*; [Truesdell 1952](https://doi.org/10.1512/iumj.1952.1.51005), *The Mechanical Foundations of Elasticity and Fluid Dynamics*; [Muskhelishvili 1977](https://doi.org/10.1007/978-94-017-3034-1), *Some Basic Problems of the Mathematical Theory of Elasticity*; [Hackbusch 2012](https://doi.org/10.1007/978-3-642-28027-6), *Tensor Spaces and Numerical Tensor Calculus*


### Three-Dimensional Compressible Neo-Hookean Hyperelasticity

`PaperLib.Analysis.Elasticity.CompressibleNeoHookean` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Elasticity/CompressibleNeoHookean.lean) · 29 public theorems · 3 definitions · 1,086 lines

Three-dimensional isotropic compressible neo-Hookean hyperelasticity on `Matrix (Fin 3) (Fin 3) ℝ` equipped with the Frobenius inner product (`Matrix.Norms.Frobenius`), building on `PaperLib.Analysis.Elasticity.IncompressibleKinematics`:

1. **Stored energy density (`Elasticity.compressibleNeoHookeanEnergy`)**: $W(F) = \frac{\mu}{2}\bigl((\det F)^{-2/3}\,\mathrm{tr}(F^{\mathsf{T}} F) - 3\bigr) + \frac{\chi}{2}(\det F - 1)^2$ with reference stress-free normalization $W(I) = 0$, parameter scaling and additivity, reduction to isochoric neo-Hookean energy on volume-preserving deformations, and proper orthogonal frame indifference $W(Q F) = W(F)$ for $Q \in \mathrm{SO}(3)$.
2. **Trace-determinant Hadamard–AM-GM inequality and energy nonnegativity**: the 3D Hadamard inequality $(\det F)^2 \le \prod_{i=0}^2 \|r_i\|_2^2$ via the scalar triple product $r_0 \cdot (r_1 \times r_2)$ and Lagrange's cross-product identity, 3-term AM-GM $(\det F)^2 \le \bigl(\frac{1}{3}\mathrm{tr}(F^{\mathsf{T}} F)\bigr)^3$, the fractional trace bound $3(\det F)^{2/3} \le \mathrm{tr}(F^{\mathsf{T}} F)$ for $\det F > 0$, unconditional stored-energy nonnegativity $W(F) \ge 0$ for $\mu, \chi \ge 0$ and $\det F > 0$, and exact characterization of zero-energy states $W(F) = 0 \iff F^{\mathsf{T}} F = I \wedge \det F = 1$ for $\mu, \chi > 0$ and $\det F > 0$.
3. **First Piola–Kirchhoff stress tensor (`Elasticity.compressibleNeoHookeanPK1`)**: $P(F) = \mu (\det F)^{-2/3} F - \frac{\mu}{3}(\det F)^{-2/3}\mathrm{tr}(F^{\mathsf{T}} F) F^{-\mathsf{T}} + \chi \det F (\det F - 1) F^{-\mathsf{T}}$ with $P(I) = 0$, left $\mathrm{SO}(3)$ equivariance $P(Q F) = Q P(F)$, and uniqueness of stress-free configurations up to $\mathrm{SO}(3)$.
4. **First variation and Fréchet derivative**: directional derivative of $s \mapsto \mathrm{tr}((F + s H)^{\mathsf{T}}(F + s H))$ at $s = 0$, adjugate-trace Frobenius pairing $\mathrm{tr}(\mathrm{adj}(F) H) = \det F \, \langle F^{-\mathsf{T}}, H \rangle_{\mathrm{F}}$, directional derivative `Elasticity.hasDerivAt_compressibleNeoHookeanEnergy`, and full Fréchet derivative `Elasticity.hasFDerivAt_compressibleNeoHookeanEnergy` via `InnerProductSpace.toDual`.
5. **Non-vacuity and sharpness witnesses**: non-identity uniaxial stretch $\mathrm{diag}(2, 1, 1)$ with positive energy, nonzero stress, and Fréchet differentiability; volume-preserving shear evaluation; orthogonal reflection $\mathrm{diag}(-1, 1, 1) \in \mathrm{O}(3) \setminus \mathrm{SO}(3)$ showing failure of nonnegativity without $\det F > 0$ and failure of invariance under improper rotations; and singular deformation $\mathrm{diag}(0, 1, 1)$ showing failure of differentiability at $\det F = 0$.

**Main declarations**

- `Elasticity.compressibleNeoHookeanEnergy`, `Elasticity.compressibleNeoHookeanEnergy_def`, `Elasticity.compressibleNeoHookeanEnergy_one`, `Elasticity.compressibleNeoHookeanEnergy_smul_params`, `Elasticity.compressibleNeoHookeanEnergy_add_params`, `Elasticity.compressibleNeoHookeanEnergy_of_isVolumePreserving`, `Elasticity.compressibleNeoHookeanEnergy_orthogonal_invariant`, `Elasticity.compressibleNeoHookeanEnergy_specialOrthogonalGroup_invariant`.
- `Elasticity.sq_det_le_cube_trace_transpose_mul_div_three`, `Elasticity.three_mul_det_rpow_two_thirds_le_trace_transpose_mul`, `Elasticity.compressibleNeoHookeanEnergy_nonneg`, `Elasticity.compressibleNeoHookeanEnergy_eq_zero_of_isOrthogonal`, `Elasticity.compressibleNeoHookeanEnergy_eq_zero_iff_of_pos`.
- `Elasticity.compressibleNeoHookeanPK1`, `Elasticity.compressibleNeoHookeanPK1_def`, `Elasticity.compressibleNeoHookeanPK1_one`, `Elasticity.compressibleNeoHookeanPK1_smul_params`, `Elasticity.compressibleNeoHookeanPK1_orthogonal_equivariant`, `Elasticity.compressibleNeoHookeanPK1_specialOrthogonalGroup_equivariant`, `Elasticity.frobenius_inner_compressibleNeoHookeanPK1_self`, `Elasticity.compressibleNeoHookeanPK1_eq_zero_iff_of_pos`.
- `Elasticity.hasDerivAt_trace_transpose_mul_self`, `Elasticity.trace_adjugate_mul_eq_det_frobenius_inner`, `Elasticity.hasDerivAt_compressibleNeoHookeanEnergy`, `Elasticity.hasFDerivAt_compressibleNeoHookeanEnergy`.
- Witnesses: `Elasticity.diagonal_two_one_one_energy_pos`, `Elasticity.diagonal_two_one_one_pk1_ne_zero`, `Elasticity.diagonal_two_one_one_hasFDerivAt`, `Elasticity.shearDeformation_compressibleNeoHookeanEnergy`, `Elasticity.reflection_orthogonal_witness`, `Elasticity.singular_diagonal_not_differentiableAt`.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for three-dimensional compressible neo-Hookean hyperelasticity and Piola-Kirchhoff stress. (29 declarations; Truesdell 1952; Fuchs & Seregin 2000)

**Sources**: [Truesdell 1952](https://doi.org/10.1512/iumj.1952.1.51005), *The Mechanical Foundations of Elasticity and Fluid Dynamics*; [Fuchs & Seregin 2000](https://doi.org/10.1007/bfb0103751), *Variational Methods for Problems from Plasticity Theory and for Generalized Newtonian Fluids*; [Temam & Miranville 2005](https://doi.org/10.1017/cbo9780511755422), *Mathematical Modeling in Continuum Mechanics*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*


### Linear Anelasticity: Eigenstrain Equilibrium, Spectral Positivity, and Metric KKT Solvers

`PaperLib.Analysis.Elasticity.Eigenstrain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Elasticity/Eigenstrain.lean) · 72 public theorems · 20 definitions · 1,429 lines

Reusable continuum-mechanics, spectral-cone, and metric-weighted optimization theory built on `PaperLib.Analysis.Elasticity.WalpoleProjector`, `PaperLib.Analysis.Elasticity.PlaneVoigt`, and `PaperLib.Analysis.PDE.Biharmonic`:

1. **Eigenstrain constitutive algebra, variational equilibrium, and Betti reciprocity**: stress `Elasticity.eigenstrainStress`, stored elastic energy `Elasticity.eigenstrainEnergy`, directional variation and lower bounds under symmetric positive-semidefiniteness of the fourth-order elasticity tensor, continuum weak equilibrium `Elasticity.HasEigenstrainEquilibrium`, equivalence with potential-energy minimization (`Elasticity.hasEigenstrainEquilibrium_iff_isMinOn`), Betti's reciprocal identity for eigenstrains (`Elasticity.betti_reciprocal_eigenstrain`), and load-free residual stress `Elasticity.residualStressField`.
2. **Two-dimensional symmetric minimum eigenvalue and engineering-strain PSD cone**: closed-form minimum eigenvalue `Elasticity.symmMinEigenvalue2` and its 2D Voigt strain counterpart `Elasticity.voigtStrainMinEigenvalue2`, exact spectral equivalence with `Matrix.PosSemidef` and `Matrix.PosDef`, superadditivity, continuity, concavity, convexity and closedness of the positive-semidefinite strain cone, and polar radial/hoop projections (`Elasticity.radialStressComponent`, `Elasticity.hoopStressComponent`).
3. **Diagonal metric-weighted null-space projectors and KKT closed-form solvers**: diagonal positive-definite metric matrices `Elasticity.diagPosMatrix`, explicit inverse and square root, metric-weighted orthogonal null-space projector `Elasticity.metricKerProjector`, right/left inverse operators `Elasticity.metricRightInv` and `Elasticity.metricLeftInv`, positive semidefiniteness of the projected inverse metric `Elasticity.metricProjectedInv`, unique closed-form KKT solutions for linearly constrained metric-regularized problems, and the cone-interiority threshold for perturbed positive-semidefinite increments.

**Main declarations**

- `Elasticity.eigenstrainStress`, `Elasticity.eigenstrainEnergy`, `Elasticity.eigenstrainEnergy_add`, `Elasticity.eigenstrainEnergy_add_ge`, `Elasticity.HasEigenstrainEquilibrium`, `Elasticity.hasEigenstrainEquilibrium_iff_isMinOn`, `Elasticity.betti_reciprocal_eigenstrain`, `Elasticity.residualStressField`, `Elasticity.integral_inner_residualStressField_eq_zero`, `Elasticity.hasEigenstrainEquilibrium_compatible`.
- `Elasticity.symmMinEigenvalue2`, `Elasticity.voigtStrainMinEigenvalue2`, `Elasticity.voigtStrainMinEigenvalue2_eq_symmMinEigenvalue2`, `Elasticity.symmMinEigenvalue2_nonneg_iff_posSemidef`, `Elasticity.voigtStrainMinEigenvalue2_nonneg_iff_posSemidef`, `Elasticity.symmMinEigenvalue2_pos_iff_posDef`, `Elasticity.symmMinEigenvalue2_add_ge`, `Elasticity.continuous_voigtStrainMinEigenvalue2`, `Elasticity.concaveOn_voigtStrainMinEigenvalue2`, `Elasticity.convex_posSemidef_ofVoigtStrain2`, `Elasticity.isClosed_posSemidef_ofVoigtStrain2`, `Elasticity.radialStressComponent`, `Elasticity.hoopStressComponent`, `Elasticity.radialStressComponent_add_hoopStressComponent`.
- `Elasticity.diagPosMatrix`, `Elasticity.posDef_diagPosMatrix_iff`, `Elasticity.diagPosMatrixInvSqrt_mul_self`, `Elasticity.metricKerProjector`, `Elasticity.metricRightInv`, `Elasticity.metricLeftInv`, `Elasticity.metricProjectedInv`, `Elasticity.isSymm_metricKerProjector`, `Elasticity.metricKerProjector_mul_self`, `Elasticity.posSemidef_metricProjectedInv`, `Elasticity.metricWeightedKktSol`, `Elasticity.metricWeightedKktMul`, `Elasticity.isMetricWeightedKkt_sol_mul`, `Elasticity.metricWeightedKkt_iff`, `Elasticity.existsUnique_metricWeightedKkt`, `Elasticity.voigtStrainMinEigenvalue2_sub_smul_nonneg_of_pos`.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for linear anelastic eigenstrain equilibrium, spectral positivity, and KKT optimality. (72 declarations; Kinoshita & Mura 1984; Walpole 1977; Lee, Zou & Pan 2015)

**Sources**: [Kinoshita & Mura 1984](https://doi.org/10.1137/0144035), *Eigenstrain Problems in a Finite Elastic Body*; [Walpole 1977](https://doi.org/10.1017/s0305004100053366), *The determination of the elastic field of an ellipsoidal inclusion in an anisotropic medium*; [Lee, Zou & Pan 2015](https://doi.org/10.1098/rspa.2014.0827), *Eshelby's problem of polygonal inclusions with polynomial eigenstrains in an anisotropic magneto-electro-elastic full plane*; [Fuchs & Seregin 2000](https://doi.org/10.1007/bfb0103751), *Variational Methods for Problems from Plasticity Theory and for Generalized Newtonian Fluids*; [Muskhelishvili 1977](https://doi.org/10.1007/978-94-017-3034-1), *Some Basic Problems of the Mathematical Theory of Elasticity*


### Eigenstrain Equilibrium, Maxwell Stress Potentials, and Three-Component Uniqueness

`PaperLib.Analysis.Elasticity.EigenstrainTomography.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Elasticity/EigenstrainTomography/Basic.lean) · 82 public theorems · 12 definitions · 1,126 lines

Flags: states conjecture(s)

Reusable continuum-elasticity and inverse-tomography infrastructure built on `PaperLib.Analysis.Elasticity.BiotPoroelasticity`, `PaperLib.Analysis.Elasticity.WalpoleProjector`, and `PaperLib.Analysis.LipschitzMaxwellRegularity.DomainGeometry.BoundaryChart`:

1. **Isotropic 3D Hooke compliance and forward eigenstrain stress**: `Elasticity.hookeCompliance`, `Elasticity.hookeComplianceField`, and `Elasticity.eigenstrainStressField`, including symmetry, trace, engineering component formulas, compliance–stiffness inversion, diagonal/off-diagonal vanishing equivalences, and gauge invariance under `(X + u, ε* + symmGrad u)`.
2. **Equilibrium, traction-free boundaries, and Maxwell stress potentials**: `Elasticity.IsEquilibriumStressOn`, `Elasticity.IsZeroTractionOn`, `Elasticity.IsResidualStressOn`, and `Elasticity.maxwellStress`, with unconditional symmetry, `C^m` regularity (`m + 2 ≤ n`), divergence-free equilibrium for `C³` potentials, frontier-neighborhood vanishing, and traction-free residual stress fields.
3. **Canonical three-component strain uniqueness conjecture and witnesses**: `Elasticity.SymmIndex3`, `Elasticity.shearSymmIndices`, `Elasticity.diagSymmIndices`, `Elasticity.IsotropicEigenstrainThreeComponentUniquenessConjecture` on bounded Lipschitz domains in $\mathbb{R}^3$ with De Giorgi outer normals on the reduced boundary, `Elasticity.isotropicEigenstrainThreeComponentUniquenessConjecture_iff_zero`, and the non-vacuity witnesses `Elasticity.maxwellStress_polynomial_witness` and `Elasticity.exists_residualStress_and_conjecture_hypotheses_ball_fin3`.

**Public declarations** (extracted from source; the module docstring lists none)

`hookeCompliance`, `hookeCompliance_def`, `hookeCompliance_apply`, `hookeCompliance_zero`, `hookeCompliance_add`, `hookeCompliance_sub`, `hookeCompliance_smul`, `hookeCompliance_transpose`, `isSymm_hookeCompliance`, `trace_hookeCompliance`, `hookeCompliance_diag`, `hookeCompliance_offdiag`, `hookeStress_engineering_diag`, `hookeStress_engineering_diag_of_ne`, `hookeStress_engineering_offdiag`, `hookeCompliance_hookeStress`, `hookeStress_hookeCompliance`, `hookeCompliance_eq_zero_iff`, `hookeCompliance_diag_eq_zero_iff`, `hookeStress_diag_eq_zero_iff`, `hookeCompliance_diag_eq_zero_iff_hookeStress_diag_eq_zero`, `hookeCompliance_offdiag_eq_zero_iff_hookeStress_offdiag_eq_zero`, `hookeComplianceField`, `hookeComplianceField_def`, `hookeComplianceField_apply`, `isSymm_hookeComplianceField`, `contDiffOn_hookeComplianceField`, `eigenstrainStressField`, `eigenstrainStressField_def`, `eigenstrainStressField_apply`, `isSymm_eigenstrainStressField`, `eigenstrainStressField_zero_eigenstrain`, `eigenstrainStressField_add_symmGrad`, `IsEquilibriumStressOn`, `isEquilibriumStressOn_def`, `isEquilibriumStressOn_iff`, `isEquilibriumStressOn_zero`, `IsEquilibriumStressOn.mono`, `IsEquilibriumStressOn.add`, `IsEquilibriumStressOn.sub` …

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for eigenstrain equilibrium, Maxwell stress potentials, and three-component tomography setup. (82 declarations; Lionheart & Withers 2015; Kinoshita & Mura 1984)
- *conjecture, close match* — Open three-component isotropic eigenstrain tomography uniqueness conjecture asserting that equality of any three symmetric strain components determines the full symmetric strain field on bounded Lipschitz domains under equilibrium and zero-traction boundary conditions. (1 declaration; Lionheart & Withers 2015)

**Sources**: [Lionheart & Withers 2015](https://doi.org/10.1088/0266-5611/31/4/045005), *Diffraction tomography of strain*; [Kinoshita & Mura 1984](https://doi.org/10.1137/0144035), *Eigenstrain Problems in a Finite Elastic Body*; [Sharafutdinov 1994](https://doi.org/10.1515/9783110900095), *Integral Geometry of Tensor Fields*; [Knops & Payne 1971](https://doi.org/10.1007/978-3-642-65101-4), *Uniqueness Theorems in Linear Elasticity*


### Killing, Conformal Killing, and Poorly Vector Fields

`PaperLib.Analysis.Elasticity.EigenstrainTomography.PoorlyFields` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Elasticity/EigenstrainTomography/PoorlyFields.lean) · 33 public theorems · 4 definitions · 768 lines

Reusable differential-geometric vector-field classes and Lie-bracket commutator theory on finite-dimensional Euclidean spaces, built on `PaperLib.Analysis.Elasticity.BiotPoroelasticity` and `PaperLib.Analysis.Elasticity.WalpoleProjector`:

1. **Vector field classes**: `Elasticity.IsKillingFieldOn` (vanishing symmetric gradient), `Elasticity.IsConformalKillingFieldOn` (vanishing deviatoric symmetric gradient), and `Elasticity.IsPoorlyFieldOn` (vanishing off-diagonal symmetric gradient entries), together with their inclusion hierarchy (`IsKillingFieldOn.isConformalKillingFieldOn`, `IsConformalKillingFieldOn.isPoorlyFieldOn`) and real linear subspace closure of poorly vector fields on open domains.
2. **Lie bracket closure and off-diagonal commutator defect**: `Elasticity.vectorLieBracket`, Lie-algebra closure for $C^2$ Killing fields (`Elasticity.IsKillingFieldOn.lieBracket`) and $C^2$ conformal Killing fields (`Elasticity.IsConformalKillingFieldOn.lieBracket`), the exact off-diagonal commutator defect `Elasticity.symmGrad_vectorLieBracket_offdiag`, and closure for gradient-diagonal poorly fields (`Elasticity.IsPoorlyFieldOn.lieBracket_of_gradMatrix_diag`).
3. **Concrete `Fin 3` witnesses and separations**: `Elasticity.killingRotation3_isKillingFieldOn`, `Elasticity.conformalScaling3_isConformalKillingFieldOn_not_isKillingFieldOn`, `Elasticity.gradientDiagonalPoorly_lieBracket_witness`, and `Elasticity.poorly_lieBracket_not_poorly_witness`.

**Main declarations**

- `Elasticity.IsKillingFieldOn`, `Elasticity.IsConformalKillingFieldOn`, `Elasticity.IsPoorlyFieldOn`, `Elasticity.IsKillingFieldOn.isConformalKillingFieldOn`, `Elasticity.IsConformalKillingFieldOn.isPoorlyFieldOn`, `Elasticity.IsPoorlyFieldOn.zero`, `Elasticity.IsPoorlyFieldOn.add`, `Elasticity.IsPoorlyFieldOn.neg`, `Elasticity.IsPoorlyFieldOn.sub`, `Elasticity.IsPoorlyFieldOn.smul`.
- `Elasticity.vectorLieBracket`, `Elasticity.vectorLieBracket_apply`, `Elasticity.contDiffOn_vectorLieBracket`, `Elasticity.IsKillingFieldOn.lieBracket`, `Elasticity.IsConformalKillingFieldOn.lieBracket`, `Elasticity.symmGrad_vectorLieBracket_offdiag`, `Elasticity.IsPoorlyFieldOn.lieBracket_of_gradMatrix_diag`.
- `Elasticity.killingRotation3_isKillingFieldOn`, `Elasticity.conformalScaling3_isConformalKillingFieldOn_not_isKillingFieldOn`, `Elasticity.gradientDiagonalPoorly_lieBracket_witness`, `Elasticity.poorly_lieBracket_not_poorly_witness`.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for Killing, conformal Killing, and degenerate vector fields in tensor tomography. (33 declarations; Knops & Payne 1971; Toupin 1965)

**Sources**: [Knops & Payne 1971](https://doi.org/10.1007/978-3-642-65101-4), *Uniqueness Theorems in Linear Elasticity*; [Toupin 1965](https://doi.org/10.1007/bf00282253), *Saint-Venant's Principle*; [Sharafutdinov 1994](https://doi.org/10.1515/9783110900095), *Integral Geometry of Tensor Fields*; [Arnold & Khesin 1998](https://doi.org/10.1007/b97593), *Topological Methods in Hydrodynamics*


### Finite-Strain Kinematics and Dimension-Generic Matrix Calculus

`PaperLib.Analysis.Elasticity.FiniteKinematics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Elasticity/FiniteKinematics.lean) · 53 public theorems · 11 definitions · 594 lines

Dimension-generic finite-strain continuum kinematics on `Matrix ι ι ℝ` equipped with `Matrix.Norms.Frobenius` and `Matrix.infinitesimalStrain`:

1. Kirchhoff stress `Elasticity.kirchhoffStress`, Piola deformation `Elasticity.piolaDeformation` (`F⁻¹ * F⁻¹ᵀ`), cofactor relations on `Matrix.cofactor`, first and second Piola–Kirchhoff stresses (`Elasticity.piolaStress`, `Elasticity.secondPiolaKirchhoff`), pushforward relations, and Frobenius congruence pairings.
2. Continuous linear matrix maps and dimension-generic Fréchet and curve derivatives (under `Matrix.Norms.Frobenius` and in norm-independent entrywise form) for `Matrix.det`, `Inv.inv`, `M ↦ M⁻¹ᵀ`, `Elasticity.piolaDeformation`, and `Matrix.greenStVenant`.
3. Concrete `Fin 2` simple-shear non-commutativity witness `Elasticity.simpleShear2` showing `piolaDeformation F ≠ F⁻¹ᵀ * F⁻¹`.

**Main declarations**

- `Elasticity.kirchhoffStress`, `Elasticity.cofactor_mul`, `Elasticity.cofactor_mul_transpose`, `Elasticity.cofactor_eq_det_smul_inv_transpose`, `Elasticity.piolaDeformation`, `Elasticity.posDef_piolaDeformation_of_isUnit`, `Elasticity.rightCauchyGreen_mul_piolaDeformation`, `Elasticity.piolaDeformation_mul_rightCauchyGreen`, `Elasticity.piolaDeformation_mul_of_mem_orthogonalGroup`, `Elasticity.piolaStress`, `Elasticity.piolaStress_eq_mul_cofactor`, `Elasticity.secondPiolaKirchhoff`, `Elasticity.piolaStress_eq_mul_secondPiolaKirchhoff`, `Elasticity.mul_secondPiolaKirchhoff_mul_transpose`, `Elasticity.kirchhoffStress_eq_pushforward`, `Elasticity.frobenius_inner_conj_transpose`, `Elasticity.frobenius_inner_pushforward_infinitesimalStrain`.
- `Elasticity.matrixTransposeCLM`, `Elasticity.matrixTraceCLM`, `Elasticity.matrixMulLeftRightCLM`, `Elasticity.hasFDerivAt_det_frobenius`, `Elasticity.trace_adjugate_mul_eq_frobenius_inner`, `Elasticity.hasFDerivAt_det_frobenius_of_isUnit`, `Elasticity.hasFDerivAt_inv_frobenius`, `Elasticity.hasFDerivAt_inv_transpose_frobenius`, `Elasticity.hasFDerivAt_piolaDeformation`, `Elasticity.hasFDerivAt_greenStVenant`, `Elasticity.hasDerivAt_det_curve`, `Elasticity.hasDerivAt_det_curve_of_entrywise`, `Elasticity.hasDerivAt_det_curve_of_isUnit`, `Elasticity.hasDerivAt_inv_curve`, `Elasticity.hasDerivAt_inv_curve_of_entrywise`, `Elasticity.hasDerivAt_inv_transpose_curve`, `Elasticity.hasDerivAt_inv_transpose_curve_of_entrywise`, `Elasticity.hasDerivAt_greenStVenant_curve`, `Elasticity.hasDerivAt_greenStVenant_curve_of_entrywise`, `Elasticity.hasDerivAt_greenStVenant_curve_of_isUnit`.
- `Elasticity.simpleShear2`, `Elasticity.simpleShear2_piolaDeformation_ne_transpose_inv_mul_inv`.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for finite-strain kinematics, deformation gradients, and dimension-generic matrix calculus. (53 declarations; Truesdell 1952; Walpole 1984)

**Sources**: [Truesdell 1952](https://doi.org/10.1512/iumj.1952.1.51005), *The Mechanical Foundations of Elasticity and Fluid Dynamics*; [Walpole 1984](https://doi.org/10.1098/rspa.1984.0008), *Fourth-rank tensors of the thirty-two crystal classes: multiplication tables*; [Temam & Miranville 2005](https://doi.org/10.1017/cbo9780511755422), *Mathematical Modeling in Continuum Mechanics*; [Hackbusch 2012](https://doi.org/10.1007/978-3-642-28027-6), *Tensor Spaces and Numerical Tensor Calculus*


### Frictional Contact Complementarity and Barton–Bandis Fracture Elasticity

`PaperLib.Analysis.Elasticity.FrictionalContact` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Elasticity/FrictionalContact.lean) · 55 public theorems · 9 definitions · 770 lines

Reusable continuum contact-mechanics infrastructure on real inner-product and normed spaces:

1. **Normal–tangential orthogonal decomposition** relative to a unit normal `n : E` (`Elasticity.normalComponent`, `Elasticity.tangentialComponent`), with linearity, idempotence, orthogonality, Pythagorean norm splitting, and Cauchy–Schwarz / contraction bounds.
2. **Signorini normal non-penetration complementarity and Augmented Lagrangian** (`Elasticity.IsNormalContact`, `Elasticity.normalComplementarity`), including the exact equivalence `normalComplementarity c gap lamN = 0 ↔ IsNormalContact gap lamN` for `0 < c`.
3. **Coulomb friction law, Augmented Lagrangian tangential complementarity, and ε-regularization** (`Elasticity.IsCoulombFriction`, `Elasticity.tangentialComplementarity`, `Elasticity.regTangentialComplementarity`), including the exact equivalence `tangentialComplementarity c b lamT uT = 0 ↔ IsCoulombFriction b lamT uT` for `0 < c` and `0 ≤ b`, together with the three-way mutually exclusive state classification (open, sticking, sliding) for coupled normal–tangential contact.
4. **Barton–Bandis hyperbolic normal fracture closure law** (`Elasticity.bartonBandisClosure`, `Elasticity.bartonBandisCompliance`), including strict positivity of the tangential compliance, the asymptotic closure bound `-duMax < Δu`, exact differentiability (`HasDerivAt`), and strict monotonicity on `Set.Iio (duMax * kn)` and `Set.Iic 0`.
5. **`[Nontrivial]` witnesses** on `EuclideanSpace ℝ (Fin 2)` and `EuclideanSpace ℝ (Fin 3)` exhibiting open, sticking, and sliding contact states, negative contact/friction states, and concrete Barton–Bandis closure and compliance evaluations.

**Main declarations**

- `Elasticity.normalComponent`, `Elasticity.normalComponent_def`, `Elasticity.tangentialComponent`, `Elasticity.tangentialComponent_def`, `Elasticity.normalComponent_self`, `Elasticity.tangentialComponent_self`, `Elasticity.tangentialComponent_inner_normal`, `Elasticity.normalComponent_tangentialComponent`, `Elasticity.tangentialComponent_idem`, `Elasticity.normalComponent_smul_add_tangentialComponent`, `Elasticity.inner_eq_normal_add_tangential`, `Elasticity.norm_sq_eq_normal_sq_add_tangential_sq`, `Elasticity.abs_normalComponent_le_norm`, `Elasticity.norm_tangentialComponent_le_norm`.
- `Elasticity.IsNormalContact`, `Elasticity.isNormalContact_iff`, `Elasticity.normalComplementarity`, `Elasticity.normalComplementarity_def`, `Elasticity.normalComplementarity_eq_ite`, `Elasticity.normalComplementarity_eq_neg_mul_of_lt`, `Elasticity.normalComplementarity_eq_self_of_le`, `Elasticity.normalComplementarity_eq_zero_iff`.
- `Elasticity.IsCoulombFriction`, `Elasticity.isCoulombFriction_iff`, `Elasticity.isCoulombFriction_zero_iff`, `Elasticity.tangentialComplementarity`, `Elasticity.tangentialComplementarity_def`, `Elasticity.tangentialComplementarity_of_nonpos`, `Elasticity.tangentialComplementarity_of_lt`, `Elasticity.tangentialComplementarity_of_le`, `Elasticity.regTangentialComplementarity`, `Elasticity.regTangentialComplementarity_def`, `Elasticity.regTangentialComplementarity_eq_tangentialComplementarity_of_le`, `Elasticity.regTangentialComplementarity_zero`, `Elasticity.tangentialComplementarity_eq_zero_iff`, `Elasticity.frictionalContact_trichotomy`.
- `Elasticity.bartonBandisClosure`, `Elasticity.bartonBandisClosure_def`, `Elasticity.bartonBandisCompliance`, `Elasticity.bartonBandisCompliance_def`, `Elasticity.bartonBandisClosure_zero`, `Elasticity.bartonBandisCompliance_zero`, `Elasticity.bartonBandisCompliance_pos`, `Elasticity.bartonBandisClosure_nonpos`, `Elasticity.neg_lt_bartonBandisClosure`, `Elasticity.hasDerivAt_bartonBandisClosure`, `Elasticity.strictMonoOn_bartonBandisClosure_Iio`, `Elasticity.strictMonoOn_bartonBandisClosure`.
- Non-vacuity and contrast witnesses: `Elasticity.exists_frictionalContact_witness_fin2`, `Elasticity.exists_frictionalContact_witness_fin3`, `Elasticity.exists_not_isNormalContact_real`, `Elasticity.exists_not_isCoulombFriction_fin2`, `Elasticity.exists_not_isCoulombFriction_fin3`, `Elasticity.exists_bartonBandis_witness`.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for frictional contact complementarity conditions and Barton-Bandis fracture laws. (55 declarations; Haslinger & Nedlec 1983; Caffarelli 1979)

**Sources**: [Haslinger & Nedlec 1983](https://doi.org/10.1002/mma.1670050127), *Approximation of the signorini problem with friction, obeying the coulomb law*; [Caffarelli 1979](https://doi.org/10.1080/03605307908820119), *Further regularity for the signorini problem*; [Ionescu & Sofonea 1993](https://doi.org/10.1093/oso/9780198535904.001.0001), *Functional and Numerical Methods in Viscoplasticity*; [Fuchs & Seregin 2000](https://doi.org/10.1007/bfb0103751), *Variational Methods for Problems from Plasticity Theory and for Generalized Newtonian Fluids*


### Fourier-Space Isotropic Elastostatic Green Tensor Symbol and Walpole Decomposition

`PaperLib.Analysis.Elasticity.GreenSymbol` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Elasticity/GreenSymbol.lean) · 57 public theorems · 16 definitions · 1,149 lines

Fourier-space elastostatic Green tensor symbol $\hat{\Gamma}_0(\xi)$ for a $d$-dimensional isotropic reference medium with bulk modulus $\kappa_0$ and shear modulus $\mu_0$:

1. Explicit symbol construction (`Elasticity.greenSymbol`) via `psiVec` and `psiBasis`, minor/major symmetries, $0$-homogeneity, and evenness.
2. Complexified Fourier-space elastostatic algebraic solver (`Elasticity.fourierDisplacement`, `Elasticity.fourierSymGrad`), verifying the momentum equilibrium equation, divergence identity, uniqueness, and strain–polarization identity $\widehat{\nabla_s u} = -\hat{\Gamma}_0(\xi) : \hat{\tau}$.
3. Orthogonal Walpole decomposition (`Elasticity.greenIso`, `Elasticity.greenPerp`) with $\xi$-independent projections `lambdaJ` and `lambdaK`, exact eigenspace spectrum, positive semidefiniteness, and uniform real/complex Frobenius operator norm bounds.
4. Eshelby spherical inclusion tensor (`Elasticity.eshelbyTensorSphere`) and its exact compliance coincidence $\mathcal{S}_B : \mathcal{L}_0^{-1} = \Gamma_0^{\mathrm{iso}}$, plus nontrivial `Fin 2` witnesses.

**Main declarations**

- `Elasticity.greenAlpha0`, `Elasticity.greenBeta0`, `Elasticity.psiVec`, `Elasticity.psiBasis`, `Elasticity.greenSymbol`, `Elasticity.hasMinorSymm_greenSymbol`, `Elasticity.hasMajorSymm_greenSymbol`, `Elasticity.greenSymbol_smul`, `Elasticity.greenSymbol_neg`.
- `Elasticity.applyMatrixComplex`, `Elasticity.fourierDisplacement`, `Elasticity.fourierSymGrad`, `Elasticity.fourierDisplacement_dot_eq`, `Elasticity.fourierDisplacement_equilibrium`, `Elasticity.fourierDisplacement_unique`, `Elasticity.fourierSymGrad_fourierDisplacement_eq_neg_greenSymbol`.
- `Elasticity.lambdaJ`, `Elasticity.lambdaK`, `Elasticity.greenIso`, `Elasticity.greenPerp`, `Elasticity.quadContract_greenSymbol_sphericalProjector`, `Elasticity.quadContract_greenSymbol_deviatoricProjector`, `Elasticity.greenSymbol_eq_greenIso_add_greenPerp`, `Elasticity.quadContract_greenPerp_sphericalProjector`, `Elasticity.quadContract_greenPerp_deviatoricProjector`.
- `Elasticity.applyMatrix_greenSymbol_psiVec`, `Elasticity.applyMatrix_greenSymbol_shear`, `Elasticity.applyMatrix_greenSymbol_eq_zero_of_mulVec_eq_zero`, `Elasticity.frobenius_inner_applyMatrix_greenSymbol_nonneg`, `Elasticity.frobenius_norm_applyMatrix_greenSymbol_le`, `Elasticity.frobenius_norm_applyMatrixComplex_greenSymbol_le`.
- `Elasticity.eshelbySphereBulk`, `Elasticity.eshelbySphereShear`, `Elasticity.eshelbyTheta0`, `Elasticity.eshelbyTensorSphere`, `Elasticity.tensorComp_eshelbyTensorSphere_compliance_eq_greenIso`, `Elasticity.greenSymbol_ne_zero_fin_two`, `Elasticity.greenPerp_ne_zero_fin_two`.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for Fourier-space isotropic elastostatic Green tensor symbol and Walpole decomposition. (57 declarations; Walpole 1977; Walpole 1984)

**Sources**: [Walpole 1977](https://doi.org/10.1017/s0305004100053366), *The determination of the elastic field of an ellipsoidal inclusion in an anisotropic medium*; [Walpole 1984](https://doi.org/10.1098/rspa.1984.0008), *Fourth-rank tensors of the thirty-two crystal classes: multiplication tables*; [Muskhelishvili 1977](https://doi.org/10.1007/978-94-017-3034-1), *Some Basic Problems of the Mathematical Theory of Elasticity*; [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*


### Isotropic Engineering Moduli, Plane-Stress Reduction, and Hashin–Shtrikman / Mori–Tanaka Bounds

`PaperLib.Analysis.Elasticity.HashinShtrikman` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Elasticity/HashinShtrikman.lean) · 103 public theorems · 17 definitions · 1,084 lines

1. **3D isotropic engineering moduli bijection**: `isotropicBulkModulus`, `youngModulusOfBulkShear`, `poissonRatioOfBulkShear`, Lamé/Walpole compatibility with `lameFirstParam`, `shearModulus`, and `hookeStress`, and thermodynamic bijections on `0 < E ∧ -1 < ν ∧ ν < 1 / 2` and `0 < κ ∧ 0 < μ`.

**Main declarations**

- `Elasticity.isotropicBulkModulus`, `Elasticity.youngModulusOfBulkShear`, `Elasticity.poissonRatioOfBulkShear`, `Elasticity.isotropicBulkModulus_pos_and_shearModulus_pos_iff`, `Elasticity.isotropicModuli_of_young_poisson`, `Elasticity.isotropicModuli_of_bulk_shear`.
- `Elasticity.planeVoigtVec`, `Elasticity.planeStressMatrix`, `Elasticity.posDef_planeStressMatrix_iff`, `Elasticity.embed3DStrain`, `Elasticity.planeStress_tractionFree_iff`, `Elasticity.hookeStoredEnergy_embed3DStrain_eq`, `Elasticity.hookeStoredEnergy_embed3DStrain_eq_min_iff`.
- `Elasticity.voigtBound`, `Elasticity.reussBound`, `Elasticity.walpoleBulkShift`, `Elasticity.shiftedHarmonicBound`, `Elasticity.hashinShtrikmanBulk`, `Elasticity.hashinShtrikmanShear`, `Elasticity.moriTanakaBulk`, `Elasticity.moriTanakaShear`, `Elasticity.moriTanakaBulk_eq_hashinShtrikmanBulk`, `Elasticity.moriTanakaShear_eq_hashinShtrikmanShear`, `Elasticity.hashinShtrikmanBulk_bounds_chain`, `Elasticity.hashinShtrikmanShear_bounds_chain`, `Elasticity.porousMoriTanakaBulk`, `Elasticity.porousMoriTanakaShear`, `Elasticity.strictConvexOn_porousMoriTanakaBulk`, `Elasticity.strictConvexOn_porousMoriTanakaShear`.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for isotropic moduli bijections, plane-stress reduction, and Hashin-Shtrikman bounds. (103 declarations; Liu 2010; Mancarella, Style & Wettlaufer 2016; Walpole 1984)

**Sources**: [Liu 2010](https://doi.org/10.1098/rspa.2009.0554), *Hashin–Shtrikman bounds and their attainability for multi-phase composites*; [Mancarella, Style & Wettlaufer 2016](https://doi.org/10.1098/rspa.2015.0853), *Surface tension and the Mori–Tanaka theory of non-dilute soft composite solids*; [Walpole 1984](https://doi.org/10.1098/rspa.1984.0008), *Fourth-rank tensors of the thirty-two crystal classes: multiplication tables*; [Muskhelishvili 1977](https://doi.org/10.1007/978-94-017-3034-1), *Some Basic Problems of the Mathematical Theory of Elasticity*; [Knops & Payne 1971](https://doi.org/10.1007/978-3-642-65101-4), *Uniqueness Theorems in Linear Elasticity*


### Hyperelastic Potentials, Convex-Segment Monotonicity, and Jacobian Matrices

`PaperLib.Analysis.Elasticity.HyperelasticPotential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Elasticity/HyperelasticPotential.lean) · 12 public theorems · 1 definitions · 381 lines

Dimension-generic convex-segment strict monotonicity implications on `PosOrthant n` and `{U : selfAdjoint _ | U.val.PosDef}`, derivative characterization of vector monotonicity, Jacobian matrix representation `Elasticity.fderivMatrix`, second-derivative symmetry for $C^2$ potentials, and positive semi-definite / positive-definite Jacobian criteria for gradient vector fields.

**Main declarations**

- Convex-segment strict monotonicity and derivative nonnegativity: `Elasticity.IsStrongVectorMonotone.isStrictVectorMonotone`, `Elasticity.IsStrongHilbertMonotone.isStrictHilbertMonotone`, `Elasticity.isVectorMonotone_iff_fderiv_nonneg`.
- Jacobian matrix representation and symmetry for gradient fields: `Elasticity.fderivMatrix`, `Elasticity.fderivMatrix_def`, `Elasticity.fderivMatrix_apply`, `Elasticity.fderivMatrix_mulVec`, `Elasticity.isVectorMonotone_iff_posSemidef_fderivMatrix`, `Elasticity.isStrongVectorMonotone_iff_posDef_fderivMatrix`, `Elasticity.dotProduct_fderiv_comm_of_hasFDerivAt_dot`, `Elasticity.isSymm_fderivMatrix_of_hasFDerivAt_dot`, `Elasticity.isVectorMonotone_iff_posSemidef_of_hasFDerivAt_dot`, `Elasticity.isStrongVectorMonotone_iff_posDef_of_hasFDerivAt_dot`.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for hyperelastic convex-segment potentials, monotonicity, and Jacobian identities. (12 declarations; Truesdell 1952; Fuchs & Seregin 2000)

**Sources**: [Truesdell 1952](https://doi.org/10.1512/iumj.1952.1.51005), *The Mechanical Foundations of Elasticity and Fluid Dynamics*; [Fuchs & Seregin 2000](https://doi.org/10.1007/bfb0103751), *Variational Methods for Problems from Plasticity Theory and for Generalized Newtonian Fluids*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*


### Incompressible Kinematics, Jacobi Determinant Variation, and Nanson Surface Calculus

`PaperLib.Analysis.Elasticity.IncompressibleKinematics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Elasticity/IncompressibleKinematics.lean) · 77 public theorems · 9 definitions · 870 lines

Finite-strain incompressible continuum kinematics on real matrix spaces: volume-preserving deformation gradients, Jacobi's first variation of the determinant and inverse matrix along entrywise-differentiable paths, pullback differential operators (pullback matrix gradient, pullback divergence, pullback vector gradient) with first and second kinematic incompressibility identities, neo-Hookean stored energy with first Piola–Kirchhoff stress and frame indifference, and 3D cross-product / Nanson cofactor surface-normal calculus.

**Main declarations**

- `Elasticity.IsVolumePreserving`, `Elasticity.isVolumePreserving_def`, `Elasticity.isVolumePreserving_iff`, `Elasticity.isVolumePreserving_one`, `Elasticity.IsVolumePreserving.mul`, `Elasticity.IsVolumePreserving.inv`, `Elasticity.IsVolumePreserving.transpose`, `Elasticity.IsVolumePreserving.isUnit_det`, `Elasticity.IsVolumePreserving.inv_eq_adjugate`, `Elasticity.IsVolumePreserving.adjugate_eq_inv`.
- `Elasticity.hasDerivAt_det_fin3`, `Elasticity.hasDerivAt_det_add_smul_fin3`, `Elasticity.hasDerivAt_det_one_add_smul_fin3`, `Elasticity.hasDerivAt_det_of_isUnit_fin3`, `Elasticity.hasDerivAt_adjugate_fin3`, `Elasticity.hasDerivAt_inv_fin3`.
- `Elasticity.pullbackMat`, `Elasticity.pullbackDiv`, `Elasticity.pullbackGrad`, `Elasticity.pullbackMat_one`, `Elasticity.pullbackDiv_one`, `Elasticity.pullbackGrad_one`, `Elasticity.pullbackDiv_eq_trace_mul_adjugate`, `Elasticity.pullbackDiv_eq_trace_adjugate_mul`, `Elasticity.pullbackGrad_eq_adjugate_transpose_mulVec`, `Elasticity.pullbackDiv_eq_zero_of_isVolumePreserving`, `Elasticity.hasDerivAt_pullbackDiv_fin3`, `Elasticity.pullbackDiv_accel_eq_trace_sq_of_isVolumePreserving`.
- `Elasticity.neoHookeanEnergy`, `Elasticity.neoHookeanEnergy_def`, `Elasticity.neoHookeanEnergy_eq_half_trace_rightCauchyGreen`, `Elasticity.neoHookeanEnergy_nonneg`, `Elasticity.neoHookeanEnergy_eq_zero_iff`, `Elasticity.neoHookeanEnergy_add_smul`, `Elasticity.hasDerivAt_neoHookeanEnergy`, `Elasticity.neoHookeanEnergy_orthogonal_invariant`.
- `Elasticity.hasDerivAt_dotProduct`, `Elasticity.hasDerivAt_crossProduct`, `Elasticity.crossProduct_mulVec_eq_adjugate_transpose_mulVec`, `Elasticity.dotProduct_adjugate_transpose_mulVec`, `Elasticity.dotProduct_adjugate_transpose_mulVec_eq_zero_of_orthog`, `Elasticity.surfaceNormalMap`, `Elasticity.surfaceNormalMap_def`, `Elasticity.surfaceNormalMap_one`, `Elasticity.surfaceNormalMap_dot_mulVec_eq_zero_of_orthog`, `Elasticity.hasDerivAt_surfaceNormalMap_add_smul`.
- Non-vacuity and sharpness witnesses: `Elasticity.exists_isVolumePreserving_fin3`, `Elasticity.exists_not_isVolumePreserving_fin3`, `Elasticity.shearDeformation_isVolumePreserving`, `Elasticity.shearDeformation_pullbackDiv_eq_zero`, `Elasticity.shearDeformation_pullbackDiv_accel_eq_trace_sq`, `Elasticity.exists_mulVec_not_orthog_of_orthog`.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for incompressible finite-strain kinematics, Jacobi determinant variation, and Nanson surface formulas. (77 declarations; Truesdell 1952; Arnold & Khesin 1998)

**Sources**: [Truesdell 1952](https://doi.org/10.1512/iumj.1952.1.51005), *The Mechanical Foundations of Elasticity and Fluid Dynamics*; [Arnold & Khesin 1998](https://doi.org/10.1007/b97593), *Topological Methods in Hydrodynamics*; [Temam & Miranville 2005](https://doi.org/10.1017/cbo9780511755422), *Mathematical Modeling in Continuum Mechanics*; [Galdi 1994](https://doi.org/10.1007/978-1-4757-3866-7), *An Introduction to the Mathematical Theory of the Navier-Stokes Equations*


### Isotropic Tensor Monotonicity: Domains, Weak and Strict Equivalence

`PaperLib.Analysis.Elasticity.IsotropicMonotonicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Elasticity/IsotropicMonotonicity.lean) · 12 public theorems · 0 definitions · 770 lines

Dimension-generic domain geometry (`PosOrthant n` and `Sym++(n)`), permutation-monotone coordinate inequalities, and the Hill–Ogden–Martin–Voss–Ghiba–Neff equivalence between weak and strict Hilbert-space matrix monotonicity of `isotropicTensorFun f` / `symmTensorMap f` and Euclidean vector monotonicity of `f` on `PosOrthant n`.

**Main declarations**

- Domain geometry and permutation-monotone coordinates: `Elasticity.isOpen_posOrthant`, `Elasticity.convex_posOrthant`, `Elasticity.isOpen_selfAdjoint_posDef`, `Elasticity.convex_selfAdjoint_posDef`, `Elasticity.IsPermSymmVec.apply_le_of_isVectorMonotone`, `Elasticity.IsPermSymmVec.apply_lt_of_isStrictVectorMonotone`.
- Frobenius inner-product identities: `Elasticity.frobenius_inner_conj_orthogonal`, `Elasticity.frobenius_inner_diagonal`.
- Weak and strict Hilbert–vector monotonicity equivalence: `Elasticity.isHilbertMonotone_isotropicTensorFun_iff`, `Elasticity.isHilbertMonotone_symmTensorMap_iff`, `Elasticity.isStrictHilbertMonotone_isotropicTensorFun_iff`, `Elasticity.isStrictHilbertMonotone_symmTensorMap_iff`.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for weak and strict monotonicity equivalences for isotropic spectral tensor functions. (12 declarations; Walpole 1984; Truesdell 1952)

**Sources**: [Walpole 1984](https://doi.org/10.1098/rspa.1984.0008), *Fourth-rank tensors of the thirty-two crystal classes: multiplication tables*; [Truesdell 1952](https://doi.org/10.1512/iumj.1952.1.51005), *The Mechanical Foundations of Elasticity and Fluid Dynamics*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*


### Isotropic Tensor Strong Monotonicity and Hyperelastic Potential Bridges

`PaperLib.Analysis.Elasticity.IsotropicStrongMonotonicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Elasticity/IsotropicStrongMonotonicity.lean) · 3 public theorems · 0 definitions · 322 lines

Dimension-generic equivalence between strong Hilbert-space matrix monotonicity of `symmTensorMap f` on `{U : selfAdjoint _ | U.val.PosDef}` and strong vector monotonicity of `f` on `PosOrthant n` (the strong-monotonicity part of Theorem 3.9), together with the hyperelastic gradient corollaries connecting weak and strong Hilbert-space matrix monotonicity to positive semidefiniteness and positive definiteness of `fderivMatrix f v`.

**Main declarations**

- `Elasticity.isStrongHilbertMonotone_symmTensorMap_iff`: strong Hilbert–vector monotonicity equivalence for `symmTensorMap f`.
- `Elasticity.isHilbertMonotone_of_hasFDerivAt_dot`: hyperelastic potential characterization of weak Hilbert monotonicity.
- `Elasticity.isStrongHilbertMonotone_of_hasFDerivAt_dot`: hyperelastic potential characterization of strong Hilbert monotonicity.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for strong Hilbert-space monotonicity equivalence for isotropic hyperelastic potentials. (3 declarations; Truesdell 1952; Fuchs & Seregin 2000)

**Sources**: [Truesdell 1952](https://doi.org/10.1512/iumj.1952.1.51005), *The Mechanical Foundations of Elasticity and Fluid Dynamics*; [Fuchs & Seregin 2000](https://doi.org/10.1007/bfb0103751), *Variational Methods for Problems from Plasticity Theory and for Generalized Newtonian Fluids*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*


### Isotropic Tensor Functions, Spectral Invertibility, and Hilbert Monotonicity

`PaperLib.Analysis.Elasticity.IsotropicTensor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Elasticity/IsotropicTensor.lean) · 75 public theorems · 20 definitions · 1,470 lines

Dimension-generic theory of permutation-symmetric vector functions and isotropic symmetric tensor functions on real symmetric matrices `Sym(n)` and symmetric positive-definite matrices `Sym++(n)`, including spectral well-definedness, reduced principal-value invertibility, global $C^1$ diffeomorphism criteria via Fréchet-derivative invertibility and coercivity, logarithmic-strain transfer to `Sym++(n)`, and Frobenius/Euclidean monotonicity predicates.

**Main declarations**

- `Elasticity.PosOrthant`, `Elasticity.PosDefMatrix`, `Elasticity.SymmMatrix`: domains `ℝ₊ⁿ`, `Sym++(n)`, and `Sym(n)`.
- `Elasticity.IsPermSymmVec`, `Elasticity.IsIsotropicTensorFun`, `Elasticity.IsSpectralTensorFun`, `Elasticity.isotropicTensorFun`: spectral tensor extension, symmetry, and isotropy predicates.
- `Elasticity.isotropicTensorFun_conj_orthogonal_diagonal`, `Elasticity.isotropicTensorFun_isSymm`, `Elasticity.isotropicTensorFun_conj_orthogonal`, `Elasticity.isotropicTensorFun_diagonal`, `Elasticity.isSpectralTensorFun_isotropicTensorFun`, `Elasticity.isIsotropicTensorFun_isotropicTensorFun`, `Elasticity.eq_isotropicTensorFun_of_isSpectralTensorFun`, `Elasticity.permMatrix_conj_diagonal`, `Elasticity.orthogonal_transpose_mem`, `Elasticity.isSymm_conj_diagonal`, `Elasticity.spectral_decomp_real`: well-definedness, uniqueness, and orthogonal spectral helpers.
- `Elasticity.injOn_isotropicTensorFun_posDef_iff`, `Elasticity.surjOn_isotropicTensorFun_posDef_iff`, `Elasticity.bijOn_isotropicTensorFun_posDef_iff`, `Elasticity.injOn_isotropicTensorFun_symm_iff`, `Elasticity.surjOn_isotropicTensorFun_symm_iff`, `Elasticity.bijOn_isotropicTensorFun_symm_iff`: reduced principal-value invertibility equivalences.
- `Elasticity.symmTensorMap`, `Elasticity.isSelfAdjoint_iff_isSymm`, `Elasticity.symmDiagCLM`, `Elasticity.symmDiagProjCLM`, `Elasticity.symmConjCLE`, `Elasticity.offDiagSymm`, `Elasticity.givensMatrix_mem_orthogonal`, `Elasticity.givensMatrix_conj_diagonal_eq`, `Elasticity.hasDerivAt_givensMatrix_conj_diagonal`, `Elasticity.contDiffOn_of_contDiffOn_symmTensorMap`, `Elasticity.fderiv_symmTensorMap_diag_of_mem_nhds`, `Elasticity.fderiv_symmTensorMap_offDiag_of_ne_of_mem_nhds`, `Elasticity.fderiv_symmTensorMap_offDiag_of_eq_of_mem_nhds`, `Elasticity.symm_decomp_diag_offDiag`, `Elasticity.isContDiffDiffeomorph_symmTensorMap`, `Elasticity.symmExpMap`, `Elasticity.symmLogMap`, `Elasticity.symmTensorMap_symmExpMap`, `Elasticity.exists_posDef_contDiff_inverse_of_comp_exp`, `Elasticity.exists_posDef_contDiff_inverse_of_posOrthant`: global $C^1$ diffeomorphism and logarithmic-strain invertibility theorems on `Sym(n)` and `Sym++(n)`.
- `Elasticity.IsHilbertMonotone`, `Elasticity.IsStrictHilbertMonotone`, `Elasticity.IsStrongHilbertMonotone`, `Elasticity.IsVectorMonotone`, `Elasticity.IsStrictVectorMonotone`, `Elasticity.IsStrongVectorMonotone`: matrix and vector monotonicity predicates, with `Fin 3` non-vacuity and sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for isotropic matrix functions, spectral invertibility, and Hilbert-space monotonicity. (75 declarations; Walpole 1984; Truesdell 1952)

**Sources**: [Walpole 1984](https://doi.org/10.1098/rspa.1984.0008), *Fourth-rank tensors of the thirty-two crystal classes: multiplication tables*; [Truesdell 1952](https://doi.org/10.1512/iumj.1952.1.51005), *The Mechanical Foundations of Elasticity and Fluid Dynamics*; [Hackbusch 2012](https://doi.org/10.1007/978-3-642-28027-6), *Tensor Spaces and Numerical Tensor Calculus*; [Temam & Miranville 2005](https://doi.org/10.1017/cbo9780511755422), *Mathematical Modeling in Continuum Mechanics*


### Associative $J_2$ (von Mises) Plasticity and Exact Radial Return Mapping

`PaperLib.Analysis.Elasticity.J2Plasticity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Elasticity/J2Plasticity.lean) · 47 public theorems · 8 definitions · 791 lines

Elastoplasticity theory built on `PaperLib.Analysis.Elasticity.WalpoleProjector`, `PaperLib.Analysis.Elasticity.Poromechanics`, and `PaperLib.Analysis.Elasticity.TensorInvariants`:

1. **von Mises ($J_2$) yield criterion (`Elasticity.j2YieldFunction`)**: $\phi(\sigma, \sigma_{\mathrm{y}}) = \sqrt{3 J_2(\sigma)} - \sigma_{\mathrm{y}}$, with explicit Frobenius-norm identity $\sqrt{3 J_2(\sigma)} = \sqrt{3/2}\,\|\mathrm{dev}(\sigma)\|_{\mathrm{F}}$, orthogonal frame invariance, hydrostatic pressure independence, and convexity in $\sigma$.
2. **Exact radial return mapping (`Elasticity.j2PlasticMultiplier`, `Elasticity.j2FlowDir`, `Elasticity.j2PlasticStrainUpdate`, `Elasticity.j2StressUpdate`)**: for an isotropic linear-elastic predictor $\sigma^{\mathrm{tr}} = \mathcal{L}(K, G) : (\varepsilon - \varepsilon^{\mathrm{p}})$ with $K > 0, G > 0, \sigma_{\mathrm{y}} > 0$:
- Plastic multiplier $\Delta\gamma = \max(0, \phi(\sigma^{\mathrm{tr}}, \sigma_{\mathrm{y}}) / (3 G))$,
- Associative flow increment $\Delta\varepsilon^{\mathrm{p}} = \Delta\gamma \sqrt{3/2} \, S^{\mathrm{tr}} / \|S^{\mathrm{tr}}\|_{\mathrm{F}}$ (and $0$ when $\Delta\gamma = 0$),
- Updated stress $\sigma = \mathcal{L}(K, G) : (\varepsilon - \varepsilon^{\mathrm{p}}_{\mathrm{new}})$. We prove plastic incompressibility ($\mathrm{tr}(\Delta\varepsilon^{\mathrm{p}}) = 0$), collinearity of the updated deviatoric stress with $S^{\mathrm{tr}}$ (showing the flow direction at $\sigma$ agrees identically with the trial direction when yielding), exact Karush–Kuhn–Tucker complementarity (`Elasticity.IsKuhnTuckerPlastic`), nonnegative plastic dissipation $\langle \sigma, \Delta\varepsilon^{\mathrm{p}} \rangle_{\mathrm{F}} = \Delta\gamma \sigma_{\mathrm{y}} \ge 0$, zero-increment persistence (elastic invariance under constant strain), and full orthogonal frame equivariance under $Q \in O(d)$.
3. **Elastoplastic continuum tangent stiffness (`Elasticity.j2TangentTensor`)**: the exact associative $J_2$ elastoplastic tangent tensor with isotropic hardening modulus $h \ge 0$: $D^{\mathrm{ep}} = \mathcal{L}(K, G) - \frac{6 G^2}{3 G + h} (N \otimes N)$ where $N = S / \|S\|_{\mathrm{F}}$ is the unit deviatoric stress direction ($\|N\|_{\mathrm{F}} = 1$, $\mathrm{tr}(N) = 0$). We prove minor and major symmetry, exact quadratic form $\langle A, D^{\mathrm{ep}} : A \rangle_{\mathrm{F}} = K (\mathrm{tr}\,A)^2 + 2 G (\|\mathrm{dev}(A)\|_{\mathrm{F}}^2 - \frac{3 G}{3 G + h} \langle N, A \rangle_{\mathrm{F}}^2)$, unconditional positive semidefiniteness for all $h \ge 0$ (including perfect plasticity $h = 0$), strict positive definiteness for $h > 0$, and unconditional acoustic-tensor positive semidefiniteness / positive definiteness (strong ellipticity / stability for $K > 0, G > 0, h \ge 0$).

**Main declarations**

- `Elasticity.j2YieldFunction`, `Elasticity.j2YieldFunction_eq_sqrt_frobenius`, `Elasticity.j2YieldFunction_conj_orthogonal`, `Elasticity.j2YieldFunction_add_smul_one`, `Elasticity.convexOn_j2YieldFunction`.
- `Elasticity.j2TrialStress`, `Elasticity.j2PlasticMultiplier`, `Elasticity.j2FlowDir`, `Elasticity.j2PlasticStrainInc`, `Elasticity.j2PlasticStrainUpdate`, `Elasticity.j2StressUpdate`, `Elasticity.trace_j2PlasticStrainInc`, `Elasticity.isSymm_j2PlasticStrainInc`, `Elasticity.isSymm_j2StressUpdate`, `Elasticity.j2StressUpdate_eq_returnMapStress`, `Elasticity.j2PlasticMultiplier_eq_returnMapMultiplier`, `Elasticity.j2FlowDir_stressUpdate_eq`, `Elasticity.isKuhnTuckerPlastic_j2ReturnMap`, `Elasticity.j2PlasticDissipation_eq`, `Elasticity.j2PlasticDissipation_nonneg`, `Elasticity.j2PlasticStrainUpdate_conj_orthogonal`, `Elasticity.j2StressUpdate_conj_orthogonal`, `Elasticity.j2ReturnMap_stationary_of_admissible`.
- `Elasticity.j2TangentTensor`, `Elasticity.hasMinorSymm_j2TangentTensor`, `Elasticity.hasMajorSymm_j2TangentTensor`, `Elasticity.frobenius_inner_j2TangentTensor_nonneg`, `Elasticity.frobenius_inner_j2TangentTensor_pos`, `Elasticity.posSemidef_acousticTensor_j2TangentTensor`, `Elasticity.det_acousticTensor_j2TangentTensor_nonneg`, `Elasticity.posDef_acousticTensor_j2TangentTensor_of_pos`, `Elasticity.frobenius_inner_j2TangentTensor_perfectPlastic_eq_zero_iff`, `Elasticity.exists_j2ReturnMap_yielding_witness_fin_three`.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for associative J2 von Mises plasticity and exact radial return mapping. (47 declarations; Temam & Miranville 2005; Walpole 1984)

**Sources**: [Temam & Miranville 2005](https://doi.org/10.1017/cbo9780511755422), *Mathematical Modeling in Continuum Mechanics*; [Walpole 1984](https://doi.org/10.1098/rspa.1984.0008), *Fourth-rank tensors of the thirty-two crystal classes: multiplication tables*; [Fuchs & Seregin 2000](https://doi.org/10.1007/bfb0103751), *Variational Methods for Problems from Plasticity Theory and for Generalized Newtonian Fluids*; [Ionescu & Sofonea 1993](https://doi.org/10.1093/oso/9780198535904.001.0001), *Functional and Numerical Methods in Viscoplasticity*


### Poisson-Kirchhoff Plate Constitutive Tensors, Rayleigh Bounds, and Square-Root Factorization

`PaperLib.Analysis.Elasticity.KirchhoffPlate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Elasticity/KirchhoffPlate.lean) · 76 public theorems · 9 definitions · 879 lines

Continuum-mechanics constitutive algebra for isotropic Poisson-Kirchhoff plates built on `PaperLib.Analysis.Elasticity.WalpoleProjector`:

1. **Flexural rigidity and 2D/3D plate stiffness tensors**:
- `Elasticity.plateFlexuralRigidity`: flexural rigidity $D = E h_b^3 / (12 (1 - \nu^2))$ for plate thickness $h_b$, Young's modulus $E$, and Poisson's ratio $\nu$.
- `Elasticity.kirchhoffPlateTensor2D`: two-dimensional fourth-order Poisson-Kirchhoff plate bending stiffness tensor on `Fin 2` and its identification with an isotropic Walpole tensor $D(1 + \nu)\mathcal{J}^{(2)} + D(1 - \nu)\mathcal{K}^{(2)}$.
- `Elasticity.kirchhoffPlateTensor3D` and `Elasticity.kirchhoffPlateTensor3DNormalized`: ambient three-dimensional embedding on `Fin 3` acting on the horizontal coordinate plane ($i, j, k, l < 2$) and vanishing whenever any index equals `2`, together with the mass-density normalized tensor $\rho_w^{-1} \mathcal{C}$.
2. **Index symmetries, spectral quadratic form, and Rayleigh bounds**:
- Minor and major symmetries of the 2D, 3D, and normalized plate stiffness tensors.
- Exact spectral quadratic-form decomposition `Elasticity.quadContract_kirchhoffPlateTensor3D` into rank-1 spherical and rank-2 deviatoric in-plane curvature modes.
- Exact Rayleigh coercivity lower bound $D(1 - |\nu|)\|A\|_{\mathrm{F}}^2 \le \mathcal{C} :: (A \otimes A)$ and strict positive definiteness on nonzero symmetric in-plane matrices, and the unconstrained Rayleigh trace upper bound $\mathcal{C} :: (A \otimes A) \le D(1 + |\nu|)\|A\|_{\mathrm{F}}^2$ for arbitrary matrices $A$.
3. **Closed-form fourth-order square-root tensor**:
- `Elasticity.kirchhoffPlateTensorSqrt3D` and `Elasticity.kirchhoffPlateTensorSqrt3DNormalized` defined via the orthogonal rank-1 spherical and rank-2 deviatoric projectors on the top-left `2 × 2` block with eigenvalues $\sqrt{D(1 + \nu)}$ and $\sqrt{D(1 - \nu)}$, proving minor/major symmetries, exact composition $\mathcal{C}^{1/2} : \mathcal{C}^{1/2} = \mathcal{C}$, energy inner-product identities, and the Frobenius operator bound.
4. **Physical parameter witness and sharpness counterexamples**:
- Concrete floating-ice plate parameter witness ($h_b = 2$, $E = 1.19 \times 10^{10}$, $\nu = 0.13$, $\rho_w = 1000$) establishing strict positive definiteness and exact square-root factorization, together with sharpness witnesses showing $e_2 \otimes e_2$ lies in the kernel of $\mathcal{C}$ and $\mathrm{diag}(1, 1, 0)$ at $\nu = 1/2$ saturates the $(1 + |\nu|)$ factor in the trace upper bound.

**Main declarations**

- `Elasticity.plateFlexuralRigidity`, `Elasticity.kirchhoffPlateTensor2D`, `Elasticity.kirchhoffPlateTensor3D`, `Elasticity.kirchhoffPlateTensor3DNormalized`.
- `Elasticity.hasMinorSymm_kirchhoffPlateTensor2D`, `Elasticity.hasMajorSymm_kirchhoffPlateTensor2D`, `Elasticity.hasMinorSymm_kirchhoffPlateTensor3D`, `Elasticity.hasMajorSymm_kirchhoffPlateTensor3D`.
- `Elasticity.quadContract_kirchhoffPlateTensor3D`, `Elasticity.quadContract_kirchhoffPlateTensor3D_ge`, `Elasticity.quadContract_kirchhoffPlateTensor3D_pos`, `Elasticity.quadContract_kirchhoffPlateTensor3D_le`.
- `Elasticity.plateSphericalProjector3D`, `Elasticity.plateDeviatoricProjector3D`, `Elasticity.kirchhoffPlateTensorSqrt3D`, `Elasticity.kirchhoffPlateTensorSqrt3DNormalized`, `Elasticity.hasMinorSymm_kirchhoffPlateTensorSqrt3D`, `Elasticity.hasMajorSymm_kirchhoffPlateTensorSqrt3D`, `Elasticity.tensorComp_kirchhoffPlateTensorSqrt3D_self`, `Elasticity.norm_applyMatrix_kirchhoffPlateTensorSqrt3D_sq`, `Elasticity.inner_applyMatrix_kirchhoffPlateTensorSqrt3D_eq`, `Elasticity.norm_applyMatrix_kirchhoffPlateTensorSqrt3D_sq_le`.
- Concrete witness and sharpness theorems `Elasticity.kirchhoffPlate_ice_witness_pos`, `Elasticity.kirchhoffPlate_ice_witness_sqrt`, `Elasticity.kirchhoffPlate_offPlane_kernel`, `Elasticity.kirchhoffPlate_trace_bound_sharp_half`.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for Poisson-Kirchhoff plate constitutive tensors, Rayleigh bounds, and square-root factorizations. (76 declarations; Cheng & Reddy 2002; Toupin 1965)

**Sources**: [Cheng & Reddy 2002](https://doi.org/10.1098/rspa.2001.0934), *Octet formalism for Kirchhoff anisotropic plates*; [Toupin 1965](https://doi.org/10.1007/bf00282253), *Saint-Venant's Principle*; [Aghalovyan & Prikazchikov 2013](https://doi.org/10.1142/9048), *Asymptotic Theory of Anisotropic Plates and Shells*; [Muskhelishvili 1977](https://doi.org/10.1007/978-94-017-3034-1), *Some Basic Problems of the Mathematical Theory of Elasticity*


### Nitsche Unilateral Contact Formulation, Traction Splitting, and von Mises Stress

`PaperLib.Analysis.Elasticity.NitscheContact` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Elasticity/NitscheContact.lean) · 76 public theorems · 7 definitions · 938 lines

Reusable mathematical infrastructure for frictionless Signorini unilateral contact in elasticity: Alart–Curnier (1991) Nitsche complementarity equivalence and measure-space boundary lifting; normal–tangential boundary traction splitting on `EuclideanSpace ℝ (Fin d)` and `Fin 2`; De Giorgi–Gauss–Green Nitsche unilateral contact integration-by-parts identities (including `symmGrad`, `Matrix.deformationMatrix`, dynamic momentum balance `ρ • a - divMatrix σ = f`, and Hooke stress specialization); 3D-formula deviatoric and von Mises stress; and non-vacuity and sharpness witnesses.

**Main declarations**

- `Elasticity.IsSignoriniContact`, `Elasticity.isSignoriniContact_def`, `Elasticity.isSignoriniContact_iff`, `Elasticity.nitscheContactFun`, `Elasticity.nitscheContactFun_def`, `Elasticity.nitscheContactFun_nonpos`, `Elasticity.nitscheContactFun_of_le`, `Elasticity.nitscheContactFun_of_gt`, `Elasticity.abs_nitscheContactFun_sub_left_le`, `Elasticity.abs_nitscheContactFun_sub_right_le`, `Elasticity.isSignoriniContact_iff_nitsche`, `Elasticity.ae_isSignoriniContact_iff_nitsche`, `Elasticity.setIntegral_mul_eq_nitsche_of_ae`, `Elasticity.setIntegral_mul_eq_nitsche`.
- `Elasticity.normalStress`, `Elasticity.tangentialStressVec`, `Elasticity.inner_tangentialStressVec_self`, `Elasticity.inner_toEuclideanLin_eq_normal_add_tangential`, `Elasticity.unitTangent2D`, `Elasticity.inner_unitTangent2D_self`, `Elasticity.norm_unitTangent2D`, `Elasticity.inner_toEuclideanLin_eq_normal_add_tangential_fin2`.
- `Elasticity.gradMatrix_eq_deformationMatrix`, `Elasticity.frobenius_inner_symmGrad_eq_deformationMatrix`, `Elasticity.integrableOn_inner_toEuclideanLin_reducedBoundary`, `Elasticity.setIntegral_reducedBoundary_split`, `Elasticity.neg_integral_inner_divMatrix_eq_integral_inner_symmGrad_nitscheContact`, `Elasticity.neg_integral_inner_divMatrix_eq_deformationMatrix_nitscheContact`, `Elasticity.integral_momentumBalance_nitscheContact`, `Elasticity.contDiffOn_hookeStressField`, `Elasticity.neg_integral_inner_divMatrix_hookeStressField_nitscheContact`.
- `Elasticity.devStress3D`, `Elasticity.vonMisesStress`, `Elasticity.vonMisesStress_nonneg`, `Elasticity.vonMisesStress_sq`, `Elasticity.vonMisesStress_zero`, `Elasticity.vonMisesStress_smul`, `Elasticity.vonMisesStress_hydrostatic_fin3`.
- `Elasticity.signorini_activeContact_witness`, `Elasticity.signorini_gap_witness`, `Elasticity.nitscheContactFun_neg_gamma_counterexample`, `Elasticity.signorini_positiveTraction_violation`, `Elasticity.nitscheContact_ball_fin_two_witness`.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for Nitsche unilateral Signorini contact formulations and traction splitting. (76 declarations; Chouly & Hild 2013; Chouly, Hild & Renard 2014; Ben Belgacem & Renard 2003; Caffarelli 1979)

**Sources**: [Chouly & Hild 2013](https://doi.org/10.1137/12088344x), *A Nitsche-Based Method for Unilateral Contact Problems: Numerical Analysis*; [Chouly, Hild & Renard 2014](https://doi.org/10.1090/s0025-5718-2014-02913-x), *Symmetric and non-symmetric variants of Nitsche’s method for contact problems in elasticity: theory and numerical experiments*; [Ben Belgacem & Renard 2003](https://doi.org/10.1090/s0025-5718-03-01490-x), *Hybrid finite element methods for the Signorini problem*; [Caffarelli 1979](https://doi.org/10.1080/03605307908820119), *Further regularity for the signorini problem*; [Ionescu & Sofonea 1993](https://doi.org/10.1093/oso/9780198535904.001.0001), *Functional and Numerical Methods in Viscoplasticity*; [Fuchs & Seregin 2000](https://doi.org/10.1007/bfb0103751), *Variational Methods for Problems from Plasticity Theory and for Generalized Newtonian Fluids*


### Orthotropic Linear Elasticity, Voigt Isomorphism, and Sylvester Positive Definiteness

`PaperLib.Analysis.Elasticity.Orthotropic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Elasticity/Orthotropic.lean) · 105 public theorems · 24 definitions · 1,047 lines

Three-dimensional Voigt representation of symmetric second-order and fourth-order elasticity tensors, dimension-generic Hooke stored-energy calculus and Saint-Venant compatibility, cylindrical-to-Cartesian frame rotations with quantitative thin-wedge bounds, orthotropic symmetry reduction via $180^\circ$ principal-axis rotations, twelve-parameter engineering compliance and stiffness inversion, and the $3 \times 3$ Sylvester positive-definiteness criterion for orthotropic block-diagonal Voigt matrices.

**Main declarations**

- `Elasticity.SymmMatrix3`, `Elasticity.mem_symmMatrix3_iff`, `Elasticity.voigtIdx`, `Elasticity.voigtMult`, `Elasticity.voigtVec`, `Elasticity.voigtToMatrix`, `Elasticity.isSymm_voigtToMatrix`, `Elasticity.voigtVec_voigtToMatrix`, `Elasticity.voigtToMatrix_voigtVec`, `Elasticity.voigtLinearEquiv`, `Elasticity.frobenius_inner_eq_voigt_sum`.
- `Elasticity.IsHookeTensor`, `Elasticity.hookeStoredEnergy`, `Elasticity.frobenius_inner_applyMatrix_comm`, `Elasticity.applyMatrix_isSymm`, `Elasticity.hookeStoredEnergy_smul`, `Elasticity.hasDerivAt_hookeStoredEnergy`, `Elasticity.voigtMatrixOfTensor`, `Elasticity.voigtMatrixOfTensor_isSymm`, `Elasticity.voigtVec_applyMatrix`, `Elasticity.hookeStoredEnergy_eq_voigt_quad`.
- `Elasticity.saintVenantCompatibility`, `Elasticity.saintVenantCompatibility_eq_zero_of_symm_hessian`, `Elasticity.metricCauchyStrain`, `Elasticity.metricCauchyStrain_rightCauchyGreen_eq_greenStVenant`.
- `Elasticity.cylToCartMatrix`, `Elasticity.cylToCartMatrix_zero`, `Elasticity.cylToCartMatrix_mul_transpose`, `Elasticity.cylToCartMatrix_transpose_mul`, `Elasticity.det_cylToCartMatrix`, `Elasticity.abs_cos_sub_one_le`, `Elasticity.frobenius_norm_sq_cylToCartMatrix_sub_one`, `Elasticity.frobenius_norm_cylToCartMatrix_sub_one_le`, `Elasticity.rotateFourthOrderTensor`, `Elasticity.isHookeTensor_rotateFourthOrderTensor`, `Elasticity.rotateFourthOrderTensor_one`.
- `Elasticity.rot180Axis`, `Elasticity.det_rot180Axis`, `Elasticity.rot180Axis_mul_self`, `Elasticity.orthotropicBlockMatrix`, `Elasticity.IsOrthotropicVoigtMatrix`, `Elasticity.isOrthotropicVoigtMatrix_iff_exists_block`, `Elasticity.isOrthotropicVoigtMatrix_voigtMatrixOfTensor_of_rot180`.
- `Elasticity.OrthotropicModuli`, `Elasticity.OrthotropicModuli.SatisfiesCompatibility`, `Elasticity.OrthotropicModuli.normalComplianceBlock`, `Elasticity.OrthotropicModuli.complianceMatrix`, `Elasticity.OrthotropicModuli.normalComplianceBlock_isSymm_iff`, `Elasticity.OrthotropicModuli.complianceMatrix_mulVec_uniaxialR`, `Elasticity.OrthotropicModuli.complianceMatrix_mulVec_pureShearRTheta`, `Elasticity.OrthotropicModuli.normalComplianceDet`, `Elasticity.OrthotropicModuli.normalComplianceDet_eq`, `Elasticity.OrthotropicModuli.normalStiffnessBlock`, `Elasticity.OrthotropicModuli.stiffnessMatrix`, `Elasticity.OrthotropicModuli.complianceMatrix_mul_stiffnessMatrix`, `Elasticity.OrthotropicModuli.stiffnessMatrix_mul_complianceMatrix`.
- `Elasticity.IsSylvesterPosDef3`, `Elasticity.IsSylvesterPosDef3.posDef`, `Elasticity.posDef_iff_isSylvesterPosDef3`, `Elasticity.posDef_orthotropicBlockMatrix_iff`, and nontrivial non-vacuity and sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for orthotropic three-dimensional elasticity, Voigt representations, and Sylvester positivity. (105 declarations; Walpole 1984; Cheng & Reddy 2002)

**Sources**: [Walpole 1984](https://doi.org/10.1098/rspa.1984.0008), *Fourth-rank tensors of the thirty-two crystal classes: multiplication tables*; [Cheng & Reddy 2002](https://doi.org/10.1098/rspa.2001.0934), *Octet formalism for Kirchhoff anisotropic plates*; [Muskhelishvili 1977](https://doi.org/10.1007/978-94-017-3034-1), *Some Basic Problems of the Mathematical Theory of Elasticity*; [Aghalovyan & Prikazchikov 2013](https://doi.org/10.1142/9048), *Asymptotic Theory of Anisotropic Plates and Shells*


### Planar Verchery Polar Representation for Second- and Fourth-Order Elasticity Tensors

`PaperLib.Analysis.Elasticity.PlanarPolar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Elasticity/PlanarPolar.lean) · 50 public theorems · 8 definitions · 624 lines

Paper-independent two-dimensional polar (Verchery–Vannucci) parametrization for symmetric second-rank planar tensors (`Matrix (Fin 2) (Fin 2) ℝ`) and planar fourth-order Hooke tensors (`Elasticity.FourthOrderTensor (Fin 2)`): Mohr-circle components, polar tensor invariants, frame-rotation equivariance under planar rotations (`Real.cos`/`Real.sin`), closed-form elastic symmetries (ordinary orthotropy, $R_0$-orthotropy, square symmetry, isotropy), and exact double contraction identities.

**Main declarations**

- `Elasticity.polarRotMatrix2`: planar frame-rotation matrix $Q(\theta)$ on `Fin 2`.
- `Elasticity.polarSymmMatrix2`: Mohr-circle representation of a symmetric `2 × 2` real tensor from polar parameters $(T, R, \Phi)$ at frame angle $\theta$.
- `Elasticity.polarSymmMatrix2_isSymm`, `Elasticity.polarSymmMatrix2_rotate`, `Elasticity.exists_polarSymmMatrix2`: symmetry, rotation equivariance, and surjectivity onto symmetric `2 × 2` real matrices.
- `Elasticity.polarFourthOrder`: Verchery polar representation of a planar fourth-order elasticity tensor from $(T_0, T_1, R_0, R_1, \Phi_0, \Phi_1)$ at frame angle $\theta$.
- `Elasticity.polarFourthOrder_isHookeTensor`, `Elasticity.eq_of_isHookeTensor_fin2`, `Elasticity.polarFourthOrder_rotate`, `Elasticity.exists_polarFourthOrder`, `Elasticity.polarFourthOrder_eq_isotropicElasticity_of_R_zero`: Hooke symmetry, equivariance, surjectivity onto planar Hooke tensors, and bridge to `Elasticity.isotropicElasticity`.
- `Elasticity.IsOrdinaryOrthotropic`, `Elasticity.IsR0Orthotropic`, `Elasticity.IsSquareSymmetric`, `Elasticity.IsPlanarIsotropic`: polar elastic symmetry classes.
- `Elasticity.frobenius_inner_polarSymmMatrix2_applyMatrix_polarFourthOrder`, `Elasticity.hookeStoredEnergy_polarFourthOrder`: exact closed-form contraction `L₁ : T : L₂` and stored energy in polar parameters, plus non-vacuity and sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for planar polar coordinate representation of two-dimensional elasticity tensors. (50 declarations; Walpole 1984; Cheng & Reddy 2002)

**Sources**: [Walpole 1984](https://doi.org/10.1098/rspa.1984.0008), *Fourth-rank tensors of the thirty-two crystal classes: multiplication tables*; [Cheng & Reddy 2002](https://doi.org/10.1098/rspa.2001.0934), *Octet formalism for Kirchhoff anisotropic plates*; [Muskhelishvili 1977](https://doi.org/10.1007/978-94-017-3034-1), *Some Basic Problems of the Mathematical Theory of Elasticity*; [Hackbusch 2012](https://doi.org/10.1007/978-3-642-28027-6), *Tensor Spaces and Numerical Tensor Calculus*


### Two-Dimensional Voigt Isomorphism and Orthotropic Plane-Stress Elasticity

`PaperLib.Analysis.Elasticity.PlaneStress` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Elasticity/PlaneStress.lean) · 81 public theorems · 15 definitions · 750 lines

Two-dimensional Voigt representation of symmetric `2 × 2` tensors and fourth-order elasticity tensors, together with two-dimensional orthotropic plane-stress compliance and stiffness inversion, Maxwell–Betti reciprocity, and the exact Sylvester positive-definiteness domain.

**Main declarations**

- `Elasticity.PlaneSymmMatrix2`, `Elasticity.mem_planeSymmMatrix2_iff`, `Elasticity.voigtIdx2`, `Elasticity.voigtMult2`, `Elasticity.voigtVec2`, `Elasticity.voigtEngStrainVec2`, `Elasticity.voigtToMatrix2`, `Elasticity.isSymm_voigtToMatrix2`, `Elasticity.voigtEngToMatrix2`, `Elasticity.isSymm_voigtEngToMatrix2`, `Elasticity.voigtLinearEquiv2`, `Elasticity.voigtEngLinearEquiv2`, `Elasticity.frobenius_inner_eq_voigt2_sum`, `Elasticity.frobenius_inner_eq_voigt2_dot_eng`, `Elasticity.voigtMatrixOfTensor2`, `Elasticity.voigtMatrixOfTensor2_isSymm`, `Elasticity.voigtVec2_applyMatrix`, `Elasticity.voigtVec2_applyMatrix_eq_mulVec`, `Elasticity.hookeStoredEnergy_eq_voigt2_quad`, `Elasticity.hookeStoredEnergy_eq_voigt2_eng_quad`, `Elasticity.hookeStoredEnergy_pos_of_posDef_voigtMatrixOfTensor2`.
- `Elasticity.Orthotropic2DModuli`, `Elasticity.Orthotropic2DModuli.ofPlaneParam`, `Elasticity.Orthotropic2DModuli.SatisfiesReciprocity`, `Elasticity.Orthotropic2DModuli.satisfiesReciprocity_ofPlaneParam`, `Elasticity.Orthotropic2DModuli.planeStressCompliance`, `Elasticity.Orthotropic2DModuli.planeStressStiffness`, `Elasticity.Orthotropic2DModuli.planeStressCompliance_isSymm_iff`, `Elasticity.Orthotropic2DModuli.planeStressStiffness_isSymm_iff`, `Elasticity.Orthotropic2DModuli.planeStressStiffness_isSymm_iff_reciprocity`, `Elasticity.Orthotropic2DModuli.planeStressCompliance_mulVec_uniaxial1`, `Elasticity.Orthotropic2DModuli.planeStressCompliance_mulVec_pureShear`, `Elasticity.Orthotropic2DModuli.planeStressCompliance_mul_planeStressStiffness`, `Elasticity.Orthotropic2DModuli.planeStressStiffness_mul_planeStressCompliance`, `Elasticity.Orthotropic2DModuli.posDef_planeStressCompliance_iff_full`, `Elasticity.Orthotropic2DModuli.posDef_planeStressCompliance_iff`, `Elasticity.Orthotropic2DModuli.posDef_planeStressStiffness_iff_full`, `Elasticity.Orthotropic2DModuli.posDef_planeStressStiffness_iff`, `Elasticity.Orthotropic2DModuli.posDef_planeStressCompliance_iff_posDef_planeStressStiffness`.
- `Elasticity.exists_orthotropic2DModuli_compatible_posDef`, `Elasticity.exists_orthotropic2DModuli_not_reciprocity`, `Elasticity.exists_orthotropic2DModuli_not_posDef_of_poisson_bound`.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for two-dimensional Voigt isomorphism and orthotropic plane-stress constitutive matrices. (81 declarations; Walpole 1984; Cheng & Reddy 2002)

**Sources**: [Walpole 1984](https://doi.org/10.1098/rspa.1984.0008), *Fourth-rank tensors of the thirty-two crystal classes: multiplication tables*; [Cheng & Reddy 2002](https://doi.org/10.1098/rspa.2001.0934), *Octet formalism for Kirchhoff anisotropic plates*; [Muskhelishvili 1977](https://doi.org/10.1007/978-94-017-3034-1), *Some Basic Problems of the Mathematical Theory of Elasticity*; [Aghalovyan & Prikazchikov 2013](https://doi.org/10.1142/9048), *Asymptotic Theory of Anisotropic Plates and Shells*


### Curvilinear Plane-Stress Hooke Tensors, Static Condensation, and Congruence

`PaperLib.Analysis.Elasticity.PlaneStressHooke` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Elasticity/PlaneStressHooke.lean) · 67 public theorems · 6 definitions · 1,182 lines

Reusable continuum elasticity infrastructure for curvilinear 3D-to-2D plane-stress constitutive laws:

1. **3D block shell metric** (`Elasticity.blockShellMetric3`): embeds a `2 × 2` surface metric or inverse metric tensor `g` as a `3 × 3` block-diagonal shell tensor with normal entry `1`, preserving symmetry, determinant, multiplication, inversion (when `g.det ≠ 0`), positive semidefiniteness, and positive definiteness.
2. **Curvilinear isotropic Lamé tensor and plane-stress static condensation** (`Elasticity.lameTensor`): dimension-generic curvilinear isotropic fourth-order elasticity tensor, minor/major Hooke symmetries when `gInv` is symmetric, matrix contraction identity, metric-congruence pushforward, exact 3D-to-2D plane-stress static condensation under `lam = 2 * μ * ν / (1 - 2 * ν)`, upper-left `2 × 2` block reduction to `planeStressTensor`, and stored-energy invariance.
3. **2D curvilinear plane-stress Hooke tensor** (`Elasticity.planeStressTensor`, `Elasticity.planeStressTensorRaw`): Hooke symmetry, equivalence with the unsymmetrized raw form on symmetric strains and quadruple outer contractions, Walpole identification at `gInv = 1`, general metric-congruence pushforward under `rotateFourthOrderTensor`, and coercivity / strict positive definiteness when `gInv.PosDef`, `0 < μ`, `-1 < ν`, and `ν < 1`.
4. **Non-vacuity and sharpness witnesses**: standard Euclidean `(1, 1, 1/3)` witness, non-orthogonal metric `!![2, 1; 1, 1]` congruence and coercivity witness, negative coercivity sharpness at `ν = -2` (and boundary `ν = -1`), and singular-metric inverse guard witness.

**Main declarations**

- `Elasticity.blockShellMetric3`, `Elasticity.blockShellMetric3_def`, `Elasticity.blockShellMetric3_apply`, `Elasticity.blockShellMetric3_apply_castSucc`, `Elasticity.blockShellMetric3_apply_castSucc_two`, `Elasticity.blockShellMetric3_apply_two_castSucc`, `Elasticity.blockShellMetric3_apply_two_two`, `Elasticity.blockShellMetric3_one`, `Elasticity.blockShellMetric3_isSymm_iff`, `Elasticity.blockShellMetric3_isSymm`, `Elasticity.blockShellMetric3_det`, `Elasticity.blockShellMetric3_mul`, `Elasticity.blockShellMetric3_inv`, `Elasticity.blockShellMetric3_posDef_iff`.
- `Elasticity.lameTensor`, `Elasticity.lameTensor_def`, `Elasticity.lameTensor_apply`, `Elasticity.hasMinorSymm_lameTensor`, `Elasticity.hasMajorSymm_lameTensor`, `Elasticity.isHookeTensor_lameTensor`, `Elasticity.applyMatrix_lameTensor`, `Elasticity.lameTensor_congruence`.
- `Elasticity.planeStressTensor`, `Elasticity.planeStressTensor_def`, `Elasticity.planeStressTensor_apply`, `Elasticity.planeStressTensorRaw`, `Elasticity.planeStressTensorRaw_def`, `Elasticity.planeStressTensorRaw_apply`, `Elasticity.hasMinorSymm_planeStressTensor`, `Elasticity.hasMajorSymm_planeStressTensor`, `Elasticity.isHookeTensor_planeStressTensor`, `Elasticity.applyMatrix_planeStressTensor`, `Elasticity.applyMatrix_planeStressTensor_eq_raw`, `Elasticity.quadContract_outerProd_planeStressTensor_eq_raw`.
- `Elasticity.applyMatrix_lameTensor_blockShellMetric3_two_two_eq_zero_iff`, `Elasticity.planeStress_staticCondensation_iff`, `Elasticity.condense_lameTensor_eq_planeStressTensor`, `Elasticity.condense_lameTensor_hookeStoredEnergy`.
- `Elasticity.planeStressTensor_congruence`, `Elasticity.planeStressTensorRaw_congruence`, `Elasticity.applyMatrix_rotateFourthOrderTensor`, `Elasticity.frobenius_inner_mul_transpose_left`, `Elasticity.inner_applyMatrix_rotateFourthOrderTensor`, `Elasticity.inner_applyMatrix_planeStressTensor_nonneg`, `Elasticity.inner_applyMatrix_planeStressTensor_pos`, `Elasticity.nonOrthogMetric2`, `Elasticity.planeStressEuclideanWitness_pos`, `Elasticity.planeStressNonOrthogWitness_pos`, `Elasticity.planeStress_coercivity_sharp_neg_two`.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for curvilinear plane-stress Hooke tensors, static condensation, and congruence. (67 declarations; Cheng & Reddy 2002; Friedrichs 1947)

**Sources**: [Cheng & Reddy 2002](https://doi.org/10.1098/rspa.2001.0934), *Octet formalism for Kirchhoff anisotropic plates*; [Friedrichs 1947](https://doi.org/10.2307/1969180), *On the Boundary-Value Problems of the Theory of Elasticity and Korn's Inequality*; [Aghalovyan & Prikazchikov 2013](https://doi.org/10.1142/9048), *Asymptotic Theory of Anisotropic Plates and Shells*; [Muskhelishvili 1977](https://doi.org/10.1007/978-94-017-3034-1), *Some Basic Problems of the Mathematical Theory of Elasticity*


### Two-Dimensional Voigt Elasticity, Frame Rotations, and Plane-Stress Isotropy

`PaperLib.Analysis.Elasticity.PlaneVoigt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Elasticity/PlaneVoigt.lean) · 121 public theorems · 17 definitions · 1,202 lines

Two-dimensional Voigt representation of symmetric `2 × 2` stress and strain tensors in planar linear elasticity, exact Reuter conjugation and transpose-negation duality between the stress and engineering-strain rotation matrices $T_\sigma(\theta)$ and $T_\varepsilon(\theta)$, stiffness and compliance frame-rotation actions preserving symmetry, positive (semi)definiteness, and determinant, orthotropic Voigt positive (semi)definiteness criteria, exact rotational-invariance characterizations of orthotropic stiffness and compliance tensors, and isotropic plane-stress elasticity tensors with non-vacuity and sharpness witnesses.

**Main declarations**

- `Elasticity.SymmMatrix2`, `Elasticity.mem_symmMatrix2_iff`, `Elasticity.voigtStress2`, `Elasticity.voigtStrain2`, `Elasticity.ofVoigtStress2`, `Elasticity.ofVoigtStrain2`, `Elasticity.voigtStress2LinearEquiv`, `Elasticity.voigtStrain2LinearEquiv`, `Elasticity.frobenius_inner_eq_voigt2_dotProduct`.
- `Elasticity.rot2D`, `Elasticity.rot2D_zero`, `Elasticity.rot2D_mul`, `Elasticity.rot2D_transpose`, `Elasticity.rot2D_mul_transpose`, `Elasticity.rot2D_transpose_mul`, `Elasticity.det_rot2D`.
- `Elasticity.reuterMatrix2D`, `Elasticity.reuterMatrix2DInv`, `Elasticity.reuterMatrix2D_mul_inv`, `Elasticity.reuterMatrix2DInv_mul`, `Elasticity.voigtStressRot2D`, `Elasticity.voigtStrainRot2D`, `Elasticity.voigtStrainRot2D_eq_reuter_conj`, `Elasticity.voigtStrainRot2D_eq_transpose_neg`, `Elasticity.voigtStressRot2D_eq_transpose_neg`, `Elasticity.voigtStressRot2D_mul`, `Elasticity.voigtStrainRot2D_mul`, `Elasticity.det_voigtStressRot2D`, `Elasticity.det_voigtStrainRot2D`, `Elasticity.isUnit_voigtStressRot2D`, `Elasticity.isUnit_voigtStrainRot2D`, `Elasticity.voigtStress2_rot2D_conj`, `Elasticity.voigtStrain2_rot2D_conj`.
- `Elasticity.rotateStiffness2D`, `Elasticity.rotateCompliance2D`, `Elasticity.rotateStiffness2D_eq_stressRot`, `Elasticity.rotateStiffness2D_add`, `Elasticity.rotateCompliance2D_add`, `Elasticity.rotateStiffness2D_mul_rotateCompliance2D`, and preservation of symmetry, positive semidefiniteness, positive definiteness, and determinant.
- `Elasticity.orthotropicVoigt2D`, `Elasticity.posDef_orthotropicVoigt2D_iff`, `Elasticity.posSemidef_orthotropicVoigt2D_iff`, `Elasticity.rotateStiffness2D_orthotropicVoigt2D_pi_div_two`, `Elasticity.rotateCompliance2D_orthotropicVoigt2D_pi_div_two`, `Elasticity.forall_rotateStiffness2D_orthotropicVoigt2D_iff`, `Elasticity.forall_rotateCompliance2D_orthotropicVoigt2D_iff`.
- `Elasticity.planeStressStiffness2D`, `Elasticity.planeStressCompliance2D`, `Elasticity.planeStressStiffness2D_mul_compliance`, `Elasticity.posDef_planeStressStiffness2D_iff`, `Elasticity.rotateStiffness2D_planeStressStiffness2D`, `Elasticity.rotateCompliance2D_planeStressCompliance2D`, and concrete isotropy, anisotropy, and stiffness-vs-compliance rotation sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for two-dimensional Voigt elasticity, frame rotations, and plane-stress isotropy. (121 declarations; Walpole 1984; Toupin 1965)

**Sources**: [Walpole 1984](https://doi.org/10.1098/rspa.1984.0008), *Fourth-rank tensors of the thirty-two crystal classes: multiplication tables*; [Toupin 1965](https://doi.org/10.1007/bf00282253), *Saint-Venant's Principle*; [Muskhelishvili 1977](https://doi.org/10.1007/978-94-017-3034-1), *Some Basic Problems of the Mathematical Theory of Elasticity*; [Aghalovyan & Prikazchikov 2013](https://doi.org/10.1142/9048), *Asymptotic Theory of Anisotropic Plates and Shells*


### Continuum Poromechanics: Tensor Divergence, Anisotropic Biot–Skempton Theory, and Return Mapping

`PaperLib.Analysis.Elasticity.Poromechanics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Elasticity/Poromechanics.lean) · 56 public theorems · 12 definitions · 776 lines

Dimension-generic continuum poromechanics infrastructure over finite-dimensional Euclidean spaces `EuclideanSpace ℝ ι` and matrix spaces `Matrix ι ι ℝ` equipped with `Matrix.Norms.Frobenius` and `Matrix.infinitesimalStrain`:

1. Symmetric–skew Frobenius orthogonality, Euclidean vector divergence (`Elasticity.vectorDiv`), row-wise second-order tensor divergence (`Elasticity.tensorDiv`), the pointwise divergence product rule, and Bochner set-integral integration-by-parts identities.
2. Anisotropic Biot–Skempton linear poroelasticity (`Elasticity.IsAnisotropicBiot`), constitutive equivalence between Biot stress–strain and Skempton strain–fluid-content formulations, frozen-pressure stiffness and stress identities, and `[Nontrivial]` `Fin 3` witnesses.
3. Elastoplastic Karush–Kuhn–Tucker complementarity (`Elasticity.IsKuhnTuckerPlastic`), strict plastic complementarity (`Elasticity.IsStrictPlasticComplementarity`) with neutral-loading separation, two-branch return mapping (`Elasticity.returnMapStress`, `Elasticity.returnMapMultiplier`), and witnesses on `ℝ` and `Matrix (Fin 3) (Fin 3) ℝ`.

**Main declarations**

- `Elasticity.frobenius_inner_symm_skew`, `Elasticity.frobenius_inner_eq_infinitesimalStrain`, `Elasticity.vectorDiv`, `Elasticity.vectorDiv_eq_sum_fderiv`, `Elasticity.tensorDiv`, `Elasticity.vectorDiv_toEuclideanLin_transpose`, `Elasticity.vectorDiv_toEuclideanLin_of_isSymm`, `Elasticity.vectorDiv_toEuclideanLin_eq_infinitesimalStrain`, `Elasticity.integral_tensorDiv_inner_eq_transpose`, `Elasticity.integral_tensorDiv_inner_eq`, `Elasticity.integral_tensorDiv_inner_eq_infinitesimalStrain`.
- `Elasticity.IsAnisotropicBiot`, `Elasticity.isAnisotropicBiot_iff`, `Elasticity.IsAnisotropicBiot.compliance_nonneg`, `Elasticity.IsAnisotropicBiot.compliance_eq_zero_iff`, `Elasticity.IsAnisotropicBiot.stiffness_selfAdjoint`, `Elasticity.poroelasticStress`, `Elasticity.invPoroelasticStrain`, `Elasticity.skemptonStrain`, `Elasticity.fluidContentBiot`, `Elasticity.fluidContentSkempton`, `Elasticity.poroelasticStress_eq_iff_invPoroelasticStrain`, `Elasticity.invPoroelasticStrain_eq_skemptonStrain`, `Elasticity.poroelasticStress_eq_iff_skemptonStrain`, `Elasticity.frobenius_inner_biot_compliance`, `Elasticity.fluidContentBiot_eq_fluidContentSkempton`, `Elasticity.fluidContentBiot_eq_fluidContentSkempton_of_stress`, `Elasticity.stiffness_skempton_eq_biot`, `Elasticity.poroelasticStress_skemptonStrain`, `Elasticity.frozenPressure_skempton_stiffness_eq`, `Elasticity.frozenPressure_skempton_stress_eq`, `Elasticity.exists_isAnisotropicBiot_fin_three`, `Elasticity.exists_not_isAnisotropicBiot_fin_three`.
- `Elasticity.IsKuhnTuckerPlastic`, `Elasticity.IsStrictPlasticComplementarity`, `Elasticity.isStrictPlasticComplementarity_of_iff`, `Elasticity.IsStrictPlasticComplementarity.toKuhnTucker`, `Elasticity.isKuhnTuckerPlastic_zero_zero`, `Elasticity.not_isStrictPlasticComplementarity_zero_zero`, `Elasticity.returnMapStress`, `Elasticity.returnMapMultiplier`, `Elasticity.yield_returnMapStress_nonpos`, `Elasticity.isKuhnTuckerPlastic_returnMap`, `Elasticity.isStrictPlasticComplementarity_returnMap`, `Elasticity.returnMapMultiplier_smul_eq_zero_of_yield_nonpos`, `Elasticity.frobenius_inner_returnMap_eq_zero_of_yield_nonpos`, `Elasticity.exists_returnMap_real_witness`, `Elasticity.exists_not_isKuhnTuckerPlastic_real`, `Elasticity.exists_returnMap_matrix_fin_three_witness`.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for continuum poromechanics, anisotropic Biot-Skempton theory, and return mapping. (56 declarations; Sherwood 1993; Altay & Dökmeci 1998; Badia, Quaini & Quarteroni 2009)

**Sources**: [Sherwood 1993](https://doi.org/10.1098/rspa.1993.0021), *Biot poroelasticity of a chemically active shale*; [Altay & Dökmeci 1998](https://doi.org/10.1007/pl00001489), *A uniqueness theorem in Biot's poroelasticity theory*; [Badia, Quaini & Quarteroni 2009](https://doi.org/10.1016/j.jcp.2009.07.019), *Coupling Biot and Navier–Stokes equations for modelling fluid–poroelastic media interaction*; [Temam & Miranville 2005](https://doi.org/10.1017/cbo9780511755422), *Mathematical Modeling in Continuum Mechanics*; [Ionescu & Sofonea 1993](https://doi.org/10.1093/oso/9780198535904.001.0001), *Functional and Numerical Methods in Viscoplasticity*


### General Stress Divergence Integration by Parts and Infinitesimal Rigid Motion Rigidity

`PaperLib.Analysis.Elasticity.RigidMotion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Elasticity/RigidMotion.lean) · 20 public theorems · 0 definitions · 891 lines

Reusable mathematical infrastructure in `Elasticity` for general (possibly non-symmetric) matrix-field divergence integration by parts on bounded sets of locally finite perimeter, Euclidean ball finite perimeter, and infinitesimal rigid-motion kernel rigidity (Liouville / Killing theorem):

1. **General matrix-field divergence integration by parts**: pointwise divergence identity `Elasticity.spatialDiv_apply_transpose_toEuclideanLin` for any entrywise differentiable matrix field `σ` and differentiable vector field `v`, De Giorgi– Gauss–Green integration by parts `Elasticity.neg_integral_inner_divMatrix_eq_integral_inner_gradMatrix` without symmetry assumptions on `σ`, and mixed-boundary partition vanishing `Elasticity.integral_reducedBoundary_eq_zero_of_partition` / `Elasticity.neg_integral_inner_divMatrix_eq_integral_inner_gradMatrix_of_partition`.
2. **Euclidean ball finite perimeter**: `Elasticity.hasLocallyFinitePerimeterOn_ball` showing every open ball `Metric.ball c R` (`0 < R`) in a finite-dimensional real inner product space has locally finite perimeter on `⊤`.
3. **Infinitesimal rigid motion rigidity (Liouville / Korn kernel theorem)**: vanishing of all second partial derivatives `Elasticity.partialDeriv_partialDeriv_eq_zero_of_symmGrad_eq_zero`, affine skew-symmetric representation on connected open sets `Elasticity.exists_affine_skew_of_symmGrad_eq_zero` and up to the closure `Elasticity.exists_affine_skew_of_symmGrad_eq_zero_closure`, bridges to `EuclideanGeometry.IsInfinitesimalRigidMotion` (`Elasticity.isSkewSymmetricLinearMap_toEuclideanLin_of_transpose_eq_neg`, `Elasticity.isInfinitesimalRigidMotion_of_skew_affine`, `Elasticity.exists_isInfinitesimalRigidMotion_eqOn_of_symmGrad_eq_zero`), codimension-one skew-matrix vanishing `Elasticity.skew_matrix_eq_zero_of_mulVec_eq_zero_on_codim_le_one`, affinely independent point uniqueness `Elasticity.affine_skew_eq_zero_of_eq_zero_affineIndependent` and `Elasticity.eq_zero_of_symmGrad_eq_zero_of_affineIndependent`, and existence of `d` affinely independent points on any nonempty open sphere patch `Elasticity.exists_affineIndependent_of_nonempty_open_sphere` together with ball uniqueness `Elasticity.eq_zero_of_symmGrad_eq_zero_on_ball_of_open_sphere`.
4. **Nontrivial `Fin 2` and `Fin 3` witnesses**: nontrivial planar spin field `Elasticity.planarRigidRotation_symmGrad_eq_zero_and_gradMatrix_ne_zero`, ball open-sphere uniqueness witnesses `Elasticity.ball_fin_two_open_sphere_uniqueness` and `Elasticity.ball_fin_three_open_sphere_uniqueness`, and 3D `z`-axis sharpness counterexample `Elasticity.rigidRotation_fin_three_vanishes_on_zAxis_ne_zero`.

**Main declarations**

- `Elasticity.spatialDiv_apply_transpose_toEuclideanLin`, `Elasticity.neg_integral_inner_divMatrix_eq_integral_inner_gradMatrix`, `Elasticity.integral_reducedBoundary_eq_zero_of_partition`, `Elasticity.neg_integral_inner_divMatrix_eq_integral_inner_gradMatrix_of_partition`.
- `Elasticity.hasLocallyFinitePerimeterOn_ball`.
- `Elasticity.partialDeriv_partialDeriv_eq_zero_of_symmGrad_eq_zero`, `Elasticity.exists_affine_skew_of_symmGrad_eq_zero`, `Elasticity.exists_affine_skew_of_symmGrad_eq_zero_closure`, `Elasticity.isSkewSymmetricLinearMap_toEuclideanLin_of_transpose_eq_neg`, `Elasticity.isInfinitesimalRigidMotion_of_skew_affine`, `Elasticity.exists_isInfinitesimalRigidMotion_eqOn_of_symmGrad_eq_zero`, `Elasticity.skew_matrix_eq_zero_of_mulVec_eq_zero_on_codim_le_one`, `Elasticity.affine_skew_eq_zero_of_eq_zero_affineIndependent`, `Elasticity.eq_zero_of_symmGrad_eq_zero_of_affineIndependent`, `Elasticity.exists_affineIndependent_of_nonempty_open_sphere`, `Elasticity.eq_zero_of_symmGrad_eq_zero_on_ball_of_open_sphere`.
- `Elasticity.planarRigidRotation_symmGrad_eq_zero_and_gradMatrix_ne_zero`, `Elasticity.ball_fin_two_open_sphere_uniqueness`, `Elasticity.ball_fin_three_open_sphere_uniqueness`, `Elasticity.rigidRotation_fin_three_vanishes_on_zAxis_ne_zero`.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for stress-divergence integration by parts and infinitesimal rigid-motion kernel characterization. (20 declarations; Friedrichs 1947; Nitsche 1981; Toupin 1965)

**Sources**: [Friedrichs 1947](https://doi.org/10.2307/1969180), *On the Boundary-Value Problems of the Theory of Elasticity and Korn's Inequality*; [Nitsche 1981](https://doi.org/10.1051/m2an/1981150302371), *On Korn's second inequality*; [Toupin 1965](https://doi.org/10.1007/bf00282253), *Saint-Venant's Principle*; [Knops & Payne 1971](https://doi.org/10.1007/978-3-642-65101-4), *Uniqueness Theorems in Linear Elasticity*; [Temam & Miranville 2005](https://doi.org/10.1017/cbo9780511755422), *Mathematical Modeling in Continuum Mechanics*


### Fourth-Order Elasticity Tensor Inversion, Coercivity, and Ellipticity

`PaperLib.Analysis.Elasticity.TensorCompliance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Elasticity/TensorCompliance.lean) · 82 public theorems · 12 definitions · 1,180 lines

Flags: 1 formalization caveat

Dimension-generic symmetric-subspace elasticity infrastructure on `Matrix ι ι ℝ` equipped with `Matrix.Norms.Frobenius` and `Matrix.infinitesimalStrain`:

1. **Symmetric and skew-symmetric matrix submodules**: `Elasticity.SymmMatrixSubmodule`, `Elasticity.SkewMatrixSubmodule`, membership characterizations, strain/rotation membership, and Frobenius orthogonality `Elasticity.frobenius_inner_mem_symmMatrix_skewMatrix`.
2. **Fourth-order major transpose (`Elasticity.tensorTranspose`)**: involutivity, characterization of `HasMajorSymm`, preservation of `HasMinorSymm`, linearity, composition reversal, Frobenius adjointness `Elasticity.frobenius_inner_applyMatrix_eq_tensorTranspose`, and minor-symmetry action properties.
3. **Symmetric-subspace operators, invertibility, and compliance inversion**: `Elasticity.symmLinearMap`, `Elasticity.IsSymmInvertible` with bijectivity and injectivity equivalences, `Elasticity.tensorInv` with uniqueness, involutivity, transpose/composition/major symmetry laws, and comparison-medium conjugation identities (`Elasticity.isSymmInvertible_conj`, `Elasticity.tensorInv_conj`, `Elasticity.tensorComp_left_tensorInv_conj_transpose`, `Elasticity.tensorComp_left_tensorInv_conj`, `Elasticity.tensorComp_tensorInv_conj_transpose`).
4. **Symmetric positive definiteness (`Elasticity.IsSymmPosDef`)**: nonnegativity and kernel characterization, positive coercivity via compactness of the symmetric Frobenius unit sphere (`Elasticity.IsSymmPosDef.exists_pos_coercive`), invertibility, transpose/inverse/conjugation permanence, and isotropic elasticity positivity (`Elasticity.isSymmPosDef_isotropicElasticity`).
5. **Rank-one matrices and Legendre–Hadamard ellipticity**: `Elasticity.rankOneMatrix`, rank-one quadratic identity `Elasticity.dotProduct_mulVec_acousticTensor_rankOneMatrix`, ellipticity without major symmetry (`Elasticity.dotProduct_mulVec_acousticTensor_pos`), and `Matrix.PosDef` under major symmetry (`Elasticity.posDef_acousticTensor_of_isSymmPosDef`).
6. **Nontrivial `Fin 2` and `Fin 3` witnesses**: non-major-symmetric positive definite tensor and its compliance inverse, indefinite Hooke tensor, singular nonzero Hooke tensor, and 3D isotropic `IsSymmPosDef` / `PosDef` acoustic tensor witness.

**Main declarations**

- `Elasticity.SymmMatrixSubmodule`, `Elasticity.SkewMatrixSubmodule`, `Elasticity.mem_symmMatrixSubmodule_iff`, `Elasticity.mem_skewMatrixSubmodule_iff`, `Elasticity.infinitesimalStrain_mem_symmMatrix`, `Elasticity.infinitesimalRotation_mem_skewMatrix`, `Elasticity.frobenius_inner_mem_symmMatrix_skewMatrix`.
- `Elasticity.tensorTranspose`, `Elasticity.tensorTranspose_def`, `Elasticity.tensorTranspose_apply`, `Elasticity.tensorTranspose_tensorTranspose`, `Elasticity.hasMajorSymm_iff_tensorTranspose_eq`, `Elasticity.hasMinorSymm_tensorTranspose_iff`, `Elasticity.tensorTranspose_add`, `Elasticity.tensorTranspose_sub`, `Elasticity.tensorTranspose_smul`, `Elasticity.tensorTranspose_symmIdentity`, `Elasticity.tensorTranspose_tensorComp`, `Elasticity.applyMatrix_neg_left`, `Elasticity.applyMatrix_neg_right`, `Elasticity.frobenius_inner_applyMatrix_eq_tensorTranspose`, `Elasticity.applyMatrix_tensorTranspose_isSymm`, `Elasticity.applyMatrix_tensorTranspose_infinitesimalStrain`.
- `Elasticity.symmLinearMap`, `Elasticity.IsSymmInvertible`, `Elasticity.isSymmInvertible_iff`, `Elasticity.isSymmInvertible_iff_bijective`, `Elasticity.isSymmInvertible_iff_injective`, `Elasticity.tensorInv`, `Elasticity.tensorInv_def`, `Elasticity.hasMinorSymm_tensorInv`, `Elasticity.tensorComp_tensorInv`, `Elasticity.tensorComp_tensorInv_left`, `Elasticity.applyMatrix_tensorInv_applyMatrix_of_isSymm`, `Elasticity.applyMatrix_applyMatrix_tensorInv`, `Elasticity.isSymmInvertible_tensorInv`, `Elasticity.tensorInv_tensorInv`, `Elasticity.tensorInv_unique`, `Elasticity.isSymmInvertible_tensorTranspose`, `Elasticity.tensorInv_tensorTranspose`, `Elasticity.isSymmInvertible_tensorComp`, `Elasticity.tensorInv_tensorComp`, `Elasticity.hasMajorSymm_tensorInv`, `Elasticity.isSymmInvertible_isotropicTensor`, `Elasticity.tensorInv_isotropicTensor`, `Elasticity.isSymmInvertible_isotropicElasticity`, `Elasticity.tensorInv_isotropicElasticity`, `Elasticity.isSymmInvertible_conj`, `Elasticity.tensorInv_conj`, `Elasticity.tensorComp_left_tensorInv_conj_transpose`, `Elasticity.tensorComp_left_tensorInv_conj`, `Elasticity.tensorComp_tensorInv_conj_transpose`.
- `Elasticity.IsSymmPosDef`, `Elasticity.isSymmPosDef_def`, `Elasticity.isSymmPosDef_iff`, `Elasticity.IsSymmPosDef.nonneg`, `Elasticity.IsSymmPosDef.eq_zero_iff_symm`, `Elasticity.IsSymmPosDef.eq_zero_iff`, `Elasticity.IsSymmPosDef.exists_pos_coercive`, `Elasticity.IsSymmPosDef.isSymmInvertible`, `Elasticity.IsSymmPosDef.tensorTranspose`, `Elasticity.IsSymmPosDef.tensorInv`, `Elasticity.IsSymmPosDef.conj`, `Elasticity.isSymmPosDef_isotropicTensor`, `Elasticity.isSymmPosDef_isotropicElasticity`.
- `Elasticity.rankOneMatrix`, `Elasticity.dotProduct_mulVec_acousticTensor_rankOneMatrix`, `Elasticity.infinitesimalStrain_rankOneMatrix_ne_zero`, `Elasticity.dotProduct_mulVec_acousticTensor_pos`, `Elasticity.posDef_acousticTensor_of_isSymmPosDef`.
- `Elasticity.exists_isSymmPosDef_not_hasMajorSymm_fin_two`, `Elasticity.exists_hooke_not_isSymmPosDef_fin_two`, `Elasticity.exists_nonzero_hooke_not_isSymmInvertible_fin_two`, `Elasticity.exists_isSymmPosDef_posDef_acousticTensor_fin_three`.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for fourth-order elasticity tensor inversion, symmetry subspaces, coercivity, and ellipticity. (82 declarations; Walpole 1984; Friedrichs 1947)

**Sources**: [Walpole 1984](https://doi.org/10.1098/rspa.1984.0008), *Fourth-rank tensors of the thirty-two crystal classes: multiplication tables*; [Friedrichs 1947](https://doi.org/10.2307/1969180), *On the Boundary-Value Problems of the Theory of Elasticity and Korn's Inequality*; [Knops & Payne 1971](https://doi.org/10.1007/978-3-642-65101-4), *Uniqueness Theorems in Linear Elasticity*; [Hackbusch 2012](https://doi.org/10.1007/978-3-642-28027-6), *Tensor Spaces and Numerical Tensor Calculus*


### Symmetric Tensor Invariants, Acoustic Tensors, and Isotropic Frame Invariance

`PaperLib.Analysis.Elasticity.TensorInvariants` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Elasticity/TensorInvariants.lean) · 60 public theorems · 5 definitions · 760 lines

Reusable continuum-mechanics algebra built directly on `PaperLib.Analysis.Elasticity.WalpoleProjector`, `Mathlib.LinearAlgebra.UnitaryGroup`, and `Mathlib.LinearAlgebra.Matrix.PosDef`:

1. **Principal and deviatoric tensor invariants (`Elasticity.tensorInvariant1`, `Elasticity.tensorInvariant2`, `Elasticity.deviatoricInvariant2`)**:
- $I_1(A) = \mathrm{tr}(A)$,
- $I_2(A) = \frac{1}{2}(\mathrm{tr}(A)^2 - \mathrm{tr}(A^2))$,
- $J_2(A) = \frac{1}{2}\mathrm{tr}(\mathrm{dev}(A)^2)$. We establish orthogonal similarity invariance $I_1(Q A Q^\top) = I_1(A)$, $I_2(Q A Q^\top) = I_2(A)$, $J_2(Q A Q^\top) = J_2(A)$ for every $Q \in O(d)$, the exact symmetric-matrix Frobenius norm identity $J_2(A) = \frac{1}{2}\|\mathrm{dev}(A)\|_{\mathrm{F}}^2$, nonnegativity and characterization of $J_2(A) = 0$ (spherical matrices), and the exact dimension-$d$ algebraic relation $J_2(A) = \frac{d-1}{2d} I_1(A)^2 - I_2(A)$ (specializing in $d = 3$ to $J_2(A) = \frac{1}{3} I_1(A)^2 - I_2(A)$).
2. **Isotropic frame invariance**: conjugating a matrix by $Q \in O(d)$ commutes with `Elasticity.deviatoric` and with the action of every isotropic fourth-order tensor `Elasticity.isotropicTensor a b` and `Elasticity.isotropicElasticity κ μ` on symmetric matrices, and the isotropic elastic tensor `Elasticity.isotropicElasticity K G` on `Fin 3` coincides entrywise with $D_{ijkl} = G(\delta_{ik}\delta_{jl} + \delta_{il}\delta_{jk}) + (K - \frac{2}{3}G)\delta_{ij}\delta_{kl}$ (and is strictly positive definite on symmetric tensors when $K > 0$ and $G > 0$).
3. **Acoustic tensor and ellipticity / Legendre–Hadamard stability (`Elasticity.acousticTensor`)**: for any fourth-order tensor $D$ and direction vector $n \in \mathbb{R}^d$, the acoustic tensor $Q(D, n)_{ik} = \sum_{j,l} n_j D_{ijkl} n_l$, its bilinearity and rank-one quadratic form $v^\top Q(D, n) v = \langle v \otimes n, D : (v \otimes n) \rangle_{\mathrm{F}}$, symmetry under major symmetry of $D$, strict positive definiteness and positive determinant for isotropic elasticity $D = \mathcal{L}(K, G)$ with $G > 0$ and $K + \frac{d-1}{d}\cdot 2 G > 0$ (specifically $K + \frac{4}{3} G > 0$ in $d = 3$), and explicit closed-form eigenvalues on `Fin 3`.

**Main declarations**

- `Elasticity.tensorInvariant1`, `Elasticity.tensorInvariant2`, `Elasticity.deviatoricInvariant2`, `Elasticity.isSymm_conj_orthogonal`, `Elasticity.deviatoric_conj_orthogonal`, `Elasticity.tensorInvariant1_conj_orthogonal`, `Elasticity.tensorInvariant2_conj_orthogonal`, `Elasticity.deviatoricInvariant2_conj_orthogonal`, `Elasticity.deviatoricInvariant2_eq_half_frobenius_norm_sq`, `Elasticity.deviatoricInvariant2_nonneg`, `Elasticity.deviatoricInvariant2_eq_zero_iff`, `Elasticity.deviatoricInvariant2_eq_invariants`, `Elasticity.deviatoricInvariant2_fin_three_eq`, `Elasticity.deviatoricInvariant2_add_smul_one`.
- `Elasticity.applyMatrix_isotropicTensor_conj_orthogonal`, `Elasticity.applyMatrix_isotropicElasticity_conj_orthogonal`, `Elasticity.isotropicElasticity_fin_three_apply`, `Elasticity.isotropicElasticity_apply_symm_eq`, `Elasticity.frobenius_inner_isotropicElasticity_pos`.
- `Elasticity.acousticTensor`, `Elasticity.acousticTensor_apply`, `Elasticity.acousticTensor_add_left`, `Elasticity.acousticTensor_smul_left`, `Elasticity.acousticTensor_smul_right`, `Elasticity.isSymm_acousticTensor`, `Elasticity.dotProduct_mulVec_acousticTensor`, `Elasticity.acousticTensor_isotropicElasticity_apply`, `Elasticity.dotProduct_mulVec_acousticTensor_isotropicElasticity`, `Elasticity.posDef_acousticTensor_isotropicElasticity`, `Elasticity.det_acousticTensor_isotropicElasticity_pos`, `Elasticity.exists_posDef_acousticTensor_fin_three`, `Elasticity.exists_not_posDef_acousticTensor_fin_three`.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for symmetric tensor invariants, acoustic tensors, and isotropic frame invariance. (60 declarations; Truesdell 1952; Walpole 1984)

**Sources**: [Truesdell 1952](https://doi.org/10.1512/iumj.1952.1.51005), *The Mechanical Foundations of Elasticity and Fluid Dynamics*; [Walpole 1984](https://doi.org/10.1098/rspa.1984.0008), *Fourth-rank tensors of the thirty-two crystal classes: multiplication tables*; [Temam & Miranville 2005](https://doi.org/10.1017/cbo9780511755422), *Mathematical Modeling in Continuum Mechanics*; [Hackbusch 2012](https://doi.org/10.1007/978-3-642-28027-6), *Tensor Spaces and Numerical Tensor Calculus*


### Fourth-Order Tensor Sherman–Morrison Inversion

`PaperLib.Analysis.Elasticity.TensorShermanMorrison` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Elasticity/TensorShermanMorrison.lean) · 35 public theorems · 4 definitions · 475 lines

Dimension-generic major transposition, left double contraction, and rank-one Sherman–Morrison inversion for fourth-order tensors `FourthOrderTensor ι` on `Matrix ι ι ℝ` equipped with `Matrix.Norms.Frobenius`:

1. Major-index transposition `Elasticity.majorTranspose` and left double contraction `Elasticity.leftApplyMatrix`, together with Frobenius adjointness and outer-product composition identities.
2. General fourth-order rank-one update inversion `Elasticity.shermanMorrisonTensor` of `β • B + α • outerProd C D` for `tensorComp` and `applyMatrix`.
3. Symmetric-identity specialization `Elasticity.shermanMorrisonSymm` on symmetric matrices.
4. Concrete `Fin 2` non-vacuity and parameter-sharpness witnesses.

**Main declarations**

- `Elasticity.majorTranspose`, `Elasticity.leftApplyMatrix`, `Elasticity.frobenius_inner_applyMatrix_eq_leftApplyMatrix`, `Elasticity.tensorComp_left_outerProd`, `Elasticity.tensorComp_outerProd_right`.
- `Elasticity.shermanMorrisonTensor`, `Elasticity.tensorComp_shermanMorrison_right`, `Elasticity.tensorComp_shermanMorrison_left`, `Elasticity.applyMatrix_shermanMorrison_right`, `Elasticity.applyMatrix_shermanMorrison_left`.
- `Elasticity.shermanMorrisonSymm`, `Elasticity.shermanMorrisonSymm_eq_of_isSymm`, `Elasticity.tensorComp_shermanMorrisonSymm_right`, `Elasticity.tensorComp_shermanMorrisonSymm_left`, `Elasticity.applyMatrix_shermanMorrisonSymm_right`, `Elasticity.applyMatrix_shermanMorrisonSymm_left`.
- `Elasticity.shermanMorrisonSymm_fin2_witness`, `Elasticity.shermanMorrisonSymm_sharp_beta_zero_fin2`, `Elasticity.shermanMorrisonSymm_sharp_det_zero_fin2`.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for fourth-order tensor major transposition, double contractions, and Sherman-Morrison inversion. (35 declarations; Riedel 1992; Deng 2011; Walpole 1984)

**Sources**: [Riedel 1992](https://doi.org/10.1137/0613040), *A Sherman–Morrison–Woodbury Identity for Rank Augmenting Matrices with Application to Centering*; [Deng 2011](https://doi.org/10.1016/j.aml.2011.03.046), *A generalization of the Sherman–Morrison–Woodbury formula*; [Walpole 1984](https://doi.org/10.1098/rspa.1984.0008), *Fourth-rank tensors of the thirty-two crystal classes: multiplication tables*; [Hackbusch 2012](https://doi.org/10.1007/978-3-642-28027-6), *Tensor Spaces and Numerical Tensor Calculus*; [Conway 1985](https://doi.org/10.1007/978-1-4757-3828-5), *A Course in Functional Analysis*


### Walpole Projectors and Isotropic Fourth-Order Tensor Algebra

`PaperLib.Analysis.Elasticity.WalpoleProjector` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Elasticity/WalpoleProjector.lean) · 168 public theorems · 26 definitions · 1,271 lines

Flags: 2 formalization caveats

Dimension-generic symmetric/deviatoric second-order tensor algebra and Walpole fourth-order projectors $\mathcal{J}$ and $\mathcal{K}$ on `Matrix ι ι ℝ` equipped with `Matrix.Norms.Frobenius` and `Matrix.infinitesimalStrain`.

**Main declarations**

- `Elasticity.deviatoric`, `Elasticity.trace_deviatoric`, `Elasticity.isSymm_deviatoric`, `Elasticity.deviatoric_deviatoric`, `Elasticity.frobenius_inner_one_deviatoric`, `Elasticity.frobenius_norm_sq_eq_trace_add_deviatoric`.
- `Elasticity.FourthOrderTensor`, `Elasticity.applyMatrix`, `Elasticity.tensorComp`, `Elasticity.quadContract`, `Elasticity.outerProd`, `Elasticity.trace23`, `Elasticity.HasMinorSymm`, `Elasticity.HasMajorSymm`.
- `Elasticity.symmIdentity`, `Elasticity.sphericalProjector`, `Elasticity.deviatoricProjector`, `Elasticity.dimSymm`, `Elasticity.dimSpherical`, `Elasticity.dimDeviatoric`, `Elasticity.isotropicTensor`, `Elasticity.IsIsotropicTensor`, `Elasticity.isotropicElasticity`.
- `Elasticity.parallelStrain`, `Elasticity.orthogStrain`, `Elasticity.orthogStrainNorm`, `Elasticity.hydrostaticStrain`, `Elasticity.vonMisesStrain`, `Elasticity.frobenius_norm_sq_eq_parallel_add_orthog`, `Elasticity.hydrostaticStrain_sq_eq`, `Elasticity.vonMisesStrain_sq_eq`, `Elasticity.frobenius_norm_sq_eq_hydrostatic_add_vonMises`.
- `Elasticity.IsProjectorEigenbasis`, `Elasticity.IsProjectorEigenbasis.card_eq_one_of_spherical`, `Elasticity.IsProjectorEigenbasis.card_eq_dimDeviatoric`, `Elasticity.IsProjectorEigenbasis.sum_quadContract`, `Elasticity.isProjectorEigenbasis_dev2`, `Elasticity.isProjectorEigenbasis_dev3`, and `[Nontrivial]` `Fin 2` witnesses.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for Walpole projectors and isotropic fourth-order elasticity tensor algebra. (168 declarations; Walpole 1984; Walpole 1977)

**Sources**: [Walpole 1984](https://doi.org/10.1098/rspa.1984.0008), *Fourth-rank tensors of the thirty-two crystal classes: multiplication tables*; [Walpole 1977](https://doi.org/10.1017/s0305004100053366), *The determination of the elastic field of an ellipsoidal inclusion in an anisotropic medium*; [Hackbusch 2012](https://doi.org/10.1007/978-3-642-28027-6), *Tensor Spaces and Numerical Tensor Calculus*; [Muskhelishvili 1977](https://doi.org/10.1007/978-94-017-3034-1), *Some Basic Problems of the Mathematical Theory of Elasticity*


