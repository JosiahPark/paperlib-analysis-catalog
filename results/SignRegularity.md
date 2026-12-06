# Sign Regularity

Area `PaperLib.Analysis.SignRegularity` of DeepMind's PaperLib: 15 modules, 758 public theorems, 65 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 99 | Sign-Regular and Strictly Sign-Regular Matrices |
| `CrossingInequalities` | 49 | Crossing Inequalities and Power-Polynomial Sign Patterns |
| `CyclicSignVariations` | 50 | Cyclic Sign Variations and Cyclic Forward Differences |
| `CyclicUnimodal` | 13 | Cyclic Unimodality and Sign-Pattern Classifications |
| `Density` | 28 | Density of Strictly Sign-Regular Matrices and Line Insertion |
| `DoubleEchelon` | 56 | Double Echelon Patterns and the Order-2 Totally Nonnegative Zero-Pattern Theorem |
| `KarlinFekete` | 17 | Karlin–Fekete Contiguous-Minor Criterion, Block Sums, and Order-`r` Density |
| `MaxSignVariations` | 70 | Alternating-Index Negation, Maximum Sign Variations, and Sign Completions |
| `Order` | 86 | Order-Bounded Sign-Regularity, Karlin's Criterion, Order-k Density, and Singular Constructions |
| `OrderBounded` | 65 | Order-Bounded Sign Regularity: Low-Order Characterizations, Symmetries, and Pattern-Free Closures |
| `Ostrowski` | 29 | Ostrowski's Mid-Convex Continuity Theorem and Multiplicative Cauchy Equations on `(0, ∞)` |
| `SignCompletion` | 36 | Structural Laws, Alternating Subsequences, and Semicontinuity for Sign Variations |
| `SignVariations` | 85 | Weak and Strong Sign Variations of Finite Vectors |
| `TotalNegativity` | 52 | Total Negativity and Total Non-Positivity of Matrices |
| `VariationDiminishing` | 23 | Karlin's Variation-Diminishing Theorem for Sign-Regular Matrices |

### Sign-Regular and Strictly Sign-Regular Matrices

