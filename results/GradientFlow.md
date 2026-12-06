# Gradient Flow

Area `PaperLib.Analysis.GradientFlow` of DeepMind's PaperLib: 23 modules, 403 public theorems, 24 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AnalyticLojasiewicz` | 3 | Multivariate Real-Analytic Łojasiewicz Gradient Inequality |
| `BrezisKomura` | 27 | Brezis–Kōmura Equivalence, Global Generation, and Slope Monotonicity |
| `EVIFunctional/Asymptotics` | 20 | Long-Time Asymptotics and Positive-Time EDI-to-EVI Equivalence for EVI Flows |
| `EVIFunctional/Basic` | 13 | Equilibrium Characterization, Slope Monotonicity, and Strong Upper Gradients |
| `EVIGeneration/CauchyComparison` | 24 | Minimizing-Movement Interpolants and Quantitative Discrete EVI Cauchy Bounds |
| `EVIGeneration/Converse` | 18 | Daneri–Savaré Converse and Hilbert Indicator / Double-Well Witnesses |
| `EVIGeneration/Semigroup` | 7 | Ambrosio–Gigli–Savaré Generation of EVI Gradient Flow Semigroups |
| `EVIRegularity` | 19 | Structural Regularity of `EVI_λ` Gradient Flows |
| `HilbertBrezisFlow` | 7 | Brezis Generation and Regularity for Hilbert Subgradient Flows |
| `HilbertSubdifferential` | 36 | Hilbert Subdifferential Calculus, Minimal-Norm Selection, and Slope Identity |
| `KurdykaLojasiewicz/Basic` | 36 | Desingularizing Functions, Metric KL Predicates, and Global Error Bounds |
| `KurdykaLojasiewicz/Convergence` | 7 | Kurdyka–Łojasiewicz Arc-Length Estimates, Finite Trajectory Length, and Convergence |
| `LojasiewiczRate` | 12 | Łojasiewicz Convergence Rate Trichotomy and Separating Energy Witnesses |
| `MetricCurveLSC` | 12 | Metric Curve Reparameterization, Upper Gradients, and Action Lower Semicontinuity |
| `Nonautonomous/Defs` | 45 | Nonautonomous Subdifferential Gradient Flows in Hilbert Spaces |
| `Nonautonomous/Operator` | 9 | Nonautonomous Subdifferential Gradient Flows: Solution Operator and Complete Continuity |
| `Nonautonomous/Pillar` | 4 | Nonautonomous Subdifferential Evolution: Yotsutani Existence and Guillaume–Syam |
| `PerturbedAnalytic` | 3 | Asymptotic Convergence of Exponentially Perturbed Real-Analytic Gradient Systems |
| `PolyakLojasiewicz` | 24 | Metric HWI, Polyak–Łojasiewicz–Talagrand, and Uniform Contraction Inequalities |
| `SerfatyConvergence/Convergence` | 4 | Serfaty's Γ-Convergence Theorem for Hilbert Gradient Flows |
| `SerfatyConvergence/OrtnerSlope` | 18 | Asymptotic Energy Excess, Ortner's Slope Lower Semicontinuity, and Hilbert Chain Rule |
| `SmoothGradientFlow` | 17 | Smooth Negative Gradient Flow Trajectories and Asymptotic Stationarity |
| `WeightedMaximalSlope` | 38 | Weighted Curves of Maximal Slope and Perturbed De Giorgi Interpolation |

### Multivariate Real-Analytic Łojasiewicz Gradient Inequality

`PaperLib.Analysis.GradientFlow.AnalyticLojasiewicz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/GradientFlow/AnalyticLojasiewicz.lean) · 3 public theorems · 0 definitions · 913 lines

Establishes the **Multivariate Real-Analytic Łojasiewicz Gradient Inequality** (`AnalyticAt.exists_lojasiewicz_gradient`, together with its uniformized compact constant-level form `AnalyticAt.exists_uniform_lojasiewicz_gradient_of_isCompact`) on any finite-dimensional real inner product space `E`: for any real-analytic potential `V : E → ℝ` at `x₀ ∈ E`, there exist a radius `r > 0`, a constant `C > 0`, and an exponent `θ ∈ Set.Ico (1 / 2) 1` such that `|V x - V x₀| ^ θ ≤ C * ‖gradient V x‖` for all `x ∈ Metric.ball x₀ r`.

**Main declarations**

- `AnalyticAt.exists_lojasiewicz_gradient`: multivariate real-analytic Łojasiewicz gradient inequality on any finite-dimensional real inner product space.
- `AnalyticAt.exists_uniform_lojasiewicz_gradient_of_isCompact`: uniformized Łojasiewicz gradient inequality in a tubular neighborhood of a nonempty compact constant-level set.
- `Real.exists_lojasiewicz_gradient_quadratic_witness`: active witness on `EuclideanSpace ℝ (Fin 2)`.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Multivariate Real-Analytic Łojasiewicz Gradient Inequality. (3 declarations; Bolte, Daniilidis & Lewis 2007; Bolte, Daniilidis, Ley & Mazet 2009; Attouch, Bolte, Redont & Soubeyran 2010)

**Sources**: [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Hiriart-Urruty & Lemaréchal 2001](https://doi.org/10.1007/978-3-642-56468-0), *Fundamentals of Convex Analysis*; [Bolte, Daniilidis & Lewis 2007](https://doi.org/10.1137/050644641), *The Łojasiewicz Inequality for Nonsmooth Subanalytic Functions with Applications to Subgradient Dynamical Systems*; [Bolte, Daniilidis, Ley & Mazet 2009](https://doi.org/10.1090/s0002-9947-09-05048-x), *Characterizations of Łojasiewicz inequalities: Subgradient flows, talweg, convexity*; [Attouch, Bolte, Redont & Soubeyran 2010](https://doi.org/10.1287/moor.1100.0449), *Proximal Alternating Minimization and Projection Methods for Nonconvex Problems: An Approach Based on the Kurdyka-Łojasiewicz Inequality*


### Brezis–Kōmura Equivalence, Global Generation, and Slope Monotonicity

`PaperLib.Analysis.GradientFlow.BrezisKomura` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/GradientFlow/BrezisKomura.lean) · 27 public theorems · 0 definitions · 1,448 lines

On an arbitrary real Hilbert space `H`, for a proper, lower semicontinuous, `λ`-geodesically convex energy `φ : H → EReal` (`lam : ℝ`), metric `EVI_λ` solutions (`TauCeti.IsEVISolution`) coincide with strong subdifferential gradient trajectories (`TauCeti.IsSubdifferentialGradientCurve`), regularize instantaneously into `dom(∂_λ φ)` at every `t > 0`, satisfy `u'(t) = -∂_λ^∘ φ(u(t))` a.e. together with the quadratic subdifferential energy identity, and are generated globally on `closure {x | φ x ≠ ⊤}` as limits of iterated resolvents.

**Main declarations**

- `GradientFlow.mem_strongSubdifferential_of_tendsto_weak`: weak-strong sequential closedness of `strongSubdifferential`.
- `GradientFlow.ae_hasDerivAt_neg_minimalSubgradient_of_metricDerivative_eq`: separable-subspace strong differentiability `HasDerivAt u (-minimalSubgradient lam φ (u t)) t` a.e. along maximal-slope curves.
- `GradientFlow.strongSubdifferential_nonempty_of_isEVISolution`, `GradientFlow.ae_hasDerivAt_neg_minimalSubgradient_of_isEVISolution`, `GradientFlow.isSubdifferentialGradientCurve_of_isEVISolution`, `GradientFlow.isEVISolution_of_isSubdifferentialGradientCurve`, and `GradientFlow.isEVISolution_iff_isSubdifferentialGradientCurve`: Brezis–Kōmura equivalence.
- `GradientFlow.energy_identity_subdifferential_of_isEVISolution` and `GradientFlow.apply_le_apply_zero_of_isEVISolution`: quadratic subdifferential energy identity and energy decrease from `t = 0`.
- `GradientFlow.norm_proximalMap_sub_le_of_geodesicallyConvex`, `GradientFlow.eviDomain_eq_closure_of_geodesicallyConvex`, `GradientFlow.tendsto_iterate_proximalMap_eviFlow`, and `GradientFlow.existsUnique_isSubdifferentialGradientCurve_of_mem_closure`: global Brezis–Kōmura generation, `λ`-contraction, and Crandall–Liggett resolvent convergence.
- `GradientFlow.descendingSlope_le_exp_mul_of_isEVISolution`, `GradientFlow.antitoneOn_exp_mul_norm_minimalSubgradient_of_isEVISolution`, and `GradientFlow.continuousWithinAt_Ici_exp_mul_norm_minimalSubgradient_of_isEVISolution`: `λ`-weighted slope monotonicity and right-continuity.
- `GradientFlow.strongSubdifferential_zero_norm_zero`, `GradientFlow.not_subsingleton_strongSubdifferential_zero_norm_zero`, `GradientFlow.minimalSubgradient_zero_norm_zero`, `GradientFlow.strongSubdifferential_zero_norm_of_ne_zero`, `GradientFlow.minimalSubgradient_zero_norm_of_ne_zero`, `GradientFlow.isSubdifferentialGradientCurve_norm_extinction`, `GradientFlow.isEVISolution_norm_extinction`, and `GradientFlow.not_isSubdifferentialGradientCurve_norm_const`: norm-functional and finite-extinction witnesses.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Brezis–Kōmura Equivalence, Global Generation, and Slope Monotonicity. (25 declarations; Bruck 1975; Rockafellar 1970; Muratori & Savaré 2019)
- *theorem, close match* — Theorems proved under standard Lean axioms in Brezis–Kōmura Equivalence, Global Generation, and Slope Monotonicity. (2 declarations; Bruck 1975; Rockafellar 1970; Muratori & Savaré 2019)

