# Polya Schur

Area `PaperLib.Analysis.PolyaSchur` of DeepMind's PaperLib: 10 modules, 186 public theorems, 41 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 45 | Real Hyperbolic Polynomials, Bivariate Real Stability, and Hyperbolicity Preservers |
| `BorceaBranden` | 7 | The Borcea–Brändén Univariate Hyperbolicity-Preserver Characterization |
| `FiniteSymbol` | 4 | Finite-Degree Approximate Symbols of Hyperbolicity Preservers |
| `Multiplier` | 36 | Euler Differential Multipliers, Fixed-Degree Reciprocals, and Laguerre Preservers |
| `RankTwo` | 21 | Symmetric Root Interlacing and Rank-at-Most-Two Hyperbolicity Preservers |
| `Sufficiency` | 16 | Transcendental Symbol Sufficiency for Univariate Hyperbolicity Preservers |
| `Symbol` | 39 | Operator Symbols, Differential Preservers, and Divergent-Symbol Witnesses |
| `SymbolConvergence` | 1 | Transcendental Symbol Convergence for Hyperbolicity Preservers Above Rank Two |
| `SymbolPolydisc` | 6 | Binomial Scaling and Polydisc Anchoring for Approximate Operator Symbols |
| `WronskianSign` | 11 | Low-Rank Classification and Wronskian Orientation Locking for Hyperbolicity Preservers |

### Real Hyperbolic Polynomials, Bivariate Real Stability, and Hyperbolicity Preservers