`PaperLib.Analysis.SignRegularity.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SignRegularity/Basic.lean) · 99 public theorems · 7 definitions · 956 lines

Sign-regular (`Matrix.IsSignRegularWith`, `Matrix.IsSignRegular`) and strictly sign-regular (`Matrix.IsStrictlySignRegularWith`, `Matrix.IsStrictlySignRegular`) matrices over ordered commutative rings, their basic closure and sign properties, bridges to rectangular total positivity and total nonnegativity, exchange-matrix and order-reversal symmetries, zero-padding invariance, and `Fin 2` / `Fin 3` characterizations and separation witnesses.

**Main declarations**

- Predicates & basic API: `Matrix.IsSignRegularWith`, `Matrix.IsSignRegular`, `Matrix.IsStrictlySignRegularWith`, `Matrix.IsStrictlySignRegular` (`_def`, `.isSignRegularWith`, `.isSignRegular`, `.isStrictlySignRegular`, `.congr_pattern`, `.submatrix`, `.transpose`, `isSignRegularWith_transpose_iff`, `isSignRegular_transpose_iff`, `isStrictlySignRegularWith_transpose_iff`, `isStrictlySignRegular_transpose_iff`, `.entry_sign`, `.entry_nonneg`, `.entry_nonpos`, `.entry_pos`, `.entry_neg`, `.entry_ne_zero`, `.pairMinor_sign`, `.det_sign`, `.det_ne_zero`, `.neg`, `isSignRegularWith_neg_iff`, `isStrictlySignRegularWith_neg_iff`, `isSignRegular_neg_iff`, `isStrictlySignRegular_neg_iff`).
- Bridges & diagonal scaling: `Matrix.isSignRegularWith_one_iff_isTotallyNonnegRect`, `Matrix.isStrictlySignRegularWith_one_iff_isTotallyPositive`, `Matrix.IsTotallyNonnegRect.isSignRegular`, `Matrix.IsTotallyPositive.isStrictlySignRegular`, `Matrix.isSignRegularWith_diagonal_mul_mul_diagonal_iff`, `Matrix.isStrictlySignRegularWith_diagonal_mul_mul_diagonal_iff`, `Matrix.isSignRegular_diagonal_mul_mul_diagonal_iff`, `Matrix.isStrictlySignRegular_diagonal_mul_mul_diagonal_iff`.
- Exchange matrix & order reversal: `Matrix.exchangeMatrix`, `Matrix.mul_exchangeMatrix`, `Matrix.exchangeMatrix_mul`, `Matrix.exchangeMatrix_mul_exchangeMatrix`, `Matrix.det_exchangeMatrix`, `Matrix.revSignPattern`, `Matrix.revSignPattern_revSignPattern`, `Matrix.det_submatrix_id_rev`, `Matrix.det_submatrix_rev_id`, `Matrix.isSignRegularWith_submatrix_id_rev_iff`, `Matrix.isStrictlySignRegularWith_submatrix_id_rev_iff`, `Matrix.isSignRegularWith_submatrix_rev_id_iff`, `Matrix.isStrictlySignRegularWith_submatrix_rev_id_iff`, `Matrix.isSignRegularWith_mul_exchangeMatrix_iff`, `Matrix.isStrictlySignRegularWith_mul_exchangeMatrix_iff`, `Matrix.isSignRegularWith_exchangeMatrix_mul_iff`, `Matrix.isStrictlySignRegularWith_exchangeMatrix_mul_iff`, `Matrix.isSignRegularWith_rev_iff`, `Matrix.isStrictlySignRegularWith_rev_iff`, `Matrix.isSignRegular_submatrix_id_rev_iff`, `Matrix.isStrictlySignRegular_submatrix_id_rev_iff`, `Matrix.isSignRegular_mul_exchangeMatrix_iff`, `Matrix.isStrictlySignRegular_mul_exchangeMatrix_iff`.
- Zero-padding, `Fin 2` characterization, & witnesses: `Matrix.padZero`, `Matrix.padZero_submatrix_castAdd`, `Matrix.padZero_submatrix_finSumFinEquiv`, `Matrix.isSignRegularWith_padZero_iff`, `Matrix.isSignRegular_padZero_iff`, `Matrix.isSignRegularWith_finTwo_iff`, `Matrix.isStrictlySignRegularWith_finTwo_iff`, `Matrix.exists_isStrictlySignRegularWith_alt_finTwo`, `Matrix.exists_isSignRegular_not_isStrictlySignRegular_finTwo`, `Matrix.exists_isStrictlySignRegularWith_alt_finThree`.

**Literature-linked results**

- *theorem, close match* — Establishes transposition, submatrix, Cauchy-Binet composition, reversal, and 2x2 / 3x3 sign-regularity characterizations and witnesses. (99 declarations; Fallat & Johnson 2011; Horn & Johnson 1985)

**Sources**: [Pinkus 2009](https://doi.org/10.1017/cbo9780511691713), *Totally Positive Matrices*; [Fallat & Johnson 2011](https://doi.org/10.23943/princeton/9780691121574.001.0001), *Totally Nonnegative Matrices*; [Ando 1987](https://doi.org/10.1016/0024-3795(87)90313-2), *Totally positive matrices*; [Horn & Johnson 1985](https://doi.org/10.1017/cbo9780511810817), *Matrix Analysis*


### Crossing Inequalities and Power-Polynomial Sign Patterns

`PaperLib.Analysis.SignRegularity.CrossingInequalities` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SignRegularity/CrossingInequalities.lean) · 49 public theorems · 7 definitions · 1,381 lines

Sign-change and weak-sign-change predicates on $(0, \infty)$ and $\mathbb{R}$, integral crossing inequalities for functions sharing node patterns, convex-function two-crossing integral inequalities on $\mathbb{R}$, single-crossing positivity (Karlin–Novikoff / Melbourne–Roşu–Tang– Tkocz), and three-node power-polynomial interpolation with alternating sign patterns via exponential-kernel determinants.

**Main declarations**

- `Real.signChangeInterval`, `Real.signChangeInterval_def`, `Real.signChangeInterval_zero_dim`, `Real.signChangeInterval_succ_zero`, `Real.signChangeInterval_succ_last`, `Real.signChangeInterval_succ_succ_castSucc`, `Real.isOpen_signChangeInterval`, `Real.measurableSet_signChangeInterval`, `Real.signChangeInterval_subset_Ioi`, `Real.signChangeInterval_disjoint_range`, `Real.pairwise_disjoint_signChangeInterval`, `Real.exists_mem_signChangeInterval`: open subinterval partition of $(0, \infty) \setminus \mathrm{range}(x)$ into $k + 1$ intervals and its covering property.
- `Real.HasSignChangesAtOnIoi`, `Real.hasSignChangesAtOnIoi_def`, `Real.hasSignChangesAtOnIoi_iff`, `Real.HasWeakSignChangesAtOnIoi`, `Real.hasWeakSignChangesAtOnIoi_def`, `Real.hasWeakSignChangesAtOnIoi_iff`, `Real.HasSignChangesOnIoi`, `Real.hasSignChangesOnIoi_def`, `Real.hasSignChangesOnIoi_iff`, `Real.HasWeakSignChangesOnIoi`, `Real.hasWeakSignChangesOnIoi_def`, `Real.hasWeakSignChangesOnIoi_iff`, `Real.HasTwoSignChangesOnReal`, `Real.hasTwoSignChangesOnReal_def`, `Real.hasTwoSignChangesOnReal_iff`: strict and weak sign-change patterns on $(0, \infty)$ and two-node $(+, -, +)$ sign patterns on $\mathbb{R}$.
- `Real.ae_nonneg_mul_of_hasWeakSignChangesAtOnIoi`, `Real.ae_nonpos_mul_of_hasWeakSignChangesAtOnIoi`, `Real.ae_pos_mul_of_hasSignChangesAtOnIoi`, `Real.ae_neg_mul_of_hasSignChangesAtOnIoi`, `Real.integral_mul_nonneg_of_hasWeakSignChangesAtOnIoi`, `Real.integral_mul_nonpos_of_hasWeakSignChangesAtOnIoi`, `Real.integral_mul_pos_of_hasSignChangesAtOnIoi`, `Real.integral_mul_neg_of_hasSignChangesAtOnIoi`: almost-everywhere product sign and Lebesgue integral comparison on $(0, \infty)$.
- `Real.integral_mul_nonneg_of_convex_twoSignChanges`, `Real.integral_mul_pos_of_single_weakSignChange`, `Real.integral_mul_neg_of_single_weakSignChange`, `Real.not_hasWeakSignChangesOnIoi_le_one_of_integral_eq_zero`: whole-line convex crossing inequality, single-crossing first-moment positivity, and two-crossing necessity under vanishing zeroth and first moments.
- `Real.det_rpow_pos`, `Real.exists_power_poly_signChanges`, `Real.integral_rpow_sub_nonneg_of_three_signChanges`, `Real.integral_rpow_sub_nonpos_of_three_signChanges`: generalized power-Vandermonde determinant positivity, unique three-node power-polynomial interpolation with alternating sign patterns, and three-crossing moment comparison.
- `Real.signChanges_linear_witness`, `Real.twoSignChangesOnReal_quadratic_witness`, `Real.power_poly_signChanges_pos_witness`, `Real.power_poly_signChanges_neg_witness`: non-vacuity and sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Proves integral crossing inequalities for functions sharing node patterns, two-crossing convexity inequalities, and sign-change witnesses for power polynomials. (49 declarations; Pinkus 2009; Hirschman 1960)

**Sources**: [Beckenbach & Bellman 1961](https://doi.org/10.1007/978-3-642-64971-4), *Inequalities*; [Pinkus 2009](https://doi.org/10.1017/cbo9780511691713), *Totally Positive Matrices*; [Eggleston 1958](https://doi.org/10.1017/cbo9780511566172), *Convexity*; [Hirschman 1960](https://doi.org/10.1007/bf02786854), *Variation diminishing Hankel transforms*


### Cyclic Sign Variations and Cyclic Forward Differences

`PaperLib.Analysis.SignRegularity.CyclicSignVariations` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SignRegularity/CyclicSignVariations.lean) · 50 public theorems · 6 definitions · 1,478 lines

Cyclic weak and strong sign variations `S_c⁻(v)` (`Matrix.cyclicWeakSignChanges`) and `S_c⁺(v)` (`Matrix.cyclicStrongSignChanges`), the cyclic back-shift matrix `Q_n` (`Matrix.cyclicBackShiftMatrix`), the cyclic forward difference operator `Δ_c` (`Matrix.cyclicForwardDiff`), symmetry invariances, zero-count bounds, and alternating index-tuple characterizations `two_le_cyclicWeakSignChanges_iff` and `four_le_cyclicWeakSignChanges_iff`.

**Main declarations**

- Cyclic shift and difference operators: `Matrix.cyclicBackShiftMatrix`, `Matrix.cyclicBackShiftMatrix_apply`, `Matrix.cyclicBackShiftMatrix_eq_circulant`, `Matrix.cyclicBackShiftMatrix_mulVec`, `Matrix.cyclicBackShiftMatrix_pow_mulVec`, `Matrix.cyclicBackShiftMatrix_pow_eq_one`, `Matrix.mulVec_cyclicBackShiftMatrix_comm_circulant`, `Matrix.cyclicForwardDiff`, `Matrix.cyclicForwardDiff_apply`, `Matrix.sum_cyclicForwardDiff`, `Matrix.cyclicForwardDiff_comp_finRotate_pow`, `Matrix.cyclicForwardDiff_circulant_mulVec`.
- Cyclic weak sign variations: `Matrix.cyclicWeakSignChanges`, `Matrix.cyclicWeakSignChanges_zero`, `Matrix.cyclicWeakSignChanges_eq_of_ne_zero`, `Matrix.even_cyclicWeakSignChanges`, `Matrix.cyclicWeakSignChanges_comp_finRotate_pow`, `Matrix.cyclicWeakSignChanges_le_two_of_le_three`, `Matrix.cyclicWeakSignChanges_cyclicBackShiftMatrix`, `Matrix.cyclicWeakSignChanges_smul_of_ne_zero`, `Matrix.cyclicWeakSignChanges_neg`.
- Cyclic strong sign variations and alternating criteria: `Matrix.cyclicStrongSignChanges`, `Matrix.exists_isSignCompletion_cyclicStrongSignChanges`, `Matrix.cyclicWeakSignChanges_le_cyclicStrongSignChanges`, `Matrix.even_cyclicStrongSignChanges`, `Matrix.cyclicStrongSignChanges_le_two_mul_div_two`, `Matrix.cyclicStrongSignChanges_zero`, `Matrix.ne_zero_of_cyclicStrongSignChanges_le_two`, `Matrix.cyclicStrongSignChanges_le_two_of_le_three`, `Matrix.cyclicStrongSignChanges_comp_finRotate_pow`, `Matrix.cyclicStrongSignChanges_eq_weakSignChanges_of_forall_ne_zero`, `Matrix.cyclicStrongSignChanges_eq_strongSignChanges_snoc_of_ne_zero`, `Matrix.cyclicStrongSignChanges_eq_sup_filter_ne_zero`, `Matrix.card_zero_le_cyclicStrongSignChanges`, `Matrix.cyclicStrongSignChanges_cyclicBackShiftMatrix`, `Matrix.cyclicStrongSignChanges_smul_of_ne_zero`, `Matrix.cyclicStrongSignChanges_neg`, `Matrix.two_le_cyclicWeakSignChanges_iff`, `Matrix.cyclicWeakSignChanges_eq_zero_iff`, `Matrix.four_le_cyclicWeakSignChanges_iff`.

**Literature-linked results**

- *theorem, close match* — Proves rotation, negation, parity, and variation inequalities for cyclic weak and strong sign changes, including characterizations for &lt;= 2 and >= 4 changes. (50 declarations; Fallat & Johnson 2011; Brown, Johnstone & Macgibbon 1981)

**Sources**: [Pinkus 2009](https://doi.org/10.1017/cbo9780511691713), *Totally Positive Matrices*; [Horn & Johnson 1985](https://doi.org/10.1017/cbo9780511810817), *Matrix Analysis*; [Mac Duffee 1933](https://doi.org/10.1007/978-3-642-99234-6), *The Theory of Matrices*; [Fallat & Johnson 2011](https://doi.org/10.23943/princeton/9780691121574.001.0001), *Totally Nonnegative Matrices*; [Brown, Johnstone & Macgibbon 1981](https://doi.org/10.1080/01621459.1981.10477730), *Variation Diminishing Transformations: A Direct Approach to Total Positivity and its Statistical Applications*


### Cyclic Unimodality and Sign-Pattern Classifications

`PaperLib.Analysis.SignRegularity.CyclicUnimodal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SignRegularity/CyclicUnimodal.lean) · 13 public theorems · 1 definitions · 1,419 lines

