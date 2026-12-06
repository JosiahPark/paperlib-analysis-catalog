# Lipschitz Extension

Area `PaperLib.Analysis.LipschitzExtension` of DeepMind's PaperLib: 8 modules, 165 public theorems, 45 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BallAveraging` | 11 | Multiscale Ball-Averaging Kernel on Finite Subsets |
| `BrehmCore` | 27 | Sparse-Fibre Nonseparation and Constructive Brehm Polyhedral Extension |
| `CardinalityConstant` | 16 | Finite-Cardinality Lipschitz Extension Constant |
| `FacetConnectivity` | 12 | Simplicial Triangulations and Facet-Chain Connectivity |
| `LeeNaor` | 2 | The Lee–Naor Finite-Cardinality Lipschitz Extension Theorem |
| `Pasting` | 38 | Pasting Lipschitz Maps, AMLE Predicates, and Comparison with Cones |
| `Polytope` | 54 | Convex Polytopes, Bounded Polyhedra, and Closed Simplices |
| `Triangulation` | 5 | Triangulation Refinements, Cubical Subdivisions, and Cube Thickening |

### Multiscale Ball-Averaging Kernel on Finite Subsets

`PaperLib.Analysis.LipschitzExtension.BallAveraging` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LipschitzExtension/BallAveraging.lean) · 11 public theorems · 6 definitions · 499 lines

This module develops the continuous uniform-ball averaging operator `Metric.ballAvg` on finite subsets `Sfin` of a pseudometric space `P` with values in a real normed vector space `V` (under standard Lean axioms):

1. **Finite metric balls and cardinalities**: `Metric.ballFinset` and `Metric.ballCard`, together with membership, subset, monotonicity, and triangle-inclusion estimates (`Metric.mem_ballFinset`, `Metric.ballFinset_subset`, `Metric.ballFinset_mono`, `Metric.ballFinset_sub_subset`, `Metric.ballFinset_subset_add`, `Metric.ballCard_def`, `Metric.ballCard_mono`, `Metric.one_le_ballCard_of_mem`, `Metric.ballCard_le_card`).
2. **Interval-averaged ball means**: `Metric.ballAvg`, the local oscillation estimate `Metric.norm_ballAvg_sub_le`, and the total-variation kernel telescoping bound `Metric.norm_ballAvg_sub_ballAvg_le` bounded by `8 * dist x y / (b - a) * log (ballCard Sfin x (b + dist x y) / ballCard Sfin x (a - dist x y))`.

**Main declarations**

- `Metric.ballFinset`, `Metric.mem_ballFinset`, `Metric.ballFinset_subset`, `Metric.ballFinset_mono`, `Metric.ballFinset_sub_subset`, `Metric.ballFinset_subset_add`.
- `Metric.ballCard`, `Metric.ballCard_def`, `Metric.ballCard_mono`, `Metric.one_le_ballCard_of_mem`, `Metric.ballCard_le_card`.
- `Metric.ballAvg`, `Metric.norm_ballAvg_sub_le`, `Metric.norm_ballAvg_sub_ballAvg_le`.

**Sources**: [Benyamini & Lindenstrauss 1999](https://doi.org/10.1090/coll/048), *Geometric Nonlinear Functional Analysis*; [Heinonen 2001](https://doi.org/10.1007/978-1-4613-0131-8), *Lectures on Analysis on Metric Spaces*; [Cobzaş, Miculescu & Nicolae 2019](https://doi.org/10.1007/978-3-030-16489-8), *Lipschitz Functions*; [Lee & Naor 2005](https://doi.org/10.1007/s00222-004-0400-5), *Extending Lipschitz functions via random metric partitions*; [Johnson, Lindenstrauss & Schechtman 1986](https://doi.org/10.1007/bf02764938), *Extensions of lipschitz maps into Banach spaces*


### Sparse-Fibre Nonseparation and Constructive Brehm Polyhedral Extension

`PaperLib.Analysis.LipschitzExtension.BrehmCore` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LipschitzExtension/BrehmCore.lean) · 27 public theorems · 10 definitions · 1,187 lines

This module establishes two self-contained geometric foundations:

1. **Sparse-fibre nonseparation** (`InnerProductSpace.isConnected_and_dense_sdiff_of_sparse_fibres`): in a real inner product space $H$ with a $2$-dimensional subspace $W$, removing a relatively closed subset $S \subseteq O$ meeting every affine plane parallel to $W$ in at most one point preserves connectedness and density in a connected open set $O$.
2. **Constructive Brehm polyhedral extension** (`EuclideanGeometry.brehm_polyhedral_extension`): every $1$-Lipschitz map on a finite subset of `EuclideanSpace ℝ (Fin m)` extends to a globally $1$-Lipschitz map agreeing with an affine isometry on each piece of a finite bounded-polyhedral cover of `closedBox N` and on every exterior `unitCube`.

**Main declarations**

- `InnerProductSpace.isConnected_and_dense_sdiff_of_sparse_fibres`
- `EuclideanGeometry.unitCube`, `EuclideanGeometry.closedBox`, `EuclideanGeometry.IsBoundedHalfSpacePolyhedron`
- `EuclideanGeometry.sawtooth`, `EuclideanGeometry.brehmBaseMap`
- `EuclideanGeometry.brehm_one_point_step`, `EuclideanGeometry.brehm_polyhedral_extension`

**Sources**: [Benyamini & Lindenstrauss 1999](https://doi.org/10.1090/coll/048), *Geometric Nonlinear Functional Analysis*; [Heinonen 2001](https://doi.org/10.1007/978-1-4613-0131-8), *Lectures on Analysis on Metric Spaces*; [Cobzaş, Miculescu & Nicolae 2019](https://doi.org/10.1007/978-3-030-16489-8), *Lipschitz Functions*; [Valentine 1945](https://doi.org/10.2307/2371917), *A Lipschitz Condition Preserving Extension for a Vector Function*; [Lang & Schroeder 1997](https://doi.org/10.1007/s000390050018), *Kirszbraun's theorem and metric spaces of bounded curvature*; [Johnson, Lindenstrauss & Schechtman 1986](https://doi.org/10.1007/bf02764938), *Extensions of lipschitz maps into Banach spaces*


### Finite-Cardinality Lipschitz Extension Constant

`PaperLib.Analysis.LipschitzExtension.CardinalityConstant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LipschitzExtension/CardinalityConstant.lean) · 16 public theorems · 1 definitions · 451 lines

Flags: 1 formalization caveat

This module defines the `k`-point Lipschitz extension constant `Metric.cardLipschitzExtConst` (`e_k(M, X)`) of an extended pseudometric space `M` into a real normed additive commutative group `X` and establishes its foundational calculus (under standard Lean axioms):

1. **Definition and order characterizations**: `Metric.cardLipschitzExtConst`, `Metric.cardLipschitzExtConst_def`, `Metric.cardLipschitzExtConst_lt_iff`, `Metric.le_cardLipschitzExtConst_iff`, `Metric.cardLipschitzExtConst_le_iff`, and `Metric.cardLipschitzExtConst_le_of_forall_lipschitzWith`.
2. **Monotonicity and comparison with `lipschitzExtConst`**: `Metric.cardLipschitzExtConst_mono`, `Metric.cardLipschitzExtConst_le_lipschitzExtConst`, and `Metric.cardLipschitzExtConst_eq_lipschitzExtConst_of_fintype_le`.
3. **Degenerate, McShane–Whitney, and non-degenerate bounds**: `Metric.cardLipschitzExtConst_subsingleton_target`, `Metric.cardLipschitzExtConst_eq_zero_of_le_one`, `Metric.cardLipschitzExtConst_real_le_one`, `Metric.one_le_cardLipschitzExtConst`, and `Metric.cardLipschitzExtConst_real_eq_one`.
4. **Kirszbraun upper bound and three-point sharpness**: `Metric.cardLipschitzExtConst_innerProductSpace_le_one`, `Metric.cardLipschitzExtConst_innerProductSpace_eq_one`, and `Metric.one_lt_cardLipschitzExtConst_fin_two_supNorm` showing `1 < e_3(ℓ_∞^2, ℓ_2^2)`.

**Main declarations**

- `Metric.cardLipschitzExtConst`, `Metric.cardLipschitzExtConst_def`, `Metric.cardLipschitzExtConst_lt_iff`, `Metric.le_cardLipschitzExtConst_iff`, `Metric.cardLipschitzExtConst_le_iff`, `Metric.cardLipschitzExtConst_le_of_forall_lipschitzWith`, `Metric.cardLipschitzExtConst_mono`, `Metric.cardLipschitzExtConst_le_lipschitzExtConst`, `Metric.cardLipschitzExtConst_eq_lipschitzExtConst_of_fintype_le`.
- `Metric.cardLipschitzExtConst_subsingleton_target`, `Metric.cardLipschitzExtConst_eq_zero_of_le_one`, `Metric.cardLipschitzExtConst_real_le_one`, `Metric.one_le_cardLipschitzExtConst`, `Metric.cardLipschitzExtConst_real_eq_one`.
- `Metric.cardLipschitzExtConst_innerProductSpace_le_one`, `Metric.cardLipschitzExtConst_innerProductSpace_eq_one`, `Metric.one_lt_cardLipschitzExtConst_fin_two_supNorm`.

**Sources**: [Benyamini & Lindenstrauss 1999](https://doi.org/10.1090/coll/048), *Geometric Nonlinear Functional Analysis*; [Heinonen 2001](https://doi.org/10.1007/978-1-4613-0131-8), *Lectures on Analysis on Metric Spaces*; [Cobzaş, Miculescu & Nicolae 2019](https://doi.org/10.1007/978-3-030-16489-8), *Lipschitz Functions*; [Lee & Naor 2005](https://doi.org/10.1007/s00222-004-0400-5), *Extending Lipschitz functions via random metric partitions*; [Johnson, Lindenstrauss & Schechtman 1986](https://doi.org/10.1007/bf02764938), *Extensions of lipschitz maps into Banach spaces*


### Simplicial Triangulations and Facet-Chain Connectivity

`PaperLib.Analysis.LipschitzExtension.FacetConnectivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LipschitzExtension/FacetConnectivity.lean) · 12 public theorems · 3 definitions · 835 lines

