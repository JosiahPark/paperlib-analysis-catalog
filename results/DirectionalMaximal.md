# Directional Maximal

Area `PaperLib.Analysis.DirectionalMaximal` of DeepMind's PaperLib: 9 modules, 532 public theorems, 91 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Defs` | 87 | Planar Directional Maximal Operators and Kakeya Blows |
| `FiniteOrderLacunary` | 56 | Parameterized Finite-Order Lacunary Sets in `ℝ` |
| `Lacunary` | 23 | Lacunary Sequences, Finite-Order Lacunary Sets, and Finitely Lacunary Sets |
| `LineMaximal` | 75 | Line Maximal Operators, Centered Directional Maximal Operators, and Kakeya-Type Sets |
| `MAdicTree` | 121 | $M$-adic Interval Trees, Digit Rays, and Nested $M$-adic Partitions |
| `NormedLpBounds` | 9 | Monotonicity and Union Stability of Normed-Space Directional Maximal $L^p$ Norms |
| `NormedOperators` | 92 | Normed-Space Directional and Line Maximal Operators |
| `PerronCapacity` | 36 | Perron Factors and Perron Capacity |
| `RotationInvariance` | 33 | Planar Rotation Invariance and Quadrant Reduction for Directional Maximal Operators |

### Planar Directional Maximal Operators and Kakeya Blows

`PaperLib.Analysis.DirectionalMaximal.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DirectionalMaximal/Defs.lean) · 87 public theorems · 19 definitions · 977 lines

Flags: 2 formalization caveats

This module develops foundational definitions and unconditional results for planar directional maximal operators on `EuclideanSpace ℝ (Fin 2)`: oriented rectangles, the slope-to-angle bijection, angle-based and slope-based directional maximal operators, their lower semicontinuity and Borel measurability, $L^p$ operator norms and Chebyshev level-set lower bounds, and Kakeya blows together with their obstruction to $L^p$ boundedness.

**Main declarations**

- `MeasureTheory.PlanarRect`: planar oriented rectangles on `EuclideanSpace ℝ (Fin 2)` with direction/perpendicular unit vectors `dirVec`, `perpVec`, underlying compact set `toSet`, dilation `dilate`, slope predicate `HasSlopeIn`, constructor `ofSlope`, and Lebesgue volume formula `volume_toSet`.
- `MeasureTheory.slopeToAngle`: bijection from real slopes to `[0, π) \ {π / 2}` with inverse `Real.tan` (`tan_slopeToAngle`, `slopeToAngle_tan`, `hasSlopeIn_iff_angle_mem_slopeToAngle_image`).
- `MeasureTheory.directionalMaximalAngleOp`, `MeasureTheory.directionalMaximalOp`: uncentered angle-based and slope-based planar directional maximal operators, with open superlevel sets (`isOpen_lt_directionalMaximalAngleOp`) and Borel measurability (`measurable_directionalMaximalAngleOp`, `measurable_directionalMaximalOp`).
- `MeasureTheory.directionalMaximalAngleLpNorm`, `MeasureTheory.directionalMaximalLpNorm`, `MeasureTheory.IsDirectionalMaximalAngleBounded`, `MeasureTheory.IsDirectionalMaximalBounded`: $L^p$ operator norms, boundedness predicates, and Chebyshev level-set lower bounds (`le_directionalMaximalAngleLpNorm_pow_of_levelSet`, `le_directionalMaximalLpNorm_pow_of_levelSet`).
- `MeasureTheory.HasKakeyaBlowAngle`, `MeasureTheory.HasKakeyaBlow`: Kakeya blow conditions and unconditional $L^p$-unboundedness (`HasKakeyaBlowAngle.not_isDirectionalMaximalAngleBounded`, `HasKakeyaBlow.not_isDirectionalMaximalBounded`).

**Literature-linked results**

- *theorem, close match* — Proved results on planar directional maximal operators, lacunary direction sets, m-adic and Perron trees, and Kakeya blow constructions in DirectionalMaximal.Defs (Planar Directional Maximal Operators and Kakeya Blows). (15 declarations; Nagel, Stein & Wainger 1978; Strömberg 1978; Bateman 2009)
- *theorem, close match* — Proved results on planar directional maximal operators, lacunary direction sets, m-adic and Perron trees, and Kakeya blow constructions in DirectionalMaximal.Defs (Planar Directional Maximal Operators and Kakeya Blows). (15 declarations; Nagel, Stein & Wainger 1978; Strömberg 1978; Bateman 2009)
- *theorem, close match* — Proved results on planar directional maximal operators, lacunary direction sets, m-adic and Perron trees, and Kakeya blow constructions in DirectionalMaximal.Defs (Planar Directional Maximal Operators and Kakeya Blows). (15 declarations; Nagel, Stein & Wainger 1978; Strömberg 1978; Bateman 2009)
- *theorem, close match* — Proved results on planar directional maximal operators, lacunary direction sets, m-adic and Perron trees, and Kakeya blow constructions in DirectionalMaximal.Defs (Planar Directional Maximal Operators and Kakeya Blows). (15 declarations; Nagel, Stein & Wainger 1978; Strömberg 1978; Bateman 2009)
- *theorem, close match* — Proved results on planar directional maximal operators, lacunary direction sets, m-adic and Perron trees, and Kakeya blow constructions in DirectionalMaximal.Defs (Planar Directional Maximal Operators and Kakeya Blows). (15 declarations; Nagel, Stein & Wainger 1978; Strömberg 1978; Bateman 2009)
- *theorem, close match* — Proved results on planar directional maximal operators, lacunary direction sets, m-adic and Perron trees, and Kakeya blow constructions in DirectionalMaximal.Defs (Planar Directional Maximal Operators and Kakeya Blows). (12 declarations; Nagel, Stein & Wainger 1978; Strömberg 1978; Bateman 2009)

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1230-8), *Modern Fourier Analysis*; [Nagel, Stein & Wainger 1978](https://doi.org/10.1073/pnas.75.3.1060), *Differentiation in lacunary directions*; [Strömberg 1978](https://doi.org/10.2307/1971122), *Maximal Functions Associated to Rectangles with Uniformly Distributed Directions*; [Bateman 2009](https://doi.org/10.1215/00127094-2009-006), *Kakeya sets and directional maximal operators in the plane*


### Parameterized Finite-Order Lacunary Sets in `ℝ`

`PaperLib.Analysis.DirectionalMaximal.FiniteOrderLacunary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DirectionalMaximal/FiniteOrderLacunary.lean) · 56 public theorems · 10 definitions · 1,265 lines

