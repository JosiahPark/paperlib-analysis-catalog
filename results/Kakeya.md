# Kakeya

Area `PaperLib.Analysis.Kakeya` of DeepMind's PaperLib: 11 modules, 316 public theorems, 74 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 46 | Three-Dimensional Kakeya Tube Geometry, Spherical Packing, and Paraboloid Coverings |
| `BasicExt` | 52 | Convex Packing Density, Typical Multiplicity, Affine Invariance, and Kakeya Conjectures |
| `Conjecture` | 20 | Canonical Three-Dimensional Kakeya Maximal Conjectures, Cube Localization, and Witnesses |
| `Defs` | 64 | Euclidean Tubes, Euclidean Boxes, and Complex Tubes |
| `DirSeparation` | 8 | Direction-Separated Convex Packing and Transverse Tube Intersections |
| `Heisenberg` | 2 | Bounded Convex Packing Density and Failure of the 3D Complex Convex-Wolff Bound |
| `HeisenbergGeometry` | 38 | Complex Kakeya Heisenberg Hypersurface Geometry, Tube Family, and Rado Determinant Bound |
| `Multiscale` | 41 | Critical Convex-Wolff Exponent, Multiscale Factorizations, and Slab Rescaling |
| `PlanarL2` | 22 | Planar $L^2$ Kakeya Bound, Bush Sharpness, and $\mathbb{R}^3$ Slab Multiplicity |
| `Subsampling` | 14 | Convex-Body Box Nets, Poisson–Chernoff Subsampling, and Bounded-Density Kakeya Reduction |
| `WangZahl` | 9 | Wang–Zahl 3D Convex-Wolff Kakeya Consequences and Sharpness Witnesses |

### Three-Dimensional Kakeya Tube Geometry, Spherical Packing, and Paraboloid Coverings

`PaperLib.Analysis.Kakeya.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Kakeya/Basic.lean) · 46 public theorems · 6 definitions · 1,138 lines

This module develops finite Euclidean tubes, projective chordal direction separation, spherical packing bounds, $L^1$ tube multiplicity bounds, dilate coverings, and paraboloid normal bi-Lipschitz and isometric sphere-covering estimates in $\mathbb{R}^3$.

**Main declarations**

- Finite Euclidean tubes and volume bounds (`Metric.finiteTube`, `MeasureTheory.volume_finiteTube_le`, `MeasureTheory.volume_finiteTube_ge`, `MeasureTheory.exists_finiteTube_dilate_cover`).
- Projective chordal distance and 3D spherical packing (`Metric.projDist`, `Metric.IsProjSeparated`, `MeasureTheory.exists_sphere_finite_packing_bound_three`, `MeasureTheory.finite_of_subset_sphere_isProjSeparated`).
- Tube multiplicity sums and $L^1$ bound (`MeasureTheory.tubeSumFinite`, `MeasureTheory.kakeyaSquareFun`, `MeasureTheory.lintegral_tubeSumFinite_le`).
- Paraboloid normal bi-Lipschitz estimate and isometric sphere covering (`MeasureTheory.paraboloidNormal_biLipschitz_ball_half`, `MeasureTheory.exists_finite_isometry_cover_sphere_paraboloidNormal`).

**Literature-linked results**

- *theorem, exact match* — Proves elementary finite-tube volume bounds, spherical packing estimates, L^1 multiplicity inequalities, and paraboloid covering lemmas. (46 declarations; Wolff 1995; Córdoba 1977)

**Sources**: [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Schneider 2013](https://doi.org/10.1017/cbo9781139003858), *Convex Bodies: The Brunn-Minkowski Theory*; [Wolff 1995](https://doi.org/10.4171/rmi/188), *An improved bound for Kakeya type maximal functions*; [Córdoba 1977](https://doi.org/10.2307/2374006), *The Kakeya Maximal Function and the Spherical Summation Multipliers*


### Convex Packing Density, Typical Multiplicity, Affine Invariance, and Kakeya Conjectures

`PaperLib.Analysis.Kakeya.BasicExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Kakeya/BasicExt.lean) · 52 public theorems · 9 definitions · 917 lines

Flags: 3 formalization caveats · states conjecture(s)

Measure-theoretic packing densities, multiplicity bounds, affine and linear-isometric invariance, the convex-Wolff Kakeya property, and the open Kakeya volume conjecture in `EuclideanSpace ℝ (Fin n)`:

1. **Convex packing density and typical multiplicity**: `MeasureTheory.unionTubeSet`, `MeasureTheory.convexPackDensity`, `MeasureTheory.typicalMultiplicity`, `MeasureTheory.maxConvexDensity`, and `MeasureTheory.IsConvexFrostman` on finite-dimensional real normed spaces with additive Haar measure, including subadditivity and disjoint-union bounds.
2. **Affine and linear-isometric invariance**: invariance of `convexPackDensity`, `maxConvexDensity`, and `typicalMultiplicity` under `E ≃ᵃ[ℝ] E` and `E ≃ₗᵢ[ℝ] F`.
3. **Convex-Wolff property vs. open Kakeya volume conjecture**: separates `MeasureTheory.HasConvexWolffKakeyaAt` (valid for `n ≤ 3`, false for `n ≥ 4`) from the open `MeasureTheory.KakeyaVolumeConjectureAt` / `MeasureTheory.KakeyaVolumeConjecture` (with projective `δ`-separation via `Metric.dirSine` and cardinality lower bound `c₀ * δ ^ (-((n : ℝ) - 1))`, proved for `n ≤ 3` and open for `n ≥ 4`), with base cases `n = 0, 1` and the 3-dimensional witness `MeasureTheory.stdBasisTube3`.

**Main declarations**

- **Densities and Frostman**: `MeasureTheory.unionTubeSet`, `MeasureTheory.convexPackDensity`, `MeasureTheory.typicalMultiplicity`, `MeasureTheory.maxConvexDensity`, `MeasureTheory.IsConvexFrostman`, `MeasureTheory.typicalMultiplicity_le_sum_biUnion`, `MeasureTheory.typicalMultiplicity_le_max_of_pairwiseDisjoint`, `MeasureTheory.IsConvexFrostman.maxConvexDensity_le`, `MeasureTheory.isConvexFrostman_univ_iff_maxConvexDensity_le`.
- **Invariance**: `MeasureTheory.convexPackDensity_image_affineEquiv`, `MeasureTheory.maxConvexDensity_image_affineEquiv`, `MeasureTheory.typicalMultiplicity_image_affineEquiv`, `MeasureTheory.convexPackDensity_image_linearIsometryEquiv`, `MeasureTheory.maxConvexDensity_image_linearIsometryEquiv`, `MeasureTheory.typicalMultiplicity_image_linearIsometryEquiv`.
- **Convex-Wolff and Kakeya conjecture**: `MeasureTheory.HasConvexWolffKakeyaAt`, `MeasureTheory.hasConvexWolffKakeyaAt_iff_isConvexFrostman`, `MeasureTheory.HasConvexWolffKakeyaAt.typicalMultiplicity_le_of_le`, `MeasureTheory.hasConvexWolffKakeyaAt_zero`, `MeasureTheory.hasConvexWolffKakeyaAt_one`, `MeasureTheory.KakeyaVolumeConjectureAt`, `MeasureTheory.KakeyaVolumeConjecture`, `MeasureTheory.kakeyaVolumeConjectureAt_zero`, `MeasureTheory.kakeyaVolumeConjectureAt_one`, `MeasureTheory.stdBasisTube3`, `MeasureTheory.volume_real_stdBasisTube3`, `MeasureTheory.one_le_maxConvexDensity_stdBasisTube3`, `MeasureTheory.one_le_typicalMultiplicity_stdBasisTube3`, `MeasureTheory.pairwise_dirSine_stdBasisTube3`.

**Literature-linked results**

- *conjecture, related* — Formalizes the global Kakeya volume conjecture across all Euclidean dimensions. (1 declaration; Wolff 1995; Bourgain 1991)
- *conjecture, related* — Formalizes the fixed-dimension Kakeya volume conjecture in R^n for projectively delta-separated unit tube families. (1 declaration; Wolff 1995; Bourgain 1991)
- *theorem, exact match* — Proves affine and linear-isometric density invariance, convex-Frostman equivalences, and 0D/1D volume base cases. (52 declarations; Wolff 1995; Bourgain 1991)

**Sources**: [Schneider 2013](https://doi.org/10.1017/cbo9781139003858), *Convex Bodies: The Brunn-Minkowski Theory*; [Wolff 1995](https://doi.org/10.4171/rmi/188), *An improved bound for Kakeya type maximal functions*; [Bourgain 1991](https://doi.org/10.1007/bf01896376), *Besicovitch type maximal operators and applications to Fourier analysis*


### Canonical Three-Dimensional Kakeya Maximal Conjectures, Cube Localization, and Witnesses

`PaperLib.Analysis.Kakeya.Conjecture` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Kakeya/Conjecture.lean) · 20 public theorems · 9 definitions · 1,391 lines

Flags: states conjecture(s)

This module defines the canonical open 3D Kakeya maximal operator conjectures as `Prop`-valued predicates:

- `MeasureTheory.HasDualKakeyaMaximal3D` ($\mathcal{K}^*(\otimes_1 L^\infty \to L^{3/2}; \varepsilon)$) and `MeasureTheory.DualKakeyaMaximalConjecture3D`;
- `MeasureTheory.IsNuDisjointPatches`, `MeasureTheory.HasDisjointTrilinearKakeya3D` ($\mathcal{K}^*_{\mathrm{disj}\,\nu}(\otimes_3 L^\infty \to L^{1/2}; \varepsilon)$), and `MeasureTheory.DisjointTrilinearKakeyaConjecture3D`.

**Main declarations**

