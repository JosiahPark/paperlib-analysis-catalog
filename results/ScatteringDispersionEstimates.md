# Scattering Dispersion Estimates

Area `PaperLib.Analysis.ScatteringDispersionEstimates` of DeepMind's PaperLib: 16 modules, 415 public theorems, 39 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ChristKiselev` | 2 | Dyadic Mass Splitting and the Christ–Kiselev Retarded Integral Lemma |
| `DuhamelScattering/Basic` | 35 | Interaction-Profile Calculus, Isometric Scattering States, and $L^1$ Duhamel Scattering |
| `DuhamelScattering/Defs` | 38 | Inhomogeneous Duhamel Solutions, Interaction Profiles, and Scattering Predicates |
| `DuhamelScattering/Strichartz` | 11 | Strichartz-Driven Nonlinear and Free Schrödinger Duhamel Scattering |
| `DuhamelScattering/WaveProfile` | 22 | Inverse Duhamel Tail Wave Profiles and Resonant Non-Scattering Witnesses |
| `EndpointStrichartz` | 7 | Endpoint Strichartz Estimates at $r = \infty$ and Rescaled Schrödinger Evolutions |
| `MixedNormDuality` | 3 | Mixed-Norm Duality and Direct Homogeneous Strichartz Estimates |
| `OscillatoryPhase` | 14 | Non-Monotone First-Order and All-Order Van der Corput Bounds |
| `RetardedStrichartz` | 8 | Two-Pair Retarded Strichartz Estimates and Rescaled Schrödinger Evolutions |
| `Strichartz` | 40 | Strichartz Admissible Pairs, Abstract Dispersive `TT*` Bounds, and Schrödinger Estimates |
| `TopMixedDuality` | 1 | Mixed-Norm Duality at the $L^\infty$ Spatial Endpoint |
| `VanDerCorput` | 25 | Van der Corput Oscillatory Integral Bounds and 1D Dispersive Kernel Decay |
| `WaveOperator/CookMethod` | 16 | Cook's Method, Dispersive Remainder Bounds, and Wave-Convergence Witnesses |
| `WaveOperator/Defs` | 49 | Møller Wave Comparison Operators and Strong Wave Limits |
| `WaveOperator/Discrete` | 107 | Discrete-Time Wave Operators, Scattering Operator, and Reducing Subspaces |
| `WaveOperator/Scattering` | 37 | Unitary Wave Domains, Chain Rule, and the Scattering Operator |

### Dyadic Mass Splitting and the Christ–Kiselev Retarded Integral Lemma

`PaperLib.Analysis.ScatteringDispersionEstimates.ChristKiselev` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ScatteringDispersionEstimates/ChristKiselev.lean) · 2 public theorems · 0 definitions · 961 lines

This module proves the Christ–Kiselev lemma (`TauCeti.christKiselev_retarded_le`) upgrading full-time bounded integral operators $F \mapsto (t \mapsto U(t) \int_A U(s)^* F(s)\, ds)$ with strictly ordered time exponents $1 \le p < q < \infty$ to retarded integral operators on $s < t$ over any measurable subset $I \subseteq \mathbb{R}$, with the explicit dyadic constant $C(p, q) = 2^{-1 / p} (1 - 2^{-(1 / p - 1 / q)})^{-1}$.

**Main declarations**

- `TauCeti.aestronglyMeasurable_clm_apply`: pointwise application of a strongly measurable family of continuous linear maps `t ↦ U t` to an almost everywhere strongly measurable curve `v` is almost everywhere strongly measurable.
- `TauCeti.christKiselev_retarded_le`: Christ–Kiselev dyadic mass-splitting lemma for retarded integral operators $t \mapsto U(t) \int_{I \cap (-\infty, t)} U(s)^* F(s)\, ds$ when $1 \le p < q < \infty$.

**Literature-linked results**

- *theorem, close match* — Christ-Kiselev lemma upgrading bounded linear integral operators to strictly non-endpoint retarded Strichartz bounds. (2 declarations; Christ & Kiselev 2001; Keel & Tao 1998; Foschi 2005)

**Sources**: [Cazenave 2003](https://doi.org/10.1090/cln/010), *Semilinear Schrödinger Equations*; [Linares & Ponce 2014](https://doi.org/10.1007/978-1-4939-2181-2), *Introduction to Nonlinear Dispersive Equations*; [Christ & Kiselev 2001](https://doi.org/10.1006/jfan.2000.3687), *Maximal Functions Associated to Filtrations*; [Keel & Tao 1998](https://doi.org/10.1353/ajm.1998.0039), *Endpoint Strichartz estimates*; [Foschi 2005](https://doi.org/10.1142/s0219891605000361), *Inhomogeneous Strichartz estimates*


### Interaction-Profile Calculus, Isometric Scattering States, and $L^1$ Duhamel Scattering

`PaperLib.Analysis.ScatteringDispersionEstimates.DuhamelScattering.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ScatteringDispersionEstimates/DuhamelScattering/Basic.lean) · 35 public theorems · 2 definitions · 463 lines

Flags: 2 formalization caveats

This module develops interaction-profile calculus, isometric asymptotic scattering states, and improper $L^1$-in-time Duhamel scattering theory for strongly continuous groups (`StronglyContinuousGroup`).

**Main declarations**

- `StronglyContinuousGroup.intervalIntegral_group_sub_eq`, `StronglyContinuousGroup.setIntegral_group_sub_eq`, `StronglyContinuousGroup.SatisfiesDuhamel.interactionProfile_eq`, `StronglyContinuousGroup.satisfiesDuhamel_iff_interactionProfile_eq`, `StronglyContinuousGroup.SatisfiesDuhamel.reanchor`: interaction-profile calculus and basepoint re-anchoring on Banach spaces.
- `StronglyContinuousGroup.norm_sub_orbit_eq_norm_interactionProfile_sub`, `StronglyContinuousGroup.scattersToAtTop_iff_tendsto_interactionProfile`, `StronglyContinuousGroup.scattersToAtBot_iff_tendsto_interactionProfile`, `StronglyContinuousGroup.scatteringStateAtTop`, `StronglyContinuousGroup.scatteringStateAtBot`, `StronglyContinuousGroup.SatisfiesDuhamel.eq_of_scattersToAtTop`: isometric interaction-profile convergence equivalence, asymptotic scattering states, and uniqueness of Duhamel trajectories.
- `StronglyContinuousGroup.SatisfiesDuhamel.scattersToAtTop_of_integrableOn`, `StronglyContinuousGroup.SatisfiesDuhamel.norm_sub_orbit_scatteringStateAtTop_le`, `StronglyContinuousGroup.SatisfiesDuhamel.scattersToAtBot_of_integrableOn`, `StronglyContinuousGroup.SatisfiesDuhamel.scattersToAtBot_of_integrableOn_Iio`, `StronglyContinuousGroup.SatisfiesDuhamel.eq_orbit_add_integral_Iio`, `StronglyContinuousGroup.SatisfiesDuhamel.norm_sub_orbit_scatteringStateAtBot_le`, `StronglyContinuousGroup.SatisfiesDuhamel.scatteringStateAtTop_sub_scatteringStateAtBot`: improper $L^1$-in-time forward and backward Duhamel scattering, tail representations, quantitative tail rates, and the two-sided asymptotic transition identity.

**Literature-linked results**

- *theorem, close match* — Interaction-profile Duhamel identities, reanchoring formulas, and norm-equivalence lemmas for asymptotic scattering states. (35 declarations; Ginibre & Velo 1979; Keel & Tao 1998; Strichartz 1977)

**Sources**: [Cazenave 2003](https://doi.org/10.1090/cln/010), *Semilinear Schrödinger Equations*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Yafaev 1992](https://doi.org/10.1090/mmono/105), *Mathematical Scattering Theory: General Theory*; [Ginibre & Velo 1979](https://doi.org/10.1016/0022-1236(79)90077-6), *On a class of nonlinear Schrödinger equations. II. Scattering theory, general case*; [Keel & Tao 1998](https://doi.org/10.1353/ajm.1998.0039), *Endpoint Strichartz estimates*; [Strichartz 1977](https://doi.org/10.1215/s0012-7094-77-04430-1), *Restrictions of Fourier transforms to quadratic surfaces and decay of solutions of wave equations*


### Inhomogeneous Duhamel Solutions, Interaction Profiles, and Scattering Predicates

`PaperLib.Analysis.ScatteringDispersionEstimates.DuhamelScattering.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ScatteringDispersionEstimates/DuhamelScattering/Defs.lean) · 38 public theorems · 6 definitions · 366 lines

