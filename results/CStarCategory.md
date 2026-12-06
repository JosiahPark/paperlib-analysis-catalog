# C*-Category

Area `PaperLib.Analysis.CStarCategory` of DeepMind's PaperLib: 16 modules, 1,512 public theorems, 385 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AdditiveHilbertModule` | 93 | Additive-Hull Extension and Unitary Equivalence for Right Hilbert Modules |
| `AdditiveHull` | 99 | Intrinsic Additive Hull of a $C^*$-Category |
| `Adjointable` | 141 | Bounded Adjointable Operators and the $C^*$-Category $\mathsf{Hilb}(\mathcal{A})$ |
| `ApproximateProjectivity` | 23 | Approximate Projectivity and Compact-Identity Characterization |
| `Basic` | 91 | Foundations of $C^*$-Categories |
| `Bimodule` | 82 | Strong-$*$ Topology, Right Hilbert Bimodules, Idealizers, and Compact Multipliers |
| `Compact` | 100 | Compact Operators and the Yoneda Embedding |
| `DirectSum` | 91 | Infinite Multiplier Direct Sums and Compact Operator Decomposition |
| `FunctorCategory` | 65 | Functor $C^*$-Categories and Bounded Natural Transformations |
| `HilbertModule` | 94 | Right Hilbert Modules over $C^*$-Categories |
| `Ideal` | 59 | Sub-$C^*$-Categories, $C^*$-Ideals, Relative Topologies, and Equivalence |
| `IdempotentCompletion` | 92 | Idempotent Completion of $C^*$-Categories |
| `MatrixAlgebra` | 104 | Matrix $C^*$-Algebra of a $C^*$-Category |
| `Multiplier` | 154 | Multiplier $C^*$-Categories and the Ultrastrong Topology |
| `NonDegenerate` | 87 | Non-Degenerate $C^*$-Functors, Multiplier Equivalences, and Direct Sums |
| `Unitization` | 137 | Minimal Unitization of $C^*$-Categories |

### Additive-Hull Extension and Unitary Equivalence for Right Hilbert Modules

`PaperLib.Analysis.CStarCategory.AdditiveHilbertModule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CStarCategory/AdditiveHilbertModule.lean) · 93 public theorems · 37 definitions · 1,429 lines

Flags: 1 formalization caveat

This module develops Gram-matrix positivity for right Hilbert modules over a (possibly non-unital) complex $C^*$-category `A`, extends right Hilbert modules from `A` to the intrinsic additive hull `A.additiveHull`, restricts right Hilbert modules from `A.additiveHull` to `A`, and constructs the unitary equivalence `A.hilbCategory ≃ᵤ A.additiveHull.hilbCategory`.

**Main declarations**

- `CStarCategory.endMatrixToOp`, `CStarCategory.endMatrixToOp_injective`, `CStarCategory.norm_endMatrixToOp`, `CStarCategory.LargeRightHilbertModule.gramMatrix`, `CStarCategory.LargeRightHilbertModule.gramMatrix_nonneg`, `CStarCategory.RightHilbertModule.gramMatrix`, `CStarCategory.RightHilbertModule.gramMatrix_nonneg`
- `CStarCategory.LargeRightHilbertModule.AdditiveHullSpace`, `CStarCategory.LargeRightHilbertModule.extendAdditiveHull`, `CStarCategory.RightHilbertModule.extendAdditiveHull`
- `CStarCategory.LargeRightHilbertModule.restrictAdditiveHull`, `CStarCategory.RightHilbertModule.restrictAdditiveHull`
- `CStarCategory.extendAdditiveHullHilbFunctor`, `CStarCategory.restrictAdditiveHullHilbFunctor`, `CStarCategory.hilbAdditiveHullEquiv`
- `CStarCategory.gramMatrix_nonneg_complex_witness`, `CStarCategory.not_nonneg_endMatrix_complex_witness`

**Literature-linked results**

- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.AdditiveHilbertModule (Additive-Hull Extension and Unitary Equivalence for Right Hilbert Modules). (15 declarations; Ghez, Lima & Roberts 1985; Paschke 1973; Brown 1977)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.AdditiveHilbertModule (Additive-Hull Extension and Unitary Equivalence for Right Hilbert Modules). (15 declarations; Ghez, Lima & Roberts 1985; Paschke 1973; Brown 1977)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.AdditiveHilbertModule (Additive-Hull Extension and Unitary Equivalence for Right Hilbert Modules). (15 declarations; Ghez, Lima & Roberts 1985; Paschke 1973; Brown 1977)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.AdditiveHilbertModule (Additive-Hull Extension and Unitary Equivalence for Right Hilbert Modules). (15 declarations; Ghez, Lima & Roberts 1985; Paschke 1973; Brown 1977)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.AdditiveHilbertModule (Additive-Hull Extension and Unitary Equivalence for Right Hilbert Modules). (15 declarations; Ghez, Lima & Roberts 1985; Paschke 1973; Brown 1977)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.AdditiveHilbertModule (Additive-Hull Extension and Unitary Equivalence for Right Hilbert Modules). (15 declarations; Ghez, Lima & Roberts 1985; Paschke 1973; Brown 1977)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.AdditiveHilbertModule (Additive-Hull Extension and Unitary Equivalence for Right Hilbert Modules). (3 declarations; Ghez, Lima & Roberts 1985; Paschke 1973; Brown 1977)

**Sources**: [Lance 1995](https://doi.org/10.1017/cbo9780511526206), *Hilbert C*-Modules*; [Blackadar 2006](https://doi.org/10.1007/3-540-28517-2), *Operator Algebras*; [Ghez, Lima & Roberts 1985](https://doi.org/10.2140/pjm.1985.120.79), *W*-categories*; [Paschke 1973](https://doi.org/10.1090/s0002-9947-1973-0355613-0), *Inner product modules over B*-algebras*; [Brown 1977](https://doi.org/10.2140/pjm.1977.71.335), *Stable isomorphism of hereditary subalgebras of C*-algebras*


### Intrinsic Additive Hull of a $C^*$-Category

`PaperLib.Analysis.CStarCategory.AdditiveHull` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CStarCategory/AdditiveHull.lean) · 99 public theorems · 26 definitions · 1,401 lines

Flags: 1 formalization caveat

This module constructs the intrinsic additive hull `A.additiveHull` of a (possibly non-unital) complex $C^*$-category `A`, proves that the singleton inclusion `A.toAdditiveHull` is full, faithful, and isometric, develops finite $*$-direct sums (`CStarCategory.IsDirectSum`) with automatic pairwise orthogonality and uniqueness up to unitary isomorphism, and proves the universal property (`CStarFunctor.liftAdditiveHull`) extending any $C^*$-functor into a unital $C^*$-category with finite $*$-direct sums uniquely up to natural unitary isomorphism (`CStarFunctor.liftAdditiveHullChangeSumIso`), together with `[Nontrivial]` witnesses.

**Main declarations**

- `CStarCategory.AdditiveHullHom`, `CStarCategory.additiveHull`, `CStarCategory.instHasIdentitiesAdditiveHull`, `CStarCategory.additiveHull_isUnital_iff`
- `CStarCategory.toAdditiveHull`, `CStarCategory.toAdditiveHull_isFaithful`, `CStarCategory.toAdditiveHull_isFull`, `CStarCategory.toAdditiveHull_norm_map`
- `CStarCategory.IsDirectSum`, `CStarCategory.starHom_comp_eq_zero_of_sum_comp_starHom_eq_idObj`, `CStarCategory.directSumUnitaryIso`, `CStarCategory.AdditiveHull.isDirectSum_inSingleton`
- `CStarFunctor.liftAdditiveHull`, `CStarFunctor.liftAdditiveHullUnitaryIso`, `CStarFunctor.liftAdditiveHull_unique`, `CStarFunctor.liftAdditiveHullChangeSumIso`, `CStarFunctor.liftAdditiveHull_changeSum_naturality`
- `CStarCategory.isDirectSum_inSingleton_complex_witness`, `CStarCategory.not_isDirectSum_zero_complex_witness`, `CStarCategory.not_isUnital_additiveHull_zeroAtInfty_nat`

**Literature-linked results**

- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.AdditiveHull (Intrinsic Additive Hull of a C*-Category). (15 declarations; Ghez, Lima & Roberts 1985; Doplicher & Roberts 1989; Brown 1977)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.AdditiveHull (Intrinsic Additive Hull of a C*-Category). (15 declarations; Ghez, Lima & Roberts 1985; Doplicher & Roberts 1989; Brown 1977)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.AdditiveHull (Intrinsic Additive Hull of a C*-Category). (15 declarations; Ghez, Lima & Roberts 1985; Doplicher & Roberts 1989; Brown 1977)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.AdditiveHull (Intrinsic Additive Hull of a C*-Category). (15 declarations; Ghez, Lima & Roberts 1985; Doplicher & Roberts 1989; Brown 1977)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.AdditiveHull (Intrinsic Additive Hull of a C*-Category). (15 declarations; Ghez, Lima & Roberts 1985; Doplicher & Roberts 1989; Brown 1977)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.AdditiveHull (Intrinsic Additive Hull of a C*-Category). (15 declarations; Ghez, Lima & Roberts 1985; Doplicher & Roberts 1989; Brown 1977)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.AdditiveHull (Intrinsic Additive Hull of a C*-Category). (9 declarations; Ghez, Lima & Roberts 1985; Doplicher & Roberts 1989; Brown 1977)

**Sources**: [Blackadar 2006](https://doi.org/10.1007/3-540-28517-2), *Operator Algebras*; [Blackadar 1986](https://doi.org/10.1007/978-1-4613-9572-0), *K-Theory for Operator Algebras*; [Ghez, Lima & Roberts 1985](https://doi.org/10.2140/pjm.1985.120.79), *W*-categories*; [Doplicher & Roberts 1989](https://doi.org/10.1007/bf01388849), *A new duality theory for compact groups*; [Brown 1977](https://doi.org/10.2140/pjm.1977.71.335), *Stable isomorphism of hereditary subalgebras of C*-algebras*


### Bounded Adjointable Operators and the $C^*$-Category $\mathsf{Hilb}(\mathcal{A})$

`PaperLib.Analysis.CStarCategory.Adjointable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CStarCategory/Adjointable.lean) · 141 public theorems · 37 definitions · 1,467 lines

