# Toeplitz Distribution

Area `PaperLib.Analysis.ToeplitzDistribution` of DeepMind's PaperLib: 8 modules, 206 public theorems, 41 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AsymptoticEquiv` | 27 | Asymptotically Equivalent Matrix Families and Gray's Theorem |
| `BlockMatrix` | 107 | Block Toeplitz and Hankel Matrices of Matrix-Valued Symbols |
| `BlockSzego` | 16 | Følner Exhaustions and Multivariate Block-Toeplitz Eigenvalue Distribution |
| `BlockToeplitz` | 21 | Multilevel Block-Toeplitz Matrices, Operator-Norm Bounds, and Bloch Vectors |
| `BlockToeplitzBlock` | 5 | Fourier Uniqueness for Matrix-Valued Symbols and Block Toeplitz Distribution Hypotheses |
| `FasinoTilli` | 7 | The Fasino–Tilli Zero-Distribution Theorem for Block Hankel Matrices |
| `SzegoTilli` | 7 | Szegő–Tilli Block Toeplitz Singular-Value and Eigenvalue Distribution Theorems |
| `TrigPoly` | 16 | Trigonometric Polynomial Case of the Szegő–Tilli Block Toeplitz Theorem |

### Asymptotically Equivalent Matrix Families and Gray's Theorem

`PaperLib.Analysis.ToeplitzDistribution.AsymptoticEquiv` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ToeplitzDistribution/AsymptoticEquiv.lean) · 27 public theorems · 2 definitions · 839 lines

This module develops the normalized Frobenius norm, asymptotic equivalence of square matrix families, Gray's eigenvalue distribution theorem, spectral cluster approximation from approximate eigenvectors, and a sharpness counterexample showing that uniform Euclidean operator-norm boundedness cannot be dropped for unbounded test functions.

**Main declarations**

- `Matrix.normalizedFrobeniusNorm`: the normalized Frobenius norm `|A| = ((card n)⁻¹ ∑ i j, ‖A i j‖²) ^ (1 / 2)` on `Matrix n n 𝕜`.
- `Matrix.IsAsymptoticallyEquivalent`: two families `A, B : (i : ι) → Matrix (n i) (n i) 𝕜` along a filter `l` have uniformly bounded Euclidean operator norms and `normalizedFrobeniusNorm (A i - B i) → 0`.
- `Matrix.tendsto_wassersteinEDist_spectralMeasure_of_isAsymptoticallyEquivalent`: convergence of quadratic Wasserstein distance between empirical spectral measures.
- `Matrix.tendsto_integral_spectralMeasure_sub_of_isAsymptoticallyEquivalent`: **Gray's theorem**, showing `∫ f dL_{A i} - ∫ f dL_{B i} → 0` for every continuous `f : ℝ → ℝ`.
- `Matrix.exists_eigenvalue_cluster_approx`, `Matrix.exists_real_eigenvalue_cluster_approx`: an approximate eigenvector `u` (`‖A u - μ u‖ < min ε (ε * δ)`) yields a nonempty spectral cluster `I = {i | |λᵢ - μ| < ε}` and an eigenvector expansion within `δ` (both complex Hermitian and real-symmetric matrices).
- `Matrix.exists_not_tendsto_integral_spectralMeasure_of_unbounded_l2_opNorm`: sharpness counterexample for `f(x) = x ^ 3` when the uniform operator-norm bound is omitted.

**Literature-linked results**

- *theorem, close match* — Proves spectral measure transfer along asymptotically equivalent families, approximate-eigenvector clustering, and counterexamples under unbounded operator norms. (27 declarations; Gray 1972; Tilli 1998)

