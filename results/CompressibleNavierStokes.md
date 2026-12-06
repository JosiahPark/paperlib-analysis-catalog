# Compressible Navier Stokes

Area `PaperLib.Analysis.CompressibleNavierStokes` of DeepMind's PaperLib: 21 modules, 449 public theorems, 77 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BregmanEntropy` | 64 | Polytropic Thermodynamics and Bregman Relative Mechanical Entropy |
| `BreschDesjardins` | 30 | Lagrangian Compressible Navier–Stokes and Bresch–Desjardins Structure |
| `EnergyBounds` | 4 | Pointwise Energy/Entropy Inequalities and Slab Velocity Time-Derivative Bounds |
| `EntropyBounds` | 3 | Unified Flux-Dissipation Closure and Uniform Basic Energy Bound |
| `EulerianPotential` | 42 | Eulerian Barotropic Relative Potential and $L^2$ Pressure-Deviation Equivalences |
| `EulerianTools` | 17 | Eulerian Coordinate Tools and Slab Energy Helpers |
| `GeneralBarotropic` | 33 | General Barotropic Potentials, Effective Flux Antiderivatives, and Quotient Bounds |
| `HalfLineSpace` | 25 | Affine Half-Line Function Spaces and Whole-Line Calculus |
| `HolderShift` | 24 | Embeddings, Exponent Lowering, Spatial Shifts, and Difference Quotients |
| `HolderSlab` | 31 | One-Dimensional Parabolic Hölder Slab Calculus |
| `LocalCauchy` | 49 | Local Parabolic Contraction and One-Step Spatial Differentiation |
| `SlabPropagation` | 2 | Slab Admissibility Propagation for 1D Compressible Navier–Stokes |
| `SlabTools` | 30 | Analytical Tools for Smooth Slabs: Cutoffs, 1D Sobolev, Fubini, Grönwall, and Power Derivatives |
| `SmoothSlab` | 6 | Joint `C^∞` Slab Regularity and Smooth Slab Gluing |
| `SpatialStep` | 2 | One-Step Coupled Parabolic Spatial Differentiation and All-Order Spatial Bootstrap |
| `UniformEntropy` | 3 | Uniform Bresch–Desjardins Entropy and Energy Closure |
| `VelocityBounds` | 2 | Uniform Velocity and First-Derivative Bounds |
| `ViscousShock/Basic` | 35 | Rankine–Hugoniot Curves and Viscous Shock Phase Integral |
| `ViscousShock/Profile` | 21 | Smooth Viscous Shock Profiles and Rankine–Hugoniot ODEs |
| `ViscousShock/Wave` | 21 | Exponential Tail Decay, Sobolev Regularity, and Spacetime Viscous Shock Waves |
| `VolumeBounds` | 5 | Uniform Non-Cavitation and Volume Upper Bound |

### Polytropic Thermodynamics and Bregman Relative Mechanical Entropy

`PaperLib.Analysis.CompressibleNavierStokes.BregmanEntropy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CompressibleNavierStokes/BregmanEntropy.lean) · 64 public theorems · 9 definitions · 792 lines

Flags: 5 formalization caveats

This module develops the real-power calculus on spacetime half-planes, polytropic barotropic constitutive laws, strict convexity and Rankine–Hugoniot secant-slope inequalities for polytropic pressure, and the Bregman relative potential, relative pressure, relative mechanical entropy, and relative entropy flux for one-dimensional compressible Navier–Stokes equations in Lagrangian mass coordinates.

**Main declarations**

- `CompressibleNavierStokes.upperHalfPlane`, `CompressibleNavierStokes.closedUpperHalfPlane`, `CompressibleNavierStokes.uniqueDiffOn_closedUpperHalfPlane`, `CompressibleNavierStokes.contDiff_snd_slice_upperHalfPlane`, `CompressibleNavierStokes.contDiff_snd_slice_closedUpperHalfPlane`
- `CompressibleNavierStokes.contDiffOn_rpow_of_pos`, `CompressibleNavierStokes.rpow_le_max_of_mem_Icc`
- `CompressibleNavierStokes.polytropicPressure`, `CompressibleNavierStokes.strictConvexOn_polytropicPressure`, `CompressibleNavierStokes.abs_polytropicPressure_sub_le_of_ge`, `CompressibleNavierStokes.polytropicPressure_secant_defect_neg`
- `CompressibleNavierStokes.polytropicViscosity`, `CompressibleNavierStokes.polytropicInternalEnergy`, `CompressibleNavierStokes.strictConvexOn_polytropicInternalEnergy`
- `CompressibleNavierStokes.relativePotential`, `CompressibleNavierStokes.relativePressure`, `CompressibleNavierStokes.relativeMechanicalEntropy`, `CompressibleNavierStokes.relativeEntropyFlux`
- `CompressibleNavierStokes.relativePotential_nonneg`, `CompressibleNavierStokes.relativePotential_eq_zero_iff`, `CompressibleNavierStokes.relativePotential_le_quadratic_of_ge`, `CompressibleNavierStokes.quadratic_le_relativePotential_of_mem_Icc`

**Sources**: [Novotný & Straškraba 2004](https://doi.org/10.1093/oso/9780198530848.001.0001), *Introduction to the Mathematical Theory of Compressible Flow*; [Kang & Vasseur 2020](https://doi.org/10.4171/jems/1018), *Contraction property for large perturbations of shocks of the barotropic Navier–Stokes system*; [Mellet & Vasseur 2007](https://doi.org/10.1080/03605300600857079), *On the Barotropic Compressible Navier–Stokes Equations*


### Lagrangian Compressible Navier–Stokes and Bresch–Desjardins Structure

`PaperLib.Analysis.CompressibleNavierStokes.BreschDesjardins` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CompressibleNavierStokes/BreschDesjardins.lean) · 30 public theorems · 9 definitions · 934 lines

Flags: 2 formalization caveats

This module formalizes the one-dimensional barotropic compressible Navier–Stokes system in Lagrangian mass coordinates, the Bresch–Desjardins effective-velocity transformation, and the Bresch–Desjardins Navier–Stokes system on the open forward spacetime half-plane $\mathbb{R}_+^2 = \{(t, x) \in \mathbb{R}^2 \mid t > 0\}$.

**Main declarations**

- `CompressibleNavierStokes.SatisfiesLagrangianNavierStokes`, `CompressibleNavierStokes.satisfiesLagrangianNavierStokes_const`, `CompressibleNavierStokes.not_satisfiesLagrangianNavierStokes_accel`, `CompressibleNavierStokes.satisfiesLagrangianNavierStokes_comp_mul`, `CompressibleNavierStokes.satisfiesLagrangianNavierStokes_rescale_iff`
- `CompressibleNavierStokes.bdEffectiveVelocity`, `CompressibleNavierStokes.bdEffectiveVelocity_eq_sub_rpow_deriv`, `CompressibleNavierStokes.bdEffectiveVelocity_eq_sub_polytropicViscosity_div`
- `CompressibleNavierStokes.SatisfiesBDNavierStokes`, `CompressibleNavierStokes.satisfiesBDNavierStokes_const`, `CompressibleNavierStokes.not_satisfiesBDNavierStokes_accel`, `CompressibleNavierStokes.satisfiesBDNavierStokes_comp_mul`, `CompressibleNavierStokes.satisfiesBDNavierStokes_rescale_iff`, `CompressibleNavierStokes.satisfiesLagrangianNavierStokes_iff_satisfiesBDNavierStokes`, `CompressibleNavierStokes.relativeMechanicalEntropy_balance_of_satisfiesBDNavierStokes`
- `CompressibleNavierStokes.IsAdmissibleLagrangianNSInitialData`, `CompressibleNavierStokes.IsGlobalSmoothLagrangianNSSolution`, `CompressibleNavierStokes.not_isGlobalSmoothLagrangianNSSolution_accel`, `CompressibleNavierStokes.HasGlobalSmoothLagrangianNSSolutionAt`, `CompressibleNavierStokes.LagrangianNSGlobalRegularityAt`, `CompressibleNavierStokes.LagrangianNSGlobalRegularityAt.volumeOf`, `CompressibleNavierStokes.LagrangianNSGlobalRegularityAt.velocityOf`, `CompressibleNavierStokes.LagrangianNSGlobalRegularityAt.isGlobalSmooth_volumeOf_velocityOf`

**Sources**: [Novotný & Straškraba 2004](https://doi.org/10.1093/oso/9780198530848.001.0001), *Introduction to the Mathematical Theory of Compressible Flow*; [Bresch, Desjardins & Zatorska 2015](https://doi.org/10.1016/j.matpur.2015.05.004), *Two-velocity hydrodynamics in fluid mechanics: Part II Existence of global κ-entropy solutions to the compressible Navier–Stokes systems with degenerate viscosities*; [Haspot 2018](https://doi.org/10.1002/mana.201700050), *Existence of global strong solution for the compressible Navier–Stokes equations with degenerate viscosity coefficients in 1D*; [Constantin, Drivas, Nguyen & Pasqualotto 2020](https://doi.org/10.1016/j.anihpc.2019.04.001), *Compressible fluids and active potentials*


### Pointwise Energy/Entropy Inequalities and Slab Velocity Time-Derivative Bounds

`PaperLib.Analysis.CompressibleNavierStokes.EnergyBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CompressibleNavierStokes/EnergyBounds.lean) · 4 public theorems · 0 definitions · 1,026 lines

