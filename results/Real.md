# Real

Area `PaperLib.Analysis.Real` of DeepMind's PaperLib: 35 modules, 1,579 public theorems, 135 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BorchardtMean` | 69 | Borchardt's Asymmetric Mean, the Schwab–Borchardt Closed Form, and Carlson's Transcendentals |
| `CardanoCubic` | 55 | Signed Real Cube Roots and Cardano's Formula for Depressed Cubics |
| `CauchyFunctional` | 37 | Steinhaus Sumset Theorem, Cauchy Functional Equations, and Real Unit Power Classes |
| `DarbouxIntegral` | 63 | One-Dimensional Darboux Integration on Closed Real Intervals |
| `DelangeFunction` | 75 | Base-q Delange Functions and Self-Similar Cell Expansions |
| `DiniDeriv` | 72 | Extended-Real Dini Derivatives, Zygmund Monotonicity, and the Darboux Hierarchy |
| `DiniIntegral` | 66 | Semicontinuous Dini Integral Inequalities, Bruckner–Ostrow Convexity, and Local Semiconvexity |
| `DyadicSmoothing` | 51 | Smooth Dyadic Regularization and Logarithmic Equi-Integrability |
| `EqualVariables` | 14 | Cîrtoaje's Equal Variables Method for Real Symmetric Extremal Problems |
| `ExtremaDeriv` | 20 | One-Sided Derivatives of Finite Extrema, Supremum Norms, and Span Oscillations |
| `GeomSumRoot` | 55 | Partial Geometric Sums and Generalized Fibonacci Reciprocal Roots |
| `IntervalComponents` | 23 | Connected Components and Perfect Kernels on Real Intervals |
| `LasryLions` | 81 | Lasry–Lions Inf-Sup Envelopes and Hilbert $C^{1,1}$ Regularization |
| `LogPowMul` | 81 | Shifted Log-Power Growth Gauges and Superlinear Power-Recurrence Blow-Up |
| `LogarithmicMean` | 84 | The Binary Logarithmic Mean, Partial Derivatives, and Entropy-Weighted Absorption Bounds |
| `MeanComparison` | 9 | Leach--Sholander Mean Comparison Inequalities for the Logarithmic Mean |
| `MelasRoot` | 41 | The Melas Bellman Function, Its Inverse `ω_p`, and the Auxiliary Ratio `α_q` |
| `MonotoneLHopital` | 2 | Open-Interval Right-Limit Monotone L'Hôpital's Rule |
| `NikeExtrema` | 13 | The Nike and Second Nike Theorems for Higher-Order Derivatives |
| `NonterminatingRadix` | 20 | Canonical Non-Terminating Base-`b` Radix Expansions on `(0, 1]` |
| `OpenInterval` | 80 | Open Intervals, Connected Components, Lebesgue Density, and Darboux Criteria |
| `ParyRecurrence` | 70 | Weighted `p`-ary Divide-and-Conquer Recurrences and Periodic Oscillations |
| `PointwiseHolder` | 65 | Pointwise Hölder Regularity, Exponents, and Polynomial Reduction |
| `PosPartTaylor` | 35 | Positive-Part Power Nonlinearities and Critical Lebesgue Remainder Bounds |
| `PowerSeriesRatio` | 13 | Unimodal Power Series Ratio Monotonicity Criteria |
| `RadixDiagonal` | 55 | Signed Radix Representations, Rational Truncations, and Cantor Diagonalization |
| `RadixExpansion` | 68 | Radix Expansions, Bernoulli Shifts, and the Euler–Lagrange Periodicity Theorem |
| `Radon` | 35 | Radon's Inequality, Titu's Lemma, and the Weighted AM–HM Inequality |
| `StolarskyMean` | 39 | The Stolarsky Mean, Ratio-Integral Monotonicity, and Sharp Mean Comparisons |
| `StratifiedMinimax` | 11 | Stratified Function Families and Minimax Approximation |
| `SubsumDensity` | 31 | Subsum Density, Limit Comparison, and Odd Prime Reciprocals |
| `SymmetricCubicExtremum` | 25 | Symmetric Cubic Extrema for Fixed Sum and Product (Barbara 2005) |
| `ThresholdDecay` | 11 | Continuous-Threshold Nonlinear Decay and Optimal Power Balancing |
| `VieteCubic` | 88 | Viète's Trigonometric Formula for Three-Real-Root Cubics |
| `WeierstrassFunction` | 22 | Classical Weierstrass Cosine Function, Hölder Regularity, and Nowhere Differentiability |

### Borchardt's Asymmetric Mean, the Schwab–Borchardt Closed Form, and Carlson's Transcendentals

`PaperLib.Analysis.Real.BorchardtMean` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Real/BorchardtMean.lean) · 69 public theorems · 3 definitions · 992 lines

Given `0 ≤ a` and `0 ≤ b`, **Borchardt's asymmetric iteration** replaces `(a, b)` by `((a + b) / 2, √(((a + b) / 2) * b))`, updating the geometric coordinate with the *new* arithmetic mean. This single-register change breaks symmetry (`borchardtMean 0 1 = 2 / π ≠ 0 = borchardtMean 1 0`), contracts at linear rate `1 / 2` instead of the quadratic rate of `NNReal.agm`, and collapses the limit to elementary circular and hyperbolic functions.

**Main declarations**

- `Real.borchardtStep`, `Real.borchardtSeq`, `Real.borchardtMean`: one-step Borchardt map, iterated pair sequence, and limiting Borchardt mean.
- `Real.borchardtSeq_nonneg`, `Real.borchardtMean_nonneg`, `Real.monotone_borchardtSeq_fst_of_le`, `Real.antitone_borchardtSeq_snd_of_le`, `Real.borchardtSeq_fst_lt_snd_of_lt`, `Real.borchardtSeq_strict_step_of_lt`, `Real.strictMono_borchardtSeq_fst_of_lt`, `Real.strictAnti_borchardtSeq_snd_of_lt`, `Real.antitone_borchardtSeq_fst_of_ge`, `Real.monotone_borchardtSeq_snd_of_ge`, `Real.borchardtSeq_strict_step_of_gt`, `Real.strictAnti_borchardtSeq_fst_of_gt`, `Real.strictMono_borchardtSeq_snd_of_gt`, `Real.abs_borchardtSeq_fst_sub_snd_le`, `Real.tendsto_borchardtSeq_fst`, `Real.tendsto_borchardtSeq_snd`: two-regime monotone and strict iterate sandwiches, geometric `2⁻ⁿ` contraction, and joint coordinate convergence.
- `Real.borchardtMean_step`, `Real.borchardtMean_self`, `Real.borchardtMean_zero_right`, `Real.borchardtMean_mul_left`, `Real.borchardtMean_mono`: step invariance, boundary values, positive `1`-homogeneity, and joint monotonicity.
- `Real.borchardtMean_eq_sqrt_div_arccos`, `Real.borchardtMean_zero_left`, `Real.borchardtMean_eq_sqrt_div_arcosh`: the **Schwab–Borchardt Closed-Form Theorem**.
- `Real.log_eq_sub_div_borchardtMean`, `Real.arctan_eq_div_borchardtMean`, `Real.arcsin_eq_div_borchardtMean`, `Real.arccos_eq_sqrt_div_borchardtMean`: Carlson's unified representations of elementary transcendental functions.
- `Real.sqrt_le_agm_le_borchardtMean`, `Real.sqrt_lt_agm_lt_borchardtMean`, `Real.rpow_lt_borchardtMean_lt_add_div_three`, `Real.rpow_le_borchardtMean_le_add_div_three`: comparison with `NNReal.agm` and Carlson–Cusa–Huygens–Lazarević inequalities.
- `Real.borchardtMean_zero_one`, `Real.borchardtSeq_zero_one_snd_eq_prod`, `Real.tendsto_prod_cos_pi_div_two_pow`, `Real.borchardtMean_zero_one_ne_one_zero`, `Real.borchardtMean_half_one`, `Real.agm_zero_one_lt_borchardtMean_zero_one`, `Real.agm_half_one_lt_three_quarters_lt_borchardtMean_half_one`: concrete evaluations, Viète's cosine product formula and limit `2 / π`, asymmetry witnesses, and strict separation from AGM.

**Sources**: [Bullen, Mitrinović & Vasić 1988](https://doi.org/10.1007/978-94-017-2226-1), *Means and Their Inequalities*; [Carlson 1971](https://doi.org/10.1080/00029890.1971.11992791), *Algorithms Involving Arithmetic and Geometric Means*; [Carlson 1972](https://doi.org/10.1080/00029890.1972.11993095), *The Logarithmic Mean*


### Signed Real Cube Roots and Cardano's Formula for Depressed Cubics

`PaperLib.Analysis.Real.CardanoCubic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Real/CardanoCubic.lean) · 55 public theorems · 6 definitions · 642 lines

Because `Real.rpow` is totalized via the complex principal branch on negative bases, `x ^ (1 / 3)` fails to invert `x ↦ x ^ 3` on `(-∞, 0)`. This module defines the odd, order-preserving *signed real cube root* `Real.signedCbrt : ℝ → ℝ` and develops its complete algebraic, order, continuity, and differentiability API, including the order isomorphism `Real.signedCbrtOrderIso : ℝ ≃o ℝ`.

**Main declarations**

- `Real.signedCbrt`, `Real.signedCbrt_def`, `Real.signedCbrt_of_nonneg`, `Real.signedCbrt_of_neg`, `Real.signedCbrt_of_nonpos`, `Real.signedCbrt_zero`, `Real.signedCbrt_one`, `Real.signedCbrt_neg`, `Real.signedCbrt_pow_three`, `Real.signedCbrt_cube`, `Real.signedCbrt_mul`, `Real.signedCbrt_inv`, `Real.signedCbrt_div`, `Real.signedCbrt_pow`: definition and algebraic identities for the signed real cube root.
- `Real.signedCbrt_nonneg_iff`, `Real.signedCbrt_pos_iff`, `Real.signedCbrt_nonpos_iff`, `Real.signedCbrt_neg_iff`, `Real.signedCbrt_eq_zero_iff`, `Real.strictMono_signedCbrt`, `Real.signedCbrt_le_signedCbrt_iff`, `Real.signedCbrt_lt_signedCbrt_iff`, `Real.signedCbrt_injective`, `Real.signedCbrt_eq_iff`, `Real.signedCbrt_bijective`, `Real.signedCbrtOrderIso`, `Real.continuous_signedCbrt`, `Real.hasDerivAt_signedCbrt`, `Real.differentiableAt_signedCbrt`, `Real.deriv_signedCbrt`: order, bijectivity, continuity, and differentiability of `Real.signedCbrt`.
- `Real.depressedCubic`, `Real.depressedCubicDiscriminant`, `Real.depressedCubicRadicand`, `Real.cardanoRoot`, `Real.depressedCubicRadicand_eq_neg_discriminant_div`, `Real.depressedCubicRadicand_nonneg_iff_discriminant_nonpos`, `Real.cardanoRoot_eq_sub`: depressed cubic polynomial, discriminant, Cardano radicand, and Cardano root formula.
- `Real.depressedCubic_cardanoRoot`, `Real.cardanoRoot_eq_zero_of_q_eq_zero`, `Real.cardanoRoot_neg_q`, `Real.strictMono_depressedCubic`, `Real.depressedCubic_eq_zero_iff_eq_cardanoRoot`, `Real.existsUnique_depressedCubic_eq_zero`, `Real.depressedCubic_eq_zero_iff_eq_cardanoRoot_of_discriminant_neg`, `Real.existsUnique_depressedCubic_eq_zero_of_discriminant_neg`, `Real.continuous_cardanoRoot`: Cardano's root theorem, uniqueness characterizations for `0 ≤ p` and `Δ < 0`, and joint continuity.
- `Real.signedCbrt_neg_eight`, `Real.not_differentiableAt_signedCbrt_zero`, `Real.cardanoRoot_one_neg_two`, `Real.existsUnique_depressedCubic_neg_three_neg_four`, `Real.depressedCubic_neg_three_two_two_roots`, `Real.cardanoRoot_neg_three_two`, `Real.depressedCubic_neg_one_zero_three_roots`: concrete evaluations and sharpness witnesses separating `x ≠ 0` vs `x = 0` differentiability and the cubic regimes `Δ < 0`, `Δ = 0`, and `Δ > 0`.

**Sources**: [Borwein & Erdélyi 1995](https://doi.org/10.1007/978-1-4612-0793-1), *Polynomials and Polynomial Inequalities*; [Rahman & Schmeisser 2002](https://doi.org/10.1093/oso/9780198534938.001.0001), *Analytic Theory of Polynomials*; [Nickalls 2006](https://doi.org/10.1017/s0025557200179598), *Viète, Descartes and the cubic equation*


### Steinhaus Sumset Theorem, Cauchy Functional Equations, and Real Unit Power Classes

`PaperLib.Analysis.Real.CauchyFunctional` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Real/CauchyFunctional.lean) · 37 public theorems · 1 definitions · 955 lines

This module develops the measure-theoretic Steinhaus sumset and difference theorems on `ℝ`, Darboux's dense-graph dichotomy for additive maps `ℝ →+ ℝ`, the eight-way automatic linearity equivalence of Darboux, Ostrowski, Fréchet, and Sierpiński, explicit `ℚ`-linear Hamel pathology witnesses, almost-everywhere measurable classifications of the Jensen midpoint, exponential, logarithmic, and multiplicative Cauchy functional equations, and the explicit group structure of the `n`-th power-class quotients `ℝˣ ⧸ (ℝˣ)ⁿ` extending `TauCeti.card_powerClasses_real`.

**Main declarations**

- `Real.exists_Ioo_subset_add_of_volume_pos`, `Real.nonempty_interior_add_of_volume_pos`, `Real.exists_Ioo_subset_sub_of_volume_pos`, `Real.nonempty_interior_sub_of_volume_pos`: Steinhaus's two-set sumset and difference theorems for Lebesgue-measurable sets on `ℝ` via Lebesgue density points.
- `Real.addMonoidHom_ratCast_mul`, `Real.eq_mul_one_or_dense_graph`, `Real.dense_graph_iff_not_forall_eq_mul_one`: `ℚ`-homogeneity of additive endomorphisms of `ℝ` and Darboux's 1875 dichotomy between `ℝ`-linearity and planar graph density.
- `Real.eq_mul_one_of_bddAbove_Ioo`, `Real.eq_mul_one_of_bddBelow_Ioo`, `Real.eq_mul_one_of_continuousAt`, `Real.eq_mul_one_of_continuous`, `Real.eq_mul_one_of_monotone`, `Real.eq_mul_one_of_antitone`, `Real.eq_mul_one_of_bddAbove_nullMeasurableSet_volume_pos`, `Real.eq_mul_one_of_bddBelow_nullMeasurableSet_volume_pos`, `Real.eq_mul_one_of_aemeasurable`, `Real.eq_mul_one_of_measurable`, `Real.addMonoidHom_linear_tfae`: automatic `ℝ`-linearity under Darboux interval bounds, pointwise continuity, monotonicity, Ostrowski positive-measure one-sided bounds, Fréchet measurability, and Sierpiński almost-everywhere measurability.
- `Real.exists_addMonoidHom_one_eq_zero_sqrt_two_eq_one`, `Real.dense_graph_and_not_continuousAt_and_not_aemeasurable_of_one_sqrt_two`, `Real.exists_addMonoidHom_dense_graph_and_not_aemeasurable`: Hamel additive pathology on `ℝ` separating `ℝ →+ ℝ` from `ℝ →ₗ[ℝ] ℝ`.
- `Real.jensen_midpoint_aemeasurable_iff`, `Real.jensen_midpoint_continuous_iff`, `Real.exp_cauchy_aemeasurable_iff`, `Real.exp_cauchy_continuous_iff`, `Real.log_cauchy_aemeasurable_iff`, `Real.log_cauchy_continuousOn_iff`, `Real.mulHom_real_units_measurable_iff`: complete classifications of regular solutions to the Jensen, exponential, logarithmic, and multiplicative Cauchy functional equations.
- `TauCeti.powerSubgroup_real_units_of_odd`, `TauCeti.subsingleton_powerClassQuotient_real_of_odd`, `TauCeti.natCard_powerClassQuotient_real_of_odd`, `TauCeti.powerSubgroup_real_units_of_even`, `TauCeti.powerClassHom_real_eq_iff_mul_pos`, `TauCeti.powerClassQuotientRealEvenMulEquiv`, `TauCeti.natCard_powerClassQuotient_real_of_even`: explicit subgroup and quotient group structure of `TauCeti.powerSubgroup ℝˣ n` and `TauCeti.powerClassQuotient ℝˣ n` for odd and nonzero even exponents.

**Sources**: [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Cohn 2013](https://doi.org/10.1007/978-1-4614-6956-8), *Measure Theory*; [Jurkat 1965](https://doi.org/10.1090/s0002-9939-1965-0179496-8), *On Cauchy’s functional equation*; [Christensen 1972](https://doi.org/10.1007/bf02762799), *On sets of Haar measure zero in abelian polish groups*


### One-Dimensional Darboux Integration on Closed Real Intervals

`PaperLib.Analysis.Real.DarbouxIntegral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Real/DarbouxIntegral.lean) · 63 public theorems · 14 definitions · 1,146 lines

