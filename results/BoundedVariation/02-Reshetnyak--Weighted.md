# Bounded Variation — Reshetnyak – Weighted

Area `PaperLib.Analysis.BoundedVariation` of DeepMind's PaperLib: 115 modules, 3,129 public theorems, 510 definitions. This file is part 2 of 2 (22 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Reshetnyak` | 19 | Reshetnyak Lower Semicontinuity and Strict-Convergence Continuity |
| `SquareDetour` | 24 | 2D Axis-Aligned Square-Complement Detours |
| `SteinerProjection/AtomicDerivative` | 2 | One-Dimensional Finite-Atomic-Derivative Structure and Countable `C¹`-Dense Test Functions |
| `SteinerProjection/Coarea` | 24 | Rectifiable Coarea on Reduced Boundaries, Good Steiner Directions, and Null Cylinders |
| `SteinerProjection/VolpertSlicing` | 4 | Vol'pert One-Dimensional Reduced-Boundary Slicing |
| `ThreePartDecomposition` | 5 | Three-Part Function Decomposition on `(a, b)` for One-Dimensional BV Functions |
| `TruncationLebesgue` | 74 | Lebesgue Decomposition of BV Truncations and Stampacchia Vanishing |
| `TwoValued/HigherOrder` | 8 | Higher-Order Modica--Mortola Compactness and Witnesses |
| `TwoValued/ModicaMortola` | 54 | First-Order Modica--Mortola Estimate and Compactness |
| `TwoValued/PhaseDichotomy` | 24 | Higher-Order Modica--Mortola Phase Dichotomy and Transition Cost |
| `TwoValued/Structure` | 32 | Structure and Jump Set of Two-Valued BV Functions |
| `VariableWiener/Basic` | 56 | Variable-Exponent Wiener Bounded Variation (`WBV_{p(·)}`) |
| `VariableWiener/Norm` | 52 | Luxemburg Norm and Banach Space Structure on Variable-Exponent Wiener Spaces |
| `VariableWiener/Pathologies` | 8 | Pathologies and Embeddings of Variable-Exponent Wiener Spaces |
| `VariableWiener/Regularity` | 9 | Variable-Exponent Wiener Bounded Variation: Exponent Bounds, Regularity, and Selection |
| `VariableWiener/SchauderTent` | 23 | Dyadic Faber–Schauder Tent Series and Log-Hölder Increment Bounds in `WBV_{p(·)}` |
| `VariableWiener/Subspaces` | 2 | Closed `c₀` Subspaces in `WBV_{p(·)}[a, b]` |
| `VariableWiener/TaggedBV` | 70 | Herda Two-Variable Modular and Castillo–Merentes–Rafeiro Tagged Bounded Variation |
| `VectorInterval/Basic` | 114 | Vector-Valued Distributional BV Space on Open Intervals |
| `VectorInterval/Compactness` | 31 | Weak-$*$ Sequential Compactness and Strict Topology in `VectorIntervalBV` |
| `WatermanShiba/Basic` | 47 | Waterman--Shiba Spaces of Bounded Generalized Variation |
| `Weighted` | 46 | Weighted Total Variation and Weighted Perimeter by Duality |

### Reshetnyak Lower Semicontinuity and Strict-Convergence Continuity

`PaperLib.Analysis.BoundedVariation.Reshetnyak` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BoundedVariation/Reshetnyak.lean) · 19 public theorems · 3 definitions · 967 lines

This module establishes Reshetnyak lower semicontinuity of `MeasureTheory.directionalVariation` under local `L¹` convergence, Reshetnyak continuity under strict perimeter convergence (both against bounded continuous functions on `E × E` and uniformly on compact sets and the unit sphere), and the oscillating-rectangle sharpness witness `MeasureTheory.thinRect` on `EuclideanSpace ℝ (Fin 2)`.

**Main declarations**

- `MeasureTheory.directionalVariation_le_liminf`, `MeasureTheory.directionalVariation_indicator_le_liminf`: Reshetnyak lower semicontinuity under `L¹_loc` convergence of functions and sets of locally finite perimeter.
- `MeasureTheory.tendsto_integral_reducedBoundary_innerNormal_of_tendsto_perimeter`, `MeasureTheory.tendsto_integral_reducedBoundary_innerNormal_of_bounded_continuous`: Reshetnyak continuity under strict perimeter convergence against bounded continuous functions on `E × E`.
- `MeasureTheory.tendsto_toReal_directionalVariation_of_tendsto_perimeter`, `MeasureTheory.tendstoUniformlyOn_toReal_directionalVariation_of_tendsto_perimeter`, `MeasureTheory.tendstoUniformlyOn_sphere_toReal_directionalVariation_of_tendsto_perimeter`: pointwise and uniform Reshetnyak continuity of directional perimeter on compact subsets and the unit sphere.
- `MeasureTheory.rectBox`, `MeasureTheory.thinRect`, `MeasureTheory.directionalVariation_thinRect_e2`, `MeasureTheory.not_tendsto_directionalVariation_thinRect`, `MeasureTheory.exists_directionalVariation_pos_and_eq_zero`: oscillating-rectangle sharpness witness on `EuclideanSpace ℝ (Fin 2)` refuting continuity without strict perimeter convergence, together with `[Nontrivial]` non-vacuity and non-tautology witnesses.

**Sources**: [Ambrosio, Fusco & Pallara 2000](https://doi.org/10.1093/oso/9780198502456.001.0001), *Functions of Bounded Variation and Free Discontinuity Problems*; [Maggi 2012](https://doi.org/10.1017/cbo9781139108133), *Sets of Finite Perimeter and Geometric Variational Problems*; [Reshetnyak 1968](https://doi.org/10.1007/bf02196453), *Weak convergence of completely additive vector functions on a set*; [Goldluecke, Strekalovskiy & Cremers 2012](https://doi.org/10.1137/110823766), *The Natural Vectorial Total Variation Which Arises from Geometric Measure Theory*


### 2D Axis-Aligned Square-Complement Detours

`PaperLib.Analysis.BoundedVariation.SquareDetour` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BoundedVariation/SquareDetour.lean) · 24 public theorems · 3 definitions · 1,071 lines

