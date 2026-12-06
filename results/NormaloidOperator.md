# Normaloid Operator

Area `PaperLib.Analysis.NormaloidOperator` of DeepMind's PaperLib: 10 modules, 437 public theorems, 63 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 84 | Normaloid, Completely Normaloid, and Reducing-Subspace Operator Theory |
| `Cohyponormal` | 27 | Cohyponormal Operators, Reducing Adjoint Eigenspaces, and Complex-Symmetric Rigidity |
| `DirectIntegral` | 69 | Constant-Fiber Direct Integrals, Decomposable Operators, and Cho's Theorem |
| `FiberDirectIntegral` | 30 | Variable-Fiber Direct Integrals of Bounded Operators |
| `Hyponormal` | 90 | Hyponormal Operators, Fine Spectra, Quasinormal Polar Commutation, and Lee's Reduction |
| `IsolatedEigenvalue` | 20 | Isolated Eigenvalues, Coburn's Weyl Theorem, and Countable-Spectrum Normality |
| `PutnamInequality` | 10 | Putnam's Inequality for Hyponormal Operators |
| `SpectralReduction` | 34 | Spectral Reduction, Principal Roots of Normal Operators, and Normaloid Roots |
| `StarParanormal` | 15 | `*-Paranormal` Operators: Quadratic Characterization, Normaloidity, and Istrăţescu Normality |
| `StrongDirectIntegral` | 58 | Strongly Measurable Direct Integrals of Bounded Operators |

### Normaloid, Completely Normaloid, and Reducing-Subspace Operator Theory

`PaperLib.Analysis.NormaloidOperator.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/NormaloidOperator/Basic.lean) · 84 public theorems · 20 definitions · 1,200 lines

Reducing-subspace calculus, nilpotent/involution/quasinormal/symmetry operator classes, Fuglede–Putnam unitary rigidity, the normaloid operator hierarchy, spectral- and numerical-radius characterizations, Istrăţescu's compact and finite-dimensional normality theorems, and 2D Hilbert-space witnesses on `WithLp 2 (ℂ × ℂ)`.

**Main declarations**

- Reducing calculus: `Submodule.IsNontrivial`, `Submodule.IsReducing.pow`, `Submodule.IsReducing.map_subtype`, `ContinuousLinearMap.restrict_pow`, `ContinuousLinearMap.norm_eq_max_norm_restrict_of_isReducing`, `ContinuousLinearMap.isStarNormal_iff_restrict_of_isReducing`, `ContinuousLinearMap.IsReducibleOperator`, `ContinuousLinearMap.IsIrreducibleOperator`.
- Operator classes & rigidity: `ContinuousLinearMap.IsNilpotentOfIndex`, `ContinuousLinearMap.IsInvolutionOperator`, `ContinuousLinearMap.isInvolutionOperator_tfae`, `ContinuousLinearMap.IsQuasinormal`, `ContinuousLinearMap.IsSymmetryOperator`, `ContinuousLinearMap.isSymmetryOperator_tfae`, `ContinuousLinearMap.IsScalarOperator`, `ContinuousLinearMap.IsScalarMultipleOfUnitary`, `ContinuousLinearMap.mem_unitary_of_norm_le_one`, `IsStarNormal.mem_unitary_of_mul_isUnit_eq`, `IsStarNormal.mem_unitary_of_isUnit_mul_eq`.
- Normaloid hierarchy & normality: `ContinuousLinearMap.IsHyponormal`, `ContinuousLinearMap.IsParanormal`, `ContinuousLinearMap.IsKParanormal`, `ContinuousLinearMap.IsNormaloid`, `ContinuousLinearMap.IsHereditarilyNormaloid`, `ContinuousLinearMap.IsCompletelyNormaloid`, `ContinuousLinearMap.isNormaloid_hilbert_tfae`, `ContinuousLinearMap.IsCompletelyNormaloid.isStarNormal_of_isCompactOperator`, `ContinuousLinearMap.isNormaloid_iff_isStarNormal_of_finrank_le_two`, `ContinuousLinearMap.shift2Op`, `ContinuousLinearMap.reflection2Op`.

**Literature-linked results**

- *theorem, close match* — Proves normaloid hierarchy inclusions, spectral- and numerical-radius equivalences, and compact and finite-dimensional normality criteria. (84 declarations; Fuglede 1950; Sheth 1969; Istrăţescu 1967)

**Sources**: [Conway 1985](https://doi.org/10.1007/978-1-4757-3828-5), *A Course in Functional Analysis*; [Conway 1991](https://doi.org/10.1090/surv/036), *The Theory of Subnormal Operators*; [Fuglede 1950](https://doi.org/10.1073/pnas.36.1.35), *A Commutativity Theorem for Normal Operators*; [Sheth 1969](https://doi.org/10.2140/pjm.1969.28.675), *On normaloid operators*; [Istrăţescu 1967](https://doi.org/10.2140/pjm.1967.22.413), *On some hyponormal operators*


### Cohyponormal Operators, Reducing Adjoint Eigenspaces, and Complex-Symmetric Rigidity

`PaperLib.Analysis.NormaloidOperator.Cohyponormal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/NormaloidOperator/Cohyponormal.lean) · 27 public theorems · 1 definitions · 397 lines

