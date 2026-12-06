# Total Positivity

Area `PaperLib.Analysis.TotalPositivity` of DeepMind's PaperLib: 30 modules, 1,056 public theorems, 149 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Banded` | 47 | Banded Total Positivity, Positive Bidiagonal Factorizations, and Metelmann Structure |
| `Basic` | 65 | Total Positivity, Cauchy–Binet Closure, Fekete's Criterion, and Exponential Kernels |
| `BidiagonalOscillatory` | 58 | Oscillatory Matrices, Positive Bidiagonal Factorizations, and Compound Primitivity |
| `BidiagonalTridiagonal` | 44 | Total Nonnegativity of Infinite Products, Bidiagonal, and Tridiagonal Matrices |
| `BruhatPairing` | 10 | Drake–Gerrish–Skandera Bruhat Pairing Characterization of Totally Nonnegative Monomial Differences |
| `Cauchon` | 66 | Cauchon's Deleting Derivations Algorithm and Algebraic Invariants |
| `CompoundMatrix` | 41 | Rectangular Compound Matrices, Sign Consistency, and Vector Sign Variation Definitions |
| `Density` | 17 | Whitney's Density Theorem and Koteljanskii's Principal-Minor Inequality |
| `HankelDerivative` | 39 | Karlin's Derivative Hankel Criterion for Total Positivity and `k`-Positive Definite Functions |
| `JacobiInverse` | 31 | Jacobi's Complementary-Minor Identity, Inverse Total Positivity, and Classical Kernels |
| `JacobiTridiagonal` | 26 | Total Nonnegativity of Jacobi Tridiagonal Matrices and Tridiagonal Toeplitz Determinants |
| `KarlinKernel` | 24 | Karlin's Pólya Frequency Function and Power-Difference Determinant Signs |
| `KijimaMonotonicity` | 64 | Order-2 Total Nonnegativity, Kijima Uniform Monotonicity, and Absorbing Chain Log-Concavity |
| `LowerTriangularFekete` | 16 | Lower-Triangular Fekete Criterion for Total Positivity |
| `OrderVariationDiminishing` | 51 | Whitney Density, Pinkus Duality, and Order-Bounded Variation Diminishing |
| `Oscillation` | 39 | Sign Changes, Rolle Zero Bounds, and Karlin's Oscillation Theorem |
| `OscillatorySignVariation` | 31 | Sign Variations, Eigenvector Oscillation, and Strict Interlacing for Oscillatory Matrices |
| `OscillatorySpectral` | 9 | Spectral Theory of Oscillatory Matrices and Oriented Plücker Positivity |
| `PartialTotalPositivity` | 10 | Adm–Garloff's Partial Total Positivity Theorem and Cauchon Characterization |
| `PascalMatrix` | 19 | Lower-Triangular Pascal Matrices, Bidiagonal Factorization, and Total Positivity |
| `PenaBlock` | 34 | Peña's Block Parametrization of Sign Consistency |
| `PosDefCriterion` | 34 | Positive-Definiteness Criteria, Hadamard Powers, and Strict Infinite Divisibility |
| `ProductionMatrix` | 77 | Production Matrices, Output Matrices, and Total Nonnegativity |
| `SignConsistency` | 42 | Sign Consistency Closure, Karlin's Consecutive-Minor Criteria, and Vandermonde TP |
| `SignNonReversal` | 38 | Sign Non-Reversal, Koteljanskii's Inequality, and Karlin's Lemma |
| `Toeplitz` | 28 | Lower-Triangular Toeplitz Matrices and Order-2 Pólya Frequency Sequences |
| `Tridiagonal` | 53 | Total Nonnegativity of Tridiagonal Matrices |
| `VariationBounding` | 20 | Vector Sign Variation and Karlin's Variation-Bounding Theorem |
| `VariationDiminishing` | 3 | Gantmacher–Krein Variation-Diminishing Theorem for Totally Positive Matrices |
| `Wronskian` | 20 | Wronskian Criterion for Collocation Sign Consistency |

### Banded Total Positivity, Positive Bidiagonal Factorizations, and Metelmann Structure

`PaperLib.Analysis.TotalPositivity.Banded` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TotalPositivity/Banded.lean) · 47 public theorems · 17 definitions · 830 lines

Foundational predicates, factor structures, and Gauss–Borel bridges for finite and semi-infinite `(p, q)`-banded totally positive matrices, oscillatory matrices, positive bidiagonal factorizations (`PBF`), and Metelmann bidiagonal parameterizations over universe-polymorphic partially and linearly ordered rings and fields:

1. **Banded total positivity, total nonnegativity, and oscillatory predicates**: `Matrix.IsStructurallyAdmissible` (with diagonal admissibility and bandwidth monotonicity), `Matrix.IsBandedTotallyPositive`, `Matrix.IsInfBandedTotallyPositive`, `Matrix.IsInfTotallyNonneg`, and `Matrix.IsOscillatory`.
2. **Positive bidiagonal factorizations and Metelmann structure**: `Matrix.FinHasPBF`, `Matrix.InfPBFFactors` (with `.lower`, `.diagMat`, `.upper`, `.matrix`, and `.IsUniformlyBounded`), `Matrix.InfHasPBF`, `Matrix.IsMetelmannLowerParams`, `Matrix.IsInfMetelmannLowerParams`, `Matrix.FinIsMetelmannFactorization`, and `Matrix.IsInfMetelmannFactorization`.
3. **Structural and Gauss–Borel bridges**: unitriangularity, `(p, 0)`/`(0, q)`/`(p, q)`-bandedness, leading principal section factor compatibility, and normalized LDU structure for `Matrix.InfPBFFactors`; finite leading-section reduction for `Matrix.InfHasPBF` and `Matrix.IsInfBandedTotallyPositive`; finite-minor equivalence for `Matrix.IsInfTotallyNonneg`; and Gauss–Borel / canonical normalized LDU existence for `Matrix.IsInfBandedTotallyPositive`.
4. **Non-vacuity and sharpness witnesses**: active `2 × 2` finite PBF and `(1, 1)`-BTP witness, uniformly bounded constant semi-infinite PBF witness, and sharpness witness showing that `1 : Matrix (Fin 2) (Fin 2) R` is totally nonnegative and `(0, 0)`-banded yet fails `Matrix.IsBandedTotallyPositive 1 1`.

**Main declarations**

- `Matrix.IsStructurallyAdmissible`, `Matrix.isStructurallyAdmissible_def`, `Matrix.isStructurallyAdmissible_diag`, `Matrix.isStructurallyAdmissible_finZero`, `Matrix.IsStructurallyAdmissible.mono`
- `Matrix.IsBandedTotallyPositive`, `Matrix.isBandedTotallyPositive_def`, `Matrix.IsBandedTotallyPositive.isBanded`, `Matrix.IsBandedTotallyPositive.isTotallyNonneg`, `Matrix.IsBandedTotallyPositive.minor_pos_iff`, `Matrix.IsBandedTotallyPositive.det_pos`
- `Matrix.IsInfBandedTotallyPositive`, `Matrix.isInfBandedTotallyPositive_def`, `Matrix.IsInfTotallyNonneg`, `Matrix.isInfTotallyNonneg_def`, `Matrix.IsOscillatory`, `Matrix.isOscillatory_def`
- `Matrix.FinHasPBF`, `Matrix.finHasPBF_def`, `Matrix.InfPBFFactors`, `Matrix.InfPBFFactors.lower`, `Matrix.InfPBFFactors.diagMat`, `Matrix.InfPBFFactors.diagMat_apply_eq`, `Matrix.InfPBFFactors.diagMat_apply_ne`, `Matrix.InfPBFFactors.upper`, `Matrix.InfPBFFactors.matrix`, `Matrix.InfPBFFactors.IsUniformlyBounded`, `Matrix.InfHasPBF`, `Matrix.infHasPBF_def`
- `Matrix.IsMetelmannLowerParams`, `Matrix.isMetelmannLowerParams_def`, `Matrix.isMetelmannLowerParams_zero`, `Matrix.IsInfMetelmannLowerParams`, `Matrix.isInfMetelmannLowerParams_def`, `Matrix.FinIsMetelmannFactorization`, `Matrix.finIsMetelmannFactorization_def`, `Matrix.IsInfMetelmannFactorization`, `Matrix.isInfMetelmannFactorization_def`
- `Matrix.InfPBFFactors.lower_isInfUnitLowerTriangular`, `Matrix.InfPBFFactors.lower_diag`, `Matrix.InfPBFFactors.lower_apply_of_lt`, `Matrix.InfPBFFactors.upper_isInfUnitUpperTriangular`, `Matrix.InfPBFFactors.upper_diag`, `Matrix.InfPBFFactors.upper_apply_of_gt`, `Matrix.InfPBFFactors.lower_isInfBanded`, `Matrix.InfPBFFactors.upper_isInfBanded`, `Matrix.InfPBFFactors.matrix_isInfBanded`, `Matrix.InfPBFFactors.leadingPrincipal_matrix`, `Matrix.InfPBFFactors.isInfNormalizedLDU`, `Matrix.InfHasPBF.finHasPBF`
- `Matrix.isInfBandedTotallyPositive_iff_forall_leadingPrincipal`, `Matrix.IsInfBandedTotallyPositive.isInfTotallyNonneg`, `Matrix.isInfTotallyNonneg_iff_forall_minor_nonneg`, `Matrix.hasGaussBorel_of_isInfBandedTotallyPositive`, `Matrix.isInfNormalizedLDU_normFactor_of_isInfBandedTotallyPositive`
- `Matrix.exists_finHasPBF_and_isBandedTotallyPositive_finTwo`, `Matrix.exists_infHasPBF_uniformlyBounded_const`, `Matrix.not_isBandedTotallyPositive_one_finTwo`

**Literature-linked results**

- *theorem, exact match* — Leading-section reductions, bandwidth monotonicity, normalized LDU / Gauss-Borel bridges, and Metelmann bidiagonal parameterization theorems for banded totally positive matrices. (47 declarations; de Boor & Pinkus 1982; Gasca & Peña 1992; Fallat 2001)

**Sources**: [Pinkus 2009](https://doi.org/10.1017/cbo9780511691713), *Totally Positive Matrices*; [Fallat & Johnson 2011](https://doi.org/10.23943/princeton/9780691121574.001.0001), *Totally Nonnegative Matrices*; [de Boor & Pinkus 1982](https://doi.org/10.1016/0024-3795(82)90139-2), *The approximation of a totally positive band matrix by a strictly banded totally positive one*; [Gasca & Peña 1992](https://doi.org/10.1016/0024-3795(92)90226-z), *Total positivity and Neville elimination*; [Fallat 2001](https://doi.org/10.1080/00029890.2001.11919801), *Bidiagonal Factorizations of Totally Nonnegative Matrices*


### Total Positivity, Cauchy–Binet Closure, Fekete's Criterion, and Exponential Kernels

`PaperLib.Analysis.TotalPositivity.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TotalPositivity/Basic.lean) · 65 public theorems · 7 definitions · 931 lines

Rectangular and order-bounded total positivity (`Matrix.IsTotallyPositive`, `Matrix.IsTotallyPositiveOfOrder`, `Matrix.IsTotallyNonnegRect`, `Matrix.IsTotallyNonnegOfOrder`), bridge to Mathlib's square `Matrix.IsTotallyNonneg`, symmetries (transposition, two-sided positive diagonal scaling, `Fin.rev` order reversal, and order-`2` Hadamard powers), the general Cauchy–Binet minor formula and multiplicative closure, Fekete's contiguous-minor criterion via Desnanot–Jacobi condensation, total positivity of real exponential kernels $(\exp(x_i y_j))$, and nontrivial `Fin 2` / `Fin 3` witnesses.

**Main declarations**

- Predicates & bridges: `Matrix.IsTotallyPositive`, `Matrix.IsTotallyPositiveOfOrder`, `Matrix.IsTotallyNonnegRect`, `Matrix.IsTotallyNonnegOfOrder` (`_def`, `.mono`, `.ofOrder`, `.submatrix`, `.entry_pos`, `.pairMinor_pos`, `.det_pos`, `.posDef`), `Matrix.isTotallyNonnegRect_iff_isTotallyNonneg`, `Matrix.isTotallyPositive_iff_ofOrder`, `Matrix.isTotallyNonnegRect_iff_ofOrder`
- Symmetries: transpose (`isTotally*_transpose_iff`), two-sided positive diagonal scaling (`det_submatrix_diagonal_mul_mul_diagonal`, `isTotally*_diagonal_mul_mul_diagonal_iff`), order reversal (`det_submatrix_rev`, `isTotally*_rev_iff`), and order-`2` Hadamard powers (`isTotallyPositiveOfOrder_two_hadamardPow_iff`, `isTotallyNonnegOfOrder_two_hadamardPow_iff`)
- Cauchy–Binet & products: `Matrix.det_submatrix_mul_eq_sum_powersetCard`, `Matrix.IsTotallyNonnegRect.mul`, `Matrix.IsTotallyNonneg.mul`, `Matrix.IsTotallyNonnegOfOrder.mul`, `Matrix.IsTotallyPositiveOfOrder.mul`, `Matrix.IsTotallyPositive.mul`, `Matrix.IsTotallyPositive.mul_square`
- Fekete's criterion & kernels: `Matrix.contiguousSubmatrix`, `Matrix.HasPosContiguousMinors`, `Matrix.HasPosContiguousMinorsOfOrder`, `Matrix.isTotallyPositiveOfOrder_iff_hasPosContiguousMinorsOfOrder`, `Matrix.isTotallyPositive_iff_hasPosContiguousMinors`, `Matrix.isTotallyPositive_exp_mul`
- Witnesses: `Matrix.exists_isTotallyPositive_finTwo`, `Matrix.exists_isTotallyNonneg_not_isTotallyPositive_finTwo`, `Matrix.exists_isTotallyPositiveOfOrder_two_not_three_finThree`

**Literature-linked results**

- *theorem, exact match* — Cauchy-Binet multiplicative closure, transposition and submatrix symmetries, Fekete's contiguous-minor criterion, and exponential kernel total positivity. (65 declarations; Ando 1987; Whitney 1952; Fomin & Zelevinsky 2000)

**Sources**: [Pinkus 2009](https://doi.org/10.1017/cbo9780511691713), *Totally Positive Matrices*; [Fallat & Johnson 2011](https://doi.org/10.23943/princeton/9780691121574.001.0001), *Totally Nonnegative Matrices*; [Gasca & Micchelli 1996](https://doi.org/10.1007/978-94-015-8674-0), *Total Positivity and Its Applications*; [Ando 1987](https://doi.org/10.1016/0024-3795(87)90313-2), *Totally positive matrices*; [Whitney 1952](https://doi.org/10.1007/bf02786969), *A reduction theorem for totally positive matrices*; [Fomin & Zelevinsky 2000](https://doi.org/10.1007/bf03024444), *Total Positivity: Tests and Parametrizations*


### Oscillatory Matrices, Positive Bidiagonal Factorizations, and Compound Primitivity

`PaperLib.Analysis.TotalPositivity.BidiagonalOscillatory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TotalPositivity/BidiagonalOscillatory.lean) · 58 public theorems · 3 definitions · 1,347 lines

This module develops the theory of oscillatory matrices, unit positive bidiagonal matrices, finite positive bidiagonal factorizations, compound-matrix irreducibility and primitivity, cyclic list-product preservation, and leading-principal submatrix stability, entirely under standard Lean axioms.

**Main declarations**

