# Positive Operator

Area `PaperLib.Analysis.PositiveOperator` of DeepMind's PaperLib: 10 modules, 241 public theorems, 20 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 9 | Positive-Operator Norm Inequalities and Kittaneh's Block-Sum Bounds |
| `Cordes` | 7 | Spectral Radius Commutativity and Cordes' Inequality |
| `DouglasSqrt` | 65 | Square-Root Douglas Factorization, Support Projections, and Intrinsic Compression |
| `JensenCFC` | 24 | Jensen–CFC Quadratic-Form Inequalities, Refined Young Bounds, and Buzano Quadratic Inequalities |
| `KuboAndo` | 34 | Kubo–Ando Weighted Means and Furuichi Kantorovich-Type Refinements |
| `LogConvexity` | 19 | Bhatia–Davis Log-Convexity and Abu Omar–Kittaneh Spectral Radius Inequality |
| `OperatorConvexity` | 16 | Operator Convexity, Convex-Combination Norm Bounds, and Operator Young Inequalities |
| `Shorted` | 34 | The Anderson–Duffin–Trapp Shorted Operator and Variational Characterization |
| `SqrtLimit` | 10 | Operator Monotonicity, Commutant Preservation, and SOT Continuity of the Positive Square Root |
| `Superquadratic` | 23 | Superquadratic Functions and Operator Jensen Improvements |

### Positive-Operator Norm Inequalities and Kittaneh's Block-Sum Bounds

`PaperLib.Analysis.PositiveOperator.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PositiveOperator/Basic.lean) · 9 public theorems · 2 definitions · 407 lines

This module establishes norm inequalities for positive elements in unital $C^*$-algebras and bounded positive operators on Hilbert spaces:

1. Kittaneh's difference-vs-sum norm inequality `‖S - T‖ ≤ ‖S + T‖` for positive operators (both in an arbitrary unital `CStarAlgebra` and on Hilbert spaces over any `RCLike 𝕜`).
2. Kittaneh's $2 \times 2$ block-sum norm bound `‖A + B‖ ≤ (1 / 2) * (‖A‖ + ‖B‖ + √((‖A‖ - ‖B‖) ^ 2 + 4 * ‖CFC.sqrt A ∘L CFC.sqrt B‖ ^ 2))` for positive bounded operators `A, B : H →L[ℂ] H`, together with its specialization `‖A.modulus ^ 2 + (A†).modulus ^ 2‖ ≤ ‖A ^ 2‖ + ‖A‖ ^ 2`.
3. Normal adjoint-modulus symmetry `(A†).modulus = A.modulus`, the product norm identity `‖A.modulus ∘L (A†).modulus‖ = ‖A ^ 2‖`, and the monotone functional-calculus norm identity `‖cfc f A.modulus‖ = f ‖A‖`.
4. Non-vacuity and sharpness witnesses on `EuclideanSpace ℂ (Fin 2)`.

**Main declarations**

- `CStarAlgebra.norm_sub_le_norm_add_of_nonneg`
- `ContinuousLinearMap.norm_sub_le_norm_add_of_nonneg`
- `ContinuousLinearMap.norm_add_le_half_add_sqrt_of_nonneg`
- `ContinuousLinearMap.norm_modulus_comp_adjoint_modulus`
- `ContinuousLinearMap.norm_modulus_sq_add_adjoint_modulus_sq_le`
- `IsStarNormal.modulus_adjoint_eq`
- `ContinuousLinearMap.norm_cfc_modulus_of_monotoneOn`
- `ContinuousLinearMap.exists_norm_add_lt_add_norm_finTwo`
- `ContinuousLinearMap.exists_norm_sub_eq_norm_add_finTwo`

**Literature-linked results**

- *theorem, close match* — Theorems proved in PositiveOperator.Basic: Positive-operator norm inequalities in unital C*-algebras and Hilbert spaces, including Kittaneh difference-vs-sum and block-sum bounds. (9 declarations; Kittaneh 2004; Kittaneh 2006; Bhatia & Kittaneh 1998)

**Sources**: [Bhatia 1997](https://doi.org/10.1007/978-1-4612-0653-8), *Matrix Analysis*; [Aliprantis & Burkinshaw 2006](https://doi.org/10.1007/978-1-4020-5008-4), *Positive Operators*; [Kittaneh 2004](https://doi.org/10.1016/j.laa.2003.11.023), *Norm inequalities for sums and differences of positive operators*; [Kittaneh 2006](https://doi.org/10.1007/s11117-005-0032-z), *Norm Inequalities for Sums of Positive Operators. II*; [Bhatia & Kittaneh 1998](https://doi.org/10.1023/a:1007432816893), *Norm Inequalities for Positive Operators*


### Spectral Radius Commutativity and Cordes' Inequality

`PaperLib.Analysis.PositiveOperator.Cordes` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PositiveOperator/Cordes.lean) · 7 public theorems · 0 definitions · 390 lines

This module establishes spectral-radius commutativity and Cordes' operator-power norm inequality:

1. `spectralRadius_mul_comm`: `spectralRadius 𝕜 (a * b) = spectralRadius 𝕜 (b * a)` in any unital normed algebra over a normed field `𝕜`.
2. `CStarAlgebra.smul_rpow_of_isStrictlyPositive`: scalar homogeneity `(c • a) ^ y = (c ^ y) • (a ^ y)` for strictly positive elements in a unital `CStarAlgebra` and `0 < c`.
3. `CStarAlgebra.norm_rpow_mul_rpow_le` and `CStarAlgebra.norm_rpow_mul_rpow_le_of_le`: Cordes' inequality `‖a ^ p * b ^ p‖ ≤ ‖a * b‖ ^ p` for `0 ≤ a`, `0 ≤ b`, `p ∈ [0, 1]` (proved via Löwner–Heinz operator monotonicity `CFC.rpow_le_rpow`) and its power-ratio generalization `‖a ^ r * b ^ r‖ ≤ ‖a ^ s * b ^ s‖ ^ (r / s)` for `0 ≤ r ≤ s` (`0 < s`).
4. `ContinuousLinearMap.norm_rpow_comp_rpow_le`: Hilbert-space operator specialization `‖(A ^ p) ∘L (B ^ p)‖ ≤ ‖A ∘L B‖ ^ p`.
5. `ContinuousLinearMap.exists_rpow_two_not_le_finTwo` and `ContinuousLinearMap.exists_norm_rpow_two_comp_gt_finTwo`: `Fin 2` exponent-sharpness witnesses showing that both `CFC.rpow_le_rpow` and Cordes' inequality fail at `p = 2`.

**Main declarations**

- `spectralRadius_mul_comm`
- `CStarAlgebra.smul_rpow_of_isStrictlyPositive`
- `CStarAlgebra.norm_rpow_mul_rpow_le`
- `CStarAlgebra.norm_rpow_mul_rpow_le_of_le`
- `ContinuousLinearMap.norm_rpow_comp_rpow_le`
- `ContinuousLinearMap.exists_rpow_two_not_le_finTwo`
- `ContinuousLinearMap.exists_norm_rpow_two_comp_gt_finTwo`

**Literature-linked results**

- *theorem, close match* — Theorems proved in PositiveOperator.Cordes: Spectral radius commutativity in unital normed algebras and Cordes operator-power norm inequalities for positive operators. (7 declarations; Furuta 1995; Fujii, Furuta & Kamei 1993; Andruchow, Corach & Stojanoff 1999)

**Sources**: [Bhatia 1997](https://doi.org/10.1007/978-1-4612-0653-8), *Matrix Analysis*; [Pedersen 1989](https://doi.org/10.1007/978-1-4612-1007-8), *Analysis Now*; [Furuta 1995](https://doi.org/10.1016/0024-3795(93)00203-c), *Extension of the furuta inequality and Ando-Hiai log-majorization*; [Fujii, Furuta & Kamei 1993](https://doi.org/10.1016/0024-3795(93)90327-k), *Furuta's inequality and its application to Ando's theorem*; [Andruchow, Corach & Stojanoff 1999](https://doi.org/10.1090/s0002-9939-99-05085-6), *Geometrical significance of the Löwner-Heinz inequality*


### Square-Root Douglas Factorization, Support Projections, and Intrinsic Compression

`PaperLib.Analysis.PositiveOperator.DouglasSqrt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PositiveOperator/DouglasSqrt.lean) · 65 public theorems · 7 definitions · 883 lines

