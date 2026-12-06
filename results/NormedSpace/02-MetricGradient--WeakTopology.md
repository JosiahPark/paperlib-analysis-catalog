# Normed Space — MetricGradient – WeakTopology

Area `PaperLib.Analysis.NormedSpace` of DeepMind's PaperLib: 107 modules, 3,464 public theorems, 542 definitions. This file is part 2 of 2 (44 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `MetricGradient` | 54 | Metric Gradients in Normed Spaces |
| `MetricQuotient` | 21 | Metric Quotients and Subspace Duality of $c_0$ |
| `ModularSpace` | 61 | Nakano Modular Spaces, Convex Modulars, and the $\Delta_s$-Condition |
| `ModulusSupport` | 45 | Modulus Support Functionals |
| `MultiSmooth` | 74 | Multi-Smoothness of Finite Order and Smooth Bounded Linear Operators |
| `NearlyUniformConvexity` | 50 | Nearly Uniform Convexity and the Uniform Kadec–Klee Property |
| `Opial` | 15 | Opial and Uniform Opial Properties |
| `OpialConvergence` | 24 | Anchor-Norm Opial Asymptotics and Inner-Product Quadratic Form Discriminants |
| `Orthogonality` | 39 | Birkhoff--James, Roberts, and Isosceles Orthogonality |
| `PadicHilbert` | 83 | Non-Archimedean and $p$-adic Hilbert Spaces |
| `ParallelPairs` | 53 | Parallel and Triangle Equality Attaining Pairs in Normed Spaces |
| `PerfectlyHomogeneousBasis` | 18 | Perfectly Homogeneous Schauder Bases and Zippin's Classification Theorem |
| `PiLpDual` | 32 | Duality, Extreme Points, Reflexivity, and Smoothness of Finite $\ell^p$-Products |
| `PointedLipschitz` | 54 | Pointed Lipschitz Spaces and Lipschitz-Free Banach Spaces |
| `Polarization` | 42 | Linear Polarization Constants and Real Polarization Problems |
| `PolarizationAsymptotics` | 27 | Asymptotic Linear Polarization Constants, Cube Averaging, and Equality Rigidity |
| `Polyhedral` | 12 | Polyhedral Normed Spaces |
| `PowerConvexity` | 58 | Modulus $p$-Convexity, Lindenstrauss Power Duality, and $L^p$ Spaces |
| `PowerSmoothness` | 41 | $q$-Smooth Normed Spaces, Xu's Bregman Inequality, and Duality Map Regularity |
| `PowerUniformConvexity` | 39 | Power-Type Uniform Convexity, Metric Projections, and Fréchet Smoothness |
| `PrimaryLp` | 19 | Primary Banach Spaces, $L^p[0, 1]$, and Complemented Hilbert Embeddings |
| `QuasiBanach` | 120 | Quasi-Normed Spaces, Sequential Quasi-Completeness, and the Contraction Principle |
| `QuasiBanachConvexity` | 41 | Aoki–Rolewicz `p`-Norm Renorming and `p`-Banach Convexity |
| `QuasiNormedGroup` | 43 | Quasi-Normed Abelian Groups and Group Aoki–Rolewicz Renorming |
| `Rainwater` | 10 | Simons' Inequality and Rainwater's Theorem |
| `RectangularConstant` | 57 | Joly's Rectangular Constant and Serb's Rectangular Moduli |
| `RectangularInnerProduct` | 18 | Rectangular Orthogonality Bounds and Inner Product Space Characterization |
| `RotundPoint` | 62 | Pointwise Rotundity, Same-Direction Triangle Equality, and $\ell^2$-Product Spheres |
| `RyllNardzewski` | 37 | Ryll--Nardzewski Fixed-Point Theorem and Invariant-Complement Decomposition |
| `SeparableSmoothDual` | 27 | Separable Reduction of Smoothness for Strong Duals |
| `SimonsMilman` | 19 | Symmetric Norming Sets, Minimax Simons Inequality, and Rainwater–Simons Limsup Identity |
| `SmoothConvexNorm` | 44 | Smooth Strictly Convex Norms, Legendre Duality, and Smooth Approximations |
| `Smoothness` | 52 | Directional Norm Tangents and Smooth Normed Spaces |
| `SmulyanSmoothness` | 7 | Šmulian's Criterion and Dual Sequential Characterization |
| `SuperReflexive` | 29 | Super-Reflexive Normed Spaces, Equivariant Renorming, Day's Theorem, and Chebyshev Centers |
| `TwoSmooth` | 22 | `(2, D)`-Smooth Normed Spaces |
| `UniformModulus` | 27 | $q$-Uniform Convexity, $p$-Uniform Smoothness, and $2$-Convexity Bridge |
| `UniformSmoothness` | 30 | Modulus of Smoothness, Uniform Smoothness, and Lindenstrauss Duality |
| `WeakAlphaFour` | 6 | Strong Fréchet–Urysohn ($\alpha_4$) Property of Weakly Compact Sets and Dual Null Sequences |
| `WeakCompactHull` | 27 | The Krein–Šmulian Weak Compactness Theorem |
| `WeakDualityMap` | 58 | Weakly Continuous Duality Mappings and Opial Inequalities |
| `WeakStarAuerbach` | 14 | Krein–Krasnoselskii–Milman Inclination, Day's Weak-* Null Auerbach Systems, and Compact Uniformity |
| `WeakStarSubspace` | 22 | Weak-Star Closed Subspaces of the Dual and Reflexivity |
| `WeakTopology` | 30 | Comparison of the Norm and Weak Topologies |

### Metric Gradients in Normed Spaces

`PaperLib.Analysis.NormedSpace.MetricGradient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/NormedSpace/MetricGradient.lean) · 54 public theorems · 2 definitions · 982 lines

This module develops the Golomb--Tapia metric gradient in real seminormed and normed linear spaces, including its variational norm-squared characterization, closedness and convexity, existence in reflexive normed spaces via weak compactness of closed balls, uniqueness under strict convexity, identification with the Riesz dual and Fréchet gradient in inner product and Hilbert spaces, steepest ascent and descent properties for Fréchet-differentiable functionals, duality-set correspondence, and sharpness witnesses on Euclidean spaces, supremum-norm spaces, `ℓ¹(ℕ; ℝ)`, and incomplete pre-Hilbert subspaces of `ℓ²(ℕ; ℝ)`.

**Main declarations**

- `NormedSpace.metricGradientSet`: the Golomb--Tapia metric gradient set `{η : E | ‖η‖ ≤ ‖ℓ‖ ∧ ∀ v : E, ‖v‖ ≤ ‖ℓ‖ → ℓ v ≤ ℓ η}` of a continuous linear functional `ℓ : StrongDual ℝ E`.
- `NormedSpace.metricGradientSet_def`, `NormedSpace.mem_metricGradientSet_iff`, `NormedSpace.mem_metricGradientSet_iff_eq_norm_sq`, `NormedSpace.norm_eq_of_mem_metricGradientSet`, `NormedSpace.zero_mem_metricGradientSet_iff`, `NormedSpace.metricGradientSet_zero`, `NormedSpace.metricGradientSet_smul_nonneg`, `NormedSpace.metricGradientSet_smul_of_ne_zero`, `NormedSpace.metricGradientSet_neg`: definitional, norm-attainment, and scaling API.
- `NormedSpace.mem_metricGradientSet_iff_mem_dualitySet`, `NormedSpace.mem_metricGradientSet_iff_mem_dualitySetP_two`, `NormedSpace.mem_metricGradientSet_iff_dualityMapP_eq`: exact inverse-relation equivalence with `TauCeti.dualitySet ℝ`, `NormedSpace.dualitySetP 2`, and `NormedSpace.dualityMapP 2`.
- `NormedSpace.isClosed_metricGradientSet`, `NormedSpace.convex_metricGradientSet`: topological closedness and convexity.
- `NormedSpace.metricGradientSet_nonempty_of_reflexive`: existence of a metric gradient in any reflexive real normed space.
- `NormedSpace.subsingleton_metricGradientSet_of_strictConvex`, `NormedSpace.existsUnique_mem_metricGradientSet`: uniqueness under `StrictConvexSpace ℝ E` and existence-uniqueness in reflexive strictly convex spaces.
- `InnerProductSpace.metricGradientSet_toDualMap`, `InnerProductSpace.metricGradientSet_eq_singleton`: inner-product and Hilbert-space identifications.
- `NormedSpace.metricGradient`, `NormedSpace.metricGradient_def`, `NormedSpace.mem_metricGradient_iff`, `NormedSpace.isClosed_metricGradient`, `NormedSpace.convex_metricGradient`, `NormedSpace.metricGradient_nonempty_of_reflexive`, `NormedSpace.subsingleton_metricGradient_of_strictConvex`, `NormedSpace.existsUnique_mem_metricGradient`, `NormedSpace.fderiv_apply_of_mem_metricGradient`, `NormedSpace.fderiv_apply_neg_of_mem_metricGradient`, `InnerProductSpace.metricGradient_eq_singleton_gradient`, `InnerProductSpace.metricGradient_eq_singleton_of_hasGradientAt`: metric gradient of a scalar function `f : E → ℝ` at `x : E`, steepest ascent/descent identities, and Hilbert-gradient coincidence.
- Non-vacuity and sharpness witnesses on `EuclideanSpace ℝ (Fin 2)`, `(Fin 2 → ℝ, ‖·‖_∞)`, `lp (fun _ : ℕ ↦ ℝ) 1`, and an incomplete finitely supported subspace of `lp (fun _ : ℕ ↦ ℝ) 2`.

**Literature-linked results**

- *theorem, exact match* — Variational norm-squared characterization, closedness, convexity, existence in reflexive spaces, and uniqueness under strict convexity for the metric gradient. (54 declarations; Golomb & Tapia 1972; Asplund 1967)

**Sources**: [Holmes 1975](https://doi.org/10.1007/978-1-4684-9369-6), *Geometric Functional Analysis and its Applications*; [Singer 1970](https://doi.org/10.1007/978-3-662-41583-2), *Best Approximation in Normed Linear Spaces by Elements of Linear Subspaces*; [Zălinescu 2002](https://doi.org/10.1142/5021), *Convex Analysis in General Vector Spaces*; [Golomb & Tapia 1972](https://doi.org/10.1007/bf01404401), *The metric gradient in normed linear spaces*; [Asplund 1967](https://doi.org/10.1090/s0002-9904-1967-11678-1), *Positivity of duality mappings*


### Metric Quotients and Subspace Duality of $c_0$

`PaperLib.Analysis.NormedSpace.MetricQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/NormedSpace/MetricQuotient.lean) · 21 public theorems · 12 definitions · 586 lines

Develops metric quotient operators between normed spaces over a scalar field $\mathbb{K}$ satisfying `RCLike 𝕜` and applies them to the canonical isometric identification of the strong dual of an arbitrary submodule of $c_0$ with a quotient of $\ell^1$.

**Main declarations**

- `ContinuousLinearMap.IsMetricQuotient`, `ContinuousLinearMap.isMetricQuotient_def`, `ContinuousLinearMap.isMetricQuotient_iff`, `ContinuousLinearMap.IsMetricQuotient.surjective`, `ContinuousLinearMap.IsMetricQuotient.opNorm_le_one`, `ContinuousLinearMap.IsMetricQuotient.isometry_precomp`, `ContinuousLinearMap.isMetricQuotient_of_opNorm_le_one_of_norm_le_precomp`, `ContinuousLinearMap.IsMetricQuotient.quotientIso`, `ContinuousLinearMap.isMetricQuotient_of_quotientIso`.
- `NormedSpace.JohnsonSzankowski.c0SumSubmoduleDualMap`, `NormedSpace.JohnsonSzankowski.ker_c0SumSubmoduleDualMap`, `NormedSpace.JohnsonSzankowski.isMetricQuotient_c0SumSubmoduleDualMap`, `NormedSpace.JohnsonSzankowski.closedSubmoduleC0SumDualEquiv`.
- `NormedSpace.JohnsonSzankowski.c0RealDualEquiv`, `NormedSpace.JohnsonSzankowski.c0Annihilator`, `NormedSpace.JohnsonSzankowski.c0SubmoduleDualMap`, `NormedSpace.JohnsonSzankowski.ker_c0SubmoduleDualMap`, `NormedSpace.JohnsonSzankowski.isMetricQuotient_c0SubmoduleDualMap`, `NormedSpace.JohnsonSzankowski.closedSubmoduleC0DualEquiv`, `NormedSpace.JohnsonSzankowski.closedSubmoduleC0DualEquiv_apply_mk`.

**Literature-linked results**

- *theorem, exact match* — Characterization of metric quotient operators and isometric identification of the strong dual of every closed subspace of c₀ with a quotient of ℓ¹. (21 declarations; Lindenstrauss 1964; Pełczyński 1960; Zippin 1977)

**Sources**: [Megginson 1998](https://doi.org/10.1007/978-1-4612-0603-3), *An Introduction to Banach Space Theory*; [Albiac & Kalton 2016](https://doi.org/10.1007/978-3-319-31557-7), *Topics in Banach Space Theory*; [Conway 1985](https://doi.org/10.1007/978-1-4757-3828-5), *A Course in Functional Analysis*; [Lindenstrauss 1964](https://doi.org/10.1090/memo/0048), *Extension of compact operators*; [Pełczyński 1960](https://doi.org/10.4064/sm-19-2-209-228), *Projections in certain Banach spaces*; [Zippin 1977](https://doi.org/10.1007/bf03007653), *The separable extension problem*


### Nakano Modular Spaces, Convex Modulars, and the $\Delta_s$-Condition

`PaperLib.Analysis.NormedSpace.ModularSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/NormedSpace/ModularSpace.lean) · 61 public theorems · 9 definitions · 776 lines

Foundational theory of real-valued Nakano modulars and convex modulars on arbitrary vector spaces over `𝕜` with `[RCLike 𝕜]` (`ℝ` or `ℂ`), the associated modular subspace `NormedSpace.modularSubmodule`, the $\Delta_s$-growth condition `NormedSpace.HasDeltaCondition`, sequential modular convergence `NormedSpace.ModularTendsto`, modular Cauchy sequences `NormedSpace.IsModularCauchy`, modular completeness `NormedSpace.IsModularComplete`, bridges to normed and Banach spaces, and a concrete non-homogeneous convex modular witness on `ℝ × ℝ`.

**Main declarations**

- `NormedSpace.IsModular`, `NormedSpace.IsConvexModular`: predicates for a Nakano modular and convex modular `ρ : Y → ℝ` on a `𝕜`-vector space `Y`, with `_def`/`_iff` API, zero/sign/subtraction symmetries, radial monotonicity `IsModular.monotone_smul`, unit-ball contraction `IsModular.smul_le_of_norm_le_one`, `IsConvexModular.smul_le_of_le_one`, and finite convex combination inequality `IsConvexModular.sum_smul_le`.
- `NormedSpace.MemModularSpace`, `NormedSpace.modularSubmodule`: the modular vector subspace `Y_ρ = {u ∈ Y : ρ (t • u) → 0 as t → 0}` and equality `modularSubmodule_eq_top_of_convex` when `ρ` is a convex modular.
- `NormedSpace.HasDeltaCondition`: the $\Delta_s$-condition `∃ τ > 0, ∀ u ∈ Y_ρ, ρ ((s : 𝕜) • u) ≤ τ * ρ u`, iterated power scaling `HasDeltaCondition.pow_smul_le`, and the sharp lower bound `s ≤ τ` on nontrivial convex modular spaces (`IsConvexModular.le_tau_of_hasDeltaCondition`).
- `NormedSpace.ModularTendsto`, `NormedSpace.IsModularCauchy`, `NormedSpace.IsModularComplete`: sequential modular convergence, limit uniqueness `IsModular.eq_of_modularTendsto`, translation and convex-combination stability, unit-scalar stability, and Cauchy completeness.
- `NormedSpace.IsConvexModular.ofNormedSpace`, `NormedSpace.IsModular.ofNormedSpace`, `NormedSpace.hasDeltaCondition_ofNormedSpace`, `NormedSpace.isModularComplete_iff_completeSpace`: exact bridges with Mathlib normed and Banach spaces.
- `NormedSpace.prodPowerModular`: non-homogeneous mixed-power convex modular `|(x, y)|₁₂ = |x| + |y|²` on `ℝ × ℝ` satisfying the $\Delta_2$-condition with sharp constant `τ = 4`.

**Literature-linked results**

- *theorem, close match* — Vector-space structure of modular subspaces, convexity and scaling bounds, and equivalence of modular and norm convergence under Δ_s. (61 declarations; Figiel 1976)

**Sources**: [Musielak 1983](https://doi.org/10.1007/bfb0072210), *Orlicz Spaces and Modular Spaces*; [Lindenstrauss & Tzafriri 1979](https://doi.org/10.1007/978-3-662-35347-9), *Classical Banach Spaces II*; [Figiel 1976](https://doi.org/10.4064/sm-56-2-121-155), *On the moduli of convexity and smoothness*


### Modulus Support Functionals

`PaperLib.Analysis.NormedSpace.ModulusSupport` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/NormedSpace/ModulusSupport.lean) · 45 public theorems · 3 definitions · 530 lines

This module develops the theory of **modulus support functionals** on seminormed and normed vector spaces over `𝕜` satisfying `RCLike 𝕜` (`ℝ` or `ℂ`).

**Main declarations**

- `StrongDual.IsModulusSupport`, `StrongDual.modulusSupportSet`, `StrongDual.modulusAttainingSet`: core definitions and basic API (`isModulusSupport_def`, `mem_modulusSupportSet_iff`, `mem_modulusAttainingSet_iff`, `zero_notMem_modulusSupportSet`, `zero_mem_modulusAttainingSet`, `modulusSupportSet_subset_modulusAttainingSet`, `modulusSupportSet_eq_empty_iff_modulusAttainingSet_eq_singleton`).
- `StrongDual.bddAbove_norm_image_of_isBounded`, `StrongDual.isMaxOn_norm_iff_eq_sSup`, `StrongDual.isModulusSupport_iff_sSup`, `StrongDual.mem_modulusSupportSet_iff_sSup`, `StrongDual.mem_modulusAttainingSet_iff_sSup`: boundedness and `sSup` characterizations guarded against totalized supremum defaults.
- `StrongDual.IsModulusSupport.smul`, `StrongDual.IsModulusSupport.neg`, `StrongDual.modulusSupportSet_neg`, `StrongDual.modulusSupportSet_smul`, `StrongDual.isModulusSupport_comp_continuousLinearEquiv`: scaling and continuous linear equivalence invariance.
- `RCLike.eq_zero_of_norm_add_le_of_norm_sub_le`, `StrongDual.apply_eq_zero_of_isMaxOn_norm_of_mem_add_sub`, `StrongDual.not_mem_interior_of_isMaxOn_norm`, `StrongDual.not_mem_interior_of_isModulusSupport`, `StrongDual.mem_frontier_of_isMaxOn_norm`, `StrongDual.mem_frontier_of_isModulusSupport`: parallelogram perturbation criterion and boundary localization of modulus attainment.
- `StrongDual.isMaxOn_norm_of_isMaxOn_re_of_symmetric`, `StrongDual.isMaxOn_norm_of_isMaxOn_re_of_circled`, `StrongDual.dense_modulusSupportSet_of_circled`, `StrongDual.dense_modulusSupportSet_real_of_symmetric`: comparison with real-part support functionals and Bishop--Phelps norm density for circled (and real symmetric) bounded complete convex sets.
- `StrongDual.modulusSupportSet_closedBall_self`, `StrongDual.modulusSupportSet_closedBall_self_nonempty`, `IsOpen.modulusSupportSet_eq_empty`, `StrongDual.modulusSupportSet_ball`: unit-ball examples and open-set obstructions.

**Literature-linked results**

- *theorem, exact match* — Structural properties, balanced-hull relations, homogeneity, and attainment criteria for modulus support functionals. (43 declarations; Bishop & Phelps 1961; James 1957; Sain 2017)

**Sources**: [Megginson 1998](https://doi.org/10.1007/978-1-4612-0603-3), *An Introduction to Banach Space Theory*; [Fabian, Habala, Hájek et al. 2001](https://doi.org/10.1007/978-1-4757-3480-5), *Functional Analysis and Infinite-Dimensional Geometry*; [Phelps 1989](https://doi.org/10.1007/bfb0089089), *Convex Functions, Monotone Operators and Differentiability*; [Bishop & Phelps 1961](https://doi.org/10.1090/s0002-9904-1961-10514-4), *A proof that every Banach space is subreflexive*; [James 1957](https://doi.org/10.2307/1970122), *Reflexivity and the Supremum of Linear Functionals*; [Sain 2017](https://doi.org/10.1016/j.jmaa.2017.07.070), *On the norm attainment set of a bounded linear operator*


### Multi-Smoothness of Finite Order and Smooth Bounded Linear Operators

`PaperLib.Analysis.NormedSpace.MultiSmooth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/NormedSpace/MultiSmooth.lean) · 74 public theorems · 8 definitions · 1,349 lines

This module develops pointwise smoothness, $k$-smoothness, and multi-smoothness of finite order in real normed spaces, together with the Sain--Paul--Mal--Ray characterization of smooth points in spaces of bounded linear operators and explicit geometric witnesses on $\ell_1^2$ and $\mathcal{B}(\ell_2^2)$.

**Main declarations**

- `NormedSpace.IsSmoothPoint`, `NormedSpace.IsKSmooth`, `NormedSpace.IsFiniteMultiSmooth`: pointwise smoothness, $k$-smoothness, and finite-order multi-smoothness for nonzero vectors, with `_def`/`_iff` characterizations, `isFiniteMultiSmooth_iff_exists_isKSmooth`, `isSmoothPoint_iff_isKSmooth_one`, and `isSmoothNorm_iff_forall_isSmoothPoint`.
- `NormedSpace.normingStates_isExtreme_closedBall`, `NormedSpace.IsSmoothPoint.normingState_mem_extremePoints`: extreme-subset preservation of norming states inside $B_{E^*}$.
- `LinearIsometryEquiv.isSmoothPoint_iff`, `LinearIsometryEquiv.isKSmooth_iff`, `LinearIsometryEquiv.isFiniteMultiSmooth_iff`: invariance under linear isometric equivalences.
- `ContinuousLinearMap.dualTensor`, `ContinuousLinearMap.dualTensor_mem_normingStates`, `ContinuousLinearMap.normAttainmentSet_eq_pair_of_isSmoothPoint`, `NormedSpace.IsSmoothPoint.apply_of_normAttainmentSet`, `NormedSpace.IsBirkhoffOrthogonal.apply_of_normAttainmentSet_of_isSmoothPoint`, `ContinuousLinearMap.mem_extremePoints_of_normAttainmentSet_subset_pair`: the Sain--Paul--Mal--Ray theorem and norm-attainment extreme-point criterion.
- `NormedSpace.isKSmooth_two_toLp_one_zero_piLp_one`, `NormedSpace.isSmoothPoint_toLp_one_one_piLp_one`, `NormedSpace.not_isFiniteMultiSmooth_zero_piLp_one`, `NormedSpace.rankOneProjPiLpTwo`, `NormedSpace.isSmoothPoint_rankOneProjPiLpTwo`, `NormedSpace.normAttainmentSet_rankOneProjPiLpTwo`, `NormedSpace.not_isSmoothPoint_id_piLpTwo`: concrete non-vacuity and sharpness witnesses on $\ell_1^2$ and $\mathcal{B}(\ell_2^2)$.

**Literature-linked results**

- *theorem, exact match* — Characterizations of k-smoothness and smooth points in spaces of bounded linear operators via norm-attainment and supporting functionals. (74 declarations; Paul, Sain & Ghosh 2016; Mal & Paul 2019; Sain 2017)