**Sources**: [Gray 2005](https://doi.org/10.1561/9781933019680), *Toeplitz and Circulant Matrices: A Review*; [Gray 1972](https://doi.org/10.1109/tit.1972.1054924), *On the asymptotic eigenvalue distribution of Toeplitz matrices*; [Tyrtyshnikov 1996](https://doi.org/10.1016/0024-3795(94)00025-5), *A unifying approach to some old and new theorems on distribution and clustering*; [Tilli 1998](https://doi.org/10.1016/s0024-3795(97)10079-9), *Locally Toeplitz sequences: spectral properties and applications*


### Block Toeplitz and Hankel Matrices of Matrix-Valued Symbols

`PaperLib.Analysis.ToeplitzDistribution.BlockMatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ToeplitzDistribution/BlockMatrix.lean) · 107 public theorems · 16 definitions · 1,483 lines

Flags: 2 formalization caveats

This module develops finite block matrix infrastructure for rectangular and square matrix-valued integrable symbols `f : ℝ → Matrix (Fin s) (Fin t) ℂ` on `[-π, π]`:

1. **Matrix-valued Fourier coefficients and symbol reversal (`Matrix.fourierCoeffMat`, `Matrix.symbolReverse`)**: entrywise `fourierCoeffOn` matrix coefficients, Bochner integral representation, linearity, conjugate-transpose sign reversal, `a.e.` invariance, norm bounds, trigonometric monomial evaluations, and period reversal `θ ↦ f (-θ)` with `L¹` invariance on `(-π, π]` and `[-π, π]`.
2. **Rectangular and square block Toeplitz matrices (`Matrix.blockToeplitzSymbol`)**: block matrices `T_{m,n}(f)` of size `(m s) × (n t)`, `IsBlockToeplitz` invariance, `1 × 1` symbol correspondence with `Matrix.toeplitzSymbol`, linearity, conjugate-transpose duality, and Hermitian criteria for `a.e.` and pointwise Hermitian symbols.
3. **Hankel basis and block Hankel matrices (`Matrix.hankelBasis`, `Matrix.blockHankelSymbol`)**: anti-diagonal basis matrices `K_n^{(k)}`, block Hankel matrices `H_{m,n}(f)`, Kronecker expansion `H_n(f) = ∑_{k=1}^{2n-1} K_n^{(k)} ⊗ₖ f̂_k`, linearity, single-mode rank identity via `Matrix.rank_kronecker`, and uniform finite-rank bounds for trigonometric polynomials.
4. **Anti-identity flip matrices and rectangular Toeplitz–Hankel splitting (`Matrix.flipMatrix`)**: unitary Hermitian involution `W_n`, rectangular splitting of `T_{m,n}(f)` (`m ≥ n` and `n ≥ m`) with flipped residuals equal to block Hankel matrices of `f` and `symbolReverse f`, and the general `q × q` subblock decomposition of `T_{m₁ q, m₂ q}(f)` into diagonal `T_q(f)` blocks and flipped Hankel submatrices.
5. **Strided permutation matrices (`Matrix.blockStridedPerm`)**: unitary permutation matrix `Π_{p,ν,μ}` permuting `(Fin p × (Fin ν × Fin μ))` to `(Fin ν × (Fin p × Fin μ))`, exact Kronecker characterization `[I_ν ⊗ e_1^T; ...; I_ν ⊗ e_p^T] ⊗ I_μ`, and the block-Toeplitz rearrangement identity `Π_{p,ν,s} A Π_{p,ν,t}^T = T_p(F)`.
6. **Concrete non-vacuity and sharpness witnesses**: explicit low-dimensional matrix witnesses verifying rectangular splitting, Hankel rank bounds, and strided block rearrangement.

**Main declarations**

- `Matrix.fourierCoeffMat`, `Matrix.fourierCoeffMat_eq_integral`, `Matrix.fourierCoeffMat_zero`, `Matrix.fourierCoeffMat_add`, `Matrix.fourierCoeffMat_sub`, `Matrix.fourierCoeffMat_smul`, `Matrix.fourierCoeffMat_neg`, `Matrix.fourierCoeffMat_conjTranspose`, `Matrix.fourierCoeffMat_congr_ae`, `Matrix.norm_fourierCoeffMat_le`.
- `Matrix.symbolReverse`, `Matrix.symbolReverse_involutive`, `Matrix.fourierCoeffMat_symbolReverse`, `Matrix.integrableOn_symbolReverse_iff`, `Matrix.integrableOn_symbolReverse_Icc_iff`.
- `Matrix.blockToeplitzSymbol`, `Matrix.isBlockToeplitz_blockToeplitzSymbol`, `Matrix.blockToeplitzSymbol_eq_toeplitzSymbol`, `Matrix.conjTranspose_blockToeplitzSymbol`, `Matrix.isHermitian_blockToeplitzSymbol`.
- `Matrix.hankelBasis`, `Matrix.blockHankelSymbol`, `Matrix.blockHankelSymbol_eq_sum_hankelBasis_kronecker`, `Matrix.rank_blockHankelSymbol_trig_le`.
- `Matrix.flipMatrix`, `Matrix.flipMatrix_hermitian`, `Matrix.flipMatrix_mul_self`, `Matrix.flipMatrix_mem_unitaryGroup`, `Matrix.blockToeplitzSymbol_fromRows_eq`, `Matrix.lowerBlockToeplitzResidual_mul_flipMatrix`, `Matrix.blockToeplitzSymbol_fromCols_eq`, `Matrix.flipMatrix_mul_rightBlockToeplitzResidual`, `Matrix.blockToeplitzSymbol_subblock_diag`, `Matrix.blockToeplitzSymbol_subblock_lower_mul_flip`, `Matrix.flip_mul_blockToeplitzSymbol_subblock_upper`.
- `Matrix.stridedPermEquiv`, `Matrix.blockStridedPerm`, `Matrix.blockStridedPerm_mul_transpose`, `Matrix.blockStridedPerm_transpose_mul`, `Matrix.blockStridedPerm_mem_unitaryGroup`, `Matrix.blockStridedPerm_eq_kronecker`, `Matrix.blockStridedPerm_mul_blockMatrix_mul_transpose`.
- `Matrix.blockToeplitz_hankel_fin_two_three_witness`, `Matrix.blockStridedPerm_fin_two_witness`.

**Literature-linked results**

- *theorem, close match* — Proves adjoint/Hermiticity identities, Frobenius norms, strided block transposition equivalence, and explicit 2x2 / 1x2 matrix witness evaluations. (107 declarations; Widom 1974; Labahn, Choi & Cabay 1990)

**Sources**: [Chan & Jin 2007](https://doi.org/10.1137/1.9780898718850), *An Introduction to Iterative Toeplitz Solvers*; [Rissanen 1973](https://doi.org/10.1090/s0025-5718-1973-0329235-5), *Algorithms for triangular decomposition of block Hankel and Toeplitz matrices with application to factoring positive matrix polynomials*; [Akaike 1973](https://doi.org/10.1137/0124024), *Block Toeplitz Matrix Inversion*; [Labahn, Choi & Cabay 1990](https://doi.org/10.1137/0219006), *The Inverses of Block Hankel and Block Toeplitz Matrices*; [Widom 1974](https://doi.org/10.1016/0001-8708(74)90072-3), *Asymptotic behavior of block Toeplitz matrices and determinants*


### Følner Exhaustions and Multivariate Block-Toeplitz Eigenvalue Distribution

`PaperLib.Analysis.ToeplitzDistribution.BlockSzego` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ToeplitzDistribution/BlockSzego.lean) · 16 public theorems · 5 definitions · 929 lines

Følner families and norm-ball lattice exhaustions on $\mathbb{Z}^d$, asymptotic Bloch wave-packet action, Szegő–Tyrtyshnikov asymptotic multiplicativity of $d$-level block-Toeplitz matrices, and the multivariate Hermitian block-Toeplitz eigenvalue distribution theorem with its Gray–Szegő perturbation corollary.

**Main declarations**

- `Matrix.IsFolnerFamily`, `Matrix.latticeNormBall`, `Matrix.isFolnerFamily_latticeNormBall`, `Matrix.euclideanLatticeBall`, `Matrix.isFolnerFamily_euclideanBall`, `Matrix.tendsto_blochVector_mul_sub`, `Matrix.tendsto_inner_blochVector_blockToeplitzMatrix`.
- `Matrix.isAsymptoticallyEquivalent_blockToeplitzMatrix_mul`, `Matrix.isAsymptoticallyEquivalent_blockToeplitzMatrix_pow`, `Matrix.tendsto_integral_spectralMeasure_blockToeplitzMatrix`, `Matrix.tendsto_integral_spectralMeasure_of_isAsymptoticallyEquivalent_blockToeplitzMatrix`.

**Literature-linked results**

- *theorem, close match* — Proves asymptotic multiplicativity along Folner exhaustions and establishes the multidimensional Hermitian block-Toeplitz eigenvalue distribution theorem. (16 declarations; Tilli 1998; Tilli 1998)

**Sources**: [Böttcher & Grudsky 2000](https://doi.org/10.1007/978-3-0348-8395-5), *Toeplitz Matrices, Asymptotic Linear Algebra, and Functional Analysis*; [Rudin 1990](https://doi.org/10.1002/9781118165621), *Fourier Analysis on Groups*; [Tilli 1998](https://doi.org/10.1016/s0024-3795(97)00308-x), *Singular values and eigenvalues of non-Hermitian block Toeplitz matrices*; [Tilli 1998](https://doi.org/10.1080/03081089808818584), *A note on the spectral distribution of toeplitz matrices*


### Multilevel Block-Toeplitz Matrices, Operator-Norm Bounds, and Bloch Vectors

`PaperLib.Analysis.ToeplitzDistribution.BlockToeplitz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ToeplitzDistribution/BlockToeplitz.lean) · 21 public theorems · 3 definitions · 749 lines

