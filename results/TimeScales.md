# Time Scales

Area `PaperLib.Analysis.TimeScales` of DeepMind's PaperLib: 14 modules, 769 public theorems, 81 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 174 | Time Scales, Jump Operators, Graininess, and Dynamic Derivatives |
| `ComplexExponential` | 34 | Complex Hilger Exponential, Vector Dynamic Derivatives, and Periodicity on Time Scales |
| `DynamicCalculus` | 32 | Signed Delta Integrals and Fundamental Theorems of Dynamic Calculus |
| `Exponential` | 73 | Regressive Functions and Generalized Exponential on Time Scales |
| `FloquetStability` | 16 | Floquet Periodicity and Stability Trichotomy on Time Scales |
| `Gronwall` | 6 | Time-Scale Gronwall Inequalities |
| `GuseinovMeasure` | 50 | Guseinov Pushforward Representation and Subtype Delta Measure on Time Scales |
| `Integral` | 42 | Dynamic Delta, Nabla, and Diamond-Alpha Integrals on Time Scales |
| `IteratedIntegral` | 43 | Vector Mean Value Inequality, Oriented Δ-Integration, and Iterated Time-Scale Integrals |
| `LinearSystem` | 17 | Regressive Linear Systems, Variation of Parameters, and Liouville's Formula on Time Scales |
| `Periodic` | 63 | Discreteness, Continuity, Time-Scale Induction, and Periodic Time Scales |
| `RdContinuous` | 63 | Right-Dense Continuous Functions and Bochner Integrability on Time Scales |
| `Trigonometric` | 48 | Hilger Time-Scale Trigonometric Functions |
| `VectorCalculus` | 108 | Regulated Functions, Subset rd-Continuity, and Vector-Valued Hilger Δ-Calculus |

### Time Scales, Jump Operators, Graininess, and Dynamic Derivatives

`PaperLib.Analysis.TimeScales.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TimeScales/Basic.lean) · 174 public theorems · 26 definitions · 1,345 lines

Flags: 5 formalization caveats

Foundational development of time-scale calculus (`TimeScale`):

1. **Carrier & intervals**: `TimeScale` (`SetLike TimeScale ℝ`, nonempty closed subsets of `ℝ`), measurability, and interval restrictions `Icc`, `Ico`, `Ioc`, `Ioo`.
2. **Jump operators & graininess**: `sigma`, `rho`, `mu`, `nu`, carrier preservation, order bounds, jump-gap disjointness, and monotonicity.
3. **Classification & partitions**: `IsRightScattered`, `IsLeftScattered`, `IsRightDense`, `IsLeftDense`, countable scattered sets, jump-gap partitions `Ico_diff_carrier_eq_biUnion` and `Ioc_diff_carrier_eq_biUnion`, and `eq_of_b_lt_sigma` / `eq_of_rho_lt_a`.
4. **Hilger caps & dynamic derivatives**: `kappaTop`, `kappaBot`, `HasDeltaDerivAt`, `deltaDeriv`, `HasNablaDerivAt`, `nablaDeriv`, `HasDiamondAlphaDerivAt`, `diamondAlphaDeriv`, uniqueness, scattered evaluation, dense `HasDerivWithinAt` equivalence, and `diamondAlphaDeriv_eq_add`.
5. **Canonical time scales & witnesses**: `TimeScale.real`, `TimeScale.int`, `TimeScale.quantum`, and delta/nabla separation witnesses.

**Main declarations**

- `TimeScale`, `TimeScale.Icc`, `TimeScale.Ico`, `TimeScale.Ioc`, `TimeScale.Ioo`, `TimeScale.sigma`, `TimeScale.rho`, `TimeScale.mu`, `TimeScale.nu`, `TimeScale.IsRightScattered`, `TimeScale.IsLeftScattered`, `TimeScale.IsRightDense`, `TimeScale.IsLeftDense`, `TimeScale.rightScatteredSet`, `TimeScale.leftScatteredSet`, `TimeScale.countable_rightScatteredSet`, `TimeScale.countable_leftScatteredSet`, `TimeScale.Ico_diff_carrier_eq_biUnion`, `TimeScale.Ioc_diff_carrier_eq_biUnion`, `TimeScale.eq_of_b_lt_sigma`, `TimeScale.eq_of_rho_lt_a`, `TimeScale.kappaTop`, `TimeScale.kappaBot`, `TimeScale.HasDeltaDerivAt`, `TimeScale.deltaDeriv`, `TimeScale.HasNablaDerivAt`, `TimeScale.nablaDeriv`, `TimeScale.HasDiamondAlphaDerivAt`, `TimeScale.diamondAlphaDeriv`, `TimeScale.diamondAlphaDeriv_eq_add`, `TimeScale.real`, `TimeScale.int`, `TimeScale.quantum`, `TimeScale.quantum_two_witness`, `TimeScale.exists_deltaDeriv_ne_nablaDeriv_int`.

**Literature-linked results**

- *theorem, exact match* — Time-scale carrier intervals, forward and backward jump and graininess operators, countable scattered-point gap partitions of real intervals, and Hilger derived caps. (145 declarations; Hilger 1990; Guseinov 2003)
- *theorem, exact match* — Delta, nabla, and combined diamond-alpha dynamic derivatives, convex-combination decomposition, and canonical real, integer, and quantum time-scale realizations. (32 declarations; Hilger 1990; Sheng, Fadag, Henderson & Davis 2006; Guseinov & Kaymakçalan 2002)

**Sources**: [Bohner & Peterson 2001](https://doi.org/10.1007/978-1-4612-0201-1), *Dynamic Equations on Time Scales*; [Bohner & Peterson 2003](https://doi.org/10.1007/978-0-8176-8230-9), *Advances in Dynamic Equations on Time Scales*; [Hilger 1990](https://doi.org/10.1007/bf03323153), *Analysis on Measure Chains - A Unified Approach to Continuous and Discrete Calculus*; [Guseinov 2003](https://doi.org/10.1016/s0022-247x(03)00361-5), *Integration on time scales*; [Sheng, Fadag, Henderson & Davis 2006](https://doi.org/10.1016/j.nonrwa.2005.03.008), *An exploration of combined dynamic derivatives on time scales and their applications*; [Guseinov & Kaymakçalan 2002](https://doi.org/10.1080/10236190290015272), *Basics of Riemann Delta and Nabla Integration on Time Scales*


### Complex Hilger Exponential, Vector Dynamic Derivatives, and Periodicity on Time Scales

`PaperLib.Analysis.TimeScales.ComplexExponential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TimeScales/ComplexExponential.lean) · 34 public theorems · 3 definitions · 694 lines

This module extends `PaperLib.Analysis.TimeScales.Exponential` and `PaperLib.Analysis.TimeScales.IteratedIntegral` with the complex Hilger exponential function `TimeScale.hilgerExp`, complex regressivity, cylinder continuity for complex-valued functions, vector $\Delta$-derivatives and jump/continuity APIs for both `hilgerExp` and `timeScaleExp`, the positive-real-part circle-plus product formula, periodicity shift and monodromy invariance, and scaled-integer specializations under standard Lean axioms:

1. **Complex regressivity & cylinder transformation**: `TimeScale.IsComplexRegressive`, `TimeScale.IsRegressive.toComplex`, `TimeScale.exp_mu_mul_cylinderTransformC_of_ne_zero`, `TimeScale.exp_mu_mul_cylinderTransformC`, and `TimeScale.IsRdContinuous.cylinderTransformC_complex`.
2. **Complex Hilger exponential `hilgerExp`**: `TimeScale.hilgerExp`, cocycle, inversion, forward jump, continuity, $\mathrm{rd}$-continuity, vector $\Delta$-derivative `TimeScale.hasVecDeltaDerivAt_hilgerExp`, compatibility with `timeScaleExpC` and `timeScaleExp`, and the circle-plus product identities `TimeScale.hilgerExp_mul_of_re_pos` and `TimeScale.hilgerExp_I_mul_hilgerExp_neg_I`.
3. **Real `timeScaleExp` extensions & periodicity**: `TimeScale.timeScaleExp_sigma`, `TimeScale.continuousOn_timeScaleExp_left`, `TimeScale.isRdContinuous_timeScaleExp_left`, `TimeScale.hasVecDeltaDerivAt_timeScaleExp`, `TimeScale.hasDeltaDerivAt_timeScaleExp_kappaTop`, `TimeScale.signedDeltaIntegral_add_period_of_periodic`, `TimeScale.IsPeriodic.hilgerExp_add_period`, `TimeScale.IsPeriodic.timeScaleExp_add_period`, `TimeScale.IsPeriodic.timeScaleExp_period_eq`, and `TimeScale.timeScaleExp_scaledInt_eq`.

