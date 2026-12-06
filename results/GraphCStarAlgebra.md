# Graph C*-Algebra

Area `PaperLib.Analysis.GraphCStarAlgebra` of DeepMind's PaperLib: 6 modules, 334 public theorems, 102 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 119 | Directed Graphs, Finite Paths, Additive Edge Weights, and Boundary Path Spaces |
| `CircleAverage` | 28 | Fixed-Point Subalgebras and Bochner Circle Averaging for $C^*$-Actions |
| `GaugeUniqueness` | 24 | Raeburn's Gauge-Invariant Uniqueness Theorem and Finite Acyclic Matrix Decomposition |
| `MultiplierCorner` | 48 | Multiplier Projection Corners, Fullness, and Simplicity Invariance |
| `Universal` | 81 | Cuntz–Krieger $E$-Families, Universal Graph $C^*$-Algebras, Diagonal, and Gauge Actions |
| `VertexProjection` | 34 | Vertex-Subset Multiplier Projections in Graph $C^*$-Algebras |

### Directed Graphs, Finite Paths, Additive Edge Weights, and Boundary Path Spaces

`PaperLib.Analysis.GraphCStarAlgebra.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/GraphCStarAlgebra/Basic.lean) · 119 public theorems · 34 definitions · 1,200 lines

This module develops the combinatorial and path-algebraic foundations of directed graphs following Raeburn's convention for graph $C^*$-algebras. A directed graph `E = (E⁰, E¹, r, s)` (`DirectedGraph`) consists of vertex and edge types together with range and source maps `range, source : E.Edge → E.Vertex`. Finite paths $e_1 \cdots e_n \in E^*$ (`DirectedGraph.Path`) compose when $s(e_i) = r(e_{i+1})$, with range $r(e_1)$ and source $s(e_n)$, matching operator composition $S_{e_1 \cdots e_n} = S_{e_1} \cdots S_{e_n}$ of Cuntz–Krieger partial isometries.

**Main declarations**

- `DirectedGraph`, `DirectedGraph.inEdges`, `DirectedGraph.outEdges`, `DirectedGraph.IsSource`, `DirectedGraph.IsSink`, `DirectedGraph.IsRowFinite`, `DirectedGraph.IsCountable`, `DirectedGraph.inFinset`: directed graphs, incoming/outgoing fibers, sources, sinks, row-finiteness, countability, and incoming edge `Finset`s.
- `DirectedGraph.RawPath`, `DirectedGraph.Path`, `DirectedGraph.Path.vertex`, `DirectedGraph.Path.cons`, `DirectedGraph.Path.single`, `DirectedGraph.Path.length`, `DirectedGraph.Path.append`, `DirectedGraph.Path.snoc`: endpoint-indexed raw paths and bundled finite paths with concatenation and head/tail edge decompositions.
- `DirectedGraph.Path.append_right_inj`, `DirectedGraph.Path.append_left_inj`, `DirectedGraph.Path.IsPrefix`, `DirectedGraph.Path.isPrefix_or_isPrefix_or_not_exists_common_ext`, `DirectedGraph.Path.eq_of_isPrefix_of_length_eq`, `DirectedGraph.Path.eq_of_isPrefix_of_isSource`, `DirectedGraph.Path.finite_path_of_length_le`: cancellation, prefix partial order and dichotomy, equal-length and source-ending prefix rigidity, and finiteness of bounded-length path spaces.
- `DirectedGraph.Path.weight`: additive extension $\tilde{f} : E^* \to \mathbb{Z}$ of integer edge weights $f : E^1 \to \mathbb{Z}$.
- `DirectedGraph.InfinitePath`, `DirectedGraph.BoundaryPath`, `DirectedGraph.BoundaryPath.range`, `DirectedGraph.BoundaryPath.prepend`, `DirectedGraph.BoundaryPath.prepend_injective`, `DirectedGraph.BoundaryPath.eq_of_prepend_eq_prepend`, `DirectedGraph.BoundaryPath.exists_prepend_of_not_isSource`, `DirectedGraph.exists_boundaryPath_range`: infinite paths, boundary path space $\partial E^*$, bijective edge prepending at non-sources, and nonemptiness of every vertex range fiber.
- `DirectedGraph.singleVertexGraph`, `DirectedGraph.singleLoopGraph`, `DirectedGraph.twoVertexEdgelessGraph`: canonical benchmark graphs.

**Literature-linked results**

- *theorem, related* — Supporting lemmas for Directed Graphs, Finite Paths, Additive Edge Weights, and Boundary Path Spaces. (25 declarations; Kumjian, Pask & Raeburn 1998; Raeburn & Szymański 2003; Katsoulis & Kribs 2004)
- *theorem, related* — Supporting lemmas for Directed Graphs, Finite Paths, Additive Edge Weights, and Boundary Path Spaces. (25 declarations; Kumjian, Pask & Raeburn 1998; Raeburn & Szymański 2003; Katsoulis & Kribs 2004)
- *theorem, related* — Supporting lemmas for Directed Graphs, Finite Paths, Additive Edge Weights, and Boundary Path Spaces. (25 declarations; Kumjian, Pask & Raeburn 1998; Raeburn & Szymański 2003; Katsoulis & Kribs 2004)
- *theorem, related* — Supporting lemmas for Directed Graphs, Finite Paths, Additive Edge Weights, and Boundary Path Spaces. (2 declarations; Kumjian, Pask & Raeburn 1998; Raeburn & Szymański 2003; Katsoulis & Kribs 2004)
- *theorem, related* — Theorems proved under standard Lean axioms in Directed Graphs, Finite Paths, Additive Edge Weights, and Boundary Path Spaces. (25 declarations; Kumjian, Pask & Raeburn 1998; Raeburn & Szymański 2003; Katsoulis & Kribs 2004)
- *theorem, related* — Theorems proved under standard Lean axioms in Directed Graphs, Finite Paths, Additive Edge Weights, and Boundary Path Spaces. (17 declarations; Kumjian, Pask & Raeburn 1998; Raeburn & Szymański 2003; Katsoulis & Kribs 2004)

**Sources**: [Davidson 1996](https://doi.org/10.1090/fim/006), *C*-Algebras by Example*; [Rørdam, Larsen & Laustsen 2000](https://doi.org/10.1017/cbo9780511623806), *An Introduction to K-Theory for C*-Algebras*; [Kumjian, Pask & Raeburn 1998](https://doi.org/10.2140/pjm.1998.184.161), *Cuntz–Krieger algebras of directed graphs*; [Raeburn & Szymański 2003](https://doi.org/10.1090/s0002-9947-03-03341-5), *Cuntz-Krieger algebras of infinite graphs and matrices*; [Katsoulis & Kribs 2004](https://doi.org/10.1007/s00208-004-0566-6), *Isomorphisms of algebras associated with directed graphs*


### Fixed-Point Subalgebras and Bochner Circle Averaging for $C^*$-Actions

`PaperLib.Analysis.GraphCStarAlgebra.CircleAverage` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/GraphCStarAlgebra/CircleAverage.lean) · 28 public theorems · 5 definitions · 481 lines

For a point-norm continuous group action $\alpha : G \curvearrowright A$ on a possibly non-unital complex $C^*$-algebra $A$, this module constructs the norm-closed fixed-point $*$-subalgebra $A^\alpha = \{a \in A : \forall g \in G,\, \alpha_g(a) = a\}$. Specializing to the circle group $G = \mathbb{T}$ (`Circle`), we construct the normalized Bochner circle-averaging operator \[ \Phi_\alpha(a) = \frac{1}{2\pi} \int_0^{2\pi} \alpha_{e^{i\theta}}(a)\,d\theta \] as a contractive $\mathbb{C}$-linear idempotent $*$-preserving projection onto $A^\alpha$, prove its homogeneous $\mathbb{Z}$-eigenmode vanishing formula, equivariant intertwining under $*$-homomorphisms, and faithfulness ($\Phi_\alpha(a^* a) = 0 \iff a = 0$), and instantiate the $n$-winding circle action on $C(\mathbb{T}, \mathbb{C})$ as a concrete benchmark witness.

**Main declarations**

- `TauCeti.CStarAction.fixedSubalgebra`, `TauCeti.CStarAction.fixedSubalgebra_def`, `TauCeti.CStarAction.mem_fixedSubalgebra_iff`, `TauCeti.CStarAction.isClosed_fixedSubalgebra`: norm-closed fixed-point non-unital $*$-subalgebra $A^\alpha$ of a continuous $C^*$-action.
- `TauCeti.CStarAction.circleAverage`, `TauCeti.CStarAction.circleAverage_apply`, `TauCeti.CStarAction.norm_circleAverage_le`, `TauCeti.CStarAction.opNorm_circleAverage_le`, `TauCeti.CStarAction.circleAverage_star`, `TauCeti.CStarAction.action_circleAverage`, `TauCeti.CStarAction.circleAverage_mem_fixedSubalgebra`, `TauCeti.CStarAction.circleAverage_eq_self_of_mem_fixedSubalgebra`, `TauCeti.CStarAction.circleAverage_eq_self_iff`, `TauCeti.CStarAction.circleAverage_idem`, `TauCeti.CStarAction.range_circleAverage`, `TauCeti.CStarAction.circleAverage_mul_of_mem_fixedSubalgebra_left`, `TauCeti.CStarAction.circleAverage_mul_of_mem_fixedSubalgebra_right`: normalized Bochner circle average $\Phi_\alpha : A \toL[\mathbb{C}] A$ and its contractive conditional-expectation identities onto $A^\alpha$.
- `TauCeti.CStarAction.circleAverage_of_zpow_smul`, `TauCeti.CStarAction.map_circleAverage_of_isEquivariant`, `TauCeti.CStarAction.circleAverage_star_mul_self_eq_zero_iff`, `TauCeti.CStarAction.circleAverage_mul_star_self_eq_zero_iff`: homogeneous $\mathbb{Z}$-eigenmode formula, equivariant intertwining, and faithfulness of $\Phi_\alpha$.
- `Circle.zpowContinuousMonoidHom`, `TauCeti.CStarAction.circleWinding`, `TauCeti.CStarAction.circleAverage_circleWinding_zero`, `TauCeti.CStarAction.circleAverage_circleWinding_coordinate`, `TauCeti.CStarAction.eq_trivial_of_complex`: $n$-winding circle action on $C(\mathbb{T}, \mathbb{C})$ witnessing eigenmode vanishing for $n \ne 0$ and identity averaging for $n = 0$, alongside automatic triviality of $C^*$-actions on $\mathbb{C}$.

**Literature-linked results**

- *theorem, related* — Theorems proved under standard Lean axioms in Fixed-Point Subalgebras and Bochner Circle Averaging for C^*-Actions. (25 declarations; Kumjian, Pask & Raeburn 1998; Raeburn & Szymański 2003; Katsoulis & Kribs 2004)
- *theorem, related* — Theorems proved under standard Lean axioms in Fixed-Point Subalgebras and Bochner Circle Averaging for C^*-Actions. (3 declarations; Kumjian, Pask & Raeburn 1998; Raeburn & Szymański 2003; Katsoulis & Kribs 2004)

**Sources**: [Davidson 1996](https://doi.org/10.1090/fim/006), *C*-Algebras by Example*; [Rørdam, Larsen & Laustsen 2000](https://doi.org/10.1017/cbo9780511623806), *An Introduction to K-Theory for C*-Algebras*; [Kumjian, Pask & Raeburn 1998](https://doi.org/10.2140/pjm.1998.184.161), *Cuntz–Krieger algebras of directed graphs*; [Raeburn & Szymański 2003](https://doi.org/10.1090/s0002-9947-03-03341-5), *Cuntz-Krieger algebras of infinite graphs and matrices*; [Katsoulis & Kribs 2004](https://doi.org/10.1007/s00208-004-0566-6), *Isomorphisms of algebras associated with directed graphs*


### Raeburn's Gauge-Invariant Uniqueness Theorem and Finite Acyclic Matrix Decomposition

`PaperLib.Analysis.GraphCStarAlgebra.GaugeUniqueness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/GraphCStarAlgebra/GaugeUniqueness.lean) · 24 public theorems · 17 definitions · 976 lines