This module constructs the unital $C^*$-categories of bounded adjointable operators between (large and small) right Hilbert modules over a possibly non-unital $C^*$-category `A : CStarCategory.{u, v}`, establishes the vector positivity criterion, positive operator inner-product inequalities, and surjective inner-product-preserving unitary criterion, constructs finite $*$-direct sums and projection splittings proving that `A.hilbCategory` admits all finite $*$-direct sums and is idempotent complete, and defines finitely generated free and projective right Hilbert `A`-modules.

**Main declarations**

- `CStarCategory.LargeAdjointableOp`, `CStarCategory.LargeAdjointableOp.ofAdjoint`, `CStarCategory.LargeAdjointableOp.map_act_of_isAdjoint`, `CStarCategory.LargeAdjointableOp.adj_unique`, `CStarCategory.hilbLargeCategory`, `CStarCategory.hilbLargeCategory_nonneg_iff`
- `CStarCategory.AdjointableOp`, `CStarCategory.AdjointableOp.toLarge`, `CStarCategory.AdjointableOp.ofLarge`, `CStarCategory.AdjointableOp.toLargeLinearIsometryEquiv`, `CStarCategory.hilbCategory`, `CStarCategory.instHasIdentitiesHilbCategory`
- `CStarCategory.AdjointableOp.nonneg_iff_inner_nonneg`, `CStarCategory.AdjointableOp.inner_app_le_norm_smul`, `CStarCategory.AdjointableOp.norm_inner_app_le_of_le`, `CStarCategory.AdjointableOp.inner_app_self_le_norm_sq_smul`, `CStarCategory.AdjointableOp.isUnitary_iff`, `CStarCategory.AdjointableOp.unitaryIsoOfSurjectiveInnerPreserving`
- `CStarCategory.HasFiniteDirectSums`, `CStarCategory.LargeRightHilbertModule.DirectSumSpace`, `CStarCategory.LargeRightHilbertModule.directSum`, `CStarCategory.LargeRightHilbertModule.directSumIn`, `CStarCategory.RightHilbertModule.directSum`, `CStarCategory.RightHilbertModule.directSumIn`, `CStarCategory.RightHilbertModule.isDirectSum_directSum`, `CStarCategory.hasFiniteDirectSums_hilbCategory`
- `CStarCategory.RightHilbertModule.rangeSubmodule`, `CStarCategory.RightHilbertModule.rangeModule`, `CStarCategory.RightHilbertModule.rangeIncl`, `CStarCategory.RightHilbertModule.kerModule`, `CStarCategory.RightHilbertModule.rangeKerIso`, `CStarCategory.isIdempotentComplete_hilbCategory`
- `CStarCategory.RightHilbertModule.IsFinGenFree`, `CStarCategory.RightHilbertModule.IsFinGenProjective`, `CStarCategory.RightHilbertModule.IsFinGenFree.isFinGenProjective`, `CStarCategory.RightHilbertModule.isFinGenProjective_iff_isometry_to_free`
- `CStarCategory.hilbCategory_complex_witnesses`, `CStarCategory.not_hasFiniteDirectSums_ofCStarAlgebra_complex`, `CStarCategory.isFinGenProjective_not_isFinGenFree_prod_complex`

**Literature-linked results**

- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.Adjointable (Bounded Adjointable Operators and the C*-Category C*). (15 declarations; Ghez, Lima & Roberts 1985; Paschke 1973; Brown 1977)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.Adjointable (Bounded Adjointable Operators and the C*-Category C*). (15 declarations; Ghez, Lima & Roberts 1985; Paschke 1973; Brown 1977)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.Adjointable (Bounded Adjointable Operators and the C*-Category C*). (15 declarations; Ghez, Lima & Roberts 1985; Paschke 1973; Brown 1977)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.Adjointable (Bounded Adjointable Operators and the C*-Category C*). (15 declarations; Ghez, Lima & Roberts 1985; Paschke 1973; Brown 1977)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.Adjointable (Bounded Adjointable Operators and the C*-Category C*). (15 declarations; Ghez, Lima & Roberts 1985; Paschke 1973; Brown 1977)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.Adjointable (Bounded Adjointable Operators and the C*-Category C*). (15 declarations; Ghez, Lima & Roberts 1985; Paschke 1973; Brown 1977)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.Adjointable (Bounded Adjointable Operators and the C*-Category C*). (15 declarations; Ghez, Lima & Roberts 1985; Paschke 1973; Brown 1977)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.Adjointable (Bounded Adjointable Operators and the C*-Category C*). (15 declarations; Ghez, Lima & Roberts 1985; Paschke 1973; Brown 1977)
- … 2 more in `data/results.jsonl.gz`

**Sources**: [Lance 1995](https://doi.org/10.1017/cbo9780511526206), *Hilbert C*-Modules*; [Blackadar 2006](https://doi.org/10.1007/3-540-28517-2), *Operator Algebras*; [Ghez, Lima & Roberts 1985](https://doi.org/10.2140/pjm.1985.120.79), *W*-categories*; [Paschke 1973](https://doi.org/10.1090/s0002-9947-1973-0355613-0), *Inner product modules over B*-algebras*; [Brown 1977](https://doi.org/10.2140/pjm.1977.71.335), *Stable isomorphism of hereditary subalgebras of C*-algebras*


### Approximate Projectivity and Compact-Identity Characterization

`PaperLib.Analysis.CStarCategory.ApproximateProjectivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CStarCategory/ApproximateProjectivity.lean) · 23 public theorems · 3 definitions · 921 lines

This module proves Brown's dense-ideal approximate unit lemma for non-unital $C^*$-algebras, the additive-hull rank-one identity (`\label{compactadd}`), the Gram-matrix square-root sum-of-squares decomposition for `r^* ∘ r` and existence of an increasing approximate unit of $\mathcal{K}(E)$ consisting of finite sums of single-rank squares $\sum_k \theta_{x_k}^{g_k, g_k}$ (`\label{compactapprox}`), Blecher's approximate free generation theorem (`\label{approxff}`, `\label{thm:csc-blecher-approx-free}`), and the characterization that a right Hilbert module has compact identity iff it is finitely generated projective (unconditional forward direction; converse under `[A.HasIdentities]`, `\label{compactidfgp}`, `\label{prop:csc-compact-id-fgp}`), together with `[Nontrivial]` non-vacuity and sharpness witnesses.

**Main declarations**

- Brown's dense-ideal approximate unit: `CStarAlgebra.exists_increasingApproximateUnit_star_mul_self_of_dense`, `CStarAlgebra.exists_increasingApproximateUnit_mem_twoSidedIdeal`
- Additive-hull finite-rank extension (`\label{compactadd}`): `CStarCategory.extendAdditiveHullHilbFunctor_isFaithful`, `CStarCategory.rankOne_extendAdditiveHull`, `CStarCategory.rankOne_extendAdditiveHull_eq_sum`, `CStarCategory.rankOne_extendAdditiveHull_app_unitMap`
- Compact approximate units (`\label{compactapprox}`): `CStarCategory.star_comp_self_sum_rankOne`, `CStarCategory.AdjointableOp.finiteRankIdeal`, `CStarCategory.AdjointableOp.dense_finiteRankIdeal`, `CStarCategory.exists_approxUnit_sum_rankOne`
- Blecher approximate free generation (`\label{approxff}`, `\label{thm:csc-blecher-approx-free}`): `CStarCategory.AdjointableOp.blecherFreeOp`, `CStarCategory.AdjointableOp.blecherFreeOp_isCompact`, `CStarCategory.AdjointableOp.blecherFreeOp_comp_symm`, `CStarCategory.exists_net_blecher_tendstoStrong`
- Compact identity iff finitely generated projective (`\label{compactidfgp}`, `\label{prop:csc-compact-id-fgp}`): `CStarCategory.isFinGenProjective_of_isCompact_id`, `CStarCategory.isCompact_id_of_isFinGenProjective`, `CStarCategory.isCompact_id_iff_isFinGenProjective`
- Witnesses: `CStarCategory.blecherFreeOp_complex_witness`, `CStarCategory.not_isFinGenProjective_iDirectSum_nat_complex`, `CStarCategory.isFinGenProjective_not_isCompact_id_zeroAtInfty_nat`, `CStarCategory.brown_dense_ideal_approxUnit_witness`

**Literature-linked results**

- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.ApproximateProjectivity (Approximate Projectivity and Compact-Identity Characterization). (15 declarations; Ghez, Lima & Roberts 1985; Paschke 1973; Brown 1977)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.ApproximateProjectivity (Approximate Projectivity and Compact-Identity Characterization). (8 declarations; Ghez, Lima & Roberts 1985; Paschke 1973; Brown 1977)

**Sources**: [Lance 1995](https://doi.org/10.1017/cbo9780511526206), *Hilbert C*-Modules*; [Blackadar 2006](https://doi.org/10.1007/3-540-28517-2), *Operator Algebras*; [Ghez, Lima & Roberts 1985](https://doi.org/10.2140/pjm.1985.120.79), *W*-categories*; [Paschke 1973](https://doi.org/10.1090/s0002-9947-1973-0355613-0), *Inner product modules over B*-algebras*; [Brown 1977](https://doi.org/10.2140/pjm.1977.71.335), *Stable isomorphism of hereditary subalgebras of C*-algebras*


### Foundations of $C^*$-Categories

`PaperLib.Analysis.CStarCategory.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CStarCategory/Basic.lean) · 91 public theorems · 32 definitions · 1,271 lines