This module proves the pointwise basic relative energy and Bresch–Desjardins (BD) entropy dissipation inequalities with Eulerian end-state profiles, together with slab `L^2` bounds for `∂_t u` and `∂_t ∂_x u` and the closed-support boundary lemma for `transitionProfile`.

**Public declarations** (extracted from source; the module docstring lists none)

`basic_energy_pointwise`, `bd_entropy_pointwise`, `slab_ut_and_utx_l2`, `deriv_transitionProfile_eq_zero_of_one_le_abs`

**Sources**: [Galdi 2011](https://doi.org/10.1007/978-0-387-09620-9), *An Introduction to the Mathematical Theory of the Navier-Stokes Equations*; [Kang & Vasseur 2020](https://doi.org/10.4171/jems/1018), *Contraction property for large perturbations of shocks of the barotropic Navier–Stokes system*; [Mellet & Vasseur 2007](https://doi.org/10.1080/03605300600857079), *On the Barotropic Compressible Navier–Stokes Equations*


### Unified Flux-Dissipation Closure and Uniform Basic Energy Bound

`PaperLib.Analysis.CompressibleNavierStokes.EntropyBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CompressibleNavierStokes/EntropyBounds.lean) · 3 public theorems · 0 definitions · 1,009 lines

This module proves the unified flux-dissipation Grönwall closure (`slab_energy_gronwall_of_flux`) and deduces a time-horizon-uniform basic relative energy and viscous dissipation bound (`slab_basic_energy_bound`) for smooth admissible solutions `(v, u)` of the 1D Lagrangian compressible Navier–Stokes equations on `[0, T₁] × ℝ` (`0 < T₁ ≤ T`), with constants independent of `T₁`, `v`, and `u`.

**Public declarations** (extracted from source; the module docstring lists none)

`slab_energy_gronwall_of_flux`, `memLp_two_of_support_Icc`, `slab_basic_energy_bound`

**Sources**: [Novotný & Straškraba 2004](https://doi.org/10.1093/oso/9780198530848.001.0001), *Introduction to the Mathematical Theory of Compressible Flow*; [Bresch, Desjardins & Zatorska 2015](https://doi.org/10.1016/j.matpur.2015.05.004), *Two-velocity hydrodynamics in fluid mechanics: Part II Existence of global κ-entropy solutions to the compressible Navier–Stokes systems with degenerate viscosities*; [Haspot 2018](https://doi.org/10.1002/mana.201700050), *Existence of global strong solution for the compressible Navier–Stokes equations with degenerate viscosity coefficients in 1D*


### Eulerian Barotropic Relative Potential and $L^2$ Pressure-Deviation Equivalences

`PaperLib.Analysis.CompressibleNavierStokes.EulerianPotential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CompressibleNavierStokes/EulerianPotential.lean) · 42 public theorems · 4 definitions · 849 lines

Flags: 3 formalization caveats

Vacuum-inclusive Eulerian polytropic pressure $P(\rho) = a\rho^\gamma$ ($a > 0$, $\gamma > 1$, $\rho \ge 0$), relative potential $G(\rho)$ anchored at $\bar{\rho} > 0$, continuous positive quotient extensions $H(\rho)$ and $K(\rho)$ on $[0, M]$, and uniform finite-measure $L^2$ equivalences under conserved mean density $\bar{\rho} = \mu(\Omega)^{-1}\int_\Omega \rho\,d\mu$.

**Main declarations**

