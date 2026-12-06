# Lecture Ergodic Transformations

Area `PaperLib.Analysis.LectureErgodicTransformations` of DeepMind's PaperLib: 5 modules, 151 public theorems, 12 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `FirstReturn` | 49 | First Return Time, Kac's Lemma, and Kakutani's Induced Transformation |
| `MeanDecorrelation` | 25 | Mean Ergodic Convergence, Cesàro Decorrelation, and Singularity of Ergodic Measures |
| `Mixing` | 28 | Strong and Weak Mixing of Measure-Preserving Transformations |
| `PointwiseErgodic` | 37 | Hopf's Maximal Ergodic Theorem and Birkhoff's Pointwise Ergodic Theorem |
| `ProductMixing` | 12 | Product Mixing Systems, Diagonal Square Characterization, and Bernoulli Shifts |

### First Return Time, Kac's Lemma, and Kakutani's Induced Transformation

`PaperLib.Analysis.LectureErgodicTransformations.FirstReturn` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LectureErgodicTransformations/FirstReturn.lean) · 49 public theorems · 4 definitions · 944 lines

Flags: 1 formalization caveat

Given a self-map `T : X → X` and a subset `A ⊆ X`, every point `x : X` possesses an extended-natural first return time `MeasureTheory.firstReturnTime T A x : ℕ∞`, defined as the infimum in `ℕ∞` of all strictly positive times `n ≥ 1` at which the forward orbit `T^[n] x` enters `A` (equal to `⊤` when no strictly positive iterate enters `A`). Stratifying the space by the orbit sweep-out set `MeasureTheory.orbitSweep T A = ⋃ k : ℕ, T^[k] ⁻¹' A` and the finite-horizon survival sets `MeasureTheory.avoidingUpTo T A n = {x | ∀ k < n, T^[k] x ∉ A}` yields a purely measure-preserving, non-invertible proof of Kac's formula on any finite measure space: `∫⁻ x in A, (firstReturnTime T A x : ℝ≥0∞) ∂μ = μ (orbitSweep T A)`.

**Main declarations**

- `MeasureTheory.orbitSweep`: the forward-preimage sweep-out set `⋃ k : ℕ, T^[k] ⁻¹' A`.
- `MeasureTheory.avoidingUpTo`: the `n`-step survival set `{x : X | ∀ k < n, T^[k] x ∉ A}`.
- `MeasureTheory.firstReturnTime`: the first return time `sInf ((Nat.cast : ℕ → ℕ∞) '' {n : ℕ | 1 ≤ n ∧ T^[n] x ∈ A})` valued in `ℕ∞`.
- `MeasureTheory.Conservative.ae_firstReturnTime_ne_top`, `MeasureTheory.MeasurePreserving.ae_firstReturnTime_ne_top`: almost-everywhere finiteness of the first return time on `A` for conservative and finite-measure-preserving maps.
- `MeasureTheory.MeasurePreserving.preimage_orbitSweep_ae_eq`, `MeasureTheory.MeasurePreserving.measure_iUnion_succ_preimage_eq_orbitSweep`, `Ergodic.measure_orbitSweep_eq_univ`: essential invariance and ergodic sweep-out exhaustion of `orbitSweep T A`.
- `MeasureTheory.MeasurePreserving.setLIntegral_firstReturnTime_eq_measure_orbitSweep`, `MeasureTheory.MeasurePreserving.setLIntegral_firstReturnTime_eq_measure_iUnion_succ`: general non-invertible Kac formula on finite measure spaces.
- `Ergodic.setLIntegral_firstReturnTime_eq_measure_univ`, `Ergodic.setLIntegral_firstReturnTime_eq_one`, `MeasureTheory.MeasurePreserving.ergodic_iff_setLIntegral_firstReturnTime_eq_measure_univ`: ergodic Kac's lemma and its converse `iff` characterization of ergodicity.
- `MeasureTheory.inducedMap`: Kakutani's induced transformation on `X`, sending `x` to `T^[n] x` when `firstReturnTime T A x = n` and fixing `x` when `firstReturnTime T A x = ⊤`.
- `MeasureTheory.MeasurePreserving.inducedMap_restrict`, `Ergodic.inducedMap_restrict`: measure preservation and ergodicity of Kakutani's induced transformation on `μ.restrict A` for a measurable equivalence preserving a finite measure.
- `MeasureTheory.firstReturnTime_int_add_one_zero_two_zero`, `MeasureTheory.inducedMap_int_add_one_zero_two_zero`, `MeasureTheory.firstReturnTime_int_add_one_zero_two_one`, `MeasureTheory.inducedMap_int_add_one_zero_two_one`, `MeasureTheory.firstReturnTime_int_add_one_zero_two_two`, `MeasureTheory.inducedMap_int_add_one_zero_two_two`, `MeasureTheory.exists_nontrivial_firstReturnTime_eq_nat`, `MeasureTheory.exists_nontrivial_firstReturnTime_eq_top`: concrete `ℤ`-shift evaluations on `{0, 2}` and existential non-vacuity witnesses for finite and infinite first return times.

