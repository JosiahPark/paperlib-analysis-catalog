# Polyhedral Banach

Area `PaperLib.Analysis.PolyhedralBanach` of DeepMind's PaperLib: 15 modules, 657 public theorems, 85 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ExtremeContraction` | 41 | Extreme Contractions and Operator Norm-Attainment Sets |
| `FaceFigure` | 21 | Vertex Figures, Face Figures, Simplex Face-Count Lower Bounds, and Coface Bounds |
| `FacePoly` | 67 | Face Numbers, Face Polynomials, Unimodular Equivalence, and Pyramids |
| `FacetLinking` | 57 | Iterated Subfacets, Vertex Barycenters, and Facet-Linking Divisions |
| `FiberSwitch` | 21 | Piecewise-Affine Fiber Polytopes and the Fiber-Switch Face-Polynomial Identity |
| `Hyperrectangle` | 99 | Axis-Aligned Closed Hyperrectangles, Coordinate Faces, and Facet Enumeration |
| `Polytope` | 70 | Compact Convex Polyhedra, Polytopes, and Graded Face Structure |
| `PolytopeSkeleton` | 22 | Polytope 1-Skeletons, Vertex Edge Cones, and Linear Edge Descent |
| `SequenceBall` | 46 | Birkhoff--James Right-Orthogonal Sets and Extreme Points of Sequence-Space Balls |
| `Skeleton` | 20 | Polytope 1-Skeletons, Dual Ascent, Connectivity, and Edge Lifting |
| `SmoothPoint` | 35 | Pointwise Smoothness, Extreme Hahn--Banach Extensions, and Polyhedral Subspaces |
| `Subdivision` | 77 | Polyhedral Subdivisions, Carriers, Dual Graphs, and Piecewise-Affine Subdivisions |
| `TransverseSubdivision` | 9 | Face-Number Inequality for Transverse Polyhedral Subdivisions |
| `UnitBall` | 34 | Unit-Ball Geometry and Duality of Polyhedral Banach Spaces |
| `ZeroOnePolytope` | 38 | 0/1-Polytopes, the Mihail–Vazirani Conjecture, and Hypercube Expansion |

### Extreme Contractions and Operator Norm-Attainment Sets

`PaperLib.Analysis.PolyhedralBanach.ExtremeContraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PolyhedralBanach/ExtremeContraction.lean) · 41 public theorems · 6 definitions · 964 lines

General theory of operator norm-attainment sets and extreme contractions on seminormed, Banach, polyhedral, and finite-dimensional Hilbert spaces.

**Main declarations**

- `ContinuousLinearMap.normAttainmentSet`, `normAttainmentSet_def`, `mem_normAttainmentSet_iff`, `mem_normAttainmentSet_iff_mem_sphere`, `normAttainmentSet_eq_setOf_mem_sphere`, `normAttainmentSet_subset_sphere`, `neg_mem_normAttainmentSet_iff`, `normAttainmentSet_neg`, `normAttainmentSet_nonempty`, `exists_mem_extremePoints_mem_normAttainmentSet`.
- `ContinuousLinearMap.IsExtremeContraction`, `isExtremeContraction_def`, `isExtremeContraction_iff`, `isExtremeContraction_iff_forall_Ioo`, `isExtremeContraction_iff_midpoint`, `IsExtremeContraction.norm_le_one`, `IsExtremeContraction.norm_eq_one_of_nontrivial`, `IsExtremeContraction.norm_eq_one`, `isExtremeContraction_neg_iff`, `isExtremeContraction_zero_punit_left`, `norm_zero_punit_left_ne_one`.
- `ContinuousLinearMap.arrowCongrRealₗᵢ`, `arrowCongrRealₗᵢ_apply`, `arrowCongrRealₗᵢ_symm_apply`, `isExtremeContraction_arrowCongrRealₗᵢ_iff`.
- `ContinuousLinearMap.opNorm_le_one_of_convexHull`, `ContinuousLinearMap.IsExtremeContraction.span_inter_extremePoints_eq_top`.
- `ContinuousLinearMap.isExtremeContraction_iff_forall_norm_eq`, `ContinuousLinearMap.isExtremeContraction_iff_isometry`.
- `ContinuousLinearMap.signedPermFin2CLM`, `signedPermFin2CLM_def`, `signedPermFin2CLM_apply`, `signedPermFin2CLM_false_true_true`, `signedPermFin2CLM_injective`, `signedPermFin2CLM_norm_map`, `signedPermFin2CLM_isExtremeContraction`, `signedPermFin2CLM_finrank_range`, `isExtremeContraction_fin2_iff`, `isExtremeContraction_and_finrank_range_eq_two_fin2_iff`, `natCard_extremeContractions_rank_two_fin2`.
- `isExtremeContraction_id_fin2`, `not_isExtremeContraction_zero_fin2`, `ones_mem_normAttainmentSet_id_fin2`, `zero_notMem_normAttainmentSet_id_fin2`, `e1_notMem_normAttainmentSet_proj_zero_fin2`.

**Literature-linked results**

- *theorem, close match* — Proves extreme-contraction criteria and extreme-point operator norm characterizations on polyhedral and Hilbert spaces. (41 declarations; Grząślewicz 1982; Kadets & Martín 2012)

**Sources**: [Diestel 1975](https://doi.org/10.1007/bfb0082079), *Geometry of Banach Spaces-Selected Topics*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Grząślewicz 1982](https://doi.org/10.1007/bf01457448), *Extreme contractions on real Hilbert spaces*; [Sain, Paul & Hait 2015](https://doi.org/10.1016/j.laa.2015.03.002), *Operator norm attainment and Birkhoff–James orthogonality*; [Kadets & Martín 2012](https://doi.org/10.1016/j.jmaa.2012.06.031), *Extension of isometries between unit spheres of finite-dimensional polyhedral Banach spaces*


### Vertex Figures, Face Figures, Simplex Face-Count Lower Bounds, and Coface Bounds

`PaperLib.Analysis.PolyhedralBanach.FaceFigure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PolyhedralBanach/FaceFigure.lean) · 21 public theorems · 1 definitions · 792 lines

Vertex figures of convex polytopes, their dimension-shifting face bijections, the simplex lower bound on face counts $f_k(Q) \ge \binom{\dim Q + 1}{k + 1}$, and the coface lower bound counting $(e + j)$-faces containing a given nonempty $e$-face via linear projection along the direction subspace of the face.

**Main declarations**

- `Convex.vertexFigure`, `Convex.vertexFigure_def`, `Convex.mem_vertexFigure_iff`, `Convex.vertexFigure_subset`, `Convex.isFace_vertexFigure_of_isFace`.
- `Convex.exists_separating_functional_vertex`, `Convex.isPolytope_vertexFigure`, `Convex.vertexFigure_nonempty`, `Convex.vertexFigure_face_nonempty`, `Convex.affineDim_vertexFigure_face_add_one`, `Convex.affineDim_vertexFigure_add_one`, `Convex.vertexFigure_face_bijOn`, `Convex.vertexFigure_isKFace_bijOn`, `Convex.card_isKFace_mem_eq_faceCount_vertexFigure`, `Convex.exists_vertexFigure`.
- `Convex.simplex_le_faceCount`.
- `Convex.isFace_preimage_inter_of_isFace_image`, `Convex.choose_le_card_coface`.
- Concrete non-vacuity and sharpness witnesses on `Fin 2 → ℝ`.

**Literature-linked results**