**Sources**: [Alsina, Sikorska & Tomás 2009](https://doi.org/10.1142/9789814287272), *Norm Derivatives and Characterizations of Inner Product Spaces*; [Fabian, Habala, Hájek et al. 2001](https://doi.org/10.1007/978-1-4757-3480-5), *Functional Analysis and Infinite-Dimensional Geometry*; [Harmand, Werner & Werner 1993](https://doi.org/10.1007/bfb0084355), *M-Ideals in Banach Spaces and Banach Algebras*; [Paul, Sain & Ghosh 2016](https://doi.org/10.1016/j.laa.2016.06.024), *Birkhoff–James orthogonality and smoothness of bounded linear operators*; [Mal & Paul 2019](https://doi.org/10.1016/j.laa.2019.10.013), *Characterization of k-smooth operators between Banach spaces*; [Cudia 1964](https://doi.org/10.1090/s0002-9947-1964-0163143-9), *The geometry of Banach spaces. Smoothness*; [Sain 2017](https://doi.org/10.1016/j.jmaa.2016.10.064), *Birkhoff–James orthogonality of linear operators on finite dimensional Banach spaces*


### Nearly Uniform Convexity and the Uniform Kadec–Klee Property

`PaperLib.Analysis.NormedSpace.NearlyUniformConvexity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/NormedSpace/NearlyUniformConvexity.lean) · 50 public theorems · 7 definitions · 1,176 lines

Flags: 1 formalization caveat

This module develops sequence separation (`NormedSpace.seqSep`), the uniform Kadec–Klee property (`NormedSpace.HasUniformKadecKlee`), nearly uniform convexity (`NormedSpace.IsNearlyUniformlyConvex`), and `k`-nearly uniform convexity (`NormedSpace.IsKNearlyUniformlyConvex`), Huff's full characterization of nearly uniformly convex Banach spaces as reflexive spaces with the uniform Kadec–Klee property, the convexity hierarchy `UniformConvexSpace → IsKNearlyUniformlyConvex → IsNearlyUniformlyConvex → HasUniformKadecKlee → HasKadecKlee`, power-sum inequalities, and separating positive/negative witnesses.

**Main declarations**

- `NormedSpace.seqSep`, `NormedSpace.IsEpsSeparated`, `NormedSpace.IsEpsSeparatedLe`: pairwise infimum separation of a sequence and its strict/non-strict `ε`-separation predicates.
- `NormedSpace.totallyBounded_range_or_exists_strictMono_isEpsSeparated`, `NormedSpace.seqSep_eq_zero_of_totallyBounded_range`: dichotomy between totally bounded range and `ε`-separated subsequences.
- `NormedSpace.hasKadecKlee_iff_sphere`: unit-sphere equivalence for `NormedSpace.HasKadecKlee` over `RCLike` scalars.
- `NormedSpace.HasUniformKadecKlee`, `NormedSpace.HasUniformKadecKlee.toHasKadecKlee`: the uniform Kadec–Klee property and its implication to `NormedSpace.HasKadecKlee`.
- `NormedSpace.IsNearlyUniformlyConvex`, `NormedSpace.IsKNearlyUniformlyConvex`, `NormedSpace.IsKNearlyUniformlyConvexUnrestricted`: Huff's nearly uniform convexity and Kutzarova's `k`-nearly uniform convexity (ordered and unrestricted).
- `UniformConvexSpace.exists_forall_sphere_norm_add_lt_two_sub`, `UniformConvexSpace.toIsKNearlyUniformlyConvex`, `UniformConvexSpace.toIsNearlyUniformlyConvex`, `NormedSpace.IsKNearlyUniformlyConvex.succ`, `NormedSpace.IsKNearlyUniformlyConvex.toIsNearlyUniformlyConvex`, `NormedSpace.IsNearlyUniformlyConvex.toHasUniformKadecKlee`: the convexity implication hierarchy.
- `NormedSpace.IsNearlyUniformlyConvex.nonempty_iInter_of_antitone_isClosed_convex_isBounded`, `NormedSpace.IsNearlyUniformlyConvex.surjective_inclusionInDoubleDual`, `NormedSpace.isNearlyUniformlyConvex_of_surjective_inclusionInDoubleDual_of_hasUniformKadecKlee`, `NormedSpace.isNearlyUniformlyConvex_iff_reflexive_and_hasUniformKadecKlee`: Huff's Cantor-type intersection theorem, reflexivity of NUC Banach spaces, and the full characterization `(NUC) ↔ reflexive ∧ (UKK)`.
- `NormedSpace.isNearlyUniformlyConvex_real`, `NormedSpace.hasUniformKadecKlee_real`, `NormedSpace.not_hasUniformKadecKlee_lp_two_prod_real`, `NormedSpace.not_isNearlyUniformlyConvex_lp_two_prod_real`, `NormedSpace.not_isKNearlyUniformlyConvex_lp_two_prod_real`: positive and negative witnesses.
- `Real.add_rpow_lt_one_of_pos_of_add_eq_one`, `Real.abs_add_rpow_le_two_rpow_sub_one_mul_add`, `NormedSpace.exists_abs_norm_add_rpow_sub_norm_rpow_lt`, `NormedSpace.exists_abs_norm_add_rpow_sub_norm_rpow_lt_of_rpow_le`: power-sum convexity bounds and uniform continuity of `‖·‖ ^ p` on bounded sets.

**Literature-linked results**

- *theorem, exact match* — Huff's theorem equating nearly uniform convexity with reflexivity plus the uniform Kadec-Klee property, and k-NUC implications. (50 declarations; Huff 1980; Kutzarova 1991; Sullivan 1979)

**Sources**: [Goebel & Kirk 1990](https://doi.org/10.1017/cbo9780511526152), *Topics in Metric Fixed Point Theory*; [Diestel 1975](https://doi.org/10.1007/bfb0082079), *Geometry of Banach Spaces-Selected Topics*; [Megginson 1998](https://doi.org/10.1007/978-1-4612-0603-3), *An Introduction to Banach Space Theory*; [Huff 1980](https://doi.org/10.1216/rmj-1980-10-4-743), *Banach spaces which are nearly uniformly convex*; [Kutzarova 1991](https://doi.org/10.1016/0022-247x(91)90153-q), *k-β and k-nearly uniformly convex Banach spaces*; [Sullivan 1979](https://doi.org/10.4153/cjm-1979-063-9), *A Generalization of Uniformly Rotund Banach Spaces*


### Opial and Uniform Opial Properties

`PaperLib.Analysis.NormedSpace.Opial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/NormedSpace/Opial.lean) · 15 public theorems · 4 definitions · 589 lines

This module develops Opial's property (`NormedSpace.HasOpial`), its shifted weak-limit formulation (`NormedSpace.HasOpialShifted`), the uniform Opial property on the unit sphere (`NormedSpace.HasUniformOpial`), and the liminf uniform Opial property (`NormedSpace.HasUniformOpialLiminf`) over canonical `WeakSpace 𝕜 E` / `toWeakSpace 𝕜 E`.

**Main declarations**

- `NormedSpace.HasOpial`, `NormedSpace.hasOpial_iff`: Opial's strict `liminf` property for weakly null sequences in a seminormed space.
- `NormedSpace.HasOpialShifted`, `NormedSpace.hasOpialShifted_iff`, `NormedSpace.hasOpial_iff_hasOpialShifted`, `NormedSpace.HasOpial.toHasOpialShifted`: shifted weak-limit characterization and equivalence with `NormedSpace.HasOpial`.
- `NormedSpace.HasUniformOpial`, `NormedSpace.hasUniformOpial_iff`, `NormedSpace.HasUniformOpialLiminf`, `NormedSpace.hasUniformOpialLiminf_iff`: uniform Opial properties on the unit sphere and on sequences with `1 ≤ liminf (fun n ↦ ‖u n‖) atTop`.
- `NormedSpace.HasUniformOpialLiminf.toHasUniformOpial`, `NormedSpace.HasUniformOpial.toHasOpial`, `NormedSpace.HasUniformOpial.toHasOpialShifted`: implication hierarchy `HasUniformOpialLiminf → HasUniformOpial → HasOpial ↔ HasOpialShifted`.
- `Submodule.hasOpial`, `Submodule.hasUniformOpial`, `Submodule.hasUniformOpialLiminf`, `LinearIsometryEquiv.hasOpial_iff`, `LinearIsometryEquiv.hasUniformOpial_iff`, `LinearIsometryEquiv.hasUniformOpialLiminf_iff`: submodule inheritance and linear isometric invariance.
- `InnerProductSpace.toHasUniformOpialLiminf`: every inner product space over `ℝ` or `ℂ` has the liminf uniform Opial property with explicit modulus `√(1 + c ^ 2) - 1`.
- `NormedSpace.hasUniformOpialLiminf_of_properSpace`, `NormedSpace.hasOpial_real`, `NormedSpace.hasUniformOpial_real`, `NormedSpace.hasUniformOpialLiminf_real`: finite-dimensional (`ProperSpace`) vacuity criterion and positive non-vacuity witnesses on `ℝ`.
- `NormedSpace.not_hasOpial_lp_two_prod_real`, `NormedSpace.not_hasUniformOpial_lp_two_prod_real`: negative separation witnesses on the supremum-norm product `ℓ²(ℕ; ℝ) × ℝ`.

**Literature-linked results**

- *theorem, exact match* — Equivalences and implications among Opial and uniform Opial properties, verification in Hilbert spaces, and weak convergence consequences. (15 declarations; Opial 1967; Prus 1992; Gossez & Lami Dozo 1972; Bruck, Kuczumow & Reich 1993)

**Sources**: [Goebel & Kirk 1990](https://doi.org/10.1017/cbo9780511526152), *Topics in Metric Fixed Point Theory*; [Chidume 2008](https://doi.org/10.1007/978-1-84882-190-3), *Geometric Properties of Banach Spaces and Nonlinear Iterations*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Opial 1967](https://doi.org/10.1090/s0002-9904-1967-11761-0), *Weak convergence of the sequence of successive approximations for nonexpansive mappings*; [Prus 1992](https://doi.org/10.1016/0362-546x(92)90165-b), *Banach spaces with the uniform opial property*; [Gossez & Lami Dozo 1972](https://doi.org/10.2140/pjm.1972.40.565), *Some geometric properties related to the fixed point theory for nonexpansive mappings*; [Bruck, Kuczumow & Reich 1993](https://doi.org/10.4064/cm-65-2-169-179), *Convergence of iterates of asymptotically nonexpansive mappings in Banach spaces with the uniform Opial property*


### Anchor-Norm Opial Asymptotics and Inner-Product Quadratic Form Discriminants

`PaperLib.Analysis.NormedSpace.OpialConvergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/NormedSpace/OpialConvergence.lean) · 24 public theorems · 0 definitions · 591 lines

Iterative schemes incorporating extrapolation, momentum, optimistic corrections, or non-summable transient oscillations—as well as continuous-time dissipative trajectories `x : ℝ → H`—need not be monotonically Fejér contracting (`Metric.IsFejerMonotone`) toward the equilibrium set `S`, yet still admit finite asymptotic anchor distances `lim ‖x_n - z‖` or `lim_{t → +∞} ‖x(t) - z‖` for every `z ∈ S` via Lyapunov energy identities. Simultaneously, verifying nonnegativity or nonpositivity of coupled energy-dissipation cross terms reduces to completing the square on binary quadratic forms `a * ‖x‖ ^ 2 + 2 * b * ⟪x, y⟫_ℝ + c * ‖y‖ ^ 2` on real pre-inner-product spaces.

**Main declarations**

- All declarations live in `namespace NormedSpace`:
- `NormedSpace.eq_of_tendsto_norm_sub_of_tendsto_subseq_toWeakSpace`: uniqueness of weak subsequential cluster points in `S` under anchor-norm convergence.
- `NormedSpace.existsUnique_mem_and_tendsto_toWeakSpace_of_tendsto_norm_sub`, `NormedSpace.existsUnique_mem_and_tendsto_toWeakSpace_of_tendsto_norm_sub_sq`: discrete anchor-norm Opial weak convergence theorem (and squared-norm wrapper) in complete real inner product spaces.
- `NormedSpace.existsUnique_mem_and_tendsto_of_tendsto_norm_sub_of_finiteDimensional`, `NormedSpace.existsUnique_mem_and_tendsto_of_tendsto_norm_sub_sq_of_finiteDimensional`: finite-dimensional strong-convergence corollaries of the discrete anchor-norm Opial theorem.
- `NormedSpace.existsUnique_mem_and_tendsto_atTop_toWeakSpace_of_tendsto_norm_sub`, `NormedSpace.existsUnique_mem_and_tendsto_atTop_toWeakSpace_of_tendsto_norm_sub_sq`: continuous-time Opial weak convergence theorem along `atTop` on `ℝ` (and squared-norm wrapper) in complete real inner product spaces.
- `NormedSpace.existsUnique_mem_and_tendsto_atTop_of_tendsto_norm_sub_of_finiteDimensional`, `NormedSpace.existsUnique_mem_and_tendsto_atTop_of_tendsto_norm_sub_sq_of_finiteDimensional`: finite-dimensional strong-convergence corollaries along `atTop` on `ℝ`.
- `NormedSpace.mul_quadratic_inner_eq_norm_smul_add_smul_sq_add`: exact completing-the-square identity on real seminormed inner product spaces.
- `NormedSpace.sub_div_mul_norm_sq_le_quadratic_inner`, `NormedSpace.quadratic_inner_nonneg_of_sq_le_mul`, `NormedSpace.quadratic_inner_nonneg_of_sub_nonpos`: quantitative Schur lower bound and positive-semidefinite discriminant criteria for `0 < a`.
- `NormedSpace.quadratic_inner_le_sub_div_mul_norm_sq`, `NormedSpace.quadratic_inner_nonpos_of_sq_le_mul`, `NormedSpace.quadratic_inner_nonpos_of_sub_nonpos`: quantitative Schur upper bound and negative-semidefinite discriminant criteria for `a < 0`.
- `NormedSpace.exists_quadratic_inner_lt_zero_of_mul_lt_sq`, `NormedSpace.exists_quadratic_inner_gt_zero_of_mul_lt_sq`, `NormedSpace.forall_quadratic_inner_nonneg_iff_of_nontrivialTopology`, `NormedSpace.forall_quadratic_inner_nonpos_iff_of_nontrivialTopology`, `NormedSpace.forall_quadratic_inner_nonneg_iff`, `NormedSpace.forall_quadratic_inner_nonpos_iff`: sharpness witnesses for `a * c < b ^ 2` and exact discriminant equivalences under `[NontrivialTopology E]` and `[Nontrivial E]`.
- `NormedSpace.not_isFejerMonotone_singleton_zero_parity_inv_smul`, `NormedSpace.exists_not_isFejerMonotone_and_tendsto_norm_sub_and_tendsto`: nontrivial non-Fejér-monotone sequence on any `[Nontrivial H]` Hilbert space satisfying anchor-norm convergence and converging weakly and strongly to `0`.

**Literature-linked results**

- *theorem, exact match* — Anchor-norm Opial weak convergence asymptotics for non-monotone discrete and continuous trajectories and inner-product quadratic discriminants. (24 declarations; Opial 1967; Combettes 2001; Alvarez & Attouch 2001)

**Sources**: [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Goebel & Kirk 1990](https://doi.org/10.1017/cbo9780511526152), *Topics in Metric Fixed Point Theory*; [Chidume 2008](https://doi.org/10.1007/978-1-84882-190-3), *Geometric Properties of Banach Spaces and Nonlinear Iterations*; [Opial 1967](https://doi.org/10.1090/s0002-9904-1967-11761-0), *Weak convergence of the sequence of successive approximations for nonexpansive mappings*; [Combettes 2001](https://doi.org/10.1016/s1570-579x(01)80010-0), *Quasi-Fejérian Analysis of Some Optimization Algorithms*; [Alvarez & Attouch 2001](https://doi.org/10.1023/a:1011253113155), *An Inertial Proximal Method for Maximal Monotone Operators via Discretization of a Nonlinear Oscillator with Damping*


### Birkhoff--James, Roberts, and Isosceles Orthogonality

`PaperLib.Analysis.NormedSpace.Orthogonality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/NormedSpace/Orthogonality.lean) · 39 public theorems · 3 definitions · 669 lines

This module develops synthetic orthogonality relations in general seminormed and normed vector spaces where no inner product need be present, together with their duality-set, hyperplane, and inner-product characterizations.

**Main declarations**

- `NormedSpace.IsBirkhoffOrthogonal`, `NormedSpace.IsRobertsOrthogonal`, `NormedSpace.IsIsoscelesOrthogonal`: Birkhoff--James, Roberts, and isosceles orthogonality.
- `LinearIsometry.isBirkhoffOrthogonal_iff`, `LinearIsometryEquiv.isBirkhoffOrthogonal_iff`, `NormedSpace.IsRobertsOrthogonal.isBirkhoffOrthogonal`, `NormedSpace.IsRobertsOrthogonal.isIsoscelesOrthogonal`: invariance and implication hierarchy.
- `NormedSpace.isBirkhoffOrthogonal_iff_exists_dualitySet`: James's duality-set characterization via `TauCeti.dualitySet`.
- `NormedSpace.exists_isBirkhoffOrthogonal_add_smul`, `NormedSpace.exists_add_smul_isBirkhoffOrthogonal`: existence of right and left Birkhoff--James directional projections.
- `NormedSpace.norm_apply_eq_norm_mul_norm_iff_forall_ker_isBirkhoffOrthogonal`: hyperplane norm-attainment criterion for continuous linear functionals.
- `NormedSpace.isBirkhoffOrthogonal_iff_inner_eq_zero`, `NormedSpace.isRobertsOrthogonal_iff_inner_eq_zero`, `NormedSpace.isIsoscelesOrthogonal_iff_inner_eq_zero`: inner-product characterizations.
- `NormedSpace.exists_isBirkhoffOrthogonal_and_not_symm`, `NormedSpace.exists_isRobertsOrthogonal_and_not_isIsoscelesOrthogonal`: explicit asymmetry and nontrivial positive/negative witnesses on `Fin 2 → ℝ`.

**Literature-linked results**

- *theorem, exact match* — Duality-set, supporting-hyperplane, homogeneity, and inner-product characterizations of synthetic orthogonality relations. (39 declarations; Birkhoff 1935; James 1945; James 1947; Alonso, Martini & Wu 2011)

**Sources**: [Amir 1986](https://doi.org/10.1007/978-3-0348-5487-0), *Characterizations of Inner Product Spaces*; [Alsina, Sikorska & Tomás 2009](https://doi.org/10.1142/9789814287272), *Norm Derivatives and Characterizations of Inner Product Spaces*; [Day 1973](https://doi.org/10.1007/978-3-662-09000-8), *Normed Linear Spaces*; [Birkhoff 1935](https://doi.org/10.1215/s0012-7094-35-00115-6), *Orthogonality in linear metric spaces*; [James 1945](https://doi.org/10.1215/s0012-7094-45-01223-3), *Orthogonality in normed linear spaces*; [James 1947](https://doi.org/10.1090/s0002-9947-1947-0021241-4), *Orthogonality and Linear Functionals in Normed Linear Spaces*; [Alonso, Martini & Wu 2011](https://doi.org/10.1007/s00010-011-0092-z), *On Birkhoff orthogonality and isosceles orthogonality in normed linear spaces*


### Non-Archimedean and $p$-adic Hilbert Spaces

`PaperLib.Analysis.NormedSpace.PadicHilbert` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/NormedSpace/PadicHilbert.lean) · 83 public theorems · 9 definitions · 829 lines

This module develops the theory of non-Archimedean (or $p$-adic) inner products and $p$-adic Hilbert spaces in the sense of Kalisch (1947), Diagana (2007), and Diagana and Ramaroson (2016), together with their bilinear calculus, Riesz representation embedding into the strong dual, unit-diagonal chordal bounds, canonical finite- and infinite-dimensional Kalisch models on $\mathbb{K}^\iota$ and $C_0(I, \mathbb{K})$, Archimedean sharpness on $(\mathbb{R}^2, \|\cdot\|_\infty)$, and concrete dyadic and isotropic $p$-adic witnesses.

**Main declarations**

- `NormedSpace.IsPadicInnerProduct`: four-axiom Kalisch--Diagana predicate for a non-Archimedean inner product `B : X → X → K` on an ultrametric seminormed space `X` over `K`.
- `NormedSpace.IsPadicInnerProduct.toBilinForm`, `NormedSpace.IsPadicInnerProduct.toContinuousLinearMap`, `NormedSpace.IsPadicInnerProduct.rieszCLM`: bundled symmetric nondegenerate `LinearMap.BilinForm` and contractive Riesz representation maps into `StrongDual K X`.
- `NormedSpace.IsPadicInnerProduct.sub_self_eq_two_sub_two_mul`, `NormedSpace.IsPadicInnerProduct.norm_two_sub_two_mul_le_norm_sub_sq`, `NormedSpace.IsPadicInnerProduct.sqrt_le_norm_sub_of_le_norm_two_sub_two_mul`, `NormedSpace.IsPadicInnerProduct.norm_two_sub_two_mul_le_norm_two`, `NormedSpace.IsPadicInnerProduct.norm_two_sub_two_mul_le_one`: characteristic-free unit-diagonal difference identity and ultrametric chordal bounds.
- `NormedSpace.IsPadicHilbertSpace`, `NormedSpace.PadicInnerProductSpace`: existential predicate for $p$-adic Hilbert spaces and bundled typeclass for non-Archimedean inner product spaces.
- `NormedSpace.piPadicInner`, `NormedSpace.isPadicInnerProduct_piPadicInner`, `NormedSpace.instPadicInnerProductSpacePi`, `NormedSpace.isPadicHilbertSpace_pi`, `NormedSpace.norm_pi_fin_eq_sup'`, `NormedSpace.isPadicInnerProduct_padicPi`, `NormedSpace.isPadicHilbertSpace_padicPi`: finite-dimensional Kalisch models on `ι → K`, `Fin d → K`, and `Fin d → ℚ_[p]`.
- `NormedSpace.summable_mul_zeroAtInfty`, `NormedSpace.c0PadicInner`, `NormedSpace.isPadicInnerProduct_c0PadicInner`, `NormedSpace.instPadicInnerProductSpaceC0`, `NormedSpace.isPadicHilbertSpace_c0`, `NormedSpace.isPadicHilbertSpace_c0_nat_padic`: infinite-dimensional Kalisch models on `C₀(I, K)` and `C₀(ℕ, ℚ_[p])`.
- `NormedSpace.norm_mul_norm_lt_norm_sum_mul_fin_two_real`, `NormedSpace.not_forall_norm_sum_mul_le_fin_two_real`, `NormedSpace.IsPadicInnerProduct.norm_two_sub_two_mul_le_inv_two_padic_two`, `NormedSpace.exists_unit_isotropic_padicPi_five_two`: Archimedean sharpness counterexample on `Fin 2 → ℝ`, dyadic $2$-adic unit-ball bound, and unit-norm isotropic witness in `Fin 2 → ℚ_[5]`.

**Literature-linked results**

- *theorem, exact match* — Bilinear calculus, ultrametric Cauchy-Schwarz inequalities, Riesz representation embedding, and orthogonality properties of p-adic Hilbert spaces. (83 declarations; Kalisch 1947)

