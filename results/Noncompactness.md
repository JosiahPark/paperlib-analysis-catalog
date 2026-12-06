# Noncompactness

Area `PaperLib.Analysis.Noncompactness` of DeepMind's PaperLib: 16 modules, 623 public theorems, 60 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Axiomatic` | 54 | Kuratowski Measure of Noncompactness and Axiomatic Measures of Noncompactness |
| `Basic` | 66 | Finite ε-Nets and the Hausdorff Measure of Noncompactness |
| `BochnerIntegral` | 16 | Bochner-Integral and Equicontinuous Noncompactness Estimates |
| `ContinuousMap` | 29 | Hausdorff Measure of Noncompactness on Spaces of Continuous Maps |
| `ContinuousMapExt` | 10 | Hausdorff Measure of Noncompactness in Spaces of Continuous Maps |
| `ConvexityModulus` | 16 | Classical Modulus and Characteristic of Noncompact Convexity |
| `Darbo` | 40 | Darbo's Fixed-Point Theorem and Iterated Closed Convex Hulls |
| `Equinormed` | 51 | Directed Norming Seminorms, Equinormedness, and Classical Relative Compactness Criteria |
| `HilbertBochner` | 55 | Hilbert-Space Noncompactness, Basis Projections, and Bochner Integrals |
| `Kuratowski` | 35 | Istrăţescu Separation Measure of Noncompactness, Ball Addition, and Minimal Sets |
| `Operator` | 56 | Operator Hausdorff Measure of Noncompactness and Schauder-Basis Tail Estimates |
| `Semigroup` | 53 | Essential Growth Bound and Compact Perturbations of `C₀`-Semigroups |
| `Separability` | 54 | Countable Closed ε-Nets and the Measure of Non-Separability |
| `SequenceSpace` | 32 | Coordinate Geometry and Kuratowski-Minimal Sets in $\ell_p(\mathbb{N}, \mathbb{R})$ |
| `SequenceSpaceModuli` | 7 | Classical Moduli of Noncompact Convexity in $\ell_p(\mathbb{N}, \mathbb{R})$ |
| `Weak` | 49 | De Blasi / Weak-Star Bidual Measures of Weak Noncompactness |

### Kuratowski Measure of Noncompactness and Axiomatic Measures of Noncompactness

`PaperLib.Analysis.Noncompactness.Axiomatic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Noncompactness/Axiomatic.lean) · 54 public theorems · 3 definitions · 991 lines

Flags: 1 formalization caveat

This module develops the Kuratowski (set) measure of noncompactness `Metric.kuratowskiNoncompactness` (`α(Q)`), its exact equivalence inequalities with the Hausdorff measure of noncompactness `χ(Q)`, its Riesz-type exact evaluation on closed balls of infinite-dimensional normed spaces via Borsuk–Ulam, the Banaś–Goebel axiomatization `Metric.IsMeasureOfNoncompactness`, and sharpness and completeness-necessity counterexamples.

**Main declarations**

- `Metric.HasFiniteDiamCover`: finite coverings by bounded sets of diameter `< ε`, with `_def`, monotonicity, union, closure, boundedness, and total-boundedness characterizations.
- `Metric.kuratowskiNoncompactness`: the Kuratowski measure of noncompactness `α(Q) = sInf {ε : ℝ | 0 < ε ∧ HasFiniteDiamCover ε Q}` with full metric and normed-space API (`_def`, `_nonneg`, `_le_of_hasFiniteDiamCover`, `exists_hasFiniteDiamCover_of_kuratowskiNoncompactness_lt`, `_empty`, `_singleton`, `_le_diam`, `_eq_zero_iff`, `_eq_zero_iff_isCompact_closure`, `_mono`, `_closure`, `_union`, `_inter_le`, `IsometryEquiv.kuratowskiNoncompactness_image`, `_image_le_of_lipschitz`, `_vadd`, `_add_le`, `_smul`, and `_convexHull`).
- Equivalence and Riesz evaluation: `Metric.hausdorffNoncompactness_le_kuratowskiNoncompactness`, `Metric.kuratowskiNoncompactness_le_two_mul_hausdorffNoncompactness`, `Metric.kuratowskiNoncompactness_closedBall_eq_two_mul_of_not_finiteDimensional`.
- `Metric.IsMeasureOfNoncompactness`: Banaś–Goebel axiomatic measure of noncompactness on nonempty bounded sets in a real normed space, with `closure_convexHull_eq`, `isCompact_closure_of_eq_zero`, `isCompact_iInter_of_tendsto_zero`, `Metric.isMeasureOfNoncompactness_hausdorff`, and `Metric.isMeasureOfNoncompactness_kuratowski`.
- Sharpness and completeness counterexamples: `Metric.kuratowskiNoncompactness_closedBall_zeroAtInfty_nat_real`, `Metric.hausdorffNoncompactness_lt_kuratowski_c0_closedBall`, and `Metric.exists_antitone_closed_tendsto_hausdorff_iInter_empty_Ioi`.

**Literature-linked results**

- *theorem, close match* — Proves equivalence of Kuratowski and Hausdorff measures of noncompactness, convex-hull invariance, Kuratowski's intersection theorem, and exact ball/sphere values of two in infinite-dimensional normed spaces. (54 declarations; Kuratowski 1930; Sadovskii 1972; Nussbaum 1970)

**Sources**: [Akhmerov, Kamenskii, Potapov et al. 1992](https://doi.org/10.1007/978-3-0348-5727-7), *Measures of Noncompactness and Condensing Operators*; [Ayerbe Toledano, Domínguez Benavides & López Acedo 1997](https://doi.org/10.1007/978-3-0348-8920-9), *Measures of Noncompactness in Metric Fixed Point Theory*; [Kuratowski 1930](https://doi.org/10.4064/fm-15-1-301-309), *Sur les espaces complets*; [Sadovskii 1972](https://doi.org/10.1070/rm1972v027n01abeh001364), *Limit-compact and condensing operators*; [Nussbaum 1970](https://doi.org/10.1215/s0012-7094-70-03759-2), *The radius of the essential spectrum*


### Finite ε-Nets and the Hausdorff Measure of Noncompactness

`PaperLib.Analysis.Noncompactness.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Noncompactness/Basic.lean) · 66 public theorems · 4 definitions · 758 lines

Flags: 1 formalization caveat

This module develops finite `ε`-nets and the Hausdorff (ball) measure of noncompactness `χ(Q)` on pseudometric and normed spaces:

- `Metric.IsEpsNet`, `Metric.IsFiniteEpsNet`, `Metric.HasFiniteEpsNet`: strict `ε`-nets, finite `ε`-nets, monotonicity, union/closure behavior, and equivalence with `TotallyBounded`.
- `Metric.hausdorffNoncompactness`: the Hausdorff measure of noncompactness `χ(Q) = sInf {ε : ℝ | 0 < ε ∧ HasFiniteEpsNet ε Q}`.

**Main declarations**

- `Metric.IsEpsNet`, `Metric.IsFiniteEpsNet`, `Metric.HasFiniteEpsNet`: definitions and complete monotonicity/algebraic API, together with `Metric.totallyBounded_iff_hasFiniteEpsNet`, `Bornology.IsBounded.exists_hasFiniteEpsNet`, `Metric.nonempty_setOf_hasFiniteEpsNet`, and `Metric.bddBelow_setOf_hasFiniteEpsNet`.
- `Metric.hausdorffNoncompactness`: definition and metric properties (`Metric.hausdorffNoncompactness_nonneg`, `Metric.hausdorffNoncompactness_le_of_hasFiniteEpsNet`, `Metric.exists_hasFiniteEpsNet_of_hausdorffNoncompactness_lt`, `Metric.hasFiniteEpsNet_of_hausdorffNoncompactness_lt`, `Metric.hausdorffNoncompactness_eq_zero_iff`, `Metric.hausdorffNoncompactness_eq_zero_iff_isCompact_closure`, `Metric.hausdorffNoncompactness_mono`, `Metric.hausdorffNoncompactness_closure`, `Metric.hausdorffNoncompactness_union`, `Metric.hausdorffNoncompactness_inter_le`, `IsometryEquiv.hausdorffNoncompactness_image`, `Metric.hausdorffNoncompactness_image_le_of_lipschitz`).
- Normed-space calculus and Darbo's convex-hull theorem: `Metric.hausdorffNoncompactness_vadd`, `Metric.hausdorffNoncompactness_add_le`, `Metric.hausdorffNoncompactness_smul`, `Metric.hausdorffNoncompactness_convexHull`.
- Riesz ball/sphere dichotomy: `Metric.hausdorffNoncompactness_closedBall_le`, `Metric.hausdorffNoncompactness_ball_le`, `Metric.hausdorffNoncompactness_sphere_le`, `Metric.hausdorffNoncompactness_closedBall_eq_zero_of_properSpace`, `Metric.hausdorffNoncompactness_closedBall_eq_zero_of_finiteDimensional`, `Metric.hausdorffNoncompactness_sphere_eq_of_not_finiteDimensional`, `Metric.hausdorffNoncompactness_sphere_eq_one_of_not_finiteDimensional`, `Metric.hausdorffNoncompactness_closedBall_eq_of_not_finiteDimensional`, `Metric.hausdorffNoncompactness_closedBall_eq_one_of_not_finiteDimensional`, `Metric.hausdorffNoncompactness_ball_eq_of_not_finiteDimensional`.
- Non-degenerate `[Nontrivial]` separation witnesses on `ℝ` and `C₀(ℕ, ℝ)`.