- *theorem, close match* — Proves dimension-shifting face bijections on vertex figures and binomial lower bounds for simplex face and coface counts. (21 declarations; Coxeter 1930; Billera & Lee 1981)

**Sources**: [Grünbaum 2003](https://doi.org/10.1007/978-1-4613-0019-9), *Convex Polytopes*; [Ziegler 1995](https://doi.org/10.1007/978-1-4613-8431-1), *Lectures on 0/1-Polytopes*; [Coxeter 1930](https://doi.org/10.1098/rsta.1930.0009), *The polytopes with regular-prismatic vertex figures*; [Larman & Mani 1970](https://doi.org/10.1112/plms/s3-20.1.144), *On the Existence of Certain Configurations within Graphs and the 1-Skeletons of Polytopes*; [Billera & Lee 1981](https://doi.org/10.1016/0097-3165(81)90058-3), *A proof of the sufficiency of McMullen's conditions for f-vectors of simplicial convex polytopes*


### Face Numbers, Face Polynomials, Unimodular Equivalence, and Pyramids

`PaperLib.Analysis.PolyhedralBanach.FacePoly` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PolyhedralBanach/FacePoly.lean) · 67 public theorems · 5 definitions · 1,156 lines

Affine- and unimodular-invariant enumerative face theory of convex polytopes built on `PaperLib.Analysis.PolyhedralBanach.Polytope`, `Mathlib.Analysis.Convex`, and `TauCeti.Analysis.Convex`: relative-interior avoidance and closure, tight-inequality face characterization, affine-equivalence invariance, face counts $f_k(Q)$, face polynomials $F_Q(t) = \sum_{k=0}^{\dim Q} f_k(Q)\, t^k \in \mathbb{Z}[t]$, unimodular equivalence via $\mathrm{GL}_n(\mathbb{Z})$, pyramids with $F_{\mathrm{pyr}(Q)}(t) = 1 + (1 + t) F_Q(t)$, and concrete `Fin 2 → ℝ` witnesses.

**Main declarations**

- `Convex.exists_mem_intrinsicInterior_not_mem_biUnion`, `Convex.not_subset_biUnion_proper_affineSubspace`, `Convex.closure_intrinsicInterior_eq_closure`, `Convex.closure_intrinsicInterior_eq_of_isClosed`, `Convex.isFace_eq_inter_tight_defining`, `Convex.affineDim_lt_of_isFace_ne`, `Convex.disjoint_intrinsicInterior_of_isFace_ne`, `Convex.eq_biUnion_intrinsicInterior_nonemptyFaces`.
- `Convex.IsPolytope.image_affineEquiv`, `Convex.affineDim_image_affineEquiv`, `Convex.IsFace.image_affineEquiv`, `Convex.IsKFace.image_affineEquiv`, `Convex.IsFacet.image_affineEquiv`, `Convex.IsEdge.image_affineEquiv`.
- `Convex.faceCount`, `Convex.faceCount_eq_zero_of_gt`, `Convex.faceCount_affineDim_eq_one`, `Convex.faceCount_zero_eq_card_extremePoints`, `Convex.facePoly`, `Convex.coeff_facePoly_of_le`, `Convex.coeff_facePoly`, `Convex.natDegree_facePoly_le`, `Convex.IsPolytope.nonemptyFacesFinset`, `Convex.facePoly_eq_sum_nonemptyFaces`, `Convex.faceCount_image_affineEquiv`, `Convex.facePoly_image_affineEquiv`.
- `Convex.UnimodularlyEquivalent`, `Convex.UnimodularlyEquivalent.{refl,symm,trans}`, `Convex.UnimodularlyEquivalent.{faceCount_eq,facePoly_eq}`, `Convex.unimodularlyEquivalent_iff_matrix`.
- `Convex.pyramid`, `Convex.isPolytope_pyramid`, `Convex.affineDim_pyramid`, `Convex.isFace_base_pyramid`, `Convex.isFace_apex_pyramid`, `Convex.isFace_pyramid_of_isFace`, `Convex.pyramid_inter_base_eq`, `Convex.isFace_pyramid_iff`, `Convex.faceCount_pyramid`, `Convex.facePoly_pyramid`.

**Literature-linked results**

- *theorem, close match* — Proves affine and unimodular invariance of face polynomials, tight-inequality face characterizations, and pyramid face recursions. (67 declarations; Billera & Lee 1981; Hibi & Li 2016)

**Sources**: [Ziegler 1995](https://doi.org/10.1007/978-1-4613-8431-1), *Lectures on 0/1-Polytopes*; [Grünbaum 2003](https://doi.org/10.1007/978-1-4613-0019-9), *Convex Polytopes*; [Billera & Lee 1981](https://doi.org/10.1016/0097-3165(81)90058-3), *A proof of the sufficiency of McMullen's conditions for f-vectors of simplicial convex polytopes*; [Hibi & Li 2016](https://doi.org/10.7146/math.scand.a-23291), *Unimodular Equivalence of Order and Chain Polytopes*


### Iterated Subfacets, Vertex Barycenters, and Facet-Linking Divisions

`PaperLib.Analysis.PolyhedralBanach.FacetLinking` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PolyhedralBanach/FacetLinking.lean) · 57 public theorems · 5 definitions · 1,037 lines

Flags: 1 formalization caveat

Facet sets, iterated subfacets, vertex barycenters, pyramid and iterated-pyramid facet classifications, simplex facet descriptions, proper polytope divisions, and the facet-linking operator on convex polytopes in finite-dimensional real normed spaces, built on `PaperLib.Analysis.PolyhedralBanach.{Polytope,FacePoly}`, `Convex.IsSimplex`, and `TauCeti.Analysis.Convex.{Combination,Intrinsic}`.

**Main declarations**

- `Convex.facets`, `Convex.facets_def`, `Convex.mem_facets_iff`, `Convex.IsPolytope.facets_finite`, `Convex.facets_image_affineEquiv`, `Convex.iteratedSubfacets`, `Convex.iteratedSubfacets_def`, `Convex.iteratedSubfacets_zero`, `Convex.iteratedSubfacets_one`, `Convex.iteratedSubfacets_succ`, `Convex.IsPolytope.{finite_iteratedSubfacets,mem_iteratedSubfacets_iff_isKFace}`, `Convex.IsPolytope.iteratedSubfacets_eq_empty_of_gt`.
- `Convex.vertexBarycenter`, `Convex.vertexBarycenter_{def,eq_centroid,eq_smul_sum}`, `Convex.IsPolytope.{vertexBarycenter_mem_intrinsicInterior,vertexBarycenter_mem_interior}`, `Convex.IsPolytope.vertexBarycenter_mem`.
- `Convex.facets_pyramid_of_one_le_affineDim`, `Convex.IsFacet.notMem_affineSpan_of_mem_interior`, `Convex.IsFacet.{affineDim_pyramid_of_mem_interior,nonempty_interior_pyramid_of_mem_interior}`, `Convex.facets_pyramid_of_isFacet_of_mem_interior`, `Convex.facets_pyramid_singleton`, `Convex.injective_and_notMem_affineSpan_of_affineDim_eq`, `Convex.facets_convexHull_range_union_of_affineDim_eq`, `Convex.ncard_facets_convexHull_range_union_le`, `Convex.facets_closedSimplex`, `Convex.IsSimplex.{facets_eq,ncard_facets}`.
- `Convex.IsProperPolytopeDivision`, `Convex.isProperPolytopeDivision_{def,iff,iff_affineDim}`, `Convex.facetLinking`, `Convex.facetLinking_def`, `Convex.mem_facetLinking_iff`, `Convex.IsPolytope.finite_facetLinking`, `Convex.ncard_facetLinking_le`, `Convex.IsSimplex.isSimplex_of_mem_facetLinking`, `Convex.IsPolytope.{isProperPolytopeDivision_facetLinking,ncard_facetLinking_eq}`, `Convex.IsProperPolytopeDivision.{refine,refine_vertexBarycenter}`, and `Fin 2 → ℝ` witnesses.