Foundational simplicial triangulation API and codimension-one facet-chain connectivity in finite-dimensional real inner product spaces, built on `PaperLib.Analysis.LipschitzExtension.Polytope`:

1. **Simplicial triangulations**: `IsTriangulation`, `IsFiniteTriangulation`, projection API (`isClosedSimplex`, `biUnion_eq`, `face_mem`, `inter_isSimplexFace`, `locallyFinite`), and `IsTriangulation.sUnion_fullDim_eq` showing that when `T = closure (interior T)`, the full-dimensional simplices of `𝔗` cover `T`.
2. **Codimension-one facet-chain connectivity**: `exists_facet_chain_of_isConnected_interior`, showing that when `2 ≤ Module.finrank ℝ E` and `T = closure (interior T)` has connected interior, any two full-dimensional simplices of a finite triangulation `𝔗` of `T` are joined by a finite chain of full-dimensional simplices meeting along shared `(Module.finrank ℝ E - 1)`-dimensional facets whose relative interiors lie in `interior T`.

**Main declarations**

- `EuclideanGeometry.IsTriangulation`, `EuclideanGeometry.IsFiniteTriangulation`
- `EuclideanGeometry.IsTriangulation.sUnion_fullDim_eq`
- `EuclideanGeometry.exists_facet_chain_of_isConnected_interior`

**Sources**: [Benyamini & Lindenstrauss 1999](https://doi.org/10.1090/coll/048), *Geometric Nonlinear Functional Analysis*; [Heinonen 2001](https://doi.org/10.1007/978-1-4613-0131-8), *Lectures on Analysis on Metric Spaces*; [Cobzaş, Miculescu & Nicolae 2019](https://doi.org/10.1007/978-3-030-16489-8), *Lipschitz Functions*; [Brehm 1981](https://doi.org/10.1007/bf01917587), *Extensions of distance reducing mappings to piecewise congruent mappings on R^m*; [Valentine 1945](https://doi.org/10.2307/2371917), *A Lipschitz Condition Preserving Extension for a Vector Function*


### The Lee–Naor Finite-Cardinality Lipschitz Extension Theorem

`PaperLib.Analysis.LipschitzExtension.LeeNaor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LipschitzExtension/LeeNaor.lean) · 2 public theorems · 11 definitions · 1,226 lines

This module proves the **Lee–Naor theorem** (under standard Lean axioms): every `c`-Lipschitz map from a `≤ k`-element subset (`3 ≤ k`) of an arbitrary extended pseudometric space `M` into any real normed vector space `V` admits a global extension with Lipschitz constant at most `256 * (Real.log k / Real.log (Real.log k)) * c`.

**Main declarations**

- `Metric.exists_lee_naor_lipschitz_extension`
- `Metric.cardLipschitzExtConst_le_log_div_log_log`
- Formalizing the finite-subset Lipschitz extension theorem of J. R. Lee and A. Naor, *Extending Lipschitz functions via random metric partitions*, Invent. Math. 160 (2005), 59–95.

**Sources**: [Benyamini & Lindenstrauss 1999](https://doi.org/10.1090/coll/048), *Geometric Nonlinear Functional Analysis*; [Heinonen 2001](https://doi.org/10.1007/978-1-4613-0131-8), *Lectures on Analysis on Metric Spaces*; [Cobzaş, Miculescu & Nicolae 2019](https://doi.org/10.1007/978-3-030-16489-8), *Lipschitz Functions*; [Lee & Naor 2005](https://doi.org/10.1007/s00222-004-0400-5), *Extending Lipschitz functions via random metric partitions*; [Johnson, Lindenstrauss & Schechtman 1986](https://doi.org/10.1007/bf02764938), *Extensions of lipschitz maps into Banach spaces*


### Pasting Lipschitz Maps, AMLE Predicates, and Comparison with Cones

`PaperLib.Analysis.LipschitzExtension.Pasting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LipschitzExtension/Pasting.lean) · 38 public theorems · 7 definitions · 923 lines

