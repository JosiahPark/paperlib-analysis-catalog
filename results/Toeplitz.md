# Toeplitz

Area `PaperLib.Analysis.Toeplitz` of DeepMind's PaperLib: 46 modules, 1,799 public theorems, 338 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AnnularBlockToeplitz` | 32 | Annular Matrix-Valued Symbols and Doubly Infinite Block Toeplitz Matrices |
| `BandedPseudospectrum` | 12 | Banded Toeplitz Pseudospectra and Exponential Resolvent Growth |
| `Basic` | 81 | Toeplitz Matrices, Banded Toeplitz Matrices, and Diagonal-Averaging Projections |
| `Binormal` | 41 | Binormal Operators, Reducing-Subspace Block Calculus, and Scalar Toeplitz Binormality |
| `BlockDistribution` | 25 | Matrix-Valued Symbol Distributions, Block-Szegő, and Extradimensional Theorems |
| `BlockIndex` | 32 | Gohberg's Fredholm Criterion and Index Theorem for Block Toeplitz Operators |
| `BlockOperator` | 73 | Block Toeplitz and Block Laurent Operators on Vector-Valued Circle Spaces |
| `BlockToeplitz` | 51 | Multilevel Block-Toeplitz and Block-Circulant Matrices |
| `BlockToeplitz/VectorNehari` | 56 | Vectorial Nehari Theorem via Iterative Parrott Extension |
| `Circulant` | 11 | Riemann Grid Approximation and Multilevel Circulant Matrices |
| `Distribution` | 48 | Asymptotic Matrix-Sequence Distributions, Hermitian Dilations, and Approximating Classes (a.c.s.) |
| `EssentialRange` | 28 | Spectral Clustering, Essential Range, and Spectral Attraction |
| `ExponentialDecay` | 43 | Exponential-Decay Toeplitz Matrices, Band Truncation, and Spectral Positivity |
| `FejerRiesz` | 12 | Schwarz–Herglotz Evaluation on Nonvanishing Polynomials and Fejér–Riesz Factorization |
| `GammaCirculant` | 28 | Row-Circulant Matrix Algebras, DFT Diagonalization, and Γ-Dilation |
| `HardyInterop/ToeplitzHankelBridge` | 49 | Toeplitz, Hankel, and Weighted Shift Operator Interoperability Bridge |
| `Infinite` | 36 | Semi-Infinite Toeplitz Matrices and Banded Symbol Polynomials |
| `InfiniteMatrix` | 70 | Doubly Infinite Matrix Algebra, Triangularity, and Decay Classes |
| `LoopWinding` | 20 | Continuous Loop Winding Numbers and $\mathrm{GL}_k(\mathbb{C})$ Loop Homotopy |
| `Matrix` | 36 | Multilevel Kronecker Products, Anti-Identities, and Multilevel Toeplitz Matrices |
| `Normal` | 24 | Normal Banded Toeplitz Matrices and Structured Distance to Normality |
| `OffDiagonalOperator` | 96 | Off-Diagonal Sobolev Decay Norms for Toeplitz-in-Time Fourier Operators |
| `OffDiagonalTame` | 20 | Tame Off-Diagonal Sobolev Bounds and Witnesses for Toeplitz Operators |
| `OuterFunction` | 67 | Szegő Outer Functions, Taylor Recurrences, and Hardy-Space Realization |
| `ParamOffDiag` | 34 | Parameter-Dependent Weighted Off-Diagonal Operator Norms |
| `PosSemidef` | 37 | Unstructured and Banded-Toeplitz Distances to Positive Semidefiniteness |
| `Positivity` | 6 | Symmetry, Hermiticity, and Positive Definiteness of Multilevel Toeplitz Matrices |
| `RealDFT` | 54 | Frobenius Norm Calculus, Real Orthogonal DFT, and Frequency-Grid Circulants |
| `Symbol` | 14 | Trigonometric Symbols, Positivity Criteria, and Szegő's First Limit Theorem |
| `Szego` | 6 | The Multilevel Szegő Distribution Theorem |
| `SzegoLimit` | 5 | Szegő's First and Log-Determinant Limit Theorems for Wiener-Class Toeplitz Matrices |
| `TimeToeplitzOperator` | 103 | Time-Toeplitz Operators, Off-Diagonal Sobolev Norms, and Frequency Cutoffs |
| `TimeToeplitzSymmetry` | 74 | Reality and Reversibility Symmetries for Time-Toeplitz Operators |
| `TimeToeplitzTame` | 30 | Reconstruction and Tame Off-Diagonal Estimates for Time-Toeplitz Operators |
| `ToeplitzInverse` | 13 | Semi-Infinite Toeplitz Moment Matrices and Cholesky–Szegő Inversion |
| `TorusFourier` | 67 | Multivariate Fourier Boxes, Fourier Coefficients, and Trigonometric Approximation |
| `Tridiagonal` | 32 | Spectral Theory of Tridiagonal Toeplitz Matrices |
| `TridiagonalOperator` | 29 | Bounded Tridiagonal Toeplitz Operators on $\ell^2(\mathbb{N})$ |
| `TwoOffDiagonals` | 23 | Two-Off-Diagonal Toeplitz Matrices, Diagonal Similarity, and Reduced Spectral Blocks |
| `UnitCirclePolynomials` | 117 | Orthonormal Polynomials on the Unit Circle, Szegő's Kernel Theorem, and Weighted Hardy Spaces |
| `UnitLowerTriangular` | 14 | Unit Lower-Triangular Toeplitz Matrices and Forward Substitution |
| `VandermondeDecomposition` | 28 | Carathéodory–Fejér Vandermonde Decomposition of Hermitian Toeplitz Matrices |
| `VectorHardy` | 49 | Vector-Valued Hardy Spaces, Operator-Valued Toeplitz Operators, and Block Diagonalization |
| `WidomInverse` | 24 | Widom Block-Matrix Inversion and Quantitative Corner Asymptotics |
| `WienerSzego` | 42 | Wiener-Class Symmetric Toeplitz Matrices, Gray's Equivalence, and Szegő Limit Theorems |
| `ZeroDistributed` | 7 | Zero-Distributed Matrix Sequences |

### Annular Matrix-Valued Symbols and Doubly Infinite Block Toeplitz Matrices

`PaperLib.Analysis.Toeplitz.AnnularBlockToeplitz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Toeplitz/AnnularBlockToeplitz.lean) · 32 public theorems · 3 definitions · 862 lines

Under standard Lean axioms, foundations for matrix-valued symbols on concentric annuli around the origin and their associated doubly infinite block Toeplitz matrices over `ℂ`.

**Main declarations**

- Block Laurent coefficients & block Toeplitz matrices: `blockCoeff`, `blockCoeff_def`, `blockCoeff_apply`, `blockCoeff_eq_circleIntegral`, `blockCoeff_zero`, `blockCoeff_one`, `blockCoeff_add`, `blockCoeff_congr`, `blockToeplitz`, `blockToeplitz_def`, `blockToeplitz_apply_mul_add`, `blockToeplitz_shift`, `blockToeplitz_one`.
- Annular analyticity, radius independence & exponential decay: `IsAnalyticOnAnnulus`, `isAnalyticOnAnnulus_def`, `isAnalyticOnAnnulus_iff`, `blockCoeff_radius_indep`, `blockToeplitz_radius_indep`, `blockCoeff_exp_decay`, `blockToeplitz_exp_decay`.
- Multiplicativity of block Toeplitz matrices: `blockCoeff_mul_hasSum`, `blockToeplitz_mul_hasSum`, `blockToeplitz_mul_tsum`.
- Block triangularity from disk and exterior analyticity: `blockCoeff_eq_zero_of_neg_of_differentiableOn_ball`, `blockToeplitz_eq_zero_of_div_lt_of_differentiableOn_ball`, `blockToeplitz_eq_zero_of_mul_le_of_lt_of_differentiableOn_ball`, `blockCoeff_eq_zero_of_pos_of_differentiableOn_exterior`, `blockToeplitz_eq_zero_of_lt_div_of_differentiableOn_exterior`, `blockToeplitz_eq_zero_of_lt_of_mul_le_of_differentiableOn_exterior`.
- Double contour integral representations of semi-infinite block Toeplitz sums: `blockToeplitz_double_contour_top`, `blockToeplitz_double_contour_bottom`.

**Sources**: [Widom 1974](https://doi.org/10.1016/0001-8708(74)90072-3), *Asymptotic behavior of block Toeplitz matrices and determinants*; [Widom 1976](https://doi.org/10.1016/0001-8708(76)90113-4), *Asymptotic behavior of block Toeplitz matrices and determinants. II*; [Böttcher & Silbermann 1990](https://doi.org/10.1007/978-3-662-02652-6), *Analysis of Toeplitz Operators*; [Nikolski 2019](https://doi.org/10.1017/9781108182577), *Toeplitz Matrices and Operators*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*


### Banded Toeplitz Pseudospectra and Exponential Resolvent Growth

`PaperLib.Analysis.Toeplitz.BandedPseudospectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Toeplitz/BandedPseudospectrum.lean) · 12 public theorems · 3 definitions · 880 lines

For a finite-bandwidth complex sequence $c \colon \mathbb{Z} \to \mathbb{C}$ supported on $[-w, w]$, the associated Laurent symbol on the unit circle $\mathbb{T} = \mathbb{R}/\mathbb{Z}$ is the trigonometric polynomial \[ a(t) = \sum_{\ell = -w}^{w} c_\ell e^{2\pi i \ell t} \in C(\mathbb{T}, \mathbb{C}), \] which induces both the Toeplitz operator $T_a$ on the boundary Hardy space $H^2(\mathbb{T})$ and the $n \times n$ finite-section Toeplitz matrices $T_n(c) = (c_{i - j})_{0 \le i, j < n}$.

**Main declarations**

- `Matrix.pseudospectrum_conjTranspose`: conjugate-transpose symmetry of $\Lambda_\varepsilon(A)$.
- `Matrix.bandedLaurentSymbol`, `Matrix.bandedLaurentSymbol_def`, `Matrix.bandedLaurentSymbol_apply`, `Matrix.star_bandedLaurentSymbol`, `Matrix.fourierCoeff_bandedLaurentSymbol`: Laurent symbol of a banded Toeplitz sequence.
- `Matrix.bandedToeplitzOperator`, `Matrix.bandedToeplitzOperator_def`, `Matrix.adjoint_bandedToeplitzOperator`, `Matrix.inner_hardyBasis_bandedToeplitzOperator_hardyBasis`, `Matrix.spectrum_bandedToeplitzOperator`: associated Hardy-space Toeplitz operator and its spectrum.
- `Matrix.circleWindingNumber_eval_fourier_one`: winding number of a polynomial along the unit circle.
- `Matrix.exists_eventually_mem_pseudospectrum_bandedToeplitz`, `Matrix.exists_eventually_resolvent_norm_ge_pow_bandedToeplitz`: exponential pseudospectrum membership and resolvent-norm growth for banded Toeplitz matrices at nonzero winding points.

**Literature-linked results**

- *theorem, close match* — Establishes Trefethen-Reichel pseudospectral inclusion inside winding-number regions and proves exponential resolvent norm lower bounds. (12 declarations; Reichel & Trefethen 1992; Böttcher & Grudsky 2005)

**Sources**: [Trefethen & Embree 2005](https://doi.org/10.1515/9780691213101), *Spectra and Pseudospectra*; [Böttcher & Grudsky 2005](https://doi.org/10.1137/1.9780898717853), *Spectral Properties of Banded Toeplitz Matrices*; [Reichel & Trefethen 1992](https://doi.org/10.1016/0024-3795(92)90374-j), *Eigenvalues and pseudo-eigenvalues of Toeplitz matrices*


### Toeplitz Matrices, Banded Toeplitz Matrices, and Diagonal-Averaging Projections

`PaperLib.Analysis.Toeplitz.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Toeplitz/Basic.lean) · 81 public theorems · 10 definitions · 1,047 lines

Flags: 1 formalization caveat

This module develops foundational algebraic, symmetry, Frobenius-norm, and projection theory for finite square Toeplitz and `(2k + 1)`-banded Toeplitz matrices over general rings, characteristic-zero fields, and `ℝ`:

- **Toeplitz and `(2k + 1)`-banded predicates and constructors**: `Matrix.IsToeplitz`, `Matrix.IsBanded`, `Matrix.toeplitz`, `Matrix.bandedToeplitz`, `Matrix.IsShiftedSkewSymm`, `Matrix.bandedToeplitzSymPart`, and `Matrix.bandedToeplitzSkewPart`, together with closedness, convexity, entrywise `@[simp]` API, and the equivalence `A.IsToeplitz ∧ A.IsBanded k ↔ ∃ σ δ τ, A = bandedToeplitz n k σ δ τ`.
- **Algebraic, symmetry, and Frobenius norm properties**: linearity, transpose, symmetry and shifted skew-symmetry characterizations (`σ = τ` and `σ = -τ` when `k ≤ n / 2`), exact Frobenius norm identity for `bandedToeplitz n k σ δ τ` when `k ≤ n`, and symmetric/skew-symmetric Frobenius orthogonality splitting `‖T_{(k)} - X‖_F² = ‖T_{1,(k)}^* - X‖_F² + ‖T_{2,(k)}^* - δ I‖_F²`.
- **Diagonal-averaging Frobenius projections**: `Matrix.toeplitzDiagAvg`, `Matrix.toeplitzProj`, and `Matrix.bandedToeplitzProj`, proved to be the Frobenius-orthogonal projections (and unique closest approximations) onto the subspaces of Toeplitz and `(2k + 1)`-banded Toeplitz matrices.

**Main declarations**

- `Matrix.IsToeplitz`, `Matrix.IsBanded`, `Matrix.toeplitz`, `Matrix.bandedToeplitz`, `Matrix.IsShiftedSkewSymm`, `Matrix.bandedToeplitzSymPart`, `Matrix.bandedToeplitzSkewPart`.
- `Matrix.isSymm_bandedToeplitz_iff`, `Matrix.isShiftedSkewSymm_bandedToeplitz_iff`, `Matrix.frobenius_norm_sq_bandedToeplitz`, `Matrix.frobenius_inner_eq_zero_of_isSymm_of_skew`, `Matrix.frobenius_norm_sq_bandedToeplitz_sub_isSymm`.
- `Matrix.toeplitzDiagAvg`, `Matrix.toeplitzProj`, `Matrix.bandedToeplitzProj`, `Matrix.frobenius_norm_sub_toeplitzProj_le`, `Matrix.frobenius_norm_sub_toeplitzProj_eq_iff`, `Matrix.frobenius_norm_sub_bandedToeplitzProj_le`, `Matrix.frobenius_norm_sub_bandedToeplitzProj_eq_iff`.

**Literature-linked results**

- *theorem, close match* — Proves closure under transpose/conjugate/scaling, orthogonal symmetry-skew splitting, Frobenius norm decomposition, and best-approximation optimality of bandedToeplitzProj. (81 declarations; Böttcher & Grudsky 2005; Böttcher & Grudsky 2000)

**Sources**: [Gray 2005](https://doi.org/10.1561/9781933019680), *Toeplitz and Circulant Matrices: A Review*; [Böttcher & Grudsky 2005](https://doi.org/10.1137/1.9780898717853), *Spectral Properties of Banded Toeplitz Matrices*; [Meyer 2000](https://doi.org/10.1137/1.9780898719512), *Matrix Analysis and Applied Linear Algebra*; [Böttcher & Grudsky 2000](https://doi.org/10.1007/978-3-0348-8395-5), *Toeplitz Matrices, Asymptotic Linear Algebra, and Functional Analysis*


### Binormal Operators, Reducing-Subspace Block Calculus, and Scalar Toeplitz Binormality

`PaperLib.Analysis.Toeplitz.Binormal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Toeplitz/Binormal.lean) · 41 public theorems · 6 definitions · 1,432 lines

Foundational theory of binormal bounded linear operators (`T† * T` commuting with `T * T†`), unitary invariance of binormality and reducibility, reducing-subspace and `2 × 2` / `ℓ²` block criteria for normality and binormality, and scalar Toeplitz binormality on boundary Hardy space `TauCeti.HardySpace` (`H²(𝕋)`), proved under standard Lean axioms.

**Main definitions**

- `PaperLib.ContinuousLinearMap.IsBinormal`: a bounded operator `T : H →L[𝕜] H` is binormal when `T† * T` and `T * T†` commute.
- `PaperLib.Submodule.orthogonalSplitEquiv`: canonical linear isometric equivalence `H ≃ₗᵢ[𝕜] WithLp 2 (↥M × ↥Mᗮ)` induced by an orthogonal projection onto `M`.
- `PaperLib.BlockToeplitz.IsBoundedType`: essentially bounded symbols `φ ∈ L∞(𝕋)` representable as a ratio `φ₁ / φ₂` of bounded analytic multipliers in `hardyMultiplierAlgebra` (`φ₂ ≠ 0`).

**Main results**

- **Binormal operators & conjugation invariance**: `PaperLib.ContinuousLinearMap.isBinormal_def`, `PaperLib.ContinuousLinearMap.isBinormal_iff`, `PaperLib.IsStarNormal.isBinormal`, `PaperLib.ContinuousLinearMap.IsQuasinormal.isBinormal`, `PaperLib.ContinuousLinearMap.isBinormal_adjoint_iff`, `PaperLib.ContinuousLinearMap.isBinormal_conj_iff`, `PaperLib.ContinuousLinearMap.isBinormal_unitaryConj_iff`.
- **Reducing subspaces & block criteria**: `PaperLib.Submodule.starProjection_comp_linearIsometryEquiv`, `PaperLib.Submodule.orthogonal_map_linearIsometryEquiv`, `PaperLib.Submodule.isReducing_map_conj_iff`, `PaperLib.Submodule.isReducing_map_unitaryConj_iff`, `PaperLib.ContinuousLinearMap.isReducibleOperator_conj_iff`, `PaperLib.ContinuousLinearMap.isReducibleOperator_unitaryConj_iff`, `PaperLib.Submodule.orthogonalSplitEquiv_def`, `PaperLib.Submodule.orthogonalSplitEquiv_apply`, `PaperLib.Submodule.orthogonalSplitEquiv_symm_apply`, `PaperLib.Submodule.isReducing_iff_blockOp_offDiag_zero`, `PaperLib.ContinuousLinearMap.isReducing_mapsTo`, `PaperLib.ContinuousLinearMap.isReducing_orthogonal_mapsTo`, `PaperLib.ContinuousLinearMap.conj_orthogonalSplitEquiv_of_isReducing`, `PaperLib.ContinuousLinearMap.isBinormal_blockOp_iff`, `PaperLib.ContinuousLinearMap.isStarNormal_blockOp_iff`, `PaperLib.ContinuousLinearMap.isBinormal_blockOp_diag_iff`, `PaperLib.ContinuousLinearMap.isBinormal_iff_restrict_of_isReducing`, `PaperLib.ContinuousLinearMap.isBinormal_lp_mapCLM_iff`.
- **Scalar Toeplitz binormality & bounded type**: `PaperLib.BlockToeplitz.isBinormal_toeplitz_iff_isSelfAdjoint`, `PaperLib.BlockToeplitz.isBinormal_toeplitz_smul_of_isInnerMultiplier`, `PaperLib.BlockToeplitz.isBinormal_toeplitz_star_smul_of_isInnerMultiplier`, `PaperLib.BlockToeplitz.isBinormal_toeplitz_iff_isStarNormal_of_trigPoly`, `PaperLib.BlockToeplitz.isBoundedType_def`, `PaperLib.BlockToeplitz.isBoundedType_iff`, `PaperLib.BlockToeplitz.ae_ne_zero_of_mem_hardyMultiplierAlgebra`, `PaperLib.BlockToeplitz.isBoundedType_iff_ae_div`, `PaperLib.BlockToeplitz.isBoundedType_of_mem_hardyMultiplierAlgebra`, `PaperLib.BlockToeplitz.isBoundedType_fourierLp`, `PaperLib.BlockToeplitz.IsBoundedType.add`, `PaperLib.BlockToeplitz.IsBoundedType.mul`, `PaperLib.BlockToeplitz.IsBoundedType.smul`.
- **Concrete shift & Toeplitz examples**: `PaperLib.ContinuousLinearMap.isBinormal_shift2Op`, `PaperLib.ContinuousLinearMap.not_isStarNormal_shift2Op_block`, `PaperLib.BlockToeplitz.not_isBinormal_toeplitz_fourier_add`.

**Sources**: [Brown 1954](https://doi.org/10.2307/2372582), *The Unitary Equivalence of Binormal Operators*; [Campbell 1972](https://doi.org/10.2307/2037922), *Linear Operators for which T*T and TT* Commute*; [Halmos & Brown 1964](https://doi.org/10.1515/crll.1964.213.89), *Algebraic Properties of Toeplitz operators.*; [Böttcher & Silbermann 2006](https://doi.org/10.1007/3-540-32436-4), *Analysis of Toeplitz Operators*; [Douglas 1998](https://doi.org/10.1007/978-1-4612-1656-8), *Banach Algebra Techniques in Operator Theory*; [Conway 2007](https://doi.org/10.1007/978-1-4757-4383-8), *A Course in Functional Analysis*


### Matrix-Valued Symbol Distributions, Block-Szegő, and Extradimensional Theorems

`PaperLib.Analysis.Toeplitz.BlockDistribution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Toeplitz/BlockDistribution.lean) · 25 public theorems · 5 definitions · 1,228 lines

Flags: 2 formalization caveats

This module develops asymptotic spectral and singular-value distribution theory for matrix-valued symbols `f : (Fin k → ℝ) → Matrix (Fin r) (Fin r) ℂ`, multilevel block-circulant and block-Toeplitz matrices, and isometric projections (the extradimensional theorem). All proofs use standard Lean axioms.

**Main declarations**

- **Matrix-valued symbol functionals and distributions (`MeasureTheory`, `Matrix`)**: `MeasureTheory.matrixSymbolEigenvalueFunctional`, `MeasureTheory.matrixSymbolSingularValueFunctional`, `MeasureTheory.matrixSymbolEigenvalueFunctional_eq_sum_eigenvalues₀`, `MeasureTheory.matrixSymbolSingularValueFunctional_eq_eigenvalueFunctional_norm`, `Matrix.HasMatrixSymbolEigenvalueDist`, `Matrix.HasMatrixSymbolSingularValueDist`, pullback along filters (`comp_tendsto`), unitary similarity and permutation similarity invariance (`unitary_conj`, `submatrix_equiv`), and the Hermitian singular-value implication (`Matrix.HasMatrixSymbolSingularValueDist.of_hermitian_hasMatrixSymbolEigenvalueDist`).
- **Block-Szegő / Tilli distribution theorems for matrix trigonometric polynomials (`Matrix`)**: `Matrix.hasMatrixSymbolEigenvalueDist_multilevelBlockCirculant_of_isMatrixTrigPolyDeg`, `Matrix.hasMatrixSymbolEigenvalueDist_multilevelBlockToeplitz_of_isMatrixTrigPolyDeg`, and `Matrix.hasMatrixSymbolSingularValueDist_multilevelBlockToeplitz_of_isMatrixTrigPolyDeg`.
- **Extradimensional theorem (`Matrix`)**: `Matrix.hasFunctionalEigenvalueDist_isometry_iff`, `Matrix.hasFunctionalSingularValueDist_isometry_iff`, `Matrix.hasMatrixSymbolEigenvalueDist_isometry_iff`, `Matrix.hasMatrixSymbolSingularValueDist_isometry_iff`, `Matrix.hasMatrixSymbolEigenvalueDist_submatrix_iff`, and `Matrix.hasMatrixSymbolSingularValueDist_submatrix_iff`.

**Literature-linked results**

- *theorem, close match* — Establishes Hermitian/singular-value invariance under block size lifting, asymptotic submatrix distribution stability, and continuous-test limit transfer. (25 declarations; Tilli 1998; Tilli 1998)

**Sources**: [Böttcher & Grudsky 2000](https://doi.org/10.1007/978-3-0348-8395-5), *Toeplitz Matrices, Asymptotic Linear Algebra, and Functional Analysis*; [Tyrtyshnikov 1996](https://doi.org/10.1016/0024-3795(94)00025-5), *A unifying approach to some old and new theorems on distribution and clustering*; [Tilli 1998](https://doi.org/10.1016/s0024-3795(97)00308-x), *Singular values and eigenvalues of non-Hermitian block Toeplitz matrices*; [Tilli 1998](https://doi.org/10.1080/03081089808818584), *A note on the spectral distribution of toeplitz matrices*


### Gohberg's Fredholm Criterion and Index Theorem for Block Toeplitz Operators

`PaperLib.Analysis.Toeplitz.BlockIndex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Toeplitz/BlockIndex.lean) · 32 public theorems · 6 definitions · 1,060 lines