This module develops $d$-level block-Toeplitz matrices associated with a continuous $N \times N$ matrix-valued symbol $\Phi : \mathbb{T}^d \to M_N(\mathbb{C})$ on finite lattice subsets $I \subset \mathbb{Z}^d$, their Parseval operator-norm bound, uniform approximation by matrix Fourier monomial symbols on $\mathbb{T}^d$, and normalized Bloch wave packets. Følner families on $\mathbb{Z}^d$, asymptotic Bloch action, and the multivariate Szegő / Tilli–Tyrtyshnikov eigenvalue distribution theorem live in `PaperLib.Analysis.ToeplitzDistribution.BlockSzego`.

**Main declarations**

- `Matrix.blockToeplitzMatrix`: the finite $d$-level block-Toeplitz matrix $T_I(\Phi)$ indexed by `I × Fin N` with `((m, i), (n, j))` entry `mFourierCoeff (fun α ↦ Φ α i j) (m - n)`.
- `Matrix.trace_blockToeplitzMatrix`: exact trace identity `(blockToeplitzMatrix Φ I).trace = I.card * ∫ α, (Φ α).trace`.
- `Matrix.isHermitian_blockToeplitzMatrix`: $T_I(\Phi)$ is Hermitian whenever $\Phi(\alpha)$ is Hermitian for all $\alpha \in \mathbb{T}^d$.
- `Matrix.l2_opNorm_blockToeplitzMatrix_le`: uniform Euclidean operator-norm bound `‖T_I(Φ)‖_op ≤ K` whenever `‖Φ α‖_op ≤ K` for all $\alpha \in \mathbb{T}^d$, proved via Parseval's identity on `UnitAddTorus (Fin d)`.
- `Matrix.fourierMonomialSymbol`, `Matrix.exists_mem_span_fourierMonomialSymbol_norm_sub_le`: matrix Fourier monomial symbols `α ↦ mFourier h α • A`, exact single-shift Toeplitz entries, and uniform operator-norm density of matrix trigonometric polynomials on `UnitAddTorus (Fin d)`.
- `Matrix.blochVector`, `Matrix.norm_blochVector`, `Matrix.inner_blochVector`: normalized Bloch vectors on `I × Fin N` and their isometric Euclidean norm and inner-product identities.