Bounded linear operators `T` on a complete inner product space whose adjoint `T.adjoint` is hyponormal (`ContinuousLinearMap.IsCohyponormal`), together with Loewner and norm characterizations, normality equivalence alongside hyponormality, scalar and scalar-shift stability, adjoint-kernel inclusions and reducing adjoint eigenspaces, unitary conjugation invariance, collapse to normality under complex symmetry (`IsCSymmetric` and `IsComplexSymmetric`) for both cohyponormal and hyponormal operators, and concrete separation witnesses on `WithLp 2 (ℂ × ℂ)` and `TauCeti.HardySpace`.

**Main declarations**

- Definition & characterizations: `ContinuousLinearMap.IsCohyponormal`, `ContinuousLinearMap.isCohyponormal_def`, `ContinuousLinearMap.isCohyponormal_iff`, `ContinuousLinearMap.isCohyponormal_iff_adjoint_isHyponormal`, `ContinuousLinearMap.isCohyponormal_iff_norm_le_adjoint`, `ContinuousLinearMap.isCohyponormal_iff_loewner`, `ContinuousLinearMap.isCohyponormal_adjoint_iff`, `ContinuousLinearMap.IsHyponormal.adjoint_isCohyponormal`, `ContinuousLinearMap.IsCohyponormal.adjoint_isHyponormal`, `IsStarNormal.isCohyponormal`, `ContinuousLinearMap.isStarNormal_iff_isHyponormal_and_isCohyponormal`.
- Stability, kernels & reducing eigenspaces: `ContinuousLinearMap.IsCohyponormal.smul`, `ContinuousLinearMap.isCohyponormal_sub_smul_iff`, `ContinuousLinearMap.isCohyponormal_add_smul_iff`, `ContinuousLinearMap.IsCohyponormal.ker_adjoint_le_ker`, `ContinuousLinearMap.IsCohyponormal.ker_adjoint_sub_le_ker_sub`, `ContinuousLinearMap.IsCohyponormal.apply_eq_smul_of_adjoint_apply_eq_star_smul`, `ContinuousLinearMap.IsCohyponormal.isReducing_ker_adjoint_sub`.
- Unitary equivalence & complex-symmetry collapse: `ContinuousLinearMap.isCohyponormal_unitaryConj_iff`, `ContinuousLinearMap.isHyponormal_unitaryConj_iff`, `ContinuousLinearMap.IsCohyponormal.isStarNormal_of_isCSymmetric`, `ContinuousLinearMap.IsCohyponormal.isStarNormal_of_isComplexSymmetric`, `ContinuousLinearMap.IsHyponormal.isStarNormal_of_isCSymmetric`, `ContinuousLinearMap.IsHyponormal.isStarNormal_of_isComplexSymmetric`.
- Separation witnesses: `ContinuousLinearMap.isCohyponormal_reflection2Op`, `ContinuousLinearMap.not_isCohyponormal_shift2Op`, `ContinuousLinearMap.exists_isCohyponormal_not_isStarNormal`, `ContinuousLinearMap.exists_isHyponormal_not_isCohyponormal`.

**Literature-linked results**

- *theorem, close match* — Proves adjoint and Loewner characterizations of cohyponormality, reducing adjoint eigenspaces, and complex-symmetric rigidity results. (27 declarations; Berberian 1962; Coburn 1966; Berkani & Arroud 2004)