**Literature-linked results**

- *theorem, close match* — Proves subadditivity, Lipschitz bounds, closure and convex-hull invariance, relative-compactness characterization, and exact unit-ball/sphere value one for the Hausdorff measure of noncompactness in infinite dimensions. (66 declarations; Sadovskii 1972; Nussbaum 1970; Mursaleen & Noman 2010)

**Sources**: [Akhmerov, Kamenskii, Potapov et al. 1992](https://doi.org/10.1007/978-3-0348-5727-7), *Measures of Noncompactness and Condensing Operators*; [Deimling 1985](https://doi.org/10.1007/978-3-662-00547-7), *Nonlinear Functional Analysis*; [Sadovskii 1972](https://doi.org/10.1070/rm1972v027n01abeh001364), *Limit-compact and condensing operators*; [Mursaleen & Noman 2010](https://doi.org/10.1016/j.na.2010.06.030), *Compactness by the Hausdorff measure of noncompactness*; [Nussbaum 1970](https://doi.org/10.1215/s0012-7094-70-03759-2), *The radius of the essential spectrum*


### Bochner-Integral and Equicontinuous Noncompactness Estimates

`PaperLib.Analysis.Noncompactness.BochnerIntegral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Noncompactness/BochnerIntegral.lean) · 16 public theorems · 3 definitions · 833 lines

Comparison inequalities between the Hausdorff and Kuratowski measures of noncompactness, Bothe's separable sequence extraction, Ambrosetti's supremum and interval-integral formulas for bounded equicontinuous families in `C(Set.Icc a b, E)`, and the Heinz--Mönch Bochner-integral noncompactness inequalities on separable and arbitrary real Banach spaces, proved under standard Lean axioms.

**Main declarations**

- `Metric.hausdorffNoncompactness_le_kuratowskiMeasure`, `Metric.kuratowskiMeasure_le_two_mul_hausdorffNoncompactness`.
- `Metric.exists_seq_hausdorffNoncompactness_le_two_mul`, `Metric.exists_seq_hausdorffNoncompactness_le_two_mul_add`.
- `Metric.continuous_hausdorffNoncompactness_eval_Icc`, `Metric.hausdorffNoncompactness_continuousMap_Icc_eq_sSup`, `Metric.isGreatest_hausdorffNoncompactness_eval_Icc`, `Metric.hausdorffNoncompactness_intervalIntegral_image_le`.
- `Metric.integrableOn_hausdorffNoncompactness_range_of_separableSpace`, `Metric.hausdorffNoncompactness_range_intervalIntegral_le_of_separableSpace`, `Metric.exists_integrableOn_hausdorffNoncompactness_intervalIntegral_le`, `Metric.hausdorffNoncompactness_range_intervalIntegral_le_two_mul`.
- `Metric.hausdorffNoncompactness_range_unitIndicator`, `Metric.hausdorffNoncompactness_range_single_zeroAtInfty_nat_real`, `Metric.hausdorffNoncompactness_range_intervalIntegral_const_eq_zero`, `Metric.hausdorffNoncompactness_range_intervalIntegral_smul_single`.

**Literature-linked results**

- *theorem, close match* — Proves Heinz's separable-space Bochner interval-integral inequality and Monch's general factor-of-two Bochner integral bound for the Hausdorff measure of noncompactness. (16 declarations; Heinz 1983; Mönch 1980)

**Sources**: [Deimling 1985](https://doi.org/10.1007/978-3-662-00547-7), *Nonlinear Functional Analysis*; [Akhmerov, Kamenskii, Potapov et al. 1992](https://doi.org/10.1007/978-3-0348-5727-7), *Measures of Noncompactness and Condensing Operators*; [Heinz 1983](https://doi.org/10.1016/0362-546x(83)90006-8), *On the behaviour of measures of noncompactness with respect to differentiation and integration of vector-valued functions*; [Mönch 1980](https://doi.org/10.1016/0362-546x(80)90010-3), *Boundary value problems for nonlinear ordinary differential equations of second order in Banach spaces*


### Hausdorff Measure of Noncompactness on Spaces of Continuous Maps

`PaperLib.Analysis.Noncompactness.ContinuousMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Noncompactness/ContinuousMap.lean) · 29 public theorems · 3 definitions · 990 lines

This module develops the Hausdorff measure of noncompactness `χ` on spaces of continuous maps `C(X, E)`, establishing:

- Evaluation slices `ContinuousMap.evalImage Y x = (fun f ↦ f x) '' Y`, boundedness inheritance, and continuity of `x ↦ χ(Y(x))` for equicontinuous families with bounded fibers.
- The **Banaś–Goebel theorem** (`ContinuousMap.hausdorffNoncompactness_eq_iSup_evalImage`): for bounded equicontinuous `Y : Set C(X, E)` on a compact Hausdorff space `X`, `χ(Y) = ⨆ x : X, χ(Y(x))`, proved via a continuous partition of unity subordinate to an equicontinuity open cover, together with the Arzelà–Ascoli corollary `ContinuousMap.totallyBounded_of_equicontinuous`.
- **Heinz's weighted Bochner integral inequality** (`MeasureTheory.hausdorffNoncompactness_integral_weighted_le`): for bounded equicontinuous `Y : Set C(Set.Icc a b, E)` into a real Banach space and nonnegative integrable weights `w`, `χ((fun f ↦ ∫ t in Ioo a b, w t • f (projIcc t)) '' Y) ≤ ∫ t in Ioo a b, w t * χ(Y(t))`, together with unweighted (`MeasureTheory.hausdorffNoncompactness_integral_le`) and Riemann–Liouville fractional integral (`MeasureTheory.hausdorffNoncompactness_riemannLiouvilleIntegral_le`) specializations.
- Positive infinite-dimensional equality witnesses on `C(Set.Icc (0 : ℝ) 1, C₀(ℕ, ℝ))` and negative equicontinuity sharpness witnesses on `C(Set.Icc (0 : ℝ) 1, ℝ)`.

**Main declarations**

- `ContinuousMap.evalImage`, `ContinuousMap.evalImage_def`, `ContinuousMap.mem_evalImage_iff`, `Bornology.IsBounded.evalImage`, `ContinuousMap.hausdorffNoncompactness_evalImage_le`, `ContinuousMap.bddAbove_range_hausdorffNoncompactness_evalImage`.
- `ContinuousMap.continuousAt_hausdorffNoncompactness_evalImage`, `ContinuousMap.continuous_hausdorffNoncompactness_evalImage`, `ContinuousMap.continuous_hausdorffNoncompactness_evalImage_of_isBounded`.
- `ContinuousMap.hausdorffNoncompactness_eq_iSup_evalImage`, `ContinuousMap.totallyBounded_of_equicontinuous`, `ContinuousMap.isCompact_closure_of_equicontinuous`.
- `MeasureTheory.integrableOn_smul_comp_projIcc`, `MeasureTheory.integrableOn_mul_hausdorffNoncompactness_evalImage`, `MeasureTheory.hausdorffNoncompactness_integral_weighted_le`, `MeasureTheory.integrableOn_hausdorffNoncompactness_evalImage`, `MeasureTheory.hausdorffNoncompactness_integral_le`, `MeasureTheory.riemannLiouvilleIntegrable_hausdorffNoncompactness_evalImage`, `MeasureTheory.hausdorffNoncompactness_riemannLiouvilleIntegral_le`.
- `ContinuousMap.hausdorffNoncompactness_linearScale_closedBall_c0`, `ContinuousMap.powIccMap`, `ContinuousMap.hausdorffNoncompactness_evalImage_pow_Icc_eq_zero`, `ContinuousMap.hausdorffNoncompactness_pow_Icc_eq_half`, `ContinuousMap.not_equicontinuous_pow_Icc`.