**Sources**: [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Furstenberg 1981](https://doi.org/10.1515/9781400855162), *Recurrence in Ergodic Theory and Combinatorial Number Theory*; [Krengel 1985](https://doi.org/10.1515/9783110844641), *Ergodic Theorems*; [Kac 1947](https://doi.org/10.1090/s0002-9904-1947-08927-8), *On the notion of recurrence in discrete stochastic processes*; [Kakutani 1943](https://doi.org/10.3792/pia/1195573248), *Induced measure preserving transformations*


### Mean Ergodic Convergence, Cesàro Decorrelation, and Singularity of Ergodic Measures

`PaperLib.Analysis.LectureErgodicTransformations.MeanDecorrelation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LectureErgodicTransformations/MeanDecorrelation.lean) · 25 public theorems · 1 definitions · 903 lines

This module develops $L^1$ mean ergodic convergence on finite measure spaces, space-average formulas for conditional expectation and Birkhoff time averages under ergodicity, the six-way equivalence of spectral, $L^2$/$L^1$ mean-ergodic, Cesàro set-decorrelation, and positive-measure orbit-intersection characterizations of ergodicity, mutual singularity of distinct ergodic probability measures, and concrete separation witnesses on the two-point probability space `Bool`:

- $L^1$ mean ergodic theorem (`MeasureTheory.tendsto_eLpNorm_one_birkhoffAverage_sub_condExp`, `MeasureTheory.tendsto_integral_abs_birkhoffAverage_sub_condExp_of_integrable`) for arbitrary integrable observables $f \in L^1(\mu)$ on a finite measure space, extending the $L^2$ theorem via dense simple-function approximation in $L^1(\mu)$.
- Ergodic collapse of conditional expectation given `MeasurableSpace.invariants T` to the space average `⨍ x, f x ∂μ` (`Ergodic.condExp_invariants_ae_eq_average`, `Ergodic.condExp_invariants_ae_eq_integral`) together with $L^2$ and $L^1$ convergence of Birkhoff averages to `⨍ x, f x ∂μ` (`Ergodic.tendsto_eLpNorm_two_birkhoffAverage_sub_average`, `Ergodic.tendsto_integral_abs_birkhoffAverage_sub_average`).
- Six-way equivalence (`MeasureTheory.MeasurePreserving.ergodic_tfae`) and individual characterizations of ergodicity via $L^2$ Koopman fixed points (`MeasureTheory.MeasurePreserving.ergodic_iff_fixedSpace_ae_eq_const`), $L^2$ and $L^1$ mean ergodic convergence (`MeasureTheory.MeasurePreserving.ergodic_iff_tendsto_eLpNorm_two_birkhoffAverage_sub_average`, `MeasureTheory.MeasurePreserving.ergodic_iff_tendsto_integral_abs_birkhoffAverage_sub_average`), Cesàro set decorrelation (`MeasureTheory.MeasurePreserving.ergodic_iff_tendsto_cesaro_measureReal_inter`, `MeasureTheory.MeasurePreserving.ergodic_prob_iff_tendsto_cesaro_measureReal_inter`), and positive-measure orbit intersection (`MeasureTheory.MeasurePreserving.ergodic_iff_exists_measure_inter_ne_zero`, `MeasureTheory.MeasurePreserving.ergodic_iff_exists_pos_measure_inter_ne_zero`).
- Dichotomy $\mu = \nu$ or $\mu \perp \nu$ for ergodic probability measures of the same transformation (`Ergodic.eq_or_mutuallySingular`, `Ergodic.mutuallySingular_of_ne`).
- Two-point uniform probability measure (`MeasureTheory.uniformBoolMeasure`) and separation witnesses (`MeasureTheory.ergodic_not_uniformBoolMeasure`, `MeasureTheory.not_ergodic_id_uniformBoolMeasure`, `MeasureTheory.ergodic_id_dirac_bool`, `MeasureTheory.mutuallySingular_dirac_bool`, `MeasureTheory.exists_nontrivial_ergodic_and_not_ergodic`).

**Main declarations**

- `MeasureTheory.tendsto_eLpNorm_one_birkhoffAverage_sub_condExp`, `MeasureTheory.tendsto_integral_abs_birkhoffAverage_sub_condExp_of_integrable`: $L^1$ mean ergodic theorem on finite measure spaces.
- `Ergodic.condExp_invariants_ae_eq_average`, `Ergodic.condExp_invariants_ae_eq_integral`, `Ergodic.tendsto_eLpNorm_two_birkhoffAverage_sub_average`, `Ergodic.tendsto_integral_abs_birkhoffAverage_sub_average`: conditional expectation and mean ergodic convergence to space averages under ergodicity.
- `MeasureTheory.MeasurePreserving.ergodic_iff_fixedSpace_ae_eq_const`, `MeasureTheory.MeasurePreserving.ergodic_iff_tendsto_cesaro_measureReal_inter`, `MeasureTheory.MeasurePreserving.ergodic_prob_iff_tendsto_cesaro_measureReal_inter`, `MeasureTheory.MeasurePreserving.ergodic_iff_exists_measure_inter_ne_zero`, `MeasureTheory.MeasurePreserving.ergodic_iff_exists_pos_measure_inter_ne_zero`, `MeasureTheory.MeasurePreserving.ergodic_tfae`: equivalent characterizations of ergodicity.
- `Ergodic.eq_or_mutuallySingular`, `Ergodic.mutuallySingular_of_ne`: mutual singularity of distinct ergodic probability measures.
- `MeasureTheory.uniformBoolMeasure`, `MeasureTheory.ergodic_not_uniformBoolMeasure`, `MeasureTheory.not_ergodic_id_uniformBoolMeasure`, `MeasureTheory.mutuallySingular_dirac_bool`, `MeasureTheory.exists_nontrivial_ergodic_and_not_ergodic`: nontrivial separation witnesses on `Bool`.

**Sources**: [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Krengel 1985](https://doi.org/10.1515/9783110844641), *Ergodic Theorems*; [Birkhoff 1931](https://doi.org/10.1073/pnas.17.2.656), *Proof of the Ergodic Theorem*; [Yosida & Kakutani 1939](https://doi.org/10.3792/pia/1195579375), *Birkhoff's ergodic theorem and the maximal ergodic theorem*


### Strong and Weak Mixing of Measure-Preserving Transformations

`PaperLib.Analysis.LectureErgodicTransformations.Mixing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LectureErgodicTransformations/Mixing.lean) · 28 public theorems · 3 definitions · 939 lines