- Oscillatory matrices: `Matrix.IsOscillatory` (re-exported from `PaperLib.Analysis.TotalPositivity.Banded`, with `isOscillatory_iff`, `.isTotallyNonneg`, `.det_pos`, `.transpose`, `isOscillatory_transpose_iff`, `IsTotallyPositive.isOscillatory`, `.pow`, `.compoundMatrix_isPrimitive`, `isOscillatory_iff_forall_compoundMatrix_isPrimitive`, `IsTotallyNonneg.principalMinor_pos_of_det_pos`, `.compoundMatrix_diag_pos`, `.mul_of_isTotallyNonneg`, `.of_isTotallyNonneg_mul`, `.mul`, `IsTotallyPositive.mul_of_isTotallyNonneg`, `IsTotallyPositive.of_isTotallyNonneg_mul`, `.of_mul_comm`).
- Unit bidiagonal matrices: `Matrix.finUnitLowerBidiagMat`, `Matrix.finUnitUpperBidiagMat` (evaluation, transpose, triangularity, determinant `= 1`, `submatrix_castSucc_finUnitLowerBidiagMat`, `submatrix_castSucc_finUnitUpperBidiagMat`, exact minor evaluation `det_submatrix_finUnitLowerBidiagMat` / `det_submatrix_finUnitUpperBidiagMat`, total nonnegativity, diagonal and adjacent-step compound-matrix evaluations).
- Finite positive bidiagonal products and arbitrary factor lists: `Matrix.finPosBidiagProd` (`det_finPosBidiagProd`, `isTotallyNonneg_finPosBidiagProd`, `det_finPosBidiagProd_pos`, `isTotallyNonneg_listProd_unitBidiag`, `det_listProd_unitBidiag_pos`, `isIrreducible_compoundMatrix_listProd_unitBidiag`, `isPrimitive_compoundMatrix_listProd_unitBidiag`, `isOscillatory_listProd_unitBidiag`, `compoundMatrix_finPosBidiagProd_diag_pos`, `isIrreducible_compoundMatrix_finPosBidiagProd`, `isPrimitive_compoundMatrix_finPosBidiagProd`, `isOscillatory_finPosBidiagProd`, `submatrix_castSucc_finPosBidiagProd`, `isOscillatory_submatrix_castSucc_finPosBidiagProd`).
- Intended-domain witness: `Matrix.exists_oscillatory_not_totallyPositive_bidiag_fin_three`.

**Literature-linked results**

- *theorem, exact match* — Oscillatory matrix characterizations, positive bidiagonal factorization properties, compound-matrix irreducibility and primitivity, and leading-principal stability. (58 declarations; Fallat 2001; Gasca & Peña 1994; Cryer 1973)

**Sources**: [Gantmacher & Krein 2002](https://doi.org/10.1090/chel/345), *Oscillation Matrices and Kernels and Small Vibrations of Mechanical Systems*; [Fallat & Johnson 2011](https://doi.org/10.23943/princeton/9780691121574.001.0001), *Totally Nonnegative Matrices*; [Fallat 2001](https://doi.org/10.1080/00029890.2001.11919801), *Bidiagonal Factorizations of Totally Nonnegative Matrices*; [Gasca & Peña 1994](https://doi.org/10.1016/0024-3795(94)90183-x), *A matricial description of Neville elimination with applications to total positivity*; [Cryer 1973](https://doi.org/10.1016/0024-3795(73)90039-6), *The LU-factorization of totally positive matrices*


### Total Nonnegativity of Infinite Products, Bidiagonal, and Tridiagonal Matrices

`PaperLib.Analysis.TotalPositivity.BidiagonalTridiagonal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TotalPositivity/BidiagonalTridiagonal.lean) · 44 public theorems · 5 definitions · 1,074 lines

This module develops infinite-matrix total nonnegativity over partially ordered commutative rings, including Cauchy–Binet multiplicative closure for row-finite and column-finite `ℕ × ℕ` matrices, diagonal scaling, bidiagonal and diagonally-indeterminate-scaled lower-triangular matrices, and the minor factorization, contiguous principal minor criterion, and diagonal-perturbation comparison theorem for infinite tridiagonal matrices.

**Main results**

- `Matrix.det_submatrix_finMul_eq_sum_powersetCard_of_bound`, `Matrix.det_submatrix_finMul_eq_sum_powersetCard`: infinite Cauchy–Binet formula for the finite- support product `Matrix.finMul` when the left factor is row-finite or the right factor is column-finite.
- `Matrix.IsTotallyNonnegOfOrder.finMul`, `Matrix.IsTotallyNonneg.finMul`: multiplicative closure of order-`r` and full total nonnegativity under `Matrix.finMul`.
- `Matrix.det_submatrix_entrywise_diag_mul`, `Matrix.IsTotallyNonnegOfOrder.entrywise_diag_mul`, `Matrix.IsTotallyNonnegOfOrder.diagonal_finMul_finMul_diagonal`: determinant scaling and preservation of total nonnegativity under two-sided nonnegative diagonal multiplication.
- `Matrix.IsTwoConsecutiveDiags`, `Matrix.det_submatrix_twoConsecutiveDiags`, `Matrix.isTotallyNonneg_of_isTwoConsecutiveDiags_iff`: every strictly increasing minor of a matrix supported on two consecutive diagonals equals the product of its diagonal entries, so total nonnegativity is equivalent to entrywise nonnegativity.
- `Matrix.diagIndetScale`, `Matrix.IsTotallyNonnegOfOrder.diagIndetScale_mvPolynomial`, `Matrix.IsTotallyNonnegOfOrder.diagIndetScale`: introducing commuting indeterminates (or nonnegative scalars) along the subdiagonals of a lower-triangular totally nonnegative matrix preserves total nonnegativity via Laurent-polynomial diagonal conjugation.
- `Matrix.IsTridiagonalInf`, `Matrix.contiguousPrincipalSubmatrix`, `Matrix.det_submatrix_tridiagonal_factorization`: every minor of an infinite tridiagonal matrix either vanishes or factors as a product of off-diagonal entries and contiguous principal minors whose sizes sum to the order of the minor.
- `Matrix.isTotallyNonnegOfOrder_tridiagonal_iff`, `Matrix.isTotallyNonneg_tridiagonal_iff`: an infinite tridiagonal matrix is totally nonnegative (of order `r ≥ 1`) if and only if its first off-diagonal entries and all contiguous principal minors (of size `≤ r`) are nonnegative.
- `Matrix.det_add_diagonal_eq_sum_powerset`, `Matrix.IsTotallyNonnegOfOrder.add_diagonal_of_isTridiagonalInf`, `Matrix.IsTotallyNonneg.add_diagonal_of_isTridiagonalInf`: adding a nonnegative diagonal matrix to a totally nonnegative tridiagonal matrix preserves total nonnegativity.

**Literature-linked results**

- *theorem, close match* — Infinite Cauchy-Binet minor expansions, diagonal-scaling invariance, and total nonnegativity of infinite bidiagonal and tridiagonal products. (44 declarations; Ando 1987; Cryer 1976; Fallat 2001)

**Sources**: [Pinkus 2009](https://doi.org/10.1017/cbo9780511691713), *Totally Positive Matrices*; [Fallat & Johnson 2011](https://doi.org/10.23943/princeton/9780691121574.001.0001), *Totally Nonnegative Matrices*; [Ando 1987](https://doi.org/10.1016/0024-3795(87)90313-2), *Totally positive matrices*; [Cryer 1976](https://doi.org/10.1016/0024-3795(76)90076-8), *Some properties of totally positive matrices*; [Fallat 2001](https://doi.org/10.1080/00029890.2001.11919801), *Bidiagonal Factorizations of Totally Nonnegative Matrices*


### Drake–Gerrish–Skandera Bruhat Pairing Characterization of Totally Nonnegative Monomial Differences

`PaperLib.Analysis.TotalPositivity.BruhatPairing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TotalPositivity/BruhatPairing.lean) · 10 public theorems · 1 definitions · 258 lines

This module proves the **Drake–Gerrish–Skandera theorem** characterizing strong Bruhat order on `Equiv.Perm (Fin n)` in terms of totally nonnegative matrices: for permutations $u, v \in \mathfrak{S}_n$, $$ u \le v \quad\Longleftrightarrow\quad \prod_{i=0}^{n-1} A_{i, v(i)} \le \prod_{i=0}^{n-1} A_{i, u(i)} \text{ for every totally nonnegative } n \times n \text{ matrix } A. $$ The forward implication holds for every matrix that is totally nonnegative of order $2$ over any ordered commutative ring; the converse uses explicit rank-two step matrices $M_{a,b}(i, j) = 2$ (for $i \le a, j \le b$) and $1$ (otherwise) together with the Ehresmann–Björner–Brenti tableau criterion.

**Main declarations**

- `Matrix.IsTotallyNonnegOfOrder.prod_perm_le_of_bruhatStep`, `Matrix.IsTotallyNonnegOfOrder.prod_perm_le_of_bruhatLE`, `Matrix.IsTotallyNonneg.prod_perm_le_of_bruhatLE`: monomial monotonicity along strong Bruhat order for `TN_2` and totally nonnegative matrices.
- `Matrix.rankStepMatrix`, `Matrix.rankStepMatrix_isTotallyNonneg`, `Matrix.prod_rankStepMatrix_eq_two_pow`: rank-two step matrices witnessing the converse.
- `Matrix.bruhatLE_iff_forall_isTotallyNonneg_prod_le`, `Matrix.bruhatLE_iff_forall_isTotallyNonnegOfOrder_two_prod_le`: the Drake–Gerrish–Skandera equivalence.
- `Matrix.rankStepMatrix_separates_incomparable_finThree`: concrete `Fin 3` separation witness for the incomparable adjacent transpositions `(0 1)` and `(1 2)`.

**Literature-linked results**

- *theorem, close match* — Characterization of strong Bruhat order on symmetric groups via totally nonnegative monomial differences and rank-step witnesses. (10 declarations; Skandera 2004; Berenstein, Fomin & Zelevinsky 1996; Rietsch 2006)

**Sources**: [Fallat & Johnson 2011](https://doi.org/10.23943/princeton/9780691121574.001.0001), *Totally Nonnegative Matrices*; [Gasca & Micchelli 1996](https://doi.org/10.1007/978-94-015-8674-0), *Total Positivity and Its Applications*; [Skandera 2004](https://doi.org/10.1023/b:jaco.0000047282.21753.ae), *Inequalities in Products of Minors of Totally Nonnegative Matrices*; [Berenstein, Fomin & Zelevinsky 1996](https://doi.org/10.1006/aima.1996.0057), *Parametrizations of Canonical Bases and Totally Positive Matrices*; [Rietsch 2006](https://doi.org/10.4310/mrl.2006.v13.n5.a8), *Closure relations for totally nonnegative cells in G/P*


### Cauchon's Deleting Derivations Algorithm and Algebraic Invariants

`PaperLib.Analysis.TotalPositivity.Cauchon` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TotalPositivity/Cauchon.lean) · 66 public theorems · 9 definitions · 945 lines

Cauchon's deleting derivations algorithm on rectangular matrices (`Matrix.cauchonStep`, `Matrix.cauchonAt`, `Matrix.cauchonMatrix`, `Matrix.cauchonOutput`), its explicit step-by-step inverse (`Matrix.cauchonStepInv`, `Matrix.cauchonInvAt`, `Matrix.cauchonInverse`, `Matrix.cauchonOutputEquiv`), entry-preservation and bottom-submatrix congruences, top–bottom block decomposition and bottom-insertion invariance, and the algebraic row-level telescoping and inverse-expansion identities.

**Main declarations**

- Algorithm & inverse: `Matrix.cauchonStep`, `Matrix.cauchonStepInv`, `Matrix.cauchonRevIdx`, `Matrix.cauchonAt`, `Matrix.cauchonMatrix`, `Matrix.cauchonOutput`, `Matrix.cauchonInvAt`, `Matrix.cauchonInverse`, `Matrix.cauchonOutputEquiv`
- Step & algebraic API: `Matrix.cauchonStep_def`, `Matrix.cauchonStep_apply`, `Matrix.cauchonStep_zero_row`, `Matrix.cauchonStep_zero_col`, `Matrix.cauchonStep_inv`, `Matrix.cauchonStep_injective`, `Matrix.cauchonAt_injective`, `Matrix.cauchonOutput_injective`, `Matrix.cauchonAt_eq_of_ge_mul`, `Matrix.cauchonAt_apply_eq_cauchonOutput_of_revIdx_le`, `Matrix.cauchonMatrix_apply_eq_cauchonOutput_of_ge`, `Matrix.cauchonAt_submatrix_succ`, `Matrix.cauchonAt_submatrix_bottom_eq_cauchonOutput`, `Matrix.cauchonMatrix_apply_eq_rowStart_sub`, `Matrix.cauchonAt_rowEnd_apply_eq_rowStart_sub`, `Matrix.rowStart_apply_eq_sum_rowEnd`
- Top–bottom block decomposition & bottom insertion: `Matrix.cauchonAt_top_of_ge`, `Matrix.cauchonOutput_top_submatrix`, `Matrix.cauchonAt_eq_of_bottom_insert`, `Matrix.cauchonAt_top_submatrix_eq_of_bottom_insert`

**Literature-linked results**

- *theorem, exact match* — Invertibility, minor-preservation identities, and algebraic invariants of Cauchon's deleting derivations algorithm on rectangular matrices. (66 declarations; Cauchon 2003; Goodearl, Launois & Lenagan 2011; Goodearl, Launois & Lenagan 2011)

