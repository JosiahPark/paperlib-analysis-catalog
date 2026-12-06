# Infratype

Area `PaperLib.Analysis.Infratype` of DeepMind's PaperLib: 8 modules, 184 public theorems, 29 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ApproximationEmbedding` | 27 | Metric Approximation Property of `C(K, 𝕜)` and Banach–Alaoglu Isometric Embedding |
| `BConvex` | 20 | Pisier's B-Convexity Equivalence, Finite-Codimensional Permanence, and Mazur `ε`-Orthogonality |
| `Basic` | 66 | Minimum Sign-Sum Norms, Pisier Infratype, B-Convexity, and Artstein--Kadets Convexification |
| `RiemannStarConvex` | 2 | Star-Shapedness and Nonemptiness of Riemann Sum Limit Sets in Separable Banach Spaces |
| `RiemannSumConvexity` | 2 | Convexity of Riemann Sum Limit Sets |
| `RiemannSumLimit` | 28 | Sharp Kadets–Shevchenko Selection and Riemann Sum Limit Sets |
| `RiemannSumSelection` | 21 | Inductive Measurable Partition Selection for Bounded Vector-Valued Functions |
| `Selection` | 18 | Kadets' Convex-Hull Sign-Cancellation Selection Theorem and $\ell^1$ Sharpness |

### Metric Approximation Property of `C(K, 𝕜)` and Banach–Alaoglu Isometric Embedding

`PaperLib.Analysis.Infratype.ApproximationEmbedding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Infratype/ApproximationEmbedding.lean) · 27 public theorems · 3 definitions · 431 lines

For every compact topological space `K` (without assuming Hausdorff separation) and scalar field `𝕜` satisfying `RCLike 𝕜`, the Banach space `C(K, 𝕜)` of continuous scalar-valued functions with the supremum norm satisfies the metric approximation property (and hence the bounded and plain approximation properties). Combining this with the Banach–Alaoglu compactness of the weak-star closed dual unit ball and the Hahn–Banach norming functional theorem embeds every normed `𝕜`-vector space `E` linearly and isometrically into a Banach space `C(WeakDual.closedUnitBall 𝕜 E, 𝕜)` enjoying the metric approximation property.

**Main declarations**

- `ContinuousMap.partitionOfUnityCLM`: contractive finite-rank interpolation operator on `C(K, 𝕜)` associated to `s : Finset K` and `ρ : PartitionOfUnity s K`.
- `ContinuousMap.norm_partitionOfUnityCLM_le_one`, `ContinuousMap.hasFiniteRange_partitionOfUnityCLM`, `ContinuousMap.finrank_range_partitionOfUnityCLM_le`: operator-norm bound `≤ 1` and finite-rank bounds for `ContinuousMap.partitionOfUnityCLM`.
- `TauCeti.hasMetricApproximationProperty_continuousMap`, `TauCeti.hasBoundedApproximationProperty_continuousMap`, `TauCeti.hasApproximationProperty_continuousMap`: metric, bounded, and plain approximation properties of `C(K, 𝕜)`.
- `WeakDual.closedUnitBall`, `WeakDual.isCompact_closedUnitBall`, `WeakDual.instCompactSpaceClosedUnitBall`: weak-star closed unit ball of `WeakDual 𝕜 E` and its Banach–Alaoglu compactness.
- `WeakDual.evalClosedUnitBallₗᵢ`: canonical `𝕜`-linear isometric embedding `E →ₗᵢ[𝕜] C(WeakDual.closedUnitBall 𝕜 E, 𝕜)`.
- `TauCeti.hasMetricApproximationProperty_continuousMap_closedUnitBall`, `TauCeti.hasApproximationProperty_continuousMap_closedUnitBall`, `TauCeti.exists_linearIsometry_hasMetricApproximationProperty`: universal linear isometric embedding of any normed `𝕜`-vector space into a complete normed space with the metric approximation property.
- `TauCeti.not_finiteDimensional_continuousMap_unitInterval_real`, `TauCeti.hasMetricApproximationProperty_continuousMap_unitInterval_real`, `TauCeti.hasApproximationProperty_continuousMap_unitInterval_real`, `TauCeti.not_finiteDimensional_lp_one_real`, `TauCeti.hasMetricApproximationProperty_lp_one_real`, `TauCeti.hasApproximationProperty_lp_one_real`, `TauCeti.hasMetricApproximationProperty_continuousMap_closedUnitBall_lp_one_real`: infinite-dimensional witnesses on `C(unitInterval, ℝ)` and `lp (fun _ : ℕ ↦ ℝ) 1`.

**Sources**: [Lindenstrauss & Tzafriri 1977](https://doi.org/10.1007/978-3-642-66557-8), *Classical Banach Spaces I*; [Grothendieck 1955](https://doi.org/10.1090/memo/0016), *Produits tensoriels topologiques et espaces nucléaires*; [Enflo 1973](https://doi.org/10.1007/bf02392270), *A counterexample to the approximation problem in Banach spaces*; [Figiel & Johnson 1973](https://doi.org/10.1090/s0002-9939-1973-0341032-5), *The approximation property does not imply the bounded approximation property*; [Szarek 1987](https://doi.org/10.1007/bf02392555), *A Banach space without a basis which has the bounded approximation property*


### Pisier's B-Convexity Equivalence, Finite-Codimensional Permanence, and Mazur `ε`-Orthogonality

`PaperLib.Analysis.Infratype.BConvex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Infratype/BConvex.lean) · 20 public theorems · 2 definitions · 727 lines

