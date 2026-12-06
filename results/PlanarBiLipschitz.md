# Planar Bi Lipschitz

Area `PaperLib.Analysis.PlanarBiLipschitz` of DeepMind's PaperLib: 8 modules, 251 public theorems, 43 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 78 | Symmetric Bi-Lipschitz Mappings, Optimal Distortion Constants, and Quantitative Gluing |
| `CoarseSurjectivity` | 10 | Coarse Surjectivity of Planar Bi-Lipschitz Maps on `ℤ²` |
| `DiskToSquare` | 71 | Radial Disk-to-Square Maps and Deformed-Square Jordan Enclosure |
| `LineSeparation` | 2 | Planar Separation by Proper Injective and Bi-Lipschitz Curves |
| `PiecewiseAffine` | 10 | Doubly Infinite Piecewise-Affine Curve Bi-Lipschitz Criterion |
| `SeparatedNet` | 31 | Metric `R`-Nets, Separated Nets, the Planar Integer Lattice, and Separated-Net Reduction |
| `Switching` | 40 | Simultaneous Point Switching in Disjoint Planar Segment Thickenings |
| `Trapezium` | 9 | Piecewise-Affine Bi-Lipschitz Parameterization of Planar Trapezia |

### Symmetric Bi-Lipschitz Mappings, Optimal Distortion Constants, and Quantitative Gluing

`PaperLib.Analysis.PlanarBiLipschitz.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PlanarBiLipschitz/Basic.lean) · 78 public theorems · 11 definitions · 1,159 lines

Flags: 3 formalization caveats

This module develops symmetric `L`-bi-Lipschitz mappings (`L⁻¹ * dist x y ≤ dist (f x) (f y) ≤ L * dist x y` with `L > 0`), optimal Lipschitz and symmetric bi-Lipschitz distortion constants, finite-dimensional Euclidean homeomorphism upgrades via Brouwer's invariance of domain, compatible gluing of map families, transition-point and locally-finite-convex-cover Lipschitz gluing, and boundary-separated bi-Lipschitz gluing.

**Main declarations**

- `Metric.SymmBiLipschitzOnWith`, `Metric.SymmBiLipschitzWith`: subset-localized and global symmetric `L`-bi-Lipschitz predicates on pseudometric spaces, bridged to `BiLipschitzOnWith` and `BiLipschitzWith`.
- `Metric.optLipOn`, `Metric.optBiLipOn`, `Metric.optBiLip`: optimal Lipschitz and symmetric bi-Lipschitz distortion constants and infimum attainment (`SymmBiLipschitzOnWith.optBiLipOn_le_iff`).
- `Metric.SymmBiLipschitzWith.surjective_of_finiteDimensional`, `Metric.SymmBiLipschitzWith.toHomeomorph`, `Metric.SymmBiLipschitzWith.symmBiLipschitzWith_toHomeomorph_symm`: every global symmetric bi-Lipschitz self-map of a finite-dimensional real normed space is a homeomorphism with symmetric bi-Lipschitz inverse.
- `Set.PairwiseEqOn`, `Set.IsGluingOf`, `Set.gluePair`, `Set.glueFamily`: compatible two-set and indexed map gluing operations.
- `Metric.dist_le_mul_union_of_transition`, `Metric.dist_le_mul_of_locallyFinite_isClosed_cover_convex`, `Metric.symmBiLipschitzOnWith_union_of_frontier_subset`, `Metric.symmBiLipschitzOnWith_iUnion_of_pairwise`: quantitative Lipschitz and symmetric bi-Lipschitz gluing criteria.
- `Metric.symmBiLipschitzWith_anisotropicStretch`, `Metric.not_symmBiLipschitzWith_one_anisotropicStretch`, `Metric.not_symmBiLipschitzWith_const`: nontrivial positive and negative planar witnesses.

**Literature-linked results**

- *theorem, exact match* — Composition, inversion, quantitative gluing, and finite-dimensional Euclidean homeomorphism properties of symmetric bi-Lipschitz maps. (78 declarations; Tukia 1980; Tukia & Väisälä 1980; Daneri & Pratelli 2014)

**Sources**: [Heinonen 2001](https://doi.org/10.1007/978-1-4613-0131-8), *Lectures on Analysis on Metric Spaces*; [Burago, Burago & Ivanov 2001](https://doi.org/10.1090/gsm/033), *A Course in Metric Geometry*; [Astala, Iwaniec & Martin 2008](https://doi.org/10.1515/9781400830114), *Elliptic Partial Differential Equations and Quasiconformal Mappings in the Plane (PMS-48)*; [Tukia 1980](https://doi.org/10.5186/aasfm.1980.0529), *The planar Schönflies theorem for Lipschitz maps*; [Tukia & Väisälä 1980](https://doi.org/10.5186/aasfm.1980.0531), *Quasisymmetric embeddings of metric spaces*; [Daneri & Pratelli 2014](https://doi.org/10.1515/acv-2012-0013), *A planar bi-Lipschitz extension theorem*


### Coarse Surjectivity of Planar Bi-Lipschitz Maps on `ℤ²`

`PaperLib.Analysis.PlanarBiLipschitz.CoarseSurjectivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PlanarBiLipschitz/CoarseSurjectivity.lean) · 10 public theorems · 4 definitions · 554 lines