`PaperLib.Analysis.PolyaSchur.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PolyaSchur/Basic.lean) · 45 public theorems · 5 definitions · 788 lines

Foundational definitions and results (under standard Lean axioms) for Pólya–Schur theory on `ℝ[X]`: univariate real hyperbolic polynomials (`Polynomial.IsRealHyperbolic`), bivariate real-stable polynomials and their locally uniform closure (`Polynomial.IsRealStableBivariate`, `Polynomial.realStableBivariateClosure`), and hyperbolicity-preserving linear operators (`Polynomial.IsHyperbolicityPreserver`).

**Main declarations**

- `Polynomial.IsRealHyperbolic`, `Polynomial.realHyperbolicPolynomials`: univariate real hyperbolic polynomials (`p.Splits` over `ℝ`, including `0` by convention), bridged to `Polynomial.IsHalfPlaneStable` on `ℂ[X]` via `isRealHyperbolic_iff_eq_zero_or_isHalfPlaneStable`.
- `Polynomial.IsRealHyperbolic.derivative`, `Polynomial.IsRealHyperbolic.add_C_mul_derivative`, `Polynomial.IsRealHyperbolic.X_mul_sub_C_mul_derivative`, `Polynomial.IsRealHyperbolic.C_mul_X_mul_sub_C_mul_derivative`, `Polynomial.isRealHyperbolic_of_tendsto_coeff`: differentiation, constant-coefficient and Hermite–Laguerre differential perturbations, and closure under bounded-degree coefficientwise limits.
- `Polynomial.IsRealStableBivariate`, `Polynomial.realStableBivariateClosure`, `Polynomial.isRealStableBivariate_iff_isHalfPlaneStable`, `Polynomial.norm_diag_I_mul_le_of_mem_realStableBivariateClosure`, `Polynomial.neg_add_mul_exp_neg_mul_mem_realStableBivariateClosure`: bivariate real stability, its locally uniform closure on compact subsets of `ℂ × ℂ`, diagonal imaginary-axis modulus monotonicity, and exponential bivariate stability witnesses.
- `Polynomial.IsHyperbolicityPreserver`: linear endomorphisms of `ℝ[X]` preserving `IsRealHyperbolic`, with closure under identity, zero, differentiation, composition, scalar multiplication, and negation.

**Literature-linked results**

- *theorem, close match* — Proves foundational closure, Hurwitz limit, and degree-reduction properties of real-stable and hyperbolicity-preserving maps. (45 declarations; Borcea & Brändén 2009; Borcea & Brändén 2009)

**Sources**: [Rahman & Schmeisser 2002](https://doi.org/10.1093/oso/9780198534938.001.0001), *Analytic Theory of Polynomials*; [Marden 1949](https://doi.org/10.1090/surv/003), *Geometry of Polynomials*; [Borcea & Brändén 2009](https://doi.org/10.4007/annals.2009.170.465), *Pólya-Schur master theorems for circular domains and their boundaries*; [Borcea & Brändén 2009](https://doi.org/10.1007/s00222-009-0189-3), *The Lee-Yang and Pólya-Schur programs. I. Linear operators preserving stability*


### The Borcea–Brändén Univariate Hyperbolicity-Preserver Characterization

`PaperLib.Analysis.PolyaSchur.BorceaBranden` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PolyaSchur/BorceaBranden.lean) · 7 public theorems · 0 definitions · 129 lines

Complete characterization from standard Lean axioms of linear hyperbolicity preservers on `ℝ[X]` (Borcea–Brändén 2009, *Ann. of Math.* (2) 170, 465–492, Theorem 5), together with automatic entire-symbol convergence for hyperbolicity preservers outside the rank-at-most-two interlacing family and transcendental-symbol sufficiency criteria.

**Main declarations**

- `Polynomial.borceaBranden_isHyperbolicityPreserver_iff`: an `ℝ`-linear operator `T : ℝ[X] →ₗ[ℝ] ℝ[X]` preserves real hyperbolicity if and only if `BorceaBrandenCondition T` holds (either `T` is a rank-at-most-two interlacing operator, or `T` has an everywhere convergent symbol on `ℂ²` with `G_T(z, w) ∈ realStableBivariateClosure` or `G_T(z, -w) ∈ realStableBivariateClosure`).
- `Polynomial.IsHyperbolicityPreserver.borceaBrandenCondition`, `Polynomial.BorceaBrandenCondition.isHyperbolicityPreserver`: directional projections of the Borcea–Brändén equivalence.
- `Polynomial.IsHyperbolicityPreserver.hasConvergentSymbol_of_not_isRankAtMostTwoInterlacingOp`, `Polynomial.IsHyperbolicityPreserver.hasConvergentSymbol_of_three_le_rank_range`: automatic convergence and bivariate-closure membership of `symbolFun T` for every hyperbolicity preserver outside the rank-at-most-two interlacing family (in particular whenever `3 ≤ Module.rank ℝ (LinearMap.range T)`).
- `Polynomial.isHyperbolicityPreserver_of_mem_realStableBivariateClosure`, `Polynomial.isHyperbolicityPreserver_of_neg_mem_realStableBivariateClosure`: transcendental-symbol sufficiency criteria.

**Literature-linked results**

- *theorem, exact match* — Proves the Borcea-Branden complete characterization of univariate linear hyperbolicity preservers. (7 declarations; Borcea & Brändén 2009; Borcea & Brändén 2009)

**Sources**: [Rahman & Schmeisser 2002](https://doi.org/10.1093/oso/9780198534938.001.0001), *Analytic Theory of Polynomials*; [Levin 1964](https://doi.org/10.1090/mmono/005), *Distribution of Zeros of Entire Functions*; [Borcea & Brändén 2009](https://doi.org/10.4007/annals.2009.170.465), *Pólya-Schur master theorems for circular domains and their boundaries*; [Borcea & Brändén 2009](https://doi.org/10.1007/s00222-009-0189-3), *The Lee-Yang and Pólya-Schur programs. I. Linear operators preserving stability*


### Finite-Degree Approximate Symbols of Hyperbolicity Preservers

`PaperLib.Analysis.PolyaSchur.FiniteSymbol` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PolyaSchur/FiniteSymbol.lean) · 4 public theorems · 4 definitions · 898 lines

This module proves the finite-degree algebraic symbol stability step of Borcea–Brändén's univariate characterization theorem (Borcea–Brändén 2009, Theorems 2 and 5):

- For every hyperbolicity preserver `T : ℝ[X] →ₗ[ℝ] ℝ[X]` admitting three `ℝ`-linearly independent images of degree at most `n` (`2 ≤ n`), either the rescaled degree-`n` symbol polynomial `approxSymbolPoly T n = T_z((1 - z w / n)^n)` or its reflected companion `approxSymbolPoly (T.comp compNegX) n = T_z((1 + z w / n)^n)` belongs to `IsRealStableBivariate`.
- Consequently, whenever `¬ IsRankAtMostTwoInterlacingOp T`, `T ≠ 0` and there exists a strictly increasing sequence `φ : ℕ → ℕ` along which either every `approxSymbolPoly T (φ m)` is real stable or every `approxSymbolPoly (T.comp compNegX) (φ m)` is real stable.

**Main declarations**

- `Polynomial.approxSymbolPoly`, `Polynomial.approxSymbolPoly_def`, `Polynomial.aeval_approxSymbolPoly`: the rescaled degree-`n` bivariate polynomial symbol `∑_{k=0}^n (n.choose k / n^k) (-1)^k (T (X^k))(X₀) X₁^k`.
- `Polynomial.IsHyperbolicityPreserver.isRealStableBivariate_approxSymbolPoly_or_compNegX`, `Polynomial.IsHyperbolicityPreserver.exists_strictMono_approxSymbolPoly_isRealStableBivariate`: finite-degree bivariate real stability above rank two and extraction of an infinite strictly increasing degree sequence with uniform sign.

**Literature-linked results**

- *theorem, close match* — Proves bivariate real stability of finite-degree approximate symbols for hyperbolicity preservers of rank above two. (4 declarations; Borcea & Brändén 2009; Brändén 2006)

**Sources**: [Rahman & Schmeisser 2002](https://doi.org/10.1093/oso/9780198534938.001.0001), *Analytic Theory of Polynomials*; [Marden 1949](https://doi.org/10.1090/surv/003), *Geometry of Polynomials*; [Borcea & Brändén 2009](https://doi.org/10.4007/annals.2009.170.465), *Pólya-Schur master theorems for circular domains and their boundaries*; [Brändén 2006](https://doi.org/10.1090/s0002-9947-06-03856-6), *On linear transformations preserving the Pólya frequency property*


### Euler Differential Multipliers, Fixed-Degree Reciprocals, and Laguerre Preservers

`PaperLib.Analysis.PolyaSchur.Multiplier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PolyaSchur/Multiplier.lean) · 36 public theorems · 2 definitions · 500 lines

