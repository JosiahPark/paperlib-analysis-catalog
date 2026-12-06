# Parabolic Dirichlet

Area `PaperLib.Analysis.ParabolicDirichlet` of DeepMind's PaperLib: 13 modules, 237 public theorems, 44 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BackwardDuhamel` | 4 | Backward Duhamel Potential and Classical `C^{1, 2}` Backward Heat Equation |
| `CylinderSchauder` | 15 | Cylinder Drift Retractions, Cutoffs, and Schauder Bounds for Backward Penalized PDEs |
| `Defs` | 36 | Parabolic Dirichlet Domains, Hölder–Lipschitz Drifts, and Fundamental Solutions |
| `DoublePenalizedLimit` | 12 | Double-Penalized Monotone Limit Kernel on Bounded Space-Time Domains |
| `ForwardPathChain` | 26 | Compact Domain Exhaustions, Cutoff Drifts, and Forward-Path Positivity Chaining |
| `FundamentalSolution` | 13 | Existence and Positivity of Parabolic Dirichlet Fundamental Solutions |
| `InteriorCompactness` | 14 | Interior Parabolic Schauder Compactness and Double-Penalized PDE Closure |
| `LeviHolder` | 3 | Spatial Hölder Regularity and Local-Agreement Stability of `leviResolvent` |
| `LeviSeed` | 36 | Global Drift-Potential Regularity and Levi's Backward Volterra Seed Kernel |
| `LeviSemigroup` | 15 | Backward Levi Semigroup Action and Maximum-Principle Helpers |
| `LeviVolterraSeries` | 14 | Iterated Levi Volterra Kernels and the Backward Resolvent Series |
| `ParabolicBarriers` | 31 | Backward Parabolic Comparison Principles and Barrier Functions |
| `WholeSpaceKernel` | 18 | Whole-Space Penalized Drift-Diffusion Fundamental Solution |

### Backward Duhamel Potential and Classical `C^{1, 2}` Backward Heat Equation

`PaperLib.Analysis.ParabolicDirichlet.BackwardDuhamel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParabolicDirichlet/BackwardDuhamel.lean) · 4 public theorems · 1 definitions · 817 lines

Flags: 1 formalization caveat

Backward Duhamel volume potential `backwardDuhamel` on `Ioo t u` and its classical `C^{1, 2}` regularity, spatial derivative representation, and backward heat equation `∂_t W + (1 / 2) Δ_x W = -Ψ` via splitting into a near-time `TauCeti.heatDuhamelPotential` term and a far-time heat-convolution term.

**Main declarations**

- `TauCeti.PDE.backwardDuhamel`, `TauCeti.PDE.backwardDuhamel_def`, `TauCeti.PDE.backwardDuhamel_of_le`, `TauCeti.PDE.backwardDuhamel_of_lt`.
- `TauCeti.PDE.hasDerivAt_and_contDiffAt_backwardDuhamel`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for backward Duhamel volume potential, classical C^(1,2) regularity, spatial derivatives, and inhomogeneous backward heat equation. (4 declarations; Dressel 1940; Dressel 1946; Friedman 1957; Fabes 1966)

**Sources**: [Ladyzhenskaya, Solonnikov & Ural'tseva 1968](https://doi.org/10.1090/mmono/023), *Linear and Quasi-linear Equations of Parabolic Type*; [Eidelman, Kochubei & Ivasyshen 2004](https://doi.org/10.1007/978-3-0348-7844-9), *Analytic Methods in the Theory of Differential and Pseudo-Differential Equations of Parabolic Type*; [Dressel 1940](https://doi.org/10.1215/s0012-7094-40-00711-6), *The fundamental solution of the parabolic equation*; [Dressel 1946](https://doi.org/10.1215/s0012-7094-46-01307-5), *The fundamental solution of the parabolic equation, II*; [Friedman 1957](https://doi.org/10.1215/s0012-7094-57-02450-x), *Classes of solutions of linear systems of partial differential equations of parabolic type*; [Fabes 1966](https://doi.org/10.4064/sm-28-1-81-131), *Singular integrals and partial differential equations of parabolic type*


### Cylinder Drift Retractions, Cutoffs, and Schauder Bounds for Backward Penalized PDEs

`PaperLib.Analysis.ParabolicDirichlet.CylinderSchauder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParabolicDirichlet/CylinderSchauder.lean) · 15 public theorems · 8 definitions · 1,443 lines

This module develops cylinder coefficient retractions, explicit polynomial concentric cylinder cutoffs, and uniform interior cylinder Schauder estimates for backward penalized parabolic drift-diffusion equations `∂_t v + (1 / 2) Δ_x v + D_x v (b(t, x)) - V(t, x) v = 0`:

1. **Penalized backward PDE predicate and parabolic Hölder exponent**: `TauCeti.PDE.SolvesBackwardPenalizedAt` and `TauCeti.PDE.parabolicDriftExponent`.
2. **Global slab Hölder coefficients and cylinder drift retraction**: `TauCeti.PDE.exists_holderSpace_of_global_space_lip_time_holder` and `TauCeti.PDE.exists_global_drift_holderSpace_of_isParabolicDriftOn_cylinder`.
3. **Concentric polynomial cylinder cutoffs and uniform cylinder Schauder bound**: `TauCeti.PDE.exists_parabolic_cylinder_cutoff_rpow_bound` and `TauCeti.PDE.exists_cylinder_cutoff_parabolicC2Holder_bound`.

**Main declarations**

