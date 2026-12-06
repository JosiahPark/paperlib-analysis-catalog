# Convex — UniformConvergence – WeakStarEpigraph

Area `PaperLib.Analysis.Convex` of DeepMind's PaperLib: 246 modules, 9,918 public theorems, 932 definitions. This file is part 5 of 5 (4 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `UniformConvergence` | 26 | Segmentwise Convexity, Dense-to-Uniform Convex Convergence, and Monotone Interval Convergence |
| `UniformConvexJensen` | 8 | First-Order and Jensen Inequalities for Uniformly Convex Functions |
| `WeakLogMajorization` | 36 | Weak Log-Majorization, Log-Majorization, and the Power-Mean Limit Criterion |
| `WeakStarEpigraph` | 43 | Weak-$*$ Epigraph Calculus, Closed Convex Hulls, and Recession Cones |

### Segmentwise Convexity, Dense-to-Uniform Convex Convergence, and Monotone Interval Convergence

`PaperLib.Analysis.Convex.UniformConvergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Convex/UniformConvergence.lean) · 26 public theorems · 1 definitions · 931 lines

Finite-dimensional Rockafellar convex convergence from dense subsets, segmentwise convexity on arbitrary (possibly non-convex) subsets, and dense-to-uniform Pólya–Dini convergence for monotone and antitone sequences on compact intervals:

1. **Segmentwise convexity on arbitrary subsets (`Convex.SegmentConvexOn`)**: a function `f : V → ℝ` is segmentwise convex on `s : Set V` when `f (a • x + b • y) ≤ a * f x + b * f y` holds for all `x, y ∈ s` and convex weights `a, b ≥ 0`, `a + b = 1` whose combination `a • x + b • y` lies in `s`. Unlike `ConvexOn`, `Convex.SegmentConvexOn` restricts to arbitrary subsets (`Convex.SegmentConvexOn.subset`) and is preserved by pointwise limits on `s` (`Convex.SegmentConvexOn.tendsto`), while coinciding with `ConvexOn ℝ s f` whenever `Convex ℝ s` (`Convex.segmentConvexOn_iff_convexOn`).
2. **Multivariate Rockafellar dense-to-uniform convergence**: if `f n : V → ℝ` are convex on an open convex set `E` in a finite-dimensional real normed space `V` and are pointwise bounded (or pointwise convergent) on a dense subset `D ⊆ E` (`E ⊆ closure D`), then around every `x₀ ∈ E` the sequence `f` is uniformly bounded and equi-Lipschitz on an open ball `Metric.ball x₀ r ⊆ E` (`ConvexOn.exists_ball_uniformBound_of_bdd_dense`, `ConvexOn.exists_ball_uniformBound_of_tendsto_dense`). Pointwise convergence on `D` therefore extends uniquely to pointwise convergence on all of `E` toward a continuous convex limit `g` (`ConvexOn.tendsto_of_tendsto_dense`), and upgrades via `FiniteDimConvergence` to uniform convergence on every compact subset `K ⊆ E` (`ConvexOn.tendstoUniformlyOn_of_isCompact`, `ConvexOn.tendstoLocallyUniformlyOn_of_tendsto_dense`).
3. **Dense-to-uniform convergence on compact intervals**: if `f n : ℝ → ℝ` are antitone (or monotone) on `[a, b]` (`a ≤ b`) and converge pointwise on a dense subset `S ⊆ [a, b]` containing both endpoints `a ∈ S` and `b ∈ S` to `g` continuous on `[a, b]`, then `f n → g` uniformly on `[a, b]` and `sSup ((fun y ↦ |f n y - g y|) '' Icc a b) → 0` (`AntitoneOn.tendstoUniformlyOn_Icc_of_dense`, `AntitoneOn.tendsto_sSup_abs_sub_Icc_of_dense`, `MonotoneOn.tendstoUniformlyOn_Icc_of_dense`, `MonotoneOn.tendsto_sSup_abs_sub_Icc_of_dense`).
4. **Planar witness and sharpness counterexamples**: quadratic-linear perturbations on `EuclideanSpace ℝ (Fin 2)` witness multivariate uniform convergence on compacta (`Convex.tendstoUniformlyOn_euclideanSpace_fin2_witness`); `(n + 1)⁻¹ * x ^ 2` on `ℝ` shows compactness cannot be dropped (`Convex.not_tendstoUniformlyOn_univ_inv_mul_sq_witness`); and `max 0 (1 - (n + 1) * x)` on `[0, 1]` with `S = Ioc 0 1` shows endpoint membership `a ∈ S` cannot be dropped (`Convex.not_tendstoUniformlyOn_Icc_missing_endpoint_witness`).

**Main declarations**

- Segmentwise convexity: `Convex.SegmentConvexOn`, `Convex.segmentConvexOn_def`, `Convex.segmentConvexOn_iff`, `ConvexOn.segmentConvexOn`, `Convex.SegmentConvexOn.convexOn`, `Convex.segmentConvexOn_iff_convexOn`, `Convex.SegmentConvexOn.subset`, `Convex.SegmentConvexOn.congr`, `Convex.segmentConvexOn_const`, `Convex.SegmentConvexOn.add`, `Convex.SegmentConvexOn.smul`, `Convex.SegmentConvexOn.sup`, `Convex.SegmentConvexOn.of_eventually_tendsto`, `Convex.SegmentConvexOn.tendsto`
- Rockafellar convex convergence: `Convex.ball_subset_convexHull_of_dist_lt`, `ConvexOn.exists_ball_uniformBound_of_bdd_dense`, `ConvexOn.exists_ball_uniformBound_of_tendsto_dense`, `ConvexOn.tendsto_of_tendsto_dense`, `ConvexOn.tendstoUniformlyOn_of_isCompact`, `ConvexOn.tendstoLocallyUniformlyOn_of_tendsto_dense`
- Dense interval convergence: `MonotoneOn.tendstoUniformlyOn_Icc_of_dense`, `MonotoneOn.tendsto_sSup_abs_sub_Icc_of_dense`, `AntitoneOn.tendstoUniformlyOn_Icc_of_dense`, `AntitoneOn.tendsto_sSup_abs_sub_Icc_of_dense`
- Witnesses and counterexamples: `Convex.tendstoUniformlyOn_euclideanSpace_fin2_witness`, `Convex.not_tendstoUniformlyOn_univ_inv_mul_sq_witness`, `Convex.not_tendstoUniformlyOn_Icc_missing_endpoint_witness`

**Sources**: [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Rockafellar 1966](https://doi.org/10.1090/s0002-9947-1966-0192318-x), *Level Sets and Continuity of Conjugate Convex Functions*; [Hiriart-Urruty & Lemaréchal 1993](https://doi.org/10.1007/978-3-662-02796-7), *Convex Analysis and Minimization Algorithms I*


### First-Order and Jensen Inequalities for Uniformly Convex Functions

`PaperLib.Analysis.Convex.UniformConvexJensen` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Convex/UniformConvexJensen.lean) · 8 public theorems · 0 definitions · 436 lines

This module develops first-order supporting hyperplane bounds and discrete Jensen-type modulus inequalities for uniformly convex functions (`UniformConvexOn`) on normed spaces and ordered real intervals:

1. **Zero-displacement modulus bound**: `Convex.UniformConvexOn.nonpos_zero` and `Convex.UniformConvexOn.eq_zero_of_nonneg`.
2. **First-order derivative and Fréchet derivative lower bounds**: `Convex.UniformConvexOn.add_fderiv_add_le` and `Convex.UniformConvexOn.add_deriv_mul_add_le`, showing that for a uniformly convex function `f` on a convex set `s`, any derivative at `x ∈ s` satisfies `f x + f' (y - x) + φ ‖y - x‖ ≤ f y` for all `y ∈ s`.
3. **Discrete Jensen inequality with modulus remainder**: `Convex.UniformConvexOn.sum_mul_modulus_le` and `Convex.UniformConvexOn.sum_mul_modulus_real_le`, bounding `∑ i ∈ t, w i * φ ‖x i - ∑ j ∈ t, w j • x j‖` from above by the Jensen functional `∑ i ∈ t, w i * f (x i) - f (∑ i ∈ t, w i • x i)`.
4. **Sayyari's adjacent-difference Jensen bound**: `Convex.UniformConvexOn.adjacent_modulus_sum_le` and `Convex.UniformConvexOn.adjacent_modulus_sum_le_of_perm` for monotone moduli on real intervals.