For a row-finite directed graph $E = (E^0, E^1, r, s)$ with universal graph $C^*$-algebra $C^*(E)$ and canonical circle gauge action $\gamma^E : \mathbb{T} \curvearrowright C^*(E)$, this module analyzes the gauge-invariant fixed-point core $C^*(E)^{\gamma^E}$ via finite-dimensional matrix-unit $C^*$-subalgebras indexed by prefix-free cut path families, proves Raeburn's gauge-invariant uniqueness theorem, establishes the finite acyclic direct-sum matrix decomposition \[ \bigoplus_{v \in S(E)} M_{E^*_v}(\mathbb{C}) \xrightarrow{\;\sim\;} C^*(E), \] and constructs concrete sharpness counterexamples showing that neither gauge equivariance nor nonvanishing on vertex projections can be omitted.

**Main declarations**

- `DirectedGraph.gaugeAction_pathElem_mul_star`, `DirectedGraph.circleAverage_gaugeAction_pathElem_mul_star`, `DirectedGraph.balancedCoreSpan`, `DirectedGraph.coe_fixedSubalgebra_gaugeAction`: homogeneous degree formula, circle averaging, and identification of $C^*(E)^{\gamma^E}$ with $\overline{\mathcal{C}_0(E)}$.
- `DirectedGraph.cutPaths`, `DirectedGraph.eq_of_mem_cutPaths_of_isPrefix`, `DirectedGraph.star_pathElem_mul_pathElem_eq_zero_of_mem_cutPaths`: prefix-free level-$N$ cut path families $\mathcal{A}_N$ and Cuntz–Krieger orthogonality.
- `DirectedGraph.injective_of_gauge_equivariant`, `DirectedGraph.norm_map_of_gauge_equivariant`, `DirectedGraph.starAlgEquivOfGaugeEquivariantSurjective`: Raeburn's gauge-invariant uniqueness theorem, isometricity, and promotion of surjective gauge-equivariant representations.
- `DirectedGraph.sourceFinset`, `DirectedGraph.sourcePathFinset`, `DirectedGraph.acyclicMatrixEquiv`, `DirectedGraph.acyclicMatrixEquiv_symm_entry_smul_p`, `DirectedGraph.singleVertexGraphCStarEquiv`, `DirectedGraph.singleVertexGraph_cstarAlgebra_equiv`, `DirectedGraph.acyclicSingleSourceMatrixEquiv`, `DirectedGraph.acyclicTwoSourceMatrixEquiv`, `DirectedGraph.twoVertexEdgelessGraphCStarEquiv`: finite acyclic matrix decomposition and single-vertex, single-source, and two-source specializations.
- `DirectedGraph.exists_noninjective_non_gauge_equivariant_singleLoopGraph`, `DirectedGraph.exists_noninjective_gauge_equivariant_twoVertexEdgelessGraph`: sharpness counterexamples for both hypotheses of the gauge-invariant uniqueness theorem.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Raeburn's Gauge-Invariant Uniqueness Theorem and Finite Acyclic Matrix Decomposition. (24 declarations; Kumjian, Pask & Raeburn 1998; Raeburn & Szymański 2003; Katsoulis & Kribs 2004)