Flags: 1 formalization caveat

This module develops square-root operator factorization, support projections, and the intrinsic compression/pullback correspondence for bounded positive operators `0 ≤ R ≤ R₀` on a Hilbert space `H` over an arbitrary `RCLike 𝕜`:

1. **Square-root range closure and support projection**:
- `ContinuousLinearMap.sqrtRangeClosure`: the closed subspace `R₀.posSqrt.range.topologicalClosure`, equipped with `CompleteSpace` (hence `HasOrthogonalProjection`), equal to `R₀.kerᗮ` when `0 ≤ R₀`, and on which `R₀.posSqrt` is injective.
- `ContinuousLinearMap.supportProj`: the orthogonal projection `T.kerᗮ.starProjection`, equal to `T.range.topologicalClosure.starProjection` when `T` is self-adjoint, and monotone under the Loewner order for positive operators (`0 ≤ A → A ≤ B → B.ker ≤ A.ker ∧ A.supportProj ≤ B.supportProj`).
2. **Square-root Douglas factorization**:
- `ContinuousLinearMap.posSqrt_le_norm_of_le`: `‖A.posSqrt x‖ ≤ ‖B.posSqrt x‖` for `0 ≤ A ≤ B`.
- `ContinuousLinearMap.sqrtFactor`: the canonical contraction `B.sqrtRangeClosure →L[𝕜] A.sqrtRangeClosure` constructed via `ContinuousLinearMap.factorThru`, satisfying `‖·‖ ≤ 1`, `A.sqrtRangeClosure.subtypeL ∘L A.sqrtFactor B ∘L B.sqrtRangeClosure.orthogonalProjectionOnto ∘L B.posSqrt = A.posSqrt`, and hence `A.posSqrt.range ≤ B.posSqrt.range` and `A.sqrtRangeClosure ≤ B.sqrtRangeClosure`.
3. **Intrinsic push/pull on `R₀.sqrtRangeClosure`**:
- `ContinuousLinearMap.intrinsicOp`: the symmetric operator pushforward `R₀.posSqrt ∘L (R₀.sqrtRangeClosure.subtypeL ∘L T ∘L R₀.sqrtRangeClosure.orthogonalProjectionOnto) ∘L R₀.posSqrt`, proven linear, $*$-preserving, order-preserving, order-reflecting (`R₀.intrinsicOp T₁ ≤ R₀.intrinsicOp T₂ ↔ T₁ ≤ T₂`), injective, and satisfying `R₀.intrinsicOp 1 = R₀` when `0 ≤ R₀`.
- `ContinuousLinearMap.intrinsicPull`: the explicit pullback `(R.sqrtFactor R₀)† ∘L R.sqrtFactor R₀`, providing the unique operator `0 ≤ T ≤ 1` (`‖T‖ ≤ 1`) with `R₀.intrinsicOp T = R` for `0 ≤ R ≤ R₀` (`ContinuousLinearMap.existsUnique_intrinsicOp_eq`).
4. **Two-dimensional witnesses**: concrete examples on `EuclideanSpace 𝕜 (Fin 2)` for `supportProj` of a rank-one operator, `intrinsicOp`/`intrinsicPull` with `0 < R < R₀`, and a non-example with `¬ A.posSqrt.range ≤ B.posSqrt.range` and `¬ A ≤ B`.

**Main declarations**

