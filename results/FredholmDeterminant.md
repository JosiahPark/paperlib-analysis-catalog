# Fredholm Determinant

Area `PaperLib.Analysis.FredholmDeterminant` of DeepMind's PaperLib: 18 modules, 457 public theorems, 72 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AlgMult` | 27 | Algebraic Multiplicity, Zero-Order Identification, and Weyl Eigenvalue Inequalities |
| `Basic` | 17 | Trace-Class Fredholm Determinant on Complex Hilbert Spaces |
| `Carleman` | 32 | Carleman's Resolvent Inequality, Entirety, and Reciprocal Singular-Value Bounds |
| `CarlemanDet2` | 12 | Carleman Regularized Determinant $\det_2(I + A)$ for Hilbert–Schmidt Operators |
| `CarlemanSpectral` | 8 | Spectral, Multiplicative, and Symmetry Theory of the Carleman Determinant |
| `EmbeddedInvertibility` | 35 | Algebraic Laws, Conjugation Transfer, and Invertibility for Embedded Fredholm Determinants |
| `EmbeddedSubalgebra` | 61 | Continuously Embedded Approximable Subalgebras and Fredholm Determinant Extensions |
| `FiniteMinorSeries` | 35 | Hadamard Inequalities, Principal-Minor Series, and Second-Derivative Bounds |
| `FiniteRank` | 26 | Finite-Rank Trace and Determinant Theory on Complex Banach Spaces |
| `FiniteRankAnalytic` | 6 | Analytic Properties, Exponential Trace Series, and Polynomial Resolvent for Finite-Rank Operators |
| `KernelSeries` | 14 | Fredholm Kernel Series Expansion, Positive Log-Determinant, and Nyström Comparison |
| `Lidskii` | 12 | Hadamard Factorization, Lidskii's Trace Theorem, and Hilbert–Schmidt Weierstrass Products |
| `PalPermanentConjecture` | 67 | Soumik Pal's Permanent Conjecture and the McCullagh–Pal Fredholm Determinant |
| `Perturbation` | 20 | Spectral, Perturbation, and Variational Theory of the Fredholm Determinant |
| `PlemeljSmithies` | 11 | Entire Holomorphy, Plemelj–Smithies Expansion, and Cauchy Bounds for `fredholmDet₂` |
| `RealHilbert` | 35 | Fredholm Determinant on Real Hilbert Spaces via Complexification |
| `Regularized` | 27 | Regularized (Hilbert–Carleman) Fredholm Determinant: Construction, Symmetries, and Estimates |
| `SingularValueBounds` | 12 | Lidskii Singular-Value Bounds, Power Schatten Decay, and Weyl's Inequality |

### Algebraic Multiplicity, Zero-Order Identification, and Weyl Eigenvalue Inequalities

`PaperLib.Analysis.FredholmDeterminant.AlgMult` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FredholmDeterminant/AlgMult.lean) · 27 public theorems · 2 definitions · 948 lines

Flags: 2 formalization caveats

This module develops the point Riesz spectral projection and algebraic multiplicity theory of compact, Hilbert–Schmidt, and trace-class operators on complete complex Hilbert spaces:

1. **Riesz spectral projections and algebraic multiplicity** (`spectralProjectionAt`, `algMult`): generalized eigenspace characterization, positivity equivalence, geometric-vs-algebraic multiplicity bounds, unitary and commutation invariance, power multiplicity formula, and local rank stability under norm perturbations.
2. **Orthogonal block-triangular determinant factorization and zero-order identification**: multiplicativity of `fredholmDet` along closed `A`-invariant subspaces and equality of analytic zero order at `-μ⁻¹` with `A.algMult μ`.
3. **Schur unitary triangularization and Weyl's eigenvalue inequalities**: orthonormal upper triangularization in finite dimensions, Hilbert–Schmidt `ℓ²` inequality, and trace-class `ℓ¹` Weyl inequality `∑ μ ∈ F, (A.algMult μ : ℝ) * ‖μ‖ ≤ A.nuclearENorm.toReal`.

**Main declarations**

- `ContinuousLinearMap.spectralProjectionAt`, `ContinuousLinearMap.spectralProjectionAt_def`, `ContinuousLinearMap.finiteDimensional_range_spectralProjectionAt`, `ContinuousLinearMap.algMult`, `ContinuousLinearMap.algMult_def`, `ContinuousLinearMap.algMult_zero`, `ContinuousLinearMap.algMult_eq_zero_of_notMem_spectrum`, `ContinuousLinearMap.algMult_pos_iff`, `ContinuousLinearMap.finrank_ker_sub_smul_le_algMult`, `ContinuousLinearMap.finrank_ker_sub_smul_eq_one_of_algMult_eq_one`, `ContinuousLinearMap.algMult_conj_linearIsometryEquiv`, `ContinuousLinearMap.algMult_comp_comm`, `ContinuousLinearMap.algMult_pow`, `ContinuousLinearMap.exists_isSpectralCycle_finrank_range_eq`, `ContinuousLinearMap.algMult_eq_const_of_isConnected`.
- `ContinuousLinearMap.fredholmDet_eq_mul_of_invariant`, `ContinuousLinearMap.analyticOrderNatAt_fredholmDet_smul`.
- `LinearMap.exists_orthonormal_upperTriangular`, `ContinuousLinearMap.sum_algMult_mul_norm_sq_le_hilbertSchmidtNorm_sq`, `ContinuousLinearMap.summable_algMult_mul_norm_sq`, `ContinuousLinearMap.sum_algMult_mul_norm_le_nuclearENorm`, `ContinuousLinearMap.summable_algMult_mul_norm`.

**Literature-linked results**

- *theorem, exact match* — Defines Riesz spectral projections and algebraic multiplicities at nonzero spectral points of compact Hilbert-space operators and establishes commutation, similarity, power, and homotopy invariance. (20 declarations; Simon 2010; Gohberg, Goldberg & Krupnik 2000)
- *theorem, exact match* — Proves invariant-subspace multiplicativity and analytic zero-order identification for the Fredholm determinant together with Schur upper-triangularization and Weyl's eigenvalue-norm inequalities. (7 declarations; Simon 2010; Simon 1977; Gohberg, Goldberg & Kaashoek 1990)

