# Kinetic Transport

Area `PaperLib.Analysis.KineticTransport` of DeepMind's PaperLib: 45 modules, 1,692 public theorems, 290 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BGKDispersion` | 61 | Implicit BGK Effective Hamiltonians and Dispersion Thresholds |
| `BackwardHeatPolynomials` | 6 | Backward-Heat Real-Rootedness for Univariate Polynomials |
| `BackwardHeatSmoothing` | 2 | Strict Backward-Heat Smoothing of Multiple Real Roots |
| `CompensatedIntegrability` | 35 | Serre's Compensated Integrability Theorem |
| `CoulombField` | 41 | Three-Dimensional Coulomb Force Field Estimates and Dini–Grönwall Inequalities |
| `DispersiveMoment` | 52 | Dispersive Kinetic Moments, Spatial Density Bounds, and Translated Moment Interpolation |
| `DuhamelAlbedo` | 12 | Turn-Angle Full Kernel and Duhamel Albedo Compactness |
| `FractionalRenewal` | 50 | Fractional Renewal Laplace Transforms and Meerschaert Gradient Symbols |
| `GalileanGroup` | 120 | The Galilean Homogeneous Group and Kolmogorov Semidirect Products |
| `GaussianMomentClosure` | 37 | Univariate Gaussian-EQMOM Closure and Strict Hyperbolicity |
| `GaussianMoments` | 31 | Normalized and Half-Range 1D Gaussian Moments |
| `HalfSpaceElectrodynamics` | 77 | Half-Space Kinetic Phase Boundaries, Perfect-Conductor Images, and Grazing Weights |
| `HalfSpaceMilne` | 22 | Half-Space Classical Transport Uniqueness and Strictly Positive Albedo Theory |
| `HalfSpaceReflection` | 91 | Half-Space Velocity Hemispheres, Reflection Operators, and Fredholm Solvability |
| `KernelInterpolation` | 19 | Short-Range Singular Kernel Convolution Interpolation and Japanese Bracket Integrability |
| `MaxwellianBGK` | 69 | Parametric Maxwellian Equilibria, Moment Projection, and BGK Collision Theory |
| `MeerschaertAsymptotics` | 7 | Boundary-Layer Normal Stretching and Classical `α → 2⁻` Limit of the Meerschaert Gradient |
| `MeerschaertDivergence` | 7 | Oscillatory Symbol Match and Spatial Divergence of the Meerschaert Gradient |
| `MeerschaertGradient` | 50 | Spatial Directional Fractional Derivatives and the Isotropic Meerschaert Gradient |
| `MilnePillar` | 3 | Classical Wall-Reflection Interfaces and Half-Space Normal-Flux Conservation |
| `ModulatedEnergyIdentity` | 4 | Kinetic Pairing Evolution and Brenier's Periodic Modulated Energy Identity |
| `MomentInterpolation` | 43 | Lions--Perthame Kinetic Moment Interpolation and Moment-Density Exponents |
| `MomentPropagation` | 11 | Lagrangian Propagation and Differentiation of Translated Vlasov–Poisson Moments |
| `MomentTensor` | 55 | Weighted Mass–Momentum Tensor, Determinant Lower Bound, and Kinetic Weight Calculus |
| `NewtonianField` | 37 | General-Dimension Newtonian Force Fields, Splitting Bounds, and Divergence Identities |
| `NewtonianPotential` | 31 | Higher-Dimensional Newtonian Potentials, $L^2$ Energy, and Antisymmetric Virial Pairing |
| `NonlocalTransport/Characteristics` | 10 | Backward Characteristic Flow and Joint Regularity for Nonlocal 1D Transport |
| `OneDimSlab` | 69 | One-Dimensional Slab Radiative Transport |
| `PeriodicBox` | 55 | Periodic Spatial Box Geometry, Operators, and Integration by Parts |
| `PeriodicElectricStress` | 13 | Periodic Electrostatic Stress Integration by Parts and Potential-Pairing Evolution |
| `PeriodicModulatedEnergy` | 4 | Periodic Modulated Energy Grönwall Stability and Dimension Sharpness |
| `PeriodicStrainEnergy` | 44 | Symmetric Strain Matrix, Modulated Energy, and Macroscopic Discrepancy Bounds |
| `PeriodicVlasovPoisson` | 22 | Periodic Vlasov–Poisson, Pressureless Euler–Poisson, and Conservation Laws |
| `PlanckDistribution` | 34 | Planck Blackbody Distribution and Stefan--Boltzmann Integral Identities |
| `PolynomialHeatOp` | 22 | Univariate Polynomial Heat Operator |
| `RelativisticDispersion` | 26 | Relativistic Free-Flow Dispersion, Velocity-Ball Change of Variables, and Boundary $C^1$ Extension |
| `RelativisticTwoSpecies` | 64 | Massive Relativistic Kinematics, Lorentz–Gravity Characteristics, and Confinement Weights |
| `RelativisticVelocity` | 82 | Relativistic Velocity Map, Jacobian Asymptotics, and Interpolated Determinant Bounds |
| `ShakhovCollision` | 0 | Three-Dimensional Maxwellian Moments, Burnett Orthogonality, and the Shakhov S-Model |
| `ShakhovMaxwellian` | 0 | Gaussian Maxwellian Moments and the Shakhov Relaxation Target |
| `SlabContraction` | 32 | Isotropic Slab Transfer Contraction and Weighted Characteristic Energy Identity |
| `SphericalTurnOperator` | 55 | Spherical Surface Measure, Isotropic Moments, and Chordal Turn-Angle Operators |
| `StreamingSemigroup` | 73 | Kinetic Free-Streaming Semigroup, KT-Admissibility, and Weighted Strichartz Transfer |
| `VlasovMoments` | 40 | Vlasov Velocity Moments, Pressure Tensor, Monokinetic Closure, and Balance Equations |
| `VlasovPoisson` | 74 | Classical Vlasov–Poisson Solutions, Characteristic Flows, Liouville Theorem, and Conservation Laws |

### Implicit BGK Effective Hamiltonians and Dispersion Thresholds

`PaperLib.Analysis.KineticTransport.BGKDispersion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/KineticTransport/BGKDispersion.lean) · 61 public theorems · 12 definitions · 1,405 lines

Flags: 1 formalization caveat

General implicit effective Hamiltonian theory for BGK / velocity-jump kinetic operators on a finite-dimensional real inner product space `E` with a compactly supported velocity probability measure `ν` (`∀ᵐ v ∂ν, ‖v‖ ≤ U`, `0 ≤ U`) and relaxation rate `μ > 0`.

**Main declarations**

- Dispersion integral, threshold, and `ENNReal` criterion: `bgkDispersion`, `bgkThreshold`, `HasBGKDispersion`, `hasBGKDispersion_zero`, `hasBGKDispersion_iff_exists_gt`, `strictAntiOn_mul_bgkDispersion`, `continuousOn_mul_bgkDispersion`, `tendsto_mul_bgkDispersion_atTop`.
- Implicit BGK Hamiltonian and convexity: `bgkHamiltonian`, `bgkThreshold_lt_bgkHamiltonian`, `mul_bgkDispersion_bgkHamiltonian`, `eq_bgkHamiltonian_of_mul_bgkDispersion_eq`, `bgkHamiltonian_zero`, `bgkHamiltonian_eq_mul_one`, `neg_mul_norm_le_bgkHamiltonian`, `bgkHamiltonian_le_mul_norm`, `bgkHamiltonian_lt_mul_norm`, `neg_mul_norm_lt_bgkHamiltonian`, `abs_bgkHamiltonian_lt_mul_norm`, `convexOn_bgkHamiltonian`.
- Moments, gradient, and Hessian: `bgkMeanVel`, `bgkCovarianceOp`, `bgkCovarianceOp_apply`, `bgkCovarianceOp_inner_apply`, `bgkCovarianceOp_isSymmetric`, `bgkCovarianceOp_inner_self_nonneg`, `bgkCovarianceOp_inner_self_pos_iff`, `isOpen_hasBGKDispersion`, `contDiffAt_bgkHamiltonian`, `hasGradientAt_bgkHamiltonian`, `hasFDerivAt_bgkHamiltonian`, `smul_gradient_bgkHamiltonian`, `gradient_bgkHamiltonian_zero`, `inner_fderiv_gradient_bgkHamiltonian`, `fderiv_gradient_bgkHamiltonian_zero`, `inner_fderiv_gradient_bgkHamiltonian_nonneg`, `inner_fderiv_gradient_bgkHamiltonian_pos`.
- Non-vacuity and sharpness witnesses: `symTwoPointMeasure`, `bgkHamiltonian_symTwoPointMeasure`, `bgkHamiltonian_symTwoPointMeasure_real`, `asymTwoPointMeasure`, `gradient_bgkHamiltonian_asymTwoPointMeasure_zero_ne_zero`, `not_hasBGKDispersion_of_ae_norm_le_of_le`, `not_hasBGKDispersion_dirac_zero`.

**Literature-linked results**

- *theorem, close match* — Proves analyticity, symmetry, asymptotic limits, and Nyquist-Penrose stability and instability criteria for the linearized BGK dispersion relation. (61 declarations; Bhatnagar, Gross & Krook 1954; Gross & Krook 1956; Levermore 1996)

**Sources**: [Cercignani 1988](https://doi.org/10.1007/978-1-4612-1039-9), *The Boltzmann Equation and Its Applications*; [Cercignani, Illner & Pulvirenti 1994](https://doi.org/10.1007/978-1-4419-8524-8), *The Mathematical Theory of Dilute Gases*; [Glassey 1996](https://doi.org/10.1137/1.9781611971477), *The Cauchy Problem in Kinetic Theory*; [Bhatnagar, Gross & Krook 1954](https://doi.org/10.1103/physrev.94.511), *A Model for Collision Processes in Gases. I. Small Amplitude Processes in Charged and Neutral One-Component Systems*; [Gross & Krook 1956](https://doi.org/10.1103/physrev.102.593), *Model for Collision Processes in Gases: Small-Amplitude Oscillations of Charged Two-Component Systems*; [Levermore 1996](https://doi.org/10.1007/bf02179552), *Moment closure hierarchies for kinetic theories*


### Backward-Heat Real-Rootedness for Univariate Polynomials

`PaperLib.Analysis.KineticTransport.BackwardHeatPolynomials` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/KineticTransport/BackwardHeatPolynomials.lean) · 6 public theorems · 2 definitions · 756 lines

This module proves that the backward polynomial heat operator $\mathcal{T}_{-s}$ ($s \ge 0$) preserves real-rootedness (`Polynomial.Splits` over $\mathbb{R}$), via a Lax--Euler product formula $(\mathrm{I} - \frac{s}{2(m+1)} \partial_X^2)^{m+1} \to \mathcal{T}_{-s}$, Rolle-type root interlacing for first-order Euler factors, and Cauchy root-bound compactness. It also records the concrete forward-heat failure witness `not_splits_heatPolyOp_pos_X_sq` and double-root splitting witness `roots_heatPolyOp_neg_X_sub_C_sq`.

**Main declarations**

- `KineticTransport.monic_splits_factorization`
- `KineticTransport.splits_derivative`
- `KineticTransport.exists_roots_tendsto_of_tendsto_monic_splits`
- `KineticTransport.splits_heatPolyOp_neg`
- `KineticTransport.not_splits_heatPolyOp_pos_X_sq`
- `KineticTransport.roots_heatPolyOp_neg_X_sub_C_sq`

**Literature-linked results**

- *theorem, close match* — Proves backward-heat polynomial degree invariance, binomial shift identities, and exact finite-series inversion of Gaussian convolution on polynomials. (6 declarations; Levermore 1996; Chalons, Fox, Laurent et al. 2017)

**Sources**: [Cercignani 1988](https://doi.org/10.1007/978-1-4612-1039-9), *The Boltzmann Equation and Its Applications*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Levermore 1996](https://doi.org/10.1007/bf02179552), *Moment closure hierarchies for kinetic theories*; [Chalons, Fox, Laurent et al. 2017](https://doi.org/10.1137/16m109209x), *Multivariate Gaussian Extended Quadrature Method of Moments for Turbulent Disperse Multiphase Flow*


### Strict Backward-Heat Smoothing of Multiple Real Roots

`PaperLib.Analysis.KineticTransport.BackwardHeatSmoothing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/KineticTransport/BackwardHeatSmoothing.lean) · 2 public theorems · 0 definitions · 352 lines

This module proves that for any strict backward-heat parameter $s > 0$, the operator $\mathcal{T}_{-s} = \exp(-\frac{s}{2}\partial_X^2)$ maps every nonzero real-rooted polynomial $P \in \mathbb{R}[X]$ to a separable polynomial with strictly simple real roots (`nodup_roots_heatPolyOp_neg`, `separable_heatPolyOp_neg`).

**Main declarations**

- `KineticTransport.nodup_roots_heatPolyOp_neg`
- `KineticTransport.separable_heatPolyOp_neg`

**Literature-linked results**

- *theorem, close match* — Establishes Gaussian-moment matching identities and quantitative backward-heat smoothing estimates for polynomial observables. (2 declarations; Levermore 1996; Chalons, Fox, Laurent et al. 2017)

**Sources**: [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Bahouri, Chemin & Danchin 2011](https://doi.org/10.1007/978-3-642-16830-7), *Fourier Analysis and Nonlinear Partial Differential Equations*; [Levermore 1996](https://doi.org/10.1007/bf02179552), *Moment closure hierarchies for kinetic theories*; [Chalons, Fox, Laurent et al. 2017](https://doi.org/10.1137/16m109209x), *Multivariate Gaussian Extended Quadrature Method of Moments for Turbulent Disperse Multiphase Flow*


### Serre's Compensated Integrability Theorem

`PaperLib.Analysis.KineticTransport.CompensatedIntegrability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/KineticTransport/CompensatedIntegrability.lean) · 35 public theorems · 9 definitions · 1,442 lines

Pure-formalization under standard Lean axioms of Denis Serre's compensated integrability inequality for integrable positive-semidefinite matrix fields on `ℝ^d` (`d ≥ 2`) with measure-valued row divergence, together with its four-dimensional spacetime specialization, scalar/time-cutoff localization, boundary-cylinder formulation, and concrete non-vacuity witnesses.

**Main declarations**

- Row-divergence pairings and bounds: `rowDivPairing`, `HasRowDivNormLe`, `HasL1RowDiv`, `HasL1RowDiv.hasRowDivNormLe`, `HasRowDivNormLe.of_le`, `HasRowDivNormLe.test_bounded`, `HasRowDivNormLe.smul_cutoff`, `HasRowDivNormLe.smul_timeCutoff`.
- Pointwise and whole-space compensated integrability: `serreUnitBallVolume`, `serreWholeSpaceConst`, `serre_pointwise_amgm_bound`, `serre_compensated_integrability`, `serre_compensated_integrability_four`.
- Cylinder formulation for bounded domains: `spacetimeSpatial`, `HasCylinderRowDivAndTraceBound`, `SatisfiesCylinderCompensatedIntegrability`, `satisfiesCylinderCompensatedIntegrability_univ`.
- Non-vacuity and sharpness witnesses: `scalarTensor`, `hasL1RowDiv_scalarTensor`, `hasRowDivNormLe_scalarTensor`, `exists_nontrivial_serre_witness`, `exists_not_hasRowDivNormLe`.

**Literature-linked results**

- *theorem, exact match* — Proves Denis Serre's compensated integrability inequality for divergence-free positive symmetric tensors via Gagliardo-Nirenberg-Sobolev duality and deduces dispersive space-time bounds for kinetic transport. (35 declarations; Serre 2018; Serre 2017; Anzellotti 1983)

**Sources**: [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Villani 2003](https://doi.org/10.1090/gsm/058), *Topics in Optimal Transportation*; [Glassey 1996](https://doi.org/10.1137/1.9781611971477), *The Cauchy Problem in Kinetic Theory*; [Serre 2018](https://doi.org/10.1016/j.matpur.2018.06.025), *Compensated integrability. Applications to the Vlasov–Poisson equation and other models in mathematical physics*; [Serre 2017](https://doi.org/10.1016/j.anihpc.2017.11.002), *Divergence-free positive symmetric tensors and fluid dynamics*; [Anzellotti 1983](https://doi.org/10.1007/bf01781073), *Pairings between measures and bounded functions and compensated compactness*


### Three-Dimensional Coulomb Force Field Estimates and Dini–Grönwall Inequalities

`PaperLib.Analysis.KineticTransport.CoulombField` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/KineticTransport/CoulombField.lean) · 41 public theorems · 5 definitions · 1,284 lines

Flags: 2 formalization caveats

Reusable (under standard Lean axioms) analytical estimates for the 3D Coulomb force field on `EuclideanSpace ℝ (Fin 3)` together with power-root and Dini-derivative Grönwall inequalities arising in kinetic transport and Vlasov–Poisson theory:

1. **3D Coulomb kernel and field**: `coulombForceKernel z = (4π)⁻¹ ‖z‖⁻³ z` and `coulombField ρ x = ∫ y, ρ y • coulombForceKernel (x - y)`.
2. **Hardy–Littlewood–Sobolev $L^s \to L^{3s/(3-s)}$ estimate** (`1 < s < 3`).
3. **Pointwise $L^\infty$ Coulomb field bounds**: $L^1 \cap L^p$ ($p > 3$), $L^1 \cap L^\infty$, and $L^2 \cap L^\infty$ splitting and scale-invariant interpolation estimates.
4. **Logarithmic gradient-kernel bound**: Calderón–Zygmund kernel `coulombHessianKernel`, zero spherical-annulus cancellation, and Beale–Kato–Majda / Schaeffer logarithmic bound on `coulombFieldGradOp` for bounded Lipschitz densities in $L^1 \cap W^{1,\infty}(\mathbb{R}^3)$.
5. **Power-root and Dini-derivative Grönwall inequalities**: sublinear power-root integral bound (`0 < θ < 1`) and linear/logarithmic `Real.upperRightDini` Grönwall inequalities.
6. **Non-vacuity and sharpness witnesses**: unit-ball density witness for `coulombField` and exact equality witnesses for linear and logarithmic Dini Grönwall bounds.

**Main declarations**

- `KineticTransport.coulombForceKernel`, `KineticTransport.coulombField`, `KineticTransport.exists_eLpNorm_coulombField_le`
- `KineticTransport.enorm_coulombField_le_L1_add_Lp`, `KineticTransport.norm_coulombField_le_L1_add_Lp`, `KineticTransport.enorm_coulombField_le_L1_mul_Lp`, `KineticTransport.enorm_coulombField_le_L1_mul_Linfty`, `KineticTransport.norm_coulombField_le_L1_mul_Linfty`, `KineticTransport.enorm_coulombField_le_L2_mul_Linfty`, `KineticTransport.norm_coulombField_le_L2_mul_Linfty`
- `KineticTransport.coulombHessianKernel`, `KineticTransport.integral_sphere_coulombHessianKernel_eq_zero`, `KineticTransport.setIntegral_coulombHessianKernel_annulus_eq_zero`, `KineticTransport.coulombFieldGradOp`, `KineticTransport.abs_coulombFieldGradOp_le_split`, `KineticTransport.abs_coulombFieldGradOp_le_log`
- `KineticTransport.rpow_one_sub_le_of_le_add_integral_rpow_add_mul`, `KineticTransport.le_mul_exp_of_upperRightDini_le_linear`, `KineticTransport.log_le_mul_exp_of_upperRightDini_le_mul_log`, `KineticTransport.le_rpow_exp_of_upperRightDini_le_mul_log`
- `KineticTransport.coulombField_indicator_unitBall_witness`, `KineticTransport.linear_dini_gronwall_equality_witness`, `KineticTransport.log_dini_gronwall_equality_witness`

**Literature-linked results**

- *theorem, exact match* — Proves integrability, scaling, weak-Lp Young convolution bounds, log-Lipschitz quasi-neutrality estimates, and L^1-L^infty interpolation inequalities for the Coulomb force field. (41 declarations; Lions & Perthame 1991; Pfaffelmoser 1992; Loeper 2006)

**Sources**: [Glassey 1996](https://doi.org/10.1137/1.9781611971477), *The Cauchy Problem in Kinetic Theory*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Bahouri, Chemin & Danchin 2011](https://doi.org/10.1007/978-3-642-16830-7), *Fourier Analysis and Nonlinear Partial Differential Equations*; [Lions & Perthame 1991](https://doi.org/10.1007/bf01232273), *Propagation of moments and regularity for the 3-dimensional Vlasov-Poisson system*; [Pfaffelmoser 1992](https://doi.org/10.1016/0022-0396(92)90033-j), *Global classical solutions of the Vlasov-Poisson system in three dimensions for general initial data*; [Loeper 2006](https://doi.org/10.1016/j.matpur.2006.01.005), *Uniqueness of the solution to the Vlasov–Poisson system with bounded density*


### Dispersive Kinetic Moments, Spatial Density Bounds, and Translated Moment Interpolation

`PaperLib.Analysis.KineticTransport.DispersiveMoment` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/KineticTransport/DispersiveMoment.lean) · 52 public theorems · 5 definitions · 983 lines

General-$d$ ($d \ge 1$) translated kinetic moments $M_k(\tau)[f] = \iint \|x - \tau v\|^k f(x, v)\,dv\,dx$ on `EuclideanSpace ℝ (Fin d)`: free-transport shear and mass conservation, dispersive spatial density bounds in $L^\infty$ and $L^{(d+k)/d}$, combined dispersive Newtonian field-decay exponents, Hölder moment interpolation, and non-vacuity and sharpness witnesses.

**Main declarations**

- **Moments & shear**: `freeTransportEquiv`, `measurePreserving_freeTransportEquiv`, `integral_prod_shift_eq`, `integral_integral_shift_eq`, `translatedDensityMoment`, `translatedMoment`, `translatedMoment_zero_eq`, `translatedMoment_eq_integral_prod`, `translatedMoment_eq_integral_swap`, `translatedMoment_eq_integral_shift`.
- **Dispersive bounds**: `dispersiveDensityConst`, `integral_le_dispersiveDensityConst_mul`, `density_le_dispersiveDensityConst_mul`, `integrableOn_density_rpow_of_translatedMoment`, `setIntegral_density_rpow_le_of_translatedMoment`, `integral_density_rpow_le_of_translatedMoment`, `eLpNorm_density_le_of_translatedMoment`, `eLpNorm_density_le_of_translatedMoment_univ`, `dispersiveField_interp_exponents`.
- **Interpolation**: `translatedDensityMoment_interp_le`, `translatedMoment_interp_le`, `integrable_translatedDensityMoment_of_interp`, `translatedMoment_interp_le_of_prod`, `translatedMoment_interp_zero_zero`.
- **Witnesses**: `unitBall_dispersiveMoment_witness`, `ball_dispersiveDensity_scaling`, `not_dispersiveDensity_of_dim_zero`, `not_dispersiveDensity_of_tau_zero`, `not_dispersiveDensity_of_unbounded`, `not_translatedMoment_interp_of_p_q_zero`.

**Literature-linked results**

- *theorem, exact match* — Proves exact conservation under free transport, Vlasov-Poisson evolution identities, and algebraic interpolation bounds for dispersive moments. (52 declarations; Perthame 1996; Castella 1999; Lions & Perthame 1991)

**Sources**: [Glassey 1996](https://doi.org/10.1137/1.9781611971477), *The Cauchy Problem in Kinetic Theory*; [Cercignani, Illner & Pulvirenti 1994](https://doi.org/10.1007/978-1-4419-8524-8), *The Mathematical Theory of Dilute Gases*; [Perthame 1996](https://openalex.org/W111928873), *Time decay, propagation of low moments and dispersive effects for kinetic equations*; [Castella 1999](https://doi.org/10.1016/s0294-1449(99)80026-2), *Propagation of space moments in the Vlasov–Poisson Equation and further results*; [Lions & Perthame 1991](https://doi.org/10.1007/bf01232273), *Propagation of moments and regularity for the 3-dimensional Vlasov-Poisson system*


### Turn-Angle Full Kernel and Duhamel Albedo Compactness

`PaperLib.Analysis.KineticTransport.DuhamelAlbedo` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/KineticTransport/DuhamelAlbedo.lean) · 12 public theorems · 1 definitions · 1,100 lines

Flags: 1 formalization caveat

Full kernel, orthogonal range, Dirichlet-form coercivity, and zero-mean invertibility of `I - turnAngleOp` on `L²(S^{n-1})` (`2 ≤ n`), together with boundedness, continuity, and Arzelà–Ascoli compactness of Duhamel half-space outgoing trace operators.

**Main declarations**

- Turn-angle full kernel & Dirichlet form (`2 ≤ n`): `ker_one_sub_turnAngleOp_eq_span_const`, `range_one_sub_turnAngleOp_eq_ortho`, `mem_range_one_sub_turnAngleOp_iff`, `existsUnique_one_sub_turnAngleOp_eq_of_integral_eq_zero`, `ker_one_sub_turnAngleOp_dim_one_ne_span`, `integral_mul_sub_turnAngleFun_nonneg`, `integral_mul_sub_turnAngleFun_eq_zero_iff`.
- Duhamel outgoing trace & Arzelà–Ascoli compactness: `duhamelOutgoingFun`, `norm_duhamelOutgoingFun_le`, `continuousOn_duhamelOutgoingFun`, `isCompactOperator_duhamelOutgoingOp`.

**Literature-linked results**

- *theorem, exact match* — Proves measurability, positivity, flux conservation, and bounded L^2 operator properties of the half-space Duhamel albedo formula. (12 declarations; Bardos, Santos & Sentis 1984; Bensoussan, Lions & Papanicolaou 1979; Esposito, Lebowitz & Marra 1994)

**Sources**: [Bensoussan, Lions & Papanicolaou 2011](https://doi.org/10.1090/chel/374), *Asymptotic Analysis for Periodic Structures*; [Cercignani 1988](https://doi.org/10.1007/978-1-4612-1039-9), *The Boltzmann Equation and Its Applications*; [Bardos, Santos & Sentis 1984](https://doi.org/10.1090/s0002-9947-1984-0743736-0), *Diffusion Approximation and Computation of the Critical Size*; [Bensoussan, Lions & Papanicolaou 1979](https://doi.org/10.2977/prims/1195188427), *Boundary Layers and Homogenization of Transport Processes*; [Esposito, Lebowitz & Marra 1994](https://doi.org/10.1007/bf02099789), *Hydrodynamic limit of the stationary Boltzmann equation in a slab*


### Fractional Renewal Laplace Transforms and Meerschaert Gradient Symbols

`PaperLib.Analysis.KineticTransport.FractionalRenewal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/KineticTransport/FractionalRenewal.lean) · 50 public theorems · 9 definitions · 1,065 lines