This module develops textbook one-dimensional Darboux integration theory on closed real intervals `[a, b]` (following Spivak, *Calculus*, Ch. 13, and Rudin, *Principles of Mathematical Analysis*, Ch. 6) under standard Lean axioms.

**Main declarations**

- `Real.IntervalPartition`: finite partition of `[a, b]` with constructors `singleton`, `pair`, `insert`, `union`, `append`, refinement partial order, sorted nodes `point`, and subintervals `subinterval`.
- `Real.upperDarbouxSum`, `Real.lowerDarbouxSum`: upper and lower Darboux sums of `f : ℝ → ℝ` with respect to a partition, with `singleton`, `pair`, `append`, single-point refinement, general refinement monotonicity, and cross-partition comparison theorems.
- `Real.upperDarbouxIntegral`, `Real.lowerDarbouxIntegral`, `Real.IsDarbouxIntegrable`: upper and lower Darboux integrals and Darboux integrability on `[a, b]`.
- `Real.isDarbouxIntegrable_iff_darboux_criterion`: Darboux's criterion characterizing integrability of a bounded function via arbitrarily small upper-minus-lower Darboux gaps.
- `Real.isDarbouxIntegrable_const`, `Real.upperDarbouxIntegral_const`, `Real.lowerDarbouxIntegral_const`: integrability and integral values for constant functions.
- `Real.not_isDarbouxIntegrable_dirichlet`, `Real.upperDarbouxIntegral_dirichlet`, `Real.lowerDarbouxIntegral_dirichlet`: boundedness and non-integrability of the Dirichlet indicator function on `[0, 1]`.

**Sources**: [Cohn 2013](https://doi.org/10.1007/978-1-4614-6956-8), *Measure Theory*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Anderson, Vamanamurthy & Vuorinen 2006](https://doi.org/10.1080/00029890.2006.11920367), *Monotonicity Rules in Calculus*


### Base-q Delange Functions and Self-Similar Cell Expansions

`PaperLib.Analysis.Real.DelangeFunction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Real/DelangeFunction.lean) · 75 public theorems · 5 definitions · 1,456 lines

Flags: 1 formalization caveat

This module develops the base-`q` Delange generator `Real.delangeGen` ($D_{q,0}$), the `n`-th partial sum `Real.delangePartialSum`, and the continuous, `1`-periodic Delange function `Real.delange` ($D_q$) for every integer base `q ≥ 2`: $$D_q(x) = \sum_{j=0}^{\infty} q^{-j} D_{q,0}(q^j x),$$ where $D_{q,0}$ is the `1`-periodic continuous piecewise-linear function vanishing at integers with slope $q - 1 - 2k$ on $[k / q, (k + 1) / q]$ for $0 \le k < q$. At $q = 2$ this recovers the classical Takagi blancmange function, while at $q = 3$ the generator specializes to $\tau(x) = 2 \min(d_{\mathbb{Z}}(x), 1 / 3)$ and $D_3$ governs the edge-isoperimetric profile of ternary Hamming graphs.

**Main declarations**

- `Real.delangeGen`: base-`q` Delange generator $D_{q,0}$, with piecewise-linear formula `Real.delangeGen_eq_on_Icc`, `1`-periodicity, evenness, symmetry about `1 / 2`, nonnegativity, concavity on `[0, 1]`, `(q - 1)`-Lipschitz regularity, continuity, subadditivity `Real.delangeGen_add_le`, Galkin–Galkina fractional-part identity `Real.delangeGen_eq_fract_sub_fract`, and exact specializations `Real.delangeGen_two_eq` and `Real.delangeGen_three_eq`.
- `Real.delangePartialSum`, `Real.delange`: base-`q` partial sums and Delange series, with termwise summability, uniform convergence `Real.tendstoUniformly_delangePartialSum`, continuity, periodicity, symmetry, functional equation `Real.delange_eq_delangeGen_add`, uniqueness among bounded solutions `Real.eq_delange_of_bounded_of_funcEq`, tail identity `Real.delange_sub_delangePartialSum`, and the Galkin–Galkina fractional-part series `Real.delange_eq_fract_add_tsum`.
- `Real.delangePartialSum_eq_on_cell`, `Real.delangePartialSum_div_pow`, `Real.delange_div_pow`, `Real.delange_cell_add`, `Real.delange_cell_sub`: piecewise linearity of partial sums on level-`n` `q`-adic cells with slope $(q - 1) n - 2 s_q(m)$, exact digit-sum sampling formula at $m / q^n$, and forward/backward cell self-similarity formulas for every base `q ≥ 2`.
- `Real.delangeGen_le_of_odd`, `Real.delangeGen_half_of_odd`, `Real.delange_le_of_odd`, `Real.delange_half_of_odd`, `Real.delange_eq_max_of_odd_iff`, `Real.iSup_abs_delange_sub_delangePartialSum_of_odd`: sharp maxima, unique maximizer at `1 / 2` on `[0, 1]`, and exact tail supremum for all odd bases `q ≥ 3`.
- `Real.delange_three_le_one`, `Real.delange_three_half`, `Real.delange_three_third`, `Real.delange_three_eq_one_iff`, `Real.iSup_abs_delange_three_sub_delangePartialSum`, `Real.delange_add_le`, `Real.abs_delange_add_sub_le`, `Real.iSup_abs_delange_add_sub`: base-`3` sharp bounds, unique maximizer, tail supremum, subadditivity, and exact increment supremum.

**Sources**: [Bruckner 1994](https://doi.org/10.1090/crmm/005), *Differentiation of Real Functions*; [Devaney 2021](https://doi.org/10.1201/9780429280801), *An Introduction to Chaotic Dynamical Systems*; [Allaart & Kawamura 2012](https://doi.org/10.14321/realanalexch.37.1.0001), *The Takagi Function: a Survey*; [Rényi 1957](https://doi.org/10.1007/bf02020331), *Representations for real numbers and their ergodic properties*


### Extended-Real Dini Derivatives, Zygmund Monotonicity, and the Darboux Hierarchy

`PaperLib.Analysis.Real.DiniDeriv` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Real/DiniDeriv.lean) · 72 public theorems · 8 definitions · 1,116 lines

Flags: 1 formalization caveat

This module develops the calculus of the four extended-real Dini derivatives (`EReal`-valued one-sided upper and lower limit slopes) of functions `f : ℝ → ℝ`, establishes the Zygmund–Scheeffer–Dini monotonicity, Lipschitz, and constant-difference rigidity theorems allowing countable exceptional sets, and formalizes the intermediate-value (`IsDarbouxOn`) hierarchy separating continuous functions, exact derivatives, and Darboux functions on `ℝ`.

**Main declarations**

- `Real.upperRightDini`, `Real.lowerRightDini`, `Real.upperLeftDini`, `Real.lowerLeftDini`: the four `EReal`-valued Dini derivatives $D^+ f(x)$, $D_+ f(x)$, $D^- f(x)$, and $D_- f(x)$.
- `Real.IsDarbouxOn`: the intermediate-value (Darboux) property on a subset `s : Set ℝ`.
- `Real.lowerRightDini_le_upperRightDini`, `Real.lowerLeftDini_le_upperLeftDini`, `Real.upperRightDini_neg`, `Real.upperLeftDini_comp_neg`, `Real.upperRightDini_add_linear`: ordering, negation, reflection, and unconditional affine-shift laws for Dini derivatives.
- `IsLocalMax.upperRightDini_nonpos`, `IsLocalMax.lowerLeftDini_nonneg`, `IsLocalMin.lowerRightDini_nonneg`, `IsLocalMin.upperLeftDini_nonpos`: one-sided Fermat rules at local extrema.
- `Real.hasDerivWithinAt_Ioi_iff_dini`, `Real.hasDerivWithinAt_Iio_iff_dini`, `Real.hasDerivAt_iff_dini`: exact equivalences between classical one-sided/two-sided derivatives and matching finite Dini derivatives.
- `Real.monotoneOn_of_upperRightDini_nonneg_off_countable`, `Real.antitoneOn_of_lowerRightDini_nonpos_off_countable`, `Real.monotoneOn_of_upperLeftDini_nonneg_off_countable`, `Real.antitoneOn_of_lowerLeftDini_nonpos_off_countable`: the Zygmund–Scheeffer–Dini monotonicity and antitonicity criteria off a countable exceptional set.
- `Real.lipschitzOnWith_iff_dini_off_countable`: equivalence between `K`-Lipschitz continuity on a convex set and the two-sided Dini bound `-K ≤ D^+ f(x)` and `D_+ f(x) ≤ K` off a countable set.
- `Real.eq_sub_of_upperRightDini_eq_off_countable`: Scheeffer's 1884 theorem that two continuous functions on a convex set with equal finite upper right Dini derivatives off a countable set differ by a constant.
- `Real.isDarbouxOn_iff_image_Icc`, `Convex.isDarbouxOn_iff_forall_convex_image`, `ContinuousOn.isDarbouxOn`, `Real.isDarbouxOn_of_hasDerivWithinAt`, `MonotoneOn.continuousOn_iff_isDarbouxOn`, `AntitoneOn.continuousOn_iff_isDarbouxOn`: interval-image characterizations, continuity and derivative bridges, and monotone Darboux rigidity.
- `Real.neg_cantorFunction_zygmund_sharpness`: sharpness witness `-TauCeti.cantorFunction` showing that `E.Countable` in Zygmund's criterion cannot be weakened to Lebesgue nullity `MeasureTheory.volume E = 0`.
- `Real.not_isDarbouxOn_indicator_Ici`: negative witness showing that the step indicator `Set.indicator (Set.Ici (0 : ℝ)) (fun _ ↦ (1 : ℝ))` fails `Real.IsDarbouxOn _ Set.univ`.
- `Real.oscillatingCos`, `Real.isDarbouxOn_oscillatingCos`, `Real.not_continuousAt_oscillatingCos`, `Real.exists_hasDerivAt_oscillatingCos_zero`, `Real.exists_hasDerivAt_oscillatingCos_iff`: strict separation `Continuous ⊊ Derivative ⊊ IsDarboux` via `x ↦ cos (1 / x)` extended by `c` at `0`, which is a global derivative if and only if `c = 0` and Darboux on `ℝ` if and only if `c ∈ [-1, 1]`.

**Sources**: [Bruckner 1994](https://doi.org/10.1090/crmm/005), *Differentiation of Real Functions*; [Evans & Gariepy 2025](https://doi.org/10.1201/9781003583004), *Measure Theory and Fine Properties of Functions*; [Anderson, Vamanamurthy & Vuorinen 2006](https://doi.org/10.1080/00029890.2006.11920367), *Monotonicity Rules in Calculus*; [Allaart & Kawamura 2012](https://doi.org/10.14321/realanalexch.37.1.0001), *The Takagi Function: a Survey*


### Semicontinuous Dini Integral Inequalities, Bruckner–Ostrow Convexity, and Local Semiconvexity

`PaperLib.Analysis.Real.DiniIntegral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Real/DiniIntegral.lean) · 66 public theorems · 2 definitions · 1,343 lines

This module develops one-sided semicontinuous monotonicity and integral comparison principles for extended-real Dini derivatives on `ℝ`, proves the Bruckner–Ostrow Dini convexity criterion and countable-exceptional differentiability of convex and locally semiconvex functions, and establishes the exponential-factor Dini monotonicity theorem for `t ↦ exp (c * t) * upperRightDini f t`.

**Main declarations**

- `Real.antitoneOn_of_lowerSemicontinuousOn_of_lowerRightDini_nonpos`, `Real.monotoneOn_of_upperSemicontinuousOn_of_upperRightDini_nonneg`, `Real.le_of_lowerSemicontinuousOn_of_continuousWithinAt_of_lowerRightDini_nonpos`: semicontinuous Dini antitonicity and monotonicity criteria on closed and open intervals.
- `Real.sub_le_intervalIntegral_of_lowerRightDini_le`, `Real.sub_le_intervalIntegral_of_upperRightDini_le`, `Real.upperRightDini_le_of_sub_le_intervalIntegral`, `Real.sub_le_intervalIntegral_iff_upperRightDini_le`: Muratori–Savaré integral–Dini lemma, its converse at upper-semicontinuity points, and equivalence.
- `Real.convexOn_of_monotoneOn_upperRightDini` (and `lowerRightDini`, `upperLeftDini`, `lowerLeftDini`), `Real.convexOn_iff_monotoneOn_upperRightDini`, `Real.exists_hasDerivWithinAt_Ioi_of_convexOn`, `Real.exists_hasDerivWithinAt_Iio_of_convexOn`, `Real.countable_not_differentiableAt_of_convexOn`: Bruckner–Ostrow convexity criteria and differentiability properties of convex functions.
- `Real.LocallySemiconvexOn`, `Real.LocallySemiconvexOn.continuousOn`, `Real.LocallySemiconvexOn.exists_hasDerivWithinAt_Ioi`, `Real.LocallySemiconvexOn.exists_hasDerivWithinAt_Iio`, `Real.LocallySemiconvexOn.countable_not_differentiableAt`: local semiconvexity predicate and regularity theory on open subsets of `ℝ`.
- `Real.upperRightDini_exp_mul_sub_integral`, `Real.convexOn_exp_mul_sub_integral_of_monotoneOn_exp_upperRightDini`, `Real.locallySemiconvexOn_of_monotoneOn_exp_upperRightDini`, `Real.convexOn_of_monotoneOn_exp_upperRightDini_of_antitoneOn`: exponential-factor Dini monotonicity and local semiconvexity theorems (plus `Set.Ioi` forms).

