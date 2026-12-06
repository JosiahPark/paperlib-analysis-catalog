# Almost Periodic

Area `PaperLib.Analysis.AlmostPeriodic` of DeepMind's PaperLib: 9 modules, 379 public theorems, 49 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 73 | Bohr Almost Periodic and Asymptotically Almost Periodic Functions on Metric Spaces |
| `BochnerCriterion` | 20 | Bochner, Haraux, and Ruess–Summers Compactness Criteria for Almost Periodic Functions |
| `Bogolyubov` | 24 | Bogolyubov's Theorem on `ℤⁿ` and `ℝⁿ` |
| `Bohr` | 54 | Bohr Almost Periodic Functions, Uniform Families, and Sequences |
| `ImpulsiveCauchy` | 59 | Impulsive Cauchy Matrices and Transition Product Estimates |
| `ImpulsiveHalanay` | 16 | Impulsive Halanay-Type Delay Differential Inequalities |
| `ImpulsiveSequence` | 47 | Impulsive Time Sequences and Uniformly Almost Periodic Difference Families |
| `NormedGroup` | 39 | Bohr Almost Periodic Functions on Normed Additive Groups |
| `PiecewiseLeftCont` | 47 | Piecewise Left-Continuous Almost-Periodic Functions and Sawtooth Lifting |

### Bohr Almost Periodic and Asymptotically Almost Periodic Functions on Metric Spaces

`PaperLib.Analysis.AlmostPeriodic.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/AlmostPeriodic/Basic.lean) · 73 public theorems · 11 definitions · 932 lines

Foundational theory of relatively dense subsets of `ℝ` and `ℝ≥0`, translation and restriction operators on `BoundedContinuousFunction`, Bohr almost periodic functions `ℝ → X`, and asymptotically almost periodic functions `ℝ≥0 → X` taking values in a metric (or pseudometric) space `X`, together with periodic extensions of eventually periodic functions on `ℝ≥0`.

**Main declarations**

- **Relative density**: `IsRelativelyDense`, `IsRelativelyDenseNonneg`, `isRelativelyDense_univ`, `isRelativelyDenseNonneg_univ`, `IsRelativelyDense.mono`, `IsRelativelyDenseNonneg.mono`, `isRelativelyDense_zsmul`, `isRelativelyDenseNonneg_nsmul`, `IsRelativelyDenseNonneg.union_neg`.
- **Bounded continuous function shifts and restriction**: `BoundedContinuousFunction.shift`, `BoundedContinuousFunction.shiftNonneg`, `BoundedContinuousFunction.restrictNonneg`, `BoundedContinuousFunction.dist_shift`, `BoundedContinuousFunction.dist_shift_neg`, `BoundedContinuousFunction.lipschitzWith_shift`, `BoundedContinuousFunction.lipschitzWith_shiftNonneg`, `BoundedContinuousFunction.lipschitzWith_restrictNonneg`, `BoundedContinuousFunction.continuous_shift_of_uniformContinuous`, `BoundedContinuousFunction.continuous_shiftNonneg_of_uniformContinuous`, `BoundedContinuousFunction.isCompact_range_shift_of_periodic`.
- **Bohr almost periodic functions**: `almostPeriods`, `mem_almostPeriods_iff_sSup`, `mem_almostPeriods_coe_iff`, `IsAlmostPeriodic`, `IsAlmostPeriodic.uniformContinuous`, `IsAlmostPeriodic.totallyBounded_range`, `IsAlmostPeriodic.bddAbove_range_dist`, `IsAlmostPeriodic.toBoundedContinuousFunction`, `IsAlmostPeriodic.comp_add_right`, `IsAlmostPeriodic.of_tendstoUniformly`, `IsAlmostPeriodic.exists_mem_almostPeriods_ge`, `IsAlmostPeriodic.exists_seq_tendsto_atTop`, `IsAlmostPeriodic.exists_seq_tendstoUniformly`, `Function.Periodic.isAlmostPeriodic`.
- **Asymptotically almost periodic functions and periodic extensions**: `IsAsymptoticallyAlmostPeriodic`, `IsAsymptoticallyAlmostPeriodic.uniformContinuous`, `IsAsymptoticallyAlmostPeriodic.bddAbove_range_dist`, `IsAsymptoticallyAlmostPeriodic.toBoundedContinuousFunction`, `IsAlmostPeriodic.restrictNonneg_isAsymptoticallyAlmostPeriodic`, `periodicExtension`, `periodicExtension_periodic`, `periodicExtension_eq_of_le`, `periodicExtension_unique`, `periodicExtension_continuous`, `periodicExtension_isAlmostPeriodic`, `isAsymptoticallyAlmostPeriodic_of_eventually_periodic`.

**Literature-linked results**

- *theorem, close match* — Establishes decay, uniform continuity, and algebraic closure properties for asymptotically almost periodic functions on half-lines. (9 declarations; Ruess & Summers 1988)
- *theorem, close match* — Proves algebraic closure, uniform limits, translation stability, and separation witnesses for relatively dense sets, Bohr almost periodic functions, and periodic extensions. (64 declarations; Haraux 1981)

**Sources**: [Fink 1974](https://doi.org/10.1007/bfb0070324), *Almost Periodic Differential Equations*; [Haraux 1981](https://doi.org/10.1007/bfb0089606), *Nonlinear Evolution Equations — Global Behavior of Solutions*; [Ruess & Summers 1988](https://doi.org/10.1002/mana.19881350102), *Compactness in Spaces of Vector Valued Continuous Functions and Asymptotic Almost Periodicity*


### Bochner, Haraux, and Ruess–Summers Compactness Criteria for Almost Periodic Functions

`PaperLib.Analysis.AlmostPeriodic.BochnerCriterion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/AlmostPeriodic/BochnerCriterion.lean) · 20 public theorems · 0 definitions · 1,465 lines