- `MeasureTheory.HasDualKakeyaMaximal3D`, `MeasureTheory.DualKakeyaMaximalConjecture3D`.
- `MeasureTheory.IsNuDisjointPatches`, `MeasureTheory.HasDisjointTrilinearKakeya3D`, `MeasureTheory.DisjointTrilinearKakeyaConjecture3D`.
- `MeasureTheory.hasDisjointTrilinearKakeya3D_of_hasDualKakeyaMaximal3D`, `MeasureTheory.disjointTrilinearKakeyaConjecture3D_of_dualKakeyaMaximalConjecture3D`.
- `MeasureTheory.hasDualKakeyaMaximal3D_iff_cubeLocalized`, `MeasureTheory.hasDisjointTrilinearKakeya3D_iff_cubeLocalized`.
- `MeasureTheory.isNuDisjointPatches_standardBasis`, `MeasureTheory.hasDualKakeyaMaximal3D_singleTube`, `MeasureTheory.hasDualKakeyaMaximal3D_two_thirds`, `MeasureTheory.bush_sharpness_of_gt_three_halves`, `MeasureTheory.not_hasDualKakeyaMaximal3D_of_neg`.

**Literature-linked results**

- *conjecture, related* — Formalizes the disjoint trilinear dual Kakeya maximal operator conjecture in R^3 as an open Prop predicate. (1 declaration; Wolff 1995; Bennett, Carbery & Tao 2006)
- *conjecture, related* — Formalizes the dual L^(3/2) Kakeya maximal operator conjecture in R^3 as an open Prop predicate. (1 declaration; Wolff 1995; Bennett, Carbery & Tao 2006)
- *theorem, exact match* — Proves monotonicity in epsilon and linear-to-trilinear implications via generalized Holder inequalities. (20 declarations; Wolff 1995; Bennett, Carbery & Tao 2006)

**Sources**: [Mattila 2015](https://doi.org/10.1017/cbo9781316227619), *Fourier Analysis and Hausdorff Dimension*; [Wolff 1995](https://doi.org/10.4171/rmi/188), *An improved bound for Kakeya type maximal functions*; [Bennett, Carbery & Tao 2006](https://doi.org/10.1007/s11511-006-0006-4), *On the multilinear restriction and Kakeya conjectures*


### Euclidean Tubes, Euclidean Boxes, and Complex Tubes

`PaperLib.Analysis.Kakeya.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Kakeya/Defs.lean) · 64 public theorems · 13 definitions · 774 lines

Geometric primitives for Kakeya and convex-packing volume estimates in `EuclideanSpace ℝ (Fin n)` and `EuclideanSpace ℂ (Fin n)`:

1. **Euclidean tubes (`MeasureTheory.EuclideanTube`)**: closed cylindrical tubes of positive radius and length along a unit direction, convexity, compactness, bridge identities to infinite closed tubes `Metric.closedTube`, symmetry/translation/isometry equivariance, and exact Lebesgue volume formulas (including dimensions `1`, `2`, `3`).
2. **Euclidean boxes (`MeasureTheory.EuclideanBox`)**: closed rectangular parallelepipeds relative to an orthonormal frame, convexity, compactness, translation equivariance, axis-aligned constructors, and exact Lebesgue volume formulas.
3. **Complex tubes (`MeasureTheory.ComplexTube`)**: closed tubes around complex lines in `EuclideanSpace ℂ (Fin n)`, real convexity, compactness, volume-preserving identification `MeasureTheory.complexEuclideanEquivReal` with `EuclideanSpace ℝ (Fin (2 * n))`, and exact real `2 * n`-dimensional Lebesgue volume.

**Main declarations**

- **Euclidean tubes**: `MeasureTheory.EuclideanTube`, `MeasureTheory.EuclideanTube.toSet`, `MeasureTheory.EuclideanTube.toSet_eq_closedTube_inter`, `MeasureTheory.EuclideanTube.toSet_subset_closedTube`, `MeasureTheory.EuclideanTube.negDir`, `MeasureTheory.EuclideanTube.vadd`, `MeasureTheory.EuclideanTube.mapLinearIsometryEquiv`, `MeasureTheory.EuclideanTube.volume_toSet`, `MeasureTheory.EuclideanTube.volume_real_toSet`, `MeasureTheory.EuclideanTube.volume_real_toSet_one`, `MeasureTheory.EuclideanTube.volume_real_toSet_two`, `MeasureTheory.EuclideanTube.volume_real_toSet_three`.
- **Euclidean boxes**: `MeasureTheory.EuclideanBox`, `MeasureTheory.EuclideanBox.toSet`, `MeasureTheory.EuclideanBox.vadd`, `MeasureTheory.EuclideanBox.toSet_vadd`, `MeasureTheory.EuclideanBox.axisBox`, `MeasureTheory.EuclideanBox.volume_toSet`, `MeasureTheory.EuclideanBox.volume_real_toSet`.
- **Complex tubes**: `MeasureTheory.complexEuclideanEquivReal`, `MeasureTheory.ComplexTube`, `MeasureTheory.ComplexTube.toSet`, `MeasureTheory.ComplexTube.volume_toSet`, `MeasureTheory.ComplexTube.volume_real_toSet`.

**Literature-linked results**

- *theorem, exact match* — Proves convexity, compactness, exact volume formulas, and tube containment identities. (64 declarations; Besicovitch 1928; Davies 1971)

**Sources**: [Schneider 2013](https://doi.org/10.1017/cbo9781139003858), *Convex Bodies: The Brunn-Minkowski Theory*; [Besicovitch 1928](https://doi.org/10.1007/bf01171101), *On Kakeya's problem and a similar one*; [Davies 1971](https://doi.org/10.1017/s0305004100046867), *Some remarks on the Kakeya problem*


### Direction-Separated Convex Packing and Transverse Tube Intersections

`PaperLib.Analysis.Kakeya.DirSeparation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Kakeya/DirSeparation.lean) · 8 public theorems · 1 definitions · 619 lines