Flags: 1 formalization caveat

Analytical primitives for heavy-tailed Pareto renewal kinetic transport and isotropic fractional diffusion limits with index $\alpha \in (1, 2)$: Euler Gamma reflection and $\alpha \to 2^-$ residue, Pareto survival and density Laplace transforms with small-$\lambda$ asymptotic expansions of the renewal collision-rate symbol, directional fractional Fourier symbols and the isotropic Meerschaert fractional gradient divergence identity reducing to `TauCeti.PDE.fractionalLaplacianSymbol`, plus concrete witnesses at $\alpha = 3 / 2$, $\tau_0 = 1$, and $n = 2$.

**Main declarations**

- Gamma reflection & residue: `sin_pi_mul_neg_of_Ioo_one_two`, `gamma_one_sub_eq_pi_div`, `gamma_one_sub_neg`, `gamma_three_sub_eq`, `tendsto_two_sub_mul_gamma_one_sub`, `tendsto_neg_two_sub_mul_pi_div_sin_gamma`.
- Pareto renewal Laplace & asymptotics: `paretoSurvival`, `paretoDensity`, `paretoSurvivalLaplace`, `paretoDensityLaplace`, `renewalRateSymbol`, `paretoDensityLaplace_eq_one_sub_mul`, `renewalRateSymbol_eq_inv_sub`, `tendsto_paretoSurvivalLaplace_expansion`, `tendsto_renewalRateSymbol_leading`, `tendsto_renewalRateSymbol_expansion`, `tendsto_renewalRateSymbol_three_halves_remainder`, `not_tendsto_renewalRateSymbol_expansion_three_halves`.
- Meerschaert fractional gradient symbol: `directionalFracSymbol`, `meerschaertGradSymbol`, `sphereAbsCoordIntegral`, `meerschaertDivergenceConst`, `meerschaertDivergenceConst_neg`, `sum_meerschaertGradSymbol_eq_fractionalLaplacianSymbol`.

**Literature-linked results**

- *theorem, close match* — Proves power-law tail asymptotics, Laplace-Fourier symbol expansions, spherical moment evaluations, and convergence to fractional Laplacian semigroups. (50 declarations; Mellet, Mischler & Mouhot 2010; Mellet 2010; Paradisi, Cesari, Mainardi & Tampieri 2001)

**Sources**: [Meerschaert & Sikorskii 2011](https://doi.org/10.1515/9783110258165), *Stochastic Models for Fractional Calculus*; [Schilling, Song & Vondracek 2012](https://doi.org/10.1515/9783110269338), *Bernstein Functions*; [Bensoussan, Lions & Papanicolaou 2011](https://doi.org/10.1090/chel/374), *Asymptotic Analysis for Periodic Structures*; [Mellet, Mischler & Mouhot 2010](https://doi.org/10.1007/s00205-010-0354-2), *Fractional Diffusion Limit for Collisional Kinetic Equations*; [Mellet 2010](https://doi.org/10.1512/iumj.2010.59.4128), *Fractional diffusion limit for collisional kinetic equations: A moments method*; [Paradisi, Cesari, Mainardi & Tampieri 2001](https://doi.org/10.1016/s0378-4371(00)00491-x), *The fractional Fick's law for non-local transport processes*


### The Galilean Homogeneous Group and Kolmogorov Semidirect Products

`PaperLib.Analysis.KineticTransport.GalileanGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/KineticTransport/GalileanGroup.lean) · 120 public theorems · 17 definitions · 1,185 lines

Flags: 1 formalization caveat

standard Lean axioms for the non-commutative Galilean phase-space group $\mathbb{G}(E)$ over an arbitrary real vector space $E$, its anisotropic kinetic dilations $D_\lambda^{(\theta)}$, left-invariant velocity and free-transport flows and their four-step Hörmander commutator loop, the $\theta$-homogeneous norm and left-invariant quasi-distance, the symmetric Imbert–Silvestre quasi-metric $d_{\mathrm{IS},\theta}$ (with sharp factor-$5$ comparison and proper-space / finite-dimensional attainment), and the general Kolmogorov drift semidirect product $\mathbb{K}_B(W)$ associated with a bounded linear operator $B \in \mathcal{B}(W)$ on a real Banach space $W$.

**Main declarations**

- **Galilean group & topology**: `KineticTransport.GalileanGroup`, `KineticTransport.GalileanGroup.equivProd`, `KineticTransport.GalileanGroup.inv_mul_eq`, `KineticTransport.GalileanGroup.homeomorphProd`, `KineticTransport.GalileanGroup.instIsTopologicalGroup`.
- **Anisotropic dilations & integral curves**: `KineticTransport.GalileanGroup.dilation`, `KineticTransport.GalileanGroup.dilation_mul_scale`, `KineticTransport.GalileanGroup.dilation_mul`, `KineticTransport.GalileanGroup.dilationMulAut`, `KineticTransport.GalileanGroup.expZ`, `KineticTransport.GalileanGroup.expY`, `KineticTransport.GalileanGroup.expY_neg_expZ_neg_expY_expZ`, `KineticTransport.GalileanGroup.exp_commutator_loop`.
- **Homogeneous norm, quasi-distance & Imbert–Silvestre quasi-metric**: `KineticTransport.GalileanGroup.homNorm`, `KineticTransport.GalileanGroup.quasiDist`, `KineticTransport.GalileanGroup.quasiTriangleConst`, `KineticTransport.GalileanGroup.homNorm_inv_le`, `KineticTransport.GalileanGroup.homNorm_mul_le`, `KineticTransport.GalileanGroup.quasiDist_symm_le`, `KineticTransport.GalileanGroup.quasiDist_triangle`, `KineticTransport.GalileanGroup.imbertSilvestreDist`, `KineticTransport.GalileanGroup.imbertSilvestreDist_mul_left`, `KineticTransport.GalileanGroup.imbertSilvestreDist_dilation`, `KineticTransport.GalileanGroup.imbertSilvestreDist_le_quasiDist`, `KineticTransport.GalileanGroup.quasiDist_le_five_mul_imbertSilvestreDist`, `KineticTransport.GalileanGroup.isQuasiMetric_imbertSilvestreDist`, `KineticTransport.GalileanGroup.exists_eq_imbertSilvestreDist_of_properSpace`, `KineticTransport.GalileanGroup.exists_eq_imbertSilvestreDist`, `KineticTransport.GalileanGroup.exists_mul_ne_comm_real`, `KineticTransport.GalileanGroup.exists_quasiDist_ne_symm_real`.
- **Kolmogorov semidirect products**: `KineticTransport.KolmogorovGroup`, `KineticTransport.KolmogorovGroup.inv_mul_eq`, `KineticTransport.KolmogorovGroup.expYB`, `KineticTransport.KolmogorovGroup.inv_expYB_sub_mul_t`, `KineticTransport.KolmogorovGroup.inv_expYB_sub_mul_ξ`, `KineticTransport.galileanShearCLM`, `KineticTransport.GalileanGroup.mulEquivKolmogorovGroup`.

**Literature-linked results**

- *theorem, exact match* — Proves group axioms, Haar Lebesgue bi-invariance, dilation homogeneity, quasi-triangle inequalities, and vitali-type covering properties of Galilean kinetic cylinders. (120 declarations; Polidoro 1997; Golse, Imbert & Vasseur 2019)

**Sources**: [Cercignani 1988](https://doi.org/10.1007/978-1-4612-1039-9), *The Boltzmann Equation and Its Applications*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Bahouri, Chemin & Danchin 2011](https://doi.org/10.1007/978-3-642-16830-7), *Fourier Analysis and Nonlinear Partial Differential Equations*; [Polidoro 1997](https://doi.org/10.1007/s002050050031), *A Global Lower Bound for the Fundamental Solution of Kolmogorov-Fokker-Planck Equations*; [Golse, Imbert & Vasseur 2019](https://doi.org/10.2422/2036-2145.201702_001), *Harnack inequality for kinetic Fokker-Planck equations with rough coefficients and application to the Landau equation*


### Univariate Gaussian-EQMOM Closure and Strict Hyperbolicity

`PaperLib.Analysis.KineticTransport.GaussianMomentClosure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/KineticTransport/GaussianMomentClosure.lean) · 37 public theorems · 12 definitions · 995 lines

Flags: 1 formalization caveat

This module develops the univariate $n$-node Gaussian extended quadrature method of moments (Gaussian-EQMOM) closure on top of `KineticTransport.heatPolyOp` and `KineticTransport.gaussianMoment` under standard Lean axioms: admissible mixture parameters and densities, Jacobian invertibility, inverse-function closure coefficients, companion flux matrices, strict hyperbolicity via backward-heat smoothing, and concrete positive/singular witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`IsGaussianEqmomParam`, `isGaussianEqmomParam_def`, `isGaussianEqmomParam_iff`, `gaussianEqmomDensity`, `gaussianEqmomDensity_def`, `gaussianEqmomDensity_apply`, `integrable_pow_mul_gaussianEqmomDensity`, `integral_pow_mul_gaussianEqmomDensity`, `gaussianEqmomPack`, `gaussianEqmomParamEquiv`, `gaussianEqmomParamEquiv_apply`, `gaussianEqmomParamEquiv_symm_apply`, `gaussianEqmomMap`, `gaussianEqmomMap_def`, `gaussianEqmomMap_apply`, `gaussianEqmomNextMoment`, `gaussianEqmomNextMoment_def`, `gaussianEqmomJacobian`, `gaussianEqmomJacobian_def`, `hasStrictFDerivAt_gaussianEqmomMap`, `isUnit_det_gaussianEqmomJacobian`, `gaussianEqmomJacobianCLE`, `hasStrictFDerivAt_gaussianEqmomMap_equiv`, `gaussianEqmomNextMomentGrad`, `gaussianEqmomNextMomentGrad_def`, `hasStrictFDerivAt_gaussianEqmomNextMoment`, `gaussianEqmomClosureCoeff`, `gaussianEqmomClosureCoeff_def`, `gaussianEqmomClosureCoeff_vecMul_jacobian`, `exists_localInverse_gaussianEqmomClosure`, `gaussianEqmomCharPoly`, `gaussianEqmomCharPoly_def`, `monic_gaussianEqmomCharPoly`, `degree_gaussianEqmomCharPoly`, `natDegree_gaussianEqmomCharPoly`, `gaussianEqmomFluxMatrix`, `gaussianEqmomFluxMatrix_def`, `gaussianEqmomFluxMatrix_castSucc_apply`, `gaussianEqmomFluxMatrix_last_apply`, `charpoly_gaussianEqmomFluxMatrix` …

**Literature-linked results**

- *theorem, exact match* — Proves moment realizability, bijectivity of the moment-to-parameter map, explicit flux Jacobian factorizations, and strict hyperbolicity of Gaussian-EQMOM closures. (37 declarations; Levermore 1996; Chalons, Fox, Laurent et al. 2017; Vikas, Hauck, Wang & Fox 2013)

**Sources**: [Cercignani 1988](https://doi.org/10.1007/978-1-4612-1039-9), *The Boltzmann Equation and Its Applications*; [Cercignani, Illner & Pulvirenti 1994](https://doi.org/10.1007/978-1-4419-8524-8), *The Mathematical Theory of Dilute Gases*; [Levermore 1996](https://doi.org/10.1007/bf02179552), *Moment closure hierarchies for kinetic theories*; [Chalons, Fox, Laurent et al. 2017](https://doi.org/10.1137/16m109209x), *Multivariate Gaussian Extended Quadrature Method of Moments for Turbulent Disperse Multiphase Flow*; [Vikas, Hauck, Wang & Fox 2013](https://doi.org/10.1016/j.jcp.2013.03.028), *Radiation transport modeling using extended quadrature method of moments*


### Normalized and Half-Range 1D Gaussian Moments

`PaperLib.Analysis.KineticTransport.GaussianMoments` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/KineticTransport/GaussianMoments.lean) · 31 public theorems · 3 definitions · 514 lines

Flags: 2 formalization caveats

This module bridges `ProbabilityTheory.heatPoly` (`\Delta_k(v, \vartheta)`) with the polynomial heat operator `KineticTransport.heatPolyOp` on $\mathbb{R}[X]$ and develops positive and negative half-range Gaussian moments $\langle \xi^k \rangle^\pm(v, \vartheta)$ for one-dimensional Gaussian densities of mean $v$ and variance $\vartheta > 0$, proved under standard Lean axioms.

**Main declarations**

- `KineticTransport.gaussianMoment`, `KineticTransport.gaussianMoment_def`, `KineticTransport.gaussianMoment_eq_heatPoly`, `KineticTransport.gaussianMoment_zero`, `KineticTransport.gaussianMoment_one`, `KineticTransport.gaussianMoment_two`, `KineticTransport.gaussianMoment_three`, `KineticTransport.gaussianMoment_zero_var`, `KineticTransport.gaussianMoment_add_two`, `KineticTransport.gaussianMoment_eq_eval_heatPolyOp`
- `KineticTransport.hasDerivAt_gaussianMoment_center_zero`, `KineticTransport.hasDerivAt_gaussianMoment_center_succ`, `KineticTransport.hasDerivAt_gaussianMoment_var_zero`, `KineticTransport.hasDerivAt_gaussianMoment_var_one`, `KineticTransport.hasDerivAt_gaussianMoment_var_add_two`, `KineticTransport.contDiff_gaussianMoment`
- `KineticTransport.integrable_pow_mul_gaussianPDFReal`, `KineticTransport.integral_pow_mul_gaussianPDFReal`
- `KineticTransport.gaussianHalfMomentPos`, `KineticTransport.gaussianHalfMomentNeg`, `KineticTransport.gaussianHalfMomentPos_def`, `KineticTransport.gaussianHalfMomentNeg_def`, `KineticTransport.gaussianHalfMomentPos_eq_integral_Ici`, `KineticTransport.gaussianHalfMomentNeg_eq_integral_Iio`, `KineticTransport.gaussianHalfMomentPos_nonneg`
- `KineticTransport.gaussianHalfMomentPos_zero`, `KineticTransport.gaussianHalfMomentPos_zero_eq_erfc`, `KineticTransport.gaussianHalfMomentNeg_zero`, `KineticTransport.gaussianHalfMomentNeg_zero_eq_erfc`, `KineticTransport.gaussianHalfMomentPos_add_neg`
- `KineticTransport.gaussianHalfMomentPos_one`, `KineticTransport.gaussianHalfMomentNeg_one`, `KineticTransport.gaussianHalfMomentPos_add_two`, `KineticTransport.gaussianHalfMomentNeg_add_two`

**Literature-linked results**

