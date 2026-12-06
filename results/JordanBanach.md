# Jordan Banach

Area `PaperLib.Analysis.JordanBanach` of DeepMind's PaperLib: 8 modules, 396 public theorems, 67 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Exponential` | 57 | The Jordan Exponential, Scalar Suzuki Remainders, and Jordan Invertibility |
| `ExponentialCalculus` | 38 | Graded Jordan Cauchy Products, Differentiation, and Second-Order Expansions |
| `JBStar` | 42 | Complex JB*-Algebras, Jordan Unitaries, and Symmetrized $C^*$-Models |
| `LieTrotter` | 65 | Generalized Lie–Trotter Formulas in Jordan–Banach Algebras |
| `OrderStateCone` | 70 | Order-Unit Norm, Homomorphism Contractivity, and Pure States on JB-Algebras |
| `ShirshovCohn` | 24 | The Shirshov–Cohn Theorem for JB-Algebras, Base Cases, and Quadratic Estimates |
| `SpinCliffordEmbed` | 36 | Hilbert Spin Factors, Clifford $C^*$-Embeddings, and the Separating JC-Speciality Envelope |
| `Subalgebras` | 64 | Jordan Algebra Homomorphisms, Singly Generated Subalgebras, and $C^*$-Self-Adjoint JB-Algebras |

### The Jordan Exponential, Scalar Suzuki Remainders, and Jordan Invertibility

`PaperLib.Analysis.JordanBanach.Exponential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/JordanBanach/Exponential.lean) · 57 public theorems · 4 definitions · 759 lines

This module develops the exponential series in unital Jordan–Banach algebras over `𝕜 ∈ {ℝ, ℂ}`, scalar Suzuki exponential remainder bounds, the singly generated Banach embedding, Jordan invertibility of `exp 𝕜 a`, and basic norm, telescoping, continuity, and homomorphism laws:

1. **Jordan exponential series**: `JordanBanach.expTerm`, `JordanBanach.expPartialSum`, `JordanBanach.exp`, and `JordanBanach.expTail`, absolute summability without assuming `‖(1 : A)‖ ≤ 1`, `JordanBanach.exp_zero`, `JordanBanach.exp_smul_one`, and scalar coincidences `Real.jordanBanach_exp_eq_exp` and `Complex.jordanBanach_exp_eq_exp`.
2. **Scalar Suzuki remainder estimates**: Taylor tail formulas and bounds (`Real.exp_sub_sum_range_eq_tsum`, `Real.exp_sub_sum_range_nonneg`, `Real.exp_sub_sum_range_le`, `Real.exp_sub_one_sub_le`, `Real.exp_sub_quadratic_le`), binomial-to-exponential bounds (`Real.inv_factorial_sub_choose_div_pow_nonneg`, `Real.one_add_div_pow_le_exp_exponential`, `Real.exp_sub_one_add_div_pow_nonneg`, `Real.exp_sub_one_add_div_pow_le`, `Real.one_add_div_pow_eq_sum`), and general normed tail comparison (`JordanBanach.norm_tsum_sub_sum_range_le_of_ge`, `JordanBanach.norm_tsum_sub_sum_range_le`).
3. **Singly generated embedding and Jordan invertibility**: `CommJordan.SingleGenSubalgebra.val_exp`, `JordanBanach.exp_mem_singleGen`, `JordanBanach.exp_smul_add`, `JordanBanach.exp_mul_exp_neg`, `JordanBanach.exp_neg_mul_exp`, `JordanBanach.unitalMulPow_exp`, and `JordanBanach.isJordanInverse_exp_neg` with `CommJordan.quadOp` identities.
4. **Norm bounds, telescoping, continuity, and homomorphisms**: `JordanBanach.norm_expTail_le`, `JordanBanach.norm_exp_sub_one_le`, `JordanBanach.norm_exp_sub_one_sub_le`, `JordanBanach.norm_exp_le_of_norm_one_le`, `JordanBanach.norm_exp_le`, `JBAlgebra.norm_exp_le`, unconditional power-difference telescoping (`JordanBanach.norm_unitalMulPow_sub_unitalMulPow_le`, `JordanBanach.norm_unitalMulPow_sub_unitalMulPow_le_max`), `JordanBanach.norm_exp_sub_exp_le`, `JordanBanach.continuous_exp`, `JordanBanach.map_exp_of_continuous`, and `JordanBanach.map_exp_of_isometry`.

**Main declarations**

- `JordanBanach.expTerm`, `JordanBanach.expPartialSum`, `JordanBanach.exp`, `JordanBanach.expTail`, `JordanBanach.summable_norm_expTerm`, `JordanBanach.summable_expTerm`, `JordanBanach.hasSum_exp`, `JordanBanach.expTail_eq_tsum`, `JordanBanach.hasSum_expTail`, `JordanBanach.exp_zero`, `JordanBanach.exp_smul_one`, `Real.jordanBanach_exp_eq_exp`, `Complex.jordanBanach_exp_eq_exp`
- `Real.exp_sub_sum_range_eq_tsum`, `Real.exp_sub_sum_range_nonneg`, `Real.exp_sub_sum_range_le`, `Real.exp_sub_one_sub_le`, `Real.exp_sub_quadratic_le`, `Real.inv_factorial_sub_choose_div_pow_nonneg`, `Real.one_add_div_pow_le_exp_exponential`, `Real.exp_sub_one_add_div_pow_nonneg`, `Real.exp_sub_one_add_div_pow_le`, `Real.one_add_div_pow_eq_sum`, `JordanBanach.norm_tsum_sub_sum_range_le_of_ge`, `JordanBanach.norm_tsum_sub_sum_range_le`
- `CommJordan.SingleGenSubalgebra.val_exp`, `JordanBanach.exp_mem_singleGen`, `JordanBanach.exp_smul_add`, `JordanBanach.exp_mul_exp_neg`, `JordanBanach.exp_neg_mul_exp`, `JordanBanach.unitalMulPow_exp`, `JordanBanach.isJordanInverse_exp_neg`, `JordanBanach.quadOp_exp_exp_neg`, `JordanBanach.quadOp_exp_mul_self_exp_neg`, `JordanBanach.quadOp_exp_comp_quadOp_exp_neg`, `JordanBanach.quadOp_exp_neg_comp_quadOp_exp`, `JordanBanach.quadOp_exp_one`
- `JordanBanach.norm_expTail_le`, `JordanBanach.norm_exp_sub_one_le`, `JordanBanach.norm_exp_sub_one_sub_le`, `JordanBanach.norm_exp_le_of_norm_one_le`, `JordanBanach.norm_exp_le`, `JBAlgebra.norm_exp_le`, `JordanBanach.norm_unitalMulPow_sub_unitalMulPow_le`, `JordanBanach.norm_unitalMulPow_sub_unitalMulPow_le_max`, `JordanBanach.norm_exp_sub_exp_le`, `JordanBanach.continuous_exp`, `JordanBanach.map_exp_of_continuous`, `JordanBanach.map_exp_of_isometry`

**Literature-linked results**

- *theorem, close match* — Proves exponential convergence, Suzuki scalar remainder bounds, Jordan invertibility, and continuity. (57 declarations; Suzuki 1976; Trotter 1959)

**Sources**: [Cabrera García & Rodríguez Palacios 2014](https://doi.org/10.1017/cbo9781107337763), *Non-Associative Normed Algebras*; [Suzuki 1976](https://doi.org/10.1007/bf01609348), *Generalized Trotter's formula and systematic approximants of exponential operators and inner derivations with applications to many-body problems*; [Trotter 1959](https://doi.org/10.1090/s0002-9939-1959-0108732-6), *On the Product of Semi-Groups of Operators*


### Graded Jordan Cauchy Products, Differentiation, and Second-Order Expansions

`PaperLib.Analysis.JordanBanach.ExponentialCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/JordanBanach/ExponentialCalculus.lean) · 38 public theorems · 3 definitions · 894 lines