This module develops the foundational theory of (possibly non-unital) universe-polymorphic complex $C^*$-categories, unitality, opposite and single-object $C^*$-categories, $C^*$-functors (with automatic contractivity, isometric faithfulness, and uniqueness of the $C^*$-norm), isometries, unitaries, projections, polar modification of invertible morphisms to unitaries, Cohen–Hewitt-style factorization of morphisms, and convergence along endomorphism approximate units.

**Main declarations**

- `BanachStarCategory`, `BanachStarCategory.op`, `CStarCategory`, `CStarCategory.ofSpectrumNonneg`
- `CStarCategory.HasIdentities`, `CStarCategory.IsUnital`, `CStarCategory.op`, `CStarCategory.ofCStarAlgebra`
- `CStarFunctor`, `CStarFunctor.IsUnitalFunctor`, `CStarFunctor.IsFaithful`, `CStarFunctor.IsFull`, `CStarFunctor.norm_map_le`, `CStarFunctor.norm_map_eq_of_faithful`, `CStarFunctor.isometry_map_of_faithful`, `CStarCategory.norm_unique`
- `CStarCategory.IsIsometry`, `CStarCategory.IsUnitary`, `CStarCategory.IsStarProjection`, `CStarCategory.IsIso`, `CStarCategory.UnitaryIso`, `CStarCategory.UnitaryEquivalence`, `CStarCategory.iso_polar_isUnitary`
- `CStarCategory.exists_comp_right_eq`, `CStarCategory.exists_comp_left_eq`, `CStarCategory.tendsto_comp_approxUnit_right`, `CStarCategory.tendsto_comp_approxUnit_left`

**Literature-linked results**

- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.Basic (Foundations of C*-Categories). (15 declarations; Ghez, Lima & Roberts 1985; Doplicher & Roberts 1989; Brown 1977)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.Basic (Foundations of C*-Categories). (15 declarations; Ghez, Lima & Roberts 1985; Doplicher & Roberts 1989; Brown 1977)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.Basic (Foundations of C*-Categories). (15 declarations; Ghez, Lima & Roberts 1985; Doplicher & Roberts 1989; Brown 1977)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.Basic (Foundations of C*-Categories). (15 declarations; Ghez, Lima & Roberts 1985; Doplicher & Roberts 1989; Brown 1977)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.Basic (Foundations of C*-Categories). (15 declarations; Ghez, Lima & Roberts 1985; Doplicher & Roberts 1989; Brown 1977)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.Basic (Foundations of C*-Categories). (15 declarations; Ghez, Lima & Roberts 1985; Doplicher & Roberts 1989; Brown 1977)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.Basic (Foundations of C*-Categories). (1 declaration; Ghez, Lima & Roberts 1985; Doplicher & Roberts 1989; Brown 1977)

**Sources**: [Blackadar 2006](https://doi.org/10.1007/3-540-28517-2), *Operator Algebras*; [Blackadar 1986](https://doi.org/10.1007/978-1-4613-9572-0), *K-Theory for Operator Algebras*; [Ghez, Lima & Roberts 1985](https://doi.org/10.2140/pjm.1985.120.79), *W*-categories*; [Doplicher & Roberts 1989](https://doi.org/10.1007/bf01388849), *A new duality theory for compact groups*; [Brown 1977](https://doi.org/10.2140/pjm.1977.71.335), *Stable isomorphism of hereditary subalgebras of C*-algebras*


### Strong-$*$ Topology, Right Hilbert Bimodules, Idealizers, and Compact Multipliers

`PaperLib.Analysis.CStarCategory.Bimodule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CStarCategory/Bimodule.lean) · 82 public theorems · 27 definitions · 1,482 lines

Flags: 3 formalization caveats

Develops the strong-$*$ topology on adjointable operators over a $C^*$-category `A`, its coincidence on norm-bounded subsets with the `kHilbIdeal`-relative topology, right Hilbert bimodules and non-degeneracy, unique extension from $C^*$-ideals, `A.multiplier ≃ᵤ idealizerSubcategory F hF`, `A.kHilbCategory.multiplier ≃ᵤ A.hilbCategory`, and bimodule non-degeneracy disambiguation.

**Main declarations**

- `AdjointableOp.strongTopology`, `AdjointableOp.TendstoStrong`, `AdjointableOp.tendstoStrong_iff_tendstoRelative_of_bdd`, `AdjointableOp.induced_strongTopology_eq_relativeTopology_of_isBounded`, `CStarFunctor.IsStrongContinuousOnBounded`
- `CStarCategory.RightHilbertBimodule`, `CStarFunctor.bimoduleActionSpan`, `CStarFunctor.IsNonDegenerateBimodule`, `CStarCategory.kHilbIncl_isNonDegenerateBimodule`, `CStarFunctor.isNonDegenerateBimodule_iff_tendsto_approxUnit`, `CStarFunctor.isNonDegenerateBimodule_iff_tendstoStrong_approxUnit`
- `CStarFunctor.extendFromIdealToHilb`, `CStarFunctor.extendFromIdealToHilb_unique`, `CStarFunctor.extendFromIdealToHilb_isFaithful`, `CStarCategory.idealizerSubcategory`, `CStarFunctor.multiplierEquivIdealizer`
- `CStarCategory.hilbToMultiplierKHilb`, `CStarCategory.multiplierKHilbToHilb`, `CStarCategory.multiplierKHilbEquiv`, `CStarFunctor.isNonDegenerateBimodule_iff_isNonDegenerate_multiplierKHilb`
- Witnesses: `isStrongContinuousOnBounded_id_complex`, `not_isStrongContinuousOnBounded_yoneda_zeroAtInfty_nat`, `kHilbIncl_isNonDegenerateBimodule_complex`, `not_isNonDegenerateBimodule_zeroFunctor_complex`

**Literature-linked results**

- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.Bimodule (Strong-C* Topology, Right Hilbert Bimodules, Idealizers, and Compact Multipliers). (15 declarations; Ghez, Lima & Roberts 1985; Paschke 1973; Brown 1977)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.Bimodule (Strong-C* Topology, Right Hilbert Bimodules, Idealizers, and Compact Multipliers). (15 declarations; Ghez, Lima & Roberts 1985; Paschke 1973; Brown 1977)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.Bimodule (Strong-C* Topology, Right Hilbert Bimodules, Idealizers, and Compact Multipliers). (15 declarations; Ghez, Lima & Roberts 1985; Paschke 1973; Brown 1977)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.Bimodule (Strong-C* Topology, Right Hilbert Bimodules, Idealizers, and Compact Multipliers). (15 declarations; Ghez, Lima & Roberts 1985; Paschke 1973; Brown 1977)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.Bimodule (Strong-C* Topology, Right Hilbert Bimodules, Idealizers, and Compact Multipliers). (15 declarations; Ghez, Lima & Roberts 1985; Paschke 1973; Brown 1977)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.Bimodule (Strong-C* Topology, Right Hilbert Bimodules, Idealizers, and Compact Multipliers). (7 declarations; Ghez, Lima & Roberts 1985; Paschke 1973; Brown 1977)

**Sources**: [Lance 1995](https://doi.org/10.1017/cbo9780511526206), *Hilbert C*-Modules*; [Blackadar 2006](https://doi.org/10.1007/3-540-28517-2), *Operator Algebras*; [Ghez, Lima & Roberts 1985](https://doi.org/10.2140/pjm.1985.120.79), *W*-categories*; [Paschke 1973](https://doi.org/10.1090/s0002-9947-1973-0355613-0), *Inner product modules over B*-algebras*; [Brown 1977](https://doi.org/10.2140/pjm.1977.71.335), *Stable isomorphism of hereditary subalgebras of C*-algebras*


### Compact Operators and the Yoneda Embedding

`PaperLib.Analysis.CStarCategory.Compact` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CStarCategory/Compact.lean) · 100 public theorems · 23 definitions · 1,291 lines

This module develops compact operators between right Hilbert modules over a possibly non-unital $C^*$-category `A : CStarCategory.{u, v}`, constructs the essential $C^*$-ideal `CStarCategory.kHilbIdeal A` and compact subcategory `CStarCategory.kHilbCategory A`, proves the Yoneda embedding `CStarCategory.yonedaFunctor A`, the unital equivalence `A.additiveHull.idempotentCompletion ≃ᵤ A.fgProjCategory`, the isometric Yoneda isomorphism `AdjointableOp.yonedaCompactEquiv`, and generation of `A.kHilbIdeal` by the image of the Yoneda embedding.

**Main declarations**

- Dense extensions (`\label{densextend}`): `CStarCategory.extendCLMOfDenseSubmodule`, `CStarCategory.extendLinearIsometryOfDenseSubmodule`, `CStarCategory.extendLinearIsometryEquivOfDenseSubmodule`
- Compact operators & essential ideal: `CStarCategory.AdjointableOp.rankOne`, `CStarCategory.AdjointableOp.finiteRankSubmodule`, `CStarCategory.AdjointableOp.compactSubmodule`, `CStarCategory.AdjointableOp.IsCompact`, `CStarCategory.kHilbIdeal`, `CStarCategory.kHilbIdeal_isEssential`, `CStarCategory.kHilbCategory`, `CStarCategory.kHilbIncl`, `CStarCategory.AdjointableOp.tendsto_app_of_approxUnit_compact`
- Yoneda embedding & projective modules: `CStarCategory.yonedaFunctor`, `CStarCategory.yonedaFunctor_isFaithful`, `CStarCategory.yonedaFunctor_norm_map`, `CStarCategory.range_yonedaFunctor_map`, `CStarCategory.yonedaCompactFunctor`, `CStarCategory.yonedaFunctor_isFull_of_hasIdentities`, `CStarCategory.fgProjCategory`, `CStarCategory.additiveHullIdempotentCompletionEquivFgProj`
- Yoneda lemma & ideal generation: `CStarCategory.AdjointableOp.yonedaOp`, `CStarCategory.AdjointableOp.yonedaCompactEquiv`, `CStarCategory.AdjointableOp.isRankOne_iff_factors_repModule`, `CStarCategory.kHilbIdeal_eq_generated_yoneda`
- Non-vacuity & sharpness witnesses: `CStarCategory.isCompact_id_repModule_complex`, `CStarCategory.not_isCompact_id_repModule_zeroAtInfty_nat`

**Literature-linked results**

- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.Compact (Compact Operators and the Yoneda Embedding). (15 declarations; Ghez, Lima & Roberts 1985; Paschke 1973; Brown 1977)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.Compact (Compact Operators and the Yoneda Embedding). (15 declarations; Ghez, Lima & Roberts 1985; Paschke 1973; Brown 1977)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.Compact (Compact Operators and the Yoneda Embedding). (15 declarations; Ghez, Lima & Roberts 1985; Paschke 1973; Brown 1977)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.Compact (Compact Operators and the Yoneda Embedding). (15 declarations; Ghez, Lima & Roberts 1985; Paschke 1973; Brown 1977)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.Compact (Compact Operators and the Yoneda Embedding). (15 declarations; Ghez, Lima & Roberts 1985; Paschke 1973; Brown 1977)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.Compact (Compact Operators and the Yoneda Embedding). (15 declarations; Ghez, Lima & Roberts 1985; Paschke 1973; Brown 1977)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.Compact (Compact Operators and the Yoneda Embedding). (10 declarations; Ghez, Lima & Roberts 1985; Paschke 1973; Brown 1977)

**Sources**: [Lance 1995](https://doi.org/10.1017/cbo9780511526206), *Hilbert C*-Modules*; [Blackadar 2006](https://doi.org/10.1007/3-540-28517-2), *Operator Algebras*; [Ghez, Lima & Roberts 1985](https://doi.org/10.2140/pjm.1985.120.79), *W*-categories*; [Paschke 1973](https://doi.org/10.1090/s0002-9947-1973-0355613-0), *Inner product modules over B*-algebras*; [Brown 1977](https://doi.org/10.2140/pjm.1977.71.335), *Stable isomorphism of hereditary subalgebras of C*-algebras*


### Infinite Multiplier Direct Sums and Compact Operator Decomposition

`PaperLib.Analysis.CStarCategory.DirectSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CStarCategory/DirectSum.lean) · 91 public theorems · 41 definitions · 1,485 lines