This module establishes two foundational geometric estimates for `MeasureTheory.EuclideanTube` in $\mathbb{R}^n$:

1. **Direction-separated convex packing density**: every finite family of unit-length $\delta$-tubes with projectively $\delta$-separated directions (`δ ≤ Metric.dirSine T₁.dir T₂.dir` for distinct tubes) has `MeasureTheory.maxConvexDensity` bounded by a dimension-dependent constant `MeasureTheory.dirSeparatedConvexConst n`. Consequently, `MeasureTheory.HasConvexWolffKakeyaAt n` implies `MeasureTheory.KakeyaVolumeConjectureAt n`.
2. **Transverse tube intersection volumes**: upper bound `MeasureTheory.volume_real_inter_tube_le` and concentric lower bound `MeasureTheory.le_volume_real_inter_tube_same_center` on the volume of the intersection of two $\delta$-tubes in terms of `Metric.dirSine`.

**Main declarations**

- `MeasureTheory.dirSeparatedConvexConst`, `MeasureTheory.dirSeparatedConvexConst_def`, `MeasureTheory.dirSeparatedConvexConst_pos`.
- `MeasureTheory.maxConvexDensity_le_of_pairwise_dirSine`, `MeasureTheory.typicalMultiplicity_le_of_pairwise_dirSine_of_convexWolff`, `MeasureTheory.kakeyaVolumeConjectureAt_of_hasConvexWolffKakeyaAt`.
- `MeasureTheory.volume_real_inter_tube_le`, `MeasureTheory.le_volume_real_inter_tube_same_center`.

**Literature-linked results**

- *theorem, exact match* — Proves direction-separated convex packing bounds and transverse tube-intersection volume estimates. (8 declarations; Davies 1971; Córdoba 1977)

**Sources**: [Mattila 2015](https://doi.org/10.1017/cbo9781316227619), *Fourier Analysis and Hausdorff Dimension*; [Davies 1971](https://doi.org/10.1017/s0305004100046867), *Some remarks on the Kakeya problem*; [Córdoba 1977](https://doi.org/10.2307/2374006), *The Kakeya Maximal Function and the Spherical Summation Multipliers*


### Bounded Convex Packing Density and Failure of the 3D Complex Convex-Wolff Bound

`PaperLib.Analysis.Kakeya.Heisenberg` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Kakeya/Heisenberg.lean) · 2 public theorems · 2 definitions · 1,119 lines

This module completes the three-dimensional complex Heisenberg counterexample built atop `PaperLib.Analysis.Kakeya.HeisenbergGeometry`. Using non-symmetric John ellipsoids, singular value decompositions, a Gram--Schmidt frame adapted to small singular values, and the uniform $O(4)$ determinant lower bound `MeasureTheory.exists_uniform_det_heisenbergCoeffMap`, it proves that the $\delta^{-4}$-family `MeasureTheory.heisenbergTubeFamily` has uniformly bounded convex packing density `maxConvexDensity ≤ C₀` and therefore refutes the three-dimensional complex convex-Wolff Kakeya bound for every exponent $\varepsilon < 1$.

**Main declarations**

- `MeasureTheory.heisenberg_maxConvexDensity_le`: uniform upper bound `maxConvexDensity (heisenbergTubeFamily δ hδ) ComplexTube.toSet ≤ C₀` for `0 < δ ≤ 1 / 16`.
- `MeasureTheory.not_complex_convexWolff_three`: refutation of the three-dimensional complex convex-Wolff Kakeya bound for every exponent `ε < 1` and constant `C > 0`.

**Literature-linked results**

- *theorem, close match* — Proves bounded convex packing density and failure of the 3D complex convex-Wolff bound on the Heisenberg example. (2 declarations; Guth & Zahl 2018; Fässler, Pinamonti & Wald 2023)