This module introduces the foundational definitions and algebraic API for time-dependent inhomogeneous scattering driven by a strongly continuous one-parameter group $U_0$ (`StronglyContinuousGroup`) on a real normed space $X$, together with the bridge to Møller wave operators (`WaveOperator.lean`).

**Main declarations**

- `StronglyContinuousGroup.SatisfiesDuhamel`, `StronglyContinuousGroup.satisfiesDuhamel_orbit`, `StronglyContinuousGroup.SatisfiesDuhamel.add`, `StronglyContinuousGroup.SatisfiesDuhamel.smul`: inhomogeneous Duhamel solutions and their linear closure properties.
- `StronglyContinuousGroup.interactionProfile`: pull-back interaction profile $v(t) = U_0(-t) u(t)$.
- `StronglyContinuousGroup.ScattersToAtTop`, `StronglyContinuousGroup.ScattersToAtBot`, `StronglyContinuousGroup.ScattersAtTop`, `StronglyContinuousGroup.ScattersAtBot`: forward and backward asymptotic scattering predicates and vector-space closure rules.
- `StronglyContinuousGroup.scattersToAtTop_orbit_iff_tendsto_waveComparison`, `StronglyContinuousGroup.hasWaveLimitAtTop_iff_exists_scattersToAtTop_orbit`, `StronglyContinuousGroup.HasWaveLimitAtTop.scattersToAtTop_waveLimitAtTop`, `StronglyContinuousGroup.HasWaveLimitAtBot.scattersToAtBot_waveLimitAtBot`: equivalence between interacting-orbit scattering and Møller wave comparison convergence for isometric groups.
- `StronglyContinuousGroup.not_satisfiesDuhamel_const_idGroup`, `StronglyContinuousGroup.not_scattersToAtTop_const_idGroup`, `StronglyContinuousGroup.not_scattersToAtBot_const_idGroup`: non-tautology negative witnesses for `SatisfiesDuhamel`, `ScattersToAtTop`, and `ScattersToAtBot` under `idGroup`.

**Literature-linked results**

- *theorem, close match* — Characterization of Duhamel trajectories, Bochner integrability equivalences, and orbit interaction-profile identities. (38 declarations; Ginibre & Velo 1979; Strichartz 1977; Keel & Tao 1998)