This module develops parameterized finite-order lacunarity (`λ ∈ (0, 1)`, covering multiplicity `R ≥ 1`), generalizing fixed-ratio lacunarity to arbitrary contraction rates `λ ∈ (0, 1)` and admissible finite decompositions `Λ(N, λ; R)`.

**Main declarations**

- `MeasureTheory.IsLacunarySeqWith`, `MeasureTheory.IsMonotoneLacunary`: contracting sequences with rate `λ ∈ (0, 1)` and monotone lacunary sequences, together with convergence to the limit point, strict separation from the limit, boundedness, consecutive-gap characterization, affine stability, and geometric power witnesses.
- `MeasureTheory.IsGapEndpointPair`, `MeasureTheory.IsLacunarySetWith`: open gap endpoint pairs and recursive `N`-order lacunary sets `Λ(N, λ)` using half-open gap intervals `[x, y)`, with subset heredity, boundedness, monotonicity in order `N` and rate `λ`, range membership, positive affine stability, countability, and a counterexample showing failure under sign reversal.
- `MeasureTheory.IsAdmissibleLacunary`, `MeasureTheory.IsAdFinLac`, `MeasureTheory.IsSubLac`: admissible finite-order lacunary sets `Λ(N, λ; R)` covered by `R ≥ 1` sets in `Λ(N, λ)`, finitely admissible lacunary sets (`AdFinLac`), and non-admissible (`SubLac`) sets, including monotonicity, finite-union and full affine closure, boundedness, countability, and failure on uncountable sets, open intervals, and sets dense in an open interval.

**Literature-linked results**