**Main declarations**

- `Convex.UniformConvexOn.nonpos_zero`, `Convex.UniformConvexOn.eq_zero_of_nonneg`
- `Convex.UniformConvexOn.add_fderiv_add_le`, `Convex.UniformConvexOn.add_deriv_mul_add_le`
- `Convex.UniformConvexOn.sum_mul_modulus_le`, `Convex.UniformConvexOn.sum_mul_modulus_real_le`
- `Convex.UniformConvexOn.adjacent_modulus_sum_le`, `Convex.UniformConvexOn.adjacent_modulus_sum_le_of_perm`

**Sources**: [Zălinescu 2002](https://doi.org/10.1142/5021), *Convex Analysis in General Vector Spaces*; [Niculescu & Persson 2018](https://doi.org/10.1007/978-3-319-78337-6), *Convex Functions and Their Applications*; [Zălinescu 1983](https://doi.org/10.1016/0022-247x(83)90112-9), *On uniformly convex functions*; [Jensen 1906](https://doi.org/10.1007/bf02418571), *Sur les fonctions convexes et les inégalités entre les valeurs moyennes*; [Vial 1983](https://doi.org/10.1287/moor.8.2.231), *Strong and Weak Convexity of Sets and Functions*


### Weak Log-Majorization, Log-Majorization, and the Power-Mean Limit Criterion

`PaperLib.Analysis.Convex.WeakLogMajorization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Convex/WeakLogMajorization.lean) · 36 public theorems · 3 definitions · 545 lines

Building on `PaperLib.Analysis.Convex.Majorization`, this module develops unsorted weak log-majorization $x \prec_{w\,\log} y$ (`Convex.WeaklyLogSubmajorizedBy`) and log-majorization $x \prec_{\log} y$ (`Convex.LogMajorizedBy`) on finite positive real tuples `Fin n → ℝ`:

1. **Prefix products (`Convex.prefixProd`)**: recurrence, full-product evaluation, monotonicity on nonnegative tuples, permutation invariance, and logarithmic correspondence with `TauCeti.prefixSum`.
2. **Unsorted weak log-majorization and log-majorization**: definitions, `@[simp, grind =]` characterizations, reflexivity, transitivity, permutation invariance, coordinatewise monotonicity, logarithmic equivalence with `WeaklySubmajorizedBy` and `MajorizedBy`, nonnegative real power preservation, and the softplus product inequality `∏ i, (1 + x i ^ p) ≤ ∏ i, (1 + y i ^ p)`.
3. **Power-mean limit bridge**: `Convex.tendsto_powerMean_zero_right` and the limit theorems `Convex.WeaklyLogSubmajorizedBy.of_forall_rpow_weaklySubmajorizedBy` and `Convex.WeaklyLogSubmajorizedBy.of_forall_Ioo_weaklySubmajorizedBy`.
4. **Separation witnesses**: `Fin 2` witnesses separating `WeaklyLogSubmajorizedBy` from `LogMajorizedBy` and from `WeaklySubmajorizedBy`.

**Main declarations**

- `Convex.prefixProd`, `Convex.prefixProd_def`, `Convex.prefixProd_zero`, `Convex.prefixProd_succ`, `Convex.prefixProd_of_le`, `Convex.log_prefixProd`.
- `Convex.WeaklyLogSubmajorizedBy`, `Convex.weaklyLogSubmajorizedBy_def`, `Convex.weaklyLogSubmajorizedBy_iff`, `Convex.LogMajorizedBy`, `Convex.logMajorizedBy_def`, `Convex.logMajorizedBy_iff`.
- `Convex.weaklyLogSubmajorizedBy_iff_weaklySubmajorizedBy_log`, `Convex.logMajorizedBy_iff_majorizedBy_log`, `Convex.WeaklyLogSubmajorizedBy.weaklySubmajorizedBy`, `Convex.WeaklyLogSubmajorizedBy.rpow_of_nonneg`, `Convex.WeaklyLogSubmajorizedBy.prod_one_add_rpow_le`, `TauCeti.MajorizedBy.rpow_neg_weaklySubmajorizedBy`, `Convex.WeaklyLogSubmajorizedBy.inv_of_majorizedBy`, `TauCeti.WeaklySubmajorizedBy.rpow_of_one_le`, `Convex.tendsto_powerMean_zero_right`, `Convex.WeaklyLogSubmajorizedBy.of_forall_rpow_weaklySubmajorizedBy`, `Convex.WeaklyLogSubmajorizedBy.of_forall_Ioo_weaklySubmajorizedBy`.
- `Convex.exists_weaklyLogSubmajorizedBy_not_logMajorizedBy`, `Convex.exists_weaklySubmajorizedBy_not_weaklyLogSubmajorizedBy`.

**Sources**: [Marshall, Olkin & Arnold 2010](https://doi.org/10.1007/978-0-387-68276-1), *Inequalities: Theory of Majorization and Its Applications*; [Bhatia 1997](https://doi.org/10.1007/978-1-4612-0653-8), *Matrix Analysis*; [Furuta 1995](https://doi.org/10.1016/0024-3795(93)00203-c), *Extension of the furuta inequality and Ando-Hiai log-majorization*; [Bhatia 2009](https://doi.org/10.1515/9781400827787), *Positive Definite Matrices*; [Pečarić, Proschan & Tong 1992](https://doi.org/10.1016/s0076-5392(08)x6162-4), *Convex Functions, Partial Orderings, and Statistical Applications*


### Weak-$*$ Epigraph Calculus, Closed Convex Hulls, and Recession Cones

`PaperLib.Analysis.Convex.WeakStarEpigraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Convex/WeakStarEpigraph.lean) · 43 public theorems · 1 definitions · 1,458 lines