**Literature-linked results**

- *theorem, close match* — Proves Ambrosetti's formula equating the Hausdorff measure of noncompactness of an equicontinuous family in C(X, E) with the supremum over pointwise slices, along with weighted and Riemann-Liouville integral bounds. (29 declarations; Heinz 1983; Mönch 1980; Mursaleen & Mohiuddine 2012)

**Sources**: [Deimling 1985](https://doi.org/10.1007/978-3-662-00547-7), *Nonlinear Functional Analysis*; [Ayerbe Toledano, Domínguez Benavides & López Acedo 1997](https://doi.org/10.1007/978-3-0348-8920-9), *Measures of Noncompactness in Metric Fixed Point Theory*; [Heinz 1983](https://doi.org/10.1016/0362-546x(83)90006-8), *On the behaviour of measures of noncompactness with respect to differentiation and integration of vector-valued functions*; [Mönch 1980](https://doi.org/10.1016/0362-546x(80)90010-3), *Boundary value problems for nonlinear ordinary differential equations of second order in Banach spaces*; [Mursaleen & Mohiuddine 2012](https://doi.org/10.1016/j.na.2011.10.011), *Applications of measures of noncompactness to the infinite system of differential equations in spaces*


### Hausdorff Measure of Noncompactness in Spaces of Continuous Maps

`PaperLib.Analysis.Noncompactness.ContinuousMapExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Noncompactness/ContinuousMapExt.lean) · 10 public theorems · 1 definitions · 484 lines

This module establishes the Banaś–Goebel theorem characterizing the Hausdorff measure of noncompactness `χ(V)` in spaces of continuous maps `C(X, E)` over a compact Hausdorff space `X` into a real seminormed space `E`:

- `Metric.hausdorffNoncompactness_image_eval_le`: `1`-Lipschitz evaluation bound `χ(V(t)) ≤ χ(V)` for every `t : X` and bounded `V : Set C(X, Y)`.
- `Metric.continuous_hausdorffNoncompactness_image_eval`: continuity of `t ↦ χ(V(t))` on `X` when `V` is bounded and equicontinuous.
- `Metric.hausdorffNoncompactness_eq_iSup_eval`: Banaś–Goebel formula `χ(V) = ⨆ t : X, χ(V(t))` for bounded equicontinuous families `V : Set C(X, E)`.
- `Metric.hausdorffNoncompactness_iUnion_eval_eq_iSup`: cross-section union identity `χ(⋃ t : X, V(t)) = ⨆ t : X, χ(V(t))` for bounded equicontinuous families `V : Set C(X, Y)`.
- `Metric.hausdorffNoncompactness_eq_sSup_Icc`: specialization to `C([0, ρ], E)` for `0 ≤ ρ`.
- Non-degenerate separation witnesses on `C([0, 1], ℝ)` demonstrating `χ(V) = 0` for a bounded equicontinuous linear family and `χ(W) = 1 > 0 = ⨆ t, χ(W(t))` for the closed unit ball `W` (showing that equicontinuity cannot be omitted).

**Main declarations**

- `Metric.hausdorffNoncompactness_image_eval_le`
- `Metric.continuous_hausdorffNoncompactness_image_eval`
- `Metric.hausdorffNoncompactness_eq_iSup_eval`
- `Metric.hausdorffNoncompactness_iUnion_eval_eq_iSup`
- `Metric.hausdorffNoncompactness_eq_hausdorffNoncompactness_iUnion_eval`
- `Metric.hausdorffNoncompactness_eq_sSup_Icc`
- `Metric.hausdorffNoncompactness_linearFamily_Icc_zero_one`
- `Metric.hausdorffNoncompactness_unitBall_Icc_zero_one`
- `Metric.iSup_hausdorffNoncompactness_eval_unitBall_Icc_zero_one`
- `Metric.not_equicontinuous_unitBall_Icc_zero_one`

**Literature-linked results**

- *theorem, close match* — Proves the extended Ambrosetti theorem equating set, slice-supremum, and union-of-slices Hausdorff measures of noncompactness under equicontinuity, with sharpness on the unit ball of C([0, 1], R). (10 declarations; Heinz 1983; Zeidler 1986)

**Sources**: [Akhmerov, Kamenskii, Potapov et al. 1992](https://doi.org/10.1007/978-3-0348-5727-7), *Measures of Noncompactness and Condensing Operators*; [Ayerbe Toledano, Domínguez Benavides & López Acedo 1997](https://doi.org/10.1007/978-3-0348-8920-9), *Measures of Noncompactness in Metric Fixed Point Theory*; [Heinz 1983](https://doi.org/10.1016/0362-546x(83)90006-8), *On the behaviour of measures of noncompactness with respect to differentiation and integration of vector-valued functions*; [Zeidler 1986](https://doi.org/10.1007/978-1-4612-4838-5), *Nonlinear Functional Analysis and its Applications*


### Classical Modulus and Characteristic of Noncompact Convexity

`PaperLib.Analysis.Noncompactness.ConvexityModulus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Noncompactness/ConvexityModulus.lean) · 16 public theorems · 2 definitions · 470 lines

Flags: 1 formalization caveat

This module develops the classical Goebel–Sękowski / Banaś / Domínguez–López modulus of noncompact convexity `Δ_{E,φ}(ε)` (`NormedSpace.noncompactConvexityModulus`) and its associated characteristic of noncompact convexity `ε₀(E, φ)` (`NormedSpace.noncompactConvexityCharacteristic`) on real normed spaces:

- `NormedSpace.noncompactConvexityModulus`, `NormedSpace.noncompactConvexityCharacteristic`: definitions, lower-bound characterization, monotonicity, and subsingleton boundary values.
- `NormedSpace.modulusOfConvexity_le_noncompactConvexityModulus_kuratowski`, `NormedSpace.noncompactConvexityModulus_kuratowski_le_istratescu`, `NormedSpace.noncompactConvexityModulus_istratescu_le_hausdorff`: classical comparison chain `δ_E(ε) ≤ Δ_{E,α}(ε) ≤ Δ_{E,β}(ε) ≤ Δ_{E,χ}(ε)` with `TauCeti.modulusOfConvexity`, `Metric.kuratowskiMeasure`, `Metric.istratescuNoncompactness`, and `Metric.hausdorffNoncompactness`.
- `NormedSpace.noncompactConvexityModulus_continuousOn_of_convexComb_ball`, `NormedSpace.noncompactConvexityModulus_hausdorff_continuousOn`: Banaś's continuity criterion under convex-combination ball addition and unconditional continuity of `Δ_{E,χ}` on `[0, 1)` in infinite-dimensional real normed spaces.

**Main declarations**

- `NormedSpace.noncompactConvexityModulus`, `NormedSpace.noncompactConvexityCharacteristic`.
- `NormedSpace.noncompactConvexityModulus_def`, `NormedSpace.noncompactConvexityCharacteristic_def`, `NormedSpace.le_noncompactConvexityModulus_iff`, `NormedSpace.noncompactConvexityModulus_nonneg`, `NormedSpace.noncompactConvexityModulus_le_one`, `NormedSpace.noncompactConvexityModulus_le`, `NormedSpace.monotone_noncompactConvexityModulus`, `NormedSpace.noncompactConvexityCharacteristic_nonneg`, `NormedSpace.noncompactConvexityCharacteristic_le_closedBall`, `NormedSpace.noncompactConvexityModulus_of_subsingleton`, `NormedSpace.noncompactConvexityCharacteristic_of_subsingleton`.
- `NormedSpace.modulusOfConvexity_le_noncompactConvexityModulus_kuratowski`, `NormedSpace.noncompactConvexityModulus_kuratowski_le_istratescu`, `NormedSpace.noncompactConvexityModulus_istratescu_le_hausdorff`, `NormedSpace.noncompactConvexityModulus_continuousOn_of_convexComb_ball`, `NormedSpace.noncompactConvexityModulus_hausdorff_continuousOn`.

**Literature-linked results**

- *theorem, close match* — Proves monotonicity, comparison with Clarkson's modulus of convexity across Kuratowski, Istratescu, and Hausdorff measures, and interior continuity of the Hausdorff modulus of noncompact convexity. (16 declarations; Banaś 1987)