**Sources**: [Davidson 1996](https://doi.org/10.1090/fim/006), *C*-Algebras by Example*; [Rørdam, Larsen & Laustsen 2000](https://doi.org/10.1017/cbo9780511623806), *An Introduction to K-Theory for C*-Algebras*; [Kumjian, Pask & Raeburn 1998](https://doi.org/10.2140/pjm.1998.184.161), *Cuntz–Krieger algebras of directed graphs*; [Raeburn & Szymański 2003](https://doi.org/10.1090/s0002-9947-03-03341-5), *Cuntz-Krieger algebras of infinite graphs and matrices*; [Katsoulis & Kribs 2004](https://doi.org/10.1007/s00208-004-0566-6), *Isomorphisms of algebras associated with directed graphs*


### Multiplier Projection Corners, Fullness, and Simplicity Invariance

`PaperLib.Analysis.GraphCStarAlgebra.MultiplierCorner` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/GraphCStarAlgebra/MultiplierCorner.lean) · 48 public theorems · 7 definitions · 695 lines

This module develops projection corners $P C P \subseteq C$, contractive corner compressions, ideal generation and projection fullness in the multiplier algebra $M(C)$ (`𝓜(ℂ, C)`), complementary multiplier projections, and topological simplicity invariance across full multiplier corners for possibly non-unital complex $C^*$-algebras $C$:

1. For any $*$-projection $P \in M(C)$, the multiplier corner $P C P = \{c \in C : P c P = c\} = \{c \in C : P c = c \text{ and } c P = c\}$ (`IsStarProjection.multiplierCorner`) is a norm-closed hereditary $C^*$-subalgebra of $C$, and $c \mapsto P c P$ (`IsStarProjection.compressCLM`) is a contractive $\mathbb{C}$-linear idempotent compression onto $P C P$.
2. The norm-closed two-sided ideal $\overline{\mathrm{span}}_{\mathbb{C}}(C P C)$ generated by $P$ (`DoubleCentralizer.idealGen`) coincides with the closed two-sided ideal generated by $P C P$ (`IsStarProjection.idealGen_eq_closedSpan_multiplierCorner`). Consequently, $P$ is full in $M(C)$ (`DoubleCentralizer.IsFullProjection`) if and only if $P C P$ is full in $C$, in which case $P C P$ and $C$ are strongly Morita equivalent in the sense of Rieffel (`DoubleCentralizer.IsFullProjection.isMoritaEquivalent`).
3. Topological simplicity (`CStarAlgebra.IsTopologicallySimple`) is invariant under $*$-isomorphisms and across full multiplier corners (`DoubleCentralizer.IsFullProjection.isTopologicallySimple_iff`), with concrete positive and negative benchmarks on $\mathbb{C}$, $M_n(\mathbb{C})$, and $A \times B$.

