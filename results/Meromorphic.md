# Meromorphic

Area `PaperLib.Analysis.Meromorphic` of DeepMind's PaperLib: 4 modules, 194 public theorems, 26 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CodiscreteAlgebra` | 53 | Codiscrete Meromorphic Function Algebras, Normal Forms, Divisors, and Differential Wronskians |
| `GermValuation` | 78 | Discrete Valuation, Laurent Intertwining, and Differential Calculus of Meromorphic Germs |
| `MittagLeffler` | 31 | Normal-Form Polar Tails, Rational Partial Fractions, and Mittag-Leffler Synthesis on `ℂ` |
| `WeierstrassFactorization` | 32 | Weierstrass Primary Factors, Canonical Divisors, and Global Quotient Factorization |

### Codiscrete Meromorphic Function Algebras, Normal Forms, Divisors, and Differential Wronskians

`PaperLib.Analysis.Meromorphic.CodiscreteAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Meromorphic/CodiscreteAlgebra.lean) · 53 public theorems · 11 definitions · 955 lines

Flags: 1 formalization caveat

On an open subset `U ⊆ 𝕜` of a nontrivially normed field `𝕜`, pointwise values of meromorphic functions at poles or removable singularities carry arbitrary junk data, whereas two meromorphic functions represent the same global meromorphic section precisely when they agree along the codiscrete filter `Filter.codiscreteWithin U` of subsets whose complement in `U` is locally finite within `U`.

**Main declarations**

- `TauCeti.meromorphicCodiscrete`: the `𝕜`-subalgebra of `Filter.Germ (codiscreteWithin U) 𝕜` consisting of codiscrete equivalence classes of functions meromorphic on `U`, equipped with pointwise inversion.
- `TauCeti.meromorphicCodiscrete.stalkAlgHom`, `TauCeti.meromorphicCodiscrete.toNF`, `TauCeti.meromorphicCodiscrete.eq_toNF_iff`, `TauCeti.meromorphicCodiscrete.toNF_injective`: stalk `𝕜`-algebra homomorphisms and the unique normal-form right-inverse section vanishing off `U`.
- `TauCeti.meromorphicCodiscrete.regularSubalgebra`, `TauCeti.meromorphicCodiscrete.mem_regularSubalgebra_iff_analyticOnNhd`, `TauCeti.meromorphicCodiscrete.mem_regularSubalgebra_iff_exists_analyticOnNhd`: regular codiscrete subalgebra characterized by analyticity of `toNF` and by analytic representatives.
- `TauCeti.meromorphicCodiscrete.isUnit_iff_forall_order_ne_top`, `TauCeti.meromorphicCodiscrete.divisorHom`, `TauCeti.meromorphicCodiscrete.mem_ker_divisorHom_iff`: unit characterization via finite meromorphic order, multiplicative divisor homomorphism, and exact kernel `(regularSubalgebra)ˣ`.
- `TauCeti.meromorphicCodiscrete.fieldOfIsConnected`, `TauCeti.meromorphicCodiscrete.instFieldUniv`, `TauCeti.meromorphicCodiscrete.stalkAlgHom_injective_of_isConnected`, `TauCeti.meromorphicCodiscrete.exists_idempotent_zeroDivisors_union_balls`, `TauCeti.meromorphicCodiscrete.not_isDomain_union_balls`: field structure and injective stalks on connected nonempty open sets, contrasted with idempotent zero-divisors on `B(0,1) ∪ B(3,1)`.
- `TauCeti.meromorphicCodiscrete.derivation`, `TauCeti.meromorphicCodiscrete.derivation_eq_zero_iff_exists_algebraMap`, `TauCeti.meromorphicCodiscrete.wronskian_derivation_ne_zero_iff`: codiscrete `𝕜`-derivation, constant kernel, and Wronskian linear-independence equivalence.
- `TauCeti.meromorphicCodiscrete.instIsFractionRingUnivComplex`: `meromorphicCodiscrete ℂ Set.univ` is the fraction field of its regular subalgebra of entire functions.

**Sources**: [Conway 1978](https://doi.org/10.1007/978-1-4612-6313-5), *Functions of One Complex Variable I*; [Lang 1999](https://doi.org/10.1007/978-1-4757-3083-8), *Complex Analysis*; [Förster 1981](https://doi.org/10.1007/978-1-4612-5961-9), *Lectures on Riemann Surfaces*; [Remmert 1991](https://doi.org/10.1007/978-1-4612-0939-3), *Theory of Complex Functions*; [Gamelin 2001](https://doi.org/10.1007/978-0-387-21607-2), *Complex Analysis*


### Discrete Valuation, Laurent Intertwining, and Differential Calculus of Meromorphic Germs

`PaperLib.Analysis.Meromorphic.GermValuation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Meromorphic/GermValuation.lean) · 78 public theorems · 9 definitions · 848 lines