**Public declarations** (extracted from source; the module docstring lists none)

`IsComplexRegressive`, `isComplexRegressive_def`, `isComplexRegressive_iff`, `IsRegressive.toComplex`, `IsComplexRegressive.one_add_mu_mul_ne_zero`, `exp_mu_mul_cylinderTransformC_of_ne_zero`, `exp_mu_mul_cylinderTransformC`, `IsRdContinuous.cylinderTransformC_complex`, `hilgerExp`, `hilgerExp_def`, `hilgerExp_self`, `hilgerExp_ne_zero`, `hilgerExp_mul_hilgerExp`, `hilgerExp_inv`, `hilgerExp_sigma`, `continuousOn_hilgerExp_left`, `isRdContinuous_hilgerExp_left`, `hasVecDeltaDerivAt_hilgerExp_of_continuousWithinAt`, `hasVecDeltaDerivAt_hilgerExp`, `hasVecDeltaDerivAt_hilgerExp_kappaTop`, `hilgerExp_ofReal_eq_timeScaleExpC`, `ofReal_timeScaleExp_eq_hilgerExp`, `hilgerExp_mul_of_re_pos`, `hilgerExp_I_mul_hilgerExp_neg_I`, `timeScaleExp_sigma`, `continuousOn_timeScaleExp_left`, `isRdContinuous_timeScaleExp_left`, `hasVecDeltaDerivAt_timeScaleExp`, `hasDeltaDerivAt_timeScaleExp_kappaTop`, `signedDeltaIntegral_add_period_of_periodic`, `IsPeriodic.hilgerExp_add_period`, `IsPeriodic.hilgerExp_period_eq`, `IsPeriodic.timeScaleExp_add_period`, `IsPeriodic.timeScaleExp_period_eq`, `hilgerExp_scaledInt_eq`, `timeScaleExp_scaledInt_eq`

**Literature-linked results**

- *theorem, close match* — Complex regressivity, principal-branch Hilger cylinder transformation, complex Hilger exponential cocycle and vector delta-derivative laws, and positive-real-part circle-plus product identity. (25 declarations; Hilger 1990; Hilger 1997; Pötzsche, Siegmund & Wirth 2003)
- *theorem, close match* — Real time-scale exponential regularity and periodic shift and monodromy invariance for dynamic integrals and exponentials on periodic time scales. (9 declarations; Kaufmann & Raffoul 2006; DaCunha & Davis 2011)

**Sources**: [Bohner & Peterson 2001](https://doi.org/10.1007/978-1-4612-0201-1), *Dynamic Equations on Time Scales*; [Bohner & Peterson 2003](https://doi.org/10.1007/978-0-8176-8230-9), *Advances in Dynamic Equations on Time Scales*; [Hilger 1990](https://doi.org/10.1007/bf03323153), *Analysis on Measure Chains - A Unified Approach to Continuous and Discrete Calculus*; [Hilger 1997](https://doi.org/10.1016/s0362-546x(96)00204-0), *Differential and difference calculus - Unified!*; [Pötzsche, Siegmund & Wirth 2003](https://doi.org/10.3934/dcds.2003.9.1223), *A spectral characterization of exponential stability for linear time-invariant systems on time scales*; [Kaufmann & Raffoul 2006](https://doi.org/10.1016/j.jmaa.2006.01.063), *Periodic solutions for a neutral nonlinear dynamical equation on a time scale*; [DaCunha & Davis 2011](https://doi.org/10.1016/j.jde.2011.07.023), *A unified Floquet theory for discrete, continuous, and hybrid periodic linear systems*


### Signed Delta Integrals and Fundamental Theorems of Dynamic Calculus

`PaperLib.Analysis.TimeScales.DynamicCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TimeScales/DynamicCalculus.lean) · 32 public theorems · 1 definitions · 629 lines

Foundational development of oriented $\Delta$-integrals and dynamic $\Delta$-calculus on an arbitrary time scale `𝕋 : TimeScale`:

1. **Signed $\Delta$-integral & continuity**: `TimeScale.signedDeltaIntegral`, interval additivity `signedDeltaIntegral_add` / `IsRdContinuous.signedDeltaIntegral_add`, linearity, norm bounds, and continuity within `𝕋` (`IsRdContinuous.continuousWithinAt_signedDeltaIntegral`).
2. **Order & product rules**: `TimeScale.deltaIntegral_nonneg`, `TimeScale.deltaIntegral_mono`, `TimeScale.deltaMeasure_singleton_of_isRightScattered`, `TimeScale.hasDeltaDerivAt_mul`, linearity rules, and `HasDeltaDerivAt.sigma_eq_add_mu_mul`.
3. **Time-scale monotonicity & Fundamental Theorems**: `TimeScale.HasDeltaDerivAt.nonneg_of_Ico`, `TimeScale.HasDeltaDerivAt.eq_const_of_Ico`, first fundamental theorems `TimeScale.hasDerivWithinAt_signedDeltaIntegral_of_continuousWithinAt` and `TimeScale.hasDeltaDerivAt_signedDeltaIntegral_of_exists_gt`, and the second fundamental theorem `TimeScale.deltaIntegral_eq_sub_of_hasDeltaDerivAt`.

**Public declarations** (extracted from source; the module docstring lists none)

`signedDeltaIntegral`, `signedDeltaIntegral_def`, `signedDeltaIntegral_of_le`, `signedDeltaIntegral_of_lt`, `signedDeltaIntegral_self`, `signedDeltaIntegral_swap`, `signedDeltaIntegral_add`, `IsRdContinuous.signedDeltaIntegral_add`, `signedDeltaIntegral_neg`, `signedDeltaIntegral_sub`, `signedDeltaIntegral_const`, `signedDeltaIntegral_const_smul`, `norm_signedDeltaIntegral_le`, `IsRdContinuous.continuousWithinAt_signedDeltaIntegral`, `IsRdContinuous.congr_carrier`, `deltaMeasure_singleton_of_isRightScattered`, `deltaIntegral_nonneg`, `deltaIntegral_mono`, `hasDeltaDerivAt_mul`, `hasDeltaDerivAt_const`, `hasDeltaDerivAt_id`, `hasDeltaDerivAt_add`, `hasDeltaDerivAt_neg`, `hasDeltaDerivAt_sub`, `hasDeltaDerivAt_const_mul`, `HasDeltaDerivAt.sigma_eq_add_mu_mul`, `HasDeltaDerivAt.nonneg_of_Ico`, `HasDeltaDerivAt.eq_const_of_Ico`, `hasDerivWithinAt_signedDeltaIntegral_of_continuousWithinAt`, `hasDerivWithinAt_signedDeltaIntegral_of_isRightDense`, `hasDeltaDerivAt_signedDeltaIntegral_of_exists_gt`, `hasDeltaDerivAt_signedDeltaIntegral_of_continuousWithinAt`, `deltaIntegral_eq_sub_of_hasDeltaDerivAt`

**Literature-linked results**

- *theorem, exact match* — Signed oriented Lebesgue delta integrals, Chasles additivity, delta product rule, monotonicity criteria, and first and second fundamental theorems of dynamic delta calculus. (32 declarations; Guseinov 2003; Cabada & Vivero 2006; Hilger 1990)

**Sources**: [Bohner & Peterson 2001](https://doi.org/10.1007/978-1-4612-0201-1), *Dynamic Equations on Time Scales*; [Bohner & Peterson 2003](https://doi.org/10.1007/978-0-8176-8230-9), *Advances in Dynamic Equations on Time Scales*; [Guseinov 2003](https://doi.org/10.1016/s0022-247x(03)00361-5), *Integration on time scales*; [Cabada & Vivero 2006](https://doi.org/10.1016/j.mcm.2005.09.028), *Expression of the Lebesgue Δ-integral on time scales as a usual Lebesgue integral; application to the calculus of Δ-antiderivatives*; [Hilger 1990](https://doi.org/10.1007/bf03323153), *Analysis on Measure Chains - A Unified Approach to Continuous and Discrete Calculus*


### Regressive Functions and Generalized Exponential on Time Scales

`PaperLib.Analysis.TimeScales.Exponential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TimeScales/Exponential.lean) · 73 public theorems · 9 definitions · 1,282 lines