This module develops the compactness and relative compactness characterizations of Bohr almost periodic functions `ℝ →ᵇ X`, asymptotically almost periodic functions `ℝ≥0 →ᵇ X`, and periodic or eventually periodic functions taking values in a complete metric space `X`.

**Main declarations**

- **Lipschitz comparison compactness**: `isCompact_closure_range_of_dist_le`, `isCompact_range_of_dist_le`, `isCompact_closure_image_of_dist_le`, `isCompact_image_of_dist_le`.
- **Bochner's criterion and metric distance closure**: `bochner_almostPeriodic_iff`, `IsAlmostPeriodic.dist_real`.
- **Haraux's relative-density and periodicity criteria**: `haraux_almostPeriodic_iff`, `haraux_periodic_iff`.
- **Half-line and restriction Bochner criteria**: `bochner_almostPeriodic_tfae`, `bochner_almostPeriodic_iff_nonneg`, `bochner_almostPeriodic_iff_restrictNonneg`.
- **Ruess–Summers' criterion**: `ruessSummers_asymptoticallyAlmostPeriodic_iff`.
- **Relatively dense half-line and restriction criteria**: `haraux_almostPeriodic_tfae`, `haraux_asymptoticallyAlmostPeriodic_iff`.
- **Periodic and eventually periodic orbit compactness**: `bochner_periodic_tfae`, `bochner_eventuallyPeriodic_iff`.
- **Examples**: `isCompact_closure_range_shift_cos`, `isCompact_closure_range_shiftNonneg_cos_add_inv`, `isCompact_range_shift_cos`, `isCompact_range_shiftNonneg_eventuallyPeriodic`.

**Literature-linked results**

- *theorem, close match* — Proves Bochner compactness and Haraux relative-compactness characterizations for Bohr almost periodic and periodic functions. (19 declarations; Haraux 1981)
- *theorem, close match* — Establishes the Ruess-Summers relative-compactness characterization for asymptotically almost periodic functions. (1 declaration; Ruess & Summers 1988)