- `ContinuousLinearMap.sqrtRangeClosure`
- `ContinuousLinearMap.sqrtRangeClosure_eq_orthogonal_ker`
- `ContinuousLinearMap.injective_posSqrt_restrict_sqrtRangeClosure`
- `ContinuousLinearMap.supportProj`
- `ContinuousLinearMap.supportProj_le_supportProj_iff`
- `ContinuousLinearMap.ker_le_ker_of_nonneg_of_le`
- `ContinuousLinearMap.posSqrt_le_norm_of_le`
- `ContinuousLinearMap.sqrtFactor`
- `ContinuousLinearMap.range_posSqrt_le_of_nonneg_of_le`
- `ContinuousLinearMap.sqrtRangeClosure_le_of_nonneg_of_le`
- `ContinuousLinearMap.intrinsicOp`
- `ContinuousLinearMap.intrinsicOp_le_intrinsicOp_iff`
- `ContinuousLinearMap.intrinsicOp_injective`
- `ContinuousLinearMap.intrinsicPull`
- `ContinuousLinearMap.existsUnique_intrinsicOp_eq`

**Literature-linked results**

- *theorem, close match* — Theorems proved in PositiveOperator.DouglasSqrt: Square-root Douglas factorization, orthogonal support projections, and intrinsic compression/pullback correspondence for bounded positive operators. (65 declarations; Douglas 1966; Fillmore & Williams 1971)

**Sources**: [Conway 1985](https://doi.org/10.1007/978-1-4757-3828-5), *A Course in Functional Analysis*; [Weidmann 1980](https://doi.org/10.1007/978-1-4612-6027-1), *Linear Operators in Hilbert Spaces*; [Douglas 1966](https://doi.org/10.1090/s0002-9939-1966-0203464-1), *On Majorization, Factorization, and Range Inclusion of Operators on Hilbert Space*; [Fillmore & Williams 1971](https://doi.org/10.1016/s0001-8708(71)80006-3), *On operator ranges*


### Jensen–CFC Quadratic-Form Inequalities, Refined Young Bounds, and Buzano Quadratic Inequalities

`PaperLib.Analysis.PositiveOperator.JensenCFC` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PositiveOperator/JensenCFC.lean) · 24 public theorems · 0 definitions · 1,146 lines

This module develops scalar convexity and refined Young inequalities, two-vector Buzano-type quadratic inner-product bounds, and Mond–Pečarić / Jensen quadratic-form inequalities via the real continuous functional calculus on Hilbert spaces, together with negative-exponent Hölder–McCarthy inequalities and a two-dimensional strict-inequality witness:

1. **Scalar convexity, negative-power tangents, and Kittaneh–Manasrah / Manasrah–Kittaneh Young refinements** (`Real.continuousOn_Ici_of_monotoneOn_convexOn`, `Real.rpow_tangent_le_of_neg`, `Real.convexOn_rpow_of_nonpos`, `Real.rpow_mul_rpow_add_min_sq_le`, `Real.rpow_mul_rpow_sq_add_min_sq_le`, `Real.rpow_mul_rpow_pow_add_min_pow_sq_le`, `Real.holderConjugate_rpow_pow_add_min_pow_sq_le`).
2. **Buzano-type quadratic inner-product and operator inequalities** (`InnerProductSpace.norm_inner_sq_add_norm_inner_sq_le`, `InnerProductSpace.norm_inner_sq_add_norm_inner_sq_le_max`, `ContinuousLinearMap.norm_inner_sq_add_norm_inner_sq_le`, `ContinuousLinearMap.norm_inner_sq_le_half_mul_add_inner_sq`, `ContinuousLinearMap.norm_inner_sq_le_quarter_add_half_inner_sq`).
3. **Mond–Pečarić / Jensen–CFC quadratic-form inequalities and negative-exponent Hölder–McCarthy** (`ContinuousLinearMap.re_inner_pos_of_isStrictlyPositive`, `ContinuousLinearMap.map_re_inner_le_re_inner_cfc`, `ContinuousLinearMap.re_inner_cfc_le_map_re_inner`, `ContinuousLinearMap.map_re_inner_le_re_inner_cfc_of_nonneg`, `ContinuousLinearMap.re_inner_cfc_le_map_re_inner_of_nonneg`, `ContinuousLinearMap.map_re_inner_le_re_inner_cfc_of_isStrictlyPositive`, `ContinuousLinearMap.re_inner_cfc_le_map_re_inner_of_isStrictlyPositive`, `ContinuousLinearMap.map_re_inner_weightedAdd_le`, `ContinuousLinearMap.le_map_re_inner_weightedAdd`, `ContinuousLinearMap.re_inner_rpow_le_of_neg`, `ContinuousLinearMap.re_inner_rpow_mul_norm_le_of_neg`, `ContinuousLinearMap.exists_re_inner_rpow_lt_of_neg_finTwo`).

**Main declarations**

- `Real.continuousOn_Ici_of_monotoneOn_convexOn`
- `Real.rpow_tangent_le_of_neg`, `Real.convexOn_rpow_of_nonpos`
- `Real.rpow_mul_rpow_add_min_sq_le`, `Real.rpow_mul_rpow_sq_add_min_sq_le`
- `Real.rpow_mul_rpow_pow_add_min_pow_sq_le`, `Real.holderConjugate_rpow_pow_add_min_pow_sq_le`
- `InnerProductSpace.norm_inner_sq_add_norm_inner_sq_le`, `InnerProductSpace.norm_inner_sq_add_norm_inner_sq_le_max`
- `ContinuousLinearMap.norm_inner_sq_add_norm_inner_sq_le`, `ContinuousLinearMap.norm_inner_sq_le_half_mul_add_inner_sq`, `ContinuousLinearMap.norm_inner_sq_le_quarter_add_half_inner_sq`
- `ContinuousLinearMap.re_inner_pos_of_isStrictlyPositive`
- `ContinuousLinearMap.map_re_inner_le_re_inner_cfc`, `ContinuousLinearMap.re_inner_cfc_le_map_re_inner`, `ContinuousLinearMap.map_re_inner_le_re_inner_cfc_of_nonneg`, `ContinuousLinearMap.re_inner_cfc_le_map_re_inner_of_nonneg`, `ContinuousLinearMap.map_re_inner_le_re_inner_cfc_of_isStrictlyPositive`, `ContinuousLinearMap.re_inner_cfc_le_map_re_inner_of_isStrictlyPositive`
- `ContinuousLinearMap.map_re_inner_weightedAdd_le`, `ContinuousLinearMap.le_map_re_inner_weightedAdd`
- `ContinuousLinearMap.re_inner_rpow_le_of_neg`, `ContinuousLinearMap.re_inner_rpow_mul_norm_le_of_neg`, `ContinuousLinearMap.exists_re_inner_rpow_lt_of_neg_finTwo`