Flags: 1 formalization caveat

Discrete valuation structure, scalar analytic germ identification, trailing-coefficient and regular-evaluation calculus, characteristic-free Laurent derivative intertwining (via `AnalyticAt.derivative_taylorSeries`), logarithmic-derivative order and principal-part laws, Wronskian linear-independence criteria, and complex differential residue pairings on `TauCeti.meromorphicGerms 𝕜 a`, building directly on `TauCeti.meromorphicGerms`, `TauCeti.analyticGerms`, `TauCeti.taylorSeries`, `Valuation.valuationSubring_isDiscreteValuationRing_of_surjective`, `Derivation.wronskian`, and `LaurentSeries.residuePairing`.

**Main declarations**

- `TauCeti.meromorphicGerms.valuation`, `regularSubalgebra`, `trailingCoeff`, `evalRegular`, `residueFieldEquiv`, `instIsDiscreteValuationRingValuationSubring`, `maximalIdeal_valuationSubring_eq_span_coordinate`, `irreducible_coordinate_valuationSubring`.
- `TauCeti.analyticGerms.range_toMeromorphicGerms_eq_regularSubalgebra`, `analyticGermsEquivRegularSubalgebra`, `analyticGermsRingEquivValuationSubring`.
- `TauCeti.meromorphicGerms.orderTop_laurentSeries`, `valuation_laurentSeries`, `coeff_laurentSeries_order`, `leadingCoeff_laurentSeries`, `laurentSeries_derivation`, `order_le_order_derivation_add_one`, `order_derivation_eq_sub_one_of_cast_ne_zero`, `trailingCoeff_derivation_of_cast_ne_zero`, `derivation_eq_zero_iff_exists_algebraMap`, `wronskian_derivation_ne_zero_iff`.
- `TauCeti.meromorphicGerms.logDeriv`, `logDeriv_sub_smul_coordinate_inv_mem_orderGE_zero`, `logDeriv_mem_orderGE_zero_iff`, `order_logDeriv_of_order_eq`, `principalPart_logDeriv_of_order_eq`, `residue_eq_coeff_laurentSeries_neg_one`, `diffResiduePairing`, `diffResiduePairing_eq_laurentSeries_residuePairing`, `residue_derivation`, `residue_logDeriv_of_order_eq`, `diffResiduePairing_eq_zero_of_mem_orderGE_zero`.

**Sources**: [Lang 1999](https://doi.org/10.1007/978-1-4757-3083-8), *Complex Analysis*; [Gamelin 2001](https://doi.org/10.1007/978-0-387-21607-2), *Complex Analysis*; [Förster 1981](https://doi.org/10.1007/978-1-4612-5961-9), *Lectures on Riemann Surfaces*; [Remmert 1991](https://doi.org/10.1007/978-1-4612-0939-3), *Theory of Complex Functions*; [Conway 1978](https://doi.org/10.1007/978-1-4612-6313-5), *Functions of One Complex Variable I*


### Normal-Form Polar Tails, Rational Partial Fractions, and Mittag-Leffler Synthesis on `ℂ`

`PaperLib.Analysis.Meromorphic.MittagLeffler` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Meromorphic/MittagLeffler.lean) · 31 public theorems · 3 definitions · 815 lines

Flags: 2 formalization caveats

Let `𝕜` be a nontrivially normed field. Evaluating a polynomial `P : 𝕜[X]` without constant term at `(z - a)⁻¹` defines the global polar tail `TauCeti.polarTail a P`, which takes the canonical value `P.eval 0 = 0` at the pole `z = a` and is therefore automatically in meromorphic normal form on all of `𝕜`, analytic away from `a`, vanishing along the cobounded filter, and realizing the prescribed principal part `P` at `a` (and `0` elsewhere).

**Main declarations**