This module establishes the Fredholm theory, essential spectrum, Gohberg index formula, and sequence-space (`ℓ²(ℕ)` and `ℓ²(ℤ)`) spectral theorems for finite-multiplicity block Toeplitz and block Laurent operators with continuous `(k × k)` matrix-valued symbols on `UnitAddCircle`:

- **Fredholmness criterion and essential spectrum**: `Toeplitz.isFredholm_blockToeplitz_iff` proves that `blockToeplitz f` is Fredholm on `HardyVecSpace k` if and only if `det(f(t)) ≠ 0` for every `t ∈ UnitAddCircle`, combining Atkinson's theorem with block Toeplitz semicommutator compactness for sufficiency and pairwise-orthogonal high-frequency Hardy Dirichlet wave-packets for necessity; `Toeplitz.essentialSpectrum_blockToeplitz` identifies the Fredholm essential spectrum of `blockToeplitz f` with `Toeplitz.detRange f`.
- **Gohberg's block Toeplitz index formula and Weyl/spectral corollaries**: `Toeplitz.index_blockToeplitz` proves `ind(T_f) = -wind(det ∘ f)` by deforming `f` inside `GL_k(ℂ)` to `diag(1, …, 1, e_w)` (`Toeplitz.exists_gl_homotopy_diagonal_fourier`), invoking local constancy of the Fredholm index along continuous paths of Fredholm operators, and evaluating the diagonal monomial index sum; `Toeplitz.isWeyl_blockToeplitz_iff` and `Toeplitz.mem_spectrum_blockToeplitz_of_unitCircleWinding_ne_zero` deduce the Weyl-operator characterization and winding-number spectral inclusion.
- **Interleaved sequence-space operators on `ℓ²(ℕ)` and `ℓ²(ℤ)`**: `Toeplitz.blockToeplitzLp` and `Toeplitz.blockLaurentLp` conjugate `blockToeplitz f` and `blockLaurent f` across the canonical interleaving unitary equivalences `Toeplitz.hardyVecEquivLp` and `Toeplitz.circleL2VecEquivLp`, recording their block-Toeplitz and block-Laurent Fourier matrix entries on standard basis vectors and transferring Fredholmness, Fredholm index, essential spectrum, and full spectrum.

**Main declarations**

- `Toeplitz.isFredholm_blockToeplitz_iff`, `Toeplitz.essentialSpectrum_blockToeplitz`.
- `Toeplitz.index_blockToeplitz`, `Toeplitz.isWeyl_blockToeplitz_iff`, `Toeplitz.mem_spectrum_blockToeplitz_of_unitCircleWinding_ne_zero`.
- `Toeplitz.blockToeplitzLp`, `Toeplitz.blockToeplitzLp_single_apply`, `Toeplitz.isFredholm_blockToeplitzLp_iff`, `Toeplitz.essentialSpectrum_blockToeplitzLp`, `Toeplitz.index_blockToeplitzLp`, `Toeplitz.spectrum_blockToeplitzLp`, `Toeplitz.mem_spectrum_blockToeplitzLp_of_unitCircleWinding_ne_zero`.
- `Toeplitz.blockLaurentLp`, `Toeplitz.blockLaurentLp_single_apply`, `Toeplitz.isFredholm_blockLaurentLp_iff`, `Toeplitz.essentialSpectrum_blockLaurentLp`, `Toeplitz.spectrum_blockLaurentLp`.

**Literature-linked results**

- *theorem, close match* — Proves invertibility and essential spectrum characterizations for block Laurent symbols and establishes Gohberg's block Fredholm criterion and determinant winding index formula. (32 declarations; Böttcher & Grudsky 2000; Borodin & Okounkov 2000)

**Sources**: [Upmeier 1995](https://doi.org/10.1007/978-3-0348-9246-9), *Toeplitz Operators and Index Theory in Several Complex Variables*; [Böttcher & Grudsky 2000](https://doi.org/10.1007/978-3-0348-8395-5), *Toeplitz Matrices, Asymptotic Linear Algebra, and Functional Analysis*; [Borodin & Okounkov 2000](https://doi.org/10.1007/bf01192827), *A Fredholm determinant formula for Toeplitz determinants*


### Block Toeplitz and Block Laurent Operators on Vector-Valued Circle Spaces

`PaperLib.Analysis.Toeplitz.BlockOperator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Toeplitz/BlockOperator.lean) · 73 public theorems · 23 definitions · 1,435 lines

This module develops the operator-theoretic foundations of finite-multiplicity block Toeplitz operators on the vector-valued Hardy space `H²(𝕋, ℂᵏ)` and block Laurent (multiplication) operators on `L²(𝕋, ℂᵏ)`, together with canonical Hilbert-space sequence-space isometries onto `ℓ²(ℕ, ℂ)` and `ℓ²(ℤ, ℂ)`:

- **Vector-valued circle spaces and matrix symbols**: `Toeplitz.HardyVecSpace`, `Toeplitz.CircleL2VecSpace`, `Toeplitz.CircleLinfMatrix`, and `Toeplitz.continuousMatrixToLinf` embedding continuous matrix symbols `C(UnitAddCircle, Matrix (Fin k) (Fin k) ℂ)` into `L^∞(𝕋, M_k(ℂ))`.
- **Block Toeplitz calculus, diagonal index, and semicommutator compactness**: `Toeplitz.blockToeplitzLinf` and `Toeplitz.blockToeplitz`, linearity, Hilbert-space adjoints, continuity in the symbol topology, diagonal decomposition of Fredholmness and Fredholm index (`Toeplitz.isFredholm_blockToeplitzLinf_diagonal_iff`, `Toeplitz.index_blockToeplitzLinf_diagonal`), and compactness of the block Toeplitz semicommutator `T_A T_B - T_{AB}` when the right symbol `B` is continuous (`Toeplitz.isCompactOperator_blockToeplitz_comp_sub_mul`).
- **Block Laurent calculus and Gohberg--Goldberg--Kaashoek spectral theorem**: `Toeplitz.blockLaurentLinf`, `Toeplitz.blockLaurent`, `Toeplitz.detRange`, multiplicativity, invertibility when `det(f(t)) ≠ 0` everywhere, the Fredholmness characterization `(blockLaurent f).IsFredholm ↔ ∀ t, (f t).det ≠ 0` via localized orthogonal wave-packets on shrinking circle annuli, and exact equality of both the Fredholm essential spectrum and the full spectrum of `blockLaurent f` with `detRange f`.
- **Interleaving sequence-space isometries and unitary conjugation invariance**: `Toeplitz.hardyVecEquivLp` (`H²(𝕋, ℂᵏ) ≃ₗᵢ[ℂ] ℓ²(ℕ, ℂ)`), `Toeplitz.circleL2VecEquivLp` (`L²(𝕋, ℂᵏ) ≃ₗᵢ[ℂ] ℓ²(ℤ, ℂ)`), and unitary conjugation preservation for Fredholmness, Fredholm index, spectrum, and Fredholm essential spectrum.

**Main declarations**

- `Toeplitz.HardyVecSpace`, `Toeplitz.CircleL2VecSpace`, `Toeplitz.CircleLinfMatrix`, `Toeplitz.continuousMatrixToLinf`.
- `Toeplitz.blockToeplitzLinf`, `Toeplitz.blockToeplitz`, `Toeplitz.adjoint_blockToeplitzLinf`, `Toeplitz.adjoint_blockToeplitz`, `Toeplitz.continuous_blockToeplitz`, `Toeplitz.isFredholm_blockToeplitzLinf_diagonal_iff`, `Toeplitz.index_blockToeplitzLinf_diagonal`, `Toeplitz.isCompactOperator_blockToeplitz_comp_sub_mul`, `Toeplitz.isCompactOperator_blockToeplitz_comp_sub_blockToeplitz_mul`.
- `Toeplitz.blockLaurentLinf`, `Toeplitz.blockLaurent`, `Toeplitz.blockLaurent_isUnit_of_det_ne_zero`, `Toeplitz.detRange`, `Toeplitz.isFredholm_blockLaurent_iff`, `Toeplitz.essentialSpectrum_blockLaurent_eq_detRange`, `Toeplitz.spectrum_blockLaurent_eq_detRange`.
- `Toeplitz.hardyVecEquivLp`, `Toeplitz.circleL2VecEquivLp`, `Toeplitz.isFredholm_conj_linearIsometryEquiv`, `Toeplitz.index_conj_linearIsometryEquiv`, `Toeplitz.spectrum_conj_linearIsometryEquiv`, `Toeplitz.essentialSpectrum_conj_linearIsometryEquiv`.

**Literature-linked results**

- *theorem, close match* — Proves boundedness, adjoint identities, isometric conjugation to sequence spaces, and spectrum/essential-spectrum preservation under unitary equivalence. (73 declarations; Gu, Hendricks & Rutherford 2006; Widom 1974)

**Sources**: [Böttcher & Grudsky 2000](https://doi.org/10.1007/978-3-0348-8395-5), *Toeplitz Matrices, Asymptotic Linear Algebra, and Functional Analysis*; [Dales, Aiena, Eschmeier et al. 2003](https://doi.org/10.1017/cbo9780511615429), *Introduction to Banach Algebras, Operators, and Harmonic Analysis*; [Gu, Hendricks & Rutherford 2006](https://doi.org/10.2140/pjm.2006.223.95), *Hyponormality of block Toeplitz operators*; [Widom 1974](https://doi.org/10.1016/0001-8708(74)90072-3), *Asymptotic behavior of block Toeplitz matrices and determinants*


### Multilevel Block-Toeplitz and Block-Circulant Matrices

`PaperLib.Analysis.Toeplitz.BlockToeplitz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Toeplitz/BlockToeplitz.lean) · 51 public theorems · 8 definitions · 1,185 lines

This module extends multivariate Fourier analysis on `MeasureTheory.symmPiBox k` and the theory of multilevel Toeplitz and circulant matrices to matrix-valued symbols `f : (Fin k → ℝ) → Matrix (Fin r) (Fin r) ℂ`. All proofs use standard Lean axioms.

**Main declarations**

- **Matrix-valued Fourier coefficients and trigonometric polynomials (`MeasureTheory`)**: `MeasureTheory.torusMatrixFourierCoeff`, `MeasureTheory.IsMatrixTrigPolyDeg`, and their algebraic, conjugate-transpose, continuity, integrability, and Fourier-expansion API.
- **Multilevel and 1D block-Toeplitz matrices (`Matrix`)**: `Matrix.multilevelBlockToeplitz`, `Matrix.blockToeplitz1D`, `Matrix.multilevelBlockToeplitz_fin_one`, the Kronecker-sum formula `Matrix.multilevelBlockToeplitz_eq_sum_kronecker`, linearity, and conjugate-transpose identity.
- **Quadratic forms, positivity, Loewner monotonicity, and localization (`Matrix`)**: `Matrix.blockTrigPolyVec`, `Matrix.dotProduct_star_multilevelBlockToeplitz_mulVec`, `Matrix.isHermitian_multilevelBlockToeplitz`, `Matrix.posSemidef_multilevelBlockToeplitz`, `Matrix.loewner_le_multilevelBlockToeplitz`, and Serra-Capizzano eigenvalue convex-hull localization (`Matrix.eigenvalues_mem_Icc_multilevelBlockToeplitz` and `Matrix.eigenvalues_mem_Icc_submatrix_multilevelBlockToeplitz`).
- **Multilevel block-circulant matrices and DFT block diagonalization (`Matrix`)**: `Matrix.finBlockDiagonal`, `Matrix.multilevelBlockCirculant`, `Matrix.blockKronUnitaryDFT`, `Matrix.blockKronUnitaryDFT_mem_unitaryGroup`, `Matrix.conjTranspose_blockKronUnitaryDFT_mul_multilevelBlockCirculant_mul_blockKronUnitaryDFT`, `Matrix.isHermitian_multilevelBlockCirculant`, and the sharp rank-difference bound `Matrix.rank_multilevelBlockToeplitz_sub_multilevelBlockCirculant_le`.

**Literature-linked results**

- *theorem, close match* — Establishes Hermiticity, unitary DFT block-diagonalization of multilevel block circulants, and low-rank difference bounds against block Toeplitz matrices. (51 declarations; Widom 1974; Tilli 1998)

**Sources**: [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Widom 1974](https://doi.org/10.1016/0001-8708(74)90072-3), *Asymptotic behavior of block Toeplitz matrices and determinants*; [Widom 1976](https://doi.org/10.1016/0001-8708(76)90113-4), *Asymptotic behavior of block Toeplitz matrices and determinants. II*; [Tilli 1998](https://doi.org/10.1016/s0024-3795(97)00308-x), *Singular values and eigenvalues of non-Hermitian block Toeplitz matrices*


### Vectorial Nehari Theorem via Iterative Parrott Extension

`PaperLib.Analysis.Toeplitz.BlockToeplitz.VectorNehari` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Toeplitz/BlockToeplitz/VectorNehari.lean) · 56 public theorems · 18 definitions · 872 lines

Proves the vectorial Nehari theorem on `lp (fun _ : ℤ ↦ E) 2` over an `RCLike` field `𝕜` via iterative Parrott `2 × 2` block contraction extensions, under standard Lean axioms.

**Main definitions**

- `PaperLib.BlockToeplitz.vecShift`, `PaperLib.BlockToeplitz.posEmbed`, `PaperLib.BlockToeplitz.negEmbed`, `PaperLib.BlockToeplitz.consLpEquiv`: bilateral shift, half-line embeddings, and head–tail isometric splitting on `ℓ²` sequence spaces.
- `PaperLib.BlockToeplitz.IsShiftInvariant`, `PaperLib.BlockToeplitz.toeplitzKernel`, `PaperLib.BlockToeplitz.IsCausalToeplitz`, `PaperLib.BlockToeplitz.IsStrictlyCausalToeplitz`: shift-invariant bounded operators, Toeplitz kernels, and causality conditions.
- `PaperLib.BlockToeplitz.hankelOp`, `PaperLib.BlockToeplitz.shiftedHankelOp`: vectorial Hankel and shifted Hankel operators.

**Main results**

- `PaperLib.BlockToeplitz.adjoint_posEmbed_apply`, `PaperLib.BlockToeplitz.adjoint_negEmbed_apply`: coordinate formulas for half-line embedding adjoints.
- `PaperLib.BlockToeplitz.isShiftInvariant_iff_single`, `PaperLib.BlockToeplitz.isCausalToeplitz_iff_vanish`, `PaperLib.BlockToeplitz.isStrictlyCausalToeplitz_iff_vanish`: atomwise and time-domain vanishing characterizations of shift invariance and causality.
- `PaperLib.BlockToeplitz.hankelOp_single_apply`, `PaperLib.BlockToeplitz.norm_hankelOp_le_norm_sub_of_isCausal`, `PaperLib.BlockToeplitz.norm_shiftedHankelOp_le_norm_sub_of_isStrictlyCausal`: Hankel matrix entries and Nehari lower bounds for causal and strictly causal approximation.
- `PaperLib.BlockToeplitz.vecNehari_exists_causal_approximation`, `PaperLib.BlockToeplitz.vecNehari_exists_causal_approximation_eq`, `PaperLib.BlockToeplitz.vecNehari_exists_strictlyCausal_approximation`, `PaperLib.BlockToeplitz.vecNehari_exists_strictlyCausal_approximation_eq`: existence of optimal causal and strictly causal shift-invariant approximations attaining the Hankel operator norm.

**Sources**: [Nehari 1957](https://doi.org/10.2307/1969670), *On Bounded Bilinear Forms*; [Parrott 1978](https://doi.org/10.1016/0022-1236(78)90060-5), *On a quotient norm and the Sz.-Nagy-Foiaş lifting theorem*; [Page 1970](https://doi.org/10.1090/s0002-9947-1970-0273449-3), *Bounded and Compact Vectorial Hankel Operators*; [Peller 2003](https://doi.org/10.1007/978-0-387-21681-2), *Hankel Operators and Their Applications*; [Sz.-Nagy, Foias, Bercovici & Kérchy 2010](https://doi.org/10.1007/978-1-4419-6094-8), *Harmonic Analysis of Operators on Hilbert Space*; [Böttcher & Silbermann 2006](https://doi.org/10.1007/3-540-32436-4), *Analysis of Toeplitz Operators*


### Riemann Grid Approximation and Multilevel Circulant Matrices

`PaperLib.Analysis.Toeplitz.Circulant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Toeplitz/Circulant.lean) · 11 public theorems · 6 definitions · 783 lines

This module develops uniform Riemann grid averages on `MeasureTheory.posPiBox k` and the theory of multilevel circulant matrices over `ℂ`, including their unitary diagonalization by the multilevel discrete Fourier transform `Matrix.kronUnitaryDFT` and their low-rank difference bound relative to `Matrix.multilevelToeplitz`.

**Main declarations**

- **Riemann grid convergence (`MeasureTheory`)**: `MeasureTheory.torusGridPt`, `MeasureTheory.torusGridPt_def`, `MeasureTheory.torusGridPt_apply`, and `MeasureTheory.tendsto_avg_torusGridPt_posPiBox`.
- **Multilevel circulant matrices and DFT diagonalization (`Matrix`)**: `Matrix.cyclicShift1D`, `Matrix.cyclicShift1D_def`, `Matrix.cyclicShift1D_apply`, `Matrix.kronUnitaryDFT`, `Matrix.kronUnitaryDFT_def`, `Matrix.kronUnitaryDFT_mem_unitaryGroup`, `Matrix.multilevelCirculant`, `Matrix.multilevelCirculant_def`, `Matrix.conjTranspose_kronUnitaryDFT_mul_multilevelCirculant_mul_kronUnitaryDFT`, `Matrix.isHermitian_multilevelCirculant_of_real`, and `Matrix.rank_multilevelToeplitz_sub_multilevelCirculant_le`.

**Literature-linked results**

- *theorem, close match* — Proves explicit spectral diagonalization of multilevel circulants, Riemann sum convergence on grid nodes, and rank bounds for Toeplitz-minus-circulant differences. (11 declarations; Gray 1972; Jain 1978)

**Sources**: [Gray 2005](https://doi.org/10.1561/9781933019680), *Toeplitz and Circulant Matrices: A Review*; [Gray 1972](https://doi.org/10.1109/tit.1972.1054924), *On the asymptotic eigenvalue distribution of Toeplitz matrices*; [Jain 1978](https://doi.org/10.1109/tassp.1978.1163064), *Fast inversion of banded Toeplitz matrices by circular decompositions*


### Asymptotic Matrix-Sequence Distributions, Hermitian Dilations, and Approximating Classes (a.c.s.)

`PaperLib.Analysis.Toeplitz.Distribution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Toeplitz/Distribution.lean) · 48 public theorems · 10 definitions · 1,466 lines

Flags: 1 formalization caveat

This module develops reusable asymptotic spectral/singular-value distribution infrastructure and the Tyrtyshnikov–Garoni–Serra-Capizzano approximating class of sequences (a.c.s.) calculus for matrix-sequences over `ℂ`:

1. **Multi-index filters and symbol integral functionals**:
- `Filter.multiIndexAtTop` (`_def`, `instNeBot`, `tendsto_multiIndexAtTop_iff_min_le`): simultaneous `atTop` filter on `Fin k → ℕ`.
- `MeasureTheory.symbolIntegralFunctional` (`_def`, `_apply`, `_ofReal`, `norm_symbolIntegralFunctional_le`): normalized symbol integral functional `(volume.real D)⁻¹ * ∫ x in D, F (g x)`.
- `MeasureTheory.AreEquidistributed` (`_def`, `_symm`, `_trans`, `comp_abs`): equidistribution / rearrangement equivalence of symbol functions on measurable domains.
2. **Asymptotic singular-value and eigenvalue distributions**:
- `Matrix.HasFunctionalSingularValueDist`, `Matrix.HasSymbolSingularValueDist`, `Matrix.HasFunctionalEigenvalueDist`, `Matrix.HasSymbolEigenvalueDist`, and bridges to `TauCeti`'s `Matrix.singularValueMeasure`, `Matrix.eigenvalueMeasure`, and `Matrix.spectralMeasure` (`Matrix.avg_singularValues_eq_integral_singularValueMeasure`, `Matrix.avg_charpoly_roots_eq_integral_eigenvalueMeasure`, `Matrix.avg_charpoly_roots_eq_sum_eigenvalues₀`, `Matrix.avg_charpoly_roots_eq_integral_spectralMeasure`, `Matrix.hasFunctionalEigenvalueDist_iff_real_test`, `Matrix.HasSymbolEigenvalueDist.of_hermitian_real_test`).
- Equidistribution invariance, Hermitian singular-value reduction, and two-sided unitary invariance (`Matrix.HasSymbolEigenvalueDist.of_areEquidistributed`, `Matrix.HasSymbolSingularValueDist.of_areEquidistributed`, `Matrix.HasSymbolSingularValueDist.of_hermitian_hasSymbolEigenvalueDist`, `Matrix.HasSymbolSingularValueDist.unitary_mul`, `Matrix.HasSymbolSingularValueDist.mul_unitary`).
3. **Hermitian dilation spectrum (`[[0, A], [Aᴴ, 0]]`)**:
- `Matrix.hermitianDilationBlock`, `Matrix.hermitianDilationFin`, Hermiticity, unitary similarity to `diagonal (Sum.elim σ (-σ))`, exact characteristic polynomial (`Matrix.charpoly_hermitianDilationBlock`, `Matrix.charpoly_hermitianDilationFin`), and root-sum identities (`Matrix.sum_roots_hermitianDilationBlock`, `Matrix.sum_roots_hermitianDilationFin`).
4. **Approximating Class of Sequences (a.c.s.)**:
- `Matrix.IsApproxClassOfSeq`, Schatten-1 criterion (`Matrix.isApproxClassOfSeq_of_schattenNorm_one`), dilation stability (`Matrix.isApproxClassOfSeq_hermitianDilationFin`), and the **Fundamental a.c.s. Convergence Theorems** (`Matrix.hasSymbolSingularValueDist_of_isApproxClassOfSeq` and `Matrix.hasSymbolEigenvalueDist_of_isApproxClassOfSeq_hermitian`).

