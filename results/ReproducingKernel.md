# Reproducing Kernel

Area `PaperLib.Analysis.ReproducingKernel` of DeepMind's PaperLib: 35 modules, 1,402 public theorems, 283 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Berezin` | 88 | Berezin Symbols, Berezin Numbers, and Berezin Norms on Reproducing Kernel Hilbert Spaces |
| `CompletePick` | 17 | Complete Pick Kernels, Shimorin's Condition, and Canonical Irreducible Splitting |
| `CompletePickDisk` | 25 | General Complete Nevanlinna--Pick Kernels and Disk Factorizations |
| `Derivative` | 48 | Matrix-Valued Reproducing Kernels and Linear Differential Operators |
| `DerivativeEvaluation` | 8 | Existence, Point Evaluation, and Interior Reproducing for Derivative Kernels |
| `DerivativeExt` | 41 | Vector-Valued RKHS Representers and Derivative Reproducing Property |
| `DerivativeKernel` | 18 | Derivative Kernel Elements and Inductive Setup for Matrix-Valued Kernels |
| `DiskMultiplierBerezin` | 33 | Canonical RKHS Realizations, Hardy Space Faithfulness, and Analytic Disk Multipliers |
| `GroupInvariant` | 48 | Reproducing Kernel Hilbert Spaces of Group Actions on Compact Homogeneous Spaces |
| `HilbertSchmidtRepresenter` | 34 | Hilbert–Schmidt Operator Representer Theorem and Kronecker Gram Identities |
| `Holomorphic` | 32 | Holomorphic Reproducing Kernels, Restriction Isometries, and Diagonal Convergence Domains |
| `IntegralOperator` | 76 | Integral Operators of Reproducing Kernels and Square-Root Isometries |
| `InvariantKernel` | 53 | Vector-Valued RKHS Point-Evaluation Bounds and Invariant Kernels |
| `KreinSpace` | 114 | Krein Spaces, Reproducing Kernel Krein Spaces, and Alpay Difference Spaces |
| `Leech` | 6 | Generalized Leech's Theorem, Agler–McCarthy Universality, and Invariant-Subspace Factoring |
| `MeanEmbedding` | 77 | RKHS Kernel Mean Embeddings, Empirical Gram Matrices, and Finite-Subspace Projections |
| `Multiplier` | 40 | Closed-Graph Multipliers and Berezin Sets on Reproducing Kernel Hilbert Spaces |
| `Multipliers` | 50 | Vector-Valued RKHS Multipliers, Rescaling, Maximum Modulus, and Zero-Vanishing Kernels |
| `NevanlinnaPick` | 64 | Normalized Complete Nevanlinna--Pick and de Branges--Rovnyak Kernels |
| `Operators` | 48 | Unbounded Multiplication, Composition Operators, and Occupation Kernels on Scalar RKHSs |
| `ProductKernel` | 45 | Product Reproducing Kernels, Scalar Gram Matrices, and Radial Basis Kernels |
| `Quiggin` | 26 | Quiggin's Multiplier Extension Theorem for One-Positive-Square Kernels |
| `Representer` | 34 | Non-Convex Representer Theorems on Inner Product and Reproducing Kernel Hilbert Spaces |
| `SmoothSobolev/CoveringNumbers` | 7 | Cucker--Smale Metric Entropy and $L_\infty$ Covering Numbers for Smooth RKHSs |
| `SmoothSobolev/HolderEmbedding` | 9 | Smooth Kernel Feature Maps and the Cucker--Smale RKHS-to-Hölder Embedding |
| `SmoothSobolev/ProductDuality` | 35 | Direct-Sum Vector-Valued RKHSs, Riesz Duality, and Sup-Norm Bounds |
| `SmoothSobolev/Witnesses` | 11 | Gaussian RBF Kernel Instantiations and Sharpness Witnesses |
| `TaylorSobolev/Basic` | 67 | One-Dimensional Taylor–Sobolev Reproducing Kernel Hilbert Spaces |
| `TaylorSobolev/Bivariate` | 91 | Bivariate Mixed Taylor–Sobolev Reproducing Kernel Hilbert Spaces |
| `TaylorSobolev/FractionalOperator` | 47 | $L^2$ Fractional Integral Operators and Zero-Initial-Velocity Taylor--Sobolev Subspaces |
| `TaylorSobolev/ParabolicInjectivity` | 9 | First Spatial Derivative and Unconditional Parabolic Injectivity |
| `TaylorSobolev/ParabolicOperator` | 34 | Bounded Differential, Caputo, and Parabolic Operators on Mixed Taylor--Sobolev Spaces |
| `TaylorSobolev/ParabolicPivotDensity` | 21 | Boundary Collocation Degeneracy, Interior Independence, and Pivot Subsequence Density |
| `TaylorUniversal` | 32 | Lipschitz Kernels, Taylor Power-Series Universal Kernels, and Vector-Valued Ridge Regression |
| `TensorBerezin` | 14 | Tensor Product Reproducing Kernel Hilbert Spaces and Multiplicativity of Berezin Invariants |

### Berezin Symbols, Berezin Numbers, and Berezin Norms on Reproducing Kernel Hilbert Spaces

`PaperLib.Analysis.ReproducingKernel.Berezin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ReproducingKernel/Berezin.lean) · 88 public theorems · 10 definitions · 990 lines

Flags: 3 formalization caveats

General operator-theoretic Berezin calculus on scalar reproducing kernel Hilbert spaces (`RKHS 𝕜 H X 𝕜`), Berezin symbol injectivity on connected analytic complex reproducing kernel spaces (with a discrete sharpness counterexample on `EuclideanSpace ℂ (Fin 2)`), and the realization of `TauCeti.HardySpace` as a nonvanishing analytic reproducing kernel Hilbert space over the open unit disk.

**Main declarations**

- Nonvanishing spaces and kernel properties (`RKHS`): `RKHS.IsNonvanishing`, `RKHS.isNonvanishing_iff`, `RKHS.nontrivial_of_isNonvanishing`, `RKHS.kerFun_apply_eq_smul_scalarKer`, `RKHS.isNonvanishing_iff_scalarKer_ne_zero`, `RKHS.scalarKer_ne_zero`, `RKHS.topologicalClosure_span_scalarKer`, `RKHS.dense_span_scalarKer`, `RKHS.norm_normKerFun_le_one`, `RKHS.norm_normKerFun_of_isNonvanishing`, `RKHS.normKerFun_ne_zero`, `RKHS.inner_normKerFun_self`, `RKHS.scalarKer_eq_norm_smul_normKerFun`, `RKHS.dense_span_normKerFun`, `RKHS.ext_of_apply_normKerFun`.
- Berezin invariants (`RKHS`): `RKHS.berezinSymbol`, `RKHS.berezinSet`, `RKHS.berezinNumber`, `RKHS.berezinNorm`, `RKHS.berezinSymbol_adjoint`, `RKHS.berezinSymbol_modulus_sq`, `RKHS.berezinSet_subset_numericalRange`, `RKHS.berezinNumber_le_numericalRadius`, `RKHS.berezinNumber_le_berezinNorm`, `RKHS.berezinNorm_le_opNorm`, `RKHS.berezinNumber_le_opNorm`, `RKHS.berezinNumber_smul`, `RKHS.berezinNorm_smul`, `RKHS.berezinNumber_add_le`, `RKHS.berezinNorm_add_le`, `RKHS.berezinNorm_eq_zero_iff`, `RKHS.berezinNumber_modulus_sq`, `RKHS.berezinNorm_eq_sqrt_berezinNumber_modulus_sq`.
- Analytic RKHS Berezin uniqueness & discrete sharpness (`RKHS`): `RKHS.IsAnalyticOn`, `RKHS.isAnalyticOn_iff`, `RKHS.continuous_scalarKer_of_isAnalyticOn`, `RKHS.sesquiSymbol`, `RKHS.analyticOnNhd_sesquiSymbol_of_isAnalyticOn`, `RKHS.berezinSymbol_eq_zero_iff_of_isAnalyticOn`, `RKHS.berezinNumber_eq_zero_iff_of_isAnalyticOn`, `RKHS.berezinSymbol_eq_zero_iff_ball`, `RKHS.berezinNumber_eq_zero_iff_ball`, `RKHS.instRKHSEuclideanSpace`, `RKHS.instIsNonvanishingEuclideanSpace`, `RKHS.skewRotComplexFinTwo`, `RKHS.exists_ne_zero_berezinSymbol_eq_zero_fin_two`, `RKHS.exists_ne_zero_berezinNumber_eq_zero_fin_two`.
- Hardy-space RKHS realization and bridges (`TauCeti.HardySpace`): `TauCeti.HardySpace.instRKHS`, `TauCeti.HardySpace.coe_rkhs_apply`, `TauCeti.HardySpace.instIsNonvanishing`, `TauCeti.HardySpace.instIsAnalyticOn`, `TauCeti.HardySpace.scalarKer_eq_reproducingKernel`, `TauCeti.HardySpace.normKerFun_eq_normalize_reproducingKernel`, `TauCeti.HardySpace.berezinSymbol_eq_berezinTransform`, `TauCeti.HardySpace.berezinSet_eq_berezinRange`, `TauCeti.HardySpace.berezinNumber_eq_berezinRadius`, `TauCeti.HardySpace.berezinTransform_eq_zero_iff`, `TauCeti.HardySpace.berezinRadius_eq_zero_iff`.

**Literature-linked results**

- *theorem, close match* — Berezin symbol injectivity on connected analytic complex RKHSs, norm inequalities, and discrete non-injectivity sharpness examples. (88 declarations; Karaev 2006; Karaev 2012)

**Sources**: [Zhu 2007](https://doi.org/10.1090/surv/138), *Operator Theory in Function Spaces*; [Paulsen & Raghupathi 2016](https://doi.org/10.1017/cbo9781316219232), *An Introduction to the Theory of Reproducing Kernel Hilbert Spaces*; [Karaev 2006](https://doi.org/10.1016/j.jfa.2006.04.030), *Berezin symbol and invertibility of operators on the functional Hilbert spaces*; [Karaev 2012](https://doi.org/10.1007/s11785-012-0232-z), *Reproducing Kernels and Berezin Symbols Techniques in Various Questions of Operator Theory*


### Complete Pick Kernels, Shimorin's Condition, and Canonical Irreducible Splitting

`PaperLib.Analysis.ReproducingKernel.CompletePick` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ReproducingKernel/CompletePick.lean) · 17 public theorems · 4 definitions · 912 lines

Foundational theory of complete Nevanlinna–Pick kernels and complete Pick pairs over `ℂ` (`namespace RKHS`), built on `PaperLib.Analysis.ReproducingKernel.Multipliers`:

1. **Definitions**: `RKHS.pickMatrix`, `RKHS.IsCompletePickPair`, `RKHS.IsCompletePickKernel`, and `RKHS.IsIrreducibleKernel`.
2. **Shimorin's necessary condition and finite zero-set factorization**: `RKHS.exists_posSemidef_mul_of_isCompletePickPair` proves that for any complete Pick pair `(k, ℓ)` with `∀ x, k x x ≠ 0`, there exists a positive-semidefinite kernel `g` satisfying `ℓ z w = k z w * g z w` everywhere via finite induction and Tychonoff compactness, and `RKHS.exists_posSemidef_mul_zeroKernel_of_isCompletePickKernel` establishes the classical Agler–McCarthy factorization `zeroKernel s _ Y = s * g` for any finite subset `Y : Set X`.
3. **Transitivity of nonvanishing and canonical irreducible block decomposition**: `RKHS.ne_zero_trans_of_isCompletePickKernel`, `RKHS.ne_zero_of_isIrreducible_isCompletePickKernel`, and `RKHS.existsUnique_partition_of_isCompletePickKernel`.

**Main declarations**

- `RKHS.pickMatrix`, `RKHS.pickMatrix_def`, `RKHS.pickMatrix_apply`, `RKHS.pickMatrix_eq_submatrix_matrixMultiplierDefect`.
- `RKHS.IsCompletePickPair`, `RKHS.isCompletePickPair_iff`, `RKHS.isCompletePickPair_iff_pos`, `RKHS.IsCompletePickPair.posSemidef_left`, `RKHS.IsCompletePickPair.posSemidef_right`, `RKHS.IsCompletePickKernel`, `RKHS.isCompletePickKernel_def`, `RKHS.isCompletePickKernel_iff`, `RKHS.IsCompletePickKernel.posSemidef`, `RKHS.IsIrreducibleKernel`, `RKHS.isIrreducibleKernel_iff`, `RKHS.IsIrreducibleKernel.nonempty`.
- `RKHS.exists_posSemidef_mul_of_isCompletePickPair`, `RKHS.exists_posSemidef_mul_zeroKernel_of_isCompletePickKernel`.
- `RKHS.ne_zero_trans_of_isCompletePickKernel`, `RKHS.ne_zero_of_isIrreducible_isCompletePickKernel`, `RKHS.existsUnique_partition_of_isCompletePickKernel`.

**Literature-linked results**

- *theorem, close match* — Shimorin's necessary condition, finite zero-set factorizations, and canonical irreducible component splitting for complete Pick kernels. (17 declarations; Shimorin 2002; Quiggin 1993)

**Sources**: [Agler & McCarthy 2002](https://doi.org/10.1090/gsm/044), *Pick Interpolation and Hilbert Function Spaces*; [Paulsen & Raghupathi 2016](https://doi.org/10.1017/cbo9781316219232), *An Introduction to the Theory of Reproducing Kernel Hilbert Spaces*; [Shimorin 2002](https://doi.org/10.1006/jfan.2001.3871), *Complete Nevanlinna–Pick Property of Dirichlet-Type Spaces*; [Quiggin 1993](https://doi.org/10.1007/bf01358955), *For which reproducing kernel Hilbert spaces is Pick's theorem true?*


### General Complete Nevanlinna--Pick Kernels and Disk Factorizations

`PaperLib.Analysis.ReproducingKernel.CompletePickDisk` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ReproducingKernel/CompletePickDisk.lean) · 25 public theorems · 2 definitions · 1,258 lines

General (unnormalized) complete Nevanlinna--Pick kernels and spaces, rescaling and basepoint invariance for positive semidefinite complete Nevanlinna--Pick kernels, closure of positive semidefinite and complete Nevanlinna--Pick kernels on the open unit disc under pointwise limits and countable sums, and countable holomorphic orthonormal-basis factorization of locally bounded holomorphic positive semidefinite kernels on the open unit disc.

**Main declarations**

- General complete Nevanlinna--Pick predicates (`PaperLib.RKHS`): `IsCompleteNPKernel`, `isCompleteNPKernel_def`, `isCompleteNPKernel_iff`, `IsCompleteNPKernel.posSemidef_scalarKernelMatrix`, `IsCompleteNPKernel.ne_zero`, `IsCompleteNPKernel.congr`, `isCompleteNPKernel_congr`, `IsCompleteNPSpace`, `isCompleteNPSpace_def`, `isCompleteNPSpace_iff`, `isCompleteNPSpace_of_kernel_eq`, `isCompleteNPSpace_ofKernel_scalarKernelMatrix`.
- Normalized vs. general kernels, rescaling, and basepoint invariance (`PaperLib.RKHS`): `IsNormalizedCompleteNPKernel.isCompleteNPKernel`, `IsCompleteNPKernel.mul_conj`, `isCompleteNPKernel_mul_conj`, `isCompleteNPKernel_of_mul_conj_eq`, `IsCompleteNPKernel.isNormalizedCompleteNPKernel_rescaled_of_hermitian`, `IsCompleteNPKernel.isNormalizedCompleteNPKernel_rescaled`, `IsCompleteNPKernel.posSemidef_at_of_hermitian`, `IsCompleteNPKernel.posSemidef_at`, `isCompleteNPKernel_iff_isNormalizedCompleteNPKernel`.
- Pointwise limits and sums (`PaperLib.RKHS`): `posSemidef_scalarKernelMatrix_of_tendsto`, `posSemidef_scalarKernelMatrix_tsum`, `isCompleteNPKernel_of_tendsto_disc_of_locallyBounded`, `isCompleteNPKernel_of_tendsto_disc`, `isNormalizedCompleteNPKernel_of_tendsto_disc`.
- Holomorphic RKHS countable orthonormal basis factorization (`PaperLib.RKHS`): `exists_countable_holomorphic_basis_of_posSemidef`.

**Literature-linked results**

- *theorem, close match* — Basepoint rescaling invariance, unit-disc Szego kernel factorizations, and permanence under Schur/Hadamard operations. (25 declarations; Aleman, Hartz, McCarthy & Richter 2017; Aleman, Hartz, McCarthy & Richter 2017)

**Sources**: [Agler & McCarthy 2002](https://doi.org/10.1090/gsm/044), *Pick Interpolation and Hilbert Function Spaces*; [Paulsen & Raghupathi 2016](https://doi.org/10.1017/cbo9781316219232), *An Introduction to the Theory of Reproducing Kernel Hilbert Spaces*; [Aleman, Hartz, McCarthy & Richter 2017](https://doi.org/10.1112/jlms.12060), *The Smirnov class for spaces with the complete Pick property*; [Aleman, Hartz, McCarthy & Richter 2017](https://doi.org/10.1093/imrn/rnx237), *Interpolating Sequences in Spaces with the Complete Pick Property*


### Matrix-Valued Reproducing Kernels and Linear Differential Operators

`PaperLib.Analysis.ReproducingKernel.Derivative` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ReproducingKernel/Derivative.lean) · 48 public theorems · 24 definitions · 1,466 lines

This module develops matrix-valued positive-definite kernels $K : \mathbb{R}^d \times \mathbb{R}^d \to \mathbb{R}^{Q \times Q}$ on subsets $X \subseteq \mathbb{R}^d$, their canonical operator-valued reproducing kernel Hilbert space realization via `Mathlib`'s `RKHS.OfKernel`, within-set partial derivatives and mixed $\mathcal{C}^{s, s}$ regularity, and linear differential operators $O_{1, s}$ and $O_{Q, s}$.

**Main declarations**

- Matrix-valued kernels & `RKHS` bridge (`RKHS`): `IsMatrixKernel`, `MatrixKernel.toOperatorKernel`, `posSemidef_toOperatorKernel`, `MatrixVRKHS`, `IsMatrixKernelRepresentation`, `isMatrixKernelRepresentation_ofKernel`.
- Zero-extension, within-set partial derivatives, and mixed $\mathcal{C}^{s, s}$ regularity: `extendByZero`, `partialDerivWithin`, `multiPartialDerivWithin`, `mixedPartialDerivWithin`, `IsMixedContDiffOn`, `ContDiffOn.isMixedContDiffOn`.
- Linear differential operators: `ScalarDiffOp`, `ScalarDiffOp.apply`, `VectorDiffOp`, `VectorDiffOp.apply`, `VectorDiffOp.applyKernelLeft`, `VectorDiffOp.applyKernelPair`, `VectorDiffOp.applyKernelPair_eq_apply_applyKernelLeft`.

**Literature-linked results**

- *theorem, close match* — Operator-valued Moore-Aronszajn RKHS realizations and linear partial differential operator identities on matrix kernels. (48 declarations; Zhou 2008; Carmeli, De Vito & Toigo 2006)

**Sources**: [Berlinet & Thomas-Agnan 2004](https://doi.org/10.1007/978-1-4419-9096-9), *Reproducing Kernel Hilbert Spaces in Probability and Statistics*; [Saitoh & Sawano 2016](https://doi.org/10.1007/978-981-10-0530-5), *Theory of Reproducing Kernels and Applications*; [Zhou 2008](https://doi.org/10.1016/j.cam.2007.08.023), *Derivative reproducing properties for kernel methods in learning theory*; [Carmeli, De Vito & Toigo 2006](https://doi.org/10.1142/s0219530506000838), *Vector Valued Reproducing Kernel Hilbert Spaces of Integrable Functions and Mercer Theorem*


### Existence, Point Evaluation, and Interior Reproducing for Derivative Kernels

`PaperLib.Analysis.ReproducingKernel.DerivativeEvaluation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ReproducingKernel/DerivativeEvaluation.lean) · 8 public theorems · 1 definitions · 1,001 lines

