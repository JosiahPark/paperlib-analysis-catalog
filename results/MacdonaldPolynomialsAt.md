# Macdonald Polynomials At

Area `PaperLib.Analysis.MacdonaldPolynomialsAt` of DeepMind's PaperLib: 9 modules, 226 public theorems, 22 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `DifferenceOperator/Basic` | 39 | Macdonald q-Shift Automorphisms and Vandermonde-Cleared Difference Operator |
| `DifferenceOperator/Eigenfunctions` | 8 | Exact Polynomial Eigenfunctions of the Cleared Macdonald Difference Operator |
| `DifferenceOperator/Erasure` | 3 | Elementary-Erasure Identity and Classical Parameter Limits of the Macdonald Operator |
| `QPochhammer` | 47 | Finite and Infinite q-Pochhammer Symbols and Macdonald Weight Factors |
| `Specialization` | 36 | Dominance Unitriangularity, Uniqueness, and Global Macdonald Specializations |
| `TorusInner/Basic` | 21 | Macdonald Torus Inner Product, Sesquilinearity, and Positive-Definiteness |
| `TorusInner/Orthogonality` | 12 | Weyl--Macdonald Schur Orthonormality, Hall Inner Identification, and Constant-Term Orthogonality |
| `TorusInner/Weight` | 24 | Torus Evaluation, Parseval Identity, and Analytic Macdonald Torus Weight |
| `TwoVariable` | 36 | Explicit Two-Variable Macdonald Polynomials, q-Binomial Series, and Principal Evaluation |

### Macdonald q-Shift Automorphisms and Vandermonde-Cleared Difference Operator