This module establishes Pisier's characterization of B-convex normed spaces, permanence of B-convexity and nontrivial Pisier infratype across subspaces of finite codimension, Mazur's theory of `ε`-orthogonal subspaces, inductive extraction of finite-dimensional `ℓ¹`-block subspaces in non-B-convex spaces, and concrete infinite-dimensional witnesses on `ℓ²(ℕ, ℝ)` and `ℓ¹(ℕ, ℝ)`:

1. **Pisier's B-convexity theorem (`PaperLib.Infratype.isBConvex_iff_hasNontrivialInfratype`, `PaperLib.Infratype.hasNontrivialInfratype_iff_exists_nontrivial_type`)**: equivalence over `ℝ` or `ℂ` between B-convexity (`¬ TauCeti.FinitelyRepresentable 𝕜 (lp (fun _ : ℕ ↦ 𝕜) 1) E`), existence of a nontrivial Rademacher type `p ∈ (1, 2]`, and existence of a nontrivial Pisier infratype `p > 1` (building on `PaperLib.Infratype.isBConvex_iff_exists_hasType`).
2. **Finite-codimensional permanence (`PaperLib.Infratype.isBConvex_submodule_iff_of_finiteDimensional_quotient`, `PaperLib.Infratype.hasNontrivialInfratype_submodule_iff_of_finiteDimensional_quotient`)**: for any (not necessarily closed) `𝕜`-submodule `G ≤ E` with `FiniteDimensional 𝕜 (E ⧸ G)` (without assuming completeness of `E`), `G` is B-convex if and only if `E` is B-convex, via norm-closure transfer to `M = G.topologicalClosure` and topological splitting `E ≃L[𝕜] M × (E ⧸ M)`.
3. **Mazur `ε`-orthogonality (`PaperLib.Submodule.IsEpsOrthogonal`, `PaperLib.Submodule.IsEpsOrthogonal.inf_eq_bot`, `PaperLib.Submodule.IsEpsOrthogonal.quasiSymm`, `PaperLib.Submodule.exists_isEpsOrthogonal_of_finiteDimensional`)**: definition and monotonicity of `ε`-orthogonality `(1 - ε) * ‖y‖ ≤ ‖y + z‖` (`y ∈ Y`, `z ∈ Z`), trivial intersection `Z ⊓ Y = ⊥` for `ε < 1`, quantitative quasi-symmetry with parameter `1 / (2 - ε)`, and Mazur's Hahn–Banach sphere-covering construction of a finite-codimensional `ε`-orthogonal subspace `G ≤ Z` to any finite-dimensional subspace `Y`.
4. **Inductive `ℓ¹`-block subspace extraction and infinite-dimensional witnesses (`PaperLib.Infratype.exists_lp_one_block_subspaces_of_not_isBConvex`, `PaperLib.Infratype.exists_lp_one_block_subspaces_of_not_hasNontrivialInfratype`, `PaperLib.Infratype.isBConvex_lp_two_real`, `PaperLib.Infratype.exists_lp_one_block_subspaces_lp_one_real`)**: recursive construction of nested finite-codimensional subspaces `G_seq` and `PiLp 1`-isomorphic block subspaces `E_seq k ≤ G_seq k` of prescribed dimensions `d k` at Banach–Mazur distance `< 2` with `G_seq (k + 1)` `ε`-orthogonal to `⨆ i ≤ k, E_seq i`, instantiated on infinite-dimensional `lp (fun _ : ℕ ↦ ℝ) 1` alongside the positive infinite-dimensional witness `lp (fun _ : ℕ ↦ ℝ) 2`.