- *theorem, close match* — Proved results on planar directional maximal operators, lacunary direction sets, m-adic and Perron trees, and Kakeya blow constructions in DirectionalMaximal.FiniteOrderLacunary (Parameterized Finite-Order Lacunary Sets in). (15 declarations; Nagel, Stein & Wainger 1978; Strömberg 1978; Bateman 2009)
- *theorem, close match* — Proved results on planar directional maximal operators, lacunary direction sets, m-adic and Perron trees, and Kakeya blow constructions in DirectionalMaximal.FiniteOrderLacunary (Parameterized Finite-Order Lacunary Sets in). (15 declarations; Nagel, Stein & Wainger 1978; Strömberg 1978; Bateman 2009)
- *theorem, close match* — Proved results on planar directional maximal operators, lacunary direction sets, m-adic and Perron trees, and Kakeya blow constructions in DirectionalMaximal.FiniteOrderLacunary (Parameterized Finite-Order Lacunary Sets in). (15 declarations; Nagel, Stein & Wainger 1978; Strömberg 1978; Bateman 2009)
- *theorem, close match* — Proved results on planar directional maximal operators, lacunary direction sets, m-adic and Perron trees, and Kakeya blow constructions in DirectionalMaximal.FiniteOrderLacunary (Parameterized Finite-Order Lacunary Sets in). (11 declarations; Nagel, Stein & Wainger 1978; Strömberg 1978; Bateman 2009)

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1230-8), *Modern Fourier Analysis*; [Nagel, Stein & Wainger 1978](https://doi.org/10.1073/pnas.75.3.1060), *Differentiation in lacunary directions*; [Strömberg 1978](https://doi.org/10.2307/1971122), *Maximal Functions Associated to Rectangles with Uniformly Distributed Directions*; [Bateman 2009](https://doi.org/10.1215/00127094-2009-006), *Kakeya sets and directional maximal operators in the plane*


### Lacunary Sequences, Finite-Order Lacunary Sets, and Finitely Lacunary Sets

`PaperLib.Analysis.DirectionalMaximal.Lacunary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DirectionalMaximal/Lacunary.lean) · 23 public theorems · 8 definitions · 1,493 lines

This module develops lacunary sequences, lacunary sets of finite order, and finitely lacunary sets of real directions/slopes: concrete examples, monotonicity and closure properties, boundedness, the obstruction showing that no nonempty open interval is finitely lacunary, stability of finite lacunarity under the slope-to-angle map `slopeToAngle`, and unconditional `L^p(ℝ²)` boundedness (`1 < p < ∞`) for singleton and finite sets of directions.

**Main declarations**

- `MeasureTheory.IsLacunarySeq`, `MeasureTheory.IsLacunaryOfOrder`, `MeasureTheory.IsFinitelyLacunary`: lacunary sequences, lacunary sets of order `n`, and finitely lacunary sets in `ℝ`.
- `MeasureTheory.isLacunarySeq_geom_half`, `MeasureTheory.isLacunarySeq_inv_factorial`: canonical lacunary sequence examples.
- `MeasureTheory.isFinitelyLacunary_bounded`: every finitely lacunary subset of `ℝ` is bounded.
- `MeasureTheory.not_isFinitelyLacunary_Ioo`: no nonempty open interval `(a, b)` is finitely lacunary.
- `MeasureTheory.IsFinitelyLacunary.image_slopeToAngle`: the image of a finitely lacunary slope set under `slopeToAngle` is finitely lacunary.
- `MeasureTheory.not_isFinitelyLacunary_two_pow_and_image_slopeToAngle`: sharpness example showing that `{2 ^ k : k ∈ ℕ}` is not finitely lacunary whereas its angle image under `slopeToAngle` is.
- `MeasureTheory.isDirectionalMaximalAngleBounded_singleton`, `MeasureTheory.isDirectionalMaximalAngleBounded_of_finite`, `MeasureTheory.not_hasKakeyaBlowAngle_of_finite`, `MeasureTheory.isDirectionalMaximalBounded_of_finite_slopes`, `MeasureTheory.not_isDirectionalMaximalAngleBounded_singleton_one`: unconditional `L^p(ℝ²)` boundedness (`1 < p < ∞`) for finite direction sets and failure at `p = 1`.

**Literature-linked results**

- *theorem, close match* — Proved results on planar directional maximal operators, lacunary direction sets, m-adic and Perron trees, and Kakeya blow constructions in DirectionalMaximal.Lacunary (Lacunary Sequences, Finite-Order Lacunary Sets, and Finitely Lacunary Sets). (15 declarations; Nagel, Stein & Wainger 1978; Strömberg 1978; Bateman 2009)
- *theorem, close match* — Proved results on planar directional maximal operators, lacunary direction sets, m-adic and Perron trees, and Kakeya blow constructions in DirectionalMaximal.Lacunary (Lacunary Sequences, Finite-Order Lacunary Sets, and Finitely Lacunary Sets). (8 declarations; Nagel, Stein & Wainger 1978; Strömberg 1978; Bateman 2009)

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1230-8), *Modern Fourier Analysis*; [Nagel, Stein & Wainger 1978](https://doi.org/10.1073/pnas.75.3.1060), *Differentiation in lacunary directions*; [Strömberg 1978](https://doi.org/10.2307/1971122), *Maximal Functions Associated to Rectangles with Uniformly Distributed Directions*; [Bateman 2009](https://doi.org/10.1215/00127094-2009-006), *Kakeya sets and directional maximal operators in the plane*


### Line Maximal Operators, Centered Directional Maximal Operators, and Kakeya-Type Sets

`PaperLib.Analysis.DirectionalMaximal.LineMaximal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DirectionalMaximal/LineMaximal.lean) · 75 public theorems · 12 definitions · 1,129 lines

This module extends `PaperLib.Analysis.DirectionalMaximal.Defs` with rectangle geometry (`length`, `width`, `slopeVec`, `translate`, `reach`, and chord containment), the slope-based line maximal operator `lineMaximalOp`, the centered directional maximal operator `centeredDirectionalMaximalOp` with Borel measurability and `L^p` equivalence to the uncentered operator, and Kakeya-type sets `AdmitsKakeyaTypeSets` together with `L^p` unboundedness (`1 ≤ p < ∞`) for all three maximal operators.

**Main declarations**