**Literature-linked results**

- *theorem, close match* — Proves facet classifications for pyramids and simplices and structural properties of facet-linking divisions. (57 declarations; Billera & Lee 1981; Tawarmalani, Richard & Xiong 2012)

**Sources**: [Ziegler 1995](https://doi.org/10.1007/978-1-4613-8431-1), *Lectures on 0/1-Polytopes*; [Brøndsted 1983](https://doi.org/10.1007/978-1-4612-1148-8), *An Introduction to Convex Polytopes*; [Billera & Lee 1981](https://doi.org/10.1016/0097-3165(81)90058-3), *A proof of the sufficiency of McMullen's conditions for f-vectors of simplicial convex polytopes*; [Tawarmalani, Richard & Xiong 2012](https://doi.org/10.1007/s10107-012-0581-4), *Explicit convex and concave envelopes through polyhedral subdivisions*


### Piecewise-Affine Fiber Polytopes and the Fiber-Switch Face-Polynomial Identity

`PaperLib.Analysis.PolyhedralBanach.FiberSwitch` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PolyhedralBanach/FiberSwitch.lean) · 21 public theorems · 4 definitions · 962 lines

General piecewise-affine fiber polytopes $Q(B, L, U) = \{(x, z) \in B \times \mathbb{R} : L(x) \le z \le U(x)\}$ for convex piecewise-affine $L = \max_i \ell_i$ and concave piecewise-affine $U = \min_j u_j$ over a convex polytope $B$, built on `PaperLib.Analysis.PolyhedralBanach.{Polytope,FacePoly,Subdivision}`: Minkowski–Weyl polytopality of fiber polytopes, identification of the min-subdivision of $u_j - \ell_i$ with the common refinement of the max-subdivision of $\ell$ and min-subdivision of $u$, complete classification of vertical, lower-graph, upper-graph, and overlap faces, the general fiber-polytope face-polynomial expansion, Fourier's fiber-switch face-polynomial identity, and concrete non-vacuity witnesses on `ℝ × ℝ`.

**Main declarations**

- `Convex.fiberPolytope`, `Convex.fiberPolytope_def`, `Convex.mem_fiberPolytope_iff`, `Convex.fiberPolytope_nonempty`, `Convex.fst_image_fiberPolytope`, `Convex.isFace_fiberPolytope_of_isFace`, `Convex.affineDim_fiberPolytope_of_exists_lt`, `Convex.isPolytope_fiberPolytope_pwMax_pwMin`.
- `Convex.pwMin_sub_eq_pwMin_sub_pwMax`, `Convex.minCell_sub_eq_inter`, `Convex.minSubdivision_sub_eq_refinement`.
- `Convex.IsVerticalFace`, `Convex.isVerticalFace_def`, `Convex.isVerticalFace_iff`, `Convex.isFace_and_subset_lowerGraph_iff`, `Convex.isFace_and_subset_upperGraph_iff`, `Convex.isFace_and_subset_bothGraphs_iff`, `Convex.affineDim_lowerGraph_image`, `Convex.affineDim_upperGraph_image`.
- `Convex.facePoly_fiberPolytope_pwMax_pwMin`, `Convex.facePoly_fiberSwitch`.
- Concrete witnesses: `Convex.facePoly_fiberSwitch_unitTriangle_real`, `Convex.exists_isVerticalFace_and_not_isVerticalFace_real`.

**Literature-linked results**

- *theorem, exact match* — Proves Minkowski-Weyl polytopality of piecewise-affine fiber polytopes and the fiber-switch face-polynomial identity. (21 declarations; Billera & Sturmfels 1992; Billera & Sturmfels 1994)

