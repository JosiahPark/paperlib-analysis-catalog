# Normed — UltrametricValuedField – WeightedTreeHardy

Area `PaperLib.Analysis.Normed` of DeepMind's PaperLib: 362 modules, 12,139 public theorems, 2,266 definitions. This file is part 6 of 6 (19 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `UltrametricValuedField` | 11 | Local Compactness and Spherical (In)Completeness of Ultrametric Valued Fields |
| `UnconditionalBasis` | 11 | Unconditional Bases, Grothendieck's Inequality, and Uniqueness in `ℓ¹` and `ℓ²` |
| `UniformConvexity` | 11 | Finite-Dimensional Uniform Convexity and Ball-Union Shrinkage |
| `UniformCrossnorm` | 107 | Uniform and Injective Crossnorms and Completed Tensor Products |
| `UnitSphereFaces` | 24 | Maximal Convex Subsets of Unit Spheres and Exposed Dual Representations |
| `UpperWeakParallelogram` | 16 | Upper Weak Parallelogram Spaces and Cheng--Ross Pythagorean Inequalities |
| `WeakCompactnessCriterion` | 20 | Grothendieck's Weak Compactness Criterion |
| `WeakStarBlocks` | 1 | Weak-* Convergent Convex Blocks in Duals of Spaces Containing No Copy of `ℓ¹` |
| `WeakStarRenorming` | 4 | Weak$^*$-Lower Semicontinuous Dual Renorming and Power-Type $\mathrm{AUC}^*$ |
| `WeaklyCompactGenerated/AmirLindenstrauss` | 4 | The Amir–Lindenstrauss Embedding Theorem |
| `WeaklyCompactGenerated/Asplund` | 16 | Asplund Normed Spaces over `ℝ` and `ℂ` |
| `WeaklyCompactGenerated/Basic` | 31 | Weakly Compactly Generated Normed Spaces |
| `WeaklyCompactGenerated/ProjectiveResolution` | 30 | Topological Density Character and Projective Resolutions of the Identity |
| `WeaklyCompactGenerated/ReflexiveBasis` | 4 | Shrinking Markushevich Bases and Non-Separable Subspace–Quotient Decomposition in Reflexive Spaces |
| `WeaklyCompactGenerated/ShrinkingBasis` | 27 | Shrinking Markushevich Bases and Markushevich's Separable-Dual Theorem |
| `WeaklyContinuousPaths` | 66 | Weakly Continuous Paths and Weak Convergence in Bochner `Lp` Spaces |
| `WeightedLinfty` | 19 | Diagonally Weighted $\ell_\infty$ Spaces and Matrix Measures |
| `WeightedTrajectory/Basic` | 53 | Anisotropic Mixed `ℓ_p(ℓ_∞)` Weighted Trajectory Spaces |
| `WeightedTreeHardy/Basic` | 54 | Discrete Weighted Hardy Spaces on Rooted Trees: Geometry and Carrier |

### Local Compactness and Spherical (In)Completeness of Ultrametric Valued Fields

`PaperLib.Analysis.Normed.UltrametricValuedField` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Normed/UltrametricValuedField.lean) · 11 public theorems · 6 definitions · 797 lines

This module establishes the valuation-theoretic invariants, local compactness characterization, and spherical completeness dichotomy for ultrametric normed fields:

1. **Valued field invariants**: for any ultrametric normed field `K`, the unit valuation subring `NormedField.ultraValuationSubring K = {x : K | ‖x‖ ≤ 1}`, its unique maximal ideal `NormedField.ultraMaximalIdeal K = {x | ‖x‖ < 1}`, the residue field `NormedField.UltraResidueField K`, and the value group density predicates `NormedField.IsDenseValueGroup K` and `NormedField.IsDiscreteValueGroup K`.
2. **Spherical completeness and Schikhof's local compactness theorem**: every locally compact normed field is spherically complete (`NormedField.sphericallyCompleteSpace_of_locallyCompactSpace`); every complete ultrametric normed field with discrete value group is spherically complete (`NormedField.sphericallyCompleteSpace_of_complete_isDiscreteValueGroup`); and a nontrivially normed ultrametric field `K` is locally compact if and only if `K` is complete, its residue field is finite, and its value group is discrete (`NormedField.locallyCompactSpace_iff_complete_finite_discrete`).
3. **Robert's spherical incompleteness theorem and `ℂ_[p]`**: any separable ultrametric normed group whose norm set is dense on a nontrivial interval `(r₁, r₂) ⊆ (0, ∞)` fails to be spherically complete (`IsUltrametricDist.not_sphericallyCompleteSpace_of_separable_dense_norm`). Applying this to `ℂ_[p]` yields `PadicComplex.not_sphericallyCompleteSpace` alongside dense norm image `PadicComplex.dense_norm_padicComplex` and ball-radius uniqueness `PadicComplex.unique_closedBall_radius`.

**Main declarations**

- `NormedField.ultraValuationSubring`, `NormedField.ultraMaximalIdeal`, `NormedField.UltraResidueField`, `NormedField.valueGroupSet`, `NormedField.IsDenseValueGroup`, `NormedField.IsDiscreteValueGroup`.
- `NormedField.sphericallyCompleteSpace_of_locallyCompactSpace`, `NormedField.sphericallyCompleteSpace_of_complete_isDiscreteValueGroup`, `NormedField.locallyCompactSpace_iff_complete_finite_discrete`.
- `IsUltrametricDist.not_sphericallyCompleteSpace_of_separable_dense_norm`, `PadicComplex.dense_norm_padicComplex`, `PadicComplex.not_sphericallyCompleteSpace`, `PadicComplex.unique_closedBall_radius`.

**Sources**: [Schneider 2002](https://doi.org/10.1007/978-3-662-04728-6), *Nonarchimedean Functional Analysis*; [Perez-Garcia & Schikhof 2010](https://doi.org/10.1017/cbo9780511729959), *Locally Convex Spaces over Non-Archimedean Valued Fields*; [Conway 1985](https://doi.org/10.1007/978-1-4757-3828-5), *A Course in Functional Analysis*; [Moslehian & Sadeghi 2007](https://doi.org/10.1016/j.na.2007.09.023), *A Mazur–Ulam theorem in non-Archimedean normed spaces*; [Solèr 1995](https://doi.org/10.1080/00927879508825218), *Characterization of hilbert spaces by orthomodular spaces*


### Unconditional Bases, Grothendieck's Inequality, and Uniqueness in `ℓ¹` and `ℓ²`

`PaperLib.Analysis.Normed.UnconditionalBasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Normed/UnconditionalBasis.lean) · 11 public theorems · 9 definitions · 1,343 lines

This module develops normalized unconditional Schauder bases over `𝕜 ∈ {ℝ, ℂ}` (`[RCLike 𝕜]`), establishes Grothendieck's inequality over `ℝ` and `𝕜` via an elementary finite-sign-cube Rademacher truncation argument, and proves under standard Lean axioms that both `lp (fun _ : ℕ ↦ 𝕜) 2` (Köthe–Toeplitz / Bari) and `lp (fun _ : ℕ ↦ 𝕜) 1` (Lindenstrauss–Pełczyński 1968) have a unique normalized unconditional basis up to equivalence.

**Main definitions**

- `PaperLib.NormedSpace.NormalizedUnconditionalBasis`: a normalized unconditional Schauder basis `(vec, coord)` of a normed space `E` over `𝕜`, together with a finite unconditional constant.
- `PaperLib.NormedSpace.NormalizedUnconditionalBasis.initSubspace`: the `n`-th initial coordinate span `span 𝕜 {vec 0, ..., vec n} ≤ E`.
- `PaperLib.NormedSpace.NormalizedUnconditionalBasis.c0InitSum`: the `c₀`-direct sum `C0DirectSum 𝕜 (fun n ↦ b.initSubspace n)` of the initial coordinate spans.
- `PaperLib.NormedSpace.NormalizedUnconditionalBasis.Equivalent`: equivalence of two normalized unconditional bases via a topological `𝕜`-linear automorphism of `E`.
- `PaperLib.NormedSpace.HasUniqueUnconditionalBasis`: predicate asserting that `E` admits a normalized unconditional basis and every two such bases are equivalent.
- `PaperLib.NormedSpace.standardBasisLp`: the canonical unit-vector basis of `lp (fun _ : ℕ ↦ 𝕜) p` for `1 ≤ p < ∞`.

**Main results**

- `PaperLib.NormedSpace.grothendieck_inequality_real`: Grothendieck's inequality over `ℝ` with explicit constant `162` (under standard Lean axioms).
- `PaperLib.NormedSpace.grothendieck_inequality`: Grothendieck's inequality over `𝕜 ∈ {ℝ, ℂ}` with explicit constant `324` (under standard Lean axioms).
- `PaperLib.NormedSpace.c0SumLpEquivC0InitSum`: surjective linear isometry `c0SumLp 𝕜 p ≃ₗᵢ[𝕜] (standardBasisLp 𝕜 p hp).c0InitSum` for every `1 ≤ p < ∞`.
- `PaperLib.NormedSpace.hasUniqueUnconditionalBasis_lp_two`: uniqueness of normalized unconditional basis in `lp (fun _ : ℕ ↦ 𝕜) 2` (under standard Lean axioms).
- `PaperLib.NormedSpace.hasUniqueUnconditionalBasis_lp_one`: uniqueness of normalized unconditional basis in `lp (fun _ : ℕ ↦ 𝕜) 1` (under standard Lean axioms).
- `\label{def:c0sum-unconditional-basis}`: `NormalizedUnconditionalBasis`, `initSubspace`, `c0InitSum`, `Equivalent`, `HasUniqueUnconditionalBasis`.
- `\label{thm:c0sum-grothendieck}`: `grothendieck_inequality_real`, `grothendieck_inequality`.
- `\label{prop:c0sum-standard-lp-basis}`: `standardBasisLp`, `c0SumLpEquivC0InitSum`.
- `\label{thm:c0sum-unique-ub-l1-l2}`: `hasUniqueUnconditionalBasis_lp_two`, `hasUniqueUnconditionalBasis_lp_one`.

**Literature-linked results**

- *theorem, close match* — Grothendieck's inequality over R and C proved under standard Lean axioms via finite-sign-cube Rademacher truncation (explicit constants 162 over R and 324 over RCLike). (2 declarations; Grothendieck 1953; Lindenstrauss & Pełczyński 1968)
- *theorem, exact match* — Kothe-Toeplitz / Bari theorem: every normalized unconditional basis of l2(N, K) is equivalent to the canonical basis, so l2 has a unique normalized unconditional basis. (1 declaration; Köthe & Toeplitz 1934; Bari 1951; Lindenstrauss & Tzafriri 1996)
- *theorem, exact match* — Lindenstrauss-Pelczynski theorem (Theorem 6.1): every normalized unconditional basis of l1(N, K) is equivalent to the canonical basis, proved unconditionally from Grothendieck's inequality and Rademacher cotype 2. (1 declaration; Lindenstrauss & Pełczyński 1968; Lindenstrauss & Tzafriri 1996)
- *theorem, related* — Canonical normalized unconditional basis of lp(N, K) and surjective linear isometry identifying c0SumLp with the initial-span c0-direct sum of standardBasisLp. (3 declarations; Lindenstrauss & Tzafriri 1996)

**Sources**: [Lindenstrauss & Tzafriri 1996](https://doi.org/10.1007/978-3-662-53294-2), *Classical Banach Spaces I and II*; [Albiac & Kalton 2016](https://doi.org/10.1007/978-3-319-31557-7), *Topics in Banach Space Theory*; [Grothendieck 1953](https://mathscinet.ams.org/mathscinet-getitem?mr=MR0094682), *Résumé de la théorie métrique des produits tensoriels topologiques*; [Lindenstrauss & Pełczyński 1968](https://doi.org/10.4064/sm-29-3-275-326), *Absolutely summing operators in Lp-spaces and their applications*; [Köthe & Toeplitz 1934](https://doi.org/10.1515/crll.1934.171.193), *Lineare Räume mit unendlich vielen Koordinaten und Ringe unendlicher Matrizen*; [Bari 1951](https://mathscinet.ams.org/mathscinet-getitem?mr=MR0049479), *Biorthogonal systems and bases in Hilbert space*


### Finite-Dimensional Uniform Convexity and Ball-Union Shrinkage

`PaperLib.Analysis.Normed.UniformConvexity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Normed/UniformConvexity.lean) · 11 public theorems · 0 definitions · 520 lines