**Sources**: [Xia 1983](https://doi.org/10.1007/978-3-0348-5435-1), *Spectral Theory of Hyponormal Operators*; [Martin & Putinar 1989](https://doi.org/10.1007/978-3-0348-7466-3), *Lectures on Hyponormal Operators*; [Berberian 1962](https://doi.org/10.2140/pjm.1962.12.1171), *A note on hyponormal operators*; [Coburn 1966](https://doi.org/10.1307/mmj/1031732778), *Weyl's theorem for nonnormal operators*; [Berkani & Arroud 2004](https://doi.org/10.1017/s144678870000896x), *Generalized Weyl's theorem and hyponormal operators*


### Constant-Fiber Direct Integrals, Decomposable Operators, and Cho's Theorem

`PaperLib.Analysis.NormaloidOperator.DirectIntegral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/NormaloidOperator/DirectIntegral.lean) · 69 public theorems · 12 definitions · 1,050 lines

Constant-fiber direct integrals `DirectIntegral μ H := Lp H 2 μ`, decomposable and diagonalisable operators, their algebraic/norm/adjoint/normality calculus, measurable-subset reducing subspaces with isometric restriction equivalences, Cho's essential-supremum numerical radius formula, and fiberwise numerical-radius normaloidness.

**Main declarations**

- `ContinuousLinearMap.DirectIntegral`, `ContinuousLinearMap.decomposableOp`, `ContinuousLinearMap.IsDecomposableOperator`, `ContinuousLinearMap.diagonalisableOp`, `ContinuousLinearMap.IsDiagonalisableOperator`: direct integrals and decomposable/diagonalisable operators.
- `ContinuousLinearMap.norm_decomposableOp`, `ContinuousLinearMap.decomposableOp_eq_iff`, `ContinuousLinearMap.decomposableOp_mul`, `ContinuousLinearMap.decomposableOp_pow`, `ContinuousLinearMap.adjoint_decomposableOp`, `ContinuousLinearMap.isStarNormal_decomposableOp_iff`, `ContinuousLinearMap.isStarNormal_diagonalisableOp`, `ContinuousLinearMap.ae_pow_eq_smul_one_of_pow_eq_diagonalisableOp`: decomposable operator calculus.
- `ContinuousLinearMap.decomposableIndicatorProj`, `ContinuousLinearMap.decomposableSubspace`, `ContinuousLinearMap.isReducing_decomposableSubspace`, `ContinuousLinearMap.decomposableSubspaceEquiv`, `ContinuousLinearMap.decomposableOpRestrict`, `ContinuousLinearMap.numericalRadius_decomposableOp`, `ContinuousLinearMap.norm_decomposableOpRestrict`, `ContinuousLinearMap.numericalRadius_decomposableOpRestrict`: reducing subspaces and Cho's theorem.
- `ContinuousLinearMap.nonNormaloidLocus`, `ContinuousLinearMap.nonNormaloidSlice`, `ContinuousLinearMap.ae_numericalRadius_eq_norm_of_decomposableRestrict`: fiberwise normaloidness.
- `ContinuousLinearMap.exists_isDiagonalisableOperator_bool`, `ContinuousLinearMap.exists_isDecomposableOperator_not_isDiagonalisableOperator`, `ContinuousLinearMap.exists_not_isDecomposableOperator`: witnesses on `Bool` with `Measure.count`.

**Literature-linked results**

- *theorem, close match* — Proves norm and adjoint calculus for decomposable operators, measurable reducing-subspace equivalences, and the essential-supremum numerical radius formula. (69 declarations; Li 1986; Foias 1963; Albrecht 1979)

**Sources**: [Takesaki 1979](https://doi.org/10.1007/978-1-4612-6188-9), *Theory of Operator Algebras I*; [Sunder 1987](https://doi.org/10.1007/978-1-4613-8669-8), *An Invitation to von Neumann Algebras*; [Li 1986](https://doi.org/10.1016/0024-3795(86)90213-2), *The decomposable numerical radius and numerical radius of a compound matrix*; [Foias 1963](https://doi.org/10.1007/bf01234965), *Spectral maximal spaces and decomposable operators in banach space*; [Albrecht 1979](https://doi.org/10.1007/bf01729357), *On decomposable operators*


### Variable-Fiber Direct Integrals of Bounded Operators

`PaperLib.Analysis.NormaloidOperator.FiberDirectIntegral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/NormaloidOperator/FiberDirectIntegral.lean) · 30 public theorems · 7 definitions · 613 lines

Models variable-fiber Hilbert-space direct integrals $\int_\Lambda^\oplus H_\omega \, d\mu$ via strongly measurable orthogonal projection fields $P : \Lambda \to \mathcal{B}(H)$ with fibers $H_\omega = \mathrm{ran}(P(\omega))$, proves norm, numerical-radius, adjoint, power, and normality formulas for fiberwise decomposable operators, establishes fiberwise normaloidness and normality of completely normaloid $n$-th roots of diagonalisable operators, and provides a variable-dimension fiber witness on `Bool`.

**Main declarations**

- Projection fields & fibers: `ContinuousLinearMap.fiberSpace`, `ContinuousLinearMap.fiberSpace_def`, `ContinuousLinearMap.isClosed_fiberSpace`, `ContinuousLinearMap.fiberOp`, `ContinuousLinearMap.coe_fiberOp_apply`, `ContinuousLinearMap.isReducing_range_of_isProj_commute`, `ContinuousLinearMap.norm_fiberOp_eq_norm_compress`, `ContinuousLinearMap.numericalRadius_fiberOp_eq_compress`, `ContinuousLinearMap.isNormaloid_fiberOp_iff_compress`, `ContinuousLinearMap.isStarNormal_fiberOp_iff_compress`, `ContinuousLinearMap.IsProjField`, `ContinuousLinearMap.isProjField_iff`, `ContinuousLinearMap.IsProjField.restrict`.
- Variable-fiber direct integral & decomposable operators: `ContinuousLinearMap.FiberDirectIntegral`, `ContinuousLinearMap.isClosed_fiberDirectIntegral`, `ContinuousLinearMap.instCompleteSpaceFiberDirectIntegral`, `ContinuousLinearMap.mem_fiberDirectIntegral_iff`, `ContinuousLinearMap.isReducing_fiberDirectIntegral_strongDecomposableOp`, `ContinuousLinearMap.fiberDecomposableOp`, `ContinuousLinearMap.fiberDecomposableOp_def`, `ContinuousLinearMap.coe_fiberDecomposableOp_apply`, `ContinuousLinearMap.fiberDiagonalisableOp`, `ContinuousLinearMap.fiberDiagonalisableOp_def`, `ContinuousLinearMap.coe_fiberDiagonalisableOp_apply`, `ContinuousLinearMap.norm_fiberDecomposableOp`, `ContinuousLinearMap.numericalRadius_fiberDecomposableOp`, `ContinuousLinearMap.adjoint_fiberDecomposableOp`, `ContinuousLinearMap.fiberDecomposableOp_pow`, `ContinuousLinearMap.isStarNormal_fiberDecomposableOp_iff`, `IsCompletelyNormaloid.ae_isNormaloid_compress_fiberDecomposableOp`, `IsCompletelyNormaloid.ae_isNormaloid_fiberDecomposableOp`, `IsCompletelyNormaloid.isStarNormal_fiberDecomposableOp_of_pow_eq_fiberDiagonalisableOp`.
- Variable-dimension witness: `ContinuousLinearMap.varProjField`, `ContinuousLinearMap.isProjField_varProjField`, `ContinuousLinearMap.finrank_fiberSpace_varProjField_false`, `ContinuousLinearMap.finrank_fiberSpace_varProjField_true`.

