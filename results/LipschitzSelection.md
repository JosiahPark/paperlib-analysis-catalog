# Lipschitz Selection

Area `PaperLib.Analysis.LipschitzSelection` of DeepMind's PaperLib: 6 modules, 229 public theorems, 38 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Conjectures` | 36 | Balanced-Refinement Conjectures, Equivalence, Base Cases, and Norm-Equivalence Invariance |
| `Defs` | 121 | Low-Dimensional Compact Convex Families, Cores, and Balanced Refinements |
| `Extension` | 23 | Lipschitz Extension Constants on Extended Pseudometric Spaces |
| `FinitenessPrinciple` | 12 | Shvartsman's Steiner-Type Selector and the Fefferman–Shvartsman Finiteness Principle |
| `SegmentSelector` | 27 | Canonical Segment Midpoint Selector, 2D Steiner Point, and Helly-Triangle Sharpness |
| `SteinerSelector` | 10 | Higher-Dimensional Euclidean Steiner Point and Finite-Subfamily Selectors |

### Balanced-Refinement Conjectures, Equivalence, Base Cases, and Norm-Equivalence Invariance

`PaperLib.Analysis.LipschitzSelection.Conjectures` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LipschitzSelection/Conjectures.lean) · 36 public theorems · 5 definitions · 675 lines

Flags: states conjecture(s)

Formalization (under standard Lean axioms) of Shvartsman's open balanced-refinement conjectures for Lipschitz selections of set-valued mappings `F : M → Set X` from an extended pseudometric space `M` into `Metric.compactConvexDimLe m X` (`𝓚_m(X)`), following the `RiemannHypothesis` pattern (`PaperLib/CONJECTURES.md`):

1. **Balanced-refinement core and stabilization conjectures**: object-wise predicates `Metric.BalancedRefinementCoreConjectureFor` and `Metric.BalancedRefinementStabilizationConjectureFor` together with universe-polymorphic global statements `Metric.BalancedRefinementCoreConjecture` and `Metric.BalancedRefinementStabilizationConjecture`, complete with `_def` and `@[simp, grind =]` `_iff` unfolding lemmas.
2. **Unconditional equivalence**: `Metric.balancedRefinementCoreConjectureFor_iff_stabilization` and `Metric.balancedRefinementCoreConjecture_iff_stabilization`, showing under standard Lean axioms that the core conjecture (`\label{BR-IT}`) and the core-free stabilization conjecture (`\label{ST-IT}`) are logically equivalent for all `M`, `X`, and `m : ℕ`.
3. **Unconditional `m = 0` base case**: exact evaluations of `Metric.finitenessExponent 0 X` and `Metric.finitenessNumber 0 X` across `[Subsingleton X]` and `[Nontrivial X]`, singleton-family core and fixed-point theorems (`Metric.hasLipschitzSelection_of_mem_compactConvexDimLe_zero`, `Metric.isGammaCore_of_mem_compactConvexDimLe_zero`), and unconditional validity of both conjectures at `m = 0` (`Metric.balancedRefinementCoreConjectureFor_zero`, `Metric.balancedRefinementStabilizationConjectureFor_zero`, `Metric.balancedRefinementCoreConjecture_zero`, `Metric.balancedRefinementStabilizationConjecture_zero`).
4. **Finiteness Principle, norm-equivalence invariance, and sharpness**: quantitative finiteness principle predicate `Metric.HasFinitenessPrinciple`, conditional core-to-selection bridge `Metric.BalancedRefinementCoreConjectureFor.exists_hasFinitenessPrinciple`, invariance of `Metric.compactConvexDimLe`, `Metric.finitenessExponent`, and `Metric.finitenessNumber` under continuous linear equivalences, quantitative Banach–Mazur norm-equivalence transport `Metric.hasFinitenessPrinciple_of_continuousLinearEquiv` with constant `α ^ 2 * γ`, and a sharp `[Nontrivial]` two-point counterexample `Metric.not_isGammaCore_zero_of_finset_one` showing that `finitenessNumber 0 ℝ = 2` cannot be lowered to `1`.

**Main declarations**