**Sources**: [Ayerbe Toledano, Domínguez Benavides & López Acedo 1997](https://doi.org/10.1007/978-3-0348-8920-9), *Measures of Noncompactness in Metric Fixed Point Theory*; [Albiac & Kalton 2016](https://doi.org/10.1007/978-3-319-31557-7), *Topics in Banach Space Theory*; [Banaś 1987](https://doi.org/10.4153/cmb-1987-027-8), *On Modulus of Noncompact Convexity and Its Properties*; [Benyamini & Lindenstrauss 1999](https://doi.org/10.1090/coll/048), *Geometric Nonlinear Functional Analysis*


### Darbo's Fixed-Point Theorem and Iterated Closed Convex Hulls

`PaperLib.Analysis.Noncompactness.Darbo` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Noncompactness/Darbo.lean) · 40 public theorems · 4 definitions · 603 lines

This module develops the Hausdorff nested intersection theorem, Darbo's iterated closed-convex-hull and operator-image sequences, Darbo's fixed-point theorem, and its multi-step iterate generalization under standard Lean axioms:

- **Hausdorff nested intersection theorem**: in a complete pseudometric space, any decreasing sequence of nonempty closed sets with `F 0` bounded and `χ(F n) → 0` has nonempty compact intersection (`Metric.isCompact_and_nonempty_iInter_of_tendsto_hausdorffNoncompactness_zero`).
- **Darbo iterated hull and image sequences**: the closed-convex-hull sequence `Metric.darboIteratedSet` (`C₀ = C`, `C_{n+1} = closure (convexHull ℝ (f '' C_n))`) and the operator-first sequence `Metric.darboImageIteratedSet` (`A₀ = C`, `A₁ = f '' C`, `A_{n+2} = f '' closure (convexHull ℝ A_{n+1})`), together with monotonicity, invariance, semigroup addition `C_{m+k} = (C_m)_k`, and Hausdorff measure-of-noncompactness preservation.
- **Generalized, classical, and multi-step Darbo fixed-point theorems**: fixed-point existence on bounded closed convex subsets of real Banach spaces from `χ(C_n) → 0` (`Metric.exists_fixedPoint_of_tendsto_hausdorffNoncompactness_darboIteratedSet`), Darbo's `k`-set-contraction theorem for `0 ≤ k < 1` (`Metric.exists_fixedPoint_darbo`), and the multi-step contraction criterion on `C_{n₀}` or `A_{n₀}` for `n₀ ≥ 1` and `0 ≤ p < 1` (`Metric.exists_fixedPoint_of_iterate_hausdorffNoncompactness_le`, `Metric.exists_fixedPoint_of_darboImageIteratedSet_hausdorffNoncompactness_le`).
- **Infinite-dimensional separation and sharpness witnesses on `C₀(ℕ, ℝ)`**: `(1 / 2) • id` on the closed unit ball satisfies Darbo's theorem while failing relative compactness, whereas Kakutani's `1`-Lipschitz shift `Metric.kakutaniShift` shows `k < 1` cannot be relaxed to `k ≤ 1`.

**Main declarations**

- `Metric.isCompact_iInter_of_tendsto_hausdorffNoncompactness_zero`, `Metric.nonempty_iInter_of_tendsto_hausdorffNoncompactness_zero`, `Metric.isCompact_and_nonempty_iInter_of_tendsto_hausdorffNoncompactness_zero`.
- `Metric.darboIteratedSet`, `Metric.darboIteratedSet_add`, `Metric.darboIteratedSet_antitone`, `Metric.hausdorffNoncompactness_darboIteratedSet_succ`, `Metric.darboImageIteratedSet`, `Metric.darboImageIteratedSet_succ_eq_image`, `Metric.hausdorffNoncompactness_darboImageIteratedSet_succ`.
- `Metric.exists_fixedPoint_of_tendsto_hausdorffNoncompactness_darboIteratedSet`, `Metric.hausdorffNoncompactness_darboIteratedSet_le_pow`, `Metric.exists_fixedPoint_darbo`, `Metric.exists_fixedPoint_of_iterate_hausdorffNoncompactness_le`, `Metric.exists_fixedPoint_of_darboImageIteratedSet_hausdorffNoncompactness_le`.
- `Metric.hausdorffNoncompactness_half_smul_closedBall_c0`, `Metric.not_isCompact_closure_half_smul_closedBall_c0`, `Metric.kakutaniShift`, `Metric.lipschitzWith_one_kakutaniShift`, `Metric.mapsTo_kakutaniShift_closedBall`, `Metric.not_isFixedPt_kakutaniShift`, `Metric.not_exists_fixedPoint_kakutaniShift_closedBall`.

**Literature-linked results**

- *theorem, close match* — Proves Darbo's fixed point theorem and its iterated-contraction extensions on nonempty bounded closed convex Banach subsets, together with Kakutani's sharpness counterexample at contraction constant one. (40 declarations; Sadovskii 1972; Nussbaum 1970; Zeidler 1986)

**Sources**: [Akhmerov, Kamenskii, Potapov et al. 1992](https://doi.org/10.1007/978-3-0348-5727-7), *Measures of Noncompactness and Condensing Operators*; [Ayerbe Toledano, Domínguez Benavides & López Acedo 1997](https://doi.org/10.1007/978-3-0348-8920-9), *Measures of Noncompactness in Metric Fixed Point Theory*; [Sadovskii 1972](https://doi.org/10.1070/rm1972v027n01abeh001364), *Limit-compact and condensing operators*; [Zeidler 1986](https://doi.org/10.1007/978-1-4612-4838-5), *Nonlinear Functional Analysis and its Applications*; [Nussbaum 1970](https://doi.org/10.1215/s0012-7094-70-03759-2), *The radius of the essential spectrum*


### Directed Norming Seminorms, Equinormedness, and Classical Relative Compactness Criteria

`PaperLib.Analysis.Noncompactness.Equinormed` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Noncompactness/Equinormed.lean) · 51 public theorems · 10 definitions · 1,210 lines

This module develops the Gulgowski–Kasprzak–Maćkowiak (GKM) equinormedness criterion for precompactness in normed spaces equipped with a directed norming family of seminorms, together with classical relative-compactness characterizations on `ℓ¹(ℕ, ℝ)`, `C₀(ℕ, ℝ)`, `ℓ^∞(K, ℝ)`, and `K →ᵇ ℝ`.

**Main declarations**

- **Directed norming seminorm systems and Cauchy extraction (`namespace Seminorm`)**: `Seminorm.IsNormingDirected`, `Seminorm.IsNormingDirected.norm_eq_ciSup`, `Seminorm.IsNormingDirected.exists_ge_finset`, `Seminorm.IsSeminormCauchySeq`, `Seminorm.HasBoundedCauchySubseq`, `Seminorm.hasBoundedCauchySubseq_of_countable`, `Seminorm.hasBoundedCauchySubseq_of_countable_finset_proj`, and `Seminorm.hasBoundedCauchySubseq_of_countable_finset_abs`.
- **Equinormedness and GKM precompactness (`namespace Seminorm`)**: `Seminorm.IsEquinormed`, `Seminorm.isEquinormed_empty`, `Seminorm.isEquinormed_singleton`, `Seminorm.IsEquinormed.mono`, `Seminorm.IsEquinormed.union`, `Seminorm.IsEquinormed.closure`, `Seminorm.isEquinormed_of_totallyBounded`, `Seminorm.totallyBounded_iff_isBounded_and_isEquinormed_sub`, and `Seminorm.isCompact_closure_iff_isBounded_and_isEquinormed_sub`.
- **Classical sequence and bounded-function relative-compactness criteria**: `lp.onePrefixSeminorm`, `lp.isCompact_closure_one_iff_uniform_tail`, `lp.isCompact_closure_one_iff_uniform_tail_subtype`, `ZeroAtInftyContinuousMap.prefixSeminorm`, `ZeroAtInftyContinuousMap.isCompact_closure_nat_iff_uniform_tail`, `lp.isCompact_closure_top_iff_finite_cover_osc`, `lp.isCompact_closure_top_nat_iff`, and `BoundedContinuousFunction.isCompact_closure_iff_open_cover_osc`.
- **Non-vacuity and sharpness witnesses**: `ZeroAtInftyContinuousMap.equinormedNotCompactSet` (`{e_0 + e_{n+1} | n : ℕ}` in `C₀(ℕ, ℝ)`), which is bounded and equinormed while `A - A` is not equinormed and `closure A` is not compact, together with positive and negative infinite witnesses (`ZeroAtInftyContinuousMap.geomDecaySet`, `lp.geomDecaySet`, `lp.unitSingleSet`).

**Literature-linked results**

- *theorem, close match* — Characterizes total boundedness via boundedness and difference-set equinormedness and deduces uniform-tail and finite-partition-oscillation precompactness criteria in l_1, c_0, l_infty, and bounded continuous functions. (51 declarations; Banaś & Mursaleen 2014; Mursaleen & Noman 2010)

