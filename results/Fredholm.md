# Fredholm

Area `PaperLib.Analysis.Fredholm` of DeepMind's PaperLib: 45 modules, 1,508 public theorems, 292 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AnalyticResolvent` | 58 | Block Schur Complements, the Analytic Fredholm Theorem, and Meromorphic Resolvents |
| `Antidual` | 58 | Antidual, Conjugation, and Sesquilinear Duality for Fredholm Operators |
| `BFredholm` | 55 | B-Fredholm and Left/Right B-Fredholm Operators on Banach Spaces |
| `BFredholmAtkinson` | 1 | Atkinson-Type Theorem for Left B-Fredholm Operators |
| `BFredholmDecomposition` | 13 | Quotient Induction and Complemented Power Decompositions for Left B-Fredholm Operators |
| `BFredholmDrazin` | 4 | Two-Sided B-Fredholm Equivalence and Berkani--Sarih Atkinson Theorem |
| `BFredholmQuotient` | 1 | Atkinson-Type Theorem for Right B-Fredholm Operators |
| `BFredholmRight` | 6 | Quotient Induction and Complemented Power Decompositions for Right B-Fredholm Operators |
| `BlockToeplitzCalkin` | 37 | Calkin Calculus and Fredholm Criterion for Continuous Block Toeplitz Operators |
| `BlockToeplitzIndex` | 5 | Gohberg--Krein Block Toeplitz Index Formula and Smooth Winding Formulas |
| `BlockToeplitzPartition` | 15 | Cosine--Sine Finite-Section Partition and Compact Cutoff Estimates |
| `BlockToeplitzSection` | 54 | Reflected Symbols, Conjugation Duality, and Block Toeplitz Finite Sections |
| `BrowderPole` | 35 | Resolvent Poles, Browder's Lemma 17, and Quasi-Compact Power Convergence |
| `CalkinAlgebra` | 79 | The Calkin Algebra, Essential Norm, and Algebraic Atkinson Theory |
| `ContinuityMethod` | 16 | Method of Continuity and Codimension-1 Fredholm Range Annihilators |
| `CovariantSequence` | 27 | Schäffer's Closedness and Constant Finite Codimension of Covariant Sequences |
| `CubeCompression` | 2 | Full Cube Compression for Fredholm Groups |
| `DirectSumSpectrum` | 30 | Approximate Eigenpairs and Spectra of Hilbert Direct Sums |
| `EssentialGrowthBound` | 37 | Essential Growth Bounds, Compact Perturbations, and Spectral-Radius Stability of `C₀`-Semigroups |
| `EssentialSpectralRadius` | 56 | Essential Spectral Radius, Quasi-Compactness, and Peripheral Spectral Gap |
| `EssentialSpectrum` | 94 | Bounded Weyl and Browder Operators, Essential Spectra, and Schechter--Weyl Theory |
| `FiniteGLCW` | 13 | CW Homotopy Type and Compact Factorization of Finite-Dimensional GL(∞) |
| `FiniteGLHomotopy` | 3 | Weak Homotopy Equivalence and Palais–Švarc Homotopy Equivalence for GL(∞) |
| `FiniteRankCompression` | 2 | Finite-Rank Flag Compression for Fredholm Groups |
| `FlagFiltration` | 67 | Flag Filtrations, Matricial Perturbation Classes, and Finite-Dimensional GL(∞) |
| `Hennion` | 25 | Hennion's Essential Spectral Radius Theorem |
| `Incomparability` | 29 | The Lebow--Schechter Lemma and Banach-Space Incomparability Notions |
| `IndexPerturbation/AtkinsonRieszSchauder` | 6 | Riesz–Schauder Spectral Corollaries and Unilateral Shift Index Realizations |
| `Inessential` | 44 | Strictly Singular and Inessential Operators |
| `ModulusSpectrum` | 11 | Compactness, Finite-Rank Criteria, and Essential Spectrum of the Operator Modulus |
| `NormalWeyl` | 30 | Weyl's Theorem for Bounded Normal Operators on Hilbert Spaces |
| `OuterSpectralSplitting` | 39 | Outer Fredholm Spectral Splitting |
| `PalaisSvarc` | 14 | Generalized Palais–Švarc Lemma, Stabilized Determinant, and Sharpness |
| `PencilJordanChain` | 31 | Jordan Chains of Symmetric-at-Zero Operator Pencils |
| `PerturbationClass` | 78 | Perturbation Classes and Fredholm Groups |
| `QuotientBundleLift` | 19 | Quotient Bundle and Relative Cube Lifting for Fredholm Groups |
| `SchafferPreimage` | 13 | General-Field Schwartz Lemma and Schäffer's Compact-Preimage Theorem |
| `SchurReduction` | 54 | Banach-Space Schur-Complement Reduction, Linearized Families, and Sphere Cokernels |
| `SemiFredholm` | 66 | Semi-Fredholm Operators, Extended Index, and Kato Perturbation Stability |
| `SemiFredholmPath` | 34 | Peetre Semi-Fredholm Criteria, Path Index Continuation, and Compact Operator Integrals |
| `SemiWeylSpectra` | 115 | One-Sided Invertibility, Semi-Weyl Operators, and Separable Hilbert Tools |
| `SingleValuedExtension` | 41 | Single-Valued Extension Property, Transpose Duality, and Semi-Fredholm Index Bounds |
| `StrictlyCosingular` | 24 | Strictly Cosingular Operators, Semi-Fredholm Transpose Duality, and Superprojective Spaces |
| `ToeplitzIndex` | 51 | The Gohberg--Krein Continuous-Symbol Toeplitz Index and Spectral Theorem |
| `ToeplitzSplitting` | 16 | Bottcher's K-Splitting Theorem and Singular Value Convergence for Block Toeplitz Sections |

### Block Schur Complements, the Analytic Fredholm Theorem, and Meromorphic Resolvents

`PaperLib.Analysis.Fredholm.AnalyticResolvent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Fredholm/AnalyticResolvent.lean) · 58 public theorems · 15 definitions · 1,275 lines

Flags: 3 formalization caveats

Holomorphic perturbation and meromorphic inversion for bounded Fredholm operators between complex Banach spaces (Bleher, 1966; Steinberg, 1968; Gohberg–Sigal, 1971):

1. **Block Schur complement (`PaperLib.ContinuousLinearMap.FredholmPackage`)**: finite-dimensional Schur complement $S = D - C A^{-1} B$ (`schurComplement`), bijectivity/invertibility equivalences, explicit inverse $T^{-1} = \iota_{E_1} A^{-1} \pi_{F_1} + L_1 S^{-1} L_2$ (`schurBlockInverse`), and analytic determinant / Cramer–adjugate inversion (`toFinMatrix`, `ofFinMatrix`).
2. **The Analytic Fredholm Theorem (`analytic_fredholm_dichotomy`)**: index constancy and dichotomy for holomorphic Fredholm families on open connected $U \subseteq \mathbb{C}$, with finite-rank Laurent principal parts (`laurentPrincipalPart`, `HasFiniteRankPoleAt`).
3. **Compact-perturbation alternative (`analytic_fredholm_one_sub_compact`)**: meromorphic inversion of $I_E - K(z)$ for holomorphic compact $K(z) \in \mathcal{K}(E)$, with infinite-dimensional witnesses on $\ell^2(\mathbb{N}; \mathbb{C})$ for both branches.

**Main declarations**

- `PaperLib.ContinuousLinearMap.FredholmPackage.projDom₀`, `projDom₀_def`, `PaperLib.ContinuousLinearMap.FredholmPackage.projCodom₀`, `projCodom₀_def`, `PaperLib.ContinuousLinearMap.FredholmPackage.schurComplement`, `PaperLib.ContinuousLinearMap.FredholmPackage.schurRightLift`, `PaperLib.ContinuousLinearMap.FredholmPackage.schurLeftProj`, `PaperLib.ContinuousLinearMap.FredholmPackage.schurBlockInverse`, `PaperLib.ContinuousLinearMap.FredholmPackage.bijective_iff_bijective_schurComplement`, `PaperLib.ContinuousLinearMap.FredholmPackage.isInvertible_iff_isInvertible_schurComplement`, `PaperLib.ContinuousLinearMap.FredholmPackage.inverse_eq_schurBlockInverse`
- `PaperLib.ContinuousLinearMap.toFinMatrix`, `PaperLib.ContinuousLinearMap.ofFinMatrix`, `PaperLib.ContinuousLinearMap.bijective_iff_det_toFinMatrix_ne_zero`, `PaperLib.ContinuousLinearMap.inverse_eq_ofFinMatrix_adjugate`, `PaperLib.ContinuousLinearMap.analyticAt_det_and_adjugate_toFinMatrix`
- `PaperLib.ContinuousLinearMap.laurentPrincipalPart`, `PaperLib.ContinuousLinearMap.laurentPrincipalPart_apply`, `PaperLib.ContinuousLinearMap.laurentPrincipalPart_zero`, `PaperLib.ContinuousLinearMap.differentiableOn_laurentPrincipalPart`, `PaperLib.ContinuousLinearMap.hasFiniteRange_laurentPrincipalPart`, `PaperLib.ContinuousLinearMap.isCompactOperator_laurentPrincipalPart`
- `PaperLib.ContinuousLinearMap.fredholmSingularSet`, `PaperLib.ContinuousLinearMap.fredholmResolvent`, `PaperLib.ContinuousLinearMap.index_eq_of_differentiableOn_isFredholm`, `PaperLib.ContinuousLinearMap.not_bijective_of_index_ne_zero`, `PaperLib.ContinuousLinearMap.analytic_fredholm_dichotomy`, `PaperLib.ContinuousLinearMap.fredholmPoleOrder`, `PaperLib.ContinuousLinearMap.fredholmPolarCoeff`
- `PaperLib.ContinuousLinearMap.analytic_fredholm_one_sub_compact`, `PaperLib.ContinuousLinearMap.lpCoordProjZero`

**Literature-linked results**

- *theorem, close match* — Constructs complemented block Schur reductions for Fredholm packages and reduces finite-dimensional analytic invertibility to scalar determinants and adjugates. (30 declarations; Gohberg, Goldberg & Kaashoek 1990; Müller 2003)
- *theorem, close match* — Proves the analytic Fredholm dichotomy, finite-rank meromorphic resolvent pole expansions, and compact-perturbation meromorphy on complex Banach spaces. (28 declarations; Gohberg & Sigal 1971; Gohberg, Goldberg & Kaashoek 1990)

**Sources**: [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Gohberg, Goldberg & Kaashoek 2003](https://doi.org/10.1007/978-3-0348-7980-4), *Basic Classes of Linear Operators*; [Gohberg, Goldberg & Kaashoek 1990](https://doi.org/10.1007/978-3-0348-7509-7), *Classes of Linear Operators Vol. I*; [Müller 2003](https://doi.org/10.1007/978-3-0348-7788-6), *Spectral Theory of Linear Operators and Spectral Systems in Banach Algebras*; [Gohberg & Sigal 1971](https://doi.org/10.1070/sm1971v013n04abeh003702), *An operator generalization of the logarithmic residue theorem and the theorem of Rouché*


### Antidual, Conjugation, and Sesquilinear Duality for Fredholm Operators

`PaperLib.Analysis.Fredholm.Antidual` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Fredholm/Antidual.lean) · 58 public theorems · 2 definitions · 1,045 lines

This module develops similarity invariance (both complex-linear and continuous antilinear), full Fredholm and essential-spectrum duality for the Banach transpose `ContinuousLinearMap.precomp` and the continuous antidual adjoint `ContinuousLinearMap.antidualAdjoint`, and general sesquilinear/antidual transfer theorems (with and without a commuting antilinear involution) for bounded operators on complex Banach spaces.

**Main declarations**

- `ContinuousLinearMap.strongDualAntidualEquiv`, `ContinuousLinearMap.strongDualAntidualEquiv_def`, `ContinuousLinearMap.strongDualAntidualEquiv_apply`, `ContinuousLinearMap.strongDualAntidualEquiv_symm_apply`, `ContinuousLinearMap.strongDualAntidualEquiv_precomp`, `ContinuousLinearMap.strongDualAntidualEquiv_symm_antidualAdjoint`: canonical antilinear isometry `StrongDual ℂ X ≃ₗᵢ⋆[ℂ] (X →L⋆[ℂ] ℂ)` intertwining `precomp ℂ T` with `T.antidualAdjoint`.
- Linear similarity invariance (`e : E ≃L[𝕜] F`, `(e : E →L[𝕜] F).comp T = S.comp (e : E →L[𝕜] F)`): `ContinuousLinearMap.finrank_ker_equiv_comp`, `ContinuousLinearMap.finrank_ker_comp_equiv`, `ContinuousLinearMap.finrank_quotient_range_equiv_comp`, `ContinuousLinearMap.finrank_quotient_range_comp_equiv`, `ContinuousLinearMap.finrank_ker_eq_of_comp_eq`, `ContinuousLinearMap.finrank_quotient_range_eq_of_comp_eq`, `ContinuousLinearMap.index_eq_of_comp_eq`, `ContinuousLinearMap.isWeyl_iff_of_comp_eq`, `ContinuousLinearMap.isBrowder_iff_of_comp_eq`, `ContinuousLinearMap.isUnit_iff_of_comp_eq`, `ContinuousLinearMap.spectrum_eq_of_comp_eq`, `ContinuousLinearMap.essentialSpectrum_eq_of_comp_eq`, `ContinuousLinearMap.weylSpectrum_eq_of_comp_eq`, `ContinuousLinearMap.browderSpectrum_eq_of_comp_eq`.
- Semilinear (antilinear) conjugation invariance (`e : E ≃SL[starRingEnd ℂ] F`): `ContinuousLinearMap.isFredholm_iff_of_semilinear_conj`, `ContinuousLinearMap.finrank_ker_eq_of_semilinear_conj`, `ContinuousLinearMap.finrank_quotient_range_eq_of_semilinear_conj`, `ContinuousLinearMap.index_eq_of_semilinear_conj`, `ContinuousLinearMap.isUnit_iff_of_semilinear_conj`, `ContinuousLinearMap.spectrum_eq_star_image_of_semilinear_conj`, `ContinuousLinearMap.essentialSpectrum_eq_star_image_of_semilinear_conj`, `ContinuousLinearMap.index_smul_sub_of_semilinear_conj`, `ContinuousLinearMap.finrank_ker_smul_sub_of_semilinear_conj`, `ContinuousLinearMap.finrank_quotient_range_smul_sub_of_semilinear_conj`.
- Banach transpose and antidual adjoint Fredholm/spectral duality: `ContinuousLinearMap.isFredholm_precomp_iff`, `ContinuousLinearMap.finrank_ker_precomp_of_isFredholm`, `ContinuousLinearMap.finrank_quotient_range_precomp_of_isFredholm`, `ContinuousLinearMap.essentialSpectrum_precomp`, `ContinuousLinearMap.isFredholm_antidualAdjoint_iff`, `ContinuousLinearMap.index_antidualAdjoint`, `ContinuousLinearMap.finrank_ker_antidualAdjoint`, `ContinuousLinearMap.finrank_quotient_range_antidualAdjoint`, `ContinuousLinearMap.spectrum_antidualAdjoint`, `ContinuousLinearMap.essentialSpectrum_antidualAdjoint`.
- General sesquilinear and antidual duality transfer (via `Φ : Y ≃SL[starRingEnd ℂ] StrongDual ℂ X` and via `Ψ : Y ≃L[ℂ] (X →L⋆[ℂ] ℂ)`), plus real-symmetry corollaries removing complex conjugation in the presence of a commuting antilinear equivalence `J : X ≃SL[starRingEnd ℂ] X`: `ContinuousLinearMap.spectrum_eq_star_image_of_semilinear_dual_intertwine`, `ContinuousLinearMap.essentialSpectrum_eq_star_image_of_semilinear_dual_intertwine`, `ContinuousLinearMap.fredholm_transfer_of_semilinear_dual_intertwine`, `ContinuousLinearMap.spectrum_eq_of_semilinear_dual_intertwine_of_comm_conj`, `ContinuousLinearMap.essentialSpectrum_eq_of_semilinear_dual_intertwine_of_comm_conj`, `ContinuousLinearMap.fredholm_transfer_of_semilinear_dual_intertwine_of_comm_conj`, `ContinuousLinearMap.injective_iff_surjective_of_semilinear_dual_intertwine_of_comm_conj`, `ContinuousLinearMap.surjective_iff_injective_of_semilinear_dual_intertwine_of_comm_conj`, and the matching `*_of_antidual_intertwine*` family.
- Concrete witnesses on `ℂ`: `ContinuousLinearMap.spectrum_complexI_smul_id`, `ContinuousLinearMap.spectrum_antidualAdjoint_complexI_smul_id`, `ContinuousLinearMap.spectrum_antidualAdjoint_ne_spectrum_complexI_smul_id`, `ContinuousLinearMap.spectrum_antidualAdjoint_two_smul_id`.

**Literature-linked results**

- *theorem, close match* — Identifies Banach strong duals with conjugate-linear antiduals and establishes Fredholmness, opposite-index, and conjugate-spectrum laws for antidual adjoints. (17 declarations; Kato 1995; Gohberg, Goldberg & Kaashoek 2003)
- *theorem, close match* — Establishes Fredholm, Weyl, Browder, and essential-spectrum transfer under linear and conjugate-linear equivalences and dual intertwinings. (41 declarations; Kato 1995; Müller 2003; Aiena 2004)

**Sources**: [Conway 1985](https://doi.org/10.1007/978-1-4757-3828-5), *A Course in Functional Analysis*; [Douglas 1998](https://doi.org/10.1007/978-1-4612-1656-8), *Banach Algebra Techniques in Operator Theory*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Gohberg, Goldberg & Kaashoek 2003](https://doi.org/10.1007/978-3-0348-7980-4), *Basic Classes of Linear Operators*; [Müller 2003](https://doi.org/10.1007/978-3-0348-7788-6), *Spectral Theory of Linear Operators and Spectral Systems in Banach Algebras*; [Aiena 2004](https://doi.org/10.1007/1-4020-2525-4), *Fredholm and Local Spectral Theory, with Applications to Multipliers*


### B-Fredholm and Left/Right B-Fredholm Operators on Banach Spaces

`PaperLib.Analysis.Fredholm.BFredholm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Fredholm/BFredholm.lean) · 55 public theorems · 19 definitions · 1,387 lines

Flags: 2 formalization caveats

Foundational definitions and subspace-stability properties of B-Fredholm, upper/lower semi-B-Fredholm, and left/right B-Fredholm bounded linear operators on Banach spaces (Berkani 1999; Berkani--Sarih 2001; Ghorbel 2023; Zivkovic-Zlatanovic--Djordjevic 2022):

- **Stable iteration degree**: `ContinuousLinearMap.stableIterationSet` ($\Delta(T)$) and `ContinuousLinearMap.stableIterationDegree` ($\mathrm{dis}(T) \in \mathbb{N}_\infty$).
- **B-Fredholm and one-sided B-Fredholm operators**: `ContinuousLinearMap.IsBFredholm`, `ContinuousLinearMap.IsUpperSemiBFredholm`, `ContinuousLinearMap.IsLowerSemiBFredholm`, `ContinuousLinearMap.IsLeftBFredholm`, `ContinuousLinearMap.IsRightBFredholm`, `ContinuousLinearMap.bfredholmIndex`, and the B-Fredholm spectra `ContinuousLinearMap.bfredholmSpectrum`, `ContinuousLinearMap.leftBFredholmSpectrum`, `ContinuousLinearMap.rightBFredholmSpectrum`.
- **Finite-rank quotient algebra**: `ContinuousLinearMap.FiniteRankQuotient` ($\mathcal{B}(X)/\mathcal{F}(X)$) and the canonical quotient homomorphism `ContinuousLinearMap.finiteRankMk`.

**Main declarations**

- `ContinuousLinearMap.stableIterationSet`, `ContinuousLinearMap.stableIterationDegree`, `ContinuousLinearMap.restrictRangePow`, `ContinuousLinearMap.IsBFredholm`, `ContinuousLinearMap.IsUpperSemiBFredholm`, `ContinuousLinearMap.IsLowerSemiBFredholm`, `ContinuousLinearMap.IsLeftBFredholm`, `ContinuousLinearMap.IsRightBFredholm`, `ContinuousLinearMap.bfredholmIndex`, `ContinuousLinearMap.bfredholmIndex_eq_index_of_isFredholm_restrictRangePow`, `ContinuousLinearMap.bfredholmIndex_eq_finrank_sub_of_isFredholm_restrictRangePow`, `ContinuousLinearMap.IsFredholm.bfredholmIndex_eq_index`, `ContinuousLinearMap.bfredholmSpectrum`, `ContinuousLinearMap.leftBFredholmSpectrum`, `ContinuousLinearMap.rightBFredholmSpectrum`.
- `ContinuousLinearMap.FiniteRankQuotient`, `ContinuousLinearMap.finiteRankMk`.
- `ContinuousLinearMap.IsFredholm.isBFredholm`, `ContinuousLinearMap.IsUpperSemiFredholm.isUpperSemiBFredholm`, `ContinuousLinearMap.IsLowerSemiFredholm.isLowerSemiBFredholm`, `ContinuousLinearMap.IsBFredholm.isUpperSemiBFredholm`, `ContinuousLinearMap.IsBFredholm.isLowerSemiBFredholm`, `ContinuousLinearMap.isBFredholm_of_same_index_semi`, `ContinuousLinearMap.isBFredholm_iff_isUpperSemiBFredholm_and_isLowerSemiBFredholm`.
- `ContinuousLinearMap.isLeftBFredholm_one`, `ContinuousLinearMap.isRightBFredholm_one`, `ContinuousLinearMap.isBFredholm_one`, `ContinuousLinearMap.isLeftBFredholm_zero`, `ContinuousLinearMap.isRightBFredholm_zero`, `ContinuousLinearMap.isBFredholm_zero`.

**Literature-linked results**

- *theorem, exact match* — Defines stable iteration degree, power-range restrictions, B-Fredholm and semi-B-Fredholm operators, the B-Fredholm index, and the B-Fredholm spectrum. (36 declarations; Berkani 1999; Berkani 2001)
- *theorem, close match* — Develops left and right B-Fredholm operators, their spectra, finite-rank quotient algebra projections, and complemented subspace perturbation lemmas. (19 declarations; Berkani & Sarih 2001; Aiena 2018)

**Sources**: [Aiena 2004](https://doi.org/10.1007/1-4020-2525-4), *Fredholm and Local Spectral Theory, with Applications to Multipliers*; [Müller 2003](https://doi.org/10.1007/978-3-0348-7788-6), *Spectral Theory of Linear Operators and Spectral Systems in Banach Algebras*; [Berkani 1999](https://doi.org/10.1007/bf01236475), *On a class of quasi-Fredholm operators*; [Berkani 2001](https://doi.org/10.1017/s0017089501030075), *On semi B-Fredholm operators*; [Berkani & Sarih 2001](https://doi.org/10.4064/sm148-3-4), *An Atkinson-type theorem for B-Fredholm operators*; [Aiena 2018](https://doi.org/10.1007/978-3-030-02266-2), *Fredholm and Local Spectral Theory II*


### Atkinson-Type Theorem for Left B-Fredholm Operators

`PaperLib.Analysis.Fredholm.BFredholmAtkinson` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Fredholm/BFredholmAtkinson.lean) · 1 public theorems · 0 definitions · 1,095 lines

Atkinson-type characterization of left B-Fredholm operators on Banach spaces modulo the two-sided ideal of finite-rank operators (Berkani 1999; Hamdan--Berkani 2024):

- `ContinuousLinearMap.isLeftBFredholm_iff_isLeftDrazinInvertible_finiteRankMk`: $T \in \mathcal{B}(X)$ is left B-Fredholm iff $\pi(T) \in \mathcal{B}(X)/\mathcal{F}(X)$ is left Drazin invertible.

**Main declarations**

- `ContinuousLinearMap.isLeftBFredholm_iff_isLeftDrazinInvertible_finiteRankMk`.

**Literature-linked results**

- *theorem, close match* — Characterizes left B-Fredholm operators on Banach spaces by left Drazin invertibility in the quotient algebra modulo finite-rank operators. (1 declaration; Berkani 1999; Berkani & Sarih 2001; Aiena 2018)

