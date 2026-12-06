# Dyadic Turbulence

Area `PaperLib.Analysis.DyadicTurbulence` of DeepMind's PaperLib: 9 modules, 97 public theorems, 27 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BarbatoMorandinRomito` | 3 | Barbato–Morandin–Romito Instantaneous Smoothness Theorem |
| `Basic` | 41 | Viscous Desnyansky–Novikov Dyadic Shell System and Leray–Hopf Solutions |
| `Cheskidov` | 3 | Cheskidov's Supercritical Finite-Time Blowup Theorem and Scaling-Critical Sharpness |
| `CheskidovFunctional` | 16 | Truncated Functional Estimates and Riccati Blowup for Dyadic Cascades |
| `FilonovUniqueness` | 2 | Filonov's Sub-Self-Similar Leray–Hopf Uniqueness Theorem |
| `InvariantBarrier` | 3 | Mode-by-Mode Invariant Critical-to-Superexponential Barrier |
| `InvariantDampingRegion` | 10 | Invariant Nonlinear Damping Region and Supercritical Decay |
| `TailEnergy` | 5 | Tail Energy Bounds and Kolmogorov-Scale $L^3$ Integrability for Dyadic Leray–Hopf Solutions |
| `UnforcedGalerkin` | 14 | Global Unforced Galerkin Trajectories and Subsequential Leray–Hopf Limits |

### Barbato–Morandin–Romito Instantaneous Smoothness Theorem

`PaperLib.Analysis.DyadicTurbulence.BarbatoMorandinRomito` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DyadicTurbulence/BarbatoMorandinRomito.lean) · 3 public theorems · 0 definitions · 438 lines

This module proves the Barbato–Morandin–Romito instantaneous smoothness theorem (Barbato–Morandin–Romito 2011, *Nonlinearity* 24, 3083–3097, Theorem 1.1) from standard Lean axioms: for the unforced octave dyadic shell system ($\lambda = 2$, $2 < \beta \le \frac{5}{2}$) with nonnegative initial data $\{a_{n+1}\} \in \ell^2$, there exists a global nonnegative Leray–Hopf trajectory $u$ satisfying super-polynomial rapid decay $u_{n+1}(t) = O(2^{-\gamma(n + 1)})$ as $n \to \infty$ for every $\gamma \in \mathbb{R}$ and every positive time $t > 0$, together with uniform fixed-horizon envelopes and instantaneous $H^s$ Sobolev summability for all $s \in \mathbb{R}$.

**Main declarations**

- `DyadicModel.barbatoMorandinRomito_exists_smooth_lerayHopfSolution`
- `DyadicModel.barbatoMorandinRomito_exists_smooth_on`
- `DyadicModel.barbatoMorandinRomito_summable_sobolev`

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for Barbato-Morandin-Romito instantaneous smoothness for supercritical dyadic shell models. (3 declarations; Barbato, Morandin & Romito 2011; Barbato, Flandoli & Morandin 2010)