This module proves that every symmetrically `L`-bi-Lipschitz map `f : ℤ² → ℝ²` is coarsely surjective: every point `q ∈ ℝ²` lies within Euclidean distance `√2 * L` of `f(ℤ²)`, and in particular `f(ℤ²)` cannot be contained in any upper or lower half-plane.

**Main declarations**

- `EuclideanSpace.latticeBilinear`, `EuclideanSpace.latticeBilinear_def`, `EuclideanSpace.latticeBilinear_int`: bilinear interpolation of `ℤ²`-valued data on unit squares.
- `EuclideanSpace.continuous_latticeBilinear`: continuity of `latticeBilinear g`.
- `EuclideanSpace.norm_latticeBilinear_sub_le`: uniform deviation bound `‖latticeBilinear g x - g (⌊x 0⌋, ⌊x 1⌋)‖ ≤ √2 * L` under a lattice `L`-Lipschitz bound.
- `Circle.odd_degree_of_antipodal`: antipodal loops in `Circle` have odd degree.
- `EuclideanSpace.surjective_of_continuous_of_coarse_inj`: every continuous, coercive, coarsely injective map `ℝ² → ℝ²` is surjective.
- `EuclideanSpace.exists_intLattice_dist_le_of_symmBiLipschitzOnWith`: coarse surjectivity of symmetrically `L`-bi-Lipschitz maps on `ℤ²` with radius `√2 * L`.
- `EuclideanSpace.not_image_intLattice_subset_upperHalfPlane`, `EuclideanSpace.not_image_intLattice_subset_lowerHalfPlane`: the image of `ℤ²` under a symmetrically bi-Lipschitz map cannot lie in a half-plane.
- `EuclideanSpace.exists_intLattice_dist_le_sqrt_two`: specialization of coarse surjectivity to `id`.

**Literature-linked results**

- *theorem, close match* — Coarse surjectivity theorem proving every symmetrically L-bi-Lipschitz map f : ℤ² → ℝ² is a (√2 L)-net in ℝ². (10 declarations; Burago & Kleiner 1998; McMullen 1998)

**Sources**: [Burago, Burago & Ivanov 2001](https://doi.org/10.1090/gsm/033), *A Course in Metric Geometry*; [Heinonen 2001](https://doi.org/10.1007/978-1-4613-0131-8), *Lectures on Analysis on Metric Spaces*; [Burago & Kleiner 1998](https://doi.org/10.1007/s000390050056), *Separated nets in Euclidean space and Jacobians of biLipschitz maps*; [McMullen 1998](https://doi.org/10.1007/s000390050058), *Lipschitz maps and nets in Euclidean space*


### Radial Disk-to-Square Maps and Deformed-Square Jordan Enclosure

`PaperLib.Analysis.PlanarBiLipschitz.DiskToSquare` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PlanarBiLipschitz/DiskToSquare.lean) · 71 public theorems · 9 definitions · 978 lines