This module proves the inductive existence, uniqueness, pointwise evaluation, and continuity on $X \subseteq \overline{\mathring{X}}$ of the derivative kernel vectors $\partial_2^{\mathbf{r}} K(\cdot, x) e_q \in H$ and $D K(\cdot, x) \in H$ for mixed $\mathcal{C}^{s, s}$ matrix-valued kernels $K$, together with $\mathcal{C}^s(\mathring{X})$ regularity of RKHS functions, the interior derivative reproducing identity $(D f)(x) = \langle f, D K(\cdot, x) \rangle_H$, and interior boundary limits.

**Main declarations**

- **Derivative kernel evaluation & continuity (`RKHS`)**: `existsUnique_derivKerVec`, `coe_derivKerVec_apply`, `continuousOn_derivKerVec`, `VectorDiffOp.coe_kerElem_apply`, `VectorDiffOp.continuousOn_kerElem`.
- **Interior derivative reproducing (`RKHS`)**: `contDiffOn_interior_of_isMixedContDiffOn`, `VectorDiffOp.inner_kerElem_eq_interior`, `VectorDiffOp.tendsto_apply_nhdsWithin_interior`.

**Literature-linked results**

- *theorem, close match* — Inductive existence, uniqueness, pointwise evaluation, and interior derivative reproducing property for matrix-valued RKHSs. (8 declarations; Zhou 2008; Carmeli, De Vito & Toigo 2006)

**Sources**: [Berlinet & Thomas-Agnan 2004](https://doi.org/10.1007/978-1-4419-9096-9), *Reproducing Kernel Hilbert Spaces in Probability and Statistics*; [Saitoh & Sawano 2016](https://doi.org/10.1007/978-981-10-0530-5), *Theory of Reproducing Kernels and Applications*; [Zhou 2008](https://doi.org/10.1016/j.cam.2007.08.023), *Derivative reproducing properties for kernel methods in learning theory*; [Carmeli, De Vito & Toigo 2006](https://doi.org/10.1142/s0219530506000838), *Vector Valued Reproducing Kernel Hilbert Spaces of Integrable Functions and Mercer Theorem*


### Vector-Valued RKHS Representers and Derivative Reproducing Property

`PaperLib.Analysis.ReproducingKernel.DerivativeExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ReproducingKernel/DerivativeExt.lean) · 41 public theorems · 7 definitions · 962 lines

Flags: 1 formalization caveat

This module develops finite-sample representers and feature-map characterizations for vector-valued reproducing kernel Hilbert spaces, together with the directional and Fr\'echet derivative reproducing property, derivative Gram kernels, and derivative representers for $C^2$ real scalar reproducing kernel Hilbert spaces:

1. **Vector-valued finite-sample representers (`RKHS.vecSampleSubspace`, `RKHS.vecSampleProj`)**: finite-sample kernel span, finite-dimensionality, closedness, completeness, orthogonal projection preserving sample values, quadratic norm formula, coercive representer theorem, and operator-valued kernel feature-map characterization.
2. **Directional and Fr\'echet derivative reproducing property (`RKHS.dirDerivKer`, `RKHS.dirDerivKerCLM`)**: $H$-norm convergence of difference quotients for $C^2$ kernels, evaluation and reproducing formulas, mixed second-derivative inner product, operator continuity, Fr\'echet differentiability, and $C^1$ regularity.
3. **Derivative Gram kernel and representers (`RKHS.derivKernel`, `RKHS.derivSampleSubspace`, `RKHS.derivSampleProj`)**: positive semidefiniteness of the derivative Gram kernel, finite-sample derivative projection, quadratic form, and derivative representer theorem.

**Main declarations**

- Vector-valued representers (`RKHS`): `vecSampleSubspace`, `vecSampleSubspace_def`, `vecSampleSubspace_eq_span`, `kerFun_mem_vecSampleSubspace`, `sum_kerFun_mem_vecSampleSubspace`, `exists_coeffs_of_mem_vecSampleSubspace`, `mem_vecSampleSubspace_iff`, `instFiniteDimensionalVecSampleSubspace`, `instIsClosedVecSampleSubspace`, `instCompleteSpaceVecSampleSubspace`, `vecSampleProj`, `vecSampleProj_def`, `vecSampleProj_mem`, `vecSampleProj_apply`, `norm_vecSampleProj_le`, `norm_sq_sum_kerFun`, `exists_isMinOn_vecSampleSubspace`, `posSemidef_of_adjoint_comp`, `posSemidef_matrixKernel_iff_exists_feature`.
- Derivative reproducing property (`RKHS`): `dirDerivKer`, `dirDerivKer_def`, `tendsto_dirDerivKer`, `dirDerivKer_apply`, `hasDerivAt_eval_dirDerivKer`, `dirDerivKerCLM`, `dirDerivKerCLM_def`, `dirDerivKerCLM_apply`, `inner_dirDerivKer`, `continuous_dirDerivKerCLM`, `hasFDerivAt_rkhs`, `fderiv_rkhs`, `fderiv_rkhs_apply`, `contDiff_one_rkhs`.
- Derivative Gram kernel & representers (`RKHS`): `derivKernel`, `derivKernel_def`, `inner_derivKernel`, `posSemidef_derivKernel`, `derivSampleSubspace`, `derivSampleSubspace_def`, `dirDerivKer_mem_derivSampleSubspace`, `sum_dirDerivKer_mem_derivSampleSubspace`, `exists_coeffs_of_mem_derivSampleSubspace`, `mem_derivSampleSubspace_iff`, `instFiniteDimensionalDerivSampleSubspace`, `instIsClosedDerivSampleSubspace`, `instCompleteSpaceDerivSampleSubspace`, `derivSampleProj`, `derivSampleProj_def`, `derivSampleProj_mem`, `fderiv_derivSampleProj`, `fderiv_derivSampleProj_apply`, `norm_derivSampleProj_le`, `norm_sq_sum_dirDerivKer`, `exists_isMinOn_derivSampleSubspace`.

**Literature-linked results**

- *theorem, close match* — Frechet and directional derivative reproducing formulas and finite-sample vector-valued representer theorems. (41 declarations; Zhou 2008; Carmeli, De Vito, Toigo & Umanità 2010)

**Sources**: [Berlinet & Thomas-Agnan 2004](https://doi.org/10.1007/978-1-4419-9096-9), *Reproducing Kernel Hilbert Spaces in Probability and Statistics*; [Saitoh & Sawano 2016](https://doi.org/10.1007/978-981-10-0530-5), *Theory of Reproducing Kernels and Applications*; [Zhou 2008](https://doi.org/10.1016/j.cam.2007.08.023), *Derivative reproducing properties for kernel methods in learning theory*; [Carmeli, De Vito, Toigo & Umanità 2010](https://doi.org/10.1142/s0219530510001503), *Vector valued reproducing kernel Hilbert spaces and universality*


### Derivative Kernel Elements and Inductive Setup for Matrix-Valued Kernels

`PaperLib.Analysis.ReproducingKernel.DerivativeKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ReproducingKernel/DerivativeKernel.lean) · 18 public theorems · 6 definitions · 1,061 lines

Flags: 1 formalization caveat

This module defines the canonical derivative kernel elements $\partial_2^{\mathbf{r}} K(\cdot, x) e_q \in H$ and $D K(\cdot, x) \in H$ for vector-valued reproducing kernel Hilbert spaces associated with symmetric positive-semidefinite matrix-valued kernels $K : \mathbb{R}^d \times \mathbb{R}^d \to \mathbb{R}^{Q \times Q}$ having mixed $\mathcal{C}^{s, s}$ regularity on a subset $X \subseteq \mathbb{R}^d$, proves continuity of RKHS functions on $X$, establishes the zero-order base case and difference-quotient Cauchy estimates for derivative kernel vectors, and provides multivariate calculus bridges on open domains.

**Main declarations**

- **Derivative kernel elements (`RKHS`)**: `derivKerVec`, `derivKerVec_def`, `VectorDiffOp.kerElem`, `VectorDiffOp.kerElem_def`, `derivKerVec_zero`, `continuous_coe_of_isMatrixKernelRepresentation`, `eqOn_of_eqOn_interior`.

**Literature-linked results**

- *theorem, close match* — Norm boundedness and strong limit convergence of difference quotients constructing derivative kernel vectors. (18 declarations; Zhou 2008; Carmeli, De Vito & Toigo 2006)

**Sources**: [Berlinet & Thomas-Agnan 2004](https://doi.org/10.1007/978-1-4419-9096-9), *Reproducing Kernel Hilbert Spaces in Probability and Statistics*; [Saitoh & Sawano 2016](https://doi.org/10.1007/978-981-10-0530-5), *Theory of Reproducing Kernels and Applications*; [Zhou 2008](https://doi.org/10.1016/j.cam.2007.08.023), *Derivative reproducing properties for kernel methods in learning theory*; [Carmeli, De Vito & Toigo 2006](https://doi.org/10.1142/s0219530506000838), *Vector Valued Reproducing Kernel Hilbert Spaces of Integrable Functions and Mercer Theorem*


### Canonical RKHS Realizations, Hardy Space Faithfulness, and Analytic Disk Multipliers

`PaperLib.Analysis.ReproducingKernel.DiskMultiplierBerezin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ReproducingKernel/DiskMultiplierBerezin.lean) · 33 public theorems · 0 definitions · 416 lines

This module constructs canonical scoped scalar `RKHS` realizations on sequence spaces `lp (fun _ : ι ↦ 𝕜) 2` and extends the canonical realizations on `EuclideanSpace 𝕜 (Fin n)` and `TauCeti.HardySpace` from `PaperLib.Analysis.ReproducingKernel.Berezin` (`open scoped RKHS` and `open scoped TauCeti.HardySpace`). We exhibit the `2 × 2` nilpotent Jordan shift sharpness witness separating `berezinNumber`, `numericalRadius`, and `berezinNorm`, compute explicit kernel norm formulas and Berezin symbol injectivity on `TauCeti.HardySpace`, and compute the exact Berezin number, numerical radius, Berezin norm, and operator norm of contractive coordinate multipliers on nontrivial analytic unit-disk reproducing kernel Hilbert spaces, specializing to `TauCeti.hardyShift`.

**Main declarations**

- Scoped sequence `RKHS` realization, Euclidean extensions, and sharpness witness (`RKHS`): `instRKHSLp`, `scalarKer_lp`, `scalarKer_lp_ne_zero`, `norm_scalarKer_lp`, `normKerFun_lp`, `berezinSymbol_lp`, `scalarKer_euclideanSpace_ne_zero`, `norm_scalarKer_euclideanSpace`, `berezinSymbol_euclideanSpace`, `jordanShiftFinTwo_berezin_witness`.
- Hardy space `RKHS` kernel norms and Berezin symbol injectivity (`RKHS`): `scalarKer_hardySpace_ne_zero`, `norm_scalarKer_hardySpace_sq`, `norm_scalarKer_hardySpace`, `normKerFun_hardySpace`, `berezinSymbol_hardySpace_eq_zero_iff`, `berezinSymbol_hardySpace_injective`, `berezinNumber_hardySpace_eq_zero_iff`.
- Analytic unit-disk coordinate multipliers and unilateral Hardy shift (`RKHS`): `adjoint_apply_scalarKer_of_coord_mul`, `berezinSymbol_of_coord_mul`, `exists_norm_gt_and_scalarKer_ne_zero_of_isAnalyticOn`, `berezinNumber_eq_one_of_coord_mul`, `numericalRadius_eq_one_of_coord_mul`, `berezinNorm_eq_one_of_coord_mul`, `opNorm_eq_one_of_coord_mul`, `berezinSymbol_hardyShift`, `berezinSet_hardyShift`, `berezinNumber_hardyShift`, `numericalRadius_hardyShift`, `berezinNorm_hardyShift`, `norm_hardyShift`.

**Literature-linked results**

- *theorem, close match* — Canonical RKHS realizations on l2 sequence spaces and Hardy space faithfulness for analytic disk multipliers and Berezin transforms. (33 declarations; Karaev 2006; Bhunia, Paul & Sen 2022)

**Sources**: [Zhu 2007](https://doi.org/10.1090/surv/138), *Operator Theory in Function Spaces*; [Paulsen & Raghupathi 2016](https://doi.org/10.1017/cbo9781316219232), *An Introduction to the Theory of Reproducing Kernel Hilbert Spaces*; [Karaev 2006](https://doi.org/10.1016/j.jfa.2006.04.030), *Berezin symbol and invertibility of operators on the functional Hilbert spaces*; [Bhunia, Paul & Sen 2022](https://doi.org/10.1007/s11785-022-01305-9), *Inequalities Involving Berezin Norm and Berezin Number*


### Reproducing Kernel Hilbert Spaces of Group Actions on Compact Homogeneous Spaces

`PaperLib.Analysis.ReproducingKernel.GroupInvariant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ReproducingKernel/GroupInvariant.lean) · 48 public theorems · 11 definitions · 786 lines

This module develops the functional-analytic framework for closed subspaces of continuous functions on a compact topological space `X` that are invariant under a continuous transitive action of a compact topological group `G` and closed in `L²(μ)` with respect to the canonical `G`-invariant Borel probability measure `μ = MeasureTheory.homogeneousMeasure G X`.

**Main declarations**

- Translation and invariance: `PaperLib.Analysis.ReproducingKernel.smulComp`, `PaperLib.Analysis.ReproducingKernel.smulCompLinearMap`, `PaperLib.Analysis.ReproducingKernel.IsActionInvariant`, `PaperLib.Analysis.ReproducingKernel.isActionInvariant_iff`.
- `L²` realization and RKHS structure: `PaperLib.Analysis.ReproducingKernel.l2Submodule`, `PaperLib.Analysis.ReproducingKernel.mem_l2Submodule_iff`, `PaperLib.Analysis.ReproducingKernel.toL2Equiv`, `PaperLib.Analysis.ReproducingKernel.instRKHSL2Submodule`, `PaperLib.Analysis.ReproducingKernel.inner_l2Submodule_eq_integral`, `PaperLib.Analysis.ReproducingKernel.isClosed_l2Submodule_of_finiteDimensional`, `PaperLib.Analysis.ReproducingKernel.l2Submodule_top_eq_top_of_discrete`, `PaperLib.Analysis.ReproducingKernel.isClosed_top_l2Submodule_of_discrete`, `PaperLib.Analysis.ReproducingKernel.nontrivial_l2Submodule_of_nontrivial`, `PaperLib.Analysis.ReproducingKernel.nontrivial_l2Submodule_top`.
- Group-invariant reproducing kernels: `PaperLib.Analysis.ReproducingKernel.kerAt`, `PaperLib.Analysis.ReproducingKernel.reproducing_kerAt`, `PaperLib.Analysis.ReproducingKernel.unique_kerAt`, `PaperLib.Analysis.ReproducingKernel.kerAt_apply_symm`, `PaperLib.Analysis.ReproducingKernel.kerAt_smul_apply`, `PaperLib.Analysis.ReproducingKernel.kerAt_apply_smul_of_stabilizer`, `PaperLib.Analysis.ReproducingKernel.kerAt_diag_eq`, `PaperLib.Analysis.ReproducingKernel.kerAt_diag_eq_ofReal`, `PaperLib.Analysis.ReproducingKernel.kerAt_diag_re_pos`, `PaperLib.Analysis.ReproducingKernel.continuous_kerAt`, `PaperLib.Analysis.ReproducingKernel.eq_integral_smul_kerAt`.
- Minimal subspaces, `L²`-orthogonality, and witnesses: `PaperLib.Analysis.ReproducingKernel.IsMinimalActionInvariant`, `PaperLib.Analysis.ReproducingKernel.isMinimalActionInvariant_of_finrank_eq_one`, `PaperLib.Analysis.ReproducingKernel.IsL2Orthogonal`, `PaperLib.Analysis.ReproducingKernel.isL2Orthogonal_symm`, `PaperLib.Analysis.ReproducingKernel.disjoint_of_isL2Orthogonal`, `PaperLib.Analysis.ReproducingKernel.circlePowMap`, `PaperLib.Analysis.ReproducingKernel.isMinimalActionInvariant_span_circlePowMap`, `PaperLib.Analysis.ReproducingKernel.kerAt_diag_re_pos_span_circlePowMap`, `PaperLib.Analysis.ReproducingKernel.isMinimalActionInvariant_top_unit`.