Foundational definitions and results (under standard Lean axioms) for Euler differential multipliers and fixed-degree reciprocal operators on polynomial rings, together with Laguerre-type hyperbolicity preservers on `ℝ[X]`:

- `Polynomial.eulerOp`: the Euler differential operator `ϑ = X * derivative` as an `R`-linear endomorphism of `R[X]`, acting diagonally on monomials by `n ↦ n` and via `Polynomial.aeval` as the polynomial multiplier `q(ϑ) (∑ aₙ Xⁿ) = ∑ q(n) aₙ Xⁿ`.
- `Polynomial.reciprocalAt`: the fixed-degree reciprocal operator `p ↦ ∑ j ≤ k, p.coeff j * X^(k - j)`, an `R`-linear involution on polynomials of degree at most `k` satisfying the product law, differentiation identity `(reciprocalAt k p)' = reciprocalAt (k - 1) (k • p - ϑ p)`, and preservation of real hyperbolicity on polynomials of degree at most `k`.
- `Polynomial.IsRealHyperbolic.smul_add_eulerOp`, `Polynomial.IsRealHyperbolic.natCast_smul_sub_eulerOp`, `Polynomial.IsRealHyperbolic.sq_smul_sub_eulerOp_sq`, and `Polynomial.isRealHyperbolic_one_sub_sq_inv_eulerOp_sq`: Laguerre-type hyperbolicity-preserving differential multiplier operators `α I + ϑ` (`α > 0`), `k I - ϑ`, `k² I - ϑ²`, and iterated powers `(I - k⁻² ϑ²)ᵐ` for polynomials of degree strictly less than `k`, together with non-vacuity and degree-sharpness witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`eulerOp`, `eulerOp_def`, `eulerOp_apply`, `coeff_eulerOp`, `eulerOp_X_pow`, `coeff_pow_eulerOp`, `coeff_aeval_eulerOp`, `aeval_eulerOp_eq`, `aeval_eulerOp`, `natDegree_eulerOp_le`, `eulerOp_C_mul`, `natDegree_C_mul_add_eulerOp_le`, `natDegree_smul_add_eulerOp_le`, `natDegree_C_mul_sub_eulerOp_le`, `natDegree_smul_sub_eulerOp_le`, `natDegree_natCast_smul_sub_eulerOp_le`, `reciprocalAt`, `reciprocalAt_def`, `reciprocalAt_apply`, `coeff_reciprocalAt`, `natDegree_reciprocalAt_le`, `reciprocalAt_zero`, `reciprocalAt_linear`, `reciprocalAt_mul`, `reciprocalAt_reciprocalAt`, `aeval_reciprocalAt`, `derivative_reciprocalAt`, `IsRealHyperbolic.reciprocalAt`, `IsRealHyperbolic.smul_add_eulerOp`, `isHyperbolicityPreserver_smul_add_eulerOp`, `IsRealHyperbolic.natCast_smul_sub_eulerOp`, `IsRealHyperbolic.sq_smul_sub_eulerOp_sq`, `isRealHyperbolic_one_sub_sq_inv_eulerOp_sq`, `isRealHyperbolic_X_sq_sub_one`, `isRealHyperbolic_three_smul_sub_eulerOp_X_sq_sub_one`, `not_isRealHyperbolic_one_sub_eulerOp_sq_add_neg_one`, `not_isRealHyperbolic_one_sub_eulerOp_sq_X_sq_sub_one`, `not_isRealHyperbolic_reciprocalAt_X_sub_one_cube`