Flags: 1 formalization caveat

Foundational infrastructure for Lipschitz extensions and absolutely minimising Lipschitz extensions (AMLEs) on metric, real normed, and real Hilbert spaces: restriction Lipschitz seminorm calculus and a Kirszbraun bridge; pasting lemmas on real normed spaces; canonical AMLE and saturation predicates with the Hilbert-space competitor equivalence; comparison with cones and (under standard Lean axioms) Perron existence of real-valued AMLEs on arbitrary real normed spaces; and nontrivial witnesses on `ℝ`.

**Main declarations**

- `Metric.isLipschitz_restrict_iff`, `Metric.IsLipschitz.restrict_mono`, `Metric.lipschitzSeminorm_restrict_le_iff`, `Metric.lipschitzSeminorm_restrict_mono`, `Metric.lipschitzSeminorm_restrict_congr`, `Metric.isLipschitz_restrict_closure`, `Metric.lipschitzSeminorm_restrict_closure_eq`, `Metric.lipschitzSeminorm_restrict_subsingleton`, `Metric.lipschitzSeminorm_restrict_eq_sSup`, `InnerProductSpace.exists_kirszbraun_extension_lipschitzSeminorm_eq`.
- `Metric.piecewiseOfDisjointOpen`, `Metric.lipschitzWith_piecewise_of_disjoint_open`, `Metric.lipschitzOnWith_closure_of_local_and_frontier`.
- `Metric.SatisfiesConeComparisonAbove`, `Metric.SatisfiesConeComparisonBelow`, `Metric.isAMLEOn_of_coneComparison`, `Metric.exists_isAMLEOn_real`. `Metric.satisfiesConeComparisonAbove_id_Ioo`, `Metric.satisfiesConeComparisonBelow_id_Ioo`, `Metric.not_satisfiesConeComparisonBelow_abs`, `Metric.not_satisfiesConeComparisonAbove_neg_abs`.

**Sources**: [Benyamini & Lindenstrauss 1999](https://doi.org/10.1090/coll/048), *Geometric Nonlinear Functional Analysis*; [Heinonen 2001](https://doi.org/10.1007/978-1-4613-0131-8), *Lectures on Analysis on Metric Spaces*; [Cobzaş, Miculescu & Nicolae 2019](https://doi.org/10.1007/978-3-030-16489-8), *Lipschitz Functions*; [Aronsson, Crandall & Juutinen 2004](https://doi.org/10.1090/s0273-0979-04-01035-3), *A tour of the theory of absolutely minimizing functions*; [Crandall, Evans & Gariepy 2001](https://doi.org/10.1007/s005260000065), *Optimal Lipschitz extensions and the infinity laplacian*; [Valentine 1945](https://doi.org/10.2307/2371917), *A Lipschitz Condition Preserving Extension for a Vector Function*


### Convex Polytopes, Bounded Polyhedra, and Closed Simplices

`PaperLib.Analysis.LipschitzExtension.Polytope` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LipschitzExtension/Polytope.lean) · 54 public theorems · 6 definitions · 602 lines

Foundational convex-geometric API in finite-dimensional real inner product spaces for polytopes, bounded polyhedra, compact polyhedral sets, and closed simplices:

1. **Polytopes, bounded polyhedra, and compact polyhedral sets**: `IsPolytope`, `IsBoundedPolyhedron`, `IsCompactPolyhedral`, compactness, closedness, convexity, Minkowski sums, intersections, Carathéodory decomposition into closed simplices, Minkowski–Weyl equivalence `IsBoundedPolyhedron ↔ IsPolytope`, and the finite-union equivalence between `IsPolytope` and `IsBoundedPolyhedron`.
2. **Closed simplices, simplex faces, and full-dimensional simplices**: `IsClosedSimplex`, `IsSimplexFace`, `IsFullDimSimplex`, and the vertex-cardinality characterization `s.card = Module.finrank ℝ E + 1`.

**Main declarations**

- `EuclideanGeometry.IsPolytope`, `EuclideanGeometry.IsBoundedPolyhedron`, `EuclideanGeometry.IsCompactPolyhedral`
- `EuclideanGeometry.IsClosedSimplex`, `EuclideanGeometry.IsSimplexFace`, `EuclideanGeometry.IsFullDimSimplex`
- `EuclideanGeometry.IsPolytope.exists_finset_isClosedSimplex_union`
- `EuclideanGeometry.isBoundedPolyhedron_iff_isPolytope`
- `EuclideanGeometry.isCompactPolyhedral_iff_exists_boundedPolyhedra`
- `EuclideanGeometry.isFullDimSimplex_iff_card`

**Sources**: [Benyamini & Lindenstrauss 1999](https://doi.org/10.1090/coll/048), *Geometric Nonlinear Functional Analysis*; [Heinonen 2001](https://doi.org/10.1007/978-1-4613-0131-8), *Lectures on Analysis on Metric Spaces*; [Cobzaş, Miculescu & Nicolae 2019](https://doi.org/10.1007/978-3-030-16489-8), *Lipschitz Functions*; [Brehm 1981](https://doi.org/10.1007/bf01917587), *Extensions of distance reducing mappings to piecewise congruent mappings on R^m*; [Valentine 1945](https://doi.org/10.2307/2371917), *A Lipschitz Condition Preserving Extension for a Vector Function*


### Triangulation Refinements, Cubical Subdivisions, and Cube Thickening

`PaperLib.Analysis.LipschitzExtension.Triangulation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LipschitzExtension/Triangulation.lean) · 5 public theorems · 1 definitions · 685 lines

Hyperplane-arrangement triangulation refinements, global cubical locally finite triangulation refinements, and origin-centered cube thickening in finite-dimensional real inner product spaces, built on `PaperLib.Analysis.LipschitzExtension.Polytope` and `PaperLib.Analysis.LipschitzExtension.FacetConnectivity`:

1. **Hyperplane-arrangement barycentric refinement**: `exists_finiteTriangulation_refining_boundedPolyhedra` and `exists_finiteTriangulation_refining_of_cover`.
2. **Global cubical locally finite triangulation refinement**: `exists_locallyFiniteTriangulation_refining_cubical`.
3. **Origin-centered cube thickening**: `cubeThickening_spec` for connected compact polyhedral sets, plus a unit-square triangulation example on `EuclideanSpace ℝ (Fin 2)`.

**Main declarations**

- `EuclideanGeometry.exists_finiteTriangulation_refining_boundedPolyhedra`
- `EuclideanGeometry.exists_finiteTriangulation_refining_of_cover`
- `EuclideanGeometry.exists_locallyFiniteTriangulation_refining_cubical`
- `EuclideanGeometry.cubeThickening_spec`
- `EuclideanGeometry.isPolytope_and_exists_finiteTriangulation_unitSquare`

**Sources**: [Benyamini & Lindenstrauss 1999](https://doi.org/10.1090/coll/048), *Geometric Nonlinear Functional Analysis*; [Heinonen 2001](https://doi.org/10.1007/978-1-4613-0131-8), *Lectures on Analysis on Metric Spaces*; [Cobzaş, Miculescu & Nicolae 2019](https://doi.org/10.1007/978-3-030-16489-8), *Lipschitz Functions*; [Brehm 1981](https://doi.org/10.1007/bf01917587), *Extensions of distance reducing mappings to piecewise congruent mappings on R^m*; [Valentine 1945](https://doi.org/10.2307/2371917), *A Lipschitz Condition Preserving Extension for a Vector Function*