**Sources**: [Fallat & Johnson 2011](https://doi.org/10.23943/princeton/9780691121574.001.0001), *Totally Nonnegative Matrices*; [Pinkus 2009](https://doi.org/10.1017/cbo9780511691713), *Totally Positive Matrices*; [Cauchon 2003](https://doi.org/10.1016/s0021-8693(02)00542-2), *Effacement des dérivations et spectres premiers des algèbres quantiques*; [Goodearl, Launois & Lenagan 2011](https://doi.org/10.1016/j.aim.2010.07.010), *Totally nonnegative cells and matrix Poisson varieties*; [Goodearl, Launois & Lenagan 2011](https://doi.org/10.1007/s00209-010-0714-5), *Torus-invariant prime ideals in quantum matrices, totally nonnegative cells and symplectic leaves*


### Rectangular Compound Matrices, Sign Consistency, and Vector Sign Variation Definitions

`PaperLib.Analysis.TotalPositivity.CompoundMatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TotalPositivity/CompoundMatrix.lean) · 41 public theorems · 11 definitions · 447 lines

Foundational carriers and predicates for rectangular multiplicative compound matrices, (strict) $k$-sign consistency, Peña's signed anti-diagonal matrix $K_m$, discrete forward differences $\Delta$, vector sign variation $S(u)$, and $k$-variation bounding matrices $\mathrm{VB}_k$.

**Main declarations**

- `Matrix.rectCompoundMatrix`: the $r$-th multiplicative compound matrix $X_{[r]}$ of a rectangular matrix $X : \mathrm{Matrix}\,\iota\,\kappa\,R$, indexed by order embeddings $(\mathrm{Fin}\,r \hookrightarrow_o \iota) \times (\mathrm{Fin}\,r \hookrightarrow_o \kappa)$.
- `Matrix.IsSignConsistent`, `Matrix.IsStrictlySignConsistent`: rectangular $k$-sign consistency ($\mathrm{SC}_k$) and strict $k$-sign consistency ($\mathrm{SSC}_k$), guarded by index nonemptiness (`k ≤ min m n` on `Fin m × Fin n`).
- `Matrix.signedAntidiag`: Peña's $m \times m$ signed anti-diagonal matrix $K_m$ with $(K_m)_{i, j} = (-1)^j$ on $i + j + 1 = m$ (`0`-indexed), satisfying $\det K_m = 1$ and $K_m^2 = (-1)^{m - 1} I_m$ for $m \ge 1$.
- `Matrix.forwardDiffMatrix`, `Matrix.rowForwardDiff`, `Matrix.vecForwardDiff`: discrete forward difference matrix $\Delta$ and row/vector forward difference operators.
- `Matrix.listSignChanges`, `Matrix.nonzeroEntries`, `Matrix.signVariation`: zero-stripped adjacent sign-change count $S(u) \in \mathbb{Z}$ with $S(0) = -1$.
- `Matrix.IsVariationBounding`: $k$-variation bounding predicate $\mathrm{VB}_k$ ($\forall u,\, S(u) \le k \implies S(X u) \le k$).

**Literature-linked results**

- *theorem, exact match* — Algebraic identities for rectangular compound matrices, transposition and signed anti-diagonal laws, and basic sign-variation bounds. (41 declarations; Peña 2003; Garloff 1982; Ando 1987)

**Sources**: [Pinkus 2009](https://doi.org/10.1017/cbo9780511691713), *Totally Positive Matrices*; [Gantmacher & Krein 2002](https://doi.org/10.1090/chel/345), *Oscillation Matrices and Kernels and Small Vibrations of Mechanical Systems*; [Peña 2003](https://doi.org/10.1016/s0024-3795(02)00437-8), *On nonsingular sign regular matrices*; [Garloff 1982](https://doi.org/10.1016/0024-3795(82)90010-6), *Criteria for sign regularity of sets of matrices*; [Ando 1987](https://doi.org/10.1016/0024-3795(87)90313-2), *Totally positive matrices*


### Whitney's Density Theorem and Koteljanskii's Principal-Minor Inequality

`PaperLib.Analysis.TotalPositivity.Density` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TotalPositivity/Density.lean) · 17 public theorems · 3 definitions · 865 lines

This module establishes the topological closure of totally positive real matrices inside totally nonnegative real matrices (Whitney's density theorem) together with Koteljanskii's submultiplicative principal-minor inequality and its Fischer–Fan and Hadamard specializations, proved under standard Lean axioms.

**Main declarations**

- Gaussian smoothing: `Matrix.gaussianSmoothing`, `Matrix.gaussianSmoothing_def`, `Matrix.gaussianSmoothing_apply`, `Matrix.isTotallyPositive_gaussianSmoothing`, `Matrix.isTotallyNonneg_gaussianSmoothing`, `Matrix.tendsto_gaussianSmoothing_atTop`
- Whitney's density theorem: `Matrix.IsTotallyNonnegRect.exists_seq_isTotallyPositive_tendsto`, `Matrix.IsTotallyNonnegRect.mem_closure_isTotallyPositive`, `Matrix.isClosed_isTotallyNonnegRect`, `Matrix.closure_isTotallyPositive_eq_isTotallyNonnegRect`, `Matrix.IsTotallyNonneg.exists_seq_isTotallyPositive_tendsto`, `Matrix.IsTotallyNonneg.mem_closure_isTotallyPositive`, `Matrix.isClosed_isTotallyNonneg`, `Matrix.closure_isTotallyPositive_square_eq_isTotallyNonneg`
- Principal-minor inequalities & witness: `Matrix.IsTotallyNonneg.det_union_mul_det_inter_le`, `Matrix.IsTotallyNonneg.det_le_det_mul_det_compl`, `Matrix.IsTotallyNonneg.det_le_prod_diag`, `Matrix.exists_strict_koteljanskii_finThree`

**Literature-linked results**

- *theorem, exact match* — Whitney's topological density theorem and Koteljanskii's submultiplicative principal-minor inequality with Fischer-Fan and Hadamard specializations. (17 declarations; Whitney 1952; Fan 1967; Fan 1968)

**Sources**: [Pinkus 2009](https://doi.org/10.1017/cbo9780511691713), *Totally Positive Matrices*; [Fallat & Johnson 2011](https://doi.org/10.23943/princeton/9780691121574.001.0001), *Totally Nonnegative Matrices*; [Whitney 1952](https://doi.org/10.1007/bf02786969), *A reduction theorem for totally positive matrices*; [Fan 1967](https://doi.org/10.1016/0022-247x(67)90056-x), *Subadditive functions on a distributive lattice and an extension of Szász's inequality*; [Fan 1968](https://doi.org/10.1016/0024-3795(68)90045-1), *An inequality for subadditive functions on a distributive lattice, with application to determinantal inequalities*


### Karlin's Derivative Hankel Criterion for Total Positivity and `k`-Positive Definite Functions

`PaperLib.Analysis.TotalPositivity.HankelDerivative` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TotalPositivity/HankelDerivative.lean) · 39 public theorems · 3 definitions · 962 lines

This module develops Karlin's derivative Hankel matrix criterion for `k`-positive semidefinite and `k`-positive definite real functions `f : ℝ → ℝ`:

1. **Derivative Hankel matrices** (`Real.derivHankelMatrix`): the `k × k` symmetric matrix with `(i, j)`-entry `iteratedDeriv (i + j) f x`, with full algebraic and analytic API (symmetry, leading principal submatrices, shift invariance, linearity, finite sums, constants, and rank-one exponential evaluation).
2. **`k`-positive semidefinite and `k`-positive definite functions** (`Real.IsKPosSemidefFn`, `Real.IsKPosDefFn`): order monotonicity, convex-cone closure, unconditional implication `IsKPosDefFn k f → IsKPosSemidefFn k f`, and reduction to strictly increasing node tuples.
3. **Karlin's necessary condition** (`Real.IsKPosSemidefFn.derivHankelMatrix_posSemidef`): if `1 ≤ k`, `f` is `C^(2k - 2)` on `ℝ`, and `IsKPosSemidefFn k f`, then `derivHankelMatrix f k x` is positive semidefinite at every `x : ℝ`, proved by lower-triangular forward-difference congruence and an iterated mean value theorem limit.
4. **ECT sampling determinant positivity and Karlin's sufficient condition** (`Real.IsECTSystemOn.det_sample_pos`, `Real.det_add_pos_of_derivHankelMatrix_posDef`, `Real.isKPosDefFn_of_derivHankelMatrix_posDef`): every Extended Complete Chebyshev system on `ℝ` has strictly positive sampling determinants on strictly increasing nodes; iterating this twice shows that global positive definiteness of `derivHankelMatrix f k x` implies strict total positivity of order `k` for the additive kernel `(x, y) ↦ f (x + y)` and hence `IsKPosDefFn k f` by Sylvester's criterion.
5. **Concrete witnesses and strict-hierarchy separations**: rank-one exponentials (`k`-PSD, `1`-PD, not `2`-PD), sums of `k` distinct exponentials (`k`-PD via Karlin's criterion, not `(k + 1)`-PD), the Gaussian kernel `x ↦ exp (x^2 / 2)` (`k`-PD for all `k`), and `-1` (not `1`-PSD).

**Main declarations**

- `Real.derivHankelMatrix`, `Real.derivHankelMatrix_def`, `Real.derivHankelMatrix_apply`, `Real.derivHankelMatrix_isSymm`, `Real.derivHankelMatrix_isHermitian`, `Real.derivHankelMatrix_leadingPrincipalSubmatrix`, `Real.derivHankelMatrix_comp_add`, `Real.derivHankelMatrix_add`, `Real.derivHankelMatrix_sub`, `Real.derivHankelMatrix_smul`, `Real.derivHankelMatrix_sum`, `Real.derivHankelMatrix_const`, `Real.derivHankelMatrix_exp_mul`
- `Real.IsKPosSemidefFn`, `Real.isKPosSemidefFn_def`, `Real.isKPosSemidefFn_iff`, `Real.IsKPosDefFn`, `Real.isKPosDefFn_def`, `Real.isKPosDefFn_iff`, `Real.isKPosSemidefFn_zero`, `Real.isKPosDefFn_zero`, `Real.IsKPosSemidefFn.mono`, `Real.IsKPosDefFn.mono`, `Real.IsKPosSemidefFn.add`, `Real.IsKPosSemidefFn.smul`, `Real.IsKPosDefFn.add`, `Real.IsKPosDefFn.add_posSemidef`, `Real.IsKPosDefFn.smul`, `Real.IsKPosDefFn.isKPosSemidefFn`, `Real.isKPosDefFn_iff_strictMono`
- `Real.IsKPosSemidefFn.derivHankelMatrix_posSemidef`
- `Real.IsECTSystemOn.det_sample_pos`, `Real.det_add_pos_of_derivHankelMatrix_posDef`, `Real.isKPosDefFn_of_derivHankelMatrix_posDef`
- `Real.isKPosSemidefFn_exp_mul`, `Real.isKPosDefFn_one_exp_mul`, `Real.not_isKPosDefFn_two_exp_mul`, `Real.derivHankelMatrix_sum_exp_mul_posDef`, `Real.isKPosDefFn_sum_exp_mul`, `Real.not_isKPosDefFn_succ_sum_exp_mul`, `Real.isKPosDefFn_exp_sq_div_two`, `Real.not_isKPosSemidefFn_one_neg_one`

**Literature-linked results**

- *theorem, close match* — Symmetry, leading-principal-minor compatibility, translation invariance, and Karlin's derivative Hankel criteria for k-positive definiteness. (39 declarations; Karlin 1964; Schoenberg 1938; Beckermann 2000)

**Sources**: [Pinkus 2009](https://doi.org/10.1017/cbo9780511691713), *Totally Positive Matrices*; [Bhatia 2009](https://doi.org/10.1515/9781400827787), *Positive Definite Matrices*; [Karlin 1964](https://doi.org/10.1090/s0002-9947-1964-0168010-2), *Total positivity, absorption probabilities and applications*; [Schoenberg 1938](https://doi.org/10.1090/s0002-9947-1938-1501980-0), *Metric spaces and positive definite functions*; [Beckermann 2000](https://doi.org/10.1007/pl00005392), *The condition number of real Vandermonde, Krylov and positive definite Hankel matrices*


### Jacobi's Complementary-Minor Identity, Inverse Total Positivity, and Classical Kernels

`PaperLib.Analysis.TotalPositivity.JacobiInverse` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TotalPositivity/JacobiInverse.lean) · 31 public theorems · 3 definitions · 526 lines

This module develops Jacobi's complementary-minor formula for the inverse of a nonsingular matrix, its application to sign-conjugated inverses of totally positive and totally nonnegative matrices, and the total positivity of Vandermonde and Cauchy kernels:

1. **Alternating-sign diagonal matrix** (`Matrix.altSignMatrix`): the involutive diagonal matrix $\mathrm{diag}(1, -1, 1, \dots, (-1)^{n-1})$ over any commutative ring `R`, together with its transpose, self-inverse, unit, determinant, and two-sided minor conjugation identities.
2. **Complementary order-embeddings and shuffle permutations** (`Matrix.complEmb`, `Matrix.complEquiv`, `Matrix.sign_complShuffle`): given a strictly increasing index map `f : Fin k → Fin n`, the complementary order-embedding `Fin (n - k) ↪o Fin n` enumerating `Finset.univ \ Finset.univ.image f`, its disjoint range partition of `Fin n`, the induced equivalence `Fin k ⊕ Fin (n - k) ≃ Fin n`, and the exact permutation sign of the associated shuffle.
3. **Jacobi's complementary-minor identity** (`Matrix.det_inv_submatrix`, `Matrix.det_inv_submatrix_mul_det`, `Matrix.det_altSign_mul_inv_mul_altSign_submatrix`): via a $2 \times 2$ block triangular factorization, any $k \times k$ minor of $A^{-1}$ equals $(-1)^{\sum_a \alpha(a) + \sum_b \beta(b)} \det A[\beta^c \mid \alpha^c] / \det A$, and conjugating $A^{-1}$ on both sides by `Matrix.altSignMatrix` eliminates the sign factor.
4. **Total positivity and total nonnegativity of sign-conjugated inverses** (`Matrix.IsTotallyPositive.altSign_inv`, `Matrix.IsTotallyNonneg.altSign_inv`): if $A$ is nonsingular and totally positive (resp. totally nonnegative), then `altSignMatrix n K * A⁻¹ * altSignMatrix n K` is totally positive (resp. totally nonnegative).
5. **Vandermonde and Cauchy total positivity** (`Matrix.isTotallyPositive_vandermonde`, `Matrix.isTotallyNonneg_vandermonde`, `Matrix.isTotallyPositive_cauchyMatrix`, `Matrix.isTotallyPositive_cauchyMatrix_self`): total positivity and total nonnegativity of real Vandermonde matrices at ordered positive (resp. nonnegative) nodes via exponential kernels, and total positivity of real Cauchy matrices at strictly increasing positive nodes via Cauchy's determinant formula.
6. **Non-vacuity and sharpness witnesses**: explicit `Fin 2` witnesses for Vandermonde, Cauchy, and sign-conjugated inverse total positivity, together with a sharpness witness showing that $A^{-1}$ without alternating-sign conjugation fails total nonnegativity on `Matrix.vandermonde ![1, 2]`.

**Main declarations**

- `Matrix.altSignMatrix`, `Matrix.altSignMatrix_def`, `Matrix.altSignMatrix_apply`, `Matrix.transpose_altSignMatrix`, `Matrix.altSignMatrix_mul_self`, `Matrix.isUnit_altSignMatrix`, `Matrix.inv_altSignMatrix`, `Matrix.det_altSignMatrix`, `Matrix.det_submatrix_altSign_mul_mul_altSign`
- `Matrix.card_compl_image_eq`, `Matrix.complEmb`, `Matrix.complEmb_def`, `Matrix.mem_range_complEmb_iff`, `Matrix.complEmb_ne`, `Matrix.disjoint_range_complEmb`, `Matrix.range_union_range_complEmb`, `Matrix.bijective_sumElim_complEmb`, `Matrix.complEquiv`, `Matrix.complEquiv_apply_inl`, `Matrix.complEquiv_apply_inr`, `Matrix.sign_complShuffle`
- `Matrix.det_inv_submatrix_mul_det`, `Matrix.det_inv_submatrix`, `Matrix.det_altSign_mul_inv_mul_altSign_submatrix`
- `Matrix.IsTotallyPositive.altSign_inv`, `Matrix.IsTotallyNonneg.altSign_inv`
- `Matrix.isTotallyPositive_vandermonde`, `Matrix.isTotallyNonneg_vandermonde`, `Matrix.isTotallyPositive_cauchyMatrix`, `Matrix.isTotallyPositive_cauchyMatrix_self`
- `Matrix.isTotallyPositive_vandermonde_finTwo_witness`, `Matrix.isTotallyPositive_cauchyMatrix_self_finTwo_witness`, `Matrix.isTotallyPositive_altSign_inv_vandermonde_finTwo_witness`, `Matrix.not_isTotallyNonneg_inv_vandermonde_finTwo_witness`

**Literature-linked results**

- *theorem, exact match* — Jacobi's complementary-minor identity for matrix inverses, inverse total positivity under checkerboard conjugation, and Vandermonde/Cauchy total positivity. (31 declarations; Ando 1987; de Boor & Pinkus 1976; Cryer 1976)

**Sources**: [Pinkus 2009](https://doi.org/10.1017/cbo9780511691713), *Totally Positive Matrices*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Ando 1987](https://doi.org/10.1016/0024-3795(87)90313-2), *Totally positive matrices*; [de Boor & Pinkus 1976](https://doi.org/10.1007/bf01399609), *Backward error analysis for totally positive linear systems*; [Cryer 1976](https://doi.org/10.1016/0024-3795(76)90076-8), *Some properties of totally positive matrices*


### Total Nonnegativity of Jacobi Tridiagonal Matrices and Tridiagonal Toeplitz Determinants

`PaperLib.Analysis.TotalPositivity.JacobiTridiagonal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TotalPositivity/JacobiTridiagonal.lean) · 26 public theorems · 4 definitions · 720 lines

This module establishes Pinkus's contiguous-principal-minor characterization of total nonnegativity for finite (`Fin n × Fin n`) and infinite (`ℕ × ℕ`) tridiagonal (Jacobi) matrices over ordered commutative rings, together with exact characteristic-root determinant identities and negative- discriminant sign oscillation for tridiagonal Toeplitz matrices:

1. **Contiguous principal minors and Pinkus's Jacobi total nonnegativity criterion (`Matrix.HasNonnegContiguousPrincipalMinors`, `Matrix.IsTridiagonal.isTotallyNonneg_iff_hasNonnegContiguousPrincipalMinors`)**: over any ordered commutative ring `R`, an `n × n` tridiagonal matrix `A` is totally nonnegative if and only if every entry of `A` and every contiguous principal minor `A.contiguousSubmatrix k h h` is nonnegative.
2. **Infinite tridiagonal total nonnegativity (`Matrix.IsInfTridiagonal`, `Matrix.infContiguousPrincipalSubmatrix`, `Matrix.IsInfTridiagonal.isTotallyNonneg_iff`)**: an `ℕ × ℕ` tridiagonal matrix is totally nonnegative if and only if all of its entries and finite contiguous principal minors are nonnegative.
3. **Tridiagonal Toeplitz determinants, total nonnegativity, and sign oscillation (`Matrix.tridiagonalToeplitz`, `Matrix.det_tridiagonalToeplitz_eq_sum_pow`, `Matrix.isTotallyNonneg_tridiagonalToeplitz_of_discrim_nonneg`, `Matrix.exists_det_tridiagonalToeplitz_lt_zero`)**: homogeneous symmetric root-power expansion `(tridiagonalToeplitz a₂ a₁ a₀ n).det = ∑ k ∈ Finset.range (n + 1), r₁ ^ (n - k) * r₂ ^ k` when `r₁ + r₂ = a₁` and `r₁ * r₂ = a₂ * a₀`, distinct-root and repeated-root closed forms, total nonnegativity over `ℝ` for nonnegative entries and nonnegative discriminant `a₁ ^ 2 - 4 * a₀ * a₂ ≥ 0`, and existence of `n ≥ 1` with negative determinant over `ℝ` whenever `a₁ ^ 2 - 4 * a₀ * a₂ < 0`.
4. **Sharpness counterexample (`Matrix.exists_isTridiagonal_leadPrincipal_nonneg_not_isTotallyNonneg`)**: a `3 × 3` tridiagonal matrix over `ℝ` showing that nonnegativity of leading principal minors alone does not imply total nonnegativity when a leading diagonal entry vanishes.

**Main declarations**

- `Matrix.HasNonnegContiguousPrincipalMinors`, `Matrix.hasNonnegContiguousPrincipalMinors_def`, `Matrix.hasNonnegContiguousPrincipalMinors_iff`, `Matrix.IsTotallyNonneg.hasNonnegContiguousPrincipalMinors`, `Matrix.IsTridiagonal.isTotallyNonneg_of_hasNonnegContiguousPrincipalMinors`, `Matrix.IsTridiagonal.isTotallyNonneg_iff_hasNonnegContiguousPrincipalMinors`
- `Matrix.IsInfTridiagonal`, `Matrix.isInfTridiagonal_def`, `Matrix.isInfTridiagonal_iff`, `Matrix.infContiguousPrincipalSubmatrix`, `Matrix.infContiguousPrincipalSubmatrix_def`, `Matrix.infContiguousPrincipalSubmatrix_apply`, `Matrix.IsInfTridiagonal.isTotallyNonneg_of_contiguousPrincipal`, `Matrix.IsInfTridiagonal.isTotallyNonneg_iff`
- `Matrix.tridiagonalToeplitz`, `Matrix.tridiagonalToeplitz_def`, `Matrix.tridiagonalToeplitz_apply`, `Matrix.isTridiagonal_tridiagonalToeplitz`, `Matrix.det_tridiagonalToeplitz_zero`, `Matrix.det_tridiagonalToeplitz_one`, `Matrix.det_tridiagonalToeplitz_two`, `Matrix.det_tridiagonalToeplitz_add_two`, `Matrix.det_tridiagonalToeplitz_eq_sum_pow`, `Matrix.det_tridiagonalToeplitz_succ_of_roots`, `Matrix.sub_mul_det_tridiagonalToeplitz_eq_pow_sub_pow`, `Matrix.det_tridiagonalToeplitz_of_double_root`, `Matrix.det_tridiagonalToeplitz_nonneg_of_discrim_nonneg`, `Matrix.isTotallyNonneg_tridiagonalToeplitz_of_discrim_nonneg`, `Matrix.exists_det_tridiagonalToeplitz_lt_zero`
- `Matrix.exists_isTridiagonal_leadPrincipal_nonneg_not_isTotallyNonneg`

**Literature-linked results**

- *theorem, exact match* — Pinkus's contiguous-principal-minor characterization of total nonnegativity for finite and infinite tridiagonal matrices and exact tridiagonal Toeplitz determinant formulas. (26 declarations; Ando 1987; Gladwell 1998; Cryer 1976)

**Sources**: [Pinkus 2009](https://doi.org/10.1017/cbo9780511691713), *Totally Positive Matrices*; [Gantmacher & Krein 2002](https://doi.org/10.1090/chel/345), *Oscillation Matrices and Kernels and Small Vibrations of Mechanical Systems*; [Ando 1987](https://doi.org/10.1016/0024-3795(87)90313-2), *Totally positive matrices*; [Gladwell 1998](https://doi.org/10.1016/s0024-3795(97)00275-9), *Total positivity and the QR algorithm*; [Cryer 1976](https://doi.org/10.1016/0024-3795(76)90076-8), *Some properties of totally positive matrices*


### Karlin's Pólya Frequency Function and Power-Difference Determinant Signs

`PaperLib.Analysis.TotalPositivity.KarlinKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TotalPositivity/KarlinKernel.lean) · 24 public theorems · 5 definitions · 839 lines

Karlin's (1964) one-sided Pólya frequency function $\Omega(x) = x e^{-x} \mathbf{1}_{x > 0}$ (`Real.karlinOmega`), power-difference matrices `Matrix.rpowSubMatrix` with entries `(x i - y j) ^ α`, Karlin kernel matrices `Matrix.karlinOmegaMatrix` with entries `(Real.karlinOmega (x i - y j)) ^ α`, their diagonal-scaling equivalence when `∀ i j, y j < x i`, and Khare's (2020) exact determinant sign theorem via iterated 1D interval integration and the fundamental theorem of calculus.

**Main declarations**

- Karlin's function: `Real.karlinOmega`, `Real.karlinOmega_def`, `Real.karlinOmega_of_pos`, `Real.karlinOmega_of_nonpos`, `Real.karlinOmega_nonneg`, `Real.karlinOmega_pos_of_pos`
- Power-difference and Karlin kernel matrices: `Matrix.rpowSubMatrix`, `Matrix.rpowSubMatrix_def`, `Matrix.rpowSubMatrix_apply`, `Matrix.rpowSubMatrix_submatrix`, `Matrix.karlinOmegaMatrix`, `Matrix.karlinOmegaMatrix_def`, `Matrix.karlinOmegaMatrix_apply`, `Matrix.karlinOmegaMatrix_submatrix`, `Matrix.karlinOmegaMatrix_eq_diagonal_mul_rpowSubMatrix_mul_diagonal`
- Exact determinant signs and total positivity thresholds: `Matrix.det_rpowSubMatrix_eq_zero_of_nat`, `Matrix.prod_mul_det_rpowSubMatrix_pos`, `Matrix.det_rpowSubMatrix_pos_of_gt`, `Matrix.det_rpowSubMatrix_neg_of_mem_Ioo`, `Matrix.isTotallyPositive_rpowSubMatrix_of_gt`, `Matrix.isTotallyPositive_karlinOmegaMatrix_of_gt`, `Matrix.not_isTotallyNonnegOfOrder_karlinOmegaMatrix`, `Matrix.karlinOmegaMatrix_isTotallyPositiveOfOrder_pred_and_det_neg`, `Matrix.exists_isTotallyPositiveOfOrder_pred_and_det_neg`, `Matrix.exists_isTotallyPositiveOfOrder_pred_and_det_neg_of_two_le`
- Concrete `Fin 3` witnesses: `Matrix.karlinOmegaMatrix_half_finThree_isTotallyPositiveOfOrder_two_and_det_neg`, `Matrix.karlinOmegaMatrix_three_halves_finThree_isTotallyPositive`

**Literature-linked results**

- *theorem, exact match* — Positivity, monotonicity, and determinantal sign theorems for power-difference matrices and Karlin's one-sided Pólya frequency kernel. (24 declarations; Karlin 1964; Karlin 1957; Schoenberg 1951)

**Sources**: [Pinkus 2009](https://doi.org/10.1017/cbo9780511691713), *Totally Positive Matrices*; [Gasca & Micchelli 1996](https://doi.org/10.1007/978-94-015-8674-0), *Total Positivity and Its Applications*; [Karlin 1964](https://doi.org/10.1090/s0002-9947-1964-0168010-2), *Total positivity, absorption probabilities and applications*; [Karlin 1957](https://doi.org/10.1214/aoms/1177706960), *Polya Type Distributions, II*; [Schoenberg 1951](https://doi.org/10.1007/bf02790092), *On Polya frequency functions*


### Order-2 Total Nonnegativity, Kijima Uniform Monotonicity, and Absorbing Chain Log-Concavity

`PaperLib.Analysis.TotalPositivity.KijimaMonotonicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TotalPositivity/KijimaMonotonicity.lean) · 64 public theorems · 8 definitions · 1,115 lines

This module develops order-`2` total nonnegativity characterizations (`Matrix.IsTotallyNonnegOfOrder 2`), Kijima's upper-tail difference transformation and uniform monotonicity for finite-state Markov chains, and discrete log-concavity (increasing failure rate, IFR) of absorption times from the bottom state, connected to `IsLogConcaveSeq`, `IsLogConcaveFin`, `IsStrictLogConvexAt`, and `Matrix.lowerTriangularToeplitz`:

1. **Order-`2` total nonnegativity (`Matrix.IsTotallyNonnegOfOrder 2`)**: characterization by entrywise nonnegativity and nondecreasing `2 × 2` minors (`isTotallyNonnegOfOrder_two_iff`, `IsTotallyNonnegOfOrder.pairMinor_nonneg_le`), identity (`isTotallyNonnegOfOrder_two_one`), nonnegative scalar multiples (`IsTotallyNonnegOfOrder.smul_two`), natural-number powers (`IsTotallyNonnegOfOrder.pow_two`), and adjacent-minor characterization for nonnegative tridiagonal matrices (`isTotallyNonnegOfOrder_two_of_tridiagonal`).
2. **Upper-tail matrix, Kijima difference matrix, and uniform monotonicity**: `Matrix.tailMatrix`, `Matrix.kijimaMatrix`, `Matrix.IsUniformlyMonotone`, similarity matrices `lowerOnesMat` and `lowerDiffMat` (`lowerDiffMat * lowerOnesMat = 1`, `lowerOnesMat * lowerDiffMat = 1`, `tailMatrix P = P * lowerOnesMat`, `kijimaMatrix P = lowerDiffMat * P * lowerOnesMat`), multiplicativity (`kijimaMatrix_mul`, `kijimaMatrix_one`, `kijimaMatrix_pow`), closure of `IsUniformlyMonotone`, and tridiagonal Kijima formulas (`isUniformlyMonotone_of_tridiagonal`).
3. **Absorbing-boundary survival, discrete log-concavity (IFR), and Toeplitz lifts**: `Matrix.absorbingSurvival`, bounds/monotonicity, no internal zeros (`absorbingSurvival_noInternalZeros`), transient submatrix bridge (`pow_submatrix_castSucc_of_absorbing`, `absorbingSurvival_eq_sum_submatrix_pow`), discrete log-concavity under `IsTotallyNonnegOfOrder 2` and `IsUniformlyMonotone` (both pointwise and via `IsLogConcaveSeq` / `IsLogConcaveFin`), and order-`2` total nonnegativity of the lower-triangular Toeplitz matrix `lowerTriangularToeplitz (absorbingSurvival P)`.
4. **Concrete witnesses**: `finThreeBirthDeath` (both `IsTotallyNonnegOfOrder 2` and `IsUniformlyMonotone`, with `IsLogConcaveSeq` and `lowerTriangularToeplitz` order-`2` total nonnegativity), `finThreeNonLogConcave` (failing `IsTotallyNonnegOfOrder 2`, `IsUniformlyMonotone`, `IsLogConcaveSeq`, and Toeplitz order-`2` total nonnegativity, while satisfying `IsStrictLogConvexAt` at `1`), and `not_isTotallyNonnegOfOrder_two_neg_one`.

**Main declarations**

- `Matrix.isTotallyNonnegOfOrder_two_iff`, `Matrix.IsTotallyNonnegOfOrder.pairMinor_nonneg_le`, `Matrix.isTotallyNonnegOfOrder_two_one`, `Matrix.IsTotallyNonnegOfOrder.smul_two`, `Matrix.IsTotallyNonnegOfOrder.pow_two`, `Matrix.isTotallyNonnegOfOrder_two_of_tridiagonal`.
- `Matrix.lowerOnesMat`, `Matrix.lowerDiffMat`, `Matrix.tailMatrix`, `Matrix.kijimaMatrix`, `Matrix.kijimaMatrix_mul`, `Matrix.kijimaMatrix_pow`, `Matrix.IsUniformlyMonotone`, `Matrix.IsUniformlyMonotone.kijimaMatrix_nonneg`, `Matrix.IsUniformlyMonotone.pow`, `Matrix.isUniformlyMonotone_of_tridiagonal`.
- `Matrix.absorbingSurvival`, `Matrix.pow_submatrix_castSucc_of_absorbing`, `Matrix.absorbingSurvival_eq_sum_submatrix_pow`, `Matrix.absorbingSurvival_noInternalZeros`, `Matrix.absorbingSurvival_logConcave_of_isTotallyNonnegOfOrder_two`, `Matrix.absorbingSurvival_logConcave_of_isUniformlyMonotone`, `Matrix.isLogConcaveSeq_absorbingSurvival_of_isTotallyNonnegOfOrder_two`, `Matrix.isLogConcaveSeq_absorbingSurvival_of_isUniformlyMonotone`, `Matrix.isLogConcaveFin_absorbingSurvival_of_isTotallyNonnegOfOrder_two`, `Matrix.isLogConcaveFin_absorbingSurvival_of_isUniformlyMonotone`, and the order-`2` lower-triangular Toeplitz total-nonnegativity lifts for `absorbingSurvival P` under `IsTotallyNonnegOfOrder 2` and `IsUniformlyMonotone`.
- `Matrix.finThreeBirthDeath`, `Matrix.finThreeBirthDeath_properties`, `Matrix.isLogConcaveSeq_absorbingSurvival_finThreeBirthDeath`, `Matrix.isTotallyNonnegOfOrder_two_lowerTriangularToeplitz_finThreeBirthDeath`, `Matrix.finThreeNonLogConcave`, `Matrix.finThreeNonLogConcave_properties`, `Matrix.not_isLogConcaveSeq_absorbingSurvival_finThreeNonLogConcave`, `Matrix.isStrictLogConvexAt_absorbingSurvival_finThreeNonLogConcave_one`, `Matrix.not_isTotallyNonnegOfOrder_two_lowerTriangularToeplitz_finThreeNonLogConcave`, `Matrix.not_isTotallyNonnegOfOrder_two_neg_one`.

**Literature-linked results**

- *theorem, exact match* — Order-2 total nonnegativity characterizations, Kijima's upper-tail transformation equivalence, and discrete log-concavity of absorbing Markov chain survival times. (62 declarations; Keilson & Kester 1977; Kijima 1998; Karlin 1964)

**Sources**: [Kijima 1997](https://doi.org/10.1007/978-1-4899-3132-0), *Markov Processes for Stochastic Modeling*; [Fallat & Johnson 2011](https://doi.org/10.23943/princeton/9780691121574.001.0001), *Totally Nonnegative Matrices*; [Keilson & Kester 1977](https://doi.org/10.1016/0304-4149(77)90033-3), *Monotone matrices and monotone Markov processes*; [Kijima 1998](https://doi.org/10.1017/s002190020001620x), *Hazard rate and reversed hazard rate monotonicities in continuous-time Markov chains*; [Karlin 1964](https://doi.org/10.1090/s0002-9947-1964-0168010-2), *Total positivity, absorption probabilities and applications*


### Lower-Triangular Fekete Criterion for Total Positivity

`PaperLib.Analysis.TotalPositivity.LowerTriangularFekete` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TotalPositivity/LowerTriangularFekete.lean) · 16 public theorems · 3 definitions · 951 lines