**Sources**: [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Defant & Floret 1993](https://doi.org/10.1016/s0304-0208(08)x7019-7), *Tensor Norms and Operator Ideals*; [Simon 2010](https://doi.org/10.1090/surv/120), *Trace Ideals and Their Applications*; [Gohberg, Goldberg & Krupnik 2000](https://doi.org/10.1007/978-3-0348-8401-3), *Traces and Determinants of Linear Operators*; [Simon 1977](https://doi.org/10.1016/0001-8708(77)90057-3), *Notes on infinite determinants of Hilbert space operators*; [Gohberg, Goldberg & Kaashoek 1990](https://doi.org/10.1007/978-3-0348-7509-7), *Classes of Linear Operators Vol. I*


### Trace-Class Fredholm Determinant on Complex Hilbert Spaces

`PaperLib.Analysis.FredholmDeterminant.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FredholmDeterminant/Basic.lean) · 17 public theorems · 4 definitions · 1,185 lines

Flags: 1 formalization caveat

This module constructs the canonical Fredholm determinant $\det(I + A)$ for trace-class operators on a complex Hilbert space `H` by trace-norm continuous extension from finite-rank operators, without exterior-power machinery, and establishes its fundamental analytic, algebraic, and symmetry laws.

**Main declarations**

- `ContinuousLinearMap.exists_finiteRank_tendsto_nuclearENorm`: density of finite-rank operators in the trace-class ideal between complex Hilbert spaces.
- `ContinuousLinearMap.fredholmDet`, `ContinuousLinearMap.fredholmDet_def`, `ContinuousLinearMap.fredholmDet_of_nuclearENorm_eq_top`: the Fredholm determinant $\det(I + A)$ for trace-class operators (`A.nuclearENorm < ∞`), totalized to `0` when `A.nuclearENorm = ∞`.
- `TauCeti.traceClassFredholmDet`, `TauCeti.traceClassFredholmDet_def`, `TauCeti.traceClassFredholmDet_apply`: bundled continuous map on the trace-class Banach carrier.
- `ContinuousLinearMap.fredholmDet_zero`, `ContinuousLinearMap.fredholmDet_eq_det_restrict`, `ContinuousLinearMap.fredholmDet_rankOne`, `ContinuousLinearMap.fredholmDet_mul_formula`: evaluation on zero, finite-rank, and rank-one operators, and multiplicativity.
- `ContinuousLinearMap.fredholmDet_comp_comm_of_left`, `ContinuousLinearMap.fredholmDet_comp_comm_of_right`, `ContinuousLinearMap.fredholmDet_comp_comm_of_isHilbertSchmidt`, `ContinuousLinearMap.fredholmDet_adjoint`, `ContinuousLinearMap.fredholmDet_conj_linearIsometryEquiv`: rectangular Sylvester–Weinstein– Aronszajn identities (trace-class and Hilbert–Schmidt pairs), adjoint conjugation, and unitary invariance.
- `ContinuousLinearMap.norm_fredholmDet_le_exp`, `ContinuousLinearMap.norm_fredholmDet_sub_le`, `ContinuousLinearMap.tendsto_fredholmDet_of_tendsto_nuclearENorm`: Hadamard exponential growth bound, local Lipschitz perturbation estimate, and trace-norm continuity.
- Finite-basis/diagonal evaluations, the invertibility criterion, rank-one perturbations, Jacobi's variational formula, positive-contraction bounds, and `ℓ²(ℕ, ℂ)` witnesses are established in `PaperLib.Analysis.FredholmDeterminant.Perturbation`.

**Literature-linked results**

- *theorem, exact match* — Constructs the trace-class Fredholm determinant on complex Hilbert spaces via trace-norm limits of finite-rank determinants and proves exponential growth, local Lipschitz continuity, multiplicativity, Sylvester's identity, and adjoint conjugation laws. (17 declarations; Simon 2010; Simon 1977; Gohberg, Goldberg & Krupnik 2000)

**Sources**: [Gohberg, Goldberg & Kaashoek 1990](https://doi.org/10.1007/978-3-0348-7509-7), *Classes of Linear Operators Vol. I*; [Defant & Floret 1993](https://doi.org/10.1016/s0304-0208(08)x7019-7), *Tensor Norms and Operator Ideals*; [Simon 2010](https://doi.org/10.1090/surv/120), *Trace Ideals and Their Applications*; [Simon 1977](https://doi.org/10.1016/0001-8708(77)90057-3), *Notes on infinite determinants of Hilbert space operators*; [Gohberg, Goldberg & Krupnik 2000](https://doi.org/10.1007/978-3-0348-8401-3), *Traces and Determinants of Linear Operators*


### Carleman's Resolvent Inequality, Entirety, and Reciprocal Singular-Value Bounds

`PaperLib.Analysis.FredholmDeterminant.Carleman` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FredholmDeterminant/Carleman.lean) · 32 public theorems · 2 definitions · 1,409 lines

Flags: 1 formalization caveat

This module develops Carleman's determinant–resolvent inequality for trace-class operators on complex Hilbert spaces, entirety and logarithmic singular-value growth bounds for $z \mapsto \det(I - z A)$, the reciprocal singular-value counting function `ContinuousLinearMap.recipSingularCount` with its two-interval integral bound, integer Schatten power containment in the trace class, and explicit `ℓ²(ℕ, ℂ)` non-vacuity and totalization witnesses.

**Main declarations**

- `ContinuousLinearMap.summable_log_one_add_mul_singularValue`, `ContinuousLinearMap.summable_log_one_add_singularValue`, `ContinuousLinearMap.tsum_log_one_add_mul_singularValue_le`, `ContinuousLinearMap.tsum_log_one_add_singularValue_le_nuclearENorm`: summability and trace-norm domination of $\sum_{n=0}^{\infty} \log(1 + r\,a_n(T))$ ($r \ge 0$).
- `ContinuousLinearMap.norm_fredholmDet_le_exp_tsum_log`, `ContinuousLinearMap.norm_inv_mul_fredholmDet_le_exp_tsum_log`: Carleman's determinant bound and resolvent inequality $\|(I + A)^{-1}\|\,|\det(I + A)| \le \exp\bigl(\sum_{n=0}^{\infty} \log(1 + a_n(A))\bigr)$.
- `ContinuousLinearMap.differentiable_fredholmDet_smul`, `ContinuousLinearMap.differentiable_fredholmDet_neg_smul`, `ContinuousLinearMap.fredholmDet_neg_smul_zero`, `ContinuousLinearMap.norm_fredholmDet_smul_le_exp_tsum_log`, `ContinuousLinearMap.norm_fredholmDet_neg_smul_le_exp_tsum_log`, `ContinuousLinearMap.hasDerivAt_fredholmDet_neg_smul_of_isUnit`: entirety, normalization, logarithmic growth estimate, and Jacobi derivative for $z \mapsto \det(I - z A)$.
- `ContinuousLinearMap.recipSingularCount`, `ContinuousLinearMap.recipSingularCount_def`, `ContinuousLinearMap.recipSingularCount_of_nonpos`, `ContinuousLinearMap.recipSingularCount_of_pos`, `ContinuousLinearMap.recipSingularCount_zero`, `ContinuousLinearMap.recipSingularCount_eq_zero_of_le_inv_norm`, `ContinuousLinearMap.singularValueCount_inv_ne_top_of_tendsto_singularValue`, `ContinuousLinearMap.singularValueCount_inv_ne_top_of_isCompactOperator`, `ContinuousLinearMap.integrableOn_recipSingularCount_div`, `ContinuousLinearMap.integrableOn_recipSingularCount_div_sq`, `ContinuousLinearMap.tsum_log_one_add_mul_singularValue_le_integral`, `ContinuousLinearMap.norm_fredholmDet_neg_smul_le_exp_integral`: reciprocal singular-value counting function, integrability on $(0, r]$ and $(r, \infty)$, and Carleman's counting-function integral upper bound.
- `ContinuousLinearMap.pow_memSchatten_div_of_memSchatten`, `ContinuousLinearMap.pow_mem_traceClass_of_memSchatten`: Schatten power containment $B \in \mathcal{S}_{m+1} \implies B^{m+1} \in \mathcal{S}_1$.
- `ContinuousLinearMap.exists_traceClass_diagonal_carleman_witness`, `ContinuousLinearMap.exists_nonTraceClass_schattenTwo_carleman_totalization_witness`: infinite-rank `ℓ²(ℕ, ℂ)` non-vacuity and sharpness/totalization witnesses.

**Literature-linked results**

- *theorem, close match* — Develops reciprocal singular-value counting functions, integral log-singular-value bounds, and Schatten-power trace-class membership. (17 declarations; Simon 2010; Simon 1977)
- *theorem, exact match* — Establishes singular-value product bounds, Carleman-type resolvent norm estimates, complex entirety, and logarithmic derivative formulas for trace-class Fredholm determinants. (15 declarations; Simon 2010; Simon 1977; Gohberg, Goldberg & Kaashoek 1990)

**Sources**: [Gohberg, Goldberg & Krupnik 2000](https://doi.org/10.1007/978-3-0348-8401-3), *Traces and Determinants of Linear Operators*; [Defant & Floret 1993](https://doi.org/10.1016/s0304-0208(08)x7019-7), *Tensor Norms and Operator Ideals*; [Simon 2010](https://doi.org/10.1090/surv/120), *Trace Ideals and Their Applications*; [Simon 1977](https://doi.org/10.1016/0001-8708(77)90057-3), *Notes on infinite determinants of Hilbert space operators*; [Gohberg, Goldberg & Kaashoek 1990](https://doi.org/10.1007/978-3-0348-7509-7), *Classes of Linear Operators Vol. I*


### Carleman Regularized Determinant $\det_2(I + A)$ for Hilbert–Schmidt Operators

`PaperLib.Analysis.FredholmDeterminant.CarlemanDet2` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FredholmDeterminant/CarlemanDet2.lean) · 12 public theorems · 2 definitions · 1,104 lines

Flags: 1 formalization caveat

This module defines and develops the Carleman (second regularized) determinant $\det_2(I + A) = \det((I + A) e^{-A})$ for Hilbert–Schmidt endomorphisms $A : H \to_L H$ on a complete complex Hilbert space `H`, establishes the trace-class bridge identity $\det_2(I + A) = \det(I + A) e^{-\mathrm{tr}(A)}$, and proves the Hilbert–Schmidt Lipschitz perturbation bound and continuity theorem.

**Main declarations**

- `ContinuousLinearMap.carlemanRemainder`, `ContinuousLinearMap.carlemanRemainder_def`, `ContinuousLinearMap.carlemanRemainder_zero`, `ContinuousLinearMap.carlemanRemainder_nuclearENorm_lt_top`, `ContinuousLinearMap.carlemanRemainder_nuclearENorm_toReal_le`: the trace-class remainder $(1 + A) \circ_L \exp(-A) - 1$, its trace-class finiteness via quadratic factorization $(-1 + (1 + A) \circ_L \varphi_2(-A)) \circ_L A \circ_L A$, and nuclear-norm bound.
- `ContinuousLinearMap.carlemanDet`, `ContinuousLinearMap.carlemanDet_def`, `ContinuousLinearMap.carlemanDet_eq_fredholmDet_of_isHilbertSchmidt`, `ContinuousLinearMap.carlemanDet_of_not_isHilbertSchmidt`, `ContinuousLinearMap.carlemanDet_zero`: the Carleman determinant $\det_2(I + A)$, totalized to `0` outside `ContinuousLinearMap.IsHilbertSchmidt`.
- `ContinuousLinearMap.exists_finiteRank_tendsto_hilbertSchmidtNorm`: density of finite-rank operators in the Hilbert–Schmidt norm.
- `ContinuousLinearMap.carlemanDet_eq_fredholmDet_mul_exp`: bridge identity $\det_2(I + A) = \det(I + A) \exp(-\mathrm{tr}(A))$ for trace-class `A`.
- `ContinuousLinearMap.norm_carlemanDet_sub_le`, `ContinuousLinearMap.tendsto_carlemanDet_of_tendsto_hilbertSchmidtNorm`: Hilbert–Schmidt local Lipschitz perturbation estimate and convergence theorem.
- Finite-basis Galerkin matrix convergence, the sharp quadratic exponential bound $\|\det_2(I + A)\| \le \exp(\frac{1}{2}\|A\|_{\mathrm{HS}}^2)$, Carleman multiplicativity, invertibility, adjoint and unitary symmetries, and infinite-dimensional non-trace-class $\ell^2(\mathbb{N}, \mathbb{C})$ witnesses are established in `PaperLib.Analysis.FredholmDeterminant.CarlemanSpectral`.

**Literature-linked results**

- *theorem, exact match* — Constructs the Carleman regularized determinant for Hilbert-Schmidt operators via the trace-class exponential remainder and proves its trace-class relation and Hilbert-Schmidt Lipschitz continuity. (12 declarations; Simon 2010; Simon 1977; Gohberg, Goldberg & Krupnik 2000; Smithies 1941)

**Sources**: [Gohberg, Goldberg & Kaashoek 1990](https://doi.org/10.1007/978-3-0348-7509-7), *Classes of Linear Operators Vol. I*; [Defant & Floret 1993](https://doi.org/10.1016/s0304-0208(08)x7019-7), *Tensor Norms and Operator Ideals*; [Simon 2010](https://doi.org/10.1090/surv/120), *Trace Ideals and Their Applications*; [Simon 1977](https://doi.org/10.1016/0001-8708(77)90057-3), *Notes on infinite determinants of Hilbert space operators*; [Gohberg, Goldberg & Krupnik 2000](https://doi.org/10.1007/978-3-0348-8401-3), *Traces and Determinants of Linear Operators*; [Smithies 1941](https://doi.org/10.1215/s0012-7094-41-00805-0), *The Fredholm theory of integral equations*


### Spectral, Multiplicative, and Symmetry Theory of the Carleman Determinant

`PaperLib.Analysis.FredholmDeterminant.CarlemanSpectral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FredholmDeterminant/CarlemanSpectral.lean) · 8 public theorems · 0 definitions · 885 lines