**Sources**: [Aiena 2004](https://doi.org/10.1007/1-4020-2525-4), *Fredholm and Local Spectral Theory, with Applications to Multipliers*; [Müller 2003](https://doi.org/10.1007/978-3-0348-7788-6), *Spectral Theory of Linear Operators and Spectral Systems in Banach Algebras*; [Berkani 1999](https://doi.org/10.1007/bf01236475), *On a class of quasi-Fredholm operators*; [Berkani & Sarih 2001](https://doi.org/10.4064/sm148-3-4), *An Atkinson-type theorem for B-Fredholm operators*; [Aiena 2018](https://doi.org/10.1007/978-3-030-02266-2), *Fredholm and Local Spectral Theory II*


### Quotient Induction and Complemented Power Decompositions for Left B-Fredholm Operators

`PaperLib.Analysis.Fredholm.BFredholmDecomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Fredholm/BFredholmDecomposition.lean) · 13 public theorems · 2 definitions · 1,158 lines

Structural Banach-space decompositions for left B-Fredholm operators of finite stable iteration degree $d$ (Berkani 1999; Hamdan--Berkani 2024):

- `ContinuousLinearMap.kerQuotientOp_isLeftBFredholm_step`: descent of the left B-Fredholm hypotheses from $T \in \mathcal{B}(X)$ of degree $k+1$ to the induced operator $\overline{T} \in \mathcal{B}(X/\ker(T))$ of degree $k$.
- `ContinuousLinearMap.isClosed_range_pow_of_leftBFredholm`: closedness of $\mathrm{ran}(T^d)$.
- `ContinuousLinearMap.finiteDimensional_ker_pow_inf_range_pow_of_leftBFredholm`: finite dimensionality of $\ker(T^d) \cap \mathrm{ran}(T^d)$.
- `ContinuousLinearMap.closedComplemented_range_pow_sup_ker_pow_of_leftBFredholm`: closedness and topological complementability of $\mathrm{ran}(T^d) + \ker(T^d)$.
- `ContinuousLinearMap.closedComplemented_ker_pow_of_leftBFredholm`: closedness and topological complementability of $\ker(T^d)$.

**Main declarations**

- `ContinuousLinearMap.kerQuotientLift`, `ContinuousLinearMap.kerQuotientOp`, `ContinuousLinearMap.kerQuotientOp_isLeftBFredholm_step`, `ContinuousLinearMap.isClosed_range_pow_of_leftBFredholm`, `ContinuousLinearMap.finiteDimensional_ker_pow_inf_range_pow_of_leftBFredholm`, `ContinuousLinearMap.closedComplemented_range_pow_sup_ker_pow_of_leftBFredholm`, `ContinuousLinearMap.closedComplemented_ker_pow_of_leftBFredholm`, `ContinuousLinearMap.coFG_of_sup_finiteDimensional`, `ContinuousLinearMap.closedComplemented_of_range_coFG`.

**Literature-linked results**

- *theorem, close match* — Establishes quotient-by-kernel degree induction and closed complemented power-range and power-kernel decompositions for left B-Fredholm operators. (13 declarations; Berkani 1999; Berkani 2001; Aiena 2018)

**Sources**: [Aiena 2004](https://doi.org/10.1007/1-4020-2525-4), *Fredholm and Local Spectral Theory, with Applications to Multipliers*; [Müller 2003](https://doi.org/10.1007/978-3-0348-7788-6), *Spectral Theory of Linear Operators and Spectral Systems in Banach Algebras*; [Berkani 1999](https://doi.org/10.1007/bf01236475), *On a class of quasi-Fredholm operators*; [Berkani 2001](https://doi.org/10.1017/s0017089501030075), *On semi B-Fredholm operators*; [Aiena 2018](https://doi.org/10.1007/978-3-030-02266-2), *Fredholm and Local Spectral Theory II*


### Two-Sided B-Fredholm Equivalence and Berkani--Sarih Atkinson Theorem

`PaperLib.Analysis.Fredholm.BFredholmDrazin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Fredholm/BFredholmDrazin.lean) · 4 public theorems · 0 definitions · 385 lines

Equivalence between two-sided B-Fredholm operators and simultaneous left and right B-Fredholm operators, together with the Berkani--Sarih Atkinson-type theorem in $\mathcal{B}(X)/\mathcal{F}(X)$ (Berkani--Sarih 2001; Hamdan--Berkani 2024):

- `ContinuousLinearMap.IsBFredholm.isLeftBFredholm`: every B-Fredholm operator is left B-Fredholm.
- `ContinuousLinearMap.IsBFredholm.isRightBFredholm`: every B-Fredholm operator is right B-Fredholm.
- `ContinuousLinearMap.isBFredholm_iff_isLeftBFredholm_and_isRightBFredholm`: $T$ is B-Fredholm if and only if $T$ is both left B-Fredholm and right B-Fredholm.
- `ContinuousLinearMap.isBFredholm_iff_isDrazinInvertible_finiteRankMk`: $T$ is B-Fredholm if and only if $\pi(T) \in \mathcal{B}(X)/\mathcal{F}(X)$ is Drazin invertible.

**Main declarations**

- `ContinuousLinearMap.IsBFredholm.isLeftBFredholm`, `ContinuousLinearMap.IsBFredholm.isRightBFredholm`, `ContinuousLinearMap.isBFredholm_iff_isLeftBFredholm_and_isRightBFredholm`, `ContinuousLinearMap.isBFredholm_iff_isDrazinInvertible_finiteRankMk`.

**Literature-linked results**

- *theorem, exact match* — Proves equivalence of two-sided B-Fredholmness with simultaneous left and right B-Fredholmness and Drazin invertibility modulo finite-rank operators. (4 declarations; Berkani & Sarih 2001; Berkani 1999; Aiena 2018)

**Sources**: [Aiena 2004](https://doi.org/10.1007/1-4020-2525-4), *Fredholm and Local Spectral Theory, with Applications to Multipliers*; [Müller 2003](https://doi.org/10.1007/978-3-0348-7788-6), *Spectral Theory of Linear Operators and Spectral Systems in Banach Algebras*; [Berkani & Sarih 2001](https://doi.org/10.4064/sm148-3-4), *An Atkinson-type theorem for B-Fredholm operators*; [Berkani 1999](https://doi.org/10.1007/bf01236475), *On a class of quasi-Fredholm operators*; [Aiena 2018](https://doi.org/10.1007/978-3-030-02266-2), *Fredholm and Local Spectral Theory II*


### Atkinson-Type Theorem for Right B-Fredholm Operators

`PaperLib.Analysis.Fredholm.BFredholmQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Fredholm/BFredholmQuotient.lean) · 1 public theorems · 0 definitions · 1,241 lines

Atkinson-type characterization of right B-Fredholm operators on Banach spaces modulo the two-sided ideal of finite-rank operators (Berkani 1999; Berkani--Sarih 2001; Hamdan--Berkani 2024):

- `ContinuousLinearMap.isRightBFredholm_iff_isRightDrazinInvertible_finiteRankMk`: $T \in \mathcal{B}(X)$ is right B-Fredholm iff $\pi(T) \in \mathcal{B}(X)/\mathcal{F}(X)$ is right Drazin invertible.

**Main declarations**

- `ContinuousLinearMap.isRightBFredholm_iff_isRightDrazinInvertible_finiteRankMk`.

**Literature-linked results**

- *theorem, close match* — Characterizes right B-Fredholm operators on Banach spaces by right Drazin invertibility in the quotient algebra modulo finite-rank operators. (1 declaration; Berkani 1999; Berkani & Sarih 2001; Aiena 2018)

**Sources**: [Aiena 2004](https://doi.org/10.1007/1-4020-2525-4), *Fredholm and Local Spectral Theory, with Applications to Multipliers*; [Müller 2003](https://doi.org/10.1007/978-3-0348-7788-6), *Spectral Theory of Linear Operators and Spectral Systems in Banach Algebras*; [Berkani 1999](https://doi.org/10.1007/bf01236475), *On a class of quasi-Fredholm operators*; [Berkani & Sarih 2001](https://doi.org/10.4064/sm148-3-4), *An Atkinson-type theorem for B-Fredholm operators*; [Aiena 2018](https://doi.org/10.1007/978-3-030-02266-2), *Fredholm and Local Spectral Theory II*


### Quotient Induction and Complemented Power Decompositions for Right B-Fredholm Operators

`PaperLib.Analysis.Fredholm.BFredholmRight` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Fredholm/BFredholmRight.lean) · 6 public theorems · 0 definitions · 820 lines

Structural Banach-space decompositions for right B-Fredholm operators of finite stable iteration degree $d$ (Berkani 1999; Hamdan--Berkani 2024):

- `ContinuousLinearMap.kerQuotientOp_isRightBFredholm_step`: descent of the right B-Fredholm hypotheses from $T \in \mathcal{B}(X)$ of degree $k+1$ to the induced operator $\overline{T} \in \mathcal{B}(X/\ker(T))$ of degree $k$.
- `ContinuousLinearMap.isClosed_range_pow_of_rightBFredholm`: closedness of $\mathrm{ran}(T^d)$.
- `ContinuousLinearMap.closedComplemented_range_pow_sup_ker_pow_of_rightBFredholm`: closedness and topological complementability of $\mathrm{ran}(T^d) + \ker(T^d)$.
- `ContinuousLinearMap.coFG_range_pow_sup_ker_pow_of_rightBFredholm`: finite codimension of $\mathrm{ran}(T^d) + \ker(T^d)$.
- `ContinuousLinearMap.closedComplemented_ker_pow_inf_range_pow_of_rightBFredholm`: topological complementability of $\ker(T^j) \cap \mathrm{ran}(T^d)$ for every $j \in \mathbb{N}$.
- `ContinuousLinearMap.closedComplemented_range_pow_of_rightBFredholm`: topological complementability of $\mathrm{ran}(T^d)$ in $X$.

**Main declarations**

- `ContinuousLinearMap.kerQuotientOp_isRightBFredholm_step`, `ContinuousLinearMap.isClosed_range_pow_of_rightBFredholm`, `ContinuousLinearMap.closedComplemented_range_pow_sup_ker_pow_of_rightBFredholm`, `ContinuousLinearMap.coFG_range_pow_sup_ker_pow_of_rightBFredholm`, `ContinuousLinearMap.closedComplemented_ker_pow_inf_range_pow_of_rightBFredholm`, `ContinuousLinearMap.closedComplemented_range_pow_of_rightBFredholm`.

**Literature-linked results**

- *theorem, close match* — Establishes quotient-by-kernel induction, closedness, finite codimension, and topological complementability of power ranges for right B-Fredholm operators. (6 declarations; Berkani 1999; Berkani 2001; Aiena 2018)

**Sources**: [Aiena 2004](https://doi.org/10.1007/1-4020-2525-4), *Fredholm and Local Spectral Theory, with Applications to Multipliers*; [Müller 2003](https://doi.org/10.1007/978-3-0348-7788-6), *Spectral Theory of Linear Operators and Spectral Systems in Banach Algebras*; [Berkani 1999](https://doi.org/10.1007/bf01236475), *On a class of quasi-Fredholm operators*; [Berkani 2001](https://doi.org/10.1017/s0017089501030075), *On semi B-Fredholm operators*; [Aiena 2018](https://doi.org/10.1007/978-3-030-02266-2), *Fredholm and Local Spectral Theory II*


### Calkin Calculus and Fredholm Criterion for Continuous Block Toeplitz Operators

`PaperLib.Analysis.Fredholm.BlockToeplitzCalkin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Fredholm/BlockToeplitzCalkin.lean) · 37 public theorems · 7 definitions · 1,142 lines

This module develops the Calkin symbol calculus and Gohberg--Krein Fredholm criterion for continuous matrix-valued block Toeplitz operators on `PaperLib.BlockToeplitz.VecHardySpace (EuclideanSpace ℂ (Fin n))` over `UnitAddCircle = ℝ / ℤ`:

1. **Continuous matrix symbols and block Toeplitz operators** (`PaperLib.BlockToeplitz.continuousMatrixEntry`, `PaperLib.BlockToeplitz.ofMatrixContinuousMap`, `PaperLib.BlockToeplitz.detContinuousMap`, `PaperLib.BlockToeplitz.continuousBlockToeplitz`): entrywise continuous symbol extraction, `L∞` embedding, algebraic laws, adjoint identity, operator norm bound, and continuity of `A ↦ continuousBlockToeplitz A`.
2. **Block Calkin symbol homomorphism and compactness dichotomy** (`PaperLib.BlockToeplitz.isCompactOperator_continuousBlockToeplitz_comp_sub`, `PaperLib.BlockToeplitz.isCompactOperator_continuousBlockToeplitz_iff`, `PaperLib.BlockToeplitz.blockToeplitzCalkinStarAlgHom`): compactness of block Toeplitz semicommutators `T_A T_B - T_{AB}`, absence of nonzero compact continuous block Toeplitz operators, and injectivity of the unital `⋆`-algebra homomorphism into `ContinuousLinearMap.CalkinAlgebra`.
3. **Gohberg--Krein block Fredholm criterion** (`PaperLib.BlockToeplitz.isFredholm_continuousBlockToeplitz_iff`): `continuousBlockToeplitz A` is Fredholm if and only if `(A t).det ≠ 0` for all `t : UnitAddCircle`.

**Main declarations**

- `PaperLib.BlockToeplitz.continuousMatrixEntry`, `PaperLib.BlockToeplitz.ofMatrixContinuousMap`, `PaperLib.BlockToeplitz.detContinuousMap`, `PaperLib.BlockToeplitz.continuousMatrixLpSymbol`, `PaperLib.BlockToeplitz.continuousBlockToeplitz`.
- `PaperLib.BlockToeplitz.adjoint_continuousBlockToeplitz`, `PaperLib.BlockToeplitz.vecHardyFinEquiv_continuousBlockToeplitz_apply`, `PaperLib.BlockToeplitz.norm_continuousBlockToeplitz_le`, `PaperLib.BlockToeplitz.continuous_continuousBlockToeplitz`.
- `PaperLib.BlockToeplitz.isCompactOperator_continuousBlockToeplitz_comp_sub`, `PaperLib.BlockToeplitz.isCompactOperator_continuousBlockToeplitz_iff`, `PaperLib.BlockToeplitz.blockToeplitzCalkinStarAlgHom`, `PaperLib.BlockToeplitz.blockToeplitzCalkinStarAlgHom_injective`.
- `PaperLib.BlockToeplitz.isFredholm_continuousBlockToeplitz_iff`.

**Literature-linked results**

- *theorem, close match* — Constructs continuous matrix symbols on the unit circle and continuous block Toeplitz operators on vector-valued Hardy space together with norm, adjoint, and compact-semicommutator laws. (34 declarations; Böttcher & Silbermann 1990; Böttcher & Silbermann 1999)
- *theorem, exact match* — Constructs the injective Calkin star-algebra homomorphism for continuous matrix symbols and proves the Gohberg-Krein determinant Fredholm criterion for block Toeplitz operators. (3 declarations; Böttcher & Silbermann 1990; Widom 1976)