**Main definitions**

- `PaperLib.Submodule.IsEpsOrthogonal`.

**Main results**

- `PaperLib.Infratype.isBConvex_iff_hasNontrivialInfratype`, `PaperLib.Infratype.hasNontrivialInfratype_iff_exists_nontrivial_type`.
- `PaperLib.Infratype.isBConvex_submodule_iff_of_finiteDimensional_quotient`, `PaperLib.Infratype.hasNontrivialInfratype_submodule_iff_of_finiteDimensional_quotient`.
- `PaperLib.Submodule.isEpsOrthogonal_def`, `PaperLib.Submodule.isEpsOrthogonal_iff`, `PaperLib.Submodule.IsEpsOrthogonal.mono_left`, `PaperLib.Submodule.IsEpsOrthogonal.mono_right`, `PaperLib.Submodule.IsEpsOrthogonal.mono_eps`, `PaperLib.Submodule.IsEpsOrthogonal.inf_eq_bot`, `PaperLib.Submodule.IsEpsOrthogonal.div_mul_norm_le_norm_add`, `PaperLib.Submodule.IsEpsOrthogonal.quasiSymm`, `PaperLib.Submodule.exists_isEpsOrthogonal_of_finiteDimensional`.
- `PaperLib.Infratype.exists_lp_one_block_subspaces_of_not_isBConvex`, `PaperLib.Infratype.exists_lp_one_block_subspaces_of_not_hasNontrivialInfratype`, `PaperLib.Infratype.not_finiteDimensional_lp`, `PaperLib.Infratype.not_finiteDimensional_lp_two_real`, `PaperLib.Infratype.hasInfratypeWith_two_lp_two_real`, `PaperLib.Infratype.isBConvex_lp_two_real`, `PaperLib.Infratype.exists_lp_one_block_subspaces_lp_one_real`.

