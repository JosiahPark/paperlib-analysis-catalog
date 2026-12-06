# Porous Medium

Area `PaperLib.Analysis.PorousMedium` of DeepMind's PaperLib: 24 modules, 816 public theorems, 112 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BddResolvent1D` | 17 | Bounded-Datum 1D Filtration Resolvent and Sequential PDE Limits |
| `BenilanCrandallPierre` | 60 | Bénilan–Crandall–Pierre Well-Posedness, Smoothing, and Cutoff Convergence |
| `CrandallLiggett` | 53 | Crandall–Liggett Exponential Formula, Crandall–Tartar Lemma, and Kolmogorov–Riesz `L¹` Compactness |
| `FiltrationCell1D` | 16 | Cell Reconstruction, Uniform Bounds, and Compactness Helpers |
| `FiltrationDistributional1D` | 20 | Distributional Solutions of the 1D Filtration Equation |
| `FiltrationElliptic1D` | 2 | Brézis–Crandall 1D Elliptic `L¹ ∩ L^∞` Uniqueness |
| `FiltrationGalerkin1D` | 21 | Backward Fourier–Sine Galerkin ODE and Time Mollification in 1D |
| `FiltrationGrid1D` | 34 | Coupled Explicit Finite-Difference Grid for the 1D Filtration Equation |
| `FiltrationHolmgren1D` | 11 | Holmgren Galerkin Duality Splitting and Energy Error Bounds in 1D |
| `FiltrationLimit1D` | 1 | Distributional Limit of the Coupled Cell Density Scheme |
| `FiltrationResolvent1D` | 18 | Stationary 1D Filtration Resolvent and Bénilan–Crandall Stability |
| `FiltrationScheme1D` | 9 | Smooth-Data Distributional-to-Viscosity Correspondence via Coupled Finite Differences |
| `FiltrationSemigroup1D` | 20 | 1D Filtration Semigroup, Bénilan–Crandall Stability, and ZKB Uniqueness |
| `FiltrationUniqueness1D` | 3 | Parabolic Brézis–Crandall `L¹ ∩ L^∞` Uniqueness in 1D |
| `FiltrationViscosity` | 6 | Distributional-to-Viscosity Correspondence for the 1D Filtration Equation |
| `GrowingCauchy` | 67 | Growing Cauchy Seminorms, Existence Horizon, and Scaled Pressure for the Porous Medium Equation |
| `GrowingWeak` | 21 | Classical, Weak, and BCP Solution Predicates and Bridges (under standard Lean axioms) |
| `HelmholtzKernel` | 33 | One-Dimensional Exponential Green's Kernel for the Helmholtz Operator |
| `LogRadialCutoff` | 52 | Logarithmic Radial Smooth Cutoff Functions |
| `Pressure` | 99 | Porous-Medium Pressure Transformation, Darcy Flux, PQV Bounds, and Weak Solutions |
| `RegResolvent1D` | 30 | Regularized 1D Filtration Resolvent and Uniform A-Priori Estimates |
| `SineBasis1D` | 46 | Dirichlet Sine Basis, Smooth Cutoffs, and Elliptic Regularization Helpers in 1D |
| `Wavefront` | 127 | Free Boundaries, Critical Wavefronts, Newman–Aronson Profiles, and Blocking Barriers |
| `ZkbOneDim` | 50 | One-Dimensional ZKB (Barenblatt) Solution of the Porous Medium Equation |

### Bounded-Datum 1D Filtration Resolvent and Sequential PDE Limits

`PaperLib.Analysis.PorousMedium.BddResolvent1D` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PorousMedium/BddResolvent1D.lean) · 17 public theorems · 3 definitions · 903 lines

Distributional stationary filtration resolvent predicate `IsFiltrationResolventSol1D`, `L¹ ∩ L^∞` uniqueness, Dini uniform convergence, Kolmogorov–Riesz sequential PDE stability, and the bounded-datum resolvent `bddResolvent` constructed as the limit `δ → 0⁺` of `regSolV`.

**Main declarations**

- `PorousMedium.IsFiltrationResolventSol1D`, `PorousMedium.isFiltrationResolventSol1D_iff`, `PorousMedium.isFiltrationResolventSol1D_sub_const_iff`, `PorousMedium.IsFiltrationResolventSol1D.ae_eq`, `PorousMedium.IsFiltrationResolventSol1D.comp_add_right`.
- `PorousMedium.tendstoUniformlyOn_of_monotone_tendsto`, `PorousMedium.exists_subseq_pde_of_seq`.
- `PorousMedium.bddResolvent`, `PorousMedium.bddResolvent_spec`, `PorousMedium.bddResolvent_mono`, `PorousMedium.bddResolvent_norm_sub_le`, `PorousMedium.bddResolvent_eq_of_sol`, `PorousMedium.bddResolvent_translate_le`, `PorousMedium.bddResolvent_tail_le`.

**Literature-linked results**

- *theorem, close match* — Proves L1-inter-L-infinity uniqueness, Dini monotone uniform convergence, Kolmogorov-Riesz sequential stability, and L1 contraction estimates for bounded-datum one-dimensional filtration resolvents. (17 declarations; Otto 1996; Carrillo 1999)

**Sources**: [Vázquez 2006](https://doi.org/10.1093/acprof:oso/9780198569039.001.0001), *The Porous Medium Equation: Mathematical Theory*; [Barbu 2009](https://doi.org/10.1007/978-1-4419-5542-5), *Nonlinear Differential Equations of Monotone Types in Banach Spaces*; [Otto 1996](https://doi.org/10.1006/jdeq.1996.0155), *L1-Contraction and Uniqueness for Quasilinear Elliptic–Parabolic Equations*; [Carrillo 1999](https://doi.org/10.1007/s002050050152), *Entropy Solutions for Nonlinear Degenerate Problems*


### Bénilan–Crandall–Pierre Well-Posedness, Smoothing, and Cutoff Convergence

`PaperLib.Analysis.PorousMedium.BenilanCrandallPierre` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PorousMedium/BenilanCrandallPierre.lean) · 60 public theorems · 9 definitions · 1,486 lines

Flags: **1 megatheorem** (stated, not proved) · 12 results depend on megatheorems · 3 formalization caveats

Canonical pillar module for Bénilan–Crandall–Pierre (BCP) growing Cauchy theory and compactly-constant cutoff approximation for the slow-diffusion porous medium equation `u_t = Δ(u^m)` (`m > 1`) on `ℝ^d`, together with standard-Lean-axioms proofs of the degenerate quadratic blowup barrier, `PorousMedium.bcp_linfty_smoothing` (via `LInfSmoothing`), domain predicates, base cases, sharpness counterexamples, and `@[megatheorem_corollary]` consequences of `PorousMedium.bcp_cauchy_wellPosedness` (including `pme_compactly_constant_cauchy_decay` via `FarFieldDecay` and `pme_cutoff_local_c2_convergence` via `CutoffConvergence`).

**Megatheorems (literature results taken as axioms)**

- `bcp_cauchy_wellPosedness` — Bénilan–Crandall–Pierre Growing Cauchy Well-Posedness, Order Comparison, and Smooth Positive Pressure Regularity [Pierre 1982; Aronson & Caffarelli 1983; Vázquez 2006]

**Main declarations**

- Standard Lean axioms declarations: quadratic blowup barrier & sharpness (`quadraticBlowupRate`, `quadraticLowerBarrier`, `quadraticLowerBarrier_satisfies_pde`, `isWeakDensitySolOn_quadraticLowerBarrier`, `isBCPSolutionOn_quadraticLowerBarrier`, `not_isClassicalPressureSolOn_quadraticLowerBarrier`, `not_isDistributionalLaplacianLowerBound_zero_neg_one`, `not_isWeakDensitySolOn_time`); local `L^∞` smoothing `bcp_linfty_smoothing`; domain predicates, base cases, and sharpness counterexamples (`IsConstantOutsideBall`, `IsClassicalBCPSolOn`, `HasGradHessBoundOn`, `HasFarFieldPressureDecay`, `IsCompactCutoffApprox`, `TendstoSpatialC2At`, `pme_compactly_constant_cauchy_decay_const_base`, `not_pme_compactly_constant_cauchy_decay_of_superquadratic`, `pme_cutoff_local_c2_convergence_const_base`, `not_pme_cutoff_local_c2_convergence_of_zero_cutoff`).
- `megatheorem` pillar: `PorousMedium.bcp_cauchy_wellPosedness`.
- `@[megatheorem_corollary]` consequences of `bcp_cauchy_wellPosedness`: `bcpExistenceConst`, `bcpExistenceConst_pos`, `exists_bcp_solution_of_inBCPClass`, `bcp_ae_comparison`, `bcp_ae_uniqueness`, `bcp_continuous_comparison`, `bcp_pressure_comparison`, `bcp_quadraticLowerBarrier_le`, `bcp_coercive_quadratic_lower_bound`, `exists_bcp_classical_pressure_solution`, `pme_compactly_constant_cauchy_decay`, `pme_cutoff_local_c2_convergence`.

**Literature-linked results**