This module develops graded nonassociative Cauchy products, the exponential addition law inside associative closed Jordan subalgebras, and the differential calculus and second-order remainder bounds for the Jordan exponential:

1. **Graded nonassociative Cauchy products and associative addition**: `JordanBanach.cauchyMul`, `JordanBanach.quadCauchy`, scalar exponential Cauchy product identities `Real.cauchyMul_pow_div_factorial` and `Real.cauchyMul_mul_pow_div_factorial`, absolute convergence and `tsum` product identities (`JordanBanach.tsum_mul_tsum_eq_tsum_cauchyMul`, `JordanBanach.tsum_quadCauchy_eq_quadOp`), degree `0, 1, 2` Taylor coefficient identities (`JordanBanach.expTerm_cauchyMul_deg_zero`, `JordanBanach.expTerm_cauchyMul_deg_one`, `JordanBanach.expTerm_cauchyMul_deg_two`, `JordanBanach.expTerm_quadCauchy_deg_zero`, `JordanBanach.expTerm_quadCauchy_deg_one`, `JordanBanach.expTerm_quadCauchy_deg_two`), and `JordanBanach.exp_add_of_isAssoc_closedSubalgebra`.
2. **Differentiation and second-order expansions**: general-field product, triple, and quadratic Leibniz rules (`HasDerivAt.jordanMul`, `HasDerivAt.jordanTriple`, `HasDerivAt.quadOp`, and their specializations at `0`), ray differentiation `JordanBanach.hasDerivAt_exp_smul`, first-order chain rule `JordanBanach.hasDerivAt_exp_comp_zero`, and second-order remainder bounds `JordanBanach.norm_exp_mul_exp_sub_one_sub_le`, `JordanBanach.norm_exp_mul_exp_sub_exp_add_le`, `JordanBanach.hasDerivAt_quadOp_exp_half_zero`, and `JordanBanach.norm_quadOp_exp_half_sub_one_sub_le`.

**Main declarations**