**Sources**: [Perez-Garcia & Schikhof 2010](https://doi.org/10.1017/cbo9780511729959), *Locally Convex Spaces over Non-Archimedean Valued Fields*; [Kalisch 1947](https://doi.org/10.2307/1969224), *On p-Adic Hilbert Spaces*


### Parallel and Triangle Equality Attaining Pairs in Normed Spaces

`PaperLib.Analysis.NormedSpace.ParallelPairs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/NormedSpace/ParallelPairs.lean) · 53 public theorems · 4 definitions · 924 lines

This module develops triangle equality attaining (TEA) pairs, parallel pairs, and linear maps preserving them in normed spaces over `𝕜 ∈ {ℝ, ℂ}`, together with the smooth-vector dimension lemma (`NormedSpace.rank_le_one_of_forall_isParallelPair_of_smooth`) and characterizations on `WithLp 1`, `lp`, `PiLp`, and discrete `C₀` spaces.

**Main declarations**

- `NormedSpace.IsTEAPair`, `NormedSpace.IsParallelPair`: triangle-equality attaining and parallel pairs of vectors.
- `NormedSpace.PreservesTEAPairs`, `NormedSpace.PreservesParallelPairs`: maps preserving TEA and parallel pairs.
- `NormedSpace.isTEAPair_iff_exists_norm_le_one_apply_eq`: Hahn--Banach norming-functional characterization of TEA pairs.
- `NormedSpace.isParallelPair_iff_not_linearIndependent`: equivalence of parallelism and linear dependence in strictly convex spaces.
- `NormedSpace.rank_le_one_of_forall_isParallelPair_of_smooth`, `NormedSpace.rank_le_one_of_forall_isParallelPair`: rank-at-most-one criteria when all pairs are parallel.

**Literature-linked results**

- *theorem, exact match* — Characterizations of TEA and norm-parallel pairs, smooth-vector rank-one dimension lemma, and structure of linear preservers. (53 declarations; Barraa & Boumazgour 2001; Seddik 2006; Maligranda 2008)

**Sources**: [Alsina, Sikorska & Tomás 2009](https://doi.org/10.1142/9789814287272), *Norm Derivatives and Characterizations of Inner Product Spaces*; [Amir 1986](https://doi.org/10.1007/978-3-0348-5487-0), *Characterizations of Inner Product Spaces*; [Barraa & Boumazgour 2001](https://doi.org/10.1090/s0002-9939-01-06053-1), *Inner derivations and norm equality*; [Seddik 2006](https://doi.org/10.1016/j.laa.2006.10.003), *Rank one operators and norm of elementary operators*; [Maligranda 2008](https://doi.org/10.15352/bjma/1240336290), *Some remarks on the triangle inequality for norms*


### Perfectly Homogeneous Schauder Bases and Zippin's Classification Theorem

`PaperLib.Analysis.NormedSpace.PerfectlyHomogeneousBasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/NormedSpace/PerfectlyHomogeneousBasis.lean) · 18 public theorems · 4 definitions · 959 lines

This module formalizes perfectly homogeneous Schauder bases in Banach spaces and proves Zippin's classification theorem under standard Lean axioms: every perfectly homogeneous Schauder basis of a Banach space over `ℝ` or `ℂ` is quasi-equivalent to the canonical unit coordinate basis of `C₀(ℕ, 𝕜)` or `ℓ^p(ℕ, 𝕜)` (`1 ≤ p < ∞`), and both canonical bases are perfectly homogeneous.

**Main declarations**

- `SchauderBasis.IsPerfectlyHomogeneous`, `SchauderBasis.isPerfectlyHomogeneous_def`, `SchauderBasis.isPerfectlyHomogeneous_iff`: Zippin's definition.
- `SchauderBasis.IsPerfectlyHomogeneous.exists_uniform_norm_sum_bounds`: uniform finite-sum norm bounds across all normalized block sequences via gliding-hump diagonalization.
- `SchauderBasis.fundamentalFunction`, `SchauderBasis.IsPerfectlyHomogeneous.exists_fundamentalFunction_mul_bounds`, `SchauderBasis.IsPerfectlyHomogeneous.exists_rpow_bounds_fundamentalFunction`: Fekete growth.
- `SchauderBasis.exists_isQuasiEquivalentSeq_lp_or_zeroAtInfty_of_isPerfectlyHomogeneous`, `lp.isPerfectlyHomogeneous_unconditionalBasis`, `ZeroAtInftyContinuousMap.isPerfectlyHomogeneous_unconditionalBasis`: classification & witnesses.

**Literature-linked results**

- *theorem, exact match* — Zippin's theorem classifying every perfectly homogeneous Schauder basis as quasi-equivalent to the canonical basis of c₀ or ℓᵖ (1 ≤ p &lt; ∞). (18 declarations; Zippin 1966; Bessaga & Pełczyński 1958)

**Sources**: [Lindenstrauss & Tzafriri 1977](https://doi.org/10.1007/978-3-642-66557-8), *Classical Banach Spaces I*; [Albiac & Kalton 2016](https://doi.org/10.1007/978-3-319-31557-7), *Topics in Banach Space Theory*; [Singer 1970](https://doi.org/10.1007/978-3-642-51633-7), *Bases in Banach Spaces I*; [Zippin 1966](https://doi.org/10.1007/bf02771642), *On perfectly homogeneous bases in Banach spaces*; [Bessaga & Pełczyński 1958](https://doi.org/10.4064/sm-17-2-151-164), *On bases and unconditional convergence of series in Banach spaces*


### Duality, Extreme Points, Reflexivity, and Smoothness of Finite $\ell^p$-Products

`PaperLib.Analysis.NormedSpace.PiLpDual` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/NormedSpace/PiLpDual.lean) · 32 public theorems · 6 definitions · 1,340 lines

This module develops the strong dual, Hölder equality, unit-ball extreme-point, reflexivity, and norm-smoothness theory for finite $\ell^p$-products `PiLp p Y` over `𝕜 ∈ {ℝ, ℂ}`.

**Main declarations**

- `PiLp.dualPairing`, `PiLp.norm_dualPairing_le`: canonical bilinear pairing and Hölder bound across all exponent regimes.
- `PiLp.dualLinearIsometryEquiv`, `PiLp.dualContinuousLinearEquiv`: canonical isometric and continuous linear identifications of `StrongDual 𝕜 (PiLp p Y)` with `PiLp q (fun i ↦ StrongDual 𝕜 (Y i))`.
- `PiLp.apply_eq_norm_mul_norm_of_dualPairing_eq`, `PiLp.norm_apply_rpow_eq_of_dualPairing_eq`, `PiLp.norm_apply_eq_of_dualPairing_eq`, `PiLp.norm_apply_eq_of_dualPairing_eq_one`: Hölder equality alignment conditions.
- `PiLp.extremePoints_closedBall_infty`, `PiLp.mem_extremePoints_closedBall_infty_iff`, `PiLp.mem_extremePoints_closedBall_iff_of_one_lt`, `PiLp.mem_extremePoints_closedBall_iff_of_one_lt_or_subsingleton`: extreme points of closed unit balls in `PiLp q Z`.
- `PiLp.surjective_inclusionInDoubleDual`, `PiLp.surjective_inclusionInDoubleDual_iff`, `PiLp.isSmoothNorm_of_one_lt`: reflexivity transfer and smoothness of finite `ℓ^p` norms for `1 < p < ∞`.
- `PiLp.dualLinearIsometryEquiv_fin_two_witness`, `PiLp.extremePoints_closedBall_fin_two_witness`, `PiLp.not_isSmoothNorm_piLp_one_fin_two`, `PiLp.not_isSmoothNorm_piLp_infty_fin_two`: concrete two-dimensional witnesses and endpoint sharpness results.

**Literature-linked results**

- *theorem, exact match* — Strong dual isometry, Hölder equality conditions, unit-ball extreme-point classification, reflexivity, and smoothness of finite ℓᵖ-products. (32 declarations; Day 1944; Clarkson 1936; Cudia 1964)

**Sources**: [Megginson 1998](https://doi.org/10.1007/978-1-4612-0603-3), *An Introduction to Banach Space Theory*; [Conway 1985](https://doi.org/10.1007/978-1-4757-3828-5), *A Course in Functional Analysis*; [Day 1973](https://doi.org/10.1007/978-3-662-09000-8), *Normed Linear Spaces*; [Day 1944](https://doi.org/10.2307/1969275), *Uniform Convexity in Factor and Conjugate Spaces*; [Clarkson 1936](https://doi.org/10.1090/s0002-9947-1936-1501880-4), *Uniformly Convex Spaces*; [Cudia 1964](https://doi.org/10.1090/s0002-9947-1964-0163143-9), *The geometry of Banach spaces. Smoothness*


### Pointed Lipschitz Spaces and Lipschitz-Free Banach Spaces

`PaperLib.Analysis.NormedSpace.PointedLipschitz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/NormedSpace/PointedLipschitz.lean) · 54 public theorems · 19 definitions · 1,360 lines

Given a pointed metric space `(X, 0)` and a seminormed or normed space `E`, the space `NormedSpace.PointedLipschitz X E` (`\mathrm{Lip}_0(X, E)`) consists of all Lipschitz maps `f : X → E` satisfying `f 0 = 0`, equipped with the optimal global Lipschitz constant as norm: `‖f‖ = sInf {C : ℝ | 0 ≤ C ∧ ∀ x y : X, dist (f x) (f y) ≤ C * dist x y}`. When `E` is a Banach space over a normed field `𝕜`, `PointedLipschitz X E` is itself a Banach space over `𝕜`.

**Main declarations**

- `NormedSpace.PointedLipschitz`: pointed Lipschitz maps `f : X → E` with `f 0 = 0`, endowed with `SeminormedAddCommGroup`, `NormedAddCommGroup`, `NormedSpace`, and `CompleteSpace` instances.
- `NormedSpace.PointedLipschitz.mkOfLipschitzWith`, `NormedSpace.PointedLipschitz.mkOfBound`: constructors from `LipschitzWith K f` or an explicit non-negative metric Lipschitz bound.
- `NormedSpace.PointedLipschitz.norm_le_iff`, `NormedSpace.PointedLipschitz.norm_eq_sInf_pos`, `NormedSpace.PointedLipschitz.norm_eq_iSup_div`: characterizations of the Lipschitz norm via upper bounds, strictly positive constants, and difference-quotient suprema.
- `NormedSpace.PointedLipschitz.id`, `NormedSpace.PointedLipschitz.comp`, `NormedSpace.PointedLipschitz.smulRight`, `NormedSpace.PointedLipschitz.postcompCLM`, `ContinuousLinearMap.toPointedLipschitz`: structural operations on pointed Lipschitz maps.
- `NormedSpace.LipschitzMolecule`, `NormedSpace.LipschitzFree`: the molecular normed space and its completion, the Lipschitz-free Banach space `\mathcal{F}_𝕜(X)` over `[RCLike 𝕜]`.
- `NormedSpace.LipschitzFree.delta`, `NormedSpace.LipschitzFree.dist_delta`: canonical pointed isometric embedding `X → LipschitzFree 𝕜 X`.
- `NormedSpace.PointedLipschitz.lift`, `NormedSpace.LipschitzFree.ext_delta`, `NormedSpace.PointedLipschitz.liftLinearIsometryEquiv`: universal linearization and the isometric isomorphism `\mathrm{Lip}_0(X, E) ≃ₗᵢ[𝕜] (\mathcal{F}_𝕜(X) →L[𝕜] E)`.

**Literature-linked results**

- *theorem, exact match* — Isometric embedding of X into its Lipschitz-free space and the universal isometric lifting equivalence Lip₀(X, E) ≃ₗᵢ (ℱ(X) →L E). (54 declarations; Arens & Eells 1956; Hanin 1992)

**Sources**: [Weaver 1999](https://doi.org/10.1142/4100), *Lipschitz Algebras*; [Benyamini & Lindenstrauss 1999](https://doi.org/10.1090/coll/048), *Geometric Nonlinear Functional Analysis*; [Arens & Eells 1956](https://doi.org/10.2140/pjm.1956.6.397), *On embedding uniform and topological spaces*; [Hanin 1992](https://doi.org/10.1090/s0002-9939-1992-1097344-5), *Kantorovich-Rubinstein norm and its application in the theory of Lipschitz spaces*


### Linear Polarization Constants and Real Polarization Problems

`PaperLib.Analysis.NormedSpace.Polarization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/NormedSpace/Polarization.lean) · 42 public theorems · 6 definitions · 1,064 lines

Flags: states conjecture(s)

Linear polarization constants $c_n(X)$ and asymptotic constants $c(X)$ of normed spaces in `ℝ≥0∞`, Ball's universal real Banach bound $c_n(X) \le n^n$ (sharp on $\ell_1^n$), Banach–Mazur transfer and Euclidean bounds $c_n(\ell_2^n) \le c_n(X) \le n^{n/2} c_n(\ell_2^n)$ (together with infinite-dimensional divergence $c(X) = \top$), the real Hilbert polarization conjecture and its inverse-square strengthening, Zhao's $\sin(\pi/(2n))^n$ bound, and concrete witnesses, proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.NormedSpace.polarizationConst`: the `n`-th linear polarization constant `c_n(X)` in `ℝ≥0∞`.
- `PaperLib.NormedSpace.asymptoticPolarizationConst`: the asymptotic linear polarization constant `c(X) = limsup_{n → ∞} c_n(X)^{1/n}` in `ℝ≥0∞`.
- `PaperLib.InnerProductSpace.RealPolarizationConjectureAt`, `PaperLib.InnerProductSpace.RealPolarizationConjecture`: the `n`-th and global real Hilbert polarization conjectures.
- `PaperLib.InnerProductSpace.InverseSquarePolarizationConjectureAt`, `PaperLib.InnerProductSpace.InverseSquarePolarizationConjecture`: the `n`-th and global inverse-square real polarization conjectures.

**Main results**

- `PaperLib.NormedSpace.polarizationConst_zero`, `PaperLib.NormedSpace.polarizationConst_eq_zero_of_subsingleton`, `PaperLib.NormedSpace.asymptoticPolarizationConst_eq_zero_of_subsingleton`, `PaperLib.NormedSpace.one_le_polarizationConst`, `PaperLib.NormedSpace.one_le_asymptoticPolarizationConst`, `PaperLib.NormedSpace.inv_polarizationConst_eq_iInf_iSup`, `PaperLib.LinearIsometryEquiv.polarizationConst_congr`: foundational bounds, unit-sphere characterization, and isometric invariance.
- `PaperLib.NormedSpace.polarizationConst_real_le_pow`, `PaperLib.NormedSpace.polarizationConst_real_ne_top`, `PaperLib.NormedSpace.polarizationConst_piLp_one`: Ball's universal real Banach bound `c_n(X) ≤ n ^ n` and sharpness on $\ell_1^n$.
- `PaperLib.NormedSpace.polarizationConst_le_iSup_finiteDimensional`, `PaperLib.InnerProductSpace.polarizationConst_submodule_le`, `PaperLib.InnerProductSpace.polarizationConst_eq_iSup_finiteDimensional`, `PaperLib.NormedSpace.polarizationConst_le_of_continuousLinearEquiv`, `PaperLib.NormedSpace.polarizationConst_le_banachMazurDist_mul`, `PaperLib.NormedSpace.polarizationConst_euclidean_le_of_not_finiteDimensional`, `PaperLib.NormedSpace.polarizationConst_le_rpow_mul_euclidean`: subspace reduction, Banach–Mazur transfer, Dvoretzky's lower bound, and John's ellipsoid upper comparison.
- `PaperLib.InnerProductSpace.exists_unit_sin_pi_div_two_mul_pow_le_prod_abs_inner`, `PaperLib.InnerProductSpace.realPolarizationConjectureAt_one`, `PaperLib.InnerProductSpace.realPolarizationConjectureAt_two`, `PaperLib.InnerProductSpace.inverseSquarePolarizationConjectureAt_one`, `PaperLib.InnerProductSpace.inverseSquarePolarizationConjectureAt_two`, `PaperLib.InnerProductSpace.inverseSquare_implies_realPolarization`, `PaperLib.InnerProductSpace.rpow_le_polarizationConst_euclidean`, `PaperLib.InnerProductSpace.polarizationConst_euclidean_le_of_realPolarizationConjectureAt`, `PaperLib.NormedSpace.asymptoticPolarizationConst_eq_top_of_not_finiteDimensional`: Zhao's bound, `n = 1, 2` base cases, AM–GM implication, Euclidean comparisons, and infinite-dimensional divergence `c(X) = ⊤`.
- `PaperLib.InnerProductSpace.prod_abs_inner_basisFun_le`, `PaperLib.InnerProductSpace.exists_unit_prod_abs_inner_basisFun_eq`, `PaperLib.InnerProductSpace.not_realPolarizationConjectureAt_zero`, `PaperLib.NormedSpace.polarizationConst_piLp_one_fin_two`, `PaperLib.NormedSpace.polarizationConst_euclidean_fin_two`, `PaperLib.NormedSpace.polarizationConst_euclidean_fin_two_lt_piLp_one_fin_two`: sharpness, `n = 0` refutation, and $\ell_2^2$ vs. $\ell_1^2$ separation witnesses.

**Literature-linked results**

- *theorem, exact match* — Linear polarization characterizations, Ball's real Banach bound c_n(X) ≤ n^n with sharpness on ℓ₁ⁿ, Banach-Mazur transfer and Euclidean comparisons, divergence c(X) = ∞ on infinite-dimensional real spaces, unconditional low-dimensional polarization cases, and trigonometric zone lower bounds. (42 declarations; Benítez, Sarantopoulos & Tonge 1998; Arias-de-Reyna 1998; Ball 2001; Pappas & Révész 2004)
- *conjecture, exact match* — Dimension-n real Hilbert linear polarization conjecture asserting c_n(ℝⁿ) ≤ n^(n/2) for unit vectors u₁, …, uₙ ∈ ℝⁿ. (1 declaration; Benítez, Sarantopoulos & Tonge 1998; Arias-de-Reyna 1998; Pappas & Révész 2004)
- *conjecture, exact match* — Global real Hilbert linear polarization conjecture across all positive dimensions n ≥ 1. (1 declaration; Benítez, Sarantopoulos & Tonge 1998; Arias-de-Reyna 1998; Pappas & Révész 2004)
- *conjecture, exact match* — Dimension-n inverse-square real polarization conjecture asserting existence of a unit vector v with ∑ ⟨u_i, v⟩⁻² ≤ n². (1 declaration; Benítez, Sarantopoulos & Tonge 1998; Pappas & Révész 2004)
- *conjecture, exact match* — Global inverse-square real polarization conjecture across all positive dimensions n ≥ 1. (1 declaration; Benítez, Sarantopoulos & Tonge 1998; Pappas & Révész 2004)

**Sources**: [Dineen 1999](https://doi.org/10.1007/978-1-4471-0869-6), *Complex Analysis on Infinite Dimensional Spaces*; [Benyamini & Lindenstrauss 1999](https://doi.org/10.1090/coll/048), *Geometric Nonlinear Functional Analysis*; [Benítez, Sarantopoulos & Tonge 1998](https://doi.org/10.1017/s030500419800259x), *Lower Bounds for Norms of Products of Polynomials*; [Arias-de-Reyna 1998](https://doi.org/10.1016/s0024-3795(98)10125-8), *Gaussian variables, polynomials and permanents*; [Ball 2001](https://doi.org/10.1017/s002460930100813x), *The Complex Plank Problem*; [Pappas & Révész 2004](https://doi.org/10.1016/j.jmaa.2004.06.031), *Linear polarization constants of Hilbert spaces*


### Asymptotic Linear Polarization Constants, Cube Averaging, and Equality Rigidity

`PaperLib.Analysis.NormedSpace.PolarizationAsymptotics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/NormedSpace/PolarizationAsymptotics.lean) · 27 public theorems · 3 definitions · 1,412 lines

Unified real and complex (`[RCLike 𝕜]`) extensions of linear polarization theory, Fekete supermultiplicativity and convergence of `c_n(X)^{1/n}` to `c(X)`, finiteness of `c(X)` if and only if `X` is finite-dimensional via cube log-averaging and John's ellipsoid, and low-dimensional equality rigidity in the real Hilbert polarization problem.

**Main declarations**

- `NormedSpace.polarizationConst_rclike_le_pow`, `NormedSpace.polarizationConst_rclike_ne_top`: Ball's universal `n ^ n` bound over `[RCLike 𝕜]` via `RCLike.reCLM`.
- `NormedSpace.polarizationConst_le_iSup_finiteDimensional_rclike`, `InnerProductSpace.polarizationConst_submodule_le_rclike`, `InnerProductSpace.polarizationConst_eq_iSup_finiteDimensional_rclike`, `NormedSpace.polarizationConst_le_of_continuousLinearEquiv_rclike`, `NormedSpace.polarizationConst_le_banachMazurDist_mul_rclike`, `NormedSpace.polarizationConst_euclidean_le_of_not_finiteDimensional_rclike`, `NormedSpace.polarizationConst_le_rpow_mul_euclidean_rclike`, `InnerProductSpace.rpow_le_polarizationConst_euclidean_rclike`: unified `[RCLike 𝕜]` subspace, Banach–Mazur transfer, Dvoretzky lower, and John upper Euclidean comparisons.
- `NormedSpace.polarizationConst_euclidean_real_le_exp_mul_dim_pow`, `NormedSpace.polarizationConst_euclidean_le_exp_mul_dim_pow`, `NormedSpace.exists_pow_ge_polarizationConst_of_finiteDimensional`, `NormedSpace.isBoundedUnder_polarizationConst_rpow_of_finiteDimensional`: finite-dimensional exponential bounds via 1D cube log-averaging.
- `NormedSpace.polarizationConst_mul_le_add`, `NormedSpace.superadditive_log_polarizationConst`, `NormedSpace.tendsto_polarizationConst_rpow_of_isBoundedUnder`, `NormedSpace.tendsto_polarizationConst_rpow_of_finiteDimensional`, `NormedSpace.tendsto_polarizationConst_rpow_atTop_of_not_finiteDimensional_rclike`, `NormedSpace.finiteDimensional_iff_isBoundedUnder_polarizationConst_rpow`, `NormedSpace.finiteDimensional_iff_not_tendsto_polarizationConst_rpow_atTop`: Fekete supermultiplicativity, convergence of `c_n(X)^{1/n}` to `c(X)`, and finite-dimensional characterization.
- `InnerProductSpace.RealPolarizationEqualityRigidityAt`, `InnerProductSpace.realPolarizationEqualityRigidityAt_def`, `InnerProductSpace.realPolarizationEqualityRigidityAt_zero`, `InnerProductSpace.realPolarizationEqualityRigidityAt_one`, `InnerProductSpace.realPolarizationEqualityRigidityAt_two`, `InnerProductSpace.exists_not_orthonormal_prod_abs_inner_le_three_fourths`, `NormedSpace.asymptoticPolarizationConst_real`: equality rigidity for the real Hilbert polarization inequality, a non-orthonormal 2D witness, and the real asymptotic constant.

**Literature-linked results**

- *theorem, exact match* — Unified real/complex polarization extensions, Fekete supermultiplicativity convergence c_n(X)^(1/n) → c(X), finite-dimensionality characterization via cube log-averaging, and low-dimensional equality rigidity. (27 declarations; Benítez, Sarantopoulos & Tonge 1998; Arias-de-Reyna 1998; Ball 2001; Pappas & Révész 2004)

