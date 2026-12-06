# Abstract Convexity

Area `PaperLib.Analysis.AbstractConvexity` of DeepMind's PaperLib: 8 modules, 513 public theorems, 93 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 99 | General Abstract Convexity, Support Maximality, and Zorn Regularity |
| `ClosureSpace` | 62 | Axiomatic Closure Spaces, Convexity Structures, and van de Vel's Carathéodory Theorem |
| `Conjugate` | 51 | Abstract $\Phi$-Conjugation, $(\varepsilon, \Phi)$-Subdifferentials, and the Intersection Property |
| `Defs` | 134 | Abstract Convexity: Vertical Closure, Envelopes, Support Sets, and Supremal Generators |
| `Envelope` | 63 | Minkowski Duality, Linear Support Counterexamples, and Compact-Domain Convexity Extensions |
| `QuasiaffineGenerator` | 58 | Quasiaffine Supremal Generators of Lower Semicontinuous Quasiconvex Functions |
| `Radon` | 29 | Abstract Radon Partitions and Radon Numbers |
| `Variational` | 17 | Extended-Real Ekeland Principles, Sandwich Theorems, and Continuous Affine Convexity |

### General Abstract Convexity, Support Maximality, and Zorn Regularity

`PaperLib.Analysis.AbstractConvexity.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/AbstractConvexity/Basic.lean) · 99 public theorems · 23 definitions · 1,142 lines

Coordinate-free foundations for abstract $\mathcal{H}$-convexity and $\mathcal{G}$-concavity of extended-real functions `f : X → EReal`:

1. **Extended-real domain, properness, epigraph, and hypograph**: `Convex.effectiveDomain`, `Convex.IsProper`, `Convex.epigraph`, and `Convex.hypograph`, order-equivalence via epigraph and hypograph inclusions valid for all `f, g : X → EReal`, and hypograph/epigraph convexity duality on real modules (`Convex.convex_hypograph_iff_convex_epigraph_neg`, `Convex.convex_hypograph_coe_iff`, `Convex.convex_epigraph_coe_iff`).
2. **General abstract $\mathcal{H}$-convexity and $\mathcal{G}$-concavity**: `Convex.lowerSupport`, `Convex.maxLowerSupport`, `Convex.IsAbstractConvex`, `Convex.IsRegularlyAbstractConvex`, `Convex.supportAt`, `Convex.maxSupportAt`, `Convex.IsAbstractSubdiffAt`, together with symmetric upper notions (`Convex.upperSupport`, `Convex.minUpperSupport`, `Convex.IsAbstractConcave`, `Convex.IsRegularlyAbstractConcave`, `Convex.superSupportAt`, `Convex.minSuperSupportAt`, `Convex.IsAbstractSuperdiffAt`) and negation duality (`G = Neg.neg '' H`).
3. **Zorn regularity and maximal concave minorants**: `Convex.exists_maxLowerSupport_of_chain_bddAbove` and `Convex.isRegularlyAbstractConvex_of_chain_bddAbove`, applied to `Convex.concaveERealSet` to show every proper function `f : X → EReal` with `∀ x, f x ≠ ⊤` is regularly `concaveERealSet X`-convex with nonempty maximal support at every point of `effectiveDomain f`.
4. **Rational-slope separation witnesses**: `Convex.rationalSlopeLinearSet` (showing `x ↦ √2 * |x|` is regularly abstract convex with no maximal support at any `x ≠ 0`) and `Convex.rationalSlopeAbsSet` (showing `x ↦ √2 * |x|` is abstract convex yet has empty `maxLowerSupport` and is not regularly abstract convex).

**Main declarations**

- `Convex.effectiveDomain`, `Convex.IsProper`, `Convex.epigraph`, `Convex.hypograph`, `Convex.le_iff_epigraph_subset`, `Convex.le_iff_hypograph_subset`, `Convex.convex_hypograph_iff_convex_epigraph_neg`, `Convex.convex_hypograph_coe_iff`.
- `Convex.lowerSupport`, `Convex.maxLowerSupport`, `Convex.IsAbstractConvex`, `Convex.IsRegularlyAbstractConvex`, `Convex.supportAt`, `Convex.maxSupportAt`, `Convex.IsAbstractSubdiffAt`.
- `Convex.upperSupport`, `Convex.minUpperSupport`, `Convex.IsAbstractConcave`, `Convex.IsRegularlyAbstractConcave`, `Convex.superSupportAt`, `Convex.minSuperSupportAt`, `Convex.IsAbstractSuperdiffAt`.
- `Convex.upperSupport_neg_image`, `Convex.minUpperSupport_neg_image`, `Convex.isAbstractConcave_neg_image_iff`, `Convex.isRegularlyAbstractConcave_neg_image_iff`, `Convex.superSupportAt_neg_image`, `Convex.minSuperSupportAt_neg_image`, `Convex.isAbstractSuperdiffAt_neg_image_iff`.
- `Convex.exists_maxLowerSupport_of_chain_bddAbove`, `Convex.isRegularlyAbstractConvex_of_chain_bddAbove`, `Convex.concaveERealSet`, `Convex.exists_maxLowerSupport_concaveERealSet`, `Convex.isRegularlyAbstractConvex_concaveERealSet`, `Convex.nonempty_maxSupportAt_concaveERealSet`.
- `Convex.rationalSlopeLinearSet`, `Convex.isAbstractConvex_rationalSlopeLinearSet_sqrt_two_abs`, `Convex.isRegularlyAbstractConvex_rationalSlopeLinearSet_sqrt_two_abs`, `Convex.supportAt_rationalSlopeLinearSet_sqrt_two_abs_eq_empty`, `Convex.rationalSlopeAbsSet`, `Convex.isAbstractConvex_rationalSlopeAbsSet_sqrt_two_abs`, `Convex.maxLowerSupport_rationalSlopeAbsSet_sqrt_two_abs_eq_empty`, `Convex.not_isRegularlyAbstractConvex_rationalSlopeAbsSet_sqrt_two_abs`.

**Literature-linked results**

- *theorem, close match* — Establishes epigraph-hypograph duality, support-maximality characterizations, Zorn regularity from chain bounds, and rational-slope counterexamples. (99 declarations; Rockafellar 1970)

**Sources**: Schneider 2014, *Convex bodies: the Brunn-Minkowski theory*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*


### Axiomatic Closure Spaces, Convexity Structures, and van de Vel's Carathéodory Theorem

`PaperLib.Analysis.AbstractConvexity.ClosureSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/AbstractConvexity/ClosureSpace.lean) · 62 public theorems · 13 definitions · 921 lines