**Literature-linked results**

- *theorem, close match* — Proves Laguerre-type multiplier preservation and polynomial differential identities. (36 declarations; Borcea & Brändén 2010; Wang & Yeh 2004)

**Sources**: [Levin 1996](https://doi.org/10.1090/mmono/150), *Lectures on entire functions*; [Rahman & Schmeisser 2002](https://doi.org/10.1093/oso/9780198534938.001.0001), *Analytic Theory of Polynomials*; [Borcea & Brändén 2010](https://doi.org/10.1112/plms/pdp049), *Multivariate Pólya-Schur classification problems in the Weyl algebra*; [Wagner 2010](https://doi.org/10.1090/s0273-0979-2010-01321-5), *Multivariate stable polynomials: theory and applications*; [Wang & Yeh 2004](https://doi.org/10.1016/j.jcta.2004.07.008), *Polynomials with real zeros and Pólya frequency sequences*


### Symmetric Root Interlacing and Rank-at-Most-Two Hyperbolicity Preservers

`PaperLib.Analysis.PolyaSchur.RankTwo` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PolyaSchur/RankTwo.lean) · 21 public theorems · 4 definitions · 425 lines

Symmetric nondecreasing root interlacing (`Polynomial.ListInterlaces`, `Polynomial.HasSymmetricInterlacingRoots`), Obreschkoff's bidirectional linear-combination characterization (`Polynomial.hasSymmetricInterlacingRoots_iff_splits_linearCombination`), and the rank-at-most-two interlacing operator family (`Polynomial.rankTwoOp`, `Polynomial.IsRankAtMostTwoInterlacingOp`) appearing as case (a) of the Borcea–Brändén classification.

**Main declarations**