**Sources**: [Ziegler 1995](https://doi.org/10.1007/978-1-4613-8431-1), *Lectures on 0/1-Polytopes*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Billera & Sturmfels 1992](https://doi.org/10.2307/2946575), *Fiber Polytopes*; [Billera & Sturmfels 1994](https://doi.org/10.1112/s0025579300007440), *Iterated fiber polytopes*


### Axis-Aligned Closed Hyperrectangles, Coordinate Faces, and Facet Enumeration

`PaperLib.Analysis.PolyhedralBanach.Hyperrectangle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PolyhedralBanach/Hyperrectangle.lean) · 99 public theorems · 11 definitions · 1,320 lines

Axis-aligned closed hyperrectangles (`Convex.piBox` in `ι → ℝ` and `Convex.euclideanBox` in `EuclideanSpace ℝ ι`), coordinate slices and coordinate faces, continuous linear/affine transfer via `EuclideanSpace.equiv ι ℝ`, polytopality, extreme points, vertex centroids, topological interiors, affine dimensions, complete face-lattice and facet classifications, subface facet counts, face polynomials, and sharpness witnesses on `EuclideanSpace ℝ (Fin 2)`.

**Main declarations**

- `Convex.piBox`, `Convex.piBoxLowerSlice`, `Convex.piBoxUpperSlice`, `Convex.piBoxFace`, `Convex.euclideanBox`, `Convex.euclideanBoxLowerSlice`, `Convex.euclideanBoxUpperSlice`, `Convex.euclideanBoxFace`, `Convex.piBox_eq_univ_pi`, `Convex.image_symm_equiv_piBox`, `Convex.image_symm_equiv_piBoxLowerSlice`, `Convex.image_symm_equiv_piBoxUpperSlice`, `Convex.image_symm_equiv_piBoxFace`.
- `Convex.nonempty_piBox_iff`, `Convex.nonempty_euclideanBox_iff`, `Convex.isPolytope_piBox`, `Convex.isPolytope_euclideanBox`, `Convex.extremePoints_piBox`, `Convex.extremePoints_euclideanBox`, `Convex.centroid_extremePoints_piBox`, `Convex.centroid_extremePoints_euclideanBox`, `Convex.hasCentroidAtOrigin_piBox_iff`, `Convex.hasCentroidAtOrigin_euclideanBox_iff`, `Convex.interior_piBox`, `Convex.interior_euclideanBox`, `Convex.nonempty_interior_piBox_iff`, `Convex.nonempty_interior_euclideanBox_iff`, `Convex.affineDim_piBox`, `Convex.affineDim_euclideanBox`, `Convex.nonempty_and_affineDim_piBox_eq_card_iff`, `Convex.nonempty_and_affineDim_euclideanBox_eq_card_iff`, `Convex.affineDim_piBox_eq_card_iff_of_le`, `Convex.affineDim_euclideanBox_eq_card_iff_of_le`, `Convex.affineDim_piBox_eq_card_iff`, `Convex.affineDim_euclideanBox_eq_card_iff`.
- `Convex.isFace_piBoxFace`, `Convex.isFace_euclideanBoxFace`, `Convex.piBoxFace_nonempty`, `Convex.euclideanBoxFace_nonempty`, `Convex.affineDim_piBoxFace`, `Convex.affineDim_euclideanBoxFace`, `Convex.isFace_piBox_iff`, `Convex.isFace_euclideanBox_iff`, `Convex.piBoxFace_eq_iff`, `Convex.euclideanBoxFace_eq_iff`, `Convex.facePoly_piBox`, `Convex.facePoly_euclideanBox`, `Convex.faceCount_piBox`, `Convex.faceCount_euclideanBox`.
- `Convex.isFacet_piBox_iff_of_le`, `Convex.isFacet_euclideanBox_iff_of_le`, `Convex.isFacet_piBox_iff`, `Convex.isFacet_euclideanBox_iff`, `Convex.setOf_isFacet_piBox`, `Convex.setOf_isFacet_euclideanBox`, `Convex.piBoxLowerSlice_ne_piBoxUpperSlice`, `Convex.euclideanBoxLowerSlice_ne_euclideanBoxUpperSlice`, `Convex.piBoxLowerSlice_inj`, `Convex.euclideanBoxLowerSlice_inj`, `Convex.piBoxUpperSlice_inj`, `Convex.euclideanBoxUpperSlice_inj`, `Convex.ncard_isFacet_piBox`, `Convex.ncard_isFacet_euclideanBox`, `Convex.ncard_isFacet_of_isKFace_piBox`, `Convex.ncard_isFacet_of_isKFace_euclideanBox`, `Convex.isKFace_zero_piBox_iff`, `Convex.isKFace_zero_euclideanBox_iff`, `Convex.exists_mem_extremePoints_of_isKFace_zero_piBox`, `Convex.exists_mem_extremePoints_of_isKFace_zero_euclideanBox`, `Convex.euclideanBox_unitSquare_fin_two`, `Convex.euclideanBox_degenerateSegment_fin_two`.

**Literature-linked results**

- *theorem, close match* — Proves polytopality, extreme-point and centroid formulas, and complete face-lattice and facet counts for hyperrectangles. (99 declarations; Fleiner, Kaibel & Rote 2000; Kortenkamp, Richter-Gebert, Sarangarajan & Ziegler 1997)

**Sources**: [Grünbaum 2003](https://doi.org/10.1007/978-1-4613-0019-9), *Convex Polytopes*; [Brøndsted 1983](https://doi.org/10.1007/978-1-4612-1148-8), *An Introduction to Convex Polytopes*; [Fleiner, Kaibel & Rote 2000](https://doi.org/10.1006/eujc.1999.0326), *Upper Bounds on the Maximal Number of Facets of 0/1-Polytopes*; [Kortenkamp, Richter-Gebert, Sarangarajan & Ziegler 1997](https://doi.org/10.1007/pl00009303), *Extremal Properties of 0/1-Polytopes*


### Compact Convex Polyhedra, Polytopes, and Graded Face Structure

`PaperLib.Analysis.PolyhedralBanach.Polytope` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PolyhedralBanach/Polytope.lean) · 70 public theorems · 10 definitions · 1,008 lines

Compact convex polyhedra, Minkowski–Weyl equivalence with polytopes, affine dimension, graded faces ($k$-faces, facets, edges), minimal faces, and upward/downward face chains built on `TauCeti.IsConvexPolyhedron`, `PointedCone.fg_iff_dualFG`, `Convex.IsPolytope`, `Convex.IsFace`, and `TauCeti.Analysis.Convex.{Exposed,Extreme,Polyhedron.Boundary}`.

**Main declarations**

- `ContinuousLinearMap`: `supportingHalfspace`, `interior_supportingHalfspace`, `frontier_supportingHalfspace`, `frontier_zero_supportingHalfspace`.
- `Convex`: `IsCompactPolyhedron`, `isCompactPolyhedron_iff_exists_halfspace`, `isCompactPolyhedron_iff_exists_ne_zero_supportingHalfspace`, `isCompactPolyhedron_iff_nonempty_and_isPolytope`, `affineDim`, `IsKFace`, `IsFacet`, `IsEdge`, `IsPolytope.{extremePoints_finite,convexHull_extremePoints,isFace_iff_convex_and_isExtreme}`, `IsPolytope.{isFace_iff_isExtreme,of_isFace,finite_faces}`, `IsCompactPolyhedron.isFace_tfae`, `IsFace.{inter,trans,extremePoints_eq,eq_convexHull_extremePoints}`, `minimalFace`, `isFace_minimalFace`, `mem_intrinsicInterior_minimalFace`, `exists_isFacet_superset`, `exists_isKFace_succ_of_isKFace`, `eq_minimalFace_iff_not_exists_{ssubset,pred}`, `existsUnique_minimalFace`, convex-combination rigidity, and `Fin 2 → ℝ` witnesses.

**Literature-linked results**

- *theorem, close match* — Proves Minkowski-Weyl equivalence with polytopes, graded face properties, and upward and downward face chains. (70 declarations; Balinski 1961; Fonf 1981)

**Sources**: [Ziegler 1995](https://doi.org/10.1007/978-1-4613-8431-1), *Lectures on 0/1-Polytopes*; [Grünbaum 2003](https://doi.org/10.1007/978-1-4613-0019-9), *Convex Polytopes*; [Balinski 1961](https://doi.org/10.2140/pjm.1961.11.431), *On the graph structure of convex polyhedra in n-space*; [Fonf 1981](https://doi.org/10.1007/bf01137813), *Polyhedral Banach spaces*


### Polytope 1-Skeletons, Vertex Edge Cones, and Linear Edge Descent

`PaperLib.Analysis.PolyhedralBanach.PolytopeSkeleton` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PolyhedralBanach/PolytopeSkeleton.lean) · 22 public theorems · 2 definitions · 735 lines

Vertex adjacency, the $1$-skeleton graph, vertex feasible-cone generation by incident edge directions, linear edge descent, and connectedness of the $1$-skeleton for arbitrary finite- dimensional convex polytopes (`Convex.IsPolytope`), built on `PaperLib.Analysis.PolyhedralBanach.{Polytope,FacePoly,FaceFigure}`:

1. **Vertex adjacency and 1-skeleton (`Convex.IsAdjacentVertex`, `Convex.polytopeSkeleton`)**: equivalence between `IsAdjacentVertex P u v` and existence of an edge (`1`-face) containing both `u` and `v`, segment characterization of `1`-faces (`Convex.isEdge_iff_exists_segment`), and invariance under affine equivalences.
2. **Vertex feasible-cone generation (`Convex.IsPolytope.exists_finset_sum_isAdjacentVertex`, `Convex.IsPolytope.sub_mem_hull_adjacentVertices`)**: at any extreme point `v` of a polytope `P`, every feasible difference `y - v` (`y ∈ P`) lies in the pointed conic hull of adjacent-edge directions `{w - v | IsAdjacentVertex P v w}`, proved via vertex figures.
3. **Linear edge descent and 1-skeleton connectedness**: `Convex.IsPolytope.exists_isAdjacentVertex_lt_linear`, `Convex.IsPolytope.exists_isAdjacentVertex_lt_affine`, `Convex.IsPolytope.reflTransGen_isAdjacentVertex`, and `Convex.IsPolytope.polytopeSkeleton_connected`, establishing connectedness of the $1$-skeleton of every nonempty convex polytope.
4. **Concrete witnesses on `Fin 2 → ℝ`**: positive connectedness and strict edge-descent witnesses on the unit square `[-1, 1]²`, and a negative witness showing an optimal vertex admits no strictly improving adjacent vertex.

**Main declarations**

- `Convex.IsAdjacentVertex`, `Convex.isAdjacentVertex_def`, `Convex.isAdjacentVertex_iff`, `Convex.IsAdjacentVertex.symm`, `Convex.isAdjacentVertex_iff_exists_isEdge`, `Convex.isEdge_iff_exists_segment`, `Convex.IsAdjacentVertex.image_affineEquiv`.
- `Convex.polytopeSkeleton`, `Convex.polytopeSkeleton_def`, `Convex.polytopeSkeleton_adj`.
- `Convex.IsPolytope.exists_finset_sum_isAdjacentVertex`, `Convex.IsPolytope.sub_mem_hull_adjacentVertices`.
- `Convex.IsPolytope.exists_isAdjacentVertex_lt_linear`, `Convex.IsPolytope.exists_isAdjacentVertex_lt_affine`, `Convex.IsPolytope.reflTransGen_isAdjacentVertex`, `Convex.IsPolytope.polytopeSkeleton_connected`.
- `Convex.exists_isAdjacentVertex_lt_unitSquare_fin_two`, `Convex.not_exists_isAdjacentVertex_lt_min_unitSquare_fin_two`, `Convex.polytopeSkeleton_connected_unitSquare_fin_two`.

**Literature-linked results**

- *theorem, exact match* — Proves vertex feasible-cone generation by incident edge directions, linear edge descent, and 1-skeleton connectedness. (22 declarations; Balinski 1961; Larman & Mani 1970)

**Sources**: [Grünbaum 2003](https://doi.org/10.1007/978-1-4613-0019-9), *Convex Polytopes*; [Ziegler 1995](https://doi.org/10.1007/978-1-4613-8431-1), *Lectures on 0/1-Polytopes*; [Balinski 1961](https://doi.org/10.2140/pjm.1961.11.431), *On the graph structure of convex polyhedra in n-space*; [Larman & Mani 1970](https://doi.org/10.1112/plms/s3-20.1.144), *On the Existence of Certain Configurations within Graphs and the 1-Skeletons of Polytopes*


### Birkhoff--James Right-Orthogonal Sets and Extreme Points of Sequence-Space Balls

`PaperLib.Analysis.PolyhedralBanach.SequenceBall` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PolyhedralBanach/SequenceBall.lean) · 46 public theorems · 1 definitions · 806 lines

This module develops two reusable components of finite-dimensional polyhedral Banach-space geometry over `𝕜` (`ℝ` or `ℂ` via `[RCLike 𝕜]`):

1. **Birkhoff--James right-orthogonal sets** (`NormedSpace.birkhoffRightOrthogonal`), built on `NormedSpace.IsBirkhoffOrthogonal` (`PaperLib.Analysis.NormedSpace.Orthogonality`) and `TauCeti.dualitySet` (`TauCeti.Analysis.Normed.Module.DualitySet`). We establish cone and homogeneity properties, linear-isometry invariance, Hahn--Banach existence of codimension-one subspaces inside `x^⊥`, existence of nonzero right-orthogonal vectors when `1 < Module.rank 𝕜 X`, and sharpness witnesses for both `[Nontrivial X]` and `1 < Module.rank 𝕜 X`.
2. **Extreme points, polyhedrality, and convex-hull representations of finite `ℓ_∞` and `ℓ_1` closed unit balls** (`ι → 𝕜` and `PiLp 1 (fun _ : ι ↦ 𝕜)` for `[Fintype ι]`, `[RCLike 𝕜]`): coordinatewise and basis-vector characterizations (including the `[IsEmpty ι]` sharpness case), polyhedrality over `ℝ` vs. non-polyhedrality over `ℂ`, constructive polar and convex-hull representations of both closed unit balls, and explicit `[Nontrivial]` witnesses on `Fin 2`.

**Main declarations**

- `NormedSpace.birkhoffRightOrthogonal`, `NormedSpace.birkhoffRightOrthogonal_def`, `NormedSpace.mem_birkhoffRightOrthogonal_iff`, `NormedSpace.mem_birkhoffRightOrthogonal_iff_forall`, `NormedSpace.zero_mem_birkhoffRightOrthogonal`, `NormedSpace.birkhoffRightOrthogonal_nonempty`, `NormedSpace.birkhoffRightOrthogonal_zero`, `NormedSpace.smul_mem_birkhoffRightOrthogonal`, `NormedSpace.neg_mem_birkhoffRightOrthogonal`, `NormedSpace.neg_mem_birkhoffRightOrthogonal_iff`, `NormedSpace.birkhoffRightOrthogonal_neg`, `NormedSpace.smul_mem_birkhoffRightOrthogonal_iff`, `NormedSpace.birkhoffRightOrthogonal_smul`, `LinearIsometry.mem_birkhoffRightOrthogonal_iff`, `LinearIsometryEquiv.image_birkhoffRightOrthogonal`, `NormedSpace.self_notMem_birkhoffRightOrthogonal`, `NormedSpace.birkhoffRightOrthogonal_ne_univ`: definition, homogeneity, and isometry-invariance API for `birkhoffRightOrthogonal`.
- `NormedSpace.birkhoffRightOrthogonal_one_real`, `NormedSpace.snd_mem_birkhoffRightOrthogonal_fst_prod`, `NormedSpace.fst_notMem_birkhoffRightOrthogonal_fst_prod`, `NormedSpace.not_exists_submodule_rank_quotient_eq_one_of_subsingleton`: concrete witnesses and sharpness checks.
- `NormedSpace.ker_subset_birkhoffRightOrthogonal_of_mem_dualitySet`, `NormedSpace.exists_hyperplane_subset_birkhoffRightOrthogonal_of_ne_zero`, `NormedSpace.exists_submodule_subset_birkhoffRightOrthogonal`, `NormedSpace.exists_ne_zero_mem_birkhoffRightOrthogonal`: duality-set hyperplane and nonzero right-orthogonal existence theorems.
- `NormedSpace.mem_extremePoints_closedBall_pi_iff`, `NormedSpace.extremePoints_closedBall_pi_eq`, `NormedSpace.isPolyhedral_pi_real`, `NormedSpace.not_isPolyhedral_pi_complex`, `NormedSpace.closedBall_pi_eq_convexHull_norm_eq_one`, `NormedSpace.closedBall_pi_eq_convexHull_extremePoints`, `NormedSpace.closedBall_pi_eq_convexHull_abs_eq_one`: finite `ℓ_∞` extreme points, polyhedrality, and convex-hull identities.
- `NormedSpace.extremePoints_closedBall_piLp_one_empty`, `NormedSpace.zero_mem_extremePoints_closedBall_piLp_one_of_isEmpty`, `NormedSpace.mem_extremePoints_closedBall_piLp_one_iff`, `NormedSpace.mem_extremePoints_closedBall_piLp_one_iff_exists_basisFun`, `NormedSpace.isPolyhedral_piLp_one_real`, `NormedSpace.not_isPolyhedral_piLp_one_complex`, `NormedSpace.piLp_one_eq_sum_norm_smul_basisFun`, `NormedSpace.exists_convex_comb_basisFun_of_mem_sphere_piLp_one`, `NormedSpace.sphere_piLp_one_subset_convexHull_extremePoints`, `NormedSpace.closedBall_piLp_one_subset_convexHull_extremePoints`, `NormedSpace.closedBall_piLp_one_eq_convexHull_extremePoints`: finite `ℓ_1` extreme points, polar decomposition, polyhedrality, and convex-hull identities.
- `NormedSpace.exists_extremePoints_closedBall_witness_fin2_real`, `NormedSpace.exists_extremePoints_closedBall_witness_fin2_complex`, `NormedSpace.exists_extremePoints_closedBall_witness_piLp_one_fin2_real`, `NormedSpace.exists_extremePoints_closedBall_witness_piLp_one_fin2_complex`: explicit positive and negative `[Nontrivial]` witnesses.

**Literature-linked results**

- *theorem, close match* — Proves cone properties of Birkhoff-James orthogonality and extreme-point polyhedrality of finite l_infty and l_1 balls. (46 declarations; Birkhoff 1935; Bhattacharyya & Grover 2013)

**Sources**: [Diestel 1975](https://doi.org/10.1007/bfb0082079), *Geometry of Banach Spaces-Selected Topics*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Birkhoff 1935](https://doi.org/10.1215/s0012-7094-35-00115-6), *Orthogonality in linear metric spaces*; [Sain 2017](https://doi.org/10.1016/j.jmaa.2016.10.064), *Birkhoff–James orthogonality of linear operators on finite dimensional Banach spaces*; [Bhattacharyya & Grover 2013](https://doi.org/10.1016/j.jmaa.2013.05.022), *Characterization of Birkhoff–James orthogonality*


### Polytope 1-Skeletons, Dual Ascent, Connectivity, and Edge Lifting

`PaperLib.Analysis.PolyhedralBanach.Skeleton` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PolyhedralBanach/Skeleton.lean) · 20 public theorems · 3 definitions · 757 lines

Graph-theoretic and geometric structure of the 1-skeleton (vertex–edge graph) of a convex polytope in a finite-dimensional real normed space, built on `PaperLib.Analysis.PolyhedralBanach.{Polytope,FacePoly,FaceFigure}` and `Mathlib.Combinatorics.SimpleGraph.Connectivity.Connected`:

- **Face restriction and edges as segments**: any face of a polytope contained in another face is a face of that face (`Convex.isFace_of_isFace_of_subset`); edges of a face are precisely edges of the ambient polytope contained in that face (`Convex.IsFace.isEdge_iff`); every edge is the closed segment between two distinct extreme points (`Convex.IsEdge.extremePoints_eq_pair`, `Convex.isEdge_segment_iff`).
- **Polytope 1-skeleton graph**: `Convex.polytopeGraph` on `P.extremePoints ℝ`, with face subgraph embedding (`Convex.IsFace.polytopeGraph_adj_iff`) and invariance under continuous linear equivalences (`Convex.polytopeGraphCongrEquiv`).
- **Dual ascent, connectivity, and non-coplanarity**: via vertex figures at an extreme point, any linear functional taking a strictly larger value somewhere on `P` increases strictly along an incident edge (`Convex.IsPolytope.exists_adj_lt_dual`), yielding connectivity of the 1-skeleton (`Convex.IsPolytope.connected_polytopeGraph`), escape from any proper affine subspace containing `v` (`Convex.IsPolytope.exists_adj_not_mem_affineSubspace`), and non-coplanarity of incident edges at a vertex of a full-dimensional polytope (`Convex.IsPolytope.exists_adj_ne_dual_at_vertex`, `Convex.IsPolytope.incident_edges_not_subset_hyperplane`).
- **Edge lifting under continuous linear maps**: lifting edges of linear images along preimages of segment faces (`Convex.IsPolytope.exists_adj_mem_preimage_of_isFace_image`).
- **Concrete non-vacuity and sharpness witnesses** on `Fin 2 → ℝ`: the standard unit triangle has a connected 1-skeleton and non-coplanar incident edges, whereas the 1-dimensional unit segment `segment ℝ 0 ![1, 0]` has all incident edges contained in the hyperplane `{x | x 1 = 0}`, and the non-passing hyperplane `{x | x 0 + x 1 = 1}` contains all neighbors of `(0, 0)` in the standard triangle.

**Main declarations**

- `Convex.isFace_of_isFace_of_subset`, `Convex.IsFace.isEdge_iff`, `Convex.IsEdge.extremePoints_eq_pair`, `Convex.isEdge_segment_iff`.
- `Convex.polytopeGraph`, `Convex.polytopeGraph_def`, `Convex.polytopeGraph_adj`, `Convex.polytopeGraph_adj_iff_isEdge`, `Convex.IsFace.polytopeGraph_adj_iff`, `Convex.polytopeGraphCongrEquiv`.
- `Convex.IsPolytope.exists_adj_lt_dual`, `Convex.IsPolytope.connected_polytopeGraph`, `Convex.IsPolytope.exists_adj_not_mem_affineSubspace`, `Convex.IsPolytope.exists_adj_ne_dual_at_vertex`, `Convex.IsPolytope.incident_edges_not_subset_hyperplane`.
- `Convex.IsPolytope.exists_adj_mem_preimage_of_isFace_image`.
- `Convex.connected_polytopeGraph_unitTriangle_fin_two`, `Convex.incident_edges_unitTriangle_not_subset_hyperplane_fin_two`, `Convex.incident_edges_unitSegment_subset_hyperplane_fin_two`, `Convex.exists_hyperplane_containing_all_neighbors_unitTriangle_fin_two`.

**Literature-linked results**

- *theorem, exact match* — Proves face subgraphs, dual-ascent connectedness, and edge lifting under continuous linear surjections. (20 declarations; Balinski 1961; Larman & Mani 1970)

**Sources**: [Ziegler 1995](https://doi.org/10.1007/978-1-4613-8431-1), *Lectures on 0/1-Polytopes*; [Brøndsted 1983](https://doi.org/10.1007/978-1-4612-1148-8), *An Introduction to Convex Polytopes*; [Balinski 1961](https://doi.org/10.2140/pjm.1961.11.431), *On the graph structure of convex polyhedra in n-space*; [Larman & Mani 1970](https://doi.org/10.1112/plms/s3-20.1.144), *On the Existence of Certain Configurations within Graphs and the 1-Skeletons of Polytopes*


### Pointwise Smoothness, Extreme Hahn--Banach Extensions, and Polyhedral Subspaces

`PaperLib.Analysis.PolyhedralBanach.SmoothPoint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PolyhedralBanach/SmoothPoint.lean) · 35 public theorems · 4 definitions · 916 lines