This module develops finite-basis Galerkin matrix convergence, the sharp quadratic exponential bound $\|\det_2(I + A)\| \le \exp(\frac{1}{2}\|A\|_{\mathrm{HS}}^2)$, the Carleman multiplicativity formula, the invertibility criterion `IsUnit (1 + A) ↔ A.carlemanDet ≠ 0`, adjoint and unitary symmetries, and infinite-dimensional non-trace-class $\ell^2(\mathbb{N}, \mathbb{C})$ witnesses for `ContinuousLinearMap.carlemanDet`.

**Main declarations**

- `ContinuousLinearMap.tendsto_carlemanDet_matrix_hilbertBasis`: finite-basis Galerkin matrix convergence $(I + M_S) \exp(-\mathrm{tr}(M_S)) \to \det_2(I + A)$ along `Finset ι`.
- `ContinuousLinearMap.norm_carlemanDet_le_exp`: sharp quadratic exponential bound $\|\det_2(I + A)\| \le \exp(\frac{1}{2}\|A\|_{\mathrm{HS}}^2)$.
- `ContinuousLinearMap.carlemanDet_mul_formula`: Carleman multiplicativity $\det_2((I + A)(I + B)) = \det_2(I + A) \det_2(I + B) \exp(-\mathrm{tr}(AB))$ for Hilbert–Schmidt `A, B`.
- `ContinuousLinearMap.isUnit_one_add_iff_carlemanDet_ne_zero`, `ContinuousLinearMap.carlemanDet_adjoint`, `ContinuousLinearMap.carlemanDet_conj_linearIsometryEquiv`: invertibility criterion, adjoint conjugation, and unitary invariance.
- `ContinuousLinearMap.exists_infiniteRank_isHilbertSchmidt_not_traceClass_carlemanDet_pos`, `ContinuousLinearMap.exists_infiniteRank_isHilbertSchmidt_carlemanDet_eq_zero`: non-vacuity and sharpness witnesses on $\ell^2(\mathbb{N}, \mathbb{C})$ demonstrating that `carlemanDet` strictly extends `fredholmDet` to non-trace-class Hilbert–Schmidt operators.

**Literature-linked results**

- *theorem, exact match* — Establishes Galerkin matrix-determinant approximation, Carleman's exponential Hilbert-Schmidt norm bound, regularized multiplicativity, the invertibility criterion, and unitary/adjoint symmetries for the Carleman determinant. (8 declarations; Simon 2010; Simon 1977; Gohberg, Goldberg & Krupnik 2000)

**Sources**: [Gohberg, Goldberg & Kaashoek 1990](https://doi.org/10.1007/978-3-0348-7509-7), *Classes of Linear Operators Vol. I*; [Defant & Floret 1993](https://doi.org/10.1016/s0304-0208(08)x7019-7), *Tensor Norms and Operator Ideals*; [Simon 2010](https://doi.org/10.1090/surv/120), *Trace Ideals and Their Applications*; [Simon 1977](https://doi.org/10.1016/0001-8708(77)90057-3), *Notes on infinite determinants of Hilbert space operators*; [Gohberg, Goldberg & Krupnik 2000](https://doi.org/10.1007/978-3-0348-8401-3), *Traces and Determinants of Linear Operators*


### Algebraic Laws, Conjugation Transfer, and Invertibility for Embedded Fredholm Determinants

`PaperLib.Analysis.FredholmDeterminant.EmbeddedInvertibility` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FredholmDeterminant/EmbeddedInvertibility.lean) · 35 public theorems · 18 definitions · 966 lines

This module establishes the algebraic and spectral theory of the extended trace `D.trace` and Fredholm determinant `D.det` on an approximable continuously embedded subalgebra `D` of bounded linear operators on a complex Banach space `B` (following Gohberg–Goldberg–Krupnik, *Traces and Determinants of Linear Operators*, Birkhäuser 2000, Ch. II): linearity, cyclicity, multiplicativity, Sylvester's identity, the open-unit-ball exponential-trace series, conjugation transfer along `e : B₁ ≃L[ℂ] B₂`, the Fredholm invertibility criterion `IsUnit (1 + A.op) ↔ D.det A ≠ 0 ↔ LinearMap.ker (1 + A.op) = ⊥`, and an infinite-dimensional $\ell^1(\mathbb{N})$-diagonal example on `lp (fun _ : ℕ ↦ ℂ) 2`.

**Public declarations** (extracted from source; the module docstring lists none)

`trace_zero`, `trace_add`, `trace_smul`, `trace_neg`, `trace_sub`, `norm_trace_le`, `traceCLM`, `traceCLM_apply`, `trace_mul_comm`, `det_zero`, `det_mul_formula`, `det_mul_comm`, `det_eq_exp_tsum_trace`, `det_ne_zero_of_norm_lt_one`, `mapConj`, `mapConjEquiv`, `op_mapConjEquiv`, `op_mapConjEquiv_symm`, `mapConjEquiv_mul`, `mapConjEquiv_mem_finiteRankSet_iff`, `isApproximable_mapConj`, `hasBoundedFiniteRankTrace_mapConj`, `hasContinuousDetExtension_mapConj`, `trace_mapConjEquiv`, `det_mapConjEquiv`, `isUnit_one_add_iff_det_ne_zero_of_hasBoundedFiniteRankTrace`, `isUnit_one_add_iff_det_ne_zero`, `isUnit_one_add_iff_ker_eq_bot`, `det_eq_zero_iff_exists_ker_ne_zero`, `l1DiagOp`, `l1DiagOp_apply`, `l1DiagSubalgebra`, `l1DiagElem`, `op_l1DiagElem`, `norm_l1DiagElem`, `isApproximable_l1DiagSubalgebra`, `hasBoundedFiniteRankTrace_l1DiagSubalgebra`, `trace_l1DiagElem`, `tendsto_prod_l1DiagElem_det`, `l1DiagPosSeq` …

**Literature-linked results**

- *theorem, close match* — Constructs the embedded Banach subalgebra of l1 diagonal operators and verifies trace linearity, infinite-product determinant convergence, and invertibility witnesses. (9 declarations; Gohberg, Goldberg & Krupnik 2000; Grothendieck 1956)
- *theorem, exact match* — Proves trace linearity and traciality, determinant multiplicativity, exponential trace series, similarity transfer, and the Fredholm invertibility criterion for continuously embedded approximable operator subalgebras. (26 declarations; Gohberg, Goldberg & Krupnik 2000; Grothendieck 1956)