**Main declarations**

- `Filter.multiIndexAtTop`, `Filter.multiIndexAtTop_def`, `Filter.instNeBotMultiIndexAtTop`, `Filter.tendsto_multiIndexAtTop_iff_min_le`.
- `MeasureTheory.symbolIntegralFunctional`, `MeasureTheory.symbolIntegralFunctional_def`, `MeasureTheory.symbolIntegralFunctional_apply`, `MeasureTheory.symbolIntegralFunctional_ofReal`, `MeasureTheory.norm_symbolIntegralFunctional_le`.
- `MeasureTheory.AreEquidistributed`, `MeasureTheory.areEquidistributed_def`, `MeasureTheory.AreEquidistributed.symm`, `MeasureTheory.AreEquidistributed.trans`, `MeasureTheory.AreEquidistributed.comp_abs`.
- `Matrix.HasFunctionalSingularValueDist`, `Matrix.HasSymbolSingularValueDist`, `Matrix.HasFunctionalEigenvalueDist`, `Matrix.HasSymbolEigenvalueDist`, `Matrix.avg_singularValues_eq_integral_singularValueMeasure`, `Matrix.avg_charpoly_roots_eq_integral_eigenvalueMeasure`, `Matrix.avg_charpoly_roots_eq_sum_eigenvalues₀`, `Matrix.avg_charpoly_roots_eq_integral_spectralMeasure`, `Matrix.hasFunctionalEigenvalueDist_iff_real_test`, `Matrix.HasSymbolEigenvalueDist.of_hermitian_real_test`, `Matrix.HasSymbolEigenvalueDist.of_areEquidistributed`, `Matrix.HasSymbolSingularValueDist.of_areEquidistributed`, `Matrix.HasSymbolSingularValueDist.of_hermitian_hasSymbolEigenvalueDist`, `Matrix.HasSymbolSingularValueDist.unitary_mul`, `Matrix.HasSymbolSingularValueDist.mul_unitary`.
- `Matrix.hermitianDilationBlock`, `Matrix.hermitianDilationFin`, `Matrix.isHermitian_hermitianDilationBlock`, `Matrix.isHermitian_hermitianDilationFin`, `Matrix.exists_unitary_conj_hermitianDilationBlock_diagonal`, `Matrix.charpoly_hermitianDilationBlock`, `Matrix.charpoly_hermitianDilationFin`, `Matrix.sum_roots_hermitianDilationBlock`, `Matrix.sum_roots_hermitianDilationFin`.
- `Matrix.IsApproxClassOfSeq`, `Matrix.isApproxClassOfSeq_of_schattenNorm_one`, `Matrix.isApproxClassOfSeq_hermitianDilationFin`, `Matrix.hasSymbolSingularValueDist_of_isApproxClassOfSeq`, `Matrix.hasSymbolEigenvalueDist_of_isApproxClassOfSeq_hermitian`.

**Literature-linked results**

- *theorem, close match* — Proves Tyrtyshnikov's distribution transfer theorems along approximating classes of sequences for Hermitian eigenvalues and general singular values. (48 declarations; Tyrtyshnikov 1996; Tilli 1998)

**Sources**: [Böttcher & Grudsky 2000](https://doi.org/10.1007/978-3-0348-8395-5), *Toeplitz Matrices, Asymptotic Linear Algebra, and Functional Analysis*; [Tyrtyshnikov 1996](https://doi.org/10.1016/0024-3795(94)00025-5), *A unifying approach to some old and new theorems on distribution and clustering*; [Tilli 1998](https://doi.org/10.1080/03081089808818584), *A note on the spectral distribution of toeplitz matrices*


### Spectral Clustering, Essential Range, and Spectral Attraction

`PaperLib.Analysis.Toeplitz.EssentialRange` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Toeplitz/EssentialRange.lean) · 28 public theorems · 7 definitions · 1,085 lines

This module develops the asymptotic spectral localization theory for complex matrix sequences and matrix-valued symbols:

- strong and weak eigenvalue clustering at subsets of `ℂ`,
- the essential range of complex-valued and matrix-valued measurable functions,
- the Golinskii--Serra-Capizzano weak-clustering theorem at the essential range of a measurable matrix-valued symbol, and
- strong spectral attraction with infinite order at every point of the essential range.

**Main declarations**

- `Matrix.eigenvalueCountIn`, `Matrix.IsStronglyClustered`, `Matrix.IsWeaklyClustered`, `Matrix.IsStronglyClustered.isWeaklyClustered`: eigenvalue counting and strong/weak clustering at a set `S : Set ℂ`.
- `MeasureTheory.complexEssentialRange`, `MeasureTheory.isClosed_complexEssentialRange`, `MeasureTheory.ae_mem_complexEssentialRange`, `MeasureTheory.complexEssentialRange_eq_closure_image`, `MeasureTheory.complexEssentialRange_symmPiBox_eq_closure_image`: essential range of a complex-valued function.
- `MeasureTheory.matrixEssentialRange`, `MeasureTheory.isClosed_matrixEssentialRange`, `MeasureTheory.ae_mem_matrixEssentialRange`, `MeasureTheory.matrixEssentialRange_eq_iUnion_eigenvalues₀`, `MeasureTheory.matrixEssentialRange_eq_iUnion_closure_image`, `MeasureTheory.matrixEssentialRange_symmPiBox_eq_iUnion_closure_image`: essential range of a matrix-valued symbol.
- `Matrix.continuous_sum_charpoly_roots_map`: continuity of `A ↦ (A.charpoly.roots.map φ).sum` for any continuous function `φ` on `ℂ`.
- `Matrix.HasMatrixSymbolEigenvalueDist.isWeaklyClustered_matrixEssentialRange`: weak clustering of `{A_n}_n` at the essential range of a measurable symbol `f` whenever `{A_n}_n ~_λ f`.
- `Matrix.sortedEigenvalueDist`, `Matrix.StronglyAttracts`, `Matrix.stronglyAttracts_iff_eventually_card_ball`, and `Matrix.HasMatrixSymbolEigenvalueDist.stronglyAttracts_of_mem_matrixEssentialRange`: strong spectral attraction with infinite order at every point of the essential range.

**Literature-linked results**

- *theorem, close match* — Characterizes spectral clustering via neighborhood eigenvalue counts and establishes spectral attraction at essential ranges under asymptotic distribution. (28 declarations; Tyrtyshnikov 1996; Parter 1986)

**Sources**: [Böttcher & Grudsky 2005](https://doi.org/10.1137/1.9780898717853), *Spectral Properties of Banded Toeplitz Matrices*; [Tyrtyshnikov 1996](https://doi.org/10.1016/0024-3795(94)00025-5), *A unifying approach to some old and new theorems on distribution and clustering*; [Reichel & Trefethen 1992](https://doi.org/10.1016/0024-3795(92)90374-j), *Eigenvalues and pseudo-eigenvalues of Toeplitz matrices*; [Parter 1986](https://doi.org/10.1016/0024-3795(86)90280-6), *On the distribution of the singular values of Toeplitz matrices*


### Exponential-Decay Toeplitz Matrices, Band Truncation, and Spectral Positivity

`PaperLib.Analysis.Toeplitz.ExponentialDecay` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Toeplitz/ExponentialDecay.lean) · 43 public theorems · 2 definitions · 1,424 lines

Flags: 1 formalization caveat

This module develops spectral, Frobenius truncation, and Fourier-Dirichlet positivity theory for real symmetric Toeplitz matrices and band truncations with exponential or stretched-exponential off-diagonal decay under standard Lean axioms:

- **Band truncation (`Matrix.bandTrunc`)**: preserves Toeplitz, symmetry, Hermiticity, and `(2(J - 1) + 1)`-bandedness (`1 ≤ J`), with exact squared Frobenius tail identities `Matrix.sum_sq_sub_bandTrunc` and `Matrix.sum_sq_toeplitz_sub_bandTrunc`.
- **Stretched-exponential tail sums (`1 ≤ ν`)**: elementary mean-value and geometric-series tail bounds (`Matrix.sum_exp_neg_mul_rpow_le`), yielding explicit Frobenius truncation error bounds `Matrix.sum_sq_toeplitz_sub_bandTrunc_le_of_exp_decay` and logarithmic bandwidth thresholds.
- **L2 operator-norm bounds via symmetric row sums**: `Matrix.abs_dotProduct_mulVec_le_max_rowAbsSum` and `Matrix.isSymm_l2_opNorm_le_rowAbsSum` yield `‖T‖ ≤ 1 + 2 * c ^ (-ν) * ℓ` for symmetric Toeplitz matrices with stretched-exponential decay and their band truncations.
- **Fourier-Dirichlet positivity and `PosDef`**: exact `(0, 2π)` trigonometric symbol integral identity `Matrix.dotProduct_bandTrunc_toeplitz_eq_integral`, uniform positive lower bound `Matrix.expDecaySymbLower > 1 / 10` on truncated Fourier symbols (`Matrix.expDecaySymbLower_le_trig_sum`), and positive definiteness (`Matrix.posDef_bandTrunc_toeplitz_of_exp_decay`, `Matrix.posDef_toeplitz_of_exp_decay`, and stretched-exponential distance-kernel corollaries).
- **Non-vacuity and sharpness witnesses**: an `N = 5` exponential-decay Toeplitz matrix failing row diagonal dominance yet remaining positive definite across all band truncations, and an `N = 12` exponential-decay Toeplitz matrix with `1 + c ^ (-ν) * ℓ < ‖T‖ ≤ 1 + 2 * c ^ (-ν) * ℓ`.

**Main declarations**

- `Matrix.bandTrunc`, `Matrix.bandTrunc_def`, `Matrix.bandTrunc_apply`, `Matrix.sum_sq_sub_bandTrunc`, `Matrix.sum_sq_toeplitz_sub_bandTrunc`.
- `Matrix.rpow_sub_rpow_ge_sub`, `Matrix.sum_exp_neg_mul_rpow_le`, `Matrix.sum_sq_toeplitz_sub_bandTrunc_le_of_exp_decay`, `Matrix.sum_sq_toeplitz_sub_bandTrunc_le_sq_of_threshold`.
- `Matrix.abs_dotProduct_mulVec_le_max_rowAbsSum`, `Matrix.isSymm_l2_opNorm_le_rowAbsSum`, `Matrix.l2_opNorm_toeplitz_le_of_exp_decay`, `Matrix.l2_opNorm_bandTrunc_toeplitz_le_of_exp_decay`.
- `Matrix.expDecaySymbLower`, `Matrix.expDecaySymbLower_pos`, `Matrix.expDecaySymbLower_le_trig_sum`, `Matrix.dotProduct_bandTrunc_toeplitz_eq_integral`, `Matrix.posDef_bandTrunc_toeplitz_of_exp_decay`, `Matrix.posSemidef_bandTrunc_toeplitz_of_exp_decay`, `Matrix.posDef_toeplitz_of_exp_decay`, `Matrix.posDef_bandTrunc_exp_kernel`, `Matrix.posDef_bandTrunc_norm_kernel`.
- `Matrix.expDecay_not_rowDiagDominant_yet_posDef_witness`, `Matrix.expDecay_l2_opNorm_gt_one_add_single_scale_witness`.

**Literature-linked results**

- *theorem, close match* — Proves Frobenius and operator-norm decay bounds for band truncations of exponential-decay Toeplitz symbols and constructs positivity separation witnesses. (43 declarations; Gröchenig & Klotz 2010; Sun 2005)

**Sources**: [Böttcher & Grudsky 2005](https://doi.org/10.1137/1.9780898717853), *Spectral Properties of Banded Toeplitz Matrices*; [Gröchenig & Klotz 2010](https://doi.org/10.1007/s00365-010-9101-z), *Noncommutative Approximation: Inverse-Closed Subalgebras and Off-Diagonal Decay of Matrices*; [Sun 2005](https://doi.org/10.1016/j.crma.2005.03.002), *Wiener's lemma for infinite matrices with polynomial off-diagonal decay*


### Schwarz–Herglotz Evaluation on Nonvanishing Polynomials and Fejér–Riesz Factorization

`PaperLib.Analysis.Toeplitz.FejerRiesz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Toeplitz/FejerRiesz.lean) · 12 public theorems · 3 definitions · 749 lines

Outer-function evaluation for polynomials without roots in the closed unit disc $\overline{\mathbb{D}} = \{z \in \mathbb{C} : |z| \le 1\}$, identification of their Szegő Taylor coefficients with polynomial coefficients, and the complex Fejér–Riesz outer polynomial factorization for strictly positive Hermitian trigonometric polynomials on $[0, 1]$.

**Main definitions**

- `PaperLib.Complex.hermitianTrigPoly`: real-valued Hermitian trigonometric polynomial on $[0, 1]$.

**Main results**

- `PaperLib.Complex.isSzegoWeight_norm_eval_sq_of_ne_zero_closedBall`: any polynomial nonvanishing on $\overline{\mathbb{D}}$ induces a Szegő weight $t \mapsto |P(e^{2\pi i t})|^2$ with integrable reciprocal on $[0, 1]$.
- `PaperLib.Complex.szegoOuter_norm_eval_sq_of_ne_zero_closedBall` and `PaperLib.Complex.invSzegoOuter_norm_eval_sq_of_ne_zero_closedBall`: Schwarz–Herglotz evaluation on $\mathbb{D}$ for polynomials nonvanishing on $\overline{\mathbb{D}}$.
- `PaperLib.Complex.szegoOuter_norm_eval_sq_eq_self`, `PaperLib.Complex.invSzegoOuter_norm_eval_sq_eq_inv`, and `PaperLib.Complex.szegoCoeff_norm_eval_sq_eq_coeff`: exact outer-function and Taylor-coefficient recovery when $P(0) > 0$.
- `PaperLib.Complex.existsUnique_fejerRiesz_poly_of_pos`, `PaperLib.Complex.szegoOuter_eq_fejerRiesz_poly`, `PaperLib.Complex.szegoCoeff_eq_fejerRiesz_poly_coeff`, and `PaperLib.Complex.szegoCoeff_eq_zero_of_fejerRiesz_poly_of_gt`: complex Fejér–Riesz outer polynomial factorization and exact Szegő outer / Taylor-coefficient identification.

**Literature-linked results**

- *theorem, exact match* — Schwarz-Herglotz outer-function recovery for polynomials nonvanishing on the closed unit disc and unique outer Fejér-Riesz factorization of positive Hermitian trigonometric polynomials. (12 declarations; Fejér 1916; Baxter 1961)

**Sources**: [Simon 2005](https://doi.org/10.1090/coll/054.2), *Orthogonal Polynomials on the Unit Circle*; [Grenander & Szego 1958](https://doi.org/10.1525/9780520355408), *Toeplitz Forms and Their Applications*; [Fejér 1916](https://doi.org/10.1515/crll.1916.146.53), *Über trigonometrische Polynome*; [Baxter 1961](https://doi.org/10.1016/0022-247x(61)90033-6), *Polynomials defined by a difference system*


### Row-Circulant Matrix Algebras, DFT Diagonalization, and Γ-Dilation

`PaperLib.Analysis.Toeplitz.GammaCirculant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Toeplitz/GammaCirculant.lean) · 28 public theorems · 5 definitions · 514 lines

This module develops the theory of `n × n` row-circulant matrix algebras, simultaneous unitary discrete Fourier transform (DFT) diagonalization, and the `Γ`-dilation embedding into `n^2 × n^2` row-circulant matrices under `namespace PaperLib.Matrix`:

1. **Row-circulant subalgebra and inverse-closedness**:
- `PaperLib.Matrix.circulantSubalgebra`: the commutative unital subalgebra of `n × n` row-circulant matrices over a commutative ring `R`, shift-invariance and cyclic-shift commutativity characterizations, and inverse-closedness (`PaperLib.Matrix.isUnit_inv_mem_circulantSubalgebra`, `PaperLib.Matrix.inv_mem_circulantSubalgebra`).
2. **DFT eigenvalues, unitary DFT matrix, and simultaneous diagonalization**:
- `PaperLib.Matrix.circulantEigenvalues` and `PaperLib.Matrix.dftUnitary`: the unitary DFT matrix `(unitaryDFT1D n)ᴴ`, simultaneous diagonalization `PaperLib.Matrix.dftUnitary_conjTranspose_mul_rowCirculant_mul`, spectral reconstruction `PaperLib.Matrix.rowCirculant_eq_dftUnitary_mul_diagonal_mul_conjTranspose`, and explicit `n = 2, 3` eigenvalue formulas.
3. **Γ-dilation, Hilbert–Schmidt adjoint, and 2×2 block decomposition**:
- `PaperLib.Matrix.gammaCirculant` and `PaperLib.Matrix.gammaCirculantEquiv`: the `Γ`-dilation linear equivalence from `n × n` matrices onto `n^2 × n^2` row-circulant matrices, its Hilbert–Schmidt adjoint `PaperLib.Matrix.trace_conjTranspose_gammaCirculant_mul`, and the `n = 2` block decomposition into `2 × 2` Toeplitz blocks `Ψ₁₁` and `Ψ₂₂`.

**Main definitions**

- `PaperLib.Matrix.circulantSubalgebra`: the commutative unital subalgebra of `n × n` row-circulant matrices over a commutative ring `R`.
- `PaperLib.Matrix.circulantEigenvalues`: the `k`-th DFT eigenvalue of `rowCirculant a`.
- `PaperLib.Matrix.dftUnitary`: the `n × n` unitary DFT matrix `(Matrix.unitaryDFT1D n)ᴴ`.
- `PaperLib.Matrix.gammaCirculant`: the `Γ`-dilation linear map `n × n` matrices to `n^2 × n^2` row-circulant matrices via row-major flattening.
- `PaperLib.Matrix.gammaCirculantEquiv`: the `Γ`-dilation linear equivalence onto `PaperLib.Matrix.circulantSubalgebra R (n * n)`.

**Main results**

- `PaperLib.Matrix.mem_circulantSubalgebra_iff_shift`, `PaperLib.Matrix.mem_circulantSubalgebra_iff_commute_shift`: shift-invariance and cyclic-shift commutativity characterizations of row-circulant matrices.
- `PaperLib.Matrix.isUnit_inv_mem_circulantSubalgebra`, `PaperLib.Matrix.inv_mem_circulantSubalgebra`: inverse-closedness of `circulantSubalgebra`.
- `PaperLib.Matrix.dftUnitary_conjTranspose_mul_rowCirculant_mul`, `PaperLib.Matrix.rowCirculant_eq_dftUnitary_mul_diagonal_mul_conjTranspose`: simultaneous unitary DFT diagonalization and spectral reconstruction of complex row-circulant matrices.
- `PaperLib.Matrix.circulantEigenvalues_finTwo`, `PaperLib.Matrix.circulantEigenvalues_finThree`, `PaperLib.Matrix.circulantEigenvalues_finThree_explicit`: explicit `n = 2, 3` formulas.
- `PaperLib.Matrix.trace_conjTranspose_gammaCirculant_mul`: Hilbert–Schmidt adjoint of `gammaCirculant`.
- `PaperLib.Matrix.gammaCirculant_finTwo_eq_fromBlocks`: `2 × 2` block-circulant decomposition of `gammaCirculant 2 A`.

**Literature-linked results**

- *theorem, close match* — Proves shift invariance and inverse-closedness of row-circulant subalgebras, simultaneous unitary DFT diagonalization, and the Hilbert-Schmidt adjoint and 2x2 block decomposition of the Gamma-dilation map. (28 declarations; Gray 2005; Böttcher & Silbermann 2006)