- `MeasureTheory.PlanarRect.length`, `MeasureTheory.PlanarRect.width`, `MeasureTheory.PlanarRect.slopeVec`, `MeasureTheory.PlanarRect.translate`, `MeasureTheory.PlanarRect.reach`, `MeasureTheory.PlanarRect.chord_subset_toSet_of_mem_reach`, `MeasureTheory.PlanarRect.slopeChord_subset_toSet_of_mem_reach`: geometric extensions and chord containment on `PlanarRect`.
- `MeasureTheory.lineMaximalOp`, `MeasureTheory.lineMaximalOp_eq_iSup_dirVec`, `MeasureTheory.isOpen_lt_lineMaximalOp_indicator_of_isOpen`: slope-parameterized line maximal operator, unit-speed equivalence, and openness of strict superlevel sets on open indicators.
- `MeasureTheory.centeredDirectionalMaximalOp`, `MeasureTheory.isOpen_lt_centeredDirectionalMaximalOp`, `MeasureTheory.measurable_centeredDirectionalMaximalOp`, `MeasureTheory.centeredDirectionalMaximalOp_le_directionalMaximalOp`, `MeasureTheory.directionalMaximalOp_le_four_mul_centeredDirectionalMaximalOp`: centered directional maximal operator, measurability, and pointwise equivalence.
- `MeasureTheory.lineMaximalLpNorm`, `MeasureTheory.IsLineMaximalBounded`, `MeasureTheory.centeredDirectionalMaximalLpNorm`, `MeasureTheory.IsCenteredDirectionalMaximalBounded`, `MeasureTheory.centeredDirectionalMaximalLpNorm_le_directionalMaximalLpNorm`, `MeasureTheory.directionalMaximalLpNorm_le_four_mul_centeredDirectionalMaximalLpNorm`, `MeasureTheory.isCenteredDirectionalMaximalBounded_iff`: `L^p` norms and boundedness equivalence.
- `MeasureTheory.AdmitsKakeyaTypeSets`, `MeasureTheory.lineMaximalOp_indicator_reach_ge`, `MeasureTheory.centeredDirectionalMaximalOp_indicator_reach_ge`, `MeasureTheory.directionalMaximalOp_indicator_reach_ge`, `MeasureTheory.AdmitsKakeyaTypeSets.not_isLineMaximalBounded`, `MeasureTheory.AdmitsKakeyaTypeSets.not_isCenteredDirectionalMaximalBounded`, `MeasureTheory.AdmitsKakeyaTypeSets.not_isDirectionalMaximalBounded`: Kakeya-type sets and `L^p` unboundedness (`1 ≤ p < ∞`).

**Literature-linked results**