Flags: 1 formalization caveat

This module constructs arbitrary small-indexed $*$-direct sums of right Hilbert modules over a (possibly non-unital) complex $C^*$-category `A : CStarCategory.{u, v}`, proves completeness and small generation, establishes strong convergence of finite projections and the multiplier direct-sum property in $\mathcal{K}\mathsf{Hilb}(\mathcal{A})$, proves the norm-convergent rectangular compact operator decomposition `\label{prop:csc-compact-direct-sum}`(ii), and supplies `[Nontrivial]` positive, negative, and erratum counterexample witnesses.

**Main declarations**

- `LargeRightHilbertModule.DirectSumCarrier`, `RightHilbertModule.DirectSumCarrier`, `LargeRightHilbertModule.DirectSumVec`, `LargeRightHilbertModule.iDirectSum`, `LargeRightHilbertModule.iDirectSumIn`, `LargeRightHilbertModule.isSmallGenerated_iDirectSum`, `RightHilbertModule.iDirectSum`
- `RightHilbertModule.iDirectSumIn`, `RightHilbertModule.iDirectSumProj`, `RightHilbertModule.iDirectSumIn_isIsometry`, `RightHilbertModule.iDirectSumIn_orth`, `RightHilbertModule.iDirectSumFinProj`, `RightHilbertModule.tendsto_iDirectSumFinProj_app`, `RightHilbertModule.tendsto_iDirectSumFinProj_relativeTopology`
- `AdjointableOp.toKHilbMultiplier`, `hilbToKHilbMultiplier`, `RightHilbertModule.isMultiplierDirectSum_iDirectSum`
- `AdjointableOp.directSumBlockIn`, `AdjointableOp.directSumBlockProj`, `AdjointableOp.isometry_directSumBlockIn`, `AdjointableOp.tendsto_sum_directSumBlock_of_isCompact`, `AdjointableOp.compactSubmodule_iDirectSum_eq_topologicalClosure_span`, `AdjointableOp.tendsto_sum_finset_directSumBlock_of_finite_support`
- Witnesses: `isMultiplierDirectSum_iDirectSum_nat_complex`, `not_isCompact_id_iDirectSum_nat_complex`, `exists_isCompact_not_tendsto_sum_finset_directSumBlock`

**Literature-linked results**

- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.DirectSum (Infinite Multiplier Direct Sums and Compact Operator Decomposition). (15 declarations; Ghez, Lima & Roberts 1985; Paschke 1973; Brown 1977)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.DirectSum (Infinite Multiplier Direct Sums and Compact Operator Decomposition). (15 declarations; Ghez, Lima & Roberts 1985; Paschke 1973; Brown 1977)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.DirectSum (Infinite Multiplier Direct Sums and Compact Operator Decomposition). (15 declarations; Ghez, Lima & Roberts 1985; Paschke 1973; Brown 1977)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.DirectSum (Infinite Multiplier Direct Sums and Compact Operator Decomposition). (15 declarations; Ghez, Lima & Roberts 1985; Paschke 1973; Brown 1977)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.DirectSum (Infinite Multiplier Direct Sums and Compact Operator Decomposition). (15 declarations; Ghez, Lima & Roberts 1985; Paschke 1973; Brown 1977)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.DirectSum (Infinite Multiplier Direct Sums and Compact Operator Decomposition). (15 declarations; Ghez, Lima & Roberts 1985; Paschke 1973; Brown 1977)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.DirectSum (Infinite Multiplier Direct Sums and Compact Operator Decomposition). (1 declaration; Ghez, Lima & Roberts 1985; Paschke 1973; Brown 1977)