**Sources**: [Fink 1974](https://doi.org/10.1007/bfb0070324), *Almost Periodic Differential Equations*; [Haraux 1981](https://doi.org/10.1007/bfb0089606), *Nonlinear Evolution Equations — Global Behavior of Solutions*; [Ruess & Summers 1988](https://doi.org/10.1002/mana.19881350102), *Compactness in Spaces of Vector Valued Continuous Functions and Asymptotic Almost Periodicity*


### Bogolyubov's Theorem on `ℤⁿ` and `ℝⁿ`

`PaperLib.Analysis.AlmostPeriodic.Bogolyubov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/AlmostPeriodic/Bogolyubov.lean) · 24 public theorems · 9 definitions · 913 lines

Multi-dimensional relative density and Bohr neighborhoods on `ℤⁿ` (`Fin n → ℤ`) and `ℝⁿ` (`EuclideanSpace ℝ (Fin n)`), together with Bogolyubov's theorem (1939) on Bohr neighborhoods inside `(B - B) + (B - B)` and `(A - A) + (A - A) + B_δ(0)`.

**Main declarations**

- **Relative density**: `IsRelativelyDenseEuclid`, `isRelativelyDenseEuclid_fin_one_iff`, `IsRelativelyDenseInt`.
- **Bohr neighborhoods**: `bohrNeighborhood`, `bohrNeighborhoodModTwoPi`, `bohrNeighborhoodModTwoPi_subset_bohrNeighborhood_of_lt`, `bohrNeighborhoodModTwoPi_subset_bohrNeighborhood`, `bohrNeighborhood_subset_bohrNeighborhoodModTwoPi`, `isRelativelyDenseEuclid_bohrNeighborhood`, `isRelativelyDenseEuclid_bohrNeighborhoodModTwoPi`.
- **Bogolyubov's theorem**: `bogolyubov_int_pi`, `bogolyubov_euclidean`.

**Literature-linked results**

- *theorem, close match* — Proves the multi-dimensional Bogolyubov theorem embedding Bohr neighborhoods into iterated difference sets on Z^n and R^n. (24 declarations; Følner 1954)

**Sources**: [Fink 1974](https://doi.org/10.1007/bfb0070324), *Almost Periodic Differential Equations*; [Følner 1954](https://doi.org/10.7146/math.scand.a-10389), *Generalization of a theorem of Bogolioùboff to topological groups. With an appendix on Banach mean values in nonabelian groups*


### Bohr Almost Periodic Functions, Uniform Families, and Sequences

`PaperLib.Analysis.AlmostPeriodic.Bohr` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/AlmostPeriodic/Bohr.lean) · 54 public theorems · 2 definitions · 959 lines

Supplements for `ODE.IsBohrAlmostPeriodic` (from `PaperLib.Analysis.ODE.HyperbolicLinear`), uniform-in-parameter Bohr almost periodicity `ODE.IsBohrAlmostPeriodicUniformOn`, almost periodic sequences `ODE.IsAlmostPeriodicSeq`, Bochner finite-net common almost-period theorems over `ℝ` and `ℤ`, and concrete positive and negative witnesses.

**Main declarations**

- `ODE.IsBohrAlmostPeriodic`: `ODE.isBohrAlmostPeriodic_iff_lt`, `ODE.IsBohrAlmostPeriodic.uniformContinuous`, `ODE.IsBohrAlmostPeriodic.exists_finset_approx_translate`, algebraic/composition closure (`.neg`, `.add`, `.sub`, `.smul`, `.mul`, `.abs`, `.norm`, `.prod`, `.pi`, `.comp_add_right`, `.comp_mul_left`, `.comp_uniformContinuousOn`, `.comp_continuous_of_isCompact`, `.of_tendstoUniformly`), `ODE.isBohrAlmostPeriodic_of_periodic`, `ODE.IsBohrAlmostPeriodic.restrict_int`.
- `ODE.IsBohrAlmostPeriodicUniformOn` (`_def`, `_iff`, `_iff_lt`, `_const`, `.mono`, `.comp_mul_left`, `ODE.isBohrAlmostPeriodicUniformOn_of_lipschitzOn`, `.uniformContinuousOn`, `.exists_finset_approx_translate`, `.comp_isBohrAlmostPeriodic`).
- `ODE.IsAlmostPeriodicSeq` (`_def`, `_iff`, `_iff_lt`, `_const`, `.isBounded_range`, `.exists_finset_approx_translate`, `.prod`, `.pi`, `.neg`, `.add`, `.sub`, `.smul`, `.mul`, `.norm`, `.abs`, `.of_tendstoUniformly`).
- `ODE.exists_common_almostPeriod_bohr_real`, `ODE.exists_common_almostPeriod_bohr_seq`.
- `ODE.isBohrAlmostPeriodic_sin`, `ODE.isBohrAlmostPeriodic_cos`, `ODE.isBohrAlmostPeriodic_sin_mul`, `ODE.not_isBohrAlmostPeriodic_id`, `ODE.not_isBohrAlmostPeriodic_inv_one_add_sq`, `ODE.isAlmostPeriodicSeq_sin_mul`, `ODE.not_isAlmostPeriodicSeq_id`.

**Literature-linked results**

- *theorem, close match* — Establishes Bochner common almost periods over compact parameter sets and closure laws for uniform almost periodic families and sequences. (54 declarations; Fink 1974)

**Sources**: [Haraux 1981](https://doi.org/10.1007/bfb0089606), *Nonlinear Evolution Equations — Global Behavior of Solutions*; [Fink 1974](https://doi.org/10.1007/bfb0070324), *Almost Periodic Differential Equations*


### Impulsive Cauchy Matrices and Transition Product Estimates

`PaperLib.Analysis.AlmostPeriodic.ImpulsiveCauchy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/AlmostPeriodic/ImpulsiveCauchy.lean) · 59 public theorems · 7 definitions · 1,387 lines

