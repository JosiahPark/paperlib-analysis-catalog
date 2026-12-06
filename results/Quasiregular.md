# Quasiregular

Area `PaperLib.Analysis.Quasiregular` of DeepMind's PaperLib: 8 modules, 298 public theorems, 53 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 48 | Analytic Quasiregular Mappings and Locally Bi-Lipschitz Quasiconformality |
| `Dynamics` | 60 | Quasiregular Iteration: Conformal Capacity Zero, Julia and Quasi-Fatou Sets |
| `SphericalMorrey` | 15 | Hemispherical Cap Charts and the Smooth Spherical Morrey Oscillation Inequality |
| `VectorSobolev` | 57 | Vector-Valued Sobolev Calculus, Classical Adjugate Operators, and Piola Divergence Identities |
| `VitaliPacking` | 26 | Vitali Exact Open-Ball Packings and Iterated Annular Exhaustions |
| `Zorich` | 58 | Spatial Zorich Maps: Reflection Group, Beam Folding, and Strong Automorphy |
| `ZorichPower` | 26 | Spatial Zorich Power Maps and the Standard Zorich Base Map |
| `ZorichRegularity` | 8 | Regularity, Openness, Local Lifting, and Quasiregularity of Zorich Maps |

### Analytic Quasiregular Mappings and Locally Bi-Lipschitz Quasiconformality

`PaperLib.Analysis.Quasiregular.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Quasiregular/Basic.lean) · 48 public theorems · 7 definitions · 1,114 lines

This module introduces Rickman's analytic definition of $(K_O, K_I)$-quasiregular mappings on open subsets of $\mathbb{R}^n$ (S. Rickman, *Quasiregular Mappings*, Springer 1993, Chapter I §2; J. Väisälä, *Lectures on $n$-Dimensional Quasiconformal Mappings*) via `TauCeti.HasWeakFDerivOn`, local $L^n$-integrability of the weak derivative on compact subsets, and the almost-everywhere Jacobian-distortion inequalities for the operator norm and unit-sphere co-norm. We establish the dilatation-functional API (`outerDilatationOn`, `innerDilatationOn`, `maxDilatationOn`), bridge Väisälä's linear dilatation invariants on `ContinuousLinearEquiv` to the signed Jacobian inequalities, prove locally Lipschitz and off-null regularity criteria, establish positive dilation, orientation-preserving linear isometry, and arbitrary open-cover gluing closure laws, prove that locally bi-Lipschitz homeomorphisms with bounded pointwise linear dilatations off a measurable null set are geometrically quasiconformal in the sense of `MeasureTheory.IsQuasiconformalMapOn`, and exhibit positive and negative $\mathbb{R}^3$ witnesses (uniaxial stretch vs. coordinate reflection).

**Main declarations**

- `ContinuousLinearEquiv.opNorm_pow_le_outerDilatation_mul_det`, `ContinuousLinearEquiv.det_le_innerDilatation_mul_minNorm_pow`: linear dilatation bridge to the signed Jacobian inequalities for orientation-preserving linear equivalences on $\mathbb{R}^n$.
- `MeasureTheory.IsQuasiregularOn`, `MeasureTheory.IsKQuasiregularOn`, `MeasureTheory.IsQuasiregular`, `MeasureTheory.outerDilatationOn`, `MeasureTheory.innerDilatationOn`, `MeasureTheory.maxDilatationOn`: analytic quasiregular mappings and dilatation functionals with monotonicity, congruence, and open-restriction API.
- `MeasureTheory.isQuasiregularOn_of_locallyLipschitzOn`, `MeasureTheory.isQuasiregularOn_of_locallyLipschitzOn_off_null`, `MeasureTheory.isQuasiregularOn_of_locallyLipschitzOn_off_null_equiv`: Rademacher and off-null quasiregularity criteria for locally Lipschitz maps.
- `MeasureTheory.isQuasiregularOn_id`, `MeasureTheory.isQuasiregularOn_const_smul`, `MeasureTheory.IsQuasiregularOn.comp_smul_left`, `MeasureTheory.IsQuasiregularOn.comp_smul_right`, `MeasureTheory.IsQuasiregularOn.comp_smul_conj`, `MeasureTheory.IsQuasiregularOn.comp_linearIsometryEquiv_left`, `MeasureTheory.IsQuasiregularOn.comp_linearIsometryEquiv_right`, `MeasureTheory.isQuasiregularOn_of_isOpen_iUnion`: elementary maps, dilation and orientation-preserving isometry invariance, and open-cover gluing.
- `MeasureTheory.measure_image_eq_zero_of_locallyLipschitzOn`, `MeasureTheory.conformalModulusExt_le_mul_of_locallyLipschitz_off_null`, `MeasureTheory.isQuasiconformalMapOn_of_locallyLipschitz_off_null`: Lusin $(N)$ property for locally Lipschitz maps and geometric quasiconformality of locally bi-Lipschitz homeomorphisms differentiable off a measurable null set.
- `MeasureTheory.isQuasiregularOn_spatialStretchEquiv`, `MeasureTheory.isQuasiregular_spatialStretchEquiv`, `MeasureTheory.spatialReflection`, `MeasureTheory.not_isQuasiregular_spatialReflection`, `MeasureTheory.not_isQuasiregularOn_spatialReflection`: positive and negative witnesses on $\mathbb{R}^3$.

**Literature-linked results**

- *theorem, close match* — Algebraic inequalities relating operator norm, determinant, and minimal norm, local bi-Lipschitz criteria, and domain restriction stability. (48 declarations; Reshetnyak 1989; Bojarski & Iwaniec 1983; Väisälä 1971)

**Sources**: [Rickman 1993](https://doi.org/10.1007/978-3-642-78201-5), *Quasiregular Mappings*; [Iwaniec & Martin 2001](https://doi.org/10.1093/oso/9780198509295.001.0001), *Geometric Function Theory and Non-linear Analysis*; [Reshetnyak 1989](https://doi.org/10.1090/mmono/073), *Space Mappings with Bounded Distortion*; [Bojarski & Iwaniec 1983](https://doi.org/10.5186/aasfm.1983.0806), *Analytical foundations of the theory of quasiconformal mappings in R^n*; [Väisälä 1971](https://doi.org/10.1007/bfb0061216), *Lectures on n-Dimensional Quasiconformal Mappings*


### Quasiregular Iteration: Conformal Capacity Zero, Julia and Quasi-Fatou Sets

`PaperLib.Analysis.Quasiregular.Dynamics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Quasiregular/Dynamics.lean) · 60 public theorems · 9 definitions · 940 lines

