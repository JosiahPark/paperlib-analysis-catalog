# Interval Calculus

Area `PaperLib.Analysis.IntervalCalculus` of DeepMind's PaperLib: 11 modules, 1,143 public theorems, 164 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 119 | Metric, Algebraic, and Order Foundations for Compact Real Intervals |
| `BoxEnclosure` | 113 | Multivariate Interval Norms, Product Widths, and Box Enclosures |
| `CenterWidth` | 112 | Hausdorff Completeness, Center–Width Geometry, and Ishibuchi–Tanaka Orderings |
| `Dominance` | 235 | Generalized-Hukuhara Interval Algebra, Dominance Order, and Extended Intervals |
| `Extension` | 69 | Interval Extensions, Moore Optimality, and Rectangular Complex Intervals |
| `MarkovDeriv` | 30 | One-Dimensional Markov Calculus and Markov's Mean-Value Theorem |
| `Multivariate` | 24 | Multivariate Interval Calculus and Segment Mean-Value Inclusions |
| `NonnegInterval` | 119 | Hausdorff Metric Bridge and Nonnegative Compact Intervals |
| `SignedProduct` | 55 | LU Suprema/Infima, Weak Differentiability, and Signed gH-Inner Products |
| `Subdifferential` | 90 | Convexity, $gH$-Differentiability, $gH$-Subdifferentials, and Optimality |
| `Topology` | 177 | Metric Topology, Isometric Embeddings, and Convex Hulls on Intervals |

### Metric, Algebraic, and Order Foundations for Compact Real Intervals

`PaperLib.Analysis.IntervalCalculus.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/IntervalCalculus/Basic.lean) · 119 public theorems · 5 definitions · 892 lines

This module builds the foundational metric, scalar-action, multiplicative, Markov-difference, and componentwise-order infrastructure on Mathlib's canonical compact interval type `NonemptyInterval ℝ`:

1. **Metric and norm structure** (`NonemptyInterval.metricSpace`, `NonemptyInterval.instNorm`): the supremum metric `dist a b = max |a.fst - b.fst| |a.snd - b.snd|` induced from `ℝ × ℝ`, and the interval norm `‖a‖ = max |a.fst| |a.snd| = dist a 0`.
2. **Unordered interval constructor and Minkowski scalar action** (`NonemptyInterval.unordered`, `SMul ℝ (NonemptyInterval ℝ)`): the unordered closed interval `[a ∨ b] = [min a b, max a b]` coercing to `Set.uIcc a b`, together with scalar multiplication `c • a = unordered (c * a.fst) (c * a.snd)` satisfying `MulAction`, `DistribSMul`, `norm_smul`, `dist_smul`, `continuous_smul`, subdistributivity, and same-sign distributivity.
3. **Interval multiplication** (`Mul (NonemptyInterval ℝ)`): four-corner product enclosing pointwise multiplication `(a : Set ℝ) * (b : Set ℝ)`, with commutativity, associativity, and continuity.
4. **Markov difference** (`NonemptyInterval.markovSub`, `⊖ₘ`): `a ⊖ₘ b = unordered (a.fst - b.fst) (a.snd - b.snd)`, satisfying `a ⊖ₘ a = 0`, `0 ⊖ₘ a = (-1 : ℝ) • a = -a`, `‖a ⊖ₘ b‖ = dist a b`, equivariance under scalar multiplication and Minkowski translation, and continuity.
5. **Componentwise interval orderings** (`NonemptyInterval.compLe`, `NonemptyInterval.compStrictLe`, `NonemptyInterval.compLt`): partial, irreflexive-strict, and strong endpoint orderings, including the Markov difference equivalence `compLt a b ↔ compLt (a ⊖ₘ b) 0`, openness of `compLt`, and non-totality / non-cancellation separation witnesses.

**Main declarations**

- `NonemptyInterval.unordered`, `NonemptyInterval.coe_unordered`, `NonemptyInterval.mem_unordered`.
- `NonemptyInterval.metricSpace`, `NonemptyInterval.dist_eq`, `NonemptyInterval.instNorm`, `NonemptyInterval.norm_eq`, `NonemptyInterval.norm_eq_dist_zero`, `NonemptyInterval.toProd_isometry`.
- `NonemptyInterval.instSMulReal`, `NonemptyInterval.instDistribSMulReal`, `NonemptyInterval.mem_smul_iff`, `NonemptyInterval.coe_smul`, `NonemptyInterval.norm_smul`, `NonemptyInterval.dist_smul`, `NonemptyInterval.continuous_smul`.
- `NonemptyInterval.instMulReal`, `NonemptyInterval.coe_mul`, `NonemptyInterval.mem_mul_of_mem`, `NonemptyInterval.pure_mul`, `NonemptyInterval.continuous_mul`.
- `NonemptyInterval.markovSub`, `NonemptyInterval.markovSub_self`, `NonemptyInterval.zero_markovSub`, `NonemptyInterval.zero_markovSub_eq_neg`, `NonemptyInterval.norm_markovSub`, `NonemptyInterval.smul_markovSub`, `NonemptyInterval.add_markovSub_add`, `NonemptyInterval.continuous_markovSub`.
- `NonemptyInterval.compLe`, `NonemptyInterval.compStrictLe`, `NonemptyInterval.compLt`, `NonemptyInterval.compLt_iff_markovSub_compLt_zero`, `NonemptyInterval.isOpen_compLt_left`, `NonemptyInterval.not_compLe_total`, `NonemptyInterval.exists_add_neg_ne_zero`.

**Literature-linked results**

- *theorem, close match* — Proves metric completeness, inclusion monotonicity, and arithmetic/order laws on compact real intervals. (119 declarations; Markov 1979; Stefanini & Bede 2008)

**Sources**: [Moore 1979](https://doi.org/10.1137/1.9781611970906), *Methods and Applications of Interval Analysis*; [Moore, Kearfott & Cloud 2009](https://doi.org/10.1137/1.9780898717716), *Introduction to Interval Analysis*; [Markov 1979](https://doi.org/10.1007/bf02265313), *Calculus for interval functions of a real variable*; [Stefanini & Bede 2008](https://doi.org/10.1016/j.na.2008.12.005), *Generalized Hukuhara differentiability of interval-valued functions and interval differential equations*


### Multivariate Interval Norms, Product Widths, and Box Enclosures

`PaperLib.Analysis.IntervalCalculus.BoxEnclosure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/IntervalCalculus/BoxEnclosure.lean) · 113 public theorems · 27 definitions · 1,213 lines

This module extends `PaperLib.Analysis.IntervalCalculus.Extension` with:

1. Interval absolute value `absInterval`, nonnegative interval power `rpowInterval`, and `absRpowInterval`, with set equality, inclusion monotonicity, and mean-value width bounds.
2. Interval linear algebra (`pureVec`, `pureMat`, `diagMat`, `matMul`, `matMulVec`, `matHadamard`), box width `boxWidth`, matrix width `matWidth`, row-sum and column-sum norms `matRowSumNorm`, `matColSumNorm`, `realMatRowSumNorm`, norm submultiplicativity, and sharp product-width bounds.
3. Multivariate box enclosures (`IsBoxIntervalEnclosure`), interval extensions (`IsBoxIntervalExtension`), Moore's Fundamental Theorem of Interval Analysis on boxes, and box Hölder continuity (`IsBoxHolder`, `IsBoxHolder₁`, `IsBoxMatHolder`) closed under arithmetic, powers, and composition.
4. Box vertices `boxVertex` and the convex-hull identity `convexHull ℝ (boxVertices K) = boxSet K`.

**Main declarations**

- `NonemptyInterval.absInterval`, `NonemptyInterval.rpowInterval`, `NonemptyInterval.absRpowInterval`, `NonemptyInterval.length_absInterval_le`, `NonemptyInterval.length_absRpowInterval_le`.
- `NonemptyInterval.boxWidth`, `NonemptyInterval.matWidth`, `NonemptyInterval.matRowSumNorm`, `NonemptyInterval.matColSumNorm`, `NonemptyInterval.realMatRowSumNorm`, `NonemptyInterval.matMul`, `NonemptyInterval.matMulVec`, `NonemptyInterval.length_linComb`, `NonemptyInterval.matWidth_mul_le`, `NonemptyInterval.matRowSumNorm_mul_le`.
- `NonemptyInterval.IsBoxIntervalEnclosure`, `NonemptyInterval.IsBoxIntervalExtension`, `NonemptyInterval.isBoxIntervalEnclosure_of_extension_of_mono`, `NonemptyInterval.IsBoxHolder`.
- `NonemptyInterval.boxVertex`, `NonemptyInterval.boxVertices`, `NonemptyInterval.convexHull_boxVertices_eq_boxSet`.

**Literature-linked results**

- *theorem, close match* — Proves multivariate interval enclosure theorems, product-width estimates, and box mean-value bounds. (113 declarations; Markov 1979; Stefanini & Bede 2008; Chanas & Kuchta 1996)

**Sources**: [Moore 1979](https://doi.org/10.1137/1.9781611970906), *Methods and Applications of Interval Analysis*; [Neumaier 1991](https://doi.org/10.1017/cbo9780511526473), *Interval Methods for Systems of Equations*; [Markov 1979](https://doi.org/10.1007/bf02265313), *Calculus for interval functions of a real variable*; [Stefanini & Bede 2008](https://doi.org/10.1016/j.na.2008.12.005), *Generalized Hukuhara differentiability of interval-valued functions and interval differential equations*; [Chanas & Kuchta 1996](https://doi.org/10.1016/0377-2217(95)00055-0), *Multiobjective programming in optimization of interval objective functions: A generalized approach*


### Hausdorff Completeness, Center–Width Geometry, and Ishibuchi–Tanaka Orderings

`PaperLib.Analysis.IntervalCalculus.CenterWidth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/IntervalCalculus/CenterWidth.lean) · 112 public theorems · 8 definitions · 888 lines

This module develops metric completeness, Hausdorff-distance identification, center–width coordinates, Ishibuchi–Tanaka orderings, and regularity characterizations for compact real intervals `NonemptyInterval ℝ`:

1. **Completeness, generalized Hukuhara characterization, and Hausdorff distance**: completeness of `NonemptyInterval ℝ` (`NonemptyInterval.completeSpace`), the Stefanini–Bede generalized Hukuhara equivalence `p = a ⊖ₘ b ↔ a = b + p ∨ b = a + (-1 : ℝ) • p` (`NonemptyInterval.eq_markovSub_iff`), and equality of `Metric.hausdorffDist (a : Set ℝ) b` with `dist a b` and `‖a ⊖ₘ b‖` (`NonemptyInterval.hausdorffDist_coe`, `NonemptyInterval.hausdorffDist_coe_eq_norm_markovSub`).
2. **Center–width coordinates and constructors**: midpoint `center`, half-length `width`, `ofCenterWidth c w hw = [c - w, c + w]`, and `ofZeroRight r hr = [0, r]`, with endpoint reconstruction, extensionality, and exact formulas under addition, finite sums, scalar multiplication, Markov subtraction, norm (`‖a‖ = |a.center| + a.width`), and distance (`dist a b = |a.center - b.center| + |a.width - b.width|`).
3. **Ishibuchi–Tanaka center–width orderings** (`leCW` `≼cw`, `ltCW` `≺cw`): partial and strict order laws, closed/open sections, translation invariance, finite-sum monotonicity, and nonnegative/positive scalar-multiplication preservation and order-embedding equivalences.
4. **Regularity of interval-valued maps** (`IsCWLowerSemicontinuous`, `IsCWLowerSemicontinuousOn`, continuity, `LocallyLipschitz`): cone closure, closedness of `leCW`-sublevel sets, endpoint and center–width characterizations of continuity and local Lipschitz continuity, and non-vacuity separation witnesses.

**Main declarations**

- `NonemptyInterval.completeSpace`, `NonemptyInterval.eq_markovSub_iff`, `NonemptyInterval.eq_markovSub_iff_sub`, `NonemptyInterval.hausdorffDist_coe`, `NonemptyInterval.hausdorffDist_coe_eq_norm_markovSub`, `NonemptyInterval.tendsto_iff_hausdorffDist_tendsto_zero`.
- `NonemptyInterval.center`, `NonemptyInterval.width`, `NonemptyInterval.ofCenterWidth`, `NonemptyInterval.ofZeroRight`, `NonemptyInterval.ext_center_width`, `NonemptyInterval.center_smul`, `NonemptyInterval.width_smul`, `NonemptyInterval.center_markovSub`, `NonemptyInterval.width_markovSub`, `NonemptyInterval.norm_eq_abs_center_add_width`, `NonemptyInterval.dist_eq_abs_center_sub_add_abs_width_sub`, `NonemptyInterval.lipschitzWith_one_center`, `NonemptyInterval.lipschitzWith_one_width`, `NonemptyInterval.tendsto_iff_center_width`.
- `NonemptyInterval.leCW`, `NonemptyInterval.ltCW`, `NonemptyInterval.leCW_add_iff_right`, `NonemptyInterval.ltCW_add_iff_right`, `NonemptyInterval.leCW_sum`, `NonemptyInterval.ltCW_sum`, `NonemptyInterval.leCW_smul_of_nonneg`, `NonemptyInterval.ltCW_smul_of_pos`, `NonemptyInterval.leCW_smul_iff_of_pos`, `NonemptyInterval.ltCW_smul_iff_of_pos`.
- `NonemptyInterval.IsCWLowerSemicontinuous`, `NonemptyInterval.IsCWLowerSemicontinuousOn`, `NonemptyInterval.IsCWLowerSemicontinuous.isClosed_leCW`, `NonemptyInterval.continuous_iff_center_and_width`, `NonemptyInterval.continuous_iff_endpoints`, `NonemptyInterval.locallyLipschitz_iff_forall_exists_pos`, `NonemptyInterval.locallyLipschitz_iff_endpoints`, `NonemptyInterval.locallyLipschitz_iff_center_and_width`.
- `NonemptyInterval.not_leCW_total`, `NonemptyInterval.exists_compLe_not_leCW_and_leCW_not_compLe`, `NonemptyInterval.exists_isCWLowerSemicontinuous_not_continuous`.

**Literature-linked results**

- *theorem, close match* — Proves Hausdorff metric completeness and algebraic/geometric properties of midpoint-width coordinates and Ishibuchi-Tanaka orderings. (112 declarations; Chanas & Kuchta 1996; Stefanini & Bede 2008)

**Sources**: [Moore, Kearfott & Cloud 2009](https://doi.org/10.1137/1.9780898717716), *Introduction to Interval Analysis*; [Neumaier 1991](https://doi.org/10.1017/cbo9780511526473), *Interval Methods for Systems of Equations*; [Chanas & Kuchta 1996](https://doi.org/10.1016/0377-2217(95)00055-0), *Multiobjective programming in optimization of interval objective functions: A generalized approach*; [Stefanini & Bede 2008](https://doi.org/10.1016/j.na.2008.12.005), *Generalized Hukuhara differentiability of interval-valued functions and interval differential equations*


### Generalized-Hukuhara Interval Algebra, Dominance Order, and Extended Intervals

`PaperLib.Analysis.IntervalCalculus.Dominance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/IntervalCalculus/Dominance.lean) · 235 public theorems · 28 definitions · 1,416 lines