**Sources**: [Mattila 2015](https://doi.org/10.1017/cbo9781316227619), *Fourier Analysis and Hausdorff Dimension*; [Guth & Zahl 2018](https://doi.org/10.1112/plms.12138), *Polynomial Wolff axioms and Kakeya-type estimates in R4*; [Fässler, Pinamonti & Wald 2023](https://doi.org/10.2422/2036-2145.202301_015), *Kakeya maximal inequality in the Heisenberg group*


### Complex Kakeya Heisenberg Hypersurface Geometry, Tube Family, and Rado Determinant Bound

`PaperLib.Analysis.Kakeya.HeisenbergGeometry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Kakeya/HeisenbergGeometry.lean) · 38 public theorems · 12 definitions · 1,140 lines

This module develops the geometric and multilinear prerequisites for the three-dimensional complex Heisenberg counterexample to the convex-Wolff Kakeya bound:

1. the quadratic hypersurface $H \subset \mathbb{C}^3$ with its transitive $U(2, 1)$ symmetry and $S^1$-pencil of complex lines through every point;
2. the Heisenberg hypersurface $S \subset \mathbb{C}^3$ ruled by complex lines, the associated $\delta^{-4}$-family of unit-length complex $\delta$-tubes in $\mathbb{C}^3$, its $O(\delta)$ union volume, and its $\Omega(\delta^{-1})$ typical multiplicity;
3. the coefficient maps $A_0, A_1, A_2 : \mathbb{R}^4 \to \mathbb{R}^4$ and a uniform positive lower bound on $\max_k |\det [A_{k_i}^\top U e_i]|$ over $O(4)$ via Rado's linear transversal theorem.

**Main declarations**

- **Quadratic hypersurface $H$ and $U(2, 1)$ symmetry**: `MeasureTheory.heisenbergSphereH`, `MeasureTheory.heisenbergSphereH_def`, `MeasureTheory.mem_heisenbergSphereH_iff`, `MeasureTheory.heisenbergLineThroughOne`, `MeasureTheory.heisenbergLineThroughOne_mem_heisenbergSphereH`, `MeasureTheory.IsPreservingHermitianTwoOne`, `MeasureTheory.isPreservingHermitianTwoOne_def`, `MeasureTheory.isPreservingHermitianTwoOne_iff`, `MeasureTheory.IsPreservingHermitianTwoOne.id`, `MeasureTheory.IsPreservingHermitianTwoOne.comp`, `MeasureTheory.IsPreservingHermitianTwoOne.symm`, `MeasureTheory.IsPreservingHermitianTwoOne.heisenbergSphereH_mapsTo`, `MeasureTheory.exists_isPreservingHermitianTwoOne_apply_one_zero_zero`, `MeasureTheory.exists_complexLine_subset_heisenbergSphereH_through`.
- **Heisenberg hypersurface $S$ and $\delta^{-4}$-tube family**: `MeasureTheory.heisenbergHypersurfaceS`, `MeasureTheory.heisenbergHypersurfaceS_def`, `MeasureTheory.mem_heisenbergHypersurfaceS_iff`, `MeasureTheory.heisenbergComplexLine`, `MeasureTheory.heisenbergComplexLine_mem_heisenbergHypersurfaceS`, `MeasureTheory.heisenbergTube`, `MeasureTheory.heisenbergTubeFamily`, `MeasureTheory.volume_real_unionTubeSet_heisenbergTubeFamily_le`, `MeasureTheory.heisenberg_typicalMultiplicity_ge`.
- **Uniform $O(4)$ determinant bound**: `MeasureTheory.heisenbergCoeffMap`, `MeasureTheory.heisenbergMatrix`, `MeasureTheory.heisenbergRowMap`, `MeasureTheory.exists_uniform_det_heisenbergCoeffMap`.

**Literature-linked results**

- *theorem, close match* — Proves U(2,1) invariance, O(delta) union volume upper bounds, and uniform Rado determinant lower bounds. (38 declarations; Guth & Zahl 2018; Fässler, Pinamonti & Wald 2023)

**Sources**: [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Guth & Zahl 2018](https://doi.org/10.1112/plms.12138), *Polynomial Wolff axioms and Kakeya-type estimates in R4*; [Fässler, Pinamonti & Wald 2023](https://doi.org/10.2422/2036-2145.202301_015), *Kakeya maximal inequality in the Heisenberg group*


### Critical Convex-Wolff Exponent, Multiscale Factorizations, and Slab Rescaling

`PaperLib.Analysis.Kakeya.Multiscale` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Kakeya/Multiscale.lean) · 41 public theorems · 7 definitions · 1,191 lines

Flags: 1 formalization caveat

This module develops multiscale tools for the convex-Wolff Kakeya problem on top of `PaperLib.Analysis.Kakeya.Subsampling` and `PaperLib.Analysis.Kakeya.PlanarL2`:

1. **Critical convex-Wolff exponent (`MeasureTheory.kakeyaCriticalBeta`)**: defines `MeasureTheory.IsConvexWolffExponentAt` and `MeasureTheory.kakeyaCriticalBeta`, proves `0 ≤ kakeyaCriticalBeta n ≤ 1` for `1 ≤ n`, characterizes `kakeyaCriticalBeta n = 0` via `MeasureTheory.HasConvexWolffKakeyaAt n` (using Poisson–Chernoff subsampling on `Metric.closedBall 0 2`), and establishes `kakeyaCriticalBeta n = 0` for `n ≤ 2`.
2. **Two-scale and multiscale multiplicity factorizations & Frostman inheritance**: proves two-scale and `m`-step telescoping multiplicity factorizations, the sub-tube counting bound `MeasureTheory.card_tube_subset_tube_le`, Frostman inheritance for thickened/coarse convex sets, and the partition power bound `MeasureTheory.typicalMultiplicity_le_partition_rpow`.
3. **Double counting, ball-cover density reduction, and horizontal-plank slab correspondence**: proves union-volume double-counting equivalences, ball-cover volume upper bounds, affine slab rescaling `MeasureTheory.slabAffineRescale`, horizontal plank correspondence `MeasureTheory.IsHorizontalPlank3` / `MeasureTheory.plankTubeMap`, and a concrete `n = 3` witness.

**Main declarations**

- **Critical exponent**: `MeasureTheory.IsConvexWolffExponentAt`, `MeasureTheory.kakeyaCriticalBeta`, `MeasureTheory.isConvexWolffExponentAt_zero_iff`, `MeasureTheory.isConvexWolffExponentAt_one`, `MeasureTheory.IsConvexWolffExponentAt.mono`, `MeasureTheory.zero_le_of_isConvexWolffExponentAt`, `MeasureTheory.kakeyaCriticalBeta_nonneg`, `MeasureTheory.kakeyaCriticalBeta_le_one`, `MeasureTheory.kakeyaCriticalBeta_eq_zero_iff`, `MeasureTheory.kakeyaCriticalBeta_eq_zero_of_le_two`, `MeasureTheory.hasConvexWolffKakeyaAt_of_kakeyaCriticalBeta_eq_zero`, `MeasureTheory.kakeyaVolumeConjectureAt_of_kakeyaCriticalBeta_eq_zero`.
- **Multiscale factorizations & Frostman**: `MeasureTheory.typicalMultiplicity_le_twoScale`, `MeasureTheory.typicalMultiplicity_le_twoScale_of_union_le`, `MeasureTheory.typicalMultiplicity_le_multiscale_prod`, `MeasureTheory.card_tube_subset_tube_le`, `MeasureTheory.isConvexFrostman_coarse_of_uniform`, `MeasureTheory.typicalMultiplicity_le_partition_rpow`.
- **Double counting & slab planks**: `MeasureTheory.volume_real_union_eq_card_mul_div_typicalMultiplicity`, `MeasureTheory.typicalMultiplicity_le_iff_le_volume_real_union`, `MeasureTheory.volume_real_union_le_of_ball_cover`, `MeasureTheory.slabAffineRescale`, `MeasureTheory.IsHorizontalPlank3`, `MeasureTheory.plankTubeMap`, `MeasureTheory.plankTubeMap_subset_slab`, `MeasureTheory.typicalMultiplicity_plankTubeMap`, `MeasureTheory.maxConvexDensity_plankTubeMap`, `MeasureTheory.isConvexFrostman_plankTubeMap_iff`, `MeasureTheory.dirSine_le_of_subset_horizontalPlank`, `MeasureTheory.stdBasisSlab3_multiscale_witness`.

**Literature-linked results**

- *theorem, close match* — Proves multiscale exponent monotonicity, critical exponent bounds, and slab rescaling estimates. (41 declarations; Katz & Tao 2002; Katz, Laba & Tao 2000)

**Sources**: [Mattila 2015](https://doi.org/10.1017/cbo9781316227619), *Fourier Analysis and Hausdorff Dimension*; [Katz & Tao 2002](https://doi.org/10.1007/bf02868476), *New bounds for Kakeya problems*; [Katz, Laba & Tao 2000](https://doi.org/10.2307/2661389), *An Improved Bound on the Minkowski Dimension of Besicovitch Sets in R^3*


### Planar $L^2$ Kakeya Bound, Bush Sharpness, and $\mathbb{R}^3$ Slab Multiplicity

`PaperLib.Analysis.Kakeya.PlanarL2` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Kakeya/PlanarL2.lean) · 22 public theorems · 2 definitions · 1,079 lines

This module develops the $L^2$ incidence method for Euclidean tubes and 3-dimensional slabs on top of `PaperLib.Analysis.Kakeya.DirSeparation`:

1. **Euclidean tube $L^2$ method, 2D Córdoba theorem, and bush sharpness**:
- Second-moment identity (`MeasureTheory.integral_sum_indicator_sq_eq`, `MeasureTheory.integral_sum_indicator_tube_sq_eq`) and Cauchy–Schwarz multiplicity bound (`MeasureTheory.typicalMultiplicity_le_sum_inter_div`).
- Convex-packing incidence cardinality bound `MeasureTheory.card_inter_tube_dirSine_le`.
- Unconditional 2D Córdoba $L^2$ bound (`MeasureTheory.integral_sum_indicator_tube_sq_le_two`), logarithmic typical multiplicity (`MeasureTheory.typicalMultiplicity_tube_two_le_log`), `MeasureTheory.hasConvexWolffKakeyaAt_two`, and `MeasureTheory.kakeyaVolumeConjectureAt_two`.
- Higher-dimensional ($n \ge 3$) $L^2$ tube upper bound `MeasureTheory.integral_sum_indicator_tube_sq_le` and explicit bush sharpness lower bound `MeasureTheory.exists_bush_tube_l2_lower_bound`.
2. **$L^2$ method for $\delta \times 1 \times 1$ slabs in $\mathbb{R}^3$**:
- Slab predicate `MeasureTheory.IsEuclideanSlab3` and exact volume.
- Transverse slab intersection volume `MeasureTheory.volume_real_inter_slab3_le` and convex-packing incidence cardinality bounds (`MeasureTheory.card_inter_slab3_dirSine_le_of_le`, `MeasureTheory.card_inter_slab3_dirSine_le`).
- Logarithmic $L^2$ and typical-multiplicity bounds (`MeasureTheory.integral_sum_indicator_slab3_sq_le`, `MeasureTheory.typicalMultiplicity_slab3_le`) with non-degenerate 3-slab orthogonal witness `MeasureTheory.stdBasisSlab3`.

**Main declarations**

- **Tube $L^2$ method & 2D Córdoba**: `MeasureTheory.integral_sum_indicator_sq_eq`, `MeasureTheory.integral_sum_indicator_tube_sq_eq`, `MeasureTheory.typicalMultiplicity_le_sum_inter_div`, `MeasureTheory.card_inter_tube_dirSine_le`, `MeasureTheory.integral_sum_indicator_tube_sq_le_two`, `MeasureTheory.typicalMultiplicity_tube_two_le_log`, `MeasureTheory.hasConvexWolffKakeyaAt_two`, `MeasureTheory.kakeyaVolumeConjectureAt_two`, `MeasureTheory.integral_sum_indicator_tube_sq_le`, `MeasureTheory.exists_bush_tube_l2_lower_bound`.
- **Three-dimensional slabs**: `MeasureTheory.IsEuclideanSlab3`, `MeasureTheory.volume_real_inter_slab3_le`, `MeasureTheory.card_inter_slab3_dirSine_le_of_le`, `MeasureTheory.card_inter_slab3_dirSine_le`, `MeasureTheory.integral_sum_indicator_slab3_sq_le`, `MeasureTheory.typicalMultiplicity_slab3_le`, `MeasureTheory.stdBasisSlab3`, `MeasureTheory.stdBasisSlab3_witness_bounds`.

**Literature-linked results**

- *theorem, exact match* — Proves Cordoba 2D L^2 Kakeya bounds, bush sharpness lower bounds, and 3D slab multiplicity bounds. (22 declarations; Córdoba 1977; Davies 1971)

**Sources**: [Sogge 1993](https://doi.org/10.1017/cbo9780511530029), *Fourier Integrals in Classical Analysis*; [Córdoba 1977](https://doi.org/10.2307/2374006), *The Kakeya Maximal Function and the Spherical Summation Multipliers*; [Davies 1971](https://doi.org/10.1017/s0305004100046867), *Some remarks on the Kakeya problem*


### Convex-Body Box Nets, Poisson–Chernoff Subsampling, and Bounded-Density Kakeya Reduction

`PaperLib.Analysis.Kakeya.Subsampling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Kakeya/Subsampling.lean) · 14 public theorems · 13 definitions · 1,429 lines