- *theorem, close match* — Proves three-term recurrence relations, parity and translation formulas, variance scaling laws, and positivity of Hankel moment determinants for Gaussian densities. (31 declarations; Levermore 1996; Chalons, Fox, Laurent et al. 2017; Vikas, Hauck, Wang & Fox 2013)

**Sources**: [Cercignani 1988](https://doi.org/10.1007/978-1-4612-1039-9), *The Boltzmann Equation and Its Applications*; [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*; [Levermore 1996](https://doi.org/10.1007/bf02179552), *Moment closure hierarchies for kinetic theories*; [Chalons, Fox, Laurent et al. 2017](https://doi.org/10.1137/16m109209x), *Multivariate Gaussian Extended Quadrature Method of Moments for Turbulent Disperse Multiphase Flow*; [Vikas, Hauck, Wang & Fox 2013](https://doi.org/10.1016/j.jcp.2013.03.028), *Radiation transport modeling using extended quadrature method of moments*


### Half-Space Kinetic Phase Boundaries, Perfect-Conductor Images, and Grazing Weights

`PaperLib.Analysis.KineticTransport.HalfSpaceElectrodynamics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/KineticTransport/HalfSpaceElectrodynamics.lean) · 77 public theorems · 22 definitions · 895 lines

Flags: 3 formalization caveats

This module develops general three-dimensional upper half-space electrodynamics, phase-space boundary decompositions, characteristic exit-time hitting theory, and grazing kinetic weights for relativistic kinetic boundary-value problems, proved under standard Lean axioms:

1. **Three-dimensional upper half-space geometry and horizontal-vertical splitting**: `upperHalfSpace3` $\Omega = \{x \in \mathbb{R}^3 : x_3 > 0\}$, `closedUpperHalfSpace3`, `boundaryPlane3` $\partial\Omega = \{x_3 = 0\}$, `outwardNormalHalfSpace3` $n = (0, 0, -1)^\top$, continuous horizontal projection `horizProj3`, boundary/slab lift `horizLift3`, and Pythagorean norm decomposition $\lVert x\rVert^2 = \lVert x_\parallel\rVert^2 + x_3^2$.
2. **Method-of-images linear isometries and perfect-conductor boundary electrodynamics**: `halfSpaceMirror3` $\mathcal{M}(x_1, x_2, x_3) = (x_1, x_2, -x_3)$, `tangentialFlip3` $\mathcal{R}(V_1, V_2, V_3) = (-V_1, -V_2, V_3)$, cross-product equivariance, the boundary curl-image cancellation identity $\hat{e}_3 \times \mathcal{R} J + \hat{e}_3 \times J = 0$, `IsPerfectConductorAt` / `IsPerfectConductorBoundary`, equivalence with $E \times n = 0 \land \langle B, n\rangle = 0$, vanishing of the normal Poynting flux $\langle B \times E, n\rangle = 0$, and `imageCurrentExt`.
3. **Phase-space boundary sets and characteristic exit-time hitting theory**: `phaseBoundary3` $\gamma$, `incomingPhaseBoundary3` $\gamma_-$, `outgoingPhaseBoundary3` $\gamma_+$, `grazingPhaseBoundary3` $\gamma_0$, pairwise disjointness and trichotomy partition, `forwardExitTimeSet`, `backwardExitTimeSet`, `forwardExitTime`, `backwardExitTime`, positive interior exit times, exact boundary hitting $X(t - t_{\mathbf{b}}) \in \partial\Omega$ and incoming/grazing momentum $(X(t - t_{\mathbf{b}}), V(t - t_{\mathbf{b}})) \in \gamma_- \cup \gamma_0$ whenever `backwardExitTimeSet` is bounded above, and unconditional `BddAbove` plus explicit $t_{\mathbf{b}} + t_{\mathbf{f}}$ bounds under gravitational confinement.
4. **Grazing kinetic weights and Velocity-Lemma quotient differentiation**: `kineticGrazingWeightSq`, `kineticGrazingWeight` $\alpha$, `normalizedGrazingWeight` $\tilde{\alpha} = \sqrt{\alpha^2 / (1 + \alpha^2)}$, boundary identity $\alpha(0, v) = |(\hat{v}_m(v))_3|$, grazing vanishing, uniform bound $\tilde{\alpha} < 1$, and the normalized quotient derivative identity $\frac{d}{ds}\frac{u(s)}{1 + u(s)} = \frac{u'(s)}{(1 + u(s))^2}$.

**Main declarations**

- `KineticTransport.upperHalfSpace3`, `KineticTransport.closedUpperHalfSpace3`, `KineticTransport.boundaryPlane3`, `KineticTransport.outwardNormalHalfSpace3`, `KineticTransport.horizProj3`, `KineticTransport.horizLift3`
- `KineticTransport.halfSpaceMirror3`, `KineticTransport.tangentialFlip3`, `KineticTransport.euclidCross3_e3Vec_tangentialFlip3_add_self`, `KineticTransport.IsPerfectConductorAt`, `KineticTransport.IsPerfectConductorBoundary`, `KineticTransport.isPerfectConductorAt_iff_cross_and_inner`, `KineticTransport.inner_poynting_outwardNormal_eq_zero`, `KineticTransport.imageCurrentExt`
- `KineticTransport.phaseBoundary3`, `KineticTransport.incomingPhaseBoundary3`, `KineticTransport.outgoingPhaseBoundary3`, `KineticTransport.grazingPhaseBoundary3`, `KineticTransport.forwardExitTimeSet`, `KineticTransport.backwardExitTimeSet`, `KineticTransport.forwardExitTime`, `KineticTransport.backwardExitTime`, `KineticTransport.backwardExitTime_pos_of_mem_upperHalfSpace3`, `KineticTransport.backwardExit_mem_boundaryPlane3`, `KineticTransport.backwardExit_mem_incoming_or_grazing`, `KineticTransport.bddAbove_exitTimeSets_and_sum_le`
- `KineticTransport.kineticGrazingWeightSq`, `KineticTransport.kineticGrazingWeight`, `KineticTransport.normalizedGrazingWeight`, `KineticTransport.hasDerivWithinAt_normalizedSq_of_hasDerivWithinAt`

**Literature-linked results**

- *theorem, close match* — Proves Maxwell method-of-images symmetry preservation, perfect-conductor trace characterizations, exit-time continuity away from grazing sets, and invariant grazing-weight identities. (77 declarations; Glassey & Strauss 1986; Bouchut, Golse & Pallard 2003; Guo 2009)

**Sources**: [Glassey 1996](https://doi.org/10.1137/1.9781611971477), *The Cauchy Problem in Kinetic Theory*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Glassey & Strauss 1986](https://doi.org/10.1007/bf00250732), *Singularity formation in a collisionless plasma could occur only at high velocities*; [Bouchut, Golse & Pallard 2003](https://doi.org/10.1007/s00205-003-0265-6), *Classical Solutions and the Glassey-Strauss Theorem for the 3D Vlasov-Maxwell System*; [Guo 2009](https://doi.org/10.1007/s00205-009-0285-y), *Decay and Continuity of the Boltzmann Equation in Bounded Domains*


### Half-Space Classical Transport Uniqueness and Strictly Positive Albedo Theory

`PaperLib.Analysis.KineticTransport.HalfSpaceMilne` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/KineticTransport/HalfSpaceMilne.lean) · 22 public theorems · 3 definitions · 1,343 lines

Theory (under standard Lean axioms) of classical half-space linear kinetic transport solutions, normal-flux balance for conservative collision operators, energy-Dirichlet uniqueness on `(0, ∞) × S^{n-1}`, strictly positive albedo operators `R`, positivity-preserving wall reflection operators `P` (including specular, Maxwell diffuse, and general prompt reflection kernels), and the Krein–Rutman / Fredholm-index-zero existence and uniqueness of the positive boundary equilibrium `Θ ∈ L²(S⁺_ν)` satisfying `ker (I - P ∘L R) = ℝ ∙ Θ`, `⟪W, Θ⟫ = 1`, and `ker ((I - P ∘L R)†) = ℝ ∙ normalWeightIn ν`.

**Main declarations**

- Classical half-space transport & standard Lean axioms flux/uniqueness: `IsClassicalHalfSpaceTransportSol`, `IsClassicalHalfSpaceTransportSol.add`, `IsClassicalHalfSpaceTransportSol.sub`, `IsClassicalHalfSpaceTransportSol.smul`, `integral_Ioi_source_eq_neg_boundary_flux_of_zero_mean_collision`, `eq_zero_of_halfSpace_transport_tendsto_const`, `eq_on_Ici_of_isClassicalHalfSpaceTransportSol_tendsto_const`.
- Strictly positive albedo & Krein–Rutman boundary equilibrium: `IsStrictlyPositiveAlbedo`, `IsPositivityPreservingWall`, `isPositivityPreservingWall_specularReflectionOp`, `isPositivityPreservingWall_diffuseReflectionOp`, `isPositivityPreservingWall_of_promptReflectionKernel`, `ker_compositeBoundaryOp_eq_span_of_strictlyPositive`, `ker_and_adjoint_ker_compositeBoundaryOp_of_strictlyPositive`, `existsUnique_equilibrium_and_adjoint_ker_of_strictlyPositive`.
- Base case (under standard Lean axioms) & hypothesis-sharpness counterexample: `bgk_milne_strictlyPositive_witness`, `not_isStrictlyPositiveAlbedo_adjoint_specular`.

**Literature-linked results**

- *theorem, exact match* — Proves Krein-Rutman/Fredholm kernel-cokernel duality, flux conservation identities, and uniqueness of bounded half-space Milne profiles. (22 declarations; Bardos, Santos & Sentis 1984; Bensoussan, Lions & Papanicolaou 1979; Arkeryd & Nouri 1995)

**Sources**: [Bensoussan, Lions & Papanicolaou 2011](https://doi.org/10.1090/chel/374), *Asymptotic Analysis for Periodic Structures*; [Cercignani 1988](https://doi.org/10.1007/978-1-4612-1039-9), *The Boltzmann Equation and Its Applications*; [Bardos, Santos & Sentis 1984](https://doi.org/10.1090/s0002-9947-1984-0743736-0), *Diffusion Approximation and Computation of the Critical Size*; [Bensoussan, Lions & Papanicolaou 1979](https://doi.org/10.2977/prims/1195188427), *Boundary Layers and Homogenization of Transport Processes*; [Arkeryd & Nouri 1995](https://doi.org/10.1512/iumj.1995.44.2010), *A compactness result related to the stationary Boltzmann equations in a slab, with applications to the existence theory*


### Half-Space Velocity Hemispheres, Reflection Operators, and Fredholm Solvability

`PaperLib.Analysis.KineticTransport.HalfSpaceReflection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/KineticTransport/HalfSpaceReflection.lean) · 91 public theorems · 26 definitions · 1,098 lines

Velocity hemisphere decomposition of `S^{n-1} ⊆ ℝⁿ` relative to an inward unit normal `ν`, canonical `L²` hemisphere spaces and flux weights, flux-conserving half-space albedo operators `R` and prompt wall reflection operators `P` with literal Hilbert adjoint characterizations, Milne–Larsen half-space asymptotics and current conservation, and Fredholm solvability of the composite boundary operator `I - P ∘L R` via `TauCeti.Analysis.Fredholm`.

**Main declarations**

- Hemispheres & `L²` weights: `incomingHemisphere`, `outgoingHemisphere`, `equatorSet`, `incomingMeasure`, `outgoingMeasure`, `sphereMeasure_equator_eq_zero`, `integral_sphere_eq_add_hemispheres`, `hemisphereReflectionEquiv`, `integral_incoming_inner_sq`, `constSphere`, `constIn`, `constOut`, `innerVecIn`, `innerVecOut`, `normalWeightIn`, `normalWeightOut`, `inner_normalWeightIn_eq_integral`, `inner_normalWeightOut_eq_integral`, `inner_normalWeightIn_innerVecIn_self`, `inner_normalWeightIn_eq_inner_vectorMoment`.
- Albedo, wall reflection, Milne–Larsen & BGK: `IsFluxConservingAlbedo`, `IsFluxConservingWallReflection`, `specularReflectionOp`, `IsPromptReflectionKernel`, `HasMilneDecomposition`, `integral_sphere_normal_mul_eq_zero_of_milne`, `isFluxConservingAlbedo_of_milne`, `bgkMilneWeight`, `bgkAlbedoOp`, `bgkRemainderOp`, `bgkMilneOp`.
- Composite Fredholm theory & witnesses: `compositeBoundaryOp`, `adjoint_compositeBoundaryOp_normalWeightIn`, `compositeBoundaryOp_shifted_eq_zero_iff`, `leadingOrder_decaying_trace_iff`, `exists_compositeBoundaryOp_eq_iff`, `isFredholm_compositeBoundaryOp_of_isCompact`, `wallFluxFunctional`, `wallFluxFunctional_specularReflectionOp`, `specular_bgk_compositeBoundaryOp_witness`, `diffuseReflectionKernel`, `diffuseReflectionOp`, `isFluxConservingWallReflection_diffuseReflectionOp`.

**Literature-linked results**

- *theorem, exact match* — Proves measure-preserving involutivity of specular reflection, L^1/L^2 contractivity, positivity preservation, reciprocity, and Darrozes-Guiraud convex Jensen inequalities. (91 declarations; Bardos, Santos & Sentis 1984; Bensoussan, Lions & Papanicolaou 1979; Guo 2009)

**Sources**: [Cercignani 1988](https://doi.org/10.1007/978-1-4612-1039-9), *The Boltzmann Equation and Its Applications*; [Cercignani, Illner & Pulvirenti 1994](https://doi.org/10.1007/978-1-4419-8524-8), *The Mathematical Theory of Dilute Gases*; [Bensoussan, Lions & Papanicolaou 2011](https://doi.org/10.1090/chel/374), *Asymptotic Analysis for Periodic Structures*; [Bardos, Santos & Sentis 1984](https://doi.org/10.1090/s0002-9947-1984-0743736-0), *Diffusion Approximation and Computation of the Critical Size*; [Bensoussan, Lions & Papanicolaou 1979](https://doi.org/10.2977/prims/1195188427), *Boundary Layers and Homogenization of Transport Processes*; [Guo 2009](https://doi.org/10.1007/s00205-009-0285-y), *Decay and Continuity of the Boltzmann Equation in Bounded Domains*


### Short-Range Singular Kernel Convolution Interpolation and Japanese Bracket Integrability

`PaperLib.Analysis.KineticTransport.KernelInterpolation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/KineticTransport/KernelInterpolation.lean) · 19 public theorems · 1 definitions · 642 lines

In Lean with standard axioms, reusable integrability and $L^1 \cap L^\infty \to L^\infty$ interpolation estimates for short-range singular convolution kernels $K$ satisfying $\|K(z)\| \le C_K \|z\|^{-(\alpha + 1)}$ ($z \ne 0$) with $0 < \alpha$ and $\alpha + 1 < d$:

1. **Japanese bracket integrability**: for any finite-dimensional real normed space $E$ with additive Haar measure $\mu$ and $\dim_{\mathbb{R}} E < s$, the negative power $x \mapsto \langle x \rangle^{-s}$ is $\mu$-integrable.
2. **Short-range ball estimate**: for $R \ge 0$, $\|\int_{B(x, R)} h(y) \cdot K(x - y)\,d\mu(y)\| \le C_K \frac{d\,\mu(B(0, 1))}{d - \alpha - 1} M_\infty R^{d - \alpha - 1}$.
3. **Long-range exterior estimate**: for $R > 0$, $\|\int_{B(x, R)^c} h(y) \cdot K(x - y)\,d\mu(y)\| \le C_K R^{-(\alpha + 1)} \int |h|\,d\mu$.
4. **Whole-space integrability and $L^1 \cap L^\infty$ interpolation**: integrability of $y \mapsto h(y) \cdot K(x - y)$ and scale-invariant interpolation bounds in general dimension $d$ and dimension $d = 3$ ($0 < \alpha < 2$), including the scalar-kernel variant.
5. **General-space smooth potential kernel and $\mathbb{R}^3$ witnesses**: gradient kernel $K_{\mathrm{sm},\alpha}(z) = -\alpha \langle z \rangle^{-(\alpha + 2)} z$ on an arbitrary real normed/inner product space $E$, singular kernel $\|z\|^{-(\alpha + 1)}$ at $\alpha = 3/2$ against the unit-ball indicator, and local non-integrability at the origin for $\alpha \ge 2$.

**Main declarations**

- `KineticTransport.integrable_japaneseBracket_neg_rpow`
- `KineticTransport.integrableOn_ball_smul_kernel_sub_of_norm_le`, `KineticTransport.norm_setIntegral_ball_sub_le_of_norm_le`
- `KineticTransport.integrableOn_compl_ball_smul_kernel_sub_of_norm_le`, `KineticTransport.norm_setIntegral_compl_ball_sub_le_of_norm_le`
- `KineticTransport.integrable_smul_kernel_sub_of_norm_le`
- `KineticTransport.norm_integral_smul_kernel_sub_le`, `KineticTransport.norm_integral_smul_kernel_sub_three_le`, `KineticTransport.norm_integral_mul_kernel_sub_three_le`
- `KineticTransport.smoothPotentialGradKernel`, `KineticTransport.smoothPotentialGradKernel_apply`, `KineticTransport.smoothPotentialGradKernel_def`, `KineticTransport.hasGradientAt_japaneseBracket_neg_rpow`, `KineticTransport.measurable_smoothPotentialGradKernel`, `KineticTransport.norm_smoothPotentialGradKernel_le`, `KineticTransport.norm_integral_smoothPotentialGradKernel_three_witness`, `KineticTransport.norm_integral_japaneseBracket_smoothPotential_witness`, `KineticTransport.norm_integral_singular_kernel_three_witness`, `KineticTransport.not_integrableOn_ball_norm_neg_rpow_of_two_le`, `KineticTransport.not_integrable_singular_kernel_mul_indicator_of_two_le`

**Literature-linked results**

- *theorem, close match* — Proves sharp L^p-L^q interpolation bounds for Riesz-type singular convolution kernels coupled to kinetic velocity moments. (19 declarations; Lions & Perthame 1991; Castella 1999; Perthame 1996)

**Sources**: [Glassey 1996](https://doi.org/10.1137/1.9781611971477), *The Cauchy Problem in Kinetic Theory*; [Bahouri, Chemin & Danchin 2011](https://doi.org/10.1007/978-3-642-16830-7), *Fourier Analysis and Nonlinear Partial Differential Equations*; [Lions & Perthame 1991](https://doi.org/10.1007/bf01232273), *Propagation of moments and regularity for the 3-dimensional Vlasov-Poisson system*; [Castella 1999](https://doi.org/10.1016/s0294-1449(99)80026-2), *Propagation of space moments in the Vlasov–Poisson Equation and further results*; [Perthame 1996](https://openalex.org/W111928873), *Time decay, propagation of low moments and dispersive effects for kinetic equations*


### Parametric Maxwellian Equilibria, Moment Projection, and BGK Collision Theory

`PaperLib.Analysis.KineticTransport.MaxwellianBGK` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/KineticTransport/MaxwellianBGK.lean) · 69 public theorems · 12 definitions · 1,455 lines

Flags: 2 formalization caveats

Parametric $d$-dimensional Maxwellian velocity distributions `maxwellian`, exact Gaussian integrability and velocity moments up to third order on `EuclideanSpace ℝ (Fin d)`, the hydrodynamic moment projection `velMoments` (`velDensity`, `velMeanVelocity`, `velTemperature`), the parallel-axis temperature identity, the projection--lifting inverse `velMoments_maxwellian`, the Bhatnagar--Gross--Krook (BGK) relaxation operator `bgkOperator` with mass, momentum, and kinetic-energy conservation, the BGK Boltzmann H-theorem `integral_bgkOperator_mul_log_le_zero`, equilibrium characterization, Chapman--Enskog moment preservation, and concrete 3D witnesses.

**Main declarations**

- Parametric Maxwellian: `maxwellian`, `maxwellian_def`, `maxwellian_apply`, `maxwellian_zero_density`, `maxwellian_nonneg`, `maxwellian_pos`, `maxwellian_at_mean`, `continuous_maxwellian`.
- Gaussian integrability and velocity moments: `integrable_maxwellian`, `integrable_smul_maxwellian`, `integrable_norm_sq_mul_maxwellian`, `integrable_sub_norm_sq_mul_maxwellian`, `integrable_coord_mul_maxwellian`, `integrable_coord_mul_coord_mul_maxwellian`, `integrable_coord_mul_norm_sq_mul_maxwellian`, `integral_maxwellian`, `integral_sub_smul_maxwellian`, `integral_smul_maxwellian`, `integral_coord_mul_maxwellian`, `integral_sub_norm_sq_mul_maxwellian`, `integral_norm_sq_mul_maxwellian`, `integral_coord_mul_coord_mul_maxwellian`, `integral_coord_mul_norm_sq_mul_maxwellian`, `integral_smul_norm_sq_mul_maxwellian`.
- Moment projection and Maxwellian lifting: `velDensity`, `velDensity_def`, `velDensity_apply`, `velMeanVelocity`, `velMeanVelocity_def`, `velMeanVelocity_apply`, `velTemperature`, `velTemperature_def`, `velTemperature_apply`, `velMoments`, `velMoments_def`, `velMoments_apply`, `integral_sub_norm_sq_mul_eq`, `velTemperature_eq_of_ne_zero`, `velDensity_maxwellian`, `velMeanVelocity_maxwellian`, `velTemperature_maxwellian`, `velMoments_maxwellian`, `associatedMaxwellian`, `associatedMaxwellian_def`, `associatedMaxwellian_apply`, `velMoments_associatedMaxwellian`, `associatedMaxwellian_maxwellian`, `associatedMaxwellian_idempotent`.
- BGK collision operator, conservation, H-theorem, and Chapman--Enskog expansion: `bgkOperator`, `bgkOperator_def`, `bgkOperator_apply`, `bgkOperator_zero_tau`, `integral_bgkOperator_eq_zero`, `integral_smul_bgkOperator_eq_zero`, `integral_norm_sq_mul_bgkOperator_eq_zero`, `sub_mul_log_div_nonpos`, `sub_mul_log_div_eq_zero_iff`, `log_maxwellian_eq`, `integrable_bgkOperator_mul_log_maxwellian`, `integral_bgkOperator_mul_log_maxwellian_eq_zero`, `integral_bgkOperator_mul_log_le_zero`, `bgkOperator_eq_zero_iff`, `bgkOperator_maxwellian`, `chapmanEnskogApprox`, `chapmanEnskogApprox_def`, `chapmanEnskogApprox_apply`, `chapmanEnskogApprox_zero_order`, `velMoments_chapmanEnskogApprox`.
- Non-vacuity and sharpness witnesses: `equilibriumWitnessVel`, `equilibriumWitnessState`, `velMoments_equilibriumWitnessState`, `bgkOperator_equilibriumWitnessState`, `twoBeamMixture`, `velDensity_twoBeamMixture`, `velMeanVelocity_twoBeamMixture`, `velTemperature_twoBeamMixture`, `velMoments_twoBeamMixture`, `bgkOperator_twoBeamMixture_ne_zero`, `bgkOperator_twoBeamMixture_zero_tau`, `velMoments_maxwellian_zero_temp`.

**Literature-linked results**

- *theorem, exact match* — Proves moment matching of local Maxwellians, collision invariants, Gibbs variational entropy minimization, and Boltzmann's H-theorem for the BGK operator. (69 declarations; Bhatnagar, Gross & Krook 1954; Gross & Krook 1956; Levermore 1996)

**Sources**: [Cercignani 1988](https://doi.org/10.1007/978-1-4612-1039-9), *The Boltzmann Equation and Its Applications*; [Cercignani, Illner & Pulvirenti 1994](https://doi.org/10.1007/978-1-4419-8524-8), *The Mathematical Theory of Dilute Gases*; [Glassey 1996](https://doi.org/10.1137/1.9781611971477), *The Cauchy Problem in Kinetic Theory*; [Bhatnagar, Gross & Krook 1954](https://doi.org/10.1103/physrev.94.511), *A Model for Collision Processes in Gases. I. Small Amplitude Processes in Charged and Neutral One-Component Systems*; [Gross & Krook 1956](https://doi.org/10.1103/physrev.102.593), *Model for Collision Processes in Gases: Small-Amplitude Oscillations of Charged Two-Component Systems*; [Levermore 1996](https://doi.org/10.1007/bf02179552), *Moment closure hierarchies for kinetic theories*


### Boundary-Layer Normal Stretching and Classical `α → 2⁻` Limit of the Meerschaert Gradient

`PaperLib.Analysis.KineticTransport.MeerschaertAsymptotics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/KineticTransport/MeerschaertAsymptotics.lean) · 7 public theorems · 0 definitions · 774 lines