**Literature-linked results**

- *theorem, close match* — Theorems proved in PositiveOperator.JensenCFC: Continuous-functional-calculus Mond-Pecaric quadratic-form bounds, Buzano inner-product inequalities, and refined scalar Young inequalities. (24 declarations; Bhatia & Davis 1995; Fujii & Kubo 1993; Mićić, Pečarić & Seo 2000)

**Sources**: [Bhatia 1997](https://doi.org/10.1007/978-1-4612-0653-8), *Matrix Analysis*; [Horn & Johnson 1985](https://doi.org/10.1017/cbo9780511810817), *Matrix Analysis*; [Bhatia & Davis 1995](https://doi.org/10.1016/0024-3795(94)00344-d), *A Cauchy-Schwarz inequality for operators with applications*; [Fujii & Kubo 1993](https://doi.org/10.1090/s0002-9939-1993-1088441-x), *Buzano's Inequality and Bounds for Roots of Algebraic Equations*; [Mićić, Pečarić & Seo 2000](https://doi.org/10.1016/s0024-3795(00)00160-9), *Complementary inequalities to inequalities of Jensen and Ando based on the Mond–Pečarić method*


### Kubo–Ando Weighted Means and Furuichi Kantorovich-Type Refinements

`PaperLib.Analysis.PositiveOperator.KuboAndo` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PositiveOperator/KuboAndo.lean) · 34 public theorems · 3 definitions · 1,243 lines

Flags: 2 formalization caveats

This module develops Kubo–Ando weighted arithmetic and geometric means in unital $C^*$-algebras, together with Furuichi's Kantorovich-type exponential refinements of the operator and scalar Young inequalities:

1. `CStarAlgebra.weightedArithMean`: `(1 - ν) • a + ν • b` with its algebraic `@[simp]` API.
2. `CStarAlgebra.weightedGeomMean`: the Kubo–Ando weighted geometric mean `CFC.conjSqrt a (CFC.conjSqrt a⁻¹ʳ b ^ ν)`, nonnegativity, endpoint identities, coincidence with `TauCeti.geometricMean` at `ν = 1 / 2`, strict positivity equivalences, and the operator Young inequality `weightedGeomMean ν a b ≤ weightedArithMean ν a b`.
3. `CStarAlgebra.expR`: the $r$-exponential `(1 + r * x) ^ r⁻¹` with basic `@[simp]` rules and Bernoulli bounds `expR r x ≤ (1 - x)⁻¹` (`r ∈ [-1, 0)`) and `1 + x ≤ expR r x` (`r ∈ (0, 1]`).
4. Furuichi Kantorovich-type lower and upper refinements for operators whose spectra lie in disjoint separated intervals (`m ≤ T ≤ m' < M' ≤ S ≤ M` or symmetrically) via conjugation by `CFC.sqrt T`, together with scalar specializations in `Real` including the midpoint `[1 / 2]` constant bound.
5. `ContinuousLinearMap.exists_furuichi_strict_finTwo`: non-vacuity and strict separation witness on `EuclideanSpace ℂ (Fin 2)` using noncommuting strictly positive $2 \times 2$ operators.

**Main declarations**

- `CStarAlgebra.weightedArithMean`
- `CStarAlgebra.weightedArithMean_def`
- `CStarAlgebra.weightedArithMean_zero`
- `CStarAlgebra.weightedArithMean_one`
- `CStarAlgebra.weightedArithMean_self`
- `CStarAlgebra.weightedArithMean_zero_left`
- `CStarAlgebra.weightedArithMean_zero_right`
- `CStarAlgebra.weightedArithMean_one_sub`
- `CStarAlgebra.weightedArithMean_nonneg`
- `CStarAlgebra.weightedGeomMean`
- `CStarAlgebra.weightedGeomMean_def`
- `CStarAlgebra.weightedGeomMean_nonneg`
- `CStarAlgebra.zero_weightedGeomMean`
- `CStarAlgebra.weightedGeomMean_zero`
- `CStarAlgebra.weightedGeomMean_one`
- `CStarAlgebra.weightedGeomMean_self`
- `CStarAlgebra.weightedGeomMean_one_half_eq_geometricMean`
- `CStarAlgebra.isStrictlyPositive_weightedGeomMean`
- `CStarAlgebra.isStrictlyPositive_weightedGeomMean_iff`
- `CStarAlgebra.isStrictlyPositive_weightedGeomMean_iff_of_nonneg`
- `CStarAlgebra.weightedGeomMean_le_weightedArithMean`
- `CStarAlgebra.expR`
- `CStarAlgebra.expR_def`
- `CStarAlgebra.expR_zero_left`
- `CStarAlgebra.expR_zero_right`
- `CStarAlgebra.expR_one`
- `CStarAlgebra.expR_neg_one`
- `CStarAlgebra.expR_nonneg`
- `CStarAlgebra.expR_pos`
- `CStarAlgebra.expR_le_expR_neg_one`
- `CStarAlgebra.one_add_le_expR`
- `Real.weightedGeomMean_le_weightedArithMean_furuichi`
- `Real.weightedArithMean_le_weightedGeomMean_furuichi`
- `Real.sqrt_mul_le_arithMean_furuichi`
- `CStarAlgebra.expR_smul_weightedGeomMean_le_weightedArithMean`
- `CStarAlgebra.weightedArithMean_le_expR_smul_weightedGeomMean`
- `ContinuousLinearMap.exists_furuichi_strict_finTwo`

**Literature-linked results**

- *theorem, close match* — Theorems proved in PositiveOperator.KuboAndo: Kubo-Ando weighted arithmetic and geometric operator means, operator Young inequality, and Kantorovich-type exponential refinements. (34 declarations; Kubo & Ando 1980; Zuo, Shi & Fujii 2011; Furuichi 2011)