**Sources**: [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Showalter 2013](https://doi.org/10.1090/surv/049), *Monotone Operators in Banach Space and Nonlinear Partial Differential Equations*; [Bruck 1975](https://doi.org/10.1016/0022-1236(75)90027-0), *Asymptotic convergence of nonlinear contraction semigroups in Hilbert space*; [Rockafellar 1970](https://doi.org/10.2140/pjm.1970.33.209), *On the maximal monotonicity of subdifferential mappings*; [Muratori & Savaré 2019](https://doi.org/10.1016/j.jfa.2019.108347), *Gradient flows and Evolution Variational Inequalities in metric spaces. I: Structural properties*


### Long-Time Asymptotics and Positive-Time EDI-to-EVI Equivalence for EVI Flows

`PaperLib.Analysis.GradientFlow.EVIFunctional.Asymptotics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/GradientFlow/EVIFunctional/Asymptotics.lean) · 20 public theorems · 0 definitions · 976 lines

This module develops the long-time asymptotic theory and maximal-slope characterization of `TauCeti.IsEVISolution` and `TauCeti.eviFlow`: sharp `O(1/t)` energy and `O(1/t^2)` squared-slope decay for `λ = 0`, global minimizer existence, uniqueness, and quadratic growth for `λ > 0`, the metric Polyak–Łojasiewicz inequality, `e^{-2λt}` energy decay for `λ > 0`, full trajectory convergence on compact spaces for `λ = 0`, the positive-time maximal slope characterization of `EVI_λ` flows, and `[Nontrivial]` non-vacuity and sharpness witnesses.

**Main declarations**

- `TauCeti.IsEVISolution.apply_sub_le_div_two_mul`, `TauCeti.IsEVISolution.tendsto_apply_iInf_of_zero`, `TauCeti.IsEVISolution.apply_sub_le_dist_sq_div_two_mul`, `TauCeti.IsEVISolution.tendsto_toReal_iInf_of_zero`, `TauCeti.GeodesicallyConvex.descendingSlope_sq_le_two_div_mul_sub`, `TauCeti.GeodesicallyConvex.descendingSlope_sq_le_of_zero`, `TauCeti.existsUnique_isMin_of_nonempty_eviDomain`, `TauCeti.mem_eviDomain_of_isMin`, `TauCeti.IsEVISolution.dist_le_exp_of_isMin`, `TauCeti.IsEVISolution.apply_sub_le_exp_of_isMin`, `TauCeti.GeodesicallyConvex.sub_le_descendingSlope_sq_div_two_mul`, `TauCeti.GeodesicallyConvex.toReal_sub_le_toReal_descendingSlope_sq_div`, `TauCeti.IsEVISolution.sub_le_exp_mul_sub`, `TauCeti.IsEVISolution.sub_le_exp_mul_sub_zero`, `TauCeti.IsEVISolution.tendsto_atTop_of_compactSpace_of_unique_min`, `TauCeti.eq_eviFlow_of_forall_pos_isCurveOfMaximalSlope`, `TauCeti.isEVISolution_of_forall_pos_isCurveOfMaximalSlope`, `TauCeti.exists_eviFlow_sub_eq_exp_mul_pos`, `TauCeti.not_isStrongUpperGradient_descendingSlope_ite_nonneg`, `TauCeti.exists_ne_eviFlow_of_forall_pos_isCurveOfMaximalSlope`.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Long-Time Asymptotics and Positive-Time EDI-to-EVI Equivalence for EVI Flows. (20 declarations; Muratori & Savaré 2019; Savaré 2007; Otto & Westdickenberg 2005)

**Sources**: [Braides 2002](https://doi.org/10.1093/acprof:oso/9780198507840.001.0001), *Gamma-Convergence for Beginners*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Muratori & Savaré 2019](https://doi.org/10.1016/j.jfa.2019.108347), *Gradient flows and Evolution Variational Inequalities in metric spaces. I: Structural properties*; [Savaré 2007](https://doi.org/10.1016/j.crma.2007.06.018), *Gradient flows and diffusion semigroups in metric spaces under lower curvature bounds*; [Otto & Westdickenberg 2005](https://doi.org/10.1137/050622420), *Eulerian Calculus for the Contraction in the Wasserstein Distance*


### Equilibrium Characterization, Slope Monotonicity, and Strong Upper Gradients

`PaperLib.Analysis.GradientFlow.EVIFunctional.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/GradientFlow/EVIFunctional/Basic.lean) · 13 public theorems · 0 definitions · 915 lines

This module develops the foundational slope and regularity estimates for `TauCeti.IsEVISolution` and `TauCeti.GeodesicallyConvex` functionals: equilibrium characterizations for `λ = 0`, `λ`-weighted monotonicity of the descending slope along `EVI_λ` solutions, local speed/step bounds, and the strong upper gradient property of the descending slope under geodesic `λ`-convexity.

**Main declarations**

- `TauCeti.isEVISolution_const_zero_iff`, `TauCeti.eviFlow_zero_eq_self_iff`, `TauCeti.GeodesicallyConvex.descendingSlope_eq_zero_iff`, `TauCeti.IsEVISolution.apply_sub_le_of_eventually_dist_le`, `TauCeti.IsEVISolution.toReal_apply_le_zero`, `TauCeti.GeodesicallyConvex.dist_add_le_of_isEVISolution`, `TauCeti.GeodesicallyConvex.descendingSlope_le_exp_mul_of_isEVISolution`, `TauCeti.GeodesicallyConvex.toReal_descendingSlope_le_exp_mul_of_isEVISolution`, `TauCeti.GeodesicallyConvex.antitoneOn_descendingSlope_of_isEVISolution_zero`, `TauCeti.GeodesicallyConvex.measurable_ite_descendingSlope_comp`, `TauCeti.GeodesicallyConvex.isStrongUpperGradient_ite_descendingSlope`, `TauCeti.GeodesicallyConvex.le_add_lintegral_descendingSlope`, `TauCeti.GeodesicallyConvex.isStrongUpperGradient_descendingSlope`.

**Literature-linked results**

- *theorem, related* — Theorems proved under standard Lean axioms in Equilibrium Characterization, Slope Monotonicity, and Strong Upper Gradients. (13 declarations; Muratori & Savaré 2019; Savaré 2007; Otto & Westdickenberg 2005)

**Sources**: [Braides 2002](https://doi.org/10.1093/acprof:oso/9780198507840.001.0001), *Gamma-Convergence for Beginners*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Muratori & Savaré 2019](https://doi.org/10.1016/j.jfa.2019.108347), *Gradient flows and Evolution Variational Inequalities in metric spaces. I: Structural properties*; [Savaré 2007](https://doi.org/10.1016/j.crma.2007.06.018), *Gradient flows and diffusion semigroups in metric spaces under lower curvature bounds*; [Otto & Westdickenberg 2005](https://doi.org/10.1137/050622420), *Eulerian Calculus for the Contraction in the Wasserstein Distance*


### Minimizing-Movement Interpolants and Quantitative Discrete EVI Cauchy Bounds

`PaperLib.Analysis.GradientFlow.EVIGeneration.CauchyComparison` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/GradientFlow/EVIGeneration/CauchyComparison.lean) · 24 public theorems · 2 definitions · 575 lines

Under uniform metric convexity of the quadratically penalized Moreau–Yosida functionals (Ambrosio–Gigli–Savaré, Assumption 4.0.1), implicit Euler resolvent chains satisfy exact energy-canceling Kobayashi double-step recursions and quantitative two-chain Cauchy comparison estimates (`O(τ^{1/4})` under finite initial energy and `O(τ^{1/2})` under linear drift) without compactness of sublevel sets.

**Main declarations**

- `TauCeti.movementInterpolant`: piecewise constant minimizing-movement interpolant `t ↦ U ⌈t / τ⌉₊`.
- `TauCeti.HasUniformPenalizedResolvent`: uniform penalized convexity and resolvent nonemptiness hypothesis on `closure {z | φ z ≠ ⊤}` for `τ ∈ (0, τ_star)`.
- `TauCeti.GeodesicallyConvex.hasUniformPenalizedResolvent`: specialization from geodesic `λ`-convexity on `CAT(0)` spaces.
- `TauCeti.mul_dist_sq_add_le_of_mem_moreauYosidaResolvent` and `TauCeti.IsProper.mul_dist_sq_add_le_of_mem_moreauYosidaResolvent`: Kobayashi exact energy-canceling double-step recursion.
- `TauCeti.dist_sq_le_two_mul_sqrt_of_forall_mem_moreauYosidaResolvent`, `TauCeti.dist_movementInterpolant_sq_le_of_forall_mem_moreauYosidaResolvent`, and `TauCeti.dist_sq_le_mul_of_dist_le_mul_of_forall_mem_moreauYosidaResolvent`: quantitative discrete and uniform `[0, T]` two-chain Cauchy comparison bounds.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Minimizing-Movement Interpolants and Quantitative Discrete EVI Cauchy Bounds. (24 declarations; Muratori & Savaré 2019; Savaré 2007; Otto & Westdickenberg 2005)

**Sources**: [Braides 2002](https://doi.org/10.1093/acprof:oso/9780198507840.001.0001), *Gamma-Convergence for Beginners*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Muratori & Savaré 2019](https://doi.org/10.1016/j.jfa.2019.108347), *Gradient flows and Evolution Variational Inequalities in metric spaces. I: Structural properties*; [Savaré 2007](https://doi.org/10.1016/j.crma.2007.06.018), *Gradient flows and diffusion semigroups in metric spaces under lower curvature bounds*; [Otto & Westdickenberg 2005](https://doi.org/10.1137/050622420), *Eulerian Calculus for the Contraction in the Wasserstein Distance*


### Daneri–Savaré Converse and Hilbert Indicator / Double-Well Witnesses

`PaperLib.Analysis.GradientFlow.EVIGeneration.Converse` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/GradientFlow/EVIGeneration/Converse.lean) · 18 public theorems · 0 definitions · 391 lines