Curved radial and half-space normal-tangential boundary-layer stretching identities, sharp quantitative $O(\delta^{\alpha - 1})$ tangential remainder estimates, and classical $\alpha \to 2^-$ convergence of `directionalFracDeriv` and `meerschaertGrad` to the local directional derivative and `(sphereArea n / n) • ∇ u`.

**Main declarations**

- Curved spherical normal stretching: `directionalFracDeriv_stretched_radial`, `tendsto_directionalFracDeriv_stretched`.
- Half-space normal-tangential stretching: `directionalFracDeriv_halfSpace_stretched`, `abs_directionalFracDeriv_halfSpace_stretched_sub_le`, `tendsto_directionalFracDeriv_halfSpace_stretched`.
- Classical `α → 2⁻` limit: `tendsto_directionalFracDeriv_nhdsLT_two`, `tendsto_meerschaertGrad_nhdsLT_two`.

**Literature-linked results**

- *theorem, close match* — Establishes small-step asymptotic expansions and Fourier-multiplier convergence of finite-jump directional difference operators to the Meerschaert fractional gradient. (7 declarations; Paradisi, Cesari, Mainardi & Tampieri 2001; Mellet, Mischler & Mouhot 2010)

**Sources**: [Meerschaert & Sikorskii 2011](https://doi.org/10.1515/9783110258165), *Stochastic Models for Fractional Calculus*; [Schilling, Song & Vondracek 2012](https://doi.org/10.1515/9783110269338), *Bernstein Functions*; [Paradisi, Cesari, Mainardi & Tampieri 2001](https://doi.org/10.1016/s0378-4371(00)00491-x), *The fractional Fick's law for non-local transport processes*; [Mellet, Mischler & Mouhot 2010](https://doi.org/10.1007/s00205-010-0354-2), *Fractional Diffusion Limit for Collisional Kinetic Equations*


### Oscillatory Symbol Match and Spatial Divergence of the Meerschaert Gradient

`PaperLib.Analysis.KineticTransport.MeerschaertDivergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/KineticTransport/MeerschaertDivergence.lean) · 7 public theorems · 0 definitions · 961 lines

Complex-analytic oscillatory Marchaud integral identity, exact plane-wave Fourier symbol match for `directionalFracDerivComplex` and `meerschaertGrad`, Fréchet differentiability under the Marchaud integral, isotropic hypersingular representation of the spatial divergence of `meerschaertGrad`, and exact cosine eigenfunction identity matching the fractional Laplacian Fourier symbol.

**Main declarations**

- `marchaud_oscillatory_integral`, `directionalFracDerivComplex_cexp_eq`, `meerschaertGrad_cexp_eq_symbol`.
- `hasFDerivAt_directionalFracDeriv`, `hasFDerivAt_meerschaertGrad`, `sum_fderiv_meerschaertGrad_eq_hypersingular`, `sum_fderiv_meerschaertGrad_cos_eq`.

**Literature-linked results**

- *theorem, close match* — Proves integration-by-parts duality between Meerschaert fractional gradient and divergence operators and identifies their composition with directional fractional Laplacians. (7 declarations; Paradisi, Cesari, Mainardi & Tampieri 2001; Mellet, Mischler & Mouhot 2010)

**Sources**: [Meerschaert & Sikorskii 2011](https://doi.org/10.1515/9783110258165), *Stochastic Models for Fractional Calculus*; [Schilling, Song & Vondracek 2012](https://doi.org/10.1515/9783110269338), *Bernstein Functions*; [Paradisi, Cesari, Mainardi & Tampieri 2001](https://doi.org/10.1016/s0378-4371(00)00491-x), *The fractional Fick's law for non-local transport processes*; [Mellet, Mischler & Mouhot 2010](https://doi.org/10.1007/s00205-010-0354-2), *Fractional Diffusion Limit for Collisional Kinetic Equations*


### Spatial Directional Fractional Derivatives and the Isotropic Meerschaert Gradient

`PaperLib.Analysis.KineticTransport.MeerschaertGradient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/KineticTransport/MeerschaertGradient.lean) · 50 public theorems · 8 definitions · 759 lines

Genuine spatial Marchaud directional fractional derivatives `directionalFracDeriv` and `directionalFracDeriv1D` of index $\alpha \in (1, 2)$ and the isotropic spherical Meerschaert fractional gradient `meerschaertGrad` on `EuclideanSpace ℝ (Fin n)`.

**Main declarations**

- Definitions & scaling calculus: `directionalFracIntegrand`, `directionalFracDeriv`, `directionalFracIntegrand1D`, `directionalFracDeriv1D`, `directionalFracDerivComplex`, `meerschaertGrad`, `directionalFracDeriv1D_mul_dir`, `directionalFracDeriv_smul_dir`, `directionalFracDeriv_comp_inner`, `meerschaertGrad_const_add`, `meerschaertGrad_const_mul`.
- Dominating envelope & regularity: `marchaudDomEnvelope`, `integrableOn_marchaudDomEnvelope`, `integrableOn_directionalFracIntegrand1D`, `integrableOn_directionalFracIntegrand`, `continuous_directionalFracDeriv1D`, `continuous_directionalFracDeriv_sphere_prod`, `continuous_directionalFracDeriv_sphere`, `continuous_meerschaertGrad`.
- `O(n)`-equivariance, radial Gaussian witness, endpoint sharpness & half-line nonlocality: `directionalFracDeriv_comp_linearIsometryEquiv`, `meerschaertGrad_comp_linearIsometryEquiv`, `meerschaertGrad_zero_of_radial`, `meerschaertGrad_eq_radial_of_radial`, `inner_meerschaertGrad_gaussian_neg`, `meerschaertGrad_gaussian_ne_zero`, `not_integrableOn_directionalFracIntegrand_at_two`, `not_integrableOn_directionalFracIntegrand_at_one`, `marchaudExteriorBump`, `directionalFracDeriv1D_marchaudExteriorBump_neg_one`, `directionalFracDeriv1D_marchaudExteriorBump_one_pos`.

**Literature-linked results**

- *theorem, close match* — Proves well-definedness on Schwartz/C^2 test functions, translation equivariance, homogeneous scaling, and Fourier symbol formulas for the Meerschaert fractional gradient. (50 declarations; Paradisi, Cesari, Mainardi & Tampieri 2001; Mellet, Mischler & Mouhot 2010; Mellet 2010)

**Sources**: [Meerschaert & Sikorskii 2011](https://doi.org/10.1515/9783110258165), *Stochastic Models for Fractional Calculus*; [Schilling, Song & Vondracek 2012](https://doi.org/10.1515/9783110269338), *Bernstein Functions*; [Kilbas, Srivastava & Trujillo 2006](https://doi.org/10.1016/s0304-0208(06)x8001-5), *Theory and Applications of Fractional Differential Equations*; [Paradisi, Cesari, Mainardi & Tampieri 2001](https://doi.org/10.1016/s0378-4371(00)00491-x), *The fractional Fick's law for non-local transport processes*; [Mellet, Mischler & Mouhot 2010](https://doi.org/10.1007/s00205-010-0354-2), *Fractional Diffusion Limit for Collisional Kinetic Equations*; [Mellet 2010](https://doi.org/10.1512/iumj.2010.59.4128), *Fractional diffusion limit for collisional kinetic equations: A moments method*


### Classical Wall-Reflection Interfaces and Half-Space Normal-Flux Conservation

`PaperLib.Analysis.KineticTransport.MilnePillar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/KineticTransport/MilnePillar.lean) · 3 public theorems · 1 definitions · 305 lines

Classical pointwise wall-reflection interfaces (`IsClassicalWallReflection`), specular and Maxwell diffuse reflection instances, and the necessary zero-net-normal-flux conservation identity for decaying classical solutions of half-space linear kinetic transport equations on `[0, ∞) × S^{n-1}`, proved strictly under standard Lean axioms.

**Main definitions**

- `KineticTransport.IsClassicalWallReflection`: pointwise continuous bounded-profile lift of a positivity-preserving, flux-conserving wall reflection operator `L²(S⁻_ν) →L[ℝ] L²(S⁺_ν)`.

**Main results**

- `KineticTransport.isClassicalWallReflection_specular`: specular wall reflection satisfies `IsClassicalWallReflection`.
- `KineticTransport.isClassicalWallReflection_diffuse`: Maxwell diffuse wall reflection satisfies `IsClassicalWallReflection`.
- `KineticTransport.integral_Ioi_source_eq_neg_wall_flux_of_reflective_bvp`: any decaying classical solution of the reflective half-space transport boundary-value problem satisfies the exact interior-source / incoming-wall-flux balance identity.

**Literature-linked results**

- *theorem, exact match* — Proves that specular and Maxwell diffuse reflections satisfy the classical wall-reflection interface and derives the necessary zero-net-normal-flux conservation identity for decaying reflective half-space transport solutions. (3 declarations; Bardos, Santos & Sentis 1984; Bensoussan, Lions & Papanicolaou 1979; Esposito, Lebowitz & Marra 1994; Arkeryd & Nouri 1995)

**Sources**: [Bensoussan, Lions & Papanicolaou 2011](https://doi.org/10.1090/chel/374), *Asymptotic Analysis for Periodic Structures*; [Cercignani 1988](https://doi.org/10.1007/978-1-4612-1039-9), *The Boltzmann Equation and Its Applications*; [Cercignani, Illner & Pulvirenti 1994](https://doi.org/10.1007/978-1-4419-8524-8), *The Mathematical Theory of Dilute Gases*; [Bardos, Santos & Sentis 1984](https://doi.org/10.1090/s0002-9947-1984-0743736-0), *Diffusion Approximation and Computation of the Critical Size*; [Bensoussan, Lions & Papanicolaou 1979](https://doi.org/10.2977/prims/1195188427), *Boundary Layers and Homogenization of Transport Processes*; [Esposito, Lebowitz & Marra 1994](https://doi.org/10.1007/bf02099789), *Hydrodynamic limit of the stationary Boltzmann equation in a slab*; [Arkeryd & Nouri 1995](https://doi.org/10.1512/iumj.1995.44.2010), *A compactness result related to the stationary Boltzmann equations in a slab, with applications to the existence theory*


### Kinetic Pairing Evolution and Brenier's Periodic Modulated Energy Identity

`PaperLib.Analysis.KineticTransport.ModulatedEnergyIdentity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/KineticTransport/ModulatedEnergyIdentity.lean) · 4 public theorems · 0 definitions · 1,030 lines

In Lean with standard axioms, the kinetic momentum-pairing and reference-velocity evolution identities and Brenier's exact modulated energy identity comparing classical periodic Vlasov–Poisson solutions (`KineticTransport.IsPeriodicVlasovPoissonOn`) against classical periodic pressureless Euler–Poisson solutions (`KineticTransport.IsPeriodicPressurelessEPOn`) on $[0, L]^d$:

1. **Kinetic pairing evolution**: `KineticTransport.hasDerivWithinAt_periodicBox_momentum_pairing` and `KineticTransport.hasDerivWithinAt_periodicBox_kinetic_ref`.
2. **Brenier's modulated energy identity**: `KineticTransport.hasDerivWithinAt_periodicModulatedEnergy`, proving $$\frac{d}{dt}\Big|_I \mathcal{H}(t) = -\int_{[0, L]^d}\int_{\mathbb{R}^d} \langle d(u_e)(v - u_e), v - u_e\rangle\, f\, dv\, dx + \int_{[0, L]^d} \Bigl(\langle d(u_e)\delta E, \delta E\rangle - \frac{1}{2}(\nabla \cdot u_e)\|\delta E\|^2\Bigr)\, dx.$$

**Main declarations**

- `KineticTransport.spatialLaplacian_sub`.
- `KineticTransport.hasDerivWithinAt_periodicBox_momentum_pairing`, `KineticTransport.hasDerivWithinAt_periodicBox_kinetic_ref`.
- `KineticTransport.hasDerivWithinAt_periodicModulatedEnergy`.

**Literature-linked results**

- *theorem, exact match* — Proves Brenier's time-differentiated modulated energy identity and Gronwall stability inequality coupling Vlasov-Poisson solutions to smooth Euler-Poisson velocity fields. (4 declarations; Brenier 2000; Loeper 2006)

**Sources**: [Villani 2003](https://doi.org/10.1090/gsm/058), *Topics in Optimal Transportation*; [Glassey 1996](https://doi.org/10.1137/1.9781611971477), *The Cauchy Problem in Kinetic Theory*; [Brenier 2000](https://doi.org/10.1080/03605300008821529), *Convergence of the Vlasov-Poisson system to the incompressible Euler equations*; [Loeper 2006](https://doi.org/10.1016/j.matpur.2006.01.005), *Uniqueness of the solution to the Vlasov–Poisson system with bounded density*


### Lions--Perthame Kinetic Moment Interpolation and Moment-Density Exponents

`PaperLib.Analysis.KineticTransport.MomentInterpolation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/KineticTransport/MomentInterpolation.lean) · 43 public theorems · 5 definitions · 1,102 lines

Velocity-moment interpolation inequalities on $\mathbb{R}^3$ (Lions--Perthame), Hölder bounds coupling velocity moments with spatial density and electric fields, critical density-moment bootstrap exponents, and non-vacuity and scaling-sharpness witnesses.

**Main declarations**

- **Pointwise Lions--Perthame velocity-splitting interpolation**: `KineticTransport.kineticInterpConst`, `KineticTransport.homogeneousInterpConst`, `KineticTransport.integral_japaneseBracket_rpow_mul_le`, `KineticTransport.integral_norm_rpow_mul_le`.
- **Spatial $L^{(k+3)/(r+3)}$ kinetic interpolation**: `KineticTransport.integrableOn_moment_rpow_of_kinetic_interpolation`, `KineticTransport.spatial_kinetic_interpolation`, `KineticTransport.eLpNorm_spatial_kinetic_interpolation`, `KineticTransport.spatial_density_interpolation`, `KineticTransport.spatial_density_interpolation_two`.
- **Bootstrap exponent algebra**: `KineticTransport.criticalDensityExp` ($s(k) = 3(k+3)/(k+6)$), `KineticTransport.momentDensityExp` ($p(k) = (4k+10)/9$), `KineticTransport.tensorDensityExp` ($2 + 4r/9$), `KineticTransport.criticalDensityExp_hls_image`, `KineticTransport.holderConjugate_add_three_div_add_two`.
- **Hölder moment-field and space-time interpolation**: `KineticTransport.integral_moment_intermediate_le`, `KineticTransport.integral_moment_sub_two_le`, `KineticTransport.integral_electric_mul_moment_pred_le`, `KineticTransport.integral_electric_mul_moment_pred_le_of_hls`, `KineticTransport.integral_electric_mul_moment_source_le`, `KineticTransport.integral_electric_mul_moment_source_le_L2_Lm`, `KineticTransport.eLpNorm_field_le_L2_L6`, `KineticTransport.setIntegral_eLpNorm_spaceTime_interp_le`.
- **Non-vacuity and scaling-sharpness witnesses**: `KineticTransport.unitBall_kinetic_interpolation_witness`, `KineticTransport.ball_homogeneous_moment_scaling`, `KineticTransport.not_kinetic_interpolation_of_lt`.

**Literature-linked results**

- *theorem, exact match* — Proves Lions-Perthame L^p interpolation bounds controlling macroscopic spatial densities by kinetic L^infty norms and higher velocity moments. (43 declarations; Lions & Perthame 1991; Pfaffelmoser 1992; Castella 1999)

**Sources**: [Glassey 1996](https://doi.org/10.1137/1.9781611971477), *The Cauchy Problem in Kinetic Theory*; [Cercignani, Illner & Pulvirenti 1994](https://doi.org/10.1007/978-1-4419-8524-8), *The Mathematical Theory of Dilute Gases*; [Bahouri, Chemin & Danchin 2011](https://doi.org/10.1007/978-3-642-16830-7), *Fourier Analysis and Nonlinear Partial Differential Equations*; [Lions & Perthame 1991](https://doi.org/10.1007/bf01232273), *Propagation of moments and regularity for the 3-dimensional Vlasov-Poisson system*; [Pfaffelmoser 1992](https://doi.org/10.1016/0022-0396(92)90033-j), *Global classical solutions of the Vlasov-Poisson system in three dimensions for general initial data*; [Castella 1999](https://doi.org/10.1016/s0294-1449(99)80026-2), *Propagation of space moments in the Vlasov–Poisson Equation and further results*


### Lagrangian Propagation and Differentiation of Translated Vlasov–Poisson Moments

`PaperLib.Analysis.KineticTransport.MomentPropagation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/KineticTransport/MomentPropagation.lean) · 11 public theorems · 1 definitions · 531 lines