Theory of cyclically (periodically) unimodal finite vectors `v : Fin n → R`, their characterization `S_c⁻(Δ_c v) ≤ 2`, boundedness of cyclic sign variations (`S_c⁻(v) ≤ 2`), variation-preservation for adjacent sums/differences `i ↦ (v i + v (rot^{d₁} i)) - (v (rot^r i) + v (rot^{r+d₂} i))`, adjacent-zero criterion when `S_c⁺(v) > 2`, and complete sign-pattern classifications under `S_c⁺(v) ≤ 2`.

**Main declarations**

- `Matrix.IsCyclicUnimodal`, `Matrix.isCyclicUnimodal_def`, `Matrix.isCyclicUnimodal_const`, `Matrix.isCyclicUnimodal_zero`, `Matrix.isCyclicUnimodal_of_le_three`, `Matrix.isCyclicUnimodal_comp_finRotate_pow`, `Matrix.IsCyclicUnimodal.exists_canonical_shift`, `Matrix.IsCyclicUnimodal.neg`.
- `Matrix.cyclicWeakSignChanges_cyclicForwardDiff_le_two_iff_isCyclicUnimodal`.
- `Matrix.IsCyclicUnimodal.cyclicWeakSignChanges_le_two`, `Matrix.IsCyclicUnimodal.cyclicWeakSignChanges_adjSum_sub_le_two`, `Matrix.IsCyclicUnimodal.exists_adj_eq_zero_of_two_lt_cyclicStrongSignChanges`.
- `Matrix.exists_finRotate_sign_eq_of_cyclicWeak_eq_two_of_strong_le_two`, `Matrix.exists_finRotate_sign_eq_of_cyclicStrongSignChanges_le_two`.

**Literature-linked results**

- *theorem, close match* — Proves that cyclic unimodality implies bounded cyclic weak sign variations (&lt;= 2), establishes sign-variation bounds under adjacent sums, and classifies rotation normal forms. (13 declarations; Pinkus 2009; Brown, Johnstone & Macgibbon 1981)

**Sources**: [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Pinkus 2009](https://doi.org/10.1017/cbo9780511691713), *Totally Positive Matrices*; [Brown, Johnstone & Macgibbon 1981](https://doi.org/10.1080/01621459.1981.10477730), *Variation Diminishing Transformations: A Direct Approach to Total Positivity and its Statistical Applications*


### Density of Strictly Sign-Regular Matrices and Line Insertion

`PaperLib.Analysis.SignRegularity.Density` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SignRegularity/Density.lean) · 28 public theorems · 2 definitions · 1,421 lines

The Gantmacher–Krein density theorem for sign-regular matrices and the Choudhury–Yadav line insertion theorem for strictly sign-regular matrices.

**Main declarations**

- Vanishing-minor order & Gaussian smoothing: `Matrix.HasVanishingMinorsAbove`, `Matrix.exists_nonzero_minor_of_le`, `Matrix.gaussKernel`, `Matrix.gaussKernel_eq_diagonal_mul_exp_mul_diagonal`, `Matrix.isTotallyPositive_gaussKernel`, `Matrix.tendsto_gaussKernel_atTop`, `Matrix.exists_rankOne_bump_strictSign`.
- **Gantmacher–Krein density theorem**: `Matrix.exists_isStrictlySignRegularWith_abs_sub_lt`, `Matrix.exists_tendsto_isStrictlySignRegularWith`, `Matrix.isClosed_isSignRegularWith`, `Matrix.closure_isStrictlySignRegularWith`, `Matrix.dense_isStrictlySignRegularWith`, `Matrix.exists_isStrictlySignRegular_abs_sub_lt`, `Matrix.exists_tendsto_isStrictlySignRegular`.
- **Choudhury–Yadav line insertion theorem**: `Matrix.exists_snocRow_isStrictlySignRegularWith`, `Matrix.exists_consRow_isStrictlySignRegularWith`, `Matrix.exists_snocCol_isStrictlySignRegularWith`, `Matrix.exists_consCol_isStrictlySignRegularWith`, `Matrix.exists_submatrix_isStrictlySignRegularWith_of_le_rect`, `Matrix.exists_submatrix_isStrictlySignRegularWith_of_le`.
- Nontrivial witnesses: `Matrix.exists_isStrictlySignRegularWith_abs_sub_lt_one_finTwo`, `Matrix.exists_snocCol_isStrictlySignRegularWith_finTwo_finThree`, `Matrix.exists_submatrix_isStrictlySignRegularWith_finTwo_finThree`.

**Literature-linked results**

- *theorem, close match* — Proves strict sign-regularity of Gaussian kernel Gram matrices and establishes 2x2 and 2x3 approximation and column-insertion stability. (28 declarations; Whitney 1952; de Boor & Pinkus 1982)

**Sources**: [Fallat & Johnson 2011](https://doi.org/10.23943/princeton/9780691121574.001.0001), *Totally Nonnegative Matrices*; [Pinkus 2009](https://doi.org/10.1017/cbo9780511691713), *Totally Positive Matrices*; [Whitney 1952](https://doi.org/10.1007/bf02786969), *A reduction theorem for totally positive matrices*; [de Boor & Pinkus 1982](https://doi.org/10.1016/0024-3795(82)90139-2), *The approximation of a totally positive band matrix by a strictly banded totally positive one*


### Double Echelon Patterns and the Order-2 Totally Nonnegative Zero-Pattern Theorem

`PaperLib.Analysis.SignRegularity.DoubleEchelon` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SignRegularity/DoubleEchelon.lean) · 56 public theorems · 6 definitions · 681 lines

Canonical $(0, +)$-pattern predicates (`Matrix.HasNoZeroRowCol`, `Matrix.IsDoubleEchelonPattern`, `Matrix.RealizesZeroPosPattern`, `Matrix.AllowsTotallyNonnegOfOrder`), explicit first- and last-nonzero column-index characterization of double echelon patterns, Fallat–Johnson's order-`2` totally nonnegative zero-pattern realization theorem (`allowsTotallyNonnegOfOrder_two_iff_isDoubleEchelonPattern`), and concrete `Fin 2` / `Fin 3` / `Fin 4` witnesses.

**Main declarations**

- Support & realization predicates: `Matrix.HasNoZeroRowCol`, `Matrix.RealizesZeroPosPattern`, `Matrix.AllowsTotallyNonnegOfOrder`, together with `_def`, `_iff`, `.mono`, transposition, order reversal, and submatrix APIs
- Double echelon patterns & monotone bounds: `Matrix.IsDoubleEchelonPattern`, `Matrix.rowFirstCol`, `Matrix.rowLastCol`, `Matrix.HasNoZeroRowCol.isDoubleEchelonPattern_iff`, `Matrix.HasNoZeroRowCol.isDoubleEchelonPattern_iff_exists`
- Order-`2` zero-pattern theorem: `Matrix.isDoubleEchelonPattern_of_isTotallyNonnegOfOrder_two`, `Matrix.exists_isTotallyNonnegOfOrder_two_of_isDoubleEchelonPattern`, `Matrix.allowsTotallyNonnegOfOrder_two_iff_isDoubleEchelonPattern`
- Concrete witnesses: `Matrix.exists_doubleEchelon_tridiagonal_finThree`, `Matrix.exists_doubleEchelon_banded_finFour`, `Matrix.exists_not_doubleEchelon_finTwo`