**Sources**: [Gray 2005](https://doi.org/10.1561/9781933019680), *Toeplitz and Circulant Matrices: A Review*; [Böttcher & Silbermann 2006](https://doi.org/10.1007/3-540-32436-4), *Analysis of Toeplitz Operators*


### Toeplitz, Hankel, and Weighted Shift Operator Interoperability Bridge

`PaperLib.Analysis.Toeplitz.HardyInterop.ToeplitzHankelBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Toeplitz/HardyInterop/ToeplitzHankelBridge.lean) · 49 public theorems · 8 definitions · 778 lines

Transports `TauCeti`'s Toeplitz and Hankel operators on `TauCeti.HardySpace` across the unitary isomorphism `ComplexAnalysis.DiskSpaceInterop.tauCetiHardyEquiv` to the constant-weight `Complex.WeightedHardySpace (fun _ : ℕ ↦ (1 : ℝ))`, and proves their core algebraic, multiplier-theoretic, shift-commutant, and Fredholm-spectral bridges under standard Lean axioms:

1. **Unitary Transport (`weightedHardyToeplitz`, `weightedHardyHankel`)**: defines the conjugated Toeplitz operator $T_\varphi^{\mathrm{WH}} = U \circ T_\varphi \circ U^{-1}$ and Hankel operator $H_\varphi^{\mathrm{WH}} = U \circ J \circ H_\varphi \circ U^{-1}$ on `Complex.WeightedHardySpace (fun _ ↦ 1)`, preserving operator norms, adjoints, matrix entries in the monomial basis, and the Hankel-product defect identity.
2. **Unilateral Shift Bridge**: proves that the constant-weight shift `shiftCLM` on `Complex.WeightedHardySpace (fun _ ↦ 1)` is unitarily conjugated to the unilateral Toeplitz shift `TauCeti.toeplitz (fourierLp 1 ∞ 1)` (`S = T_z`), that `S` is an isometry (`S^* S = 1`), and that the rank-one self-commutator `[S^*, S] = 1 - S S^*` projects onto constants.
3. **Analytic Toeplitz–Multiplier Identification (`analyticToeplitz_eq_hardyMultiplier`)**: identifies every bounded holomorphic disk multiplier `ψ ∈ H^\infty(𝔻)` with a unique symbol `a ∈ TauCeti.hardyMultiplierAlgebra` whose Toeplitz operator satisfies `‖T_a‖ = ‖a‖_∞ = sup_{z ∈ 𝔻} |ψ(z)|` and acts pointwise on `WeightedHardySpace (fun _ ↦ 1)` by `(T_a^{\mathrm{WH}} f)(z) = ψ(z) f(z)`.
4. **Brown–Halmos Commutant & Hankel-Product Coupling (`brownHalmos_commutant_hankelProduct_identity`)**: transports the fundamental algebraic coupling `T_{a b} - T_a T_b = H_{ā}^* H_b`, the Brown–Halmos Toeplitz characterization `S^* T S = T`, and the analytic commutant characterization `T S = S T ↔ ∃! a ∈ H^\infty, T = T_a` to `WeightedHardySpace (fun _ ↦ 1)`.
5. **Coburn's Alternative & Fredholm Index–Invertibility Bridge (`coburnAlternative_fredholmIndex_shift_bridge`)**: transports Coburn's alternative (`ker T_a = {0}` or `ker T_a^* = {0}` for `a ≠ 0`), deduces that every Fredholm Toeplitz operator of index `0` is invertible on `WeightedHardySpace (fun _ ↦ 1)`, and provides concrete non-vacuity witnesses (`T_1 = 1` invertible; unilateral shift `T_z` injective with `1 ∈ ker T_z^* \ {0}`).

**Public declarations** (extracted from source; the module docstring lists none)

`UnitWeightedHardy`, `CircleLInfty`, `hasBoundedShift_unitWeight`, `toTauCetiHardy`, `conjToWeightedHardy`, `conjToWeightedHardy_def`, `conjToWeightedHardy_apply`, `conjToWeightedHardy_id`, `conjToWeightedHardy_one`, `conjToWeightedHardy_zero`, `conjToWeightedHardy_add`, `conjToWeightedHardy_sub`, `conjToWeightedHardy_smul`, `conjToWeightedHardy_comp`, `conjToWeightedHardy_pow`, `norm_conjToWeightedHardy`, `adjoint_conjToWeightedHardy`, `conjToWeightedHardy_injective`, `conjToWeightedHardy_surjective`, `conjToWeightedHardy_eq_iff`, `commute_conjToWeightedHardy_iff`, `weightedHardyToeplitz`, `weightedHardyToeplitz_def`, `weightedHardyHankel`, `weightedHardyHankel_def`, `weightedHardyToeplitz_apply`, `weightedHardyHankel_apply`, `norm_weightedHardyToeplitz`, `norm_weightedHardyHankel_le`, `weightedHardyToeplitz_const`, `weightedHardyHankel_const`, `adjoint_weightedHardyToeplitz`, `inner_monomial_weightedHardyToeplitz_monomial`, `inner_monomial_weightedHardyHankel_monomial`, `weightedHardyHankel_eq_zero_iff`, `weightedHardyToeplitz_comp_sub_weightedHardyToeplitz`, `unitWeightedShift`, `unitWeightedShift_def`, `unitWeightedShift_eq_weightedHardyToeplitz_fourierLp_one`, `unitWeightedShift_pow_eq_weightedHardyToeplitz` …

**Literature-linked results**

- *theorem, close match* — Transports Toeplitz and Hankel identities across Hardy equivalences and verifies Coburn's alternative and Fredholm index formulas. (49 declarations; Cowen 1988; Abrahamse 1976; Foias, Tannenbaum & Zames 1988)

**Sources**: [Upmeier 1995](https://doi.org/10.1007/978-3-0348-9246-9), *Toeplitz Operators and Index Theory in Several Complex Variables*; [Cowen 1988](https://doi.org/10.1090/s0002-9939-1988-0947663-4), *Hyponormality of Toeplitz operators*; [Farenick & Lee 1996](https://doi.org/10.1090/s0002-9947-96-01683-2), *Hyponormality and spectra of Toeplitz operators*; [Abrahamse 1976](https://doi.org/10.1215/s0012-7094-76-04348-9), *Subnormal Toeplitz operators and functions of bounded type*; [Foias, Tannenbaum & Zames 1988](https://doi.org/10.1137/0519072), *Some Explicit Formulae for the Singular Values of Certain Hankel Operators with Factorizable Symbol*


### Semi-Infinite Toeplitz Matrices and Banded Symbol Polynomials

`PaperLib.Analysis.Toeplitz.Infinite` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Toeplitz/Infinite.lean) · 36 public theorems · 2 definitions · 435 lines

Universe-polymorphic infrastructure for semi-infinite Toeplitz matrices `Matrix.toeplitzInf t` (`T_{i,j} = t_{i - j}`) over arbitrary carrier types `R : Type*` and shifted symbol polynomials `Matrix.bandSymbolPoly p q t = ∑ k ∈ [-q, p], C (t k) * X ^ (k + q).toNat` over arbitrary semirings, proved under standard Lean axioms.

**Main declarations**

- `Matrix.toeplitzInf`, `Matrix.toeplitzInf_def`, `Matrix.toeplitzInf_apply`, `Matrix.toeplitzInf_zero`, `Matrix.toeplitzInf_add`, `Matrix.toeplitzInf_neg`, `Matrix.toeplitzInf_sub`, `Matrix.toeplitzInf_smul`, `Matrix.toeplitzInf_injective`, `Matrix.toeplitzInf_transpose`.
- `Matrix.leadingPrincipal_toeplitzInf`, `Matrix.leadingPrincipal_toeplitzInf_transpose`, `Matrix.isToeplitz_leadingPrincipal_toeplitzInf`, `Matrix.IsInfBanded.isInfRowBounded`, `Matrix.IsInfBanded.isInfColBounded`, `Matrix.IsInfBanded.isBanded_leadingPrincipal`, `Matrix.isInfBanded_toeplitzInf_iff`, `Matrix.isInfRowBounded_toeplitzInf_of_isInfBanded`, `Matrix.isInfColBounded_toeplitzInf_of_isInfBanded`.
- `Matrix.bandSymbolPoly`, `Matrix.bandSymbolPoly_def`, `Matrix.coeff_bandSymbolPoly`, `Matrix.bandSymbolPoly_natDegree_le`, `Matrix.bandSymbolPoly_coeff_zero`, `Matrix.bandSymbolPoly_zero`, `Matrix.bandSymbolPoly_add`, `Matrix.bandSymbolPoly_smul`, `Matrix.bandSymbolPoly_neg`, `Matrix.bandSymbolPoly_sub`, `Matrix.bandSymbolPoly_eq_iff`, `Matrix.bandSymbolPoly_mul_X_pow`, `Matrix.eval_bandSymbolPoly`, `Matrix.eval_bandSymbolPoly_eq_sum_range`, `Matrix.eval_bandSymbolPoly_mul_pow`, `Matrix.eval_bandSymbolPoly_eq_sum_zpow_mul_pow`, `Matrix.eval_bandSymbolPoly_mul_inv_pow`.
- `Matrix.witness_toeplitzInf_tridiag`, `Matrix.witness_not_isInfBanded_toeplitzInf`.

**Literature-linked results**

- *theorem, close match* — Establishes algebraic entry identities, shift compatibility, bandedness witnesses, and non-banded semi-infinite counterexamples. (36 declarations; Böttcher & Grudsky 2000; Nakazi & Takahashi 1993)

**Sources**: [Böttcher & Grudsky 2005](https://doi.org/10.1137/1.9780898717853), *Spectral Properties of Banded Toeplitz Matrices*; [Böttcher & Grudsky 2000](https://doi.org/10.1007/978-3-0348-8395-5), *Toeplitz Matrices, Asymptotic Linear Algebra, and Functional Analysis*; [Beam & Warming 1993](https://doi.org/10.1137/0914059), *The Asymptotic Spectra of Banded Toeplitz and Quasi-Toeplitz Matrices*; [Nakazi & Takahashi 1993](https://doi.org/10.1090/s0002-9947-1993-1162103-7), *Hyponormal Toeplitz operators and extremal problems of Hardy spaces*


### Doubly Infinite Matrix Algebra, Triangularity, and Decay Classes

`PaperLib.Analysis.Toeplitz.InfiniteMatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Toeplitz/InfiniteMatrix.lean) · 70 public theorems · 17 definitions · 822 lines

This module develops doubly infinite matrix algebra on `ℤ × ℤ`, entrywise and cut-respecting block triangularity predicates, finite lower-triangular products `ltMul`, general `tsum` products `zMul`, canonical matrix generators (`idMat`, `shiftMat`, `shiftPowMat`, `diagMat`, `psiMat`, `psiInvMat`, `bidiagMat`), exponential-decay and polynomial-growth classes (`HasExpDecay`, `HasPolyGrowth`), associativity and closure theorems, and a rate-sharpness counterexample.

**Main declarations**

- `PaperLib.Widom.IsLowerTriangularZ`, `PaperLib.Widom.IsUpperTriangularZ`, `PaperLib.Widom.IsBlockLowerAt`, `PaperLib.Widom.IsBlockUpperAt`: entrywise and cut-respecting block triangularity predicates on `ℤ → ℤ → R`.
- `PaperLib.Widom.ltMul`, `PaperLib.Widom.zMul`: finite lower-triangular product and doubly infinite `tsum` matrix product, with associativity and unitality.
- `PaperLib.Widom.idMat`, `PaperLib.Widom.shiftMat`, `PaperLib.Widom.shiftPowMat`, `PaperLib.Widom.diagMat`, `PaperLib.Widom.psiMat`, `PaperLib.Widom.psiInvMat`, `PaperLib.Widom.bidiagMat`, `PaperLib.Widom.midIdx`, `PaperLib.Widom.block22`: canonical generators, finite principal submatrix extraction, and exact algebraic identities (`ltMul_psi_psiInv`, `ltMul_psiInv_psi`, `zMul_shiftPowMat_right`, `zMul_shiftPowMat_left`, `zMul_diagMat_left`, `zMul_diagMat_right`, `bidiagMat_eq_add`).
- `PaperLib.Widom.HasExpDecay`, `PaperLib.Widom.HasPolyGrowth`, `PaperLib.Widom.summable_int_geom`, `PaperLib.Widom.HasExpDecay.zMul_of_lt`, `PaperLib.Widom.exists_expDecay_selfMul_not_same_rate`: exponential-decay closure under strictly looser decay rate, absolute convergence against polynomial-growth matrices, and rate sharpness counterexample.

**Sources**: [Widom 1974](https://doi.org/10.1016/0001-8708(74)90072-3), *Asymptotic behavior of block Toeplitz matrices and determinants*; [Widom 1976](https://doi.org/10.1016/0001-8708(76)90113-4), *Asymptotic behavior of block Toeplitz matrices and determinants. II*; [Böttcher & Silbermann 1990](https://doi.org/10.1007/978-3-662-02652-6), *Analysis of Toeplitz Operators*; [Nikolski 2019](https://doi.org/10.1017/9781108182577), *Toeplitz Matrices and Operators*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*


### Continuous Loop Winding Numbers and $\mathrm{GL}_k(\mathbb{C})$ Loop Homotopy

`PaperLib.Analysis.Toeplitz.LoopWinding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Toeplitz/LoopWinding.lean) · 20 public theorems · 6 definitions · 1,145 lines

This module develops the topological winding-number API for continuous nowhere-vanishing scalar loops on `UnitAddCircle` (`ℝ / ℤ`) together with homotopy classification of continuous scalar and invertible matrix loops `C(UnitAddCircle, Matrix (Fin k) (Fin k) ℂ)`:

- **Continuous argument lift and winding number on `UnitAddCircle`**: `Toeplitz.unitCircleDirPath` and `Toeplitz.unitCircleWinding` assign an integer winding number to every nowhere-vanishing continuous function `φ : C(UnitAddCircle, ℂ)` via the degree of its unit-circle direction loop, uniquely characterized by continuous real argument lifts on `[0, 1]` (`Toeplitz.exists_argLift_unitCircle`, `Toeplitz.unitCircleWinding_eq_of_argLift`).
- **Algebraic, homotopy, contour-integral, and Laurent-quadratic formulas**: Additivity under pointwise multiplication and finite products, negation under inversion, conjugation, and argument reversal, invariance under nonzero scalar multiplication and free nowhere-vanishing homotopies (`Toeplitz.unitCircleWinding_eq_of_homotopy`), agreement with the analytic contour winding number (`Toeplitz.unitCircleWinding_eq_contour_windingNumber`), and the root-counting winding formula for quadratic Laurent polynomials on `|z| = R` (`Toeplitz.unitCircleWinding_laurentQuad`).
- **Scalar and $\mathrm{GL}_k(\mathbb{C})$ loop homotopy reduction**: Every nowhere-vanishing scalar loop `φ` is homotopic through nowhere-vanishing loops to the Fourier monomial `fourier (unitCircleWinding φ hφ)` (`Toeplitz.exists_homotopy_fourier_of_unitCircleWinding`), and every continuous invertible matrix loop `f : C(UnitAddCircle, Matrix (Fin k) (Fin k) ℂ)` (`0 < k`) is homotopic inside $\mathrm{GL}_k(\mathbb{C})$ to `diag(1, …, 1, fourier w)` where `w` is the winding number of `t ↦ (f t).det` (`Toeplitz.exists_gl_homotopy_diagonal_fourier`, `Toeplitz.exists_gl_homotopy_diagonal_det`).

**Main declarations**

- `Toeplitz.unitCircleDirPath`, `Toeplitz.coe_unitCircleDirPath_apply`, `Toeplitz.unitCircleWinding`, `Toeplitz.unitCircleWinding_def`.
- `Toeplitz.exists_argLift_unitCircle`, `Toeplitz.unitCircleWinding_eq_of_argLift`, `Toeplitz.unitCircleWinding_congr`, `Toeplitz.unitCircleWinding_const`, `Toeplitz.unitCircleWinding_fourier`, `Toeplitz.unitCircleWinding_mul`, `Toeplitz.unitCircleWinding_prod`, `Toeplitz.unitCircleWinding_inv`, `Toeplitz.unitCircleWinding_conj`, `Toeplitz.unitCircleWinding_comp_neg`, `Toeplitz.unitCircleWinding_smul`.
- `Toeplitz.unitCircleWinding_eq_of_homotopy`, `Toeplitz.unitCircleWinding_eq_contour_windingNumber`, `Toeplitz.unitCircleWinding_mul_fourier_one_sub`, `Toeplitz.unitCircleWinding_laurentQuad`.
- `Toeplitz.exists_homotopy_fourier_of_unitCircleWinding`, `Toeplitz.exists_gl_homotopy_diagonal_fourier`, `Toeplitz.exists_gl_homotopy_diagonal_det`.

**Literature-linked results**

- *theorem, close match* — Proves homotopy invariance, product additivity, and existence of continuous GL_k(C) homotopies to diagonal Fourier loops preserving determinant winding. (20 declarations; Böttcher & Grudsky 2000; Basor & Morrison 1994)

**Sources**: [Upmeier 1995](https://doi.org/10.1007/978-3-0348-9246-9), *Toeplitz Operators and Index Theory in Several Complex Variables*; [Böttcher & Grudsky 2000](https://doi.org/10.1007/978-3-0348-8395-5), *Toeplitz Matrices, Asymptotic Linear Algebra, and Functional Analysis*; [Rudin 1990](https://doi.org/10.1002/9781118165621), *Fourier Analysis on Groups*; [Basor & Morrison 1994](https://doi.org/10.1016/0024-3795(94)90187-2), *The Fisher-Hartwig conjecture and Toeplitz eigenvalues*


### Multilevel Kronecker Products, Anti-Identities, and Multilevel Toeplitz Matrices

`PaperLib.Analysis.Toeplitz.Matrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Toeplitz/Matrix.lean) · 36 public theorems · 7 definitions · 676 lines

This module develops multilevel index flattening, multilevel Kronecker products of matrices, shift and anti-identity (exchange) matrices, and multilevel Toeplitz matrices over `ℂ` and `ℝ`, including their Kronecker tensor factorization, real symmetrization, and Schatten-1 (trace-norm) $L^1$ bound.

**Main declarations**

- **Multilevel indexing and Kronecker products (`Matrix`)**: `Matrix.multiIdxEquivFin`, `Matrix.multiIdxEquivFin_rev`, `Matrix.kronProd`, `Matrix.kronProd_def`, `Matrix.kronProd_apply_multiIdxEquivFin`, `Matrix.kronProd_mul`, `Matrix.kronProd_one`, `Matrix.kronProd_transpose`, `Matrix.kronProd_conjTranspose`, `Matrix.kronProd_fin_one`, and `Matrix.kronProd_fin_two`.
- **Shift and anti-identity matrices (`Matrix`)**: `Matrix.shiftMatrix`, `Matrix.shiftMatrix_def`, `Matrix.shiftMatrix_apply`, `Matrix.shiftMatrix_zero`, `Matrix.antiIdentity`, `Matrix.antiIdentity_def`, `Matrix.antiIdentity_apply`, `Matrix.antiIdentity_transpose`, `Matrix.antiIdentity_mul_self`, `Matrix.antiIdentity_mem_orthogonalGroup`, `Matrix.antiIdentity_complex_mem_unitaryGroup`, and `Matrix.kronProd_antiIdentity`.
- **Multilevel Toeplitz and symmetrized Toeplitz matrices (`Matrix`)**: `Matrix.multilevelToeplitz`, `Matrix.multilevelToeplitz_def`, `Matrix.multilevelToeplitz_apply_multiIdxEquivFin`, `Matrix.toeplitz1D`, `Matrix.toeplitz1D_def`, `Matrix.toeplitz1D_apply`, `Matrix.multilevelToeplitz_eq_sum_shift`, `Matrix.multilevelToeplitz_kronProd`, `Matrix.multilevelToeplitz_zero`, `Matrix.multilevelToeplitz_add`, `Matrix.multilevelToeplitz_smul`, `Matrix.multilevelToeplitz_sub`, `Matrix.isHermitian_multilevelToeplitz_of_real`, `Matrix.realSymmetrizedToeplitz`, `Matrix.realSymmetrizedToeplitz_def`, `Matrix.isSymm_realSymmetrizedToeplitz`, `Matrix.map_ofReal_realSymmetrizedToeplitz`, `Matrix.isHermitian_antiIdentity_mul_multilevelToeplitz`, and `Matrix.schattenNorm_one_multilevelToeplitz_le`.

**Literature-linked results**

- *theorem, close match* — Establishes centrosymmetry via anti-identity conjugation, Hermitian structure, and trace/Schatten norm bounds for multilevel Toeplitz matrices. (36 declarations; Horn & Johnson 1991; Friedlander, Morf, Kailath & Ljung 1979)

**Sources**: [Horn & Johnson 1985](https://doi.org/10.1017/cbo9780511810817), *Matrix Analysis*; [Horn & Johnson 1991](https://doi.org/10.1017/cbo9780511840371), *Topics in Matrix Analysis*; [Gray 2005](https://doi.org/10.1561/9781933019680), *Toeplitz and Circulant Matrices: A Review*; [Friedlander, Morf, Kailath & Ljung 1979](https://doi.org/10.1016/0024-3795(79)90030-2), *New inversion formulas for matrices classified in terms of their distance from Toeplitz matrices*


### Normal Banded Toeplitz Matrices and Structured Distance to Normality

`PaperLib.Analysis.Toeplitz.Normal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Toeplitz/Normal.lean) · 24 public theorems · 3 definitions · 835 lines

This module classifies normal `(2k + 1)`-banded Toeplitz matrices of bandwidth `2k + 1 ≤ n + 1` (`k ≤ n / 2`) over `ℝ` and computes the exact Frobenius distance and closest-point projections onto the algebraic variety of normal `(2k + 1)`-banded Toeplitz matrices (Noschese–Reichel 2009):

- **Characterization of normality**: For `k ≤ n / 2`, a real `(2k + 1)`-banded Toeplitz matrix `T_{(k)} = (n; k; σ, δ, τ)` satisfies `T_{(k)}ᵀ * T_{(k)} = T_{(k)} * T_{(k)}ᵀ` (equivalently, `IsStarNormal T_{(k)}`) if and only if it is symmetric (`σ = τ`) or shifted skew-symmetric (`σ = -τ`).
- **Noschese–Reichel distance and projections**: Using the weighted off-diagonal correlation `C(T_{(k)}) = ∑ j : Fin k, (n - (j + 1)) * σ j * τ j`, the squared Frobenius distance to normal `(2k + 1)`-banded Toeplitz matrices equals `(1 / 2) * min (∑ (n - j - 1)(σ_j - τ_j)²) (∑ (n - j - 1)(σ_j + τ_j)²)`, attained uniquely by `T_{1,(k)}^*` when `C(T_{(k)}) > 0`, uniquely by `T_{2,(k)}^*` when `C(T_{(k)}) < 0`, and by both when `C(T_{(k)}) = 0`.
- **Shift invariance and tridiagonal specialization**: `T_{(k)}` and `T_{(k)} - δ I` share the same structured distance to normality while their nearest normal projections lie at distance `√n |δ|`; for `k = 1` and `2 ≤ n`, the squared distance simplifies to `((n - 1) / 2) * (|σ 0| - |τ 0|)²`.

**Main declarations**

- `Matrix.bandedToeplitzNormPairCorr`, `Matrix.bandedToeplitzNormalSet`, `Matrix.bandedToeplitzNormalDist`.
- `Matrix.isNormal_bandedToeplitz_iff`, `Matrix.isStarNormal_bandedToeplitz_iff`.
- `Matrix.frobenius_norm_sq_bandedToeplitz_sub_bandedToeplitzSymPart`, `Matrix.frobenius_norm_sq_bandedToeplitz_sub_bandedToeplitzSkewPart`, `Matrix.bandedToeplitzNormalDist_sq_eq`, `Matrix.frobenius_norm_sub_bandedToeplitzSymPart_le_of_isNormal`, `Matrix.frobenius_norm_sub_bandedToeplitzSymPart_eq_iff_of_pos`, `Matrix.frobenius_norm_sub_bandedToeplitzSkewPart_le_of_isNormal`, `Matrix.frobenius_norm_sub_bandedToeplitzSkewPart_eq_iff_of_neg`, `Matrix.bandedToeplitzNormalDist_sub_diag`, `Matrix.bandedToeplitzNormalDist_tridiag_sq`.

**Literature-linked results**

- *theorem, close match* — Characterizes normal banded Toeplitz matrices by proportional/conjugated subdiagonals and computes closed-form Frobenius distances to normality for tridiagonal cases. (24 declarations; Higham 1988; Bini & Capovani 1983)

**Sources**: [Horn & Johnson 1991](https://doi.org/10.1017/cbo9780511840371), *Topics in Matrix Analysis*; [Meyer 2000](https://doi.org/10.1137/1.9780898719512), *Matrix Analysis and Applied Linear Algebra*; [Higham 1988](https://doi.org/10.1016/0024-3795(88)90223-6), *Computing a nearest symmetric positive semidefinite matrix*; [Bini & Capovani 1983](https://doi.org/10.1016/0024-3795(83)80009-3), *Spectral and computational properties of band symmetric toeplitz matrices*


### Off-Diagonal Sobolev Decay Norms for Toeplitz-in-Time Fourier Operators

`PaperLib.Analysis.Toeplitz.OffDiagonalOperator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Toeplitz/OffDiagonalOperator.lean) · 96 public theorems · 20 definitions · 954 lines