- `Polynomial.ListInterlaces`, `Polynomial.HasSymmetricInterlacingRoots`: symmetric root interlacing for univariate real polynomials (including `0` by convention).
- `Polynomial.hasSymmetricInterlacingRoots_iff_splits_linearCombination`, `Polynomial.HasSymmetricInterlacingRoots.splits_linearCombination`: Obreschkoff's theorem in symmetric form (`HasSymmetricInterlacingRoots P R ↔ ∀ a b : ℝ, IsRealHyperbolic (C a * P + C b * R)`).
- `Polynomial.hasSymmetricInterlacingRoots_of_eq_prod`, `Polynomial.hasSymmetricInterlacingRoots_of_strictlyInterlacing`: explicit linear-factorization constructors for symmetric root interlacing.
- `Polynomial.rankTwoOp`, `Polynomial.IsRankAtMostTwoInterlacingOp`, `Polynomial.finrank_range_rankTwoOp_le_two`, `Polynomial.rank_range_le_two_of_isRankAtMostTwoInterlacingOp`, `Polynomial.isHyperbolicityPreserver_rankTwoOp`, `Polynomial.isHyperbolicityPreserver_of_isRankAtMostTwoInterlacingOp`: rank-at-most-two interlacing operators, range-dimension bounds (`≤ 2` in both `Module.finrank` and cardinal `Module.rank`), and unconditional standard Lean axioms hyperbolicity preservation.
- `Polynomial.not_isHyperbolicityPreserver_of_not_hasSymmetricInterlacingRoots`, `Polynomial.not_isHyperbolicityPreserver_rankTwoOp_X_sq_sub_one`: converse failure of hyperbolicity preservation when `(P, R)` do not interlace and `(α, β)` surject onto `ℝ²` on linear polynomials.

**Literature-linked results**

- *theorem, exact match* — Proves Obreschkoff's real-rootedness linear-combination characterization and rank-at-most-two preserver properties. (21 declarations; Borcea & Brändén 2009; Ho, Datta & Bhattacharyya 1999)

**Sources**: [Marden 1949](https://doi.org/10.1090/surv/003), *Geometry of Polynomials*; [Rahman & Schmeisser 2002](https://doi.org/10.1093/oso/9780198534938.001.0001), *Analytic Theory of Polynomials*; [Borcea & Brändén 2009](https://doi.org/10.4007/annals.2009.170.465), *Pólya-Schur master theorems for circular domains and their boundaries*; [Holtz 2003](https://doi.org/10.1016/s0024-3795(03)00501-9), *Hermite–Biehler, Routh–Hurwitz, and total positivity*; [Ho, Datta & Bhattacharyya 1999](https://doi.org/10.1016/s0024-3795(99)00069-5), *Generalizations of the Hermite–Biehler theorem*


### Transcendental Symbol Sufficiency for Univariate Hyperbolicity Preservers

`PaperLib.Analysis.PolyaSchur.Sufficiency` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PolyaSchur/Sufficiency.lean) · 16 public theorems · 4 definitions · 656 lines

This module proves the converse (`⇐`) direction of the Borcea–Brändén characterization of univariate linear hyperbolicity preservers on `ℝ[X]` (Borcea–Brändén 2009, Theorem 5): every operator `T : ℝ[X] →ₗ[ℝ] ℝ[X]` satisfying `Polynomial.BorceaBrandenCondition` preserves real hyperbolicity.

**Main declarations**

- `Polynomial.compNegX`, `Polynomial.IsRealHyperbolic.compNegX`, `Polynomial.symbolTerm_comp_compNegX`, `Polynomial.hasConvergentSymbol_comp_compNegX_iff`, `Polynomial.symbolFun_comp_compNegX`: reflection endomorphism `p(X) ↦ p(-X)` on `ℝ[X]`, its involution and hyperbolicity-invariance properties, and exact `w ↦ -w` duality on operator symbols.
- `Polynomial.bivariateWDerivOp`, `Polynomial.sliceZeroW`, `Polynomial.IsRealHyperbolic.bivariateWDerivOp_eq_zero_or_isRealStableBivariate`, `Polynomial.isRealHyperbolic_sliceZeroW`: bivariate differential action `q(-∂_w)` of a univariate polynomial `q ∈ ℝ[X]` on `MvPolynomial (Fin 2) ℝ` and specialization at `w = 0`.
- `Polynomial.isHyperbolicityPreserver_of_hasConvergentSymbol_of_mem_realStableBivariateClosure`, `Polynomial.isHyperbolicityPreserver_of_borceaBrandenCondition`: sufficiency of the transcendental symbol branches and of the full `BorceaBrandenCondition`.