Weak-$*$ convex duality and epigraphical calculus on real locally convex topological vector spaces `E` paired with their weak-$*$ dual `WeakDual ℝ E`:

- **Canonical weak-$*$ dual pairing (`TauCeti.weakDualPairing`)**: links `E` and `WeakDual ℝ E` compatibly with `(topDualPairing ℝ E).flip`, transferring Fenchel–Moreau biconjugation (on both `E` and `WeakDual ℝ E`), Moreau–Rockafellar subdifferential and infimal-convolution exactness, and support-function duality for `TauCeti.recessionFun`.
- **Closure arithmetic, closed convex hull bipolarity, and recession cones**: topological-group sum closure `closure (closure D + S) = closure (D + S)`, the Hahn–Banach half-space representation of `closure (convexHull ℝ D)` via `δ_D⋆` on locally convex spaces (including `WeakDual ℝ E` and `WeakDual ℝ E × ℝ`), intersection and ray formulas for `Set.recessionCone`, and the sublevel recession-cone identity `[h^∞ ≤ 0] = [h ≤ r]^∞`.
- **Epigraph conjugate calculus**: exact three-branch formulas for `δ_{epi g}⋆` and `δ_{epi h⋆}⋆`, the weak-$*$ closure rule `epi (g + h)⋆ = closure (epi g⋆ + epi h⋆)` for proper convex lsc functionals meeting at a common effective-domain point, exact epigraph addition under Rockafellar's local upper-boundedness or finite continuity qualification, and the pointwise supremum formula `epi (⨆ i, h i)⋆ = closure (convexHull ℝ (⋃ i, epi (h i)⋆))`.
- **Witnesses**: concrete non-vacuity and sharpness witnesses on `ℝ` and `ℝ × ℝ` demonstrating exact epigraph addition, failure of epigraph closure when effective domains are disjoint, and failure of closedness without local upper-boundedness (`negSqrtRay` + `erealIndicator (Iic 0)`).