**Sources**: [Dineen 1999](https://doi.org/10.1007/978-1-4471-0869-6), *Complex Analysis on Infinite Dimensional Spaces*; [Benyamini & Lindenstrauss 1999](https://doi.org/10.1090/coll/048), *Geometric Nonlinear Functional Analysis*; [Benítez, Sarantopoulos & Tonge 1998](https://doi.org/10.1017/s030500419800259x), *Lower Bounds for Norms of Products of Polynomials*; [Pappas & Révész 2004](https://doi.org/10.1016/j.jmaa.2004.06.031), *Linear polarization constants of Hilbert spaces*; [Arias-de-Reyna 1998](https://doi.org/10.1016/s0024-3795(98)10125-8), *Gaussian variables, polynomials and permanents*; [Ball 2001](https://doi.org/10.1017/s002460930100813x), *The Complex Plank Problem*


### Polyhedral Normed Spaces

`PaperLib.Analysis.NormedSpace.Polyhedral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/NormedSpace/Polyhedral.lean) · 12 public theorems · 1 definitions · 418 lines

This module defines polyhedral real seminormed spaces via finiteness of the extreme points of the closed unit ball, establishes positive and negative witnesses (including failure for strictly convex spaces of dimension at least two and for `ℂ`), proves the extreme-point boundary segment decomposition for two-dimensional real normed spaces, and computes the extreme points of the unit square `(ℝ × ℝ, ‖·‖_∞)`.

**Main declarations**

- `NormedSpace.IsPolyhedral`: predicate asserting that the closed unit ball has finitely many extreme points.
- `NormedSpace.isPolyhedral_def`, `NormedSpace.isPolyhedral_iff`: definitional and unfolding characterizations of `NormedSpace.IsPolyhedral`.
- `NormedSpace.isPolyhedral_of_subsingleton`, `LinearIsometryEquiv.isPolyhedral_iff`: subsingleton and linear-isometry invariance properties.
- `NormedSpace.isPolyhedral_real`, `NormedSpace.not_isPolyhedral_of_strictConvexSpace`, `NormedSpace.not_isPolyhedral_complex`: positive and negative witnesses separating polyhedrality from higher-dimensional strict convexity.
- `NormedSpace.exists_extremePoints_combo_of_finrank_eq_two`, `NormedSpace.exists_extremePoints_segment_of_finrank_eq_two`: representation of any non-extreme unit vector in a two-dimensional real normed space as a strict convex combination of two distinct extreme points on a unit-sphere segment.
- `NormedSpace.finrank_prod_real`, `NormedSpace.extremePoints_closedBall_prod_real`, `NormedSpace.isPolyhedral_prod_real`: dimension, extreme points `{ (±1, ±1) }`, and polyhedrality of the supremum plane `ℝ × ℝ`.

**Literature-linked results**

- *theorem, exact match* — Positive and negative polyhedrality witnesses, failure for strictly convex spaces of dimension ≥ 2 and for ℂ, and boundary segment decompositions. (12 declarations; Klee 1959; Fonf 1981)

**Sources**: [Fabian, Habala, Hájek et al. 2001](https://doi.org/10.1007/978-1-4757-3480-5), *Functional Analysis and Infinite-Dimensional Geometry*; [Holmes 1975](https://doi.org/10.1007/978-1-4684-9369-6), *Geometric Functional Analysis and its Applications*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Klee 1959](https://doi.org/10.1007/bf02559569), *Some characterizations of convex polyhedra*; [Fonf 1981](https://doi.org/10.1007/bf01137813), *Polyhedral Banach spaces*


### Modulus $p$-Convexity, Lindenstrauss Power Duality, and $L^p$ Spaces

`PaperLib.Analysis.NormedSpace.PowerConvexity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/NormedSpace/PowerConvexity.lean) · 58 public theorems · 4 definitions · 1,478 lines

This module develops modulus $p$-convexity (`NormedSpace.IsPowerConvexWith` and `NormedSpace.IsPowerConvex`), Lindenstrauss's quantitative duality between modulus $p$-convexity and $q$-smoothness under Hölder conjugate exponents ($1 / p + 1 / q = 1$), equivalence with duality-set $p$-convexity (`NormedSpace.IsPConvex`) for $p \ge 2$ and in spaces of rank at least two, the dimensional lower bound $p \ge 2$, dual $q$-smooth Bregman constants, and concrete instantiations on Hilbert spaces, Lebesgue spaces `MeasureTheory.Lp`, and sequence spaces `lp` ($1 < p < \infty$), including explicit coordinate evaluation of `NormedSpace.dualityMapP` on `lp`.

**Main declarations**

- `NormedSpace.IsPowerConvexWith`, `NormedSpace.IsPowerConvex`, `NormedSpace.isPowerConvexWith_of_subsingleton`, `NormedSpace.IsPowerConvexWith.uniformConvexSpace`, `LinearIsometry.isPowerConvexWith`, `LinearIsometryEquiv.isPowerConvex_iff`, `Submodule.isPowerConvex`: quantitative modulus $p$-convexity, uniform convexity, and isometric permanence.
- `NormedSpace.IsPowerConvexWith.isQSmoothWith_strongDual`, `NormedSpace.IsPowerConvex.isQSmooth_strongDual`, `NormedSpace.IsQSmoothWith.isPowerConvexWith_strongDual`, `NormedSpace.IsQSmooth.isPowerConvex_strongDual`, `NormedSpace.isPowerConvex_iff_isQSmooth_strongDual`, `NormedSpace.isQSmooth_iff_isPowerConvex_strongDual`: Lindenstrauss quantitative power duality and bidual equivalences.
- `NormedSpace.IsPConvexWith.isPowerConvexWith`, `NormedSpace.IsPConvex.isPowerConvex`, `NormedSpace.IsPowerConvex.isPConvex_of_two_le`, `NormedSpace.isPowerConvex_iff_isPConvex_of_two_le`, `NormedSpace.IsPowerConvex.two_le_of_rank_ge_two`, `NormedSpace.isPowerConvex_iff_isPConvex_of_rank_ge_two`, `NormedSpace.IsPConvex.isSmoothNorm_strongDual`, `NormedSpace.IsPConvex.exists_dual_bregman_constants`: equivalence with `IsPConvex`, rank `≥ 2` lower bound `2 ≤ p`, and dual Bregman upper-bound constants.
- `InnerProductSpace.isPowerConvexWith_two`, `InnerProductSpace.isPowerConvex_two`, `NormedSpace.isPowerConvexWith_real_three_halves`, `NormedSpace.isPowerConvex_real_three_halves`, `NormedSpace.not_isPConvex_real_three_halves`: Hilbert-space $2$-convexity and rank-one sharpness witness at `p = 3 / 2`.
- `MeasureTheory.Lp.isPowerConvex_of_two_le`, `MeasureTheory.Lp.isQSmooth_two_of_two_le`, `MeasureTheory.Lp.isQSmooth_of_le_two`, `MeasureTheory.Lp.isPowerConvex_two_of_le_two`, `MeasureTheory.Lp.isPowerConvex`, `MeasureTheory.Lp.isPConvex`, `MeasureTheory.Lp.isQSmooth`, `MeasureTheory.Lp.isSmoothNorm`: power convexity, $p$-convexity, $q$-smoothness, and norm smoothness of `MeasureTheory.Lp` for `1 < p < ∞`.
- `lp.isPowerConvex`, `lp.isPConvex`, `lp.isQSmooth`, `lp.isSmoothNorm`, `lp.dualityMapP_apply`: sequence-space specializations and explicit coordinate formula for `NormedSpace.dualityMapP`.

**Literature-linked results**

- *theorem, exact match* — Lindenstrauss quantitative duality between modulus p-convexity and q-smoothness under Hölder conjugate exponents and verification on Lᵖ spaces. (58 declarations; Lindenstrauss 1963; Figiel 1976; Pisier 1975; Hanner 1956)

**Sources**: [Lindenstrauss & Tzafriri 1979](https://doi.org/10.1007/978-3-662-35347-9), *Classical Banach Spaces II*; [Cioranescu 1990](https://doi.org/10.1007/978-94-009-2121-4), *Geometry of Banach Spaces, Duality Mappings and Nonlinear Problems*; [Pisier 2016](https://doi.org/10.1017/cbo9781316480588), *Martingales in Banach Spaces*; [Lindenstrauss 1963](https://doi.org/10.1307/mmj/1028998906), *On the modulus of smoothness and divergent series in Banach spaces.*; [Figiel 1976](https://doi.org/10.4064/sm-56-2-121-155), *On the moduli of convexity and smoothness*; [Pisier 1975](https://doi.org/10.1007/bf02760337), *Martingales with values in uniformly convex spaces*; [Hanner 1956](https://doi.org/10.1007/bf02589410), *On the uniform convexity of Lp and lp*


### $q$-Smooth Normed Spaces, Xu's Bregman Inequality, and Duality Map Regularity

`PaperLib.Analysis.NormedSpace.PowerSmoothness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/NormedSpace/PowerSmoothness.lean) · 41 public theorems · 4 definitions · 1,013 lines

This module develops $q$-smooth real seminormed and normed spaces (`NormedSpace.IsQSmoothWith` and `NormedSpace.IsQSmooth`), Xu's power-type norm and Bregman upper bounds (`1 < q ≤ 2`), the dimensional upper bound `q ≤ 2` whenever `2 ≤ Module.rank ℝ E`, weak*-closedness of $p$-duality sets, bidual inversion of `NormedSpace.dualityMapP` under Hölder conjugate exponents, uniform continuity of `NormedSpace.dualityMapP` on bounded subsets of uniformly smooth spaces, and Hilbert-space specializations.

**Main declarations**

- `NormedSpace.IsQSmoothWith`, `NormedSpace.IsQSmooth`, `NormedSpace.IsQSmoothWith.isUniformlySmooth`, `NormedSpace.IsQSmoothWith.isSmoothNorm`, `NormedSpace.monotoneOn_modulusOfSmoothness_div`, `NormedSpace.isQSmoothWith_of_subsingleton`, `LinearIsometry.isQSmoothWith`, `LinearIsometry.isQSmooth`, `LinearIsometryEquiv.isQSmooth_iff`.
- `NormedSpace.IsQSmoothBregmanWith`, `NormedSpace.IsQSmoothBregmanWith.norm_add_rpow_le`, `NormedSpace.IsQSmoothWith.exists_isQSmoothBregmanWith`, `NormedSpace.IsQSmooth.exists_isQSmoothBregmanWith`.
- `NormedSpace.IsQSmoothWith.le_two_of_rank_ge_two`, `NormedSpace.IsQSmooth.le_two_of_rank_ge_two`.
- `NormedSpace.isClosed_toWeakDual_dualitySetP`, `NormedSpace.inclusionInDoubleDual_mem_dualitySetP_dualityMapP`, `NormedSpace.dualityMapP_strongDual_dualityMapP`, `NormedSpace.bregmanDist_strongDual_dualityMapP`, `NormedSpace.uniformContinuousOn_dualityMapP`.
- `InnerProductSpace.isQSmoothWith_two`, `InnerProductSpace.isQSmooth_two`, `NormedSpace.isQSmoothWith_real_two`, `NormedSpace.isQSmoothBregmanWith_real_two_one`, `NormedSpace.isQSmoothWith_real`, `NormedSpace.not_isQSmooth_pi_fin_two`, `NormedSpace.not_isQSmooth_euclidean_fin_two_of_two_lt`.

**Literature-linked results**

- *theorem, exact match* — Xu's power-type norm and Bregman upper bounds (1 &lt; q ≤ 2), dimensional bound q ≤ 2, and uniform continuity of the duality map. (41 declarations; Xu 1991; Lindenstrauss 1963; Pisier 1975; Ball, Carlen & Lieb 1994)

**Sources**: [Cioranescu 1990](https://doi.org/10.1007/978-94-009-2121-4), *Geometry of Banach Spaces, Duality Mappings and Nonlinear Problems*; [Chidume 2008](https://doi.org/10.1007/978-1-84882-190-3), *Geometric Properties of Banach Spaces and Nonlinear Iterations*; [Pisier 2016](https://doi.org/10.1017/cbo9781316480588), *Martingales in Banach Spaces*; [Xu 1991](https://doi.org/10.1016/0362-546x(91)90200-k), *Inequalities in Banach spaces with applications*; [Lindenstrauss 1963](https://doi.org/10.1307/mmj/1028998906), *On the modulus of smoothness and divergent series in Banach spaces.*; [Pisier 1975](https://doi.org/10.1007/bf02760337), *Martingales with values in uniformly convex spaces*; [Ball, Carlen & Lieb 1994](https://doi.org/10.1007/bf01231769), *Sharp uniform convexity and smoothness inequalities for trace norms*


### Power-Type Uniform Convexity, Metric Projections, and Fréchet Smoothness

`PaperLib.Analysis.NormedSpace.PowerUniformConvexity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/NormedSpace/PowerUniformConvexity.lean) · 39 public theorems · 5 definitions · 1,026 lines

Flags: 1 formalization caveat