**Sources**: [Lindenstrauss & Tzafriri 1979](https://doi.org/10.1007/978-3-662-35347-9), *Classical Banach Spaces II*; [Pisier 1975](https://doi.org/10.1007/bf02760337), *Martingales with values in uniformly convex spaces*; [Maurey & Pisier 1976](https://doi.org/10.4064/sm-58-1-45-90), *Séries de variables aléatoires vectorielles indépendantes et propriétés géométriques des espaces de Banach*; [Giesy 1966](https://doi.org/10.1090/s0002-9947-1966-0205031-7), *On a convexity condition in normed linear spaces*; [Beck 1962](https://doi.org/10.1090/s0002-9939-1962-0133857-9), *A convexity condition in Banach spaces and the strong law of large numbers*


### Minimum Sign-Sum Norms, Pisier Infratype, B-Convexity, and Artstein--Kadets Convexification

`PaperLib.Analysis.Infratype.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Infratype/Basic.lean) · 66 public theorems · 6 definitions · 1,456 lines

This module develops Pisier's notion of infratype and Beck's notion of B-convexity for normed spaces, together with their fundamental permanence properties, Rademacher-type equivalences, quantitative $\ell^1_n$ obstructions, concrete sequence-space witnesses, and the Artstein--Kadets / Maurey convexification bound:

1. **Minimum Rademacher sign-sum norm (`PaperLib.Infratype.minSignSumNorm`)**: minimum of `‖∑ i, ε i • x i‖` over all sign choices `ε : ι → ℤˣ` on any finite index type `ι`, attainment, reindexing invariance, and comparison with the Rademacher second moment and the $\ell^1$ sum of norms.
2. **Pisier infratype and B-convexity (`PaperLib.Infratype.HasInfratypeWith`, `PaperLib.Infratype.HasInfratype`, `PaperLib.Infratype.HasNontrivialInfratype`, `PaperLib.Infratype.IsBConvex`)**: infratype `p` with positive constant `C`, existence of an infratype constant, nontrivial infratype (`p > 1`), and B-convexity as non-finite-representability of `lp (fun _ : ℕ ↦ 𝕜) 1`, along with Beck's geometric cancellation characterization over `ℝ`.
3. **Permanence, Rademacher-type equivalence, and $\ell^1$ obstruction**: trivial infratype `1` with constant `1`, monotonicity in constant and exponent, invariance along linear isometries and topological linear equivalences, equivalence of B-convexity with nontrivial Rademacher type `1 < p ≤ 2` and `1 < typeIndex E`, the quantitative distortion bound `(1 - ε) * n ≤ C * (1 + ε) * n ^ (1 / p)` for `PiLp 1 (fun _ : Fin n ↦ 𝕜)` embeddings, and witnesses on `ℝ`, `lp _ r` (`1 < r ≤ 2`), `lp _ 1`, and `lp _ ∞`.
4. **Artstein--Kadets / Maurey convexification bound**: quantitative $O(r n^{-(1 - 1 / p)})$ Hausdorff-distance decay between Minkowski averages and convexified averages in type-`p` and B-convex normed spaces, together with a non-decaying sharpness counterexample on `lp _ 1`.

**Main definitions**

- `PaperLib.Infratype.minSignSumNorm`, `PaperLib.Infratype.HasInfratypeWith`, `PaperLib.Infratype.HasInfratype`, `PaperLib.Infratype.HasNontrivialInfratype`, `PaperLib.Infratype.IsBConvex`.

**Main results**

- `PaperLib.Infratype.minSignSumNorm_def`, `PaperLib.Infratype.exists_units_norm_sum_eq_minSignSumNorm`, `PaperLib.Infratype.minSignSumNorm_le_norm_sum`, `PaperLib.Infratype.le_minSignSumNorm_iff`, `PaperLib.Infratype.minSignSumNorm_nonneg`, `PaperLib.Infratype.minSignSumNorm_zero`, `PaperLib.Infratype.minSignSumNorm_of_isEmpty`, `PaperLib.Infratype.minSignSumNorm_comp_equiv`, `PaperLib.Infratype.minSignSumNorm_le_rademacherSecondMoment`, `PaperLib.Infratype.minSignSumNorm_le_sum_norm`.
- `PaperLib.Infratype.hasInfratypeWith_def`, `PaperLib.Infratype.hasInfratypeWith_iff`, `PaperLib.Infratype.hasInfratype_def`, `PaperLib.Infratype.hasInfratype_iff`, `PaperLib.Infratype.hasNontrivialInfratype_def`, `PaperLib.Infratype.hasNontrivialInfratype_iff`, `PaperLib.Infratype.isBConvex_def`, `PaperLib.Infratype.isBConvex_iff`, `PaperLib.Infratype.HasInfratypeWith.pos`, `PaperLib.Infratype.HasInfratypeWith.hasInfratype`, `PaperLib.Infratype.HasInfratypeWith.minSignSumNorm_le`, `PaperLib.Infratype.HasInfratypeWith.exists_units_norm_sum_le`, `PaperLib.Infratype.hasInfratypeWith_one`, `PaperLib.Infratype.hasInfratype_one`, `PaperLib.Infratype.HasInfratypeWith.mono_const`, `PaperLib.Infratype.HasInfratypeWith.mono_exponent`, `PaperLib.Infratype.HasInfratype.mono_exponent`.
- `PaperLib.Infratype.HasInfratypeWith.of_linearIsometry`, `PaperLib.Infratype.HasInfratype.of_linearIsometry`, `PaperLib.Infratype.HasNontrivialInfratype.of_linearIsometry`, `PaperLib.Infratype.HasInfratypeWith.of_continuousLinearEquiv`, `PaperLib.Infratype.hasInfratype_iff_of_continuousLinearEquiv`, `PaperLib.Infratype.hasNontrivialInfratype_iff_of_continuousLinearEquiv`, `PaperLib.Infratype.HasType.hasInfratypeWith_of_pos`, `PaperLib.Infratype.HasType.hasInfratypeWith`, `PaperLib.Infratype.HasType.hasInfratype`, `PaperLib.Infratype.hasInfratypeWith_two_of_innerProductSpace`, `PaperLib.Infratype.hasInfratype_two_of_innerProductSpace`, `PaperLib.Infratype.hasNontrivialInfratype_of_innerProductSpace`, `PaperLib.Infratype.hasInfratype_two_of_finiteDimensional`, `PaperLib.Infratype.hasNontrivialInfratype_of_finiteDimensional`.
- `PaperLib.Infratype.HasInfratypeWith.one_sub_mul_nat_le`, `PaperLib.Infratype.HasInfratype.isBConvex`, `PaperLib.Infratype.HasNontrivialInfratype.isBConvex`, `PaperLib.Infratype.isBConvex_of_innerProductSpace`, `PaperLib.Infratype.isBConvex_of_finiteDimensional`, `PaperLib.Infratype.isBConvex_of_subsingleton`, `PaperLib.Infratype.IsBConvex.of_linearIsometry`, `PaperLib.Infratype.IsBConvex.submodule`, `PaperLib.Infratype.IsBConvex.exists_hasType`, `PaperLib.Infratype.IsBConvex.of_hasType_gt_one`, `PaperLib.Infratype.isBConvex_iff_exists_hasType`, `PaperLib.Infratype.isBConvex_iff_one_lt_typeIndex`, `PaperLib.Infratype.IsBConvex.of_continuousLinearEquiv`, `PaperLib.Infratype.isBConvex_iff_of_continuousLinearEquiv`, `PaperLib.Infratype.isBConvex_iff_exists_units_norm_sum_le`, `PaperLib.Infratype.isBConvex_real`, `PaperLib.Infratype.isBConvex_lp_of_one_lt_le_two`, `PaperLib.Infratype.isBConvex_lp_two`, `PaperLib.Infratype.not_isBConvex_lp_one`, `PaperLib.Infratype.not_isBConvex_lp_top`, `PaperLib.Infratype.not_hasInfratype_lp_one`, `PaperLib.Infratype.not_hasNontrivialInfratype_lp_one`.
- `PaperLib.Infratype.hausdorffDist_avg_conv_le_of_hasType`, `PaperLib.Infratype.exists_convexification_bound_of_isBConvex`, `PaperLib.Infratype.hausdorffDist_avg_conv_lp_one_ge_half`.

**Literature-linked results**

- *theorem, close match* — Establishes properties and permanence of Pisier infratype, Beck-Giesy and Pisier characterizations of B-convexity, sequence-space witnesses, and the Artstein-Kadets convexification bound. (66 declarations; Pisier 1975; Maurey & Pisier 1976; Beck 1962; Giesy 1966)

**Sources**: [Hytönen, van Neerven, Veraar & Weis 2016](https://doi.org/10.1007/978-3-319-48520-1), *Analysis in Banach Spaces*; [Ledoux & Talagrand 1991](https://doi.org/10.1007/978-3-642-20212-4), *Probability in Banach Spaces*; [Diestel, Jarchow & Tonge 1995](https://doi.org/10.1017/cbo9780511526138), *Absolutely Summing Operators*; [Albiac & Kalton 2016](https://doi.org/10.1007/978-3-319-31557-7), *Topics in Banach Space Theory*; [Pisier 1975](https://doi.org/10.1007/bf02760337), *Martingales with values in uniformly convex spaces*; [Maurey & Pisier 1976](https://doi.org/10.4064/sm-58-1-45-90), *Séries de variables aléatoires vectorielles indépendantes et propriétés géométriques des espaces de Banach*; [Beck 1962](https://doi.org/10.1090/s0002-9939-1962-0133857-9), *A convexity condition in Banach spaces and the strong law of large numbers*; [James 1964](https://doi.org/10.2307/1970663), *Uniformly Non-Square Banach Spaces*; [Giesy 1966](https://doi.org/10.1090/s0002-9947-1966-0205031-7), *On a convexity condition in normed linear spaces*


### Star-Shapedness and Nonemptiness of Riemann Sum Limit Sets in Separable Banach Spaces

`PaperLib.Analysis.Infratype.RiemannStarConvex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Infratype/RiemannStarConvex.lean) · 2 public theorems · 1 definitions · 1,363 lines