**Literature-linked results**

- *theorem, exact match* — Proves the sufficiency direction of the Borcea-Branden hyperbolicity-preserver characterization. (16 declarations; Borcea & Brändén 2009; Borcea & Brändén 2009)

**Sources**: [Levin 1964](https://doi.org/10.1090/mmono/005), *Distribution of Zeros of Entire Functions*; [Rahman & Schmeisser 2002](https://doi.org/10.1093/oso/9780198534938.001.0001), *Analytic Theory of Polynomials*; [Borcea & Brändén 2009](https://doi.org/10.4007/annals.2009.170.465), *Pólya-Schur master theorems for circular domains and their boundaries*; [Borcea & Brändén 2009](https://doi.org/10.1007/s00222-009-0189-3), *The Lee-Yang and Pólya-Schur programs. I. Linear operators preserving stability*


### Operator Symbols, Differential Preservers, and Divergent-Symbol Witnesses

`PaperLib.Analysis.PolyaSchur.Symbol` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PolyaSchur/Symbol.lean) · 39 public theorems · 9 definitions · 473 lines

Formal and analytic operator symbols `G_T(z, w) = ∑ (-1)^k T[z^k] w^k / k!` for `ℝ`-linear endomorphisms of `ℝ[X]`, linearity and single-term differential-operator closed forms, the Borcea–Brändén three-case condition `Polynomial.BorceaBrandenCondition`, standard Lean axioms infinite-rank Hermite differential preservers (`xD - α D²` for `α > 0`), and sharpness witnesses (`xD + D²` and a rank-one hyperbolicity preserver with everywhere divergent formal symbol outside `w = 0`).

**Main declarations**

- `Polynomial.symbolCoeff`, `Polynomial.formalSymbol`, `Polynomial.symbolTerm`, `Polynomial.symbolFun`, `Polynomial.HasConvergentSymbol`: formal power-series symbol in `PowerSeries ℝ[X]` and analytic symbol `ℂ → ℂ → ℂ` via `tsum`, together with linearity APIs.
- `Polynomial.hasSum_symbolTerm_mul_iterate_derivative`, `Polynomial.symbolFun_mul_iterate_derivative`: closed-form symbol `P(z) (-w)^m exp(-zw)` for any single-term differential operator `f ↦ P * derivative^[m] f`.
- `Polynomial.BorceaBrandenCondition`: the three-case Borcea–Brändén classification predicate.
- `Polynomial.hermiteSymbolPreserverOp`, `Polynomial.isHyperbolicityPreserver_hermiteSymbolPreserverOp`, `Polynomial.symbolFun_hermiteSymbolPreserverOp_mem_realStableBivariateClosure`, `Polynomial.borceaBrandenCondition_hermiteSymbolPreserverOp`, `Polynomial.not_isRankAtMostTwoInterlacingOp_hermiteSymbolPreserverOp`: base case (under standard Lean axioms) proving that `xD - α D²` (`α > 0`) is an infinite-rank hyperbolicity preserver whose symbol converges to `-(z + α w) w exp(-zw) ∈ realStableBivariateClosure`.
- `Polynomial.divergentSymbolRankOneOp`, `Polynomial.isHyperbolicityPreserver_divergentSymbolRankOneOp`, `Polynomial.not_hasConvergentSymbol_divergentSymbolRankOneOp`: rank-one interlacing preserver `X^k ↦ (k!)^2 • 1` whose formal symbol diverges at `(0, w)` for every `w ≠ 0`, showing why rank-at-most-two operators in Borcea–Brändén's theorem cannot be required to have convergent symbols.

**Literature-linked results**

- *theorem, close match* — Proves symbol linearity, differential closed forms, infinite-rank Hermite preservation, and divergent-symbol witnesses. (39 declarations; Borcea & Brändén 2009; Borcea & Brändén 2010)