- *theorem, close match* — Proved results on planar directional maximal operators, lacunary direction sets, m-adic and Perron trees, and Kakeya blow constructions in DirectionalMaximal.LineMaximal (Line Maximal Operators, Centered Directional Maximal Operators, and Kakeya-Type Sets). (15 declarations; Nagel, Stein & Wainger 1978; Strömberg 1978; Bateman 2009)
- *theorem, close match* — Proved results on planar directional maximal operators, lacunary direction sets, m-adic and Perron trees, and Kakeya blow constructions in DirectionalMaximal.LineMaximal (Line Maximal Operators, Centered Directional Maximal Operators, and Kakeya-Type Sets). (15 declarations; Nagel, Stein & Wainger 1978; Strömberg 1978; Bateman 2009)
- *theorem, close match* — Proved results on planar directional maximal operators, lacunary direction sets, m-adic and Perron trees, and Kakeya blow constructions in DirectionalMaximal.LineMaximal (Line Maximal Operators, Centered Directional Maximal Operators, and Kakeya-Type Sets). (15 declarations; Nagel, Stein & Wainger 1978; Strömberg 1978; Bateman 2009)
- *theorem, close match* — Proved results on planar directional maximal operators, lacunary direction sets, m-adic and Perron trees, and Kakeya blow constructions in DirectionalMaximal.LineMaximal (Line Maximal Operators, Centered Directional Maximal Operators, and Kakeya-Type Sets). (15 declarations; Nagel, Stein & Wainger 1978; Strömberg 1978; Bateman 2009)
- *theorem, close match* — Proved results on planar directional maximal operators, lacunary direction sets, m-adic and Perron trees, and Kakeya blow constructions in DirectionalMaximal.LineMaximal (Line Maximal Operators, Centered Directional Maximal Operators, and Kakeya-Type Sets). (15 declarations; Nagel, Stein & Wainger 1978; Strömberg 1978; Bateman 2009)

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1230-8), *Modern Fourier Analysis*; [Nagel, Stein & Wainger 1978](https://doi.org/10.1073/pnas.75.3.1060), *Differentiation in lacunary directions*; [Strömberg 1978](https://doi.org/10.2307/1971122), *Maximal Functions Associated to Rectangles with Uniformly Distributed Directions*; [Bateman 2009](https://doi.org/10.1215/00127094-2009-006), *Kakeya sets and directional maximal operators in the plane*


### $M$-adic Interval Trees, Digit Rays, and Nested $M$-adic Partitions

`PaperLib.Analysis.DirectionalMaximal.MAdicTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DirectionalMaximal/MAdicTree.lean) · 121 public theorems · 20 definitions · 1,439 lines

Flags: 1 formalization caveat

This module develops base-$M$ ($M \ge 2$) interval geometry on $[0, 1]$, the correspondence between infinite digit rays `ℕ → Fin M` and points in $[0, 1]$, descriptive-tree encodings `setMAdicTree` and bounded affine rescalings `setBoundedMAdicTree`, and concrete nested $M$-adic interval partitions `NestedMAdicPartition` together with their compressed descriptive trees.

**Main declarations**

- `MeasureTheory.mAdicIndex`, `MeasureTheory.mAdicLeft`, `MeasureTheory.mAdicRight`, `MeasureTheory.mAdicInterval`: base-$M$ digit indices and closed $M$-adic subintervals of `[0, 1]`, with endpoint, prefix-nesting, and interior-disjointness API.
- `MeasureTheory.mAdicRayToPoint`, `MeasureTheory.pointToMAdicRay`: continuous surjection from `ℕ → Fin M` to `[0, 1]` and its canonical right-converging section on `[0, 1)` (extended constantly by `M - 1` at `1`), together with finitary termination on $M$-adic rationals in `[0, 1)`.
- `MeasureTheory.setMAdicTree`, `MeasureTheory.mAdicAffineMap`, `MeasureTheory.setBoundedMAdicTree`, `MeasureTheory.stickyIsoSetBoundedMAdicTree`: descriptive tree $\mathcal{T}(E; M)$ of a subset `E ⊆ ℝ`, residual subtree correspondence under `Set.Ico`, affine rescaling onto $[\ell M^r, (\ell + 1) M^r]$, and `Descriptive.Tree.StickyIso` invariance.
- `MeasureTheory.MAdicInterval`, `MeasureTheory.NestedMAdicPartition`, `MeasureTheory.NestedMAdicPartition.compressedTree`: concrete $M$-adic interval carrier, nested partitions of `[0, 1]` with vanishing diameters (witnessed by `NestedMAdicPartition.uniform`), and compressed partition trees on `MAdicInterval M`.

**Literature-linked results**

- *theorem, close match* — Proved results on planar directional maximal operators, lacunary direction sets, m-adic and Perron trees, and Kakeya blow constructions in DirectionalMaximal.MAdicTree (adic Interval Trees, Digit Rays, and Nested -adic Partitions). (15 declarations; Bateman 2009; Córdoba 1977; Strömberg 1978)
- *theorem, close match* — Proved results on planar directional maximal operators, lacunary direction sets, m-adic and Perron trees, and Kakeya blow constructions in DirectionalMaximal.MAdicTree (adic Interval Trees, Digit Rays, and Nested -adic Partitions). (15 declarations; Bateman 2009; Córdoba 1977; Strömberg 1978)
- *theorem, close match* — Proved results on planar directional maximal operators, lacunary direction sets, m-adic and Perron trees, and Kakeya blow constructions in DirectionalMaximal.MAdicTree (adic Interval Trees, Digit Rays, and Nested -adic Partitions). (15 declarations; Bateman 2009; Córdoba 1977; Strömberg 1978)
- *theorem, close match* — Proved results on planar directional maximal operators, lacunary direction sets, m-adic and Perron trees, and Kakeya blow constructions in DirectionalMaximal.MAdicTree (adic Interval Trees, Digit Rays, and Nested -adic Partitions). (15 declarations; Bateman 2009; Córdoba 1977; Strömberg 1978)
- *theorem, close match* — Proved results on planar directional maximal operators, lacunary direction sets, m-adic and Perron trees, and Kakeya blow constructions in DirectionalMaximal.MAdicTree (adic Interval Trees, Digit Rays, and Nested -adic Partitions). (15 declarations; Bateman 2009; Córdoba 1977; Strömberg 1978)
- *theorem, close match* — Proved results on planar directional maximal operators, lacunary direction sets, m-adic and Perron trees, and Kakeya blow constructions in DirectionalMaximal.MAdicTree (adic Interval Trees, Digit Rays, and Nested -adic Partitions). (15 declarations; Bateman 2009; Córdoba 1977; Strömberg 1978)
- *theorem, close match* — Proved results on planar directional maximal operators, lacunary direction sets, m-adic and Perron trees, and Kakeya blow constructions in DirectionalMaximal.MAdicTree (adic Interval Trees, Digit Rays, and Nested -adic Partitions). (15 declarations; Bateman 2009; Córdoba 1977; Strömberg 1978)
- *theorem, close match* — Proved results on planar directional maximal operators, lacunary direction sets, m-adic and Perron trees, and Kakeya blow constructions in DirectionalMaximal.MAdicTree (adic Interval Trees, Digit Rays, and Nested -adic Partitions). (15 declarations; Bateman 2009; Córdoba 1977; Strömberg 1978)
- … 1 more in `data/results.jsonl.gz`

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1230-8), *Modern Fourier Analysis*; [Bateman 2009](https://doi.org/10.1215/00127094-2009-006), *Kakeya sets and directional maximal operators in the plane*; [Córdoba 1977](https://doi.org/10.2307/2374006), *The Kakeya Maximal Function and the Spherical Summation Multipliers*; [Strömberg 1978](https://doi.org/10.2307/1971122), *Maximal Functions Associated to Rectangles with Uniformly Distributed Directions*


### Monotonicity and Union Stability of Normed-Space Directional Maximal $L^p$ Norms

`PaperLib.Analysis.DirectionalMaximal.NormedLpBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DirectionalMaximal/NormedLpBounds.lean) · 9 public theorems · 0 definitions · 1,225 lines