**Sources**: [Bruckner 1994](https://doi.org/10.1090/crmm/005), *Differentiation of Real Functions*; [Niculescu & Persson 2018](https://doi.org/10.1007/978-3-319-78337-6), *Convex Functions and Their Applications*; [Anderson, Vamanamurthy & Vuorinen 2006](https://doi.org/10.1080/00029890.2006.11920367), *Monotonicity Rules in Calculus*; [Pinelis 2004](https://doi.org/10.1080/00029890.2004.11920156), *L'Hospital Rules for Monotonicity and the Wilker-Anglesio Inequality*


### Smooth Dyadic Regularization and Logarithmic Equi-Integrability

`PaperLib.Analysis.Real.DyadicSmoothing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Real/DyadicSmoothing.lean) · 51 public theorems · 10 definitions · 1,463 lines

This module develops the real-variable dyadic smoothing machinery for positive even continuous functions that are antitone on `[0, ∞)`:

1. **Tame weight functions (`Real.IsTame`)**: even, strictly positive, antitone on `[0, ∞)`, globally `C²` functions satisfying the asymptotic decay conditions `m x → 0`, `|x * deriv m x| → 0`, and `x ^ 2 * |iteratedDeriv 2 m x| → 0` along `Filter.cocompact ℝ`, that are constant on `[-1, 1]` and on each dyadic plateau `[2 ^ k - 2 ^ (k - 3), 2 ^ k + 2 ^ (k - 2)]` (`k ≥ 3`).
2. **Equi-convergence and equi-divergence of the negative logarithmic integral**: equivalence of `IntegrableOn (fun x ↦ Real.posLog ((m x)⁻¹) / (1 + x ^ 2)) Set.univ volume`, `IntegrableOn (fun x ↦ Real.posLog ((m x)⁻¹) / x ^ 2) (Set.Ici 1) volume`, and dyadic summability `Summable (fun k : ℕ ↦ Real.posLog ((m ((2 : ℝ) ^ k))⁻¹) / (2 : ℝ) ^ k)`, together with decay `Tendsto m atTop (𝓝 0)` whenever the logarithmic integral diverges.
3. **Quintic Hermite step and smooth dyadic interpolation (`Real.quinticHermiteStep`, `Real.dyadicSmooth`)**: the globally `C²`, monotone quintic Hermite polynomial transition `10 * t ^ 3 - 15 * t ^ 4 + 6 * t ^ 5` on `[0, 1]` and the associated locally finite dyadic telescoping interpolation transforming any positive antitone sequence tending to `0` into a tame function.
4. **Existence of tame minorants and majorants**: construction of a tame minorant `m_* ≤ m` preserving convergence of the logarithmic integral and a tame majorant `m ≤ m^*` preserving divergence of the logarithmic integral.

**Main declarations**

- `Real.IsTame`, `Real.isTame_def`, `Real.isTame_iff`, `Real.not_isTame_const`, `Real.not_isTame_const_one`: tame weight predicate, projections, and constant counterexample.
- `Real.integrable_posLog_inv_div_sq_iff_div_one_add_sq`, `Real.integrable_posLog_inv_div_sq_iff_summable_dyadic`, `Real.tendsto_zero_of_not_integrable_posLog_inv_div_sq`: logarithmic integral equivalences and asymptotic vanishing in the divergent regime.
- `Real.quinticHermiteStep`, `Real.contDiff_quinticHermiteStep`, `Real.monotone_quinticHermiteStep`, `Real.dyadicSmooth`, `Real.isTame_dyadicSmooth`, `Real.tameWitness`, `Real.isTame_tameWitness`: quintic Hermite transition, smooth dyadic interpolation, and concrete positive tame witness.
- `Real.exists_tame_minorant_of_integrable_logNeg`, `Real.exists_tame_majorant_of_not_integrable_logNeg`: existence of tame minorants and majorants preserving convergence or divergence of the negative logarithmic integral.

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Evans & Gariepy 2025](https://doi.org/10.1201/9781003583004), *Measure Theory and Fine Properties of Functions*; [Brézis & Lieb 1983](https://doi.org/10.1090/s0002-9939-1983-0699419-3), *A Relation Between Pointwise Convergence of Functions and Convergence of Functionals*; [Melas 2004](https://doi.org/10.1016/j.aim.2004.04.013), *The Bellman functions of dyadic-like maximal operators and related inequalities*


### Cîrtoaje's Equal Variables Method for Real Symmetric Extremal Problems

`PaperLib.Analysis.Real.EqualVariables` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Real/EqualVariables.lean) · 14 public theorems · 3 definitions · 1,207 lines

This module formalizes Vasile Cîrtoaje's *Equal Variables Method* (Cîrtoaje, *Algebraic Inequalities*, Editura GIL, 2006, Ch. 5; *Creative Math. Inform.* 24(2), 2015) under standard Lean axioms. For `d ≥ 3`, `k ≠ 1`, and `f : ℝ → ℝ` differentiable on `(0, ∞)` with strictly convex `u ↦ deriv f (u ^ (1 / (k - 1)))` (or `u ↦ deriv f u⁻¹` for `k = 0`), `f x + f y + f z` is strictly increasing in `x` along continuous curves `0 < x < y x < z x` preserving `x + y + z` and `x ^ k + y ^ k + z ^ k` (or `x * y * z`), forcing global extremizers into equal-variables form.

**Main declarations**

- `Real.strict_lt_threeVar_rpow_curve`: strict increase along three-variable power-sum curves.
- `Real.equalVariables_neg_max`, `Real.equalVariables_neg_min`: global extrema for `k < 0`.
- `Real.equalVariables_zero_max`, `Real.equalVariables_zero_min`: global extrema for `k = 0`.
- `Real.equalVariables_pos_max_of_continuousWithinAt`, `Real.equalVariables_pos_min_of_continuousWithinAt`: global extrema for `0 < k ≠ 1` and `f` right-continuous at `0`.
- `Real.equalVariables_pos_max_of_tendsto_atBot`: global maximum for `0 < k ≠ 1` and `Tendsto f (nhdsWithin 0 (Ioi 0)) atBot`.
- `Real.exists_upper_bound_Ioc_of_convexOn_deriv_rpow`, `Real.not_tendsto_atTop_of_convexOn_deriv_rpow`: upper boundedness near `0⁺` for `0 < k ≠ 1`.
- `Real.equalVariables_pos_quartic_witness`, `Real.equalVariables_pos_neg_inv_atBot_witness`, `Real.equalVariables_zero_neg_inv_witness`, `Real.equalVariables_neg_rpow_witness`: witnesses.

**Sources**: [Bullen, Mitrinović & Vasić 1988](https://doi.org/10.1007/978-94-017-2226-1), *Means and Their Inequalities*; [Niculescu & Persson 2018](https://doi.org/10.1007/978-3-319-78337-6), *Convex Functions and Their Applications*; [Cîrtoaje 2015](https://doi.org/10.37193/cmi.2015.02.11), *On the equal variables method applied to real variables*


### One-Sided Derivatives of Finite Extrema, Supremum Norms, and Span Oscillations

`PaperLib.Analysis.Real.ExtremaDeriv` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Real/ExtremaDeriv.lean) · 20 public theorems · 0 definitions · 789 lines

This module establishes the one-sided differential calculus of absolute value compositions, finite pointwise extrema (the finite Danskin directional derivative formulas), supremum norms `‖u t‖`, and span oscillations `sup' (u t) - inf' (u t)` of differentiable `X → ℝ`-valued curves, together with right-derivative and finite-partition monotonicity/antitonicity gluing criteria on half-open intervals `Set.Ico a b`.

**Main declarations**

- `Real.hasDerivWithinAt_abs_Ioi_of_hasDerivAt`, `Real.hasDerivWithinAt_abs_Iio_of_hasDerivAt`, `Real.abs_derivWithin_abs_Ioi_eq`, `Real.abs_derivWithin_abs_Iio_eq`: exact right-hand and left-hand derivatives of `t ↦ |f t|` at any point where `f` has two-sided derivative `f'`, whose absolute values always equal `|f'|`.
- `Real.hasDerivWithinAt_sup'_Ioi`, `Real.hasDerivWithinAt_sup'_Iio`, `Real.hasDerivWithinAt_inf'_Ioi`, `Real.hasDerivWithinAt_inf'_Iio`: finite-family Danskin one-sided derivative formulas for `Finset.univ.sup'` and `Finset.univ.inf'` over `[Fintype X] [Nonempty X]`.
- `Real.exists_hasDerivWithinAt_norm_pi_of_hasDerivAt`, `Real.abs_deriv_norm_pi_le_of_hasDerivAt`, `Real.exists_hasDerivWithinAt_norm_pi_of_isOpen`: existence and sharp `‖u'‖` upper bounds for the left and right derivatives (and two-sided derivative, when it exists) of `t ↦ ‖u t‖` for curves `u : ℝ → X → ℝ`.
- `Real.exists_hasDerivWithinAt_span_pi_of_hasDerivAt`, `Real.abs_deriv_span_pi_le_of_hasDerivAt`, `Real.exists_hasDerivWithinAt_span_pi_of_isOpen`: existence and sharp span-oscillation bounds `max |dL| |dR| ≤ sup' u' - inf' u'` for the left and right derivatives of `t ↦ Finset.univ.sup' Finset.univ_nonempty (u t) - Finset.univ.inf' Finset.univ_nonempty (u t)`.
- `Real.antitoneOn_Ico_of_hasDerivWithinAt_Ioi_nonpos`, `Real.monotoneOn_Ico_of_hasDerivWithinAt_Ioi_nonneg`, `Real.antitoneOn_Ico_of_finite_partition`, `Real.monotoneOn_Ico_of_finite_partition`: propagation of monotonicity and antitonicity on `Set.Ico a b` from pointwise right-derivative sign bounds and across strictly increasing finite partitions.
- `Real.norm_pi_fin2_tie_sharpness`, `Real.span_pi_fin2_tie_sharpness`: concrete `Fin 2` tie-point witnesses `u t = fun i ↦ if i = 0 then t else -t` attaining exact equality in the supremum-norm and span-oscillation derivative bounds while failing two-sided differentiability at `0`.

**Sources**: [Niculescu & Persson 2018](https://doi.org/10.1007/978-3-319-78337-6), *Convex Functions and Their Applications*; [Bruckner 1994](https://doi.org/10.1090/crmm/005), *Differentiation of Real Functions*; [Danskin 1966](https://doi.org/10.1137/0114053), *The Theory of Max-Min, with Applications*


### Partial Geometric Sums and Generalized Fibonacci Reciprocal Roots

`PaperLib.Analysis.Real.GeomSumRoot` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Real/GeomSumRoot.lean) · 55 public theorems · 2 definitions · 532 lines

Flags: 1 formalization caveat

This module develops the real-analysis theory of the partial geometric sums `Real.geomSum n y = ∑ k ∈ Finset.Icc 1 n, y ^ k` and their unique positive unit-level roots `Real.geomSumRoot n` (for `1 ≤ n`), whose reciprocals `(Real.geomSumRoot n)⁻¹` are the dominant generalized Fibonacci ($n$-bonacci) constants solving `u ^ n = ∑ k ∈ Finset.range n, u ^ k`.

**Main declarations**

- `Real.geomSum`: the partial geometric sum `∑ k ∈ Finset.Icc 1 n, y ^ k`.
- `Real.geomSum_succ_eq_mul`: the multiplicative recurrence `geomSum (n + 1) y = y * (1 + geomSum n y)`.
- `Real.geomSum_eq_div`, `Real.geomSum_sub_one_eq_div`: closed rational expressions for `geomSum n y` and `geomSum n y - 1` when `y ≠ 1`.
- `Real.strictMonoOn_geomSum`, `Real.hasDerivAt_geomSum`: strict monotonicity on `Set.Ici 0` and exact derivative of `geomSum n`.
- `Real.existsUnique_geomSum_eq_one`, `Real.existsUnique_geomSum_eq_one_Ioc`: existence and uniqueness of the unit-level root in `(0, ∞)` and `(1 / 2, 1]`.
- `Real.geomSumRoot`: the canonical positive root of `geomSum n y = 1` for `1 ≤ n` (totalized to `0` at `n = 0`).
- `Real.geomSum_lt_one_iff`, `Real.geomSum_le_one_iff`, `Real.one_lt_geomSum_iff`, `Real.one_le_geomSum_iff`: threshold equivalences comparing `geomSum n y` with `1` on `[0, ∞)`.
- `Real.geomSumRoot_one`, `Real.geomSumRoot_two`, `Real.inv_geomSumRoot_two`: exact values `geomSumRoot 1 = 1`, `geomSumRoot 2 = (√5 - 1) / 2`, and `(geomSumRoot 2)⁻¹ = Real.goldenRatio`.
- `Real.geomSumRoot_strictAnti`, `Real.geomSumRoot_pow_eq`, `Real.geomSumRoot_sub_half_eq`, `Real.tendsto_geomSumRoot_atTop`: strict antitonicity, closed characteristic equation, and exponential convergence to `1 / 2`.
- `Real.inv_geomSumRoot_pow_eq_sum`, `Real.eq_inv_geomSumRoot_iff`, `Real.tendsto_inv_geomSumRoot_atTop`: generalized Fibonacci ($n$-bonacci) reciprocal characterization and convergence to `2`.
- `Real.geomSumRoot_two_mem_Ioo_approx`, `Real.geomSumRoot_three_mem_Ioo_approx`, `Real.one_lt_geomSum_two_three_fourths`: concrete numerical brackets and negative sub-unit witness.

**Sources**: [Borwein & Erdélyi 1995](https://doi.org/10.1007/978-1-4612-0793-1), *Polynomials and Polynomial Inequalities*; [Rahman & Schmeisser 2002](https://doi.org/10.1093/oso/9780198534938.001.0001), *Analytic Theory of Polynomials*; [Akra & Bazzi 1998](https://doi.org/10.1023/a:1018373005182), *On the Solution of Linear Recurrence Equations*; [Roura 2001](https://doi.org/10.1145/375827.375837), *Improved master theorems for divide-and-conquer recurrences*


### Connected Components and Perfect Kernels on Real Intervals

`PaperLib.Analysis.Real.IntervalComponents` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Real/IntervalComponents.lean) · 23 public theorems · 2 definitions · 554 lines

This module develops foundational infrastructure for open interval components of subsets of `ℝ`, measure-theoretic perfect kernels of real sets, and interval-integral agreement on closed subsets of compact intervals:

1. **Maximal bounded open interval components** (`Real.OpenIntervalComponent`): open subintervals `(fst, snd) ⊆ A` with `fst < snd` and `fst, snd ∉ A`, pairwise disjointness (`Real.OpenIntervalComponent.eq_of_not_disjoint`, `Real.OpenIntervalComponent.pairwise_disjoint`), countability (`Real.OpenIntervalComponent.countable`), endpoint bounds (`Real.OpenIntervalComponent.mem_Icc_of_subset`), decomposition of bounded open sets (`Real.OpenIntervalComponent.iUnion_eq`), length summability and cofinite decay (`Real.OpenIntervalComponent.summable_length`, `Real.OpenIntervalComponent.tendsto_length_cofinite_zero`), and closed-interval disjointness when the complement has no isolated interior points (`Real.OpenIntervalComponent.disjoint_Icc_of_no_isolated`).
2. **Measure-theoretic perfect kernels** (`Real.perfectKernel`): the set of points `x ∈ E₀` every open neighborhood of which meets `E₀` in positive Lebesgue measure, together with closedness (`Real.isClosed_perfectKernel`), compactness (`Real.isCompact_perfectKernel`), nullity of the excised set (`Real.volume_sdiff_perfectKernel_eq_zero`), nonemptiness under positive measure (`Real.nonempty_perfectKernel_of_volume_pos`), and absence of isolated points (`Real.no_isolated_points_perfectKernel`).
3. **Interval-integral agreement across complementary components** (`MeasureTheory.intervalIntegral_eq_of_eqOn_of_component_eq`): if `E ⊆ Set.Icc t T` is closed with `t, T ∈ E` and two integrable functions agree pointwise on `E` and in interval integral over every open interval component of `Set.Ioo t T \ E`, then their cumulative interval integrals from `t` agree at every point of `E`.

**Main declarations**

- `Real.OpenIntervalComponent`, `Real.OpenIntervalComponent.eq_of_not_disjoint`, `Real.OpenIntervalComponent.pairwise_disjoint`, `Real.OpenIntervalComponent.countable`, `Real.OpenIntervalComponent.mem_Icc_of_subset`, `Real.OpenIntervalComponent.iUnion_eq`, `Real.OpenIntervalComponent.summable_length`, `Real.OpenIntervalComponent.tendsto_length_cofinite_zero`, `Real.OpenIntervalComponent.disjoint_Icc_of_no_isolated`.
- `Real.perfectKernel`, `Real.perfectKernel_def`, `Real.mem_perfectKernel_iff`, `Real.perfectKernel_subset`, `Real.isClosed_perfectKernel`, `Real.isCompact_perfectKernel`, `Real.volume_sdiff_perfectKernel_eq_zero`, `Real.nonempty_perfectKernel_of_volume_pos`, `Real.no_isolated_points_perfectKernel`.
- `MeasureTheory.intervalIntegral_eq_of_eqOn_of_component_eq`.

**Sources**: [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Cohn 2013](https://doi.org/10.1007/978-1-4614-6956-8), *Measure Theory*; [Guthrie & Nymann 1988](https://doi.org/10.4064/cm-55-2-323-327), *The topological structure of the set of subsums of an infinite series*; [Nitecki 2015](https://doi.org/10.4169/amer.math.monthly.122.9.862), *Cantorvals and Subsum Sets of Null Sequences*


### Lasry–Lions Inf-Sup Envelopes and Hilbert $C^{1,1}$ Regularization

`PaperLib.Analysis.Real.LasryLions` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Real/LasryLions.lean) · 81 public theorems · 6 definitions · 1,003 lines

For `f : X → ℝ` on a pseudometric space `X` and scales `0 < σ ≤ τ`, composing the quadratic inf-envelope `quadInfEnvelope f τ` with the quadratic sup-envelope `quadSupEnvelope · σ` forms the *Lasry–Lions inf-sup envelope* `lasryLionsInfSup f τ σ` and dual *sup-inf envelope* `lasryLionsSupInf f τ σ` (Lasry and Lions, 1986).

**Main declarations**

- `TauCeti.quadInfEnvelope`, `TauCeti.quadSupEnvelope`, `TauCeti.lasryLionsInfSup`, `TauCeti.lasryLionsSupInf`, `TauCeti.bddBelow_penalized`, `TauCeti.bddAbove_penalized`, `TauCeti.bddAbove_lasryLions_inner`: quadratic envelopes and explicit `ciInf`/`ciSup` guards.
- `TauCeti.quadSupEnvelope_eq_neg_quadInfEnvelope_neg`, `TauCeti.lasryLionsSupInf_eq_neg_lasryLionsInfSup_neg`, `TauCeti.toReal_moreauYosida_coe_eq_quadInfEnvelope`, `TauCeti.moreauEnvelope_coe_eq_quadInfEnvelope`, `TauCeti.lasryLions_two_sided_sandwich`, `TauCeti.iInf_lasryLionsInfSup`, `TauCeti.isMinOn_quadInfEnvelope_of_isMinOn`, `TauCeti.isMinOn_lasryLionsInfSup_of_isMinOn`, `TauCeti.le_quadInfEnvelope_of_ball_le`: metric dualities, bridges, ordering, minimizer preservation, and localization.
- `TauCeti.sub_lasryLionsInfSup_le_of_lipschitzWith`, `TauCeti.tendsto_quadInfEnvelope_nhdsGT_zero`, `TauCeti.tendsto_lasryLionsInfSup_nhdsGT_zero`: quantitative `K ^ 2 * τ / 2` Lipschitz rate and pointwise `τ → 0⁺` convergence.
- `TauCeti.lasryLionsPotential`, `TauCeti.lowerSemicontinuous_lasryLionsPotential`, `TauCeti.lasryLionsInfSup_eq_norm_sq_div_sub_moreauEnvelope`, `TauCeti.convexOn_semiconvex_and_semiconcave_lasryLionsInfSup`, `TauCeti.hasGradientAt_lasryLionsInfSup`, `TauCeti.lipschitzWith_gradient_lasryLionsInfSup`, `TauCeti.lipschitzWith_deriv_lasryLionsInfSup`: Hilbert $C^{1,1}$ regularization theorem.
- `Real.cappedAbs`, `Real.not_convexOn_cappedAbs`, `Real.not_differentiableAt_cappedAbs_zero`, `Real.exists_lasryLions_cappedAbs_witness`: non-convex, non-smooth regularization witness.

**Sources**: [Heinonen 2001](https://doi.org/10.1007/978-1-4613-0131-8), *Lectures on Analysis on Metric Spaces*; [Niculescu & Persson 2018](https://doi.org/10.1007/978-3-319-78337-6), *Convex Functions and Their Applications*; [Lasry & Lions 1986](https://doi.org/10.1007/bf02765025), *A remark on regularization in Hilbert spaces*; [Attouch & Aze 1993](https://doi.org/10.1016/s0294-1449(16)30214-1), *Approximation and regularization of arbitrary functions in Hilbert spaces by the Lasry-Lions method*


### Shifted Log-Power Growth Gauges and Superlinear Power-Recurrence Blow-Up

`PaperLib.Analysis.Real.LogPowMul` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Real/LogPowMul.lean) · 81 public theorems · 4 definitions · 1,376 lines

This module develops two complementary analytic tools for critical and subcritical nonlinear wave, Klein–Gordon, and generalized Tricomi lifespan analysis:

1. **Shifted log-power growth gauges (`Real.mulLogPow`, `Real.invMulLogPow`)**: the function `Real.mulLogPow p s = s * (Real.log (2 + s)) ^ p` avoids both the logarithmic singularity at `0` and the sign change at `1` by shifting the argument to `2 + s ≥ 2 > 1` on `[0, ∞)`. For every `p ≥ 0`, `Real.mulLogPow p` is strictly increasing, strictly differentiable on `(-1, ∞)`, and maps `[0, ∞)` onto `[0, ∞)` as an order isomorphism (`Real.mulLogPowOrderIso`), with inverse `Real.invMulLogPow p` satisfying Galois equivalences, strict differentiability on `(0, ∞)`, the global linear bound `invMulLogPow p y ≤ y / (Real.log 2) ^ p`, exponential dominance by `Real.exp (κ * ξ) - 2`, and sharp exponent-scaling crossover at `ξ = Real.log 3`.
2. **Superlinear Kato–Zhou–Takamura power-recurrence blow-up (`Real.geomAffineSeq`)**: the affine-geometric exponent sequence `a₀, p * a₀ + 1, ...` admits closed-form geometric expressions, factor and product upper bounds at `b₀ ∈ {0, 1}`, exact finite and infinite arithmetic-geometric series evaluations, a double-exponential lower bound for sequences satisfying `C₀ * p ^ (-(2 * (n + 1 + k))) * (M n) ^ p ≤ M (n + 1)`, and ready-to-apply blow-up contradiction theorems together with sharpness and small-data non-vacuity witnesses.

**Main declarations**

- `Real.mulLogPow`, `Real.mulLogPow_def`, `Real.mulLogPowOrderIso`: shifted log-power growth function `s * (Real.log (2 + s)) ^ p` and its bundled order isomorphism on `Set.Ici 0` for `0 ≤ p`.
- `Real.hasStrictDerivAt_mulLogPow`, `Real.strictMonoOn_mulLogPow`, `Real.surjOn_mulLogPow`, `Real.tendsto_mulLogPow_atTop`: strict derivative on `(-1, ∞)`, strict monotonicity, surjectivity, and unbounded growth on `[0, ∞)`.
- `Real.invMulLogPow`, `Real.mulLogPow_invMulLogPow`, `Real.invMulLogPow_mulLogPow`, `Real.invMulLogPow_le_iff`, `Real.le_invMulLogPow_iff`: inverse shifted log-power gauge and its left/right inverse and Galois order equivalences on `[0, ∞)`.
- `Real.continuousOn_invMulLogPow`, `Real.tendsto_invMulLogPow_atTop`, `Real.hasStrictDerivAt_invMulLogPow`, `Real.invMulLogPow_le_div_log_two_rpow`: continuity, growth to `+∞`, strict derivative on `(0, ∞)`, and global linear upper bound.
- `Real.invMulLogPow_rpow_le_exp_sub_two`, `Real.eventually_invMulLogPow_rpow_le_exp_sub_two`, `Real.exists_pos_forall_le_invMulLogPow_and_le_exp_sub_two`, `Real.not_exists_le_invMulLogPow_zero_rpow`: quantitative exponential dominance and sharpness of `0 < p` for the unbounded lower bound.
- `Real.invMulLogPow_rpow_log_three`, `Real.invMulLogPow_one_lt_invMulLogPow_rpow`, `Real.invMulLogPow_rpow_lt_invMulLogPow_one`: exact crossover of `invMulLogPow 1 ξ` and `invMulLogPow p (ξ ^ p)` across `ξ = Real.log 3`.
- `Real.geomAffineSeq`, `Real.geomAffineSeq_eq`, `Real.geomAffineSeq_mul_succ_le_rpow`, `Real.hasSum_arith_div_pow`, `Real.sum_range_arith_div_pow_le`: affine-geometric exponent sequence, product bounds for `b₀ ∈ {0, 1}`, and arithmetic-geometric series bounds.
- `Real.exp_mul_rpow_le_of_power_recurrence`, `Real.tendsto_atTop_of_power_recurrence`, `Real.exists_upperBound_of_power_recurrence_lt`: double-exponential power-recurrence lower bound and exact sub-threshold convergence to `0`.
- `Real.false_of_superlinear_geomAffineSeq_bound`, `Real.false_of_superlinear_geomAffineSeq_zero`, `Real.false_of_superlinear_geomAffineSeq_one`, `Real.exists_bound_of_superlinear_geomAffineSeq_zero_small`, `Real.exists_bound_of_superlinear_geomAffineSeq_one_small`: Kato–Zhou–Takamura superlinear blow-up contradiction theorems and small-data non-vacuity witnesses.

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Niculescu & Persson 2018](https://doi.org/10.1007/978-3-319-78337-6), *Convex Functions and Their Applications*; [Eyssidieux, Guedj & Zeriahi 2009](https://doi.org/10.1090/s0894-0347-09-00629-8), *Singular Kähler-Einstein metrics*; [Anderson, Vamanamurthy & Vuorinen 2006](https://doi.org/10.1080/00029890.2006.11920367), *Monotonicity Rules in Calculus*


### The Binary Logarithmic Mean, Partial Derivatives, and Entropy-Weighted Absorption Bounds

`PaperLib.Analysis.Real.LogarithmicMean` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Real/LogarithmicMean.lean) · 84 public theorems · 7 definitions · 1,398 lines