This module develops finite-dimensional uniform convexity equivalence, sharp uniformly convex ball-union diameter shrinkage, and positive/negative concrete witnesses:

1. **Finite-dimensional equivalence**: every finite-dimensional strictly convex real normed space is uniformly convex (`StrictConvexSpace.toUniformConvexSpace`, declared as a `theorem` rather than a global `instance` to avoid a typeclass cycle with `UniformConvexSpace.toStrictConvexSpace`), yielding `strictConvexSpace_iff_uniformConvexSpace_of_finiteDimensional`.
2. **Uniformly convex ball-union shrinkage**: for two balls `Metric.ball z r` and `Metric.ball x (η * r)` with `0 < r`, `0 ≤ η`, and `‖x - z‖ = (1 + η) * r`, the union is bounded (`Metric.isBounded_ball_union`) with exact diameter `(2 + 2 * η) * r` (`Metric.diam_ball_union_eq`), and for `η ∈ (0, 1 / 2)` excising a small ball `Metric.ball y (ε * r)` centered at the antipodal point `y = z - (r / ‖x - z‖) • (x - z)` bounds the remaining diameter by `max (2 * r) ((2 + 2 * η - δ) * r)` and shrinks the diameter by at least `min (2 * η) δ * r` (`UniformConvexSpace.exists_forall_ball_union_sdiff_diam_le`, `UniformConvexSpace.exists_forall_ball_union_sdiff_diam_sub`, and `UniformConvexSpace.exists_forall_ball_union_sdiff_diam_sub_lt`).
3. **Witnesses**: non-Hilbert finite-dimensional uniform convexity on `MeasureTheory.Lp ℝ 4 (Measure.count : Measure (Fin 3))` (`uniformConvexSpace_lp_four_fin_three`) and Hilbert witness on `EuclideanSpace ℝ (Fin 2)` (`uniformConvexSpace_euclideanSpace_fin_two`), contrasted with the failure of uniform convexity and ball-union shrinkage on `Fin 2 → ℝ` equipped with the supremum norm (`not_uniformConvexSpace_pi_fin_two`, `UniformConvexSpace.not_ball_union_sdiff_diam_shrink_pi_fin_two`).

**Main declarations**

- `StrictConvexSpace.toUniformConvexSpace`: finite-dimensional strictly convex real normed spaces are uniformly convex.
- `strictConvexSpace_iff_uniformConvexSpace_of_finiteDimensional`: equivalence between strict convexity and uniform convexity for finite-dimensional real normed spaces.
- `Metric.isBounded_ball_union`: boundedness of a union of two metric balls.
- `Metric.diam_ball_union_eq`: exact diameter `(2 + 2 * η) * r` of `ball z r ∪ ball x (η * r)` when `‖x - z‖ = (1 + η) * r`.
- `UniformConvexSpace.exists_forall_ball_union_sdiff_diam_le`: diameter upper bound after excising `ball y (ε * r)`.
- `UniformConvexSpace.exists_forall_ball_union_sdiff_diam_sub`, `UniformConvexSpace.exists_forall_ball_union_sdiff_diam_sub_lt`: non-strict and strict diameter shrinkage bounds.
- `uniformConvexSpace_lp_four_fin_three`, `uniformConvexSpace_euclideanSpace_fin_two`: positive uniform convexity witnesses.
- `not_uniformConvexSpace_pi_fin_two`, `UniformConvexSpace.not_ball_union_sdiff_diam_shrink_pi_fin_two`: negative sharpness witnesses on `(Fin 2 → ℝ, ‖·‖_∞)`.