This module develops a paper-independent, universe-polymorphic framework for infinite Fourier matrix operators indexed by `(ι → ℤ) × ℤ` (for a finite index type `ι`), including:

- Fourier matrix representations `FourierMatrix ι`, Toeplitz-in-time matrices `IsToeplitzInTime`, and the correspondence with Toeplitz kernels via `toeplitzKernel` and `ofToeplitzKernel`;
- Reversibility and reality involutions `involutionS2` and `involutionSc` on Fourier coefficients, together with the matrix symmetry predicates `IsRealMatrix`, `IsReversibleMatrix`, and `IsReversibilityPreservingMatrix`, their characterizations on Toeplitz kernels, and their closure under formal matrix composition `matrixComp` and Toeplitz convolution `toeplitzComp`;
- Frequency weights `freqWeight`, off-diagonal suprema `diagSup`, the Sobolev-weighted off-diagonal decay norm `offDiagNorm` (`HasOffDiagNorm`), its basic norm properties (nonnegativity, homogeneity, monotonicity in the Sobolev index, triangle inequality, entrywise decay bounds, and exact norm for diagonal Fourier multipliers `diagKernel`).

**Public declarations** (extracted from source; the module docstring lists none)

`FourierMatrix`, `IsToeplitzInTime`, `isToeplitzInTime_def`, `isToeplitzInTime_iff`, `toeplitzKernel`, `toeplitzKernel_def`, `toeplitzKernel_apply`, `ofToeplitzKernel`, `ofToeplitzKernel_def`, `ofToeplitzKernel_apply`, `isToeplitzInTime_ofToeplitzKernel`, `toeplitzKernel_ofToeplitzKernel`, `ofToeplitzKernel_toeplitzKernel`, `involutionS2`, `involutionS2_def`, `involutionS2_apply`, `involutionSc`, `involutionSc_def`, `involutionSc_apply`, `involutionS2_involutive`, `involutionSc_involutive`, `involutionS2_comp_involutionSc`, `IsRealMatrix`, `isRealMatrix_def`, `isRealMatrix_iff`, `IsReversibleMatrix`, `isReversibleMatrix_def`, `isReversibleMatrix_iff`, `IsReversibilityPreservingMatrix`, `isReversibilityPreservingMatrix_def`, `isReversibilityPreservingMatrix_iff`, `isRealMatrix_ofToeplitzKernel_iff`, `isReversibleMatrix_ofToeplitzKernel_iff`, `isReversibilityPreservingMatrix_ofToeplitzKernel_iff`, `matrixApply`, `matrixApply_def`, `matrixApply_apply`, `toeplitzApply`, `toeplitzApply_def`, `toeplitzApply_apply` …

**Literature-linked results**

- *theorem, close match* — Proves triangle inequality, algebra composition invariance, reversibility preservation, and off-diagonal decay bounds for Toeplitz-in-time Fourier operators. (96 declarations; Gröchenig & Klotz 2010; Sun 2005)

**Sources**: [Ruzhansky & Turunen 2009](https://doi.org/10.1007/978-3-7643-8514-9), *Pseudo-Differential Operators and Symmetries*; [Gröchenig & Klotz 2010](https://doi.org/10.1007/s00365-010-9101-z), *Noncommutative Approximation: Inverse-Closed Subalgebras and Off-Diagonal Decay of Matrices*; [Sun 2005](https://doi.org/10.1016/j.crma.2005.03.002), *Wiener's lemma for infinite matrices with polynomial off-diagonal decay*


### Tame Off-Diagonal Sobolev Bounds and Witnesses for Toeplitz Operators

`PaperLib.Analysis.Toeplitz.OffDiagonalTame` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Toeplitz/OffDiagonalTame.lean) · 20 public theorems · 4 definitions · 741 lines

Flags: 2 formalization caveats

This module extends `PaperLib.Analysis.Toeplitz.OffDiagonalOperator` with tame composition and action estimates in weighted Sobolev norms `sobolevNorm` (`HasSobolevNorm`), together with concrete positive and negative witnesses under standard Lean axioms:

- Pointwise off-diagonal supremum bound `diagSup_toeplitzComp_le` for `toeplitzComp`;
- Weighted Sobolev `ℓ²` space `HasSobolevNorm` and `sobolevNorm`;
- Tame composition bounds `hasOffDiagNorm_toeplitzComp` and `offDiagNorm_toeplitzComp_le`;
- Tame Sobolev action inequality `sobolevNorm_toeplitzApply_le` for `toeplitzApply`;
- Positive witnesses `witness_real_reversibilityPreserving` and `witness_real_reversible` using diagonal Fourier multipliers `diagKernel evenRationalSymbol` and `diagKernel oddImaginarySymbol`, and negative witnesses `witness_not_isToeplitzInTime`, `witness_not_isReversibleMatrix`, and `witness_not_isReversibilityPreservingMatrix`.

**Public declarations** (extracted from source; the module docstring lists none)

`diagSup_toeplitzComp_le`, `HasSobolevNorm`, `hasSobolevNorm_def`, `hasSobolevNorm_iff`, `sobolevNorm`, `sobolevNorm_def`, `sobolevNorm_nonneg`, `hasSobolevNorm_zero`, `sobolevNorm_zero`, `hasSobolevNorm_single_origin`, `hasOffDiagNorm_toeplitzComp`, `offDiagNorm_toeplitzComp_le`, `sobolevNorm_toeplitzApply_le`, `evenRationalSymbol`, `evenRationalSymbol_def`, `evenRationalSymbol_apply`, `oddImaginarySymbol`, `oddImaginarySymbol_def`, `oddImaginarySymbol_apply`, `witness_real_reversibilityPreserving`, `witness_real_reversible`, `witness_not_isToeplitzInTime`, `witness_not_isReversibleMatrix`, `witness_not_isReversibilityPreservingMatrix`

**Literature-linked results**

- *theorem, close match* — Proves tame action estimates in weighted Sobolev norms, algebraic closure of tame bounds, and explicit reversible/reversibility-preserving witnesses. (20 declarations; Gröchenig & Klotz 2010; Matveev & Fomenko 1988)

**Sources**: [Deimling 1985](https://doi.org/10.1007/978-3-662-00547-7), *Nonlinear Functional Analysis*; [Gröchenig & Klotz 2010](https://doi.org/10.1007/s00365-010-9101-z), *Noncommutative Approximation: Inverse-Closed Subalgebras and Off-Diagonal Decay of Matrices*; [Sun 2005](https://doi.org/10.1016/j.crma.2005.03.002), *Wiener's lemma for infinite matrices with polynomial off-diagonal decay*; [Matveev & Fomenko 1988](https://doi.org/10.1007/bf01158846), *Morse-type theory for integrable Hamiltonian systems with tame integrals*


### Szegő Outer Functions, Taylor Recurrences, and Hardy-Space Realization

`PaperLib.Analysis.Toeplitz.OuterFunction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Toeplitz/OuterFunction.lean) · 67 public theorems · 14 definitions · 1,481 lines

Szegő weights on `[0, 1]`, the Schwarz–Herglotz logarithmic potential `PaperLib.Complex.szegoLogPotential`, the Szegő outer function `PaperLib.Complex.szegoOuter` and its reciprocal `PaperLib.Complex.invSzegoOuter`, Leibniz Taylor coefficient recurrences, Hardy-space boundary realization `PaperLib.MeasureTheory.szegoHardy` in `TauCeti.HardySpace` ($H^2(\mathbb{T})$), radial boundary modulus, Beurling outerness, Szegő's autocorrelation theorem, and the dual $\varphi^{-1}$ theorem.

**Main definitions**

- `PaperLib.MeasureTheory.IsSzegoWeight`: log-integrable strictly positive weights on `[0, 1]`.
- `PaperLib.Complex.szegoLogPotential`, `PaperLib.Complex.szegoOuter`, `PaperLib.Complex.invSzegoOuter`, `PaperLib.Complex.szegoLogCoeff`, `PaperLib.Complex.szegoCoeff`, `PaperLib.Complex.invSzegoCoeff`.
- `PaperLib.MeasureTheory.szegoHardy`: Hardy-space boundary realization in $H^2(\mathbb{T})$.

**Main results**

- `PaperLib.Complex.hasSum_szegoLogPotential`, `PaperLib.Complex.analyticOnNhd_szegoOuter`, `PaperLib.Complex.deriv_integral_herglotz_mul_log`, `PaperLib.Complex.invSzegoCoeff_succ`, `PaperLib.Complex.szegoCoeff_succ`, `PaperLib.Complex.norm_szegoOuter_sq_eq_exp_poisson`, `PaperLib.Complex.summable_norm_szegoCoeff_sq`.
- `PaperLib.MeasureTheory.ae_norm_szegoHardy_sq`, `PaperLib.MeasureTheory.ae_Icc_norm_szegoHardy_sq`, `PaperLib.MeasureTheory.isOuterHardy_szegoHardy`, `PaperLib.Complex.hasSum_conj_szegoCoeff_mul`, `PaperLib.Complex.tsum_norm_szegoCoeff_sq`, `PaperLib.Complex.hasSum_conj_invSzegoCoeff_mul`.

**Literature-linked results**

- *theorem, close match* — Log-integrable Szegő weights, Schwarz-Herglotz logarithmic potential, Szegő outer function and reciprocal, analyticity on the unit disc, and Leibniz Taylor recurrences. (61 declarations; Baxter 1961; Garabedian 1949)
- *theorem, close match* — Hardy-space realization, radial boundary modulus, Beurling outerness, and Szegő autocorrelation series identities. (6 declarations; Kailath, Vieira & Morf 1978; Garabedian 1949)

**Sources**: [Simon 2005](https://doi.org/10.1090/coll/054.2), *Orthogonal Polynomials on the Unit Circle*; [Garnett 2007](https://doi.org/10.1007/0-387-49763-3), *Bounded Analytic Functions*; [Rosenblum & Rovnyak 1994](https://doi.org/10.1007/978-3-0348-8520-1), *Topics in Hardy Classes and Univalent Functions*; [Baxter 1961](https://doi.org/10.1016/0022-247x(61)90033-6), *Polynomials defined by a difference system*; [Garabedian 1949](https://doi.org/10.1090/s0002-9947-1949-0032747-8), *Schwarz's lemma and the Szegö kernel function*; [Kailath, Vieira & Morf 1978](https://doi.org/10.1137/1020006), *Inverses of Toeplitz Operators, Innovations, and Orthogonal Polynomials*


### Parameter-Dependent Weighted Off-Diagonal Operator Norms

`PaperLib.Analysis.Toeplitz.ParamOffDiag` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Toeplitz/ParamOffDiag.lean) · 34 public theorems · 4 definitions · 949 lines

Develops the weighted parameter off-diagonal operator spaces `HasParamOffDiagBound q s O T` and seminorms `paramOffDiagNorm q γ s O T` for smooth families of bounded operators `T : (Fin p → ℝ) → (FracSobolev (ι₁ ⊕ ι₂) r₀ →L[ℂ] FracSobolev (ι₁ ⊕ ι₂) r₀)`, including seminorm and monotonicity properties, constant-1 frequency truncation bounds, off-diagonal parameter interpolation, and tame composition for time-Toeplitz operator families.

**Main declarations**

- `UnitAddTorus.HasParamOffDiagBound`, `UnitAddTorus.paramOffDiagNorm`: predicate and weighted parameter off-diagonal norm.
- `UnitAddTorus.paramOffDiagNorm_nonneg`, `UnitAddTorus.hasParamOffDiagBound_zero`, `UnitAddTorus.paramOffDiagNorm_zero`, `UnitAddTorus.hasParamOffDiagBound_const`, `UnitAddTorus.paramOffDiagNorm_const_le`, `UnitAddTorus.paramOffDiagNorm_const`, `UnitAddTorus.hasParamOffDiagBound_id`, `UnitAddTorus.paramOffDiagNorm_id`, `UnitAddTorus.HasParamOffDiagBound.add`, `UnitAddTorus.paramOffDiagNorm_add_le`, `UnitAddTorus.HasParamOffDiagBound.neg`, `UnitAddTorus.paramOffDiagNorm_neg`, `UnitAddTorus.HasParamOffDiagBound.sub`, `UnitAddTorus.paramOffDiagNorm_sub_le`, `UnitAddTorus.HasParamOffDiagBound.smul`, `UnitAddTorus.paramOffDiagNorm_smul`, `UnitAddTorus.HasParamOffDiagBound.smul_real`, `UnitAddTorus.paramOffDiagNorm_smul_real`, `UnitAddTorus.HasParamOffDiagBound.mono_q`, `UnitAddTorus.paramOffDiagNorm_mono_q`, `UnitAddTorus.HasParamOffDiagBound.mono_s`, `UnitAddTorus.paramOffDiagNorm_mono_s`: seminorm and monotonicity laws.
- `UnitAddTorus.HasParamOffDiagBound.toeplitzTrunc`, `UnitAddTorus.paramOffDiagNorm_toeplitzTrunc_le`, `UnitAddTorus.HasParamOffDiagBound.toeplitzTruncPerp`, `UnitAddTorus.paramOffDiagNorm_toeplitzTruncPerp_le`: frequency truncation estimates.
- `UnitAddTorus.paramOffDiagNorm_interp_le`: weighted off-diagonal parameter interpolation.
- `UnitAddTorus.isTimeToeplitz_multiIdxDeriv`, `UnitAddTorus.HasParamOffDiagBound.comp`, `UnitAddTorus.paramOffDiagNorm_comp_le`: tame composition for time-Toeplitz families.

**Literature-linked results**

- *theorem, close match* — Establishes linearity, Leibniz derivative composition stability, and tame parameter-norm bounds for smooth operator families. (34 declarations; Gröchenig & Klotz 2010; Auscher & Martell 2006)

**Sources**: [Lazutkin 1993](https://doi.org/10.1007/978-3-642-76247-5), *KAM Theory and Semiclassical Approximations to Eigenfunctions*; [Gröchenig & Klotz 2010](https://doi.org/10.1007/s00365-010-9101-z), *Noncommutative Approximation: Inverse-Closed Subalgebras and Off-Diagonal Decay of Matrices*; [Auscher & Martell 2006](https://doi.org/10.1016/j.aim.2006.10.002), *Weighted norm inequalities, off-diagonal estimates and elliptic operators. Part I: General operator theory and weights*


### Unstructured and Banded-Toeplitz Distances to Positive Semidefiniteness

`PaperLib.Analysis.Toeplitz.PosSemidef` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Toeplitz/PosSemidef.lean) · 37 public theorems · 6 definitions · 654 lines

This module connects Higham's Frobenius projection onto the symmetric positive semidefinite (PSD) cone (`PaperLib.Analysis.Matrix.PosSemidefProjection`) to real banded Toeplitz matrices:

- **Symmetric and skew-symmetric splitting & spectral Frobenius identity**: `Matrix.symPart` and `Matrix.skewPart`, the spectral Frobenius norm identity `‖M‖_F² = ∑ k, (hM.eigenvalues₀ k)² = ∑ i, (hM.eigenvalues i)²` for real Hermitian `M`, and the eigenvalue-negation law `hB.neg.eigenvalues₀ k = -hB.eigenvalues₀ (Fin.rev k)`.
- **Higham's nearest PSD matrix theorem (`Matrix.psdDist`)**: For any real square matrix `A` with symmetric part `B = Matrix.symPart A` and skew-symmetric part `C = Matrix.skewPart A`, the spectral positive part `B_+` is the unique closest PSD matrix to `A`, and `δ_F^+(A)² = ∑_{λ_i(B) < 0} λ_i(B)² + ‖C‖_F²`. For `T_{(k)} = (n; k; σ, δ, τ)` with `k ≤ n`, this yields `δ_F^+(T_{(k)})² = ∑_{λ_i(T_{1,(k)}^*) < 0} λ_i² + ∑ j, ((n - (j + 1)) / 2)(σ_j - τ_j)²`.
- **Structured banded Toeplitz PSD cone (`Matrix.bandedToeplitzPsdSet`)**: The cone of symmetric PSD `(2k + 1)`-banded Toeplitz matrices is nonempty, closed, and convex in the Frobenius inner product space, yielding a unique closest structured PSD approximation `Matrix.bandedToeplitzPsdProj n k A` for every `A`, the lower bound `δ_F^+(A) ≤ Δ_F^+(A)`, the splitting bound `Δ_F^+(T_{(k)})² ≤ ‖T_{1,(k)}^* - X‖_F² + ‖T_{2,(k)}^* - δ I‖_F²`, and exact collapse `δ_F^+(T_{(k)}) = Δ_F^+(T_{(k)}) = ‖T_{(k)}‖_F` when all eigenvalues of `T_{1,(k)}^*` are nonpositive.

**Main declarations**

- `Matrix.symPart`, `Matrix.skewPart`, `Matrix.psdDist`, `Matrix.bandedToeplitzPsdSet`, `Matrix.bandedToeplitzPsdDist`, `Matrix.bandedToeplitzPsdProj`.
- `Matrix.frobenius_norm_sq_eq_sum_sq_eigenvalues₀`, `Matrix.frobenius_norm_sq_eq_sum_sq_eigenvalues`, `Matrix.IsHermitian.eigenvalues₀_neg`, `Matrix.frobenius_norm_sq_sub_posSemidefPart`.
- `Matrix.frobenius_norm_sub_posSemidefPart_symPart_le`, `Matrix.frobenius_norm_sub_posSemidefPart_symPart_eq_iff`, `Matrix.psdDist_sq_eq`, `Matrix.psdDist_bandedToeplitz_sq`.
- `Matrix.isClosed_bandedToeplitzPsdSet`, `Matrix.convex_bandedToeplitzPsdSet`, `Matrix.exists_unique_closest_bandedToeplitzPsd`, `Matrix.frobenius_norm_sub_bandedToeplitzPsdProj_le`, `Matrix.frobenius_norm_sub_bandedToeplitzPsdProj_eq_iff`, `Matrix.psdDist_le_bandedToeplitzPsdDist`, `Matrix.bandedToeplitzPsdDist_sq_le_symPart_add_skewPart`, `Matrix.psdDist_eq_bandedToeplitzPsdDist_eq_norm_of_eigenvalues_nonpos`.

**Literature-linked results**

- *theorem, close match* — Establishes existence, uniqueness, and Higham spectral characterization of nearest symmetric PSD matrices and bounds for banded Toeplitz PSD projections. (37 declarations; Higham 1988; Qi & Sun 2006)

**Sources**: [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Higham 1988](https://doi.org/10.1016/0024-3795(88)90223-6), *Computing a nearest symmetric positive semidefinite matrix*; [Qi & Sun 2006](https://doi.org/10.1137/050624509), *A Quadratically Convergent Newton Method for Computing the Nearest Correlation Matrix*


### Symmetry, Hermiticity, and Positive Definiteness of Multilevel Toeplitz Matrices

`PaperLib.Analysis.Toeplitz.Positivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Toeplitz/Positivity.lean) · 6 public theorems · 1 definitions · 599 lines

This module proves the structural characterizations of `Matrix.multilevelToeplitz`: complex-symmetry (and real-symmetry) for even symbols, the exact almost-everywhere real-valuedness iff characterization of Hermiticity for $f \in L^1([-\pi, \pi]^k)$, eventual non-Hermiticity when `f` is not real-valued almost everywhere, and Hermitian positive definiteness for nonnegative symbols that are not almost everywhere zero.

**Main declarations**

- `Matrix.isSymm_multilevelToeplitz_of_even`: even symbols yield `IsSymm` Toeplitz matrices.
- `Matrix.multilevelToeplitz_im_eq_zero_of_real_even`: real-valued even symbols yield real symmetric Toeplitz matrices.
- `Matrix.isHermitian_multilevelToeplitz_iff_ae_real`: `∀ n, (T_n(f)).IsHermitian` iff `f` is real-valued a.e. on `symmPiBox k`.
- `Matrix.eventually_not_isHermitian_multilevelToeplitz_of_not_ae_real`: non-a.e.-real symbols yield non-Hermitian `T_n(f)` for all sufficiently large `n`.
- `Matrix.posDef_multilevelToeplitz_of_nonneg` and `Matrix.posDef_multilevelToeplitz_of_nonneg_of_not_ae_zero`: Hermitian positive definiteness of `T_n(f)` for nonnegative $L^1$ symbols with positive integral / non-a.e.-zero real part.

**Literature-linked results**

- *theorem, close match* — Proves symmetry under even symbols, Hermitian characterization via real-valued symbols, and strict positive definiteness for nonzero nonnegative symbols. (6 declarations; Yang, Xie & Stoica 2016; Blattner 1963)

**Sources**: [Zygmund 2003](https://doi.org/10.1017/cbo9781316036587), *Trigonometric Series*; [Yang, Xie & Stoica 2016](https://doi.org/10.1109/tit.2016.2553041), *Vandermonde Decomposition of Multilevel Toeplitz Matrices With Application to Multidimensional Super-Resolution*; [Blattner 1963](https://doi.org/10.1090/s0002-9939-1963-0147580-9), *Positive definite measures*


### Frobenius Norm Calculus, Real Orthogonal DFT, and Frequency-Grid Circulants

`PaperLib.Analysis.Toeplitz.RealDFT` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Toeplitz/RealDFT.lean) · 54 public theorems · 6 definitions · 1,385 lines

This module develops squared Frobenius norm inequalities, Schur's row-sum bound for `Matrix.l2OpNorm`, the real orthogonal Discrete Fourier Transform `Matrix.realDFT`, and frequency-grid symmetric circulant matrices `Matrix.circulantOfGrid`:

- **Frobenius norm calculus (`PaperLib.Matrix.frobeniusNormSq`) and Schur's test**: real-entry expansion `Matrix.frobeniusNormSq_real_eq`, Schur's row-sum bound `Matrix.l2OpNorm_le_of_symm_rowSum`, Frobenius-operator product inequalities `Matrix.frobeniusNormSq_mul_le_l2OpNorm_sq_mul` and `Matrix.frobeniusNormSq_mul_le_mul_l2OpNorm_sq`, trace-Frobenius Cauchy–Schwarz bound `Matrix.abs_trace_le_sqrt_card_mul_sqrt_frobeniusNormSq`, and the sorted-eigenvalue Frobenius perturbation inequality `Matrix.sum_sq_eigenvalues₀_sub_le_frobeniusNormSq`.
- **Real orthogonal Discrete Fourier Transform (`Matrix.realDFT`) and grid circulants (`Matrix.freqGridDiag`, `Matrix.circulantOfGrid`)**: orthogonality `Matrix.realDFT_mul_transpose_self` and `Matrix.realDFT_transpose_mul_self`, algebraic closure (`Matrix.circulantOfGrid_add`, `Matrix.circulantOfGrid_mul`, `Matrix.circulantOfGrid_inv`), spectral norm bound `Matrix.l2OpNorm_circulantOfGrid_le`, positive definiteness `Matrix.posDef_circulantOfGrid`, trace/determinant formulas `Matrix.trace_circulantOfGrid_eq` and `Matrix.det_circulantOfGrid_eq`, and exact entrywise cosine sum expansion `Matrix.circulantOfGrid_apply`.

**Main declarations**

- `Matrix.frobeniusNormSq_real_eq`, `Matrix.l2OpNorm_sub_le`, `Matrix.l2OpNorm_le_of_symm_rowSum`, `Matrix.frobeniusNormSq_mul_le_l2OpNorm_sq_mul`, `Matrix.frobeniusNormSq_mul_le_mul_l2OpNorm_sq`, `Matrix.frobeniusNormSq_le_card_mul_l2OpNorm_sq`, `Matrix.abs_trace_le_sqrt_card_mul_sqrt_frobeniusNormSq`, `Matrix.sum_sq_eigenvalues₀_sub_le_frobeniusNormSq`.
- `Matrix.realDFT`, `Matrix.realDFT_mul_transpose_self`, `Matrix.realDFT_transpose_mul_self`, `Matrix.freqGridNode`, `Matrix.freqGridDiag`, `Matrix.circulantOfGrid`, `Matrix.circulantOfGrid_add`, `Matrix.circulantOfGrid_mul`, `Matrix.circulantOfGrid_inv`, `Matrix.l2OpNorm_circulantOfGrid_le`, `Matrix.posDef_circulantOfGrid`, `Matrix.trace_circulantOfGrid`, `Matrix.det_circulantOfGrid`, `Matrix.trace_circulantOfGrid_eq`, `Matrix.det_circulantOfGrid_eq`, `Matrix.circulantOfGrid_apply`.

**Literature-linked results**

- *theorem, close match* — Proves orthogonality of realDFT, Schur l^2 operator norm bounds, and explicit determinant/spectrum formulas for frequency-grid circulants. (54 declarations; Gray 2005; Jain 1978)

**Sources**: [Fornberg 1996](https://doi.org/10.1017/cbo9780511626357), *A Practical Guide to Pseudospectral Methods*; [Gray 2005](https://doi.org/10.1561/9781933019680), *Toeplitz and Circulant Matrices: A Review*; [Lanczos 2016](https://doi.org/10.1137/1.9781611974522), *Discourse on Fourier Series*; [Jain 1978](https://doi.org/10.1109/tassp.1978.1163064), *Fast inversion of banded Toeplitz matrices by circular decompositions*


### Trigonometric Symbols, Positivity Criteria, and Szegő's First Limit Theorem

`PaperLib.Analysis.Toeplitz.Symbol` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Toeplitz/Symbol.lean) · 14 public theorems · 3 definitions · 1,390 lines

This module develops the Fourier-symbol theory for real symmetric `(2k + 1)`-banded Toeplitz matrices `T_{(k)}^{(n)} = (n; k; σ, δ, σ)`:

- **Generating trigonometric symbol (`Matrix.bandedToeplitzSymbol`)**: `g(θ) = δ + 2 ∑_{j=1}^k σ_j cos(j θ)`, together with continuity, evenness `g(-θ) = g(θ)`, the uniform bound `|g(θ)| ≤ |δ| + 2 ∑_{j=1}^k |σ_j|`, and Laurent exponential expansion.
- **Symbol quadratic-form integral identity and definiteness criteria**: For every vector `x : Fin n → ℝ`, `xᵀ T_{(k)} x = (1 / (2 π)) ∫_{-π}^{π} g(θ) ‖∑_{r=0}^{n-1} x_r e^{i r θ}‖² dθ`. Consequently, `g ≥ 0` on `(-π, π)` implies `T_{(k)}.PosSemidef`, and `g ≥ 0` with only isolated zeros on `(-π, π)` implies `T_{(k)}.PosDef`.
- **Szegő's First Limit Theorem for banded symmetric Toeplitz matrices**: For every continuous `F : ℝ → ℝ`, both the empirical eigenvalue averages `(1 / n) ∑_{h=0}^{n-1} F(λ_h^{(n)})` and the symbol sample averages `(1 / n) ∑_{h=1}^n F(g(h π / (n + 2)))` converge to `(1 / π) ∫_0^π F(g(θ)) dθ`, and hence their difference tends to `0` as `n → ∞`.

**Main declarations**

- `Matrix.bandedToeplitzSymbol`, `Matrix.bandedToeplitzSymbol_def`, `Matrix.continuous_bandedToeplitzSymbol`, `Matrix.bandedToeplitzSymbol_neg`, `Matrix.abs_bandedToeplitzSymbol_le`.
- `Matrix.dotProduct_bandedToeplitz_eq_integral_symbol`, `Matrix.posSemidef_bandedToeplitz_of_symbol_nonneg`, `Matrix.posDef_bandedToeplitz_of_symbol_nonneg_of_not_vanish_on_Ioo`, `Matrix.posDef_bandedToeplitz_of_symbol_nonneg_of_isolated_zeros`.
- `Matrix.isHermitian_bandedToeplitz_symm`, `Matrix.abs_eigenvalues_bandedToeplitz_le`, `Matrix.tendsto_mean_eval_eigenvalues₀_bandedToeplitz`, `Matrix.tendsto_mean_symbol_grid`, `Matrix.tendsto_mean_eval_eigenvalues₀_sub_symbol_grid`.

**Literature-linked results**

- *theorem, close match* — Proves uniform eigenvalue containment inside the symbol range, strict positive definiteness criteria, and asymptotic spectral distribution via grid sampling. (14 declarations; Gray 1972; Bini & Capovani 1983)

**Sources**: [Böttcher & Grudsky 2005](https://doi.org/10.1137/1.9780898717853), *Spectral Properties of Banded Toeplitz Matrices*; [Gray 1972](https://doi.org/10.1109/tit.1972.1054924), *On the asymptotic eigenvalue distribution of Toeplitz matrices*; [Trench 1985](https://doi.org/10.1016/0024-3795(85)90277-0), *On the eigenvalue problem for Toeplitz band matrices*; [Bini & Capovani 1983](https://doi.org/10.1016/0024-3795(83)80009-3), *Spectral and computational properties of band symmetric toeplitz matrices*


### The Multilevel Szegő Distribution Theorem

`PaperLib.Analysis.Toeplitz.Szego` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Toeplitz/Szego.lean) · 6 public theorems · 1 definitions · 564 lines

This module proves complex and real-valued $L^1$ trigonometric polynomial approximation on `MeasureTheory.symmPiBox k` (`[-π, π]^k`), together with the generalized multilevel Szegő singular-value and eigenvalue distribution theorems for `Matrix.multilevelToeplitz n f`.

**Main declarations**

- **$L^1$ trigonometric approximation (`MeasureTheory`)**: `MeasureTheory.exists_trigPoly_tendsto_L1` and `MeasureTheory.exists_trigPoly_realValued_tendsto_L1`.
- **Multilevel Szegő theorems (`Matrix`)**: `Matrix.hasSymbolSingularValueDist_multilevelToeplitz_of_isTrigPolyDeg`, `Matrix.hasSymbolEigenvalueDist_multilevelToeplitz_of_isTrigPolyDeg`, `Matrix.hasSymbolSingularValueDist_multilevelToeplitz`, and `Matrix.hasSymbolEigenvalueDist_multilevelToeplitz`.

**Literature-linked results**

- *theorem, close match* — Proves L^1 trigonometric polynomial density on [-pi, pi]^k and deduces the generalized multilevel Szego singular-value and eigenvalue limit theorems. (6 declarations; Gray 1972; Tyrtyshnikov 1996; Tilli 1998)

**Sources**: [Böttcher & Grudsky 2000](https://doi.org/10.1007/978-3-0348-8395-5), *Toeplitz Matrices, Asymptotic Linear Algebra, and Functional Analysis*; [Gray 1972](https://doi.org/10.1109/tit.1972.1054924), *On the asymptotic eigenvalue distribution of Toeplitz matrices*; [Tyrtyshnikov 1996](https://doi.org/10.1016/0024-3795(94)00025-5), *A unifying approach to some old and new theorems on distribution and clustering*; [Tilli 1998](https://doi.org/10.1080/03081089808818584), *A note on the spectral distribution of toeplitz matrices*


### Szegő's First and Log-Determinant Limit Theorems for Wiener-Class Toeplitz Matrices

`PaperLib.Analysis.Toeplitz.SzegoLimit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Toeplitz/SzegoLimit.lean) · 5 public theorems · 0 definitions · 593 lines

This module proves Szegő's first spectral distribution theorem and Szegő's log-determinant limit theorem for real symmetric Toeplitz matrices generated by Wiener-class Fourier coefficient sequences `f : ℕ → ℝ` (`Summable (fun k ↦ |f k|)`), proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`) on top of Gray's asymptotic equivalence in `PaperLib.Analysis.Toeplitz.WienerSzego`:

- **Tagged Riemann sum limit (`Matrix.tendsto_div_card_trace_circulantOfGrid`)**: for any function `ξ : ℝ → ℝ` continuous on `[0, 1]`, `lim_{n → ∞} (1 / n) tr(circulantOfGrid n ξ) = ∫ x in (0 : ℝ)..1, ξ x`.
- **Symmetry reduction (`Matrix.integral_even_Icc_pi_eq_integral_Icc_one`)**: for any continuous even function `h : ℝ → ℝ`, `(1 / (2 π)) ∫_{-π}^{π} h(θ) dθ = ∫_{0}^{1} h(π x) dx`.
- **Szegő's First Limit Theorem (`Matrix.tendsto_div_card_sum_eigenvalues₀_symmToeplitz`)**: for any continuous spectral test function `Φ : ℝ → ℝ`, `lim_{n → ∞} (1 / n) ∑_{k=0}^{n-1} Φ(λ_k(T_n(f))) = (1 / (2 π)) ∫_{-π}^{π} Φ(g(θ)) dθ`.
- **Szegő's Log-Determinant Limit Theorems (`Matrix.tendsto_div_card_log_det_circulantOfGrid`, `Matrix.tendsto_div_card_log_det_symmToeplitz`)**: whenever `g(θ) ≥ m > 0` on `[-π, π]`, `lim_{n → ∞} (1 / n) log det T_n(f) = (1 / (2 π)) ∫_{-π}^{π} log g(θ) dθ`.

**Main results**

- `Matrix.tendsto_div_card_trace_circulantOfGrid`
- `Matrix.integral_even_Icc_pi_eq_integral_Icc_one`
- `Matrix.tendsto_div_card_sum_eigenvalues₀_symmToeplitz`
- `Matrix.tendsto_div_card_log_det_circulantOfGrid`
- `Matrix.tendsto_div_card_log_det_symmToeplitz`

**Literature-linked results**

- *theorem, close match* — Derives convergence of empirical spectral measures and normalized log-determinants of Wiener-class Toeplitz matrices via circulant comparison. (5 declarations; Gray 1972; Hirschman 1966; Borodin & Okounkov 2000; Deift, Its & Krasovsky 2011)

**Sources**: [Gray 2005](https://doi.org/10.1561/9781933019680), *Toeplitz and Circulant Matrices: A Review*; [Gray 1972](https://doi.org/10.1109/tit.1972.1054924), *On the asymptotic eigenvalue distribution of Toeplitz matrices*; [Hirschman 1966](https://doi.org/10.2307/2373143), *The Strong Szego Limit Theorem for Toeplitz Determinants*; [Borodin & Okounkov 2000](https://doi.org/10.1007/bf01192827), *A Fredholm determinant formula for Toeplitz determinants*; [Deift, Its & Krasovsky 2011](https://doi.org/10.4007/annals.2011.174.2.12), *Asymptotics of Toeplitz, Hankel, and Toeplitz+Hankel determinants with Fisher-Hartwig singularities*


### Time-Toeplitz Operators, Off-Diagonal Sobolev Norms, and Frequency Cutoffs

`PaperLib.Analysis.Toeplitz.TimeToeplitzOperator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Toeplitz/TimeToeplitzOperator.lean) · 103 public theorems · 17 definitions · 1,276 lines

Develops the Fourier matrix representation (`fourierMatrixCoeff`), the time-Toeplitz predicate (`IsTimeToeplitz`), the off-diagonal decay profile and Sobolev norm (`offDiagProfile`, `HasOffDiagBound`, `offDiagNorm`), off-diagonal interpolation (`offDiagNorm_interp_le`), diagonal-shift projectors (`diagShiftCLM`), and constant-1 off-diagonal frequency cutoffs (`toeplitzTrunc`, `toeplitzTruncPerp`) on product tori `UnitAddTorus (ι₁ ⊕ ι₂)`.

**Main declarations**

- `UnitAddTorus.fourierMatrixCoeff`, `UnitAddTorus.toeplitzKernel`, `UnitAddTorus.IsTimeToeplitz`, `UnitAddTorus.mFourierCoeff_apply_eq_tsum`, `UnitAddTorus.fourierMatrixCoeff_comp`, `UnitAddTorus.IsTimeToeplitz.comp`.
- `UnitAddTorus.offDiagProfile`, `UnitAddTorus.HasOffDiagBound`, `UnitAddTorus.offDiagNorm`, `UnitAddTorus.offDiagNorm_interp_le`.
- `UnitAddTorus.splitBall`, `UnitAddTorus.diagShiftCLM`, `UnitAddTorus.toeplitzTruncCLM`, `UnitAddTorus.toeplitzTrunc`, `UnitAddTorus.toeplitzTruncPerpCLM`, `UnitAddTorus.toeplitzTruncPerp`, `UnitAddTorus.offDiagNorm_toeplitzTrunc_le`, `UnitAddTorus.offDiagNorm_toeplitzTruncPerp_le`.

**Literature-linked results**

- *theorem, close match* — Proves Hilbert-space matrix-coefficient continuity, time-shift invariance, and quantitative off-diagonal Sobolev decay estimates under frequency truncation. (103 declarations; Gröchenig & Klotz 2010; Sun 2005)

**Sources**: [Lazutkin 1993](https://doi.org/10.1007/978-3-642-76247-5), *KAM Theory and Semiclassical Approximations to Eigenfunctions*; [Gröchenig & Klotz 2010](https://doi.org/10.1007/s00365-010-9101-z), *Noncommutative Approximation: Inverse-Closed Subalgebras and Off-Diagonal Decay of Matrices*; [Sun 2005](https://doi.org/10.1016/j.crma.2005.03.002), *Wiener's lemma for infinite matrices with polynomial off-diagonal decay*


### Reality and Reversibility Symmetries for Time-Toeplitz Operators

`PaperLib.Analysis.Toeplitz.TimeToeplitzSymmetry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Toeplitz/TimeToeplitzSymmetry.lean) · 74 public theorems · 5 definitions · 1,122 lines

Develops reality (`PaperLib.UnitAddTorus.IsRealOp`), reversibility (`PaperLib.UnitAddTorus.IsReversibleOp`), and reversibility-preservation (`PaperLib.UnitAddTorus.IsReversibilityPreservingOp`) predicates for bounded `ℂ`-linear operators on product-torus fractional Sobolev spaces `FracSobolev (ι₁ ⊕ ι₂) r₀`.

**Main definitions**

- `PaperLib.UnitAddTorus.IsRealOp`, `PaperLib.UnitAddTorus.IsReversibleOp`, `PaperLib.UnitAddTorus.IsReversibilityPreservingOp`: reality, reversibility, and reversibility-preservation predicates on `FracSobolev (ι₁ ⊕ ι₂) r₀ →L[ℂ] FracSobolev (ι₁ ⊕ ι₂) r₀`.

**Main results**

- `PaperLib.UnitAddTorus.isRealOp_iff_fourierMatrixCoeff`, `PaperLib.UnitAddTorus.isReversibleOp_iff_fourierMatrixCoeff`, `PaperLib.UnitAddTorus.isReversibilityPreservingOp_iff_fourierMatrixCoeff`, `PaperLib.UnitAddTorus.isRealOp_iff_toeplitzKernel`, `PaperLib.UnitAddTorus.isReversibleOp_iff_toeplitzKernel`, `PaperLib.UnitAddTorus.isReversibilityPreservingOp_iff_toeplitzKernel`: exact Fourier matrix and reduced Toeplitz kernel characterizations.
- `PaperLib.UnitAddTorus.isEvenSym_iff_negInvolutionCLM`, `PaperLib.UnitAddTorus.isOddSym_iff_negInvolutionCLM`, `PaperLib.UnitAddTorus.IsReversibleOp.maps_even_to_odd`, `PaperLib.UnitAddTorus.IsReversibleOp.maps_odd_to_even`, `PaperLib.UnitAddTorus.IsReversibilityPreservingOp.maps_even_to_even`, `PaperLib.UnitAddTorus.IsReversibilityPreservingOp.maps_odd_to_odd`, `PaperLib.UnitAddTorus.isReversibleOp_iff_maps_even_odd`, `PaperLib.UnitAddTorus.isReversibilityPreservingOp_iff_maps_even_odd`: parity subspace action and characterizations.
- Algebraic, composition parity, off-diagonal frequency cutoff (`toeplitzTrunc`, `toeplitzTruncPerp`), and topological closure theorems.
- Multiplication operator symmetry and exact off-diagonal norm results (`PaperLib.UnitAddTorus.fourierMatrixCoeff_sobolevMulCLM`, `PaperLib.UnitAddTorus.isTimeToeplitz_sobolevMulCLM`, `PaperLib.UnitAddTorus.isRealOp_sobolevMulCLM_of_isRealSym`, `PaperLib.UnitAddTorus.isReversibilityPreservingOp_sobolevMulCLM_of_isEvenSym`, `PaperLib.UnitAddTorus.isReversibleOp_sobolevMulCLM_of_isOddSym`, `PaperLib.UnitAddTorus.offDiagProfile_sobolevMulCLM`, `PaperLib.UnitAddTorus.hasOffDiagBound_sobolevMulCLM`, `PaperLib.UnitAddTorus.offDiagNorm_sobolevMulCLM_eq`, `PaperLib.UnitAddTorus.offDiagNorm_sobolevMulCLM_le`, `PaperLib.UnitAddTorus.hasOffDiagBound_sobolevMulCLM_self`, `PaperLib.UnitAddTorus.offDiagNorm_sobolevMulCLM_self`).
- Non-vacuity and strict separation theorems across all symmetry classes.

**Sources**: Rudin 1991, *Functional Analysis*; [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Taylor 2010](https://doi.org/10.1007/978-1-4419-7055-8), *Partial Differential Equations I*


### Reconstruction and Tame Off-Diagonal Estimates for Time-Toeplitz Operators

`PaperLib.Analysis.Toeplitz.TimeToeplitzTame` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Toeplitz/TimeToeplitzTame.lean) · 30 public theorems · 6 definitions · 976 lines

Flags: 2 formalization caveats

Constructs continuous linear time-Toeplitz operators from off-diagonal square-summable Fourier kernels (`mkTimeToeplitzOp`) and establishes tame Sobolev composition and action inequalities (`offDiagTameConst`, `HasOffDiagBound.comp`, `offDiagNorm_comp_le`, `applyToeplitzOp`, `splitNorm_applyToeplitzOp_le`).

**Main declarations**

- `UnitAddTorus.mkTimeToeplitzOp`, `UnitAddTorus.mFourierCoeff_mkTimeToeplitzOp`, `UnitAddTorus.fourierMatrixCoeff_mkTimeToeplitzOp`, `UnitAddTorus.eq_mkTimeToeplitzOp_of_fourierMatrixCoeff_eq`, `UnitAddTorus.isTimeToeplitz_mkTimeToeplitzOp`.
- `UnitAddTorus.offDiagTameConst`, `UnitAddTorus.HasOffDiagBound.comp`, `UnitAddTorus.offDiagNorm_comp_le`, `UnitAddTorus.offDiagNorm_comp_le_mul`.
- `UnitAddTorus.memFracSobolev_apply_of_hasOffDiagBound`, `UnitAddTorus.splitNorm_apply_le_of_hasOffDiagBound`, `UnitAddTorus.applyToeplitzOp`, `UnitAddTorus.splitNorm_applyToeplitzOp_le`.

**Literature-linked results**

- *theorem, close match* — Establishes tame Sobolev action estimates on H^s and proves linearity and off-diagonal norm control for reconstructed time-Toeplitz operators. (29 declarations; Gröchenig & Klotz 2010; Hörmander 1985)

**Sources**: [Bensoussan, Lions & Papanicolaou 2011](https://doi.org/10.1090/chel/374), *Asymptotic Analysis for Periodic Structures*; [Gröchenig & Klotz 2010](https://doi.org/10.1007/s00365-010-9101-z), *Noncommutative Approximation: Inverse-Closed Subalgebras and Off-Diagonal Decay of Matrices*; [Matveev & Fomenko 1988](https://doi.org/10.1007/bf01158846), *Morse-type theory for integrable Hamiltonian systems with tame integrals*; [Hörmander 1985](https://doi.org/10.5186/aasfm.1985.1028), *On the Nash-Moser implicit function theorem*


### Semi-Infinite Toeplitz Moment Matrices and Cholesky–Szegő Inversion

`PaperLib.Analysis.Toeplitz.ToeplitzInverse` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Toeplitz/ToeplitzInverse.lean) · 13 public theorems · 5 definitions · 539 lines

Semi-infinite Toeplitz moment matrices `PaperLib.Matrix.toeplitzMoment`, the lower-upper Cholesky–Szegő inverse matrix `PaperLib.Matrix.choleskySzegoInverse` built from the reciprocal Szegő outer Taylor coefficients `PaperLib.Complex.invSzegoCoeff`, Hermitian symmetry, diagonal and OPUC coefficient expansions, Szegő–Baxter diagonal asymptotics, the generating-kernel identity on `B(0, 1) × B(0, 1)`, and two-sided infinite matrix inversion `T(φ) R(φ) = I` and `R(φ) T(φ) = I` for square-integrable Szegő weights with integrable reciprocal.