Flags: 3 formalization caveats

This module develops the real-analytic theory of the binary **logarithmic mean** `θ(a, b) = (a - b) / (log a - log b)` (extended continuously by `θ(a, a) = a` on `(0, ∞)` and by `0` outside `(0, ∞) × (0, ∞)`), its first partial derivatives `θ₁(a, b)` and `θ₂(a, b)`, the entropy weight `ζ(x) = x (1 - log x)`, and the ratio-free derivative balance and uniform absorption estimates used in discrete Wasserstein--Fisher entropy-Hessian analysis.

**Main declarations**

- `Real.logarithmicMean`, `Real.logarithmicMeanDeriv₁`, `Real.logarithmicMeanDeriv₂`, `Real.entropyWeight`, `Real.logarithmicMean_mul_sub_log`: canonical definitions on `ℝ` with explicit domain guards against Mathlib totalized defaults (`log 0 = 0`, `log (-x) = log x`), together with `_def`, `@[simp, grind =]`, and quotient identity APIs.
- `Real.logarithmicMean_eq_integral`, `Real.min_le_logarithmicMean`, `Real.logarithmicMean_le_max`, `Real.sqrt_mul_le_logarithmicMean`, `Real.logarithmicMean_le_add_div_two`, `Real.logarithmicMean_mono`: integral representation `∫ t in 0..1, a ^ t * b ^ (1 - t)`, geometric--logarithmic--arithmetic mean sandwich, and joint monotonicity on `[0, ∞) × [0, ∞)`.
- `Real.logarithmicMeanDeriv₁_eq_integral`, `Real.logarithmicMeanDeriv₂_eq_integral`, `Real.contDiffOn_logarithmicMean`, `Real.continuousOn_logarithmicMean`, `Real.continuousOn_logarithmicMeanDeriv₁`, `Real.continuousOn_logarithmicMeanDeriv₂`, `Real.hasFDerivAt_logarithmicMean`, `Real.hasDerivAt_logarithmicMean_left`, `Real.hasDerivAt_logarithmicMean_right`: integral representations of the partial derivatives, `C^∞` smoothness on `(0, ∞) × (0, ∞)`, joint continuity of `θ`, `θ₁`, and `θ₂`, and full Fréchet and partial differentiability across the diagonal `a = b`.
- `Real.logarithmicMean_euler`, `Real.logarithmicMean_le_deriv_linear`, `Real.logarithmicMean_le_linearization`, `Real.concaveOn_logarithmicMean`, `Real.logarithmicMeanDeriv_sub_mul_log`, `Real.logarithmicMeanDeriv_log_identity`: Euler's degree-one homogeneity identity, tangent linearization bounds and joint concavity on `[0, ∞) × [0, ∞)`, and the logarithmic directional derivative identity.
- `Real.logarithmicMean_mul_neg_log_add_le`, `Real.logMeanBalanceBound`, `Real.logarithmicMeanDeriv_balance`, `Real.logMeanAbsorptionFactor`, `Real.entropyWeight_div_logarithmicMeanDeriv_le`, `Real.tendsto_logMeanAbsorption_zero`, `Real.logarithmicMeanDeriv₂_ge_div_sq`, `Real.logarithmicMeanDeriv₂_ge_of_small`: entropy-weighted edge-log control, ratio-free derivative balance `θ₁(a, b) + c θ₂(a, b) ≥ δ(c)`, uniform absorption `ζ(b) / (θ₁(a, b) + a θ₂(a, b)) → 0` as `a ↓ 0` uniformly in `b ∈ (0, 1]`, and the small-endpoint derivative lower bound.
- Concrete witnesses: exact evaluations at `(1, 1)`, `(1, e)`, and `(1, e²)`, strict geometric--logarithmic--arithmetic separation, derivative asymmetry at `(1, e)`, active witnesses for the balance and absorption bounds, sign-change witness for `entropyWeight`, and a zero-boundary witness showing the necessity of the positivity guard.

**Sources**: [Bullen, Mitrinović & Vasić 1988](https://doi.org/10.1007/978-94-017-2226-1), *Means and Their Inequalities*; [Niculescu & Persson 2018](https://doi.org/10.1007/978-3-319-78337-6), *Convex Functions and Their Applications*; [Carlson 1972](https://doi.org/10.1080/00029890.1972.11993095), *The Logarithmic Mean*; [Lin 1974](https://doi.org/10.1080/00029890.1974.11993684), *The Power Mean and the Logarithmic Mean*; [Leach & Sholander 1978](https://doi.org/10.1080/00029890.1978.11994526), *Extended Mean Values*


### Leach--Sholander Mean Comparison Inequalities for the Logarithmic Mean

`PaperLib.Analysis.Real.MeanComparison` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Real/MeanComparison.lean) · 9 public theorems · 0 definitions · 336 lines

This module formalizes the Leach--Sholander (1983) sharp cubic comparison between the weighted geometric--arithmetic mean `a * b * ((a + b) / 2)` (i.e., `G(a, b)² * A(a, b)`) and the cubed binary logarithmic mean `(Real.logarithmicMean a b)³`, together with its application to the transcendental level-set equation `x * exp (-x) = β * exp (-β)`.

**Main declarations**

- `Real.sinh_cube_gt_mul_cosh`: strict hyperbolic comparison `s ^ 3 * cosh s < sinh s ^ 3` for `0 < s`.
- `Real.geomMean_sq_mul_arithMean_lt_logarithmicMean_cube`: strict Leach--Sholander inequality `a * b * ((a + b) / 2) < (logarithmicMean a b) ^ 3` for `0 < a < b`.
- `Real.geomMean_sq_mul_arithMean_le_logarithmicMean_cube`: non-strict Leach--Sholander inequality `a * b * ((a + b) / 2) ≤ (logarithmicMean a b) ^ 3` on `[0, ∞) × [0, ∞)`.
- `Real.geomMean_sq_mul_arithMean_eq_logarithmicMean_cube_iff`: equality characterization `a * b * ((a + b) / 2) = (logarithmicMean a b) ^ 3 ↔ a = b` on `(0, ∞) × (0, ∞)`.
- `Real.mul_exp_neg_eq_imp_quadratic_lt`: for `0 < x < β` with `x * exp (-x) = β * exp (-β)`, deduces `logarithmicMean x β = 1`, `x * β * ((x + β) / 2) < 1`, `x * β ^ 2 + x ^ 2 * β - 2 < 0`, and `β < (-x + √(x ^ 2 + 8 / x)) / 2`.
- `Real.geomMean_sq_mul_arithMean_lt_logarithmicMean_cube_witness`, `Real.geomMean_sq_mul_arithMean_eq_logarithmicMean_cube_witness`, `Real.mul_exp_neg_eq_imp_quadratic_lt_witness`, `Real.geomMean_sq_mul_arithMean_zero_boundary_witness`: concrete separation, equality, level-set, and boundary witnesses.

**Sources**: [Bullen, Mitrinović & Vasić 1988](https://doi.org/10.1007/978-94-017-2226-1), *Means and Their Inequalities*; [Leach & Sholander 1983](https://doi.org/10.1016/0022-247x(83)90280-9), *Extended mean values II*; [Leach & Sholander 1978](https://doi.org/10.1080/00029890.1978.11994526), *Extended Mean Values*; [Carlson 1972](https://doi.org/10.1080/00029890.1972.11993095), *The Logarithmic Mean*


### The Melas Bellman Function, Its Inverse `ω_p`, and the Auxiliary Ratio `α_q`

`PaperLib.Analysis.Real.MelasRoot` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Real/MelasRoot.lean) · 41 public theorems · 3 definitions · 548 lines

Flags: 1 formalization caveat

This module develops the real-analysis theory of the Melas function `Real.melasFunc p z = p * z ^ (p - 1) - (p - 1) * z ^ p`, its canonical inverse branch `Real.melasOmega p : [0, 1] → [1, p / (p - 1)]`, and the auxiliary ratio `Real.melasAlpha q s = melasOmega q s ^ q / s - 1` arising in sharp $L^p$ Bellman-function bounds for the dyadic maximal operator.

