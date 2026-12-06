# Interlacing

Area `PaperLib.Analysis.Interlacing` of DeepMind's PaperLib: 15 modules, 589 public theorems, 63 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 82 | Real-Rooted Polynomials, Sorted Root Vectors, and Brändén Interlacing |
| `ChudnovskySeymour` | 21 | Chudnovsky–Seymour Compatibility Criterion |
| `ComplexLine` | 50 | Complex-Line Root Interlacing |
| `DifferentialRecurrence` | 34 | Differential Recurrences, Derivative Interlacing, and Fisk's Root-Deletion Identity |
| `EulerianStep` | 38 | Hirzebruch and Eulerian Differential Step Operators, Power Series Law, and Frobenius's Theorem |
| `GammaPositive` | 79 | `γ`-Expansions and Strict `γ`-Positivity of Real-Rooted Polynomials |
| `Hadamard` | 36 | Hadamard Products and Borel Transforms of Nonpositive Real-Rooted Polynomials |
| `LiuWang` | 15 | Liu–Wang's Interlacing Theorem |
| `Obreschkoff` | 26 | Coprime Reduction, Sign Alternation, Wronskian Positivity, and Obreschkoff's Theorem |
| `PochhammerTransform` | 62 | Basis Transformations, Pochhammer Operators, and Triangular Matrices |
| `RectConvolution` | 47 | Gribinski–Marcus Rectangular Additive Convolution of Polynomials |
| `StrictULC` | 32 | Strict Newton Ultra-Log-Concavity for Simple Negative-Rooted Polynomials |
| `Veronese` | 14 | Zhang's Veronese / $k$-Dilation Real-Rootedness Theorem |
| `Wagner` | 42 | Wagner's Lemma, Brändén–Saud Interlacing, and Brändén's $2 \times 2$ Matrix Theorem |
| `WagnerDiamond` | 11 | Wagner's Hadamard-Product Real-Rootedness Theorem |

### Real-Rooted Polynomials, Sorted Root Vectors, and Brändén Interlacing

`PaperLib.Analysis.Interlacing.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Interlacing/Basic.lean) · 82 public theorems · 6 definitions · 629 lines

Foundational definitions and algebraic properties of positive-leading and nonpositive real-rooted polynomials over `ℝ`, descending sorted root vectors, `HasInterlacingRoots`, Brändén's interlacing relation `f ≪ g`, and interlacing sequences `IsInterlacingSeq`.

**Main declarations**

- `IsPosLeadRealRooted`, `IsNonposRealRooted`, nonnegative-coefficient helpers (`coeff_add_nonneg`, `coeff_mul_nonneg`, `coeff_X_mul_nonneg`, `leadingCoeff_pos_of_coeff_nonneg`, `add_ne_zero_of_coeff_nonneg_of_ne_zero`, `leadingCoeff_add_pos_of_coeff_nonneg`, `eval_pos_of_coeff_nonneg`, `IsPosLeadRealRooted.isNonposRealRooted_of_coeff_nonneg`)
- `sortedRootsDesc`, `HasInterlacingRoots`, `hasInterlacingRoots_iff_count_ge`, `hasInterlacingRoots_mul_iff`, `BrandenInterlaces`, `brandenInterlaces_mul_iff_of_isPosLeadRealRooted`, `IsInterlacingSeq`

**Sources**: [Marden 1949](https://doi.org/10.1090/surv/003), *Geometry of Polynomials*; [Rahman & Schmeisser 2002](https://doi.org/10.1093/oso/9780198534938.001.0001), *Analytic Theory of Polynomials*; [Möller & Pivovarchik 2015](https://doi.org/10.1007/978-3-319-17070-1), *Spectral Theory of Operator Pencils, Hermite-Biehler Functions, and their Applications*; [Liu & Wang 2006](https://doi.org/10.1016/j.aam.2006.02.003), *A unified approach to polynomial sequences with only real zeros*; [Wang & Yeh 2004](https://doi.org/10.1016/j.jcta.2004.07.008), *Polynomials with real zeros and Pólya frequency sequences*; [Brenti 1989](https://doi.org/10.1090/memo/0413), *Unimodal, log-concave and Pólya frequency sequences in combinatorics*


### Chudnovsky–Seymour Compatibility Criterion

`PaperLib.Analysis.Interlacing.ChudnovskySeymour` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Interlacing/ChudnovskySeymour.lean) · 21 public theorems · 4 definitions · 1,468 lines

Characterization of finite compatible families of positive-leading real-rooted polynomials: a finite family `(p i)_{i ∈ s}` has all nontrivial nonnegative linear combinations nonzero and real-rooted if and only if the family admits a common positive-leading real-rooted interleaver `h` (`p i ≪ h` for all `i ∈ s`).

**Main declarations**

- `Polynomial.IsCompatiblePair`, `Polynomial.isCompatiblePair_iff_splits_of_pos_leadingCoeff`, `Polynomial.IsCompatibleFamily`, `Polynomial.IsCompatibleFamily.pair`, `Polynomial.isCompatiblePair_iff_isCompatibleFamily_finTwo`, `Polynomial.HasCommonInterleaver`: definitions of compatible pairs, compatible finite families, and common interleavers.
- `Polynomial.natDegree_le_succ_of_compatiblePair`: compatible positive-leading real-rooted polynomials satisfy `p.natDegree ≤ q.natDegree + 1`.
- `Polynomial.sortedRootsDesc_le_of_compatiblePair`: compatible positive-leading real-rooted polynomials satisfy `p.sortedRootsDesc[k] ≤ q.sortedRootsDesc[k - 1]`.
- `Polynomial.chudnovskySeymour_iff`, `Polynomial.chudnovskySeymour_iff_hasCommonInterleaver`, `Polynomial.isCompatiblePair_iff_exists_commonInterleaver`: main equivalence proved under standard Lean axioms.
- `Polynomial.isCompatiblePair_quad_witness`, `Polynomial.not_brandenInterlaces_quad_witness`, `Polynomial.not_isCompatiblePair_one_X_sq`, `Polynomial.not_isCompatiblePair_neg_opposite`: nontrivial compatibility and sharpness witnesses.

**Sources**: [Rahman & Schmeisser 2002](https://doi.org/10.1093/oso/9780198534938.001.0001), *Analytic Theory of Polynomials*; [Marden 1949](https://doi.org/10.1090/surv/003), *Geometry of Polynomials*; [Petersen 2015](https://doi.org/10.1007/978-1-4939-3091-3), *Eulerian Numbers*; [Chudnovsky & Seymour 2006](https://doi.org/10.1016/j.jctb.2006.06.001), *The roots of the independence polynomial of a clawfree graph*; [Liu & Wang 2006](https://doi.org/10.1016/j.aam.2006.02.003), *A unified approach to polynomial sequences with only real zeros*; [Brändén & Solus 2019](https://doi.org/10.1093/imrn/rnz059), *Symmetric Decompositions and Real-Rootedness*


### Complex-Line Root Interlacing

`PaperLib.Analysis.Interlacing.ComplexLine` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Interlacing/ComplexLine.lean) · 50 public theorems · 6 definitions · 743 lines

Develops root interlacing along an arbitrary real affine line `L = β + ℝ · γ` (`γ ≠ 0`) in the complex plane `ℂ`, including real line coordinates `lineCoord`, ascending sorted root-coordinate lists `sortedLineCoords`, complex-line interlacing `IsLineInterlacedBy` and interlacing sequences `IsLineInterlacingSeq`, strict-monotonicity and strict-antitonicity root criteria, affine reparametrization invariances, equivalence bridges to `HasInterlacingRoots` and `BrandenInterlaces` on `ℝ[X]`, and positive/negative benchmarks on the critical line `Re(z) = -1 / 2`.

**Main declarations**

- Complex lines and root coordinates (`complexLine`, `mem_complexLine_iff_im_div_eq_zero`, `mem_complexLine_neg_half_I_iff`, `lineCoord`, `lineCoord_add_real_mul`, `eq_add_lineCoord_mul_of_mem_complexLine`, `sortedLineCoords`, `length_sortedLineCoords_eq_natDegree`, `sortedLineCoords_eq_map_of_strictMono`)
- Complex-line interlacing (`IsLineInterlacedBy`, `isLineInterlacedBy_of_strictMono`, `isLineInterlacedBy_of_strictAnti`, `isLineInterlacedBy_neg_dir`, `isLineInterlacedBy_shift`, `isLineInterlacedBy_smul_dir`, `isLineInterlacedBy_C_mul_iff`, `IsLineInterlacingSeq`)
- Real-axis and affine pullback bridges (`isLineInterlacedBy_zero_one_map_iff_hasInterlacingRoots`, `isLineInterlacedBy_zero_one_map_iff_brandenInterlaces`, `isLineInterlacedBy_comp_iff`, `isLineInterlacedBy_iff_hasInterlacingRoots_of_comp_eq`, `isLineInterlacedBy_iff_brandenInterlaces_of_comp_eq`)
- Critical-line witnesses (`isLineInterlacedBy_criticalLine_quad_linear`, `not_isLineInterlacedBy_criticalLine_quad_shiftedLinear`)

**Sources**: [Marden 1949](https://doi.org/10.1090/surv/003), *Geometry of Polynomials*; [Rahman & Schmeisser 2002](https://doi.org/10.1093/oso/9780198534938.001.0001), *Analytic Theory of Polynomials*; [Möller & Pivovarchik 2015](https://doi.org/10.1007/978-3-319-17070-1), *Spectral Theory of Operator Pencils, Hermite-Biehler Functions, and their Applications*; [Liu & Wang 2006](https://doi.org/10.1016/j.aam.2006.02.003), *A unified approach to polynomial sequences with only real zeros*; [Wang & Yeh 2004](https://doi.org/10.1016/j.jcta.2004.07.008), *Polynomials with real zeros and Pólya frequency sequences*; [Brenti 1989](https://doi.org/10.1090/memo/0413), *Unimodal, log-concave and Pólya frequency sequences in combinatorics*


### Differential Recurrences, Derivative Interlacing, and Fisk's Root-Deletion Identity

`PaperLib.Analysis.Interlacing.DifferentialRecurrence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Interlacing/DifferentialRecurrence.lean) · 34 public theorems · 4 definitions · 771 lines