This module develops explicit radial bi-Lipschitz homeomorphisms between Euclidean disks and `EuclideanSpace.unitSquare`, together with the Jordan enclosure uniqueness theorem for deformed unit squares:

1. The planar supremum norm `EuclideanSpace.supNorm` and the unit square `EuclideanSpace.unitSquare`, with interior, frontier, and centered `supNorm` characterizations, plus Brouwer invariance of interior and frontier on `unitSquare`.
2. Centered radial bi-Lipschitz homeomorphisms `EuclideanSpace.diskToSquare0` and `EuclideanSpace.squareToDisk0`, translated/rescaled maps `EuclideanSpace.halfDiskToUnitSquare` and `EuclideanSpace.unitDiskToUnitSquare`, and their inverses.
3. Jordan enclosure uniqueness `EuclideanSpace.eq_image_interior_unitSquare_of_frontier_eq` for bounded open planar sets sharing the boundary of a deformed unit square.

**Main declarations**

- `EuclideanSpace.supNorm`, `EuclideanSpace.unitSquare`: planar supremum norm and unit square `[0, 1]²`, with `EuclideanSpace.interior_unitSquare`, `EuclideanSpace.frontier_unitSquare`, `EuclideanSpace.mem_unitSquare_iff_supNorm`, `EuclideanSpace.mem_frontier_unitSquare_iff_supNorm`, `EuclideanSpace.interior_image_unitSquare`, and `EuclideanSpace.frontier_image_unitSquare`.
- `EuclideanSpace.diskToSquare0`, `EuclideanSpace.squareToDisk0`, `EuclideanSpace.diskToSquare0Homeomorph`, `EuclideanSpace.halfDiskToUnitSquare`, `EuclideanSpace.unitSquareToHalfDisk`, `EuclideanSpace.unitDiskToUnitSquare`, `EuclideanSpace.unitSquareToUnitDisk`.
- `EuclideanSpace.eq_image_interior_unitSquare_of_frontier_eq`: Jordan enclosure uniqueness for bounded open sets sharing the boundary of a deformed unit square.

**Literature-linked results**

- *theorem, exact match* — Explicit bi-Lipschitz distortion bounds for radial disk-to-square homeomorphisms and Jordan enclosure uniqueness for deformed unit squares. (71 declarations; Tukia 1980; Daneri & Pratelli 2014)

