# Planar Hamiltonian

Area `PaperLib.Analysis.PlanarHamiltonian` of DeepMind's PaperLib: 18 modules, 953 public theorems, 95 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 152 | Planar Hamiltonian ODE Foundations for Signed Power Nonlinearities |
| `ChiconePeriod` | 73 | Chicone's Monotonicity Criterion for Hamiltonian Period Functions |
| `Classification` | 56 | Complete Classification of Constant and Periodic Orbits of Planar Hamiltonian Systems |
| `DirichletHalfWave` | 81 | Dirichlet Half-Wave Solutions and Multi-Arch Quadrature Power Moments |
| `GorniZampieri` | 33 | Gorni–Zampieri Involution Characterization of Isochronous Potentials |
| `Heteroclinic` | 26 | Divergent Quadrature Time and Heteroclinic Orbits |
| `HomoclinicOrbit` | 88 | Homoclinic-Like Zero-Energy Orbits and Planar Heteroclinic Separatrices |
| `LienardObstruction` | 3 | Third-Order Resonant Fourier Obstruction to Isochronicity of Liénard Centers |
| `LogisticWell` | 26 | Logistic Potential Wells and Schaaf's Fourth-Order Discriminant |
| `PlanarRotation` | 17 | Planar Polar Lifts, Circle Degree, and Rotation Number Equivalences |
| `PositiveTimeMap` | 19 | Positive-Orbit Time Map, Strict Monotonicity, Asymptotics, and Mode Counting |
| `Quadrature` | 66 | Quadrature Inversion and Periodic Orbits |
| `SabatiniIsochronous` | 18 | Sabatini's Integral Invariant and Polar Isochronicity for Liénard Systems |
| `SchaafPeriod` | 13 | Schaaf's Monotonicity Criterion for Hamiltonian Period Functions |
| `SeparablePeriod` | 55 | Separable Planar Hamiltonian Period Maps, Schaaf's Criterion, and Periodic Orbits |
| `SymmetricModes` | 58 | Turning-Point Inversion, Velocity-Parametrized Periods, and Integer Mode Classifications |
| `SymmetricTimeMap` | 72 | Symmetric Time Map and Huentutripay–Jazar–Véron Regime Analysis |
| `TurningBranch` | 97 | Positive Potential Wells, Turning Branches, and ACP / Bidaut-Véron–Bouhar Convexity |

### Planar Hamiltonian ODE Foundations for Signed Power Nonlinearities