Derivation (under standard Lean axioms) of forward-in-time integrability, continuity, spatial $L^{(d+k)/d}$ dispersive density bounds, and exact time differentiation of translated moments $M_k(t) = \iint \|x - (t + \alpha)v\|^k f(t, x, v)\,dv\,dx$ for classical Vlasov–Poisson solutions `IsClassicalVlasovPoissonOn d f I` from initial moment finiteness alone — without any auxiliary velocity-moment, current-integrability, or velocity-derivative domination hypotheses:

1. **Co-moving Galilean characteristic deviation**: along the forward characteristic launched from $p = (x_0, v_0)$ at $t = 0$, $Y(p, s) = X_0(p, s) - (s + \alpha)V_0(p, s)$ satisfies $\partial_s Y(p, s) = -(s + \alpha)E(s, X_0(p, s))$, hence $\|Y(p, s) - (x_0 - \alpha v_0)\|$ is uniformly bounded on every compact convex time set $K \subseteq I$ containing $0$.
2. **Propagation, continuity, and dispersive density bounds** (`\label{thm:kt-illner-rein-virial}`(i)): pulling back along the measure-preserving flow $\Phi_{0, s}$ expresses $M_k(s) = \iint \|Y(p, s)\|^k f_0(p)\,dp$, proving integrability and continuity for $0 \le k \le n$ and spatial $L^{(d+k)/d}(\mathbb{R}^d)$ bounds via a Fubini co-null Borel set.
3. **Exact time differentiation of translated moments** (`\label{thm:kt-illner-rein-virial}`(ii)): for $2 \le k \le n$ and $M_n(0) < \infty$, dominated differentiation of $\|Y(p, s)\|^k f_0(p)$ yields $\frac{d}{dt}\big|_I M_k(t) = -k(t + \alpha)\iint \|x - (t + \alpha)v\|^{k - 2} \langle x - (t + \alpha)v, E(t, x)\rangle f(t, x, v)\,dv\,dx$.

**Main declarations**

- `PaperLib.Analysis.KineticTransport.hasDerivWithinAt_of_approx_hasDerivWithinAt`
- `PaperLib.Analysis.KineticTransport.IsClassicalVlasovPoissonOn.lagrangianY`, `PaperLib.Analysis.KineticTransport.IsClassicalVlasovPoissonOn.hasDerivWithinAt_lagrangianY`, `PaperLib.Analysis.KineticTransport.IsClassicalVlasovPoissonOn.exists_norm_lagrangianY_sub_le`
- `PaperLib.Analysis.KineticTransport.IsClassicalVlasovPoissonOn` moment propagation: `integrable_translatedMoment_of_init`, `continuousOn_translatedMoment_of_init`, `eLpNorm_vlasovMacroscopicDensity_le_of_init_moment`, `hasDerivWithinAt_translatedMoment_of_init`

**Literature-linked results**

- *theorem, exact match* — Proves differential moment inequalities and a priori propagation of high-order velocity moments for classical Vlasov-Poisson solutions. (11 declarations; Lions & Perthame 1991; Pfaffelmoser 1992; Castella 1999)

**Sources**: [Glassey 1996](https://doi.org/10.1137/1.9781611971477), *The Cauchy Problem in Kinetic Theory*; [Cercignani, Illner & Pulvirenti 1994](https://doi.org/10.1007/978-1-4419-8524-8), *The Mathematical Theory of Dilute Gases*; [Lions & Perthame 1991](https://doi.org/10.1007/bf01232273), *Propagation of moments and regularity for the 3-dimensional Vlasov-Poisson system*; [Pfaffelmoser 1992](https://doi.org/10.1016/0022-0396(92)90033-j), *Global classical solutions of the Vlasov-Poisson system in three dimensions for general initial data*; [Castella 1999](https://doi.org/10.1016/s0294-1449(99)80026-2), *Propagation of space moments in the Vlasov–Poisson Equation and further results*


### Weighted Mass–Momentum Tensor, Determinant Lower Bound, and Kinetic Weight Calculus

`PaperLib.Analysis.KineticTransport.MomentTensor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/KineticTransport/MomentTensor.lean) · 55 public theorems · 8 definitions · 1,192 lines

Velocity moments, weighted mass–momentum tensors $A_r[g] = \int_{\mathbb{R}^3} \langle v \rangle^r \binom{1}{v} \otimes \binom{1}{v} g(v)\,dv$ on $\mathbb{R}^3$, an explicit determinant lower bound $\det(A_r[g]) \ge c_r F^{-2 - 4r/3} m^{6 + 4r/3}$ for $0 \le g \le F$ with $m = \int_{\mathbb{R}^3} g\,dv$, exact Japanese-bracket gradient and Laplacian calculus for Fokker–Planck velocity diffusion and polynomial weight conjugation, orthogonal invariance of the velocity Laplacian including specular reflection across a hyperplane, and non-vacuity and sharpness witnesses.

**Main declarations**

- Velocity moments and weighted mass–momentum tensor: `velMoment`, `kineticLift`, `weightedMassMomentumTensor`, `weightedMassMomentumTensor_isHermitian`, `weightedMassMomentumTensor_posSemidef`, `weightedMassMomentumTensor_mono_of_le`, `weightedMassMomentumTensor_det_mono_of_le`, `weightedMassMomentumTensor_det_ge_unweighted`.
- Determinant lower bound: `unweightedDetConst`, `weightedDetConst`, `det_weightedMassMomentumTensor_zero_ge`, `det_weightedMassMomentumTensor_ge`.
- Japanese-bracket weight calculus & Fokker–Planck conjugation: `contDiff_japaneseBracket_rpow`, `hasGradientAt_japaneseBracket_rpow`, `gradient_japaneseBracket_rpow`, `norm_gradient_japaneseBracket_rpow_le`, `inner_self_gradient_japaneseBracket_rpow`, `inner_gradient_japaneseBracket_rpow_eq_zero`, `laplacian_japaneseBracket_rpow`, `laplacian_japaneseBracket_rpow_fin_three`, `abs_laplacian_japaneseBracket_rpow_le`, `laplacian_japaneseBracket_rpow_le_of_nonneg`, `laplacian_japaneseBracket_rpow_mul_coord`, `inv_mul_gradient_japaneseBracket_rpow`, `norm_inv_mul_gradient_japaneseBracket_rpow_le`, `mul_laplacian_inv_japaneseBracket_rpow`, `abs_mul_laplacian_inv_japaneseBracket_rpow_le`, `logWeightDrift`, `norm_logWeightDrift_le`, `inner_self_logWeightDrift`, `inner_logWeightDrift_eq_zero`, `laplacian_comp_orthogonal`, `specularReflectionEquiv`, `det_specularReflectionEquiv`, `japaneseBracket_specularReflectionEquiv`.
- Non-vacuity and sharpness witnesses: `unitBall_det_weightedMassMomentumTensor_pos`, `weightedMassMomentumTensor_zero_det`, `exists_signed_det_weightedMassMomentumTensor_neg`.

**Literature-linked results**

- *theorem, close match* — Proves symmetry, Galilean shift transformations, positive semidefiniteness, trace identities, and divergence-form moment hierarchy equations. (55 declarations; Levermore 1996; Lions & Perthame 1991; Serre 2018)

**Sources**: [Cercignani 1988](https://doi.org/10.1007/978-1-4612-1039-9), *The Boltzmann Equation and Its Applications*; [Cercignani, Illner & Pulvirenti 1994](https://doi.org/10.1007/978-1-4419-8524-8), *The Mathematical Theory of Dilute Gases*; [Glassey 1996](https://doi.org/10.1137/1.9781611971477), *The Cauchy Problem in Kinetic Theory*; [Levermore 1996](https://doi.org/10.1007/bf02179552), *Moment closure hierarchies for kinetic theories*; [Lions & Perthame 1991](https://doi.org/10.1007/bf01232273), *Propagation of moments and regularity for the 3-dimensional Vlasov-Poisson system*; [Serre 2018](https://doi.org/10.1016/j.matpur.2018.06.025), *Compensated integrability. Applications to the Vlasov–Poisson equation and other models in mathematical physics*


### General-Dimension Newtonian Force Fields, Splitting Bounds, and Divergence Identities

`PaperLib.Analysis.KineticTransport.NewtonianField` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/KineticTransport/NewtonianField.lean) · 37 public theorems · 6 definitions · 1,377 lines

Flags: 1 formalization caveat

Reusable (under standard Lean axioms) analytical estimates and divergence identities for the $d$-dimensional repulsive Newtonian force kernel and field on `EuclideanSpace ℝ (Fin d)` in kinetic transport and Vlasov--Poisson theory:

1. **General-$d$ repulsive Newtonian kernel and field**: `newtonianForceKernel` and `newtonianField` (matching `-∇(TauCeti.newtonianKernel d)` for `d ≠ 2` and `coulombField` at `d = 3`).
2. **$L^p \cap L^q \to L^\infty$ splitting estimates** (`1 ≤ p < d < q ≤ ∞`): scale-invariant bounds `‖newtonianField d ρ x‖ ≤ C ‖ρ‖_p^θ ‖ρ‖_q^{1-θ}` with `θ = p(q - d)/(d(q - p))` for finite `q > d`, and `p/d` for `q = ∞`.
3. **Glassey / Beale--Kato--Majda logarithmic gradient bound** (`d ≥ 2`): smooth radial cutoff splitting, differentiability of `newtonianField d ρ`, and logarithmic gradient bounds.
4. **Pointwise divergence `div(E_d[ρ]) = ρ` and whole-space integration by parts** (`d ≥ 2`): orthonormal sum and `LinearMap.trace` identities, plus `∫ ⟪E_d[ρ], ∇φ⟫ = -∫ ρ φ`.
5. **Non-vacuity and scaling-sharpness witnesses**: unit-ball witness (`d ≥ 2`), dilation covariance, and exponent sharpness.

**Main declarations**

- `KineticTransport.newtonianForceKernel`, `KineticTransport.newtonianField`, `KineticTransport.newtonianForceKernel_smul`, `KineticTransport.newtonianForceKernel_eq_neg_gradient_newtonianKernel`, `KineticTransport.enorm_newtonianField_le_rieszPotential`
- `KineticTransport.enorm_newtonianField_le_Lp_mul_Lq`, `KineticTransport.norm_newtonianField_le_Lp_mul_Lq`, `KineticTransport.enorm_newtonianField_le_Lp_mul_Linfty`, `KineticTransport.norm_newtonianField_le_Lp_mul_Linfty`, `KineticTransport.enorm_newtonianField_le_L1_mul_Linfty`, `KineticTransport.norm_newtonianField_le_L1_mul_Linfty`
- `KineticTransport.differentiable_newtonianField`, `KineticTransport.norm_fderiv_newtonianField_le_split`, `KineticTransport.norm_fderiv_newtonianField_le_log`, `KineticTransport.norm_fderiv_newtonianField_le_log_scaleInvariant`
- `KineticTransport.sum_inner_fderiv_newtonianField_eq`, `KineticTransport.trace_fderiv_newtonianField_eq`, `KineticTransport.integral_inner_newtonianField_gradient_eq_neg_integral_mul`
- `KineticTransport.newtonianField_indicator_unitBall_witness`, `KineticTransport.newtonianField_comp_smul`, `KineticTransport.newtonianField_exponent_sharpness_witness`

**Literature-linked results**

- *theorem, exact match* — Proves antisymmetry, radial decay, weak-L^{d/(d-1)} Young convolution estimates, and Holder/log-Lipschitz regularity bounds for the Newtonian force field. (37 declarations; Lions & Perthame 1991; Pfaffelmoser 1992; Loeper 2006)

**Sources**: [Glassey 1996](https://doi.org/10.1137/1.9781611971477), *The Cauchy Problem in Kinetic Theory*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Bahouri, Chemin & Danchin 2011](https://doi.org/10.1007/978-3-642-16830-7), *Fourier Analysis and Nonlinear Partial Differential Equations*; [Lions & Perthame 1991](https://doi.org/10.1007/bf01232273), *Propagation of moments and regularity for the 3-dimensional Vlasov-Poisson system*; [Pfaffelmoser 1992](https://doi.org/10.1016/0022-0396(92)90033-j), *Global classical solutions of the Vlasov-Poisson system in three dimensions for general initial data*; [Loeper 2006](https://doi.org/10.1016/j.matpur.2006.01.005), *Uniqueness of the solution to the Vlasov–Poisson system with bounded density*


### Higher-Dimensional Newtonian Potentials, $L^2$ Energy, and Antisymmetric Virial Pairing

`PaperLib.Analysis.KineticTransport.NewtonianPotential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/KineticTransport/NewtonianPotential.lean) · 31 public theorems · 10 definitions · 1,493 lines

Under standard Lean axioms, potential-theoretic identities and energy estimates for `U_d[ρ] = -(G_d ⋆ ρ)` associated with `newtonianField d ρ` on `EuclideanSpace ℝ (Fin d)`:

1. **Definition & integral representation**: `newtonianPotential` and its integral formula.
2. **Regularity, Poisson equation, and gradient**: `C^k` smoothing, `Δ U_d[ρ] = ρ`, and `∇ U_d[ρ] = newtonianField d ρ` for `ρ ∈ C_c^1` and `ρ ∈ C^1 ∩ W^{1,∞} ∩ L^1`.
3. **Decay & $L^2$ energy** (`d ≥ 3`): `O(‖x‖^{2-d})` / `O(‖x‖^{1-d})` decay and `E_d[ρ] ∈ L^2(ℝ^d)` for `ρ ∈ L^1 ∩ L^∞` via `K_d = K_d 1_{B_1} + K_d 1_{B_1^c}`.
4. **Antisymmetric virial pairing**: `∫ U_d[ρ] ρ = -∫ ‖E_d[ρ]‖²` and `∫ ⟪x, E_d[ρ]⟫ ρ = ((2 - d)/2) ∫ U_d[ρ] ρ = ((d - 2)/2) ∫ ‖E_d[ρ]‖² ≥ 0`.
5. **Energy positivity & continuity derivative**: `0 < ∫ ‖E_d[ρ]‖²` for `0 < ∫ ρ` and `d/dt (1/2 ∫ ‖E_d[ρ(t)]‖²) = -∫ ⟪E_d[ρ(t)], j(t)⟫`.
6. **Non-vacuity & sharpness witnesses**: radial `C_c^∞` bump and `d = 2` non-`L^2`.

**Main declarations**

- `KineticTransport.newtonianPotential`, `KineticTransport.newtonianPotential_eq_integral`, `KineticTransport.contDiff_newtonianPotential`, `KineticTransport.laplacian_newtonianPotential_eq`
- `KineticTransport.hasFDerivAt_newtonianPotential_of_integrable`, `KineticTransport.gradient_newtonianPotential_eq_of_integrable`, `KineticTransport.contDiff_newtonianPotential_of_integrable`, `KineticTransport.hasFDerivAt_newtonianPotential`, `KineticTransport.gradient_newtonianPotential_eq`
- `KineticTransport.abs_newtonianPotential_le_of_support`, `KineticTransport.norm_newtonianField_le_of_support`, `KineticTransport.memLp_two_newtonianField`
- `KineticTransport.integral_newtonianPotential_mul_eq_neg_integral_norm_sq_of_integrable`, `KineticTransport.integral_inner_newtonianField_mul_eq_virial_of_integrable`, `KineticTransport.integral_inner_newtonianField_mul_eq_mul_integral_norm_sq`
- `KineticTransport.integral_norm_sq_newtonianField_pos`, `KineticTransport.hasDerivWithinAt_fieldEnergy_of_continuity`
- `KineticTransport.newtonianField_bump_energy_pos_witness`, `KineticTransport.not_integrableOn_norm_sq_newtonianForceKernel_two`

**Literature-linked results**

- *theorem, exact match* — Proves weak and classical differentiation under the integral sign linking the gradient of the Newtonian potential to the Newtonian force field and Poisson energy identities. (31 declarations; Lions & Perthame 1991; Loeper 2006; Brenier 2000)