This module establishes $L^p(\\mathbb{R}^2; F)$ operator-norm monotonicity with respect to the angle or slope set for `p < ∞` (`lineMaximalAngleLpNormOn_mono`, `lineMaximalLpNormOn_mono_slopes`) as well as finite-union stability of $L^p(\\mathbb{R}^2; F)$ boundedness for line, centered, and uncentered directional maximal operators across all exponents `p : ℝ≥0∞`.

**Public declarations** (extracted from source; the module docstring lists none)

`lineMaximalAngleLpNormOn_mono`, `lineMaximalLpNormOn_mono_slopes`, `isLineMaximalAngleBoundedOn_union`, `isLineMaximalBoundedOn_union`, `isDirectionalMaximalAngleBoundedOn_union`, `isDirectionalMaximalBoundedOn_union`, `isCenteredDirectionalMaximalBoundedOn_union`

**Literature-linked results**

- *theorem, close match* — Proved results on planar directional maximal operators, lacunary direction sets, m-adic and Perron trees, and Kakeya blow constructions in DirectionalMaximal.NormedLpBounds (Monotonicity and Union Stability of Normed-Space Directional Maximal Norms). (9 declarations; Nagel, Stein & Wainger 1978; Strömberg 1978; Bateman 2009)

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1230-8), *Modern Fourier Analysis*; [Nagel, Stein & Wainger 1978](https://doi.org/10.1073/pnas.75.3.1060), *Differentiation in lacunary directions*; [Strömberg 1978](https://doi.org/10.2307/1971122), *Maximal Functions Associated to Rectangles with Uniformly Distributed Directions*; [Bateman 2009](https://doi.org/10.1215/00127094-2009-006), *Kakeya sets and directional maximal operators in the plane*


### Normed-Space Directional and Line Maximal Operators

`PaperLib.Analysis.DirectionalMaximal.NormedOperators` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DirectionalMaximal/NormedOperators.lean) · 92 public theorems · 13 definitions · 823 lines

This module defines normed-space (`F`-valued, for `[NormedAddCommGroup F]`) versions of the uncentered angle-based and slope-based directional maximal operators, the angle-based line maximal operator, and their $L^p(\\mathbb{R}^2; F)$ operator norms and boundedness predicates, extending `PaperLib.Analysis.DirectionalMaximal.Defs` and `PaperLib.Analysis.DirectionalMaximal.LineMaximal`.

**Public declarations** (extracted from source; the module docstring lists none)

`directionalMaximalAngleOpOn`, `directionalMaximalOpOn`, `lineMaximalAngleOp`, `isOpen_lt_directionalMaximalAngleOpOn`, `measurable_directionalMaximalAngleOpOn`, `isOpen_lt_directionalMaximalOpOn`, `measurable_directionalMaximalOpOn`, `centeredDirectionalMaximalOp_le_directionalMaximalOpOn`, `directionalMaximalOpOn_le_four_mul_centeredDirectionalMaximalOp`, `lineMaximalLpNormOn`, `IsLineMaximalBoundedOn`, `centeredDirectionalMaximalLpNormOn`, `IsCenteredDirectionalMaximalBoundedOn`, `directionalMaximalLpNormOn`, `IsDirectionalMaximalBoundedOn`, `directionalMaximalAngleLpNormOn`, `IsDirectionalMaximalAngleBoundedOn`, `lineMaximalAngleLpNormOn`, `IsLineMaximalAngleBoundedOn`, `centeredDirectionalMaximalLpNormOn_le_directionalMaximalLpNormOn`, `directionalMaximalLpNormOn_le_four_mul_centeredDirectionalMaximalLpNormOn`, `isCenteredDirectionalMaximalBoundedOn_iff`, `lineMaximalLpNormOn_eq_real`, `isLineMaximalBoundedOn_iff_real`, `centeredDirectionalMaximalLpNormOn_eq_real`, `isCenteredDirectionalMaximalBoundedOn_iff_real`, `directionalMaximalLpNormOn_eq_real`, `isDirectionalMaximalBoundedOn_iff_real`, `directionalMaximalAngleLpNormOn_eq_real`, `isDirectionalMaximalAngleBoundedOn_iff_real`, `lineMaximalAngleLpNormOn_eq_real`, `isLineMaximalAngleBoundedOn_iff_real`, `AdmitsKakeyaTypeSets.not_isLineMaximalBoundedOn`, `AdmitsKakeyaTypeSets.not_isCenteredDirectionalMaximalBoundedOn`, `AdmitsKakeyaTypeSets.not_isDirectionalMaximalBoundedOn`

**Literature-linked results**