Flags: 2 formalization caveats

Algebraic and order-theoretic foundations for generalized-Hukuhara ($gH$) interval calculus on `NonemptyInterval ℝ` ($I(\mathbb{R})$), `WithTop (WithBot (NonemptyInterval ℝ))` ($\overline{I(\mathbb{R})}$), `WithTop (NonemptyInterval ℝ)` ($I_+(\mathbb{R})$), and `ι → NonemptyInterval ℝ` ($I(\mathbb{R})^\iota$).

**Main declarations**

- `NonemptyInterval.smulReal`, `NonemptyInterval.mulReal`, `NonemptyInterval.ghSub`, `NonemptyInterval.ghSub_eq_iff_add_or_sub`, `NonemptyInterval.smulReal_add`, `NonemptyInterval.smulReal_smulReal`, `NonemptyInterval.add_smulReal_of_mul_nonneg`, `NonemptyInterval.smulReal_ghSub`, `NonemptyInterval.mulReal_assoc`.
- `NonemptyInterval.domLe`, `NonemptyInterval.domLt`, `NonemptyInterval.strongDomLt`, `NonemptyInterval.Comparable`, `IntervalDominance` (`≼`, `≺`), `NonemptyInterval.domLe_refl`, `NonemptyInterval.domLe_trans`, `NonemptyInterval.domLe_antisymm`, `NonemptyInterval.domLt_iff_domLe_and_ne`, `NonemptyInterval.domLt_trans`, `NonemptyInterval.domLt_irrefl`, `NonemptyInterval.domLt_asymm`, `NonemptyInterval.domLe_add`, `NonemptyInterval.add_domLe_add`, `NonemptyInterval.smulReal_domLe_of_nonneg`, `NonemptyInterval.domLe_ghSub_of_add_domLe_add`, `NonemptyInterval.ghSub_domLe_of_domLe_add`, `NonemptyInterval.ghSub_domLe_ghSub_left`, `NonemptyInterval.ghSub_domLe_ghSub_right`.
- `NonemptyInterval.sInfDom`, `NonemptyInterval.sSupDom`, `NonemptyInterval.finsetMaxDom`, `NonemptyInterval.finsetMinDom`, `NonemptyInterval.finsetMaxDom_mem_image`, `NonemptyInterval.finsetMinDom_mem_image`.
- `NonemptyInterval.ExtInterval`, `NonemptyInterval.toExt`, `NonemptyInterval.toExtOfWithTop`, `NonemptyInterval.extDomLe`, `NonemptyInterval.extDomLt`, `NonemptyInterval.extAdd`, `NonemptyInterval.extSmulReal`, `NonemptyInterval.extGhSub`, `NonemptyInterval.extInf`, `NonemptyInterval.extSup`.
- `NonemptyInterval.piDomLe`, `NonemptyInterval.piDomLt`, `NonemptyInterval.piGhSub`, `NonemptyInterval.piSmulReal`, `NonemptyInterval.piDotInterval`, `NonemptyInterval.piDotInterval_add_right`, `NonemptyInterval.smulReal_neg_one_piDotInterval`, `NonemptyInterval.piDotInterval_smulReal`, `NonemptyInterval.piDotInterval_piSmulReal`, `NonemptyInterval.domLe_piDotInterval_of_piDomLe`.

**Literature-linked results**

- *theorem, close match* — Proves lattice completeness, generalized Hukuhara algebraic identities, and dominance-order calculus. (235 declarations; Stefanini & Bede 2008; Chalco-Cano, Maqui-Huamán, Silva & Jiménez-Gamero 2019; Qiu 2020)