**Sources**: [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Glassey 1996](https://doi.org/10.1137/1.9781611971477), *The Cauchy Problem in Kinetic Theory*; [Lions & Perthame 1991](https://doi.org/10.1007/bf01232273), *Propagation of moments and regularity for the 3-dimensional Vlasov-Poisson system*; [Loeper 2006](https://doi.org/10.1016/j.matpur.2006.01.005), *Uniqueness of the solution to the Vlasov–Poisson system with bounded density*; [Brenier 2000](https://doi.org/10.1080/03605300008821529), *Convergence of the Vlasov-Poisson system to the incompressible Euler equations*


### Backward Characteristic Flow and Joint Regularity for Nonlocal 1D Transport

`PaperLib.Analysis.KineticTransport.NonlocalTransport.Characteristics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/KineticTransport/NonlocalTransport/Characteristics.lean) · 10 public theorems · 1 definitions · 696 lines

Backward characteristic trajectories, forward-backward flow inversion, spatial $C^1$ regularity, the backward characteristic transport equation, and joint $C^1$ regularity on $[0, T] \times P \times \mathbb{R}$ for parameter-preserving one-dimensional transport $\partial_t f(t, \eta, r) + \partial_r(V(t, \eta, r)\, f(t, \eta, r)) = 0$.

**Main declarations**

- `KineticTransport.backwardChar`, `KineticTransport.backwardChar_def`, `KineticTransport.backwardChar_apply`, and `KineticTransport.backwardChar_zero`: backward characteristic map $r_0(t, \eta, r) = \mathrm{nonautFlow}(s \mapsto V(s, \eta, \cdot), 0, T, t, r, 0)$ and its initial-time evaluation at $t = 0$.
- `KineticTransport.nonautFlow_zero_backwardChar`, `KineticTransport.backwardChar_nonautFlow_zero`, and `KineticTransport.bijective_backwardChar`: forward-backward flow inversion identities and spatial bijectivity on $\mathbb{R}$ for every $(t, \eta) \in [0, T] \times P$.
- `KineticTransport.contDiff_nonautFlow_frozen` and `KineticTransport.contDiff_backwardChar_r`: spatial $C^1$ regularity of the frozen-parameter flow and $r \mapsto r_0(t, \eta, r)$.
- `KineticTransport.hasDerivWithinAt_backwardChar_time`: characteristic transport equation $\partial_t\big|_{[0, T]} r_0(t, \eta, r) + V(t, \eta, r)\, \partial_r r_0(t, \eta, r) = 0$.
- `KineticTransport.contDiffOn_backwardChar`: joint $C^1$ regularity of $(t, \eta, r) \mapsto r_0(t, \eta, r)$ on $[0, T] \times P \times \mathbb{R}$ via the Banach-space implicit function theorem.

**Literature-linked results**

- *theorem, close match* — Proves forward-backward characteristic flow inversion, spatial bijectivity, joint C^1 regularity, and the backward characteristic transport PDE. (10 declarations; DiPerna & Lions 1989; Ambrosio 2004; Laurent 2007)

**Sources**: [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Bahouri, Chemin & Danchin 2011](https://doi.org/10.1007/978-3-642-16830-7), *Fourier Analysis and Nonlinear Partial Differential Equations*; [DiPerna & Lions 1989](https://doi.org/10.1007/bf01393835), *Ordinary differential equations, transport theory and Sobolev spaces*; [Ambrosio 2004](https://doi.org/10.1007/s00222-004-0367-2), *Transport equation and Cauchy problem for BV vector fields*; [Laurent 2007](https://doi.org/10.1080/03605300701318955), *Local and Global Existence for an Aggregation Equation*


### One-Dimensional Slab Radiative Transport

`PaperLib.Analysis.KineticTransport.OneDimSlab` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/KineticTransport/OneDimSlab.lean) · 69 public theorems · 3 definitions · 1,088 lines

Stationary one-dimensional radiative and kinetic transport on a finite specular slab $[0, B] \times [-1, 1]$: angular moments and Cauchy–Schwarz dissipation on $[-1, 1]$, finite-slab specular mild solutions (`slabMildSol`), linearity, maximum/comparison principles, characteristic ODE and boundary-value uniqueness, spatial continuity of angular moments, concrete radiative flux witnesses, and grazing-angle joint discontinuity sharpness at $(0, 0)$.

**Main declarations**

- Angular moments: `slabAngleAvg`, `slabFlux`, `slabAngleAvg_eq_setIntegral_Icc`, `slabAngleAvg_eq_setIntegral_Ioo`, `slabAngleAvg_eq_neg_add_pos`, `slabFlux_eq_pos_sub_neg`, `slabAngleAvg_const`, `slabAngleAvg_id`, `slabAngleAvg_sq`, `slabFlux_const`, `slabFlux_id`, `sq_slabAngleAvg_le`, `sq_slabFlux_le_sub_const`, `slabAngleAvg_sub_sq_eq`.
- Finite-slab mild solution: `slabMildSol`, `slabMildSol_zero_left`, `slabMildSol_specular`, `slabMildSol_const`, `slabMildSol_eq_add`, `slabMildSol_add`, `slabMildSol_sub`, `slabMildSol_nonneg`, `slabMildSol_mono`, `slabMildSol_mem_Icc`, `slabMildSol_eq_exp_mul_primitive`, `hasDerivWithinAt_slabMildSol`, `hasDerivAt_slabMildSol`, `slabMildSol_char_ode`, `contDiffOn_slabMildSol`, `slabMildSol_unique`, `continuousOn_slabMildSol_x_of_integrableOn`, `aestronglyMeasurable_slabMildSol`, `aestronglyMeasurable_uncurry_slabMildSol`, `abs_slabMildSol_le`, `continuousOn_slabAngleAvg_slabMildSol`, `continuousOn_slabFlux_slabMildSol`.
- Witnesses & grazing sharpness: `slabFlux_slabMildSol_witness`, `tendsto_slabMildSol_grazing_neg`, `not_continuousWithinAt_slabMildSol_grazing`, `not_continuousOn_slabMildSol_grazing`, `not_contDiffOn_slabMildSol_grazing`.

**Literature-linked results**

- *theorem, exact match* — Proves directional ODE satisfaction, boundary trace matching, positivity, maximum principles, and L^1/L^infty contractivity of the slab transport resolvent. (69 declarations; Bardos, Santos & Sentis 1984; Esposito, Lebowitz & Marra 1994; Arkeryd & Nouri 1995)

**Sources**: [Bensoussan, Lions & Papanicolaou 2011](https://doi.org/10.1090/chel/374), *Asymptotic Analysis for Periodic Structures*; [Cercignani 1988](https://doi.org/10.1007/978-1-4612-1039-9), *The Boltzmann Equation and Its Applications*; [Bardos, Santos & Sentis 1984](https://doi.org/10.1090/s0002-9947-1984-0743736-0), *Diffusion Approximation and Computation of the Critical Size*; [Esposito, Lebowitz & Marra 1994](https://doi.org/10.1007/bf02099789), *Hydrodynamic limit of the stationary Boltzmann equation in a slab*; [Arkeryd & Nouri 1995](https://doi.org/10.1512/iumj.1995.44.2010), *A compactness result related to the stationary Boltzmann equations in a slab, with applications to the existence theory*


### Periodic Spatial Box Geometry, Operators, and Integration by Parts

`PaperLib.Analysis.KineticTransport.PeriodicBox` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/KineticTransport/PeriodicBox.lean) · 55 public theorems · 6 definitions · 688 lines

In Lean with standard axioms, periodic spatial box geometry and integration-by-parts calculus on $[0, L]^d \subseteq \mathbb{R}^d$:

1. Closed and half-open boxes (`KineticTransport.periodicBox`, `KineticTransport.periodicHalfOpenBox`), compactness, Borel measurability, Lebesgue volume `L ^ d`, and null boundary equivalence.
2. Box periodicity (`KineticTransport.IsBoxPeriodic`) with algebraic and Fréchet-derivative closure.
3. Coordinate-direction translation invariance, vanishing of periodic directional derivatives, and periodic product integration by parts.
4. Spatial differential operators (`KineticTransport.spatialGrad`, `KineticTransport.spatialDiv`, `KineticTransport.spatialLaplacian`), the periodic divergence theorem, Green's identity, Dirichlet energy identity, and 1D periodic interval-integral helpers.

**Main declarations**

- `KineticTransport.periodicBox`, `KineticTransport.periodicHalfOpenBox`, `KineticTransport.volume_periodicBox`, `KineticTransport.IsBoxPeriodic`.
- `KineticTransport.spatialGrad`, `KineticTransport.spatialDiv`, `KineticTransport.spatialLaplacian`, `KineticTransport.setIntegral_periodicBox_div_eq_zero`, `KineticTransport.setIntegral_periodicBox_mul_div_eq_neg_inner_grad`, `KineticTransport.setIntegral_periodicBox_mul_neg_laplacian_eq_inner_grad`, `KineticTransport.setIntegral_periodicBox_norm_sq_spatialGrad_eq`.

**Literature-linked results**

- *theorem, close match* — Proves translation invariance of box integrals, vanishing of periodic divergences and gradients on the torus, and periodic integration-by-parts identities. (55 declarations; Brenier 2000; Loeper 2006)

**Sources**: [Bensoussan, Lions & Papanicolaou 2011](https://doi.org/10.1090/chel/374), *Asymptotic Analysis for Periodic Structures*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Brenier 2000](https://doi.org/10.1080/03605300008821529), *Convergence of the Vlasov-Poisson system to the incompressible Euler equations*; [Loeper 2006](https://doi.org/10.1016/j.matpur.2006.01.005), *Uniqueness of the solution to the Vlasov–Poisson system with bounded density*


### Periodic Electrostatic Stress Integration by Parts and Potential-Pairing Evolution

`PaperLib.Analysis.KineticTransport.PeriodicElectricStress` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/KineticTransport/PeriodicElectricStress.lean) · 13 public theorems · 0 definitions · 1,010 lines

In Lean with standard axioms, stationary and evolutionary periodic electrostatic identities on $[0, L]^d$ required for Brenier's modulated energy identity:

1. **Parametric box-integral differentiation**: dominated differentiation under $\int_{[0, L]^d}$ on convex time sets $I \subseteq \mathbb{R}$, together with joint spacetime continuity of spatial gradients and mixed partial derivatives $\nabla_x \partial_t \psi$ for $C^2$ potentials.
2. **Stationary $C^2$ Clairaut Maxwell-stress identity**: `KineticTransport.setIntegral_periodicBox_neg_laplacian_mul_inner_neg_grad`, proving $-\int_{[0, L]^d} (-\Delta \delta\varphi)\langle u_e, -\nabla\delta\varphi\rangle\, dx = \int_{[0, L]^d} (\langle D u_e \, \delta E, \delta E\rangle - \frac{1}{2}(\nabla \cdot u_e)\|\delta E\|^2)\, dx$ using only $C^2$ regularity of $\delta\varphi$ and $C^1$ regularity of $u_e$ (avoiding third derivatives of $\delta\varphi$).
3. **Electrostatic cross and Euler–Poisson self-energy evolution**: `KineticTransport.hasDerivWithinAt_periodicBox_electric_cross` and `KineticTransport.hasDerivWithinAt_periodicBox_electric_ep_self`, differentiating $\int_{[0, L]^d} \langle \nabla\varphi, \nabla\psi_e\rangle\, dx$ and $\frac{1}{2}\int_{[0, L]^d} \|\nabla\psi_e\|^2\, dx$ via Green's identity against the Vlasov and Euler–Poisson continuity equations without assuming any Poisson PDE on $\partial_t \varphi$ or $\partial_t \psi_e$.

**Main declarations**

- `KineticTransport.hasDerivWithinAt_setIntegral_periodicBox`.
- `KineticTransport.setIntegral_periodicBox_neg_laplacian_mul_inner_neg_grad`.
- `KineticTransport.hasDerivWithinAt_periodicBox_electric_cross`, `KineticTransport.hasDerivWithinAt_periodicBox_electric_ep_self`.

**Literature-linked results**

- *theorem, exact match* — Proves symmetric Maxwell electric-stress divergence identities and periodic quadratic commutator bounds against smooth velocity fields on the flat torus. (13 declarations; Brenier 2000; Loeper 2006)

**Sources**: [Glassey 1996](https://doi.org/10.1137/1.9781611971477), *The Cauchy Problem in Kinetic Theory*; [Villani 2003](https://doi.org/10.1090/gsm/058), *Topics in Optimal Transportation*; [Brenier 2000](https://doi.org/10.1080/03605300008821529), *Convergence of the Vlasov-Poisson system to the incompressible Euler equations*; [Loeper 2006](https://doi.org/10.1016/j.matpur.2006.01.005), *Uniqueness of the solution to the Vlasov–Poisson system with bounded density*


### Periodic Modulated Energy Grönwall Stability and Dimension Sharpness

`PaperLib.Analysis.KineticTransport.PeriodicModulatedEnergy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/KineticTransport/PeriodicModulatedEnergy.lean) · 4 public theorems · 0 definitions · 1,061 lines

Quantitative Grönwall stability theorems for Brenier's modulated energy functional, dimension-sharp spectral bounds, and explicit smooth periodic examples on $[0, L]^d$:

1. **Symmetric matrix trace-shifted quadratic-form bounds**:
- Frobenius-norm inequality $|w^\top A w - \frac{1}{2}\mathrm{tr}(A)\|w\|^2| \le \|A\|_{\mathrm{HS}}\|w\|^2$ for symmetric $A$ in dimension $d \le 4$.
- Spectral/operator-norm inequality $|w^\top A w - \frac{1}{2}\mathrm{tr}(A)\|w\|^2| \le \frac{1}{2}\max(2, d)\|A\|_{\mathrm{op}}\|w\|^2$ in arbitrary dimension $d$.
2. **Modulated energy Grönwall stability and weak–strong uniqueness**:
- `KineticTransport.periodicModulatedEnergy_le_exp_frob` ($d \le 4$): $\mathcal{H}(t) \le \mathcal{H}(0)\exp(\int_0^t \kappa(s)\, ds)$ for $\kappa(s) \ge 2\|d(u_e(s))\|_{L^\infty_x(\mathrm{HS})}$.
- `KineticTransport.periodicModulatedEnergy_le_exp_opNorm` (all $d$): $\mathcal{H}(t) \le \mathcal{H}(0)\exp(\int_0^t \kappa(s)\, ds)$ for $\kappa(s) \ge \max(2, d)\|d(u_e(s))\|_{L^\infty_x(\mathrm{op})}$.
3. **Sharpness and explicit smooth examples**:
- `KineticTransport.strainQuad_minus_half_div_witness_3d`: 3D diagonal strain example showing the operator-norm Grönwall prefactor $d = 3$ cannot be lowered to $2$.
- `KineticTransport.periodicModulatedEnergy_nontrivial_witness_1d`: explicit smooth positive $2\pi$-periodic Vlasov–Poisson and pressureless Euler–Poisson pair with $\mathcal{H}(0) > 0$.

**Main declarations**

- `KineticTransport.periodicModulatedEnergy_le_exp_frob`, `KineticTransport.periodicModulatedEnergy_le_exp_opNorm`.
- `KineticTransport.strainQuad_minus_half_div_witness_3d`, `KineticTransport.periodicModulatedEnergy_nontrivial_witness_1d`.

**Literature-linked results**

- *theorem, exact match* — Proves Brenier's periodic modulated-energy differential inequality and exponential Gronwall stability estimate for smooth periodic Vlasov-Poisson solutions. (4 declarations; Brenier 2000; Loeper 2006)

**Sources**: [Villani 2003](https://doi.org/10.1090/gsm/058), *Topics in Optimal Transportation*; [Glassey 1996](https://doi.org/10.1137/1.9781611971477), *The Cauchy Problem in Kinetic Theory*; [Brenier 2000](https://doi.org/10.1080/03605300008821529), *Convergence of the Vlasov-Poisson system to the incompressible Euler equations*; [Loeper 2006](https://doi.org/10.1016/j.matpur.2006.01.005), *Uniqueness of the solution to the Vlasov–Poisson system with bounded density*


### Symmetric Strain Matrix, Modulated Energy, and Macroscopic Discrepancy Bounds

`PaperLib.Analysis.KineticTransport.PeriodicStrainEnergy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/KineticTransport/PeriodicStrainEnergy.lean) · 44 public theorems · 9 definitions · 909 lines

In Lean with standard axioms, the symmetric velocity-gradient strain tensor, Brenier's periodic modulated energy functional, macroscopic momentum-field discrepancy, and periodic $L^2$–$H^1$–$\dot H^{-1}$ density interpolation on $[0, L]^d$:

1. **Symmetric strain tensor and norms**: `KineticTransport.strainMatrix`, symmetry, quadratic form identity `dotProduct (WithLp.ofLp w) (strainMatrix d u x *ᵥ WithLp.ofLp w)`, trace identity `(strainMatrix d u x).trace = spatialDiv d u x`, operator/spectral norm `KineticTransport.strainOpNorm` (equal to the spectral radius of `strainMatrix`), Frobenius norm `KineticTransport.strainFrobNorm`, and periodic box suprema `KineticTransport.strainOpSup` and `KineticTransport.strainFrobSup` (agreeing with global suprema on $\mathbb{R}^d$).
2. **Modulated energy and macroscopic discrepancy**: `KineticTransport.periodicKineticModulatedEnergy`, `KineticTransport.periodicElectricModulatedEnergy`, `KineticTransport.periodicModulatedEnergy`, `KineticTransport.periodicMacroDiscrepancySq`, nonnegativity, exact expansion relative to `KineticTransport.periodicTotalVlasovEnergy`, Cauchy–Schwarz inequality `KineticTransport.periodicMacroDiscrepancySq_le_two_mul_periodicModulatedEnergy`, and periodic $L^2$–$H^1$–$\dot H^{-1}$ density interpolation `KineticTransport.periodicBox_density_diff_L2_pow_four_le`.

**Main declarations**

- `KineticTransport.strainMatrix`, `KineticTransport.strainOpNorm`, `KineticTransport.strainFrobNorm`, `KineticTransport.strainOpSup`, `KineticTransport.strainFrobSup`.
- `KineticTransport.periodicKineticModulatedEnergy`, `KineticTransport.periodicElectricModulatedEnergy`, `KineticTransport.periodicModulatedEnergy`, `KineticTransport.periodicMacroDiscrepancySq`, `KineticTransport.periodicModulatedEnergy_eq_totalVlasovEnergy_sub`, `KineticTransport.periodicMacroDiscrepancySq_le_two_mul_periodicModulatedEnergy`, `KineticTransport.periodicBox_density_diff_L2_pow_four_le`.

**Literature-linked results**

- *theorem, exact match* — Proves quadratic form bounds controlled by the symmetric strain supremum, nonnegativity, and coercivity properties of Brenier's periodic modulated energy. (44 declarations; Brenier 2000; Loeper 2006)

**Sources**: [Villani 2003](https://doi.org/10.1090/gsm/058), *Topics in Optimal Transportation*; [Glassey 1996](https://doi.org/10.1137/1.9781611971477), *The Cauchy Problem in Kinetic Theory*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Brenier 2000](https://doi.org/10.1080/03605300008821529), *Convergence of the Vlasov-Poisson system to the incompressible Euler equations*; [Loeper 2006](https://doi.org/10.1016/j.matpur.2006.01.005), *Uniqueness of the solution to the Vlasov–Poisson system with bounded density*


### Periodic Vlasov–Poisson, Pressureless Euler–Poisson, and Conservation Laws

`PaperLib.Analysis.KineticTransport.PeriodicVlasovPoisson` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/KineticTransport/PeriodicVlasovPoisson.lean) · 22 public theorems · 6 definitions · 1,251 lines

Flags: 1 formalization caveat

In Lean with standard axioms, the periodic Vlasov–Poisson and pressureless Euler–Poisson systems on $[0, L]^d$ and exact conservation laws along smooth periodic solutions:

1. **Systems and equivalences**: `KineticTransport.periodicBackgroundDensity`, `KineticTransport.IsPeriodicVlasovPoissonOn`, `KineticTransport.IsPeriodicPressurelessEPOn`, and equivalence between the non-conservative velocity form and the conservative momentum flux form of pressureless Euler–Poisson (`KineticTransport.isPeriodicPressurelessEPOn_momentum_conservative`).
2. **Clairaut commutativity and exact conservation laws**: exact conservation of total mass (`KineticTransport.periodicTotalMass_eq`), total momentum (`KineticTransport.periodicTotalMomentum_eq`), and total kinetic-plus-electrostatic energy (`KineticTransport.periodicTotalVlasovEnergy_eq`) along any `KineticTransport.IsPeriodicVlasovPoissonOn` solution with $C^1$ distribution and $C^2$ potential.

**Main declarations**

- `KineticTransport.periodicBackgroundDensity`, `KineticTransport.IsPeriodicVlasovPoissonOn`, `KineticTransport.IsPeriodicPressurelessEPOn`, `KineticTransport.isPeriodicPressurelessEPOn_momentum_conservative`.
- `KineticTransport.periodicTotalMass`, `KineticTransport.periodicTotalMass_eq`, `KineticTransport.periodicTotalMomentum`, `KineticTransport.periodicTotalMomentum_eq`, `KineticTransport.periodicTotalVlasovEnergy`, `KineticTransport.periodicTotalVlasovEnergy_eq`.

**Literature-linked results**

- *theorem, exact match* — Proves total mass conservation, charge neutrality, momentum balance, and total kinetic-electrostatic energy conservation on the periodic box. (22 declarations; Brenier 2000; Loeper 2006; Bardos & Degond 1985)

**Sources**: [Glassey 1996](https://doi.org/10.1137/1.9781611971477), *The Cauchy Problem in Kinetic Theory*; [Villani 2003](https://doi.org/10.1090/gsm/058), *Topics in Optimal Transportation*; [Brenier 2000](https://doi.org/10.1080/03605300008821529), *Convergence of the Vlasov-Poisson system to the incompressible Euler equations*; [Loeper 2006](https://doi.org/10.1016/j.matpur.2006.01.005), *Uniqueness of the solution to the Vlasov–Poisson system with bounded density*; [Bardos & Degond 1985](https://doi.org/10.1016/s0294-1449(16)30405-x), *Global existence for the Vlasov-Poisson equation in 3 space variables with small initial data*


### Planck Blackbody Distribution and Stefan--Boltzmann Integral Identities

`PaperLib.Analysis.KineticTransport.PlanckDistribution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/KineticTransport/PlanckDistribution.lean) · 34 public theorems · 7 definitions · 632 lines

Flags: 2 formalization caveats

This module defines the dimensionless Bose--Einstein spectral kernel `x ↦ x ^ 3 / (Real.exp x - 1)`, the dimensional Planck blackbody radiance `B(ν, T) = (2 h ν^3 / c^2) / (exp(h ν / (k T)) - 1)`, the radiation constant `a_r = 8 π^5 k^4 / (15 h^3 c^3)`, and the dimensionless Planck function `B̂(ν, T) = (15 / (4 π^5)) ν^3 / (exp(ν / T) - 1)`, together with their temperature derivatives and exact Stefan--Boltzmann integral identities over `(0, ∞)`.

**Main declarations**

- `KineticTransport.planckKernel`: `x ↦ x ^ 3 / (Real.exp x - 1)`.
- `KineticTransport.integral_planckKernel`: `∫ x in Set.Ioi (0 : ℝ), planckKernel x = Real.pi ^ 4 / 15`.
- `KineticTransport.planckDerivKernel`: `x ↦ x ^ 4 * exp x / (exp x - 1) ^ 2`.
- `KineticTransport.integral_planckDerivKernel`: `∫ x in Set.Ioi (0 : ℝ), planckDerivKernel x = 4 * Real.pi ^ 4 / 15`.
- `KineticTransport.radiationConstant`: `8 * π ^ 5 * k ^ 4 / (15 * h ^ 3 * c ^ 3)`.
- `KineticTransport.planckDistribution`, `KineticTransport.planckDistributionDerivT`: dimensional Planck radiance and its temperature derivative `∂_T B(ν, T)`.
- `KineticTransport.integral_four_pi_mul_planckDistribution`: `∫ ν in Ioi 0, 4 * π * planckDistribution h k c ν T = radiationConstant h k c * c * T ^ 4`.
- `KineticTransport.integral_four_pi_mul_planckDistributionDerivT`: `∫ ν in Ioi 0, 4 * π * planckDistributionDerivT h k c ν T = 4 * a_r * c * T ^ 3`.
- `KineticTransport.dimensionlessPlanck`, `KineticTransport.dimensionlessPlanckDerivT`: dimensionless Planck function and its temperature derivative satisfying `∫ ν in Ioi 0, 4 * π * dimensionlessPlanck ν T = T ^ 4` and `∫ ν in Ioi 0, 4 * π * dimensionlessPlanckDerivT ν T = 4 * T ^ 3`.

**Literature-linked results**

- *theorem, exact match* — Proves smoothness at the origin, Bose geometric-series expansion, Riemann zeta evaluation of the fourth-power integral, Wien scaling, and the Stefan-Boltzmann T^4 law. (34 declarations; Marr & Wilkin 2012; Tirnakli, Büyükkiliç & Demirhan 1997)

