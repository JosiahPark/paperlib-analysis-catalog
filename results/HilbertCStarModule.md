# Hilbert C* Module

Area `PaperLib.Analysis.HilbertCStarModule` of DeepMind's PaperLib: 8 modules, 188 public theorems, 25 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AdjointableRange` | 32 | Closed Ranges, Invertibility, and Douglas Factorization on Hilbert `C*`-Modules |
| `Basic` | 9 | Order Detection, Conjugation Domination, and Commuting Square Roots on Hilbert `C*`-Modules |
| `Buzano` | 12 | Modular Buzano Inequality on Hilbert `C*`-Modules |
| `L2` | 23 | Infinite $\ell^2$-Direct Sums of Hilbert `C*`-Modules |
| `L2Space` | 57 | `L²` Hilbert `C*`-Modules over Measure Spaces |
| `OperatorRange` | 6 | Range Inclusion and Douglas Factorization on Hilbert `C*`-Modules |
| `OrthogonalProjection` | 35 | Orthogonal Projections onto Complemented Submodules in Hilbert `C*`-Modules |
| `Surjectivity` | 14 | Orthogonal Complements, Arambašić Surjectivity, and Closed-Range Invertibility |

### Closed Ranges, Invertibility, and Douglas Factorization on Hilbert `C*`-Modules

`PaperLib.Analysis.HilbertCStarModule.AdjointableRange` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HilbertCStarModule/AdjointableRange.lean) · 32 public theorems · 4 definitions · 1,039 lines

This module develops closed-range and invertibility theory for adjointable operators on complete Hilbert `C*`-modules (`CStarModule A E`) on top of `PaperLib.Analysis.KasparovAssembly.Adjointable.Basic` and Mathlib's continuous functional calculus:

- Vector positivity and scalar spectral-order bounds on `AdjointableEnd A E` (`AdjointableEnd.nonneg_iff_inner_nonneg`, `AdjointableEnd.algebraMap_le_iff_inner`, `AdjointableEnd.le_algebraMap_iff_inner`).
- Invertibility of `T.symm.comp T` whenever `T : AdjointableMap A E F` is bounded below, via continuous functional calculus on `AdjointableEnd A E` (`AdjointableMap.isUnit_symm_comp_self_of_boundedBelow`).
- Equivalence between surjectivity of `T.adjoint`, two-sided norm bounds, and two-sided `A`-valued inner-product bounds (`AdjointableMap.surjective_adjoint_tfae`), together with the self-adjoint specialization (`AdjointableEnd.surjective_tfae_of_isSelfAdjoint`).
- Injective closed-range and surjective invertibility criteria for `T.symm.comp T` and `T.comp T.symm` (`AdjointableMap.isUnit_symm_comp_self_of_injective_isClosed_range`, `AdjointableMap.isUnit_comp_symm_of_surjective`).
- Lance's orthogonal complementation of closed ranges of adjointable operators (`AdjointableMap.exists_isStarProjection_range_eq_of_isClosed_range`) and Douglas's factorization criterion (`AdjointableMap.range_subset_range_iff_exists_mul_le`).
- Concrete positive and sharpness witnesses on `ℂ` and `EuclideanSpace ℂ (Fin 2)`.

**Main declarations**

- `CStarModule.AdjointableEnd.nonneg_iff_inner_nonneg`, `CStarModule.AdjointableEnd.algebraMap_le_iff_inner`, `CStarModule.AdjointableEnd.le_algebraMap_iff_inner`
- `CStarModule.AdjointableMap.isUnit_symm_comp_self_of_boundedBelow`, `CStarModule.AdjointableMap.symm_comp_self_bounds_of_isUnit`, `CStarModule.AdjointableMap.surjective_adjoint_tfae`, `CStarModule.AdjointableEnd.surjective_tfae_of_isSelfAdjoint`
- `CStarModule.AdjointableMap.isUnit_symm_comp_self_of_injective_isClosed_range`, `CStarModule.AdjointableMap.isUnit_comp_symm_of_surjective`
- `CStarModule.AdjointableMap.exists_isStarProjection_range_eq_of_isClosed_range`, `CStarModule.AdjointableMap.range_subset_range_iff_exists_mul_le`
- `CStarModule.embedFirstC2`, `CStarModule.projFirstC2`, `CStarModule.not_surjective_of_twoSided_norm_bounds_witness`, `CStarModule.not_boundedBelow_of_surjective_witness`, `CStarModule.range_subset_range_witness`