- `TauCeti.PDE.SolvesBackwardPenalizedAt`, `TauCeti.PDE.solvesBackwardPenalizedAt_iff`, `TauCeti.PDE.solvesBackwardPenalizedAt_zero`, `TauCeti.PDE.parabolicDriftExponent`, `TauCeti.PDE.halfIdentityHolder`, `TauCeti.PDE.isUniformlyParabolic_halfIdentityHolder`.
- `TauCeti.PDE.exists_holderSpace_of_global_space_lip_time_holder`, `TauCeti.PDE.exists_global_drift_holderSpace_of_isParabolicDriftOn_cylinder`.
- `TauCeti.PDE.exists_parabolic_cylinder_cutoff_rpow_bound`, `TauCeti.PDE.exists_cylinder_cutoff_parabolicC2Holder_bound`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for cylinder drift retractions, polynomial concentric cutoffs, and uniform interior cylinder Schauder estimates for backward penalized parabolic equations. (15 declarations; Simon 1997; Il'in, Kalashnikov & Oleinik 1962; Wang 1992; Wang 1992)

**Sources**: [Krylov 1996](https://doi.org/10.1090/gsm/012), *Lectures on Elliptic and Parabolic Equations in Hölder Spaces*; [Lieberman 1996](https://doi.org/10.1142/3302), *Second Order Parabolic Differential Equations*; [Simon 1997](https://doi.org/10.1007/s005260050072), *Schauder estimates by scaling*; [Il'in, Kalashnikov & Oleinik 1962](https://doi.org/10.1070/rm1962v017n03abeh004115), *Linear Equations of the Second Order of Parabolic Type*; [Wang 1992](https://doi.org/10.1002/cpa.3160450103), *On the regularity theory of fully nonlinear parabolic equations: I*; [Wang 1992](https://doi.org/10.1002/cpa.3160450202), *On the regularity theory of fully nonlinear parabolic equations: II*


### Parabolic Dirichlet Domains, Hölder–Lipschitz Drifts, and Fundamental Solutions

`PaperLib.Analysis.ParabolicDirichlet.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParabolicDirichlet/Defs.lean) · 36 public theorems · 6 definitions · 571 lines

Canonical standard Lean axioms definitions and basic structural lemmas for non-autonomous parabolic drift-diffusion operators `∂_t + (1 / 2) Δ_x + ⟨b(t, x), ∇_x⟩` on bounded open space-time domains `Q ⊆ ℝ × EuclideanSpace ℝ ι`:

1. **Space-time domains and forward-in-time paths**: `TauCeti.PDE.spaceTimeSlice`, `TauCeti.PDE.IsBoundedOpenSpaceTime`, and `TauCeti.PDE.HasForwardPathIn`, together with the convexity-based path existence criterion `TauCeti.PDE.exists_forward_path_of_convex_slices` showing that a continuous spine inside `Q` between convex initial and terminal time slices yields a forward-in-time path connecting any pair of points in those slices.
2. **Parabolic drift regularity and backward Kolmogorov operator**: `TauCeti.PDE.IsParabolicDriftOn` (uniform boundedness, spatial Lipschitz continuity, and temporal `α`-Hölder continuity on `Q`) and `TauCeti.PDE.SolvesBackwardDriftHeatAt` using Mathlib's `HasDerivAt`, `ContDiffAt ℝ 2`, `fderiv`, and `Δ` (`InnerProductSpace.Laplacian`).
3. **Dirichlet fundamental solutions**: `TauCeti.PDE.IsParabolicDirichletFundamentalSolution`, characterizing the nonnegative, Borel measurable, sub-Markov transition density `p t x u y` supported on `{t < u} ∩ Q × Q`, satisfying the Chapman–Kolmogorov identity, solving the classical backward Kolmogorov PDE inside `Q`, converging to the Dirac delta as `(t, x) → (u⁻, x₀)`, and vanishing continuously at every regular parabolic boundary point admitting an exterior spatial cylinder.

**Main declarations**

- `TauCeti.PDE.spaceTimeSlice`, `TauCeti.PDE.IsBoundedOpenSpaceTime`, `TauCeti.PDE.HasForwardPathIn`, `TauCeti.PDE.exists_forward_path_of_convex_slices`.
- `TauCeti.PDE.IsParabolicDriftOn`, `TauCeti.PDE.SolvesBackwardDriftHeatAt`.
- `TauCeti.PDE.IsParabolicDirichletFundamentalSolution`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for bounded open space-time domains, Holder-Lipschitz drift-diffusion operators, and parabolic Dirichlet fundamental solution definitions. (36 declarations; Il'in, Kalashnikov & Oleinik 1962; Aronson 1967; Itô 1957; Friedman 1957)

**Sources**: [Stroock & Varadhan 1997](https://doi.org/10.1007/3-540-28999-2), *Multidimensional Diffusion Processes*; [Lieberman 1996](https://doi.org/10.1142/3302), *Second Order Parabolic Differential Equations*; [Il'in, Kalashnikov & Oleinik 1962](https://doi.org/10.1070/rm1962v017n03abeh004115), *Linear Equations of the Second Order of Parabolic Type*; [Aronson 1967](https://doi.org/10.1090/s0002-9904-1967-11830-5), *Bounds for the fundamental solution of a parabolic equation*; [Itô 1957](https://doi.org/10.1215/s0012-7094-57-02436-5), *A boundary value problem of partial differential equations of parabolic type*; [Friedman 1957](https://doi.org/10.1215/s0012-7094-57-02450-x), *Classes of solutions of linear systems of partial differential equations of parabolic type*


### Double-Penalized Monotone Limit Kernel on Bounded Space-Time Domains

`PaperLib.Analysis.ParabolicDirichlet.DoublePenalizedLimit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParabolicDirichlet/DoublePenalizedLimit.lean) · 12 public theorems · 6 definitions · 1,473 lines

Constructs the parabolic Dirichlet transition kernel `TauCeti.PDE.parabolicDirichletKernel` on a bounded open space-time domain `Q ⊆ ℝ × EuclideanSpace ℝ ι` as the two-stage monotone limit (`m → ∞` then `k → ∞`) of whole-space Levi penalized kernels `p_{k, m}` associated to localized drifts `localizedDrift Q b k` and exterior distance killing potentials `(m : ℝ) * killingProfile Q k`, and establishes its Borel measurability, sub-Markov integrability, Chapman–Kolmogorov identity, interior classical backward Kolmogorov PDE, local linear comparison bound against the unpenalized whole-space kernel, and exterior-cylinder boundary vanishing.

**Main declarations**

- `TauCeti.PDE.parabolicDirichletKernel`, `TauCeti.PDE.parabolicDirichletKernel_def`, `TauCeti.PDE.parabolicDirichletKernel_of_le`, `TauCeti.PDE.parabolicDirichletKernel_nonneg`, `TauCeti.PDE.parabolicDirichletKernel_eq_zero_of_not_mem`.
- `TauCeti.PDE.measurable_parabolicDirichletKernel`, `TauCeti.PDE.integrable_and_integral_parabolicDirichletKernel_le_one`, `TauCeti.PDE.parabolicDirichletKernel_chapman_kolmogorov`, `TauCeti.PDE.solvesBackwardDriftHeatAt_parabolicDirichletKernel`.
- `TauCeti.PDE.exists_parabolicDirichletKernel_slab_upper`, `TauCeti.PDE.exists_local_zero_sub_parabolicDirichletKernel_linear_bound`, `TauCeti.PDE.tendsto_parabolicDirichletKernel_boundary_zero`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for construction of the parabolic Dirichlet transition kernel as a two-stage monotone limit of whole-space penalized Levi kernels. (12 declarations; Itô 1957; Aronson 1967; Varadhan 1967; Il'in, Kalashnikov & Oleinik 1962)

**Sources**: [Stroock & Varadhan 1997](https://doi.org/10.1007/3-540-28999-2), *Multidimensional Diffusion Processes*; [Eidelman, Kochubei & Ivasyshen 2004](https://doi.org/10.1007/978-3-0348-7844-9), *Analytic Methods in the Theory of Differential and Pseudo-Differential Equations of Parabolic Type*; [Itô 1957](https://doi.org/10.1215/s0012-7094-57-02436-5), *A boundary value problem of partial differential equations of parabolic type*; [Aronson 1967](https://doi.org/10.1090/s0002-9904-1967-11830-5), *Bounds for the fundamental solution of a parabolic equation*; [Varadhan 1967](https://doi.org/10.1002/cpa.3160200210), *On the behavior of the fundamental solution of the heat equation with variable coefficients*; [Il'in, Kalashnikov & Oleinik 1962](https://doi.org/10.1070/rm1962v017n03abeh004115), *Linear Equations of the Second Order of Parabolic Type*


### Compact Domain Exhaustions, Cutoff Drifts, and Forward-Path Positivity Chaining

`PaperLib.Analysis.ParabolicDirichlet.ForwardPathChain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParabolicDirichlet/ForwardPathChain.lean) · 26 public theorems · 4 definitions · 1,303 lines

Self-contained geometric and analytic building blocks under standard Lean axioms for constructing Dirichlet fundamental solutions of `∂_t + (1 / 2) Δ_x + ⟨b(t, x), ∇_x⟩` on bounded open space-time domains `Q ⊆ ℝ × E` and propagating local short-time positivity along arbitrary continuous forward-in-time paths:

1. **Compact space-time domain exhaustion (`domainExhaustion`)**: Every bounded open space-time domain `Q ⊆ ℝ × E` (`[Nonempty E]`) has nonempty complement (`IsBoundedOpenSpaceTime.compl_nonempty`) and admits the canonical monotone dyadic interior exhaustion `domainExhaustion Q k = {q ∈ Q | 2 ^ (-k) < Metric.infDist q Qᶜ}` consisting of bounded open subsets (`isBoundedOpenSpaceTime_domainExhaustion`) with compact closures (`isCompact_closure_domainExhaustion`), strict compact nesting `closure (domainExhaustion Q k) ⊆ domainExhaustion Q (k + 1)` (`closure_domainExhaustion_subset`), and full union `⋃ k, domainExhaustion Q k = Q` (`iUnion_domainExhaustion`).
2. **Global localized parabolic drifts and Lipschitz killing profiles (`localizedDrift`, `killingProfile`, `exists_localized_drift_and_killing_pot`)**: Given `IsParabolicDriftOn Q α M L b`, distance-cutoff localization produces for each `k : ℕ` a globally defined drift `localizedDrift Q b k` bounded everywhere by the *same* `M` (`norm_localizedDrift_le`), globally `L_k`-Lipschitz in space and `L_k`-Hölder of exponent `α` in time (`IsParabolicDriftOn Set.univ α M L_k`), agreeing with `b` on `domainExhaustion Q (2 * k + 2)` (`localizedDrift_eq_of_mem_domainExhaustion`), paired with a `[0, 1]`-valued `1`-Lipschitz / `1`-Hölder killing potential profile `killingProfile Q k` vanishing precisely on `closure (domainExhaustion Q (2 * k + 1))` (`mem_closure_domainExhaustion_iff_killingProfile_eq_zero`) and uniformly bounded below by a positive constant `c_k > 0` outside `domainExhaustion Q (2 * k + 2)` (`exists_pos_le_killingProfile_of_notMem`).
3. **Piecewise-affine Lipschitz forward-path regularization and Chapman–Kolmogorov positivity chaining (`exists_lipschitzOnWith_forwardPathIn`, `pos_of_hasForwardPathIn_of_local_pos`, `pos_of_hasForwardPathIn_of_cylinder_lower_bound`)**: Every continuous forward-in-time path in an open set `Q` admits a Lipschitz approximation with fixed endpoints whose uniform `(η, 3η)` closed cylinders remain inside `Q`, allowing short-time interior cylinder positivity to chain across `N` steps via the Chapman–Kolmogorov identity.

**Main declarations**

- `TauCeti.PDE.IsBoundedOpenSpaceTime.compl_nonempty`.
- `TauCeti.PDE.domainExhaustion`, `TauCeti.PDE.domainExhaustion_def`, `TauCeti.PDE.mem_domainExhaustion`, `TauCeti.PDE.domainExhaustion_empty`, `TauCeti.PDE.domainExhaustion_subset`, `TauCeti.PDE.domainExhaustion_mono`, `TauCeti.PDE.isBoundedOpenSpaceTime_domainExhaustion`, `TauCeti.PDE.closure_domainExhaustion_subset`, `TauCeti.PDE.isCompact_closure_domainExhaustion`, `TauCeti.PDE.iUnion_domainExhaustion`.
- `TauCeti.PDE.domainCutoff`, `TauCeti.PDE.domainCutoff_def`, `TauCeti.PDE.localizedDrift`, `TauCeti.PDE.localizedDrift_def`, `TauCeti.PDE.localizedDrift_zero`, `TauCeti.PDE.localizedDrift_eq_zero_of_notMem`, `TauCeti.PDE.localizedDrift_eq_of_mem_domainExhaustion`, `TauCeti.PDE.norm_localizedDrift_le`.
- `TauCeti.PDE.killingProfile`, `TauCeti.PDE.killingProfile_def`, `TauCeti.PDE.killingProfile_bounds`, `TauCeti.PDE.abs_killingProfile_sub_le_space`, `TauCeti.PDE.abs_killingProfile_sub_le_time`, `TauCeti.PDE.mem_closure_domainExhaustion_iff_killingProfile_eq_zero`, `TauCeti.PDE.exists_pos_le_killingProfile_of_notMem`, `TauCeti.PDE.exists_localized_drift_and_killing_pot`.
- `TauCeti.PDE.exists_lipschitzOnWith_forwardPathIn`, `TauCeti.PDE.pos_of_hasForwardPathIn_of_local_pos`, `TauCeti.PDE.pos_of_hasForwardPathIn_of_cylinder_lower_bound`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for compact space-time domain exhaustions, cutoff drifts, and forward-path positivity chaining for parabolic Dirichlet kernels. (26 declarations; Aronson 1967; Varadhan 1967; Li & Yau 1986; Itô 1957)

**Sources**: [Stroock & Varadhan 1997](https://doi.org/10.1007/3-540-28999-2), *Multidimensional Diffusion Processes*; [Protter & Weinberger 1984](https://doi.org/10.1007/978-1-4612-5282-5), *Maximum Principles in Differential Equations*; [Aronson 1967](https://doi.org/10.1090/s0002-9904-1967-11830-5), *Bounds for the fundamental solution of a parabolic equation*; [Varadhan 1967](https://doi.org/10.1002/cpa.3160200210), *On the behavior of the fundamental solution of the heat equation with variable coefficients*; [Li & Yau 1986](https://doi.org/10.1007/bf02399203), *On the parabolic kernel of the Schrödinger operator*; [Itô 1957](https://doi.org/10.1215/s0012-7094-57-02436-5), *A boundary value problem of partial differential equations of parabolic type*


### Existence and Positivity of Parabolic Dirichlet Fundamental Solutions

`PaperLib.Analysis.ParabolicDirichlet.FundamentalSolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParabolicDirichlet/FundamentalSolution.lean) · 13 public theorems · 3 definitions · 739 lines

Flags: 1 formalization caveat

Classical existence and forward-path strict positivity theorem (`TauCeti.PDE.parabolic_dirichlet_fundamental_solution_pos`) and its convex-slice consequence for non-autonomous uniformly parabolic equations `∂_t + (1 / 2) Δ_x + ⟨b(t, x), ∇_x⟩` with bounded Hölder–Lipschitz drift on bounded open space-time domains `Q ⊆ ℝ × EuclideanSpace ℝ ι`, together with whole-space heat-kernel base cases and hypothesis-sharpness counterexamples (all proved from standard Lean axioms):

1. **Parabolic Dirichlet fundamental solution existence and forward-path strict positivity**: `TauCeti.PDE.parabolic_dirichlet_fundamental_solution_pos` proves the existence of a Dirichlet fundamental solution `p` on any bounded open space-time domain `Q` (`[Nonempty ι]`) with `IsParabolicDriftOn Q α M L b` satisfying `0 < p t x u y` whenever `t < u` and `HasForwardPathIn Q t x u y`.
2. **Convex-slice specialization**: `TauCeti.PDE.parabolic_dirichlet_fundamental_solution_pos_of_convex_slices`.
3. **Base-case heat kernel and hypothesis-sharpness counterexamples**:
- Whole-space backward heat kernel `TauCeti.PDE.backwardHeatKernel` solving `SolvesBackwardDriftHeatAt 0` for `t < u` (`backwardHeatKernel_pos`, `integral_backwardHeatKernel`, `solvesBackwardDriftHeatAt_zero_backwardHeatKernel`).
- `TauCeti.PDE.lateBridgeDomain`: bounded open connected space-time domain that fails forward reachability at early times (`isBoundedOpenSpaceTime_lateBridgeDomain`, `isConnected_lateBridgeDomain`, `not_hasForwardPathIn_lateBridgeDomain`).
- `TauCeti.PDE.invSqNormDrift`: inverse-distance singular drift failing `IsParabolicDriftOn` on a punctured space-time cylinder (`not_exists_isParabolicDriftOn_invSqNormDrift`).

**Main declarations**

- `TauCeti.PDE.parabolic_dirichlet_fundamental_solution_pos`.
- `TauCeti.PDE.parabolic_dirichlet_fundamental_solution_pos_of_convex_slices`.
- `TauCeti.PDE.backwardHeatKernel`, `TauCeti.PDE.backwardHeatKernel_pos`, `TauCeti.PDE.integral_backwardHeatKernel`, `TauCeti.PDE.solvesBackwardDriftHeatAt_zero_backwardHeatKernel`.
- `TauCeti.PDE.lateBridgeDomain`, `TauCeti.PDE.isBoundedOpenSpaceTime_lateBridgeDomain`, `TauCeti.PDE.isConnected_lateBridgeDomain`, `TauCeti.PDE.not_hasForwardPathIn_lateBridgeDomain`.
- `TauCeti.PDE.invSqNormDrift`, `TauCeti.PDE.not_exists_isParabolicDriftOn_invSqNormDrift`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for existence and forward-path strict positivity of parabolic Dirichlet fundamental solutions on bounded open space-time domains. (13 declarations; Itô 1957; Aronson 1967; Il'in, Kalashnikov & Oleinik 1962; Varadhan 1967)

**Sources**: [Ladyzhenskaya, Solonnikov & Ural'tseva 1968](https://doi.org/10.1090/mmono/023), *Linear and Quasi-linear Equations of Parabolic Type*; [Stroock & Varadhan 1997](https://doi.org/10.1007/3-540-28999-2), *Multidimensional Diffusion Processes*; [Itô 1957](https://doi.org/10.1215/s0012-7094-57-02436-5), *A boundary value problem of partial differential equations of parabolic type*; [Aronson 1967](https://doi.org/10.1090/s0002-9904-1967-11830-5), *Bounds for the fundamental solution of a parabolic equation*; [Il'in, Kalashnikov & Oleinik 1962](https://doi.org/10.1070/rm1962v017n03abeh004115), *Linear Equations of the Second Order of Parabolic Type*; [Varadhan 1967](https://doi.org/10.1002/cpa.3160200210), *On the behavior of the fundamental solution of the heat equation with variable coefficients*; [Dressel 1946](https://doi.org/10.1215/s0012-7094-46-01307-5), *The fundamental solution of the parabolic equation, II*


### Interior Parabolic Schauder Compactness and Double-Penalized PDE Closure

`PaperLib.Analysis.ParabolicDirichlet.InteriorCompactness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParabolicDirichlet/InteriorCompactness.lean) · 14 public theorems · 2 definitions · 1,432 lines

Strict sub-slab `ParabolicC2HolderSpace` regularity, subsequence-free interior parabolic Schauder compactness on unbounded Euclidean slabs `ℝ^ι × [a, t₁]`, and closure of the classical backward Kolmogorov equation `SolvesBackwardDriftHeatAt b` under bounded iterated pointwise limits `p_{k, m} → p_k → p_Q`.

**Main declarations**

- `TauCeti.PDE.exists_parabolicC2Holder_of_backward_penalized_slab`.
- `TauCeti.PDE.downgradeHolderHalfL`, `TauCeti.PDE.downgradeParabolicC2HalfL`.
- `TauCeti.PDE.exists_parabolicC2Holder_half_of_pointwise_limit`.
- `TauCeti.PDE.solvesBackwardDriftHeatAt_of_parabolicC2Holder_eq_on_cylinder`.
- `TauCeti.PDE.solvesBackwardDriftHeatAt_of_double_penalized_limit_cylinder`.
- `TauCeti.PDE.solvesBackwardDriftHeatAt_of_double_penalized_limit`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for subsequence-free interior parabolic Schauder compactness on unbounded slabs and closure of the classical backward Kolmogorov equation. (14 declarations; Simon 1997; Il'in, Kalashnikov & Oleinik 1962; Lieberman 1996; Wang 1992)

**Sources**: [Krylov 1996](https://doi.org/10.1090/gsm/012), *Lectures on Elliptic and Parabolic Equations in Hölder Spaces*; [Taylor 2010](https://doi.org/10.1007/978-1-4419-7049-7), *Partial Differential Equations III*; [Simon 1997](https://doi.org/10.1007/s005260050072), *Schauder estimates by scaling*; [Il'in, Kalashnikov & Oleinik 1962](https://doi.org/10.1070/rm1962v017n03abeh004115), *Linear Equations of the Second Order of Parabolic Type*; [Lieberman 1996](https://doi.org/10.1142/3302), *Second Order Parabolic Differential Equations*; [Wang 1992](https://doi.org/10.1002/cpa.3160450202), *On the regularity theory of fully nonlinear parabolic equations: II*


### Spatial Hölder Regularity and Local-Agreement Stability of `leviResolvent`

`PaperLib.Analysis.ParabolicDirichlet.LeviHolder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParabolicDirichlet/LeviHolder.lean) · 3 public theorems · 0 definitions · 999 lines

Spatial `(1 / 2)`-Hölder estimates and local-agreement terminal stability for the Levi Volterra resolvent `leviResolvent`.

**Main declarations**

- `TauCeti.PDE.exists_abs_leviResolvent_sub_space_le`, `TauCeti.PDE.exists_holderWith_leviResolvent_on_Icc`.
- `TauCeti.PDE.exists_abs_leviResolvent_sub_le_of_eqOn`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for spatial Holder regularity and local-agreement terminal stability estimates for the backward Levi Volterra resolvent. (3 declarations; Dressel 1940; Dressel 1946; Friedman 1957; Il'in, Kalashnikov & Oleinik 1962)

**Sources**: [Eidelman, Kochubei & Ivasyshen 2004](https://doi.org/10.1007/978-3-0348-7844-9), *Analytic Methods in the Theory of Differential and Pseudo-Differential Equations of Parabolic Type*; [Eidelman & Zhitarashu 1998](https://doi.org/10.1007/978-3-0348-8767-0), *Parabolic Boundary Value Problems*; [Dressel 1940](https://doi.org/10.1215/s0012-7094-40-00711-6), *The fundamental solution of the parabolic equation*; [Dressel 1946](https://doi.org/10.1215/s0012-7094-46-01307-5), *The fundamental solution of the parabolic equation, II*; [Friedman 1957](https://doi.org/10.1215/s0012-7094-57-02450-x), *Classes of solutions of linear systems of partial differential equations of parabolic type*; [Il'in, Kalashnikov & Oleinik 1962](https://doi.org/10.1070/rm1962v017n03abeh004115), *Linear Equations of the Second Order of Parabolic Type*


### Global Drift-Potential Regularity and Levi's Backward Volterra Seed Kernel

`PaperLib.Analysis.ParabolicDirichlet.LeviSeed` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParabolicDirichlet/LeviSeed.lean) · 36 public theorems · 2 definitions · 674 lines

Flags: 1 formalization caveat

Global coefficient predicate `IsGlobalDriftPot`, shifted Euclidean heat-kernel and Euler Beta integral helpers, and Levi's backward Volterra seed kernel `leviSeed` (`Z_1`) for penalized parabolic drift-diffusion operators `∂_t + (1 / 2) Δ_x + ⟨b(t, x), ∇_x⟩ - V(t, x)` on `ℝ × EuclideanSpace ℝ ι`.

**Main declarations**

- `TauCeti.PDE.IsGlobalDriftPot`, `TauCeti.PDE.isGlobalDriftPot_iff`.
- `TauCeti.PDE.heatKernel_convolution_eq_integral_sub`, `TauCeti.PDE.integral_heatKernel_mul_heatKernel`, `TauCeti.PDE.exists_heatKernel_le_mul_of_norm_ge`, `TauCeti.PDE.integral_Ioo_sub_rpow_mul_sub_rpow`, `TauCeti.PDE.integral_Ioo_sub_rpow_neg_half`.
- `TauCeti.PDE.leviSeed`, `TauCeti.PDE.leviSeed_of_le`, `TauCeti.PDE.leviSeed_of_lt`, `TauCeti.PDE.exists_abs_leviSeed_zero_le`, `TauCeti.PDE.exists_abs_leviSeed_le`, `TauCeti.PDE.continuousOn_leviSeed`, `TauCeti.PDE.measurable_leviSeed`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for global drift-potential coefficient regularity, shifted heat-kernel bounds, and Levi's backward Volterra seed kernel. (36 declarations; Dressel 1940; Dressel 1946; Friedman 1957; Fabes 1966)

**Sources**: [Eidelman, Kochubei & Ivasyshen 2004](https://doi.org/10.1007/978-3-0348-7844-9), *Analytic Methods in the Theory of Differential and Pseudo-Differential Equations of Parabolic Type*; [Ladyzhenskaya, Solonnikov & Ural'tseva 1968](https://doi.org/10.1090/mmono/023), *Linear and Quasi-linear Equations of Parabolic Type*; [Dressel 1940](https://doi.org/10.1215/s0012-7094-40-00711-6), *The fundamental solution of the parabolic equation*; [Dressel 1946](https://doi.org/10.1215/s0012-7094-46-01307-5), *The fundamental solution of the parabolic equation, II*; [Friedman 1957](https://doi.org/10.1215/s0012-7094-57-02450-x), *Classes of solutions of linear systems of partial differential equations of parabolic type*; [Fabes 1966](https://doi.org/10.4064/sm-28-1-81-131), *Singular integrals and partial differential equations of parabolic type*


### Backward Levi Semigroup Action and Maximum-Principle Helpers

`PaperLib.Analysis.ParabolicDirichlet.LeviSemigroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParabolicDirichlet/LeviSemigroup.lean) · 15 public theorems · 1 definitions · 1,226 lines

Flags: 1 formalization caveat

Backward Duhamel semigroup action `leviSemigroup` associated to `leviResolvent`, its Fubini integral representation, its classical `C^{1, 2}` backward penalized drift-diffusion PDE, and pointwise matrix-Laplacian and tent-function helpers for whole-space parabolic comparison.

**Main declarations**

- `TauCeti.PDE.heatKernel_half_le_mul`, `TauCeti.PDE.integrable_and_abs_duhamel_leviResolvent_le`, `TauCeti.PDE.hasDerivAt_and_contDiff_backwardHeatHalf`.
- `TauCeti.PDE.leviSemigroup`, `TauCeti.PDE.leviSemigroup_def`, `TauCeti.PDE.leviSemigroup_of_le`, `TauCeti.PDE.leviSemigroup_of_lt`, `TauCeti.PDE.leviSemigroup_eq_integral_add`, `TauCeti.PDE.solvesPenalizedBackwardPDE_leviSemigroup`.
- `TauCeti.PDE.half_laplacian_eq_sum_fderiv_fderiv`, `TauCeti.PDE.half_one_toQuadraticForm_nonneg`, `TauCeti.PDE.half_one_trace_le`, `TauCeti.PDE.nonneg_of_integral_mul_tent_nonneg`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for backward Levi Duhamel semigroup action, Fubini representation, classical backward penalized PDE, and comparison helpers. (15 declarations; Dressel 1946; Friedman 1957; Itô 1957; Aronson 1967)

**Sources**: [Pazy 1983](https://doi.org/10.1007/978-1-4612-5561-1), *Semigroups of Linear Operators and Applications to Partial Differential Equations*; [Engel & Nagel 2000](https://doi.org/10.1007/b97696), *One-Parameter Semigroups for Linear Evolution Equations*; [Dressel 1946](https://doi.org/10.1215/s0012-7094-46-01307-5), *The fundamental solution of the parabolic equation, II*; [Friedman 1957](https://doi.org/10.1215/s0012-7094-57-02450-x), *Classes of solutions of linear systems of partial differential equations of parabolic type*; [Itô 1957](https://doi.org/10.1215/s0012-7094-57-02436-5), *A boundary value problem of partial differential equations of parabolic type*; [Aronson 1967](https://doi.org/10.1090/s0002-9904-1967-11830-5), *Bounds for the fundamental solution of a parabolic equation*


### Iterated Levi Volterra Kernels and the Backward Resolvent Series

`PaperLib.Analysis.ParabolicDirichlet.LeviVolterraSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParabolicDirichlet/LeviVolterraSeries.lean) · 14 public theorems · 3 definitions · 1,127 lines

Flags: 1 formalization caveat

Construction, Gamma-normalized Gaussian domination, parametric continuity, Borel measurability, and second-kind Volterra integral equation for the iterated Levi kernels `leviIter` (`Z_{n+1}`) and backward Volterra resolvent `leviResolvent` (`Φ = ∑' n, Z_{n+1}`).

**Main declarations**

- `TauCeti.PDE.leviIter`, `TauCeti.PDE.leviIter_zero`, `TauCeti.PDE.leviIter_succ`, `TauCeti.PDE.leviIter_of_le`.
- `TauCeti.PDE.leviResolvent`, `TauCeti.PDE.leviResolvent_def`, `TauCeti.PDE.leviResolvent_of_le`.
- `TauCeti.PDE.continuousOn_volterraStep`, `TauCeti.PDE.continuousOn_leviIter`, `TauCeti.PDE.measurable_leviIter`, `TauCeti.PDE.continuousOn_leviResolvent`, `TauCeti.PDE.measurable_leviResolvent`.
- `TauCeti.PDE.exists_abs_leviResolvent_le`, `TauCeti.PDE.exists_abs_leviResolvent_zero_le`, `TauCeti.PDE.exists_leviIter_gaussian_bound`.
- `TauCeti.PDE.leviResolvent_eq_add_integral`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for iterated Levi Volterra kernels, Gamma-normalized Gaussian domination, and second-kind Volterra resolvent series. (14 declarations; Dressel 1940; Dressel 1946; Friedman 1957; Il'in, Kalashnikov & Oleinik 1962)

**Sources**: [Eidelman, Kochubei & Ivasyshen 2004](https://doi.org/10.1007/978-3-0348-7844-9), *Analytic Methods in the Theory of Differential and Pseudo-Differential Equations of Parabolic Type*; [Eidelman & Zhitarashu 1998](https://doi.org/10.1007/978-3-0348-8767-0), *Parabolic Boundary Value Problems*; [Dressel 1940](https://doi.org/10.1215/s0012-7094-40-00711-6), *The fundamental solution of the parabolic equation*; [Dressel 1946](https://doi.org/10.1215/s0012-7094-46-01307-5), *The fundamental solution of the parabolic equation, II*; [Friedman 1957](https://doi.org/10.1215/s0012-7094-57-02450-x), *Classes of solutions of linear systems of partial differential equations of parabolic type*; [Il'in, Kalashnikov & Oleinik 1962](https://doi.org/10.1070/rm1962v017n03abeh004115), *Linear Equations of the Second Order of Parabolic Type*


### Backward Parabolic Comparison Principles and Barrier Functions

`PaperLib.Analysis.ParabolicDirichlet.ParabolicBarriers` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParabolicDirichlet/ParabolicBarriers.lean) · 31 public theorems · 7 definitions · 1,407 lines

Canonical comparison principles and smooth barrier estimates under standard Lean axioms for non-autonomous backward parabolic operators `∂_t + (1 / 2) Δ_x + ⟨b(t, x), ∇_x⟩ - V(t, x)` on finite-dimensional Euclidean spaces `EuclideanSpace ℝ ι`:

1. **Compact-open backward parabolic comparison principle**: `TauCeti.PDE.le_of_backwardSubsolution_on_boundedOpen` (and its zero-potential companion `TauCeti.PDE.le_of_backwardSubsolution_zero_pot_on_boundedOpen`) establishes that a classical subsolution `D` on `[t, u) × U` for a bounded open space-time domain `U` with `0 ≤ V` is bounded above on `([t, u] × univ) ∩ closure U` by any nonnegative upper bound `ε` satisfied on the terminal slice `{u} × closure U` and on the parabolic-complement boundary `closure U \ U`.
2. **Exponential killing barrier under large zeroth-order potential**: `TauCeti.PDE.killingSpatialExp`, `TauCeti.PDE.killingBarrierBound`, and `TauCeti.PDE.le_killing_barrier_of_pot_ge` construct an explicit smooth radial-temporal supersolution bounding subsolutions on `[t₀, t₁] × closedBall x₀ δ` whenever `V ≥ μ_pot > 0` and `‖b‖ ≤ M`, with monotonicity in height `K₀`, antitonicity in duration `t₁ - t₀`, and exponential decay to `0` as `μ_pot = m * c₀ → ∞` (`TauCeti.PDE.tendsto_killingBarrierBound_atTop`).
3. **Thin-annulus exterior-cylinder lateral boundary barrier**: `TauCeti.PDE.thinAnnulusSet`, `TauCeti.PDE.thinAnnulusOpen`, `TauCeti.PDE.thinAnnulusRadiusMax`, `TauCeti.PDE.thinAnnulusDecayRate`, `TauCeti.PDE.thinAnnulusBarrier`, `TauCeti.PDE.le_thin_annulus_barrier`, `TauCeti.PDE.le_thin_annulus_barrier_of_exterior_cylinder`, and `TauCeti.PDE.exists_thin_annulus_exterior_barrier` provide a smooth thin-annulus supersolution controlling subsolutions near any regular lateral boundary point admitting an exterior spatial cylinder.
4. **Interior quadratic sub-barrier for Dirac mass concentration**: `TauCeti.PDE.ge_quadratic_subbarrier_of_terminal_one` proves a quantitative quadratic lower bound on `[u - δ, u] × closedBall x₀ R` for nonnegative backward supersolutions satisfying `v(u, ·) ≥ 1` on `closedBall x₀ R`.

**Main declarations**

- `TauCeti.PDE.le_of_backwardSubsolution_on_boundedOpen`, `TauCeti.PDE.le_of_backwardSubsolution_zero_pot_on_boundedOpen`.
- `TauCeti.PDE.killingSpatialExp`, `TauCeti.PDE.killingBarrierBound`, `TauCeti.PDE.killingBarrierBound_zero`, `TauCeti.PDE.killingBarrierBound_mono_height`, `TauCeti.PDE.killingBarrierBound_antitone_time`, `TauCeti.PDE.tendsto_killingBarrierBound_atTop`, `TauCeti.PDE.le_killing_barrier_of_pot_ge`.
- `TauCeti.PDE.thinAnnulusSet`, `TauCeti.PDE.thinAnnulusOpen`, `TauCeti.PDE.thinAnnulusRadiusMax`, `TauCeti.PDE.thinAnnulusDecayRate`, `TauCeti.PDE.thinAnnulusBarrier`, `TauCeti.PDE.thinAnnulusBarrier_zero_height`, `TauCeti.PDE.le_thin_annulus_barrier`, `TauCeti.PDE.le_thin_annulus_barrier_of_exterior_cylinder`, `TauCeti.PDE.exists_thin_annulus_exterior_barrier`.
- `TauCeti.PDE.ge_quadratic_subbarrier_of_terminal_one`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for backward parabolic comparison principles and smooth killing and thin-annulus barrier estimates on bounded open space-time domains. (31 declarations; Evans 2010; Ladyzhenskaya, Solonnikov & Ural'tseva 1968; Vázquez 1984; Il'in, Kalashnikov & Oleinik 1962)

**Sources**: [Protter & Weinberger 1984](https://doi.org/10.1007/978-1-4612-5282-5), *Maximum Principles in Differential Equations*; [Kresin & Maz’ya 2012](https://doi.org/10.1090/surv/183), *Maximum Principles and Sharp Constants for Solutions of Elliptic and Parabolic Systems*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Ladyzhenskaya, Solonnikov & Ural'tseva 1968](https://doi.org/10.1090/mmono/023), *Linear and Quasi-linear Equations of Parabolic Type*; [Vázquez 1984](https://doi.org/10.1007/bf01449041), *A Strong Maximum Principle for some quasilinear elliptic equations*; [Il'in, Kalashnikov & Oleinik 1962](https://doi.org/10.1070/rm1962v017n03abeh004115), *Linear Equations of the Second Order of Parabolic Type*


### Whole-Space Penalized Drift-Diffusion Fundamental Solution

`PaperLib.Analysis.ParabolicDirichlet.WholeSpaceKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParabolicDirichlet/WholeSpaceKernel.lean) · 18 public theorems · 1 definitions · 1,407 lines

Flags: 1 formalization caveat

Construction of the whole-space fundamental solution `wholeSpacePenalizedKernel` for the backward penalized drift-diffusion equation `∂_t v + (1 / 2) Δ_x v + fderiv ℝ (v t) x (b t x) - V t x * v t x = 0` via Levi's backward Volterra series (`leviResolvent`), together with its joint regularity, classical `C^{1, 2}` backward PDE, nonnegativity, sub-Markov mass bound, potential antitonicity, Chapman–Kolmogorov semigroup identity, terminal Dirac-delta limit, `(α, L)`-independent Gaussian upper and short-time lower bounds at `V = 0`, and local-agreement terminal-difference vanishing.

**Main declarations**

- `TauCeti.PDE.wholeSpacePenalizedKernel`, `TauCeti.PDE.wholeSpacePenalizedKernel_of_le`, `TauCeti.PDE.wholeSpacePenalizedKernel_of_lt`.
- `TauCeti.PDE.continuousOn_wholeSpacePenalizedKernel`, `TauCeti.PDE.measurable_wholeSpacePenalizedKernel`.
- `TauCeti.PDE.integrable_wholeSpacePenalizedKernel`, `TauCeti.PDE.exists_wholeSpacePenalizedKernel_zero_gaussian_bound`, `TauCeti.PDE.exists_wholeSpacePenalizedKernel_zero_short_time_lower`.
- `TauCeti.PDE.tendsto_integral_wholeSpacePenalizedKernel_mul`.
- `TauCeti.PDE.solvesPenalizedBackwardDriftHeatAt_wholeSpacePenalizedKernel`, `TauCeti.PDE.solvesBackwardDriftHeatAt_wholeSpacePenalizedKernel_of_pot_eq_zero`.
- `TauCeti.PDE.wholeSpacePenalizedKernel_nonneg`, `TauCeti.PDE.integral_wholeSpacePenalizedKernel_le_one`, `TauCeti.PDE.wholeSpacePenalizedKernel_anti_pot`, `TauCeti.PDE.wholeSpacePenalizedKernel_chapman_kolmogorov`.
- `TauCeti.PDE.tendstoUniformly_sub_wholeSpacePenalizedKernel_of_eqOn`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for whole-space penalized drift-diffusion fundamental solution via Levi's backward Volterra series and Gaussian upper bounds. (18 declarations; Dressel 1940; Dressel 1946; Friedman 1957; Aronson 1967)

**Sources**: [Eidelman, Kochubei & Ivasyshen 2004](https://doi.org/10.1007/978-3-0348-7844-9), *Analytic Methods in the Theory of Differential and Pseudo-Differential Equations of Parabolic Type*; [Stroock & Varadhan 1997](https://doi.org/10.1007/3-540-28999-2), *Multidimensional Diffusion Processes*; [Dressel 1940](https://doi.org/10.1215/s0012-7094-40-00711-6), *The fundamental solution of the parabolic equation*; [Dressel 1946](https://doi.org/10.1215/s0012-7094-46-01307-5), *The fundamental solution of the parabolic equation, II*; [Friedman 1957](https://doi.org/10.1215/s0012-7094-57-02450-x), *Classes of solutions of linear systems of partial differential equations of parabolic type*; [Aronson 1967](https://doi.org/10.1090/s0002-9904-1967-11830-5), *Bounds for the fundamental solution of a parabolic equation*; [Varadhan 1967](https://doi.org/10.1002/cpa.3160200210), *On the behavior of the fundamental solution of the heat equation with variable coefficients*