This module proves the Daneri–Savaré converse recovering `λ`-convexity along geodesic segments from existence of `EVI_λ` trajectories on interior points, together with non-degenerate Hilbert-space indicator and one-dimensional double-well energy witnesses separating `λ`-geodesic convexity and `EVI_λ` generation regimes.

**Main declarations**

- `TauCeti.convexAlong_of_mem_eviDomain`, `TauCeti.convexAlongGeodesics_of_mem_eviDomain`, `TauCeti.geodesicallyConvex_of_mem_eviDomain`, `TauCeti.convexAlongGeodesics_of_eviDomain_eq_univ`, and `TauCeti.geodesicallyConvex_of_eviDomain_eq_univ`: Daneri–Savaré converse theorems recovering geodesic `λ`-convexity from `EVI_λ` generation.
- `TauCeti.eviFlow_ite_zero_of_mem`, `TauCeti.geodesicallyConvex_zero_of_convex_epigraph`, `TauCeti.hasUniformPenalizedResolvent_zero_of_convex_epigraph`, `TauCeti.eviDomain_zero_eq_closure_of_convex_epigraph`, `TauCeti.hasUniformPenalizedResolvent_ite_zero`, `TauCeti.eviDomain_ite_zero`, and `TauCeti.exists_hasUniformPenalizedResolvent_eviDomain_singleton_zero`: Hilbert-space convex and indicator witnesses.
- `TauCeti.strongConvexOn_quarter_sq_sub_one_sq`, `TauCeti.hasUniformPenalizedResolvent_quarter_sq_sub_one_sq`, `TauCeti.hasUniformPenalizedResolvent_neg_one_half_quarter_sq_sub_one_sq`, `TauCeti.eviDomain_neg_one_quarter_sq_sub_one_sq`, `TauCeti.not_geodesicallyConvex_zero_quarter_sq_sub_one_sq`, and `TauCeti.eviDomain_zero_quarter_sq_sub_one_sq_ne_univ`: one-dimensional double-well witnesses separating `λ = -1` generation from `λ = 0`.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Daneri–Savaré Converse and Hilbert Indicator / Double-Well Witnesses. (18 declarations; Muratori & Savaré 2019; Savaré 2007; Otto & Westdickenberg 2005)

**Sources**: [Braides 2002](https://doi.org/10.1093/acprof:oso/9780198507840.001.0001), *Gamma-Convergence for Beginners*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Muratori & Savaré 2019](https://doi.org/10.1016/j.jfa.2019.108347), *Gradient flows and Evolution Variational Inequalities in metric spaces. I: Structural properties*; [Savaré 2007](https://doi.org/10.1016/j.crma.2007.06.018), *Gradient flows and diffusion semigroups in metric spaces under lower curvature bounds*; [Otto & Westdickenberg 2005](https://doi.org/10.1137/050622420), *Eulerian Calculus for the Contraction in the Wasserstein Distance*


### Ambrosio–Gigli–Savaré Generation of EVI Gradient Flow Semigroups

`PaperLib.Analysis.GradientFlow.EVIGeneration.Semigroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/GradientFlow/EVIGeneration/Semigroup.lean) · 7 public theorems · 1 definitions · 552 lines

Combining the quantitative two-chain Cauchy comparison bounds for minimizing-movement interpolants with completeness of the ambient metric space yields closedness of `TauCeti.eviDomain`, uniform convergence on compact intervals `[0, T]` to unique `EVI_λ` trajectories, the domain identification `TauCeti.eviDomain lam φ = closure {x | φ x ≠ ⊤}`, and global `EVI_λ` generation on Hadamard (`CAT(0)`) spaces.

**Main declarations**

- `TauCeti.ne_bot_of_nonempty_eviDomain`: nonemptiness of `eviDomain lam φ` prevents `φ` from taking the value `⊥`.
- `TauCeti.isClosed_eviDomain` and `TauCeti.eviDomain_eq_closure_of_subset`: closedness of `eviDomain lam φ` on complete metric spaces.
- `TauCeti.HasUniformPenalizedResolvent.tendstoUniformlyOn_movementInterpolant`: Ambrosio–Gigli– Savaré uniform convergence of minimizing-movement interpolants on `[0, T]`.
- `TauCeti.HasUniformPenalizedResolvent.eviDomain_eq_closure`, `TauCeti.HasUniformPenalizedResolvent.exists_isEVISolution_and_eqOn`, and `TauCeti.GeodesicallyConvex.eviDomain_eq_closure`: `EVI_λ` semigroup generation on complete metric and Hadamard spaces.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Ambrosio–Gigli–Savaré Generation of EVI Gradient Flow Semigroups. (7 declarations; Muratori & Savaré 2019; Savaré 2007; Otto & Westdickenberg 2005)

**Sources**: [Braides 2002](https://doi.org/10.1093/acprof:oso/9780198507840.001.0001), *Gamma-Convergence for Beginners*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Muratori & Savaré 2019](https://doi.org/10.1016/j.jfa.2019.108347), *Gradient flows and Evolution Variational Inequalities in metric spaces. I: Structural properties*; [Savaré 2007](https://doi.org/10.1016/j.crma.2007.06.018), *Gradient flows and diffusion semigroups in metric spaces under lower curvature bounds*; [Otto & Westdickenberg 2005](https://doi.org/10.1137/050622420), *Eulerian Calculus for the Contraction in the Wasserstein Distance*


### Structural Regularity of `EVI_λ` Gradient Flows

`PaperLib.Analysis.GradientFlow.EVIRegularity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/GradientFlow/EVIRegularity.lean) · 19 public theorems · 0 definitions · 917 lines

Intrinsic structural regularity of `EVI_λ` gradient flows on metric spaces without assuming geodesic convexity: dense-domain slope at `⊤`, global slope representation and lower semicontinuity at `EVI_λ` initial points (Muratori–Savaré), slope monotonicity and instantaneous regularization (Muratori–Savaré), and energy integrability up to `t = 0` (Monsaingeon–Tamanini–Vorotnikov).

**Main declarations**

- `TauCeti.IsEVISolution.exp_mul_dist_sq_sub_le_integral`, `TauCeti.IsEVISolution.integrableOn_toReal_Icc`, `TauCeti.IsEVISolution.intervalIntegrable_toReal`, `TauCeti.IsEVISolution.exp_mul_dist_sq_sub_le_integral_zero`: energy integrability up to `t = 0` and integrated evolution variational inequalities.
- `TauCeti.descendingSlope_eq_top_of_eq_top_of_dense`, `TauCeti.IsEVISolution.dist_sq_le_mul_sub`, `TauCeti.IsEVISolution.limsup_edist_div_le_descendingSlope`, `TauCeti.IsEVISolution.descendingSlope_le_limsup_edist_div`, `TauCeti.IsEVISolution.descendingSlope_eq_limsup_edist_div`, `TauCeti.IsEVISolution.sub_le_descendingSlope_mul_dist`, `TauCeti.descendingSlope_eq_iSup_of_mem_eviDomain`, `TauCeti.descendingSlope_eq_iSup_of_eviDomain_eq_univ`, `TauCeti.lowerSemicontinuous_descendingSlope_of_eviDomain_eq_univ`: global slope representation and lower semicontinuity at `EVI_λ` initial points.
- `TauCeti.IsEVISolution.antitoneOn_exp_mul_descendingSlope`, `TauCeti.IsEVISolution.exp_mul_toReal_descendingSlope_le`, `TauCeti.integral_exp_mul_integral_exp_two_mul_sub`, `TauCeti.IsEVISolution.descendingSlope_sq_le`: exponentially weighted slope monotonicity and instantaneous slope regularization.
- `TauCeti.descendingSlope_ite_zero_top`, `TauCeti.witness_eviRegularity_real`: non-vacuity witnesses on `ℝ`.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Structural Regularity of EVI_λ Gradient Flows. (19 declarations; Muratori & Savaré 2019; Savaré 2007; Otto & Westdickenberg 2005)