**Sources**: [Astala, Iwaniec & Martin 2008](https://doi.org/10.1515/9781400830114), *Elliptic Partial Differential Equations and Quasiconformal Mappings in the Plane (PMS-48)*; [Burago, Burago & Ivanov 2001](https://doi.org/10.1090/gsm/033), *A Course in Metric Geometry*; [Tukia 1980](https://doi.org/10.5186/aasfm.1980.0529), *The planar Schönflies theorem for Lipschitz maps*; [Daneri & Pratelli 2014](https://doi.org/10.1515/acv-2012-0013), *A planar bi-Lipschitz extension theorem*


### Planar Separation by Proper Injective and Bi-Lipschitz Curves

`PaperLib.Analysis.PlanarBiLipschitz.LineSeparation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PlanarBiLipschitz/LineSeparation.lean) · 2 public theorems · 0 definitions · 355 lines

This module proves that any continuous, injective, proper curve `ξ : ℝ → EuclideanSpace ℝ (Fin 2)` (and in particular any globally symmetrically `L`-bi-Lipschitz curve `ξ : ℝ → EuclideanSpace ℝ (Fin 2)`) has closed unbounded range and separates `EuclideanSpace ℝ (Fin 2) \ range ξ` into two disjoint nonempty open connected, path-connected, unbounded components sharing `range ξ` as their common frontier.

**Main declarations**

- `EuclideanSpace.exists_compl_components_of_isProperMap_injective`: planar separation by proper injective real curves.
- `EuclideanSpace.exists_compl_components_of_symmBiLipschitzWith`: planar separation by globally symmetrically `L`-bi-Lipschitz real curves.

**Literature-linked results**

- *theorem, close match* — Proof that every continuous injective proper (and in particular globally bi-Lipschitz) curve ξ : ℝ → ℝ² has closed unbounded range and separates ℝ². (2 declarations; Tukia 1980; Kovalev 2012)

**Sources**: [Astala, Iwaniec & Martin 2008](https://doi.org/10.1515/9781400830114), *Elliptic Partial Differential Equations and Quasiconformal Mappings in the Plane (PMS-48)*; [Burago, Burago & Ivanov 2001](https://doi.org/10.1090/gsm/033), *A Course in Metric Geometry*; [Tukia 1980](https://doi.org/10.5186/aasfm.1980.0529), *The planar Schönflies theorem for Lipschitz maps*; [Kovalev 2012](https://doi.org/10.1090/s1088-4173-2012-00243-3), *Sharp distortion growth for bilipschitz extension of planar maps*


### Doubly Infinite Piecewise-Affine Curve Bi-Lipschitz Criterion

`PaperLib.Analysis.PlanarBiLipschitz.PiecewiseAffine` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PlanarBiLipschitz/PiecewiseAffine.lean) · 10 public theorems · 0 definitions · 663 lines

This module develops quantitative symmetric bi-Lipschitz criteria for doubly infinite piecewise-affine curves `γ : ℝ → E` in an arbitrary real inner product space under segment speed bounds, consecutive vertex angle lower bounds, and non-adjacent segment separation.

**Main declarations**

- `Metric.inner_le_cos_mul_norm_of_le_angle`: inner-product bound from an unoriented angle lower bound.
- `Metric.one_le_of_piecewiseAffine_speed`, `Metric.div_le_sub_of_piecewiseAffine_sep`, `Metric.strictMono_of_pred_lt`, `Metric.tendsto_atTop_of_sub_ge`, `Metric.tendsto_atBot_of_sub_ge`, `Metric.iUnion_Icc_eq_univ_of_sub_ge`: step-size lower bounds, divergence, and locally finite interval covers for doubly infinite parameterizations.
- `Metric.norm_sub_le_of_piecewiseAffine`: global `C₁`-Lipschitz bound.
- `Metric.symmBiLipschitzWith_piecewiseAffine_of_far`, `Metric.symmBiLipschitzWith_piecewiseAffine_of_nodes`: far-away and node-bi-Lipschitz branches of the doubly infinite piecewise-affine curve bi-Lipschitz criterion.

**Literature-linked results**

- *theorem, close match* — Quantitative symmetric bi-Lipschitz criteria for doubly infinite piecewise-affine curves under speed, angle, and non-adjacent separation bounds. (10 declarations; Tukia 1980; Tukia & Väisälä 1980)

**Sources**: [Burago, Burago & Ivanov 2001](https://doi.org/10.1090/gsm/033), *A Course in Metric Geometry*; [Heinonen 2001](https://doi.org/10.1007/978-1-4613-0131-8), *Lectures on Analysis on Metric Spaces*; [Tukia 1980](https://doi.org/10.5186/aasfm.1980.0529), *The planar Schönflies theorem for Lipschitz maps*; [Tukia & Väisälä 1980](https://doi.org/10.5186/aasfm.1980.0531), *Quasisymmetric embeddings of metric spaces*


### Metric `R`-Nets, Separated Nets, the Planar Integer Lattice, and Separated-Net Reduction

`PaperLib.Analysis.PlanarBiLipschitz.SeparatedNet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PlanarBiLipschitz/SeparatedNet.lean) · 31 public theorems · 5 definitions · 636 lines

This module develops non-strict `R`-nets (`Metric.IsNetBy`) and `(r, R)`-separated nets (`Metric.IsSeparatedNet`, reusing `Metric.IsSeparatedBy` from `PaperLib.Topology.MetricSpace.SeparatedSet`) on pseudometric spaces, defines the planar integer lattice `EuclideanSpace.intLattice2`, and proves under standard Lean axioms the planar separated-net reduction reducing bi-Lipschitz extension from any `(r, R)`-separated net in `ℝ²` to bi-Lipschitz extension from `ℤ²`.

**Main declarations**