**Main declarations**

- `Real.melasFunc`: the Melas function `p * z ^ (p - 1) - (p - 1) * z ^ p`.
- `Real.melasFunc_def`, `Real.melasFunc_one`, `Real.melasFunc_conj`, `Real.hasDerivAt_melasFunc`, `Real.continuousOn_melasFunc_Ici`, `Real.strictMonoOn_melasFunc_Ioc`, `Real.strictAntiOn_melasFunc_Ici`: algebraic evaluations, derivative, continuity, and piecewise monotonicity of `melasFunc`.
- `Real.melasFunc_le_one`, `Real.melasFunc_lt_one_of_ne`, `Real.melasFunc_eq_one_iff`, `Real.melasFunc_mem_Icc`, `Real.existsUnique_melasFunc_eq`: global maximum characterization on `(0, ∞)` and unique solvability of `melasFunc p z = s` on `[1, p / (p - 1)]`.
- `Real.melasOmega`: canonical inverse `ω_p : [0, 1] → [1, p / (p - 1)]` of `melasFunc p` (totalized to `0` off `(1, ∞) × [0, 1]`).
- `Real.melasOmega_def`, `Real.melasOmega_mem_Icc`, `Real.melasOmega_mem_Ico`, `Real.melasOmega_mem_Ioo`, `Real.one_le_melasOmega`, `Real.one_lt_melasOmega`, `Real.melasOmega_le_conj`, `Real.melasOmega_lt_conj`, `Real.melasFunc_melasOmega`, `Real.melasOmega_melasFunc`, `Real.eq_melasOmega_iff`, `Real.melasOmega_one`, `Real.melasOmega_zero`: complete guarded domain, inverse, and endpoint API for `melasOmega`.
- `Real.strictAntiOn_melasOmega`, `Real.continuousOn_melasOmega`, `Real.hasDerivAt_melasOmega`, `Real.melasOmega_two`: strict antitonicity, continuity, exact derivative on `(0, 1)`, and quadratic formula `ω_2(s) = 1 + √(1 - s)`.
- `Real.melasAlpha`, `Real.melasAlpha_def`, `Real.melasAlpha_one`, `Real.melasAlpha_eq_div`, `Real.melasAlpha_pos`, `Real.melasAlpha_nonneg`, `Real.strictAntiOn_melasAlpha`: the auxiliary ratio `α_q(s) = ω_q(s) ^ q / s - 1`, its `H_q`-eliminated rational form, positivity on `(0, 1)`, and strict antitonicity on `(0, 1]`.
- `Real.melasOmega_two_three_fourths`, `Real.melasAlpha_two_three_fourths`, `Real.melasFunc_two_strict_lt_one`, `Real.melasFunc_one_eq_one`: nontrivial rational evaluation witnesses and sharpness at `p = 1`.

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Niculescu & Persson 2018](https://doi.org/10.1007/978-3-319-78337-6), *Convex Functions and Their Applications*; [Melas 2004](https://doi.org/10.1016/j.aim.2004.04.013), *The Bellman functions of dyadic-like maximal operators and related inequalities*


### Open-Interval Right-Limit Monotone L'Hôpital's Rule

`PaperLib.Analysis.Real.MonotoneLHopital` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Real/MonotoneLHopital.lean) · 2 public theorems · 0 definitions · 137 lines

This module extends the compact-interval monotone L'Hôpital theorems in `PaperLib.Analysis.Calculus.MonotoneRatio.LHopital` to open intervals `(α, β)` where the numerator and denominator are only known to be differentiable on `(α, β)` and to converge from the left at `β`: if `Tendsto f (𝓝[<] β) (𝓝 Lf)` and `Tendsto g (𝓝[<] β) (𝓝 Lg)` with `deriv g x ≠ 0` on `(α, β)`, then strict monotonicity (respectively strict antitonicity) of `x ↦ deriv f x / deriv g x` on `(α, β)` implies the same property on `(α, β)` for `x ↦ (f x - Lf) / (g x - Lg)`.

**Main declarations**

- `Real.strictMonoOn_div_sub_tendsto_right`, `Real.strictAntiOn_div_sub_tendsto_right`: open-interval right-limit versions for `x ↦ (f x - Lf) / (g x - Lg)` on `Set.Ioo α β` when `Tendsto f (𝓝[<] β) (𝓝 Lf)` and `Tendsto g (𝓝[<] β) (𝓝 Lg)`.

**Sources**: [Bruckner 1994](https://doi.org/10.1090/crmm/005), *Differentiation of Real Functions*; [Niculescu & Persson 2018](https://doi.org/10.1007/978-3-319-78337-6), *Convex Functions and Their Applications*; [Anderson, Vamanamurthy & Vuorinen 2006](https://doi.org/10.1080/00029890.2006.11920367), *Monotonicity Rules in Calculus*; [Pinelis 2004](https://doi.org/10.1080/00029890.2004.11920156), *L'Hospital Rules for Monotonicity and the Wilker-Anglesio Inequality*; [Anderson, Vamanamurthy & Vuorinen 1993](https://doi.org/10.2140/pjm.1993.160.1), *Inequalities for quasiconformal mappings in space*


### The Nike and Second Nike Theorems for Higher-Order Derivatives

`PaperLib.Analysis.Real.NikeExtrema` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Real/NikeExtrema.lean) · 13 public theorems · 1 definitions · 734 lines

This module establishes the **Nike theorem** of Malešević, Lutovac, and Banjac (2018) and the **Second Nike theorem** of Malešević and Mihailović (2021) for real functions of one variable on an open interval `(a, b)` (with explicit `(0, c)` specializations), together with the monotone gluing lemmas yielding uniqueness of the interior local extremum (Remark 1 of Malešević and Mihailović, 2021) and concrete polynomial non-vacuity and sharpness witnesses under standard Lean axioms.

**Main declarations**

- `Real.lt_of_strictAntiOn_Ioc_of_strictMonoOn_Ico`, `Real.isLocalMin_of_strictAntiOn_Ioc_of_strictMonoOn_Ico`, `Real.eq_of_isLocalExtr_of_strictAntiOn_Ioc_of_strictMonoOn_Ico`, `Real.existsUnique_isLocalExtr_of_strictAntiOn_Ioc_of_strictMonoOn_Ico`, `Real.existsUnique_isLocalExtr_of_continuousOn_Ioo`: monotone gluing criteria showing that a function strictly decreasing on `(a, t]` and strictly increasing on `[t, b)` with `t ∈ (a, b)` has `t` as its strict global minimum and unique local extremum on `(a, b)`.
- `Real.nike_unique_zero_and_min`, `Real.nike_unique_zero_and_min_of_zero`: the Nike theorem for all `m ≥ 2` on `(a, b)` and `(0, c)`.
- `Real.second_nike_unique_zero_and_min`, `Real.second_nike_unique_zero_and_min_of_zero`: the Second Nike theorem for all `m ≥ 2` on `(a, b)` and `(0, c)`.
- `Real.nike_witness_quadratic`, `Real.second_nike_witness_cubic`, `Real.nike_sharpness_order_one`, `Real.second_nike_sharpness_right_deriv`: concrete polynomial non-vacuity and sharpness witnesses verified under standard Lean axioms.

**Sources**: [Bruckner 1994](https://doi.org/10.1090/crmm/005), *Differentiation of Real Functions*; [Niculescu & Persson 2018](https://doi.org/10.1007/978-3-319-78337-6), *Convex Functions and Their Applications*; [Anderson, Vamanamurthy & Vuorinen 2006](https://doi.org/10.1080/00029890.2006.11920367), *Monotonicity Rules in Calculus*; [Pinelis 2004](https://doi.org/10.1080/00029890.2004.11920156), *L'Hospital Rules for Monotonicity and the Wilker-Anglesio Inequality*


### Canonical Non-Terminating Base-`b` Radix Expansions on `(0, 1]`

`PaperLib.Analysis.Real.NonterminatingRadix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Real/NonterminatingRadix.lean) · 20 public theorems · 3 definitions · 325 lines

This module complements `PaperLib.Analysis.Real.RadixExpansion` (which establishes the greedy proper radix bijection between proper base-`b` digit sequences and `Set.Ico (0 : ℝ) 1`) by developing the dual canonical theory of non-terminating (not eventually zero) base-`b` digit expansions on `Set.Ioc (0 : ℝ) 1` for every base `b > 1`. All results are proved under standard Lean axioms.

**Main declarations**

- `Real.sum_ofDigitsTerm_eq_iff`: injectivity of finite base-`b` radix partial sums (`b > 1`).
- `Real.ofDigits_rev_add_ofDigits`, `Real.isTerminatingDigits_rev_iff`, `Real.not_isTerminatingDigits_iff_isProperDigits_rev`: digit-complement duality via `Fin.rev` exchanging proper sequences on `[0, 1)` with non-terminating sequences on `(0, 1]`.
- `Real.nonterminatingDigits`, `Real.nonterminatingDigits_def`, `Real.nonterminatingDigits_apply`: canonical non-terminating base-`b` digit expansion `i ↦ Fin.rev (Real.digits (1 - r) b i)`.
- `Real.ofDigits_mem_Ioc_of_not_isTerminatingDigits`, `Real.not_isTerminatingDigits_nonterminatingDigits`, `Real.ofDigits_nonterminatingDigits`, `Real.nonterminatingDigits_ofDigits`, `Real.eq_of_ofDigits_eq_of_not_isTerminatingDigits`, `Real.existsUnique_ofDigits_not_isTerminatingDigits`, `Real.nonterminatingDigitsEquivIoc`: existence, uniqueness, and canonical bijection between non-terminating base-`b` digit sequences and `Set.Ioc (0 : ℝ) 1`.
- `Real.terminating_base_nonunique`: non-uniqueness witness `(0.1000…)_b = (0.0(b-1)(b-1)…)_b` showing why termination fails to yield unique expansions.
- `Real.nonterminatingTrunc`, `Real.nonterminatingTrunc_def`, `Real.nonterminatingTrunc_apply`: finite partial-sum truncations of canonical non-terminating expansions.
- `Real.nonterminatingDigits_one`, `Real.nonterminatingDigits_half_two`: explicit binary non-vacuity witnesses at `r = 1` and `r = 1 / 2`.

**Sources**: [Devaney 2021](https://doi.org/10.1201/9780429280801), *An Introduction to Chaotic Dynamical Systems*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Rényi 1957](https://doi.org/10.1007/bf02020331), *Representations for real numbers and their ergodic properties*


### Open Intervals, Connected Components, Lebesgue Density, and Darboux Criteria

`PaperLib.Analysis.Real.OpenInterval` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Real/OpenInterval.lean) · 80 public theorems · 6 definitions · 903 lines

This module develops foundational real-analysis infrastructure for nonempty open intervals on `ℝ`:

1. **Open-interval predicate and extended-real endpoint calculus**: `Real.IsOpenInterval` (nonempty, open, order-connected subsets of `ℝ`), extended-real infima and suprema `Real.eInf`, `Real.eSup`, extended-real open intervals `Real.eIoo`, and the exact endpoint identification `I = Real.eIoo (Real.eInf I) (Real.eSup I)`.
2. **Minkowski midpoint and reflection sets**: `Real.midpointSet` and `Real.reflectSet`, their pointwise algebraic descriptions `(2 : ℝ)⁻¹ • (S + T)` and `(2 : ℝ) • M - S`, openness and order-connectedness closure properties for nonempty open intervals, involution and subset duality for point reflections, and exact extended-real endpoint transformation rules.
3. **Open-set component decomposition**: countable pairwise-disjoint open-interval decomposition of arbitrary open subsets of `ℝ` (`Real.isOpen_eq_sUnion_countable_openIntervals`) and the finite-or-countably-infinite indexed form (`Real.exists_indexed_openIntervals_of_isOpen_nonempty`) for nonempty open sets.
4. **Lebesgue density and right-interval positivity**: existence of a Lebesgue density-one point (`Real.exists_density_one_point_of_volume_pos`) and a point `s ∈ A` satisfying `0 < volume (A ∩ Set.Icc s (s + δ))` for all `δ > 0` (`Real.exists_mem_forall_volume_inter_Icc_pos`) for every null-measurable set of positive Lebesgue measure.
5. **Derivative measurability and a.e.-zero rigidity**: almost-everywhere and null measurability of a derivative on an open set (`Real.aemeasurable_of_hasDerivAt_on_isOpen`, `Real.nullMeasurable_of_hasDerivAt_on_isOpen`), and everywhere-vanishing of any everywhere derivative on an open interval that vanishes almost everywhere (`Real.eqOn_zero_of_hasDerivAt_of_ae_eq_zero`).
6. **Strict open-interval Darboux criteria and Hamel basis cardinality**: the open-interval formulation of `Real.IsDarbouxOn` (`Real.isDarbouxOn_iff_Ioo`), global Darboux and nowhere-continuity criteria via images of open intervals, continuum cardinality of every `ℚ`-basis of `ℝ` (`Real.cardinalMk_basis_rat_eq_continuum`), and existence of a Hamel basis of `ℝ` over `ℚ` containing `1` (`Real.exists_hamelBasis_one_mem`).

**Main declarations**

- `Real.IsOpenInterval`, `Real.isOpenInterval_def`, `Real.isOpenInterval_iff`, `Real.IsOpenInterval.nonempty`, `Real.IsOpenInterval.isOpen`, `Real.IsOpenInterval.ordConnected`, `Real.IsOpenInterval.convex`, `Real.isOpenInterval_univ`, `Real.isOpenInterval_Ioo`, `Real.isOpenInterval_Ioi`, `Real.isOpenInterval_Iio`.
- `Real.eInf`, `Real.eSup`, `Real.eIoo`, `Real.mem_eIoo`, `Real.isOpenInterval_eIoo`, `Real.IsOpenInterval.eInf_lt_eSup`, `Real.IsOpenInterval.eq_eIoo`, `Real.eInf_eIoo_of_lt`, `Real.eSup_eIoo_of_lt`, `Real.eInf_lt_coe_of_mem_isOpen`, `Real.coe_lt_eSup_of_mem_isOpen`.
- `Real.midpointSet`, `Real.reflectSet`, `Real.IsOpenInterval.midpointSet`, `Real.isOpenInterval_midpointSet_of_nonempty_ordConnected_right`, `Real.isOpenInterval_midpointSet_of_nonempty_ordConnected_left`, `Real.IsOpenInterval.reflectSet_singleton`, `Real.reflectSet_Icc`.
- `Real.isOpen_eq_sUnion_countable_openIntervals`, `Real.exists_indexed_openIntervals_of_isOpen_nonempty`.
- `Real.exists_density_one_point_of_volume_pos`, `Real.exists_mem_forall_volume_inter_Icc_pos`.
- `Real.eqOn_zero_of_hasDerivAt_of_ae_eq_zero`, `Real.aemeasurable_of_hasDerivAt_on_isOpen`, `Real.nullMeasurable_of_hasDerivAt_on_isOpen`.
- `Real.isDarbouxOn_iff_Ioo`, `Real.isDarbouxOn_of_forall_openInterval_image_univ`, `Real.isDarbouxOn_of_forall_openInterval_Ioo_subset_image`, `Real.not_continuousAt_of_forall_openInterval_Ioo_subset_image`, `Real.not_continuousAt_of_forall_openInterval_image_univ`.
- `Real.cardinalMk_basis_rat_eq_continuum`, `Real.cardinalMk_range_basis_rat_eq_continuum`, `Real.exists_hamelBasis_one_mem`.

**Sources**: [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Bruckner 1994](https://doi.org/10.1090/crmm/005), *Differentiation of Real Functions*; [Anderson, Vamanamurthy & Vuorinen 2006](https://doi.org/10.1080/00029890.2006.11920367), *Monotonicity Rules in Calculus*; [Jurkat 1965](https://doi.org/10.1090/s0002-9939-1965-0179496-8), *On Cauchy’s functional equation*


### Weighted `p`-ary Divide-and-Conquer Recurrences and Periodic Oscillations

`PaperLib.Analysis.Real.ParyRecurrence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Real/ParyRecurrence.lean) · 70 public theorems · 10 definitions · 1,338 lines

Real-analysis resolution of `f n = ∑ j : Fin p, γ j * f ((n + j) / p)` (`n ≥ p`) for any radix `p > 1` and positive weights `γ : Fin p → ℝ` with total weight `A = ∑ j, γ j`.