This module establishes structural determinant identities for lower-triangular matrices, the three-term column-deletion Plücker identity with an arbitrary deleted row, Fekete's lemma for rectangular `n × k` real matrices assuming positivity of minors on the first `k - 1` columns, and the lower-triangular Fekete criterion for total nonnegativity (and positivity of all admissible minors) of order `r` for both finite `Matrix (Fin N) (Fin N) ℝ` and infinite `Matrix ℕ ℕ ℝ`.

**Main declarations**

- `Matrix.IsAdmissibleMinor`, `Matrix.isAdmissibleMinor_def`, `Matrix.isAdmissibleMinor_iff`
- `Matrix.IsLowerTriangular.det_submatrix_eq_zero_of_lt`, `Matrix.IsLowerTriangular.det_submatrix_eq_zero_of_not_admissible`
- `Matrix.IsLowerTriangular.det_submatrix_eq_mul_of_cut`, `Matrix.IsLowerTriangular.det_submatrix_eq_mul_of_lt_succ`
- `Matrix.det_submatrix_delete_three_term`
- `Matrix.det_submatrix_pos_of_fekete`
- `Matrix.IsLowerTriangular.admissible_minor_pos_of_contiguous_pos`, `Matrix.IsLowerTriangular.isTotallyNonnegOfOrder_of_contiguous_pos`, `Matrix.IsLowerTriangular.admissible_minor_pos_nat_of_contiguous_pos`, `Matrix.IsLowerTriangular.isTotallyNonnegOfOrder_nat_of_contiguous_pos`
- Witnesses: `Matrix.lowerTriangularPascalThree`, `Matrix.exists_isLowerTriangular_isTotallyNonnegOfOrder_finThree`, `Matrix.exists_isLowerTriangular_posEntries_not_isTotallyNonnegOfOrder_two`

**Literature-linked results**

- *theorem, exact match* — Three-term column-deletion Plücker identities, structural determinant cuts, and the lower-triangular Fekete criterion for total positivity. (16 declarations; Gasca & Peña 1992; Fomin & Zelevinsky 2000; Ando 1987)

**Sources**: [Pinkus 2009](https://doi.org/10.1017/cbo9780511691713), *Totally Positive Matrices*; [Fallat & Johnson 2011](https://doi.org/10.23943/princeton/9780691121574.001.0001), *Totally Nonnegative Matrices*; [Gasca & Peña 1992](https://doi.org/10.1016/0024-3795(92)90226-z), *Total positivity and Neville elimination*; [Fomin & Zelevinsky 2000](https://doi.org/10.1007/bf03024444), *Total Positivity: Tests and Parametrizations*; [Ando 1987](https://doi.org/10.1016/0024-3795(87)90313-2), *Totally positive matrices*


### Whitney Density, Pinkus Duality, and Order-Bounded Variation Diminishing

`PaperLib.Analysis.TotalPositivity.OrderVariationDiminishing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TotalPositivity/OrderVariationDiminishing.lean) · 51 public theorems · 5 definitions · 1,413 lines

Alternating vectors (`Matrix.IsAlternatingVec`, `Matrix.altVec`, `Matrix.altSign`), Pinkus's sign-change duality (`Matrix.strongSignChanges_add_weakSignChanges_altSign`), order-bounded Whitney density of totally positive matrices inside totally nonnegative matrices, strict and weak variation-diminishing predicates (`Matrix.HasStrictVariationDiminishingAt`, `Matrix.HasWeakVariationDiminishingAt`) built on canonical `SignVariations` invariants, sign-block column aggregation (`Matrix.exists_mulVec_eq_isTotallyPositive_altVec`), order-bounded variation diminution for `TP_r` and `TN_r`, order-bounded and full variation-diminishing characterizations of `TP_k`, `TP`, `TN_k`, and `TN`, and concrete `Fin 2` / `Fin 3` witnesses.

**Main declarations**

- Alternating vectors & Pinkus duality: `Matrix.IsAlternatingVec` (`_def`, `_iff`), `Matrix.altVec` (`_def`, `_apply`, `Matrix.isAlternatingVec_altVec`), `Matrix.altSign` (`_def`, `_apply`, `altSign_altSign`, `altSign_zero`, `altSign_eq_zero_iff`, `altSign_smul`), `Matrix.weakSignChanges_eq_sub_one_of_isAlternatingVec`, `Matrix.strongSignChanges_add_weakSignChanges_altSign`, `Matrix.strongSignChanges_single`, `Matrix.firstNonzeroSign_eq_sign_of_lt`, `Matrix.lastNonzeroSign_eq_sign_of_lt`, `Matrix.firstNonzeroSign_eq_sign_zero_of_ne_zero`, `Matrix.lastNonzeroSign_eq_sign_last_of_ne_zero`, `Matrix.firstNonzeroSign_eq_firstStrongSign_of_weakSignChanges_eq_strongSignChanges`, `Matrix.lastNonzeroSign_eq_lastStrongSign_of_weakSignChanges_eq_strongSignChanges`.
- Whitney's density theorem: `Matrix.exists_isTotallyPositiveOfOrder_abs_sub_lt`, `Matrix.exists_tendsto_isTotallyPositiveOfOrder`, `Matrix.isClosed_isTotallyNonnegOfOrder`, `Matrix.closure_isTotallyPositiveOfOrder`, `Matrix.dense_isTotallyPositiveOfOrder`, `Matrix.exists_isTotallyPositive_abs_sub_lt`, `Matrix.exists_tendsto_isTotallyPositive`.
- Variation-diminishing predicates: `Matrix.HasStrictVariationDiminishingAt`, `Matrix.HasWeakVariationDiminishingAt` (`_def`, `_iff`, `hasWeakVariationDiminishingAt_zero`, `.hasWeakVariationDiminishingAt`, `.smul_of_ne_zero`, `hasStrictVariationDiminishingAt_neg_iff`, `hasWeakVariationDiminishingAt_neg_iff`, `.submatrix`).
- Column aggregation & order-bounded variation diminishing: `Matrix.exists_mulVec_eq_isTotallyPositive_altVec`, `Matrix.IsTotallyPositiveOfOrder.hasStrictVariationDiminishingAt_of_weakSignChanges_lt`, `Matrix.IsTotallyNonnegOfOrder.hasWeakVariationDiminishingAt_of_weakSignChanges_lt`.
- Order-bounded and full characterizations: `Matrix.isTotallyPositiveOfOrder_iff_variationDiminishing`, `Matrix.isTotallyPositive_iff_variationDiminishing`, `Matrix.isTotallyNonnegOfOrder_iff_variationDiminishing`, `Matrix.isTotallyNonnegRect_iff_variationDiminishing`.
- Witnesses: `Matrix.exists_isTotallyPositiveOfOrder_abs_sub_lt_finTwo`, `Matrix.exists_isTotallyPositive_variationDiminishing_finTwo`, `Matrix.exists_isTotallyPositiveOfOrder_two_det_neg_variationDiminishing_finThree`.

**Literature-linked results**

- *theorem, exact match* — Pinkus's strong/weak sign-change duality identity, order-bounded Whitney density, and order-bounded variation-diminishing theorems. (51 declarations; Schoenberg 1930; Whitney 1952; Brown, Johnstone & Macgibbon 1981)

**Sources**: [Pinkus 2009](https://doi.org/10.1017/cbo9780511691713), *Totally Positive Matrices*; [Gantmacher & Krein 2002](https://doi.org/10.1090/chel/345), *Oscillation Matrices and Kernels and Small Vibrations of Mechanical Systems*; [Schoenberg 1930](https://doi.org/10.1007/bf01194637), *Über variationsvermindernde lineare Transformationen*; [Whitney 1952](https://doi.org/10.1007/bf02786969), *A reduction theorem for totally positive matrices*; [Brown, Johnstone & Macgibbon 1981](https://doi.org/10.1080/01621459.1981.10477730), *Variation Diminishing Transformations: A Direct Approach to Total Positivity and its Statistical Applications*


### Sign Changes, Rolle Zero Bounds, and Karlin's Oscillation Theorem

`PaperLib.Analysis.TotalPositivity.Oscillation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TotalPositivity/Oscillation.lean) · 39 public theorems · 4 definitions · 1,051 lines

Sign-change counting (`Function.signChanges`, `Function.signChangesOn`) on linearly ordered domains, tail constant-sign bounds on `ℕ`, Borel measurability of lower sets in ordered spaces, alternating measurable interval partitions, distinct zero counting (`Real.zeroCountOn`) and Rolle bounds on intervals, Karlin's oscillation (zero-counting) theorem for integral transforms against totally positive kernels, and total positivity of the Poisson kernel on `(0, ∞)` with its boundary breakdown at `0`.

**Main declarations**

- `IsLowerSet.measurableSet`, `Function.signChanges`, `Function.signChangesOn`, `Function.signChanges_le_iff`, `Function.natCast_le_signChanges_iff_exists_strictMono`, `Function.signChangesOn_univ`, `Function.signChangesOn_mono`, `Function.signChanges_comp_strictMono`, `Function.signChanges_eq_zero_of_nonneg`, `Function.signChanges_eq_zero_of_nonpos`, `Function.signChanges_neg`, `Function.signChanges_mul_pos`, `Function.signChanges_nat_le_of_const_sign_ge`, `Function.exists_alternating_partition_of_signChanges_le`, `Function.exists_measurable_alternating_partition_of_signChanges_le`.
- `Real.zeroCountOn`, `Real.zeroCountOn_mul_of_ne_zero`, `Real.zeroCountOn_div_of_ne_zero`, `Real.zeroCountOn_insert_of_eq_zero`, `Real.zeroCountOn_le_of_hasDerivAt_interior_add_one`, `Real.zeroCountOn_le_deriv_interior_add_one`, `Real.zeroCountOn_le_deriv_add_one`, `Real.zeroCountOn_Icc_le_deriv_add_one`, `Real.zeroCountOn_Ioc_le_deriv_add_one`.
- `Matrix.IsTotallyPositive.encard_integral_eq_zero_le_signChanges`, `Matrix.IsTotallyPositive.encard_integral_eq_zero_le_signChanges_of_exists_ne_zero`, `Real.zeroCountOn_integral_le_signChanges`, `Real.zeroCountOn_integral_le_signChanges_of_exists_ne_zero`, `Matrix.isTotallyPositive_poissonPMF`, `Matrix.not_isTotallyPositive_poissonPMF_Ici_zero`, `Real.zeroCountOn_poissonPMF_twoPoint_witness`.

**Literature-linked results**

- *theorem, exact match* — Borel measurability of lower sets, alternating interval partitions, Rolle-type zero bounds, and Karlin's integral oscillation theorem. (39 declarations; Karlin 1964; Karlin 1957; Schoenberg 1930)

**Sources**: [Pinkus 2009](https://doi.org/10.1017/cbo9780511691713), *Totally Positive Matrices*; [Gantmacher & Krein 2002](https://doi.org/10.1090/chel/345), *Oscillation Matrices and Kernels and Small Vibrations of Mechanical Systems*; [Karlin 1964](https://doi.org/10.1090/s0002-9947-1964-0168010-2), *Total positivity, absorption probabilities and applications*; [Karlin 1957](https://doi.org/10.1214/aoms/1177706960), *Polya Type Distributions, II*; [Schoenberg 1930](https://doi.org/10.1007/bf01194637), *Über variationsvermindernde lineare Transformationen*


### Sign Variations, Eigenvector Oscillation, and Strict Interlacing for Oscillatory Matrices

`PaperLib.Analysis.TotalPositivity.OscillatorySignVariation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TotalPositivity/OscillatorySignVariation.lean) · 31 public theorems · 5 definitions · 1,265 lines

This module establishes the Gantmacher–Krein sign-variation theory, eigenvector oscillation and endpoint-sign theorems, the diagonal adjugate spectral formula, and strict eigenvalue interlacing for real oscillatory matrices and their leading and trailing principal submatrices, entirely under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`signVarStrict`, `signVarStrict_def`, `IsRealSignCompletion`, `isRealSignCompletion_iff`, `signVarMin`, `signVarMin_def`, `signVarMax`, `signVarMax_def`, `signVarStrict_le`, `signVarMin_le_of_isRealSignCompletion`, `le_signVarMax_of_isRealSignCompletion`, `signVarMin_le_signVarMax`, `signVarStrict_add_altSign`, `signVarMin_add_signVarMax_altSign`, `signVarStrict_smul_of_ne_zero`, `signVarMin_smul_of_ne_zero`, `signVarMax_smul_of_ne_zero`, `ne_zero_boundary_of_signVarMin_eq_signVarMax`, `exists_alternating_subseq_of_signVarStrict`, `endpoint_sign_of_signVarMin_eq_signVarMax`, `signVarMax_le_of_pluckerVec_pos`, `signVarMax_le_of_pluckerVec_pos_or_neg`, `IsOscillatory.eigenvector_signVar_and_endpoints`, `IsOscillatory.eigenvector_boundary_sign`, `IsOscillatory.left_eigenvector_boundary_sign`, `IsOscillatory.eval_submatrix_charpoly_eq`, `IsOscillatory.eval_submatrix_castSucc_charpoly_eq`, `IsOscillatory.eval_submatrix_succ_charpoly_eq`, `IsOscillatory.submatrix_charpoly_mul_derivative_pos`, `IsOscillatory.submatrix_succ_charpoly_mul_derivative_pos`, `IsOscillatory.exists_strict_interlacing_castSucc`, `IsOscillatory.exists_strict_interlacing_succ`, `IsOscillatory.strict_interlacing_castSucc`, `IsOscillatory.strict_interlacing_succ`, `exists_oscillatory_strict_interlacing_fin_two`

**Literature-linked results**

- *theorem, exact match* — Gantmacher-Krein eigenvector oscillation and endpoint-sign theorems, diagonal adjugate spectral identities, and strict eigenvalue interlacing. (31 declarations; Schoenberg 1930; Brown, Johnstone & Macgibbon 1981; Koev & Dopico 2007)

**Sources**: [Gantmacher & Krein 2002](https://doi.org/10.1090/chel/345), *Oscillation Matrices and Kernels and Small Vibrations of Mechanical Systems*; [Pinkus 2009](https://doi.org/10.1017/cbo9780511691713), *Totally Positive Matrices*; [Schoenberg 1930](https://doi.org/10.1007/bf01194637), *Über variationsvermindernde lineare Transformationen*; [Brown, Johnstone & Macgibbon 1981](https://doi.org/10.1080/01621459.1981.10477730), *Variation Diminishing Transformations: A Direct Approach to Total Positivity and its Statistical Applications*; [Koev & Dopico 2007](https://doi.org/10.1016/j.laa.2007.02.012), *Accurate eigenvalues of certain sign regular matrices*


### Spectral Theory of Oscillatory Matrices and Oriented Plücker Positivity

`PaperLib.Analysis.TotalPositivity.OscillatorySpectral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TotalPositivity/OscillatorySpectral.lean) · 9 public theorems · 3 definitions · 1,100 lines

This module establishes the Gantmacher–Krein simple positive spectrum theorem, biorthogonal real diagonalizability, strict sign constancy of leading compound Plücker vectors, and oriented Plücker-positive spectral decompositions for real oscillatory matrices, entirely under standard Lean axioms.

**Main declarations**

- Gantmacher–Krein simple positive spectrum: `Matrix.exists_strictAnti_pos_charpoly_of_compoundMatrix_isPrimitive`, `Matrix.exists_strictAnti_pos_charpoly_of_compoundMatrix_isIrreducible_diag_pos`, `Matrix.IsOscillatory.exists_strictAnti_pos_charpoly`.
- Real diagonalizability and biorthogonal spectral decompositions: `Matrix.IsOscillatory.exists_spectral_decomposition`, `Matrix.exists_spectral_decomposition_finPosBidiagProd`.
- Leading Plücker sign constancy and oriented spectral decompositions: `Matrix.IsOscillatory.exists_pluckerVec_pos_or_neg`, `Matrix.IsOscillatory.exists_oriented_spectral_decomposition`.
- Concrete witnesses: `Matrix.exists_finPosBidiagProd_oscillatory_fin_two`, `Matrix.exists_finPosBidiagProd_oscillatory_not_totallyPositive_fin_three`.