**Sources**: [Lindenstrauss & Tzafriri 1979](https://doi.org/10.1007/978-3-662-35347-9), *Classical Banach Spaces II*; [Megginson 1998](https://doi.org/10.1007/978-1-4612-0603-3), *An Introduction to Banach Space Theory*; [Fabian, Habala, Hájek et al. 2010](https://doi.org/10.1007/978-1-4419-7515-7), *Banach Space Theory*; [James 1964](https://doi.org/10.2307/1970663), *Uniformly Non-Square Banach Spaces*; [James 1972](https://doi.org/10.4153/cjm-1972-089-7), *Super-Reflexive Banach Spaces*; [Day 1941](https://doi.org/10.1090/s0002-9904-1941-07499-9), *Some more uniformly convex spaces*; [Ball, Carlen & Lieb 1994](https://doi.org/10.1007/bf01231769), *Sharp uniform convexity and smoothness inequalities for trace norms*


### Uniform and Injective Crossnorms and Completed Tensor Products

`PaperLib.Analysis.Normed.UniformCrossnorm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Normed/UniformCrossnorm.lean) · 107 public theorems · 38 definitions · 1,297 lines

Given a `𝕜`-seminorm `α` on `E ⊗[𝕜] F`, this module constructs `TensorProduct.WithCrossnorm α` and its Hausdorff completion `TensorProduct.CompletedCrossnorm α`, defines Schatten's *uniform crossnorms* (`TensorProduct.IsUniformCrossnorm`) and *injective uniform crossnorms* (`TensorProduct.IsInjectiveUniformCrossnorm`), and establishes their completed operator calculus, exact operator norm, dual slice contractions, sandwich contractions, canonical `≃ₗᵢ` bridges with `TauCeti.CompletedInjectiveTensor`, `TauCeti.CompletedProjectiveTensor`, and `HilbertTensor`, quantitative embedding lower bounds, and separating witnesses.

**Main declarations**

- `TensorProduct.WithCrossnorm`, `TensorProduct.CompletedCrossnorm`, `TensorProduct.CompletedCrossnorm.tmul`, `TensorProduct.IsUniformCrossnorm`, `TensorProduct.WithCrossnorm.mapL`, `TensorProduct.CompletedCrossnorm.mapL`, `TensorProduct.CompletedCrossnorm.norm_mapL`.
- `TensorProduct.CompletedCrossnorm.tmulRightL`, `TensorProduct.CompletedCrossnorm.tmulLeftL`, `TensorProduct.CompletedCrossnorm.tmulRightLi`, `TensorProduct.CompletedCrossnorm.tmulLeftLi`, `TensorProduct.CompletedCrossnorm.sliceLeft`, `TensorProduct.CompletedCrossnorm.sliceRight`.
- `TensorProduct.CompletedCrossnorm.fromCompletedProjectiveTensor`, `TensorProduct.CompletedCrossnorm.toCompletedInjectiveTensor`, `TensorProduct.CompletedCrossnorm.equivCompletedInjectiveTensor`, `TensorProduct.CompletedCrossnorm.equivCompletedProjectiveTensor`, `TensorProduct.instIsUniformCrossnormNormSeminorm`, `TensorProduct.CompletedCrossnorm.equivHilbertTensor`.
- `TensorProduct.IsInjectiveUniformCrossnorm`, `TensorProduct.mul_injectiveSeminorm_le_map`, `TensorProduct.IsUniformCrossnorm.mul_le_map_of_hilbert`, `TensorProduct.IsInjectiveUniformCrossnorm.of_finiteDimensional`, `TensorProduct.CompletedCrossnorm.exists_pos_norm_le_mapL`, `TensorProduct.nonUniformReasonableCrossnormFinTwo`, `TensorProduct.not_isUniformCrossnorm_nonUniformReasonableCrossnormFinTwo`, `TensorProduct.RademacherL1`, `TensorProduct.rademacherL1Map`, `TensorProduct.norm_le_sqrt_three_mul_norm_rademacherL1Map`, `TensorProduct.rademacherDiagTensor`, `TensorProduct.projectiveSeminorm_rademacherDiagTensor`, `TensorProduct.projectiveSeminorm_map_rademacherL1Map_le`.

**Sources**: [Ryan 2002](https://doi.org/10.1007/978-1-4471-3903-4), *Introduction to Tensor Products of Banach Spaces*; [Diestel, Jarchow & Tonge 1995](https://doi.org/10.1017/cbo9780511526138), *Absolutely Summing Operators*; [Jameson 1987](https://doi.org/10.1017/cbo9780511569166), *Summing and Nuclear Norms in Banach Space Theory*; [Simon 1973](https://doi.org/10.2140/pjm.1973.46.555), *Uniform crossnorms*; [Kouba 1991](https://doi.org/10.1016/0022-1236(91)90072-d), *On the interpolation of injective or projective tensor products of Banach spaces*; [Jarosz 1986](https://doi.org/10.2140/pjm.1986.121.383), *Isometries between injective tensor products of Banach spaces*


### Maximal Convex Subsets of Unit Spheres and Exposed Dual Representations

`PaperLib.Analysis.Normed.UnitSphereFaces` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Normed/UnitSphereFaces.lean) · 24 public theorems · 3 definitions · 972 lines

This module develops the general theory of maximal convex subsets of the unit sphere of a normed space (`\mathfrak{F}_E`), including existence by Zorn's lemma, closedness and nonemptiness, antipodal duality (`F^\diamond = -F`), preservation under surjective sphere isometries (Cheng--Dong and Tanaka), antipodal symmetry under surjective sphere isometries (Mori), and representation by extreme points of the dual closed unit ball (Tanaka / Hatori--Oi--Shindo Togashi) in both real and complex normed spaces.

**Main declarations**

- `NormedSpace.maximalConvexSphereSubsets`: the collection of maximal convex subsets of `Metric.sphere (0 : E) 1`.
- `NormedSpace.exists_maximalConvexSphereSubset`: every convex subset of `Metric.sphere (0 : E) 1` is contained in a maximal convex subset.
- `NormedSpace.isClosed_of_mem_maximalConvexSphereSubsets`, `NormedSpace.nonempty_of_mem_maximalConvexSphereSubsets`, `NormedSpace.neg_mem_maximalConvexSphereSubsets_iff`: basic topological and symmetry properties of maximal convex sphere subsets.
- `NormedSpace.antipodalDual`, `NormedSpace.antipodalDual_eq_neg_of_mem_maximalConvexSphereSubsets`: the antipodal set `{y \in S(E) | \forall x \in C, dist x y = 2}` equals `-F` when `F` is a maximal convex subset of `S(E)`.
- `NormedSpace.sphereImage`, `NormedSpace.convexHull_sphereImage_subset_sphere`, `NormedSpace.sphereImage_mem_maximalConvexSphereSubsets`, `NormedSpace.sphereImage_neg_eq_neg`: Cheng--Dong--Tanaka invariance of maximal convex unit sphere subsets and Mori's negation equivariance under surjective sphere isometries.
- `NormedSpace.convex_sphere_inter_dual_eq_one_real`, `NormedSpace.convex_sphere_inter_dual_eq_one_complex`, `NormedSpace.exists_extremeDual_real`, `NormedSpace.exists_extremeDual_complex`: representation of every nonempty maximal convex subset of the unit sphere as `{x \in S(E) | p x = 1}` for an extreme point `p` of the dual closed unit ball.
- `NormedSpace.linftyFin2_segment_mem_maximalConvexSphereSubsets`, `NormedSpace.linftyFin2_singleton_notMem_maximalConvexSphereSubsets`: nontrivial witness and maximality sharpness example on `Fin 2 → ℝ`.

**Sources**: [Benyamini & Lindenstrauss 1999](https://doi.org/10.1090/coll/048), *Geometric Nonlinear Functional Analysis*; [Lacey 1974](https://doi.org/10.1007/978-3-642-65762-7), *The Isometric Theory of Classical Banach Spaces*; [Simon 2011](https://doi.org/10.1017/cbo9780511910135), *Convexity*; [Cheng & Dong 2010](https://doi.org/10.1016/j.jmaa.2010.11.025), *On a generalized Mazur–Ulam question: Extension of isometries between unit spheres of Banach spaces*; [Mori 2018](https://doi.org/10.1016/j.jmaa.2018.06.050), *Tingley's problem through the facial structure of operator algebras*; [Cabello Sánchez 2019](https://doi.org/10.1016/j.jmaa.2019.03.041), *A reflection on Tingley's problem and some applications*; [Peralta & Tanaka 2018](https://doi.org/10.1007/s11425-017-9188-6), *A solution to Tingley’s problem for isometries between the unit spheres of compact C*-algebras and JB*-triples*; [Tan, Huang & Liu 2013](https://doi.org/10.4064/sm219-2-4), *Generalized-lush spaces and the Mazur–Ulam property*


### Upper Weak Parallelogram Spaces and Cheng--Ross Pythagorean Inequalities

`PaperLib.Analysis.Normed.UpperWeakParallelogram` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Normed/UpperWeakParallelogram.lean) · 16 public theorems · 1 definitions · 582 lines

This module develops upper `p`-weak parallelogram spaces (`p`-UWP(`C`), Cheng & Ross 2015), geometric consequences of lower and upper weak parallelogram inequalities, and the Cheng--Ross Pythagorean inequalities for Birkhoff--James orthogonal vectors:

1. **Upper `p`-weak parallelogram spaces (`BanachSpace.IsUpperWeakParallelogram`):** A seminormed additive commutative group `X` is `p`-UWP(`C`) (`1 < p`, `0 < C`) if `2 ^ (p - 1) * (‖x‖ ^ p + ‖y‖ ^ p) ≤ ‖x + y‖ ^ p + C * ‖x - y‖ ^ p` for all `x, y : X`. Every `InnerProductSpaceable` normed group satisfies the exact parallelogram identity and is therefore `2`-UWP(`1`). Evaluating at `(x, 0)` yields `2 ^ (p - 1) - 1 ≤ C` on nontrivial normed spaces (dual to `C ≤ 2 ^ (p - 1) - 1` for `p`-LWP(`C`)).
2. **Geometric consequences:** Every `p`-LWP(`C`) real normed space is strictly convex (`BanachSpace.IsLowerWeakParallelogram.strictConvexSpace`), and every `p`-UWP(`C`) real seminormed space has a smooth norm (`BanachSpace.IsUpperWeakParallelogram.isSmoothNorm`).
3. **Cheng--Ross Pythagorean inequalities:** For Birkhoff--James orthogonal vectors `x ⊥_B y` over `ℝ` (or over `[RCLike 𝕜]` via `NormedSpace.IsBirkhoffOrthogonal.restrictScalars`), `IsLowerWeakParallelogram X r C` implies `‖x‖ ^ r + (C / (2 ^ (r - 1) - 1)) * ‖y‖ ^ r ≤ ‖x + y‖ ^ r`, while `IsUpperWeakParallelogram X r C` implies `‖x + y‖ ^ r ≤ ‖x‖ ^ r + (C / (2 ^ (r - 1) - 1)) * ‖y‖ ^ r`. In inner product spaces (`r = 2`, `C = 1`), both inequalities coincide and give exact equality, witnessed nontrivially on `EuclideanSpace ℝ (Fin 2)`.

**Main declarations**

- `BanachSpace.IsUpperWeakParallelogram`, `BanachSpace.isUpperWeakParallelogram_iff`, `BanachSpace.isUpperWeakParallelogram_def`, `BanachSpace.isUpperWeakParallelogram_two_one_of_innerProductSpaceable`, `BanachSpace.IsUpperWeakParallelogram.one_le_const_div_two_rpow_sub_one`, `BanachSpace.IsUpperWeakParallelogram.two_rpow_sub_one_le_const`, `BanachSpace.IsLowerWeakParallelogram.const_div_two_rpow_sub_one_mul_le`: upper weak parallelogram spaces, inner-product base case, and sharp constant bounds.
- `BanachSpace.IsLowerWeakParallelogram.strictConvexSpace`, `BanachSpace.IsUpperWeakParallelogram.isSmoothNorm`: strict convexity and smoothness of the norm from weak parallelogram inequalities.
- `NormedSpace.IsBirkhoffOrthogonal.restrictScalars`, `BanachSpace.IsLowerWeakParallelogram.birkhoffOrthogonal_pythagorean`, `BanachSpace.IsLowerWeakParallelogram.birkhoffOrthogonal_pythagorean_of_isBirkhoffOrthogonal`, `BanachSpace.IsUpperWeakParallelogram.birkhoffOrthogonal_pythagorean`, `BanachSpace.IsUpperWeakParallelogram.birkhoffOrthogonal_pythagorean_of_isBirkhoffOrthogonal`: Cheng--Ross Pythagorean inequalities over `ℝ` and `[RCLike 𝕜]`.
- `BanachSpace.isUpperWeakParallelogram_two_one_real`, `BanachSpace.birkhoffOrthogonal_pythagorean_eq_of_innerProductSpace`, `BanachSpace.exists_birkhoffOrthogonal_pythagorean_eq_euclidean_fin_two`: concrete witnesses and Pythagorean sharpness in inner product spaces and `EuclideanSpace ℝ (Fin 2)`.

**Sources**: [Lindenstrauss & Tzafriri 1979](https://doi.org/10.1007/978-3-662-35347-9), *Classical Banach Spaces II*; [Fabian, Habala, Hájek et al. 2010](https://doi.org/10.1007/978-1-4419-7515-7), *Banach Space Theory*; [Carothers 2004](https://doi.org/10.1017/cbo9780511614057), *A Short Course on Banach Space Theory*; [Bynum 1976](https://doi.org/10.4153/cmb-1976-042-4), *Weak Parallelogram Laws for Banach Spaces*; [Cheng & Ross 2015](https://doi.org/10.1007/s10998-014-0078-4), *Weak parallelogram laws on banach spaces and applications to prediction*; [Cheng & Harris 2013](https://doi.org/10.1016/j.jmaa.2013.02.064), *Duality of the weak parallelogram laws on Banach spaces*; [Alonso, Martini & Wu 2011](https://doi.org/10.1007/s00010-011-0092-z), *On Birkhoff orthogonality and isosceles orthogonality in normed linear spaces*


### Grothendieck's Weak Compactness Criterion

`PaperLib.Analysis.Normed.WeakCompactnessCriterion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Normed/WeakCompactnessCriterion.lean) · 20 public theorems · 2 definitions · 364 lines

This module formalizes Grothendieck's weak compactness criterion in real Banach spaces (Aliprantis–Burkinshaw, *Positive Operators*, Theorem 3.44), together with convex-hull consequences, positive witnesses on `ℝ`, and a sharpness counterexample on `ℕ →ᵇ ℝ` (`ℓ^∞(ℕ)`).

**Main declarations**

- `Bornology.IsBounded.isCompact_closure_toWeakSpace_of_forall_subset_add_ball`: Grothendieck's weak compactness criterion for norm-bounded subsets of a real Banach space.
- `Bornology.IsBounded.isSeqCompact_closure_toWeakSpace_of_forall_subset_add_ball`, `Bornology.IsBounded.tendsto_subseq_toWeakSpace_of_forall_subset_add_ball`: weak sequential compactness of the weak closure and existence of weakly convergent subsequences.
- `Bornology.IsBounded.isCompact_closure_convexHull_toWeakSpace_of_forall_subset_add_ball`, `Bornology.IsBounded.isCompact_toWeakSpace_closure_convexHull_of_forall_subset_add_ball`: relative weak compactness of the convex hull and weak compactness of its norm closure when approximated by convex weakly compact sets.
- `Bornology.IsBounded.isCompact_closure_toWeakSpace_real`, `WeakSpace.isCompact_closure_Ioo_real`: positive separation witnesses on `ℝ`.
- `BoundedContinuousFunction.natTailIndicator`, `BoundedContinuousFunction.ultrafilterLimDual`, `BoundedContinuousFunction.not_isCompact_closure_toWeakSpace_range_natTailIndicator`: sharpness counterexample in `ℕ →ᵇ ℝ` showing `∀ ε > 0` cannot be relaxed to `ε = 1`.