This module develops the foundational conformal-capacity and topological dynamics framework for iterated mappings $f : \mathbb{R}^n \to \mathbb{R}^n$ ($n \ge 2$) following Bergweiler–Nicks (*Foundations for an iteration theory of entire quasiregular maps*, Israel J. Math. 201 (2014)) and Nicks–Sixsmith (*Hollow quasi-Fatou components of quasiregular maps*, Math. Proc. Camb. Philos. Soc. 162 (2017)).

**Main declarations**

- `MeasureTheory.IsConformalCapacityZero`: conformal capacity zero in $\mathbb{R}^n$ via vanishing of condenser curve-family moduli `MeasureTheory.conformalModulusExt`.
- `MeasureTheory.isConformalCapacityZero_empty`, `MeasureTheory.isConformalCapacityZero_singleton`, `MeasureTheory.isConformalCapacityZero_iUnion`, `MeasureTheory.isConformalCapacityZero_of_countable`, `MeasureTheory.isConformalCapacityZero_iff_forall_isCompact`, `MeasureTheory.not_isConformalCapacityZero_of_ball_subset`, `MeasureTheory.not_isConformalCapacityZero_of_nonempty_interior`: capacity-zero calculus, compact characterization, and positive-capacity ball/interior obstructions.
- `Dynamics.blowupJuliaSet`, `Dynamics.quasiFatouSet`, `Dynamics.quasiFatouComponent`, `Dynamics.IsQuasiFatouComponent`: the blowing-up Julia set $J(f)$, the quasi-Fatou set $QF(f)$, and quasi-Fatou components.
- `Dynamics.isClosed_blowupJuliaSet`, `Dynamics.isOpen_quasiFatouSet`, `Continuous.preimage_quasiFatouSet_subset`, `IsOpenMap.image_quasiFatouSet_subset`, `Dynamics.complete_invariance_quasiFatouSet`: openness, Julia blow-up and quasi-Fatou trapping criteria, and complete invariance.
- `Dynamics.IsHollow`, `Dynamics.IsFull`, `Dynamics.IsBoundaryComponent`, `Dynamics.IsWanderingComponent`, `Dynamics.isHollow_iff_filledHull_sdiff_nonempty`, `Dynamics.isHollow_of_subset_sphere_of_notMem_ball`, `Dynamics.isBoundaryComponent_of_subset_frontier_of_connectedComponentIn`: hollowness, filled-hull equivalence, spherical separation, boundary components, and wandering domains.