Flags: 4 formalization caveats

This module develops the impulsive transition product `ODE.impulseProd`, its uniform infimum and supremum bounds `ODE.impulseProdInf` and `ODE.impulseProdSup`, the impulsive Cauchy matrix `ODE.impulsiveCauchy`, and the right-limit impulse kernel `ODE.impulsiveCauchyRight` associated with the scalar linear impulsive differential equation `y'(t) = -a(t) y(t)` (`t ≠ t_k`), `Δy(t_k) = γ_k y(t_k⁻)` under standard Lean axioms.

**Main declarations**

- Transition products: `ODE.impulseProd` (`_def`, `impulseProd_self`, `impulseProd_of_lt`, `impulseProd_succ_right`, `impulseProd_succ_left`, `impulseProd_mul_impulseProd`, `impulseProd_pos`, `impulseProd_nonneg`, `impulseProd_shift`), `ODE.impulseProdInf` (`_def`), `ODE.impulseProdSup` (`_def`), `ODE.IsBoundedImpulseProd` (`_def`, `_iff`, `.neg_one_lt_sInf`, `.bddBelow`, `.impulseProdInf_pos`, `.bddAbove_prod`, `.neg_one_lt`, `.sInf_le`, `.one_add_sInf_pos`, `.bddBelow_prod`, `.impulseProdInf_le`, `.le_impulseProdSup`, `.impulseProdSup_pos`, `.min_impulseProdInf_le`, `.le_max_impulseProdSup`), and `ODE.impulseProd_shift_sub_le`.
- Impulsive Cauchy matrix and right-limit kernel: `ODE.impulsiveCauchy` (`_def`, `impulsiveCauchy_nonneg`, `impulsiveCauchy_pos`, `impulsiveCauchy_self`, `impulsiveCauchy_of_lt`, `impulsiveCauchy_of_Ioc`, `impulsiveCauchy_of_crossed`, `impulsiveCauchy_comp`, `impulsiveCauchy_at_impulse_left`, `tendsto_impulsiveCauchy_right`, `tendsto_impulsiveCauchy_at_impulse_right`, `hasDerivAt_impulsiveCauchy`), `ODE.impulsiveCauchyRight` (`_def`, `impulsiveCauchyRight_nonneg`, `impulsiveCauchyRight_pos`, `impulsiveCauchyRight_of_le`, `tendsto_impulsiveCauchyRight_jump`, `tendsto_impulsiveCauchyRight_self`, `hasDerivAt_impulsiveCauchyRight`).
- Exponential sandwich, almost-periodicity shift estimate, and integral comparison: `ODE.impulsiveCauchy_sandwich`, `ODE.impulsiveCauchyRight_sandwich`, `ODE.impulsiveCauchy_shift_sub_le`, `ODE.summable_impulsiveCauchyRight`, `ODE.integrableOn_impulsiveCauchy_Iic`, `ODE.integral_impulsiveCauchy_le_tsum_right`.
- Concrete witness: `ODE.altGammaSeq` (`_def`, `altGammaSeq_two_mul`, `altGammaSeq_two_mul_add_one`), `ODE.isAlmostPeriodicSeq_altGammaSeq`, `ODE.impulseProdInf_altGammaSeq`, `ODE.impulseProdSup_altGammaSeq`, `ODE.isBoundedImpulseProd_altGammaSeq`.