This module develops the axiomatic theory of closure spaces, convexity structures, algebraicity (domain-finiteness), and van de Vel's abstract Carathéodory theorem:

1. **Closure spaces (`Convex.ClosureSpace`)**: closed-set families containing `∅` and `Set.univ` and closed under arbitrary intersections, with hull operator `Convex.ClosureSpace.hull`, Kolmogorov separation `Convex.ClosureSpace.IsT0`, and `Convex.ClosureSpace.equivClosureOperator` identifying `Convex.ClosureSpace X` with `{cl : ClosureOperator (Set X) // cl ∅ = ∅}`.
2. **Convexity structures (`Convex.ConvexStructure`)**: closure spaces closed under chain unions, satisfying Iwamura's chain-to-directed union theorem (`Convex.ConvexStructure.sUnion_directed_mem`), domain-finiteness (`Convex.ConvexStructure.hull_eq_iUnion_finset`), and `Convex.ConvexStructure.IsPolyhedron`.
3. **Carathéodory number and van de Vel's theorem**: `Convex.ConvexStructure.IsCaratheodoryDependent`, `Convex.ConvexStructure.IsCaratheodoryIndependent`, `Convex.ConvexStructure.caratheodoryNumber`, `Convex.ConvexStructure.exists_finset_card_le_caratheodoryNumber`, `Convex.ConvexStructure.exists_finset_subset_mem_hull_of_mem`, `Convex.ConvexStructure.mem_sets_iff_forall_finset_card_le`, sharpness `Convex.ConvexStructure.exists_notMem_hull_lt_of_caratheodoryNumber_eq_coe`, plus `discrete` and `unboundedCaratheodory` witnesses.
4. **Module and Euclidean instantiation**: `Convex.ConvexStructure.ofModule`, the finite-dimensional bound `Convex.ConvexStructure.caratheodoryNumber_ofModule_le`, and exact equality `Convex.ConvexStructure.caratheodoryNumber_ofModule_euclideanSpace`.

**Main declarations**

- `Convex.ClosureSpace`, `Convex.ClosureSpace.mem_iff`, `Convex.ClosureSpace.hull`, `Convex.ClosureSpace.hull_def`, `Convex.ClosureSpace.IsT0`, `Convex.ClosureSpace.isT0_def`, `Convex.ClosureSpace.isT0_iff`, `Convex.ClosureSpace.toClosureOperator`, `Convex.ClosureSpace.equivClosureOperator`.
- `Convex.ConvexStructure`, `Convex.ConvexStructure.mem_iff`, `Convex.ConvexStructure.sUnion_directed_mem`, `Convex.ConvexStructure.hull_eq_iUnion_finset`, `Convex.ConvexStructure.IsPolyhedron`, `Convex.ConvexStructure.isPolyhedron_def`, `Convex.ConvexStructure.isPolyhedron_iff`.
- `Convex.ConvexStructure.IsCaratheodoryDependent`, `Convex.ConvexStructure.IsCaratheodoryIndependent`, `Convex.ConvexStructure.caratheodoryNumber`, `Convex.ConvexStructure.exists_finset_card_le_caratheodoryNumber`, `Convex.ConvexStructure.exists_finset_subset_mem_hull_of_mem`, `Convex.ConvexStructure.exists_notMem_hull_lt_of_caratheodoryNumber_eq_coe`, `Convex.ConvexStructure.discrete`, `Convex.ConvexStructure.unboundedCaratheodory`.
- `Convex.ConvexStructure.ofModule`, `Convex.ConvexStructure.ofModule_hull`, `Convex.ConvexStructure.caratheodoryNumber_ofModule_le`, `Convex.ConvexStructure.caratheodoryNumber_ofModule_euclideanSpace`.