**Literature-linked results**

- *theorem, close match* — Establishes duality and monotonicity of rowFirstCol and rowLastCol and characterizes order-2 totally nonnegative realizability by double echelon patterns. (56 declarations; Fallat & Johnson 2011; Cryer 1973; Fallat 2001)

**Sources**: [Horn & Johnson 1985](https://doi.org/10.1017/cbo9780511810817), *Matrix Analysis*; [Fallat & Johnson 2011](https://doi.org/10.23943/princeton/9780691121574.001.0001), *Totally Nonnegative Matrices*; [Cryer 1976](https://doi.org/10.1016/0024-3795(76)90076-8), *Some properties of totally positive matrices*; [Cryer 1973](https://doi.org/10.1016/0024-3795(73)90039-6), *The LU-factorization of totally positive matrices*; [Fallat 2001](https://doi.org/10.1080/00029890.2001.11919801), *Bidiagonal Factorizations of Totally Nonnegative Matrices*


### Karlin–Fekete Contiguous-Minor Criterion, Block Sums, and Order-`r` Density

`PaperLib.Analysis.SignRegularity.KarlinFekete` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SignRegularity/KarlinFekete.lean) · 17 public theorems · 5 definitions · 986 lines

This module establishes Karlin's contiguous-minor criterion for order-bounded and full total negativity over ordered rings, positive and nonnegative column block-sum closure, closedness and order-`r` Gantmacher–Krein density of totally negative matrices in totally non-positive matrices, and the existence of `r × r` matrices that are totally negative of order `r - 1` with strictly positive determinant.

**Main declarations**

- Contiguous-minor predicates & Karlin–Fekete criterion: `Matrix.HasNegContiguousMinorsOfOrder`, `Matrix.hasNegContiguousMinorsOfOrder_def`, `Matrix.HasNegContiguousMinors`, `Matrix.hasNegContiguousMinors_def`, `Matrix.isTotallyNegativeOfOrder_iff_hasNegContiguousMinorsOfOrder`, `Matrix.isTotallyNegative_iff_hasNegContiguousMinors`.
- Positive column block-sum closure: `Matrix.IsSignRegularWith.colBlockSum`, `Matrix.IsStrictlySignRegularWith.colBlockSum`, `Matrix.IsTotallyNegativeOfOrder.colBlockSum`, `Matrix.IsTotallyNegative.colBlockSum`, `Matrix.IsTotallyNonposOfOrder.colBlockSum`, `Matrix.IsTotallyNonposRect.colBlockSum`.
- Closedness & order-`r` Gantmacher–Krein density: `Matrix.isClosed_isTotallyNonposOfOrder`, `Matrix.isClosed_isTotallyNonposRect`, `Matrix.exists_isTotallyNegativeOfOrder_abs_sub_lt`, `Matrix.exists_tendsto_isTotallyNegativeOfOrder`, `Matrix.exists_isTotallyNegative_abs_sub_lt`, `Matrix.exists_tendsto_isTotallyNegative`.
- Existence of `TN_{r-1}` matrices with positive determinant: `Matrix.exists_isTotallyNegativeOfOrder_pred_det_pos`.

**Literature-linked results**

- *theorem, close match* — Proves equivalence between full/order-bounded total negativity and negative contiguous minors, together with density and block-sum stability. (17 declarations; Whitney 1952; Gasca, Micchelli & Peña 1992; Garloff 1982)

**Sources**: [Fallat & Johnson 2011](https://doi.org/10.23943/princeton/9780691121574.001.0001), *Totally Nonnegative Matrices*; [Pinkus 2009](https://doi.org/10.1017/cbo9780511691713), *Totally Positive Matrices*; [Gasca, Micchelli & Peña 1992](https://doi.org/10.1007/bf02145387), *Almost strictly totally positive matrices*; [Whitney 1952](https://doi.org/10.1007/bf02786969), *A reduction theorem for totally positive matrices*; [Garloff 1982](https://doi.org/10.1016/0024-3795(82)90010-6), *Criteria for sign regularity of sets of matrices*


### Alternating-Index Negation, Maximum Sign Variations, and Sign Completions

`PaperLib.Analysis.SignRegularity.MaxSignVariations` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SignRegularity/MaxSignVariations.lean) · 70 public theorems · 5 definitions · 990 lines

This module develops the alternating-index negation operator `List.altNeg`, the maximum sign-variation functional `List.maxSignVariations` (`S⁺`), the unique leading and trailing maximizing signs `List.firstMaxSign` and `List.lastMaxSign`, `{±1}`-sign completions `List.IsSignCompletion`, Pinkus duality, and supremum/uniqueness properties of maximizing completions.

**Main declarations**

- Alternating-index negation: `List.altNeg` (`altNeg_def`, `altNeg_nil`, `altNeg_singleton`, `altNeg_cons_cons`, `length_altNeg`, `getElem_altNeg`, `altNeg_cons`, `altNeg_altNeg`, `altNeg_map_neg`, `altNeg_append`, `altNeg_reverse`, `forall_mem_altNeg_eq_zero_iff`, `forall_mem_altNeg_signType_eq_zero_iff`, `map_sign_altNeg`, `altNeg_map_mul_left`).
- Maximum sign variations & endpoint signs: `List.signVariations_le_pred_length`, `List.maxSignVariations`, `List.firstMaxSign`, `List.lastMaxSign` (`maxSignVariations_def`, `firstMaxSign_def`, `lastMaxSign_def`, `maxSignVariations_nil`, `maxSignVariations_eq_length_of_forall_eq_zero`, `maxSignVariations_replicate_zero`, `maxSignVariations_le_length`, `maxSignVariations_le_pred_length_of_exists_ne_zero`, `maxSignVariations_eq_length_iff`, `firstMaxSign_nil`, `firstMaxSign_zero_cons`, `firstMaxSign_cons_of_ne_zero`, `firstMaxSign_singleton`, `firstMaxSign_of_headOption_eq_some`, `firstMaxSign_eq_zero_iff`, `firstMaxSign_ne_zero_iff`, `firstMaxSign_reverse`, `lastMaxSign_reverse`, `lastMaxSign_nil`, `lastMaxSign_singleton`, `lastMaxSign_concat_zero`, `lastMaxSign_concat_of_ne_zero`, `lastMaxSign_of_getLastOption_eq_some`, `lastMaxSign_eq_zero_iff`, `lastMaxSign_ne_zero_iff`, `maxSignVariations_zero_cons`, `maxSignVariations_cons_of_ne_zero`, `maxSignVariations_singleton`, `maxSignVariations_singleton_of_ne_zero`, `maxSignVariations_reverse`, `maxSignVariations_concat_zero`, `maxSignVariations_concat_of_ne_zero`).
- Pinkus duality: `List.maxSignVariations_add_signVariations_altNeg`, `List.maxSignVariations_eq_sub_signVariations_altNeg`, `List.firstMaxSign_eq_firstSign_altNeg`, `List.lastMaxSign_eq_lastSign_altNeg`.
- `{±1}`-sign completions & endpoint uniqueness: `List.IsSignCompletion` (`isSignCompletion_def`, `IsSignCompletion.length_eq`, `IsSignCompletion.ne_zero`, `IsSignCompletion.sign_eq`, `isSignCompletion_nil`, `isSignCompletion_cons_nil`, `isSignCompletion_cons_cons`, `IsSignCompletion.reverse`, `IsSignCompletion.append`, `IsSignCompletion.signVariations_le_maxSignVariations`, `IsSignCompletion.headOption_eq_firstMaxSign`, `IsSignCompletion.getLastOption_eq_lastMaxSign`, `headOption_eq_firstMaxSign_of_signVariations_eq_maxSignVariations`, `getLastOption_eq_lastMaxSign_of_signVariations_eq_maxSignVariations`, `exists_isSignCompletion_signVariations_eq_maxSignVariations`, `le_maxSignVariations_iff_exists_isSignCompletion`, `maxSignVariations_le_iff_forall_isSignCompletion`, `sSup_signVariations_isSignCompletion`).