Flags: 1 formalization caveat

Reusable probabilistic-subsampling and spatial-partitioning infrastructure in `EuclideanSpace ℝ (Fin n)` built on `PaperLib.Analysis.Kakeya.BasicExt`, `PaperLib.Geometry.Convex.NonSymmetricJohn`, `Mathlib.Analysis.Convex.Measure`, `PaperLib.Probability.Concentration.MultiplicativeChernoff`, and `PaperLib.Analysis.HarmonicAnalysis.DiscreteEnergy.VoronoiPacking` (proved unconditionally under standard Lean axioms):

1. **Finite Euclidean-box net for bounded convex bodies**: via non-symmetric John ellipsoid normalization (`Convex.exists_affineEquiv_john_ellipsoid`), null-frontier closure invariance (`Convex.addHaar_frontier`), an explicit rational matrix-and-shift grid with volume-based determinant perturbation, and spectral diagonalization (`LinearMap.IsSymmetric.eigenvectorBasis`), constructs for `1 ≤ n` and `0 < δ ≤ 1 / 2` a finite family `PaperLib.Analysis.Kakeya.convexNetBoxes n δ` of cardinality at most `(27 * n ^ 3 / δ) ^ (4 * n ^ 2)` approximating every convex body containing a `(δ, 1)`-tube in `Metric.closedBall 0 2` up to `PaperLib.Analysis.Kakeya.netVolumeConst n`.
2. **Poisson–Chernoff random subsampling**: independently keeping each tube in `𝕋` inside `Metric.closedBall 0 2` with probability `1 / (2 * M)` (`1 ≤ M` bounding `maxConvexDensity 𝕋`), combines the lower-tail binomial Chernoff bound with the upper-tail Poisson–Chernoff bound over `PaperLib.Analysis.Kakeya.convexNetBoxes n δ` to obtain `𝕋' ⊆ 𝕋` with `maxConvexDensity 𝕋' ≤ PaperLib.Analysis.Kakeya.subsamplingDensityConst n * Real.log (2 / δ)` and `typicalMultiplicity 𝕋 ≤ 4 * M * typicalMultiplicity 𝕋'`.
3. **Reduction of `MeasureTheory.HasConvexWolffKakeyaAt` to bounded density**: partitions arbitrary tube families by `(6 * n) ^ n`-colored lattice cells of side `1 / n` via `MeasureTheory.typicalMultiplicity_le_max_of_pairwiseDisjoint`, translates each cell into `Metric.closedBall 0 2`, and reduces `MeasureTheory.HasConvexWolffKakeyaAt n` to the logarithmically (or polynomially) bounded convex-density regime.