**Literature-linked results**

- *theorem, close match* — Establishes arbitrary intersection closure, Iwamura directed-union representation, finite-subset hull formulas, and van de Vels Caratheodory theorem. (62 declarations; van de Vel 1993)

**Sources**: Schneider 2014, *Convex bodies: the Brunn-Minkowski theory*; [van de Vel 1993](https://doi.org/10.1016/s0924-6509(09)x7015-7), *Theory of Convex Structures*


### Abstract $\Phi$-Conjugation, $(\varepsilon, \Phi)$-Subdifferentials, and the Intersection Property

`PaperLib.Analysis.AbstractConvexity.Conjugate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/AbstractConvexity/Conjugate.lean) · 51 public theorems · 10 definitions · 859 lines

Foundations for abstract convexity with respect to a class $\Phi \subseteq \mathbb{R}^X$ of real-valued elementary functions, following Rubinov (2000/2013), Pallaschke--Rolewicz (1997/2013), Singer (1997), and Syga (2018):

1. **Elementary-function supports and $\Phi$-convexity**: `Convex.IsClosedUnderAddConst`, `Convex.phiSupport`, `Convex.IsPhiConvexAt`, and `Convex.IsPhiConvex`, together with exact bridges to `Convex.lowerSupport` and `Convex.IsAbstractConvex` on the coerced family `(fun φ x ↦ (φ x : EReal)) '' Φ`.
2. **$\Phi$-conjugation, $\Phi$-biconjugation, and the Generalized Moreau Theorem**: `Convex.phiConjugate` ($f^*_\Phi(\phi) = \sup_{x \in X} (\phi(x) - f(x))$), `Convex.phiBiconjugate` ($f^{**}_\Phi(x) = \sup_{\phi \in \Phi} (\phi(x) - f^*_\Phi(\phi))$), Fenchel--Young inequality (`Convex.le_add_phiConjugate`), convexity of `phiConjugate` in the elementary function (`Convex.phiConjugate_convexComb_le`), and the Generalized Moreau Theorem (`Convex.isPhiConvexAt_iff_phiBiconjugate_eq`, `Convex.isPhiConvex_iff_phiBiconjugate_eq`) for classes $\Phi$ closed under addition of constants.
3. **$\Phi$-subdifferentials and $(\varepsilon, \Phi)$-subdifferentials**: `Convex.phiSubdiff`, `Convex.phiEpsSubdiff`, `Convex.phiEpsSubdiffImage`, the Fenchel--Young characterization (`Convex.mem_phiEpsSubdiff_iff_add_phiConjugate_le`), and the domain intersection identity `Convex.effectiveDomain_phiConjugate_inter_eq_iInter_phiEpsSubdiffImage`.
4. **The intersection property**: `Convex.HasIntersectionProperty` for pairs of real-valued functions at a level $\alpha \in \mathbb{R}$, and its equivalence with the existence of a convex combination bounded below by $\alpha$ (`Convex.hasIntersectionProperty_iff_exists_convexComb_ge`), proved via connectedness of $[0, 1]$.
5. **Concrete witnesses on $\mathbb{R}$**: non-degenerate positive and negative witnesses for $\Phi$-convexity, $(\varepsilon, \Phi)$-subdifferentials, and the intersection property.

**Main declarations**

- `Convex.IsClosedUnderAddConst`, `Convex.phiSupport`, `Convex.IsPhiConvexAt`, `Convex.IsPhiConvex`, `Convex.isPhiConvex_iff_isAbstractConvex`.
- `Convex.phiConjugate`, `Convex.phiBiconjugate`, `Convex.le_add_phiConjugate`, `Convex.phiConjugate_convexComb_le`, `Convex.phiBiconjugate_le`, `Convex.phiBiconjugate_eq_iSup_phiSupport`, `Convex.isPhiConvexAt_iff_phiBiconjugate_eq`, `Convex.isPhiConvex_iff_phiBiconjugate_eq`.
- `Convex.phiSubdiff`, `Convex.phiEpsSubdiff`, `Convex.phiEpsSubdiffImage`, `Convex.mem_phiEpsSubdiff_iff_add_phiConjugate_le`, `Convex.effectiveDomain_phiConjugate_inter_eq_iInter_phiEpsSubdiffImage`.
- `Convex.HasIntersectionProperty`, `Convex.hasIntersectionProperty_iff_exists_convexComb_ge`.

**Literature-linked results**

- *theorem, close match* — Proves the generalized Fenchel-Moreau biconjugation theorem, Fenchel-Young inequality, conjugate convexity, subdifferential intersection identity, and quadratic witnesses. (51 declarations; Rubinov & Singer 2001)

**Sources**: [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Rubinov & Singer 2001](https://doi.org/10.1080/02331930108844567), *Topical and sub-topical functions, downward sets and abstract convexity*


### Abstract Convexity: Vertical Closure, Envelopes, Support Sets, and Supremal Generators

`PaperLib.Analysis.AbstractConvexity.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/AbstractConvexity/Defs.lean) · 134 public theorems · 15 definitions · 1,021 lines