**Sources**: [Lance 1995](https://doi.org/10.1017/cbo9780511526206), *Hilbert C*-Modules*; [Blackadar 2006](https://doi.org/10.1007/3-540-28517-2), *Operator Algebras*; [Ghez, Lima & Roberts 1985](https://doi.org/10.2140/pjm.1985.120.79), *W*-categories*; [Paschke 1973](https://doi.org/10.1090/s0002-9947-1973-0355613-0), *Inner product modules over B*-algebras*; [Brown 1977](https://doi.org/10.2140/pjm.1977.71.335), *Stable isomorphism of hereditary subalgebras of C*-algebras*


### Functor $C^*$-Categories and Bounded Natural Transformations

`PaperLib.Analysis.CStarCategory.FunctorCategory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CStarCategory/FunctorCategory.lean) · 65 public theorems · 15 definitions · 1,031 lines

This module constructs the functor $C^*$-category `A.functorCategory B` ($\mathcal{B}^{\mathcal{A}}$) attached to any two (possibly non-unital) universe-polymorphic complex $C^*$-categories `A` and `B`, whose objects are $C^*$-functors `F : CStarFunctor A B` and whose morphisms are uniformly norm-bounded natural transformations `BoundedNatTrans F G` equipped with the supremum norm `‖η‖ = ⨆ x : A.Obj, ‖η.app x‖`, vertical composition, and objectwise involution.

**Main declarations**

- `BoundedNatTrans`, `BoundedNatTrans.norm_def`, `BoundedNatTrans.norm_app_le`, `BoundedNatTrans.norm_le_iff`, `BoundedNatTrans.comp`, `BoundedNatTrans.starHom`, `BoundedNatTrans.id`, `BoundedNatTrans.norm_starHom`, `BoundedNatTrans.norm_starHom_comp_self`
- `CStarCategory.functorBanachStarCategory`, `CStarCategory.functorCategory`, `CStarCategory.instHasIdentitiesFunctorCategory`, `CStarCategory.functorCategory_isUnital`
- `BoundedNatTrans.isStarProjection_iff`, `BoundedNatTrans.isIsometry_iff`, `BoundedNatTrans.isUnitary_iff`, `BoundedNatTrans.ofUnitaryFamily`, `BoundedNatTrans.unitaryIsoOfFamily`, `BoundedNatTrans.isIso_iff`, `BoundedNatTrans.isIso_iff_of_finite`
- `CStarCategory.UnitaryEquivalence.unitFunctorUnitaryIso`, `CStarCategory.UnitaryEquivalence.counitFunctorUnitaryIso`, `CStarFunctor.isFaithful_of_natIso`, `CStarFunctor.isFaithful_and_isUnitalFunctor_of_natIso`, `CStarCategory.UnitaryEquivalence.ofFunctorCategoryIso`, `CStarEquivalence.ofFunctorCategoryIso`, `CStarCategory.nonempty_unitaryEquivalence_iff_functorCategory_isIso`, `CStarCategory.nonempty_cstarEquivalence_iff_functorCategory_isIso`, `CStarCategory.nonempty_unitaryEquivalence_iff_exists_natIso`
- `CStarCategory.evalZeroAtInftyFunctor`, `CStarCategory.nontrivial_functorCategory_zeroAtInfty_complex`, `CStarCategory.isUnitary_and_not_isUnitary_functorCategory_witness`, `CStarCategory.not_nonempty_unitaryEquivalence_functorCategory_complex`

**Literature-linked results**

- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.FunctorCategory (Functor C*-Categories and Bounded Natural Transformations). (15 declarations; Ghez, Lima & Roberts 1985; Doplicher & Roberts 1989; Brown 1977)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.FunctorCategory (Functor C*-Categories and Bounded Natural Transformations). (15 declarations; Ghez, Lima & Roberts 1985; Doplicher & Roberts 1989; Brown 1977)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.FunctorCategory (Functor C*-Categories and Bounded Natural Transformations). (15 declarations; Ghez, Lima & Roberts 1985; Doplicher & Roberts 1989; Brown 1977)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.FunctorCategory (Functor C*-Categories and Bounded Natural Transformations). (15 declarations; Ghez, Lima & Roberts 1985; Doplicher & Roberts 1989; Brown 1977)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.FunctorCategory (Functor C*-Categories and Bounded Natural Transformations). (5 declarations; Ghez, Lima & Roberts 1985; Doplicher & Roberts 1989; Brown 1977)

**Sources**: [Blackadar 2006](https://doi.org/10.1007/3-540-28517-2), *Operator Algebras*; [Blackadar 1986](https://doi.org/10.1007/978-1-4613-9572-0), *K-Theory for Operator Algebras*; [Ghez, Lima & Roberts 1985](https://doi.org/10.2140/pjm.1985.120.79), *W*-categories*; [Doplicher & Roberts 1989](https://doi.org/10.1007/bf01388849), *A new duality theory for compact groups*; [Brown 1977](https://doi.org/10.2140/pjm.1977.71.335), *Stable isomorphism of hereditary subalgebras of C*-algebras*


### Right Hilbert Modules over $C^*$-Categories

`PaperLib.Analysis.CStarCategory.HilbertModule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CStarCategory/HilbertModule.lean) · 94 public theorems · 19 definitions · 1,309 lines

Flags: 3 formalization caveats

This module develops the theory of (large and small) right Hilbert modules over a possibly non-unital $C^*$-category `A : CStarCategory.{u, v}`: pre-Hilbert norm construction from $C^*$-category-valued inner products, boundedness of the right action, unitality of the action when `A` has identities, module Cauchy–Schwarz inequalities, closed Hilbert submodules and their complete lattice structure, explicit topological-closure descriptions of generated submodules, uniqueness of continuous natural maps on generating families, small-generated right Hilbert modules, representable modules, density of inner-product actions, convergence along endomorphism approximate units, Cohen–Hewitt module factorization, and non-vacuity and sharpness witnesses.

**Main declarations**

- `CStarCategory.preInner_comp_le`, `CStarCategory.norm_preInner_le`, `CStarCategory.normedSpaceCoreOfInner`, `CStarCategory.LargeRightHilbertModule`, `CStarCategory.LargeRightHilbertModule.ofInner`
- `CStarCategory.LargeRightHilbertModule.act_idObj`, `CStarCategory.LargeRightHilbertModule.norm_act_le`, `CStarCategory.LargeRightHilbertModule.actCLM`, `CStarCategory.LargeRightHilbertModule.inner_comp_inner_le`, `CStarCategory.LargeRightHilbertModule.norm_inner_le`, `CStarCategory.LargeRightHilbertModule.innerSL`
- `CStarCategory.HilbertSubmodule`, `CStarCategory.HilbertSubmodule.toLargeRightHilbertModule`, `CStarCategory.LargeRightHilbertModule.generatedSubmodule`, `CStarCategory.LargeRightHilbertModule.generatedSpan`, `CStarCategory.LargeRightHilbertModule.generatedSubmodule_sub_eq_topologicalClosure`, `CStarCategory.LargeRightHilbertModule.eq_on_of_eq_on_gen`
- `CStarCategory.LargeRightHilbertModule.IsSmallGenerated`, `CStarCategory.LargeRightHilbertModule.isSmallGenerated_of_small`, `CStarCategory.LargeRightHilbertModule.isSmallGenerated_of_small_obj`, `CStarCategory.RightHilbertModule`, `CStarCategory.RightHilbertModule.GenIdx`, `CStarCategory.repLargeModule`, `CStarCategory.repModule`
- `CStarCategory.LargeRightHilbertModule.dense_span_act_inner`, `CStarCategory.LargeRightHilbertModule.exists_act_eq_close`, `CStarCategory.LargeRightHilbertModule.exists_act_eq`, `CStarCategory.LargeRightHilbertModule.tendsto_act_approxUnit`
- `CStarCategory.isSmallGenerated_repModule_complex`, `CStarCategory.isSmallGenerated_repModule_zeroAtInfty_nat`, `CStarCategory.not_isSmallGenerated_discrete_type`

**Literature-linked results**

- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.HilbertModule (Right Hilbert Modules over C*-Categories). (15 declarations; Ghez, Lima & Roberts 1985; Paschke 1973; Brown 1977)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.HilbertModule (Right Hilbert Modules over C*-Categories). (15 declarations; Ghez, Lima & Roberts 1985; Paschke 1973; Brown 1977)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.HilbertModule (Right Hilbert Modules over C*-Categories). (15 declarations; Ghez, Lima & Roberts 1985; Paschke 1973; Brown 1977)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.HilbertModule (Right Hilbert Modules over C*-Categories). (15 declarations; Ghez, Lima & Roberts 1985; Paschke 1973; Brown 1977)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.HilbertModule (Right Hilbert Modules over C*-Categories). (15 declarations; Ghez, Lima & Roberts 1985; Paschke 1973; Brown 1977)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.HilbertModule (Right Hilbert Modules over C*-Categories). (15 declarations; Ghez, Lima & Roberts 1985; Paschke 1973; Brown 1977)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.HilbertModule (Right Hilbert Modules over C*-Categories). (4 declarations; Ghez, Lima & Roberts 1985; Paschke 1973; Brown 1977)