- Definitions & `@[simp, grind =]` API: `eulerianPressure`, `eulerianPotential`, `eulerianPotentialQuotH`, `eulerianPotentialQuotK` (in `CompressibleNavierStokes`)
- Pointwise calculus & vacuum bounds: `eulerianPressure_zero`, `eulerianPressure_nonneg`, `hasDerivAt_eulerianPressure`, `continuous_eulerianPressure`, `eulerianPotential_self`, `eulerianPotential_zero`, `eulerianPotential_eq_integral`, `hasDerivAt_eulerianPotential`, `mul_deriv_eulerianPotential_eq`, `eulerianPressure_sub_linear_eq`, `strictConvexOn_eulerianPressure`, `eulerianPotential_pos_of_ne`, `eulerianPotential_nonneg`, `eulerianPotential_eq_zero_iff`, `abs_eulerianPressure_sub_le_of_mem_Icc`, `continuous_eulerianPotential`, `continuousOn_eulerianPotential`
- Quotients & $L^2$/$L^r$ bounds: `eulerianPotentialQuotH_pos`, `continuous_eulerianPotentialQuotH`, `continuousOn_eulerianPotentialQuotH`, `exists_eulerianPotential_sq_bounds`, `eulerianPotentialQuotK_pos`, `continuousOn_eulerianPotentialQuotK`, `exists_eulerianPressure_mul_sub_bounds`, `integral_sub_const_sq_eq_add_mean`, `integral_sub_mean_sq_le_sub_const_sq`, `exists_eulerianPotential_l2_equivalences`, `mean_eulerianPressure_sub_eq`, `abs_mean_eulerianPressure_sub_le`, `integral_abs_sub_rpow_le_sq`, `integral_abs_eulerianPressure_sub_mean_rpow_le_sq`
- Witnesses: `eulerianPotential_quadratic`, `eulerianPotential_vacuum_witness`, `not_eulerianPotential_l2_lower_bound_without_mean`

**Sources**: [Novotný & Straškraba 2004](https://doi.org/10.1093/oso/9780198530848.001.0001), *Introduction to the Mathematical Theory of Compressible Flow*; [Hoff 1995](https://doi.org/10.1006/jdeq.1995.1111), *Global Solutions of the Navier-Stokes Equations for Multidimensional Compressible Flow with Discontinuous Initial Data*; [Mellet & Vasseur 2007](https://doi.org/10.1080/03605300600857079), *On the Barotropic Compressible Navier–Stokes Equations*


### Eulerian Coordinate Tools and Slab Energy Helpers

`PaperLib.Analysis.CompressibleNavierStokes.EulerianTools` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CompressibleNavierStokes/EulerianTools.lean) · 17 public theorems · 3 definitions · 1,099 lines

Flags: 1 formalization caveat

This module provides Eulerian coordinate pullback utilities, exact change-of-variables identities along the Lagrangian flow, the slab Bresch–Desjardins effective velocity PDE, and reusable `L^2` and time-continuity helpers used by `EnergyBounds`, `VolumeBounds`, and `HigherBounds`.

**Public declarations** (extracted from source; the module docstring lists none)

`hasDerivWithinAt_intervalIntegral_of_continuousOn`, `intervalIntegral_swap_of_continuousOn`, `hasDerivAt_relativePotential_right`, `rpow_one_sub_le_relativePotential_add_mul`, `rpow_le_rpow_one_sub_add_self`, `eulerianCoord`, `eulerianCoord_apply`, `eulerianRefVol`, `eulerianRefVol_apply`, `eulerianRefVel`, `eulerianRefVel_apply`, `eulerianCoord_eq_initial_add_time_integral`, `hasDerivAt_eulerianCoord_space`, `hasDerivWithinAt_eulerianCoord_time`, `continuousOn_eulerianCoord`, `eulerianCoord_ge_two_and_le_neg_two`, `integral_comp_eulerianCoord_mul_volume`, `hasDerivWithinAt_bdEffectiveVelocity_slab`, `continuousOn_integral_rpow_mul_sq`, `slab_eulerian_ref_memLp`

**Sources**: [Galdi 2011](https://doi.org/10.1007/978-0-387-09620-9), *An Introduction to the Mathematical Theory of the Navier-Stokes Equations*; [Mellet & Vasseur 2008](https://doi.org/10.1137/060658199), *Existence and Uniqueness of Global Strong Solutions for One-Dimensional Compressible Navier–Stokes Equations*; [Haspot 2018](https://doi.org/10.1002/mana.201700050), *Existence of global strong solution for the compressible Navier–Stokes equations with degenerate viscosity coefficients in 1D*


### General Barotropic Potentials, Effective Flux Antiderivatives, and Quotient Bounds

`PaperLib.Analysis.CompressibleNavierStokes.GeneralBarotropic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CompressibleNavierStokes/GeneralBarotropic.lean) · 33 public theorems · 3 definitions · 829 lines

Flags: 4 formalization caveats

General barotropic thermodynamic laws for $P, \mu, \lambda : \mathbb{R} \to \mathbb{R}$ anchored at $\tilde{\rho} > 0$: generalized Hoff potential $H_l(\rho)$ ($l \ge 1$), effective flux antiderivative $f(\rho)$, positivity and two-sided comparison bounds on $[a_*, a^*] \subset (0, \infty)$, Cauchy mean-value quotient bounds relative to $f$, and Young absorption for the $H_l$ transport integrand.

**Main declarations**

- `genHoffPotential`, `genHoffPotential_def`, `genHoffPotential_apply`, `genHoffPotential_self`, `continuousOn_genHoffPotential`, `hasDerivAt_genHoffPotential`, `mul_deriv_genHoffPotential_sub`
- `effectiveFluxAntideriv`, `effectiveFluxAntideriv_def`, `effectiveFluxAntideriv_apply`, `effectiveFluxAntideriv_self`, `continuousOn_effectiveFluxAntideriv`, `hasDerivAt_effectiveFluxAntideriv`, `strictMonoOn_effectiveFluxAntideriv`
- `genHoffPotential_nonneg`, `genHoffPotential_pos_of_ne`, `exists_genHoffPotential_rpow_bounds`, `genHoffPotential_ge_rpow`, `genHoffPotential_one_ge_sq`, `genHoffPotential_le_rpow`, `rpow_four_le_genHoffPotential_one`, `genHoffPotential_three_le_one`, `exists_pressure_sub_bounds`, `exists_effectiveFluxAntideriv_sub_bounds`, `exists_pressure_and_effectiveFluxAntideriv_bounds`
- `exists_pressure_div_effectiveFluxAntideriv_bounds`, `exists_div_effectiveFluxAntideriv_bound`, `exists_viscosity_div_effectiveFluxAntideriv_bound`, `exists_bulkViscosity_div_effectiveFluxAntideriv_bound`, `exists_cauchy_quotient_bounds`
- `neg_mul_rpow_add_le_young`, `genHoffPotential_id_one_eq`, `effectiveFluxAntideriv_const_one_zero_eq`, `genHoffPotential_id_one_pos_of_ne`, `not_pressure_div_effectiveFluxAntideriv_pos_lower_bound`

**Sources**: [Novotný & Straškraba 2004](https://doi.org/10.1093/oso/9780198530848.001.0001), *Introduction to the Mathematical Theory of Compressible Flow*; [Hoff 1995](https://doi.org/10.1006/jdeq.1995.1111), *Global Solutions of the Navier-Stokes Equations for Multidimensional Compressible Flow with Discontinuous Initial Data*; [Kang & Vasseur 2020](https://doi.org/10.1007/s00222-020-01004-2), *Uniqueness and stability of entropy shocks to the isentropic Euler system in a class of inviscid limits from a large family of Navier–Stokes systems*; [Zhang & Fang 2006](https://doi.org/10.1007/s00205-006-0425-6), *Global Behavior of Compressible Navier-Stokes Equations with a Degenerate Viscosity Coefficient*


### Affine Half-Line Function Spaces and Whole-Line Calculus

`PaperLib.Analysis.CompressibleNavierStokes.HalfLineSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CompressibleNavierStokes/HalfLineSpace.lean) · 25 public theorems · 2 definitions · 551 lines