**Sources**: [Cazenave 2003](https://doi.org/10.1090/cln/010), *Semilinear Schrödinger Equations*; [Linares & Ponce 2014](https://doi.org/10.1007/978-1-4939-2181-2), *Introduction to Nonlinear Dispersive Equations*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Ginibre & Velo 1979](https://doi.org/10.1016/0022-1236(79)90077-6), *On a class of nonlinear Schrödinger equations. II. Scattering theory, general case*; [Strichartz 1977](https://doi.org/10.1215/s0012-7094-77-04430-1), *Restrictions of Fourier transforms to quadratic surfaces and decay of solutions of wave equations*; [Keel & Tao 1998](https://doi.org/10.1353/ajm.1998.0039), *Endpoint Strichartz estimates*


### Strichartz-Driven Nonlinear and Free Schrödinger Duhamel Scattering

`PaperLib.Analysis.ScatteringDispersionEstimates.DuhamelScattering.Strichartz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ScatteringDispersionEstimates/DuhamelScattering/Strichartz.lean) · 11 public theorems · 1 definitions · 340 lines

This module bridges dispersive Strichartz estimates (`Strichartz.lean`) with inhomogeneous Duhamel scattering theory (`DuhamelScattering/Basic.lean`).

**Main declarations**

- `StronglyContinuousGroup.toComplexCLM`, `StronglyContinuousGroup.adjoint_toComplexCLM`: complex-linear bundling of unitary strongly continuous groups and their Hilbert-space adjoints.
- `StronglyContinuousGroup.exists_enorm_sub_scatteringStateAtTop_le`, `StronglyContinuousGroup.scattersAtTop_of_satisfiesDuhamel_hasDispersiveDecay`: abstract Strichartz-driven Duhamel scattering with quantitative dual mixed-norm tail bounds.
- `TauCeti.toComplexCLM_phaseGroup`, `TauCeti.hasDispersiveDecay_phaseGroup_laplacianSymbol`, `TauCeti.exists_enorm_sub_scatteringStateAtTop_schrodinger_le_of_admissible`, `TauCeti.scattersAtTop_schrodinger_of_admissible`: specialization to the free multi-dimensional Schrödinger propagator.

**Literature-linked results**

- *theorem, close match* — Abstract Duhamel scattering criterion derived from mixed-norm homogeneous and retarded Strichartz tail integrability. (11 declarations; Keel & Tao 1998; Strichartz 1977; Ginibre & Velo 1979; Ginibre & Velo 1995)

**Sources**: [Cazenave 2003](https://doi.org/10.1090/cln/010), *Semilinear Schrödinger Equations*; [Linares & Ponce 2014](https://doi.org/10.1007/978-1-4939-2181-2), *Introduction to Nonlinear Dispersive Equations*; [Sogge 2017](https://doi.org/10.1017/9781316341186), *Fourier Integrals in Classical Analysis*; [Keel & Tao 1998](https://doi.org/10.1353/ajm.1998.0039), *Endpoint Strichartz estimates*; [Strichartz 1977](https://doi.org/10.1215/s0012-7094-77-04430-1), *Restrictions of Fourier transforms to quadratic surfaces and decay of solutions of wave equations*; [Ginibre & Velo 1979](https://doi.org/10.1016/0022-1236(79)90077-6), *On a class of nonlinear Schrödinger equations. II. Scattering theory, general case*; [Ginibre & Velo 1995](https://doi.org/10.1006/jfan.1995.1119), *Generalized Strichartz Inequalities for the Wave Equation*; [Foschi 2005](https://doi.org/10.1142/s0219891605000361), *Inhomogeneous Strichartz estimates*


### Inverse Duhamel Tail Wave Profiles and Resonant Non-Scattering Witnesses

`PaperLib.Analysis.ScatteringDispersionEstimates.DuhamelScattering.WaveProfile` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ScatteringDispersionEstimates/DuhamelScattering/WaveProfile.lean) · 22 public theorems · 1 definitions · 368 lines

This module constructs inverse Duhamel trajectories attaining prescribed asymptotic scattering states (`duhamelTailTrajectory`), proves their uniqueness and quantitative $L^1$ tail bounds, and establishes forward and backward non-scattering witnesses under persistent co-moving resonant forcing $F(s) = U_0(s) v_0$.

**Main declarations**

- `Semigroups.StronglyContinuousGroup.duhamelTailTrajectory`, `Semigroups.StronglyContinuousGroup.duhamelTailTrajectory_def`, `Semigroups.StronglyContinuousGroup.duhamelTailTrajectory_zero_forcing`, `Semigroups.StronglyContinuousGroup.interactionProfile_duhamelTailTrajectory`: inverse Duhamel tail trajectory and its interaction profile.
- `Semigroups.StronglyContinuousGroup.scattersToAtTop_duhamelTailTrajectory`, `Semigroups.StronglyContinuousGroup.scatteringStateAtTop_duhamelTailTrajectory`, `Semigroups.StronglyContinuousGroup.duhamelTailTrajectory_eq_orbit_sub_integral_Ioi`, `Semigroups.StronglyContinuousGroup.norm_duhamelTailTrajectory_sub_orbit_le`, `Semigroups.StronglyContinuousGroup.duhamelTailTrajectory_eq_add_intervalIntegral`, `Semigroups.StronglyContinuousGroup.satisfiesDuhamel_duhamelTailTrajectory`, `Semigroups.StronglyContinuousGroup.SatisfiesDuhamel.eq_duhamelTailTrajectory_of_scattersToAtTop`: prescribed forward scattering, quantitative tail rate, global Duhamel evolution, and uniqueness.
- `Semigroups.StronglyContinuousGroup.interactionProfile_orbit_add_smul`, `Semigroups.StronglyContinuousGroup.interactionProfile_resonantForcing`, `Semigroups.StronglyContinuousGroup.not_scattersAtTop_resonantForcing`, `Semigroups.StronglyContinuousGroup.not_scattersAtBot_resonantForcing`, `Semigroups.StronglyContinuousGroup.satisfiesDuhamel_resonantForcing`, `Semigroups.StronglyContinuousGroup.SatisfiesDuhamel.eq_resonantForcing`, `Semigroups.StronglyContinuousGroup.SatisfiesDuhamel.not_scattersAtTop_of_resonantForcing`, `Semigroups.StronglyContinuousGroup.SatisfiesDuhamel.not_scattersAtBot_of_resonantForcing`, `Semigroups.StronglyContinuousGroup.exists_satisfiesDuhamel_not_scattersAtTop`: secular resonant forcing and bidirectional non-scattering theorems.
- `Semigroups.StronglyContinuousGroup.scattersToAtTop_unitPhaseGroup_cauchyForcing`, `Semigroups.StronglyContinuousGroup.not_scattersAtTop_unitPhaseGroup_resonant`, `Semigroups.StronglyContinuousGroup.not_scattersAtBot_unitPhaseGroup_resonant`: concrete positive scattering and resonant non-scattering witnesses on $\mathbb{C}$.

**Literature-linked results**

- *theorem, close match* — Verification of wave-operator range existence, zero-forcing limits, and resonant non-scattering counterexamples. (22 declarations; Ginibre & Velo 1979; Ginibre & Velo 1995; Keel & Tao 1998)

**Sources**: [Cazenave 2003](https://doi.org/10.1090/cln/010), *Semilinear Schrödinger Equations*; [Linares & Ponce 2014](https://doi.org/10.1007/978-1-4939-2181-2), *Introduction to Nonlinear Dispersive Equations*; [Ginibre & Velo 1979](https://doi.org/10.1016/0022-1236(79)90077-6), *On a class of nonlinear Schrödinger equations. II. Scattering theory, general case*; [Ginibre & Velo 1995](https://doi.org/10.1006/jfan.1995.1119), *Generalized Strichartz Inequalities for the Wave Equation*; [Keel & Tao 1998](https://doi.org/10.1353/ajm.1998.0039), *Endpoint Strichartz estimates*


### Endpoint Strichartz Estimates at $r = \infty$ and Rescaled Schrödinger Evolutions

`PaperLib.Analysis.ScatteringDispersionEstimates.EndpointStrichartz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ScatteringDispersionEstimates/EndpointStrichartz.lean) · 7 public theorems · 0 definitions · 585 lines

Establishes direct homogeneous, full-time two-pair $T_{q_1, \infty} T_{q_2, r_2}^*$, and forward/oriented retarded inhomogeneous Strichartz estimates at the spatial endpoint $r_1 = \infty$ ($2 < q_1 < \infty$), together with multi-dimensional rescaled free Schrödinger specializations $t \mapsto S(\gamma (t - t_0)) f$ and $t \mapsto \int_{t_0}^t S(\gamma (t - s)) F(s)\, \mathrm{d}s$ ($\gamma \ne 0$) and the one-dimensional $(4, \infty)$ non-vacuity witness, under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main declarations**

- `DispersiveStrichartz.exists_eLpNorm_mixed_apply_top_le`: direct homogeneous Strichartz estimate `‖t ↦ ‖U t f‖_{L^\infty(\mu)}‖_{L^q(\mathbb{R})} \le C ‖f‖_2` for `2 < q < ∞` and `σ`-admissible `(q, ∞)`.
- `DispersiveStrichartz.exists_eLpNorm_mixed_apply_integral_adjoint_top_le`: full-time two-pair `T_{q₁, ∞} T_{q₂, r₂}^*` bound for `2 < q₁ < ∞` and `2 < q₂ < ∞`.
- `DispersiveStrichartz.exists_eLpNorm_mixed_retarded_top_le`: abstract forward retarded Strichartz estimate on `I ∩ Iio t` at spatial endpoint `r₁ = ∞` (`2 < q₁ < ∞`, `2 < q₂ ≤ ∞`).
- `DispersiveStrichartz.exists_eLpNorm_mixed_retarded_intervalIntegral_top_le`: abstract oriented retarded Duhamel Strichartz estimate on measurable order-connected `I ⊆ ℝ` containing `t₀` at `r₁ = ∞` (`2 < q₁ < ∞`, `2 < q₂ ≤ ∞`).
- `DispersiveStrichartz.exists_eLpNorm_mixed_schrodingerPropagator_mul_top_le_of_admissible`: homogeneous `L^q_t L^∞_x` Strichartz estimate for rescaled Schrödinger evolutions `t ↦ S(γ (t - t₀)) f` (`γ ≠ 0`, `2 < q`).
- `exists_eLpNorm_mixed_retarded_schrodingerPropagator_mul_top_le_of_admissible`: two-pair retarded Duhamel Strichartz estimate with `L^∞_x` output for `t ↦ ∫ s in t₀..t, S(γ (t - s)) F(s)` (`γ ≠ 0`).
- `DispersiveStrichartz.schrodingerPropagator_strichartz_top_nonvacuous_witness`: non-vacuity witness on `ℝ` at the `(4, ∞)` Schrödinger Strichartz pair using the indicator of `(0, 1)`.

**Literature-linked results**

- *theorem, close match* — Endpoint Keel-Tao bilinear real-interpolation Strichartz estimates including diagonal and retarded Schrodinger bounds. (7 declarations; Keel & Tao 1998; Strichartz 1977; Foschi 2005; Vilela 2006)