**Sources**: [Aliprantis & Burkinshaw 2006](https://doi.org/10.1007/978-1-4020-5008-4), *Positive Operators*; [Meyer-Nieberg 1991](https://doi.org/10.1007/978-3-642-76724-1), *Banach Lattices*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Brooks & Dinculeanu 1977](https://doi.org/10.1016/s0001-8708(77)80017-0), *Weak compactness in spaces of bochner integrable functions and applications*; [Ghoussoub & Saab 1984](https://doi.org/10.2140/pjm.1984.110.65), *Weak compactness in spaces of Bochner integrable functions and the Radon-Nikodým property*; [Andrews 1981](https://doi.org/10.2140/pjm.1981.92.257), *Representation of compact and weakly compact operators on the space of Bochner integrable functions*; [Andrews 1979](https://doi.org/10.1007/bf01406706), *Dunford-Pettis sets in the space of Bochner integrable functions*


### Weak-* Convergent Convex Blocks in Duals of Spaces Containing No Copy of `ℓ¹`

`PaperLib.Analysis.Normed.WeakStarBlocks` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Normed/WeakStarBlocks.lean) · 1 public theorems · 17 definitions · 871 lines

This module proves the Bourgain–Haydon weak-$*$ convex-block convergence theorem under standard Lean axioms: if a real or complex normed space `E` contains no `ℓ¹`-sequence, then every norm-bounded sequence in `StrongDual 𝕜 E` admits a strictly increasing sequence of strictly positive finite convex block combinations converging in the weak-$*$ topology (`WeakDual 𝕜 E`).

**Main results**

- `PaperLib.NormedSpace.exists_convexBlock_tendsto_toWeakDual_of_not_isEllOneSeq`: weak-$*$ convex-block convergence in `StrongDual 𝕜 E` whenever `E` contains no `ℓ¹`-sequence.

**Sources**: [Diestel 1984](https://doi.org/10.1007/978-1-4612-5200-9), *Sequences and Series in Banach Spaces*; [Fabian, Habala, Hájek et al. 2001](https://doi.org/10.1007/978-1-4757-3480-5), *Functional Analysis and Infinite-Dimensional Geometry*; [Albiac & Kalton 2016](https://doi.org/10.1007/978-3-319-31557-7), *Topics in Banach Space Theory*; [Bourgain & Diestel 1984](https://doi.org/10.1002/mana.19841190105), *Limited Operators and Strict Cosingularity*; [Davis, Figiel, Johnson & Pełczyński 1974](https://doi.org/10.1016/0022-1236(74)90044-5), *Factoring weakly compact operators*; [Simons 1972](https://doi.org/10.2140/pjm.1972.40.703), *A convergence theorem with boundary*


### Weak$^*$-Lower Semicontinuous Dual Renorming and Power-Type $\mathrm{AUC}^*$

`PaperLib.Analysis.Normed.WeakStarRenorming` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Normed/WeakStarRenorming.lean) · 4 public theorems · 2 definitions · 1,339 lines

This module develops the weak$^*$-lower semicontinuous dual renorming machinery for real Banach spaces under standard Lean axioms:

1. Predual realization of any equivalent weak$^*$-lower semicontinuous dual norm (`N`) on `StrongDual ℝ X` as the dual norm of a renormed Banach space `Y` linearly homeomorphic to `X`.
2. Raja / Godefroy--Kalton--Lancien single-scale weak$^*$-lower semicontinuous equivalent dual norm with an explicit weak$^*$ uniform Kadec--Klee (`UKK^*`) estimate from a finite Szlenk derivation bound `szlenkIter ℝ ε (weakStarClosedUnitBall ℝ X) n = ∅`.
3. Dyadic convex series combination of single-scale norms yielding an equivalent weak$^*$-lower semicontinuous dual norm satisfying power-type `p`-`UKK^*` whenever the finite Szlenk stopping times grow at most exponentially (`M^(k+1)` at scale `2^(-(k+1))`).
4. Quantitative implication from power-type `p`-`UKK^*` to power-type weak$^*$ asymptotic uniform convexity (`AsymptoticConvexity.IsPWeakStarAUC ℝ p Y`).

**Main results**

- `PaperLib.NormedSpace.exists_banachEquiv_with_dualNorm`: realizes an equivalent weak$^*$-lower semicontinuous dual norm as the canonical dual norm of a renormed Banach space.
- `PaperLib.NormedSpace.exists_weakStarLscNorm_ukkAt_of_szlenkIter_eq_empty`: constructs a single-scale weak$^*$-lower semicontinuous dual norm with an explicit `UKK^*` estimate from a finite Szlenk index bound.
- `PaperLib.NormedSpace.exists_weakStarLscNorm_pUKKStar_of_pow_szlenkIter_eq_empty`: combines single-scale norms by a dyadic series into a weak$^*$-lower semicontinuous dual norm with power-type `p`-`UKK^*`.
- `PaperLib.NormedSpace.isPWeakStarAUC_of_pUKKStar`: derives `AsymptoticConvexity.IsPWeakStarAUC ℝ p Y` from a quantitative power-type `p`-`UKK^*` estimate.

**Sources**: [Fabian, Habala, Hájek et al. 2001](https://doi.org/10.1007/978-1-4757-3480-5), *Functional Analysis and Infinite-Dimensional Geometry*; [Fabian, Habala, Hájek et al. 2010](https://doi.org/10.1007/978-1-4419-7515-7), *Banach Space Theory*; [Benyamini & Lindenstrauss 1999](https://doi.org/10.1090/coll/048), *Geometric Nonlinear Functional Analysis*; [Knaust, Odell & Schlumprecht 1999](https://doi.org/10.1023/a:1009786603119), *On Asymptotic Structure, the Szlenk Index and UKK Properties in Banach Spaces*; [Lancien 1996](https://doi.org/10.1093/qjmath/47.185.59), *On the Szlenk index and the weak*-dentability index*; [Odell, Schlumprecht & Zsák 2007](https://doi.org/10.4064/sm183-1-4), *Banach spaces of bounded Szlenk index*; [Raja 1999](https://doi.org/10.1112/s0025579300007816), *Locally uniformly rotund norms*


### The Amir–Lindenstrauss Embedding Theorem

`PaperLib.Analysis.Normed.WeaklyCompactGenerated.AmirLindenstrauss` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Normed/WeaklyCompactGenerated/AmirLindenstrauss.lean) · 4 public theorems · 2 definitions · 552 lines

This module proves the Amir–Lindenstrauss embedding theorem: every weakly compactly generated (WCG) Banach space `X` over `[RCLike 𝕜]` (`ℝ` or `ℂ`) admits a contractive continuous linear injection `T : X →L[𝕜] C₀(Γ, 𝕜)` into the Banach space of functions vanishing at infinity on a discrete index set `Γ` of cardinality at most the topological density character of `X`.

**Main declarations (in `PaperLib`)**

- `NormedSpace.exists_injective_to_zeroAtInfty_nat_of_separableSpace`: every separable normed space `X` over `[RCLike 𝕜]` admits a contractive continuous linear injection `T : X →L[𝕜] C₀(ℕ, 𝕜)`.
- `NormedSpace.IsWeaklyCompactlyGenerated.exists_injective_to_zeroAtInfty`: **Amir–Lindenstrauss embedding theorem** — every WCG Banach space `X : Type u` over `[RCLike 𝕜]` admits a discrete index space `Γ : Type u` and a contractive continuous linear injection `T : X →L[𝕜] C₀(Γ, 𝕜)`.
- `NormedSpace.IsWeaklyCompactlyGenerated.exists_injective_to_zeroAtInfty_of_densityCharacter_le`: **density-character refinement** — for every WCG Banach space `X : Type u` over `[RCLike 𝕜]` and every discrete index space `Δ : Type v` with `lift (densityCharacter X) ≤ lift #Δ`, there exists a contractive continuous linear injection `T : X →L[𝕜] C₀(Δ, 𝕜)`.
- `lp.exists_injective_to_zeroAtInfty_two_Iio_omega_one`: contractive continuous linear injection from the non-separable Hilbert space `ℓ²(Set.Iio ω₁, ℝ)` into `C₀(Set.Iio ω₁, ℝ)`.

**Sources**: [Hájek, Montesinos Santalucía, Vanderwerff & Zizler 2007](https://doi.org/10.1007/978-0-387-68915-9), *Biorthogonal Systems in Banach Spaces*; [Floret 1980](https://doi.org/10.1007/bfb0091483), *Weakly Compact Sets*; [Diestel 1975](https://doi.org/10.1007/bfb0082079), *Geometry of Banach Spaces-Selected Topics*; [Amir & Lindenstrauss 1968](https://doi.org/10.2307/1970554), *The Structure of Weakly Compact Sets in Banach Spaces*; [Johnson & Lindenstrauss 1974](https://doi.org/10.1007/bf02882239), *Some remarks on weakly compactly generated banach spaces*


### Asplund Normed Spaces over `ℝ` and `ℂ`

`PaperLib.Analysis.Normed.WeaklyCompactGenerated.Asplund` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Normed/WeaklyCompactGenerated/Asplund.lean) · 16 public theorems · 1 definitions · 389 lines

This module develops the theory of Asplund normed spaces over `[RCLike 𝕜]` (`ℝ` or `ℂ`), bridging the real variational-analytic predicate `VariationalAnalysis.IsAsplundSpace` with general real and complex functional analysis, reflexivity, and operator adjoints:

1. **Scalar-polymorphic Asplund spaces (`PaperLib.NormedSpace.IsAsplundSpace`)**: a normed space `X` over `𝕜` is Asplund when every separable `𝕜`-submodule `Y : Submodule 𝕜 X` has separable continuous dual `StrongDual 𝕜 Y`. Basic permanence holds across submodules, continuous linear equivalences, finite-dimensional spaces, and spaces with separable strong dual.
2. **Scalar restriction and extension (`PaperLib.NormedSpace.isAsplundSpace_rclike_iff_real`)**: over any `[RCLike 𝕜]`, `PaperLib.NormedSpace.IsAsplundSpace 𝕜 X` is equivalent to the real Asplund property `VariationalAnalysis.IsAsplundSpace X` via `StrongDual.extendRCLikeL` and Hahn–Banach restriction from `Submodule.span 𝕜 Y`.
3. **Reflexive spaces are Asplund** (`PaperLib.NormedSpace.isAsplundSpace_of_surjective_inclusionInDoubleDual`): every normed space over `𝕜` whose canonical bidual map `NormedSpace.inclusionInDoubleDual 𝕜 X` is surjective is an Asplund space.
4. **Separable-range adjoints** (`PaperLib.ContinuousLinearMap.separableSpace_range_precomp_of_isAsplundSpace`): if `T : X →L[𝕜] Y` maps into an Asplund space `Y` and has separable range (or separable range closure), then its Banach transpose `ContinuousLinearMap.precomp 𝕜 T` also has separable range (and separable range closure).
5. **Non-vacuity and sharpness witnesses**: transfinite `ℓ²(ω₁, ℝ)` is a non-separable Asplund Banach space (`PaperLib.NormedSpace.not_separableSpace_and_isAsplundSpace_lp_two_omega_one`), whereas separable `ℓ¹(ℕ, ℝ)` is not Asplund (`PaperLib.NormedSpace.not_isAsplundSpace_l1`).