**Sources**: [Lance 1995](https://doi.org/10.1017/cbo9780511526206), *Hilbert C*-Modules*; [Blackadar 2006](https://doi.org/10.1007/3-540-28517-2), *Operator Algebras*; [Ghez, Lima & Roberts 1985](https://doi.org/10.2140/pjm.1985.120.79), *W*-categories*; [Paschke 1973](https://doi.org/10.1090/s0002-9947-1973-0355613-0), *Inner product modules over B*-algebras*; [Brown 1977](https://doi.org/10.2140/pjm.1977.71.335), *Stable isomorphism of hereditary subalgebras of C*-algebras*


### Sub-$C^*$-Categories, $C^*$-Ideals, Relative Topologies, and Equivalence

`PaperLib.Analysis.CStarCategory.Ideal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CStarCategory/Ideal.lean) · 59 public theorems · 17 definitions · 1,031 lines

This module develops sub-$C^*$-categories, two-sided $C^*$-ideals and their lattice and essentiality theory, the ideal-relative locally convex topology on morphism spaces, the equivalence between unitary equivalence and $C^*$-equivalence of unital $C^*$-categories via natural polar modification, and non-vacuity witnesses for essential ideals.

**Main declarations**

- `SubCStarCategory`, `SubCStarCategory.endStarSubalgebra`, `SubCStarCategory.toCStarCategory`, `SubCStarCategory.incl`, `SubCStarCategory.incl_isFaithful`, `SubCStarCategory.incl_isometry`, `SubCStarCategory.full`
- `CStarIdeal`, `CStarIdeal.toSubCStarCategory`, `CStarIdeal.toCStarCategory`, `CStarIdeal.incl`, `CStarIdeal.IsEssential`, `CStarIdeal.isEssential_iff_left`, `CStarIdeal.isEssential_iff_end`, `CStarIdeal.eq_bot_of_inf_eq_bot`, `CStarIdeal.ofCStarAlgebra`
- `CStarCategory.relativeTopology`, `CStarIdeal.relativeTopology`, `CStarIdeal.tendsto_relativeTopology_iff`, `CStarIdeal.norm_le_relativeTopology`, `CStarIdeal.continuous_comp_left_relativeTopology`, `CStarIdeal.continuous_comp_right_relativeTopology`, `CStarIdeal.continuous_starHom_relativeTopology`, `CStarIdeal.t2Space_relativeTopology_of_isEssential`
- `CStarEquivalence`, `CStarCategory.comp_cfc_eq_cfc_comp`, `CStarCategory.polar_naturality`, `CStarCategory.UnitaryEquivalence.toCStarEquivalence`, `CStarEquivalence.toUnitaryEquivalence`, `CStarCategory.nonempty_unitaryEquivalence_iff_nonempty_cstarEquivalence`
- `CStarIdeal.isEssential_top_ofCStarAlgebra_complex`, `CStarIdeal.not_isEssential_bot_ofCStarAlgebra_complex`, `CStarIdeal.zeroAtInftyUnitizationIdeal`, `CStarIdeal.isEssential_zeroAtInfty_unitization`

**Literature-linked results**

- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.Ideal (Sub-C*-Categories, C*-Ideals, Relative Topologies, and Equivalence). (15 declarations; Ghez, Lima & Roberts 1985; Doplicher & Roberts 1989; Brown 1977)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.Ideal (Sub-C*-Categories, C*-Ideals, Relative Topologies, and Equivalence). (15 declarations; Ghez, Lima & Roberts 1985; Doplicher & Roberts 1989; Brown 1977)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.Ideal (Sub-C*-Categories, C*-Ideals, Relative Topologies, and Equivalence). (15 declarations; Ghez, Lima & Roberts 1985; Doplicher & Roberts 1989; Brown 1977)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.Ideal (Sub-C*-Categories, C*-Ideals, Relative Topologies, and Equivalence). (14 declarations; Ghez, Lima & Roberts 1985; Doplicher & Roberts 1989; Brown 1977)

**Sources**: [Blackadar 2006](https://doi.org/10.1007/3-540-28517-2), *Operator Algebras*; [Blackadar 1986](https://doi.org/10.1007/978-1-4613-9572-0), *K-Theory for Operator Algebras*; [Ghez, Lima & Roberts 1985](https://doi.org/10.2140/pjm.1985.120.79), *W*-categories*; [Doplicher & Roberts 1989](https://doi.org/10.1007/bf01388849), *A new duality theory for compact groups*; [Brown 1977](https://doi.org/10.2140/pjm.1977.71.335), *Stable isomorphism of hereditary subalgebras of C*-algebras*


### Idempotent Completion of $C^*$-Categories

`PaperLib.Analysis.CStarCategory.IdempotentCompletion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CStarCategory/IdempotentCompletion.lean) · 92 public theorems · 22 definitions · 1,353 lines

Flags: 1 formalization caveat

This module develops projection splitting, idempotent (Karoubi) completeness, and the idempotent completion $\mathcal{A}^{\natural}$ (`CStarCategory.idempotentCompletion`) of a $C^*$-category $\mathcal{A}$. For any (possibly non-unital) $C^*$-category $\mathcal{A}$, its idempotent completion $\mathcal{A}^{\natural}$ has pairs $(x, p)$ of an object $x$ and a $*$-projection $p \in \mathcal{A}(x, x)$ as objects and corner subspaces $q \circ \mathcal{A}(x, y) \circ p$ as morphisms, forming an idempotent-complete unital $C^*$-category with identity morphisms $\mathrm{id}_{(x, p)} = p$.

**Main declarations**

- `CStarCategory.IsStarProjection.idObj_sub`, `CStarCategory.IsStarProjection.sub_of_comp_eq`, `CStarCategory.SplitsProjection`, `CStarCategory.SplitsProjection.isStarProjection`, `CStarCategory.IsIdempotentComplete`, `CStarCategory.IsIdempotentComplete.exists_orthogonal_splitting`, `CStarCategory.isIdempotentComplete_iff_orthogonal_splitting`
- `CStarCategory.IdempotentObj`, `CStarCategory.IdempotentHom`, `CStarCategory.idempotentCompletion`, `CStarCategory.instHasIdentitiesIdempotentCompletion`, `CStarCategory.idempotentCompletion_isUnital`, `CStarCategory.idempotentCompletion_isStarProjection_iff`, `CStarCategory.idempotentCompletion_isIsometry_iff`, `CStarCategory.idempotentCompletion_isUnitary_iff`, `CStarCategory.isIdempotentComplete_idempotentCompletion`
- `CStarCategory.toIdempotentCompletion`, `CStarCategory.toIdempotentCompletion_isUnitalFunctor`, `CStarCategory.toIdempotentCompletion_isFaithful`, `CStarCategory.toIdempotentCompletion_isFull`, `CStarCategory.toIdempotentCompletion_isometry`, `CStarCategory.idempotentObjIncl`
- `CStarFunctor.toUnitaryEquivalence`, `CStarFunctor.mapIdempotentCompletion`, `CStarFunctor.mapIdempotentCompletion_isUnitalFunctor`, `CStarFunctor.mapIdempotentCompletion_comp_toIdempotentCompletion`, `CStarFunctor.mapIdempotentCompletion_isFaithful`, `CStarFunctor.mapIdempotentCompletion_isFull`
- `CStarFunctor.liftIdempotentCompletion`, `CStarFunctor.liftIdempotentCompletion_isUnitalFunctor`, `CStarFunctor.liftIdempotentCompletion_isFaithful`, `CStarFunctor.liftIdempotentCompletion_isFull`, `CStarFunctor.liftIdempotentCompletionUnitaryEquiv`, `CStarFunctor.liftIdempotentCompletionCompIso`, `CStarFunctor.liftIdempotentCompletionCompIso_naturality`, `CStarFunctor.liftIdempotentCompletionUniqueIso`, `CStarFunctor.liftIdempotentCompletion_unique`
- `CStarCategory.UnitaryIso.ofIntertwiningProj`, `CStarCategory.UnitaryEquivalence.mapIdempotentCompletion`, `CStarCategory.idempotentCompletionUnitaryEquiv`, `CStarCategory.IsIdempotentComplete.of_unitaryEquivalence`, `CStarCategory.isIdempotentComplete_iff_nonempty_unitaryEquiv`
- `CStarCategory.not_isIdempotentComplete_ofCStarAlgebra_complex`, `CStarCategory.isIdempotentComplete_idempotentCompletion_complex`

**Literature-linked results**

- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.IdempotentCompletion (Idempotent Completion of C*-Categories). (15 declarations; Ghez, Lima & Roberts 1985; Doplicher & Roberts 1989; Brown 1977)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.IdempotentCompletion (Idempotent Completion of C*-Categories). (15 declarations; Ghez, Lima & Roberts 1985; Doplicher & Roberts 1989; Brown 1977)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.IdempotentCompletion (Idempotent Completion of C*-Categories). (15 declarations; Ghez, Lima & Roberts 1985; Doplicher & Roberts 1989; Brown 1977)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.IdempotentCompletion (Idempotent Completion of C*-Categories). (15 declarations; Ghez, Lima & Roberts 1985; Doplicher & Roberts 1989; Brown 1977)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.IdempotentCompletion (Idempotent Completion of C*-Categories). (15 declarations; Ghez, Lima & Roberts 1985; Doplicher & Roberts 1989; Brown 1977)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.IdempotentCompletion (Idempotent Completion of C*-Categories). (15 declarations; Ghez, Lima & Roberts 1985; Doplicher & Roberts 1989; Brown 1977)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.IdempotentCompletion (Idempotent Completion of C*-Categories). (2 declarations; Ghez, Lima & Roberts 1985; Doplicher & Roberts 1989; Brown 1977)