**Literature-linked results**

- *theorem, related* — Proves norm and numerical radius identities via fiber compression and characterizes fiberwise normaloid and normal operators. (30 declarations; Radjabalipour 1978; Albrecht 1979; Calkin 1941)

**Sources**: [Takesaki 1979](https://doi.org/10.1007/978-1-4612-6188-9), *Theory of Operator Algebras I*; [Stratila & Zsido 2019](https://doi.org/10.1017/9781108654975), *Lectures on von Neumann Algebras*; [Radjabalipour 1978](https://doi.org/10.2140/pjm.1978.77.243), *Equivalence of decomposable and 2-decomposable operators*; [Albrecht 1979](https://doi.org/10.1007/bf01729357), *On decomposable operators*; [Calkin 1941](https://doi.org/10.2307/1968771), *Two-Sided Ideals and Congruences in the Ring of Bounded Operators in Hilbert Space*


### Hyponormal Operators, Fine Spectra, Quasinormal Polar Commutation, and Lee's Reduction

`PaperLib.Analysis.NormaloidOperator.Hyponormal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/NormaloidOperator/Hyponormal.lean) · 90 public theorems · 8 definitions · 1,344 lines

Further structural theory of Hilbert- and Banach-space operators built on `PaperLib.Analysis.NormaloidOperator.Basic`, `TauCeti.Analysis.InnerProductSpace.Polar.Bounded`, and `PaperLib.Analysis.Fredholm.EssentialSpectrum`:

- `*-paranormal` and `EP` (equal-projection / closed equal-range) operator classes on Hilbert spaces, including the closed-range kernel characterization of `EP` operators.
- The classical fine-spectrum partition of `spectrum 𝕜 T` into `pointSpectrum`, `residualSpectrum`, and `continuousSpectrum`, the isolated finite-multiplicity eigenvalues `isolatedFiniteEigenvalues` (`π₀₀(T)`), vanishing of the residual spectrum for normal and self-adjoint operators, and Weyl's identification `π₀₀(T) = σ(T) \ σ_ess(T)` for self-adjoint operators.
- Nonzero essential-spectrum and point-spectrum symmetry of products (`AB` vs `BA`), using Mathlib's `spectrum.nonzero_mul_comm` via the Calkin algebra.
- Quasinormal polar commutation (`T.IsQuasinormal ↔ Commute T.polarFactor T.modulus`) and reducing eigenspaces of `|T|`.
- Hyponormal operator theory: scalar-shift invariance, Stampfli's eigenspace reduction, Ando--Berberian--Stampfli compact and finite-dimensional normality, invertibility closure, Xia's canonical isometric factorization `hyponormalIsometry`, and Lee's norm-attaining `|T|`-eigenspace invariance and finite-dimensional reduction theorem.
- Concrete non-vacuity and sharpness witnesses on `WithLp 2 (ℂ × ℂ)` and `HardySpace`.

**Main declarations**

- Operator classes: `ContinuousLinearMap.IsStarParanormal`, `ContinuousLinearMap.IsEPOperator`, `ContinuousLinearMap.isEPOperator_iff_ker_eq_ker_adjoint`, `ContinuousLinearMap.IsHyponormal.isStarParanormal`.
- Fine spectrum partition: `ContinuousLinearMap.pointSpectrum`, `ContinuousLinearMap.residualSpectrum`, `ContinuousLinearMap.continuousSpectrum`, `ContinuousLinearMap.isolatedFiniteEigenvalues`, `ContinuousLinearMap.pointSpectrum_union_residualSpectrum_union_continuousSpectrum`, `ContinuousLinearMap.residualSpectrum_eq_empty_of_isStarNormal`.
- Product spectral symmetry: `spectrum.nonzero_mul_comm` (Mathlib), `ContinuousLinearMap.essentialSpectrum_mul_diff_zero_comm`, `ContinuousLinearMap.essentialSpectrum_comp_diff_zero_comm`, `ContinuousLinearMap.pointSpectrum_mul_diff_zero_comm`.
- Quasinormal polar commutation: `ContinuousLinearMap.isQuasinormal_iff_commute_polarFactor_modulus`, `ContinuousLinearMap.IsQuasinormal.isReducing_ker_modulus_sub`.
- Hyponormal theory: `ContinuousLinearMap.isHyponormal_sub_smul_iff`, `ContinuousLinearMap.IsHyponormal.isReducing_ker_sub`, `ContinuousLinearMap.IsHyponormal.isStarNormal_of_isCompactOperator`, `ContinuousLinearMap.IsHyponormal.isStarNormal_of_finiteDimensional`, `ContinuousLinearMap.IsHyponormal.inv_units`, `ContinuousLinearMap.IsHyponormal.ringInverse`, `ContinuousLinearMap.hyponormalIsometry`, `ContinuousLinearMap.IsHyponormal.isometry_hyponormalIsometry`, `ContinuousLinearMap.IsHyponormal.mem_unitary_hyponormalIsometry_of_ker_eq_ker_adjoint`, `ContinuousLinearMap.IsHyponormal.polarFactor_mem_ker_modulus_sub_norm`, `ContinuousLinearMap.IsHyponormal.isReducing_ker_modulus_sub_norm_of_finiteDimensional`, `ContinuousLinearMap.IsHyponormal.restrict_polarFactor_mem_unitary_of_finiteDimensional`.

**Literature-linked results**

- *theorem, close match* — Proves Stampfli eigenspace reduction, Ando-Berberian-Stampfli compact normality, quasinormal polar commutation, and norm-attaining reduction results. (90 declarations; Stampfli 1962; Andô 1963; Han & Kim 2004)

**Sources**: [Martin & Putinar 1989](https://doi.org/10.1007/978-3-0348-7466-3), *Lectures on Hyponormal Operators*; [Xia 1983](https://doi.org/10.1007/978-3-0348-5435-1), *Spectral Theory of Hyponormal Operators*; [Stampfli 1962](https://doi.org/10.2140/pjm.1962.12.1453), *Hyponormal operators*; [Andô 1963](https://doi.org/10.1090/s0002-9939-1963-0145353-4), *On hyponormal operators*; [Han & Kim 2004](https://doi.org/10.1007/s00020-002-1217-5), *A Note on *-paranormal Operators*


### Isolated Eigenvalues, Coburn's Weyl Theorem, and Countable-Spectrum Normality

`PaperLib.Analysis.NormaloidOperator.IsolatedEigenvalue` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/NormaloidOperator/IsolatedEigenvalue.lean) · 20 public theorems · 0 definitions · 800 lines

For hyponormal (and shift-hereditarily normaloid) operators on a complex Hilbert space, this module establishes Stampfli's isolated spectral point theorem, invertibility of the orthogonal-complement restriction at isolated spectral points, Coburn's Weyl theorem identifying `spectrum ℂ T \ weylSpectrum ℂ T = isolatedFiniteEigenvalues ℂ T`, and the Putnam--Stampfli normality theorems under countable spectrum or countable Weyl spectrum.

**Main declarations**

- Stampfli's isolated spectral point theorem: `ContinuousLinearMap.mem_pointSpectrum_of_sub_smul_isHereditarilyNormaloid`, `ContinuousLinearMap.IsHyponormal.mem_pointSpectrum_of_not_accPt_spectrum`.
- Orthogonal-complement invertibility and Weyl kernel symmetry: `ContinuousLinearMap.IsHyponormal.notMem_spectrum_restrict_orthogonal_ker_sub_of_not_accPt`, `ContinuousLinearMap.IsHyponormal.isUnit_restrict_orthogonal_ker_sub_of_not_accPt`, `ContinuousLinearMap.IsHyponormal.ker_eq_ker_adjoint_of_isFredholm_of_index_eq_zero`, `ContinuousLinearMap.IsHyponormal.ker_eq_ker_adjoint_of_notMem_weylSpectrum`, `ContinuousLinearMap.IsHyponormal.isUnit_iff_notMem_weylSpectrum_and_ker_eq_bot`.
- Coburn's Weyl theorem: `ContinuousLinearMap.IsHyponormal.mem_isolatedFiniteEigenvalues_iff`, `ContinuousLinearMap.IsHyponormal.sdiff_weylSpectrum_eq_isolatedFiniteEigenvalues`, `ContinuousLinearMap.IsHyponormal.disjoint_weylSpectrum_isolatedFiniteEigenvalues`, `ContinuousLinearMap.IsHyponormal.weylSpectrum_union_isolatedFiniteEigenvalues`.
- Putnam--Stampfli countable-spectrum normality: `ContinuousLinearMap.countable_isolatedFiniteEigenvalues`, `ContinuousLinearMap.IsHyponormal.isStarNormal_of_countable_spectrum`, `ContinuousLinearMap.IsHyponormal.isStarNormal_of_countable_weylSpectrum`.
- Witnesses: `ContinuousLinearMap.spectrum_shift2Op`, `ContinuousLinearMap.countable_spectrum_shift2Op`, `ContinuousLinearMap.not_isStarNormal_shift2Op`, `ContinuousLinearMap.spectrum_reflection2Op`, `ContinuousLinearMap.weylSpectrum_reflection2Op`, `ContinuousLinearMap.isolatedFiniteEigenvalues_reflection2Op`.

**Literature-linked results**

- *theorem, close match* — Proves isolated spectral points are eigenvalues for hereditarily normaloid operators, Coburn Weyl theorem for hyponormal operators, and countable-spectrum normality. (20 declarations; Coburn 1966; Berberian 1969; Uchiyama 2005)

**Sources**: [Conway 1991](https://doi.org/10.1090/surv/036), *The Theory of Subnormal Operators*; [Xia 1983](https://doi.org/10.1007/978-3-0348-5435-1), *Spectral Theory of Hyponormal Operators*; [Coburn 1966](https://doi.org/10.1307/mmj/1031732778), *Weyl's theorem for nonnormal operators*; [Berberian 1969](https://doi.org/10.1307/mmj/1029000272), *An extension of Weyl's theorem to a class of not necessarily normal operators*; [Uchiyama 2005](https://doi.org/10.1007/s00020-005-1386-0), *On the Isolated Points of the Spectrum of Paranormal Operators*


### Putnam's Inequality for Hyponormal Operators

`PaperLib.Analysis.NormaloidOperator.PutnamInequality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/NormaloidOperator/PutnamInequality.lean) · 10 public theorems · 2 definitions · 465 lines

