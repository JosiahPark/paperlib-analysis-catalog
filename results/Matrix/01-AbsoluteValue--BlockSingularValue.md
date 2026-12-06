# Matrix — AbsoluteValue – BlockSingularValue

Area `PaperLib.Analysis.Matrix` of DeepMind's PaperLib: 658 modules, 22,658 public theorems, 2,550 definitions. This file is part 1 of 10 (35 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AbsoluteValue/Evertse` | 24 | Unitriangular Basis Replacements, Determinant Bounds, and Evertse's Lemma |
| `AbsoluteValue/FiniteOrder` | 35 | Power Trichotomy, Finite Multiplicative Order, Kronecker Criteria, and Fraction-Ring Extensions |
| `AlmostOrthogonal` | 35 | Almost Orthogonal Vector Tuples |
| `AlternatingKL` | 23 | Csiszár–Tusnády Five-Point Property and Sinkhorn Pair Convergence |
| `AndoConvexity` | 23 | Extended Lieb Power Concavity and Ando's Joint Convexity Theorem |
| `ArakiYamagami` | 15 | Araki–Yamagami Hilbert–Schmidt Perturbation, Square-Root Trace Monotonicity, and Trace AM–GM |
| `AscendingEigenvalues` | 48 | Ascending Eigenvalues and Spectral Cones |
| `AscendingWeyl` | 42 | Affine Shifts, Ascending Weyl Inequalities, and Spectral Power Convergence |
| `AugmentedExponential` | 17 | Matrix $\varphi_1$ Function and Augmented Block Matrix Exponentials |
| `AutonneTakagi` | 22 | Complex Autonne--Takagi Factorization and Skew-Hermitian Ordered Diagonalization |
| `AvoidedCrossing` | 38 | Exact $2 \times 2$ Hermitian Spectral Gaps, Avoided Crossings, and $O(\theta^2)$ Stability |
| `BTTBSymbol/Basic` | 56 | Finite Two-Dimensional BTTB Symbol Matrices: Core Definitions and Kronecker Structure |
| `BTTBSymbol/Spectral` | 35 | Finite Two-Dimensional BTTB Matrices: Quadratic Forms, Spectral Bounds, and Witnesses |
| `BalancedProcrustes` | 16 | Balanced Procrustes Alignment and Rank-Constrained PGD Contraction |
| `BauerHouseholder` | 49 | Kantorovich and Bauer–Householder Inequalities for Positive-Definite Matrices |
| `BhatiaDavis` | 37 | Bhatia–Davis Inequality, Signed Gershgorin Bounds, and Subset Schur Majorization |
| `BirkhoffOrthogonality` | 7 | Birkhoff--James Orthogonality for Matrices |
| `BlochMessiah` | 39 | Bloch--Messiah Decomposition and Canonical Squeezing Spectrum |
| `BlockArrowhead` | 31 | Spectral Lower Bounds and Operator Norm Bounds for $\theta$-Block-Arrowhead Matrices |
| `BlockContraction` | 6 | Block Positive Semidefinite Contraction Characterization |
| `BlockGershgorin/Basic` | 83 | Feingold–Varga Block Gershgorin Theory and Block Varah Bounds |
| `BlockGershgorin/Toeplitz` | 30 | Banded Block Toeplitz Bounds and Feingold–Varga Sharpness Witnesses |
| `BlockHessianCompression` | 1 | Block Matrix Compression Bounds via Second-Order Spectral Hessian (`3 ≤ p ≤ 4`) |
| `BlockMajorization` | 21 | Block-Diagonal Majorization, Weyl Monotonicity, and Block-Inverse Inequalities |
| `BlockNormCompression` | 8 | Audenaert's Norm-Compression Inequalities for Positive Semidefinite Block Matrices |
| `BlockPerturbation` | 42 | Block Hermitian Eigenvalue Perturbation (Li–Li Theorem) |
| `BlockPolarReduction` | 19 | Block Matrix Padding, Unitary Polar Reduction, and Power-Trace Continuity |
| `BlockRealSchur` | 22 | Real Schur Block-Triangular Form |
| `BlockResolventCompression` | 4 | Block Resolvent Compression and Audenaert Schatten-Norm Inequalities |
| `BlockSVD` | 68 | Rank-Partitioned Singular Value Decomposition and Generalized Inverse Blocks |
| `BlockSchattenDoubling` | 5 | Block Schatten Norm Doubling, Compound-Matrix Weak Log-Majorization, and Operator Bounds |
| `BlockSchur` | 37 | Strict Block Schur Complements, LMI Equivalences, and Weighted Matrix Young Bounds |
| `BlockSimilarityStability` | 36 | Kronecker Operator Norms and Block-Diagonal Two-by-Two Similarity Stability |
| `BlockSingularValue/AudehKittanehTao` | 21 | The Audeh–Kittaneh and Tao Block Singular Value Inequalities |
| `BlockSingularValue/ComplexSum` | 52 | Ando's Weak Majorization for Complex Combinations of Positive Semidefinite Matrices |

### Unitriangular Basis Replacements, Determinant Bounds, and Evertse's Lemma

`PaperLib.Analysis.Matrix.AbsoluteValue.Evertse` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Matrix/AbsoluteValue/Evertse.lean) · 24 public theorems · 2 definitions · 680 lines

In Diophantine approximation and the proof of Schmidt's Subspace Theorem, Evertse's lemma replaces a linearly independent family `x : Fin m → V` in a `K`-vector space by a unitriangular linear combination `y j = x j + ∑ l < j, ξ j l • x l` (`PaperLib.AbsoluteValue.unitriangularTransform ξ x`) so that, after permuting the separating linear forms at each place `v ∈ T`, every evaluation `v (L v (π v i) (y j))` is controlled by the minimum `min (μ v i) (μ v j)` of the row and column scales rather than merely `μ v j`.

**Main definitions**

- `PaperLib.AbsoluteValue.unitriangularTransform`: unitriangular basis replacement `y j = x j + ∑ l < j, ξ j l • x l`.
- `PaperLib.AbsoluteValue.unitriangularMatrix`: upper-unitriangular `m × m` transition matrix `T(ξ)` with `1` on the diagonal and `ξ j l` at `(l, j)` for `l < j`.

**Main results**

- `PaperLib.AbsoluteValue.det_unitriangularMatrix`, `PaperLib.AbsoluteValue.isUnit_unitriangularMatrix`: `(unitriangularMatrix ξ).det = 1` and invertibility over any commutative ring.
- `PaperLib.AbsoluteValue.span_image_Iio_unitriangularTransform`, `PaperLib.AbsoluteValue.span_range_unitriangularTransform`, `PaperLib.AbsoluteValue.linearIndependent_unitriangularTransform_iff`: flag, span, and linear-independence invariance under `unitriangularTransform`.
- `PaperLib.AbsoluteValue.dual_matrix_unitriangularTransform`, `PaperLib.AbsoluteValue.det_dual_unitriangularTransform`, `PaperLib.AbsoluteValue.apply_det_perm_dual_unitriangularTransform`: dual-pairing matrix factorization and determinant invariance under unitriangular replacement and row permutation.
- `PaperLib.AbsoluteValue.apply_det_le_factorial_mul_prod_mul_prod`, `PaperLib.IsNonarchimedean.apply_det_le_prod_mul_prod`, `PaperLib.IsNonarchimedean.apply_det_dual_le_prod_mul_prod`: archimedean and ultrametric Leibniz-expansion determinant bounds for entrywise bounds `v (A k j) ≤ ν k * M j`.
- `PaperLib.AbsoluteValue.exists_unitriangularTransform_evertse_of_approx`: simultaneous Evertse lemma packaging `unitriangularTransform ξ x` with span/linear-independence/determinant invariance, pointwise `min (μ v i) (μ v j)` bounds, diagonal product bounds, and pairing-determinant bounds.
- `PaperLib.AbsoluteValue.exists_unitriangularTransform_evertse_of_inequiv`: unconditional Evertse lemma for finite sets of pairwise inequivalent nontrivial real absolute values via weak approximation.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Unitriangular Basis Replacements, Hadamard Bounds, and Enhanced Evertse Lemma. (24 declarations; Evertse & Schlickewei 2002; Ru & Vojta 1997; Vojta 1989)