`PaperLib.Analysis.PlanarHamiltonian.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PlanarHamiltonian/Basic.lean) · 152 public theorems · 12 definitions · 1,462 lines

Foundational Layer 3 calculus, algebraic, energy-conservation, uniqueness, and symmetry infrastructure for the autonomous second-order angular ODE $$w''(\theta) + \mu w(\theta) = \varepsilon w(\theta) |w(\theta)|^{q - 1}$$ and its equivalent first-order planar Hamiltonian system $$x'(t) = y(t), \qquad y'(t) = Q(x(t)) := -\mu x(t) + \varepsilon x(t) |x(t)|^{q - 1}.$$

**Main declarations**

- **Signed power (`signedPow`)**: `ODE.signedPow`, `ODE.signedPow_def`, `ODE.signedPow_apply`, `ODE.signedPow_zero`, `ODE.signedPow_neg`, `ODE.signedPow_one_left`, `ODE.signedPow_one_right`, `ODE.signedPow_of_pos`, `ODE.signedPow_of_nonneg`, `ODE.signedPow_of_neg`, `ODE.signedPow_of_nonpos`, `ODE.abs_signedPow`, `ODE.signedPow_mul`, `ODE.signedPow_eq_zero_iff`, `ODE.signedPow_pos_iff`, `ODE.signedPow_nonneg_iff`, `ODE.signedPow_neg_iff`, `ODE.mul_signedPow_eq_abs_rpow`, `ODE.strictMono_signedPow`, `ODE.continuous_signedPow_of_pos`, `ODE.hasDerivAt_signedPow_of_ne_zero`, `ODE.hasDerivAt_signedPow_of_one_lt`, `ODE.not_differentiableAt_signedPow_zero`, `ODE.hasDerivAt_abs_rpow_add_one`.
- **Force, potential, energy, and thresholds**: `ODE.planarForceQ`, `ODE.planarPotentialU`, `ODE.planarEnergyE`, `ODE.planarCriticalPoint`, `ODE.planarZeroIntercept`, `ODE.planarThresholdGamma` with `_def`/`_apply` APIs, parity, continuity, derivatives (`ODE.hasDerivAt_planarPotentialU`, `ODE.hasDerivAt_planarForceQ_of_ne_zero`, `ODE.hasDerivAt_planarForceQ_of_one_lt`, `ODE.not_differentiableAt_planarForceQ_zero`), local Lipschitz bound `ODE.abs_planarForceQ_sub_le_of_one_lt`, exact zero-set characterizations across all parameter regimes (`ε = ±1`, sign of `μ`, `q ≠ 1`), and potential/threshold identities (`ODE.planarPotentialU_pos_one_planarCriticalPoint`, `ODE.planarPotentialU_neg_one_planarCriticalPoint`, `ODE.sq_planarThresholdGamma_pos_one`, `ODE.sq_planarThresholdGamma_neg_one`, `ODE.sq_planarThresholdGamma_pos_one_of_lt_one`, `ODE.sq_planarThresholdGamma_neg_one_of_lt_one`, and positivity lemmas).
- **Classical solution predicates and symmetries**: `ODE.IsAngularODESol`, `ODE.IsPlanarSystemSol`, `ODE.isAngularODESol_iff_isPlanarSystemSol`, `ODE.IsAngularODESol.contDiff_two`, `ODE.planarSymmetryPhiX`, `ODE.planarSymmetryPhiY`, `ODE.planarOriginSymmetry`, closure under shift, negation, and axis reflections, and perpendicular axis-crossing derivatives.
- **First integral (energy conservation)**: `ODE.hasDerivAt_planarEnergyE_of_isPlanarSystemSol`, `ODE.planarEnergyE_eq_const_of_isPlanarSystemSol`, `ODE.sq_sub_sq_eq_planarPotentialU_sub`, `ODE.sq_sub_sq_eq_of_isPlanarSystemSol`, `ODE.sq_deriv_eq_of_isAngularODESol` (for all `0 < q`, including crossings of `x = 0` in the singular sublinear regime `0 < q < 1`).
- **Global Cauchy uniqueness and axis-reflection closure**: `ODE.IsPlanarSystemSol.eq_of_eq_at`, `ODE.IsPlanarSystemSol.eq_left_of_eq_at`, `ODE.IsPlanarSystemSol.eq_right_of_eq_at`, `ODE.IsAngularODESol.eq_of_eq_at`, reflection symmetry across axis crossings, anti-periodicity, and periodic closure (`1 < q`), together with `ODE.IsPlanarSystemSol.eq_of_eq_at_of_sublinear_ne_origin` and `ODE.IsPlanarSystemSol.periodic_of_axis_crossings_of_sublinear` for non-origin trajectories (`0 < q < 1`).
- **Non-vacuity and non-tautology witnesses**: `ODE.exists_isAngularODESol_witnesses`, `ODE.exists_isPlanarSystemSol_witnesses`, `ODE.not_isAngularODESol_const_one`.

**Literature-linked results**

- *theorem, close match* — Proves first-integral energy conservation, global Cauchy uniqueness, and reflection symmetries for signed-power planar Hamiltonian systems. (152 declarations; Chicone 1987; Cima, Gasull & Mañosas 2000)

**Sources**: [Chicone 2006](https://doi.org/10.1007/0-387-35794-7), *Ordinary Differential Equations with Applications*; [Perko 2001](https://doi.org/10.1007/978-1-4613-0003-8), *Differential Equations and Dynamical Systems*; [Chicone 1987](https://doi.org/10.1016/0022-0396(87)90122-7), *The monotonicity of the period function for planar Hamiltonian vector fields*; [Cima, Gasull & Mañosas 2000](https://doi.org/10.1006/jdeq.2000.3912), *Period Function for a Class of Hamiltonian Systems*


### Chicone's Monotonicity Criterion for Hamiltonian Period Functions

`PaperLib.Analysis.PlanarHamiltonian.ChiconePeriod` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PlanarHamiltonian/ChiconePeriod.lean) · 73 public theorems · 12 definitions · 1,350 lines

Flags: 1 formalization caveat

Theory of Chicone's criterion (Chicone 1987, *J. Differential Equations* 69, 310–321) for strict monotonicity of the period function of a scalar Hamiltonian system `(1 / 2) * (v') ^ 2 + W v = E` around a nondegenerate center `v₀`.

**Main declarations**

- **Chicone rational invariants**: `ODE.chiconeAux`, `ODE.chiconeAuxDeriv`, `ODE.chiconeAuxDerivExt`, `ODE.chiconeNumerator`, `ODE.hasDerivAt_chiconeAux`, `ODE.hasDerivAt_chiconeAuxDeriv`, `ODE.tendsto_chiconeAux_center`, `ODE.tendsto_chiconeAuxDeriv_center`, `ODE.strictMonoOn_chiconeAuxDerivExt`.
- **Signed square-root coordinate & inverse**: `ODE.chiconeCoord`, `ODE.chiconeCoordDeriv`, `ODE.chiconeInv`, `ODE.chiconeInvDeriv`, `ODE.chiconeInvSecondDeriv`, `ODE.IsHamiltonianWell`, `ODE.chiconeInv_mem_Ioo`, `ODE.chiconeInv_sq`, `ODE.strictMonoOn_chiconeInv`, `ODE.hasDerivAt_chiconeInv`, `ODE.hasDerivAt_chiconeInvDeriv`, `ODE.strictMonoOn_chiconeInvSecondDeriv`, `ODE.strictAntiOn_chiconeInvSecondDeriv`.
- **Hamiltonian period & Chicone's theorem**: `ODE.hamiltonianPeriod`, `ODE.hamiltonianPeriod_eq_two_mul_quadratureTime`, `ODE.hamiltonianPeriod_eq_integral_deriv`, `ODE.tendsto_hamiltonianPeriod_zero`, `ODE.chiconePeriodDeriv`, `ODE.chicone_hasDerivAt_pos`, `ODE.chicone_strictMonoOn`, `ODE.chicone_hasDerivAt_neg`, `ODE.chicone_strictAntiOn`, `ODE.chicone_hasDerivAt_pos_shifted`, `ODE.chicone_strictMonoOn_shifted`.
- **Non-vacuity & sharpness witnesses**: `ODE.chiconeNumerator_harmonicOscillator`, `ODE.hamiltonianPeriod_harmonicOscillator`, `ODE.chiconeNumerator_pendulum_pos`, `ODE.pendulum_period_hasDerivAt_pos`, `ODE.pendulum_period_strictMonoOn`, `ODE.chiconeNumerator_quartic_neg`, `ODE.quartic_period_strictAntiOn`.

**Literature-linked results**

- *theorem, exact match* — Proves Chicone's criterion for strict monotonicity of the Hamiltonian period function around a nondegenerate center. (73 declarations; Chicone 1987; Chow & Wang 1986)

**Sources**: [Chicone 2006](https://doi.org/10.1007/0-387-35794-7), *Ordinary Differential Equations with Applications*; [Guckenheimer & Holmes 1983](https://doi.org/10.1007/978-1-4612-1140-2), *Nonlinear Oscillations, Dynamical Systems, and Bifurcations of Vector Fields*; [Chicone 1987](https://doi.org/10.1016/0022-0396(87)90122-7), *The monotonicity of the period function for planar Hamiltonian vector fields*; [Chow & Wang 1986](https://doi.org/10.21136/cpm.1986.118260), *On the monotonicity of the period function of some second order equations*


### Complete Classification of Constant and Periodic Orbits of Planar Hamiltonian Systems

`PaperLib.Analysis.PlanarHamiltonian.Classification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PlanarHamiltonian/Classification.lean) · 56 public theorems · 1 definitions · 1,466 lines

Exhaustive classification of constant and periodic classical (`C²`) solutions `ODE.IsAngularODESol` of `w''(t) + μ w(t) = ε w(t) |w(t)|^{q - 1}` (`ε ∈ {-1, +1}`, `q > 0`, `q ≠ 1`, `μ ∈ ℝ`), bridging quadrature-constructed global periodic orbits (`ODE.symmPeriodicSol`, `ODE.asymmPeriodicSol`) with the sign-changing (`ODE.signChangingTimeMap`) and positive-orbit (`ODE.positiveOrbitTimeMap`) period classifications across all regimes (a)–(g)(ii). (Zero-energy homoclinic-like orbits in regime (g)(iii) and heteroclinic orbits live in sibling modules.)

**Main declarations**

- **Least positive period API**: `ODE.IsLeastPosPeriod` (`_def`, `_iff`, `.pos`, `.periodic`, `.le_of_periodic`, `.exists_ne`, `.eq_of_isLeastPosPeriod`, `.shift`, `.neg`) and `ODE.exists_nat_mul_eq_of_isLeastPosPeriod_of_periodic`.
- **Constant solutions, extremum bounds, Case (a), and quadrature bridges**: `ODE.const_isAngularODESol_iff`, `ODE.const_isAngularODESol_iff_eq_zero_or_critical`, `ODE.exists_min_max_of_isAngularODESol_periodic`, `ODE.eq_zero_of_isAngularODESol_periodic_pos_one_nonpos`, `ODE.four_mul_quadratureTime_eq_signChangingTimeMap`, `ODE.two_mul_quadratureTime_eq_positiveOrbitTimeMap`, and the `symmPeriodicSol` / `asymmPeriodicSol` ODE, sign/range, least-period, energy, and shift-uniqueness bridges.
- **Periodic classifications (Cases (b)–(g)(ii)) & witnesses**: qualitative structure, exact mode-`k` existence equivalences, shift uniqueness, and `2π`-periodic existence criteria across all parameter regimes, together with `ODE.energy_pos_of_signChanging_lt_two_homoclinicPeriod`, `ODE.const_of_isAngularODESol_periodic_two_pi_pos_one_of_le_one`, and `ODE.classification_witnesses`.

**Literature-linked results**

- *theorem, close match* — Establishes exhaustive classification of constant and periodic classical solutions across all signed-power parameter regimes. (56 declarations; Cima, Gasull & Mañosas 2000; Villarini 1992)

**Sources**: [Dumortier, Llibre & Artés 2006](https://doi.org/10.1007/978-3-540-32902-2), *Qualitative Theory of Planar Differential Systems*; [Perko 2001](https://doi.org/10.1007/978-1-4613-0003-8), *Differential Equations and Dynamical Systems*; [Villarini 1992](https://doi.org/10.1016/0362-546x(92)90222-z), *Regularity properties of the period function near a center of a planar vector field*; [Cima, Gasull & Mañosas 2000](https://doi.org/10.1006/jdeq.2000.3912), *Period Function for a Class of Hamiltonian Systems*


### Dirichlet Half-Wave Solutions and Multi-Arch Quadrature Power Moments

`PaperLib.Analysis.PlanarHamiltonian.DirichletHalfWave` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PlanarHamiltonian/DirichletHalfWave.lean) · 81 public theorems · 6 definitions · 1,463 lines

Flags: 1 formalization caveat

Canonical Layer 3 analysis of classical `C²` two-point Dirichlet half-wave solutions on `[a, b]` (`a < b`) for `u'' + μ u = ε u |u|^{q - 1}`, multi-arch quadrature power moments for `ODE.symmPeriodicSol`, and dimensionless moment monotonicity criteria (`3 / 2 ≤ p`).

**Main declarations**

- **Multi-arch symmetric quadrature moments and endpoint velocities**: `ODE.intervalIntegrable_rpow_div_sqrt`, `ODE.integral_abs_rpow_symmPeriodicSol_quarter`, `ODE.integral_abs_rpow_symmPeriodicSol_mul_half`, `ODE.symmPeriodicSolDeriv_add_half`, `ODE.symmPeriodicSolDeriv_mul_half`.
- **Dirichlet half-wave predicate, symmetries, turning-point reduction, and power moments**: `ODE.IsDirichletHalfWaveOn`, `ODE.isDirichletHalfWaveOn_def`, `ODE.isDirichletHalfWaveOn_iff`, `ODE.IsDirichletHalfWaveOn.congr`, `ODE.IsDirichletHalfWaveOn.neg`, `ODE.IsDirichletHalfWaveOn.reflect`, `ODE.IsDirichletHalfWaveOn.mode_unique`, `ODE.IsDirichletHalfWaveOn.derivWithin_left_ne_zero`, `ODE.IsDirichletHalfWaveOn.derivWithin_right_ne_zero`, `ODE.finite_zeros_of_contDiffOn_planarForceQ`, `ODE.isDirichletHalfWaveOn_iff_of_one_lt`, `ODE.isSignChangingTurningPoint_of_planarForceQ_neg`, `ODE.derivWithin_symmPeriodicSol_left`, `ODE.derivWithin_symmPeriodicSol_right`, `ODE.isDirichletHalfWaveOn_iff_exists_turningPoint`, `ODE.mu_pos_of_isDirichletHalfWaveOn_pos_one`, `ODE.integral_abs_rpow_of_isDirichletHalfWaveOn`, `ODE.setIntegral_abs_rpow_Icc_of_isDirichletHalfWaveOn`.
- **Dimensionless half-wave kernel, moments, inverse period map, and `3 / 2 ≤ p` monotonicity**: `ODE.halfWaveKernel`, `ODE.halfWavePowerMoment`, `ODE.halfWaveMoment`, `ODE.halfWaveScaledV`, `ODE.signChangingKernel_eq_mul_halfWaveKernel`, `ODE.signChangingTimeMap_eq_four_div_sqrt_mul_halfWaveMoment`, `ODE.hasDerivAt_halfWavePowerMoment`, `ODE.strictAntiOn_halfWaveMoment`, `ODE.image_halfWaveMoment_zero_Ioi_neg_one`, `ODE.halfWaveMomentInv`, `ODE.hasDerivAt_halfWaveMomentInv`, `ODE.hasDerivAt_halfWaveScaledV_of_neg`, `ODE.hasDerivAt_halfWaveScaledV_of_pos`, `ODE.deriv_halfWaveScaledV_pos_of_three_halves_le`, `ODE.strictMonoOn_halfWaveScaledV_Ici_zero`, `ODE.not_monotoneOn_halfWaveScaledV_Ioi_zero_of_lt_three_halves`, and `p = 2` elliptic formulas (`ODE.halfWaveMoment_two_eq_quarticMoment`, `ODE.halfWaveMoment_zero_two`, `ODE.halfWaveScaledV_two_of_nonneg`, `ODE.halfWaveScaledV_two_of_nonpos`, `ODE.halfWaveMoment_four_two`, `ODE.sq_mul_halfWaveMoment_four_two`).
- **Non-vacuity and non-tautology witnesses**: `ODE.exists_isDirichletHalfWaveOn_witness`, `ODE.not_isDirichletHalfWaveOn_zero`, `ODE.not_isDirichletHalfWaveOn_pos_one_of_nonpos`.

**Literature-linked results**

- *theorem, close match* — Proves symmetry identities and strict power-moment monotonicity for symmetric periodic half-wave solutions. (81 declarations; Gasull, Guillamon, Mañosa & Mañosas 1997; Benci & Giannoni 1989)

**Sources**: [Chicone 2006](https://doi.org/10.1007/0-387-35794-7), *Ordinary Differential Equations with Applications*; [Hartman 2002](https://doi.org/10.1137/1.9780898719222), *Ordinary Differential Equations*; [Gasull, Guillamon, Mañosa & Mañosas 1997](https://doi.org/10.1006/jdeq.1997.3296), *The Period Function for Hamiltonian Systems with Homogeneous Nonlinearities*; [Benci & Giannoni 1989](https://doi.org/10.1016/0022-0396(89)90167-8), *Periodic solutions of prescribed energy for a class of Hamiltonian systems with singular potentials*


### Gorni–Zampieri Involution Characterization of Isochronous Potentials

`PaperLib.Analysis.PlanarHamiltonian.GorniZampieri` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PlanarHamiltonian/GorniZampieri.lean) · 33 public theorems · 5 definitions · 1,202 lines

Gorni and Zampieri's characterization of one-dimensional isochronous Hamiltonian potentials around a nondegenerate center (Gorni & Zampieri 2013, *Qual. Theory Dyn. Syst.* 12(2), 407–416, Theorem 2.2), proved under standard Lean axioms.

**Main declarations**

- **Origin involutions & Gorni–Zampieri potentials**: `ODE.IsOriginInvolution`, `ODE.isOriginInvolution_def`, `ODE.isOriginInvolution_iff`, `ODE.IsOriginInvolution.injOn`, `ODE.IsOriginInvolution.bijOn`, `ODE.IsOriginInvolution.deriv_mul_deriv_map`, `ODE.IsOriginInvolution.deriv_neg_of_Ioo`, `ODE.IsOriginInvolution.strictAntiOn_Ioo`, `ODE.IsOriginInvolution.exists_Ioo_subset`, `ODE.IsOriginInvolution.symm_interval`, `ODE.gorniZampieriPotential`, `ODE.gorniZampieriPotential_def`, `ODE.gorniZampieriPotential_apply`, `ODE.gorniZampieriPotential_nonneg`, `ODE.gorniZampieriPotential_zero`, `ODE.gorniZampieriPotential_comp_involution`, `ODE.hasDerivAt_gorniZampieriPotential`, `ODE.hasDerivAt_deriv_gorniZampieriPotential_zero`.
- **Forward Gorni–Zampieri theorem**: `ODE.hamiltonianPeriod_gorniZampieriPotential_eq`.
- **Converse Gorni–Zampieri theorem**: `ODE.exists_isOriginInvolution_of_hamiltonianPeriod_eq`.
- **Concrete examples**: `ODE.isOriginInvolution_neg`, `ODE.gorniZampieriPotential_neg`, `ODE.isOriginInvolution_rational`, `ODE.gorniZampieriPotential_rational`.

**Literature-linked results**

- *theorem, close match* — Proves forward and converse characterizations of isochronous Hamiltonian potentials via smooth origin involutions. (33 declarations; Chavarriga & Sabatini 1999; Cima, Mañosas & Villadelprat 1999)

**Sources**: [Chicone 2006](https://doi.org/10.1007/0-387-35794-7), *Ordinary Differential Equations with Applications*; [Perko 2001](https://doi.org/10.1007/978-1-4613-0003-8), *Differential Equations and Dynamical Systems*; [Chavarriga & Sabatini 1999](https://doi.org/10.1007/bf02969404), *A survey of isochronous centers*; [Cima, Mañosas & Villadelprat 1999](https://doi.org/10.1006/jdeq.1999.3635), *Isochronicity for Several Classes of Hamiltonian Systems*


### Divergent Quadrature Time and Heteroclinic Orbits

`PaperLib.Analysis.PlanarHamiltonian.Heteroclinic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PlanarHamiltonian/Heteroclinic.lean) · 26 public theorems · 2 definitions · 571 lines

Divergence criteria for the quadrature time integral at degenerate turning points, half-orbit inversion on `[0, ∞)`, odd-symmetric heteroclinic orbits connecting `-c` to `c`, and unconditional phase-shift uniqueness (without assuming `Q` is Lipschitz) for scalar conservative Newton equations `w'' = Q (w)` with even potential `U` satisfying `HasDerivAt U (-2 * Q x) x`.

**Main declarations**

- `ODE.tendsto_quadratureTime_atTop_of_le_sq`, `ODE.tendsto_quadratureTime_atTop_of_abs_le`: divergence of `quadratureTime U E a` as `x → c⁻` under quadratic potential or linear force bounds.
- `ODE.quadratureInvInf`, `ODE.quadratureInvInf_quadratureTime`, `ODE.quadratureInvInf_zero`, `ODE.quadratureTime_quadratureInvInf`, `ODE.quadratureInvInf_mem_Ico`, `ODE.strictMonoOn_quadratureInvInf`, `ODE.continuousOn_quadratureInvInf`, `ODE.tendsto_quadratureInvInf_atTop`: inverse of `quadratureTime U E a` on `Ico a c`.
- `ODE.heteroclinicSol`, `ODE.heteroclinicSol_zero`, `ODE.heteroclinicSol_neg`, `ODE.heteroclinicSol_mem_Ioo`, `ODE.strictMono_heteroclinicSol`, `ODE.continuous_heteroclinicSol`, `ODE.tendsto_heteroclinicSol_atTop`, `ODE.tendsto_heteroclinicSol_atBot`, `ODE.quadratureTime_heteroclinicSol`, `ODE.heteroclinicSol_quadratureTime`, `ODE.heteroclinicSol_hasDerivAt`, `ODE.heteroclinicSol_unique_shift_of_pos`, `ODE.heteroclinicSol_unique_shift`.
- Witness: `ODE.doubleWellKink_heteroclinic_witness`.

**Literature-linked results**

- *theorem, close match* — Proves quadrature time divergence at degenerate turning points and existence of odd-symmetric heteroclinic separatrices. (26 declarations; Hofer & Toland 1984; Chow, Deng & Terman 1990)

**Sources**: [Guckenheimer & Holmes 1983](https://doi.org/10.1007/978-1-4612-1140-2), *Nonlinear Oscillations, Dynamical Systems, and Bifurcations of Vector Fields*; [Perko 2001](https://doi.org/10.1007/978-1-4613-0003-8), *Differential Equations and Dynamical Systems*; [Hofer & Toland 1984](https://doi.org/10.1007/bf01457066), *Homoclinic, heteroclinic, and periodic orbits for a class of indefinite Hamiltonian systems*; [Rademacher 2005](https://doi.org/10.1016/j.jde.2005.03.016), *Homoclinic orbits near heteroclinic cycles with one equilibrium and one periodic orbit*; [Chow, Deng & Terman 1990](https://doi.org/10.1137/0521010), *The Bifurcation of Homoclinic and Periodic Orbits from Two Heteroclinic Orbits*


### Homoclinic-Like Zero-Energy Orbits and Planar Heteroclinic Separatrices

`PaperLib.Analysis.PlanarHamiltonian.HomoclinicOrbit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PlanarHamiltonian/HomoclinicOrbit.lean) · 88 public theorems · 7 definitions · 1,476 lines

Complete separatrix theory for the planar Hamiltonian ODE $$w''(t) + \mu w(t) = \varepsilon w(t)|w(t)|^{q - 1}, \qquad q > 0,\; q \neq 1,$$ covering both:

1. **Zero-energy homoclinic-like orbits** in the sublinear focusing regime (`ε = 1`, `μ > 0`, `0 < q < 1`): explicit global `C²` nonnegative and sign-changing profiles `ODE.homoclinicSol` and `ODE.homoclinicAltSol`, exact period and zero-set characterization, Euclidean specialization (`μ = 4 / (1 - q) ^ 2`), maximal-lobe and `T₀`-periodic shift uniqueness, mode-`k` specialization, and dead-zone nonuniqueness for all periods `T > T₀`.
2. **Heteroclinic separatrices** in both saddle regimes (`ε = 1`, `μ > 0`, `1 < q` and `ε = -1`, `μ < 0`, `0 < q < 1`): global `C²` solutions `ODE.planarHeteroclinicSol` connecting `(-c, 0)` to `(c, 0)`, exact orbit equations at `E = U(c) = γ²`, asymptotic limits as `t → ±∞`, and unconditional phase-shift uniqueness.

**Main declarations**

- **Homoclinic-like orbits (`ε = 1, μ > 0, 0 < q < 1`)**: `ODE.homoclinicAngularFreq`, `ODE.homoclinicPeriod`, `ODE.homoclinicSol`, `ODE.homoclinicAltSol`, `ODE.IsHomoclinicOrbitPoint`, `ODE.isHomoclinicOrbitPoint_iff_planarEnergyE_eq_zero`, `ODE.homoclinicSol_eq_zero_iff`, `ODE.homoclinicSol_periodic`, `ODE.homoclinicSol_least_period`, `ODE.hasDerivAt_homoclinicSol`, `ODE.hasDerivAt_deriv_homoclinicSol`, `ODE.isAngularODESol_homoclinicSol`, `ODE.isHomoclinicOrbitPoint_homoclinicSol`, `ODE.homoclinicSol_euclidean`, `ODE.isAngularODESol_homoclinicAltSol`, `ODE.homoclinicAltSol_periodic`, `ODE.homoclinicAltSol_least_period`, `ODE.homoclinicAltSol_sign_changing`, `ODE.homoclinicSol_unique_on_pos_lobe`, `ODE.homoclinicSol_unique_on_neg_lobe`, `ODE.exists_pos_lobe_of_zero_energy_periodic`, `ODE.homoclinicSol_unique_shift_of_periodic`, `ODE.homoclinicSol_mode_unique_shift`, `ODE.exists_deadZone_periodic_isAngularODESol`.
- **Heteroclinic separatrices (`ε = 1, μ > 0, 1 < q` and `ε = -1, μ < 0, 0 < q < 1`)**: `ODE.planarHeteroclinicSol`, `ODE.isAngularODESol_planarHeteroclinicSol_pos_one`, `ODE.planarHeteroclinicSol_mem_Ioo_pos_one`, `ODE.deriv_planarHeteroclinicSol_pos_of_pos_one`, `ODE.tendsto_planarHeteroclinicSol_atTop_pos_one`, `ODE.tendsto_planarHeteroclinicSol_atBot_pos_one`, `ODE.tendsto_deriv_planarHeteroclinicSol_atTop_pos_one`, `ODE.tendsto_deriv_planarHeteroclinicSol_atBot_pos_one`, `ODE.planarEnergyE_planarHeteroclinicSol_pos_one`, `ODE.sq_deriv_planarHeteroclinicSol_pos_one`, `ODE.planarHeteroclinicSol_unique_shift_pos_one`, and the corresponding `_neg_one` suite.
- **Witness**: `ODE.homoclinic_and_heteroclinic_witnesses`.

**Literature-linked results**

- *theorem, close match* — Proves existence and asymptotic behavior of zero-energy homoclinic orbits and planar heteroclinic separatrices. (88 declarations; Hofer & Toland 1984; Rademacher 2005)

**Sources**: [Guckenheimer & Holmes 1983](https://doi.org/10.1007/978-1-4612-1140-2), *Nonlinear Oscillations, Dynamical Systems, and Bifurcations of Vector Fields*; [Dumortier, Llibre & Artés 2006](https://doi.org/10.1007/978-3-540-32902-2), *Qualitative Theory of Planar Differential Systems*; [Hofer & Toland 1984](https://doi.org/10.1007/bf01457066), *Homoclinic, heteroclinic, and periodic orbits for a class of indefinite Hamiltonian systems*; [Benci & Giannoni 1989](https://doi.org/10.1016/0022-0396(89)90167-8), *Periodic solutions of prescribed energy for a class of Hamiltonian systems with singular potentials*; [Rademacher 2005](https://doi.org/10.1016/j.jde.2005.03.016), *Homoclinic orbits near heteroclinic cycles with one equilibrium and one periodic orbit*


### Third-Order Resonant Fourier Obstruction to Isochronicity of Liénard Centers

`PaperLib.Analysis.PlanarHamiltonian.LienardObstruction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PlanarHamiltonian/LienardObstruction.lean) · 3 public theorems · 0 definitions · 1,488 lines

Proof under standard Lean axioms of the third-order necessary condition for a `C³` planar Liénard system $$x'(t) = y(t), \qquad y'(t) = -g(x(t)) - f(x(t))\,y(t)$$ with `f(0) = g(0) = 0`, `g'(0) = ω ^ 2` (`ω > 0`), and `g''(0) = 0` to possess an isochronous center at `(0, 0)` of period `T = 2 * π / ω`: namely, the third-order Taylor coefficient of Sabatini's integral invariant must vanish, i.e., `2 * (f'(0)) ^ 2 = 3 * g'''(0)`.

**Main declarations**

- **Third-order resonant Fourier obstruction**: `ODE.not_isLienardIsochronousCenter_of_thirdOrder_obstruction`, `ODE.not_isLienardIsochronousCenter_zero_deriv_f_of_thirdDeriv_g_ne_zero`.
- **Sharpness witness**: `ODE.sabatiniInvariant_duffing_ne_zero_witness`.

**Literature-linked results**

- *theorem, close match* — Proves the third-order resonant Fourier obstruction to isochronicity of planar Lienard centers. (3 declarations; Sabatini 1999; Chavarriga & Sabatini 1999)

**Sources**: [Chicone 2006](https://doi.org/10.1007/0-387-35794-7), *Ordinary Differential Equations with Applications*; [Dumortier, Llibre & Artés 2006](https://doi.org/10.1007/978-3-540-32902-2), *Qualitative Theory of Planar Differential Systems*; [Sabatini 1999](https://doi.org/10.1006/jdeq.1998.3520), *On the Period Function of Liénard Systems*; [Chavarriga & Sabatini 1999](https://doi.org/10.1007/bf02969404), *A survey of isochronous centers*


### Logistic Potential Wells and Schaaf's Fourth-Order Discriminant

`PaperLib.Analysis.PlanarHamiltonian.LogisticWell` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PlanarHamiltonian/LogisticWell.lean) · 26 public theorems · 8 definitions · 298 lines

Reusable theory of the logistic potential well `ODE.logisticWell a r K b` with derivative `W'(x) = a * K / (1 + exp (-r * x)) - b` (`0 < b < a * K`), equilibrium `ODE.logisticCenter`, higher derivatives, exact algebraic factorization of Schaaf's fourth-order discriminant `ODE.schaaf_logistic_discriminant_eq`, strict positivity `ODE.schaaf_logistic_discriminant_pos`, and `IsHamiltonianWell` well verification up to arbitrary energy `E_max > 0`.

**Main declarations**

- `ODE.logisticSigmoid`, `ODE.logisticPotential`, `ODE.logisticCenter`, `ODE.logisticWell`, `ODE.logisticWellDeriv`, `ODE.logisticWellSecondDeriv`, `ODE.logisticWellThirdDeriv`, `ODE.logisticWellFourthDeriv`.
- `ODE.hasDerivAt_logisticWell`, `ODE.hasDerivAt_logisticWellDeriv`, `ODE.hasDerivAt_logisticWellSecondDeriv`, `ODE.hasDerivAt_logisticWellThirdDeriv`.
- `ODE.schaaf_logistic_discriminant_eq`, `ODE.schaaf_logistic_discriminant_pos`, `ODE.isHamiltonianWell_logisticWell_of_bounds`, `ODE.isHamiltonianWell_logisticWell`.

**Literature-linked results**

- *theorem, close match* — Proves strict positivity of Schaaf's fourth-order discriminant and period monotonicity for logistic potential wells. (26 declarations; Schaaf 1985; Chow & Wang 1986)

**Sources**: [Chicone 2006](https://doi.org/10.1007/0-387-35794-7), *Ordinary Differential Equations with Applications*; [Teschl 2012](https://doi.org/10.1090/gsm/140), *Ordinary Differential Equations and Dynamical Systems*; [Schaaf 1985](https://doi.org/10.1515/crll.1985.363.96), *A class of Hamiltonian systems with increasing periods.*; [Chow & Wang 1986](https://doi.org/10.21136/cpm.1986.118260), *On the monotonicity of the period function of some second order equations*


### Planar Polar Lifts, Circle Degree, and Rotation Number Equivalences

`PaperLib.Analysis.PlanarHamiltonian.PlanarRotation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PlanarHamiltonian/PlanarRotation.lean) · 17 public theorems · 2 definitions · 357 lines

Flags: 1 formalization caveat

Reusable planar winding theory for continuous and `C¹` curves `γ : ℝ → ℝ × ℝ` avoiding a point `S : ℝ × ℝ`:

- Normalization onto `Circle`: `ODE.unitCircleOfProd` and periodic loop `ODE.periodCircleLoop`.
- Global continuous polar angle lift `θ : ℝ → ℝ`: `ODE.exists_polarLift`, exact derivative `ODE.hasDerivAt_polarLift`, and degree-controlled period shift `ODE.polarLift_add_period_eq`.
- Monotonicity from planar cross product and rotation-number equivalences: `ODE.polarLift_strictMono_of_cross_pos`, `ODE.polarLift_strictAnti_of_cross_neg`, `ODE.rotation_lt_nat_iff`, `ODE.rotation_eq_nat_iff`, `ODE.rotation_gt_nat_iff`, `ODE.rotation_anti_lt_nat_iff`, `ODE.rotation_anti_eq_nat_iff`, `ODE.rotation_anti_gt_nat_iff`, and `ODE.circleDegree_eq_of_coord_sign`.

**Main declarations**

- `ODE.unitCircleOfProd`, `ODE.unitCircleOfProd_zero`, `ODE.unitCircleOfProd_coe`, `ODE.continuousAt_unitCircleOfProd`, `ODE.exp_eq_unitCircleOfProd_iff`, `ODE.periodCircleLoop`, `ODE.exists_polarLift`, `ODE.hasDerivAt_polarLift`, `ODE.polarLift_add_period_eq`, `ODE.rotation_lt_nat_iff`, `ODE.rotation_eq_nat_iff`, `ODE.rotation_gt_nat_iff`, `ODE.rotation_anti_lt_nat_iff`, `ODE.rotation_anti_eq_nat_iff`, `ODE.rotation_anti_gt_nat_iff`, `ODE.polarLift_strictMono_of_cross_pos`, `ODE.polarLift_strictAnti_of_cross_neg`, `ODE.circleDegree_eq_of_coord_sign`.

**Literature-linked results**

- *theorem, close match* — Proves existence of continuous polar angle lifts, exact angular derivatives, and circle degree period shifts. (17 declarations; Świątek 1988; Wen 1995)

**Sources**: [Arnold 1988](https://doi.org/10.1007/978-1-4612-1037-5), *Geometrical Methods in the Theory of Ordinary Differential Equations*; [Hartman 2002](https://doi.org/10.1137/1.9780898719222), *Ordinary Differential Equations*; [Świątek 1988](https://doi.org/10.1007/bf01218263), *Rational rotation numbers for maps of the circle*; [Wen 1995](https://doi.org/10.1006/jdeq.1995.1106), *Curve Straightening Flow Deforms Closed Plane Curves with Nonzero Rotation Number to Circles*


### Positive-Orbit Time Map, Strict Monotonicity, Asymptotics, and Mode Counting

`PaperLib.Analysis.PlanarHamiltonian.PositiveTimeMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PlanarHamiltonian/PositiveTimeMap.lean) · 19 public theorems · 1 definitions · 1,229 lines

Unified theory of the positive-orbit period map `ODE.positiveOrbitTimeMap` around `c = |μ| ^ (1 / (q - 1))` for `U(x) = μ x² - (2 ε / (q + 1)) |x| ^ (q + 1)` across BOTH positive-orbit regimes simultaneously (`0 < μ * (1 - q)`, `0 < q`, `ε * |μ| = μ`):

- **Sublinear focusing**: `ε = +1, μ > 0, 0 < q < 1` (finite period limit `2π / ((1 - q) √μ)`).
- **Superlinear defocusing (Bidaut-Véron–Bouhar)**: `ε = -1, μ < 0, 1 < q` (limit `+∞`).

**Main declarations**

- **Positive-orbit time map**: `ODE.positiveOrbitTimeMap`, `ODE.positiveOrbitTimeMap_eq_integral_planarPotentialU`, `ODE.positiveOrbitTimeMap_eq_acp_integral`, `ODE.hasDerivAt_positiveOrbitTimeMap`, `ODE.deriv_positiveOrbitTimeMap_pos`, `ODE.continuousOn_positiveOrbitTimeMap`, `ODE.strictMonoOn_positiveOrbitTimeMap`.
- **Limits, images, modes, and witnesses**: `ODE.tendsto_positiveOrbitTimeMap_zero`, `ODE.tendsto_positiveOrbitTimeMap_zero_of_neg_one_one_lt`, `ODE.homoclinic_integral_eq`, `ODE.tendsto_positiveOrbitTimeMap_gamma_of_pos_one_lt_one`, `ODE.image_positiveOrbitTimeMap_of_pos_one_lt_one`, `ODE.existsUnique_positiveOrbitTimeMap_mode_of_pos_one_lt_one_iff`, `ODE.tendsto_positiveOrbitTimeMap_gamma_of_neg_one_one_lt`, `ODE.image_positiveOrbitTimeMap_of_neg_one_one_lt`, `ODE.existsUnique_positiveOrbitTimeMap_mode_of_neg_one_one_lt_iff`, `ODE.existsUnique_positiveOrbitTimeMap_mode_one_of_neg_one_one_lt_iff`, `ODE.exists_positiveOrbitTimeMap_mode_witnesses`.

**Literature-linked results**

- *theorem, close match* — Proves strict monotonicity, endpoint asymptotics, and mode-counting theorems for the positive-orbit period map. (19 declarations; Erbe & Tang 1997; Marcus & Bandle 1989)

**Sources**: [Chicone 2006](https://doi.org/10.1007/0-387-35794-7), *Ordinary Differential Equations with Applications*; [Verhulst 1996](https://doi.org/10.1007/978-3-642-61453-8), *Nonlinear Differential Equations and Dynamical Systems*; [Erbe & Tang 1997](https://doi.org/10.1006/jdeq.1997.3279), *Uniqueness Theorems for Positive Radial Solutions of Quasilinear Elliptic Equations in a Ball*; [Marcus & Bandle 1989](https://doi.org/10.1515/crll.1989.401.25), *The positive radial solutions of a class of semilinear elliptic equations.*


### Quadrature Inversion and Periodic Orbits

`PaperLib.Analysis.PlanarHamiltonian.Quadrature` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PlanarHamiltonian/Quadrature.lean) · 66 public theorems · 9 definitions · 1,376 lines

Constructive quadrature inversion and unconditional phase-shift uniqueness (without assuming `Q` is Lipschitz) for periodic orbits of scalar conservative Newton equations `w'' = Q (w)` with potential `U` satisfying `HasDerivAt U (-2 * Q x) x` (conserving `E = (w') ^ 2 + U (w)`). Divergent quadrature time and heteroclinic orbits are developed in the sibling module `PaperLib.Analysis.PlanarHamiltonian.Heteroclinic`.

**Main declarations**

- `ODE.energy_const_of_newton`: conservation of `(v' t) ^ 2 + U (v t)` for `v'' = Q (v)`.
- `ODE.quadratureTime`, `ODE.intervalIntegrable_inv_sqrt_right_turning`, `ODE.intervalIntegrable_inv_sqrt_two_turning`, `ODE.continuousOn_quadratureTime`, `ODE.hasDerivAt_quadratureTime`, `ODE.strictMonoOn_quadratureTime`, `ODE.quadratureTime_pos`, `ODE.quadratureTime_eq_add_of_pos_vel`.
- `ODE.quadratureInv`, `ODE.quadratureInv_quadratureTime`, `ODE.quadratureTime_quadratureInv`, `ODE.strictMonoOn_quadratureInv`, `ODE.continuousOn_quadratureInv`, `ODE.hasDerivAt_quadratureInv`.
- `ODE.asymmPeriodicSol`, `ODE.asymmPeriodicSolDeriv`, `ODE.asymmPeriodicSol_periodic`, `ODE.asymmPeriodicSol_least_period`, `ODE.asymmPeriodicSol_hasDerivAt`, `ODE.asymmPeriodicSol_unique_shift`.
- `ODE.symmPeriodicSol`, `ODE.symmPeriodicSolDeriv`, `ODE.symmPeriodicSol_add_half`, `ODE.symmPeriodicSol_periodic`, `ODE.symmPeriodicSol_neg`, `ODE.symmPeriodicSol_reflect`, `ODE.symmPeriodicSol_eq_zero_iff`, `ODE.symmPeriodicSol_least_period`, `ODE.symmPeriodicSol_hasDerivAt`, `ODE.symmPeriodicSol_unique_shift`.
- Witnesses: `ODE.harmonicOscillator_symm_witness`, `ODE.shiftedHarmonic_asymm_witness`.

**Literature-linked results**

- *theorem, close match* — Proves constructive quadrature inversion and unconditional phase-shift uniqueness for periodic Hamiltonian orbits. (66 declarations; Benci & Giannoni 1989; Villarini 1992)

**Sources**: [Arnold 1988](https://doi.org/10.1007/978-1-4612-1037-5), *Geometrical Methods in the Theory of Ordinary Differential Equations*; [Chicone 2006](https://doi.org/10.1007/0-387-35794-7), *Ordinary Differential Equations with Applications*; [Benci & Giannoni 1989](https://doi.org/10.1016/0022-0396(89)90167-8), *Periodic solutions of prescribed energy for a class of Hamiltonian systems with singular potentials*; [Villarini 1992](https://doi.org/10.1016/0362-546x(92)90222-z), *Regularity properties of the period function near a center of a planar vector field*


### Sabatini's Integral Invariant and Polar Isochronicity for Liénard Systems

`PaperLib.Analysis.PlanarHamiltonian.SabatiniIsochronous` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PlanarHamiltonian/SabatiniIsochronous.lean) · 18 public theorems · 4 definitions · 371 lines

Reusable theory of classical planar Liénard systems $$x'(t) = y(t), \qquad y'(t) = -g(x(t)) - f(x(t))\,y(t),$$ centers and isochronous centers at the origin, Sabatini's integral invariant $$\Phi_{f,g}(z) = \left(\int_0^z s\,f(s)\,ds\right)^2 - z^3\bigl(g(z) - g'(0)\,z\bigr)$$ (Sabatini 1999, *J. Differential Equations* 152, 467–487), and polar-coordinate isochronicity for linear-damping cubic-restoring systems on the Sabatini zero-invariant locus, proved under standard Lean axioms.

**Main declarations**

- **Liénard solutions, centers, and isochronous centers**: `ODE.IsLienardSystemSol`, `ODE.isLienardSystemSol_def`, `ODE.isLienardSystemSol_iff`, `ODE.IsLienardSystemSol.hasDerivAt_x`, `ODE.IsLienardSystemSol.hasDerivAt_y`, `ODE.IsLienardSystemSol.continuous_x`, `ODE.IsLienardSystemSol.continuous_y`, `ODE.IsLienardCenter`, `ODE.isLienardCenter_def`, `ODE.isLienardCenter_iff`, `ODE.IsLienardIsochronousCenter`, `ODE.isLienardIsochronousCenter_def`, `ODE.isLienardIsochronousCenter_iff`, `ODE.IsLienardIsochronousCenter.isLienardCenter`.
- **Sabatini's integral invariant**: `ODE.sabatiniInvariant`, `ODE.sabatiniInvariant_def`, `ODE.sabatiniInvariant_apply`, `ODE.sabatiniInvariant_zero`, `ODE.sabatiniInvariant_of_f_zero`.
- **Polar-coordinate isochronicity**: `ODE.isLienardIsochronousCenter_linearDamping_cubicRestoring`.
- **Base case and hypothesis-sharpness witnesses**: `ODE.isLienardIsochronousCenter_harmonic_witness`, `ODE.sabatiniInvariant_nonOdd_focus_witness`.

**Literature-linked results**

- *theorem, exact match* — Proves Sabatini's integral invariant criterion and polar-coordinate characterization of isochronous Lienard systems. (18 declarations; Sabatini 1999)

**Sources**: [Dumortier, Llibre & Artés 2006](https://doi.org/10.1007/978-3-540-32902-2), *Qualitative Theory of Planar Differential Systems*; [Chicone 2006](https://doi.org/10.1007/0-387-35794-7), *Ordinary Differential Equations with Applications*; [Sabatini 1999](https://doi.org/10.1006/jdeq.1998.3520), *On the Period Function of Liénard Systems*; [Chavarriga & Sabatini 1999](https://doi.org/10.1007/bf02969404), *A survey of isochronous centers*


### Schaaf's Monotonicity Criterion for Hamiltonian Period Functions

`PaperLib.Analysis.PlanarHamiltonian.SchaafPeriod` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PlanarHamiltonian/SchaafPeriod.lean) · 13 public theorems · 1 definitions · 675 lines

Reusable theory of Schaaf's fourth-order condition (Schaaf 1985, *J. Reine Angew. Math.* 363, 96–146) for strict monotonicity of the period function of a `C⁴` scalar Hamiltonian system `(1 / 2) * (v') ^ 2 + W v = E` around a nondegenerate center `v₀`, proved via a direct derivative-comparison bridge to Chicone's third-order criterion under standard Lean axioms.

**Main declarations**

- **Schaaf's fourth-order invariant**: `ODE.schaafQuantity`, `ODE.schaafQuantity_def`, `ODE.schaafQuantity_apply`.
- **Schaaf-to-Chicone numerator bridge**: `ODE.chiconeNumerator_pos_of_schaaf_pos`, `ODE.chiconeNumerator_neg_of_schaaf_neg`.
- **Schaaf's period monotonicity theorems**: `ODE.schaaf_hasDerivAt_pos`, `ODE.schaaf_strictMonoOn`, `ODE.schaaf_hasDerivAt_neg`, `ODE.schaaf_strictAntiOn`, `ODE.schaaf_hasDerivAt_pos_shifted`, `ODE.schaaf_strictMonoOn_shifted`.
- **Non-vacuity and sharpness witnesses**: `ODE.schaaf_exponential_witness`, `ODE.schaaf_harmonic_zero_witness`, `ODE.schaaf_quartic_neg_witness`.

**Literature-linked results**

- *theorem, exact match* — Proves Schaaf's fourth-order criterion for strict monotonicity of Hamiltonian period functions via Chicone's invariant. (13 declarations; Schaaf 1985; Chicone 1987)

**Sources**: [Chicone 2006](https://doi.org/10.1007/0-387-35794-7), *Ordinary Differential Equations with Applications*; [Guckenheimer & Holmes 1983](https://doi.org/10.1007/978-1-4612-1140-2), *Nonlinear Oscillations, Dynamical Systems, and Bifurcations of Vector Fields*; [Schaaf 1985](https://doi.org/10.1515/crll.1985.363.96), *A class of Hamiltonian systems with increasing periods.*; [Chicone 1987](https://doi.org/10.1016/0022-0396(87)90122-7), *The monotonicity of the period function for planar Hamiltonian vector fields*


### Separable Planar Hamiltonian Period Maps, Schaaf's Criterion, and Periodic Orbits

`PaperLib.Analysis.PlanarHamiltonian.SeparablePeriod` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PlanarHamiltonian/SeparablePeriod.lean) · 55 public theorems · 6 definitions · 1,474 lines

Flags: 1 formalization caveat

Reusable theory for separable planar Hamiltonian systems `x' = -s * G'(y)`, `y' = s * F'(x)` (`s ∈ {-1, 1}`) with energy `F(x) + G(y) = E` around a center `(x₀, y₀)`: periodic quadrature `ODE.separablePeriod`, exact energy derivative `ODE.separablePeriodDeriv`, small-oscillation limit `ODE.tendsto_separablePeriod_zero`, Schaaf's fourth-order monotonicity criterion, explicit periodic orbits with least period and `TauCeti.flowOfLipschitz` bridge, degree/rotation-number characterization, and harmonic, pendulum, and logistic witnesses.

**Main declarations**

- `ODE.separablePeriod`, `ODE.separablePeriodDeriv`, `ODE.separablePeriod_pos`, `ODE.hasDerivAt_separablePeriod`, `ODE.tendsto_separablePeriod_zero`, `ODE.separablePeriod_hasDerivAt_pos`, `ODE.separablePeriod_strictMonoOn`, `ODE.separablePeriod_hasDerivAt_neg`, `ODE.separablePeriod_strictAntiOn`, `ODE.separablePeriod_strictMonoOn_shifted`, `ODE.isHamiltonianWell_of_deriv2_pos`, `ODE.schaaf_chiconeNumerator_pos`, `ODE.schaaf_chiconeNumerator_neg`, `ODE.schaaf_separablePeriod_strictMonoOn`.
- `ODE.separableAngleTime`, `ODE.separableAngleInv`, `ODE.separableOrbitAngle`, `ODE.separablePeriodicOrbit`, `ODE.hasDerivAt_separablePeriodicOrbit`, `ODE.separablePeriodicOrbit_periodic`, `ODE.separablePeriodicOrbit_least_period`, `ODE.separablePeriodicOrbit_eq_flowOfLipschitz`, `ODE.separablePeriodicOrbit_polarLift_rotation`, `ODE.separablePeriod_harmonicOscillator`, `ODE.separablePeriod_pendulum_strictMonoOn`, `ODE.separablePeriod_logistic_strictMonoOn`.

**Literature-linked results**

- *theorem, close match* — Proves period differentiability, small-oscillation limits, Schaaf monotonicity, and explicit periodic orbits for separable systems. (55 declarations; Gavrilov 1997; Schaaf 1985)

**Sources**: [Chicone 2006](https://doi.org/10.1007/0-387-35794-7), *Ordinary Differential Equations with Applications*; [Arnold 1988](https://doi.org/10.1007/978-1-4612-1037-5), *Geometrical Methods in the Theory of Ordinary Differential Equations*; [Gavrilov 1997](https://doi.org/10.1088/0951-7715/10/2/008), *Isochronicity of plane polynomial Hamiltonian systems*; [Cima, Mañosas & Villadelprat 1999](https://doi.org/10.1006/jdeq.1999.3635), *Isochronicity for Several Classes of Hamiltonian Systems*; [Schaaf 1985](https://doi.org/10.1515/crll.1985.363.96), *A class of Hamiltonian systems with increasing periods.*


### Turning-Point Inversion, Velocity-Parametrized Periods, and Integer Mode Classifications

`PaperLib.Analysis.PlanarHamiltonian.SymmetricModes` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PlanarHamiltonian/SymmetricModes.lean) · 58 public theorems · 0 definitions · 988 lines

Companion module to `PaperLib.Analysis.PlanarHamiltonian.SymmetricTimeMap` establishing:

1. Smooth turning-point inversion `s ↦ signChangingTurningPoint μ ε q s` across all four potential-well geometries (`Ioi 0 → Ioi 0`, `Ioi 0 → Ioi x_*`, and `Ioo 0 γ → Ioo 0 c`).
2. Full `StrictMonoOn`/`StrictAntiOn`, `ContinuousOn`, endpoint limits, and exact range theorems for the velocity-parametrized period map `ODE.signChangingPeriodByVelocity` across all six sign-changing regimes of `x' = y`, `y' = -μ x + ε x |x|^{q - 1}`.
3. Exact `∃!` integer-mode `2π / k` equivalence theorems for both `ODE.signChangingTimeMap` and `ODE.signChangingPeriodByVelocity`, including the `k = 1` bifurcation threshold `1 < μ` in the focusing regimes (`ε = 1`).

**Main declarations**

- **Turning-point inversions**: `ODE.turningPoint_neg_one_nonneg`, `ODE.turningPoint_neg_one_of_one_lt_neg`, `ODE.turningPoint_pos_one_of_one_lt`, `ODE.turningPoint_neg_one_of_lt_one_neg`, `ODE.turningPoint_pos_one_of_lt_one`.
- **Regime 1 (`ε = -1, 1 < q, 0 ≤ μ`)**: `ODE.existsUnique_signChangingTimeMap_neg_one_eq_two_pi_div_of_one_lt_pos`, `ODE.existsUnique_signChangingTimeMap_zero_neg_one_eq_two_pi_div_of_one_lt`, `ODE.strictAntiOn_signChangingPeriodByVelocity_neg_one_of_one_lt_nonneg`, `ODE.continuousOn_signChangingPeriodByVelocity_neg_one_of_one_lt_nonneg`, `ODE.image_signChangingPeriodByVelocity_neg_one_of_one_lt_pos`, `ODE.image_signChangingPeriodByVelocity_zero_neg_one_of_one_lt`, `ODE.existsUnique_signChangingPeriodByVelocity_neg_one_eq_two_pi_div_of_one_lt_pos`, `ODE.existsUnique_signChangingPeriodByVelocity_zero_neg_one_eq_two_pi_div_of_one_lt`.
- **Regime 2 (`ε = -1, 1 < q, μ < 0`)**: `ODE.existsUnique_signChangingTimeMap_neg_one_eq_two_pi_div_of_one_lt_neg`, `ODE.strictAntiOn_signChangingPeriodByVelocity_neg_one_of_one_lt_neg`, `ODE.continuousOn_signChangingPeriodByVelocity_neg_one_of_one_lt_neg`, `ODE.image_signChangingPeriodByVelocity_neg_one_of_one_lt_neg`, `ODE.existsUnique_signChangingPeriodByVelocity_neg_one_eq_two_pi_div_of_one_lt_neg`.
- **Regime 3 (`ε = 1, 1 < q, 0 < μ`)**: `ODE.existsUnique_signChangingTimeMap_pos_one_eq_two_pi_div_of_one_lt`, `ODE.strictMonoOn_signChangingPeriodByVelocity_pos_one_of_one_lt`, `ODE.continuousOn_signChangingPeriodByVelocity_pos_one_of_one_lt`, `ODE.image_signChangingPeriodByVelocity_pos_one_of_one_lt`, `ODE.existsUnique_signChangingPeriodByVelocity_pos_one_eq_two_pi_div_of_one_lt`, `ODE.existsUnique_signChangingPeriodByVelocity_pos_one_eq_two_pi_of_one_lt`.
- **Regime 4 (`ε = -1, 0 < q < 1, 0 ≤ μ`)**: `ODE.existsUnique_signChangingTimeMap_neg_one_eq_two_pi_div_of_lt_one_pos`, `ODE.existsUnique_signChangingTimeMap_zero_neg_one_eq_two_pi_div_of_lt_one`, `ODE.strictMonoOn_signChangingPeriodByVelocity_neg_one_of_lt_one_nonneg`, `ODE.continuousOn_signChangingPeriodByVelocity_neg_one_of_lt_one_nonneg`, `ODE.image_signChangingPeriodByVelocity_neg_one_of_lt_one_pos`, `ODE.image_signChangingPeriodByVelocity_zero_neg_one_of_lt_one`, `ODE.existsUnique_signChangingPeriodByVelocity_neg_one_eq_two_pi_div_of_lt_one_pos`, `ODE.existsUnique_signChangingPeriodByVelocity_zero_neg_one_eq_two_pi_div_of_lt_one`.
- **Regime 5 (`ε = -1, 0 < q < 1, μ < 0`)**: `ODE.existsUnique_signChangingTimeMap_neg_one_eq_two_pi_div_of_lt_one_neg`, `ODE.strictMonoOn_signChangingPeriodByVelocity_neg_one_of_lt_one_neg`, `ODE.continuousOn_signChangingPeriodByVelocity_neg_one_of_lt_one_neg`, `ODE.image_signChangingPeriodByVelocity_neg_one_of_lt_one_neg`, `ODE.existsUnique_signChangingPeriodByVelocity_neg_one_eq_two_pi_div_of_lt_one_neg`.
- **Regime 6 (`ε = 1, 0 < q < 1, 0 < μ`)**: `ODE.existsUnique_signChangingTimeMap_pos_one_eq_two_pi_div_of_lt_one`, `ODE.exists_nat_mode_pos_one_of_lt_one_iff`, `ODE.strictAntiOn_signChangingPeriodByVelocity_pos_one_of_lt_one`, `ODE.continuousOn_signChangingPeriodByVelocity_pos_one_of_lt_one`, `ODE.image_signChangingPeriodByVelocity_pos_one_of_lt_one`, `ODE.existsUnique_signChangingPeriodByVelocity_pos_one_eq_two_pi_div_of_lt_one`, `ODE.exists_mode_signChangingPeriodByVelocity_pos_one_of_lt_one_iff`.

**Literature-linked results**

- *theorem, close match* — Proves smooth turning-point inversion, velocity-parametrized period monotonicity, and integer-mode classifications across symmetric regimes. (58 declarations; Gasull, Guillamon & Villadelprat 2004; Villadelprat 2007)

**Sources**: [Dumortier, Llibre & Artés 2006](https://doi.org/10.1007/978-3-540-32902-2), *Qualitative Theory of Planar Differential Systems*; [Verhulst 1996](https://doi.org/10.1007/978-3-642-61453-8), *Nonlinear Differential Equations and Dynamical Systems*; [Gasull, Guillamon & Villadelprat 2004](https://doi.org/10.1007/bf02970864), *The period function for second-order quadratic ODEs is monotone*; [Villadelprat 2007](https://doi.org/10.1090/s0002-9939-07-08749-7), *On the reversible quadratic centers with monotonic period function*


### Symmetric Time Map and Huentutripay–Jazar–Véron Regime Analysis

`PaperLib.Analysis.PlanarHamiltonian.SymmetricTimeMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PlanarHamiltonian/SymmetricTimeMap.lean) · 72 public theorems · 6 definitions · 1,468 lines

Canonical turning-point, rescaled quarter-period integral, Beta-integral endpoint evaluation, Huentutripay–Jazar–Véron strict monotonicity, continuity, exact asymptotic limits, and exact range theorems across all six sign-changing regimes of the planar Hamiltonian system `x' = y`, `y' = -μ x + ε x |x|^{q - 1}`. Turning-point inversion, velocity-parametrized period corollaries (`signChangingPeriodByVelocity`), and integer-mode `2π / k` classifications live in `PaperLib.Analysis.PlanarHamiltonian.SymmetricModes`.

**Main declarations**

- **Canonical definitions**: `ODE.IsSignChangingTurningPoint`, `ODE.signChangingTurningPoint`, `ODE.signChangingKernel`, `ODE.signChangingIntegrand`, `ODE.signChangingTimeMap`, `ODE.signChangingPeriodByVelocity`, `ODE.signChangingTimeMap_eq_rescaled`, `ODE.signChangingTimeMap_eq_kernel_integral`.
- **Beta integral anchors**: `ODE.intervalIntegrable_inv_sqrt_one_sub_sq`, `ODE.four_mul_integral_inv_sqrt_one_sub_sq`, `ODE.signChangingKernel_planarZeroIntercept_pos_one`, `ODE.intervalIntegrable_inv_sqrt_signChangingKernel_zeroIntercept`, `ODE.signChangingTimeMap_planarZeroIntercept`.
- **Huentutripay–Jazar–Véron monotonicity & core theory**: `ODE.intervalIntegrable_inv_sqrt_kernel_of_lowerBound`, `ODE.intervalIntegrable_signChangingIntegrand_of_lowerBound`, `ODE.signChangingTimeMap_pos_of_lowerBound`, `ODE.signChangingTimeMap_le_of_lowerBound`, `ODE.signChangingTimeMap_lt_of_mul_sub_one_neg`, `ODE.signChangingTimeMap_lt_of_mul_sub_one_pos`, `ODE.continuousOn_signChangingTimeMap_of_local_lowerBound`, `ODE.signChangingTimeMap_zero_neg_one_scaling`.
- **Six sign-changing regimes** (integrability, `StrictMonoOn`/`StrictAntiOn`, `ContinuousOn`, both endpoint limits, and exact image of `signChangingTimeMap`): (1) `ε = -1, 1 < q, 0 ≤ μ`; (2) `ε = -1, 1 < q, μ < 0`; (3) `ε = 1, 1 < q, 0 < μ`; (4) `ε = -1, -1 < q < 1, 0 ≤ μ`; (5) `ε = -1, 0 < q < 1, μ < 0`; (6) `ε = 1, -1 < q < 1, 0 < μ`.
- **Witnesses**: `ODE.exists_isSignChangingTurningPoint_witnesses`.

**Literature-linked results**

- *theorem, close match* — Establishes monotonicity, continuity, and asymptotic range of the symmetric time map across sign-changing regimes. (72 declarations; Gasull, Guillamon & Villadelprat 2004; Zhao 2005)

**Sources**: [Chicone 2006](https://doi.org/10.1007/0-387-35794-7), *Ordinary Differential Equations with Applications*; [Teschl 2012](https://doi.org/10.1090/gsm/140), *Ordinary Differential Equations and Dynamical Systems*; [Gasull, Guillamon, Mañosa & Mañosas 1997](https://doi.org/10.1006/jdeq.1997.3296), *The Period Function for Hamiltonian Systems with Homogeneous Nonlinearities*; [Zhao 2005](https://doi.org/10.3934/dcds.2005.13.795), *On the monotonicity of the period function of a quadratic system*; [Gasull, Guillamon & Villadelprat 2004](https://doi.org/10.1007/bf02970864), *The period function for second-order quadratic ODEs is monotone*


### Positive Potential Wells, Turning Branches, and ACP / Bidaut-Véron–Bouhar Convexity

`PaperLib.Analysis.PlanarHamiltonian.TurningBranch` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PlanarHamiltonian/TurningBranch.lean) · 97 public theorems · 13 definitions · 1,304 lines

Flags: 2 formalization caveats

Unified theory of positive potential wells around `c = |μ| ^ (1 / (q - 1))`, turning-point branches `y(s) < c < z(s)`, and the fourth-order convexity method of Aronson–Crandall–Peletier and Bidaut-Véron–Bouhar for `U(x) = μ x² - (2 ε / (q + 1)) |x| ^ (q + 1)` across BOTH positive-orbit regimes simultaneously (`0 < μ * (1 - q)`, `0 < q`, `ε * |μ| = μ`):

- **Sublinear focusing**: `ε = +1, μ > 0, 0 < q < 1`.
- **Superlinear defocusing (Bidaut-Véron–Bouhar)**: `ε = -1, μ < 0, 1 < q`.

**Main declarations**

- **Energy offset & derivatives**: `ODE.positiveEnergyOffset`, `ODE.planarPotentialUDeriv1`, `ODE.planarPotentialUDeriv2`, `ODE.planarPotentialUDeriv3`, `ODE.planarPotentialUDeriv4`, `ODE.planarInflectionPoint` with `_def`/`_apply`, `HasDerivAt` chains, signs, and monotonicity.
- **Turning branches**: `ODE.IsTurningBranchPair`, `ODE.lowerTurningBranch`, `ODE.upperTurningBranch`, `ODE.turningBranchSecondDeriv`, uniqueness, strict monotonicity, endpoint limits, `C²` regularity, explicit first/second derivatives, and Taylor limits at `0⁺`.
- **ACP / Bidaut-Véron–Bouhar 4th-order convexity**: `ODE.acpConvexityF`, `ODE.acpConvexityH`, `ODE.acpConvexityK`, `ODE.turningBranchSecondDeriv_add_const_eq` (with exact factor `3`), `ODE.turningBranchSecondDeriv_add_untripled_ne`, `ODE.counterexample_turningBranchSecondDeriv_untripled`, `ODE.acpConvexityF_pos`, `ODE.acp_secondDeriv_ineq`, `ODE.turningBranchSecondDeriv_sub_pos`, `ODE.strictMonoOn_turningBranchDerivDiff`, and `ODE.exists_isTurningBranchPair_witnesses`.

**Literature-linked results**

- *theorem, close match* — Proves fourth-order convexity bounds and strict monotonicity along lower and upper turning-point branches. (97 declarations; Erbe & Tang 1997; Marcus & Bandle 1989)

**Sources**: [Hartman 2002](https://doi.org/10.1137/1.9780898719222), *Ordinary Differential Equations*; [Chicone 2006](https://doi.org/10.1007/0-387-35794-7), *Ordinary Differential Equations with Applications*; [Erbe & Tang 1997](https://doi.org/10.1006/jdeq.1997.3279), *Uniqueness Theorems for Positive Radial Solutions of Quasilinear Elliptic Equations in a Ball*; [Chow & Wang 1986](https://doi.org/10.21136/cpm.1986.118260), *On the monotonicity of the period function of some second order equations*; [Marcus & Bandle 1989](https://doi.org/10.1515/crll.1989.401.25), *The positive radial solutions of a class of semilinear elliptic equations.*