This module develops strong mixing and weak mixing for measure-preserving transformations of finite measure spaces:

1. **Definitions, finiteness guards, and probability specializations**: `MeasureTheory.IsStronglyMixing` and `MeasureTheory.IsWeaklyMixing` include `IsFiniteMeasure μ` (guarding against `Measure.real ⊤ = 0` on infinite measures) and are formulated symmetrically via `Measure.real` (`μ.real`) without division by `μ.real Set.univ`, together with `[IsFiniteMeasure μ]` and `[IsProbabilityMeasure μ]` characterizations.
2. **Implication hierarchy and factor invariance**: `IsStronglyMixing → IsWeaklyMixing → Ergodic`, descent along measure-preserving semiconjugacies, and invariance under measurable conjugacy.
3. **Generating set-semiring criteria and Koopman $L^2$ characterization**: strong and weak mixing from a generating `IsSetSemiring` covering `(X, μ)` modulo null sets, and equivalence of strong mixing with asymptotic decorrelation on $L^2(\mu)$ and `Lp ℝ 2 μ`.

**Main declarations**

- `MeasureTheory.IsStronglyMixing`, `MeasureTheory.isStronglyMixing_def`, `MeasureTheory.isStronglyMixing_iff`, `MeasureTheory.IsStronglyMixing.isFiniteMeasure`, `MeasureTheory.IsStronglyMixing.measurePreserving`, `MeasureTheory.IsStronglyMixing.tendsto_measureReal_inter`, `MeasureTheory.isStronglyMixing_iff_of_isFiniteMeasure`, `MeasureTheory.isStronglyMixing_prob_iff`.
- `MeasureTheory.IsWeaklyMixing`, `MeasureTheory.isWeaklyMixing_def`, `MeasureTheory.isWeaklyMixing_iff`, `MeasureTheory.IsWeaklyMixing.isFiniteMeasure`, `MeasureTheory.IsWeaklyMixing.measurePreserving`, `MeasureTheory.IsWeaklyMixing.tendsto_cesaro_abs_sub`, `MeasureTheory.isWeaklyMixing_iff_of_isFiniteMeasure`, `MeasureTheory.isWeaklyMixing_prob_iff`.
- `MeasureTheory.IsStronglyMixing.isWeaklyMixing`, `MeasureTheory.IsWeaklyMixing.ergodic`, `MeasureTheory.IsStronglyMixing.ergodic`, `MeasureTheory.MeasurePreserving.isStronglyMixing_of_semiconj`, `MeasureTheory.MeasurePreserving.isWeaklyMixing_of_semiconj`, `MeasureTheory.MeasurePreserving.isStronglyMixing_conjugate_iff`, `MeasureTheory.MeasurePreserving.isWeaklyMixing_conjugate_iff`.
- `MeasureTheory.IsStronglyMixing.of_generateFrom_isSetSemiring`, `MeasureTheory.isStronglyMixing_iff_of_generateFrom_isSetSemiring`, `MeasureTheory.IsWeaklyMixing.of_generateFrom_isSetSemiring`, `MeasureTheory.isWeaklyMixing_iff_of_generateFrom_isSetSemiring`, `MeasureTheory.MeasurePreserving.isStronglyMixing_iff_tendsto_inner_compMeasurePreserving`, `MeasureTheory.MeasurePreserving.isStronglyMixing_prob_iff_tendsto_inner_compMeasurePreserving`, `MeasureTheory.MeasurePreserving.isStronglyMixing_iff_tendsto_integral_mul_comp_iterate`.