**Literature-linked results**

- *theorem, exact match* — Simplicity and positivity of oscillatory eigenvalues, biorthogonal real diagonalizability, strict sign constancy of compound Plücker vectors, and oriented spectral decompositions. (9 declarations; Ando 1987; Fallat 2001; Koev & Dopico 2007)

**Sources**: [Gantmacher & Krein 2002](https://doi.org/10.1090/chel/345), *Oscillation Matrices and Kernels and Small Vibrations of Mechanical Systems*; [Fallat & Johnson 2011](https://doi.org/10.23943/princeton/9780691121574.001.0001), *Totally Nonnegative Matrices*; [Ando 1987](https://doi.org/10.1016/0024-3795(87)90313-2), *Totally positive matrices*; [Fallat 2001](https://doi.org/10.1080/00029890.2001.11919801), *Bidiagonal Factorizations of Totally Nonnegative Matrices*; [Koev & Dopico 2007](https://doi.org/10.1016/j.laa.2007.02.012), *Accurate eigenvalues of certain sign regular matrices*


### Adm–Garloff's Partial Total Positivity Theorem and Cauchon Characterization

`PaperLib.Analysis.TotalPositivity.PartialTotalPositivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TotalPositivity/PartialTotalPositivity.lean) · 10 public theorems · 0 definitions · 846 lines

Adm–Garloff's partial total positivity theorem for Cauchon's deleting derivations algorithm on real totally positive matrices (`Matrix.IsTotallyPositive.cauchonAt_rowStart_isTotallyPositive`, `Matrix.IsTotallyPositive.cauchonAt_top_isTotallyPositive`, `Matrix.IsTotallyPositive.cauchonMatrix_partialTP`), strict entrywise positivity throughout the trajectory (`Matrix.IsTotallyPositive.cauchonAt_entry_pos`, `Matrix.IsTotallyPositive.cauchonMatrix_entry_pos`, `Matrix.IsTotallyPositive.cauchonOutput_entry_pos`), the entrywise positivity characterization and bijection onto entrywise positive real matrices (`Matrix.isTotallyPositive_iff_forall_cauchonOutput_pos`, `Matrix.cauchonOutput_bijOn_pos`), and the `Fin 2` separation witness `Matrix.cauchonOutput_finTwo_witness`.

**Main declarations**

- Adm–Garloff partial total positivity: `Matrix.IsTotallyPositive.cauchonAt_rowStart_isTotallyPositive`, `Matrix.IsTotallyPositive.cauchonAt_top_isTotallyPositive`, `Matrix.IsTotallyPositive.cauchonMatrix_partialTP`
- Entrywise positivity & characterization: `Matrix.IsTotallyPositive.cauchonAt_entry_pos`, `Matrix.IsTotallyPositive.cauchonMatrix_entry_pos`, `Matrix.IsTotallyPositive.cauchonOutput_entry_pos`, `Matrix.isTotallyPositive_of_forall_cauchonOutput_pos`, `Matrix.isTotallyPositive_iff_forall_cauchonOutput_pos`, `Matrix.cauchonOutput_bijOn_pos`
- Benchmark witness: `Matrix.cauchonOutput_finTwo_witness`

**Literature-linked results**

- *theorem, close match* — Partial total positivity preservation and entrywise positivity criteria across intermediate and final states of Cauchon's deleting derivations algorithm. (10 declarations; Cauchon 2003; Goodearl, Launois & Lenagan 2011; Goodearl, Launois & Lenagan 2011)

**Sources**: [Fallat & Johnson 2011](https://doi.org/10.23943/princeton/9780691121574.001.0001), *Totally Nonnegative Matrices*; [Pinkus 2009](https://doi.org/10.1017/cbo9780511691713), *Totally Positive Matrices*; [Cauchon 2003](https://doi.org/10.1016/s0021-8693(02)00542-2), *Effacement des dérivations et spectres premiers des algèbres quantiques*; [Goodearl, Launois & Lenagan 2011](https://doi.org/10.1016/j.aim.2010.07.010), *Totally nonnegative cells and matrix Poisson varieties*; [Goodearl, Launois & Lenagan 2011](https://doi.org/10.1007/s00209-010-0714-5), *Torus-invariant prime ideals in quantum matrices, totally nonnegative cells and symplectic leaves*


### Lower-Triangular Pascal Matrices, Bidiagonal Factorization, and Total Positivity

`PaperLib.Analysis.TotalPositivity.PascalMatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TotalPositivity/PascalMatrix.lean) · 19 public theorems · 3 definitions · 820 lines

Flags: 1 formalization caveat

Bidiagonal factorization of the finite `n × n` lower-triangular Pascal matrix `Matrix.of fun (i j : Fin n) ↦ (i.1.choose j.1 : R)` into elementary shear steps `Matrix.bidiagStep` and sweeps `Matrix.bidiagSweep`, its total nonnegativity `Matrix.IsTotallyNonneg`, and strict positivity and nonvanishing of every admissible minor (and exact vanishing of every non-admissible minor) over ordered and characteristic-zero rings under standard Lean axioms.

**Main declarations**

- `Matrix.bidiagStep`, `Matrix.bidiagStep_def`, `Matrix.bidiagStep_apply`, `Matrix.bidiagStep_mul_apply`, `Matrix.det_submatrix_bidiagStep`, `Matrix.isTotallyNonneg_bidiagStep`
- `Matrix.bidiagSweep`, `Matrix.bidiagSweep_def`, `Matrix.bidiagSweep_of_le`, `Matrix.bidiagSweep_eq_step_mul`, `Matrix.bidiagSweep_mul_apply`, `Matrix.bidiagSweep_apply`, `Matrix.isTotallyNonneg_bidiagSweep`, `Matrix.lowerPascal_eq_prod_bidiagSweep`, `Matrix.isTotallyNonneg_lowerPascal`
- `Matrix.det_submatrix_lowerPascal_pos`, `Matrix.det_submatrix_lowerPascal_eq_zero_of_not_le`, `Matrix.det_submatrix_lowerPascal_pos_iff`, `Matrix.det_submatrix_lowerPascal_ne_zero`, `Matrix.det_submatrix_lowerPascal_ne_zero_iff`
- `Matrix.lowerPascal_totalNonneg_finThree_witness`

**Literature-linked results**

- *theorem, exact match* — Exact bidiagonal sweep factorization and total nonnegativity of finite lower-triangular Pascal matrices. (19 declarations; Brawer & Pirovino 1992; Edelman & Strang 2004; Fallat 2001)

**Sources**: [Fallat & Johnson 2011](https://doi.org/10.23943/princeton/9780691121574.001.0001), *Totally Nonnegative Matrices*; [Pinkus 2009](https://doi.org/10.1017/cbo9780511691713), *Totally Positive Matrices*; [Brawer & Pirovino 1992](https://doi.org/10.1016/0024-3795(92)90038-c), *The linear algebra of the Pascal matrix*; [Edelman & Strang 2004](https://doi.org/10.1080/00029890.2004.11920065), *Pascal Matrices*; [Fallat 2001](https://doi.org/10.1080/00029890.2001.11919801), *Bidiagonal Factorizations of Totally Nonnegative Matrices*


### Peña's Block Parametrization of Sign Consistency

`PaperLib.Analysis.TotalPositivity.PenaBlock` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TotalPositivity/PenaBlock.lean) · 34 public theorems · 11 definitions · 1,270 lines

For `1 ≤ m < n` and an `n × m` matrix `X` whose leading `m × m` block `X₀` is invertible, this module formalizes Peña's block parametrization of `m`-sign consistency and strict `m`-sign consistency via the `(n - m) × m` block matrix `C = B * K_m`, where `X * X₀⁻¹ = [I_m; B]` and `K_m = Matrix.signedAntidiag R m`.

**Main declarations**

- `Matrix.leadingSquareBlock`, `Matrix.trailingRowsBlock`, `Matrix.penaBlockMatrix`: leading `m × m` block, trailing `(n - m) × m` block, and Peña's block matrix `C = B * K_m`, with `_def` / `_apply` APIs and block-partition identities for `X * X₀⁻¹ * K_m`.
- `Matrix.penaMinorIndexEquiv`: explicit canonical bijection between non-leading row embeddings `γ ≠ Fin.castLEOrderEmb hmn.le` and `Σ r : Finset.Icc 1 (min m (n - m)), (Fin r.1 ↪o Fin (n - m)) × (Fin r.1 ↪o Fin m)`.
- `Matrix.det_submatrix_eq_det_leadingSquareBlock_mul_penaBlockMatrix`, `Matrix.det_submatrix_eq_det_leadingSquareBlock_mul_penaBlockMatrix_of_det_ne_zero`: Peña's determinant identity `det X[γ | all] = det(X₀) * det C[α | β]`.
- `Matrix.isSignConsistent_iff_isTotallyNonnegRect_penaBlockMatrix`, `Matrix.isStrictlySignConsistent_iff_isTotallyPositive_penaBlockMatrix`, `Matrix.isSignConsistent_iff_isTotallyNonnegRect_penaBlockMatrix_of_det_ne_zero`, `Matrix.isStrictlySignConsistent_iff_isTotallyPositive_penaBlockMatrix_of_det_ne_zero`: characterizations `X ∈ SC_m ↔ C ∈ TN` and `X ∈ SSC_m ↔ C ∈ TP`.
- `Matrix.penaBlockMatrix_witness_finThree_finTwo`, `Matrix.isTotallyPositive_penaBlockMatrix_witness_finThree_finTwo`, `Matrix.exists_isTotallyPositive_penaBlockMatrix_finThree_finTwo`: concrete `Fin 3 × Fin 2` Vandermonde-transpose witness with Peña block matrix `(2, 1) ∈ TP`.

**Literature-linked results**

- *theorem, exact match* — Peña's block characterization reducing m-sign consistency and strict m-sign consistency of rectangular matrices to total nonnegativity/positivity of the block parameter C. (34 declarations; Peña 2003; Garloff 1982; Carnicer & Peña 1994)

**Sources**: [Pinkus 2009](https://doi.org/10.1017/cbo9780511691713), *Totally Positive Matrices*; [Gasca & Micchelli 1996](https://doi.org/10.1007/978-94-015-8674-0), *Total Positivity and Its Applications*; [Peña 2003](https://doi.org/10.1016/s0024-3795(02)00437-8), *On nonsingular sign regular matrices*; [Garloff 1982](https://doi.org/10.1016/0024-3795(82)90010-6), *Criteria for sign regularity of sets of matrices*; [Carnicer & Peña 1994](https://doi.org/10.1016/0167-8396(94)90056-6), *Totally positive bases for shape preserving curve design and optimality of B-splines*


### Positive-Definiteness Criteria, Hadamard Powers, and Strict Infinite Divisibility

`PaperLib.Analysis.TotalPositivity.PosDefCriterion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TotalPositivity/PosDefCriterion.lean) · 34 public theorems · 4 definitions · 1,029 lines

Entrywise Hadamard powers (`Matrix.hadamardPow`), entrywise logarithms (`Matrix.entrywiseLog`), logarithmic cores (`Matrix.logCore`), Sylvester's leading-minor criterion, the all-principal-minors PSD criterion, adjugate PSD closure and Frobenius trace nonnegativity, Schur's strict Hadamard product theorem, the FitzGerald–Horn theorem (PSD and strict PD forms), conditionally PSD matrices, and the strict infinite divisibility TFAE, with `Fin 2` witnesses.

**Main declarations**

- `Matrix.hadamardPow`, `Matrix.hadamardPow_def`, `Matrix.hadamardPow_apply`, `Matrix.hadamardPow_one`, `Matrix.hadamardPow_transpose`, `Matrix.hadamardPow_submatrix`, `Matrix.hadamardPow_hadamardPow`, `Matrix.hadamardPow_diagonal_mul_mul_diagonal`, `Matrix.hadamardPow_isHermitian`
- `Matrix.entrywiseLog`, `Matrix.entrywiseLog_def`, `Matrix.entrywiseLog_apply`, `Matrix.entrywiseLog_transpose`, `Matrix.entrywiseLog_isHermitian`
- `Matrix.logCore`, `Matrix.logCore_def`, `Matrix.logCore_apply`, `Matrix.logCore_eq_add_sub_sub`, `Matrix.logCore_transpose`, `Matrix.logCore_isHermitian`, `Matrix.logCore_diagonal_mul_mul_diagonal`
- `Matrix.IsHermitian.posDef_iff_leadingPrincipalMinor_pos`, `Matrix.det_add_diagonal_eq_sum_principalMinor`, `Matrix.IsHermitian.posSemidef_iff_principalMinor_nonneg`
- `Matrix.PosSemidef.adjugate`, `Matrix.PosSemidef.trace_mul_nonneg`
- `Matrix.PosSemidef.hadamard_posDef_of_diag_pos`, `Matrix.PosSemidef.hadamardPow`, `Matrix.PosDef.hadamardPow`
- `Matrix.IsCondPosSemidef`, `Matrix.isCondPosSemidef_def`, `Matrix.PosSemidef.isCondPosSemidef`, `Matrix.isCondPosSemidef_entrywiseLog_iff_posSemidef_logCore`, `Matrix.isCondPosSemidef_entrywiseLog_tfae`
- `Matrix.exists_isCondPosSemidef_and_not_posSemidef_finTwo`, `Matrix.exists_not_isCondPosSemidef_finTwo`, `Matrix.exists_posDef_entrywiseLog_isCondPosSemidef_finTwo`, `Matrix.exists_isHermitian_not_posSemidef_finTwo`

**Literature-linked results**

- *theorem, exact match* — Sylvester's leading-minor and all-principal-minors PSD criteria, adjugate PSD closure, and Schoenberg/FitzGerald-Horn Hadamard-power infinite divisibility theorems. (34 declarations; FitzGerald & Horn 1977; Schoenberg 1938)

**Sources**: [Bhatia 2009](https://doi.org/10.1515/9781400827787), *Positive Definite Matrices*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Bhatia 1997](https://doi.org/10.1007/978-1-4612-0653-8), *Matrix Analysis*; [FitzGerald & Horn 1977](https://doi.org/10.1016/0022-247x(77)90167-6), *On fractional Hadamard powers of positive definite matrices*; [Schoenberg 1938](https://doi.org/10.1090/s0002-9947-1938-1501980-0), *Metric spaces and positive definite functions*


### Production Matrices, Output Matrices, and Total Nonnegativity

`PaperLib.Analysis.TotalPositivity.ProductionMatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TotalPositivity/ProductionMatrix.lean) · 77 public theorems · 12 definitions · 1,406 lines

This module develops infinite production matrices, output matrices, Hankel and Toeplitz total nonnegativity, polynomial reversal, weighted binomial transformations, and the binomial row-generating matrix method over partially ordered commutative rings.

**Main results**