Real-rootedness and interlacing tools under standard Lean axioms:

1. **Gauss–Lucas / Rolle derivative interlacing**: for any positive-leading real-rooted polynomial `p ∈ ℝ[X]` of degree at least `1`, its derivative `p'` is positive-leading real-rooted and interlaces `p` (`p' ≪ p`).
2. **Liu–Wang differential-recurrence theorem**: a sequence of polynomials with nonnegative coefficients and degree increasing by `1` at each step satisfying `P_{n+1}(X) = (a_{n+1} X + b_{n+1}) P_n(X) + X (c_{n+1} X + d_{n+1}) P_n'(X)` with `c_{n+1} ≤ 0`, `d_{n+1} ≥ 0`, and `(P 0).Splits` consists of nonpositive real-rooted polynomials with `P_n ≪ P_{n+1}` for all `n`. A sharpness counterexample shows that the base splitting hypothesis `(P 0).Splits` cannot be omitted.
3. **Positive-root factorization**: every nonpositive real-rooted polynomial `f ∈ ℝ[X]` with `f(0) = 1` factors as `∏ i, (1 + r_i X)` with strictly positive `r_i`, and conversely any finite product of factors `1 + r_i X` (`r_i > 0`) is nonpositive real-rooted.
4. **Fisk's iterated root-deletion identity**: over any commutative ring `R`, the weighted root-deletion sums `G_j(X) = ∑_{|I| = j} (∏_{i ∈ I} (1 + r_i)) ∏_{i ∉ I} (1 + r_i X)` satisfy the differential recurrence `(j + 1) G_{j+1}(X) = (n - j) G_j(X) + (1 - X) G_j'(X)` for all `j : ℕ` (both sides vanishing for `j > n`).

**Main declarations**

- `Polynomial.IsPosLeadRealRooted.natDegree_derivative`, `Polynomial.IsPosLeadRealRooted.derivative`, `Polynomial.IsPosLeadRealRooted.derivative_brandenInterlaces`, `Polynomial.IsNonposRealRooted.derivative`
- `Polynomial.isNonposRealRooted_and_brandenInterlaces_of_differentialRecurrence`, `Polynomial.isNonposRealRooted_of_differentialRecurrence`, `Polynomial.splits_of_differentialRecurrence`, `Polynomial.brandenInterlaces_of_differentialRecurrence`, `Polynomial.exists_differentialRecurrence_not_splits_without_base`
- `Polynomial.isNonposRealRooted_prod_one_add_C_mul_X`, `Polynomial.exists_pos_factors_of_isNonposRealRooted_eval_zero_one`
- `Polynomial.rootDeletionPoly`, `Polynomial.rootDeletionFactor`, `Polynomial.rootDeletionWeight`, `Polynomial.rootDeletionSum`, `Polynomial.rootDeletionSum_succ_eq`, `Polynomial.rootDeletionSum_one_eq`, `Polynomial.two_mul_rootDeletionSum_two_eq`

**Sources**: [Marden 1949](https://doi.org/10.1090/surv/003), *Geometry of Polynomials*; [Rahman & Schmeisser 2002](https://doi.org/10.1093/oso/9780198534938.001.0001), *Analytic Theory of Polynomials*; [Möller & Pivovarchik 2015](https://doi.org/10.1007/978-3-319-17070-1), *Spectral Theory of Operator Pencils, Hermite-Biehler Functions, and their Applications*; [Liu & Wang 2006](https://doi.org/10.1016/j.aam.2006.02.003), *A unified approach to polynomial sequences with only real zeros*; [Wang & Yeh 2004](https://doi.org/10.1016/j.jcta.2004.07.008), *Polynomials with real zeros and Pólya frequency sequences*; [Brenti 1989](https://doi.org/10.1090/memo/0413), *Unimodal, log-concave and Pólya frequency sequences in combinatorics*


### Hirzebruch and Eulerian Differential Step Operators, Power Series Law, and Frobenius's Theorem

`PaperLib.Analysis.Interlacing.EulerianStep` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Interlacing/EulerianStep.lean) · 38 public theorems · 3 definitions · 625 lines

This module develops the Hirzebruch differential step operator $$ \mathcal{H}_a(q)(X) = (1 + a X) q(X) + X (1 - X) q'(X) $$ and the Eulerian differential step operator $$ \mathcal{E}_c(p)(X) = X \bigl((1 - X) p'(X) + c p(X)\bigr) $$ over commutative rings and ordered rings, establishes the formal power series Euler-operator law connecting multiplication of coefficients by $m$ to $\mathcal{E}_{d + 1}$ on rational generating series with denominator $(1 - X)^{d + 1}$, proves that $\mathcal{H}_a$ preserves simple strictly negative real roots (`Polynomial.HasSimpleNegRoots`) with Brändén interlacing whenever $\deg q < a$, and deduces Frobenius's theorem that every Hirzebruch–Eulerian polynomial $p_m(X)$ ($m \ge 1$) has simple strictly negative real roots.

**Main declarations**

- `Polynomial.hirzebruchDerivStep`, `Polynomial.hirzebruchDerivStep_def`, `Polynomial.eval_hirzebruchDerivStep`, `Polynomial.coeff_hirzebruchDerivStep`, `Polynomial.map_hirzebruchDerivStep`: the Hirzebruch differential step operator $(1 + a X) q + X (1 - X) q'$ and its evaluation, coefficient, and ring-map identities.
- `Polynomial.eulerianDerivStep`, `Polynomial.eulerianDerivStep_def`, `Polynomial.eval_eulerianDerivStep`, `Polynomial.coeff_eulerianDerivStep`, `Polynomial.map_eulerianDerivStep`, `Polynomial.eulerianDerivStep_X_mul`: the Eulerian differential step operator $X ((1 - X) p' + c p)$ and the intertwining identity $\mathcal{E}_{a + 1}(X q) = X \mathcal{H}_a(q)$.
- `Polynomial.natDegree_hirzebruchDerivStep`, `Polynomial.leadingCoeff_hirzebruchDerivStep`, `Polynomial.coeff_hirzebruchDerivStep_nonneg`, `Polynomial.natDegree_eulerianDerivStep`, `Polynomial.leadingCoeff_eulerianDerivStep`, `Polynomial.coeff_eulerianDerivStep_nonneg`: exact degree, leading coefficient, and coefficient nonnegativity laws over strict ordered commutative rings.
- `PowerSeries.one_sub_X_pow_mul_mk_mul_coeff`: formal power series Euler-operator law transforming $(1 - X)^{d + 1} F(X) = p(X)$ into $(1 - X)^{d + 2} \sum_{m \ge 0} m [X^m] F(X) X^m = \mathcal{E}_{d + 1}(p)(X)$.
- `Polynomial.HasSimpleNegRoots.brandenInterlaces_hirzebruchDerivStep`, `Polynomial.HasSimpleNegRoots.hirzebruchDerivStep`, `Polynomial.isNonposRealRooted_eulerianDerivStep`: preservation of Brändén interlacing, simple negative real roots, and nonpositive real-rootedness under the differential step operators.
- `Polynomial.hasSimpleNegRoots_hirzebruchEulerianPoly`, `Polynomial.brandenInterlaces_hirzebruchEulerianPoly_succ`, `Polynomial.isNonposRealRooted_X_mul_hirzebruchEulerianPoly`, `Polynomial.natDegree_hirzebruchDerivStep_self_lt`, `Polynomial.not_isPosLeadRealRooted_hirzebruchDerivStep_zero`: Frobenius's real-rootedness theorem for Eulerian polynomials and boundary sharpness counterexamples at $a \le \deg q$.

**Sources**: [Petersen 2015](https://doi.org/10.1007/978-1-4939-3091-3), *Eulerian Numbers*; [Rahman & Schmeisser 2002](https://doi.org/10.1093/oso/9780198534938.001.0001), *Analytic Theory of Polynomials*; [Beck & Robins 2015](https://doi.org/10.1007/978-1-4939-2969-6), *Computing the Continuous Discretely*; [Haglund & Visontai 2012](https://doi.org/10.1016/j.ejc.2011.10.007), *Stable multivariate Eulerian polynomials and generalized Stirling permutations*; [Shareshian & Wachs 2019](https://doi.org/10.4310/joc.2020.v11.n1.a1), *Gamma-positivity of variations of Eulerian polynomials*; [Brenti 1989](https://doi.org/10.1090/memo/0413), *Unimodal, log-concave and Pólya frequency sequences in combinatorics*


### `γ`-Expansions and Strict `γ`-Positivity of Real-Rooted Polynomials

`PaperLib.Analysis.Interlacing.GammaPositive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Interlacing/GammaPositive.lean) · 79 public theorems · 4 definitions · 1,270 lines