Putnam's area-measure inequality for hyponormal operators on complex Hilbert spaces, proved unconditionally under standard Lean axioms via Vitali disk packing and Voiculescu's disk-packing self-commutator bound (`PaperLib.Analysis.OperatorTheory.VoiculescuPackingBound`), together with its null-area normality corollary, normal and finite-dimensional base cases, a non-hyponormal sharpness counterexample (`shift2Op`), and equality for the unilateral shift `lp.unilateralShift`.

**Main results**

- `ContinuousLinearMap.IsHyponormal.putnam_inequality`: `ENNReal.ofReal (Real.pi * ‖T.adjoint * T - T * T.adjoint‖) ≤` `MeasureTheory.volume (spectrum ℂ T)`.
- `ContinuousLinearMap.IsHyponormal.norm_selfCommutator_le_div_pi`: `‖T.adjoint * T - T * T.adjoint‖ ≤ (MeasureTheory.volume (spectrum ℂ T)).toReal / Real.pi`.
- `ContinuousLinearMap.IsHyponormal.isStarNormal_of_volume_spectrum_eq_zero`: any hyponormal operator whose spectrum has planar Lebesgue measure zero is normal.
- `ContinuousLinearMap.putnam_inequality_of_isStarNormal`, `ContinuousLinearMap.IsHyponormal.putnam_inequality_of_finiteDimensional`: direct normal and finite-dimensional proofs.
- `ContinuousLinearMap.not_isHyponormal_shift2Op`, `ContinuousLinearMap.shift2Op_violates_putnam_inequality`: sharpness witness refuting the inequality when hyponormality is omitted.
- `lp.isHyponormal_unilateralShift`, `lp.spectrum_unilateralShift`, `lp.putnam_eq_unilateralShift`: exact equality for the unilateral shift on `ℓ²(ℕ)`.