**Main definitions**

- `PaperLib.Matrix.toeplitzMoment`, `PaperLib.Matrix.choleskySzegoInverse`.

**Main results**

- `PaperLib.Matrix.toeplitzMoment_conjTranspose`, `PaperLib.Matrix.choleskySzegoInverse_conjTranspose`, `PaperLib.Matrix.choleskySzegoInverse_zero_zero`, `PaperLib.Matrix.choleskySzegoInverse_zero_zero_eq_exp`, `PaperLib.Matrix.choleskySzegoInverse_eq_tsum_opuc_coeff`, `PaperLib.Matrix.tendsto_choleskySzegoInverse_add_left`.
- `PaperLib.Matrix.hasSum_choleskySzegoInverse_mul_pow`, `PaperLib.Matrix.hasSum_toeplitzMoment_mul_choleskySzegoInverse`, `PaperLib.Matrix.hasSum_choleskySzegoInverse_mul_toeplitzMoment`.

**Literature-linked results**

- *theorem, close match* — Semi-infinite Toeplitz moment matrices, Cholesky-Szegő inverse built from reciprocal outer Taylor coefficients, OPUC kernel expansion, diagonal asymptotics, and two-sided infinite matrix inversion. (13 declarations; Baxter 1963; Kailath, Vieira & Morf 1978)

**Sources**: [Böttcher & Silbermann 2006](https://doi.org/10.1007/3-540-32436-4), *Analysis of Toeplitz Operators*; [Grenander & Szego 1958](https://doi.org/10.1525/9780520355408), *Toeplitz Forms and Their Applications*; [Baxter 1963](https://doi.org/10.1215/ijm/1255637484), *A norm inequality for a “finite-section” Wiener-Hopf equation*; [Kailath, Vieira & Morf 1978](https://doi.org/10.1137/1020006), *Inverses of Toeplitz Operators, Innovations, and Orthogonal Polynomials*


### Multivariate Fourier Boxes, Fourier Coefficients, and Trigonometric Approximation

`PaperLib.Analysis.Toeplitz.TorusFourier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Toeplitz/TorusFourier.lean) · 67 public theorems · 16 definitions · 1,030 lines

This module provides reusable foundations for multivariate Fourier analysis on `[-\pi, \pi]^k`, its bridge to `UnitAddTorus (Fin k)`, tensor-product symbols, and $L^1$ trigonometric polynomial approximation over `ℂ` and `ℝ`.

**Main declarations**

- **Fourier boxes and periodicity (`MeasureTheory`)**: `MeasureTheory.symmPiBox`, `MeasureTheory.torusIocBox`, `MeasureTheory.posPiBox`, `MeasureTheory.IsPeriodPi2`, `MeasureTheory.periodicExtendBox`, `MeasureTheory.integral_posPiBox_eq_symmPiBox`, `MeasureTheory.integrableOn_posPiBox_iff_symmPiBox`, `MeasureTheory.boxToUnitAddTorus`, `MeasureTheory.integral_symmPiBox_comp_boxToUnitAddTorus`, and `MeasureTheory.integrableOn_symmPiBox_comp_boxToUnitAddTorus_iff`.
- **Fourier coefficients, tensor products, and trigonometric approximation (`MeasureTheory`)**: `MeasureTheory.torusFourierCoeff`, `MeasureTheory.torusFourierCoeffPos`, `MeasureTheory.fourierCoeff1D`, `MeasureTheory.tensorProdFun`, `MeasureTheory.HasRealFourierCoeffs`, `MeasureTheory.boxFreqSet`, `MeasureTheory.IsTrigPolyDeg`, `MeasureTheory.ae_eq_of_forall_torusFourierCoeff_eq`, and `MeasureTheory.exists_trigPoly_realCoeffs_tendsto_L1`.

**Literature-linked results**

- *theorem, close match* — Establishes Plancherel/Parseval consistency, Fourier coefficient uniqueness almost everywhere, and L^1 approximation by real trigonometric polynomials. (67 declarations; Zygmund 2003; Rudin 1959)

**Sources**: [Katznelson 2004](https://doi.org/10.1017/cbo9781139165372), *An Introduction to Harmonic Analysis*; [Rudin 1990](https://doi.org/10.1002/9781118165621), *Fourier Analysis on Groups*; [Zygmund 2003](https://doi.org/10.1017/cbo9781316036587), *Trigonometric Series*; [Rudin 1959](https://doi.org/10.1090/s0002-9939-1959-0116184-5), *Some Theorems on Fourier Coefficients*


### Spectral Theory of Tridiagonal Toeplitz Matrices

`PaperLib.Analysis.Toeplitz.Tridiagonal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Toeplitz/Tridiagonal.lean) · 32 public theorems · 2 definitions · 827 lines

This module develops the closed-form DST-I diagonalization, ordered real spectra, definiteness criteria, complex characteristic polynomials, and zero-diagonal PSD projection obstructions for tridiagonal Toeplitz matrices `(n; 1; σ₁, δ, τ₁)`:

- **Tridiagonal Toeplitz API (`Matrix.tridiagToeplitz`)**: specialization of `Matrix.bandedToeplitz` at bandwidth `k = 1`, entrywise `@[simp]` evaluation, transpose, identity-shift laws, and the Laplacian decomposition `(n; 1; s, δ, s) = (δ + 2 s) • 1 - s • poissonTridiag n`.
- **DST-I diagonalization and exact spectrum (`Matrix.tridiagSymmEig`)**: `(n; 1; s, δ, s) = Q_n * diagonal (fun j ↦ δ + 2 s cos((j + 1) π / (n + 1))) * Q_n`, giving decreasing ordered eigenvalues `δ + 2 |s| cos((j + 1) π / (n + 1))`, strict decrease when `s ≠ 0`, and sharp `PosSemidef` / `PosDef` thresholds `2 |s| cos(π / (n + 1)) ≤ δ` (`< δ`).
- **Complex characteristic polynomial**: for any `σ₁, δ, τ₁, s : ℂ` with `s² = σ₁ τ₁`, `(n; 1; σ₁, δ, τ₁).charpoly = ∏ j, (X - C (δ + 2 s cos((j + 1) π / (n + 1))))`.
- **Zero-diagonal spectra and PSD projection obstructions**: spectral negation symmetry `λ_{n-1-j} = -λ_j`, middle zero for odd `n` vs nonvanishing for even `n`, exact negative-part Frobenius energy `(n - 1) s²`, impossibility of realizing `(n; 1; s, 0, s)_+` as a symmetric tridiagonal Toeplitz spectrum for `3 ≤ n` (`s ≠ 0`), and the `n = 2` witness `(2; 1; s, 0, s)_+ = (2; 1; s / 2, |s| / 2, s / 2)`.

**Main declarations**

- `Matrix.tridiagToeplitz`, `Matrix.tridiagToeplitz_def`, `Matrix.bandedToeplitz_one_eq_tridiagToeplitz`.
- `Matrix.tridiagToeplitz_symm_eq_dstOneMatrix_mul_diagonal`, `Matrix.isHermitian_tridiagToeplitz_symm`.
- `Matrix.tridiagSymmEig`, `Matrix.antitone_tridiagSymmEig`, `Matrix.strictAnti_tridiagSymmEig`, `Matrix.charpoly_tridiagToeplitz_symm`, `Matrix.eigenvalues₀_tridiagToeplitz_symm`.
- `Matrix.posSemidef_tridiagToeplitz_iff`, `Matrix.posDef_tridiagToeplitz_iff`, `Matrix.charpoly_tridiagToeplitz_complex`.
- `Matrix.eigenvalues₀_tridiagToeplitz_zero_diag_rev`, `Matrix.eigenvalues₀_tridiagToeplitz_zero_diag_mid`, `Matrix.eigenvalues₀_tridiagToeplitz_zero_diag_ne_zero`, `Matrix.sum_neg_sq_eigenvalues_tridiagToeplitz_zero_diag`, `Matrix.psdDist_tridiagToeplitz_zero_diag_sq`, `Matrix.not_exists_tridiagToeplitz_eigenvalues₀_eq_posSemidefPart_zero_diag`, `Matrix.posSemidefPart_tridiagToeplitz_two_zero_diag`.

**Literature-linked results**

- *theorem, close match* — Proves closed-form sine-transform diagonalization, strict eigenvalue ordering, definiteness criteria, and absence of non-trivial zero-diagonal PSD Toeplitz projections. (32 declarations; Noschese, Pasquini & Reichel 2012; Bini & Capovani 1983)

**Sources**: [Meyer 2000](https://doi.org/10.1137/1.9780898719512), *Matrix Analysis and Applied Linear Algebra*; [Noschese, Pasquini & Reichel 2012](https://doi.org/10.1002/nla.1811), *Tridiagonal Toeplitz matrices: properties and novel applications*; [Böttcher & Grudsky 2005](https://doi.org/10.1137/1.9780898717853), *Spectral Properties of Banded Toeplitz Matrices*; [Bini & Capovani 1983](https://doi.org/10.1016/0024-3795(83)80009-3), *Spectral and computational properties of band symmetric toeplitz matrices*


### Bounded Tridiagonal Toeplitz Operators on $\ell^2(\mathbb{N})$

`PaperLib.Analysis.Toeplitz.TridiagonalOperator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Toeplitz/TridiagonalOperator.lean) · 29 public theorems · 7 definitions · 719 lines

This module develops the bounded unilateral shift operators and symmetric tridiagonal Toeplitz operators on the Hilbert sequence space $\ell^2(\mathbb{N}; \mathbb{K})$ (`lp (fun _ : ℕ ↦ 𝕜) 2` for `[RCLike 𝕜]`), computes the exact spectrum of `tridiagToeplitzOp ℂ δ s`, and establishes density of the finite-truncation matrix eigenvalues `Matrix.tridiagSymmEig` in the limiting spectral interval.

**Main declarations**

- `lp.rightShiftCLM`, `lp.isometry_rightShiftCLM`, `lp.norm_rightShiftCLM_apply`, `lp.norm_rightShiftCLM_le`, `lp.norm_rightShiftCLM`, `lp.rightShiftCLM_single`.
- `lp.leftShiftCLM`, `lp.norm_leftShiftCLM_apply_le`, `lp.norm_leftShiftCLM_le`, `lp.norm_leftShiftCLM`, `lp.leftShiftCLM_single_zero`, `lp.leftShiftCLM_single_succ`.
- `lp.inner_rightShiftCLM_eq_inner_leftShiftCLM`, `lp.adjoint_rightShiftCLM`, `lp.adjoint_leftShiftCLM`, `lp.leftShiftCLM_comp_rightShiftCLM`.
- `lp.tridiagToeplitzOp`, `lp.tridiagToeplitzOp_def`, `lp.tridiagToeplitzOp_apply_coeff`, `lp.tridiagToeplitzOp_zero_offdiag`, `lp.tridiagToeplitzOp_single_zero_offdiag`, `lp.inner_single_tridiagToeplitzOp_single`, `lp.isSelfAdjoint_tridiagToeplitzOp`, `lp.norm_tridiagToeplitzOp_sub_smul_le`.
- `lp.spectrum_tridiagToeplitzOp`, `lp.dense_tridiagSymmEig_Icc`.

**Literature-linked results**

- *theorem, close match* — Proves adjoint duality of shifts, self-adjointness and norm bounds of tridiagToeplitzOp, and identifies its continuous spectrum with finite-matrix eigenvalue limits. (29 declarations; Böttcher & Grudsky 2005; Noschese, Pasquini & Reichel 2012)

**Sources**: [Yosida 1965](https://doi.org/10.1007/978-3-642-52814-9), *Functional Analysis*; [Böttcher & Grudsky 2005](https://doi.org/10.1137/1.9780898717853), *Spectral Properties of Banded Toeplitz Matrices*; [Zhu 1995](https://doi.org/10.1007/bf01299971), *Hyponormal Toeplitz operators with polynomial symbols*; [Noschese, Pasquini & Reichel 2012](https://doi.org/10.1002/nla.1811), *Tridiagonal Toeplitz matrices: properties and novel applications*


### Two-Off-Diagonal Toeplitz Matrices, Diagonal Similarity, and Reduced Spectral Blocks

`PaperLib.Analysis.Toeplitz.TwoOffDiagonals` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Toeplitz/TwoOffDiagonals.lean) · 23 public theorems · 13 definitions · 628 lines

Flags: 3 formalization caveats · states conjecture(s)

This module develops exact algebraic, similarity, and combinatorially reduced spectral theory for finite Toeplitz matrices `T_n(g_{r,s})` generated by two-off-diagonal symbols `g_{r,s}(θ) = e^{i r θ} + e^{-i s θ}` (`1 ≤ r ≤ s`):

- **Two-off-diagonal Fourier symbols and shifted binomial Toeplitz factors**: `Matrix.twoOffDiagCoeff`, `Matrix.twoOffDiagSymbol`, `Matrix.shiftBinomialCoeff` (the Fourier coefficients `binom(m, k + 1)` of `e^{-i θ} (1 + e^{i θ})^m`), and `Matrix.upperBidiagInv` (the explicit alternating upper-triangular inverse of `T_m(e^{-i θ}(1 + e^{i θ}))` over `ℤ`).
- **Diagonal scaling similarity of Toeplitz matrices**: `Matrix.conj_diagonal_pow_toeplitz` and `Matrix.charpoly_conj_diagonal_pow_toeplitz`, proving that conjugating `Matrix.toeplitz n c` by `diagonal (fun i ↦ (u : R) ^ i.1)` for a unit `u : Rˣ` rescales the `k`-th diagonal by `u^k` and preserves the characteristic polynomial.
- **Symmetric tridiagonal case `r = s = 1`**: `Matrix.toeplitz_twoOffDiagCoeff_one_one` and `Matrix.charpoly_toeplitz_twoOffDiag_one_one`, identifying `T_n(g_{1,1})` with `Matrix.tridiagToeplitz n 1 0 1` and factoring its characteristic polynomial as `∏ j : Fin n, (X - C (2 cos((j + 1) π / (n + 1))))`.
- **Index matrices `ℳ, 𝒫`, reduced matrices `B_{n_σ}^{n,r,s}`, and the Ekström–Meadon conjecture**: `Matrix.toeplitzTwoOffDiagPerm`, `Matrix.bijective_toeplitzTwoOffDiagPerm`, `Matrix.toeplitzTwoOffDiagM`, `Matrix.toeplitzTwoOffDiagP`, `Matrix.sum_toeplitzTwoOffDiagM_add_P` (`∑_k (ℳ_{i,k} + 𝒫_{i,k}) = r + s`), `Matrix.toeplitzTwoOffDiagFactor`, `Matrix.toeplitzTwoOffDiagRawBlock`, `Matrix.toeplitzTwoOffDiagReducedMatrix`, and the open spectral conjecture `Matrix.EkstromMeadonTwoOffDiagonalConjecture` (Ekström–Meadon, 2023).

**Main declarations**

- `Matrix.twoOffDiagCoeff`, `Matrix.twoOffDiagSymbol`, `Matrix.shiftBinomialCoeff`, `Matrix.upperBidiagInv`.
- `Matrix.conj_diagonal_pow_toeplitz`, `Matrix.charpoly_conj_diagonal_pow_toeplitz`.
- `Matrix.toeplitz_twoOffDiagCoeff_one_one`, `Matrix.charpoly_toeplitz_twoOffDiag_one_one`.
- `Matrix.toeplitzTwoOffDiagPerm`, `Matrix.bijective_toeplitzTwoOffDiagPerm`, `Matrix.toeplitzTwoOffDiagM`, `Matrix.toeplitzTwoOffDiagP`, `Matrix.sum_toeplitzTwoOffDiagM_add_P`.
- `Matrix.toeplitzTwoOffDiagFactor`, `Matrix.toeplitzTwoOffDiagRawBlock`, `Matrix.toeplitzTwoOffDiagReducedMatrix`, `Matrix.EkstromMeadonTwoOffDiagonalConjecture`.

**Literature-linked results**

- *conjecture, close match* — Formalizes the Ekstrom-Meadon conjecture asserting positive real roots of reduced integer blocks and characteristic polynomial factorization for two-off-diagonal Toeplitz matrices. (1 declaration; Beam & Warming 1993; Duits & Kuijlaars 2008)
- *theorem, close match* — Proves exact inversion of unit upper bidiagonal binomial factors, diagonal similarity reductions, and definitional unfolding lemmas. (23 declarations; Beam & Warming 1993; Bini & Meini 1999)

**Sources**: [Böttcher & Grudsky 2005](https://doi.org/10.1137/1.9780898717853), *Spectral Properties of Banded Toeplitz Matrices*; [Beam & Warming 1993](https://doi.org/10.1137/0914059), *The Asymptotic Spectra of Banded Toeplitz and Quasi-Toeplitz Matrices*; [Duits & Kuijlaars 2008](https://doi.org/10.1137/070687141), *An Equilibrium Problem for the Limiting Eigenvalue Distribution of Banded Toeplitz Matrices*; [Bini & Meini 1999](https://doi.org/10.1137/s0895479897324585), *Effective Methods for Solving Banded Toeplitz Systems*


### Orthonormal Polynomials on the Unit Circle, Szegő's Kernel Theorem, and Weighted Hardy Spaces

`PaperLib.Analysis.Toeplitz.UnitCirclePolynomials` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Toeplitz/UnitCirclePolynomials.lean) · 117 public theorems · 21 definitions · 1,498 lines

Flags: 3 formalization caveats

Unit-circle weighted polynomial inner products `PaperLib.Polynomial.unitCircleInner`, orthonormal and canonical Szegő polynomial sequences `PaperLib.Polynomial.IsUnitCircleOrthonormal` and `PaperLib.Polynomial.IsCanonicalSzegoOPUC`, degree-`n` Szegő reversed polynomials `PaperLib.Polynomial.szegoReverse`, Christoffel–Darboux kernel `PaperLib.Polynomial.szegoChristoffelDarbouxKernel`, Gram–Schmidt construction `PaperLib.Polynomial.szegoOPUC`, Szegő's reproducing-kernel theorem on the open unit disc, and the weighted Hardy reproducing-kernel Hilbert space `PaperLib.SzegoToeplitz.WeightedHardySpace`.

**Main definitions**

- `PaperLib.Polynomial.unitCircleInner`, `PaperLib.Polynomial.unitCircleNormSq`, `PaperLib.Polynomial.unitCircleNorm`, `PaperLib.Polynomial.IsUnitCircleOrthonormal`, `PaperLib.Polynomial.IsCanonicalSzegoOPUC`, `PaperLib.Polynomial.szegoReverse`, `PaperLib.Polynomial.szegoChristoffelDarbouxKernel`, `PaperLib.Polynomial.monicSzegoOPUC`, `PaperLib.Polynomial.szegoOPUC`, `PaperLib.Polynomial.polyHardy`, `PaperLib.SzegoToeplitz.WeightedHardySpace`, `PaperLib.SzegoToeplitz.weightedHardyKernel`.

**Main results**

- `PaperLib.Polynomial.isCanonicalSzegoOPUC_szegoOPUC`, `PaperLib.Polynomial.eq_szegoOPUC_of_isCanonicalSzegoOPUC`, `PaperLib.Polynomial.szegoChristoffelDarbouxKernel_eq_szegoOPUC`, `PaperLib.Polynomial.hasSum_eval_mul_conj_eval_of_isUnitCircleOrthonormal`, `PaperLib.Polynomial.hasSum_coeff_mul_conj_coeff_of_isUnitCircleOrthonormal`, `PaperLib.SzegoToeplitz.inner_weightedHardyKernel`, `PaperLib.SzegoToeplitz.hasSum_hilbertBasis_eval_mul_conj_eval`.

**Literature-linked results**

- *theorem, close match* — Weighted unit-circle polynomial inner product, Szegő reversed polynomials, Christoffel-Darboux kernel, and Gram-Schmidt construction and uniqueness of canonical orthonormal polynomials on the unit circle. (84 declarations; Baxter 1961; Kailath, Vieira & Morf 1978)
- *theorem, close match* — Isometric Hardy-space embedding of unit-circle orthonormal polynomials, Szegő reproducing-kernel series identity on the open unit disc, and weighted Hardy reproducing-kernel Hilbert space. (33 declarations; Garabedian 1949; Kailath, Vieira & Morf 1978)

**Sources**: [Simon 2005](https://doi.org/10.1090/coll/054.2), *Orthogonal Polynomials on the Unit Circle*; [Grenander & Szego 1958](https://doi.org/10.1525/9780520355408), *Toeplitz Forms and Their Applications*; [Rosenblum & Rovnyak 1994](https://doi.org/10.1007/978-3-0348-8520-1), *Topics in Hardy Classes and Univalent Functions*; [Baxter 1961](https://doi.org/10.1016/0022-247x(61)90033-6), *Polynomials defined by a difference system*; [Kailath, Vieira & Morf 1978](https://doi.org/10.1137/1020006), *Inverses of Toeplitz Operators, Innovations, and Orthogonal Polynomials*; [Garabedian 1949](https://doi.org/10.1090/s0002-9947-1949-0032747-8), *Schwarz's lemma and the Szegö kernel function*


### Unit Lower-Triangular Toeplitz Matrices and Forward Substitution

`PaperLib.Analysis.Toeplitz.UnitLowerTriangular` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Toeplitz/UnitLowerTriangular.lean) · 14 public theorems · 2 definitions · 272 lines

This module develops unit lower-triangular Toeplitz matrices over general pointed rings and commutative rings together with their recursive forward-substitution linear solver, inside `namespace Matrix`.

**Main declarations**

- `Matrix.lowerUnitriangularToeplitz`, `Matrix.lowerUnitriangularToeplitz_def`, `Matrix.lowerUnitriangularToeplitz_apply`: the $T \times T$ unit lower-triangular Toeplitz matrix $M_T$ with $M_{i, i} = 1$, $M_{i, j} = \alpha(i - j + 1)$ for $j < i$, and $M_{i, j} = 0$ for $i < j$.
- `Matrix.isToeplitz_lowerUnitriangularToeplitz`, `Matrix.isLowerTriangular_lowerUnitriangularToeplitz`, `Matrix.lowerUnitriangularToeplitz_diag`: structural characterizations as Toeplitz and lower-triangular matrices with unit diagonal entries.
- `Matrix.det_lowerUnitriangularToeplitz`, `Matrix.isUnit_det_lowerUnitriangularToeplitz`: unit determinant $\det(M_T) = 1$ and invertibility over any commutative ring.
- `Matrix.lowerUnitriangularForwardSub`, `Matrix.lowerUnitriangularForwardSub_def`, `Matrix.lowerUnitriangularForwardSub_zero`, `Matrix.lowerUnitriangularForwardSub_one`, `Matrix.lowerUnitriangularForwardSub_two`: recursive forward substitution and closed-form low-order expansions.
- `Matrix.lowerUnitriangularToeplitz_mulVec_forwardSub`, `Matrix.lowerUnitriangularToeplitz_mulVec_eq_iff`: forward-substitution correctness and uniqueness of the solution to $M_T \mathbf{x} = \boldsymbol{\beta}$.
- `Matrix.exists_lowerUnitriangularToeplitz_witness_three`: concrete $3 \times 3$ non-trivial witness over $\mathbb{R}$.

**Literature-linked results**

- *theorem, close match* — Proves determinant 1, group closure under multiplication, explicit polynomial inversion, and exact equivalence between Tx = b and forward substitution. (14 declarations; Vecchio 2003; Bitmead & Anderson 1980)

**Sources**: [Meyer 2000](https://doi.org/10.1137/1.9780898719512), *Matrix Analysis and Applied Linear Algebra*; [Vecchio 2003](https://doi.org/10.1137/s0895479801396762), *A Bound for the Inverse of a Lower Triangular Toeplitz Matrix*; [Trench 1964](https://doi.org/10.1137/0112045), *An Algorithm for the Inversion of Finite Toeplitz Matrices*; [Bitmead & Anderson 1980](https://doi.org/10.1016/0024-3795(80)90161-5), *Asymptotically fast solution of toeplitz and related systems of linear equations*


### Carathéodory–Fejér Vandermonde Decomposition of Hermitian Toeplitz Matrices

`PaperLib.Analysis.Toeplitz.VandermondeDecomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Toeplitz/VandermondeDecomposition.lean) · 28 public theorems · 3 definitions · 1,459 lines