**Literature-linked results**

- *theorem, close match* — Establishes Hermiticity, operator-norm bounds by supremum symbol norms, linearity, and Bloch wave-packet inner-product asymptotics. (21 declarations; Widom 1974; Widom 1976)

**Sources**: [Chan & Jin 2007](https://doi.org/10.1137/1.9780898718850), *An Introduction to Iterative Toeplitz Solvers*; [Widom 1974](https://doi.org/10.1016/0001-8708(74)90072-3), *Asymptotic behavior of block Toeplitz matrices and determinants*; [Tilli 1998](https://doi.org/10.1016/s0024-3795(97)00308-x), *Singular values and eigenvalues of non-Hermitian block Toeplitz matrices*; [Widom 1976](https://doi.org/10.1016/0001-8708(76)90113-4), *Asymptotic behavior of block Toeplitz matrices and determinants. II*


### Fourier Uniqueness for Matrix-Valued Symbols and Block Toeplitz Distribution Hypotheses

`PaperLib.Analysis.ToeplitzDistribution.BlockToeplitzBlock` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ToeplitzDistribution/BlockToeplitzBlock.lean) · 5 public theorems · 1 definitions · 220 lines

Flags: 1 formalization caveat · states conjecture(s)

This module establishes Fourier coefficient uniqueness for matrix-valued interval-integrable symbols on `[-π, π]`, deduces almost-everywhere identification of adjoint and Hermitian symbols from asymptotic block-Toeplitz relations, and records the open asymptotic singular-value distribution hypothesis for multi-block Toeplitz matrices with irrational asymptotic block proportions.