**Sources**: [Bhatia 1997](https://doi.org/10.1007/978-1-4612-0653-8), *Matrix Analysis*; [Pedersen 1989](https://doi.org/10.1007/978-1-4612-1007-8), *Analysis Now*; [Kubo & Ando 1980](https://doi.org/10.1007/bf01371042), *Means of positive linear operators*; [Zuo, Shi & Fujii 2011](https://doi.org/10.7153/jmi-05-47), *Refined Young inequality with Kantorovich constant*; [Furuichi 2011](https://doi.org/10.7153/jmi-05-03), *On refined Young inequalities and reverse inequalities*


### Bhatia–Davis Log-Convexity and Abu Omar–Kittaneh Spectral Radius Inequality

`PaperLib.Analysis.PositiveOperator.LogConvexity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PositiveOperator/LogConvexity.lean) · 19 public theorems · 0 definitions · 952 lines

This module establishes logarithmic convexity for operator power products in unital $C^*$-algebras and the Abu Omar–Kittaneh block-operator spectral radius inequality on complex Hilbert spaces:

1. `CStarAlgebra.rpow_add_of_nonneg` and `CStarAlgebra.norm_rpow_mul_rpow_midpoint_le`: exponent additivity on the positive cone and the algebraic midpoint log-convexity inequality `‖a ^ ((s + t) / 2) * b ^ ((s + t) / 2)‖ ≤ √(‖a ^ s * b ^ s‖ * ‖a ^ t * b ^ t‖)` for `0 ≤ a, b` and `0 ≤ s, t`.
2. `CStarAlgebra.norm_rpow_mul_rpow_interp_le`, `CStarAlgebra.convexOn_norm_rpow_mul_rpow`, and `CStarAlgebra.convexOn_log_norm_rpow_mul_rpow`: Bhatia–Davis log-convexity of `t ↦ ‖a ^ t * b ^ t‖` on `[0, ∞)` and `[0, 1]`, together with the midpoint-vs-product bound `‖a ^ (1 / 2) * b ^ (1 / 2)‖ ≤ √(‖a ^ t * b ^ t‖ * ‖a ^ (1 - t) * b ^ (1 - t)‖) ≤ √‖a * b‖`.
3. `ContinuousLinearMap.norm_rpow_comp_rpow_interp_le`, `ContinuousLinearMap.convexOn_norm_rpow_comp_rpow`, `ContinuousLinearMap.convexOn_log_norm_rpow_comp_rpow`, and `ContinuousLinearMap.norm_rpow_one_half_comp_le_sqrt_mul`: Hilbert-space specializations.
4. `ContinuousLinearMap.toReal_spectralRadius_comp_add_comp_le`: Abu Omar–Kittaneh's spectral radius bound for `A ∘L B + C ∘L D` via $2 \times 2$ block diagonal similarity and the numerical radius.
5. `ContinuousLinearMap.exists_toReal_spectralRadius_comp_add_comp_lt_norm_finTwo` and `ContinuousLinearMap.exists_norm_rpow_one_half_comp_lt_sqrt_norm_finTwo`: `Fin 2` witnesses.

**Main declarations**

- `CStarAlgebra.rpow_add_of_nonneg`
- `CStarAlgebra.norm_rpow_mul_rpow_midpoint_le`
- `CStarAlgebra.norm_rpow_mul_rpow_interp_le`
- `CStarAlgebra.convexOn_norm_rpow_mul_rpow`
- `CStarAlgebra.convexOn_norm_rpow_mul_rpow_Icc`
- `CStarAlgebra.convexOn_log_norm_rpow_mul_rpow`
- `CStarAlgebra.convexOn_log_norm_rpow_mul_rpow_Icc`
- `CStarAlgebra.norm_rpow_one_half_mul_le_sqrt_mul`
- `CStarAlgebra.sqrt_norm_rpow_mul_le_sqrt_norm`
- `ContinuousLinearMap.norm_rpow_comp_rpow_interp_le`
- `ContinuousLinearMap.convexOn_norm_rpow_comp_rpow`
- `ContinuousLinearMap.convexOn_norm_rpow_comp_rpow_Icc`
- `ContinuousLinearMap.convexOn_log_norm_rpow_comp_rpow`
- `ContinuousLinearMap.convexOn_log_norm_rpow_comp_rpow_Icc`
- `ContinuousLinearMap.norm_rpow_one_half_comp_le_sqrt_mul`
- `ContinuousLinearMap.sqrt_norm_rpow_comp_mul_le_sqrt_norm`
- `ContinuousLinearMap.toReal_spectralRadius_comp_add_comp_le`
- `ContinuousLinearMap.exists_toReal_spectralRadius_comp_add_comp_lt_norm_finTwo`
- `ContinuousLinearMap.exists_norm_rpow_one_half_comp_lt_sqrt_norm_finTwo`

**Literature-linked results**

- *theorem, close match* — Theorems proved in PositiveOperator.LogConvexity: Bhatia-Davis logarithmic convexity for operator power products in unital C*-algebras and Abu Omar-Kittaneh block spectral radius bounds. (19 declarations; Abu-Omar & Kittaneh 2015; Kittaneh 2005; Bhatia & Davis 1995)

**Sources**: [Bhatia 1997](https://doi.org/10.1007/978-1-4612-0653-8), *Matrix Analysis*; [Horn & Johnson 1991](https://doi.org/10.1017/cbo9780511840371), *Topics in Matrix Analysis*; [Abu-Omar & Kittaneh 2015](https://doi.org/10.4064/sm227-2-1), *Notes on some spectral radius and numerical radius inequalities*; [Kittaneh 2005](https://doi.org/10.1090/s0002-9939-05-07796-8), *Spectral radius inequalities for Hilbert space operators*; [Bhatia & Davis 1995](https://doi.org/10.1016/0024-3795(94)00344-d), *A Cauchy-Schwarz inequality for operators with applications*


### Operator Convexity, Convex-Combination Norm Bounds, and Operator Young Inequalities

`PaperLib.Analysis.PositiveOperator.OperatorConvexity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PositiveOperator/OperatorConvexity.lean) · 16 public theorems · 3 definitions · 878 lines

This module develops operator convexity and antitonicity of real powers in $C^*$-algebras, Aujla–Silva convex-combination norm inequalities for monotone convex functions in the continuous functional calculus, and Hirzallah–Kittaneh operator Young norm inequalities:

1. **Operator convexity and antitonicity of fractional powers (`namespace CFC`)**:
- `CFC.convexOn_nnrpow_of_mem_Icc_one_two` and `CFC.convexOn_rpow_of_mem_Icc_one_two`: $a \mapsto a^p$ is operator convex on $\{a \in A \mid 0 \le a\}$ for $p \in [1, 2]$, proved via the Löwner integral representation over resolvent kernels $(t + a)^{-1}$.
- `CFC.antitoneOn_rpow_of_mem_Icc_neg_one_zero`: $a \mapsto a^p$ is operator antitone on $\{a \in A \mid \mathrm{IsStrictlyPositive}\,a\}$ for $p \in [-1, 0]$.
2. **Aujla–Silva convex-combination norm bounds (`CStarAlgebra`, `ContinuousLinearMap`)**:
- `CStarAlgebra.norm_cfc_of_monotoneOn` and `ContinuousLinearMap.norm_cfc_of_monotoneOn`: $\|\mathrm{cfc}\,f\,a\| = f(\|a\|)$ for continuous nonnegative nondecreasing $f$ on $[0, \infty)$ and $0 \le a$ in a nontrivial unital $C^*$-algebra (or complex Hilbert space).
- `CStarAlgebra.norm_cfc_weightedAdd_le` and `ContinuousLinearMap.norm_cfc_weightedAdd_le`: $\|\mathrm{cfc}\,f\,((1 - t) a + t b)\| \le \|(1 - t)\,\mathrm{cfc}\,f\,a + t\,\mathrm{cfc}\,f\,b\|$ for $0 \le a, b$, $t \in [0, 1]$, and nonnegative nondecreasing convex $f$ on $[0, \infty)$, together with `CStarAlgebra.norm_cfc_sub_le_norm_cfc_add`.
3. **Hirzallah–Kittaneh operator Young and Bhatia–Kittaneh norm inequalities**:
- `CStarAlgebra.norm_rpow_mul_rpow_le_young` and `CStarAlgebra.norm_rpow_mul_rpow_le_young_rpow`: $\|X^{1/p} Y^{1/q}\| \le \|\frac{1}{p} X + \frac{1}{q} Y\|$ for $0 \le X, Y$ and conjugate exponents $(p, q)$, plus its Cordes power-interpolated extension $\|X^{s/p} Y^{s/q}\| \le \|\frac{1}{p} X + \frac{1}{q} Y\|^s$ for $s \in [0, 1]$.
- `CStarAlgebra.norm_mul_le_norm_rpow_half_add`, `CStarAlgebra.norm_mul_le_half_norm_sq_add_sq`, `CStarAlgebra.two_mul_norm_mul_le_norm_sq_add_sq`, and complex Hilbert-space specializations `ContinuousLinearMap.norm_comp_le_half_norm_sq_add_sq`, `ContinuousLinearMap.norm_comp_le_norm_rpow_half_add`, and `ContinuousLinearMap.norm_comp_le_norm_rpow_modulus_add`.
4. **Two-dimensional sharpness and strictness witnesses on `EuclideanSpace ℂ (Fin 2)`**:
- `ContinuousLinearMap.exists_rpow_three_not_convexOn_finTwo`: $a \mapsto a^3$ fails operator convexity on strictly positive $2 \times 2$ operators.
- `ContinuousLinearMap.exists_norm_comp_lt_half_norm_sq_add_sq_finTwo`: strict inequality in the Bhatia–Kittaneh operator arithmetic-geometric norm bound for noncommuting projections.

**Main declarations**

- `CFC.convexOn_nnrpow_of_mem_Icc_one_two`
- `CFC.convexOn_rpow_of_mem_Icc_one_two`
- `CFC.antitoneOn_rpow_of_mem_Icc_neg_one_zero`
- `CStarAlgebra.norm_cfc_of_monotoneOn`
- `CStarAlgebra.norm_cfc_weightedAdd_le`
- `CStarAlgebra.norm_cfc_sub_le_norm_cfc_add`
- `ContinuousLinearMap.norm_cfc_of_monotoneOn`
- `ContinuousLinearMap.norm_cfc_weightedAdd_le`
- `CStarAlgebra.norm_rpow_mul_rpow_le_young`
- `CStarAlgebra.norm_rpow_mul_rpow_le_young_rpow`
- `CStarAlgebra.norm_mul_le_norm_rpow_half_add`
- `CStarAlgebra.norm_mul_le_half_norm_sq_add_sq`
- `CStarAlgebra.two_mul_norm_mul_le_norm_sq_add_sq`
- `ContinuousLinearMap.norm_comp_le_half_norm_sq_add_sq`
- `ContinuousLinearMap.norm_comp_le_norm_rpow_half_add`
- `ContinuousLinearMap.norm_comp_le_norm_rpow_modulus_add`
- `ContinuousLinearMap.exists_rpow_three_not_convexOn_finTwo`
- `ContinuousLinearMap.exists_norm_comp_lt_half_norm_sq_add_sq_finTwo`

**Literature-linked results**

- *theorem, close match* — Theorems proved in PositiveOperator.OperatorConvexity: Operator convexity and antitonicity of real powers in C*-algebras, convex-combination norm inequalities, and operator Young bounds. (17 declarations; Pedersen 1972; Zhao & Wu 2015; Bhatia & Kittaneh 1998; Drury 2012)

**Sources**: [Bhatia 1997](https://doi.org/10.1007/978-1-4612-0653-8), *Matrix Analysis*; [Schaefer 1974](https://doi.org/10.1007/978-3-642-65970-6), *Banach Lattices and Positive Operators*; [Pedersen 1972](https://doi.org/10.1090/s0002-9939-1972-0306957-4), *Some operator monotone functions*; [Zhao & Wu 2015](https://doi.org/10.1016/j.jmaa.2014.08.032), *Operator inequalities involving improved Young and its reverse inequalities*; [Bhatia & Kittaneh 1998](https://doi.org/10.1023/a:1007432816893), *Norm Inequalities for Positive Operators*; [Drury 2012](https://doi.org/10.1016/j.laa.2012.04.040), *On a question of Bhatia and Kittaneh*


### The Anderson–Duffin–Trapp Shorted Operator and Variational Characterization

`PaperLib.Analysis.PositiveOperator.Shorted` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PositiveOperator/Shorted.lean) · 34 public theorems · 3 definitions · 989 lines