- `Metric.BalancedRefinementCoreConjectureFor`, `Metric.BalancedRefinementCoreConjecture`, `Metric.balancedRefinementCoreConjectureFor_def`, `Metric.balancedRefinementCoreConjecture_def`, `Metric.balancedRefinementCoreConjectureFor_iff`, `Metric.balancedRefinementCoreConjecture_iff`.
- `Metric.BalancedRefinementStabilizationConjectureFor`, `Metric.BalancedRefinementStabilizationConjecture`, `Metric.balancedRefinementStabilizationConjectureFor_def`, `Metric.balancedRefinementStabilizationConjecture_def`, `Metric.balancedRefinementStabilizationConjectureFor_iff`, `Metric.balancedRefinementStabilizationConjecture_iff`.
- `Metric.balancedRefinementCoreConjectureFor_iff_stabilization`, `Metric.balancedRefinementCoreConjecture_iff_stabilization`.
- `Metric.finitenessExponent_zero_of_subsingleton`, `Metric.finitenessNumber_zero_of_subsingleton`, `Metric.finitenessExponent_zero_of_nontrivial`, `Metric.finitenessNumber_zero_of_nontrivial`, `Metric.hasLipschitzSelection_of_mem_compactConvexDimLe_zero`, `Metric.isGammaCore_of_mem_compactConvexDimLe_zero`, `Metric.balancedRefinementCoreConjectureFor_zero`, `Metric.balancedRefinementStabilizationConjectureFor_zero`, `Metric.balancedRefinementCoreConjecture_zero`, `Metric.balancedRefinementStabilizationConjecture_zero`.
- `Metric.HasFinitenessPrinciple`, `Metric.hasFinitenessPrinciple_def`, `Metric.hasFinitenessPrinciple_iff`, `Metric.hasFinitenessPrinciple_zero`, `Metric.finitenessExponent_congr`, `Metric.finitenessNumber_congr`, `Metric.image_mem_compactConvexDimLe`, `Metric.preimage_mem_compactConvexDimLe_iff`, `Metric.smul_mem_compactConvexDimLe`, `Metric.hasFinitenessPrinciple_of_continuousLinearEquiv`, `Metric.not_isGammaCore_zero_of_finset_one`.

**Literature-linked results**

- *conjecture, close match* — Open conjecture asserting nonemptiness of balanced refinement cores in fixed finite-dimensional normed spaces. (1 declaration; Fefferman & Shvartsman 2018; Shvartsman 2008)
- *conjecture, close match* — Universal balanced refinement core conjecture across all finite-dimensional Banach spaces. (1 declaration; Fefferman & Shvartsman 2018; Shvartsman 2008)
- *conjecture, close match* — Open stabilization conjecture for iterated balanced refinements in a fixed finite-dimensional Banach space. (1 declaration; Fefferman & Shvartsman 2018; Fefferman, Israel & Luli 2016)
- *conjecture, close match* — Global finite-step stabilization conjecture for iterated balanced refinements in Euclidean and Banach selection. (1 declaration; Fefferman & Shvartsman 2018; Fefferman, Israel & Luli 2016)
- *theorem, close match* — Theorems and lemmas establishing balanced refinement hulls, stabilization hierarchies, and selection conjectures. (36 declarations; Fefferman & Shvartsman 2018; Shvartsman 2008; Fefferman, Israel & Luli 2016)