**Sources**: [Blackadar 2006](https://doi.org/10.1007/3-540-28517-2), *Operator Algebras*; [Blackadar 1986](https://doi.org/10.1007/978-1-4613-9572-0), *K-Theory for Operator Algebras*; [Ghez, Lima & Roberts 1985](https://doi.org/10.2140/pjm.1985.120.79), *W*-categories*; [Doplicher & Roberts 1989](https://doi.org/10.1007/bf01388849), *A new duality theory for compact groups*; [Brown 1977](https://doi.org/10.2140/pjm.1977.71.335), *Stable isomorphism of hereditary subalgebras of C*-algebras*


### Matrix $C^*$-Algebra of a $C^*$-Category

`PaperLib.Analysis.CStarCategory.MatrixAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CStarCategory/MatrixAlgebra.lean) · 104 public theorems · 24 definitions · 1,475 lines

Flags: 1 formalization caveat

This module constructs the matrix $C^*$-algebra `A.matrixCStarAlgebra` of a (possibly non-unital) complex $C^*$-category `A`, realized both as the $C^*$-algebra norm completion of `FinitelySupportedMatrix A` and as the inductive limit $\varinjlim_{\mathbf{x}} M_{\mathbf{x}}(\mathcal{A})$ of `A.endMatrixAlgebra xs`.

**Main declarations**

- `CStarCategory.endMatrixAlgebra`, `CStarCategory.endMatrixEmbed`, `CStarCategory.norm_endMatrixEmbed`, `CStarCategory.endMatrixEmbedOfSubset`, `CStarCategory.norm_endMatrixEmbedOfSubset`
- `CStarCategory.FinitelySupportedMatrix`, `CStarCategory.FinitelySupportedMatrix.endMatrixToPreMat`, `CStarCategory.FinitelySupportedMatrix.norm_endMatrixToPreMat`, `CStarCategory.FinitelySupportedMatrix.norm_single`
- `CStarCategory.matrixCStarAlgebra`, `CStarCategory.instNonUnitalCStarAlgebraMatrixCStarAlgebra`, `CStarCategory.toMatrixCStarAlgebra`, `CStarCategory.endMatrixToMat`, `CStarCategory.norm_endMatrixToMat`, `CStarCategory.endMatrixToMat_comp_embed`,
- `CStarCategory.liftMatrixCStarAlgebra`, `CStarCategory.liftMatrixCStarAlgebra_comp_endMatrixToMat`, `CStarCategory.liftMatrixCStarAlgebra_unique`
- `CStarCategory.entryToMat`, `CStarCategory.norm_entryToMat`, `CStarCategory.entryToMat_mul_same`, `CStarCategory.entryToMat_mul_of_ne`, `CStarCategory.star_entryToMat`, `CStarCategory.dense_span_range_entryToMat`, `CStarCategory.entryMat`
- `CStarCategory.matrixCStarAlgebra_exists_unit_iff`, `CStarCategory.matrixCStarAlgebra_exists_unit_iff_of_nontrivial`
- `CStarCategory.matrixCStarAlgebraComplexEquiv`, `CStarCategory.not_exists_unit_matrixCStarAlgebra_discrete_nat`, `CStarCategory.exists_unit_matrixCStarAlgebra_infinite_zero_objs`

**Literature-linked results**

- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.MatrixAlgebra (Matrix C*-Algebra of a C*-Category). (15 declarations; Ghez, Lima & Roberts 1985; Doplicher & Roberts 1989; Brown 1977)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.MatrixAlgebra (Matrix C*-Algebra of a C*-Category). (15 declarations; Ghez, Lima & Roberts 1985; Doplicher & Roberts 1989; Brown 1977)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.MatrixAlgebra (Matrix C*-Algebra of a C*-Category). (15 declarations; Ghez, Lima & Roberts 1985; Doplicher & Roberts 1989; Brown 1977)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.MatrixAlgebra (Matrix C*-Algebra of a C*-Category). (15 declarations; Ghez, Lima & Roberts 1985; Doplicher & Roberts 1989; Brown 1977)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.MatrixAlgebra (Matrix C*-Algebra of a C*-Category). (15 declarations; Ghez, Lima & Roberts 1985; Doplicher & Roberts 1989; Brown 1977)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.MatrixAlgebra (Matrix C*-Algebra of a C*-Category). (15 declarations; Ghez, Lima & Roberts 1985; Doplicher & Roberts 1989; Brown 1977)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.MatrixAlgebra (Matrix C*-Algebra of a C*-Category). (14 declarations; Ghez, Lima & Roberts 1985; Doplicher & Roberts 1989; Brown 1977)

**Sources**: [Blackadar 2006](https://doi.org/10.1007/3-540-28517-2), *Operator Algebras*; [Blackadar 1986](https://doi.org/10.1007/978-1-4613-9572-0), *K-Theory for Operator Algebras*; [Ghez, Lima & Roberts 1985](https://doi.org/10.2140/pjm.1985.120.79), *W*-categories*; [Doplicher & Roberts 1989](https://doi.org/10.1007/bf01388849), *A new duality theory for compact groups*; [Brown 1977](https://doi.org/10.2140/pjm.1977.71.335), *Stable isomorphism of hereditary subalgebras of C*-algebras*


### Multiplier $C^*$-Categories and the Ultrastrong Topology

`PaperLib.Analysis.CStarCategory.Multiplier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CStarCategory/Multiplier.lean) · 154 public theorems · 21 definitions · 1,433 lines

Flags: 2 formalization caveats

This module develops the double-centralizer multiplier category `CStarCategory.multiplier A` of a (possibly non-unital) complex $C^*$-category `A`, its equivalence with double-centralizer arrays, the canonical isometric essential-ideal embedding `CStarCategory.kappa A`, the universal property and uniqueness of `CStarCategory.multiplier A`, the ultrastrong topology, and non-vacuity witnesses.

**Main declarations**

- `MultiplierHom`, `MultiplierHom.ofPair`, `MultiplierHom.left_comp`, `MultiplierHom.right_comp`, `MultiplierHom.norm_left_eq_norm_right`, `MultiplierHom.actLeft`, `MultiplierHom.actRight`, `MultiplierHom.central_gen`, `MultiplierArray`, `CStarCategory.multiplierArrayEquiv`
- `CStarCategory.multiplier`, `CStarCategory.instHasIdentitiesMultiplier`, `CStarCategory.kappa`, `CStarCategory.kappa_isFaithful`, `CStarCategory.kappaIdeal`, `CStarCategory.kappa_isFull`, `CStarCategory.kappaIdeal_isEssential`, `CStarCategory.kappa_isFull_iff_isUnital`, `CStarCategory.multiplierEquivOfHasIdentities`
- `CStarIdeal.multiplierLift`, `CStarIdeal.multiplierLift_comp_incl`, `CStarIdeal.multiplierLift_unique`, `CStarIdeal.multiplierLift_isFaithful_iff`, `CStarIdeal.isometry_multiplierLift_iff`, `CStarIdeal.multiplier_unique_iso`
- `CStarCategory.ultrastrongTopology`, `CStarCategory.t2Space_ultrastrongTopology`, `CStarCategory.tendsto_ultrastrong_iff`, `CStarCategory.tendsto_ultrastrong_iff_end`, `CStarCategory.continuous_comp_left_ultrastrongTopology`, `CStarCategory.continuous_comp_right_ultrastrongTopology`, `CStarCategory.continuous_starHom_ultrastrongTopology`, `CStarCategory.tendsto_comp_ultrastrong_of_bdd`, `CStarCategory.dense_kappa_ultrastrong`, `CStarCategory.continuousOn_comp_ultrastrongTopology`, `CStarCategory.tendsto_kappa_approxUnit_idObj_ultrastrong`
- `CStarCategory.kappa_isFull_ofCStarAlgebra_complex`, `CStarCategory.not_kappa_isFull_ofCStarAlgebra_zeroAtInfty_nat`

**Literature-linked results**

- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.Multiplier (Multiplier C*-Categories and the Ultrastrong Topology). (15 declarations; Ghez, Lima & Roberts 1985; Doplicher & Roberts 1989; Brown 1977)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.Multiplier (Multiplier C*-Categories and the Ultrastrong Topology). (15 declarations; Ghez, Lima & Roberts 1985; Doplicher & Roberts 1989; Brown 1977)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.Multiplier (Multiplier C*-Categories and the Ultrastrong Topology). (15 declarations; Ghez, Lima & Roberts 1985; Doplicher & Roberts 1989; Brown 1977)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.Multiplier (Multiplier C*-Categories and the Ultrastrong Topology). (15 declarations; Ghez, Lima & Roberts 1985; Doplicher & Roberts 1989; Brown 1977)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.Multiplier (Multiplier C*-Categories and the Ultrastrong Topology). (15 declarations; Ghez, Lima & Roberts 1985; Doplicher & Roberts 1989; Brown 1977)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.Multiplier (Multiplier C*-Categories and the Ultrastrong Topology). (15 declarations; Ghez, Lima & Roberts 1985; Doplicher & Roberts 1989; Brown 1977)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.Multiplier (Multiplier C*-Categories and the Ultrastrong Topology). (15 declarations; Ghez, Lima & Roberts 1985; Doplicher & Roberts 1989; Brown 1977)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.Multiplier (Multiplier C*-Categories and the Ultrastrong Topology). (15 declarations; Ghez, Lima & Roberts 1985; Doplicher & Roberts 1989; Brown 1977)
- … 3 more in `data/results.jsonl.gz`