**Main declarations**

- `Real.paryWeightSum`, `Real.paryLowerSum`, `Real.paryUpperSum`: total and partial weight sums.
- `Real.paryApprox`, `Real.continuousOn_paryApprox`, `Real.strictMonoOn_paryApprox`, `Real.abs_paryApprox_succ_sub_le`, `Real.paryApprox_padic_sum`: piecewise affine iterates `φ_k`.
- `Real.paryPhi`, `Real.continuousOn_paryPhi`, `Real.strictMonoOn_paryPhi`, `Real.paryPhi_piece`, `Real.paryPhi_eq_of_functional_eq`, `Real.paryPhi_eq_paryApprox_of_padic`, `Real.paryPhi_ofDigits`: unique continuous strictly increasing solution `φ` and radix series.
- `Real.IsParyRecurrence`, `Real.HasParyInitialValues`, `Real.paryRealExt`, `Real.paryRealExt_eq_mul_div`: recurrence predicates, `φ`-interpolated extension, and scaling.
- `Real.paryPeriodic`, `Real.continuous_paryPeriodic`, `Real.periodic_paryPeriodic`, `Real.eq_rpow_mul_paryPeriodic`, `Real.paryPeriodic_eq_rpow_mul_paryPhi`, `Real.paryPeriodic_eq_rpow_mul_paryPhi_iff`: `1`-periodic profile `𝒫(t)` and canonical formula.
- `Real.isGreatest_paryPeriodic_Icc`, `Real.isLeast_paryPeriodic_Icc`, `Real.sSup_div_rpow_eq_sSup_paryPeriodic`, `Real.limsup_div_rpow_eq_sSup_paryPeriodic`, `Real.sInf_div_rpow_eq_sInf_paryPeriodic`, `Real.liminf_div_rpow_eq_sInf_paryPeriodic`, `Real.sSup_div_rpow_eq_limsup`, `Real.sInf_div_rpow_eq_liminf`: extrema and limit laws.
- `Real.paryRecurrence_from_two_iff`, `Real.paryPhi_const_one`, `Real.isParyRecurrence_natCast`, `Real.not_paryPeriodic_eq_rpow_mul_paryPhi_witness`: `n ≥ 2` extension and witnesses.

**Sources**: [Devaney 2021](https://doi.org/10.1201/9780429280801), *An Introduction to Chaotic Dynamical Systems*; [Trefethen 2019](https://doi.org/10.1137/1.9781611975949), *Approximation Theory and Approximation Practice, Extended Edition*; [Roura 2001](https://doi.org/10.1145/375827.375837), *Improved master theorems for divide-and-conquer recurrences*; [Akra & Bazzi 1998](https://doi.org/10.1023/a:1018373005182), *On the Solution of Linear Recurrence Equations*


### Pointwise Hölder Regularity, Exponents, and Polynomial Reduction

`PaperLib.Analysis.Real.PointwiseHolder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Real/PointwiseHolder.lean) · 65 public theorems · 4 definitions · 1,181 lines

This module develops local pointwise Hölder regularity for functions `f : ℝ → ℝ` at a basepoint `t₀ : ℝ`, bridging the general polynomial-approximation theory (`MeasureTheory.IsPointwiseHolderAt` and `MeasureTheory.pointwiseHolderExponent` from `PaperLib.Analysis.Holder.Pointwise`) with the centered strict-degree characterization (`MeasureTheory.isPointwiseHolderAt_iff_centered`), the constant-approximation ("simple") sense (`Real.IsSimplePointwiseHolderAt` and `Real.simplePointwiseHolderExponent`), and their `EReal` level sets (`Real.pointwiseHolderLevelSet` and `Real.simplePointwiseHolderLevelSet`).

**Main declarations**

- `MeasureTheory.isPointwiseHolderAt_iff_centered`, `MeasureTheory.pointwiseHolderExponent_le_iff`, `MeasureTheory.pointwiseHolderExponent_eq_top_iff`.
- `Real.IsSimplePointwiseHolderAt`, `Real.isSimplePointwiseHolderAt_def`, `Real.isSimplePointwiseHolderAt_iff`, `Real.IsSimplePointwiseHolderAt.pos`, `Real.simplePointwiseHolderExponent`, `Real.simplePointwiseHolderExponent_def`.
- `Real.pointwiseHolderLevelSet`, `Real.pointwiseHolderLevelSet_def`, `Real.mem_pointwiseHolderLevelSet`, `Real.simplePointwiseHolderLevelSet`, `Real.simplePointwiseHolderLevelSet_def`, `Real.mem_simplePointwiseHolderLevelSet`.
- `Real.IsSimplePointwiseHolderAt.isPointwiseHolderAt`, `Real.simplePointwiseHolderExponent_le_pointwiseHolderExponent`, `MeasureTheory.IsPointwiseHolderAt.isSimplePointwiseHolderAt_of_le_one`, `Real.IsSimplePointwiseHolderAt.mono`, `MeasureTheory.IsPointwiseHolderAt.coeff_zero_eq`, `Real.IsSimplePointwiseHolderAt.continuousAt`.
- `MeasureTheory.pointwiseHolderExponent_eq_top_of_eventually_const`, `Real.simplePointwiseHolderExponent_eq_top_of_eventually_const`, `Real.isSimplePointwiseHolderAt_one_of_hasDerivAt`, `Real.simplePointwiseHolderExponent_eq_one_of_hasDerivAt`, `MeasureTheory.IsPointwiseHolderAt.hasDerivAt_of_one_lt`, `MeasureTheory.differentiableAt_of_one_lt_pointwiseHolderExponent`, `Real.pointwiseHolderExponent_eq_simplePointwiseHolderExponent_of_lt_one`, `Real.pointwiseHolderExponent_eq_simplePointwiseHolderExponent_of_le_one`.
- `MeasureTheory.IsPointwiseHolderAt.tendsto_div_pow_sub_of_coeff_eq_zero`, `MeasureTheory.IsPointwiseHolderAt.isSimplePointwiseHolderAt_of_no_nonzero_limit`, `Real.pointwiseHolderExponent_eq_simplePointwiseHolderExponent_of_no_nonzero_limit`, `Real.pointwiseHolderLevelSet_eq_simplePointwiseHolderLevelSet_of_lt_one`.
- `MeasureTheory.pointwiseHolderExponent_polynomial`, `MeasureTheory.pointwiseHolderExponent_sq`, `Real.simplePointwiseHolderExponent_sq_zero`, `Real.simplePointwiseHolderExponent_sq_one`, `Real.simplePointwiseHolderExponent_sq_of_ne_zero`, `Real.simplePointwiseHolderExponent_abs_rpow_zero`, `MeasureTheory.pointwiseHolderExponent_abs_rpow_three_halves_zero`, `MeasureTheory.pointwiseHolderExponent_indicator_Ici_zero`.

**Sources**: [Bruckner 1994](https://doi.org/10.1090/crmm/005), *Differentiation of Real Functions*; [Evans & Gariepy 2025](https://doi.org/10.1201/9781003583004), *Measure Theory and Fine Properties of Functions*; [Allaart & Kawamura 2012](https://doi.org/10.14321/realanalexch.37.1.0001), *The Takagi Function: a Survey*; [Hardy 1916](https://doi.org/10.1090/s0002-9947-1916-1501044-1), *Weierstrass's Non-Differentiable Function*


### Positive-Part Power Nonlinearities and Critical Lebesgue Remainder Bounds

`PaperLib.Analysis.Real.PosPartTaylor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Real/PosPartTaylor.lean) · 35 public theorems · 4 definitions · 765 lines

This module develops pointwise and $L^p / L^q$ first-order Taylor remainder calculus for the positive-part power nonlinearity `x ↦ (max x 0) ^ m` (`m > 1`), as used in Brezis–Lieb, Bianchi–Egnell, and Figalli–Glaudo quantitative stability analyses of critical semilinear and subelliptic equations.

**Main declarations**

- `Real.posPartRpow`, `Real.posPartRpow_def`, `Real.posPartRpow_of_nonneg`, `Real.posPartRpow_of_neg`, `Real.posPartRpow_nonneg`, `Real.posPartRpow_mul_of_nonneg`, `Real.continuous_posPartRpow`, `Real.hasDerivAt_posPartRpow`.
- `Real.posPartRpowRemainder`, `Real.posPartRpowRemainder_def`, `Real.posPartRpowRemainder_mul`.
- `Real.posPartSubquadConst`, `Real.posPartSubquadConst_pos`, `Real.abs_posPartRpowRemainder_le_of_le_two`, `Real.exists_posPartRpowRemainder_le_of_le_two`.
- `Real.posPartSuperquadConst`, `Real.posPartSuperquadConst_pos`, `Real.abs_posPartRpowRemainder_le_of_two_lt`, `Real.exists_posPartRpowRemainder_le_of_two_lt`.
- `Real.not_exists_posPartRpow_sub_linear_bound_of_ne`, `Real.posPartRpowRemainder_two_one`, `Real.not_exists_posPartRpowRemainder_cube_bound`.
- `Real.criticalSobolevExp_gt_one`, `Real.criticalSobolevExp_le_two_iff`, `Real.two_lt_criticalSobolevExp_iff`, `Real.criticalSobolevExp_add_one`, `Real.criticalSobolevDual_eq`, `Real.criticalSobolevDual_mul`.
- `MeasureTheory.aestronglyMeasurable_posPartRpowRemainder`, `MeasureTheory.eLpNorm_posPartRpowRemainder_le_of_le_two`, `MeasureTheory.memLp_posPartRpowRemainder_of_le_two`, `MeasureTheory.eLpNorm_posPartRpowRemainder_le_of_two_lt`, `MeasureTheory.memLp_posPartRpowRemainder_of_two_lt`.

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Albiac & Kalton 2016](https://doi.org/10.1007/978-3-319-31557-7), *Topics in Banach Space Theory*; [Brézis & Lieb 1983](https://doi.org/10.1090/s0002-9939-1983-0699419-3), *A Relation Between Pointwise Convergence of Functions and Convergence of Functionals*; [Bianchi & Egnell 1991](https://doi.org/10.1016/0022-1236(91)90099-q), *A note on the Sobolev inequality*


### Unimodal Power Series Ratio Monotonicity Criteria

`PaperLib.Analysis.Real.PowerSeriesRatio` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Real/PowerSeriesRatio.lean) · 13 public theorems · 1 definitions · 1,381 lines

Strict monotonicity and strict antitonicity criteria for ratios of real power series `x ↦ (∑' k, a k * x ^ k) / (∑' k, b k * x ^ k)` with positive denominator coefficients `0 < b k` and unimodal coefficient ratios `k ↦ a k / b k` (Ponnusamy–Vuorinen, 1997), complementing the monotone Biernacki–Krzyż criteria in `PaperLib.Analysis.Calculus.MonotoneRatio.PowerSeriesQuotient`:

- `Real.powerSeriesRatioAux`: auxiliary function `(A'(x) / B'(x)) * B(x) - A(x)` whose left limit at `r` governs the global sign of `(A / B)'` on `(0, r)`.
- `Real.exists_tendsto_powerSeriesRatioAux_nhdsLT_of_increasing_decreasing`, `Real.exists_tendsto_powerSeriesRatioAux_nhdsLT_of_decreasing_increasing`: existence of the left limit of `Real.powerSeriesRatioAux` in `EReal` as `x → r⁻`.
- `Real.strictMonoOn_tsum_div_iff_of_unimodal`, `Real.strictMonoOn_tsum_div_iff_eventually_of_unimodal`, `Real.strictMonoOn_tsum_div_of_unimodal`, `Real.strictMonoOn_tsum_div_of_eventually_unimodal`: necessary and sufficient strictly increasing criteria for increasing-then-decreasing coefficient ratios.
- `Real.strictAntiOn_tsum_div_iff_of_unimodal`, `Real.strictAntiOn_tsum_div_iff_eventually_of_unimodal`, `Real.strictAntiOn_tsum_div_of_unimodal`, `Real.strictAntiOn_tsum_div_of_eventually_unimodal`: necessary and sufficient strictly decreasing criteria for decreasing-then-increasing coefficient ratios.

**Public declarations** (extracted from source; the module docstring lists none)

`powerSeriesRatioAux`, `powerSeriesRatioAux_def`, `powerSeriesRatioAux_apply`, `powerSeriesRatioAux_neg_left`, `exists_tendsto_powerSeriesRatioAux_nhdsLT_of_increasing_decreasing`, `exists_tendsto_powerSeriesRatioAux_nhdsLT_of_decreasing_increasing`, `strictMonoOn_tsum_div_of_eventually_unimodal`, `strictMonoOn_tsum_div_of_unimodal`, `strictMonoOn_tsum_div_iff_eventually_of_unimodal`, `strictMonoOn_tsum_div_iff_of_unimodal`, `strictAntiOn_tsum_div_of_eventually_unimodal`, `strictAntiOn_tsum_div_of_unimodal`, `strictAntiOn_tsum_div_iff_eventually_of_unimodal`, `strictAntiOn_tsum_div_iff_of_unimodal`

**Sources**: [Bruckner 1994](https://doi.org/10.1090/crmm/005), *Differentiation of Real Functions*; [Rahman & Schmeisser 2002](https://doi.org/10.1093/oso/9780198534938.001.0001), *Analytic Theory of Polynomials*; [Ponnusamy & Vuorinen 1997](https://doi.org/10.1112/s0025579300012602), *Asymptotic expansions and inequalities for hypergeometric function*; [Yang, Chu & Wang 2015](https://doi.org/10.1016/j.jmaa.2015.03.043), *Monotonicity criterion for the quotient of power series with applications*


### Signed Radix Representations, Rational Truncations, and Cantor Diagonalization

`PaperLib.Analysis.Real.RadixDiagonal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Real/RadixDiagonal.lean) · 55 public theorems · 7 definitions · 733 lines

This module builds on `PaperLib.Analysis.Real.RadixExpansion` to establish the full-line signed base-`b` radix bijection `ℤ × ProperDigits b ≃ ℝ`, full-line Euler–Lagrange periodicity, rational interval digit bracketing, convergent base-`b` rational truncations and the resulting proof that `ℚ` is not a complete metric space, Cantor's `+1 (mod b)` second diagonalization theorem across all bases `b ≥ 3` with sharpness failure at `b = 2`, proper interior `(0, 1)` diagonalization, and concrete bracketing and diagonalization witnesses.

**Main declarations**

- `Real.digits_zero`, `Real.eq_floor_add_ofDigits_digits_fract`, `Real.eq_floor_add_tsum_digits_fract`, `Real.intProdProperDigitsEquiv`, `Real.surjective_int_add_ofDigits`: full-line signed base-`b` radix representation.
- `Real.isEventuallyPeriodicDigits_digits_fract_iff_rat`, `Real.irrational_iff_not_isEventuallyPeriodicDigits_digits_fract`: full-line Euler–Lagrange periodicity criterion for rationality and irrationality.
- `Real.digits_fract_eq_of_bounds_le`, `Real.digits_fract_eq_of_bounds`: identification of greedy fractional base-`b` digits from rational interval bounds.
- `Real.radixTruncRat`, `Real.radixTruncRat_mono`, `Real.radixTruncRat_le`, `Real.sub_radixTruncRat_lt`, `Real.radixTruncRat_eq_of_bounds`, `Real.tendsto_radixTruncRat`, `Real.cauchySeq_radixTruncRat`, `Real.not_tendsto_radixTruncRat_of_irrational`, `Real.not_completeSpace_rat`: base-`b` rational truncations and metric incompleteness of `ℚ`.
- `Real.cantorShiftDigit`, `Real.cantorShiftDigits`, `Real.cantorShiftReal`, `Real.cantorShiftReal_mem_Icc`, `Real.cantorShiftReal_notMem_range`, `Real.exists_cantorShiftReal_two_mem_range_Ico`, `Real.exists_cantorShiftReal_two_mem_range`: Cantor's `+1 (mod b)` second diagonal theorem for all `b ≥ 3` and sharpness counterexample at `b = 2`.
- `Real.cantorInteriorDigits`, `Real.isProperDigits_cantorInteriorDigits`, `Real.cantorInteriorReal`, `Real.cantorInteriorReal_mem_Ioo`, `Real.cantorInteriorReal_notMem_range`, `Real.not_surjective_nat_Ioo_zero_one`, `Real.not_surjective_nat_Icc_zero_one`, `Real.not_surjective_nat_real`: proper interior `(0, 1)` diagonalization and uncountability corollaries.
- `Real.digits_fract_sqrt_two_ten_zero`, `Real.digits_fract_sqrt_two_ten_one`, `Real.digits_fract_sqrt_two_ten_two`, `Real.radixTruncRat_ten_sqrt_two_three`, `Real.cantorShiftReal_const_zero`: explicit bracketing and closed-form diagonal witnesses.

**Sources**: [Devaney 2021](https://doi.org/10.1201/9780429280801), *An Introduction to Chaotic Dynamical Systems*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Rényi 1957](https://doi.org/10.1007/bf02020331), *Representations for real numbers and their ergodic properties*


### Radix Expansions, Bernoulli Shifts, and the Euler–Lagrange Periodicity Theorem

`PaperLib.Analysis.Real.RadixExpansion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Real/RadixExpansion.lean) · 68 public theorems · 8 definitions · 1,000 lines