**Main declarations**

- **Finite convex net**: `PaperLib.Analysis.Kakeya.convexNetBoxes`, `PaperLib.Analysis.Kakeya.netVolumeConst`, `PaperLib.Analysis.Kakeya.convexNetBoxes_card_le`, `PaperLib.Analysis.Kakeya.exists_convexNetBox_superset`.
- **Poisson–Chernoff subsampling**: `PaperLib.Analysis.Kakeya.subsamplingCardConst`, `PaperLib.Analysis.Kakeya.subsamplingDensityConst`, `PaperLib.Analysis.Kakeya.exists_subsample_maxConvexDensity_le_log`.
- **Spatial partitioning & reduction**: `PaperLib.Analysis.Kakeya.typicalMultiplicity_le_tile_closedBall`, `PaperLib.Analysis.Kakeya.hasConvexWolffKakeyaAt_of_bounded_closedBall`, `PaperLib.Analysis.Kakeya.hasConvexWolffKakeyaAt_of_bounded`, `PaperLib.Analysis.Kakeya.hasConvexWolffKakeyaAt_of_rpow_bounded`.

**Literature-linked results**

- *theorem, exact match* — Proves convex-body box covering approximations and probabilistic subsampling bounded-density Kakeya reductions. (14 declarations; Wolff 1995; Bourgain 1991)