`PaperLib.Analysis.MacdonaldPolynomialsAt.DifferenceOperator.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MacdonaldPolynomialsAt/DifferenceOperator/Basic.lean) · 39 public theorems · 5 definitions · 587 lines

This module develops coordinate $q$-shift algebra endomorphisms and unit automorphisms on multivariate polynomial rings together with the Vandermonde product, first Macdonald eigenvalue, and Vandermonde-cleared first Macdonald $q$-difference operator over an arbitrary commutative ring, establishing its rational evaluation formula and principal-specialization telescoping identity.

**Main declarations**

- `MvPolynomial.qShift`, `MvPolynomial.qShiftAlgEquiv`: coordinate $q$-shift $R$-algebra endomorphism and unit automorphism on `MvPolynomial σ R`, with monomial, homogeneity, equivariance, and evaluation API (`MvPolynomial.qShift_eq_aeval_update`, `MvPolynomial.qShift_monomial`, `MvPolynomial.IsHomogeneous.qShift`, `MvPolynomial.rename_qShift`, `MvPolynomial.aeval_qShift`, `MvPolynomial.eval_qShift`).
- `TauCeti.vandermondeProd`, `TauCeti.vandermondeProd_succ`, `TauCeti.vandermondeProd_eq_alternant`, `TauCeti.vandermondeProd_eq_mul_erase`: Vandermonde product, recursive last-variable factorization, staircase alternant identification, and coordinate isolation.
- `TauCeti.macdonaldEigenvalue`: first Macdonald difference eigenvalue $\sum_{j=0}^{N-1} q^{\mu_j} t^{N - 1 - j}$ and specializations (`TauCeti.macdonaldEigenvalue_bot`, `TauCeti.macdonaldEigenvalue_one_left`, `TauCeti.macdonaldEigenvalue_one_right`, `TauCeti.macdonaldEigenvalue_self`, `TauCeti.macdonaldEigenvalue_two`).
- `TauCeti.macdonaldClearedOp`, `TauCeti.eval_vandermondeProd_ne_zero`, `TauCeti.eval_macdonaldClearedOp_div_vandermondeProd`, `TauCeti.eval_principal_macdonaldClearedOp`: Vandermonde-cleared first Macdonald difference operator, rational evaluation formula at injective tuples, and principal-specialization telescoping at $x_k = t^{N - k}$.

**Literature-linked results**

- *theorem, close match* — Establishes homogeneity and equivariance of coordinate q-shifts, staircase alternant factorizations of the Vandermonde product, rational evaluation at distinct points, and principal-specialization telescoping. (39 declarations; Cherednik 1995; Kirillov & Noumi 1998; Haglund, Haiman & Loehr 2005)

**Sources**: [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Gasper & Rahman 2004](https://doi.org/10.1017/cbo9780511526251), *Basic Hypergeometric Series*; [Cherednik 1995](https://doi.org/10.2307/2118632), *Double Affine Hecke Algebras and Macdonald's Conjectures*; [Kirillov & Noumi 1998](https://doi.org/10.1215/s0012-7094-98-09301-2), *Affine Hecke algebras and raising operators for Macdonald polynomials*; [Haglund, Haiman & Loehr 2005](https://doi.org/10.1090/s0894-0347-05-00485-6), *A combinatorial formula for Macdonald polynomials*


### Exact Polynomial Eigenfunctions of the Cleared Macdonald Difference Operator

`PaperLib.Analysis.MacdonaldPolynomialsAt.DifferenceOperator.Eigenfunctions` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MacdonaldPolynomialsAt/DifferenceOperator/Eigenfunctions.lean) · 8 public theorems · 0 definitions · 361 lines

This module establishes exact polynomial eigenfunction equations for the Vandermonde-cleared first Macdonald difference operator `TauCeti.macdonaldClearedOp` over an arbitrary commutative ring: elementary symmetric polynomials $e_r$ at general $(q, t)$, monomial symmetric polynomials $m_\mu$ at $t = 1$, and diagram and partition Schur polynomials at $t = q$, together with concrete `Fin 2` witnesses over $\mathbb{Z}$.

**Main declarations**

- `TauCeti.macdonaldClearedOp_esymm`: single-column eigenfunction equation for `MvPolynomial.esymm (Fin N) R r` ($r \le N$) at arbitrary $(q, t)$.
- `TauCeti.macdonaldClearedOp_one_right_msymm`: monomial symmetric eigenfunction equation for `MvPolynomial.msymm (Fin N) R μ` at $t = 1$.
- `TauCeti.macdonaldClearedOp_self_eq`, `TauCeti.macdonaldClearedOp_self_diagramSchurPoly`, `TauCeti.macdonaldClearedOp_self_schurPoly`: operator factorization and Schur eigenfunction equations along the diagonal $t = q$.
- `TauCeti.macdonaldClearedOp_esymm_fin_two_int_ne_zero`, `TauCeti.not_exists_eigenvalue_macdonaldClearedOp_X_zero_int`, `TauCeti.macdonaldClearedOp_self_schurPoly_fin_two_int_ne_zero`: `Fin 2` non-vacuity and non-tautology witnesses over $\mathbb{Z}$.

**Literature-linked results**

- *theorem, close match* — Proves exact polynomial eigenfunction equations for the Vandermonde-cleared first Macdonald operator on elementary symmetric polynomials at general (q, t), monomial symmetric polynomials at t = 1, and Schur polynomials along t = q. (8 declarations; Kirillov & Noumi 1998; Haglund, Haiman & Loehr 2005)

**Sources**: [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*; [Kirillov & Noumi 1998](https://doi.org/10.1215/s0012-7094-98-09301-2), *Affine Hecke algebras and raising operators for Macdonald polynomials*; [Haglund, Haiman & Loehr 2005](https://doi.org/10.1090/s0894-0347-05-00485-6), *A combinatorial formula for Macdonald polynomials*


### Elementary-Erasure Identity and Classical Parameter Limits of the Macdonald Operator

`PaperLib.Analysis.MacdonaldPolynomialsAt.DifferenceOperator.Erasure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MacdonaldPolynomialsAt/DifferenceOperator/Erasure.lean) · 3 public theorems · 2 definitions · 648 lines

This module proves the classical parameter limits of the Vandermonde-cleared first Macdonald difference operator `TauCeti.macdonaldClearedOp` over an arbitrary commutative ring: the $t = 1$ specialization (`TauCeti.macdonaldClearedOp_one_right`), the master $q = 0$ elementary-erasure identity (`TauCeti.macdonaldClearedOp_zero_esymm`) via univariate polynomial induction in the last variable over `Polynomial ℤ`, and the $q = 1$ limit (`TauCeti.macdonaldClearedOp_one_left`).

**Main declarations**

- `TauCeti.macdonaldClearedOp_one_right`: $t = 1$ specialization collapsing weights to $\Delta_N(X) \sum_{i=0}^{N-1} T_{q, i}(f)$.
- `TauCeti.macdonaldClearedOp_zero_esymm`: master $q = 0$ elementary-erasure identity $\widetilde{D}_N^1(0, t)(e_r) = \left(\sum_{m=0}^{N - r - 1} t^m\right) \Delta_N(X) e_r$.
- `TauCeti.macdonaldClearedOp_one_left`: $q = 1$ specialization multiplying by $\left(\sum_{j=0}^{N-1} t^{N - 1 - j}\right) \Delta_N(X)$.