**Sources**: [Barbato, Morandin & Romito 2011](https://doi.org/10.1088/0951-7715/24/11/004), *Smooth solutions for the dyadic model*; [Barbato, Flandoli & Morandin 2010](https://doi.org/10.1090/s0002-9947-2010-05302-4), *Energy dissipation and self-similar solutions for an unforced inviscid dyadic model*; [Temam 1997](https://doi.org/10.1007/978-1-4612-0645-3), *Infinite-Dimensional Dynamical Systems in Mechanics and Physics*; [Constantin & Foias 1988](https://doi.org/10.7208/chicago/9780226764320.001.0001), *Navier-Stokes Equations*


### Viscous Desnyansky–Novikov Dyadic Shell System and Leray–Hopf Solutions

`PaperLib.Analysis.DyadicTurbulence.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DyadicTurbulence/Basic.lean) · 41 public theorems · 5 definitions · 949 lines

This module develops the foundational theory (under standard Lean axioms) of the viscous Desnyansky–Novikov dyadic shell model of fluid turbulence on $[0, T]$:

1. **Interval Sobolev space $W_2^1(0, T)$ and $W_1^1$ integration by parts**: characterization `DyadicModel.MemW21` via $L^2((0, T])$ weak derivatives, continuity on $[0, T]$, vector-space closure, classical-$C^1$ criterion, and the Fubini $W_1^1$ product and quadratic rules.
2. **Dyadic integral solutions and Leray–Hopf energy inequality**: 1-based shell indexing ($u_0 \equiv 0$ on $[0, T]$), vector-field right-hand side `DyadicModel.dyadicRhs`, admissible data `DyadicModel.HasDyadicData`, integral solutions `DyadicModel.IsDyadicSolution`, Leray–Hopf solutions `DyadicModel.IsLerayHopfSolution`, mode-wise kinetic energy balance, and absolute-summability guards for both sides of the Leray–Hopf energy inequality.
3. **Duhamel integrating-factor formula, forward positivity, and standard Lean axioms base/obstruction cases**: explicit integrating-factor representation for unforced shells, forward nonnegativity conservation, global zero-data Leray–Hopf uniqueness across all $\beta \in \mathbb{R}$, boundary-condition obstructions, and a stationary forced Leray–Hopf witness.

**Main declarations**

- `DyadicModel.MemW21`, `DyadicModel.MemW21.continuousOn`, `DyadicModel.MemW21.const`, `DyadicModel.MemW21.neg`, `DyadicModel.MemW21.add`, `DyadicModel.MemW21.sub`, `DyadicModel.MemW21.smul`, `DyadicModel.MemW21.of_continuousOn_hasDerivAt`
- `DyadicModel.integral_mul_add_mul_of_eq_integral`, `DyadicModel.sq_sub_sq_eq_two_mul_integral`
- `DyadicModel.dyadicRhs`, `DyadicModel.HasDyadicData`, `DyadicModel.IsDyadicSolution`, `DyadicModel.IsLerayHopfSolution`, `DyadicModel.IsDyadicSolution.energy_mode_identity`, `DyadicModel.summable_lerayHopf_lhs`, `DyadicModel.summable_lerayHopf_rhs`
- `DyadicModel.dyadic_positivity_formula`, `DyadicModel.dyadic_nonneg_of_initial_nonneg`, `DyadicModel.dyadic_nonneg_all`
- `DyadicModel.isLerayHopfSolution_zero`, `DyadicModel.zero_data_lerayHopf_unique`, `DyadicModel.not_isDyadicSolution_of_mode_zero_ne_zero`, `DyadicModel.exists_stationary_forced_lerayHopfSolution`

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for viscous Desnyansky-Novikov dyadic shell equations and Leray-Hopf solutions. (41 declarations; Katz & Pavlović 2004; Waleffe 2006; Barbato, Flandoli & Morandin 2010)

**Sources**: [Katz & Pavlović 2004](https://doi.org/10.1090/s0002-9947-04-03532-9), *Finite time blow-up for a dyadic model of the Euler equations*; [Waleffe 2006](https://doi.org/10.1090/s0002-9939-06-08293-1), *On some dyadic models of the Euler equations*; [Barbato, Flandoli & Morandin 2010](https://doi.org/10.1090/s0002-9947-2010-05302-4), *Energy dissipation and self-similar solutions for an unforced inviscid dyadic model*; [Constantin & Foias 1988](https://doi.org/10.7208/chicago/9780226764320.001.0001), *Navier-Stokes Equations*; [Galdi 1994](https://doi.org/10.1007/978-1-4757-3866-7), *An Introduction to the Mathematical Theory of the Navier-Stokes Equations*


### Cheskidov's Supercritical Finite-Time Blowup Theorem and Scaling-Critical Sharpness

`PaperLib.Analysis.DyadicTurbulence.Cheskidov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DyadicTurbulence/Cheskidov.lean) · 3 public theorems · 0 definitions · 1,089 lines

This module proves Cheskidov's supercritical finite-time blowup theorem for the Katz–Pavlović / Obukhov dyadic shell cascade, together with the unconditional mode-$1$ blowup corollary and the scaling-critical sharpness theorem at and above $\varepsilon = 1 - \frac{2}{\beta}$.

**Main declarations**

- `DyadicModel.cheskidov_blowup_of_large_weighted_data`: Cheskidov's subcritical large-data blowup theorem for $\lambda > 1$, $\beta > 3$, and $0 < \varepsilon < 1 - \frac{2}{\beta}$.
- `DyadicModel.cheskidov_mode_one_blowup`: unconditional mode-$1$ blowup corollary valid for all $\varepsilon > 0$.
- `DyadicModel.cheskidov_critical_sharpness`: scaling-critical sharpness for every $\varepsilon \ge 1 - \frac{2}{\beta}$ and $M \in \mathbb{R}$, exhibiting finitely supported initial data with arbitrarily large $H^{\beta \varepsilon}$ norm whose solutions have finite $\mathcal{I}_{\lambda, (\varepsilon + 1/3)\beta, T}(u) < \infty$ on every horizon $T \ge 0$.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for Cheskidov finite-time blowup and scaling-critical sharpness in dyadic turbulence. (3 declarations; Cheskidov 2008; Cheskidov, Friedlander & Pavlović 2007)