Flags: 1 formalization caveat

General, domain-agnostic theory of polynomial-indexed `γ`-expansions (`Polynomial.gammaPolyExpand`) compatible with `Polynomial.gammaBasis` and `Polynomial.gammaExpand` (`PaperLib.Algebra.Polynomial.GammaPositivity`), unique `γ`-expansions of fixed-degree reciprocal polynomials over commutative rings (`Polynomial.polyGammaCoeff`, `Polynomial.polyGamma`), extensions of `Polynomial.IsGammaPositiveAt` (`γ`-positivity / `γ`-nonnegativity) to `Polynomial.IsReciprocalAt`, `polyGammaCoeff`, `Polynomial.isLefschetzAt_gammaBasis`, and Charney–Davis inequalities (`Polynomial.IsGammaPositiveAt.charneyDavis_nonneg`), strict `γ`-positivity (`Polynomial.IsStrictGammaPositiveAt`), reciprocal root pairing into quadratic factors `(1 + X) ^ 2 + C δ * X`, elementary symmetric `γ`-coefficient formulas, strict `γ`-positivity for self-reciprocal polynomials with simple negative real roots, and Brändén–Gal `γ`-positivity for nonpositive real-rooted reciprocal polynomials.

**Main declarations**

- `Polynomial.gammaPolyExpand`, `Polynomial.gammaPolyExpand_def`, `Polynomial.gammaPolyExpand_eq_gammaExpand`, `Polynomial.isReciprocalAt_gammaBasis`, `Polynomial.isReciprocalAt_gammaPolyExpand`, `Polynomial.isReciprocalAt_gammaExpand`, `Polynomial.gammaPolyExpand_X_mul`, `Polynomial.one_add_X_mul_gammaPolyExpand`, `Polynomial.gammaPolyExpand_mul`, `Polynomial.gammaPolyExpand_prod`, `Polynomial.map_gammaPolyExpand`: polynomial-indexed degree-`n` `γ`-expansion operator over semirings and commutative semirings, compatible with `Polynomial.gammaBasis` and `Polynomial.gammaExpand`.
- `Polynomial.polyGammaCoeff`, `Polynomial.polyGamma`, `Polynomial.map_polyGammaCoeff`, `Polynomial.map_polyGamma`, `Polynomial.eq_zero_of_gammaPolyExpand_eq_zero`, `Polynomial.gammaPolyExpand_injective`, `Polynomial.gammaPolyExpand_polyGamma_of_isReciprocalAt`, `Polynomial.eq_polyGamma_of_gammaPolyExpand_eq`, `Polynomial.polyGamma_mul`, `Polynomial.eval_neg_one_gammaPolyExpand_even`, `Polynomial.IsReciprocalAt.eval_neg_one_even`: triangular `γ`-coefficient extraction, existence/uniqueness of `γ`-expansions, multiplicativity, and the Charney–Davis identity.
- `Polynomial.IsGammaPositiveAt.isReciprocalAt`, `Polynomial.isGammaPositiveAt_iff_exists_gammaPolyExpand`, `Polynomial.isGammaPositiveAt_iff_polyGammaCoeff_nonneg`, `Polynomial.IsGammaPositiveAt.polyGammaCoeff_nonneg`, `Polynomial.isLefschetzAt_gammaBasis`, `Polynomial.IsGammaPositiveAt.charneyDavis_nonneg`, `Polynomial.IsStrictGammaPositiveAt`, `Polynomial.IsStrictGammaPositiveAt.isGammaPositiveAt`, `Polynomial.IsStrictGammaPositiveAt.coeff_pos`, `Polynomial.IsStrictGammaPositiveAt.charneyDavis_pos`, `Polynomial.IsStrictGammaPositiveAt.mul_of_even`: `polyGammaCoeff` characterization of `Polynomial.IsGammaPositiveAt`, strict `γ`-positivity, Charney–Davis inequalities, and even-degree product closure.
- `Polynomial.IsSelfReciprocal.eval_neg_one_ne_zero_of_even_of_nodup_roots`, `Polynomial.gammaPolyExpand_two_one_add_C_mul_X`, `Polynomial.polyGammaCoeff_two_mul_C_mul_prod_quad`, `Polynomial.X_add_C_mul_X_add_C_inv_eq`: even-degree `-1` non-vanishing under simple roots, quadratic reciprocal pairs, and elementary symmetric `γ`-coefficients.
- `Polynomial.HasSimpleNegRoots.exists_lam_eq_prod_reciprocal_pair`, `Polynomial.HasSimpleNegRoots.exists_pos_eq_gammaPolyExpand_prod`, `Polynomial.HasSimpleNegRoots.isStrictGammaPositiveAt`, `Polynomial.IsNonposRealRooted.isGammaPositiveAt`: reciprocal root pairing and strict `γ`-positivity for simple negative-rooted self-reciprocal polynomials, and Brändén–Gal `γ`-positivity for nonpositive real-rooted reciprocal polynomials, together with benchmark and hypothesis-sharpness witnesses.