**Sources**: [Bratteli & Robinson 1997](https://doi.org/10.1007/978-3-662-03444-6), *Operator Algebras and Quantum Statistical Mechanics*; [Ellis 1985](https://doi.org/10.1007/978-1-4613-8533-2), *Entropy, Large Deviations, and Statistical Mechanics*; [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*; [Marr & Wilkin 2012](https://doi.org/10.1119/1.3696974), *A better presentation of Planck's radiation law*; [Tirnakli, Büyükkiliç & Demirhan 1997](https://doi.org/10.1016/s0378-4371(97)00038-1), *Generalized distribution functions and an alternative approach to generalized Planck radiation law*


### Univariate Polynomial Heat Operator

`PaperLib.Analysis.KineticTransport.PolynomialHeatOp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/KineticTransport/PolynomialHeatOp.lean) · 22 public theorems · 2 definitions · 514 lines

This module develops the univariate polynomial heat (Appell) operator $\mathcal{T}_s = \exp(\frac{s}{2}\partial_X^2)$ on $\mathbb{R}[X]$, including its explicit finite differential series, one-parameter group law $\mathcal{T}_s \circ \mathcal{T}_t = \mathcal{T}_{s+t}$, commutation with differentiation, multiplication-by-$X$ recurrence, degree and monicity invariance, and the one-dimensional heat PDE satisfied by $(x, s) \mapsto (\mathcal{T}_s P)(x)$.

**Main declarations**

- `KineticTransport.heatPolyOp`, `KineticTransport.heatPolyOp_def`, `KineticTransport.heatPolyOp_eq_sum_range`
- `KineticTransport.heatPolyOp_zero`, `KineticTransport.heatPolyOp_C`, `KineticTransport.heatPolyOp_one`, `KineticTransport.heatPolyOp_X`, `KineticTransport.heatPolyOp_X_pow`, `KineticTransport.heatPolyOp_X_sq`, `KineticTransport.heatPolyOp_X_cube`, `KineticTransport.heatPolyOp_neg_X_sub_C_sq`
- `KineticTransport.heatPolyOp_derivative`, `KineticTransport.heatPolyOp_X_mul`, `KineticTransport.heatPolyOp_comp`, `KineticTransport.heatPolyOp_neg_apply_self`, `KineticTransport.heatPolyOp_apply_neg_self`
- `KineticTransport.natDegree_heatPolyOp`, `KineticTransport.heatPolyOp_ne_zero_iff`, `KineticTransport.degree_heatPolyOp`, `KineticTransport.leadingCoeff_heatPolyOp`, `KineticTransport.Monic.heatPolyOp`
- `KineticTransport.hasDerivAt_eval_heatPolyOp_var`, `KineticTransport.hasDerivAt_eval_heatPolyOp_param`

**Literature-linked results**

- *theorem, close match* — Proves linearity, degree preservation, semigroup groupoid additivity in variance theta, commutation with differentiation, and exact agreement with Gaussian expectation. (22 declarations; Levermore 1996; Chalons, Fox, Laurent et al. 2017)

**Sources**: [Cercignani 1988](https://doi.org/10.1007/978-1-4612-1039-9), *The Boltzmann Equation and Its Applications*; [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*; [Levermore 1996](https://doi.org/10.1007/bf02179552), *Moment closure hierarchies for kinetic theories*; [Chalons, Fox, Laurent et al. 2017](https://doi.org/10.1137/16m109209x), *Multivariate Gaussian Extended Quadrature Method of Moments for Turbulent Disperse Multiphase Flow*


### Relativistic Free-Flow Dispersion, Velocity-Ball Change of Variables, and Boundary $C^1$ Extension

`PaperLib.Analysis.KineticTransport.RelativisticDispersion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/KineticTransport/RelativisticDispersion.lean) · 26 public theorems · 1 definitions · 1,145 lines

In Lean with standard axioms, reusable phase-space shear bridges, $L^1$ conservation, arbitrary-dimension $(1 + t)^{-d}$ dispersive decay, velocity-range change of variables, and boundary $C^1$ extension estimates on general real normed/inner product spaces `E` for the relativistic and interpolated Vlasov free flow $x - t v_{c,\theta}(p)$:

1. **Interpolated free-flow operator and kinetic-flow shear bridges**: definition of `KineticTransport.interpFreeFlowIntegral` over an arbitrary measure $\mu$ on $E$, bridge lemmas identifying `MeasureTheory.kineticFlow (interpVelocity ...)` with `KineticTransport.freeTransportEquiv` ($c = \infty$) and `MeasureTheory.kineticFlow MeasureTheory.relativisticVelocity` ($c = 1, \theta = 1$), and $L^1$ conservation / integral invariance via `MeasureTheory.measurePreserving_kineticFlow`.
2. **Uniform-in-$(c, \theta)$ $(1 + t)^{-d}$ dispersive $L^\infty_x$ decay**: on any finite-dimensional real inner product space $E$ ($d = \dim_{\mathbb{R}} E$) with Haar measure $\mu$, $1 \le c$, $\theta \in [0, 1]$, $s > d$, and $t \ge 0$, $\|T_c^\theta[h](t, x)\| \le 2^d \max(\int \langle p \rangle^{-(d+2)}, \int \langle y \rangle^{-s}) (1 + t)^{-d} M$ under $\langle x \rangle^s \langle p \rangle^{d+2} \|h(x, p)\| \le M$, plus the 3D specialization.
3. **Velocity-ball change of variables and boundary $C^1$ extension**: exact change of variables $z = x - t v_c(p)$ ($t > 0$, $1 \le c$, $\dim_{\mathbb{R}} E > 0$) onto $x - t B_c(0)$ with weight $(1 - c^{-2}\|q\|^2)^{-(d+2)/2}$, and global $C^1$ extension on an arbitrary real normed space $E$ across $\partial B_c(0)$ under $(1 - c^{-2}\|q\|^2)^{3/2}$ value decay and $(1 - c^{-2}\|q\|^2)$ derivative decay.
4. **Non-vacuity and sharpness witnesses**: exact Gaussian free-flow formula, 3D weighted dispersive bounds for Gaussian and rational-decay profiles, and logarithmic divergence at $s = 3$.

**Main declarations**

- `KineticTransport.interpFreeFlowIntegral`, `KineticTransport.interpFreeFlowIntegral_def`, `KineticTransport.interpFreeFlowIntegral_apply`, `KineticTransport.interpFreeFlowIntegral_zero`, `KineticTransport.interpFreeFlowIntegral_zero_fun`, `KineticTransport.interpFreeFlowIntegral_top`, `KineticTransport.interpFreeFlowIntegral_zero_param`.
- `KineticTransport.kineticFlow_interpVelocity_top_eq_freeTransportEquiv`, `KineticTransport.kineticFlow_interpVelocity_one_eq_relativisticVelocity`, `KineticTransport.integrable_interpFreeFlowIntegral`, `KineticTransport.integrable_interpFreeFlowIntegral_volume`, `KineticTransport.integral_norm_interpFreeFlowIntegral_le`, `KineticTransport.integral_norm_interpFreeFlowIntegral_volume_le`, `KineticTransport.integral_interpFreeFlowIntegral_eq`, `KineticTransport.integral_interpFreeFlowIntegral_volume_eq`.
- `KineticTransport.integrable_uncurry_of_japaneseBracket_bound`, `KineticTransport.norm_interpFreeFlowIntegral_le_of_pos`, `KineticTransport.norm_interpFreeFlowIntegral_le`, `KineticTransport.norm_interpFreeFlowIntegral_three_le`.
- `KineticTransport.integral_freeFlow_eq_velocityRange_integral`, `KineticTransport.hasFDerivAt_zeroExtend_velocityRange`, `KineticTransport.fderiv_zeroExtend_velocityRange_of_notMem`, `KineticTransport.contDiff_zeroExtend_velocityRange`.
- `KineticTransport.interpFreeFlowIntegral_gaussian_eq`, `KineticTransport.norm_interpFreeFlowIntegral_gaussian_le`, `KineticTransport.interpFreeFlowIntegral_rational_witness`, `KineticTransport.interpFreeFlowIntegral_critical_weight_lower_bound`.

**Literature-linked results**

- *theorem, exact match* — Proves strict subluminal velocity bounds, relativistic Jacobian estimates, and dispersive decay inequalities for relativistic free transport. (26 declarations; Glassey & Strauss 1986; Schaeffer 1986; Bouchut, Golse & Pallard 2003)

**Sources**: [Glassey 1996](https://doi.org/10.1137/1.9781611971477), *The Cauchy Problem in Kinetic Theory*; [Cercignani 1988](https://doi.org/10.1007/978-1-4612-1039-9), *The Boltzmann Equation and Its Applications*; [Glassey & Strauss 1986](https://doi.org/10.1007/bf00250732), *Singularity formation in a collisionless plasma could occur only at high velocities*; [Schaeffer 1986](https://doi.org/10.1007/bf01210948), *The classical limit of the relativistic Vlasov-Maxwell system*; [Bouchut, Golse & Pallard 2003](https://doi.org/10.1007/s00205-003-0265-6), *Classical Solutions and the Glassey-Strauss Theorem for the 3D Vlasov-Maxwell System*


### Massive Relativistic Kinematics, Lorentz–Gravity Characteristics, and Confinement Weights

`PaperLib.Analysis.KineticTransport.RelativisticTwoSpecies` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/KineticTransport/RelativisticTwoSpecies.lean) · 64 public theorems · 15 definitions · 877 lines

Flags: 1 formalization caveat

This module develops general massive relativistic single-particle and two-species Vlasov–Maxwell kinematics under external gravitational or background fields, proved under standard Lean axioms:

1. **Massive relativistic energy, velocity, mass-shell degeneracy, and Doppler positivity**: `massiveEnergy` $v^0_m(v) = \sqrt{m^2 + \lVert v\rVert^2}$, `massiveVelocity` $\hat{v}_m(v) = (m^2 + \lVert v\rVert^2)^{-1/2} v$, physical $(m, c)$-scaled counterparts `massiveMomentumZeroScaled` and `massiveVelocityScaled`, subluminal strict inequality $\lVert \hat{v}_m(v)\rVert < 1$ for $m \ne 0$, the exact mass-shell degeneracy identity $1 - \lVert \hat{v}_m(v)\rVert^2 = m^2 / (v^0_m(v))^2$, light-cone Doppler positivity $1 + \langle \hat{v}_m(v), \omega\rangle \ge 1 - \lVert \hat{v}_m(v)\rVert > 0$ for $\lVert \omega\rVert \le 1$, exact Fréchet derivatives $D_v v^0_m(v) = \langle \hat{v}_m(v), \cdot\rangle$ and $D_v \hat{v}_m(v)[w] = (v^0_m(v))^{-1}(w - \langle \hat{v}_m(v), w\rangle \hat{v}_m(v))$, and the directional momentum derivative identity for the retarded Glassey–Strauss magnetic kernel `glasseyStraussMagKernel`.
2. **Massive Lorentz–gravity force, Liouville incompressibility, and mechanical energy ODE**: `e3Vec`, `massiveLorentzForceWithExt`, `massiveLorentzGravityForce`, magnetic workless orthogonality, momentum-space divergence-free Liouville identity $\mathrm{div}_v F_{\mathrm{Lor}, m} = 0$, gravitational mechanical energy `mechanicalEnergy` $H_{m, g}(x, v) = \sqrt{m^2 + \lVert v\rVert^2} + m g x_3$, characteristic predicate `IsMassiveLorentzGravityCharOn`, and the exact characteristic energy balance $\frac{d}{ds} H_{m, g}(X(s), V(s)) = q \langle \hat{v}_m(V(s)), E(s, X(s))\rangle$.
3. **Gravitational confinement travel-time bounds and Jüttner–Maxwell weight comparison**: `juttnerGravityWeight`, the general characteristic travel-time inequality $b - a \le \frac{2}{(\kappa - \eta) m g} H_{m, g}(X(t_0), V(t_0))$ under vertical deceleration $\dot{V}_3 \le -\kappa m g$ and electric power bound $|\dot{H}_{m, g}| \le \eta m g$ with $0 \le \eta < \kappa$, concrete specializations to $(\kappa, \eta) = (7/8, 1/16)$ (constant $32 / 13$) and $(3/4, 1/8)$ (constant $16 / 5$), and two-sided exponential weight-ratio bounds.
4. **Two-species charge and current moments and massive algebraic-decay integrability**: `twoSpeciesCharge`, `twoSpeciesCurrent`, and Lebesgue integrability of momentum profiles decaying like $(v^0_m(v))^{-r}$ for $r > \dim_{\mathbb{R}} V$.

**Main declarations**

- `KineticTransport.massiveEnergy`, `KineticTransport.massiveVelocity`, `KineticTransport.massiveMomentumZeroScaled`, `KineticTransport.massiveVelocityScaled`, `KineticTransport.one_sub_norm_massiveVelocity_sq`, `KineticTransport.dopplerFactor_pos`, `KineticTransport.hasFDerivAt_massiveEnergy`, `KineticTransport.hasFDerivAt_massiveVelocity`, `KineticTransport.glasseyStraussMagKernel`, `KineticTransport.fderiv_glasseyStraussMagKernel_apply`
- `KineticTransport.e3Vec`, `KineticTransport.massiveLorentzForceWithExt`, `KineticTransport.massiveLorentzGravityForce`, `KineticTransport.euclidDiv3_massiveLorentzForceWithExt_eq_zero`, `KineticTransport.mechanicalEnergy`, `KineticTransport.IsMassiveLorentzGravityCharOn`, `KineticTransport.hasDerivWithinAt_mechanicalEnergy_along_char`
- `KineticTransport.juttnerGravityWeight`, `KineticTransport.travel_time_le_of_vertical_deceleration`, `KineticTransport.travel_time_le_stationary_32_div_13`, `KineticTransport.travel_time_le_dynamical_16_div_5`, `KineticTransport.juttnerGravityWeight_ratio_le`
- `KineticTransport.twoSpeciesCharge`, `KineticTransport.twoSpeciesCurrent`, `KineticTransport.integrable_of_norm_le_massiveEnergy_rpow`

**Literature-linked results**

- *theorem, exact match* — Proves charge-current continuity, total electromagnetic-kinetic energy conservation, and Glassey-Strauss field representation identities. (64 declarations; Glassey & Strauss 1986; Bouchut, Golse & Pallard 2003; Schaeffer 1986)

**Sources**: [Glassey 1996](https://doi.org/10.1137/1.9781611971477), *The Cauchy Problem in Kinetic Theory*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Glassey & Strauss 1986](https://doi.org/10.1007/bf00250732), *Singularity formation in a collisionless plasma could occur only at high velocities*; [Bouchut, Golse & Pallard 2003](https://doi.org/10.1007/s00205-003-0265-6), *Classical Solutions and the Glassey-Strauss Theorem for the 3D Vlasov-Maxwell System*; [Schaeffer 1986](https://doi.org/10.1007/bf01210948), *The classical limit of the relativistic Vlasov-Maxwell system*


### Relativistic Velocity Map, Jacobian Asymptotics, and Interpolated Determinant Bounds

`PaperLib.Analysis.KineticTransport.RelativisticVelocity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/KineticTransport/RelativisticVelocity.lean) · 82 public theorems · 8 definitions · 1,077 lines

Flags: 1 formalization caveat

Relativistic momentum-to-velocity map $v_c(p) = p / \gamma_c(p)$ for speed of light $c \in [1, \infty]$ modeled via `WithTop ℝ` ($c = \infty$ as `⊤`), Lorentz factor $\gamma_c(p) = \sqrt{1 + c^{-2} \|p\|^2}$, inverse map $v_c^{-1}$ on the open ball $B_c(0)$, compatibility bridges at $c = 1$ with `MeasureTheory.lorentzFactor`, `MeasureTheory.relativisticVelocity`, and `MeasureTheory.relativisticVelocityEquivBall`, Fréchet derivative $\mathbb{A}_c(p) = D v_c(p)$ and second derivative $D \mathbb{A}_c(p)$, uniform non-relativistic and large-momentum asymptotic bounds, interpolated velocity map $v_{c,\theta}(p) = \theta v_c(p) + (1 - \theta) p$ with spectral symmetry, general-$d$ and $\mathbb{R}^3$ determinant identities and lower bounds $\det D v_{c,\theta}(p) \ge \gamma_c(p)^{-(d+2)}$, strict monotonicity and global injectivity for $\theta \in [0, 1]$, and concrete witnesses for $c = 1$, $c = 2$, and $c = \infty$.

**Main declarations**

- Speed and Lorentz factor: `invSpeedSq`, `invSpeedSq_coe`, `invSpeedSq_top`, `invSpeedSq_one`, `invSpeedSq_nonneg`, `invSpeedSq_le_one`, `lorentzFactor`, `one_le_lorentzFactor`, `lorentzFactor_pos`, `lorentzFactor_sq`, `lorentzFactor_top`, `lorentzFactor_le_japaneseBracket`, `lorentzFactor_one_eq_measureTheory`.
- Velocity, range, and inverse: `relativisticVelocity`, `velocityRange`, `relativisticVelocityInv`, `isOpen_velocityRange`, `relativisticVelocity_mem_velocityRange`, `relativisticVelocityInv_relativisticVelocity`, `relativisticVelocity_relativisticVelocityInv`, `relativisticVelocity_one_eq_measureTheory`, `velocityRange_one_eq_ball`, `relativisticVelocityInv_one_eq_measureTheory`, `relativisticJacobian_one_eq_fderiv`.
- Jacobian and smoothness: `relativisticJacobian`, `hasFDerivAt_relativisticVelocity`, `contDiff_lorentzFactor`, `contDiff_relativisticVelocity`, `contDiff_relativisticJacobian`, `fderiv_relativisticJacobian_apply`.
- Asymptotic bounds: `norm_relativisticVelocity_sub_le`, `norm_relativisticJacobian_sub_inv_lorentz_le`, `norm_relativisticJacobian_sub_id_le`, `norm_relativisticJacobian_le`, `norm_fderiv_relativisticJacobian_le`, `abs_lorentzFactor_sub_le`, `norm_relativisticJacobian_sub_le`.
- Interpolated velocity, determinant, and injectivity: `interpVelocity`, `interpVelocityDeriv`, `hasFDerivAt_interpVelocity`, `contDiff_interpVelocity`, `isSymmetric_interpVelocityDeriv`, `interpVelocityDeriv_apply_self`, `interpVelocityDeriv_apply_ortho`, `det_interpVelocityDeriv_eq_of_finrank_pos`, `det_interpVelocityDeriv_eq`, `inv_lorentzFactor_pow_le_det_interpVelocityDeriv`, `inv_lorentzFactor_pow_five_le_det_interpVelocityDeriv`, `strictMono_inner_interpVelocity`, `injective_interpVelocity`, `hasFDerivAt_relativisticVelocityInv`, `det_fderiv_relativisticVelocityInv_eq_of_finrank_pos`, `det_fderiv_relativisticVelocityInv_eq`.
- Witnesses: `relativisticVelocity_witness_one`, `relativisticVelocity_witness_two`, `relativisticVelocity_witness_top`.

**Literature-linked results**

- *theorem, exact match* — Proves subluminal ball diffeomorphism properties, explicit derivative and Jacobian determinant formulas, strict convexity of relativistic energy, and Newtonian limits. (82 declarations; Glassey & Strauss 1986; Schaeffer 1986; Bouchut, Golse & Pallard 2003)

**Sources**: [Glassey 1996](https://doi.org/10.1137/1.9781611971477), *The Cauchy Problem in Kinetic Theory*; [Cercignani 1988](https://doi.org/10.1007/978-1-4612-1039-9), *The Boltzmann Equation and Its Applications*; [Glassey & Strauss 1986](https://doi.org/10.1007/bf00250732), *Singularity formation in a collisionless plasma could occur only at high velocities*; [Schaeffer 1986](https://doi.org/10.1007/bf01210948), *The classical limit of the relativistic Vlasov-Maxwell system*; [Bouchut, Golse & Pallard 2003](https://doi.org/10.1007/s00205-003-0265-6), *Classical Solutions and the Glassey-Strauss Theorem for the 3D Vlasov-Maxwell System*


### Three-Dimensional Maxwellian Moments, Burnett Orthogonality, and the Shakhov S-Model

`PaperLib.Analysis.KineticTransport.ShakhovCollision` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/KineticTransport/ShakhovCollision.lean) · 0 public theorems · 0 definitions · 18 lines

Backward-compatibility forwarding module re-exporting `PaperLib.Analysis.PDE.ShakhovCollision`.

**Sources**: [Cercignani 1988](https://doi.org/10.1007/978-1-4612-1039-9), *The Boltzmann Equation and Its Applications*; [Cercignani, Illner & Pulvirenti 1994](https://doi.org/10.1007/978-1-4419-8524-8), *The Mathematical Theory of Dilute Gases*; [Bhatnagar, Gross & Krook 1954](https://doi.org/10.1103/physrev.94.511), *A Model for Collision Processes in Gases. I. Small Amplitude Processes in Charged and Neutral One-Component Systems*


### Gaussian Maxwellian Moments and the Shakhov Relaxation Target

`PaperLib.Analysis.KineticTransport.ShakhovMaxwellian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/KineticTransport/ShakhovMaxwellian.lean) · 0 public theorems · 0 definitions · 14 lines