**Sources**: [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability*; [Wolff 1995](https://doi.org/10.4171/rmi/188), *An improved bound for Kakeya type maximal functions*; [Bourgain 1991](https://doi.org/10.1007/bf01896376), *Besicovitch type maximal operators and applications to Fourier analysis*


### Wang–Zahl 3D Convex-Wolff Kakeya Consequences and Sharpness Witnesses

`PaperLib.Analysis.Kakeya.WangZahl` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Kakeya/WangZahl.lean) · 9 public theorems · 0 definitions · 300 lines

This module derives standard consequences of the three-dimensional convex-Wolff Kakeya property `MeasureTheory.HasConvexWolffKakeyaAt 3` (announced by Wang and Zahl in 2025) under standard Lean axioms, including the three-dimensional Kakeya volume conjecture (`KakeyaVolumeConjectureAt 3`), vanishing of `kakeyaCriticalBeta 3`, and convex-Frostman bounds, and proves unconditional base-case and hypothesis-sharpness results.

**Main declarations**

- **Consequences of `HasConvexWolffKakeyaAt 3`**: `MeasureTheory.kakeyaVolumeConjectureAt_three_of_convexWolff`, `MeasureTheory.kakeyaCriticalBeta_three_eq_zero_of_convexWolff`, `MeasureTheory.typicalMultiplicity_three_le_of_isConvexFrostman_of_convexWolff`, `MeasureTheory.typicalMultiplicity_three_le_of_le_of_convexWolff`, `MeasureTheory.unionTubeSet_three_volume_ge_of_convexWolff`.
- **Standard-axiom base cases & sharpness witnesses**: `MeasureTheory.not_hasConvexWolffKakeyaAt_three_without_rpow_loss`, `MeasureTheory.hasConvexWolffKakeyaAt_le_two`, `MeasureTheory.not_kakeyaVolumeConjectureAt_three_without_dirSine`, `MeasureTheory.wangZahl_three_joint_hypothesis_witness`.

**Literature-linked results**

- *theorem, close match* — Proves conditional 3D Kakeya volume consequences from HasConvexWolffKakeyaAt 3 together with base cases for n at most 2 and sharpness witnesses. (9 declarations; Guth 2015; Guth & Zahl 2018)

**Sources**: [Mattila 2015](https://doi.org/10.1017/cbo9781316227619), *Fourier Analysis and Hausdorff Dimension*; [Guth 2015](https://doi.org/10.1090/jams827), *A restriction estimate using polynomial partitioning*; [Guth & Zahl 2018](https://doi.org/10.1112/plms.12138), *Polynomial Wolff axioms and Kakeya-type estimates in R4*