This module proves Kadets' star-shapedness theorem and existence of Riemann sum limits for bounded vector-valued functions `f : ℝ → E` on `[0, 1]` taking values in a separable real Banach space `E`.

**Main declarations**

- `PaperLib.RiemannSum.exists_starConvex_limitSet_of_separableSpace`
- `PaperLib.RiemannSum.nonempty_limitSet_of_separableSpace`

**Sources**: [Kadets & Kadets 1996](https://doi.org/10.1007/978-3-0348-9196-7), *Series in Banach Spaces*; [Kadets & Kadets 1984](https://doi.org/10.1007/bf01139857), *Conditions for the convexity of the limit set of Riemann sums of a vector-valued function*; [Basit 1971](https://doi.org/10.1007/bf01410036), *Generalization of two theorems of M. I. Kadets concerning the indefinite integral of abstract almost periodic functions*


### Convexity of Riemann Sum Limit Sets

`PaperLib.Analysis.Infratype.RiemannSumConvexity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Infratype/RiemannSumConvexity.lean) · 2 public theorems · 0 definitions · 795 lines

This module establishes two convexity theorems for the sequential Riemann sum limit set `PaperLib.RiemannSum.limitSet f` of a bounded function `f : ℝ → E` on `[0, 1]`:

1. **Kadets' convexity theorem under nontrivial infratype** (`PaperLib.RiemannSum.convex_limitSet_of_hasNontrivialInfratype`): if `E` is a real normed space with nontrivial Pisier infratype and `f` is bounded on `[0, 1]`, then `PaperLib.RiemannSum.limitSet f` is convex.
2. **Convexity for functions with totally bounded range** (`PaperLib.RiemannSum.convex_limitSet_of_totallyBounded`): if `f '' Set.Icc (0 : ℝ) 1` is totally bounded in any real normed vector space `E`, then `PaperLib.RiemannSum.limitSet f` is convex, proved by approximating `f` uniformly by maps into finite-dimensional subspaces spanned by finite `ε`-nets.

**Main declarations**

- `PaperLib.RiemannSum.convex_limitSet_of_hasNontrivialInfratype`
- `PaperLib.RiemannSum.convex_limitSet_of_totallyBounded`

**Sources**: [Kadets & Kadets 1996](https://doi.org/10.1007/978-3-0348-9196-7), *Series in Banach Spaces*; [Kadets & Kadets 1984](https://doi.org/10.1007/bf01139857), *Conditions for the convexity of the limit set of Riemann sums of a vector-valued function*; [Pisier 1975](https://doi.org/10.1007/bf02760337), *Martingales with values in uniformly convex spaces*; [Chobanyan 1987](https://doi.org/10.1070/sm1987v056n01abeh003023), *Structure of the set of sums of a conditionally convergent series in a normed space*


### Sharp Kadets–Shevchenko Selection and Riemann Sum Limit Sets

`PaperLib.Analysis.Infratype.RiemannSumLimit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Infratype/RiemannSumLimit.lean) · 28 public theorems · 9 definitions · 985 lines