Foundational definitions, totalization-free APIs, and basic calculus for abstract convexity (Kutateladze–Rubinov, Rubinov, Singer) over arbitrary domains `X`:

1. **Vertical closure**: `Convex.verticalClosure` (adding real constants to functions in `L : Set (X → ℝ)`) and `Convex.IsVerticallyClosed`.
2. **Real and extended-real abstract convexity**: `Convex.IsRealAbstractConvex` and `Convex.IsDirectAbstractConvex` (phrased via `IsLUB` to avoid totalized `sSup` defaults on `ℝ`), `Convex.erealEnvelope`, `Convex.IsERealAbstractConvex`, `Convex.realCoeSet`, closure under constant shifts, finite suprema, and pointwise bounded suprema, and the exact equivalence between real-valued and `EReal`-valued abstract convexity.
3. **Support sets and strict support sets**: `Convex.abstractSupp`, `Convex.IsAbstractConvexSet`, `Convex.IsERealAbstractConvexSet`, `Convex.strictAbstractSupp`, `Convex.erealRealSupp`, and `Convex.erealRealStrictSupp`, together with the `dom(f)` characterization of strict support, Galois adjunction between `erealEnvelope` and `abstractSupp`, idempotence of support sets, and commutation with infima.
4. **Supremal generators**: `Convex.IsSupremalGenerator` and `Convex.IsERealSupremalGenerator`, reflexivity, transitivity, support-set characterizations, and concrete positive/negative benchmark witnesses on `ℝ` (`x ↦ |x|`, `x ↦ x ^ 2`, and constant functions failing to generate `x ↦ x`).

**Main declarations**

- `Convex.verticalClosure`, `Convex.verticalClosure_def`, `Convex.mem_verticalClosure_iff`, `Convex.subset_verticalClosure`, `Convex.verticalClosure_empty`, `Convex.verticalClosure_idem`, `Convex.verticalClosure_mono`, `Convex.IsVerticallyClosed`, `Convex.isVerticallyClosed_def`, `Convex.isVerticallyClosed_iff`, `Convex.isVerticallyClosed_verticalClosure`.
- `Convex.IsRealAbstractConvex`, `Convex.IsDirectAbstractConvex`, `Convex.isRealAbstractConvex_iff_isDirectAbstractConvex_verticalClosure`, `Convex.IsVerticallyClosed.isRealAbstractConvex_iff`, `Convex.isRealAbstractConvex_of_mem`, `Convex.isRealAbstractConvex_of_mem_verticalClosure`, `Convex.IsRealAbstractConvex.add_const`, `Convex.IsRealAbstractConvex.sup`, `Convex.IsRealAbstractConvex.finset_sup'`, `Convex.IsRealAbstractConvex.of_forall_isLUB`, `Convex.IsRealAbstractConvex.iSup`, `Convex.erealEnvelope`, `Convex.IsERealAbstractConvex`, `Convex.realCoeSet`, `Convex.isDirectAbstractConvex_iff_isERealAbstractConvex_realCoeSet`, `Convex.isRealAbstractConvex_iff_isERealAbstractConvex_realCoeSet_verticalClosure`.
- `Convex.abstractSupp`, `Convex.IsAbstractConvexSet`, `Convex.IsERealAbstractConvexSet`, `Convex.strictAbstractSupp`, `Convex.erealRealSupp`, `Convex.erealRealStrictSupp`, `Convex.mem_erealRealStrictSupp_iff_forall_ne_top`, `Convex.subset_abstractSupp_erealEnvelope`, `Convex.erealEnvelope_abstractSupp_le`, `Convex.erealEnvelope_abstractSupp_eq_iff`, `Convex.abstractSupp_erealEnvelope_abstractSupp`, `Convex.isERealAbstractConvexSet_abstractSupp`, `Convex.abstractSupp_iInf`.
- `Convex.IsSupremalGenerator`, `Convex.IsERealSupremalGenerator`, `Convex.isSupremalGenerator_refl`, `Convex.isERealSupremalGenerator_refl`, `Convex.IsSupremalGenerator.trans`, `Convex.IsERealSupremalGenerator.trans`, `Convex.isSupremalGenerator_iff_forall_isLUB_abstractSupp`, `Convex.isSupremalGenerator_iff_forall_erealEnvelope_abstractSupp`, `Convex.isERealSupremalGenerator_iff_forall_erealEnvelope_abstractSupp`, `Convex.isRealAbstractConvex_classicalAffine_abs`, `Convex.isRealAbstractConvex_classicalAffine_sq`, `Convex.not_isRealAbstractConvex_const_id`.