Flags: 2 formalization caveats

Foundational development of regressive calculus, the Hilger circle group, the cylinder transformation, the generalized exponential function $e_p(t, s)$, exponential decay bounds, and canonical specializations on `TimeScale.real` and `TimeScale.int`:

1. **Regressive & positively regressive functions**: `TimeScale.IsRegressive`, `TimeScale.IsPosRegressive`, Hilger circle operations `circlePlus`, `circleNeg`, `circleMinus`, and group/closure properties on `IsRegressive` and `IsPosRegressive`.
2. **Cylinder transformation & generalized exponential**: `TimeScale.cylinderTransform`, `TimeScale.cylinderTransformC`, `TimeScale.timeScaleExp`, `TimeScale.timeScaleExpC`, IVP characterization `hasDeltaDerivAt_timeScaleExp`, uniqueness, semigroup law, `circleNeg` inversion, decay bounds for `α > 0`, and $\Delta$-integral evaluation of $e_{\ominus\alpha}$.
3. **Canonical specializations**: explicit reductions to `Real.exp` on `TimeScale.real` (`TimeScale.timeScaleExp_real_eq`, `TimeScale.timeScaleExp_real_const`) and discrete products / powers on `TimeScale.int` (`TimeScale.timeScaleExp_int_eq`, `TimeScale.timeScaleExp_int_const`).

**Public declarations** (extracted from source; the module docstring lists none)

`IsRegressive`, `IsPosRegressive`, `isRegressive_def`, `isPosRegressive_def`, `isRegressive_iff`, `isPosRegressive_iff`, `IsPosRegressive.isRegressive`, `IsPosRegressive.isRdContinuous`, `IsRegressive.isRdContinuous`, `IsRegressive.one_add_mu_mul_ne_zero`, `IsPosRegressive.one_add_mu_mul_pos`, `isPosRegressive_of_nonneg`, `isPosRegressive_const_nonneg`, `circlePlus`, `circleNeg`, `circleMinus`, `circlePlus_def`, `circleNeg_def`, `circleMinus_def`, `circlePlus_comm`, `circlePlus_zero`, `zero_circlePlus`, `circlePlus_assoc`, `one_add_mu_mul_circlePlus`, `one_add_mu_mul_circleNeg`, `circlePlus_circleNeg`, `circleNeg_circleNeg`, `circleMinus_eq_circlePlus_circleNeg`, `IsRegressive.circlePlus`, `IsPosRegressive.circlePlus`, `IsRegressive.circleNeg`, `IsPosRegressive.circleNeg`, `IsRegressive.circleMinus`, `IsPosRegressive.circleMinus`, `cylinderTransform`, `cylinderTransformC`, `cylinderTransform_def`, `cylinderTransformC_def`, `cylinderTransform_zero`, `cylinderTransform_of_ne_zero` …

**Literature-linked results**