**Sources**: [Simon 2010](https://doi.org/10.1090/surv/120), *Trace Ideals and Their Applications*; [Defant & Floret 1993](https://doi.org/10.1016/s0304-0208(08)x7019-7), *Tensor Norms and Operator Ideals*; [Gohberg, Goldberg & Krupnik 2000](https://doi.org/10.1007/978-3-0348-8401-3), *Traces and Determinants of Linear Operators*; [Grothendieck 1956](https://doi.org/10.24033/bsmf.1476), *La théorie de Fredholm*


### Continuously Embedded Approximable Subalgebras and Fredholm Determinant Extensions

`PaperLib.Analysis.FredholmDeterminant.EmbeddedSubalgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FredholmDeterminant/EmbeddedSubalgebra.lean) · 61 public theorems · 12 definitions · 894 lines

Flags: 2 formalization caveats

This module formalizes continuously embedded (not necessarily unital, not necessarily complete) subalgebras of bounded linear operators on a complex normed or Banach space `B`, proves the Gohberg–Goldberg–Krupnik extension equivalence theorem characterizing continuous extendability of `F ↦ finiteRankDet F` by boundedness of `F ↦ finiteRankTrace F`, and constructs the unique continuous extensions `trace` and `det` on approximable embedded subalgebras under standard Lean axioms (following Gohberg–Goldberg–Krupnik, *Traces and Determinants of Linear Operators*, Birkhäuser 2000, Ch. II).

**Main declarations**

- `ContinuousLinearMap.EmbeddedSubalgebra`, `ContinuousLinearMap.EmbeddedSubalgebra.Elem`, `ContinuousLinearMap.EmbeddedSubalgebra.powSucc`: continuously embedded subalgebra carrier, dedicated element wrapper with `NonUnitalNormedRing`/`NormedSpace ℂ`, bounded inclusion `Elem.op` / `opCLM`, and positive powers `powSucc`.
- `ContinuousLinearMap.EmbeddedSubalgebra.finiteRankSet`, `ContinuousLinearMap.EmbeddedSubalgebra.IsApproximable`, `ContinuousLinearMap.EmbeddedSubalgebra.HasContinuousDetExtension`, `ContinuousLinearMap.EmbeddedSubalgebra.HasBoundedFiniteRankTrace`: finite-rank subset, approximability, continuous determinant extension, and bounded finite-rank trace predicates.
- `ContinuousLinearMap.EmbeddedSubalgebra.hasContinuousDetExtension_iff_hasBoundedFiniteRankTrace`: the Gohberg–Goldberg–Krupnik extension equivalence theorem.
- `ContinuousLinearMap.EmbeddedSubalgebra.trace`, `ContinuousLinearMap.EmbeddedSubalgebra.det`: canonical continuous extensions of `finiteRankTrace` and `finiteRankDet` to `D.Elem`, with continuity, agreement on `finiteRankSet`, uniqueness, and sequential limit characterizations.

**Literature-linked results**

- *theorem, exact match* — Characterizes continuous determinant extensions from finite-rank operators to embedded Banach subalgebras by boundedness of the finite-rank trace functional. (21 declarations; Gohberg, Goldberg & Krupnik 2000; Grothendieck 1956)
- *theorem, close match* — Formalizes continuously embedded non-unital Banach operator subalgebras, carrier normed-algebra instances, operator-power bounds, and finite-rank ideal subsets. (42 declarations; Gohberg, Goldberg & Krupnik 2000; Gohberg, Goldberg & Kaashoek 1990)

**Sources**: [Simon 2010](https://doi.org/10.1090/surv/120), *Trace Ideals and Their Applications*; [Defant & Floret 1993](https://doi.org/10.1016/s0304-0208(08)x7019-7), *Tensor Norms and Operator Ideals*; [Gohberg, Goldberg & Krupnik 2000](https://doi.org/10.1007/978-3-0348-8401-3), *Traces and Determinants of Linear Operators*; [Grothendieck 1956](https://doi.org/10.24033/bsmf.1476), *La théorie de Fredholm*; [Gohberg, Goldberg & Kaashoek 1990](https://doi.org/10.1007/978-3-0348-7509-7), *Classes of Linear Operators Vol. I*


### Hadamard Inequalities, Principal-Minor Series, and Second-Derivative Bounds

`PaperLib.Analysis.FredholmDeterminant.FiniteMinorSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FredholmDeterminant/FiniteMinorSeries.lean) · 35 public theorems · 2 definitions · 763 lines

Finite-dimensional determinant inequalities (`Matrix.norm_det_le_prod_col_norm`, `Matrix.norm_det_le_prod_row_norm`, `Matrix.norm_det_le_rpow_of_le`), principal-minor expansions, and second-derivative bounds for Fredholm determinant discretizations under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`norm_det_le_prod_col_norm`, `norm_det_le_prod_row_norm`, `norm_det_le_rpow_of_le`, `det_one_add_smul_eq_sum_powerset`, `det_one_add_smul_eq_sum_range`, `det_one_add_smul_eq_tsum`, `det_one_add_smul_mul_col_eq_sum_range`, `det_one_add_smul_mul_col_eq_tsum`, `det_of_sum_row_eq`, `det_of_sum_col_eq`, `hasDerivAt_det_col`, `hasDerivAt_det_updateRow`, `hasDerivAt_det_updateCol`, `hasDerivAt_det_of_updateRowCol`, `updateKernelRowColDeriv`, `updateKernelRowColDeriv_def`, `updateKernelRowColSecondDeriv`, `updateKernelRowColSecondDeriv_def`, `continuousOn_updateKernelRowColDeriv`, `hasDerivAt_det_updateKernelRowCol`, `hasDerivAt_updateKernelRowColDeriv`, `norm_updateKernelRowColSecondDeriv_le`, `continuousOn_det_updateKernel`, `hasDerivAt_det_updateKernel`, `hasDerivAt_second_det_updateKernel`, `norm_det_updateKernel_secondDeriv_le`, `continuousOn_det_bivarUpdateX`, `hasDerivAt_det_bivarUpdateX`, `hasDerivAt_second_det_bivarUpdateX`, `norm_det_bivarUpdateX_secondDeriv_le`, `continuousOn_det_bivarUpdateS`, `continuousOn_det_bivarUpdateS_deriv`, `hasDerivAt_det_bivarUpdateS`, `hasDerivAt_second_det_bivarUpdateS`, `norm_det_bivarUpdateS_secondDeriv_le`, `norm_det_le_rpow_of_le_hadamard_two`, `det_one_add_smul_fin_two`

**Literature-linked results**

- *theorem, exact match* — Proves Hadamard row and column determinant bounds and finite principal-minor power-series expansions for identity-plus-matrix determinants. (12 declarations; Fredholm 1903; Bornemann 2010)
- *theorem, close match* — Establishes multilinear Fréchet and first- and second-order directional derivative formulas and Hadamard bounds for parameterized kernel-matrix determinants. (23 declarations; Bornemann 2010; Fredholm 1903; Grothendieck 1956)

**Sources**: [Simon 2010](https://doi.org/10.1090/surv/120), *Trace Ideals and Their Applications*; [Gohberg, Goldberg & Krupnik 2000](https://doi.org/10.1007/978-3-0348-8401-3), *Traces and Determinants of Linear Operators*; [Fredholm 1903](https://doi.org/10.1007/bf02421317), *Sur une classe d'équations fonctionnelles*; [Bornemann 2010](https://doi.org/10.1090/s0025-5718-09-02280-7), *On the numerical evaluation of Fredholm determinants*; [Grothendieck 1956](https://doi.org/10.24033/bsmf.1476), *La théorie de Fredholm*


### Finite-Rank Trace and Determinant Theory on Complex Banach Spaces

`PaperLib.Analysis.FredholmDeterminant.FiniteRank` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FredholmDeterminant/FiniteRank.lean) · 26 public theorems · 2 definitions · 892 lines

Flags: 2 formalization caveats

This module develops the algebraic trace and determinant theory for bounded finite-rank linear operators on a complex normed or Banach space `B` under standard Lean axioms (following Gohberg–Goldberg–Krupnik, *Traces and Determinants of Linear Operators*, Birkhäuser 2000, Ch. I).

**Main declarations**

- `ContinuousLinearMap.range_le_of_isCompl_ker`, `ContinuousLinearMap.exists_isTopCompl_invariant_ker_of_hasFiniteRange`: topological direct-sum decomposition `B = M ⊕ N` for a bounded finite-rank operator on a complex Banach space.
- `ContinuousLinearMap.finiteRankTrace`, `ContinuousLinearMap.finiteRankTrace_def`, `ContinuousLinearMap.finiteRankDet`, `ContinuousLinearMap.finiteRankDet_def`: canonical trace $\mathrm{tr}(F)$ and determinant $\det(I + F)$ for bounded finite-rank operators (totalized to `0` off finite-rank operators).
- `ContinuousLinearMap.finiteRankTrace_eq_trace_restrict`, `ContinuousLinearMap.finiteRankDet_eq_det_restrict`, `ContinuousLinearMap.finiteRankTrace_eq_trace_of_isCompl`, `ContinuousLinearMap.finiteRankDet_eq_det_of_isCompl`: independence of the invariant finite-dimensional subspace and direct-sum decomposition.
- `ContinuousLinearMap.finiteRankTrace_eq_sum_charpoly_roots`, `ContinuousLinearMap.finiteRankTrace_pow_eq_sum_charpoly_roots_pow`, `ContinuousLinearMap.finiteRankDet_eq_prod_one_add_charpoly_roots`: eigenvalue-root formulas counted with algebraic multiplicity via `LinearMap.charpoly`.
- `ContinuousLinearMap.isUnit_one_add_iff_finiteRankDet_ne_zero`: Fredholm invertibility criterion `IsUnit (1 + F) ↔ finiteRankDet F ≠ 0`.
- `ContinuousLinearMap.finiteRankTrace_zero`, `ContinuousLinearMap.finiteRankTrace_add`, `ContinuousLinearMap.finiteRankTrace_smul`, `ContinuousLinearMap.finiteRankTrace_neg`, `ContinuousLinearMap.finiteRankTrace_sub`, `ContinuousLinearMap.finiteRankTrace_mul_comm`, `ContinuousLinearMap.finiteRankDet_zero`, `ContinuousLinearMap.finiteRankDet_mul_formula`, `ContinuousLinearMap.finiteRankDet_mul_comm`, `ContinuousLinearMap.finiteRankTrace_conj`, `ContinuousLinearMap.finiteRankDet_conj`, `ContinuousLinearMap.finiteRankTrace_smulRight`, `ContinuousLinearMap.finiteRankDet_smulRight`, `ContinuousLinearMap.finiteRankTrace_sum_smulRight`: algebraic, conjugation, and rank-one identities.

**Literature-linked results**

- *theorem, exact match* — Develops invariant finite-dimensional direct-sum decompositions and canonical subspace-independent finite-rank traces and determinants on complex Banach spaces, proving characteristic-root, multiplicativity, Sylvester, and rank-one formulas. (26 declarations; Gohberg, Goldberg & Krupnik 2000; Grothendieck 1956)