**Literature-linked results**

- *theorem, close match* — Proves vertical-closure equivalences, abstract-convex set closure under intersections, envelope-support duality, and classical linear/affine generator benchmarks. (134 declarations; Rubinov & Andramonov 1999)

**Sources**: [van de Vel 1993](https://doi.org/10.1016/s0924-6509(09)x7015-7), *Theory of Convex Structures*; [Rubinov & Singer 2001](https://doi.org/10.1080/02331930108844567), *Topical and sub-topical functions, downward sets and abstract convexity*; [Rubinov & Andramonov 1999](https://doi.org/10.1023/a:1008344317743), *Minimizing Increasing Star-shaped Functions Based on Abstract Convexity*


### Minkowski Duality, Linear Support Counterexamples, and Compact-Domain Convexity Extensions

`PaperLib.Analysis.AbstractConvexity.Envelope` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/AbstractConvexity/Envelope.lean) · 63 public theorems · 16 definitions · 1,009 lines

This module connects abstract convexity in `PaperLib.Analysis.AbstractConvexity.Defs` with the axiomatic closure spaces and convexity structures of `PaperLib.Analysis.AbstractConvexity.ClosureSpace`:

1. **Minkowski duality between `EReal` support sets and closure spaces**:
- `Convex.erealSupportClosureSpaceOn` and `Convex.supportClosureSpace`: closure-space structures formed by `EReal` support sets on `L : Set (X → EReal)` (when `⊥ ∉ L`) and on real-valued `L : Set (X → ℝ)` (when `[Nonempty X]`), both satisfying `Convex.ClosureSpace.IsT0`.
- Converse duality for any `C : Convex.ClosureSpace Y`: order isomorphism `Convex.setsOrderIsoSupportClosureSpace` onto the closed sets of `Convex.supportClosureSpace (Convex.closureDualFamily C)`, the $T_0$ closure-space equivalence `Convex.closureDualEquiv`, and the effective-domain and `0`-sublevel characterizations via `Convex.erealIndicator` for arbitrary (possibly non-$T_0$) spaces.
2. **Linear-support counterexample**:
- `Convex.linearForms1D`: the chain `{abstractSupp linearForms1D (fun x ↦ α * |x|) | α ∈ (0, 1)}` has union `{l | ∃ β ∈ (-1, 1), l = fun x ↦ β * x}`, which is not a support set of any `ℝ`- or `EReal`-valued function, refuting `Convex.ConvexStructure` closure on `supportClosureSpace`.
3. **Convexity extensions, compact-domain theorem, and non-compact counterexamples**:
- `Convex.convexityExtension` and `Convex.convexityExtensionOn`: sets sandwiched between strict and non-strict `EReal` support sets (equivalent for `L`-convex vs. arbitrary `f : X → EReal`).
- `Convex.convexityExtensionConvexStructure`: under `[TopologicalSpace X] [CompactSpace X] [Nonempty X]` and continuity of `L`, `convexityExtensionOn L` is a `Convex.ConvexStructure L`.
- `Convex.noncompactTentFn`, `Convex.noncompactLipFamily`, and `Convex.hingedExp`: bounded `2`-Lipschitz and classical-affine counterexamples showing compactness cannot be dropped.

**Main declarations**

- `Convex.erealSupportClosureSpaceOn`, `Convex.isT0_erealSupportClosureSpaceOn`, `Convex.supportClosureSpace`, `Convex.isT0_supportClosureSpace`, `Convex.supportClosureSpace_hull_eq`.
- `Convex.closureDualEval`, `Convex.closureDualFamily`, `Convex.closureDualMap`, `Convex.setsOrderIsoSupportClosureSpace`, `Convex.closureDualEquiv`, `Convex.erealIndicator`, `Convex.mem_sets_iff_exists_isERealAbstractConvex_indicator`, `Convex.mem_sets_iff_exists_isERealAbstractConvex_indicator_le_zero`.
- `Convex.linearForms1D`, `Convex.abstractSupp_linearForms1D_mul_abs`, `Convex.sUnion_abstractSupp_linearForms1D_Ioo_eq`, `Convex.not_exists_erealRealSupp_linearForms1D_sUnion`, `Convex.not_exists_convexStructure_supportClosureSpace_linearForms1D`.
- `Convex.convexityExtension`, `Convex.convexityExtensionOn`, `Convex.mem_convexityExtension_iff_exists_arbitrary`, `Convex.convexityExtensionConvexStructure`.
- `Convex.noncompactTentFn`, `Convex.noncompactLipFamily`, `Convex.abs_noncompactLipFamily_le_one`, `Convex.notMem_convexityExtension_range_noncompactTentFn`, `Convex.not_exists_convexStructure_convexityExtensionOn_noncompactLipFamily`, `Convex.classicalAffine`, `Convex.hingedExp`, `Convex.notMem_convexityExtension_iUnion_hingedExp`.