Pointwise smooth points on the unit sphere, absolute norm-attainment sets of continuous linear functionals, Singer's extreme Hahn--Banach extension theorem, Rockafellar's relative-interior characterization for polytopes, finite-dimensional dual smoothness, and polyhedral subspace, unit-sphere, facet, and smooth-point characterizations built on `PaperLib.Analysis.NormedSpace.Smoothness`, `PaperLib.Analysis.PolyhedralBanach.Polytope`, `PaperLib.Analysis.PolyhedralBanach.UnitBall`, and `TauCeti.Analysis.Normed.Module.DualitySet`.

**Main declarations**

- `NormedSpace`: `smoothPoints` (`_def`, `mem_smoothPoints_iff`, `smoothPoints_subset_sphere`, `mem_smoothPoints_iff_existsUnique_dual`, `mem_smoothPoints_iff_exists_hasDerivAt`, `neg_mem_smoothPoints_iff`, `smoothPoints_neg`, `isSmoothNorm_iff_smoothPoints_eq_sphere`), `LinearIsometryEquiv.{mem_smoothPoints_iff,image_smoothPoints}`.
- `StrongDual`: `absNormAttainmentSet` (`_def`, `mem_absNormAttainmentSet_iff`, `_subset_sphere`, `_subset_closedBall`, `_eq_normExposedFace_of_norm_eq_one`, `_smul_of_pos`, `_nonempty`, `_subset_of_comp_subtypeL`), `mem_extremePoints_of_absNormAttainmentSet_eq_singleton`, `exists_extremePoints_extension`, `exists_extremePoints_extension_norm_eq`.
- `Convex`: `IsPolytope.mem_intrinsicInterior_iff_exists_pos_combo`, `IsPolytope.mem_intrinsicInterior_iff_exists_fin_pos_combo`.
- `NormedSpace`: `mem_smoothPoints_strongDual_iff_exists_absNormAttainmentSet_eq_singleton`, `mem_smoothPoints_strongDual_iff`, `dualitySet_subsingleton_strongDual_iff`, `IsPolyhedral.submodule`, `IsPolyhedral.mem_closedBall_iff_forall_extremePoints_dual`, `IsPolyhedral.mem_closedBall_iff_forall_extremePoints_dual_le`, `IsPolyhedral.mem_sphere_iff_sSup_extremePoints_dual`, `IsPolyhedral.mem_sphere_iff_sup'_extremePoints_dual`, `IsPolyhedral.isFacet_iff_existsUnique_absNormAttainmentSet`, `IsPolyhedral.mem_smoothPoints_iff_exists_isFacet_intrinsicInterior`, and concrete `Fin 2 → ℝ` smooth/non-smooth witnesses.