**Sources**: [Lance 1995](https://doi.org/10.1017/cbo9780511526206), *Hilbert C*-Modules*; [Reed & Simon 1972](https://doi.org/10.1016/b978-0-12-585001-8.x5001-6), *Methods of Modern Mathematical Physics*; [Paschke 1973](https://doi.org/10.2307/1996542), *Inner Product Modules Over B*-Algebras*; [Douglas 1966](https://doi.org/10.1090/s0002-9939-1966-0203464-1), *On Majorization, Factorization, and Range Inclusion of Operators on Hilbert Space*; [Manuilov & Troitsky 2005](https://doi.org/10.1090/mmono/226), *Hilbert C*-Modules*; [Arambašić 2006](https://doi.org/10.1090/s0002-9939-06-08498-x), *On frames for countably generated Hilbert C*-modules*


### Order Detection, Conjugation Domination, and Commuting Square Roots on Hilbert `C*`-Modules

`PaperLib.Analysis.HilbertCStarModule.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HilbertCStarModule/Basic.lean) · 9 public theorems · 0 definitions · 361 lines

This module develops foundational $C^*$-algebraic order and spectral tools for unital $C^*$-algebras and adjointable operators `CStarModule.AdjointableEnd A E` on complete Hilbert $C^*$-modules:

- Conjugation monotonicity and conjugation-norm domination (`CStarAlgebra.conjugate_le_conjugate`, `CStarAlgebra.le_of_forall_norm_conjugate_le`).
- Spectral-order instances on `CStarModule.AdjointableEnd A E` (`instPartialOrder`, `instStarOrderedRing`) and pointwise inner-product characterization of positivity and Loewner order (`CStarModule.AdjointableEnd.nonneg_iff_forall_inner_self_nonneg`, `CStarModule.AdjointableEnd.le_iff_forall_inner_self_le`).
- Commutativity, invertibility, and square-root preservation for commuting positive adjointable operators (`CStarModule.AdjointableEnd.mul_nonneg_of_commute`, `CStarModule.AdjointableEnd.isUnit_cfcSqrt_of_isUnit`, `CStarModule.AdjointableEnd.commute_cfcSqrt_of_commute`).
- Dense-range implies adjoint-injectivity (`CStarModule.AdjointableMap.injective_adjoint_of_denseRange`).

**Main declarations**

- `CStarAlgebra.conjugate_nonneg_of_nonneg'`, `CStarAlgebra.conjugate_le_conjugate`, `CStarAlgebra.le_of_forall_norm_conjugate_le`.
- `CStarModule.AdjointableEnd.nonneg_iff_forall_inner_self_nonneg`, `CStarModule.AdjointableEnd.le_iff_forall_inner_self_le`.
- `CStarModule.AdjointableEnd.mul_nonneg_of_commute`, `CStarModule.AdjointableEnd.isUnit_cfcSqrt_of_isUnit`, `CStarModule.AdjointableEnd.commute_cfcSqrt_of_commute`.
- `CStarModule.AdjointableMap.injective_adjoint_of_denseRange`.

**Sources**: [Lance 1995](https://doi.org/10.1017/cbo9780511526206), *Hilbert C*-Modules*; [Christensen 2003](https://doi.org/10.1007/978-0-8176-8224-8), *An Introduction to Frames and Riesz Bases*; [Paschke 1973](https://doi.org/10.2307/1996542), *Inner Product Modules Over B*-Algebras*; [Manuilov & Troitsky 2005](https://doi.org/10.1090/mmono/226), *Hilbert C*-Modules*; [Raeburn & Thompson 2002](https://doi.org/10.1090/s0002-9939-02-06787-4), *Countably generated Hilbert modules, the Kasparov Stabilisation Theorem, and frames in Hilbert modules*


### Modular Buzano Inequality on Hilbert `C*`-Modules

`PaperLib.Analysis.HilbertCStarModule.Buzano` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HilbertCStarModule/Buzano.lean) · 12 public theorems · 1 definitions · 326 lines

This module proves the modular Buzano inequality of Khosravi, Drnovšek, and Moslehian for Hilbert `C*`-modules (`CStarModule A E`) over unital and non-unital `C*`-algebras, together with idempotent generalizations, spectral-order formulations, commutative specializations, equality on unit elements, and a noncommutative sharpness counterexample showing why the factor order in the `A`-valued inner-product product is essential.

**Main declarations**

- `CStarModule.projection_smul_eq_self`, `CStarModule.inner_mul_projection_eq`: when `⟪z, z⟫_A` is idempotent in `A`, `⟪z, z⟫_A • z = z` and `⟪z, w⟫_A * ⟪z, z⟫_A = ⟪z, w⟫_A`.
- `CStarModule.inner_reflection_self_eq`, `CStarModule.norm_reflection_eq`: the Householder-type reflection `w ↦ (2 : ℝ) • (⟪z, w⟫_A • z) - w` preserves `⟪w, w⟫_A` and `‖w‖`.
- `CStarModule.norm_inner_mul_inner_le_of_isIdempotentElem`, `CStarModule.norm_inner_mul_inner_swap_le_of_isIdempotentElem`: modular Buzano inequality for any element `z` whose self-inner product `⟪z, z⟫_A` is idempotent.
- `CStarModule.norm_inner_mul_inner_le`, `CStarModule.norm_inner_mul_inner_swap_le`: modular Buzano inequality for unit-inner-product elements (`⟪z, z⟫_A = 1`).
- `CStarModule.norm_inner_mul_inner_comm_le`: commutative `C*`-algebra specialization bounding `‖⟪x, z⟫_A * ⟪z, y⟫_A‖`.
- `CStarModule.inner_mul_inner_star_le_algebraMap`: spectral-order square form of the modular Buzano inequality in `A`.
- `CStarModule.norm_inner_mul_inner_eq_self`: sharpness / equality at `x = y = z` when `⟪z, z⟫_A = 1` in a nontrivial unital `C*`-algebra.
- `CStarModule.exists_reversed_inner_mul_gt_buzano`: concrete noncommutative `2 × 2` matrix Hilbert `C*`-module witness showing that reversing the multiplication order to `⟪x, z⟫_A * ⟪z, y⟫_A` violates the Buzano bound (`1 > 1 / 2`).

**Sources**: [Lance 1995](https://doi.org/10.1017/cbo9780511526206), *Hilbert C*-Modules*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Fujii & Kubo 1993](https://doi.org/10.1090/s0002-9939-1993-1088441-x), *Buzano's Inequality and Bounds for Roots of Algebraic Equations*; [Khosravi, Drnovsek & Moslehian 2012](https://doi.org/10.2298/fil1204827k), *A commutator approach to Buzano's inequality*; [Paschke 1973](https://doi.org/10.2307/1996542), *Inner Product Modules Over B*-Algebras*


### Infinite $\ell^2$-Direct Sums of Hilbert `C*`-Modules

`PaperLib.Analysis.HilbertCStarModule.L2` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HilbertCStarModule/L2.lean) · 23 public theorems · 5 definitions · 708 lines

This module constructs the $\ell^2$-direct sum `CStarModule.L2 I A E` for an arbitrary index type `I` and a Hilbert `C*`-module `E` over a (possibly non-unital) complex $C^*$-algebra `A`.

**Main declarations**

- `CStarModule.L2`: the $\ell^2$-direct sum of `E` over `I`.
- `CStarModule.L2.instCStarModule`, `CStarModule.L2.instNormedAddCommGroup`, `CStarModule.L2.instNormedSpace`, `CStarModule.L2.instCompleteSpace`.
- `CStarModule.L2.single`, `CStarModule.L2.evalCLM`, `CStarModule.L2.hasSum_single`.
- `CStarModule.L2.ofBessel`, `CStarModule.L2.hasSum_ofBessel_adjoint`, `CStarModule.L2.hasSum_ofBessel_comp_adjoint`.

**Sources**: [Lance 1995](https://doi.org/10.1017/cbo9780511526206), *Hilbert C*-Modules*; [Christensen 2003](https://doi.org/10.1007/978-0-8176-8224-8), *An Introduction to Frames and Riesz Bases*; [Paschke 1973](https://doi.org/10.2307/1996542), *Inner Product Modules Over B*-Algebras*; [Manuilov & Troitsky 2005](https://doi.org/10.1090/mmono/226), *Hilbert C*-Modules*; [Raeburn & Thompson 2002](https://doi.org/10.1090/s0002-9939-02-06787-4), *Countably generated Hilbert modules, the Kasparov Stabilisation Theorem, and frames in Hilbert modules*


### `L²` Hilbert `C*`-Modules over Measure Spaces

`PaperLib.Analysis.HilbertCStarModule.L2Space` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HilbertCStarModule/L2Space.lean) · 57 public theorems · 11 definitions · 1,261 lines

This module develops Bochner-integral order properties in `C*`-algebras and Hilbert `C*`-modules, constructs the pre-Hilbert `L²`-module `WithCStarModuleLp A E μ` and its Banach completion `L2CStarModule A E μ` (`l²(Ω, E)`), identifies `L2CStarModule ℂ E μ` isometrically with `Lp E 2 μ`, provides continuous linear extension from dense submodules (`extendOfDenseSubmodule`), and constructs the bundled adjointable analysis operator `analysisAdjointable` for measurable Bessel families of adjointable operators together with its continuous adjoint synthesis extension from the dense Bochner-integrable adjoint domain.

**Main declarations**

- `CStarAlgebra.integral_star`, `CStarAlgebra.integral_nonneg_of_ae`, `CStarAlgebra.integral_nonneg`, `CStarAlgebra.integral_mono_ae`, `CStarAlgebra.integral_mono`, `CStarAlgebra.integral_eq_zero_iff_of_nonneg_ae`, `CStarAlgebra.integral_eq_zero_iff_of_nonneg`.
- `CStarModule.opSMulCLM`, `CStarModule.integral_op_smul`, `CStarModule.integral_inner_left`, `CStarModule.integral_inner_right`, `CStarModule.aestronglyMeasurable_inner`, `CStarModule.integrable_inner_of_memLp`, `CStarModule.norm_integral_inner_le`, `CStarModule.norm_integral_inner_self_le`.
- `CStarModule.WithCStarModuleLp`, `CStarModule.L2CStarModule`, `CStarModule.ofLpCLM`, `CStarModule.L2CStarModule.complexEquiv`.
- `CStarModule.extendOfDenseSubmodule`, `CStarModule.integrableAdjointSubmodule`, `CStarModule.dense_integrableAdjointSubmodule`, `CStarModule.analysisAdjointable`.
- `CStarModule.nontrivial_l2CStarModule_witness`, `CStarModule.ofLpCLM_norm_strict_lt_witness`, `CStarModule.analysisAdjointable_bool_witness`.

**Sources**: [Lance 1995](https://doi.org/10.1017/cbo9780511526206), *Hilbert C*-Modules*; [Christensen 2003](https://doi.org/10.1007/978-0-8176-8224-8), *An Introduction to Frames and Riesz Bases*; [Paschke 1973](https://doi.org/10.2307/1996542), *Inner Product Modules Over B*-Algebras*; [Manuilov & Troitsky 2005](https://doi.org/10.1090/mmono/226), *Hilbert C*-Modules*; [Raeburn & Thompson 2002](https://doi.org/10.1090/s0002-9939-02-06787-4), *Countably generated Hilbert modules, the Kasparov Stabilisation Theorem, and frames in Hilbert modules*


### Range Inclusion and Douglas Factorization on Hilbert `C*`-Modules

`PaperLib.Analysis.HilbertCStarModule.OperatorRange` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HilbertCStarModule/OperatorRange.lean) · 6 public theorems · 0 definitions · 730 lines

This module develops range-inclusion and operator-factorization theory for adjointable maps `CStarModule.AdjointableMap A E F` between complete Hilbert `C*`-modules:

- Unconditional equivalence of operator majorization `T' (T')* ≤ l • (T T*)` and adjoint norm domination `‖(T')* x‖ ≤ μ * ‖T* x‖` (`CStarModule.AdjointableMap.majorization_iff_norm_adjoint_le`).
- Unconditional implication from range inclusion `Set.range T' ⊆ Set.range T` to adjoint norm domination and operator majorization (`CStarModule.AdjointableMap.norm_adjoint_le_of_range_subset`, `CStarModule.AdjointableMap.majorization_of_range_subset`).
- Existence of adjointable factors `T' = T ∘ D` under orthogonal complementation of $\overline{R(T^*)}$ (`CStarModule.AdjointableMap.exists_factor_of_range_subset_of_isOrthComplemented`).
- Orthogonal complementation of closed-range adjoints (`CStarModule.AdjointableMap.isOrthComplemented_range_adjoint_of_isClosed_range`) and the full four-way Douglas factorization equivalence under closed range (`CStarModule.AdjointableMap.douglas_tfae_of_isClosed_range`).

**Main declarations**

- `CStarModule.AdjointableMap.majorization_iff_norm_adjoint_le`.
- `CStarModule.AdjointableMap.norm_adjoint_le_of_range_subset`, `CStarModule.AdjointableMap.majorization_of_range_subset`.
- `CStarModule.AdjointableMap.exists_factor_of_range_subset_of_isOrthComplemented`.
- `CStarModule.AdjointableMap.isOrthComplemented_range_adjoint_of_isClosed_range`, `CStarModule.AdjointableMap.douglas_tfae_of_isClosed_range`.

**Sources**: [Lance 1995](https://doi.org/10.1017/cbo9780511526206), *Hilbert C*-Modules*; [Reed & Simon 1972](https://doi.org/10.1016/b978-0-12-585001-8.x5001-6), *Methods of Modern Mathematical Physics*; [Douglas 1966](https://doi.org/10.1090/s0002-9939-1966-0203464-1), *On Majorization, Factorization, and Range Inclusion of Operators on Hilbert Space*; [Paschke 1973](https://doi.org/10.2307/1996542), *Inner Product Modules Over B*-Algebras*; [Manuilov & Troitsky 2005](https://doi.org/10.1090/mmono/226), *Hilbert C*-Modules*


### Orthogonal Projections onto Complemented Submodules in Hilbert `C*`-Modules

`PaperLib.Analysis.HilbertCStarModule.OrthogonalProjection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HilbertCStarModule/OrthogonalProjection.lean) · 35 public theorems · 2 definitions · 574 lines

This module constructs the canonical adjointable star projection `CStarModule.starProjection` onto any orthogonally complemented submodule `W` of a complete Hilbert `C*`-module (`CStarModule A E`), develops its `IsStarProjection` and uniqueness API, and proves invertible-image complementation and projection intertwining.

**Main declarations**

- `CStarModule.existsUnique_add_of_isOrthogonallyComplemented`: unique orthogonal decomposition `x = m + (x - m)` with `m ∈ W` and `x - m ∈ orthogonal A (W : Set E)`.
- `CStarModule.starProjection`: the bundled adjointable projection `AdjointableEnd A E` onto an orthogonally complemented submodule `W`.
- `CStarModule.isStarProjection_starProjection`, `CStarModule.starProjection_eq_self_iff`, `CStarModule.starProjection_eq_zero_iff`, `CStarModule.range_starProjection`, `CStarModule.ker_starProjection`, `CStarModule.norm_starProjection_le`, `CStarModule.starProjection_eq_of_isStarProjection_range_eq`: `⋆`-projection algebra, range/kernel identification, contractivity, and uniqueness.
- `CStarModule.one_sub_starProjection`, `CStarModule.starProjection_bot`, `CStarModule.starProjection_top`, `CStarModule.starProjection_mul_of_le`, `CStarModule.isOrthogonallyComplemented_range_of_isStarProjection`: lattice and complement identities.
- `CStarModule.isOrthogonallyComplemented_map_of_isUnit` and `CStarModule.starProjection_mul_star_mul_starProjection_map`: orthogonal complementation of `T(W)` when `T` is invertible with `(star T * T)(W) ⊆ W`, and the projection intertwining identity `P_W * star T * P_{T W} = P_W * star T`.

**Sources**: [Lance 1995](https://doi.org/10.1017/cbo9780511526206), *Hilbert C*-Modules*; [Reed & Simon 1972](https://doi.org/10.1016/b978-0-12-585001-8.x5001-6), *Methods of Modern Mathematical Physics*; [Paschke 1973](https://doi.org/10.2307/1996542), *Inner Product Modules Over B*-Algebras*; [Manuilov & Troitsky 2005](https://doi.org/10.1090/mmono/226), *Hilbert C*-Modules*; [Douglas 1966](https://doi.org/10.1090/s0002-9939-1966-0203464-1), *On Majorization, Factorization, and Range Inclusion of Operators on Hilbert Space*


### Orthogonal Complements, Arambašić Surjectivity, and Closed-Range Invertibility

`PaperLib.Analysis.HilbertCStarModule.Surjectivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HilbertCStarModule/Surjectivity.lean) · 14 public theorems · 2 definitions · 400 lines

This module develops orthogonal complements, Arambašić's surjectivity criterion, and closed-range invertibility for adjointable maps `CStarModule.AdjointableMap A E F` between complete Hilbert `C*`-modules:

- Orthogonal complements (`CStarModule.orthoCompl`) and orthogonal complementation (`CStarModule.IsOrthComplemented`).
- Arambašić's surjectivity criterion (`CStarModule.AdjointableMap.arambasic_surjective_tfae`), identifying surjectivity of `T` with norm and inner-product boundedness below of `T.adjoint` and invertibility of `T.comp T.symm`.
- Invertibility of closed-range injective adjointable endomorphisms with injective adjoint (`CStarModule.AdjointableEnd.isUnit_of_injective_of_isClosed_range` and `CStarModule.AdjointableEnd.isUnit_iff_bijective`).

**Main declarations**

- `CStarModule.orthoCompl`, `CStarModule.IsOrthComplemented`.
- `CStarModule.AdjointableMap.arambasic_surjective_tfae`.
- `CStarModule.AdjointableEnd.isUnit_of_injective_of_isClosed_range`, `CStarModule.AdjointableEnd.isUnit_iff_bijective`.

**Sources**: [Lance 1995](https://doi.org/10.1017/cbo9780511526206), *Hilbert C*-Modules*; [Reed & Simon 1972](https://doi.org/10.1016/b978-0-12-585001-8.x5001-6), *Methods of Modern Mathematical Physics*; [Arambašić 2006](https://doi.org/10.1090/s0002-9939-06-08498-x), *On frames for countably generated Hilbert C*-modules*; [Paschke 1973](https://doi.org/10.2307/1996542), *Inner Product Modules Over B*-Algebras*; [Douglas 1966](https://doi.org/10.1090/s0002-9939-1966-0203464-1), *On Majorization, Factorization, and Range Inclusion of Operators on Hilbert Space*; [Manuilov & Troitsky 2005](https://doi.org/10.1090/mmono/226), *Hilbert C*-Modules*