- *theorem, close match* — Proved results on planar directional maximal operators, lacunary direction sets, m-adic and Perron trees, and Kakeya blow constructions in DirectionalMaximal.NormedOperators (Normed-Space Directional and Line Maximal Operators). (15 declarations; Nagel, Stein & Wainger 1978; Strömberg 1978; Bateman 2009)
- *theorem, close match* — Proved results on planar directional maximal operators, lacunary direction sets, m-adic and Perron trees, and Kakeya blow constructions in DirectionalMaximal.NormedOperators (Normed-Space Directional and Line Maximal Operators). (15 declarations; Nagel, Stein & Wainger 1978; Strömberg 1978; Bateman 2009)
- *theorem, close match* — Proved results on planar directional maximal operators, lacunary direction sets, m-adic and Perron trees, and Kakeya blow constructions in DirectionalMaximal.NormedOperators (Normed-Space Directional and Line Maximal Operators). (15 declarations; Nagel, Stein & Wainger 1978; Strömberg 1978; Bateman 2009)
- *theorem, close match* — Proved results on planar directional maximal operators, lacunary direction sets, m-adic and Perron trees, and Kakeya blow constructions in DirectionalMaximal.NormedOperators (Normed-Space Directional and Line Maximal Operators). (15 declarations; Nagel, Stein & Wainger 1978; Strömberg 1978; Bateman 2009)
- *theorem, close match* — Proved results on planar directional maximal operators, lacunary direction sets, m-adic and Perron trees, and Kakeya blow constructions in DirectionalMaximal.NormedOperators (Normed-Space Directional and Line Maximal Operators). (15 declarations; Nagel, Stein & Wainger 1978; Strömberg 1978; Bateman 2009)
- *theorem, close match* — Proved results on planar directional maximal operators, lacunary direction sets, m-adic and Perron trees, and Kakeya blow constructions in DirectionalMaximal.NormedOperators (Normed-Space Directional and Line Maximal Operators). (15 declarations; Nagel, Stein & Wainger 1978; Strömberg 1978; Bateman 2009)
- *theorem, close match* — Proved results on planar directional maximal operators, lacunary direction sets, m-adic and Perron trees, and Kakeya blow constructions in DirectionalMaximal.NormedOperators (Normed-Space Directional and Line Maximal Operators). (2 declarations; Nagel, Stein & Wainger 1978; Strömberg 1978; Bateman 2009)

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1230-8), *Modern Fourier Analysis*; [Nagel, Stein & Wainger 1978](https://doi.org/10.1073/pnas.75.3.1060), *Differentiation in lacunary directions*; [Strömberg 1978](https://doi.org/10.2307/1971122), *Maximal Functions Associated to Rectangles with Uniformly Distributed Directions*; [Bateman 2009](https://doi.org/10.1215/00127094-2009-006), *Kakeya sets and directional maximal operators in the plane*


### Perron Factors and Perron Capacity

`PaperLib.Analysis.DirectionalMaximal.PerronCapacity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DirectionalMaximal/PerronCapacity.lean) · 36 public theorems · 5 definitions · 991 lines

Flags: 1 formalization caveat

This module develops the Perron factor of a finite set of real slopes, the asymptotic Perron capacity of an arbitrary set of slopes `Ω ⊆ ℝ`, its affine invariance, the arithmetic-progression characterization of minimal Perron factor `2`, quantitative stability under small perturbations of homogeneous sets, and concrete benchmark computations on `ℕ⁺` and the geometric sequence `{2⁻ⁿ : n ∈ ℕ}`.

**Main declarations**

- `MeasureTheory.perronFactor`: the Perron factor of a finite set `U : Finset ℝ`, taking values in `[2, ∞)` in `ℝ≥0∞`, together with `perronFactor_def`, `two_le_perronFactor`, `perronFactor_lt_top`, `perronFactor_eq_iSup`, `ofReal_ratio_le_perronFactor`, `perronFactor_le_ofReal_iff`, `perronFactor_le_of_strictMono`, and affine invariance `perronFactor_image_affine`.
- `MeasureTheory.perronLevelInf`, `MeasureTheory.perronCapacity`: the level-`N` infimum over `2 ^ N`-element subsets of `Ω` and its `liminf` as `N → ∞`, with monotonicity (`perronLevelInf_antitone`, `perronCapacity_antitone`), finiteness divergence (`perronCapacity_eq_top_of_finite`), affine invariance (`perronLevelInf_image_affine`, `perronCapacity_image_affine`), upper-bound criteria (`perronCapacity_le_of_eventually_exists`, `perronCapacity_le_of_forall_pos_exists`), and witness extraction (`exists_strictMono_perronFactor_lt_two_mul`).
- `MeasureTheory.perronFactor_eq_two_iff`: characterization of nonempty finite sets with Perron factor `2` as arithmetic progressions.
- `MeasureTheory.homogeneousSet`, `MeasureTheory.perturbedHomogeneousSet`: homogeneous sets `{k * a | 1 ≤ k ≤ 2 ^ N}` and multiplicative perturbations `{(1 + ε x) * x | x ∈ H}`, with cardinality and Perron-factor estimates (`card_homogeneousSet`, `perronFactor_homogeneousSet`, `card_perturbedHomogeneousSet`, `perronFactor_perturbedHomogeneousSet_le_six`).
- `MeasureTheory.perronCapacity_natCast_eq_two`, `MeasureTheory.perronCapacity_geom_half_eq_top`: concrete benchmark witnesses achieving `2` and `⊤` respectively.

**Literature-linked results**

- *theorem, close match* — Proved results on planar directional maximal operators, lacunary direction sets, m-adic and Perron trees, and Kakeya blow constructions in DirectionalMaximal.PerronCapacity (Perron Factors and Perron Capacity). (15 declarations; Bateman 2009; Córdoba 1977; Strömberg 1978)
- *theorem, close match* — Proved results on planar directional maximal operators, lacunary direction sets, m-adic and Perron trees, and Kakeya blow constructions in DirectionalMaximal.PerronCapacity (Perron Factors and Perron Capacity). (15 declarations; Bateman 2009; Córdoba 1977; Strömberg 1978)
- *theorem, close match* — Proved results on planar directional maximal operators, lacunary direction sets, m-adic and Perron trees, and Kakeya blow constructions in DirectionalMaximal.PerronCapacity (Perron Factors and Perron Capacity). (6 declarations; Bateman 2009; Córdoba 1977; Strömberg 1978)

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1230-8), *Modern Fourier Analysis*; [Bateman 2009](https://doi.org/10.1215/00127094-2009-006), *Kakeya sets and directional maximal operators in the plane*; [Córdoba 1977](https://doi.org/10.2307/2374006), *The Kakeya Maximal Function and the Spherical Summation Multipliers*; [Strömberg 1978](https://doi.org/10.2307/1971122), *Maximal Functions Associated to Rectangles with Uniformly Distributed Directions*


### Planar Rotation Invariance and Quadrant Reduction for Directional Maximal Operators

`PaperLib.Analysis.DirectionalMaximal.RotationInvariance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DirectionalMaximal/RotationInvariance.lean) · 33 public theorems · 4 definitions · 930 lines