**Literature-linked results**

- *theorem, close match* — Proves existence of sign completions realizing maxSignVariations and establishes supremum duality between weak sign variations over completions and maxSignVariations. (70 declarations; Pinkus 2009; Ando 1987)

**Sources**: [Fallat & Johnson 2011](https://doi.org/10.23943/princeton/9780691121574.001.0001), *Totally Nonnegative Matrices*; [Pinkus 2009](https://doi.org/10.1017/cbo9780511691713), *Totally Positive Matrices*; [Ando 1987](https://doi.org/10.1016/0024-3795(87)90313-2), *Totally positive matrices*


### Order-Bounded Sign-Regularity, Karlin's Criterion, Order-k Density, and Singular Constructions

`PaperLib.Analysis.SignRegularity.Order` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SignRegularity/Order.lean) · 86 public theorems · 8 definitions · 1,240 lines

Order-bounded sign-regular (`Matrix.IsSignRegularOfOrderWith`, `Matrix.IsSignRegularOfOrder`) and strictly sign-regular (`Matrix.IsStrictlySignRegularOfOrderWith`, `Matrix.IsStrictlySignRegularOfOrder`) matrices over ordered commutative rings, Cauchy–Binet product preservation, Karlin's contiguous-minor criterion via Desnanot–Jacobi condensation, the order-`k` Gantmacher–Krein density theorem, existence of strictly sign-regular matrices for every sign pattern, singular rank-`(n - 1)` `SSR_{n - 1}` Gaussian-smoothed zero-padding constructions, adjugate checkerboard sign bounds, and nontrivial `Fin 3` witnesses.

**Main declarations**

- Order-bounded predicates & API: `Matrix.IsSignRegularOfOrderWith`, `Matrix.IsSignRegularOfOrder`, `Matrix.IsStrictlySignRegularOfOrderWith`, `Matrix.IsStrictlySignRegularOfOrder` (`_def`, `.mono`, `.ofOrder`, `.congr_pattern`, `.submatrix`, `.transpose`, `*_transpose_iff`, `*_zero`, `*_iff_ofOrder`, `isSignRegularOfOrderWith_one_iff_isTotallyNonnegOfOrder`, `isStrictlySignRegularOfOrderWith_one_iff_isTotallyPositiveOfOrder`, `.entry_sign`, `.det_sign`, `.det_ne_zero`).
- Cauchy–Binet closure: `Matrix.IsSignRegularOfOrderWith.mul`, `Matrix.IsStrictlySignRegularOfOrderWith.mul`, `.mul_isTotallyNonnegOfOrder`, `.mul_isTotallyPositive`, `.mul_isTotallyPositiveOfOrder`, and left-multiplication counterparts.
- **Karlin's contiguous-minor theorem**: `Matrix.HasSignedContiguousMinorsOfOrderWith`, `Matrix.HasSignedContiguousMinorsOfOrder`, `Matrix.HasSignedContiguousMinorsWith`, `Matrix.HasSignedContiguousMinors`, `Matrix.isStrictlySignRegularOfOrderWith_iff_hasSignedContiguousMinorsOfOrderWith`, `Matrix.isStrictlySignRegularOfOrder_iff_hasSignedContiguousMinorsOfOrder`, `Matrix.isStrictlySignRegularWith_iff_hasSignedContiguousMinorsWith`, `Matrix.isStrictlySignRegular_iff_hasSignedContiguousMinors`.
- **Order-`k` Gantmacher–Krein density theorem**: `Matrix.isStrictlySignRegularOfOrderWith_gaussKernel_mul`, `Matrix.exists_isStrictlySignRegularOfOrderWith_abs_sub_lt`, `Matrix.exists_tendsto_isStrictlySignRegularOfOrderWith`, `Matrix.isClosed_isSignRegularOfOrderWith`, `Matrix.closure_isStrictlySignRegularOfOrderWith`, `Matrix.dense_isStrictlySignRegularOfOrderWith`, `Matrix.exists_isStrictlySignRegularOfOrder_abs_sub_lt`, `Matrix.exists_tendsto_isStrictlySignRegularOfOrder`.
- Singular `SSR_{n - 1}` & adjugate signs: `Matrix.exists_isStrictlySignRegularWith`, `Matrix.isStrictlySignRegularOfOrderWith_gaussKernel_padZero`, `Matrix.exists_isStrictlySignRegularOfOrderWith_pred_det_eq_zero`, `Matrix.IsStrictlySignRegularOfOrderWith.adjugate_sign`, `Matrix.IsSignRegularOfOrderWith.adjugate_sign`, `Matrix.IsStrictlySignRegularOfOrderWith.adjugate_ne_zero`.
- `Fin 3` witnesses: `Matrix.exists_isStrictlySignRegularOfOrderWith_two_det_zero_finThree`, `Matrix.exists_isSignRegularOfOrderWith_two_one_det_neg_finThree`.

**Literature-linked results**

- *theorem, close match* — Proves Fekete-type contiguous-minor criteria, adjugate sign propagation, and order-bounded singular 3x3 sign-regular examples. (86 declarations; Fallat & Johnson 2011; Garloff 1982; Carnicer, Peña & Zalik 1998)

**Sources**: [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Pinkus 2009](https://doi.org/10.1017/cbo9780511691713), *Totally Positive Matrices*; [Garloff 1982](https://doi.org/10.1016/0024-3795(82)90010-6), *Criteria for sign regularity of sets of matrices*; [Fallat & Johnson 2011](https://doi.org/10.23943/princeton/9780691121574.001.0001), *Totally Nonnegative Matrices*; [Carnicer, Peña & Zalik 1998](https://doi.org/10.1006/jath.1997.3132), *Strictly Totally Positive Systems*


### Order-Bounded Sign Regularity: Low-Order Characterizations, Symmetries, and Pattern-Free Closures

`PaperLib.Analysis.SignRegularity.OrderBounded` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SignRegularity/OrderBounded.lean) · 65 public theorems · 1 definitions · 815 lines

Complementary API on top of `PaperLib.Analysis.SignRegularity.Order` for order-bounded sign-regular (`Matrix.IsSignRegularOfOrderWith`, `Matrix.IsSignRegularOfOrder`) and strictly sign-regular (`Matrix.IsStrictlySignRegularOfOrderWith`, `Matrix.IsStrictlySignRegularOfOrder`) matrices over ordered commutative rings:

- Stabilization past `min m n` (`isSignRegularOfOrder*_min_iff`, `*_of_min_le`), entrywise/2x2 minor sign extractors, order-`1` characterizations, and square top-order equivalence (including the `2 × 2` identity `SR = SR₁`).
- Symmetries and zero-padding invariance: negation, two-sided positive diagonal scaling, order reversal and exchange-matrix actions, and trailing zero-padding.
- Pattern-free topological closedness, closure, and density identities (`SR_r = closure SSR_r`, `SR = closure SSR`) via finite unions over sign patterns, together with explicit `Fin 3 × Fin 4` and `Fin 4 × Fin 4` separation witnesses for `SR ⊂ SR₂`.

**Main declarations**