**Main declarations**

- `IsStarProjection.multiplierCorner`, `IsStarProjection.isClosed_multiplierCorner`, `IsStarProjection.compressCLM`, `IsStarProjection.norm_compressCLM_le`, `IsStarProjection.isHereditary_multiplierCorner`: multiplier projection corners $P C P$, norm-closedness, contractive compression $c \mapsto P c P$, and hereditariness in $C$.
- `DoubleCentralizer.idealGen`, `IsStarProjection.idealGen_eq_closedSpan_multiplierCorner`, `DoubleCentralizer.IsFullProjection`, `DoubleCentralizer.isFullProjection_iff_isFull_multiplierCorner`, `DoubleCentralizer.isFullProjection_one`, `DoubleCentralizer.IsFullProjection.isMoritaEquivalent`, `DoubleCentralizer.AreComplementaryProjections`: closed ideal generation by multipliers, equivalence between projection fullness and corner fullness, Rieffel Morita equivalence, and complementary multiplier projections.
- `CStarAlgebra.IsTopologicallySimple`, `StarAlgEquiv.isTopologicallySimple_iff`, `DoubleCentralizer.IsFullProjection.isTopologicallySimple_iff`, `CStarAlgebra.isTopologicallySimple_complex`, `CStarAlgebra.isTopologicallySimple_cstarMatrix`, `CStarAlgebra.not_isTopologicallySimple_prod`: topological simplicity, $*$-isomorphism and full-corner invariance, and matrix/product benchmarks.