**Sources**: [Petersen 2015](https://doi.org/10.1007/978-1-4939-3091-3), *Eulerian Numbers*; [Rahman & Schmeisser 2002](https://doi.org/10.1093/oso/9780198534938.001.0001), *Analytic Theory of Polynomials*; [Beck & Robins 2015](https://doi.org/10.1007/978-1-4939-2969-6), *Computing the Continuous Discretely*; [Shareshian & Wachs 2019](https://doi.org/10.4310/joc.2020.v11.n1.a1), *Gamma-positivity of variations of Eulerian polynomials*; [Brändén & Solus 2019](https://doi.org/10.1093/imrn/rnz059), *Symmetric Decompositions and Real-Rootedness*; [Haglund & Visontai 2012](https://doi.org/10.1016/j.ejc.2011.10.007), *Stable multivariate Eulerian polynomials and generalized Stirling permutations*


### Hadamard Products and Borel Transforms of Nonpositive Real-Rooted Polynomials

`PaperLib.Analysis.Interlacing.Hadamard` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Interlacing/Hadamard.lean) · 36 public theorems · 5 definitions · 1,455 lines

Defines the coefficientwise Hadamard product `Polynomial.hadamardProd` over any semiring and the exponential Borel transform `Polynomial.borelTransform` over `ℝ`, and proves the strict Garloff–Wagner Hadamard product theorem for nonpositive real-rooted polynomials:

1. **Hadamard product API**: algebraic properties (`hadamardProd_comm`, `hadamardProd_assoc`, bilinearity, scalar/monomial/$X$-shift laws, degree bounds, `hadamardProd_map`, `hadamardProd_eq_sum_range`, `eval_zero_hadamardProd`, `coeff_hadamardProd_nonneg`).
2. **Borel transform**: preserves `IsNonposRealRooted` and makes every nonzero root simple (`borelTransform_isNonposRealRooted`, `borelTransform_rootMultiplicity_le_one`), proved via a one-variable Rolle root-counting lemma for `C β * P + C c * P.derivative`.
3. **Strict Garloff–Wagner theorem**: if `p` and `q` are nonpositive real-rooted with `p.hadamardProd q ≠ 0`, then `p.hadamardProd q` is nonpositive real-rooted and every nonzero root is simple (`hadamardProd_isNonposRealRooted`, `hadamardProd_rootMultiplicity_le_one`, `hadamardProd_roots_nodup_of_eval_zero_ne_zero`, `hadamardProd_strict_garloff_wagner`).
4. **Non-vacuity and sharpness witnesses**: simple negative roots for `(X + 1)^2 ⊙ (X + 1)^2`, double root at `0` for `X^2 ⊙ X^2`, failure without real-rootedness for `(X^2 + 1) ⊙ (X^2 + 1)`, and failure for mixed-sign real-rooted factors `(X^2 - 1) ⊙ (X^2 - 1)`.