**Main declarations**

- `TauCeti.weakDualPairing`, `TauCeti.weakDualPairing_def`, `TauCeti.weakDualPairing_apply`, `TauCeti.weakDualPairing_flip_apply`, `TauCeti.fenchelConjugate_weakDualPairing_flip`, `TauCeti.fenchelConjugate_weakDualPairing_flip_toWeakDual`, `TauCeti.mem_subdifferential_weakDualPairing_flip_iff`, `TauCeti.fenchelConjugate_flip_fenchelConjugate_weakDualPairing_eq`, `TauCeti.fenchelConjugate_flip_fenchelConjugate_weakDual_eq`, `TauCeti.subdifferential_add_eq_weakDualPairing`, `TauCeti.exists_isExactInfimalConvAt_fenchelConjugate_add_weakDualPairing`.
- `TauCeti.closure_closure_add`, `TauCeti.closure_add_closure`, `TauCeti.closure_convexHull_eq_setOf_le_fenchelConjugate_erealIndicator`, `TauCeti.closure_convexHull_eq_setOf_le_weakDual`, `TauCeti.closure_convexHull_weakDual_eq_setOf_le`, `TauCeti.closure_convexHull_weakDual_prod_eq_setOf_le`.
- `TauCeti.mem_recessionCone_iff_mem_ray_of_isClosed`, `TauCeti.recessionCone_iInter`, `TauCeti.recessionFun_eq_sSup_weakDual`, `TauCeti.recessionFun_eq_fenchelConjugate_erealIndicator_dom`, `TauCeti.sublevel_zero_recessionFun_eq_negPolar`, `TauCeti.recessionCone_sublevel_eq`.
- `TauCeti.isClosed_epigraph_of_lowerSemicontinuous`, `TauCeti.isClosed_epigraph_fenchelConjugate_weakDual`, `TauCeti.fenchelConjugate_coe_mul_of_pos`, `TauCeti.epigraph_fenchelConjugate_coe_mul_of_pos`, `TauCeti.subdifferential_coe_mul_of_pos`, `TauCeti.fenchelConjugate_erealIndicator_epigraph_of_neg`, `TauCeti.fenchelConjugate_erealIndicator_epigraph_of_zero`, `TauCeti.fenchelConjugate_erealIndicator_epigraph_of_pos`, `TauCeti.fenchelConjugate_erealIndicator_epigraph_fenchelConjugate_of_neg`, `TauCeti.fenchelConjugate_erealIndicator_epigraph_fenchelConjugate_of_zero`, `TauCeti.fenchelConjugate_erealIndicator_epigraph_fenchelConjugate_of_pos`, `TauCeti.fenchelConjugate_erealIndicator_epigraph_fenchelConjugate_eq_recessionFun`.
- `TauCeti.epigraph_fenchelConjugate_add_eq_closure`, `TauCeti.epigraph_fenchelConjugate_add_eq_add_of_bddAbove_nhds`, `TauCeti.epigraph_fenchelConjugate_add_eq_add_of_continuousAt`, `TauCeti.isClosed_epigraph_fenchelConjugate_add_of_bddAbove_nhds`, `TauCeti.epigraph_fenchelConjugate_iSup_eq_closure_convexHull`.
- `TauCeti.exists_weakDual_epigraph_add_closed_eq`, `TauCeti.exists_weakDual_epigraph_add_not_eq_closure_of_disjoint_dom`, `TauCeti.exists_weakDual_epigraph_add_not_isClosed_without_qual`.

**Sources**: [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Zălinescu 2002](https://doi.org/10.1142/5021), *Convex Analysis in General Vector Spaces*; [Rockafellar 1966](https://doi.org/10.1090/s0002-9947-1966-0192318-x), *Level Sets and Continuity of Conjugate Convex Functions*; [Attouch & Brézis 1986](https://doi.org/10.1016/s0924-6509(09)70252-1), *Duality for the Sum of Convex Functions in General Banach Spaces*; [Ekeland & Témam 1976](https://doi.org/10.1016/c2009-0-19672-1), *Convex Analysis and Variational Problems*