- `Metric.IsNetBy`, `Metric.isNetBy_def`, `Metric.isNetBy_iff`, `Metric.IsNetBy.mono`, `Metric.IsNetBy.superset`, `Metric.IsNetBy.nonempty`, `Metric.isNetBy_univ`, `Metric.IsSeparatedBy.finite_inter_closedBall`, `Metric.IsSeparatedBy.isClosed_of_properSpace`, `Metric.isNetBy_iff_forall_infDist_le`: non-strict `R`-nets, closedness of separated sets in proper metric spaces, and exact `infDist` characterization.
- `Metric.IsSeparatedNet`, `Metric.isSeparatedNet_def`, `Metric.isSeparatedNet_iff`, `Metric.IsSeparatedNet.isSeparatedBy`, `Metric.IsSeparatedNet.isNetBy`, `Metric.IsSeparatedNet.nonempty`, `Metric.IsSeparatedNet.le_two_mul_radius`: `(r, R)`-separated nets (Delone sets) and the universal radius lower bound `r / 2 ≤ R` in nontrivial real normed spaces.
- `Metric.isNetBy_half_range_intCast`, `Metric.isSeparatedNet_range_intCast`, `Metric.not_isNetBy_empty`, `Metric.not_isNetBy_singleton_zero`, `Metric.not_isSeparatedNet_empty`, `Metric.not_isSeparatedNet_singleton_zero`: nontrivial positive and negative net witnesses on `ℝ`.
- `EuclideanSpace.intLattice2`, `EuclideanSpace.intLattice2_def`, `EuclideanSpace.mem_intLattice2_iff`, `EuclideanSpace.intPt_mem_intLattice2`, `EuclideanSpace.zero_mem_intLattice2`, `EuclideanSpace.not_mem_intLattice2_half`, `EuclideanSpace.isSeparatedBy_one_intLattice2`, `EuclideanSpace.isNetBy_intLattice2`, `EuclideanSpace.isSeparatedNet_intLattice2`: the planar integer lattice `ℤ² ⊆ ℝ²` as a `(1, √2 / 2)`-separated net.
- `EuclideanSpace.exists_separatedNet_lattice_reduction`, `EuclideanSpace.exists_separatedNet_extension_of_lattice_extension`: planar separated-net-to-`ℤ²` bi-Lipschitz reduction and conditional extension transfer under standard Lean axioms.

**Literature-linked results**

- *theorem, exact match* — Bi-Lipschitz invariance of separated nets and separated-net reduction lemmas for the planar integer lattice. (31 declarations; Burago & Kleiner 1998; McMullen 1998)

**Sources**: [Burago, Burago & Ivanov 2001](https://doi.org/10.1090/gsm/033), *A Course in Metric Geometry*; [Heinonen 2001](https://doi.org/10.1007/978-1-4613-0131-8), *Lectures on Analysis on Metric Spaces*; [Burago & Kleiner 1998](https://doi.org/10.1007/s000390050056), *Separated nets in Euclidean space and Jacobians of biLipschitz maps*; [McMullen 1998](https://doi.org/10.1007/s000390050058), *Lipschitz maps and nets in Euclidean space*


### Simultaneous Point Switching in Disjoint Planar Segment Thickenings

`PaperLib.Analysis.PlanarBiLipschitz.Switching` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PlanarBiLipschitz/Switching.lean) · 40 public theorems · 11 definitions · 1,165 lines

This module develops open segment thickenings (`B([x, y], r)`), the radial disk twist homeomorphism on `ℂ`, and single-pair and simultaneous point-switching bi-Lipschitz homeomorphisms in pairwise disjoint open segment thickenings on `ℝ²` under standard Lean axioms.

**Main declarations**

- `Metric.segmentThickening`: open `r`-tubular neighborhood of `segment ℝ x y`, with openness, symmetry, endpoint membership, convexity, and `Metric.thickening` bridge lemmas.
- `Complex.diskTwistAngle`, `Complex.diskTwist`, `Complex.diskTwistInv`, `Complex.diskTwistHomeomorph`, `Complex.symmBiLipschitzWith_diskTwist`: piecewise-linear radial angle profile and explicit `(1 + π (s + 1))`-bi-Lipschitz disk twist homeomorphism on `ℂ`.
- `Metric.exists_singlePairSwitch`: single-pair point-switching `(4 ‖y - x‖² / r²)`-bi-Lipschitz homeomorphism supported inside `Metric.segmentThickening x y r`.
- `Metric.exists_homeomorph_glue_disjoint_isOpen`, `Metric.exists_simultaneousSwitch_family`, `Metric.exists_simultaneousSwitch`, `Metric.exists_simultaneousSwitch_sSup`: simultaneous point-switching bi-Lipschitz homeomorphisms in pairwise disjoint open segment thickenings.