**Literature-linked results**

- *theorem, close match* — Proves Singer's extreme Hahn-Banach extension theorem, relative-interior facet criteria, and polyhedral subspace smoothness. (35 declarations; Phelps 1960; Paul, Sain & Ghosh 2016)

**Sources**: [Diestel 1975](https://doi.org/10.1007/bfb0082079), *Geometry of Banach Spaces-Selected Topics*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Phelps 1960](https://doi.org/10.1090/s0002-9947-1960-0113125-4), *Uniqueness of Hahn-Banach extensions and unique best approximation.*; [Fonf 1990](https://doi.org/10.1007/bf01056615), *Three characterizations of polyhedral Banach spaces*; [Paul, Sain & Ghosh 2016](https://doi.org/10.1016/j.laa.2016.06.024), *Birkhoff–James orthogonality and smoothness of bounded linear operators*


### Polyhedral Subdivisions, Carriers, Dual Graphs, and Piecewise-Affine Subdivisions

`PaperLib.Analysis.PolyhedralBanach.Subdivision` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PolyhedralBanach/Subdivision.lean) · 77 public theorems · 16 definitions · 1,440 lines

Flags: 1 formalization caveat

Polyhedral subdivisions of convex polytopes in finite-dimensional real normed spaces, built on `PaperLib.Analysis.PolyhedralBanach.{Polytope,FacePoly}`, `TauCeti`, and `Mathlib`: relative-interior partitions, face polynomials, common refinements, face restrictions, cell carriers, dual-graph connectivity, shared-facet carriers, piecewise-affine max/min subdivisions, transversality relative to faces, and positive/negative non-vacuity witnesses on `Fin 2 → ℝ`.