**Literature-linked results**

- *theorem, related* — Theorems proved under standard Lean axioms in Multiplier Projection Corners, Fullness, and Simplicity Invariance. (25 declarations; Kumjian, Pask & Raeburn 1998; Raeburn & Szymański 2003; Katsoulis & Kribs 2004)
- *theorem, related* — Theorems proved under standard Lean axioms in Multiplier Projection Corners, Fullness, and Simplicity Invariance. (23 declarations; Kumjian, Pask & Raeburn 1998; Raeburn & Szymański 2003; Katsoulis & Kribs 2004)

**Sources**: [Davidson 1996](https://doi.org/10.1090/fim/006), *C*-Algebras by Example*; [Rørdam, Larsen & Laustsen 2000](https://doi.org/10.1017/cbo9780511623806), *An Introduction to K-Theory for C*-Algebras*; [Kumjian, Pask & Raeburn 1998](https://doi.org/10.2140/pjm.1998.184.161), *Cuntz–Krieger algebras of directed graphs*; [Raeburn & Szymański 2003](https://doi.org/10.1090/s0002-9947-03-03341-5), *Cuntz-Krieger algebras of infinite graphs and matrices*; [Katsoulis & Kribs 2004](https://doi.org/10.1007/s00208-004-0566-6), *Isomorphisms of algebras associated with directed graphs*


### Cuntz–Krieger $E$-Families, Universal Graph $C^*$-Algebras, Diagonal, and Gauge Actions

`PaperLib.Analysis.GraphCStarAlgebra.Universal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/GraphCStarAlgebra/Universal.lean) · 81 public theorems · 33 definitions · 1,465 lines

Develops Cuntz–Krieger $E$-families, path elements and Cuntz–Krieger contraction, the universal graph $C^*$-algebra $C^*(E)$, the boundary-path representation on $\ell^2(\partial E^*)$, the commutative diagonal subalgebra $\mathcal{D}(E)$, and weighted circle gauge actions $\gamma^{E,f}$.

**Main declarations**

- `DirectedGraph.IsCuntzKriegerFamily`, `DirectedGraph.isCuntzKriegerFamily_iff_inFinset`, `DirectedGraph.isCuntzKriegerFamily_zero`, `DirectedGraph.IsCuntzKriegerFamily.map`, `DirectedGraph.IsCuntzKriegerFamily.of_injective`: Cuntz–Krieger $E$-families.
- `DirectedGraph.ckPath`, `DirectedGraph.IsCuntzKriegerFamily.p_range_mul_s`, `DirectedGraph.IsCuntzKriegerFamily.rangeProj_mul_rangeProj_of_ne`, `DirectedGraph.IsCuntzKriegerFamily.star_s_mul_s_of_ne`, `DirectedGraph.IsCuntzKriegerFamily.ckPath_append`, `DirectedGraph.IsCuntzKriegerFamily.star_ckPath_mul_ckPath_self`, `DirectedGraph.IsCuntzKriegerFamily.star_ckPath_mul_ckPath_append`, `DirectedGraph.IsCuntzKriegerFamily.star_ckPath_append_mul_ckPath`, `DirectedGraph.IsCuntzKriegerFamily.star_ckPath_mul_ckPath_eq_zero_of_not_isPrefix`, `DirectedGraph.IsCuntzKriegerFamily.adjoin_p_s_eq_span`, `DirectedGraph.IsCuntzKriegerFamily.commute_ckPath_mul_star`: path elements and contraction.
- `DirectedGraph.CStarAlgebra`, `DirectedGraph.p`, `DirectedGraph.s`, `DirectedGraph.pathElem`, `DirectedGraph.isCuntzKriegerFamily_p_s`, `DirectedGraph.liftCK`, `DirectedGraph.cstarAlgebra_hom_ext`, `DirectedGraph.coreSpan`, `DirectedGraph.dense_coreSpan`, `DirectedGraph.norm_p_le_one`, `DirectedGraph.norm_s_le_one`: universal graph $C^*$-algebra $C^*(E)$.
- `DirectedGraph.boundaryProj`, `DirectedGraph.boundaryShift`, `DirectedGraph.isCuntzKriegerFamily_boundary`, `DirectedGraph.boundaryProj_ne_zero`, `DirectedGraph.p_ne_zero`, `DirectedGraph.norm_p_eq_one`, `DirectedGraph.pathElem_ne_zero`, `DirectedGraph.s_ne_zero`: boundary-path representation and nonvanishing.
- `DirectedGraph.diagonal`, `DirectedGraph.coe_diagonal_eq_closure_span`, `DirectedGraph.mul_comm_of_mem_diagonal`, `DirectedGraph.weightedGaugeAction`, `DirectedGraph.gaugeAction`, `DirectedGraph.weightedGaugeAction_zero`: diagonal and gauge.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Cuntz–Krieger E-Families, Universal Graph C^*-Algebras, Diagonal, and Gauge Actions. (25 declarations; Kumjian, Pask & Raeburn 1998; Raeburn & Szymański 2003; Katsoulis & Kribs 2004)
- *theorem, close match* — Theorems proved under standard Lean axioms in Cuntz–Krieger E-Families, Universal Graph C^*-Algebras, Diagonal, and Gauge Actions. (25 declarations; Kumjian, Pask & Raeburn 1998; Raeburn & Szymański 2003; Katsoulis & Kribs 2004)
- *theorem, close match* — Theorems proved under standard Lean axioms in Cuntz–Krieger E-Families, Universal Graph C^*-Algebras, Diagonal, and Gauge Actions. (25 declarations; Kumjian, Pask & Raeburn 1998; Raeburn & Szymański 2003; Katsoulis & Kribs 2004)
- *theorem, close match* — Theorems proved under standard Lean axioms in Cuntz–Krieger E-Families, Universal Graph C^*-Algebras, Diagonal, and Gauge Actions. (6 declarations; Kumjian, Pask & Raeburn 1998; Raeburn & Szymański 2003; Katsoulis & Kribs 2004)

**Sources**: [Davidson 1996](https://doi.org/10.1090/fim/006), *C*-Algebras by Example*; [Rørdam, Larsen & Laustsen 2000](https://doi.org/10.1017/cbo9780511623806), *An Introduction to K-Theory for C*-Algebras*; [Kumjian, Pask & Raeburn 1998](https://doi.org/10.2140/pjm.1998.184.161), *Cuntz–Krieger algebras of directed graphs*; [Raeburn & Szymański 2003](https://doi.org/10.1090/s0002-9947-03-03341-5), *Cuntz-Krieger algebras of infinite graphs and matrices*; [Katsoulis & Kribs 2004](https://doi.org/10.1007/s00208-004-0566-6), *Isomorphisms of algebras associated with directed graphs*


### Vertex-Subset Multiplier Projections in Graph $C^*$-Algebras

`PaperLib.Analysis.GraphCStarAlgebra.VertexProjection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/GraphCStarAlgebra/VertexProjection.lean) · 34 public theorems · 6 definitions · 880 lines