**Sources**: [Rahman & Schmeisser 2002](https://doi.org/10.1093/oso/9780198534938.001.0001), *Analytic Theory of Polynomials*; [Levin 1996](https://doi.org/10.1090/mmono/150), *Lectures on entire functions*; [Borcea & Brändén 2009](https://doi.org/10.4007/annals.2009.170.465), *Pólya-Schur master theorems for circular domains and their boundaries*; [Borcea & Brändén 2010](https://doi.org/10.1112/plms/pdp049), *Multivariate Pólya-Schur classification problems in the Weyl algebra*


### Transcendental Symbol Convergence for Hyperbolicity Preservers Above Rank Two

`PaperLib.Analysis.PolyaSchur.SymbolConvergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PolyaSchur/SymbolConvergence.lean) · 1 public theorems · 1 definitions · 969 lines

This module completes the analytic necessity half of Borcea–Brändén's univariate characterization theorem (Borcea–Brändén 2009, Theorem 5): if `S : ℝ[X] →ₗ[ℝ] ℝ[X]` is nonzero and there exists a strictly increasing sequence `idx : ℕ → ℕ` along which every rescaled approximate symbol `approxSymbolPoly S (idx m)` belongs to `IsRealStableBivariate`, then `S` has an everywhere convergent formal symbol `HasConvergentSymbol S` and `symbolFun S ∈ realStableBivariateClosure`.

**Main declarations**

- `Polynomial.hasConvergentSymbol_and_mem_closure_of_approxSymbolPoly`: if `S ≠ 0`, `StrictMono idx`, and `∀ m, IsRealStableBivariate (approxSymbolPoly S (idx m))`, then `HasConvergentSymbol S ∧ symbolFun S ∈ realStableBivariateClosure`.

**Literature-linked results**

- *theorem, exact match* — Completes the analytic necessity step showing everywhere symbol convergence into the closure of bivariate real-stable polynomials. (1 declaration; Borcea & Brändén 2009; Wagner 2010)

**Sources**: [Levin 1964](https://doi.org/10.1090/mmono/005), *Distribution of Zeros of Entire Functions*; [Rahman & Schmeisser 2002](https://doi.org/10.1093/oso/9780198534938.001.0001), *Analytic Theory of Polynomials*; [Borcea & Brändén 2009](https://doi.org/10.4007/annals.2009.170.465), *Pólya-Schur master theorems for circular domains and their boundaries*; [Wagner 2010](https://doi.org/10.1090/s0273-0979-2010-01321-5), *Multivariate stable polynomials: theory and applications*


### Binomial Scaling and Polydisc Anchoring for Approximate Operator Symbols

`PaperLib.Analysis.PolyaSchur.SymbolPolydisc` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PolyaSchur/SymbolPolydisc.lean) · 6 public theorems · 4 definitions · 1,021 lines

This module establishes the first two analytic steps in the transcendental symbol convergence proof for hyperbolicity preservers above rank two (Borcea–Brändén 2009, Section 3):

1. **Binomial scaling estimates**: quantitative upper, lower, and `1 / k!` convergence bounds for the rescaled binomial factors `binomScale n k = n.choose k / n^k`.
2. **Uniform two-sided polydisc bounds**: if `S : ℝ[X] →ₗ[ℝ] ℝ[X]` is nonzero and `approxSymbolPoly S (idx m)` is real stable along a strictly increasing sequence `idx : ℕ → ℕ`, then there exists a compact polydisc in `ℍ × ℍ` centered at `(x₀ + i, y₀ + i)` on which `‖(approxSymbolPoly S (idx m))(z, w)‖` is uniformly bounded both away from `0` and from above for all sufficiently large `m`.

**Main declarations**

- `Polynomial.binomScale`, `Polynomial.binomScale_nonneg`, `Polynomial.binomScale_le_inv_factorial`, `Polynomial.abs_binomScale_mul_factorial_sub_one_le`, `Polynomial.half_le_binomScale_mul_factorial`: binomial scaling factor and quantitative factorial comparison bounds.
- `Polynomial.exists_polydisc_bounds_approxSymbolPoly`: uniform two-sided bounds for `approxSymbolPoly S (idx m)` on a compact polydisc in `ℍ²`.

**Literature-linked results**

- *theorem, close match* — Proves quantitative binomial scaling bounds and uniform two-sided polydisc estimates for approximate symbols. (6 declarations; Borcea & Brändén 2009; Wagner 2010)

**Sources**: [Levin 1964](https://doi.org/10.1090/mmono/005), *Distribution of Zeros of Entire Functions*; [Krantz 2001](https://doi.org/10.1090/chel/340), *Function Theory of Several Complex Variables*; [Borcea & Brändén 2009](https://doi.org/10.4007/annals.2009.170.465), *Pólya-Schur master theorems for circular domains and their boundaries*; [Wagner 2010](https://doi.org/10.1090/s0273-0979-2010-01321-5), *Multivariate stable polynomials: theory and applications*


### Low-Rank Classification and Wronskian Orientation Locking for Hyperbolicity Preservers

`PaperLib.Analysis.PolyaSchur.WronskianSign` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PolyaSchur/WronskianSign.lean) · 11 public theorems · 8 definitions · 1,053 lines

This module establishes the first two pillars of the necessity proof for Borcea–Brändén's univariate characterization theorem (Borcea–Brändén 2009, Section 3):

1. **Rank-at-most-two classification**: every hyperbolicity preserver `T : ℝ[X] →ₗ[ℝ] ℝ[X]` whose image contains no three `ℝ`-linearly independent polynomials (in particular, whenever `Module.rank ℝ (LinearMap.range T) ≤ 2`) belongs to `IsRankAtMostTwoInterlacingOp`.
2. **Wronskian orientation locking above rank two**: for `n ≥ 2`, if `T` maps three polynomials of degree at most `n` to `ℝ`-linearly independent polynomials, then the multivariate polynomial `wronskianMvPoly T (n - 1)` encoding `Im ((T (X q_t))(i) * conj ((T q_t)(i)))` for `q_t(X) = ∏ j, (X + t_j)` is nonzero and has constant sign (nonnegative everywhere or nonpositive everywhere) on `ℝ^(n - 1)`.

**Main declarations**

- `Polynomial.IsHyperbolicityPreserver.isRankAtMostTwoInterlacingOp_of_not_exists_three`, `Polynomial.IsHyperbolicityPreserver.isRankAtMostTwoInterlacingOp_of_rank_range_le_two`: rank-at-most-two necessity for hyperbolicity preservers.
- `Polynomial.prodLinear`, `Polynomial.isRealHyperbolic_prodLinear`, `Polynomial.degree_prodLinear`, `Polynomial.liftProdLinear`, `Polynomial.eval_liftProdLinear`, `Polynomial.wronskianVal`, `Polynomial.wronskianMvPoly`, `Polynomial.eval_wronskianMvPoly`: real-rooted linear-factor products and the polynomial upper-half-plane Wronskian.
- `Polynomial.eq_zero_of_forall_apply_X_add_C_pow_eq_zero`: vanishing on all shifted powers `(X + C t)^n` forces vanishing on polynomials of degree `≤ n`.
- `Polynomial.IsHyperbolicityPreserver.wronskianMvPoly_ne_zero`, `Polynomial.IsHyperbolicityPreserver.not_exists_pos_and_neg_wronskianMvPoly`: nonvanishing and global sign locking of `wronskianMvPoly` above rank two.

**Literature-linked results**

- *theorem, close match* — Proves low-rank classification into rank-at-most-two operators and Wronskian sign locking above rank two. (11 declarations; Borcea & Brändén 2009; Borcea & Brändén 2009)

**Sources**: [Marden 1949](https://doi.org/10.1090/surv/003), *Geometry of Polynomials*; [Rahman & Schmeisser 2002](https://doi.org/10.1093/oso/9780198534938.001.0001), *Analytic Theory of Polynomials*; [Borcea & Brändén 2009](https://doi.org/10.4007/annals.2009.170.465), *Pólya-Schur master theorems for circular domains and their boundaries*; [Borcea & Brändén 2009](https://doi.org/10.1007/s00222-009-0189-3), *The Lee-Yang and Pólya-Schur programs. I. Linear operators preserving stability*