**Main declarations**

- `Matrix.ae_eq_zero_of_forall_fourierCoeffMat_eq_zero`
- `Matrix.ae_eq_of_forall_fourierCoeffMat_eq`
- `Matrix.ae_conjTranspose_eq_of_forall_blockToeplitzSymbol_conjTranspose_eq`
- `Matrix.ae_isHermitian_of_forall_blockToeplitzSymbol_isHermitian`
- `Matrix.BlockToeplitzIrrationalProportionHypothesis`, `Matrix.blockToeplitzIrrationalProportionHypothesis_def`

**Literature-linked results**

- *conjecture, close match* — Open conjecture predicate asserting existence of a limiting univariate singular-value symbol on [0, 1] for multi-block Toeplitz matrices with asymptotically proportional block sizes. (1 declaration; Tilli 1998; Tilli 1998)
- *theorem, close match* — Proves almost-everywhere uniqueness of matrix-valued symbols from their block-Toeplitz Fourier data and verifies almost-everywhere Hermiticity criteria. (8 declarations; Tilli 1998; Tilli 1998)

**Sources**: [Böttcher & Grudsky 2000](https://doi.org/10.1007/978-3-0348-8395-5), *Toeplitz Matrices, Asymptotic Linear Algebra, and Functional Analysis*; [Tilli 1998](https://doi.org/10.1016/s0024-3795(97)00308-x), *Singular values and eigenvalues of non-Hermitian block Toeplitz matrices*; [Tilli 1998](https://doi.org/10.1080/03081089808818584), *A note on the spectral distribution of toeplitz matrices*


### The Fasino–Tilli Zero-Distribution Theorem for Block Hankel Matrices

`PaperLib.Analysis.ToeplitzDistribution.FasinoTilli` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ToeplitzDistribution/FasinoTilli.lean) · 7 public theorems · 7 definitions · 1,007 lines

Flags: 1 formalization caveat

This module establishes the one-dimensional Fasino–Tilli theorem (`Matrix.isWeylZeroDistributed_blockHankelSymbol`): for any block dimensions `s, t ≥ 1` and any Lebesgue-integrable matrix-valued symbol `f : ℝ → Matrix (Fin s) (Fin t) ℂ` on `[-π, π]`, the sequence of square block Hankel matrices `n ↦ Matrix.blockHankelSymbol n n f` is zero-distributed (`PaperLib.Matrix.IsWeylZeroDistributed`).

**Main declarations**

- `Matrix.schattenNorm_one_blockHankelSymbol_le`: trace-norm bound `‖H_n(g)‖₁ ≤ n min(s, t) (2π)⁻¹ ∫_{-π}^{π} ‖g(θ)‖ dθ`.
- `Matrix.exists_trigPoly_integral_norm_sub_lt`: `L¹` density of matrix-valued trigonometric polynomials on `[-π, π]`.
- `Matrix.isWeylZeroDistributed_blockHankelSymbol`: zero-distribution of `n ↦ H_n(f)` for every `L¹` matrix-valued symbol `f` with `s, t ≥ 1`.
- `Matrix.isWeylZeroDistributed_blockHankelSymbol_symbolReverse`: zero-distribution of `n ↦ H_n(f^R)` for the reversed symbol `f^R(θ) = f(-θ)`.
- `Matrix.fasinoTilliWitnessSymbol`, `Matrix.fasinoTilliWitnessSymbol_def`, `Matrix.fasinoTilliWitnessSymbol_apply`, `Matrix.isWeylZeroDistributed_fasinoTilliWitnessSymbol`: concrete `2 × 2` non-trigonometric-polynomial witness verifying `PaperLib.Matrix.IsWeylZeroDistributed`.