**Sources**: [Blackadar 2006](https://doi.org/10.1007/3-540-28517-2), *Operator Algebras*; [Blackadar 1986](https://doi.org/10.1007/978-1-4613-9572-0), *K-Theory for Operator Algebras*; [Ghez, Lima & Roberts 1985](https://doi.org/10.2140/pjm.1985.120.79), *W*-categories*; [Doplicher & Roberts 1989](https://doi.org/10.1007/bf01388849), *A new duality theory for compact groups*; [Brown 1977](https://doi.org/10.2140/pjm.1977.71.335), *Stable isomorphism of hereditary subalgebras of C*-algebras*


### Non-Degenerate $C^*$-Functors, Multiplier Equivalences, and Direct Sums

`PaperLib.Analysis.CStarCategory.NonDegenerate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CStarCategory/NonDegenerate.lean) · 87 public theorems · 21 definitions · 1,488 lines

Flags: 1 formalization caveat

This module develops non-degenerate $C^*$-functors `CStarFunctor.IsNonDegenerate` and `CStarFunctor.IsNonDegenerateTo`, the uniform-boundedness dense-net criterion, the canonical unique ultrastrongly-continuous unital extension `CStarFunctor.extendMultiplier`, the five-way equivalence `CStarFunctor.isNonDegenerate_tfae`, composition `CStarFunctor.compNonDegenerate`, lifting of `BoundedNatTrans`, unitary multiplier equivalences `UnitaryMultiplierEquivalence` and `CStarFunctor.IsUnitaryMultiplierEquivalence`, multiplier direct sums `CStarCategory.IsMultiplierDirectSum` (their finite coincidence with $*$-direct sums in `A.multiplier` and preservation under non-degenerate functors), and `[Nontrivial]` non-vacuity witnesses.

**Main declarations**

- `CStarCategory.tendsto_zero_of_dense_of_bdd`, `CStarCategory.tendsto_id_of_dense_of_bdd`
- `CStarFunctor.leftActionSpan`, `CStarFunctor.rightActionSpan`, `CStarFunctor.IsNonDegenerate`, `CStarFunctor.IsNonDegenerateTo`, `CStarFunctor.IsUltrastrongContinuousOnBounded`
- `CStarFunctor.extendMultiplier`, `CStarFunctor.extendMultiplier_unique`, `CStarFunctor.isNonDegenerate_tfae`, `CStarFunctor.isNonDegenerate_iff_tendsto_ultrastrong`, `CStarFunctor.compNonDegenerate`, `CStarFunctor.compNonDegenerate_assoc`
- `BoundedNatTrans.extendMultiplier`, `BoundedNatTrans.restrictKappa`, `UnitaryMultiplierEquivalence`, `CStarFunctor.IsUnitaryMultiplierEquivalence`
- `CStarCategory.IsMultiplierDirectSum`, `CStarCategory.isMultiplierDirectSum_iff_fintype`, `CStarFunctor.preserves_isMultiplierDirectSum`
- Non-vacuity witnesses: `kappa_isNonDegenerate_ofCStarAlgebra_complex`, `not_isNonDegenerate_zeroFunctor_complex`, `isMultiplierDirectSum_unit_complex`, `not_isMultiplierDirectSum_zero_complex`

**Literature-linked results**

- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.NonDegenerate (Non-Degenerate C*-Functors, Multiplier Equivalences, and Direct Sums). (15 declarations; Ghez, Lima & Roberts 1985; Doplicher & Roberts 1989; Brown 1977)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.NonDegenerate (Non-Degenerate C*-Functors, Multiplier Equivalences, and Direct Sums). (15 declarations; Ghez, Lima & Roberts 1985; Doplicher & Roberts 1989; Brown 1977)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.NonDegenerate (Non-Degenerate C*-Functors, Multiplier Equivalences, and Direct Sums). (15 declarations; Ghez, Lima & Roberts 1985; Doplicher & Roberts 1989; Brown 1977)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.NonDegenerate (Non-Degenerate C*-Functors, Multiplier Equivalences, and Direct Sums). (15 declarations; Ghez, Lima & Roberts 1985; Doplicher & Roberts 1989; Brown 1977)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.NonDegenerate (Non-Degenerate C*-Functors, Multiplier Equivalences, and Direct Sums). (15 declarations; Ghez, Lima & Roberts 1985; Doplicher & Roberts 1989; Brown 1977)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.NonDegenerate (Non-Degenerate C*-Functors, Multiplier Equivalences, and Direct Sums). (12 declarations; Ghez, Lima & Roberts 1985; Doplicher & Roberts 1989; Brown 1977)

**Sources**: [Blackadar 2006](https://doi.org/10.1007/3-540-28517-2), *Operator Algebras*; [Blackadar 1986](https://doi.org/10.1007/978-1-4613-9572-0), *K-Theory for Operator Algebras*; [Ghez, Lima & Roberts 1985](https://doi.org/10.2140/pjm.1985.120.79), *W*-categories*; [Doplicher & Roberts 1989](https://doi.org/10.1007/bf01388849), *A new duality theory for compact groups*; [Brown 1977](https://doi.org/10.2140/pjm.1977.71.335), *Stable isomorphism of hereditary subalgebras of C*-algebras*


### Minimal Unitization of $C^*$-Categories

`PaperLib.Analysis.CStarCategory.Unitization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CStarCategory/Unitization.lean) · 137 public theorems · 20 definitions · 1,481 lines

Flags: 1 formalization caveat

This module constructs the minimal unitization $\mathcal{A}^+$ of a (possibly non-unital) complex $C^*$-category $\mathcal{A}$, adjoining an identity morphism via the minimal $C^*$-algebra unitization $\mathcal{A}(x, x) \oplus \mathbb{C}$ solely at objects $x$ whose endomorphism algebra lacks a two-sided unit, while leaving already-unital diagonal morphism spaces and all off-diagonal morphism spaces unchanged.

**Main declarations**

- `CStarCategory.HasEndUnit`, `CStarCategory.isUnital_iff_forall_hasEndUnit`, `CStarCategory.hasEndUnit_op_iff`, `CStarCategory.starHom_endUnit`, `CStarCategory.comp_endUnit_right`, `CStarCategory.endUnit_comp_left`
- `CStarCategory.MinimalUnitizationHom`, `CStarCategory.minimalUnitization`, `CStarCategory.instHasIdentitiesMinimalUnitization`, `CStarCategory.minimalUnitization_isUnital`
- `CStarCategory.toMinimalUnitization`, `CStarCategory.toMinimalUnitization_isFaithful`, `CStarCategory.toMinimalUnitization_norm_map`, `CStarCategory.toMinimalUnitization_isometry`, `CStarCategory.minimalUnitization_eq_toMinimalUnitization_add_smul_idObj`, `CStarCategory.comp_toMinimalUnitization_right`, `CStarCategory.comp_toMinimalUnitization_left`, `CStarCategory.toMinimalUnitization_essential`
- `CStarCategory.minimalUnitizationIdeal`, `CStarCategory.minimalUnitizationIdeal_isEssential`, `CStarCategory.minimalUnitizationIdeal_eq_top_iff`
- `CStarCategory.minimalUnitizationUnitizationEquiv`, `CStarCategory.minimalUnitizationHomEquivOfNe`, `CStarCategory.minimalUnitizationHomEquivOfHasEndUnit`
- `CStarFunctor.liftMinimalUnitization`, `CStarFunctor.liftMinimalUnitization_isUnital_iff`, `CStarFunctor.liftMinimalUnitization_isUnital`, `CStarFunctor.liftMinimalUnitization_isUnital_of_nonUnital`, `CStarFunctor.liftMinimalUnitization_comp`, `CStarFunctor.liftMinimalUnitization_toMinimalUnitization`, `CStarFunctor.comp_liftMinimalUnitization`, `CStarFunctor.liftMinimalUnitization_unique`, `CStarFunctor.existsUnique_liftMinimalUnitization`
- `CStarCategory.minimalUnitizationUnitaryEquiv`, `CStarCategory.opMinimalUnitizationFunctor`, `CStarCategory.minimalUnitizationOpFunctor`, `CStarCategory.opMinimalUnitizationUnitaryEquiv`
- `CStarCategory.hasEndUnit_ofCStarAlgebra_complex`, `CStarCategory.not_hasEndUnit_ofCStarAlgebra_zeroAtInfty`, `CStarCategory.not_liftMinimalUnitization_isUnital_of_hasEndUnit`

**Literature-linked results**

- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.Unitization (Minimal Unitization of C*-Categories). (15 declarations; Ghez, Lima & Roberts 1985; Doplicher & Roberts 1989; Brown 1977)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.Unitization (Minimal Unitization of C*-Categories). (15 declarations; Ghez, Lima & Roberts 1985; Doplicher & Roberts 1989; Brown 1977)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.Unitization (Minimal Unitization of C*-Categories). (15 declarations; Ghez, Lima & Roberts 1985; Doplicher & Roberts 1989; Brown 1977)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.Unitization (Minimal Unitization of C*-Categories). (15 declarations; Ghez, Lima & Roberts 1985; Doplicher & Roberts 1989; Brown 1977)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.Unitization (Minimal Unitization of C*-Categories). (15 declarations; Ghez, Lima & Roberts 1985; Doplicher & Roberts 1989; Brown 1977)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.Unitization (Minimal Unitization of C*-Categories). (15 declarations; Ghez, Lima & Roberts 1985; Doplicher & Roberts 1989; Brown 1977)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.Unitization (Minimal Unitization of C*-Categories). (15 declarations; Ghez, Lima & Roberts 1985; Doplicher & Roberts 1989; Brown 1977)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarCategory.Unitization (Minimal Unitization of C*-Categories). (15 declarations; Ghez, Lima & Roberts 1985; Doplicher & Roberts 1989; Brown 1977)
- … 2 more in `data/results.jsonl.gz`

**Sources**: [Blackadar 2006](https://doi.org/10.1007/3-540-28517-2), *Operator Algebras*; [Blackadar 1986](https://doi.org/10.1007/978-1-4613-9572-0), *K-Theory for Operator Algebras*; [Ghez, Lima & Roberts 1985](https://doi.org/10.2140/pjm.1985.120.79), *W*-categories*; [Doplicher & Roberts 1989](https://doi.org/10.1007/bf01388849), *A new duality theory for compact groups*; [Brown 1977](https://doi.org/10.2140/pjm.1977.71.335), *Stable isomorphism of hereditary subalgebras of C*-algebras*