**Sources**: [Braides 2002](https://doi.org/10.1093/acprof:oso/9780198507840.001.0001), *Gamma-Convergence for Beginners*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Muratori & Savaré 2019](https://doi.org/10.1016/j.jfa.2019.108347), *Gradient flows and Evolution Variational Inequalities in metric spaces. I: Structural properties*; [Savaré 2007](https://doi.org/10.1016/j.crma.2007.06.018), *Gradient flows and diffusion semigroups in metric spaces under lower curvature bounds*; [Otto & Westdickenberg 2005](https://doi.org/10.1137/050622420), *Eulerian Calculus for the Contraction in the Wasserstein Distance*


### Brezis Generation and Regularity for Hilbert Subgradient Flows

`PaperLib.Analysis.GradientFlow.HilbertBrezisFlow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/GradientFlow/HilbertBrezisFlow.lean) · 7 public theorems · 0 definitions · 599 lines

On a real Hilbert space `H`, every proper, lower semicontinuous, convex functional `φ : H → EReal` generates a unique strong subgradient flow `-u'(t) ∈ ∂φ(u(t))` starting from any initial datum in the subdifferential domain `D(∂φ)`. Combining metric `EVI(0)` gradient-flow regularity with the minimal-norm subgradient selection `∂⁰ φ` yields Brezis's global Lipschitz regularity, invariance of `D(∂φ)`, almost-everywhere minimal-selection differential equation `u'(t) = -∂⁰ φ(u(t))`, convexity and dissipation of `t ↦ (φ (u t)).toReal`, and uniqueness among locally absolutely continuous strong subgradient flows.

**Main declarations**

- `GradientFlow.lipschitzOnWith_of_isEVISolution_zero`: global `‖∂⁰ φ(u 0)‖`-Lipschitz regularity on `[0, ∞)` of an `EVI(0)` solution starting in `D(∂φ)`.
- `GradientFlow.subdifferential_nonempty_and_norm_minimalSubgradient_le_of_isEVISolution_zero`: invariance of `D(∂φ)` and norm bound `‖∂⁰ φ(u t)‖ ≤ ‖∂⁰ φ(u 0)‖` for all `t ≥ 0`.
- `GradientFlow.antitoneOn_norm_minimalSubgradient`: antitonicity of `t ↦ ‖∂⁰ φ(u t)‖` on `[0, ∞)`.
- `GradientFlow.ae_hasDerivAt_neg_minimalSubgradient_of_isEVISolution_zero`: almost-everywhere minimal-selection differential equation `u'(t) = -∂⁰ φ(u t)` on `(0, ∞)`.
- `GradientFlow.energy_regularity_of_isEVISolution_zero`: convexity, antitonicity, local absolute continuity, and a.e. energy dissipation `(φ ∘ u)'(t) = -‖∂⁰ φ(u t)‖²` on `[0, ∞)`.
- `GradientFlow.brezis_subgradientFlow_unique`: uniqueness of locally absolutely continuous subgradient flows on `[0, ∞)`.
- `GradientFlow.existsUnique_brezis_subgradientFlow`: combined Brezis existence, regularity, energy dissipation, and uniqueness theorem.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Brezis Generation and Regularity for Hilbert Subgradient Flows. (8 declarations; Bruck 1975; Rockafellar 1970; Muratori & Savaré 2019)

**Sources**: [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Showalter 2013](https://doi.org/10.1090/surv/049), *Monotone Operators in Banach Space and Nonlinear Partial Differential Equations*; [Bruck 1975](https://doi.org/10.1016/0022-1236(75)90027-0), *Asymptotic convergence of nonlinear contraction semigroups in Hilbert space*; [Rockafellar 1970](https://doi.org/10.2140/pjm.1970.33.209), *On the maximal monotonicity of subdifferential mappings*; [Muratori & Savaré 2019](https://doi.org/10.1016/j.jfa.2019.108347), *Gradient flows and Evolution Variational Inequalities in metric spaces. I: Structural properties*


### Hilbert Subdifferential Calculus, Minimal-Norm Selection, and Slope Identity

`PaperLib.Analysis.GradientFlow.HilbertSubdifferential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/GradientFlow/HilbertSubdifferential.lean) · 36 public theorems · 3 definitions · 1,065 lines

Flags: 1 formalization caveat

On a real inner product or Hilbert space `H`, metric gradient-flow concepts of descending slope and `λ`-geodesic convexity admit an exact linear-functional-analytic dictionary in terms of `λ`-shifted subdifferentials, minimal-norm projections onto closed convex subdifferential fibers, and Yosida approximations.

**Main declarations**

- `TauCeti.strongSubdifferential`: the `λ`-subdifferential `∂_λ φ(x)` on a real inner product space.
- `TauCeti.minimalSubgradient`: the minimal-norm `λ`-subgradient `∂_λ^∘ φ(x)` (`0` when empty).
- `TauCeti.IsSubdifferentialGradientCurve`: strong subdifferential gradient trajectory of `(φ, λ)`.
- `TauCeti.mem_strongSubdifferential_iff_mem_subdifferential_sub`, `TauCeti.isClosed_strongSubdifferential`, `TauCeti.convex_strongSubdifferential`, `TauCeti.lam_mul_norm_sub_sq_le_inner_of_mem_strongSubdifferential`, `TauCeti.existsUnique_minimal_norm_strongSubdifferential`, and `TauCeti.eq_minimalSubgradient_iff`: quadratic shift equivalence, `λ`-monotonicity, and variational characterization of minimal-norm subgradients.
- `TauCeti.norm_yosida_le_norm_minimalSubgradient`, `TauCeti.norm_minimalSubgradient_sub_yosida_sq_le`, and `TauCeti.tendsto_smul_sub_proximalMap_minimalSubgradient`: strong Yosida convergence to the minimal-norm subgradient as `τ ↓ 0`.
- `TauCeti.descendingSlope_le_of_mem_strongSubdifferential`, `TauCeti.geodesicallyConvex_iff_convex_epigraph_sub`, `TauCeti.existsUnique_mem_moreauYosidaResolvent_of_geodesicallyConvex`, `TauCeti.smul_sub_mem_strongSubdifferential_of_mem_moreauYosidaResolvent`, `TauCeti.descendingSlope_ne_top_iff_strongSubdifferential_nonempty`, `TauCeti.descendingSlope_eq_ofReal_norm_minimalSubgradient`, and `TauCeti.norm_minimalSubgradient_eq_iInf`: exact slope–subdifferential identity and shifted proximal resolvent characterization.
- `TauCeti.mem_strongSubdifferential_half_sq_iff`, `TauCeti.minimalSubgradient_half_sq`, `TauCeti.isSubdifferentialGradientCurve_exp_neg`, and `TauCeti.not_isSubdifferentialGradientCurve_const`: non-vacuity and separating witnesses on `ℝ`.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Hilbert Subdifferential Calculus, Minimal-Norm Selection, and Slope Identity. (25 declarations; Bruck 1975; Rockafellar 1970; Muratori & Savaré 2019)
- *theorem, close match* — Theorems proved under standard Lean axioms in Hilbert Subdifferential Calculus, Minimal-Norm Selection, and Slope Identity. (11 declarations; Bruck 1975; Rockafellar 1970; Muratori & Savaré 2019)

**Sources**: [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Showalter 2013](https://doi.org/10.1090/surv/049), *Monotone Operators in Banach Space and Nonlinear Partial Differential Equations*; [Bruck 1975](https://doi.org/10.1016/0022-1236(75)90027-0), *Asymptotic convergence of nonlinear contraction semigroups in Hilbert space*; [Rockafellar 1970](https://doi.org/10.2140/pjm.1970.33.209), *On the maximal monotonicity of subdifferential mappings*; [Muratori & Savaré 2019](https://doi.org/10.1016/j.jfa.2019.108347), *Gradient flows and Evolution Variational Inequalities in metric spaces. I: Structural properties*


### Desingularizing Functions, Metric KL Predicates, and Global Error Bounds

`PaperLib.Analysis.GradientFlow.KurdykaLojasiewicz.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/GradientFlow/KurdykaLojasiewicz/Basic.lean) · 36 public theorems · 5 definitions · 531 lines

This module defines concave desingularizing functions on `[0, η)`, power Łojasiewicz profiles, metric, local, and power Kurdyka–Łojasiewicz (`KL`) slope inequalities, and establishes their basic calculus and global error bounds on complete metric spaces via Ekeland's variational principle.

**Main declarations**

- `TauCeti.IsDesingularizingOn`: concave desingularizing functions on `[0, η)` together with strict monotonicity, positivity, antitone derivative, and concave tangent inequalities.
- `TauCeti.lojasiewiczProfile`: power desingularizing profile `(c / (1 - θ)) * r ^ (1 - θ)` for `r > 0` and `0` for `r ≤ 0`, with derivative and concavity API.
- `TauCeti.SatisfiesMetricKLOn`, `TauCeti.HasLocalMetricKLAt`, `TauCeti.SatisfiesLojasiewiczOn`: metric `KL`, local `KL`, and power Łojasiewicz slope inequalities.
- `TauCeti.isDesingularizingOn_lojasiewiczProfile` and `TauCeti.satisfiesMetricKLOn_lojasiewiczProfile_iff`: power profile regularity and equivalence between metric `KL` and Łojasiewicz slope inequalities.
- `TauCeti.nonempty_and_infDist_le_of_desingularizing_kl` and `TauCeti.nonempty_and_infDist_le_of_lojasiewicz`: desingularized and Hölder–Łojasiewicz global error bounds on complete metric spaces.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Desingularizing Functions, Metric KL Predicates, and Global Error Bounds. (25 declarations; Bolte, Daniilidis & Lewis 2007; Bolte, Daniilidis, Ley & Mazet 2009; Attouch, Bolte, Redont & Soubeyran 2010)
- *theorem, close match* — Theorems proved under standard Lean axioms in Desingularizing Functions, Metric KL Predicates, and Global Error Bounds. (11 declarations; Bolte, Daniilidis & Lewis 2007; Bolte, Daniilidis, Ley & Mazet 2009; Attouch, Bolte, Redont & Soubeyran 2010)

**Sources**: [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Hiriart-Urruty & Lemaréchal 2001](https://doi.org/10.1007/978-3-642-56468-0), *Fundamentals of Convex Analysis*; [Bolte, Daniilidis & Lewis 2007](https://doi.org/10.1137/050644641), *The Łojasiewicz Inequality for Nonsmooth Subanalytic Functions with Applications to Subgradient Dynamical Systems*; [Bolte, Daniilidis, Ley & Mazet 2009](https://doi.org/10.1090/s0002-9947-09-05048-x), *Characterizations of Łojasiewicz inequalities: Subgradient flows, talweg, convexity*; [Attouch, Bolte, Redont & Soubeyran 2010](https://doi.org/10.1287/moor.1100.0449), *Proximal Alternating Minimization and Projection Methods for Nonconvex Problems: An Approach Based on the Kurdyka-Łojasiewicz Inequality*


### Kurdyka–Łojasiewicz Arc-Length Estimates, Finite Trajectory Length, and Convergence

`PaperLib.Analysis.GradientFlow.KurdykaLojasiewicz.Convergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/GradientFlow/KurdykaLojasiewicz/Convergence.lean) · 7 public theorems · 0 definitions · 806 lines

This module develops desingularized arc-length step estimates along quadratic curves of maximal slope, uniform ball trapping, finite trajectory length, and strong asymptotic convergence from a single local metric Kurdyka–Łojasiewicz cluster point on complete metric spaces without convexity.

**Main declarations**

- `TauCeti.antitoneOn_ae_diff_and_lintegral`: almost-everywhere differentiability and lower Lebesgue integral drop bound for antitone real functions on compact intervals.
- `TauCeti.IsCurveOfMaximalSlope.edist_and_lintegral_metricDerivative_le_sub_desingularizing`, `TauCeti.IsCurveOfMaximalSlope.dist_le_sub_desingularizing`, `TauCeti.IsCurveOfMaximalSlope.edist_and_lintegral_metricDerivative_le_of_satisfiesMetricKLOn`, and `TauCeti.IsCurveOfMaximalSlope.dist_le_sub_of_satisfiesMetricKLOn`: desingularized step length estimates along `2`-curves of maximal slope.
- `TauCeti.IsCurveOfMaximalSlope.mem_ball_and_tendsto_of_satisfiesMetricKLOn_ball` and `IsCurveOfMaximalSlope.lintegral_lt_top_and_tendsto_of_mapClusterPt_of_hasLocalMetricKLAt`: uniform ball trapping, finite trajectory length, tail estimates, and single-cluster-point convergence.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Kurdyka–Łojasiewicz Arc-Length Estimates, Finite Trajectory Length, and Convergence. (7 declarations; Bolte, Daniilidis & Lewis 2007; Bolte, Daniilidis, Ley & Mazet 2009; Attouch, Bolte, Redont & Soubeyran 2010)

**Sources**: [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Hiriart-Urruty & Lemaréchal 2001](https://doi.org/10.1007/978-3-642-56468-0), *Fundamentals of Convex Analysis*; [Bolte, Daniilidis & Lewis 2007](https://doi.org/10.1137/050644641), *The Łojasiewicz Inequality for Nonsmooth Subanalytic Functions with Applications to Subgradient Dynamical Systems*; [Bolte, Daniilidis, Ley & Mazet 2009](https://doi.org/10.1090/s0002-9947-09-05048-x), *Characterizations of Łojasiewicz inequalities: Subgradient flows, talweg, convexity*; [Attouch, Bolte, Redont & Soubeyran 2010](https://doi.org/10.1287/moor.1100.0449), *Proximal Alternating Minimization and Projection Methods for Nonconvex Problems: An Approach Based on the Kurdyka-Łojasiewicz Inequality*


### Łojasiewicz Convergence Rate Trichotomy and Separating Energy Witnesses

`PaperLib.Analysis.GradientFlow.LojasiewiczRate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/GradientFlow/LojasiewiczRate.lean) · 12 public theorems · 0 definitions · 796 lines

This module proves the Łojasiewicz power convergence rate trichotomy for quadratic curves of maximal slope trapped in a Łojasiewicz ball (exponential decay for `θ = 1 / 2`, polynomial decay `O(t ^ (-(1 - θ) / (2 * θ - 1)))` for `θ ∈ (1 / 2, 1)`, and finite-time extinction for `θ ∈ [0, 1 / 2)`), together with domain-authentic positive and negative witnesses separating all regimes on nontrivial Hilbert spaces, normed spaces, and `ℝ`.

**Main declarations**

- `TauCeti.IsCurveOfMaximalSlope.exp_decay_of_satisfiesLojasiewiczOn_ball_one_half`: exponential energy and trajectory decay for Łojasiewicz exponent `θ = 1 / 2`.
- `TauCeti.IsCurveOfMaximalSlope.poly_decay_of_satisfiesLojasiewiczOn_ball_Ioo`: polynomial energy and trajectory decay for `θ ∈ (1 / 2, 1)`.
- `TauCeti.IsCurveOfMaximalSlope.eq_of_satisfiesLojasiewiczOn_ball_Ico`: finite-time extinction for `θ ∈ [0, 1 / 2)`.
- `TauCeti.descendingSlope_half_norm_sq`, `TauCeti.satisfiesLojasiewiczOn_half_norm_sq`, `TauCeti.hasLocalMetricKLAt_half_norm_sq_zero`: quadratic potential witness (`θ = 1 / 2`) on any real inner product space.
- `TauCeti.satisfiesLojasiewiczOn_quartic_three_quarters`, `TauCeti.not_satisfiesLojasiewiczOn_quartic_one_half`: quartic potential witness on `ℝ` satisfying `θ = 3 / 4` and failing `θ = 1 / 2` on every neighborhood of `0`.
- `TauCeti.satisfiesLojasiewiczOn_norm_zero`, `TauCeti.not_isDesingularizingOn_neg_id`, `TauCeti.not_satisfiesMetricKLOn_const_of_nontrivial`, `TauCeti.not_hasLocalMetricKLAt_const_of_not_isolated`: sharp `θ = 0` norm witness on nontrivial normed spaces and negative desingularizing / metric-`KL` / local-`KL` witnesses.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Łojasiewicz Convergence Rate Trichotomy and Separating Energy Witnesses. (12 declarations; Bolte, Daniilidis & Lewis 2007; Bolte, Daniilidis, Ley & Mazet 2009; Attouch, Bolte, Redont & Soubeyran 2010)

**Sources**: [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Hiriart-Urruty & Lemaréchal 2001](https://doi.org/10.1007/978-3-642-56468-0), *Fundamentals of Convex Analysis*; [Bolte, Daniilidis & Lewis 2007](https://doi.org/10.1137/050644641), *The Łojasiewicz Inequality for Nonsmooth Subanalytic Functions with Applications to Subgradient Dynamical Systems*; [Bolte, Daniilidis, Ley & Mazet 2009](https://doi.org/10.1090/s0002-9947-09-05048-x), *Characterizations of Łojasiewicz inequalities: Subgradient flows, talweg, convexity*; [Attouch, Bolte, Redont & Soubeyran 2010](https://doi.org/10.1287/moor.1100.0449), *Proximal Alternating Minimization and Projection Methods for Nonconvex Problems: An Approach Based on the Kurdyka-Łojasiewicz Inequality*


### Metric Curve Reparameterization, Upper Gradients, and Action Lower Semicontinuity

`PaperLib.Analysis.GradientFlow.MetricCurveLSC` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/GradientFlow/MetricCurveLSC.lean) · 12 public theorems · 0 definitions · 962 lines

This module develops three reusable metric-curve results in the Ambrosio–Gigli–Savaré (AGS) framework on top of `TauCeti`:

1. **Monotone AC change of variables and constant-speed `AC²` reparameterization**: pushing forward the speed-weighted Lebesgue measure `(volume.restrict (Ioc a b)).withDensity (metricDerivative γ)` along cumulative variation `variationOnFromTo γ (Icc a b) a` yields `volume.restrict (Ioc 0 L)`, giving an exact change-of-variables formula along `naturalParameterization` (`TauCeti.lintegral_comp_naturalParameterization` and `LowerSemicontinuous.lintegral_comp_naturalParameterization`) as well as constant-speed `AC²` reparameterization of arbitrary `AC` curves on `[0, 1]` (`TauCeti.exists_absolutelyContinuousOnInterval_curveAction_two_ne_top_of_ac`).
2. **Strong upper gradients from global slope bounds**: a lower semicontinuous function `g : X → ℝ≥0∞` satisfying a global quadratic-error slope inequality for a lower semicontinuous energy `φ : X → EReal` with `φ ≠ ⊥` is a strong upper gradient (`TauCeti.isStrongUpperGradient_of_global_slope_le`).
3. **Weak-topology lower semicontinuity of `curveAction` for `1 < p`**: both absolute continuity (`TauCeti.absolutelyContinuousOnInterval_of_edist_le_liminf`) and lower semicontinuity of the `p`-action (`TauCeti.curveAction_le_liminf_of_edist_le_liminf`) persist under mere `edist ≤ liminf edist` domination (covering weak/narrow topology limits).

**Main declarations**

- `TauCeti.map_variationOnFromTo_withDensity_metricDerivative`
- `TauCeti.lintegral_comp_naturalParameterization`
- `LowerSemicontinuous.lintegral_comp_naturalParameterization`
- `TauCeti.exists_absolutelyContinuousOnInterval_curveAction_two_ne_top_of_ac`
- `TauCeti.isStrongUpperGradient_of_global_slope_le`
- `TauCeti.absolutelyContinuousOnInterval_of_edist_le_liminf`
- `TauCeti.curveAction_le_liminf_of_edist_le_liminf`

**Literature-linked results**

- *theorem, related* — Theorems proved under standard Lean axioms in Metric Curve Reparameterization, Upper Gradients, and Action Lower Semicontinuity. (12 declarations; Muratori & Savaré 2019; Savaré 2007; Otto & Westdickenberg 2005)

**Sources**: [Braides 2002](https://doi.org/10.1093/acprof:oso/9780198507840.001.0001), *Gamma-Convergence for Beginners*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Muratori & Savaré 2019](https://doi.org/10.1016/j.jfa.2019.108347), *Gradient flows and Evolution Variational Inequalities in metric spaces. I: Structural properties*; [Savaré 2007](https://doi.org/10.1016/j.crma.2007.06.018), *Gradient flows and diffusion semigroups in metric spaces under lower curvature bounds*; [Otto & Westdickenberg 2005](https://doi.org/10.1137/050622420), *Eulerian Calculus for the Contraction in the Wasserstein Distance*


### Nonautonomous Subdifferential Gradient Flows in Hilbert Spaces

`PaperLib.Analysis.GradientFlow.Nonautonomous.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/GradientFlow/Nonautonomous/Defs.lean) · 45 public theorems · 5 definitions · 1,254 lines

Foundational definitions, uniqueness and stability estimates, a priori energy bounds, and unconditional base-case and sharpness witnesses for nonautonomous convex subdifferential evolution inclusions `v'(t) + ∂φ_t(v(t)) ∋ g(t)` on `[0, T]` in real Hilbert spaces `H`.

**Main declarations**

- `GradientFlow.yotsutaniExponent`: Yotsutani's integrability exponent `p(α) ∈ [2, ∞]` (`2` for `α ≤ 1 / 2`, `1 / (1 - α)` for `1 / 2 < α < 1`, and `⊤` for `1 ≤ α`), with evaluation, lower bound (`2 ≤ yotsutaniExponent α`), and monotonicity lemmas.
- `GradientFlow.IsYotsutaniPotentialFamily`: Yotsutani's (1979) time-dependent proper lower semicontinuous convex potential family hypotheses off a measure-zero subset `Z ⊆ (0, T]`, together with `isYotsutaniPotentialFamily_iff`, domain/null accessors, and congruence API.
- `GradientFlow.HasCompactSublevelOnBounded`: compactness of sublevel-ball intersections `{w : H | φ t w ≤ M ∧ ‖w‖ ≤ R}` for `t ∈ [0, T] \ Z` (the Guillaume–Syam hypothesis), with `_def`, `_iff`, and proper-space sufficiency `hasCompactSublevelOnBounded_of_properSpace`.
- `GradientFlow.IsNonautonomousSubdiffStrongSolution`: strong solutions on `[0, T]` with initial value `v₀` and forcing `g`, with `_def`, `_iff`, boundary/regularity accessors, and a.e. forcing congruence `congr_ae`.
- `GradientFlow.IsNonautonomousSubdiffStrongSolution.norm_sub_le_of_le`, `GradientFlow.IsNonautonomousSubdiffStrongSolution.norm_sub_le_add_integral`, `GradientFlow.IsNonautonomousSubdiffStrongSolution.norm_sub_sq_le`, `GradientFlow.IsNonautonomousSubdiffStrongSolution.norm_sub_le`, and `GradientFlow.IsNonautonomousSubdiffStrongSolution.eq_of_eq`: full contraction stability and uniqueness on `[0, T]` without Yotsutani assumptions.
- `GradientFlow.IsNonautonomousSubdiffStrongSolution.norm_le_add_integral`, `GradientFlow.IsNonautonomousSubdiffStrongSolution.norm_le_add_sqrt_mul_eLpNorm`, and `GradientFlow.IsNonautonomousSubdiffStrongSolution.norm_le_add_sqrt_mul_eLpNorm_toReal`: a priori `L¹` and `L²` energy bounds via `TauCeti.brezis_gronwall_le`.
- `GradientFlow.isYotsutaniPotentialFamily_half_norm_sq`, `GradientFlow.hasCompactSublevelOnBounded_half_sq_real`, `GradientFlow.isNonautonomousSubdiffStrongSolution_duhamel_half_norm_sq`, `GradientFlow.tendstoUniformlyOn_half_sq_real`, `GradientFlow.not_completeContinuity_half_norm_sq_lpTwo`, and `GradientFlow.not_exists_strongSolution_indicator_zero`: unconditional base-case witnesses on `ℝ` and sharpness counterexamples showing necessity of `HasCompactSublevelOnBounded` (on `ℓ²`) and of `v₀ ∈ closure (dom φ 0)`.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Nonautonomous Subdifferential Gradient Flows in Hilbert Spaces. (25 declarations; Yotsutani 1979; Alvarez & Attouch 2001; Bruck 1975)
- *theorem, close match* — Theorems proved under standard Lean axioms in Nonautonomous Subdifferential Gradient Flows in Hilbert Spaces. (20 declarations; Yotsutani 1979; Alvarez & Attouch 2001; Bruck 1975)

**Sources**: [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Showalter 2013](https://doi.org/10.1090/surv/049), *Monotone Operators in Banach Space and Nonlinear Partial Differential Equations*; [Yotsutani 1979](https://doi.org/10.2969/jmsj/03140623), *Evolution equations associated with the subdifferentials*; [Alvarez & Attouch 2001](https://doi.org/10.1023/a:1011253113155), *An Inertial Proximal Method for Maximal Monotone Operators via Discretization of a Nonlinear Oscillator with Damping*; [Bruck 1975](https://doi.org/10.1016/0022-1236(75)90027-0), *Asymptotic convergence of nonlinear contraction semigroups in Hilbert space*


### Nonautonomous Subdifferential Gradient Flows: Solution Operator and Complete Continuity

`PaperLib.Analysis.GradientFlow.Nonautonomous.Operator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/GradientFlow/Nonautonomous/Operator.lean) · 9 public theorems · 1 definitions · 171 lines

Ergonomic solution-operator API for nonautonomous convex subdifferential evolution inclusions `v'(t) + ∂φ_t(v(t)) ∋ g(t)` on `[0, T]`, proved under standard Lean axioms and building on:

1. `PaperLib.Analysis.GradientFlow.Nonautonomous.Defs`: `GradientFlow.yotsutaniExponent`, `GradientFlow.IsYotsutaniPotentialFamily`, `GradientFlow.HasCompactSublevelOnBounded`, `GradientFlow.IsNonautonomousSubdiffStrongSolution`, full contraction stability and uniqueness on `[0, T]`, `L¹` and `L²` a priori energy bounds via `TauCeti.brezis_gronwall_le`, quadratic base-case complete continuity on `ℝ`, and sharpness counterexamples on `ℓ²` and `ℝ`.
2. `PaperLib.Analysis.GradientFlow.Nonautonomous.Pillar`: Yotsutani existence `GradientFlow.yotsutani_strongSolution_exists`, Guillaume–Syam weak-to-uniform complete continuity `GradientFlow.guillaumeSyam_completeContinuity`, and existence-uniqueness `GradientFlow.yotsutani_strongSolution_existsUnique`.

**Main declarations**

- `GradientFlow.yotsutaniSolution` and `GradientFlow.yotsutaniSolution_def`: canonical strong solution `ℝ → H` selected from `GradientFlow.yotsutani_strongSolution_exists`.
- `GradientFlow.isNonautonomousSubdiffStrongSolution_yotsutaniSolution`: verification that `GradientFlow.yotsutaniSolution` is a strong solution on `[0, T]`.
- `GradientFlow.yotsutaniSolution_eq_of_isNonautonomousSubdiffStrongSolution`: uniqueness identification on `[0, T]` against any other strong solution with the same `(φ, T, g, v₀)`.
- `GradientFlow.yotsutaniSolution_continuousOn`, `GradientFlow.yotsutaniSolution_apply_zero`, `GradientFlow.yotsutaniSolution_norm_le_add_sqrt_mul_eLpNorm`, `GradientFlow.yotsutaniSolution_congr_ae`: continuity, initial value, `L²` energy estimate, and a.e.-forcing invariance.
- `GradientFlow.tendstoUniformlyOn_yotsutaniSolution` and `GradientFlow.yotsutaniSolution_lp_tendstoUniformlyOn`: weak-to-uniform complete continuity of `GradientFlow.yotsutaniSolution` in `L²(0, T; H)`.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Nonautonomous Subdifferential Gradient Flows: Solution Operator and Complete Continuity. (9 declarations; Yotsutani 1979; Alvarez & Attouch 2001; Bruck 1975)

**Sources**: [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Showalter 2013](https://doi.org/10.1090/surv/049), *Monotone Operators in Banach Space and Nonlinear Partial Differential Equations*; [Yotsutani 1979](https://doi.org/10.2969/jmsj/03140623), *Evolution equations associated with the subdifferentials*; [Alvarez & Attouch 2001](https://doi.org/10.1023/a:1011253113155), *An Inertial Proximal Method for Maximal Monotone Operators via Discretization of a Nonlinear Oscillator with Damping*; [Bruck 1975](https://doi.org/10.1016/0022-1236(75)90027-0), *Asymptotic convergence of nonlinear contraction semigroups in Hilbert space*


### Nonautonomous Subdifferential Evolution: Yotsutani Existence and Guillaume–Syam

`PaperLib.Analysis.GradientFlow.Nonautonomous.Pillar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/GradientFlow/Nonautonomous/Pillar.lean) · 4 public theorems · 0 definitions · 954 lines

Complete proofs under standard Lean axioms of the existence, uniqueness, and weak-to-uniform complete continuity theorems for nonautonomous convex subdifferential evolution equations `v'(t) + ∂φ_t(v(t)) ∋ g(t)` on `[0, T]` in arbitrary (not necessarily separable) real Hilbert spaces `H`:

1. **Yotsutani strong solution existence** (`GradientFlow.yotsutani_strongSolution_exists`): under `GradientFlow.IsYotsutaniPotentialFamily T Z α φ`, initial data `v₀ ∈ closure {x : H | φ 0 x ≠ ⊤}`, and square-integrable forcing `g ∈ L²(0, T; H)`, there exists a strong solution `v : ℝ → H` on `[0, T]` with `v 0 = v₀`. Combined with `GradientFlow.IsNonautonomousSubdiffStrongSolution.eq_of_eq` from `PaperLib.Analysis.GradientFlow.Nonautonomous.Defs`, this yields `GradientFlow.yotsutani_strongSolution_existsUnique`.
2. **Guillaume–Syam weak-to-uniform complete continuity** (`GradientFlow.guillaumeSyam_completeContinuity`): under the additional compact-sublevel hypothesis `GradientFlow.HasCompactSublevelOnBounded T Z φ`, weakly convergent forcings `gₙ ⇀ g` in `L²(0, T; H)` drive uniform convergence `vₙ → v` on `[0, T]` of the corresponding strong solutions sharing the initial datum `v₀`.

**Main declarations**

- `GradientFlow.yotsutani_strongSolution_exists`: Yotsutani's (1979) existence theorem for nonautonomous subdifferential strong solutions.
- `GradientFlow.guillaumeSyam_completeContinuity`: Guillaume–Syam weak-to-uniform complete continuity under `GradientFlow.HasCompactSublevelOnBounded`.
- `GradientFlow.isNonautonomousSubdiffStrongSolution_unique`: unconditional contraction uniqueness on `[0, T]` for nonautonomous subdifferential strong solutions (re-exporting `GradientFlow.IsNonautonomousSubdiffStrongSolution.eq_of_eq`).
- `GradientFlow.yotsutani_strongSolution_existsUnique`: existence and uniqueness on `[0, T]` combining Yotsutani existence with unconditional contraction uniqueness.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Nonautonomous Subdifferential Evolution: Yotsutani Existence and Guillaume–Syam. (4 declarations; Yotsutani 1979; Alvarez & Attouch 2001; Bruck 1975)

**Sources**: [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Showalter 2013](https://doi.org/10.1090/surv/049), *Monotone Operators in Banach Space and Nonlinear Partial Differential Equations*; [Yotsutani 1979](https://doi.org/10.2969/jmsj/03140623), *Evolution equations associated with the subdifferentials*; [Alvarez & Attouch 2001](https://doi.org/10.1023/a:1011253113155), *An Inertial Proximal Method for Maximal Monotone Operators via Discretization of a Nonlinear Oscillator with Damping*; [Bruck 1975](https://doi.org/10.1016/0022-1236(75)90027-0), *Asymptotic convergence of nonlinear contraction semigroups in Hilbert space*


### Asymptotic Convergence of Exponentially Perturbed Real-Analytic Gradient Systems

`PaperLib.Analysis.GradientFlow.PerturbedAnalytic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/GradientFlow/PerturbedAnalytic.lean) · 3 public theorems · 0 definitions · 676 lines

Proves asymptotic trajectory convergence (`ODE.exists_tendsto_of_perturbed_gradient_analytic`) for exponentially perturbed real-analytic gradient systems `x'(t) = -gradient V (x t) + f t` (`t > 0`) on any finite-dimensional real inner product space `E`: if `x` is continuous on `[0, ∞)` and stays in a compact set `K ⊆ E` on which `V` is real-analytic (`AnalyticOnNhd ℝ V K`), the external forcing satisfies `‖f t‖ ≤ C * Real.exp (-lam * t)` (`C > 0`, `lam > 0`), and `t ↦ ‖gradient V (x t)‖ ^ 2` is uniformly continuous on `[0, ∞)`, then `x(t)` has integrable velocity on a ray `(T₀, ∞)` and converges to a critical point `x_inf ∈ K` (`gradient V x_inf = 0`) as `t → +∞`.

**Main declarations**

- `ODE.exists_tendsto_of_perturbed_gradient_analytic`: convergence of bounded trajectories of exponentially perturbed real-analytic gradient systems.
- `ODE.exists_tendsto_perturbed_gradient_quadratic_witness`: active witness on `ℝ`.
- `ODE.not_exists_tendsto_perturbed_gradient_slow_forcing`: slow-forcing sharpness counterexample on `EuclideanSpace ℝ (Fin 2)`.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Asymptotic Convergence of Exponentially Perturbed Real-Analytic Gradient Systems. (3 declarations; Bolte, Daniilidis & Lewis 2007; Bolte, Daniilidis, Ley & Mazet 2009; Attouch, Bolte, Redont & Soubeyran 2010)

**Sources**: [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Hiriart-Urruty & Lemaréchal 2001](https://doi.org/10.1007/978-3-642-56468-0), *Fundamentals of Convex Analysis*; [Bolte, Daniilidis & Lewis 2007](https://doi.org/10.1137/050644641), *The Łojasiewicz Inequality for Nonsmooth Subanalytic Functions with Applications to Subgradient Dynamical Systems*; [Bolte, Daniilidis, Ley & Mazet 2009](https://doi.org/10.1090/s0002-9947-09-05048-x), *Characterizations of Łojasiewicz inequalities: Subgradient flows, talweg, convexity*; [Attouch, Bolte, Redont & Soubeyran 2010](https://doi.org/10.1287/moor.1100.0449), *Proximal Alternating Minimization and Projection Methods for Nonconvex Problems: An Approach Based on the Kurdyka-Łojasiewicz Inequality*


### Metric HWI, Polyak–Łojasiewicz–Talagrand, and Uniform Contraction Inequalities

`PaperLib.Analysis.GradientFlow.PolyakLojasiewicz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/GradientFlow/PolyakLojasiewicz.lean) · 24 public theorems · 0 definitions · 965 lines

This module develops three interconnected inequalities for metric gradient flows and geodesically convex energies:

1. **Abstract metric HWI inequality**: from the global slope representation `TauCeti.GeodesicallyConvex.descendingSlope_eq_iSup`, every `m`-geodesically convex energy satisfies `(φ x).toReal - (φ y).toReal ≤ dist x y * |∂φ|(x) - (m / 2) * dist x y ^ 2` (together with `ℝ≥0∞` and `EReal` forms), yielding the global Polyak–Łojasiewicz inequality `2 * m * ((φ x).toReal - (φ y).toReal) ≤ |∂φ|(x) ^ 2` when `m > 0`.
2. **Metric Polyak–Łojasiewicz decay and Otto–Villani Talagrand inequality**: along a `2`-curve of maximal slope `u` on `Set.Ici 0` satisfying the Polyak–Łojasiewicz dissipation bound `lam * ((φ (u t)).toReal - E_min) ≤ g (u t) ^ 2`, the energy decays at exact rate `Real.exp (-lam * t)` (when `g` is a strong upper gradient with a.e.-measurable composition), and trajectory distances satisfy the sharp Talagrand inequality `(lam / 4) * dist (u 0) x_inf ^ 2 ≤ (φ (u 0)).toReal - E_min` along any accumulating sequence (and for `Metric.infDist (u 0) K`), with `lam / 4` rather than `lam / 2`.
3. **Regularized Polyak–Łojasiewicz uniform contraction**: an abstract energy-dissipation lemma for sequences of antitone nonnegative energies `E N` satisfying an integral or exponential decay law above threshold `ε` with rate `lam_eps N` having `liminf lam_eps atTop ≥ lam_inf > 0`.
4. **Nontrivial witnesses and sharpness**: on any nontrivial real inner product space, `φ x = ‖x‖ ^ 2 / 2` along `u t = Real.exp (-t) • x₀` attains equality with `lam = 2`, while on `ℝ` the stronger factor `lam / 2` fails.

**Main declarations**

- `TauCeti.GeodesicallyConvex.toENNReal_sub_add_le_edist_mul_descendingSlope`, `TauCeti.GeodesicallyConvex.sub_le_edist_mul_descendingSlope_sub`, `TauCeti.GeodesicallyConvex.hwi_inequality`, `TauCeti.GeodesicallyConvex.sub_le_descendingSlope_sq_div`, `TauCeti.GeodesicallyConvex.toENNReal_sub_le_descendingSlope_sq_div`, `TauCeti.GeodesicallyConvex.mul_sub_le_descendingSlope_sq`.
- `TauCeti.SatisfiesLojasiewiczOn.pl_inequality_of_one_half`, `TauCeti.IsCurveOfMaximalSlope.exp_decay_of_polyakLojasiewicz_between`, `TauCeti.IsCurveOfMaximalSlope.exp_decay_of_polyakLojasiewicz`, `TauCeti.IsCurveOfMaximalSlope.talagrand_inequality_between`, `TauCeti.IsCurveOfMaximalSlope.talagrand_inequality_at`, `TauCeti.IsCurveOfMaximalSlope.talagrand_inequality_of_subseq`, `TauCeti.IsCurveOfMaximalSlope.infDist_sq_le_of_subseq`, `TauCeti.IsCurveOfMaximalSlope.infDist_sublevel_sq_le_of_subseq`, `TauCeti.IsCurveOfMaximalSlope.talagrand_inequality_of_tendsto`, `TauCeti.IsCurveOfMaximalSlope.infDist_sublevel_sq_le_of_tendsto`, `TauCeti.IsCurveOfMaximalSlope.exp_decay_dist_of_polyakLojasiewicz`.
- `TauCeti.exp_decay_of_antitoneOn_integral_le`, `TauCeti.regularized_contraction_of_polyakLojasiewicz`, `TauCeti.regularized_contraction_of_exp_decay`.
- `TauCeti.geodesicallyConvex_half_norm_sq`, `TauCeti.isStrongUpperGradient_descendingSlope_half_norm_sq`, `TauCeti.half_norm_sq_polyakLojasiewicz_witness`, `TauCeti.not_talagrand_half_factor_half_sq`.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Metric HWI, Polyak–Łojasiewicz–Talagrand, and Uniform Contraction Inequalities. (24 declarations; Frankel, Garrigos & Peypouquet 2014; Bolte, Daniilidis & Lewis 2007; Bolte, Daniilidis, Ley & Mazet 2009)

**Sources**: [Braides 2002](https://doi.org/10.1093/acprof:oso/9780198507840.001.0001), *Gamma-Convergence for Beginners*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Frankel, Garrigos & Peypouquet 2014](https://doi.org/10.1007/s10957-014-0642-3), *Splitting Methods with Variable Metric for Kurdyka–Łojasiewicz Functions and General Convergence Rates*; [Bolte, Daniilidis & Lewis 2007](https://doi.org/10.1137/050644641), *The Łojasiewicz Inequality for Nonsmooth Subanalytic Functions with Applications to Subgradient Dynamical Systems*; [Bolte, Daniilidis, Ley & Mazet 2009](https://doi.org/10.1090/s0002-9947-09-05048-x), *Characterizations of Łojasiewicz inequalities: Subgradient flows, talweg, convexity*


### Serfaty's Γ-Convergence Theorem for Hilbert Gradient Flows

`PaperLib.Analysis.GradientFlow.SerfatyConvergence.Convergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/GradientFlow/SerfatyConvergence/Convergence.lean) · 4 public theorems · 0 definitions · 1,023 lines

This module proves Serfaty's `Γ`-convergence theorem for Hilbert gradient flows together with its streamlined corollary for uniformly `λ`-geodesically convex energies, plus a quadratic example and an ill-prepared initial-data counterexample on `ℝ`.

**Main declarations**

- `GradientFlow.serfaty_gamma_convergence_gradientFlow`: general Serfaty `Γ`-convergence theorem on `[0, T]` with `(S1)` (`f ∈ L¹(0, T)`) and `(S2)` (`C ≥ 0`), proving vanishing energy excess on `[0, T]`, strong subdifferential gradient flow equation and energy identity for `v`, and `L²` convergence of `‖deriv (u n)‖` and `g n`.
- `GradientFlow.serfaty_gamma_convergence_of_geodesicallyConvex`: streamlined corollary for uniformly `λ`-geodesically convex `E n` `Γ`-converging to `F` with `IsEVISolution lam (E n) (u n)` and well-prepared initial data.
- `GradientFlow.exists_positive_witness_serfaty_convergence` and `GradientFlow.exists_negative_witness_serfaty_ill_prepared`: quadratic example and ill-prepared initial-data counterexample on `ℝ`.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Serfaty's Γ-Convergence Theorem for Hilbert Gradient Flows and Witnesses. (4 declarations; Serfaty 2011; Mielke, Rossi & Savaré 2012)

**Sources**: [Braides 2002](https://doi.org/10.1093/acprof:oso/9780198507840.001.0001), *Gamma-Convergence for Beginners*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Serfaty 2011](https://doi.org/10.3934/dcds.2011.31.1427), *Gamma-convergence of gradient flows on Hilbert and metric spaces and applications*; [Mielke, Rossi & Savaré 2012](https://doi.org/10.1007/s00032-012-0190-y), *Variational Convergence of Gradient Flows and Rate-Independent Evolutions in Metric Spaces*


### Asymptotic Energy Excess, Ortner's Slope Lower Semicontinuity, and Hilbert Chain Rule

`PaperLib.Analysis.GradientFlow.SerfatyConvergence.OrtnerSlope` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/GradientFlow/SerfatyConvergence/OrtnerSlope.lean) · 18 public theorems · 2 definitions · 822 lines

This module provides the static and chain-rule foundations for Serfaty's `Γ`-convergence theorem for Hilbert gradient flows (`PaperLib.Analysis.GradientFlow.SerfatyConvergence.Convergence`):

- asymptotic energy excess `GradientFlow.energyExcess` and `GradientFlow.energyExcessReal`;
- stability of `λ`-geodesic convexity under `Γ`-convergence (`GradientFlow.geodesicallyConvex_of_tendstoGamma`);
- Ortner's subgradient-norm and descending-slope lower semicontinuity theorems;
- the integral Grönwall vanishing lemma and the Hilbert `L²` chain-rule dissipation lower bound for proper, lower semicontinuous, `λ`-geodesically convex energies.

**Main declarations**

- `GradientFlow.energyExcess`, `GradientFlow.energyExcessReal`, `GradientFlow.energyExcess_nonneg_of_le_liminf`, `GradientFlow.energyExcess_eq_zero_iff_tendsto`, `GradientFlow.energyExcess_eq_zero_of_tendsto`.
- `GradientFlow.geodesicallyConvex_of_tendstoGamma`.
- `GradientFlow.le_liminf_norm_minimalSubgradient_of_tendstoGamma`, `GradientFlow.le_liminf_descendingSlope_of_tendstoGamma_geodesicallyConvex`.
- `GradientFlow.gronwall_zero_of_le_integral`, `GradientFlow.aemeasurable_descendingSlope_Ioc`, `GradientFlow.chainRule_dissipation_le_of_geodesicallyConvex`, `GradientFlow.toReal_liminf_ofReal_add_le_liminf`.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Asymptotic Energy Excess, Ortner's Slope Lower Semicontinuity, and Hilbert Chain Rule. (18 declarations; Serfaty 2011; Mielke, Rossi & Savaré 2012)

**Sources**: [Braides 2002](https://doi.org/10.1093/acprof:oso/9780198507840.001.0001), *Gamma-Convergence for Beginners*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Serfaty 2011](https://doi.org/10.3934/dcds.2011.31.1427), *Gamma-convergence of gradient flows on Hilbert and metric spaces and applications*; [Mielke, Rossi & Savaré 2012](https://doi.org/10.1007/s00032-012-0190-y), *Variational Convergence of Gradient Flows and Rate-Independent Evolutions in Metric Spaces*


### Smooth Negative Gradient Flow Trajectories and Asymptotic Stationarity

`PaperLib.Analysis.GradientFlow.SmoothGradientFlow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/GradientFlow/SmoothGradientFlow.lean) · 17 public theorems · 1 definitions · 452 lines

This module develops energy dissipation, seminorm square-integrability, and asymptotic stationarity for $C^1$ negative gradient flow trajectories on the half-line $[0, \infty)$ in a real Hilbert space.

**Public declarations** (extracted from source; the module docstring lists none)

`IsGradientFlowSol`, `isGradientFlowSol_def`, `isGradientFlowSol_iff`, `IsGradientFlowSol.contDiffOn`, `IsGradientFlowSol.derivWithin_eq`, `IsGradientFlowSol.isIntegralCurveOn`, `isIntegralCurveOn_neg_gradient_iff_isGradientFlowSol`, `IsGradientFlowSol.hasDerivWithinAt_comp`, `IsGradientFlowSol.antitoneOn_comp`, `IsGradientFlowSol.eq_const_of_const_comp`, `IsGradientFlowSol.integral_norm_gradient_sq_eq_sub`, `IsGradientFlowSol.integral_seminorm_sq_le_mul_sub`, `IsGradientFlowSol.exists_pos_integral_seminorm_sq_le_mul_sub`, `IsGradientFlowSol.integral_normSeminorm_sq_eq_sub`, `IsGradientFlowSol.converges`, `IsGradientFlowSol.bounded_tendsto_zero`, `IsGradientFlowSol.bounded_converges`, `exists_isGradientFlowSol_exp_decay`

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Smooth Negative Gradient Flow Trajectories and Asymptotic Stationarity. (17 declarations; Bruck 1975; Rockafellar 1970; Muratori & Savaré 2019)

**Sources**: [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Showalter 2013](https://doi.org/10.1090/surv/049), *Monotone Operators in Banach Space and Nonlinear Partial Differential Equations*; [Bruck 1975](https://doi.org/10.1016/0022-1236(75)90027-0), *Asymptotic convergence of nonlinear contraction semigroups in Hilbert space*; [Rockafellar 1970](https://doi.org/10.2140/pjm.1970.33.209), *On the maximal monotonicity of subdifferential mappings*; [Muratori & Savaré 2019](https://doi.org/10.1016/j.jfa.2019.108347), *Gradient flows and Evolution Variational Inequalities in metric spaces. I: Structural properties*


### Weighted Curves of Maximal Slope and Perturbed De Giorgi Interpolation

`PaperLib.Analysis.GradientFlow.WeightedMaximalSlope` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/GradientFlow/WeightedMaximalSlope.lean) · 38 public theorems · 4 definitions · 965 lines

This module extends the quadratic metric gradient-flow theory of `TauCeti` to time-dependent rate functions `λ : ℝ → ℝ≥0∞` (Tribuzio 2018; Braides–Tribuzio 2020) and weighted minimizing-movement schemes with step-dependent weights `a : ℕ → ℝ≥0`.

**Main declarations**

- `TauCeti.weightedDissipation`, `TauCeti.IsWeightedCurveOfMaximalSlope`, `AbsolutelyContinuousOnInterval.lintegral_mul_metricDerivative_le_weightedDissipation`, `TauCeti.IsStrongUpperGradient.le_add_weightedDissipation`, `TauCeti.IsWeightedCurveOfMaximalSlope.apply_eq_add_weightedDissipation`, `TauCeti.isWeightedCurveOfMaximalSlope_const_one_iff`, `TauCeti.isWeightedCurveOfMaximalSlope_Icc_iff`, `TauCeti.isWeightedCurveOfMaximalSlope_of_hasDerivAt`, `TauCeti.isWeightedCurveOfMaximalSlope_integral_neg_id`, `TauCeti.not_isWeightedCurveOfMaximalSlope_const_zero_neg_id`.
- `TauCeti.mem_moreauYosidaResolvent_div_iff`, `TauCeti.descendingSlope_le_mul_edist_div_of_mem_moreauYosidaResolvent_div`, `TauCeti.moreauYosida_div_add_weighted_integral_eq`, `TauCeti.apply_add_weighted_penalty_add_weighted_integral_eq`, `TauCeti.apply_add_weighted_penalty_add_weighted_lintegral_le`, `TauCeti.apply_add_weighted_penalty_add_lintegral_descendingSlope_le`.
- `TauCeti.weightedDeGiorgiSlope`, `TauCeti.discreteMetricSpeed`, `TauCeti.descendingSlope_deGiorgiInterpolant_le_weightedDeGiorgiSlope`, `TauCeti.weighted_discrete_energy_identity`, `TauCeti.weighted_discrete_energy_lintegral_le`, `TauCeti.weighted_discrete_energy_lintegral_descendingSlope_le`, `TauCeti.edist_sq_le_mul_sum_inv_mul_sum_weighted_penalty`, `TauCeti.edist_sq_le_mul_sum_inv_of_perturbed_orbit`.

**Literature-linked results**

- *theorem, related* — Theorems proved under standard Lean axioms in Weighted Curves of Maximal Slope and Perturbed De Giorgi Interpolation. (25 declarations; Muratori & Savaré 2019; Savaré 2007; Otto & Westdickenberg 2005)
- *theorem, related* — Theorems proved under standard Lean axioms in Weighted Curves of Maximal Slope and Perturbed De Giorgi Interpolation. (13 declarations; Muratori & Savaré 2019; Savaré 2007; Otto & Westdickenberg 2005)

**Sources**: [Braides 2002](https://doi.org/10.1093/acprof:oso/9780198507840.001.0001), *Gamma-Convergence for Beginners*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Muratori & Savaré 2019](https://doi.org/10.1016/j.jfa.2019.108347), *Gradient flows and Evolution Variational Inequalities in metric spaces. I: Structural properties*; [Savaré 2007](https://doi.org/10.1016/j.crma.2007.06.018), *Gradient flows and diffusion semigroups in metric spaces under lower curvature bounds*; [Otto & Westdickenberg 2005](https://doi.org/10.1137/050622420), *Eulerian Calculus for the Contraction in the Wasserstein Distance*