**Literature-linked results**

- *theorem, close match* — Proves multiplicative cocycle identities, exponential decay bounds, and sharp Green/Cauchy estimates for impulsive differential equations. (59 declarations; Samoilenko & Perestyuk 1995)

**Sources**: [Weidmann 1980](https://doi.org/10.1007/978-1-4612-6027-1), *Linear Operators in Hilbert Spaces*; [Samoilenko & Perestyuk 1995](https://doi.org/10.1142/2892), *Impulsive Differential Equations*


### Impulsive Halanay-Type Delay Differential Inequalities

`PaperLib.Analysis.AlmostPeriodic.ImpulsiveHalanay` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/AlmostPeriodic/ImpulsiveHalanay.lean) · 16 public theorems · 3 definitions · 1,452 lines

This module develops piecewise left-continuity on half-lines `[a, ∞)`, existence of a positive exponential decay rate for the impulsive Halanay characteristic inequality, the repaired impulsive Halanay-type delay differential inequality with sharp half-open product index `T₀ ≤ t_k < u` (both in upper-right Dini derivative and classical right-derivative forms), and concrete endpoint counterexamples showing that the classical index `T₀ < t_k ≤ u` fails at both endpoints for left-continuous solutions.

**Main declarations**

- `ODE.IsPiecewiseLeftContOn` (`_def`, `_iff`, `.continuousOn_Ioc_inter_Ici`, `.exists_rightLim`, `.mono`, `.of_isPiecewiseLeftCont`, `ODE.IsPiecewiseLeftCont.isPiecewiseLeftContOn`, `.continuousAt_of_notMem_range`, `.continuousWithinAt_Iic`, `.bddAbove_Icc`, `ODE.bddAbove_Icc_of_isPiecewiseLeftContOn`): piecewise left-continuity on `[a, ∞)` along an impulsive time sequence `t : ℤ → ℝ` and boundedness above on compact subintervals.
- `ODE.exists_impulsive_halanay_rate`: existence of `lam > 0` satisfying `lam ≤ R - S * Mγ * Real.exp (lam * τ)` whenever `0 < S`, `0 ≤ τ`, `0 < Mγ`, and `S * Mγ < R`.
- `ODE.impulsive_halanay`, `ODE.impulsive_halanay_of_hasDerivWithinAt`: exponential decay bound with sharp product over `{k | T₀ ≤ t k ∧ t k < u}` for nonnegative piecewise left-continuous functions on `[T₀ - τ, ∞)` satisfying jump conditions `y(t_k⁺) - y(t_k) ≤ γ_k y(t_k)`, separation `τ ≤ t_k - t_{k-1}`, and the Halanay upper-right Dini inequality off `{t_k}`.
- `ODE.not_impulsive_halanay_strict_lower`, `ODE.not_impulsive_halanay_le_upper`: explicit counterexamples demonstrating failure of the classical product index `T₀ < t_k ≤ u` at `u > t_0` with `T₀ = t_0`, `γ_0 > 0` and at `u = t_1 > T₀` with `γ_1 < 0`.