This module develops the shorted operator `ContinuousLinearMap.shorted R₀ K` (also known as the operator-theoretic Schur complement) of a bounded positive operator `0 ≤ R₀` to a closed subspace `K : Submodule 𝕜 H` on a Hilbert space `H` over an arbitrary `RCLike 𝕜`:

1. **Shorted subspace inside `R₀.sqrtRangeClosure`**:
- `ContinuousLinearMap.shortedSubspace`: the closed subspace `(K.comap ((R₀.posSqrt ∘L R₀.sqrtRangeClosure.subtypeL) : R₀.sqrtRangeClosure →ₗ[𝕜] H))` `.topologicalClosure` inside `R₀.sqrtRangeClosure`, which equals the preimage subspace when `K` is closed (`ContinuousLinearMap.shortedSubspace_eq_comap_of_isClosed`, `ContinuousLinearMap.mem_shortedSubspace_iff`), satisfies `R₀.shortedSubspace ⊥ = ⊥` and `R₀.shortedSubspace ⊤ = ⊤`, and is monotone in `K`.
2. **The shorted operator and extremal characterization**:
- `ContinuousLinearMap.shorted`: `R₀.intrinsicOp (R₀.shortedSubspace K).starProjection`.
- `ContinuousLinearMap.isGreatest_shorted`: for `0 ≤ R₀` and closed `K`, `R₀.shorted K` is the maximum in the Loewner order of `{R : H →L[𝕜] H | 0 ≤ R ∧ R ≤ R₀ ∧ R.range ≤ K}`.
- Order monotonicity (`ContinuousLinearMap.shorted_mono_left`, `ContinuousLinearMap.shorted_mono_right`), boundary values (`shorted_zero`, `shorted_bot`, `shorted_top`), range stabilization (`shorted_eq_self_of_range_le`, `shorted_shorted`), and the zero-shorted equivalence (`ContinuousLinearMap.shorted_eq_zero_tfae`).
3. **Variational infimum and commuting reduction**:
- `ContinuousLinearMap.re_inner_shorted_eq_sInf`: the Anderson–Trapp quadratic-form infimum `RCLike.re ⟪R₀.shorted K x, x⟫_𝕜 =` `sInf ((fun y : Kᗮ ↦ RCLike.re ⟪R₀ (x + y), x + y⟫_𝕜) '' Set.univ)`, with `ContinuousLinearMap.bddBelow_re_inner_add_orthogonal`.
- `ContinuousLinearMap.shorted_le_starProjection_comp_starProjection` and `ContinuousLinearMap.shorted_eq_comp_starProjection_of_commute` (and `shorted_eq_starProjection_comp_of_commute`): when `R₀` commutes with `K.starProjection`, `R₀.shorted K = R₀ ∘L K.starProjection = K.starProjection ∘L R₀`.
4. **Two-dimensional witnesses**: concrete examples on `EuclideanSpace 𝕜 (Fin 2)` exhibiting a non-commuting Schur complement with `0 < R₀.shorted K < R₀` and `R₀.shorted K ≠ R₀ ∘L K.starProjection`, a commuting witness with `R₀.shorted K = R₀ ∘L K.starProjection`, and a nonzero operator whose shorted operator to a nontrivial proper subspace vanishes.

**Main declarations**

- `ContinuousLinearMap.shortedSubspace`
- `ContinuousLinearMap.mem_shortedSubspace_iff`
- `ContinuousLinearMap.shorted`
- `ContinuousLinearMap.isGreatest_shorted`
- `ContinuousLinearMap.shorted_mono_left`
- `ContinuousLinearMap.shorted_mono_right`
- `ContinuousLinearMap.shorted_eq_zero_tfae`
- `ContinuousLinearMap.re_inner_shorted_eq_sInf`
- `ContinuousLinearMap.shorted_eq_comp_starProjection_of_commute`

**Literature-linked results**

- *theorem, close match* — Theorems proved in PositiveOperator.Shorted: Anderson-Duffin-Trapp shorted operator (operator Schur complement), greatest dominated operator property, and variational characterization. (34 declarations; Anderson, Jr. 1971; Anderson, Jr. & Trapp 1975; Douglas 1966)