**Main declarations**

- `PaperLib.NormedSpace.IsAsplundSpace`, `PaperLib.NormedSpace.isAsplundSpace_iff`, `PaperLib.NormedSpace.isAsplundSpace_submodule`, `PaperLib.ContinuousLinearEquiv.isAsplundSpace_iff`, `PaperLib.NormedSpace.isAsplundSpace_of_finiteDimensional`.
- `PaperLib.NormedSpace.separableSpace_strongDual_rclike_iff`, `PaperLib.NormedSpace.separableSpace_of_separableSpace_strongDual_rclike`.
- `PaperLib.NormedSpace.isAsplundSpace_real_iff`, `PaperLib.NormedSpace.isAsplundSpace_rclike_iff_real`.
- `PaperLib.NormedSpace.isAsplundSpace_of_separableSpace_strongDual`, `PaperLib.NormedSpace.isAsplundSpace_of_surjective_inclusionInDoubleDual`, `PaperLib.NormedSpace.isAsplundSpace_lp`.
- `PaperLib.ContinuousLinearMap.separableSpace_range_precomp_of_isAsplundSpace`, `PaperLib.ContinuousLinearMap.separableSpace_topologicalClosure_precomp_of_isAsplundSpace`.
- `PaperLib.NormedSpace.isAsplundSpace_lp_two_Iio_omega_one`, `PaperLib.NormedSpace.not_separableSpace_and_isAsplundSpace_lp_two_omega_one`, `PaperLib.NormedSpace.not_isAsplundSpace_l1`.

**Sources**: [Hájek, Montesinos Santalucía, Vanderwerff & Zizler 2007](https://doi.org/10.1007/978-0-387-68915-9), *Biorthogonal Systems in Banach Spaces*; [Diestel 1975](https://doi.org/10.1007/bfb0082079), *Geometry of Banach Spaces-Selected Topics*; [Megginson 1998](https://doi.org/10.1007/978-1-4612-0603-3), *An Introduction to Banach Space Theory*; [Namioka & Phelps 1975](https://doi.org/10.1215/s0012-7094-75-04261-1), *Banach spaces which are Asplund spaces*; [Asplund 1968](https://doi.org/10.1007/bf02391908), *Fréchet differentiability of convex functions*; [Godefroy, Troyanski, Whitfield & Zizler 1983](https://doi.org/10.1016/0022-1236(83)90073-3), *Smoothness in weakly compactly generated Banach spaces*


### Weakly Compactly Generated Normed Spaces

`PaperLib.Analysis.Normed.WeaklyCompactGenerated.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Normed/WeaklyCompactGenerated/Basic.lean) · 31 public theorems · 1 definitions · 590 lines

A seminormed space `X` over a nontrivially normed field `𝕜` is *weakly compactly generated* (WCG) if it admits a weakly compact subset `W ⊆ X` whose `𝕜`-linear span is norm-dense in `X` (`PaperLib.NormedSpace.IsWeaklyCompactlyGenerated`). Weakly compactly generated Banach spaces unify separable spaces and reflexive spaces into a class stable under continuous linear operators with dense range, quotients, and finite products, while remaining broad enough to include non-separable, non-reflexive spaces such as `c₀(Γ)` on uncountable discrete index sets `Γ`.

**Main declarations**

- `PaperLib.NormedSpace.IsWeaklyCompactlyGenerated`: predicate stating existence of a weakly compact subset whose linear span has topological closure `⊤`, with characterization lemmas `PaperLib.NormedSpace.isWeaklyCompactlyGenerated_iff` and `PaperLib.NormedSpace.isWeaklyCompactlyGenerated_iff_dense_span`.
- `PaperLib.NormedSpace.IsWeaklyCompactlyGenerated.of_denseRange`, `PaperLib.NormedSpace.IsWeaklyCompactlyGenerated.of_surjective`, `PaperLib.ContinuousLinearEquiv.isWeaklyCompactlyGenerated_iff`, `PaperLib.LinearIsometryEquiv.isWeaklyCompactlyGenerated_iff`, `PaperLib.NormedSpace.IsWeaklyCompactlyGenerated.quotient`, and `PaperLib.NormedSpace.IsWeaklyCompactlyGenerated.prod`: permanence under continuous linear maps with dense range, continuous linear equivalences, quotients, and binary products.
- `PaperLib.NormedSpace.IsWeaklyCompactlyGenerated.of_separableSpace` and `PaperLib.NormedSpace.IsWeaklyCompactlyGenerated.of_finiteDimensional`: separable seminormed spaces (and finite-dimensional normed spaces over `ℝ` or `ℂ`) are WCG.
- `PaperLib.NormedSpace.IsWeaklyCompactlyGenerated.of_surjective_inclusionInDoubleDual` and `PaperLib.ContinuousLinearMap.IsWeaklyCompact.isWeaklyCompactlyGenerated_of_denseRange`: reflexive spaces and targets of weakly compact operators with dense range are WCG.
- `PaperLib.IsCompactOperator.isSeparable_range`, `PaperLib.IsCompactOperator.separableSpace_range`, and `PaperLib.IsCompactOperator.separableSpace_topologicalClosure_range`: the range (and closed range) of any compact operator between seminormed spaces is separable.
- `PaperLib.ZeroAtInftyContinuousMap.isWeaklyCompactlyGenerated`, `PaperLib.ZeroAtInftyContinuousMap.not_separableSpace_of_uncountable`, and `PaperLib.ZeroAtInftyContinuousMap.separableSpace_iff_countable`: `C₀(Γ, 𝕜)` on any discrete index set `Γ` is WCG, and is separable precisely when `Γ` is countable.
- `PaperLib.lp.isCompact_of_isCompact_toWeakSpace_one`, `PaperLib.lp.isCompact_toWeakSpace_iff_one`, `PaperLib.lp.not_separableSpace_of_uncountable`, `PaperLib.lp.separableSpace_iff_countable`, `PaperLib.lp.not_isWeaklyCompactlyGenerated_one_of_uncountable`, `PaperLib.lp.isWeaklyCompactlyGenerated_one_iff_countable`, and `PaperLib.lp.isWeaklyCompactlyGenerated_of_one_lt`: in `ℓ¹(Γ, 𝕜)` weak compactness coincides with norm compactness via Šmulian's theorem and Schur's property, so `ℓ¹(Γ, 𝕜)` fails to be WCG for uncountable `Γ`, whereas `ℓᵖ(Γ, 𝕜)` is WCG for all `1 < p < ∞` and separable iff `Γ` is countable for `1 ≤ p < ∞`.
- `PaperLib.ZeroAtInftyContinuousMap.isWeaklyCompactlyGenerated_not_separableSpace`, `PaperLib.NormedSpace.exists_isWeaklyCompactlyGenerated_not_separableSpace`, and `PaperLib.lp.not_isWeaklyCompactlyGenerated_one_Iio_omega_one`: concrete non-vacuity and separation witnesses on `Set.Iio (Ordinal.omega 1 : Ordinal.{0})`.

**Sources**: [Floret 1980](https://doi.org/10.1007/bfb0091483), *Weakly Compact Sets*; [Hájek, Montesinos Santalucía, Vanderwerff & Zizler 2007](https://doi.org/10.1007/978-0-387-68915-9), *Biorthogonal Systems in Banach Spaces*; [Diestel 1975](https://doi.org/10.1007/bfb0082079), *Geometry of Banach Spaces-Selected Topics*; [Amir & Lindenstrauss 1968](https://doi.org/10.2307/1970554), *The Structure of Weakly Compact Sets in Banach Spaces*; [Johnson & Lindenstrauss 1974](https://doi.org/10.1007/bf02882239), *Some remarks on weakly compactly generated banach spaces*; [Vašák 1981](https://doi.org/10.4064/sm-70-1-11-19), *On one generalization of weakly compactly generated Banach spaces*


### Topological Density Character and Projective Resolutions of the Identity

`PaperLib.Analysis.Normed.WeaklyCompactGenerated.ProjectiveResolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Normed/WeaklyCompactGenerated/ProjectiveResolution.lean) · 30 public theorems · 8 definitions · 1,437 lines

This module develops the topological density character of topological and Banach sequence spaces, the Orihuela–Valdivia / Lindenstrauss norm-one projection construction, and the existence of a Projective Resolution of the Identity (PRI) on every non-separable weakly compactly generated (WCG) Banach space over `[RCLike 𝕜]`.

**Main declarations**

- `PaperLib.TopologicalSpace.densityCharacter`, `PaperLib.TopologicalSpace.exists_dense_card_eq_densityCharacter`, `PaperLib.TopologicalSpace.densityCharacter_le_of_dense`, `PaperLib.TopologicalSpace.densityCharacter_le_iff`, `PaperLib.TopologicalSpace.densityCharacter_le_mk`, `PaperLib.TopologicalSpace.separableSpace_iff_densityCharacter_le_aleph0`, `PaperLib.TopologicalSpace.aleph0_le_densityCharacter`, `PaperLib.TopologicalSpace.lift_densityCharacter_le_of_denseRange`, `PaperLib.TopologicalSpace.densityCharacter_le_of_denseRange`, `PaperLib.TopologicalSpace.densityCharacter_subtype_le`, `PaperLib.Submodule.densityCharacter_le`, `PaperLib.Submodule.densityCharacter_quotient_le`.
- `PaperLib.ZeroAtInftyContinuousMap.lift_densityCharacter_le`, `PaperLib.ZeroAtInftyContinuousMap.densityCharacter_le`, `PaperLib.ZeroAtInftyContinuousMap.lift_densityCharacter_eq`, `PaperLib.ZeroAtInftyContinuousMap.densityCharacter_eq`, `PaperLib.lp.lift_densityCharacter_eq`, `PaperLib.lp.densityCharacter_eq`.
- `PaperLib.NormedSpace.exists_norm_one_projection_of_isCompact_toWeakSpace`, `PaperLib.NormedSpace.IsWeaklyCompactlyGenerated.exists_norm_one_projection`.
- `PaperLib.NormedSpace.IsProjectiveResolution`, `PaperLib.NormedSpace.isProjectiveResolution_iff`, `PaperLib.NormedSpace.IsProjectiveResolution.succ_sub_comp_self`, `PaperLib.NormedSpace.IsProjectiveResolution.succ_sub_comp_succ_sub_eq_zero`, `PaperLib.NormedSpace.IsProjectiveResolution.norm_succ_sub_le_two`, `PaperLib.NormedSpace.IsProjectiveResolution.densityCharacter_range_succ_sub_le`, `PaperLib.NormedSpace.IsProjectiveResolution.finite_norm_sub_ge`, `PaperLib.NormedSpace.IsProjectiveResolution.eq_zero_of_forall_succ_sub_eq_zero`, `PaperLib.NormedSpace.IsProjectiveResolution.topologicalClosure_eq_top_of_range_succ_sub_le`.
- `PaperLib.NormedSpace.IsWeaklyCompactlyGenerated.exists_isProjectiveResolution`, `PaperLib.ZeroAtInftyContinuousMap.exists_isProjectiveResolution_Iio_omega_one`, `PaperLib.lp.exists_isProjectiveResolution_two_Iio_omega_one`.