This module develops the affine half-line $L^p$ end-state matching space `CompressibleNavierStokes.MatchesHalfLineLp` for profiles $f : \mathbb{R} \to \mathbb{R}$ approaching asymptotic states $a_-$ as $x \to -\infty$ in $L^p((-\infty, 0])$ and $a_+$ as $x \to +\infty$ in $L^p([0, \infty))$. In one-dimensional compressible fluid dynamics in Lagrangian mass coordinates, smooth shock waves, rarefaction profiles, and Cauchy-problem trajectories connect distinct far-field equilibria $(v_-, u_-)$ and $(v_+, u_+)$, so differences against constant end states are integrable only on half-lines whereas differences between two matching profiles belong to whole-line $L^p(\mathbb{R})$.

**Main declarations**

- `CompressibleNavierStokes.MatchesHalfLineLp`, `CompressibleNavierStokes.matchesHalfLineLp_def`, `CompressibleNavierStokes.matchesHalfLineLp_iff`, `CompressibleNavierStokes.MatchesHalfLineLp.memLp_left`, `CompressibleNavierStokes.MatchesHalfLineLp.memLp_right`, `CompressibleNavierStokes.matchesHalfLineLp_const`, `CompressibleNavierStokes.MatchesHalfLineLp.eq_of_matchesHalfLineLp`
- `CompressibleNavierStokes.memLp_volume_of_memLp_Iic_Ici`, `CompressibleNavierStokes.memLp_sub_of_matchesHalfLineLp`, `CompressibleNavierStokes.eLpNorm_two_sub_le_of_halfLine_bounds`, `CompressibleNavierStokes.integral_sq_le_of_eLpNorm_two_le`, `CompressibleNavierStokes.matchesHalfLineLp_two_of_exp_decay`
- `CompressibleNavierStokes.expStepProfile`, `CompressibleNavierStokes.expStepProfile_def`, `CompressibleNavierStokes.expStepProfile_apply`, `CompressibleNavierStokes.continuous_expStepProfile`, `CompressibleNavierStokes.matchesHalfLineLp_two_expStepProfile`, `CompressibleNavierStokes.expStepProfile_zero_ne_one_of_ne`, `CompressibleNavierStokes.not_matchesHalfLineLp_const_of_ne`
- `CompressibleNavierStokes.eLpNorm_comp_mul_left_restrict_eq`, `CompressibleNavierStokes.memLp_comp_mul_left_restrict`, `CompressibleNavierStokes.matchesHalfLineLp_comp_mul`, `CompressibleNavierStokes.exists_eLpNorm_two_comp_sub_halfLine_le`
- `CompressibleNavierStokes.hasCompactSupport_iteratedDeriv`, `CompressibleNavierStokes.matchesHalfLineLp_superposition`, `CompressibleNavierStokes.matchesHalfLineLp_of_hasCompactSupport_sub`, `CompressibleNavierStokes.integral_mul_deriv_eq_neg_integral_deriv_mul`

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Kazhikhov & Shelukhin 1977](https://doi.org/10.1016/0021-8928(77)90011-9), *Unique global solution with respect to time of initial-boundary value problems for one-dimensional equations of a viscous gas*; [Matsumura & Nishihara 1985](https://doi.org/10.1007/bf03167036), *On the stability of travelling wave solutions of a one-dimensional model system for compressible viscous gas*


### Embeddings, Exponent Lowering, Spatial Shifts, and Difference Quotients

`PaperLib.Analysis.CompressibleNavierStokes.HolderShift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CompressibleNavierStokes/HolderShift.lean) · 24 public theorems · 8 definitions · 873 lines

Flags: 2 formalization caveats

This module complements `HolderSlab` with the remaining analytic tools needed for the local well-posedness and all-order spatial regularity bootstrap on parabolic Hölder slabs:

1. **Smooth bounded embeddings**: `holderSpaceOfBoundedC1` and `ckHolder2OfBoundedC3` lift bounded `C¹` and `C³` real functions to `HolderSpace α E1 ℝ` and `CkHolderSpace 2 α E1 ℝ`.
2. **Unbounded exponent lowering**: `holderLowerL` and `parabolicLowerL` lower the Hölder exponent `β ≤ α` on unbounded spaces with operator norm at most `3`.
3. **Spatial translations and difference quotients**: `slabSpatialShift`, `holderShiftL`, `parabolicShiftL`, and convergence theorems `tendsto_holderLowerL_shift_sub`, `tendsto_holderLowerL_diffQuot`, and `tendsto_ckHolder2_diffQuot`.

**Public declarations** (extracted from source; the module docstring lists none)

`holderWith_of_zero_and_le`, `holderSpaceOfBoundedC1`, `holderSpaceOfBoundedC1_apply`, `norm_holderSpaceOfBoundedC1_le`, `ckHolder2OfBoundedC3`, `ckHolder2OfBoundedC3_apply`, `norm_ckHolder2OfBoundedC3_le`, `holderLowerL`, `holderLowerL_apply`, `norm_holderLowerL_le`, `parabolicLowerL`, `parabolicLowerL_apply`, `spatialFDerivL_parabolicLowerL`, `spatialSecondFDerivL_parabolicLowerL`, `timeDerivL_parabolicLowerL`, `slabSpatialShift`, `slabSpatialShift_slabMk`, `lipschitzWith_slabSpatialShift`, `holderShiftL`, `holderShiftL_apply`, `norm_holderShiftL_le`, `holderShiftL_timeIntL`, `parabolicShiftL`, `parabolicShiftL_apply`, `dx1L_parabolicShiftL`, `dx2L_parabolicShiftL`, `timeDerivL_parabolicShiftL`, `norm_holderLowerL_le_interpolate`, `tendsto_holderLowerL_shift_sub`, `tendsto_holderLowerL_diffQuot`, `tendsto_ckHolder2_diffQuot`

**Sources**: [Krylov 1996](https://doi.org/10.1090/gsm/012), *Lectures on Elliptic and Parabolic Equations in Hölder Spaces*; [Constantin, Drivas, Nguyen & Pasqualotto 2020](https://doi.org/10.1016/j.anihpc.2019.04.001), *Compressible fluids and active potentials*; [Mellet & Vasseur 2008](https://doi.org/10.1137/060658199), *Existence and Uniqueness of Global Strong Solutions for One-Dimensional Compressible Navier–Stokes Equations*


### One-Dimensional Parabolic Hölder Slab Calculus

`PaperLib.Analysis.CompressibleNavierStokes.HolderSlab` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CompressibleNavierStokes/HolderSlab.lean) · 31 public theorems · 9 definitions · 903 lines

Flags: 2 formalization caveats

This module provides one-dimensional Euclidean parabolic Hölder utilities on closed space-time slabs `E1 × [t₀, t₁]` (`E1 := EuclideanSpace ℝ (Fin 1)`), supporting local Banach fixed-point existence and all-order spatial regularity for the 1D Lagrangian compressible Navier–Stokes Cauchy problem:

1. **1D Euclidean coordinates and scalar derivative operators**: `E1`, `coord1`, `coord1LI`, `e0`, `dx1L`, `dx2L`, and 1D specializations of `euclideanParabolicOperatorL` and uniform ellipticity.
2. **Temporal integration operator**: `timeIntL` on `HolderSpace α (slab t₀ t₁) ℝ` with explicit small-slab norm bound `((t₁ - t₀) + (t₁ - t₀) ^ (1 - α / 2)) * ‖f‖`, temporal FTC, and spatial differentiation under the integral sign.
3. **Real-power composition and Lipschitz stability in `HolderSpace`**: `holderRpow` for strictly positive bounded Hölder functions, with explicit norm and Lipschitz bounds via integral MVT.

**Public declarations** (extracted from source; the module docstring lists none)

`E1`, `coord1`, `e0`, `coord1_e0`, `norm_e0`, `coord1_symm_apply`, `norm_eq_abs_coord1`, `coord1LI`, `coord1LI_apply`, `coord1LI_symm_apply`, `eq_coord1_smul_e0`, `dist_coord1`, `isometry_coord1`, `isometry_coord1_symm`, `lipschitzWith_coord1`, `lipschitzWith_coord1_symm`, `hasDerivAt_coord1_symm`, `dx1L`, `dx2L`, `dx1L_apply`, `dx2L_apply`, `norm_dx1L_le`, `norm_dx2L_le`, `hasDerivAt_spatialSlice_coord1`, `hasDerivAt_dx1L_coord1`, `euclideanParabolicOperatorL_oneD_apply`, `uniformlyElliptic_oneD`, `timeIntFun`, `timeIntFun_slabMk`, `timeIntL`, `timeIntL_apply`, `timeIntL_slabMk`, `timeIntL_initial`, `norm_timeIntL_le`, `hasDerivWithinAt_timeIntL`, `hasDerivAt_timeIntL_of_hasDerivAt`, `holderRpow`, `holderRpow_apply`, `norm_holderRpow_le`, `norm_holderRpow_sub_le` …

**Sources**: [Ladyzhenskaya, Solonnikov & Ural'tseva 1968](https://doi.org/10.1090/mmono/023), *Linear and Quasi-linear Equations of Parabolic Type*; [Constantin, Drivas, Nguyen & Pasqualotto 2020](https://doi.org/10.1016/j.anihpc.2019.04.001), *Compressible fluids and active potentials*; [Kazhikhov & Shelukhin 1977](https://doi.org/10.1016/0021-8928(77)90011-9), *Unique global solution with respect to time of initial-boundary value problems for one-dimensional equations of a viscous gas*


### Local Parabolic Contraction and One-Step Spatial Differentiation

`PaperLib.Analysis.CompressibleNavierStokes.LocalCauchy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CompressibleNavierStokes/LocalCauchy.lean) · 49 public theorems · 7 definitions · 1,424 lines