**Sources**: [Simon 2010](https://doi.org/10.1090/surv/120), *Trace Ideals and Their Applications*; [Gohberg, Goldberg & Kaashoek 1990](https://doi.org/10.1007/978-3-0348-7509-7), *Classes of Linear Operators Vol. I*; [Gohberg, Goldberg & Krupnik 2000](https://doi.org/10.1007/978-3-0348-8401-3), *Traces and Determinants of Linear Operators*; [Grothendieck 1956](https://doi.org/10.24033/bsmf.1476), *La théorie de Fredholm*


### Analytic Properties, Exponential Trace Series, and Polynomial Resolvent for Finite-Rank Operators

`PaperLib.Analysis.FredholmDeterminant.FiniteRankAnalytic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FredholmDeterminant/FiniteRankAnalytic.lean) · 6 public theorems · 0 definitions · 489 lines

This module establishes the holomorphic, spectral, exponential-trace, and Cayley–Hamilton resolvent properties of `ContinuousLinearMap.finiteRankDet` and `ContinuousLinearMap.finiteRankTrace` on a complex normed space `B` (following Gohberg–Goldberg–Krupnik, *Traces and Determinants of Linear Operators*, Birkhäuser 2000, Ch. I–II).

**Main declarations**

- `ContinuousLinearMap.exists_poly_eq_finiteRankDet_smul`: polynomial representation of `z ↦ finiteRankDet (z • F)` with derivative at `0` equal to `finiteRankTrace F`.
- `ContinuousLinearMap.differentiable_finiteRankDet_smul`: entireness of `z ↦ finiteRankDet (z • F)` for bounded finite-rank `F`.
- `ContinuousLinearMap.hasDerivAt_finiteRankDet_smul_zero`: derivative formula `d/dz|_{z=0} finiteRankDet (z • F) = finiteRankTrace F`.
- `ContinuousLinearMap.norm_root_charpoly_le_of_pow_opNorm_le`: spectral-radius bound for roots of `(F|_M).charpoly` from power operator-norm growth `‖F ^ k‖ ≤ C * r ^ k`.
- `ContinuousLinearMap.finiteRankDet_smul_eq_exp_tsum_trace`: Plemelj–Smithies exponential trace-power series expansion on `‖z‖ * r < 1`.
- `ContinuousLinearMap.exists_poly_resolvent_of_hasFiniteRange`: explicit polynomial resolvent formula `(1 + z • F)⁻¹ = 1 + K(z)` via Cayley–Hamilton on `range F`.

**Literature-linked results**

- *theorem, exact match* — Proves entire holomorphy, derivative at zero, spectral-radius root bounds, exponential trace power-series expansion, and Cayley-Hamilton polynomial resolvents for finite-rank determinants. (5 declarations; Gohberg, Goldberg & Krupnik 2000; Smithies 1941)

**Sources**: [Simon 2010](https://doi.org/10.1090/surv/120), *Trace Ideals and Their Applications*; [Gohberg, Goldberg & Kaashoek 1990](https://doi.org/10.1007/978-3-0348-7509-7), *Classes of Linear Operators Vol. I*; [Gohberg, Goldberg & Krupnik 2000](https://doi.org/10.1007/978-3-0348-8401-3), *Traces and Determinants of Linear Operators*; [Smithies 1941](https://doi.org/10.1215/s0012-7094-41-00805-0), *The Fredholm theory of integral equations*


### Fredholm Kernel Series Expansion, Positive Log-Determinant, and Nyström Comparison

`PaperLib.Analysis.FredholmDeterminant.KernelSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FredholmDeterminant/KernelSeries.lean) · 14 public theorems · 8 definitions · 1,317 lines

This file develops the Fredholm (1903) determinant series expansion for trace-class integral operators on finite measure spaces `(X, μ)`, Bornemann's (2010) Nyström determinant comparison formula, positive trace-class log-determinant formulas, and a mean-value Lipschitz bound for `Real.log`.

**Public declarations** (extracted from source; the module docstring lists none)

`re_fredholmDet_smul_ge_one_add_trace`, `log_re_fredholmDet_eq_tsum_log`, `abs_log_sub_log_le_div_min`, `cycleIntegral`, `cycleIntegral_def`, `cycleIntegral_zero`, `cycleIntegral_one`, `cycleIntegral_succ_succ`, `operatorTrace_pow_hilbertSchmidtIntegralCLM`, `operatorTrace_comp_adjoint_hilbertSchmidtIntegralCLM`, `operatorTrace_comp_adjoint_eq_integral_diag`, `kernelDetIntegral`, `kernelDetIntegral_def`, `kernelDetIntegral_zero`, `fredholmDet_hilbertSchmidtIntegralCLM_eq_tsum`, `fredholmDet_sub_nystromDet_eq_tsum`

**Literature-linked results**

- *theorem, exact match* — Establishes cycle-integral trace formulas, Fredholm's kernel determinant series for trace-class Hilbert-Schmidt integral operators, positive log-determinant series, and Bornemann's Nyström determinant error expansion. (14 declarations; Fredholm 1903; Bornemann 2010; Simon 1977)

**Sources**: [Simon 2010](https://doi.org/10.1090/surv/120), *Trace Ideals and Their Applications*; [Gohberg, Goldberg & Krupnik 2000](https://doi.org/10.1007/978-3-0348-8401-3), *Traces and Determinants of Linear Operators*; [Fredholm 1903](https://doi.org/10.1007/bf02421317), *Sur une classe d'équations fonctionnelles*; [Bornemann 2010](https://doi.org/10.1090/s0025-5718-09-02280-7), *On the numerical evaluation of Fredholm determinants*; [Simon 1977](https://doi.org/10.1016/0001-8708(77)90057-3), *Notes on infinite determinants of Hilbert space operators*


### Hadamard Factorization, Lidskii's Trace Theorem, and Hilbert–Schmidt Weierstrass Products

`PaperLib.Analysis.FredholmDeterminant.Lidskii` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FredholmDeterminant/Lidskii.lean) · 12 public theorems · 0 definitions · 1,323 lines

This module establishes the infinite-product factorizations and trace formulas for trace-class and Hilbert–Schmidt operators on complete complex Hilbert spaces:

1. **Trace-class Hadamard infinite-product factorization and Lidskii's trace theorem**: singular-value product bound, minimal exponential type, genus-0 canonical spectral product, Borel–Carathéodory elimination of the exponential factor, `fredholmDet_smul_eq_tprod`, `operatorTrace_eq_tsum_algMult`, `operatorTrace_pow_eq_tsum_algMult`, and a concrete non-normal witness on `EuclideanSpace ℂ (Fin 2)`.
2. **Hilbert–Schmidt Weierstrass infinite-product factorization, zero order, and block multiplicativity for `fredholmDet₂`**: locally uniform convergence of `∏' μ, ((1 - z * μ) * exp(z * μ)) ^ A.algMult μ` on `ℂ`, global Weierstrass product formulas `fredholmDet₂_neg_smul_eq_tprod` and `fredholmDet₂_smul_eq_tprod`, analytic zero-order identification `analyticOrderNatAt_fredholmDet₂_neg_smul` and `analyticOrderNatAt_fredholmDet₂_smul`, and orthogonal block-triangular multiplicativity `fredholmDet₂_eq_mul_of_invariant`.

**Main declarations**

- `ContinuousLinearMap.norm_fredholmDet_smul_le_tprod`, `ContinuousLinearMap.exists_norm_fredholmDet_smul_le_exp`, `ContinuousLinearMap.fredholmDet_smul_eq_tprod`, `ContinuousLinearMap.operatorTrace_eq_tsum_algMult`, `ContinuousLinearMap.operatorTrace_pow_eq_tsum_algMult`, `ContinuousLinearMap.exists_nonnormal_lidskii_witness`.
- `ContinuousLinearMap.multipliableLocallyUniformlyOn_weierstrassFactor_algMult`, `ContinuousLinearMap.fredholmDet₂_neg_smul_eq_tprod`, `ContinuousLinearMap.fredholmDet₂_smul_eq_tprod`, `ContinuousLinearMap.analyticOrderNatAt_fredholmDet₂_neg_smul`, `ContinuousLinearMap.analyticOrderNatAt_fredholmDet₂_smul`, `ContinuousLinearMap.fredholmDet₂_eq_mul_of_invariant`.

**Literature-linked results**

- *theorem, exact match* — Proves genus-zero Hadamard infinite-product factorization and Lidskii's eigenvalue trace theorem for trace-class operators together with Weierstrass infinite-product factorization and zero-order identification for regularized Hilbert-Schmidt determinants. (12 declarations; Simon 2010; Simon 1977; Gohberg, Goldberg & Krupnik 2000)

**Sources**: [Gohberg, Goldberg & Kaashoek 1990](https://doi.org/10.1007/978-3-0348-7509-7), *Classes of Linear Operators Vol. I*; [Defant & Floret 1993](https://doi.org/10.1016/s0304-0208(08)x7019-7), *Tensor Norms and Operator Ideals*; [Simon 2010](https://doi.org/10.1090/surv/120), *Trace Ideals and Their Applications*; [Simon 1977](https://doi.org/10.1016/0001-8708(77)90057-3), *Notes on infinite determinants of Hilbert space operators*; [Gohberg, Goldberg & Krupnik 2000](https://doi.org/10.1007/978-3-0348-8401-3), *Traces and Determinants of Linear Operators*


### Soumik Pal's Permanent Conjecture and the McCullagh–Pal Fredholm Determinant

`PaperLib.Analysis.FredholmDeterminant.PalPermanentConjecture` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FredholmDeterminant/PalPermanentConjecture.lean) · 67 public theorems · 13 definitions · 882 lines

Flags: 2 formalization caveats · states conjecture(s)