**Sources**: [Moore 1979](https://doi.org/10.1137/1.9781611970906), *Methods and Applications of Interval Analysis*; [Neumaier 1991](https://doi.org/10.1017/cbo9780511526473), *Interval Methods for Systems of Equations*; [Stefanini & Bede 2008](https://doi.org/10.1016/j.na.2008.12.005), *Generalized Hukuhara differentiability of interval-valued functions and interval differential equations*; [Chalco-Cano, Maqui-Huamán, Silva & Jiménez-Gamero 2019](https://doi.org/10.1016/j.fss.2019.04.006), *Algebra of generalized Hukuhara differentiable interval-valued functions: review and new properties*; [Qiu 2020](https://doi.org/10.1016/j.fss.2020.07.012), *The generalized Hukuhara differentiability of interval-valued function is not fully equivalent to the one-sided differentiability of its endpoint functions*


### Interval Extensions, Moore Optimality, and Rectangular Complex Intervals

`PaperLib.Analysis.IntervalCalculus.Extension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/IntervalCalculus/Extension.lean) · 69 public theorems · 27 definitions · 1,185 lines

This module extends `PaperLib.Analysis.IntervalCalculus.Basic` with set-valued real interval arithmetic and division, multivariate interval boxes and united extensions, algebraic interval expressions with Moore's conservatism and single-occurrence optimality theorems, and rectangular complex intervals with exact amplitude and argument ranges:

1. **Set-valued interval operations and division**: exact set equality for `+`, `-`, reciprocal, and division away from `0`, together with inclusion monotonicity.
2. **Interval boxes, united extensions, and coordinate ranges**: compactness, preconnectedness, and monotonicity of `boxSet`, equivalence of `unitedExtensionSet` with set images, and tightness of `intervalRange` on compact preconnected sets.
3. **Algebraic interval expressions and Moore's theorems**: natural interval extensions, inclusion monotonicity, Moore's conservatism (`unitedExtensionBox_subset_evalInterval`), single-occurrence optimality (`coe_evalInterval_eq_unitedExtensionBox`), and concrete dependency vs. optimality witnesses.
4. **Rectangular complex intervals**: `ComplexInterval`, exact 4-case `amplitudeInterval`, vertex- extremum criterion for `argSet` away from the negative real branch cut, split-interval branch-cut decomposition, and concrete amplitude and branch-cut witnesses.

**Main declarations**

- `NonemptyInterval`: `coe_add`, `coe_sub`, `invOfNotMemZero`, `divOfNotMemZero`, `coe_invOfNotMemZero`, `coe_divOfNotMemZero`, `add_mono_interval`, `sub_mono_interval`, `mul_mono_interval`, `divOfNotMemZero_mono`, `boxSet`, `boxSet_mono`, `isCompact_boxSet`, `isPreconnected_boxSet`, `boxSet_nonempty`, `IsInclusionMonotonic`, `IsInclusionMonotonic₁`, `unitedExtensionSet`, `unitedExtensionBox`, `unitedExtensionSet_eq_image`, `unitedExtensionBox_eq_image`, `unitedExtensionSet_mono`, `intervalRange`, `subset_intervalRange`, `intervalRange_min`, `coe_intervalRange_of_isPreconnected`.
- `NonemptyInterval.IntervalExpr`: `evalReal`, `WellDefinedOn`, `evalInterval`, `evalInterval_mono`, `unitedExtensionBox_subset_evalInterval`, `vars`, `NoRepeatedVars`, `coe_evalInterval_eq_unitedExtensionBox`, `intervalRange_eq_evalInterval`, `exists_nonoptimal_repeated_expr`, `exists_optimal_linear_expr`.
- `ComplexInterval`: `pure`, `vertices`, `coe_add`, `coe_sub`, `smulReal`, `mem_smulReal_of_mem`, `intervalRange`, `subset_intervalRange`, `intervalRange_min`, `amplitudeSet`, `amplitudeInterval`, `coe_amplitudeInterval`, `argSet`, `minVertexArg`, `maxVertexArg`, `argSet_eq_Icc_vertices_iff`, `argSet_branchCut_eq`, `exists_amplitude_witness`, `exists_arg_branchCut_witness`.

**Literature-linked results**

- *theorem, close match* — Proves Moore's fundamental theorem of interval analysis, single-occurrence optimality, and complex rectangular range formulas. (69 declarations; Markov 1979; Chanas & Kuchta 1996)

**Sources**: [Moore 1979](https://doi.org/10.1137/1.9781611970906), *Methods and Applications of Interval Analysis*; [Moore, Kearfott & Cloud 2009](https://doi.org/10.1137/1.9780898717716), *Introduction to Interval Analysis*; [Markov 1979](https://doi.org/10.1007/bf02265313), *Calculus for interval functions of a real variable*; [Chanas & Kuchta 1996](https://doi.org/10.1016/0377-2217(95)00055-0), *Multiobjective programming in optimization of interval objective functions: A generalized approach*


### One-Dimensional Markov Calculus and Markov's Mean-Value Theorem

`PaperLib.Analysis.IntervalCalculus.MarkovDeriv` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/IntervalCalculus/MarkovDeriv.lean) · 30 public theorems · 6 definitions · 774 lines

Flags: 1 formalization caveat

This module develops one-dimensional interval differentiation in the sense of Markov (1979) for functions `f : ℝ → NonemptyInterval ℝ`:

1. **Markov derivative** (`HasMarkovDerivWithinAt`, `HasMarkovDerivAt`, `MarkovDifferentiableAt`, `MarkovDifferentiableOn`, `markovDerivWithin`, `markovDeriv`): convergence of the Markov difference quotient `(y - x)⁻¹ • (f y ⊖ₘ f x)` in the supremum metric on `NonemptyInterval ℝ`.
2. **Uniqueness, continuity, midpoint differentiability, and algebra**: uniqueness of Markov derivatives, continuity at points of Markov differentiability (`HasMarkovDerivAt.continuousAt`), ordinary differentiability of the midpoint `t ↦ ((f t).fst + (f t).snd) / 2`, affine reparametrization (`HasMarkovDerivAt.comp_affine`), and the endpoint-differentiability bridge (`HasMarkovDerivAt.of_endpoints`, `HasMarkovDerivAt.of_unordered_endpoints`) including crossing points where the endpoint functions meet.
3. **Metric and remainder characterizations**: equivalence of `HasMarkovDerivAt` with `dist (f (x + h) ⊖ₘ f x) (h • f') = o(|h|)` and with the Markov-remainder expansion `(f (x + h) ⊖ₘ f x) ⊖ₘ (h • f') = |h| • E h` (`E h → 0`), alongside separating counterexamples to unscaled and Minkowski-additive remainder formulations.
4. **Markov's Mean-Value Theorem** (`markovSub_subset_iUnion_smul_markovDeriv_Ioo`, `markovSub_subset_iUnion_smul_markovDeriv_Icc`): for `p < q`, `ContinuousOn f (Set.Icc p q)`, and `∀ ξ ∈ Set.Ioo p q, HasMarkovDerivAt f (f' ξ) ξ`, `f q ⊖ₘ f p ⊆ ⋃ ξ ∈ Set.Ioo p q, (q - p) • f' ξ`.

**Main declarations**

- `NonemptyInterval.HasMarkovDerivWithinAt`, `NonemptyInterval.HasMarkovDerivAt`, `NonemptyInterval.MarkovDifferentiableAt`, `NonemptyInterval.MarkovDifferentiableOn`, `NonemptyInterval.markovDerivWithin`, `NonemptyInterval.markovDeriv`.
- `NonemptyInterval.HasMarkovDerivAt.unique`, `NonemptyInterval.HasMarkovDerivAt.continuousAt`, `NonemptyInterval.HasMarkovDerivAt.midpoint_hasDerivAt`, `NonemptyInterval.HasMarkovDerivAt.of_endpoints`, `NonemptyInterval.HasMarkovDerivAt.of_unordered_endpoints`, `NonemptyInterval.HasMarkovDerivAt.comp_affine`.
- `NonemptyInterval.hasMarkovDerivAt_iff_tendsto_dist`, `NonemptyInterval.hasMarkovDerivAt_iff_markovSub_remainder`.
- `NonemptyInterval.exists_continuous_not_hasMarkovDerivAt`, `NonemptyInterval.exists_hasMarkovDerivAt_no_add_remainder`.
- `NonemptyInterval.markovSub_subset_iUnion_smul_markovDeriv_Ioo`, `NonemptyInterval.markovSub_subset_iUnion_smul_markovDeriv_Icc`.

**Literature-linked results**

- *theorem, exact match* — Proves Markov's calculus rules and Markov's mean-value inclusion theorem for interval-valued functions. (30 declarations; Markov 1979; Chalco-Cano, Rufián-Lizana, Román-Flores & Jiménez-Gamero 2012)

**Sources**: [Moore 1979](https://doi.org/10.1137/1.9781611970906), *Methods and Applications of Interval Analysis*; [Neumaier 1991](https://doi.org/10.1017/cbo9780511526473), *Interval Methods for Systems of Equations*; [Markov 1979](https://doi.org/10.1007/bf02265313), *Calculus for interval functions of a real variable*; [Stefanini & Bede 2008](https://doi.org/10.1016/j.na.2008.12.005), *Generalized Hukuhara differentiability of interval-valued functions and interval differential equations*; [Chalco-Cano, Rufián-Lizana, Román-Flores & Jiménez-Gamero 2012](https://doi.org/10.1016/j.fss.2012.12.004), *Calculus for interval-valued functions using generalized Hukuhara derivative and applications*


### Multivariate Interval Calculus and Segment Mean-Value Inclusions

`PaperLib.Analysis.IntervalCalculus.Multivariate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/IntervalCalculus/Multivariate.lean) · 24 public theorems · 10 definitions · 542 lines

This module extends one-dimensional Markov calculus (`PaperLib.Analysis.IntervalCalculus.MarkovDeriv`) to normed vector spaces and Euclidean spaces `EuclideanSpace ℝ (Fin n)`:

1. **Directional and partial Markov derivatives** (`HasMarkovLineDerivAt`, `HasIntervalPartialDerivAt`, `IntervalPartialDifferentiableAt`, `intervalPartialDeriv`, `intervalGrad`): directional differentiation along `t ↦ F (x + t • v)` at `0`, coordinate partial derivatives along `EuclideanSpace.single i 1`, and the interval gradient vector.
2. **Endpoint differentiability vs. metric Markov--Fr\'echet differentiability** (`IsEndpointDiffAt`, `IsEndpointDiffOn`, `IsEndpointC1On`, `HasMarkovFDerivAt`, `ContMarkovDiffOn`): proves that endpoint differentiability yields `∂ᵢ F(x) = [∂ᵢ F̲(x) ∨ ∂ᵢ F̅(x)]` and preserves continuity of partial derivatives under `C¹` endpoints, while metric Markov--Fr\'echet differentiability controls the full box-sum linear approximation `dist (F (x + h) ⊖ₘ F x) (∑ i, h i • g i) = o(‖h‖)`.
3. **Multivariate segment Mean-Value Inclusions**: establishes the line-segment inclusion `F v ⊖ₘ F u ⊆ ⋃ c ∈ segment ℝ u v, ∑ i, (v i - u i) • ∂ᵢ F(c)` under **both** metric Markov--Fr\'echet differentiability (`markovSub_subset_iUnion_lineSegment_of_hasMarkovFDerivAt`) and endpoint differentiability (`markovSub_subset_iUnion_lineSegment_of_isEndpointDiffOn`).
4. **Directional vs. box-sum separation witness**: on `EuclideanSpace ℝ (Fin 2)`, the smooth endpoint-differentiable function `F(x₁, x₂) = [0, (x₁ - x₂)² + 1]` has a strict directional derivative inclusion `0 ⊂ [-2, 2]` along `(1, 1)` at `(1, 0)` and is not metric Markov--Fr\'echet differentiable (`not_hasMarkovFDerivAt_quadraticGap`).

**Main declarations**

- `NonemptyInterval.HasMarkovLineDerivAt`, `NonemptyInterval.HasIntervalPartialDerivAt`, `NonemptyInterval.IntervalPartialDifferentiableAt`, `NonemptyInterval.intervalPartialDeriv`, `NonemptyInterval.intervalGrad`.
- `NonemptyInterval.IsEndpointDiffAt`, `NonemptyInterval.IsEndpointDiffOn`, `NonemptyInterval.IsEndpointC1On`, `NonemptyInterval.IsEndpointDiffAt.hasIntervalPartialDerivAt`, `NonemptyInterval.IsEndpointC1On.continuousOn_intervalPartialDeriv`.
- `NonemptyInterval.HasMarkovFDerivAt`, `NonemptyInterval.ContMarkovDiffOn`, `NonemptyInterval.HasMarkovFDerivAt.hasMarkovLineDerivAt`.
- `NonemptyInterval.markovSub_subset_iUnion_lineSegment_of_hasMarkovFDerivAt`, `NonemptyInterval.markovSub_subset_iUnion_lineSegment_of_isEndpointDiffOn`.
- `NonemptyInterval.not_hasMarkovFDerivAt_quadraticGap`.

**Literature-linked results**

- *theorem, close match* — Proves linearity, partial-derivative compatibility, and segment mean-value inclusion theorems in several variables. (24 declarations; Markov 1979; Ghosh, Chauhan, Mesiar & Debnath 2019)

**Sources**: [Moore, Kearfott & Cloud 2009](https://doi.org/10.1137/1.9780898717716), *Introduction to Interval Analysis*; [Neumaier 1991](https://doi.org/10.1017/cbo9780511526473), *Interval Methods for Systems of Equations*; [Markov 1979](https://doi.org/10.1007/bf02265313), *Calculus for interval functions of a real variable*; [Ghosh, Chauhan, Mesiar & Debnath 2019](https://doi.org/10.1016/j.ins.2019.09.023), *Generalized Hukuhara Gateaux and Frechet derivatives of interval-valued functions and their application in optimization with interval-valued functions*


### Hausdorff Metric Bridge and Nonnegative Compact Intervals

`PaperLib.Analysis.IntervalCalculus.NonnegInterval` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/IntervalCalculus/NonnegInterval.lean) · 119 public theorems · 12 definitions · 848 lines

Flags: 1 formalization caveat

This module bridges the endpoint supremum metric on compact real intervals `NonemptyInterval ℝ` with Mathlib's Hausdorff distance `Metric.hausdorffDist`, establishes metric completeness and componentwise lattice laws on `NonemptyInterval ℝ`, and develops the metric, `ℝ≥0`-semimodule, multiplicative, order-theoretic, and infinite-series API on `NonemptyInterval ℝ≥0`.

**Main declarations**

- `NonemptyInterval.hausdorffDist_coe_eq_dist`, `NonemptyInterval.hausdorffDist_coe_zero`, `NonemptyInterval.dist_zero_left_of_nonneg`, `NonemptyInterval.norm_of_nonneg`, `NonemptyInterval.completeSpace`, `NonemptyInterval.compInf`, `NonemptyInterval.compSup`.
- `NonemptyInterval.toRealInterval`, `NonemptyInterval.metricSpaceNNReal`, `NonemptyInterval.completeSpaceNNReal`, `NonemptyInterval.instNormNNReal`, `NonemptyInterval.dist_nnreal_eq`, `NonemptyInterval.norm_nnreal_eq`, `NonemptyInterval.norm_nnreal_eq_dist_zero`, `NonemptyInterval.dist_nnreal_add_le`, `NonemptyInterval.dist_nnreal_sum_le`, `NonemptyInterval.tendsto_nnreal_iff_endpoints`, `NonemptyInterval.tendsto_nnreal_iff_coe_endpoints`.
- `NonemptyInterval.instSMulNNReal`, `NonemptyInterval.smul_nnreal_def`, `NonemptyInterval.instMulActionNNReal`, `NonemptyInterval.instDistribSMulNNReal`, `NonemptyInterval.instModuleNNReal`, `NonemptyInterval.add_smul_nnreal`, `NonemptyInterval.toRealInterval_mul`, `NonemptyInterval.norm_mul_nnreal`, `NonemptyInterval.dist_mul_nnreal_le`.
- `NonemptyInterval.compLeNNReal`, `NonemptyInterval.compInfNNReal`, `NonemptyInterval.compSupNNReal`, `NonemptyInterval.exists_compLeNNReal_and_not_le`, `NonemptyInterval.exists_le_and_not_compLeNNReal`, `NonemptyInterval.compLeNNReal_iff_le_of_fst_eq_zero`, `NonemptyInterval.compiInfNNReal`, `NonemptyInterval.compiSupNNReal`, `NonemptyInterval.compLiminfNNReal`.
- `NonemptyInterval.HasIntervalSum`, `NonemptyInterval.IntervalSummable`, `NonemptyInterval.intervalTsum`, `NonemptyInterval.hasIntervalSum_iff_endpoints`, `NonemptyInterval.hasIntervalSum_nat_iff_tendsto_range`, `NonemptyInterval.intervalSummable_iff_summable_snd`, `Equiv.hasIntervalSum_iff`, `NonemptyInterval.setOf_selection_hasSum_eq`.

**Literature-linked results**

- *theorem, close match* — Proves isometric identification of endpoint supremum metric with Hausdorff distance and interval series convergence criteria. (119 declarations; Stefanini & Bede 2008; Chalco-Cano, Maqui-Huamán, Silva & Jiménez-Gamero 2019)

**Sources**: [Moore 1979](https://doi.org/10.1137/1.9781611970906), *Methods and Applications of Interval Analysis*; [Neumaier 1991](https://doi.org/10.1017/cbo9780511526473), *Interval Methods for Systems of Equations*; [Stefanini & Bede 2008](https://doi.org/10.1016/j.na.2008.12.005), *Generalized Hukuhara differentiability of interval-valued functions and interval differential equations*; [Chalco-Cano, Maqui-Huamán, Silva & Jiménez-Gamero 2019](https://doi.org/10.1016/j.fss.2019.04.006), *Algebra of generalized Hukuhara differentiable interval-valued functions: review and new properties*


### LU Suprema/Infima, Weak Differentiability, and Signed gH-Inner Products

`PaperLib.Analysis.IntervalCalculus.SignedProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/IntervalCalculus/SignedProduct.lean) · 55 public theorems · 12 definitions · 999 lines

Paper-independent interval dominance order completeness, monotone/homogeneous interval maps, weak endpoint differentiability, Euclidean partial $gH$-derivatives and $gH$-gradients, and the signed vector--interval $gH$-inner product on `NonemptyInterval ℝ` ($I(\mathbb{R})$) built on `PaperLib.Analysis.IntervalCalculus.Subdifferential`.

**Main declarations**

- Dominance linear combinations and strict convex-combination cancellation: `NonemptyInterval.domLe_linear_combination`, `NonemptyInterval.domLt_iff_three_cases`, `NonemptyInterval.domLt_of_domLt_convex_combo`, `NonemptyInterval.sum_smulReal_of_nonneg`.
- Dominance extrema, bounds, completeness, and monotone/homogeneous maps: `NonemptyInterval.IsLUMax`, `NonemptyInterval.IsLULB`, `NonemptyInterval.IsLUUB`, `NonemptyInterval.IsLUInf`, `NonemptyInterval.IsLUSup`, `NonemptyInterval.isLUInf_iff_isGLB`, `NonemptyInterval.isLUSup_iff_isLUB`, `NonemptyInterval.isLUInf_sInfDom`, `NonemptyInterval.isLUSup_sSupDom`, `NonemptyInterval.exists_isLUInf`, `NonemptyInterval.exists_isLUSup`, `NonemptyInterval.IsLUSup.smulReal_of_nonneg`, `NonemptyInterval.IsLUSup.add`, `NonemptyInterval.IsLUMonotone`, `NonemptyInterval.IsPosHomogeneous`, `NonemptyInterval.isLUMonotone_smulReal_of_nonneg`, `NonemptyInterval.isPosHomogeneous_smulReal`.
- Weak endpoint differentiability and Euclidean $gH$-gradient bridge: `NonemptyInterval.IsWeaklyDifferentiableAt`, `NonemptyInterval.IsWeaklyDifferentiableOn`, `NonemptyInterval.IsWeaklyDifferentiableAt.hasGHDerivAt`, `NonemptyInterval.ghDifferentiableAt_abs_not_weakly`, `NonemptyInterval.hasGHPartialDerivAt_euclidean_iff`, `NonemptyInterval.ghPartialDerivEuclidean`, `NonemptyInterval.ghGradEuclidean`, `NonemptyInterval.IsWeaklyDifferentiableAt.hasGHPartialDerivAt`, `NonemptyInterval.IsWeaklyDifferentiableAt.ghPartialDerivEuclidean_eq`, `NonemptyInterval.IsWeaklyDifferentiableAt.ghGradEuclidean_apply_eq`.
- Signed vector--interval $gH$-inner product and endpoint collapse regimes: `NonemptyInterval.ghInner`, `NonemptyInterval.ghInner_zero_left`, `NonemptyInterval.ghInner_zero_right`, `NonemptyInterval.ghInner_neg_left`, `NonemptyInterval.ghInner_eq_piDotInterval_of_nonneg`, `NonemptyInterval.ghInner_of_uniform_order`, `NonemptyInterval.ghInner_ghGradEuclidean_of_uniform_order`, `NonemptyInterval.ghInner_ghGradEuclidean_fin_one`, `NonemptyInterval.ghInner_ghGradEuclidean_of_gradient_eq`, `NonemptyInterval.exists_ghInner_ghGradEuclidean_ne_endpoints`.

**Literature-linked results**

- *theorem, close match* — Proves LU completeness, partial gH-gradient calculus, and signed gH-inner product inequalities. (55 declarations; Stefanini & Bede 2008; Qiu 2020; Ghosh, Chauhan, Mesiar & Debnath 2019)

**Sources**: [Moore, Kearfott & Cloud 2009](https://doi.org/10.1137/1.9780898717716), *Introduction to Interval Analysis*; [Neumaier 1991](https://doi.org/10.1017/cbo9780511526473), *Interval Methods for Systems of Equations*; [Stefanini & Bede 2008](https://doi.org/10.1016/j.na.2008.12.005), *Generalized Hukuhara differentiability of interval-valued functions and interval differential equations*; [Qiu 2020](https://doi.org/10.1016/j.fss.2020.07.012), *The generalized Hukuhara differentiability of interval-valued function is not fully equivalent to the one-sided differentiability of its endpoint functions*; [Ghosh, Chauhan, Mesiar & Debnath 2019](https://doi.org/10.1016/j.ins.2019.09.023), *Generalized Hukuhara Gateaux and Frechet derivatives of interval-valued functions and their application in optimization with interval-valued functions*


### Convexity, $gH$-Differentiability, $gH$-Subdifferentials, and Optimality

`PaperLib.Analysis.IntervalCalculus.Subdifferential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/IntervalCalculus/Subdifferential.lean) · 90 public theorems · 16 definitions · 1,453 lines

Flags: 2 formalization caveats

Interval-valued convex analysis, $gH$-differentiability, Fr\'echet $gH$-gradients, $gH$-directional derivatives, $gH$-subdifferentials, Fermat optimality conditions, and pointwise maximum directional derivatives on `NonemptyInterval ℝ` ($I(\mathbb{R})$) and `WithTop (NonemptyInterval ℝ)` ($I_+(\mathbb{R})$).

**Main declarations**

- `NonemptyInterval.IsIntervalConvexOn`, `NonemptyInterval.isIntervalConvexOn_def`, `NonemptyInterval.isIntervalConvexOn_iff`, `NonemptyInterval.IsIntervalConvexOn.add`, `NonemptyInterval.IsIntervalConvexOn.smulReal_of_nonneg`.
- `NonemptyInterval.effectiveDom`, `NonemptyInterval.IsExtIntervalConvexOn`, `NonemptyInterval.isExtIntervalConvexOn_iff`, `NonemptyInterval.isGHContinuousAt_iff_endpoints`, `NonemptyInterval.isGHContinuousWithinAt_iff_endpoints`, `NonemptyInterval.isGHContinuousOn_iff_endpoints`, `NonemptyInterval.continuousOn_of_isIntervalConvexOn`, `NonemptyInterval.continuousOn_interior_of_isIntervalConvexOn`.
- `NonemptyInterval.HasGHDerivAt`, `NonemptyInterval.hasGHDerivAt_of_hasDerivAt`, `NonemptyInterval.HasGHDerivAt.unique`, `NonemptyInterval.HasGHPartialDerivAt`, `NonemptyInterval.ghPartialDeriv`, `NonemptyInterval.ghGrad`, `NonemptyInterval.HasGHFDerivAt`, `NonemptyInterval.HasGHFDerivAt.unique`, `NonemptyInterval.HasGHFDerivAt.hasGHPartialDerivAt`, `NonemptyInterval.HasGHFDerivAt.eq_ghGrad`, `NonemptyInterval.HasGHFDerivAt.hasGHDirDerivAt`, `NonemptyInterval.HasGHDirDerivAt`, `NonemptyInterval.ghDirDeriv`, `NonemptyInterval.HasGHDirDerivAt.unique`, `NonemptyInterval.hasGHDirDerivAt_of_isIntervalConvexOn`.
- `NonemptyInterval.ghSubdiff`, `NonemptyInterval.extGhSubdiff`, `NonemptyInterval.isClosed_ghSubdiff`, `NonemptyInterval.isPiIntervalConvex_ghSubdiff`, `NonemptyInterval.ghSubdiff_smulReal_of_pos`, `NonemptyInterval.piDotInterval_domLe_of_mem_ghSubdiff`, `NonemptyInterval.ghSubdiff_eq_singleton_of_hasGHFDerivAt`.
- `NonemptyInterval.IsIntervalWeakEfficient`, `NonemptyInterval.IsIntervalEfficient`, `NonemptyInterval.IsIntervalParetoWeakEfficient`, `NonemptyInterval.isIntervalWeakEfficient_iff_zero_mem_ghSubdiff`, `NonemptyInterval.isIntervalEfficient_of_isIntervalWeakEfficient`, `NonemptyInterval.isIntervalParetoWeakEfficient_iff_forall_snd_ghDirDeriv_nonneg`, `NonemptyInterval.zero_mem_ghGrad_of_isIntervalParetoWeakEfficient`, `NonemptyInterval.isIntervalParetoWeakEfficient_of_zero_mem_ghGrad`.
- `NonemptyInterval.finsetMaxActive`, `NonemptyInterval.finsetMaxActive_nonempty`, `NonemptyInterval.isIntervalConvexOn_finsetMaxDom`, `NonemptyInterval.continuousWithinAt_finsetMaxDom`, `NonemptyInterval.continuousOn_finsetMaxDom`, `NonemptyInterval.comparable_of_mem_finsetMaxActive_hasGHDirDerivAt`, `NonemptyInterval.hasGHDirDerivAt_finsetMaxDom`, `NonemptyInterval.hasGHDirDerivAt_finsetMaxDom_of_mem_interior`, `NonemptyInterval.hasGHDirDerivAt_finsetMaxDom_of_finiteDimensional`.

**Literature-linked results**

- *theorem, close match* — Proves gH-subdifferential calculus rules, Fermat optimality conditions, and pointwise max directional-derivative formulas. (90 declarations; Stefanini & Bede 2008; Ghosh, Chauhan, Mesiar & Debnath 2019; Chalco-Cano, Rufián-Lizana, Román-Flores & Jiménez-Gamero 2012)

**Sources**: [Moore, Kearfott & Cloud 2009](https://doi.org/10.1137/1.9780898717716), *Introduction to Interval Analysis*; [Mitrinović, Pečarić & Fink 1993](https://doi.org/10.1007/978-94-017-1043-5), *Classical and New Inequalities in Analysis*; [Stefanini & Bede 2008](https://doi.org/10.1016/j.na.2008.12.005), *Generalized Hukuhara differentiability of interval-valued functions and interval differential equations*; [Ghosh, Chauhan, Mesiar & Debnath 2019](https://doi.org/10.1016/j.ins.2019.09.023), *Generalized Hukuhara Gateaux and Frechet derivatives of interval-valued functions and their application in optimization with interval-valued functions*; [Chalco-Cano, Rufián-Lizana, Román-Flores & Jiménez-Gamero 2012](https://doi.org/10.1016/j.fss.2012.12.004), *Calculus for interval-valued functions using generalized Hukuhara derivative and applications*


### Metric Topology, Isometric Embeddings, and Convex Hulls on Intervals

`PaperLib.Analysis.IntervalCalculus.Topology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/IntervalCalculus/Topology.lean) · 177 public theorems · 13 definitions · 1,159 lines

Metric, topological, and convex-geometric foundations for generalized-Hukuhara ($gH$) interval calculus on `NonemptyInterval ℝ` ($I(\mathbb{R})$) and `ι → NonemptyInterval ℝ` ($I(\mathbb{R})^\iota$).

**Main declarations**

- `NonemptyInterval.mooreNorm`, `NonemptyInterval.mooreNorm_eq_zero_iff`, `NonemptyInterval.mooreNorm_smulReal`, `NonemptyInterval.mooreNorm_add_le`, `NonemptyInterval.mooreNorm_mulReal_le`, `NonemptyInterval.ghDist`, `NonemptyInterval.ghDist_eq_max`, `NonemptyInterval.ghDist_triangle`, `NonemptyInterval.ghDist_eq_zero_iff`, `NonemptyInterval.dist_toProd`, `NonemptyInterval.instMetricSpaceNonemptyInterval`, `NonemptyInterval.instProperSpaceNonemptyInterval`, `NonemptyInterval.isometry_toProd`, `NonemptyInterval.isClosed_range_toProd`, `NonemptyInterval.isClosedEmbedding_toProd`, `NonemptyInterval.completeSpace_nonemptyInterval`.
- `NonemptyInterval.piMooreNorm`, `NonemptyInterval.piGhDist`, `NonemptyInterval.piToProd`, `NonemptyInterval.isometry_piToProd`, `NonemptyInterval.isClosedEmbedding_piToProd`, `NonemptyInterval.completeSpace_pi`, `NonemptyInterval.dist_le_piGhDist`, `NonemptyInterval.piGhDist_le_card_mul_dist`, `NonemptyInterval.mooreNorm_piDotInterval_le`, `NonemptyInterval.ghDist_piDotInterval_left_le`, `NonemptyInterval.ghDist_piDotInterval_right_le`, `NonemptyInterval.ghDist_piDotInterval_le`.
- `NonemptyInterval.tendsto_ghDist_iff_tendsto_endpoints`, `NonemptyInterval.tendsto_pi_iff`, `NonemptyInterval.tendsto_piGhDist_iff_tendsto`, `NonemptyInterval.tendsto_piGhDist_iff_tendsto_endpoints`, `NonemptyInterval.continuous_ghSub`, `NonemptyInterval.continuous_smulReal`, `NonemptyInterval.continuous_mulReal`, `NonemptyInterval.continuous_piDotInterval`, `NonemptyInterval.domLe_of_tendsto`, `NonemptyInterval.piDomLe_of_tendsto`.
- `NonemptyInterval.IsDomBounded`, `NonemptyInterval.IsNormBounded`, `NonemptyInterval.IsIntervalConvex`, `NonemptyInterval.intervalConvexHull`, `NonemptyInterval.IsPiDomBounded`, `NonemptyInterval.IsPiNormBounded`, `NonemptyInterval.IsPiIntervalConvex`, `NonemptyInterval.piIntervalConvexHull`, `NonemptyInterval.isPiDomBounded_iff_nonempty_isBounded`, `NonemptyInterval.isPiDomBounded_union`, `NonemptyInterval.isPiDomBounded_biUnion`, `NonemptyInterval.image_piToProd_piIntervalConvexHull`, `NonemptyInterval.isPiDomBounded_piIntervalConvexHull`, `NonemptyInterval.isCompact_piIntervalConvexHull`, `NonemptyInterval.isClosed_piIntervalConvexHull`.

**Literature-linked results**

- *theorem, close match* — Proves completeness, isometric embedding theorems, and convex-hull separation properties under the gH-metric. (177 declarations; Chalco-Cano, Maqui-Huamán, Silva & Jiménez-Gamero 2019; Stefanini & Bede 2008)

**Sources**: [Moore 1979](https://doi.org/10.1137/1.9781611970906), *Methods and Applications of Interval Analysis*; [Neumaier 1991](https://doi.org/10.1017/cbo9780511526473), *Interval Methods for Systems of Equations*; [Chalco-Cano, Maqui-Huamán, Silva & Jiménez-Gamero 2019](https://doi.org/10.1016/j.fss.2019.04.006), *Algebra of generalized Hukuhara differentiable interval-valued functions: review and new properties*; [Stefanini & Bede 2008](https://doi.org/10.1016/j.na.2008.12.005), *Generalized Hukuhara differentiability of interval-valued functions and interval differential equations*