- `JordanBanach.cauchyMul`, `JordanBanach.cauchyMul_def`, `JordanBanach.cauchyMul_eq_sum_range`, `JordanBanach.cauchyMul_zero`, `JordanBanach.cauchyMul_one`, `JordanBanach.cauchyMul_two`, `JordanBanach.quadCauchy`, `JordanBanach.quadCauchy_def`
- `Real.cauchyMul_pow_div_factorial`, `Real.cauchyMul_mul_pow_div_factorial`
- `JordanBanach.norm_cauchyMul_le`, `JordanBanach.norm_cauchyMul_le_of_le`, `JordanBanach.norm_cauchyMul_le_of_zero_eq_one`, `JordanBanach.summable_norm_cauchyMul`, `JordanBanach.summable_cauchyMul_of_norm_le`, `JordanBanach.tsum_mul_tsum_eq_tsum_cauchyMul`, `JordanBanach.norm_quadCauchy_le`, `JordanBanach.norm_quadCauchy_le_of_le`, `JordanBanach.norm_quadCauchy_le_of_zero_eq_one`, `JordanBanach.summable_quadCauchy_of_norm_le`, `JordanBanach.tsum_quadCauchy_eq_quadOp`
- `JordanBanach.expTerm_cauchyMul_deg_zero`, `JordanBanach.expTerm_cauchyMul_deg_one`, `JordanBanach.expTerm_cauchyMul_deg_two`, `JordanBanach.expTerm_quadCauchy_deg_zero`, `JordanBanach.expTerm_quadCauchy_deg_one`, `JordanBanach.expTerm_quadCauchy_deg_two`, `JordanBanach.exp_add_of_isAssoc_closedSubalgebra`
- `HasDerivAt.jordanMul`, `HasDerivAt.jordanMul_at_zero`, `HasDerivAt.jordanTriple`, `HasDerivAt.jordanTriple_at_zero`, `HasDerivAt.quadOp`, `HasDerivAt.quadOp_at_zero`
- `JordanBanach.hasDerivAt_exp_smul`, `JordanBanach.hasDerivAt_exp_comp_zero`, `JordanBanach.norm_exp_mul_exp_sub_one_sub_le`, `JordanBanach.norm_exp_mul_exp_sub_exp_add_le`, `JordanBanach.hasDerivAt_quadOp_exp_half_zero`, `JordanBanach.norm_quadOp_exp_half_sub_one_sub_le`

**Literature-linked results**

- *theorem, close match* — Proves associative-subalgebra exponential addition laws, differential calculus, and second-order remainder bounds. (38 declarations; Suzuki 1976; Aupetit 2000)

**Sources**: [Cabrera García & Rodríguez Palacios 2014](https://doi.org/10.1017/cbo9781107337763), *Non-Associative Normed Algebras*; [Suzuki 1976](https://doi.org/10.1007/bf01609348), *Generalized Trotter's formula and systematic approximants of exponential operators and inner derivations with applications to many-body problems*; [Aupetit 2000](https://doi.org/10.1112/s0024610700001514), *Spectrum-Preserving Linear Mappings between Banach Algebras or Jordan-Banach Algebras*


### Complex JB*-Algebras, Jordan Unitaries, and Symmetrized $C^*$-Models

`PaperLib.Analysis.JordanBanach.JBStar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/JordanBanach/JBStar.lean) · 42 public theorems · 3 definitions · 680 lines

This module develops the theory of complex JB*-algebras (`JordanBanach.NonUnitalJBStarAlgebra` and `JordanBanach.JBStarAlgebra`), Jordan unitaries (`CommJordan.IsJordanUnitary`), and the canonical JB*-algebra structure on the symmetrized algebra `NormSymAlg ℂ C` of any complex $C^*$-algebra `C`:

1. **JB*-algebra classes and automatic continuity**: `JordanBanach.NonUnitalJBStarAlgebra` and `JordanBanach.JBStarAlgebra` extend `NonUnitalJordanBanachAlgebra ℂ` and `JordanBanachAlgebra ℂ` with a conjugate-linear involution satisfying `‖{a, star a, a}‖ = ‖a‖ ^ 3`. The cube identity yields `‖star a‖ ≤ 3 * ‖a‖`, `3`-Lipschitz continuity of `star`, `‖(1 : A)‖ ≤ 1` (`‖(1 : A)‖ = 1` when nontrivial), and `‖JordanBanach.exp ℂ a‖ ≤ Real.exp ‖a‖`.
2. **Involution compatibility and Jordan unitaries**: `star` commutes with `rightMulPow`, `unitalMulPow`, `CommJordan.quadOp`, `CommJordan.jordanTriple`, and `JordanBanach.exp`. Over any unital commutative Jordan `R`-algebra with `Invertible (2 : R)`, `IsJordanInverse R x y` is equivalent to `x * y = 1 ∧ (x * x) * y = x`. An element `u` is a Jordan unitary (`CommJordan.IsJordanUnitary u`) when `u * star u = 1` and `(u * u) * star u = u`; unitaries are closed under `1`, `star`, `CommJordan.quadOp`, and exponentials of skew-adjoint elements (including `JordanBanach.exp ℂ (Complex.I • a)` for self-adjoint `a`).
3. **Unitary norm bounds and quadratic-operator isometries**: in a complex JB*-algebra, every Jordan unitary satisfies `‖u‖ ≤ 1` (`‖u‖ = 1` when nontrivial) and `JordanBanach.quadOpCLM ℂ u` is a linear isometry (`‖CommJordan.quadOp ℂ u y‖ = ‖y‖` and `‖quadOpCLM ℂ u‖ ≤ 1`).
4. **Symmetrized Banach and $C^*$-models**: `NormSymAlg.ofNormSym_exp` identifies the Jordan exponential on `NormSymAlg 𝕜 B` with `NormedSpace.exp` on `B`, every complex $C^*$-algebra `C` induces a canonical `JordanBanach.JBStarAlgebra (NormSymAlg ℂ C)` structure (via the standard-Lean-axiom $C^*$-triple identity `‖x * star x * x‖ = ‖x‖ ^ 3`), and `pauli_jbStar_nonassoc_witness` exhibits a concrete nonassociative unital JB*-algebra.

**Main declarations**

- `JordanBanach.NonUnitalJBStarAlgebra`, `JordanBanach.JBStarAlgebra`, `JordanBanach.NonUnitalJBStarAlgebra.norm_star_le_three_norm`, `JordanBanach.NonUnitalJBStarAlgebra.lipschitzWith_star`, `JordanBanach.NonUnitalJBStarAlgebra.continuous_star`, `JordanBanach.JBStarAlgebra.norm_one_le`, `JordanBanach.JBStarAlgebra.norm_one`, `JordanBanach.JBStarAlgebra.norm_exp_le`
- `CommJordan.star_rightMulPow`, `CommJordan.star_unitalMulPow`, `CommJordan.star_quadOp`, `CommJordan.star_jordanTriple`, `JordanBanach.star_expTerm`, `JordanBanach.star_exp`
- `CommJordan.isJordanInverse_iff_mul_eq_one_and_sq_mul`, `CommJordan.IsJordanUnitary`, `CommJordan.isJordanUnitary_iff`, `CommJordan.isJordanUnitary_iff_isJordanInverse_star`, `CommJordan.IsJordanUnitary.quadOp`, `JordanBanach.isJordanUnitary_exp_of_star_eq_neg`, `JordanBanach.isJordanUnitary_exp_I_smul`, `JordanBanach.isJordanUnitary_exp_real_I_smul`
- `JordanBanach.JBStarAlgebra.norm_le_one_of_isJordanUnitary`, `JordanBanach.JBStarAlgebra.norm_eq_one_of_isJordanUnitary`, `JordanBanach.JBStarAlgebra.norm_quadOpCLM_le_one_of_isJordanUnitary`, `JordanBanach.JBStarAlgebra.norm_quadOp_eq_of_isJordanUnitary`
- `NormSymAlg.ofNormSym_unitalMulPow`, `NormSymAlg.ofNormSym_exp`, `NormSymAlg.exp_toNormSym`, `NormSymAlg.instStarRing`, `NormSymAlg.instJBStarAlgebra`, `Complex.instJBStarAlgebra`, `CStarAlgebra.pauli_jbStar_nonassoc_witness`

**Literature-linked results**

- *theorem, exact match* — Proves JB*-axiom identities, unitary characterizations, and canonical symmetrized C*-algebra embeddings. (42 declarations; Wright 1977; Alfsen, Shultz & Størmer 1978)

**Sources**: [Alfsen & Shultz 2003](https://doi.org/10.1007/978-1-4612-0019-2), *Geometry of State Spaces of Operator Algebras*; [Wright 1977](https://doi.org/10.1307/mmj/1029001946), *Jordan C*-algebras*; [Alfsen, Shultz & Størmer 1978](https://doi.org/10.1016/0001-8708(78)90044-0), *A Gelfand-Neumark theorem for Jordan algebras*


### Generalized Lie–Trotter Formulas in Jordan–Banach Algebras

`PaperLib.Analysis.JordanBanach.LieTrotter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/JordanBanach/LieTrotter.lean) · 65 public theorems · 7 definitions · 1,054 lines