**Literature-linked results**

- *theorem, close match* — Closedness and nontriviality of L2 realizations, group-invariant reproducing kernel identities, continuity and integral reproduction formulas, minimality and orthogonality criteria, and concrete witnesses. (48 declarations; Nagel & Rudin 1976; Nordgren 1968)

**Sources**: [Berlinet & Thomas-Agnan 2004](https://doi.org/10.1007/978-1-4419-9096-9), *Reproducing Kernel Hilbert Spaces in Probability and Statistics*; [Paulsen & Raghupathi 2016](https://doi.org/10.1017/cbo9781316219232), *An Introduction to the Theory of Reproducing Kernel Hilbert Spaces*; [Nagel & Rudin 1976](https://doi.org/10.1215/s0012-7094-76-04365-9), *Moebius-invariant function spaces on balls and spheres*; [Nordgren 1968](https://doi.org/10.2140/pjm.1968.27.587), *Invariant subspaces of a direct sum of weighted shifts*


### Hilbert–Schmidt Operator Representer Theorem and Kronecker Gram Identities

`PaperLib.Analysis.ReproducingKernel.HilbertSchmidtRepresenter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ReproducingKernel/HilbertSchmidtRepresenter.lean) · 34 public theorems · 6 definitions · 943 lines

This module develops operator-valued representer theory and Hilbert–Schmidt Gram norm bounds for finite-sample operator regression on real Hilbert spaces:

1. **Nonnegative real Hilbert space operators (`ContinuousLinearMap.IsNonnegOp`)**: the quadratic nonnegativity cone $\langle Q w, w \rangle \ge 0$ (without assuming self-adjointness), cone closure under addition, nonnegative scaling, adjoints, symmetrized positivity equivalence, and congruence stability $A^\dagger Q A$ and $A Q A^\dagger$.
2. **Feature-block projection, pseudoinverse factorization, and representer theorem**: for a finite family of bounded feature maps $\varphi : I \to V \to_L W$ with finite-dimensional $V$, the block synthesis operator `ContinuousLinearMap.featureBlockOp`, orthogonal range projection `ContinuousLinearMap.projOp`, Hilbert–Schmidt norm contraction, observation invariance, pseudoinverse factorization preserving `IsNonnegOp`, a concrete strict-contraction witness, and existence of a factored minimizer (`ContinuousLinearMap.exists_isMinOn_hilbertSchmidt_nonneg`).
3. **Hilbert–Schmidt Gram norm and Kronecker trace identities**: the finite-dimensional feature Gram matrix `ContinuousLinearMap.featureGramMatrix`, Parseval identity $\|\Phi M_{\mathrm{op}} \Phi^\dagger\|_{\mathrm{HS}}^2 = \mathrm{tr}(F M F M^\top)$, the vectorized Kronecker trace identity, Loewner monotonicity of Kronecker products, and spectral lower bounds $\mu^2 \mathrm{tr}(M^\top M) \le \mathrm{tr}(F M F M^\top)$ when $\mu I \le F$.

**Main declarations**

- `ContinuousLinearMap.IsNonnegOp`, `ContinuousLinearMap.isNonnegOp_def`, `ContinuousLinearMap.isNonnegOp_iff`, `ContinuousLinearMap.IsNonnegOp.zero`, `ContinuousLinearMap.IsNonnegOp.add`, `ContinuousLinearMap.IsNonnegOp.smul`, `ContinuousLinearMap.IsNonnegOp.adjoint`, `ContinuousLinearMap.isNonnegOp_iff_isPositive_add_adjoint`, `ContinuousLinearMap.IsNonnegOp.comp_adjoint_left`, `ContinuousLinearMap.IsNonnegOp.adjoint_comp_right`.
- `ContinuousLinearMap.featureBlockOp`, `ContinuousLinearMap.featureBlockOp_def`, `ContinuousLinearMap.featureBlockOp_apply`, `ContinuousLinearMap.adjoint_featureBlockOp_apply`, `ContinuousLinearMap.projOp`, `ContinuousLinearMap.projOp_def`, `ContinuousLinearMap.projOp_apply`, `ContinuousLinearMap.IsHilbertSchmidt.projOp`, `ContinuousLinearMap.hilbertSchmidtNorm_projOp_le`, `ContinuousLinearMap.adjoint_comp_projOp_comp`, `ContinuousLinearMap.IsNonnegOp.projOp`, `ContinuousLinearMap.exists_projOp_eq_featureBlockOp`, `ContinuousLinearMap.exists_hilbertSchmidtNorm_projOp_lt`, `ContinuousLinearMap.exists_isMinOn_hilbertSchmidt_nonneg`.
- `ContinuousLinearMap.featureGramMatrix`, `ContinuousLinearMap.featureGramMatrix_def`, `ContinuousLinearMap.featureGramMatrix_apply`, `ContinuousLinearMap.featureGramMatrix_eq_toMatrix`, `ContinuousLinearMap.isSymm_featureGramMatrix`, `ContinuousLinearMap.posSemidef_featureGramMatrix`, `ContinuousLinearMap.posSemidef_kronecker_featureGramMatrix`, `ContinuousLinearMap.posDef_kronecker_featureGramMatrix`, `ContinuousLinearMap.sq_hilbertSchmidtNorm_comp_adjoint_eq_trace`, `ContinuousLinearMap.smul_sq_trace_le_sq_hilbertSchmidtNorm_comp_adjoint`, `Matrix.trace_mul_kronecker_vec`, `Matrix.kronecker_le_kronecker`, `Matrix.smul_sq_one_le_kronecker`, `Matrix.smul_sq_trace_mul_le_trace_mul_kronecker`.

**Literature-linked results**

- *theorem, close match* — Operator-valued Hilbert-Schmidt representer theorem and Kronecker Gram norm bounds for finite-sample operator regression. (34 declarations; Hofmann, Schölkopf & Smola 2008; Carmeli, De Vito, Toigo & Umanità 2010)

**Sources**: [Paulsen & Raghupathi 2016](https://doi.org/10.1017/cbo9781316219232), *An Introduction to the Theory of Reproducing Kernel Hilbert Spaces*; [Saitoh & Sawano 2016](https://doi.org/10.1007/978-981-10-0530-5), *Theory of Reproducing Kernels and Applications*; [Hofmann, Schölkopf & Smola 2008](https://doi.org/10.1214/009053607000000677), *Kernel methods in machine learning*; [Carmeli, De Vito, Toigo & Umanità 2010](https://doi.org/10.1142/s0219530510001503), *Vector valued reproducing kernel Hilbert spaces and universality*


### Holomorphic Reproducing Kernels, Restriction Isometries, and Diagonal Convergence Domains

`PaperLib.Analysis.ReproducingKernel.Holomorphic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ReproducingKernel/Holomorphic.lean) · 32 public theorems · 7 definitions · 1,278 lines

Several-complex-variables theory for reproducing kernel Hilbert spaces and diagonal power-series kernels on domains in $\mathbb{C}^g$: zero-set avoidance for finite families of holomorphic functions, locally uniform holomorphic limits, sesqui-holomorphic kernels `Complex.IsHolomorphicKernelOn`, reproducing-kernel and evaluation-map holomorphy, canonical restriction isometry and unique contractive multiplier extension across open subdomains, diagonal kernels `Complex.diagSeriesKernel` on their maximal open convergence domain `Complex.diagConvDomain`, multivariate Pringsheim's theorem on the unit polydisc, Pringsheim maximality of `Complex.diagConvDomain`, and explicit Szegő and monomial witnesses on `Fin 1 → ℂ`.

**Main declarations**

- `Complex.exists_mem_forall_ne_zero_of_differentiableOn`, `Complex.analyticOnNhd_of_tendstoLocallyUniformlyOn`: zero-set avoidance and locally uniform holomorphic limits.
- `Complex.IsHolomorphicKernelOn`, `Complex.differentiableOn_of_rkhs_isHolomorphicKernelOn`, `Complex.differentiableOn_eval_of_rkhs_isHolomorphicKernelOn`, `Complex.restrictEquivOfIsHolomorphicKernelOn`, `Complex.differentiableOn_of_posSemidef_multiplier`, `Complex.existsUnique_multiplier_extension_of_isHolomorphicKernelOn`: sesqui-holomorphic kernels, unitary restriction of reproducing kernel Hilbert spaces, and unique contractive multiplier extension.
- `Complex.diagSeriesKernel`, `Complex.diagConvDomain`, `Complex.isOpen_diagConvDomain`, `Complex.isCompleteReinhardt_diagConvDomain`, `Complex.isConnected_diagConvDomain`, `Complex.summable_diagSeriesKernel_of_mem_diagConvDomain`, `Complex.isHolomorphicKernelOn_diagSeriesKernel`: diagonal power-series kernels and their open complete Reinhardt convergence domains.
- `Complex.exists_gt_one_summable_of_holomorphic_at_one`, `Complex.subset_diagConvDomain_of_eqOn`, `Complex.subset_diagConvDomain_of_isHolomorphicKernelOn`: multivariate Pringsheim's theorem and maximality of `Complex.diagConvDomain`.
- `Complex.diagConvDomain_const_one_finOne`, `Complex.diagSeriesKernel_const_one_finOne`, `Complex.isHolomorphicKernelOn_const_one_finOne`, `Complex.diagConvDomain_two_at_one_finOne`: explicit one-variable Szegő and monomial kernel witnesses.

**Literature-linked results**

- *theorem, close match* — Zero-set avoidance, locally uniform holomorphic limits, sesqui-holomorphic kernel properties, and diagonal power-series convergence. (32 declarations; Berger, Coburn & Zhu 1988; Shimorin 2002)

**Sources**: [Lang 1999](https://doi.org/10.1007/978-1-4757-3083-8), *Complex Analysis*; [Saitoh & Sawano 2016](https://doi.org/10.1007/978-981-10-0530-5), *Theory of Reproducing Kernels and Applications*; [Berger, Coburn & Zhu 1988](https://doi.org/10.2307/2374698), *Function Theory on Cartan Domains and the Berezin-Toeplitz Symbol Calculus*; [Shimorin 2002](https://doi.org/10.1006/jfan.2001.3871), *Complete Nevanlinna–Pick Property of Dirichlet-Type Spaces*


### Integral Operators of Reproducing Kernels and Square-Root Isometries

`PaperLib.Analysis.ReproducingKernel.IntegralOperator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ReproducingKernel/IntegralOperator.lean) · 76 public theorems · 11 definitions · 1,258 lines

Develops the Hilbert–Schmidt and trace-class integral-operator theory of continuous scalar reproducing kernels on compact second-countable Borel spaces, together with Wahba's square-root isometric equivalence `Lp ℝ 2 μ ≃ₗᵢ[ℝ] H`, specialization to Lebesgue measure on `[0, 1]`, and concrete examples on `TaylorSobolevSpace 1 0 1` and the constant-function RKHS.

**Main declarations**

- Scalar kernel and `L²` inclusion: `RKHS.ContinuousKernel.scalarKernel`, `RKHS.ContinuousKernel.scalarKernel_def`, `RKHS.ContinuousKernel.scalarKernel_symm`, `RKHS.ContinuousKernel.scalarKernel_diag_nonneg`, `RKHS.ContinuousKernel.norm_sq_kerFun_one`, `RKHS.ContinuousKernel.continuous_uncurry_scalarKernel`, `RKHS.ContinuousKernel.memLp_uncurry_scalarKernel`, `RKHS.ContinuousKernel.toContinuousMapCLM`, `RKHS.ContinuousKernel.toL2CLM`, `RKHS.ContinuousKernel.coeFn_toL2CLM`, `RKHS.ContinuousKernel.inner_adjoint_toL2CLM`, `RKHS.ContinuousKernel.adjoint_toL2CLM_apply`.
- Integral operator, factorization, and trace-class theory: `RKHS.ContinuousKernel.integralOp`, `RKHS.ContinuousKernel.integralOp_def`, `RKHS.ContinuousKernel.coeFn_integralOp`, `RKHS.ContinuousKernel.integralOp_eq_toL2CLM_comp_adjoint`, `RKHS.ContinuousKernel.isSelfAdjoint_integralOp`, `RKHS.ContinuousKernel.isPositive_integralOp`, `RKHS.ContinuousKernel.nonneg_integralOp`, `RKHS.ContinuousKernel.isCompactOperator_integralOp`, `RKHS.ContinuousKernel.norm_cfcSqrt_integralOp_eq_norm_adjoint`, `RKHS.ContinuousKernel.separableSpace_of_continuous_kernel`, `RKHS.ContinuousKernel.isHilbertSchmidt_toL2CLM`, `RKHS.ContinuousKernel.sq_hilbertSchmidtNorm_toL2CLM`, `RKHS.ContinuousKernel.integralOp_mem_traceClass`, `RKHS.ContinuousKernel.operatorTrace_integralOp`, `RKHS.ContinuousKernel.nuclearENorm_integralOp`.
- Square-root isometry (Wahba's lemma): `RKHS.ContinuousKernel.injective_toL2CLM_of_isOpenPosMeasure`, `RKHS.ContinuousKernel.l2EquivRKHS`, `RKHS.ContinuousKernel.l2EquivRKHS_cfcSqrt_integralOp`, `RKHS.ContinuousKernel.toL2CLM_comp_l2EquivRKHS`, `RKHS.ContinuousKernel.toL2CLM_l2EquivRKHS_apply`, `RKHS.ContinuousKernel.norm_l2EquivRKHS`, `RKHS.ContinuousKernel.inner_toL2CLM_l2EquivRKHS`.
- Unit-interval specialization and examples: `RKHS.ContinuousKernel.unitIccMeasure`, `RKHS.ContinuousKernel.instIsFiniteMeasureUnitIccMeasure`, `RKHS.ContinuousKernel.instIsOpenPosMeasureUnitIccMeasure`, `RKHS.ContinuousKernel.lpUnitIccEquiv`, `RKHS.ContinuousKernel.toL2UnitIccCLM`, `RKHS.ContinuousKernel.integralOpUnitIcc`, `RKHS.ContinuousKernel.l2UnitIccEquivRKHS`, `RKHS.ContinuousKernel.continuous_kernel_taylorSobolev1`, `RKHS.ContinuousKernel.injective_toL2UnitIccCLM_taylorSobolev1`, `RKHS.ContinuousKernel.integralOpUnitIcc_taylorSobolev1_ne_zero`, `RKHS.ContinuousKernel.ker_integralOpUnitIcc_taylorSobolev1_eq_bot`, `RKHS.ContinuousKernel.l2UnitIccEquivTaylorSobolev1`, `RKHS.ContinuousKernel.operatorTrace_integralOpUnitIcc_taylorSobolev1`.

**Literature-linked results**

- *theorem, close match* — Hilbert-Schmidt and trace-class properties of kernel integral operators and isometric square-root equivalence between L2 and H. (76 declarations; Aronszajn 1950; Cucker & Smale 2001)

**Sources**: [Wahba 1990](https://doi.org/10.1137/1.9781611970128), *Spline Models for Observational Data*; [Weidmann 1980](https://doi.org/10.1007/978-1-4612-6027-1), *Linear Operators in Hilbert Spaces*; [Aronszajn 1950](https://doi.org/10.1090/s0002-9947-1950-0051437-7), *Theory of reproducing kernels*; [Cucker & Smale 2001](https://doi.org/10.1090/s0273-0979-01-00923-5), *On the mathematical foundations of learning*


### Vector-Valued RKHS Point-Evaluation Bounds and Invariant Kernels

`PaperLib.Analysis.ReproducingKernel.InvariantKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ReproducingKernel/InvariantKernel.lean) · 53 public theorems · 19 definitions · 1,414 lines

Reusable theory (proved under standard Lean axioms) for vector-valued reproducing kernel Hilbert spaces (`RKHS`), group-invariant reproducing kernels and their induced unitary representations, diagonal operator-valued kernels, Schur products, fundamental real scalar kernels (cosine, inner-product exponential, anisotropic Gaussian), and normalized diagonal spectral-mixture kernels.

**Main declarations**

- **Point-evaluation bounds**: `RKHS.norm_apply_le_of_sqrt_kernel_le`, `RKHS.norm_apply_le_of_kernel_norm_le_sq`, `RKHS.norm_apply_le_of_kernel_norm_le`, `RKHS.norm_apply_le_of_sSup_kernel`, `RKHS.bddAbove_sqrt_norm_kernel_of_bddAbove`.
- **Unitary pullback representation**: `RKHS.unitaryPullback`, `RKHS.unitaryPullback_apply`, `RKHS.unitaryPullback_isUnitary`, `RKHS.unitaryPullback_norm`, `RKHS.unitaryPullback_kerFun`.
- **Scalar & diagonal operator kernels**: `RKHS.realScalarKernelMatrix`, `RKHS.diagEuclideanCLM`, `RKHS.diagRealKernelMatrix`, `RKHS.posSemidef_realScalarKernelMatrix_iff`, `RKHS.diagRealKernelMatrix_posSemidef`.
- **Schur products & basic kernels**: `RKHS.posSemidef_hadamard_spectral`, `RKHS.posSemidef_mul`, `RKHS.posSemidef_cos_inner_sub`, `RKHS.posSemidef_exp_inner`, `RKHS.posSemidef_anisotropicGaussian_of_posSemidef`, `RKHS.posSemidef_anisotropicGaussian`.
- **Normalized diagonal spectral-mixture kernels & witnesses**: `RKHS.spectralMixtureScalarKernel`, `RKHS.spectralMixtureKernelMatrix`, `RKHS.spectralMixtureKernelMatrix_posSemidef`, `RKHS.spectralMixtureKernelMatrix_diag_eq_id`, `RKHS.norm_spectralMixtureKernelMatrix_diag_eq_one`, `RKHS.spectralMixtureKernelMatrix_invariant_of_affineOrthogonal`, `RKHS.spectralMixtureUnitaryPullback`, `RKHS.permEuclidAction`, `RKHS.swapInvariantSMKernel`, `RKHS.asymmetricSMKernel`.