- *theorem, exact match* — Regressive and positively regressive predicates, abelian Hilger circle-plus and circle-minus operations, and real and complex Hilger cylinder transformations. (52 declarations; Hilger 1990; Hilger 1997)
- *theorem, exact match* — Generalized time-scale exponential function, initial-value uniqueness, semigroup and circle-negation inversion laws, decay bounds, and real and integer specializations. (21 declarations; Hilger 1990; Agarwal, Bohner, O'Regan & Peterson 2002)

**Sources**: [Bohner & Peterson 2001](https://doi.org/10.1007/978-1-4612-0201-1), *Dynamic Equations on Time Scales*; [Lakshmikantham, Sivasundaram & Kaymakçalan 1996](https://doi.org/10.1007/978-1-4757-2449-3), *Dynamic Systems on Measure Chains*; [Hilger 1990](https://doi.org/10.1007/bf03323153), *Analysis on Measure Chains - A Unified Approach to Continuous and Discrete Calculus*; [Hilger 1997](https://doi.org/10.1016/s0362-546x(96)00204-0), *Differential and difference calculus - Unified!*; [Agarwal, Bohner, O'Regan & Peterson 2002](https://doi.org/10.1016/s0377-0427(01)00432-0), *Dynamic equations on time scales: a survey*


### Floquet Periodicity and Stability Trichotomy on Time Scales

`PaperLib.Analysis.TimeScales.FloquetStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TimeScales/FloquetStability.lean) · 16 public theorems · 3 definitions · 528 lines

This module develops Floquet theory for $P$-periodic regressive linear dynamic systems $x^\Delta(t) = A(t)\,x(t)$ on an arbitrary $P$-periodic time scale `𝕋` under standard Lean axioms:

1. **Stability predicates**: `TimeScale.IsStableFrom`, `TimeScale.IsExpStableFrom`, `TimeScale.IsUnstableFrom`, their `_def`/`_iff` characterizations, and `TimeScale.IsExpStableFrom.isStableFrom`.
2. **Floquet period shift identities**: `TimeScale.IsFundMatrixFrom.add_period` and `TimeScale.IsFundMatrixFrom.add_nsmul_period` relating a normalized fundamental matrix `Φ` at shifted times `t + k • P` to powers of the monodromy matrix `Φ (t₀ + P)`.
3. **Floquet stability and instability trichotomy**: `TimeScale.IsFundMatrixFrom.isExpStableFrom_of_multiplier_norm_lt_one`, `TimeScale.IsFundMatrixFrom.isStableFrom_of_multiplier_norm_lt_one`, `TimeScale.IsFundMatrixFrom.isStableFrom_of_semisimple_unit`, `TimeScale.IsFundMatrixFrom.exists_linear_growth_of_defective_unit`, `TimeScale.IsFundMatrixFrom.isUnstableFrom_of_defective_unit`, `TimeScale.IsFundMatrixFrom.isUnstableFrom_of_one_lt_norm_multiplier`, and `TimeScale.IsFundMatrixFrom.floquet_stability_trichotomy`.

**Public declarations** (extracted from source; the module docstring lists none)

`IsStableFrom`, `isStableFrom_def`, `isStableFrom_iff`, `IsExpStableFrom`, `isExpStableFrom_def`, `isExpStableFrom_iff`, `IsUnstableFrom`, `isUnstableFrom_def`, `isUnstableFrom_iff`, `IsExpStableFrom.isStableFrom`, `IsFundMatrixFrom.add_period`, `IsFundMatrixFrom.add_nsmul_period`, `IsFundMatrixFrom.isExpStableFrom_of_multiplier_norm_lt_one`, `IsFundMatrixFrom.isStableFrom_of_multiplier_norm_lt_one`, `IsFundMatrixFrom.isStableFrom_of_semisimple_unit`, `IsFundMatrixFrom.exists_linear_growth_of_defective_unit`, `IsFundMatrixFrom.isUnstableFrom_of_defective_unit`, `IsFundMatrixFrom.isUnstableFrom_of_one_lt_norm_multiplier`, `IsFundMatrixFrom.floquet_stability_trichotomy`

**Literature-linked results**

- *theorem, exact match* — Lyapunov and exponential stability predicates, Floquet monodromy matrix period-shift power identities, and spectral Floquet stability-instability trichotomy on periodic time scales. (16 declarations; DaCunha & Davis 2011; DaCunha 2005; Pötzsche, Siegmund & Wirth 2003)

**Sources**: [Bohner & Peterson 2001](https://doi.org/10.1007/978-1-4612-0201-1), *Dynamic Equations on Time Scales*; [Bohner & Peterson 2003](https://doi.org/10.1007/978-0-8176-8230-9), *Advances in Dynamic Equations on Time Scales*; [DaCunha & Davis 2011](https://doi.org/10.1016/j.jde.2011.07.023), *A unified Floquet theory for discrete, continuous, and hybrid periodic linear systems*; [DaCunha 2005](https://doi.org/10.1016/j.cam.2004.07.026), *Stability for time varying linear dynamic systems on time scales*; [Pötzsche, Siegmund & Wirth 2003](https://doi.org/10.3934/dcds.2003.9.1223), *A spectral characterization of exponential stability for linear time-invariant systems on time scales*


### Time-Scale Gronwall Inequalities

`PaperLib.Analysis.TimeScales.Gronwall` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TimeScales/Gronwall.lean) · 6 public theorems · 0 definitions · 649 lines

Foundational development of the Wong–Yeh–Hong linear and iterated integral–sum Gronwall–Bellman inequalities on an arbitrary time scale `𝕋 : TimeScale`:

1. **Iterated Gronwall inequality (`gronwall_timeScale` & `gronwall_timeScale_exp`)**: the two-part Wong–Yeh–Hong inequality for `rd`-continuous nonnegative `y`, nonnegative nondecreasing `f` on `𝕋.Icc a s`, and `rd`-continuous nonnegative `g, h` on `𝕋.Ico a s` satisfying `y t ≤ f t + 𝕋.deltaIntegral a t (fun u ↦ h u * (y u + 𝕋.deltaIntegral a u (fun τ ↦ ...)))`, establishing both the sharper integral-exponential bound and the closed-form `timeScaleExp (h + g)` bound, together with the zero-forcing (`gronwall_timeScale_eq_zero`) and linear Bellman–Gronwall (`gronwall_timeScale_linear`) corollaries.
2. **Sharpness & necessity witnesses**: `TimeScale.exists_gronwall_strict_improvement_real` showing that the iterated bound in `gronwall_timeScale` strictly improves on `gronwall_timeScale_exp` on `TimeScale.real`, and `TimeScale.exists_gronwall_counterexample_neg_weight_int` showing on `TimeScale.int` that positive regressivity alone cannot replace nonnegativity `h ≥ 0`.

**Public declarations** (extracted from source; the module docstring lists none)

`gronwall_timeScale`, `gronwall_timeScale_exp`, `gronwall_timeScale_eq_zero`, `gronwall_timeScale_linear`, `exists_gronwall_strict_improvement_real`, `exists_gronwall_counterexample_neg_weight_int`

**Literature-linked results**

- *theorem, exact match* — Wong-Yeh-Hong iterated and linear Gronwall-Bellman inequalities on arbitrary time scales together with continuous strict-improvement and discrete negative-weight sharpness witnesses. (6 declarations; Wong, Yeh & Hong 2006; Agarwal, Bohner & Peterson 2001)

**Sources**: [Agarwal, O'Regan & Saker 2014](https://doi.org/10.1007/978-3-319-11002-8), *Dynamic Inequalities On Time Scales*; [Bohner & Peterson 2001](https://doi.org/10.1007/978-1-4612-0201-1), *Dynamic Equations on Time Scales*; [Wong, Yeh & Hong 2006](https://doi.org/10.7153/mia-09-08), *Gronwall inequalities on time scales*; [Agarwal, Bohner & Peterson 2001](https://doi.org/10.7153/mia-04-48), *Inequalities on Time Scales: A Survey*


### Guseinov Pushforward Representation and Subtype Delta Measure on Time Scales

`PaperLib.Analysis.TimeScales.GuseinovMeasure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TimeScales/GuseinovMeasure.lean) · 50 public theorems · 1 definitions · 765 lines

Foundational measure-theoretic extension of `TimeScale.deltaMeasure` for bounded and general time scales `𝕋 : TimeScale`:

1. **Bounded-interval jump operators & preimages**: carrier invariance `rho_mem_Icc`, `sigma_mem_Icc`, measurability `measurable_rho`, `measurable_sigma`, and exact preimage identities `inter_preimage_rho_Iic` and `inter_preimage_rho_Icc`.
2. **Exact singleton & interval delta-measures**: `deltaMeasure_singleton_eq`, `deltaMeasure_Icc_eq`, `deltaMeasure_Iic_eq_of_mem`, `deltaMeasure_compl_Icc_eq_zero`, `isFiniteMeasure_deltaMeasure_of_subset_Icc`, and `isProbabilityMeasure_deltaMeasure_unit`.
3. **Guseinov pushforward & integral alignment**: `map_rho_volume_restrict_Icc`, `volume_leftScatteredSet_eq_zero`, `integral_deltaMeasure_eq_integral_rho`, and `deltaIntegral_eq_integral_rho`.
4. **Subtype measure & scattered bijection**: `TimeScale.deltaSubMeasure`, `map_coe_deltaSubMeasure`, `isProbabilityMeasure_deltaSubMeasure`, `deltaSubMeasure_singleton`, `deltaSubMeasure_Ico_eq`, `integral_deltaSubMeasure`, `bijOn_rho_leftScatteredSet`, and `tsum_rightScatteredSet_eq_deltaMeasure`.
5. **Concrete witnesses**: verification on `[0, 1]` and the two-point scale `{0, 1}`.

**Main declarations**

- `TimeScale.rho_mem_Icc`, `TimeScale.sigma_mem_Icc`, `TimeScale.measurable_rho`, `TimeScale.measurable_sigma`, `TimeScale.inter_preimage_rho_Iic`, `TimeScale.inter_preimage_rho_Icc`, `TimeScale.deltaMeasure_singleton_eq`, `TimeScale.deltaMeasure_Icc_eq`, `TimeScale.deltaMeasure_Iic_eq_of_mem`, `TimeScale.deltaMeasure_compl_Icc_eq_zero`, `TimeScale.map_rho_volume_restrict_Icc`, `TimeScale.rho_eq_self_of_not_isLeftScattered`, `TimeScale.volume_leftScatteredSet_eq_zero`, `TimeScale.integral_deltaMeasure_eq_integral_rho`, `TimeScale.deltaIntegral_eq_integral_rho`, `TimeScale.isProbabilityMeasure_deltaMeasure_unit`, `TimeScale.deltaSubMeasure`, `TimeScale.map_coe_deltaSubMeasure`, `TimeScale.isProbabilityMeasure_deltaSubMeasure`, `TimeScale.deltaSubMeasure_singleton`, `TimeScale.deltaSubMeasure_Ico_eq`, `TimeScale.integral_deltaSubMeasure`, `TimeScale.bijOn_rho_leftScatteredSet`, `TimeScale.tsum_rightScatteredSet_eq_deltaMeasure`, `TimeScale.deltaMeasure_eq_volume_restrict_Icc`.

**Literature-linked results**

- *theorem, close match* — Measurability and interval preimages of jump operators, singleton and interval Lebesgue delta-measure formulas, backward-jump Lebesgue pushforward representation, and subtype delta measures. (50 declarations; Guseinov 2003; Cabada & Vivero 2006)

**Sources**: [Bohner & Peterson 2003](https://doi.org/10.1007/978-0-8176-8230-9), *Advances in Dynamic Equations on Time Scales*; [Bohner & Peterson 2001](https://doi.org/10.1007/978-1-4612-0201-1), *Dynamic Equations on Time Scales*; [Guseinov 2003](https://doi.org/10.1016/s0022-247x(03)00361-5), *Integration on time scales*; [Cabada & Vivero 2006](https://doi.org/10.1016/j.mcm.2005.09.028), *Expression of the Lebesgue Δ-integral on time scales as a usual Lebesgue integral; application to the calculus of Δ-antiderivatives*


### Dynamic Delta, Nabla, and Diamond-Alpha Integrals on Time Scales

`PaperLib.Analysis.TimeScales.Integral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TimeScales/Integral.lean) · 42 public theorems · 8 definitions · 723 lines

Foundational development of Lebesgue $\Delta$-, $\nabla$-, and $\diamond_\alpha$-integration on an arbitrary time scale `𝕋 : TimeScale`:

1. **Measures & integrals**: `TimeScale.deltaMeasure`, `TimeScale.nablaMeasure`, `TimeScale.DeltaIntegrableOn`, `TimeScale.NablaIntegrableOn`, `TimeScale.DiamondAlphaIntegrableOn`, `TimeScale.deltaIntegral`, `TimeScale.nablaIntegral`, and `TimeScale.diamondAlphaIntegral`.
2. **Interval measures & finite-measure structure**: exact identities `𝕋.deltaMeasure (𝕋.Ico a b) = ENNReal.ofReal (b - a)` and `𝕋.nablaMeasure (𝕋.Ioc a b) = ENNReal.ofReal (b - a)` for `a, b ∈ 𝕋`, yielding `IsFiniteMeasure` on bounded time-scale intervals and integrability of continuous functions.
3. **Linearity, monotonicity & constant evaluation**: additive, scalar, congruence, nonnegativity, monotonicity, and constant-function integration properties for `α ∈ Set.Icc 0 1`.
4. **Canonical time-scale specializations**: explicit reductions to Lebesgue interval integrals on `TimeScale.real`, finite forward/backward sums on `TimeScale.int`, and Jackson $q$-integrals on `TimeScale.quantum q hq`.

**Main declarations**

- `TimeScale.deltaMeasure`, `TimeScale.nablaMeasure`, `TimeScale.DeltaIntegrableOn`, `TimeScale.NablaIntegrableOn`, `TimeScale.DiamondAlphaIntegrableOn`, `TimeScale.deltaIntegral`, `TimeScale.nablaIntegral`, `TimeScale.diamondAlphaIntegral`, `TimeScale.deltaMeasure_Ico_eq`, `TimeScale.nablaMeasure_Ioc_eq`, `TimeScale.diamondAlphaIntegral_const`, `TimeScale.continuousOn_diamondAlphaIntegrableOn`, `TimeScale.diamondAlphaIntegral_add`, `TimeScale.diamondAlphaIntegral_sub`, `TimeScale.diamondAlphaIntegral_const_mul`, `TimeScale.diamondAlphaIntegral_nonneg`, `TimeScale.diamondAlphaIntegral_mono`, `TimeScale.diamondAlphaIntegral_real_eq`, `TimeScale.diamondAlphaIntegral_int_eq`, `TimeScale.diamondAlphaIntegral_quantum_eq`.

**Literature-linked results**

- *theorem, exact match* — Lebesgue delta and nabla measures on time scales, exact half-open interval measure lengths, finite-measure integrability of continuous functions, and order properties. (16 declarations; Guseinov 2003; Guseinov & Kaymakçalan 2002)
- *theorem, close match* — Combined diamond-alpha integrability and integrals, linearity and monotonicity, and explicit reductions to Lebesgue integrals, discrete sums, and Jackson q-integrals. (26 declarations; Sheng, Fadag, Henderson & Davis 2006; Guseinov 2003)

**Sources**: [Bohner & Peterson 2003](https://doi.org/10.1007/978-0-8176-8230-9), *Advances in Dynamic Equations on Time Scales*; [Bohner & Peterson 2001](https://doi.org/10.1007/978-1-4612-0201-1), *Dynamic Equations on Time Scales*; [Guseinov 2003](https://doi.org/10.1016/s0022-247x(03)00361-5), *Integration on time scales*; [Guseinov & Kaymakçalan 2002](https://doi.org/10.1080/10236190290015272), *Basics of Riemann Delta and Nabla Integration on Time Scales*; [Sheng, Fadag, Henderson & Davis 2006](https://doi.org/10.1016/j.nonrwa.2005.03.008), *An exploration of combined dynamic derivatives on time scales and their applications*


### Vector Mean Value Inequality, Oriented Δ-Integration, and Iterated Time-Scale Integrals

`PaperLib.Analysis.TimeScales.IteratedIntegral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TimeScales/IteratedIntegral.lean) · 43 public theorems · 2 definitions · 1,174 lines

This module extends vector-valued Hilger $\Delta$-calculus and oriented Lebesgue–Bochner $\Delta$-integration (`TimeScale.signedDeltaIntegral`) on an arbitrary time scale `𝕋` under standard Lean axioms:

1. **Scaled-integer vector $\Delta$-derivative and mean value inequality**: `TimeScale.hasVecDeltaDerivAt_scaledInt`, `TimeScale.vecDeltaDeriv_scaledInt`, `TimeScale.norm_sub_le_of_norm_vecDeltaDeriv_le`, `TimeScale.norm_sub_le_of_norm_vecDeltaDeriv_le_const`, `TimeScale.eq_of_hasVecDeltaDerivAt_zero_on_Icc`, and `TimeScale.eq_of_hasVecDeltaDerivAt_zero`.
2. **Bochner integrability, linearity, concrete reductions, and Fundamental Theorem of $\Delta$-Calculus**: `TimeScale.IsRdContinuousOn.integrableOn_deltaMeasure_Ico`, `TimeScale.signedDeltaIntegral_of_le_eq_deltaIntegral`, congruence/linearity/order lemmas, `TimeScale.signedDeltaIntegral_sigma`, `TimeScale.signedDeltaIntegral_real_eq`, `TimeScale.signedDeltaIntegral_scaledInt_eq`, `TimeScale.signedDeltaIntegral_int_eq`, `TimeScale.signedDeltaIntegral_eq_sum_of_Icc_finset`, `TimeScale.IsDiscrete.signedDeltaIntegral_eq_sum`, continuity and vector FTC Part I & II (`TimeScale.hasVecDeltaDerivAt_signedDeltaIntegral`, `TimeScale.signedDeltaIntegral_vecDeltaDeriv_eq_sub`), and uniform-limit exchange (`TimeScale.tendsto_signedDeltaIntegral_of_tendstoUniformlyOn`).
3. **Monotone/antitone comparison, iterated $\Delta$-integrals, and time-scale monomials**: `TimeScale.signedDeltaIntegral_le_intervalIntegral_of_monotoneOn`, `TimeScale.intervalIntegral_le_signedDeltaIntegral_of_antitoneOn`, `TimeScale.iterDeltaIntegral`, `TimeScale.monomial`, `TimeScale.norm_iterDeltaIntegral_le`, `TimeScale.monomial_nonneg`, `TimeScale.monomial_le`, and `TimeScale.iterDeltaIntegral_eq_zero_of_ncard_lt`.

**Public declarations** (extracted from source; the module docstring lists none)

`hasVecDeltaDerivAt_scaledInt`, `vecDeltaDeriv_scaledInt`, `norm_sub_le_of_norm_vecDeltaDeriv_le`, `norm_sub_le_of_norm_vecDeltaDeriv_le_const`, `eq_of_hasVecDeltaDerivAt_zero_on_Icc`, `eq_of_hasVecDeltaDerivAt_zero`, `IsRdContinuousOn.integrableOn_deltaMeasure_Ico`, `signedDeltaIntegral_of_le_eq_deltaIntegral`, `signedDeltaIntegral_congr_Ico`, `signedDeltaIntegral_add_of_le`, `signedDeltaIntegral_sub_of_le`, `signedDeltaIntegral_smul`, `signedDeltaIntegral_const_mul`, `signedDeltaIntegral_nonneg`, `signedDeltaIntegral_le_of_le`, `norm_signedDeltaIntegral_le_of_le`, `signedDeltaIntegral_sigma`, `signedDeltaIntegral_real_eq`, `signedDeltaIntegral_eq_sum_of_Icc_finset`, `IsDiscrete.signedDeltaIntegral_eq_sum`, `signedDeltaIntegral_scaledInt_eq`, `signedDeltaIntegral_int_eq`, `IsRdContinuousOn.continuousOn_signedDeltaIntegral_Icc`, `IsRdContinuousOn.isRdContinuousOn_signedDeltaIntegral_Icc`, `continuousOn_signedDeltaIntegral`, `hasVecDeltaDerivAt_signedDeltaIntegral`, `hasVecDeltaDerivAt_signedDeltaIntegral_of_isRightDense`, `signedDeltaIntegral_vecDeltaDeriv_eq_sub`, `tendsto_signedDeltaIntegral_of_tendstoUniformlyOn`, `signedDeltaIntegral_le_intervalIntegral_of_monotoneOn`, `intervalIntegral_le_signedDeltaIntegral_of_antitoneOn`, `iterDeltaIntegral`, `iterDeltaIntegral_zero`, `iterDeltaIntegral_succ`, `iterDeltaIntegral_succ_apply`, `iterDeltaIntegral_succ_self`, `monomial`, `monomial_def`, `monomial_zero`, `monomial_succ` …

**Literature-linked results**

- *theorem, close match* — Vector-valued delta derivatives on scaled integer grids, norm mean-value inequalities, and zero-derivative constancy theorems. (9 declarations; Hilger 1990; Pötzsche 2002)
- *theorem, close match* — Bochner integrability and vector fundamental theorems for oriented delta integrals, uniform-limit exchange, and iterated delta integrals and time-scale Taylor monomials. (34 declarations; Bohner & Guseinov 2006; Guseinov 2003)

**Sources**: [Bohner & Peterson 2001](https://doi.org/10.1007/978-1-4612-0201-1), *Dynamic Equations on Time Scales*; [Bohner & Peterson 2003](https://doi.org/10.1007/978-0-8176-8230-9), *Advances in Dynamic Equations on Time Scales*; [Hilger 1990](https://doi.org/10.1007/bf03323153), *Analysis on Measure Chains - A Unified Approach to Continuous and Discrete Calculus*; [Pötzsche 2002](https://doi.org/10.1016/s0377-0427(01)00450-2), *Chain rule and invariance principle on measure chains*; [Bohner & Guseinov 2006](https://doi.org/10.1155/ade/2006/26391), *Multiple Lebesgue integration on time scales*; [Guseinov 2003](https://doi.org/10.1016/s0022-247x(03)00361-5), *Integration on time scales*


### Regressive Linear Systems, Variation of Parameters, and Liouville's Formula on Time Scales

`PaperLib.Analysis.TimeScales.LinearSystem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TimeScales/LinearSystem.lean) · 17 public theorems · 3 definitions · 1,050 lines

This module develops regressive first-order linear dynamic systems, fundamental matrix solutions, uniqueness, invertibility, variation of parameters, and the $2 \times 2$ Liouville determinant formula on an arbitrary time scale `𝕋` under standard Lean axioms:

1. **Regressive linear systems and fundamental matrices**: `TimeScale.IsMatrixRegressive`, `TimeScale.IsLinearSysSolFrom`, `TimeScale.IsFundMatrixFrom`, matrix-product vector $\Delta$-differentiation rules `TimeScale.HasVecDeltaDerivAt.mul_matrix`, `TimeScale.HasVecDeltaDerivAt.mul_const`, and `TimeScale.HasVecDeltaDerivAt.mulVec_const`, and trajectory construction `TimeScale.IsFundMatrixFrom.mulVec_const`.
2. **Uniqueness, invertibility, variation of parameters, and $2 \times 2$ Liouville formula**: `TimeScale.IsLinearSysSolFrom.eq_mulVec_of_isFundMatrixFrom`, `TimeScale.IsFundMatrixFrom.unique`, `TimeScale.IsFundMatrixFrom.isUnit`, `TimeScale.variation_of_parameters`, `TimeScale.IsFundMatrixFrom.det_two_eq_timeScaleExp`, `TimeScale.IsFundMatrixFrom.det_two_eq_exp_of_isPosRegressive`, and `TimeScale.IsFundMatrixFrom.det_two_eq_timeScaleExp_of_pos`.

**Public declarations** (extracted from source; the module docstring lists none)

`IsMatrixRegressive`, `isMatrixRegressive_def`, `isMatrixRegressive_iff`, `IsLinearSysSolFrom`, `isLinearSysSolFrom_def`, `isLinearSysSolFrom_iff`, `IsFundMatrixFrom`, `isFundMatrixFrom_def`, `isFundMatrixFrom_iff`, `HasVecDeltaDerivAt.mul_matrix`, `HasVecDeltaDerivAt.mul_const`, `HasVecDeltaDerivAt.mulVec_const`, `IsFundMatrixFrom.mulVec_const`, `IsLinearSysSolFrom.eq_mulVec_of_isFundMatrixFrom`, `IsFundMatrixFrom.unique`, `IsFundMatrixFrom.isUnit`, `variation_of_parameters`, `IsFundMatrixFrom.det_two_eq_timeScaleExp`, `IsFundMatrixFrom.det_two_eq_exp_of_isPosRegressive`, `IsFundMatrixFrom.det_two_eq_timeScaleExp_of_pos`

**Literature-linked results**

- *theorem, exact match* — Matrix-regressive linear dynamic systems, fundamental matrix uniqueness and invertibility, vector variation of parameters, and planar Liouville determinant time-scale exponential formulas. (17 declarations; DaCunha 2005; Hilger 1990)

**Sources**: [Bohner & Peterson 2001](https://doi.org/10.1007/978-1-4612-0201-1), *Dynamic Equations on Time Scales*; [Lakshmikantham, Sivasundaram & Kaymakçalan 1996](https://doi.org/10.1007/978-1-4757-2449-3), *Dynamic Systems on Measure Chains*; [DaCunha 2005](https://doi.org/10.1016/j.cam.2004.07.026), *Stability for time varying linear dynamic systems on time scales*; [Hilger 1990](https://doi.org/10.1007/bf03323153), *Analysis on Measure Chains - A Unified Approach to Continuous and Discrete Calculus*


### Discreteness, Continuity, Time-Scale Induction, and Periodic Time Scales

`PaperLib.Analysis.TimeScales.Periodic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TimeScales/Periodic.lean) · 63 public theorems · 8 definitions · 662 lines

This module extends the foundational time-scale calculus (`PaperLib.Analysis.TimeScales.Basic`) with interval and jump bridge lemmas, point and time-scale classifications (`IsIsolated`, `IsDensePt`, `IsDiscrete`, `IsContinuous`), the time-scale induction principle (`induction_Icc`), periodic time scales (`IsPeriodic`), and canonical constructors (`scaledInt`, `ofIsCompact`, `periodicIntervals`) under standard Lean axioms.

**Main declarations**

- **Interval and jump bridges**: `TimeScale.kappaTop_eq_carrier_of_not_bddAbove`, `TimeScale.Ico_subset_Icc`, `TimeScale.Icc_subset_Icc_of_le`, `TimeScale.Ico_subset_Ico_of_le`, `TimeScale.isRightDense_or_isRightScattered`, `TimeScale.isLeftDense_or_isLeftScattered`, `TimeScale.sigma_rho_of_lt`, `TimeScale.le_rho_of_lt`, `TimeScale.sigma_le_of_lt`.
- **Point and time-scale classifications**: `TimeScale.IsIsolated`, `TimeScale.IsDensePt`, `TimeScale.IsDiscrete`, `TimeScale.isDiscrete_iff_forall_Icc_finite`, `TimeScale.isDiscrete_iff_forall_isIsolated`, `TimeScale.IsDiscrete.finite_Icc`, `TimeScale.IsDiscrete.finite_Ico`, `TimeScale.IsContinuous`.
- **Time-scale induction**: `TimeScale.induction_Icc`.
- **Periodicity**: `TimeScale.IsPeriodic`, `TimeScale.IsPeriodic.add_nat_mul_mem`, `TimeScale.IsPeriodic.not_bddAbove`, `TimeScale.IsPeriodic.kappaTop_eq_carrier`, `TimeScale.IsPeriodic.nontrivial`, `TimeScale.IsPeriodic.sigma_add_period`, `TimeScale.IsPeriodic.sub_period_mem_of_le`, `TimeScale.IsPeriodic.add_period_mem_iff_of_le`.
- **Canonical instances and hybrid periodic intervals**: `TimeScale.isContinuous_real`, `TimeScale.isPeriodic_real`, `TimeScale.not_isDiscrete_real`, `TimeScale.scaledInt`, `TimeScale.isDiscrete_int`, `TimeScale.isPeriodic_int`, `TimeScale.Ico_int_zero_nat`, `TimeScale.ncard_Ico_int_zero_nat`, `TimeScale.natCard_Ico_int_zero_nat`, `TimeScale.ofIsCompact`, `TimeScale.periodicIntervals`, `TimeScale.isPeriodic_periodicIntervals`, `TimeScale.not_isDiscrete_periodicIntervals`, `TimeScale.not_isContinuous_periodicIntervals`.

**Literature-linked results**

- *theorem, close match* — Isolated and dense point classifications, discrete and continuous time scales, compact-interval finiteness, and the Hilger time-scale induction principle. (42 declarations; Hilger 1990; Bohner & Guseinov 2006)
- *theorem, close match* — Shift-invariant periodic time scales, period-invariance of forward jump and graininess operators, and hybrid periodic disjoint-interval constructions. (21 declarations; Kaufmann & Raffoul 2006; DaCunha & Davis 2011)

**Sources**: [Bohner & Peterson 2001](https://doi.org/10.1007/978-1-4612-0201-1), *Dynamic Equations on Time Scales*; [Bohner & Peterson 2003](https://doi.org/10.1007/978-0-8176-8230-9), *Advances in Dynamic Equations on Time Scales*; [Hilger 1990](https://doi.org/10.1007/bf03323153), *Analysis on Measure Chains - A Unified Approach to Continuous and Discrete Calculus*; [Bohner & Guseinov 2006](https://doi.org/10.1155/ade/2006/26391), *Multiple Lebesgue integration on time scales*; [Kaufmann & Raffoul 2006](https://doi.org/10.1016/j.jmaa.2006.01.063), *Periodic solutions for a neutral nonlinear dynamical equation on a time scale*; [DaCunha & Davis 2011](https://doi.org/10.1016/j.jde.2011.07.023), *A unified Floquet theory for discrete, continuous, and hybrid periodic linear systems*


### Right-Dense Continuous Functions and Bochner Integrability on Time Scales

`PaperLib.Analysis.TimeScales.RdContinuous` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TimeScales/RdContinuous.lean) · 63 public theorems · 6 definitions · 1,084 lines

Flags: 1 formalization caveat

Foundational development of right-dense continuous (`rd`-continuous) functions on an arbitrary time scale `𝕋 : TimeScale`, interval and nonnegative sub-time-scales, bounded `rd`-continuous function spaces, and Bochner $\Delta$- and $\nabla$-integrability for arbitrary Banach-valued (and normed abelian group-valued) `rd`-continuous functions:

1. **Sub-time-scales & local jump limits**: `TimeScale.restrictIcc` (`[a, b]_𝕋`), `TimeScale.nonneg` (`\mathbb{T}_0^+`), interval jump inequalities `sigma_le_of_mem_Ico` / `le_rho_of_mem_Ioc`, and right- and left-dense graininess decay `mu_tendsto_zero_of_isRightDense` and `mu_tendsto_zero_of_isLeftDense`.
2. **Right-dense continuity (`IsRdContinuous`)**: definition via continuity at right-dense points and existence of left limits at left-dense points, closure under continuous post-composition, sums, scalar multiples, graininess `isRdContinuous_mu`, and Lipschitz nonlinear substitutions.
3. **Compactness & Bochner integrability**: boundedness of `rd`-continuous functions on compact time-scale intervals `𝕋.Icc a b`, uniform finite-partition simple-function approximation giving `StronglyMeasurable` without separability hypotheses on `Y`, and Bochner `IntegrableOn` with respect to both `𝕋.deltaMeasure` and `𝕋.nablaMeasure`.
4. **Bounded `rd`-continuous functions (`BoundedRdContinuous`)**: normed vector space and Banach space completeness under the supremum norm.

**Main declarations**

- `TimeScale.restrictIcc`, `TimeScale.nonneg`, `TimeScale.mu_tendsto_zero_of_isRightDense`, `TimeScale.mu_tendsto_zero_of_isLeftDense`, `TimeScale.IsRdContinuous`, `TimeScale.isRdContinuous_mu`, `TimeScale.IsRdContinuous.exists_bound_on_Icc`, `TimeScale.IsRdContinuous.stronglyMeasurable_indicator_Icc`, `TimeScale.IsRdContinuous.integrableOn_deltaMeasure_Ico`, `TimeScale.IsRdContinuous.integrableOn_nablaMeasure_Ioc`, `TimeScale.BoundedRdContinuous`.

**Literature-linked results**

- *theorem, close match* — Restricted sub-time-scales, dense-point graininess decay, Banach-valued right-dense continuity, compact-interval boundedness, and Bochner integrability against delta and nabla measures. (39 declarations; Hilger 1990; Guseinov 2003)
- *theorem, close match* — Supremum-normed vector space of bounded rd-continuous functions on a time scale and Banach-space completeness. (25 declarations; Fraňková 1991; Hilger 1990)

**Sources**: [Bohner & Peterson 2001](https://doi.org/10.1007/978-1-4612-0201-1), *Dynamic Equations on Time Scales*; [Bohner & Peterson 2003](https://doi.org/10.1007/978-0-8176-8230-9), *Advances in Dynamic Equations on Time Scales*; [Hilger 1990](https://doi.org/10.1007/bf03323153), *Analysis on Measure Chains - A Unified Approach to Continuous and Discrete Calculus*; [Guseinov 2003](https://doi.org/10.1016/s0022-247x(03)00361-5), *Integration on time scales*; [Fraňková 1991](https://doi.org/10.21136/mb.1991.126195), *Regulated functions*


### Hilger Time-Scale Trigonometric Functions

`PaperLib.Analysis.TimeScales.Trigonometric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TimeScales/Trigonometric.lean) · 48 public theorems · 2 definitions · 544 lines

This module develops the Hilger cosine and sine functions `TimeScale.hilgerCos` and `TimeScale.hilgerSin` on an arbitrary time scale `𝕋` under standard Lean axioms:

1. **Definitions and Euler representation**: `hilgerCos`, `hilgerSin`, `hilgerExp_neg_I_eq_star`, `ofReal_hilgerCos`, `ofReal_hilgerSin`, Euler decompositions, self-normalization, and parity.
2. **Algebraic, addition, and forward-jump identities**: Pythagorean identity and bounds via `timeScaleExp (fun τ ↦ 𝕋.mu τ * (p τ) ^ 2)`, endpoint reversal (`hilgerCos_swap`, `hilgerSin_swap`), forward-jump formulas (`hilgerCos_sigma`, `hilgerSin_sigma`), and addition/difference identities (`hilgerCos_add`, `hilgerSin_add`, etc.).
3. **Regularity, $\Delta$-derivatives, periodicity, and specializations**: continuity and `rd`-continuity, vector and scalar $\Delta$-differential equations (`hasVecDeltaDerivAt_*`, `hasDeltaDerivAt_*`), `IsPeriodic` shift and monodromy invariance, and `TimeScale.real` / `TimeScale.scaledInt` specializations.

**Public declarations** (extracted from source; the module docstring lists none)

`hilgerCos`, `hilgerSin`, `hilgerCos_def`, `hilgerSin_def`, `hilgerExp_neg_I_eq_star`, `ofReal_hilgerCos`, `ofReal_hilgerSin`, `hilgerExp_I_eq_hilgerCos_add_I_mul_hilgerSin`, `hilgerExp_neg_I_eq_hilgerCos_sub_I_mul_hilgerSin`, `hilgerCos_self`, `hilgerSin_self`, `hilgerCos_neg`, `hilgerSin_neg`, `hilgerCos_sq_add_hilgerSin_sq`, `hilgerCos_sq_le_timeScaleExp`, `hilgerSin_sq_le_timeScaleExp`, `hilgerCos_swap`, `hilgerSin_swap`, `hilgerCos_sigma`, `hilgerSin_sigma`, `hilgerCos_add`, `hilgerSin_add`, `hilgerCos_mul_hilgerCos_add_hilgerSin_mul_hilgerSin`, `hilgerSin_mul_hilgerCos_sub_hilgerCos_mul_hilgerSin`, `continuousOn_hilgerCos_left`, `isRdContinuous_hilgerCos_left`, `continuousOn_hilgerSin_left`, `isRdContinuous_hilgerSin_left`, `hasVecDeltaDerivAt_hilgerCos_of_continuousWithinAt`, `hasVecDeltaDerivAt_hilgerCos`, `hasVecDeltaDerivAt_hilgerCos_kappaTop`, `hasDeltaDerivAt_hilgerCos_of_continuousWithinAt`, `hasDeltaDerivAt_hilgerCos`, `hasDeltaDerivAt_hilgerCos_kappaTop`, `hasVecDeltaDerivAt_hilgerSin_of_continuousWithinAt`, `hasVecDeltaDerivAt_hilgerSin`, `hasVecDeltaDerivAt_hilgerSin_kappaTop`, `hasDeltaDerivAt_hilgerSin_of_continuousWithinAt`, `hasDeltaDerivAt_hilgerSin`, `hasDeltaDerivAt_hilgerSin_kappaTop` …

**Literature-linked results**

- *theorem, exact match* — Hilger time-scale cosine and sine functions defined via the complex Hilger exponential, Pythagorean and angle-addition identities, coupled first-order delta-differential equations, and periodic shift invariance. (48 declarations; Hilger 1997; Agarwal, Bohner, O'Regan & Peterson 2002)

**Sources**: [Bohner & Peterson 2001](https://doi.org/10.1007/978-1-4612-0201-1), *Dynamic Equations on Time Scales*; [Bohner & Peterson 2003](https://doi.org/10.1007/978-0-8176-8230-9), *Advances in Dynamic Equations on Time Scales*; [Hilger 1997](https://doi.org/10.1016/s0362-546x(96)00204-0), *Differential and difference calculus - Unified!*; [Agarwal, Bohner, O'Regan & Peterson 2002](https://doi.org/10.1016/s0377-0427(01)00432-0), *Dynamic equations on time scales: a survey*


### Regulated Functions, Subset rd-Continuity, and Vector-Valued Hilger Δ-Calculus

`PaperLib.Analysis.TimeScales.VectorCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TimeScales/VectorCalculus.lean) · 108 public theorems · 9 definitions · 1,494 lines

Flags: 1 formalization caveat

This module extends `PaperLib.Analysis.TimeScales.Basic` and `PaperLib.Analysis.TimeScales.RdContinuous` with regulated functions, subset-localized `rd`-continuity, vector-valued Hilger $\Delta$-differentiation, calculus rules, and $C^1_{\mathrm{rd}}$ regularity under standard Lean axioms:

1. **Cluster-point characterizations, regulated functions, and subset `rd`-continuity**: `PaperLib.TimeScale.isRightDense_iff_neBot_nhdsWithin_Ioi`, `PaperLib.TimeScale.isLeftDense_iff_neBot_nhdsWithin_Iio`, `PaperLib.TimeScale.IsRegulatedOn`, `PaperLib.TimeScale.IsRegulated`, `PaperLib.TimeScale.IsRdContinuousOn`, bridge lemmas with `TimeScale.IsRdContinuous`, monotonicity, congruence, and uniform norm bounds on compact subsets and closed time-scale intervals `𝕋.Icc a b`.
2. **Algebraic closure, jump composition, uniform limits, and product/matrix characterizations**: `PaperLib.TimeScale.isRdContinuousOn_mu`, `PaperLib.TimeScale.isRdContinuous_comp_sigma_of_continuousOn`, `PaperLib.TimeScale.IsRdContinuousOn.comp_continuous`, `PaperLib.TimeScale.IsRdContinuousOn.comp_continuousLinearMap`, `PaperLib.TimeScale.isRdContinuousOn_bilinear`, ring/module/division closure, uniform limits into complete metric spaces, and coordinatewise/entrywise characterizations.
3. **Vector-valued Hilger $\Delta$-differentiation**: `PaperLib.TimeScale.HasVecDeltaDerivAt`, `PaperLib.TimeScale.VecDeltaDifferentiableAt`, `PaperLib.TimeScale.vecDeltaDeriv`, exact bridge with real-valued `TimeScale.HasDeltaDerivAt` and `TimeScale.deltaDeriv`, jump-step identity, continuity, right-scattered and right-dense characterizations, unconditional uniqueness on `𝕋.kappaTop`, specializations to `TimeScale.real` and `TimeScale.int`, linear/bilinear/product/matrix/inverse and quotient rules.
4. **$C^1_{\mathrm{rd}}$ regularity**: `PaperLib.TimeScale.IsRdC1`, continuity on `𝕋.kappaTop` and `𝕋`, `rd`-continuity of `f` and `t ↦ f (𝕋.sigma t)`, and equivalence with continuous differentiability on `TimeScale.real`.

**Main declarations**

- `PaperLib.TimeScale.isRightDense_iff_neBot_nhdsWithin_Ioi`, `PaperLib.TimeScale.isLeftDense_iff_neBot_nhdsWithin_Iio`, `PaperLib.TimeScale.isRightDense_of_neBot_nhdsWithin_Ioi`, `PaperLib.TimeScale.isLeftDense_of_neBot_nhdsWithin_Iio`, `PaperLib.TimeScale.neBot_nhdsWithin_Icc_inter_Ioi_of_isRightDense`, `PaperLib.TimeScale.neBot_nhdsWithin_Icc_inter_Iio_of_isLeftDense`.
- `PaperLib.TimeScale.IsRegulatedOn`, `PaperLib.TimeScale.IsRegulated`, `PaperLib.TimeScale.IsRdContinuousOn`, `PaperLib.TimeScale.isRdContinuousOn_univ_iff`, `PaperLib.TimeScale.IsRegulatedOn.exists_norm_le_of_isCompact`, `PaperLib.TimeScale.IsRegulatedOn.exists_norm_le_Icc`, `PaperLib.TimeScale.IsRdContinuousOn.exists_norm_le_Icc`, `PaperLib.TimeScale.isRdContinuousOn_mu`, `PaperLib.TimeScale.isRdContinuous_comp_sigma_of_continuousOn`, `PaperLib.TimeScale.IsRdContinuousOn.comp_continuousLinearMap`, `PaperLib.TimeScale.isRdContinuousOn_bilinear`, `PaperLib.TimeScale.IsRdContinuousOn.of_tendstoUniformlyOn`, `PaperLib.TimeScale.isRdContinuousOn_pi_iff`, `PaperLib.TimeScale.isRdContinuousOn_matrix_iff`.
- `PaperLib.TimeScale.HasVecDeltaDerivAt`, `PaperLib.TimeScale.VecDeltaDifferentiableAt`, `PaperLib.TimeScale.vecDeltaDeriv`, `PaperLib.TimeScale.hasVecDeltaDerivAt_real_codomain_iff`, `PaperLib.TimeScale.vecDeltaDeriv_real_eq_deltaDeriv`, `PaperLib.TimeScale.HasVecDeltaDerivAt.sigma_apply`, `PaperLib.TimeScale.HasVecDeltaDerivAt.continuousWithinAt`, `PaperLib.TimeScale.hasVecDeltaDerivAt_iff_of_lt_sigma`, `PaperLib.TimeScale.hasVecDeltaDerivAt_iff_of_sigma_eq`, `PaperLib.TimeScale.HasVecDeltaDerivAt.unique`, `PaperLib.TimeScale.hasVecDeltaDerivAt_real_iff`, `PaperLib.TimeScale.hasVecDeltaDerivAt_int`, `PaperLib.TimeScale.HasVecDeltaDerivAt.comp_continuousLinearMap`, `PaperLib.TimeScale.hasVecDeltaDerivAt_bilinear`, `PaperLib.TimeScale.hasVecDeltaDerivAt_pi`, `PaperLib.TimeScale.hasVecDeltaDerivAt_matrix_iff`, `PaperLib.TimeScale.HasVecDeltaDerivAt.mul`, `PaperLib.TimeScale.HasVecDeltaDerivAt.mulVec`, `PaperLib.TimeScale.HasVecDeltaDerivAt.inv`, `PaperLib.TimeScale.HasVecDeltaDerivAt.div`.
- `PaperLib.TimeScale.IsRdC1`, `PaperLib.TimeScale.IsRdC1.continuousOn_coe`, `PaperLib.TimeScale.IsRdC1.isRdContinuous`, `PaperLib.TimeScale.IsRdC1.isRdContinuous_comp_sigma`, `PaperLib.TimeScale.isRdC1_real_iff_hasDerivAt`.

**Literature-linked results**

- *theorem, close match* — Regulated and subset-localized rd-continuous functions into topological and metric spaces, compact boundedness, uniform-limit closure, and bilinear and matrix characterizations. (57 declarations; Fraňková 1991; Hilger 1990)
- *theorem, close match* — Vector-valued Hilger delta differentiation in normed spaces, uniqueness on kappaTop, continuous-linear, bilinear, matrix-product, inverse, and quotient rules, and C1_rd regularity. (51 declarations; Hilger 1990; Pötzsche 2002)

**Sources**: [Bohner & Peterson 2001](https://doi.org/10.1007/978-1-4612-0201-1), *Dynamic Equations on Time Scales*; [Lakshmikantham, Sivasundaram & Kaymakçalan 1996](https://doi.org/10.1007/978-1-4757-2449-3), *Dynamic Systems on Measure Chains*; [Fraňková 1991](https://doi.org/10.21136/mb.1991.126195), *Regulated functions*; [Hilger 1990](https://doi.org/10.1007/bf03323153), *Analysis on Measure Chains - A Unified Approach to Continuous and Discrete Calculus*; [Pötzsche 2002](https://doi.org/10.1016/s0377-0427(01)00450-2), *Chain rule and invariance principle on measure chains*