Formalizes the Escolano–Peralta–Villena generalized Lie–Trotter formula in arbitrary unital Jordan–Banach algebras over `𝕜 ∈ {ℝ, ℂ}` without assuming associativity or `‖(1 : A)‖ ≤ 1`, together with standard Lean axioms `O(1/n^2)` rates under `‖(1 : A)‖ ≤ 1` and a non-associative witness.

**Main declarations**

- Curve Lie–Trotter: `JordanBanach.norm_unitalMulPow_div_sub_exp_le`, `JordanBanach.norm_unitalMulPow_div_sub_exp_le_of_quadratic`, `JordanBanach.tendstoUniformlyOn_unitalMulPow_div_exp`, `JordanBanach.tendsto_unitalMulPow_div_exp`, `JordanBanach.tendsto_unitalMulPow_inv_exp`
- Jordan trees: `CommJordan.JordanTree` (`eval`, `map`, `sum`, `mem`, `eval_map_at_zero`, `hasDerivAt_eval_at_zero`), `JordanBanach.tendstoUniformlyOn_unitalMulPow_jordanTree`, `JordanBanach.tendsto_unitalMulPow_jordanTree`, `JordanBanach.norm_jordanTree_exp_sub_one_sub_le`, `JordanBanach.norm_unitalMulPow_jordanTree_exp_sub_le`, `JordanBanach.tendstoUniformlyOn_unitalMulPow_jordanTree_exp`, `JordanBanach.tendsto_unitalMulPow_jordanTree_exp`
- Left-nested & `O(1/n^2)`: `JordanBanach.leftJordanProd`, `JordanBanach.norm_leftJordanProd_le`, `JordanBanach.hasDerivAt_leftJordanProd_at_zero`, `JordanBanach.tendstoUniformlyOn_unitalMulPow_leftJordanProd_exp`, `JordanBanach.tendsto_unitalMulPow_leftJordanProd_exp`, `JordanBanach.leftJordanExpSeries`, `JordanBanach.norm_leftJordanExpSeries_le_of_pos`, `JordanBanach.norm_leftJordanExpSeries_le`, `JordanBanach.hasSum_leftJordanExpSeries`, `JordanBanach.tsum_leftJordanExpSeries`, `JordanBanach.norm_leftJordanProd_exp_sub_expPartialSum_le`, `JordanBanach.norm_leftJordanProd_exp_sub_exp_le`, `JordanBanach.norm_unitalMulPow_leftJordanProd_exp_sub_exp_le`, `JordanBanach.norm_unitalMulPow_exp_mul_exp_sub_exp_add_le`, `JordanBanach.norm_unitalMulPow_exp_mul_exp_sub_exp_add_le_two`
- Quadratic/triple & witness: `JordanBanach.norm_unitalMulPow_quadOp_exp_sub_exp_le`, `JordanBanach.tendstoUniformlyOn_unitalMulPow_quadOp_exp`, `JordanBanach.tendsto_unitalMulPow_quadOp_exp`, `JordanBanach.norm_jordanTriple_exp_sub_one_sub_le`, `JordanBanach.norm_unitalMulPow_jordanTriple_exp_sub_exp_le`, `JordanBanach.tendstoUniformlyOn_unitalMulPow_jordanTriple_exp`, `JordanBanach.tendsto_unitalMulPow_jordanTriple_exp`, `CStarAlgebra.pauli_lieTrotter_witness`