This module develops power-type ($r$-)uniform convexity on real seminormed and normed vector spaces (`NormedSpace.IsRUniformConvexWith`, `NormedSpace.IsRUniformConvex`, (`NormedSpace.HasMidpointRUniformConvexity`), quantitative equivalence with power-type lower bounds on `TauCeti.modulusOfConvexity`, unique metric projections onto nonempty closed convex subsets with quantitative $r$-uniformly convex projection inequalities (`NormedSpace.metricProj`), and Fréchet differentiability of the norm (`NormedSpace.HasFrechetDiffNorm`) deduced from `NormedSpace.IsUniformlySmooth`. Concrete realizations on `MeasureTheory.Lp`, `lp`, and `PiLp` for $1 < p < \infty$ live in `PaperLib.Analysis.NormedSpace.LpPowerConvexity`.

**Main declarations**

- `NormedSpace.IsRUniformConvexWith`, `NormedSpace.IsRUniformConvex`, `NormedSpace.HasMidpointRUniformConvexity`: definitions (`_def`, `_iff`, `mono`, `le_two`, midpoint equivalences, sharp $r = 2$ upgrade, `Submodule`/`LinearIsometryEquiv` transfers, inner-product identity).
- `NormedSpace.IsRUniformConvexWith.le_modulusOfConvexity`, `NormedSpace.IsRUniformConvexWith.uniformConvexSpace`, `NormedSpace.IsRUniformConvexWith.strictConvexSpace`, `NormedSpace.isRUniformConvexWith_of_sphere_modulus_bound`, `NormedSpace.isRUniformConvex_of_le_modulusOfConvexity`: power-type modulus equivalence.
- `NormedSpace.existsUnique_metricProj`, `NormedSpace.metricProj`, `NormedSpace.norm_sub_metricProj_rpow_add_le`, `NormedSpace.norm_metricProj_sub_metricProj_rpow_le`: metric projections and quantitative bounds.
- `NormedSpace.HasFrechetDiffNorm`, `NormedSpace.HasFrechetDiffNorm.toIsSmoothNorm`, `NormedSpace.IsUniformlySmooth.norm_add_sub_le`, `NormedSpace.IsUniformlySmooth.hasFDerivAt_norm`, `NormedSpace.IsUniformlySmooth.toHasFrechetDiffNorm`: Fréchet differentiability of the norm.

**Literature-linked results**

- *theorem, exact match* — Quantitative equivalence of r-uniform convexity formulations, Hölder stability of metric projections, and dual Fréchet smoothness. (39 declarations; Xu 1991; Ball, Carlen & Lieb 1994; Figiel 1976)

**Sources**: [Cioranescu 1990](https://doi.org/10.1007/978-94-009-2121-4), *Geometry of Banach Spaces, Duality Mappings and Nonlinear Problems*; [Zălinescu 2002](https://doi.org/10.1142/5021), *Convex Analysis in General Vector Spaces*; [Chidume 2008](https://doi.org/10.1007/978-1-84882-190-3), *Geometric Properties of Banach Spaces and Nonlinear Iterations*; [Xu 1991](https://doi.org/10.1016/0362-546x(91)90200-k), *Inequalities in Banach spaces with applications*; [Ball, Carlen & Lieb 1994](https://doi.org/10.1007/bf01231769), *Sharp uniform convexity and smoothness inequalities for trace norms*; [Figiel 1976](https://doi.org/10.4064/sm-56-2-121-155), *On the moduli of convexity and smoothness*


### Primary Banach Spaces, $L^p[0, 1]$, and Complemented Hilbert Embeddings

`PaperLib.Analysis.NormedSpace.PrimaryLp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/NormedSpace/PrimaryLp.lean) · 19 public theorems · 10 definitions · 1,061 lines

This module develops the theory of primary normed and Banach spaces together with the structural background on $L^p([0, 1])$ for $1 < p < \infty$ under standard Lean axioms:

1. **Primary normed spaces** (`NormedSpace.IsPrimary`): a normed space `X` over `𝕜` is *primary* if for every topological direct-sum decomposition `X = U ⊕ V` into closed submodules `U` and `V`, at least one summand is topologically isomorphic to `X`. We provide `_def`, `_iff`, isomorphic invariance (`NormedSpace.isPrimary_congr`), and positive and negative witnesses: one-dimensional spaces (`NormedSpace.isPrimary_of_finrank_eq_one`), the separable Hilbert sequence space `ℓ²(ℕ, 𝕜)` (`NormedSpace.isPrimary_lp_two`), and the non-primary direct sum `ℓ¹(ℕ, 𝕜) × C₀(ℕ, 𝕜)` (`NormedSpace.not_isPrimary_lp_one_prod_zeroAtInfty`).
2. **The space `L^p[0, 1]` and Rademacher complemented Hilbert embedding**: `MeasureTheory.lpUnitInterval 𝕜 p` is `MeasureTheory.Lp 𝕜 p (volume.restrict (Set.Icc 0 1))`. We prove that it is infinite-dimensional for `1 ≤ p ≤ ∞` (`MeasureTheory.not_finiteDimensional_lpUnitInterval`) and construct a complemented topological embedding of `ℓ²(ℕ, 𝕜)` into `MeasureTheory.lpUnitInterval 𝕜 p` for `1 < p < ∞` via the Rademacher functions and scalar Khintchine inequalities (`Kahane.lean`) paired with the Hölder-conjugate dual projection.

**Main declarations**

- `NormedSpace.IsPrimary`, `NormedSpace.isPrimary_def`, `NormedSpace.isPrimary_iff`, `NormedSpace.IsPrimary.of_continuousLinearEquiv`, `NormedSpace.isPrimary_congr`
- `NormedSpace.isPrimary_of_finrank_eq_one`, `NormedSpace.isPrimary_lp_two`, `NormedSpace.not_isPrimary_lp_one_prod_zeroAtInfty`
- `MeasureTheory.lpUnitInterval`, `MeasureTheory.lpUnitInterval_def`, `MeasureTheory.rademacherScalar`, `MeasureTheory.rademacherScalar_def`, `MeasureTheory.memLp_rademacherScalar`, `MeasureTheory.rademacherLp`, `MeasureTheory.rademacherLp_def`, `MeasureTheory.linearIndependent_rademacherLp`, `MeasureTheory.not_finiteDimensional_lpUnitInterval`, `MeasureTheory.rademacherLpEmbed`, `MeasureTheory.rademacherLpEmbed_single_one`, `MeasureTheory.norm_rademacherLpEmbed_bounds`, `MeasureTheory.rademacherLpProj`, `MeasureTheory.rademacherLpProj_comp_rademacherLpEmbed`, `MeasureTheory.rademacherLpProj_rademacherLpEmbed`, `MeasureTheory.closedComplemented_range_rademacherLpEmbed`, `MeasureTheory.exists_closedComplemented_equiv_lp_two_lpUnitInterval`

**Literature-linked results**

- *theorem, exact match* — Structural permanence of primariness, complemented Hilbert embeddings, and decomposition lemmas for Lᵖ([0, 1]) (1 &lt; p &lt; ∞). (19 declarations; Casazza, Kottman & Lin 1977; Pełczyński 1960; Lindenstrauss 1967)

**Sources**: [Albiac & Kalton 2016](https://doi.org/10.1007/978-3-319-31557-7), *Topics in Banach Space Theory*; [Lindenstrauss & Tzafriri 1977](https://doi.org/10.1007/978-3-642-66557-8), *Classical Banach Spaces I*; [Lindenstrauss & Tzafriri 1979](https://doi.org/10.1007/978-3-662-35347-9), *Classical Banach Spaces II*; [Casazza, Kottman & Lin 1977](https://doi.org/10.4153/cjm-1977-088-7), *On Some Classes of Primary Banach Spaces*; [Pełczyński 1960](https://doi.org/10.4064/sm-19-2-209-228), *Projections in certain Banach spaces*; [Lindenstrauss 1967](https://doi.org/10.1007/bf02771101), *On complemented subspaces of m*


### Quasi-Normed Spaces, Sequential Quasi-Completeness, and the Contraction Principle

`PaperLib.Analysis.NormedSpace.QuasiBanach` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/NormedSpace/QuasiBanach.lean) · 120 public theorems · 10 definitions · 950 lines

This module develops pure quasi-norm predicates over `𝕜 ∈ {ℝ, ℂ}` directly on canonical Mathlib vector spaces (`[AddCommGroup X] [Module 𝕜 X] [Norm X]`), sequential quasi-convergence and quasi-completeness, exact bridges to `NormedSpace.IsQuasiNormedSpace` and Mathlib normed/Banach spaces, the full-strength quasi-Banach contraction principle for arbitrary quasi-triangle modulus `K ≥ 1` and every contraction factor `c ∈ [0, 1)` (no `K * c < 1` restriction), sharp single-factor direct-regime *a priori* and *a posteriori* error bounds when `K * c < 1`, and the non-normable `K = 2` quasi-Banach witness `NormedSpace.EllHalfTwo` ($\ell^{1/2}_2$).

**Main declarations**

- `NormedSpace.IsQuasiNormFun`, `NormedSpace.IsQuasiNorm`: pure quasi-norm predicates over `𝕜` with modulus `K ≥ 1`, `_def`/`_iff` API, monotonicity, symmetry, `IsQuasiNormedSpace.isQuasiNorm`, `IsQuasiNorm.ofNormedSpace`, `not_isQuasiNormFun_zero`, `not_isQuasiNorm_of_lt_one`.
- `NormedSpace.IsQuasiNorm.norm_sub_le_sum_add`, `NormedSpace.IsQuasiNorm.norm_sub_le_sum`: iterated quasi-triangle inequalities for finite telescoping chains.
- `NormedSpace.QuasiTendsto`, `NormedSpace.IsQuasiCauchy`, `NormedSpace.IsQuasiComplete`: sequential quasi-convergence, quasi-Cauchy sequences, quasi-completeness, uniqueness `IsQuasiNorm.eq_of_quasiTendsto`, Cauchy criterion `QuasiTendsto.isQuasiCauchy`, uniform and normed bridges (`isQuasiComplete_iff_completeSpace`), `isQuasiComplete_real`, `not_isQuasiComplete_rat`.
- `NormedSpace.IsQuasiContractingWith`: quasi-contractions with factor `c ∈ [0, 1)`, bridge `isQuasiContractingWith_iff_contractingWith`, `IsQuasiContractingWith.iterate`, uniqueness, and sequential continuity `IsQuasiContractingWith.quasiTendsto_comp`.
- `NormedSpace.IsQuasiContractingWith.existsUnique_isFixedPt`, `.fixedPoint`, `.fixedPoints_eq_singleton`, `.norm_iterate_sub_fixedPoint_le`, `.quasiTendsto_iterate`: full-strength quasi-Banach contraction principle for arbitrary `K ≥ 1` and all `c ∈ [0, 1)`.
- `NormedSpace.IsQuasiContractingWith.apriori_norm_iterate_sub_fixedPoint_le`, `.norm_iterate_add_sub_one_sub_fixedPoint_le`, `.aposteriori_norm_iterate_sub_fixedPoint_le`: sharp direct-regime (`K * c < 1`) error bounds.
- `NormedSpace.EllHalfTwo`: $\ell^{1/2}_2$ with `‖(a, b)‖ = (√|a| + √|b|)²`, `isQuasiNorm_ellHalfTwo`, `not_isQuasiNorm_ellHalfTwo_of_lt_two`, `isQuasiComplete_ellHalfTwo`, and positive/negative contraction witnesses.

**Literature-linked results**

- *theorem, exact match* — Sequential completeness bridges to normed spaces and the Banach contraction principle for K-quasi-Banach spaces. (120 declarations; Aoki 1942; Holmstedt 1970; Kalton & Mitrea 1998)

**Sources**: [Kalton, Peck & Roberts 1984](https://doi.org/10.1017/cbo9780511662447), *An F-space Sampler*; [Bergh & Löfström 1976](https://doi.org/10.1007/978-3-642-66451-9), *Interpolation Spaces*; [Aoki 1942](https://doi.org/10.3792/pia/1195573733), *Locally bounded linear topological spaces*; [Holmstedt 1970](https://doi.org/10.7146/math.scand.a-10976), *Interpolation of Quasi-Normed Spaces*; [Kalton & Mitrea 1998](https://doi.org/10.1090/s0002-9947-98-02008-x), *Stability results on interpolation scales of quasi-Banach spaces and applications*


### Aoki–Rolewicz `p`-Norm Renorming and `p`-Banach Convexity

`PaperLib.Analysis.NormedSpace.QuasiBanachConvexity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/NormedSpace/QuasiBanachConvexity.lean) · 41 public theorems · 7 definitions · 1,180 lines

Flags: 1 formalization caveat

This module develops the quantitative geometry of `p`-subadditive quasi-normed spaces (`0 < p ≤ 1`) over `𝕜 ∈ {ℝ, ℂ}` directly on canonical Mathlib vector spaces:

1. **`p`-subadditive finite-sum, complement, and continuity bounds** (`IsPSubadditiveNorm`): finite-sum `p`-subadditivity `‖∑ i ∈ s, f i‖ ^ p ≤ ∑ i ∈ s, ‖f i‖ ^ p`, subtraction and complement estimates, the `p`-reverse triangle inequality `|‖x‖ ^ p - ‖y‖ ^ p| ≤ ‖x - y‖ ^ p`, and continuity of `‖·‖ : X → ℝ` on every `p`-subadditive `IsQuasiNormedSpace 𝕜 X K`.
2. **Aoki–Rolewicz `p`-convexity and `p`-norm renorming theorem**: the canonical exponent `aokiRolewiczExponent K = log 2 / log (2 * K)` (`0 < p ≤ 1`, `(2 * K) ^ p = 2`), the `p`-convexity inequality `N (∑ i ∈ s, f i) ^ p ≤ 4 * ∑ i ∈ s, N (f i) ^ p` for every `K`-quasi-norm `IsQuasiNormFun 𝕜 K N` via Frink's dyadic chain inequality, and the equivalent `p`-norm renorming `pNormRenorm N p` satisfying `4 ^ (-(1 / p)) * N x ≤ pNormRenorm N p x ≤ N x`, `IsQuasiNormFun 𝕜 (2 ^ (1 / p - 1)) (pNormRenorm N p)`, and `p`-subadditivity `pNormRenorm N p (x + y) ^ p ≤ pNormRenorm N p x ^ p + pNormRenorm N p y ^ p`.
3. **`p`-Banach convexity inequalities** (`pConvexityConst`, $\mathbf{A}_p = (2^p - 1)^{-1/p}$): the real-interval convexity inequality for coefficients `a_j ∈ [0, 1]` via binary expansion (`norm_add_sum_smul_le_of_mem_Icc`, together with `Finset.sup'` and `sSup` forms), the unit-disk convexity inequality over `𝕜 ∈ {ℝ, ℂ}` for `‖a_j‖ ≤ 1` (`norm_add_sum_smul_le_of_norm_le_one`, `sSup` form, and `g = 0` specializations), and concrete positive and negative witnesses on `ℝ` (`p = 1`) and `EllHalfTwo` (`p = 1/2`).

**Main declarations**

- `NormedSpace.IsPSubadditiveNorm.norm_sum_rpow_le`, `NormedSpace.IsPSubadditiveNorm.norm_sub_rpow_le`, `NormedSpace.IsPSubadditiveNorm.norm_sub_le_rpow_of_le`, `NormedSpace.IsPSubadditiveNorm.abs_norm_rpow_sub_le`, `NormedSpace.IsPSubadditiveNorm.continuous_norm`
- `NormedSpace.aokiRolewiczExponent`, `NormedSpace.aokiRolewiczExponent_pos`, `NormedSpace.aokiRolewiczExponent_le_one`, `NormedSpace.aokiRolewiczExponent_one`, `NormedSpace.two_mul_rpow_aokiRolewiczExponent`
- `NormedSpace.IsQuasiNormFun.sum_rpow_le_four_mul`, `NormedSpace.IsQuasiNorm.norm_sum_rpow_le_four_mul`
- `NormedSpace.pNormRenorm`, `NormedSpace.IsQuasiNormFun.pNormRenorm_le`, `NormedSpace.IsQuasiNormFun.le_pNormRenorm`, `NormedSpace.IsQuasiNormFun.isQuasiNormFun_pNormRenorm`, `NormedSpace.IsQuasiNormFun.pNormRenorm_add_rpow_le`
- `NormedSpace.pConvexityConst`, `NormedSpace.pConvexityConst_one`, `NormedSpace.pConvexityConst_pos`, `NormedSpace.one_le_pConvexityConst`
- `NormedSpace.IsPSubadditiveNorm.norm_add_sum_smul_le_of_mem_Icc`, `NormedSpace.IsPSubadditiveNorm.norm_add_sum_smul_le_sup'_powerset`, `NormedSpace.IsPSubadditiveNorm.norm_add_sum_smul_le_sSup_powerset`, `NormedSpace.IsPSubadditiveNorm.norm_sum_smul_le_of_mem_Icc`
- `NormedSpace.IsPSubadditiveNorm.norm_add_sum_smul_le_of_norm_le_one`, `NormedSpace.IsPSubadditiveNorm.norm_add_sum_smul_le_sSup_unit`, `NormedSpace.IsPSubadditiveNorm.norm_sum_smul_le_of_norm_le_one`
- `NormedSpace.isPSubadditiveNorm_ellHalfTwo`, `NormedSpace.not_isPSubadditiveNorm_ellHalfTwo_of_gt_half`, `NormedSpace.pConvexityConst_half`

**Literature-linked results**

- *theorem, exact match* — Finite-sum, complement, and continuity bounds for p-subadditive norms and the Aoki-Rolewicz equivalent p-norm theorem. (41 declarations; Aoki 1942; Holmstedt 1970; Kalton & Mitrea 1998)

**Sources**: [Kalton, Peck & Roberts 1984](https://doi.org/10.1017/cbo9780511662447), *An F-space Sampler*; [Bergh & Löfström 1976](https://doi.org/10.1007/978-3-642-66451-9), *Interpolation Spaces*; [Aoki 1942](https://doi.org/10.3792/pia/1195573733), *Locally bounded linear topological spaces*; [Holmstedt 1970](https://doi.org/10.7146/math.scand.a-10976), *Interpolation of Quasi-Normed Spaces*; [Kalton & Mitrea 1998](https://doi.org/10.1090/s0002-9947-98-02008-x), *Stability results on interpolation scales of quasi-Banach spaces and applications*


### Quasi-Normed Abelian Groups and Group Aoki–Rolewicz Renorming

`PaperLib.Analysis.NormedSpace.QuasiNormedGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/NormedSpace/QuasiNormedGroup.lean) · 43 public theorems · 5 definitions · 748 lines

This module develops quasi-normed Abelian groups without scalar homogeneity assumptions (covering support-measure quasi-norms `L^0(μ)`, polynomial degree, and exponential-type scales alongside scalar quasi-normed spaces):

1. **Group quasi-norm predicates**: `NormedSpace.IsQuasiNormedGroupFun` and `NormedSpace.IsQuasiNormedGroup` on `[AddCommGroup A]`, with symmetric negation invariance `N (-x) = N x`, iterated telescoping inequalities, bridges to `IsQuasiNorm` and `NormedAddCommGroup`, and limit uniqueness / Cauchy criteria reusing `QuasiTendsto`, `IsQuasiCauchy`, and `IsQuasiComplete`.
2. **Aoki–Rolewicz theorem for quasi-normed Abelian groups**: Frink's dyadic chain inequality and the `p`-subadditive renorming `pNormRenorm N p` (`p = aokiRolewiczExponent K`) proved without any `[Module 𝕜 A]` assumption, together with `IsQuasiCauchy` and convergence criteria for `p`-summable series in sequentially quasi-complete groups.
3. **Concrete witnesses**: the discrete `K = 1` group quasi-norm `x ↦ if x = 0 then 0 else 1` on any nontrivial `AddCommGroup` and the non-existence of quasi-norms with `K < 1`.

**Main declarations**

- `NormedSpace.IsQuasiNormedGroupFun`, `NormedSpace.IsQuasiNormedGroup`
- `NormedSpace.IsQuasiNorm.isQuasiNormedGroup`, `NormedSpace.IsQuasiNormedGroup.ofNormedAddCommGroup`
- `NormedSpace.IsQuasiNormedGroup.eq_of_quasiTendsto`, `NormedSpace.QuasiTendsto.isQuasiCauchy_of_group`
- `NormedSpace.IsQuasiNormedGroupFun.sum_rpow_le_four_mul`, `NormedSpace.IsQuasiNormedGroup.norm_sum_rpow_le_four_mul`, `NormedSpace.IsQuasiNormedGroupFun.pNormRenorm_le`, `NormedSpace.IsQuasiNormedGroupFun.le_pNormRenorm`, `NormedSpace.IsQuasiNormedGroupFun.pNormRenorm_add_rpow_le`, `NormedSpace.IsQuasiNormedGroupFun.isQuasiNormedGroupFun_pNormRenorm`
- `NormedSpace.IsQuasiNormedGroup.isQuasiCauchy_partialSum_of_summable_rpow`, `NormedSpace.IsQuasiNormedGroup.exists_quasiTendsto_partialSum_of_summable_rpow`
- `NormedSpace.isQuasiNormedGroupFun_discrete`, `NormedSpace.not_isQuasiNormedGroupFun_zero`

**Literature-linked results**

- *theorem, close match* — Group-level Aoki-Rolewicz p-subadditive renorming theorem and continuity/triangle estimates covering L⁰(μ)-type quasi-norms. (43 declarations; Aoki 1942; Holmstedt 1970)

**Sources**: [Kalton, Peck & Roberts 1984](https://doi.org/10.1017/cbo9780511662447), *An F-space Sampler*; [Bergh & Löfström 1976](https://doi.org/10.1007/978-3-642-66451-9), *Interpolation Spaces*; [Aoki 1942](https://doi.org/10.3792/pia/1195573733), *Locally bounded linear topological spaces*; [Holmstedt 1970](https://doi.org/10.7146/math.scand.a-10976), *Interpolation of Quasi-Normed Spaces*


### Simons' Inequality and Rainwater's Theorem

`PaperLib.Analysis.NormedSpace.Rainwater` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/NormedSpace/Rainwater.lean) · 10 public theorems · 3 definitions · 1,092 lines

This module proves Simons' inequality for uniformly bounded sequences of real functions attaining their suprema on convex-combination averages over a boundary set, deduces Rainwater's theorem for sequential weak convergence in real and complex seminormed spaces without completeness or separability assumptions, characterizes sequential weak convergence in $C(K, \mathbb{R})$ on compact Hausdorff spaces, and provides non-norm-convergent and unbounded sharpness witnesses.

**Main declarations**

- `NormedSpace.simons_inequality`, `NormedSpace.lt_limsup_of_forall_le_simons`: Simons' inequality and its contrapositive `limsup` criterion on `EReal`.
- `NormedSpace.tendsto_toWeakSpace_of_forall_mem_extremePoints_real`, `NormedSpace.tendsto_toWeakSpace_iff_forall_mem_extremePoints_real`: Rainwater's theorem over `ℝ` for norm-bounded sequences in any real seminormed space.
- `NormedSpace.tendsto_toWeakSpace_of_forall_mem_extremePoints`, `NormedSpace.tendsto_toWeakSpace_iff_forall_mem_extremePoints`, `NormedSpace.tendsto_toWeakSpace_iff_isBounded_and_forall_mem_extremePoints`: Rainwater's theorem over `RCLike 𝕜` (`ℝ` or `ℂ`) via `StrongDual.extendRCLikeₗᵢ`.
- `ContinuousMap.tendsto_toWeakSpace_iff_forall_tendsto`: equivalence of sequential weak convergence and pointwise convergence for bounded sequences in `C(K, ℝ)` (`CompactSpace K`, `T2Space K`).
- `ContinuousMap.exists_isBounded_tendsto_toWeakSpace_not_tendsto_Icc`: bounded weakly null sequence in `C([0, 1], ℝ)` that does not converge in norm.
- `ZeroAtInftyContinuousMap.exists_forall_mem_extremePoints_tendsto_not_tendsto_toWeakSpace`: unbounded sequence in `C₀(ℕ, ℝ)` converging to `0` on every dual extreme point without converging weakly to `0`, witnessing sharpness of norm boundedness in Rainwater's theorem.

**Literature-linked results**

- *theorem, exact match* — Simons's inequality for bounded sequences on boundary sets and Rainwater's theorem characterizing weak convergence via extreme points of the dual unit ball. (10 declarations; Simons 1972; Rainwater 1963; James 1964)

**Sources**: [Fabian, Habala, Hájek et al. 2001](https://doi.org/10.1007/978-1-4757-3480-5), *Functional Analysis and Infinite-Dimensional Geometry*; [Diestel 1984](https://doi.org/10.1007/978-1-4612-5200-9), *Sequences and Series in Banach Spaces*; [Megginson 1998](https://doi.org/10.1007/978-1-4612-0603-3), *An Introduction to Banach Space Theory*; [Simons 1972](https://doi.org/10.2140/pjm.1972.40.703), *A convergence theorem with boundary*; [Rainwater 1963](https://doi.org/10.1090/s0002-9939-1963-0155171-9), *Weak convergence of bounded sequences*; [James 1964](https://doi.org/10.1090/s0002-9947-1964-0165344-2), *Weakly compact sets*


### Joly's Rectangular Constant and Serb's Rectangular Moduli

`PaperLib.Analysis.NormedSpace.RectangularConstant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/NormedSpace/RectangularConstant.lean) · 57 public theorems · 7 definitions · 912 lines

Flags: 3 formalization caveats

Convexity, ray-monotonicity, and unit-sphere segment lemmas for `NormedSpace.IsBirkhoffOrthogonal`, orthogonal domains with `ProperSpace` compactness and `dim ≥ 2` existence, Joly's rectangular constant `NormedSpace.rectangularConstant`, Serb's moduli `NormedSpace.starRectangularModulus` and `NormedSpace.rectangularModulus`, duality, sharp bounds, and inner-product / $\ell^\infty_2$ values.

**Main declarations**

- `NormedSpace.convexOn_univ_norm_add_smul`, `NormedSpace.IsBirkhoffOrthogonal.norm_add_smul_mono_nonneg`, `NormedSpace.norm_combo_eq_one_Icc_of_exists_Ioo`, `NormedSpace.isClosed_birkhoffOrthogonal`, `NormedSpace.birkhoffOrthogonalSpherePairs`, `NormedSpace.isCompact_birkhoffOrthogonalSpherePairs`, `NormedSpace.exists_mem_sphere_isBirkhoffOrthogonal_right`.
- `NormedSpace.rectangularRatio`, `NormedSpace.rectangularConstant`, `NormedSpace.starRectangularModulus`, `NormedSpace.rectangularModulus`, `NormedSpace.rectangularModulus_eq_max_starRectangularModulus`, `NormedSpace.rectangularConstant_le_three`, `NormedSpace.sqrt_two_le_rectangularConstant`, `InnerProductSpace.rectangularConstant_eq_sqrt_two`, `NormedSpace.rectangularConstant_pi_fin_two`.

**Literature-linked results**

- *theorem, close match* — Ray-monotonicity, compactness of orthogonal domains, basic bounds √2 ≤ μ(E) ≤ 3, and quantitative properties of Joly's constant and Serb's moduli. (57 declarations; Birkhoff 1935; James 1945; James 1947; Alonso, Martini & Wu 2011)

**Sources**: [Amir 1986](https://doi.org/10.1007/978-3-0348-5487-0), *Characterizations of Inner Product Spaces*; [Alsina, Sikorska & Tomás 2009](https://doi.org/10.1142/9789814287272), *Norm Derivatives and Characterizations of Inner Product Spaces*; [Birkhoff 1935](https://doi.org/10.1215/s0012-7094-35-00115-6), *Orthogonality in linear metric spaces*; [James 1945](https://doi.org/10.1215/s0012-7094-45-01223-3), *Orthogonality in normed linear spaces*; [James 1947](https://doi.org/10.1090/s0002-9947-1947-0021241-4), *Orthogonality and Linear Functionals in Normed Linear Spaces*; [Alonso, Martini & Wu 2011](https://doi.org/10.1007/s00010-011-0092-z), *On Birkhoff orthogonality and isosceles orthogonality in normed linear spaces*; [James 1947](https://doi.org/10.1090/s0002-9904-1947-08831-5), *Inner products in normed linear spaces*


### Rectangular Orthogonality Bounds and Inner Product Space Characterization

`PaperLib.Analysis.NormedSpace.RectangularInnerProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/NormedSpace/RectangularInnerProduct.lean) · 18 public theorems · 2 definitions · 1,161 lines

Develops the Joly (1969) and del Río–Benítez (1977) characterization of real inner product spaces via rectangular Birkhoff–James orthogonality bounds in arbitrary dimension without completeness or finite-dimensionality hypotheses.

**Main declarations**

- `NormedSpace.IsBirkhoffOrthogonal.norm_add_sq`, `NormedSpace.IsBirkhoffOrthogonal.norm_add_norm_le_sqrt_two_mul_norm_add`, `NormedSpace.IsBirkhoffOrthogonal.one_add_abs_div_norm_add_smul_le_sqrt_two`
- `NormedSpace.forall_isBirkhoffOrthogonal_norm_add_le_iff_forall_sphere_div_le`
- `NormedSpace.norm_add_eq_sqrt_two_of_isBirkhoffOrthogonal`, `NormedSpace.norm_sub_eq_sqrt_two_of_isBirkhoffOrthogonal`, `NormedSpace.isBirkhoffOrthogonal_add_sub_of_isBirkhoffOrthogonal`, `NormedSpace.isBirkhoffOrthogonal_sub_add_of_isBirkhoffOrthogonal`, `NormedSpace.isBirkhoffOrthogonal_symm_of_rect`
- `NormedSpace.norm_add_smul_sq_of_isBirkhoffOrthogonal_of_rect`, `NormedSpace.norm_add_sq_of_isBirkhoffOrthogonal_of_rect`
- `NormedSpace.parallelogram_law_of_rect`, `NormedSpace.parallelogram_law_of_sphere_rect`, `NormedSpace.innerProductSpaceOfRect`, `NormedSpace.innerProductSpaceOfSphereRect`, `NormedSpace.parallelogram_law_iff_forall_isBirkhoffOrthogonal_norm_add_le`, `NormedSpace.parallelogram_law_iff_forall_sphere_isBirkhoffOrthogonal_div_le_sqrt_two`, `NormedSpace.nonempty_innerProductSpace_iff_forall_sphere_isBirkhoffOrthogonal_div_le_sqrt_two`, `NormedSpace.exists_sphere_isBirkhoffOrthogonal_sqrt_two_lt_div_pi_fin_two`, `NormedSpace.not_nonempty_innerProductSpace_pi_fin_two`

**Literature-linked results**

- *theorem, close match* — Parallelogram-law deduction and Joly-del Río-Benítez characterization of real inner product spaces via μ(E) = √2 in arbitrary dimension. (18 declarations; James 1947; James 1945; Alonso, Martini & Wu 2011; Birkhoff 1935)

**Sources**: [Amir 1986](https://doi.org/10.1007/978-3-0348-5487-0), *Characterizations of Inner Product Spaces*; [Alsina, Sikorska & Tomás 2009](https://doi.org/10.1142/9789814287272), *Norm Derivatives and Characterizations of Inner Product Spaces*; [James 1947](https://doi.org/10.1090/s0002-9904-1947-08831-5), *Inner products in normed linear spaces*; [James 1945](https://doi.org/10.1215/s0012-7094-45-01223-3), *Orthogonality in normed linear spaces*; [Alonso, Martini & Wu 2011](https://doi.org/10.1007/s00010-011-0092-z), *On Birkhoff orthogonality and isosceles orthogonality in normed linear spaces*; [Birkhoff 1935](https://doi.org/10.1215/s0012-7094-35-00115-6), *Orthogonality in linear metric spaces*


### Pointwise Rotundity, Same-Direction Triangle Equality, and $\ell^2$-Product Spheres

`PaperLib.Analysis.NormedSpace.RotundPoint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/NormedSpace/RotundPoint.lean) · 62 public theorems · 2 definitions · 941 lines

This module develops the pointwise geometry of spheres and closed balls in real normed spaces: the additive same-direction relation `NormedSpace.IsSameDirection` (`‖u + v‖ = ‖u‖ + ‖v‖`), pointwise rotundity `NormedSpace.IsRotundPoint` (nonzero extreme points of closed balls), their exact characterizations on $\ell^2$-products `WithLp 2 (U × V)`, and the generalization of Arthan's theorem on line segments in spheres of $U \times_2 V$ from inner product spaces to arbitrary strictly convex spaces (`StrictConvexSpace ℝ V`).

**Main declarations**

- `NormedSpace.IsSameDirection`, `NormedSpace.isSameDirection_iff`, `NormedSpace.isSameDirection_comm`, `NormedSpace.isSameDirection_smul_smul_iff`, `NormedSpace.isSameDirection_iff_sameRay_of_strictConvexSpace`, `NormedSpace.isSameDirection_withLpTwo_iff`: triangle equality, ray/segment criteria, strict-convexity coincidence with `SameRay`, and the $\ell^2$-product Cauchy--Schwarz law.
- `NormedSpace.IsRotundPoint`, `NormedSpace.isRotundPoint_iff_mem_extremePoints_closedBall`, `NormedSpace.isRotundPoint_iff_unit_mem_extremePoints`, `NormedSpace.isRotundPoint_iff_forall_midpoint_eq`, `NormedSpace.isRotundPoint_iff_forall_add_norm_eq_sameRay`, `NormedSpace.isRotundPoint_smul_iff`, `NormedSpace.isRotundPoint_neg_iff`, `NormedSpace.strictConvexSpace_iff_forall_ne_zero_isRotundPoint`, `NormedSpace.IsRotundPoint.of_strictConvexSpace`: pointwise rotundity and equivalences.
- `NormedSpace.isRotundPoint_withLpTwo_iff`, `NormedSpace.isRotundPoint_toLp_two_iff_of_strictConvexSpace`, `NormedSpace.strictConvexSpace_withLpTwo_iff`: rotund points and strict convexity of `WithLp 2 (U × V)`.
- `NormedSpace.segment_fst_subset_sphere_of_segment_subset_sphere_withLpTwo`, `NormedSpace.segment_snd_subset_sphere_of_segment_subset_sphere_withLpTwo`, `NormedSpace.snd_eq_of_segment_subset_sphere_withLpTwo`, `NormedSpace.snd_eq_zero_of_segment_subset_unitSphere_withLpTwo_of_max_length`, `NormedSpace.forall_segment_subset_sphere_eq_withLpTwo_iff`: projection and parallelism of sphere segments in `WithLp 2 (U × V)` with `StrictConvexSpace ℝ V`.
- `NormedSpace.exists_isRotundPoint_and_isSameDirection_not_sameRay`, `NormedSpace.isRotundPoint_withLpTwo_top_one_one`, `NormedSpace.isRotundPoint_withLpTwo_top_zero_one`, `NormedSpace.not_isRotundPoint_withLpTwo_top_one_zero`: positive and sharpness witnesses.

**Literature-linked results**

- *theorem, exact match* — Characterizations of pointwise rotundity, equivalence with extreme-point / same-direction criteria, and preservation on ℓ²-product spheres. (62 declarations; Clarkson 1936; Fan & Glicksberg 1958; Day 1944; Maligranda 2008)

**Sources**: [Megginson 1998](https://doi.org/10.1007/978-1-4612-0603-3), *An Introduction to Banach Space Theory*; [Day 1973](https://doi.org/10.1007/978-3-662-09000-8), *Normed Linear Spaces*; [Diestel 1975](https://doi.org/10.1007/bfb0082079), *Geometry of Banach Spaces-Selected Topics*; [Clarkson 1936](https://doi.org/10.1090/s0002-9947-1936-1501880-4), *Uniformly Convex Spaces*; [Fan & Glicksberg 1958](https://doi.org/10.1215/s0012-7094-58-02550-x), *Some geometric properties of the spheres in a normed linear space*; [Maligranda 2008](https://doi.org/10.15352/bjma/1240336290), *Some remarks on the triangle inequality for norms*; [Day 1944](https://doi.org/10.2307/1969275), *Uniform Convexity in Factor and Conjugate Spaces*


### Ryll--Nardzewski Fixed-Point Theorem and Invariant-Complement Decomposition

`PaperLib.Analysis.NormedSpace.RyllNardzewski` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/NormedSpace/RyllNardzewski.lean) · 37 public theorems · 6 definitions · 1,093 lines

This module proves the Ryll--Nardzewski fixed-point theorem for isometric affine group actions on weakly compact convex subsets of real normed spaces (via the Namioka--Asplund Baire-category and weak-slice proof), deduces the bounded-orbit fixed-point theorem on reflexive real normed spaces, and develops the contragredient linear isometric representation and canonical invariant-complement decomposition for linear isometric group representations on reflexive spaces.

**Main declarations**

- `NormedSpace.ryllNardzewski_fixedPoint`: every isometric affine group action preserving a nonempty weakly compact convex subset of a real normed space has a common fixed point in the set.
- `NormedSpace.exists_fixedPoint_mem_closure_convexHull_orbit_of_reflexive`, `NormedSpace.exists_fixedPoint_of_bounded_orbit_reflexive`: bounded-orbit fixed-point theorems for isometric affine group actions on reflexive real normed spaces.
- `NormedSpace.dualLinearIsometryRep`: the contragredient linear isometric representation `G →* (StrongDual ℝ E ≃ₗᵢ[ℝ] StrongDual ℝ E)` associated with `π : G →* (E ≃ₗᵢ[ℝ] E)`.
- `NormedSpace.invariantSubmodule`, `NormedSpace.complementSubmodule`: the closed `G`-invariant subspace of fixed vectors and its canonical preannihilator complement, together with the Hahn--Banach characterization `NormedSpace.complementSubmodule_eq_closure_span_sub`.
- `NormedSpace.isCompl_invariantSubmodule_complementSubmodule`: canonical direct-sum decomposition `IsCompl (invariantSubmodule π) (complementSubmodule π)` on reflexive real normed spaces.
- `NormedSpace.invariantProj`: the canonical continuous `G`-equivariant linear projection onto `invariantSubmodule π` with kernel `complementSubmodule π` and operator norm at most `1`.
- `NormedSpace.signLinearIsometryRep` and concrete non-vacuity witnesses on `ℝ`.

**Literature-linked results**

- *theorem, exact match* — Ryll-Nardzewski fixed-point theorem for distal/isometric affine actions on weakly compact convex sets via the Namioka-Asplund slice proof, plus bounded-orbit fixed points and invariant complements. (37 declarations; Namioka & Asplund 1967; Asplund 1968; Eberlein 1947)

**Sources**: [Conway 1985](https://doi.org/10.1007/978-1-4757-3828-5), *A Course in Functional Analysis*; [Diestel & Uhl 1977](https://doi.org/10.1090/surv/015), *Vector Measures*; [Goebel & Kirk 1990](https://doi.org/10.1017/cbo9780511526152), *Topics in Metric Fixed Point Theory*; [Namioka & Asplund 1967](https://doi.org/10.1090/s0002-9904-1967-11779-8), *A geometric proof of Ryll-Nardzewski’s fixed point theorem*; [Asplund 1968](https://doi.org/10.1007/bf02391908), *Fréchet differentiability of convex functions*; [Eberlein 1947](https://doi.org/10.1073/pnas.33.3.51), *Weak Compactness in Banach Spaces*


### Separable Reduction of Smoothness for Strong Duals

`PaperLib.Analysis.NormedSpace.SeparableSmoothDual` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/NormedSpace/SeparableSmoothDual.lean) · 27 public theorems · 0 definitions · 501 lines

This module establishes the hereditary and separable reduction theorems for smoothness and Gâteaux smoothness of norms on strong duals `StrongDual 𝕜 E` over `𝕜 = ℝ` or `ℂ` (cf. Daher, *Ind. J. Pure Appl. Math.* 54 (2023), Lemme 4.4).

**Main declarations**

- `LinearIsometry.isSmoothNorm_strongDual`, `LinearIsometry.isGateauxSmoothNorm_strongDual`: hereditary smoothness of strong dual norms along linear isometric embeddings.
- `Submodule.isSmoothNorm_strongDual`, `Submodule.isGateauxSmoothNorm_strongDual`: hereditary smoothness and Gâteaux smoothness of `StrongDual 𝕜 S` for arbitrary submodules `S`.
- `Submodule.separableSpace_topologicalClosure_span_of_isSeparable`, `Submodule.separableSpace_topologicalClosure_span`: separability of closed spans of separable and countable subsets.
- `NormedSpace.exists_closed_separable_submodule_opNorm_eq`, `NormedSpace.exists_closed_separable_submodule_norm_add_smul_eq`: norm-preserving closed separable submodules for countable families and real lines of continuous linear functionals.
- `NormedSpace.isSmoothNorm_strongDual_of_separable`, `NormedSpace.isGateauxSmoothNorm_strongDual_of_separable`: separable reduction criteria for smoothness and Gâteaux smoothness of `StrongDual 𝕜 E`.
- `NormedSpace.isSmoothNorm_strongDual_tfae`, `NormedSpace.isGateauxSmoothNorm_strongDual_tfae`, `NormedSpace.isSmoothNorm_strongDual_iff_forall_submodule`, `NormedSpace.isSmoothNorm_strongDual_iff_forall_separable`, `NormedSpace.isSmoothNorm_strongDual_iff_forall_closed_separable`, `NormedSpace.isGateauxSmoothNorm_strongDual_iff_forall_submodule`, `NormedSpace.isGateauxSmoothNorm_strongDual_iff_forall_separable`, `NormedSpace.isGateauxSmoothNorm_strongDual_iff_forall_closed_separable`: full equivalence packages between dual smoothness, hereditary smoothness, and closed separable reduction.
- `NormedSpace.isFrechetSmoothNorm_strongDual_of_innerProductSpace`, `NormedSpace.isGateauxSmoothNorm_strongDual_of_innerProductSpace`, `NormedSpace.isSmoothNorm_strongDual_of_innerProductSpace`: Hilbert-space dual smoothness.
- `NormedSpace.isFrechetSmoothNorm_strongDual_euclidean_fin_two`, `NormedSpace.isGateauxSmoothNorm_strongDual_euclidean_fin_two`, `NormedSpace.isFrechetSmoothNorm_strongDual_lp_two`, `NormedSpace.isGateauxSmoothNorm_strongDual_lp_two`, `NormedSpace.not_isSmoothNorm_strongDual_pi_fin_two`, `NormedSpace.not_isGateauxSmoothNorm_strongDual_pi_fin_two`: concrete examples and counterexamples.

**Literature-linked results**

- *theorem, close match* — Hereditary permanence and separable reduction theorems for smoothness and Gâteaux smoothness of norms on strong duals. (27 declarations; Asplund 1968; Cudia 1964; Giles 1971; Borwein & Fabian 1993)

**Sources**: [Fabian, Habala, Hájek et al. 2001](https://doi.org/10.1007/978-1-4757-3480-5), *Functional Analysis and Infinite-Dimensional Geometry*; [Phelps 1989](https://doi.org/10.1007/bfb0089089), *Convex Functions, Monotone Operators and Differentiability*; [Borwein & Vanderwerff 2009](https://doi.org/10.1017/cbo9781139087322), *Convex Functions: Constructions, Characterizations and Counterexamples*; [Asplund 1968](https://doi.org/10.1007/bf02391908), *Fréchet differentiability of convex functions*; [Cudia 1964](https://doi.org/10.1090/s0002-9947-1964-0163143-9), *The geometry of Banach spaces. Smoothness*; [Giles 1971](https://doi.org/10.1017/s1446788700008387), *On a Characterisation of Differentiability of the Norm of a Normed Linear Space*; [Borwein & Fabian 1993](https://doi.org/10.4153/cjm-1993-062-8), *On Convex Functions Having Points of Gateaux Differentiability Which are Not Points of Fréchet Differentiability*


### Symmetric Norming Sets, Minimax Simons Inequality, and Rainwater–Simons Limsup Identity

`PaperLib.Analysis.NormedSpace.SimonsMilman` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/NormedSpace/SimonsMilman.lean) · 19 public theorems · 0 definitions · 882 lines

This module develops bipolar weak*-closed convex hulls for symmetric norming sets, the minimax convex-hull formulation of Simons's inequality, and the Rainwater–Simons extreme-point limsup identity on real locally convex and Banach spaces, together with concrete positive and hypothesis-sharpness witnesses.

**Main declarations**

- `WeakDual.toStrongDual_mem_extremePoints_iff`, `StrongDual.toWeakDual_mem_extremePoints_preimage_iff`: extreme-point transport between `StrongDual` and `WeakDual`.
- `StrongDual.closure_convexHull_toWeakDual_eq_closedBall`, `StrongDual.closure_convexHull_toWeakDual_eq_closedBall_of_sSup`, `StrongDual.toWeakDual_extremePoints_closedBall_subset_closure`, `StrongDual.extremePoints_closedBall_subset_of_isClosed_toWeakDual`: bipolar weak*-closed convex hull and Milman localization for symmetric norming sets.
- `NormedSpace.sInf_sSup_convexHull_le_sSup_limsup`: Simons's 1972 minimax limsup inequality.
- `StrongDual.exists_mem_extremePoints_closedBall_apply_eq_norm`, `StrongDual.extremePoints_closedBall_nonempty`, `StrongDual.limsup_le_sSup_limsup_extremePoints`, `StrongDual.sSup_limsup_extremePoints_eq`, `StrongDual.forall_tendsto_iff_forall_extremePoints_tendsto`, `NormedSpace.tendsto_toWeakSpace_iff_forall_extremePoints_tendsto`: Rainwater–Simons limsup identity and Rainwater's weak convergence theorem.
- `StrongDual.sSup_limsup_extremePoints_alternating_real`, `ZeroAtInftyContinuousMap.closure_convexHull_signedEval_toWeakDual`, `ZeroAtInftyContinuousMap.extremePoints_closedBall_strongDual_subset_signedEval`, `ZeroAtInftyContinuousMap.tendsto_toWeakSpace_iff_forall_apply_tendsto`, `NormedSpace.exists_not_extremePoints_closure_convexHull_subset_of_not_isCompact`, `NormedSpace.exists_sInf_sSup_convexHull_gt_sSup_limsup`: concrete witnesses and sharpness.

**Literature-linked results**

- *theorem, exact match* — Bipolar weak*-closed convex hulls for symmetric norming sets, minimax Simons inequality, and the Rainwater-Simons extreme-point limsup identity. (19 declarations; Simons 1972; Rainwater 1963; Krein & Smulian 1940)

**Sources**: [Fabian, Habala, Hájek et al. 2001](https://doi.org/10.1007/978-1-4757-3480-5), *Functional Analysis and Infinite-Dimensional Geometry*; [Megginson 1998](https://doi.org/10.1007/978-1-4612-0603-3), *An Introduction to Banach Space Theory*; [Diestel 1984](https://doi.org/10.1007/978-1-4612-5200-9), *Sequences and Series in Banach Spaces*; [Simons 1972](https://doi.org/10.2140/pjm.1972.40.703), *A convergence theorem with boundary*; [Rainwater 1963](https://doi.org/10.1090/s0002-9939-1963-0155171-9), *Weak convergence of bounded sequences*; [Krein & Smulian 1940](https://doi.org/10.2307/1968735), *On Regularly Convex Sets in the Space Conjugate to a Banach Space*


### Smooth Strictly Convex Norms, Legendre Duality, and Smooth Approximations

`PaperLib.Analysis.NormedSpace.SmoothConvexNorm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/NormedSpace/SmoothConvexNorm.lean) · 44 public theorems · 7 definitions · 1,457 lines

This module develops four interconnected tools for smooth convex geometry in normed spaces:

1. **Strict convexity, $C^1$ Fréchet differentiability, and Legendre duality of $h_p(x) = \|x\|^p / p$**: for $1 < p < \infty$, $h_p$ is strictly convex on any strictly convex real normed space; on a finite-dimensional smooth real normed space, `NormedSpace.dualityMapP p` is norm-continuous and $h_p$ is $C^1$ Fréchet differentiable everywhere with derivative `dualityMapP p`; when the space is also strictly convex, `NormedSpace.invDualityMapP p p'` provides the continuous inverse of `dualityMapP p` and characterizes equality in the Fenchel--Young inequality $v(x) \le \|x\|^p / p + \|v\|^{p'} / p'$.
2. **Renorming carrier `NormedSpace.WithCore`**: a type-copy carrying an explicit `NormedSpace.NormCore E` (bundling a norm function and its `NormedSpace.Core ℝ E` axioms) together with its canonical `NormedAddCommGroup`, `NormedSpace ℝ`, `FiniteDimensional ℝ`, and `ContinuousLinearEquiv` transfer API.
3. **Monotone $C^\infty$ strictly convex norm approximation in finite dimension**: every finite-dimensional real normed space admits an increasing sequence of smooth, strictly convex, $C^\infty$-off-the-origin norms converging monotonically and uniformly on the unit sphere to the ambient norm.
4. **Smooth bounded $1$-Lipschitz distance-generating families on separable spaces**: every separable real normed space admits a countable family of $C^\infty$, bounded, $1$-Lipschitz functions whose oscillation supremum recovers the metric distance everywhere.

**Main declarations**

- `NormedSpace.strictConvexOn_norm_rpow_div`: strict convexity of $x \mapsto \|x\|^p / p$ for $1 < p$ on a strictly convex real normed space.
- `NormedSpace.continuous_dualityMapP`, `NormedSpace.hasFDerivAt_norm_rpow_div`, `NormedSpace.contDiff_one_norm_rpow_div`: norm-continuity of `dualityMapP p` and $C^1$ Fréchet differentiability of $x \mapsto \|x\|^p / p$ on finite-dimensional smooth spaces.
- `NormedSpace.isSmoothNorm_strongDual`, `NormedSpace.strictConvexSpace_strongDual`, `NormedSpace.invDualityMapP`: finite-dimensional Šmulian--Klee duality and the inverse $p$-duality map.
- `NormedSpace.dualityMapP_invDualityMapP`, `NormedSpace.invDualityMapP_dualityMapP`, `NormedSpace.apply_invDualityMapP`, `NormedSpace.norm_invDualityMapP`, `NormedSpace.norm_invDualityMapP_rpow`, `NormedSpace.continuous_invDualityMapP`, `NormedSpace.hasFDerivAt_dual_norm_rpow_div`, `NormedSpace.apply_le_norm_rpow_div_add`, `NormedSpace.apply_eq_norm_rpow_div_add_iff`, `NormedSpace.apply_eq_norm_rpow_div_add_iff_inv`: Legendre duality and Fenchel--Young equality characterizations.
- `NormedSpace.NormCore`, `NormedSpace.NormCore.ofNormedSpace`, `NormedSpace.WithCore`, `NormedSpace.WithCore.toWithCore`, `NormedSpace.WithCore.ofWithCore`, `NormedSpace.WithCore.linearEquiv`, `NormedSpace.WithCore.continuousLinearEquiv`: renorming carrier for an explicit norm on `E`.
- `NormedSpace.exists_monotone_smooth_strictConvex_norm_approx`: monotone approximation of any finite-dimensional real norm by smooth, strictly convex norms that are $C^\infty$ away from `0`.
- `NormedSpace.exists_seq_contDiff_bounded_lipschitzOne_dist_eq_iSup`: countable $C^\infty$ bounded $1$-Lipschitz distance-generating family on separable real normed spaces.
- `NormedSpace.contDiff_one_norm_rpow_div_euclidean_fin_two`, `NormedSpace.invDualityMapP_euclidean_fin_two_eq`, `NormedSpace.not_strictConvexSpace_pi_fin_two`, `NormedSpace.exists_monotone_smooth_strictConvex_norm_approx_pi_fin_two`: nontrivial positive and negative witnesses.

**Literature-linked results**

- *theorem, exact match* — Strict convexity, C¹ Fréchet differentiability, Legendre duality of h_p(x) = ‖x‖^p / p, and smooth strictly convex norm approximations. (44 declarations; Asplund 1967; Asplund 1968; Bauschke & Borwein 1997; Cudia 1964)

**Sources**: [Zălinescu 2002](https://doi.org/10.1142/5021), *Convex Analysis in General Vector Spaces*; [Ekeland & Témam 1999](https://doi.org/10.1137/1.9781611971088), *Convex Analysis and Variational Problems*; [Borwein & Vanderwerff 2009](https://doi.org/10.1017/cbo9781139087322), *Convex Functions: Constructions, Characterizations and Counterexamples*; [Asplund 1967](https://doi.org/10.1090/s0002-9904-1967-11678-1), *Positivity of duality mappings*; [Asplund 1968](https://doi.org/10.1007/bf02391908), *Fréchet differentiability of convex functions*; [Bauschke & Borwein 1997](https://doi.org/10.68381/jca04002), *Legendre Functions and the Method of Random Bregman Projections*; [Cudia 1964](https://doi.org/10.1090/s0002-9947-1964-0163143-9), *The geometry of Banach spaces. Smoothness*


### Directional Norm Tangents and Smooth Normed Spaces

`PaperLib.Analysis.NormedSpace.Smoothness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/NormedSpace/Smoothness.lean) · 52 public theorems · 4 definitions · 937 lines

This module develops one-sided directional tangent functionals of the norm, the Ascoli--Mazur support-functional representation theorem, smooth normed spaces (`NormedSpace.IsSmoothNorm`), canonical conjugate-homogeneous duality maps, James's right-additivity characterization of smoothness, and the Šmulian--Klee duality between smoothness and strict convexity.

**Main declarations**

- `NormedSpace.normTangentPos`, `NormedSpace.normTangentNeg`: upper and lower directional tangent slopes of the norm.
- `NormedSpace.tendsto_norm_sub_div_nhdsGT_zero`, `NormedSpace.tendsto_norm_sub_norm_sub_div_nhdsGT_zero`, `NormedSpace.normTangentPos_add_smul_self`, `NormedSpace.normTangentNeg_add_smul_self`: one-sided derivative limits and radial shift laws.
- `NormedSpace.exists_dual_norm_le_one_apply_eq_of_mem_Icc`, `NormedSpace.isGreatest_normTangentPos`, `NormedSpace.isLeast_normTangentNeg`: Ascoli--Mazur intermediate-slope and extremal support-functional representation.
- `NormedSpace.IsSmoothNorm`, `NormedSpace.dualityMap`: smooth normed spaces and the canonical conjugate-homogeneous duality map `E → StrongDual 𝕜 E`.
- `NormedSpace.dualitySet_subsingleton_iff_normTangentNeg_eq_normTangentPos`, `NormedSpace.dualitySet_subsingleton_iff_exists_hasDerivAt`: Gâteaux differentiability characterizations of pointwise smoothness.
- `NormedSpace.isSmoothNorm_iff_isBirkhoffOrthogonal_add_right`: James's right-additivity theorem.
- `NormedSpace.isSmoothNorm_of_strictConvexSpace_strongDual`, `NormedSpace.strictConvexSpace_of_isSmoothNorm_strongDual`, `NormedSpace.isSmoothNorm_iff_strictConvexSpace_strongDual`, `NormedSpace.strictConvexSpace_iff_isSmoothNorm_strongDual`: Šmulian--Klee duality.
- `InnerProductSpace.isSmoothNorm`, `NormedSpace.not_isSmoothNorm_pi_fin_two`: inner-product smoothness instance and explicit failure on `Fin 2 → ℝ`.

**Literature-linked results**

- *theorem, exact match* — Ascoli-Mazur support-functional representation of directional norm derivatives and James's right-additivity characterization of smoothness. (52 declarations; Mazur 1933; James 1947; Cudia 1964)

**Sources**: [Megginson 1998](https://doi.org/10.1007/978-1-4612-0603-3), *An Introduction to Banach Space Theory*; [Phelps 1989](https://doi.org/10.1007/bfb0089089), *Convex Functions, Monotone Operators and Differentiability*; [Cioranescu 1990](https://doi.org/10.1007/978-94-009-2121-4), *Geometry of Banach Spaces, Duality Mappings and Nonlinear Problems*; [Mazur 1933](https://doi.org/10.4064/sm-4-1-70-84), *Über konvexe Mengen in linearen normierten Räumen*; [James 1947](https://doi.org/10.1090/s0002-9947-1947-0021241-4), *Orthogonality and Linear Functionals in Normed Linear Spaces*; [Cudia 1964](https://doi.org/10.1090/s0002-9947-1964-0163143-9), *The geometry of Banach spaces. Smoothness*


### Šmulian's Criterion and Dual Sequential Characterization

`PaperLib.Analysis.NormedSpace.SmulyanSmoothness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/NormedSpace/SmulyanSmoothness.lean) · 7 public theorems · 1 definitions · 924 lines

This module develops Šmulian's pointwise strong-exposure characterization of Fréchet smoothness for norms on real and `RCLike` normed spaces, the dual sequential characterization of Fréchet smoothness, Goldstine's bidual sequential characterization of Fréchet smoothness of strong duals, and the Fréchet smoothness instance for uniformly smooth normed spaces.

**Main declarations**

- `NormedSpace.IsSmulyanSmooth`, `NormedSpace.isSmulyanSmooth_def`: Šmulian's pointwise strong-exposure smoothness predicate on unit vectors and its defining characterization.
- `NormedSpace.isSmulyanSmooth_iff_rclike`, `NormedSpace.isSmulyanSmooth_iff_rclike_realPairing`: `RCLike` real-part and real-pairing characterizations of `NormedSpace.IsSmulyanSmooth`.
- `NormedSpace.isFrechetSmoothNorm_iff_isSmulyanSmooth`: Šmulian's equivalence between Fréchet smoothness of the norm and `NormedSpace.IsSmulyanSmooth`.
- `NormedSpace.isSmulyanSmooth_iff_seq_dual`: sequential dual characterization of `NormedSpace.IsSmulyanSmooth` over `RCLike` scalars.
- `NormedSpace.isSmulyanSmooth_strongDual_iff_seq`: sequential primal characterization of `NormedSpace.IsSmulyanSmooth (StrongDual 𝕜 E)` via Goldstine's theorem.
- `NormedSpace.isFrechetSmoothNorm_strongDual_tfae`: three-way equivalence between Fréchet smoothness of `StrongDual 𝕜 E`, sequential norm convergence of almost-norming sequences in `S_E`, and `NormedSpace.IsSmulyanSmooth (StrongDual 𝕜 E)`.
- `NormedSpace.IsUniformlySmooth.toIsFrechetSmoothNorm`: every uniformly smooth real normed space has a Fréchet smooth norm.

**Literature-linked results**

- *theorem, exact match* — Šmulian's pointwise strong-exposure, dual sequential, and Goldstine bidual sequential characterizations of Fréchet smoothness. (7 declarations; Cudia 1964; Giles 1971; Goldstine 1938; Asplund 1968)

**Sources**: [Fabian, Habala, Hájek et al. 2001](https://doi.org/10.1007/978-1-4757-3480-5), *Functional Analysis and Infinite-Dimensional Geometry*; [Phelps 1989](https://doi.org/10.1007/bfb0089089), *Convex Functions, Monotone Operators and Differentiability*; [Megginson 1998](https://doi.org/10.1007/978-1-4612-0603-3), *An Introduction to Banach Space Theory*; [Cudia 1964](https://doi.org/10.1090/s0002-9947-1964-0163143-9), *The geometry of Banach spaces. Smoothness*; [Giles 1971](https://doi.org/10.1017/s1446788700008387), *On a Characterisation of Differentiability of the Norm of a Normed Linear Space*; [Goldstine 1938](https://doi.org/10.1215/s0012-7094-38-00410-7), *Weakly complete Banach spaces*; [Asplund 1968](https://doi.org/10.1007/bf02391908), *Fréchet differentiability of convex functions*


### Super-Reflexive Normed Spaces, Equivariant Renorming, Day's Theorem, and Chebyshev Centers

`PaperLib.Analysis.NormedSpace.SuperReflexive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/NormedSpace/SuperReflexive.lean) · 29 public theorems · 6 definitions · 870 lines

This module develops the isometric and isomorphic geometry of uniformly convex and super-reflexive real normed spaces on top of `UniformConvexSpace` and `TauCeti.modulusOfConvexity`: super-reflexive spaces and reflexivity via Milman–Pettis, uniform modulus-of-convexity lower bounds, contraction midpoint inequalities, `G`-invariant uniformly convex renorming, Day's theorem for `lp E 2` and quantitative uniform convexity for `MeasureTheory.Lp E 2 μ`, Chebyshev centers and bounded-orbit fixed point theorems for isometric and affine isometric group actions, and nontrivial witnesses.

**Main declarations**

- `NormedSpace.IsSuperReflexive`, `NormedSpace.isSuperReflexive_def`, `NormedSpace.isSuperReflexive_iff`, `NormedSpace.isSuperReflexive_of_uniformConvexSpace`, `NormedSpace.IsSuperReflexive.of_continuousLinearEquiv`, `NormedSpace.isSuperReflexive_congr`, `NormedSpace.IsSuperReflexive.surjective_inclusionInDoubleDual`.
- `NormedSpace.HasModulusOfConvexityLowerBound`, `NormedSpace.hasModulusOfConvexityLowerBound_def`, `NormedSpace.hasModulusOfConvexityLowerBound_iff`, `NormedSpace.uniformConvexSpace_of_hasModulusOfConvexityLowerBound`, `NormedSpace.hasModulusOfConvexityLowerBound_modulusOfConvexity`, `NormedSpace.HasModulusOfConvexityLowerBound.of_linearIsometry`, `NormedSpace.HasModulusOfConvexityLowerBound.submodule`.
- `NormedSpace.norm_add_div_two_le_of_contraction_sub_ge`, `NormedSpace.norm_sub_lt_of_contraction_add_div_two_gt`, `NormedSpace.norm_add_div_two_le_of_contraction_sub_ge_of_lowerBound`, `NormedSpace.norm_sub_lt_of_contraction_add_div_two_gt_of_lowerBound`.
- `NormedSpace.IsSuperReflexive.exists_invariant_uniformConvex_equiv`.
- `NormedSpace.exists_modulus_lp_two_of_hasModulusOfConvexityLowerBound`, `NormedSpace.uniformConvexSpace_lp_two_of_hasModulusOfConvexityLowerBound`, `NormedSpace.exists_modulus_Lp_two_of_hasModulusOfConvexityLowerBound`, `NormedSpace.uniformConvexSpace_Lp_two_of_hasModulusOfConvexityLowerBound`.
- `NormedSpace.existsUnique_chebyshevCenter_of_uniformConvexSpace`, `NormedSpace.exists_fixedPoint_of_bounded_orbit_uniformConvexSpace`, `NormedSpace.exists_fixedPoint_of_bounded_orbit_affineIsometryEquiv`.
- `NormedSpace.isSuperReflexive_real`, `NormedSpace.isSuperReflexive_pi_fin_two`, `NormedSpace.not_uniformConvexSpace_pi_fin_two`, `NormedSpace.not_hasModulusOfConvexityLowerBound_pi_fin_two`, `NormedSpace.not_isSuperReflexive_lp_one`.

**Literature-linked results**

- *theorem, exact match* — Reflexivity of uniformly convex and super-reflexive spaces (Milman-Pettis), equivariant uniformly convex renorming, Day's reflexive non-super-reflexive space, and Chebyshev center uniqueness. (29 declarations; Enflo 1972; James 1972; Day 1941; Pettis 1939)

**Sources**: [Pisier 2016](https://doi.org/10.1017/cbo9781316480588), *Martingales in Banach Spaces*; [Diestel 1975](https://doi.org/10.1007/bfb0082079), *Geometry of Banach Spaces-Selected Topics*; [Benyamini & Lindenstrauss 1999](https://doi.org/10.1090/coll/048), *Geometric Nonlinear Functional Analysis*; [Enflo 1972](https://doi.org/10.1007/bf02762802), *Banach spaces which can be given an equivalent uniformly convex norm*; [James 1972](https://doi.org/10.4153/cjm-1972-089-7), *Super-Reflexive Banach Spaces*; [Day 1941](https://doi.org/10.1090/s0002-9904-1941-07451-3), *Reflexive Banach spaces not isomorphic to uniformly convex spaces*; [Pettis 1939](https://doi.org/10.1215/s0012-7094-39-00522-3), *A proof that every uniformly convex space is reflexive*


### `(2, D)`-Smooth Normed Spaces

`PaperLib.Analysis.NormedSpace.TwoSmooth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/NormedSpace/TwoSmooth.lean) · 22 public theorems · 2 definitions · 971 lines

This module develops `(2, D)`-smooth real seminormed spaces (`NormedSpace.IsTwoSmoothWith`), characterized by `1 ≤ D` and the quadratic parallelogram upper bound `‖x + y‖ ^ 2 + ‖x - y‖ ^ 2 ≤ 2 * ‖x‖ ^ 2 + 2 * D * ‖y‖ ^ 2` for all `x, y : E`.

**Main declarations**

- `NormedSpace.IsTwoSmoothWith`, `NormedSpace.isTwoSmoothWith_def`, `NormedSpace.isTwoSmoothWith_iff`, `NormedSpace.IsTwoSmoothWith.one_le_const`, `NormedSpace.IsTwoSmoothWith.norm_sq_add_le`, `NormedSpace.IsTwoSmoothWith.mono`, `NormedSpace.IsTwoSmoothWith.of_linearIsometry`, `LinearIsometryEquiv.isTwoSmoothWith_iff`, `Submodule.isTwoSmoothWith`: definition, accessors, monotonicity, and isometric permanence.
- `NormedSpace.IsTwoSmoothWith.modulusOfSmoothness_le`, `NormedSpace.IsTwoSmoothWith.modulusOfSmoothness_le_half_mul_sq`, `NormedSpace.IsTwoSmoothWith.toIsUniformlySmooth`, `NormedSpace.IsTwoSmoothWith.toIsSmoothNorm`: quantitative modulus bounds and qualitative uniform smoothness / norm smoothness.
- `NormedSpace.IsTwoSmoothWith.norm_add_sq_le`, `NormedSpace.IsTwoSmoothWith.dualitySet_sub_apply_le`: quadratic duality bound and duality-map increment inequality.
- `NormedSpace.IsTwoSmoothWith.condExp_norm_sub_condExp_sq_le`, `NormedSpace.condExp_norm_sub_condExp_sq_le_four`, `NormedSpace.IsTwoSmoothWith.condExp_norm_sub_condExp_sq_le_min`: conditional-expectation quadratic deviation bounds.
- `InnerProductSpace.toIsTwoSmoothWith`, `NormedSpace.isTwoSmoothWith_real_one`, `MeasureTheory.Lp.isTwoSmoothWith_of_two_le`, `NormedSpace.not_isTwoSmoothWith_pi_fin_two`, `MeasureTheory.Lp.isTwoSmoothWith_four_three`, `MeasureTheory.Lp.not_isTwoSmoothWith_four_of_lt_three`, `MeasureTheory.Lp.not_isTwoSmoothWith_four_sqrt_three`: canonical instances and sharpness witnesses.

**Literature-linked results**

- *theorem, exact match* — Structural properties, Hilbert-space sharpness (D = 1), modulus-of-smoothness bounds, and smooth-potential inequalities for (2, D)-smooth spaces. (22 declarations; Pinelis 1994; Naor 2012; Pisier 1975; Ball, Carlen & Lieb 1994)

**Sources**: [Pisier 2016](https://doi.org/10.1017/cbo9781316480588), *Martingales in Banach Spaces*; [Lindenstrauss & Tzafriri 1979](https://doi.org/10.1007/978-3-662-35347-9), *Classical Banach Spaces II*; [Pinelis 1994](https://doi.org/10.1214/aop/1176988477), *Optimum Bounds for the Distributions of Martingales in Banach Spaces*; [Naor 2012](https://doi.org/10.1017/s0963548311000757), *On the Banach-Space-Valued Azuma Inequality and Small-Set Isoperimetry of Alon-Roichman Graphs*; [Pisier 1975](https://doi.org/10.1007/bf02760337), *Martingales with values in uniformly convex spaces*; [Ball, Carlen & Lieb 1994](https://doi.org/10.1007/bf01231769), *Sharp uniform convexity and smoothness inequalities for trace norms*


### $q$-Uniform Convexity, $p$-Uniform Smoothness, and $2$-Convexity Bridge

`PaperLib.Analysis.NormedSpace.UniformModulus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/NormedSpace/UniformModulus.lean) · 27 public theorems · 4 definitions · 581 lines

This module develops modulus-based $q$-uniform convexity (`NormedSpace.IsQUniformlyConvex`, `NormedSpace.IsQUniformlyConvexWith`) and $p$-uniform smoothness (`NormedSpace.IsPUniformlySmooth`, `NormedSpace.IsPUniformlySmoothWith`) on real seminormed and normed spaces, together with:

- Qualitative implications: $q$-uniform convexity ($q \in \mathbb{R}$) implies `UniformConvexSpace`, and $p$-uniform smoothness ($1 < p$) implies `IsUniformlySmooth`.
- Quantitative $2$-uniform convexity bridge: every $2$-uniformly convex real seminormed space satisfies Xu's quadratic midpoint-deficit inequality and is $2$-convex (`NormedSpace.IsPConvex E 2`), yielding quadratic lower bounds for `NormedSpace.bregmanDist 2` on smooth spaces.
- Inner-product positive witnesses and $\ell^\infty_2$ sharpness witnesses.

**Main declarations**

- `NormedSpace.IsQUniformlyConvexWith`, `NormedSpace.IsQUniformlyConvex`, `NormedSpace.IsQUniformlyConvexWith.uniformConvexSpace`, `NormedSpace.IsQUniformlyConvex.uniformConvexSpace`
- `NormedSpace.IsPUniformlySmoothWith`, `NormedSpace.IsPUniformlySmooth`, `NormedSpace.IsPUniformlySmoothWith.isUniformlySmooth`, `NormedSpace.IsPUniformlySmooth.isUniformlySmooth`
- `NormedSpace.IsQUniformlyConvexWith.norm_half_add_sq_add_mul_le`, `NormedSpace.IsQUniformlyConvexWith.isPConvexWith_two`, `NormedSpace.IsQUniformlyConvex.isPConvex_two`, `NormedSpace.IsQUniformlyConvex.exists_two_mul_bregmanDist_two_ge`
- `InnerProductSpace.isQUniformlyConvexWith_two`, `InnerProductSpace.isQUniformlyConvex_two`, `InnerProductSpace.isPUniformlySmoothWith`, `InnerProductSpace.isPUniformlySmooth`, `NormedSpace.not_isQUniformlyConvex_pi_fin_two`, `NormedSpace.not_isPUniformlySmooth_pi_fin_two`

**Literature-linked results**

- *theorem, exact match* — Implication bridges between q-uniform convexity, p-uniform smoothness, 2-convexity, and power-type norm inequalities. (27 declarations; Pisier 1975; Figiel 1976; Lindenstrauss 1963; Xu 1991)

**Sources**: [Lindenstrauss & Tzafriri 1979](https://doi.org/10.1007/978-3-662-35347-9), *Classical Banach Spaces II*; [Pisier 2016](https://doi.org/10.1017/cbo9781316480588), *Martingales in Banach Spaces*; [Chidume 2008](https://doi.org/10.1007/978-1-84882-190-3), *Geometric Properties of Banach Spaces and Nonlinear Iterations*; [Pisier 1975](https://doi.org/10.1007/bf02760337), *Martingales with values in uniformly convex spaces*; [Figiel 1976](https://doi.org/10.4064/sm-56-2-121-155), *On the moduli of convexity and smoothness*; [Lindenstrauss 1963](https://doi.org/10.1307/mmj/1028998906), *On the modulus of smoothness and divergent series in Banach spaces.*; [Xu 1991](https://doi.org/10.1016/0362-546x(91)90200-k), *Inequalities in Banach spaces with applications*


### Modulus of Smoothness, Uniform Smoothness, and Lindenstrauss Duality

`PaperLib.Analysis.NormedSpace.UniformSmoothness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/NormedSpace/UniformSmoothness.lean) · 30 public theorems · 2 definitions · 873 lines

Flags: 1 formalization caveat

This module develops Lindenstrauss's modulus of smoothness `NormedSpace.modulusOfSmoothness`, the class `NormedSpace.IsUniformlySmooth` of uniformly smooth real seminormed spaces, and the quantitative Legendre–Fenchel duality between `NormedSpace.modulusOfSmoothness` and `TauCeti.modulusOfConvexity` on continuous duals over `RCLike` scalars without completeness or reflexivity hypotheses.

**Main declarations**

- `NormedSpace.modulusOfSmoothness`: Lindenstrauss's closed-unit-ball modulus of smoothness $\rho_E(\tau) = \sup(\{0\} \cup \{(\|x + \tau y\| + \|x - \tau y\|) / 2 - 1 : x, y \in B_E\})$.
- `NormedSpace.IsUniformlySmooth`: uniform smoothness $\lim_{\tau \to 0^+} \rho_E(\tau) / \tau = 0$.
- `NormedSpace.convexOn_modulusOfSmoothness`, `NormedSpace.monotoneOn_modulusOfSmoothness`, `NormedSpace.modulusOfSmoothness_eq_sSup`, `NormedSpace.modulusOfSmoothness_eq_sSup_sphere`: convexity, monotonicity on $[0, \infty)$, and closed-ball / unit-sphere supremum formulas.
- `LinearIsometry.modulusOfSmoothness_le`, `LinearIsometryEquiv.modulusOfSmoothness_eq`, `Submodule.isUniformlySmooth`, `LinearIsometryEquiv.isUniformlySmooth_iff`: monotonicity and invariance under linear isometric embeddings and subspaces.
- `StrongDual.exists_norm_le_one_re_ge`: closed-unit-ball almost-norming real-part witness for continuous linear functionals over `RCLike` scalars.
- `NormedSpace.modulusOfSmoothness_strongDual_eq`, `NormedSpace.modulusOfSmoothness_eq_sSup_strongDual`, `NormedSpace.modulusOfSmoothness_doubleDual_eq`: Lindenstrauss's two duality formulas and bidual invariance $\rho_{E^{**}}(\tau) = \rho_E(\tau)$.
- `NormedSpace.isUniformlySmooth_strongDual_iff`, `NormedSpace.isUniformlySmooth_iff_uniformConvexSpace_strongDual`, `NormedSpace.IsUniformlySmooth.toIsSmoothNorm`, `NormedSpace.surjective_inclusionInDoubleDual_of_isUniformlySmooth`: qualitative duality with `UniformConvexSpace`, smoothness of uniformly smooth normed spaces, and the Milman–Pettis reflexivity theorem for uniformly smooth Banach spaces.
- `InnerProductSpace.modulusOfSmoothness_le`, `InnerProductSpace.modulusOfSmoothness_eq_of_ortho`, `InnerProductSpace.isUniformlySmooth`, `NormedSpace.modulusOfSmoothness_pi_fin_two`, `NormedSpace.not_isUniformlySmooth_pi_fin_two`: exact Hilbert-space modulus $\sqrt{1 + \tau^2} - 1$ and $\ell^\infty_2$ non-uniform-smoothness witness.

**Literature-linked results**

- *theorem, exact match* — Monotonicity, convexity, and quantitative Legendre-Fenchel duality between the modulus of smoothness of E and the modulus of convexity of E*. (30 declarations; Lindenstrauss 1963; Day 1944; Figiel 1976)

**Sources**: [Lindenstrauss & Tzafriri 1979](https://doi.org/10.1007/978-3-662-35347-9), *Classical Banach Spaces II*; [Megginson 1998](https://doi.org/10.1007/978-1-4612-0603-3), *An Introduction to Banach Space Theory*; [Cioranescu 1990](https://doi.org/10.1007/978-94-009-2121-4), *Geometry of Banach Spaces, Duality Mappings and Nonlinear Problems*; [Lindenstrauss 1963](https://doi.org/10.1307/mmj/1028998906), *On the modulus of smoothness and divergent series in Banach spaces.*; [Day 1944](https://doi.org/10.2307/1969275), *Uniform Convexity in Factor and Conjugate Spaces*; [Figiel 1976](https://doi.org/10.4064/sm-56-2-121-155), *On the moduli of convexity and smoothness*


### Strong Fréchet–Urysohn ($\alpha_4$) Property of Weakly Compact Sets and Dual Null Sequences

`PaperLib.Analysis.NormedSpace.WeakAlphaFour` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/NormedSpace/WeakAlphaFour.lean) · 6 public theorems · 0 definitions · 336 lines

This module develops Whitley's separable reduction for antitone sequences of subsets in real and complex normed spaces, deduces the strong Fréchet–Urysohn ($\alpha_4$) property for weakly compact sets (including simultaneous convergence of shifted norms), and establishes dual norm-attainment and existence of weak-$*$ null unit-sphere sequences in infinite-dimensional reflexive real normed spaces.

**Main declarations**

- `NormedSpace.exists_seq_inclusionInDoubleDualWeak_eq_of_antitone`: Whitley's separable reduction for an antitone sequence `S : ℕ → Set E`, selecting `u n ∈ S n` whose weak subsequential limits map to the prescribed weak-$*$ bidual cluster point.
- `NormedSpace.exists_seq_tendsto_toWeakSpace_of_antitone`: strong Fréchet–Urysohn ($\alpha_4$) property for weakly compact sets `X : Set E`.
- `NormedSpace.exists_seq_tendsto_toWeakSpace_and_norm`: simultaneous weak convergence and shifted norm convergence `(‖u n - o‖) → r` along an antitone sequence in a weakly compact set.
- `StrongDual.exists_norm_eq_one_apply_eq_one`: every norm-one continuous linear functional on a reflexive real normed space attains its norm at a unit vector.
- `StrongDual.exists_seq_norm_one_tendsto_zero`: every infinite-dimensional reflexive real normed space admits a weak-$*$ null sequence of unit functionals in `StrongDual ℝ E`.
- `StrongDual.not_exists_seq_norm_one_tendsto_zero_real`: sharpness witness showing infinite dimensionality cannot be dropped on `ℝ`.

**Literature-linked results**

- *theorem, close match* — Whitley's separable reduction for antitone sequences, strong Fréchet-Urysohn (α₄) property of weakly compact sets, and dual null-sequence extraction. (6 declarations; Whitley 1967; Eberlein 1947; Corson 1961)

**Sources**: [Fabian, Habala, Hájek et al. 2001](https://doi.org/10.1007/978-1-4757-3480-5), *Functional Analysis and Infinite-Dimensional Geometry*; [Diestel 1984](https://doi.org/10.1007/978-1-4612-5200-9), *Sequences and Series in Banach Spaces*; [Megginson 1998](https://doi.org/10.1007/978-1-4612-0603-3), *An Introduction to Banach Space Theory*; [Whitley 1967](https://doi.org/10.1007/bf01350091), *An elementary proof of the Eberlein-Šmulian theorem*; [Eberlein 1947](https://doi.org/10.1073/pnas.33.3.51), *Weak Compactness in Banach Spaces*; [Corson 1961](https://doi.org/10.1090/s0002-9947-1961-0132375-5), *The weak topology of a Banach space*


### The Krein–Šmulian Weak Compactness Theorem

`PaperLib.Analysis.NormedSpace.WeakCompactHull` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/NormedSpace/WeakCompactHull.lean) · 27 public theorems · 6 definitions · 704 lines

This module proves the Krein–Šmulian theorem on weak compactness of convex, closed convex, and closed absolutely convex hulls in real and complex Banach spaces, together with real-scalar invariance of the weak topology, weak compactness of balanced hulls, and the sharpness counterexample showing that completeness of the ambient normed space cannot be omitted.

**Main declarations**

- `NormedSpace.weakSpaceRealCLE`: canonical `ℝ`-linear homeomorphism `WeakSpace 𝕜 E ≃L[ℝ] WeakSpace ℝ E` identifying the `𝕜`-weak and `ℝ`-weak topologies.
- `NormedSpace.isCompact_toWeakSpace_iff_real`, `NormedSpace.isCompact_closure_toWeakSpace_iff_real`: real-scalar invariance of weak compactness and relative weak compactness.
- `NormedSpace.isCompact_toWeakSpace_balancedHull`, `NormedSpace.isCompact_closure_toWeakSpace_balancedHull`: preservation of weak compactness and relative weak compactness under `balancedHull 𝕜`.
- `NormedSpace.isCompact_closure_toWeakSpace_convexHull`, `NormedSpace.isCompact_toWeakSpace_closure_convexHull`, `NormedSpace.isCompact_closure_toWeakSpace_convexHull_of_isCompact`, `NormedSpace.isCompact_toWeakSpace_closure_convexHull_of_isCompact`: the Krein–Šmulian weak compactness theorem for `convexHull ℝ A` and `closure (convexHull ℝ A)`.
- `NormedSpace.isCompact_closure_toWeakSpace_absConvexHull`, `NormedSpace.isCompact_toWeakSpace_closedAbsConvexHull`, `NormedSpace.isCompact_closure_toWeakSpace_closedAbsConvexHull`, `NormedSpace.isCompact_toWeakSpace_closedAbsConvexHull_of_isCompact`: the Krein–Šmulian weak compactness theorem for `absConvexHull 𝕜 A` and `closedAbsConvexHull 𝕜 A`.
- `NormedSpace.finitelySupportedLpTwo`, `NormedSpace.harmonicBasisSeq`, `NormedSpace.harmonicBasisSet`, `NormedSpace.not_completeSpace_finitelySupportedLpTwo`, `NormedSpace.isCompact_harmonicBasisSet`, `NormedSpace.isCompact_toWeakSpace_harmonicBasisSet`, `NormedSpace.not_isCompact_closure_toWeakSpace_convexHull_harmonicBasisSet`: explicit incomplete normed space counterexample in `ℓ²(ℕ; ℝ)`.

**Literature-linked results**

- *theorem, exact match* — Krein-Šmulian theorem for convex, closed convex, and closed absolutely convex hulls in real and complex Banach spaces, plus incomplete-space sharpness. (27 declarations; Krein & Smulian 1940; Eberlein 1947; Whitley 1967)

**Sources**: [Megginson 1998](https://doi.org/10.1007/978-1-4612-0603-3), *An Introduction to Banach Space Theory*; [Conway 1985](https://doi.org/10.1007/978-1-4757-3828-5), *A Course in Functional Analysis*; [Diestel & Uhl 1977](https://doi.org/10.1090/surv/015), *Vector Measures*; [Krein & Smulian 1940](https://doi.org/10.2307/1968735), *On Regularly Convex Sets in the Space Conjugate to a Banach Space*; [Eberlein 1947](https://doi.org/10.1073/pnas.33.3.51), *Weak Compactness in Banach Spaces*; [Whitley 1967](https://doi.org/10.1007/bf01350091), *An elementary proof of the Eberlein-Šmulian theorem*


### Weakly Continuous Duality Mappings and Opial Inequalities

`PaperLib.Analysis.NormedSpace.WeakDualityMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/NormedSpace/WeakDualityMap.lean) · 58 public theorems · 7 definitions · 959 lines

This module develops single-valued duality mappings normalized by scalar gauge functions $\mu : \mathbb{R} \to \mathbb{R}$, Asplund's gauge-potential subgradient inequality, sequential weak-to-weak* continuity (`NormedSpace.IsWeakSeqContinuousDuality`), and spaces admitting a weakly continuous duality mapping (`NormedSpace.HasWeaklyContinuousDualityMap`), following Browder (1966), Opial (1967), Asplund (1967), Gossez--Lami Dozo (1972), and Bose (1978).

**Main declarations**

- `NormedSpace.IsGaugeFunction`, `NormedSpace.isGaugeFunction_def`, `NormedSpace.isGaugeFunction_iff`, `NormedSpace.isGaugeFunction_id`, `NormedSpace.isGaugeFunction_rpow_sub_one`: scalar gauge functions and standard power gauges.
- `NormedSpace.gaugePotential`, `NormedSpace.gaugePotential_def`, `NormedSpace.gaugePotential_zero`, `NormedSpace.IsGaugeFunction.mul_sub_le_gaugePotential_sub`, `NormedSpace.IsGaugeFunction.continuousOn_gaugePotential`, `NormedSpace.IsGaugeFunction.strictMonoOn_gaugePotential`: the gauge potential $\Phi_\mu(t) = \int_0^t \mu(s)\,\mathrm{d}s$ and its convexity/monotonicity calculus.
- `NormedSpace.IsGaugeDualityMap`, `NormedSpace.isGaugeDualityMap_def`, `NormedSpace.isGaugeDualityMap_iff`, `NormedSpace.isGaugeDualityMap_id_iff_forall_mem_dualitySet`, `NormedSpace.isGaugeDualityMap_rpow_sub_one_iff_forall_mem_dualitySetP`, `NormedSpace.IsGaugeDualityMap.apply_sub_le_gaugePotential_sub`: single-valued $\mu$-duality mappings, bridges to `TauCeti.dualitySet` and `NormedSpace.dualitySetP`, and Asplund's subgradient inequality.
- `NormedSpace.IsWeakSeqContinuousDuality`, `NormedSpace.isWeakSeqContinuousDuality_def`, `NormedSpace.isWeakSeqContinuousDuality_iff`, `NormedSpace.isWeakSeqContinuousDuality_iff_forall_apply`: sequential weak-to-weak* continuity of duality mappings.
- `NormedSpace.HasWeaklyContinuousDualityMap`, `NormedSpace.hasWeaklyContinuousDualityMap_iff`, `LinearIsometry.hasWeaklyContinuousDualityMap`, `Submodule.hasWeaklyContinuousDualityMap`, `LinearIsometryEquiv.hasWeaklyContinuousDualityMap_iff`: typeclass for spaces admitting a weakly continuous duality mapping and hereditary isometric transfer.
- `NormedSpace.HasWeaklyContinuousDualityMap.toHasOpial`, `NormedSpace.HasWeaklyContinuousDualityMap.liminf_sub_lt_liminf_sub`, `NormedSpace.HasWeaklyContinuousDualityMap.limsup_lt_limsup_add`, `NormedSpace.HasWeaklyContinuousDualityMap.limsup_sub_lt_limsup_sub`: Opial's theorem and the Gossez--Lami Dozo strict `limsup` inequality.
- `InnerProductSpace.toHasWeaklyContinuousDualityMap`, `NormedSpace.signedRpow`, `lp.signedPowerDualityMap`, `lp.signedPowerDualityMap_def`, `lp.hasWeaklyContinuousDualityMap`, `lp.instHasWeaklyContinuousDualityMap`, `NormedSpace.not_hasWeaklyContinuousDualityMap_lp_two_prod_real`: canonical Hilbert and $\ell^p(\iota; \mathbb{R})$ instances and negative separation witness.

**Literature-linked results**

- *theorem, exact match* — Asplund's gauge-potential subgradient inequality, Gossez-Lami Dozo Opial deduction from weakly sequentially continuous duality maps, and ℓᵖ verification. (58 declarations; Browder 1967; Gossez & Lami Dozo 1972; Reich 1979; Asplund 1967)

**Sources**: [Cioranescu 1990](https://doi.org/10.1007/978-94-009-2121-4), *Geometry of Banach Spaces, Duality Mappings and Nonlinear Problems*; [Goebel & Kirk 1990](https://doi.org/10.1017/cbo9780511526152), *Topics in Metric Fixed Point Theory*; [Chidume 2008](https://doi.org/10.1007/978-1-84882-190-3), *Geometric Properties of Banach Spaces and Nonlinear Iterations*; [Browder 1967](https://doi.org/10.1007/bf00251595), *Convergence of approximants to fixed points of nonexpansive nonlinear mappings in banach spaces*; [Gossez & Lami Dozo 1972](https://doi.org/10.2140/pjm.1972.40.565), *Some geometric properties related to the fixed point theory for nonexpansive mappings*; [Asplund 1967](https://doi.org/10.1090/s0002-9904-1967-11678-1), *Positivity of duality mappings*; [Reich 1979](https://doi.org/10.1016/0022-247x(79)90024-6), *Weak convergence theorems for nonexpansive mappings in Banach spaces*


### Krein–Krasnoselskii–Milman Inclination, Day's Weak-* Null Auerbach Systems, and Compact Uniformity

`PaperLib.Analysis.NormedSpace.WeakStarAuerbach` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/NormedSpace/WeakStarAuerbach.lean) · 14 public theorems · 2 definitions · 529 lines

This module develops three foundational results on subspaces, Auerbach biorthogonal systems, and weak-* null sequences in normed and seminormed spaces:

1. **Krein–Krasnoselskii–Milman inclination lemma** (`Submodule.exists_norm_eq_one_and_infDist_eq_one_of_rank_lt`, `Submodule.exists_norm_eq_one_and_strongDual_eq_one_of_rank_lt`): whenever `W` and `V` are subspaces of a normed space `E` over `ℝ` or `ℂ` with `W` finite-dimensional and `Module.rank 𝕜 W < Module.rank 𝕜 V`, there exist a unit vector `e ∈ V` at unit distance from `W` and a unit functional `f : StrongDual 𝕜 E` attaining `f e = 1` and vanishing on `W`.
2. **Day's weak-* null Auerbach system** (`NormedSpace.exists_isAuerbachSystem_and_tendsto_weakStar_zero`, `NormedSpace.not_exists_nat_isAuerbachSystem_of_finiteDimensional`): every infinite-dimensional separable normed space over `ℝ` or `ℂ` admits a countable Auerbach system `(eₙ, fₙ)` whose dual functionals converge weak-* to `0` (in particular yielding a unit weak-* null sequence and almost-biorthogonal systems), whereas finite-dimensional spaces admit no countable Auerbach system.
3. **Uniform convergence on compact subsets** (`NormedSpace.eventually_norm_apply_lt_of_isCompact_of_tendsto_weakStar_zero`, `NormedSpace.tendstoUniformlyOn_zero_of_isCompact_of_tendsto_weakStar_zero`, `NormedSpace.eventually_sSup_norm_apply_lt_of_isCompact_of_tendsto_weakStar_zero`): every norm-bounded weak-* null family of continuous linear functionals on a seminormed space over a nontrivially normed field converges uniformly to `0` on every compact subset.

**Main declarations**

- `Submodule.exists_norm_eq_one_and_infDist_eq_one_of_rank_lt`: unit vector in `V` at unit distance from a finite-dimensional subspace `W` of strictly smaller rank.
- `Submodule.exists_norm_eq_one_and_le_norm_sub_of_rank_lt`: lower-bound corollary `∀ w ∈ W, 1 ≤ ‖e - w‖`.
- `Submodule.exists_norm_eq_one_and_strongDual_eq_one_of_rank_lt`: unit vector in `V` and unit dual functional attaining `1` on `e` and annihilating `W`.
- `NormedSpace.exists_isAuerbachSystem_and_tendsto_weakStar_zero`: Day's construction of a weak-* null Auerbach system in any infinite-dimensional separable normed space over `ℝ` or `ℂ`.
- `NormedSpace.tendsto_toWeakDual_zero_iff`: equivalence between pointwise convergence to `0` and convergence to `0` in `WeakDual 𝕜 E`.
- `NormedSpace.exists_isAuerbachSystem_and_tendsto_toWeakDual_zero`: `WeakDual 𝕜 E` filter restatement of Day's theorem.
- `NormedSpace.exists_almostBiorthogonal_and_tendsto_weakStar_zero`: almost-biorthogonal weak-* null system corollary (`‖f m (e n)‖ < ε` for `m ≠ n`).
- `NormedSpace.not_exists_nat_isAuerbachSystem_of_finiteDimensional`: nonexistence of countable Auerbach systems in finite-dimensional spaces.
- `NormedSpace.eventually_norm_apply_lt_of_isCompact_of_tendsto_weakStar_zero`, `NormedSpace.tendstoUniformlyOn_zero_of_isCompact_of_tendsto_weakStar_zero`, `NormedSpace.eventually_sSup_norm_apply_lt_of_isCompact_of_tendsto_weakStar_zero`: uniform convergence of bounded weak-* null families on compact subsets.
- `NormedSpace.eventually_norm_apply_lt_of_isCompact_of_unit_weakStar_zero`, `NormedSpace.tendstoUniformlyOn_zero_of_isCompact_of_unit_weakStar_zero`, `NormedSpace.eventually_sSup_norm_apply_lt_of_isCompact_of_unit_weakStar_zero`: specializations for unit-norm weak-* null families.

**Literature-linked results**

- *theorem, exact match* — Krein-Krasnoselskii-Milman inclination lemma, existence of Day's weak*-null Auerbach biorthogonal systems, and compact-operator uniformity lemmas. (15 declarations; Day 1947; Mil'man 1970; Mil'man 1971; Bessaga & Pełczyński 1958)

**Sources**: [Megginson 1998](https://doi.org/10.1007/978-1-4612-0603-3), *An Introduction to Banach Space Theory*; [Singer 1970](https://doi.org/10.1007/978-3-642-51633-7), *Bases in Banach Spaces I*; [Diestel 1984](https://doi.org/10.1007/978-1-4612-5200-9), *Sequences and Series in Banach Spaces*; [Day 1947](https://doi.org/10.1090/s0002-9947-1947-0022686-9), *Polygons circumscribed about closed convex curves*; [Mil'man 1970](https://doi.org/10.1070/rm1970v025n03abeh003790), *Geometric theory of Banach spaces. Part I. The theory of basis and minimal systems*; [Mil'man 1971](https://doi.org/10.1070/rm1971v026n06abeh001273), *Geometric Theory of Banach Spaces. Part II. Geometry of the Unit Sphere*; [Bessaga & Pełczyński 1958](https://doi.org/10.4064/sm-17-2-151-164), *On bases and unconditional convergence of series in Banach spaces*


### Weak-Star Closed Subspaces of the Dual and Reflexivity

`PaperLib.Analysis.NormedSpace.WeakStarSubspace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/NormedSpace/WeakStarSubspace.lean) · 22 public theorems · 0 definitions · 502 lines

This module develops the characterization of reflexive Banach spaces over `𝕜 ∈ {ℝ, ℂ}` as precisely those normed spaces in which every norm-closed linear subspace of the continuous dual `StrongDual 𝕜 E` is weak-star closed in `WeakDual 𝕜 E`:

1. **Coarseness of the weak-star topology**: every weak-star closed (resp. weak-star open) subset of `WeakDual 𝕜 E` corresponds to a norm-closed (resp. norm-open) subset of `StrongDual 𝕜 E` (`NormedSpace.isClosed_of_isClosed_toWeakDual_image`, `NormedSpace.isOpen_of_isOpen_toWeakDual_image`).
2. **Reflexivity implies weak-star closedness**: when `Function.Surjective (inclusionInDoubleDual 𝕜 E)`, every norm-closed real-convex subset (in particular, every norm-closed `𝕜`-linear subspace) of `StrongDual 𝕜 E` has weak-star closed image in `WeakDual 𝕜 E`, proved via Hahn--Banach point-closed separation in `StrongDual 𝕜 E` (`NormedSpace.isClosed_toWeakDual_image_of_surjective_inclusionInDoubleDual`, `NormedSpace.isClosed_map_toWeakDual_of_surjective_inclusionInDoubleDual`).
3. **Hyperplane criterion for weak-star continuity**: if a continuous linear functional `Φ : StrongDual 𝕜 (StrongDual 𝕜 E)` has weak-star closed kernel in `WeakDual 𝕜 E`, then `Φ ∘ StrongDual.toWeakDual.symm` is weak-star continuous (`NormedSpace.continuous_toWeakDual_symm_of_isClosed_ker`).
4. **Characterization of reflexive Banach spaces**: combining the hyperplane criterion with the weak representation theorem `WeakDual.exists_forall_apply_eq_apply` yields the equivalence of `Function.Surjective (inclusionInDoubleDual 𝕜 E)` with weak-star closedness of all norm-closed dual subspaces (`NormedSpace.surjective_inclusionInDoubleDual_iff_forall_isClosed_toWeakDual`), and together with `TauCeti.completeSpace_of_surjective_inclusionInDoubleDual` yields `NormedSpace.reflexive_banach_iff_forall_isClosed_toWeakDual` without assuming completeness in advance.
5. **Concrete witnesses**: positive witnesses on `EuclideanSpace ℂ (Fin 2)` and `lp (fun _ : ℕ ↦ ℝ) 2`, and negative witnesses both on the complete non-reflexive space `lp (fun _ : ℕ ↦ ℝ) 1` and on the incomplete dense subspace `Submodule.span ℝ (Set.range (fun n : ℕ ↦ lp.single 2 n (1 : ℝ)))` of `ℓ²(ℕ; ℝ)`.

**Main declarations**

- `NormedSpace.isClosed_of_isClosed_toWeakDual_image`, `NormedSpace.isClosed_of_isClosed_map_toWeakDual`, `NormedSpace.isOpen_of_isOpen_toWeakDual_image`: weak-star closed (resp. open) sets are norm-closed (resp. norm-open).
- `NormedSpace.isClosed_toWeakDual_image_of_surjective_inclusionInDoubleDual_of_convex`: every norm-closed `ℝ`-convex set in `StrongDual 𝕜 E` is weak-star closed when `E` is reflexive.
- `NormedSpace.isClosed_toWeakDual_image_of_surjective_inclusionInDoubleDual`, `NormedSpace.isClosed_map_toWeakDual_of_surjective_inclusionInDoubleDual`, `NormedSpace.isClosed_toWeakDual_image_iff_of_surjective_inclusionInDoubleDual`, `NormedSpace.isClosed_map_toWeakDual_iff_of_surjective_inclusionInDoubleDual`: norm-closed and weak-star closed subspaces of `StrongDual 𝕜 E` coincide when `E` is reflexive.
- `NormedSpace.continuous_toWeakDual_symm_of_isClosed_ker`, `NormedSpace.continuous_toWeakDual_symm_of_isClosed_map_ker`: weak-star closedness of `ker Φ` implies weak-star continuity of `Φ ∘ StrongDual.toWeakDual.symm`.
- `NormedSpace.surjective_inclusionInDoubleDual_of_forall_isClosed_toWeakDual`, `NormedSpace.surjective_inclusionInDoubleDual_iff_forall_isClosed_toWeakDual`, `NormedSpace.surjective_inclusionInDoubleDual_iff_forall_isClosed_map_toWeakDual`, `NormedSpace.reflexive_banach_iff_forall_isClosed_toWeakDual`, `NormedSpace.reflexive_banach_iff_forall_isClosed_map_toWeakDual`: characterizations of reflexivity and reflexive Banach spaces by weak-star closedness of norm-closed dual subspaces.
- `NormedSpace.isClosed_toWeakDual_image_of_isClosed_euclidean_complex_fin_two`, `NormedSpace.isClosed_toWeakDual_image_of_isClosed_lp_two_nat`, `NormedSpace.exists_isClosed_not_isClosed_toWeakDual_lp_one_nat`, `NormedSpace.dense_span_lp_two_single`, `NormedSpace.ne_top_span_lp_two_single`, `NormedSpace.not_completeSpace_span_lp_two_single`, `NormedSpace.exists_isClosed_not_isClosed_toWeakDual_span_lp_two_single`: concrete positive and negative witnesses.

**Literature-linked results**

- *theorem, exact match* — Characterization of reflexive Banach spaces as precisely those normed spaces whose norm-closed dual subspaces are all weak-star closed. (22 declarations; Goldstine 1938; James 1957; Krein & Smulian 1940)

**Sources**: [Megginson 1998](https://doi.org/10.1007/978-1-4612-0603-3), *An Introduction to Banach Space Theory*; [Conway 1985](https://doi.org/10.1007/978-1-4757-3828-5), *A Course in Functional Analysis*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Goldstine 1938](https://doi.org/10.1215/s0012-7094-38-00410-7), *Weakly complete Banach spaces*; [James 1957](https://doi.org/10.2307/1970122), *Reflexivity and the Supremum of Linear Functionals*; [Krein & Smulian 1940](https://doi.org/10.2307/1968735), *On Regularly Convex Sets in the Space Conjugate to a Banach Space*


### Comparison of the Norm and Weak Topologies

`PaperLib.Analysis.NormedSpace.WeakTopology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/NormedSpace/WeakTopology.lean) · 30 public theorems · 1 definitions · 538 lines

This module develops the classical comparison between the norm topology and the weak topology `WeakSpace ℝ E` on a real normed space `E`, culminating in the finite-dimensionality characterization `NormedSpace.finiteDimensional_weakSpace_tfae`:

1. **Coarseness of the weak topology (`NormedSpace.isOpen_of_isOpen_toWeakSpace_image`, `NormedSpace.isClosed_of_isClosed_toWeakSpace_image`)**: on any real normed space `E`, every weakly open (resp. weakly closed) subset is norm-open (resp. norm-closed), and the norm topology is finer than the weak topology.
2. **Finite-dimensional coincidence (`NormedSpace.toWeakSpaceHomeomorph`)**: when `E` is finite-dimensional over `ℝ`, the canonical linear equivalence `toWeakSpace ℝ E : E ≃ₗ[ℝ] WeakSpace ℝ E` is a homeomorphism; in particular, the norm and weak topologies have the same open and closed sets, and `WeakSpace ℝ E` is metrizable and first-countable.
3. **Infinite-dimensional strictness**: when `¬ FiniteDimensional ℝ E`, every finite family of continuous linear functionals has a nontrivial common kernel (`NormedSpace.exists_ne_zero_mem_iInter_ker_of_not_finiteDimensional`), so every weak neighborhood of any point contains a full affine line (`NormedSpace.exists_line_subset_of_mem_nhds_toWeakSpace`) and has norm-unbounded preimage (`NormedSpace.not_isBounded_preimage_of_mem_nhds_toWeakSpace`). Consequently, no open norm ball is weakly open (`NormedSpace.not_isOpen_toWeakSpace_ball_of_not_finiteDimensional`), the weak topology is strictly coarser than the norm topology, and `(toWeakSpace ℝ E).symm` fails to be continuous.
4. **Failure of first-countability and metrizability in infinite dimensions**: using the finite-intersection kernel characterization `NormedSpace.mem_span_of_iInter_ker_subset_ker`, infinite-dimensionality of the strong dual `NormedSpace.not_finiteDimensional_strongDual_of_not_finiteDimensional`, and the Baire category theorem on the Banach space `StrongDual ℝ E`, we show that `WeakSpace ℝ E` is neither first-countable nor metrizable when `¬ FiniteDimensional ℝ E`.
5. **TFAE characterization and concrete witnesses**: we assemble the five-way equivalence `NormedSpace.finiteDimensional_weakSpace_tfae` and provide concrete finite- and infinite-dimensional witnesses on `EuclideanSpace ℝ (Fin 2)` and `lp (fun _ : ℕ ↦ ℝ) 2`.

**Main declarations**

- `NormedSpace.isOpen_of_isOpen_toWeakSpace_image`, `NormedSpace.isClosed_of_isClosed_toWeakSpace_image`: weakly open (resp. weakly closed) sets are norm-open (resp. norm-closed).
- `NormedSpace.continuous_toWeakSpace_symm_of_finiteDimensional`: continuity of `(toWeakSpace ℝ E).symm` for finite-dimensional real normed spaces.
- `NormedSpace.toWeakSpaceHomeomorph`: the canonical homeomorphism `E ≃ₜ WeakSpace ℝ E` when `FiniteDimensional ℝ E`.
- `NormedSpace.isOpen_toWeakSpace_image_iff_of_finiteDimensional`, `NormedSpace.isClosed_toWeakSpace_image_iff_of_finiteDimensional`: equality of open and closed sets in finite dimensions.
- `NormedSpace.metrizableSpace_weakSpace_of_finiteDimensional`, `NormedSpace.firstCountableTopology_weakSpace_of_finiteDimensional`: metrizability and first-countability of `WeakSpace ℝ E` in finite dimensions.
- `NormedSpace.exists_ne_zero_mem_iInter_ker_of_not_finiteDimensional`: nontrivial common kernel of finitely many continuous linear functionals on an infinite-dimensional space.
- `NormedSpace.exists_line_subset_of_mem_nhds_toWeakSpace`: every weak neighborhood of a point in an infinite-dimensional space contains a full affine line through that point.
- `NormedSpace.not_isBounded_preimage_of_mem_nhds_toWeakSpace`: every weak neighborhood in an infinite-dimensional space has unbounded preimage in `E`.
- `NormedSpace.not_isOpen_toWeakSpace_ball_of_not_finiteDimensional`, `NormedSpace.exists_isOpen_not_isOpen_toWeakSpace_of_not_finiteDimensional`, `NormedSpace.not_continuous_toWeakSpace_symm_of_not_finiteDimensional`: strict coarseness of the weak topology and discontinuity of `(toWeakSpace ℝ E).symm` in infinite dimensions.
- `NormedSpace.not_finiteDimensional_strongDual_of_not_finiteDimensional`: the strong dual of an infinite-dimensional real normed space is infinite-dimensional.
- `NormedSpace.mem_span_of_iInter_ker_subset_ker`: a continuous linear functional vanishing on the common kernel of finitely many continuous linear functionals lies in their linear span.
- `NormedSpace.not_firstCountableTopology_weakSpace_of_not_finiteDimensional`, `NormedSpace.not_metrizableSpace_weakSpace_of_not_finiteDimensional`: `WeakSpace ℝ E` is neither first-countable nor metrizable when `¬ FiniteDimensional ℝ E`.
- `NormedSpace.finiteDimensional_weakSpace_tfae`: five-way equivalence between finite dimensionality of `E`, continuity of `(toWeakSpace ℝ E).symm`, equality of norm-open and weakly-open sets, metrizability of `WeakSpace ℝ E`, and first-countability of `WeakSpace ℝ E`.
- `NormedSpace.continuous_toWeakSpace_symm_iff_finiteDimensional`, `NormedSpace.isOpen_toWeakSpace_image_iff_finiteDimensional`, `NormedSpace.metrizableSpace_weakSpace_iff_finiteDimensional`, `NormedSpace.firstCountableTopology_weakSpace_iff_finiteDimensional`: pairwise equivalence corollaries.
- `NormedSpace.metrizableSpace_weakSpace_euclidean_fin_two`, `NormedSpace.isOpen_toWeakSpace_ball_euclidean_fin_two`: positive witnesses on `EuclideanSpace ℝ (Fin 2)`.
- `NormedSpace.not_finiteDimensional_lp_two_nat`, `NormedSpace.not_metrizableSpace_weakSpace_lp_two_nat`, `NormedSpace.not_isOpen_toWeakSpace_unitBall_lp_two_nat`: negative witnesses on `lp (fun _ : ℕ ↦ ℝ) 2`.

**Literature-linked results**

- *theorem, exact match* — Coarseness of the weak topology relative to the norm topology and TFAE characterization of finite-dimensionality via coincidence of weak and norm topologies. (30 declarations; Mackey 1945; Mazur 1933)

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Conway 1985](https://doi.org/10.1007/978-1-4757-3828-5), *A Course in Functional Analysis*; [Megginson 1998](https://doi.org/10.1007/978-1-4612-0603-3), *An Introduction to Banach Space Theory*; [Mackey 1945](https://doi.org/10.1090/s0002-9947-1945-0012204-1), *On infinite-dimensional linear spaces*; [Mazur 1933](https://doi.org/10.4064/sm-4-1-70-84), *Über konvexe Mengen in linearen normierten Räumen*