This module bridges and extends `TauCeti.Analysis.Real.OfDigits` and `Mathlib.Analysis.Real.OfDigits` with the canonical properness theory of base-`b` radix expansions on `[0, 1)`, the conjugacy between the symbolic shift and `x ↦ Int.fract (b * x)`, the complete characterization of dual radix expansions and `b`-adic rationals, the Euler–Lagrange eventual-periodicity criterion for rationality, and explicit binary and arbitrary-base separation witnesses.

**Main declarations**

- `Real.IsProperDigits`, `Real.IsTerminatingDigits`, `Real.IsEventuallyPeriodicDigits`: proper, terminating, and eventually periodic base-`b` digit sequence predicates.
- `Real.ofDigits_eq_zero_iff`, `Real.ofDigits_eq_one_iff`, `Real.ofDigits_lt_one_iff`: boundary characterizations of `Real.ofDigits`.
- `Real.isProperDigits_digits`, `Real.digits_ofDigits_of_isProperDigits`, `Real.digits_ofDigits_eq_self_iff`, `Real.properDigitsEquivIco`: canonical bijection between proper base-`b` digit sequences and `Set.Ico (0 : ℝ) 1`.
- `Real.mul_ofDigits_eq_add_ofDigits_shift`, `Real.ofDigits_shift`, `Real.mul_pow_ofDigits_eq`, `Real.fract_pow_mul_ofDigits`, `Real.digits_add`: Bernoulli shift dynamics and fractional-part conjugacy.
- `Real.ofDigits_eq_ofDigits_iff`, `Real.isTerminatingDigits_digits_iff`, `Real.existsUnique_ofDigits_eq_iff`, `Real.natCard_ofDigits_eq_two`: complete two-representation theorem and `b`-adic rational preimage dichotomy.
- `Real.pow_sub_one_mul_ofDigits_of_periodic`, `Real.ofDigits_eq_div_of_periodic`, `Real.ofDigits_mem_range_ratCast_iff`, `Real.isEventuallyPeriodicDigits_digits_iff_rat`, `Real.irrational_iff_not_isEventuallyPeriodicDigits_digits`: Euler–Lagrange radix periodicity theorem.
- `Real.halfProperDigits`, `Real.halfImproperDigits`, `Real.thirdBinaryDigits`, `Real.powTwoDigits`, `Real.summable_inv_pow_two_pow_add_one`, `Real.ofDigits_powTwoDigits_eq_tsum`, `Real.irrational_ofDigits_powTwoDigits`, `Real.irrational_tsum_inv_pow_two_pow_add_one`: concrete non-vacuity and separation witnesses across binary and arbitrary bases `b > 1`.

**Sources**: [Devaney 2021](https://doi.org/10.1201/9780429280801), *An Introduction to Chaotic Dynamical Systems*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Rényi 1957](https://doi.org/10.1007/bf02020331), *Representations for real numbers and their ergodic properties*


### Radon's Inequality, Titu's Lemma, and the Weighted AM–HM Inequality

`PaperLib.Analysis.Real.Radon` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Real/Radon.lean) · 35 public theorems · 0 definitions · 682 lines

This module develops the finite-sum theory of **Radon's inequality**, its quadratic specialization **Titu's / Engel's lemma** (Sedrakyan's inequality), and the **weighted arithmetic–harmonic mean (AM–HM) inequality**, together with exact equality and strict inequality characterizations and concrete sharpness witnesses on `Fin 2`.

**Main declarations**

- `Real.rpow_sum_div_sum_rpow_le`, `Real.rpow_sum_div_sum_rpow_eq_iff`, `Real.rpow_sum_div_sum_rpow_lt_iff`: Radon's inequality for `p > 0`, proportionality equality characterization, and strict inequality characterization.
- `Real.rpow_sum_le_sum_rpow_mul_sum_rpow_div`, `Real.rpow_sum_eq_sum_rpow_mul_sum_rpow_div_iff`: denominator-cleared Radon's inequality and equality characterization.
- `Real.rpow_sum_div_sum_rpow_sub_one_le`, `Real.rpow_sum_div_sum_rpow_sub_one_eq_iff`: `q > 1` exponent form of Radon's inequality and equality condition.
- `Real.pow_sum_div_sum_pow_le`, `Real.pow_sum_div_sum_pow_eq_iff`: natural-exponent Radon's inequality for `0 < n` without `rpow` casts.
- `Real.sum_sq_div_sub_sq_sum_div`, `Real.sq_sum_div_sum_le_sum_sq_div`, `Real.sq_sum_div_sum_eq_sum_sq_div_iff`, `Real.sq_sum_div_sum_lt_sum_sq_div_iff`, `Real.sq_sum_le_sum_mul_sum_sq_div`, `Real.sq_sum_eq_sum_mul_sum_sq_div_iff`: exact variance remainder identity, Titu's / Engel's lemma for arbitrary signed numerators, and denominator-cleared forms with equality characterizations.
- `Real.sum_sq_le_sum_mul_mul_sum_div`, `Real.sum_sq_eq_sum_mul_mul_sum_div_iff`, `Real.sum_sq_eq_sum_mul_mul_sum_div_iff_of_pos`: denominator-cleared weighted AM–HM inequality and equality characterizations for nonnegative and strictly positive weights.
- `Real.weightedHarmonicMean_le_weightedArithmeticMean`, `Real.weightedHarmonicMean_eq_weightedArithmeticMean_iff`, `Real.weightedHarmonicMean_lt_weightedArithmeticMean_iff`, `Real.weightedHarmonicMean_eq_weightedArithmeticMean_iff_of_pos`, `Real.weightedHarmonicMean_lt_weightedArithmeticMean_iff_of_pos`: quotient-form weighted AM–HM inequality, equality characterizations (general nonnegative and positive-weight), and strict inequality characterizations.
- `Real.inv_sum_div_le_sum_mul_of_sum_eq_one`, `Real.inv_sum_div_eq_sum_mul_iff_of_sum_eq_one`, `Real.harmonicMean_le_arithmeticMean`, `Real.card_sq_le_sum_mul_sum_inv`, `Real.harmonicMean_eq_arithmeticMean_iff`, `Real.card_sq_eq_sum_mul_sum_inv_iff`: probability-simplex and unweighted AM–HM specializations.
- `Real.radon_fin_two_strict_witness`, `Real.radon_fin_two_eq_witness`, `Real.weighted_am_hm_zero_weight_witness`, `Real.weighted_am_hm_neg_counterexample`, `Real.radon_fin_two_neg_x_counterexample`, `Real.titu_fin_two_neg_a_counterexample`: concrete `Fin 2` strict-inequality, non-constant equality, zero-weight sharpness, and negative-term counterexample witnesses.

**Sources**: [Bullen, Mitrinović & Vasić 1988](https://doi.org/10.1007/978-94-017-2226-1), *Means and Their Inequalities*; [Niculescu & Persson 2018](https://doi.org/10.1007/978-3-319-78337-6), *Convex Functions and Their Applications*; [Stolarsky 1980](https://doi.org/10.1080/00029890.1980.11995086), *The Power and Generalized Logarithmic Means*; [Pearce, Pečarić & Šimić 1998](https://doi.org/10.1006/jmaa.1997.5822), *Stolarsky Means and Hadamard's Inequality*


### The Stolarsky Mean, Ratio-Integral Monotonicity, and Sharp Mean Comparisons

`PaperLib.Analysis.Real.StolarskyMean` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Real/StolarskyMean.lean) · 39 public theorems · 2 definitions · 667 lines

Flags: 1 formalization caveat

This module develops the real-analytic theory of the **Stolarsky power-difference mean** `S_γ(a, b) = ((γ - 1) / γ) * ((a ^ γ - b ^ γ) / (a ^ (γ - 1) - b ^ (γ - 1)))` for `γ > 1` on `[0, ∞) × [0, ∞)` (extended continuously by `a` on the diagonal `a = b` and by `0` outside `[0, ∞) × [0, ∞) × (1, ∞)`), together with the power-ratio integral representation `R_t(a, b) = (∫ x in a..b, x ^ (t + 1)) / (∫ x in a..b, x ^ t)` on `0 < a < b`.

**Main declarations**

- `Real.stolarskyDiffMean`, `Real.stolarskyRatioIntegral`: canonical definitions on `ℝ` with explicit domain guards, together with `Real.stolarskyDiffMean_def`, `Real.stolarskyRatioIntegral_def`, `@[simp, grind =]` boundary/diagonal rules (`Real.stolarskyDiffMean_self`, `Real.stolarskyDiffMean_of_neg_left`, `Real.stolarskyDiffMean_of_neg_right`, `Real.stolarskyDiffMean_of_le_one`, `Real.stolarskyDiffMean_zero_left`, `Real.stolarskyDiffMean_zero_right`), and algebraic/order API (`Real.stolarskyDiffMean_of_ne`, `Real.stolarskyDiffMean_comm`, `Real.stolarskyDiffMean_nonneg`, `Real.stolarskyDiffMean_pos_iff`, `Real.stolarskyDiffMean_pos`, `Real.stolarskyDiffMean_two`, `Real.stolarskyDiffMean_smul`, `Real.stolarskyDiffMean_mul_sub_rpow`, `Real.min_le_stolarskyDiffMean`, `Real.stolarskyDiffMean_le_max`).
- `Real.stolarskyRatioIntegral_zero`, `Real.stolarskyRatioIntegral_neg_one`, `Real.stolarskyRatioIntegral_eq_stolarskyDiffMean`, `Real.lt_stolarskyRatioIntegral`, `Real.stolarskyRatioIntegral_lt`, `Real.strictMono_stolarskyRatioIntegral`: identification of `R_0`, `R_{-1}`, and `R_{γ - 2}` with the arithmetic, logarithmic, and Stolarsky means, endpoint enclosure, and strict monotonicity of `t ↦ R_t(a, b)` via the symmetrized double integral of `(x - y) * (x ^ t₂ * y ^ t₁ - x ^ t₁ * y ^ t₂)` over `(Set.Ioc a b) ×ˢ (Set.Ioc a b)`.
- `Real.stolarskyDiffMean_le_arithMean`, `Real.stolarskyDiffMean_lt_arithMean`, `Real.arithMean_lt_stolarskyDiffMean`, `Real.arithMean_le_stolarskyDiffMean`, `Real.logarithmicMean_le_stolarskyDiffMean`, `Real.logarithmicMean_lt_stolarskyDiffMean`, `Real.stolarskyDiffMean_lt_stolarskyDiffMean`, `Real.stolarskyDiffMean_le_stolarskyDiffMean`: sharp global and strict comparison theorems across the logarithmic, Stolarsky, and arithmetic means.
- Concrete witnesses: `Real.stolarskyDiffMean_three_halves_one_four`, `Real.stolarskyDiffMean_three_halves_one_four_lt`, `Real.stolarskyDiffMean_three_one_two`, `Real.arithMean_lt_stolarskyDiffMean_three_one_two`, `Real.stolarskyDiffMean_domain_guard_witness`.

**Sources**: [Bullen, Mitrinović & Vasić 1988](https://doi.org/10.1007/978-94-017-2226-1), *Means and Their Inequalities*; [Stolarsky 1975](https://doi.org/10.1080/0025570x.1975.11976447), *Generalizations of the Logarithmic Mean*; [Stolarsky 1980](https://doi.org/10.1080/00029890.1980.11995086), *The Power and Generalized Logarithmic Means*; [Pearce, Pečarić & Šimić 1998](https://doi.org/10.1006/jmaa.1997.5822), *Stolarsky Means and Hadamard's Inequality*


### Stratified Function Families and Minimax Approximation

`PaperLib.Analysis.Real.StratifiedMinimax` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Real/StratifiedMinimax.lean) · 11 public theorems · 3 definitions · 875 lines

This module develops the real-analysis theory of increasingly and decreasingly stratified families of functions `φ : ℝ → ℝ → ℝ` on parameter sets `P` and spatial domains `S`, together with the repaired Malešević–Mihailović (2021) minimax existence, uniqueness, and optimality theorems.

**Main declarations**

- `Real.IsIncreasinglyStratified`, `Real.IsDecreasinglyStratified`, `Real.isIncreasinglyStratified_def`, `Real.isIncreasinglyStratified_iff`, `Real.isDecreasinglyStratified_def`, `Real.isDecreasinglyStratified_iff`: predicates for strictly increasing and strictly decreasing parameter stratification with definitional and equivalence characterizations.
- `Real.isDecreasinglyStratified_Icc_iff_increasinglyStratified`: parameter-reflection symmetry `q ↦ c + d - q` between decreasingly and increasingly stratified families on `Set.Icc c d`.
- `Real.existsUnique_minimax_of_increasinglyStratified`, `Real.existsUnique_minimax_of_decreasinglyStratified`: repaired Malešević–Mihailović existence, uniqueness on `Set.Ioo c d`, equioscillation sign and bound properties, and global `Set.Ioi 0` minimax optimality.
- `Real.minimax_iInf_iSup_ennreal_of_increasinglyStratified`, `Real.minimax_iInf_iSup_ennreal_of_decreasinglyStratified`: unrestricted `ENNReal` `⨅ ⨆` minimax identities without external `BddAbove` assumptions.
- `Real.minimax_sInf_sSup_of_increasinglyStratified`, `Real.minimax_sInf_sSup_of_decreasinglyStratified`: real `sInf`/`sSup` minimax identities under explicit `BddAbove` hypotheses on `Set.Ioi 0`.