This module formalizes the analytic carriers, unconditional operator-theoretic foundations, and canonical open-conjecture statement for Soumik Pal's sharp second-order permanent asymptotics of sampled exponential kernel matrices on $[0, 1]^2$, building on Sumit Mukherjee's entropic large deviation theory on permutation groups and Peter McCullagh's trace-class Fredholm determinant approximation for doubly stochastic matrices. All declarations in this module are proved under standard Lean axioms.

**Main declarations**

- `Matrix.palSampleMatrix`, `Matrix.permanent_palSampleMatrix_pos`, `Matrix.permanent_palSampleMatrix_zero`: sampled exponential kernel matrices and permanents.
- `Matrix.IsPalAdmissibleCost`, `Matrix.isPalAdmissibleCost_zero`, `Matrix.isPalAdmissibleCost_sq_sub`, `Matrix.not_isPalAdmissibleCost_const_one`, `Matrix.not_isPalAdmissibleCost_sub`, `Matrix.not_isPalAdmissibleCost_add_mul_sq_sub`: Pal's $C^2$ symmetric diagonal-vanishing reflection-invariant cost class, witnesses, and benchmarks.
- `Matrix.IsUnitSquareSchrodingerPotentials`, `Matrix.unitSquareSchrodingerDensity`, `Matrix.palRateLambda`, `Matrix.IsUnitSquareSchrodingerPotentials.exists_shift_eq_on`, `Matrix.IsUnitSquareSchrodingerPotentials.add_eq_on`, `Matrix.IsUnitSquareSchrodingerPotentials.density_eq_on`, `Matrix.IsUnitSquareSchrodingerPotentials.palRateLambda_eq`: uniform-marginal Schrödinger bridge potentials on $[0, 1]^2$ and uniqueness up to constant shift.
- `Matrix.unitIccConstOne`, `Matrix.palAveragingCLM`, `Matrix.palKernelL2`, `Matrix.palIntegralCLM`, `Matrix.palFredholmDet`, `Matrix.nuclearENorm_palAveragingCLM_sub_adjoint_comp_lt_top`, `Matrix.ofReal_palFredholmDet`, `Matrix.IsUnitSquareSchrodingerPotentials.palFredholmDet_eq`, `Matrix.palFredholmDet_zero`: $L^2([0, 1], \mathbb{C})$ operators, trace-class/reality properties, and zero-cost evaluation.
- `Matrix.PalPermanentConjectureFor`, `Matrix.PalPermanentConjecture`, `Matrix.tendsto_palSampleMatrix_zero_asymptotics`, `Matrix.palPermanentConjectureFor_zero`, `Matrix.exists_not_palPermanentConjectureFor_of_drop_contDiffOn`, `Matrix.PalPermanentConjecture.tendsto_log_sub_mul_rate`, `Matrix.PalPermanentConjecture.tendsto_log_div_n`: Pal's conjecture, zero-cost verification, $C^2$ regularity sharpness counterexample, and conditional recovery of Mukherjee's rate limit.

**Literature-linked results**

- *conjecture, close match* — Formalizes for an individual cost kernel Soumik Pal's open second-order permanent asymptotic conjecture refining Mukherjee's entropic rate via the McCullagh-Pal trace-class Fredholm determinant. (1 declaration; McCullagh 2014; Mukherjee 2016)
- *conjecture, close match* — Formalizes Soumik Pal's open permanent conjecture asserting McCullagh-type trace-class Fredholm-determinant second-order asymptotics across all admissible C2 symmetric cost kernels on the unit square. (1 declaration; McCullagh 2014; Mukherjee 2016)
- *theorem, close match* — Develops uniform-marginal entropic Schrödinger bridge potentials on the unit square, uniqueness up to additive shift, and invariance of Mukherjee's entropic rate functional. (17 declarations; Léonard 2012; Léonard 2014; Mukherjee 2016)
- *theorem, close match* — Constructs sampled exponential kernel matrices, admissible cost kernels, the trace-class McCullagh-Pal Fredholm determinant on L2([0, 1]), zero-cost permanent verification, regularity sharpness counterexamples, and conditional first-order rate consequences. (50 declarations; McCullagh 2014; Mukherjee 2016)