**Sources**: [Cheskidov 2008](https://doi.org/10.1090/s0002-9947-08-04494-2), *Blow-up in finite time for the dyadic model of the Navier-Stokes equations*; [Cheskidov, Friedlander & Pavlović 2007](https://doi.org/10.1063/1.2395917), *Inviscid dyadic model of turbulence: The fixed point and Onsager’s conjecture*; [Constantin & Foias 1988](https://doi.org/10.7208/chicago/9780226764320.001.0001), *Navier-Stokes Equations*; [Temam 1997](https://doi.org/10.1007/978-1-4612-0645-3), *Infinite-Dimensional Dynamical Systems in Mechanics and Physics*


### Truncated Functional Estimates and Riccati Blowup for Dyadic Cascades

`PaperLib.Analysis.DyadicTurbulence.CheskidovFunctional` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DyadicTurbulence/CheskidovFunctional.lean) · 16 public theorems · 2 definitions · 995 lines

This module defines the extended-real weighted initial Sobolev norm functional $\mathcal{E}_{\lambda, s}(a)$ and space-time Besov–Sobolev integral $\mathcal{I}_{\lambda, \sigma, T}(u)$, proves the truncated linear shell-functional inequality with quadratic absorption of viscosity and forward transfer, establishes infinite-shell passage estimates under $\mathcal{I}_{\lambda, \sigma, T}(u) < \top$, and proves the nonlinear Riccati integral blowup lemma on $[0, 1]$.

**Main declarations**

- `DyadicModel.weightedInitialEnergy`: extended-real weighted initial Sobolev norm functional $\mathcal{E}_{\lambda, s}(a) = \sum_{n=0}^\infty \lambda^{2 s (n + 1)} a_{n+1}^2 \in [0, \infty]$.
- `DyadicModel.spaceTimeBesovIntegral`: extended-real space-time Besov–Sobolev functional $\mathcal{I}_{\lambda, \sigma, T}(u) = \int_{(0, T]} (\sum_{n=0}^\infty \lambda^{2\sigma(n + 1)} u_{n+1}(t)^2)^{3/2}\,dt \in [0, \infty]$.
- `DyadicModel.cheskidov_truncated_functional_ineq`: truncated linear shell-functional inequality with quadratic absorption of viscosity and forward transfer.
- `DyadicModel.tendsto_boundary_terms_zero`: vanishing of high-wavenumber truncation boundary terms under finite space-time Besov–Sobolev norm.
- `DyadicModel.riccati_integral_contradiction`: integral Riccati finite-time blowup lemma on $[0, 1]$.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for truncated weighted Sobolev functionals and Riccati blowup estimates for dyadic cascades. (16 declarations; Cheskidov 2008; Katz & Pavlović 2004)