**Sources**: [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Furstenberg 1981](https://doi.org/10.1515/9781400855162), *Recurrence in Ergodic Theory and Combinatorial Number Theory*; [Krengel 1985](https://doi.org/10.1515/9783110844641), *Ergodic Theorems*; [Birkhoff 1931](https://doi.org/10.1073/pnas.17.2.656), *Proof of the Ergodic Theorem*; [Yosida & Kakutani 1939](https://doi.org/10.3792/pia/1195579375), *Birkhoff's ergodic theorem and the maximal ergodic theorem*


### Hopf's Maximal Ergodic Theorem and Birkhoff's Pointwise Ergodic Theorem

`PaperLib.Analysis.LectureErgodicTransformations.PointwiseErgodic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LectureErgodicTransformations/PointwiseErgodic.lean) · 37 public theorems · 4 definitions · 943 lines

This module develops running nonnegative maximal Birkhoff sums, maximal exceedance sets, Garsia's pointwise telescoping inequality, Hopf's maximal ergodic theorem, weak-type $(1, 1)$ maximal inequalities for Birkhoff time averages, and Birkhoff's pointwise ergodic theorem:

- Nonnegative running maximal Birkhoff sums (`MeasureTheory.maximalBirkhoffSumPos`) and the strict positivity exceedance set (`MeasureTheory.maximalExceedanceSet`), together with monotonicity, positivity characterizations, measurability, and $L^1$ integrability under measure-preserving dynamics.
- Garsia's pointwise telescoping inequality (`MeasureTheory.birkhoffSum_le_add_maximalBirkhoffSumPos_comp`, `MeasureTheory.maximalBirkhoffSumPos_sub_comp_le_of_pos`).
- Hopf's maximal ergodic theorem on arbitrary measure spaces (`MeasureTheory.MeasurePreserving.setIntegral_maximalBirkhoffSumPos_pos_nonneg`, `MeasureTheory.MeasurePreserving.setIntegral_maximalExceedanceSet_nonneg`) and weak-type $(1, 1)$ level-set bounds on finite measure spaces (`MeasureTheory.MeasurePreserving.mul_measureReal_birkhoffAverage_gt_le_setIntegral`, `MeasureTheory.MeasurePreserving.mul_measureReal_abs_birkhoffAverage_gt_le_integral_abs`).
- Birkhoff's pointwise ergodic theorem on finite measure spaces (`MeasureTheory.MeasurePreserving.ae_tendsto_birkhoffAverage_condExp`), together with ergodic specializations to the space average (`Ergodic.ae_tendsto_birkhoffAverage_average`), the integral on a probability space (`Ergodic.ae_tendsto_birkhoffAverage_integral`), and asymptotic occupation frequencies (`Ergodic.ae_tendsto_birkhoffAverage_indicator_prob`).
- Swap-orbit, constant-observable, and $\mathbb{Z}$-shift separation witnesses for `MeasureTheory.maximalExceedanceSet`.

**Main declarations**

- `MeasureTheory.maximalBirkhoffSumPos`: nonnegative running maximal Birkhoff sum $\max_{0 \le k \le N} S_k f(x)$.
- `MeasureTheory.maximalExceedanceSet`: strict positivity exceedance set $\{x \mid \exists n \ge 1,\, S_n f(x) > 0\}$.
- `MeasureTheory.birkhoffSum_le_add_maximalBirkhoffSumPos_comp`, `MeasureTheory.maximalBirkhoffSumPos_sub_comp_le_of_pos`: Garsia's pointwise telescoping bounds.
- `MeasureTheory.MeasurePreserving.setIntegral_maximalExceedanceSet_nonneg`: Hopf's maximal ergodic theorem on an arbitrary measure space.
- `MeasureTheory.MeasurePreserving.mul_measureReal_abs_birkhoffAverage_gt_le_integral_abs`: weak-type $(1, 1)$ maximal inequality for Birkhoff averages on a finite measure space.
- `MeasureTheory.MeasurePreserving.ae_tendsto_birkhoffAverage_condExp`: Birkhoff's pointwise ergodic theorem identifying the almost-everywhere limit with conditional expectation given `MeasurableSpace.invariants T`.
- `Ergodic.ae_tendsto_birkhoffAverage_average`, `Ergodic.ae_tendsto_birkhoffAverage_integral`, `Ergodic.ae_tendsto_birkhoffAverage_indicator_prob`: ergodic specializations.
- `MeasureTheory.swapExceedanceMap`, `MeasureTheory.swapExceedanceObs`, `MeasureTheory.mem_maximalExceedanceSet_swapExceedance`, `MeasureTheory.notMem_maximalExceedanceSet_swapExceedance`, `MeasureTheory.maximalExceedanceSet_const_one`, `MeasureTheory.maximalExceedanceSet_const_neg_one`, `MeasureTheory.exists_nontrivial_mem_maximalExceedanceSet`, `MeasureTheory.exists_nontrivial_notMem_maximalExceedanceSet`: nontrivial separation witnesses.

**Sources**: [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Krengel 1985](https://doi.org/10.1515/9783110844641), *Ergodic Theorems*; [Birkhoff 1931](https://doi.org/10.1073/pnas.17.2.656), *Proof of the Ergodic Theorem*; [Stein 1961](https://doi.org/10.1073/pnas.47.12.1894), *On the maximal ergodic theorem*; [Yosida & Kakutani 1939](https://doi.org/10.3792/pia/1195579375), *Birkhoff's ergodic theorem and the maximal ergodic theorem*


### Product Mixing Systems, Diagonal Square Characterization, and Bernoulli Shifts

`PaperLib.Analysis.LectureErgodicTransformations.ProductMixing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LectureErgodicTransformations/ProductMixing.lean) · 12 public theorems · 0 definitions · 517 lines