- *theorem, close match* — Proves directly under standard Lean axioms (via LInfSmoothing) the Benilan-Crandall-Pierre local L-infinity smoothing bound (Indiana Univ. Math. J. 33 (1984), 51-87, Lemma 2.1) from bcpNorm under a distributional Laplacian lower bound. (1 declaration; Pierre 1982; Aronson & Caffarelli 1983; Vázquez 2006)
- *theorem, close match* — Axiomatized as a PaperLib megatheorem. States the Benilan-Crandall-Pierre Cauchy well-posedness (Indiana Univ. Math. J. 33 (1984), 51-87, Main Theorem), L1-local comparison, and smooth positive pressure regularity pillar for slow-diffusion porous medium equations under optimal quadratic initial growth. (1 declaration; Pierre 1982; Aronson & Caffarelli 1983; Vázquez 2006)
- *theorem, close match* — Proves as a corollary of bcp_cauchy_wellPosedness (via FarFieldDecay) global classical pressure existence, uniform positive lower bounds, and far-field spatial decay for slow-diffusion porous medium Cauchy problems with smooth initial pressure constant outside a compact ball. (1 declaration; Ladyzhenskaya, Solonnikov & Ural'tseva 1968; Vázquez 2006)
- *theorem, close match* — Proves as a corollary of bcp_cauchy_wellPosedness (via CutoffConvergence) local spatial C2 convergence on [0, eta] for lifted compactly-supported cutoff approximations of classical Benilan-Crandall-Pierre porous medium pressure solutions under uniform gradient and Hessian bounds. (1 declaration; DiBenedetto & Friedman 1985; DiBenedetto & Friedman 1984; Ladyzhenskaya, Solonnikov & Ural'tseva 1968; Vázquez 2006)
- *theorem, close match* — Derives strict positivity of the canonical Benilan-Crandall-Pierre existence-horizon constant bcpExistenceConst d m for slow-diffusion exponents exceeding 1 from the axiomatized Cauchy well-posedness megatheorem. (1 declaration; Pierre 1982; Aronson & Caffarelli 1983)
- *theorem, close match* — Extracts existence of a Benilan-Crandall-Pierre distributional Cauchy solution up to the optimal quadratic-growth existence horizon bcpTime for initial data in InBCPClass as a megatheorem corollary. (1 declaration; Pierre 1982; Aronson & Caffarelli 1983)
- *theorem, close match* — Derives almost-everywhere spatial order preservation on positive time slices for slow-diffusion Benilan-Crandall-Pierre solutions with ordered initial data as a megatheorem corollary. (1 declaration; Pierre 1982; Aronson & Caffarelli 1983)
- *theorem, close match* — Deduces almost-everywhere uniqueness on positive time slices for Benilan-Crandall-Pierre porous medium solutions sharing almost-everywhere equal initial data via symmetric comparison. (1 declaration; Pierre 1982; Aronson & Caffarelli 1983)
- … 6 more in `data/results.jsonl.gz`

**Sources**: [Vázquez 2006](https://doi.org/10.1093/acprof:oso/9780198569039.001.0001), *The Porous Medium Equation: Mathematical Theory*; [Vázquez 2006](https://doi.org/10.1093/acprof:oso/9780199202973.001.0001), *Smoothing and Decay Estimates for Nonlinear Diffusion Equations*; [Pierre 1982](https://doi.org/10.1016/0362-546x(82)90086-4), *Uniqueness of the solutions of ut−Δϕ(u) = 0 with initial datum a measure*; [Aronson & Caffarelli 1983](https://doi.org/10.1090/s0002-9947-1983-0712265-1), *The Initial Trace of a Solution of the Porous Medium Equation*; [Ladyzhenskaya, Solonnikov & Ural'tseva 1968](https://doi.org/10.1090/mmono/023), *Linear and Quasi-linear Equations of Parabolic Type*; [DiBenedetto & Friedman 1985](https://doi.org/10.1515/crll.1985.357.1), *Hölder estimates for nonlinear degenerate parabolic systems*; [DiBenedetto & Friedman 1984](https://doi.org/10.1515/crll.1984.349.83), *Regularity of solutions of nonlinear degenerate parabolic systems*


### Crandall–Liggett Exponential Formula, Crandall–Tartar Lemma, and Kolmogorov–Riesz `L¹` Compactness

`PaperLib.Analysis.PorousMedium.CrandallLiggett` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PorousMedium/CrandallLiggett.lean) · 53 public theorems · 8 definitions · 1,446 lines

Flags: 3 formalization caveats

Reusable nonlinear evolution and `L¹` compactness foundations for degenerate parabolic PDEs:

1. **Accretive Resolvents & Crandall–Liggett Exponential Formula**: `IsAccretiveResolvent`, `HasBoundedGeneratorAt`, `accretiveDomain`, Kobayashi–Crandall–Liggett discrete grid comparison, the nonlinear contraction semigroup `crandallLiggettSemigroup` on real Banach spaces, and Trotter–Kato / Bénilan–Crandall uniform resolvent-to-semigroup convergence on `[0, T]`.
2. **Crandall–Tartar Lemma**: positive-part and `L¹` contraction inequalities together with the full three-way equivalence `crandallTartar_tfae`.
3. **Kolmogorov–Riesz `L¹(ℝ)` Precompactness**: sequential `L¹(ℝ)` precompactness via `TauCeti.isCompact_closure_of_comp_add_sub_of_unifTight`.
4. **Witnesses**: `expDecayResolvent` generating `exp (-t) • x`, negative witnesses for `IsAccretiveResolvent` and `HasBoundedGeneratorAt`, a Crandall–Tartar translation witness, and sharpness counterexamples (`translatingBump`, `oscillatingBump`) for Kolmogorov–Riesz.

**Main declarations**

- Resolvents & grid bounds: `IsAccretiveResolvent`, `HasBoundedGeneratorAt`, `accretiveDomain`, `IsAccretiveResolvent.hasBoundedGeneratorAt_resolvent`, `IsAccretiveResolvent.norm_iter_sub_iter_self_le`, `IsAccretiveResolvent.norm_iter_sub_iter_le`
- Semigroup & stability: `crandallLiggettApprox`, `crandallLiggettSemigroup`, `IsAccretiveResolvent.tendsto_crandallLiggettApprox`, `IsAccretiveResolvent.tendsto_iter_resolvent_div`, `IsAccretiveResolvent.norm_crandallLiggettSemigroup_sub_iter_le`, `IsAccretiveResolvent.norm_crandallLiggettSemigroup_sub_le`, `IsAccretiveResolvent.norm_crandallLiggettSemigroup_sub_self_le`, `IsAccretiveResolvent.continuousOn_crandallLiggettSemigroup`, `IsAccretiveResolvent.crandallLiggettSemigroup_add`, `tendstoUniformlyOn_crandallLiggettSemigroup_of_tendsto_resolvent`
- Crandall–Tartar: `crandallTartar_posPart_le`, `crandallTartar_abs_le`, `crandallTartar_tfae`
- Kolmogorov–Riesz: `exists_subseq_tendsto_L1_of_kolmogorovRiesz`
- Witnesses: `expDecayResolvent`, `isAccretiveResolvent_expDecayResolvent`, `crandallLiggettSemigroup_expDecayResolvent`, `not_isAccretiveResolvent_two_smul`, `not_hasBoundedGeneratorAt_zeroResolvent`, `crandallTartar_translation_witness`, `translatingBump`, `translatingBump_no_L1_subseq`, `oscillatingBump`, `oscillatingBump_no_L1_subseq`

**Literature-linked results**

- *theorem, close match* — Proves the Crandall-Liggett Cauchy rate and exponential generation theorem, the Crandall-Tartar order-preservation lemma for integral-conserving L1 contractions, and Kolmogorov-Riesz L1 compactness criteria. (53 declarations; Crandall & Liggett 1971; Crandall & Tartar 1980)

**Sources**: [Barbu 2009](https://doi.org/10.1007/978-1-4419-5542-5), *Nonlinear Differential Equations of Monotone Types in Banach Spaces*; [Showalter 2013](https://doi.org/10.1090/surv/049), *Monotone Operators in Banach Space and Nonlinear Partial Differential Equations*; [Crandall & Liggett 1971](https://doi.org/10.2307/2373376), *Generation of Semi-Groups of Nonlinear Transformations on General Banach Spaces*; [Crandall & Tartar 1980](https://doi.org/10.1090/s0002-9939-1980-0553381-x), *Some Relations Between Nonexpansive and Order Preserving Mappings*


### Cell Reconstruction, Uniform Bounds, and Compactness Helpers

`PaperLib.Analysis.PorousMedium.FiltrationCell1D` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PorousMedium/FiltrationCell1D.lean) · 16 public theorems · 2 definitions · 1,052 lines

Flags: 1 formalization caveat

Piecewise-constant cell reconstruction `stepCell1D` and `uScheme` for the coupled finite-difference scheme `FiltrationGrid1D`, together with uniform `L¹`, `BV`, time-continuity, and tightness bounds, a diagonal Kolmogorov–Riesz `L¹(ℝ)` compactness helper, finite-difference approximation lemmas, and discrete summation by parts for `uGrid`.

**Main declarations**

- `PorousMedium.stepCell1D`, `PorousMedium.integral_Iic_stepCell1D_sub`, `PorousMedium.integral_abs_stepCell1D_sub_shift`, `PorousMedium.integral_tail_stepCell1D_le`: piecewise-constant cell reconstruction and exact `L¹`, antiderivative, shift, and tail bounds.
- `PorousMedium.uScheme`, `PorousMedium.uScheme_uniform_bounds`: piecewise-constant cell density associated to `uGrid` and uniform `L¹`, `BV`, time-continuity, tightness, and antiderivative bounds.
- `PorousMedium.exists_diag_subseq_L1_of_kolmogorovRiesz`, `PorousMedium.second_diff_approx_c2`, `PorousMedium.discrete_ibp_uGrid`: diagonal `L¹(ℝ)` compactness, second-difference approximation, and discrete summation-by-parts helpers.

**Literature-linked results**

- *theorem, close match* — Proves L1 norm conservation, spatial translation equicontinuity, discrete antiderivative comparison, and L1 bounds for piecewise-constant cell reconstructions of the one-dimensional filtration scheme. (16 declarations; DiBenedetto & Hoff 1984; Carrillo 1999)

**Sources**: [Vázquez 2006](https://doi.org/10.1093/acprof:oso/9780198569039.001.0001), *The Porous Medium Equation: Mathematical Theory*; [DiBenedetto 1993](https://doi.org/10.1007/978-1-4612-0895-2), *Degenerate Parabolic Equations*; [DiBenedetto & Hoff 1984](https://doi.org/10.1090/s0002-9947-1984-0743729-3), *An interface tracking algorithm for the porous medium equation*; [Carrillo 1999](https://doi.org/10.1007/s002050050152), *Entropy Solutions for Nonlinear Degenerate Problems*


### Distributional Solutions of the 1D Filtration Equation

`PaperLib.Analysis.PorousMedium.FiltrationDistributional1D` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PorousMedium/FiltrationDistributional1D.lean) · 20 public theorems · 2 definitions · 1,481 lines

Distributional formulation (`d.ent`) of the 1D filtration equation `u_t - (Ψ(u))_{xx} = 0` on `ℝ × (0, T]` for continuous nonlinearities `Ψ : ℝ → ℝ` and initial data `u₀ : ℝ → ℝ`, together with horizon monotonicity, initial-trace recovery (`u(·, 0) = u₀` a.e.), classical-to-distributional verification (`r.smooth`), and positive/negative witnesses.

**Main declarations**

- `PorousMedium.IsSmoothCompactInitTest1D`: space-time smooth test functions on `ℝ × [0, T)`.
- `PorousMedium.IsDistributionalFiltrationSol1D`: distributional solutions in `C([0, T]; L¹(ℝ)) ∩ L^∞(ℝ × [0, T])`.
- `PorousMedium.isDistributionalFiltrationSol1D_sub_const_iff`: invariance under shifting `Ψ` by a constant.
- `PorousMedium.IsDistributionalFiltrationSol1D.mono_horizon`: restriction to smaller time horizons.
- `PorousMedium.IsDistributionalFiltrationSol1D.integral_terminal_sub_init`: integrated-to-`T` distributional identity for `C^∞` spatially compactly supported test functions.
- `PorousMedium.IsDistributionalFiltrationSol1D.sub_integral_terminal`: cancellation of initial data for the difference of two distributional solutions with the same initial datum.
- `PorousMedium.IsDistributionalFiltrationSol1D.ae_eq_init`: recovery of `u(·, 0) = u₀` a.e.
- `PorousMedium.isDistributionalFiltrationSol1D_of_classical`: classical `C^{2,1}` solutions are distributional solutions (`r.smooth`).
- `PorousMedium.ae_eq_zero_of_forall_integral_mul_contDiff_compact`, `PorousMedium.tendsto_setIntegral_abs_comp_sub`, `PorousMedium.continuousOn_integral_mul_compact`: reusable compact-test `L¹`/`L^∞` continuity and duality helpers.
- Positive and negative witnesses for `IsSmoothCompactInitTest1D` and `IsDistributionalFiltrationSol1D`.

**Literature-linked results**

- *theorem, close match* — Proves vector-space closure of admissible space-time test functions together with horizon restriction, constant-state preservation, and L1 continuity properties of one-dimensional distributional filtration solutions. (20 declarations; Pierre 1982; Carrillo 1999)

**Sources**: [Vázquez 2006](https://doi.org/10.1093/acprof:oso/9780198569039.001.0001), *The Porous Medium Equation: Mathematical Theory*; [DiBenedetto 1993](https://doi.org/10.1007/978-1-4612-0895-2), *Degenerate Parabolic Equations*; [Pierre 1982](https://doi.org/10.1016/0362-546x(82)90086-4), *Uniqueness of the solutions of ut−Δϕ(u) = 0 with initial datum a measure*; [Carrillo 1999](https://doi.org/10.1007/s002050050152), *Entropy Solutions for Nonlinear Degenerate Problems*


### Brézis–Crandall 1D Elliptic `L¹ ∩ L^∞` Uniqueness

`PaperLib.Analysis.PorousMedium.FiltrationElliptic1D` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PorousMedium/FiltrationElliptic1D.lean) · 2 public theorems · 0 definitions · 1,154 lines

Elliptic Fourier-sine Galerkin duality and `L¹(ℝ) ∩ L^∞(ℝ)` uniqueness for the resolvent difference equation `w - lam * q_{xx} = 0` under the monotone sign pairing `0 ≤ w * q`.

**Main declarations**

- `PorousMedium.elliptic_uniqueness_1D`: Brézis–Crandall (1979) `L¹ ∩ L^∞` elliptic uniqueness.

**Literature-linked results**

- *theorem, close match* — Proves spatial cutoff remainder bounds and Brezis-Crandall L1-inter-L-infinity uniqueness for the one-dimensional stationary filtration difference equation under monotone sign pairing. (2 declarations; Otto 1996; Pierre 1982)

**Sources**: [Vázquez 2006](https://doi.org/10.1093/acprof:oso/9780198569039.001.0001), *The Porous Medium Equation: Mathematical Theory*; [Barbu 2009](https://doi.org/10.1007/978-1-4419-5542-5), *Nonlinear Differential Equations of Monotone Types in Banach Spaces*; [Otto 1996](https://doi.org/10.1006/jdeq.1996.0155), *L1-Contraction and Uniqueness for Quasilinear Elliptic–Parabolic Equations*; [Pierre 1982](https://doi.org/10.1016/0362-546x(82)90086-4), *Uniqueness of the solutions of ut−Δϕ(u) = 0 with initial datum a measure*


### Backward Fourier–Sine Galerkin ODE and Time Mollification in 1D

`PaperLib.Analysis.PorousMedium.FiltrationGalerkin1D` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PorousMedium/FiltrationGalerkin1D.lean) · 21 public theorems · 2 definitions · 1,268 lines

Flags: 1 formalization caveat

Time-continuity helpers, piecewise-constant time stepping, existence and energy estimates for the backward time-frozen Fourier–sine Galerkin ODE, and time-mollification passage to the limit for distributional solutions of the 1D filtration equation.

**Main declarations**

- `PorousMedium.stepIdx`, `PorousMedium.stepNode`: piecewise-constant uniform time-grid indexing and nodes on `[0, T)`.
- `PorousMedium.exists_backward_galerkin_ode`: Carathéodory existence, `L^∞` bounds, and discrete energy identity for the backward Fourier–sine Galerkin ODE.
- `PorousMedium.mollify_galerkin_and_pass_limit`: time-mollification duality identity passing from smooth compact test functions to Galerkin solutions.

**Literature-linked results**

- *theorem, close match* — Proves interval-integrability helpers, backward Fourier-sine Galerkin ODE existence and energy bounds, and time-mollification convergence for one-dimensional parabolic Holmgren duality. (21 declarations; Otto 1996; Carrillo 1999)

**Sources**: [Vázquez 2006](https://doi.org/10.1093/acprof:oso/9780198569039.001.0001), *The Porous Medium Equation: Mathematical Theory*; [Showalter 2013](https://doi.org/10.1090/surv/049), *Monotone Operators in Banach Space and Nonlinear Partial Differential Equations*; [Otto 1996](https://doi.org/10.1006/jdeq.1996.0155), *L1-Contraction and Uniqueness for Quasilinear Elliptic–Parabolic Equations*; [Carrillo 1999](https://doi.org/10.1007/s002050050152), *Entropy Solutions for Nonlinear Degenerate Problems*


### Coupled Explicit Finite-Difference Grid for the 1D Filtration Equation

`PaperLib.Analysis.PorousMedium.FiltrationGrid1D` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PorousMedium/FiltrationGrid1D.lean) · 34 public theorems · 8 definitions · 1,272 lines

Flags: 1 formalization caveat

Under standard Lean axioms, discrete finite-difference infrastructure for the 1D filtration equation `u_t = (Ψ(u))_{xx}` and its integrated viscous Burgers-type potential `v_t - Ψ'(v_x) v_{xx} = 0`:

- Smooth monotone clamping `smoothClamp` and globally Lipschitz `C²` modified flux `modΨ`.
- Coupled 3-point finite-difference schemes `vGrid` (`schemeGN`) and `uGrid` (`schemeStepU`) satisfying global CFL monotonicity, nonnegativity, `L^∞` preservation, compact support propagation, discrete `L¹` contraction, discrete `BV` and `L¹`-in-time Lipschitz bounds, discrete second-moment bounds, and uniform equicontinuity of `v^N`.

**Main declarations**

- `PorousMedium.smoothClamp`, `PorousMedium.deriv_modPsi_global_bound`: smooth clamping on `[0, M]`.
- `PorousMedium.schemeDx`, `PorousMedium.schemeDt`, `PorousMedium.schemeGN`, `PorousMedium.schemeStepU`, `PorousMedium.vGrid`, `PorousMedium.uGrid`: coupled scheme definitions and step identities.
- `PorousMedium.uGrid_zero_bounds`, `PorousMedium.uGrid_prop_ind`, `PorousMedium.uGrid_tv_and_time_bounds`, `PorousMedium.discrete_second_moment_bound`, `PorousMedium.vGrid_bounds_and_equicont`: uniform a priori estimates on `uGrid` and `vGrid`.
- Positive and negative witnesses `PorousMedium.schemeStepU_const_witness` and `PorousMedium.not_schemeStepU_mono_of_cfl_violated`.

**Literature-linked results**

- *theorem, close match* — Proves CFL monotonicity, discrete comparison, L-infinity and total-variation preservation, and discrete summation-by-parts identities for the coupled one-dimensional filtration grid scheme. (34 declarations; DiBenedetto & Hoff 1984; Knerr 1977)

**Sources**: [Vázquez 2006](https://doi.org/10.1093/acprof:oso/9780198569039.001.0001), *The Porous Medium Equation: Mathematical Theory*; [DiBenedetto 1993](https://doi.org/10.1007/978-1-4612-0895-2), *Degenerate Parabolic Equations*; [DiBenedetto & Hoff 1984](https://doi.org/10.1090/s0002-9947-1984-0743729-3), *An interface tracking algorithm for the porous medium equation*; [Knerr 1977](https://doi.org/10.1090/s0002-9947-1977-0492856-3), *The Porous Medium Equation in One Dimension*


### Holmgren Galerkin Duality Splitting and Energy Error Bounds in 1D

`PaperLib.Analysis.PorousMedium.FiltrationHolmgren1D` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PorousMedium/FiltrationHolmgren1D.lean) · 11 public theorems · 0 definitions · 986 lines

Reusable splitting identities, interval-integrability lemmas, and `L²`-energy Cauchy–Schwarz error bounds for the time-frozen backward Fourier–sine Galerkin approximation of the 1D filtration equation `u_t - (Ψ(u))_{xx} = 0` on `[-2R, 2R] × [0, T]`.

**Main declarations**

- `PorousMedium.intervalIntegrable_a_sineBasis_mul`: spatial interval-integrability of `a(x) s_k(x) s_j(x)`.
- `PorousMedium.abs_integral_sqrt_a_S_mul_le`: Cauchy–Schwarz bound against `∫ a S^2`.
- `PorousMedium.intervalIntegrable_step_mul_S`: time interval-integrability for piecewise-constant diffusivity pairings against `S`.
- `PorousMedium.holmgren_step_splitting_at_t`: pointwise-in-time decomposition into projection, time-discretization, diffusivity regularization, and cutoff errors.
- `PorousMedium.holmgren_step_rem_bound`: time-integrated Cauchy–Schwarz remainder bound for step discretization and diffusivity regularization errors.
- `PorousMedium.holmgren_B1_bound`: time-integrated Fourier–sine projection remainder bound.
- `PorousMedium.holmgren_B2_bound`: time-integrated `w`-step time-discretization remainder bound.
- `PorousMedium.holmgren_Da_bound`: time-integrated diffusivity regularization remainder bound.
- `PorousMedium.holmgren_B3_bound`: time-integrated `q`-step time-discretization remainder bound.

**Literature-linked results**

- *theorem, close match* — Proves interval-integrability lemmas, time-frozen Fourier-sine Galerkin duality splitting identities, and Cauchy-Schwarz L2 energy remainder bounds for one-dimensional filtration uniqueness. (11 declarations; Pierre 1982; Otto 1996)

**Sources**: [Vázquez 2006](https://doi.org/10.1093/acprof:oso/9780198569039.001.0001), *The Porous Medium Equation: Mathematical Theory*; [Showalter 2013](https://doi.org/10.1090/surv/049), *Monotone Operators in Banach Space and Nonlinear Partial Differential Equations*; [Pierre 1982](https://doi.org/10.1016/0362-546x(82)90086-4), *Uniqueness of the solutions of ut−Δϕ(u) = 0 with initial datum a measure*; [Otto 1996](https://doi.org/10.1006/jdeq.1996.0155), *L1-Contraction and Uniqueness for Quasilinear Elliptic–Parabolic Equations*


### Distributional Limit of the Coupled Cell Density Scheme

`PaperLib.Analysis.PorousMedium.FiltrationLimit1D` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PorousMedium/FiltrationLimit1D.lean) · 1 public theorems · 0 definitions · 1,443 lines

Completes the Kolmogorov–Riesz diagonal compactness extraction, `Lp ℝ 1` Cauchy completeness argument on `[0, T]`, and discrete summation-by-parts passage to the distributional limit `IsDistributionalFiltrationSol1D Ψ u₀ u_bar T` for `uScheme`.

**Main declarations**

- `PorousMedium.exists_distributional_sol_of_uScheme`: constructs a distributional solution `u_bar` of `u_t - (Ψ(u))_{xx} = 0` on `ℝ × (0, T]` whose spatial antiderivative agrees with the Barles–Souganidis scheme limit `vLim` on `ℝ × [0, T]`.

**Literature-linked results**

- *theorem, close match* — Proves existence of a distributional solution to the one-dimensional filtration equation as the space-time L1 limit of the coupled piecewise-constant cell-density scheme. (1 declaration; DiBenedetto & Hoff 1984; Carrillo 1999)

**Sources**: [Vázquez 2006](https://doi.org/10.1093/acprof:oso/9780198569039.001.0001), *The Porous Medium Equation: Mathematical Theory*; [DiBenedetto 1993](https://doi.org/10.1007/978-1-4612-0895-2), *Degenerate Parabolic Equations*; [DiBenedetto & Hoff 1984](https://doi.org/10.1090/s0002-9947-1984-0743729-3), *An interface tracking algorithm for the porous medium equation*; [Carrillo 1999](https://doi.org/10.1007/s002050050152), *Entropy Solutions for Nonlinear Degenerate Problems*


### Stationary 1D Filtration Resolvent and Bénilan–Crandall Stability

`PaperLib.Analysis.PorousMedium.FiltrationResolvent1D` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PorousMedium/FiltrationResolvent1D.lean) · 18 public theorems · 2 definitions · 897 lines

Flags: 1 formalization caveat

Construction of the canonical `L¹(ℝ)` Crandall–Bénilan resolvent `filtrationResolvent1D Ψ lam = (I - lam * ∂_{xx} ∘ Ψ)⁻¹` (`0 < lam`, guarded as the identity for `lam ≤ 0` or non-continuous / non-monotone `Ψ`) for any continuous nondecreasing `Ψ : ℝ → ℝ`:

1. **`L^∞`-Truncation Extension & Resolvent API**: `exists_filtrationResolventSol1D_approx`, `filtrationResolvent1D`, PDE satisfaction on `L¹ ∩ L^∞`, order preservation, `L¹` nonexpansivity, Crandall–Liggett resolvent identity, `IsAccretiveResolvent`, dense accretive domain, and Crandall–Bénilan resolvent stability `tendsto_filtrationResolvent1D`.
2. **Witnesses**: zero nonlinearity, zero datum, nonnegativity preservation, concrete smooth linear witness, and sharpness of `0 < lam`.

**Main declarations**

- `PorousMedium.exists_filtrationResolventSol1D_approx`, `PorousMedium.filtrationResolvent1D`, `PorousMedium.filtrationResolvent1D_of_nonpos`, `PorousMedium.filtrationResolvent1D_pde`, `PorousMedium.filtrationResolvent1D_eq_of_sol`, `PorousMedium.filtrationResolvent1D_mono`, `PorousMedium.filtrationResolvent1D_norm_sub_le`, `PorousMedium.filtrationResolvent1D_resolvent_eq`, `PorousMedium.isAccretiveResolvent_filtrationResolvent1D`, `PorousMedium.closure_accretiveDomain_filtrationResolvent1D`, `PorousMedium.tendsto_filtrationResolvent1D`.
- Witnesses: `PorousMedium.filtrationResolvent1D_zero_nonlinearity`, `PorousMedium.filtrationResolvent1D_zero`, `PorousMedium.filtrationResolvent1D_nonneg_of_nonneg`, `PorousMedium.filtrationResolvent1D_linear_witness`, `PorousMedium.not_isFiltrationResolventSol1D_of_neg_lam`.

**Literature-linked results**

- *theorem, close match* — Proves existence via bounded-datum truncation, L1 accretivity, order preservation, mass conservation, and L-infinity bounds for the one-dimensional stationary filtration resolvent. (18 declarations; Crandall & Liggett 1971; Otto 1996)

**Sources**: [Vázquez 2006](https://doi.org/10.1093/acprof:oso/9780198569039.001.0001), *The Porous Medium Equation: Mathematical Theory*; [Barbu 2009](https://doi.org/10.1007/978-1-4419-5542-5), *Nonlinear Differential Equations of Monotone Types in Banach Spaces*; [Crandall & Liggett 1971](https://doi.org/10.2307/2373376), *Generation of Semi-Groups of Nonlinear Transformations on General Banach Spaces*; [Otto 1996](https://doi.org/10.1006/jdeq.1996.0155), *L1-Contraction and Uniqueness for Quasilinear Elliptic–Parabolic Equations*


### Smooth-Data Distributional-to-Viscosity Correspondence via Coupled Finite Differences

`PaperLib.Analysis.PorousMedium.FiltrationScheme1D` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PorousMedium/FiltrationScheme1D.lean) · 9 public theorems · 0 definitions · 1,209 lines

Pure-proof under standard Lean axioms of the smooth-data distributional-to-viscosity correspondence, bridging `SmoothBoundedSubsol1D` to `IsParabolicViscositySubsol1D` and proving that for `Ψ ∈ C²(ℝ)` nondecreasing (`Ψ 0 = 0`) and nonnegative `u₀ ∈ C_c^∞(ℝ)`, the spatial antiderivative `v(x, t) = ∫_{-∞}^x u(y, t) dy` of the distributional solution `u` is the bounded uniformly continuous viscosity solution of `v_t - Ψ'(v_x) v_{xx} = 0` with initial datum `v₀(x) = ∫_{-∞}^x u₀(y) dy`.

**Main declarations**

- `PorousMedium.isParabolicViscositySubsol1D_of_smoothBoundedSubsol1D`, `PorousMedium.isParabolicViscositySupersol1D_of_smoothBoundedSubsol1D_neg`: viscosity bridge lemmas upgrading `TauCeti.PDE.SmoothBoundedSubsol1D` (with semicontinuity and continuous operator) to `IsParabolicViscositySubsol1D` / `IsParabolicViscositySupersol1D`.
- `PorousMedium.vScheme_tendstoLocallyUniformly_viscSol`, `PorousMedium.isParabolicViscositySol1D_modPsi_to_Psi`: locally uniform Barles–Souganidis convergence of the potential scheme and transfer from clamped `modΨ` to `Ψ`.
- `PorousMedium.filtration_visc_of_smooth`: smooth-data distributional-to-viscosity correspondence (`UniformContinuousOn`, global bound, and `TauCeti.PDE.IsParabolicViscositySol1D`).
- Positive and negative witnesses for the viscosity bridge lemmas and `filtration_visc_of_smooth`.

**Literature-linked results**

- *theorem, close match* — Proves locally uniform convergence of the integrated finite-difference potential scheme to parabolic viscosity solutions and establishes the smooth-data distributional-to-viscosity correspondence in one dimension. (9 declarations; Crandall, Ishii & Lions 1992; DiBenedetto & Hoff 1984)

**Sources**: [Vázquez 2006](https://doi.org/10.1093/acprof:oso/9780198569039.001.0001), *The Porous Medium Equation: Mathematical Theory*; [DiBenedetto 1993](https://doi.org/10.1007/978-1-4612-0895-2), *Degenerate Parabolic Equations*; [Crandall, Ishii & Lions 1992](https://doi.org/10.1090/s0273-0979-1992-00266-5), *User’s guide to viscosity solutions of second order partial differential equations*; [DiBenedetto & Hoff 1984](https://doi.org/10.1090/s0002-9947-1984-0743729-3), *An interface tracking algorithm for the porous medium equation*


### 1D Filtration Semigroup, Bénilan–Crandall Stability, and ZKB Uniqueness

`PaperLib.Analysis.PorousMedium.FiltrationSemigroup1D` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PorousMedium/FiltrationSemigroup1D.lean) · 20 public theorems · 1 definitions · 1,485 lines

Global `L¹(ℝ)` semigroup `filtrationSemigroup1D` for `u_t - (Ψ(u))_{xx} = 0` generated via the Crandall–Liggett exponential formula from `filtrationResolvent1D Ψ`, identification with distributional solutions `IsDistributionalFiltrationSol1D`, Bénilan–Crandall continuous-dependence stability (`t.bc2`), distributional existence and uniqueness for the 1D ZKB (Barenblatt) profile (`l.barenblatt`), and positive/negative witnesses.

**Main declarations**

- `PorousMedium.filtrationSemigroup1D`, `PorousMedium.filtrationSemigroup1D_def`, `PorousMedium.filtrationSemigroup1D_zero`, `PorousMedium.filtrationSemigroup1D_of_nonpos`, `PorousMedium.filtrationSemigroup1D_norm_sub_le`, `PorousMedium.filtrationSemigroup1D_add`, `PorousMedium.continuousOn_filtrationSemigroup1D`, `PorousMedium.filtrationSemigroup1D_mono`, `PorousMedium.filtrationSemigroup1D_ae_abs_le`, `PorousMedium.filtrationSemigroup1D_integral_eq`, `PorousMedium.filtrationSemigroup1D_isDistributionalFiltrationSol1D`.
- `PorousMedium.filtration_benilan_crandall_1D`, `PorousMedium.tendsto_sSup_filtration_benilan_crandall_1D`: Bénilan–Crandall stability (`t.bc2`).
- `PorousMedium.zkbProfile_isDistributionalFiltrationSol1D`, `PorousMedium.zkbProfile_distributional_uniqueness`: ZKB (Barenblatt) distributional existence and uniqueness (`l.barenblatt`).
- Positive and negative witnesses for semigroup stability and hypothesis sharpness.

**Literature-linked results**

- *theorem, close match* — Proves L1 contraction, semigroup composition, order preservation, identification with one-dimensional distributional filtration solutions, and Barenblatt source-solution uniqueness. (20 declarations; Crandall & Liggett 1971; Carrillo 1999)

**Sources**: [Vázquez 2006](https://doi.org/10.1093/acprof:oso/9780198569039.001.0001), *The Porous Medium Equation: Mathematical Theory*; [Barbu 2009](https://doi.org/10.1007/978-1-4419-5542-5), *Nonlinear Differential Equations of Monotone Types in Banach Spaces*; [Crandall & Liggett 1971](https://doi.org/10.2307/2373376), *Generation of Semi-Groups of Nonlinear Transformations on General Banach Spaces*; [Carrillo 1999](https://doi.org/10.1007/s002050050152), *Entropy Solutions for Nonlinear Degenerate Problems*


### Parabolic Brézis–Crandall `L¹ ∩ L^∞` Uniqueness in 1D

`PaperLib.Analysis.PorousMedium.FiltrationUniqueness1D` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PorousMedium/FiltrationUniqueness1D.lean) · 3 public theorems · 0 definitions · 929 lines

Brézis–Crandall (1979) `L¹(ℝ) ∩ L^∞(ℝ)` uniqueness (`s.firstsol`) for distributional solutions of the 1D filtration equation `u_t - (Ψ(u))_{xx} = 0` on `ℝ × (0, T]`, proved via time-frozen regularized backward Fourier–sine Galerkin duality, time-mollification from `FiltrationGalerkin1D`, and the cutoff remainder bounds from `FiltrationElliptic1D`.

**Main declarations**

- `PorousMedium.filtration_distributional_uniqueness_1D`: Brézis–Crandall (1979) uniqueness in `C([0, T]; L¹(ℝ)) ∩ L^∞(ℝ × [0, T])` for continuous nondecreasing `Ψ : ℝ → ℝ`.
- `PorousMedium.filtration_uniqueness_zero_nonlinearity_witness`: positive uniqueness witness for `Ψ = 0`.
- `PorousMedium.not_filtration_uniqueness_at_zero_horizon`: negative witness showing `0 < T` is sharp for `IsDistributionalFiltrationSol1D`.

**Literature-linked results**

- *theorem, close match* — Proves Brezis-Crandall uniqueness for bounded integrable distributional solutions of the one-dimensional filtration equation on positive time horizons together with zero-nonlinearity and zero-horizon witnesses. (3 declarations; Pierre 1982; Otto 1996)

**Sources**: [Vázquez 2006](https://doi.org/10.1093/acprof:oso/9780198569039.001.0001), *The Porous Medium Equation: Mathematical Theory*; [Barbu 2009](https://doi.org/10.1007/978-1-4419-5542-5), *Nonlinear Differential Equations of Monotone Types in Banach Spaces*; [Pierre 1982](https://doi.org/10.1016/0362-546x(82)90086-4), *Uniqueness of the solutions of ut−Δϕ(u) = 0 with initial datum a measure*; [Otto 1996](https://doi.org/10.1006/jdeq.1996.0155), *L1-Contraction and Uniqueness for Quasilinear Elliptic–Parabolic Equations*


### Distributional-to-Viscosity Correspondence for the 1D Filtration Equation

`PaperLib.Analysis.PorousMedium.FiltrationViscosity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PorousMedium/FiltrationViscosity.lean) · 6 public theorems · 0 definitions · 1,054 lines

Complete proof under standard Lean axioms of the general one-dimensional distributional-to-viscosity correspondence:

1. **Smooth Approximation Helpers**: mollification of a nondecreasing `Ψ ∈ C¹(ℝ)` with `Ψ 0 = 0` by shrinking normalized bumps produces nondecreasing `Ψ_k ∈ C^∞(ℝ)` with `Ψ_k 0 = 0` such that `Ψ_k → Ψ` pointwise and `Ψ_k' → Ψ'` locally uniformly on `ℝ`; cutoff-and-mollification of any nonnegative `u₀ ∈ L¹(ℝ) ∩ L^∞(ℝ)` produces nonnegative `u₀_k ∈ C_c^∞(ℝ)` converging to `u₀` in `L¹(ℝ)` with the same `L^∞` bound.
2. **General Correspondence (`\label{t.id}`)**: combining smooth-data viscosity identification (`filtration_visc_of_smooth`), Bénilan–Crandall `C([0, T]; L¹(ℝ))` stability (`filtration_benilan_crandall_1D`), Crandall–Lions viscosity stability (`isParabolicViscositySubsol1D_of_tendstoLocallyUniformly`, `isParabolicViscositySupersol1D_of_tendstoLocallyUniformly`), and 1D parabolic comparison uniqueness (`parabolic_viscosity_uniqueness_1D`) proves that for any nondecreasing `Ψ ∈ C¹(ℝ)` with `Ψ 0 = 0`, any nonnegative `u₀ ∈ L¹(ℝ) ∩ L^∞(ℝ)`, and any `T > 0`, the spatial antiderivative `v(x, t) = ∫_{-∞}^x u(y, t) dy` of the unique distributional solution `u` of `u_t - (Ψ(u))_{xx} = 0` is the unique bounded uniformly continuous viscosity solution of `v_t - Ψ'(v_x) v_{xx} = 0` with initial datum `v₀(x) = ∫_{-∞}^x u₀(y) dy`.
3. **Porous Medium / Parabolic `p`-Laplace Corollary (`\label{c.id}`)**: specializes to `Ψ(r) = (1 / 2) * |r|^m * r` (`m > 0`), showing that any distributional solution `u` of `u_t - (1 / 2) (u^(m + 1))_{xx} = 0` with nonnegative `u₀ ∈ L¹(ℝ) ∩ L^∞(ℝ)` is a.e. nonnegative and its spatial antiderivative `v(x, t) = ∫_{-∞}^x u(y, t) dy` is the unique bounded uniformly continuous viscosity solution of `v_t - ((m + 1) / 2) |v_x|^m v_{xx} = 0`.
4. **Positive and Negative Witnesses**: concrete positive witnesses for `\label{t.id}` and `\label{c.id}` together with a negative witness showing monotonicity of `Ψ` cannot be dropped for degenerate ellipticity.

**Main declarations**

- `PorousMedium.filtration_antideriv_isParabolicViscositySol1D`: Theorem `\label{t.id}` — distributional-to-viscosity correspondence and uniqueness for `Ψ ∈ C¹(ℝ)` nondecreasing with `Ψ 0 = 0` and nonnegative `u₀ ∈ L¹(ℝ) ∩ L^∞(ℝ)`.
- `PorousMedium.pme_antideriv_isParabolicViscositySol1D`, `PorousMedium.pme_nonneg_antideriv_isParabolicViscositySol1D`: Corollary `\label{c.id}` — porous medium distributional solution to parabolic `p`-Laplace viscosity solution correspondence for `m > 0`.
- `PorousMedium.filtration_antideriv_zero_witness`, `PorousMedium.pme_antideriv_zkb_witness`, `PorousMedium.not_degenerateElliptic_of_neg_deriv`: positive and negative witnesses.

**Literature-linked results**

- *theorem, close match* — Proves that spatial antiderivatives of one-dimensional distributional filtration and porous-medium solutions are parabolic viscosity solutions of the integrated potential equation. (6 declarations; Crandall, Ishii & Lions 1992; Knerr 1977)

**Sources**: [Vázquez 2006](https://doi.org/10.1093/acprof:oso/9780198569039.001.0001), *The Porous Medium Equation: Mathematical Theory*; [DiBenedetto 1993](https://doi.org/10.1007/978-1-4612-0895-2), *Degenerate Parabolic Equations*; [Crandall, Ishii & Lions 1992](https://doi.org/10.1090/s0273-0979-1992-00266-5), *User’s guide to viscosity solutions of second order partial differential equations*; [Knerr 1977](https://doi.org/10.1090/s0002-9947-1977-0492856-3), *The Porous Medium Equation in One Dimension*


### Growing Cauchy Seminorms, Existence Horizon, and Scaled Pressure for the Porous Medium Equation

`PaperLib.Analysis.PorousMedium.GrowingCauchy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PorousMedium/GrowingCauchy.lean) · 67 public theorems · 11 definitions · 940 lines

Flags: 2 formalization caveats

Standard Lean axioms coordinate calculus helpers, Bénilan–Crandall–Pierre (BCP) growth seminorms, maximal existence horizon `bcpTime`, scaled pressure `scaledPressure m u = m u^(m - 1)`, quadratic-growth seminorm bounds, and superquadratic blowup counterexamples for the Cauchy problem of the slow-diffusion porous medium equation `u_t = Δ(u^m)` (`m > 1`) on `ℝ^d`.

**Main declarations**

- Coordinate calculus on `EuclideanSpace ℝ (Fin d)`: `PorousMedium.pDeriv`, `PorousMedium.gradNormSq`, `PorousMedium.hessFrobSq`, `PorousMedium.pDeriv_norm_sub_sq`, `PorousMedium.hessianMatrix_norm_sub_sq`, `PorousMedium.laplacian_norm_sub_sq`.
- Bénilan–Crandall–Pierre growth seminorms and maximal existence interval: `PorousMedium.bcpExponent`, `PorousMedium.bcpNorm`, `PorousMedium.bcpLimNorm`, `PorousMedium.InBCPClass`, `PorousMedium.bcpTime`, `PorousMedium.bcpInterval`, `PorousMedium.bcpNorm_lt_top_of_memLp_top`, `PorousMedium.InBCPClass.of_memLp_top`, `PorousMedium.bcpTime_pos`, `PorousMedium.bcpTime_eq_top_of_memLp_top`.
- Scaled pressure `v = m u^(m - 1)` and quadratic-growth bounds: `PorousMedium.scaledPressure`, `PorousMedium.scaledDensity`, `PorousMedium.bcpNorm_le_of_pressure_quadratic_growth`, `PorousMedium.inBCPClass_of_pressure_quadratic_growth`, `PorousMedium.bcpLimNorm_pos_of_quadratic_lower_bound`, `PorousMedium.bcpTime_lt_top_of_quadratic_lower_bound`.
- Sharpness counterexamples (under standard Lean axioms): `PorousMedium.not_inBCPClass_neg_one`, `PorousMedium.bcpNorm_eq_top_of_superquadratic_pressure`, `PorousMedium.not_inBCPClass_superquadratic_pressure`.

**Literature-linked results**

- *theorem, close match* — Proves monotonicity, subadditivity, asymptotic tail equivalence, InBCPClass membership criteria, and classical calculus identities for Benilan-Crandall-Pierre growth seminorms and scaled porous-medium pressure. (67 declarations; Aronson & Caffarelli 1983; Pierre 1982)

**Sources**: [Vázquez 2006](https://doi.org/10.1093/acprof:oso/9780198569039.001.0001), *The Porous Medium Equation: Mathematical Theory*; [Vázquez 2006](https://doi.org/10.1093/acprof:oso/9780199202973.001.0001), *Smoothing and Decay Estimates for Nonlinear Diffusion Equations*; [Aronson & Caffarelli 1983](https://doi.org/10.1090/s0002-9947-1983-0712265-1), *The Initial Trace of a Solution of the Porous Medium Equation*; [Pierre 1982](https://doi.org/10.1016/0362-546x(82)90086-4), *Uniqueness of the solutions of ut−Δϕ(u) = 0 with initial datum a measure*


### Classical, Weak, and BCP Solution Predicates and Bridges (under standard Lean axioms)

`PaperLib.Analysis.PorousMedium.GrowingWeak` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PorousMedium/GrowingWeak.lean) · 21 public theorems · 4 definitions · 1,014 lines

Standard Lean axioms classical pressure, distributional weak density, and Bénilan–Crandall–Pierre (BCP) strong-weak Cauchy solution predicates for the porous medium equation `u_t = Δ(u^m)` (`m > 1`), together with integration-by-parts classical-to-weak bridges, quadratic-growth BCP bridges, base-case solutions, and sharpness counterexamples.

**Main declarations**

- Solution and distributional predicates: `PorousMedium.IsClassicalPressureSolOn`, `PorousMedium.IsWeakDensitySolOn`, `PorousMedium.IsBCPSolutionOn`, `PorousMedium.IsDistributionalLaplacianLowerBound`, plus `.mono` and `.timeShift` invariance.
- Bridges (under standard Lean axioms) from classical `C²` / smooth positive solutions to distributional / BCP forms: `PorousMedium.isDistributionalLaplacianLowerBound_of_laplacian_rpow_ge`, `PorousMedium.isWeakDensitySolOn_of_pointwise_pde`, `PorousMedium.IsClassicalPressureSolOn.isWeakDensitySolOn`, `PorousMedium.IsClassicalPressureSolOn.isBCPSolutionOn_of_quadratic_growth`.
- Base-case (under standard Lean axioms) equilibrium solutions: `PorousMedium.isBCPSolutionOn_const`, `PorousMedium.isBCPSolutionOn_zero`.

**Literature-linked results**

- *theorem, close match* — Proves horizon monotonicity, time-shift invariance, classical-to-weak density bridges, and distributional integration-by-parts equivalences for growing porous medium solutions. (21 declarations; Aronson & Caffarelli 1983; DiBenedetto & Friedman 1984)

**Sources**: [Vázquez 2006](https://doi.org/10.1093/acprof:oso/9780198569039.001.0001), *The Porous Medium Equation: Mathematical Theory*; [Vázquez 2006](https://doi.org/10.1093/acprof:oso/9780199202973.001.0001), *Smoothing and Decay Estimates for Nonlinear Diffusion Equations*; [Aronson & Caffarelli 1983](https://doi.org/10.1090/s0002-9947-1983-0712265-1), *The Initial Trace of a Solution of the Porous Medium Equation*; [DiBenedetto & Friedman 1984](https://doi.org/10.1515/crll.1984.349.83), *Regularity of solutions of nonlinear degenerate parabolic systems*


### One-Dimensional Exponential Green's Kernel for the Helmholtz Operator

`PaperLib.Analysis.PorousMedium.HelmholtzKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PorousMedium/HelmholtzKernel.lean) · 33 public theorems · 2 definitions · 588 lines

Flags: 1 formalization caveat

Reusable Layer 3 theory for the 1D Helmholtz resolvent `(1 - α ∂_{xx})⁻¹` (`0 < α`) on `ℝ`, represented as convolution against the two-sided exponential kernel `expGreenKernel α x = (2 * √α)⁻¹ * exp (-|x| / √α)` (guarded as `0` for `α ≤ 0`).

**Main declarations**

- `PorousMedium.expGreenKernel`: the 1D Helmholtz Green's kernel `(1 - α ∂_{xx})⁻¹`, with explicit API (`expGreenKernel_def`, `expGreenKernel_of_pos`, `expGreenKernel_of_nonpos`, `expGreenKernel_nonneg`, `expGreenKernel_pos`, `expGreenKernel_neg`, `expGreenKernel_le`, `continuous_expGreenKernel`, `integrable_expGreenKernel`, `integral_expGreenKernel`).
- `PorousMedium.expGreenConv`: convolution `∫ y, expGreenKernel α (x - y) * g y` against `expGreenKernel α`, with `L¹` integrability, comparison monotonicity (`expGreenConv_mono`), pointwise `L^∞` / interval preservation (`expGreenConv_le_const`, `const_le_expGreenConv`, `abs_expGreenConv_le`), Young's `L¹` contraction (`integral_abs_expGreenConv_le`), mass conservation (`integral_expGreenConv`), linearity, and translation equivariance.
- `PorousMedium.integral_expGreenKernel_mul_helmholtz` and `PorousMedium.integral_expGreenConv_mul_helmholtz`: distributional Helmholtz inversion `(1 - α ∂_{xx}) (expGreenConv α g) = g` against compactly supported `C^∞` test functions.
- Witnesses: `PorousMedium.expGreenKernel_one_zero`, `PorousMedium.not_integral_expGreenKernel_of_nonpos`, `PorousMedium.expGreenConv_nonneg_of_nonneg`, and `PorousMedium.expGreenConv_indicator_pos`.

**Literature-linked results**

- *theorem, close match* — Proves unit L1 normalization, positivity, Lp contraction bounds, distributional second-derivative resolvent inversion, and maximum-principle bounds for one-dimensional Helmholtz convolution. (33 declarations; Crandall & Liggett 1971; Otto 1996)

**Sources**: [Vázquez 2006](https://doi.org/10.1093/acprof:oso/9780198569039.001.0001), *The Porous Medium Equation: Mathematical Theory*; [Showalter 2013](https://doi.org/10.1090/surv/049), *Monotone Operators in Banach Space and Nonlinear Partial Differential Equations*; [Crandall & Liggett 1971](https://doi.org/10.2307/2373376), *Generation of Semi-Groups of Nonlinear Transformations on General Banach Spaces*; [Otto 1996](https://doi.org/10.1006/jdeq.1996.0155), *L1-Contraction and Uniqueness for Quasilinear Elliptic–Parabolic Equations*


### Logarithmic Radial Smooth Cutoff Functions

`PaperLib.Analysis.PorousMedium.LogRadialCutoff` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PorousMedium/LogRadialCutoff.lean) · 52 public theorems · 5 definitions · 1,206 lines

Reusable smooth compactly supported radial cutoff functions on `EuclideanSpace ℝ (Fin d)` built from `Real.smoothTransition` via a squared transition profile evaluated at the regularized logarithmic radius `(1 / 2) * Real.log (1 + ‖x‖ ^ 2)`.

**Main declarations**

- `PorousMedium.logRadialWidth`: transition width `L = 4 * sup |H'| + 1` built from `Real.smoothTransition`.
- `PorousMedium.logRadialProfile`: 1D squared transition profile `ψ_R(u) = H((R + L - u) / L)^2`, with smoothness, support regions, `(ψ_R')^2 ≤ ψ_R`, and `R`-independent `C^1`/`C^2` bounds.
- `PorousMedium.logRadialCutoff`, `PorousMedium.logRadialOuterRadius`, `PorousMedium.logRadialAnnulusWidth`: `d`-dimensional logarithmic radial cutoff `φ_n` on `EuclideanSpace ℝ (Fin d)` with exact first and second Fréchet derivatives, gradient bounds `PorousMedium.sum_fderiv_logRadialCutoff_sq_le` and `PorousMedium.norm_fderiv_logRadialCutoff_sq_le`, uniform Hessian bounds `PorousMedium.exists_hessian_logRadialCutoff_bound` and `PorousMedium.exists_abs_hessian_logRadialCutoff_bound`, and the packaged sequence theorem `PorousMedium.exists_logRadialCutoff_seq`.
- `PorousMedium.exists_grad_sq_mul_logRadialCutoff_le`, `PorousMedium.exists_hessian_sq_mul_logRadialCutoff_le`: uniform product-rule gradient and Hessian bounds for `v₀ * logRadialCutoff d n`.
- `PorousMedium.logRadialCutoff_finTwo_witness`, `PorousMedium.quadratic_satisfies_cutoff_bounds`: nontrivial witnesses on `EuclideanSpace ℝ (Fin 2)`.

**Literature-linked results**

- *theorem, close match* — Proves smoothness, compact ball support, pointwise unit bounds, and quantitative spatial gradient and Laplacian decay estimates for logarithmic radial cutoffs. (52 declarations; Aronson & Caffarelli 1983; DiBenedetto & Friedman 1985)

**Sources**: [Vázquez 2006](https://doi.org/10.1093/acprof:oso/9780198569039.001.0001), *The Porous Medium Equation: Mathematical Theory*; [DiBenedetto 1993](https://doi.org/10.1007/978-1-4612-0895-2), *Degenerate Parabolic Equations*; [Aronson & Caffarelli 1983](https://doi.org/10.1090/s0002-9947-1983-0712265-1), *The Initial Trace of a Solution of the Porous Medium Equation*; [DiBenedetto & Friedman 1985](https://doi.org/10.1515/crll.1985.357.1), *Hölder estimates for nonlinear degenerate parabolic systems*


### Porous-Medium Pressure Transformation, Darcy Flux, PQV Bounds, and Weak Solutions

`PaperLib.Analysis.PorousMedium.Pressure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PorousMedium/Pressure.lean) · 99 public theorems · 19 definitions · 1,067 lines

Flags: 3 formalization caveats

Reusable analytical foundations for the porous medium equation with Fisher–KPP reaction `u_t = Δ(u^m) + u (1 - u)` (`m > 1`) in `ℝ^N`: pressure/density transformations, Darcy flux calculus, PQV reaction bounds and Riccati barrier, radial/Euclidean/convection PME operators, and `N`-dimensional weak solutions on `EuclideanSpace ℝ (Fin N)`.

**Public declarations** (extracted from source; the module docstring lists none)

`pmePressureEquilibrium`, `pmePressureEquilibrium_def`, `pmePressureEquilibrium_pos`, `one_lt_pmePressureEquilibrium`, `pmePressure`, `pmePressure_def`, `pmePressure_zero`, `pmePressure_one`, `mul_pmePressure`, `pmePressure_nonneg`, `pmePressure_pos`, `pmePressure_pos_iff`, `strictMonoOn_pmePressure`, `pmePressure_le_pmePressure`, `pmePressure_lt_pmePressure`, `pmeDensity`, `pmeDensity_def`, `pmeDensity_zero`, `pmeDensity_equilibrium`, `pmeDensity_nonneg`, `pmeDensity_pos`, `pmeDensity_pos_iff`, `pmeDensity_pmePressure`, `pmePressure_pmeDensity`, `strictMonoOn_pmeDensity`, `pmeDensity_le_pmeDensity`, `pmeDensity_le_one_of_le_equilibrium`, `pmeNormalizedReaction`, `pmeNormalizedReaction_def`, `pmeNormalizedReaction_zero`, `pmeNormalizedReaction_equilibrium`, `pmeNormalizedReaction_nonneg`, `pmePressureReaction`, `pmePressureReaction_def`, `pmePressureReaction_eq_mul_normalizedReaction`, `pmePressureReaction_zero`, `pmePressureReaction_equilibrium`, `pmePressureReaction_pmePressure`, `pmePressureReaction_nonneg`, `hasDerivAt_pmePressure` …

**Literature-linked results**

- *theorem, close match* — Proves pressure-density inversion identities, Darcy flux calculus, sharp PQV reaction lower bounds, Riccati ODE barrier estimates, radial-Euclidean operator equivalences, and classical-to-weak integration by parts. (99 declarations; de Pablo & Vázquez 1991; Aronson & Peletier 1981)

**Sources**: [Vázquez 2006](https://doi.org/10.1093/acprof:oso/9780198569039.001.0001), *The Porous Medium Equation: Mathematical Theory*; [DiBenedetto 1993](https://doi.org/10.1007/978-1-4612-0895-2), *Degenerate Parabolic Equations*; [de Pablo & Vázquez 1991](https://doi.org/10.1016/0022-0396(91)90021-z), *Travelling waves and finite propagation in a reaction-diffusion equation*; [Aronson & Peletier 1981](https://doi.org/10.1016/0022-0396(81)90065-6), *Large time behaviour of solutions of the porous medium equation in bounded domains*


### Regularized 1D Filtration Resolvent and Uniform A-Priori Estimates

`PaperLib.Analysis.PorousMedium.RegResolvent1D` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PorousMedium/RegResolvent1D.lean) · 30 public theorems · 7 definitions · 1,251 lines

Flags: 1 formalization caveat

Reusable Steklov–Lipschitz regularization and whole-line Helmholtz contraction infrastructure for the 1D Crandall–Bénilan resolvent `(I - lam * ∂_{xx} ∘ Ψ)⁻¹`:

1. **Steklov–Lipschitz Regularization (`regPsi`, `regPsiInv`)**: truncation `clampPsi`, Steklov smoothing + strong monotonization `regPsi`, bi-Lipschitz monotone inverse `regPsiInv`, and uniform convergence on `[-M, M]` as `δ → 0⁺`.
2. **Whole-Line Helmholtz Contraction (`regSolQ`, `regSolV`)**: Banach fixed point on `Lp ℝ 1 volume` via `expGreenConv` (`HelmholtzKernel`), `L^∞` bounds, mass conservation, monotonicity, `L¹` contraction (`crandallTartar_abs_le`), translation equivariance, weak PDE, and uniform tail tightness via `smoothCutoff`.
3. **Witnesses**: zero-datum witness and explicit strong-monotonicity / Lipschitz bounds for `regPsi`.

**Main declarations**

- `PorousMedium.regPsi`, `PorousMedium.regPsiInv`, `PorousMedium.regPsiInv_spec`, `PorousMedium.tendstoUniformlyOn_regPsi`.
- `PorousMedium.regSolQ`, `PorousMedium.regSolV`, `PorousMedium.integrable_regSolV`, `PorousMedium.regSolV_zero`, `PorousMedium.regSolV_ae_abs_le`, `PorousMedium.regSolV_integral_eq`, `PorousMedium.regSolV_mono`, `PorousMedium.regSolV_integral_abs_sub_le`, `PorousMedium.regSolV_translate_le`, `PorousMedium.regSolV_pde`, `PorousMedium.regSolV_tail_le`.
- `PorousMedium.ae_le_of_tendsto_L1`, `PorousMedium.ae_ge_of_tendsto_L1`, `PorousMedium.tendsto_Lp_one_iff_integral_abs`, `PorousMedium.tail_integral_le_of_pde`, `PorousMedium.abs_tail_le_of_pos_neg_pdes`, `PorousMedium.kolmogorovRiesz_hyps_of_resolvent_bounds`.
- Witnesses: `PorousMedium.regPsi_id_eq`, `PorousMedium.regSolV_zero_witness`.

**Literature-linked results**

- *theorem, close match* — Proves bi-Lipschitz monotonicity of Steklov-regularized nonlinearities, Banach fixed-point existence in L1, classical C2 regularity, and uniform L1 contraction and L-infinity bounds. (30 declarations; Crandall & Liggett 1971; Otto 1996)

**Sources**: [Vázquez 2006](https://doi.org/10.1093/acprof:oso/9780198569039.001.0001), *The Porous Medium Equation: Mathematical Theory*; [Barbu 2009](https://doi.org/10.1007/978-1-4419-5542-5), *Nonlinear Differential Equations of Monotone Types in Banach Spaces*; [Crandall & Liggett 1971](https://doi.org/10.2307/2373376), *Generation of Semi-Groups of Nonlinear Transformations on General Banach Spaces*; [Otto 1996](https://doi.org/10.1006/jdeq.1996.0155), *L1-Contraction and Uniqueness for Quasilinear Elliptic–Parabolic Equations*


### Dirichlet Sine Basis, Smooth Cutoffs, and Elliptic Regularization Helpers in 1D

`PaperLib.Analysis.PorousMedium.SineBasis1D` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PorousMedium/SineBasis1D.lean) · 46 public theorems · 7 definitions · 937 lines

Flags: 3 formalization caveats

Reusable 1D Fourier-sine orthonormal basis on `[-L, L]`, smooth spatial cutoffs, regularized diffusivity weights, and interval-integral Cauchy–Schwarz bounds supporting Brézis–Crandall elliptic and parabolic uniqueness proofs.

**Main declarations**

- `PorousMedium.sineFreq`, `PorousMedium.sineBasis`: `L²([-L, L])`-normalized Dirichlet sine basis.
- `PorousMedium.hasSum_sq_integral_mul_sineBasis`: Parseval identity for the sine basis.
- `PorousMedium.sineProj`: `N`-mode Dirichlet sine projection and `L²` / `H¹` energy bounds.
- `PorousMedium.smoothCutoff`: smooth radial cutoff on `[-2R, 2R]` equal to `1` on `[-R, R]`.
- `PorousMedium.regDiffusivityPoint`: uniformly elliptic truncated ratio `min(q/w, 1/ε) + ε`.
- `PorousMedium.intervalIntegral_sq_mul_le`, `PorousMedium.abs_intervalIntegral_mul_le_sqrt`: interval-integral Cauchy–Schwarz inequalities.

**Literature-linked results**

- *theorem, close match* — Proves Dirichlet boundary vanishing, eigenvalue differentiation identities, L2 orthonormality and Bessel bounds for the sine basis, smooth cutoff derivative estimates, and diffusivity bounds. (46 declarations; Otto 1996; Aronson & Peletier 1981)

**Sources**: [Vázquez 2006](https://doi.org/10.1093/acprof:oso/9780198569039.001.0001), *The Porous Medium Equation: Mathematical Theory*; [Showalter 2013](https://doi.org/10.1090/surv/049), *Monotone Operators in Banach Space and Nonlinear Partial Differential Equations*; [Otto 1996](https://doi.org/10.1006/jdeq.1996.0155), *L1-Contraction and Uniqueness for Quasilinear Elliptic–Parabolic Equations*; [Aronson & Peletier 1981](https://doi.org/10.1016/0022-0396(81)90065-6), *Large time behaviour of solutions of the porous medium equation in bounded domains*


### Free Boundaries, Critical Wavefronts, Newman–Aronson Profiles, and Blocking Barriers

`PaperLib.Analysis.PorousMedium.Wavefront` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PorousMedium/Wavefront.lean) · 127 public theorems · 13 definitions · 1,195 lines

Flags: 2 formalization caveats

Reusable one-dimensional and radial free-boundary analysis for the porous medium equation with Fisher–KPP reaction `u_t = Δ(u^m) + u (1 - u)` (`m > 1`): radial and one-dimensional interfaces, Darcy's free-boundary law, critical traveling wavefronts, the exact `m = 2` Newman–Aronson convection wavefront family, and self-similar Barenblatt blocking supersolutions.

**Main declarations**

- Interfaces & Darcy's law: `radialInterface`, `rightInterface`, `IsDarcyFreeBoundary`, `lipschitzOnWith_of_isDarcyFreeBoundary`, `abs_interface_sub_le_of_isDarcyFreeBoundary`
- Critical wavefronts: `IsCriticalWavefrontProfile`, `IsCriticalWavefront`, `IsCriticalWavefront.isCriticalWavefrontProfile`, `IsCriticalWavefrontProfile.uniformContinuous`, `IsCriticalWavefront.tendsto_deriv_rpow_nhdsLT_zero`, `IsCriticalWavefront.continuous_deriv_rpow`
- `m = 2` Newman–Aronson family: `newmanAronsonLambda`, `newmanAronsonSpeed`, `newmanAronsonWavefront`, `newmanAronsonPressure`, `contDiff_newmanAronsonSpeed`, `hasDerivAt_newmanAronsonSpeed`, `lipschitzWith_newmanAronsonSpeed`, `convectionPMEOperator_newmanAronsonPressure_eq_zero`, `isCriticalWavefront_newmanAronsonWavefront_zero`
- Blocking barriers: `blockingInterface`, `blockingSupersolution`, `shiftedBlockingInterface`, `shiftedBlockingSupersolution`, `blockingSupersolution_malthusian_pde`, `radialPMEOperator_blockingSupersolution_nonneg`, `radialPMEOperator_shiftedBlockingSupersolution_nonneg`, `blockingSupersolution_calibration`

**Literature-linked results**

- *theorem, close match* — Proves Lipschitz interface regularity under Darcy's law, sharp slope behavior of critical wavefronts, exact PDE satisfaction for the Newman-Aronson family, and Malthusian supersolution bounds for blocking barriers. (127 declarations; de Pablo & Vázquez 1991; Aronson & Weinberger 1978; Knerr 1977)

**Sources**: [Vázquez 2006](https://doi.org/10.1093/acprof:oso/9780198569039.001.0001), *The Porous Medium Equation: Mathematical Theory*; [Vázquez 2006](https://doi.org/10.1093/acprof:oso/9780199202973.001.0001), *Smoothing and Decay Estimates for Nonlinear Diffusion Equations*; [de Pablo & Vázquez 1991](https://doi.org/10.1016/0022-0396(91)90021-z), *Travelling waves and finite propagation in a reaction-diffusion equation*; [Aronson & Weinberger 1978](https://doi.org/10.1016/0001-8708(78)90130-5), *Multidimensional nonlinear diffusion arising in population genetics*; [Knerr 1977](https://doi.org/10.1090/s0002-9947-1977-0492856-3), *The Porous Medium Equation in One Dimension*


### One-Dimensional ZKB (Barenblatt) Solution of the Porous Medium Equation

`PaperLib.Analysis.PorousMedium.ZkbOneDim` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PorousMedium/ZkbOneDim.lean) · 50 public theorems · 7 definitions · 1,271 lines

Flags: 1 formalization caveat

Explicit self-similar ZKB (Zakharov–Kuznetsov–Burgers / Barenblatt–Pattle) source solution `Û(x, t; θ)` of the one-dimensional porous medium equation `u_t = (1 / 2) (u^(m + 1))_{xx}` for all real exponents `m > 0`, together with its support radius `Π^θ(t)`, total mass conservation, affine Beta law identification at unit time, classical and distributional PDE verification for time-shifted profiles, `L¹` continuity, and properties of its spatial antiderivative.

**Main declarations**

- `PorousMedium.zkbRho`, `PorousMedium.zkbConstD`, `PorousMedium.zkbRadius`: ZKB exponent parameter `ρ = m / (2 (m + 2))`, normalizing constant `D`, and free-boundary radius `Π^θ(t)`.
- `PorousMedium.zkbProfile`: 1D ZKB profile `Û(x, t; θ)` for `m > 0`, `θ > 0`, `t > 0`, extended by `0` for `t ≤ 0`.
- `PorousMedium.integral_zkbProfile`: total mass conservation `∫ x, Û(x, t; θ) = θ`.
- `PorousMedium.setIntegral_Iic_zkbProfile_one_one`, `PorousMedium.cdf_map_betaMeasure_zkbProfile`: affine Beta distribution identification for `Û(·, 1; 1)`.
- `PorousMedium.zkbProfile_pde`, `PorousMedium.tendsto_integral_abs_sub_zkbProfile`, `PorousMedium.zkbProfile_distributional_pde`: classical PDE on the open support, `L¹` time continuity, and distributional solution identity for shifted ZKB profiles.
- `PorousMedium.zkbAntiderivEps`: integrated time-shifted ZKB profile `∫_{-∞}^x Û(y, t + ε; θ) dy` with tail values, spatial monotonicity and Lipschitz continuity, joint continuity, and `ε → 0⁺` limit.

**Literature-linked results**

- *theorem, close match* — Proves mass conservation, compact support within zkbRadius, self-similar scaling, spatial L1 initial-trace convergence to Dirac mass multiples, and distributional porous-medium solution properties of zkbProfile. (50 declarations; Pattle 1959; Carrillo & Toscani 2000; Knerr 1977)

**Sources**: [Vázquez 2006](https://doi.org/10.1093/acprof:oso/9780198569039.001.0001), *The Porous Medium Equation: Mathematical Theory*; [Vázquez 2006](https://doi.org/10.1093/acprof:oso/9780199202973.001.0001), *Smoothing and Decay Estimates for Nonlinear Diffusion Equations*; [Pattle 1959](https://doi.org/10.1093/qjmam/12.4.407), *Diffusion from an instantaneous point source with a concentration-dependent coefficient*; [Carrillo & Toscani 2000](https://doi.org/10.1512/iumj.2000.49.1756), *Asymptotic L^1-decay of solutions of the porous medium equation to self-similarity*; [Knerr 1977](https://doi.org/10.1090/s0002-9947-1977-0492856-3), *The Porous Medium Equation in One Dimension*