**Sources**: [Hájek, Montesinos Santalucía, Vanderwerff & Zizler 2007](https://doi.org/10.1007/978-0-387-68915-9), *Biorthogonal Systems in Banach Spaces*; [Floret 1980](https://doi.org/10.1007/bfb0091483), *Weakly Compact Sets*; [Dodos 2010](https://doi.org/10.1007/978-3-642-12153-1), *Banach Spaces and Descriptive Set Theory: Selected Topics*; [Amir & Lindenstrauss 1968](https://doi.org/10.2307/1970554), *The Structure of Weakly Compact Sets in Banach Spaces*; [Troyanski 1971](https://doi.org/10.4064/sm-37-2-173-180), *On locally uniformly convex and differentiable norms in certain non-separable Banach spaces*; [John & Zizler 1974](https://doi.org/10.1016/0022-1236(74)90021-4), *Smoothness and its equivalents in weakly compactly generated Banach spaces*; [Fabian, Godefroy, Montesinos & Zizler 2004](https://doi.org/10.1016/j.jmaa.2004.02.015), *Inner characterizations of weakly compactly generated Banach spaces and their relatives*


### Shrinking Markushevich Bases and Non-Separable Subspace–Quotient Decomposition in Reflexive Spaces

`PaperLib.Analysis.Normed.WeaklyCompactGenerated.ReflexiveBasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Normed/WeaklyCompactGenerated/ReflexiveBasis.lean) · 4 public theorems · 0 definitions · 346 lines

This module establishes the existence of shrinking Markushevich bases on arbitrary (possibly non-separable) reflexive Banach spaces over `[RCLike 𝕜]` (`ℝ` or `ℂ`) via transfinite induction on topological density character along a Projective Resolution of the Identity (PRI), together with two structural consequences:

1. **Shrinking Markushevich bases on reflexive spaces** (`PaperLib.NormedSpace.exists_isShrinkingMarkushevichSystem_of_reflexive`): every reflexive normed space `Y` over `[RCLike 𝕜]` (`Function.Surjective (NormedSpace.inclusionInDoubleDual 𝕜 Y)`) admits a shrinking Markushevich basis `(y, f)` indexed in `Y`'s universe.
2. **Countable dual coordinate supports** (`PaperLib.NormedSpace.exists_countable_coord_of_reflexive`): every reflexive normed space `Y` over `[RCLike 𝕜]` admits a norm-total subset `D : Set Y` such that `{d ∈ D | f d ≠ 0}.Countable` for every `f : StrongDual 𝕜 Y`.
3. **Simultaneously non-separable closed subspace and quotient** (`PaperLib.NormedSpace.exists_isClosed_not_separableSpace_and_quotient_of_reflexive`): every non-separable reflexive normed space `Y` over `[RCLike 𝕜]` contains a closed `𝕜`-submodule `W` such that neither `W` nor `Y ⧸ W` is separable.
4. **Concrete `ω₁` non-vacuity witness**: `PaperLib.NormedSpace.exists_isShrinkingMarkushevichSystem_and_nonsep_quotient_lp_two_omega_one` shows that the transfinite Hilbert space `ℓ²(Set.Iio (Ordinal.omega 1 : Ordinal.{0}), ℝ)` is non-separable and reflexive, admits a shrinking Markushevich basis, and splits into a closed subspace `W` with both `W` and the quotient non-separable.

**Main declarations**

- `PaperLib.NormedSpace.exists_isShrinkingMarkushevichSystem_of_reflexive`
- `PaperLib.NormedSpace.exists_countable_coord_of_reflexive`
- `PaperLib.NormedSpace.exists_isClosed_not_separableSpace_and_quotient_of_reflexive`
- `PaperLib.NormedSpace.exists_isShrinkingMarkushevichSystem_and_nonsep_quotient_lp_two_omega_one`

**Sources**: [Hájek, Montesinos Santalucía, Vanderwerff & Zizler 2007](https://doi.org/10.1007/978-0-387-68915-9), *Biorthogonal Systems in Banach Spaces*; [Lindenstrauss & Tzafriri 1977](https://doi.org/10.1007/978-3-642-66557-8), *Classical Banach Spaces I*; [Diestel 1975](https://doi.org/10.1007/bfb0082079), *Geometry of Banach Spaces-Selected Topics*; [Amir & Lindenstrauss 1968](https://doi.org/10.2307/1970554), *The Structure of Weakly Compact Sets in Banach Spaces*; [Davis, Figiel, Johnson & Pełczyński 1974](https://doi.org/10.1016/0022-1236(74)90044-5), *Factoring weakly compact operators*; [John & Zizler 1974](https://doi.org/10.1016/0022-1236(74)90021-4), *Smoothness and its equivalents in weakly compactly generated Banach spaces*


### Shrinking Markushevich Bases and Markushevich's Separable-Dual Theorem

`PaperLib.Analysis.Normed.WeaklyCompactGenerated.ShrinkingBasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Normed/WeaklyCompactGenerated/ShrinkingBasis.lean) · 27 public theorems · 3 definitions · 853 lines

This module develops the theory of *shrinking Markushevich bases* in seminormed and Banach spaces and proves Markushevich's existence and characterization theorem for separable normed spaces with separable continuous dual:

1. **Shrinking Markushevich bases (`PaperLib.NormedSpace.IsShrinkingMarkushevichSystem`)**: a continuous biorthogonal system `(x, f)` in a seminormed `𝕜`-space `E` is a shrinking Markushevich basis if `(x, f)` is a Markushevich basis (`NormedSpace.IsMarkushevichBasis x f`) and the dual family `f : ι → StrongDual 𝕜 E` is fundamental in the norm topology of `StrongDual 𝕜 E` (`NormedSpace.IsFundamental 𝕜 f`). Over spaces with separating dual, fundamentality of `f` automatically implies `NormedSpace.IsTotalDual f`, and for classical `SchauderBasis` structures the property coincides with `SchauderBasis.IsShrinking`.
2. **Countable evaluation support and dual separability**: if `(x, f)` is a shrinking Markushevich basis, then for every `g : StrongDual 𝕜 E` the support `{j : ι | g (x j) ≠ 0}` is countable (`PaperLib.NormedSpace.IsShrinkingMarkushevichSystem.countable_support_eval`), and whenever `𝕜` is separable and either `ι` is countable or `E` is separable, `StrongDual 𝕜 E` is separable.
3. **Markushevich's theorem for separable spaces with separable dual** (`PaperLib.NormedSpace.exists_isShrinkingMarkushevichSystem_of_separableSpace`): every separable normed space `E` over `[RCLike 𝕜]` whose strong dual `StrongDual 𝕜 E` is separable admits a countable shrinking Markushevich basis indexed in `E`'s universe, built via finite coordinate bases in the finite-dimensional case and an alternating primal/dual Gram–Schmidt–Hahn–Banach biorthogonal recursion in the infinite-dimensional case. Consequently, a separable normed space over `[RCLike 𝕜]` admits a shrinking Markushevich basis if and only if its strong dual is separable (`PaperLib.NormedSpace.exists_isShrinkingMarkushevichSystem_iff_separableSpace_strongDual`).
4. **Canonical sequence-space witnesses**: on any discrete index type `ι`, the unit coordinate system of `C₀(ι, 𝕜)` (and concretely non-reflexive `C₀(ℕ, ℝ)`) is a shrinking Markushevich basis, as is the coordinate system of reflexive `ℓᵖ(ι, 𝕜)` for `1 < p < ∞`, whereas on `ℓ¹(ℕ, ℝ)` the coordinate system is a non-shrinking Markushevich basis and `ℓ¹(ℕ, ℝ)` admits no shrinking Markushevich basis over any index type.

**Main declarations**

- `PaperLib.NormedSpace.IsShrinkingMarkushevichSystem`, `PaperLib.NormedSpace.isShrinkingMarkushevichSystem_iff`, `PaperLib.NormedSpace.IsShrinkingMarkushevichSystem.isMarkushevichBasis`, `PaperLib.NormedSpace.IsShrinkingMarkushevichSystem.isFundamental_dual`, `PaperLib.NormedSpace.IsShrinkingMarkushevichSystem.comp_equiv`, `PaperLib.NormedSpace.IsShrinkingMarkushevichSystem.map_continuousLinearEquiv`.
- `PaperLib.NormedSpace.IsFundamental.isTotalDual`, `PaperLib.NormedSpace.isShrinkingMarkushevichSystem_iff_of_separatingDual`, `PaperLib.NormedSpace.isShrinkingMarkushevichSystem_schauderBasis_iff`.
- `PaperLib.NormedSpace.IsShrinkingMarkushevichSystem.countable_support_eval`, `PaperLib.NormedSpace.IsShrinkingMarkushevichSystem.separableSpace_strongDual_of_countable`, `PaperLib.NormedSpace.IsShrinkingMarkushevichSystem.separableSpace_strongDual_of_separableSpace`.
- `PaperLib.NormedSpace.exists_isShrinkingMarkushevichSystem_of_separableSpace`, `PaperLib.NormedSpace.exists_isShrinkingMarkushevichSystem_iff_separableSpace_strongDual`.
- `PaperLib.ZeroAtInftyContinuousMap.isShrinkingMarkushevichSystem_single_evalCLM`, `PaperLib.ZeroAtInftyContinuousMap.isShrinkingMarkushevichSystem_single_evalCLM_nat_real`, `PaperLib.ZeroAtInftyContinuousMap.isShrinkingMarkushevichSystem_and_not_refl_nat_real`.
- `PaperLib.lp.isMarkushevichBasis_single_evalCLM`, `PaperLib.lp.isShrinkingMarkushevichSystem_single_evalCLM`, `PaperLib.lp.not_isShrinkingMarkushevichSystem_single_evalCLM_one`, `PaperLib.lp.isMarkushevichBasis_not_isShrinkingMarkushevichSystem_one_real`, `PaperLib.lp.forall_not_isShrinkingMarkushevichSystem_one`, `PaperLib.lp.not_exists_isShrinkingMarkushevichSystem_one_real`.