**Sources**: [Akhmerov, Kamenskii, Potapov et al. 1992](https://doi.org/10.1007/978-3-0348-5727-7), *Measures of Noncompactness and Condensing Operators*; [Albiac & Kalton 2016](https://doi.org/10.1007/978-3-319-31557-7), *Topics in Banach Space Theory*; [Banaś & Mursaleen 2014](https://doi.org/10.1007/978-81-322-1886-9), *Sequence Spaces and Measures of Noncompactness with Applications to Differential and Integral Equations*; [Mursaleen & Noman 2010](https://doi.org/10.1016/j.na.2010.06.030), *Compactness by the Hausdorff measure of noncompactness*


### Hilbert-Space Noncompactness, Basis Projections, and Bochner Integrals

`PaperLib.Analysis.Noncompactness.HilbertBochner` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Noncompactness/HilbertBochner.lean) · 55 public theorems · 2 definitions · 1,428 lines

This module develops Hilbert-space noncompactness comparisons, finite-rank orthogonal projections from a Hilbert basis, and Bochner interval-integral measure-of-noncompactness inequalities:

- **Kuratowski–Hausdorff comparison and Hilbert Jung theorem**: `Metric.kuratowskiMeasure_le_two_mul_hausdorff` (from `PaperLib.Analysis.Noncompactness.Kuratowski`) gives `α(A) ≤ 2 χ(A)` in any pseudometric space, `Metric.exists_mem_closedBall_diam_div_sqrt_two` proves Jung's theorem in real Hilbert spaces (`∃ c ∈ closure (convexHull ℝ S), ∀ x ∈ S, ‖x - c‖ ≤ diam S / √2`), and `Metric.sqrt_two_mul_hausdorffNoncompactness_le_kuratowskiMeasure` deduces the sharp Hilbert-space inequality `√2 χ(A) ≤ α(A)`.
- **Finite-rank orthogonal projections**: `HilbertBasis.hilbertProj b s` is the orthogonal projection onto the finite span of `{b i | i ∈ s}`, with contraction, orthogonality, idempotency, self-adjointness, commutation, and compactness properties. For any monotone exhausting sequence `s : ℕ → Finset ι`, we prove strong convergence, weak-diagonal convergence (`HilbertBasis.tendsto_toWeakSpace_hilbertProj_comp`), uniform convergence on totally bounded sets, the Goldenštein–Gohberg–Markus equality `HilbertBasis.hausdorffNoncompactness_eq_iInf_projRemainderSup`, and the diagonal projection MNC inequalities `HilbertBasis.hausdorffNoncompactness_image_hilbertProj_le` (constant `1`) and `HilbertBasis.kuratowskiMeasure_image_hilbertProj_le` (constant `√2`).
- **Bochner interval-integral interchange**: For sequences `v : ℕ → ℝ → H` of `AEStronglyMeasurable` functions on `[a, b]` dominated by an `L¹([a, b])` function `ψ` into a separable real Hilbert space `H`, we prove measurability and integrability of `t ↦ χ({v n t : n ∈ ℕ})`, the Hausdorff integral interchange inequality `Metric.hausdorffNoncompactness_intervalIntegral_le` (constant `1`), the unconditional extended Kuratowski lower-Lebesgue bound `Metric.eKuratowskiMeasure_intervalIntegral_le_lintegral`, and the Bochner Kuratowski integral interchange inequality `Metric.kuratowskiMeasure_intervalIntegral_le` (constant `√2`, plus an equicontinuous version requiring no measurability hypothesis on `α`).
- **Separation and sharpness witnesses**: Exact evaluation on the orthonormal basis `E₀ = Set.range (fun n ↦ lp.single 2 n (1 : ℝ))` in `ℓ²(ℕ, ℝ)` (`χ(E₀) = 1`, `α(E₀) = √2`), showing sharpness of `√2 χ(A) ≤ α(A)`, alongside sharpness witnesses for the constant `1` in the diagonal projection and Bochner integral inequalities.

**Main declarations**

- `Metric.eKuratowskiMeasure_le_ofReal_two_mul_hausdorffNoncompactness`, `Metric.hausdorffNoncompactness_eq_zero_iff_kuratowskiMeasure_eq_zero`, `Metric.exists_mem_closedBall_diam_div_sqrt_two`, `Metric.hausdorffNoncompactness_le_diam_div_sqrt_two`, `Metric.sqrt_two_mul_hausdorffNoncompactness_le_kuratowskiMeasure`.
- `HilbertBasis.hilbertProj`, `HilbertBasis.tendsto_hilbertProj`, `HilbertBasis.tendsto_toWeakSpace_hilbertProj_comp`, `HilbertBasis.tendsto_projRemainderSup_hilbertProj_eq_zero_of_totallyBounded`, `HilbertBasis.hausdorffNoncompactness_eq_iInf_projRemainderSup`, `HilbertBasis.hausdorffNoncompactness_image_hilbertProj_le`, `HilbertBasis.kuratowskiMeasure_image_hilbertProj_le`.
- `Metric.aestronglyMeasurable_hausdorffNoncompactness_range`, `Metric.intervalIntegrable_hausdorffNoncompactness_range`, `Metric.hausdorffNoncompactness_intervalIntegral_le`, `Metric.eKuratowskiMeasure_intervalIntegral_le_lintegral`, `Metric.kuratowskiMeasure_intervalIntegral_le`, `Metric.kuratowskiMeasure_intervalIntegral_le_of_equicontinuous`.
- `Metric.hausdorffNoncompactness_range_lp_two_single`, `Metric.kuratowskiMeasure_range_lp_two_single`, `HilbertBasis.hausdorffNoncompactness_image_hilbertProj_sharp_witness`, `Metric.hausdorffNoncompactness_intervalIntegral_sharp_witness`.

**Literature-linked results**

- *theorem, close match* — Proves the Hilbert-space Jung ratio sqrt(2) between Hausdorff and Kuratowski measures of noncompactness, orthonormal tail-projection formulas, and factor-one Bochner integral inequalities on Hilbert spaces. (55 declarations; Heinz 1983; Mönch 1980; Banaś & Mursaleen 2014)

**Sources**: [Akhmerov, Kamenskii, Potapov et al. 1992](https://doi.org/10.1007/978-3-0348-5727-7), *Measures of Noncompactness and Condensing Operators*; [Deimling 1985](https://doi.org/10.1007/978-3-662-00547-7), *Nonlinear Functional Analysis*; [Heinz 1983](https://doi.org/10.1016/0362-546x(83)90006-8), *On the behaviour of measures of noncompactness with respect to differentiation and integration of vector-valued functions*; [Banaś & Mursaleen 2014](https://doi.org/10.1007/978-81-322-1886-9), *Sequence Spaces and Measures of Noncompactness with Applications to Differential and Integral Equations*; [Mönch 1980](https://doi.org/10.1016/0362-546x(80)90010-3), *Boundary value problems for nonlinear ordinary differential equations of second order in Banach spaces*


### Istrăţescu Separation Measure of Noncompactness, Ball Addition, and Minimal Sets

`PaperLib.Analysis.Noncompactness.Kuratowski` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Noncompactness/Kuratowski.lean) · 35 public theorems · 7 definitions · 902 lines

Flags: 1 formalization caveat