**Sources**: [Horn & Johnson 1985](https://doi.org/10.1017/cbo9780511810817), *Matrix Analysis*; [Zhang 2017](https://doi.org/10.1017/9781108277587), *Matrix Analysis and Applications*; [Evertse & Schlickewei 2002](https://doi.org/10.1515/crll.2002.060), *A quantitative version of the Absolute Subspace Theorem*; [Ru & Vojta 1997](https://doi.org/10.1007/s002220050114), *Schmidt's subspace theorem with moving targets*; [Vojta 1989](https://doi.org/10.2307/2374670), *A Refinement of Schmidt's Subspace Theorem*


### Power Trichotomy, Finite Multiplicative Order, Kronecker Criteria, and Fraction-Ring Extensions

`PaperLib.Analysis.Matrix.AbsoluteValue.FiniteOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Matrix/AbsoluteValue/FiniteOrder.lean) · 35 public theorems · 0 definitions · 511 lines

Building on `TauCeti.Analysis.AbsoluteValue.FiniteOrder` (`AbsoluteValue.map_eq_one_of_isOfFinOrder`) and `TauCeti.Algebra.Order.AbsoluteValue.FractionRing` (`TauCeti.fractionRingAbsoluteValue`), this module establishes power trichotomy, nilpotence and preperiodicity rigidity, triviality on finite groups and finite division rings, finite-orbit and discrete-subring Kronecker unit-sphere criteria, and functorial properties of fraction-field extensions for absolute values:

1. **Power trichotomy, torsion, nilpotents, preperiodic elements, and finite division rings**: For `n ≠ 0` and an absolute value `v : AbsoluteValue R S` into a linearly ordered strict ordered ring `S`, `v (x ^ n)` compares to `1` (`= 1`, `< 1`, `> 1`) exactly as `v x` does. Elements of finite multiplicative order (including finite-order units, roots of unity, `ℤ`-powers in division rings, and homomorphic images of finite groups) have value `1`; nilpotents vanish (`IsReduced R`); preperiodic (`x ^ m = x ^ n`, `m < n`) and idempotent elements satisfy `v x = 0 ∨ v x = 1`; and every absolute value on a finite division ring is trivial.
2. **Finite-orbit and discrete-subring Kronecker criteria**: Finiteness of `{x ^ n | n : ℕ}` forces `v x = 0 ∨ v x = 1` (hence `v x = 1` whenever `x ≠ 0`), and in a domain with `x ≠ 0` it is equivalent to `IsOfFinOrder x`. When a subring `A` of a domain `R` has finite intersection with the closed unit ball `{y | v y ≤ 1}`, a nonzero element `x ∈ A` satisfies `v x ≤ 1` if and only if `IsOfFinOrder x`, if and only if `v x = 1 ∧ (Set.range fun n : ℕ ↦ x ^ n).Finite` (`PaperLib.AbsoluteValue.apply_le_one_tfae_of_finite_inter_unitBall`), witnessed on `ℤ` at `-1` and `2`.
3. **Fraction-field extension invariants**: `TauCeti.fractionRingAbsoluteValue F v` lies over `v`, evaluates as `v a / v b` on quotients `algebraMap R F a / algebraMap R F b` and localization fractions `IsLocalization.mk' F a s`, preserves `IsNontrivial` and `IsEquiv` bidirectionally, and recovers `Rat.AbsoluteValue.real` when extending the standard absolute value from `ℤ` to `ℚ`.

**Main results**

- `PaperLib.AbsoluteValue.pow_apply_eq_one_iff`, `PaperLib.AbsoluteValue.pow_apply_lt_one_iff`, `PaperLib.AbsoluteValue.one_lt_pow_apply_iff`, `PaperLib.AbsoluteValue.apply_pow_eq_one_iff`, `PaperLib.AbsoluteValue.apply_pow_lt_one_iff`, `PaperLib.AbsoluteValue.one_lt_apply_pow_iff`: power trichotomy at `1` for positive natural exponents.
- `PaperLib.AbsoluteValue.apply_eq_one_of_pow_eq_one`, `PaperLib.AbsoluteValue.apply_coe_units_eq_one_of_isOfFinOrder`, `PaperLib.AbsoluteValue.apply_coe_rootsOfUnity`, `PaperLib.AbsoluteValue.apply_coe_mem_rootsOfUnity`, `PaperLib.AbsoluteValue.apply_zpow_eq_one_of_isOfFinOrder`: unit-sphere rigidity on torsion elements, roots of unity, and `ℤ`-powers in division rings.
- `PaperLib.AbsoluteValue.eq_zero_of_isNilpotent`, `PaperLib.AbsoluteValue.isReduced_of_absoluteValue`, `PaperLib.AbsoluteValue.apply_eq_zero_or_eq_one_of_pow_eq_pow`, `PaperLib.AbsoluteValue.apply_eq_zero_or_eq_one_of_isIdempotentElem`: vanishing on nilpotents and `0`-or-`1` rigidity on preperiodic and idempotent elements.
- `PaperLib.AbsoluteValue.apply_coe_monoidHom_eq_one`, `PaperLib.AbsoluteValue.apply_eq_one_of_ne_zero_of_finite`, `PaperLib.AbsoluteValue.not_isNontrivial_of_finite`, `PaperLib.AbsoluteValue.eq_trivial_of_finite`: triviality on finite groups and finite division rings.
- `PaperLib.AbsoluteValue.apply_eq_zero_or_eq_one_of_finite_range_pow`, `PaperLib.AbsoluteValue.apply_eq_one_of_finite_range_pow`, `PaperLib.AbsoluteValue.finite_range_pow_iff_isOfFinOrder`, `PaperLib.AbsoluteValue.apply_le_one_tfae_of_finite_inter_unitBall`, `PaperLib.AbsoluteValue.apply_le_one_iff_isOfFinOrder_of_finite_inter_unitBall`, `PaperLib.AbsoluteValue.int_abs_kronecker_witness`: Kronecker unit-sphere criteria and `ℤ` witness.
- `PaperLib.AbsoluteValue.under_fractionRingAbsoluteValue`, `PaperLib.AbsoluteValue.instLiesOverFractionRingAbsoluteValue`, `PaperLib.AbsoluteValue.fractionRingAbsoluteValue_div_algebraMap`, `PaperLib.AbsoluteValue.fractionRingAbsoluteValue_mk'`, `PaperLib.AbsoluteValue.isNontrivial_fractionRingAbsoluteValue_iff`, `PaperLib.AbsoluteValue.isEquiv_fractionRingAbsoluteValue_iff`, `PaperLib.AbsoluteValue.fractionRingAbsoluteValue_rat_int_eq_real`: fraction-field extension properties and rational specialization.

**Sources**: Bourbaki 1989, *Commutative algebra. Chapters 1–7*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic number theory*; [Gouvêa 1997](https://doi.org/10.1007/978-3-642-59058-0), *p-adic Numbers: An Introduction*


### Almost Orthogonal Vector Tuples

`PaperLib.Analysis.Matrix.AlmostOrthogonal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Matrix/AlmostOrthogonal.lean) · 35 public theorems · 3 definitions · 718 lines

Flags: 1 formalization caveat

This module formalizes `ν`-almost orthogonal tuples of vectors in `EuclideanSpace ℝ (Fin n)`, defined via the extreme singular values of their column-normalized matrix.

**Main declarations**

- `Matrix.colNormalizedMatrix`: the `n × l` matrix whose `j`-th column is `‖v j‖⁻¹ • v j`, together with its entrywise, column, Gram-entry, and Euclidean linear-map API.
- `Matrix.IsAlmostOrthogonal`: predicate stating that all vectors in a tuple are nonzero and the singular values of its column-normalized matrix lie in `[1 - ν, 1 + ν]`.
- `Matrix.isAlmostOrthogonal_iff_norm_bounds`, `Matrix.isAlmostOrthogonal_iff_gram_bounds`: equivalence of `ν`-almost orthogonality with two-sided Euclidean norm bounds and Gram quadratic form bounds on the column-normalized matrix.
- `Matrix.IsAlmostOrthogonal.norm_linearComb_bounds`, `Matrix.IsAlmostOrthogonal.norm_linearComb_le_mul_max`, `Matrix.IsAlmostOrthogonal.le_norm_linearComb_mul_min`: norm-equivalence inequalities for arbitrary linear combinations of a `ν`-almost orthogonal tuple.
- `Matrix.IsAlmostOrthogonal.mono`, `Matrix.IsAlmostOrthogonal.of_orthonormal`, `Matrix.isAlmostOrthogonal_zero_iff_orthonormal_normalized`, `Matrix.IsAlmostOrthogonal.linearIndependent`, `Matrix.IsAlmostOrthogonal.card_le_dim`, `Matrix.IsAlmostOrthogonal.comp_embedding`, `Matrix.IsAlmostOrthogonal.smul_nonzero`: structural properties of almost orthogonal tuples.
- `Matrix.exists_isAlmostOrthogonal_nonorthonormal_witness`, `Matrix.not_isAlmostOrthogonal_collinear`: concrete positive and negative witnesses.

**Literature-linked results**

- *theorem, close match* — Equivalence of singular-value bounds with Gram quadratic forms, linear independence, and dimension bounds. (35 declarations; Horn & Johnson 2012; Bhatia 1997)

**Sources**: [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Trefethen & Bau 1997](https://doi.org/10.1137/1.9780898719574), *Numerical Linear Algebra*; [Bhatia 1997](https://doi.org/10.1007/978-1-4612-0653-8), *Matrix Analysis*


### Csiszár–Tusnády Five-Point Property and Sinkhorn Pair Convergence

`PaperLib.Analysis.Matrix.AlternatingKL` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Matrix/AlternatingKL.lean) · 23 public theorems · 0 definitions · 780 lines

This module establishes the Csiszár–Tusnády three-, four-, and five-point properties for the Sinkhorn pair sequence (`Matrix.sinkhornPair`), monotonicity and `O(1 / ℓ)` sublinear objective decay (both unconditionally via Klein's inequality and under `∑ j, b j ≤ ∑ i, a i`), fixed-point equations and positive marginal structure of joint KL minimizers, and entrywise Csiszár–Tusnády convergence under arbitrary, approximately scalable, and exactly scalable nonnegative kernels under standard Lean axioms.

**Main declarations**

- `Matrix.relEntropy_sinkhornPair_add_relEntropy`, `Matrix.relEntropy_sinkhornPair_succ_snd_le`, `Matrix.relEntropy_sinkhornPair_add_succ_snd_le`, `Matrix.extRelEntropy_sinkhornPair_add_succ_snd_le`: Csiszár–Tusnády three-, four-, and five-point properties.
- `Matrix.antitone_relEntropy_sinkhornPair`, `Matrix.mul_relEntropy_sinkhornPair_sub_le`, `Matrix.relEntropy_sinkhornPair_sub_le_div_of_isMinOn`, `Matrix.relEntropy_sinkhornPair_sub_le_div_of_sum_le`: monotonicity and `O(1 / ℓ)` sublinear objective decay.
- `Matrix.eq_zero_iff_and_scale_eq_of_isMinOn_extRelEntropy_prod`, `Matrix.exists_isMinOn_and_tendsto_sinkhornPair`, `Matrix.exists_unique_isMinOn_and_tendsto_sinkhornPair_of_approxScalable`, `Matrix.IsDiagonalScaling.tendsto_sinkhornPair`: Csiszár–Tusnády fixed-point and convergence theorems.

**Literature-linked results**

- *theorem, exact match* — Csiszár-Tusnády five-point property and O(1/l) Sinkhorn KL convergence to diagonal matrix scalings. (23 declarations; Sinkhorn & Knopp 1967; Berman & Plemmons 1994)

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Sinkhorn & Knopp 1967](https://doi.org/10.2140/pjm.1967.21.343), *Concerning nonnegative matrices and doubly stochastic matrices*; [Berman & Plemmons 1994](https://doi.org/10.1137/1.9781611971262), *Nonnegative Matrices in the Mathematical Sciences*


### Extended Lieb Power Concavity and Ando's Joint Convexity Theorem

`PaperLib.Analysis.Matrix.AndoConvexity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Matrix/AndoConvexity.lean) · 23 public theorems · 3 definitions · 1,450 lines

For finite-dimensional positive definite matrices over an `RCLike` scalar field `𝕜` ($\mathbb{R}$ or $\mathbb{C}$), this module establishes:

1. **Extended Lieb's power concavity theorem**: for any fixed matrix $K$ and real exponents $p, q \ge 0$ with $p + q \le 1$, the trace functionals $(X, Y) \mapsto \mathrm{Re}\,\mathrm{tr}(X^p K^* Y^q K)$ and $(X, Y) \mapsto \mathrm{Re}\,\mathrm{tr}(K^* X^p K Y^q)$ are jointly concave on pairs of positive definite matrices.
2. **Ando's joint convexity theorem (Ando 1979, Corollary 6.3)**: for any fixed matrix $K$, both trace functionals $(X, Y) \mapsto \mathrm{Re}\,\mathrm{tr}(X^p K^* Y^q K)$ and $(X, Y) \mapsto \mathrm{Re}\,\mathrm{tr}(K^* X^p K Y^q)$ are jointly convex on pairs of positive definite matrices in all three Ando regimes:
- **Regime 1** ($-1 \le p \le 0$, $-1 \le q \le 0$): proved at $(-1, -1)$ via twice differentiating along positive definite line segments and factoring the second derivative into a sum of Gram traces, then extended to $(-1, q)$ and $(p, q)$ via Bochner integral representations from `Real.rpowIntegrand₀₁`.
- **Regime 2** ($-1 \le p \le 0$, $1 - p \le q \le 2$): proved at $p = 0$ via Loewner convexity on $[1, 2]$, along the edge $q = 1 - p$ via a Kronecker quadratic-over-linear Bochner integral representation (with $(p, q) = (-1, 2)$ directly via `Matrix.convexOn_quadOverLin`), and in the interior $1 - p < q \le 2$ by combining operator concavity on $[0, 1]$, Loewner antitonicity on $[-1, 0]$, and the edge bound.
- **Regime 2'** ($-1 \le q \le 0$, $1 - q \le p \le 2$): deduced from Regime 2 by trace cyclicity and $K \mapsto K^*$.
3. **Concrete `2 × 2` witnesses and sharpness counterexamples**: non-commuting positive definite witnesses for extended Lieb and Ando Regimes 1 and 2, together with sharp `2 × 2` counterexamples showing failure of convexity outside Ando's region at $(p, q) = (-1/2, 1)$ and $(p, q) = (0, 3)$.

**Main declarations**

- `Matrix.jointConcave_re_trace_rpow_mul_rpow_of_add_le_one`, `Matrix.concaveOn_re_trace_rpow_mul_rpow_of_add_le_one`, `Matrix.jointConcave_re_trace_conj_rpow_mul_rpow_of_add_le_one`, `Matrix.concaveOn_re_trace_conj_rpow_mul_rpow_of_add_le_one`.
- `Matrix.jointConvex_re_trace_rpow_mul_rpow_neg`, `Matrix.convexOn_re_trace_rpow_mul_rpow_neg`, `Matrix.jointConvex_re_trace_conj_rpow_mul_rpow_neg`, `Matrix.convexOn_re_trace_conj_rpow_mul_rpow_neg`.
- `Matrix.jointConvex_re_trace_rpow_mul_rpow_neg_pos`, `Matrix.convexOn_re_trace_rpow_mul_rpow_neg_pos`, `Matrix.jointConvex_re_trace_conj_rpow_mul_rpow_neg_pos`, `Matrix.convexOn_re_trace_conj_rpow_mul_rpow_neg_pos`.
- `Matrix.jointConvex_re_trace_rpow_mul_rpow_pos_neg`, `Matrix.convexOn_re_trace_rpow_mul_rpow_pos_neg`, `Matrix.jointConvex_re_trace_conj_rpow_mul_rpow_pos_neg`, `Matrix.convexOn_re_trace_conj_rpow_mul_rpow_pos_neg`.
- `Matrix.convexOn_re_trace_rpow_mul_rpow_ando`, `Matrix.convexOn_re_trace_conj_rpow_mul_rpow_ando`.
- `Matrix.lieb_general_witness_fin_two`, `Matrix.ando_neg_convexity_witness_fin_two`, `Matrix.ando_neg_pos_convexity_witness_fin_two`, `Matrix.not_convexOn_re_trace_rpow_mul_rpow_neg_half_one_fin_two`, `Matrix.not_convexOn_re_trace_rpow_mul_rpow_zero_three_fin_two`.

**Literature-linked results**

- *theorem, exact match* — Extended Lieb power concavity and Ando's joint convexity theorem for positive definite trace functionals. (23 declarations; Ando 1979; Lieb 1973)

**Sources**: [Bhatia 1997](https://doi.org/10.1007/978-1-4612-0653-8), *Matrix Analysis*; [Ando 1979](https://doi.org/10.1016/0024-3795(79)90179-4), *Concavity of certain maps on positive definite matrices and applications to Hadamard products*; [Lieb 1973](https://doi.org/10.1016/0001-8708(73)90011-x), *Convex trace functions and the Wigner-Yanase-Dyson conjecture*


### Araki–Yamagami Hilbert–Schmidt Perturbation, Square-Root Trace Monotonicity, and Trace AM–GM

`PaperLib.Analysis.Matrix.ArakiYamagami` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Matrix/ArakiYamagami.lean) · 15 public theorems · 1 definitions · 935 lines

For finite matrices over `𝕜 ∈ {ℝ, ℂ}` (`[RCLike 𝕜]`), this module establishes:

1. **Hermitian Araki–Yamagami inequality**: `‖cfc (abs : ℝ → ℝ) A - cfc (abs : ℝ → ℝ) B‖ ≤ ‖A - B‖` in the Frobenius (Hilbert–Schmidt) norm for Hermitian matrices `A, B`.
2. **Rectangular Araki–Yamagami inequality**: `‖cfc Real.sqrt (Xᴴ * X) - cfc Real.sqrt (Yᴴ * Y)‖ ^ 2 ≤ 2 * ‖X - Y‖ ^ 2` and `‖cfc Real.sqrt (Xᴴ * X) - cfc Real.sqrt (Yᴴ * Y)‖ ≤ √2 * ‖X - Y‖` via the Jordan–Wielandt Hermitian block dilation.
3. **Two-fiber Stiefel increment bound**: for positive semidefinite `P, Q` and coisometries `W * Wᴴ = 1`, `V * Vᴴ = 1`, `‖Wᴴ * P * W - Vᴴ * Q * V‖ ^ 2 ≤ 2 * ‖P * W - Q * V‖ ^ 2`.
4. **Positive-semidefinite square-root trace monotonicity and nuclear norm bridge**: `A ≤ B → RCLike.re (cfc Real.sqrt A).trace ≤ RCLike.re (cfc Real.sqrt B).trace` (and real specialization), together with `RCLike.re (cfc Real.sqrt (Xᴴ * X)).trace = nuclear 𝕜 _ _ (toEuclideanLin X)`.
5. **Weighted trace AM–GM inequality and variational infimum**: for complex positive semidefinite `C, D` and positive definite `Z`, `2 * Complex.re (cfc Real.sqrt (cfc Real.sqrt C * D * cfc Real.sqrt C)).trace ≤ Complex.re (C * Z).trace + Complex.re (D * Z⁻¹).trace`, with equality upon taking the infimum over all `Z > 0`.
6. **Concrete `Fin 2` witnesses** on non-diagonal, non-commuting matrices.

**Main declarations**

- `Matrix.PosSemidef.cfc_sqrt_eq_cfcSqrt`, `Matrix.PosSemidef.cfc_sqrt_sq_self`: interoperability between `cfc Real.sqrt` and `CFC.sqrt` on the positive semidefinite cone.
- `Matrix.IsHermitian.frobeniusNorm_cfc_abs_sub_le`: Hermitian Araki–Yamagami Frobenius bound.
- `Matrix.sq_frobeniusNorm_cfc_sqrt_sub_le`, `Matrix.frobeniusNorm_cfc_sqrt_sub_le`: rectangular Araki–Yamagami squared and linear Frobenius bounds.
- `Matrix.PosSemidef.sq_frobeniusNorm_mul_sub_mul_le`: two-fiber Stiefel increment bound.
- `Matrix.PosSemidef.re_trace_cfc_sqrt_mono`, `Matrix.PosSemidef.trace_cfc_sqrt_mono`, `Matrix.re_trace_cfc_sqrt_conjTranspose_mul_eq`: square-root trace monotonicity and nuclear norm identity.
- `Matrix.PosSemidef.two_mul_re_trace_cfc_sqrt_le_re_trace_add`, `Matrix.PosSemidef.re_trace_cfc_sqrt_eq_sInf`: weighted trace AM–GM inequality and variational infimum representation.
- `Matrix.exists_hermitian_arakiYamagami_witness_finTwo`, `Matrix.exists_rect_arakiYamagami_witness_finTwo`, `Matrix.exists_trace_cfc_sqrt_mono_witness_finTwo`, `Matrix.exists_weighted_trace_amgm_witness_finTwo`: concrete `Fin 2` non-vacuity witnesses.

**Literature-linked results**

- *theorem, exact match* — Hermitian and rectangular Araki-Yamagami Hilbert-Schmidt perturbation inequalities and trace AM-GM. (15 declarations; Araki & Yamagami 1981; Lieb 1973)

**Sources**: [Simon 2010](https://doi.org/10.1090/surv/120), *Trace Ideals and Their Applications*; [Araki & Yamagami 1981](https://doi.org/10.1007/bf01941801), *An inequality for Hilbert-Schmidt norm*; [Lieb 1973](https://doi.org/10.1016/0001-8708(73)90011-x), *Convex trace functions and the Wigner-Yanase-Dyson conjecture*


### Ascending Eigenvalues and Spectral Cones

`PaperLib.Analysis.Matrix.AscendingEigenvalues` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Matrix/AscendingEigenvalues.lean) · 48 public theorems · 5 definitions · 699 lines

This module develops spectral identities, diagonalization, and spectral cones for Hermitian and real symmetric matrices on top of the ascending eigenvalue enumeration `Matrix.IsHermitian.eigenvaluesInc` from `PaperLib.Analysis.Matrix.Interlacing`:

1. **Hermitian ascending eigenvalue API (`Matrix.IsHermitian.eigenvaluesInc`)**: multiset agreement, characteristic-polynomial factorization and uniqueness, trace and squared Frobenius norm identities, unitary conjugation invariance (`Matrix.IsHermitian.conj_unitary`, `Matrix.IsHermitian.conj_unitary'`), continuity, and unitary/orthogonal ascending diagonalization (`exists_unitaryGroup_eq_conj_diagonal_eigenvaluesInc`, `Matrix.IsSymm.exists_orthogonalGroup_eq_conj_diagonal_eigenvaluesInc`).
2. **Real symmetric ascending eigenvalues (`selfAdjoint.diagonal`, `selfAdjoint.conjOrthogonal`, `Matrix.symmEigAsc`)**: diagonal embedding and orthogonal conjugation equivalence on `selfAdjoint.submodule ℝ (Matrix (Fin n) (Fin n) ℝ)`, together with `Matrix.symmEigAsc` landing in `EuclideanSpace ℝ (Fin n)`, orthogonal invariance, diagonal evaluation, real spectral factorization, and `1`-Lipschitz continuity via the Hoffman–Wielandt inequality.
3. **Spectral cones (`Matrix.monotoneCone`, `Matrix.strictMonoCone`)**: convexity, closedness/openness, adjacent-step characterizations, and exact surjectivity `Set.range (Matrix.symmEigAsc n) = Matrix.monotoneCone n`.

**Main declarations**

- `Matrix.IsHermitian.map_eigenvaluesInc_eq_map_eigenvalues₀`, `Matrix.IsHermitian.map_eigenvaluesInc_eq_map_eigenvalues`, `Matrix.IsHermitian.roots_charpoly_eq_eigenvaluesInc`, `Matrix.IsHermitian.charpoly_eq_prod_eigenvaluesInc`, `Matrix.IsHermitian.sum_eigenvaluesInc_eq_trace`, `Matrix.IsHermitian.sum_eigenvaluesInc_eq_trace_real`, `Matrix.IsHermitian.sum_sq_eigenvaluesInc_eq_frobenius_norm_sq`, `Matrix.IsHermitian.eigenvaluesInc_eq_iff_charpoly_eq`, `Matrix.IsHermitian.conj_unitary`, `Matrix.IsHermitian.conj_unitary'`, `Matrix.IsHermitian.eigenvaluesInc_conj_unitary`, `Matrix.IsHermitian.eigenvaluesInc_conj_unitary'`, `Matrix.IsHermitian.continuous_eigenvaluesInc`, `Matrix.IsHermitian.exists_unitaryGroup_eq_conj_diagonal_eigenvaluesInc`, `Matrix.IsSymm.exists_orthogonalGroup_eq_conj_diagonal_eigenvaluesInc`.
- `selfAdjoint.diagonal` (`diagonal_def`, `coe_diagonal`) and `selfAdjoint.conjOrthogonal` (`conjOrthogonal_def`, `coe_conjOrthogonal`, `coe_conjOrthogonal_symm`).
- `Matrix.symmEigAsc` (`symmEigAsc_def`, `symmEigAsc_apply`), `monotone_symmEigAsc`, `sum_symmEigAsc_eq_trace`, `norm_sq_symmEigAsc_eq_norm_sq`, `charpoly_eq_prod_symmEigAsc`, `roots_charpoly_eq_symmEigAsc`, `symmEigAsc_eq_iff_charpoly_eq`, `symmEigAsc_conjOrthogonal`, `symmEigAsc_selfAdjoint_diagonal_of_monotone`, `symmEigAsc_diagonal_of_monotone`, `exists_orthogonalGroup_eq_conj_diagonal_symmEigAsc`, `lipschitzWith_symmEigAsc`, `continuous_symmEigAsc`.
- `Matrix.monotoneCone` (`monotoneCone_def`, `mem_monotoneCone_iff`), `convex_monotoneCone`, `isClosed_monotoneCone`, `mem_monotoneCone_iff_forall_succ`, `symmEigAsc_mem_monotoneCone`, `surjOn_symmEigAsc_monotoneCone`, `range_symmEigAsc`.
- `Matrix.isOpen_strictMonoCone`, `Matrix.strictMonoCone` (`coe_strictMonoCone`, `mem_strictMonoCone_iff`), `convex_strictMonoCone`, `mem_strictMonoCone_iff_forall_succ`, `strictMonoCone_subset_monotoneCone`.

**Literature-linked results**

- *theorem, close match* — Ascending eigenvalue trace, characteristic polynomial, and unitary conjugation identities. (48 declarations; Bhatia 1997; Marshall, Olkin & Arnold 2010)

**Sources**: [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Bhatia 1997](https://doi.org/10.1007/978-1-4612-0653-8), *Matrix Analysis*; [Kahan 1975](https://doi.org/10.1090/s0002-9939-1975-0369394-5), *Spectra of nearly Hermitian matrices*; [Marshall, Olkin & Arnold 2010](https://doi.org/10.1007/978-0-387-68276-1), *Inequalities: Theory of Majorization and Its Applications*


### Affine Shifts, Ascending Weyl Inequalities, and Spectral Power Convergence

`PaperLib.Analysis.Matrix.AscendingWeyl` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Matrix/AscendingWeyl.lean) · 42 public theorems · 1 definitions · 846 lines

For finite Hermitian matrices over `[RCLike 𝕜]`, this module extends the ascending eigenvalue enumeration `Matrix.IsHermitian.eigenvaluesInc` in three directions:

1. **Affine shifts and scalar multiples**: Hermiticity closure and exact ascending eigenvalue formulas for `0`, `1`, `(c : 𝕜) • 1`, `(c : 𝕜) • A`, `(c₁ : 𝕜) • 1 + (c₂ : 𝕜) • A`, and `(c₁ : 𝕜) • 1 - (c₂ : 𝕜) • A` (accounting for order preservation when `0 ≤ c₂` versus index reversal `Fin.rev` when `c₂ ≤ 0`), together with cast-free specializations over `ℝ`.
2. **Ascending Weyl additive inequalities and finite-sum extremal bounds**: upper and lower Weyl perturbation inequalities for `A + B` in ascending order, two-matrix extremal corollaries, and subadditivity of the largest ascending eigenvalue / superadditivity of the smallest ascending eigenvalue across arbitrary `Finset` and `Fintype` sums of Hermitian matrices.
3. **Spectral power convergence under a simple dominant eigenvalue `1`**: for a real symmetric matrix `C` on a nonempty finite index type with unit eigenvector `u` (`C *ᵥ u = u`, `u ⬝ᵥ u = 1`), largest eigenvalue `1`, and strict spectral gap `|λₖ(C)| < 1` for all `k ≠ card ι - 1`, the matrix powers `C ^ t` converge as `t → ∞` to the rank-one projection `Matrix.vecMulVec u u` (and to `(1 / card ι) • J` when `C *ᵥ 1 = 1`), together with `Fin 2` strict-inequality, positive-convergence, and spectral-gap sharpness witnesses.

**Main declarations**

- `IsHermitian.real_smul`, `IsHermitian.real_smul_one`, `IsHermitian.real_smul_one_sub_real_smul`, `IsHermitian.real_smul_one_add_real_smul`, `IsHermitian.smul_real`, `IsHermitian.smul_one_real`, `IsHermitian.smul_one_sub_smul_real`, `IsHermitian.smul_one_add_smul_real`: Hermiticity closure under real scalar multiples and real affine combinations with the identity matrix.
- `IsHermitian.eigenvaluesInc_smul_one_add_of_nonneg`, `IsHermitian.eigenvaluesInc_smul_one_add_of_nonpos`, `IsHermitian.eigenvaluesInc_smul_one_sub_of_nonneg`, `IsHermitian.eigenvaluesInc_smul_one_sub_of_nonpos`, `IsHermitian.eigenvaluesInc_smul_one_sub_of_neg`, `IsHermitian.eigenvaluesInc_real_smul_of_nonneg`, `IsHermitian.eigenvaluesInc_real_smul_of_nonpos`, `IsHermitian.eigenvaluesInc_real_smul_one`, `IsHermitian.eigenvaluesInc_zero`, `IsHermitian.eigenvaluesInc_one`: ascending eigenvalue formulas over `[RCLike 𝕜]`, with real specializations `IsHermitian.eigenvaluesInc_smul_one_real`, `IsHermitian.eigenvaluesInc_smul_real_of_nonneg`, `IsHermitian.eigenvaluesInc_smul_real_of_nonpos`, `IsHermitian.eigenvaluesInc_smul_one_add_real_of_nonneg`, `IsHermitian.eigenvaluesInc_smul_one_add_real_of_nonpos`, `IsHermitian.eigenvaluesInc_smul_one_sub_real_of_nonneg`, `IsHermitian.eigenvaluesInc_smul_one_sub_real_of_nonpos`, and `IsHermitian.eigenvaluesInc_smul_one_sub_real_of_neg`.
- `IsHermitian.eigenvaluesInc_add_le`, `IsHermitian.le_eigenvaluesInc_add`, `IsHermitian.eigenvaluesInc_last_add_le`, `IsHermitian.add_eigenvaluesInc_zero_le`, `isHermitian_sum`, `IsHermitian.eigenvaluesInc_last_sum_le`, `IsHermitian.sum_eigenvaluesInc_zero_le`, `IsHermitian.eigenvaluesInc_last_sum_attach_le`, `IsHermitian.sum_attach_eigenvaluesInc_zero_le`, `IsHermitian.eigenvaluesInc_last_fintype_sum_le`, `IsHermitian.fintype_sum_eigenvaluesInc_zero_le`: ascending Weyl additive inequalities and finite-sum extremal eigenvalue bounds.
- `IsHermitian.tendsto_pow_vecMulVec_of_simple_eigenvalue_one`, `IsHermitian.tendsto_pow_const_of_mulVec_one`: spectral power convergence to rank-one outer products and uniform averaging matrices.
- `exists_strict_eigenvaluesInc_add_lt_fin_two`, `exists_tendsto_pow_const_fin_two`, `exists_not_tendsto_pow_swap_fin_two`: concrete `Fin 2` non-vacuity and sharpness witnesses.

**Literature-linked results**

- *theorem, exact match* — Affine eigenvalue shifts, ascending Weyl inequalities, and spectral convergence bounds. (42 declarations; Horn 1962; Horn & Johnson 2012)

**Sources**: [Bhatia 1997](https://doi.org/10.1007/978-1-4612-0653-8), *Matrix Analysis*; [Horn 1962](https://doi.org/10.2140/pjm.1962.12.225), *Eigenvalues of sums of Hermitian matrices*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*


### Matrix $\varphi_1$ Function and Augmented Block Matrix Exponentials

`PaperLib.Analysis.Matrix.AugmentedExponential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Matrix/AugmentedExponential.lean) · 17 public theorems · 2 definitions · 397 lines

The entire matrix function $\varphi_1(B) = \sum_{k=0}^\infty \frac{1}{(k+1)!} B^k$ and Saad's augmented block-matrix exponential identity for upper-triangular block matrices with vanishing bottom rows: $$\exp\begin{pmatrix} B & C \\ 0 & 0 \end{pmatrix} = \begin{pmatrix} \exp(B) & \varphi_1(B) C \\ 0 & I \end{pmatrix}.$$

**Main declarations**

- `NormedSpace.phiOne`: the entire $\varphi_1$ function on a topological $\mathbb{R}$-algebra.
- `NormedSpace.mul_phiOne`, `NormedSpace.phiOne_mul`: fundamental identities $a \varphi_1(a) = \varphi_1(a) a = \exp(a) - 1$.
- `NormedSpace.hasDerivAt_smul_phiOne`: $\frac{\mathrm{d}}{\mathrm{d}t}(t \varphi_1(t a)) = \exp(t a)$.
- `Matrix.phiOne`, `Matrix.exp_fromBlocks_zero_row`: Saad's block-matrix exponential formula (Y. Saad, *SIAM J. Numer. Anal.* 29(1) (1992), 209–228, Theorem 2.1).
- `Matrix.exp_fromBlocks_zero_row_mul`: composition of two augmented block exponentials.
- `Matrix.hasDerivAt_exp_mulVec_add_phiOne`: variation-of-constants solution formula for affine linear ordinary differential equations $\dot{x} = B x + c$.

**Literature-linked results**

- *theorem, exact match* — Power-series algebraic identities and augmented upper-triangular block exponential formula. (17 declarations; Saad 1992; Saad 2003)

**Sources**: [Higham 2008](https://doi.org/10.1137/1.9780898717778), *Functions of Matrices*; [Saad 1992](https://doi.org/10.1137/0729014), *Analysis of Some Krylov Subspace Approximations to the Matrix Exponential Operator*; [Sidje 1998](https://doi.org/10.1145/285861.285868), *Expokit*; [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*


### Complex Autonne--Takagi Factorization and Skew-Hermitian Ordered Diagonalization

`PaperLib.Analysis.Matrix.AutonneTakagi` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Matrix/AutonneTakagi.lean) · 22 public theorems · 2 definitions · 910 lines

This module develops the complex Autonne--Takagi factorization for complex symmetric matrices (`Aᵀ = A`) and ordered unitary diagonalization for complex skew-Hermitian matrices (`Mᴴ = -M`).

**Main declarations**

- `Matrix.IsSymm.exists_unit_mulVec_conj_eq_smul`: existence of a unit Takagi vector and nonnegative singular value for any nonempty complex symmetric `Fin n × Fin n` matrix.
- `Matrix.IsSymm.exists_unitaryGroup_transpose_mul_mul_eq_diagonal`: Autonne--Takagi unitary congruence diagonalization on arbitrary finite index types.
- `Matrix.IsSymm.exists_unitaryGroup_transpose_mul_mul_eq_diagonal_monotone`: ordered Autonne--Takagi diagonalization with `Monotone d`.
- `Matrix.isSymm_of_unitaryGroup_transpose_mul_mul_eq_diagonal`, `Matrix.IsSymm.exists_unitaryGroup_conj_mul_diagonal_mul_conjTranspose`, `Matrix.IsSymm.exists_unitaryGroup_conj_mul_diagonal_mul_conjTranspose_monotone`, `Matrix.IsSymm.exists_unitaryGroup_mul_diagonal_mul_transpose`, `Matrix.IsSymm.exists_unitaryGroup_mul_diagonal_mul_transpose_monotone`, `Matrix.isSymm_iff_exists_unitaryGroup_transpose_mul_mul_eq_diagonal`, `Matrix.isSymm_iff_exists_unitaryGroup_conj_mul_diagonal_mul_conjTranspose`, `Matrix.IsSymm.conjTranspose_mul_self_of_unitaryGroup_transpose_mul_mul_eq_diagonal`, `Matrix.IsSymm.eq_of_unitaryGroup_transpose_mul_mul_eq_diagonal_monotone`: factorization variants, `IsSymm` equivalences, relation to `Aᴴ * A`, and uniqueness of the monotone Takagi diagonal.
- `Matrix.exists_unitaryGroup_mul_mul_conjTranspose_eq_diagonal_I`, `Matrix.exists_unitaryGroup_mul_mul_conjTranspose_eq_diagonal_I_monotone`, `Matrix.exists_unitaryGroup_conjTranspose_mul_mul_eq_diagonal_I_monotone`, `Matrix.conjTranspose_eq_neg_of_unitaryGroup_mul_mul_conjTranspose_eq_diagonal_I`, `Matrix.conjTranspose_eq_neg_iff_exists_unitaryGroup_mul_mul_conjTranspose_eq_diagonal_I`, `Matrix.eq_of_unitaryGroup_mul_mul_conjTranspose_eq_diagonal_I_monotone`: unitary diagonalization of skew-Hermitian matrices with monotone purely imaginary spectrum and uniqueness of the ordered eigenvalues.
- `Matrix.exists_autonneTakagi_nondiag_complex_fin_two`, `Matrix.exists_not_isSymm_autonneTakagi_fin_two`, `Matrix.exists_skewHermitian_nondiag_fin_two`, `Matrix.exists_not_skewHermitian_diag_I_fin_two`: non-vacuity and sharpness witnesses on `Fin 2`.

**Literature-linked results**

- *theorem, exact match* — Complex symmetric Autonne-Takagi unitary factorization and skew-Hermitian ordered normal form. (22 declarations; Horn & Johnson 1985; Bernstein 2009)

**Sources**: [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Horn & Johnson 1985](https://doi.org/10.1017/cbo9780511810817), *Matrix Analysis*; [Bernstein 2009](https://doi.org/10.1515/9781400833344), *Matrix Mathematics*


### Exact $2 \times 2$ Hermitian Spectral Gaps, Avoided Crossings, and $O(\theta^2)$ Stability

`PaperLib.Analysis.Matrix.AvoidedCrossing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Matrix/AvoidedCrossing.lean) · 38 public theorems · 6 definitions · 1,480 lines

This module develops exact $2 \times 2$ Hermitian eigenvalue formulas, avoided-crossing eigenbasis alignment, inverse-gap $1 / \theta$ perturbation scaling, two-dimensional subspace compressions, and $O(\theta^2)$ perturbative spectral-gap stability for $n \times n$ Hermitian matrices.

**Main definitions**

- `PaperLib.Matrix.hermitianTwoByTwo`: canonical $2 \times 2$ complex Hermitian matrix with real diagonal entries and off-diagonal coupling.
- `PaperLib.Matrix.hermitianTwoByTwoTopEigval`, `PaperLib.Matrix.hermitianTwoByTwoBotEigval`: exact top and bottom eigenvalues of `PaperLib.Matrix.hermitianTwoByTwo`.
- `PaperLib.Matrix.avoidedCrossingEigvecPos`, `PaperLib.Matrix.avoidedCrossingEigvecNeg`: aligned orthonormal eigenvectors for equal-diagonal $2 \times 2$ avoided crossings.
- `PaperLib.Matrix.pairFrameMatrix`: $n \times 2$ isometric frame matrix formed from an orthonormal pair of vectors.

**Main results**

- `PaperLib.Matrix.hermitianTwoByTwo_def`, `PaperLib.Matrix.hermitianTwoByTwo_apply`, `PaperLib.Matrix.isHermitian_hermitianTwoByTwo`, `PaperLib.Matrix.hermitianTwoByTwo_charpoly`, `PaperLib.Matrix.hermitianTwoByTwo_eigenvalues₀`, `PaperLib.Matrix.hermitianTwoByTwo_eigenvalues_gap`, `PaperLib.Matrix.hermitianTwoByTwo_eigenvalues_gap_of_diag_eq`: exact $2 \times 2$ Hermiticity, characteristic polynomial, eigenvalues, and spectral gaps.
- `PaperLib.Matrix.avoidedCrossingTwoByTwo_gap`, `PaperLib.Matrix.avoidedCrossingTwoByTwo_gap_of_diag_eq`, `PaperLib.Matrix.orthonormal_avoidedCrossingEigvec`, `PaperLib.Matrix.inner_avoidedCrossingEigvec_breaking_eq_zero`, `PaperLib.Matrix.inner_avoidedCrossingEigvec_diagonal`, `PaperLib.Matrix.avoidedCrossing_perturbation_ratio_eq`, `PaperLib.Matrix.avoidedCrossing_perturbation_ratio_eq_of_pos`: avoided-crossing gap, explicit aligned eigenbasis, vanishing symmetry-breaking matrix element, and exact $1 / \theta$ inverse-gap scaling.
- `PaperLib.Matrix.twoByTwoCompression_eq`, `PaperLib.Matrix.twoByTwoCompression_gap`, `PaperLib.Matrix.twoByTwoCompression_gap_eq_two_mul_iff`, `PaperLib.Matrix.blockPerturbedTwoByTwo_eigenvalues_gap_bound`, `PaperLib.Matrix.twoByTwoAvoidedCrossing_o_sq_gap_bound`: general $n \times n$ two-dimensional restriction and $O(\theta^2)$ perturbative gap stability.
- `PaperLib.Matrix.avoidedCrossing_equalDiag_witness_finTwo`, `PaperLib.Matrix.avoidedCrossing_unequalDiag_witness_finTwo`: concrete `Fin 2` equal- and unequal-diagonal witnesses.

**Literature-linked results**

- *theorem, close match* — Exact gap lower bounds, derivative identities, and smooth eigenvector-rotation rates across avoided eigenvalue crossings. (38 declarations; Rogers 1970; Murthy & Haftka 1988)

**Sources**: [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Parlett 1998](https://doi.org/10.1137/1.9781611971163), *The Symmetric Eigenvalue Problem*; [Rogers 1970](https://doi.org/10.2514/3.5795), *Derivatives of eigenvalues and eigenvectors*; [Murthy & Haftka 1988](https://doi.org/10.1002/nme.1620260202), *Derivatives of eigenvalues and eigenvectors of a general complex matrix*


### Finite Two-Dimensional BTTB Symbol Matrices: Core Definitions and Kronecker Structure

`PaperLib.Analysis.Matrix.BTTBSymbol.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Matrix/BTTBSymbol/Basic.lean) · 56 public theorems · 6 definitions · 1,041 lines

For finite grid dimensions `N₁ N₂ : ℕ`, this module defines complex and real symmetric two-dimensional block-Toeplitz-Toeplitz-Block (BTTB) matrices `Matrix.bttbSymbol N₁ N₂ b` and `Matrix.realBTTBSymbol N₁ N₂ f` generated by symbols on `[-π, π] × [-π, π]`. It establishes Hermitian symmetry, block-Toeplitz and Toeplitz-block structure, algebraic linearity on continuous symbols, joint and separate evenness bridges, separable Kronecker product factorizations, and Kronecker shift decompositions.

**Main declarations**

- `Matrix.bttbSymbol`, `Matrix.bttbSymbol_def`, `Matrix.bttbSymbol_apply`, `Matrix.realBTTBSymbol`, `Matrix.realBTTBSymbol_def`, `Matrix.realBTTBSymbol_apply`.
- `Matrix.isSymm_realBTTBSymbol`, `Matrix.isHermitian_realBTTBSymbol`, `Matrix.conjTranspose_bttbSymbol_conj`, `Matrix.isHermitian_bttbSymbol_of_real`, `Matrix.isHermitian_bttbSymbol_ofReal`, `Matrix.isBlockToeplitz_bttbSymbol`, `Matrix.isBlockToeplitz_realBTTBSymbol`, `Matrix.isBlockToeplitz_reindex_prodComm_bttbSymbol`, `Matrix.isBlockToeplitz_reindex_prodComm_realBTTBSymbol`, `Matrix.bttbSymbol_diag`, `Matrix.realBTTBSymbol_diag`.
- `Matrix.bttbSymbol_zero`, `Matrix.bttbSymbol_const`, `Matrix.bttbSymbol_add`, `Matrix.bttbSymbol_add_of_continuous`, `Matrix.bttbSymbol_sub`, `Matrix.bttbSymbol_sub_of_continuous`, `Matrix.bttbSymbol_smul`, `Matrix.bttbSymbol_neg`, `Matrix.bttbSymbol_congr_eqOn`, `Matrix.realBTTBSymbol_zero`, `Matrix.realBTTBSymbol_const`, `Matrix.realBTTBSymbol_add`, `Matrix.realBTTBSymbol_add_of_continuous`, `Matrix.realBTTBSymbol_sub`, `Matrix.realBTTBSymbol_sub_of_continuous`, `Matrix.realBTTBSymbol_smul`, `Matrix.realBTTBSymbol_neg`, `Matrix.realBTTBSymbol_congr_eqOn`, `Matrix.bttbSymbol_ofReal_eq_map_realBTTBSymbol`, `Matrix.bttbSymbol_ofReal_eq_map_realBTTBSymbol_of_continuous`, `Matrix.bttbSymbol_ofReal_eq_map_realBTTBSymbol_of_even_sep`.
- `Matrix.bttbSymbol_mul_eq_kronecker`, `Matrix.bttbSymbol_fst_eq_kronecker_one`, `Matrix.bttbSymbol_snd_eq_one_kronecker`, `Matrix.realBTTBSymbol_mul_eq_kronecker_of_even`, `Matrix.realBTTBSymbol_mul_eq_kronecker_of_even_of_continuous`, `Matrix.realBTTBSymbol_fst_eq_kronecker_one`, `Matrix.realBTTBSymbol_snd_eq_one_kronecker`, `Matrix.realBTTBSymbol_snd_eq_one_kronecker_of_continuous`, `Matrix.toeplitzShift`, `Matrix.realBTTBSymbolBlock`, `Matrix.realBTTBSymbol_eq_sum_kronecker`, `Matrix.realBTTBSymbol_eq_kronecker_shift_powers`, `Matrix.realBTTBSymbol_eq_double_sum_kronecker`.

**Literature-linked results**

- *theorem, related* — Theorems proved under standard Lean axioms in Finite Two-Dimensional BTTB Symbol Matrices: Core Definitions and Kronecker Structure. (25 declarations; Widom 1974; Miranda & Tilli 2000; Kamm & Nagy 2000)
- *theorem, related* — Theorems proved under standard Lean axioms in Finite Two-Dimensional BTTB Symbol Matrices: Core Definitions and Kronecker Structure. (25 declarations; Widom 1974; Miranda & Tilli 2000; Kamm & Nagy 2000)
- *theorem, related* — Theorems proved under standard Lean axioms in Finite Two-Dimensional BTTB Symbol Matrices: Core Definitions and Kronecker Structure. (6 declarations; Widom 1974; Miranda & Tilli 2000; Kamm & Nagy 2000)

**Sources**: [Böttcher & Silbermann 1999](https://doi.org/10.1007/978-1-4612-1426-7), *Introduction to Large Truncated Toeplitz Matrices*; [Böttcher & Grudsky 2005](https://doi.org/10.1137/1.9780898717853), *Spectral Properties of Banded Toeplitz Matrices*; [Widom 1974](https://doi.org/10.1016/0001-8708(74)90072-3), *Asymptotic behavior of block Toeplitz matrices and determinants*; [Miranda & Tilli 2000](https://doi.org/10.1137/s0895479896313036), *Asymptotic Spectra of Hermitian Block Toeplitz Matrices and Preconditioning Results*; [Kamm & Nagy 2000](https://doi.org/10.1137/s0895479898345540), *Optimal Kronecker Product Approximation of Block Toeplitz Matrices*


### Finite Two-Dimensional BTTB Matrices: Quadratic Forms, Spectral Bounds, and Witnesses

`PaperLib.Analysis.Matrix.BTTBSymbol.Spectral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Matrix/BTTBSymbol/Spectral.lean) · 35 public theorems · 3 definitions · 1,131 lines

Building on `PaperLib.Analysis.Matrix.BTTBSymbol.Basic`, this module develops bivariate trigonometric polynomials `Matrix.trigPoly2D`, Parseval identities on `[-π, π] × [-π, π]`, exact integral quadratic-form representations for complex and real 2D BTTB matrices, extreme eigenvalue spectral enclosures, Loewner comparison, positive definiteness criteria for nonnegative symbols, the Kronecker-sum factorization of the 2D discrete Laplacian, and concrete `Fin 2 × Fin 2` non-separable sharpness witnesses.

**Main declarations**

- `Matrix.trigPoly2D`, `Matrix.trigPoly2D_def`, `Matrix.trigPoly2D_apply`, `Matrix.trigPoly2D_zero`, `Matrix.trigPoly2D_add`, `Matrix.trigPoly2D_smul`, `Matrix.trigPoly2D_kronecker`, `Matrix.continuous_trigPoly2D_uncurry`, `Matrix.continuous_trigPoly2D`, `Matrix.norm_trigPoly2D_ofReal_neg`, `Matrix.norm_sq_trigPoly2D_ofReal`, `Matrix.parseval_trigPoly2D`, `Matrix.parseval_trigPoly2D_ofReal`, `Matrix.star_dotProduct_mulVec_bttbSymbol`, `Matrix.star_dotProduct_mulVec_bttbSymbol_of_continuous`, `Matrix.dotProduct_mulVec_realBTTBSymbol`, `Matrix.dotProduct_mulVec_realBTTBSymbol_of_continuous`.
- `Matrix.le_minEigenvalue_realBTTBSymbol`, `Matrix.le_minEigenvalue_realBTTBSymbol_of_continuous`, `Matrix.maxEigenvalue_realBTTBSymbol_le`, `Matrix.maxEigenvalue_realBTTBSymbol_le_of_continuous`, `Matrix.minEigenvalue_realBTTBSymbol_le_rayleigh`, `Matrix.posSemidef_realBTTBSymbol_of_nonneg`, `Matrix.posSemidef_realBTTBSymbol_of_nonneg_of_continuous`, `Matrix.dotProduct_mulVec_realBTTBSymbol_mono`, `Matrix.posSemidef_sub_realBTTBSymbol_of_le`, `Matrix.posDef_realBTTBSymbol_of_nonneg_of_pos_on_Ioo`, `Matrix.posDef_realBTTBSymbol_of_nonneg_of_continuous_pos`, `Matrix.posDef_realBTTBSymbol_of_nonneg_of_continuous_pos'`.
- `Matrix.realBTTBSymbol_two_sub_cos_sub_cos`, `Matrix.realBTTBSymbol_four_sub_two_cos_sub_two_cos`, `Matrix.posDef_realBTTBSymbol_two_sub_cos_sub_cos`, `Matrix.realBTTBSymbol_two_two_posDef_witness`, `Matrix.realBTTBSymbol_two_two_indefinite_witness`, `Matrix.realBTTBSymbol_two_two_const_witness`, `Matrix.realBTTBSymbol_two_two_laplacian_witness`.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Finite Two-Dimensional BTTB Matrices: Quadratic Forms, Spectral Bounds, and Witnesses. (25 declarations; Widom 1974; Miranda & Tilli 2000; Kamm & Nagy 2000)
- *theorem, close match* — Theorems proved under standard Lean axioms in Finite Two-Dimensional BTTB Matrices: Quadratic Forms, Spectral Bounds, and Witnesses. (10 declarations; Widom 1974; Miranda & Tilli 2000; Kamm & Nagy 2000)

**Sources**: [Böttcher & Silbermann 1999](https://doi.org/10.1007/978-1-4612-1426-7), *Introduction to Large Truncated Toeplitz Matrices*; [Böttcher & Grudsky 2005](https://doi.org/10.1137/1.9780898717853), *Spectral Properties of Banded Toeplitz Matrices*; [Widom 1974](https://doi.org/10.1016/0001-8708(74)90072-3), *Asymptotic behavior of block Toeplitz matrices and determinants*; [Miranda & Tilli 2000](https://doi.org/10.1137/s0895479896313036), *Asymptotic Spectra of Hermitian Block Toeplitz Matrices and Preconditioning Results*; [Kamm & Nagy 2000](https://doi.org/10.1137/s0895479898345540), *Optimal Kronecker Product Approximation of Block Toeplitz Matrices*


### Balanced Procrustes Alignment and Rank-Constrained PGD Contraction

`PaperLib.Analysis.Matrix.BalancedProcrustes` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Matrix/BalancedProcrustes.lean) · 16 public theorems · 4 definitions · 1,461 lines

Symmetric and asymmetric balanced Procrustes factor alignment bounds (Tu et al., 2016), rank-`r` balanced thin-SVD factor extraction, and rank-constrained projected gradient descent (PGD) Frobenius contraction under the Restricted Isometry Property (RIP) inside `namespace Matrix`.

**Main declarations**

- `Matrix.balancedFactors`, `Matrix.balancedFactors_def`, `Matrix.balancedFactors_mul_transpose_eq_of_rank_le`, `Matrix.frobenius_norm_sub_balancedFactors_le_of_rank_le`: rank-`r` balanced thin-SVD factor extraction `(U_r Σ_r^{1/2}, V_r Σ_r^{1/2})`, exact reconstruction when `M.rank ≤ r`, and Eckart–Young–Mirsky Frobenius optimality among matrices of rank at most `r`.
- `Matrix.symmetric_procrustes_factor_sq_le`: Tu et al. symmetric Procrustes alignment bound `‖X * Q - Xstar‖ ^ 2 ≤ (2 / σ_{r-1}(Xstar) ^ 2) * ‖X * Xᵀ - Xstar * Xstarᵀ‖ ^ 2`.
- `Matrix.balanced_procrustes_factor_sq_le`, `Matrix.balanced_procrustes_factor_le`: asymmetric balanced Procrustes alignment bounds `‖X * R - Xstar‖ ^ 2 + ‖Y * R - Ystar‖ ^ 2 ≤ (8 / σmin) * ‖M - Mstar‖ ^ 2` and its square-root form via symmetric Jordan–Wielandt block dilation.
- `Matrix.pgd_rip_frobenius_contraction`, `Matrix.pgd_rip_truncatedSVD_contraction`, `Matrix.pgd_rip_balancedFactors_contraction`: rank-`r` PGD Frobenius contraction under `4r`-RIP.
- `Matrix.exists_balanced_procrustes_fin_two_witness`, `Matrix.not_balanced_procrustes_without_rank_bound_fin_two`: non-vacuity and sharpness witnesses on `Fin 2`.

**Literature-linked results**

- *theorem, close match* — Procrustes alignment distance bounds and rank-constrained projected gradient contraction under RIP. (16 declarations; Schönemann 1966; Horn & Johnson 2012)

**Sources**: [Trefethen & Bau 1997](https://doi.org/10.1137/1.9780898719574), *Numerical Linear Algebra*; [Schönemann 1966](https://doi.org/10.1007/bf02289451), *A Generalized Solution of the Orthogonal Procrustes Problem*; [Demmel 1997](https://doi.org/10.1137/1.9781611971446), *Applied Numerical Linear Algebra*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*


### Kantorovich and Bauer–Householder Inequalities for Positive-Definite Matrices

`PaperLib.Analysis.Matrix.BauerHouseholder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Matrix/BauerHouseholder.lean) · 49 public theorems · 3 definitions · 1,347 lines

Flags: 3 formalization caveats

For finite Hermitian and real symmetric positive-definite matrices, this module develops the spectral condition number, the angle-tilted condition number, the minimax cosine degeneracy factor, the Kantorovich quadratic-form inequality, the Bauer–Householder two-vector generalization under an acute-angle lower bound, and sharp Euclidean angle lower bounds between nonzero vectors and positive-definite inverse images via symmetric square-root factorization.

**Main declarations**

- `Matrix.IsHermitian.spectralCondNumber`, `Matrix.IsHermitian.tiltedCondNumber`, `Matrix.IsHermitian.minimaxDegeneracy`: extreme-eigenvalue condition ratio `λ_max / λ_min`, tilted ratio `(λ_max / λ_min) * (1 + sin ψ) / (1 - sin ψ)`, and minimax cosine bound `2 √(λ_max λ_min) / (λ_max + λ_min)`, together with `Matrix.l2CondNumber` identification, monotonicity on `[0, π / 2)`, and reciprocal-sum / cosine identities.
- `Matrix.PosDef.add_quadratic_mul_inv_le_of_pair`, `Matrix.PosDef.add_quadratic_mul_inv_le`, `Matrix.PosDef.kantorovich_mul_le`, `Matrix.PosDef.kantorovich_inequality`, `Matrix.PosDef.kantorovich_dotProduct_inequality`: spectral additive quadratic-form bounds and Kantorovich inequalities in `EuclideanSpace` and `dotProduct` forms.
- `Matrix.PosDef.bauer_householder_cos_mul_le`, `Matrix.PosDef.bauer_householder_cos_inequality`, `Matrix.PosDef.bauer_householder_inequality`, `Matrix.PosDef.bauer_householder_inv_sum_inequality`, `Matrix.PosDef.bauer_householder_inequality_of_angle_le`, `Matrix.PosDef.bauer_householder_dotProduct_inequality`: Bauer–Householder inequalities on closed `[0, π / 2]` (trigonometric form) and half-open `[0, π / 2)` (tilted condition number form).
- `Matrix.PosDef.sqrt_inv_mul_self_mul_sqrt_inv`, `Matrix.PosDef.cos_angle_toEuclideanLin_inv_eq_sqrt_ratio`, `Matrix.PosDef.cos_angle_toEuclideanLin_inv_pair_eq_sqrt_ratio`, `Matrix.PosDef.cos_sq_angle_toEuclideanLin_inv`, `Matrix.PosDef.minimaxDegeneracy_le_cos_angle_toEuclideanLin_inv`, `Matrix.PosDef.cos_sq_angle_toEuclideanLin_inv_of_cos_le`, `Matrix.PosDef.cos_angle_toEuclideanLin_inv_ge_of_cos_le`, `Matrix.PosDef.two_mul_sqrt_div_le_cos_angle_inv_of_cos_le`: symmetric square-root angle reductions and Kantorovich / Bauer–Householder inverse-image cosine bounds.
- `Matrix.PosDef.kantorovich_angle_attainment`, `Matrix.PosDef.bauer_householder_angle_attainment`, `Matrix.PosDef.exists_kantorovich_angle_attainment`, `Matrix.PosDef.exists_bauer_householder_angle_attainment`, `Matrix.bauerHouseholder_diagonal_four_one_witness`: exact attainment on extremal eigenvector pairs and concrete `2 × 2` strict-inequality witness under standard Lean axioms.

**Literature-linked results**

- *theorem, exact match* — Kantorovich and Bauer-Householder two-vector inequalities for Hermitian positive definite matrices. (49 declarations; Marshall, Olkin & Arnold 2010; Higham 2002)

**Sources**: [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Demmel 1997](https://doi.org/10.1137/1.9781611971446), *Applied Numerical Linear Algebra*; [Watkins 2002](https://doi.org/10.1002/0471249718), *Fundamentals of Matrix Computations*; [Marshall, Olkin & Arnold 2010](https://doi.org/10.1007/978-0-387-68276-1), *Inequalities: Theory of Majorization and Its Applications*; [Higham 2002](https://doi.org/10.1137/1.9780898718027), *Accuracy and Stability of Numerical Algorithms*


### Bhatia–Davis Inequality, Signed Gershgorin Bounds, and Subset Schur Majorization

`PaperLib.Analysis.Matrix.BhatiaDavis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Matrix/BhatiaDavis.lean) · 37 public theorems · 4 definitions · 934 lines

For finite matrices over `[RCLike 𝕜]` (`ℝ` and `ℂ`), this module develops three foundational analytic inequalities extending `PaperLib.Analysis.Matrix.HermitianInverse`, `PaperLib.LinearAlgebra.Matrix.DiagDominant`, and `TauCeti.Analysis.InnerProductSpace.SchurHorn`:

1. **Off-diagonal squared sums & spectral intervals**: `Matrix.offDiagSqSum`, its identity with `RCLike.re ((A ^ 2) i i) - (RCLike.re (A i i)) ^ 2` for Hermitian matrices, and the equivalence between `spectrum ℝ A ⊆ Set.Icc m M` and the Loewner interval `m • 1 ≤ A ∧ A ≤ M • 1`.
2. **Bhatia–Davis variance inequality**: for any `ℝ`-linear (in particular `𝕜`-linear) positive unital linear map `Φ : Matrix n n 𝕜 →ₚ[ℝ] Matrix k k 𝕜` and any Hermitian matrix `A` satisfying `m • 1 ≤ A ≤ M • 1`, `Φ A` is Hermitian in `[m • 1, M • 1]` and satisfies `Φ (A ^ 2) - (Φ A) ^ 2 ≤ (M • 1 - Φ A) * (Φ A - m • 1) ≤ ((M - m) / 2) ^ 2 • 1`, together with scalar positive unital functional forms and coordinate diagonal evaluation `PositiveLinearMap.diagFunctional`.
3. **Signed Hermitian Gershgorin extreme bounds**: `inf'_i (re (A i i) - r_i(A)) ≤ λ_min(A) ≤ re (A j j) ≤ λ_max(A) ≤ sup'_i (re (A i i) + r_i(A))`.
4. **Trace identity & subset Schur majorization**: for any subset `S : Finset n`, the sum of `S.card` smallest eigenvalues is at most `∑ i ∈ S, re (A i i)`, and `∑ i ∈ S, re (A i i)` is at most the sum of `S.card` largest eigenvalues.
5. **Non-vacuity & sharpness witnesses**: complex `2 × 2` Bhatia–Davis variance equality attainment and negative-diagonal signed vs. modulus Gershgorin separation.

**Main declarations**

- `Matrix.offDiagSqSum`, `Matrix.IsHermitian.sq_diag_add_offDiagSqSum_eq_re_sq_diag`.
- `Matrix.IsHermitian.spectrum_real_subset_Icc_iff_smul_one_le`, `Matrix.IsHermitian.minEigenvalue_smul_one_le`, `Matrix.IsHermitian.le_maxEigenvalue_smul_one`.
- `PositiveLinearMap.isHermitian_apply`, `PositiveLinearMap.bhatiaDavis_sq_sub_apply_sq_le`, `PositiveLinearMap.bhatiaDavis_prod_le_half_diff_sq`, `PositiveLinearMap.bhatiaDavis_re_state`, `PositiveLinearMap.diagFunctional`, `PositiveLinearMap.diagFunctional_sq_sub_sq`.
- `Matrix.IsHermitian.inf'_diag_sub_offDiagRowSum_le_minEigenvalue`, `Matrix.IsHermitian.maxEigenvalue_le_sup'_diag_add_offDiagRowSum`, `Matrix.IsHermitian.minEigenvalue_le_re_diag`, `Matrix.IsHermitian.re_diag_le_maxEigenvalue`.
- `Matrix.IsHermitian.sum_eigenvaluesInc_eq_re_trace`, `Matrix.IsHermitian.sum_diag_le_sum_eigenvalues₀_of_finset`, `Matrix.IsHermitian.sum_eigenvaluesInc_le_sum_diag_of_finset`, `Matrix.IsHermitian.sum_eigenvaluesInc_prefix_le_sum_diag`.
- `Matrix.bhatiaDavis_complex_fin_two_attainment_witness`, `Matrix.hermitian_gershgorin_neg_diag_separation_witness`.

**Literature-linked results**

- *theorem, exact match* — Bhatia-Davis eigenvalue variance bound, signed Gershgorin bounds, and subset Schur majorization. (37 declarations; Bhatia & Davis 2000; Horn & Johnson 2012)

**Sources**: [Marshall, Olkin & Arnold 2010](https://doi.org/10.1007/978-0-387-68276-1), *Inequalities: Theory of Majorization and Its Applications*; [Bhatia & Davis 2000](https://doi.org/10.1080/00029890.2000.12005203), *A Better Bound on the Variance*; [Bhatia 1997](https://doi.org/10.1007/978-1-4612-0653-8), *Matrix Analysis*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*


### Birkhoff--James Orthogonality for Matrices

`PaperLib.Analysis.Matrix.BirkhoffOrthogonality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Matrix/BirkhoffOrthogonality.lean) · 7 public theorems · 0 definitions · 782 lines

This module establishes the local neighborhood characterization of Birkhoff--James orthogonality in general seminormed spaces over `ℝ` or `ℂ`, together with the Li--Schneider characterization of Birkhoff--James orthogonality for rectangular matrices under the Euclidean spectral operator norm `Matrix.Norms.L2Operator`, dimension-free and coordinate specializations, the `1 × 1` zero-left sharpness counterexample, and concrete `2 × 2` positive and negative witnesses.

**Main declarations**

- `NormedSpace.isBirkhoffOrthogonal_iff_eventually_norm_le`: local equivalence reducing `IsBirkhoffOrthogonal 𝕜 x y` to `‖x‖ ≤ ‖x + γ • y‖` on an open ball `‖γ‖ < ε`.
- `Matrix.isBirkhoffOrthogonal_iff_exists_unit_inner_eq_l2_opNorm`: Li--Schneider theorem for nonzero matrices `A B : Matrix (Fin m) (Fin n) 𝕜` over `[RCLike 𝕜]`, characterizing `IsBirkhoffOrthogonal 𝕜 A B` by unit vectors `x, y` satisfying `⟪x, A.toEuclideanLin y⟫_𝕜 = ‖A‖` and `⟪x, B.toEuclideanLin y⟫_𝕜 = 0`.
- `Matrix.isBirkhoffOrthogonal_iff_exists_unit_inner_eq_l2_opNorm_of_dims`: extension allowing `A = 0` whenever `[NeZero m] [NeZero n]` and `1 < m ∨ 1 < n ∨ B = 0`.
- `Matrix.isBirkhoffOrthogonal_real_iff_exists_unit_dotProduct_eq_l2_opNorm`: coordinate dot-product specialization over `ℝ`.
- `Matrix.exists_isBirkhoffOrthogonal_not_exists_unit_inner_fin_one`: `1 × 1` sharpness counterexample with `A = 0` and `B = 1`.
- `Matrix.isBirkhoffOrthogonal_one_diagonal_fin_two`, `Matrix.not_isBirkhoffOrthogonal_one_one_fin_two`: concrete `Fin 2 × Fin 2` positive and negative witnesses.

**Literature-linked results**

- *theorem, close match* — Neighborhood and unit-vector inner-product characterizations of Birkhoff-James orthogonality in operator norm. (7 declarations; Bhatia 1997; Gustafson & Rao 1997)

**Sources**: [Paulsen 2003](https://doi.org/10.1017/cbo9780511546631), *Completely Bounded Maps and Operator Algebras*; [Bhatia 1997](https://doi.org/10.1007/978-1-4612-0653-8), *Matrix Analysis*; [Gustafson & Rao 1997](https://doi.org/10.1007/978-1-4613-8498-4), *Numerical Range*


### Bloch--Messiah Decomposition and Canonical Squeezing Spectrum

`PaperLib.Analysis.Matrix.BlochMessiah` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Matrix/BlochMessiah.lean) · 39 public theorems · 4 definitions · 1,414 lines

For `2n × 2n` real symplectic and positive definite matrices indexed by `Fin n ⊕ Fin n`, this module develops the Bloch--Messiah (Euler) singular-value decomposition, canonical squeezing spectrum, and Williamson congruence stabilizer:

1. **Squeezing diagonal matrices**: `Matrix.squeezingDiag` ($S(r) = \begin{bmatrix} \mathrm{diag}(e^r) & 0 \\ 0 & \mathrm{diag}(e^{-r}) \end{bmatrix}$), entrywise and diagonal characterizations, group-homomorphism laws `squeezingDiag (r₁ + r₂) = squeezingDiag r₁ * squeezingDiag r₂` and `(squeezingDiag r)⁻¹ = squeezingDiag (-r)`, positive definiteness, symplectic group membership, and commutativity with `Matrix.williamsonDiag`.
2. **Bloch--Messiah (Euler) decomposition and canonical squeezing spectrum**: every real symplectic matrix `A ∈ Matrix.symplecticGroup (Fin n) ℝ` factors as `A = K * squeezingDiag r * L` with orthosymplectic `K, L ∈ Matrix.symplecticGroup (Fin n) ℝ ∩ Matrix.orthogonalGroup _ ℝ` and nonnegative antitone squeezing parameters `r : Fin n → ℝ` (Arvind, Dutta, Mukunda & Simon 1995; Serafini 2017); uniqueness of `r` under orthogonal equivalence; the canonical extractor `Matrix.symplecticSqueezing` and its invariance under orthosymplectic multiplication, transpose, and inversion.
3. **Williamson congruence stabilizer and positive-definite squeezing parameters**: if two symplectic matrices generate the same positive definite matrix via Williamson congruences `A₁ * williamsonDiag d₁ * A₁ᵀ = A₂ * williamsonDiag d₂ * A₂ᵀ` (`d₁, d₂ > 0`), then `A₁ * A₁ᵀ = A₂ * A₂ᵀ`; consequently `Matrix.PosDef.squeezingParams` depends canonically on a positive definite matrix `Γ`, yields a joint Williamson--Bloch--Messiah decomposition, and is invariant under orthosymplectic congruence.
4. **Non-vacuity and sharpness witnesses**: concrete `4 × 4` (`n = 2`) witnesses exhibiting a non-diagonal, non-orthogonal symplectic matrix with distinct positive squeezing parameters and an orthogonal non-symplectic congruence strictly altering both `symplecticEigenvalues` and `squeezingParams`.

**Main declarations**

- `Matrix.squeezingDiag`, `Matrix.squeezingDiag_def`, `Matrix.squeezingDiag_eq_diagonal_sumElim`, `Matrix.squeezingDiag_apply_inl_inl`, `Matrix.squeezingDiag_apply_inr_inr`, `Matrix.squeezingDiag_apply_inl_inr`, `Matrix.squeezingDiag_apply_inr_inl`, `Matrix.squeezingDiag_zero`, `Matrix.squeezingDiag_transpose`, `Matrix.squeezingDiag_add`, `Matrix.squeezingDiag_neg_inv`, `Matrix.squeezingDiag_posDef`, `Matrix.squeezingDiag_mem_symplecticGroup`, `Matrix.commute_squeezingDiag_williamsonDiag`.
- `Matrix.exists_blochMessiah`, `Matrix.blochMessiah_squeezing_unique`, `Matrix.symplecticSqueezing`, `Matrix.symplecticSqueezing_nonneg`, `Matrix.symplecticSqueezing_antitone`, `Matrix.exists_blochMessiah_symplecticSqueezing`, `Matrix.symplecticSqueezing_eq_of_blochMessiah`, `Matrix.symplecticSqueezing_congr`, `Matrix.symplecticSqueezing_one`, `Matrix.symplecticSqueezing_squeezingDiag`, `Matrix.symplecticSqueezing_mul_left`, `Matrix.symplecticSqueezing_mul_right`, `Matrix.symplecticSqueezing_transpose`, `Matrix.symplecticSqueezing_inv`.
- `Matrix.williamson_mul_transpose_eq_of_eq`, `Matrix.PosDef.squeezingParams`, `Matrix.PosDef.squeezingParams_def`, `Matrix.PosDef.squeezingParams_nonneg`, `Matrix.PosDef.squeezingParams_antitone`, `Matrix.PosDef.squeezingParams_congr`, `Matrix.PosDef.exists_williamson_blochMessiah`, `Matrix.PosDef.squeezingParams_eq_of_williamson`, `Matrix.PosDef.squeezingParams_mul_mul_transpose_of_orthosymplectic`, `Matrix.PosDef.squeezingParams_transpose_mul_mul_of_orthosymplectic`, `Matrix.PosDef.squeezingParams_williamsonDiag`, `Matrix.PosDef.squeezingParams_squeezingDiag_two_smul_mul_williamsonDiag`.
- `Matrix.exists_nonorthogonal_symplectic_squeezing_fin_two`, `Matrix.exists_orthogonal_not_symplectic_ne_squeezingParams_fin_two`.

**Literature-linked results**

- *theorem, exact match* — Bloch-Messiah Euler decomposition for symplectic matrices and Williamson congruence stabilizers. (39 declarations; Williamson 1936; Bernstein 2009)

**Sources**: [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Williamson 1936](https://doi.org/10.2307/2371062), *On the Algebraic Problem Concerning the Normal Forms of Linear Dynamical Systems*; [Bhatia 1997](https://doi.org/10.1007/978-1-4612-0653-8), *Matrix Analysis*; [Bernstein 2009](https://doi.org/10.1515/9781400833344), *Matrix Mathematics*


### Spectral Lower Bounds and Operator Norm Bounds for $\theta$-Block-Arrowhead Matrices

`PaperLib.Analysis.Matrix.BlockArrowhead` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Matrix/BlockArrowhead.lean) · 31 public theorems · 6 definitions · 753 lines

Flags: 2 formalization caveats

This module develops spectral and Euclidean operator-norm estimates for $\theta$-block-arrowhead matrices `A(N, B) = fromBlocks 1 B (N • Bᵀ) 1 : Matrix (n ⊕ m) (n ⊕ m) ℝ` and their diagonally symmetrized Gram operators `Q(N, B) = D(1 / √N) * A(N, B)ᵀ * D(N) * A(N, B) * D(1 / √N)`, where `0 < N`, `θ ∈ [0, 1]`, and `0 ≤ N • (B * Bᵀ) ≤ (1 - θ) • 1` in the Loewner order, inside `namespace PaperLib.Matrix`.

**Main definitions**

- `PaperLib.Matrix.blockArrowheadMatrix`, `PaperLib.Matrix.blockScaleDiag`, `PaperLib.Matrix.blockArrowheadGram`: block-arrowhead coupling matrix, diagonal block scaling matrix, and symmetrized Gram matrix, with `@[simp]` block evaluation lemmas and `PaperLib.Matrix.blockArrowheadGram_eq_fromBlocks`.
- `PaperLib.Matrix.IsThetaBlockArrowhead`: predicate for $\theta$-block-arrowhead coupling matrices, together with projection and vector-norm API lemmas.
- `PaperLib.Matrix.thetaArrowheadLowerBound`: spectral lower bound `ℓ(θ) = (1 - √(1 - θ)) ^ 2`.

**Main results**

- `PaperLib.Matrix.blockArrowheadGram_eq_sq`, `PaperLib.Matrix.posSemidef_blockArrowheadGram`: symmetric square-root factorization `Q(N, B) = S * S` and positive semidefiniteness.
- `PaperLib.Matrix.thetaArrowheadLowerBound_eq_div`: rationalized identity `(1 - √(1 - θ)) ^ 2 = θ ^ 2 / (2 - θ + √((2 - θ) ^ 2 - θ ^ 2))` for `θ ≤ 1`.
- `PaperLib.Matrix.thetaArrowheadLowerBound_mul_norm_sq_le_inner_blockArrowheadGram`, `PaperLib.Matrix.thetaArrowheadLowerBound_le_eigenvalues₀_last_blockArrowheadGram`, `PaperLib.Matrix.div_le_eigenvalues₀_last_blockArrowheadGram`: Rayleigh quotient and minimum-eigenvalue lower bounds `λ_min(Q(N, B)) ≥ ℓ(θ)`.
- `PaperLib.Matrix.norm_toEuclideanLin_blockArrowheadMatrix_sq_le`, `PaperLib.Matrix.l2_opNorm_blockArrowheadMatrix_le`: Euclidean quadratic and operator-norm upper bounds `‖A(N, B) v‖ ^ 2 ≤ 2 * max (N + 1) (1 + N⁻¹) * ‖v‖ ^ 2` and `‖A(N, B)‖ ≤ √(2 * (N + 1))` for `N ≥ 1`.

**Literature-linked results**

- *theorem, close match* — Spectral lower bounds and Euclidean operator norm estimates for θ-block-arrowhead matrices. (31 declarations; Horn & Johnson 2012; Bhatia 1997)

**Sources**: [Demmel 1997](https://doi.org/10.1137/1.9781611971446), *Applied Numerical Linear Algebra*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Stewart 1973](https://doi.org/10.1137/1015095), *Error and Perturbation Bounds for Subspaces Associated with Certain Eigenvalue Problems*; [Bhatia 1997](https://doi.org/10.1007/978-1-4612-0653-8), *Matrix Analysis*


### Block Positive Semidefinite Contraction Characterization

`PaperLib.Analysis.Matrix.BlockContraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Matrix/BlockContraction.lean) · 6 public theorems · 0 definitions · 466 lines

Complex and real block positive-semidefinite matrix characterization via square-root contractions (Horn–Johnson Theorem 7.7.9) over any `[RCLike 𝕜]`, built on the Hermitian Moore–Penrose pseudoinverse (`PaperLib.Analysis.Matrix.SpectralPseudoinverse`) and the Schur-complement contraction equivalence (`PaperLib.Analysis.Matrix.OrthogonalProcrustes`):

1. **Gram-factor block contraction**: if `fromBlocks (L * Lᴴ) B Bᴴ (M * Mᴴ)` is positive semidefinite, then `B = L * P * Mᴴ` for a contraction `P` (`‖P‖ ≤ 1` in `Matrix.Norms.L2Operator`).
2. **Square-root contraction factorization (`Horn–Johnson`)**: `fromBlocks A B Bᴴ C` is positive semidefinite if and only if `A` and `C` are positive semidefinite and `B = CFC.sqrt A * X * CFC.sqrt C` for some contraction `X` (`‖X‖ ≤ 1`).
3. **Rank-one vector-block PSD corollary**: for any positive-semidefinite `D` and vector `h`, the bordered block matrix `fromBlocks D (replicateCol Unit (D *ᵥ h)) ... (star h ⬝ᵥ D *ᵥ h)` is positive semidefinite.
4. **Non-vacuity & sharpness witnesses (`Fin 2`)**: a non-degenerate complex witness with singular nonzero `A`, nonsingular `C`, `B ≠ 0`, and `0 < ‖X‖ ≤ 1`, and a sharpness witness with `‖X‖ > 1` where `fromBlocks A B Bᴴ C` fails to be positive semidefinite.

**Main declarations**

- `Matrix.exists_contraction_of_posSemidef_fromBlocks`
- `Matrix.posSemidef_fromBlocks_of_exists_contraction_sqrt`
- `Matrix.posSemidef_fromBlocks_iff_exists_contraction_sqrt`
- `Matrix.posSemidef_fromBlocks_cfc_sqrt_mulVec`
- `Matrix.exists_posSemidef_fromBlocks_contraction_fin_two`
- `Matrix.exists_not_posSemidef_fromBlocks_contraction_gt_one_fin_two`

**Literature-linked results**

- *theorem, exact match* — Characterization of 2x2 block positive semidefinite matrices via square-root contraction factorizations. (6 declarations; Horn & Johnson 2012; Albert 1969)

**Sources**: [Bhatia 1997](https://doi.org/10.1007/978-1-4612-0653-8), *Matrix Analysis*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Albert 1969](https://doi.org/10.1137/0117041), *Conditions for Positive and Nonnegative Definiteness in Terms of Pseudoinverses*


### Feingold–Varga Block Gershgorin Theory and Block Varah Bounds

`PaperLib.Analysis.Matrix.BlockGershgorin.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Matrix/BlockGershgorin/Basic.lean) · 83 public theorems · 12 definitions · 1,108 lines

For block-partitioned matrices `A : Matrix (α × ι) (α × ι) 𝕜` over `[RCLike 𝕜]` with uniform square blocks `Matrix.prodBlock A i j : Matrix ι ι 𝕜`, this module develops:

1. Euclidean minimum modulus `‖M⁻¹‖⁻¹`, smallest singular value bridge, unit-sphere attainment, Hermitian spectral distance `‖(M - μ • 1)⁻¹‖⁻¹ = min_k ‖μ - λ_k(M)‖`, and `1 × 1` reduction.
2. `Matrix.offDiagBlockRowSum`, `Matrix.offDiagBlockColSum`, `Matrix.blockRowDomMargin`, `Matrix.blockColDomMargin`, `Matrix.l2BlockGershgorinSet`, weak/strict block dominance, and Feingold–Varga eigenvalue localization (`mulVec`, `HasEigenvalue`, `spectrum`, transpose/adjoint, Hermitian spectral balls, and `1 × 1` disks).
3. Mixed block norms `Matrix.blockL2MaxNorm` and `Matrix.blockL2SumNorm`, block-`ℓ∞`/`ℓ₁` coercivity, nonsingularity, mixed-norm `ℓ₂` interpolation, and block Varah inverse bounds.

**Main declarations**

- `Matrix.inv_l2_opNorm_inv_nonneg`, `Matrix.inv_l2_opNorm_inv_eq_zero_of_not_isUnit`, `Matrix.inv_l2_opNorm_inv_of_isEmpty`, `Matrix.inv_l2_opNorm_inv_pos_iff`, `Matrix.inv_l2_opNorm_inv_mul_norm_le`, `Matrix.inv_l2_opNorm_inv_eq_singularValues_last`, `Matrix.exists_unit_norm_toEuclideanLin_eq_inv_l2_opNorm_inv`, `Matrix.isLeast_unit_norm_toEuclideanLin_inv_l2_opNorm_inv`, `Matrix.inv_l2_opNorm_inv_eq_sInf_unitSphere`, `Matrix.inv_l2_opNorm_inv_le_iff`, `Matrix.lt_inv_l2_opNorm_inv_iff`, `Matrix.inv_l2_opNorm_inv_conjTranspose`, `Matrix.inv_l2_opNorm_inv_transpose`, `Matrix.inv_l2_opNorm_inv_sub_smul_one_of_isHermitian`, `Matrix.inv_l2_opNorm_inv_unique`, `Matrix.inv_l2_opNorm_inv_smul_one`.
- `Matrix.offDiagBlockRowSum`, `Matrix.offDiagBlockColSum`, `Matrix.blockRowDomMargin`, `Matrix.blockColDomMargin`, `Matrix.l2BlockGershgorinSet`, `Matrix.IsBlockRowDiagDominant`, `Matrix.IsStrictlyBlockRowDiagDominant`, `Matrix.IsBlockColDiagDominant`, `Matrix.IsStrictlyBlockColDiagDominant`, `Matrix.exists_mem_l2BlockGershgorinSet_of_mulVec_eq_smul`, `Matrix.exists_mem_l2BlockGershgorinSet_of_hasEigenvalue`, `Matrix.exists_mem_l2BlockGershgorinSet_of_mem_spectrum`, `Matrix.exists_mem_l2BlockGershgorinSet_transpose_of_mulVec_eq_smul`, `Matrix.exists_star_mem_l2BlockGershgorinSet_conjTranspose_of_mulVec_eq_smul`, `Matrix.mem_l2BlockGershgorinSet_iff_of_isHermitian`, `Matrix.l2BlockGershgorinSet_unique_eq_closedBall`.
- `Matrix.blockL2MaxNorm`, `Matrix.blockL2SumNorm`, `Matrix.mul_blockL2MaxNorm_le_blockL2MaxNorm_mulVec`, `Matrix.IsStrictlyBlockRowDiagDominant.isUnit`, `Matrix.blockL2MaxNorm_inv_mulVec_le_of_pos_le_blockRowDomMargin`, `Matrix.l2_opNorm_inv_le_sqrt_card_div_of_pos_le_blockRowDomMargin`, `Matrix.mul_blockL2SumNorm_le_blockL2SumNorm_mulVec`, `Matrix.IsStrictlyBlockColDiagDominant.isUnit`, `Matrix.l2_opNorm_le_sqrt_of_blockL2Max_blockL2Sum`, `Matrix.l2_opNorm_inv_le_inv_sqrt_of_pos_le_blockDomMargin`, `Matrix.l2_opNorm_inv_le_of_pos_le_blockDomMargin`, `Matrix.IsHermitian.l2_opNorm_inv_le_of_pos_le_blockRowDomMargin`.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Feingold–Varga Block Gershgorin Theory and Block Varah Bounds. (25 declarations; Feingold & Varga 1962; Bell 1965; Miranda & Tilli 2000)
- *theorem, close match* — Theorems proved under standard Lean axioms in Feingold–Varga Block Gershgorin Theory and Block Varah Bounds. (25 declarations; Feingold & Varga 1962; Bell 1965; Miranda & Tilli 2000)
- *theorem, close match* — Theorems proved under standard Lean axioms in Feingold–Varga Block Gershgorin Theory and Block Varah Bounds. (25 declarations; Feingold & Varga 1962; Bell 1965; Miranda & Tilli 2000)
- *theorem, close match* — Theorems proved under standard Lean axioms in Feingold–Varga Block Gershgorin Theory and Block Varah Bounds. (8 declarations; Feingold & Varga 1962; Bell 1965; Miranda & Tilli 2000)

**Sources**: [Horn & Johnson 1985](https://doi.org/10.1017/cbo9780511810817), *Matrix Analysis*; [Meyer 2000](https://doi.org/10.1137/1.9780898719512), *Matrix Analysis and Applied Linear Algebra*; [Feingold & Varga 1962](https://doi.org/10.2140/pjm.1962.12.1241), *Block diagonally dominant matrices and generalizations of the Gerschgorin circle theorem*; [Bell 1965](https://doi.org/10.2307/2313703), *Gershgorin's Theorem and the Zeros of Polynomials*; [Miranda & Tilli 2000](https://doi.org/10.1137/s0895479896313036), *Asymptotic Spectra of Hermitian Block Toeplitz Matrices and Preconditioning Results*


### Banded Block Toeplitz Bounds and Feingold–Varga Sharpness Witnesses

`PaperLib.Analysis.Matrix.BlockGershgorin.Toeplitz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Matrix/BlockGershgorin/Toeplitz.lean) · 30 public theorems · 10 definitions · 940 lines

Developing Section 5–6 of the Feingold–Varga / block Varah theory:

1. `Matrix.intBlockToeplitz`, `Matrix.toeplitzOffDiagNormSum`, `Matrix.bandedToeplitzOffDiagNormSum`, discrete Young operator-norm bounds, banded Feingold–Varga spectral localization, and uniform `N`-independent block Varah stability bounds.
2. Non-vacuity, strict separation (`4 × 4` witness beating scalar Gershgorin/Brauer/Ostrowski), uniform non-Hermitian banded stability (`b = 1`), exact single-shift attainment, asymptotic block-Toeplitz norm attainment, and `Fin 14 × Fin 1` row-only Varah sharpness.

**Main declarations**

- `Matrix.intBlockToeplitz`, `Matrix.toeplitzOffDiagNormSum`, `Matrix.bandedToeplitzOffDiagNormSum`, `Matrix.l2_opNorm_intBlockToeplitz_le`, `Matrix.l2_opNorm_intBlockToeplitz_le_of_bandwidth`, `Matrix.inv_l2_opNorm_inv_sub_smul_le_of_intBlockToeplitz_mulVec_eq_smul`, `Matrix.inv_l2_opNorm_inv_sub_smul_le_of_banded_intBlockToeplitz_mulVec_eq_smul`, `Matrix.exists_norm_sub_eigenvalue_le_of_banded_intBlockToeplitz_isHermitian`, `Matrix.isUnit_intBlockToeplitz_and_l2_opNorm_inv_le`, `Matrix.isUnit_intBlockToeplitz_and_l2_opNorm_inv_le_of_bandwidth`.
- `Matrix.feingoldVarga_strict_separation_witness`, `Matrix.bandedBlockToeplitz_uniform_witness`, `Matrix.l2_opNorm_intBlockToeplitz_single_shift_eq`, `Matrix.l2_opNorm_intBlockToeplitz_scalar_one_ge_and_tendsto`, `Matrix.rowOnly_blockVarah_sharpness_witness_fin14`.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Banded Block Toeplitz Bounds and Feingold–Varga Sharpness Witnesses. (25 declarations; Feingold & Varga 1962; Bell 1965; Miranda & Tilli 2000)
- *theorem, close match* — Theorems proved under standard Lean axioms in Banded Block Toeplitz Bounds and Feingold–Varga Sharpness Witnesses. (5 declarations; Feingold & Varga 1962; Bell 1965; Miranda & Tilli 2000)

**Sources**: [Böttcher & Grudsky 2005](https://doi.org/10.1137/1.9780898717853), *Spectral Properties of Banded Toeplitz Matrices*; [Horn & Johnson 1985](https://doi.org/10.1017/cbo9780511810817), *Matrix Analysis*; [Feingold & Varga 1962](https://doi.org/10.2140/pjm.1962.12.1241), *Block diagonally dominant matrices and generalizations of the Gerschgorin circle theorem*; [Bell 1965](https://doi.org/10.2307/2313703), *Gershgorin's Theorem and the Zeros of Polynomials*; [Miranda & Tilli 2000](https://doi.org/10.1137/s0895479896313036), *Asymptotic Spectra of Hermitian Block Toeplitz Matrices and Preconditioning Results*


### Block Matrix Compression Bounds via Second-Order Spectral Hessian (`3 ≤ p ≤ 4`)

`PaperLib.Analysis.Matrix.BlockHessianCompression` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Matrix/BlockHessianCompression.lean) · 1 public theorems · 2 definitions · 1,204 lines

For a positive semidefinite block matrix `M = fromBlocks P Q Qᴴ R`, this module proves the sharp block compression Schatten `p`-norm lower bound in the exponent range `3 ≤ p ≤ 4`: `‖P‖_p^p + ‖R‖_p^p + (2^p - 2) ‖Q‖_p^p ≤ ‖fromBlocks P Q Qᴴ R‖_p^p`.

**Main results**

- `PaperLib.Matrix.PosSemidef.le_schattenNorm_rpow_fromBlocks_of_mem_Icc_three_four`: the sharp `3 ≤ p ≤ 4` block compression bound for Schatten norms.

**Literature-linked results**

- *theorem, exact match* — Sharp Audenaert block compression Schatten p-norm lower bound for 3 ≤ p ≤ 4 via spectral Hessians. (1 declaration; Audenaert 2005; Hiai & Petz 2014)

**Sources**: [Bhatia 1997](https://doi.org/10.1007/978-1-4612-0653-8), *Matrix Analysis*; [Audenaert 2005](https://doi.org/10.1016/j.laa.2005.08.017), *A norm compression inequality for block partitioned positive semidefinite matrices*; [Hiai & Petz 2014](https://doi.org/10.1007/978-3-319-04150-6), *Introduction to Matrix Analysis and Applications*


### Block-Diagonal Majorization, Weyl Monotonicity, and Block-Inverse Inequalities

`PaperLib.Analysis.Matrix.BlockMajorization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Matrix/BlockMajorization.lean) · 21 public theorems · 3 definitions · 844 lines

For matrices over `[RCLike 𝕜]` ($\mathbb{R}$ or $\mathbb{C}$), this module develops:

1. **Main block-diagonal extraction (`Matrix.diagSigmaBlock`)**: for a dependent block-partitioned matrix `C : Matrix (Σ k : ι, α k) (Σ k : ι, α k) 𝕜`, `diagSigmaBlock C` is the direct sum of its diagonal blocks `Matrix.sigmaBlock C k k`, with trace, Hermiticity, positive definiteness, determinant, and inverse API.
2. **Ky Fan block-diagonal majorization (`Matrix.IsHermitian.eigenvalues₀_diagSigmaBlock_majorizedBy`)**: the decreasing eigenvalues of `diagSigmaBlock C` are majorized by those of `C`.
3. **Weyl Loewner monotonicity (`Matrix.IsHermitian.eigenvalues₀_le_of_le`)**: for Hermitian matrices `A ≤ B`, every sorted eigenvalue satisfies `λ_i(A) ≤ λ_i(B)`.
4. **Principal submatrix inverse Loewner bound (`Matrix.PosDef.inv_submatrix_le_submatrix_inv`, `Matrix.PosSemidef.inv_submatrix_le_submatrix_inv`, `Matrix.PosDef.inv_sigmaBlock_le_sigmaBlock_inv`)**: for positive semidefinite `A` with invertible `A`, `[A]⁻¹ ≤ [A⁻¹]` for every principal submatrix `[A]`.
5. **Choi's block-inverse determinant inequality (`Matrix.PosDef.prod_det_sum_inv_sigmaBlock_le_det_sum_inv`)**: for positive definite `A₁, ..., Aₘ`, `∏ k, det (∑ i, (sigmaBlock (A i) k k)⁻¹) ≤ det (∑ i, (A i)⁻¹)`.
6. **Non-vacuity and sharpness witnesses**: concrete `Fin 2 × Fin 2` witnesses.

**Main declarations**

- `Matrix.diagSigmaBlock`, `Matrix.diagSigmaBlock_def`, `Matrix.diagSigmaBlock_apply`, `Matrix.trace_diagSigmaBlock`, `Matrix.IsHermitian.diagSigmaBlock`, `Matrix.PosDef.diagSigmaBlock`, `Matrix.det_diagSigmaBlock`, `Matrix.diagSigmaBlock_inv`.
- `Matrix.IsHermitian.eigenvalues₀_diagSigmaBlock_majorizedBy`, `Matrix.IsHermitian.eigenvalues₀_le_of_le`.
- `Matrix.PosDef.inv_toBlocks₁₁_le`, `Matrix.PosDef.inv_submatrix_le_submatrix_inv`, `Matrix.PosSemidef.inv_submatrix_le_submatrix_inv`, `Matrix.PosDef.inv_sigmaBlock_le_sigmaBlock_inv`.
- `Matrix.PosDef.prod_det_sum_inv_sigmaBlock_le_det_sum_inv`.
- `Matrix.exists_strict_blockMajorization_witness`.

**Literature-linked results**

- *theorem, close match* — Block-diagonal majorization, Weyl monotonicity, and block-inverse spectral bounds. (21 declarations; Bhatia 1997; Kahan 1975)

**Sources**: [Marshall, Olkin & Arnold 2010](https://doi.org/10.1007/978-0-387-68276-1), *Inequalities: Theory of Majorization and Its Applications*; [Bhatia 1997](https://doi.org/10.1007/978-1-4612-0653-8), *Matrix Analysis*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Kahan 1975](https://doi.org/10.1090/s0002-9939-1975-0369394-5), *Spectra of nearly Hermitian matrices*


### Audenaert's Norm-Compression Inequalities for Positive Semidefinite Block Matrices

`PaperLib.Analysis.Matrix.BlockNormCompression` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Matrix/BlockNormCompression.lean) · 8 public theorems · 0 definitions · 281 lines

For a positive semidefinite $2 \times 2$ block-partitioned matrix `M = fromBlocks P Q Qᴴ R` over `𝕜` (`ℝ` or `ℂ`) with square diagonal blocks `P : Matrix m m 𝕜` and `R : Matrix n n 𝕜` and off-diagonal block `Q : Matrix m n 𝕜`, this module proves:

1. **Audenaert's Schatten norm-compression inequalities** (K. M. R. Audenaert, *Linear Algebra Appl.* 413(1):155–176, 2006, Theorem 1 and Corollary 1):
- `Matrix.PosSemidef.schattenNorm_rpow_fromBlocks_le` (`1 ≤ p ≤ 2`): `schattenNorm p M ^ p ≤ schattenNorm p P ^ p + schattenNorm p R ^ p` `+ (2 ^ p - 2) * schattenNorm p Q ^ p`.
- `Matrix.PosSemidef.le_schattenNorm_rpow_fromBlocks` (`2 ≤ p`): `schattenNorm p P ^ p + schattenNorm p R ^ p + (2 ^ p - 2) * schattenNorm p Q ^ p` `≤ schattenNorm p M ^ p`.
2. **Trace-power corollaries**: `Matrix.PosSemidef.re_trace_fromBlocks_rpow_le` (`1 ≤ p ≤ 2`) and `Matrix.PosSemidef.le_re_trace_fromBlocks_rpow` (`2 ≤ p`).
3. **Endpoint identities and sharpness counterexamples**:
- `Matrix.PosSemidef.schattenNorm_one_fromBlocks_eq`: exact `p = 1` nuclear-norm identity `schattenNorm 1 M = schattenNorm 1 P + schattenNorm 1 R` (`2 ^ 1 - 2 = 0`).
- `Matrix.schattenNorm_two_sq_fromBlocks_conjTranspose`: exact `p = 2` Frobenius identity `schattenNorm 2 M ^ 2 = schattenNorm 2 P ^ 2 + schattenNorm 2 R ^ 2 + 2 * schattenNorm 2 Q ^ 2` (`2 ^ 2 - 2 = 2`).
- `Matrix.exists_not_schattenNorm_rpow_fromBlocks_le_of_not_posSemidef` (`1 ≤ p < 2`) and `Matrix.exists_not_le_schattenNorm_rpow_fromBlocks_of_not_posSemidef` (`2 < p`): Hermitian non-positive-semidefinite `2 × 2` witnesses refuting both directions when positive semidefiniteness is dropped.

**Main results**

- `Matrix.PosSemidef.schattenNorm_rpow_fromBlocks_le`
- `Matrix.PosSemidef.le_schattenNorm_rpow_fromBlocks`
- `Matrix.PosSemidef.re_trace_fromBlocks_rpow_le`
- `Matrix.PosSemidef.le_re_trace_fromBlocks_rpow`
- `Matrix.PosSemidef.schattenNorm_one_fromBlocks_eq`
- `Matrix.schattenNorm_two_sq_fromBlocks_conjTranspose`
- `Matrix.exists_not_schattenNorm_rpow_fromBlocks_le_of_not_posSemidef`
- `Matrix.exists_not_le_schattenNorm_rpow_fromBlocks_of_not_posSemidef`

**Literature-linked results**

- *theorem, exact match* — Audenaert norm-compression inequalities for 2x2 positive semidefinite block matrices. (8 declarations; Audenaert 2005; Bhatia 1997)

**Sources**: [Simon 2010](https://doi.org/10.1090/surv/120), *Trace Ideals and Their Applications*; [Audenaert 2005](https://doi.org/10.1016/j.laa.2005.08.017), *A norm compression inequality for block partitioned positive semidefinite matrices*; [Bhatia 1997](https://doi.org/10.1007/978-1-4612-0653-8), *Matrix Analysis*


### Block Hermitian Eigenvalue Perturbation (Li–Li Theorem)

`PaperLib.Analysis.Matrix.BlockPerturbation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Matrix/BlockPerturbation.lean) · 42 public theorems · 2 definitions · 1,094 lines

Flags: 1 formalization caveat

For Hermitian block matrices `T = fromBlocks T₁ 0 0 T₂` and `T_hat = fromBlocks T₁ Eᴴ E T₂` over `[RCLike 𝕜]`, this module develops the block eigenvalue splitting and perturbation theory of Ren-Cang Li and Ren-Jie Li (2005):

1. **Block Hermitian structure and sorted eigenvalue splitting**: Hermiticity, characteristic polynomial factorization `(fromBlocks T₁ 0 0 T₂).charpoly = T₁.charpoly * T₂.charpoly`, bijection between sorted eigenvalues of `T` and those of `T₁` and `T₂`, antitone diagonal spectra, one-dimensional bordering invariance, and reversed negated eigenvalues.
2. **Off-diagonal block Euclidean operator norm**: `‖fromBlocks (0 : Matrix ι₁ ι₁ 𝕜) Eᴴ E 0‖ = ‖E‖` and `‖E‖ ^ 2 = ∑ j, (E 0 j) ^ 2` for single-row real matrices under `Matrix.Norms.L2Operator`.
3. **Li–Li spectral gap and bound function**: `Matrix.IsHermitian.blockEigenGap` and `Matrix.liLiBound` with symmetry, negation invariance, quadratic identities, `liLiBound η r ≤ ε ↔ r ^ 2 ≤ ε * η + ε ^ 2`, monotonicity/antitonicity, and Weyl comparison.
4. **Li–Li block eigenvalue perturbation theorem and bordering corollary**: `|(hT₁.fromBlocks_zero hT₂).eigenvalues₀ i - (hT₁.fromBlocks_conjTranspose hT₂ E).eigenvalues₀ i| ≤ liLiBound (hT₁.blockEigenGap hT₂ i) ‖E‖`, non-scoped `LinearMap.toContinuousLinearMap` form, and 1-row/1-column bordering corollary.
5. **Sharpness and `[Nontrivial]` witnesses**: exact `2 × 2` attainment, zero-gap reduction to Weyl, and a `3 × 3` block witness strictly sharper than Weyl.

**Main declarations**

- `Matrix.IsHermitian.fromBlocks_zero`, `Matrix.IsHermitian.fromBlocks_conjTranspose`, `Matrix.isHermitian_diagonal_ofReal`, `Matrix.charpoly_fromBlocks_zero`, `Matrix.IsHermitian.eigenvalues₀_fromBlocks_zero_equiv`, `Matrix.IsHermitian.eigenvalues₀_fromBlocks_zero_mem`, `Matrix.IsHermitian.eigenvalues₀_fromBlocks_finOne_eq`, `Matrix.IsHermitian.eigenvalues₀_diagonal_of_antitone`, `Matrix.IsHermitian.eigenvalues₀_neg_reindex_rev`.
- `Matrix.l2_opNorm_fromBlocks_offDiag_le`, `Matrix.l2_opNorm_fromBlocks_offDiag`, `Matrix.l2_opNorm_finOne_row_sq`.
- `Matrix.IsHermitian.blockEigenGap`, `Matrix.liLiBound`.
- `Matrix.IsHermitian.eigenvalues₀_fromBlocks_sub_le_liLiBound`, `Matrix.IsHermitian.eigenvalues₀_fromBlocks_sub_le_liLiBound_opNorm`, `Matrix.IsHermitian.eigenvalues₀_border_sub_le_liLiBound`.
- `Matrix.liLiBound_eq_exact_finTwo`, `Matrix.liLiBound_zero_gap_finTwo_witness`, `Matrix.liLiBound_strict_lt_weyl_finThree_witness`.

**Literature-linked results**

- *theorem, close match* — Block Hermitian eigenvalue splitting and quadratic-gap off-diagonal perturbation bounds. (42 declarations; Kahan 1975; Davis & Kahan 1970)

**Sources**: [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Kahan 1975](https://doi.org/10.1090/s0002-9939-1975-0369394-5), *Spectra of nearly Hermitian matrices*; [Stewart 1973](https://doi.org/10.1137/1015095), *Error and Perturbation Bounds for Subspaces Associated with Certain Eigenvalue Problems*; [Davis & Kahan 1970](https://doi.org/10.1137/0707001), *The Rotation of Eigenvectors by a Perturbation. III*


### Block Matrix Padding, Unitary Polar Reduction, and Power-Trace Continuity

`PaperLib.Analysis.Matrix.BlockPolarReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Matrix/BlockPolarReduction.lean) · 19 public theorems · 4 definitions · 673 lines

For finite matrices over `[RCLike 𝕜]`, this module collects the reusable structural reductions for `2 × 2` positive semidefinite block matrices `fromBlocks P Q Qᴴ R`:

1. **Block-diagonal CFC, trace, and Loewner compression**:
- `PaperLib.Matrix.trace_fromBlocks`, `PaperLib.Matrix.PosSemidef.schattenNorm_rpow_eq_re_trace`, `PaperLib.Matrix.PosSemidef.fromBlocks_diag`, `PaperLib.Matrix.cfc_fromBlocks_diag`, `PaperLib.Matrix.fromBlocks_diag_rpow`.
- `PaperLib.Matrix.PosSemidef.two_smul_le_add_of_fromBlocks`: `(2 : ℝ) • Q ≤ P + R` for Hermitian `Q`.
2. **Schatten embeddings, zero-padding, and unitary polar reduction**:
- `PaperLib.Matrix.schattenNorm_fromBlocks_topLeft`, `PaperLib.Matrix.schattenNorm_fromBlocks_topRight`, `PaperLib.Matrix.schattenNorm_fromBlocks_botRight`, `PaperLib.Matrix.schattenNorm_fromBlocks_pad`.
- `PaperLib.Matrix.PosSemidef.fromBlocks_pad`, `PaperLib.Matrix.PosSemidef.exists_polar_reduction_fromBlocks`.
3. **Positive-definite perturbations, segments, and power-trace continuity**:
- `PaperLib.Matrix.posSemidef_fromBlocks_one_one`, `PaperLib.Matrix.PosDef.fromBlocks_two_one_one_two`, `PaperLib.Matrix.PosSemidef.fromBlocks_add_two_smul_one_posDef`, `PaperLib.Matrix.PosDef.fromBlocks_smul_offDiag`.
- `PaperLib.Matrix.PosSemidef.tendsto_re_trace_rpow_add_smul`, `PaperLib.Matrix.continuous_schattenNorm_rpow`, `PaperLib.Matrix.tendsto_schattenNorm_rpow_left`.

**Main results**

- `PaperLib.Matrix.PosSemidef.fromBlocks_pad`, `PaperLib.Matrix.PosSemidef.exists_polar_reduction_fromBlocks`
- `PaperLib.Matrix.PosSemidef.fromBlocks_add_two_smul_one_posDef`, `PaperLib.Matrix.PosDef.fromBlocks_smul_offDiag`
- `PaperLib.Matrix.PosSemidef.tendsto_re_trace_rpow_add_smul`, `PaperLib.Matrix.tendsto_schattenNorm_rpow_left`

**Literature-linked results**

- *theorem, close match* — Block padding, unitary polar reductions, and functional calculus trace bounds for 2x2 PSD blocks. (19 declarations; Audenaert 2005; Bhatia 1997)

**Sources**: [Hiai & Petz 2014](https://doi.org/10.1007/978-3-319-04150-6), *Introduction to Matrix Analysis and Applications*; [Audenaert 2005](https://doi.org/10.1016/j.laa.2005.08.017), *A norm compression inequality for block partitioned positive semidefinite matrices*; [Bhatia 1997](https://doi.org/10.1007/978-1-4612-0653-8), *Matrix Analysis*


### Real Schur Block-Triangular Form

`PaperLib.Analysis.Matrix.BlockRealSchur` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Matrix/BlockRealSchur.lean) · 22 public theorems · 3 definitions · 1,258 lines

This module establishes the real Schur orthogonal block-triangularization theorem (Horn and Johnson, *Matrix Analysis*, 2nd ed., Theorem 2.3.4(b)): every real square matrix $M \in M_{n \times n}(\mathbb{R})$ is orthogonally similar over $\mathbb{R}$ to a block upper-triangular matrix $B = Q^{\mathsf{T}} M Q$ ($Q \in O(n)$) whose diagonal blocks consist of $2 \times 2$ blocks similar to real conformal modal blocks $\begin{pmatrix} \alpha & \beta \\ -\beta & \alpha \end{pmatrix}$ ($\beta > 0$) corresponding to the nonreal complex conjugate eigenvalue pairs $\alpha \pm i\beta$ of $M$, followed by $1 \times 1$ diagonal entries equal to the real eigenvalues of $M$.

**Main declarations**

- `Matrix.realSchurBlockIndex`, `Matrix.realSchurBlockIndex_def`, `Matrix.realSchurBlockIndex_apply_of_lt`, `Matrix.realSchurBlockIndex_apply_of_ge`, `Matrix.realSchurBlockIndex_two_mul_add`, `Matrix.realSchurBlockIndex_two_mul_add_real`, `Matrix.monotone_realSchurBlockIndex`, `Matrix.surjective_realSchurBlockIndex`: monotone surjection partitioning `Fin n` (`2 * t + m = n`) into `t` blocks of size `2` followed by `m` blocks of size `1`.
- `Matrix.realSchurDiagBlock2`, `Matrix.realSchurDiagBlock2_def`, `Matrix.realSchurDiagBlock2_apply`, `Matrix.realSchurDiagBlock2_map`, `Matrix.realSchurDiagEntry1`, `Matrix.realSchurDiagEntry1_def`, `Matrix.realSchurDiagEntry1_map`: extraction of the `t` leading `2 × 2` diagonal blocks and `m` trailing `1 × 1` diagonal entries.
- `Matrix.BlockTriangular.charpoly_realSchur`: characteristic polynomial factorization of a block real Schur matrix into its `2 × 2` block characteristic polynomials and `1 × 1` linear factors.
- `Matrix.charpoly_realModalBlock`, `Matrix.isSimilar_realModalBlock_of_charpoly_fin_two`, `Matrix.realSchurDiagBlock2_isSimilar_realModalBlock_of_charpoly`, `Matrix.not_isSimilar_jordanBlockTwo_realModalBlock_zero`: characterization and similarity of `2 × 2` real conformal modal blocks from their quadratic characteristic polynomials when `β ≠ 0`, together with a defective Jordan sharpness witness at `β = 0`.
- `Matrix.two_mul_length_add_length_eq_of_roots_charpoly_eq`, `Matrix.exists_conjugate_pair_lists_roots_charpoly_complex`, `Matrix.exists_mem_orthogonalGroup_realSchur`, `Matrix.exists_mem_orthogonalGroup_realSchur_of_matrix`: existence of the real Schur orthogonal block-triangular form for any prescribed conjugate-pair and real-root decomposition of `(M.map (algebraMap ℝ ℂ)).charpoly`, and unconditionally for every real square matrix `M`.
- `Matrix.realSchur_witness_fin_three`: non-vacuity `3 × 3` witness exhibiting a non-block-triangular real matrix reduced by `O(3)` to a `2 × 2` modal block and a `1 × 1` real block.

**Literature-linked results**

- *theorem, exact match* — Real Schur orthogonal block-triangularization theorem M = Q B Q^T. (22 declarations; Horn & Johnson 2012; Watkins 2002)

**Sources**: [Trefethen & Bau 1997](https://doi.org/10.1137/1.9780898719574), *Numerical Linear Algebra*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Demmel 1997](https://doi.org/10.1137/1.9781611971446), *Applied Numerical Linear Algebra*; [Watkins 2002](https://doi.org/10.1002/0471249718), *Fundamentals of Matrix Computations*


### Block Resolvent Compression and Audenaert Schatten-Norm Inequalities

`PaperLib.Analysis.Matrix.BlockResolventCompression` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Matrix/BlockResolventCompression.lean) · 4 public theorems · 1 definitions · 1,393 lines

This module proves the block-matrix resolvent compression eigenvalue and trace bounds and the Audenaert block-matrix Schatten `p`-norm inequalities for `p ∈ [1, 2]` and `p ∈ [2, 3]` over an `RCLike` scalar field `𝕜` under standard Lean axioms.

**Main results**

- `PaperLib.Matrix.PosDef.eigenvalues₀_inv_add_mul_add_ge`: Courant–Fischer lower bound for the eigenvalues of `(R + D)^(1/2) (R⁻¹ + D) (R + D)^(1/2)`.
- `PaperLib.Matrix.PosDef.re_trace_neg_fromBlocks_add_smul_one_inv₁₂_mul_le`: off-diagonal block resolvent trace bound for `fromBlocks (P + s • 1) (t • Q) (t • Qᴴ) (R + s • 1)`.
- `PaperLib.Matrix.PosSemidef.schattenNorm_rpow_fromBlocks_le_of_mem_Icc_one_two`: Audenaert inequality for `1 ≤ p ≤ 2`.
- `PaperLib.Matrix.PosSemidef.le_schattenNorm_rpow_fromBlocks_of_mem_Icc_two_three`: Audenaert inequality for `2 ≤ p ≤ 3`.

**Literature-linked results**

- *theorem, exact match* — Block resolvent compression eigenvalue bounds and Audenaert Schatten p-norm bounds for p ∈ [1, 3]. (4 declarations; Audenaert 2005; Simon 2010)

**Sources**: [Bhatia 1997](https://doi.org/10.1007/978-1-4612-0653-8), *Matrix Analysis*; [Audenaert 2005](https://doi.org/10.1016/j.laa.2005.08.017), *A norm compression inequality for block partitioned positive semidefinite matrices*; [Simon 2010](https://doi.org/10.1090/surv/120), *Trace Ideals and Their Applications*


### Rank-Partitioned Singular Value Decomposition and Generalized Inverse Blocks

`PaperLib.Analysis.Matrix.BlockSVD` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Matrix/BlockSVD.lean) · 68 public theorems · 9 definitions · 1,024 lines

Connects Penrose generalized inverses (`PaperLib.LinearAlgebra.Matrix.GeneralizedInverse`) with Euclidean inner-product optimality and rank-partitioned real singular value decompositions: Euclidean least-squares (`{1,3}`) and minimum-norm (`{1,4}`) optimality over `[RCLike 𝕜]`; column-block projections and four-block orthogonal conjugation (`Matrix.blockConjLinearEquiv`); rank-partitioned real SVD (`Matrix.IsBlockSVD`, existence, transpose duality, rank, and SVD pseudoinverse formulas); complete Penrose block characterizations and `{1,2,3}`/`{1,2,4}` affine parametrizations around `A.pinv`; and `Fin 2` non-vacuity and sharpness witnesses.

**Main declarations**

- `Matrix.IsLeastSquaresInverse.norm_toEuclideanLin_sub_sq_add`, `Matrix.IsLeastSquaresInverse.norm_toEuclideanLin_sub_le`, `Matrix.IsLeastSquaresInverse.isLeast_norm_toEuclideanLin_sub`, `Matrix.IsLeastSquaresInverse.norm_toEuclideanLin_sub_eq_iff`, `Matrix.IsMinNormInverse.norm_toEuclideanLin_sq_add`, `Matrix.IsMinNormInverse.norm_toEuclideanLin_le`, `Matrix.IsMinNormInverse.isLeast_norm_of_isMinNormInverse`, `Matrix.IsMinNormInverse.norm_eq_norm_toEuclideanLin_iff`.
- `Matrix.colBlockLeft`, `Matrix.colBlockRight`, `Matrix.blockX`, `Matrix.blockY`, `Matrix.blockZ`, `Matrix.blockW`, `Matrix.blockReconstruct`, `Matrix.blockReconstruct_eq_sum`, `Matrix.blockConjLinearEquiv`.
- `Matrix.IsBlockSVD`, `Matrix.exists_isBlockSVD`, `Matrix.IsBlockSVD.transpose`, `Matrix.IsBlockSVD.rank_eq`, `Matrix.IsBlockSVD.pinv_eq`, `Matrix.IsBlockSVD.pinv_eq_colBlockLeft`.
- `Matrix.IsBlockSVD.isInnerInverse_iff_blockX`, `Matrix.IsBlockSVD.isOuterInverse_iff_blockW_of_isInnerInverse`, `Matrix.IsBlockSVD.isReflexiveInverse_iff_blocks`, `Matrix.IsBlockSVD.transpose_mul_eq_iff_blockY_of_isInnerInverse`, `Matrix.IsBlockSVD.isLeastSquaresInverse_iff_blocks`, `Matrix.IsBlockSVD.transpose_mul_self_eq_iff_blockZ_of_isInnerInverse`, `Matrix.IsBlockSVD.isMinNormInverse_iff_blocks`, `Matrix.IsBlockSVD.isReflexive_and_isLeastSquares_iff_exists_add_pinv`, `Matrix.IsBlockSVD.isReflexive_and_isMinNorm_iff_exists_add_pinv`, `Matrix.IsBlockSVD.isMoorePenroseInverse_iff_blocks`.

**Literature-linked results**

- *theorem, exact match* — Penrose {1,3}, {1,4}, and Moore-Penrose block characterizations via rank-partitioned SVD. (68 declarations; Horn & Johnson 2012; Albert 1969)

**Sources**: [Demmel 1997](https://doi.org/10.1137/1.9781611971446), *Applied Numerical Linear Algebra*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Trefethen & Bau 1997](https://doi.org/10.1137/1.9780898719574), *Numerical Linear Algebra*; [Albert 1969](https://doi.org/10.1137/0117041), *Conditions for Positive and Nonnegative Definiteness in Terms of Pseudoinverses*


### Block Schatten Norm Doubling, Compound-Matrix Weak Log-Majorization, and Operator Bounds

`PaperLib.Analysis.Matrix.BlockSchattenDoubling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Matrix/BlockSchattenDoubling.lean) · 5 public theorems · 1 definitions · 1,494 lines

For finite matrices over `[RCLike 𝕜]`, this module develops the Audenaert–Heinz–Bhatia doubling machinery for `2 × 2` positive semidefinite block matrices `fromBlocks P Q Qᴴ R` under standard Lean axioms:

**Main results**

- `PaperLib.Matrix.PosSemidef.l2_opNorm_sq_le_l2_opNorm_sqrt_mul_sqrt_of_fromBlocks`, `PaperLib.Matrix.PosSemidef.schattenNorm_sq_le_schattenNorm_sqrt_mul_sqrt_of_fromBlocks`.
- `PaperLib.Matrix.PosSemidef.two_mul_schattenNorm_rpow_le_add_of_fromBlocks`, `PaperLib.Matrix.PosSemidef.le_schattenNorm_rpow_fromBlocks_two_mul`, `PaperLib.Matrix.PosSemidef.le_schattenNorm_rpow_fromBlocks_of_two_to_four`.

**Literature-linked results**

- *theorem, exact match* — Audenaert-Heinz-Bhatia doubling inequalities for 2x2 positive semidefinite block Schatten norms. (5 declarations; Audenaert 2005; Zhan 2002)

**Sources**: [Simon 2010](https://doi.org/10.1090/surv/120), *Trace Ideals and Their Applications*; [Audenaert 2005](https://doi.org/10.1016/j.laa.2005.08.017), *A norm compression inequality for block partitioned positive semidefinite matrices*; [Zhan 2002](https://doi.org/10.1007/b83956), *Matrix Inequalities*


### Strict Block Schur Complements, LMI Equivalences, and Weighted Matrix Young Bounds

`PaperLib.Analysis.Matrix.BlockSchur` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Matrix/BlockSchur.lean) · 37 public theorems · 0 definitions · 728 lines

For finite matrices over ordered star-rings/fields (`ℝ`, `ℂ` under `ComplexOrder`, and general ordered fields `[Field K] [PartialOrder K] [StarRing K] [AddLeftMono K]`), this module develops:

1. **Strict `2 × 2` positive-definite block Schur complement equivalences**: `fromBlocks A B Bᴴ D` is positive definite if and only if the Schur complement is positive definite (given `A.PosDef` or `D.PosDef`), in `[Invertible _]`, field, and real transpose forms, along with field-level `.PosSemidef` versions without `[Invertible _]`.
2. **Negative-definite and negative-semidefinite LMI equivalences**: exact block equivalences for `-(fromBlocks A B Bᴴ (-D))`, `-(fromBlocks (-A) B Bᴴ D)`, `-(fromBlocks (-Q) B Bᴴ (-D))`, `W⁻¹` and `c • 1` block-diagonal substitutions, and Loewner `≤ 0` forms under `MatrixOrder`.
3. **Negative-definite perturbation slack**: for any real matrix `M` with `(-M).PosDef`, existence of `ε > 0` with `(-(M + ε • 1)).PosDef` (explicitly `ε = minEig (-M) / 2` on nonempty `n` and `ε = 1` on empty `n`), plus the `[RCLike 𝕜]` spectral dual `PosDef.exists_pos_posDef_sub_smul_one` and Loewner slack bound `posDef_neg_add_smul_one_of_smul_one_le`.
4. **Weighted matrix Young's inequality**: for `V : Matrix m m ℝ` with `V.PosDef`, completing the square on `V⁻¹` yields `2 * (ξ ⬝ᵥ (Γᵀ *ᵥ ftilde)) ≤ (Γ *ᵥ ξ) ⬝ᵥ (V⁻¹ *ᵥ (Γ *ᵥ ξ)) + ftilde ⬝ᵥ (V *ᵥ ftilde)` and its absolute-value strengthening.
5. **Non-vacuity and sharpness witnesses**: concrete `Fin 1 ⊕ Fin 1` and `Fin 2` witnesses for strict block Schur positivity, LMI negativity, slack, and Young bounds, together with semidefinite sharpness counterexamples.

**Main declarations**

- `Matrix.posDef_fromBlocks_iff_of_invertible₁₁`, `Matrix.posDef_fromBlocks_iff_of_invertible₂₂`, `Matrix.posDef_fromBlocks_iff_of_posDef₁₁`, `Matrix.posDef_fromBlocks_iff_of_posDef₂₂`, `Matrix.posSemidef_fromBlocks_iff_of_posDef₁₁`, `Matrix.posSemidef_fromBlocks_iff_of_posDef₂₂`, `Matrix.posDef_fromBlocks_transpose_iff_of_posDef₁₁`, `Matrix.posDef_fromBlocks_transpose_iff_of_posDef₂₂`.
- `Matrix.posDef_neg_fromBlocks_iff_of_posDef₁₁`, `Matrix.posDef_neg_fromBlocks_iff_of_posDef₂₂`, `Matrix.posSemidef_neg_fromBlocks_iff_of_posDef₁₁`, `Matrix.posSemidef_neg_fromBlocks_iff_of_posDef₂₂`, `Matrix.posDef_neg_fromBlocks_neg_iff_of_posDef₁₁`, `Matrix.posDef_neg_fromBlocks_neg_iff_of_posDef₂₂`, `Matrix.posSemidef_neg_fromBlocks_neg_iff_of_posDef₁₁`, `Matrix.posSemidef_neg_fromBlocks_neg_iff_of_posDef₂₂`, `Matrix.posDef_neg_fromBlocks_inv_iff_of_posDef₂₂`, `Matrix.posSemidef_neg_fromBlocks_inv_iff_of_posDef₂₂`, `Matrix.posDef_neg_fromBlocks_neg_inv_iff_of_posDef₂₂`, `Matrix.posDef_neg_fromBlocks_smul_one_iff₂₂`, `Matrix.posSemidef_neg_fromBlocks_smul_one_iff₂₂`, `Matrix.posDef_neg_fromBlocks_neg_smul_one_iff₂₂`, `Matrix.fromBlocks_conjTranspose_le_zero_iff_of_posDef₁₁`, `Matrix.fromBlocks_conjTranspose_le_zero_iff_of_posDef₂₂`, `Matrix.posDef_neg_fromBlocks_transpose_iff_of_posDef₁₁`, `Matrix.posDef_neg_fromBlocks_transpose_iff_of_posDef₂₂`, `Matrix.posSemidef_neg_fromBlocks_transpose_iff_of_posDef₁₁`, `Matrix.posSemidef_neg_fromBlocks_transpose_iff_of_posDef₂₂`, `Matrix.posDef_neg_fromBlocks_neg_transpose_iff_of_posDef₂₂`, `Matrix.posDef_neg_fromBlocks_inv_transpose_iff_of_posDef₂₂`, `Matrix.posDef_neg_fromBlocks_neg_inv_transpose_iff_of_posDef₂₂`, `Matrix.posDef_neg_fromBlocks_smul_one_transpose_iff₂₂`, `Matrix.posDef_neg_fromBlocks_neg_smul_one_transpose_iff₂₂`.
- `Matrix.posDef_neg_add_smul_one_of_smul_one_le`, `Matrix.PosDef.exists_pos_posDef_sub_smul_one`, `Matrix.exists_pos_posDef_neg_add_smul_one`.
- `Matrix.PosDef.two_mul_dotProduct_le`, `Matrix.PosDef.two_mul_abs_dotProduct_le`, `Matrix.PosDef.two_mul_dotProduct_mulVec_le`, `Matrix.PosDef.two_mul_abs_dotProduct_mulVec_le`.
- `Matrix.blockSchur_posDef_witness`, `Matrix.blockSchur_semidef_not_posDef_counterexample`.

**Literature-linked results**

- *theorem, exact match* — Strict 2x2 positive-definite block Schur complement equivalences and weighted matrix Young bounds. (38 declarations; Horn & Johnson 2012; Zhan 2002)

**Sources**: [Boyd, Ghaoui, Feron & Balakrishnan 1994](https://doi.org/10.1137/1.9781611970777), *Linear Matrix Inequalities in System and Control Theory*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Zhan 2002](https://doi.org/10.1007/b83956), *Matrix Inequalities*


### Kronecker Operator Norms and Block-Diagonal Two-by-Two Similarity Stability

`PaperLib.Analysis.Matrix.BlockSimilarityStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Matrix/BlockSimilarityStability.lean) · 36 public theorems · 3 definitions · 1,028 lines

For real matrices under the Euclidean $\ell^2$ operator norm (`Matrix.Norms.L2Operator`) and their Kronecker lifts $A \otimes I_E$ on $\ell^2(\iota, E)$ over an arbitrary real inner product space `E`, this module develops:

1. **Universal Kronecker $\ell^2$ operator-norm bounds**: the positive-semidefiniteness certificate `‖A‖ ^ 2 • 1 - Aᵀ * A ≥ 0` and the universal bounds `‖kronIdMap A x‖ ≤ ‖A‖ * ‖x‖` and `‖kronIdCLM A‖ ≤ ‖A‖`, plus identity and composition laws for `Matrix.kronIdCLM`.
2. **Fiberwise $2 \times 2$ block-diagonal matrices**: `Matrix.diagTwoByTwoBlock` on `κ ⊕ κ` and its $2 \times 2$ fiber `Matrix.diagTwoByTwoFiber`, with block-entry, multiplication, determinant, unit-determinant, characteristic polynomial, and $\ell^2$ operator-norm API.
3. **Real similarity contraction for $2 \times 2$ and block-diagonal matrices**: every real $2 \times 2$ matrix or `diagTwoByTwoBlock` whose complex spectrum lies in the open unit disk is real-similar to a strict $\ell^2$ contraction `Γ` (`‖Γ‖ < 1`), handling distinct real eigenvalues, complex-conjugate eigenvalues via `Matrix.realModalBlock`, and defective repeated eigenvalues uniformly for both empty and nonempty finite index types `κ`.
4. **Kronecker-lifted contractions and strong stability**: lifting the contraction similarity to `kronIdCLM` on `PiLp 2 (fun _ : κ ⊕ κ ↦ E)` and certifying `Matrix.IsStrongStable`, alongside non-vacuity and sharpness witnesses across all three spectral regimes and at the unit circle.

**Main declarations**

- `Matrix.posSemidef_l2_opNorm_sq_smul_one_sub_transpose_mul`, `Matrix.norm_kronIdMap_le_l2_opNorm`, `Matrix.norm_kronIdCLM_le_l2_opNorm`, `Matrix.kronIdCLM_id`, `Matrix.kronIdCLM_mul`.
- `Matrix.diagTwoByTwoFiber`, `Matrix.diagTwoByTwoFiber_def`, `Matrix.diagTwoByTwoFiber_apply`, `Matrix.det_diagTwoByTwoFiber`, `Matrix.diagTwoByTwoBlock`, `Matrix.diagTwoByTwoBlock_def`, `Matrix.diagTwoByTwoBlock_apply_inl_inl`, `Matrix.diagTwoByTwoBlock_apply_inl_inr`, `Matrix.diagTwoByTwoBlock_apply_inr_inl`, `Matrix.diagTwoByTwoBlock_apply_inr_inr`, `Matrix.diagTwoByTwoBlock_zero`, `Matrix.diagTwoByTwoBlock_one`, `Matrix.diagTwoByTwoBlock_map`, `Matrix.diagTwoByTwoBlock_mul`, `Matrix.diagTwoByTwoBlock_mul_eq_mul_of_fiber`, `Matrix.det_diagTwoByTwoBlock`, `Matrix.diagTwoByTwoBlock_det_isUnit_iff`, `Matrix.charpoly_diagTwoByTwoBlock`, `Matrix.l2_opNorm_diagTwoByTwoBlock_le`.
- `Matrix.aeval_charpoly_eq_zero_of_mulVec`, `Matrix.exists_realSimilarity_contraction_of_twoByTwo`, `Matrix.exists_realSimilarity_contraction_of_twoByTwo_of_charpoly`, `Matrix.exists_realSimilarity_contraction_diagBlocks`, `Matrix.exists_realSimilarity_contraction_diagBlocks_of_charpoly`, `Matrix.exists_kronIdCLM_similarity_contraction_diagBlocks`, `Matrix.exists_kronIdCLM_similarity_contraction_diagBlocks_of_charpoly`, `Matrix.isStrongStable_diagBlocks`, `Matrix.isStrongStable_diagBlocks_of_charpoly`.
- `Matrix.exists_realSimilarity_contraction_distinctReal_finTwo`, `Matrix.exists_realSimilarity_contraction_complexModal_finTwo`, `Matrix.exists_realSimilarity_contraction_jordanBlockTwo_half`, `Matrix.isStrongStable_mixedDiagBlocks_witness`, `Matrix.not_exists_realSimilarity_contraction_unitEigenvalue`.

**Literature-linked results**

- *theorem, close match* — Universal Kronecker l2 operator-norm bounds and 2x2 block-diagonal similarity stability. (36 declarations; Horn & Johnson 2012; Higham 2002)

**Sources**: [Horn & Johnson 1991](https://doi.org/10.1017/cbo9780511840371), *Topics in Matrix Analysis*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Bernstein 2009](https://doi.org/10.1515/9781400833344), *Matrix Mathematics*; [Higham 2002](https://doi.org/10.1137/1.9780898718027), *Accuracy and Stability of Numerical Algorithms*


### The Audeh–Kittaneh and Tao Block Singular Value Inequalities

`PaperLib.Analysis.Matrix.BlockSingularValue.AudehKittanehTao` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Matrix/BlockSingularValue/AudehKittanehTao.lean) · 21 public theorems · 2 definitions · 1,430 lines

This module formalizes the `J`-conjugation approach to singular-value inequalities for positive `2 × 2` block operators and positive semidefinite block matrices, establishing the Audeh–Kittaneh block inequality, the Hermitian sandwich corollary, and Tao's sharper block inequality along with its Ky Fan sum and unitarily invariant seminorm consequences.

**Main declarations**

- **Linear-map singular-value and Hermitian-dilation spectral helpers (`PaperLib.LinearMap`)**: `PaperLib.LinearMap.IsPositive.singularValues_eq_eigenvalues`, `PaperLib.LinearMap.singularValues_prodMap_withLpMap_zero_right`, `PaperLib.LinearMap.singularValues_prodMap_withLpMap_zero_left`, `PaperLib.LinearMap.singularValues_hermitianDilation`, `PaperLib.LinearMap.eigenvalues_hermitianDilation_of_lt`.
- **Operator-level `J`-conjugation, Audeh–Kittaneh, Hermitian sandwich, and Tao (`PaperLib.ContinuousLinearMap`, `PaperLib.UnitarilyInvariantSeminorm`)**: `PaperLib.ContinuousLinearMap.neg_prodMap_le_hermitianDilation_and_le_of_blockOp_nonneg`, `PaperLib.ContinuousLinearMap.singularValues_le_prodMap_of_blockOp_nonneg`, `PaperLib.ContinuousLinearMap.two_mul_singularValues_le_blockOp_of_nonneg`, `PaperLib.ContinuousLinearMap.singularValues_blockOp_le_two_mul_prodMap_of_nonneg`, `PaperLib.ContinuousLinearMap.singularValues_le_div_two_of_neg_le_and_le`, `PaperLib.ContinuousLinearMap.two_mul_kyFanSum_le_blockOp_of_nonneg`, `PaperLib.UnitarilyInvariantSeminorm.two_mul_map_blockOffDiag_le_blockOp`.
- **Block matrix inequalities and sharpness/refinement witnesses (`PaperLib.Matrix`, `PaperLib.UnitarilyInvariantSeminorm`)**: `PaperLib.Matrix.PosSemidef.singularValues_toEuclideanLin_le_fromBlocks_diag`, `PaperLib.Matrix.PosSemidef.two_mul_singularValues_toEuclideanLin_le_fromBlocks`, `PaperLib.Matrix.PosSemidef.singularValues_toEuclideanLin_fromBlocks_le_two_mul_diag`, `PaperLib.Matrix.IsHermitian.singularValues_toEuclideanLin_le_div_two_of_neg_le_and_le`, `PaperLib.Matrix.PosSemidef.two_mul_kyFanSum_toEuclideanLin_le_fromBlocks`, `PaperLib.UnitarilyInvariantSeminorm.two_mul_map_fromBlocks_zero_le_fromBlocks`, `PaperLib.UnitarilyInvariantSeminorm.two_mul_map_fromBlocks_conjTranspose_zero_le_fromBlocks`, `PaperLib.Matrix.exists_hermitian_sandwich_singularValues_one_lt`, `PaperLib.Matrix.exists_posSemidef_fromBlocks_strict_tao_refinement`.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in The Audeh–Kittaneh and Tao Block Singular Value Inequalities. (21 declarations; Aujla & Silva 2003; Ando & Hiai 2010; Bourin & Lee 2012)

**Sources**: [Bhatia 1997](https://doi.org/10.1007/978-1-4612-0653-8), *Matrix Analysis*; [Horn & Johnson 1991](https://doi.org/10.1017/cbo9780511840371), *Topics in Matrix Analysis*; [Aujla & Silva 2003](https://doi.org/10.1016/s0024-3795(02)00720-6), *Weak majorization inequalities and convex functions*; [Ando & Hiai 2010](https://doi.org/10.1007/s00208-010-0577-4), *Operator log-convex functions and operator means*; [Bourin & Lee 2012](https://doi.org/10.1112/blms/bds080), *Unitary orbits of Hermitian operators with convex or concave functions*


### Ando's Weak Majorization for Complex Combinations of Positive Semidefinite Matrices

`PaperLib.Analysis.Matrix.BlockSingularValue.ComplexSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Matrix/BlockSingularValue/ComplexSum.lean) · 52 public theorems · 2 definitions · 965 lines

This module formalizes Ando's weak majorization theorem for complex linear combinations of positive operators and positive semidefinite matrices, together with its unitarily invariant seminorm consequences, its commuting pointwise singular-value specialization, and the explicit `2 × 2` separation example showing that weak majorization cannot be strengthened to pointwise singular-value domination.

**Main declarations**

- **Operator-level weak majorization (`LinearMap`)**: `LinearMap.kyFanSum_sum_smul_le_of_isPositive`, `LinearMap.isWeaklyMajorizedBy_singularValues_sum_smul_of_isPositive`, `LinearMap.kyFanSum_smul_add_smul_le_of_isPositive`, `LinearMap.kyFanSum_add_I_smul_le_of_isPositive`, `LinearMap.kyFanSum_sub_I_smul_le_of_isPositive`, `LinearMap.singularValues_zero_add_I_smul_le_of_isPositive`, `LinearMap.singularValues_zero_sub_I_smul_le_of_isPositive`, `LinearMap.norm_toContinuousLinearMap_add_I_smul_le_of_isPositive`, `LinearMap.IsPositive.comp_of_commute`.
- **Unitarily invariant seminorm domination (`TauCeti.UnitarilyInvariantSeminorm`)**: `TauCeti.UnitarilyInvariantSeminorm.map_sum_smul_le_of_isPositive`, `TauCeti.UnitarilyInvariantSeminorm.map_smul_add_smul_le_of_isPositive`, `TauCeti.UnitarilyInvariantSeminorm.map_add_I_smul_le_of_isPositive`, `TauCeti.UnitarilyInvariantSeminorm.map_sub_I_smul_le_of_isPositive`, `TauCeti.UnitarilyInvariantSeminorm.map_toEuclideanLin_sum_smul_le_of_posSemidef`, `TauCeti.UnitarilyInvariantSeminorm.map_toEuclideanLin_smul_add_smul_le_of_posSemidef`, `TauCeti.UnitarilyInvariantSeminorm.map_toEuclideanLin_add_I_smul_le_of_posSemidef`, `TauCeti.UnitarilyInvariantSeminorm.map_toEuclideanLin_sub_I_smul_le_of_posSemidef`.
- **Matrix weak majorization, operator norm, and commuting specialization (`Matrix`)**: `Matrix.kyFanSum_toEuclideanLin_sum_smul_le_of_posSemidef`, `Matrix.isWeaklyMajorizedBy_singularValues_sum_smul_of_posSemidef`, `Matrix.kyFanSum_toEuclideanLin_smul_add_smul_le_of_posSemidef`, `Matrix.isWeaklyMajorizedBy_singularValues_smul_add_smul_of_posSemidef`, `Matrix.singularValues_zero_toEuclideanLin_sum_smul_le_of_posSemidef`, `Matrix.singularValues_zero_toEuclideanLin_smul_add_smul_le_of_posSemidef`, `Matrix.kyFanSum_toEuclideanLin_add_I_smul_le_of_posSemidef`, `Matrix.kyFanSum_toEuclideanLin_sub_I_smul_le_of_posSemidef`, `Matrix.isWeaklyMajorizedBy_singularValues_add_I_smul_of_posSemidef`, `Matrix.isWeaklyMajorizedBy_singularValues_sub_I_smul_of_posSemidef`, `Matrix.singularValues_zero_toEuclideanLin_add_I_smul_le_of_posSemidef`, `Matrix.singularValues_zero_toEuclideanLin_sub_I_smul_le_of_posSemidef`, `Matrix.l2_opNorm_sum_smul_le_of_posSemidef`, `Matrix.l2_opNorm_smul_add_smul_le_of_posSemidef`, `Matrix.l2_opNorm_add_I_smul_le_of_posSemidef`, `Matrix.l2_opNorm_sub_I_smul_le_of_posSemidef`, `Matrix.PosSemidef.mul_of_commute`, `Matrix.conjTranspose_mul_self_add_I_smul_of_commute`, `Matrix.sq_add_sq_le_add_sq_of_posSemidef_of_commute`, `Matrix.singularValues_toEuclideanLin_add_I_smul_le_of_commute`, `Matrix.singularValues_toEuclideanLin_sub_I_smul_le_of_commute`, `Matrix.singularValues_toEuclideanLin_smul_add_smul_le_of_commute`.
- **`2 × 2` separation between weak majorization and pointwise singular values (`Matrix`)**: `Matrix.andoSepS`, `Matrix.andoSepT`, `Matrix.posSemidef_andoSepS`, `Matrix.posSemidef_andoSepT`, `Matrix.singularValues_toEuclideanLin_andoSep_add_zero`, `Matrix.singularValues_toEuclideanLin_andoSep_add_one`, `Matrix.singularValues_toEuclideanLin_andoSep_add_I_smul_zero`, `Matrix.singularValues_toEuclideanLin_andoSep_add_I_smul_one`, `Matrix.singularValues_zero_andoSep_add_I_smul_lt`, `Matrix.kyFanSum_two_andoSep_add_I_smul_lt`, `Matrix.singularValues_one_andoSep_add_lt`, `Matrix.not_forall_posSemidef_singularValues_add_I_smul_le`, `Matrix.exists_posDef_singularValues_one_add_lt_add_I_smul`.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Ando's Weak Majorization for Complex Combinations of Positive Semidefinite Matrices. (25 declarations; Aujla & Silva 2003; Ando & Hiai 2010; Bourin & Lee 2012)
- *theorem, close match* — Theorems proved under standard Lean axioms in Ando's Weak Majorization for Complex Combinations of Positive Semidefinite Matrices. (25 declarations; Aujla & Silva 2003; Ando & Hiai 2010; Bourin & Lee 2012)
- *theorem, close match* — Theorems proved under standard Lean axioms in Ando's Weak Majorization for Complex Combinations of Positive Semidefinite Matrices. (2 declarations; Aujla & Silva 2003; Ando & Hiai 2010; Bourin & Lee 2012)

**Sources**: [Bhatia 1997](https://doi.org/10.1007/978-1-4612-0653-8), *Matrix Analysis*; [Horn & Johnson 1991](https://doi.org/10.1017/cbo9780511840371), *Topics in Matrix Analysis*; [Aujla & Silva 2003](https://doi.org/10.1016/s0024-3795(02)00720-6), *Weak majorization inequalities and convex functions*; [Ando & Hiai 2010](https://doi.org/10.1007/s00208-010-0577-4), *Operator log-convex functions and operator means*; [Bourin & Lee 2012](https://doi.org/10.1112/blms/bds080), *Unitary orbits of Hermitian operators with convex or concave functions*