This module constructs the local well-posedness and one-step spatial differentiation engine for the one-dimensional barotropic compressible Navier–Stokes system in Lagrangian mass coordinates on parabolic Hölder slabs `ℝ × [t₀, t₁]`:

1. **Time-independent slab lift and spatial regularity predicates**: `slabLiftL`, `HasSpatialDeriv`, and `SmoothUpTo` with algebraic and real-power closure laws.
2. **Uniform frozen-coefficient Banach contraction**: `exists_local_parabolic_solution` constructs a local solution `(u, v, v₁)` on `[t₀, t₁]` for `t₁ - t₀ ≤ δ` with `δ > 0` depending only on `(γ, α, c_low, C_high, M_v, M_u)`, together with uniform linear contraction bounds at exponents `1/2` and `1/4`; `eq_of_local_parabolic_solution` establishes local uniqueness on short slabs.
3. **One-step coupled parabolic spatial differentiation**: `differentiate_coupled_parabolic` differentiates a coupled linear parabolic-integral system `∂_t u - a ∂_x^2 u = R + d₀ v₁`, `v₁ = v₁(t₀) + ∫_{t₀}^t ∂_x^2 u` via Banach contraction at exponent `1/2` and difference-quotient convergence at exponent `1/4`.

**Public declarations** (extracted from source; the module docstring lists none)

`one_half_pos`, `one_half_lt_one`, `one_half_le_one`, `one_quarter_pos`, `one_quarter_lt_one_half`, `one_quarter_le_one_half`, `one_quarter_lt_one`, `one_quarter_le_one`, `one_sub_half_div_two`, `one_sub_quarter_div_two`, `slabSpaceProj`, `slabSpaceProj_slabMk`, `lipschitzWith_slabSpaceProj`, `slabLiftL`, `slabLiftL_apply`, `norm_slabLiftL_le`, `holderLowerL_mul`, `holderLowerL_holderShiftL`, `holderShiftL_mul`, `holderLowerL_dx2L`, `holderLowerL_timeDerivL`, `holderLowerL_timeIntL`, `norm_valueHolderL_le_mul`, `HasSpatialDeriv`, `unique`, `zero`, `const`, `add`, `sub`, `smul`, `mul`, `holderRpow`, `timeIntL`, `valueHolderL`, `dx1L`, `slabLiftL_of_boundedC2`, `of_tendsto_diffQuot`, `of_tendsto_parabolic_diffQuot`, `SmoothUpTo`, `mono` …