This module develops the Carathéodory–Fejér Vandermonde representation, noise-plus-Vandermonde decomposition, and sub-full-rank uniqueness theory for complex positive semidefinite Toeplitz matrices `T : Matrix (Fin n) (Fin n) ℂ`:

- **First-row Hermitian Toeplitz constructor (`Matrix.toeplitzFromFirstRow`)**: constructs the `n × n` Toeplitz matrix with first row `v : Fin n → ℂ` and conjugate-symmetric lower triangle, together with entrywise `@[simp, grind =]` formulas, Hermitian characterization, reconstruction from `T.IsToeplitz` and `T.IsHermitian`, and leading principal submatrix compression.
- **Steering vectors, unit-circle phase parametrization, and Vandermonde rank**: `Matrix.toeplitzSteeringVec n z = fun i ↦ z ^ (i : ℕ)`, rank-1 Toeplitz and PSD identities on the unit circle `‖z‖ = 1`, unique phase parametrization `u ↦ Complex.exp (-u * π * I)` on `Set.Ico (-1 : ℝ) 1`, full column rank of rectangular Vandermonde matrices for `r ≤ n` distinct nodes, `PosDef` for `r = n` positive weights, and non-`PosDef` for `r < n`.
- **Carathéodory–Fejér decomposition and uniqueness**:
- `Matrix.exists_vandermonde_decomposition_of_not_posDef`: every singular PSD Toeplitz matrix of order `n > 0` decomposes into `r < n` positive-weighted rank-1 steering outer products at distinct unit-circle nodes.
- `Matrix.exists_vandermonde_decomposition`: every PSD Toeplitz matrix of order `n > 0` decomposes into `r ≤ n` positive-weighted rank-1 steering outer products at distinct unit-circle nodes.
- `Matrix.exists_noise_plus_vandermonde_decomposition`: noise-plus-Vandermonde decomposition `T = λ • 1 + ∑_{k < r} p_k • a(z_k) a(z_k)^*` with `0 ≤ λ` and `r < n`.
- `Matrix.vandermonde_decomposition_unique`: uniqueness up to permutation of nodes and weights whenever `r₁ < n` and `r₂ < n`, together with `Fin 2` rank-1, noise-plus-Vandermonde, and full-rank non-uniqueness witnesses.

**Main declarations**

- `Matrix.toeplitzFromFirstRow`, `Matrix.toeplitzFromFirstRow_def`, `Matrix.toeplitzFromFirstRow_apply_le`, `Matrix.toeplitzFromFirstRow_apply_lt`, `Matrix.toeplitzFromFirstRow_diag`, `Matrix.isToeplitz_toeplitzFromFirstRow`, `Matrix.isHermitian_toeplitzFromFirstRow_iff`, `Matrix.eq_toeplitzFromFirstRow_of_isToeplitz_of_isHermitian`, `Matrix.toeplitzFromFirstRow_submatrix`.
- `Matrix.toeplitzSteeringVec`, `Matrix.toeplitzSteeringVec_def`, `Matrix.toeplitzSteeringVec_apply`, `Matrix.isToeplitz_vecMulVec_toeplitzSteeringVec`, `Matrix.vecMulVec_toeplitzSteeringVec_eq_toeplitzFromFirstRow`, `Matrix.posSemidef_smul_vecMulVec_toeplitzSteeringVec`, `Matrix.isToeplitz_sum_smul_vecMulVec_toeplitzSteeringVec`, `Matrix.posSemidef_sum_smul_vecMulVec_toeplitzSteeringVec`.
- `Matrix.norm_exp_neg_pi_mul_I`, `Matrix.injOn_exp_neg_pi_mul_I`, `Matrix.existsUnique_mem_Ico_exp_neg_pi_mul_I`.
- `Matrix.vandermonde_mulVec_injective`, `Matrix.posDef_sum_vecMulVec_toeplitzSteeringVec_of_card_eq`, `Matrix.not_posDef_sum_vecMulVec_toeplitzSteeringVec_of_lt`.
- `Matrix.exists_vandermonde_decomposition_of_not_posDef`, `Matrix.exists_vandermonde_decomposition`, `Matrix.exists_noise_plus_vandermonde_decomposition`, `Matrix.vandermonde_decomposition_unique`.
- `Matrix.vandermonde_rankOne_finTwo_witness`, `Matrix.noisePlusVandermonde_identity_finTwo_witness`, `Matrix.vandermonde_nonunique_fullRank_finTwo_witness`.

**Literature-linked results**

- *theorem, close match* — Establishes existence of Caratheodory-Fejer representations, uniqueness in the sub-full-rank regime, and non-uniqueness witnesses at full rank. (28 declarations; Yang, Xie & Stoica 2016; Dym 1989)

**Sources**: [Horn & Johnson 1985](https://doi.org/10.1017/cbo9780511810817), *Matrix Analysis*; [Yang, Xie & Stoica 2016](https://doi.org/10.1109/tit.2016.2553041), *Vandermonde Decomposition of Multilevel Toeplitz Matrices With Application to Multidimensional Super-Resolution*; [Kailath, Vieira & Morf 1978](https://doi.org/10.1137/1020006), *Inverses of Toeplitz Operators, Innovations, and Orthogonal Polynomials*; [Dym 1989](https://doi.org/10.1007/bf01196878), *On Hermitian block Hankel matrices, matrix polynomials, the Hamburger moment problem, interpolation and maximum entropy*


### Vector-Valued Hardy Spaces, Operator-Valued Toeplitz Operators, and Block Diagonalization

`PaperLib.Analysis.Toeplitz.VectorHardy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Toeplitz/VectorHardy.lean) · 49 public theorems · 11 definitions · 1,067 lines

This module develops vector-valued Hardy spaces `H²(𝕋; E)`, operator-valued Toeplitz operators for strongly measurable essentially bounded operator fields, matrix-symbol block Toeplitz operators, and simultaneous unitary DFT diagonalization of row-circulant block Toeplitz operators under `namespace PaperLib.BlockToeplitz`:

1. **Vector-valued Hardy space `H²(E)`**:
- `PaperLib.BlockToeplitz.vecHardySubmodule` and `PaperLib.BlockToeplitz.VecHardySpace`: the closed Hardy subspace of `L²(UnitAddCircle, E)` consisting of functions with vanishing negative Fourier coefficients, identified unitarily with `TauCeti.HardySpace` for `E = ℂ` (`PaperLib.BlockToeplitz.vecHardyComplexEquiv`), and stable under postcomposition by continuous linear maps (`PaperLib.BlockToeplitz.compLpL_mem_vecHardySubmodule`).
2. **Operator-valued Toeplitz operators**:
- `PaperLib.BlockToeplitz.vecToeplitz`: compression of a strongly measurable essentially bounded operator field `Φ : UnitAddCircle → E →L[ℂ] E` (`strongDecomposableOp`) to `VecHardySpace E`, with linearity, adjoint, essential-supremum norm bound, and constant-symbol formulas.
3. **Matrix-symbol block Toeplitz operators and unitary diagonalization**:
- `PaperLib.BlockToeplitz.matrixOpField` and `PaperLib.BlockToeplitz.blockToeplitz`: matrix-symbol block Toeplitz operators on `VecHardySpace (EuclideanSpace ℂ (Fin n))`, canonical unitary identifications `PaperLib.BlockToeplitz.vecHardyFinEquiv` and `PaperLib.BlockToeplitz.vecHardyFinTwoEquiv`, diagonal and `2 × 2` block formulas, and unitary DFT diagonalization of row-circulant block Toeplitz operators (`PaperLib.BlockToeplitz.unitaryConj_blockToeplitz_rowCirculant`).

**Main definitions**

- `PaperLib.BlockToeplitz.vecHardySubmodule`: the Hardy submodule `H²(E)` of `L²(UnitAddCircle, E)` with vanishing negative Fourier coefficients.
- `PaperLib.BlockToeplitz.VecHardySpace`: the vector-valued boundary Hardy Hilbert space `H²(E)`.
- `PaperLib.BlockToeplitz.vecHardyComplexEquiv`: canonical unitary equivalence identifying `VecHardySpace ℂ` with `TauCeti.HardySpace`.
- `PaperLib.BlockToeplitz.vecToeplitz`: operator-valued Toeplitz operator on `VecHardySpace E`.
- `PaperLib.BlockToeplitz.matrixOpField`: strongly measurable operator field induced by a matrix of `L∞` scalar symbols.
- `PaperLib.BlockToeplitz.blockToeplitz`: block Toeplitz operator on `VecHardySpace (EuclideanSpace ℂ (Fin n))`.
- `PaperLib.BlockToeplitz.vecHardyFinEquiv`: canonical unitary equivalence between `VecHardySpace (EuclideanSpace ℂ (Fin n))` and `lp (fun _ : Fin n ↦ HardySpace) 2`.
- `PaperLib.BlockToeplitz.vecHardyFinTwoEquiv`: canonical unitary equivalence between `VecHardySpace (EuclideanSpace ℂ (Fin 2))` and `WithLp 2 (HardySpace × HardySpace)`.
- `PaperLib.BlockToeplitz.vecHardyUnitaryOfMatrix`: unitary operator on `VecHardySpace (EuclideanSpace ℂ (Fin n))` induced pointwise by a unitary matrix.
- `PaperLib.BlockToeplitz.circulantSymbolEigenvalues`: `k`-th eigenvalue symbol of a row-circulant `n × n` `L∞` symbol matrix.

**Main results**

- `PaperLib.BlockToeplitz.isClosed_vecHardySubmodule`: closedness of `vecHardySubmodule E`.
- `PaperLib.BlockToeplitz.compLpL_mem_vecHardySubmodule`: preservation of vector Hardy membership under postcomposition by continuous linear maps.
- `PaperLib.BlockToeplitz.adjoint_vecToeplitz`, `PaperLib.BlockToeplitz.norm_vecToeplitz_le`, `PaperLib.BlockToeplitz.coe_vecToeplitz_const_apply`: adjoint, operator-norm bound, and constant-symbol action of `vecToeplitz`.
- `PaperLib.BlockToeplitz.isStronglyMeasurableOpField_matrixOpField`, `PaperLib.BlockToeplitz.adjoint_blockToeplitz`, `PaperLib.BlockToeplitz.blockToeplitz_const`: strong measurability, adjoint, and constant-symbol formula for `blockToeplitz`.
- `PaperLib.BlockToeplitz.vecHardyFinEquiv_blockToeplitz_apply`, `PaperLib.BlockToeplitz.unitaryConj_blockToeplitz_diagonal`, `PaperLib.BlockToeplitz.unitaryConj_blockToeplitz_finTwo`: coordinate, diagonal, and `2 × 2` block-operator formulas for `blockToeplitz`.
- `PaperLib.BlockToeplitz.unitaryConj_blockToeplitz_rowCirculant`: simultaneous unitary DFT diagonalization of row-circulant block Toeplitz operators.

**Literature-linked results**

- *theorem, close match* — Proves closedness and scalar identification of vector Hardy spaces, algebraic, adjoint, and norm properties of operator-valued and matrix-symbol block Toeplitz operators, unitary block decompositions, and simultaneous unitary DFT diagonalization of row-circulant block Toeplitz operators. (50 declarations; Sz.-Nagy, Foias, Bercovici & Kérchy 2010; Böttcher & Silbermann 2006; Halmos & Brown 1964; Gray 2005)

**Sources**: [Sz.-Nagy, Foias, Bercovici & Kérchy 2010](https://doi.org/10.1007/978-1-4419-6094-8), *Harmonic Analysis of Operators on Hilbert Space*; [Böttcher & Silbermann 2006](https://doi.org/10.1007/3-540-32436-4), *Analysis of Toeplitz Operators*; [Halmos & Brown 1964](https://doi.org/10.1515/crll.1964.213.89), *Algebraic Properties of Toeplitz operators.*; [Gray 2005](https://doi.org/10.1561/9781933019680), *Toeplitz and Circulant Matrices: A Review*


### Widom Block-Matrix Inversion and Quantitative Corner Asymptotics

`PaperLib.Analysis.Toeplitz.WidomInverse` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Toeplitz/WidomInverse.lean) · 24 public theorems · 7 definitions · 1,071 lines

Flags: 1 formalization caveat

Under standard Lean axioms, this module develops Widom's nine-block approximate inverse identity for finite principal submatrices under simultaneous LU and UL factorizations (`approxInv`, `widom_block_approx_inv_eq`) and quantitative asymptotic inversion bounds in max-row-sum operator norm and entrywise `ℓ¹` norm (`widom_residual_bound`, `widom_asymptotic_inverse_poly`, `widom_asymptotic_inverse`, `widom_asymptotic_upper_left`, `widom_asymptotic_lower_right`).

**Main declarations**

- `PaperLib.Widom.blockMul2332`, `PaperLib.Widom.blockMul2112`, `PaperLib.Widom.approxInv`, `PaperLib.Widom.errTerm1`, `PaperLib.Widom.errTerm2`, `PaperLib.Widom.widom_block_approx_inv_eq`: Widom's nine-block approximate inverse identity on the principal submatrix indexed by `[a, b - 1]`.
- `PaperLib.Widom.maxRowSumNorm`, `PaperLib.Widom.entryL1Norm`, `PaperLib.Widom.widom_residual_bound`, `PaperLib.Widom.widom_asymptotic_inverse_poly`, `PaperLib.Widom.widom_asymptotic_inverse`, `PaperLib.Widom.widom_asymptotic_upper_left`, `PaperLib.Widom.widom_asymptotic_lower_right`: quantitative residual bounds, eventual invertibility and operator-norm asymptotic inversion, and corner approximations.

**Sources**: [Widom 1974](https://doi.org/10.1016/0001-8708(74)90072-3), *Asymptotic behavior of block Toeplitz matrices and determinants*; [Widom 1976](https://doi.org/10.1016/0001-8708(76)90113-4), *Asymptotic behavior of block Toeplitz matrices and determinants. II*; [Böttcher & Silbermann 1990](https://doi.org/10.1007/978-3-662-02652-6), *Analysis of Toeplitz Operators*; [Nikolski 2019](https://doi.org/10.1017/9781108182577), *Toeplitz Matrices and Operators*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*


### Wiener-Class Symmetric Toeplitz Matrices, Gray's Equivalence, and Szegő Limit Theorems

`PaperLib.Analysis.Toeplitz.WienerSzego` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Toeplitz/WienerSzego.lean) · 42 public theorems · 5 definitions · 1,330 lines

This module develops the spectral theory, Gray's asymptotic equivalence, and Szegő's first and log-determinant limit theorems for real symmetric Toeplitz matrices generated by Wiener-class Fourier coefficient sequences `f : ℕ → ℝ` (`Summable (fun k ↦ |f k|)`):

- **Wiener-class symmetric Toeplitz matrices (`Matrix.symmToeplitz`, `Matrix.wienerSymbol`)**: exact finite-order identification with banded Toeplitz matrices `Matrix.symmToeplitz_eq_bandedToeplitz_of_le`, Rayleigh quotient integral identity `Matrix.dotProduct_symmToeplitz_eq_integral_wienerSymbol`, two-sided quadratic-form and eigenvalue enclosures `Matrix.mul_dotProduct_le_dotProduct_symmToeplitz` and `Matrix.eigenvalues₀_symmToeplitz_mem_Icc`, Schur operator norm bound `Matrix.l2OpNorm_symmToeplitz_le`, positive definiteness `Matrix.posDef_symmToeplitz`, and uniform inverse operator norm bound `Matrix.l2OpNorm_symmToeplitz_inv_le`.
- **Gray's asymptotic equivalence (`Matrix.IsAsympEquiv`)**: equivalence relation, closure under linear combinations, matrix products (`Matrix.IsAsympEquiv.mul`), powers (`Matrix.IsAsympEquiv.pow`), and uniformly bounded inverses (`Matrix.IsAsympEquiv.inv`), normalized trace convergence `Matrix.tendsto_div_card_trace_of_isAsympEquiv`, and Gray's theorem `Matrix.isAsympEquiv_symmToeplitz_circulantOfGrid` (with inverse version `Matrix.isAsympEquiv_symmToeplitz_inv_circulantOfGrid_inv`).
- **Szegő's limit theorems**: tagged Riemann sum limit `Matrix.tendsto_div_card_trace_circulantOfGrid`, Szegő's first limit theorem for continuous spectral test functions `Matrix.tendsto_div_card_sum_eigenvalues₀_symmToeplitz`, and Szegő's log-determinant limit theorems `Matrix.tendsto_div_card_log_det_circulantOfGrid` and `Matrix.tendsto_div_card_log_det_symmToeplitz`.

**Main declarations**

- `Matrix.symmToeplitz`, `Matrix.wienerSymbol`, `Matrix.continuous_wienerSymbol`, `Matrix.abs_wienerSymbol_le`, `Matrix.dotProduct_symmToeplitz_eq_integral_wienerSymbol`, `Matrix.mul_dotProduct_le_dotProduct_symmToeplitz`, `Matrix.l2OpNorm_symmToeplitz_le`, `Matrix.posDef_symmToeplitz`, `Matrix.eigenvalues₀_symmToeplitz_mem_Icc`, `Matrix.l2OpNorm_symmToeplitz_inv_le`.
- `Matrix.IsAsympEquiv`, `Matrix.IsAsympEquiv.refl`, `Matrix.IsAsympEquiv.symm`, `Matrix.IsAsympEquiv.trans`, `Matrix.IsAsympEquiv.add`, `Matrix.IsAsympEquiv.mul`, `Matrix.IsAsympEquiv.pow`, `Matrix.IsAsympEquiv.inv`, `Matrix.tendsto_div_card_trace_of_isAsympEquiv`, `Matrix.isAsympEquiv_symmToeplitz_circulantOfGrid`, `Matrix.isAsympEquiv_symmToeplitz_inv_circulantOfGrid_inv`.
- `Matrix.tendsto_div_card_trace_circulantOfGrid`, `Matrix.tendsto_div_card_sum_eigenvalues₀_symmToeplitz`, `Matrix.tendsto_div_card_log_det_circulantOfGrid`, `Matrix.tendsto_div_card_log_det_symmToeplitz`.

**Literature-linked results**

- *theorem, close match* — Proves operator norm bounds, Gray's asymptotic equivalence of Wiener Toeplitz matrices and frequency-grid circulants, and stability under matrix inversion. (42 declarations; Gray 1972; Hirschman 1966; Tyrtyshnikov 1996)

**Sources**: [Gray 2005](https://doi.org/10.1561/9781933019680), *Toeplitz and Circulant Matrices: A Review*; [Gray 1972](https://doi.org/10.1109/tit.1972.1054924), *On the asymptotic eigenvalue distribution of Toeplitz matrices*; [Tyrtyshnikov 1996](https://doi.org/10.1016/0024-3795(94)00025-5), *A unifying approach to some old and new theorems on distribution and clustering*; [Hirschman 1966](https://doi.org/10.2307/2373143), *The Strong Szego Limit Theorem for Toeplitz Determinants*


### Zero-Distributed Matrix Sequences

`PaperLib.Analysis.Toeplitz.ZeroDistributed` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Toeplitz/ZeroDistributed.lean) · 7 public theorems · 1 definitions · 542 lines

This module develops the theory of zero-distributed matrix sequences (`{Z_n}_n ~_σ 0`): equivalence with scalar and matrix-valued zero singular-value symbols, the singular-value tail characterization, the rank-plus-small-norm decomposition theorem, and the Schatten-`p` (`1 ≤ p < ∞`) and spectral-norm (`p = ∞`) sufficient criteria. All proofs use standard Lean axioms.

**Main declarations**

- `Matrix.IsZeroDistributed`, `Matrix.isZeroDistributed_def`: asymptotic singular-value distribution concentrated at `0`.
- `Matrix.isZeroDistributed_iff_hasSymbolSingularValueDist` and `Matrix.isZeroDistributed_iff_hasMatrixSymbolSingularValueDist`: equivalence with scalar `0` and `r × r` zero matrix symbols on `MeasureTheory.symmPiBox`.
- `Matrix.isZeroDistributed_iff_tendsto_card_singularValues_gt_div`: singular-value tail characterization (fraction of singular values exceeding `ε` tends to `0` for every `ε > 0`).
- `Matrix.isZeroDistributed_iff_exists_rank_add_norm`: characterization `Z n = R n + N n` with `rank (R n) / d n → 0` and `‖N n‖ → 0`.
- `Matrix.isZeroDistributed_of_schattenNorm` and `Matrix.isZeroDistributed_of_l2_opNorm`: Schatten-`p` (`1 ≤ p`) and spectral-norm (`p = ∞`) sufficient criteria.

**Literature-linked results**

- *theorem, close match* — Establishes rank-plus-small-norm characterization and proves sufficient Schatten and normalized Frobenius/operator norm criteria for zero distribution. (6 declarations; Tyrtyshnikov 1996; Tilli 1998)

**Sources**: [Horn & Johnson 1991](https://doi.org/10.1017/cbo9780511840371), *Topics in Matrix Analysis*; [Tyrtyshnikov 1996](https://doi.org/10.1016/0024-3795(94)00025-5), *A unifying approach to some old and new theorems on distribution and clustering*; [Tilli 1998](https://doi.org/10.1080/03081089808818584), *A note on the spectral distribution of toeplitz matrices*