**Sources**: [Fefferman & Shvartsman 2018](https://doi.org/10.1007/s00039-018-0467-6), *Sharp Finiteness Principles For Lipschitz Selections*; [Shvartsman 2008](https://doi.org/10.1090/s0002-9947-08-04469-3), *The Whitney extension problem and Lipschitz selections of set-valued mappings in jet-spaces*; [Fefferman, Israel & Luli 2016](https://doi.org/10.1007/s00039-016-0366-7), *Finiteness Principles for Smooth Selection*; [Brudnyi & Brudnyi 2011](https://doi.org/10.1007/978-3-0348-0209-3), *Methods of Geometric Analysis in Extension and Trace Problems*; [Heinonen 2001](https://doi.org/10.1007/978-1-4613-0131-8), *Lectures on Analysis on Metric Spaces*


### Low-Dimensional Compact Convex Families, Cores, and Balanced Refinements

`PaperLib.Analysis.LipschitzSelection.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LipschitzSelection/Defs.lean) · 121 public theorems · 19 definitions · 1,418 lines

Foundational definitions and calculus for Lipschitz selections of set-valued mappings from an extended pseudometric space `M` into low-dimensional nonempty compact convex subsets of a real normed vector space `X`:

1. **Low-dimensional compact convex families**: `Metric.compactConvexDimLe m X` (`𝓚_m(X)`, defined via `Module.rank ℝ (affineSpan ℝ K).direction ≤ m` so infinite-dimensional ambient spaces never trigger `Module.finrank = 0` junk values), `Metric.compactConvexFinDim X` (`𝓚(X)`), and `Metric.closedConvexNonempty X` (`𝓒(X)`), with singleton, zero-dimensional, closed-convex subset, finite-dimensional ambient `finrank`, and compact line-segment membership laws.
2. **Finiteness exponents and finiteness numbers**: `Metric.finitenessExponent m X` (`ℓ(m, X) = min (m + 1) (dim_ℝ X)`) and `Metric.finitenessNumber m X` (`N(m, X) = 2 ^ ℓ(m, X)`), with finite-dimensional `min (m + 1) (finrank ℝ X)` and infinite-dimensional `m + 1` evaluations plus specializations on `ℝ`, `ℝ²`, and spaces of rank `> 1`.
3. **Extended-pseudometric Lipschitz seminorms and selections**: `Metric.lipschitzESeminorm`, `Metric.lipschitzESeminormOn`, `Metric.IsLipschitzSelection`, `Metric.HasLipschitzSelection`, and `Metric.HasFinsetLipschitzSelection`, with order bridges to `LipschitzWith`, pointwise edistance bounds, seminorm algebra, and restriction/cardinality/constant monotonicity.
4. **Extended-radius closed-ball thickenings and Hausdorff distance**: `Metric.closedThickening` (`A + closedEBall 0 r` for `r : ℝ≥0∞`), additive semigroup law `closedThickening_add` in any real normed space, convexity and compactness-to-closedness preservation across all `r : ℝ≥0∞`, and infimal / compact-inclusion characterizations of `Metric.hausdorffEDist`.
5. **Cores and iterated balanced refinements**: `Metric.IsGammaCore`, `Metric.IsCore`, `Metric.balancedRefinement`, and `Metric.iteratedBalancedRefinement`, with monotonicity, Lipschitz-selection invariance, `compactConvexDimLe` preservation, and fixed-point stabilization characterizations of Hausdorff-Lipschitz mappings and `γ`-cores.
6. **Concrete nontrivial witnesses**: non-singleton two-dimensional moving closed-disk cores on `EuclideanSpace ℝ (Fin 2)` and strict balanced-refinement contraction of disjoint segments to a stabilizing `1`-core on `PiLp ∞ (fun _ : Fin 2 ↦ ℝ)`.

**Main declarations**

- `Metric.compactConvexDimLe`, `Metric.compactConvexFinDim`, `Metric.closedConvexNonempty`, `Metric.mem_compactConvexDimLe_zero_iff_exists_singleton`, `Metric.mem_compactConvexDimLe_of_subset`, `Metric.mem_compactConvexDimLe_of_finrank_le`, `Metric.segment_mem_compactConvexDimLe_one`.
- `Metric.finitenessExponent`, `Metric.finitenessNumber`, `Metric.finitenessExponent_eq_min_finrank`, `Metric.finitenessExponent_of_not_finiteDimensional`, `Metric.finitenessExponent_le_succ`, `Metric.finitenessExponent_two_of_finrank_eq_two`, `Metric.finitenessExponent_one_of_one_lt_rank`, `Metric.finitenessNumber_two_of_finrank_eq_two`, `Metric.finitenessNumber_one_of_one_lt_rank`, `Metric.finitenessExponent_one_real`, `Metric.finitenessNumber_one_real`.
- `Metric.lipschitzESeminorm`, `Metric.lipschitzESeminormOn`, `Metric.IsLipschitzSelection`, `Metric.HasLipschitzSelection`, `Metric.HasFinsetLipschitzSelection`, `Metric.lipschitzESeminorm_le_of_lipschitzWith`, `Metric.lipschitzWith_of_lipschitzESeminorm_le`, `Metric.lipschitzESeminorm_le_iff_lipschitzWith`, `Metric.edist_le_lipschitzESeminorm_mul_edist`, `Metric.isLipschitzSelection_iff_lipschitzESeminorm_le`.
- `Metric.closedThickening`, `Metric.closedThickening_add`, `Metric.Convex.closedThickening`, `Metric.IsCompact.isClosed_closedThickening`, `Metric.hausdorffEDist_eq_sInf_closedThickening`, `Metric.hausdorffEDist_le_of_closedThickening`, `Metric.hausdorffEDist_le_iff_closedThickening`.
- `Metric.IsGammaCore`, `Metric.IsCore`, `Metric.balancedRefinement`, `Metric.iteratedBalancedRefinement`, `Metric.IsLipschitzSelection.mem_balancedRefinement`, `Metric.IsLipschitzSelection.mem_iteratedBalancedRefinement`, `Metric.balancedRefinement_mem_compactConvexDimLe`, `Metric.iteratedBalancedRefinement_mem_compactConvexDimLe`, `Metric.balancedRefinement_eq_self_iff_hausdorffEDist_le`, `Metric.isGammaCore_iff_balancedRefinement_eq_self`, `Metric.isGammaCore_iteratedBalancedRefinement_iff`.
- `Metric.closedBall_mem_compactConvexDimLe_two_euclideanSpace`, `Metric.finitenessNumber_one_euclideanSpace_fin_two`, `Metric.isGammaCore_movingDisk_euclideanSpace`, `Metric.finitenessNumber_one_piLp_infty_fin_two`, `Metric.balancedRefinement_twoSegmentPiLp_eq`, `Metric.isGammaCore_balancedRefinement_twoSegmentPiLp`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas establishing set-valued Lipschitz selections, affine cores, and McShane-Kirszbraun extension primitives. (121 declarations; McShane 1934; Kirszbraun 1934; Valentine 1945; Shvartsman 2002)

**Sources**: [McShane 1934](https://doi.org/10.1090/s0002-9904-1934-05978-0), *Extension of range of functions*; [Kirszbraun 1934](https://doi.org/10.4064/fm-22-1-77-108), *Über die zusammenziehende und Lipschitzsche Transformationen*; [Valentine 1945](https://doi.org/10.2307/2371917), *A Lipschitz Condition Preserving Extension for a Vector Function*; [Shvartsman 2002](https://doi.org/10.1007/bf02922044), *Lipschitz selections of set-valued mappings and Helly’s theorem*; [Schneider 1993](https://doi.org/10.1017/cbo9780511526282), *Convex Bodies: The Brunn-Minkowski Theory*; [Brudnyi & Brudnyi 2011](https://doi.org/10.1007/978-3-0348-0209-3), *Methods of Geometric Analysis in Extension and Trace Problems*


### Lipschitz Extension Constants on Extended Pseudometric Spaces

`PaperLib.Analysis.LipschitzSelection.Extension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LipschitzSelection/Extension.lean) · 23 public theorems · 1 definitions · 1,059 lines