**Sources**: [Ladyzhenskaya, Solonnikov & Ural'tseva 1968](https://doi.org/10.1090/mmono/023), *Linear and Quasi-linear Equations of Parabolic Type*; [Kazhikhov & Shelukhin 1977](https://doi.org/10.1016/0021-8928(77)90011-9), *Unique global solution with respect to time of initial-boundary value problems for one-dimensional equations of a viscous gas*; [Mellet & Vasseur 2008](https://doi.org/10.1137/060658199), *Existence and Uniqueness of Global Strong Solutions for One-Dimensional Compressible Navier–Stokes Equations*


### Slab Admissibility Propagation for 1D Compressible Navier–Stokes

`PaperLib.Analysis.CompressibleNavierStokes.SlabPropagation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CompressibleNavierStokes/SlabPropagation.lean) · 2 public theorems · 1 definitions · 1,073 lines

This module proves that any smooth bounded slab solution (`IsSmoothSlabSolution`) of the 1D compressible Navier–Stokes system on $[t_0, t_1] \times \mathbb{R}$ preserves half-line $L^2$ end-state matching (`MatchesHalfLineLp 2`) and all-order spatial $L^2(\mathbb{R})$ regularity throughout $[t_0, t_1]$.

**Public declarations** (extracted from source; the module docstring lists none)

`cutoff_energy_l2_propagation`, `SlabAdmissible`, `propagate_slab_admissibility`

**Sources**: [Krylov 1996](https://doi.org/10.1090/gsm/012), *Lectures on Elliptic and Parabolic Equations in Hölder Spaces*; [Mellet & Vasseur 2008](https://doi.org/10.1137/060658199), *Existence and Uniqueness of Global Strong Solutions for One-Dimensional Compressible Navier–Stokes Equations*; [Vong, Yang & Zhu 2003](https://doi.org/10.1016/s0022-0396(03)00060-3), *Compressible Navier–Stokes equations with degenerate viscosity coefficient and vacuum (II)*


### Analytical Tools for Smooth Slabs: Cutoffs, 1D Sobolev, Fubini, Grönwall, and Power Derivatives

`PaperLib.Analysis.CompressibleNavierStokes.SlabTools` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CompressibleNavierStokes/SlabTools.lean) · 30 public theorems · 2 definitions · 894 lines

Flags: 1 formalization caveat

This module provides reusable analytical lemmas for smooth bounded slab solutions on $[t_0, t_1] \times \mathbb{R}$:

1. **Smooth end-state transition and spatial cutoff functions**: `transitionProfile` connecting asymptotic states $(a_-, a_+)$ on $[-1, 1]$ and `spatialCutoff R` supported on $[-2R, 2R]$ with uniform $O(1/R)$ gradient bounds.
2. **1D Sobolev / Agmon inequality and whole-line Fubini / Grönwall tools**: pointwise $L^\infty$ control $f(x)^2 \le 2 \|f\|_{L^2} \|f'\|_{L^2}$, whole-line time-differentiation via Fubini (`integral_sub_eq_integral_time_deriv`), monotone-convergence passage from cutoffs to $L^2$, and both constant- and variable-coefficient integral Grönwall inequalities with dissipation.
3. **Uniform iterated-derivative bounds for real powers $v^p$**: quantitative $L^\infty$ and linear-in-derivatives bounds on $\partial_x^j(v^p)$ depending only on lower-order bounds.

**Public declarations** (extracted from source; the module docstring lists none)

`two_mul_le_weighted_sq`, `hasCompactSupport_sq`, `transitionProfile`, `contDiff_transitionProfile`, `transitionProfile_of_le_neg_one`, `transitionProfile_of_one_le`, `transitionProfile_mem_Icc`, `abs_transitionProfile_le`, `deriv_transitionProfile_eq_zero_of_lt_neg_one`, `deriv_transitionProfile_eq_zero_of_one_lt`, `deriv_transitionProfile_eq_zero_of_one_lt_abs`, `hasCompactSupport_deriv_transitionProfile`, `exists_abs_deriv_transitionProfile_le`, `matchesHalfLineLp_two_transitionProfile`, `matchesHalfLineLp_two_iff_memLp_sub_transitionProfile`, `spatialCutoff`, `contDiff_spatialCutoff`, `spatialCutoff_nonneg`, `spatialCutoff_le_one`, `spatialCutoff_eq_one_of_abs_le`, `spatialCutoff_eq_zero_of_two_mul_le_abs`, `hasCompactSupport_spatialCutoff`, `exists_abs_deriv_spatialCutoff_le`, `integral_sq_eq_eLpNorm_two_toReal_sq`, `eLpNorm_two_le_of_integral_sq_le`, `memLp_two_of_cutoff_integral_sq_le`, `abs_sq_le_two_mul_sqrt_integral_sq`, `abs_le_sqrt_integral_sq_add_sqrt_deriv`, `integral_sub_eq_integral_time_deriv`, `integral_gronwall_with_dissipation`, `integral_gronwall_var_coeff`, `exists_iteratedDeriv_rpow_bounds`

**Sources**: [Ziemer 1989](https://doi.org/10.1007/978-1-4612-1015-3), *Weakly Differentiable Functions*; [Kazhikhov & Shelukhin 1977](https://doi.org/10.1016/0021-8928(77)90011-9), *Unique global solution with respect to time of initial-boundary value problems for one-dimensional equations of a viscous gas*; [Vong, Yang & Zhu 2003](https://doi.org/10.1016/s0022-0396(03)00060-3), *Compressible Navier–Stokes equations with degenerate viscosity coefficient and vacuum (II)*


### Joint `C^∞` Slab Regularity and Smooth Slab Gluing

`PaperLib.Analysis.CompressibleNavierStokes.SmoothSlab` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CompressibleNavierStokes/SmoothSlab.lean) · 6 public theorems · 4 definitions · 1,075 lines

This module upgrades the all-order spatial regularity sequences constructed in `SpatialStep.lean` to joint spacetime smoothness `ContDiffOn ℝ ∞` on closed slabs `[t₀, t₁] × ℝ`, verifies the physical divergence-form 1D Lagrangian compressible Navier–Stokes equations, and establishes smooth gluing of compatible slab solutions across shared time slices `[a, b] ∪ [b, c] = [a, c]`.

**Main declarations**

- `CompressibleNavierStokes.IsSmoothSlabSolution`: classical smooth bounded positive unit-viscosity solution on a closed slab `[a, b] × ℝ`.
- `CompressibleNavierStokes.exists_smooth_slab_solution`: uniform-time local smooth well-posedness from smooth bounded positive initial data.
- `CompressibleNavierStokes.glue_smooth_slab_solutions`: smooth gluing of two compatible slab solutions on `[a, b]` and `[b, c]`.
- `CompressibleNavierStokes.isSmoothSlabSolution_mono`: restriction of a smooth slab solution to any sub-slab `[c, d] ⊆ [a, b]`.

**Sources**: [Ladyzhenskaya, Solonnikov & Ural'tseva 1968](https://doi.org/10.1090/mmono/023), *Linear and Quasi-linear Equations of Parabolic Type*; [Constantin, Drivas, Nguyen & Pasqualotto 2020](https://doi.org/10.1016/j.anihpc.2019.04.001), *Compressible fluids and active potentials*; [Haspot 2018](https://doi.org/10.1002/mana.201700050), *Existence of global strong solution for the compressible Navier–Stokes equations with degenerate viscosity coefficients in 1D*


### One-Step Coupled Parabolic Spatial Differentiation and All-Order Spatial Bootstrap

`PaperLib.Analysis.CompressibleNavierStokes.SpatialStep` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CompressibleNavierStokes/SpatialStep.lean) · 2 public theorems · 1 definitions · 764 lines

This module implements:

1. `differentiate_coupled_parabolic`: given a coupled linear parabolic-integral system `∂_t u - a ∂_x^2 u = R + d₀ v₁`, `v₁ = v₁_init + ∫ ∂_x^2 u` with contraction bounds at Hölder exponents `1/2` and `1/4`, constructs the next spatial derivative `(w, z)` via Banach contraction at exponent `1/2` and proves `w = ∂_x u`, `z = ∂_x v₁` via difference-quotient convergence at exponent `1/4`.
2. `allOrder_spatial_regularity_of_local_solution`: iterates `differentiate_coupled_parabolic` to all spatial orders `k : ℕ` for any local parabolic solution from smooth bounded initial data, producing sequences `U_seq : ℕ → ParabolicC2HolderSpace (1 / 2)` and `V_seq : ℕ → HolderSpace` with full spatial derivative chains and temporal integral identities.

**Public declarations** (extracted from source; the module docstring lists none)

`differentiate_coupled_parabolic`, `allOrder_spatial_regularity_of_local_solution`

**Sources**: [Krylov 1996](https://doi.org/10.1090/gsm/012), *Lectures on Elliptic and Parabolic Equations in Hölder Spaces*; [Constantin, Drivas, Nguyen & Pasqualotto 2020](https://doi.org/10.1016/j.anihpc.2019.04.001), *Compressible fluids and active potentials*; [Mellet & Vasseur 2008](https://doi.org/10.1137/060658199), *Existence and Uniqueness of Global Strong Solutions for One-Dimensional Compressible Navier–Stokes Equations*


### Uniform Bresch–Desjardins Entropy and Energy Closure

`PaperLib.Analysis.CompressibleNavierStokes.UniformEntropy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CompressibleNavierStokes/UniformEntropy.lean) · 3 public theorems · 0 definitions · 661 lines