This module develops planar avoidance of finite square families and compact sets of small `1`-dimensional Hausdorff measure inside an open axis-aligned square `Q = (x₀, x₀ + δ) × (y₀, y₀ + δ)` in `EuclideanSpace ℝ (Fin 2)`. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.Analysis.BoundedVariation.closedAxisSquare`: closed axis-aligned square `[a, a + s] × [b, b + s]` in `EuclideanSpace ℝ (Fin 2)`.
- `PaperLib.Analysis.BoundedVariation.openAxisSquare`: open axis-aligned square `(x₀, x₀ + δ) × (y₀, y₀ + δ)` in `EuclideanSpace ℝ (Fin 2)`.

**Main results**

- `PaperLib.Analysis.BoundedVariation.isClosed_closedAxisSquare`, `PaperLib.Analysis.BoundedVariation.isCompact_closedAxisSquare`, `PaperLib.Analysis.BoundedVariation.measurableSet_closedAxisSquare`, `PaperLib.Analysis.BoundedVariation.convex_closedAxisSquare`, `PaperLib.Analysis.BoundedVariation.volume_closedAxisSquare`: topological, convexity, measurability, and Lebesgue area properties of closed axis-aligned squares.
- `PaperLib.Analysis.BoundedVariation.isOpen_openAxisSquare`, `PaperLib.Analysis.BoundedVariation.measurableSet_openAxisSquare`, `PaperLib.Analysis.BoundedVariation.convex_openAxisSquare`, `PaperLib.Analysis.BoundedVariation.volume_openAxisSquare`: topological, convexity, measurability, and Lebesgue area properties of open axis-aligned squares.
- `PaperLib.Analysis.BoundedVariation.exists_pairwiseDisjoint_squares_covering`: merges any finite family of closed axis-aligned squares into pairwise disjoint closed axis-aligned squares without increasing the sum of side lengths.
- `PaperLib.Analysis.BoundedVariation.exists_curve_avoiding_disjoint_squares`: proves that removing pairwise disjoint closed axis-aligned squares of total side length `< δ / 4` from `openAxisSquare x₀ y₀ δ` leaves an open path-connected domain `D` in which any two points `x, y ∈ D` are joined by a curve of length at most `dist x y + 4 * ∑ j, s j + η`.
- `exists_open_pathConnected_avoiding_compact_of_hausdorffMeasure_le` (in `PaperLib.Analysis.BoundedVariation`): Hausdorff-1 cover and detour corollary for compact sets `K` with `μH[1] K < ENNReal.ofReal L` and `16 * L < δ`.
- `PaperLib.Analysis.BoundedVariation.not_isPathConnected_openAxisSquare_sdiff_wall`: barrier counterexample showing that without the small-measure condition, a compact horizontal segment disconnects `openAxisSquare 0 0 4`.

**Sources**: [Evans & Gariepy 2025](https://doi.org/10.1201/9781003583004), *Measure Theory and Fine Properties of Functions*; [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*


### One-Dimensional Finite-Atomic-Derivative Structure and Countable `C¹`-Dense Test Functions

`PaperLib.Analysis.BoundedVariation.SteinerProjection.AtomicDerivative` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BoundedVariation/SteinerProjection/AtomicDerivative.lean) · 2 public theorems · 2 definitions · 947 lines

This module supplies two self-contained one-dimensional analytical tools used in Vol'pert's reduced-boundary slicing theorem (`PaperLib.Analysis.BoundedVariation.SteinerProjection.VolpertSlicing`):

1. **One-dimensional finite-atomic-derivative structure theorem** (`MeasureTheory.reducedBoundary_and_outerNormal_of_atomic_deriv`): if a null-measurable set `A ⊆ ℝ` satisfies `∫ t in A, deriv ψ t = ∑ y ∈ S, ψ y * σ y` for all `ψ : 𝓓(⊤, ℝ)` with a finite set `S : Finset ℝ` and unit signs `σ y ∈ {-1, +1}`, then `perimeter volume ⊤ A = S.card`, `reducedBoundary volume ⊤ A = S`, `outerNormal volume ⊤ A y = σ y` for every `y ∈ S`, `A` is almost-everywhere constant (`0` or `1`) on every open interval disjoint from `S`, and the one-dimensional precise representative `preciseRepresentative volume (A.indicator 1)` jumps at each `y ∈ S` from `1` to `0` if `σ y = 1` and from `0` to `1` if `σ y = -1`, taking value `1/2` at `y`.
2. **Countable `C¹`-dense family of compactly supported smooth test functions on `ℝ`** (`MeasureTheory.exists_countable_c1_dense_testFunction_real`): a countable family `ψs : ι → 𝓓(⊤, ℝ)` (built from rational-coefficient polynomial antiderivatives multiplied by smooth cutoffs) that approximates every `φ : 𝓓(⊤, ℝ)` simultaneously in `C⁰` and `C¹` norms on a fixed compact interval `[-R, R]`.

**Main declarations**

- `MeasureTheory.reducedBoundary_and_outerNormal_of_atomic_deriv`,
- `MeasureTheory.exists_countable_c1_dense_testFunction_real`.

**Sources**: [Leoni 2017](https://doi.org/10.1090/gsm/181), *A First Course in Sobolev Spaces*; [Evans & Gariepy 2015](https://doi.org/10.1201/b18333), *Measure Theory and Fine Properties of Functions, Revised Edition*; [Ambrosio, Fusco & Pallara 2000](https://doi.org/10.1093/oso/9780198502456.001.0001), *Functions of Bounded Variation and Free Discontinuity Problems*; [Vol'pert 1967](https://doi.org/10.1070/sm1967v002n02abeh002340), *The Spaces BV and Quasilinear Equations*


### Rectifiable Coarea on Reduced Boundaries, Good Steiner Directions, and Null Cylinders

`PaperLib.Analysis.BoundedVariation.SteinerProjection.Coarea` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BoundedVariation/SteinerProjection/Coarea.lean) · 24 public theorems · 2 definitions · 1,256 lines

On a finite-dimensional real inner product space `E` with unit direction `e : E`, we establish the projection and slicing foundations for sets of finite perimeter:

1. **Rectifiable coarea on reduced boundaries**: computing the tangential coarea Jacobian of the orthogonal projection `(ℝ ∙ e)ᗮ.orthogonalProjectionOnto` along `TauCeti.reducedBoundary` to be `|⟪e, TauCeti.outerNormal volume ⊤ s x⟫|` almost everywhere, yielding `ℝ≥0∞`, `Measure.count`, and real/vector Bochner coarea formulas together with measurability of fiber integrals.
2. **Sphere Fubini selection of good directions**: defining `MeasureTheory.verticalReducedBoundary` and `MeasureTheory.goodSteinerDirections`, proving that almost every direction on the unit sphere has `μHE[n - 1]`-null vertical reduced boundary, and deriving countable-family selection inside arbitrary spherical caps.
3. **Null-cylinder characterization of the vertical reduced boundary** (Barchiesi–Cagnetti–Fusco): `μHE[n - 1] (verticalReducedBoundary s e ∩ π⁻¹(U)) = 0` holds if and only if `μHE[n - 1] (reducedBoundary s ∩ π⁻¹(V)) = 0` for every Lebesgue-null Borel subset `V ⊆ U`.
4. **Concrete two-dimensional witnesses**: verifying that every unit direction is good for a Euclidean ball and exhibiting a half-space in `EuclideanSpace ℝ (Fin 2)` with a non-good direction tangent to its boundary hyperplane.

**Main declarations**

- `MeasureTheory.ae_approxTangentialCojacobian_orthogonalProjection_reducedBoundary`, `MeasureTheory.aemeasurable_lintegral_count_reducedBoundary_lineSection`, `MeasureTheory.lintegral_mul_abs_inner_outerNormal_reducedBoundary`, `MeasureTheory.lintegral_mul_abs_inner_outerNormal_reducedBoundary_eq_count`, `MeasureTheory.lintegral_abs_inner_outerNormal_reducedBoundary_eq_count`, `MeasureTheory.integral_mul_abs_inner_outerNormal_reducedBoundary`, `MeasureTheory.integral_abs_inner_outerNormal_smul_reducedBoundary`.
- `MeasureTheory.verticalReducedBoundary`, `MeasureTheory.goodSteinerDirections`, `MeasureTheory.euclideanHausdorffMeasure_sphere_sdiff_goodSteinerDirections`, `MeasureTheory.exists_mem_ball_inter_sphere_forall_goodSteinerDirections`.
- `MeasureTheory.volume_image_orthogonalProjection_verticalReducedBoundary`, `MeasureTheory.euclideanHausdorffMeasure_verticalReducedBoundary_inter_preimage_eq_zero_iff`, `euclideanHausdorffMeasure_verticalReducedBoundary_inter_starProjection_eq_zero_iff`, `MeasureTheory.mem_goodSteinerDirections_iff_forall_null_preimage`.
- `MeasureTheory.mem_goodSteinerDirections_ball`, `MeasureTheory.not_mem_goodSteinerDirections_halfSpace_fin2`.

**Sources**: [Maggi 2012](https://doi.org/10.1017/cbo9781139108133), *Sets of Finite Perimeter and Geometric Variational Problems*; [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Federer 1996](https://doi.org/10.1007/978-3-642-62010-2), *Geometric Measure Theory*; [Chlebík, Cianchi & Fusco 2005](https://doi.org/10.4007/annals.2005.162.525), *The perimeter inequality under Steiner symmetrization: Cases of equality*; [Ambrosio, Fusco & Pallara 2000](https://doi.org/10.1093/oso/9780198502456.001.0001), *Functions of Bounded Variation and Free Discontinuity Problems*; [Vol'pert 1967](https://doi.org/10.1070/sm1967v002n02abeh002340), *The Spaces BV and Quasilinear Equations*


### Vol'pert One-Dimensional Reduced-Boundary Slicing

`PaperLib.Analysis.BoundedVariation.SteinerProjection.VolpertSlicing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BoundedVariation/SteinerProjection/VolpertSlicing.lean) · 4 public theorems · 0 definitions · 1,431 lines

This module proves Vol'pert's reduced-boundary slicing theorem (Ambrosio–Fusco–Pallara, Theorem 3.108) by combining the rectifiable coarea formula on reduced boundaries (`PaperLib.Analysis.BoundedVariation.SteinerProjection.Coarea`) with the one-dimensional finite-atomic-derivative structure theorem and countable `C¹`-dense test family (`PaperLib.Analysis.BoundedVariation.SteinerProjection.AtomicDerivative`):