**Main declarations**

- `Convex.IsPolyhedralSubdivision`, `Convex.subdivisionFaceCount`, `Convex.subdivisionFacePoly`, `Convex.subdivisionRefinement`, `Convex.subdivisionRestrict`, `Convex.faceCarrier`, `Convex.subdivisionDualGraph`, `Convex.IsPolyhedralSubdivision.connected_subdivisionDualGraph`, `Convex.IsPolyhedralSubdivision.faceCarrier_sharedFacet_eq_self`.
- `Convex.IsAffineOn`, `Convex.pwMax`, `Convex.pwMin`, `Convex.maxSubdivision`, `Convex.minSubdivision`, `Convex.exists_mem_maxSubdivision_restrict_superset`, `Convex.mem_maxSubdivision_restrict_top_iff`, `Convex.exists_mem_minSubdivision_restrict_superset`, `Convex.mem_minSubdivision_restrict_top_iff`, `Convex.AreTransverseSubdivisions`.

**Literature-linked results**

- *theorem, close match* — Proves relative-interior partitions, common-refinement structure, shared-facet connectivity, and piecewise-affine subdivision theorems. (77 declarations; Billera & Sturmfels 1992; Tawarmalani, Richard & Xiong 2012)

**Sources**: [Ziegler 1995](https://doi.org/10.1007/978-1-4613-8431-1), *Lectures on 0/1-Polytopes*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Billera & Sturmfels 1992](https://doi.org/10.2307/2946575), *Fiber Polytopes*; [Tawarmalani, Richard & Xiong 2012](https://doi.org/10.1007/s10107-012-0581-4), *Explicit convex and concave envelopes through polyhedral subdivisions*


### Face-Number Inequality for Transverse Polyhedral Subdivisions

`PaperLib.Analysis.PolyhedralBanach.TransverseSubdivision` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PolyhedralBanach/TransverseSubdivision.lean) · 9 public theorems · 4 definitions · 772 lines

This module establishes the enumerative face-number inequality for two polyhedral subdivisions $\mathcal{S}$ and $\mathcal{T}$ of a convex polytope $B$ that are transverse relative to every face of $B$ (`Convex.AreTransverseSubdivisions`): $$ f_k(\mathcal{S}) + f_k(\mathcal{T}) \le f_k(\mathcal{S} \vee \mathcal{T}) + f_k(B) \qquad (k \in \mathbb{N}), $$ or equivalently $F_{\mathcal{S}}(t) + F_{\mathcal{T}}(t) \le F_{\mathcal{S} \vee \mathcal{T}}(t) + F_B(t)$ coefficientwise, together with trivial-subdivision transversality and concrete positive and sharpness witnesses on `Fin 2 → ℝ`.

**Main declarations**

- `Convex.subdivisionFaceCount_nonemptyFacesFinset`: the cell-count identity `subdivisionFaceCount hQ.nonemptyFacesFinset k = faceCount Q k`.
- `Convex.subdivisionRefinement_self`: idempotence `subdivisionRefinement 𝒴 𝒴 = 𝒴` for any polyhedral subdivision.
- `Convex.subdivisionRestrict_refinement`: commutativity of face restriction and common refinement, `subdivisionRestrict (subdivisionRefinement 𝒮 𝒯) E = subdivisionRefinement (subdivisionRestrict 𝒮 E) (subdivisionRestrict 𝒯 E)`.
- `Convex.areTransverseSubdivisions_nonemptyFacesFinset_left`, `Convex.areTransverseSubdivisions_nonemptyFacesFinset_right`: the trivial face subdivision `hQ.nonemptyFacesFinset` is transverse to every polyhedral subdivision.
- `Convex.subdivisionFaceCount_add_le_of_areTransverseSubdivisions`, `Convex.coeff_subdivisionFacePoly_add_le_of_areTransverseSubdivisions`: the face-number inequality for relatively transverse subdivisions.
- `Convex.exists_areTransverseSubdivisions_fin_two`, `Convex.exists_subdivisionFaceCount_gt_fin_two`: positive and sharpness witnesses on `Fin 2 → ℝ`.

**Literature-linked results**

- *theorem, close match* — Proves the additive enumerative face-number inequality for mutually transverse polyhedral subdivisions of a polytope. (9 declarations; Billera & Sturmfels 1992; Billera & Sturmfels 1994)