This module defines the Lipschitz extension constant `Metric.lipschitzExtConst M X` (`e(M, X)`) of a real normed vector space `X` with respect to an extended pseudometric space `M`, and develops its theory (under standard Lean axioms):

1. **Definition and basic calculus**: `Metric.lipschitzExtConst` valued in `ℝ≥0∞`, with `lipschitzExtConst_def`, order characterizations (`lipschitzExtConst_le_iff`, `le_lipschitzExtConst_iff`, `lipschitzExtConst_lt_iff`), the `LipschitzWith` reduction `lipschitzExtConst_le_of_forall_lipschitzWith`, and target linear-isometry invariance `LinearIsometryEquiv.lipschitzExtConst_eq`.
2. **Degenerate and non-degenerate evaluations**: `lipschitzExtConst_subsingleton_target`, `lipschitzExtConst_eq_zero_of_edist_eq_zero_or_top`, and `one_le_lipschitzExtConst`.
3. **Finite-dimensional Tychonoff attainment**: `exists_lipschitzESeminorm_extension_of_lipschitzExtConst_le` and `exists_lipschitzWith_extension_of_lipschitzExtConst_le`, showing that on `[FiniteDimensional ℝ X]` any bound `lipschitzExtConst M X ≤ lam` (`0 < lam`) is attained exactly without losing an `ε`.
4. **McShane–Whitney on extended pseudometric spaces**: `exists_lipschitzWith_extension_real`, `lipschitzExtConst_real_le_one`, `lipschitzExtConst_real_eq_one`, `exists_lipschitzWith_extension_piLp_top`, `lipschitzExtConst_piLp_top_le_one`, and `lipschitzExtConst_piLp_top_eq_one`.
5. **Kirszbraun extension between inner product spaces**: `lipschitzExtConst_innerProductSpace_subtype_le_one`, `lipschitzExtConst_innerProductSpace_le_one`, and `lipschitzExtConst_innerProductSpace_subtype_eq_one`.
6. **Rieffel's projection-constant domination and corollaries (under standard Lean axioms)**: `lipschitzExtConst_le_projectionConstant` (`e(M, X) ≤ λ_ℝ(X)` for finite-dimensional `X`, proved via finite `ε`-nets on the unit sphere of `StrongDual ℝ X` to stay universe-polymorphic), the Kadec–Snobar corollary `lipschitzExtConst_le_sqrt_finrank`, and Grünbaum's `4 / π` bound `lipschitzExtConst_le_four_div_pi_of_innerProductSpace_finrank_le_two`.

**Main declarations**

- `Metric.lipschitzExtConst`, `Metric.lipschitzExtConst_def`, `Metric.lipschitzExtConst_le_iff`, `Metric.le_lipschitzExtConst_iff`, `Metric.lipschitzExtConst_lt_iff`, `Metric.lipschitzExtConst_le_of_forall_lipschitzWith`, `LinearIsometryEquiv.lipschitzExtConst_eq`.
- `Metric.lipschitzExtConst_subsingleton_target`, `Metric.lipschitzExtConst_eq_zero_of_edist_eq_zero_or_top`, `Metric.one_le_lipschitzExtConst`.
- `Metric.exists_lipschitzESeminorm_extension_of_lipschitzExtConst_le`, `Metric.exists_lipschitzWith_extension_of_lipschitzExtConst_le`.
- `Metric.exists_lipschitzWith_extension_real`, `Metric.lipschitzExtConst_real_le_one`, `Metric.lipschitzExtConst_real_eq_one`, `Metric.exists_lipschitzWith_extension_piLp_top`, `Metric.lipschitzExtConst_piLp_top_le_one`, `Metric.lipschitzExtConst_piLp_top_eq_one`.
- `Metric.lipschitzExtConst_innerProductSpace_subtype_le_one`, `Metric.lipschitzExtConst_innerProductSpace_le_one`, `Metric.lipschitzExtConst_innerProductSpace_subtype_eq_one`.
- `Metric.lipschitzExtConst_le_projectionConstant`, `Metric.lipschitzExtConst_le_sqrt_finrank`, `Metric.lipschitzExtConst_le_four_div_pi_of_innerProductSpace_finrank_le_two`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas establishing vector-valued Lipschitz extension theorems and optimal extension constants. (23 declarations; McShane 1934; Kirszbraun 1934; Valentine 1945; Lang & Schroeder 1997)