**Sources**: [Hájek, Montesinos Santalucía, Vanderwerff & Zizler 2007](https://doi.org/10.1007/978-0-387-68915-9), *Biorthogonal Systems in Banach Spaces*; [Lindenstrauss & Tzafriri 1977](https://doi.org/10.1007/978-3-642-66557-8), *Classical Banach Spaces I*; [Megginson 1998](https://doi.org/10.1007/978-1-4612-0603-3), *An Introduction to Banach Space Theory*; [Bessaga & Pełczyński 1958](https://doi.org/10.4064/sm-17-2-151-164), *On bases and unconditional convergence of series in Banach spaces*; [Namioka & Phelps 1975](https://doi.org/10.1215/s0012-7094-75-04261-1), *Banach spaces which are Asplund spaces*; [Godefroy, Troyanski, Whitfield & Zizler 1983](https://doi.org/10.1016/0022-1236(83)90073-3), *Smoothness in weakly compactly generated Banach spaces*


### Weakly Continuous Paths and Weak Convergence in Bochner `Lp` Spaces

`PaperLib.Analysis.Normed.WeaklyContinuousPaths` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Normed/WeaklyContinuousPaths.lean) · 66 public theorems · 16 definitions · 843 lines

This module develops the locally convex space `NormedSpace.WeaklyContinuousPath K E` of weakly continuous maps from a topological space `K` into a real seminormed or normed space `E`, together with its specialization `NormedSpace.WeaklyContinuousOnIcc T E` on a compact interval `[0, T]` and weak convergence `NormedSpace.TendstoWeakLp` in Bochner spaces `MeasureTheory.Lp E p μ`.

**Main declarations**

- `NormedSpace.WeaklyContinuousPath`, `NormedSpace.WeaklyContinuousPath.continuous_comp_dual`, `NormedSpace.WeaklyContinuousPath.continuous_toWeakSpace`, `NormedSpace.WeaklyContinuousPath.continuous_toWeakSpace_iff`, `NormedSpace.WeaklyContinuousPath.ofContinuousToWeakSpace`, `NormedSpace.WeaklyContinuousPath.equivContinuousWeakSpace`
- `NormedSpace.WeaklyContinuousPath.const`, `NormedSpace.WeaklyContinuousPath.ofContinuousMap`, `NormedSpace.WeaklyContinuousPath.injective_ofContinuousMap`, `NormedSpace.WeaklyContinuousPath.eval`, `NormedSpace.WeaklyContinuousPath.pairEval`
- `NormedSpace.WeaklyContinuousPath.dualSeminorm`, `NormedSpace.WeaklyContinuousPath.dualSeminorm_eq_iSup`, `NormedSpace.WeaklyContinuousPath.dualSeminormFamily`, `NormedSpace.WeaklyContinuousPath.withSeminorms_dualSeminormFamily`, `NormedSpace.WeaklyContinuousPath.t2Space_weaklyContinuousPath`, `NormedSpace.WeaklyContinuousPath.tendsto_iff_forall_dual`, `NormedSpace.WeaklyContinuousPath.continuous_pairEval`, `NormedSpace.WeaklyContinuousPath.continuous_ofContinuousMap`, `NormedSpace.WeaklyContinuousPath.continuous_eval_weakSpace`
- `NormedSpace.WeaklyContinuousOnIcc`
- `NormedSpace.TendstoWeakLp`, `NormedSpace.tendstoWeakLp_iff_tendsto_toWeakSpace`, `NormedSpace.TendstoWeakLp.of_tendsto`, `NormedSpace.TendstoWeakLp.unique`, `NormedSpace.TendstoWeakLpPairing`, `NormedSpace.tendstoWeakLp_two_iff_pairing`, `NormedSpace.TendstoWeakLpPairing.of_tendsto`
- Non-degenerate witnesses: `NormedSpace.WeaklyContinuousPath.parabolaPath`, `NormedSpace.WeaklyContinuousPath.dualSeminorm_parabolaPath_proj_zero`, `NormedSpace.WeaklyContinuousPath.dualSeminorm_parabolaPath_proj_one`, `NormedSpace.WeaklyContinuousPath.approxParabolaPath`, `NormedSpace.WeaklyContinuousPath.tendsto_approxParabolaPath`, `NormedSpace.WeaklyContinuousPath.unitIntervalStepFun`, `NormedSpace.WeaklyContinuousPath.not_weaklyContinuous_unitIntervalStepFun`

**Sources**: [Hytönen, van Neerven, Veraar & Weis 2016](https://doi.org/10.1007/978-3-319-48520-1), *Analysis in Banach Spaces*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Brooks & Dinculeanu 1977](https://doi.org/10.1016/s0001-8708(77)80017-0), *Weak compactness in spaces of bochner integrable functions and applications*; [Ghoussoub & Saab 1984](https://doi.org/10.2140/pjm.1984.110.65), *Weak compactness in spaces of Bochner integrable functions and the Radon-Nikodým property*; [Andrews 1981](https://doi.org/10.2140/pjm.1981.92.257), *Representation of compact and weakly compact operators on the space of Bochner integrable functions*; [Andrews 1979](https://doi.org/10.1007/bf01406706), *Dunford-Pettis sets in the space of Bochner integrable functions*


### Diagonally Weighted $\ell_\infty$ Spaces and Matrix Measures

`PaperLib.Analysis.Normed.WeightedLinfty` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Normed/WeightedLinfty.lean) · 19 public theorems · 7 definitions · 336 lines

Formalizes the diagonally weighted $\ell_\infty$ Banach space `NormedSpace.WeightedLinfty ι η` (normed by $\|v\|_{\infty, [\eta]^{-1}} = \sup_i |v_i| / \eta_i$ for a strictly positive weight vector $\eta : \iota \to \mathbb{R}$) together with its isometric linear equivalence to `WithLp ∞ (ι → ℝ)`, induced continuous matrix operators, induced operator norm, and Lozinskii--Dahlquist matrix logarithmic norm under standard Lean axioms.

**Main declarations**

- `NormedSpace.WeightedLinfty`: vector space `ι → ℝ` equipped with the diagonally weighted $\ell_\infty$ norm $\|v\|_{\infty, [\eta]^{-1}} = \sup_i |v_i| / \eta_i$.
- `NormedSpace.weightedLinftyScaleEquiv` and `NormedSpace.weightedLinftyIso`: inverse-weight coordinatewise scaling equivalences `WeightedLinfty ι η ≃ₗ[ℝ] WithLp ∞ (ι → ℝ)` and `WeightedLinfty ι η ≃ₗᵢ[ℝ] WithLp ∞ (ι → ℝ)`.
- `NormedSpace.norm_weightedLinfty_eq` and `NormedSpace.norm_weightedLinfty_eq_sup'`: comparison with `Matrix.weightedInfNorm` and explicit maximum-ratio formula on nonempty finite index types.
- `NormedSpace.weightedLinftyCLM` and `NormedSpace.weightedLinftyIso_conj_weightedLinftyCLM`: induced continuous linear endomorphism on `WeightedLinfty ι η` for `A : Matrix ι ι ℝ` and its diagonal similarity conjugation to `Matrix.toLpCLM ∞`.
- `NormedSpace.norm_weightedLinftyCLM_eq_sup'` and `NormedSpace.logNorm_weightedLinftyCLM_eq_sup'`: explicit weighted row-sum formulas for the induced operator norm and logarithmic norm.
- `NormedSpace.weightedLinfty_finTwo_witness`: concrete non-degenerate `Fin 2` witness with non-uniform positive weights evaluating vector norm, operator norm, and logarithmic norm.