This module establishes the sharp Kadets--Shevchenko convex-hull selection inequality in real seminormed spaces of nontrivial Pisier infratype, defines tagged partitions and sequential Riemann sum limit sets on `[0, 1]`, and provides refinement and finite-set partition constructors.

**Main declarations**

- `PaperLib.RiemannSum.exists_mem_sum_sub_le_sharp`.
- `PaperLib.RiemannSum.TaggedPartition`, `PaperLib.RiemannSum.TaggedPartition.mesh`, `PaperLib.RiemannSum.TaggedPartition.mesh_pos`, `PaperLib.RiemannSum.eval`, `PaperLib.RiemannSum.limitSet`, `PaperLib.RiemannSum.isClosed_limitSet`, `PaperLib.RiemannSum.norm_le_of_mem_limitSet`.
- `PaperLib.RiemannSum.TaggedPartition.ofFinset`, `PaperLib.RiemannSum.TaggedPartition.subBlock`, `PaperLib.RiemannSum.TaggedPartition.sum_subBlock_eq`, `PaperLib.RiemannSum.TaggedPartition.sum_subBlock_length`, `PaperLib.RiemannSum.TaggedPartition.mesh_le_of_sub`.

**Sources**: [Kadets & Kadets 1996](https://doi.org/10.1007/978-3-0348-9196-7), *Series in Banach Spaces*; [Kadets & Kadets 1984](https://doi.org/10.1007/bf01139857), *Conditions for the convexity of the limit set of Riemann sums of a vector-valued function*; [Maurey & Pisier 1976](https://doi.org/10.4064/sm-58-1-45-90), *Séries de variables aléatoires vectorielles indépendantes et propriétés géométriques des espaces de Banach*; [Chobanyan 1987](https://doi.org/10.1070/sm1987v056n01abeh003023), *Structure of the set of sums of a conditionally convergent series in a normed space*


### Inductive Measurable Partition Selection for Bounded Vector-Valued Functions

`PaperLib.Analysis.Infratype.RiemannSumSelection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Infratype/RiemannSumSelection.lean) · 21 public theorems · 5 definitions · 733 lines

Flags: 2 formalization caveats

This module constructs Kadets' outer-measure-preserving measurable partition refinement sequence for a bounded function `f : ℝ → E` on `[0, 1]` valued in a separable real Banach space `E`.

**Main declarations**

- `PaperLib.RiemannSum.exists_mem_inter_of_vol_eq`
- `PaperLib.RiemannSum.MeasurablePartition`
- `PaperLib.RiemannSum.measurablePartitionSeq`, `PaperLib.RiemannSum.measurablePartitionSeq_sub`, `PaperLib.RiemannSum.norm_measurablePartitionSeq_val_le`
- `PaperLib.RiemannSum.piecewiseApprox`, `PaperLib.RiemannSum.piecewiseApprox_of_mem`, `PaperLib.RiemannSum.measurable_piecewiseApprox`, `PaperLib.RiemannSum.hasSum_integral_piecewiseApprox`, `PaperLib.RiemannSum.hasSum_volume_measurablePartitionSeq`
- `PaperLib.RiemannSum.measurableSelectionLimit`, `PaperLib.RiemannSum.measurable_measurableSelectionLimit`, `PaperLib.RiemannSum.norm_measurableSelectionLimit_le`, `PaperLib.RiemannSum.integrableOn_measurableSelectionLimit`, `PaperLib.RiemannSum.norm_integral_piecewiseApprox_sub_limit_le`

**Sources**: [Kadets & Kadets 1996](https://doi.org/10.1007/978-3-0348-9196-7), *Series in Banach Spaces*; [Kadets & Kadets 1984](https://doi.org/10.1007/bf01139857), *Conditions for the convexity of the limit set of Riemann sums of a vector-valued function*; [Basit 1971](https://doi.org/10.1007/bf01410036), *Generalization of two theorems of M. I. Kadets concerning the indefinite integral of abstract almost periodic functions*


### Kadets' Convex-Hull Sign-Cancellation Selection Theorem and $\ell^1$ Sharpness

`PaperLib.Analysis.Infratype.Selection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Infratype/Selection.lean) · 18 public theorems · 3 definitions · 829 lines