This module develops Cartesian products of mixing transformations, the diagonal square characterization of weak mixing, and strong mixing of one-sided Bernoulli shifts:

1. **Cartesian products of mixing systems**: `MeasureTheory.IsStronglyMixing.prod` and `MeasureTheory.IsWeaklyMixing.prod` show that `Prod.map T S` preserves strong and weak mixing on `μ.prod ν`.
2. **Cartesian-square characterization of weak mixing**: `MeasureTheory.MeasurePreserving.isWeaklyMixing_iff_ergodic_prod_self`, `MeasureTheory.MeasurePreserving.isWeaklyMixing_iff_isWeaklyMixing_prod_self`, and `MeasureTheory.MeasurePreserving.isWeaklyMixing_prod_self_tfae` establish the three-way equivalence between weak mixing of `T` on `(X, μ)`, weak mixing of `Prod.map T T` on `(X × X, μ.prod μ)`, and ergodicity of `Prod.map T T` on `(X × X, μ.prod μ)`.
3. **One-sided Bernoulli shifts and separation witnesses**: `MeasureTheory.Measure.isStronglyMixing_shift_of_iIndepFun` and `MeasureTheory.Measure.isStronglyMixing_shift_infinitePi_const` establish strong mixing of one-sided shifts over independent coordinates, while concrete theorems on `Bool.not` with `MeasureTheory.uniformBoolMeasure` and existential witnesses on `ℕ → Bool` and `Bool` exhibit both genuine strong mixing and an ergodic transformation that fails weak and strong mixing.