**Literature-linked results**

- *theorem, exact match* — Proves Putnam area-measure inequality bounding the self-commutator norm of hyponormal operators and deduces normality when spectrum has measure zero. (10 declarations; Putnam 1970; Berger & Shaw 1973)

**Sources**: [Martin & Putinar 1989](https://doi.org/10.1007/978-3-0348-7466-3), *Lectures on Hyponormal Operators*; [Xia 1983](https://doi.org/10.1007/978-3-0348-5435-1), *Spectral Theory of Hyponormal Operators*; [Putnam 1970](https://doi.org/10.1007/bf01111839), *An inequality for the area of hyponormal spectra*; [Berger & Shaw 1973](https://doi.org/10.1090/s0002-9904-1973-13375-0), *Selfcommutators of multicyclic hyponormal operators are always trace class*


### Spectral Reduction, Principal Roots of Normal Operators, and Normaloid Roots

`PaperLib.Analysis.NormaloidOperator.SpectralReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/NormaloidOperator/SpectralReduction.lean) · 34 public theorems · 4 definitions · 903 lines

Flags: 1 formalization caveat

Unconditional principal `n`-th roots of bounded normal operators via the Borel functional calculus, kernel/closed-range reducing decompositions for normal operators, Conway's reducibility theorem for operators commuting with non-scalar normal operators, the spectral-annulus normality criterion for roots of normal operators, fiberwise direct-integral normality bridges, and separable cyclic `*`-reducing subspaces.

**Main declarations**

- Principal `n`-th roots: `Complex.principalNthRoot`, `Complex.norm_principalNthRoot`, `Complex.principalNthRoot_pow`, `Complex.measurable_principalNthRoot`, `ContinuousLinearMap.principalNthRootOp`, `ContinuousLinearMap.isStarNormal_principalNthRootOp`, `ContinuousLinearMap.principalNthRootOp_pow`, `ContinuousLinearMap.exists_isStarNormal_pow_eq`.
- Kernel/range reducing decomposition: `IsStarNormal.orthogonal_ker_eq_topologicalClosure_range`, `IsStarNormal.orthogonal_topologicalClosure_range_eq_ker`, `IsStarNormal.isReducing_ker_of_commute`, `IsStarNormal.isReducing_topologicalClosure_range_of_commute`, `ContinuousLinearMap.isReducing_ker_pow_of_isStarNormal`, `ContinuousLinearMap.isReducing_topologicalClosure_range_pow_of_isStarNormal` (reusing Mathlib's `ContinuousLinearMap.IsStarNormal.ker_adjoint_eq_ker` and `ContinuousLinearMap.IsStarNormal.orthogonal_range`).
- Conway reducibility: `ContinuousLinearMap.isReducibleOperator_of_commute_isStarNormal_not_isScalarOperator`, `IsStarNormal.isReducibleOperator_of_one_lt_rank`.
- Spectral-annulus root theorem: `ContinuousLinearMap.norm_apply_eq_norm_adjoint_apply_of_isStarNormal_pow`, `ContinuousLinearMap.isStarNormal_of_isStarNormal_pow_of_reducing_norm_pow`, `ContinuousLinearMap.IsCompletelyNormaloid.isStarNormal_of_isStarNormal_pow`.
- Direct-integral normaloid bridge: `ContinuousLinearMap.IsCompletelyNormaloid.ae_isNormaloid`, `ContinuousLinearMap.IsNormaloid.isScalarMultipleOfUnitary_of_pow_eq_smul_one`, `ContinuousLinearMap.IsNormaloid.isStarNormal_of_pow_eq_smul_one`, `ContinuousLinearMap.IsCompletelyNormaloid.isStarNormal_of_pow_eq_diagonalisableOp`.
- Separable cyclic `*`-reducing subspace: `ContinuousLinearMap.starWordEval`, `ContinuousLinearMap.cyclicStarSubspace`, `ContinuousLinearMap.self_mem_cyclicStarSubspace`, `ContinuousLinearMap.isClosed_cyclicStarSubspace`, `ContinuousLinearMap.instSeparableSpaceCyclicStarSubspace`, `ContinuousLinearMap.isReducing_cyclicStarSubspace`, `ContinuousLinearMap.isStarNormal_iff_forall_restrict_cyclicStarSubspace`.

**Literature-linked results**

- *theorem, close match* — Proves principal root laws, kernel/range reducing decompositions for normal operators, Conway reducibility, and spectral-annulus root normality. (34 declarations; Fuglede 1950; Putnam 1951; Wermer 1952; Radjabalipour 1987)

**Sources**: [Conway 1985](https://doi.org/10.1007/978-1-4757-3828-5), *A Course in Functional Analysis*; [Conway 1991](https://doi.org/10.1090/surv/036), *The Theory of Subnormal Operators*; [Fuglede 1950](https://doi.org/10.1073/pnas.36.1.35), *A Commutativity Theorem for Normal Operators*; [Putnam 1951](https://doi.org/10.2307/2372180), *On Normal Operators in Hilbert Space*; [Wermer 1952](https://doi.org/10.1090/s0002-9939-1952-0048700-x), *On invariant subspaces of normal operators*; [Radjabalipour 1987](https://doi.org/10.1007/bf01168010), *An extension of Putnam-Fuglede theorem for hyponormal operators*


### `*-Paranormal` Operators: Quadratic Characterization, Normaloidity, and Istrăţescu Normality

`PaperLib.Analysis.NormaloidOperator.StarParanormal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/NormaloidOperator/StarParanormal.lean) · 15 public theorems · 4 definitions · 607 lines