Flags: 1 formalization caveat

This module establishes Vladimir Kadets' quantitative convex-hull selection theorem for real seminormed spaces of Pisier infratype `p > 1`, together with its two-point converse and concrete sharpness on the sequence space `lp (fun _ : ℕ ↦ ℝ) 1`:

1. **Kadets' selection constant (`PaperLib.Infratype.kadetsSelectionConst`)**: the explicit constant `2 * C / (2 ^ (1 - 1 / p) - 1)` governing iterated dyadic halving under infratype `p > 1` with constant `C > 0`, along with strict positivity and nonnegativity.
2. **Kadets' convex-hull selection theorem (`PaperLib.Infratype.HasInfratypeWith.exists_mem_sum_sub_le`, `PaperLib.Infratype.HasInfratypeWith.exists_mem_sum_sub_le_kadetsSelectionConst`, `PaperLib.Infratype.HasInfratypeWith.exists_mem_sum_sub_le_fintype`)**: given bounded sets `A i ⊆ E` and convex-hull points `b i ∈ convexHull ℝ (A i)` in a real seminormed space `E` satisfying `HasInfratypeWith E p C` (`1 < p`), there exist representatives `a i ∈ A i` with `‖∑ i, (a i - b i)‖ ≤ (2 * C / (2 ^ (1 - 1 / p) - 1)) * (∑ i, Metric.diam (A i) ^ p) ^ (1 / p)`, proved without completeness or reflexivity via finite convex-combination reduction, iterated dyadic halving of `2 ^ M`-averages, dyadic weight rounding, and infinite-fiber pigeonhole stabilization.
3. **Two-point converse and $\ell^1(\mathbb{N}, \mathbb{R})$ sharpness (`PaperLib.Infratype.hasInfratypeWith_of_twoPoint_selection`, `PaperLib.Infratype.lpOneAntipodalSet`, `PaperLib.Infratype.zero_mem_convexHull_lpOneAntipodalSet`, `PaperLib.Infratype.diam_lpOneAntipodalSet_le_two`, `PaperLib.Infratype.norm_sum_mem_lpOneAntipodalSet_eq`, `PaperLib.Infratype.not_exists_sublinear_selection_lp_one`)**: recovering `HasInfratypeWith E p (2 * K)` from power-law selection on two-point bounded sets, and refuting any `p > 1` power-law selection bound on the coordinate antipodal pairs `{-e_i, e_i}` in `lp (fun _ : ℕ ↦ ℝ) 1`.