This module proves the slab Bresch–Desjardins (BD) entropy bound `slab_bd_entropy_bound` and combines it with `slab_basic_energy_bound` to obtain `uniform_energy_and_bd_bounds`: a single constant `M_E ≥ 0`, depending only on `(γ, α, v_minus, u_minus, v_plus, u_plus, T, v₀, u₀)`, bounding both the basic relative energy with viscous dissipation and the BD relative entropy with density-gradient dissipation uniformly over every smooth slab solution `(v, u)` on `[0, T₁] × ℝ` (`0 < T₁ ≤ T`).

**Public declarations** (extracted from source; the module docstring lists none)

`exists_bound_deriv_transitionProfile`, `slab_bd_entropy_bound`, `uniform_energy_and_bd_bounds`

**Sources**: [Novotný & Straškraba 2004](https://doi.org/10.1093/oso/9780198530848.001.0001), *Introduction to the Mathematical Theory of Compressible Flow*; [Bresch, Desjardins & Zatorska 2015](https://doi.org/10.1016/j.matpur.2015.05.004), *Two-velocity hydrodynamics in fluid mechanics: Part II Existence of global κ-entropy solutions to the compressible Navier–Stokes systems with degenerate viscosities*; [Kang & Vasseur 2020](https://doi.org/10.4171/jems/1018), *Contraction property for large perturbations of shocks of the barotropic Navier–Stokes system*


### Uniform Velocity and First-Derivative Bounds

`PaperLib.Analysis.CompressibleNavierStokes.VelocityBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CompressibleNavierStokes/VelocityBounds.lean) · 2 public theorems · 0 definitions · 663 lines

This module establishes time-horizon-uniform pointwise bounds on the fluid velocity `u`, the Bresch–Desjardins effective velocity `h`, the spatial derivative `∂_x v`, and the `L²` bounds for `∂_x v` and `∂_x u` on any smooth slab solution `(v, u)` on `[0, T₁] × ℝ` (`0 < T₁ ≤ T`) with admissible initial data `(v₀, u₀)`.

**Public declarations** (extracted from source; the module docstring lists none)

`uniform_velocity_bound`, `uniform_volume_and_energy_bounds`

**Sources**: [Galdi 2011](https://doi.org/10.1007/978-0-387-09620-9), *An Introduction to the Mathematical Theory of the Navier-Stokes Equations*; [Mellet & Vasseur 2008](https://doi.org/10.1137/060658199), *Existence and Uniqueness of Global Strong Solutions for One-Dimensional Compressible Navier–Stokes Equations*; [Haspot 2018](https://doi.org/10.1002/mana.201700050), *Existence of global strong solution for the compressible Navier–Stokes equations with degenerate viscosity coefficients in 1D*


### Rankine–Hugoniot Curves and Viscous Shock Phase Integral

`PaperLib.Analysis.CompressibleNavierStokes.ViscousShock.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CompressibleNavierStokes/ViscousShock/Basic.lean) · 35 public theorems · 8 definitions · 576 lines

Flags: 9 formalization caveats

This module develops the one-dimensional Lagrangian compressive $1$-shock curve, Lax characteristic speed inequalities, and the autonomous viscous $1$-shock ODE vector field and separation-of-variables phase integral $\Phi$ for barotropic compressible Navier–Stokes equations with polytropic pressure $p_\gamma(v) = v^{-\gamma}$ and degenerate viscosity $b_{\gamma,\alpha}(v) = \gamma v^{-\alpha}$, establishing smoothness, strict antitonicity, endpoint divergence, and surjectivity of $\Phi : (v_+, v_-) \to \mathbb{R}$.

**Main declarations**

- `lagrangianSoundSpeed`, `lagrangianShockSpeed1`, `lagrangianShockVelocity1`, `IsOnLagrangianShockCurve1`, `rankineHugoniot_mass_jump1`, `rankineHugoniot_momentum_jump1`, `neg_lagrangianSoundSpeed_lt_lagrangianShockSpeed1`, `lagrangianShockSpeed1_lt_neg_lagrangianSoundSpeed`
- `viscousShockVectorField`, `contDiffOn_viscousShockVectorField`, `viscousShockVectorField_neg`, `shockEndpointRateLeft`, `shockEndpointRateRight`, `neg_viscousShockVectorField_le_left`, `neg_viscousShockVectorField_le_right`, `intervalIntegrable_inv_neg_viscousShockVectorField`
- `viscousShockPhase`, `viscousShockPhase_midpoint`, `hasStrictDerivAt_viscousShockPhase`, `contDiffOn_viscousShockPhase`, `strictAntiOn_viscousShockPhase`, `tendsto_viscousShockPhase_left`, `tendsto_viscousShockPhase_right`, `surjOn_viscousShockPhase`