**Literature-linked results**

- *theorem, close match* — Proves generalized curve and left-nested Lie-Trotter product convergence, O(1/n^2) rates, and a nonassociative Pauli witness. (65 declarations; Trotter 1959; Suzuki 1976)

**Sources**: [Cabrera García & Rodríguez Palacios 2014](https://doi.org/10.1017/cbo9781107337763), *Non-Associative Normed Algebras*; [Trotter 1959](https://doi.org/10.1090/s0002-9939-1959-0108732-6), *On the Product of Semi-Groups of Operators*; [Suzuki 1976](https://doi.org/10.1007/bf01609348), *Generalized Trotter's formula and systematic approximants of exponential operators and inner derivations with applications to many-body problems*


### Order-Unit Norm, Homomorphism Contractivity, and Pure States on JB-Algebras

`PaperLib.Analysis.JordanBanach.OrderStateCone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/JordanBanach/OrderStateCone.lean) · 70 public theorems · 12 definitions · 1,227 lines

This module develops the Hanche-Olsen and Størmer Chapter 3 order, homomorphism, and state-space foundations on the unital `JBAlgebra` hierarchy (`PaperLib.Algebra.Jordan.JBAlgebra`):

1. **Square cone and unconditional norm characterization (`IsPos`)**: the intrinsic algebraic square cone `IsPos a ↔ ∃ x, a = x * x` on any `[JBAlgebra A]` (including `Subsingleton A`), proper closed convex cone laws, quadratic operator invariance `isPos_quadOp`, unconditional norm-ball characterization `isPos_iff_norm_smul_sub_le`, and the exact order-unit norm formula `norm_eq_sInf_orderUnitRadiusSet`.
2. **Automatic positivity, contractivity, CFC intertwining, and isometry criterion for unital Jordan homomorphisms**: every `Φ : A →ⱼ[ℝ] B` between unital JB-algebras preserves `IsPos`, satisfies `‖Φ a‖ ≤ ‖a‖` (`norm_map_le`) without any continuity assumption, intertwines `CommJordan.jbCfc` for all continuous `f : ℝ → ℝ` (`map_jbCfc`), and is an isometry if and only if it is injective (`isometry_iff_injective`, `isometry_cstarSelfAdjoint_iff_injective`).
3. **JB states, Kadison–Schwarz inequality, and Krein–Milman pure-state separation**: strong-dual states `IsJBState` and the weak-* compact convex state space `jbStateSpace A`, norm-one state characterization, Cauchy–Schwarz and Kadison–Schwarz inequalities, Hahn–Banach norm attainment, and Krein–Milman pure-state norm attainment, order detection, and point separation.
4. **Concrete Pauli quantum state producers and sharpness witnesses**: closed `0`-binder vector states `pauliSpinUpState`, `pauliSpinDownState`, and `pauliSpinPlusState` on the $2 \times 2$ self-adjoint operator JB-algebra witnessing non-multiplicativity (strict Kadison–Schwarz) and hypothesis sharpness.

**Main declarations**

- `JBAlgebra.OrderStateCone.IsPos`, `JBAlgebra.OrderStateCone.isPos_iff_norm_smul_sub_le`, `JBAlgebra.OrderStateCone.orderUnitRadiusSet`, `JBAlgebra.OrderStateCone.norm_eq_sInf_orderUnitRadiusSet`
- `JBAlgebra.OrderStateCone.IsPos.map`, `JBAlgebra.OrderStateCone.norm_map_le`, `JBAlgebra.OrderStateCone.toCLM`, `JBAlgebra.OrderStateCone.map_jbCfc`, `JBAlgebra.OrderStateCone.isometry_iff_injective`, `JBAlgebra.OrderStateCone.isometry_cstarSelfAdjoint_iff_injective`
- `JBAlgebra.OrderStateCone.IsJBState`, `JBAlgebra.OrderStateCone.jbStateSpace`, `JBAlgebra.OrderStateCone.isCompact_jbStateSpace`, `JBAlgebra.OrderStateCone.exists_mem_extremePoints_jbStateSpace_abs_eq_norm`, `JBAlgebra.OrderStateCone.norm_eq_sSup_extremePoints_jbStateSpace`, `JBAlgebra.OrderStateCone.isPos_iff_forall_extremePoints_nonneg`, `JBAlgebra.OrderStateCone.eq_of_forall_extremePoints_eq`
- `JBAlgebra.OrderStateCone.pauliElemX`, `JBAlgebra.OrderStateCone.pauliElemZ`, `JBAlgebra.OrderStateCone.pauliSpinUpState`, `JBAlgebra.OrderStateCone.pauliSpinDownState`, `JBAlgebra.OrderStateCone.pauliSpinPlusState`, `JBAlgebra.OrderStateCone.strict_kadison_schwarz_pauliSpinUpState`, `JBAlgebra.OrderStateCone.exists_linear_injective_not_isometry`

**Literature-linked results**

- *theorem, exact match* — Proves unconditional positivity equivalences, order-unit norm characterizations, and contractive homomorphism bounds. (70 declarations; Alfsen, Shultz & Størmer 1978; Edwards 1977)

**Sources**: [Alfsen & Shultz 2001](https://doi.org/10.1007/978-1-4612-0147-2), *State Spaces of Operator Algebras*; [Alfsen, Shultz & Størmer 1978](https://doi.org/10.1016/0001-8708(78)90044-0), *A Gelfand-Neumark theorem for Jordan algebras*; [Edwards 1977](https://doi.org/10.1112/jlms/s2-16.3.507), *Ideal Theory in JB-Algebras*


### The Shirshov–Cohn Theorem for JB-Algebras, Base Cases, and Quadratic Estimates

`PaperLib.Analysis.JordanBanach.ShirshovCohn` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/JordanBanach/ShirshovCohn.lean) · 24 public theorems · 8 definitions · 1,491 lines

This module proves the two-generator Shirshov–Cohn $C^*$-embedding theorem for unital JB-algebras (Hanche-Olsen and Størmer 1984, *Jordan Operator Algebras*, Theorem 7.2.5) unconditionally under standard Lean axioms, together with its base cases, hypothesis-sharpness counterexamples, and sharp quadratic-operator and Lie–Trotter estimates:

1. **Base cases (`\label{prop:jb-shirshov-cohn-base}`)**: `JBAlgebra.shirshovCohn_of_isJC`, `JBAlgebra.shirshovCohn_of_isJC_range_isClosed`, `JBAlgebra.shirshovCohn_singleGen_continuousMap` (explicit $C(\Delta, \mathbb{C})$ isomorphism when `[Nontrivial A]`), `JBAlgebra.shirshovCohn_singleGen`, and `JBAlgebra.shirshovCohn_adjoinTwo_self`.
2. **Hypothesis-sharpness counterexamples**: `Complex.not_exists_jordanAlgHom_cstarSelfAdjoint`, `Complex.not_exists_isometry_jordanAlgHom_cstarSelfAdjoint`, `Complex.not_exists_isometry_adjoinTwo_cstarSelfAdjoint` (`ℂ` as a real Jordan–Banach algebra), and `CommJordan.SpinFactor.exists_jordanBanach_norm_quadOp_gt` / `CommJordan.SpinFactor.not_exists_isometry_adjoinTwo_cstarSelfAdjoint` on `SpinFactor ((3 : ℝ)⁻¹ • dotProductBilin ℝ ℝ)` equipped with `‖x‖ = |x.scalar| + ‖x.vec‖`.
3. **Shirshov–Cohn theorem (`\label{thm:jb-shirshov-cohn}`)**: `JBAlgebra.shirshovCohn`.
4. **Sharp quadratic-operator and Lie–Trotter estimates** (`\label{cor:jb-shirshov-cohn-estimates}`): `JBAlgebra.shirshovCohn_range_isClosed`, `JBAlgebra.norm_quadOp_le`, `JBAlgebra.norm_quadOpCLM_le`, `JBAlgebra.norm_quadOp_quadOp_le`, `JBAlgebra.exists_cstar_telescoping`, `JBAlgebra.norm_quadOp_exp_half_le`, and `JBAlgebra.norm_unitalMulPow_quadOp_exp_half_sub_exp_add_le`.

**Main declarations**

- `JBAlgebra.shirshovCohn_of_isJC`, `JBAlgebra.shirshovCohn_of_isJC_range_isClosed`, `JBAlgebra.shirshovCohn_singleGen_continuousMap`, `JBAlgebra.shirshovCohn_singleGen`, `JBAlgebra.shirshovCohn_adjoinTwo_self`
- `Complex.not_exists_jordanAlgHom_cstarSelfAdjoint`, `Complex.not_exists_isometry_jordanAlgHom_cstarSelfAdjoint`, `Complex.not_exists_isometry_adjoinTwo_cstarSelfAdjoint`
- `CommJordan.SpinFactor.l1NormedAddCommGroup`, `CommJordan.SpinFactor.l1CompleteSpace`, `CommJordan.SpinFactor.l1NormedSpace`, `CommJordan.SpinFactor.l1_norm_mul_le`, `CommJordan.SpinFactor.l1JordanBanachAlgebra`, `CommJordan.SpinFactor.threeInvDotBilin`, `CommJordan.SpinFactor.exists_jordanBanach_norm_quadOp_gt`, `CommJordan.SpinFactor.not_exists_isometry_adjoinTwo_cstarSelfAdjoint`
- `JBAlgebra.shirshovCohn`
- `JBAlgebra.shirshovCohn_range_isClosed`, `JBAlgebra.norm_quadOp_le`, `JBAlgebra.norm_quadOpCLM_le`, `JBAlgebra.norm_quadOp_quadOp_le`, `JBAlgebra.exists_cstar_telescoping`, `JBAlgebra.norm_quadOp_exp_half_le`, `JBAlgebra.norm_unitalMulPow_quadOp_exp_half_sub_exp_add_le`

**Literature-linked results**

- *theorem, exact match* — Proves the Shirshov-Cohn two-generator C*-embedding theorem for unital JB-algebras into self-adjoint elements of a C*-algebra. (1 declaration; Alfsen, Shultz & Størmer 1978)
- *theorem, close match* — Proves the associative C*-telescoping identity inside a Shirshov-Cohn C*-realization for two-generated JB-subalgebras. (1 declaration; Alfsen, Shultz & Størmer 1978)
- *theorem, close match* — Proves the bounded linear quadratic-operator norm bound in unital JB-algebras derived from Shirshov-Cohn. (1 declaration; Alfsen, Shultz & Størmer 1978)
- *theorem, close match* — Proves the exponential quadratic-operator norm estimate in unital JB-algebras supporting Lie-Trotter remainder bounds. (1 declaration; Alfsen, Shultz & Størmer 1978; Suzuki 1976)
- *theorem, close match* — Proves the sharp quadratic operator pointwise norm bound in unital JB-algebras derived from Shirshov-Cohn. (1 declaration; Alfsen, Shultz & Størmer 1978)
- *theorem, close match* — Proves the sharp iterated quadratic operator norm bound in unital JB-algebras derived from Shirshov-Cohn. (1 declaration; Alfsen, Shultz & Størmer 1978)
- *theorem, close match* — Proves the second-order O(1/n^2) quadratic Lie-Trotter convergence rate in arbitrary unital JB-algebras via Shirshov-Cohn. (1 declaration; Alfsen, Shultz & Størmer 1978; Suzuki 1976)
- *theorem, close match* — Proves the closed-range Shirshov-Cohn C*-realization corollary for two-generated closed JB-subalgebras. (1 declaration; Alfsen, Shultz & Størmer 1978)
- … 1 more in `data/results.jsonl.gz`

**Sources**: [McCrimmon 2004](https://doi.org/10.1007/b97489), *A Taste of Jordan Algebras*; [Alfsen, Shultz & Størmer 1978](https://doi.org/10.1016/0001-8708(78)90044-0), *A Gelfand-Neumark theorem for Jordan algebras*; [Suzuki 1976](https://doi.org/10.1007/bf01609348), *Generalized Trotter's formula and systematic approximants of exponential operators and inner derivations with applications to many-body problems*


### Hilbert Spin Factors, Clifford $C^*$-Embeddings, and the Separating JC-Speciality Envelope

`PaperLib.Analysis.JordanBanach.SpinCliffordEmbed` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/JordanBanach/SpinCliffordEmbed.lean) · 36 public theorems · 17 definitions · 1,432 lines

This module formalizes the Hanche-Olsen and Størmer Chapter 6 and §7.1 spin-factor and speciality-envelope prerequisites for the Shirshov–Cohn theorem on unital JB-algebras:

1. **Hilbert-space spin factor JB-algebras (`SpinFactor (innerBilin V)`)**: for any real Hilbert space `V`, `SpinFactor (innerBilin V)` with `‖(α, u)‖ = |α| + ‖u‖` is a unital `JBAlgebra`, functorial under `ℝ`-linear isometries `V →ₗᵢ[ℝ] W`.
2. **Spin–Clifford maps (`IsSpinCliffordMap`) and isometric $C^*$-realization**: self-adjoint Clifford maps `s : V →ₗ[ℝ] B` induce isometric Jordan embeddings `spinCliffordHom`.
3. **Pauli realizations and general Hilbert spin-factor Shirshov–Cohn (`shirshovCohn_spinFactor_innerBilin`)**: closed `0`-binder Clifford maps on `ℝ²` and `ℝ³`, plus isometric $C^*$-embedding of `adjoinTwo ℝ a b` for arbitrary Hilbert spaces `V : Type u`.
4. **Dependent $\ell^\infty$-direct sums (`BoundedCStarPi`) and separating JC-speciality (`exists_isometry_cstarSelfAdjoint_iff_separating`, `shirshovCohn_iff_adjoinTwo_separating`)**: isometric $C^*$-embeddability in `Type u` is equivalent to nonzero $C^*$-separation.

**Main declarations**

- `JBAlgebra.SpinCliffordEmbed.innerBilin`, `JBAlgebra.SpinCliffordEmbed.instJBAlgebraSpinFactorInnerBilin`, `JBAlgebra.SpinCliffordEmbed.IsSpinCliffordMap`, `JBAlgebra.SpinCliffordEmbed.spinCliffordHom`, `JBAlgebra.SpinCliffordEmbed.isometry_spinCliffordHom`, `JBAlgebra.SpinCliffordEmbed.shirshovCohn_spinFactor_innerBilin`, `JBAlgebra.SpinCliffordEmbed.BoundedCStarPi`, `JBAlgebra.SpinCliffordEmbed.directSumJordanHom`, `JBAlgebra.SpinCliffordEmbed.exists_isometry_cstarSelfAdjoint_iff_separating`, `JBAlgebra.SpinCliffordEmbed.shirshovCohn_iff_adjoinTwo_separating`, `JBAlgebra.SpinCliffordEmbed.not_isSpinCliffordMap_scalarOne`

**Literature-linked results**

- *theorem, exact match* — Proves spin-factor norm axioms, Clifford C*-algebra homomorphisms, and pure-state separation bounds. (36 declarations; Alfsen, Shultz & Størmer 1978; Wright 1977)

**Sources**: [Alfsen & Shultz 2003](https://doi.org/10.1007/978-1-4612-0019-2), *Geometry of State Spaces of Operator Algebras*; [Alfsen, Shultz & Størmer 1978](https://doi.org/10.1016/0001-8708(78)90044-0), *A Gelfand-Neumark theorem for Jordan algebras*; [Wright 1977](https://doi.org/10.1307/mmj/1029001946), *Jordan C*-algebras*


### Jordan Algebra Homomorphisms, Singly Generated Subalgebras, and $C^*$-Self-Adjoint JB-Algebras

`PaperLib.Analysis.JordanBanach.Subalgebras` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/JordanBanach/Subalgebras.lean) · 64 public theorems · 13 definitions · 1,027 lines

This module develops unital Jordan algebra homomorphisms, associative telescoping norm estimates, commutative associative Banach subalgebras generated by a single element, the normalized symmetrized Jordan–Banach structure on associative Banach algebras, and the canonical JB-algebra of self-adjoint elements of any $C^*$-algebra:

1. **Unital Jordan algebra homomorphisms (`JordanAlgHom`, notation `A →ⱼ[R] B`)**: unital nonassociative ring homomorphisms preserving `R`-scalar multiplication, equipped with `FunLike`, `RingHomClass`, `LinearMapClass`, identity, composition, preservation of `rightMulPow`, `unitalMulPow`, `CommJordan.quadOp`, and `CommJordan.jordanTriple`, and the canonical isometric inclusion `CommJordan.ClosedJordanSubalgebra.subtypeHom`.
2. **Associative telescoping power-difference bounds**: `Ring.norm_pow_sub_pow_le` and `Ring.norm_pow_sub_pow_le_max` over arbitrary normed rings for positive exponents `0 < n`.
3. **Singly generated closed Jordan subalgebra**: `CommJordan.ClosedJordanSubalgebra.singleGen 𝕜 a` equals the topological closure of the `𝕜`-span of `{unitalMulPow a n | n : ℕ}` (`coe_singleGen`) and is associative (`singleGen_mul_assoc`), giving the bundled commutative associative Banach `𝕜`-algebra `CommJordan.SingleGenSubalgebra 𝕜 a` with `NormedCommRing` and `NormedAlgebra 𝕜` without requiring `‖(1 : A)‖ ≤ 1`.
4. **Normalized symmetrized Banach algebras and self-adjoint parts of $C^*$-algebras**: `NormSymAlg 𝕜 B` inherits `NonAssocCommRing`, `NormedAddCommGroup`, `CompleteSpace`, `NormedSpace`, and `JordanBanachAlgebra 𝕜`, with exact quadratic action `NormSymAlg.ofNormSym_quadOp` ($U_x(y) = x y x$) and bound `NormSymAlg.norm_quadOp_le`. For every `[CStarAlgebra C]`, `CStarAlgebra.selfAdjointSubalgebra C` is a `JBAlgebra` isometrically `ℝ`-linearly equivalent to `selfAdjoint C`, and every closed Jordan subalgebra of `NormSymAlg ℝ C` satisfies `‖CommJordan.quadOp ℝ x y‖ ≤ ‖x‖ ^ 2 * ‖y‖`.
5. **Non-associative witness**: Pauli matrices `CStarAlgebra.pauliX` and `CStarAlgebra.pauliZ` on `EuclideanSpace ℂ (Fin 2)` witness non-associativity in `CStarAlgebra.selfAdjointSubalgebra (EuclideanSpace ℂ (Fin 2) →L[ℂ] EuclideanSpace ℂ (Fin 2))`.

**Main declarations**

- `JordanAlgHom`, `JordanAlgHom.toLinearMap`, `JordanAlgHom.id`, `JordanAlgHom.comp`, `JordanAlgHom.map_rightMulPow`, `JordanAlgHom.map_unitalMulPow`, `JordanAlgHom.map_quadOp`, `JordanAlgHom.map_jordanTriple`, `CommJordan.ClosedJordanSubalgebra.subtypeHom`, `CommJordan.ClosedJordanSubalgebra.isometry_subtypeHom`
- `Ring.norm_pow_sub_pow_le`, `Ring.norm_pow_sub_pow_le_max`
- `CommJordan.ClosedJordanSubalgebra.singleGen`, `CommJordan.ClosedJordanSubalgebra.coe_singleGen`, `CommJordan.ClosedJordanSubalgebra.singleGen_mul_assoc`, `CommJordan.SingleGenSubalgebra`, `CommJordan.SingleGenSubalgebra.valHom`, `CommJordan.SingleGenSubalgebra.gen`, `CommJordan.SingleGenSubalgebra.val_pow`
- `NormSymAlg.instNonAssocCommRing`, `NormSymAlg.instNormedAddCommGroup`, `NormSymAlg.instCompleteSpace`, `NormSymAlg.instNormedSpace`, `NormSymAlg.instJordanBanachAlgebra`, `NormSymAlg.ofNormSym_quadOp`, `NormSymAlg.norm_quadOp_le`, `NormSymAlg.norm_quadOp_le_of_isometry`
- `CStarAlgebra.selfAdjointSubalgebra`, `CStarAlgebra.instJBAlgebra`, `CStarAlgebra.toSelfAdjointEquiv`, `CStarAlgebra.Subalgebra.norm_quadOp_le`, `CStarAlgebra.selfAdjointSubalgebra_norm_quadOp_le`, `CStarAlgebra.SelfAdjointSubalgebra.norm_quadOp_le`
- `CStarAlgebra.pauliX`, `CStarAlgebra.pauliZ`, `CStarAlgebra.exists_not_mul_assoc_selfAdjointSubalgebra`

**Literature-linked results**

- *theorem, exact match* — Proves associative telescoping norm bounds, spectral persistence, and self-adjoint JB-algebra realizations. (64 declarations; Aupetit 2000; Aupetit 1993)

**Sources**: [Cabrera García & Rodríguez Palacios 2014](https://doi.org/10.1017/cbo9781107337763), *Non-Associative Normed Algebras*; [Aupetit 2000](https://doi.org/10.1112/s0024610700001514), *Spectrum-Preserving Linear Mappings between Banach Algebras or Jordan-Banach Algebras*; [Aupetit 1993](https://doi.org/10.1017/s0305004100071371), *Spectral characterization of the radical in Banach and Jordan–Banach algebras*