This module develops the Istrăţescu separation measure of noncompactness `β(Q)` (`Metric.istratescuNoncompactness`), compares it with the Hausdorff measure `χ(Q)` (`Metric.hausdorffNoncompactness`) and Kuratowski measure `α(Q)` (`Metric.kuratowskiMeasure`) via `χ(Q) ≤ β(Q) ≤ α(Q) ≤ 2 χ(Q)`, proves the infinite-dimensional ball-addition identity `χ(Q + t • closedBall 0 1) = χ(Q) + t`, and establishes the axiomatic theory of measures of noncompactness and `φ`-minimal sets (`Metric.IsMinimalFor`, `Metric.IsMinimalizable`, `Metric.IsStrictlyMinimalizable`, and Benavides's minimalizability theorems for `β` and `χ`).

**Main declarations**

- `Metric.IsInfinitelySeparated`, `Metric.istratescuNoncompactness`: infinite `r`-separated sequences, Istrăţescu separation measure `β(Q)`, and its bounded-set calculus.
- `Metric.kuratowskiMeasure_le_of_hasDiamCover`, `Metric.exists_hasDiamCover_of_kuratowskiMeasure_lt`, `Metric.hausdorffNoncompactness_le_istratescuNoncompactness`, `Metric.istratescuNoncompactness_le_kuratowskiMeasure`, `Metric.kuratowskiMeasure_le_two_mul_hausdorff`, `Metric.hausdorffNoncompactness_add_closedBall`: diameter-cover interface, comparison chain `χ ≤ β ≤ α ≤ 2 χ`, and infinite-dimensional ball addition.
- `Metric.IsTopologicalMNC`, `Metric.IsUnionMaxMNC`, `Metric.IsMinimalFor`, `Metric.IsMinimalizable`, `Metric.IsStrictlyMinimalizable`, `Metric.exists_isMinimalFor_of_union_eq`, `Metric.exists_isMinimalFor_kuratowskiMeasure`, `Metric.isMinimalFor_istratescu_of_kuratowskiMeasure`, `Metric.isMinimalizable_istratescuNoncompactness`, `Metric.isStrictlyMinimalizable_hausdorffNoncompactness`: axiomatic MNCs and minimal sets.

**Literature-linked results**

- *theorem, close match* — Proves the sandwich inequalities chi &lt;= beta &lt;= alpha &lt;= 2 chi, metric MNC properties of Istratescu's measure, and minimalizability of Kuratowski, Istratescu, and Hausdorff measures in infinite-dimensional normed spaces. (35 declarations; Kuratowski 1930; Banaś 1987; Banaś & Mursaleen 2014)

**Sources**: [Ayerbe Toledano, Domínguez Benavides & López Acedo 1997](https://doi.org/10.1007/978-3-0348-8920-9), *Measures of Noncompactness in Metric Fixed Point Theory*; [Akhmerov, Kamenskii, Potapov et al. 1992](https://doi.org/10.1007/978-3-0348-5727-7), *Measures of Noncompactness and Condensing Operators*; [Kuratowski 1930](https://doi.org/10.4064/fm-15-1-301-309), *Sur les espaces complets*; [Banaś 1987](https://doi.org/10.4153/cmb-1987-027-8), *On Modulus of Noncompact Convexity and Its Properties*; [Banaś & Mursaleen 2014](https://doi.org/10.1007/978-81-322-1886-9), *Sequence Spaces and Measures of Noncompactness with Applications to Differential and Integral Equations*


### Operator Hausdorff Measure of Noncompactness and Schauder-Basis Tail Estimates

`PaperLib.Analysis.Noncompactness.Operator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Noncompactness/Operator.lean) · 56 public theorems · 2 definitions · 920 lines

Flags: 1 formalization caveat

This module develops the operator Hausdorff measure of noncompactness `χ(L)` for bounded linear operators `L : E →L[𝕜] F`, its characterization of compact operators, the Goldenštein–Gohberg–Markus / Banaś–Goebel projection remainder inequalities on Banach spaces with a Schauder basis, and the exact tail limit formula in `C₀(ℕ, 𝕜)`.

**Main declarations**

- `ContinuousLinearMap.hausdorffNoncompactness`: operator Hausdorff measure of noncompactness `χ(L) = χ(L '' closedBall 0 1)`, its seminorm, ball/sphere equivalences, image/composition submultiplicativity, and linear-isometry invariance.
- Compact operator criteria: vanishing on compact operators, compact-perturbation invariance, `ContinuousLinearMap.hausdorffNoncompactness_eq_zero_iff`, and sequential characterization `ContinuousLinearMap.isCompactOperator_iff_exists_subseq_tendsto`.
- `NormedSpace.projRemainderSup`: projection remainder supremum `sup_{x ∈ Q} ‖x - P x‖` and `NormedSpace.projRemainderSup_image_closedBall_eq_opNorm`.
- `SchauderBasis`: Goldenštein–Gohberg–Markus / Banaś–Goebel two-sided inequalities for bounded sets and bounded linear operators.
- `ZeroAtInftyContinuousMap`: exact tail limit formula and monotone convergence in `C₀(ℕ, 𝕜)`, together with non-degenerate `[Nontrivial]` witnesses on `ℝ` and `C₀(ℕ, ℝ)`.

**Literature-linked results**

- *theorem, close match* — Proves seminorm, submultiplicativity, and compact-perturbation invariance of the operator Hausdorff MNC together with exact Schauder-basis and c_0 tail-projection formulas. (56 declarations; Nussbaum 1970; Lebow & Schechter 1971; Mursaleen & Noman 2010; Banaś & Mursaleen 2014)

**Sources**: [Akhmerov, Kamenskii, Potapov et al. 1992](https://doi.org/10.1007/978-3-0348-5727-7), *Measures of Noncompactness and Condensing Operators*; [Albiac & Kalton 2016](https://doi.org/10.1007/978-3-319-31557-7), *Topics in Banach Space Theory*; [Nussbaum 1970](https://doi.org/10.1215/s0012-7094-70-03759-2), *The radius of the essential spectrum*; [Lebow & Schechter 1971](https://doi.org/10.1016/0022-1236(71)90041-3), *Semigroups of operators and measures of noncompactness*; [Mursaleen & Noman 2010](https://doi.org/10.1016/j.na.2010.06.030), *Compactness by the Hausdorff measure of noncompactness*; [Banaś & Mursaleen 2014](https://doi.org/10.1007/978-81-322-1886-9), *Sequence Spaces and Measures of Noncompactness with Applications to Differential and Integral Equations*


### Essential Growth Bound and Compact Perturbations of `C₀`-Semigroups

`PaperLib.Analysis.Noncompactness.Semigroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Noncompactness/Semigroup.lean) · 53 public theorems · 2 definitions · 1,074 lines

This module develops the Hausdorff essential growth bound (essential growth abscissa) `ω_ess(S)` for strongly continuous one-parameter semigroups (`StronglyContinuousSemigroup`) on real normed and Banach spaces, following Engel–Nagel (Section IV.2.9–IV.2.10), Webb (1979), and Voigt (1980).

**Main declarations**

- `TauCeti.Semigroups.StronglyContinuousSemigroup.HasEssentialGrowthBound`: exponential bound `χ(S.realOperator t) ≤ M * exp (ω * t)` for all `t ≥ 0`, with monotonicity, growth-bound comparison (`HasGrowthBound.hasEssentialGrowthBound`), exponential-shift invariance (`HasEssentialGrowthBound.expShift`, `hasEssentialGrowthBound_expShift_iff`), and similarity transport (`HasEssentialGrowthBound.similar`).
- `TauCeti.Semigroups.StronglyContinuousSemigroup.essentialGrowthBound`: extended-real essential growth bound `ω_ess(S) = sInf { (ω : EReal) | ∃ M, S.HasEssentialGrowthBound ω M }`, with `essentialGrowthBound_le_of_hasEssentialGrowthBound`, `exists_hasEssentialGrowthBound_of_essentialGrowthBound_lt`, `essentialGrowthBound_le_growthBound`, `essentialGrowthBound_lt_top`, `essentialGrowthBound_subsingleton`, `essentialGrowthBound_eq_bot_of_finiteDimensional`, `essentialGrowthBound_id_of_not_finiteDimensional`, `ContractionSemigroup.essentialGrowthBound_nonpos`, `essentialGrowthBound_ofBounded_le`, `essentialGrowthBound_expShift`, and `essentialGrowthBound_similar`.
- Single-time essential growth bound theorem (on complete normed spaces, using submultiplicativity of `ContinuousLinearMap.hausdorffNoncompactness`): `exists_hasEssentialGrowthBound_of_hausdorffNoncompactness_le_exp`, `essentialGrowthBound_le_of_hausdorffNoncompactness_le_exp`, `exists_hasEssentialGrowthBound_of_hausdorffNoncompactness_le_const`, `essentialGrowthBound_le_log_div_of_hausdorffNoncompactness_le`, `essentialGrowthBound_le_log_hausdorffNoncompactness_div`, `essentialGrowthBound_lt_zero_of_hausdorffNoncompactness_lt_one`, `essentialGrowthBound_lt_zero_tfae`, `essentialGrowthBound_eq_bot_of_hausdorffNoncompactness_eq_zero`, `essentialGrowthBound_eq_bot_of_isCompactOperator`, and `IsEventuallyCompact.essentialGrowthBound_eq_bot`.
- Compact-perturbation invariance (Webb–Voigt theorem): `hausdorffNoncompactness_realOperator_eq_of_isCompactOperator_sub`, `hasEssentialGrowthBound_iff_of_isCompactOperator_sub`, `essentialGrowthBound_eq_of_isCompactOperator_sub`, `isCompactOperator_realOperator_sub_of_duhamel`, `essentialGrowthBound_eq_of_duhamel`, `isCompactOperator_realOperator_sub_of_generator_eq_vadd`, `hausdorffNoncompactness_realOperator_eq_of_generator_eq_vadd`, `essentialGrowthBound_eq_of_generator_eq_vadd`, and `exists_generator_eq_vadd_essentialGrowthBound_eq`.
- Domain-authentic positive, negative, and compact-perturbation separation witnesses on `ℝ` and `ℓ²(ℕ) = lp (fun _ : ℕ ↦ ℝ) 2`.

**Literature-linked results**

- *theorem, close match* — Proves logarithmic upper bounds, spectral-shift and similarity laws, characterization of negative essential growth bound, vanishing on eventually compact semigroups, and Voigt's Duhamel invariance under compact generator perturbations. (53 declarations; Nussbaum 1970; Voigt 1980; Lebow & Schechter 1971)

**Sources**: [Engel & Nagel 2000](https://doi.org/10.1007/b97696), *One-Parameter Semigroups for Linear Evolution Equations*; [Akhmerov, Kamenskii, Potapov et al. 1992](https://doi.org/10.1007/978-3-0348-5727-7), *Measures of Noncompactness and Condensing Operators*; [Nussbaum 1970](https://doi.org/10.1215/s0012-7094-70-03759-2), *The radius of the essential spectrum*; [Voigt 1980](https://doi.org/10.1007/bf01303264), *A perturbation theorem for the essential spectral radius of strongly continuous semigroups*; [Lebow & Schechter 1971](https://doi.org/10.1016/0022-1236(71)90041-3), *Semigroups of operators and measures of noncompactness*


### Countable Closed ε-Nets and the Measure of Non-Separability

`PaperLib.Analysis.Noncompactness.Separability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Noncompactness/Separability.lean) · 54 public theorems · 3 definitions · 815 lines

Flags: 1 formalization caveat

This module develops countable closed `ε`-nets and the measure of non-separability `Metric.nonseparability` on pseudometric and normed spaces:

- `Metric.IsCountableClosedNet`, `Metric.HasCountableClosedNet`: countable closed `ε`-nets, monotonicity, union/closure behavior, and normed-space Minkowskian ball covering `Q ⊆ C + ε • closedBall 0 1`.
- `Metric.nonseparability`: the infimal positive radius `ε > 0` admitting a countable closed `ε`-net, its bounded-set metric/normed calculus, comparison with `Metric.hausdorffNoncompactness` and `Metric.directedHausdorffDist`, and characterization of separable sets.
- Unit-ball `{0, 1}` dichotomy (`Metric.nonseparability_closedBall_zero_one_eq_zero_or_one`), predual separability transfer (`NormedSpace.separableSpace_of_separableSpace_strongDual`), dual unit-ball comparison (`Metric.nonseparability_closedBall_le_strongDual`), and exact value `1` on the unit-modulus coordinate cube in `ℓ^∞(ℕ, 𝕜)` (`lp.nonseparability_unitSphereCoord_eq_one`).

**Main declarations**

- `Metric.IsCountableClosedNet`, `Metric.HasCountableClosedNet`, `Metric.isCountableClosedNet_def`, `Metric.hasCountableClosedNet_def`, `Metric.isCountableClosedNet_iff_subset_biUnion_closedBall`, `Metric.HasFiniteEpsNet.hasCountableClosedNet`, `Bornology.IsBounded.exists_hasCountableClosedNet`, `Metric.nonempty_setOf_hasCountableClosedNet`, `Metric.bddBelow_setOf_hasCountableClosedNet`, `Metric.HasCountableClosedNet.closure_add`, `IsometryEquiv.hasCountableClosedNet_image_iff`.
- `Metric.nonseparability`, `Metric.nonseparability_def`, `Metric.nonseparability_nonneg`, `Metric.nonseparability_empty`, `Metric.nonseparability_singleton`, `Metric.nonseparability_le_of_hasCountableClosedNet`, `Metric.exists_hasCountableClosedNet_of_nonseparability_lt`, `Metric.hasCountableClosedNet_of_nonseparability_lt`, `Metric.nonseparability_eq_zero_of_isSeparable`, `Metric.nonseparability_eq_zero_iff`, `Metric.nonseparability_mono`, `Metric.nonseparability_closure`, `Metric.nonseparability_union`, `Metric.nonseparability_inter_le`, `Metric.nonseparability_le_hausdorffNoncompactness`, `IsometryEquiv.nonseparability_image`, `Metric.nonseparability_image_le_of_lipschitz`, `Metric.nonseparability_le_directedHausdorffDist_of_isSeparable`, `Metric.nonseparability_closedBall_le`.
- Normed-space and operator calculus: `Metric.hasCountableClosedNet_iff_subset_add_smul_closedBall`, `Metric.nonseparability_eq_sInf_add_smul_closedBall`, `Metric.nonseparability_vadd`, `Metric.nonseparability_add_le`, `Metric.nonseparability_smul`, `ContinuousLinearMap.nonseparability_image_le`.
- Unit-ball `{0, 1}` dichotomy, dual comparison, and `ℓ^∞` / `ℓ¹` witnesses: `Metric.nonseparability_closedBall_zero_one_le_one`, `Metric.nonseparability_closedBall_zero_one_eq_zero_or_one`, `Metric.nonseparability_closedBall_zero_one_eq_zero_iff`, `Metric.nonseparability_closedBall_zero_one_eq_one_iff`, `NormedSpace.separableSpace_of_separableSpace_strongDual`, `Metric.nonseparability_closedBall_le_strongDual`, `lp.nonseparability_unitSphereCoord_eq_one`, `lp.nonseparability_closedBall_infty_nat`, `lp.not_separableSpace_infty_nat`, `Metric.nonseparability_closedBall_lp_one_eq_zero`, `Metric.nonseparability_lt_hausdorffNoncompactness_lp_one_witness`.

**Literature-linked results**

- *theorem, close match* — Proves metric-invariance and subadditivity of nonseparability, the zero-or-one dichotomy on the unit ball of a normed space, dual-ball domination, and unit-ball value one on l_infty(N). (54 declarations; Hagler & Johnson 1977; Banaś & Mursaleen 2014)

**Sources**: [Ayerbe Toledano, Domínguez Benavides & López Acedo 1997](https://doi.org/10.1007/978-3-0348-8920-9), *Measures of Noncompactness in Metric Fixed Point Theory*; [Albiac & Kalton 2016](https://doi.org/10.1007/978-3-319-31557-7), *Topics in Banach Space Theory*; [Hagler & Johnson 1977](https://doi.org/10.1007/bf02760638), *On Banach spaces whose dual balls are not weak* sequentially compact*; [Banaś & Mursaleen 2014](https://doi.org/10.1007/978-81-322-1886-9), *Sequence Spaces and Measures of Noncompactness with Applications to Differential and Integral Equations*


### Coordinate Geometry and Kuratowski-Minimal Sets in $\ell_p(\mathbb{N}, \mathbb{R})$

`PaperLib.Analysis.Noncompactness.SequenceSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Noncompactness/SequenceSpace.lean) · 32 public theorems · 4 definitions · 908 lines

Flags: 1 formalization caveat

Coordinate geometry of $\ell_p(\mathbb{N}, \mathbb{R})$ ($1 \le p < \infty$), coordinatewise compactness and the Brezis–Lieb limit identity, the Hausdorff tail-supremum formula, and Ayerbe Toledano–Domínguez Benavides–López Acedo's proportional identity $\alpha(A) = 2^{1/p}\chi(A)$ on bounded $\alpha$-minimal subsets.

**Main declarations**

- `NormedSpace.lpBasis`, `NormedSpace.lpTrunc`, `NormedSpace.lpTail`, `NormedSpace.lpTailSup`: canonical coordinate unit vectors $e_n$, finite-rank initial projections $P_N$, tail projections $R_N = I - P_N$, $\ell_p$ Pythagorean splitting, disjoint-support norm-power additivity, and the tail-supremum formula $\chi(Q) = \lim_{N \to \infty} \sup_{x \in Q} \|R_N x\|_p$.
- `NormedSpace.lp_separableSpace`, `NormedSpace.lp_exists_subseq_tendsto_coord`, `NormedSpace.lp_tendsto_norm_rpow_sub_brezisLieb`, `NormedSpace.lp_tendsto_norm_sub_rpow_brezisLieb`, `NormedSpace.lp_istratescuNoncompactness_le`, `NormedSpace.lp_exists_glidingHump_subseq`, `NormedSpace.lp_kuratowskiMeasure_eq_two_rpow_hausdorff_of_isMinimalFor`.

**Literature-linked results**

- *theorem, close match* — Proves the exact coordinate-tail limit formula for the Hausdorff measure of noncompactness in l_p, the Brezis-Lieb norm-splitting identity, and exact p-dependent Istratescu and Kuratowski comparison ratios. (32 declarations; Banaś & Mursaleen 2014; Mursaleen & Noman 2010; Brézis & Lieb 1983)

**Sources**: [Akhmerov, Kamenskii, Potapov et al. 1992](https://doi.org/10.1007/978-3-0348-5727-7), *Measures of Noncompactness and Condensing Operators*; [Albiac & Kalton 2016](https://doi.org/10.1007/978-3-319-31557-7), *Topics in Banach Space Theory*; [Banaś & Mursaleen 2014](https://doi.org/10.1007/978-81-322-1886-9), *Sequence Spaces and Measures of Noncompactness with Applications to Differential and Integral Equations*; [Mursaleen & Noman 2010](https://doi.org/10.1016/j.na.2010.06.030), *Compactness by the Hausdorff measure of noncompactness*; [Brézis & Lieb 1983](https://doi.org/10.1090/s0002-9939-1983-0699419-3), *A Relation Between Pointwise Convergence of Functions and Convergence of Functionals*


### Classical Moduli of Noncompact Convexity in $\ell_p(\mathbb{N}, \mathbb{R})$

`PaperLib.Analysis.Noncompactness.SequenceSpaceModuli` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Noncompactness/SequenceSpaceModuli.lean) · 7 public theorems · 2 definitions · 1,238 lines

Exact closed-form evaluations of the Goebel–Sękowski moduli of noncompact convexity $\Delta_{\ell_p, \varphi}$ for $\varphi \in \{\chi, \beta, \alpha\}$ ($1 < p < \infty$), exact Kuratowski unit-ball evaluation $\alpha(\overline{B}_{\ell_p}(0, 1)) = 2$ ($1 \le p < \infty$), and $p = 1$ boundary evaluations on $\ell_1(\mathbb{N}, \mathbb{R})$.

**Main declarations**

- `NormedSpace.lp_noncompactConvexityModulus_hausdorff`, `NormedSpace.lp_noncompactConvexityModulus_istratescu`, `NormedSpace.lp_noncompactConvexityModulus_kuratowski`, `NormedSpace.lp_kuratowskiMeasure_closedBall_eq_two`.
- `NormedSpace.lp_one_noncompactConvexityModulus_hausdorff`, `NormedSpace.lp_one_noncompactConvexityModulus_istratescu`, `NormedSpace.lp_one_noncompactConvexityModulus_kuratowski`.

**Literature-linked results**

- *theorem, close match* — Computes the exact Goebel-Sekowski moduli of noncompact convexity of l_p(N, R) for 1 &lt;= p &lt; infty with respect to the Hausdorff, Istratescu, and Kuratowski measures of noncompactness. (7 declarations; Banaś 1987; Banaś & Mursaleen 2014)

**Sources**: [Ayerbe Toledano, Domínguez Benavides & López Acedo 1997](https://doi.org/10.1007/978-3-0348-8920-9), *Measures of Noncompactness in Metric Fixed Point Theory*; [Albiac & Kalton 2016](https://doi.org/10.1007/978-3-319-31557-7), *Topics in Banach Space Theory*; [Banaś 1987](https://doi.org/10.4153/cmb-1987-027-8), *On Modulus of Noncompact Convexity and Its Properties*; [Banaś & Mursaleen 2014](https://doi.org/10.1007/978-81-322-1886-9), *Sequence Spaces and Measures of Noncompactness with Applications to Differential and Integral Equations*


### De Blasi / Weak-Star Bidual Measures of Weak Noncompactness

`PaperLib.Analysis.Noncompactness.Weak` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Noncompactness/Weak.lean) · 49 public theorems · 8 definitions · 1,460 lines

Flags: 1 formalization caveat

This module develops set-to-set infimal distance `Metric.infSetDist` on pseudometric spaces together with the weak-star bidual measures of weak noncompactness on normed spaces:

- `Metric.infSetDist`: the set-to-set infimal distance `infSetDist C D = sInf ((fun x ↦ infDist x D) '' C)` and its symmetry, nonnegativity, and pairwise-distance characterization on nonempty sets.
- `NormedSpace.weakStarClosureBidual` and `NormedSpace.weakStarClusterPtsBidual`: the weak-star closure of the canonical bidual image of a set `A ⊆ X` and the set of weak-star cluster points of the canonical bidual image of a sequence `u : ℕ → X`, viewed inside `StrongDual 𝕜 (StrongDual 𝕜 X)`.
- `NormedSpace.weakNoncompactness` and `NormedSpace.weakClusterNoncompactness`: the bidual directed-Hausdorff measure of weak noncompactness `ω(A)` and the sequential weak-star cluster-point measure `wk(A)`.

**Main declarations**

- `Metric.infSetDist`, `Metric.infSetDist_def`, `Metric.infSetDist_nonneg`, `Metric.infSetDist_empty_left`, `Metric.infSetDist_empty_right`, `Metric.infSetDist_le_infDist_of_mem`, `Metric.infSetDist_le_dist_of_mem`, `Metric.le_infSetDist_iff`, `Metric.infSetDist_eq_sInf_dist`, `Metric.infSetDist_comm`.
- `NormedSpace.weakStarClosureBidual`, `NormedSpace.weakStarClusterPtsBidual`, `NormedSpace.weakNoncompactness`, `NormedSpace.weakClusterNoncompactness`, and their `_def`, membership, nonnegativity, empty-set, monotonicity, Banach–Alaoglu boundedness/cluster-point, and Goldstine unit-ball identities (`NormedSpace.weakStarClosureBidual_closedBall_zero_one`, `NormedSpace.weakNoncompactness_closedBall_zero_one_eq`, `NormedSpace.weakNoncompactness_closedBall_zero_one_le_one`, `NormedSpace.weakClusterNoncompactness_closedBall_zero_one_le_one`).
- Angosto–Cascales comparison and relative weak compactness: `NormedSpace.weakClusterNoncompactness_le_weakNoncompactness`, `NormedSpace.weakNoncompactness_le_two_mul_weakClusterNoncompactness`, `NormedSpace.weakNoncompactness_eq_zero_iff`, `NormedSpace.weakClusterNoncompactness_eq_zero_iff`.
- Granero subspace comparison: `NormedSpace.weakNoncompactness_image_subtype_le`, `NormedSpace.weakNoncompactness_le_two_mul_image_subtype`, `NormedSpace.weakClusterNoncompactness_image_subtype_le`, `NormedSpace.weakClusterNoncompactness_le_two_mul_image_subtype`.
- Granero–Hernández–Pfitzner unit-ball `{0, 1}` dichotomy and dual symmetry: `NormedSpace.weakNoncompactness_closedBall_eq_zero_of_reflexive`, `NormedSpace.weakClusterNoncompactness_closedBall_eq_zero_of_reflexive`, `NormedSpace.weakClusterNoncompactness_closedBall_eq_one_of_not_reflexive`, `NormedSpace.weakNoncompactness_closedBall_eq_one_of_not_reflexive`, `NormedSpace.weakClusterNoncompactness_closedBall_eq_zero_or_one`, `NormedSpace.weakNoncompactness_closedBall_eq_zero_or_one`, `NormedSpace.weakClusterNoncompactness_closedBall_strongDual_eq`, `NormedSpace.weakNoncompactness_closedBall_strongDual_eq`.

**Literature-linked results**

- *theorem, close match* — Proves equivalence of the bidual and sequential cluster-point measures of weak noncompactness, characterization of relative weak compactness, and the zero-or-one reflexivity dichotomy on the unit ball. (49 declarations; Banaś & Rivero 1988; Angosto & Cascales 2009; Davis, Figiel, Johnson & Pełczyński 1974)

**Sources**: [Albiac & Kalton 2016](https://doi.org/10.1007/978-3-319-31557-7), *Topics in Banach Space Theory*; [Deimling 1985](https://doi.org/10.1007/978-3-662-00547-7), *Nonlinear Functional Analysis*; [Banaś & Rivero 1988](https://doi.org/10.1007/bf01762795), *On measures of weak noncompactness*; [Angosto & Cascales 2009](https://doi.org/10.1016/j.topol.2008.12.011), *Measures of weak noncompactness in Banach spaces*; [Davis, Figiel, Johnson & Pełczyński 1974](https://doi.org/10.1016/0022-1236(74)90044-5), *Factoring weakly compact operators*