**Literature-linked results**

- *theorem, exact match* — Explicit bi-Lipschitz distortion bounds and disjoint-support gluing for single-pair and simultaneous planar point switching. (40 declarations; Burago & Kleiner 1998; McMullen 1998; Tukia 1980)

**Sources**: [Burago, Burago & Ivanov 2001](https://doi.org/10.1090/gsm/033), *A Course in Metric Geometry*; [Astala, Iwaniec & Martin 2008](https://doi.org/10.1515/9781400830114), *Elliptic Partial Differential Equations and Quasiconformal Mappings in the Plane (PMS-48)*; [Burago & Kleiner 1998](https://doi.org/10.1007/s000390050056), *Separated nets in Euclidean space and Jacobians of biLipschitz maps*; [McMullen 1998](https://doi.org/10.1007/s000390050058), *Lipschitz maps and nets in Euclidean space*; [Tukia 1980](https://doi.org/10.5186/aasfm.1980.0529), *The planar Schönflies theorem for Lipschitz maps*


### Piecewise-Affine Bi-Lipschitz Parameterization of Planar Trapezia

`PaperLib.Analysis.PlanarBiLipschitz.Trapezium` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PlanarBiLipschitz/Trapezium.lean) · 9 public theorems · 3 definitions · 742 lines

This module develops explicit piecewise-affine bi-Lipschitz parameterizations of planar trapezia in `EuclideanSpace ℝ (Fin 2)` from the closed unit square `[0, 1]²`:

1. The canonical standardized trapezium `EuclideanSpace.stdTrapezium b₁ b₂ x₀ h`.
2. The explicit two-triangle piecewise-affine map `EuclideanSpace.stdTrapeziumMap` and its inverse `EuclideanSpace.stdTrapeziumMapInv`.
3. Quantitative forward (`b₂ + l₂`) and backward (`√(b₂² + (3 / 2) l₂²) / (b₁ h)`) Lipschitz bounds, boundary preservation, and isometric transport to arbitrary planar trapezia.

**Main declarations**

- `EuclideanSpace.stdTrapezium`: convex hull of `{!₂[0, 0], !₂[b₂, 0], !₂[x₀, h], !₂[x₀ + b₁, h]}`.
- `EuclideanSpace.stdTrapeziumMap`, `EuclideanSpace.stdTrapeziumMapInv`: explicit diagonal-split piecewise-affine bijection between `[0, 1]²` and `stdTrapezium b₁ b₂ x₀ h` and its inverse.
- `EuclideanSpace.exists_symmBiLipschitzOnWith_unitSquare_stdTrapezium`, `EuclideanSpace.exists_symmBiLipschitzOnWith_unitSquare_trapezium`: quantitative piecewise-affine bi-Lipschitz parameterizations of standardized and isometrically placed planar trapezia.

**Literature-linked results**

- *theorem, close match* — Invertibility, boundary mapping, and explicit symmetric bi-Lipschitz distortion bounds for planar trapezium parameterizations. (9 declarations; Daneri & Pratelli 2014; Tukia 1980)

**Sources**: [Burago, Burago & Ivanov 2001](https://doi.org/10.1090/gsm/033), *A Course in Metric Geometry*; [Astala, Iwaniec & Martin 2008](https://doi.org/10.1515/9781400830114), *Elliptic Partial Differential Equations and Quasiconformal Mappings in the Plane (PMS-48)*; [Daneri & Pratelli 2014](https://doi.org/10.1515/acv-2012-0013), *A planar bi-Lipschitz extension theorem*; [Tukia 1980](https://doi.org/10.5186/aasfm.1980.0529), *The planar Schönflies theorem for Lipschitz maps*