**Literature-linked results**

- *theorem, close match* — Proves exponential decay rate existence and impulsive Halanay-type delay differential inequalities. (16 declarations; Samoilenko & Perestyuk 1995)

**Sources**: [Fink 1974](https://doi.org/10.1007/bfb0070324), *Almost Periodic Differential Equations*; [Samoilenko & Perestyuk 1995](https://doi.org/10.1142/2892), *Impulsive Differential Equations*


### Impulsive Time Sequences and Uniformly Almost Periodic Difference Families

`PaperLib.Analysis.AlmostPeriodic.ImpulsiveSequence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/AlmostPeriodic/ImpulsiveSequence.lean) · 47 public theorems · 7 definitions · 1,191 lines

Flags: 3 formalization caveats

This module develops the theory of bi-infinite impulsive time sequences `t : ℤ → ℝ` with positive infimum gap, their associated interval-index map, uniformly almost periodic difference families, the Samoilenko–Perestyuk linear drift characterization, the repaired interval-shift lemma (with a counterexample showing that a single-gap bound is insufficient), exponential impulse-kernel sum bounds, and concrete positive and negative witnesses.

**Main declarations**

- `ODE.IsImpulsiveTimeSeq` (`_def`, `_iff`, `.strictMono`, `.tendsto_atTop`, `.tendsto_atBot`), `ODE.isImpulsiveTimeSeq_of_gap_lower_bound`: bi-infinite strictly increasing sequences diverging at `±∞` with positive infimum step.
- `ODE.impulseGapInf` (`_def`, `impulseGapInf_pos`, `impulseGapInf_le`, `mul_impulseGapInf_le_sub`) and `ODE.impulseGapSup` (`_def`, `le_impulseGapSup`, `sub_le_mul_impulseGapSup`): lower and upper step bounds and telescoping estimates.
- `ODE.existsUnique_impulseIndex`, `ODE.impulseIndex` (`_spec`, `t_impulseIndex_lt`, `le_t_impulseIndex_succ`, `impulseIndex_eq_iff`, `impulseIndex_t_eq`, `impulseIndex_mono`, `impulseIndex_of_Ioc`): the unique index `n : ℤ` with `t n < u ≤ t (n + 1)`.
- `ODE.IsUniformlyAlmostPeriodicDiffs` (`_def`, `_iff`, `isUniformlyAlmostPeriodicDiffs_iff_lt`), `ODE.IsImpulsiveTimeSeq.bddAbove_gap_of_isUniformlyAlmostPeriodicDiffs`: uniformly almost periodic difference families and upper boundedness of consecutive gaps.
- `ODE.IsImpulsiveTimeSeq.exists_drift_sub_linear_of_isUniformlyAlmostPeriodicDiffs`, `ODE.isUniformlyAlmostPeriodicDiffs_of_drift_sub_linear`: the Samoilenko–Perestyuk equivalence between uniformly almost periodic differences and linear drift plus almost periodic remainder.
- `ODE.shift_mem_Ioo_impulse`, `ODE.not_shift_mem_Ioo_impulse_single_gap`: repaired two-endpoint interval-shift lemma and explicit counterexample showing that controlling only one endpoint gap fails even for periodic-difference impulsive sequences.
- `ODE.summable_exp_neg_impulse`, `ODE.tsum_exp_neg_impulse_le`, `ODE.summable_integral_exp_neg_impulse`, `ODE.tsum_integral_exp_neg_impulse_le`: exponential decay series bounds over past impulse times and their symmetric `ε`-neighborhoods.
- Concrete witnesses: `ODE.isImpulsiveTimeSeq_intCast`, `ODE.isUniformlyAlmostPeriodicDiffs_intCast`, `ODE.altImpulseSeq`, `ODE.isImpulsiveTimeSeq_altImpulseSeq`, `ODE.isUniformlyAlmostPeriodicDiffs_altImpulseSeq`, `ODE.quasiperiodicImpulseSeq`, `ODE.isImpulsiveTimeSeq_quasiperiodicImpulseSeq`, `ODE.isUniformlyAlmostPeriodicDiffs_quasiperiodicImpulseSeq`, `ODE.isImpulsiveTimeSeq_add_arctan`, `ODE.not_isUniformlyAlmostPeriodicDiffs_add_arctan`.

**Literature-linked results**

- *theorem, close match* — Proves Samoilenko-Perestyuk linear drift asymptotics, uniform gap bounds, and difference-family invariance for impulsive time sequences. (47 declarations; Samoilenko & Perestyuk 1995)

**Sources**: [Fink 1974](https://doi.org/10.1007/bfb0070324), *Almost Periodic Differential Equations*; [Samoilenko & Perestyuk 1995](https://doi.org/10.1142/2892), *Impulsive Differential Equations*


### Bohr Almost Periodic Functions on Normed Additive Groups

`PaperLib.Analysis.AlmostPeriodic.NormedGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/AlmostPeriodic/NormedGroup.lean) · 39 public theorems · 5 definitions · 699 lines