- `Matrix.IsHankelTotallyNonnegOfOrder`, `Matrix.IsHankelTotallyNonneg`, `Matrix.IsToeplitzTotallyNonnegOfOrder`, `Matrix.IsToeplitzTotallyNonneg`: order-`r` and full Hankel and lower-Toeplitz total nonnegativity.
- `Polynomial.revPolyAt`, `Matrix.isHankelTotallyNonnegOfOrder_revPolyAt_iff`, `Matrix.isHankelTotallyNonneg_revPolyAt_iff`: polynomial reversal preserves and reflects coefficientwise Hankel total nonnegativity for degree-bounded polynomial sequences.
- `Matrix.outputMatrix`, `Matrix.outputZeroCol`, `Matrix.shiftUp_finMul_outputMatrix`, `Matrix.eq_outputMatrix_of_shiftUp_finMul`, `Matrix.outputMatrix_eq_iff_eq_ltInv_finMul_shiftUp_finMul`, `Matrix.augmentedProdMatrix`, `Matrix.borderOne`, `Matrix.outputMatrix_eq_borderOne_finMul_augmentedProdMatrix`: output matrices, shift characterization, and augmented block factorization.
- `Matrix.outputMatrix_finMul_of_isLowerTriangular`: right-multiplication by a lower-triangular matrix with invertible diagonal entries.
- `Matrix.IsSumProdMinorsLe`, `Matrix.det_submatrix_outputMatrix_isSumProdMinorsLe`, `Matrix.IsTotallyNonnegOfOrder.outputMatrix`, `Matrix.IsTotallyNonneg.outputMatrix`: minors of `outputMatrix P` are sums of products of minors of `P`, preserving total nonnegativity.
- `Matrix.outputMatrix_smul_one_add_smul_shiftUp`, `Matrix.isTotallyNonneg_weightedBinomial_of_nonneg`, `Matrix.isTotallyNonneg_weightedBinomial_mvPolynomial`, `Matrix.isTotallyNonneg_binomial_int`, `Matrix.outputMatrix_smul_one_add_smul`, `Matrix.isTotallyNonnegOfOrder_outputMatrix_smul_one_add_smul_iff`: weighted binomial total nonnegativity and affine shifts `a • 1 + b • P`.
- `Matrix.hankelInf_outputZeroCol`, `Matrix.det_submatrix_hankelInf_outputZeroCol_isSumProdMinorsLe`, `Matrix.IsTotallyNonnegOfOrder.isHankelTotallyNonnegOfOrder_outputZeroCol`, `Matrix.hankelInf_outputZeroCol_smul_one_add_smul`, `Matrix.isHankelTotallyNonnegOfOrder_outputZeroCol_smul_one_add_smul_iff`: Hankel factorization `H(a) = A(P) * A(Pᵀ)ᵀ`, minor positivity, and binomial congruence.
- `Matrix.binomRowGenMatrix_outputMatrix`, `Matrix.IsTotallyNonnegOfOrder.isHankelTotallyNonnegOfOrder_rowFinitePoly`, `Matrix.IsTotallyNonneg.isHankelTotallyNonneg_rowFinitePoly`: binomial row-generating matrix method for coefficientwise Hankel total nonnegativity.

**Literature-linked results**

- *theorem, exact match* — Total nonnegativity transfer from production matrices to output, Hankel, and Toeplitz matrices, weighted binomial transformations, and row-generating criteria. (77 declarations; Deutsch, Ferrari & Rinaldi 2004; Deutsch, Ferrari & Rinaldi 2009; Chen, Liang & Wang 2014; Zhu 2013)

**Sources**: [Pinkus 2009](https://doi.org/10.1017/cbo9780511691713), *Totally Positive Matrices*; [Fallat & Johnson 2011](https://doi.org/10.23943/princeton/9780691121574.001.0001), *Totally Nonnegative Matrices*; [Deutsch, Ferrari & Rinaldi 2004](https://doi.org/10.1016/j.aam.2004.05.002), *Production matrices*; [Deutsch, Ferrari & Rinaldi 2009](https://doi.org/10.1007/s00026-009-0013-1), *Production Matrices and Riordan Arrays*; [Chen, Liang & Wang 2014](https://doi.org/10.1016/j.ejc.2014.11.009), *Total positivity of Riordan arrays*; [Zhu 2013](https://doi.org/10.1016/j.aam.2012.11.003), *Log-convexity and strong q-log-convexity for some triangular arrays*


### Sign Consistency Closure, Karlin's Consecutive-Minor Criteria, and Vandermonde TP

`PaperLib.Analysis.TotalPositivity.SignConsistency` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TotalPositivity/SignConsistency.lean) · 42 public theorems · 1 definitions · 1,340 lines

Multiplicative closure of `Matrix.rectCompoundMatrix`, bridges between total positivity / nonnegativity and (strict) sign consistency, full-rank and column-independence compound-matrix criteria, product closure for sign-consistent matrices, Moore–Penrose pseudoinverse minor and sign-consistency duality, Karlin's consecutive-minor criteria, rectangular Vandermonde total positivity and total nonnegativity, and concrete `Fin 3 × Fin 2` / `Fin 2 × Fin 3` sign-consistency witnesses.

**Main declarations**

- `Matrix.IsTotallyNonnegOfOrder.isSignConsistent`, `Matrix.IsTotallyPositiveOfOrder.isStrictlySignConsistent`, `Matrix.IsTotallyNonnegRect.isSignConsistent`, `Matrix.IsTotallyPositive.isStrictlySignConsistent`, `Matrix.IsTotallyNonnegOfOrder.isSignConsistent_fin`, `Matrix.IsTotallyPositiveOfOrder.isStrictlySignConsistent_fin`, `Matrix.IsTotallyNonnegRect.isSignConsistent_fin`, `Matrix.IsTotallyPositive.isStrictlySignConsistent_fin`: bridges from total nonnegativity / positivity to (strict) sign consistency.
- `Matrix.rectCompoundMatrix_mul`, `Matrix.rank_eq_min_iff_rectCompoundMatrix_ne_zero`, `Matrix.rank_eq_card_right_iff_rectCompoundMatrix_ne_zero`, `Matrix.rank_eq_card_left_iff_rectCompoundMatrix_ne_zero`, `Matrix.linearIndependent_cols_iff_forall_exists_rectCompoundMatrix_ne_zero`, `Matrix.IsSignConsistent.mul`, `Matrix.IsStrictlySignConsistent.mul`, `Matrix.IsTotallyPositive.isStrictlySignConsistent_mul_of_ne_zero`: multiplicative closure of `rectCompoundMatrix`, full-rank and column-independence criteria, and product closure for (strict) sign consistency.
- `Matrix.det_pinv_submatrix_eq`, `Matrix.rectCompoundMatrix_pinv_apply`, `Matrix.isSignConsistent_pinv_iff`, `Matrix.isStrictlySignConsistent_pinv_iff`, `Matrix.forall_nonneg_rectCompoundMatrix_pinv_iff`, `Matrix.forall_nonpos_rectCompoundMatrix_pinv_iff`, `Matrix.forall_pos_rectCompoundMatrix_pinv_iff`, `Matrix.forall_neg_rectCompoundMatrix_pinv_iff`: Moore–Penrose pseudoinverse minor identities and sign-consistency duality.
- `Matrix.isTotallyNonnegOfOrder_iff_contiguous_of_isTotallyPositiveOfOrder_pred`, `Matrix.mul_det_submatrix_pos_of_leading_contiguous`, `Matrix.mul_det_submatrix_nonneg_of_leading_contiguous`, `Matrix.isStrictlySignConsistent_iff_contiguous_of_leading`, `Matrix.isSignConsistent_iff_contiguous_of_leading`: Karlin's consecutive-minor criteria for total nonnegativity at order `k` and for `(S)SC_m`.
- `Matrix.vandermondeRect`, `Matrix.vandermondeRect_def`, `Matrix.vandermondeRect_apply`, `Matrix.isTotallyPositive_vandermondeRect`, `Matrix.isTotallyPositiveOfOrder_vandermondeRect_iff`, `Matrix.isTotallyPositive_vandermondeRect_iff`, `Matrix.isTotallyNonnegRect_vandermondeRect`, `Matrix.isTotallyNonnegOfOrder_two_vandermondeRect_iff`, `Matrix.isTotallyNonnegOfOrder_vandermondeRect_iff`, `Matrix.isTotallyNonnegRect_vandermondeRect_iff`: rectangular Vandermonde matrix and characterizations of its total positivity / nonnegativity.
- `Matrix.isStrictlySignConsistent_witness_finThree_finTwo`, `Matrix.exists_isStrictlySignConsistent_finThree_finTwo`, `Matrix.pos_contiguous_not_isSignConsistent_witness_finTwo_finThree`, `Matrix.exists_pos_contiguous_not_isSignConsistent_finTwo_finThree`: concrete `Fin 3 × Fin 2` and `Fin 2 × Fin 3` sign-consistency and tallness witnesses.

**Literature-linked results**

- *theorem, exact match* — Multiplicative closure of rectangular compound matrices, equivalence bridges between total positivity and sign consistency, Karlin's consecutive-minor criteria, and Vandermonde TP. (42 declarations; Peña 2003; Garloff 1982; Carnicer & Peña 1994)

**Sources**: [Pinkus 2009](https://doi.org/10.1017/cbo9780511691713), *Totally Positive Matrices*; [Gasca & Micchelli 1996](https://doi.org/10.1007/978-94-015-8674-0), *Total Positivity and Its Applications*; [Peña 2003](https://doi.org/10.1016/s0024-3795(02)00437-8), *On nonsingular sign regular matrices*; [Garloff 1982](https://doi.org/10.1016/0024-3795(82)90010-6), *Criteria for sign regularity of sets of matrices*; [Carnicer & Peña 1994](https://doi.org/10.1016/0167-8396(94)90056-6), *Totally positive bases for shape preserving curve design and optimality of B-splines*


### Sign Non-Reversal, Koteljanskii's Inequality, and Karlin's Lemma

`PaperLib.Analysis.TotalPositivity.SignNonReversal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TotalPositivity/SignNonReversal.lean) · 38 public theorems · 5 definitions · 833 lines

Sign non-reversal characterizations of order-bounded total positivity and total nonnegativity, Koteljanskii's determinantal inequality, Schur complement total-positivity closure, Karlin's nonsingular total-nonnegativity lemma, and concrete `Fin 2` / `Fin 3` witnesses.

**Main declarations**

- `Matrix.HasSignNonReversalOn`, `Matrix.HasNonStrictSignNonReversalOn`, `Matrix.altSignOrthant` (`_def`, `_iff`, `.mono`, `.hasNonStrictSignNonReversalOn`), `Matrix.mem_altSignOrthant_ne_zero`, `Matrix.isPMatrix_iff_hasSignNonReversalOn_univ`, `Matrix.IsTotallyPositive.isPMatrix`, `Matrix.adjugate_col_zero_mem_altSignOrthant`, `Matrix.adjugate_col_zero_apply_zero_pos`.
- `Matrix.isTotallyPositiveOfOrder_tfae_signNonReversal`, `Matrix.principalMinor_add_diagonal_pos`, `Matrix.isPMatrix_add_smul_one_of_principalMinor_nonneg`, `Matrix.hasNonStrictSignNonReversalOn_univ_of_principalMinor_nonneg`, `Matrix.isTotallyNonnegOfOrder_tfae_nonStrictSignNonReversal`.
- `Matrix.IsTotallyPositive.det_le_topLeft_mul_det_succ`, `Matrix.schurComplementZero`, `Matrix.det_eq_topLeft_mul_det_schurComplementZero`, `Matrix.IsTotallyPositive.schurComplement_zero_isTotallyPositive`, `Matrix.IsTotallyPositive.det_le_principalMinor_mul_compl`, `Matrix.IsTotallyNonneg.det_le_principalMinor_mul_compl`, `Matrix.IsTotallyNonneg.isPMatrix_of_det_ne_zero`, `Matrix.IsTotallyNonneg.principalMinor_pos_of_det_ne_zero`.
- `Matrix.exists_isTotallyPositive_hasSignNonReversalOn_finTwo`, `Matrix.exists_isTotallyNonneg_not_hasSignNonReversalOn_finTwo`, `Matrix.exists_not_hasNonStrictSignNonReversalOn_finTwo`, `Matrix.exists_isTotallyPositiveOfOrder_two_not_hasSignNonReversalOn_finThree`, `Matrix.exists_isTotallyPositiveOfOrder_two_not_hasNonStrictSignNonReversalOn_finThree`, `Matrix.exists_koteljanskii_strict_finThree`, `Matrix.exists_nonneg_not_koteljanskii_finThree`, `Matrix.exists_isTotallyNonneg_not_isTotallyPositive_isPMatrix_finTwo`, `Matrix.exists_isTotallyNonneg_det_zero_not_isPMatrix_finTwo`, `Matrix.exists_det_ne_zero_not_isTotallyNonneg_not_isPMatrix_finTwo`.

**Literature-linked results**

- *theorem, exact match* — Sign non-reversal characterizations of order-bounded TP/TN, Koteljanskii's determinantal inequality, Schur complement TP closure, and Karlin's nonsingular TN lemma. (38 declarations; Ando 1987; Fan 1967; Gasca & Peña 1994)

**Sources**: [Pinkus 2009](https://doi.org/10.1017/cbo9780511691713), *Totally Positive Matrices*; [Fallat & Johnson 2011](https://doi.org/10.23943/princeton/9780691121574.001.0001), *Totally Nonnegative Matrices*; [Ando 1987](https://doi.org/10.1016/0024-3795(87)90313-2), *Totally positive matrices*; [Fan 1967](https://doi.org/10.1016/0022-247x(67)90056-x), *Subadditive functions on a distributive lattice and an extension of Szász's inequality*; [Gasca & Peña 1994](https://doi.org/10.1016/0024-3795(94)90183-x), *A matricial description of Neville elimination with applications to total positivity*


### Lower-Triangular Toeplitz Matrices and Order-2 Pólya Frequency Sequences

`PaperLib.Analysis.TotalPositivity.Toeplitz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TotalPositivity/Toeplitz.lean) · 28 public theorems · 2 definitions · 480 lines

Infinite lower-triangular and strictly lower-triangular Toeplitz matrices `Matrix.lowerTriangularToeplitz` and `Matrix.strictLowerTriangularToeplitz` indexed by $\mathbb{N} \times \mathbb{N}$, their entrywise and row-shift API, the general order-$r$ row-shift equivalence between strict and weak lower-triangular Toeplitz total nonnegativity, the Schoenberg–Edrei–Karlin order-$2$ Pólya frequency characterization ($\mathrm{PF}_2 \iff \mathrm{TN}_2$) for nonnegative internal-zero-free sequences over linearly strictly ordered commutative rings, and concrete positive (geometric), negative (factorial), and internal-zero sharpness witnesses over $\mathbb{R}$.

**Main declarations**

- Toeplitz matrices & entry API: `Matrix.lowerTriangularToeplitz`, `Matrix.strictLowerTriangularToeplitz`, `Matrix.lowerTriangularToeplitz_def`, `Matrix.strictLowerTriangularToeplitz_def`, `Matrix.lowerTriangularToeplitz_apply`, `Matrix.strictLowerTriangularToeplitz_apply`, `Matrix.lowerTriangularToeplitz_apply_of_le`, `Matrix.lowerTriangularToeplitz_apply_of_gt`, `Matrix.strictLowerTriangularToeplitz_apply_of_lt`, `Matrix.strictLowerTriangularToeplitz_apply_of_ge`, `Matrix.lowerTriangularToeplitz_succ_succ`, `Matrix.strictLowerTriangularToeplitz_succ_succ`, `Matrix.strictLowerTriangularToeplitz_succ_row`, `Matrix.lowerTriangularToeplitz_zero`, `Matrix.strictLowerTriangularToeplitz_zero`.
- Row-shift equivalence & minor monotonicity: `Matrix.isTotallyNonnegOfOrder_strictLowerTriangularToeplitz_iff`, `Matrix.isSignRegularOfOrderWith_strictLowerTriangularToeplitz_iff`, `Matrix.isLogConcaveSeq_mul_add_add_le`, `Matrix.isLogConcaveSeq_of_isTotallyNonnegOfOrder_two_lowerTriangularToeplitz`.
- **Order-2 Pólya frequency characterization ($\mathrm{PF}_2 \iff \mathrm{TN}_2$)**: `Matrix.isTotallyNonnegOfOrder_two_lowerTriangularToeplitz_iff`, `Matrix.isSignRegularOfOrderWith_two_lowerTriangularToeplitz_iff`, `Matrix.isTotallyNonnegOfOrder_two_strictLowerTriangularToeplitz_iff`, `Matrix.isSignRegularOfOrderWith_two_strictLowerTriangularToeplitz_iff`.
- **Concrete witnesses over $\mathbb{R}$**: `Matrix.isTotallyNonnegOfOrder_two_lowerTriangularToeplitz_geom`, `Matrix.isTotallyNonnegOfOrder_two_strictLowerTriangularToeplitz_geom`, `Matrix.isTotallyNonnegOfOrder_two_lowerTriangularToeplitz_geom_half`, `Matrix.isTotallyNonnegOfOrder_two_strictLowerTriangularToeplitz_geom_half`, `Matrix.not_isTotallyNonnegOfOrder_two_lowerTriangularToeplitz_factorial`, `Matrix.not_isTotallyNonnegOfOrder_two_strictLowerTriangularToeplitz_factorial`, `Matrix.exists_isLogConcaveSeq_nonneg_not_isTotallyNonnegOfOrder_two`.