**Sources**: [Horn & Johnson 1991](https://doi.org/10.1017/cbo9780511840371), *Topics in Matrix Analysis*; [Aliprantis & Burkinshaw 2006](https://doi.org/10.1007/978-1-4020-5008-4), *Positive Operators*; [Anderson, Jr. 1971](https://doi.org/10.1137/0120053), *Shorted Operators*; [Anderson, Jr. & Trapp 1975](https://doi.org/10.1137/0128007), *Shorted Operators. II*; [Douglas 1966](https://doi.org/10.1090/s0002-9939-1966-0203464-1), *On Majorization, Factorization, and Range Inclusion of Operators on Hilbert Space*


### Operator Monotonicity, Commutant Preservation, and SOT Continuity of the Positive Square Root

`PaperLib.Analysis.PositiveOperator.SqrtLimit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PositiveOperator/SqrtLimit.lean) · 10 public theorems · 0 definitions · 385 lines

This module establishes order, commutant, and strong-operator-topology (SOT) limit properties for the positive square root `ContinuousLinearMap.posSqrt` of bounded operators on a Hilbert space `H` over an arbitrary `RCLike 𝕜`:

1. **Norm-to-Loewner contraction equivalence**: for `0 ≤ T`, `‖T‖ ≤ 1 ↔ T ≤ 1` (`ContinuousLinearMap.norm_le_one_iff_le_one_of_nonneg`).
2. **Löwner–Heinz operator monotonicity at exponent `1/2` over `RCLike 𝕜`**: if `A ≤ B` in `H →L[𝕜] H`, then `A.posSqrt ≤ B.posSqrt` (`ContinuousLinearMap.posSqrt_mono`, `ContinuousLinearMap.monotone_posSqrt`), proved by descending along realification `restrictScalars ℝ` and ascending along the Hilbert-space complexification `complexifyL2` to the complex $C^*$-algebra continuous functional calculus.
3. **Commutant preservation**: any bounded operator commuting with `T` commutes with `T.posSqrt` (`Commute.posSqrt_right`, `Commute.posSqrt_left`).
4. **SOT continuity of `posSqrt` along monotone and antitone nets**: if an antitone net `S` bounded below by `0 ≤ L` (or a monotone net `0 ≤ S i ≤ L`) converges in the strong operator topology to `L`, then `(S i).posSqrt` converges in the strong operator topology to `L.posSqrt`, combining operator monotonicity, Vigier's theorem, uniform norm bounds on order intervals, and SOT continuity of bounded multiplication.
5. **Non-scalar two-dimensional witness**: a non-constant antitone sequence on `EuclideanSpace 𝕜 (Fin 2)` converging strongly to a nonzero, non-invertible rank-one orthogonal projection together with strong convergence of its positive square roots.

**Main declarations**

- `ContinuousLinearMap.norm_le_one_iff_le_one_of_nonneg`
- `ContinuousLinearMap.posSqrt_mono`
- `ContinuousLinearMap.monotone_posSqrt`
- `Commute.posSqrt_right`
- `Commute.posSqrt_left`
- `ContinuousLinearMap.tendsto_posSqrt_of_antitone`
- `ContinuousLinearMap.tendsto_pointwiseConvergence_posSqrt_of_antitone`
- `ContinuousLinearMap.tendsto_posSqrt_of_monotone`
- `ContinuousLinearMap.tendsto_pointwiseConvergence_posSqrt_of_monotone`
- `ContinuousLinearMap.exists_antitone_posSqrt_sotLimit_finTwo`

**Literature-linked results**

- *theorem, close match* — Theorems proved in PositiveOperator.SqrtLimit: Loewner monotonicity, commutant preservation, and strong-operator-topology convergence of the positive square root. (10 declarations; Pedersen 1972; Khosravi, Drnovsek & Moslehian 2012)

**Sources**: [Pedersen 1989](https://doi.org/10.1007/978-1-4612-1007-8), *Analysis Now*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Pedersen 1972](https://doi.org/10.1090/s0002-9939-1972-0306957-4), *Some operator monotone functions*; [Khosravi, Drnovsek & Moslehian 2012](https://doi.org/10.2298/fil1204827k), *A commutator approach to Buzano's inequality*


### Superquadratic Functions and Operator Jensen Improvements

`PaperLib.Analysis.PositiveOperator.Superquadratic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PositiveOperator/Superquadratic.lean) · 23 public theorems · 2 definitions · 712 lines

This module develops the theory of superquadratic and subquadratic functions on `[0, ∞)` in the sense of Abramovich–Jameson–Sinnamon, establishes their structural regularity properties, proves improved positive-operator and numerical-radius Jensen inequalities via the continuous functional calculus, and exhibits two-dimensional strict-improvement and non-superquadratic witnesses.

**Main declarations**

- `Real.IsSuperquadratic`, `Real.IsSubquadratic`, `Real.isSuperquadratic_def`, `Real.isSubquadratic_def`, `Real.isSubquadratic_iff`: predicates for superquadratic and subquadratic functions on `[0, ∞)`.
- `Real.IsSuperquadratic.smul`, `Real.IsSuperquadratic.add`, `Real.isSuperquadratic_rpow`, `Real.isSuperquadratic_sq`: cone closure under nonnegative scaling and addition, and power examples for `2 ≤ r`.
- `Real.IsSuperquadratic.map_zero_eq_zero`, `Real.IsSuperquadratic.two_mul_div_le_const_of_pos`, `Real.IsSuperquadratic.const_nonneg_of_pos`, `Real.IsSuperquadratic.monotoneOn`, `Real.IsSuperquadratic.convexOn`, `Real.IsSuperquadratic.continuousOn`: structural properties of nonnegative superquadratic functions on `[0, ∞)`.
- `ContinuousLinearMap.re_inner_cfc_abs_sub_eq_norm_cfc_sqrt_sq`: quadratic-form dispersion identity `re ⟪x, cfc (fun t ↦ ψ |t - c|) P x⟫ = ‖cfc (√ψ) (CFC.abs (P - c • 1)) x‖ ^ 2`.
- `ContinuousLinearMap.map_re_inner_add_cfc_le_re_inner_cfc_of_isSuperquadratic`, `ContinuousLinearMap.map_re_inner_add_norm_cfc_sqrt_le_re_inner_cfc`: positive-operator Jensen improvement for nonnegative superquadratic functions.
- `ContinuousLinearMap.map_opNorm_add_le_re_inner_cfc_modulus_of_isSuperquadratic`: modulus supporting-slope inequality at `‖A‖`.
- `ContinuousLinearMap.map_numericalRadius_add_iInf_le_norm_cfc_modulus`, `ContinuousLinearMap.numericalRadius_rpow_add_iInf_le_opNorm_rpow`: numerical-radius upper bounds.
- `ContinuousLinearMap.exists_re_inner_cfc_superquadratic_witness_finTwo`, `Real.not_isSuperquadratic_sqrt`: `Fin 2` strict-improvement witness over Hölder–McCarthy and non-superquadratic counterexample `Real.sqrt`.

**Literature-linked results**

- *theorem, close match* — Theorems proved in PositiveOperator.Superquadratic: Superquadratic and subquadratic functions on nonnegative reals, structural convexity, and refined operator and numerical-radius Jensen inequalities. (23 declarations; Kian 2014; Kian & Dragomir 2013)

**Sources**: [Bhatia 1997](https://doi.org/10.1007/978-1-4612-0653-8), *Matrix Analysis*; [Aliprantis & Burkinshaw 2006](https://doi.org/10.1007/978-1-4020-5008-4), *Positive Operators*; [Kian 2014](https://doi.org/10.1016/j.laa.2012.12.011), *Operator Jensen inequality for superquadratic functions*; [Kian & Dragomir 2013](https://doi.org/10.1007/s00009-013-0357-y), *Inequalities Involving Superquadratic Functions and Operators*