Foundational theory of relatively dense subsets, Bohr almost periodic functions `G → X` on a normed additive commutative group `G` taking values in a metric space `X`, Bochner's precompactness criterion on proper normed additive groups (such as Euclidean spaces `ℝ^d`), common almost periods of finite families, algebraic closure properties, and almost periodicity of absolutely convergent trigonometric series on real inner product spaces.

**Main declarations**

- **Relative density and almost periods**: `AlmostPeriodic.IsRelativelyDense`, `AlmostPeriodic.almostPeriods`, `AlmostPeriodic.IsAlmostPeriodic`.
- **Shift operator**: `AlmostPeriodic.shift`, `AlmostPeriodic.shift_apply`, `AlmostPeriodic.dist_shift`, `AlmostPeriodic.continuous_shift_of_uniformContinuous`.
- **Basic properties on proper groups**: `AlmostPeriodic.IsAlmostPeriodic.uniformContinuous`, `AlmostPeriodic.IsAlmostPeriodic.totallyBounded_range`, `AlmostPeriodic.IsAlmostPeriodic.toBoundedContinuousFunction`, `AlmostPeriodic.IsAlmostPeriodic.of_tendstoUniformly`.
- **Bochner's criterion and finite families**: `AlmostPeriodic.bochner_almostPeriodic_iff_totallyBounded`, `AlmostPeriodic.bochner_almostPeriodic_iff`, `AlmostPeriodic.IsAlmostPeriodic.pi`, `AlmostPeriodic.IsAlmostPeriodic.isRelativelyDense_iInter_almostPeriods`, `AlmostPeriodic.IsAlmostPeriodic.add`, `AlmostPeriodic.IsAlmostPeriodic.sub`, `AlmostPeriodic.IsAlmostPeriodic.smul`.
- **Trigonometric series on inner product spaces**: `AlmostPeriodic.isAlmostPeriodic_exp_two_pi_I_inner`, `AlmostPeriodic.isAlmostPeriodic_tsum_exp_inner`.

**Literature-linked results**

- *theorem, close match* — Proves Bochner precompactness, common almost periods, and algebraic closure for Bohr almost periodic maps on normed groups. (39 declarations; Fink 1974)