**Main declarations**

- `MeasureTheory.IsStronglyMixing.prod`, `MeasureTheory.IsWeaklyMixing.prod`, `MeasureTheory.MeasurePreserving.isWeaklyMixing_iff_ergodic_prod_self`, `MeasureTheory.MeasurePreserving.isWeaklyMixing_iff_isWeaklyMixing_prod_self`, `MeasureTheory.MeasurePreserving.isWeaklyMixing_prod_self_tfae`.
- `MeasureTheory.Measure.isStronglyMixing_shift_of_iIndepFun`, `MeasureTheory.Measure.isStronglyMixing_shift_infinitePi_const`, `MeasureTheory.Measure.isWeaklyMixing_shift_infinitePi_const`.
- `MeasureTheory.not_isWeaklyMixing_not_uniformBoolMeasure`, `MeasureTheory.not_isStronglyMixing_not_uniformBoolMeasure`, `MeasureTheory.exists_nontrivial_isStronglyMixing`, `MeasureTheory.exists_nontrivial_ergodic_and_not_isWeaklyMixing`.

**Sources**: [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Furstenberg 1981](https://doi.org/10.1515/9781400855162), *Recurrence in Ergodic Theory and Combinatorial Number Theory*; [Krengel 1985](https://doi.org/10.1515/9783110844641), *Ergodic Theorems*; [Birkhoff 1931](https://doi.org/10.1073/pnas.17.2.656), *Proof of the Ergodic Theorem*; [Kac 1947](https://doi.org/10.1090/s0002-9904-1947-08927-8), *On the notion of recurrence in discrete stochastic processes*