1. **Vol'pert slicing of reduced boundaries** (`MeasureTheory.ae_volpert_slicing_reducedBoundary`, `MeasureTheory.ae_volpert_slicing_reducedBoundary_of_volume_lt_top`): for a null-measurable set `s ⊆ E` of finite perimeter and unit direction `e : E`, for almost every `x' ∈ (ℝ ∙ e)ᗮ`, the line section `s_{x'} = {t | (x' : E) + t • e ∈ s}` has finite one-dimensional perimeter with `reducedBoundary volume ⊤ s_{x'} = (reducedBoundary volume ⊤ s)_{x'}`, `⟪e, outerNormal volume ⊤ s (x' + y • e)⟫ ≠ 0`, `outerNormal volume ⊤ s_{x'} y = Real.sign ⟪e, outerNormal volume ⊤ s (x' + y • e)⟫`, matching ambient and sliced precise representatives off `(∂* s)_{x'}`, and matching one-sided jump limits at every `y ∈ (∂* s)_{x'}`.
2. **Borel good-slice set** (`MeasureTheory.exists_measurableSet_volpert_good_slices`): existence of a Borel measurable full-measure subset `G ⊆ {x' | 0 < volume s_{x'} ∧ volume s_{x'} < ⊤}` on which all Vol'pert slicing properties hold pointwise.
3. **Two-dimensional unit-disk witness** (`MeasureTheory.volpert_slicing_ball_fin2`).

**Main declarations**

- `MeasureTheory.ae_volpert_slicing_reducedBoundary`,
- `MeasureTheory.ae_volpert_slicing_reducedBoundary_of_volume_lt_top`,
- `MeasureTheory.exists_measurableSet_volpert_good_slices`,
- `MeasureTheory.volpert_slicing_ball_fin2`.

**Sources**: [Maggi 2012](https://doi.org/10.1017/cbo9781139108133), *Sets of Finite Perimeter and Geometric Variational Problems*; [Giusti 1984](https://doi.org/10.1007/978-1-4684-9486-0), *Minimal Surfaces and Functions of Bounded Variation*; [Vol'pert 1967](https://doi.org/10.1070/sm1967v002n02abeh002340), *The Spaces BV and Quasilinear Equations*; [Ambrosio, Fusco & Pallara 2000](https://doi.org/10.1093/oso/9780198502456.001.0001), *Functions of Bounded Variation and Free Discontinuity Problems*; [Chlebík, Cianchi & Fusco 2005](https://doi.org/10.4007/annals.2005.162.525), *The perimeter inequality under Steiner symmetrization: Cases of equality*


### Three-Part Function Decomposition on `(a, b)` for One-Dimensional BV Functions

`PaperLib.Analysis.BoundedVariation.ThreePartDecomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BoundedVariation/ThreePartDecomposition.lean) · 5 public theorems · 2 definitions · 818 lines

This module proves the canonical three-part function-level decomposition of a one-dimensional BV function `u ∈ BV(a, b)` (`TauCeti.MemBV volume ⟨Set.Ioo a b, isOpen_Ioo⟩ u`) into an absolutely continuous part `u_a`, a pure jump function `u_j`, and a continuous Cantor (singular continuous) part `u_c`, matching the Lebesgue–atomic decomposition of `derivSignedMeasure a b u`.

**Main declarations**

- `MeasureTheory.mapSignedMeasureIoo`, `MeasureTheory.comapSignedMeasureIoo_mapSignedMeasureIoo`, `MeasureTheory.variation_mapSignedMeasureIoo`: pushforward of a signed measure from `(a, b)` to `ℝ`.
- `MeasureTheory.pureJumpFunction`: cumulative pure jump function `x ↦ ∑' y : {y // y ∈ approxJumpSet a b u ∧ y ≤ x}, approxJump u y.1`.
- `MeasureTheory.exists_three_part_decomposition_Ioo`: for `a < b`, `u ∈ BV(a, b)`, and any right-continuous globally-BV representative `uR` of `u`, constructs `u_a`, `u_j`, `u_c` satisfying `u = u_a + u_j + u_c` a.e. on `(a, b)`, `uR = u_a + u_j + u_c` pointwise on `(a, b)`, `AbsolutelyContinuousOnInterval u_a a b` with `deriv u_a = (Du).rnDeriv (lebesgueIoo a b)` a.e. and `Du_a = (Du).acPart`, `u_j = pureJumpFunction a b u` with `Du_j = (Du).atomicPart`, and `ContinuousOn u_c (Icc a b)` with `Du_c = (Du).singularContinuousPart`.
- `MeasureTheory.three_part_decomposition_unitInterval_witness`: concrete non-vacuity witness `u(x) = x + 1_{[1/2, ∞)}(x) + cantorFunction(x)` on `(0, 1)` with simultaneously nonzero absolutely continuous, atomic, and singular-continuous derivative parts.

**Sources**: [Evans & Gariepy 2015](https://doi.org/10.1201/b18333), *Measure Theory and Fine Properties of Functions, Revised Edition*; [Carter & van Brunt 2000](https://doi.org/10.1007/978-1-4612-1174-7), *The Lebesgue-Stieltjes Integral*; [Leoni 2017](https://doi.org/10.1090/gsm/181), *A First Course in Sobolev Spaces*; [Ambrosio, Fusco & Pallara 2000](https://doi.org/10.1093/oso/9780198502456.001.0001), *Functions of Bounded Variation and Free Discontinuity Problems*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*


### Lebesgue Decomposition of BV Truncations and Stampacchia Vanishing

`PaperLib.Analysis.BoundedVariation.TruncationLebesgue` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BoundedVariation/TruncationLebesgue.lean) · 74 public theorems · 2 definitions · 1,292 lines

For a locally integrable function `u : E → ℝ` of locally finite distributional variation on an open set `Ω` of a finite-dimensional real inner product space `E` equipped with an additive Haar measure `μ`, this module establishes the measure-level coarea and Lebesgue-decomposition theory of scalar truncations `max (u ·) t`, `min (u ·) t`, and `max (min (u ·) t₂) t₁`, proves Stampacchia's level-set vanishing theorem for `TauCeti.acDerivativeDensity`, derives the exact vector and scalar truncation and band formulas for `TauCeti.variationMeasure`, and constructs an explicit one-dimensional jump-ramp witness separating absolutely continuous and jump contributions.

**Main declarations**

- `MeasureTheory.Measure.singularPart_mono`, `MeasureTheory.Measure.withDensity_rnDeriv_mono`, `MeasureTheory.Measure.rnDeriv_mono`: monotonicity of `Measure.singularPart` and `Measure.rnDeriv` under measure inequalities `μ₁ ≤ μ₂`.
- `TauCeti.variationMeasure_const`, `TauCeti.variationMeasure_neg`, `TauCeti.variationMeasure_add_const`, `TauCeti.variationMeasure_sub_const`, `TauCeti.polarDensity_neg`, `TauCeti.polarDensity_add_const`, `TauCeti.polarDensity_sub_const`, `TauCeti.acDerivativeDensity_neg`, `TauCeti.acDerivativeDensity_add_const`, `TauCeti.acDerivativeDensity_sub_const`, `TauCeti.acDerivativeDensity_add`: shift/reflection equivariance and additivity of `TauCeti.acDerivativeDensity`.
- `TauCeti.variationMeasure_max_const_eq_restrict_bind`, `TauCeti.variationMeasure_min_const_eq_restrict_bind`, `TauCeti.variationMeasure_max_const_apply_eq_lintegral`, `TauCeti.variationMeasure_min_const_apply_eq_lintegral`, `TauCeti.variationMeasure_max_min_const_apply_eq_lintegral`, `TauCeti.variationMeasure_max_const_add_min_const`, `TauCeti.variationMeasure_max_min_const_add_max_const`, `TauCeti.variationMeasure_max_const_antitone`, `TauCeti.variationMeasure_min_const_mono`: coarea disintegration, exact measure additivity, band splitting, and monotonicity of truncated variation measures.
- `TauCeti.singularPart_variationMeasure_max_const_add_min_const`, `TauCeti.singularPart_variationMeasure_max_min_const_add_max_const`, `TauCeti.singularPart_variationMeasure_max_const_antitone`, `TauCeti.rnDeriv_variationMeasure_max_const_add_min_const`, `TauCeti.acDerivativeDensity_max_const_add_min_const`, `TauCeti.acDerivativeDensity_max_min_const_add_max_const`: additivity and monotonicity of the Lebesgue decomposition under scalar truncations.
- `TauCeti.not_hasDensityAt_zero_of_mem_reducedBoundary`, `TauCeti.mem_essentialBoundary_of_mem_reducedBoundary`, `TauCeti.notMem_reducedBoundary_of_hasDensityAt_one_of_disjoint`, `TauCeti.disjoint_essentialInterior_reducedBoundary`: dimension-free exclusion of reduced-boundary points from density-one loci of disjoint sets.
- `TauCeti.ae_acDerivativeDensity_eq_zero_of_eq`, `TauCeti.ae_acDerivativeDensity_eq_zero_on_levelSet`, `TauCeti.acDerivativeDensity_max_const_ae`, `TauCeti.acDerivativeDensity_min_const_ae`, `TauCeti.acDerivativeDensity_max_min_const_ae`, `TauCeti.variationMeasure_max_const_apply_eq_setLIntegral_add_singularPart`, `TauCeti.setLIntegral_band_add_singularPart_add_variationMeasure_eq`, `TauCeti.setLIntegral_band_enorm_acDerivativeDensity_eq_sub`, `TauCeti.setLIntegral_band_enorm_acDerivativeDensity_le_sub`: Stampacchia's level-set vanishing theorem and exact absolutely continuous truncation and band formulas.
- `TauCeti.bvJumpRamp`, `TauCeti.memBV_bvJumpRamp`, `TauCeti.acDerivativeDensity_bvJumpRamp_ae`, `TauCeti.singularPart_bvJumpRamp_univ`, `TauCeti.singularPart_max_one_bvJumpRamp_univ`, `TauCeti.exists_memBV_ac_and_singular_truncation_witness`: explicit one-dimensional BV jump-ramp witness with non-vanishing AC and jump parts.

**Sources**: [Evans & Gariepy 2015](https://doi.org/10.1201/b18333), *Measure Theory and Fine Properties of Functions, Revised Edition*; [Ziemer 1989](https://doi.org/10.1007/978-1-4612-1015-3), *Weakly Differentiable Functions*; [Stampacchia 1965](https://doi.org/10.5802/aif.204), *Le problème de Dirichlet pour les équations elliptiques du second ordre à coefficients discontinus*; [Ambrosio, Fusco & Pallara 2000](https://doi.org/10.1093/oso/9780198502456.001.0001), *Functions of Bounded Variation and Free Discontinuity Problems*; [Federer 1996](https://doi.org/10.1007/978-3-642-62010-2), *Geometric Measure Theory*; [Leoni 2017](https://doi.org/10.1090/gsm/181), *A First Course in Sobolev Spaces*


### Higher-Order Modica--Mortola Compactness and Witnesses

`PaperLib.Analysis.BoundedVariation.TwoValued.HigherOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BoundedVariation/TwoValued/HigherOrder.lean) · 8 public theorems · 2 definitions · 990 lines

This module establishes the higher-order (`n ≥ 1`) Modica--Mortola compactness theorem on a bounded open interval `(a, b) ⊆ ℝ` for the unsigned `n`-th order energy `higherOrderModicaMortolaEnergy`, together with active positive witnesses for `quarticDoubleWell` at `n = 2` and sharpness counterexamples for `zeroPlateauWell` and `decayingDoubleWell`.

**Main declarations**

- `TwoValuedBV.exists_subseq_tendstoInMeasure_memTwoValuedBV_of_higherOrderEnergy`, `TwoValuedBV.exists_subseq_tendsto_ae_memTwoValuedBV_of_higherOrderEnergy`: higher-order Modica--Mortola compactness extracting subsequences converging in measure and almost everywhere on `(a, b)` to a two-valued BV function `u₀ ∈ BV((a, b); {-1, 1})`.
- `TwoValuedBV.higherOrderTransitionCost_pos_quarticDoubleWell`, `TwoValuedBV.quarticHigherSeq`, `TwoValuedBV.quarticHigherSeq_spec`, `TwoValuedBV.quarticHigherSeq_nonconst_and_energy_le`, `TwoValuedBV.higherOrderTransitionCost_zeroPlateauWell`, `TwoValuedBV.not_unitInterval_phase_dichotomy_zeroPlateauWell`, `TwoValuedBV.exists_const_bounded_higherEnergy_no_tendstoInMeasure_decayingDoubleWell`: active positive witnesses for `quarticDoubleWell` at `n = 2` and sharpness counterexamples for `zeroPlateauWell` and `decayingDoubleWell`.

**Sources**: [Braides 2002](https://doi.org/10.1093/acprof:oso/9780198507840.001.0001), *Gamma-Convergence for Beginners*; [Attouch, Buttazzo & Michaille 2006](https://doi.org/10.1137/1.9780898718782), *Variational Analysis in Sobolev and BV Spaces*; [Fonseca & Mantegazza 2000](https://doi.org/10.1137/s0036141099356830), *Second Order Singular Perturbation Models for Phase Transitions*; [Modica 1987](https://doi.org/10.1007/bf00251230), *The gradient theory of phase transitions and the minimal interface criterion*; [Sternberg 1988](https://doi.org/10.1007/bf00253122), *The effect of a singular perturbation on nonconvex variational problems*


### First-Order Modica--Mortola Estimate and Compactness

`PaperLib.Analysis.BoundedVariation.TwoValued.ModicaMortola` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BoundedVariation/TwoValued/ModicaMortola.lean) · 54 public theorems · 13 definitions · 1,457 lines

This module formalizes the first-order one-dimensional Modica--Mortola lower bound and compactness theorem for the Cahn--Hilliard / Allen--Cahn energy on a bounded open interval `(a, b) ⊂ ℝ`:

**Main declarations**

- `TwoValuedBV.IsDoubleWellOn`, `TwoValuedBV.HasTailLowerBound`: canonical `Prop` predicates for a continuous nonnegative double-well potential vanishing precisely at `{-1, 1}` and its tail lower bound `δ₀ ≤ W t` for `R ≤ |t|` (`R > 1`, `δ₀ > 0`).
- `TwoValuedBV.truncDoubleWell`, `TwoValuedBV.modicaMortolaPhi`, `TwoValuedBV.modicaMortolaConst`: the truncated potential `min (W s) 1`, the truncated antiderivative `Φ_W`, and the first-order transition cost `c_W^{0,1} = Φ_W(1)`.
- `TwoValuedBV.modicaMortolaEnergy`, `TwoValuedBV.modicaMortolaTransitionEnergy`: the `W^{1,2}(a, b)` Modica--Mortola energy and whole-line transition energy (stated over `OneDimensionalSobolev.MemWkpLoc 1 2`).
- `TwoValuedBV.hasDerivAt_modicaMortolaPhi`, `TwoValuedBV.contDiff_modicaMortolaPhi`, `TwoValuedBV.strictMono_modicaMortolaPhi`, `TwoValuedBV.abs_deriv_modicaMortolaPhi_le_two`, `TwoValuedBV.tendsto_modicaMortolaPhi_atTop`, `TwoValuedBV.tendsto_modicaMortolaPhi_atBot`, `TwoValuedBV.modicaMortolaHomeomorph`, `TwoValuedBV.modicaMortolaConst_pos`, `TwoValuedBV.modicaMortolaConst_le_energy_of_w1p`, `TwoValuedBV.modicaMortolaConst_le_integral_of_hasWeakLineDerivOn`, `TwoValuedBV.modicaMortolaConst_le_transition_energy`: `C¹` regularity, strict monotonicity, coercive homeomorphism property, strict positivity of `c_W^{0,1}`, and lower bound on `(-1, 1)` transition energies.
- `TwoValuedBV.exists_subseq_tendsto_ae_memTwoValuedBV_of_modicaMortola`: first-order Modica--Mortola compactness extracting a subsequence converging almost everywhere and in measure on `(a, b)` to a two-valued BV function `u₀ ∈ BV((a, b); {-1, 1})`.
- `TwoValuedBV.quarticDoubleWell`, `TwoValuedBV.modicaMortolaConst_quarticDoubleWell`, `TwoValuedBV.linearTransition`, `TwoValuedBV.memWkpLoc_linearTransition`, `TwoValuedBV.quarticTransitionSeq`: active positive witnesses with `c_W^{0,1} = 8 / 3` and a non-constant bounded-energy family on `(-1, 1)`.
- `TwoValuedBV.zeroPlateauWell`, `TwoValuedBV.decayingDoubleWell`, `TwoValuedBV.exists_const_bounded_energy_no_tendsto_ae_decayingDoubleWell`: negative sharpness witnesses showing necessity of the `{-1, 1}` zero-set hypothesis and the tail lower bound.

**Sources**: [Braides 2002](https://doi.org/10.1093/acprof:oso/9780198507840.001.0001), *Gamma-Convergence for Beginners*; [Ambrosio, Fusco & Pallara 2000](https://doi.org/10.1093/oso/9780198502456.001.0001), *Functions of Bounded Variation and Free Discontinuity Problems*; [Modica 1987](https://doi.org/10.1007/bf00251230), *The gradient theory of phase transitions and the minimal interface criterion*; [Sternberg 1988](https://doi.org/10.1007/bf00253122), *The effect of a singular perturbation on nonconvex variational problems*; [Fonseca & Tartar 1989](https://doi.org/10.1017/s030821050002504x), *The gradient theory of phase transitions for systems with two potential wells*


### Higher-Order Modica--Mortola Phase Dichotomy and Transition Cost

`PaperLib.Analysis.BoundedVariation.TwoValued.PhaseDichotomy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BoundedVariation/TwoValued/PhaseDichotomy.lean) · 24 public theorems · 7 definitions · 954 lines

This module develops the foundational definitions, affine pullback identities, unit-interval phase-deviation dichotomy, and strict transition-cost positivity for the higher-order (`n ≥ 1`) Modica--Mortola theory on a bounded open interval `(a, b) ⊆ ℝ`: `G_ε^{0,n}[W; u] = ∫ x in Ioo a b, (1 / ε) * W (Wkp.value n u x) + ε ^ (2 * n - 1) *` `(u^(n)(x)) ^ 2`.

**Main declarations**

- `TwoValuedBV.higherOrderAdmissibleSet`, `TwoValuedBV.higherOrderAdmissibleSet_def`, `TwoValuedBV.mem_higherOrderAdmissibleSet`: the whole-line `W^{n,2}_loc(ℝ)` transition class `𝒜ⁿ(ℝ)` of functions equal to `1` on `(T, ∞)` and `-1` on `(-∞, -T)` for some `T > 0`.
- `TwoValuedBV.higherOrderTransitionIntegrand`, `TwoValuedBV.higherOrderTransitionIntegrand_def`, `TwoValuedBV.higherOrderTransitionIntegrand_apply`, `TwoValuedBV.higherOrderTransitionIntegrand_nonneg`, `TwoValuedBV.higherOrderTransitionCost`, `TwoValuedBV.higherOrderTransitionCost_def`, `TwoValuedBV.bddBelow_higherOrderTransitionCost_image`, `TwoValuedBV.higherOrderTransitionCost_nonneg`: the whole-line transition integrand and optimal transition cost `c_W^{0,n}`.
- `TwoValuedBV.higherOrderModicaMortolaEnergy`, `TwoValuedBV.higherOrderModicaMortolaEnergy_def`, `TwoValuedBV.integrableOn_W_value_wkp`, `TwoValuedBV.integrableOn_partialIter_sq`, `TwoValuedBV.integrableOn_higherOrderModicaMortolaEnergy`, `TwoValuedBV.higherOrderModicaMortolaEnergy_nonneg`: the `n`-th order Modica--Mortola energy on `Wkp volume ⟨Ioo a b, isOpen_Ioo⟩ 2 n`, with componentwise integrability (`1 ≤ n`, continuous `W`) and nonnegativity.
- `TwoValuedBV.exists_wkp_affine_pullback_Ioo`: affine rescaling of `W^{n,2}` functions between open intervals with exact energy scaling identity.
- `TwoValuedBV.unitInterval_phase_dichotomy`: unit-interval `(-1, 1)` phase-deviation dichotomy showing any `v ∈ W^{n,2}(-1, 1)` deviating by at least `η ∈ (0, 1)` from both `1` and `-1` has energy at least `c₀(n, W, η) > 0`.
- `TwoValuedBV.smoothPhaseTransition`, `TwoValuedBV.smoothPhaseTransition_def`, `TwoValuedBV.smoothPhaseTransition_apply`, `TwoValuedBV.contDiff_smoothPhaseTransition`, `TwoValuedBV.smoothPhaseTransition_of_le_neg_one`, `TwoValuedBV.smoothPhaseTransition_of_one_le`, `TwoValuedBV.smoothPhaseTransition_mem_Icc`: smooth `C^∞` `[-1, 1]` transition profile from `-1` on `(-∞, -1]` to `1` on `[1, ∞)`.
- `TwoValuedBV.higherOrderAdmissibleSet_nonempty`, `TwoValuedBV.integrable_higherOrderTransitionIntegrand_of_mem`, `TwoValuedBV.higherOrderTransitionCost_pos`: nonemptiness of `𝒜ⁿ(ℝ)` and strict positivity `0 < c_W^{0,n}` for double-well potentials with tail lower bounds.

**Sources**: [Braides 2002](https://doi.org/10.1093/acprof:oso/9780198507840.001.0001), *Gamma-Convergence for Beginners*; [Attouch, Buttazzo & Michaille 2006](https://doi.org/10.1137/1.9780898718782), *Variational Analysis in Sobolev and BV Spaces*; [Fonseca & Mantegazza 2000](https://doi.org/10.1137/s0036141099356830), *Second Order Singular Perturbation Models for Phase Transitions*; [Modica 1987](https://doi.org/10.1007/bf00251230), *The gradient theory of phase transitions and the minimal interface criterion*; [Sternberg 1988](https://doi.org/10.1007/bf00253122), *The effect of a singular perturbation on nonconvex variational problems*


### Structure and Jump Set of Two-Valued BV Functions

`PaperLib.Analysis.BoundedVariation.TwoValued.Structure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BoundedVariation/TwoValued/Structure.lean) · 32 public theorems · 3 definitions · 1,187 lines

This module develops the structure theory for functions of bounded variation on a bounded open interval `(a, b) ⊆ ℝ` taking values in a two-point set `{α, β}` almost everywhere: the essential jump set `essJumpSet`, the two-valued BV predicate `MemTwoValuedBV`, existence and uniqueness of the right-continuous representative, finiteness and alternating piecewise-constant partition structure of the essential jump set, the exact total-variation counting formula, almost-everywhere piecewise-constant characterization, and concrete positive and negative witnesses on `(0, 1)`.

**Main declarations**

- `TwoValuedBV.essJumpSet`, `TwoValuedBV.essJumpSet_def`, `TwoValuedBV.mem_essJumpSet`, `TwoValuedBV.essJumpSet_subset`, `TwoValuedBV.essJumpSet_mono`, `TwoValuedBV.essJumpSet_empty`, `TwoValuedBV.essJumpSet_congr_ae_of_isOpen`, `TwoValuedBV.essJumpSet_congr_ae`, `TwoValuedBV.essJumpSet_const`: the essential jump set of points admitting no approximate limit, with almost-everywhere invariance on open sets and intervals.
- `TwoValuedBV.MemTwoValuedBV`, `TwoValuedBV.memTwoValuedBV_def`, `TwoValuedBV.memTwoValuedBV_iff`, `TwoValuedBV.memTwoValuedBV_congr_ae`, `TwoValuedBV.memTwoValuedBV_const`, `TwoValuedBV.memTwoValuedBV_const_iff`, `TwoValuedBV.memTwoValuedBV_symm`: the predicate `BV((a, b); {α, β})` for functions of bounded variation taking values in `{α, β}` almost everywhere.
- `TwoValuedBV.exists_unique_rightContinuous_of_memTwoValuedBV`: existence and uniqueness on `(a, b)` of the `{α, β}`-valued right-continuous representative whose discontinuities are precisely `essJumpSet u (Set.Ioo a b)`.
- `TwoValuedBV.finite_essJumpSet_of_memTwoValuedBV`, `TwoValuedBV.exists_strictMono_partition_of_memTwoValuedBV`: finiteness of the essential jump set and exact piecewise-constant alternating representation across `(a, b)`.
- `TwoValuedBV.totalVariationOn_eq_ncard_essJumpSet_of_memTwoValuedBV`, `TwoValuedBV.totalVariationOn_eq_two_mul_ncard_essJumpSet`: identification of distributional total variation with `|β - α|` times the cardinality of the essential jump set.
- `TwoValuedBV.memTwoValuedBV_piecewiseConst`, `TwoValuedBV.essJumpSet_piecewiseConst`: BV membership and essential jump set characterization for piecewise-constant alternating functions.
- `TwoValuedBV.memTwoValuedBV_Ioo_zero_one_step`, `TwoValuedBV.essJumpSet_Ioo_zero_one_step`, `TwoValuedBV.totalVariationOn_Ioo_zero_one_step`, `TwoValuedBV.memTwoValuedBV_const_one_Ioo_zero_one`, `TwoValuedBV.essJumpSet_const_one_Ioo_zero_one`, `TwoValuedBV.totalVariationOn_const_one_Ioo_zero_one`, `TwoValuedBV.not_memTwoValuedBV_id_Ioo_zero_one`: active positive and negative witnesses on `(0, 1)`.

**Sources**: [Ambrosio, Fusco & Pallara 2000](https://doi.org/10.1093/oso/9780198502456.001.0001), *Functions of Bounded Variation and Free Discontinuity Problems*; [Maggi 2012](https://doi.org/10.1017/cbo9781139108133), *Sets of Finite Perimeter and Geometric Variational Problems*; [Modica 1987](https://doi.org/10.1007/bf00251230), *The gradient theory of phase transitions and the minimal interface criterion*; [Vol'pert 1967](https://doi.org/10.1070/sm1967v002n02abeh002340), *The Spaces BV and Quasilinear Equations*; [Federer 1996](https://doi.org/10.1007/978-3-642-62010-2), *Geometric Measure Theory*; [Sternberg 1988](https://doi.org/10.1007/bf00253122), *The effect of a singular perturbation on nonconvex variational problems*


### Variable-Exponent Wiener Bounded Variation (`WBV_{p(·)}`)

`PaperLib.Analysis.BoundedVariation.VariableWiener.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BoundedVariation/VariableWiener/Basic.lean) · 56 public theorems · 11 definitions · 890 lines

Variable-exponent Wiener bounded variation on compact intervals `[a, b]`: finite strictly increasing partitions, harmonic-mean subinterval exponents $$p(c, d) = \left( \frac{1}{d - c} \int_c^d \frac{\mathrm{d}x}{p(x)} \right)^{-1},$$ and the modular variable-exponent Wiener variation `eVarWBV` in `ℝ≥0∞`.

**Main declarations**

- `VariableWiener.Partition`: finite strictly increasing partitions of `[a, b]` (`single`, `append`, `ofFinset`, `refine`, `sum_append`, `sum_abs_le_refine`).
- `VariableWiener.harmonicMeanExp`: harmonic-mean exponent on `[c, d]`, integrability of `p⁻¹` (`intervalIntegrable_inv_of_ae_one_le`), bounds (`one_le_harmonicMeanExp`, `harmonicMeanExp_const`, `harmonicMeanExp_le_of_ae_le`, `le_harmonicMeanExp_of_ae_le`, `harmonicMeanExp_le_of_ae_le_const`), and bracketing (`exists_le_average_le`, `exists_le_harmonicMeanExp_le`).
- `VariableWiener.eVarWBV`, `VariableWiener.varWBV`, `VariableWiener.HasFiniteVarWBV`: modular variable-exponent Wiener variation, real variation, finiteness predicate, invariance, convexity (`eVarWBV_convex_le`), scalar contraction (`eVarWBV_smul_le`), superadditivity (`eVarWBV_add_le`), monotonicity (`eVarWBV_mono_left`, `eVarWBV_mono_right`, `eVarWBV_mono`), lower semicontinuity (`eVarWBV_le_of_tendsto`), and bridges to constant-exponent Wiener $p$-variation (`eVarWBV_const_eq_ePVariationOn`, `ePVariationOn_le_eVarWBV_of_ae_le`, `ePVariationOn_le_eVarWBV_of_dist_le_one`).

**Sources**: [Diening, Harjulehto, Hästö & Ruzicka 2011](https://doi.org/10.1007/978-3-642-18363-8), *Lebesgue and Sobolev Spaces with Variable Exponents*; [Friz & Victoir 2010](https://doi.org/10.1017/cbo9780511845079), *Multidimensional Stochastic Processes as Rough Paths*; [Wiener 1924](https://doi.org/10.1002/sapm19243272), *The Quadratic Variation of a Function and its Fourier Coefficients*; [Young 1936](https://doi.org/10.1007/bf02401743), *An inequality of the Hölder type, connected with Stieltjes integration*; [Dudley & Norvaiša 2010](https://doi.org/10.1007/978-1-4419-6950-7), *Concrete Functional Calculus*; [Chistyakov 2004](https://doi.org/10.1515/jaa.2004.1), *Selections of Bounded Variation*


### Luxemburg Norm and Banach Space Structure on Variable-Exponent Wiener Spaces

`PaperLib.Analysis.BoundedVariation.VariableWiener.Norm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BoundedVariation/VariableWiener/Norm.lean) · 52 public theorems · 7 definitions · 871 lines

Flags: 1 formalization caveat

Defines the Luxemburg gauge `wbvNorm` for the variable-exponent Wiener modular `eVarWBV` on compact intervals `[a, b]` and constructs the bundled Banach space `WBVSpace a b p` of functions on `Set.Icc a b` vanishing at the left endpoint `a` with finite Luxemburg norm.

**Main declarations**

- `VariableWiener.wbvNorm`: Luxemburg gauge `sInf {r : ℝ | 0 < r ∧ eVarWBV p (fun x ↦ f x / r) a b ≤ 1}`, with nonnegativity (`wbvNorm_nonneg`), upper bounds (`wbvNorm_le_of_eVarWBV_le`), attainment at positive gauge (`eVarWBV_div_wbvNorm_le_one`), oscillation estimates (`dist_le_wbvNorm`, `abs_sub_le_wbvNorm`), subadditivity (`wbvNorm_add_le`), homogeneity (`wbvNorm_smul`), definiteness (`eq_zero_on_Icc_of_wbvNorm_eq_zero`, `wbvNorm_eq_zero_iff`), and exponent comparison (`wbvNorm_le_of_ae_le`).
- `VariableWiener.WBVSpace`: bundled space of functions on `Set.Icc a b` normalized by `f a = 0` with finite `wbvNorm`, equipped with `FunLike`, `NormedAddCommGroup`, `NormedSpace ℝ`, and `CompleteSpace` instances.
- `VariableWiener.WBVSpace.abs_apply_sub_le_norm`, `VariableWiener.WBVSpace.abs_apply_le_norm`, `VariableWiener.WBVSpace.bddAbove_range`, `VariableWiener.WBVSpace.evalCLM`: pointwise oscillation and uniform bounds and continuous point-evaluation functionals.
- `VariableWiener.WBVSpace.ramp`, `VariableWiener.WBVSpace.norm_ramp`, `VariableWiener.WBVSpace.instNontrivial`: affine ramp witness and nontriviality for `a < b`.
- `VariableWiener.WBVSpace.embedOfAeLe`: contractive continuous injective linear embedding `WBVSpace a b p₁ →L[ℝ] WBVSpace a b p₂` under pointwise a.e. ordering `p₁ ≤ᵐ p₂`.
- `VariableWiener.WBVSpace.pointIndicator`, `VariableWiener.WBVSpace.not_separableSpace`: uncountable `2`-separated family of point indicators and non-separability of `WBVSpace a b p` for `a < b`.

**Sources**: [Diening, Harjulehto, Hästö & Ruzicka 2011](https://doi.org/10.1007/978-3-642-18363-8), *Lebesgue and Sobolev Spaces with Variable Exponents*; [Leoni 2017](https://doi.org/10.1090/gsm/181), *A First Course in Sobolev Spaces*; [Castillo, Merentes & Rafeiro 2013](https://doi.org/10.1007/s00009-013-0342-5), *Bounded Variation Spaces with p-Variable*; [Castillo, Guzmán & Rafeiro 2015](https://doi.org/10.1016/j.na.2015.10.019), *Variable exponent bounded variation spaces in the Riesz sense*; [Herda 1968](https://doi.org/10.4064/sm-30-1-21-42), *Modular spaces of generalized variation*


### Pathologies and Embeddings of Variable-Exponent Wiener Spaces

`PaperLib.Analysis.BoundedVariation.VariableWiener.Pathologies` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BoundedVariation/VariableWiener/Pathologies.lean) · 8 public theorems · 6 definitions · 1,476 lines

Comparison between Castillo–Merentes–Rafeiro tagged variable-exponent bounded variation and `WBVSpace`, strictness of the tagged embedding for bounded exponents, and unbounded-exponent counterexamples to one-sided limits and countable discontinuity loci.

**Main declarations**

- `VariableWiener.instFactAeOneLeOfAllOneLe`: derives almost-everywhere lower exponent bounds on `Set.Icc a b` from pointwise lower bounds on `Set.Icc a b`.
- `VariableWiener.wbvNorm_le_taggedLuxemburg`: Luxemburg norm comparison `wbvNorm p f a b ≤ taggedLuxemburg p f a b` for measurable bounded exponents `p ≥ 1`.
- `VariableWiener.TaggedBVSpace.toWBVCLM`, `VariableWiener.TaggedBVSpace.toWBVCLM_apply`, `VariableWiener.TaggedBVSpace.norm_toWBVCLM_le`, `VariableWiener.TaggedBVSpace.norm_toWBVCLM_opNorm_le`, `VariableWiener.TaggedBVSpace.toWBVCLM_injective`: contractive injective continuous linear embedding `TaggedBVSpace a b p →L[ℝ] WBVSpace a b p`.
- `VariableWiener.exists_bounded_wbv_not_mem_taggedBV`: strictness of the tagged embedding even when `1 ≤ p ≤ 4`.
- `VariableWiener.exists_unbounded_wbv_not_tendsto_right`: failure of right-hand limits at `a` for an essentially unbounded exponent `p ≥ 1`.
- `VariableWiener.exists_unbounded_wbv_continuum_discontinuities`: Cantor-type witness in `WBVSpace` with continuum-many discontinuities for an essentially unbounded exponent `p ≥ 1`.

**Sources**: [Diening, Harjulehto, Hästö & Ruzicka 2011](https://doi.org/10.1007/978-3-642-18363-8), *Lebesgue and Sobolev Spaces with Variable Exponents*; [Dudley & Norvaiša 2010](https://doi.org/10.1007/978-1-4419-6950-7), *Concrete Functional Calculus*; [Castillo, Merentes & Rafeiro 2013](https://doi.org/10.1007/s00009-013-0342-5), *Bounded Variation Spaces with p-Variable*; [Herda 1968](https://doi.org/10.4064/sm-30-1-21-42), *Modular spaces of generalized variation*; [Castillo, Guzmán & Rafeiro 2015](https://doi.org/10.1016/j.na.2015.10.019), *Variable exponent bounded variation spaces in the Riesz sense*


### Variable-Exponent Wiener Bounded Variation: Exponent Bounds, Regularity, and Selection

`PaperLib.Analysis.BoundedVariation.VariableWiener.Regularity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BoundedVariation/VariableWiener/Regularity.lean) · 9 public theorems · 2 definitions · 882 lines

Flags: 1 formalization caveat

Characterization of uniform upper and lower exponent bounds via subinterval harmonic means, one-sided limits and countable discontinuity locus for functions of finite variable-exponent Wiener variation, failure of reverse superadditivity under local infimal exponent drops, and Helly's selection theorem in $WBV_{p(\cdot)}[a, b]$.

**Main declarations**

- `VariableWiener.SubInterval`: nondegenerate closed subintervals `[c, d] ⊆ [a, b]`.
- `VariableWiener.iInf_harmonicMeanExp_gt_one_and_bddAbove_iff`: equivalence between uniform essential bounds `1 < m ≤ p ≤ M` a.e. on `[a, b]` and `1 < inf_Q p̄(Q)` together with boundedness above of `{p̄(Q)}`.
- `VariableWiener.exists_tendsto_left_of_hasFiniteVarWBV`, `VariableWiener.exists_tendsto_right_of_hasFiniteVarWBV`: existence of finite left and right limits for functions of finite variable-exponent variation when `p` is bounded a.e.
- `VariableWiener.countable_not_continuousWithinAt_of_hasFiniteVarWBV`: countability of the relative discontinuity set on `[a, b]` for bounded measurable exponents.
- `VariableWiener.pBarInf`, `VariableWiener.pBarInf_def`, `VariableWiener.one_le_pBarInf`, `VariableWiener.pBarInf_le_of_mem`, `VariableWiener.exists_varWBV_gt_mul_add_of_pBarInf_lt`: pointwise infimal harmonic-mean exponent and failure of reverse superadditivity across `x ∈ (a, b)`.
- `VariableWiener.helly_selection_varWBV`: Helly's selection theorem for uniformly bounded infinite families of bounded variable-exponent Wiener variation on `[a, b]`.

**Sources**: [Diening, Harjulehto, Hästö & Ruzicka 2011](https://doi.org/10.1007/978-3-642-18363-8), *Lebesgue and Sobolev Spaces with Variable Exponents*; [Dudley & Norvaiša 2010](https://doi.org/10.1007/978-1-4419-6950-7), *Concrete Functional Calculus*; [Castillo, Merentes & Rafeiro 2013](https://doi.org/10.1007/s00009-013-0342-5), *Bounded Variation Spaces with p-Variable*; [Castillo, Guzmán & Rafeiro 2015](https://doi.org/10.1016/j.na.2015.10.019), *Variable exponent bounded variation spaces in the Riesz sense*; [Belov & Chistyakov 2000](https://doi.org/10.1006/jmaa.2000.6844), *A Selection Principle for Mappings of Bounded Variation*


### Dyadic Faber–Schauder Tent Series and Log-Hölder Increment Bounds in `WBV_{p(·)}`

`PaperLib.Analysis.BoundedVariation.VariableWiener.SchauderTent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BoundedVariation/VariableWiener/SchauderTent.lean) · 23 public theorems · 5 definitions · 1,181 lines

Constructs scaled dyadic Faber–Schauder tent functions on subintervals `[c', d']` weighted by `2^{-n / p(z_{n,r})}` and establishes harmonic-mean and oscillation estimates under local log-Hölder continuity of the variable exponent `p`.

**Main declarations**

- `VariableWiener.dyadicPt`: dyadic grid points `c' + k · 2^{-n} · len`.
- `VariableWiener.tentWeight`: dyadic tent weight `2^{-n / p(dyadicPt c' len n r)}`.
- `VariableWiener.psi`: scaled `n`-th level Faber–Schauder tent function on `[c', d')`.
- `VariableWiener.seriesVal`: convergent Faber–Schauder expansion `∑' n, u n * psi p c' d' n x` for `u : C₀(ℕ, ℝ)`.
- `VariableWiener.harmonicMeanExp_logHolder_bounds`: log-Hölder approximation of `harmonicMeanExp p u₁ u₂` by `p z`.
- `VariableWiener.abs_seriesVal_sub_le`: uniform oscillation bound for `seriesVal`.
- `VariableWiener.abs_seriesVal_sub_le_on_Icc`: Hölder-type increment bound `|seriesVal p c' d u u₂ - seriesVal p c' d u u₁| ≤ K₁ * ‖u‖ * ((u₂ - u₁) / (d - c)) ^ (1 / p̄)`.

**Sources**: [Diening, Harjulehto, Hästö & Ruzicka 2011](https://doi.org/10.1007/978-3-642-18363-8), *Lebesgue and Sobolev Spaces with Variable Exponents*; [Zygmund 2003](https://doi.org/10.1017/cbo9781316036587), *Trigonometric Series*; [Castillo, Merentes & Rafeiro 2013](https://doi.org/10.1007/s00009-013-0342-5), *Bounded Variation Spaces with p-Variable*; [Wiener 1924](https://doi.org/10.1002/sapm19243272), *The Quadratic Variation of a Function and its Fourier Coefficients*; [Young 1936](https://doi.org/10.1007/bf02401743), *An inequality of the Hölder type, connected with Stieltjes integration*


### Closed `c₀` Subspaces in `WBV_{p(·)}[a, b]`

`PaperLib.Analysis.BoundedVariation.VariableWiener.Subspaces` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BoundedVariation/VariableWiener/Subspaces.lean) · 2 public theorems · 2 definitions · 829 lines

Uses the weighted dyadic Faber–Schauder expansion from `PaperLib.Analysis.BoundedVariation.VariableWiener.SchauderTent` to construct a continuous, antilipschitz linear embedding `C₀(ℕ, ℝ) →L[ℝ] WBVSpace a b p` whenever `p` is bounded away from `1` and `∞` (`1 < p₀ ≤ p ≤ M`) and log-Hölder continuous on some nondegenerate subinterval `[c, d] ⊆ [a, b]`, yielding a closed linear subspace of `WBVSpace a b p` linearly homeomorphic to `C₀(ℕ, ℝ)`.

**Main declarations**

- `VariableWiener.exists_closedSubmodule_cle_c0`: closed copy of `C₀(ℕ, ℝ)` in `WBVSpace a b p` under local uniform bounds `1 < p₀ ≤ p ≤ M` and log-Hölder continuity on `[c, d] ⊆ [a, b]`.
- `VariableWiener.exists_closedSubmodule_cle_c0_of_const`: specialization when `p = p₀ > 1` on `[c, d] ⊆ [a, b]`.

**Sources**: [Diening, Harjulehto, Hästö & Ruzicka 2011](https://doi.org/10.1007/978-3-642-18363-8), *Lebesgue and Sobolev Spaces with Variable Exponents*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Castillo, Merentes & Rafeiro 2013](https://doi.org/10.1007/s00009-013-0342-5), *Bounded Variation Spaces with p-Variable*; [Dudley & Norvaiša 2010](https://doi.org/10.1007/978-1-4419-6950-7), *Concrete Functional Calculus*


### Herda Two-Variable Modular and Castillo–Merentes–Rafeiro Tagged Bounded Variation

`PaperLib.Analysis.BoundedVariation.VariableWiener.TaggedBV` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BoundedVariation/VariableWiener/TaggedBV.lean) · 70 public theorems · 16 definitions · 812 lines

Flags: 2 formalization caveats

Formalizes Herda's two-variable variation modular and the Castillo–Merentes–Rafeiro tagged variable-exponent Wiener bounded variation space on compact real intervals `[a, b]`.

**Main declarations**

- `VariableWiener.eHerdaVar`, `VariableWiener.HasFiniteHerdaVar`, `VariableWiener.eHerdaVar_harmonicMeanExp`, `VariableWiener.eHerdaVar_harmonicMeanExp_eq_div`: Herda's two-variable modular over `VariableWiener.Partition`.
- `VariableWiener.TaggedPartition`, `VariableWiener.TaggedPartition.single`, `VariableWiener.TaggedPartition.toPartition`, `VariableWiener.TaggedPartition.sum_sub_eq`: Castillo–Merentes–Rafeiro tagged partitions and telescoping increments.
- `VariableWiener.eTaggedVar`, `VariableWiener.taggedVar`, `VariableWiener.HasFiniteTaggedVar`, `VariableWiener.eTaggedVar_convex_le`, `VariableWiener.eTaggedVar_smul_le_of_le_one`, `VariableWiener.rpow_dist_le_eTaggedVar`, `VariableWiener.eHerdaVar_harmonicMeanExp_le_eTaggedVar`, `VariableWiener.eVarWBV_le_eTaggedVar`: tagged variable-exponent variation and modular comparison with `eVarWBV`.
- `VariableWiener.taggedLuxemburg`, `VariableWiener.dist_le_taggedLuxemburg`, `VariableWiener.taggedLuxemburg_add_le`, `VariableWiener.taggedLuxemburg_smul`, `VariableWiener.taggedLuxemburg_eq_zero_iff`: Luxemburg gauge and norm axioms.
- `VariableWiener.extendZero`, `VariableWiener.TaggedBVSpace`, `VariableWiener.TaggedBVSpace.instNormedAddCommGroupTaggedBVSpace`, `VariableWiener.TaggedBVSpace.instNormedSpaceTaggedBVSpace`, `VariableWiener.TaggedBVSpace.abs_apply_le_norm`, `VariableWiener.TaggedBVSpace.ramp`, `VariableWiener.TaggedBVSpace.norm_ramp`, `VariableWiener.TaggedBVSpace.instNontrivialTaggedBVSpace`: bundled normed space `TaggedBVSpace`.

**Sources**: [Diening, Harjulehto, Hästö & Ruzicka 2011](https://doi.org/10.1007/978-3-642-18363-8), *Lebesgue and Sobolev Spaces with Variable Exponents*; [Dudley & Norvaiša 2010](https://doi.org/10.1007/978-1-4419-6950-7), *Concrete Functional Calculus*; [Herda 1968](https://doi.org/10.4064/sm-30-1-21-42), *Modular spaces of generalized variation*; [Castillo, Merentes & Rafeiro 2013](https://doi.org/10.1007/s00009-013-0342-5), *Bounded Variation Spaces with p-Variable*; [Castillo, Guzmán & Rafeiro 2015](https://doi.org/10.1016/j.na.2015.10.019), *Variable exponent bounded variation spaces in the Riesz sense*


### Vector-Valued Distributional BV Space on Open Intervals

`PaperLib.Analysis.BoundedVariation.VectorInterval.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BoundedVariation/VectorInterval/Basic.lean) · 114 public theorems · 18 definitions · 1,448 lines

Constructs the Banach space `MeasureTheory.VectorIntervalBV a b E` of integrable functions $u \in L^1((a, b); E)$ whose distributional derivative on $(a, b)$ is represented by a bounded-variation Borel vector measure $Du \in \mathcal{M}_{\mathrm{bv}}((a, b), E)$, equipped with $\lVert u \rVert = \lVert u \rVert_{L^1} + \lVert Du \rVert_{\mathrm{TV}}$.

**Main declarations**

- `MeasureTheory.VectorIntervalBV.instLocallyCompactSpaceIoo`, `MeasureTheory.testToC0Ioo`, `MeasureTheory.denseRange_testToC0Ioo`: dense embedding $\mathcal{D}((a, b), E) \to C_0((a, b), E)$.
- `MeasureTheory.HasVectorDistributionalDeriv`, `MeasureTheory.HasVectorDistributionalDeriv.unique`: distributional derivative predicate and uniqueness of the representing vector measure.
- `MeasureTheory.bvIntervalSubmodule`, `MeasureTheory.VectorIntervalBV`, `MeasureTheory.VectorIntervalBV.toL1`, `MeasureTheory.VectorIntervalBV.ofFunction`, `MeasureTheory.VectorIntervalBV.derivMeasure`, `MeasureTheory.VectorIntervalBV.toL1CLM`, `MeasureTheory.VectorIntervalBV.derivMeasureCLM`: normed space structure on $BV((a, b); E)$.
- `MeasureTheory.VectorIntervalBV.meanValue`, `MeasureTheory.VectorIntervalBV.meanValueCLM`, `MeasureTheory.cumulativeMeasure`, `MeasureTheory.VectorIntervalBV.cumulativeBV`, `MeasureTheory.VectorIntervalBV.constBV`, `MeasureTheory.VectorIntervalBV.operatorB`, `MeasureTheory.VectorIntervalBV.bvEquivMeasureProd`, `MeasureTheory.VectorIntervalBV.instCompleteSpace`: cumulative primitives, du Bois–Reymond reconstruction equivalence, and Banach completeness.
- `MeasureTheory.VectorIntervalBV.ae_norm_operatorB_le`, `MeasureTheory.VectorIntervalBV.ae_norm_le_poincare`, `MeasureTheory.VectorIntervalBV.poincare_lower`, `MeasureTheory.VectorIntervalBV.poincare_upper`, `MeasureTheory.VectorIntervalBV.toLp2`: $L^\infty$ and Poincaré bounds and $L^2$ embedding.
- `MeasureTheory.VectorIntervalBV.jumpIndicator`, `MeasureTheory.VectorIntervalBV.derivMeasure_jumpIndicator`, `MeasureTheory.VectorIntervalBV.meanValue_jumpIndicator`, `MeasureTheory.VectorIntervalBV.operatorB_bvDirac_zero`, `MeasureTheory.VectorIntervalBV.toL1_norm_jumpIndicator_sub`: step indicators and quantitative $L^1$ Lipschitz estimate.

**Sources**: [Attouch, Buttazzo & Michaille 2006](https://doi.org/10.1137/1.9780898718782), *Variational Analysis in Sobolev and BV Spaces*; [Leoni 2017](https://doi.org/10.1090/gsm/181), *A First Course in Sobolev Spaces*; [Ambrosio, Fusco & Pallara 2000](https://doi.org/10.1093/oso/9780198502456.001.0001), *Functions of Bounded Variation and Free Discontinuity Problems*; [Moreau & Valadier 1987](https://doi.org/10.1016/0022-1236(87)90029-2), *A chain rule involving vector functions of bounded variation*; [Reshetnyak 1968](https://doi.org/10.1007/bf02196453), *Weak convergence of completely additive vector functions on a set*


### Weak-$*$ Sequential Compactness and Strict Topology in `VectorIntervalBV`

`PaperLib.Analysis.BoundedVariation.VectorInterval.Compactness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BoundedVariation/VectorInterval/Compactness.lean) · 31 public theorems · 3 definitions · 785 lines

Develops the weak-$*$ and strict topologies on `MeasureTheory.VectorIntervalBV a b E`, proves strong $L^2((a, b); E)$ convergence of bounded weak-$*$ convergent sequences, establishes weak-$*$ lower semicontinuity of total variation and the BV norm, proves the Banach-space sequential compactness theorem `exists_subseq_tendstoWeakStarBV_of_bounded` via Helly's selection theorem on cumulative primitives and vector Riesz–Markov–Kakutani weak-$*$ compactness, and exhibits concrete non-vacuity and strict-vs-weak-$*$ separation witnesses on $(0, 1)$ and $\mathbb{R}^2$.

**Main declarations**

- `MeasureTheory.VectorIntervalBV.TendstoWeakStarBV`, `MeasureTheory.VectorIntervalBV.strictDist`, `MeasureTheory.VectorIntervalBV.TendstoStrictBV`, `MeasureTheory.VectorIntervalBV.tendstoWeakStarBV_of_tendsto_toL1_of_bounded`: weak-$*$ and strict convergence notions on `VectorIntervalBV a b E`.
- `MeasureTheory.VectorIntervalBV.tendsto_toLp2_of_tendstoWeakStarBV_of_bounded`: strong convergence in $L^2((a, b); E)$ for BV-bounded weak-$*$ convergent sequences.
- `MeasureTheory.VectorIntervalBV.norm_derivMeasure_le_liminf_of_tendstoWeakStarBV`, `MeasureTheory.VectorIntervalBV.norm_le_liminf_of_tendstoWeakStarBV`: weak-$*$ lower semicontinuity of total variation and the BV norm.
- `MeasureTheory.VectorIntervalBV.exists_subseq_tendstoWeakStarBV_of_bounded`: weak-$*$ and strong-$L^2$ sequential compactness of BV-bounded sequences in finite dimensions.
- `MeasureTheory.VectorIntervalBV.exists_jumpIndicator_operatorB_witness_Ioo`, `MeasureTheory.VectorIntervalBV.exists_tendstoWeakStarBV_not_tendstoStrictBV_Ioo`: non-vacuity and strict-vs-weak-$*$ separation witnesses on $(0, 1) \times \mathbb{R}^2$.

**Sources**: [Attouch, Buttazzo & Michaille 2006](https://doi.org/10.1137/1.9780898718782), *Variational Analysis in Sobolev and BV Spaces*; [Leoni 2017](https://doi.org/10.1090/gsm/181), *A First Course in Sobolev Spaces*; [Ambrosio, Fusco & Pallara 2000](https://doi.org/10.1093/oso/9780198502456.001.0001), *Functions of Bounded Variation and Free Discontinuity Problems*; [Reshetnyak 1968](https://doi.org/10.1007/bf02196453), *Weak convergence of completely additive vector functions on a set*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Moreau & Valadier 1987](https://doi.org/10.1016/0022-1236(87)90029-2), *A chain rule involving vector functions of bounded variation*


### Waterman--Shiba Spaces of Bounded Generalized Variation

`PaperLib.Analysis.BoundedVariation.WatermanShiba.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BoundedVariation/WatermanShiba/Basic.lean) · 47 public theorems · 7 definitions · 842 lines

This module develops the canonical Banach-space infrastructure for Waterman sequences `Λ` and Waterman--Shiba spaces `ΛBV^{(p)}([0, 1]; E)` (`1 ≤ p < ∞`) of functions `f : ℝ → E` supported in `[0, 1]` with finite extended `p`-`Λ`-variation `eWatermanShibaVariation Λ p f < ⊤`.

**Main declarations**

- `WatermanShiba.IsWatermanSequence`: predicate characterizing positive nondecreasing sequences whose reciprocals are not summable, with normalization `div_first` (`Λ / Λ 0`) and partial-sum divergence `tendsto_sum_inv_atTop`.
- `WatermanShiba.NonOverlappingIntervals`, `WatermanShiba.eWatermanShibaVariation`: finite families of non-overlapping closed subintervals of `[0, 1]` and the extended `p`-`Λ`-variation in `ℝ≥0∞`, with subadditivity (`eWatermanShibaVariation_add_le`), homogeneity (`eWatermanShibaVariation_smul`), and oscillation bounds (`norm_le_norm_zero_add_toReal`).
- `WatermanShiba.WatermanShibaSpace`: bundled Waterman--Shiba space with `DFunLike`, `@[ext]`, `NormedAddCommGroup`, `NormedSpace ℝ`, `CompleteSpace`, and sequence-normalization equivalence `WatermanShibaSpace.rescaledEquiv`.

**Sources**: [Zygmund 2003](https://doi.org/10.1017/cbo9781316036587), *Trigonometric Series*; [Liflyand 2019](https://doi.org/10.1007/978-3-030-04429-9), *Functions of Bounded Variation and Their Fourier Transforms*; [Waterman 1976](https://doi.org/10.4064/sm-57-1-33-45), *On Lambda-bounded variation*; [Leśniewicz & Orlicz 1973](https://doi.org/10.4064/sm-45-1-71-109), *On generalized variations (II)*; [Perlman 1980](https://doi.org/10.4064/fm-105-3-199-211), *Functions of generalized variation*; [Belna 1980](https://doi.org/10.1090/s0002-9939-1980-0581000-5), *On ordered harmonic bounded variation*


### Weighted Total Variation and Weighted Perimeter by Duality

`PaperLib.Analysis.BoundedVariation.Weighted` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BoundedVariation/Weighted.lean) · 46 public theorems · 2 definitions · 878 lines

For an open set `Ω` of a finite-dimensional real inner product space `E`, a measure `μ`, and a real-valued weight function `f : E → ℝ`, the **weighted total variation** of `u : E → ℝ` on `Ω` is the extended supremum

**Main declarations**

- `TauCeti.weightedTotalVariationOn`, `TauCeti.weightedTotalVariationOn_def`, `TauCeti.ofReal_integral_le_weightedTotalVariationOn`, `TauCeti.weightedTotalVariationOn_le_iff`, `TauCeti.ofReal_abs_integral_le_weightedTotalVariationOn`: definition and duality API.
- `TauCeti.weightedTotalVariationOn_zero`, `TauCeti.weightedTotalVariationOn_neg`, `TauCeti.weightedTotalVariationOn_smul_of_nonneg`, `TauCeti.weightedTotalVariationOn_smul`, `TauCeti.weightedTotalVariationOn_smul_weight_of_nonneg`, `TauCeti.weightedTotalVariationOn_add_le`, `TauCeti.weightedTotalVariationOn_congr_ae`, `TauCeti.weightedTotalVariationOn_mono_weight`, `TauCeti.weightedTotalVariationOn_mono_weight_on`, `TauCeti.weightedTotalVariationOn_mono_opens`, `TauCeti.weightedTotalVariationOn_iSup_opens`, `TauCeti.weightedTotalVariationOn_const_one`, `TauCeti.weightedTotalVariationOn_const_of_nonneg`, `TauCeti.weightedTotalVariationOn_const_of_nonpos`, `TauCeti.weightedTotalVariationOn_add_const`, `TauCeti.weightedTotalVariationOn_const_fun`: structural, monotonicity, constant-weight, and Haar-invariance properties.
- `TauCeti.ofReal_mul_totalVariationOn_le_weightedTotalVariationOn`, `TauCeti.weightedTotalVariationOn_le_ofReal_mul_totalVariationOn`: two-sided comparison with the unweighted total variation `TauCeti.totalVariationOn`.
- `TauCeti.weightedPerimeterOn`, `TauCeti.weightedPerimeterOn_def`, `TauCeti.weightedPerimeterOn_eq_iSup`, `TauCeti.weightedPerimeterOn_empty`, `TauCeti.weightedPerimeterOn_univ`, `TauCeti.weightedPerimeterOn_compl`, `TauCeti.weightedPerimeterOn_congr_ae`, `TauCeti.weightedPerimeterOn_congr_of_inter_eq`, `TauCeti.weightedPerimeterOn_mono_opens`, `TauCeti.weightedPerimeterOn_mono_weight`, `TauCeti.weightedPerimeterOn_mono_weight_on`, `TauCeti.weightedPerimeterOn_const_one`, `TauCeti.weightedPerimeterOn_const_of_nonneg`, `TauCeti.weightedPerimeterOn_const_of_nonpos`, `TauCeti.ofReal_mul_perimeter_le_weightedPerimeterOn`, `TauCeti.weightedPerimeterOn_le_ofReal_mul_perimeter`: duality weighted perimeter and comparison with `TauCeti.perimeter`.
- `TauCeti.weightedTotalVariationOn_le_liminf`, `TauCeti.weightedTotalVariationOn_le_liminf_of_tendstoUniformlyOn`, `TauCeti.weightedPerimeterOn_le_liminf`, `TauCeti.weightedPerimeterOn_le_liminf_of_tendstoUniformlyOn`: joint lower semicontinuity under varying weights and `L¹_loc` (or local-in-measure) convergence.
- `TauCeti.weightedPerimeterOn_ball_one_add_norm_sq_witness` and `TauCeti.weightedTotalVariationOn_le_liminf_sharpness_witness`: non-trivial planar witnesses on `EuclideanSpace ℝ (Fin 2)` illustrating strict two-sided bounds and sharpness of the weight lower-bound hypothesis.

**Sources**: [Maggi 2012](https://doi.org/10.1017/cbo9781139108133), *Sets of Finite Perimeter and Geometric Variational Problems*; [Giusti 1984](https://doi.org/10.1007/978-1-4684-9486-0), *Minimal Surfaces and Functions of Bounded Variation*; [Ambrosio, Fusco & Pallara 2000](https://doi.org/10.1093/oso/9780198502456.001.0001), *Functions of Bounded Variation and Free Discontinuity Problems*; [Reshetnyak 1968](https://doi.org/10.1007/bf02196453), *Weak convergence of completely additive vector functions on a set*; [Anzellotti 1983](https://doi.org/10.1007/bf01781073), *Pairings between measures and bounded functions and compensated compactness*