**Sources**: [Haraux 1981](https://doi.org/10.1007/bfb0089606), *Nonlinear Evolution Equations — Global Behavior of Solutions*; [Fink 1974](https://doi.org/10.1007/bfb0070324), *Almost Periodic Differential Equations*


### Piecewise Left-Continuous Almost-Periodic Functions and Sawtooth Lifting

`PaperLib.Analysis.AlmostPeriodic.PiecewiseLeftCont` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/AlmostPeriodic/PiecewiseLeftCont.lean) · 47 public theorems · 5 definitions · 1,345 lines

Flags: 2 formalization caveats

This module develops the space `PLC(ℝ, ℝ)` of piecewise left-continuous functions with jumps along an impulsive time sequence `t : ℤ → ℝ`, almost-periodic `PLC` functions, completeness under uniform convergence and Banach fixed-point existence on closed bounded `PLC` subsets, the continuous Bohr almost-periodic sawtooth lift, the Samoilenko–Perestyuk common almost-period theorems coupling `PLC` functions, uniform-in-`x` Bohr families, Bohr functions, and almost-periodic sequences, and concrete positive and negative witnesses.

**Main declarations**

- Piecewise left-continuous functions: `ODE.IsPiecewiseLeftCont` (`_def`, `_iff`, `.continuousOn_Ioc`, `.exists_rightLim`, `.continuousAt_of_notMem_range`, `.continuousWithinAt_Iic`, `.measurable`, `.of_continuous`, `_const`, `.add`, `.sub`, `.neg`, `.smul`, `.mul`, `.abs`), `ODE.rightLimAt` (`_def`, `ODE.tendsto_rightLimAt`, `ODE.rightLimAt_eq_of_tendsto`, `ODE.rightLimAt_const`, `ODE.rightLimAt_add`, `ODE.rightLimAt_sub`, `ODE.rightLimAt_smul`).
- Almost-periodic `PLC` functions: `ODE.IsAlmostPeriodicPLC` (`_def`, `_iff`, `_const`, `ODE.IsBohrAlmostPeriodic.isAlmostPeriodicPLC`, `.isBounded_range`, `.bddAbove_range`, `.bddBelow_range`, `.jump_bdd`).
- Completeness and fixed point: `ODE.isPiecewiseLeftCont_of_tendstoUniformly`, `ODE.tendsto_rightLimAt_of_tendstoUniformly`, `ODE.isAlmostPeriodicPLC_of_tendstoUniformly`, `ODE.existsUnique_fixedPoint_of_contracting_isAlmostPeriodicPLC`.
- Sawtooth lifting and common almost periods: `ODE.sawtoothLift` (`_def`, `ODE.sawtoothLift_eq_of_Ioc`, `ODE.sawtoothLift_eq_self_of_not_in_ramp`, `ODE.sawtoothLift_t_eq`), `ODE.continuous_sawtoothLift`, `ODE.isBohrAlmostPeriodic_sawtoothLift`, `ODE.exists_common_almostPeriod_plc_uniform_seq`, `ODE.exists_common_almostPeriod_plc_bohr_seq`.
- Concrete witnesses: `ODE.evenOddStep` (`_def`), `ODE.isAlmostPeriodicPLC_evenOddStep`, `ODE.not_continuous_evenOddStep`, `ODE.isPiecewiseLeftCont_indicator_Ioi`, `ODE.not_isAlmostPeriodicPLC_indicator_Ioi`.

**Literature-linked results**

- *theorem, close match* — Establishes completeness of the uniform PLC metric space, Banach fixed-point theorems, and sawtooth lifting characterizations of PLC almost periodicity. (47 declarations; Samoilenko & Perestyuk 1995)

**Sources**: [Fink 1974](https://doi.org/10.1007/bfb0070324), *Almost Periodic Differential Equations*; [Samoilenko & Perestyuk 1995](https://doi.org/10.1142/2892), *Impulsive Differential Equations*