- Stabilization & extractors: `Matrix.isSignRegularOfOrderWith_iff_isSignRegularWith_of_min_le`, `Matrix.isSignRegularOfOrder_iff_isSignRegular_of_min_le`, `Matrix.isStrictlySignRegularOfOrderWith_iff_isStrictlySignRegularWith_of_min_le`, `Matrix.isStrictlySignRegularOfOrder_iff_isStrictlySignRegular_of_min_le`, `Matrix.isSignRegularOfOrderWith_min_iff`, `Matrix.isSignRegularOfOrder_min_iff`, `Matrix.isStrictlySignRegularOfOrderWith_min_iff`, `Matrix.isStrictlySignRegularOfOrder_min_iff`, `Matrix.IsSignRegularOfOrderWith.entry_nonneg`, `Matrix.IsSignRegularOfOrderWith.entry_nonpos`, `Matrix.IsStrictlySignRegularOfOrderWith.entry_pos`, `Matrix.IsStrictlySignRegularOfOrderWith.entry_neg`, `Matrix.IsStrictlySignRegularOfOrder.entry_ne_zero`, `Matrix.IsSignRegularOfOrderWith.pairMinor_sign`, `Matrix.IsStrictlySignRegularOfOrderWith.pairMinor_sign`, `Matrix.isSignRegularOfOrderWith_one_iff`, `Matrix.isStrictlySignRegularOfOrderWith_one_iff`, `Matrix.isSignRegularOfOrder_one_iff`, `Matrix.isStrictlySignRegularOfOrder_one_iff`, `Matrix.isSignRegularOfOrder_one_iff_nonneg_or_nonpos`, `Matrix.isStrictlySignRegularOfOrder_one_iff_pos_or_neg`, `Matrix.isSignRegular_iff_isSignRegularOfOrder_pred`, `Matrix.isSignRegular_finTwo_iff_isSignRegularOfOrder_one`.
- Symmetries & zero-padding: `.neg`, `is*OfOrder*_neg_iff`, `is*OfOrder*_diagonal_mul_mul_diagonal_iff`, `is*OfOrder*_submatrix_id_rev_iff`, `is*OfOrder*_submatrix_rev_id_iff`, `is*OfOrder*_mul_exchangeMatrix_iff`, `is*OfOrder*_exchangeMatrix_mul_iff`, `is*OfOrder*_rev_iff`, `Matrix.isSignRegularOfOrderWith_padZero_iff`, `Matrix.isSignRegularOfOrder_padZero_iff`.
- Pattern-free closures & witnesses: `Matrix.isClosed_isSignRegularOfOrder`, `Matrix.isClosed_isSignRegular`, `Matrix.closure_isStrictlySignRegularOfOrder`, `Matrix.closure_isStrictlySignRegular`, `Matrix.dense_isStrictlySignRegularOfOrder`, `Matrix.dense_isStrictlySignRegular`, `Matrix.exists_isSignRegularOfOrder_two_not_isSignRegular_finThree_finFour`, `Matrix.exists_isSignRegularOfOrder_two_not_isSignRegular_finFour`.

**Literature-linked results**

- *theorem, close match* — Links order-bounded sign regularity to global sign regularity when order exceeds matrix dimensions, proves density, and constructs 3x4/4x4 order-2 counterexamples. (65 declarations; Fallat & Johnson 2011; Garloff 1982)

**Sources**: [Pinkus 2009](https://doi.org/10.1017/cbo9780511691713), *Totally Positive Matrices*; [Fallat & Johnson 2011](https://doi.org/10.23943/princeton/9780691121574.001.0001), *Totally Nonnegative Matrices*; [Garloff 1982](https://doi.org/10.1016/0024-3795(82)90010-6), *Criteria for sign regularity of sets of matrices*


### Ostrowski's Mid-Convex Continuity Theorem and Multiplicative Cauchy Equations on `(0, ∞)`

`PaperLib.Analysis.SignRegularity.Ostrowski` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SignRegularity/Ostrowski.lean) · 29 public theorems · 2 definitions · 560 lines

This module establishes Ostrowski's continuity theorem for monotone and antitone mid-convex functions on `ℝ`, its multiplicative counterpart on `(0, ∞)` for multiplicatively mid-convex functions, zero/nowhere-zero propagation for nonnegative monotone or antitone multiplicatively mid-convex functions on `(0, ∞)`, and the power-function classification of multiplicative and scaled-multiplicative maps on `(0, ∞)` continuous at a single positive point.

**Main declarations**

- `Real.IsMidConvex`, `Real.isMidConvex_def`, `Real.isMidConvex_iff`, `Real.IsMidConvex.comp_neg`, `Real.IsMidConvex.add`, `Real.IsMidConvex.const_mul`, `ConvexOn.isMidConvex`: midpoint convexity `g ((x + y) / 2) ≤ (g x + g y) / 2` on `ℝ` and algebraic closure properties.
- `Real.continuous_of_monotone_isMidConvex`, `Real.continuous_of_antitone_isMidConvex`: Ostrowski's continuity theorem for monotone or antitone mid-convex functions on `ℝ`.
- `Real.IsMulMidConvexOnIoi`, `Real.isMulMidConvexOnIoi_def`, `Real.isMulMidConvexOnIoi_iff`, `Real.IsMulMidConvexOnIoi.comp_inv`, `Real.IsMulMidConvexOnIoi.sq_le`, `Real.isMulMidConvexOnIoi_iff_sq_le`, `Real.isMidConvex_log_comp_exp_iff`: multiplicative mid-convexity `f (√(x * y)) ≤ √(f x * f y)` on `Set.Ioi (0 : ℝ)`, its squared inequality characterization for nonnegative profiles, and logarithmic-exponential conjugacy to additive mid-convexity.
- `Real.continuousOn_Ioi_of_monotoneOn_isMulMidConvexOnIoi`, `Real.continuousOn_Ioi_of_monotoneOn_sq_le`, `Real.continuousOn_Ioi_of_antitoneOn_isMulMidConvexOnIoi`, `Real.continuousOn_Ioi_of_antitoneOn_sq_le`: Ostrowski's 1929 theorem that positive monotone or antitone multiplicatively mid-convex functions on `(0, ∞)` are continuous on `(0, ∞)`.
- `Real.eq_zero_on_Ioi_or_pos_on_Ioi_of_monotoneOn_mulMidConvex`, `Real.eq_zero_on_Ioi_or_pos_on_Ioi_of_monotoneOn_isMulMidConvexOnIoi`, `Real.eq_zero_on_Ioi_or_pos_on_Ioi_of_antitoneOn_mulMidConvex`, `Real.eq_zero_on_Ioi_or_pos_on_Ioi_of_antitoneOn_isMulMidConvexOnIoi`: zero/nowhere-zero dichotomy on `(0, ∞)` for nonnegative monotone or antitone multiplicatively mid-convex functions.
- `Real.eq_mul_rpow_of_continuousAt_mul`, `Real.eq_mul_rpow_of_continuousOn_Ioi_mul`, `Real.eq_mul_rpow_of_continuousAt_mul_scaled`: power-function classification `f x = f 1 * x ^ α` and scaled classification `f x = (f a / a ^ α) * x ^ α` on `(0, ∞)` from continuity at a single positive point.
- `Real.isMidConvex_sq`, `Real.exists_monotone_not_isMidConvex`, `Real.isMulMidConvexOnIoi_rpow_two`, `Real.exists_monotoneOn_pos_not_isMulMidConvexOnIoi`: non-vacuity and sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Proves continuity and full convexity of monotone/antitone mid-convex functions, handles multiplicative analogs on (0, infinity), and supplies monotonicity-without-midconvexity witnesses. (29 declarations; Kuczma 2009; Eggleston 1958)