**Main declarations**

- `Polynomial.hadamardProd`, `Polynomial.hadamardProd_def`, `Polynomial.coeff_hadamardProd`, `Polynomial.hadamardProd_comm`, `Polynomial.hadamardProd_assoc`, `Polynomial.hadamardProd_zero_left`, `Polynomial.hadamardProd_zero_right`, `Polynomial.hadamardProd_add_left`, `Polynomial.hadamardProd_add_right`, `Polynomial.hadamardProd_C_mul_left`, `Polynomial.hadamardProd_C_mul_right`, `Polynomial.hadamardProd_monomial_left`, `Polynomial.hadamardProd_monomial_right`, `Polynomial.hadamardProd_X_mul_X_mul`, `Polynomial.natDegree_hadamardProd_le_left`, `Polynomial.natDegree_hadamardProd_le_right`, `Polynomial.hadamardProd_map`, `Polynomial.hadamardProd_eq_sum_range`, `Polynomial.eval_zero_hadamardProd`, `Polynomial.coeff_hadamardProd_nonneg`
- `Polynomial.borelTransform`, `Polynomial.borelTransform_def`, `Polynomial.coeff_borelTransform`, `Polynomial.natDegree_borelTransform`, `Polynomial.borelTransform_ne_zero`, `Polynomial.borelTransform_isNonposRealRooted`, `Polynomial.borelTransform_rootMultiplicity_le_one`
- `Polynomial.hadamardProd_isNonposRealRooted`, `Polynomial.hadamardProd_rootMultiplicity_le_one`, `Polynomial.hadamardProd_roots_nodup_of_eval_zero_ne_zero`, `Polynomial.hadamardProd_strict_garloff_wagner`
- `Polynomial.hadamardProd_X_add_one_sq_witness`, `Polynomial.hadamardProd_X_sq_origin_sharpness`, `Polynomial.not_isPosLeadRealRooted_hadamardProd_X_sq_add_one`, `Polynomial.not_isPosLeadRealRooted_hadamardProd_X_sq_sub_one`

**Sources**: [Marden 1949](https://doi.org/10.1090/surv/003), *Geometry of Polynomials*; [Rahman & Schmeisser 2002](https://doi.org/10.1093/oso/9780198534938.001.0001), *Analytic Theory of Polynomials*; [Bhatia 1997](https://doi.org/10.1007/978-1-4612-0653-8), *Matrix Analysis*; [Wagner 1992](https://doi.org/10.1016/0022-247x(92)90261-b), *Total positivity of Hadamard products*; [Garloff & Wagner 1996](https://doi.org/10.1006/jmaa.1996.0348), *Hadamard Products of Stable Polynomials Are Stable*; [Fallat, Johnson & Sokal 2017](https://doi.org/10.1016/j.laa.2017.01.013), *Total positivity of sums, Hadamard products and Hadamard powers: Results and counterexamples*


### Liu–Wang's Interlacing Theorem

`PaperLib.Analysis.Interlacing.LiuWang` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Interlacing/LiuWang.lean) · 15 public theorems · 0 definitions · 578 lines

Proof of Liu–Wang's interlacing criterion for polynomial linear combinations `F = a f + b g` and `G = c f + d g` of interlacing real-rooted polynomials `g ≪ f`, together with the dual weak sign-alternation criterion (`≥ 0`) for `g ≪ f`.

**Main declarations**

- `brandenInterlaces_right_of_eval_sortedRootsDesc_sign_nonneg`: dual weak sign-alternation criterion (`≥ 0`) for `g ≪ f` when `g` has simple roots.
- `brandenInterlaces_of_det_nonneg_of_const_left`, `isPosLeadRealRooted_left_of_det_nonneg_of_const_left`, `isPosLeadRealRooted_right_of_det_nonneg_of_const_left`, `brandenInterlaces_only_of_det_nonneg_of_const_left`: Case 1 of Liu–Wang's theorem (`c` is a positive constant and `deg G ≤ deg g + 1`).
- `brandenInterlaces_of_det_nonneg_of_const_right`, `isPosLeadRealRooted_left_of_det_nonneg_of_const_right`, `isPosLeadRealRooted_right_of_det_nonneg_of_const_right`, `brandenInterlaces_only_of_det_nonneg_of_const_right`: Case 2 of Liu–Wang's theorem (`d` is a positive constant and `deg G ≤ deg f`).
- `brandenInterlaces_of_liuWang`, `splits_left_of_liuWang`, `splits_right_of_liuWang`, `brandenInterlaces_only_of_liuWang`: unified Liu–Wang interlacing theorem and projections.

**Sources**: [Marden 1949](https://doi.org/10.1090/surv/003), *Geometry of Polynomials*; [Rahman & Schmeisser 2002](https://doi.org/10.1093/oso/9780198534938.001.0001), *Analytic Theory of Polynomials*; [Petersen 2015](https://doi.org/10.1007/978-1-4939-3091-3), *Eulerian Numbers*; [Liu & Wang 2006](https://doi.org/10.1016/j.aam.2006.02.003), *A unified approach to polynomial sequences with only real zeros*; [Wang & Yeh 2004](https://doi.org/10.1016/j.jcta.2004.07.008), *Polynomials with real zeros and Pólya frequency sequences*; [Brenti 1989](https://doi.org/10.1090/memo/0413), *Unimodal, log-concave and Pólya frequency sequences in combinatorics*


### Coprime Reduction, Sign Alternation, Wronskian Positivity, and Obreschkoff's Theorem

`PaperLib.Analysis.Interlacing.Obreschkoff` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Interlacing/Obreschkoff.lean) · 26 public theorems · 1 definitions · 1,113 lines

Develops coprime reduction, root sign-alternation criteria, polynomial Wronskian positivity, positive-cone interlacing, and Obreschkoff's theorem characterizing interlacing via real-rooted linear combinations.

**Main declarations**