**Sources**: [McShane 1934](https://doi.org/10.1090/s0002-9904-1934-05978-0), *Extension of range of functions*; [Kirszbraun 1934](https://doi.org/10.4064/fm-22-1-77-108), *Über die zusammenziehende und Lipschitzsche Transformationen*; [Valentine 1945](https://doi.org/10.2307/2371917), *A Lipschitz Condition Preserving Extension for a Vector Function*; [Lang & Schroeder 1997](https://doi.org/10.1007/s000390050018), *Kirszbraun's theorem and metric spaces of bounded curvature*; [Brudnyi & Brudnyi 2011](https://doi.org/10.1007/978-3-0348-0209-3), *Methods of Geometric Analysis in Extension and Trace Problems*; [Benyamini & Lindenstrauss 1999](https://doi.org/10.1090/coll/048), *Geometric Nonlinear Functional Analysis*


### Shvartsman's Steiner-Type Selector and the Fefferman–Shvartsman Finiteness Principle

`PaperLib.Analysis.LipschitzSelection.FinitenessPrinciple` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LipschitzSelection/FinitenessPrinciple.lean) · 12 public theorems · 2 definitions · 370 lines

Flags: **1 megatheorem** (stated, not proved) · 6 results depend on megatheorems

Pillar leaf module for `PaperLib.Analysis.LipschitzSelection`, combining unconditional standard Lean axioms base-case and hypothesis-sharpness witnesses with the canonical Fefferman–Shvartsman `megatheorem` pillar and its `@[megatheorem_corollary]` consequences (including Shvartsman's Steiner-type Lipschitz selector):

1. **Base-case and sharpness witnesses (under standard Lean axioms)** (unmarked; axioms strictly `{propext, Classical.choice, Quot.sound}`):
- `Metric.exists_lipschitz_selector_zero` and `Metric.exists_lipschitz_selector_one`: exact `1`-Lipschitz Hausdorff selectors on `compactConvexDimLe 0 X` and `compactConvexDimLe 1 X` in every real normed vector space `X` via `Metric.segmentMidpoint`.
- `Metric.finiteness_principle_zero`: exact `γ = 1` Finiteness Principle for `m = 0` in every extended pseudometric space `M` and real normed space `X`.
- `Metric.not_finiteness_principle_of_three_points` and `Metric.not_uniform_finiteness_principle_fin_four_of_three_points`: qualitative and quantitative sharpness showing that the finiteness number `N(1, ℝ²) = 4` cannot be lowered to `3`.
- `Metric.not_exists_selector_without_nonempty`: sharpness showing that the nonemptiness hypothesis in `compactConvexDimLe m X` cannot be omitted.
2. **Canonical `megatheorem` pillar**:
- `Metric.fefferman_shvartsman_finiteness_principle`: Fefferman–Shvartsman Finiteness Principle (`2018`) for Lipschitz selections of set-valued mappings into `compactConvexDimLe m X` (`1 ≤ m`) with finiteness number `finitenessNumber m X` and constant depending only on `m`.
3. **`@[megatheorem_corollary]` consequences**:
- `Metric.shvartsman_steiner_selector`: Shvartsman's Steiner-type Lipschitz selector (`2004`) on `compactConvexDimLe m X` for every real Banach space `X` with constant depending only on `m`, derived from `Metric.fefferman_shvartsman_finiteness_principle` on `compactConvexDimLe m X` equipped with a scaled Hausdorff extended pseudometric via finite-subfamily Auerbach–Steiner selections (`Metric.exists_finset_lipschitz_selector_compactConvexDimLe`).
- `Metric.exists_lipschitzSelection_of_isGammaCore`: existence of a `(C * γ)`-Lipschitz selection from any `γ`-core `G` of `F` in a real Banach space.
- `Metric.BalancedRefinementCoreConjectureFor.exists_hasFinitenessPrinciple_of_complete`: deduction of `HasFinitenessPrinciple M X m γ` from `BalancedRefinementCoreConjectureFor M X m` when `X` is complete.
- `Metric.exists_hasFinitenessPrinciple_of_one_le`: packaged `HasFinitenessPrinciple` form of the Fefferman–Shvartsman Finiteness Principle.
- `Metric.lipschitzExtConst_le_four_thirds_of_finrank_le_two` and `Metric.exists_lipschitzWith_extension_four_thirds_of_finrank_le_two`: Chalmers–Lewicki–Rieffel `4 / 3` Lipschitz extension bound and exact finite-dimensional attainment for real normed spaces of dimension at most `2`.

**Megatheorems (literature results taken as axioms)**

- `fefferman_shvartsman_finiteness_principle` — Fefferman–Shvartsman Finiteness Principle for Lipschitz Selections (`2018`) [Fefferman & Shvartsman 2018]

**Main results**

- `Metric.exists_lipschitz_selector_zero`, `Metric.exists_lipschitz_selector_one`, `Metric.finiteness_principle_zero`, `Metric.not_finiteness_principle_of_three_points`, `Metric.not_uniform_finiteness_principle_fin_four_of_three_points`, `Metric.not_exists_selector_without_nonempty`: base cases and hypothesis-sharpness witnesses proved under standard Lean axioms.
- `Metric.fefferman_shvartsman_finiteness_principle`: Fefferman–Shvartsman Finiteness Principle for Lipschitz selections into `compactConvexDimLe m X` (`1 ≤ m`).
- `Metric.shvartsman_steiner_selector`, `Metric.exists_lipschitzSelection_of_isGammaCore`, `Metric.BalancedRefinementCoreConjectureFor.exists_hasFinitenessPrinciple_of_complete`, `Metric.exists_hasFinitenessPrinciple_of_one_le`, `Metric.lipschitzExtConst_le_four_thirds_of_finrank_le_two`, `Metric.exists_lipschitzWith_extension_four_thirds_of_finrank_le_two`: `@[megatheorem_corollary]` consequences.

**Literature-linked results**

- *theorem, exact match* — Fefferman-Shvartsman finiteness principle characterizing the existence of Lipschitz selections for compact convex set-valued mappings of bounded affine dimension in real Banach spaces. (1 declaration; Fefferman & Shvartsman 2018)
- *theorem, close match* — Shvartsman's Steiner-type Lipschitz selector corollary for compact convex subsets of bounded affine dimension in real Banach spaces. (1 declaration; Shvartsman 2002; Shvartsman 2004)
- *theorem, close match* — Existence of a Lipschitz selection from nonemptiness of a gamma-core family in a real Banach space. (1 declaration; Fefferman & Shvartsman 2018; Shvartsman 2001)
- *theorem, close match* — Derivation of the quantitative finiteness principle from completeness and the balanced refinement core property. (1 declaration; Fefferman & Shvartsman 2018)
- *theorem, close match* — Packaged HasFinitenessPrinciple form of the Fefferman-Shvartsman finiteness principle for affine dimension bound at least one in real Banach spaces. (1 declaration; Fefferman & Shvartsman 2018; Shvartsman 2002)
- *theorem, close match* — Sharp four-thirds Lipschitz extension constant bound in two-dimensional real normed spaces via Rieffel domination and the Chalmers-Lewicki projection constant bound. (1 declaration; Grunbaum 1960; Chalmers & Lewicki 2003)
- *theorem, close match* — Existence of exact four-thirds Lipschitz extensions into two-dimensional real normed spaces via Rieffel domination and the Chalmers-Lewicki projection constant bound. (1 declaration; Grunbaum 1960; Chalmers & Lewicki 2003)
- *theorem, close match* — Base cases and hypothesis-sharpness witnesses for Lipschitz selectors and the Fefferman-Shvartsman finiteness principle. (6 declarations; Fefferman & Shvartsman 2018; Shvartsman 2002; Shvartsman 2008)

**Sources**: [Fefferman & Shvartsman 2018](https://doi.org/10.1007/s00039-018-0467-6), *Sharp Finiteness Principles For Lipschitz Selections*; [Shvartsman 2002](https://doi.org/10.1007/bf02922044), *Lipschitz selections of set-valued mappings and Helly’s theorem*; [Shvartsman 2004](https://doi.org/10.1016/s0022-1236(03)00211-8), *Barycentric selectors and a Steiner-type point of a convex body in a Banach space*; [Shvartsman 2001](https://doi.org/10.1007/pl00001687), *On Lipschitz selections of affine-set valued mappings*; [Grunbaum 1960](https://doi.org/10.2307/1993567), *Projection Constants*; [Chalmers & Lewicki 2003](https://doi.org/10.1016/s0022-1236(02)00080-0), *Symmetric spaces with maximal projection constants*; [Shvartsman 2008](https://doi.org/10.1090/s0002-9947-08-04469-3), *The Whitney extension problem and Lipschitz selections of set-valued mappings in jet-spaces*; [Brudnyi & Brudnyi 2011](https://doi.org/10.1007/978-3-0348-0209-3), *Methods of Geometric Analysis in Extension and Trace Problems*; [Benyamini & Lindenstrauss 1999](https://doi.org/10.1090/coll/048), *Geometric Nonlinear Functional Analysis*


### Canonical Segment Midpoint Selector, 2D Steiner Point, and Helly-Triangle Sharpness

`PaperLib.Analysis.LipschitzSelection.SegmentSelector` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LipschitzSelection/SegmentSelector.lean) · 27 public theorems · 7 definitions · 1,285 lines

Flags: 2 formalization caveats

Construction (under standard Lean axioms) of Lipschitz selectors on one-dimensional compact convex families in arbitrary real normed spaces and on two-dimensional compact convex families in real normed spaces of dimension at most `2`, together with sharpness of the finiteness number `N(1, ℝ²) = 4`:

1. **Canonical 1-Lipschitz midpoint selector on `compactConvexDimLe 1 X`**: every member `K ∈ Metric.compactConvexDimLe 1 X` in an arbitrary real normed vector space `X` (without assuming completeness, strict convexity, or finite-dimensionality) is a closed line segment `segment ℝ a b`, unique up to swapping endpoints (`Metric.segment_eq_segment_iff`). Its midpoint `Metric.segmentMidpoint K` lies in `K` and is `1`-Lipschitz with respect to extended and real Hausdorff distance (`Metric.edist_segmentMidpoint_le_hausdorffEDist`, `Metric.dist_segmentMidpoint_le_hausdorffDist`), yielding unconditional standard Lean axioms selection theorems for `0`-dimensional and `1`-dimensional `γ`-cores (`Metric.exists_lipschitzSelection_of_isGammaCore_zero`, `Metric.exists_lipschitzSelection_of_isGammaCore_one`).
2. **2D Euclidean Steiner point and 2D Banach Lipschitz selector (under standard Lean axioms)**: for nonempty compact convex `K ⊆ EuclideanSpace ℝ (Fin 2)`, the circular support-function integral `Metric.steinerPoint2D K` lies in `K` (`Metric.steinerPoint2D_mem`, proved elementarily via geometric Hahn–Banach and support-function sublinearity without smooth approximation) and is `2`-Lipschitz in Hausdorff edistance (`Metric.edist_steinerPoint2D_le`). Combining this with orthonormal bases in inner product spaces and Auerbach bases (`TauCeti.exists_isAuerbach_basis`) in general real normed spaces of `Module.finrank ℝ X ≤ 2` yields standard Lean axioms `2`-Lipschitz and `4`-Lipschitz selectors on `Metric.compactConvexDimLe 2 X` and corresponding `γ`-core selection theorems (`Metric.exists_lipschitzSelection_of_isGammaCore_finrank_le_two`, `Metric.exists_lipschitzSelection_of_isGammaCore_innerProductSpace_finrank_le_two`).
3. **Sharpness of `N(1, ℝ²) = 4`**: for every `0 < ε`, a four-point pseudometric space on `Fin 4` carries a segment-valued family in both `EuclideanSpace ℝ (Fin 2)` and `PiLp ⊤ (fun _ : Fin 2 ↦ ℝ)` admitting `1`-Lipschitz selections on every `3`-point subset while forcing every global `γ`-Lipschitz selection to satisfy `1 / ε ≤ γ` (`Metric.exists_fin_four_segment_three_point_selection_euclidean`, `Metric.exists_fin_four_segment_three_point_selection_piLp_top`). Taking the extended pseudometric disjoint union over `ℕ × Fin 4` with `ε_n = (n + 1)⁻¹` produces a segment-valued mapping with `3`-point `1`-Lipschitz selections and no global Lipschitz selection of any finite constant (`Metric.exists_segment_three_point_selection_no_lipschitzSelection_euclidean`).

**Main declarations**

- `Metric.exists_eq_segment_of_mem_compactConvexDimLe_one`, `Metric.mem_compactConvexDimLe_one_iff_exists_segment`, `Metric.segment_eq_segment_iff`.
- `Metric.segmentMidpoint`, `Metric.segmentMidpoint_def`, `Metric.segmentMidpoint_segment`, `Metric.segmentMidpoint_singleton`, `Metric.segmentMidpoint_of_not_mem`, `Metric.segmentMidpoint_mem`, `Metric.edist_segmentMidpoint_le_hausdorffEDist`, `Metric.dist_segmentMidpoint_le_hausdorffDist`.
- `Metric.exists_lipschitzSelection_of_isGammaCore_zero`, `Metric.exists_lipschitzSelection_of_isGammaCore_one`.
- `Metric.steinerPoint2D`, `Metric.steinerPoint2D_def`, `Metric.steinerPoint2D_eq_integral`, `Metric.steinerPoint2D_empty`, `Metric.steinerPoint2D_mem`, `Metric.steinerPoint2D_singleton`, `Metric.edist_steinerPoint2D_le`, `Metric.dist_steinerPoint2D_le`.
- `Metric.exists_lipschitz_selector_of_finrank_le_two`, `Metric.exists_lipschitz_selector_innerProductSpace_of_finrank_le_two`, `Metric.exists_lipschitzSelection_of_isGammaCore_finrank_le_two`, `Metric.exists_lipschitzSelection_of_isGammaCore_innerProductSpace_finrank_le_two`, `Metric.exists_lipschitzSelection_of_isGammaCore_euclideanSpace_fin_two`.
- `Metric.exists_fin_four_segment_three_point_selection_euclidean`, `Metric.exists_fin_four_segment_three_point_selection_piLp_top`, `Metric.exists_segment_three_point_selection_no_lipschitzSelection_euclidean`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas establishing midpoint and planar Steiner selectors for compact convex bodies. (27 declarations; Shephard 1966; Shvartsman 2002; Shvartsman 2004)

**Sources**: [Shvartsman 2002](https://doi.org/10.1007/bf02922044), *Lipschitz selections of set-valued mappings and Helly’s theorem*; [Shvartsman 2004](https://doi.org/10.1016/s0022-1236(03)00211-8), *Barycentric selectors and a Steiner-type point of a convex body in a Banach space*; [Shephard 1966](https://doi.org/10.4153/cjm-1966-128-4), *The Steiner Point of a Convex Polytope*; [Schneider 1971](https://doi.org/10.1007/bf02771589), *On steiner points of convex bodies*; [Schneider 1993](https://doi.org/10.1017/cbo9780511526282), *Convex Bodies: The Brunn-Minkowski Theory*; [Heinonen 2001](https://doi.org/10.1007/978-1-4613-0131-8), *Lectures on Analysis on Metric Spaces*


### Higher-Dimensional Euclidean Steiner Point and Finite-Subfamily Selectors

`PaperLib.Analysis.LipschitzSelection.SteinerSelector` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LipschitzSelection/SteinerSelector.lean) · 10 public theorems · 4 definitions · 893 lines

Flags: 1 formalization caveat

Construction (under standard Lean axioms) of Hausdorff-Lipschitz selectors in arbitrary finite dimension and on bounded-cardinality subfamilies of `Metric.compactConvexDimLe m X` in arbitrary real normed vector spaces:

1. **Euclidean ball Steiner point (`Metric.steinerPointEuclidean`)**: for any dimension `d : ℕ` and any nonempty compact convex subset `K ⊆ EuclideanSpace ℝ (Fin d)`, the normalized unit-ball support-function integral `((d : ℝ) / ∫ u in closedBall 0 1, ‖u‖ ^ 2) • ∫ u in closedBall 0 1, h_K(u) • u` belongs to `K` (`Metric.steinerPointEuclidean_mem`, proved elementarily via Householder reflection invariance of Lebesgue measure on the unit ball, sublinearity of `h_K`, and geometric Hahn–Banach separation without smooth mollification) and is `d`-Lipschitz with respect to extended and real Hausdorff distance (`Metric.edist_steinerPointEuclidean_le`, `Metric.dist_steinerPointEuclidean_le`).
2. **Auerbach-transferred selector on finite-dimensional normed spaces**: combining `Metric.steinerPointEuclidean` with Auerbach bases (`TauCeti.exists_isAuerbach_basis`) produces a `max (d ^ 3) 1`-Hausdorff-Lipschitz selector on all nonempty compact convex subsets (and in particular on `Metric.compactConvexDimLe m X`) of any real normed vector space `X` with `Module.finrank ℝ X ≤ d` (`Metric.exists_lipschitz_selector_of_finrank_le`), together with a corresponding selection theorem for `γ`-cores (`Metric.exists_lipschitzSelection_of_isGammaCore_of_finrank_le`).
3. **Finite-subfamily Lipschitz selection in arbitrary real normed spaces**: for any real normed vector space `X` (possibly infinite-dimensional and not necessarily complete), any `m N : ℕ`, and any finite subfamily `S : Finset {K : Set X // K ∈ compactConvexDimLe m X}` with `S.card ≤ N`, translating by a basepoint and pulling back to a common finite-dimensional subspace of dimension at most `N * (m + 1)` yields a `max ((N * (m + 1)) ^ 3) 1`-Hausdorff-Lipschitz selection on `S` (`Metric.exists_finset_lipschitz_selector_compactConvexDimLe`).

**Main declarations**

- `Metric.steinerPointEuclidean`, `Metric.steinerPointEuclidean_def`, `Metric.steinerPointEuclidean_eq_integral`, `Metric.steinerPointEuclidean_empty`, `Metric.steinerPointEuclidean_mem`, `Metric.steinerPointEuclidean_singleton`, `Metric.edist_steinerPointEuclidean_le`, `Metric.dist_steinerPointEuclidean_le`.
- `Metric.exists_lipschitz_selector_of_finrank_le`, `Metric.exists_lipschitzSelection_of_isGammaCore_of_finrank_le`.
- `Metric.exists_finset_lipschitz_selector_compactConvexDimLe`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas establishing Euclidean Steiner-point selection Lipschitz bounds and integral characterization. (10 declarations; Schneider 1971; Shvartsman 2004; Bednov, Borodin & Chesnokova 2017)

**Sources**: [Schneider 1971](https://doi.org/10.1007/bf02771589), *On steiner points of convex bodies*; [Shvartsman 2004](https://doi.org/10.1016/s0022-1236(03)00211-8), *Barycentric selectors and a Steiner-type point of a convex body in a Banach space*; [Bednov, Borodin & Chesnokova 2017](https://doi.org/10.1070/sm8800), *Existence of Lipschitz selections of the Steiner map*; [Schneider 1993](https://doi.org/10.1017/cbo9780511526282), *Convex Bodies: The Brunn-Minkowski Theory*; [Brudnyi & Brudnyi 2011](https://doi.org/10.1007/978-3-0348-0209-3), *Methods of Geometric Analysis in Extension and Trace Problems*