**Literature-linked results**

- *theorem, close match* — Proves that rectangular block Hankel matrices with L^1 matrix symbols are Weyl zero-distributed and illustrates zero distribution on fasinoTilliWitnessSymbol. (7 declarations; Fasino & Tilli 2000; Tyrtyshnikov 1996)

**Sources**: [Chan & Jin 2007](https://doi.org/10.1137/1.9780898718850), *An Introduction to Iterative Toeplitz Solvers*; [Fasino & Tilli 2000](https://doi.org/10.1016/s0024-3795(99)00251-7), *Spectral clustering properties of block multilevel Hankel matrices*; [Tyrtyshnikov 1996](https://doi.org/10.1016/0024-3795(94)00025-5), *A unifying approach to some old and new theorems on distribution and clustering*


### Szegő–Tilli Block Toeplitz Singular-Value and Eigenvalue Distribution Theorems

`PaperLib.Analysis.ToeplitzDistribution.SzegoTilli` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ToeplitzDistribution/SzegoTilli.lean) · 7 public theorems · 2 definitions · 1,172 lines

Flags: 1 formalization caveat

Building on the trigonometric polynomial case in `PaperLib.Analysis.ToeplitzDistribution.TrigPoly`, this module establishes the full one-dimensional Szegő–Tilli asymptotic singular-value and eigenvalue distribution theorems for square block Toeplitz matrices `T_n(f) = Matrix.blockToeplitzSymbol n n f` generated by Lebesgue-integrable matrix-valued symbols `f : ℝ → Matrix (Fin s) (Fin t) ℂ` on `[-π, π]`:

1. **Schatten-1 norm bound and `L¹` density**: proves the sharp nuclear norm estimate `‖T_n(g)‖_1 ≤ n min(s, t) (2π)^{-1} ∫_{-π}^π ‖g(θ)‖ dθ` via unitary factorization of the Toeplitz phase kernel `e^{-i(j-k)θ}` and operator-convexity of the Schatten-1 norm, and approximates arbitrary interval-integrable (and a.e. Hermitian) symbols in `L¹` operator norm by (everywhere-Hermitian) matrix-valued trigonometric polynomials.
2. **General integrable symbol distribution theorems (`Matrix.isWeylSingularValueDist_blockToeplitzSymbol`, `Matrix.isWeylEigenvalueDist_blockToeplitzSymbol`)**: combines the Schatten-1 norm bound with Lidskii / Hoffman–Wielandt / Mirsky `ℓ¹` perturbation bounds for ordered singular values and Hermitian eigenvalues to pass from trigonometric polynomials to general integrable symbols.
3. **Explicit worked example**: verifies both singular-value and eigenvalue asymptotic distributions on an explicit `2 × 2` non-constant Hermitian trigonometric matrix symbol.

**Main declarations**

- `Matrix.schattenNorm_one_blockToeplitzSymbol_le`
- `Matrix.exists_trigPolyMat_integral_norm_sub_lt`
- `Matrix.exists_isHermitian_trigPolyMat_integral_norm_sub_lt`
- `Matrix.isWeylSingularValueDist_blockToeplitzSymbol`
- `Matrix.isWeylEigenvalueDist_blockToeplitzSymbol`
- `Matrix.szegoTilliWitnessSymbol`, `Matrix.szegoTilliWitnessSymbol_isHermitian`, `Matrix.szegoTilliWitnessSymbol_dist_witness`

**Literature-linked results**

- *theorem, close match* — Extends block-Toeplitz asymptotic singular-value and Hermitian eigenvalue distribution from trigonometric polynomials to general L^1 matrix symbols. (7 declarations; Tilli 1998; Tilli 1998)