**Sources**: [Trefethen 2019](https://doi.org/10.1137/1.9781611975949), *Approximation Theory and Approximation Practice, Extended Edition*; [Niculescu & Persson 2018](https://doi.org/10.1007/978-3-319-78337-6), *Convex Functions and Their Applications*; [Danskin 1966](https://doi.org/10.1137/0114053), *The Theory of Max-Min, with Applications*; [Anderson, Vamanamurthy & Vuorinen 2006](https://doi.org/10.1080/00029890.2006.11920367), *Monotonicity Rules in Calculus*


### Subsum Density, Limit Comparison, and Odd Prime Reciprocals

`PaperLib.Analysis.Real.SubsumDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Real/SubsumDensity.lean) · 31 public theorems · 1 definitions · 659 lines

This module develops reusable real-analytic, topological, and prime-enumeration tools centered on the Kakeya–Hornich / Nitecki subsum density theorem and its multiplicative subproduct counterpart:

1. **Topological closure preservation** (`Continuous.closure_image_eq_of_closure_eq`, `ContinuousOn.closure_image_eq_of_closure_eq`): if two sets `A, B ⊆ X` have the same closure, then their images under a continuous map (or a map continuous on a set containing both `A` and `B`) have the same closure in the codomain.
2. **Limit comparison test for positive series** (`Real.summable_of_tendsto_div_nonneg`, `Real.summable_iff_of_tendsto_div_pos`, `Real.tendsto_log_one_div_div_one_sub`, `Real.summable_log_one_div_iff_one_sub`): if `x k / y k → L > 0` for strictly positive sequences `x, y : ℕ → ℝ`, then `Summable x ↔ Summable y`; in particular, for `a : ℕ → ℝ` with `0 < a k < 1` and `a k → 1`, `Summable (fun k ↦ Real.log (1 / a k)) ↔ Summable (1 - a ·)`.
3. **Subsum and subproduct density** (`Real.exists_nonempty_finset_sum_Ioo`, `Real.closure_finset_sum_eq_Ici_of_tendsto_zero_of_not_summable`, `Real.closure_all_finset_sum_eq_Ici_of_tendsto_zero_of_not_summable`, `Real.closure_range_finset_sum_eq_Ici_of_tendsto_zero_of_not_summable`, `Real.closure_finset_prod_eq_Icc_of_tendsto_one_of_not_summable_neg_log`, `Real.closure_finset_prod_eq_Icc_of_tendsto_one_of_not_summable_one_sub`, `Real.closure_range_finset_prod_eq_Icc_of_tendsto_one_of_not_summable_neg_log`): if `x : ℕ → ℝ` is nonnegative, tends to `0`, and is not summable, then its nonempty finite subsums are dense in `Set.Ici (0 : ℝ)` (and likewise for arbitrary finite subsums). Applying `Real.exp` and `y ↦ 1 / y` via closure preservation yields density of nonempty finite subproducts in `Set.Icc (0 : ℝ) 1` whenever `0 < a k < 1`, `a k → 1`, and `¬ Summable (fun k ↦ Real.log (1 / a k))`.
4. **Odd primes enumeration and divergence of odd prime reciprocals** (`Nat.oddPrime` and its full API, `Nat.not_summable_one_div_oddPrime`, `Nat.not_summable_one_div_oddPrime_add_const`, `Nat.not_summable_one_div_oddPrime_succ`): `Nat.oddPrime k` enumerates `{p : ℕ | p.Prime ∧ p ≠ 2}` strictly monotonically starting at `3`, and its shifted reciprocal series diverge by reduction to `Nat.Primes.not_summable_one_div` and limit comparison.
5. **Concrete witnesses** (`Real.closure_finset_sum_harmonic_eq_Ici`, `Real.closure_finset_sum_one_div_oddPrime_eq_Ici`, `Real.closure_finset_prod_oddPrime_div_succ_eq_Icc`, `Real.not_closure_finset_sum_half_pow_eq_Ici`, `Real.not_closure_finset_sum_const_one_eq_Ici`): positive additive and multiplicative density witnesses alongside negative sharpness counterexamples showing both `¬ Summable x` and `Tendsto x atTop (𝓝 0)` are essential.

**Main declarations**

- `Continuous.closure_image_eq_of_closure_eq`, `ContinuousOn.closure_image_eq_of_closure_eq`: preservation of equal closures under continuous and `ContinuousOn` maps.
- `Real.summable_of_tendsto_div_nonneg`, `Real.summable_iff_of_tendsto_div_pos`: limit comparison tests for nonnegative and strictly positive real series.
- `Real.tendsto_log_one_div_div_one_sub`, `Real.summable_log_one_div_iff_one_sub`: asymptotic equivalence between `Real.log (1 / a k)` and `1 - a k` as `a k → 1⁻`.
- `Real.exists_nonempty_finset_sum_Ioo`, `Real.closure_finset_sum_eq_Ici_of_tendsto_zero_of_not_summable`, `Real.closure_all_finset_sum_eq_Ici_of_tendsto_zero_of_not_summable`, `Real.closure_range_finset_sum_eq_Ici_of_tendsto_zero_of_not_summable`: Kakeya–Hornich / Nitecki additive subsum density theorems on `Set.Ici (0 : ℝ)`.
- `Real.closure_finset_prod_eq_Icc_of_tendsto_one_of_not_summable_neg_log`, `Real.closure_finset_prod_eq_Icc_of_tendsto_one_of_not_summable_one_sub`, `Real.closure_range_finset_prod_eq_Icc_of_tendsto_one_of_not_summable_neg_log`: multiplicative subproduct density theorems on `Set.Icc (0 : ℝ) 1`.
- `Nat.oddPrime`, `Nat.oddPrime_def`, `Nat.oddPrime_prime`, `Nat.oddPrime_ne_two`, `Nat.three_le_oddPrime`, `Nat.strictMono_oddPrime`, `Nat.oddPrime_injective`, `Nat.range_oddPrime`, `Nat.oddPrime_zero`, `Nat.tendsto_oddPrime_atTop`, `Nat.oddPrime_eq_nth_prime_succ`: enumeration of the odd primes and its order/limit API.
- `Nat.not_summable_one_div_oddPrime`, `Nat.not_summable_one_div_oddPrime_add_const`, `Nat.not_summable_one_div_oddPrime_succ`: divergence of odd-prime and shifted odd-prime reciprocal series.
- `Real.closure_finset_sum_harmonic_eq_Ici`, `Real.closure_finset_sum_one_div_oddPrime_eq_Ici`, `Real.closure_finset_prod_oddPrime_div_succ_eq_Icc`, `Real.not_closure_finset_sum_half_pow_eq_Ici`, `Real.not_closure_finset_sum_const_one_eq_Ici`: concrete positive and sharpness witnesses.

**Sources**: [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Devaney 2021](https://doi.org/10.1201/9780429280801), *An Introduction to Chaotic Dynamical Systems*; [Nitecki 2015](https://doi.org/10.4169/amer.math.monthly.122.9.862), *Cantorvals and Subsum Sets of Null Sequences*; [Guthrie & Nymann 1988](https://doi.org/10.4064/cm-55-2-323-327), *The topological structure of the set of subsums of an infinite series*


### Symmetric Cubic Extrema for Fixed Sum and Product (Barbara 2005)

`PaperLib.Analysis.Real.SymmetricCubicExtremum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Real/SymmetricCubicExtremum.lean) · 25 public theorems · 2 definitions · 630 lines

Flags: 2 formalization caveats

This module develops elementary symmetric three-variable inequalities and Barbara's (2005) sharp bounds on `x * y + y * z + z * x` under prescribed positive sum `x + y + z = S` and product `x * y * z = P` with `P < S ^ 3 / 27`.

**Main declarations**

- `Real.mul_three_le_add_cube_div_twentySeven`, `Real.mul_three_eq_add_cube_div_twentySeven_iff`, `Real.mul_three_lt_add_cube_div_twentySeven`: elementary three-variable AM–GM inequality and strict inequality off the diagonal.
- `Real.strictMonoOn_sub_cube_Icc_zero_two_thirds`, `Real.strictAntiOn_sub_cube_Ici_two_thirds`: exact monotonicity regimes of `t ↦ t ^ 2 - t ^ 3`.
- `Real.existsUnique_sub_cube_eq_Ioo_zero_two_thirds`, `Real.existsUnique_sub_cube_eq_Ioo_two_thirds_one`: existence and uniqueness of the two interior roots `α ∈ (0, 2 / 3)` and `β ∈ (2 / 3, 1)` of `t ^ 2 - t ^ 3 = k` for `k ∈ (0, 4 / 27)`.
- `Real.barbaraLowerRoot`, `Real.barbaraUpperRoot`: canonical root definitions guarded outside `(0, 4 / 27)`, with `_spec`, `_mem_Ioo`, and `_eq` characterization lemmas.
- `Real.sum_mul_pair_mem_Icc_barbara`, `Real.sum_mul_pair_eq_lower_iff_barbara`, `Real.sum_mul_pair_eq_upper_iff_barbara`: Barbara's sharp two-sided bounds on `x * y + y * z + z * x` and exact permutation characterization of both extrema.
- `Real.barbara_lower_triplet`, `Real.barbara_upper_triplet`, `Real.barbara_strict_gap_witness`: canonical extremal triples and strict separation witness.

**Sources**: [Bullen, Mitrinović & Vasić 1988](https://doi.org/10.1007/978-94-017-2226-1), *Means and Their Inequalities*; [Borwein & Erdélyi 1995](https://doi.org/10.1007/978-1-4612-0793-1), *Polynomials and Polynomial Inequalities*; [Nickalls 2006](https://doi.org/10.1017/s0025557200179598), *Viète, Descartes and the cubic equation*; [Stolarsky 1980](https://doi.org/10.1080/00029890.1980.11995086), *The Power and Generalized Logarithmic Means*


### Continuous-Threshold Nonlinear Decay and Optimal Power Balancing

`PaperLib.Analysis.Real.ThresholdDecay` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Real/ThresholdDecay.lean) · 11 public theorems · 0 definitions · 515 lines

This module formalizes the continuous-threshold De Giorgi / Eyssidieux–Guedj–Zeriahi nonlinear decay lemma together with two-term real power balancing.

**Main declarations**

- `Real.eq_zero_of_mul_le_rpow_step_Ioc`: bounded-step continuous-threshold nonlinear decay on `Set.Ici 0` for `t ∈ Set.Ioc 0 t_max` with `2 * B * f 0 ^ β ≤ t_max`.
- `Real.eq_zero_of_mul_le_rpow_step`: Eyssidieux–Guedj–Zeriahi / De Giorgi continuous-threshold nonlinear decay on `Set.Ici 0`.
- `Real.eq_zero_of_mul_le_rpow_step_from_Ioc`, `Real.eq_zero_of_mul_le_rpow_step_from`: shifted bounded-step and unrestricted threshold decay on `Set.Ici s₀`.
- `Real.eq_zero_of_rpow_mul_le_rpow_step`: Stampacchia general-exponent threshold decay under `t ^ α * f (s + t) ≤ B * f s ^ γ` with `0 < α` and `1 < γ`.
- `Real.rpow_balance_eq`, `Real.le_of_forall_pos_add_rpow_le`: optimal two-term power balancing for `ε + C * ε ^ (-p) * I ^ q` (handling `I = 0` cleanly).
- `Real.rpow_balance_lower_bound`, `Real.rpow_balance_min_eq`: sharp weighted AM–GM lower bound and exact attainment confirming optimality of the exponent `q / (1 + p)`.
- `Real.not_eq_zero_of_mul_le_step_exp`, `Real.thresholdDecay_linear_cutoff_sharp`: sharpness counterexample at `β = 0` and active non-vacuity / sharp-constant witness at `β = 1`.

**Sources**: [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Eyssidieux, Guedj & Zeriahi 2009](https://doi.org/10.1090/s0894-0347-09-00629-8), *Singular Kähler-Einstein metrics*


### Viète's Trigonometric Formula for Three-Real-Root Cubics

`PaperLib.Analysis.Real.VieteCubic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Real/VieteCubic.lean) · 88 public theorems · 5 definitions · 999 lines

In the three-real-root regime (`p < 0` and `0 ≤ Δ = -(4 * p ^ 3 + 27 * q ^ 2)`), known classically as the *casus irreducibilis* when `0 < Δ`, solving `x ^ 3 + p * x + q = 0` by radicals over `ℝ` requires passing through complex cube roots. **Viète's trigonometric formula** expresses all three real roots directly over `ℝ` via `Real.arccos` and `Real.cos` using the triple-angle identity `cos (3 * φ) = 4 * cos φ ^ 3 - 3 * cos φ`.

**Main declarations**

- `Real.vieteAngle`, `Real.vieteRoot`, `Real.vieteRoot_add_three`, `Real.vieteRoot_mod_three`, `Real.vieteRoot_zero_add_one_add_two`, `Real.vieteRoot_mul_sum`: Viète angle, trigonometric root family, periodicity, and symmetric trace/quadratic identities.
- `Real.one_sub_vieteCosArg_sq`, `Real.vieteCosArg_mem_Icc_iff`, `Real.cos_vieteAngle`, `Real.vieteAngle_mem_Ioo_iff`: cosine-argument bounds and discriminant equivalences.
- `Real.depressedCubic_vieteRoot`, `Real.vieteRoot_mul_prod`, `Real.depressedCubic_eq_prod_vieteRoot`, `Real.depressedCubic_eq_zero_iff_vieteRoot`: root verification, triple product, linear factorization, and root characterization.
- `Real.vieteRoot_bounds`, `Real.vieteRoot_one_lt_two`, `Real.vieteRoot_two_lt_zero`, `Real.vieteRoot_of_discriminant_eq_zero_of_pos`, `Real.vieteRoot_of_discriminant_eq_zero_of_neg`: localization, strict ordering in `0 < Δ`, and double-root collapse at `Δ = 0`.
- `Real.monicQuadCubic`, `Real.vieteShiftAngle`, `Real.vieteShiftRoot`, `Real.monicQuadCubic_sub_div_three`, `Real.depressedCubicDiscriminant_monicQuadCubic`, `Real.monicQuadCubic_eq_sq_mul_add`, `Real.strictAntiOn_monicQuadCubic_Icc`, `Real.strictMonoOn_monicQuadCubic_Ici`: quadratic-term cubic, shift, discriminant, monotonicity.
- `Real.vieteShiftAngle_eq_vieteAngle`, `Real.vieteShiftRoot_eq_sub`, `Real.monicQuadCubic_vieteShiftRoot`, `Real.existsUnique_monicQuadCubic_eq_zero_Ioo`, `Real.existsUnique_monicQuadCubic_eq_zero_Ioi`, `Real.monicQuadCubic_eq_zero_iff_of_nonneg_of_critical`, `Real.exists_nonneg_monicQuadCubic_eq_zero_iff`: shifted root selection, uniqueness, and collapse.
- `Real.vieteRoot_neg_three_zero`, `Real.depressedCubic_neg_three_one_vieteRoots`, `Real.vieteShiftRoot_neg_three_two`, `Real.vieteShiftRoot_neg_three_four`, `Real.monicQuadCubic_neg_three_five_no_nonneg_root`: non-vacuity and sharpness witnesses.

**Sources**: [Borwein & Erdélyi 1995](https://doi.org/10.1007/978-1-4612-0793-1), *Polynomials and Polynomial Inequalities*; [Rahman & Schmeisser 2002](https://doi.org/10.1093/oso/9780198534938.001.0001), *Analytic Theory of Polynomials*; [Nickalls 2006](https://doi.org/10.1017/s0025557200179598), *Viète, Descartes and the cubic equation*


### Classical Weierstrass Cosine Function, Hölder Regularity, and Nowhere Differentiability

`PaperLib.Analysis.Real.WeierstrassFunction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Real/WeierstrassFunction.lean) · 22 public theorems · 2 definitions · 867 lines

This module develops the classical Weierstrass cosine series $$W_{\lambda, b}(x) = \sum_{k=0}^{\infty} \lambda^k \cos(2\pi b^k x)$$ for parameters $\lambda \in \mathbb{R}$ and $b \in \mathbb{N}$, together with its partial sums, uniform convergence, continuity, boundedness, periodicity, exact Hölder exponent $\gamma = -\log \lambda / \log b$, Hausdorff dimension upper bound $2 + \log \lambda / \log b$ for the graph over $[0, 1]$, and Weierstrass's 1872 nowhere-differentiability theorem for odd frequencies satisfying $\lambda b > 1 + 3\pi / 2$.

**Main declarations**

- `Real.weierstrassCos`, `Real.weierstrassCosPartial`: the Weierstrass cosine function and its finite partial sums, with `Real.weierstrassCos_def`, `Real.weierstrassCos_apply`, `Real.weierstrassCosPartial_def`, and `Real.weierstrassCosPartial_apply`.
- `Real.summable_weierstrassCos`, `Real.tendstoUniformly_weierstrassCosPartial`, `Real.continuous_weierstrassCos`, `Real.abs_weierstrassCos_le`: termwise summability, uniform convergence of partial sums, global continuity, and uniform bound `(1 - |lam|)⁻¹` for `|lam| < 1`.
- `Real.weierstrassCos_neg`, `Real.weierstrassCos_add_one`, `Real.weierstrassCos_periodic`, `Real.weierstrassCos_add_half_of_odd`: evenness, unit periodicity, and half-period antiperiodicity for odd `b`.
- `Real.holderWith_weierstrassCos`, `Real.hausdorffMeasure_graph_weierstrassCos_lt_top`, `Real.dimH_graph_weierstrassCos_le`: global Hölder continuity with exponent `-Real.log lam / Real.log b` and upper bound `2 + Real.log lam / Real.log b < 2` on the Hausdorff dimension of the graph over `[0, 1]` when `2 ≤ b`, `b⁻¹ < lam`, and `lam < 1`.
- `Real.not_differentiableAt_weierstrassCos`: nowhere differentiability of `weierstrassCos lam b` when `Odd b`, `0 < lam`, `lam < 1`, and `1 + 3 * Real.pi / 2 < lam * b`.

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Bruckner 1994](https://doi.org/10.1090/crmm/005), *Differentiation of Real Functions*; [Hardy 1916](https://doi.org/10.1090/s0002-9947-1916-1501044-1), *Weierstrass's Non-Differentiable Function*; [Allaart & Kawamura 2012](https://doi.org/10.14321/realanalexch.37.1.0001), *The Takagi Function: a Survey*