- `TauCeti.polarTail`: global polar tail `z ↦ P.eval (z - a)⁻¹` over a nontrivially normed field.
- `TauCeti.meromorphicNFAt_polarTail`, `TauCeti.meromorphicNFOn_polarTail`, `TauCeti.tendsto_polarTail_cobounded`, `TauCeti.principalPart_mk_polarTail_self`, `TauCeti.principalPart_mk_polarTail_of_ne`: normal-form, cobounded decay, and principal-part calculus of global polar tails.
- `TauCeti.existsUnique_polynomial_polarTail_decomposition`, `TauCeti.eq_of_polarTail_decomposition_codiscrete`: global higher-order partial-fraction decomposition and full uniqueness of polynomial and polar parts on `ℂ`.
- `TauCeti.taylorCompensator`, `TauCeti.mittagLefflerTerm`, `TauCeti.exists_norm_mittagLefflerTerm_le`: Cauchy–Taylor polynomial compensator, Mittag-Leffler summand, and geometric Cauchy remainder estimate on `‖z‖ ≤ ‖a‖ / 4`.
- `TauCeti.exists_meromorphicNFOn_principalPart_eq`, `TauCeti.meromorphic_principalPart_eq_iff_exists_entire`, `TauCeti.eq_toMeromorphicNFOn_add_of_meromorphicNFOn_of_codiscrete`, `TauCeti.eq_add_of_meromorphicNFOn_of_codiscrete_of_eq_zero`: Mittag-Leffler's theorem on `ℂ` and classification of solutions up to entire functions.
- `TauCeti.exists_meromorphicNFOn_simplePoles_intCast`: non-vacuity witness realizing prescribed simple poles at every rational integer along `ℤ ⊆ ℂ`.

**Sources**: [Lang 1999](https://doi.org/10.1007/978-1-4757-3083-8), *Complex Analysis*; [Gamelin 2001](https://doi.org/10.1007/978-0-387-21607-2), *Complex Analysis*; [Remmert 1998](https://doi.org/10.1007/978-1-4757-2956-6), *Classical Topics in Complex Function Theory*; [Conway 1978](https://doi.org/10.1007/978-1-4612-6313-5), *Functions of One Complex Variable I*; [Burckel 1979](https://doi.org/10.1007/978-3-0348-9374-9), *An Introduction to Classical Complex Analysis*


### Weierstrass Primary Factors, Canonical Divisors, and Global Quotient Factorization

`PaperLib.Analysis.Meromorphic.WeierstrassFactorization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Meromorphic/WeierstrassFactorization.lean) · 32 public theorems · 3 definitions · 933 lines

This module develops the genus-$p$ Weierstrass primary factors $E_p(z)$ on $\mathbb{C}$, proves their exact derivative, simple-zero, and quadratic-exponential tail estimates, constructs entire functions realizing arbitrary locally finitely supported effective divisors on $\mathbb{C}$ up to exponential factors, solves the global signed-divisor problem via coprime entire functions, and establishes the global holomorphic quotient representation $f = g / h$ along the codiscrete filter for every meromorphic function on $\mathbb{C}$, following.

**Main declarations**

- `Complex.weierstrassPrimaryFactor`, `Complex.deriv_weierstrassPrimaryFactor`, `Complex.analyticOrderAt_weierstrassPrimaryFactor_one`, `Complex.norm_weierstrassPrimaryFactor_sub_one_le`: genus-$p$ Weierstrass primary factor $E_p(z)$, exact derivative, simple zero at $z = 1$, and tail bound on $\|z\| \le 1 / 2$.
- `Complex.analyticOrderAt_weierstrassPrimaryFactor_div_pow_self`, `Complex.meromorphicOrderAt_weierstrassPrimaryFactor_div_pow`: order and vanishing of rescaled primary factor powers $z \mapsto E_p(z / a)^m$ ($a \neq 0$).
- `Complex.exists_differentiable_divisor_eq_natCast`, `Complex.exists_differentiable_divisor_eq_of_nonneg`, `Complex.differentiable_divisor_eq_iff_exists_exp`: Weierstrass theorem for prescribed effective divisors on $\mathbb{C}$ and uniqueness up to $\exp(L(z))$.
- `Complex.exists_coprime_entire_divisor_eq`: realization of any locally finitely supported signed divisor $D : \mathbb{C} \to \mathbb{Z}$ via coprime entire functions $g, h$.
- `Meromorphic.exists_entire_div_codiscrete`, `Meromorphic.exists_coprime_entire_div_codiscrete_of_not_eventuallyEq_zero`: global quotient representation $f = g / h$ along `Filter.codiscrete ℂ` and normal-form evaluation.
- `Complex.signedIntLatticeDivisor`, `Complex.exists_coprime_entire_signedIntLatticeDivisor`, `Meromorphic.exists_entire_div_codiscrete_inv_sin`: concrete non-vacuity witnesses.

**Sources**: [Lang 1999](https://doi.org/10.1007/978-1-4757-3083-8), *Complex Analysis*; [Gamelin 2001](https://doi.org/10.1007/978-0-387-21607-2), *Complex Analysis*; [Remmert 1998](https://doi.org/10.1007/978-1-4757-2956-6), *Classical Topics in Complex Function Theory*; [Conway 1978](https://doi.org/10.1007/978-1-4612-6313-5), *Functions of One Complex Variable I*; [Burckel 1979](https://doi.org/10.1007/978-3-0348-9374-9), *An Introduction to Classical Complex Analysis*