**Sources**: [Simon 2010](https://doi.org/10.1090/surv/120), *Trace Ideals and Their Applications*; [Gohberg, Goldberg & Krupnik 2000](https://doi.org/10.1007/978-3-0348-8401-3), *Traces and Determinants of Linear Operators*; [McCullagh 2014](https://doi.org/10.1080/00949655.2012.712122), *An asymptotic approximation for the permanent of a doubly stochastic matrix*; [Mukherjee 2016](https://doi.org/10.1214/15-aos1389), *Estimation in exponential families on permutations*; [Léonard 2012](https://doi.org/10.1016/j.jfa.2011.11.026), *From the Schrödinger problem to the Monge–Kantorovich problem*; [Léonard 2014](https://doi.org/10.3934/dcds.2014.34.1533), *A survey of the Schrödinger problem and some of its connections with optimal transport*


### Spectral, Perturbation, and Variational Theory of the Fredholm Determinant

`PaperLib.Analysis.FredholmDeterminant.Perturbation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FredholmDeterminant/Perturbation.lean) · 20 public theorems · 0 definitions · 1,435 lines

This module develops finite-basis Galerkin approximation, diagonal infinite products, the invertibility criterion, rank-one perturbations, Jacobi's variational derivative formula, positive-contraction bounds, and infinite-dimensional `ℓ²(ℕ, ℂ)` witnesses for `ContinuousLinearMap.fredholmDet`.

**Main declarations**

- `Submodule.instHasOrthogonalProjectionSpanImageFinset`: orthogonal-projection instance for the span of the image of a finite index set in an inner product space.
- `ContinuousLinearMap.fredholmDet_starProjection_comp_starProjection`, `ContinuousLinearMap.tendsto_nuclearENorm_starProjection_comp_starProjection_sub`, `ContinuousLinearMap.tendsto_det_one_add_matrix_hilbertBasis`, `ContinuousLinearMap.fredholmDet_eq_tprod_of_hilbertBasis_diagonal`: finite-basis orthogonal compression, matrix-determinant approximation along `Finset ι`, and infinite-product formula `∏' i, (1 + c i)` for diagonal trace-class operators.
- `ContinuousLinearMap.isUnit_one_add_iff_fredholmDet_ne_zero`, `ContinuousLinearMap.fredholmDet_add_rankOne`, `ContinuousLinearMap.fredholmDet_sub_rankOne`: the Fredholm determinant invertibility criterion `IsUnit (1 + A) ↔ A.fredholmDet ≠ 0` and rank-one perturbation formulas.
- `ContinuousLinearMap.norm_fredholmDet_smul_sub_one_add_mul_operatorTrace_le`, `ContinuousLinearMap.hasDerivAt_fredholmDet_smul_zero`, `ContinuousLinearMap.hasDerivAt_fredholmDet_of_tendsto_nuclearENorm`, `ContinuousLinearMap.hasDerivAt_fredholmDet_real_of_tendsto_nuclearENorm`, `ContinuousLinearMap.hasDerivAt_fredholmDet_neg_real_of_tendsto_nuclearENorm`: quadratic first-order trace remainder, derivative at `0`, and complex/real Jacobi variational formulas.
- `ContinuousLinearMap.im_fredholmDet_of_isSelfAdjoint`, `ContinuousLinearMap.fredholmDet_neg_eq_re_of_isPositive`, `ContinuousLinearMap.re_fredholmDet_neg_nonneg_of_isPositive`, `ContinuousLinearMap.re_fredholmDet_neg_le_one_of_isPositive`, `ContinuousLinearMap.re_fredholmDet_neg_pos_iff_isUnit_one_sub`, `ContinuousLinearMap.re_fredholmDet_neg_antitone_of_isPositive`: self-adjoint reality and positive-contraction bounds $\det(I - K) \in [0, 1]$ with Loewner-order antitonicity.
- `ContinuousLinearMap.exists_infiniteRank_traceClass_fredholmDet_ne_zero`, `ContinuousLinearMap.exists_infiniteRank_traceClass_not_isUnit_fredholmDet_eq_zero`: infinite-dimensional `ℓ²(ℕ, ℂ)` non-vacuity and sharpness witnesses.

**Literature-linked results**

- *theorem, exact match* — Establishes Hilbert-basis Galerkin determinant convergence, diagonal infinite products, the Fredholm determinant invertibility criterion, rank-one perturbation formulas, Jacobi's variational derivative formula, and positive-contraction bounds. (21 declarations; Simon 2010; Simon 1977; Gohberg, Goldberg & Krupnik 2000)

**Sources**: [Gohberg, Goldberg & Kaashoek 1990](https://doi.org/10.1007/978-3-0348-7509-7), *Classes of Linear Operators Vol. I*; [Defant & Floret 1993](https://doi.org/10.1016/s0304-0208(08)x7019-7), *Tensor Norms and Operator Ideals*; [Simon 2010](https://doi.org/10.1090/surv/120), *Trace Ideals and Their Applications*; [Simon 1977](https://doi.org/10.1016/0001-8708(77)90057-3), *Notes on infinite determinants of Hilbert space operators*; [Gohberg, Goldberg & Krupnik 2000](https://doi.org/10.1007/978-3-0348-8401-3), *Traces and Determinants of Linear Operators*


### Entire Holomorphy, Plemelj–Smithies Expansion, and Cauchy Bounds for `fredholmDet₂`

`PaperLib.Analysis.FredholmDeterminant.PlemeljSmithies` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FredholmDeterminant/PlemeljSmithies.lean) · 11 public theorems · 2 definitions · 928 lines

This module develops the complex-analytic theory of the regularized (Hilbert–Carleman) Fredholm determinant `ContinuousLinearMap.fredholmDet₂` on Hilbert–Schmidt operators `A : H →L[ℂ] H`:

1. Entire holomorphy of `z ↦ (z • A).fredholmDet₂` and `z ↦ ((-z) • A).fredholmDet₂` via uniform convergence of finite-rank approximations on compact subsets of $\mathbb{C}$.
2. The logarithmic derivative identity on the open disk `‖z‖ * ‖A‖ < 1`: `deriv (fun w ↦ ((-w) • A).fredholmDet₂) z` equals `((-z) • A).fredholmDet₂ * (-∑' p, (A ^ (p + 2)).operatorTrace * z ^ (p + 1))`.
3. The Plemelj–Smithies lower-Hessenberg determinant `ContinuousLinearMap.plemeljSmithiesDet`, its row/column recurrence `ContinuousLinearMap.plemeljSmithiesDet_recurrence`, and the entire Plemelj–Smithies Taylor series `ContinuousLinearMap.hasSum_fredholmDet₂_neg_smul`.
4. Carleman-Cauchy coefficient estimates `ContinuousLinearMap.norm_plemeljSmithiesDet_le` and explicit $m$-th derivative Taylor-tail bounds `ContinuousLinearMap.summable_iteratedDeriv_fredholmDet₂_tail_bound` and `ContinuousLinearMap.norm_iteratedDeriv_fredholmDet₂_sq_sub_sum_le`.

**Main declarations**

- `ContinuousLinearMap.differentiable_fredholmDet₂_smul`, `ContinuousLinearMap.differentiable_fredholmDet₂_neg_smul`, `ContinuousLinearMap.deriv_fredholmDet₂_neg_smul`: entire holomorphy and logarithmic derivative identity.
- `ContinuousLinearMap.plemeljSmithiesDet`, `ContinuousLinearMap.plemeljSmithiesDet_def`, `ContinuousLinearMap.plemeljSmithiesDet_zero`, `ContinuousLinearMap.plemeljSmithiesDet_one`, `ContinuousLinearMap.plemeljSmithiesDet_recurrence`, `ContinuousLinearMap.hasSum_fredholmDet₂_neg_smul`: Plemelj–Smithies Hessenberg determinants, recurrence, and global Taylor expansion.
- `ContinuousLinearMap.norm_plemeljSmithiesDet_le`, `ContinuousLinearMap.summable_iteratedDeriv_fredholmDet₂_tail_bound`, `ContinuousLinearMap.norm_iteratedDeriv_fredholmDet₂_sq_sub_sum_le`: Cauchy coefficient bounds and $m$-th derivative Taylor-tail estimates.

**Literature-linked results**

- *theorem, exact match* — Proves entire holomorphy, logarithmic-derivative trace series, the Plemelj-Smithies Hessenberg determinant expansion, and Carleman-Cauchy Taylor-tail bounds for the regularized Hilbert-Schmidt determinant. (11 declarations; Smithies 1941; Simon 2010; Gohberg, Goldberg & Krupnik 2000)

**Sources**: [Gohberg, Goldberg & Kaashoek 1990](https://doi.org/10.1007/978-3-0348-7509-7), *Classes of Linear Operators Vol. I*; [Defant & Floret 1993](https://doi.org/10.1016/s0304-0208(08)x7019-7), *Tensor Norms and Operator Ideals*; [Smithies 1941](https://doi.org/10.1215/s0012-7094-41-00805-0), *The Fredholm theory of integral equations*; [Simon 2010](https://doi.org/10.1090/surv/120), *Trace Ideals and Their Applications*; [Gohberg, Goldberg & Krupnik 2000](https://doi.org/10.1007/978-3-0348-8401-3), *Traces and Determinants of Linear Operators*


### Fredholm Determinant on Real Hilbert Spaces via Complexification

`PaperLib.Analysis.FredholmDeterminant.RealHilbert` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FredholmDeterminant/RealHilbert.lean) · 35 public theorems · 2 definitions · 725 lines

Flags: 1 formalization caveat

This module develops the canonical Fredholm determinant $\det_{\mathbb{R}}(I + A)$ for trace-class endomorphisms of a real Hilbert space `E` by passing to the $\ell^2$-norm Hilbert-space complexification `WithLp 2 (TauCeti.Complexification E)` and complexified bounded operators `ContinuousLinearMap.complexifyL2`.

**Main declarations**

- `HilbertBasis.orthonormal_toLp_ofReal`, `HilbertBasis.top_le_span_toLp_ofReal_closure`, `HilbertBasis.complexifyL2`, `HilbertBasis.complexifyL2_def`, `HilbertBasis.complexifyL2_apply`: complexification of a real Hilbert basis `b : HilbertBasis ι ℝ E` to `HilbertBasis ι ℂ (WithLp 2 (TauCeti.Complexification E))` via `i ↦ WithLp.toLp 2 (TauCeti.Complexification.ofReal (b i))`.
- `ContinuousLinearMap.complexifyL2_hilbertBasis_apply`, `ContinuousLinearMap.complexifyL2_hilbertBasis_apply_of_eq_smul`: evaluation and eigenvector preservation of `A.complexifyL2` on `b.complexifyL2`.
- `ContinuousLinearMap.hilbertSchmidtEnergy_complexifyL2`, `ContinuousLinearMap.hilbertSchmidtNorm_complexifyL2`, `ContinuousLinearMap.isHilbertSchmidt_complexifyL2_iff`, `ContinuousLinearMap.IsHilbertSchmidt.nuclearENorm_complexifyL2_comp_lt_top`, `ContinuousLinearMap.IsHilbertSchmidt.nuclearENorm_complexifyL2_sq_lt_top`, `ContinuousLinearMap.IsHilbertSchmidt.nuclearENorm_complexifyL2_neg_sq_lt_top`: preservation of Hilbert–Schmidt energy, norm, and class under `complexifyL2`, and trace-class nuclearity of products and squares of real Hilbert–Schmidt operators.
- `ContinuousLinearMap.realFredholmDet`, `ContinuousLinearMap.realFredholmDet_def`, `ContinuousLinearMap.realFredholmDet_of_nuclearENorm_eq_top`, `ContinuousLinearMap.im_fredholmDet_complexifyL2`, `ContinuousLinearMap.fredholmDet_complexifyL2`: the real Fredholm determinant `A.realFredholmDet = (A.complexifyL2.fredholmDet).re` and unconditional vanishing of the imaginary part `(A.complexifyL2.fredholmDet).im = 0` for all bounded real operators `A`.
- `ContinuousLinearMap.realFredholmDet_zero`, `ContinuousLinearMap.abs_realFredholmDet_le_exp`, `ContinuousLinearMap.abs_realFredholmDet_sub_le`, `ContinuousLinearMap.tendsto_realFredholmDet_of_tendsto_nuclearENorm`, `ContinuousLinearMap.realFredholmDet_adjoint`, `ContinuousLinearMap.realFredholmDet_mul_formula`, `ContinuousLinearMap.realFredholmDet_comp_comm_of_left`, `ContinuousLinearMap.realFredholmDet_comp_comm_of_right`, `ContinuousLinearMap.realFredholmDet_comp_comm_of_isHilbertSchmidt`, `ContinuousLinearMap.realFredholmDet_conj_linearIsometryEquiv`, `ContinuousLinearMap.isUnit_one_add_iff_realFredholmDet_ne_zero`: zero evaluation, Hadamard and Lipschitz bounds, trace-norm continuity, adjoint invariance, multiplicativity, rectangular Sylvester–Weinstein–Aronszajn identities, orthogonal invariance, and the invertibility criterion.
- `ContinuousLinearMap.realFredholmDet_eq_tprod_of_hilbertBasis_diagonal`, `ContinuousLinearMap.realFredholmDet_neg_sq_of_hilbertBasis_eigenvalues`, `ContinuousLinearMap.realFredholmDet_neg_sq_pos_and_le_one`, `ContinuousLinearMap.tprod_one_sub_sq_pos_of_hilbertBasis_eigenvalues`, `ContinuousLinearMap.realFredholmDet_neg_sq_le_one_sub_sq`, `ContinuousLinearMap.realFredholmDet_neg_sq_lt_one_of_ne_zero`: infinite-product formulas for diagonal real trace-class operators and `-(T ^ 2)` of diagonalizable Hilbert–Schmidt operators, together with strict positivity and upper bounds when `|lam i| < 1`.
- `ContinuousLinearMap.exists_infiniteRank_realFredholmDet_neg_sq_mem_Ioo`, `ContinuousLinearMap.exists_eigenvalue_one_realFredholmDet_neg_sq_eq_zero`: concrete infinite-rank and boundary-sharpness witnesses on `lp (fun _ : ℕ ↦ ℝ) 2`.

**Literature-linked results**

- *theorem, close match* — Constructs the real-valued Fredholm determinant for trace-class operators on real Hilbert spaces via l2 Hilbert-space complexification and establishes Hilbert-Schmidt norm preservation, multiplicativity, invertibility, and negative-square positivity bounds. (35 declarations; Simon 2010; Gohberg, Goldberg & Krupnik 2000)

**Sources**: [Gohberg, Goldberg & Kaashoek 1990](https://doi.org/10.1007/978-3-0348-7509-7), *Classes of Linear Operators Vol. I*; [Defant & Floret 1993](https://doi.org/10.1016/s0304-0208(08)x7019-7), *Tensor Norms and Operator Ideals*; [Simon 2010](https://doi.org/10.1090/surv/120), *Trace Ideals and Their Applications*; [Gohberg, Goldberg & Krupnik 2000](https://doi.org/10.1007/978-3-0348-8401-3), *Traces and Determinants of Linear Operators*


### Regularized (Hilbert–Carleman) Fredholm Determinant: Construction, Symmetries, and Estimates

`PaperLib.Analysis.FredholmDeterminant.Regularized` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FredholmDeterminant/Regularized.lean) · 27 public theorems · 3 definitions · 1,233 lines

Flags: 1 formalization caveat

This module constructs and develops the regularized (Hilbert–Carleman) Fredholm determinant $\det_2(I + A) = \det((I + A) e^{-A})$ for Hilbert–Schmidt operators `A : H →L[ℂ] H` on a complete complex Hilbert space `H`.

**Main declarations**

- `ContinuousLinearMap.regRemainderTwo`, `ContinuousLinearMap.regRemainderTwo_def`, `ContinuousLinearMap.regRemainderTwo_zero`, `ContinuousLinearMap.one_add_regRemainderTwo`, `ContinuousLinearMap.isUnit_one_add_regRemainderTwo_iff`, `ContinuousLinearMap.IsHilbertSchmidt.nuclearENorm_regRemainderTwo_lt_top`, `ContinuousLinearMap.IsHilbertSchmidt.nuclearENorm_regRemainderTwo_toReal_le`, `ContinuousLinearMap.nuclearENorm_pow_sub_pow_le`, `ContinuousLinearMap.tendsto_nuclearENorm_regRemainderTwo_of_tendsto_hilbertSchmidt`: the trace-class analytic remainder $R_2(A) = (1 + A)\exp(-A) - 1$, its quadratic factorization, trace-norm bound, and Hilbert–Schmidt-to-trace-norm continuity.
- `ContinuousLinearMap.fredholmDet₂`, `ContinuousLinearMap.fredholmDet₂_def`, `ContinuousLinearMap.fredholmDet₂_of_isHilbertSchmidt`, `ContinuousLinearMap.fredholmDet₂_of_not_isHilbertSchmidt`, `ContinuousLinearMap.fredholmDet₂_zero`, `ContinuousLinearMap.fredholmDet₂_eq_det_restrict_mul_exp_neg_trace`, `ContinuousLinearMap.fredholmDet₂_eq_fredholmDet_mul_exp_neg_trace`: definition of $\det_2(I + A)$ and its finite-rank and trace-class formulas.
- `ContinuousLinearMap.isUnit_one_add_iff_fredholmDet₂_ne_zero`, `ContinuousLinearMap.fredholmDet₂_neg_smul_eq_zero_iff`: invertibility criterion and spectral characterization of zeros.
- `ContinuousLinearMap.exists_finiteRank_tendsto_hilbertSchmidt`, `ContinuousLinearMap.tendsto_fredholmDet₂_of_tendsto_hilbertSchmidt`, `ContinuousLinearMap.tendstoUniformlyOn_fredholmDet₂_neg_smul_of_tendsto_hilbertSchmidt`: finite-rank density in the Hilbert–Schmidt ideal, Hilbert–Schmidt continuity, and uniform convergence on compact subsets of $\mathbb{C}$.
- `ContinuousLinearMap.fredholmDet₂_conj_linearIsometryEquiv`, `ContinuousLinearMap.fredholmDet₂_adjoint`, `ContinuousLinearMap.im_fredholmDet₂_of_comm_antiunitary`, `ContinuousLinearMap.im_fredholmDet₂_ofReal_smul_of_comm_antiunitary`: unitary invariance, adjoint conjugation, and antiunitary reality.
- `ContinuousLinearMap.norm_weierstrassFactorOne_le`, `ContinuousLinearMap.norm_fredholmDet₂_le_exp_half_sq`, `ContinuousLinearMap.norm_fredholmDet₂_neg_smul_le`: elementary Weierstrass primary factor bound and Carleman's exponential growth estimate.
- `ContinuousLinearMap.exists_infiniteRank_hilbertSchmidt_not_traceClass_fredholmDet₂_ne_zero`: infinite-dimensional `ℓ²(ℕ, ℂ)` non-vacuity witness that is Hilbert–Schmidt and not trace-class.

**Literature-linked results**

- *theorem, exact match* — Constructs the Hilbert-Carleman regularized determinant det2(I + A) via the trace-class quadratic remainder (I + A)exp(-A) - I and proves Hilbert-Schmidt continuity, invertibility, antiunitary reality, and Gaussian Hilbert-Schmidt norm bounds. (27 declarations; Simon 2010; Simon 1977; Gohberg, Goldberg & Krupnik 2000; Smithies 1941)

**Sources**: [Gohberg, Goldberg & Kaashoek 1990](https://doi.org/10.1007/978-3-0348-7509-7), *Classes of Linear Operators Vol. I*; [Defant & Floret 1993](https://doi.org/10.1016/s0304-0208(08)x7019-7), *Tensor Norms and Operator Ideals*; [Simon 2010](https://doi.org/10.1090/surv/120), *Trace Ideals and Their Applications*; [Simon 1977](https://doi.org/10.1016/0001-8708(77)90057-3), *Notes on infinite determinants of Hilbert space operators*; [Gohberg, Goldberg & Krupnik 2000](https://doi.org/10.1007/978-3-0348-8401-3), *Traces and Determinants of Linear Operators*; [Smithies 1941](https://doi.org/10.1215/s0012-7094-41-00805-0), *The Fredholm theory of integral equations*


### Lidskii Singular-Value Bounds, Power Schatten Decay, and Weyl's Inequality

`PaperLib.Analysis.FredholmDeterminant.SingularValueBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FredholmDeterminant/SingularValueBounds.lean) · 12 public theorems · 0 definitions · 1,011 lines

Building on entireness of $z \mapsto \det(I - z A)$ (re-exported from `PaperLib.Analysis.FredholmDeterminant.Carleman`), this module establishes Lidskii's singular-value bounds for Fredholm determinants and resolvents, Ky Fan power bounds for singular values, counting functions, and Schatten membership, Weyl's multiplicative eigenvalue inequality (both the upper-triangular compression form and the distinct-eigenvalue form) with Gohberg--Krein's eigenvalue-decay corollary, and concrete non-vacuity and sharpness witnesses on `EuclideanSpace ℂ (Fin 2)` and `ℓ²(ℕ, ℂ)`.

**Main declarations**

- Re-exported from `PaperLib.Analysis.FredholmDeterminant.Carleman`: `ContinuousLinearMap.differentiable_fredholmDet_neg_smul`.
- `ContinuousLinearMap.multipliable_one_add_mul_singularValue`: convergence of $\prod_{n=0}^{\infty} (1 + r\, a_n(A))$ for $r \in \mathbb{R}$ and trace-class `A`.
- `ContinuousLinearMap.norm_fredholmDet_neg_smul_le_tprod`: Lidskii's determinant bound $\|\det(I - z A)\| \le \prod_{n=0}^{\infty} (1 + \|z\|\, a_n(A))$.
- `ContinuousLinearMap.norm_fredholmDet_mul_inv_le_tprod`: Lidskii's resolvent bound $\|\det(I - z A)\|\, \|(I - z A)^{-1}\| \le \prod_{n=0}^{\infty} (1 + \|z\|\, a_n(A))$.
- `ContinuousLinearMap.singularValue_pow_mul_le`, `ContinuousLinearMap.singularValueCount_pow_le`, `ContinuousLinearMap.memSchatten_pow_of_memSchatten`, `ContinuousLinearMap.nuclearENorm_pow_lt_top_of_memSchatten`: Ky Fan power bounds for approximation numbers, counting functions, and quasi-Schatten ideals.
- `ContinuousLinearMap.prod_norm_diag_le_prod_singularValue`, `ContinuousLinearMap.prod_eigenvalue_le_prod_singularValue`, `ContinuousLinearMap.isLittleO_eigenvalue_of_isLittleO_singularValue`: Weyl's multiplicative inequality and algebraic eigenvalue decay from singular-value decay.
- `ContinuousLinearMap.exists_fin2_eigenvalue_eq_singularValue_fredholmDet_bound`, `ContinuousLinearMap.exists_infiniteRank_schatten_two_pow_nuclear_and_fredholmDet_bound`: concrete witnesses on `EuclideanSpace ℂ (Fin 2)` and `ℓ²(ℕ, ℂ)`.

**Literature-linked results**

- *theorem, exact match* — Establishes singular-value infinite-product determinant bounds, Fan-type power singular-value decay, Schatten power nuclearity, and Weyl multiplicative eigenvalue-to-singular-value inequalities. (12 declarations; Simon 2010; Simon 1977; Gohberg, Goldberg & Krupnik 2000)

**Sources**: [Gohberg, Goldberg & Kaashoek 1990](https://doi.org/10.1007/978-3-0348-7509-7), *Classes of Linear Operators Vol. I*; [Defant & Floret 1993](https://doi.org/10.1016/s0304-0208(08)x7019-7), *Tensor Norms and Operator Ideals*; [Simon 2010](https://doi.org/10.1090/surv/120), *Trace Ideals and Their Applications*; [Simon 1977](https://doi.org/10.1016/0001-8708(77)90057-3), *Notes on infinite determinants of Hilbert space operators*; [Gohberg, Goldberg & Krupnik 2000](https://doi.org/10.1007/978-3-0348-8401-3), *Traces and Determinants of Linear Operators*