**Literature-linked results**

- *theorem, close match* — Unitary representation induced by invariant kernels and preservation of positivity under Schur/Kronecker operations. (53 declarations; Carmeli, De Vito & Toigo 2006; Carmeli, De Vito, Toigo & Umanità 2010)

**Sources**: [Berlinet & Thomas-Agnan 2004](https://doi.org/10.1007/978-1-4419-9096-9), *Reproducing Kernel Hilbert Spaces in Probability and Statistics*; [Saitoh & Sawano 2016](https://doi.org/10.1007/978-981-10-0530-5), *Theory of Reproducing Kernels and Applications*; [Carmeli, De Vito & Toigo 2006](https://doi.org/10.1142/s0219530506000838), *Vector Valued Reproducing Kernel Hilbert Spaces of Integrable Functions and Mercer Theorem*; [Carmeli, De Vito, Toigo & Umanità 2010](https://doi.org/10.1142/s0219530510001503), *Vector valued reproducing kernel Hilbert spaces and universality*


### Krein Spaces, Reproducing Kernel Krein Spaces, and Alpay Difference Spaces

`PaperLib.Analysis.ReproducingKernel.KreinSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ReproducingKernel/KreinSpace.lean) · 114 public theorems · 21 definitions · 995 lines

Functional-analytic foundations of Krein spaces via fundamental symmetries, vector-valued and scalar reproducing kernel Krein spaces on `Mathlib`'s `RKHS` interface, and Alpay's difference space `Hp ⊖ Hm` realizing `RKHS.kernel Hp - RKHS.kernel Hm` for disjoint RKHS pairs.

**Main declarations**

- `InnerProductSpace.KreinSpace`, `InnerProductSpace.KreinSpace.fundamentalSymmetryEquiv`: Krein space typeclass specified by a fundamental symmetry `J : K →L[𝕜] K` and its linear isometric involution `K ≃ₗᵢ[𝕜] K`.
- `InnerProductSpace.KreinSpace.kreinInner`, `InnerProductSpace.KreinSpace.kreinInnerLeft`: conjugate-first (`⟪J x, y⟫_𝕜`) and linear-first (`⟪J y, x⟫_𝕜`) indefinite inner products, Hermitian symmetry, real diagonal, Cauchy–Schwarz bounds, and complex polarization.
- `InnerProductSpace.KreinSpace.posProj`, `InnerProductSpace.KreinSpace.negProj`, `InnerProductSpace.KreinSpace.posSubmodule`, `InnerProductSpace.KreinSpace.negSubmodule`: canonical projections `P_± = (1 / 2)(I ± J)` and closed complementary eigenspaces `K = K_+ ⊕ K_-`.
- `RKHS.kreinKerFun`, `RKHS.kreinKernel`, `RKHS.kreinScalarKer`: Krein reproducing kernel operators, operator-valued Krein kernel matrices, scalar Krein kernel vectors, reproducing identities, and uniqueness (`RKHS.eq_kreinScalarKer_iff`).
- `RKHS.diffGenerator`, `RKHS.DiffSpace`, `RKHS.diffMk`, `RKHS.diffIso`, `RKHS.BoolDiffSpace`, `RKHS.exists_indefinite_vectors_boolDiffSpace`: Alpay difference space realizing `RKHS.kernel Hp - RKHS.kernel Hm` and concrete indefinite witnesses over `Bool`.

**Literature-linked results**

- *theorem, close match* — Decomposition of reproducing kernel Krein spaces and realization of difference kernels kernel Hp - kernel Hm. (114 declarations; Alpay, Bolotnikov & Turgay Kaptanoğlu 2002; Ball, Bolotnikov & Fang 2007)

**Sources**: [Alpay, Dijksma, Rovnyak & de Snoo 1997](https://doi.org/10.1007/978-3-0348-8908-7), *Schur Functions, Operator Colligations, and Reproducing Kernel Pontryagin Spaces*; [Bognár 1974](https://doi.org/10.1007/978-3-642-65567-8), *Indefinite Inner Product Spaces*; [Alpay, Bolotnikov & Turgay Kaptanoğlu 2002](https://doi.org/10.1016/s0024-3795(01)00448-7), *The Schur algorithm and reproducing kernel Hilbert spaces in the ball*; [Ball, Bolotnikov & Fang 2007](https://doi.org/10.1016/j.jmaa.2007.10.033), *Schur-class multipliers on the Arveson space: De Branges–Rovnyak reproducing kernel spaces and commutative transfer-function realizations*


### Generalized Leech's Theorem, Agler–McCarthy Universality, and Invariant-Subspace Factoring

`PaperLib.Analysis.ReproducingKernel.Leech` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ReproducingKernel/Leech.lean) · 6 public theorems · 1 definitions · 1,110 lines

Continuation of `PaperLib.Analysis.ReproducingKernel.CompletePick` completing the complete Pick kernel theory (`namespace RKHS`):

1. **Generalized Leech's theorem for Drury–Arveson / Ball-Szegő kernels**: `RKHS.exists_contractive_multiplier_leech_of_inv_one_sub` constructs the lurking isometry via a Hilbert-basis `ℓ²` realization and obtains the transfer-function contractive multiplier `Φ`.
2. **Agler–McCarthy / McCullough–Quiggin universality**: `RKHS.isCompletePickKernel_irreducible_tfae` proves the three-way equivalence between `IsCompletePickKernel s`, positivity of `schurKernel s z₀ / s`, and a rescaled `(1 - ⟪b z, b w⟫_ℂ)⁻¹` representation.
3. **Generalized Leech's theorem for arbitrary irreducible complete Pick kernels**: `RKHS.leech_of_isIrreducible_isCompletePickKernel`.
4. **Invariant-subspace kernel division**: `RKHS.posSemidef_div_of_isMultInvariant_of_completePickFactor` proves that for any closed `Mult(H)`-invariant subspace `M` of a scalar RKHS `H` with kernel `ℓ = s * g` where `s` is an irreducible complete Pick kernel, the quotient kernel `ℓ_M / s` is positive semidefinite.
5. **Positive and negative witnesses**: `RKHS.isCompletePickKernel_szego` on `Metric.ball (0 : ℂ) 1` and `RKHS.not_isCompletePickKernel_bergman` showing that the Bergman kernel fails to be a complete Pick kernel.

**Main declarations**

- `RKHS.exists_contractive_multiplier_leech_of_inv_one_sub`, `RKHS.isCompletePickKernel_irreducible_tfae`, `RKHS.leech_of_isIrreducible_isCompletePickKernel`.
- `RKHS.posSemidef_div_of_isMultInvariant_of_completePickFactor`.
- `RKHS.isCompletePickKernel_szego`, `RKHS.not_isCompletePickKernel_bergman`.

**Literature-linked results**

- *theorem, close match* — Generalized Leech factorization for Drury-Arveson and irreducible complete Pick kernels and Agler-McCarthy universality. (6 declarations; Quiggin 1993; McCullough 1992)

**Sources**: [Agler & McCarthy 2002](https://doi.org/10.1090/gsm/044), *Pick Interpolation and Hilbert Function Spaces*; [Paulsen & Raghupathi 2016](https://doi.org/10.1017/cbo9781316219232), *An Introduction to the Theory of Reproducing Kernel Hilbert Spaces*; [Quiggin 1993](https://doi.org/10.1007/bf01358955), *For which reproducing kernel Hilbert spaces is Pick's theorem true?*; [McCullough 1992](https://doi.org/10.1007/bf01193766), *Caratheodory interpolation kernels*


### RKHS Kernel Mean Embeddings, Empirical Gram Matrices, and Finite-Subspace Projections

`PaperLib.Analysis.ReproducingKernel.MeanEmbedding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ReproducingKernel/MeanEmbedding.lean) · 77 public theorems · 6 definitions · 1,356 lines

Flags: 2 formalization caveats

This file develops the Hilbert-space theory of kernel mean embeddings for measures and integrable densities in the Moore--Aronszajn reproducing kernel Hilbert space `RKHS.OfKernel (toOpKernel k)` associated to a positive-semidefinite scalar kernel `k : Z → Z → ℝ`.

**Main declarations**

- Continuity and separability: `RKHS.norm_kerFun_toOpKernel_one_sq`, `RKHS.norm_kerFun_toOpKernel_one`, `RKHS.continuous_kerFun`, `RKHS.continuous_kerFun_one`, `RKHS.separableSpace_ofKernel`, and Bochner integrability criteria `RKHS.integrable_kerFun_one`, `RKHS.integrable_smul_kerFun_one`.
- Mean embedding of measures: `RKHS.kernelMeanEmbedMeasure`, `RKHS.kernelMeanEmbedMeasure_apply`, `RKHS.inner_kerFun_kernelMeanEmbedMeasure`, `RKHS.inner_kernelMeanEmbedMeasure`, `RKHS.norm_kernelMeanEmbedMeasure_le`, `RKHS.norm_kerFun_sub_kernelMeanEmbedMeasure_sq`, and `RKHS.norm_kernelMeanEmbedMeasure_sub_sq`.
- Mean embedding of `L¹` densities: `RKHS.kernelMeanEmbed`, `RKHS.kernelMeanEmbed_apply`, `RKHS.inner_kernelMeanEmbed`, `RKHS.kernelMeanEmbed_add`, `RKHS.kernelMeanEmbed_smul`, `RKHS.kernelMeanEmbed_sum`, `RKHS.norm_kernelMeanEmbed_sq_eq`, and `RKHS.kernelMeanEmbed_eq_kernelMeanEmbedMeasure`.
- Finite-basis Gram matrix: `RKHS.kernelEmbedGram`, `RKHS.kernelEmbedGram_apply`, `RKHS.kernelEmbedGram_eq_integral`, `RKHS.posSemidef_kernelEmbedGram`, `RKHS.dotProduct_mulVec_kernelEmbedGram`, `RKHS.posDef_kernelEmbedGram_iff_linearIndependent`.
- Finite-subspace RKHS projection: `RKHS.kernelProjWeights`, `RKHS.kernelProjDensity`, `RKHS.kernelProjOp`, `RKHS.integral_kernelProjOp_eq`, `RKHS.isMin_kernelProjDensity`, `RKHS.eq_kernelProjWeights_of_norm_sub_eq`, and `RKHS.kernelMeanEmbed_kernelProjDensity_eq_starProjection`.
- Positive and negative witnesses: `RKHS.isPsdKernel_const`, `RKHS.continuous_uncurry_gaussianKernel`, `RKHS.separableSpace_ofKernel_gaussianKernel`, `RKHS.posDef_kernelEmbedGram_gaussian_indicators`, `RKHS.kernelProjWeights_gaussian_indicators_Icc`, `RKHS.not_posDef_kernelEmbedGram_coincident`, `RKHS.not_injective_kernelMeanEmbedMeasure_const`, and `RKHS.not_posSemidef_toOpKernel_hardyForwardMultiquadric`.

**Literature-linked results**

- *theorem, close match* — RKHS representation of Bochner mean embeddings, empirical convergence bounds, and finite-subspace projection identities. (77 declarations; Muandet, Fukumizu, Sriperumbudur & Schölkopf 2017; Borgwardt, Gretton, Rasch et al. 2006)