**Sources**: [Aczel & Dhombres 1989](https://doi.org/10.1017/cbo9781139086578), *Functional Equations in Several Variables*; [Kuczma 2009](https://doi.org/10.1007/978-3-7643-8749-5), *An Introduction to the Theory of Functional Equations and Inequalities*; [Eggleston 1958](https://doi.org/10.1017/cbo9780511566172), *Convexity*


### Structural Laws, Alternating Subsequences, and Semicontinuity for Sign Variations

`PaperLib.Analysis.SignRegularity.SignCompletion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SignRegularity/SignCompletion.lean) · 36 public theorems · 0 definitions · 1,205 lines

This module develops structural laws for `List.signVariations` (`S⁻`), `List.maxSignVariations` (`S⁺`), and their maximizing endpoint signs (`List.firstMaxSign`, `List.lastMaxSign`), including sublist monotonicity, the comparison `S⁻ ≤ S⁺` with endpoint nonvanishing on equality, scaling laws, alternating-subsequence characterizations with endpoint sign rigidity, topological limit semicontinuity on `Fin n → ℝ`, and concrete separation witnesses.

**Main declarations**

- Sublists, equality `S⁺ = S⁻`, and sign-support bounds: `List.Sublist.signVariations_le`, `List.Sublist.maxSignVariations_le`, `List.signVariations_le_maxSignVariations`, `List.headOption_ne_zero_of_maxSignVariations_eq_signVariations`, `List.getLastOption_ne_zero_of_maxSignVariations_eq_signVariations`, `List.firstMaxSign_eq_firstSign_of_maxSignVariations_eq_signVariations`, `List.lastMaxSign_eq_lastSign_of_maxSignVariations_eq_signVariations`, `List.signVariations_le_of_forall_ne_zero_sign_eq`, `List.maxSignVariations_le_of_forall_ne_zero_sign_eq`.
- Scaling laws: `List.signVariations_map_neg`, `List.maxSignVariations_map_mul_left`, `List.maxSignVariations_map_neg`, `List.firstSign_map_mul_left`, `List.lastSign_map_mul_left`, `List.firstSign_map_neg`, `List.lastSign_map_neg`, `List.firstMaxSign_map_mul_left`, `List.lastMaxSign_map_mul_left`, `List.firstMaxSign_map_neg`, `List.lastMaxSign_map_neg`, `List.firstMaxSign_map_mul_left_of_pos`, `List.firstMaxSign_map_mul_left_of_neg`, `List.lastMaxSign_map_mul_left_of_pos`, `List.lastMaxSign_map_mul_left_of_neg`.
- Alternating subsequences & endpoint rigidity: `List.le_signVariations_iff_exists_strictMono`, `List.le_maxSignVariations_iff_exists_strictMono`, `List.le_maxSignVariations_iff_exists_strictMono_of_exists_ne_zero`, `List.firstMaxSign_and_lastMaxSign_of_maxSignVariations_eq`, `List.pos_iff_firstMaxSign_eq_one_of_maxSignVariations_eq`.
- Limit semicontinuity & witnesses: `List.eventually_signVariations_le_of_tendsto`, `List.signVariations_le_liminf_of_tendsto`, `List.eventually_maxSignVariations_le_of_tendsto`, `List.limsup_maxSignVariations_le_of_tendsto`, `List.exists_list_signVariations_lt_maxSignVariations`, `List.exists_list_zero_mem_maxSignVariations_eq_signVariations`, `List.exists_tendsto_signVariations_and_maxSignVariations_strict`.

**Literature-linked results**

- *theorem, close match* — Proves upper-semicontinuity of maxSignVariations alongside lower-semicontinuity of weak signVariations and constructs converging sequences exhibiting strict inequality. (36 declarations; Fallat & Johnson 2011; Ando 1987)

**Sources**: [Pinkus 2009](https://doi.org/10.1017/cbo9780511691713), *Totally Positive Matrices*; [Fallat & Johnson 2011](https://doi.org/10.23943/princeton/9780691121574.001.0001), *Totally Nonnegative Matrices*; [Ando 1987](https://doi.org/10.1016/0024-3795(87)90313-2), *Totally positive matrices*


### Weak and Strong Sign Variations of Finite Vectors

`PaperLib.Analysis.SignRegularity.SignVariations` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SignRegularity/SignVariations.lean) · 85 public theorems · 9 definitions · 1,467 lines

Flags: 1 formalization caveat

Weak sign variations `S⁻(x)` (`Matrix.weakSignChanges`) and strong sign variations `S⁺(x)` (`Matrix.strongSignChanges`, with `S⁺(0) = n`), endpoint signs (`Matrix.firstNonzeroSign`, `Matrix.lastNonzeroSign`, `Matrix.firstStrongSign`, `Matrix.lastStrongSign`), zero-extension (`Matrix.extendZero`), alternating subsequence characterizations, block sign-partitions, topological semicontinuity over `ℝ`, and concrete benchmark witnesses.

**Main declarations**

- Definitions (`_def`): `Matrix.weakSignChanges`, `Matrix.IsSignCompletion`, `Matrix.strongSignChanges`, `Matrix.firstNonzeroSign`, `Matrix.lastNonzeroSign`, `Matrix.firstStrongSign`, `Matrix.lastStrongSign`, `Matrix.extendZero`.
- Core bounds, zero-count, & endpoint signs: `Matrix.weakSignChanges_zero`, `Matrix.strongSignChanges_zero`, `Matrix.exists_isSignCompletion`, `Matrix.exists_isSignCompletion_strongSignChanges`, `Matrix.weakSignChanges_le_strongSignChanges_of_isSignCompletion`, `Matrix.strongSignChanges_eq_weakSignChanges_of_forall_ne_zero`, `Matrix.weakSignChanges_le_strongSignChanges`, `Matrix.weakSignChanges_le_sub_one`, `Matrix.strongSignChanges_le_sub_one_of_ne_zero`, `Matrix.strongSignChanges_le`, `Matrix.ne_zero_of_strongSignChanges_lt`, `Matrix.card_zero_le_strongSignChanges`, `Matrix.sign_zero_eq_firstStrongSign_of_strongSignChanges`, `Matrix.sign_last_eq_lastStrongSign_of_strongSignChanges`, `Matrix.firstStrongSign_eq_sign_zero_of_ne_zero`, `Matrix.lastStrongSign_eq_sign_last_of_ne_zero`, `Matrix.lastNonzeroSign_eq_pow_mul_firstNonzeroSign`, `Matrix.lastStrongSign_eq_pow_mul_firstStrongSign`, `Matrix.sign_eq_firstNonzeroSign_of_weakSignChanges_eq_zero`.
- Symmetries, subsequences, & zero-extension: `Matrix.weakSignChanges_neg`, `Matrix.strongSignChanges_neg`, `Matrix.weakSignChanges_smul_of_ne_zero`, `Matrix.strongSignChanges_smul_of_ne_zero`, `Matrix.weakSignChanges_rev`, `Matrix.strongSignChanges_rev`, `Matrix.weakSignChanges_single`, `Matrix.weakSignChanges_comp_strictMono_le`, `Matrix.strongSignChanges_comp_strictMono_le`, `Matrix.firstStrongSign_comp_strictMono_eq_of_eq`, `Matrix.lastStrongSign_comp_strictMono_eq_of_eq`, `Matrix.firstNonzeroSign_comp_strictMono_eq_of_eq`, `Matrix.lastNonzeroSign_comp_strictMono_eq_of_eq`, `Matrix.weakSignChanges_extendZero`, `Matrix.firstNonzeroSign_extendZero`, `Matrix.lastNonzeroSign_extendZero`, `Matrix.mulVec_extendZero_comp`.
- Alternating characterizations, block partition, semicontinuity, & witnesses: `Matrix.le_weakSignChanges_iff_exists_strictMono`, `Matrix.le_strongSignChanges_iff_exists_strictMono`, `Matrix.sign_eq_firstStrongSign_of_strongSignChanges_eq`, `Matrix.sign_eq_firstNonzeroSign_of_weakSignChanges_eq`, `Matrix.exists_signBlockPartition`, `Matrix.eventually_weakSignChanges_le_and_strongSignChanges_ge`, `Matrix.weakSignChanges_le_liminf`, `Matrix.limsup_strongSignChanges_le`, `Matrix.eventually_firstStrongSign_eq_firstNonzeroSign`, `Matrix.signVariations_witness_one_zero_negTwo_three`, `Matrix.signVariations_witness_one_zero_one_zero`, `Matrix.signVariations_witness_zero_one_zero`, `Matrix.signVariations_witness_zero_finThree`.

**Literature-linked results**

- *theorem, close match* — Establishes basic ordering S-(x) &lt;= S+(x), invariance under positive scaling, zero-deletion bounds, and concrete sign-variation vector evaluations. (85 declarations; Fallat & Johnson 2011; Ando 1987)

**Sources**: [Pinkus 2009](https://doi.org/10.1017/cbo9780511691713), *Totally Positive Matrices*; [Fallat & Johnson 2011](https://doi.org/10.23943/princeton/9780691121574.001.0001), *Totally Nonnegative Matrices*; [Aissen, Schoenberg & Whitney 1952](https://doi.org/10.1007/bf02786970), *On the generating functions of totally positive sequences I*; [Ando 1987](https://doi.org/10.1016/0024-3795(87)90313-2), *Totally positive matrices*


### Total Negativity and Total Non-Positivity of Matrices

`PaperLib.Analysis.SignRegularity.TotalNegativity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SignRegularity/TotalNegativity.lean) · 52 public theorems · 4 definitions · 497 lines