**Literature-linked results**

- *theorem, close match* — Establishes the Minkowski-type duality order isomorphism, compact-domain convexity extension theorem, and failure of convexity extension on noncompact domains. (63 declarations; Rubinov & Singer 2001)

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [van de Vel 1993](https://doi.org/10.1016/s0924-6509(09)x7015-7), *Theory of Convex Structures*; [Rubinov & Singer 2001](https://doi.org/10.1080/02331930108844567), *Topical and sub-topical functions, downward sets and abstract convexity*


### Quasiaffine Supremal Generators of Lower Semicontinuous Quasiconvex Functions

`PaperLib.Analysis.AbstractConvexity.QuasiaffineGenerator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/AbstractConvexity/QuasiaffineGenerator.lean) · 58 public theorems · 13 definitions · 916 lines

Formalization of the Dutta–Rubinov theorem on quasiaffine supremal generators of lower semicontinuous quasiconvex functions on real locally convex topological vector spaces, together with the sharp boundedness-below threshold and counterexample on `EuclideanSpace ℝ (Fin 2)`:

1. **Lower semicontinuous quasiaffine and quasiconvex sets**: `Convex.SubtypeQuasiconvex`, `Convex.SubtypeQuasiconcave`, `Convex.SubtypeQuasilinear`, global and subtype-domain function families `Convex.lscQuasiconvexSet`, `Convex.lscQuasiaffineSet`, `Convex.bddBelowLscQuasiconvexSet`, `Convex.bddBelowLscQuasiaffineSet`, `Convex.lscQuasiconvexOnSet`, `Convex.lscQuasiaffineOnSet`, `Convex.bddBelowLscQuasiconvexOnSet`, `Convex.bddBelowLscQuasiaffineOnSet`, domain-restriction bridges, and `IsVerticallyClosed` invariance for real-valued quasiaffine families.
2. **Hahn–Banach threshold step minorants and extended-real Dutta–Rubinov theorem**: `Convex.linearThresholdStep`, lower semicontinuity and quasilinearity of two-valued continuous linear half-space steps, Hahn–Banach separation minorant construction (`Convex.exists_lscQuasiaffineOn_le_eq`), and unconditional `EReal` supremal generation on any convex domain `D : Set E` (`Convex.isERealSupremalGenerator_lscQuasiaffineOnSet`) and globally (`Convex.isERealSupremalGenerator_lscQuasiaffineSet`), plus the real-to-`EReal` specialization.
3. **Bounded-below real-valued Dutta–Rubinov theorem and compact-domain corollary**: `Convex.isDirectAbstractConvex_bddBelowLscQuasiaffineOnSet`, `Convex.isSupremalGenerator_bddBelowLscQuasiaffineOnSet`, `Convex.isSupremalGenerator_bddBelowLscQuasiaffineSet`, `Convex.isSupremalGenerator_lscQuasiaffineOnSet_of_isCompact`, and finite-dimensional specializations to `EuclideanSpace ℝ (Fin n)`.
4. **Unbounded-below sharpness counterexample on `EuclideanSpace ℝ (Fin 2)`**: `Convex.unboundedQuasiconvexWitness`, proving it is lower semicontinuous and quasiconvex with value `0` at `!₂[1, 0]`, yet every real-valued quasiaffine minorant takes value at most `-1` at `!₂[1, 0]`, refuting real-valued quasiaffine generation without a lower bound.

**Main declarations**

- `Convex.SubtypeQuasiconvex`, `Convex.SubtypeQuasiconcave`, `Convex.SubtypeQuasilinear`, `Convex.lscQuasiconvexSet`, `Convex.lscQuasiaffineSet`, `Convex.bddBelowLscQuasiconvexSet`, `Convex.bddBelowLscQuasiaffineSet`, `Convex.lscQuasiconvexOnSet`, `Convex.lscQuasiaffineOnSet`, `Convex.bddBelowLscQuasiconvexOnSet`, `Convex.bddBelowLscQuasiaffineOnSet`, `Convex.isVerticallyClosed_lscQuasiaffineSet`, `Convex.isVerticallyClosed_lscQuasiaffineOnSet`.
- `Convex.linearThresholdStep`, `Convex.lowerSemicontinuous_linearThresholdStep`, `Convex.quasilinearOn_linearThresholdStep`, `Convex.exists_lscQuasiaffineOn_le_eq`.
- `Convex.isERealSupremalGenerator_lscQuasiaffineOnSet`, `Convex.isERealSupremalGenerator_lscQuasiaffineSet`, `Convex.isERealAbstractConvex_lscQuasiaffineSet_coe`.
- `Convex.isDirectAbstractConvex_bddBelowLscQuasiaffineOnSet`, `Convex.isSupremalGenerator_bddBelowLscQuasiaffineOnSet`, `Convex.isSupremalGenerator_bddBelowLscQuasiaffineSet`, `Convex.isRealAbstractConvex_lscQuasiaffineSet_of_bddBelow`, `Convex.isSupremalGenerator_lscQuasiaffineOnSet_of_isCompact`, `Convex.isSupremalGenerator_lscQuasiaffineOnSet_euclidean_of_isCompact`.
- `Convex.unboundedQuasiconvexWitness`, `Convex.lowerSemicontinuous_unboundedQuasiconvexWitness`, `Convex.quasiconvexOn_unboundedQuasiconvexWitness`, `Convex.quasilinearOn_le_unboundedQuasiconvexWitness_apply_le_neg_one`, `Convex.not_isRealAbstractConvex_lscQuasiaffineSet_witness`, `Convex.not_isSupremalGenerator_lscQuasiaffineSet_euclidean_two`.

**Literature-linked results**

- *theorem, close match* — Proves Hahn-Banach threshold step minorant bounds and establishes the extended-real and bounded-below Dutta-Rubinov quasiaffine supremal generator theorems. (58 declarations; Rudin 1991)

**Sources**: [van de Vel 1993](https://doi.org/10.1016/s0924-6509(09)x7015-7), *Theory of Convex Structures*; Rudin 1991, *Functional Analysis*


### Abstract Radon Partitions and Radon Numbers

`PaperLib.Analysis.AbstractConvexity.Radon` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/AbstractConvexity/Radon.lean) · 29 public theorems · 2 definitions · 608 lines

This module develops the axiomatic theory of Radon partitions and Radon numbers on arbitrary closure spaces `Convex.ClosureSpace X` (following van de Vel, *Theory of Convex Structures*, 1993, and Eckhoff, 2000):

1. **Radon partitions (`Convex.ClosureSpace.HasRadonPartition`)**: a subset `P ⊆ X` admits a Radon `k`-partition if `P` decomposes into `k` pairwise disjoint parts whose convex hulls have a common point. We establish emptiness/singleton obstructions, part nonemptiness and injectivity, monotonicity under subset inclusion (`HasRadonPartition.mono`) and partition merging (`HasRadonPartition.mono_left`), finset equivalence, and the binary characterization `hasRadonPartition_two_iff`.
2. **Radon numbers (`Convex.ClosureSpace.radonNumber`)**: the smallest `n : ℕ` (in `ℕ∞`) such that every subset of `X` of cardinality at least `n` admits a Radon `k`-partition, together with `ℕ∞` and finset characterizations, witness bounds, monotonicity in `k`, empty-space behavior (`radonNumber_of_isEmpty`), and lower bounds `1 ≤ C.radonNumber k` and `2 ≤ C.radonNumber k`.
3. **Intended-domain witnesses**: exact evaluations for standard 1-dimensional real convexity (`radonNumber_ofModule_real_two`, giving `r₂(ℝ) = 3`) and finite discrete convexity (`radonNumber_discrete_fin`, giving `r_k(Fin n) = n + 1` for `2 ≤ k`).

**Main declarations**

- `Convex.ClosureSpace.HasRadonPartition`, `Convex.ClosureSpace.hasRadonPartition_def`, `Convex.ClosureSpace.hasRadonPartition_iff`, `Convex.ClosureSpace.not_hasRadonPartition_empty`, `Convex.ClosureSpace.HasRadonPartition.nonempty_part`, `Convex.ClosureSpace.HasRadonPartition.injective_parts`, `Convex.ClosureSpace.HasRadonPartition.nonempty`, `Convex.ClosureSpace.HasRadonPartition.mono`, `Convex.ClosureSpace.HasRadonPartition.mono_left`, `Convex.ClosureSpace.hasRadonPartition_finset_iff`, `Convex.ClosureSpace.hasRadonPartition_two_iff`, `Convex.ClosureSpace.not_hasRadonPartition_singleton`.
- `Convex.ClosureSpace.radonNumber`, `Convex.ClosureSpace.radonNumber_def`, `Convex.ClosureSpace.radonNumber_le_iff`, `Convex.ClosureSpace.radonNumber_le_iff_finset`, `Convex.ClosureSpace.radonNumber_le_iff_finset_eq`, `Convex.ClosureSpace.le_radonNumber_of_witness`, `Convex.ClosureSpace.lt_radonNumber_iff`, `Convex.ClosureSpace.exists_witness_of_lt_radonNumber`, `Convex.ClosureSpace.radonNumber_eq_top_iff`, `Convex.ClosureSpace.radonNumber_eq_coe_iff`, `Convex.ClosureSpace.one_le_radonNumber`, `Convex.ClosureSpace.two_le_radonNumber`, `Convex.ClosureSpace.radonNumber_mono_left`, `Convex.ClosureSpace.radonNumber_of_isEmpty`, `Convex.ClosureSpace.nonempty_of_one_lt_radonNumber`, `Convex.ClosureSpace.nonempty_of_two_lt_radonNumber`, `Convex.ClosureSpace.radonNumber_one`.
- `Convex.ClosureSpace.radonNumber_ofModule_real_two`, `Convex.ClosureSpace.radonNumber_discrete_fin`.

**Literature-linked results**

- *theorem, close match* — Proves monotonicity, finset characterizations, empty/singleton degeneracies, and Euclidean R^2 and discrete Radon number evaluations. (29 declarations; van de Vel 1993)

**Sources**: Schneider 2014, *Convex bodies: the Brunn-Minkowski theory*; [van de Vel 1993](https://doi.org/10.1016/s0924-6509(09)x7015-7), *Theory of Convex Structures*


### Extended-Real Ekeland Principles, Sandwich Theorems, and Continuous Affine Convexity

`PaperLib.Analysis.AbstractConvexity.Variational` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/AbstractConvexity/Variational.lean) · 17 public theorems · 1 definitions · 626 lines

Variational and topological duality pillars building on `PaperLib.Analysis.AbstractConvexity.Basic`, `TauCeti.Topology.MetricSpace.Ekeland`, and `TauCeti.Analysis.Convex.FenchelMoreau`:

1. **Extended-real Ekeland variational principles**: `LowerSemicontinuous.exists_ereal_add_mul_dist_le_and_lt_add_mul_dist` and the two-parameter quantitative version `LowerSemicontinuous.exists_ereal_ekeland_two_param` for bounded-below lower semicontinuous functions `φ : X → EReal` on complete metric spaces.
2. **Convex–concave sandwich theorem**: `Convex.exists_continuousAffine_between_concaveOn_convex_epigraph` (and its real-valued specialization `Convex.exists_continuousAffine_between_concaveOn_convexOn`) proved via `geometric_hahn_banach_open` separating the strict hypograph of a continuous concave function from the epigraph of a convex extended-real majorant.
3. **Continuous affine abstract convexity (`Convex.continuousAffineERealSet`)**: on real locally convex spaces, `LowerSemicontinuous f ∧ Convex ℝ (epigraph f)` is equivalent to abstract `continuousAffineERealSet X`-convexity for functions avoiding `⊥`, and to regular abstract `continuousAffineERealSet X`-convexity when `IsProper f` holds (with every minorant dominated by the maximal minorant `ℓ - f⋆(ℓ)`), together with the symmetric concave equivalences and the `fun _ : ℝ ↦ (⊤ : EReal)` non-regularity witness.

**Main declarations**

- `LowerSemicontinuous.exists_ereal_add_mul_dist_le_and_lt_add_mul_dist`, `LowerSemicontinuous.exists_ereal_ekeland_two_param`.
- `Convex.exists_continuousAffine_between_concaveOn_convex_epigraph`, `Convex.exists_continuousAffine_between_concaveOn_convexOn`.
- `Convex.continuousAffineERealSet`, `Convex.continuousAffineERealSet_def`, `Convex.mem_continuousAffineERealSet_iff`, `Convex.neg_image_continuousAffineERealSet`.
- `Convex.continuousAffine_maxLowerSupport_of_isProper`, `Convex.exists_maxLowerSupport_continuousAffineERealSet`, `Convex.ne_bot_of_isProper_lsc_convex_epigraph`, `Convex.isAbstractConvex_continuousAffineERealSet_iff`, `Convex.isRegularlyAbstractConvex_continuousAffineERealSet_iff`, `Convex.isAbstractConcave_continuousAffineERealSet_iff`, `Convex.isRegularlyAbstractConcave_continuousAffineERealSet_iff`.
- `Convex.isAbstractConvex_continuousAffineERealSet_const_top`, `Convex.maxLowerSupport_continuousAffineERealSet_const_top_eq_empty`, `Convex.not_isRegularlyAbstractConvex_continuousAffineERealSet_const_top`.

**Literature-linked results**

- *theorem, close match* — Proves extended-real Ekeland two-parameter variational principles for lower semicontinuous functions on complete metric spaces. (2 declarations; Ekeland 1974)
- *theorem, close match* — Proves the topological convex-concave sandwich theorem and characterizes continuous-affine abstract convexity and bidual support regularity. (15 declarations; Rockafellar 1970)

**Sources**: Rudin 1991, *Functional Analysis*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Ekeland 1974](https://doi.org/10.1016/0022-247x(74)90025-0), *On the variational principle*