**Sources**: [Berlinet & Thomas-Agnan 2004](https://doi.org/10.1007/978-1-4419-9096-9), *Reproducing Kernel Hilbert Spaces in Probability and Statistics*; [Saitoh & Sawano 2016](https://doi.org/10.1007/978-981-10-0530-5), *Theory of Reproducing Kernels and Applications*; [Muandet, Fukumizu, Sriperumbudur & Schölkopf 2017](https://doi.org/10.1561/2200000060), *Kernel Mean Embedding of Distributions: A Review and Beyond*; [Borgwardt, Gretton, Rasch et al. 2006](https://doi.org/10.1093/bioinformatics/btl242), *Integrating structured biological data by Kernel Maximum Mean Discrepancy*


### Closed-Graph Multipliers and Berezin Sets on Reproducing Kernel Hilbert Spaces

`PaperLib.Analysis.ReproducingKernel.Multiplier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ReproducingKernel/Multiplier.lean) · 40 public theorems · 4 definitions · 468 lines

This module develops bounded multiplication operators on general scalar reproducing kernel Hilbert spaces (`RKHS 𝕜 H X 𝕜`), their Berezin symbols and Berezin sets, matrix Berezin sets on finite- dimensional Euclidean spaces `EuclideanSpace 𝕜 (Fin n)`, and polynomial multiplier membership on `TauCeti.HardySpace` (`H²(𝔻)`):

1. **Closed-graph multiplication operators and intrinsic multipliers (`RKHS`)**: `RKHS.IsScalarMultiplier`, the intrinsic multiplier submodule `RKHS.multipliers`, automatic boundedness of `RKHS.mulOp` via the closed graph theorem, adjoint kernel eigenrelations `RKHS.adjoint_mulOp_scalarKer` and `RKHS.adjoint_mulOp_normKerFun`, pointwise operator-norm bounds, and unconditional Berezin symbol/set recovery `RKHS.berezinSymbol_mulOp_of_mem_multipliers` and `RKHS.berezinSet_mulOp_of_mem_multipliers`.
2. **Euclidean matrix Berezin sets (`RKHS`)**: identification of `RKHS.berezinSymbol` and `RKHS.berezinSet` of `Matrix.toEuclideanCLM A` with diagonal entries `A j j` and `Set.range A.diag`, trace recovery `RKHS.trace_eq_sum_berezinSymbol_toEuclideanCLM`, and the constant-diagonal convexity criterion `RKHS.convex_berezinSet_toEuclideanCLM_iff`.
3. **Hardy-space monomial multipliers (`TauCeti.HardySpace`)**: membership of every nonnegative Fourier basis monomial `TauCeti.hardyBasis n` in `RKHS.multipliers TauCeti.HardySpace`.

**Main declarations**

- Multiplier algebra (`RKHS`): `IsScalarMultiplier`, `isScalarMultiplier_def`, `isScalarMultiplier_iff`, `multipliers`, `mem_multipliers_iff`, `mulOp`, `mulOp_apply`, `mulOp_apply_of_mem_multipliers`, `eq_mulOp_iff`, `mulOp_ext`, `adjoint_mulOp_scalarKer`, `adjoint_mulOp_normKerFun`, `norm_le_opNorm_mulOp_of_scalarKer_ne_zero`, `berezinSymbol_of_scalarKer_eq_zero`, `berezinSymbol_mulOp_of_scalarKer_ne_zero`, `berezinSet_mulOp`, `convex_berezinSet_mulOp_iff`, `berezinSymbol_mulOp_of_mem_multipliers`, `berezinSet_mulOp_of_mem_multipliers`, `convex_berezinSet_mulOp_of_mem_multipliers_iff`, `mulOp_mem_multipliers`.
- Euclidean matrix Berezin sets (`RKHS`): `berezinSymbol_toEuclideanCLM`, `berezinSet_toEuclideanCLM`, `trace_eq_sum_berezinSymbol_toEuclideanCLM`, `convex_berezinSet_toEuclideanCLM_iff`.
- Hardy-space monomial multipliers (`TauCeti.HardySpace`): `hardyBasis_zero_mem_multipliers`, `hardyBasis_one_mem_multipliers`, `hardyBasis_mem_multipliers`.

**Literature-linked results**

- *theorem, close match* — Automatic boundedness via the Closed Graph Theorem and Berezin symbol containment for scalar RKHS multipliers. (41 declarations; Jury 2007; Karaev 2006)

**Sources**: [Paulsen & Raghupathi 2016](https://doi.org/10.1017/cbo9781316219232), *An Introduction to the Theory of Reproducing Kernel Hilbert Spaces*; [Zhu 2007](https://doi.org/10.1090/surv/138), *Operator Theory in Function Spaces*; [Jury 2007](https://doi.org/10.1090/s0002-9939-07-08931-9), *Reproducing kernels, de Branges-Rovnyak spaces, and norms of weighted composition operators*; [Karaev 2006](https://doi.org/10.1016/j.jfa.2006.04.030), *Berezin symbol and invertibility of operators on the functional Hilbert spaces*


### Vector-Valued RKHS Multipliers, Rescaling, Maximum Modulus, and Zero-Vanishing Kernels

`PaperLib.Analysis.ReproducingKernel.Multipliers` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ReproducingKernel/Multipliers.lean) · 50 public theorems · 8 definitions · 1,365 lines

Foundational reproducing-kernel Hilbert space multiplier theory (`namespace RKHS`) for complete Nevanlinna–Pick interpolation, built on Mathlib's `RKHS`, TauCeti's `Matrix.PosSemidef.KolmogorovSpace`, and PaperLib's Aronszajn and Drury–Arveson infrastructure:

1. **Scalar positive-semidefinite helpers**: zero-diagonal vanishing, entrywise product positivity, Loewner diagonal comparison, and the `2 × 2` complex Hermitian characterization.
2. **Vector-valued RKHS of a scalar kernel**: `RKHS.scalarOpKernel k F` realizing `k ⊗ I_F` and its positive semidefiniteness `RKHS.posSemidef_scalarOpKernel`.
3. **Multiplier defect kernel, contractive multipliers, Closed Graph Theorem, and matrix specialization**: `RKHS.multiplierDefectKernel`, `RKHS.IsContractiveMultiplier`, the three-way characterization `RKHS.isContractiveMultiplier_tfae` (and norm-`c` form `RKHS.exists_multCLM_norm_le_tfae`), uniqueness and adjoint identities, the Closed Graph Theorem `RKHS.exists_multCLM_of_forall_mem`, and the `N × N` block-matrix equivalence `RKHS.matrixMultiplierDefect` / `RKHS.posSemidef_matrixMultiplierDefect_iff`.
4. **Rescaling invariance**: `RKHS.rescaleKernel`, `RKHS.posSemidef_rescaleKernel`, and isometric invariance of multiplier defect kernels and norms under non-vanishing rescalings.
5. **Maximum Modulus Principle**: constancy of scalar-valued contractive multipliers attaining norm `1` on a non-vanishing kernel, and the dichotomy `‖B z w‖ < 1` everywhere or `B ≡ 1`.
6. **Zero-vanishing subspace kernels and Schur complements**: `RKHS.zeroSubmodule`, `RKHS.zeroKernel`, `RKHS.schurKernel`, the singleton compression identity `RKHS.kernel_zeroSubmodule_singleton` / `RKHS.zeroKernel_singleton`, `RKHS.posSemidef_schurKernel`, and point insertion `RKHS.zeroKernel_insert`.
7. **Non-vacuity and sharpness witnesses** on `Fin 2` and `Metric.ball (0 : ℂ) 1`.

**Main declarations**

- `RKHS.posSemidef_eq_zero_of_diag_eq_zero`, `RKHS.posSemidef_mul`, `RKHS.posSemidef_sub_diag_le`, `RKHS.posSemidef_finTwo_complex_iff`.
- `RKHS.scalarOpKernel`, `RKHS.posSemidef_scalarOpKernel`, `RKHS.scalarOpKernel_self_eq_positiveDefiniteKernelOperator`, `RKHS.posSemidef_positiveDefiniteKernelOperator_iff`.
- `RKHS.multiplierDefectKernel`, `RKHS.IsContractiveMultiplier`, `RKHS.multCLM_unique`, `RKHS.adjoint_multCLM_kerFun`, `RKHS.adjoint_multCLM_eq`, `RKHS.exists_multCLM_norm_le_tfae`, `RKHS.isContractiveMultiplier_tfae`, `RKHS.exists_multCLM_of_forall_mem`, `RKHS.matrixMultiplierDefect`, `RKHS.posSemidef_matrixMultiplierDefect_iff`.
- `RKHS.rescaleKernel`, `RKHS.posSemidef_rescaleKernel`, `RKHS.posSemidef_multiplierDefectKernel_rescaleKernel_iff`, `RKHS.posSemidef_multiplierDefectKernel_rescaleKernel_smul_iff`, `RKHS.exists_multCLM_norm_le_rescaleKernel_iff`.
- `RKHS.eq_const_of_posSemidef_multiplierDefectKernel_of_norm_eq_one`, `RKHS.norm_lt_one_or_eq_one_of_posSemidef_one_sub_mul`.
- `RKHS.zeroSubmodule`, `RKHS.isClosed_zeroSubmodule`, `RKHS.completeSpace_zeroSubmodule`, `RKHS.zeroKernel`, `RKHS.posSemidef_zeroKernel`, `RKHS.zeroKernel_eq_zero_left`, `RKHS.zeroKernel_eq_zero_right`, `RKHS.schurKernel`, `RKHS.kernel_zeroSubmodule_singleton`, `RKHS.zeroKernel_singleton`, `RKHS.posSemidef_schurKernel`, `RKHS.zeroKernel_insert`.
- `RKHS.multipliers_finTwo_witnesses`, `RKHS.multipliers_unitDisk_witnesses`.

**Literature-linked results**

- *theorem, close match* — Boundedness, maximum modulus behavior, and positive-semidefinite multiplier criteria for vector-valued RKHSs. (50 declarations; Quiggin 1993; McCullough 1992)

**Sources**: [Agler & McCarthy 2002](https://doi.org/10.1090/gsm/044), *Pick Interpolation and Hilbert Function Spaces*; [Paulsen & Raghupathi 2016](https://doi.org/10.1017/cbo9781316219232), *An Introduction to the Theory of Reproducing Kernel Hilbert Spaces*; [Quiggin 1993](https://doi.org/10.1007/bf01358955), *For which reproducing kernel Hilbert spaces is Pick's theorem true?*; [McCullough 1992](https://doi.org/10.1007/bf01193766), *Caratheodory interpolation kernels*


### Normalized Complete Nevanlinna--Pick and de Branges--Rovnyak Kernels

`PaperLib.Analysis.ReproducingKernel.NevanlinnaPick` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ReproducingKernel/NevanlinnaPick.lean) · 64 public theorems · 8 definitions · 1,484 lines

Normalized complete Nevanlinna--Pick kernels and spaces, normalized de Branges--Rovnyak kernels and spaces on the complex unit ball $\mathbb{B}_d$, diagonal monomial power-series criteria, the Parseval/orthogonal-monomial characterization of scalar reproducing kernels on $\mathbb{B}_d$, the scalar-kernel-matrix bridge to Mathlib's `RKHS.OfKernel`, and nontrivial positive and negative witnesses (the Drury--Arveson kernel, constant non-normalized kernels, and the Bergman kernel).

**Main declarations**

- Unit-ball geometry (`PaperLib.RKHS`): `mem_ball_zero_one_iff_sum_norm_sq_lt_one`, `sum_norm_mul_star_lt_one`, `norm_inner_lt_one_of_mem_ball`, `one_sub_inner_ne_zero_of_mem_ball`.
- Scalar kernel matrices (`PaperLib.RKHS`): `scalarKernelMatrix`, `posSemidef_scalarKernelMatrix_of_inner`, `posSemidef_scalarKernelMatrix_iff`.
- Complete Nevanlinna--Pick and de Branges--Rovnyak predicates (`PaperLib.RKHS`): `IsNormalizedCompleteNPKernel`, `IsNormalizedDeBrangesRovnyakKernel`, `IsNormalizedCompleteNPSpace`, `IsNormalizedDeBrangesRovnyakSpace`.
- Diagonal power-series criteria (`PaperLib.RKHS`): `summable_diagonalMonomialSeries`, `one_sub_tsum_diagonalMonomial_ne_zero`, `isNormalizedCompleteNPKernel_of_nonneg_renewal`, `isNormalizedCompleteNPKernel_of_eq_inv_one_sub_tsum`, `isNormalizedDeBrangesRovnyakKernel_of_nonneg_coeff`, `isNormalizedDeBrangesRovnyakKernel_of_eq_div_one_sub_inner`.
- Orthogonal-monomial RKHSs and diagonal kernels (`PaperLib.RKHS`): `diagonalMonomialKernel`, `posSemidef_diagonalMonomialKernel`, `hasSum_hilbertBasis_mul_star_kernel`, `monomial_ne_zero_of_eval_eq`, `hasSum_kernel_of_orthogonal_monomials`, `kernel_eq_tsum_of_orthogonal_monomials`, `kernel_eq_diagonalMonomialKernel_of_orthogonal_monomials`, `summable_diag_of_orthogonal_monomials`.
- Drury--Arveson kernel and nontrivial positive/negative witnesses (`PaperLib.RKHS`): `druryArvesonKernel`, `isNormalizedCompleteNPKernel_druryArvesonKernel`, `isNormalizedDeBrangesRovnyakKernel_druryArvesonKernel`, `posSemidef_scalarKernelMatrix_druryArvesonKernel`, `exists_nontrivial_isNormalizedCompleteNPSpace_and_deBrangesRovnyakSpace`, `not_isNormalizedCompleteNPKernel_const_two`, `not_isNormalizedDeBrangesRovnyakKernel_const_two`, `exists_nontrivial_not_isNormalizedCompleteNPSpace_and_deBrangesRovnyakSpace`, `not_isNormalizedCompleteNPKernel_bergman`, `not_isNormalizedDeBrangesRovnyakKernel_bergman`.

**Literature-linked results**

- *theorem, close match* — Diagonal power-series criteria, Parseval monomial characterizations, and Agler-McCarthy ball model theorems. (64 declarations; Sarason 1997; Costara & Ransford 2013)

**Sources**: [Agler & McCarthy 2002](https://doi.org/10.1090/gsm/044), *Pick Interpolation and Hilbert Function Spaces*; [Fricain & Mashreghi 2016](https://doi.org/10.1017/cbo9781139226769), *The Theory of H(b) Spaces*; [Sarason 1997](https://doi.org/10.1090/s0002-9939-97-03896-3), *Local Dirichlet spaces as de Branges-Rovnyak spaces*; [Costara & Ransford 2013](https://doi.org/10.1016/j.jfa.2013.08.015), *Which de Branges–Rovnyak spaces are Dirichlet spaces (and vice versa)?*


### Unbounded Multiplication, Composition Operators, and Occupation Kernels on Scalar RKHSs

`PaperLib.Analysis.ReproducingKernel.Operators` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ReproducingKernel/Operators.lean) · 48 public theorems · 6 definitions · 781 lines

This module develops general operator-theoretic infrastructure for scalar reproducing kernel Hilbert spaces (`RKHS 𝕜 H X 𝕜` over `RCLike 𝕜`), together with canonical instantiations, kernel continuity theorems, and operator benchmarks on `TauCeti.HardySpace`:

1. **Scalar reproducing kernel vectors (`RKHS.scalarKerFun`)**: reproducing inner-product identities, diagonal squared-norm identity, and equivalence between continuity of `RKHS.scalarKerFun H` and `RKHS.kerFun H`.
2. **Maximal unbounded multiplication and Koopman composition operators (`RKHS.mulPMap`, `RKHS.compPMap`)**: graph characterizations, closedness as partially defined linear operators, membership of scalar reproducing kernels in the adjoint domain, and adjoint eigenvalue / Perron–Frobenius pushforward formulas on densely defined domains.
3. **Trajectory Bochner occupation kernels (`RKHS.bochnerOccupationKernel`)**: Bochner interval integrals of scalar reproducing kernels along trajectories `θ : ℝ → X`, trajectory evaluation integrability, reproducing inner-product formulas, boundedness of trajectory integration functionals, uniqueness characterizations, and constant-trajectory evaluations.
4. **Hardy space RKHS instance and kernel continuity (`TauCeti.HardySpace`)**: canonical scalar `RKHS` structure over `Metric.ball (0 : ℂ) 1`, norm continuity of both the Szegő reproducing kernel `TauCeti.HardySpace.reproducingKernel` and all generalized derivative kernels `TauCeti.HardySpace.genSzegoKernel`, and positive/negative operator benchmarks.

**Main declarations**

- Scalar kernel API (`RKHS`): `RKHS.scalarKerFun`, `RKHS.scalarKerFun_def`, `RKHS.inner_scalarKerFun_left`, `RKHS.inner_scalarKerFun_right`, `RKHS.scalarKerFun_apply`, `RKHS.norm_scalarKerFun_sq`, `RKHS.continuous_scalarKerFun_iff`.
- Unbounded multiplication operators (`RKHS`): `RKHS.mulPMap`, `RKHS.mem_mulPMap_domain_iff`, `RKHS.mulPMap_apply_apply`, `RKHS.mulPMap_apply_eq_iff`, `RKHS.mem_mulPMap_graph_iff`, `RKHS.isClosed_mulPMap`, `RKHS.scalarKerFun_mem_adjoint_mulPMap_domain`, `RKHS.adjoint_mulPMap_scalarKerFun`.
- Unbounded Koopman / composition operators (`RKHS`): `RKHS.compPMap`, `RKHS.mem_compPMap_domain_iff`, `RKHS.compPMap_apply_apply`, `RKHS.compPMap_apply_eq_iff`, `RKHS.mem_compPMap_graph_iff`, `RKHS.isClosed_compPMap`, `RKHS.scalarKerFun_mem_adjoint_compPMap_domain`, `RKHS.adjoint_compPMap_scalarKerFun`, `RKHS.compPMap_id_domain`, `RKHS.compPMap_id_apply`.
- Trajectory Bochner occupation kernels (`RKHS`): `RKHS.bochnerOccupationKernel`, `RKHS.bochnerOccupationKernel_def`, `RKHS.intervalIntegrable_eval_of_intervalIntegrable`, `RKHS.inner_bochnerOccupationKernel_of_intervalIntegrable`, `RKHS.inner_bochnerOccupationKernel_right_of_intervalIntegrable`, `RKHS.norm_intervalIntegral_le_of_intervalIntegrable`, `RKHS.eq_bochnerOccupationKernel_iff`, `RKHS.intervalIntegrable_scalarKerFun_of_continuousOn`, `RKHS.intervalIntegrable_eval_of_continuousOn`, `RKHS.inner_bochnerOccupationKernel`, `RKHS.inner_bochnerOccupationKernel_right`, `RKHS.norm_intervalIntegral_le_of_continuousOn`, `RKHS.eq_bochnerOccupationKernel_iff_of_continuousOn`, `RKHS.bochnerOccupationKernel_const`.
- Hardy space RKHS & continuity (`TauCeti.HardySpace`): `TauCeti.HardySpace.instRKHS`, `TauCeti.HardySpace.coe_apply_ball`, `TauCeti.HardySpace.scalarKerFun_eq_reproducingKernel`, `TauCeti.HardySpace.kernel_apply_one`, `TauCeti.HardySpace.continuous_genSzegoKernel`, `TauCeti.HardySpace.continuous_reproducingKernel`, `TauCeti.HardySpace.bochnerOccupationKernel_const`, `TauCeti.HardySpace.compPMap_id_domain`, `TauCeti.HardySpace.compPMap_id_apply`, `TauCeti.HardySpace.mulPMap_subtypeVal_domain`, `TauCeti.HardySpace.mulPMap_subtypeVal_apply`, `TauCeti.HardySpace.sub_hardyBasis_mem_mulPMap_invOneSub_domain`, `TauCeti.HardySpace.hardyBasis_zero_notMem_mulPMap_invOneSub_domain`, `TauCeti.HardySpace.mulPMap_invOneSub_domain_ne_top`.

**Literature-linked results**

- *theorem, close match* — Closedness of densely defined multiplication and composition operators and adjoint formulas on kernel vectors. (48 declarations; Jury 2007; Karaev 2012)

**Sources**: [Shapiro 1993](https://doi.org/10.1007/978-1-4612-0887-7), *Composition Operators and Classical Function Theory*; [Paulsen & Raghupathi 2016](https://doi.org/10.1017/cbo9781316219232), *An Introduction to the Theory of Reproducing Kernel Hilbert Spaces*; [Jury 2007](https://doi.org/10.1090/s0002-9939-07-08931-9), *Reproducing kernels, de Branges-Rovnyak spaces, and norms of weighted composition operators*; [Karaev 2012](https://doi.org/10.1007/s11785-012-0232-z), *Reproducing Kernels and Berezin Symbols Techniques in Various Questions of Operator Theory*


### Product Reproducing Kernels, Scalar Gram Matrices, and Radial Basis Kernels

`PaperLib.Analysis.ReproducingKernel.ProductKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ReproducingKernel/ProductKernel.lean) · 45 public theorems · 9 definitions · 866 lines

This file develops scalar positive-semidefinite and strictly positive-definite kernels on arbitrary data types, finite Gram matrices and kernel evaluation vectors, Kronecker-product factorization and permanence for product kernels, the bridge to Mathlib's Moore--Aronszajn reproducing kernel Hilbert space construction `RKHS.OfKernel`, and concrete radial basis kernels on real inner product spaces (the Gaussian kernel, the inverse multiquadric kernel, and the non-PSD Hardy forward multiquadric).

**Main declarations**

- `RKHS.gramMatrix`, `RKHS.kernelVec`: finite Gram matrix and kernel evaluation vector.
- `RKHS.IsPsdKernel`, `RKHS.IsStrictPdKernel`: symmetric positive-semidefinite and strictly positive-definite scalar kernels on an arbitrary type `Z`.
- `RKHS.prodKernel`, `RKHS.gramMatrix_prodKernel_prod`, `RKHS.kernelVec_prodKernel_prod`, `RKHS.inv_gramMatrix_prodKernel_prod`, `RKHS.IsPsdKernel.prod`, `RKHS.IsStrictPdKernel.prod`: product kernels, Kronecker factorization of product-grid Gram matrices and inverses, and closure of PSD and strictly PD kernels under products.
- `RKHS.toOpKernel`, `RKHS.IsPsdKernel.posSemidef_toOpKernel`, `RKHS.inner_kerFun_one`, `RKHS.kerFun_one_apply`, `RKHS.inner_kerFun_one_kerFun_one`: lifting a real PSD kernel to Mathlib's operator-valued RKHS `RKHS.OfKernel`.
- `RKHS.gaussianKernel`, `RKHS.isPsdKernel_gaussianKernel`, `RKHS.isStrictPdKernel_gaussianKernel`: the Gaussian radial basis kernel on any real inner product space, proved positive semidefinite and strictly positive definite for `σ > 0`.
- `RKHS.hardyForwardMultiquadric`, `RKHS.not_isPsdKernel_hardyForwardMultiquadric`: the positive-exponent Hardy multiquadric is not positive semidefinite on `ℝ`.
- `RKHS.inverseMultiquadric`, `RKHS.isPsdKernel_inverseMultiquadric`, `RKHS.isStrictPdKernel_inverseMultiquadric`: the inverse multiquadric kernel as a Laplace scale mixture of Gaussian kernels, proved positive semidefinite and strictly positive definite for `σ > 0`.

**Literature-linked results**

- *theorem, close match* — Permanence under products and linear combinations and radial basis kernel positive definiteness. (45 declarations; Aronszajn 1950; Carmeli, De Vito & Toigo 2006)