**Sources**: [Cheskidov 2008](https://doi.org/10.1090/s0002-9947-08-04494-2), *Blow-up in finite time for the dyadic model of the Navier-Stokes equations*; [Katz & Pavlović 2004](https://doi.org/10.1090/s0002-9947-04-03532-9), *Finite time blow-up for a dyadic model of the Euler equations*; [Constantin & Foias 1988](https://doi.org/10.7208/chicago/9780226764320.001.0001), *Navier-Stokes Equations*; [Guckenheimer & Holmes 1983](https://doi.org/10.1007/978-1-4612-1140-2), *Nonlinear Oscillations, Dynamical Systems, and Bifurcations of Vector Fields*


### Filonov's Sub-Self-Similar Leray–Hopf Uniqueness Theorem

`PaperLib.Analysis.DyadicTurbulence.FilonovUniqueness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DyadicTurbulence/FilonovUniqueness.lean) · 2 public theorems · 1 definitions · 596 lines

This module proves Filonov's uniqueness theorem (Filonov 2017, *Trans. Amer. Math. Soc.* 369, 8663–8684, Theorem 1.2) under standard Lean axioms for unforced Leray–Hopf solutions of the viscous dyadic shell system in the supercritical regime $\beta > 2$ under the sub-self-similar initial decay condition $a_{n+1} = o(\lambda^{(2 - \beta)(n + 1)})$ as $n \to \infty$, together with its supercritical power-decay corollary $|a_{n+1}| \le C \lambda^{-\sigma(n + 1)}$ ($\sigma > \beta - 2$).

**Main declarations**

- `DyadicModel.filonov_lerayHopf_unique`
- `DyadicModel.filonov_lerayHopf_unique_of_power_decay`

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for Filonov sub-self-similar uniqueness for dyadic Leray-Hopf solutions. (2 declarations; Barbato, Morandin & Romito 2011; Barbato, Flandoli & Morandin 2010; Gesztesy & Mitrea 2009)

**Sources**: [Barbato, Morandin & Romito 2011](https://doi.org/10.1088/0951-7715/24/11/004), *Smooth solutions for the dyadic model*; [Barbato, Flandoli & Morandin 2010](https://doi.org/10.1090/s0002-9939-10-10318-9), *Uniqueness for a stochastic inviscid dyadic model*; [Gesztesy & Mitrea 2009](https://doi.org/10.1016/j.jde.2009.07.007), *Nonlocal Robin Laplacians and some remarks on a paper by Filonov on eigenvalue inequalities*; [Constantin & Foias 1988](https://doi.org/10.7208/chicago/9780226764320.001.0001), *Navier-Stokes Equations*; [Galdi 1994](https://doi.org/10.1007/978-1-4757-3866-7), *An Introduction to the Mathematical Theory of the Navier-Stokes Equations*


### Mode-by-Mode Invariant Critical-to-Superexponential Barrier

`PaperLib.Analysis.DyadicTurbulence.InvariantBarrier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DyadicTurbulence/InvariantBarrier.lean) · 3 public theorems · 0 definitions · 382 lines

This module (under standard Lean axioms) proves that whenever $\lambda > 1$, $\beta \ge 2$, and nonnegative unforced initial data $\{a_{n+1}\}$ vanishes above shell $J$ and satisfies the small scaling-critical bound $a_{n+1} \le \eta \lambda^{-(\beta - 2)(n + 1)}$ on shells $n < J$, the Duhamel positivity representation propagates:

1. the scaling-critical envelope $0 \le u_{n+1}(t) \le 2\eta \lambda^{-(\beta - 2)(n + 1)}$ on shells $n < J$;
2. the superexponential cutoff $0 \le u_{J + m + 1}(t) \le 2\eta \lambda^{-(\beta - 2) J - R(m + 1)}$ for all $m \in \mathbb{N}$; and
3. the global uniform decay $0 \le u_{n+1}(t) \le 2\eta \lambda^{(R - (\beta - 2)) J} \lambda^{-\gamma(n + 1)}$ for all $\gamma \le R$, $n \in \mathbb{N}$, and $t \in [0, T]$.

**Main declarations**

- `DyadicModel.dyadic_invariant_barrier_low`
- `DyadicModel.dyadic_invariant_barrier_high`
- `DyadicModel.dyadic_invariant_barrier`

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for mode-by-mode invariant critical-to-superexponential amplitude barriers. (3 declarations; Barbato, Morandin & Romito 2011; Cheskidov & Friedlander 2009)