**Literature-linked results**

- *theorem, close match* — Topologically open invariance of quasi-Fatou components, backward-invariance of blow-up Julia sets, and structural properties of hollow/full components. (60 declarations; Bergweiler & Nicks 2014; Mayer 1997; Sullivan 1985)

**Sources**: [Rickman 1993](https://doi.org/10.1007/978-3-642-78201-5), *Quasiregular Mappings*; [Iwaniec & Martin 2001](https://doi.org/10.1093/oso/9780198509295.001.0001), *Geometric Function Theory and Non-linear Analysis*; [Bergweiler & Nicks 2014](https://doi.org/10.1007/s11856-014-1081-4), *Foundations for an iteration theory of entire quasiregular maps*; [Mayer 1997](https://doi.org/10.1090/s1088-4173-97-00013-1), *Uniformly quasiregular mappings of Lattès type*; [Sullivan 1985](https://doi.org/10.2307/1971308), *Quasiconformal Homeomorphisms and Dynamics I. Solution of the Fatou-Julia Problem on Wandering Domains*


### Hemispherical Cap Charts and the Smooth Spherical Morrey Oscillation Inequality

`PaperLib.Analysis.Quasiregular.SphericalMorrey` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Quasiregular/SphericalMorrey.lean) · 15 public theorems · 2 definitions · 882 lines

Let `E` be a finite-dimensional real inner product space of dimension `n = Module.finrank ℝ E` equipped with normalized `(n - 1)`-dimensional Euclidean Hausdorff measure `μHE[n - 1]`. This module develops hemispherical graph charts on spheres `Metric.sphere x₀ r` and proves the smooth spherical Morrey oscillation inequality in the supercritical regime `p > n - 1` (`n ≥ 2`).

**Main declarations**

- `Metric.hemisphericalGraphMap`, `Metric.hemisphericalGraphMap_def`: hemispherical graph chart from `(Submodule.span ℝ {e})ᗮ` to `Metric.sphere x₀ r`.
- `Metric.sphericalCap`, `Metric.sphericalCap_def`, `Metric.mem_sphericalCap_iff`: open spherical cap `{x ∈ Metric.sphere x₀ r | r / 2 < ⟪x - x₀, e⟫_ℝ}`.
- `Metric.hemisphericalGraphMap_mem_sphere`, `Metric.mapsTo_hemisphericalGraphMap_sphericalCap`, `Metric.surjOn_hemisphericalGraphMap_sphericalCap`, `Metric.dist_le_dist_hemisphericalGraphMap`, `Metric.contDiffOn_hemisphericalGraphMap`, `Metric.opNorm_fderiv_hemisphericalGraphMap_le`: geometric, metric, and `C¹` derivative estimates for the collar hemispherical cap chart.
- `Metric.exists_spherical_morrey_oscillation_const`, `Metric.spherical_morrey_oscillation_of_contDiff`: smooth spherical Morrey oscillation inequality on `Metric.sphere x₀ r` for `2 ≤ Module.finrank ℝ E` and `n - 1 < p`.
- `Metric.spherical_morrey_witness_fin2`: concrete `ℝ²` positive witness verifying the collar cap chart and spherical Morrey oscillation bound on `EuclideanSpace ℝ (Fin 2)`.

**Literature-linked results**