**Main definitions**

- `PaperLib.Infratype.kadetsSelectionConst`, `PaperLib.Infratype.lpOneAntipodalSet`.

**Main results**

- `PaperLib.Infratype.kadetsSelectionConst_def`, `PaperLib.Infratype.kadetsSelectionConst_zero_right`, `PaperLib.Infratype.kadetsSelectionConst_pos`, `PaperLib.Infratype.kadetsSelectionConst_nonneg`.
- `PaperLib.Infratype.HasInfratypeWith.exists_mem_sum_sub_le`, `PaperLib.Infratype.HasInfratypeWith.exists_mem_sum_sub_le_kadetsSelectionConst`, `PaperLib.Infratype.HasInfratypeWith.exists_mem_sum_sub_le_fintype`, `PaperLib.Infratype.HasInfratype.exists_mem_sum_sub_le`, `PaperLib.Infratype.exists_mem_sum_sub_le_of_innerProductSpace`.
- `PaperLib.Infratype.hasInfratypeWith_of_twoPoint_selection`.
- `PaperLib.Infratype.lpOneAntipodalSet_def`, `PaperLib.Infratype.mem_lpOneAntipodalSet_iff`, `PaperLib.Infratype.isBounded_lpOneAntipodalSet`, `PaperLib.Infratype.zero_mem_convexHull_lpOneAntipodalSet`, `PaperLib.Infratype.diam_lpOneAntipodalSet_eq_two`, `PaperLib.Infratype.diam_lpOneAntipodalSet_le_two`, `PaperLib.Infratype.norm_sum_mem_lpOneAntipodalSet_eq`, `PaperLib.Infratype.not_exists_sublinear_selection_lp_one`.

**Sources**: [Kadets & Kadets 1996](https://doi.org/10.1007/978-3-0348-9196-7), *Series in Banach Spaces*; [Kadets & Kadets 1984](https://doi.org/10.1007/bf01139857), *Conditions for the convexity of the limit set of Riemann sums of a vector-valued function*; [Pisier 1975](https://doi.org/10.1007/bf02760337), *Martingales with values in uniformly convex spaces*; [Chobanyan 1987](https://doi.org/10.1070/sm1987v056n01abeh003023), *Structure of the set of sums of a conditionally convergent series in a normed space*; [Maurey & Pisier 1976](https://doi.org/10.4064/sm-58-1-45-90), *Séries de variables aléatoires vectorielles indépendantes et propriétés géométriques des espaces de Banach*