This module develops the structural theory of `*-paranormal` bounded Hilbert-space operators (`ContinuousLinearMap.IsStarParanormal`, defined in `PaperLib.Analysis.NormaloidOperator.Hyponormal` by `‖T.adjoint x‖ ^ 2 ≤ ‖(T ^ 2) x‖ * ‖x‖` for every `x : H`):

- The quadratic positive-operator characterization `ContinuousLinearMap.isStarParanormal_iff_quadratic_nonneg`: `(T.adjoint ^ 2) * (T ^ 2) - 2k (T * T.adjoint) + k^2 I ≥ 0` for all `k > 0`.
- Stability under scalar multiplication (`IsStarParanormal.smul`) and restriction to closed invariant subspaces (`IsStarParanormal.restrict`), together with the kernel inclusion `IsStarParanormal.ker_le_ker_adjoint`.
- The three-power norm inequality `IsStarParanormal.pow_three_norm_apply_le`: `‖(T ^ m) x‖ ^ 3 ≤ ‖(T ^ (m - 1)) x‖ ^ 2 * ‖(T ^ (m + 2)) x‖` for `m ≥ 1`.
- Membership in the normaloid hierarchy (`IsStarParanormal.isNormaloid`, `IsStarParanormal.isHereditarilyNormaloid`, `IsStarParanormal.isCompletelyNormaloid`) and Istrăţescu's compact and finite-dimensional normality theorems (`IsStarParanormal.isStarNormal_of_isCompactOperator`, `IsStarParanormal.isStarNormal_of_finiteDimensional`) over `ℂ`.
- Separation witnesses on `ℓ²(ℕ, ℂ)` via the weighted right shift `starParanormalShiftOp` with weights `(1, 1/2, 2, 2, ...)`, proving that `starParanormalShiftOp` is `*-paranormal` while failing to be paranormal, hyponormal, or normal.

**Main declarations**

- `ContinuousLinearMap.isStarParanormal_iff_quadratic_nonneg`
- `ContinuousLinearMap.IsStarParanormal.smul`
- `ContinuousLinearMap.IsStarParanormal.restrict`
- `ContinuousLinearMap.IsStarParanormal.ker_le_ker_adjoint`
- `ContinuousLinearMap.IsStarParanormal.pow_three_norm_apply_le`
- `ContinuousLinearMap.IsStarParanormal.isNormaloid`
- `ContinuousLinearMap.IsStarParanormal.isHereditarilyNormaloid`
- `ContinuousLinearMap.IsStarParanormal.isCompletelyNormaloid`
- `ContinuousLinearMap.IsStarParanormal.isStarNormal_of_isCompactOperator`
- `ContinuousLinearMap.IsStarParanormal.isStarNormal_of_finiteDimensional`
- `ContinuousLinearMap.starParanormalShiftOp`, `ContinuousLinearMap.starParanormalShiftOp_apply`
- `ContinuousLinearMap.isStarParanormal_starParanormalShiftOp`
- `ContinuousLinearMap.not_isParanormal_starParanormalShiftOp`
- `ContinuousLinearMap.not_isHyponormal_starParanormalShiftOp`
- `ContinuousLinearMap.not_isStarNormal_starParanormalShiftOp`

**Literature-linked results**

- *theorem, close match* — Proves quadratic characterizations of *-paranormal operators, three-power norm inequalities, normaloidity, and compact normality theorems. (15 declarations; Furuta 1967; Han & Kim 2004; Duggal, Jeon & Kim 2012; Istrăţescu 1967)