**Sources**: [Sogge 2017](https://doi.org/10.1017/9781316341186), *Fourier Integrals in Classical Analysis*; [Cazenave 2003](https://doi.org/10.1090/cln/010), *Semilinear Schrödinger Equations*; [Linares & Ponce 2014](https://doi.org/10.1007/978-1-4939-2181-2), *Introduction to Nonlinear Dispersive Equations*; [Keel & Tao 1998](https://doi.org/10.1353/ajm.1998.0039), *Endpoint Strichartz estimates*; [Strichartz 1977](https://doi.org/10.1215/s0012-7094-77-04430-1), *Restrictions of Fourier transforms to quadratic surfaces and decay of solutions of wave equations*; [Foschi 2005](https://doi.org/10.1142/s0219891605000361), *Inhomogeneous Strichartz estimates*; [Vilela 2006](https://doi.org/10.1090/s0002-9947-06-04099-2), *Inhomogeneous Strichartz estimates for the Schrödinger equation*


### Mixed-Norm Duality and Direct Homogeneous Strichartz Estimates

`PaperLib.Analysis.ScatteringDispersionEstimates.MixedNormDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ScatteringDispersionEstimates/MixedNormDuality.lean) · 3 public theorems · 0 definitions · 1,196 lines

This module establishes mixed-norm $L^q_t L^r_x$ duality for $L^2$-valued curves on $\sigma$-finite measure spaces and upgrades the weak bilinear `TT*` homogeneous Strichartz estimates of `PaperLib.Analysis.ScatteringDispersionEstimates.Strichartz` to direct mixed-norm homogeneous Strichartz estimates and full-time two-pair $T_{q_1, r_1} T_{q_2, r_2}^*$ bounds.

**Main declarations**

- `TauCeti.eLpNorm_mixed_le_of_forall_enorm_integral_inner_le`: mixed-norm duality lifting a weak pairing bound `‖∫ t, ⟪u t, G t⟫_ℂ‖ₑ ≤ C * ‖G‖_{L^p_t L^{r'}_x}` to the direct mixed-norm bound `‖t ↦ ‖u t‖_{L^r(μ)}‖_{L^q(ℝ)} ≤ C` for `1 < q < ∞` and `1 < r < ∞`.
- `TauCeti.HasDispersiveDecay.exists_eLpNorm_mixed_apply_le`: direct mixed-norm homogeneous Strichartz estimate `‖U(·) f‖_{L^q_t L^r_x} ≤ C ‖f‖₂` for any non-endpoint `σ`-admissible pair `(q, r)` with `2 < q < ∞` and `r < ∞`.
- `TauCeti.HasDispersiveDecay.exists_eLpNorm_mixed_apply_integral_adjoint_le`: full-time two-pair `T_{q₁, r₁} T_{q₂, r₂}^*` bound between any two non-endpoint `σ`-admissible pairs.

**Literature-linked results**

- *theorem, close match* — TT-star mixed-norm Lp-Lq duality principle deriving dispersive Strichartz estimates from off-diagonal decay bounds. (3 declarations; Keel & Tao 1998; Strichartz 1977; Ginibre & Velo 1995; Christ & Kiselev 2001)

**Sources**: [Sogge 2017](https://doi.org/10.1017/9781316341186), *Fourier Integrals in Classical Analysis*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Keel & Tao 1998](https://doi.org/10.1353/ajm.1998.0039), *Endpoint Strichartz estimates*; [Strichartz 1977](https://doi.org/10.1215/s0012-7094-77-04430-1), *Restrictions of Fourier transforms to quadratic surfaces and decay of solutions of wave equations*; [Ginibre & Velo 1995](https://doi.org/10.1006/jfan.1995.1119), *Generalized Strichartz Inequalities for the Wave Equation*; [Christ & Kiselev 2001](https://doi.org/10.1006/jfan.2000.3687), *Maximal Functions Associated to Filtrations*


### Non-Monotone First-Order and All-Order Van der Corput Bounds

`PaperLib.Analysis.ScatteringDispersionEstimates.OscillatoryPhase` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ScatteringDispersionEstimates/OscillatoryPhase.lean) · 14 public theorems · 0 definitions · 968 lines

This module extends `PaperLib.Analysis.ScatteringDispersionEstimates.VanDerCorput` with non-monotone first-derivative oscillatory integral bounds, inductive all-order ($k \ge 2$) Van der Corput stationary-phase estimates, Banach-valued $C^1$ amplitude corollaries, and cubic/non-monotone/flat-phase sharpness witnesses on compact intervals.

**Main declarations**

- `MeasureTheory.norm_oscillatoryIntervalIntegral_one_le_of_abs_derivWithin_ge`, `MeasureTheory.norm_oscillatoryIntervalIntegral_one_le_of_abs_deriv_ge`: non-monotone first-derivative Van der Corput bounds for pure-phase integrals.
- `MeasureTheory.norm_oscillatoryIntervalIntegral_one_le_of_iteratedDerivWithin_ge`, `MeasureTheory.norm_oscillatoryIntervalIntegral_one_le_of_iteratedDeriv_ge`: all-order ($k \ge 2$) Van der Corput bounds with constant $2^{k + 1} (|\xi| \mu)^{-1/k}$.
- `MeasureTheory.norm_oscillatoryIntervalIntegral_le_of_contDiffOn_amplitude`, `MeasureTheory.norm_oscillatoryIntervalIntegral_le_of_contDiff_amplitude`: $C^1$ Banach-valued amplitude lifting from uniform subinterval primitive bounds.
- `MeasureTheory.norm_oscillatoryIntervalIntegral_le_of_abs_derivWithin_ge`, `MeasureTheory.norm_oscillatoryIntervalIntegral_le_of_abs_deriv_ge`, `MeasureTheory.norm_oscillatoryIntervalIntegral_le_of_iteratedDerivWithin_ge`, `MeasureTheory.norm_oscillatoryIntervalIntegral_le_of_iteratedDeriv_ge`: Banach-valued $C^1$ amplitude Van der Corput estimates for non-monotone $k = 1$ and all-order $k \ge 2$ phases.
- `MeasureTheory.norm_oscillatoryIntervalIntegral_cubic_one_le`, `MeasureTheory.exists_cubic_phase_iteratedDeriv_three_witness`, `MeasureTheory.norm_oscillatoryIntervalIntegral_nonmonotone_cubic_one_le`, `MeasureTheory.not_exists_oscillatoryIntervalIntegral_zero_phase_rpow_le`: positive cubic ($k = 3$) and non-monotone ($k = 1$) decay witnesses and flat-phase all-order sharpness witness.

**Literature-linked results**

- *theorem, close match* — Higher-order Van der Corput oscillatory-integral decay estimates with bounded-variation and smooth amplitude factors. (14 declarations; Carbery, Christ & Wright 1999; Strichartz 1977; Vega 1988)

**Sources**: [Graham & Kolesnik 1991](https://doi.org/10.1017/cbo9780511661976), *Van der Corput's Method of Exponential Sums*; [Sogge 2017](https://doi.org/10.1017/9781316341186), *Fourier Integrals in Classical Analysis*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Carbery, Christ & Wright 1999](https://doi.org/10.1090/s0894-0347-99-00309-4), *Multidimensional van der Corput and sublevel set estimates*; [Strichartz 1977](https://doi.org/10.1215/s0012-7094-77-04430-1), *Restrictions of Fourier transforms to quadratic surfaces and decay of solutions of wave equations*; [Vega 1988](https://doi.org/10.1090/s0002-9939-1988-0934859-0), *Schrödinger equations: pointwise convergence to the initial data*


### Two-Pair Retarded Strichartz Estimates and Rescaled Schrödinger Evolutions

`PaperLib.Analysis.ScatteringDispersionEstimates.RetardedStrichartz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ScatteringDispersionEstimates/RetardedStrichartz.lean) · 8 public theorems · 0 definitions · 927 lines

This module combines direct mixed-norm homogeneous Strichartz estimates (`PaperLib.Analysis.ScatteringDispersionEstimates.MixedNormDuality`) with the Christ–Kiselev retarded integral lemma (`PaperLib.Analysis.ScatteringDispersionEstimates.ChristKiselev`) and Bochner–Minkowski integration along $L^1_t L^2_x$ forcing to establish full two-pair retarded inhomogeneous Strichartz estimates, together with concrete multi-dimensional specializations for the rescaled free Schrödinger propagator $t \mapsto S(\gamma t) = \exp(i \gamma t \Delta)$ ($\gamma \neq 0$) across all non-endpoint $(d / 2)$-admissible exponent pairs and the energy pair $(\infty, 2)$.

**Main declarations**

- `TauCeti.eLpNorm_mixed_apply_retarded_le_lintegral`: Bochner–Minkowski mixed-norm bound for retarded set integrals $t \mapsto U(t) \int_{I \cap (-\infty, t)} g(s)\, ds$ against a homogeneous bound on $U$.
- `TauCeti.HasDispersiveDecay.exists_eLpNorm_mixed_retarded_le`: abstract two-pair forward retarded inhomogeneous Strichartz estimate on $I \cap (-\infty, t)$ for any measurable $I \subseteq \mathbb{R}$, covering all $\sigma$-admissible pairs $(q_1, r_1)$ ($2 < q_1 \le \infty$, $r_1 < \infty$) and $(q_2, r_2)$ ($2 < q_2 \le \infty$).
- `TauCeti.HasDispersiveDecay.exists_eLpNorm_mixed_retarded_intervalIntegral_le`: abstract two-pair oriented retarded Duhamel Strichartz estimate for $t \mapsto \int_{t_0}^t U(t) U(s)^* F(s)\, ds$ on any measurable order-connected time domain $I \subseteq \mathbb{R}$ containing $t_0$.
- `TauCeti.hasDispersiveDecay_schrodingerPropagator_mul`: dispersive decay of rate $d / 2$ for the rescaled free Schrödinger propagator $t \mapsto S(\gamma t)$ ($\gamma \neq 0$).
- `TauCeti.exists_eLpNorm_mixed_schrodingerPropagator_mul_le_of_admissible`: direct mixed-norm homogeneous Strichartz estimate for $t \mapsto S(\gamma (t - t_0)) f$ on any measurable subset $I \subseteq \mathbb{R}$ at all $(d / 2)$-admissible pairs with $2 < q \le \infty$ and $r < \infty$ (including $(\infty, 2)$).
- `TauCeti.exists_eLpNorm_mixed_retarded_schrodingerPropagator_mul_le_of_admissible`: two-pair retarded Duhamel Strichartz estimate for $t \mapsto \int_{t_0}^t S(\gamma (t - s)) F(s)\, ds$ on any measurable order-connected $I \subseteq \mathbb{R}$ containing $t_0$, across all $(d / 2)$-admissible pairs $(q_1, r_1)$ ($2 < q_1 \le \infty$, $r_1 < \infty$) and $(q_2, r_2)$ ($2 < q_2 \le \infty$).
- `TauCeti.schrodingerPropagator_strichartz_nonvacuous_witness`: non-vacuity witness on $\mathbb{R}$ using the indicator of $(0, 1)$.

**Literature-linked results**

- *theorem, close match* — Non-endpoint and endpoint inhomogeneous retarded Strichartz inequalities for abstract dispersive propagators and Schrodinger groups. (8 declarations; Keel & Tao 1998; Christ & Kiselev 2001; Foschi 2005; Vilela 2006)

**Sources**: [Cazenave 2003](https://doi.org/10.1090/cln/010), *Semilinear Schrödinger Equations*; [Linares & Ponce 2014](https://doi.org/10.1007/978-1-4939-2181-2), *Introduction to Nonlinear Dispersive Equations*; [Sogge 2017](https://doi.org/10.1017/9781316341186), *Fourier Integrals in Classical Analysis*; [Keel & Tao 1998](https://doi.org/10.1353/ajm.1998.0039), *Endpoint Strichartz estimates*; [Christ & Kiselev 2001](https://doi.org/10.1006/jfan.2000.3687), *Maximal Functions Associated to Filtrations*; [Foschi 2005](https://doi.org/10.1142/s0219891605000361), *Inhomogeneous Strichartz estimates*; [Vilela 2006](https://doi.org/10.1090/s0002-9947-06-04099-2), *Inhomogeneous Strichartz estimates for the Schrödinger equation*


### Strichartz Admissible Pairs, Abstract Dispersive `TT*` Bounds, and Schrödinger Estimates

`PaperLib.Analysis.ScatteringDispersionEstimates.Strichartz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ScatteringDispersionEstimates/Strichartz.lean) · 40 public theorems · 3 definitions · 791 lines

This module develops `σ`-admissible Strichartz exponent pairs, abstract dispersive decay for families of bounded operators on `L²(X, μ)`, Riesz–Thorin interpolated `L^{r'} → L^r` time-pairing bounds, retarded and interval-localized `TT*` estimates, and non-endpoint Strichartz estimates for the free multi-dimensional Schrödinger propagator `S(t) = exp(itΔ)` across all spatial dimensions `d ≥ 1`.

**Main declarations**

- `TauCeti.IsStrichartzAdmissible`: `σ`-admissible Strichartz exponent pairs `(q, r)` satisfying `0 < σ`, `2 ≤ q`, `2 ≤ r`, `1 / q + σ / r = σ / 2`, and `(σ, q, r) ≠ (1, 2, ∞)`.
- `TauCeti.diagonalStrichartzExponent`: the diagonal Strichartz exponent `2 + 2 / σ` at which time and space integrability coincide.
- `TauCeti.HasDispersiveDecay`: abstract dispersive decay of rate `σ > 0` with `L¹ → L^∞` constant `M₀` and `L²` operator norm bound `M₁`.
- `TauCeti.HasDispersiveDecay.eLpNorm_adjoint_le`: Riesz–Thorin interpolated `L^{r'} → L^r` decay of the time pairings `U(s) U(t)*` at decay exponent `2 / q`.
- `TauCeti.exists_setLIntegral_enorm_inner_adjoint_le`, `TauCeti.exists_enorm_intervalIntegral_adjoint_le`, `TauCeti.exists_enorm_intervalIntegral_apply_adjoint_le`: retarded bilinear `TT*`, interval dual Strichartz, and uniform-in-time retarded Duhamel estimates.
- `TauCeti.hasDispersiveDecay_schrodingerPropagator`: dispersive decay of rate `d / 2` for the free Schrödinger propagator on a nontrivial `d`-dimensional real inner product space.
- `TauCeti.exists_enorm_integral_schrodingerPropagator_neg_le_of_admissible`, `TauCeti.exists_enorm_integral_inner_schrodingerPropagator_le_of_admissible`, `TauCeti.exists_enorm_intervalIntegral_schrodingerPropagator_neg_le_of_admissible`, `TauCeti.exists_enorm_intervalIntegral_schrodingerPropagator_sub_le_of_admissible`: multi-dimensional homogeneous, dual, interval-localized, and retarded Duhamel Strichartz estimates for the free Schrödinger propagator at every non-endpoint `(d / 2)`-admissible pair.

**Literature-linked results**

- *theorem, close match* — Scaling exponent identities, duality conjugates, and Schrodinger propagator dispersive decay estimates. (40 declarations; Strichartz 1977; Keel & Tao 1998; Ginibre & Velo 1995; Foschi 2005)

**Sources**: [Sogge 2017](https://doi.org/10.1017/9781316341186), *Fourier Integrals in Classical Analysis*; [Cazenave 2003](https://doi.org/10.1090/cln/010), *Semilinear Schrödinger Equations*; [Linares & Ponce 2014](https://doi.org/10.1007/978-1-4939-2181-2), *Introduction to Nonlinear Dispersive Equations*; [Strichartz 1977](https://doi.org/10.1215/s0012-7094-77-04430-1), *Restrictions of Fourier transforms to quadratic surfaces and decay of solutions of wave equations*; [Keel & Tao 1998](https://doi.org/10.1353/ajm.1998.0039), *Endpoint Strichartz estimates*; [Ginibre & Velo 1995](https://doi.org/10.1006/jfan.1995.1119), *Generalized Strichartz Inequalities for the Wave Equation*; [Foschi 2005](https://doi.org/10.1142/s0219891605000361), *Inhomogeneous Strichartz estimates*


### Mixed-Norm Duality at the $L^\infty$ Spatial Endpoint

`PaperLib.Analysis.ScatteringDispersionEstimates.TopMixedDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ScatteringDispersionEstimates/TopMixedDuality.lean) · 1 public theorems · 2 definitions · 943 lines

Establishes mixed-norm $L^q_t L^\infty_x$ duality for $L^2$-valued curves on $\sigma$-finite measure spaces at $1 < q < \infty$ under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main declarations**

- `MeasureTheory.eLpNorm_mixed_top_le_of_forall_enorm_integral_inner_le`: lifts a weak pairing bound `‖∫ t, ⟪u t, G t⟫_ℂ‖ₑ ≤ C * ‖G‖_{L^p_t L^1_x}` against bounded compactly-supported test functions to `‖t ↦ ‖u t‖_{L^\infty(\mu)}‖_{L^q(\mathbb{R})} \le C` for `1 < q < ∞`.

**Literature-linked results**

- *theorem, close match* — Endpoint L-infinity-in-time mixed-norm duality estimate for dispersive Strichartz operators. (1 declaration; Keel & Tao 1998; Foschi 2005; Christ & Kiselev 2001)

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Sogge 2017](https://doi.org/10.1017/9781316341186), *Fourier Integrals in Classical Analysis*; [Keel & Tao 1998](https://doi.org/10.1353/ajm.1998.0039), *Endpoint Strichartz estimates*; [Foschi 2005](https://doi.org/10.1142/s0219891605000361), *Inhomogeneous Strichartz estimates*; [Christ & Kiselev 2001](https://doi.org/10.1006/jfan.2000.3687), *Maximal Functions Associated to Filtrations*


### Van der Corput Oscillatory Integral Bounds and 1D Dispersive Kernel Decay

`PaperLib.Analysis.ScatteringDispersionEstimates.VanDerCorput` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ScatteringDispersionEstimates/VanDerCorput.lean) · 25 public theorems · 2 definitions · 925 lines

This module develops oscillatory interval integrals with real phase and vector-valued amplitude in a complex normed space `E`, establishes the first- and second-derivative Van der Corput estimates, and derives uniform spatial-decay bounds for one-dimensional frequency-localized dispersive propagator kernels:

- Oscillatory interval integrals (`MeasureTheory.oscillatoryIntervalIntegral`) together with basic algebraic, symmetry, interval-additivity, and trivial $L^1$ amplitude bounds.
- First-derivative Van der Corput bounds (`MeasureTheory.norm_oscillatoryIntervalIntegral_one_le_of_deriv_ge`, `MeasureTheory.norm_oscillatoryIntervalIntegral_le_of_deriv_ge`) via integration by parts when $|\phi'| \ge m > 0$ and $\phi''$ has constant sign, lifted to $C^1$ vector-valued amplitudes via the reusable primitive-bound lemma `MeasureTheory.norm_oscillatoryIntervalIntegral_le_of_bound`.
- Second-derivative Van der Corput bounds (`MeasureTheory.norm_oscillatoryIntervalIntegral_one_le_of_deriv2_ge`, `MeasureTheory.norm_oscillatoryIntervalIntegral_one_le_of_abs_deriv2_ge`, `MeasureTheory.norm_oscillatoryIntervalIntegral_le_of_deriv2_ge`, `MeasureTheory.norm_oscillatoryIntervalIntegral_le_of_abs_deriv2_ge`) with explicit constant $4 \sqrt{2} (|\xi| \mu)^{-1/2}$ under non-vanishing curvature $|\phi''| \ge \mu > 0$.
- Uniform $O(|t|^{-1/2})$ decay for one-dimensional dispersive band kernels (`MeasureTheory.dispersiveBandKernel`, `MeasureTheory.norm_dispersiveBandKernel_le`) uniformly across all spatial positions $x \in \mathbb{R}$.
- Nontrivial quadratic-phase decay and flat-phase non-decay witnesses on $[0, 1]$ demonstrating non-vacuity and necessity of non-vanishing phase curvature.

**Main declarations**

- `MeasureTheory.oscillatoryIntervalIntegral`: oscillatory interval integral $\int_a^b e^{i \xi \phi(x)} \psi(x) \, dx$ for $\psi : \mathbb{R} \to E$.
- `MeasureTheory.norm_oscillatoryIntervalIntegral_le_of_bound`: vector-valued integration-by-parts lifting of uniform pure-phase bounds on subintervals $[a, x]$ to $C^1$ amplitudes $\psi$.
- `MeasureTheory.norm_oscillatoryIntervalIntegral_one_le_of_deriv_ge`, `MeasureTheory.norm_oscillatoryIntervalIntegral_le_of_deriv_ge`: first-derivative Van der Corput bounds with upper bound $2 / (|\xi| m)$.
- `MeasureTheory.norm_oscillatoryIntervalIntegral_one_le_of_deriv2_ge`, `MeasureTheory.norm_oscillatoryIntervalIntegral_one_le_of_abs_deriv2_ge`, `MeasureTheory.norm_oscillatoryIntervalIntegral_le_of_deriv2_ge`, `MeasureTheory.norm_oscillatoryIntervalIntegral_le_of_abs_deriv2_ge`: second-derivative Van der Corput bounds with upper bound $4 \sqrt{2} (|\xi| \mu)^{-1/2}$.
- `MeasureTheory.dispersiveBandKernel`, `MeasureTheory.norm_dispersiveBandKernel_le`: frequency-localized 1D dispersive propagator kernel and its uniform $O(|t|^{-1/2})$ spatial bound.
- `MeasureTheory.norm_oscillatoryIntervalIntegral_sq_one_le`, `MeasureTheory.norm_oscillatoryIntervalIntegral_zero_phase_one`, `MeasureTheory.not_tendsto_oscillatoryIntervalIntegral_zero_phase_one`: quadratic-phase positive decay witness and flat-phase negative non-decay sharpness witnesses on $[0, 1]$.

**Literature-linked results**

- *theorem, close match* — Linearity, translation, integration-by-parts, and first-derivative Van der Corput oscillatory integral estimates. (25 declarations; Carbery, Christ & Wright 1999; Strichartz 1977)

**Sources**: [Graham & Kolesnik 1991](https://doi.org/10.1017/cbo9780511661976), *Van der Corput's Method of Exponential Sums*; [Sogge 2017](https://doi.org/10.1017/9781316341186), *Fourier Integrals in Classical Analysis*; [Carbery, Christ & Wright 1999](https://doi.org/10.1090/s0894-0347-99-00309-4), *Multidimensional van der Corput and sublevel set estimates*; [Strichartz 1977](https://doi.org/10.1215/s0012-7094-77-04430-1), *Restrictions of Fourier transforms to quadratic surfaces and decay of solutions of wave equations*


### Cook's Method, Dispersive Remainder Bounds, and Wave-Convergence Witnesses

`PaperLib.Analysis.ScatteringDispersionEstimates.WaveOperator.CookMethod` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ScatteringDispersionEstimates/WaveOperator/CookMethod.lean) · 16 public theorems · 2 definitions · 281 lines

This module establishes Cook's method for Møller wave operators on Banach and Hilbert spaces together with concrete positive and negative witnesses on $\mathbb{C}$.

**Main declarations**

- `StronglyContinuousGroup.hasWaveLimitAtTop_of_hasDerivAt_integrableOn`, `StronglyContinuousGroup.waveLimitAtTop_sub_waveComparison_eq_integral_Ioi`, `StronglyContinuousGroup.norm_waveLimitAtTop_sub_waveComparison_le_integral_Ioi`, `StronglyContinuousGroup.hasWaveLimitAtTop_of_hasDerivAt_norm_le_rpow`, `StronglyContinuousGroup.norm_waveLimitAtTop_sub_waveComparison_le_of_hasDerivAt_norm_le_rpow`: Cook's method and quantitative $O(t^{-(\sigma - 1)})$ dispersive remainder bounds on Banach spaces.
- `StronglyContinuousGroup.norm_group_waveLimitAtTop_sub_le_integral_Ioi`, `StronglyContinuousGroup.norm_group_waveLimitAtTop_sub_le_of_hasDerivAt_norm_le_rpow`: unitary forward orbit tracking tail bounds.
- `StronglyContinuousGroup.idGroup`, `StronglyContinuousGroup.isUnitary_idGroup`, `StronglyContinuousGroup.unitPhaseGroup`, `StronglyContinuousGroup.isUnitary_unitPhaseGroup`, `StronglyContinuousGroup.hasWaveLimitAtTop_unitPhaseGroup_self`, `StronglyContinuousGroup.not_hasWaveLimitAtTop_unitPhaseGroup_idGroup`, `StronglyContinuousGroup.not_hasWaveLimitAtBot_unitPhaseGroup_idGroup`: concrete unitary groups on $\mathbb{C}$ providing positive and negative witnesses for Møller wave convergence.

**Literature-linked results**

- *theorem, close match* — Cook-Kuroda time-integrability criterion proving existence and norm tail bounds for Moller wave operators. (16 declarations; Cook 1957; Hörmander 1976; Hack 1959; Birman 1968)

**Sources**: [Yafaev 1992](https://doi.org/10.1090/mmono/105), *Mathematical Scattering Theory: General Theory*; [Yafaev 2010](https://doi.org/10.1090/surv/158), *Mathematical Scattering Theory*; [Newton 1982](https://doi.org/10.1007/978-3-642-88128-2), *Scattering Theory of Waves and Particles*; [Teschl 2014](https://doi.org/10.1090/gsm/157), *Mathematical Methods in Quantum Mechanics*; [Cook 1957](https://doi.org/10.1002/sapm195736182), *Convergence to the Møller Wave-Matrix*; [Hörmander 1976](https://doi.org/10.1007/bf01213717), *The existence of wave operators in scattering theory*; [Hack 1959](https://doi.org/10.1007/bf02727547), *Wave operators in multichannel scattering*; [Birman 1968](https://doi.org/10.1070/im1968v002n04abeh000677), *A local criterion for the existence of wave operators*


### Møller Wave Comparison Operators and Strong Wave Limits

`PaperLib.Analysis.ScatteringDispersionEstimates.WaveOperator.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ScatteringDispersionEstimates/WaveOperator/Defs.lean) · 49 public theorems · 5 definitions · 383 lines

Flags: 2 formalization caveats

This module defines the wave comparison family $W(t) = U(-t) U_0(t)$ and the forward and backward Møller wave limits $\Omega_\pm(U, U_0)$ for pairs of strongly continuous one-parameter groups (`TauCeti.Semigroups.StronglyContinuousGroup`) on a real normed space $X$.

**Main declarations**

- `StronglyContinuousGroup.waveComparison`: the wave comparison operator $W(t) = U(-t) U_0(t)$, with continuity (`continuous_waveComparison_apply`) and time-shift identity (`waveComparison_apply_group_apply`).
- `StronglyContinuousGroup.HasWaveLimitAtTop`, `StronglyContinuousGroup.HasWaveLimitAtBot`, `StronglyContinuousGroup.waveLimitAtTop`, `StronglyContinuousGroup.waveLimitAtBot`: forward and backward Møller wave convergence predicates, strong limit maps, and time-reversal equivalences (`hasWaveLimitAtBot_iff_reflect`, `waveLimitAtBot_eq_reflect`).
- `StronglyContinuousGroup.HasWaveLimitAtTop.map_group`, `StronglyContinuousGroup.HasWaveLimitAtTop.waveLimitAtTop_apply_group`, `StronglyContinuousGroup.HasWaveLimitAtBot.map_group`, `StronglyContinuousGroup.HasWaveLimitAtBot.waveLimitAtBot_apply_group`: invariance under $U_0(s)$ and intertwining of $U$ and $U_0$ by the forward and backward Møller wave limits.

**Literature-linked results**

- *theorem, close match* — Linearity, reflection, time-shift covariance, and uniqueness properties of Moller wave comparison limits. (49 declarations; Cook 1957; Hörmander 1976; Birman 1968; Wilcox 1973)

**Sources**: [Yafaev 1992](https://doi.org/10.1090/mmono/105), *Mathematical Scattering Theory: General Theory*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Newton 1982](https://doi.org/10.1007/978-3-642-88128-2), *Scattering Theory of Waves and Particles*; [Teschl 2014](https://doi.org/10.1090/gsm/157), *Mathematical Methods in Quantum Mechanics*; [Cook 1957](https://doi.org/10.1002/sapm195736182), *Convergence to the Møller Wave-Matrix*; [Hörmander 1976](https://doi.org/10.1007/bf01213717), *The existence of wave operators in scattering theory*; [Birman 1968](https://doi.org/10.1070/im1968v002n04abeh000677), *A local criterion for the existence of wave operators*; [Wilcox 1973](https://doi.org/10.1016/0022-1236(73)90079-7), *Scattering states and wave operators in the abstract theory of scattering*; [Belopol'skiĭ & Birman 1968](https://doi.org/10.1070/im1968v002n05abeh000712), *The existence of wave operators in scattering theory for pairs of spaces*


### Discrete-Time Wave Operators, Scattering Operator, and Reducing Subspaces

`PaperLib.Analysis.ScatteringDispersionEstimates.WaveOperator.Discrete` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ScatteringDispersionEstimates/WaveOperator/Discrete.lean) · 107 public theorems · 10 definitions · 1,052 lines

Flags: 2 formalization caveats

This module develops discrete-time Møller scattering theory for pairs of unitary operators `U U₀ : unitary (H →L[𝕜] H)` on a Hilbert space `H` over `𝕜` (`[RCLike 𝕜]`).

**Main declarations**

- `ContinuousLinearMap.discreteWaveComparison`, `ContinuousLinearMap.HasDiscreteWaveLimitPlus`, `ContinuousLinearMap.HasDiscreteWaveLimitMinus`, `ContinuousLinearMap.discreteWaveLimitPlus`, `ContinuousLinearMap.discreteWaveLimitMinus`
- `ContinuousLinearMap.discreteWaveDomainPlus`, `ContinuousLinearMap.discreteWaveDomainMinus`, `ContinuousLinearMap.hasDiscreteWaveLimitPlus_of_dense`, `ContinuousLinearMap.hasDiscreteWaveLimitPlus_of_hilbertBasis`
- `ContinuousLinearMap.discreteWaveIsometryPlus`, `ContinuousLinearMap.discreteWaveIsometryMinus`, `ContinuousLinearMap.isReducing_zpow_range_discreteWaveIsometryPlus`, `ContinuousLinearMap.isReducing_zpow_range_discreteWaveIsometryMinus`
- `ContinuousLinearMap.discreteScatteringOp`, `ContinuousLinearMap.discreteScatteringOp_comm_zpow`, `ContinuousLinearMap.isometry_discreteScatteringOp_iff`, `ContinuousLinearMap.discreteScatteringOp_mem_unitary_iff`
- `ContinuousLinearMap.HasDiscreteWaveLimitPlus.trans`, `ContinuousLinearMap.HasDiscreteWaveLimitMinus.trans`, `ContinuousLinearMap.discreteWaveIsometryPlus_comp_eq`, `ContinuousLinearMap.discreteWaveIsometryMinus_comp_eq`

**Literature-linked results**

- *theorem, close match* — Closedness of wave domains, isometricity, intertwining relations, and unitarity properties of discrete wave operators. (107 declarations; Wilcox 1973; Birman 1968; Belopol'skiĭ & Birman 1968; Cook 1957)

**Sources**: [Yafaev 1992](https://doi.org/10.1090/mmono/105), *Mathematical Scattering Theory: General Theory*; [Yafaev 2010](https://doi.org/10.1090/surv/158), *Mathematical Scattering Theory*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Wilcox 1973](https://doi.org/10.1016/0022-1236(73)90079-7), *Scattering states and wave operators in the abstract theory of scattering*; [Birman 1968](https://doi.org/10.1070/im1968v002n04abeh000677), *A local criterion for the existence of wave operators*; [Belopol'skiĭ & Birman 1968](https://doi.org/10.1070/im1968v002n05abeh000712), *The existence of wave operators in scattering theory for pairs of spaces*; [Cook 1957](https://doi.org/10.1002/sapm195736182), *Convergence to the Møller Wave-Matrix*


### Unitary Wave Domains, Chain Rule, and the Scattering Operator

`PaperLib.Analysis.ScatteringDispersionEstimates.WaveOperator.Scattering` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ScatteringDispersionEstimates/WaveOperator/Scattering.lean) · 37 public theorems · 5 definitions · 515 lines

For unitary strongly continuous groups $U, U_0$ on a complex Hilbert space $H$, the Møller wave domains (`waveDomainAtTop`, `waveDomainAtBot`) are closed complex submodules (`isClosed_waveDomainAtTop`, `hasWaveLimitAtTop_of_dense`), the wave limits preserve inner products and norms, satisfy the chain rule (`HasWaveLimitAtTop.trans`, `HasWaveLimitAtTop.waveLimitAtTop_trans`), and bundle into linear isometries (`waveIsometryAtTop`, `waveIsometryAtBot`) assembling the scattering operator $S = \Omega_+^* \Omega_-$ (`scatteringOperator`). $S$ commutes unconditionally with $U_0$ (`scatteringOperator_apply_group`) and is unitary under asymptotic completeness $\mathrm{ran}(\Omega_+) = \mathrm{ran}(\Omega_-)$ (`adjoint_comp_scatteringOperator`, `scatteringOperator_comp_adjoint`, `bijective_scatteringOperator`).

**Main declarations**

- `StronglyContinuousGroup.waveDomainAtTop`, `StronglyContinuousGroup.waveDomainAtBot`, `StronglyContinuousGroup.isClosed_waveDomainAtTop`, `StronglyContinuousGroup.hasWaveLimitAtTop_of_dense`
- `StronglyContinuousGroup.norm_group_sub_eq_norm_sub_waveComparison`, `StronglyContinuousGroup.HasWaveLimitAtTop.inner_waveLimitAtTop`, `StronglyContinuousGroup.HasWaveLimitAtTop.norm_waveLimitAtTop`, `StronglyContinuousGroup.HasWaveLimitAtTop.trans`, `StronglyContinuousGroup.HasWaveLimitAtTop.waveLimitAtTop_trans`
- `StronglyContinuousGroup.waveIsometryAtTop`, `StronglyContinuousGroup.waveIsometryAtBot`, `StronglyContinuousGroup.scatteringOperator`, `StronglyContinuousGroup.scatteringOperator_apply_group`, `StronglyContinuousGroup.adjoint_comp_scatteringOperator`, `StronglyContinuousGroup.scatteringOperator_comp_adjoint`, `StronglyContinuousGroup.bijective_scatteringOperator`

**Literature-linked results**

- *theorem, close match* — Complex linearity, intertwining of evolution groups, isometricity on wave domains, and asymptotic completeness properties of the scattering operator. (37 declarations; Cook 1957; Hörmander 1976; Birman 1968; Wilcox 1973)

**Sources**: [Yafaev 1992](https://doi.org/10.1090/mmono/105), *Mathematical Scattering Theory: General Theory*; [Yafaev 2010](https://doi.org/10.1090/surv/158), *Mathematical Scattering Theory*; [Newton 1982](https://doi.org/10.1007/978-3-642-88128-2), *Scattering Theory of Waves and Particles*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Cook 1957](https://doi.org/10.1002/sapm195736182), *Convergence to the Møller Wave-Matrix*; [Hörmander 1976](https://doi.org/10.1007/bf01213717), *The existence of wave operators in scattering theory*; [Birman 1968](https://doi.org/10.1070/im1968v002n04abeh000677), *A local criterion for the existence of wave operators*; [Wilcox 1973](https://doi.org/10.1016/0022-1236(73)90079-7), *Scattering states and wave operators in the abstract theory of scattering*; [Hack 1959](https://doi.org/10.1007/bf02727547), *Wave operators in multichannel scattering*; [Belopol'skiĭ & Birman 1968](https://doi.org/10.1070/im1968v002n05abeh000712), *The existence of wave operators in scattering theory for pairs of spaces*