**Sources**: [Böttcher & Grudsky 2000](https://doi.org/10.1007/978-3-0348-8395-5), *Toeplitz Matrices, Asymptotic Linear Algebra, and Functional Analysis*; [Tilli 1998](https://doi.org/10.1080/03081089808818584), *A note on the spectral distribution of toeplitz matrices*; [Tilli 1998](https://doi.org/10.1016/s0024-3795(97)00308-x), *Singular values and eigenvalues of non-Hermitian block Toeplitz matrices*


### Trigonometric Polynomial Case of the Szegő–Tilli Block Toeplitz Theorem

`PaperLib.Analysis.ToeplitzDistribution.TrigPoly` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ToeplitzDistribution/TrigPoly.lean) · 16 public theorems · 5 definitions · 1,203 lines

This module establishes the unitary discrete Fourier transform (DFT) block-diagonalization of block circulant matrices and the first Szegő–Tilli asymptotic singular-value and eigenvalue distribution theorems for matrix-valued trigonometric polynomial symbols on `[-π, π]`:

1. **Unitary DFT block-diagonalization (`Matrix.normalizedDftUnitary`, `Matrix.dftBlock`)**: defines the normalized `n × n` unitary DFT matrix `F_n ∈ U(n)`, proves `(F_n ⊗ I_s)^* blockCirculant(B) (F_n ⊗ I_t) = diag_{j < n} B̂_j`, and derives exact average formulas for `PaperLib.Matrix.weylSingularValueAvg` and `PaperLib.Matrix.weylEigenvalueAvg` on block circulant matrices.
2. **Trigonometric polynomial case**: defines `Matrix.trigPolyMat` and the matching circular block tuple `Matrix.circulantTrigBlocks`, proves `dftBlock (circulantTrigBlocks K C n) j = trigPolyMat K C (-2π j / n)` and the uniform rank bound `rank(T_n(P) - C_n(P)) ≤ 2 K min(s, t)` for `n > 2 K`, establishes Riemann sum convergence `Matrix.tendsto_riemannSum_periodic` for `2π`-periodic continuous functions on `[-π, π]`, and deduces both `PaperLib.Matrix.IsWeylSingularValueDist` and `PaperLib.Matrix.IsWeylEigenvalueDist` for `T_n(P)`.

**Main declarations**

- `Matrix.normalizedDftUnitary`, `Matrix.normalizedDftUnitary_apply`, `Matrix.dftBlock`, `Matrix.dftBlock_def`, `Matrix.dftBlock_apply`, `Matrix.conjTranspose_normalizedDftUnitary_mul_blockCirculant_mul_normalizedDftUnitary`, `Matrix.weylSingularValueAvg_blockCirculant`, `Matrix.weylEigenvalueAvg_blockCirculant`.
- `Matrix.trigPolyMat`, `Matrix.trigPolyMat_def`, `Matrix.trigPolyMat_apply`, `Matrix.continuous_trigPolyMat`, `Matrix.periodic_trigPolyMat`, `Matrix.circulantTrigBlocks`, `Matrix.circulantTrigBlocks_def`, `Matrix.dftBlock_circulantTrigBlocks`, `Matrix.rank_blockToeplitzSymbol_sub_blockCirculant_le`, `Matrix.tendsto_riemannSum_periodic`, `Matrix.isWeylSingularValueDist_blockToeplitzSymbol_trigPolyMat`, `Matrix.isWeylEigenvalueDist_blockToeplitzSymbol_trigPolyMat`.

**Literature-linked results**

- *theorem, close match* — Proves unitary block-circulant diagonalization and establishes Szego-Tilli asymptotic singular-value and eigenvalue formulas for trigonometric matrix symbols. (16 declarations; Tilli 1998; Tilli 1998)

**Sources**: [Chan & Jin 2007](https://doi.org/10.1137/1.9780898718850), *An Introduction to Iterative Toeplitz Solvers*; [Tilli 1998](https://doi.org/10.1016/s0024-3795(97)00308-x), *Singular values and eigenvalues of non-Hermitian block Toeplitz matrices*; [Tilli 1998](https://doi.org/10.1016/s0024-3795(97)10079-9), *Locally Toeplitz sequences: spectral properties and applications*; [Tilli 1998](https://doi.org/10.1080/03081089808818584), *A note on the spectral distribution of toeplitz matrices*