This module develops order-bounded and rectangular total negativity (`Matrix.IsTotallyNegativeOfOrder`, `Matrix.IsTotallyNegative`) and total non-positivity (`Matrix.IsTotallyNonposOfOrder`, `Matrix.IsTotallyNonposRect`) over ordered commutative rings, along with monotonicity, submatrix, contiguous submatrix, and transpose closure, entry/minor/ determinant sign bounds, order-`1` and order-`min m n` characterizations, constant-`(-1)` sign-regularity bridges, two-sided positive diagonal scaling invariances, and concrete `Fin 2` / `Fin 3` witnesses.

**Main declarations**

- Predicates & closure API: `Matrix.IsTotallyNegativeOfOrder`, `Matrix.IsTotallyNegative`, `Matrix.IsTotallyNonposOfOrder`, `Matrix.IsTotallyNonposRect` (`_def`, `.mono`, `.ofOrder`, `.isTotallyNonposOfOrder`, `.isTotallyNonposRect`, `.submatrix`, `.contiguousSubmatrix`, `.transpose`, `*_transpose_iff`, `.entry_neg`, `.entry_ne_zero`, `.entry_nonpos`, `.pairMinor_neg`, `.det_neg`, `.det_ne_zero`, `.det_nonpos`, `isTotallyNegative_iff_ofOrder`, `isTotallyNonposRect_iff_ofOrder`, `isTotallyNegativeOfOrder_one_iff`, `isTotallyNonposOfOrder_one_iff`).
- Constant-`(-1)` sign-regularity bridges & diagonal scaling: `Matrix.isStrictlySignRegularWith_neg_one_iff_isTotallyNegative`, `Matrix.isSignRegularWith_neg_one_iff_isTotallyNonposRect`, `Matrix.IsTotallyNegative.isStrictlySignRegular`, `Matrix.IsTotallyNonposRect.isSignRegular`, `Matrix.isTotallyNegativeOfOrder_diagonal_mul_mul_diagonal_iff`, `Matrix.isTotallyNegative_diagonal_mul_mul_diagonal_iff`, `Matrix.isTotallyNonposOfOrder_diagonal_mul_mul_diagonal_iff`, `Matrix.isTotallyNonposRect_diagonal_mul_mul_diagonal_iff`.
- Concrete witnesses: `Matrix.exists_isTotallyNegative_finTwo`, `Matrix.exists_isTotallyNegative_finThree`, `Matrix.exists_isTotallyNegativeOfOrder_one_det_pos_finTwo`.

**Literature-linked results**

- *theorem, close match* — Proves positive-diagonal scaling invariance, transposition, and submatrix inheritance together with explicit totally negative 2x2 and 3x3 witnesses. (52 declarations; Pinkus 2009; Fallat & Johnson 2011; Loewner 1955)

**Sources**: [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Pinkus 2009](https://doi.org/10.1017/cbo9780511691713), *Totally Positive Matrices*; [Schoenberg 1947](https://doi.org/10.1073/pnas.33.1.11), *On Totally Positive Functions, LaPlace Integrals and Entire Functions of the LaGuerre-Polya-Schur Type*; [Fallat & Johnson 2011](https://doi.org/10.23943/princeton/9780691121574.001.0001), *Totally Nonnegative Matrices*; [Loewner 1955](https://doi.org/10.1007/bf01187945), *On totally positive matrices*


### Karlin's Variation-Diminishing Theorem for Sign-Regular Matrices

`PaperLib.Analysis.SignRegularity.VariationDiminishing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SignRegularity/VariationDiminishing.lean) · 23 public theorems · 2 definitions · 1,072 lines

Finite-dimensional variation-diminishing theorems for strictly sign-regular, weakly sign-regular, and totally nonnegative matrices (Karlin, *Total Positivity*, Vol. 1, Chapter 3, Theorem 3.1 and Proposition 3.1), proved under standard Lean axioms.

**Main declarations**

- Strictly sign-regular variation diminution over ordered fields: `Matrix.IsStrictlySignRegularOfOrderWith.mulVec_ne_zero`, `Matrix.IsStrictlySignRegularOfOrderWith.strongSignChanges_mulVec_le`, `Matrix.IsStrictlySignRegularOfOrderWith.weakSignChanges_mulVec_le`, `Matrix.IsStrictlySignRegularOfOrderWith.firstNonzeroSign_mulVec_eq_of_eq`, `Matrix.IsStrictlySignRegularOfOrderWith.lastNonzeroSign_mulVec_eq_of_eq`, `Matrix.IsStrictlySignRegularOfOrder.mulVec_ne_zero`, `Matrix.IsStrictlySignRegularOfOrder.strongSignChanges_mulVec_le`, `Matrix.IsStrictlySignRegularOfOrder.weakSignChanges_mulVec_le`, `Matrix.IsTotallyPositiveOfOrder.strongSignChanges_mulVec_le`, `Matrix.IsTotallyPositiveOfOrder.weakSignChanges_mulVec_le`, `Matrix.IsTotallyPositiveOfOrder.firstNonzeroSign_mulVec_eq_of_eq`, `Matrix.IsTotallyPositiveOfOrder.lastNonzeroSign_mulVec_eq_of_eq`.
- Weak sign-regular variation diminution over `ℝ` via Gantmacher–Krein density: `Matrix.IsSignRegularOfOrderWith.weakSignChanges_mulVec_le`, `Matrix.IsSignRegularOfOrder.weakSignChanges_mulVec_le`, `Matrix.IsSignRegularOfOrderWith.firstNonzeroSign_mulVec_eq_of_eq`, `Matrix.IsSignRegularOfOrderWith.lastNonzeroSign_mulVec_eq_of_eq`.
- Totally nonnegative corollaries and monotonicity preservation over `ℝ`: `Matrix.IsTotallyNonnegOfOrder.weakSignChanges_mulVec_le`, `Matrix.IsTotallyNonnegOfOrder.firstNonzeroSign_mulVec_eq_of_eq`, `Matrix.IsTotallyNonnegOfOrder.lastNonzeroSign_mulVec_eq_of_eq`, `Matrix.IsTotallyNonnegOfOrder.monotone_mulVec`, `Matrix.IsTotallyNonnegOfOrder.antitone_mulVec`.
- Concrete benchmark witnesses on `Fin 3` and `Fin 4`: `Matrix.variationDiminishing_witness_alt_finThree`, `Matrix.variationDiminishing_witness_monotone_finFour`.

**Literature-linked results**

- *theorem, close match* — Proves S+(Ax) &lt;= S-(x) and S-(Ax) &lt;= S-(x), characterizes endpoint sign preservation under equality, and establishes monotonicity preservation for totally nonnegative transformations. (23 declarations; Pinkus 2009; Schoenberg 1948; Brown, Johnstone & Macgibbon 1981)

**Sources**: [Fallat & Johnson 2011](https://doi.org/10.23943/princeton/9780691121574.001.0001), *Totally Nonnegative Matrices*; [Pinkus 2009](https://doi.org/10.1017/cbo9780511691713), *Totally Positive Matrices*; [Schoenberg 1948](https://doi.org/10.1073/pnas.34.4.164), *On Variation-Diminishing Integral Operators of the Convolution Type*; [Brown, Johnstone & Macgibbon 1981](https://doi.org/10.1080/01621459.1981.10477730), *Variation Diminishing Transformations: A Direct Approach to Total Positivity and its Statistical Applications*