For any row-finite directed graph $E = (E^0, E^1, r, s)$ and any subset of vertices $V \subseteq E^0$, this module constructs the canonical vertex-subset $*$-projection $P_V = \sum_{v \in V} p_v \in M(C^*(E))$ (`DirectedGraph.vertexProj`) in the multiplier algebra `𝓜(ℂ, E.CStarAlgebra)` by extending finite orthogonal vertex-projection sums from the dense $*$-algebraic core `E.coreSpan` via `DoubleCentralizer.ofAdjoint`.

**Main declarations**

- `DirectedGraph.vertexProj`, `DirectedGraph.vertexProj_of_not_isRowFinite`, `DirectedGraph.isStarProjection_vertexProj`: canonical vertex-subset multiplier projection $P_V \in M(C^*(E))$ and its $*$-projection property for row-finite graphs.
- `DirectedGraph.vertexProj_fst_pathElem`, `DirectedGraph.vertexProj_snd_pathElem`, `DirectedGraph.vertexProj_fst_pathElem_mul_star`, `DirectedGraph.vertexProj_snd_pathElem_mul_star`, `DirectedGraph.vertexProj_fst_p`, `DirectedGraph.vertexProj_snd_p`, `DirectedGraph.vertexProj_fst_s`, `DirectedGraph.vertexProj_snd_s`, `DirectedGraph.compressCLM_vertexProj_pathElem_mul_star`, `DirectedGraph.eq_vertexProj_of_fst_pathElem_mul_star`, `DirectedGraph.vertexProj_finset`, `DirectedGraph.vertexProj_singleton`: centralizer action on generators and path products, corner compression formula, uniqueness, and finite-subset agreement.
- `DirectedGraph.vertexProj_empty`, `DirectedGraph.vertexProj_univ`, `DirectedGraph.vertexProj_union_of_disjoint`, `DirectedGraph.vertexProj_mul_vertexProj_of_disjoint`, `DirectedGraph.areComplementaryProjections_vertexProj`: Boolean algebra identities and complementary projections.
- `DirectedGraph.weightedGaugeAction_vertexProj_fst`, `DirectedGraph.weightedGaugeAction_vertexProj_snd`, `DirectedGraph.multiplier_weightedGaugeAction_vertexProj`, `DirectedGraph.isInvariant_multiplierCorner_vertexProj`, `DirectedGraph.cornerWeightedGaugeAction`, `DirectedGraph.coe_cornerWeightedGaugeAction_apply`, `DirectedGraph.isEquivariant_subtype_cornerWeightedGaugeAction`: gauge invariance of $P_V$ and restricted circle action on $P_V C^*(E) P_V$.
- `DirectedGraph.vertexProj_fst_eq_snd_of_mem_diagonal`, `DirectedGraph.compressCLM_vertexProj_eq_fst_of_mem_diagonal`, `DirectedGraph.vertexProj_fst_mem_diagonal`, `DirectedGraph.vertexProj_fst_image_diagonal_eq_compressCLM`: commutation with and preservation of $\mathcal{D}(E)$.
- `DirectedGraph.p_mem_idealGen_vertexProj_of_mem`, `DirectedGraph.isFullProjection_vertexProj_of_forall_p_mem`, `DirectedGraph.isFullProjection_vertexProj_iff`, `DirectedGraph.twoVertexEdgelessGraph_vertexProj_witness`: ideal fullness criterion and disconnected two-vertex benchmark.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Vertex-Subset Multiplier Projections in Graph C^*-Algebras. (25 declarations; Kumjian, Pask & Raeburn 1998; Raeburn & Szymański 2003; Katsoulis & Kribs 2004)
- *theorem, close match* — Theorems proved under standard Lean axioms in Vertex-Subset Multiplier Projections in Graph C^*-Algebras. (9 declarations; Kumjian, Pask & Raeburn 1998; Raeburn & Szymański 2003; Katsoulis & Kribs 2004)

**Sources**: [Davidson 1996](https://doi.org/10.1090/fim/006), *C*-Algebras by Example*; [Rørdam, Larsen & Laustsen 2000](https://doi.org/10.1017/cbo9780511623806), *An Introduction to K-Theory for C*-Algebras*; [Kumjian, Pask & Raeburn 1998](https://doi.org/10.2140/pjm.1998.184.161), *Cuntz–Krieger algebras of directed graphs*; [Raeburn & Szymański 2003](https://doi.org/10.1090/s0002-9947-03-03341-5), *Cuntz-Krieger algebras of infinite graphs and matrices*; [Katsoulis & Kribs 2004](https://doi.org/10.1007/s00208-004-0566-6), *Isomorphisms of algebras associated with directed graphs*