- Coprime reduction (`exists_isCoprime_factor_of_isPosLeadRealRooted`) and sign alternation (`eval_sortedRootsDesc_sign_nonneg_of_brandenInterlaces`, `eval_sortedRootsDesc_sign_pos_of_brandenInterlaces_of_isCoprime`, `eval_sortedRootsDesc_right_sign_pos_of_brandenInterlaces_of_isCoprime`, `eval_derivative_sortedRootsDesc_sign_pos`, `brandenInterlaces_of_eval_sortedRootsDesc_sign`, `brandenInterlaces_right_of_eval_sortedRootsDesc_sign`, `brandenInterlaces_of_eval_sortedRootsDesc_sign_nonneg`)
- Interlacing polynomial Wronskian (`interlacingWronskian`, `interlacingWronskian_eq_wronskian_swap`, `interlacingWronskian_eq_neg_wronskian`, `interlacingWronskian_eq_sum_sq_of_nodup`, `interlacingWronskian_eval_pos_of_brandenInterlaces_of_isCoprime`, `interlacingWronskian_eval_nonneg_of_brandenInterlaces`, `brandenInterlaces_of_interlacingWronskian_eval_nonneg`)
- Positive-cone interlacing (`brandenInterlaces_linearCombination_of_nonneg`) and Obreschkoff's theorem (`splits_linearCombination_iff_brandenInterlaces_or`, `splits_linearCombination_iff_hasInterlacingRoots_or`)

**Sources**: [Marden 1949](https://doi.org/10.1090/surv/003), *Geometry of Polynomials*; [Rahman & Schmeisser 2002](https://doi.org/10.1093/oso/9780198534938.001.0001), *Analytic Theory of Polynomials*; [Möller & Pivovarchik 2015](https://doi.org/10.1007/978-3-319-17070-1), *Spectral Theory of Operator Pencils, Hermite-Biehler Functions, and their Applications*; [Borcea & Brändén 2009](https://doi.org/10.1007/s00222-009-0189-3), *The Lee-Yang and Pólya-Schur programs. I. Linear operators preserving stability*; [Borcea & Brändén 2009](https://doi.org/10.4007/annals.2009.170.465), *Pólya-Schur master theorems for circular domains and their boundaries*; [Borcea & Brändén 2009](https://doi.org/10.1002/cpa.20295), *The Lee-Yang and Pólya-Schur programs. II. Theory of stable polynomials and applications*; [Liu & Wang 2006](https://doi.org/10.1016/j.aam.2006.02.003), *A unified approach to polynomial sequences with only real zeros*


### Basis Transformations, Pochhammer Operators, and Triangular Matrices

`PaperLib.Analysis.Interlacing.PochhammerTransform` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Interlacing/PochhammerTransform.lean) · 62 public theorems · 11 definitions · 1,278 lines

Formalizes polynomial basis transformations, infinite lower-triangular matrix multiplication and row generating polynomials, Brenti's falling-factorial real-rootedness theorem (F. Brenti, *Mem. Amer. Math. Soc.* 413, 1989) with its Stirling second-kind exponential generating function and basis transformation, and the Su--Yang--Zhang simple-root preservation theorem for generalized ascending Pochhammer bases (X.-T. Su, D.-Y. Yang, and W.-W. Zhang, *Australas. J. Combin.* 56, 2013).

**Main declarations**

- `Polynomial.SplitsNonpos`, `Polynomial.basisTransform`, `Polynomial.basisTransform_comp`, `Matrix.triMul`, `Matrix.triPow`, `Matrix.rowGenPoly`, `Matrix.rowGenPoly_triMul`, `Matrix.rowGenPoly_triMul_one` (with `_def`, `@[simp]`/`_apply`, associativity).
- `Polynomial.stirlingThetaOp`, `Polynomial.isNonposRealRooted_stirlingThetaOp`, `Polynomial.stirlingSecondPoly`, `PowerSeries.hasGenFun_stirlingSecondPoly`, `Polynomial.descToMonomial`, `Polynomial.monomialToDesc`, `Polynomial.splitsNonpos_descToMonomial`, `Polynomial.splitsNonpos_stirlingSecondTransform`.
- `Polynomial.genAscPochhammer`, `Polynomial.suShiftOp`, `Polynomial.isNonposRealRooted_nodup_suShiftOp`, `Polynomial.splitsNonpos_nodup_genAscPochhammerTransform`, plus concrete positive and sharpness witnesses.