**Sources**: [Barbato, Morandin & Romito 2011](https://doi.org/10.1088/0951-7715/24/11/004), *Smooth solutions for the dyadic model*; [Cheskidov & Friedlander 2009](https://doi.org/10.1016/j.physd.2009.01.011), *The vanishing viscosity limit for a dyadic model*; [Guckenheimer & Holmes 1983](https://doi.org/10.1007/978-1-4612-1140-2), *Nonlinear Oscillations, Dynamical Systems, and Bifurcations of Vector Fields*; [Temam 1997](https://doi.org/10.1007/978-1-4612-0645-3), *Infinite-Dimensional Dynamical Systems in Mechanics and Physics*


### Invariant Nonlinear Damping Region and Supercritical Decay

`PaperLib.Analysis.DyadicTurbulence.InvariantDampingRegion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DyadicTurbulence/InvariantDampingRegion.lean) · 10 public theorems · 9 definitions · 1,145 lines

This module formalizes the Barbato–Morandin–Romito nonlinear invariant damping region (Barbato–Morandin–Romito 2011, *Nonlinearity* 24, 3083–3097, Section 2) for the unforced octave dyadic shell system ($\lambda = 2$, $2 < \beta \le \frac{5}{2}$) with concrete rational barrier parameters and exact Bernstein polynomial positivity certificates:

1. **Invariant barrier curves and supercritical exponent**: lower curve `DyadicModel.bmrLowerCurve` with $C^1$ derivative `DyadicModel.bmrLowerCurveDeriv`, affine upper line `DyadicModel.bmrUpperLine`, and supercritical decay exponent `DyadicModel.bmrExponent` satisfying $\alpha(\beta) - (\beta - 2) \ge \frac{1}{240} > 0$.
2. **Forward invariance for finite-dimensional Galerkin trajectories**: theorem `DyadicModel.bmr_invariant_region_galerkin` proving that rescaled shell variables initialized below $\frac{1}{10}$ at a positive time $t_0 \ge 0$ remain bounded by $1$ on $[t_0, \infty)$ for all sufficiently large Galerkin dimensions $N$.
3. **Instantaneous supercritical decay for a global Leray–Hopf limit**: theorem `DyadicModel.exists_bmr_supercritical_lerayHopfSolution` combining low-enstrophy time slices, Galerkin forward invariance, and global subsequential compactness to produce a nonnegative Leray–Hopf trajectory bounded by $C_\tau \, 2^{-\alpha(\beta)(n + 1)}$ on $[\tau / 2, \infty)$ for every $\tau > 0$.

**Main declarations**

- `DyadicModel.bmrLowerCurve`, `DyadicModel.bmrLowerCurveDeriv`, `DyadicModel.bmrUpperLine`
- `DyadicModel.bmrExponent`
- `DyadicModel.bmrLowerCurve_nonneg`, `DyadicModel.hasDerivAt_bmrLowerCurve`, `DyadicModel.continuous_bmrLowerCurve`
- `DyadicModel.bmrExponent_properties`
- `DyadicModel.bmr_invariant_region_galerkin`
- `DyadicModel.exists_bmr_supercritical_lerayHopfSolution`

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for Barbato-Morandin-Romito invariant nonlinear damping regions and supercritical decay. (10 declarations; Barbato, Morandin & Romito 2011; Barbato, Flandoli & Morandin 2010)

**Sources**: [Barbato, Morandin & Romito 2011](https://doi.org/10.1088/0951-7715/24/11/004), *Smooth solutions for the dyadic model*; [Barbato, Flandoli & Morandin 2010](https://doi.org/10.1090/s0002-9947-2010-05302-4), *Energy dissipation and self-similar solutions for an unforced inviscid dyadic model*; [Guckenheimer & Holmes 1983](https://doi.org/10.1007/978-1-4612-1140-2), *Nonlinear Oscillations, Dynamical Systems, and Bifurcations of Vector Fields*; [Constantin & Foias 1988](https://doi.org/10.7208/chicago/9780226764320.001.0001), *Navier-Stokes Equations*


### Tail Energy Bounds and Kolmogorov-Scale $L^3$ Integrability for Dyadic Leray–Hopf Solutions

`PaperLib.Analysis.DyadicTurbulence.TailEnergy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DyadicTurbulence/TailEnergy.lean) · 5 public theorems · 4 definitions · 1,164 lines

This module establishes a priori tail-energy, one-sided shell amplitude, and Kolmogorov-scale $L^3(0, T)$ shell integral estimates under standard Lean axioms for unforced Leray–Hopf solutions of the viscous Desnyansky–Novikov dyadic shell system:

1. **Truncated tail energy inequality and universal one-sided lower bound**: subtracting the exact finite-prefix energy balance from the global Leray–Hopf energy inequality yields `DyadicModel.lerayHopf_tail_energy_le`, which combines with forward positivity conservation to prove `DyadicModel.lerayHopf_lower_bound_tail` and its asymptotic sub-self-similar specialization `DyadicModel.lerayHopf_eventually_lower_bound`.
2. **Uniform shell amplitude and Kolmogorov-scale $L^3(0, T)$ bounds**: uniform $\ell^2$ energy boundedness yields `DyadicModel.lerayHopf_mode_bound`, and a doubly-exponential sublinear iteration against $H^1$ dissipation proves `DyadicModel.lerayHopf_cube_integral_bound`.

**Main declarations**