**Sources**: [Berlinet & Thomas-Agnan 2004](https://doi.org/10.1007/978-1-4419-9096-9), *Reproducing Kernel Hilbert Spaces in Probability and Statistics*; [Saitoh & Sawano 2016](https://doi.org/10.1007/978-981-10-0530-5), *Theory of Reproducing Kernels and Applications*; [Aronszajn 1950](https://doi.org/10.1090/s0002-9947-1950-0051437-7), *Theory of reproducing kernels*; [Carmeli, De Vito & Toigo 2006](https://doi.org/10.1142/s0219530506000838), *Vector Valued Reproducing Kernel Hilbert Spaces of Integrable Functions and Mercer Theorem*


### Quiggin's Multiplier Extension Theorem for One-Positive-Square Kernels

`PaperLib.Analysis.ReproducingKernel.Quiggin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ReproducingKernel/Quiggin.lean) · 26 public theorems · 2 definitions · 1,494 lines

One-positive-square kernels (`IsOnePositiveSquareKernel`), the rescaled Schur-complement / Kolmogorov factorization lemma (`posSemidef_one_sub_inv_rescaled`), the finite-subset and global Quiggin multiplier extension theorems on arbitrary scalar positive-semidefinite kernels and on complex scalar reproducing kernel Hilbert spaces, and concrete Drury--Arveson and Bergman witnesses.

**Main declarations**

- One-positive-square kernels (`PaperLib.RKHS`): `IsOnePositiveSquareKernel`, `isOnePositiveSquareKernel_def`, `isOnePositiveSquareKernel_iff`, `isOnePositiveSquareKernel_of_rankOne_sub`, `rescaledKernel`, `posSemidef_one_sub_inv_rescaled`, `isNormalizedCompleteNPKernel_rescaledKernel`.
- Quiggin extension theorems (`PaperLib.RKHS`): `exists_multiplier_extension_of_posSemidef_of_isOnePositiveSquareKernel`, `exists_clm_extension_of_isOnePositiveSquareKernel`.
- Witnesses (`PaperLib.RKHS`): `isOnePositiveSquareKernel_druryArvesonKernel`, `exists_clm_extension_druryArveson`, `exists_nontrivial_druryArveson_multiplier_extension`, `not_isOnePositiveSquareKernel_bergman`.

**Literature-linked results**

- *theorem, close match* — Finite-subset and global Quiggin multiplier extension theorems via Kolmogorov factorization and Zorn extension. (26 declarations; Quiggin 1993; McCullough 1992)

**Sources**: [Agler & McCarthy 2002](https://doi.org/10.1090/gsm/044), *Pick Interpolation and Hilbert Function Spaces*; [Paulsen & Raghupathi 2016](https://doi.org/10.1017/cbo9781316219232), *An Introduction to the Theory of Reproducing Kernel Hilbert Spaces*; [Quiggin 1993](https://doi.org/10.1007/bf01358955), *For which reproducing kernel Hilbert spaces is Pick's theorem true?*; [McCullough 1992](https://doi.org/10.1007/bf01193766), *Caratheodory interpolation kernels*


### Non-Convex Representer Theorems on Inner Product and Reproducing Kernel Hilbert Spaces

`PaperLib.Analysis.ReproducingKernel.Representer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ReproducingKernel/Representer.lean) · 34 public theorems · 0 definitions · 707 lines

General finite-sample Schölkopf–Herbrich–Smola representer theorems for arbitrary (possibly non-convex or discontinuous) empirical loss functionals `L : (ι → 𝕜) → ℝ` over any `[RCLike 𝕜]` inner product space `H`, together with scalar reproducing kernel Hilbert space (`RKHS 𝕜 H X 𝕜`) point-evaluation specializations and concrete non-vacuity and sharpness witnesses.

**Main declarations**

- Projection invariance and strict contraction (`RKHS`): `RKHS.instHasOrthogonalProjectionSpanRange`, `RKHS.inner_starProjection_span_range`, `RKHS.norm_starProjection_span_range_le`, `RKHS.norm_starProjection_span_range_lt`.
- Unregularized non-convex representer theory (`RKHS`): `RKHS.range_evalInner_eq`, `RKHS.bddBelow_range_evalInner_iff`, `RKHS.sInf_range_evalInner_eq`, `RKHS.exists_isMinOn_evalInner_iff`, `RKHS.isMinOn_evalInner_sum_smul`, `RKHS.isMinOn_evalInner_starProjection`.
- Generalized Schölkopf–Herbrich–Smola regularized representer theorems (`RKHS`): `RKHS.isMinOn_evalInner_add_starProjection`, `RKHS.mem_span_of_isMinOn_evalInner_add`, `RKHS.exists_eq_sum_smul_of_isMinOn_evalInner_add`, `RKHS.bddBelow_range_evalInner_add_iff`, `RKHS.sInf_range_evalInner_add_eq`, `RKHS.exists_isMinOn_evalInner_add_iff`, `RKHS.isMinOn_evalInner_add_sum_smul`.
- Scalar RKHS point-evaluation specializations (`RKHS`): `RKHS.inner_scalarKer_scalarKer`, `RKHS.sum_smul_scalarKer_apply`, `RKHS.norm_sum_smul_scalarKer_sq`, `RKHS.range_rkhs_eval_eq`, `RKHS.bddBelow_range_rkhs_eval_iff`, `RKHS.sInf_range_rkhs_eval_eq`, `RKHS.exists_isMinOn_rkhs_eval_iff`, `RKHS.isMinOn_rkhs_eval_sum_scalarKer`, `RKHS.isMinOn_rkhs_eval_starProjection`, `RKHS.mem_span_scalarKer_of_isMinOn_rkhs_eval_add`, `RKHS.exists_eq_sum_scalarKer_of_isMinOn_rkhs_eval_add`, `RKHS.bddBelow_range_rkhs_eval_add_iff`, `RKHS.sInf_range_rkhs_eval_add_eq`, `RKHS.exists_isMinOn_rkhs_eval_add_iff`, `RKHS.isMinOn_rkhs_eval_add_sum_scalarKer`.
- Non-vacuity and sharpness witnesses (`RKHS`): `RKHS.nonconvex_representer_witness_euclidean`, `RKHS.non_strictMono_representer_counterexample_euclidean`, `RKHS.rkhs_representer_and_sharpness_witness`.

**Literature-linked results**

- *theorem, close match* — Non-convex Scholkopf-Herbrich-Smola finite-sample representer theorems over general inner product spaces and scalar RKHSs. (34 declarations; Hofmann, Schölkopf & Smola 2008; Carmeli, De Vito, Toigo & Umanità 2010)

**Sources**: [Wahba 1990](https://doi.org/10.1137/1.9781611970128), *Spline Models for Observational Data*; [Saitoh & Sawano 2016](https://doi.org/10.1007/978-981-10-0530-5), *Theory of Reproducing Kernels and Applications*; [Hofmann, Schölkopf & Smola 2008](https://doi.org/10.1214/009053607000000677), *Kernel methods in machine learning*; [Carmeli, De Vito, Toigo & Umanità 2010](https://doi.org/10.1142/s0219530510001503), *Vector valued reproducing kernel Hilbert spaces and universality*


### Cucker--Smale Metric Entropy and $L_\infty$ Covering Numbers for Smooth RKHSs

`PaperLib.Analysis.ReproducingKernel.SmoothSobolev.CoveringNumbers` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ReproducingKernel/SmoothSobolev/CoveringNumbers.lean) · 7 public theorems · 6 definitions · 1,159 lines

This module establishes total boundedness and explicit polynomial $L_\infty$ metric entropy (covering number) bounds on compact subsets of `[0, 1]^d` for Hölder balls, smooth reproducing kernel Hilbert space unit balls, and vector-valued direct-sum RKHS unit balls:

1. **Quantized hat-partition Taylor approximation**: piecewise tensor-product hat-function Taylor interpolation on uniform grids of `[0, 1]^d` with quantized Taylor coefficients.
2. **Hölder ball covering numbers**:
- `RKHS.totallyBounded_unitBall_inHolderClass`: total boundedness in `BoundedContinuousFunction 𝓩 ℝ` for any compact `𝓩 ⊆ NeuralNetwork.unitCube d`.
- `RKHS.log_coveringNumber_unitBall_inHolderClass_le`: explicit finiteness and bound `Real.log ((Metric.coveringNumber ε ℱ).toNat : ℝ) ≤ k_N * ε ^ (-d / lam) * Real.log (2 / ε)` for all `lam > 0` and `0 < ε ≤ 1`.
- `RKHS.log_coveringNumber_unitBall_inHolderClass_pow_le`: pure polynomial bound `Real.log ((Metric.coveringNumber ε ℱ).toNat : ℝ) ≤ k_N * ε ^ (-b)` for any `b > d / lam`.
3. **Smooth RKHS and `ProductRKHS` covering numbers**:
- `RKHS.totallyBounded_unitBall_of_contDiffOn_kernel` and `RKHS.log_coveringNumber_unitBall_of_contDiffOn_kernel_le`: for `C^{2 * (2 * d + 2)}` kernels, finiteness and `Real.log ((Metric.coveringNumber ε ℱ).toNat : ℝ) ≤ k_N * ε ^ (-b)` with `b = (2 * d : ℝ) / (2 * d + 1) ∈ (0, 1)`.
- `RKHS.log_coveringNumber_productRKHS_le`: corresponding bound in `BoundedContinuousFunction 𝓩 (EuclideanSpace ℝ ι)` for the unit ball of `RKHS.ProductRKHS F`.

**Public declarations** (extracted from source; the module docstring lists none)

`restrictToCompactBCF`, `totallyBounded_unitBall_inHolderClass`, `log_coveringNumber_unitBall_inHolderClass_le`, `log_coveringNumber_unitBall_inHolderClass_pow_le`, `totallyBounded_unitBall_of_contDiffOn_kernel`, `log_coveringNumber_unitBall_of_contDiffOn_kernel_le`, `log_coveringNumber_productRKHS_le`

**Literature-linked results**

- *theorem, close match* — Cucker-Smale polynomial metric entropy and covering number bounds for Holder balls and smooth RKHS unit balls. (7 declarations; Cucker & Smale 2001; Zhou 2008)

**Sources**: [DeVore & Lorentz 1993](https://doi.org/10.1007/978-3-662-02888-9), *Constructive Approximation*; [Berlinet & Thomas-Agnan 2004](https://doi.org/10.1007/978-1-4419-9096-9), *Reproducing Kernel Hilbert Spaces in Probability and Statistics*; [Cucker & Smale 2001](https://doi.org/10.1090/s0273-0979-01-00923-5), *On the mathematical foundations of learning*; [Zhou 2008](https://doi.org/10.1016/j.cam.2007.08.023), *Derivative reproducing properties for kernel methods in learning theory*


### Smooth Kernel Feature Maps and the Cucker--Smale RKHS-to-Hölder Embedding

`PaperLib.Analysis.ReproducingKernel.SmoothSobolev.HolderEmbedding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ReproducingKernel/SmoothSobolev/HolderEmbedding.lean) · 9 public theorems · 1 definitions · 1,095 lines

This module establishes higher-order Fréchet smoothness of Hilbert feature maps and the Cucker--Smale embedding of smooth reproducing kernel Hilbert spaces into multivariate Hölder spaces:

1. **Feature-map regularity (`RKHS.contDiffOn_of_inner_eq`)**: if a map `Φ : E → H` into a real Hilbert space satisfies `⟪Φ x, Φ y⟫_ℝ = K (x, y)` on `U ×ˢ U` for an open set `U` and a `C^{2n}` kernel `K`, then `Φ` is `C^n` on `U`. Specializes to `RKHS.contDiffOn_kolmogorovFeature` and `RKHS.contDiffOn_kerFun`.
2. **Compact derivative operator-norm bounds (`RKHS.exists_iteratedFDeriv_bound_of_isCompact`)**: uniform operator-norm bounds on `iteratedFDeriv ℝ k (fun y ↦ ⟪v, Φ y⟫_ℝ) x` for `k ≤ s + 1` and Lipschitz bounds on `iteratedFDeriv ℝ s` over any compact subset `𝓩 ⊆ U`.
3. **Cucker--Smale RKHS-to-Hölder embedding (`RKHS.inHolderClass_of_contDiffOn_kernel`)**: for `d ≥ 1`, `lam > 0`, and `K` of class `C^{2 * (⌊lam⌋₊ + 1)}` on an open neighborhood of `unitCube d ×ˢ unitCube d`, every `f : H` belongs to `NeuralNetwork.InHolderClass d lam (C * ‖f‖)`, with specialization `RKHS.inHolderClass_kolmogorovSpace`.

**Public declarations** (extracted from source; the module docstring lists none)

`contDiffOn_of_inner_eq`, `contDiffOn_kolmogorovFeature`, `contDiffOn_kerFun`, `contDiffOn_iteratedFDeriv`, `continuousOn_iteratedFDeriv_of_contDiffOn`, `norm_iteratedFDeriv_inner_le`, `exists_iteratedFDeriv_bound_of_isCompact`, `inHolderClass_of_contDiffOn_kernel`, `inHolderClass_kolmogorovSpace`

**Literature-linked results**

- *theorem, close match* — Higher-order Frechet differentiability of Hilbert feature maps and Cucker-Smale embedding of smooth RKHSs into Holder spaces. (9 declarations; Cucker & Smale 2001; Zhou 2008)

**Sources**: [DeVore & Lorentz 1993](https://doi.org/10.1007/978-3-662-02888-9), *Constructive Approximation*; [Saitoh & Sawano 2016](https://doi.org/10.1007/978-981-10-0530-5), *Theory of Reproducing Kernels and Applications*; [Cucker & Smale 2001](https://doi.org/10.1090/s0273-0979-01-00923-5), *On the mathematical foundations of learning*; [Zhou 2008](https://doi.org/10.1016/j.cam.2007.08.023), *Derivative reproducing properties for kernel methods in learning theory*


### Direct-Sum Vector-Valued RKHSs, Riesz Duality, and Sup-Norm Bounds

`PaperLib.Analysis.ReproducingKernel.SmoothSobolev.ProductDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ReproducingKernel/SmoothSobolev/ProductDuality.lean) · 35 public theorems · 7 definitions · 390 lines

This module develops finite $L^2$-direct sums of real scalar reproducing kernel Hilbert spaces, Fréchet--Riesz duality pairings, and uniform supremum-norm bounds on compact domains:

1. **Direct-sum vector-valued RKHS (`RKHS.ProductRKHS`)**: Hilbert space structure (`AddCommGroup`, `Module ℝ`, `InnerProductSpace ℝ`, `CompleteSpace`) and `RKHS ℝ (ProductRKHS F) Z (EuclideanSpace ℝ ι)` instance for finite families of real scalar RKHSs `F i` over a common domain `Z`.
2. **Fréchet--Riesz duality (`RKHS.rieszRep`)**: explicit isometric identification `(InnerProductSpace.toDual ℝ H).symm` with pairing and norm identities `RKHS.inner_rieszRep_eq`, `RKHS.inner_eq_rieszRep`, and `RKHS.norm_rieszRep`.
3. **Uniform sup-norm bounds**: pointwise Cauchy--Schwarz kernel bounds `RKHS.abs_apply_le_sqrt_kernel` and uniform supremum bounds `RKHS.exists_sup_bound_of_isCompact` and `RKHS.exists_productRKHS_sup_bound_of_isCompact` over compact subsets and compact spaces.

**Public declarations** (extracted from source; the module docstring lists none)

`ProductRKHS`, `ofLp`, `innerCore`, `toLpLinearIsometryEquiv`, `inner_eq`, `norm_sq_eq`, `norm_coord_le`, `projCLM`, `coeCLMReal`, `apply_eq`, `inner_productRKHS`, `norm_sq_productRKHS`, `productRKHS_apply`, `rieszRep`, `rieszRep_def`, `inner_rieszRep_eq`, `inner_eq_rieszRep`, `norm_rieszRep`, `rieszRep_toDual`, `toDual_rieszRep`, `abs_apply_le_sqrt_kernel`, `exists_sup_bound_of_isCompact`, `exists_sup_bound_of_compactSpace`, `exists_productRKHS_sup_bound_of_isCompact`, `exists_productRKHS_sup_bound_of_compactSpace`

**Literature-linked results**

- *theorem, close match* — Direct-sum kernel representation, Frechet-Riesz duality bounds, and uniform supremum norm control on compact domains. (35 declarations; Carmeli, De Vito & Toigo 2006; Carmeli, De Vito, Toigo & Umanità 2010)

**Sources**: [Berlinet & Thomas-Agnan 2004](https://doi.org/10.1007/978-1-4419-9096-9), *Reproducing Kernel Hilbert Spaces in Probability and Statistics*; [Paulsen & Raghupathi 2016](https://doi.org/10.1017/cbo9781316219232), *An Introduction to the Theory of Reproducing Kernel Hilbert Spaces*; [Carmeli, De Vito & Toigo 2006](https://doi.org/10.1142/s0219530506000838), *Vector Valued Reproducing Kernel Hilbert Spaces of Integrable Functions and Mercer Theorem*; [Carmeli, De Vito, Toigo & Umanità 2010](https://doi.org/10.1142/s0219530510001503), *Vector valued reproducing kernel Hilbert spaces and universality*


### Gaussian RBF Kernel Instantiations and Sharpness Witnesses

`PaperLib.Analysis.ReproducingKernel.SmoothSobolev.Witnesses` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ReproducingKernel/SmoothSobolev/Witnesses.lean) · 11 public theorems · 1 definitions · 360 lines

This module instantiates the smooth RKHS theory on the Gaussian radial basis function (RBF) kernel $K(x, y) = \exp(-\|x - y\|^2)$ on `EuclideanSpace ℝ (Fin d)` and supplies active non-vacuity and sharpness witnesses:

1. **Gaussian RBF kernel (`RKHS.gaussRBFKernel`)**:
- `RKHS.posSemidef_gaussRBFKernel`: positive semidefiniteness in every dimension `d : ℕ` via expansion of $\exp(2 \langle x, y \rangle)$ into rank-one multilinear squares.
- `RKHS.contDiff_gaussRBFKernel`: $C^\omega$ (and $C^n$ for every $n : \mathbb{N}^\omega$) smoothness on `EuclideanSpace ℝ (Fin d) × EuclideanSpace ℝ (Fin d)`.
2. **Active non-vacuity instantiations**:
- `RKHS.nontrivial_gaussianKolmogorovSpace`: nontriviality of the associated Kolmogorov RKHS.
- `RKHS.gaussianKolmogorov_inHolderClass`: explicit Hölder embedding on `unitCube d`.
- `RKHS.gaussianKolmogorov_coveringNumber_bound` and `RKHS.gaussianKolmogorov_product_coveringNumber_bound`: polynomial $L_\infty$ log covering number bounds for scalar and `ProductRKHS` unit balls.
- `RKHS.gaussianKolmogorov_representer_witness`: finite-sample representer projection.
3. **Sharpness and boundary witnesses**:
- `RKHS.not_posSemidef_negGaussianKernel`: negated Gaussian kernel fails positive semidefiniteness.
- `RKHS.not_mem_unitBall_double_kerFun`: doubled kernel feature lies strictly outside the unit ball.
- `RKHS.exists_not_in_sampleSubspace_gaussian`: explicit shifted Gaussian feature vector lying outside a one-point sample span, witnessing strict norm reduction in the representer theorem.