**Sources**: [Xia 1983](https://doi.org/10.1007/978-3-0348-5435-1), *Spectral Theory of Hyponormal Operators*; [Martin & Putinar 1989](https://doi.org/10.1007/978-3-0348-7466-3), *Lectures on Hyponormal Operators*; [Furuta 1967](https://doi.org/10.3792/pja/1195521514), *On the class of paranormal operators*; [Han & Kim 2004](https://doi.org/10.1007/s00020-002-1217-5), *A Note on *-paranormal Operators*; [Duggal, Jeon & Kim 2012](https://doi.org/10.1016/j.laa.2011.06.002), *On *-paranormal contractions and properties for *-class A operators*; [Istrăţescu 1967](https://doi.org/10.2140/pjm.1967.22.413), *On some hyponormal operators*


### Strongly Measurable Direct Integrals of Bounded Operators

`PaperLib.Analysis.NormaloidOperator.StrongDirectIntegral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/NormaloidOperator/StrongDirectIntegral.lean) · 58 public theorems · 5 definitions · 1,116 lines

Strongly-operator-measurable essentially bounded operator fields on separable complex Hilbert spaces, their direct-integral operator calculus, Cho's essential-supremum numerical-radius theorem, fiberwise normaloidness of completely normaloid strongly decomposable operators, and a strict separation witness from operator-norm measurable fields on `ℓ²(ℕ)`.

**Main declarations**

- Strongly measurable fields: `ContinuousLinearMap.IsStronglyMeasurableOpField`, `ContinuousLinearMap.isStronglyMeasurableOpField_iff`, `ContinuousLinearMap.IsStronglyMeasurableOpField.of_memLp_top`, `ContinuousLinearMap.IsStronglyMeasurableOpField.aestronglyMeasurable_apply`, `ContinuousLinearMap.IsStronglyMeasurableOpField.mul`, `ContinuousLinearMap.IsStronglyMeasurableOpField.adjoint`, `ContinuousLinearMap.IsStronglyMeasurableOpField.aemeasurable_norm`, `ContinuousLinearMap.IsStronglyMeasurableOpField.memLp_top_norm`, `ContinuousLinearMap.IsStronglyMeasurableOpField.aemeasurable_numericalRadius`, `ContinuousLinearMap.IsStronglyMeasurableOpField.memLp_top_numericalRadius`.
- Strongly measurable decomposable operators & Cho's theorem: `ContinuousLinearMap.strongDecomposableOp`, `ContinuousLinearMap.IsStrongDecomposableOperator`, `ContinuousLinearMap.isStrongDecomposableOperator_iff`, `ContinuousLinearMap.IsDecomposableOperator.isStrongDecomposableOperator`, `ContinuousLinearMap.strongDecomposableOp_add`, `ContinuousLinearMap.strongDecomposableOp_smul`, `ContinuousLinearMap.strongDecomposableOp_sub`, `ContinuousLinearMap.strongDecomposableOp_mul`, `ContinuousLinearMap.strongDecomposableOp_pow`, `ContinuousLinearMap.strongDecomposableOp_diagonal_eq_diagonalisableOp`, `ContinuousLinearMap.norm_strongDecomposableOp_le`, `ContinuousLinearMap.norm_strongDecomposableOp`, `ContinuousLinearMap.strongDecomposableOp_eq_iff`, `ContinuousLinearMap.adjoint_strongDecomposableOp`, `ContinuousLinearMap.isStarNormal_strongDecomposableOp_iff`, `ContinuousLinearMap.numericalRadius_strongDecomposableOp`, `ContinuousLinearMap.commute_decomposableIndicatorProj_strongDecomposableOp`, `ContinuousLinearMap.isReducing_decomposableSubspace_strongDecomposableOp`, `ContinuousLinearMap.strongDecomposableOpRestrict`, `ContinuousLinearMap.strongDecomposableOpRestrict_def`, `ContinuousLinearMap.coe_strongDecomposableOpRestrict_apply`, `ContinuousLinearMap.norm_strongDecomposableOpRestrict`, `ContinuousLinearMap.numericalRadius_strongDecomposableOpRestrict`, `ContinuousLinearMap.IsCompletelyNormaloid.ae_isNormaloid_strongDecomposableOp`.
- Separation witness: `ContinuousLinearMap.phaseShiftField`, `ContinuousLinearMap.phaseShiftField_apply_coord`, `ContinuousLinearMap.isStronglyMeasurableOpField_phaseShiftField`, `ContinuousLinearMap.not_memLp_top_phaseShiftField`, `ContinuousLinearMap.exists_isStrongDecomposableOperator_not_isDecomposableOperator`.

**Literature-linked results**

- *theorem, close match* — Proves strong direct-integral algebraic and norm calculus, reducing subspace restrictions, and essential-supremum numerical radius formulas. (58 declarations; Foias 1963; Radjabalipour 1978; Li 1986)

**Sources**: [Kadison & Ringrose 1992](https://doi.org/10.1007/978-1-4612-2968-1), *Fundamentals of the Theory of Operator Algebras*; [Takesaki 1979](https://doi.org/10.1007/978-1-4612-6188-9), *Theory of Operator Algebras I*; [Foias 1963](https://doi.org/10.1007/bf01234965), *Spectral maximal spaces and decomposable operators in banach space*; [Radjabalipour 1978](https://doi.org/10.2140/pjm.1978.77.243), *Equivalence of decomposable and 2-decomposable operators*; [Li 1986](https://doi.org/10.1016/0024-3795(86)90213-2), *The decomposable numerical radius and numerical radius of a compound matrix*