- `DyadicModel.lerayHopf_tail_energy_le`
- `DyadicModel.lerayHopf_lower_bound_tail`
- `DyadicModel.lerayHopf_eventually_lower_bound`
- `DyadicModel.lerayHopf_mode_bound`
- `DyadicModel.lerayHopf_cube_integral_bound`

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for tail-energy bounds and Kolmogorov-scale L3 integrability for dyadic Leray-Hopf solutions. (5 declarations; Cheskidov, Friedlander & Pavlović 2007; Cheskidov & Friedlander 2009)

**Sources**: [Cheskidov, Friedlander & Pavlović 2007](https://doi.org/10.1063/1.2395917), *Inviscid dyadic model of turbulence: The fixed point and Onsager’s conjecture*; [Cheskidov & Friedlander 2009](https://doi.org/10.1016/j.physd.2009.01.011), *The vanishing viscosity limit for a dyadic model*; [Constantin & Foias 1988](https://doi.org/10.7208/chicago/9780226764320.001.0001), *Navier-Stokes Equations*; [Temam 1997](https://doi.org/10.1007/978-1-4612-0645-3), *Infinite-Dimensional Dynamical Systems in Mechanics and Physics*


### Global Unforced Galerkin Trajectories and Subsequential Leray–Hopf Limits

`PaperLib.Analysis.DyadicTurbulence.UnforcedGalerkin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DyadicTurbulence/UnforcedGalerkin.lean) · 14 public theorems · 6 definitions · 1,387 lines

Flags: 1 formalization caveat

This module constructs global-in-time finite-dimensional Galerkin approximations on $[0, \infty)$ for the unforced viscous Desnyansky–Novikov dyadic shell system and extracts a single global nonnegative Leray–Hopf trajectory across all finite horizons $[0, T]$ ($T \ge 0$):

1. **Unforced $N$-mode Galerkin vector field and shell extension**: coordinate vector field `DyadicModel.unforcedGalerkinField`, shell zero-extension `DyadicModel.unforcedGalerkinShell`, and global differentiable trajectories `DyadicModel.IsUnforcedGalerkinTrajectory` on $[0, \infty)$.
2. **A priori conservation, positivity, and $H^1$ time-slice selection**: exact kinetic-energy and enstrophy-dissipation balance `DyadicModel.IsUnforcedGalerkinTrajectory.energy_identity`, integrating-factor nonnegativity `DyadicModel.IsUnforcedGalerkinTrajectory.nonneg`, good low-$H^1$ time selection `DyadicModel.IsUnforcedGalerkinTrajectory.exists_good_h1_time`, and global ODE existence `DyadicModel.exists_unforcedGalerkinTrajectory` via radial energy cutoff.
3. **Global subsequential Leray–Hopf extraction**: countable-horizon Arzelà–Ascoli compactness `DyadicModel.exists_global_unforced_lerayHopf_subseq` yielding a single trajectory $u$ that is a Leray–Hopf solution on $[0, T]$ for every $T \ge 0$ and is the pointwise limit of a subsequence of Galerkin approximations at every $(k, t) \in \mathbb{N} \times [0, \infty)$.

**Main declarations**

- `DyadicModel.unforcedGalerkinField`, `DyadicModel.unforcedGalerkinShell`
- `DyadicModel.IsUnforcedGalerkinTrajectory`
- `DyadicModel.IsUnforcedGalerkinTrajectory.energy_identity`
- `DyadicModel.IsUnforcedGalerkinTrajectory.nonneg`
- `DyadicModel.IsUnforcedGalerkinTrajectory.exists_good_h1_time`
- `DyadicModel.exists_unforcedGalerkinTrajectory`
- `DyadicModel.exists_global_unforced_lerayHopf_subseq`

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for global unforced Galerkin trajectories and subsequential Leray-Hopf limits. (14 declarations; Cheskidov 2008; Waleffe 2006)

**Sources**: [Cheskidov 2008](https://doi.org/10.1090/s0002-9947-08-04494-2), *Blow-up in finite time for the dyadic model of the Navier-Stokes equations*; [Waleffe 2006](https://doi.org/10.1090/s0002-9939-06-08293-1), *On some dyadic models of the Euler equations*; [Girault & Raviart 1986](https://doi.org/10.1007/978-3-642-61623-5), *Finite Element Methods for Navier-Stokes Equations*; [Galdi 1994](https://doi.org/10.1007/978-1-4757-3866-7), *An Introduction to the Mathematical Theory of the Navier-Stokes Equations*