**Sources**: [Rahman & Schmeisser 2002](https://doi.org/10.1093/oso/9780198534938.001.0001), *Analytic Theory of Polynomials*; [Marden 1949](https://doi.org/10.1090/surv/003), *Geometry of Polynomials*; [Petersen 2015](https://doi.org/10.1007/978-1-4939-3091-3), *Eulerian Numbers*; [Brändén 2006](https://doi.org/10.1090/s0002-9947-06-03856-6), *On linear transformations preserving the Pólya frequency property*; [Borcea & Brändén 2010](https://doi.org/10.1112/plms/pdp049), *Multivariate Pólya-Schur classification problems in the Weyl algebra*; [Wang & Yeh 2004](https://doi.org/10.1016/j.jcta.2004.07.008), *Polynomials with real zeros and Pólya frequency sequences*


### Gribinski–Marcus Rectangular Additive Convolution of Polynomials

`PaperLib.Analysis.Interlacing.RectConvolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Interlacing/RectConvolution.lean) · 47 public theorems · 8 definitions · 1,482 lines

Flags: 1 formalization caveat

Develops nonnegative real-rooted polynomials `Polynomial.IsNonnegRealRooted`, the rectangular additive convolution `Polynomial.rectAddConv` and its polarization `Polynomial.rectPolarization`, Walsh's coincidence theorem on the open upper half-plane, real-stability preservation under diagonal derivative-and-zero-evaluation (`MvPolynomial.IsRealStable.diagAddDerivEvalZero`) and evaluating a coordinate at `1` (`MvPolynomial.IsRealStable.evalLastOne`), and proves the Gribinski–Marcus theorem for nonnegative real-rootedness under rectangular additive convolution.

**Main declarations**

- `Polynomial.IsNonnegRealRooted`, `Polynomial.isNonnegRealRooted_def`, `Polynomial.isNonnegRealRooted_iff`, `Polynomial.isNonnegRealRooted_C_of_pos`, `Polynomial.isNonnegRealRooted_X_sub_C_of_nonneg`, `Polynomial.isNonnegRealRooted_mul`, `Polynomial.isNonnegRealRooted_comp_neg_X_iff`, `Polynomial.coeff_neg_comp_nonneg`.
- `Polynomial.rectAddGamma`, `Polynomial.rectAddGamma_def`, `Polynomial.rectAddGamma_of_add_le`, `Polynomial.rectAddGamma_zero_left`, `Polynomial.rectAddGamma_zero_right`, `Polynomial.rectAddGamma_comm`, `Polynomial.rectAddGamma_nonneg`.
- `Polynomial.rectAddConv`, `Polynomial.rectAddConv_def`, `Polynomial.coeff_rectAddConv`, `Polynomial.coeff_rectAddConv_sub`, `Polynomial.natDegree_rectAddConv_le`, `Polynomial.rectAddConv_comm`.
- `Polynomial.rectPolarization`, `Polynomial.rectPolarization_def`.
- `Polynomial.walsh_coincidence_upperHalfPlane`, `MvPolynomial.isRealStable_of_symmetric_multiaffine_diag`, `MvPolynomial.isRealStable_rectPolarization`.
- `MvPolynomial.IsRealStable.rename_equiv`, `MvPolynomial.IsRealStable.rename_inl`, `MvPolynomial.IsRealStable.rename_inr`, `MvPolynomial.evalLastOne`, `MvPolynomial.evalLastOne_def`, `MvPolynomial.aeval_evalLastOne`, `MvPolynomial.IsRealStable.evalLastOne`, `MvPolynomial.IsRealStable.diagAddDerivEvalZero`, `MvPolynomial.elimPairLast`, `MvPolynomial.elimBlock`, `MvPolynomial.elimBlock_rectPolarization`.
- `Polynomial.isNonnegRealRooted_rectAddConv`, `Polynomial.IsNonnegRealRooted.rectAddConv`.

**Sources**: [Rahman & Schmeisser 2002](https://doi.org/10.1093/oso/9780198534938.001.0001), *Analytic Theory of Polynomials*; [Marden 1949](https://doi.org/10.1090/surv/003), *Geometry of Polynomials*; [Bhatia 1997](https://doi.org/10.1007/978-1-4612-0653-8), *Matrix Analysis*; [Marcus, Spielman & Srivastava 2022](https://doi.org/10.1007/s00440-021-01105-w), *Finite free convolutions of polynomials*; [Marcus, Spielman & Srivastava 2015](https://doi.org/10.4007/annals.2015.182.1.8), *Interlacing families II: Mixed characteristic polynomials and the Kadison–Singer problem*; [Borcea & Brändén 2009](https://doi.org/10.1007/s00222-009-0189-3), *The Lee-Yang and Pólya-Schur programs. I. Linear operators preserving stability*


### Strict Newton Ultra-Log-Concavity for Simple Negative-Rooted Polynomials

`PaperLib.Analysis.Interlacing.StrictULC` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Interlacing/StrictULC.lean) · 32 public theorems · 3 definitions · 615 lines

Pure-proofs under standard Lean axioms of strict Newton ultra-log-concavity for real polynomials with simple strictly negative real roots (`Polynomial.HasSimpleNegRoots.hasStrictUltraLogConcaveCoeffsAt`), together with Newton ultra-log-concavity and unimodality for general nonpositive real-rooted polynomials (`Polynomial.IsNonposRealRooted.hasUltraLogConcaveCoeffsAt`, `Polynomial.IsNonposRealRooted.isUnimodalFin`).

**Main declarations**

- `IsStrictUltraLogConcaveFin`, `IsStrictUltraLogConcaveFin.isUltraLogConcaveFin`, `IsStrictUltraLogConcaveFin.div_mul_div_lt_sq_div`
- `Polynomial.HasSimpleNegRoots`, `Polynomial.HasSimpleNegRoots.coeff_pos`, `Polynomial.HasSimpleNegRoots.derivative`, `Polynomial.HasSimpleNegRoots.iterate_derivative`, `Polynomial.HasSimpleNegRoots.reverse`
- `Polynomial.HasStrictUltraLogConcaveCoeffsAt`, `Polynomial.HasStrictUltraLogConcaveCoeffsAt.hasUltraLogConcaveCoeffsAt`, `Polynomial.HasStrictUltraLogConcaveCoeffsAt.isUnimodalFin`, `Polynomial.HasStrictUltraLogConcaveCoeffsAt.div_mul_div_lt_sq_div`
- `Polynomial.HasSimpleNegRoots.hasStrictUltraLogConcaveCoeffsAt`, `Polynomial.IsNonposRealRooted.hasUltraLogConcaveCoeffsAt`, `Polynomial.IsNonposRealRooted.isUnimodalFin`

**Sources**: [Rahman & Schmeisser 2002](https://doi.org/10.1093/oso/9780198534938.001.0001), *Analytic Theory of Polynomials*; [Marden 1949](https://doi.org/10.1090/surv/003), *Geometry of Polynomials*; [Petersen 2015](https://doi.org/10.1007/978-1-4939-3091-3), *Eulerian Numbers*; [Liggett 1997](https://doi.org/10.1006/jcta.1997.2790), *Ultra Logconcave Sequences and Negative Dependence*; [Anari, Gharan & Vinzant 2021](https://doi.org/10.1215/00127094-2020-0091), *Log-concave polynomials, I: Entropy and a deterministic approximation algorithm for counting bases of matroids*; [Anari, Liu, Gharan & Vinzant 2023](https://doi.org/10.4007/annals.2024.199.1.4), *Log-concave polynomials II: High-dimensional walks and an FPRAS for counting bases of a matroid*; [Anari, Liu, Oveis Gharan & Vinzant 2024](https://doi.org/10.1090/proc/16724), *Log-concave polynomials III: Mason’s ultra-log-concavity conjecture for independent sets of matroids*


### Zhang's Veronese / $k$-Dilation Real-Rootedness Theorem

`PaperLib.Analysis.Interlacing.Veronese` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Interlacing/Veronese.lean) · 14 public theorems · 4 definitions · 617 lines

Pure-proof under standard Lean axioms of Zhang's real-rootedness preservation theorem for Veronese / $k$-dilation $h^*$-operators (`Polynomial.isNonposRealRooted_veroneseHStar`), together with its formal power series bridge (`Polynomial.one_sub_X_pow_mul_subseq_eq_veroneseHStar`), via Brändén interlacing tuples.

**Main declarations**

- `Polynomial.modSlice`, `Polynomial.coeff_modSlice`, `Polynomial.geomPoly`, `Polynomial.one_sub_X_mul_geomPoly`
- `Polynomial.veroneseHStar`, `Polynomial.natDegree_veroneseHStar_le`
- `Polynomial.one_sub_X_pow_mul_subseq_eq_veroneseHStar`
- `Polynomial.isNonposRealRooted_veroneseHStar`

**Sources**: [Beck & Robins 2015](https://doi.org/10.1007/978-1-4939-2969-6), *Computing the Continuous Discretely*; [Beck & Robins 2007](https://doi.org/10.1007/978-0-387-46112-0), *Computing the Continuous Discretely*; [Rahman & Schmeisser 2002](https://doi.org/10.1093/oso/9780198534938.001.0001), *Analytic Theory of Polynomials*; [Beck & Stapledon 2008](https://doi.org/10.1007/s00209-008-0458-7), *On the log-concavity of Hilbert series of Veronese subrings and Ehrhart series*; [Brändén & Solus 2019](https://doi.org/10.1093/imrn/rnz059), *Symmetric Decompositions and Real-Rootedness*; [Brändén 2006](https://doi.org/10.1090/s0002-9947-06-03856-6), *On linear transformations preserving the Pólya frequency property*


### Wagner's Lemma, Brändén–Saud Interlacing, and Brändén's $2 \times 2$ Matrix Theorem

`PaperLib.Analysis.Interlacing.Wagner` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Interlacing/Wagner.lean) · 42 public theorems · 0 definitions · 1,477 lines

Complex upper-half-plane characterizations of Brändén interlacing, Wagner's lemma for positive linear combinations and $X$-shifts of nonpositive real-rooted polynomials, the Brändén–Saud minus-sign interlacing lemma, and Brändén's $2 \times 2$ polynomial-matrix interlacing preservation theorem.

**Main declarations**

- Nonpositive real-rooted & upper-half-plane characterizations (`IsNonposRealRooted.coeff_nonneg`, `IsNonposRealRooted.of_dvd`, `BrandenInterlaces.isNonposRealRooted_left`, `splits_of_aeval_complex_ne_zero`, `im_div_nonpos_of_brandenInterlaces`, `brandenInterlaces_of_im_div_nonpos`, `brandenInterlaces_iff_im_div_nonpos`)
- Wagner's lemma (`BrandenInterlaces.linearCombination_right`, `BrandenInterlaces.linearCombination_left`, `brandenInterlaces_X_mul_right_iff`, `BrandenInterlaces.X_mul_right`, `brandenInterlaces_of_brandenInterlaces_X_mul_right`, `BrandenInterlaces.linearCombination_between`, `BrandenInterlaces.linearCombination_between_left`, `BrandenInterlaces.linearCombination_between_right`, `isPosLeadRealRooted_linearCombination_of_brandenInterlaces_left`, `isNonposRealRooted_linearCombination_of_brandenInterlaces_left`, `isPosLeadRealRooted_linearCombination_of_brandenInterlaces_right`, `isNonposRealRooted_linearCombination_of_brandenInterlaces_right`, `isNonposRealRooted_linearCombination_of_brandenInterlaces`, `isNonposRealRooted_add_linear_mul_of_brandenInterlaces`)
- Brändén–Saud minus-sign interlacing lemma and add-right companion (`BrandenInterlaces.sub_X_mul`, `BrandenInterlaces.sub_X_mul_of_monic`, `BrandenInterlaces.sub_X_mul_isPosLeadRealRooted`, `BrandenInterlaces.sub_X_mul_isNonposRealRooted`, `BrandenInterlaces.sub_X_mul_left`, `BrandenInterlaces.sub_X_mul_right`, `brandenInterlaces_of_add_right`, `isPosLeadRealRooted_of_brandenInterlaces_add_right`, `brandenInterlaces_right_of_add_right`, `brandenInterlaces_of_brandenInterlaces_add_X_mul`, `isNonposRealRooted_of_brandenInterlaces_add_X_mul`, `brandenInterlaces_X_mul_of_brandenInterlaces_add_X_mul`, `brandenInterlaces_left_of_brandenInterlaces_add_X_mul`, `brandenInterlaces_of_brandenInterlaces_add_X_mul_of_isNonposRealRooted`)
- Brändén's $2 \times 2$ matrix interlacing preservation theorem (`brandenInterlaces_of_splits_linear_mul_add`, `brandenInterlaces_row_of_col`, `brandenInterlaces_matrix_mul_of_row`, `brandenInterlaces_matrix_mul`, `brandenInterlaces_matrix_mul_fst`, `brandenInterlaces_matrix_mul_snd`, `brandenInterlaces_matrix_mul_interlaces`)

**Sources**: [Rahman & Schmeisser 2002](https://doi.org/10.1093/oso/9780198534938.001.0001), *Analytic Theory of Polynomials*; [Petersen 2015](https://doi.org/10.1007/978-1-4939-3091-3), *Eulerian Numbers*; [Marden 1949](https://doi.org/10.1090/surv/003), *Geometry of Polynomials*; [Wagner 1992](https://doi.org/10.1016/0022-247x(92)90261-b), *Total positivity of Hadamard products*; [Garloff & Wagner 1996](https://doi.org/10.1006/jmaa.1996.0348), *Hadamard Products of Stable Polynomials Are Stable*; [Fallat, Johnson & Sokal 2017](https://doi.org/10.1016/j.laa.2017.01.013), *Total positivity of sums, Hadamard products and Hadamard powers: Results and counterexamples*; [Borcea & Brändén 2009](https://doi.org/10.1007/s00222-009-0189-3), *The Lee-Yang and Pólya-Schur programs. I. Linear operators preserving stability*


### Wagner's Hadamard-Product Real-Rootedness Theorem

`PaperLib.Analysis.Interlacing.WagnerDiamond` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Interlacing/WagnerDiamond.lean) · 11 public theorems · 4 definitions · 1,484 lines

Formalization of Wagner's (1992) Hadamard-product real-rootedness theorem (`Polynomial.isNonposRealRooted_wagnerDiamond`) and its formal power series bridge (`Polynomial.one_sub_X_pow_mul_hadamard_eq_wagnerDiamond`).

**Main declarations**

- `Polynomial.wagnerDiamond`, `Polynomial.coeff_wagnerDiamond`, `Polynomial.natDegree_wagnerDiamond_le`
- `Polynomial.one_sub_X_pow_mul_hadamard_eq_wagnerDiamond`
- `Polynomial.isNonposRealRooted_wagnerDiamond`

**Sources**: [Petersen 2015](https://doi.org/10.1007/978-1-4939-3091-3), *Eulerian Numbers*; [Rahman & Schmeisser 2002](https://doi.org/10.1093/oso/9780198534938.001.0001), *Analytic Theory of Polynomials*; [Marden 1949](https://doi.org/10.1090/surv/003), *Geometry of Polynomials*; [Wagner 1992](https://doi.org/10.1016/0022-247x(92)90261-b), *Total positivity of Hadamard products*; [Garloff & Wagner 1996](https://doi.org/10.1006/jmaa.1996.0348), *Hadamard Products of Stable Polynomials Are Stable*; [Brenti 1989](https://doi.org/10.1090/memo/0413), *Unimodal, log-concave and Pólya frequency sequences in combinatorics*