**Sources**: [Ziegler 1995](https://doi.org/10.1007/978-1-4613-8431-1), *Lectures on 0/1-Polytopes*; [Grünbaum 2003](https://doi.org/10.1007/978-1-4613-0019-9), *Convex Polytopes*; [Billera & Sturmfels 1992](https://doi.org/10.2307/2946575), *Fiber Polytopes*; [Billera & Sturmfels 1994](https://doi.org/10.1112/s0025579300007440), *Iterated fiber polytopes*


### Unit-Ball Geometry and Duality of Polyhedral Banach Spaces

`PaperLib.Analysis.PolyhedralBanach.UnitBall` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PolyhedralBanach/UnitBall.lean) · 34 public theorems · 4 definitions · 980 lines

Unit-ball geometry and duality of finite-dimensional polyhedral real Banach spaces (`NormedSpace.IsPolyhedral`), built on `PaperLib.Analysis.NormedSpace.Polyhedral` and `PaperLib.Analysis.PolyhedralBanach.Polytope`.

**Main declarations**

- `StrongDual`: `normExposedFace` (`_def`, `mem_normExposedFace_iff`, `_subset_closedBall`, `_subset_sphere`, `_neg`, `_isFace`, `_nonempty`).
- `NormedSpace`: `IsPolyhedral.{convexHull_extremePoints_closedBall,isPolytope_closedBall}`, `IsPolyhedral.{isCompactPolyhedron_closedBall,dual}`, `isPolyhedral_tfae`, `exists_linearIndependent_extremePoints_of_isFacet`, `isFacet_closedBall_of_linearIndependent`, `normExposedFace_isFacet_iff_mem_extremePoints_dual`, `existsUnique_dual_of_isFacet`, `IsPolyhedral.normExposedFaceEquivFacet`, `even_natCard_extremePoints_closedBall`, `even_natCard_facets_closedBall`, `natCard_facets_eq_natCard_extremePoints_dual`, `exists_linearIndependent_dual_extremePoints_of_mem_extremePoints`, `exists_facets_inter_eq_singleton_of_mem_extremePoints`, `ncard_normExposedFace_inter_extremePoints_le_two`, `mem_extremePoints_dual_of_ncard_normExposedFace_eq_two`, `ncard_normExposedFace_inter_extremePoints_eq_two_of_mem_extremePoints_dual`, `mem_extremePoints_dual_iff_ncard_normExposedFace_eq_two`, `isFacet_iff_isEdge_of_finrank_eq_two`, `exists_two_dual_extremePoints_of_mem_extremePoints_of_finrank_eq_two`, `natCard_extremePoints_eq_natCard_facets_of_finrank_eq_two`, and `Fin 2 → ℝ` witnesses.

**Literature-linked results**

- *theorem, close match* — Proves Krein-Milman finite-vertex polytopality of polyhedral unit balls and dual facet-to-exposed-face bijections. (34 declarations; Fonf 1981; Fonf 1990)

**Sources**: [Diestel 1975](https://doi.org/10.1007/bfb0082079), *Geometry of Banach Spaces-Selected Topics*; [Brøndsted 1983](https://doi.org/10.1007/978-1-4612-1148-8), *An Introduction to Convex Polytopes*; [Fonf 1981](https://doi.org/10.1007/bf01137813), *Polyhedral Banach spaces*; [Deville, Fonf & Hájek 1998](https://doi.org/10.1007/bf02780326), *Analytic and polyhedral approximation of convex bodies in separable polyhedral Banach spaces*; [Fonf 1990](https://doi.org/10.1007/bf01056615), *Three characterizations of polyhedral Banach spaces*


### 0/1-Polytopes, the Mihail–Vazirani Conjecture, and Hypercube Expansion

`PaperLib.Analysis.PolyhedralBanach.ZeroOnePolytope` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PolyhedralBanach/ZeroOnePolytope.lean) · 38 public theorems · 9 definitions · 776 lines

Flags: states conjecture(s)

This module defines `0/1`-polytopes in `EuclideanSpace ℝ (Fin n)`, characterizes their extreme points and faces, formulates the Mihail–Vazirani edge-expansion conjecture for `0/1`-polytopes as `Convex.MihailVaziraniConjecture`, and establishes that the full `n`-dimensional unit hypercube `[0, 1]^n` (for `1 ≤ n`), the `0/1`-segment, and the standard `0/1`-triangle satisfy the conjecture unconditionally, while zero- and one-vertex `0/1`-polytopes demonstrate sharpness of the two-vertex hypothesis.

**Main declarations**

- `Convex.zeroOneVertex`: canonical embedding `(Fin n → Bool) → EuclideanSpace ℝ (Fin n)`.
- `Convex.zeroOneCube`: the unit hypercube `[0, 1]^n` in `EuclideanSpace ℝ (Fin n)`.
- `Convex.IsZeroOnePolytope`: predicate asserting `P` is the convex hull of a finite subset of `{0, 1}^n`, with `_def`, `@[simp]` `_iff`, extreme-point characterization, and face closure.
- `Convex.MihailVaziraniConjecture`: every `0/1`-polytope with at least two extreme points has `1 ≤ (polytopeGraph P).edgeIsoperimetric`.
- `Convex.polytopeGraphZeroOneCubeIso`, `Convex.edgeIsoperimetric_polytopeGraph_zeroOneCube`: graph isomorphism `SimpleGraph.hypercubeGraph n ≃g Convex.polytopeGraph (Convex.zeroOneCube n)` and exact edge-isoperimetric value `1` for `1 ≤ n`.
- `Convex.edgeIsoperimetric_polytopeGraph_zeroOneSegment`, `Convex.zeroOneTriangle`, `Convex.edgeIsoperimetric_polytopeGraph_zeroOneTriangle`, `Convex.edgeIsoperimetric_polytopeGraph_zeroOneCube_zero`, `Convex.edgeIsoperimetric_polytopeGraph_singleton_zero`, `Convex.not_isZeroOnePolytope_scaledSegment`: positive witnesses (`0/1`-segment and `0/1`-triangle) and negative/sharpness witnesses.

**Literature-linked results**

- *conjecture, close match* — Formulates the open Mihail-Vazirani edge-expansion conjecture asserting unit edge-isoperimetric lower bound on 1-skeletons of 0/1-polytopes. (1 declaration; Jerrum & Sinclair 1989; Jerrum 2006)
- *theorem, close match* — Proves extreme-point characterizations, face closure, cut lower bounds, and unconditional Mihail-Vazirani witnesses for hypercubes, segments, and triangles. (38 declarations; Jerrum & Sinclair 1989; Fleiner, Kaibel & Rote 2000)

**Sources**: [Ziegler 1995](https://doi.org/10.1007/978-1-4613-8431-1), *Lectures on 0/1-Polytopes*; [Grünbaum 2003](https://doi.org/10.1007/978-1-4613-0019-9), *Convex Polytopes*; [Fleiner, Kaibel & Rote 2000](https://doi.org/10.1006/eujc.1999.0326), *Upper Bounds on the Maximal Number of Facets of 0/1-Polytopes*; [Kortenkamp, Richter-Gebert, Sarangarajan & Ziegler 1997](https://doi.org/10.1007/pl00009303), *Extremal Properties of 0/1-Polytopes*; [Jerrum & Sinclair 1989](https://doi.org/10.1137/0218077), *Approximating the Permanent*; [Jerrum 2006](https://doi.org/10.1007/s00493-006-0039-5), *Two Remarks Concerning Balanced Matroids*