This module establishes planar rotation invariance of directional and line maximal operators, finite-union stability and rotation invariance of `AdmitsKakeyaTypeSets`, and the four-sector decomposition reducing an arbitrary planar slope set `Ω ⊆ ℝ` to four subsets of `[0, 1]`.

**Main declarations**

- `MeasureTheory.rotPlanar`: counterclockwise rotation of `EuclideanSpace ℝ (Fin 2)` by angle `φ` as a linear isometry equivalence.
- `MeasureTheory.PlanarRect.rotate`: rotation of a `PlanarRect` by angle `φ`.
- `MeasureTheory.lineMaximalAngleLpNormOn_translate`, `MeasureTheory.isLineMaximalAngleBoundedOn_translate`, `MeasureTheory.directionalMaximalAngleLpNormOn_translate`, `MeasureTheory.isDirectionalMaximalAngleBoundedOn_translate`: invariance of directional and line maximal $L^p(\mathbb{R}^2; F)$ operator norms and boundedness under angular shifts.
- `MeasureTheory.AdmitsKakeyaTypeSets.mono`, `MeasureTheory.admitsKakeyaTypeSets_union`, `MeasureTheory.admitsKakeyaTypeSets_translate_angles`: monotonicity, finite-union stability, and angular-shift invariance of `AdmitsKakeyaTypeSets`.
- `MeasureTheory.quadrantAngleSector`, `MeasureTheory.quadrantNormalizedSlopes`, `MeasureTheory.quadrantNormalizedSlopes_subset_Icc`, `MeasureTheory.isLineMaximalBoundedOn_iff_forall_quadrant`, `MeasureTheory.isCenteredDirectionalMaximalBoundedOn_iff_forall_quadrant`, `MeasureTheory.admitsKakeyaTypeSets_iff_exists_quadrant`: four-quadrant normalization reducing arbitrary slope sets `Ω ⊆ ℝ` to subsets of `[0, 1]`.

**Literature-linked results**

- *theorem, close match* — Proved results on planar directional maximal operators, lacunary direction sets, m-adic and Perron trees, and Kakeya blow constructions in DirectionalMaximal.RotationInvariance (Planar Rotation Invariance and Quadrant Reduction for Directional Maximal Operators). (15 declarations; Nagel, Stein & Wainger 1978; Strömberg 1978; Bateman 2009)
- *theorem, close match* — Proved results on planar directional maximal operators, lacunary direction sets, m-adic and Perron trees, and Kakeya blow constructions in DirectionalMaximal.RotationInvariance (Planar Rotation Invariance and Quadrant Reduction for Directional Maximal Operators). (15 declarations; Nagel, Stein & Wainger 1978; Strömberg 1978; Bateman 2009)
- *theorem, close match* — Proved results on planar directional maximal operators, lacunary direction sets, m-adic and Perron trees, and Kakeya blow constructions in DirectionalMaximal.RotationInvariance (Planar Rotation Invariance and Quadrant Reduction for Directional Maximal Operators). (3 declarations; Nagel, Stein & Wainger 1978; Strömberg 1978; Bateman 2009)

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1230-8), *Modern Fourier Analysis*; [Nagel, Stein & Wainger 1978](https://doi.org/10.1073/pnas.75.3.1060), *Differentiation in lacunary directions*; [Strömberg 1978](https://doi.org/10.2307/1971122), *Maximal Functions Associated to Rectangles with Uniformly Distributed Directions*; [Bateman 2009](https://doi.org/10.1215/00127094-2009-006), *Kakeya sets and directional maximal operators in the plane*