**Public declarations** (extracted from source; the module docstring lists none)

`gaussRBFKernel`, `posSemidef_gaussRBFKernel`, `contDiff_gaussRBFKernel`, `nontrivial_gaussianKolmogorovSpace`, `gaussianKolmogorov_inHolderClass`, `gaussianKolmogorov_coveringNumber_bound`, `gaussianKolmogorov_product_coveringNumber_bound`, `gaussianKolmogorov_representer_witness`, `not_posSemidef_negGaussianKernel`, `not_mem_unitBall_double_kerFun`, `exists_not_in_sampleSubspace_gaussian`

**Literature-linked results**

- *theorem, close match* — Positive semidefiniteness, analytic smoothness, and non-vacuity sharpness witnesses for smooth Sobolev RKHS embeddings. (11 declarations; Cucker & Smale 2001; Aronszajn 1950)

**Sources**: [Berlinet & Thomas-Agnan 2004](https://doi.org/10.1007/978-1-4419-9096-9), *Reproducing Kernel Hilbert Spaces in Probability and Statistics*; [Saitoh & Sawano 2016](https://doi.org/10.1007/978-981-10-0530-5), *Theory of Reproducing Kernels and Applications*; [Cucker & Smale 2001](https://doi.org/10.1090/s0273-0979-01-00923-5), *On the mathematical foundations of learning*; [Aronszajn 1950](https://doi.org/10.1090/s0002-9947-1950-0051437-7), *Theory of reproducing kernels*


### One-Dimensional Taylor–Sobolev Reproducing Kernel Hilbert Spaces

`PaperLib.Analysis.ReproducingKernel.TaylorSobolev.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ReproducingKernel/TaylorSobolev/Basic.lean) · 67 public theorems · 15 definitions · 1,266 lines

This module constructs the canonical one-dimensional Taylor–Sobolev reproducing kernel Hilbert spaces $\mathcal{W}_2^r[a, b]$ directly on Mathlib's `RKHS ℝ H X ℝ` interface, together with their Peano reproducing kernels, smooth embeddings via Taylor's integral remainder formula, and closed-form reproducing kernels on $[0, 1]$ for $r \in \{1, 2, 3\}$ with homogeneous boundary conditions.

**Main declarations**

- Carrier & Hilbert structure: `TaylorSobolev.TaylorSobolevSpace`, `TaylorSobolev.TaylorSobolevSpace.initJet`, `TaylorSobolev.TaylorSobolevSpace.topDeriv`, `TaylorSobolev.mkPair`, `TaylorSobolev.toLpEquiv`, `TaylorSobolev.inner_eq`, `TaylorSobolev.norm_sq_eq`.
- Peano reproducing kernel & `RKHS` instance: `TaylorSobolev.memLp_peanoKernel`, `TaylorSobolev.kernelElem`, `TaylorSobolev.evalCLM`, `TaylorSobolev.evalCLM_apply`, `TaylorSobolev.coeCLM_injective`, `TaylorSobolev.instRKHS`, `TaylorSobolev.scalarKer_eq`, `TaylorSobolev.continuous_kernelElem`, `TaylorSobolev.continuous_kerFun`, `TaylorSobolev.continuous_coe`, `TaylorSobolev.tendstoUniformly_of_tendsto`.
- Smooth embedding: `TaylorSobolev.ofContDiffOn`, `TaylorSobolev.ofContDiffOn_apply`.
- Unit-interval closed-form spline kernels & boundary subspaces: `TaylorSobolev.unitKernel1`, `TaylorSobolev.scalarKer_unit1_apply`, `TaylorSobolev.zeroLeftSubmodule2`, `TaylorSobolev.unitKernel2`, `TaylorSobolev.scalarKer_zeroLeftSubmodule2_apply`, `TaylorSobolev.dirichletSubmodule3`, `TaylorSobolev.unitKernel3`, `TaylorSobolev.scalarKer_dirichletSubmodule3_apply`, `TaylorSobolev.continuous_kerFun_zeroLeftSubmodule2`, `TaylorSobolev.continuous_kerFun_dirichletSubmodule3`, `TaylorSobolev.constOne`, `TaylorSobolev.instNontrivial`, `TaylorSobolev.instNontrivialZeroLeftSubmodule2`, `TaylorSobolev.instNontrivialDirichletSubmodule3`, `TaylorSobolev.not_reproducing_unitKernel2_unconstrained`, `TaylorSobolev.not_reproducing_unitKernel3_unconstrained`.

**Literature-linked results**

- *theorem, close match* — Complete inner-product structure, Peano reproducing kernel property, and Taylor integral remainder representations on [a, b]. (67 declarations; Aronszajn 1950; Zhou 2008)

**Sources**: [Wahba 1990](https://doi.org/10.1137/1.9781611970128), *Spline Models for Observational Data*; [Saitoh & Sawano 2016](https://doi.org/10.1007/978-981-10-0530-5), *Theory of Reproducing Kernels and Applications*; [Aronszajn 1950](https://doi.org/10.1090/s0002-9947-1950-0051437-7), *Theory of reproducing kernels*; [Zhou 2008](https://doi.org/10.1016/j.cam.2007.08.023), *Derivative reproducing properties for kernel methods in learning theory*


### Bivariate Mixed Taylor–Sobolev Reproducing Kernel Hilbert Spaces

`PaperLib.Analysis.ReproducingKernel.TaylorSobolev.Bivariate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ReproducingKernel/TaylorSobolev/Bivariate.lean) · 91 public theorems · 17 definitions · 1,358 lines

This module constructs the bivariate mixed Taylor–Sobolev reproducing kernel Hilbert spaces $\mathcal{W}_2^{(r_1, r_2)}([0, 1]^2)$ as the exact Hilbert tensor product of the one-dimensional Taylor–Sobolev spaces $\mathcal{W}_2^{r_1}[0, 1]$ and $\mathcal{W}_2^{r_2}[0, 1]$ on Mathlib's `RKHS ℝ H X ℝ` interface, together with their product reproducing kernels and the unit-square spaces $\mathcal{W}_2^{(1, 1)}([0, 1]^2)$ and $\mathcal{W}_{2,\mathrm{Dir}}^{(3, 2)}([0, 1]^2)$.

**Main declarations**

- Carrier & Hilbert structure: `TaylorSobolev.BivariateTaylorSobolevSpace`, `TaylorSobolev.mkQuad`, `TaylorSobolev.toLpEquivBiv`, `TaylorSobolev.bivInner_eq`, `TaylorSobolev.bivNorm_sq_eq`, `TaylorSobolev.bottomSlice`, `TaylorSobolev.leftSlice`, `TaylorSobolev.bivInner_eq_sum_edges`.
- Isometric tensor product: `TaylorSobolev.lpProd`, `TaylorSobolev.tensorProd`, `TaylorSobolev.inner_tensorProd`, `TaylorSobolev.norm_tensorProd`, `TaylorSobolev.continuous_tensorProd`.
- Bivariate Peano kernel & `RKHS` instance: `TaylorSobolev.bivKernelElem`, `TaylorSobolev.evalBivCLM`, `TaylorSobolev.evalBivCLM_apply`, `TaylorSobolev.evalBivCLM_tensorProd`, `TaylorSobolev.coeCLM_biv_injective`, `TaylorSobolev.instBivRKHS`, `TaylorSobolev.scalarKer_biv_eq`, `TaylorSobolev.tensorProd_apply`, `TaylorSobolev.scalarKer_biv_apply`, `TaylorSobolev.bottomSlice_zero_apply`, `TaylorSobolev.leftSlice_zero_apply`, `TaylorSobolev.continuous_bivKernelElem`, `TaylorSobolev.continuous_kerFun_biv`, `TaylorSobolev.continuous_coe_biv`, `TaylorSobolev.tendstoUniformly_of_tendsto_biv`, `TaylorSobolev.instNontrivialBiv`.
- Unit-square `(1, 1)` and `(3, 2)` spaces: `TaylorSobolev.scalarKer_biv11_apply`, `TaylorSobolev.inner_biv11_eq`, `TaylorSobolev.inner_biv32_eq`, `TaylorSobolev.bivDirichletSubmodule32`, `TaylorSobolev.isClosed_bivDirichletSubmodule32`, `TaylorSobolev.tensorProd_mem_bivDirichletSubmodule32`, `TaylorSobolev.scalarKer_bivDirichletSubmodule32_eq`, `TaylorSobolev.scalarKer_bivDirichletSubmodule32_apply`, `TaylorSobolev.continuous_kerFun_bivDirichletSubmodule32`, `TaylorSobolev.continuous_coe_bivDirichletSubmodule32`, `TaylorSobolev.tendstoUniformly_of_tendsto_bivDirichletSubmodule32`, `TaylorSobolev.instNontrivialBivDirichletSubmodule32`, `TaylorSobolev.not_mem_bivDirichletSubmodule32_constOne`, `TaylorSobolev.not_reproducing_bivDirichlet32_unconstrained`.

**Literature-linked results**

- *theorem, close match* — Isometric tensor-product equivalence, mixed partial derivative boundedness, and bivariate Peano reproducing property on the unit square. (91 declarations; Aronszajn 1950; Zhou 2008)

**Sources**: [Wahba 1990](https://doi.org/10.1137/1.9781611970128), *Spline Models for Observational Data*; [Saitoh & Sawano 2016](https://doi.org/10.1007/978-981-10-0530-5), *Theory of Reproducing Kernels and Applications*; [Aronszajn 1950](https://doi.org/10.1090/s0002-9947-1950-0051437-7), *Theory of reproducing kernels*; [Zhou 2008](https://doi.org/10.1016/j.cam.2007.08.023), *Derivative reproducing properties for kernel methods in learning theory*


### $L^2$ Fractional Integral Operators and Zero-Initial-Velocity Taylor--Sobolev Subspaces

`PaperLib.Analysis.ReproducingKernel.TaylorSobolev.FractionalOperator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ReproducingKernel/TaylorSobolev/FractionalOperator.lean) · 47 public theorems · 22 definitions · 1,389 lines

We construct bounded $L^2$ fractional integral infrastructure and bivariate coordinate/subspace operators supporting differential, Caputo, and parabolic operators on mixed Taylor--Sobolev reproducing kernel Hilbert spaces $\mathcal{W}_2^{(r_1, r_2)}([0, 1]^2)$:

1. Elementary $L^2((0, 1))$ building blocks (`constLpCLM`, `idLp`, `rpowNegLp`) and bounded elementary tensor-product operators (`lpProdLeftCLM`, `lpProdRightCLM`) on $L^2((0, 1)^2)$ with norm multiplicativity `norm_lpProd` and rectangle factorization `integral_lpProd_rect`.
2. Bounded 1D and fiberwise 2D Riemann--Liouville fractional integral operators `rlL2CLM`, `rlTime2DCLM`, `rlSpace2DCLM` (and their $\beta = 1$ Volterra specializations `volterraIntCLM`, `volterraTime2DCLM`, `volterraSpace2DCLM`) with explicit Schur $L^2$ norm bound $\|I_{0^+}^\beta\| \le 1 / \Gamma(\beta + 1)$ and Peano/semigroup integration identities.
3. Bounded coordinate projections `cornerJetCoordCLM`, `bottomEdgeCoordCLM`, `leftEdgeCoordCLM`, `mixedDerivCLM`, component assembly `mkQuad11CLM`, bottom trace `bottomSliceCLM`, and the closed zero-initial-velocity subspaces `bivZeroVelSubmodule32` and `bivDirichletZeroVelSubmodule32` of $\mathcal{W}_2^{(3, 2)}([0, 1]^2)$ with completeness and non-vacuity witnesses.

**Main declarations**

- `TaylorSobolev.constLpCLM`, `TaylorSobolev.integral_constLpCLM`, `TaylorSobolev.memLp_id_Ioo`, `TaylorSobolev.idLp`, `TaylorSobolev.integral_idLp`, `TaylorSobolev.rpowNegLp`
- `TaylorSobolev.rlL2CLM`, `TaylorSobolev.norm_rlL2CLM_le`, `TaylorSobolev.integral_rlL2CLM_eq`, `TaylorSobolev.volterraIntCLM`, `TaylorSobolev.riemannLiouvilleIntegral_volterra_eq`
- `TaylorSobolev.norm_lpProd`, `TaylorSobolev.integral_lpProd_rect`, `TaylorSobolev.lpProdLeftCLM`, `TaylorSobolev.lpProdRightCLM`
- `TaylorSobolev.rlTime2DCLM`, `TaylorSobolev.rlSpace2DCLM`, `TaylorSobolev.volterraTime2DCLM`, `TaylorSobolev.volterraSpace2DCLM`
- `TaylorSobolev.cornerJetCoordCLM`, `TaylorSobolev.bottomEdgeCoordCLM`, `TaylorSobolev.leftEdgeCoordCLM`, `TaylorSobolev.mixedDerivCLM`, `TaylorSobolev.mkQuad11CLM`
- `TaylorSobolev.bottomSliceCLM`, `TaylorSobolev.bivZeroVelSubmodule32`, `TaylorSobolev.bivDirichletZeroVelSubmodule32`

**Literature-linked results**

- *theorem, close match* — Norm estimates, semigroup composition laws, and coordinate lifting of fractional integral operators on Taylor-Sobolev spaces. (47 declarations; Aronszajn 1950; Zhou 2008)

**Sources**: [Diethelm 2010](https://doi.org/10.1007/978-3-642-14574-2), *The Analysis of Fractional Differential Equations*; [Wahba 1990](https://doi.org/10.1137/1.9781611970128), *Spline Models for Observational Data*; [Aronszajn 1950](https://doi.org/10.1090/s0002-9947-1950-0051437-7), *Theory of reproducing kernels*; [Zhou 2008](https://doi.org/10.1016/j.cam.2007.08.023), *Derivative reproducing properties for kernel methods in learning theory*


### First Spatial Derivative and Unconditional Parabolic Injectivity

`PaperLib.Analysis.ReproducingKernel.TaylorSobolev.ParabolicInjectivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ReproducingKernel/TaylorSobolev/ParabolicInjectivity.lean) · 9 public theorems · 8 definitions · 1,249 lines

Establishes the bounded first spatial derivative operator and unconditional Fourier sine-mode injectivity for the classical and time-fractional parabolic operators on mixed Taylor–Sobolev reproducing kernel Hilbert spaces over $[0, 1]^2$:

1. **Bounded first spatial derivative**: `spatialDeriv1CLM` maps $\mathcal{W}_2^{(3, 2)}([0, 1]^2) \to \mathcal{W}_2^{(1, 1)}([0, 1]^2)$ boundedly and agrees with interior first spatial derivatives (`hasDerivAt_eval_space1`).
2. **Unconditional parabolic injectivity**: for every $\kappa, \beta, \gamma \in \mathbb{R}$, `classicalParabolicDirichletCLM` and (for $0 < \alpha$) `fractionalParabolicDirichletCLM` and `fractionalParabolicDirichletZeroVelCLM` are injective via Fourier sine-mode projection, Stone–Weierstrass completeness, and fractional Volterra contraction; sharpness at $\alpha = 0$ is witnessed by explicit nonzero kernel elements when $\kappa = 0$ and $\gamma \beta = -1$.

**Main declarations**

- `TaylorSobolev.spatialDeriv1CLM`, `TaylorSobolev.spatialDeriv1CLM_apply`, `TaylorSobolev.hasDerivAt_eval_space1`, `TaylorSobolev.spatialDeriv1CLM_tensorProd_ofContDiffOn`
- `TaylorSobolev.injective_classicalParabolicDirichletCLM`, `TaylorSobolev.injective_fractionalParabolicDirichletCLM`, `TaylorSobolev.injective_fractionalParabolicDirichletZeroVelCLM`, `TaylorSobolev.not_injective_fractionalParabolicDirichletCLM_zero`, `TaylorSobolev.not_injective_fractionalParabolicDirichletZeroVelCLM_zero`

**Literature-linked results**

- *theorem, close match* — Fourier sine-mode decoupling and unconditional injectivity for classical and time-fractional parabolic operators on the unit square. (9 declarations; Aronszajn 1950; Zhou 2008)