**Sources**: [Meyer-Nieberg 1991](https://doi.org/10.1007/978-3-642-76724-1), *Banach Lattices*; [Aliprantis & Burkinshaw 2006](https://doi.org/10.1007/978-1-4020-5008-4), *Positive Operators*; [Megginson 1998](https://doi.org/10.1007/978-1-4612-0603-3), *An Introduction to Banach Space Theory*; [Day 1941](https://doi.org/10.1090/s0002-9904-1941-07499-9), *Some more uniformly convex spaces*; [Koliha 1996](https://doi.org/10.1017/s0017089500031803), *A generalized Drazin inverse*; [Dor 1975](https://doi.org/10.2307/1971039), *On Projections in L1*


### Anisotropic Mixed `ℓ_p(ℓ_∞)` Weighted Trajectory Spaces

`PaperLib.Analysis.Normed.WeightedTrajectory.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Normed/WeightedTrajectory/Basic.lean) · 53 public theorems · 14 definitions · 717 lines

This module defines the anisotropic mixed $\ell_p(\ell_\infty)$ weighted trajectory space `PaperLib.NormedSpace.WeightedTrajectory` over arbitrary universe-polymorphic finite index types `ι` and `τ` under standard Lean axioms:

1. **Component supremum and anisotropic path norms**: `PaperLib.NormedSpace.compSupNorm`, `PaperLib.NormedSpace.pathNorm`, and `PaperLib.NormedSpace.pathDist`, together with their nonnegativity, definiteness, symmetry, homogeneity, and triangle-inequality properties.
2. **Positive fallback weights and `PiLp` scaling**: `PaperLib.NormedSpace.effKappa`, `PaperLib.NormedSpace.effLam`, and the linear equivalence `PaperLib.NormedSpace.WeightedTrajectory.scaleToModel` onto `PiLp (ENNReal.ofReal (max p 1))` of `PiLp ⊤`, equipping `WeightedTrajectory κ lam p` unconditionally with `NormedAddCommGroup`, `NormedSpace ℝ`, `FiniteDimensional ℝ`, `MeasurableSpace`, and `BorelSpace` instances that recover `pathNorm` and `pathDist` whenever `1 ≤ p` and all weights are positive.
3. **Dual pairing, dual norm, and gradient representation**: `PaperLib.NormedSpace.WeightedTrajectory.basisTrajectory`, the Euclidean pairing `PaperLib.NormedSpace.WeightedTrajectory.pathInner`, the continuous linear functional `PaperLib.NormedSpace.WeightedTrajectory.pathPairingCLM`, the conjugate dual norm `PaperLib.NormedSpace.WeightedTrajectory.pathDualNorm` (via `Real.conjExponent`), the explicit dual-norm maximizer `PaperLib.NormedSpace.WeightedTrajectory.pathDualMaximizer`, and the coordinate gradient `PaperLib.NormedSpace.WeightedTrajectory.pathGrad`.

**Main definitions**

- `PaperLib.NormedSpace.compSupNorm`, `PaperLib.NormedSpace.pathNorm`, `PaperLib.NormedSpace.pathDist`: time-weighted $\ell_\infty$ component seminorm and anisotropic mixed $\ell_p(\ell_\infty)$ path norm and distance.
- `PaperLib.NormedSpace.effKappa`, `PaperLib.NormedSpace.effLam`: strictly positive fallback weights coinciding with positive weights.
- `PaperLib.NormedSpace.WeightedTrajectory`: trajectory carrier `ι → τ → ℝ` equipped with unconditional `AddCommGroup`, `Module ℝ`, `FiniteDimensional ℝ`, `NormedAddCommGroup`, `NormedSpace ℝ`, `MeasurableSpace`, and `BorelSpace` instances.
- `PaperLib.NormedSpace.WeightedTrajectory.toRawLinearEquiv`, `PaperLib.NormedSpace.WeightedTrajectory.scaleToModel`: coordinate and `PiLp` scaling linear equivalences.
- `PaperLib.NormedSpace.WeightedTrajectory.basisTrajectory`, `PaperLib.NormedSpace.WeightedTrajectory.pathInner`, `PaperLib.NormedSpace.WeightedTrajectory.pathDualNorm`, `PaperLib.NormedSpace.WeightedTrajectory.pathDualMaximizer`, `PaperLib.NormedSpace.WeightedTrajectory.pathGrad`, `PaperLib.NormedSpace.WeightedTrajectory.pathPairingCLM`: basis trajectories, Euclidean pairing, conjugate dual norm, dual-norm maximizer, coordinate gradient, and dual CLM.

**Main results**

- `PaperLib.NormedSpace.compSupNorm_nonneg`, `PaperLib.NormedSpace.compSupNorm_eq_zero_iff`, `PaperLib.NormedSpace.compSupNorm_neg`, `PaperLib.NormedSpace.compSupNorm_smul`, `PaperLib.NormedSpace.compSupNorm_add_le`, `PaperLib.NormedSpace.pathNorm_nonneg`, `PaperLib.NormedSpace.pathDist_self`, `PaperLib.NormedSpace.pathDist_comm`: basic seminorm and metric properties.
- `PaperLib.NormedSpace.WeightedTrajectory.norm_eq_pathNorm`, `PaperLib.NormedSpace.WeightedTrajectory.dist_eq_pathDist`, `PaperLib.NormedSpace.WeightedTrajectory.pathNorm_eq_zero_iff`, `PaperLib.NormedSpace.WeightedTrajectory.pathNorm_smul`: agreement with `pathNorm` and `pathDist` when `1 ≤ p` and all weights are positive.
- `PaperLib.NormedSpace.WeightedTrajectory.eq_sum_basisTrajectory`, `PaperLib.NormedSpace.WeightedTrajectory.pathDualNorm_nonneg`, `PaperLib.NormedSpace.WeightedTrajectory.pathDualNorm_zero`, `PaperLib.NormedSpace.WeightedTrajectory.pathDualNorm_pos_of_ne_zero`, `PaperLib.NormedSpace.WeightedTrajectory.pathDualNorm_eq_zero_iff`, `PaperLib.NormedSpace.WeightedTrajectory.pathDualMaximizer_zero`, `PaperLib.NormedSpace.WeightedTrajectory.pathDualMaximizer_of_ne_zero`: basis expansion, pairing bilinearity, dual-norm definiteness, and explicit dual-norm maximizer formula.

**Sources**: Rudin 1987, *Real and Complex Analysis*; Rudin 1991, *Functional Analysis*


### Discrete Weighted Hardy Spaces on Rooted Trees: Geometry and Carrier

`PaperLib.Analysis.Normed.WeightedTreeHardy.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Normed/WeightedTreeHardy/Basic.lean) · 54 public theorems · 8 definitions · 819 lines

This module develops the geometric sphere setup on locally finite rooted trees and the carrier and complex vector-space structure of discrete weighted Hardy spaces $\mathbb{T}_{\sigma,p}$ ($0 \le p \le \infty$) on a locally finite rooted tree $(T, o)$. All results are proved unconditionally under standard Lean axioms:

1. **Rooted tree level spheres and cardinalities**: `PaperLib.SimpleGraph.levelSphere` $D_n = \{x \in V \mid \mathrm{edist}_T(o, x) = n\}$ (defined via `SimpleGraph.finite_metricSphere`) and `PaperLib.SimpleGraph.levelSphereCard` $c_n = |D_n|$ on locally finite graphs, together with bridges to `SimpleGraph.metricSphere` and `SimpleGraph.IsTree.levelFinset`, open-ball finiteness `PaperLib.SimpleGraph.finite_dist_lt`, and nonemptiness / positivity of $c_n$ on infinite locally finite trees.
2. **Positive vertex weights**: `PaperLib.SimpleGraph.WeightedTreeHardy.IsWeight` for strictly positive real functions $\sigma : V \to \mathbb{R}$ ($\sigma(x) > 0$ for all $x \in V$), closed under constant $1$, pointwise inversion, and pointwise division.
3. **Level $p$-means and membership predicates**: `PaperLib.SimpleGraph.WeightedTreeHardy.levelMean` $M_{\sigma,p}(n, f) = \left(\frac{1}{c_n} \sum_{|x|=n} \sigma(x)^p \|f(x)\|^p\right)^{1/p}$, `PaperLib.SimpleGraph.WeightedTreeHardy.MemWeightedTreeHardy`, and `PaperLib.SimpleGraph.WeightedTreeHardy.hardyNorm` $\|f\|_{\sigma,p}$, together with weight reduction to $\sigma \equiv 1$ and vector-space closure for all $p \in [0, \infty]$ (including Minkowski's inequality for $1 \le p < \infty$ and $p$-subadditivity for $0 < p \le 1$).
4. **Weighted and unweighted tree Hardy spaces**: the bundled structure `PaperLib.SimpleGraph.WeightedTreeHardy` ($\mathbb{T}_{\sigma,p}$) and unweighted specialization `PaperLib.SimpleGraph.WeightedTreeHardy.TreeHardy` ($\mathbb{T}_p = \mathbb{T}_{1,p}$), equipped with `FunLike`, `AddCommGroup`, and `Module ℂ` instances.

**Main definitions**

- `PaperLib.SimpleGraph.levelSphere`: finite level sphere $D_n$ around a root $o$.
- `PaperLib.SimpleGraph.levelSphereCard`: level sphere cardinality $c_n = |D_n|$.
- `PaperLib.SimpleGraph.WeightedTreeHardy.IsWeight`: strictly positive vertex weight predicate.
- `PaperLib.SimpleGraph.WeightedTreeHardy.levelMean`: level $p$-mean $M_{\sigma,p}(n, f)$.
- `PaperLib.SimpleGraph.WeightedTreeHardy.MemWeightedTreeHardy`: membership predicate for $\mathbb{T}_{\sigma,p}$ ($0 \le p \le \infty$).
- `PaperLib.SimpleGraph.WeightedTreeHardy.hardyNorm`: Hardy functional $\|f\|_{\sigma,p}$.
- `PaperLib.SimpleGraph.WeightedTreeHardy`: bundled discrete weighted Hardy space $\mathbb{T}_{\sigma,p}$.
- `PaperLib.SimpleGraph.WeightedTreeHardy.TreeHardy`: unweighted specialization $\mathbb{T}_p = \mathbb{T}_{1,p}$.

**Main results**

- `PaperLib.SimpleGraph.coe_levelSphere_eq_metricSphere`, `PaperLib.SimpleGraph.mem_levelSphere_edist`, `PaperLib.SimpleGraph.mem_levelSphere`, `PaperLib.SimpleGraph.levelSphere_eq_levelFinset`, `PaperLib.SimpleGraph.levelSphere_zero`, `PaperLib.SimpleGraph.levelSphereCard_zero`, `PaperLib.SimpleGraph.finite_dist_lt`, `PaperLib.SimpleGraph.levelSphere_nonempty`, `PaperLib.SimpleGraph.levelSphereCard_pos`: level-sphere bridges, open-ball finiteness, and sphere positivity on infinite trees.
- `PaperLib.SimpleGraph.WeightedTreeHardy.isWeight_one`, `PaperLib.SimpleGraph.WeightedTreeHardy.IsWeight.inv`, `PaperLib.SimpleGraph.WeightedTreeHardy.IsWeight.div`: closure of positive weights.
- `PaperLib.SimpleGraph.WeightedTreeHardy.levelMean_nonneg`, `PaperLib.SimpleGraph.WeightedTreeHardy.levelMean_rpow`, `PaperLib.SimpleGraph.WeightedTreeHardy.levelMean_zero`, `PaperLib.SimpleGraph.WeightedTreeHardy.levelMean_neg`, `PaperLib.SimpleGraph.WeightedTreeHardy.levelMean_smul`, `PaperLib.SimpleGraph.WeightedTreeHardy.levelMean_eq_one_mul`: algebraic and scaling laws for level $p$-means.
- `PaperLib.SimpleGraph.WeightedTreeHardy.levelMean_add_le_of_one_le`, `PaperLib.SimpleGraph.WeightedTreeHardy.levelMean_rpow_add_le_of_le_one`: Minkowski's inequality ($1 \le p$) and $p$-subadditivity ($0 < p \le 1$) for level means.
- `PaperLib.SimpleGraph.WeightedTreeHardy.memWeightedTreeHardy_iff_one_mul`, `PaperLib.SimpleGraph.WeightedTreeHardy.hardyNorm_eq_one_mul`, `PaperLib.SimpleGraph.WeightedTreeHardy.memWeightedTreeHardy_zero`, `PaperLib.SimpleGraph.WeightedTreeHardy.memWeightedTreeHardy_neg`, `PaperLib.SimpleGraph.WeightedTreeHardy.memWeightedTreeHardy_smul`, `PaperLib.SimpleGraph.WeightedTreeHardy.memWeightedTreeHardy_add`: weight reduction and complex vector-space closure for $\mathbb{T}_{\sigma,p}$.
- `PaperLib.SimpleGraph.WeightedTreeHardy.instFunLike`, `PaperLib.SimpleGraph.WeightedTreeHardy.instAddCommGroup`, `PaperLib.SimpleGraph.WeightedTreeHardy.instModuleComplex`: function-like, additive group, and $\mathbb{C}$-module instances on $\mathbb{T}_{\sigma,p}$.

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; Rudin 1987, *Real and Complex Analysis*