**Literature-linked results**

- *theorem, exact match* — Entrywise row-shift identities, order-r shift equivalence, and log-concavity characterization of order-2 Pólya frequency sequences. (28 declarations; Schoenberg 1951; Schoenberg 1955; Brenti 1989; Brenti 1995)

**Sources**: [Pinkus 2009](https://doi.org/10.1017/cbo9780511691713), *Totally Positive Matrices*; [Fallat & Johnson 2011](https://doi.org/10.23943/princeton/9780691121574.001.0001), *Totally Nonnegative Matrices*; [Schoenberg 1951](https://doi.org/10.1007/bf02790092), *On Polya frequency functions*; [Schoenberg 1955](https://doi.org/10.2307/1970073), *On the Zeros of the Generating Functions of Multiply Positive Sequences and Functions*; [Brenti 1989](https://doi.org/10.1090/memo/0413), *Unimodal, log-concave and Pólya frequency sequences in combinatorics*; [Brenti 1995](https://doi.org/10.1016/0097-3165(95)90000-4), *Combinatorics and total positivity*


### Total Nonnegativity of Tridiagonal Matrices

`PaperLib.Analysis.TotalPositivity.Tridiagonal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TotalPositivity/Tridiagonal.lean) · 53 public theorems · 3 definitions · 888 lines

Reusable total nonnegativity theory for tridiagonal matrices over ordered commutative rings, fields, and `ℝ` (`Fin n × Fin n` and `ℕ × ℕ`), building on the bidiagonal total nonnegativity theorems in `PaperLib.NumericalAnalysis.LinearAlgebra.BidiagonalDecomposition.Basic`:

- Infinite `ℕ × ℕ` tridiagonal bridges: `Matrix.IsTridiagonalSeq`, `Matrix.leadingBlock`, and `Matrix.isTotallyNonneg_nat_iff_forall_leadingBlock`.
- LDU factorization: three-term minor recurrence, explicit `L * diagonal d * U` factorization, and TN sufficiency criteria for finite and infinite nonnegative tridiagonal matrices.
- Principal-minor and contiguous-minor criteria: gap-splitting decomposition into contiguous principal minors and diagonal-perturbation (`A + ε • 1`, `ε → 0⁺`) TN criteria on `Fin n` and `ℕ`.
- Irreducible tridiagonal criterion: reusing canonical `Matrix.IsIrredTridiagonal` (`PaperLib.LinearAlgebra.LeonardPair.Defs`) and introducing `Matrix.IsIrreducibleTridiagonalSeq`, with exact ordered-field TN characterizations via Desnanot–Jacobi condensation.
- Non-vacuity and sharpness witnesses on `Fin 2` and `ℕ × ℕ`.

**Main declarations**

- `Matrix.IsTridiagonalSeq`, `Matrix.leadingBlock`, `Matrix.isTotallyNonneg_nat_iff_forall_leadingBlock`
- `Matrix.IsTridiagonal.leadingPrincipalMinor_add_two`, `Matrix.IsTridiagonal.ldu_factorization`, `Matrix.IsTridiagonal.isTotallyNonneg_of_leadingPrincipalMinor_pos`, `Matrix.IsTridiagonalSeq.isTotallyNonneg_of_leadingBlock_det_pos`
- `Matrix.IsTridiagonal.principalMinor_nonneg_of_contiguous`, `Matrix.IsTridiagonal.isTotallyNonneg_iff_principalMinor_nonneg`, `Matrix.IsTridiagonal.isTotallyNonneg_iff_contiguous_principalMinor_nonneg`, `Matrix.IsTridiagonalSeq.isTotallyNonneg_iff_principalMinor_nonneg`, `Matrix.IsTridiagonalSeq.isTotallyNonneg_iff_contiguous_principalMinor_nonneg`
- `Matrix.IsIrreducibleTridiagonalSeq`, `Matrix.IsIrredTridiagonal.isTotallyNonneg_iff`, `Matrix.IsIrreducibleTridiagonalSeq.isTotallyNonneg_iff`
- `Matrix.exists_isIrredTridiagonal_isTotallyNonneg_det_zero_finTwo`, `Matrix.exists_isIrredTridiagonal_entry_pos_not_isTotallyNonneg_finTwo`, `Matrix.exists_isTridiagonal_isTotallyNonneg_not_isIrredTridiagonal_finTwo`, `Matrix.exists_isIrreducibleTridiagonalSeq_isTotallyNonneg`

**Literature-linked results**

- *theorem, exact match* — Total nonnegativity criteria and leading-block bidiagonal reductions for finite and infinite tridiagonal matrices over ordered rings and ℝ. (53 declarations; Cryer 1976; Gladwell 1998; Fallat 2001)

**Sources**: [Pinkus 2009](https://doi.org/10.1017/cbo9780511691713), *Totally Positive Matrices*; [Fallat & Johnson 2011](https://doi.org/10.23943/princeton/9780691121574.001.0001), *Totally Nonnegative Matrices*; [Cryer 1976](https://doi.org/10.1016/0024-3795(76)90076-8), *Some properties of totally positive matrices*; [Gladwell 1998](https://doi.org/10.1016/s0024-3795(97)00275-9), *Total positivity and the QR algorithm*; [Fallat 2001](https://doi.org/10.1080/00029890.2001.11919801), *Bidiagonal Factorizations of Totally Nonnegative Matrices*


### Vector Sign Variation and Karlin's Variation-Bounding Theorem

`PaperLib.Analysis.TotalPositivity.VariationBounding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TotalPositivity/VariationBounding.lean) · 20 public theorems · 3 definitions · 1,474 lines

Alternating-subsequence characterization of zero-stripped vector sign variation `Matrix.signVariation`, pullback monotonicity, zero-padding invariance, topological lower-semicontinuity over `ℝ`, unimodality characterization via forward differences `Matrix.vecForwardDiff`, Karlin's characterization of `(k - 1)`-variation bounding matrices via `k`-sign consistency (`Matrix.isVariationBounding_pred_iff_isSignConsistent_of_rank_eq`, `Matrix.isVariationBounding_pred_iff_isSignConsistent`), and concrete `Fin 3 × Fin 2` positive and negative witnesses.

**Main declarations**

- Sign variation: `Matrix.neg_one_le_signVariation`, `Matrix.le_signVariation_iff_exists_alternating`, `Matrix.signVariation_comp_orderEmbedding_le`, `Matrix.signVariation_eq_of_support_subset_range`, `Matrix.signVariation_extend_zero`, `Matrix.IsVariationBounding.submatrix_cols`, `Matrix.isOpen_le_signVariation`, `Matrix.isClosed_signVariation_le`, `Matrix.signVariation_le_of_tendsto`.
- Unimodality via forward differences: `Matrix.isUnimodalFin_iff_not_exists_neg_lt_pos_vecForwardDiff`, `Matrix.isUnimodalFin_iff_signVariation_vecForwardDiff`.
- Karlin's variation-bounding characterization: `Matrix.IsStrictlySignConsistent.signVariation_mulVec_le_pred`, `Matrix.IsStrictlySignConsistent.isVariationBounding_pred`, `Matrix.IsSignConsistent.isVariationBounding_pred`, `Matrix.isVariationBounding_pred_iff_isSignConsistent_of_rank_eq`, `Matrix.isVariationBounding_pred_iff_isSignConsistent`.
- Witnesses: `Matrix.isVariationBounding_witness_finThree_finTwo`, `Matrix.exists_isVariationBounding_finThree_finTwo`, `Matrix.not_isVariationBounding_transpose_witness_finThree_finTwo`, `Matrix.exists_not_isVariationBounding_finThree_finTwo`.

**Literature-linked results**

- *theorem, exact match* — Alternating-subsequence characterization of vector sign variation, lower semicontinuity, unimodality characterization, and Karlin's variation-bounding theorem. (20 declarations; Schoenberg 1930; Brown, Johnstone & Macgibbon 1981; Karlin 1964)

**Sources**: [Pinkus 2009](https://doi.org/10.1017/cbo9780511691713), *Totally Positive Matrices*; [Gantmacher & Krein 2002](https://doi.org/10.1090/chel/345), *Oscillation Matrices and Kernels and Small Vibrations of Mechanical Systems*; [Schoenberg 1930](https://doi.org/10.1007/bf01194637), *Über variationsvermindernde lineare Transformationen*; [Brown, Johnstone & Macgibbon 1981](https://doi.org/10.1080/01621459.1981.10477730), *Variation Diminishing Transformations: A Direct Approach to Total Positivity and its Statistical Applications*; [Karlin 1964](https://doi.org/10.1090/s0002-9947-1964-0168010-2), *Total positivity, absorption probabilities and applications*


### Gantmacher–Krein Variation-Diminishing Theorem for Totally Positive Matrices

`PaperLib.Analysis.TotalPositivity.VariationDiminishing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TotalPositivity/VariationDiminishing.lean) · 3 public theorems · 2 definitions · 390 lines

This module proves Gantmacher–Krein's variation-diminishing theorem for strictly totally positive real matrices `K : Matrix (Fin d) (Fin r) ℝ` and nonzero vectors `g : Fin r → ℝ`, established under standard Lean axioms from block sign-partitions (`Matrix.exists_signBlockPartition`), the Cauchy–Binet minor formula (`Matrix.det_submatrix_mul_eq_sum_powersetCard`), and multilinear column expansion of determinants:

- `Matrix.IsTotallyPositive.strictSignChanges_mulVec_le`: if `K *ᵥ g` strictly alternates in sign along `s + 1` strictly increasing row indices `a : Fin (s + 1) → Fin d`, then `s ≤ Matrix.weakSignChanges g`.
- `Matrix.IsTotallyPositive.weakSignChanges_mulVec_le`: `Matrix.weakSignChanges (K *ᵥ g) ≤ Matrix.weakSignChanges g` for every strictly totally positive real matrix `K` and nonzero vector `g`.
- `Matrix.IsTotallyPositive.exists_variationDiminishing_witness`: explicit `2 × 2` exponential-kernel witness realizing the variation-diminishing inequality.

**Main declarations**

- `Matrix.IsTotallyPositive.strictSignChanges_mulVec_le`: lower bound on `Matrix.weakSignChanges g` from a strictly alternating subsequence of `K *ᵥ g`.
- `Matrix.IsTotallyPositive.weakSignChanges_mulVec_le`: Gantmacher–Krein variation-diminishing inequality `Matrix.weakSignChanges (K *ᵥ g) ≤ Matrix.weakSignChanges g`.
- `Matrix.IsTotallyPositive.exists_variationDiminishing_witness`: non-vacuity witness on `Matrix (Fin 2) (Fin 2) ℝ` built from `Matrix.isTotallyPositive_exp_mul`.

**Literature-linked results**

- *theorem, exact match* — Strict and weak Gantmacher-Krein variation-diminishing inequalities and sharpness witnesses for strictly totally positive real matrices. (3 declarations; Schoenberg 1930; Ando 1987; Brown, Johnstone & Macgibbon 1981)

**Sources**: [Gantmacher & Krein 2002](https://doi.org/10.1090/chel/345), *Oscillation Matrices and Kernels and Small Vibrations of Mechanical Systems*; [Pinkus 2009](https://doi.org/10.1017/cbo9780511691713), *Totally Positive Matrices*; [Schoenberg 1930](https://doi.org/10.1007/bf01194637), *Über variationsvermindernde lineare Transformationen*; [Ando 1987](https://doi.org/10.1016/0024-3795(87)90313-2), *Totally positive matrices*; [Brown, Johnstone & Macgibbon 1981](https://doi.org/10.1080/01621459.1981.10477730), *Variation Diminishing Transformations: A Direct Approach to Total Positivity and its Statistical Applications*


### Wronskian Criterion for Collocation Sign Consistency

`PaperLib.Analysis.TotalPositivity.Wronskian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TotalPositivity/Wronskian.lean) · 20 public theorems · 4 definitions · 921 lines

Rectangular collocation matrices `Matrix.collocationMatrix` and rectangular real Wronskian matrices `Matrix.wronskianRect`, Sylvester's Wronskian quotient-derivative reduction, the Bézout–Cauchy column-by-column integral determinant identity, Karlin's Wronskian criterion for strict and non-strict collocation sign consistency, and monomial witnesses with open-interval sharpness.

**Main declarations**

- `Matrix.collocationMatrix`, `Matrix.collocationMatrix_def`, `Matrix.collocationMatrix_apply`, `Matrix.collocationMatrix_submatrix_left`, `Matrix.collocationMatrix_submatrix_right`: rectangular `n × m` collocation matrix `(f j (t i))` and submatrix compatibility.
- `Matrix.wronskianRect`, `Matrix.wronskianRect_def`, `Matrix.wronskianRect_apply`, `Matrix.wronskianRect_submatrix_left`, `Matrix.wronskianRect_submatrix_castLE`, `Matrix.contiguousSubmatrix_wronskianRect_eq`: rectangular `n × s` Wronskian matrix `(iteratedDeriv k.1 (f j) t)` and submatrix compatibility.
- `Matrix.det_wronskianRect_eq_pow_mul_det_deriv_div`: Sylvester's Wronskian quotient identity `det W_{p+1}(g)(t) = g_0(t)^{p+1} det W_p((g/g_0)')(t)`.
- `Matrix.det_collocationMatrix_eq_prod_mul_det_integral_deriv_div`: the Bézout–Cauchy integral determinant factorization of `det M(g, t)` via `1`-dimensional interval integrals of `(g_{i+1} / g_0)'`.
- `Matrix.mul_det_collocationMatrix_pos_of_wronskian`, `Matrix.isStrictlySignConsistent_collocationMatrix_of_wronskian`: strict collocation sign consistency (`SSC_m`) on the open simplex `a < t_0 < ... < t_{m-1} < b`.
- `Matrix.mul_det_collocationMatrix_nonneg_of_wronskian`, `Matrix.isSignConsistent_collocationMatrix_of_wronskian`, `Matrix.mul_det_collocationMatrix_nonneg_of_wronskian_Icc`, `Matrix.isSignConsistent_collocationMatrix_of_wronskian_Icc`: non-strict collocation sign consistency (`SC_m`) on the open simplex and (under `ContinuousOn` on `[a, b]`) on the closed simplex `a ≤ t_0 < ... < t_{m-1} ≤ b`.
- `Matrix.isStrictlySignConsistent_collocationMatrix_monomial_Ioo`, `Matrix.isSignConsistent_collocationMatrix_monomial_Icc`, `Matrix.not_isStrictlySignConsistent_collocationMatrix_monomial_boundary`: monomial `(1, x, x^2)` non-vacuity and open-interval sharpness witnesses on `(0, 1)` / `[0, 1]`.

**Literature-linked results**

- *theorem, exact match* — Sylvester's Wronskian quotient-derivative reduction, Bézout-Cauchy integral determinant identities, and Karlin's Wronskian criterion for sign consistency. (20 declarations; Carnicer & Peña 1994; Karlin 1964)

**Sources**: [Pinkus 2009](https://doi.org/10.1017/cbo9780511691713), *Totally Positive Matrices*; [Gasca & Micchelli 1996](https://doi.org/10.1007/978-94-015-8674-0), *Total Positivity and Its Applications*; [Carnicer & Peña 1994](https://doi.org/10.1016/0167-8396(94)90056-6), *Totally positive bases for shape preserving curve design and optimality of B-splines*; [Karlin 1964](https://doi.org/10.1090/s0002-9947-1964-0168010-2), *Total positivity, absorption probabilities and applications*