- *theorem, close match* — Coordinate distortion bounds for hemispherical caps and the smooth n-dimensional spherical Morrey oscillation inequality. (15 declarations; Reshetnyak 1989; Maz'ya 2011; Bojarski & Iwaniec 1983)

**Sources**: [Rickman 1993](https://doi.org/10.1007/978-3-642-78201-5), *Quasiregular Mappings*; [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Reshetnyak 1989](https://doi.org/10.1090/mmono/073), *Space Mappings with Bounded Distortion*; [Maz'ya 2011](https://doi.org/10.1007/978-3-642-15564-2), *Sobolev Spaces*; [Bojarski & Iwaniec 1983](https://doi.org/10.5186/aasfm.1983.0806), *Analytical foundations of the theory of quasiconformal mappings in R^n*


### Vector-Valued Sobolev Calculus, Classical Adjugate Operators, and Piola Divergence Identities

`PaperLib.Analysis.Quasiregular.VectorSobolev` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Quasiregular/VectorSobolev.lean) · 57 public theorems · 3 definitions · 1,375 lines

Flags: 1 formalization caveat

This module develops vector-valued first-order Sobolev calculus for `W^{1,p}(Ω; F)` and `TauCeti.MemW1pLoc` (`W^{1,p}_loc(Ω; F)`) on open subsets `Ω` of finite-dimensional real inner product spaces, the basis-independent classical adjugate operator `ContinuousLinearMap.adjugate`, and the Piola divergence-free identity together with its smooth and ball Gauss–Green cofactor pullback consequences.

**Main declarations**

- `Sobolev.MemW1p`, `Sobolev.weakFDeriv`: vector-valued global first-order Sobolev predicate and canonical weak Fréchet derivative selector, together with `TauCeti.MemW1pLoc` calculus (`Sobolev.memW1pLoc_memLp_on_compact`, `Sobolev.memW1pLoc_hasWeakFDerivOn_weakFDeriv`, `Sobolev.memW1pLoc_memLp_weakFDeriv_on_compact`, `Sobolev.memW1pLoc_memW1p_of_closure_subset`, `Sobolev.memW1pLoc_mono_open`, `Sobolev.memW1pLoc_congr_ae`, `Sobolev.memW1pLoc_add`, `Sobolev.memW1pLoc_neg`, `Sobolev.memW1pLoc_sub`, `Sobolev.memW1pLoc_smul`, `Sobolev.memW1pLoc_clm_comp`, `Sobolev.memW1pLoc_comp_affine`, `Sobolev.memW1pLoc_comp_linearIsometryEquiv`), local Lipschitz membership (`LocallyLipschitzOn.memW1pLoc`), strong `L^p` limit closure (`Sobolev.memW1p_of_tendsto_lintegral`, `Sobolev.memW1pLoc_of_tendsto_lintegral`), and open-cover gluing (`Sobolev.memW1pLoc_iff_locally`).
- `ContinuousLinearMap.adjugate`: the basis-independent classical adjugate operator on a finite-dimensional real inner product space, with basis invariance (`ContinuousLinearMap.adjugate_eq_toLin_matrix_adjugate`), algebraic identities (`adjugate_comp_self`, `comp_adjugate_self`, `adjugate_comp`, `adjugate_id`, `adjugate_smul`, `adjugate_of_finrank_eq_one`, `adjugate_linearIsometryEquiv`), smoothness (`continuous_adjugate`, `contDiff_adjugate`), sharp operator-norm and local Lipschitz bounds (`opNorm_adjugate_le`, `opNorm_adjugate_sub_le`), and local integrability for `W^{1,p}_loc` weak derivatives (`Sobolev.memW1pLoc_adjugate_weakFDeriv_memLpLoc`).
- `Sobolev.piola_divergence_zero`: Piola's divergence-free identity for `C²` maps.
- `Sobolev.trace_fderiv_adjugate_comp`: pointwise cofactor pullback divergence formula `div(adj(Df) (g ∘ f)) = ((div g) ∘ f) * det(Df)`.
- `Sobolev.setIntegral_sphere_adjugate_eq_ball_det`: ball boundary Gauss–Green cofactor pullback formula for `C¹` maps on an open neighborhood of `closedBall c R`.

**Literature-linked results**

- *theorem, close match* — Product and chain rules for vector-valued Sobolev functions together with divergence-free Piola cofactor identities. (57 declarations; Ball 1981; Maz'ya 2011; Bojarski & Iwaniec 1983)

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Iwaniec & Martin 2001](https://doi.org/10.1093/oso/9780198509295.001.0001), *Geometric Function Theory and Non-linear Analysis*; [Ball 1981](https://doi.org/10.1017/s030821050002014x), *Global invertibility of Sobolev functions and the interpenetration of matter*; [Maz'ya 2011](https://doi.org/10.1007/978-3-642-15564-2), *Sobolev Spaces*; [Bojarski & Iwaniec 1983](https://doi.org/10.5186/aasfm.1983.0806), *Analytical foundations of the theory of quasiconformal mappings in R^n*


### Vitali Exact Open-Ball Packings and Iterated Annular Exhaustions

`PaperLib.Analysis.Quasiregular.VitaliPacking` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Quasiregular/VitaliPacking.lean) · 26 public theorems · 1 definitions · 859 lines

This module develops countable exact open-ball packings on finite-dimensional real normed spaces equipped with an additive Haar volume measure, together with uniform-radius Euclidean grid ball packings and iterated residual-measure-decay towers.

**Main declarations**

- `MeasureTheory.IsExactBallPacking`, `MeasureTheory.isExactBallPacking_def`, `MeasureTheory.isExactBallPacking_iff`: countable exact open-ball packings of $U \subseteq E$.
- `MeasureTheory.IsExactBallPacking.volume_iUnion_eq`, `MeasureTheory.IsExactBallPacking.tsum_volume_ball_eq`, `MeasureTheory.isOpen_iUnion_scaled_ball`, `MeasureTheory.IsExactBallPacking.volume_iUnion_scaled_ball_eq`, `MeasureTheory.IsExactBallPacking.volume_sdiff_scaled_ball_union_annuli_eq_zero`: volume identities, homogeneous scaling of concentric core balls, and full-measure annular decompositions.
- `MeasureTheory.exists_isExactBallPacking_of_isOpen`, `MeasureTheory.exists_isExactBallPacking_extending`: Vitali exact open-ball exhaustion of nonempty open sets with prescribed radius cap $\delta_0 > 0$, and extension of any finite pairwise-disjoint family of closed balls inside $U$.
- `MeasureTheory.exists_fin_disjoint_closedBall_subset_ball`, `MeasureTheory.exists_fin_disjoint_closedBall_subset_ball_of_le`: uniform-radius Euclidean grid packing of $m^n$ well-separated closed balls inside $B(x_0, R)$ with explicit cardinality lower bound $\lfloor R / (3 \sqrt{n} \rho) \rfloor^n \ge (R / (6 \sqrt{n} \rho))^n$.
- `MeasureTheory.isOpen_iteratedPacking`, `MeasureTheory.antitone_iteratedPacking`, `MeasureTheory.volume_iteratedPacking_eq`, `MeasureTheory.pairwise_disjoint_iteratedPacking_annuli`, `MeasureTheory.volume_diff_iUnion_iteratedPacking_annuli_eq_zero`: iterated exact ball-packing towers, geometric volume decay $\mathrm{vol}(U_k) = a^{k n}\,\mathrm{vol}(\Omega)$, pairwise disjointness of all concentric annuli across levels and indices, and full-measure exhaustion of $\Omega$ by the annuli.
- `MeasureTheory.exists_isExactBallPacking_euclidean_ball_two`, `MeasureTheory.not_isExactBallPacking_constant_half_ball_two`, `MeasureTheory.volume_ball_one_sdiff_ball_half_pos_two`: concrete positive and negative witnesses on the unit disk in $\mathbb{R}^2$.

**Literature-linked results**

- *theorem, close match* — Existence of countable Vitali exact open-ball packings on arbitrary open domains and iterated annular exhaustion constructions. (26 declarations; Heinonen 2001; Maz'ya 2011)

**Sources**: [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Heinonen 2001](https://doi.org/10.1007/978-1-4613-0131-8), *Lectures on Analysis on Metric Spaces*; [Maz'ya 2011](https://doi.org/10.1007/978-3-642-15564-2), *Sobolev Spaces*


### Spatial Zorich Maps: Reflection Group, Beam Folding, and Strong Automorphy

`PaperLib.Analysis.Quasiregular.Zorich` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Quasiregular/Zorich.lean) · 58 public theorems · 18 definitions · 1,183 lines

Flags: 1 formalization caveat

This module constructs spatial Zorich maps $\mathcal{Z}_h : \mathbb{R}^3 \to \mathbb{R}^3 \setminus \{0\}$ from an orientation-preserving bi-Lipschitz hemisphere map $h : [-1, 1]^2 \to S^2_+$ with $h(0, 0) = (0, 0, 1)$ (`ZorichBaseMap`), following S. Rickman (*Quasiregular Mappings*, Springer 1993, I.3.3) and T. Iwaniec and G. Martin (*Geometric Function Theory and Non-linear Analysis*, Oxford Univ. Press 2001, §6.5.4).

**Main declarations**

- `MeasureTheory.zorichReflect`, `MeasureTheory.zorichGroup`: horizontal affine reflections and the even-reflection Zorich automorphism group on $\mathbb{R}^3$.
- `MeasureTheory.zorichSquare`, `MeasureTheory.upperHemisphere`, `MeasureTheory.equatorCircle`, `MeasureTheory.det3`, `MeasureTheory.reflectZ`, `MeasureTheory.ZorichBaseMap`: geometric carriers and orientation-preserving bi-Lipschitz hemisphere base maps.
- `MeasureTheory.zorichBeamIdx`, `MeasureTheory.zorichFold1D`, `MeasureTheory.zorichParity`, `MeasureTheory.zorichFold2D`, `MeasureTheory.zorichUnit`, `MeasureTheory.zorichMap`, `MeasureTheory.zorichDilatation`, `MeasureTheory.zorichPowerDilatation`, `MeasureTheory.zorichBranchSet`: 1D/2D beam folding, the spatial Zorich map $\mathcal{Z}_h$, dilatation constants, and branch set.
- `MeasureTheory.zorichMap_eq_on_beam`, `MeasureTheory.norm_zorichMap`, `MeasureTheory.zorichMap_ne_zero`, `MeasureTheory.zorichMap_zaxis`, `MeasureTheory.zorichMap_add_z`, `MeasureTheory.zorichMap_reflect_odd`, `MeasureTheory.zorichMap_comp_zorichGroup`, `MeasureTheory.zorichMap_eq_iff_exists_zorichGroup`, `MeasureTheory.zorichMap_periodic_x`, `MeasureTheory.zorichMap_periodic_y`, `MeasureTheory.surjOn_zorichMap`: strong automorphy, symmetries, and surjectivity onto $\mathbb{R}^3 \setminus \{0\}$.

**Literature-linked results**

- *theorem, close match* — Group automorphy, involution equivariance, boundary matching across beam faces, and explicit dilatation bounds for Zorich maps. (58 declarations; Mayer 1997; Reshetnyak 1989; Bojarski & Iwaniec 1983)

**Sources**: [Rickman 1993](https://doi.org/10.1007/978-3-642-78201-5), *Quasiregular Mappings*; [Iwaniec & Martin 2001](https://doi.org/10.1093/oso/9780198509295.001.0001), *Geometric Function Theory and Non-linear Analysis*; [Mayer 1997](https://doi.org/10.1090/s1088-4173-97-00013-1), *Uniformly quasiregular mappings of Lattès type*; [Reshetnyak 1989](https://doi.org/10.1090/mmono/073), *Space Mappings with Bounded Distortion*; [Bojarski & Iwaniec 1983](https://doi.org/10.5186/aasfm.1983.0806), *Analytical foundations of the theory of quasiconformal mappings in R^n*


### Spatial Zorich Power Maps and the Standard Zorich Base Map

`PaperLib.Analysis.Quasiregular.ZorichPower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Quasiregular/ZorichPower.lean) · 26 public theorems · 10 definitions · 1,428 lines

Flags: 1 formalization caveat

This module develops two complementary components of the theory of spatial Zorich maps on $\mathbb{R}^3$:

1. **Uniformly quasiregular Zorich power maps** (`MeasureTheory.zorichPowerMap`): given any orientation-preserving bi-Lipschitz hemisphere base map `h : ZorichBaseMap` and any odd degree $d \in \mathbb{N}$, strong automorphy of `zorichMap h` under `zorichGroup` and conjugation invariance of `zorichGroup` under odd dilations yield a unique map $p_{h, d} : \mathbb{R}^3 \to \mathbb{R}^3$ satisfying $p_{h, d}(0) = 0$ and the Schröder equation $p_{h, d}(\mathcal{Z}_h(y)) = \mathcal{Z}_h(d \cdot y)$ for all $y \in \mathbb{R}^3$ (S. Mayer, *Uniformly quasiregular mappings of Lattès type*, Conform. Geom. Dyn. 1 (1997), 104–111; T. Iwaniec and G. Martin, *Geometric Function Theory and Non-linear Analysis*, Oxford Univ. Press 2001, §21.4.1; A. Fletcher and D. Macclure, *Strongly automorphic mappings and Julia sets of uniformly quasiregular mappings*, J. Anal. Math. 141 (2020)). We prove uniqueness, functoriality, homogeneity, norm/axis/sphere/ring identities, surjectivity, Lipschitz regularity on closed balls, openness, almost-everywhere invertible Fréchet differentiability with $d$-independent dilatation bound `zorichPowerDilatation h`, and analytic quasiregularity.
2. **The standard sinusoidal Zorich base map** (`MeasureTheory.stdZorichBaseMap`): following S. Rickman (*Quasiregular Mappings*, Springer 1993, I.3.3), we construct the explicit radial square-to-hemisphere bijection $h_{\mathrm{std}} : [-1, 1]^2 \to S^2_+$ given for $u \ne 0$ by $h_{\mathrm{std}}(u) = (\frac{u_1}{\|u\|} \sin\frac{\pi M}{2}, \frac{u_2}{\|u\|} \sin\frac{\pi M}{2}, \cos\frac{\pi M}{2})$ with $M = \max(|u_1|, |u_2|)$, verify all `ZorichBaseMap` axioms, and instantiate `stdZorichMap` and `stdPowerMap`.

**Main declarations**

- `MeasureTheory.zorichPowerMap`, `MeasureTheory.zorichPowerMap_def`, `MeasureTheory.zorichPowerMap_zero`: Zorich power maps $p_{h, d}$.
- `MeasureTheory.zorichPowerMap_comp_zorichMap`, `MeasureTheory.zorichPowerMap_unique`, `MeasureTheory.zorichPowerMap_one`, `MeasureTheory.zorichPowerMap_comp`: Schröder equation, uniqueness, identity at degree $1$, and multiplicativity for odd degrees.
- `MeasureTheory.norm_zorichPowerMap`, `MeasureTheory.zorichPowerMap_eq_zero_iff`, `MeasureTheory.zorichPowerMap_smul`, `MeasureTheory.zorichPowerMap_comp_smul_zorichMap`, `MeasureTheory.zorichPowerMap_zaxis`, `MeasureTheory.zorichPowerMap_image_sphere`, `MeasureTheory.zorichPowerMap_image_ring`, `MeasureTheory.surjOn_zorichPowerMap`: norm, homogeneity, vertical-axis, sphere, ring, and surjectivity identities.
- `MeasureTheory.lipschitzOnWith_zorichPowerMap_closedBall`, `MeasureTheory.locallyLipschitzOn_zorichPowerMap`, `MeasureTheory.continuous_zorichPowerMap`, `MeasureTheory.isOpenMap_zorichPowerMap`, `MeasureTheory.zorichPowerMap_ae_fderiv_equiv`, `MeasureTheory.isQuasiregularOn_zorichPowerMap`, `MeasureTheory.maxDilatationOn_zorichPowerMap_le`: Lipschitz regularity, openness, and uniform $d$-independent quasiregularity.
- `MeasureTheory.stdZorichBaseFun`, `MeasureTheory.stdZorichBaseFun_def`, `MeasureTheory.stdZorichBaseFun_zero`, `MeasureTheory.stdZorichBaseMap`, `MeasureTheory.stdZorichBaseMap_apply`, `MeasureTheory.stdZorichMap`, `MeasureTheory.stdZorichMap_def`, `MeasureTheory.stdPowerMap`, `MeasureTheory.stdPowerMap_def`: Rickman's explicit sinusoidal Zorich base map, standard Zorich map, and standard power maps.

**Literature-linked results**

- *theorem, close match* — Degree-independent uniform quasiregularity of spatial Zorich power maps on R^3 and composition laws along degree powers. (26 declarations; Mayer 1997; Reshetnyak 1989)

**Sources**: [Rickman 1993](https://doi.org/10.1007/978-3-642-78201-5), *Quasiregular Mappings*; [Iwaniec & Martin 2001](https://doi.org/10.1093/oso/9780198509295.001.0001), *Geometric Function Theory and Non-linear Analysis*; [Mayer 1997](https://doi.org/10.1090/s1088-4173-97-00013-1), *Uniformly quasiregular mappings of Lattès type*; [Reshetnyak 1989](https://doi.org/10.1090/mmono/073), *Space Mappings with Bounded Distortion*


### Regularity, Openness, Local Lifting, and Quasiregularity of Zorich Maps

`PaperLib.Analysis.Quasiregular.ZorichRegularity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Quasiregular/ZorichRegularity.lean) · 8 public theorems · 3 definitions · 1,203 lines

This module establishes the analytical and topological regularity properties of spatial Zorich maps $\mathcal{Z}_h : \mathbb{R}^3 \to \mathbb{R}^3 \setminus \{0\}$ constructed in `PaperLib.Analysis.Quasiregular.Zorich`: global local Lipschitz regularity, branch-set characterization of local injectivity, openness via Brouwer invariance of domain and explicit equator-folding lifts, local Lipschitz right inverses on spherical annulus wedges, almost-everywhere invertible Fréchet differentiability with uniform linear-dilatation bounds, and analytic $K_{\mathcal{Z}}(h)$-quasiregularity on $\mathbb{R}^3$.

**Main declarations**

- `MeasureTheory.locallyLipschitzOn_zorichMap`, `MeasureTheory.continuous_zorichMap`: local Lipschitz regularity and continuity of spatial Zorich maps.
- `MeasureTheory.not_injOn_nhds_of_mem_zorichBranchSet`, `MeasureTheory.exists_nhds_injOn_of_notMem_zorichBranchSet`, `MeasureTheory.isOpenMap_zorichMap`: branch-set characterization and openness.
- `MeasureTheory.exists_lift_dist_le`: Lipschitz right inverses on upper and lower closed annulus wedges.
- `MeasureTheory.zorichMap_ae_fderiv_equiv`, `MeasureTheory.isQuasiregularOn_zorichMap`: almost-everywhere invertible Fréchet derivative with uniform dilatation bounds and analytic $K_{\mathcal{Z}}(h)$-quasiregularity on $\mathbb{R}^3$.

**Literature-linked results**

- *theorem, close match* — Local Lipschitz regularity, non-injectivity on the branch locus, open-mapping property, local lifting, and K-quasiregularity of Zorich maps. (8 declarations; Mayer 1997; Reshetnyak 1989; Bojarski & Iwaniec 1983)

**Sources**: [Rickman 1993](https://doi.org/10.1007/978-3-642-78201-5), *Quasiregular Mappings*; [Iwaniec & Martin 2001](https://doi.org/10.1093/oso/9780198509295.001.0001), *Geometric Function Theory and Non-linear Analysis*; [Mayer 1997](https://doi.org/10.1090/s1088-4173-97-00013-1), *Uniformly quasiregular mappings of Lattès type*; [Reshetnyak 1989](https://doi.org/10.1090/mmono/073), *Space Mappings with Bounded Distortion*; [Bojarski & Iwaniec 1983](https://doi.org/10.5186/aasfm.1983.0806), *Analytical foundations of the theory of quasiconformal mappings in R^n*