**Sources**: [Diethelm 2010](https://doi.org/10.1007/978-3-642-14574-2), *The Analysis of Fractional Differential Equations*; [Taylor 2010](https://doi.org/10.1007/978-1-4419-7055-8), *Partial Differential Equations I*; [Aronszajn 1950](https://doi.org/10.1090/s0002-9947-1950-0051437-7), *Theory of reproducing kernels*; [Zhou 2008](https://doi.org/10.1016/j.cam.2007.08.023), *Derivative reproducing properties for kernel methods in learning theory*


### Bounded Differential, Caputo, and Parabolic Operators on Mixed Taylor--Sobolev Spaces

`PaperLib.Analysis.ReproducingKernel.TaylorSobolev.ParabolicOperator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ReproducingKernel/TaylorSobolev/ParabolicOperator.lean) · 34 public theorems · 20 definitions · 1,448 lines

We construct bounded linear differential, Caputo time-fractional, and fractional/classical parabolic operators mapping the bivariate mixed Taylor--Sobolev reproducing kernel Hilbert space $\mathcal{W}_2^{(3, 2)}([0, 1]^2)$ (and its homogeneous boundary and zero-initial-velocity closed subspaces) into $\mathcal{W}_2^{(1, 1)}([0, 1]^2)$, and prove the sharp $L^2$-obstruction at $\alpha \in [1/2, 1)$:

1. Bounded inclusion `inclusion32To11CLM`, second spatial derivative `spatialDeriv2CLM` ($\partial_\zeta^2$), and first time derivative `timeDerivCLM` ($\partial_t$) from $\mathcal{W}_2^{(3, 2)}([0, 1]^2)$ to $\mathcal{W}_2^{(1, 1)}([0, 1]^2)$, together with their Peano evaluation formulas, smooth tensor-product evaluations, and interior classical differentiability theorems (`hasDerivAt_eval_time`, `hasDerivAt_eval_space2`, `iteratedDeriv_two_eval_space`).
2. Bounded Caputo time-fractional derivative operators `caputoTimeCLM` on the full space $\mathcal{W}_2^{(3, 2)}([0, 1]^2)$ for $\alpha < 1/2$ and `caputoTimeZeroVelCLM` on the zero-initial-velocity subspace $\mathcal{W}_{2, \dot{0}}^{(3, 2)}([0, 1]^2)$ for $\alpha < 1$, agreeing pointwise with `MeasureTheory.caputoDeriv` and coinciding on their common domain.
3. Bounded fractional and classical parabolic operators $\mathcal{L} w = {}_{0^+}^c D_t^\alpha w - \kappa w_{\zeta\zeta} + \gamma \beta w$ (`fractionalParabolicCLM`, `fractionalParabolicDirichletCLM`, `classicalParabolicCLM`, `classicalParabolicDirichletCLM`, `fractionalParabolicZeroVelCLM`, `fractionalParabolicDirichletZeroVelCLM`).
4. Sharpness obstruction for $\alpha \in [1/2, 1)$: the smooth Dirichlet witness `dirichletLinearTimeWitness` ($u(\zeta, t) = \zeta(1 - \zeta)t$) lies in $\mathcal{W}_{2, \mathrm{Dir}}^{(3, 2)}([0, 1]^2)$, yet neither its Caputo derivative nor its fractional parabolic image lies in $\mathcal{W}_2^{(1, 1)}([0, 1]^2)$ (`not_exists_biv11_eq_caputo_dirichletLinearTimeWitness`, `not_exists_biv11_eq_fractionalParabolic_dirichletLinearTimeWitness`).

**Main declarations**

- `TaylorSobolev.inclusion32To11CLM`, `TaylorSobolev.inclusion32To11CLM_apply`, `TaylorSobolev.spatialDeriv2CLM`, `TaylorSobolev.spatialDeriv2CLM_apply`, `TaylorSobolev.spatialDeriv2CLM_tensorProd_ofContDiffOn`, `TaylorSobolev.hasDerivAt_eval_space2`, `TaylorSobolev.exists_hasDerivAt_eval_space2`, `TaylorSobolev.iteratedDeriv_two_eval_space`, `TaylorSobolev.timeDerivCLM`, `TaylorSobolev.timeDerivCLM_apply`, `TaylorSobolev.eval_biv32_eq_integral_timeDeriv`, `TaylorSobolev.timeDerivCLM_tensorProd_ofContDiffOn`, `TaylorSobolev.hasDerivAt_eval_time`
- `TaylorSobolev.caputoTimeCLM`, `TaylorSobolev.caputoTimeCLM_apply`, `TaylorSobolev.caputoTimeCLM_apply_eq_caputoDeriv`, `TaylorSobolev.caputoTimeCLM_tensorProd_ofContDiffOn`, `TaylorSobolev.caputoTimeZeroVelCLM`, `TaylorSobolev.caputoTimeZeroVelCLM_apply`, `TaylorSobolev.caputoTimeZeroVelCLM_apply_eq_caputoDeriv`, `TaylorSobolev.caputoTimeZeroVelCLM_eq_caputoTimeCLM`
- `TaylorSobolev.dirichletZeroVelToZeroVelCLM`, `TaylorSobolev.fractionalParabolicCLM`, `TaylorSobolev.fractionalParabolicDirichletCLM`, `TaylorSobolev.classicalParabolicCLM`, `TaylorSobolev.classicalParabolicDirichletCLM`, `TaylorSobolev.fractionalParabolicZeroVelCLM`, `TaylorSobolev.fractionalParabolicDirichletZeroVelCLM`
- `TaylorSobolev.dirichletLinearTimeWitness`, `TaylorSobolev.dirichletLinearTimeWitness_apply`, `TaylorSobolev.not_exists_biv11_eq_caputo_dirichletLinearTimeWitness`, `TaylorSobolev.not_exists_biv11_eq_fractionalParabolic_dirichletLinearTimeWitness`

**Literature-linked results**

- *theorem, close match* — Operator boundedness, zero-trace preservation, and exact Caputo-Riemann integral identities on bivariate Taylor-Sobolev spaces. (34 declarations; Aronszajn 1950; Zhou 2008)

**Sources**: [Diethelm 2010](https://doi.org/10.1007/978-3-642-14574-2), *The Analysis of Fractional Differential Equations*; [Taylor 2010](https://doi.org/10.1007/978-1-4419-7055-8), *Partial Differential Equations I*; [Aronszajn 1950](https://doi.org/10.1090/s0002-9947-1950-0051437-7), *Theory of reproducing kernels*; [Zhou 2008](https://doi.org/10.1016/j.cam.2007.08.023), *Derivative reproducing properties for kernel methods in learning theory*


### Boundary Collocation Degeneracy, Interior Independence, and Pivot Subsequence Density

`PaperLib.Analysis.ReproducingKernel.TaylorSobolev.ParabolicPivotDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ReproducingKernel/TaylorSobolev/ParabolicPivotDensity.lean) · 21 public theorems · 6 definitions · 1,169 lines

Establishes the boundary degeneracy counterexamples, interior collocation linear independence, and unconditional Gram–Schmidt pivot-subsequence density for the classical and Caputo time-fractional parabolic operators on mixed Taylor–Sobolev reproducing kernel Hilbert spaces over $[0, 1]^2$:

1. **Boundary collocation degeneracy**: at $(0, 0)$ (and along the entire bottom edge $t = 0$ for $\alpha < 1$), every image of `classicalParabolicDirichletCLM`, `fractionalParabolicDirichletCLM`, and `fractionalParabolicDirichletZeroVelCLM` vanishes identically. Consequently, on the explicit injective dense sequence `unitSquareDenseOriginPts` starting at $(0, 0)$, the collocation atoms `collocAtom L unitSquareDenseOriginPts` are linearly dependent (`collocAtom ... 0 = 0`).
2. **Interior smooth-bump separation and linear independence**: for any injective sequence of collocation points lying in the open interior $(0, 1)^2$ (such as `unitSquareInteriorDensePts`), smooth compactly supported bumps separate every node from all preceding nodes, even under the nonlocal Caputo fractional derivative ($0 < \alpha < 1$), yielding `LinearIndependent ℝ`.
3. **Unconditional pivot-subsequence density**: for *every* dense sequence `pts : ℕ → [0, 1]^2` (`DenseRange pts`, possibly repeating points or hitting degenerate boundary nodes) and every target point $x \in [0, 1]^2$, there exists a strictly increasing subsequence of Gram–Schmidt pivot indices `idx : ℕ → ℕ` with `collocNormFactor ... (idx n) ≠ 0` and `pts ∘ idx → x`.

**Main declarations**

- `TaylorSobolev.classicalParabolicDirichletCLM_apply_origin`, `TaylorSobolev.fractionalParabolicDirichletCLM_apply_bottom`, `TaylorSobolev.fractionalParabolicDirichletZeroVelCLM_apply_bottom`
- `TaylorSobolev.unitSquareInteriorDensePts`, `TaylorSobolev.unitSquareDenseOriginPts`, `TaylorSobolev.not_linearIndependent_collocAtom_classical_origin`, `TaylorSobolev.not_linearIndependent_collocAtom_frac_origin`, `TaylorSobolev.not_linearIndependent_collocAtom_zeroVel_origin`
- `TaylorSobolev.linearIndependent_collocAtom_classical_of_interior`, `TaylorSobolev.linearIndependent_collocAtom_frac_of_interior`, `TaylorSobolev.linearIndependent_collocAtom_zeroVel_of_interior`
- `TaylorSobolev.exists_pivot_subseq_classical_of_denseRange`, `TaylorSobolev.exists_pivot_subseq_frac_of_denseRange`, `TaylorSobolev.exists_pivot_subseq_zeroVel_of_denseRange`

**Literature-linked results**

- *theorem, close match* — Boundary collocation degeneracy witnesses, interior point-evaluation independence, and unconditional Gram-Schmidt pivot-subsequence density. (21 declarations; Aronszajn 1950; Zhou 2008)

**Sources**: [Wahba 1990](https://doi.org/10.1137/1.9781611970128), *Spline Models for Observational Data*; [Diethelm 2010](https://doi.org/10.1007/978-3-642-14574-2), *The Analysis of Fractional Differential Equations*; [Aronszajn 1950](https://doi.org/10.1090/s0002-9947-1950-0051437-7), *Theory of reproducing kernels*; [Zhou 2008](https://doi.org/10.1016/j.cam.2007.08.023), *Derivative reproducing properties for kernel methods in learning theory*


### Lipschitz Kernels, Taylor Power-Series Universal Kernels, and Vector-Valued Ridge Regression

`PaperLib.Analysis.ReproducingKernel.TaylorUniversal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ReproducingKernel/TaylorUniversal.lean) · 32 public theorems · 7 definitions · 1,203 lines

This module develops Lipschitz regularity, Christmann--Steinwart power-series universality, Gaussian RBF universality, vector-valued density, and finite-sample kernel ridge regression on top of Mathlib's `RKHS` interface (`Mathlib.Analysis.InnerProductSpace.Reproducing`), `TauCeti.IsUniversalKernel`, and `PaperLib.Analysis.PositiveDefinite.HilbertKernelRidge`:

1. **Lipschitz kernels and RKHS functional Lipschitz continuity**: `RKHS.IsLipschitzKernel` bound `|k u u - 2 * k u v + k v v| ≤ r ^ 2 * dist u v ^ 2` (`0 ≤ r`), monotonicity in `r`, and the sharp `(r * ‖f‖)`-Lipschitz bound (`RKHS.IsLipschitzKernel.lipschitzWith`, `RKHS.IsLipschitzKernel.dist_le`, `RKHS.IsLipschitzKernel.lipschitzWith_scalar`) for elements of separable (`IsScalarIdKernel`) and scalar RKHSs.
2. **Gaussian RBF kernel**: `RKHS.gaussianRBF`, positive semidefiniteness (`RKHS.posSemidef_gaussianRBF`), and sharp `(1 / |σ|)`- and `(1 / σ ^ 2)`-Lipschitz regularity (`RKHS.isLipschitzKernel_gaussianRBF`, `RKHS.isLipschitzKernel_gaussianRBF_sq`).
3. **Christmann--Steinwart Taylor power-series universal kernel theorem**: `RKHS.taylorInnerKernel`, positive semidefiniteness (`RKHS.posSemidef_taylorInnerKernel`), elementary ℓ²-tensor feature map and Stone--Weierstrass universality on arbitrary compact subsets of arbitrary real Hilbert spaces (`RKHS.isUniversalKernel_taylorInnerKernel`), and Gaussian RBF universality (`RKHS.isUniversalKernel_gaussianRBF`).
4. **Vector-valued scalar-times-identity universal kernels**: density of separable kernel sections `x ↦ k u x • α` in `C(X, V)` for finite-dimensional `V` (`RKHS.dense_span_scalarId_continuousMap`) and dense range of the continuous embedding `RKHS.toContinuousMap : H →L[ℝ] C(X, V)` (`RKHS.denseRange_toContinuousMap_of_isScalarIdKernel`).
5. **Unnormalized squared-norm kernel ridge regression and matrix representer theorem**: `RKHS.ridgeObjective`, `RKHS.ridgeMinimizer`, global optimality (`RKHS.isLeast_ridgeObjective`, `RKHS.ridgeObjective_lt_of_ne`, `RKHS.eq_ridgeMinimizer_of_isMinOn`), separable representer system (`RKHS.ridgeMinimizer_scalarId_representer`), invertibility of `K + γ • 1` (`RKHS.isUnit_gramMatrix_add_smul`), and closed-form matrix inversion (`RKHS.ridgeMinimizer_scalar_inv_eq`).
6. **Non-vacuity and sharpness witnesses**: concrete Gaussian RBF RKHS witness on the compact unit ball of `EuclideanSpace ℝ (Fin 2)` (`RKHS.exists_universal_lipschitz_gaussianRBF_finTwo`) and non-universality of the constant kernel `1` on `Fin 2` (`RKHS.not_isUniversalKernel_const_finTwo`).

**Main declarations**

- `RKHS.IsLipschitzKernel`, `RKHS.isLipschitzKernel_def`, `RKHS.isLipschitzKernel_iff`, `RKHS.IsLipschitzKernel.nonneg`, `RKHS.IsLipschitzKernel.mono`, `RKHS.IsLipschitzKernel.dist_le`, `RKHS.IsLipschitzKernel.lipschitzWith`, `RKHS.IsLipschitzKernel.lipschitzWith_scalar`.
- `RKHS.gaussianRBF`, `RKHS.gaussianRBF_def`, `RKHS.gaussianRBF_self`, `RKHS.continuous_gaussianRBF`, `RKHS.posSemidef_gaussianRBF`, `RKHS.isLipschitzKernel_gaussianRBF`, `RKHS.isLipschitzKernel_gaussianRBF_sq`.
- `RKHS.taylorInnerKernel`, `RKHS.taylorInnerKernel_def`, `RKHS.posSemidef_taylorInnerKernel`, `RKHS.isUniversalKernel_taylorInnerKernel`, `RKHS.isUniversalKernel_gaussianRBF`.
- `RKHS.toContinuousMap`, `RKHS.toContinuousMap_def`, `RKHS.toContinuousMap_apply`, `RKHS.IsScalarIdKernel.continuous_kernel`, `RKHS.dense_span_scalarId_continuousMap`, `RKHS.denseRange_toContinuousMap_of_isScalarIdKernel`.
- `RKHS.ridgeObjective`, `RKHS.ridgeObjective_def`, `RKHS.ridgeMinimizer`, `RKHS.ridgeMinimizer_def`, `RKHS.isLeast_ridgeObjective`, `RKHS.ridgeObjective_lt_of_ne`, `RKHS.eq_ridgeMinimizer_of_isMinOn`, `RKHS.ridgeMinimizer_scalarId_representer`, `RKHS.isUnit_gramMatrix_add_smul`, `RKHS.ridgeMinimizer_scalar_inv_eq`.
- `RKHS.exists_universal_lipschitz_gaussianRBF_finTwo`, `RKHS.not_isUniversalKernel_const_finTwo`.

**Literature-linked results**

- *theorem, close match* — Christmann-Steinwart Taylor power-series universality, Gaussian RBF universality, vector-valued density, and kernel ridge regression. (32 declarations; Carmeli, De Vito, Toigo & Umanità 2010; Cucker & Smale 2001)

**Sources**: [Berlinet & Thomas-Agnan 2004](https://doi.org/10.1007/978-1-4419-9096-9), *Reproducing Kernel Hilbert Spaces in Probability and Statistics*; [Saitoh & Sawano 2016](https://doi.org/10.1007/978-981-10-0530-5), *Theory of Reproducing Kernels and Applications*; [Carmeli, De Vito, Toigo & Umanità 2010](https://doi.org/10.1142/s0219530510001503), *Vector valued reproducing kernel Hilbert spaces and universality*; [Cucker & Smale 2001](https://doi.org/10.1090/s0273-0979-01-00923-5), *On the mathematical foundations of learning*


### Tensor Product Reproducing Kernel Hilbert Spaces and Multiplicativity of Berezin Invariants

`PaperLib.Analysis.ReproducingKernel.TensorBerezin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ReproducingKernel/TensorBerezin.lean) · 14 public theorems · 0 definitions · 270 lines

Given scalar reproducing kernel Hilbert spaces `H₁` over `X₁` and `H₂` over `X₂` (`RKHS 𝕜 H₁ X₁ 𝕜` and `RKHS 𝕜 H₂ X₂ 𝕜` over `RCLike 𝕜`), this module equips the completed Hilbert tensor product `HilbertTensor 𝕜 H₁ H₂` with its canonical scalar `RKHS` structure over `X₁ × X₂`, proves pure tensor evaluation and reproducing kernel factorization identities, and establishes exact multiplicativity of both the Berezin number and the Berezin norm under completed tensor products `HilbertTensor.mapL` of bounded linear operators. Concrete witnesses on the bidisk Hardy space `HilbertTensor ℂ TauCeti.HardySpace TauCeti.HardySpace` and tensor Jordan/Hardy shifts illustrate both faithful and degenerate regimes.

**Main declarations**

- Tensor product `RKHS` structure (`RKHS`): `instRKHSHilbertTensor`, `hilbertTensor_coe_apply`, `tmul_apply`, `scalarKer_hilbertTensor`, `norm_scalarKer_hilbertTensor`, `scalarKer_hilbertTensor_ne_zero_iff`, `normKerFun_hilbertTensor`.
- Berezin factorization and exact multiplicativity (`RKHS`): `berezinSymbol_mapL`, `berezinSet_mapL`, `berezinNumber_mapL`, `berezinNorm_mapL`.
- Bidisk and mixed tensor-shift witnesses (`RKHS`): `berezinNumber_mapL_hardyShift_hardyShift`, `berezinNorm_mapL_hardyShift_hardyShift`, `norm_mapL_hardyShift_hardyShift`, `mapL_jordanShiftFinTwo_hardyShift_witness`.

**Literature-linked results**

- *theorem, close match* — Canonical RKHS structure on completed Hilbert tensor products, factorization of Berezin symbols, and Berezin norm multiplicativity. (14 declarations; Karaev 2006; Bhunia, Paul & Sen 2022)

**Sources**: [Zhu 2007](https://doi.org/10.1090/surv/138), *Operator Theory in Function Spaces*; [Paulsen & Raghupathi 2016](https://doi.org/10.1017/cbo9781316219232), *An Introduction to the Theory of Reproducing Kernel Hilbert Spaces*; [Karaev 2006](https://doi.org/10.1016/j.jfa.2006.04.030), *Berezin symbol and invertibility of operators on the functional Hilbert spaces*; [Bhunia, Paul & Sen 2022](https://doi.org/10.1007/s11785-022-01305-9), *Inequalities Involving Berezin Norm and Berezin Number*