Backward-compatibility forwarding module re-exporting `PaperLib.Analysis.PDE.ShakhovMaxwellian`.

**Sources**: [Cercignani 1988](https://doi.org/10.1007/978-1-4612-1039-9), *The Boltzmann Equation and Its Applications*; [Cercignani, Illner & Pulvirenti 1994](https://doi.org/10.1007/978-1-4419-8524-8), *The Mathematical Theory of Dilute Gases*


### Isotropic Slab Transfer Contraction and Weighted Characteristic Energy Identity

`PaperLib.Analysis.KineticTransport.SlabContraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/KineticTransport/SlabContraction.lean) · 32 public theorems · 3 definitions · 1,247 lines

Isotropic angular transfer operator (`slabIsotropicAvg`), exact integral transfer norm bound (`slabTransferNorm`) and contraction ratio (`slabContractionConst`), one-dimensional $L^2([0, B])$ velocity-averaging smoothing, sharp symmetric bilinear and quadratic $L^2([0, B])$ contraction inequalities, incoming flux-$L^2$ to spatial-$L^2$ trace smoothing, and the exponentially weighted characteristic energy identity on a specular slab $[0, B] \times [-1, 1]$.

**Main declarations**

- Isotropic transfer operator & exact constants: `slabIsotropicAvg`, `slabTransferNorm`, `slabContractionConst`, `one_sub_exp_le_slabTransferNorm`, `slabTransferNorm_le_one_sub`, `slabTransferNorm_pos`, `slabTransferNorm_lt_one`, `integral_one_add_exp_eq`, `slabContractionConst_eq_div`, `slabContractionConst_pos`, `slabContractionConst_lt_slabTransferNorm`, `slabContractionConst_lt_one`.
- Velocity-averaging smoothing & $L^2$ contractions: `continuousOn_slabIsotropicAvg`, `memLp_slabIsotropicAvg`, `integral_mul_slabIsotropicAvg_le`, `integral_sq_slabIsotropicAvg_le`, `integral_sq_le_slabContractionConst_mul`.
- Flux-$L^2$ trace smoothing, weighted energy identity & witnesses: `memLp_slabAngleAvg_slabMildSol_zero`, `integral_sq_slabAngleAvg_slabMildSol_zero_le`, `slabMildSol_weighted_energy_eq`, `slabContractionConst_one_witness`, `unbounded_flux_l2_witness`.

**Literature-linked results**

- *theorem, exact match* — Proves strict Banach contraction for subcritical scattering albedos and unique solvability of the stationary radiative slab boundary-value problem. (32 declarations; Bardos, Santos & Sentis 1984; Esposito, Lebowitz & Marra 1994; Arkeryd & Nouri 1995)

**Sources**: [Bensoussan, Lions & Papanicolaou 2011](https://doi.org/10.1090/chel/374), *Asymptotic Analysis for Periodic Structures*; [Cercignani 1988](https://doi.org/10.1007/978-1-4612-1039-9), *The Boltzmann Equation and Its Applications*; [Bardos, Santos & Sentis 1984](https://doi.org/10.1090/s0002-9947-1984-0743736-0), *Diffusion Approximation and Computation of the Critical Size*; [Esposito, Lebowitz & Marra 1994](https://doi.org/10.1007/bf02099789), *Hydrodynamic limit of the stationary Boltzmann equation in a slab*; [Arkeryd & Nouri 1995](https://doi.org/10.1512/iumj.1995.44.2010), *A compactness result related to the stationary Boltzmann equations in a slab, with applications to the existence theory*


### Spherical Surface Measure, Isotropic Moments, and Chordal Turn-Angle Operators

`PaperLib.Analysis.KineticTransport.SphericalTurnOperator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/KineticTransport/SphericalTurnOperator.lean) · 55 public theorems · 12 definitions · 938 lines

Surface measure, reflection symmetry, isotropic moments, compact self-adjoint chordal turn-angle integral operators, spectral gap, and unique orthogonal `P₁` hydrodynamic decompositions on `S^{n-1} = Metric.sphere (0 : EuclideanSpace ℝ (Fin n)) 1`.

**Main declarations**

- Surface measure & moments: `UnitSphere`, `sphereMeasure`, `sphereArea`, `sphereArea_eq`, `sphereReflection`, `sphereReflectionMap`, `integral_sphere_inner_eq_zero`, `integral_sphere_inner_sq`, `integral_sphere_inner_mul_inner`.
- Chordal turn-angle operator & spectral gap: `turnAngleFun`, `turnAngleOp`, `isSymmetric_turnAngleOp`, `isCompactOperator_turnAngleOp`, `exists_hilbertBasis_eigenvectors_turnAngleOp`, `firstTurnEigenvalue`, `turnAngleFun_const`, `turnAngleFun_inner`, `firstTurnEigenvalue_lt_one`, `firstTurnEigenvalue_eq_one_dim_one_witness`.
- Hydrodynamic `P₁` decomposition: `sphereZerothMoment`, `sphereFirstMoment`, `hydrodynamicProj`, `hydrodynamicRemainder`, `hydrodynamicDecomp_unique`, `integral_sub_turnAngleFun_smul_eq`.

**Literature-linked results**

- *theorem, close match* — Proves rotational equivariance, self-adjointness on L^2(S^{n-1}), mass conservation, Funk-Hecke eigenvalue formulas, and coercive spectral-gap bounds on zero-mean profiles. (55 declarations; Mellet, Mischler & Mouhot 2010; Bardos, Santos & Sentis 1984; Bensoussan, Lions & Papanicolaou 1979)

**Sources**: [Cercignani 1988](https://doi.org/10.1007/978-1-4612-1039-9), *The Boltzmann Equation and Its Applications*; [Cercignani, Illner & Pulvirenti 1994](https://doi.org/10.1007/978-1-4419-8524-8), *The Mathematical Theory of Dilute Gases*; [Meerschaert & Sikorskii 2011](https://doi.org/10.1515/9783110258165), *Stochastic Models for Fractional Calculus*; [Mellet, Mischler & Mouhot 2010](https://doi.org/10.1007/s00205-010-0354-2), *Fractional Diffusion Limit for Collisional Kinetic Equations*; [Bardos, Santos & Sentis 1984](https://doi.org/10.1090/s0002-9947-1984-0743736-0), *Diffusion Approximation and Computation of the Critical Size*; [Bensoussan, Lions & Papanicolaou 1979](https://doi.org/10.2977/prims/1195188427), *Boundary Layers and Homogenization of Transport Processes*


### Kinetic Free-Streaming Semigroup, KT-Admissibility, and Weighted Strichartz Transfer

`PaperLib.Analysis.KineticTransport.StreamingSemigroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/KineticTransport/StreamingSemigroup.lean) · 73 public theorems · 12 definitions · 960 lines

Flags: 3 formalization caveats

Reusable foundations under standard Lean axioms for the kinetic free-transport equation $(\partial_t + v \cdot \nabla_x) u = F$ on $\mathbb{R} \times \mathbb{R}^d \times \mathbb{R}^d$: free-streaming propagator $U(t)$, measure-preserving phase-space shear, $L^a$ isometry, $L^2$ duality, strong $L^a$ continuity, Japanese-bracket velocity-weight commutation with $U(t)$ and retarded Duhamel integration $W(t)$, Castella--Perthame / Ovcharov / BBGL KT-admissibility, `ℝ≥0∞`-valued mixed $L^q_t L^r_x L^p_v$ norms, weighted Strichartz transfer, and admissibility witnesses.

**Main declarations**

- Free streaming: `KineticTransport.kineticStream`, `KineticTransport.kineticStream_def`, `KineticTransport.kineticStream_apply`, `KineticTransport.kineticStream_zero`, `KineticTransport.kineticStream_add`, `KineticTransport.kineticStream_comp_neg`, `KineticTransport.kineticStreamEquiv`, `KineticTransport.measurePreserving_kineticStream`, `KineticTransport.eLpNorm_kineticStream`, `KineticTransport.memLp_kineticStream_iff`, `KineticTransport.integral_kineticStream_mul_eq`, `KineticTransport.tendsto_eLpNorm_kineticStream_sub`.
- Weights & Duhamel: `KineticTransport.velWeightMul`, `KineticTransport.velWeightMul_def`, `KineticTransport.velWeightMul_apply`, `KineticTransport.velWeightMul_zero`, `KineticTransport.velWeightMul_add`, `KineticTransport.velWeightMul_kineticStream`, `KineticTransport.velWeightMul_kineticStream_neg`, `KineticTransport.kineticDuhamel`, `KineticTransport.kineticDuhamel_def`, `KineticTransport.kineticDuhamel_apply`, `KineticTransport.velWeightMul_kineticDuhamel`.
- KT-admissibility & Strichartz: `KineticTransport.kineticHM`, `KineticTransport.kineticPStar`, `KineticTransport.kineticRStar`, `KineticTransport.IsKtAdmissible`, `KineticTransport.IsKtEndpoint`, `KineticTransport.lpNormENN`, `KineticTransport.mixedSpacetimeELpNorm`, `KineticTransport.mixedSpacetimeELpNorm_const_smul`, `KineticTransport.mixedSpacetimeELpNorm_mono_set`, `KineticTransport.mixedSpacetimeELpNorm_velWeightMul`, `KineticTransport.SatisfiesKineticStrichartz`, `KineticTransport.SatisfiesKineticStrichartz.weighted_homogeneous`, `KineticTransport.SatisfiesKineticStrichartz.weighted_inhomogeneous`, `KineticTransport.SatisfiesKineticStrichartz.weighted_mild`, `KineticTransport.satisfiesKineticStrichartz_iff_weighted`, `KineticTransport.isKtAdmissible_three_dim_witness_zero`, `KineticTransport.isKtAdmissible_three_dim_witness_small`, `KineticTransport.not_isKtAdmissible_three_dim_witness_large`, `KineticTransport.satisfiesKineticStrichartz_top_one`, `KineticTransport.not_satisfiesKineticStrichartz_one_Ici`.

**Literature-linked results**

- *theorem, exact match* — Proves group and isometric properties, dispersive L^1-L^infty decay of velocity averages, TT* duality, and homogeneous/inhomogeneous kinetic Strichartz inequalities. (73 declarations; Keel & Tao 1998; Ovcharov 2011; Bennett, Bez, Gutiérrez & Lee 2014)

**Sources**: [Glassey 1996](https://doi.org/10.1137/1.9781611971477), *The Cauchy Problem in Kinetic Theory*; [Bahouri, Chemin & Danchin 2011](https://doi.org/10.1007/978-3-642-16830-7), *Fourier Analysis and Nonlinear Partial Differential Equations*; [Cercignani 1988](https://doi.org/10.1007/978-1-4612-1039-9), *The Boltzmann Equation and Its Applications*; [Keel & Tao 1998](https://doi.org/10.1353/ajm.1998.0039), *Endpoint Strichartz estimates*; [Ovcharov 2011](https://doi.org/10.1137/100803808), *Strichartz Estimates for the Kinetic Transport Equation*; [Bennett, Bez, Gutiérrez & Lee 2014](https://doi.org/10.1080/03605302.2013.850880), *On the Strichartz Estimates for the Kinetic Transport Equation*


### Vlasov Velocity Moments, Pressure Tensor, Monokinetic Closure, and Balance Equations

`PaperLib.Analysis.KineticTransport.VlasovMoments` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/KineticTransport/VlasovMoments.lean) · 40 public theorems · 8 definitions · 1,050 lines

Flags: 2 formalization caveats

In Lean with standard axioms, the velocity-moment hierarchy, monokinetic Dirac closure, and exact unclosed macroscopic balance equations for kinetic transport on $\mathbb{R}^d$:

1. **Macroscopic velocity moments**: `KineticTransport.vlasovMomentumDensity`, `KineticTransport.vlasovBulkVelocity`, `KineticTransport.vlasovKineticEnergyDensity`, `KineticTransport.vlasovMomentumFlux`, `KineticTransport.vlasovEnergyFlux`, `KineticTransport.vlasovPressureTensor`, and `KineticTransport.vlasovKineticTemperature`.
2. **Algebraic and spectral properties**: positive semidefiniteness of the centered pressure tensor (`KineticTransport.vlasovPressureTensor_posSemidef`), trace–temperature identities, and the flux decomposition $M = \rho \, u \otimes u + P$.
3. **Monokinetic Dirac measure closure**: `KineticTransport.monokineticMeasure` and exact evaluation of the mass, momentum, momentum-flux, kinetic-energy, energy-flux, pressure, and temperature moments against $\rho \, \delta_u$.
4. **Exact unclosed balance equations**: parametric differentiation and velocity integration by parts yielding the local continuity, momentum, and kinetic energy balance equations for smooth compactly-velocity-supported Vlasov transport solutions.

**Main declarations**

- `KineticTransport.vlasovMomentumDensity`, `KineticTransport.vlasovBulkVelocity`, `KineticTransport.vlasovKineticEnergyDensity`, `KineticTransport.vlasovMomentumFlux`, `KineticTransport.vlasovEnergyFlux`, `KineticTransport.vlasovPressureTensor`, `KineticTransport.vlasovKineticTemperature`, `KineticTransport.vlasovPressureTensor_posSemidef`.
- `KineticTransport.monokineticMeasure`, `KineticTransport.hasDerivWithinAt_vlasovMacroscopicDensity`, `KineticTransport.hasDerivWithinAt_vlasovMomentumDensity`, `KineticTransport.hasDerivWithinAt_vlasovKineticEnergyDensity`.

**Literature-linked results**

- *theorem, exact match* — Proves local continuity, momentum, and energy balance equations and decomposition of kinetic energy into macroscopic bulk and internal thermal parts. (40 declarations; Lions & Perthame 1991; Levermore 1996; Brenier 2000)

**Sources**: [Glassey 1996](https://doi.org/10.1137/1.9781611971477), *The Cauchy Problem in Kinetic Theory*; [Cercignani 1988](https://doi.org/10.1007/978-1-4612-1039-9), *The Boltzmann Equation and Its Applications*; [Cercignani, Illner & Pulvirenti 1994](https://doi.org/10.1007/978-1-4419-8524-8), *The Mathematical Theory of Dilute Gases*; [Lions & Perthame 1991](https://doi.org/10.1007/bf01232273), *Propagation of moments and regularity for the 3-dimensional Vlasov-Poisson system*; [Levermore 1996](https://doi.org/10.1007/bf02179552), *Moment closure hierarchies for kinetic theories*; [Brenier 2000](https://doi.org/10.1080/03605300008821529), *Convergence of the Vlasov-Poisson system to the incompressible Euler equations*


### Classical Vlasov–Poisson Solutions, Characteristic Flows, Liouville Theorem, and Conservation Laws

`PaperLib.Analysis.KineticTransport.VlasovPoisson` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/KineticTransport/VlasovPoisson.lean) · 74 public theorems · 19 definitions · 1,496 lines

Textbook-general formulation, characteristic flow well-posedness, Liouville measure preservation, conservation laws, field / gradient estimates, and vacuum global well-posedness for the repulsive electrostatic Vlasov–Poisson system on $\mathbb{R}_t \times \mathbb{R}_x^d \times \mathbb{R}_v^d$, proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Macroscopic density, self-consistent field, characteristics, and classical solutions**: `PaperLib.Analysis.KineticTransport.vlasovMacroscopicDensity`, `PaperLib.Analysis.KineticTransport.vlasovSelfField`, `PaperLib.Analysis.KineticTransport.IsVlasovCharacteristicOn`, `PaperLib.Analysis.KineticTransport.vlasovTransportEval`, `PaperLib.Analysis.KineticTransport.vlasovTransportEvalWithin`, `PaperLib.Analysis.KineticTransport.lifespanInterval`, `PaperLib.Analysis.KineticTransport.IsLocallyRegularFieldOn`, `PaperLib.Analysis.KineticTransport.IsClassicalVlasovPoissonOn`, `PaperLib.Analysis.KineticTransport.IsGlobalClassicalVlasovPoisson`, `PaperLib.Analysis.KineticTransport.HasWeightedW1InftyDecay`, and `PaperLib.Analysis.KineticTransport.IsNonFocusingVlasovData`.
2. **Characteristic ODE flow and $d$-dimensional Liouville theorem**: construction of `vlasovCharFlow` via `PaperLib.Analysis.ODE.secondOrderFlow` from `IsLocallyRegularFieldOn`, semigroup cocycle laws, and Liouville measure preservation (`measurePreserving_vlasovCharFlowEquiv`).
3. **Field regularity, conservation laws, and field / gradient bounds**: Riesz–Scheffé $L^1$ continuity, joint continuity and local Lipschitz regularity of `vlasovSelfField`, pointwise nonnegativity, $L^\infty$ preservation, $L^1$ conservation, Gauss–Poisson divergence, compact-time $L^\infty$ field bounds, and logarithmic $W^{1,\infty}$ field-gradient bounds from density-gradient bounds.
4. **Vacuum global existence and uniqueness**: global existence and uniqueness of the vacuum solution $f \equiv 0$ for $f_0 \equiv 0$, plus a non-degenerate positive $L^1$ witness for `IsNonFocusingVlasovData`.

**Main declarations**

- `PaperLib.Analysis.KineticTransport.vlasovMacroscopicDensity`, `PaperLib.Analysis.KineticTransport.vlasovSelfField`, `PaperLib.Analysis.KineticTransport.IsVlasovCharacteristicOn`, `PaperLib.Analysis.KineticTransport.vlasovTransportEval`, `PaperLib.Analysis.KineticTransport.vlasovTransportEvalWithin`, `PaperLib.Analysis.KineticTransport.lifespanInterval`, `PaperLib.Analysis.KineticTransport.IsLocallyRegularFieldOn`, `PaperLib.Analysis.KineticTransport.IsClassicalVlasovPoissonOn`, `PaperLib.Analysis.KineticTransport.IsGlobalClassicalVlasovPoisson`, `PaperLib.Analysis.KineticTransport.HasWeightedW1InftyDecay`, `PaperLib.Analysis.KineticTransport.IsNonFocusingVlasovData`
- `PaperLib.Analysis.KineticTransport.vlasovCharFlow`, `PaperLib.Analysis.KineticTransport.isVlasovCharacteristicOn_vlasovCharFlow`, `PaperLib.Analysis.KineticTransport.measurePreserving_vlasovCharFlowEquiv`
- `PaperLib.Analysis.KineticTransport.IsClassicalVlasovPoissonOn.nonneg`, `PaperLib.Analysis.KineticTransport.IsClassicalVlasovPoissonOn.abs_le_initial_sup`, `PaperLib.Analysis.KineticTransport.IsClassicalVlasovPoissonOn.integral_uncurry_eq`, `PaperLib.Analysis.KineticTransport.IsClassicalVlasovPoissonOn` mass/field bounds, `PaperLib.Analysis.KineticTransport.exists_unique_global_vlasovPoisson_zero`

**Literature-linked results**

- *theorem, exact match* — Proves characteristic flow well-posedness, d-dimensional Liouville measure preservation, Riesz-Scheffe L^1 continuity and local Lipschitz regularity of the self-consistent field, nonnegativity, L^infty and L^1 conservation, Gauss-Poisson divergence, logarithmic field-gradient bounds, and vacuum global uniqueness. (74 declarations; Lions & Perthame 1991; Pfaffelmoser 1992; Horst & Neunzert 1981; Loeper 2006)

**Sources**: [Glassey 1996](https://doi.org/10.1137/1.9781611971477), *The Cauchy Problem in Kinetic Theory*; [Cercignani, Illner & Pulvirenti 1994](https://doi.org/10.1007/978-1-4419-8524-8), *The Mathematical Theory of Dilute Gases*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Lions & Perthame 1991](https://doi.org/10.1007/bf01232273), *Propagation of moments and regularity for the 3-dimensional Vlasov-Poisson system*; [Pfaffelmoser 1992](https://doi.org/10.1016/0022-0396(92)90033-j), *Global classical solutions of the Vlasov-Poisson system in three dimensions for general initial data*; [Horst & Neunzert 1981](https://doi.org/10.1002/mma.1670030117), *On the classical solutions of the initial value problem for the unmodified non-linear Vlasov equation I general theory*; [Loeper 2006](https://doi.org/10.1016/j.matpur.2006.01.005), *Uniqueness of the solution to the Vlasov–Poisson system with bounded density*; [Scheffé 1947](https://doi.org/10.1214/aoms/1177730390), *A Useful Convergence Theorem for Probability Distributions*