**Sources**: [Smoller 1994](https://doi.org/10.1007/978-1-4612-0873-0), *Shock Waves and Reaction—Diffusion Equations*; [Kang & Vasseur 2020](https://doi.org/10.4171/jems/1018), *Contraction property for large perturbations of shocks of the barotropic Navier–Stokes system*; [Matsumura & Nishihara 1985](https://doi.org/10.1007/bf03167036), *On the stability of travelling wave solutions of a one-dimensional model system for compressible viscous gas*


### Smooth Viscous Shock Profiles and Rankine–Hugoniot ODEs

`PaperLib.Analysis.CompressibleNavierStokes.ViscousShock.Profile` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CompressibleNavierStokes/ViscousShock/Profile.lean) · 21 public theorems · 2 definitions · 339 lines

Flags: 1 formalization caveat

This module constructs the midpoint-normalized viscous $1$-shock specific volume and fluid velocity profiles $V = \Phi^{-1} : \mathbb{R} \to (v_+, v_-)$ and $U(\xi) = u_- - \sigma_1(V(\xi) - v_-)$ by inverting the separation-of-variables phase integral `viscousShockPhase`, and establishes their strict two-sided bounds, strict antitonicity, continuity, first derivatives, $C^\infty(\mathbb{R})$ smoothness, and exact first- and second-order Rankine–Hugoniot travelling-wave ODEs.

**Main declarations**

- `viscousShockVolume`, `viscousShockVolume_def`, `viscousShockVelocity`, `viscousShockVelocity_apply`, `viscousShockVolume_mem_Ioo`, `viscousShockPhase_viscousShockVolume`, `viscousShockVolume_viscousShockPhase`, `viscousShockVolume_zero`
- `strictAnti_viscousShockVolume`, `strictAnti_viscousShockVelocity`, `continuous_viscousShockVolume`, `hasStrictDerivAt_viscousShockVolume`, `hasDerivAt_viscousShockVolume`, `deriv_viscousShockVolume`, `deriv_viscousShockVolume_neg`, `hasDerivAt_viscousShockVelocity`, `deriv_viscousShockVelocity`, `deriv_viscousShockVelocity_neg`
- `contDiff_viscousShockVolume`, `contDiff_viscousShockVelocity`, `viscousShockVolume_rankineHugoniot_ode`, `viscousShockFlux_eq`, `viscousShock_momentum_ode`

**Sources**: [Smoller 1994](https://doi.org/10.1007/978-1-4612-0873-0), *Shock Waves and Reaction—Diffusion Equations*; [Matsumura & Nishihara 1985](https://doi.org/10.1007/bf03167036), *On the stability of travelling wave solutions of a one-dimensional model system for compressible viscous gas*; [Huang & Matsumura 2009](https://doi.org/10.1007/s00220-009-0843-z), *Stability of a Composite Wave of Two Viscous Shock Waves for the Full Compressible Navier-Stokes Equation*


### Exponential Tail Decay, Sobolev Regularity, and Spacetime Viscous Shock Waves

`PaperLib.Analysis.CompressibleNavierStokes.ViscousShock.Wave` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CompressibleNavierStokes/ViscousShock/Wave.lean) · 21 public theorems · 5 definitions · 589 lines

Flags: 4 formalization caveats

This module establishes explicit upstream and downstream exponential tail bounds for the smooth viscous $1$-shock profile $(V, U)$, deduces half-line $L^2$ end-state matching `MatchesHalfLineLp 2`, proves all-order whole-line $L^2(\mathbb{R}) \cap L^\infty(\mathbb{R})$ Sobolev regularity of every derivative $V^{(k)}, U^{(k)}$ ($k \ge 1$), and constructs the global $C^\infty(\mathbb{R}^2)$ spacetime travelling wave $(v_{\mathrm{sh}}, u_{\mathrm{sh}})$ solving the one-dimensional barotropic compressible Navier–Stokes equations in Lagrangian mass coordinates.

**Main declarations**

- `viscousShockDecayLeft`, `viscousShockDecayLeft_pos`, `viscousShockDecayRight`, `viscousShockDecayRight_pos`, `viscousShockVolume_sub_left_le_exp`, `viscousShockVolume_sub_right_le_exp`
- `matchesHalfLineLp_two_viscousShockVolume`, `matchesHalfLineLp_two_viscousShockVelocity`, `memLp_iteratedDeriv_viscousShockVolume`, `exists_abs_iteratedDeriv_viscousShockVolume_le`, `memLp_iteratedDeriv_viscousShockVelocity`, `exists_abs_iteratedDeriv_viscousShockVelocity_le`
- `viscousShockWaveVolume`, `viscousShockWaveVelocity`, `viscousShockWaveVolume_mem_Ioo`, `contDiff_viscousShockWaveVolume`, `contDiff_viscousShockWaveVelocity`, `viscousShockWave_mass_pde`, `viscousShockWave_momentum_pde`

**Sources**: [Smoller 1994](https://doi.org/10.1007/978-1-4612-0873-0), *Shock Waves and Reaction—Diffusion Equations*; [Huang & Matsumura 2009](https://doi.org/10.1007/s00220-009-0843-z), *Stability of a Composite Wave of Two Viscous Shock Waves for the Full Compressible Navier-Stokes Equation*; [Kang & Vasseur 2020](https://doi.org/10.4171/jems/1018), *Contraction property for large perturbations of shocks of the barotropic Navier–Stokes system*


### Uniform Non-Cavitation and Volume Upper Bound

`PaperLib.Analysis.CompressibleNavierStokes.VolumeBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CompressibleNavierStokes/VolumeBounds.lean) · 5 public theorems · 0 definitions · 829 lines

This module establishes time-horizon-uniform pointwise lower and upper bounds on the specific volume `v` for any smooth slab solution `(v, u)` of the 1D unit-viscosity Lagrangian compressible Navier–Stokes system on `[0, T₁] × ℝ` (`0 < T₁ ≤ T`) with admissible initial data `(v₀, u₀)`:

1. `uniform_volume_lower_bound`: strict positive lower bound `c_T ≤ v (t, x)` from the basic relative energy and Bresch–Desjardins entropy bounds.
2. `uniform_volume_upper_bound`: upper bound `v (t, x) ≤ C_T` via the ODE inequality `∂_t (h_x) + v^(α - γ) h_x ≤ v^(α - γ) ∂_t v` and the whole-line parabolic comparison principle.

**Public declarations** (extracted from source; the module docstring lists none)

`contDiff_iteratedDeriv_infty`, `exists_bounds_of_admissible_init`, `slab_energy_components_le`, `uniform_volume_lower_bound`, `uniform_volume_upper_bound`

**Sources**: [Novotný & Straškraba 2004](https://doi.org/10.1093/oso/9780198530848.001.0001), *Introduction to the Mathematical Theory of Compressible Flow*; [Haspot 2018](https://doi.org/10.1002/mana.201700050), *Existence of global strong solution for the compressible Navier–Stokes equations with degenerate viscosity coefficients in 1D*; [Zhang & Fang 2006](https://doi.org/10.1007/s00205-006-0425-6), *Global Behavior of Compressible Navier-Stokes Equations with a Degenerate Viscosity Coefficient*


