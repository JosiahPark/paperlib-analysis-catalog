# Compressible Euler

Area `PaperLib.Analysis.CompressibleEuler` of DeepMind's PaperLib: 20 modules, 1,320 public theorems, 301 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BarotropicInvariantRegion` | 11 | Barotropic Invariant Regions in Riemann-Invariant Coordinates |
| `BarotropicRelativeEnergy` | 63 | Barotropic Relative Energy, Weak Entropies, and Asymptotic Equations of State |
| `BarotropicRiemann` | 59 | Barotropic Compressible Euler Equations, Riemann Invariants, and Acoustical Metric |
| `Entropy` | 42 | Compressible Euler Mathematical Entropy, Strict Convexity, and Normal Shock Entropy Jump |
| `EntropyPair` | 100 | Tadmor Entropy Pair, Entropy Variables, and Viscous Dissipation for Compressible Euler |
| `GQL` | 67 | Geometric Quasi-Linearization, Rusanov Invariant Domains, and Euler Flux Jacobian |
| `Isentropic` | 115 | Isentropic Compressible Euler Equations, Total Energy Entropy, and Weak-Strong Uniqueness |
| `PhasePlane` | 76 | Self-Similar Compressible Euler Phase Plane |
| `RadialAcousticWave` | 36 | Linearized 3D Radial Acoustic Waves, Radiation Fields, and Dispersive Riccati Models |
| `RadialEquations` | 69 | Polytropic Thermodynamics, Radial Field Calculus, and Compressible Euler Reduction |
| `RadialSimilarity` | 48 | Self-Similar Compressible Euler Ansatz, ODE Reduction, and Entropy Integral |
| `RayleighHeating` | 59 | Steady One-Dimensional Rayleigh Heating Equations and Monotonicity |
| `RiemannSolver` | 84 | One-Dimensional Compressible Euler Riemann Solver and Self-Similar Wave Fan |
| `RiemannWave` | 96 | One-Dimensional Compressible Euler Riemann Waves, Hyperbolicity, Shocks, and Rarefactions |
| `RiemannWaves` | 108 | One-Dimensional Compressible Euler Riemann Waves |
| `RotationalInvariance` | 106 | Rotational Invariance of Compressible Euler Fluxes and Einfeldt–Roe Wave-Speed Bounds |
| `SelfSimilarProfile` | 49 | Piecewise Self-Similar Profiles and Control-Volume Conservation |
| `ShockHeatingCoupling` | 12 | Shock–Rayleigh Heating Coupling, Stationary Merger, and Choking-Root Conjecture |
| `ShockMach` | 77 | Relative-Mach Rankine–Hugoniot Inversion and Lax 1-Shock Ratios |
| `Shocks` | 43 | Planar Equilibrium Linearization and Self-Similar Compressible Euler Shocks |

### Barotropic Invariant Regions in Riemann-Invariant Coordinates

`PaperLib.Analysis.CompressibleEuler.BarotropicInvariantRegion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CompressibleEuler/BarotropicInvariantRegion.lean) · 11 public theorems · 1 definitions · 236 lines

Chueh--Conley--Smoller invariant regions for the one-dimensional barotropic compressible Euler equations defined via upper and lower bounds on the vacuum-anchored Riemann invariants $w_1(\rho, m) = m / \rho - F_0(\rho)$ and $w_2(\rho, m) = m / \rho + F_0(\rho)$, proved under standard Lean axioms:

1. **Invariant Region Definition and Structural Inclusions**: `barotropicInvariantRegion`, inclusion inside `barotropicStateSet1D` (`barotropicInvariantRegion_subset_stateSet`), and monotonicity in the half-width parameter $H$ (`barotropicInvariantRegion_mono`).
2. **A Priori Velocity, Riemann-Integral, and Half-Width Bounds**: uniform velocity bound $|m / \rho| \le H$ (`abs_velocity_le_of_mem_barotropicInvariantRegion`), vacuum-anchored Riemann integral bound $F_0(\rho) \le H$ (`vacuumRiemannIntegral_le_of_mem_barotropicInvariantRegion`), and nonnegativity $0 \le H$ whenever the invariant region is inhabited (`nonneg_of_nonempty_barotropicInvariantRegion`).
3. **Zero-Momentum Membership and Positive/Negative Witnesses**: `mem_barotropicInvariantRegion_of_zero_momentum`, `exists_mem_barotropicInvariantRegion_polytropic`, `not_mem_barotropicInvariantRegion_of_nonpos_density`, and `not_mem_barotropicInvariantRegion_of_large_velocity`.

**Main declarations**

- `CompressibleEuler.barotropicInvariantRegion`, `CompressibleEuler.mem_barotropicInvariantRegion_iff`
- `CompressibleEuler.barotropicInvariantRegion_subset_stateSet`, `CompressibleEuler.barotropicInvariantRegion_mono`
- `CompressibleEuler.abs_velocity_le_of_mem_barotropicInvariantRegion`, `CompressibleEuler.vacuumRiemannIntegral_le_of_mem_barotropicInvariantRegion`, `CompressibleEuler.nonneg_of_nonempty_barotropicInvariantRegion`
- `CompressibleEuler.mem_barotropicInvariantRegion_of_zero_momentum`, `CompressibleEuler.exists_mem_barotropicInvariantRegion_polytropic`, `CompressibleEuler.not_mem_barotropicInvariantRegion_of_nonpos_density`, `CompressibleEuler.not_mem_barotropicInvariantRegion_of_large_velocity`

**Sources**: [Smoller 1994](https://doi.org/10.1007/978-1-4612-0873-0), *Shock Waves and Reaction—Diffusion Equations*; [Hoff 1985](https://doi.org/10.1090/s0002-9947-1985-0784005-3), *Invariant regions for systems of conservation laws*; [Frid 2001](https://doi.org/10.1007/s002050100166), *Maps of Convex Sets and Invariant Regions for Finite-Difference Systems of Conservation Laws*


### Barotropic Relative Energy, Weak Entropies, and Asymptotic Equations of State

`PaperLib.Analysis.CompressibleEuler.BarotropicRelativeEnergy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CompressibleEuler/BarotropicRelativeEnergy.lean) · 63 public theorems · 20 definitions · 754 lines

Flags: 17 formalization caveats

Foundational one-dimensional barotropic compressible Euler structures, Dafermos relative internal and mechanical energies, vacuum-anchored Riemann integrals and Riemann invariants, weak entropy pairs vanishing on the vacuum line, higher-order relative energies, and two-exponent asymptotic barotropic equations of state, proved under standard Lean axioms:

1. **1D Barotropic State Space, Flux, and Characteristic Speeds**: `barotropicStateSet1D`, `barotropicVacuumSet1D`, `barotropicFlux1D`, `barotropicWaveSpeed1`, `barotropicWaveSpeed2`, strict hyperbolicity away from vacuum, coalescence on the vacuum line, and `IsStrictlyHyperbolicGenuinelyNonlinearEOS`.
2. **General Barotropic Internal Energy and Dafermos Relative Internal Energy**: `barotropicInternalEnergy`, `barotropicTotalInternalEnergy`, `barotropicRelInternalEnergy`, nonnegativity from convexity (`barotropicRelInternalEnergy_nonneg_of_convexOn`), and exact bridge to polytropic isentropic internal energy (`barotropicInternalEnergy_isenPressure`, `barotropicRelInternalEnergy_isenPressure`).
3. **Vacuum-Anchored Riemann Integral and Riemann Invariants**: `vacuumRiemannIntegral`, `vacuumRiemannInvariant1`, `vacuumRiemannInvariant2`, sum and difference identities, and nonnegativity (`vacuumRiemannIntegral_nonneg`).
4. **Weak Entropy Pairs, Mechanical Energy, and Higher-Order Energy**: `IsWeakBarotropicEntropyPair`, `barotropicMechEnergy`, `barotropicMechEnergyFlux`, `barotropicRelMechEnergy`, `barotropicHighOrderEnergy`, and `barotropicRelHighOrderEnergy`.
5. **Two-Exponent Asymptotic Barotropic Equation of State and Witnesses**: `TwoExponentBarotropicEOS` with positive and negative witnesses.

**Main declarations**

- `CompressibleEuler.barotropicStateSet1D`, `CompressibleEuler.barotropicVacuumSet1D`, `CompressibleEuler.barotropicFlux1D`, `CompressibleEuler.barotropicWaveSpeed1`, `CompressibleEuler.barotropicWaveSpeed2`, `CompressibleEuler.IsStrictlyHyperbolicGenuinelyNonlinearEOS`
- `CompressibleEuler.barotropicInternalEnergy`, `CompressibleEuler.barotropicTotalInternalEnergy`, `CompressibleEuler.barotropicRelInternalEnergy`, `CompressibleEuler.barotropicRelInternalEnergy_nonneg_of_convexOn`, `CompressibleEuler.barotropicRelInternalEnergy_isenPressure`
- `CompressibleEuler.vacuumRiemannIntegral`, `CompressibleEuler.vacuumRiemannInvariant1`, `CompressibleEuler.vacuumRiemannInvariant2`, `CompressibleEuler.vacuumRiemannIntegral_nonneg`
- `CompressibleEuler.IsWeakBarotropicEntropyPair`, `CompressibleEuler.barotropicMechEnergy`, `CompressibleEuler.barotropicMechEnergyFlux`, `CompressibleEuler.barotropicRelMechEnergy`, `CompressibleEuler.barotropicHighOrderEnergy`, `CompressibleEuler.barotropicRelHighOrderEnergy`
- `CompressibleEuler.TwoExponentBarotropicEOS`, `CompressibleEuler.exists_strictlyHyperbolicGenuinelyNonlinearEOS_polytropic`, `CompressibleEuler.not_isStrictlyHyperbolicGenuinelyNonlinearEOS_zero`, `CompressibleEuler.exists_twoExponentBarotropicEOS_polytropic`, `CompressibleEuler.not_twoExponentBarotropicEOS_gamma_ge_three`

**Sources**: [Dafermos 2009](https://doi.org/10.1007/978-3-642-04048-1), *Hyperbolic Conservation Laws in Continuum Physics*; [Dafermos 1979](https://doi.org/10.1007/bf00250353), *The second law of thermodynamics and stability*


### Barotropic Compressible Euler Equations, Riemann Invariants, and Acoustical Metric

`PaperLib.Analysis.CompressibleEuler.BarotropicRiemann` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CompressibleEuler/BarotropicRiemann.lean) · 59 public theorems · 18 definitions · 814 lines

Flags: 11 formalization caveats

This module develops the general barotropic (isentropic with arbitrary positive-sound-speed equation of state) compressible Euler theory in $d$ spatial dimensions, its radial reduction, Riemann-invariant diagonalization, genuine nonlinearity versus the Chaplygin gas, and the acoustical Lorentzian metric:

1. **General barotropic equation of state and Riemann density integral**: for $p : \mathbb{R} \to \mathbb{R}$ with positive pressure derivative on $(0, \infty)$, the sound speed $c(\rho) = \sqrt{p'(\rho)}$, the Riemann density integral $F(\rho) = \int_{\rho_0}^{\rho} \frac{c(s)}{s}\,\mathrm{d}s$, strict monotonicity and openness of the range $F((0, \infty))$, the inverse density function $I = F^{-1}$ with $I'(z) = I(z) / c(I(z))$, and the Riemann invariants $\mathcal{R}_\pm = \frac{1}{2}(F(\rho) \pm v)$.
2. **Genuine nonlinearity and the Chaplygin gas**: the null-condition failure factor $1 + c'(\rho)\frac{\rho}{c(\rho)}$, exact vanishing for the Chaplygin gas $p(\rho) = C_1 - C_2 / \rho$ ($C_2 > 0$), and strict positivity $\frac{\gamma + 1}{2} > 0$ for polytropic gases $p(\rho) = C \rho^\gamma$ ($C > 0$, $\gamma > 0$).
3. **Multi-dimensional and radial barotropic Euler systems**: Cartesian transport residuals, exact reduction on radial scalar and vector fields on `EuclideanSpace ℝ (Fin d)` with geometric factor $d - 1$, characteristic directional derivatives $L$ and $\underline{L}$, equivalence with the diagonal Riemann-invariant system, and discrete time-reversal symmetry.
4. **Acoustical Lorentzian bilinear form**: the solution-dependent acoustical metric on $\mathbb{R} \times \mathbb{R}^d$, unit timelike character and constant-time orthogonality of the material vector $(1, \mathbf{v})$, positive definiteness on constant-time tangent spaces, and radial null-cone identities.

**Main declarations**

- `CompressibleEuler.barotropicSoundSpeed`, `CompressibleEuler.IsPositiveSoundEOS`
- `CompressibleEuler.riemannDensityIntegral`, `CompressibleEuler.invRiemannDensity`
- `CompressibleEuler.riemannInvariantPlus`, `CompressibleEuler.riemannInvariantMinus`
- `CompressibleEuler.genuineNonlinearityFactor`, `CompressibleEuler.chaplyginPressure`, `CompressibleEuler.genuineNonlinearityFactor_chaplyginPressure`, `CompressibleEuler.genuineNonlinearityFactor_isenPressure`
- `CompressibleEuler.barotropicVelResidual`, `CompressibleEuler.barotropicDensityResidual`, `CompressibleEuler.radialBarotropicVelResidual`, `CompressibleEuler.radialBarotropicDensityResidual`, `CompressibleEuler.IsRadialBarotropicEulerJet`, `CompressibleEuler.isRadialBarotropicEulerJet_iff_riemannTransport`
- `CompressibleEuler.acousticalBilin`, `CompressibleEuler.acousticalBilin_material_right`, `CompressibleEuler.acousticalBilin_spatial_pos`, `CompressibleEuler.acousticalBilin_radialNull`

**Sources**: [Majda 1984](https://doi.org/10.1007/978-1-4612-1116-7), *Compressible Fluid Flow and Systems of Conservation Laws in Several Space Variables*; [Lax 1957](https://doi.org/10.1002/cpa.3160100406), *Hyperbolic systems of conservation laws II*; [Glimm 1965](https://doi.org/10.1002/cpa.3160180408), *Solutions in the large for nonlinear hyperbolic systems of equations*


### Compressible Euler Mathematical Entropy, Strict Convexity, and Normal Shock Entropy Jump

`PaperLib.Analysis.CompressibleEuler.Entropy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CompressibleEuler/Entropy.lean) · 42 public theorems · 9 definitions · 894 lines

Flags: 7 formalization caveats

Foundational theory of the Harten–Tadmor mathematical entropy for a multi-dimensional polytropic ideal gas (`γ > 1`), its two-phase mixture extension, and the classical Rankine–Hugoniot normal-shock thermodynamic entropy jump:

1. **Ideal-gas mathematical entropy and mixture entropy**: `idealGasEntropy γ ρ p = -ρ * log (p / ((γ - 1) * ρ ^ γ))`, its conservative-variable formulation `eulerMathEntropy` on `ℝ × EuclideanSpace ℝ (Fin d) × ℝ` with admissible open convex state set `eulerAdmissibleSet d`, exact bridge to `CompressibleEuler.specificEntropyFactor` and `CompressibleEuler.polytropicPressure`, positivity/homogeneity/contact-discontinuity jump identities, and the two-phase volume-fraction mixture entropy `mixtureGasEntropy`.
2. **Strict convexity in conservative variables**: `strictConvexOn_eulerMathEntropy` proves directly (via perspective convexity of `strictConvexOn_neg_log` and strict convexity of the kinetic-energy functional `‖m‖² / (2 ρ)`) that `eulerMathEntropy γ` is strictly convex on `eulerAdmissibleSet d` for every `γ > 1` and every spatial dimension `d`, and proves convexity and openness of `eulerAdmissibleSet d`.
3. **Rankine–Hugoniot normal shock relations and strict thermodynamic entropy increase**: `normalShockDensityRatio`, `normalShockPressureRatio`, `normalShockEntropyLogJump`, exact Hugoniot pressure-density identity, strict monotonicity in Mach number `M > 1`, and the classical second-law theorem `normalShockEntropyLogJump_pos`: every supersonic normal shock (`M > 1`, `γ > 1`) strictly increases physical specific entropy `p / ρ^γ` (equivalently, strictly decreases mathematical specific entropy `s = -log (p / ((γ - 1) ρ^γ))`).

**Main declarations**

- `CompressibleEuler.idealGasEntropy`, `CompressibleEuler.idealGasSpecificEntropy`, `CompressibleEuler.mixtureGasEntropy`, `CompressibleEuler.eulerPressureOfCons`, `CompressibleEuler.eulerAdmissibleSet`, `CompressibleEuler.eulerMathEntropy`
- `CompressibleEuler.idealGasEntropy_eq_neg_mul_log_specificEntropyFactor`, `CompressibleEuler.idealGasSpecificEntropy_contact_jump`, `CompressibleEuler.mixtureGasEntropy_zero`, `CompressibleEuler.mixtureGasEntropy_one`, `CompressibleEuler.mixtureGasEntropy_symm`, `CompressibleEuler.mixtureGasEntropy_mem_Icc`
- `CompressibleEuler.convex_eulerAdmissibleSet`, `CompressibleEuler.isOpen_eulerAdmissibleSet`, `CompressibleEuler.strictConvexOn_eulerMathEntropy`
- `CompressibleEuler.normalShockDensityRatio`, `CompressibleEuler.normalShockPressureRatio`, `CompressibleEuler.normalShockEntropyLogJump`, `CompressibleEuler.normalShockDensityRatio_gt_one`, `CompressibleEuler.normalShockPressureRatio_gt_one`, `CompressibleEuler.normalShockDensityRatio_lt_limit`, `CompressibleEuler.normalShock_hugoniot_eq`, `CompressibleEuler.normalShockEntropyLogJump_pos`, `CompressibleEuler.idealGasSpecificEntropy_normalShock_lt`

**Sources**: [Dafermos 2009](https://doi.org/10.1007/978-3-642-04048-1), *Hyperbolic Conservation Laws in Continuum Physics*; [Harten 1983](https://doi.org/10.1016/0021-9991(83)90118-3), *On the symmetric form of systems of conservation laws with entropy*; [Hughes, Franca & Mallet 1986](https://doi.org/10.1016/0045-7825(86)90127-1), *A new finite element formulation for computational fluid dynamics: I. Symmetric forms of the compressible Euler and Navier-Stokes equations and the second law of thermodynamics*


### Tadmor Entropy Pair, Entropy Variables, and Viscous Dissipation for Compressible Euler

`PaperLib.Analysis.CompressibleEuler.EntropyPair` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CompressibleEuler/EntropyPair.lean) · 100 public theorems · 22 definitions · 1,332 lines

Flags: 6 formalization caveats

Foundational theory of the multi-dimensional Tadmor mathematical entropy pair, Fréchet differentiation and entropy-flux compatibility on conservative states, and symmetric positive semidefinite Hughes–Mallet–Shakib viscous dissipation for a calorically perfect gas in arbitrary spatial dimension `d : ℕ`:

1. **Conservative-state bridge and primitive recovery**: `velocityOfCons`, `kineticEnergyOfCons`, `internalEnergyOfCons`, `consInner`, `consInnerCLM`, and the linear equivalence `consToFin` / `finToCons` preserving `dotProduct`.
2. **Tadmor ideal-gas entropy with positive reference state**: `thermoEntropy`, `tadmorEntropy`, affine bridge to `CompressibleEuler.eulerMathEntropy`, strict convexity `strictConvexOn_tadmorEntropy`, reference-state shift identity, and constant-density logarithmic internal-energy difference.
3. **Tadmor entropy variables and multivariable Fréchet derivative**: `tadmorEntropyVar`, momentum recovery, reference-state shift, multivariable Fréchet differentiability `hasFDerivAt_tadmorEntropy`, and 1D curve chain rule.
4. **Inviscid Euler flux, Tadmor entropy flux, potential, and Fréchet compatibility**: `eulerFlux`, `tadmorEntropyFlux`, `tadmorEntropyPotential`, exact potential identity and bridge to `NumericalAnalysis.SummationByParts.fluxPotential`, genuine Fréchet compatibility `hasFDerivAt_tadmorEntropyFlux`, `fderiv` form, and 1D chain-rule corollary.
5. **Newtonian viscous stress, viscous flux, and Hughes–Mallet–Shakib symmetric PSD diffusivity**: `newtonianStress`, symmetry, trace-free specialization at `2 / d`, Frobenius contraction nonnegativity for `bulkCoeff ≤ 2 / d`, `viscousFlux`, stress-cancellation contraction `consInner_tadmorEntropyVar_viscousFlux`, viscous entropy dissipation identity and nonnegativity, and explicit `(d + 2) × (d + 2)` diffusivity `hmsDiffusivity` satisfying block transpose symmetry, global quadratic-form nonnegativity, and exact viscous-flux recovery.
6. **Domain-authentic 3D witnesses**: admissible air state, strict convexity witness, and strictly positive viscous dissipation witness on `Fin 3` (`γ = 7 / 5`).

**Main declarations**

- `CompressibleEuler.velocityOfCons`, `CompressibleEuler.kineticEnergyOfCons`, `CompressibleEuler.internalEnergyOfCons`, `CompressibleEuler.consInner`, `CompressibleEuler.consInnerCLM`, `CompressibleEuler.consToFin`, `CompressibleEuler.finToCons`
- `CompressibleEuler.thermoEntropy`, `CompressibleEuler.tadmorEntropy`, `CompressibleEuler.mul_tadmorEntropy_eq_eulerMathEntropy_add`, `CompressibleEuler.strictConvexOn_tadmorEntropy`, `CompressibleEuler.tadmorEntropy_ref_shift`, `CompressibleEuler.tadmorEntropy_sub_of_fst_eq`
- `CompressibleEuler.tadmorEntropyVar`, `CompressibleEuler.tadmorEntropyVar_ref_shift`, `CompressibleEuler.hasFDerivAt_tadmorEntropy`, `CompressibleEuler.fderiv_tadmorEntropy`, `CompressibleEuler.hasDerivAt_tadmorEntropy_comp`
- `CompressibleEuler.eulerFlux`, `CompressibleEuler.tadmorEntropyFlux`, `CompressibleEuler.tadmorEntropyPotential`, `CompressibleEuler.consInner_tadmorEntropyVar_eulerFlux_sub`, `CompressibleEuler.fluxPotential_eulerFlux_eq_tadmorEntropyPotential`, `CompressibleEuler.hasFDerivAt_eulerFlux`, `CompressibleEuler.hasFDerivAt_tadmorEntropyFlux`, `CompressibleEuler.hasFDerivAt_tadmorEntropyFlux_fderiv`, `CompressibleEuler.hasDerivAt_tadmorEntropyFlux_comp`
- `CompressibleEuler.newtonianStress`, `CompressibleEuler.isSymm_newtonianStress`, `CompressibleEuler.trace_newtonianStress_zero`, `CompressibleEuler.frobenius_contraction_newtonianStress_nonneg`, `CompressibleEuler.viscousFlux`, `CompressibleEuler.consInner_tadmorEntropyVar_viscousFlux`, `CompressibleEuler.entropyVarGradCol`, `CompressibleEuler.sum_consInner_entropyVarGradCol_viscousFlux`, `CompressibleEuler.viscous_entropy_dissipation_nonneg`, `CompressibleEuler.hmsDiffusivity`, `CompressibleEuler.hmsDiffusivity_transpose`, `CompressibleEuler.hmsDiffusivity_quadForm_nonneg`, `CompressibleEuler.sum_hmsDiffusivity_mulVec_eq_viscousFlux`

**Sources**: [Majda 1984](https://doi.org/10.1007/978-1-4612-1116-7), *Compressible Fluid Flow and Systems of Conservation Laws in Several Space Variables*; [Tadmor 1987](https://doi.org/10.1090/s0025-5718-1987-0890255-3), *The Numerical Viscosity of Entropy Stable Schemes for Systems of Conservation Laws. I*; [Tadmor 2003](https://doi.org/10.1017/s0962492902000156), *Entropy stability theory for difference approximations of nonlinear conservation laws and related time-dependent problems*; [Hughes, Franca & Mallet 1986](https://doi.org/10.1016/0045-7825(86)90127-1), *A new finite element formulation for computational fluid dynamics: I. Symmetric forms of the compressible Euler and Navier-Stokes equations and the second law of thermodynamics*


### Geometric Quasi-Linearization, Rusanov Invariant Domains, and Euler Flux Jacobian

`PaperLib.Analysis.CompressibleEuler.GQL` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CompressibleEuler/GQL.lean) · 67 public theorems · 11 definitions · 1,372 lines

Flags: 6 formalization caveats

Foundational theory of the Wu–Shu Geometric Quasi-Linearization (GQL) characterization of the compressible Euler admissible state space, Guermond–Popov 1D Rusanov invariant-domain preservation, and explicit real-diagonalizability of the multi-dimensional Euler flux Jacobian:

1. **Wu–Shu Geometric Quasi-Linearization (GQL)**: test states `gqlTestState v = ((1 / 2) * ‖v‖ ^ 2, -v, 1)`, exact quadratic-completion identity `consInner_gqlTestState_eq_internalEnergy`, GQL characterization `mem_eulerAdmissibleSet_iff_forall_gqlTestState`, and symmetric block-bordered matrix form `eulerStateBorderMatrix` via `Matrix.blockBorder` (`mem_eulerAdmissibleSet_iff_posDef_eulerStateBorderMatrix` for `[NeZero d]` and `mem_eulerAdmissibleSet_iff_fst_pos_and_posDef_eulerStateBorderMatrix` in general dimension `d : ℕ`).
2. **Guermond–Popov 1D Rusanov Invariant-Domain Theorem**: Rusanov intermediate state `eulerRusanovState`, exact algebraic identity `two_mul_internalEnergy_add_smul_eulerFlux`, sharp single-state wave-shifted admissibility `add_inv_smul_eulerFlux_mem_eulerAdmissibleSet` and `sub_inv_smul_eulerFlux_mem_eulerAdmissibleSet`, and invariant-domain preservation `eulerRusanovState_mem_eulerAdmissibleSet`.
3. **Multi-Dimensional Euler Flux Jacobian and Real-Diagonalizability**: explicit Fréchet Jacobian linear map `eulerFluxJac` and matrix `eulerFluxJacMatrix`, wave eigenvalues `eulerFluxJacEigvals` ($v_j - c$, $v_j$, $v_j + c$), explicit right and left eigenvector matrices `eulerFluxJacEigvecMatrix` and `eulerFluxJacLeftEigMatrix`, similarity diagonalization `eulerFluxJacMatrix_conj_eigvec`, `isRealDiagonalizable_eulerFluxJacMatrix`, characteristic polynomial and eigenvalue bounds `abs_eigenvalue_le_eulerFluxJac`, and affine matrix pencil diagonalizability `isRealDiagonalizable_smul_one_add_smul_eulerFluxJacMatrix`.
4. **Domain-Authentic 2D Witnesses (`Fin 2`, $\gamma = 5 / 3$)**: supersonic admissible witness `sampleSupersonicState2D`, Rusanov and diagonalizability witnesses, GQL vacuum-boundary separation witness `(0, 0, 1)`, and sub-CFL admissibility failure witness.

**Main declarations**

- `CompressibleEuler.gqlTestState`, `CompressibleEuler.consInner_gqlTestState`, `CompressibleEuler.consInner_gqlTestState_eq_internalEnergy`, `CompressibleEuler.mem_eulerAdmissibleSet_iff_forall_gqlTestState`
- `CompressibleEuler.eulerStateBorderMatrix`, `CompressibleEuler.isSymm_eulerStateBorderMatrix`, `CompressibleEuler.schurComplementScalar_eulerStateBorderMatrix`, `CompressibleEuler.mem_eulerAdmissibleSet_iff_fst_pos_and_posDef_eulerStateBorderMatrix`, `CompressibleEuler.mem_eulerAdmissibleSet_iff_posDef_eulerStateBorderMatrix`
- `CompressibleEuler.eulerRusanovState`, `CompressibleEuler.eulerRusanovState_self`, `CompressibleEuler.two_mul_internalEnergy_add_smul_eulerFlux`, `CompressibleEuler.add_inv_smul_eulerFlux_mem_eulerAdmissibleSet`, `CompressibleEuler.sub_inv_smul_eulerFlux_mem_eulerAdmissibleSet`, `CompressibleEuler.eulerRusanovState_mem_eulerAdmissibleSet`
- `CompressibleEuler.eulerFluxJac`, `CompressibleEuler.hasFDerivAt_eulerFlux_eq_linearMap`, `CompressibleEuler.eulerFluxJacMatrix`, `CompressibleEuler.eulerFluxJacEigvals`, `CompressibleEuler.eulerFluxJacEigvecLin`, `CompressibleEuler.eulerFluxJacLeftEigLin`, `CompressibleEuler.eulerFluxJacEigvecMatrix`, `CompressibleEuler.eulerFluxJacLeftEigMatrix`, `CompressibleEuler.eulerFluxJacLeftEigMatrix_mul_eigvec`, `CompressibleEuler.isUnit_eulerFluxJacEigvecMatrix_det`, `CompressibleEuler.eulerFluxJacMatrix_conj_eigvec`, `CompressibleEuler.isRealDiagonalizable_eulerFluxJacMatrix`, `CompressibleEuler.isRoot_charpoly_eulerFluxJacMatrix_iff`, `CompressibleEuler.abs_eigenvalue_le_eulerFluxJac`, `CompressibleEuler.abs_eigenvalue_le_eulerFluxJac_of_mulVec`, `CompressibleEuler.smul_one_add_smul_eulerFluxJacMatrix_conj`, `CompressibleEuler.isRealDiagonalizable_smul_one_add_smul_eulerFluxJacMatrix`
- `CompressibleEuler.sampleSupersonicState2D`, `CompressibleEuler.gql_vacuum_boundary_witness_2D`, `CompressibleEuler.rusanov_sub_cfl_failure_witness_2D`

**Sources**: [LeVeque 2002](https://doi.org/10.1017/cbo9780511791253), *Finite Volume Methods for Hyperbolic Problems*; [Wu & Shu 2023](https://doi.org/10.1137/21m1458247), *Geometric Quasilinearization Framework for Analysis and Design of Bound-Preserving Schemes*; [Guermond & Popov 2016](https://doi.org/10.1137/16m1074291), *Invariant Domains and First-Order Continuous Finite Element Approximation for Hyperbolic Systems*; [Zhang & Shu 2010](https://doi.org/10.1016/j.jcp.2010.08.016), *On positivity-preserving high order discontinuous Galerkin schemes for compressible Euler equations on rectangular meshes*


### Isentropic Compressible Euler Equations, Total Energy Entropy, and Weak-Strong Uniqueness

`PaperLib.Analysis.CompressibleEuler.Isentropic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CompressibleEuler/Isentropic.lean) · 115 public theorems · 22 definitions · 1,467 lines

Flags: 10 formalization caveats

Layer 3 foundational theory of the multi-dimensional isentropic polytropic compressible Euler equations ($p(\rho) = C \rho^\gamma$):

1. **Isentropic polytropic thermodynamics and conservative variables**: `isenPressure`, `isenSoundSpeedSq`, `isenSoundSpeed` (including the $n$-dimensional similarity specialization $\gamma = (n + 3)/(n + 1)$, $C = 1$), bridges to `CompressibleEuler.polytropicPressure` and `CompressibleEuler.polytropicSoundSpeedSq`, conservative state space `isenAdmissibleSet d = {U | 0 < U.1}`, velocity `isenVelocity`, isentropic Euler flux `isenFlux` with exact Fréchet Jacobian `isenFluxFDeriv`, and radial reduction bridging directly to `CompressibleEuler.radialMassResidual`, `CompressibleEuler.radialConservativeMassResidual`, `CompressibleEuler.radialConservativeMomentumResidual`, and `CompressibleEuler.IsRadialEulerSolution`.
2. **Total energy entropy pair $(\Phi, \Psi)$**: mechanical total energy `isenTotalEnergy`, primitive-variable total energy `isenPrimTotalEnergy`, entropy flux `isenEntropyFlux`, entropy variables `isenEntropyVar`, multivariable Fréchet derivative `hasFDerivAt_isenTotalEnergy`, strict convexity `strictConvexOn_isenTotalEnergy` on `isenAdmissibleSet d` (`0 < C`, `1 < γ`), primitive-variable vacuum non-strictness `not_strictConvexOn_isenPrimTotalEnergy_nonneg` on `{P | 0 ≤ P.1}` when `1 ≤ d`, conservative vacuum blowup `tendsto_isenTotalEnergy_zero_atTop` as $\rho \to 0^+$ for nonzero momentum, and exact Fréchet entropy-flux compatibility `hasFDerivAt_isenEntropyFlux`.
3. **Dafermos relative entropy and weak-strong uniqueness**: `isenRelEntropy`, kinetic-plus-internal energy decomposition, nonnegativity and positive definiteness, relative flux `isenRelFlux` and relative entropy flux `isenRelEntropyFlux`, pointwise Dafermos balance via Hessian symmetry, and Grönwall-based weak-strong uniqueness on general measure spaces and radial intervals.
4. **Domain-authentic 3D witnesses**: positive and negative witnesses on `ℝ × EuclideanSpace ℝ (Fin 3)` at `C = 1`, `γ = 5 / 3`.

**Main declarations**

- `CompressibleEuler.isenPressure`, `CompressibleEuler.isenSoundSpeedSq`, `CompressibleEuler.isenSoundSpeed`, `CompressibleEuler.isenSoundSpeed_special_n`
- `CompressibleEuler.isenAdmissibleSet`, `CompressibleEuler.isenInner`, `CompressibleEuler.isenInnerCLM`, `CompressibleEuler.isenVelocity`, `CompressibleEuler.isenFlux`, `CompressibleEuler.isenFluxFDeriv`, `CompressibleEuler.hasFDerivAt_isenFlux`, `CompressibleEuler.isRadialEulerSolution_of_isenConservative`
- `CompressibleEuler.isenInternalEnergy`, `CompressibleEuler.isenTotalEnergy`, `CompressibleEuler.isenPrimTotalEnergy`, `CompressibleEuler.isenEntropyFlux`, `CompressibleEuler.isenEntropyVar`, `CompressibleEuler.hasFDerivAt_isenTotalEnergy`, `CompressibleEuler.strictConvexOn_isenTotalEnergy`, `CompressibleEuler.not_strictConvexOn_isenPrimTotalEnergy_nonneg`, `CompressibleEuler.tendsto_isenTotalEnergy_zero_atTop`, `CompressibleEuler.hasFDerivAt_isenEntropyFlux`
- `CompressibleEuler.isenRelInternalEnergy`, `CompressibleEuler.isenRelEntropy`, `CompressibleEuler.isenRelFlux`, `CompressibleEuler.isenRelEntropyFlux`, `CompressibleEuler.isenEntropyHessian`, `CompressibleEuler.dafermos_relEntropy_gronwall_le`, `CompressibleEuler.dafermos_weak_strong_uniqueness`, `CompressibleEuler.dafermos_weak_strong_uniqueness_radial`

**Sources**: [Dafermos 2009](https://doi.org/10.1007/978-3-642-04048-1), *Hyperbolic Conservation Laws in Continuum Physics*; [Dafermos 1979](https://doi.org/10.1007/bf00250353), *The second law of thermodynamics and stability*; [Merle, Raphaël, Rodnianski & Szeftel 2022](https://doi.org/10.4007/annals.2022.196.2.3), *On the implosion of a compressible fluid I: Smooth self-similar inviscid profiles*


### Self-Similar Compressible Euler Phase Plane

`PaperLib.Analysis.CompressibleEuler.PhasePlane` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CompressibleEuler/PhasePlane.lean) · 76 public theorems · 31 definitions · 694 lines

Flags: 10 formalization caveats

This module develops the algebraic phase-plane structure of radially symmetric self-similar flows for the ideal-gas compressible Euler equations in real dimension parameter $n$, adiabatic exponent $\gamma$, and similarity exponents $(\lambda, \kappa)$.

**Main declarations**

- Dimension and exponent shorthands and phase-plane functions: `CompressibleEuler.simM`, `CompressibleEuler.simMu`, `CompressibleEuler.simVStar`, `CompressibleEuler.simAlpha`, `CompressibleEuler.simK1`, `CompressibleEuler.simK2`, `CompressibleEuler.simK3`, `CompressibleEuler.simD`, `CompressibleEuler.simG`, `CompressibleEuler.simF`, `CompressibleEuler.simQExp`, `CompressibleEuler.isentropicKappa`.
- Critical lines, equilibria, reflection symmetries, and linear-combination identity: `CompressibleEuler.IsOnUpperCritLine`, `CompressibleEuler.IsOnLowerCritLine`, `CompressibleEuler.IsSimEquilibrium`, `CompressibleEuler.simD_eq_zero_iff`, `CompressibleEuler.simD_neg_right`, `CompressibleEuler.simG_neg_right`, `CompressibleEuler.simF_neg_right`, `CompressibleEuler.isSimEquilibrium_neg_right_iff`, `CompressibleEuler.simF_eq_linear_comb_simG_simD`, `CompressibleEuler.simF_on_upperCritLine`, `CompressibleEuler.simF_on_lowerCritLine`.
- Lazarus cubic eliminant, sonic quadratic, roots, and isentropic specializations: `CompressibleEuler.simCSqOfG`, `CompressibleEuler.simBeta`, `CompressibleEuler.simCubicEliminant`, `CompressibleEuler.simV4`, `CompressibleEuler.simKConst`, `CompressibleEuler.simSonicQuad`, `CompressibleEuler.simRadicandGen`, `CompressibleEuler.simVPlusGen`, `CompressibleEuler.simVMinusGen`, `CompressibleEuler.isentropicA`, `CompressibleEuler.isentropicQ`, `CompressibleEuler.isentropicVPlus`, `CompressibleEuler.isentropicVMinus`, `CompressibleEuler.inftyCoeffA`, `CompressibleEuler.inftyCoeffB`, `CompressibleEuler.lazarusNodeWronskian`, `CompressibleEuler.simSonicQuad_eq_mul_sub_roots`, `CompressibleEuler.simG_on_upperCritLine_eq_mul_simSonicQuad`, `CompressibleEuler.simCubicEliminant_one_add_eq_mul`, `CompressibleEuler.simCubicEliminant_one_add_simV4`, `CompressibleEuler.simG_on_upperCritLine_isentropic_eq_mul_roots`.

**Sources**: [Courant & Friedrichs 1976](https://doi.org/10.1007/978-1-4684-9364-1), *Supersonic Flow and Shock Waves*; [Lazarus 1981](https://doi.org/10.1137/0718022), *Self-Similar Solutions for Converging Shocks and Collapsing Cavities*; [Merle, Raphaël, Rodnianski & Szeftel 2022](https://doi.org/10.4007/annals.2022.196.2.3), *On the implosion of a compressible fluid I: Smooth self-similar inviscid profiles*


### Linearized 3D Radial Acoustic Waves, Radiation Fields, and Dispersive Riccati Models

`PaperLib.Analysis.CompressibleEuler.RadialAcousticWave` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CompressibleEuler/RadialAcousticWave.lean) · 36 public theorems · 11 definitions · 838 lines

Flags: 4 formalization caveats

This module develops the closed-form solution theory of the $(1 + 1)$-dimensional flat radial acoustic characteristic system \[ (\partial_t + \partial_r)\phi_+ = \frac{1}{r}(\phi_- - \phi_+), \qquad (\partial_t - \partial_r)\phi_- = \frac{1}{r}(\phi_- - \phi_+), \] on $\mathbb{R} \times (0, \infty)$ for general odd profile seeds $\psi : \mathbb{R} \to \mathbb{R}$, together with the arctan tail profile and the 1D versus 3D dispersive Riccati ordinary differential comparison models:

1. **General odd-seed radial acoustic wave**: closed-form D'Alembert radial characteristic fields `radialWavePlus` and `radialWaveMinus` associated to $(\psi, \Theta)$ with $\Theta'(z) = z\psi'(z)$, time-reflection symmetry $\phi_-(t, r) = \phi_+(-t, r)$, exact satisfaction of the radial characteristic transport system for $r \ne 0$, initial data $\phi_\pm(0, r) = -\alpha \psi(r) / r$, initial time derivatives $\pm \alpha \partial_r(\psi(r) / r)$, and exact outgoing/ingoing radiation-field identities $r(\partial_t - \partial_r)\phi_+ - 2\phi_+ = 2\alpha\psi'(t - r)$ and $r(\partial_t + \partial_r)\phi_- + 2\phi_- = -2\alpha\psi'(t + r)$.
2. **Arctan asymptotically flat tail profile**: explicit antiderivative $\Theta_{\arctan}(z) = \frac{1}{2}\ln(1 + z^2)$, global strict sign of the future and past radiation fields $\pm \frac{2\alpha}{1 + (t \mp r)^2}$, and global $3D$ dispersive wave decay $|\phi_+(t, r)| + |\phi_-(t, r)| \le \frac{108|\alpha|}{1 + |t| + r}$ for all $t \in \mathbb{R}$ and $r > 0$.
3. **Standard and 3D dispersive Riccati ODE models**: exact solution of $\dot{y} = y^2$ blowing up at $t = 1 / y_0$, and exact solution $y(t) = \frac{y_0}{1 - y_0\ln(1 + t)}$ of $\dot{y} = \frac{y^2}{1 + t}$ exhibiting finite-time blowup at $T = \exp(1 / y_0) - 1$ for compressive data $y_0 > 0$ versus global existence and logarithmic decay on $[0, \infty)$ for rarefactive data $y_0 < 0$.

**Main declarations**

- `CompressibleEuler.flatTimeDeriv`, `CompressibleEuler.flatRadDeriv`, `CompressibleEuler.flatOutgoingDeriv`, `CompressibleEuler.flatIngoingDeriv`
- `CompressibleEuler.radialWavePlus`, `CompressibleEuler.radialWaveMinus`, `CompressibleEuler.radialWaveMinus_eq_radialWavePlus_neg`
- `CompressibleEuler.flatOutgoingDeriv_radialWavePlus`, `CompressibleEuler.flatIngoingDeriv_radialWaveMinus`, `CompressibleEuler.radiationFieldPlus_radialWavePlus`, `CompressibleEuler.radiationFieldMinus_radialWaveMinus`
- `CompressibleEuler.arctanSeedAntideriv`, `CompressibleEuler.arctanWavePlus`, `CompressibleEuler.arctanWaveMinus`, `CompressibleEuler.abs_arctanWave_sum_le`
- `CompressibleEuler.riccatiSol`, `CompressibleEuler.dispersiveRiccatiSol`, `CompressibleEuler.hasDerivAt_dispersiveRiccatiSol`, `CompressibleEuler.tendsto_dispersiveRiccatiSol_blowup`, `CompressibleEuler.dispersiveRiccatiSol_global_decay`

**Sources**: [Courant & Friedrichs 1976](https://doi.org/10.1007/978-1-4684-9364-1), *Supersonic Flow and Shock Waves*; [Seo & Moon 2006](https://doi.org/10.1016/j.jcp.2006.03.003), *Linearized perturbed compressible equations for low Mach number aeroacoustics*; [Munz, Dumbser & Roller 2007](https://doi.org/10.1016/j.jcp.2007.02.022), *Linearized acoustic perturbation equations for low Mach number flow with variable density and temperature*


### Polytropic Thermodynamics, Radial Field Calculus, and Compressible Euler Reduction

`PaperLib.Analysis.CompressibleEuler.RadialEquations` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CompressibleEuler/RadialEquations.lean) · 69 public theorems · 21 definitions · 849 lines

Flags: 11 formalization caveats

Foundational theory of the multi-dimensional full compressible Euler equations for a polytropic ideal gas under radial symmetry:

1. **Polytropic ideal gas thermodynamics**: equation of state $p = (\gamma - 1)\rho e$, sound speed $c^2 = \gamma p / \rho$, sound-speed parametrizations of $e$ and $p$, specific total energy $E = e + u^2 / 2$, and specific entropy factor $c^2 \rho^{1 - \gamma}$.
2. **Multivariable Fréchet calculus for radial fields on `EuclideanSpace ℝ (Fin d)`**: radial unit direction $\boldsymbol{\omega}(\mathbf{x}) = \|\mathbf{x}\|^{-1}\mathbf{x}$, radial scalar and vector fields, exact Fréchet derivatives at $\mathbf{x} \ne 0$, coordinate partials, and radial divergence $\mathrm{div}_{\mathbf{x}}(u(r)\boldsymbol{\omega}) = u'(r) + \frac{d-1}{r}u$.
3. **Multi-D and radial compressible Euler residuals**: conservative multi-D residuals, exact radial reduction with $m = d - 1$ (both on jets and on Fréchet derivatives of radial fields), and equivalence of conservative and non-conservative radial Euler systems.
4. **Scale-invariant power-law ODE**: $\mu(t) = |t / t_0|^{\alpha}$, linear ODE differentiation and uniqueness $\dot{\mu}(t) = \frac{\alpha}{t}\mu(t)$ on $(-\infty, 0)$, and collapse asymptotics as $t \to 0^-$.

**Main declarations**

- `PaperLib.CompressibleEuler.polytropicPressure`, `PaperLib.CompressibleEuler.polytropicSoundSpeedSq`, `PaperLib.CompressibleEuler.polytropicInternalEnergyOfSoundSpeed`, `PaperLib.CompressibleEuler.polytropicPressureOfSoundSpeed`, `PaperLib.CompressibleEuler.specificTotalEnergy`, `PaperLib.CompressibleEuler.specificEntropyFactor`
- `PaperLib.CompressibleEuler.radialUnitDir`, `PaperLib.CompressibleEuler.radialScalarField`, `PaperLib.CompressibleEuler.radialVectorField`, `PaperLib.CompressibleEuler.hasFDerivAt_radialScalarField`, `PaperLib.CompressibleEuler.radialScalarField_partial`, `PaperLib.CompressibleEuler.hasFDerivAt_radialVectorField`, `PaperLib.CompressibleEuler.radialVectorField_partial_entry`, `PaperLib.CompressibleEuler.radialVectorField_div`
- `PaperLib.CompressibleEuler.multiDSpecificTotalEnergy`, `PaperLib.CompressibleEuler.multiDMassResidual`, `PaperLib.CompressibleEuler.multiDMomentumResidual`, `PaperLib.CompressibleEuler.multiDEnergyResidual`, `PaperLib.CompressibleEuler.radialMassResidual`, `PaperLib.CompressibleEuler.radialMomentumResidual`, `PaperLib.CompressibleEuler.radialSoundSpeedResidual`, `PaperLib.CompressibleEuler.radialConservativeMassResidual`, `PaperLib.CompressibleEuler.radialConservativeMomentumResidual`, `PaperLib.CompressibleEuler.radialConservativeEnergyResidual`, `PaperLib.CompressibleEuler.IsRadialEulerSolution`, `PaperLib.CompressibleEuler.isRadialEulerSolution_iff_conservative`
- `PaperLib.CompressibleEuler.charDensityPowerLaw`, `PaperLib.CompressibleEuler.hasDerivAt_charDensityPowerLaw`, `PaperLib.CompressibleEuler.eq_charDensityPowerLaw_of_hasDerivAt`, `PaperLib.CompressibleEuler.tendsto_charDensityPowerLaw_nhdsWithin_zero_iff`, `PaperLib.CompressibleEuler.tendsto_charDensityPowerLaw_nhdsWithin_zero_atTop_of_neg`

**Sources**: [Majda 1984](https://doi.org/10.1007/978-1-4612-1116-7), *Compressible Fluid Flow and Systems of Conservation Laws in Several Space Variables*; [Chisnell 1957](https://doi.org/10.1017/s0022112057000130), *The motion of a shock wave in a channel, with applications to cylindrical and spherical shock waves*; [Wu 1996](https://doi.org/10.1093/qjmam/49.4.501), *Structure and stability of a spherical shock wave in a Van der Waals gas*


### Self-Similar Compressible Euler Ansatz, ODE Reduction, and Entropy Integral

`PaperLib.Analysis.CompressibleEuler.RadialSimilarity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CompressibleEuler/RadialSimilarity.lean) · 48 public theorems · 10 definitions · 1,056 lines

Flags: 7 formalization caveats

Foundational theory of the Guderley–Lazarus self-similar ansatz for radially symmetric compressible Euler flows of an ideal polytropic gas in real dimension parameter $n$, adiabatic exponent $\gamma$, and similarity exponents $(\lambda, \kappa)$:

1. **Self-similar ansatz variables and exact partial derivatives**: similarity coordinate $x(t, r) = t / r^\lambda$, density $\rho(t, r) = r^\kappa R(x)$, radial velocity $u(t, r) = -\frac{r^{1 - \lambda}}{\lambda}\frac{V(x)}{x}$, sound speed $c(t, r) = -\frac{r^{1 - \lambda}}{\lambda}\frac{C(x)}{x}$, coupled similarity vector fields, reflection identities, and exact `HasDerivAt` time and radial partial derivatives.
2. **Coupled similarity ODEs, autonomous phase-plane ODE, and radial Euler reduction**: solution predicates `IsSimilarityODESolutionOn` and `IsAutonomousPhaseTrajectoryOn` with reflection symmetry across $(x, C) \mapsto (-x, -C)$, direct algebraic and `deriv`-level substitution of the self-similar ansatz into `radialMassResidual`, `radialSoundSpeedResidual`, and `radialMomentumResidual`, reduction to `IsRadialEulerSolution`, forward elimination and backward lifting between the coupled similarity ODEs and the autonomous phase-plane ODE, and critical-line crossing admissibility.
3. **Exact entropy first integral, constancy on convex sets, and isentropic reduction**: the entropy integral factor $(C / x)^2 R^{1 - \gamma} (R |1 + V|)^q$, positivity, exact `HasDerivAt ... 0` constancy along solutions of the similarity mass and sound-speed ODEs, global constancy on any convex subset of $\mathbb{R}$, specialization to the isentropic exponent $\kappa = \hat\kappa = 2(1 - \lambda) / (\gamma - 1)$, and exact spacetime invariance of `specificEntropyFactor`.

**Main declarations**

- `CompressibleEuler.simVarX`, `CompressibleEuler.simDensity`, `CompressibleEuler.simVelocity`, `CompressibleEuler.simSoundSpeed`, `CompressibleEuler.simVectorFieldV`, `CompressibleEuler.simVectorFieldC`, `CompressibleEuler.simVelocity_simVarX_eq`, `CompressibleEuler.simSoundSpeed_simVarX_eq`, `CompressibleEuler.simVectorFieldV_neg_x_neg_C`, `CompressibleEuler.simVectorFieldC_neg_x_neg_C`, `CompressibleEuler.hasDerivAt_simVarX_time`, `CompressibleEuler.hasDerivAt_simVarX_radius`, `CompressibleEuler.hasDerivAt_simDensity_time`, `CompressibleEuler.hasDerivAt_simDensity_radius`, `CompressibleEuler.hasDerivAt_simVelocity_time`, `CompressibleEuler.hasDerivAt_simVelocity_radius`, `CompressibleEuler.hasDerivAt_simSoundSpeed_time`, `CompressibleEuler.hasDerivAt_simSoundSpeed_radius`
- `CompressibleEuler.IsSimilarityODESolutionOn`, `CompressibleEuler.IsAutonomousPhaseTrajectoryOn`, `CompressibleEuler.isSimilarityODESolutionOn_reflect`, `CompressibleEuler.simMassODE_reflect`, `CompressibleEuler.radialMassResidual_simAnsatz`, `CompressibleEuler.radialSoundSpeedResidual_simAnsatz`, `CompressibleEuler.radialMomentumResidual_simAnsatz`, `CompressibleEuler.radialMassResidual_deriv_simAnsatz`, `CompressibleEuler.radialSoundSpeedResidual_deriv_simAnsatz`, `CompressibleEuler.radialMomentumResidual_deriv_simAnsatz`, `CompressibleEuler.simODE_of_isRadialEulerSolution_simAnsatz`, `CompressibleEuler.simODE_of_isRadialEulerSolution_deriv_simAnsatz`, `CompressibleEuler.isRadialEulerSolution_simAnsatz_of_isSimilarityODESolutionOn`, `CompressibleEuler.isRadialEulerSolution_deriv_simAnsatz_of_isSimilarityODESolutionOn`, `CompressibleEuler.simG_mul_deriv_C_eq_simF_mul_deriv_V_of_isSimilarityODESolutionOn`, `CompressibleEuler.isSimilarityODESolutionOn_of_isAutonomousPhaseTrajectoryOn`, `CompressibleEuler.isSimEquilibrium_of_simD_eq_zero`
- `CompressibleEuler.entropyIntegralFactor`, `CompressibleEuler.isentropicEntropyFactor`, `CompressibleEuler.entropyIntegralFactor_pos`, `CompressibleEuler.entropyIntegralFactor_isentropicKappa`, `CompressibleEuler.hasDerivAt_entropyIntegralFactor_zero`, `CompressibleEuler.entropyIntegralFactor_const_of_convex`, `CompressibleEuler.hasDerivAt_isentropicEntropyFactor_zero`, `CompressibleEuler.isentropicEntropyFactor_const_of_convex`, `CompressibleEuler.specificEntropyFactor_simDensity_simSoundSpeed_isentropicKappa`

**Sources**: [Courant & Friedrichs 1976](https://doi.org/10.1007/978-1-4684-9364-1), *Supersonic Flow and Shock Waves*; [Lazarus 1981](https://doi.org/10.1137/0718022), *Self-Similar Solutions for Converging Shocks and Collapsing Cavities*; [Merle, Raphaël, Rodnianski & Szeftel 2022](https://doi.org/10.4007/annals.2022.196.2.4), *On the implosion of a compressible fluid II: Singularity formation*


### Steady One-Dimensional Rayleigh Heating Equations and Monotonicity

`PaperLib.Analysis.CompressibleEuler.RayleighHeating` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CompressibleEuler/RayleighHeating.lean) · 59 public theorems · 10 definitions · 1,394 lines

Flags: 9 formalization caveats

Theory of steady one-dimensional compressible Euler heat addition (Rayleigh heating jump), choking Mach numbers, upwind heating domain, physical branch selection, thermodynamic trends, continuity, derivatives, and strict monotonicity of the weak subsonic heating velocity and pressure ratios.

**Main declarations**

- `CompressibleEuler.IsHeatingBalance`, `CompressibleEuler.IsPhysicalHeating`, `CompressibleEuler.heatingDiscriminant`, `CompressibleEuler.maxHeatingParam`, `CompressibleEuler.subsonicChokingMach`, `CompressibleEuler.subsonicChokingMach_eq_piecewise`, `CompressibleEuler.supersonicChokingMach`, `CompressibleEuler.subsonicHeatVelRatio`, `CompressibleEuler.subsonicHeatPressRatio`, `CompressibleEuler.supersonicHeatVelRatio`, `CompressibleEuler.supersonicHeatPressRatio`
- `CompressibleEuler.subsonicChokingMach_pos`, `CompressibleEuler.subsonicChokingMach_lt_one`, `CompressibleEuler.one_lt_supersonicChokingMach`, `CompressibleEuler.subsonicChokingMach_lt_supersonicChokingMach`, `CompressibleEuler.two_mul_gamma_subsonicChokingMach_sq_sub_gamma_add_one_pos_iff`, `CompressibleEuler.subsonicChokingMach_sq_eq_prandtl`, `CompressibleEuler.supersonicChokingMach_sq_eq_prandtl`
- `CompressibleEuler.le_maxHeatingParam_iff_ge`, `CompressibleEuler.le_maxHeatingParam_iff_lt`, `CompressibleEuler.heatingDiscriminant_sq_mul_mach_sq`, `CompressibleEuler.heatingDiscriminant_eq_zero_of_eq_subsonicChokingMach`, `CompressibleEuler.heatingDiscriminant_eq_zero_of_eq_supersonicChokingMach`, `CompressibleEuler.heatingDiscriminant_pos_of_lt_subsonicChokingMach`, `CompressibleEuler.heatingDiscriminant_pos_of_supersonicChokingMach_lt`
- `CompressibleEuler.isHeatingBalance_iff_branches`, `CompressibleEuler.isPhysicalHeating_subsonic_eq`, `CompressibleEuler.isPhysicalHeating_supersonic_eq`, `CompressibleEuler.isPhysicalHeating_unique`, `CompressibleEuler.isPhysicalHeating_subsonic_trends`, `CompressibleEuler.isPhysicalHeating_supersonic_trends`, `CompressibleEuler.one_lt_subsonicHeatVelRatio`, `CompressibleEuler.subsonicHeatPressRatio_lt_one`, `CompressibleEuler.subsonicHeatVelRatio_pos`, `CompressibleEuler.subsonicHeatPressRatio_pos`, `CompressibleEuler.continuousOn_subsonicHeatVelRatio`, `CompressibleEuler.continuousOn_subsonicHeatPressRatio`
- `CompressibleEuler.hasDerivAt_subsonicHeatVelRatio`, `CompressibleEuler.deriv_subsonicHeatVelRatio_pos`, `CompressibleEuler.strictMonoOn_subsonicHeatVelRatio`, `CompressibleEuler.hasDerivAt_subsonicHeatPressRatio`, `CompressibleEuler.deriv_subsonicHeatPressRatio_neg`, `CompressibleEuler.strictAntiOn_subsonicHeatPressRatio`
- `CompressibleEuler.exists_isPhysicalHeating_subsonic_witness`, `CompressibleEuler.exists_isPhysicalHeating_large_k_witness`, `CompressibleEuler.not_isPhysicalHeating_sonic_witness`

**Sources**: [Courant & Friedrichs 1976](https://doi.org/10.1007/978-1-4684-9364-1), *Supersonic Flow and Shock Waves*; [Clarke, Kassoy & Riley 1984](https://doi.org/10.1098/rspa.1984.0060), *Shocks generated in a confined gas due to rapid heat addition at the boundary. I. Weak shock waves*; [Chue, Clarke & Lee 1993](https://doi.org/10.1098/rspa.1993.0082), *Chapman-Jouguet deflagrations*


### One-Dimensional Compressible Euler Riemann Solver and Self-Similar Wave Fan

`PaperLib.Analysis.CompressibleEuler.RiemannSolver` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CompressibleEuler/RiemannSolver.lean) · 84 public theorems · 15 definitions · 1,348 lines

Flags: 2 formalization caveats

Theory of the classical 1D Riemann problem for the non-isentropic ideal-gas compressible Euler equations ($\gamma > 1$) on `eulerAdmissibleSet 1`:

1. **Combined 1-wave and 3-wave curves on $(0, \infty)$**: `eulerWaveOneVelocity`, `eulerWaveThreeVelocity`, `eulerWaveOneState`, and `eulerWaveThreeState` join the isentropic rarefaction branch ($p \le p_0$) to the Lax shock Hugoniot branch ($p > p_0$), with continuity, strict monotonicity, and exact limits at $0^+$ (`riemannInvariantOne`, `riemannInvariantThree`) and $+\infty$ ($\mp\infty$).
2. **Star-region pressure existence and uniqueness**: `existsUnique_eulerStarPressure1D` under the non-vacuum condition $u_R - u_L < 2 a_L / (\gamma - 1) + 2 a_R / (\gamma - 1)$, plus single-wave velocity solvability (`existsUnique_eulerWaveOneVelocity_eq`, `existsUnique_eulerWaveThreeVelocity_eq`).
3. **Wave predicates, localization, and classical Riemann fan**: `IsEulerOneWave1D`, `IsEulerThreeWave1D`, wave-curve equivalences, speed-location predicates `IsEulerOneWaveLocatedIn` / `IsEulerThreeWaveLocatedIn`, `ClassicalEulerRiemannFan1D` with canonical evaluation `eval`, uniqueness (`starStates_unique`, `eval_eq`), region lemmas, and exact solvability (`classicalEulerRiemannFan1D_nonempty_iff`).
4. **Sod shock tube and vacuum-violation witnesses**: complete wave-structure witness for the $\gamma = 7 / 5$ Sod shock tube and a vacuum-violation nonexistence witness.

**Main declarations**

- `CompressibleEuler.eulerWaveOneVelocity`, `CompressibleEuler.eulerWaveThreeVelocity`, `CompressibleEuler.eulerWaveOneState`, `CompressibleEuler.eulerWaveThreeState`, `CompressibleEuler.continuousOn_eulerWaveOneVelocity`, `CompressibleEuler.continuousOn_eulerWaveThreeVelocity`, `CompressibleEuler.strictAntiOn_eulerWaveOneVelocity`, `CompressibleEuler.strictMonoOn_eulerWaveThreeVelocity`, `CompressibleEuler.tendsto_eulerWaveOneVelocity_zero`, `CompressibleEuler.tendsto_eulerWaveOneVelocity_atTop`, `CompressibleEuler.tendsto_eulerWaveThreeVelocity_zero`, `CompressibleEuler.tendsto_eulerWaveThreeVelocity_atTop`
- `CompressibleEuler.existsUnique_eulerWaveOneVelocity_eq`, `CompressibleEuler.existsUnique_eulerWaveThreeVelocity_eq`, `CompressibleEuler.existsUnique_eulerStarPressure1D`
- `CompressibleEuler.IsEulerOneWave1D`, `CompressibleEuler.IsEulerThreeWave1D`, `CompressibleEuler.isEulerOneWave1D_iff_eulerWaveOneState`, `CompressibleEuler.isEulerThreeWave1D_iff_eulerWaveThreeState`, `CompressibleEuler.IsEulerOneWaveLocatedIn`, `CompressibleEuler.IsEulerThreeWaveLocatedIn`
- `CompressibleEuler.rarefactionOnePressure`, `CompressibleEuler.rarefactionThreePressure`, `CompressibleEuler.eulerRiemannWaveEval`, `CompressibleEuler.ClassicalEulerRiemannFan1D`, `CompressibleEuler.ClassicalEulerRiemannFan1D.eval`, `CompressibleEuler.ClassicalEulerRiemannFan1D.starStates_unique`, `CompressibleEuler.ClassicalEulerRiemannFan1D.eval_eq`, `CompressibleEuler.classicalEulerRiemannFan1D_nonempty_iff`
- `CompressibleEuler.sodLeftState`, `CompressibleEuler.sodRightState`, `CompressibleEuler.sodShockTube_witness`, `CompressibleEuler.not_nonempty_classicalEulerRiemannFan1D_vacuum_witness`

**Sources**: [LeVeque 2002](https://doi.org/10.1017/cbo9780511791253), *Finite Volume Methods for Hyperbolic Problems*; [Batten, Clarke, Lambert & Causon 1997](https://doi.org/10.1137/s1064827593260140), *On the Choice of Wavespeeds for the HLLC Riemann Solver*; [Glimm 1965](https://doi.org/10.1002/cpa.3160180408), *Solutions in the large for nonlinear hyperbolic systems of equations*


### One-Dimensional Compressible Euler Riemann Waves, Hyperbolicity, Shocks, and Rarefactions

`PaperLib.Analysis.CompressibleEuler.RiemannWave` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CompressibleEuler/RiemannWave.lean) · 96 public theorems · 27 definitions · 1,458 lines

Flags: 20 formalization caveats

Theory of the 1D non-isentropic ideal-gas compressible Euler equations ($\gamma > 1$) on `eulerAdmissibleSet 1`: conservative/primitive conversions, sound speed, Mach number, strict hyperbolicity of the $3 \times 3$ flux Jacobian, Rankine–Hugoniot jump relations, Lax 1- and 3-shock curves with converse uniqueness, Prandtl's normal-shock Mach relation, 1- and 3-rarefaction waves, Riemann invariants, contact discontinuities, and $\gamma = 7/5$ air witnesses.

**Main declarations**

- States, sound speed, Mach: `CompressibleEuler.eulerSoundSpeed`, `CompressibleEuler.eulerMach1D`, `CompressibleEuler.primToCons1D`, `CompressibleEuler.consToPrim1D`, `CompressibleEuler.primToCons1D_mem_eulerAdmissibleSet_iff`, `CompressibleEuler.consToPrim1D_primToCons1D`, `CompressibleEuler.primToCons1D_consToPrim1D`, `CompressibleEuler.eulerFlux_primToCons1D`, `CompressibleEuler.eulerSoundSpeed_pos`, `CompressibleEuler.eulerMach1D_sq_eq`, `CompressibleEuler.eulerSoundSpeed_primToCons1D`, `CompressibleEuler.eulerMach1D_primToCons1D`
- Hyperbolicity: `CompressibleEuler.eulerCharSpeeds1D`, `CompressibleEuler.eulerJacobian1D`, `CompressibleEuler.hasFDerivAt_eulerFlux1D_matrix`, `CompressibleEuler.eulerCharSpeeds1D_strictMono`, `CompressibleEuler.eulerRightEigenvectors1D`, `CompressibleEuler.eulerJacobian1D_mulVec_eulerRightEigenvectors1D`, `CompressibleEuler.linearIndependent_eulerRightEigenvectors1D`
- Shocks & Prandtl: `CompressibleEuler.IsEulerRankineHugoniot1D`, `CompressibleEuler.IsLaxOneShock1D`, `CompressibleEuler.IsLaxThreeShock1D`, `CompressibleEuler.shockDensityRatio`, `CompressibleEuler.shockOneVelocity`, `CompressibleEuler.shockThreeVelocity`, `CompressibleEuler.shockOneState`, `CompressibleEuler.shockThreeState`, `CompressibleEuler.shockOneSpeed`, `CompressibleEuler.shockThreeSpeed`, `CompressibleEuler.shockOneState_mem_eulerAdmissibleSet`, `CompressibleEuler.shockThreeState_mem_eulerAdmissibleSet`, `CompressibleEuler.isEulerRankineHugoniot1D_shockOneState`, `CompressibleEuler.isLaxOneShock1D_shockOneState`, `CompressibleEuler.isEulerRankineHugoniot1D_shockThreeState`, `CompressibleEuler.isLaxThreeShock1D_shockThreeState`, `CompressibleEuler.eq_shockOneState_of_isLaxOneShock1D`, `CompressibleEuler.eq_shockThreeState_of_isLaxThreeShock1D`, `CompressibleEuler.prandtlMachSq`, `CompressibleEuler.isEulerRankineHugoniot1D_zero_mach_sq`
- Rarefactions & contacts: `CompressibleEuler.rarefactionDensity`, `CompressibleEuler.rarefactionOneVelocity`, `CompressibleEuler.rarefactionThreeVelocity`, `CompressibleEuler.rarefactionOneState`, `CompressibleEuler.rarefactionThreeState`, `CompressibleEuler.riemannInvariantOne`, `CompressibleEuler.riemannInvariantThree`, `CompressibleEuler.rarefactionOneState_mem_eulerAdmissibleSet`, `CompressibleEuler.rarefactionThreeState_mem_eulerAdmissibleSet`, `CompressibleEuler.idealGasSpecificEntropy_rarefactionOneState`, `CompressibleEuler.idealGasSpecificEntropy_rarefactionThreeState`, `CompressibleEuler.riemannInvariantOne_rarefactionOneState`, `CompressibleEuler.riemannInvariantThree_rarefactionThreeState`, `CompressibleEuler.strictAntiOn_charSpeedOne_rarefactionOneState`, `CompressibleEuler.strictMonoOn_charSpeedThree_rarefactionThreeState`, `CompressibleEuler.strictAntiOn_eulerMach1D_rarefactionOneState`, `CompressibleEuler.IsEulerContact1D`, `CompressibleEuler.IsEulerContact1D.isEulerRankineHugoniot1D`

**Sources**: [Lax 1973](https://doi.org/10.1137/1.9781611970562), *Hyperbolic Systems of Conservation Laws and the Mathematical Theory of Shock Waves*; [Lax 1957](https://doi.org/10.1002/cpa.3160100406), *Hyperbolic systems of conservation laws II*; [Liu 1975](https://doi.org/10.1016/0022-0396(75)90091-1), *The Riemann problem for general systems of conservation laws*


### One-Dimensional Compressible Euler Riemann Waves

`PaperLib.Analysis.CompressibleEuler.RiemannWaves` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CompressibleEuler/RiemannWaves.lean) · 108 public theorems · 20 definitions · 1,425 lines

Flags: 11 formalization caveats

Foundational theory of one-dimensional polytropic ideal-gas primitive states (`PrimState`), conservative and 1D Euler flux bridges (`PrimState.toCons`, `eulerFlux1D`), Rankine–Hugoniot jump relations (`IsJumpRH`), Lax 1- and 3-shocks (`IsOneShock`, `IsThreeShock`), contact discontinuities (`IsContact`), centered rarefaction fans (`centeredOneRarefaction`, `centeredThreeRarefaction`), and Toro pressure–velocity wave curves (`toroWaveCurve`), together with diatomic gas ($\gamma = 7 / 5$) positive and negative witnesses.

**Main declarations**

- `CompressibleEuler.PrimState`, `CompressibleEuler.IsPrimAdmissible`, `CompressibleEuler.PrimState.toCons`, `CompressibleEuler.eulerPressureOfCons_toCons`, `CompressibleEuler.velocityOfCons_toCons`, `CompressibleEuler.PrimState.soundSpeed`, `CompressibleEuler.PrimState.mach`, `CompressibleEuler.PrimState.signedMach`, `CompressibleEuler.PrimState.enthalpy`, `CompressibleEuler.eulerFlux1D`, `CompressibleEuler.eulerFlux1D_eq_consToFin_eulerFlux`
- `CompressibleEuler.IsJumpRH`, `CompressibleEuler.isJumpRH_iff_components`, `CompressibleEuler.IsOneShock`, `CompressibleEuler.IsThreeShock`, `CompressibleEuler.IsContact`, `CompressibleEuler.isJumpRH_of_isContact`
- `CompressibleEuler.toroWaveCurve`, `CompressibleEuler.continuousOn_toroWaveCurve`, `CompressibleEuler.strictMonoOn_toroWaveCurve`, `CompressibleEuler.toroWaveCurve_pos_iff`, `CompressibleEuler.toroWaveCurve_neg_iff`, `CompressibleEuler.toroWaveCurve_eq_zero_iff`
- `CompressibleEuler.isOneShock_p_lt`, `CompressibleEuler.isOneShock_rho_lt`, `CompressibleEuler.isOneShock_u_lt`, `CompressibleEuler.isOneShock_toro_eq`, `CompressibleEuler.isThreeShock_p_gt`, `CompressibleEuler.isThreeShock_rho_gt`, `CompressibleEuler.isThreeShock_u_lt`, `CompressibleEuler.isThreeShock_toro_eq`
- `CompressibleEuler.centeredOneRarefaction`, `CompressibleEuler.centeredThreeRarefaction`, `CompressibleEuler.isPrimAdmissible_centeredOneRarefaction`, `CompressibleEuler.isPrimAdmissible_centeredThreeRarefaction`, `CompressibleEuler.hasDerivAt_centeredOneRarefaction_mass_antideriv`, `CompressibleEuler.hasDerivAt_centeredOneRarefaction_mom_antideriv`, `CompressibleEuler.hasDerivAt_centeredThreeRarefaction_mass_antideriv`, `CompressibleEuler.hasDerivAt_centeredThreeRarefaction_mom_antideriv`, `CompressibleEuler.centeredOneRarefaction_mass_residual`, `CompressibleEuler.centeredOneRarefaction_mom_residual`, `CompressibleEuler.centeredThreeRarefaction_mass_residual`, `CompressibleEuler.centeredThreeRarefaction_mom_residual`, `CompressibleEuler.strictMono_centeredOneRarefaction_u`, `CompressibleEuler.strictMono_centeredThreeRarefaction_u`, `CompressibleEuler.IsOneRarefaction`, `CompressibleEuler.IsThreeRarefaction`, `CompressibleEuler.IsOneWave`, `CompressibleEuler.IsThreeWave`, `CompressibleEuler.isOneWave_toro_eq`, `CompressibleEuler.isThreeWave_toro_eq`, `CompressibleEuler.isOneWave_u_sub_mul_p_sub_nonpos`, `CompressibleEuler.isThreeWave_u_sub_mul_p_sub_nonneg`

**Sources**: [LeVeque 1992](https://doi.org/10.1007/978-3-0348-8629-1), *Numerical Methods for Conservation Laws*; [Lax 1957](https://doi.org/10.1002/cpa.3160100406), *Hyperbolic systems of conservation laws II*; [Roe 1997](https://doi.org/10.1006/jcph.1997.5705), *Approximate Riemann Solvers, Parameter Vectors, and Difference Schemes*


### Rotational Invariance of Compressible Euler Fluxes and Einfeldt–Roe Wave-Speed Bounds

`PaperLib.Analysis.CompressibleEuler.RotationalInvariance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CompressibleEuler/RotationalInvariance.lean) · 106 public theorems · 19 definitions · 1,307 lines

Flags: 6 formalization caveats

Layer 3 foundational theory of multi-dimensional rotational equivariance, rotated Harten–Lax–van Leer (HLL) numerical fluxes, and Roe–Einfeldt acoustic wave-speed estimates for a calorically perfect gas on canonical Euclidean state spaces `ℝ × EuclideanSpace ℝ (Fin d) × ℝ` and orthogonal frame transformations `EuclideanSpace ℝ (Fin d) ≃ₗᵢ[ℝ] EuclideanSpace ℝ (Fin d)` (zero proxy structures):

1. **Directional normal Euler flux and orthogonal conservative-state equivalence**: `eulerNormalFlux`, exact component evaluations (`eulerNormalFlux_fst`, `eulerNormalFlux_momentum`, `eulerNormalFlux_energy`), linearity in `n`, coordinate-axis specialization `eulerNormalFlux_single`, directional Tadmor potential identity `consInner_tadmorEntropyVar_eulerNormalFlux_sub`, bundled orthogonal state equivalence `rotateCons`, and orthogonal invariance of thermodynamic functionals and entropy variables.
2. **Orthogonal equivariance, Toro's rotational invariance theorem, and alignment geometry**: universal orthogonal equivariance `eulerNormalFlux_rotateCons` (without unit-norm hypotheses), Toro's rotational invariance identity `rotateCons_symm_eulerFlux_zero`, explicit Householder alignment `householderAlign` and existence `exists_linearIsometryEquiv_map_eq_single_zero` in every dimension `d + 1`, explicit 2D $SO(2)$ alignment `so2Align` with orientation uniqueness `eq_so2Align_of_map_eq_single_zero_of_det_eq_one`, and 3D $SO(3)$ tangential gauge freedom `exists_ne_linearIsometryEquiv_fix_single_zero_fin3`.
3. **Rotated HLL numerical flux, tangential-frame independence, and face anti-symmetry**: `rotatedHLLFlux`, global closed-form representation `rotatedHLLFlux_eq_hllFlux_normal`, tangential-frame independence `rotatedHLLFlux_congr`, diagonal consistency `rotatedHLLFlux_self`, opposite-normal face anti-symmetry `rotatedHLLFlux_reverse`, and orthogonal equivariance `rotatedHLLFlux_rotateCons`.
4. **Specific total enthalpy, Roe square-root averaging, and Einfeldt wave-speed bounds**: `specificTotalEnthalpy`, sound-speed-plus-kinetic decomposition and directional kinetic upper bound, `roeDensityRatio`, `roeAverage`, `roeSoundSpeedSq`, `roeSoundSpeed`, exact enthalpy– kinetic variance decomposition `roeSoundSpeedSq_eq_convex_add_sq`, strict Roe sound-speed positivity `roeSoundSpeed_pos`, `einfeldtLeftSpeed`, `einfeldtRightSpeed`, unconditional strict wave-speed ordering `einfeldtLeftSpeed_lt_einfeldtRightSpeed` and multi-dimensional admissible corollary `eulerEinfeldtLeft_lt_eulerEinfeldtRight`, uniform-state consistency, reflection anti-symmetry, orthogonal invariance, and rotated HLLE conservation corollaries.
5. **Domain-authentic 2D and 3D oblique Riemann witnesses**: explicit non-axis unit normals and distinct moving admissible 3D air states (`γ = 7 / 5`) jointly instantiating alignment, Einfeldt ordering, frame independence, and face conservation.

**Main declarations**

- `CompressibleEuler.eulerNormalFlux`, `CompressibleEuler.eulerNormalFlux_fst`, `CompressibleEuler.eulerNormalFlux_momentum`, `CompressibleEuler.eulerNormalFlux_energy`, `CompressibleEuler.eulerNormalFlux_single`, `CompressibleEuler.consInner_tadmorEntropyVar_eulerNormalFlux_sub`
- `CompressibleEuler.rotateCons`, `CompressibleEuler.kineticEnergyOfCons_rotateCons`, `CompressibleEuler.internalEnergyOfCons_rotateCons`, `CompressibleEuler.eulerPressureOfCons_rotateCons`, `CompressibleEuler.rotateCons_mem_eulerAdmissibleSet_iff`, `CompressibleEuler.eulerMathEntropy_rotateCons`, `CompressibleEuler.tadmorEntropy_rotateCons`, `CompressibleEuler.velocityOfCons_rotateCons`, `CompressibleEuler.tadmorEntropyVar_rotateCons`
- `CompressibleEuler.eulerNormalFlux_rotateCons`, `CompressibleEuler.rotateCons_symm_eulerFlux_zero`, `CompressibleEuler.householderAlign`, `CompressibleEuler.householderAlign_apply_self`, `CompressibleEuler.exists_linearIsometryEquiv_map_eq_single_zero`, `CompressibleEuler.so2Align`, `CompressibleEuler.det_so2Align`, `CompressibleEuler.eq_so2Align_of_map_eq_single_zero_of_det_eq_one`, `CompressibleEuler.fin3TangentialFlip`, `CompressibleEuler.exists_ne_linearIsometryEquiv_fix_single_zero_fin3`
- `CompressibleEuler.rotatedHLLFlux`, `CompressibleEuler.rotatedHLLFlux_eq_hllFlux_normal`, `CompressibleEuler.rotatedHLLFlux_congr`, `CompressibleEuler.rotatedHLLFlux_self`, `CompressibleEuler.rotatedHLLFlux_reverse`, `CompressibleEuler.rotatedHLLFlux_rotateCons`
- `CompressibleEuler.specificTotalEnthalpy`, `CompressibleEuler.specificTotalEnthalpy_eq_soundSpeedSq_add_kinetic`, `CompressibleEuler.half_mul_inner_velocityOfCons_sq_lt_specificTotalEnthalpy`, `CompressibleEuler.roeDensityRatio`, `CompressibleEuler.roeAverage`, `CompressibleEuler.roeAverage_eq_sqrt`, `CompressibleEuler.roeAverage_swap`, `CompressibleEuler.roeSoundSpeedSq`, `CompressibleEuler.roeSoundSpeedSq_eq_convex_add_sq`, `CompressibleEuler.roeSoundSpeed`, `CompressibleEuler.roeSoundSpeed_pos`, `CompressibleEuler.roeSoundSpeed_reverse`
- `CompressibleEuler.einfeldtLeftSpeed`, `CompressibleEuler.einfeldtRightSpeed`, `CompressibleEuler.einfeldtLeftSpeed_lt_einfeldtRightSpeed`, `CompressibleEuler.eulerEinfeldtLeft`, `CompressibleEuler.eulerEinfeldtRight`, `CompressibleEuler.eulerEinfeldtLeft_lt_eulerEinfeldtRight`, `CompressibleEuler.eulerEinfeldtLeft_self`, `CompressibleEuler.eulerEinfeldtRight_self`, `CompressibleEuler.eulerEinfeldtLeft_neg`, `CompressibleEuler.eulerEinfeldtRight_neg`, `CompressibleEuler.eulerEinfeldtLeft_rotateCons`, `CompressibleEuler.eulerEinfeldtRight_rotateCons`, `CompressibleEuler.rotatedHLLFlux_eulerEinfeldt_self`, `CompressibleEuler.rotatedHLLFlux_eulerEinfeldt_reverse`

**Sources**: [LeVeque 2002](https://doi.org/10.1017/cbo9780511791253), *Finite Volume Methods for Hyperbolic Problems*; [Roe 1981](https://doi.org/10.1016/0021-9991(81)90128-5), *Approximate Riemann solvers, parameter vectors, and difference schemes*; [Einfeldt 1988](https://doi.org/10.1137/0725021), *On Godunov-Type Methods for Gas Dynamics*; [Harten, Lax & Leer 1983](https://doi.org/10.1137/1025002), *On Upstream Differencing and Godunov-Type Schemes for Hyperbolic Conservation Laws*; [Batten, Clarke, Lambert & Causon 1997](https://doi.org/10.1137/s1064827593260140), *On the Choice of Wavespeeds for the HLLC Riemann Solver*


### Piecewise Self-Similar Profiles and Control-Volume Conservation

`PaperLib.Analysis.CompressibleEuler.SelfSimilarProfile` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CompressibleEuler/SelfSimilarProfile.lean) · 49 public theorems · 10 definitions · 871 lines

Flags: 2 formalization caveats

Theory of piecewise self-similar compressible Euler profiles with a localized stationary energy source at $\xi = 0$ and the self-similar mass–momentum control-volume conservation theorem:

1. **Segment profiles (`SimilaritySegment`)**: constant regions and valid centered $1$- or $3$-rarefaction fans with positive sound speed on $[a, b]$, admissibility, continuity of $\rho$ and $u$, strict velocity monotonicity on rarefactions, and mass/momentum antiderivatives.
2. **Mass–momentum jump compatibility**: `massAntiderivVal`, `momAntiderivVal`, and `IsMassMomJump` for Rankine–Hugoniot jumps ($\xi \ne 0$) and stationary heating interfaces ($\xi = 0$).
3. **Piecewise profiles (`PiecewiseSimilarity`)**: ordered breakpoints $\xi_0 < \dots < \xi_n$, evaluation `PiecewiseSimilarity.stateAt`, admissibility, and telescoping interval integrals.
4. **Control-volume conservation and velocity-sign corollaries**: exact integrals for $\rho$, $\rho u$, and $\rho(u - u_\infty)$, plus one-signed velocity constancy and segment exclusions.
5. **Diatomic gas witnesses ($\gamma = 7 / 5$)**: balanced three-segment profile, unbalanced jump counterexample, and valid $1$-rarefaction segment.

**Main declarations**

- `CompressibleEuler.SimilaritySegment`, `CompressibleEuler.SimilaritySegment.eval`, `CompressibleEuler.SimilaritySegment.ValidOn`, `CompressibleEuler.isPrimAdmissible_eval_of_validOn`, `CompressibleEuler.continuousOn_eval_rho_of_validOn`, `CompressibleEuler.continuousOn_eval_u_of_validOn`, `CompressibleEuler.strictMonoOn_eval_u_of_validOn_rare1`, `CompressibleEuler.strictMonoOn_eval_u_of_validOn_rare3`, `CompressibleEuler.seg_not_rare1_of_u_const`, `CompressibleEuler.seg_not_rare3_of_u_const`
- `CompressibleEuler.massAntiderivVal`, `CompressibleEuler.momAntiderivVal`, `CompressibleEuler.IsMassMomJump`, `CompressibleEuler.isMassMomJump_iff_antideriv`, `CompressibleEuler.isMassMomJump_of_isJumpRH`, `CompressibleEuler.isMassMomJump_zero_of_flux_eq`
- `CompressibleEuler.PiecewiseSimilarity`, `CompressibleEuler.PiecewiseSimilarity.stateAt`, `CompressibleEuler.PiecewiseSimilarity.isPrimAdmissible_stateAt`, `CompressibleEuler.PiecewiseSimilarity.integral_rho_eq`, `CompressibleEuler.PiecewiseSimilarity.integral_mom_eq`, `CompressibleEuler.PiecewiseSimilarity.controlVolume_integral_eq_zero`, `CompressibleEuler.PiecewiseSimilarity.seg_eval_u_eq_of_le`, `CompressibleEuler.PiecewiseSimilarity.seg_eval_u_eq_of_ge`, `CompressibleEuler.PiecewiseSimilarity.exists_const_u_eq_of_le`, `CompressibleEuler.PiecewiseSimilarity.exists_const_u_eq_of_ge`, `CompressibleEuler.PiecewiseSimilarity.controlVolume_false_of_seg_le_and_const_lt`, `CompressibleEuler.PiecewiseSimilarity.controlVolume_false_of_seg_ge_and_const_gt`
- `CompressibleEuler.diatomicBalancedProfile`, `CompressibleEuler.diatomicBalancedProfile_controlVolume_eq_zero`, `CompressibleEuler.not_isMassMomJump_witness`, `CompressibleEuler.validOn_rare1_witness`

**Sources**: [Bressan 2000](https://doi.org/10.1093/oso/9780198507000.001.0001), *Hyperbolic Systems of Conservation Laws*; [Glimm 1965](https://doi.org/10.1002/cpa.3160180408), *Solutions in the large for nonlinear hyperbolic systems of equations*; [Chisnell 1957](https://doi.org/10.1017/s0022112057000130), *The motion of a shock wave in a channel, with applications to cylindrical and spherical shock waves*


### Shock–Rayleigh Heating Coupling, Stationary Merger, and Choking-Root Conjecture

`PaperLib.Analysis.CompressibleEuler.ShockHeatingCoupling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CompressibleEuler/ShockHeatingCoupling.lean) · 12 public theorems · 5 definitions · 329 lines

Flags: 4 formalization caveats · states conjecture(s)

Theory of coupling a one-dimensional polytropic Lax $1$-shock to a downstream steady Rayleigh heating jump:

1. **Stationary normal-shock and Rayleigh-heating merger ($M_1 = M_{**}$)**: `isOneShock_zero_of_mach_eq_supersonicChokingMach` and `stationaryNormalShock_heating_merger` proving that at $M_\gamma(W_1) = M_{**}(\gamma, k)$ ($k(\gamma^2 - 1) < 1$), a stationary normal shock $s = 0$ followed by subsonic Rayleigh heating produces the exact same sonic downstream state as direct supersonic Rayleigh heating.
2. **Shock–Rayleigh coupling and choking demarcation residuals ($X$ and $Y$)**: `couplingBeta`, `couplingTau`, `shockHeatingResidual`, and `chokingResidual`, together with acoustic-limit and zero-heating evaluations (`shockHeatingResidual_self`, `chokingResidual_zero_heating`).
3. **Canonical choking-root bound conjecture (`ChokingRootBoundConjecture`)**: open analytic conjecture (Changsheng Yu, Chengliang Feng, Zhiqiang Zeng, and Tiegang Liu, *Commun. Nonlinear Sci. Numer. Simul.* **111** (2022), 106519, Conjecture 4.1) asserting that for $\gamma > 1$, $k > 0$, and $k(\gamma^2 - 1) < 1$, every root $M \ge M_*(\gamma, k)$ of $Y(\gamma, k, M) = 0$ satisfies $M \le M_{**}(\gamma, k)$.

**Main declarations**

- `CompressibleEuler.isOneShock_zero_of_mach_eq_supersonicChokingMach`, `CompressibleEuler.stationaryNormalShock_heating_merger`
- `CompressibleEuler.couplingBeta`, `CompressibleEuler.couplingBeta_pos`, `CompressibleEuler.couplingTau`, `CompressibleEuler.couplingTau_pos`
- `CompressibleEuler.shockHeatingResidual`, `CompressibleEuler.shockHeatingResidual_self`, `CompressibleEuler.chokingResidual`, `CompressibleEuler.chokingResidual_zero_heating`
- `CompressibleEuler.ChokingRootBoundConjecture`, `CompressibleEuler.chokingRootBoundConjecture_def`, `CompressibleEuler.chokingRootBoundConjecture_iff`

**Sources**: [Courant & Friedrichs 1976](https://doi.org/10.1007/978-1-4684-9364-1), *Supersonic Flow and Shock Waves*; [Clarke, Kassoy & Riley 1984](https://doi.org/10.1098/rspa.1984.0061), *Shocks generated in a confined gas due to rapid heat addition at the boundary. II. Strong shock waves*; [Clarke, Kassoy & Riley 1984](https://doi.org/10.1098/rspa.1984.0060), *Shocks generated in a confined gas due to rapid heat addition at the boundary. I. Weak shock waves*; [Chue, Clarke & Lee 1993](https://doi.org/10.1098/rspa.1993.0082), *Chapman-Jouguet deflagrations*


### Relative-Mach Rankine–Hugoniot Inversion and Lax 1-Shock Ratios

`PaperLib.Analysis.CompressibleEuler.ShockMach` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CompressibleEuler/ShockMach.lean) · 77 public theorems · 8 definitions · 1,277 lines

Flags: 9 formalization caveats

Theory of the relative-Mach parametrization ($x = M_1 - M_2$ where $M_1$ is the pre-shock Mach number and $M_2 = s / a_1$ is the normalized shock speed) of 1D polytropic Rankine–Hugoniot jump relations, derivative positivity and strict monotonicity of $f_5$, sharp Lax shock solvability and inversion $f_6$, quartic reduction, ratio monotonicity, and direct/reverse bridges to `CompressibleEuler.IsOneShock`:

1. **Relative-Mach ratios and post-shock Mach map**: `shockDensityRatio` ($f_1$), `shockPressureRatio` ($f_2$), `shockRelVelRatio` ($f_3$), `shockVelRatio` ($f_4$), `shockPostMachRadicand` ($R$), `shockPostMach` ($f_5$), and `shockPostMachDeriv`.
2. **Derivative positivity, monotonicity, and limits**: `shockPostMachRadicand_pos`, `hasDerivAt_shockPostMach`, `shockPostMachDeriv_pos`, `strictMonoOn_shockPostMach`, `tendsto_shockPostMach_sub_one`, and `tendsto_shockPostMach_sub_atTop`.
3. **Sharp Lax shock solvability, inverse `shockMachInv`, and quartic reduction**: `existsUnique_shockPostMach_eq_iff`, `shockMachInv` ($f_6$, with `_spec`, `_eq`, `strictMonoOn_shockMachInv_right`, `continuousOn_shockMachInv_left`, and sign comparisons at $0$), `shockPostMach_eq_iff_quartic`, and `shockMachInv_quartic_eq`.
4. **Ratio bounds and `IsOneShock` bridges**: bounds and monotonicity of $f_1$--$f_4$, `isOneShock_mach_ratios`, `isOneShock_reverse_mach`, `isOneShock_shockMachInv_eq`, diatomic gas ($\gamma = 7 / 5$) witnesses, and the two-root quartic counterexample at $\gamma = 11 / 4$.

**Main declarations**

- `CompressibleEuler.shockDensityRatio`, `CompressibleEuler.shockPressureRatio`, `CompressibleEuler.shockRelVelRatio`, `CompressibleEuler.shockVelRatio`, `CompressibleEuler.shockPostMachRadicand`, `CompressibleEuler.shockPostMach`, `CompressibleEuler.shockPostMachDeriv`
- `CompressibleEuler.shockPostMachRadicand_eq_mul`, `CompressibleEuler.shockPostMachRadicand_pos`, `CompressibleEuler.hasDerivAt_shockPostMach`, `CompressibleEuler.shockPostMachDeriv_pos`, `CompressibleEuler.strictMonoOn_shockPostMach`, `CompressibleEuler.tendsto_shockPostMach_sub_one`, `CompressibleEuler.tendsto_shockPostMach_sub_atTop`
- `CompressibleEuler.existsUnique_shockPostMach_eq_iff`, `CompressibleEuler.shockMachInv`, `CompressibleEuler.shockMachInv_spec`, `CompressibleEuler.shockMachInv_eq`, `CompressibleEuler.shockMachInv_le_sub_one`, `CompressibleEuler.shockMachInv_eq_sub_one_of_eq`, `CompressibleEuler.strictMonoOn_shockMachInv_right`, `CompressibleEuler.continuousOn_shockMachInv_left`, `CompressibleEuler.shockMachInv_pos_of_gt`, `CompressibleEuler.shockMachInv_le_zero_iff`, `CompressibleEuler.shockPostMach_eq_iff_quartic`, `CompressibleEuler.shockMachInv_quartic_eq`
- `CompressibleEuler.one_le_shockDensityRatio`, `CompressibleEuler.one_le_shockPressureRatio`, `CompressibleEuler.shockRelVelRatio_pos`, `CompressibleEuler.shockRelVelRatio_le_one`, `CompressibleEuler.shockVelRatio_pos`, `CompressibleEuler.shockVelRatio_le_one`, `CompressibleEuler.strictAntiOn_shockPressureRatio_M₂`, `CompressibleEuler.strictMonoOn_shockVelRatio_M₂`, `CompressibleEuler.continuousOn_shockPressureRatio`, `CompressibleEuler.continuousOn_shockVelRatio`
- `CompressibleEuler.isOneShock_mach_ratios`, `CompressibleEuler.isOneShock_reverse_mach`, `CompressibleEuler.isOneShock_shockMachInv_eq`, `CompressibleEuler.diatomic_shock_mach_witness`, `CompressibleEuler.not_exists_shockPostMach_eq_witness`, `CompressibleEuler.not_exists_shockPostMach_eq_lower_witness`, `CompressibleEuler.exists_two_quartic_roots_witness`

**Sources**: [Courant & Friedrichs 1976](https://doi.org/10.1007/978-1-4684-9364-1), *Supersonic Flow and Shock Waves*; [Lax 1957](https://doi.org/10.1002/cpa.3160100406), *Hyperbolic systems of conservation laws II*; [Clarke, Kassoy & Riley 1984](https://doi.org/10.1098/rspa.1984.0061), *Shocks generated in a confined gas due to rapid heat addition at the boundary. II. Strong shock waves*


### Planar Equilibrium Linearization and Self-Similar Compressible Euler Shocks

`PaperLib.Analysis.CompressibleEuler.Shocks` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CompressibleEuler/Shocks.lean) · 43 public theorems · 11 definitions · 461 lines

Flags: 1 formalization caveat

This module develops two algebraic and analytic pillars for radial self-similar compressible Euler flows:

1. **Planar rational ODE equilibrium linearization invariants**: the Wronskian $W$, discriminant $R^2$, primary and secondary node slopes $L_1, L_2$, and characteristic exponents $E_1, E_2$ associated to the first-order autonomous system $\frac{dC}{dV} = \frac{F(V, C)}{G(V, C)}$ near an equilibrium with Jacobian entries $(F_C, F_V, G_C, G_V)$.
2. **Self-similar Rankine–Hugoniot jump relations and Lax shock admissibility**: the post-shock velocity map $V_+^{\mathrm{RH}}(\gamma, V_-, C_-)$, squared post-shock sound speed $(C_+^{\mathrm{RH}})^2(\gamma, V_-, C_-, V_+)$, the three-equation Rankine–Hugoniot jump predicate `IsRankineHugoniotJump`, the Lax 1-shock and 3-shock admissibility predicates `IsLaxOneShock` and `IsLaxThreeShock`, quiescent Guderley shock evaluation, and sonic critical line fixed-point identities.

**Main declarations**

- `odeWronskian`, `odeDiscriminantSq`, `odePrimarySlope`, `odeSecondarySlope`, `odePrimaryExp`, `odeSecondaryExp`: equilibrium linearization invariants $W, R^2, L_1, L_2, E_1, E_2$ (each with an untagged `*_def` equation lemma).
- `odeDiscriminantSq_eq_add_sq_sub_four_mul_odeWronskian`, `abs_odePrimaryExp_lt_abs_odeSecondaryExp`, `odePrimarySlope_lt_odeSecondarySlope`, `odeSlope_quadratic_root_primary`, `odeSlope_quadratic_root_secondary`, `odePrimaryCharRatio`, `odeSecondaryCharRatio`: algebraic, order, and characteristic-root identities for planar equilibrium linearization.
- `rhPostV`, `rhPostCSq`, `IsRankineHugoniotJump`, `IsLaxOneShock`, `IsLaxThreeShock`: self-similar Rankine–Hugoniot post-shock maps and Lax 1-shock and 3-shock predicates, with `*_def`, `@[simp, grind =] *_iff`, and positive and negative witnesses on $\mathbb{R}$.
- `one_add_rhPostV_eq`, `one_add_rhPostV_pos`, `sub_rhPostV_eq`, `rhPostCSq_sub_sq_one_add_rhPostV`: shifted post-shock velocity and sonic-polynomial jump identities.
- `rhPostV_zero_zero`, `rhPostCSq_zero_zero`, `rhPostCSq_zero_zero_eq_one_add_mul_two_add`, `isRankineHugoniotJump_quiescent`, `isLaxOneShock_quiescent`: quiescent pre-shock state $(V_-, C_-) = (0, 0)$ post-shock evaluation and Lax 1-shock admissibility.
- `rhPostV_on_upperCritLine`, `rhPostV_on_lowerCritLine`, `rhPostCSq_on_upperCritLine`, `rhPostCSq_on_lowerCritLine`: fixed-point identities along the sonic critical lines $C_- = \pm(1 + V_-)$.

**Sources**: [Smoller 1994](https://doi.org/10.1007/978-1-4612-0873-0), *Shock Waves and Reaction—Diffusion Equations*; [Lazarus 1981](https://doi.org/10.1137/0718022), *Self-Similar Solutions for Converging Shocks and Collapsing Cavities*; [Lai & Sheng 2015](https://doi.org/10.1016/j.matpur.2015.02.005), *Centered wave bubbles with sonic boundary of pseudosteady Guderley Mach reflection configurations in gas dynamics*