**Literature-linked results**

- *theorem, close match* — Establishes the t = 1, q = 0 Hall-Littlewood elementary-erasure, and q = 1 parameter specializations of the Vandermonde-cleared first Macdonald difference operator. (3 declarations; Kirillov & Noumi 1998; Cherednik 1995)

**Sources**: [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Gasper & Rahman 2004](https://doi.org/10.1017/cbo9780511526251), *Basic Hypergeometric Series*; [Kirillov & Noumi 1998](https://doi.org/10.1215/s0012-7094-98-09301-2), *Affine Hecke algebras and raising operators for Macdonald polynomials*; [Cherednik 1995](https://doi.org/10.2307/2118632), *Double Affine Hecke Algebras and Macdonald's Conjectures*


### Finite and Infinite q-Pochhammer Symbols and Macdonald Weight Factors

`PaperLib.Analysis.MacdonaldPolynomialsAt.QPochhammer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MacdonaldPolynomialsAt/QPochhammer.lean) · 47 public theorems · 3 definitions · 490 lines

This module develops the finite $q$-Pochhammer symbol $(a; q)_m = \prod_{k=0}^{m-1} (1 - a q^k)$ over arbitrary commutative rings, the infinite $q$-Pochhammer symbol $(a; q)_\infty = (1 - a) \prod_{n=1}^\infty (1 - q^n a)$ over normed fields (bridging directly to the infinite products and Jacobi theta product `TauCeti.qTheta` from `TauCeti.Analysis.SpecialFunctions.QPochhammer`), and the bivariate Macdonald weight factor $\Delta_{q,t}(w) = (w; q)_\infty / (t w; q)_\infty$ that governs the Macdonald torus inner product and its Hall--Littlewood ($q = 0$), Schur ($t = q$), Jack ($t \to 1$), and $t = q^k$ polynomial truncations.

**Main declarations**

- `TauCeti.qPochhammer`: the finite $q$-Pochhammer symbol `qPochhammer a q m = ∏ k ∈ Finset.range m, (1 - a * q ^ k)` over a commutative ring.
- `TauCeti.qPochhammer_succ_left`, `TauCeti.qPochhammer_add`: shift-factorization identities $(a; q)_{m+1} = (1 - a)(a q; q)_m$ and $(a; q)_{m+n} = (a; q)_m (a q^m; q)_n$.
- `TauCeti.map_qPochhammer`, `TauCeti.star_qPochhammer`: compatibility of `TauCeti.qPochhammer` with ring homomorphisms and `StarRing` involutions.
- `TauCeti.qPochhammer_eq_zero_iff`, `TauCeti.qPochhammer_ne_zero_iff`, `TauCeti.qPochhammer_pos`: vanishing criterion over integral domains and strict positivity over strict ordered commutative rings for $a < 1$ and $0 \le q \le 1$.
- `TauCeti.qPochhammerInf`: the infinite $q$-Pochhammer symbol `qPochhammerInf a q = (1 - a) * ∏' n : ℕ, (1 - q ^ (n + 1) * a)` over a normed field.
- `TauCeti.norm_qPochhammerInf_le`, `TauCeti.tendsto_qPochhammerInf_of_tendsto_zero`: exponential norm bound and convergence $(w(x); q)_\infty \to 1$ as $w(x) \to 0$ for fixed $\lVert q \rVert < 1$ without completeness assumptions.
- `TauCeti.qPochhammerInf_ne_zero`, `TauCeti.qPochhammerInf_ne_zero_of_norm_lt_one`, `TauCeti.qPochhammerInf_ne_zero_of_norm_le_one`: nonvanishing criteria for $(a; q)_\infty$ when $\lVert q \rVert < 1$.
- `TauCeti.qPochhammerInf_eq_mul_shift`, `TauCeti.qPochhammerInf_eq_qPochhammer_mul`, `TauCeti.qTheta_eq_qPochhammerInf_mul`, `TauCeti.tendsto_qPochhammer`: shift factorization $(a; q)_\infty = (a; q)_m (a q^m; q)_\infty$, Jacobi theta factorization $\theta_q(a) = (a; q)_\infty (q a^{-1}; q)_\infty$, and convergence $(a; q)_m \to (a; q)_\infty$ as $m \to \infty$ over complete normed fields.
- `TauCeti.star_qPochhammerInf`, `TauCeti.differentiable_qPochhammerInf_left`, `TauCeti.continuous_qPochhammerInf_left`: conjugation equivariance, holomorphy, and continuity of $a \mapsto (a; q)_\infty$ on $\mathbb{C}$ for $\lVert q \rVert < 1$.
- `TauCeti.macdonaldFactor`: the Macdonald weight factor `macdonaldFactor q t w = qPochhammerInf w q / qPochhammerInf (t * w) q`.
- `TauCeti.macdonaldFactor_pow_eq_qPochhammer`, `TauCeti.macdonaldFactor_pow_succ_of_norm_le_one`, `TauCeti.macdonaldFactor_self_of_norm_le_one`: finite-product collapse $\Delta_{q, q^k}(w) = (w; q)_k$ and Schur specialization $\Delta_{q, q}(w) = 1 - w$.
- `TauCeti.star_macdonaldFactor`, `TauCeti.continuousOn_macdonaldFactor`, `TauCeti.tendsto_macdonaldFactor_one`: conjugation symmetry, continuity on the closed unit disk for $\lVert t \rVert < 1$, and $t \to 1$ limit $\Delta_{q, t}(w) \to 1$ for $\lVert w \rVert \le 1$, $w \ne 1$.
- `TauCeti.macdonaldFactor_one_half_ne_zero`, `TauCeti.macdonaldFactor_one_half_one_eq_zero`, `TauCeti.exists_macdonaldFactor_ne_zero_and_eq_zero`: concrete non-vacuity and non-tautology witnesses on $\mathbb{C}$.

**Literature-linked results**

- *theorem, close match* — Establishes shift-factorization, ring-homomorphism, star-involution, nonvanishing, and convergence laws for finite and infinite q-Pochhammer symbols together with Hall-Littlewood, Schur, and finite-power specializations of the Macdonald weight factor. (47 declarations; Cherednik 1995; Kaneko 1996; Okounkov 1997)

**Sources**: [Gasper & Rahman 2004](https://doi.org/10.1017/cbo9780511526251), *Basic Hypergeometric Series*; [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*; [Cherednik 1995](https://doi.org/10.2307/2118632), *Double Affine Hecke Algebras and Macdonald's Conjectures*; [Kaneko 1996](https://doi.org/10.24033/asens.1749), *q-Selberg integrals and Macdonald polynomials*; [Okounkov 1997](https://doi.org/10.4310/mrl.1997.v4.n4.a10), *Binomial formula for Macdonald polynomials and applications*


### Dominance Unitriangularity, Uniqueness, and Global Macdonald Specializations

`PaperLib.Analysis.MacdonaldPolynomialsAt.Specialization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MacdonaldPolynomialsAt/Specialization.lean) · 36 public theorems · 4 definitions · 849 lines

This module formalizes Macdonald's axiomatic characterization of monic Macdonald polynomials on an arbitrary finite alphabet `σ`: unitriangular expansion in the monomial symmetric basis `MvPolynomial.msymm` along the dominance partial order (`Nat.Partition.Dominates`), together with orthogonality against strictly dominated shapes (`Nat.Partition.StrictlyDominates`) under the normalized Macdonald torus inner product `TauCeti.macdonaldTorusInner` (or the $t = 1$ constant-term torus pairing `TauCeti.torusConstInner`).

**Main declarations**

- `TauCeti.IsDominanceUnitriangular`: predicate stating that `P : MvPolynomial σ R` is symmetric, homogeneous of degree `n`, has coefficient `1` at `partWeight σ μ`, and has coefficient `0` at `partWeight σ ν` whenever `ν.parts.card ≤ Fintype.card σ` and `¬ μ.Dominates ν`.
- `TauCeti.isDominanceUnitriangular_iff_exists_sum_strictlyDominates`: equivalence of `TauCeti.IsDominanceUnitriangular` with an explicit monic expansion `m_μ + ∑_{ν <_dom μ} c_ν • m_ν`.
- `TauCeti.IsMacdonaldPoly`, `TauCeti.IsMacdonaldConstPoly`: Macdonald's monic dominance-orthogonal characterizations with respect to `TauCeti.macdonaldTorusInner` and `TauCeti.torusConstInner`.
- `TauCeti.dominanceUnitriangularBasis`, `TauCeti.coe_dominanceUnitriangularBasis`: any dominance-unitriangular family forms an `R`-basis of `TauCeti.symmetricHomogeneousSubmodule σ R n` over a commutative ring `R`.
- `TauCeti.forall_strictlyDominates_msymm_eq_zero_iff`, `TauCeti.macdonaldTorusInner_strictlyDominates_msymm_iff`, `TauCeti.torusConstInner_strictlyDominates_msymm_iff`: equivalence of lower-monomial orthogonality and pairwise strict-dominance orthogonality.
- `TauCeti.IsMacdonaldPoly.eq_of_ofReal`, `TauCeti.IsMacdonaldConstPoly.unique`: orthogonal uniqueness of monic Macdonald polynomials for real $q, t \in (-1, 1)$ and at $t = 1$.
- `TauCeti.isDominanceUnitriangular_schurPoly`, `TauCeti.isMacdonaldPoly_self_schurPoly`, `TauCeti.isMacdonaldPoly_self_ofReal_iff`: global Schur specialization at $t = q$.
- `TauCeti.isDominanceUnitriangular_msymm`, `TauCeti.isMacdonaldConstPoly_msymm`, `TauCeti.isMacdonaldConstPoly_iff_eq_msymm`: global monomial specialization at $t = 1$.
- `TauCeti.dominates_ones`, `TauCeti.not_strictlyDominates_ones`, `TauCeti.isDominanceUnitriangular_esymm`, `TauCeti.isMacdonaldPoly_ones_esymm`, `TauCeti.isMacdonaldPoly_ones_ofReal_iff`: global elementary specialization at minimal shape `TauCeti.Nat.Partition.ones n`.
- `TauCeti.isMacdonaldPoly_fin2_zero_schurPoly`, `TauCeti.not_isMacdonaldPoly_fin2_zero_msymm`, `TauCeti.not_isMacdonaldConstPoly_fin2_schurPoly`, `TauCeti.not_isDominanceUnitriangular_fin2_two_smul_msymm`: `Fin 2` positive, separation, and negative witnesses for `TauCeti.IsDominanceUnitriangular`, `TauCeti.IsMacdonaldPoly`, and `TauCeti.IsMacdonaldConstPoly`.

**Literature-linked results**

- *theorem, close match* — Proves the dominance-unitriangular basis theorem, orthogonal uniqueness of monic Macdonald polynomials, and global N-variable specializations to Schur polynomials at t = q, monomial symmetric polynomials at t = 1, and elementary symmetric shapes. (36 declarations; Haglund, Haiman & Loehr 2005; Cherednik 1995; Kirillov & Noumi 1998)

**Sources**: [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Gasper & Rahman 2004](https://doi.org/10.1017/cbo9780511526251), *Basic Hypergeometric Series*; [Haglund, Haiman & Loehr 2005](https://doi.org/10.1090/s0894-0347-05-00485-6), *A combinatorial formula for Macdonald polynomials*; [Cherednik 1995](https://doi.org/10.2307/2118632), *Double Affine Hecke Algebras and Macdonald's Conjectures*; [Kirillov & Noumi 1998](https://doi.org/10.1215/s0012-7094-98-09301-2), *Affine Hecke algebras and raising operators for Macdonald polynomials*


### Macdonald Torus Inner Product, Sesquilinearity, and Positive-Definiteness

`PaperLib.Analysis.MacdonaldPolynomialsAt.TorusInner.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MacdonaldPolynomialsAt/TorusInner/Basic.lean) · 21 public theorems · 2 definitions · 477 lines

This module defines the normalized Macdonald torus inner product `TauCeti.macdonaldTorusInner` and unweighted constant-term torus pairing `TauCeti.torusConstInner` on `MvPolynomial σ ℂ`, establishes sesquilinearity and permutation invariance for both pairings, and proves Hermitian conjugate symmetry and strict positive-definiteness of `TauCeti.macdonaldTorusInner` for real parameters $q, t \in (-1, 1)$.

**Main declarations**

- `TauCeti.macdonaldTorusInner`, `TauCeti.torusConstInner`: the normalized $(1 / \lvert\sigma\rvert!)$ Macdonald torus inner product and constant-term ($t = 1$) torus pairing on `MvPolynomial σ ℂ`.
- `TauCeti.macdonaldTorusInner_add_left`, `TauCeti.macdonaldTorusInner_add_right`, `TauCeti.macdonaldTorusInner_smul_left`, `TauCeti.macdonaldTorusInner_smul_right`, `TauCeti.macdonaldTorusInner_rename`, `TauCeti.torusConstInner_add_left`, `TauCeti.torusConstInner_add_right`, `TauCeti.torusConstInner_smul_left`, `TauCeti.torusConstInner_smul_right`, `TauCeti.torusConstInner_rename`: sesquilinearity and simultaneous variable-permutation invariance.
- `TauCeti.star_macdonaldTorusInner_ofReal`, `TauCeti.im_macdonaldTorusInner_self_ofReal`, `TauCeti.re_macdonaldTorusInner_self_ofReal_nonneg`, `TauCeti.macdonaldTorusInner_self_ofReal_eq_zero_iff`, `TauCeti.re_macdonaldTorusInner_self_ofReal_pos_iff`: Hermitian symmetry and strict positive-definiteness for real $q, t \in (-1, 1)$.

**Literature-linked results**

- *theorem, close match* — Establishes sesquilinearity, variable-permutation invariance, Hermitian conjugate symmetry, and strict positive-definiteness of the Macdonald torus inner product for real parameters in (-1, 1). (21 declarations; Cherednik 1995; Kaneko 1996)

**Sources**: [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*; [Cherednik 1995](https://doi.org/10.2307/2118632), *Double Affine Hecke Algebras and Macdonald's Conjectures*; [Kaneko 1996](https://doi.org/10.24033/asens.1749), *q-Selberg integrals and Macdonald polynomials*


### Weyl--Macdonald Schur Orthonormality, Hall Inner Identification, and Constant-Term Orthogonality

`PaperLib.Analysis.MacdonaldPolynomialsAt.TorusInner.Orthogonality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MacdonaldPolynomialsAt/TorusInner/Orthogonality.lean) · 12 public theorems · 0 definitions · 425 lines

This module establishes the orthogonality theorems for the Macdonald torus inner product and constant-term torus pairing: Weyl--Macdonald Schur orthonormality at $t = q$ (`TauCeti.macdonaldTorusInner_self_schurPoly`, `TauCeti.macdonaldTorusInner_self_schurPoly_of_ne_deg`), identification of `TauCeti.macdonaldTorusInner σ q q` on `TauCeti.symmetricHomogeneousSubmodule σ ℂ n` with the algebraic Hall inner product `TauCeti.hallInner`, Hermitian symmetry, strict positive-definiteness, and monomial symmetric orthogonality for `TauCeti.torusConstInner`, and concrete `Fin 2` witnesses.

**Main declarations**

- `TauCeti.macdonaldTorusInner_self_schurPoly`, `TauCeti.macdonaldTorusInner_self_schurPoly_of_ne_deg`, `TauCeti.macdonaldTorusInner_self_eq_hallInner`: Weyl--Macdonald Schur orthonormality at $t = q$ and identification with `TauCeti.hallInner`.
- `TauCeti.torusConstInner_eq_sum_coeff`, `TauCeti.star_torusConstInner`, `TauCeti.re_torusConstInner_self_pos_iff`, `TauCeti.torusConstInner_self_eq_zero_iff`, `TauCeti.torusConstInner_msymm_of_ne`, `TauCeti.torusConstInner_msymm_of_ne_deg`, `TauCeti.re_torusConstInner_msymm_self_pos`: monomial-coefficient formula, Hermitian symmetry, strict positive-definiteness, and monomial symmetric orthogonality at $t = 1$.
- `TauCeti.re_macdonaldTorusInner_fin2_X_pos`, `TauCeti.macdonaldTorusInner_fin2_schurPoly_eq_zero`: concrete `Fin 2` strict-positivity and Schur orthogonality witnesses.

**Literature-linked results**

- *theorem, close match* — Proves Weyl-Macdonald orthonormality of Schur polynomials at t = q, agreement with the algebraic Hall inner product, and positive-definiteness and monomial symmetric orthogonality of the t = 1 constant-term torus pairing. (12 declarations; Cherednik 1995; Haglund, Haiman & Loehr 2005)

**Sources**: [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*; [Cherednik 1995](https://doi.org/10.2307/2118632), *Double Affine Hecke Algebras and Macdonald's Conjectures*; [Haglund, Haiman & Loehr 2005](https://doi.org/10.1090/s0894-0347-05-00485-6), *A combinatorial formula for Macdonald polynomials*


### Torus Evaluation, Parseval Identity, and Analytic Macdonald Torus Weight

`PaperLib.Analysis.MacdonaldPolynomialsAt.TorusInner.Weight` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MacdonaldPolynomialsAt/TorusInner/Weight.lean) · 24 public theorems · 2 definitions · 576 lines

This module develops the torus evaluation `ℂ`-algebra homomorphism `TauCeti.torusEval` on `MvPolynomial σ ℂ`, character orthonormality, the $L^2$ Parseval identity, and injectivity of torus evaluation on `UnitAddTorus σ`, together with the analytic Macdonald torus weight $\Delta_{q, t}(z) = \prod_{i \ne j} (z_i z_j^{-1}; q)_\infty / (t z_i z_j^{-1}; q)_\infty$, its continuity and Haar integrability for $\lVert q \rVert, \lVert t \rVert < 1$, classical parameter specializations ($t = 0$, $q = 0$, $t = q^{k+1}$, $t = q$, $t \to 1$), and pointwise squared-modulus reality and nonnegativity for real parameters $q \in (-1, 1)$, $t \in \mathbb{R}$.

**Main declarations**

- `TauCeti.torusEval`, `TauCeti.torusEval_monomial`, `TauCeti.integral_mFourier_mul_star`, `TauCeti.integral_torusEval_mul_star`, `TauCeti.integral_norm_sq_torusEval`, `TauCeti.torusEval_injective`: torus evaluation homomorphism, multivariate Fourier character orthonormality, $L^2$ Parseval identity, and injectivity on `MvPolynomial σ ℂ`.
- `TauCeti.macdonaldTorusWeight`, `TauCeti.macdonaldTorusWeight_comp_equiv`, `TauCeti.continuous_macdonaldTorusWeight`, `TauCeti.integrable_macdonaldTorusWeight`: analytic Macdonald torus weight, permutation invariance, continuity, and Haar integrability.
- `TauCeti.macdonaldTorusWeight_zero_mid`, `TauCeti.macdonaldTorusWeight_zero_left`, `TauCeti.macdonaldTorusWeight_pow_succ`, `TauCeti.macdonaldTorusWeight_self`, `TauCeti.macdonaldTorusWeight_self_eq_norm_sq_alternant`, `TauCeti.tendsto_macdonaldTorusWeight_one`: $q$-Whittaker, Hall--Littlewood, finite $q$-Pochhammer, Weyl--Vandermonde squared alternant, and $t \to 1$ regular-torus specializations.
- `TauCeti.macdonaldTorusWeight_ofReal_eq_prod_norm_sq`, `TauCeti.star_macdonaldTorusWeight_ofReal`, `TauCeti.im_macdonaldTorusWeight_ofReal_eq_zero`, `TauCeti.re_macdonaldTorusWeight_ofReal_nonneg`: squared-modulus factorization, reality, and pointwise nonnegativity for real parameters $q \in (-1, 1)$ and $t \in \mathbb{R}$.

**Literature-linked results**

- *theorem, close match* — Proves character orthonormality, L2 Parseval injectivity of torus evaluation, Haar integrability of the Macdonald torus weight, squared-modulus nonnegativity, and q-Whittaker, Hall-Littlewood, and Weyl-Vandermonde specializations. (24 declarations; Cherednik 1995; Kaneko 1996)

**Sources**: [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Gasper & Rahman 2004](https://doi.org/10.1017/cbo9780511526251), *Basic Hypergeometric Series*; [Cherednik 1995](https://doi.org/10.2307/2118632), *Double Affine Hecke Algebras and Macdonald's Conjectures*; [Kaneko 1996](https://doi.org/10.24033/asens.1749), *q-Selberg integrals and Macdonald polynomials*


### Explicit Two-Variable Macdonald Polynomials, q-Binomial Series, and Principal Evaluation

`PaperLib.Analysis.MacdonaldPolynomialsAt.TwoVariable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MacdonaldPolynomialsAt/TwoVariable.lean) · 36 public theorems · 4 definitions · 1,006 lines

Flags: 1 formalization caveat

This module constructs the explicit hypergeometric two-variable Macdonald polynomials $P_{(a, b)}(X_0, X_1; q, t)$ over an arbitrary field $K$, proves their coefficient and variable symmetry, homogeneity, dominance unitriangularity, exact Vandermonde-cleared Macdonald $q$-difference eigenfunction equation, and closed-form specializations at $t = 1$ (monomial symmetric polynomials), $t = q$ (Schur polynomials), $q = 0$ (Hall--Littlewood interpolation), and $t = 0$ ($q$-Whittaker / Gaussian $q$-binomial polynomials). It then develops the formal Cauchy $q$-binomial power series $F_t(z) = \sum_{m \ge 0} \frac{(t; q)_m}{(q; q)_m} z^m \in K[[z]]$, its unique first-order $q$-difference characterization $(1 - z) F(z) = (1 - t z) F(q z)$, the formal product identity $F_t(z) F_t(t z) = F_{t^2}(z)$, the $q$-Chu--Vandermonde convolution, and Macdonald's two-variable principal specialization formula $P_{(a, b)}(1, t; q, t) = t^b \frac{(t^2; q)_{a - b}}{(t; q)_{a - b}}$.

**Main declarations**

- `TauCeti.twoPartPartition`: the partition of $a + b$ with nonzero parts drawn from $\{a, b\}$ for $b \le a$, equipped with row-length `@[simp]` lemmas and dominance characterization `TauCeti.twoPartPartition_dominates_iff`.
- `TauCeti.macdonaldCoeffFinTwo`, `TauCeti.macdonaldPolyFinTwo`: the $q$-Pochhammer coefficient $c_{d, r}(q, t)$ and explicit two-variable Macdonald polynomial $P_{(a, b)}(X_0, X_1; q, t)$.
- `TauCeti.macdonaldCoeffFinTwo_sub`, `TauCeti.isSymmetric_macdonaldPolyFinTwo`, `TauCeti.isHomogeneous_macdonaldPolyFinTwo`, `TauCeti.macdonaldPolyFinTwo_mem_symmetricHomogeneousSubmodule`: palindromic coefficient symmetry, variable symmetry, and homogeneity of $P_{(a, b)}$.
- `TauCeti.coeff_macdonaldPolyFinTwo_partWeight_self`, `TauCeti.coeff_macdonaldPolyFinTwo_partWeight_eq_zero_of_not_dominates`, `TauCeti.isDominanceUnitriangular_macdonaldPolyFinTwo`: monic dominance unitriangularity of $P_{(a, b)}$ (`TauCeti.IsDominanceUnitriangular`).
- `TauCeti.macdonaldClearedOp_macdonaldPolyFinTwo`, `TauCeti.macdonaldClearedOp_macdonaldPolyFinTwo_eq_eigenvalue`: exact polynomial eigenfunction equation $\widetilde{D}_2^1(q, t)(P_{(a, b)}) = (q^a t + q^b)(X_0 - X_1) P_{(a, b)}$.
- `TauCeti.macdonaldPolyFinTwo_one_right`, `TauCeti.macdonaldPolyFinTwo_self`, `TauCeti.macdonaldPolyFinTwo_zero_left`, `TauCeti.macdonaldPolyFinTwo_zero_right`: closed-form parameter specializations at $t = 1$, $t = q$, $q = 0$, and $t = 0$.
- `TauCeti.qBinomialSeries`, `TauCeti.qBinomialSeries_iff_qdiff`, `TauCeti.qBinomialSeries_mul_rescale`, `TauCeti.sum_qBinomial_convolution`: Cauchy $q$-binomial formal power series, its $q$-difference characterization, rescaled product identity, and $q$-Chu--Vandermonde convolution.
- `TauCeti.qPochhammer_mul_eval_principal_macdonaldPolyFinTwo`, `TauCeti.eval_principal_macdonaldPolyFinTwo`: Macdonald's two-variable principal evaluation formula at $(1, t)$.
- `TauCeti.macdonaldClearedOp_macdonaldPolyFinTwo_two_zero_rat`, `TauCeti.eval_principal_macdonaldPolyFinTwo_two_zero_rat`, `TauCeti.macdonaldPolyFinTwo_two_zero_ne_schurPoly_rat`: concrete non-vacuity and non-tautology witnesses for $(a, b) = (2, 0)$ over $\mathbb{Q}$.

**Literature-linked results**

- *theorem, close match* — Establishes symmetry, dominance unitriangularity, the exact Macdonald q-difference eigenfunction equation, Cauchy q-binomial and q-Chu-Vandermonde identities, and principal specialization for two-variable Macdonald polynomials. (36 declarations; Okounkov 1997; Kirillov & Noumi 1998; Haglund, Haiman & Loehr 2005)

**Sources**: [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Gasper & Rahman 2004](https://doi.org/10.1017/cbo9780511526251), *Basic Hypergeometric Series*; [Okounkov 1997](https://doi.org/10.4310/mrl.1997.v4.n4.a10), *Binomial formula for Macdonald polynomials and applications*; [Kirillov & Noumi 1998](https://doi.org/10.1215/s0012-7094-98-09301-2), *Affine Hecke algebras and raising operators for Macdonald polynomials*; [Haglund, Haiman & Loehr 2005](https://doi.org/10.1090/s0894-0347-05-00485-6), *A combinatorial formula for Macdonald polynomials*