**Sources**: [Douglas 1998](https://doi.org/10.1007/978-1-4612-1656-8), *Banach Algebra Techniques in Operator Theory*; [Gohberg, Goldberg & Kaashoek 1990](https://doi.org/10.1007/978-3-0348-7509-7), *Classes of Linear Operators Vol. I*; [Böttcher & Silbermann 1990](https://doi.org/10.1007/978-3-662-02652-6), *Analysis of Toeplitz Operators*; [Böttcher & Silbermann 1999](https://doi.org/10.1007/978-1-4612-1426-7), *Introduction to Large Truncated Toeplitz Matrices*; [Widom 1976](https://doi.org/10.1016/0001-8708(76)90113-4), *Asymptotic behavior of block Toeplitz matrices and determinants. II*


### Gohberg--Krein Block Toeplitz Index Formula and Smooth Winding Formulas

`PaperLib.Analysis.Fredholm.BlockToeplitzIndex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Fredholm/BlockToeplitzIndex.lean) · 5 public theorems · 5 definitions · 1,482 lines

This module proves the Gohberg--Krein block Toeplitz index theorem on `PaperLib.BlockToeplitz.VecHardySpace (EuclideanSpace ℂ (Fin n))` together with smooth integral and eigenvalue-sum formulas for the circle winding number:

1. **Gohberg--Krein block Toeplitz index theorem** (`PaperLib.BlockToeplitz.index_continuousBlockToeplitz`): for every continuous matrix symbol `A : C(UnitAddCircle, Matrix (Fin n) (Fin n) ℂ)` with `∀ t, (A t).det ≠ 0`, `(continuousBlockToeplitz A).index = -circleWindingNumber (detContinuousMap A)`. The proof proceeds via uniform trigonometric-polynomial approximation, multiplication by a shift monomial `e_M I_n`, and Euclidean-domain reduction of polynomial matrices over `Polynomial ℂ` using permutations and elementary transvections.
2. **Smooth winding integral, eigenvalue sum, and Hermitian vanishing** (`PaperLib.BlockToeplitz.circleWindingNumber_eq_integral`, `PaperLib.BlockToeplitz.circleWindingNumber_prod_eigenvalues`, `PaperLib.BlockToeplitz.circleWindingNumber_eq_zero_of_im_eq_zero`, `PaperLib.BlockToeplitz.index_continuousBlockToeplitz_eq_zero_of_isHermitian`): for `2π`-periodic `C¹` nowhere-vanishing lifts, `circleWindingNumber` equals `(2πi)⁻¹ ∫_0^{2π} f'(k)/f(k) dk`, splits additively over smooth eigenvalue factorizations, and vanishes on nowhere-zero real symbols and invertible Hermitian block symbols.

**Main declarations**

- `PaperLib.BlockToeplitz.index_continuousBlockToeplitz`.
- `PaperLib.BlockToeplitz.circleWindingNumber_eq_integral`, `PaperLib.BlockToeplitz.circleWindingNumber_prod_eigenvalues`, `PaperLib.BlockToeplitz.circleWindingNumber_eq_zero_of_im_eq_zero`, `PaperLib.BlockToeplitz.index_continuousBlockToeplitz_eq_zero_of_isHermitian`.

**Literature-linked results**

- *theorem, exact match* — Proves the Gohberg-Krein block Toeplitz index formula via determinant winding numbers along with smooth contour-integral, eigenvalue-product, and Hermitian index-zero formulas. (5 declarations; Böttcher & Silbermann 1990; Gohberg, Goldberg & Kaashoek 1990; Widom 1976)

**Sources**: [Douglas 1998](https://doi.org/10.1007/978-1-4612-1656-8), *Banach Algebra Techniques in Operator Theory*; [Gohberg, Goldberg & Kaashoek 2003](https://doi.org/10.1007/978-3-0348-7980-4), *Basic Classes of Linear Operators*; [Böttcher & Silbermann 1990](https://doi.org/10.1007/978-3-662-02652-6), *Analysis of Toeplitz Operators*; [Gohberg, Goldberg & Kaashoek 1990](https://doi.org/10.1007/978-3-0348-7509-7), *Classes of Linear Operators Vol. I*; [Widom 1976](https://doi.org/10.1016/0001-8708(76)90113-4), *Asymptotic behavior of block Toeplitz matrices and determinants. II*


### Cosine--Sine Finite-Section Partition and Compact Cutoff Estimates

`PaperLib.Analysis.Fredholm.BlockToeplitzPartition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Fredholm/BlockToeplitzPartition.lean) · 15 public theorems · 5 definitions · 991 lines

For block Toeplitz finite sections `blockFiniteSection A m` on `EuclideanSpace ℂ (Fin (m + 1) × Fin n)`, this module establishes the two technical analytic ingredients behind Bottcher's K-splitting lower bound:

1. **Cosine--sine partition of unity and commutator decay** (`PaperLib.BlockToeplitz.cosScaleOp`, `PaperLib.BlockToeplitz.sinScaleOp`, `PaperLib.BlockToeplitz.norm_cosScaleOp_sq_add_sinScaleOp_sq`, `PaperLib.BlockToeplitz.tendsto_commutator_cosScaleOp_sinScaleOp`): diagonal scaling operators `cos(π r / (2m))` and `sin(π r / (2m))` satisfy `‖C_m x‖^2 + ‖S_m x‖^2 = ‖x‖^2` and commute asymptotically in operator norm with `blockFiniteSection A m` (`‖[H_m(A), C_m]‖ → 0` and `‖[H_m(A), S_m]‖ → 0`) via uniform trigonometric-polynomial approximation.
2. **Semicommutator energy identities and boundary cutoff decay** (`PaperLib.BlockToeplitz.blockSemicommutator`, `PaperLib.BlockToeplitz.isCompactOperator_blockSemicommutator`, `PaperLib.BlockToeplitz.norm_continuousBlockToeplitz_inclusion_sq`, `PaperLib.BlockToeplitz.norm_reflected_continuousBlockToeplitz_reflection_sq`, `PaperLib.BlockToeplitz.norm_blockFiniteProjection_inclusion_sinScaleOp_le`, `PaperLib.BlockToeplitz.norm_blockFiniteProjection_reflection_cosScaleOp_le`, `PaperLib.BlockToeplitz.inner_compact_bound_of_blockFiniteProjection`): exact quadratic-form Widom--Silbermann identities relating `‖T_A(ι_m y)‖^2` and `‖T_{\widetilde{A}}(W_m ι_m y)‖^2` to `‖H_m(A) y‖^2` plus compact semicommutator pairings, together with `O(k_0 / m)` projection decay near the opposite boundary.

**Main declarations**

- `PaperLib.BlockToeplitz.cosScaleOp`, `PaperLib.BlockToeplitz.sinScaleOp`, `PaperLib.BlockToeplitz.norm_cosScaleOp_sq_add_sinScaleOp_sq`, `PaperLib.BlockToeplitz.tendsto_commutator_cosScaleOp_sinScaleOp`.
- `PaperLib.BlockToeplitz.blockSemicommutator`, `PaperLib.BlockToeplitz.isCompactOperator_blockSemicommutator`, `PaperLib.BlockToeplitz.blockFiniteProjection_blockFiniteInclusion`, `PaperLib.BlockToeplitz.norm_blockFiniteReflection_blockFiniteInclusion`, `PaperLib.BlockToeplitz.norm_continuousBlockToeplitz_inclusion_sq`, `PaperLib.BlockToeplitz.norm_reflected_continuousBlockToeplitz_reflection_sq`, `PaperLib.BlockToeplitz.norm_blockFiniteProjection_inclusion_sinScaleOp_le`, `PaperLib.BlockToeplitz.norm_blockFiniteProjection_reflection_cosScaleOp_le`, `PaperLib.BlockToeplitz.inner_compact_bound_of_blockFiniteProjection`.

**Literature-linked results**

- *theorem, close match* — Establishes cosine-sine finite-section partitions of unity with asymptotically vanishing block-Toeplitz commutators and Widom-Silbermann compact semicommutator cutoff estimates. (15 declarations; Böttcher & Silbermann 1999; Böttcher & Silbermann 1990; Widom 1976)

**Sources**: [Douglas 1998](https://doi.org/10.1007/978-1-4612-1656-8), *Banach Algebra Techniques in Operator Theory*; [Gohberg, Goldberg & Kaashoek 1993](https://doi.org/10.1007/978-3-0348-8558-4), *Classes of Linear Operators. Vol. II*; [Böttcher & Silbermann 1999](https://doi.org/10.1007/978-1-4612-1426-7), *Introduction to Large Truncated Toeplitz Matrices*; [Böttcher & Silbermann 1990](https://doi.org/10.1007/978-3-662-02652-6), *Analysis of Toeplitz Operators*; [Widom 1976](https://doi.org/10.1016/0001-8708(76)90113-4), *Asymptotic behavior of block Toeplitz matrices and determinants. II*


### Reflected Symbols, Conjugation Duality, and Block Toeplitz Finite Sections

`PaperLib.Analysis.Fredholm.BlockToeplitzSection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Fredholm/BlockToeplitzSection.lean) · 54 public theorems · 13 definitions · 1,484 lines

This module develops reflected and transposed symbols, conjugation-transpose duality, finite projections and reflections, and the exact Widom--Silbermann finite-section product identity for continuous-symbol block Toeplitz operators on `PaperLib.BlockToeplitz.VecHardySpace (EuclideanSpace ℂ (Fin n))`:

1. **Reflected and transposed symbols** (`PaperLib.BlockToeplitz.reflectedSymbol`, `PaperLib.BlockToeplitz.transposeSymbol`): winding and Fredholm index identities under reflection `t ↦ -t` and matrix transpose, conjugation-transpose symmetry `vecHardyConj` equating `finrank ℂ (ker T_A†)` with `finrank ℂ (ker T_{\widetilde{A}^T})`, scalar Coburn exactness (`n = 1`), and the general block lower bound `|(det A).wind| ≤ dim ker T_A + dim ker T_{\widetilde{A}}`.
2. **Block finite projections, reflections, and finite sections** (`PaperLib.BlockToeplitz.blockFiniteInclusion`, `PaperLib.BlockToeplitz.blockCoordinateCutoff`, `PaperLib.BlockToeplitz.blockFiniteProjection`, `PaperLib.BlockToeplitz.blockFiniteReflection`, `PaperLib.BlockToeplitz.blockFiniteSection`): coordinatewise extension of `TauCeti.hardyBasis` projections and reflections to `VecHardySpace (EuclideanSpace ℂ (Fin n))`, matrix-element correspondence with Fourier coefficients `h_{c - r}`, strong convergence `P_m → 1`, weak nullity `W_m → 0`, compact-reflection norm decay, and the reflection identity `W_m T_A W_m = P_m T_{\widetilde{A}} P_m`.
3. **Exact Widom--Silbermann finite-section product formula** (`PaperLib.BlockToeplitz.widom_silbermann_blockFiniteProjection`): `P_m T_{AB} P_m - P_m T_A P_m T_B P_m =` ` P_m (T_{AB} - T_A T_B) P_m + W_m (T_{\tilde{A}\tilde{B}} - T_{\tilde{A}} T_{\tilde{B}}) W_m`.

**Main declarations**

- `PaperLib.BlockToeplitz.reflectedSymbol`, `PaperLib.BlockToeplitz.transposeSymbol`, `PaperLib.BlockToeplitz.circleWindingNumber_det_reflectedSymbol`, `PaperLib.BlockToeplitz.index_continuousBlockToeplitz_reflectedSymbol`.
- `PaperLib.BlockToeplitz.vecHardyConj`, `PaperLib.BlockToeplitz.finrank_ker_adjoint_continuousBlockToeplitz`, `PaperLib.BlockToeplitz.coburn_alternative_finOne`, `PaperLib.BlockToeplitz.natAbs_winding_le_finrank_ker_add_reflected`.
- `PaperLib.BlockToeplitz.blockFiniteInclusion`, `PaperLib.BlockToeplitz.blockCoordinateCutoff`, `PaperLib.BlockToeplitz.blockFiniteProjection`, `PaperLib.BlockToeplitz.blockFiniteReflection`, `PaperLib.BlockToeplitz.blockFiniteSection`, `PaperLib.BlockToeplitz.widom_silbermann_blockFiniteProjection`.

**Literature-linked results**

- *theorem, close match* — Develops reflected and transposed matrix symbols, conjugation-transpose kernel duality, scalar Coburn exactness, and kernel-sum winding bounds. (24 declarations; Böttcher & Silbermann 1990; Coburn 1966)
- *theorem, exact match* — Constructs block finite-section projections and reflections on vector Hardy space and proves strong convergence, reflection symmetry, and the Widom-Silbermann finite-section product identity. (30 declarations; Böttcher & Silbermann 1999; Widom 1976)

**Sources**: [Douglas 1998](https://doi.org/10.1007/978-1-4612-1656-8), *Banach Algebra Techniques in Operator Theory*; [Gohberg, Goldberg & Kaashoek 1990](https://doi.org/10.1007/978-3-0348-7509-7), *Classes of Linear Operators Vol. I*; [Böttcher & Silbermann 1990](https://doi.org/10.1007/978-3-662-02652-6), *Analysis of Toeplitz Operators*; [Coburn 1966](https://doi.org/10.1307/mmj/1031732778), *Weyl's theorem for nonnormal operators*; [Böttcher & Silbermann 1999](https://doi.org/10.1007/978-1-4612-1426-7), *Introduction to Large Truncated Toeplitz Matrices*; [Widom 1976](https://doi.org/10.1016/0001-8708(76)90113-4), *Asymptotic behavior of block Toeplitz matrices and determinants. II*


### Resolvent Poles, Browder's Lemma 17, and Quasi-Compact Power Convergence

`PaperLib.Analysis.Fredholm.BrowderPole` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Fredholm/BrowderPole.lean) · 35 public theorems · 6 definitions · 1,379 lines

For a bounded linear endomorphism `T : E →L[ℂ] E` on a complex Banach space `E`, this module develops isolated poles of `resolvent T`, Taylor's eigenvalue theorem, the Browder--Lay characterization `spectrum ℂ T \ browderSpectrum ℂ T = {z₀ | T.HasFiniteRankResolventPole z₀}`, outer essential-radius finiteness and Browder exclusion, compact-power characterizations of complex and real quasi-compact operators, and uniform operator-norm power convergence of power-bounded quasi-compact operators with trivial peripheral spectrum.

**Public declarations** (extracted from source; the module docstring lists none)

`HasResolventPoleOfOrder`, `hasResolventPoleOfOrder_def`, `hasResolventPoleOfOrder_iff`, `HasResolventPole`, `hasResolventPole_def`, `hasResolventPole_iff`, `HasFiniteRankResolventPoleOfOrder`, `hasFiniteRankResolventPoleOfOrder_def`, `hasFiniteRankResolventPoleOfOrder_iff`, `HasFiniteRankResolventPole`, `hasFiniteRankResolventPole_def`, `hasFiniteRankResolventPole_iff`, `HasFiniteRankResolventPoleOfOrder.hasResolventPoleOfOrder`, `HasFiniteRankResolventPole.hasResolventPole`, `HasResolventPole.mem_spectrum`, `HasResolventPole.isIsolatedSpectralPoint`, `HasResolventPole.exists_eigenvector`, `HasResolventPole.hasEigenvalue`, `HasResolventPoleOfOrder.order_unique`, `hasResolventPoleOfOrder_one_iff_isSimpleSpectralPole`, `hasFiniteRankResolventPoleOfOrder_one_iff_isSimpleSpectralPole`, `hasFiniteRankResolventPole_iff_hasFiniteRankPoleAt`, `finiteDimensional_range_of_hasFiniteRankResolventPole`, `mem_spectrum_diff_browderSpectrum_of_hasFiniteRankResolventPole`, `hasFiniteRankResolventPole_of_mem_spectrum_diff_browderSpectrum`, `mem_spectrum_diff_browderSpectrum_iff_hasFiniteRankResolventPole`, `hasFiniteRankResolventPole_of_essentialSpectralRadiusReal_lt`, `notMem_browderSpectrum_of_essentialSpectralRadiusReal_lt`, `norm_le_essentialSpectralRadiusReal_of_mem_browderSpectrum`, `finite_spectrum_gt_essentialSpectralRadiusReal`, `isQuasiCompactOperator_iff_exists_pow_compact_lt_one`, `isQuasiCompactOperator_complexify_iff_exists_pow_compact_lt_one`, `isUniformlyPowerConvergentOp_of_isQuasiCompact_of_powerBounded`, `isUniformlyPowerConvergentOp_of_complexify_isQuasiCompact`, `lpJordanBlockOne`, `lpJordanBlockOne_def`, `lpJordanBlockOne_apply`, `lpCoordProjZero_browderPole_witness`, `lpJordanBlockOne_order_two_pole_witness`, `id_lpTwo_infiniteRank_pole_witness` …

**Literature-linked results**

- *theorem, exact match* — Formalizes finite-rank resolvent poles of prescribed order and proves Browder's equivalence between finite-rank resolvent poles and spectral points outside the Browder spectrum. (31 declarations; Browder 1961; Aiena 2004; Müller 2003)
- *theorem, close match* — Characterizes quasi-compact operators via sub-unit compact power approximations and deduces uniform power convergence for power-bounded aperiodic quasi-compact operators. (4 declarations; Hennion & Hervé 2001; Müller 2003)

**Sources**: [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Gohberg, Goldberg & Kaashoek 1990](https://doi.org/10.1007/978-3-0348-7509-7), *Classes of Linear Operators Vol. I*; [Browder 1961](https://doi.org/10.1007/bf01343363), *On the spectral theory of elliptic differential operators. I*; [Aiena 2004](https://doi.org/10.1007/1-4020-2525-4), *Fredholm and Local Spectral Theory, with Applications to Multipliers*; [Müller 2003](https://doi.org/10.1007/978-3-0348-7788-6), *Spectral Theory of Linear Operators and Spectral Systems in Banach Algebras*; [Hennion & Hervé 2001](https://doi.org/10.1007/b87874), *Limit Theorems for Markov Chains and Stochastic Properties of Dynamical Systems by Quasi-Compactness*


### The Calkin Algebra, Essential Norm, and Algebraic Atkinson Theory

`PaperLib.Analysis.Fredholm.CalkinAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Fredholm/CalkinAlgebra.lean) · 79 public theorems · 7 definitions · 1,023 lines

For bounded linear operators `T : E →L[𝕜] F` between seminormed spaces over a nontrivially normed field `𝕜`, the *essential norm* `T.essentialNorm` is the quotient seminorm of `T` modulo the subspace `compactOperator (RingHom.id 𝕜) E F` of compact operators, equivalently the operator-norm distance `sInf ((fun K ↦ ‖T - K‖) '' {K | IsCompactOperator K})`. On a single space `E`, compact endomorphisms form a two-sided ideal `ContinuousLinearMap.compactTwoSidedIdeal 𝕜 E` of `E →L[𝕜] E` that is closed whenever `E` is complete, and the *Calkin algebra* `ContinuousLinearMap.CalkinAlgebra 𝕜 E` inherits its quotient seminormed/normed algebra, Banach algebra, and (on complex Hilbert spaces) unital `C⋆`-algebra structures from `TauCeti`.

**Main declarations**

- `ContinuousLinearMap.essentialNorm`, `ContinuousLinearMap.essentialNorm_def`, `ContinuousLinearMap.essentialNorm_eq_sInf_norm_sub`: essential seminorm on `E →L[𝕜] F`, its infimum characterization, `1`-Lipschitz continuity, bimodule submultiplicativity, invariance under compact perturbations, and `ContinuousLinearMap.essentialNorm_eq_zero_iff`.
- `ContinuousLinearMap.compactTwoSidedIdeal`, `ContinuousLinearMap.CalkinAlgebra`, `ContinuousLinearMap.calkinMk`, `ContinuousLinearMap.instCStarAlgebraCalkinAlgebra`, `ContinuousLinearMap.calkinStarAlgHom`: compact operator ideal, Calkin quotient algebra, canonical `𝕜`-algebra and complex unital `⋆`-algebra projections, quotient norm equality `ContinuousLinearMap.norm_calkinMk`, Hilbert `C⋆`-identity `ContinuousLinearMap.essentialNorm_adjoint_comp_self`, and Banach non-degeneracy (`ContinuousLinearMap.nontrivial_calkinAlgebra_iff`, `ContinuousLinearMap.norm_one_calkinAlgebra_iff`, `ContinuousLinearMap.essentialNorm_id_eq_one_iff`).
- `ContinuousLinearMap.isUnit_calkinMk_iff_isFredholm`, `ContinuousLinearMap.calkinMk_parametrix_iff`, `ContinuousLinearMap.calkinIndex`, `ContinuousLinearMap.calkinIndexHom`, `ContinuousLinearMap.isLocallyConstant_calkinIndex`: Calkin--Atkinson unit characterization, coset invariance of Fredholmness and index, and locally constant index homomorphism on `(CalkinAlgebra 𝕜 E)ˣ`.
- `ContinuousLinearMap.essentialNorm_le_singularValue`, `ContinuousLinearMap.essentialNorm_eq_sInf_singularValue`, `ContinuousLinearMap.tendsto_singularValue_essentialNorm`: comparison and asymptotic equality between essential norm and approximation numbers.
- `ContinuousLinearMap.instNontrivialCalkinAlgebraL2Complex`, `ContinuousLinearMap.exists_compact_and_unit_l2Complex`: concrete non-vacuity witnesses on `lp (fun _ : ℕ ↦ ℂ) 2`.

**Literature-linked results**

- *theorem, close match* — Defines the essential norm modulo compact operators, proves submultiplicativity and Lipschitz properties, and identifies it with the infimum and limit of singular values on Hilbert spaces. (33 declarations; Douglas 1998; Müller 2003)
- *theorem, exact match* — Constructs the closed compact two-sided ideal and Calkin C*-algebra, proves Atkinson's invertibility characterization of Fredholm operators, and establishes the locally constant Calkin index group homomorphism. (48 declarations; Douglas 1998; Kato 1995; Aiena 2004)

**Sources**: [Conway 1985](https://doi.org/10.1007/978-1-4757-3828-5), *A Course in Functional Analysis*; [Gohberg, Goldberg & Kaashoek 2003](https://doi.org/10.1007/978-3-0348-7980-4), *Basic Classes of Linear Operators*; [Douglas 1998](https://doi.org/10.1007/978-1-4612-1656-8), *Banach Algebra Techniques in Operator Theory*; [Müller 2003](https://doi.org/10.1007/978-3-0348-7788-6), *Spectral Theory of Linear Operators and Spectral Systems in Banach Algebras*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Aiena 2004](https://doi.org/10.1007/1-4020-2525-4), *Fredholm and Local Spectral Theory, with Applications to Multipliers*


### Method of Continuity and Codimension-1 Fredholm Range Annihilators

`PaperLib.Analysis.Fredholm.ContinuityMethod` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Fredholm/ContinuityMethod.lean) · 16 public theorems · 2 definitions · 367 lines

This module develops two standard Banach-space functional analysis tools under standard Lean axioms:

1. **Method of continuity (Gilbarg–Trudinger, Theorem 5.2)** along a convex linear homotopy `s ↦ (1 - s) • T₀ + s • T₁` (`s ∈ [0, 1]`): if `T₀` is invertible (or bijective) and every convex combination satisfies the uniform a priori lower bound `‖x‖ ≤ C * ‖L_s x‖`, then every operator along the homotopy—and in particular `T₁`—is invertible, yielding an explicit `ContinuousLinearEquiv` whose inverse satisfies `‖e.symm y‖ ≤ C * ‖y‖`. Both `[RCLike 𝕜]` (covering `ℝ` and `ℂ`) and uncoerced `ℝ` forms are provided.
2. **Codimension-1 Fredholm range annihilator**: if `T : E →L[𝕜] F` is Fredholm of index `0` with one-dimensional kernel (`Module.finrank 𝕜 T.ker = 1`), then `T.range` is a closed hyperplane in `F`, cut out as the kernel of a nonzero continuous linear functional `Λ : F →L[𝕜] 𝕜`. More generally, this holds whenever `T.range` is closed and `Module.finrank 𝕜 (F ⧸ T.range) = 1`.
3. **Non-vacuity and sharpness witnesses**: concrete real-line homotopies demonstrating both the positive method-of-continuity conclusion and necessity of the uniform lower bound, together with a finite-rank Fredholm witness on `ℝ × ℝ` for the codimension-1 annihilator.

**Main declarations**

- `ContinuousLinearMap.isInvertible_on_Icc_of_convex_homotopy_rclike`, `ContinuousLinearMap.isInvertible_of_convex_homotopy_rclike`, `ContinuousLinearMap.equivOfConvexHomotopyRCLike`
- `ContinuousLinearMap.isInvertible_on_Icc_of_convex_homotopy`, `ContinuousLinearMap.isInvertible_of_convex_homotopy`, `ContinuousLinearMap.equivOfConvexHomotopy`
- `ContinuousLinearMap.finrank_coker_eq_one_of_index_eq_zero`, `ContinuousLinearMap.exists_clm_ker_eq_range_of_finrank_coker_eq_one`, `ContinuousLinearMap.exists_clm_ker_eq_range_of_isFredholm`
- `ContinuousLinearMap.continuityMethod_witness`, `ContinuousLinearMap.continuityMethod_sharpness_witness`, `ContinuousLinearMap.fredholm_codimOne_annihilator_witness`

**Literature-linked results**

- *theorem, close match* — Proves the convex-homotopy method of continuity for uniformly bounded-below operators between Banach spaces and constructs bounded annihilators of codimension-one Fredholm ranges. (16 declarations; Kato 1995; Conway 1985)

**Sources**: [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Gohberg, Goldberg & Kaashoek 2003](https://doi.org/10.1007/978-3-0348-7980-4), *Basic Classes of Linear Operators*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Conway 1985](https://doi.org/10.1007/978-1-4757-3828-5), *A Course in Functional Analysis*


### Schäffer's Closedness and Constant Finite Codimension of Covariant Sequences

`PaperLib.Analysis.Fredholm.CovariantSequence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Fredholm/CovariantSequence.lean) · 27 public theorems · 11 definitions · 620 lines

Flags: 1 formalization caveat

This module formalizes Schäffer's lemma on regular subcomplete covariant sequences associated to nonautonomous linear difference equations in Banach spaces over an arbitrary complete nontrivially normed field `𝕜` (Schäffer, Math. Ann. 187, 1970, Lemma 3.4), together with a bridge to real discrete evolution families `Dynamics.discreteEvol` and infinite-dimensional `ℓ²(ℕ, ℝ)` positive and sharpness witnesses.

**Main declarations**

- Discrete transitions and covariant-sequence predicates: `ContinuousLinearMap.discreteTransitionAux`, `ContinuousLinearMap.discreteTransition`, `Submodule.IsSubcomplete`, `ContinuousLinearMap.IsCovariantSequence`, `ContinuousLinearMap.IsAlgebraicallyRegular`, `ContinuousLinearMap.IsSubcompleteSequence`.
- Schäffer's Lemma 3.4: `ContinuousLinearMap.quotientEquivSuccOfCovariant`, `ContinuousLinearMap.quotientEquivZeroOfCovariant`, `ContinuousLinearMap.finiteDimensional_quotient_of_covariant`, `ContinuousLinearMap.finrank_quotient_eq_of_covariant`, `ContinuousLinearMap.isClosed_of_covariant`, `ContinuousLinearMap.closedComplemented_of_covariant`.
- Real discrete evolution bridge: `Dynamics.finiteDimensional_quotient_of_covariant_discreteEvol`, `Dynamics.finrank_quotient_eq_of_covariant_discreteEvol`, `Dynamics.isClosed_of_covariant_discreteEvol`, `Dynamics.closedComplemented_of_covariant_discreteEvol`.
- Infinite-dimensional `ℓ²(ℕ, ℝ)` witnesses: `ContinuousLinearMap.covariantSequence_l2Real_witness`, `ContinuousLinearMap.covariantSequence_l2Real_noncompact_sharp_witness`.

**Literature-linked results**

- *theorem, exact match* — Formalizes subcomplete subspaces, discrete transition operators, and Schäffer's theorem on closedness, complementability, and constant finite codimension of covariant subspace sequences. (27 declarations; Schäffer 1970; Gohberg, Goldberg & Kaashoek 1990)

**Sources**: [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Müller 2003](https://doi.org/10.1007/978-3-0348-7788-6), *Spectral Theory of Linear Operators and Spectral Systems in Banach Algebras*; [Schäffer 1970](https://doi.org/10.1007/bf01368161), *Linear difference equations: Closedness of covariant sequences*; [Gohberg, Goldberg & Kaashoek 1990](https://doi.org/10.1007/978-3-0348-7509-7), *Classes of Linear Operators Vol. I*


### Full Cube Compression for Fredholm Groups

`PaperLib.Analysis.Fredholm.CubeCompression` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Fredholm/CubeCompression.lean) · 2 public theorems · 6 definitions · 917 lines

This module proves full flag compression for continuous cubes in the Fredholm group `P.FredholmGroup` (`GL_P(E)`) associated with any normed perturbation class `P` on a Banach space `E` over `𝕜` (`[RCLike 𝕜]`) equipped with a `Δ`-flag or `ℕ`-flag `F`, without assuming uniform operator-norm bounds on `F.proj n` or density of finite-rank operators in `P`:

1. **Radial collar deformation** (`collarHomotopyFun`): radially expands the inner cube `cubeRadius t ≤ 1 / 2` and pushes the collar `1 / 2 ≤ cubeRadius t` onto `Cube.boundary (Fin n)` relative to `Cube.boundary (Fin n)`, so that a cube taking boundary values in `F.finiteGLSubgroup P N₀` becomes valued in `F.finiteGLSubgroup P N₀` on the entire collar `1 / 2 ≤ cubeRadius t`.
2. **Partition-of-unity approximation** (`exists_homotopic_pou_approx`): using a finite open cover and partition of unity on `{t | cubeRadius t ≤ 3 / 4}` together with convexity of open balls inside `P.openUnitOffset` and a radial cutoff, deforms a collar-normalized cube relative to `Cube.boundary (Fin n)` to a cube whose offsets lie in `F.matrixSubmodule P N₀ ⊔ Submodule.span 𝕜 (Set.range d)` for finitely many approximants `d` from any subset `S ⊆ P.Carrier` approximating the cube on `{t | cubeRadius t ≤ 3 / 4}`.
3. **Full cube compression** (`PaperLib.ContinuousLinearMap.DeltaFlag.compress_cube_rel_boundary_deltaFlag`, `PaperLib.ContinuousLinearMap.DeltaFlag.compress_cube_rel_boundary`): chains collar deformation, partition-of-unity approximation with `S = Set.univ`, quotient bundle cube lifting into `finiteRankClosure P` (`PaperLib.ContinuousLinearMap.NormedPerturbationClass.quotientLift_cube`), a second collar deformation, partition-of-unity approximation into `finiteRankSubmodule P`, and finite-rank flag compression (`PaperLib.ContinuousLinearMap.DeltaFlag.compress_finiteRank_cube_rel_boundary_deltaFlag`) to deform any `n`-cube with boundary in `GL(N₀)` relative to `Cube.boundary (Fin n)` into `GL(N)` for some `N ≥ N₀`.
4. **Concrete example**: on `ℓ²(ℕ, ℝ)` with the canonical Hilbert-basis flag and `compactBanachPerturbationClass`, exhibits an explicit `1`-cube equal to `1` on `Cube.boundary (Fin 1)` whose midpoint offset is compact of infinite rank (hence outside `finiteRankSubmodule P` and outside `GL(m)` for every `m : ℕ+`), yet compresses relative to `Cube.boundary (Fin 1)` into `GL(N)` for some `N ≥ 1`.

**Main declarations**

- `PaperLib.ContinuousLinearMap.DeltaFlag.compress_cube_rel_boundary_deltaFlag`
- `PaperLib.ContinuousLinearMap.DeltaFlag.compress_cube_rel_boundary`

**Literature-linked results**

- *theorem, exact match* — Proves relative cube compression from Fredholm perturbation groups into finite-dimensional flag general linear subgroups fixing cube boundaries. (2 declarations; Elworthy & Tromba 1970; Palais 1965)

**Sources**: [de la Harpe 1972](https://doi.org/10.1007/bfb0071306), *Classical Banach-Lie Algebras and Banach-Lie Groups of Operators in Hilbert Space*; [Gohberg, Goldberg & Kaashoek 1990](https://doi.org/10.1007/978-3-0348-7509-7), *Classes of Linear Operators Vol. I*; [Elworthy & Tromba 1970](https://doi.org/10.1090/pspum/015/0264708), *Differential structures and Fredholm maps on Banach manifolds*; [Palais 1965](https://doi.org/10.1016/0040-9383(65)90057-1), *On the homotopy type of certain groups of operators*


### Approximate Eigenpairs and Spectra of Hilbert Direct Sums

`PaperLib.Analysis.Fredholm.DirectSumSpectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Fredholm/DirectSumSpectrum.lean) · 30 public theorems · 2 definitions · 764 lines

This file develops two spectral tools for bounded operators on Hilbert and Banach direct sums:

1. **Approximate eigenpairs and spectral distance for self-adjoint operators**: for a bounded self-adjoint operator `T : H →L[ℂ] H` on a complex Hilbert space `H`, every `v ≠ 0` and `l : ℝ` admit a real spectral value `μ` with `|μ - l| * ‖v‖ ≤ ‖(T - (l : ℂ) • 1) v‖` (`IsSelfAdjoint.exists_mem_spectrum_real_mul_norm_le`). Combining this estimate with Weyl's discrete-spectrum theorem (`nontrivial_ker_of_mem_spectrum_diff_essentialSpectrum`) turns any approximate eigenpair whose spectral neighborhood avoids `essentialSpectrum ℂ T` (e.g. outside `[-r, r]`) into an actual eigenvalue and nonzero eigenvector (`IsSelfAdjoint.exists_eigenvalue_of_approx_eigenpair`).
2. **Eigenvalues, spectrum, Fredholmness, and essential spectrum of `lp` direct sums**: for a uniformly bounded family `T : ∀ i, E i →L[𝕜] E i` acting via `lp.mapCLM p T hK hTK`, we record the coordinate-inclusion identities and Hilbert adjoint for `lp.singleContinuousLinearMap`, prove that invertibility and Fredholmness descend to every summand (`lp.isUnit_of_isUnit_mapCLM`, `lp.isFredholm_of_isFredholm_mapCLM`), deduce the spectral and essential-spectral union inclusions, and prove a cofinite-invertibility criterion (`lp.isFredholm_mapCLM_of_cofinite_isUnit`), norm-tail exclusion, and self-adjoint interval localization (`lp.essentialSpectrum_mapCLM_subset_Icc_of_cofinite_norm_le`).
3. **Nontriviality and sharpness witnesses**: on `ℓ²(ℕ, ℂ)`, `⊕ ((n + 1 : ℂ)⁻¹ • 1)` shows that `0` can lie in the essential spectrum of a direct sum of invertible summands, proving sharpness of the uniform inverse bound; a rank-one self-adjoint direct sum with a non-exact approximate eigenvector witnesses `IsSelfAdjoint.exists_eigenvalue_of_essentialSpectrum_subset_Icc`.

**Main declarations**

- `IsSelfAdjoint.exists_mem_spectrum_real_mul_norm_le`, `IsSelfAdjoint.exists_real_mem_spectrum_dist_lt`, `IsSelfAdjoint.exists_real_mem_spectrum_dist_le`
- `IsSelfAdjoint.exists_nontrivial_ker_of_approx_eigenpair`, `IsSelfAdjoint.exists_eigenvalue_of_approx_eigenpair`, `IsSelfAdjoint.exists_nontrivial_ker_of_approx_eigenpair_le`, `IsSelfAdjoint.exists_eigenvalue_of_approx_eigenpair_le`, `IsSelfAdjoint.exists_eigenvalue_of_essentialSpectrum_subset_Icc`, `IsSelfAdjoint.exists_eigenvalue_le_of_essentialSpectrum_subset_Icc`
- `lp.evalCLM_comp_singleContinuousLinearMap`, `lp.norm_singleContinuousLinearMap_le`, `lp.adjoint_singleContinuousLinearMap`, `lp.adjoint_evalCLM`, `lp.inner_single_eq_zero_of_ne`
- `lp.hasEigenvalue_mapCLM_of_hasEigenvalue`, `lp.isUnit_of_isUnit_mapCLM`, `lp.spectrum_subset_spectrum_mapCLM`, `lp.iUnion_spectrum_subset_spectrum_mapCLM`
- `lp.isFredholm_of_isFredholm_mapCLM`, `lp.essentialSpectrum_subset_essentialSpectrum_mapCLM`, `lp.iUnion_essentialSpectrum_subset_essentialSpectrum_mapCLM`, `lp.isFredholm_mapCLM_of_cofinite_isUnit`, `lp.notMem_essentialSpectrum_mapCLM_of_cofinite_norm_lt`, `lp.essentialSpectrum_mapCLM_subset_Icc_of_cofinite_norm_le`
- `lp.exists_zero_mem_essentialSpectrum_mapCLM_of_forall_isUnit`, `lp.exists_approx_eigenpair_non_eigenvector_yielding_eigenvalue`

**Literature-linked results**

- *theorem, close match* — Establishes spectral distance bounds for self-adjoint Hilbert operators and upgrades approximate eigenpairs outside the essential spectrum to genuine eigenvalues. (10 declarations; Kato 1995; Gohberg, Goldberg & Kaashoek 2003)
- *theorem, close match* — Develops coordinate embeddings, diagonal map operators, and spectrum and essential-spectrum formulas for l2 Hilbert direct sums. (20 declarations; Müller 2003; Gohberg, Goldberg & Kaashoek 1990)

**Sources**: [Conway 1985](https://doi.org/10.1007/978-1-4757-3828-5), *A Course in Functional Analysis*; [Douglas 1998](https://doi.org/10.1007/978-1-4612-1656-8), *Banach Algebra Techniques in Operator Theory*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Gohberg, Goldberg & Kaashoek 2003](https://doi.org/10.1007/978-3-0348-7980-4), *Basic Classes of Linear Operators*; [Müller 2003](https://doi.org/10.1007/978-3-0348-7788-6), *Spectral Theory of Linear Operators and Spectral Systems in Banach Algebras*; [Gohberg, Goldberg & Kaashoek 1990](https://doi.org/10.1007/978-3-0348-7509-7), *Classes of Linear Operators Vol. I*


### Essential Growth Bounds, Compact Perturbations, and Spectral-Radius Stability of `C₀`-Semigroups

`PaperLib.Analysis.Fredholm.EssentialGrowthBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Fredholm/EssentialGrowthBound.lean) · 37 public theorems · 4 definitions · 1,395 lines

Flags: 2 formalization caveats

This module develops the Fredholm essential-spectrum and Calkin-algebra growth-bound theory for complex strongly continuous operator semigroups `OperatorSemigroup.C0Semigroup ℂ E` on Banach spaces under standard Lean axioms:

1. **Extended-real logarithm and Fekete submultiplicativity**: defines `erealLog : ℝ → EReal` (`erealLog r = ⊥` for `r ≤ 0`, `Real.log r` for `r > 0`) and proves Fekete's submultiplicative exponential-abscissa theorem `iInf_erealLog_div_and_tendsto_of_submultiplicative` in `EReal`.
2. **Calkin homomorphism and compact-difference Weyl/Nussbaum invariance**: establishes the Calkin quotient homomorphism properties along `T.op`, the supremum formula `A.essentialSpectralRadius = ⨆ μ ∈ essentialSpectrum ℂ A, ‖μ‖₊`, and invariance of essential spectrum, Weyl spectrum, essential norm, and essential spectral radius under compact differences `IsCompactOperator (A - B)`.
3. **Essential growth bound and exponential spectral-radius formulas**: defines `HasEssentialGrowthBound T M ω` and `essentialGrowthBound T : EReal`, proves Fekete limit and infimum representations together with `r_ess(T(t)) = exp(t * ω_ess(T))` and `r(T(t)) = exp(t * ω_0(T))` (`t > 0`), and establishes compact-perturbation invariance of `essentialGrowthBound` via Duhamel's formula and Mazur's theorem.
4. **Point Spectrum Mapping Theorem and Engel–Nagel growth-bound formula**: proves that boundary spectral points outside the essential spectrum are eigenvalues, establishes the Point Spectrum Mapping Theorem (`exists_eigenvalue_generator_of_eigenvalue_op`), and derives `ω_0(T) = max (essentialGrowthBound T) (discreteSpectralAbscissaAt T t)` and `ω_0(T) = max (essentialGrowthBound T) (complexSpectralBound T.generatorPMap)`, characterizing uniform exponential stability by `essentialGrowthBound T < 0` and `complexSpectralBound T.generatorPMap < 0`.

**Main definitions**

- `PaperLib.Analysis.Fredholm.erealLog`: extended-real logarithm `ℝ → EReal` mapping `r ≤ 0` to `⊥` and `r > 0` to `(Real.log r : EReal)`.
- `PaperLib.Analysis.Fredholm.HasEssentialGrowthBound`: exponential essential-norm bound `∀ t ≥ 0, (T.op t).essentialNorm ≤ M * Real.exp (ω * t)`.
- `PaperLib.Analysis.Fredholm.essentialGrowthBound`: essential growth abscissa `ω_ess(T) : EReal`.
- `PaperLib.Analysis.Fredholm.discreteSpectralAbscissaAt`: outside-essential spectral growth abscissa `⨆ μ ∈ spectrum ℂ (T.op t) \ essentialSpectrum ℂ (T.op t), erealLog ‖μ‖ / t`.

**Main results**

- `PaperLib.Analysis.Fredholm.iInf_erealLog_div_and_tendsto_of_submultiplicative`: Fekete's submultiplicative infimum and limit formula in `EReal`.
- `PaperLib.Analysis.Fredholm.essentialGrowthBound_from_essentialSpectralRadius`, `PaperLib.Analysis.Fredholm.growthBound_from_spectralRadius`: Fekete limits and exponential spectral-radius laws `r_ess(T(t)) = exp(t * ω_ess(T))` and `r(T(t)) = exp(t * ω_0(T))`.
- `PaperLib.Analysis.Fredholm.isCompactOperator_sub_of_duhamel_compact`, `PaperLib.Analysis.Fredholm.essentialGrowthBound_eq_of_isCompactOperator_sub`, `PaperLib.Analysis.Fredholm.exists_c0Semigroup_compactPerturbation_essentialGrowthBound`: compactness of Duhamel differences and compact-perturbation invariance of `essentialGrowthBound`.
- `PaperLib.Analysis.Fredholm.hasEigenvalue_of_mem_frontier_spectrum_diff_essentialSpectrum`, `PaperLib.Analysis.Fredholm.exists_eigenvalue_generator_of_eigenvalue_op`: Fredholm boundary eigenvalues and Engel–Nagel Point Spectrum Mapping Theorem.
- `PaperLib.Analysis.Fredholm.growthBound_eq_max_essentialGrowthBound_discreteSpectralAbscissa`, `PaperLib.Analysis.Fredholm.growthBound_eq_max_essentialGrowthBound_complexSpectralBound`, `PaperLib.Analysis.Fredholm.isUniformlyExponentiallyStable_iff_essentialGrowthBound_lt_zero`: Engel–Nagel growth-bound decomposition and uniform exponential stability criterion.

**Literature-linked results**

- *theorem, exact match* — Fekete-Nussbaum essential spectral-radius formulas, compact Duhamel perturbation invariance, point spectrum mapping theorem, and Engel-Nagel growth-bound stability criterion. (37 declarations; Engel & Nagel 2000; Pazy 1983; Nussbaum 1970)

**Sources**: [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Gohberg, Goldberg & Kaashoek 1990](https://doi.org/10.1007/978-3-0348-7509-7), *Classes of Linear Operators Vol. I*; [Engel & Nagel 2000](https://doi.org/10.1007/b97696), *One-Parameter Semigroups for Linear Evolution Equations*; [Pazy 1983](https://doi.org/10.1007/978-1-4612-5561-1), *Semigroups of Linear Operators and Applications to Partial Differential Equations*; [Nussbaum 1970](https://doi.org/10.1215/s0012-7094-70-03759-2), *The radius of the essential spectrum*


### Essential Spectral Radius, Quasi-Compactness, and Peripheral Spectral Gap

`PaperLib.Analysis.Fredholm.EssentialSpectralRadius` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Fredholm/EssentialSpectralRadius.lean) · 56 public theorems · 5 definitions · 883 lines

For a bounded linear endomorphism `T : E →L[ℂ] E` of a complex Banach space `E`, the *essential spectral radius* `T.essentialSpectralRadius` (valued in `ℝ≥0∞`) and its real counterpart `T.essentialSpectralRadiusReal` (valued in `ℝ`) are defined via the spectral radius and Gelfand radius of the Calkin coset `calkinMk ℂ E T` in `CalkinAlgebra ℂ E`. Combining the Calkin identification `essentialSpectrum ℂ T = spectrum ℂ (calkinMk ℂ E T)` with Gelfand's spectral radius formula yields Nussbaum's formula `((T ^ n).essentialNorm) ^ (1 / n) → T.essentialSpectralRadiusReal` and the compact-approximation criterion for bounding `T.essentialSpectralRadiusReal`.

**Main declarations**

- `ContinuousLinearMap.essentialSpectralRadius`, `ContinuousLinearMap.essentialSpectralRadiusReal`, `ContinuousLinearMap.essentialSpectralRadius_eq_ofReal`, `ContinuousLinearMap.toReal_essentialSpectralRadius`, `ContinuousLinearMap.norm_le_essentialSpectralRadiusReal_of_mem_essentialSpectrum`
- `ContinuousLinearMap.tendsto_essentialNorm_pow_rpow_one_div`, `ContinuousLinearMap.tendsto_sInf_norm_pow_sub_compact_rpow`, `ContinuousLinearMap.essentialSpectralRadiusReal_le_of_exists_compact_bound`, `ContinuousLinearMap.essentialSpectralRadiusReal_id`
- `ContinuousLinearMap.IsQuasiCompactOperator`, `ContinuousLinearMap.peripheralSpectrum`, `ContinuousLinearMap.isQuasiCompactOperator_zero_l2Complex`, `ContinuousLinearMap.not_isQuasiCompactOperator_id_l2Complex`
- `IsSelfAdjoint.norm_apply_le_of_pow_bound`, `ContinuousLinearMap.hasEigenvalue_of_mem_spectrum_of_essentialSpectralRadiusReal_lt`, `ContinuousLinearMap.finite_spectrum_ge_of_isSelfAdjoint`, `ContinuousLinearMap.finite_peripheralSpectrum_of_isSelfAdjoint`
- `ContinuousLinearMap.rankOneProj`, `ContinuousLinearMap.pow_sub_rankOneProj`, `ContinuousLinearMap.norm_sub_rankOneProj_eq_toReal_spectralRadius`, `ContinuousLinearMap.spectrum_sub_rankOneProj_diff_zero_one`, `ContinuousLinearMap.one_notMem_spectrum_sub_rankOneProj_iff`, `ContinuousLinearMap.spectrum_sub_rankOneProj_eq_of_eigenspace_eq`, `ContinuousLinearMap.norm_sub_rankOneProj_lt_one_iff`, `ContinuousLinearMap.exists_mem_peripheralSpectrum_norm_eq_sub_rankOneProj`, `ContinuousLinearMap.norm_sub_rankOneProj_le_of_peripheralSpectrum_diff_eq_empty`, `ContinuousLinearMap.norm_sub_rankOneProj_le_of_forall_peripheralSpectrum_diff_eq_empty`

**Literature-linked results**

- *theorem, exact match* — Defines the essential spectral radius and quasi-compact operators, proves compact-perturbation invariance, and establishes Nussbaum's asymptotic essential-norm power-root formula. (33 declarations; Nussbaum 1970; Müller 2003)
- *theorem, close match* — Develops peripheral spectral sets, rank-one spectral deflation for self-adjoint operators, and finiteness of peripheral eigenvalues outside the essential spectral radius. (23 declarations; Hennion & Hervé 2001; Kato 1995)

**Sources**: [Gohberg, Goldberg & Kaashoek 1990](https://doi.org/10.1007/978-3-0348-7509-7), *Classes of Linear Operators Vol. I*; [Conway 1985](https://doi.org/10.1007/978-1-4757-3828-5), *A Course in Functional Analysis*; [Nussbaum 1970](https://doi.org/10.1215/s0012-7094-70-03759-2), *The radius of the essential spectrum*; [Müller 2003](https://doi.org/10.1007/978-3-0348-7788-6), *Spectral Theory of Linear Operators and Spectral Systems in Banach Algebras*; [Hennion & Hervé 2001](https://doi.org/10.1007/b87874), *Limit Theorems for Markov Chains and Stochastic Properties of Dynamical Systems by Quasi-Compactness*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*


### Bounded Weyl and Browder Operators, Essential Spectra, and Schechter--Weyl Theory

`PaperLib.Analysis.Fredholm.EssentialSpectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Fredholm/EssentialSpectrum.lean) · 94 public theorems · 5 definitions · 1,208 lines

Refining invertibility to Fredholmness of index zero (`IsWeyl`) and Fredholmness with finite ascent and descent (`IsBrowder`) yields `essentialSpectrum 𝕜 T ⊆ weylSpectrum 𝕜 T ⊆ browderSpectrum 𝕜 T ⊆ spectrum 𝕜 T`, together with Calkin identification, compactness, complex nonemptiness, compact perturbation invariance, invertible-plus-finite-rank/compact characterizations, Schechter's and Browder's intersection formulas, Weyl's theorem for self-adjoint Hilbert operators, and Hardy-shift separations.

**Main declarations**

- `ContinuousLinearMap.IsWeyl`, `ContinuousLinearMap.IsBrowder`, `ContinuousLinearMap.essentialSpectrum`, `ContinuousLinearMap.weylSpectrum`, `ContinuousLinearMap.browderSpectrum`, `ContinuousLinearMap.essentialSpectrum_eq_spectrum_calkinMk`
- `ContinuousLinearMap.isCompact_essentialSpectrum`, `ContinuousLinearMap.isCompact_weylSpectrum`, `ContinuousLinearMap.essentialSpectrum_nonempty`, `ContinuousLinearMap.browderSpectrum_add_of_isCompactOperator_of_commute`
- `ContinuousLinearMap.isWeyl_tfae`, `ContinuousLinearMap.isBrowder_tfae`, `ContinuousLinearMap.weylSpectrum_eq_iInter_compact`, `ContinuousLinearMap.browderSpectrum_eq_iInter_commute_compact`
- `ContinuousLinearMap.essentialSpectrum_eq_weylSpectrum_of_isSelfAdjoint`, `ContinuousLinearMap.mem_spectrum_diff_essentialSpectrum_iff_of_isSelfAdjoint`, `ContinuousLinearMap.essentialSpectrum_ssubset_weylSpectrum_toeplitz_one`, `ContinuousLinearMap.weylSpectrum_ssubset_browderSpectrum_toeplitz_prodMap_adjoint`

**Literature-linked results**

- *theorem, exact match* — Defines Weyl and Browder operators and proves their characterizations as invertible operators perturbed by finite-rank or compact operators (commuting in the Browder case). (46 declarations; Schechter 1966; Aiena 2004; Müller 2003)
- *theorem, exact match* — Establishes the inclusion hierarchy, compactness, nonemptiness, Schechter-Browder compact-perturbation intersection formulas, self-adjoint Weyl equality, and Toeplitz separation witnesses for essential, Weyl, and Browder spectra. (48 declarations; Schechter 1966; Browder 1961; Kato 1995)

**Sources**: [Conway 1985](https://doi.org/10.1007/978-1-4757-3828-5), *A Course in Functional Analysis*; [Douglas 1998](https://doi.org/10.1007/978-1-4612-1656-8), *Banach Algebra Techniques in Operator Theory*; [Schechter 1966](https://doi.org/10.1016/0022-247x(66)90085-0), *On the essential spectrum of an arbitrary operator. I*; [Aiena 2004](https://doi.org/10.1007/1-4020-2525-4), *Fredholm and Local Spectral Theory, with Applications to Multipliers*; [Müller 2003](https://doi.org/10.1007/978-3-0348-7788-6), *Spectral Theory of Linear Operators and Spectral Systems in Banach Algebras*; [Browder 1961](https://doi.org/10.1007/bf01343363), *On the spectral theory of elliptic differential operators. I*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*


### CW Homotopy Type and Compact Factorization of Finite-Dimensional GL(∞)

`PaperLib.Analysis.Fredholm.FiniteGLCW` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Fredholm/FiniteGLCW.lean) · 13 public theorems · 14 definitions · 1,127 lines

For a normed space `E` over `𝕜` (`[RCLike 𝕜]`), a normed perturbation class `P` on `E`, and an `ℕ`-flag `F` on `E`, this module proves that the inductive limit general linear group `F.finiteGLInf P = ⋃ n : ℕ+, GL(n)` has CW homotopy type and admits compact factorizations into finite stages.

**Main definitions**

- `PaperLib.ContinuousLinearMap.DeltaFlag.adaptedSeq`: adapted sequence `(v k)` for an `ℕ`-flag `F` with `v (k + 1) ∈ F.compl ⟨k + 1, _⟩`.
- `PaperLib.ContinuousLinearMap.DeltaFlag.adaptedBasis`: adapted `𝕜`-basis `(v 0, ..., v k)` of `F.subspace ⟨k + 1, _⟩`.
- `PaperLib.ContinuousLinearMap.DeltaFlag.finiteGLSubgroupHomeomorphGL`: topological group isomorphism `F.finiteGLSubgroup P ⟨k + 1, _⟩ ≃ₜ* GL (Fin (k + 1)) 𝕜`.

**Main results**

- `PaperLib.ContinuousLinearMap.DeltaFlag.linearIndependent_adaptedSubspace`: linear independence of `(v 0, ..., v k)` in `F.subspace ⟨k + 1, _⟩`.
- `PaperLib.ContinuousLinearMap.DeltaFlag.finiteGLSubgroupHomeomorphGL_apply`: matrix action formula for `finiteGLSubgroupHomeomorphGL` in the adapted basis.
- `PaperLib.ContinuousLinearMap.DeltaFlag.finiteGLSubgroupHomeomorphGL_inclusion`: compatibility of `finiteGLSubgroupHomeomorphGL` with `TauCeti.stabilizeGL`.
- `PaperLib.ContinuousLinearMap.DeltaFlag.cwType_finiteGLInf`: `F.finiteGLInf P` has `TauCeti.CWType`.
- `PaperLib.ContinuousLinearMap.DeltaFlag.exists_step_lift_of_isCompact`: continuous factorization of compact-domain maps into a single finite stage `F.finiteGLSubgroup P N`.
- `PaperLib.ContinuousLinearMap.DeltaFlag.exists_boundary_step_of_cube`: finite-stage factorization of continuous `n`-cube boundary maps into `F.finiteGLInf P`.

**Literature-linked results**

- *theorem, close match* — Constructs adapted bases for Banach-space flags, identifies finite flag subgroups with finite-dimensional general linear groups, and proves CW homotopy type and compact stage factorization for inductive-limit GL(infinity). (13 declarations; Palais 1965; Elworthy & Tromba 1970)

**Sources**: [de la Harpe 1972](https://doi.org/10.1007/bfb0071306), *Classical Banach-Lie Algebras and Banach-Lie Groups of Operators in Hilbert Space*; [Lindenstrauss & Tzafriri 1977](https://doi.org/10.1007/978-3-642-66557-8), *Classical Banach Spaces I*; [Palais 1965](https://doi.org/10.1016/0040-9383(65)90057-1), *On the homotopy type of certain groups of operators*; [Elworthy & Tromba 1970](https://doi.org/10.1090/pspum/015/0264708), *Differential structures and Fredholm maps on Banach manifolds*


### Weak Homotopy Equivalence and Palais–Švarc Homotopy Equivalence for GL(∞)

`PaperLib.Analysis.Fredholm.FiniteGLHomotopy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Fredholm/FiniteGLHomotopy.lean) · 3 public theorems · 1 definitions · 404 lines

For a Banach space `E` over `𝕜` (`[RCLike 𝕜]`), a normed perturbation class `P` on `E`, and an `ℕ`-flag `F` on `E`, this module proves that the canonical inclusion `GL(∞) → GL_P(E)` (`F.finiteGLInfIncl P`) is a weak homotopy equivalence and in fact a genuine homotopy equivalence:

**Main results**

- `PaperLib.ContinuousLinearMap.DeltaFlag.isWeakHomotopyEquivalence_finiteGLInfIncl`: combining full cube compression (`compress_cube_rel_boundary`) with compact factorization into finite stages (`exists_step_lift_of_isCompact`) yields bijections on `π_0` and on `π_{n+1}` at every basepoint.
- `PaperLib.ContinuousLinearMap.DeltaFlag.exists_cwType_homotopyDomination_fredholmGroup`: restricting scalars of `P.Carrier` to `ℝ` via `RestrictScalars ℝ 𝕜 P.Carrier` yields nerve homotopy domination of `P.openUnitOffset`, transported to `P.FredholmGroup` in the universe of `E`.
- `PaperLib.ContinuousLinearMap.DeltaFlag.finiteGLInfIncl_homotopyEquiv_of_natFlag`: combining the CW homotopy type of `F.finiteGLInf P`, the weak homotopy equivalence `F.finiteGLInfIncl P`, and the CW homotopy domination of `P.FredholmGroup` via Whitehead's theorem for CW-dominated codomains yields `e : F.finiteGLInf P ≃ₕ P.FredholmGroup` with `e.toFun = F.finiteGLInfIncl P`.
- All results are proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Literature-linked results**

- *theorem, exact match* — Proves weak homotopy equivalence, CW homotopy domination, and genuine Palais-Švarc-Elworthy-Tromba homotopy equivalence between inductive-limit GL(infinity) and Banach Fredholm perturbation groups. (3 declarations; Palais 1965; Elworthy & Tromba 1970)

**Sources**: [de la Harpe 1972](https://doi.org/10.1007/bfb0071306), *Classical Banach-Lie Algebras and Banach-Lie Groups of Operators in Hilbert Space*; [Gohberg, Goldberg & Kaashoek 1990](https://doi.org/10.1007/978-3-0348-7509-7), *Classes of Linear Operators Vol. I*; [Palais 1965](https://doi.org/10.1016/0040-9383(65)90057-1), *On the homotopy type of certain groups of operators*; [Elworthy & Tromba 1970](https://doi.org/10.1090/pspum/015/0264708), *Differential structures and Fredholm maps on Banach manifolds*


### Finite-Rank Flag Compression for Fredholm Groups

`PaperLib.Analysis.Fredholm.FiniteRankCompression` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Fredholm/FiniteRankCompression.lean) · 2 public theorems · 2 definitions · 927 lines

This module proves finite-rank flag compression for continuous cubes in the Fredholm group `P.FredholmGroup` (`GL_P(E)`) relative to the cube boundary `Cube.boundary (Fin n)` under standard Lean axioms, without assuming uniform operator-norm bounds `‖F.proj n‖ ≤ M` on the flag projections:

1. **Hahn–Banach conjugation (Step A)**: Given a continuous cube `f : C(Fin n → I, P.FredholmGroup)` whose boundary values lie in `F.finiteGLSubgroup P N₀` (`GL(N₀)`) and whose offsets `f t - I` all have range contained in a fixed finite-dimensional subspace `Y₀`, we construct a small finite-rank perturbation `S ∈ P` (`‖S‖ < 1 / 2`) vanishing on `F.subspace N₀`, mapping into `F.compl N₀`, and moving `Y₀.map (1 - F.proj N₀)` into `F.subspace N` for some `N ≥ N₀`. Conjugating `f` by the continuous path `t ↦ I + t S` fixes the boundary pointwise and yields a homotopic cube `g₁` whose offsets have range in `F.subspace N`.
2. **Upper-triangular shear (Step B)**: Straight-line shearing of the offset `K₁(p)` to `K₁(p) ∘ P_N` preserves invertibility at every point `(s, p) ∈ I × I^n` (by block upper-triangular bijectivity and the bounded inverse theorem), fixes the boundary `GL(N₀) ≤ GL(N)` pointwise, and terminates at a cube `g` taking values in `F.finiteGLSubgroup P N` (`GL(N)`).

**Main declarations**

- `PaperLib.ContinuousLinearMap.DeltaFlag.compress_finiteRank_cube_rel_boundary_deltaFlag`
- `PaperLib.ContinuousLinearMap.DeltaFlag.compress_finiteRank_cube_rel_boundary`

**Literature-linked results**

- *theorem, exact match* — Proves relative cube compression for finite-rank-offset cubes in Fredholm perturbation groups into finite-dimensional flag general linear subgroups via Hahn-Banach conjugation and upper-triangular shearing. (2 declarations; Elworthy & Tromba 1970; Palais 1965)

**Sources**: [de la Harpe 1972](https://doi.org/10.1007/bfb0071306), *Classical Banach-Lie Algebras and Banach-Lie Groups of Operators in Hilbert Space*; [Gohberg, Goldberg & Kaashoek 2003](https://doi.org/10.1007/978-3-0348-7980-4), *Basic Classes of Linear Operators*; [Elworthy & Tromba 1970](https://doi.org/10.1090/pspum/015/0264708), *Differential structures and Fredholm maps on Banach manifolds*; [Palais 1965](https://doi.org/10.1016/0040-9383(65)90057-1), *On the homotopy type of certain groups of operators*


### Flag Filtrations, Matricial Perturbation Classes, and Finite-Dimensional GL(∞)

`PaperLib.Analysis.Fredholm.FlagFiltration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Fredholm/FlagFiltration.lean) · 67 public theorems · 19 definitions · 957 lines

This module develops flag filtrations of normed and Banach spaces, the induced matrix filtrations of normed and Banach perturbation classes, and the associated finite-dimensional general linear groups `GL(n)` and their inductive limit `GL(∞)`.

**Main declarations**

- `Topology.InductiveLimitUnion`, `Topology.InductiveLimitUnion.ofStep`, `Topology.InductiveLimitUnion.continuous_iff`, `Topology.InductiveLimitUnion.valContinuousMap`
- `ContinuousLinearMap.sqDimSeq`, `ContinuousLinearMap.DeltaFlag`, `ContinuousLinearMap.NatFlag`, `ContinuousLinearMap.DeltaFlag.proj`, `ContinuousLinearMap.DeltaFlag.proj_comp_proj`, `ContinuousLinearMap.DeltaFlag.not_finiteDimensional`, `ContinuousLinearMap.DeltaFlag.separableSpace`
- `ContinuousLinearMap.schauderNatFlag`, `ContinuousLinearMap.hilbertBasisNatFlag`
- `ContinuousLinearMap.DeltaFlag.matrixProj`, `ContinuousLinearMap.DeltaFlag.matrixSubmodule`, `ContinuousLinearMap.DeltaFlag.matrixCompl`, `ContinuousLinearMap.DeltaFlag.matrixSubmoduleEquiv`, `ContinuousLinearMap.DeltaFlag.finrank_matrixSubmodule`, `ContinuousLinearMap.DeltaFlag.matrixDeltaFlag`
- `ContinuousLinearMap.BanachPerturbationClass.IsMatricial`, `ContinuousLinearMap.BanachPerturbationClass.isMatricial_iff_dense`, `ContinuousLinearMap.BanachPerturbationClass.isMatricial_of_tendsto_matrixProj`
- `ContinuousLinearMap.DeltaFlag.finiteGLSubgroup`, `ContinuousLinearMap.DeltaFlag.finiteGLInf`, `ContinuousLinearMap.DeltaFlag.finiteGLInfIncl`
- Standard theory of Banach flags, direct-limit topologies, and finite-dimensional approximations of Fredholm groups following K. K. Mukherjea, *Cohomology theory for Banach manifolds*, J. Math. Mech. 19 (1970), 731–744, and K. D. Elworthy and A. J. Tromba, *Differential structures and Fredholm maps on Banach manifolds*, Proc. Sympos. Pure Math. XV, AMS (1970), pp. 45–94. Exposition:
- `\label{def:ff-inductive-limit-union}`, `\label{prop:ff-inductive-limit-universal}`: `Topology.InductiveLimitUnion`, `Topology.InductiveLimitUnion.continuous_iff`, `Topology.InductiveLimitUnion.valContinuousMap`, `Topology.InductiveLimitUnion.continuous_lift`.
- `\label{def:ff-delta-flag}`, `\label{prop:ff-flag-projections}`, `\label{prop:ff-flag-infdim-separable}`: `DeltaFlag`, `NatFlag`, `DeltaFlag.proj`, `DeltaFlag.proj_comp_proj`, `DeltaFlag.not_finiteDimensional`, `DeltaFlag.separableSpace`.
- `\label{prop:ff-schauder-hilbert-flags}`: `schauderNatFlag`, `hilbertBasisNatFlag`, `schauderNatFlag_proj`, `hilbertBasisNatFlag_compl_eq_orthogonal`.
- `\label{def:ff-matrix-filtration}`, `\label{thm:ff-matrix-submodule-equiv}`, `\label{def:ff-matricial}`, `\label{prop:ff-matricial-dense}`: `DeltaFlag.matrixProj`, `DeltaFlag.matrixSubmodule`, `DeltaFlag.matrixCompl`, `DeltaFlag.matrixSubmoduleEquiv`, `DeltaFlag.finrank_matrixSubmodule`, `DeltaFlag.matrixDeltaFlag`, `BanachPerturbationClass.IsMatricial`, `BanachPerturbationClass.isMatricial_iff_dense`, `BanachPerturbationClass.isMatricial_of_tendsto_matrixProj`.
- `\label{def:ff-finite-gl}`, `\label{prop:ff-finite-gl-char}`, `\label{def:ff-gl-inf}`: `DeltaFlag.finiteGLSubgroup`, `DeltaFlag.mem_finiteGLSubgroup_iff_mapsTo_and_eq_on_compl`, `DeltaFlag.finiteGLInf`, `DeltaFlag.finiteGLInfIncl`, `DeltaFlag.finiteGLInfIncl_injective`, `DeltaFlag.range_finiteGLInfIncl`.

**Literature-linked results**

- *theorem, close match* — Develops countable inductive-limit union topologies and constructs finite-dimensional flag general linear subgroups and their direct limit GL(infinity) inside Fredholm perturbation groups. (21 declarations; Palais 1965; Elworthy & Tromba 1970)
- *theorem, close match* — Formalizes complemented Banach-space flags from Schauder and Hilbert bases together with induced quadratic-dimension matrix filtrations on normed and matricial Banach perturbation classes. (48 declarations; Elworthy & Tromba 1970; Gohberg, Goldberg & Kaashoek 1990)

**Sources**: [de la Harpe 1972](https://doi.org/10.1007/bfb0071306), *Classical Banach-Lie Algebras and Banach-Lie Groups of Operators in Hilbert Space*; [Lindenstrauss & Tzafriri 1977](https://doi.org/10.1007/978-3-642-66557-8), *Classical Banach Spaces I*; [Palais 1965](https://doi.org/10.1016/0040-9383(65)90057-1), *On the homotopy type of certain groups of operators*; [Elworthy & Tromba 1970](https://doi.org/10.1090/pspum/015/0264708), *Differential structures and Fredholm maps on Banach manifolds*; [Gohberg, Goldberg & Kaashoek 1990](https://doi.org/10.1007/978-3-0348-7509-7), *Classes of Linear Operators Vol. I*


### Hennion's Essential Spectral Radius Theorem

`PaperLib.Analysis.Fredholm.Hennion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Fredholm/Hennion.lean) · 25 public theorems · 0 definitions · 798 lines

This module formalizes Hennion's essential spectral radius theorem (1993) for bounded linear endomorphisms satisfying a compact-error (Doeblin--Fortet / Lasota--Yorke) inequality on complex Banach spaces, together with its asymptotic, iterated Lasota--Yorke, Ehrling--Lasota--Yorke, and real-Banach complexification lifting corollaries.

**Main declarations**

- `ContinuousLinearMap.isUpperSemiFredholm_sub_smul_of_pow_compact_estimate`: Peetre upper semi-Fredholm criterion from a compact-error power bound.
- `ContinuousLinearMap.isWeyl_sub_smul_of_forall_isUpperSemiFredholm`, `ContinuousLinearMap.essentialSpectralRadiusReal_le_of_forall_isUpperSemiFredholm`: connected outer annulus index continuation for `Φ_+`.
- `ContinuousLinearMap.essentialSpectralRadiusReal_le_of_pow_compact_estimate`, `ContinuousLinearMap.essentialSpectralRadiusReal_pow_le_of_pow_compact_estimate`: Hennion's theorem in single-power form.
- `ContinuousLinearMap.essentialSpectralRadiusReal_le_of_forall_gt_compact_estimate`, `ContinuousLinearMap.essentialSpectralRadiusReal_le_of_tendsto_pow_compact_estimate`: asymptotic Hennion bounds.
- `ContinuousLinearMap.norm_pow_le_of_lasotaYorke`, `ContinuousLinearMap.norm_pow_le_of_lasotaYorke_contraction`, `ContinuousLinearMap.essentialSpectralRadiusReal_le_of_lasotaYorke`, `ContinuousLinearMap.isQuasiCompactOperator_of_lasotaYorke`: Doeblin--Fortet / Lasota--Yorke iteration and quasi-compactness.
- `ContinuousLinearMap.exists_lasotaYorke_comp_of_isCompactOperator`, `ContinuousLinearMap.exists_pow_le_of_lasotaYorke_ehrling`, `ContinuousLinearMap.essentialSpectralRadiusReal_le_of_lasotaYorke_ehrling`, `ContinuousLinearMap.isQuasiCompactOperator_and_powerBounded_of_lasotaYorke_ehrling`: Ehrling--Lasota--Yorke norm weakening, essential spectral radius bound, and power boundedness.
- `ContinuousLinearMap.norm_complexify_le_add_norm_complexify`, `ContinuousLinearMap.injective_complexify_iff`, `ContinuousLinearMap.essentialSpectralRadiusReal_complexify_le_of_pow_compact_estimate`, `ContinuousLinearMap.gelfandRadius_calkinMk_le_of_pow_compact_estimate`, `ContinuousLinearMap.essentialSpectralRadiusReal_complexify_le_of_lasotaYorke`, `ContinuousLinearMap.essentialSpectralRadiusReal_complexify_le_of_lasotaYorke_ehrling`, `ContinuousLinearMap.isQuasiCompactOperator_complexify_and_powerBounded_of_lasotaYorke_ehrling`: real-Banach complexification lifting with exact constants via the Taylor norm.
- `ContinuousLinearMap.hennion_l2Complex_witness`, `ContinuousLinearMap.hennion_l2Real_complexify_witness`, `ContinuousLinearMap.hennion_compactness_sharp_witness`: non-vacuity and sharpness witnesses on `lp (fun _ : ℕ ↦ ℂ) 2` and `lp (fun _ : ℕ ↦ ℝ) 2`.

**Literature-linked results**

- *theorem, exact match* — Proves Hennion's essential spectral radius theorem from Doeblin-Fortet and Lasota-Yorke compact-error power bounds along with Ehrling-Lasota-Yorke quasi-compactness and real-Banach complexification corollaries. (25 declarations; Hennion 1993; Hennion & Hervé 2001; Nussbaum 1970)

**Sources**: [Gohberg, Goldberg & Kaashoek 1990](https://doi.org/10.1007/978-3-0348-7509-7), *Classes of Linear Operators Vol. I*; [Müller 2003](https://doi.org/10.1007/978-3-0348-7788-6), *Spectral Theory of Linear Operators and Spectral Systems in Banach Algebras*; [Hennion 1993](https://doi.org/10.1090/s0002-9939-1993-1129880-8), *Sur un théorème spectral et son application aux noyaux lipchitziens*; [Hennion & Hervé 2001](https://doi.org/10.1007/b87874), *Limit Theorems for Markov Chains and Stochastic Properties of Dynamical Systems by Quasi-Compactness*; [Nussbaum 1970](https://doi.org/10.1215/s0012-7094-70-03759-2), *The radius of the essential spectrum*


### The Lebow--Schechter Lemma and Banach-Space Incomparability Notions

`PaperLib.Analysis.Fredholm.Incomparability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Fredholm/Incomparability.lean) · 29 public theorems · 5 definitions · 986 lines

This module proves the Lebow--Schechter nuclear perturbation theorem for bounded linear operators without closed range, deduces Kato's theorem that every strictly singular operator from a Banach space is inessential, and develops total, essential, and projective incomparability:

1. **Lebow--Schechter nuclear perturbation theorem and Kato's inclusion** (`ContinuousLinearMap.exists_nuclear_norm_lt_not_cofg_closure`, `ContinuousLinearMap.IsStrictlySingular.isInessential`): for any $A \colon X \to Y$ between Banach spaces over $\mathbb{R}$ or $\mathbb{C}$ without closed range and $\varepsilon > 0$, there exists nuclear $B$ with $\|B\| < \varepsilon$ and nuclear gauge $< \varepsilon$ such that $\overline{\mathrm{ran}(A - B)}$ has infinite codimension in $Y$; hence every strictly singular $T \colon X \to Y$ from a Banach space is inessential.
2. **Total, essential, and projective incomparability** (`NormedSpace.IsTotallyIncomparable`, `NormedSpace.IsEssentiallyIncomparable`, `NormedSpace.IsProjectivelyIncomparable`), with subspace-operator and inessential characterizations, symmetry, the hierarchy `IsTotallyIncomparable → IsEssentiallyIncomparable → IsProjectivelyIncomparable`, congruence, complemented-subspace inheritance, left/right finite direct-sum stability, total incomparability of `ℓ¹(ℕ, 𝕜)` and `ℓ²(ℕ, 𝕜)`, and failure of projective self-incomparability on `ℓ²(ℕ, 𝕜)`.

**Main declarations**

- `ContinuousLinearMap.exists_nuclear_norm_lt_not_cofg_closure`, `ContinuousLinearMap.IsStrictlySingular.isInessential`
- `NormedSpace.IsTotallyIncomparable`, `NormedSpace.IsEssentiallyIncomparable`, `NormedSpace.IsProjectivelyIncomparable`, `NormedSpace.isTotallyIncomparable_iff_forall_submodule_isStrictlySingular`, `NormedSpace.isEssentiallyIncomparable_iff_forall_isInessential`, `NormedSpace.IsTotallyIncomparable.isEssentiallyIncomparable`, `NormedSpace.IsEssentiallyIncomparable.isProjectivelyIncomparable`, `NormedSpace.IsTotallyIncomparable.symm`, `NormedSpace.IsEssentiallyIncomparable.symm`, `NormedSpace.IsProjectivelyIncomparable.symm`, `NormedSpace.isTotallyIncomparable_congr`, `NormedSpace.isEssentiallyIncomparable_congr`, `NormedSpace.isProjectivelyIncomparable_congr`, `NormedSpace.IsTotallyIncomparable.of_closedComplemented`, `NormedSpace.IsEssentiallyIncomparable.of_closedComplemented`, `NormedSpace.IsProjectivelyIncomparable.of_closedComplemented`, `NormedSpace.isTotallyIncomparable_prod_left_iff`, `NormedSpace.isTotallyIncomparable_prod_right_iff`, `NormedSpace.isEssentiallyIncomparable_prod_left_iff`, `NormedSpace.isEssentiallyIncomparable_prod_right_iff`, `NormedSpace.isTotallyIncomparable_l1_l2`, `NormedSpace.not_isProjectivelyIncomparable_l2_self`

**Literature-linked results**

- *theorem, exact match* — Proves the Lebow-Schechter nuclear perturbation lemma for non-closed-range operators and deduces that strictly singular operators from a Banach space are inessential. (3 declarations; Lebow & Schechter 1971; Kato 1958; Aiena 2004)
- *theorem, close match* — Develops total, essential, and projective incomparability of normed spaces, establishes their implication hierarchy and direct-sum stability, and proves total incomparability of l1 and l2. (26 declarations; Aiena 2004; Gohberg, Goldberg & Kaashoek 2003)

**Sources**: [Lindenstrauss & Tzafriri 1977](https://doi.org/10.1007/978-3-642-66557-8), *Classical Banach Spaces I*; [Lindenstrauss & Tzafriri 1979](https://doi.org/10.1007/978-3-662-35347-9), *Classical Banach Spaces II*; [Lebow & Schechter 1971](https://doi.org/10.1016/0022-1236(71)90041-3), *Semigroups of operators and measures of noncompactness*; [Kato 1958](https://doi.org/10.1007/bf02790238), *Perturbation theory for nullity, deficiency and other quantities of linear operators*; [Aiena 2004](https://doi.org/10.1007/1-4020-2525-4), *Fredholm and Local Spectral Theory, with Applications to Multipliers*; [Gohberg, Goldberg & Kaashoek 2003](https://doi.org/10.1007/978-3-0348-7980-4), *Basic Classes of Linear Operators*


### Riesz–Schauder Spectral Corollaries and Unilateral Shift Index Realizations

`PaperLib.Analysis.Fredholm.IndexPerturbation.AtkinsonRieszSchauder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Fredholm/IndexPerturbation/AtkinsonRieszSchauder.lean) · 6 public theorems · 0 definitions · 201 lines

Building directly on `ContinuousLinearMap.IsFredholm` (`Mathlib.Analysis.Normed.Operator.Fredholm.Basic`), `ContinuousLinearMap.index` (`TauCeti.Topology.Algebra.Module.ContinuousLinearMap.Index`), `TauCeti.Analysis.Fredholm.*`, `TauCeti.Analysis.Normed.Operator.Compact.*`, and `PaperLib.Analysis.KasparovAssembly.IndexPairing.ShiftWitness`, this module establishes non-duplicate Riesz–Schauder spectral and Fredholm-index corollaries under standard Lean axioms:

1. **Rescaled compact perturbations of the identity**: for any compact endomorphism `K` and nonzero scalar `c ≠ 0` on a Banach space over an `IsRCLikeNormedField`, `c • 1 - K` is Fredholm of index `0` (`PaperLib.Analysis.Fredholm.isFredholm_smul_one_sub_compact_index_zero`).
2. **Riesz–Schauder eigenvalue limits and Fredholm alternative**: every injective sequence of eigenvalues of a compact operator converges to `0` (`PaperLib.Analysis.Fredholm.riesz_schauder_eigenvalue_tendsto_zero`), `0` is the sole possible accumulation point of the eigenvalue set even on incomplete normed spaces (`PaperLib.Analysis.Fredholm.riesz_schauder_accPt_eigenvalues_eq_zero`), and on Banach spaces over an `IsRCLikeNormedField` every `μ ≠ 0` satisfies the combined Fredholm alternative for `μ • 1 - K` (`PaperLib.Analysis.Fredholm.riesz_schauder_fredholm_alternative`).
3. **Unilateral shift index realizations and compact-perturbation obstruction**: powers of the unilateral right and left shifts on `ℓ²(ℕ, ℂ)` realize every integer `k : ℤ` as a Fredholm index (`PaperLib.Analysis.Fredholm.exists_fredholm_index_eq`), and `lp.unilateralShift` cannot be written as `1 + K` for any compact operator `K` (`PaperLib.Analysis.Fredholm.unilateralShift_ne_one_add_compact`).

**Main results**

- `PaperLib.Analysis.Fredholm.isFredholm_smul_one_sub_compact_index_zero`: `c • 1 - K` is Fredholm with index `0` for `K` compact and `c ≠ 0`.
- `PaperLib.Analysis.Fredholm.riesz_schauder_eigenvalue_tendsto_zero`: every injective sequence of eigenvalues of a compact operator tends to `0`.
- `PaperLib.Analysis.Fredholm.riesz_schauder_accPt_eigenvalues_eq_zero`: `0` is the only possible accumulation point of the eigenvalue set of a compact operator.
- `PaperLib.Analysis.Fredholm.riesz_schauder_fredholm_alternative`: combined index-`0` Fredholm and spectral-eigenvalue alternative at `μ ≠ 0`.
- `PaperLib.Analysis.Fredholm.exists_fredholm_index_eq`: surjectivity of the Fredholm index onto `ℤ` via shift powers on `ℓ²(ℕ, ℂ)`.
- `PaperLib.Analysis.Fredholm.unilateralShift_ne_one_add_compact`: `lp.unilateralShift ≠ 1 + K` for every compact operator `K` on `ℓ²(ℕ, ℂ)`.

**Sources**: Conway 1990, *A Course in Functional Analysis*; Rudin 1991, *Functional Analysis*; [Bourbaki 2023](https://doi.org/10.1007/978-3-031-19505-1), *Théories Spectrales. Chapitres 3 à 5*


### Strictly Singular and Inessential Operators

`PaperLib.Analysis.Fredholm.Inessential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Fredholm/Inessential.lean) · 44 public theorems · 4 definitions · 955 lines

This module develops the theory of strictly singular and inessential continuous linear operators between normed and Banach spaces, Mazur's basic-sequence extraction theorem on closed finite-codimension subspaces, Pietsch--Mertins kernel/cokernel duality for `id - S ∘ T` and `id - T ∘ S`, and Fredholm perturbation stability under inessential operators:

1. **Strictly singular operators** (`ContinuousLinearMap.IsStrictlySingular`): bounded operators that are not bounded below on any closed infinite-dimensional subspace, with equivalent unit-vector and closed-embedding characterizations, Mazur basic-sequence norm-smallness (`ContinuousLinearMap.exists_closed_inf_norm_le_of_small_on_cofg`), closed two-sided operator ideal properties, inclusion of compact operators, $2 \times 2$ block matrix characterization, and non-vacuity witnesses on $\ell^2(\mathbb{N}, \mathbb{K})$.
2. **Inessential operators, Pietsch--Mertins lemma, and Fredholm perturbation stability** (`ContinuousLinearMap.IsInessential`): operators $T \colon X \to Y$ such that $I_X - S T$ is Fredholm for every $S \colon Y \to X$, together with explicit continuous linear equivalences $\ker(I_X - S T) \simeq \ker(I_Y - T S)$ (`kerOneSubCompEquiv`) and $X / \mathrm{ran}(I_X - S T) \simeq Y / \mathrm{ran}(I_Y - T S)$ (`cokerOneSubCompEquiv`), equality of Fredholm indices, symmetric and index-zero characterizations, closed two-sided operator ideal closure (`0`, `smul`, `neg`, `add`, `sub`, `comp_clm`, `clm_comp`, `isClosed_setOf_isInessential`), perturbation stability of Fredholmness and index (`IsFredholm.add_of_isInessential`, `index_add_of_isInessential`), $2 \times 2$ block matrix characterization (`isInessential_prod_iff`), and non-vacuity witnesses on $\ell^2(\mathbb{N}, \mathbb{K})$.

**Main declarations**

- `ContinuousLinearMap.IsStrictlySingular`, `ContinuousLinearMap.isStrictlySingular_iff`, `ContinuousLinearMap.isStrictlySingular_iff_forall_unit`, `ContinuousLinearMap.isStrictlySingular_iff_not_isClosedEmbedding`, `ContinuousLinearMap.exists_closed_inf_norm_le_of_small_on_cofg`, `ContinuousLinearMap.isClosed_setOf_isStrictlySingular`, `IsCompactOperator.isStrictlySingular`, `ContinuousLinearMap.isStrictlySingular_prod_iff`
- `ContinuousLinearMap.IsInessential`, `ContinuousLinearMap.isInessential_iff`, `ContinuousLinearMap.kerOneSubCompEquiv`, `ContinuousLinearMap.cokerOneSubCompEquiv`, `ContinuousLinearMap.index_id_sub_comp_eq`, `ContinuousLinearMap.isFredholm_id_sub_comp_iff`, `ContinuousLinearMap.isInessential_iff_forall_comp_left`, `ContinuousLinearMap.isInessential_iff_forall_index_zero`, `ContinuousLinearMap.IsFredholm.add_of_isInessential`, `ContinuousLinearMap.index_add_of_isInessential`, `ContinuousLinearMap.IsInessential.add`, `ContinuousLinearMap.isClosed_setOf_isInessential`, `ContinuousLinearMap.isInessential_prod_iff`

**Literature-linked results**

- *theorem, exact match* — Formalizes Kato's strictly singular operators and proves subspace characterizations, norm closedness, and two-sided operator-ideal properties. (18 declarations; Kato 1958; Aiena 2004)
- *theorem, exact match* — Formalizes Kleinecke's ideal of inessential operators, proves symmetry, norm closedness, and Fredholm-index invariance under inessential perturbations. (26 declarations; Kleinecke 1963; Aiena 2004)

**Sources**: [Lindenstrauss & Tzafriri 1977](https://doi.org/10.1007/978-3-642-66557-8), *Classical Banach Spaces I*; [Gohberg, Goldberg & Kaashoek 2003](https://doi.org/10.1007/978-3-0348-7980-4), *Basic Classes of Linear Operators*; [Kato 1958](https://doi.org/10.1007/bf02790238), *Perturbation theory for nullity, deficiency and other quantities of linear operators*; [Aiena 2004](https://doi.org/10.1007/1-4020-2525-4), *Fredholm and Local Spectral Theory, with Applications to Multipliers*; [Kleinecke 1963](https://doi.org/10.1090/s0002-9939-1963-0155197-5), *Almost-Finite, Compact, and Inessential Operators*


### Compactness, Finite-Rank Criteria, and Essential Spectrum of the Operator Modulus

`PaperLib.Analysis.Fredholm.ModulusSpectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Fredholm/ModulusSpectrum.lean) · 11 public theorems · 0 definitions · 461 lines

For bounded linear operators `T : H₁ →L[𝕜] H₂` between Hilbert spaces over `𝕜` (`ℝ` or `ℂ`), this module relates the compactness, finite-rank property, Loewner positivity of norm defects, and Fredholm essential spectrum of the operator modulus `T.modulus = |T| = √(T† ∘L T)` to those of `T` and of the Gram operator `T† ∘L T`:

1. **Compactness and finite-rank equivalences**: `T† ∘L T` is compact (respectively has finite-dimensional range) if and only if `T` is compact (respectively has finite-dimensional range), and consequently `T.modulus` is compact (respectively has finite-dimensional range) if and only if `T` is.
2. **Norm-defect positivity and finite-rank equivalence**: whenever `‖T‖ ≤ c`, both `(c : 𝕜) • 1 - T.modulus` and `((c ^ 2 : ℝ) : 𝕜) • 1 - T† ∘L T` are positive in the Loewner order; over `ℂ` with `0 ≤ c` and `‖T‖ ≤ c`, `(c : ℂ) • 1 - T.modulus` has finite-dimensional range if and only if `((c ^ 2 : ℝ) : ℂ) • 1 - T† ∘L T` has finite-dimensional range.
3. **Essential spectrum square equivalence**: for any positive operator `P : H →L[ℂ] H` on a complex Hilbert space and `0 ≤ α`, `(α : ℂ) ∈ essentialSpectrum ℂ P` holds if and only if `((α ^ 2 : ℝ) : ℂ) ∈ essentialSpectrum ℂ (P ∘L P)`; specializing to `P = T.modulus` yields `(α : ℂ) ∈ essentialSpectrum ℂ T.modulus ↔ ((α ^ 2 : ℝ) : ℂ) ∈ essentialSpectrum ℂ (T† ∘L T)` (Kover, *Quaest. Math.* 28 (2005), no. 4, 401–408, Lemma 3).
4. **Infinite-dimensional witnesses and sharpness**: concrete operators on `ℓ²(ℕ, ℂ)` witness both non-vacuity of the essential-spectrum equivalence at positive spectral values and the necessity of the hypothesis `0 ≤ α` (demonstrated at `α = -1` for the identity operator).

**Main declarations**

- `ContinuousLinearMap.isCompactOperator_adjoint_comp_self_iff`, `ContinuousLinearMap.isCompactOperator_modulus_iff`
- `ContinuousLinearMap.hasFiniteRange_adjoint_comp_self_iff`, `ContinuousLinearMap.hasFiniteRange_modulus_iff`
- `ContinuousLinearMap.isPositive_smul_one_sub_modulus_of_norm_le`, `ContinuousLinearMap.isPositive_smul_one_sub_adjoint_comp_self_of_norm_le`, `ContinuousLinearMap.hasFiniteRange_smul_one_sub_modulus_iff`
- `ContinuousLinearMap.IsPositive.mem_essentialSpectrum_iff_sq_mem`, `ContinuousLinearMap.mem_essentialSpectrum_modulus_iff_sq`
- `ContinuousLinearMap.two_mem_essentialSpectrum_modulus_two_smul_one_l2Complex`, `ContinuousLinearMap.neg_one_notMem_essentialSpectrum_modulus_one_l2Complex`

**Literature-linked results**

- *theorem, close match* — Establishes compactness, finite-rank equivalence, and square-mapping essential-spectrum identities relating bounded Hilbert-space operators, T*T, and the operator modulus |T|. (11 declarations; Kato 1995; Gohberg, Goldberg & Kaashoek 2003; Müller 2003)

**Sources**: [Conway 1985](https://doi.org/10.1007/978-1-4757-3828-5), *A Course in Functional Analysis*; [Douglas 1998](https://doi.org/10.1007/978-1-4612-1656-8), *Banach Algebra Techniques in Operator Theory*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Gohberg, Goldberg & Kaashoek 2003](https://doi.org/10.1007/978-3-0348-7980-4), *Basic Classes of Linear Operators*; [Müller 2003](https://doi.org/10.1007/978-3-0348-7788-6), *Spectral Theory of Linear Operators and Spectral Systems in Banach Algebras*


### Weyl's Theorem for Bounded Normal Operators on Hilbert Spaces

`PaperLib.Analysis.Fredholm.NormalWeyl` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Fredholm/NormalWeyl.lean) · 30 public theorems · 1 definitions · 681 lines

Weyl's theorem for bounded normal operators (`IsStarNormal T`) on Hilbert spaces over `ℝ` or `ℂ`, extending `PaperLib.Analysis.Fredholm.EssentialSpectrum` and `PaperLib.Analysis.NormaloidOperator.Hyponormal`:

1. Over any `RCLike 𝕜` (`ℝ` or `ℂ`), every normal Fredholm operator has ascent at most `1`, index `0`, and descent at most `1`, hence is Browder (`IsFredholm.isBrowder_of_isStarNormal`), and all three essential spectra coincide: `essentialSpectrum 𝕜 T = weylSpectrum 𝕜 T = browderSpectrum 𝕜 T`.
2. Over `ℂ`, via the normal continuous functional calculus (`cfc`) on the C⋆-algebra `H →L[ℂ] H`, `spectrum ℂ T \ weylSpectrum ℂ T` consists precisely of the isolated points of `spectrum ℂ T` whose eigenspace is finite-dimensional (equivalently `isolatedFiniteEigenvalues ℂ T`, `π₀₀(T)`), so `weylSpectrum ℂ T = spectrum ℂ T \ isolatedFiniteEigenvalues ℂ T` (with identical formulas for `essentialSpectrum ℂ T` and `browderSpectrum ℂ T`).
3. Concrete non-vacuity and sharpness witnesses on `WithLp 2 (ℂ × ℂ)` (`proj01Op`) and `HardySpace` (`toeplitz (fourierLp 1 ∞ 1)` and its product with its adjoint) show isolated eigenvalues in `π₀₀ \ σ_W` and confirm that normality cannot be dropped for `σ_ess = σ_W`, `σ_W = σ_B`, or `σ_W = σ \ π₀₀`.

**Main declarations**

- `ContinuousLinearMap.isStarNormal_sub_smul_iff`, `ContinuousLinearMap.IsFredholm.isBrowder_of_isStarNormal`, `ContinuousLinearMap.essentialSpectrum_eq_browderSpectrum_of_isStarNormal`, `ContinuousLinearMap.essentialSpectrum_eq_weylSpectrum_of_isStarNormal`, `ContinuousLinearMap.weylSpectrum_eq_browderSpectrum_of_isStarNormal`
- `ContinuousLinearMap.mem_spectrum_diff_weylSpectrum_iff_of_isStarNormal`, `ContinuousLinearMap.nontrivial_ker_of_mem_spectrum_diff_weylSpectrum_of_isStarNormal`, `ContinuousLinearMap.isolatedFiniteEigenvalues_eq_spectrum_diff_weylSpectrum_of_isStarNormal`, `ContinuousLinearMap.weylSpectrum_eq_spectrum_diff_isolatedFiniteEigenvalues_of_isStarNormal`
- `ContinuousLinearMap.proj01Op`, `ContinuousLinearMap.zero_mem_isolatedFiniteEigenvalues_proj01Op`, `ContinuousLinearMap.essentialSpectrum_ne_weylSpectrum_toeplitz_one`, `ContinuousLinearMap.weylSpectrum_ne_browderSpectrum_toeplitz_prodMap_adjoint`

**Literature-linked results**

- *theorem, exact match* — Proves Weyl's theorem for bounded normal operators on Hilbert spaces equating essential, Weyl, and Browder spectra and identifying their complement in the spectrum with isolated finite-multiplicity eigenvalues, together with non-normal Toeplitz counterexamples. (30 declarations; Coburn 1966; Aiena 2004; Müller 2003)

**Sources**: [Conway 1985](https://doi.org/10.1007/978-1-4757-3828-5), *A Course in Functional Analysis*; [Douglas 1998](https://doi.org/10.1007/978-1-4612-1656-8), *Banach Algebra Techniques in Operator Theory*; [Coburn 1966](https://doi.org/10.1307/mmj/1031732778), *Weyl's theorem for nonnormal operators*; [Aiena 2004](https://doi.org/10.1007/1-4020-2525-4), *Fredholm and Local Spectral Theory, with Applications to Multipliers*; [Müller 2003](https://doi.org/10.1007/978-3-0348-7788-6), *Spectral Theory of Linear Operators and Spectral Systems in Banach Algebras*


### Outer Fredholm Spectral Splitting

`PaperLib.Analysis.Fredholm.OuterSpectralSplitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Fredholm/OuterSpectralSplitting.lean) · 39 public theorems · 3 definitions · 1,049 lines

Flags: 1 formalization caveat

For a bounded endomorphism `T : E →L[ℂ] E` on a complex Banach space `E`, Gelfand's formula in the Calkin algebra bounds `essentialSpectrum ℂ T` by the real essential spectral radius `T.essentialSpectralRadiusReal` (`PaperLib.Analysis.Fredholm.EssentialSpectralRadius`), so `T - μ • 1` is Fredholm of index `0` on `{z : ℂ | T.essentialSpectralRadiusReal < ‖z‖}`. The Analytic Fredholm Theorem then yields discrete finite-rank outer spectrum, Browderness, generalized-eigenspace matching, and the canonical outer hyperbolic Riesz splitting `E = X₀ ⊕ X₁` at any `ρ > T.essentialSpectralRadiusReal`.

**Main declarations**

- `ContinuousLinearMap.isFredholm_sub_smul_of_essentialSpectralRadius_lt`, `ContinuousLinearMap.isWeyl_sub_smul_of_essentialSpectralRadius_lt`
- `ContinuousLinearMap.hasFiniteRankPoleAt_sub_smul_of_essentialSpectralRadius_lt`, `isIsolatedSpectralPoint_of_essentialSpectralRadius_lt`, `finite_spectrum_inter_ge_essentialSpectralRadius`, `finite_spectrum_inter_gt_essentialSpectralRadius`, `finiteDimensional_range_pointRieszProjection_of_essentialSpectralRadius_lt`, `maxGenEigenspace_eq_range_pointRieszProjection_of_essentialSpectralRadius_lt`, `isBrowder_sub_smul_of_essentialSpectralRadius_lt`, `exists_eigenvector_of_essentialSpectralRadius_lt`, `hasEigenvalue_of_essentialSpectralRadius_lt`
- `ContinuousLinearMap.outerRieszProjection`, `outerSpectralPart`, `innerSpectralPart`, `spectrum_outerSpectralPart`, `spectrum_innerSpectralPart`, `gelfandRadius_innerSpectralPart_le`, `gelfandRadius_outerSpectralPart_eq`, `map_genEigenspace_outerSpectralPart_eq`, `tendsto_norm_pow_div_pow_zero_of_mem_ker_outerRieszProjection`, `exists_outerSpectralSplitting`
- `ContinuousLinearMap.essentialSpectralRadiusReal_lpCoordProjZero`, `outerSpectralSplitting_lpTwo_witness`

**Literature-linked results**

- *theorem, close match* — Proves Weyl, Browder, finite-rank pole, and finiteness properties of spectral points strictly outside the essential spectral radius. (9 declarations; Kato 1995; Gohberg, Goldberg & Kaashoek 1990; Müller 2003)
- *theorem, close match* — Constructs the finite-rank outer Riesz projection splitting a Banach space into invariant finite-dimensional outer and contracted-radius inner spectral summands. (30 declarations; Kato 1995; Gohberg, Goldberg & Kaashoek 1990; Hennion & Hervé 2001)

**Sources**: [Conway 1985](https://doi.org/10.1007/978-1-4757-3828-5), *A Course in Functional Analysis*; [Douglas 1998](https://doi.org/10.1007/978-1-4612-1656-8), *Banach Algebra Techniques in Operator Theory*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Gohberg, Goldberg & Kaashoek 1990](https://doi.org/10.1007/978-3-0348-7509-7), *Classes of Linear Operators Vol. I*; [Müller 2003](https://doi.org/10.1007/978-3-0348-7788-6), *Spectral Theory of Linear Operators and Spectral Systems in Banach Algebras*; [Hennion & Hervé 2001](https://doi.org/10.1007/b87874), *Limit Theorems for Markov Chains and Stochastic Properties of Dynamical Systems by Quasi-Compactness*


### Generalized Palais–Švarc Lemma, Stabilized Determinant, and Sharpness

`PaperLib.Analysis.Fredholm.PalaisSvarc` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Fredholm/PalaisSvarc.lean) · 14 public theorems · 13 definitions · 1,359 lines

This module formalizes the generalized Palais–Švarc homotopy equivalence for Fredholm groups unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`), together with Neumann-ball, determinant, and sharpness results:

1. **Generalized Palais–Švarc Lemma (unconditional proof and corollaries)**: For every normed perturbation class `P` on a Banach space `E` over `𝕜 ∈ {ℝ, ℂ}` and every `ℕ`-flag `F` on `E`, the inductive-limit inclusion `F.finiteGLInfIncl P : GL(∞) → GL_P(E)` is a homotopy equivalence (`elworthy_tromba_finiteGLInfIncl_homotopyEquiv`), proved via `PaperLib.ContinuousLinearMap.DeltaFlag.finiteGLInfIncl_homotopyEquiv_of_natFlag`. Immediate consequences cover arbitrary `PerturbationClass` and `BanachPerturbationClass` instances (`PerturbationClass.finiteGLInfIncl_homotopyEquiv`, `BanachPerturbationClass.finiteGLInfIncl_homotopyEquiv`).
2. **Unconditional Neumann-ball base case (under standard Lean axioms)**: In any small Neumann ball `U = {T ∈ GL_P(E) | ‖T - I‖_P < r}` (`r = (2 * (‖P.inclL‖ + 1))⁻¹`), both `U` and the inductive limit `⋃ n, GL(n) ∩ U` contract straight-line to the identity, so the inductive-limit inclusion into `U` is unconditionally a homotopy equivalence (`DeltaFlag.finiteGLInf_unitBall_homotopyEquiv`).
3. **Stabilized determinant and disconnectedness (under standard Lean axioms)**: For any `Δ`-flag `F`, restricting `T ∈ GL(n)` to `E_n` defines a level-independent continuous determinant `DeltaFlag.stabilizedDet : F.finiteGLInf P → 𝕜` taking values in `𝕜ˣ`. Over `ℝ`, the reflection along `E_2` has stabilized determinant `-1`, proving that `GL(∞)` is neither connected nor path-connected (`not_connectedSpace_finiteGLInf`, `not_pathConnectedSpace_finiteGLInf`).
4. **Sharpness counterexample (under standard Lean axioms)**: Perturbation axiom (3) (`Φ(E) + P = Φ(E)`) is essential: for `P = F(ℓ²)` and the canonical Hilbert flag on `ℓ²(ℕ, ℝ)`, an explicit trigonometric homotopy in `GL(ℓ²)` joins `1` to the first-coordinate reflection `J₀ ∈ GL(1)`, whereas `stabilizedDet` separates `1` and `J₀` in `GL(∞)`. Hence the ambient inclusion `GL(∞) → GL(ℓ²)` is not a homotopy equivalence (`DeltaFlag.not_homotopyEquiv_fullOpAlgebra`).

**Main declarations**

- `ContinuousLinearMap.DeltaFlag.elworthy_tromba_finiteGLInfIncl_homotopyEquiv`
- `ContinuousLinearMap.DeltaFlag.elworthy_tromba_finiteGLInfIncl_homotopyEquiv_coe`, `ContinuousLinearMap.DeltaFlag.elworthy_tromba_nonempty_homotopyEquiv`, `ContinuousLinearMap.PerturbationClass.finiteGLInfIncl_homotopyEquiv`, `ContinuousLinearMap.BanachPerturbationClass.finiteGLInfIncl_homotopyEquiv`
- `ContinuousLinearMap.DeltaFlag.finiteGLInf_unitBall_homotopyEquiv`
- `ContinuousLinearMap.DeltaFlag.stabilizedDet`, `ContinuousLinearMap.DeltaFlag.not_connectedSpace_finiteGLInf`, `ContinuousLinearMap.DeltaFlag.not_pathConnectedSpace_finiteGLInf`
- `ContinuousLinearMap.DeltaFlag.not_homotopyEquiv_fullOpAlgebra`

**Literature-linked results**

- *theorem, exact match* — Establishes the generalized Palais-Švarc-Elworthy-Tromba homotopy equivalence for matricial perturbation classes, constructs the continuous stabilized determinant separating real components, and proves sharpness against Kuiper's contractible full Hilbert general linear group. (14 declarations; Palais 1965; Elworthy & Tromba 1970; Kuiper 1965)

**Sources**: [de la Harpe 1972](https://doi.org/10.1007/bfb0071306), *Classical Banach-Lie Algebras and Banach-Lie Groups of Operators in Hilbert Space*; [Gohberg, Goldberg & Kaashoek 2003](https://doi.org/10.1007/978-3-0348-7980-4), *Basic Classes of Linear Operators*; [Palais 1965](https://doi.org/10.1016/0040-9383(65)90057-1), *On the homotopy type of certain groups of operators*; [Elworthy & Tromba 1970](https://doi.org/10.1090/pspum/015/0264708), *Differential structures and Fredholm maps on Banach manifolds*; [Kuiper 1965](https://doi.org/10.1016/0040-9383(65)90067-4), *The homotopy type of the unitary group of Hilbert space*


### Jordan Chains of Symmetric-at-Zero Operator Pencils

`PaperLib.Analysis.Fredholm.PencilJordanChain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Fredholm/PencilJordanChain.lean) · 31 public theorems · 9 definitions · 832 lines

This module develops the algebraic and Fredholm-alternative theory of Jordan chains for formal operator pencils $M : \mathbb{N} \to \mathrm{End}_{\mathbb{R}}(E)$ (representing Taylor coefficients $M_j = \frac{1}{j!} L^{(j)}(\lambda_*)$ of a smooth operator family $L(\lambda)$), following the multiplicity and termination theory of Magnus (1976), Rabier (1989), and L\'opez-G\'omez & Mora-Corral (2007):

1. **Jordan chains and obstructions** (`LinearMap.IsPencilJordanChain`, `LinearMap.pencilJordanObstruction`): characterization of length-$m$ Jordan chains via the convolution system $\sum_{j=0}^{r} M_j \xi_{r-j} = 0$ for $r < m$, explicit small-length expansions ($m = 0, 1, 4$), and equivalence of extending a length-$m$ chain by $\xi_m$ with solving $M_0 \xi_m = -\sum_{j=1}^{m} M_j \xi_{m-j}$.
2. **Chain-shift decomposition and obstruction gauge invariance** (`LinearMap.IsPencilJordanChain.exists_sub_eq_sum_smul`, `LinearMap.pencilJordanObstruction_sub_mem_range`, `LinearMap.pencilJordanObstruction_pairing_eq`, `LinearMap.pencilJordanObstruction_four_pairing_eq`): when $\ker M_0 = \mathbb{R} \xi_0$, any two length-$m$ Jordan chains starting at $\xi_0$ differ by a lower-triangular linear combination of earlier chain elements, so their length-$(m+1)$ obstructions differ by an element of $\mathrm{ran}\, M_0$. When $M_0$ is symmetric with respect to a symmetric bilinear form $B$, the pairing $B(\xi_0, \cdot)$ of the obstruction is independent of the choice of chain.
3. **Fredholm-alternative termination and Taylor-map bridge** (`LinearMap.exists_extend_isPencilJordanChain_iff`, `LinearMap.isMaximalJordanChain_iff_pairing_ne_zero`, `LinearMap.isMaximalJordanChain_four_iff`, `LinearMap.pencilTaylorMap`): under the Fredholm range condition $\mathrm{ran}\, M_0 = \{y : B(\xi_0, y) = 0\}$, a length-$m$ chain starting at $\xi_0$ cannot be continued to length $m + 1$ (from any chain starting at $\xi_0$) if and only if $B(\xi_0, \mathrm{obs}_m(M, \xi)) \neq 0$, specialized to $m = 4$ and bridged to $M_j = \frac{1}{j!} L^{(j)}(\lambda_*)$ via `iteratedDeriv`.
4. **Concrete witnesses and symmetry sharpness** (`LinearMap.exists_finFour_maximalJordanChain_four`, `LinearMap.exists_pencilJordanObstruction_pairing_ne_of_not_symm`): a non-trivial $4 \times 4$ operator pencil over $\mathbb{R}^4$ terminating at maximal Jordan chain length $4$, and a $2 \times 2$ sharpness counterexample demonstrating that obstruction pairing invariance fails when $M_0$ is not symmetric with respect to $B$.

**Main declarations**

- `LinearMap.IsPencilJordanChain`, `LinearMap.isPencilJordanChain_def`, `LinearMap.isPencilJordanChain_iff`, `LinearMap.isPencilJordanChain_zero`, `LinearMap.isPencilJordanChain_one_iff`, `LinearMap.isPencilJordanChain_succ_iff`, `LinearMap.isPencilJordanChain_four_iff`
- `LinearMap.pencilJordanObstruction`, `LinearMap.pencilJordanObstruction_def`, `LinearMap.pencilJordanObstruction_apply`, `LinearMap.pencilJordanObstruction_four`
- `LinearMap.IsPencilJordanChain.exists_sub_eq_sum_smul`, `LinearMap.pencilJordanObstruction_sub_mem_range`, `LinearMap.pencilJordanObstruction_pairing_eq`, `LinearMap.pencilJordanObstruction_four_pairing_eq`
- `LinearMap.exists_extend_isPencilJordanChain_iff`, `LinearMap.isMaximalJordanChain_iff_pairing_ne_zero`, `LinearMap.isMaximalJordanChain_four_iff`
- `LinearMap.pencilTaylorMap`, `LinearMap.pencilTaylorMap_def`, `LinearMap.pencilTaylorMap_apply`, `LinearMap.pencilTaylorMap_zero`, `LinearMap.pencilTaylorMap_one`, `LinearMap.pencilTaylorMap_two`, `LinearMap.pencilTaylorMap_three`, `LinearMap.pencilTaylorMap_four`, `LinearMap.pencilTaylorMap_poly_zero`
- `LinearMap.exists_finFour_maximalJordanChain_four`, `LinearMap.exists_pencilJordanObstruction_pairing_ne_of_not_symm`

**Literature-linked results**

- *theorem, close match* — Develops Jordan chains of operator pencils symmetric at zero, pairing characterizations of chain continuation and maximality, polynomial Taylor pencils, and non-symmetric sharpness witnesses. (31 declarations; López-Gómez & Mora-Corral 2007; Magnus 1976; Rabier 1989)

**Sources**: [Gohberg, Goldberg & Kaashoek 1990](https://doi.org/10.1007/978-3-0348-7509-7), *Classes of Linear Operators Vol. I*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [López-Gómez & Mora-Corral 2007](https://doi.org/10.1007/978-3-7643-8401-2), *Algebraic Multiplicity of Eigenvalues of Linear Operators*; [Magnus 1976](https://doi.org/10.1112/plms/s3-32.2.251), *A Generalization of Multiplicity and the Problem of Bifurcation*; [Rabier 1989](https://doi.org/10.1016/0362-546x(89)90021-7), *Generalized Jordan chains and two bifurcation theorems of Krasnoselskii*


### Perturbation Classes and Fredholm Groups

`PaperLib.Analysis.Fredholm.PerturbationClass` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Fredholm/PerturbationClass.lean) · 78 public theorems · 38 definitions · 1,446 lines

This module formalizes perturbation classes and Banach perturbation classes of bounded linear operators on a Banach space `E` over `𝕜` (`[RCLike 𝕜]`), together with their associated Fredholm groups `GL_P(E) = GL(E) ∩ (I + P)` equipped with their open-subset topology, smooth Banach manifold structure, and Banach-Lie group structure.

**Main declarations**

- `ContinuousLinearMap.PerturbationClass`, `ContinuousLinearMap.PerturbationClass.fredholm_add_eq`
- `ContinuousLinearMap.NormedPerturbationClass`, `ContinuousLinearMap.NormedPerturbationClass.Carrier`, `ContinuousLinearMap.NormedPerturbationClass.inclL`, `ContinuousLinearMap.NormedPerturbationClass.compLeftL`, `ContinuousLinearMap.NormedPerturbationClass.compRightL`, `ContinuousLinearMap.NormedPerturbationClass.sandwichL`
- `ContinuousLinearMap.BanachPerturbationClass`, `ContinuousLinearMap.BanachPerturbationClass.toNormedPerturbationClass`
- `ContinuousLinearMap.NormedPerturbationClass.FredholmGroup`, `ContinuousLinearMap.NormedPerturbationClass.FredholmGroup.toOffset`, `ContinuousLinearMap.NormedPerturbationClass.FredholmGroup.isOpenEmbedding_toOffset`, `ContinuousLinearMap.NormedPerturbationClass.FredholmGroup.toOffsetHomeomorph`, `ContinuousLinearMap.BanachPerturbationClass.instLieGroupFredholmGroup`
- `ContinuousLinearMap.finiteRankPerturbationClass`, `ContinuousLinearMap.finiteRankNormedPerturbationClass`, `ContinuousLinearMap.compactBanachPerturbationClass`, `ContinuousLinearMap.schattenBanachPerturbationClass`, `ContinuousLinearMap.strictlySingularBanachPerturbationClass`, `ContinuousLinearMap.inessentialBanachPerturbationClass`
- Standard theory of perturbation classes and Fredholm groups following K. D. Elworthy and A. J. Tromba, *Differential structures and Fredholm maps on Banach manifolds*, Proc. Sympos. Pure Math. XV, AMS (1970), pp. 45–94, and P. de la Harpe, *Classical Banach-Lie Algebras and Banach-Lie Groups of Operators in Hilbert Space*, LNM 285, Springer (1972). Exposition:
- `\label{def:fpc-perturbation-class}`: `PerturbationClass`, `NormedPerturbationClass`, `BanachPerturbationClass`, `PerturbationClass.fredholm_add_eq`.
- `\label{prop:fpc-closure}`: `PerturbationClass.closure`, `PerturbationClass.closureBanachPerturbationClass`.
- `\label{thm:fpc-bilateral-bounded}`: `BanachPerturbationClass.toNormedPerturbationClass`.
- `\label{def:fpc-fredholm-group}`: `NormedPerturbationClass.FredholmGroup`, `BanachPerturbationClass.FredholmGroup`, `FredholmGroup.ofOffset`, `FredholmGroup.isOpenEmbedding_toOffset`, `FredholmGroup.toOffsetHomeomorph`.
- `\label{prop:fpc-lie-group}`: `FredholmGroup.instIsManifold`, `FredholmGroup.mfderiv_toOffset`, `BanachPerturbationClass.instLieGroupFredholmGroup`.
- `\label{prop:fpc-canonical-examples}`: `finiteRankPerturbationClass`, `compactBanachPerturbationClass`, `schattenBanachPerturbationClass`, `strictlySingularBanachPerturbationClass`, `inessentialBanachPerturbationClass`.

**Literature-linked results**

- *theorem, exact match* — Constructs open unit-offset neighborhoods and equips normed and Banach Fredholm perturbation groups with smooth manifold charts and Banach-Lie group structures. (28 declarations; de la Harpe 1972; Elworthy & Tromba 1970; Palais 1965)
- *theorem, close match* — Formalizes algebraic, normed, and Banach Fredholm perturbation classes together with canonical instances for finite-rank, compact, Schatten, strictly singular, and inessential operators. (55 declarations; Elworthy & Tromba 1970; Kleinecke 1963; de la Harpe 1972)

**Sources**: [Gohberg, Goldberg & Kaashoek 2003](https://doi.org/10.1007/978-3-0348-7980-4), *Basic Classes of Linear Operators*; [Aiena 2004](https://doi.org/10.1007/1-4020-2525-4), *Fredholm and Local Spectral Theory, with Applications to Multipliers*; [de la Harpe 1972](https://doi.org/10.1007/bfb0071306), *Classical Banach-Lie Algebras and Banach-Lie Groups of Operators in Hilbert Space*; [Elworthy & Tromba 1970](https://doi.org/10.1090/pspum/015/0264708), *Differential structures and Fredholm maps on Banach manifolds*; [Palais 1965](https://doi.org/10.1016/0040-9383(65)90057-1), *On the homotopy type of certain groups of operators*; [Kleinecke 1963](https://doi.org/10.1090/s0002-9939-1963-0155197-5), *Almost-Finite, Compact, and Inessential Operators*


### Quotient Bundle and Relative Cube Lifting for Fredholm Groups

`PaperLib.Analysis.Fredholm.QuotientBundleLift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Fredholm/QuotientBundleLift.lean) · 19 public theorems · 6 definitions · 887 lines

Given a normed perturbation class `P` on a Banach space `E` over `𝕜` (`[RCLike 𝕜]`), this module develops the topological group structure of `P.FredholmGroup`, the closed two-sided ideal `finiteRankClosure P` generated by bounded finite-rank operators in `P.Carrier`, the associated closed normal subgroup `finiteRankNormalSubgroup P` of `P.FredholmGroup`, and the Serre fibration homotopy lifting property over finite-dimensional subspaces of the quotient `P.Carrier ⧸ finiteRankClosure P`.

**Main declarations**

- `PaperLib.ContinuousLinearMap.PerturbationClass.isInessential_of_mem`
- `PaperLib.ContinuousLinearMap.NormedPerturbationClass.continuous_mul_fredholmGroup`, `PaperLib.ContinuousLinearMap.NormedPerturbationClass.continuous_inv_fredholmGroup`, `PaperLib.ContinuousLinearMap.NormedPerturbationClass.instIsTopologicalGroupFredholmGroup`
- `PaperLib.ContinuousLinearMap.NormedPerturbationClass.finiteRankSubmodule`, `PaperLib.ContinuousLinearMap.NormedPerturbationClass.finiteRankClosure`, `PaperLib.ContinuousLinearMap.NormedPerturbationClass.finiteRankNormalSubgroup`, `PaperLib.ContinuousLinearMap.NormedPerturbationClass.quotientMkL`
- `PaperLib.ContinuousLinearMap.NormedPerturbationClass.exists_mem_openUnitOffset_quotientMkL_eq`, `PaperLib.ContinuousLinearMap.NormedPerturbationClass.quotientLift_cube`

**Literature-linked results**

- *theorem, exact match* — Constructs the closed normal subgroup associated with finite-rank closure in a normed perturbation class and proves relative cube lifting across the quotient group. (21 declarations; Elworthy & Tromba 1970; Palais 1965)

**Sources**: [de la Harpe 1972](https://doi.org/10.1007/bfb0071306), *Classical Banach-Lie Algebras and Banach-Lie Groups of Operators in Hilbert Space*; [Gohberg, Goldberg & Kaashoek 1990](https://doi.org/10.1007/978-3-0348-7509-7), *Classes of Linear Operators Vol. I*; [Elworthy & Tromba 1970](https://doi.org/10.1090/pspum/015/0264708), *Differential structures and Fredholm maps on Banach manifolds*; [Palais 1965](https://doi.org/10.1016/0040-9383(65)90057-1), *On the homotopy type of certain groups of operators*


### General-Field Schwartz Lemma and Schäffer's Compact-Preimage Theorem

`PaperLib.Analysis.Fredholm.SchafferPreimage` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Fredholm/SchafferPreimage.lean) · 13 public theorems · 3 definitions · 581 lines

This module generalizes the functional-analytic Schwartz lemma from real/complex scalars to an arbitrary complete nontrivially normed field `𝕜` and derives Schäffer's range-sum and compact-preimage complementedness theorem (Schäffer, Math. Ann. 187, 1970, Lemma 3.4), together with infinite-dimensional `ℓ²(ℕ, ℝ)` witnesses demonstrating non-vacuity and sharpness of every hypothesis:

1. **General-field Schwartz lemma** (`ContinuousLinearMap.finiteDimensional_coker_add_of_surjective_of_isCompactOperator`, `ContinuousLinearMap.isClosed_range_add_of_surjective_and_isCompactOperator`): over any complete nontrivially normed field `𝕜`, a compact perturbation `T + K` of a surjective bounded linear map `T : E →L[𝕜] F` between Banach spaces has closed range of finite codimension, without any complementation hypothesis on `ker T` or approximation property on `E` or `F`. (These generalize `TauCeti`'s `[RCLike 𝕜]` versions `cofg_range_add_of_surjective_of_isCompactOperator` and `isClosed_range_add_of_surjective_of_isCompactOperator` without colliding with their names.)
2. **Schäffer's range-sum and compact-preimage theorems** (`ContinuousLinearMap.finiteDimensional_coker_of_sup_isCompactOperator`, `ContinuousLinearMap.isClosed_range_of_sup_isCompactOperator`, `ContinuousLinearMap.finiteDimensional_coker_comap_of_sup_isCompactOperator`, `ContinuousLinearMap.isClosed_comap_of_sup_isCompactOperator`, `ContinuousLinearMap.closedComplemented_comap_of_sup_isCompactOperator`, `ContinuousLinearMap.exists_isTopCompl_comap_of_sup_isCompactOperator`, `ContinuousLinearMap.exists_isCompl_isClosed_comap_of_sup_isCompactOperator`, `ContinuousLinearMap.exists_finiteDimensional_isTopCompl_comap_of_sup_isCompactOperator`): for Banach spaces `X₁`, `X`, `Y` over `𝕜`, if `K : X₁ →L[𝕜] X` is compact and `Φ : Y →L[𝕜] X` satisfies `K.range ⊔ Φ.range = ⊤`, then `Φ.range` is closed of finite codimension in `X`, and its preimage `Φ.range.comap K` is closed of finite codimension in `X₁`, hence topologically complemented with a finite-dimensional closed complement.
3. **Infinite-dimensional `ℓ²(ℕ, ℝ)` witnesses and sharpness counterexamples** (`ContinuousLinearMap.schaffer_l2Real_witness`, `ContinuousLinearMap.schaffer_l2Real_noncompact_sharp_witness`, `ContinuousLinearMap.schaffer_l2Real_nonsup_sharp_witness`): a rank-1 projection and its complementary hyperplane projection on `lp (fun _ : ℕ ↦ ℝ) 2` verify joint non-vacuity, while two injective diagonal operators show that neither compactness of `K` nor `K.range ⊔ Φ.range = ⊤` can be omitted.

**Main declarations**

- `ContinuousLinearMap.finiteDimensional_coker_add_of_surjective_of_isCompactOperator`, `ContinuousLinearMap.isClosed_range_add_of_surjective_and_isCompactOperator`
- `ContinuousLinearMap.finiteDimensional_coker_of_sup_isCompactOperator`, `ContinuousLinearMap.isClosed_range_of_sup_isCompactOperator`, `ContinuousLinearMap.finiteDimensional_coker_comap_of_sup_isCompactOperator`, `ContinuousLinearMap.isClosed_comap_of_sup_isCompactOperator`, `ContinuousLinearMap.closedComplemented_comap_of_sup_isCompactOperator`, `ContinuousLinearMap.exists_isTopCompl_comap_of_sup_isCompactOperator`, `ContinuousLinearMap.exists_isCompl_isClosed_comap_of_sup_isCompactOperator`, `ContinuousLinearMap.exists_finiteDimensional_isTopCompl_comap_of_sup_isCompactOperator`
- `ContinuousLinearMap.schaffer_l2Real_witness`, `ContinuousLinearMap.schaffer_l2Real_noncompact_sharp_witness`, `ContinuousLinearMap.schaffer_l2Real_nonsup_sharp_witness`

**Literature-linked results**

- *theorem, close match* — Proves compact-perturbation closed-range and finite-cokernel lemmas over general complete normed fields and deduces Schäffer's closed complemented finite-codimension preimage theorem. (13 declarations; Schäffer 1970; Gohberg, Goldberg & Kaashoek 1990)

**Sources**: [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Conway 1985](https://doi.org/10.1007/978-1-4757-3828-5), *A Course in Functional Analysis*; [Schäffer 1970](https://doi.org/10.1007/bf01368161), *Linear difference equations: Closedness of covariant sequences*; [Gohberg, Goldberg & Kaashoek 1990](https://doi.org/10.1007/978-3-0348-7509-7), *Classes of Linear Operators Vol. I*


### Banach-Space Schur-Complement Reduction, Linearized Families, and Sphere Cokernels

`PaperLib.Analysis.Fredholm.SchurReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Fredholm/SchurReduction.lean) · 54 public theorems · 17 definitions · 1,460 lines

1. **General topological-splitting Schur reduction (`ContinuousLinearMap.schurComplement`)**: for $X = K \oplus X'$, $Y = C \oplus Y'$, and $D : X \to_L[\mathbb{K}] Y$ with $Y' \leftarrow X'$ block `e : X' ≃L[𝕜] Y'`, we define $S(D) : K \to_L[\mathbb{K}] C$, prove triangular block diagonalization, construct `schurKerEquiv` and `schurCokerEquiv` with `@[simp]` evaluation rules, and deduce Fredholm, index, injectivity/surjectivity/invertibility, and equivariance results.

**Main declarations**

- `ContinuousLinearMap.schurComplement`, `ContinuousLinearMap.schurDomainEquiv`, `ContinuousLinearMap.schurCodomainEquiv`, `ContinuousLinearMap.schurKerEquiv`, `ContinuousLinearMap.schurCokerEquiv`: Banach-space Schur-complement reduction and kernel/cokernel equivalences.
- `ContinuousLinearMap.isFredholm_iff_isFredholm_schurComplement`, `ContinuousLinearMap.index_eq_index_schurComplement`: Fredholmness and index preservation under Schur reduction.
- `ContinuousLinearMap.familyLinearization`, `ContinuousLinearMap.hasFDerivAt_schurComplement_at_base`, `Bifurcation.hasFDerivAt_reducedMap_schurComplement`: intrinsic family linearization and Lyapunov–Schmidt reduced derivative formulas.
- `Orientation.unitSphereCokerEquivTangentSpace`, `Orientation.map_unitSphereCokerEquivTangentSpace`, `Orientation.spherePerturbationHomotopy_ne_zero`, `ContinuousLinearMap.schurCokerEquivTangentSpaceOfRangeEqSpan`: oriented unit-sphere cokernel to tangent-space equivalence and perturbation homotopy nonvanishing.

**Literature-linked results**

- *theorem, close match* — Establishes Banach-space block Schur factorizations and proves kernel, cokernel, Fredholmness, index, and invertibility invariance under Schur-complement reduction. (34 declarations; Gohberg, Goldberg & Kaashoek 1990; Gohberg, Goldberg & Kaashoek 2003)
- *theorem, close match* — Develops equivariant Fréchet-derivative Schur reductions for parameterized families together with oriented sphere cokernel-to-tangent-space identifications and concrete witnesses. (20 declarations; Rabier 1989; Magnus 1976)

**Sources**: [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [López-Gómez & Mora-Corral 2007](https://doi.org/10.1007/978-3-7643-8401-2), *Algebraic Multiplicity of Eigenvalues of Linear Operators*; [Gohberg, Goldberg & Kaashoek 1990](https://doi.org/10.1007/978-3-0348-7509-7), *Classes of Linear Operators Vol. I*; [Gohberg, Goldberg & Kaashoek 2003](https://doi.org/10.1007/978-3-0348-7980-4), *Basic Classes of Linear Operators*; [Rabier 1989](https://doi.org/10.1016/0362-546x(89)90021-7), *Generalized Jordan chains and two bifurcation theorems of Krasnoselskii*; [Magnus 1976](https://doi.org/10.1112/plms/s3-32.2.251), *A Generalization of Multiplicity and the Problem of Bifurcation*


### Semi-Fredholm Operators, Extended Index, and Kato Perturbation Stability

`PaperLib.Analysis.Fredholm.SemiFredholm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Fredholm/SemiFredholm.lean) · 66 public theorems · 10 definitions · 1,032 lines

Flags: 1 formalization caveat

This module develops upper and lower semi-Fredholm operators, the extended Fredholm index in `EReal`, Hilbert-space adjoint duality, and Kato's perturbation and compact-invariance theorems on `Mathlib.Analysis.Normed.Operator.Fredholm.Basic`, `TauCeti.Analysis.Fredholm.*`, and `PaperLib.Algebra.Module.AscentDescent`:

1. **Semi-Fredholm predicates and extended index** (`IsUpperSemiFredholm`, `IsLowerSemiFredholm`, `HasClosedFiniteCoker`, `nullity`, `deficiency`, `extendedIndex`).
2. **Banach criteria, composition, and Hilbert duality** (`IsUpperSemiFredholm.comp`, `HasClosedFiniteCoker.comp`, `isUpperSemiFredholm_adjoint_iff`, `extendedIndex_adjoint`).
3. **Kato perturbation stability, compact invariance, and shift witnesses** (`IsUpperSemiFredholm.exists_pos_norm_sub_lt`, `HasClosedFiniteCoker.exists_pos_norm_sub_lt`, `IsUpperSemiFredholm.add_of_isCompactOperator`, `lpDoubleShift`).

**Main declarations**

- `ContinuousLinearMap.IsUpperSemiFredholm`, `ContinuousLinearMap.IsLowerSemiFredholm`, `ContinuousLinearMap.HasClosedFiniteCoker`, `ContinuousLinearMap.nullity`, `ContinuousLinearMap.deficiency`, `ContinuousLinearMap.extendedIndex`
- `ContinuousLinearMap.isUpperSemiFredholm_adjoint_iff`, `ContinuousLinearMap.extendedIndex_adjoint`
- `ContinuousLinearMap.IsUpperSemiFredholm.exists_pos_norm_sub_lt`, `ContinuousLinearMap.HasClosedFiniteCoker.exists_pos_norm_sub_lt`, `ContinuousLinearMap.lpDoubleShift`

**Literature-linked results**

- *theorem, exact match* — Proves Kato's norm-openness, small-perturbation stability, and compact-perturbation index invariance theorems for upper and lower semi-Fredholm operators. (13 declarations; Kato 1958; Kato 1995)
- *theorem, close match* — Defines upper and lower semi-Fredholm classes, nullity, deficiency, and extended EReal index, establishes composition and Hilbert-adjoint duality, and analyzes the infinite-multiplicity unilateral shift. (53 declarations; Kato 1995; Müller 2003; Aiena 2004)

**Sources**: [Conway 1985](https://doi.org/10.1007/978-1-4757-3828-5), *A Course in Functional Analysis*; [Gohberg, Goldberg & Kaashoek 2003](https://doi.org/10.1007/978-3-0348-7980-4), *Basic Classes of Linear Operators*; [Kato 1958](https://doi.org/10.1007/bf02790238), *Perturbation theory for nullity, deficiency and other quantities of linear operators*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Müller 2003](https://doi.org/10.1007/978-3-0348-7788-6), *Spectral Theory of Linear Operators and Spectral Systems in Banach Algebras*; [Aiena 2004](https://doi.org/10.1007/1-4020-2525-4), *Fredholm and Local Spectral Theory, with Applications to Multipliers*


### Peetre Semi-Fredholm Criteria, Path Index Continuation, and Compact Operator Integrals

`PaperLib.Analysis.Fredholm.SemiFredholmPath` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Fredholm/SemiFredholmPath.lean) · 34 public theorems · 1 definitions · 638 lines

This module establishes three foundational functional-analytic tools for homotopy and continuity arguments in Fredholm theory, built on `PaperLib.Analysis.Fredholm.SemiFredholm`, `TauCeti.Analysis.Normed.Operator.Compact.Estimate`, and `Mathlib.MeasureTheory.Integral`:

1. **Peetre compact-error upper semi-Fredholm criteria**: an a priori estimate $\|x\| \le C \|T x\| + \|K x\|$ (or a two-term estimate with two compact error operators), even when verified only on a dense subset of the domain, places $T$ in $\Phi_+(E, F)$ without requiring completeness of the codomain.
2. **Continuous-family and path stability of `extendedIndex` and Fredholm upgrade**: along any continuous family of upper semi-Fredholm, closed-finite-cokernel, or lower semi-Fredholm operators, `extendedIndex` is locally constant, hence constant on preconnected parameter sets and paths. In particular, if a preconnected family or path in $\Phi_+$ (respectively $\widetilde{\Phi}_-$ or $\Phi_-$) contains a single Fredholm operator (such as the identity or an invertible operator), every operator in the family is Fredholm with the same integer index.
3. **Compactness of Bochner and interval integrals of compact operators**: because the compact operators form a closed subspace in operator norm, the Bochner integral and interval integral of a family of compact operators into a Banach space are compact.

**Main declarations**

- `ContinuousLinearMap.isUpperSemiFredholm_of_compact_estimate`, `ContinuousLinearMap.isUpperSemiFredholm_of_compact_estimate_dense`, `ContinuousLinearMap.isUpperSemiFredholm_of_two_compact_estimates`, `ContinuousLinearMap.isUpperSemiFredholm_of_two_compact_estimates_dense`
- `ContinuousLinearMap.IsUpperSemiFredholm.isFredholm_and_index_eq_of_extendedIndex_eq`, `ContinuousLinearMap.HasClosedFiniteCoker.isFredholm_and_index_eq_of_extendedIndex_eq`, `ContinuousLinearMap.IsLowerSemiFredholm.isFredholm_and_index_eq_of_extendedIndex_eq`
- `Continuous.isLocallyConstant_extendedIndex_of_isUpperSemiFredholm`, `ContinuousOn.extendedIndex_eq_of_isUpperSemiFredholm_of_isPreconnected`, `Path.extendedIndex_eq_of_isUpperSemiFredholm`, `ContinuousOn.isFredholm_and_index_eq_of_isUpperSemiFredholm_of_isPreconnected`, `Path.isFredholm_and_index_eq_of_isUpperSemiFredholm`, `ContinuousOn.isFredholm_and_index_zero_of_isUpperSemiFredholm_of_id`, `Path.isFredholm_and_index_zero_of_isUpperSemiFredholm_of_id`, `ContinuousOn.isFredholm_and_index_zero_of_isUpperSemiFredholm_of_isInvertible`, `Path.isFredholm_and_index_zero_of_isUpperSemiFredholm_of_isInvertible`
- `Continuous.isLocallyConstant_extendedIndex_of_hasClosedFiniteCoker`, `ContinuousOn.extendedIndex_eq_of_hasClosedFiniteCoker_of_isPreconnected`, `Path.extendedIndex_eq_of_hasClosedFiniteCoker`, `ContinuousOn.isFredholm_and_index_eq_of_hasClosedFiniteCoker_of_isPreconnected`, `Path.isFredholm_and_index_eq_of_hasClosedFiniteCoker`
- `Continuous.isLocallyConstant_extendedIndex_of_isLowerSemiFredholm`, `ContinuousOn.extendedIndex_eq_of_isLowerSemiFredholm_of_isPreconnected`, `Path.extendedIndex_eq_of_isLowerSemiFredholm`, `ContinuousOn.isFredholm_and_index_eq_of_isLowerSemiFredholm_of_isPreconnected`, `Path.isFredholm_and_index_eq_of_isLowerSemiFredholm`
- `MeasureTheory.isCompactOperator_integral`, `MeasureTheory.isCompactOperator_intervalIntegral_of_intervalIntegrable`, `MeasureTheory.isCompactOperator_intervalIntegral`

**Literature-linked results**

- *theorem, close match* — Establishes Peetre compact-error criteria for upper semi-Fredholmness and proves compactness of Bochner and interval integrals of compact-operator families. (8 declarations; Kato 1995; Müller 2003)
- *theorem, close match* — Proves local constancy and path invariance of the extended semi-Fredholm index, upgrading preconnected semi-Fredholm families containing a Fredholm operator to Fredholm families of constant integer index. (26 declarations; Kato 1958; Kato 1995)

**Sources**: [Gohberg, Goldberg & Kaashoek 1990](https://doi.org/10.1007/978-3-0348-7509-7), *Classes of Linear Operators Vol. I*; [Aiena 2004](https://doi.org/10.1007/1-4020-2525-4), *Fredholm and Local Spectral Theory, with Applications to Multipliers*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Müller 2003](https://doi.org/10.1007/978-3-0348-7788-6), *Spectral Theory of Linear Operators and Spectral Systems in Banach Algebras*; [Kato 1958](https://doi.org/10.1007/bf02790238), *Perturbation theory for nullity, deficiency and other quantities of linear operators*


### One-Sided Invertibility, Semi-Weyl Operators, and Separable Hilbert Tools

`PaperLib.Analysis.Fredholm.SemiWeylSpectra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Fredholm/SemiWeylSpectra.lean) · 115 public theorems · 11 definitions · 1,393 lines

This module develops one-sided invertibility (`IsLeftInvertible`, `IsRightInvertible`), semi-Fredholm (`IsSemiFredholm`) and semi-Weyl (`IsUpperSemiWeyl`, `IsLowerSemiWeyl`) operator classes, their associated spectra (`leftSpectrum`, `rightSpectrum`, `upperSemiFredholmSpectrum`, `lowerSemiFredholmSpectrum`, `upperSemiWeylSpectrum`, `lowerSemiWeylSpectrum`), unitary classification and orthogonal splitting of separable Hilbert spaces, and the Hilbert-space characterization of non-compact operators via closed infinite-dimensional subspaces on which an operator is bounded below.

**Main declarations**

- `ContinuousLinearMap.IsLeftInvertible`, `ContinuousLinearMap.IsRightInvertible`, `ContinuousLinearMap.IsSemiFredholm`, `ContinuousLinearMap.IsUpperSemiWeyl`, `ContinuousLinearMap.IsLowerSemiWeyl`
- `ContinuousLinearMap.isLeftInvertible_iff_injective_and_isClosed_range`, `ContinuousLinearMap.isRightInvertible_iff_surjective`, `ContinuousLinearMap.isInvertible_iff_isLeftInvertible_and_isRightInvertible`, `ContinuousLinearMap.isUpperSemiWeyl_iff_nullity_le_deficiency`, `ContinuousLinearMap.isLowerSemiWeyl_iff_deficiency_le_nullity`
- `ContinuousLinearMap.isLeftInvertible_adjoint_iff`, `ContinuousLinearMap.isRightInvertible_adjoint_iff`, `ContinuousLinearMap.isSemiFredholm_adjoint_iff`, `ContinuousLinearMap.isUpperSemiWeyl_adjoint_iff`, `ContinuousLinearMap.isLowerSemiWeyl_adjoint_iff`
- `ContinuousLinearMap.leftSpectrum`, `ContinuousLinearMap.rightSpectrum`, `ContinuousLinearMap.upperSemiFredholmSpectrum`, `ContinuousLinearMap.lowerSemiFredholmSpectrum`, `ContinuousLinearMap.upperSemiWeylSpectrum`, `ContinuousLinearMap.lowerSemiWeylSpectrum`
- `ContinuousLinearMap.nonempty_linearIsometryEquiv_of_toENat_rank_eq`, `ContinuousLinearMap.exists_closed_submodule_toENat_rank_eq_and_infinite_orthogonal`, `ContinuousLinearMap.exists_orthonormal_seq_pairwise_ortho_apply_of_not_isCompactOperator`, `ContinuousLinearMap.isCompactOperator_iff_isStrictlySingular`

**Literature-linked results**

- *theorem, exact match* — Defines left, right, upper/lower semi-Fredholm, and upper/lower semi-Weyl spectra and establishes their inclusion hierarchy, compact-perturbation invariance, and Hilbert-adjoint conjugate symmetry. (35 declarations; Aiena 2004; Müller 2003)
- *theorem, close match* — Develops left and right invertibility, semi-Fredholm and semi-Weyl operator classes, Hilbert-space equivalence between compactness and strict singularity, and double-shift separation witnesses. (80 declarations; Aiena 2004; Kato 1995)

**Sources**: [Conway 1985](https://doi.org/10.1007/978-1-4757-3828-5), *A Course in Functional Analysis*; [Gohberg, Goldberg & Kaashoek 2003](https://doi.org/10.1007/978-3-0348-7980-4), *Basic Classes of Linear Operators*; [Aiena 2004](https://doi.org/10.1007/1-4020-2525-4), *Fredholm and Local Spectral Theory, with Applications to Multipliers*; [Müller 2003](https://doi.org/10.1007/978-3-0348-7788-6), *Spectral Theory of Linear Operators and Spectral Systems in Banach Algebras*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*


### Single-Valued Extension Property, Transpose Duality, and Semi-Fredholm Index Bounds

`PaperLib.Analysis.Fredholm.SingleValuedExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Fredholm/SingleValuedExtension.lean) · 41 public theorems · 7 definitions · 1,483 lines

Local and global single-valued extension property (SVEP) for bounded linear operators on complex normed and Banach spaces, Banach-transpose semi-Fredholm duality, Aiena's finite-descent spectral characterizations, semi-Fredholm extended-index bounds under primal and dual SVEP, and concrete unilateral-shift witnesses on $\ell^2(\mathbb{N}; \mathbb{C})$ and $\ell^2(\mathbb{N} \times \mathbb{N}; \mathbb{C})$.

**Main declarations**

- `ContinuousLinearMap.HasSVEPAt`, `ContinuousLinearMap.HasSVEP`, `ContinuousLinearMap.svepDefectSet`
- `ContinuousLinearMap.hasSVEPAt_iff_differentiableOn`, `ContinuousLinearMap.isOpen_setOf_hasSVEPAt`, `ContinuousLinearMap.isClosed_svepDefectSet`, `ContinuousLinearMap.hasSVEPAt_of_not_accPt_spectrum`, `ContinuousLinearMap.hasSVEPAt_of_isGeneralizedDrazinInvertible`, `ContinuousLinearMap.hasSVEPAt_of_isDrazinInvertible`, `ContinuousLinearMap.svepDefectSet_subset_drazinSpectrum`, `ContinuousLinearMap.HasSVEPAt.conj`
- `ContinuousLinearMap.IsUpperSemiFredholm.precomp_iff`, `ContinuousLinearMap.HasClosedFiniteCoker.precomp_iff`, `ContinuousLinearMap.IsFredholm.precomp_iff`, `ContinuousLinearMap.extendedIndex_precomp`, `ContinuousLinearMap.IsWeyl.precomp_iff`
- `ContinuousLinearMap.HasFiniteDescent.hasSVEPAt_iff_hasFiniteAscent`, `ContinuousLinearMap.HasFiniteDescent.hasSVEPAt_tfae`
- `ContinuousLinearMap.IsUpperSemiFredholm.extendedIndex_le_zero_of_hasSVEPAt`, `ContinuousLinearMap.HasClosedFiniteCoker.extendedIndex_le_zero_of_hasSVEPAt`, `ContinuousLinearMap.IsUpperSemiFredholm.zero_le_extendedIndex_of_hasSVEPAt_precomp`, `ContinuousLinearMap.HasClosedFiniteCoker.zero_le_extendedIndex_of_hasSVEPAt_precomp`

**Literature-linked results**

- *theorem, exact match* — Formalizes the local and global single-valued extension property (SVEP) and its defect set, proves Banach-transpose semi-Fredholm duality and finite-descent characterizations, and derives extended-index sign bounds with unilateral shift witnesses. (41 declarations; Aiena 2004; Aiena 2018)

**Sources**: [Müller 2003](https://doi.org/10.1007/978-3-0348-7788-6), *Spectral Theory of Linear Operators and Spectral Systems in Banach Algebras*; [Gohberg, Goldberg & Kaashoek 1990](https://doi.org/10.1007/978-3-0348-7509-7), *Classes of Linear Operators Vol. I*; [Aiena 2004](https://doi.org/10.1007/1-4020-2525-4), *Fredholm and Local Spectral Theory, with Applications to Multipliers*; [Aiena 2018](https://doi.org/10.1007/978-3-030-02266-2), *Fredholm and Local Spectral Theory II*


### Strictly Cosingular Operators, Semi-Fredholm Transpose Duality, and Superprojective Spaces

`PaperLib.Analysis.Fredholm.StrictlyCosingular` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Fredholm/StrictlyCosingular.lean) · 24 public theorems · 4 definitions · 569 lines

This module develops strictly cosingular continuous linear operators between topological and Banach spaces, Banach-space transpose duality between upper semi-Fredholm operators and operators with closed finite-codimension range, and superprojective Banach spaces (complementing `NormedSpace.IsSubprojective` from `PaperLib.Analysis.UnconditionalBasisRigidity.Subprojective`):

1. **Strictly cosingular operators** (`ContinuousLinearMap.IsStrictlyCosingular`): continuous linear maps $T \colon E \to F$ such that no composition $q_N \circ T \colon E \to F / N$ with the quotient projection onto a closed infinite-codimension subspace $N \le F$ is surjective, together with its range-sum characterization (`ContinuousLinearMap.surjective_mkQL_comp_iff_range_sup_eq_top`, `ContinuousLinearMap.isStrictlyCosingular_iff_range_sup`), two-sided operator ideal and norm-closedness properties (`isStrictlyCosingular_zero`, `IsStrictlyCosingular.smul`, `IsStrictlyCosingular.neg`, `IsStrictlyCosingular.comp_left`, `IsStrictlyCosingular.comp_right`, `isClosed_setOf_isStrictlyCosingular`), duality with strictly singular transposes (`isStrictlyCosingular_of_isStrictlySingular_precomp`), inclusion of compact operators (`isStrictlyCosingular_of_isCompactOperator`), and non-vacuity witnesses on $\ell^1(\mathbb{N}, \mathbb{K})$ and $C([0, 1], \mathbb{K})$.
2. **Banach-space semi-Fredholm transpose duality** (`ContinuousLinearMap.precomp`): for bounded operators $T \colon E \to F$ between real or complex Banach spaces, explicit kernel and cokernel identifications for the transpose $T' \colon F^* \to E^*$ (`ContinuousLinearMap.kerPrecompEquivStrongDualQuotientRange`, `ContinuousLinearMap.cokerPrecompEquivStrongDualKer`), the closed-range annihilator identity `ContinuousLinearMap.range_precomp_eq_orthogonalBilin_ker`, and the dual equivalences `ContinuousLinearMap.isUpperSemiFredholm_precomp_iff` ($T' \in \Phi_+(F^*, E^*) \iff T \in \widetilde{\Phi}_-(E, F)$) and `ContinuousLinearMap.hasClosedFiniteCoker_precomp_iff` ($T' \in \widetilde{\Phi}_-(F^*, E^*) \iff T \in \Phi_+(E, F)$).
3. **Superprojective Banach spaces** (`NormedSpace.IsSuperprojective`): Banach spaces in which every closed infinite-codimension subspace is contained in a further closed infinite-codimension complemented subspace, together with the complemented-quotient splitting helper `Submodule.ClosedComplemented.exists_quotientEquiv` and Hilbert-space witnesses (`InnerProductSpace.isSuperprojective`, `NormedSpace.isSuperprojective_lp_two`).

**Main declarations**

- `ContinuousLinearMap.IsStrictlyCosingular`, `ContinuousLinearMap.isStrictlyCosingular_def`, `ContinuousLinearMap.isStrictlyCosingular_iff`, `ContinuousLinearMap.surjective_mkQL_comp_iff_range_sup_eq_top`, `ContinuousLinearMap.isStrictlyCosingular_iff_range_sup`
- `ContinuousLinearMap.isStrictlyCosingular_zero`, `ContinuousLinearMap.IsStrictlyCosingular.smul`, `ContinuousLinearMap.IsStrictlyCosingular.neg`, `ContinuousLinearMap.IsStrictlyCosingular.comp_left`, `ContinuousLinearMap.IsStrictlyCosingular.comp_right`, `ContinuousLinearMap.isClosed_setOf_isStrictlyCosingular`, `ContinuousLinearMap.isStrictlyCosingular_of_isStrictlySingular_precomp`, `ContinuousLinearMap.isStrictlyCosingular_of_isCompactOperator`, `ContinuousLinearMap.not_isStrictlyCosingular_id_lp_one`, `ContinuousLinearMap.not_isStrictlySingular_id_lp_one`, `ContinuousLinearMap.not_isStrictlySingular_id_continuousMap_Icc`
- `ContinuousLinearMap.range_precomp_eq_orthogonalBilin_ker`, `ContinuousLinearMap.isUpperSemiFredholm_precomp_iff`, `ContinuousLinearMap.hasClosedFiniteCoker_precomp_iff`
- `NormedSpace.IsSuperprojective`, `NormedSpace.isSuperprojective_def`, `NormedSpace.isSuperprojective_iff`, `Submodule.ClosedComplemented.exists_quotientEquiv`, `InnerProductSpace.isSuperprojective`, `NormedSpace.isSuperprojective_lp_two`

**Literature-linked results**

- *theorem, close match* — Formalizes strictly cosingular operators, norm closedness and operator-ideal properties, dual strict-singularity relations, Banach-transpose semi-Fredholm equivalences, and superprojectivity of Hilbert spaces. (24 declarations; Vladimirskii 1967; Bombal & Porras 1989; Kato 1995)

**Sources**: [Lindenstrauss & Tzafriri 1977](https://doi.org/10.1007/978-3-642-66557-8), *Classical Banach Spaces I*; [Aiena 2004](https://doi.org/10.1007/1-4020-2525-4), *Fredholm and Local Spectral Theory, with Applications to Multipliers*; [Vladimirskii 1967](https://doi.org/10.15388/lmj.1967.19980), *On strictly cosingular operators*; [Bombal & Porras 1989](https://doi.org/10.1002/mana.19891430125), *Strictly Singular and Strictly Cosingular Operators on C(K, E)*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*


### The Gohberg--Krein Continuous-Symbol Toeplitz Index and Spectral Theorem

`PaperLib.Analysis.Fredholm.ToeplitzIndex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Fredholm/ToeplitzIndex.lean) · 51 public theorems · 3 definitions · 911 lines

Flags: 1 formalization caveat

On the boundary Hardy Hilbert space `TauCeti.HardySpace` ($H^2(\mathbb{T}) \subseteq L^2(\mathbb{T})$) of the unit circle `UnitAddCircle` ($\mathbb{T} = \mathbb{R}/\mathbb{Z}$), each continuous symbol $a \in C(\mathbb{T}, \mathbb{C})$ induces a bounded Toeplitz operator `TauCeti.continuousToeplitz a` by compressing multiplication by `a` to $H^2(\mathbb{T})$.

**Main declarations**

- `TauCeti.continuousToeplitz`, `TauCeti.norm_continuousToeplitz`, `TauCeti.continuousToeplitz_injective`: continuous-symbol Toeplitz operator map `C(UnitAddCircle, ℂ) →L[ℂ] HardySpace →L[ℂ] HardySpace` and its isometric and `⋆`-linear laws.
- `TauCeti.circleWindingNumber`, `TauCeti.circleWindingNumber_eq_iff`, `TauCeti.exists_continuousMap_exp_eq_of_forall_ne_zero`, `TauCeti.circleWindingNumber_eq_of_norm_sub_lt_sInf`, `TauCeti.isLocallyConstant_circleWindingNumber`: integer winding number of nowhere-vanishing continuous circle symbols, logarithmic factorization, multiplicative/homotopy laws, and local constancy on `(C(UnitAddCircle, ℂ))ˣ`.
- `TauCeti.isCompactOperator_toeplitz_iff`, `TauCeti.isCompactOperator_continuousToeplitz_comp_sub`, `TauCeti.toeplitzCalkinStarAlgHom`, `TauCeti.isometry_toeplitzCalkinStarAlgHom`, `TauCeti.essentialNorm_continuousToeplitz`: Calkin symbol `⋆`-monomorphism and norm equalities.
- `TauCeti.isFredholm_continuousToeplitz_iff`, `TauCeti.essentialSpectrum_continuousToeplitz`, `TauCeti.index_continuousToeplitz`: Fredholm criterion, essential spectrum `Set.range a`, and Gohberg--Krein index formula `(continuousToeplitz a).index = -circleWindingNumber a`.
- `TauCeti.isUnit_continuousToeplitz_tfae`, `TauCeti.spectrum_continuousToeplitz`, `TauCeti.browderSpectrum_continuousToeplitz`, `TauCeti.weylSpectrum_continuousToeplitz`: four-way invertibility characterization and full spectral decomposition.
- `TauCeti.exists_continuousToeplitz_fredholm_index_neg_one`, `TauCeti.exists_continuousToeplitz_invertible_nonconstant`, `TauCeti.exists_continuousToeplitz_not_isFredholm`: concrete non-vacuity witnesses on `C(UnitAddCircle, ℂ)` and `HardySpace`.

**Literature-linked results**

- *theorem, close match* — Constructs the continuous circle winding number via continuous logarithmic lifts and proves multiplicativity, homotopy stability, and local constancy. (14 declarations; Douglas 1998; Böttcher & Silbermann 1990)
- *theorem, exact match* — Establishes the isometric Toeplitz Calkin star-homomorphism and proves the Gohberg-Krein Fredholm criterion, opposite-winding index formula, Coburn invertibility equivalence, and essential, Weyl, and Browder spectral characterizations. (37 declarations; Douglas 1998; Böttcher & Silbermann 1990; Coburn 1966)

**Sources**: [Conway 1985](https://doi.org/10.1007/978-1-4757-3828-5), *A Course in Functional Analysis*; [Gohberg, Goldberg & Kaashoek 2003](https://doi.org/10.1007/978-3-0348-7980-4), *Basic Classes of Linear Operators*; [Douglas 1998](https://doi.org/10.1007/978-1-4612-1656-8), *Banach Algebra Techniques in Operator Theory*; [Böttcher & Silbermann 1990](https://doi.org/10.1007/978-3-662-02652-6), *Analysis of Toeplitz Operators*; [Coburn 1966](https://doi.org/10.1307/mmj/1031732778), *Weyl's theorem for nonnormal operators*


### Bottcher's K-Splitting Theorem and Singular Value Convergence for Block Toeplitz Sections

`PaperLib.Analysis.Fredholm.ToeplitzSplitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Fredholm/ToeplitzSplitting.lean) · 16 public theorems · 5 definitions · 1,223 lines

On `PaperLib.BlockToeplitz.VecHardySpace (EuclideanSpace ℂ (Fin n))`, this module proves **Bottcher's K-splitting theorem** and singular-value convergence for finite block Toeplitz sections `blockFiniteSection A m`:

1. **Splitting operator** (`PaperLib.BlockToeplitz.splittingNullity`, `PaperLib.BlockToeplitz.blockSplittingOp`): direct sum `T_A ⊕ T_{\widetilde{A}}` on `H_n ⊕₂ H_n` with nullity `K = finrank ℂ (ker T_A) + finrank ℂ (ker T_{\widetilde{A}})`, vanishing lower singular values for `r < K`, and strictly positive lower singular values `μ_r > 0` for `r ≥ K` when `∀ t, (A t).det ≠ 0`.
2. **Asymptotic upper bound** (`PaperLib.BlockToeplitz.eventually_lowerSingularValue_blockFiniteSection_le`): two-boundary embedding `Φ_m(u, v) = ι_m^*(P_m u + W_m v)` gives `lim sup_{m → ∞} μ_r(H_m) ≤ μ_r(T_A ⊕ T_{\widetilde{A}})`.
3. **Asymptotic lower bound and K-splitting convergence** (`PaperLib.BlockToeplitz.eventually_le_lowerSingularValue_blockFiniteSection`, `PaperLib.BlockToeplitz.tendsto_lowerSingularValue_blockFiniteSection`, `PaperLib.BlockToeplitz.tendsto_singularValues_rev_blockFiniteSection`, `PaperLib.BlockToeplitz.k_splitting_blockFiniteSection`, `PaperLib.BlockToeplitz.tendsto_norm_apply_rightSingularBasis_of_lt_splittingNullity`): using the Widom--Silbermann product identity, compact semicommutator finite-rank cutoff, and a cosine--sine diagonal partition of unity with vanishing commutator `‖[H_m, D_m]‖ → 0`, the lower singular values of `H_m` converge to `μ_r`, giving exact `K`-splitting of the ascending singular-value spectrum and vanishing norm `‖H_m v_m‖ → 0` of the right singular zero modes.

**Main declarations**

- `PaperLib.BlockToeplitz.splittingNullity`, `PaperLib.BlockToeplitz.blockSplittingOp`, `PaperLib.BlockToeplitz.lowerSingularValue_blockSplittingOp_eq_zero`, `PaperLib.BlockToeplitz.lowerSingularValue_blockSplittingOp_pos`, `PaperLib.BlockToeplitz.eventually_lowerSingularValue_blockFiniteSection_le`, `PaperLib.BlockToeplitz.eventually_le_lowerSingularValue_blockFiniteSection`, `PaperLib.BlockToeplitz.tendsto_lowerSingularValue_blockFiniteSection`, `PaperLib.BlockToeplitz.tendsto_singularValues_rev_blockFiniteSection`, `PaperLib.BlockToeplitz.k_splitting_blockFiniteSection`, `PaperLib.BlockToeplitz.tendsto_norm_apply_rightSingularBasis_of_lt_splittingNullity`.

**Literature-linked results**

- *theorem, exact match* — Proves Böttcher's K-splitting theorem and lower singular-value convergence for finite block Toeplitz sections via the direct-sum splitting operator of a continuous matrix symbol and its reflection. (16 declarations; Böttcher & Silbermann 1999; Parter 1986; Tilli 1998; Serra-Capizzano & Tilli 1999)

**Sources**: [Böttcher & Silbermann 1990](https://doi.org/10.1007/978-3-662-02652-6), *Analysis of Toeplitz Operators*; [Douglas 1998](https://doi.org/10.1007/978-1-4612-1656-8), *Banach Algebra Techniques in Operator Theory*; [Böttcher & Silbermann 1999](https://doi.org/10.1007/978-1-4612-1426-7), *Introduction to Large Truncated Toeplitz Matrices*; [Parter 1986](https://doi.org/10.1016/0024-3795(86)90280-6), *On the distribution of the singular values of Toeplitz matrices*; [Tilli 1998](https://doi.org/10.1016/s0024-3795(97)00308-x), *Singular values and eigenvalues of non-Hermitian block Toeplitz matrices*; [Serra-Capizzano & Tilli 1999](https://doi.org/10.1016/s0377-0427(99)00104-1), *Extreme singular values and eigenvalues of non-Hermitian block Toeplitz matrices*


