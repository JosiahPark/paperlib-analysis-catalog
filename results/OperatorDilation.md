# Operator Dilation

Area `PaperLib.Analysis.OperatorDilation` of DeepMind's PaperLib: 35 modules, 1,128 public theorems, 310 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AglerDecomposition` | 26 | Analytic Polyhedra, Agler Operators, and Finite-Set Agler Decomposition |
| `AglerMcCarthy` | 11 | One-Variable Agler–McCarthy Theorem and Matrix-Supremum Corollary |
| `AndoDilation` | 14 | Ando's Commuting Dilation Theorem and Bidisc Inequality |
| `BrehmerDilation` | 54 | Brehmer positivity and $*$-regular isometric dilations |
| `CanonicalDecomposition` | 81 | Canonical Contraction Decomposition, Power Partial Isometries, and Wold Decomposition |
| `CharacteristicFunction` | 54 | Characteristic Functions of Hilbert-Space Contractions |
| `CommutantLifting` | 5 | The Sz.-Nagy–Foias Commutant Lifting Theorem |
| `CommutingExtension` | 31 | Multivariate Polynomial Evaluation, Joint Spectrum, and Commuting Extensions |
| `CompletionTensor` | 23 | Completed Hilbert Tensor Products of Bounded Operators and Isometries |
| `ConcaveOperator` | 82 | Concave, $m$-Isometric, and Expansive Operators with Single-Operator Dilations |
| `CovarianceOperator` | 23 | Weak Measurability and Trace-Class Covariance Operators |
| `DefectOperator` | 62 | Defect Operators, Tail Defect Series, and Beurling Decomposition |
| `HardyMultidisk` | 67 | Vector-Valued Hardy Spaces over Arbitrary Multidisks |
| `HardyMultiplier` | 49 | Multipliers, Inner Functions, Beurling Quotient Modules, and Variable Splitting |
| `HerglotzNaimark` | 16 | Sarason's Lemma, Naimark's Herglotz Theorem, and Sz.-Nagy Unitary Dilation |
| `MixedUnitaryDilation` | 2 | Simultaneous Commuting Unitary Dilation of Two Contractions and an Isometry |
| `MonotoneLimit` | 30 | Monotone SOT limits, positive square roots, and block-compression identities |
| `NaimarkDilation` | 10 | Naimark's Dilation Theorem and Uniqueness of Minimal Dilations |
| `OperatorKernel` | 29 | Operator-Valued Kernels, Non-Commutative Radon–Nikodym Derivatives, and Scalarization |
| `OperatorMeasure` | 124 | Positive Operator-Valued and Semispectral Measures |
| `Parrott` | 21 | Parrott's Lemma and Continuity of One-Dimensional Projection Extensions |
| `PolydiscModel` | 59 | Polydisc Agler Decompositions and Lurking-Isometry Colligation Realizations |
| `ProductOperatorMeasure` | 8 | Product Positive Operator-Valued Measures |
| `ProductProjectionMeasure` | 12 | Product Projection-Valued Measures and Bipartite Naimark Dilations |
| `QIsometry` | 30 | Q-Isometries and the Douglas–Vigier Existence Theorem |
| `RationalInner` | 6 | Knese's Sum-of-Squares Theorem and Finite-Dimensional Realization for Rational Inner Functions |
| `RhoDilation` | 15 | Unitary $\rho$-Dilations and Class $\mathcal{C}_\rho$ |
| `RowContraction` | 46 | Row Contractions, Row Isometries, and the Frazho–Bunce–Popescu Dilation Theorem |
| `SchafferLift` | 29 | Isometric Lifts, Schäffer's Minimal Isometric Lift, and Parrott's Completion Theorem |
| `SchurAglerRealization` | 14 | Schur--Agler Realization, Bidisc Ando Theorem, and Hilbert-Space Weak Compactness |
| `SkewCommutingExtension` | 10 | Skew-Commuting Unitary Extensions and Coextensions |
| `VonNeumannInequality` | 23 | Matrix Norm on `C(X, ℂ)`, Matrix-Valued von Neumann Inequality, and Disk Polynomial Algebra |
| `VonNeumannInequalityExt` | 5 | Single-Variable Von Neumann's Inequality and Holomorphic-Calculus Adjoints |
| `WeightedShift` | 38 | Unilateral Operator-Weighted Shifts and Buchała's Polynomial Realization |
| `WotMontel` | 19 | WOT-Holomorphy Criterion and WOT-Montel Compactness for Operator-Valued Holomorphic Maps |

### Analytic Polyhedra, Agler Operators, and Finite-Set Agler Decomposition

`PaperLib.Analysis.OperatorDilation.AglerDecomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorDilation/AglerDecomposition.lean) · 26 public theorems · 9 definitions · 768 lines

Defines analytic polyhedra `aglerPolyhedron U γ = {z ∈ U | ∀ j : Fin m, ‖γ j z‖ < 1}`, Agler operators `IsAglerOperator`, generic finite-dimensional Agler operators `IsGenericAglerOp`, the Agler–$\Gamma$ and generic matrix supremum seminorms (`aglerGammaNorm`, `aglerGenericNorm`), and the finite-set Agler kernel decomposition (`exists_posSemidef_agler_decomposition`) via Hahn–Banach proper-cone separation and Stein telescoping:

1. **Setup**: `polydisc`, `aglerPolyhedron`, `IsAglerOperator`, `diagOp`, `IsGenericAglerOp`, `aglerGammaNorm`, `aglerGenericNorm`, and `aglerGenericNorm_le_aglerGammaNorm`.
2. **Finite-set Agler decomposition**: Hahn–Banach proper-cone separation on Hermitian matrices with Stein telescoping (`exists_posSemidef_agler_decomposition_matrix`, `exists_posSemidef_agler_decomposition`).

**Main declarations**

- `OperatorDilation.polydisc`, `OperatorDilation.aglerPolyhedron`
- `OperatorDilation.IsAglerOperator`, `OperatorDilation.diagOp`, `OperatorDilation.IsGenericAglerOp`
- `OperatorDilation.aglerGammaNorm`, `OperatorDilation.aglerGenericNorm`, `OperatorDilation.aglerGenericNorm_le_aglerGammaNorm`
- `OperatorDilation.exists_posSemidef_agler_decomposition_matrix`, `OperatorDilation.exists_posSemidef_agler_decomposition`

**Literature-linked results**

- *theorem, close match* — Finite-set positive-semidefinite Agler kernel decomposition via Hahn-Banach proper-cone separation and Stein telescoping. (26 declarations; Ball & Trent 1998; Agler & McCarthy 2014)

**Sources**: [Agler & McCarthy 2002](https://doi.org/10.1090/gsm/044), *Pick Interpolation and Hilbert Function Spaces*; [Agler, McCarthy & Young 2020](https://doi.org/10.1017/9781108751292), *Operator Analysis*; [Ball & Trent 1998](https://doi.org/10.1006/jfan.1998.3278), *Unitary Colligations, Reproducing Kernel Hilbert Spaces, and Nevanlinna–Pick Interpolation in Several Variables*; [Agler & McCarthy 2014](https://doi.org/10.4153/cjm-2014-024-1), *Global Holomorphic Functions in Several Noncommuting Variables*


### One-Variable Agler–McCarthy Theorem and Matrix-Supremum Corollary

`PaperLib.Analysis.OperatorDilation.AglerMcCarthy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorDilation/AglerMcCarthy.lean) · 11 public theorems · 18 definitions · 1,478 lines

Formalizes the one-variable (`d = 1`) Agler–McCarthy realization theorem (`[am2015]`) on analytic polyhedra `aglerPolyhedron U γ = {z ∈ U | ∀ j : Fin m, ‖γ j z‖ < 1}` (`0 < m`) and its matrix-supremum corollary (`aglerGammaNorm_le_of_generic`):

1. **Colligation transfer function**: unitary colligation realization of scalar and Hilbert-space transfer functions via `opMonomial`, Cauchy coefficient bounds on polydiscs, and radial limit `r → 1⁻` for `IsAglerOperator`s.
2. **Polydisc compactness & main theorems**: `polydiscSeries`, `differentiableOn_polydiscSeries`, `aglerMcCarthy_exists_polydisc_extension`, `aglerGammaNorm_le_of_generic`, `aglerGammaNorm_eq_aglerGenericNorm`, and `[Nontrivial]` witnesses.

**Main declarations**

- `OperatorDilation.opMonomial`, `OperatorDilation.polydiscSeries`, `OperatorDilation.differentiableOn_polydiscSeries`
- `OperatorDilation.aglerMcCarthy_exists_polydisc_extension`
- `OperatorDilation.aglerGammaNorm_le_of_generic`, `OperatorDilation.aglerGammaNorm_eq_aglerGenericNorm`

**Literature-linked results**

- *theorem, close match* — One-variable Agler-McCarthy polydisc extension theorem via unitary colligations and matrix-supremum reduction. (11 declarations; Agler & McCarthy 2014; Ball & Trent 1998)

**Sources**: [Agler & McCarthy 2002](https://doi.org/10.1090/gsm/044), *Pick Interpolation and Hilbert Function Spaces*; [Agler, McCarthy & Young 2020](https://doi.org/10.1017/9781108751292), *Operator Analysis*; [Agler & McCarthy 2014](https://doi.org/10.4153/cjm-2014-024-1), *Global Holomorphic Functions in Several Noncommuting Variables*; [Ball & Trent 1998](https://doi.org/10.1006/jfan.1998.3278), *Unitary Colligations, Reproducing Kernel Hilbert Spaces, and Nevanlinna–Pick Interpolation in Several Variables*


### Ando's Commuting Dilation Theorem and Bidisc Inequality

`PaperLib.Analysis.OperatorDilation.AndoDilation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorDilation/AndoDilation.lean) · 14 public theorems · 21 definitions · 1,318 lines

This module proves Ando's 1963 commuting unitary dilation theorem for pairs of commuting contractions on an arbitrary complex Hilbert space `H : Type u`, together with Ando's bidisc polynomial and double power series inequalities via Gelfand duality.

**Main declarations**

- `OperatorDilation.exists_commuting_unitary_extension`: simultaneous commuting unitary extension of two commuting isometries.
- `OperatorDilation.ando_isometric_dilation`: Ando's commuting isometric dilation theorem.
- `OperatorDilation.ando_unitary_dilation`: Ando's commuting unitary dilation theorem.
- `OperatorDilation.evalPair`: polynomial evaluation for a pair of bounded operators.
- `OperatorDilation.unitary_mvPolynomial_norm_le`: bidisc bound for commuting unitaries via Gelfand duality.
- `OperatorDilation.ando_mvPolynomial_norm_le`, `OperatorDilation.ando_mvPolynomial_enorm_le`: Ando's bidisc polynomial inequality for commuting contractions.
- `OperatorDilation.ando_doublePowerSeries_norm_le`: Ando's double power series inequality for commuting contractions.
- `OperatorDilation.exists_commuting_unitary_extension_witness`, `OperatorDilation.ando_mvPolynomial_witness`: concrete `EuclideanSpace ℂ (Fin 2)` witnesses.

**Literature-linked results**

- *theorem, close match* — Ando's simultaneous commuting isometric and unitary dilation theorem for pairs of contractions and the bidisc inequality. (14 declarations; Parrott 1970; Das & Sarkar 2016)

**Sources**: [Sz.-Nagy, Foias, Bercovici & Kérchy 2010](https://doi.org/10.1007/978-1-4419-6094-8), *Harmonic Analysis of Operators on Hilbert Space*; [Paulsen 2003](https://doi.org/10.1017/cbo9780511546631), *Completely Bounded Maps and Operator Algebras*; [Parrott 1970](https://doi.org/10.2140/pjm.1970.34.481), *Unitary dilations for commuting contractions*; [Das & Sarkar 2016](https://doi.org/10.1016/j.jfa.2016.08.008), *Ando dilations, von Neumann inequality, and distinguished varieties*


### Brehmer positivity and $*$-regular isometric dilations

`PaperLib.Analysis.OperatorDilation.BrehmerDilation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorDilation/BrehmerDilation.lean) · 54 public theorems · 15 definitions · 1,469 lines

This module develops the multivariable dilation theory of commuting contraction families `T : ι → H →L[𝕜] H` on a Hilbert space `H` over an arbitrary `RCLike 𝕜` and arbitrary index set `ι`:

1. **Commuting contractions, monomials, and Brehmer positivity**: `IsCommutingContraction`, `IsDoublyCommuting`, `IsPure`, `monomialOp`, `subsetOp`, `brehmerDefect`, `IsBrehmerPositive`, the recursion `brehmerDefect_insert`, and Brehmer positivity of doubly commuting contractions.
2. **Isometric, $*$-regular, and minimal dilations**: `IsIsometricDilation`, `IsStarRegularDilation`, `IsMinimalDilation`, `IsMinimalIsometricDilation`, `IsMinimalStarRegularDilation`, `IsMinimalDoublyCommutingDilation`, and automatic co-extension (`IsMinimalIsometricDilation.adjoint_apply_embed`).
3. **Sz.-Nagy–Brehmer–Halperin–Solel dilation theorem**: equivalence of Brehmer positivity, existence of a minimal $*$-regular isometric dilation, and existence of a minimal doubly commuting isometric dilation (`brehmer_dilation_tfae`), constructed directly from the positive-definite Sz.-Nagy–Brehmer Toeplitz kernel (`brehmerKernel`) via a finite-box Möbius identity; equivalence of $*$-regularity and double commutativity for minimal dilations; uniqueness up to unitary equivalence fixing `H` (`existsUnique_unitary_between_minimalStarRegularDilations`); and preservation of purity (`isPure_minimalDoublyCommutingDilation_iff`).

**Main declarations**

- `OperatorDilation.IsCommutingContraction`, `OperatorDilation.IsDoublyCommuting`, `OperatorDilation.IsPure`, `OperatorDilation.monomialOp`, `OperatorDilation.subsetOp`, `OperatorDilation.brehmerDefect`, `OperatorDilation.IsBrehmerPositive`.
- `OperatorDilation.IsIsometricDilation`, `OperatorDilation.IsStarRegularDilation`, `OperatorDilation.IsMinimalDilation`, `OperatorDilation.IsMinimalIsometricDilation`, `OperatorDilation.IsMinimalStarRegularDilation`, `OperatorDilation.IsMinimalDoublyCommutingDilation`.
- `OperatorDilation.IsMinimalIsometricDilation.adjoint_apply_embed`, `OperatorDilation.IsMinimalIsometricDilation.monomialOp_adjoint_apply_embed`.
- `OperatorDilation.brehmerKernel`, `OperatorDilation.isMinimalStarRegularDilation_iff_isMinimalDoublyCommutingDilation`, `OperatorDilation.exists_isMinimalStarRegularDilation_of_isBrehmerPositive`, `OperatorDilation.isBrehmerPositive_of_isMinimalStarRegularDilation`, `OperatorDilation.brehmer_dilation_tfae`, `OperatorDilation.existsUnique_unitary_between_minimalStarRegularDilations`, `OperatorDilation.isPure_minimalDoublyCommutingDilation_iff`.

**Literature-linked results**

- *theorem, close match* — Brehmer dilation theorem characterizing *-regular and doubly commuting isometric dilations via Brehmer positivity. (54 declarations; Popescu 1989; Sarkar 2013)

**Sources**: [Sz.-Nagy, Foias, Bercovici & Kérchy 2010](https://doi.org/10.1007/978-1-4419-6094-8), *Harmonic Analysis of Operators on Hilbert Space*; [Conway 1999](https://doi.org/10.1090/gsm/021), *A Course in Operator Theory*; [Popescu 1989](https://doi.org/10.1090/s0002-9947-1989-0972704-3), *Isometric dilations for infinite sequences of noncommuting operators*; [Sarkar 2013](https://doi.org/10.1016/j.laa.2013.12.011), *Wold decomposition for doubly commuting isometries*


### Canonical Contraction Decomposition, Power Partial Isometries, and Wold Decomposition

`PaperLib.Analysis.OperatorDilation.CanonicalDecomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorDilation/CanonicalDecomposition.lean) · 81 public theorems · 7 definitions · 1,392 lines

Flags: 1 formalization caveat

This module develops the single-operator structure theory of contractions, power partial isometries, isometries, and unilateral shifts on a Hilbert space `H` over `RCLike 𝕜`:

1. `signedPow` and `defectOp = (1 - T† ∘L T).posSqrt`, with isometric-vector criteria.
2. `IsCompletelyNonUnitary`, unitary/adjoint invariance, reducing restrictions, and purity.
3. Sz.-Nagy–Foias canonical subspaces `canonicalUnitarySubspace` and `canonicalCnuSubspace`, norm/defect/range formulas, reducing orthogonal decomposition, uniqueness, and reducing subspace restriction formulas.
4. `IsPowerPartialIsometry`, contractivity, range projections, and canonical subspace formulas.
5. `IsWoldShift`, uniqueness `W = ker V†`, telescoping defects, Wold decomposition, and the five-way unilateral-shift equivalence (including `InnerProductSpace.lpRightShift`).

**Main declarations**

- `ContinuousLinearMap.signedPow`, `ContinuousLinearMap.defectOp`, `ContinuousLinearMap.ker_defectOp_eq_ker_one_sub`, `ContinuousLinearMap.norm_apply_eq_norm_iff_one_sub_adjoint_comp_self_apply_eq_zero`, `ContinuousLinearMap.norm_apply_eq_norm_iff_defectOp_apply_eq_zero`.
- `ContinuousLinearMap.mem_unitary_restrict_of_isReducing`, `ContinuousLinearMap.IsCompletelyNonUnitary`, `ContinuousLinearMap.IsCompletelyNonUnitary.conj`, `ContinuousLinearMap.isCompletelyNonUnitary_adjoint_iff`, `ContinuousLinearMap.IsCompletelyNonUnitary.restrict`, `ContinuousLinearMap.IsCompletelyNonUnitary.of_tendsto_adjoint_pow`, `ContinuousLinearMap.IsCompletelyNonUnitary.of_opNorm_lt_one`, `ContinuousLinearMap.not_isCompletelyNonUnitary_of_mem_unitary`.
- `ContinuousLinearMap.canonicalUnitarySubspace`, `ContinuousLinearMap.canonicalCnuSubspace`, `ContinuousLinearMap.canonicalCnuSubspace_eq_topologicalClosure_iSup`, `ContinuousLinearMap.mem_canonicalUnitarySubspace_iff_norm`, `ContinuousLinearMap.mem_canonicalUnitarySubspace_iff_signedPow`, `ContinuousLinearMap.canonicalUnitarySubspace_eq_iInf_ker_defectOp`, `ContinuousLinearMap.canonicalUnitarySubspace_isReducing`, `ContinuousLinearMap.canonicalCnuSubspace_isReducing`, `ContinuousLinearMap.mem_unitary_restrict_canonicalUnitarySubspace`, `ContinuousLinearMap.isCompletelyNonUnitary_restrict_canonicalCnuSubspace`, `ContinuousLinearMap.isHilbertSum_canonicalDecomposition`, `ContinuousLinearMap.canonicalUnitarySubspace_sup_canonicalCnuSubspace`, `ContinuousLinearMap.isCompletelyNonUnitary_iff_canonicalUnitarySubspace_eq_bot`, `ContinuousLinearMap.mem_unitary_iff_canonicalUnitarySubspace_eq_top`, `ContinuousLinearMap.canonicalDecomposition_unique`, `ContinuousLinearMap.map_canonicalUnitarySubspace_restrict`, `ContinuousLinearMap.map_canonicalUnitarySubspace_restrict_eq_iInf`, `ContinuousLinearMap.map_canonicalCnuSubspace_restrict`, `ContinuousLinearMap.map_canonicalCnuSubspace_restrict_eq_topologicalClosure`.
- `ContinuousLinearMap.IsPowerPartialIsometry`, `ContinuousLinearMap.IsPowerPartialIsometry.opNorm_le_one`, `ContinuousLinearMap.IsPowerPartialIsometry.adjoint_pow_comp_pow_eq_starProjection`, `ContinuousLinearMap.IsPowerPartialIsometry.pow_comp_adjoint_pow_eq_starProjection`, `ContinuousLinearMap.IsPowerPartialIsometry.canonicalUnitarySubspace_eq`, `ContinuousLinearMap.IsPowerPartialIsometry.canonicalCnuSubspace_eq`.
- `ContinuousLinearMap.IsWoldShift`, `ContinuousLinearMap.IsWoldShift.wandering_eq_ker_adjoint`, `ContinuousLinearMap.isometry_one_sub_pow_comp_adjoint_pow_eq_sum`, `ContinuousLinearMap.orthogonalFamily_map_pow_ker_adjoint`, `ContinuousLinearMap.range_one_sub_pow_comp_adjoint_pow_of_isometry`, `ContinuousLinearMap.canonicalUnitarySubspace_of_isometry`, `ContinuousLinearMap.canonicalCnuSubspace_of_isometry_eq_range`, `ContinuousLinearMap.canonicalCnuSubspace_of_isometry`, `ContinuousLinearMap.isWoldShift_restrict_canonicalCnuSubspace_of_isometry`, `ContinuousLinearMap.isWoldShift_iff_isometry_and_isCompletelyNonUnitary`, `ContinuousLinearMap.isWoldShift_iff_isometry_and_iInf_range_eq_bot`, `ContinuousLinearMap.isWoldShift_iff_isometry_and_tendsto_adjoint_pow`, `ContinuousLinearMap.isWoldShift_iff_exists_unitary_lpRightShift`, `ContinuousLinearMap.isWoldShift_lpRightShift`.

**Literature-linked results**

- *theorem, close match* — Sz.-Nagy-Foias canonical contraction decomposition, Wold orthogonal shift decomposition, and power-partial-isometry structure. (81 declarations; Muhly & Solel 1999; Shimorin 2001)

**Sources**: [Sz.-Nagy, Foias, Bercovici & Kérchy 2010](https://doi.org/10.1007/978-1-4419-6094-8), *Harmonic Analysis of Operators on Hilbert Space*; [Nikolski 1986](https://doi.org/10.1007/978-3-642-70151-1), *Treatise on the Shift Operator*; [Muhly & Solel 1999](https://doi.org/10.4153/cjm-1999-037-8), *Tensor Algebras, Induced Representations, and the Wold Decomposition*; [Shimorin 2001](https://doi.org/10.1515/crll.2001.013), *Wold-type decompositions and wandering subspaces for operators close to isometries*


### Characteristic Functions of Hilbert-Space Contractions

`PaperLib.Analysis.OperatorDilation.CharacteristicFunction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorDilation/CharacteristicFunction.lean) · 54 public theorems · 8 definitions · 1,353 lines

Flags: 3 formalization caveats

This module develops single-operator Sz.-Nagy–Foias characteristic function theory on Hilbert spaces, together with pure contractivity, unitary operators between distinct Hilbert spaces, the extended inverse operator norm, and the infimal disk sequence `deltaSeq`:

1. **Pure contractivity, two-space unitaries, `invOpNorm`, and `deltaSeq`**: `ContinuousLinearMap.IsPurelyContractive`, `ContinuousLinearMap.IsUnitaryOp`, `ContinuousLinearMap.invOpNorm` (returning `⊤` for non-invertible operators), and `ContinuousLinearMap.deltaSeq`.
2. **Single-contraction defect operator and defect space**: `T.contractionDefect = (1 - T† ∘L T).posSqrt` and `T.contractionDefectSpace = T.contractionDefect.range.topologicalClosure`, intertwining `T ∘L D_T = D_{T†} ∘L T`, invariance `T(𝒟_T) ⊆ 𝒟_{T†}`, and nontriviality for non-unitary invertible contractions.
3. **Sz.-Nagy–Foias characteristic function**: `ContinuousLinearMap.characteristicFunRaw` and `ContinuousLinearMap.characteristicFun` on `OnePoint ℂ`, fundamental metric identities, pure contractivity on `openUnitDisk`, unitarity on `unitCircleSet \ E`, holomorphicity on `(E : Set (OnePoint ℂ))ᶜ`, and the negative-power lower bound `(deltaSeq T.characteristicFun n)⁻¹ ≤ 2 * ‖(Ring.inverse T) ^ n‖ₑ + 1`.
4. **Benchmark witness**: for scalar contractions `T = r • 1` (`0 < r < 1`) on `ℂ`, the characteristic function coincides with the Blaschke factor `z ↦ (z - r) / (1 - r * z)`.

**Main declarations**

- `ContinuousLinearMap.IsPurelyContractive`, `ContinuousLinearMap.IsUnitaryOp`, `ContinuousLinearMap.invOpNorm`, `ContinuousLinearMap.deltaSeq`.
- `ContinuousLinearMap.contractionDefect`, `ContinuousLinearMap.contractionDefectSpace`, `ContinuousLinearMap.comp_contractionDefect`, `ContinuousLinearMap.mapsTo_contractionDefectSpace`, `ContinuousLinearMap.nontrivial_contractionDefectSpace_of_not_mem_unitary`.
- `ContinuousLinearMap.characteristicFunRaw`, `ContinuousLinearMap.characteristicFun`, `ContinuousLinearMap.coe_characteristicFun_apply`, `ContinuousLinearMap.one_sub_adjoint_characteristicFun_comp`, `ContinuousLinearMap.one_sub_characteristicFun_comp_adjoint`, `ContinuousLinearMap.isUnit_one_sub_smul_adjoint_of_notMem`, `ContinuousLinearMap.isUnit_of_spectrum_subset_unitCircleSet`, `ContinuousLinearMap.characteristicFun_isPurelyContractive`, `ContinuousLinearMap.adjoint_characteristicFun_isPurelyContractive`, `ContinuousLinearMap.characteristicFun_isUnitaryOp`, `ContinuousLinearMap.mdifferentiableOn_characteristicFun`, `ContinuousLinearMap.inv_deltaSeq_characteristicFun_le`.
- `ContinuousLinearMap.characteristicFun_ofReal_smul_one_witness`.

**Literature-linked results**

- *theorem, close match* — Defect intertwining, unitary-equivalence, and contractivity estimates for characteristic functions of contractions. (54 declarations; Brodskii 1978; Ball & Kriete 1987)

**Sources**: [Sz.-Nagy, Foias, Bercovici & Kérchy 2010](https://doi.org/10.1007/978-1-4419-6094-8), *Harmonic Analysis of Operators on Hilbert Space*; [Gohberg & Kreĭn 1969](https://doi.org/10.1090/mmono/018), *Introduction to the Theory of Linear Nonselfadjoint Operators in Hilbert Space*; [Brodskii 1978](https://doi.org/10.1070/rm1978v033n04abeh002495), *Unitary Operator Colligations and Their Characteristic Functions*; [Ball & Kriete 1987](https://doi.org/10.1007/bf01199793), *Operator-valued Nevanlinna-Pick kernels and the functional models for contraction operators*


### The Sz.-Nagy–Foias Commutant Lifting Theorem

`PaperLib.Analysis.OperatorDilation.CommutantLifting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorDilation/CommutantLifting.lean) · 5 public theorems · 12 definitions · 975 lines

This module proves the Sz.-Nagy–Foias / Douglas–Muhly–Pearcy commutant lifting theorem on complex Hilbert spaces via iterative one-step Parrott–Douglas extensions along the nested minimal-lift filtration:

1. **Minimal commutant lifting**: `OperatorDilation.szNagyFoias_commutant_lifting_minimal` constructs a norm-preserving lift `Y : K₁ →L[ℂ] K₂` with `V₂ ∘L Y = Y ∘L V₁`, `‖Y‖ = ‖X‖`, and `Y† ∘L i₂ = i₁ ∘L X†` for minimal isometric lifts `(V₁, i₁)` and `(V₂, i₂)`.
2. **General commutant lifting and necessity**: `OperatorDilation.szNagyFoias_commutant_lifting` extends the theorem to arbitrary isometric lifts via orthogonal projection onto `minimalSubspace`, and `OperatorDilation.commute_of_exists_commutant_lift` proves the converse.
3. **Concrete witnesses on `EuclideanSpace ℂ (Fin 2)`**: `OperatorDilation.commutant_lifting_euclideanSpace_fin_two_witness` and `OperatorDilation.not_exists_commutant_lift_of_not_commute_fin_two`.

**Main declarations**

- `OperatorDilation.szNagyFoias_commutant_lifting_minimal`, `OperatorDilation.szNagyFoias_commutant_lifting`, `OperatorDilation.commute_of_exists_commutant_lift`.
- `OperatorDilation.commutant_lifting_euclideanSpace_fin_two_witness`, `OperatorDilation.not_exists_commutant_lift_of_not_commute_fin_two`.

**Literature-linked results**

- *theorem, close match* — Sz.-Nagy-Foias-Douglas-Muhly-Pearcy commutant lifting theorem on minimal and general isometric lifts via Parrott extensions. (5 declarations; Parrott 1978; Davidson & Le 2010)

**Sources**: [Foias & Frazho 1990](https://doi.org/10.1007/978-3-0348-7712-1), *The Commutant Lifting Approach to Interpolation Problems*; [Foias, Frazho, Gohberg & Kaashoek 1998](https://doi.org/10.1007/978-3-0348-8791-5), *Metric Constrained Interpolation, Commutant Lifting and Systems*; [Parrott 1978](https://doi.org/10.1016/0022-1236(78)90060-5), *On a quotient norm and the Sz.-Nagy-Foiaş lifting theorem*; [Davidson & Le 2010](https://doi.org/10.1112/blms/bdq016), *Commutant lifting for commuting row contractions*


### Multivariate Polynomial Evaluation, Joint Spectrum, and Commuting Extensions

`PaperLib.Analysis.OperatorDilation.CommutingExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorDilation/CommutingExtension.lean) · 31 public theorems · 13 definitions · 1,208 lines

This module develops three reusable pillars of multivariable operator dilation theory on complex Hilbert spaces:

1. **Multivariate polynomial evaluation (`evalMonomial`, `evalTuple`)**: ordered polynomial calculus for `n`-tuples of bounded operators on a complex inner-product space, including multiplicativity for commuting tuples, compatibility with commutative `C⋆`-algebra `aeval`, intertwining along isometries, compression identities, and polynomial substitution.
2. **Joint spectrum and Gelfand duality (`jointSpectrum`)**: character-space joint spectrum of commuting normal `n`-tuples, compactness, nonemptiness on nontrivial Hilbert spaces, spectral norm bounds for polynomials, unitarity characterization on the unit torus, algebraic relations `N i = (N j)† ∘L N k`, and the polynomial spectral mapping inclusion via pure-state extension.
3. **Simultaneous commuting extensions (`exists_unitary_extension_with_commuting_family`, `exists_commuting_unitary_extension_fin`)**: generalized inductive-limit unitary extension of an isometry preserving arbitrary commuting operator families (norms, polynomials, isometries, unitaries, and adjoint-isometry relations `T i = (T j)† ∘L V`), together with Ito's theorem for finite commuting tuples of isometries.

**Main declarations**

- `OperatorDilation.evalMonomial`, `OperatorDilation.evalTuple`: ordered monomial and multivariate polynomial evaluation for operator `n`-tuples.
- `OperatorDilation.jointSpectrum`: joint spectrum via the character space of the generated `C⋆`-subalgebra.
- `OperatorDilation.exists_unitary_extension_with_commuting_family`: simultaneous unitary extension of an isometry alongside an arbitrary commuting operator family.
- `OperatorDilation.exists_commuting_unitary_extension_fin`: Ito's commuting unitary extension theorem for finite commuting tuples of isometries.

**Literature-linked results**

- *theorem, close match* — Simultaneous unitary/isometric extension of commuting operator families alongside an isometry. (31 declarations; Dey 2007; Parrott 1970)

**Sources**: [Weidmann 1980](https://doi.org/10.1007/978-1-4612-6027-1), *Linear Operators in Hilbert Spaces*; [Conway 1991](https://doi.org/10.1090/surv/036), *The Theory of Subnormal Operators*; [Dey 2007](https://doi.org/10.4064/cm107-1-12), *Standard dilations of q-commuting tuples*; [Parrott 1970](https://doi.org/10.2140/pjm.1970.34.481), *Unitary dilations for commuting contractions*


### Completed Hilbert Tensor Products of Bounded Operators and Isometries

`PaperLib.Analysis.OperatorDilation.CompletionTensor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorDilation/CompletionTensor.lean) · 23 public theorems · 2 definitions · 278 lines

This module develops bounded tensor-product operators `A.completionTensor B` and linear isometries `V.completionTensor W` on completed Hilbert tensor products `UniformSpace.Completion (E ⊗[𝕜] F) →L[𝕜] UniformSpace.Completion (G ⊗[𝕜] H)` over an arbitrary `RCLike 𝕜`.

**Main declarations**

- `ContinuousLinearMap.completionTensor`, `ContinuousLinearMap.completionTensor_def`, `ContinuousLinearMap.completionTensor_coe_tmul`, `ContinuousLinearMap.completionTensor_one_one`, `ContinuousLinearMap.completionTensor_id_id`, `ContinuousLinearMap.completionTensor_comp`, `ContinuousLinearMap.completionTensor_mul`, `ContinuousLinearMap.completionTensor_zero_left`, `ContinuousLinearMap.completionTensor_zero_right`, `ContinuousLinearMap.completionTensor_add_left`, `ContinuousLinearMap.completionTensor_add_right`, `ContinuousLinearMap.completionTensor_sub_left`, `ContinuousLinearMap.completionTensor_sub_right`, `ContinuousLinearMap.completionTensor_smul_left`, `ContinuousLinearMap.completionTensor_smul_right`, `ContinuousLinearMap.completionTensor_sum_left`, `ContinuousLinearMap.completionTensor_sum_right`, `ContinuousLinearMap.norm_completionTensor_le`, `ContinuousLinearMap.adjoint_completionTensor`, `ContinuousLinearMap.isSelfAdjoint_completionTensor`, `ContinuousLinearMap.isPositive_completionTensor`, `ContinuousLinearMap.isStarProjection_completionTensor`: completed Hilbert tensor products of bounded linear operators.
- `LinearIsometry.completionTensor`, `LinearIsometry.toContinuousLinearMap_completionTensor`, `LinearIsometry.completionTensor_coe_tmul`: completed Hilbert tensor products of linear isometries.

**Literature-linked results**

- *theorem, close match* — Algebraic composition, adjoint, Loewner order, norm, and isometry preservation under completed Hilbert tensor products. (23 declarations; Varopoulos 1974; Kaftal, Larson & Zhang 2009)

**Sources**: [Ryan 2002](https://doi.org/10.1007/978-1-4471-3903-4), *Introduction to Tensor Products of Banach Spaces*; [Pisier 2003](https://doi.org/10.1017/cbo9781107360235), *Introduction to Operator Space Theory*; [Varopoulos 1974](https://doi.org/10.1016/0022-1236(74)90071-8), *On an inequality of von Neumann and an application of the metric theory of tensor products to operators theory*; [Kaftal, Larson & Zhang 2009](https://doi.org/10.1090/s0002-9947-09-04915-0), *Operator-valued frames*


### Concave, $m$-Isometric, and Expansive Operators with Single-Operator Dilations

`PaperLib.Analysis.OperatorDilation.ConcaveOperator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorDilation/ConcaveOperator.lean) · 82 public theorems · 9 definitions · 1,200 lines

This module develops the single-operator theory of expansive, $m$-concave, $m$-isometric, and strictly $m$-isometric bounded linear operators on Hilbert spaces over an arbitrary `RCLike 𝕜`, together with single-operator dilations, minimality, and dilation isomorphism:

1. **Iterated defect operators $\beta_m(T)$ and forward differences**: `ContinuousLinearMap.betaOp`, self-adjointness, binomial expansion `betaOp_eq_sum`, quadratic forms `re_inner_betaOp_apply`, the forward-difference identity `fwdDiff_iter_norm_sq_eq_re_inner_betaOp`, isometric conjugation invariance `betaOp_conj`, and quadratic-form order/vanishing characterizations.
2. **Expansive, $m$-concave, $m$-isometric, and strictly $m$-isometric operators**: `ContinuousLinearMap.IsExpansive`, `ContinuousLinearMap.IsMConcave`, `ContinuousLinearMap.IsMIsometric`, and `ContinuousLinearMap.IsStrictMIsometric`, forward difference characterizations `isMConcave_iff_fwdDiff` and `isMIsometric_iff_fwdDiff_iter_eq_zero`, Gu's theorem (`ContinuousLinearMap.IsMConcave.betaOp_pred_nonneg`) proved unconditionally via downward induction on iterated forward differences, and its consequences (`ContinuousLinearMap.IsMConcave.betaOp_pred_conj_le`, `ContinuousLinearMap.IsMConcave.isExpansive_of_two`, `ContinuousLinearMap.isMIsometric_one_iff_isometry`, `ContinuousLinearMap.IsMIsometric.mono`, `ContinuousLinearMap.isStrictMIsometric_one_iff`, `ContinuousLinearMap.isStrictMIsometric_iff_not_pred`).
3. **Strict positivity criteria**: quadratic-form positivity `IsStrictlyPositive.pos_re_inner_of_ne_zero`, unit-shifted strict positivity `ContinuousLinearMap.isStrictlyPositive_of_one_le` and `isStrictlyPositive_one_sub_of_nonpos`, and the complex characterization `ContinuousLinearMap.isStrictlyPositive_iff_complex`.
4. **Single-operator dilations and isomorphism**: `OperatorDilation.IsDilation`, `OperatorDilation.IsMinimalSingleDilation`, and `OperatorDilation.AreDilationsIsomorphic`, with equivalence-relation laws, transport of dilation/minimality/expansivity/$m$-concavity/ $m$-isometricity, and concrete witnesses on `EuclideanSpace 𝕜 (Fin 2)` (Jordan shear $1 + N$, scalar $2 I$, and identity $I$).

**Main declarations**

- `ContinuousLinearMap.betaOp`, `ContinuousLinearMap.betaOp_def`, `ContinuousLinearMap.betaOp_zero`, `ContinuousLinearMap.betaOp_succ`, `ContinuousLinearMap.betaOp_one`, `ContinuousLinearMap.isSelfAdjoint_betaOp`, `ContinuousLinearMap.adjoint_betaOp`, `ContinuousLinearMap.betaOp_eq_sum`, `ContinuousLinearMap.re_inner_betaOp_apply`, `ContinuousLinearMap.fwdDiff_iter_norm_sq_eq_re_inner_betaOp`, `ContinuousLinearMap.betaOp_conj`, `ContinuousLinearMap.betaOp_nonneg_iff`, `ContinuousLinearMap.betaOp_le_zero_iff`, `ContinuousLinearMap.betaOp_eq_zero_iff`.
- `ContinuousLinearMap.IsExpansive`, `ContinuousLinearMap.isExpansive_def`, `ContinuousLinearMap.isExpansive_iff`, `ContinuousLinearMap.IsExpansive.norm_le`, `ContinuousLinearMap.IsExpansive.pow`, `ContinuousLinearMap.IsExpansive.comp`, `ContinuousLinearMap.IsExpansive.conj`, `ContinuousLinearMap.isExpansive_iff_one_le_adjoint_comp_self`, `ContinuousLinearMap.isExpansive_iff_betaOp_one_nonneg`.
- `ContinuousLinearMap.IsMConcave`, `ContinuousLinearMap.isMConcave_def`, `ContinuousLinearMap.isMConcave_iff`, `ContinuousLinearMap.IsMConcave.one_le`, `ContinuousLinearMap.IsMConcave.betaOp_le_zero`, `ContinuousLinearMap.IsMConcave.conj`, `ContinuousLinearMap.isMConcave_iff_fwdDiff`, `ContinuousLinearMap.IsMConcave.betaOp_pred_nonneg`, `ContinuousLinearMap.IsMConcave.betaOp_pred_conj_le`, `ContinuousLinearMap.IsMConcave.isExpansive_of_two`.
- `ContinuousLinearMap.IsMIsometric`, `ContinuousLinearMap.isMIsometric_def`, `ContinuousLinearMap.isMIsometric_iff`, `ContinuousLinearMap.IsMIsometric.one_le`, `ContinuousLinearMap.IsMIsometric.betaOp_eq_zero`, `ContinuousLinearMap.IsMIsometric.isMConcave`, `ContinuousLinearMap.isMIsometric_iff_fwdDiff_iter_eq_zero`, `ContinuousLinearMap.isMIsometric_one_iff_isometry`, `ContinuousLinearMap.IsMIsometric.mono`, `ContinuousLinearMap.IsMIsometric.conj`.
- `ContinuousLinearMap.IsStrictMIsometric`, `ContinuousLinearMap.isStrictMIsometric_def`, `ContinuousLinearMap.isStrictMIsometric_iff`, `ContinuousLinearMap.isStrictMIsometric_iff_not_pred`, `ContinuousLinearMap.isStrictMIsometric_one_iff`, `ContinuousLinearMap.IsStrictMIsometric.isMIsometric`, `ContinuousLinearMap.IsStrictMIsometric.betaOp_pred_ne_zero`, `ContinuousLinearMap.IsStrictMIsometric.not_pred_isMIsometric`, `ContinuousLinearMap.IsStrictMIsometric.conj`.
- `IsStrictlyPositive.pos_re_inner_of_ne_zero`, `ContinuousLinearMap.isStrictlyPositive_of_one_le`, `ContinuousLinearMap.isStrictlyPositive_one_sub_of_nonpos`, `IsStrictlyPositive.pos_inner_complex_of_ne_zero`, `ContinuousLinearMap.isStrictlyPositive_iff_complex`.
- `OperatorDilation.IsDilation`, `OperatorDilation.isDilation_def`, `OperatorDilation.isDilation_iff`, `OperatorDilation.IsDilation.compression_pow`, `OperatorDilation.isDilation_iff_starProjection`, `OperatorDilation.IsMinimalSingleDilation`, `OperatorDilation.isMinimalSingleDilation_def`, `OperatorDilation.isMinimalSingleDilation_iff`, `OperatorDilation.isMinimalSingleDilation_iff_isMinimalDilation`, `OperatorDilation.isMinimalSingleDilation_iff_orthogonal_eq_bot`, `OperatorDilation.isMinimalSingleDilation_iff_forall_inner_eq_zero`, `OperatorDilation.AreDilationsIsomorphic`, `OperatorDilation.areDilationsIsomorphic_def`, `OperatorDilation.areDilationsIsomorphic_iff`, `OperatorDilation.AreDilationsIsomorphic.refl`, `OperatorDilation.AreDilationsIsomorphic.symm`, `OperatorDilation.AreDilationsIsomorphic.trans`, `OperatorDilation.AreDilationsIsomorphic.isDilation`, `OperatorDilation.AreDilationsIsomorphic.isMinimalSingleDilation`, `OperatorDilation.AreDilationsIsomorphic.isExpansive`, `OperatorDilation.AreDilationsIsomorphic.isMConcave`, `OperatorDilation.AreDilationsIsomorphic.isMIsometric`, `OperatorDilation.AreDilationsIsomorphic.isStrictMIsometric`.
- Concrete witnesses: `OperatorDilation.jordanNilpotent`, `OperatorDilation.jordanNilpotent_def`, `OperatorDilation.jordanNilpotent_apply`, `OperatorDilation.isStrictMIsometric_one_add_jordanNilpotent`, `OperatorDilation.isMConcave_one_add_jordanNilpotent`, `OperatorDilation.not_isExpansive_one_add_jordanNilpotent`, `OperatorDilation.isExpansive_two_smul_one`, `OperatorDilation.not_isMConcave_two_smul_one`, `OperatorDilation.isMIsometric_one_euclideanTwo`, `OperatorDilation.isMinimalSingleDilation_id_one_euclideanTwo`, `OperatorDilation.isDilation_one_id_euclideanTwo`.

**Literature-linked results**

- *theorem, close match* — Forward-difference characterizations of m-isometries and single-operator dilation/minimality properties. (82 declarations; Agler & Stankus 1995; Agler & Stankus 1995; Richter 1991)

**Sources**: [Conway 1991](https://doi.org/10.1090/surv/036), *The Theory of Subnormal Operators*; [Halmos 1982](https://doi.org/10.1007/978-1-4684-9330-6), *A Hilbert Space Problem Book*; [Agler & Stankus 1995](https://doi.org/10.1007/bf01222016), *m-Isometric transformations of Hilbert space, I*; [Agler & Stankus 1995](https://doi.org/10.1007/bf01261201), *m-isometric transformations of Hilbert space, II*; [Richter 1991](https://doi.org/10.1090/s0002-9947-1991-1013337-1), *A Representation Theorem for Cyclic Analytic Two-Isometries*


### Weak Measurability and Trace-Class Covariance Operators

`PaperLib.Analysis.OperatorDilation.CovarianceOperator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorDilation/CovarianceOperator.lean) · 23 public theorems · 5 definitions · 675 lines

Flags: 1 formalization caveat

This module develops weak measurability for Hilbert-space-valued fields and the Hilbert–Schmidt factorization and trace theory for Bochner-integral covariance operators:

1. **Weak measurability (`OperatorDilation.IsWeaklyMeasurable`)**: Pettis strong measurability `IsWeaklyMeasurable.aestronglyMeasurable` and Parseval–polarization measurability of pointwise norms `IsWeaklyMeasurable.measurable_norm` and inner products `IsWeaklyMeasurable.measurable_inner` for weakly measurable fields into a separable complex Hilbert space `H`.
2. **Covariance operators (`OperatorDilation.covarianceOperator`)**: Bochner-integral definition `C_{F, G} φ = ∫ s, ⟪F s, φ⟫_ℂ • G s ∂μ`, matrix-element formula `inner_covarianceOperator`, adjoint symmetry `(covarianceOperator μ F G).adjoint = covarianceOperator μ G F`, positivity `isPositive_covarianceOperator`, operator norm bound `opNorm_covarianceOperator_le`, Hilbert–Schmidt factorization through `Lp ℂ 2 μ`, nuclear norm bound `nuclearENorm_covarianceOperator_le`, trace-class membership `covarianceOperator_mem_traceClass`, and canonical trace formula `(covarianceOperator μ F G).operatorTrace = ∫ s, ⟪F s, G s⟫_ℂ ∂μ`.
3. **Non-vacuity witness (`OperatorDilation.exists_covarianceOperator_traceClass_witness`)**: explicit trace-class covariance operator on `ℓ²(ℕ, ℂ)` with counting measure.

**Main declarations**

- `OperatorDilation.IsWeaklyMeasurable`, `OperatorDilation.isWeaklyMeasurable_def`, `OperatorDilation.isWeaklyMeasurable_iff`, `OperatorDilation.IsWeaklyMeasurable.measurable_inner_left`, `OperatorDilation.IsWeaklyMeasurable.add`, `OperatorDilation.IsWeaklyMeasurable.smul`, `OperatorDilation.IsWeaklyMeasurable.neg`, `OperatorDilation.IsWeaklyMeasurable.sub`, `OperatorDilation.IsWeaklyMeasurable.aestronglyMeasurable`, `OperatorDilation.IsWeaklyMeasurable.measurable_norm`, `OperatorDilation.IsWeaklyMeasurable.measurable_inner`, `OperatorDilation.integrable_sq_norm_of_lintegral_lt_top`.
- `OperatorDilation.covarianceOperator`, `OperatorDilation.covarianceOperator_apply`, `OperatorDilation.inner_covarianceOperator`, `OperatorDilation.eq_covarianceOperator_of_inner`, `OperatorDilation.adjoint_covarianceOperator`, `OperatorDilation.isPositive_covarianceOperator`, `OperatorDilation.covarianceOperator_zero_left`, `OperatorDilation.covarianceOperator_zero_right`, `OperatorDilation.opNorm_covarianceOperator_le`, `OperatorDilation.nuclearENorm_covarianceOperator_le`, `OperatorDilation.covarianceOperator_mem_traceClass`, `OperatorDilation.operatorTrace_covarianceOperator`.
- `OperatorDilation.exists_covarianceOperator_traceClass_witness`.

**Literature-linked results**

- *theorem, close match* — Pettis strong measurability and Hilbert-Schmidt/trace-class factorization of Bochner covariance operators. (23 declarations; Baker 1973; Vakhania & Tarieladze 1978)

**Sources**: [Conway 1985](https://doi.org/10.1007/978-1-4757-3828-5), *A Course in Functional Analysis*; [Hytönen, van Neerven, Veraar & Weis 2016](https://doi.org/10.1007/978-3-319-48520-1), *Analysis in Banach Spaces*; [Baker 1973](https://doi.org/10.1090/s0002-9947-1973-0336795-3), *Joint measures and cross-covariance operators*; [Vakhania & Tarieladze 1978](https://doi.org/10.1137/1123001), *Covariance Operators of Probability Measures in Locally Convex Spaces*


### Defect Operators, Tail Defect Series, and Beurling Decomposition

`PaperLib.Analysis.OperatorDilation.DefectOperator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorDilation/DefectOperator.lean) · 62 public theorems · 10 definitions · 1,482 lines

Flags: 3 formalization caveats

This module develops the defect operator, defect space, tail defect operators, and Beurling-type wandering subspace decomposition for commuting Brehmer-positive contraction families and doubly commuting isometries on a Hilbert space:

1. **Defect operator and defect space**: for commuting Brehmer-positive `T : ι → H →L[𝕜] H`, Vigier's theorem yields `defectSq T = SOT-lim_F brehmerDefect T F` (`0 ≤ defectSq T ≤ 1`), `defectOp T = (defectSq T).posSqrt`, and `defectSpace T = (defectOp T).range.topologicalClosure`, with unitary conjugation invariance, cofinal convergence along `Finset.range n`, and preservation of `‖defectOp T x‖` under minimal isometric dilations.
2. **Tail defect operators and series**: for `T : ℕ → H →L[𝕜] H`, `tailDefect T n` is the SOT-limit as `m → ∞` of `brehmerDefect T (Finset.Ico n m)`, forming a monotone sequence from `defectSq T` up to `1`, satisfying the `n`-step recursion via `X ↦ T i ∘L X ∘L (T i)†`, and for pure `T` admitting unconditional SOT series expansions in `T^α D_{T*}^2 (T*)^α`.
3. **Doubly commuting isometries and Beurling decomposition**: for doubly commuting isometries `V : ι → H →L[𝕜] H`, `defectSq V = defectOp V` is the orthogonal projection onto `defectSpace V = ⨅ i, (V i)†.ker`, the subspaces `V^α (defectSpace V)` form an orthogonal family, and `H` decomposes orthogonally into joint-reducing subspaces `beurlingSubspace V` (of Beurling type) and `(beurlingSubspace V)ᗮ` (with trivial defect space). Over `ℂ`, `beurlingModelIsometry` identifies `beurlingSubspace V` with `HardySpace ι (defectSpace V)`, characterizing `IsBeurlingType V` via unitary equivalence with `HardyMultidisk.coordShift`.

**Main declarations**

- `OperatorDilation.defectSq`, `OperatorDilation.defectOp`, `OperatorDilation.defectSpace`, `OperatorDilation.tendsto_brehmerDefect_defectSq`, `OperatorDilation.eq_defectSq_of_tendsto`, `OperatorDilation.norm_defectOp_apply_sq`, `OperatorDilation.defectSpace_eq_ker_defectSq_orthogonal`, `OperatorDilation.tendsto_brehmerDefect_range_defectSq`, `OperatorDilation.norm_defectOp_minimalDilation_eq`.
- `OperatorDilation.tailDefect`, `OperatorDilation.tendsto_brehmerDefect_Ico_tailDefect`, `OperatorDilation.tailDefect_zero`, `OperatorDilation.tailDefect_monotone`, `OperatorDilation.tailDefect_eq_sub_tailDefect_succ`, `OperatorDilation.defectSq_eq_sum_powerset_tailDefect`, `OperatorDilation.hasSum_tailDefect_apply`, `OperatorDilation.exists_sotLimit_tailDefect_and_hasSum`, `OperatorDilation.tendsto_tailDefect_one_iff_hasSum_norm_sq`.
- `OperatorDilation.defectSq_eq_starProjection_of_isDoublyCommuting_isometry`, `OperatorDilation.defectOp_eq_defectSq_of_isDoublyCommuting_isometry`, `OperatorDilation.defectSpace_eq_iInf_ker_adjoint`, `OperatorDilation.beurlingSubspace`, `OperatorDilation.IsBeurlingType`, `OperatorDilation.orthogonalFamily_monomialOp_defectSpace`, `OperatorDilation.beurling_decomposition`.
- `OperatorDilation.beurlingModelIsometry`, `OperatorDilation.isBeurlingType_iff_exists_unitary_coordShift`, `OperatorDilation.IsBeurlingType.hasSum_norm_defectOp_sq`, `OperatorDilation.IsBeurlingType.isPure`, `OperatorDilation.isBeurlingType_coordShift`, `OperatorDilation.defectSpace_coordShift`.

**Literature-linked results**

- *theorem, close match* — SOT convergence of tail defect series, Beurling wandering-subspace decomposition, and unitary model equivalence. (62 declarations; Sarkar 2013; Shimorin 2001; Muhly & Solel 1999)

**Sources**: [Sz.-Nagy, Foias, Bercovici & Kérchy 2010](https://doi.org/10.1007/978-1-4419-6094-8), *Harmonic Analysis of Operators on Hilbert Space*; [Nikolski 1986](https://doi.org/10.1007/978-3-642-70151-1), *Treatise on the Shift Operator*; [Sarkar 2013](https://doi.org/10.1016/j.laa.2013.12.011), *Wold decomposition for doubly commuting isometries*; [Shimorin 2001](https://doi.org/10.1515/crll.2001.013), *Wold-type decompositions and wandering subspaces for operators close to isometries*; [Muhly & Solel 1999](https://doi.org/10.4153/cjm-1999-037-8), *Tensor Algebras, Induced Representations, and the Wold Decomposition*


### Vector-Valued Hardy Spaces over Arbitrary Multidisks

`PaperLib.Analysis.OperatorDilation.HardyMultidisk` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorDilation/HardyMultidisk.lean) · 67 public theorems · 12 definitions · 1,369 lines

This module develops the Hilbert-space theory of the vector-valued Hardy space `H²(𝔻^ι, E)` over an arbitrary index type `ι` (finite, countably infinite, or uncountable) with coefficient Hilbert space `E`, modeled canonically as `lp (fun _ : (ι →₀ ℕ) ↦ E) 2`.

**Main declarations**

- `HardyMultidisk.HardySpace`, `HardyMultidisk.monomialVec`, `HardyMultidisk.constVec`, `HardyMultidisk.constVecCLM`, `HardyMultidisk.hasSum_monomialVec`, `HardyMultidisk.dense_span_monomialVec`: the canonical vector-valued Hardy space `lp (fun _ : (ι →₀ ℕ) ↦ E) 2`, monomial vectors `z^α ⊗ e`, constant vectors, isometric embedding of `E`, orthogonal expansion, and density of monomials.
- `HardyMultidisk.coordShift`, `HardyMultidisk.monomialShift`, `HardyMultidisk.isometry_coordShift`, `HardyMultidisk.coordShift_comm`, `HardyMultidisk.coordShift_doublyCommuting`, `HardyMultidisk.tendsto_coordShift_adjoint_pow`, `HardyMultidisk.mem_iInf_ker_coordShift_adjoint_iff`: coordinate shift isometries `M_{z_i}` and multi-index shifts `M_{z^α}`, their adjoints, doubly commuting relations, pureness, and joint backward-shift kernel.
- `HardyMultidisk.hardySubspace`, `HardyMultidisk.hardySubspaceEquiv`, `HardyMultidisk.isJointReducing_coordShift_iff`: classification of closed joint-reducing subspaces of `(M_{z_i})_{i ∈ ι}`.
- `HardyMultidisk.MultidiskAmbient`, `HardyMultidisk.multidisk`, `HardyMultidisk.monomialEval`, `HardyMultidisk.evalAt`, `HardyMultidisk.eq_zero_of_forall_evalAt_eq_zero`, `HardyMultidisk.differentiableOn_evalAt`: the `ℓ²`-multidisk domain, monomial evaluation, bounded evaluation operators, uniqueness principle, and Fréchet holomorphicity of point evaluation.

**Literature-linked results**

- *theorem, close match* — Orthogonal monomial expansions, shift intertwining, and joint-reducing subspace characterizations on arbitrary multidisks. (67 declarations; Cole & Gamelin 1986; Mandrekar 1988)

**Sources**: [Zhu 2007](https://doi.org/10.1090/surv/138), *Operator Theory in Function Spaces*; [Nikolski 1986](https://doi.org/10.1007/978-3-642-70151-1), *Treatise on the Shift Operator*; [Cole & Gamelin 1986](https://doi.org/10.1112/plms/s3-53.1.112), *Representing Measures and Hardy Spaces for the Infinite Polydisk Algebra*; [Mandrekar 1988](https://doi.org/10.1090/s0002-9939-1988-0938659-7), *The validity of Beurling theorems in polydiscs*


### Multipliers, Inner Functions, Beurling Quotient Modules, and Variable Splitting

`PaperLib.Analysis.OperatorDilation.HardyMultiplier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorDilation/HardyMultiplier.lean) · 49 public theorems · 16 definitions · 1,367 lines

This module develops the multiplier and Beurling-type module theory on the vector-valued Hardy space `H²(𝔻^ι, E)` over an arbitrary index type `ι`:

1. **Bounded holomorphic functions, multipliers, and inner functions**: characterization of bounded operators intertwining all coordinate shifts as multiplication operators `M_Φ` by bounded Fréchet holomorphic functions `Φ : 𝔻^ι → E₁ →L[ℂ] E₂` with `‖Φ z‖ ≤ ‖M‖`, and of isometric intertwiners via inner functions.
2. **Submodules, quotient modules, and Beurling quotient modules**: duality between submodules and quotient modules, the Mandrekar / Dan–Guo / Sarkar–Wick / Olofsson characterization of Beurling quotient modules via double commutativity of the restricted shifts on `Qᗮ`, and the vector-valued Beurling–Lax–Halmos theorem for `[Subsingleton ι]`.
3. **Variable-splitting unitary equivalence and multiplier lifting**: for `e : ι ≃ ι₁ ⊕ ι₂`, the unitary equivalence `HardySpace ι E ≃ₗᵢ[ℂ] HardySpace ι₂ (HardySpace ι₁ E)`, its coordinate and adjoint shift intertwining formulas, and lifting of `ι₁`-multipliers and inner functions.

**Main declarations**

- `HardyMultidisk.IsBoundedHolomorphic`, `HardyMultidisk.IsMultiplier`, `HardyMultidisk.IsInnerFunction`, `HardyMultidisk.evalAt_adjoint_apply`, `HardyMultidisk.norm_evalAt_adjoint`, `HardyMultidisk.norm_le_of_isMultiplier`, `HardyMultidisk.exists_isBoundedHolomorphic_isMultiplier_iff_intertwine`, `HardyMultidisk.exists_isInnerFunction_isMultiplier_iff_isometry_intertwine`.
- `HardyMultidisk.IsSubmodule`, `HardyMultidisk.IsQuotientModule`, `HardyMultidisk.isQuotientModule_iff_isSubmodule_orthogonal`, `HardyMultidisk.IsBeurlingQuotientModule`, `HardyMultidisk.isBeurlingQuotientModule_of_exists_inner`, `HardyMultidisk.isBeurlingQuotientModule_iff_isDoublyCommuting_orthogonal`, `HardyMultidisk.isBeurlingQuotientModule_of_subsingleton`.
- `HardyMultidisk.mapCoeffCLM`, `HardyMultidisk.mapCoeffEquiv`, `HardyMultidisk.splitMultiIndexEquiv`, `HardyMultidisk.splitVarEquiv`, `HardyMultidisk.restrictInlCLM`, `HardyMultidisk.liftInlCLM`, `HardyMultidisk.isMultiplier_liftInlCLM`, `HardyMultidisk.isInnerFunction_comp_restrictInlCLM`.

**Literature-linked results**

- *theorem, close match* — Intertwiner-multiplier duality, Mandrekar/Dan-Guo doubly-commuting Beurling quotient characterization, and variable lifting. (49 declarations; Sarkar, Sasane & Wick 2013; Mandrekar 1988; Cole & Gamelin 1986)

**Sources**: [Zhu 2007](https://doi.org/10.1090/surv/138), *Operator Theory in Function Spaces*; [Agler & McCarthy 2002](https://doi.org/10.1090/gsm/044), *Pick Interpolation and Hilbert Function Spaces*; [Sarkar, Sasane & Wick 2013](https://doi.org/10.4064/sm217-2-5), *Doubly commuting submodules of the Hardy module over polydiscs*; [Mandrekar 1988](https://doi.org/10.1090/s0002-9939-1988-0938659-7), *The validity of Beurling theorems in polydiscs*; [Cole & Gamelin 1986](https://doi.org/10.1112/plms/s3-53.1.112), *Representing Measures and Hardy Spaces for the Infinite Polydisk Algebra*


### Sarason's Lemma, Naimark's Herglotz Theorem, and Sz.-Nagy Unitary Dilation

`PaperLib.Analysis.OperatorDilation.HerglotzNaimark` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorDilation/HerglotzNaimark.lean) · 16 public theorems · 3 definitions · 1,426 lines

This module develops three foundational operator dilation theorems for bounded linear operators on Hilbert spaces:

1. **Sarason's semi-invariant subspace lemma**: `OperatorDilation.IsPowerDilation`, the forward block upper-triangular dilation criterion `OperatorDilation.isPowerDilation_of_invariant_three`, and the converse `OperatorDilation.sarason_semiInvariant` realizing any power dilation `X` of `T` on a closed subspace `M` as a `3 × 3` block upper-triangular operator with `(2, 2)` block `T` relative to `K = H₁ ⊕ M ⊕ H₃`.
2. **Naimark's operator-valued Herglotz representation theorem**: the general Toeplitz-GNS representation `OperatorDilation.naimark_herglotz_general` for analytic `H →L[ℂ] H`-valued functions on `Metric.ball 0 1` with `0 ≤ (ℜ (V z) : H →L[ℂ] H)`, the normalized isometric-unitary form `OperatorDilation.naimark_herglotz_unitary_dilation` when `V 0 = 1`, Taylor coefficient recovery, and the sharpness counterexample `OperatorDilation.not_exists_isometry_herglotz_two_mul_one` showing `V 0 = 1` cannot be dropped for isometric embeddings.
3. **Sz.-Nagy's unitary dilation theorem**: `OperatorDilation.szNagy_unitary_dilation`, deduced from Naimark's theorem via the operator Cayley transform, together with polynomial and resolvent compression identities and concrete `[Nontrivial]` witnesses on `EuclideanSpace ℂ (Fin 2)`.

**Main declarations**

- `OperatorDilation.IsPowerDilation`, `OperatorDilation.isPowerDilation_of_invariant_three`, `OperatorDilation.sarason_semiInvariant`.
- `OperatorDilation.naimark_herglotz_general`, `OperatorDilation.naimark_herglotz_unitary_dilation`, `OperatorDilation.eq_two_smul_compression_of_herglotz_representation`, `OperatorDilation.not_exists_isometry_herglotz_two_mul_one`.
- `OperatorDilation.szNagy_unitary_dilation`.
- Concrete positive and negative witnesses on `EuclideanSpace ℂ (Fin 2)` and `ℂ`.

**Literature-linked results**

- *theorem, close match* — Sarason's semi-invariant subspace lemma, Naimark's operator-valued Herglotz theorem, and Sz.-Nagy unitary dilation. (16 declarations; Gesztesy & Tsekanovskiĭ 2000; Stinespring 1955)

**Sources**: [Arlinskii, Belyi & Tsekanovskii 2011](https://doi.org/10.1007/978-3-7643-9996-2), *Conservative Realizations of Herglotz-Nevanlinna Functions*; [Alpay, Dijksma, Rovnyak & de Snoo 1997](https://doi.org/10.1007/978-3-0348-8908-7), *Schur Functions, Operator Colligations, and Reproducing Kernel Pontryagin Spaces*; [Gesztesy & Tsekanovskiĭ 2000](https://doi.org/10.1002/1522-2616(200010)218:1<61::aid-mana61>3.0.co;2-d), *On Matrix-Valued Herglotz Functions*; [Stinespring 1955](https://doi.org/10.1090/s0002-9939-1955-0069403-4), *Positive functions on C*-algebras*


### Simultaneous Commuting Unitary Dilation of Two Contractions and an Isometry

`PaperLib.Analysis.OperatorDilation.MixedUnitaryDilation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorDilation/MixedUnitaryDilation.lean) · 2 public theorems · 5 definitions · 938 lines

This module proves that any pairwise commuting triple `(T₁, T₂, V₃)` on a complex Hilbert space `H : Type u` consisting of two contractions `‖T₁‖ ≤ 1`, `‖T₂‖ ≤ 1` and one isometry `Isometry V₃` admits a simultaneous commuting unitary dilation `(U₁, U₂, U₃)` on a complex Hilbert space `K : Type u`. The proof combines commuting unitary extension of `V₃`, Fuglede's theorem, pure-state irreducible GNS representations, Schur's lemma, matrix-unit decomposition, Ando's bidisc inequality, Wittstock's complete contraction extension theorem, and Stinespring's dilation theorem.

**Main declarations**

- `OperatorDilation.exists_commuting_unitary_dilation_two_contractions_isometry`: simultaneous commuting unitary dilation of two commuting contractions and one commuting isometry.
- `OperatorDilation.exists_commuting_unitary_dilation_two_contractions_isometry_witness`: concrete non-vacuity witness on `EuclideanSpace ℂ (Fin 2)`.

**Literature-linked results**

- *theorem, close match* — Simultaneous commuting unitary dilation of two commuting contractions and one commuting isometry via Ando/Stinespring/Wittstock. (2 declarations; Parrott 1970; Stinespring 1955)

**Sources**: [Paulsen 2003](https://doi.org/10.1017/cbo9780511546631), *Completely Bounded Maps and Operator Algebras*; [Pisier 2003](https://doi.org/10.1017/cbo9781107360235), *Introduction to Operator Space Theory*; [Parrott 1970](https://doi.org/10.2140/pjm.1970.34.481), *Unitary dilations for commuting contractions*; [Stinespring 1955](https://doi.org/10.1090/s0002-9939-1955-0069403-4), *Positive functions on C*-algebras*


### Monotone SOT limits, positive square roots, and block-compression identities

`PaperLib.Analysis.OperatorDilation.MonotoneLimit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorDilation/MonotoneLimit.lean) · 30 public theorems · 1 definitions · 768 lines

Flags: 1 formalization caveat

This module develops foundational Hilbert-space operator theory over an arbitrary `RCLike 𝕜` needed in multivariable operator dilation theory:

1. **Positive-operator quadratic inequalities and SOT stability**: the Cauchy–Schwarz inequality for positive operators `B`, its consequence `‖B x‖² ≤ C · re ⟪B x, x⟫` whenever `B ≤ C · 1`, the resulting operator-norm bound `‖B‖ ≤ C`, and closure of positivity, self-adjointness, and the Loewner order under pointwise (strong operator topology) limits.
2. **Vigier's theorem**: every monotone, Loewner-bounded-above (or antitone, bounded-below) net of bounded operators on a Hilbert space converges in the strong operator topology to a bounded operator lying between the net and the bound (and self-adjoint whenever the upper or lower bound is self-adjoint); as a consequence, every family of positive operators with uniformly bounded finite partial sums is strongly summable, and a sequence `0 ≤ A n ≤ 1` whose quadratic form vanishes on a dense subset converges strongly to `0`.
3. **Positive square root over `RCLike 𝕜`**: `ContinuousLinearMap.posSqrt`, wrapping `CFC.sqrt` via `ContinuousLinearMap.realAlgebra`, together with its full uniqueness, norm, conjugation, kernel, and range API.
4. **Commuting isometries and block-compression defect equivalence**: the He–Qin–Yang criterion showing that a commuting pair of isometries satisfying the two-variable Brehmer positivity inequality doubly commutes, and the equivalence between `(1 - C₁† C₁)(1 - C₂† C₂) = 0` for compressions of doubly commuting isometries to a co-invariant subspace `Q` and doubly commuting of their restrictions to `Qᗮ`.

**Main declarations**

- `ContinuousLinearMap.IsPositive.re_inner_sq_le_mul`: positive-operator Cauchy–Schwarz.
- `ContinuousLinearMap.IsPositive.norm_apply_sq_le_mul_re_inner`: quadratic norm control `‖B x‖² ≤ C · re ⟪B x, x⟫`.
- `ContinuousLinearMap.IsPositive.opNorm_le_of_re_inner_le`: operator-norm bound `‖B‖ ≤ C`.
- `ContinuousLinearMap.isSelfAdjoint_of_tendsto_pointwise`, `ContinuousLinearMap.isPositive_of_tendsto_pointwise`, `ContinuousLinearMap.le_of_tendsto_pointwise`: SOT stability of self-adjointness, positivity, and the Loewner order.
- `ContinuousLinearMap.exists_sotLimit_of_monotone_bddAbove`, `ContinuousLinearMap.exists_sotLimit_of_antitone_bddBelow`: Vigier's theorem for monotone and antitone nets.
- `ContinuousLinearMap.exists_hasSum_of_nonneg_finset_sum_le`: strong summability of positive operator families with bounded finite partial sums.
- `ContinuousLinearMap.tendsto_apply_zero_of_dense_re_inner_tendsto`: strong convergence to zero from dense quadratic-form convergence.
- `ContinuousLinearMap.posSqrt`: the positive square root of a bounded operator on a Hilbert space over `RCLike 𝕜`, with API (`posSqrt_eq_sqrt`, `posSqrt_nonneg`, `isPositive_posSqrt`, `isSelfAdjoint_posSqrt`, `adjoint_posSqrt`, `posSqrt_comp_posSqrt`, `posSqrt_posSqrt_apply`, `norm_posSqrt_apply_sq`, `eq_posSqrt_iff`, `posSqrt_zero`, `posSqrt_one`, `posSqrt_of_isStarProjection`, `posSqrt_conj`, `ker_posSqrt`, `topologicalClosure_range_posSqrt`).
- `ContinuousLinearMap.commute_adjoint_of_isometry_of_brehmer_pair`: He–Qin–Yang lemma.
- `ContinuousLinearMap.one_sub_compression_mul_eq_zero_iff_commute_adjoint_restrict`: equivalence between vanishing defect product on `Q` and doubly commuting restrictions on `Qᗮ`.

**Literature-linked results**

- *theorem, close match* — Vigier's monotone SOT convergence theorem, SOT order stability, positive quadratic bounds, and block-compression identities. (30 declarations; Katznelson & Tzafriri 1986; Stinespring 1955)

**Sources**: [Weidmann 1980](https://doi.org/10.1007/978-1-4612-6027-1), *Linear Operators in Hilbert Spaces*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Katznelson & Tzafriri 1986](https://doi.org/10.1016/0022-1236(86)90101-1), *On power bounded operators*; [Stinespring 1955](https://doi.org/10.1090/s0002-9939-1955-0069403-4), *Positive functions on C*-algebras*


### Naimark's Dilation Theorem and Uniqueness of Minimal Dilations

`PaperLib.Analysis.OperatorDilation.NaimarkDilation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorDilation/NaimarkDilation.lean) · 10 public theorems · 5 definitions · 783 lines

This module proves Naimark's dilation theorem for positive operator-valued measures (POVMs) on an arbitrary measurable space `X` acting on a complex Hilbert space `H`:

1. **Minimal dilation space and canonical embedding (`OperatorDilation.PosOpValMeasure`)**:
- `PosOpValMeasure.NaimarkSpace`: minimal dilation Hilbert space realized as the operator-valued reproducing kernel Hilbert space `KernelRKHS Q.posSemidef_interKernel` of the intersection kernel `K(A, B) = Q(A ∩ B)`.
- `PosOpValMeasure.naimarkIsometry`: canonical isometric embedding `H →ₗᵢ[ℂ] Q.NaimarkSpace` evaluating `kernelFactor` at `Set.univ`, with `V† ∘L V = 1`.
- `PosOpValMeasure.naimarkPVM`: canonical projection-valued measure on `Q.NaimarkSpace` obtained via the non-commutative Radon–Nikodym theorem applied to the sliced intersection kernel `K_A(B₁, B₂) = Q(B₁ ∩ A ∩ B₂)`.
2. **Existence, minimality, and unitary uniqueness**:
- `PosOpValMeasure.naimark_dilation` and `PosOpValMeasure.exists_naimark_dilation`: `V† ∘L P(A) ∘L V = Q(A)` for every measurable set `A : Set X`.
- `PosOpValMeasure.naimark_minimal`: density of the cyclic span `span ℂ {P(A) (V h) | A measurable, h ∈ H}` in `Q.NaimarkSpace`.
- `PosOpValMeasure.existsUnique_unitary_of_minimal_dilation`: uniqueness of minimal Naimark dilations up to a unique unitary intertwiner.
3. **Non-vacuity witness (`PosOpValMeasure.exists_naimark_dilation_witness`)**:
- Explicit minimal Naimark dilation of the noisy binary coin-flip POVM on `EuclideanSpace ℂ (Fin 2)`.

**Main declarations**

- `OperatorDilation.PosOpValMeasure.NaimarkSpace`, `OperatorDilation.PosOpValMeasure.naimarkIsometry`, `OperatorDilation.PosOpValMeasure.naimarkIsometry_def`, `OperatorDilation.PosOpValMeasure.naimarkIsometry_apply`, `OperatorDilation.PosOpValMeasure.naimarkIsometry_adjoint_comp_naimarkIsometry`.
- `OperatorDilation.PosOpValMeasure.naimarkPVM`, `OperatorDilation.PosOpValMeasure.naimarkPVM_proj_kernelFactor`, `OperatorDilation.PosOpValMeasure.naimarkPVM_proj_naimarkIsometry`.
- `OperatorDilation.PosOpValMeasure.naimark_dilation`, `OperatorDilation.PosOpValMeasure.naimark_minimal`, `OperatorDilation.PosOpValMeasure.exists_naimark_dilation`, `OperatorDilation.PosOpValMeasure.existsUnique_unitary_of_minimal_dilation`, `OperatorDilation.PosOpValMeasure.exists_naimark_dilation_witness`.

**Literature-linked results**

- *theorem, close match* — Naimark's dilation theorem representing arbitrary POVMs as compressions of PVMs and unitary uniqueness up to minimality. (10 declarations; Stinespring 1955; Rosenberg 1982)

**Sources**: [Paulsen 2003](https://doi.org/10.1017/cbo9780511546631), *Completely Bounded Maps and Operator Algebras*; [Paulsen & Raghupathi 2016](https://doi.org/10.1017/cbo9781316219232), *An Introduction to the Theory of Reproducing Kernel Hilbert Spaces*; [Stinespring 1955](https://doi.org/10.1090/s0002-9939-1955-0069403-4), *Positive functions on C*-algebras*; [Rosenberg 1982](https://doi.org/10.2140/pjm.1982.103.135), *Quasi-isometric dilations of operator-valued measures and Grothendieck’s inequality*


### Operator-Valued Kernels, Non-Commutative Radon–Nikodym Derivatives, and Scalarization

`PaperLib.Analysis.OperatorDilation.OperatorKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorDilation/OperatorKernel.lean) · 29 public theorems · 11 definitions · 1,238 lines

This module develops positive semidefinite operator-valued kernels `K : Matrix S S (H →L[ℂ] H)`, their reproducing kernel Hilbert spaces (RKHSs), the non-commutative Radon–Nikodym theorem, canonical Kolmogorov isometries and unitary equivalences, POVM intersection kernels, and scalarization on `S × H`:

1. **Finite-section and Gram characterizations**: `OperatorDilation.posSemidef_iff_forall_fin`, `OperatorDilation.kernel_le_iff_forall_fin`, `OperatorDilation.posSemidef_conj_comp_adjoint`, `OperatorDilation.posSemidef_comp_adjoint`.
2. **RKHS factorization and non-commutative Radon–Nikodym theorem**: `OperatorDilation.KernelRKHS`, `OperatorDilation.kernelFactor`, `OperatorDilation.kernelFactor_adjoint_comp`, `OperatorDilation.kernelFactor_dense`, `OperatorDilation.existsUnique_radonNikodym_of_posSemidef`, `OperatorDilation.posSemidef_sub_iff_exists_radonNikodym`, `OperatorDilation.isSelfAdjoint_of_radonNikodym`, `OperatorDilation.radonNikodymDeriv` (with full order/positivity/uniqueness API), `OperatorDilation.kernelRKHSIsometry`, `OperatorDilation.radonNikodymDeriv_eq_adjoint_comp_of_factor`, and `OperatorDilation.kernelRKHSUnitEquiv`.
3. **POVM intersection kernels and scalarization**: `OperatorDilation.PosOpValMeasure.interKernel`, `OperatorDilation.PosOpValMeasure.posSemidef_interKernel`, `OperatorDilation.scalarizeKernel`, `OperatorDilation.posSemidef_scalarizeKernel_iff`, `OperatorDilation.posSemidef_sub_scalarizeKernel_iff`, `OperatorDilation.existsUnique_of_bounded_sesquilinear`, and `OperatorDilation.scalarizeKernelUnitEquiv`.

**Main declarations**

- `OperatorDilation.posSemidef_iff_forall_fin`, `OperatorDilation.kernel_le_iff_forall_fin`, `OperatorDilation.posSemidef_conj_comp_adjoint`, `OperatorDilation.posSemidef_comp_adjoint`.
- `OperatorDilation.KernelRKHS`, `OperatorDilation.kernelFactor`, `OperatorDilation.kernelFactor_adjoint_comp`, `OperatorDilation.kernelFactor_dense`.
- `OperatorDilation.existsUnique_radonNikodym_of_posSemidef`, `OperatorDilation.posSemidef_sub_iff_exists_radonNikodym`, `OperatorDilation.isSelfAdjoint_of_radonNikodym`, `OperatorDilation.radonNikodymDeriv`, `OperatorDilation.radonNikodymDeriv_nonneg`, `OperatorDilation.radonNikodymDeriv_le_one`, `OperatorDilation.radonNikodymDeriv_isPositive`, `OperatorDilation.isSelfAdjoint_radonNikodymDeriv`, `OperatorDilation.kernelFactor_adjoint_comp_radonNikodymDeriv`, `OperatorDilation.eq_radonNikodymDeriv`.
- `OperatorDilation.kernelRKHSIsometry`, `OperatorDilation.kernelRKHSIsometry_apply_kernelFactor`, `OperatorDilation.kernelRKHSIsometry_comp_kernelFactor`, `OperatorDilation.radonNikodymDeriv_eq_adjoint_comp_of_factor`, `OperatorDilation.kernelRKHSUnitEquiv`, `OperatorDilation.kernelRKHSUnitEquiv_apply_kernelFactor`, `OperatorDilation.existsUnique_unitary_of_kernelFactor`.
- `OperatorDilation.PosOpValMeasure.interKernel`, `OperatorDilation.PosOpValMeasure.interKernel_apply`, `OperatorDilation.PosOpValMeasure.posSemidef_interKernel`.
- `OperatorDilation.scalarizeKernel`, `OperatorDilation.scalarizeKernel_apply`, `OperatorDilation.posSemidef_scalarizeKernel_iff`, `OperatorDilation.posSemidef_sub_scalarizeKernel_iff`, `OperatorDilation.existsUnique_of_bounded_sesquilinear`, `OperatorDilation.scalarizeOpKernel`, `OperatorDilation.scalarizeOpKernel_apply`, `OperatorDilation.posSemidef_scalarizeOpKernel_iff`, `OperatorDilation.scalarizeKernelUnitEquiv`, `OperatorDilation.scalarizeKernelUnitEquiv_apply_kernelFactor`.

**Literature-linked results**

- *theorem, close match* — Finite-section PSD characterizations, noncommutative Radon-Nikodym theorem, and unitary equivalence of minimal kernel factorizations. (29 declarations; Aronszajn 1950; Carmeli, De Vito & Toigo 2006)

**Sources**: [Paulsen & Raghupathi 2016](https://doi.org/10.1017/cbo9781316219232), *An Introduction to the Theory of Reproducing Kernel Hilbert Spaces*; [Berlinet & Thomas-Agnan 2004](https://doi.org/10.1007/978-1-4419-9096-9), *Reproducing Kernel Hilbert Spaces in Probability and Statistics*; [Aronszajn 1950](https://doi.org/10.1090/s0002-9947-1950-0051437-7), *Theory of reproducing kernels*; [Carmeli, De Vito & Toigo 2006](https://doi.org/10.1142/s0219530506000838), *Vector Valued Reproducing Kernel Hilbert Spaces of Integrable Functions and Mercer Theorem*


### Positive Operator-Valued and Semispectral Measures

`PaperLib.Analysis.OperatorDilation.OperatorMeasure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorDilation/OperatorMeasure.lean) · 124 public theorems · 22 definitions · 1,459 lines

Flags: 1 formalization caveat

Unifies unnormalized operator-valued semispectral measures (`MeasureTheory.SemispectralMeasure`) and normalized positive operator-valued measures (`OperatorDilation.PosOpValMeasure`) on an arbitrary measurable space acting on a complex Hilbert space `H`.

**Main definitions**

- `MeasureTheory.SemispectralMeasure`: bundled positive operator-valued measure (not necessarily normalized) with `op`, finite diagonal measures `diag`, `diag_finite`, and `inner_op`.
- `SemispectralMeasure.instZero`, `SemispectralMeasure.instAdd`, `SemispectralMeasure.instSMulNNReal`, `SemispectralMeasure.map`, `SemispectralMeasure.conj`, `SemispectralMeasure.dirac`, `SemispectralMeasure.ofWeakCountablyAdditive`, `SemispectralMeasure.ofStrongCountablyAdditive`: cone operations, pushforward, compression, point-mass measures, and weak/strong countable-additivity constructors.
- `SemispectralMeasure.IsSupportedIn`, `SemispectralMeasure.HasCompactSupport`, `SemispectralMeasure.diagComplex`, `SemispectralMeasure.polarizedComplexMeasure`, `SemispectralMeasure.IsNormalized`, `SemispectralMeasure.IsProjValued`, `TauCeti.ProjValMeasure.toSemispectralMeasure`, `SemispectralMeasure.toProjValMeasure`.
- `OperatorDilation.PosOpValMeasure`: normalized POVM (`op Set.univ _ = ContinuousLinearMap.id`), with `PosOpValMeasure.toSemispectralMeasure`, `PosOpValMeasure.map`, `PosOpValMeasure.polarizedComplexMeasure`, `PosOpValMeasure.ofWeakCountablyAdditive`, `PosOpValMeasure.ofStrongCountablyAdditive`, `OperatorDilation.projValMeasureOfWeakCountablyAdditive`, and `TauCeti.ProjValMeasure.toPosOpValMeasure`.

**Main results**

- Positivity, self-adjointness, Loewner order and operator-norm bounds (`norm_op_le_univ`, `norm_sq_op_apply_le`, `op_le_one`, `op_norm_le_one`), finite additivity, and countable additivity (`tendsto_sum_op_of_pairwise_disjoint`, `hasSum_op_of_pairwise_disjoint`, `hasSum_inner_op_of_pairwise_disjoint`).
- Polarized complex measure sesquilinearity, Young domination (`norm_polarizedComplexMeasure_apply_le`), total-variation estimates (`polarizedComplexMeasure_variation_univ_le`), and diagonal vector-integral identification.
- Extensionality (`ext_of_diag`, `ext`, `ext_iff_diag`), spectral-measure correspondence, and a non-projective qubit witness (`OperatorDilation.exists_nonProjective_posOpValMeasure_witness`).

**Literature-linked results**

- *theorem, close match* — Positivity, Loewner bounds, countable additivity, extensionality, polarization variation estimates, PVM correspondence, and non-projective qubit POVM witness. (124 declarations; Paulsen 2003; Sz.-Nagy, Foias, Bercovici & Kérchy 2010; Holevo 2011; Stinespring 1955)

**Sources**: [Yosida 1965](https://doi.org/10.1007/978-3-642-52814-9), *Functional Analysis*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Paulsen 2003](https://doi.org/10.1017/cbo9780511546631), *Completely Bounded Maps and Operator Algebras*; [Takesaki 1979](https://doi.org/10.1007/978-1-4612-6188-9), *Theory of Operator Algebras I*; [Sz.-Nagy, Foias, Bercovici & Kérchy 2010](https://doi.org/10.1007/978-1-4419-6094-8), *Harmonic Analysis of Operators on Hilbert Space*; [Holevo 2011](https://doi.org/10.1007/978-88-7642-378-9), *Probabilistic and Statistical Aspects of Quantum Theory*; [Kaftal, Larson & Zhang 2009](https://doi.org/10.1090/s0002-9947-09-04915-0), *Operator-valued frames*; [Rosenberg 1982](https://doi.org/10.2140/pjm.1982.103.135), *Quasi-isometric dilations of operator-valued measures and Grothendieck’s inequality*; [Stinespring 1955](https://doi.org/10.1090/s0002-9939-1955-0069403-4), *Positive functions on C*-algebras*


### Parrott's Lemma and Continuity of One-Dimensional Projection Extensions

`PaperLib.Analysis.OperatorDilation.Parrott` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorDilation/Parrott.lean) · 21 public theorems · 0 definitions · 929 lines

This module develops two Hilbert-space operator-theoretic tools central to complete Pick interpolation theory over an arbitrary `RCLike 𝕜`:

1. **Positive square root intertwining and Parrott's lemma** for `2 × 2` block operators on complete Hilbert spaces `E₁, E₂, F₁, F₂`:
- `ContinuousLinearMap.comp_posSqrt_eq_posSqrt_comp`: if `0 ≤ A`, `0 ≤ B`, and `T ∘L A = B ∘L T`, then `T ∘L A.posSqrt = B.posSqrt ∘L T`, proved by applying the real continuous functional calculus commutant theorem to `blockOp A 0 0 B`.
- `ContinuousLinearMap.comp_defect_posSqrt_eq`: for any contraction `C`, `C ∘L (1 - C† ∘L C).posSqrt = (1 - C ∘L C†).posSqrt ∘L C`.
- `ContinuousLinearMap.exists_blockOp_opNorm_le_one`, `ContinuousLinearMap.exists_blockOp_opNorm_le`, `ContinuousLinearMap.exists_blockOp_opNorm_le_max`: Parrott's lemma filling the `(1, 2)` corner `B` of `blockOp A B C D`, proved via the Julia–Halmos unitary dilation factorization `blockOp K₁ 0 0 1 ∘L blockOp D_C (-C†) C D_{C†} ∘L blockOp 1 0 0 K₂` with contractions `K₁, K₂` from Douglas factorization.
- `ContinuousLinearMap.exists_blockOp_22_opNorm_le_one`, `ContinuousLinearMap.exists_blockOp_22_opNorm_le`, `ContinuousLinearMap.exists_blockOp_22_opNorm_le_max`: Parrott's lemma filling the `(2, 2)` corner `D` of `blockOp A B C D`.
- `Matrix.exists_fromBlocks_toEuclideanLin_opNorm_le_one`, `Matrix.exists_fromBlocks_22_toEuclideanLin_opNorm_le_one`: finite-dimensional matrix specializations for `Matrix.fromBlocks` with respect to the `ℓ²` operator norm.
2. **Orthogonal projection onto `M ⊔ 𝕜 ∙ v` and operator-norm continuity**:
- `Submodule.instHasOrthogonalProjectionSupSpanSingleton`, `Submodule.isClosed_sup_span_singleton`, `Submodule.completeSpace_sup_span_singleton`, `Submodule.starProjection_sup_span_singleton_eq_add`: for any subspace `M` admitting an orthogonal projection and any vector `v`, `M ⊔ 𝕜 ∙ v` is closed (hence complete in a complete Hilbert space), admits an orthogonal projection, and satisfies `(M ⊔ 𝕜 ∙ v).starProjection = M.starProjection + (𝕜 ∙ Mᗮ.starProjection v).starProjection`.
- `Submodule.tendsto_starProjection_sup_span_singleton`: if `γ` tends to `y ∉ M` along a filter `l`, then `(M ⊔ 𝕜 ∙ γ t).starProjection` converges to `(M ⊔ 𝕜 ∙ y).starProjection` in operator norm.
3. **Non-vacuity and sharpness witnesses** on `EuclideanSpace ℂ (Fin 2)`.

**Main declarations**

- `ContinuousLinearMap.posSqrt_blockOp_diag`, `ContinuousLinearMap.comp_posSqrt_eq_posSqrt_comp`, `ContinuousLinearMap.comp_defect_posSqrt_eq`: block-diagonal square roots and defect intertwining.
- `ContinuousLinearMap.opNorm_inlL_comp_add_inrL_comp_le_iff`, `ContinuousLinearMap.opNorm_comp_fstL_add_comp_sndL_le_iff`, `ContinuousLinearMap.max_opNorm_col_row_le_blockOp`: column and row operator-norm criteria.
- `ContinuousLinearMap.exists_blockOp_opNorm_le_one`, `ContinuousLinearMap.exists_blockOp_opNorm_le`, `ContinuousLinearMap.exists_blockOp_opNorm_le_max`, `ContinuousLinearMap.exists_blockOp_22_opNorm_le_one`, `ContinuousLinearMap.exists_blockOp_22_opNorm_le`, `ContinuousLinearMap.exists_blockOp_22_opNorm_le_max`: Parrott's lemma for bounded operators.
- `Matrix.exists_fromBlocks_toEuclideanLin_opNorm_le_one`, `Matrix.exists_fromBlocks_22_toEuclideanLin_opNorm_le_one`: finite-dimensional matrix versions of Parrott's lemma.
- `Submodule.instHasOrthogonalProjectionSupSpanSingleton`, `Submodule.isClosed_sup_span_singleton`, `Submodule.completeSpace_sup_span_singleton`, `Submodule.starProjection_sup_span_singleton_eq_add`, `Submodule.tendsto_starProjection_sup_span_singleton`: orthogonal projection onto `M ⊔ 𝕜 ∙ v` and its operator-norm continuity away from `M`.
- `ContinuousLinearMap.exists_parrott_completion_ne_zero_complex_fin_two`, `ContinuousLinearMap.exists_no_parrott_completion_complex_fin_two`, `Submodule.exists_not_tendsto_starProjection_sup_span_complex_fin_two`: non-vacuity and sharpness witnesses on `EuclideanSpace ℂ (Fin 2)`.

**Literature-linked results**

- *theorem, close match* — Square-root intertwining, defect-square-root identities, and Parrott's 2x2 block-operator contractive corner completion lemma. (21 declarations; Parrott 1978; Ball, Li, Timotin & Trent 1999)

**Sources**: [Foias & Frazho 1990](https://doi.org/10.1007/978-3-0348-7712-1), *The Commutant Lifting Approach to Interpolation Problems*; [Foias, Frazho, Gohberg & Kaashoek 1998](https://doi.org/10.1007/978-3-0348-8791-5), *Metric Constrained Interpolation, Commutant Lifting and Systems*; [Parrott 1978](https://doi.org/10.1016/0022-1236(78)90060-5), *On a quotient norm and the Sz.-Nagy-Foiaş lifting theorem*; [Ball, Li, Timotin & Trent 1999](https://doi.org/10.1512/iumj.1999.48.1708), *A commutant lifting theorem on the polydisc*


### Polydisc Agler Decompositions and Lurking-Isometry Colligation Realizations

`PaperLib.Analysis.OperatorDilation.PolydiscModel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorDilation/PolydiscModel.lean) · 59 public theorems · 22 definitions · 1,474 lines

Develops the operator-theoretic decomposition and colligation realization framework for holomorphic contractions and the Schur--Agler class on the open unit polydisc `polydisc d` in `ℂ^d` under standard Lean axioms:

1. **Schur class, polydisc power-series calculus, Schur--Agler class, and inner functions**: `IsSchurOn`, `polydiscCalc`, `IsSchurAgler`, `distinguishedTorus`, `torusMeasure`, `IsPolydiscInner`, and `IsOperatorInner`.
2. **Orthogonal decompositions, Agler decompositions, and colligation realizations**: `aglerTupleOp`, `OrthogonalDecomp`, `PolydiscAglerDecomp`, `colligationCLM`, `PolydiscRealization`, `PolydiscUnitaryRealization`, the contractive lurking-isometry realization, Halmos unitary enlargement (`0 < d`), the converse colligation construction, operator-inner tuple witnesses, and sharpness of `0 < d` at `d = 0`.

**Main declarations**

- `OperatorDilation.IsSchurOn`, `OperatorDilation.polydiscCalc`, `OperatorDilation.IsSchurAgler`
- `OperatorDilation.distinguishedTorus`, `OperatorDilation.torusMeasure`, `OperatorDilation.IsPolydiscInner`, `OperatorDilation.IsOperatorInner`
- `OperatorDilation.aglerTupleOp`, `OperatorDilation.OrthogonalDecomp`, `OperatorDilation.PolydiscAglerDecomp`, `OperatorDilation.EnlargedModelSpace`
- `OperatorDilation.colligationCLM`, `OperatorDilation.PolydiscRealization`, `OperatorDilation.PolydiscUnitaryRealization`
- `OperatorDilation.PolydiscAglerDecomp.nonempty_polydiscRealization`, `OperatorDilation.PolydiscAglerDecomp.exists_enlarged_polydiscUnitaryRealization`, `OperatorDilation.PolydiscAglerDecomp.ofIsometryColligation`
- `OperatorDilation.isOperatorInner_aglerTupleOp`, `OperatorDilation.not_nonempty_polydiscAglerDecomp_zero_dim_zero`
- Agler, *Operator Theory: Advances and Applications* 48 (1990, 47--66; Agler and McCarthy, *Pick Interpolation and Hilbert Function Spaces*, AMS, 2002, Chapter 11):
- `\label{def:pm-schur-agler-inner}`: `OperatorDilation.IsSchurOn`, `OperatorDilation.polydiscCalc`, `OperatorDilation.IsSchurAgler`, `OperatorDilation.distinguishedTorus`, `OperatorDilation.torusMeasure`, `OperatorDilation.IsPolydiscInner`, `OperatorDilation.IsOperatorInner`.
- `\label{prop:pm-polydisc-calc}`: `OperatorDilation.summable_polydiscCalc`, `OperatorDilation.hasSum_polydiscCalc`, `OperatorDilation.polydiscCalc_smul_one`, `OperatorDilation.polydiscCalc_conj_diagOp`, `OperatorDilation.IsSchurAgler.isSchurOn_polydisc`.
- `\label{def:pm-agler-colligation}`: `OperatorDilation.aglerTupleOp`, `OperatorDilation.OrthogonalDecomp`, `OperatorDilation.PolydiscAglerDecomp`, `OperatorDilation.colligationCLM`, `OperatorDilation.PolydiscRealization`, `OperatorDilation.PolydiscUnitaryRealization`.
- `\label{thm:pm-lurking-isometry-realization}`: `OperatorDilation.PolydiscAglerDecomp.diag_eq`, `OperatorDilation.PolydiscAglerDecomp.isSchurOn`, `OperatorDilation.PolydiscRealization.transfer_eq`, `OperatorDilation.PolydiscAglerDecomp.nonempty_polydiscRealization`, `OperatorDilation.PolydiscAglerDecomp.exists_enlarged_polydiscUnitaryRealization`, `OperatorDilation.PolydiscAglerDecomp.ofIsometryColligation`.
- `\label{prop:pm-witnesses}`: `OperatorDilation.isOperatorInner_aglerTupleOp`, `OperatorDilation.not_nonempty_polydiscAglerDecomp_zero_dim_zero`.

**Literature-linked results**

- *theorem, close match* — Lurking-isometry realization, Halmos unitary colligation enlargement, and converse transfer-function Agler decompositions. (59 declarations; Ball & Trent 1998; Curto & Vasilescu 1995)

**Sources**: [Agler & McCarthy 2002](https://doi.org/10.1090/gsm/044), *Pick Interpolation and Hilbert Function Spaces*; [Agler, McCarthy & Young 2020](https://doi.org/10.1017/9781108751292), *Operator Analysis*; [Ball & Trent 1998](https://doi.org/10.1006/jfan.1998.3278), *Unitary Colligations, Reproducing Kernel Hilbert Spaces, and Nevanlinna–Pick Interpolation in Several Variables*; [Curto & Vasilescu 1995](https://doi.org/10.1512/iumj.1995.44.2005), *Standard operator models in the polydisc, II*


### Product Positive Operator-Valued Measures

`PaperLib.Analysis.OperatorDilation.ProductOperatorMeasure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorDilation/ProductOperatorMeasure.lean) · 8 public theorems · 5 definitions · 772 lines

This module constructs the unique product positive operator-valued measure `Q₁.prod Q₂` on `(X₁ × X₂, MeasurableSpace.prod)` acting on the completed Hilbert tensor product `UniformSpace.Completion (H₁ ⊗[ℂ] H₂)`, together with its rectangle evaluation, Fubini integral formula, uniqueness, coordinate marginals, and isometric compression.

**Main declarations**

- `OperatorDilation.PosOpValMeasure.prod`: product POVM `Q₁ ⊗ Q₂` on `UniformSpace.Completion (H₁ ⊗[ℂ] H₂)`.
- `OperatorDilation.PosOpValMeasure.prod_op_prod`: evaluation on measurable rectangles `(Q₁.prod Q₂).op (A ×ˢ B) _ = (Q₁.op A hA).completionTensor (Q₂.op B hB)`.
- `OperatorDilation.PosOpValMeasure.polarizedComplexMeasure_prod_coe_tmul`: product complex measure identity on pure tensors.
- `OperatorDilation.PosOpValMeasure.inner_prod_op_coe_tmul_eq_integral`: iterated Fubini integral formula for pure-tensor matrix elements of `Q₁.prod Q₂`.
- `OperatorDilation.PosOpValMeasure.prod_unique`: uniqueness of `Q₁.prod Q₂` from its values on measurable rectangles.
- `OperatorDilation.PosOpValMeasure.prod_map_fst`, `OperatorDilation.PosOpValMeasure.prod_map_snd`: first and second coordinate pushforward marginals of `Q₁.prod Q₂`.
- `OperatorDilation.PosOpValMeasure.compress`: isometric compression `V† ∘L Q(·) ∘L V` of a POVM.

**Literature-linked results**

- *theorem, close match* — Measurable-rectangle evaluation, uniqueness, Fubini integration, and coordinate marginals of product POVMs. (8 declarations; Rosenberg 1982; Bartle, Dunford & Schwartz 1955)

**Sources**: [Ryan 2002](https://doi.org/10.1007/978-1-4471-3903-4), *Introduction to Tensor Products of Banach Spaces*; [Takesaki 1979](https://doi.org/10.1007/978-1-4612-6188-9), *Theory of Operator Algebras I*; [Rosenberg 1982](https://doi.org/10.2140/pjm.1982.103.135), *Quasi-isometric dilations of operator-valued measures and Grothendieck’s inequality*; [Bartle, Dunford & Schwartz 1955](https://doi.org/10.4153/cjm-1955-032-1), *Weak Compactness and Vector Measures*


### Product Projection-Valued Measures and Bipartite Naimark Dilations

`PaperLib.Analysis.OperatorDilation.ProductProjectionMeasure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorDilation/ProductProjectionMeasure.lean) · 12 public theorems · 5 definitions · 671 lines

This module constructs the unique product projection-valued measure `P₁.prod P₂` on `(X₁ × X₂, MeasurableSpace.prod)` acting on the completed Hilbert tensor product `UniformSpace.Completion (H₁ ⊗[ℂ] H₂)` and establishes tensor-product compatibility and minimality preservation for bipartite Naimark dilations:

1. **Product PVM and coordinate factor PVMs (`TauCeti.ProjValMeasure`)**:
- `ProjValMeasure.prod`: product PVM `P₁ ⊗ P₂` on `Completion (H₁ ⊗[ℂ] H₂)`.
- `ProjValMeasure.prod_proj_prod`, `ProjValMeasure.prod_unique`: evaluation on measurable rectangles `(P₁.proj A hA).completionTensor (P₂.proj B hB)` and uniqueness.
- `ProjValMeasure.prodFst`, `ProjValMeasure.prodSnd`, `ProjValMeasure.prodFst_proj_mul_prodSnd_proj`, `ProjValMeasure.prodFst_proj_comm_prodSnd_proj`, `ProjValMeasure.prod_map_fst`, `ProjValMeasure.prod_map_snd`: commuting factor PVMs `P₁(A) ⊗̂ 1` and `1 ⊗̂ P₂(B)` and their pushforward identifications.
2. **Bipartite Naimark dilation compatibility and minimality (`OperatorDilation.PosOpValMeasure`)**:
- `PosOpValMeasure.prod_dilation_compat`: if `(K₁, V₁, P₁)` dilates `Q₁` and `(K₂, V₂, P₂)` dilates `Q₂`, then `(Completion (K₁ ⊗[ℂ] K₂), V₁.completionTensor V₂, P₁.prod P₂)` dilates `Q₁.prod Q₂`.
- `PosOpValMeasure.prod_dilation_minimal`: preservation of dense cyclic spans under tensor products of minimal Naimark dilations.
3. **Bipartite qubit witness (`OperatorDilation.exists_bipartite_qubit_povm_prod_witness`)**:
- Explicit non-projective, non-scalar product POVM `Q₁.prod P₂.toPosOpValMeasure` on `EuclideanSpace ℂ (Fin 2)` together with its tensor-product Naimark dilation.

**Main declarations**

- `TauCeti.ProjValMeasure.prod`, `TauCeti.ProjValMeasure.toPosOpValMeasure_prod`, `TauCeti.ProjValMeasure.prod_proj_prod`, `TauCeti.ProjValMeasure.prod_unique`.
- `TauCeti.ProjValMeasure.prodFst`, `TauCeti.ProjValMeasure.prodFst_proj`, `TauCeti.ProjValMeasure.prodSnd`, `TauCeti.ProjValMeasure.prodSnd_proj`, `TauCeti.ProjValMeasure.prodFst_proj_mul_prodSnd_proj`, `TauCeti.ProjValMeasure.prodFst_proj_comm_prodSnd_proj`, `TauCeti.ProjValMeasure.prod_map_fst`, `TauCeti.ProjValMeasure.prod_map_snd`.
- `OperatorDilation.PosOpValMeasure.prod_dilation_compat`, `OperatorDilation.PosOpValMeasure.prod_dilation_minimal`, `OperatorDilation.exists_bipartite_qubit_povm_prod_witness`.

**Literature-linked results**

- *theorem, close match* — Rectangle multiplicativity, uniqueness, and bipartite Naimark dilation compatibility with tensor products. (12 declarations; Stinespring 1955; Rosenberg 1982)

**Sources**: [Weidmann 1980](https://doi.org/10.1007/978-1-4612-6027-1), *Linear Operators in Hilbert Spaces*; [Conway 1985](https://doi.org/10.1007/978-1-4757-3828-5), *A Course in Functional Analysis*; [Stinespring 1955](https://doi.org/10.1090/s0002-9939-1955-0069403-4), *Positive functions on C*-algebras*; [Rosenberg 1982](https://doi.org/10.2140/pjm.1982.103.135), *Quasi-isometric dilations of operator-valued measures and Grothendieck’s inequality*


### Q-Isometries and the Douglas–Vigier Existence Theorem

`PaperLib.Analysis.OperatorDilation.QIsometry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorDilation/QIsometry.lean) · 30 public theorems · 4 definitions · 724 lines

This module develops $Q$-isometries for bounded linear operators on Hilbert spaces over an arbitrary `RCLike 𝕜` and proves the fixed-point / Douglas–Vigier existence theorem for expansive operators (`ContinuousLinearMap.exists_qIsometry_ge_of_expansive`) and its corollary for expansive $m$-concave operators (`ContinuousLinearMap.IsMConcave.exists_qIsometry_ge_betaOp_pred`):

1. **`Q`-isometries (`ContinuousLinearMap.IsQIsometry`)**: an operator `T : H →L[𝕜] H` is a `Q`-isometry if `0 ≤ Q` in the Loewner order and `T† ∘L Q ∘L T = Q`. We establish the basic API (`isQIsometry_def`, `isQIsometry_iff`, `IsQIsometry.nonneg`, `IsQIsometry.isSelfAdjoint`, `IsQIsometry.adjoint_conj_eq`, `IsQIsometry.pow_adjoint_conj_eq`, `IsQIsometry.inner_apply`, `isQIsometry_iff_inner`, `IsQIsometry.norm_posSqrt_apply`, `isQIsometry_iff_norm_posSqrt`, `IsQIsometry.ker_posSqrt_invariant`, `IsQIsometry.ker_invariant`, `isQIsometry_one_iff_isometry`, `isQIsometry_zero`, `IsQIsometry.conj`, `isQIsometry_conj_iff`).
2. **Douglas–Vigier fixed-point existence** (`ContinuousLinearMap.exists_qIsometry_ge_of_expansive`, `ContinuousLinearMap.IsMConcave.exists_qIsometry_ge_betaOp_pred`): if `T : H →L[𝕜] H` is expansive (`∀ x, ‖x‖ ≤ ‖T x‖`) and `Δ : H →L[𝕜] H` satisfies `0 ≤ Δ` and `T† ∘L Δ ∘L T ≤ Δ`, then iterating Douglas contraction factorization yields a monotone sequence converging in the strong operator topology (by Vigier's theorem) to a `Q`-isometry `Q` satisfying `Δ ≤ Q ≤ ((‖Δ‖ : ℝ) : 𝕜) • 1`. In particular, when `T` is expansive and $m$-concave (`1 ≤ m`), Gu's theorem supplies such a `Q`-isometric majorant for `T.betaOp (m - 1)`.
3. **Concrete witnesses**: an infinite-dimensional positive witness on `lp (fun _ : ℕ ↦ 𝕜) 2` constructed from a rank-1 perturbed unilateral shift, and a finite-dimensional sharpness witness on `EuclideanSpace 𝕜 (Fin 2)` showing that `T† ∘L Δ ∘L T ≤ Δ` cannot be omitted.

**Main declarations**

- `ContinuousLinearMap.IsQIsometry`, `ContinuousLinearMap.isQIsometry_def`, `ContinuousLinearMap.isQIsometry_iff`, `ContinuousLinearMap.IsQIsometry.nonneg`, `ContinuousLinearMap.IsQIsometry.isSelfAdjoint`, `ContinuousLinearMap.IsQIsometry.adjoint_conj_eq`, `ContinuousLinearMap.IsQIsometry.pow_adjoint_conj_eq`, `ContinuousLinearMap.IsQIsometry.inner_apply`, `ContinuousLinearMap.isQIsometry_iff_inner`, `ContinuousLinearMap.IsQIsometry.norm_posSqrt_apply`, `ContinuousLinearMap.isQIsometry_iff_norm_posSqrt`, `ContinuousLinearMap.IsQIsometry.ker_posSqrt_invariant`, `ContinuousLinearMap.IsQIsometry.ker_invariant`, `ContinuousLinearMap.isQIsometry_one_iff_isometry`, `ContinuousLinearMap.isQIsometry_zero`, `ContinuousLinearMap.IsQIsometry.conj`, `ContinuousLinearMap.isQIsometry_conj_iff`.
- `ContinuousLinearMap.exists_qIsometry_ge_of_expansive`, `ContinuousLinearMap.IsMConcave.exists_qIsometry_ge_betaOp_pred`.
- `ContinuousLinearMap.perturbedShiftLp`, `ContinuousLinearMap.perturbedShiftLp_def`, `ContinuousLinearMap.perturbedShiftLp_apply`, `ContinuousLinearMap.coordZeroProjLp`, `ContinuousLinearMap.coordZeroProjLp_def`, `ContinuousLinearMap.perturbedShiftQOpLp`, `ContinuousLinearMap.perturbedShiftQOpLp_def`, `ContinuousLinearMap.exists_qIsometry_perturbedShift_witness`, `ContinuousLinearMap.eq_zero_of_isQIsometry_two_smul_one`, `ContinuousLinearMap.exists_no_nonzero_qIsometry_two_smul_one`.

**Literature-linked results**

- *theorem, close match* — Douglas-Vigier fixed-point existence theorem for Q-isometric majorants of expansive and m-concave operators via Vigier's SOT limit. (30 declarations; Badea & Suciu 2018; Agler & Stankus 1995)

**Sources**: [Conway 1991](https://doi.org/10.1090/surv/036), *The Theory of Subnormal Operators*; [Conway 1999](https://doi.org/10.1090/gsm/021), *A Course in Operator Theory*; [Badea & Suciu 2018](https://doi.org/10.1016/j.jmaa.2018.12.002), *The Cauchy dual and 2-isometric liftings of concave operators*; [Agler & Stankus 1995](https://doi.org/10.1007/bf01222016), *m-Isometric transformations of Hilbert space, I*


### Knese's Sum-of-Squares Theorem and Finite-Dimensional Realization for Rational Inner Functions

`PaperLib.Analysis.OperatorDilation.RationalInner` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorDilation/RationalInner.lean) · 6 public theorems · 3 definitions · 955 lines

Establishes Knese's Theorem 2.9 (*Publicacions Matemàtiques* 55(2) (2011), 343--357) for rational inner functions on `polydisc d` admitting an Agler decomposition, together with finite-dimensional unitary realization without state-space enlargement, under standard Lean axioms.

**Main declarations**

- `OperatorDilation.PolydiscAglerDecomp.nonempty_polydiscUnitaryRealization_of_finiteDimensional`
- `OperatorDilation.exists_finiteDimensional_polydiscAglerDecomp_of_sum_of_squares`
- `OperatorDilation.PolydiscAglerDecomp.exists_sum_of_squares_of_rationalInner`
- `PolydiscAglerDecomp.exists_finiteDimensional_unitaryRealization_of_rationalInner`
- `OperatorDilation.coord_exists_sum_of_squares_and_unitaryRealization`
- `OperatorDilation.const_one_exists_sum_of_squares_and_zeroDimensional_unitaryRealization`

**Literature-linked results**

- *theorem, close match* — Knese's sum-of-squares and finite-dimensional unitary colligation realization theorems for Schur-Agler rational inner functions. (6 declarations; Knese 2011; Knese 2011)

**Sources**: [Agler & McCarthy 2002](https://doi.org/10.1090/gsm/044), *Pick Interpolation and Hilbert Function Spaces*; [Agler, McCarthy & Young 2020](https://doi.org/10.1017/9781108751292), *Operator Analysis*; [Knese 2011](https://doi.org/10.5565/publmat_55211_04), *Rational inner functions in the Schur-Agler class of the polydisk*; [Knese 2011](https://doi.org/10.1090/s0002-9939-2011-10975-4), *Schur-Agler class rational inner functions on the tridisk*


### Unitary $\rho$-Dilations and Class $\mathcal{C}_\rho$

`PaperLib.Analysis.OperatorDilation.RhoDilation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorDilation/RhoDilation.lean) · 15 public theorems · 5 definitions · 647 lines

This module develops the Sz.-Nagy--Foiaș theory of unitary $\rho$-dilations and the operator classes $\mathcal{C}_\rho$ (`[SFB+10, Section I.11]`, `[Sz.-Nagy53]`) for bounded linear operators on complex Hilbert spaces:

1. **Unitary $\rho$-dilations and the polynomial dilation identity**: for $\rho \in \mathbb{R}$, `OperatorDilation.IsUnitaryRhoDilation ρ T I U` asserts that `T ^ n = ρ • ((U ^ n).compression I)` for every `n ≥ 1`, and `OperatorDilation.isUnitaryRhoDilation_iff_poly_dilation` characterizes this relation by the polynomial dilation identity `f(T) + ((ρ - 1) f(0)) • 1 = ρ • (f(U).compression I)` for all `f : Polynomial ℂ`.
2. **Class $\mathcal{C}_\rho$**: `OperatorDilation.IsClassCRho ρ T` asserts `0 < ρ` together with the existence of a complex Hilbert space `K : Type u`, linear isometry `I : H →ₗᵢ[ℂ] K`, and unitary `U : K ≃ₗᵢ[ℂ] K` forming a unitary $\rho$-dilation of `T`, with polynomial characterization `OperatorDilation.isClassCRho_iff_poly_dilation`.
3. **Norm bounds, class $\mathcal{C}_1$, and the zero operator**: every operator `T` in class $\mathcal{C}_\rho$ satisfies `‖T ^ n‖ ≤ ρ` for `1 ≤ n` (`OperatorDilation.IsClassCRho.norm_pow_le`) and `‖T‖ ≤ ρ` (`OperatorDilation.IsClassCRho.norm_le`); `OperatorDilation.isClassCRho_one_iff` identifies class $\mathcal{C}_1$ with contractions `‖T‖ ≤ 1` via Sz.-Nagy's unitary dilation theorem `OperatorDilation.szNagy_unitary_dilation`; and `OperatorDilation.isClassCRho_zero` places `0` in class $\mathcal{C}_\rho$ for every `0 < ρ` using the bilateral shift on `ℓ²(ℤ, H)`.
4. **Concrete `[Nontrivial]` witnesses**: on `EuclideanSpace ℂ (Fin 2)`, scaled upper Jordan shifts `(ρ : ℂ) • upperShift` (`1 < ρ`) provide nilpotent non-contraction witnesses in $\mathcal{C}_\rho \setminus \bigcup_{0 < \rho' < \rho} \mathcal{C}_{\rho'}$ via the bilateral right shift on `ℓ²(ℤ, ℂ)`, alongside positive (`(1 / 2 : ℂ) • 1 ∈ C_1`) and negative (`(2 : ℂ) • 1 ∉ C_1`) witnesses.

**Main declarations**

- `OperatorDilation.IsUnitaryRhoDilation`, `OperatorDilation.isUnitaryRhoDilation_def`, `OperatorDilation.isUnitaryRhoDilation_iff`, `OperatorDilation.IsUnitaryRhoDilation.pow_eq`, `OperatorDilation.IsUnitaryRhoDilation.poly_dilation`, `OperatorDilation.isUnitaryRhoDilation_iff_poly_dilation`.
- `OperatorDilation.IsClassCRho`, `OperatorDilation.isClassCRho_def`, `OperatorDilation.IsClassCRho.pos`, `OperatorDilation.IsClassCRho.exists_poly_dilation`, `OperatorDilation.isClassCRho_iff_poly_dilation`.
- `OperatorDilation.IsClassCRho.norm_pow_le`, `OperatorDilation.IsClassCRho.norm_le`, `OperatorDilation.isClassCRho_one_iff`, `OperatorDilation.isClassCRho_zero`.
- `OperatorDilation.exists_isClassCRho_nilpotent_noncontraction_witness`, `OperatorDilation.exists_isClassCRho_one_and_not_witness`.

**Literature-linked results**

- *theorem, close match* — Polynomial rho-dilation characterization and operator-norm bounds for C_rho contractions. (15 declarations; Schäffer 1955; Paulsen 1984)

**Sources**: [Sz.-Nagy, Foias, Bercovici & Kérchy 2010](https://doi.org/10.1007/978-1-4419-6094-8), *Harmonic Analysis of Operators on Hilbert Space*; [Halmos 1982](https://doi.org/10.1007/978-1-4684-9330-6), *A Hilbert Space Problem Book*; [Schäffer 1955](https://doi.org/10.1090/s0002-9939-1955-0068740-7), *On unitary dilations of contractions*; [Paulsen 1984](https://doi.org/10.1016/0022-1236(84)90014-4), *Every completely polynomially bounded operator is similar to a contraction*


### Row Contractions, Row Isometries, and the Frazho–Bunce–Popescu Dilation Theorem

`PaperLib.Analysis.OperatorDilation.RowContraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorDilation/RowContraction.lean) · 46 public theorems · 12 definitions · 847 lines

This module develops multivariable noncommutative dilation theory for finite families of bounded linear operators on a Hilbert space over an arbitrary `RCLike 𝕜`:

1. **Column contractions and the column operator**: `OperatorDilation.IsColumnContraction`, characterizing `∑ i, (B i)† ∘L B i ≤ 1` via the operator norm `‖columnOp B‖ ≤ 1` of the column operator `columnOp B : H →L[𝕜] PiLp 2 (fun _ : ι ↦ H)` and via the quadratic sum bound `∀ x, ∑ i, ‖B i x‖ ^ 2 ≤ ‖x‖ ^ 2`, together with `‖B i‖ ≤ 1` and positivity of the defect operator `1 - columnOp B ∘L (columnOp B)†`.
2. **Row isometries with orthogonal ranges**: `OperatorDilation.IsRowIsometry`, requiring each `S i` to be an isometry with `(S i)† ∘L S j = 0` for `i ≠ j`, and its characterization `(S i)† ∘L S j = if i = j then 1 else 0`.
3. **Word operators on `FreeMonoid ι`**: `OperatorDilation.wordOp` (the monoid homomorphism `FreeMonoid.lift S`) and word reversal `OperatorDilation.wordRev`, together with the intertwining and compression identities `OperatorDilation.wordOp_reverse_adjoint` and `OperatorDilation.adjoint_comp_wordOp_comp_of_isometry`.
4. **Explicit Frazho–Bunce–Popescu isometric dilation**: the Hilbert space `OperatorDilation.RowDilationSpace`, the canonical isometric embedding `OperatorDilation.rowDilationEmbed`, the explicit row-isometric shift coextension `OperatorDilation.rowDilationShift`, the existential theorem `OperatorDilation.frazhoBuncePopescu_dilation`, and the converse necessity theorem `OperatorDilation.isColumnContraction_of_isRowIsometry_coextension`.
5. **Witnesses**: a concrete `ℂ`-scalar `Fin 2` column contraction `(1 / 2) • 1` admitting a row-isometric coextension, and the sharpness counterexample `B 0 = 1, B 1 = 1` failing `IsColumnContraction` and admitting no row-isometric coextension.

**Main declarations**

- `OperatorDilation.IsColumnContraction`, `OperatorDilation.columnOp`, `OperatorDilation.norm_sq_columnOp`, `OperatorDilation.isColumnContraction_iff_opNorm_le_one`, `OperatorDilation.isColumnContraction_iff_sum_norm_sq_le`, `OperatorDilation.IsColumnContraction.opNorm_le_one`, `OperatorDilation.IsColumnContraction.one_sub_columnOp_comp_adjoint_nonneg`.
- `OperatorDilation.IsRowIsometry`, `OperatorDilation.isRowIsometry_iff_adjoint_comp`, `OperatorDilation.IsRowIsometry.adjoint_comp_self`, `OperatorDilation.IsRowIsometry.adjoint_comp_ne`, `OperatorDilation.IsRowIsometry.inner_apply_ne`.
- `OperatorDilation.wordOp`, `OperatorDilation.wordRev`, `OperatorDilation.wordRev_mul_of`, `OperatorDilation.wordOp_reverse_adjoint`, `OperatorDilation.adjoint_comp_wordOp_comp_of_isometry`.
- `OperatorDilation.RowDilationSpace`, `OperatorDilation.rowDilationEmbed`, `OperatorDilation.rowDilationShift`, `OperatorDilation.isRowIsometry_rowDilationShift`, `OperatorDilation.rowDilationShift_adjoint_comp_embed`, `OperatorDilation.frazhoBuncePopescu_dilation`, `OperatorDilation.isColumnContraction_of_isRowIsometry_coextension`.
- `OperatorDilation.isColumnContraction_half_finTwo_witness`, `OperatorDilation.exists_rowIsometry_coextension_half_finTwo_witness`, `OperatorDilation.not_isColumnContraction_one_finTwo_witness`, `OperatorDilation.not_exists_rowIsometry_coextension_one_finTwo_witness`.

**Literature-linked results**

- *theorem, close match* — Explicit Frazho-Bunce-Popescu noncommutative row-isometric dilation theorem and uniqueness up to unitary equivalence. (46 declarations; Popescu 1989; Davidson & Le 2010)

**Sources**: [Pisier 2003](https://doi.org/10.1017/cbo9781107360235), *Introduction to Operator Space Theory*; [Sz.-Nagy, Foias, Bercovici & Kérchy 2010](https://doi.org/10.1007/978-1-4419-6094-8), *Harmonic Analysis of Operators on Hilbert Space*; [Popescu 1989](https://doi.org/10.1090/s0002-9947-1989-0972704-3), *Isometric dilations for infinite sequences of noncommuting operators*; [Davidson & Le 2010](https://doi.org/10.1112/blms/bdq016), *Commutant lifting for commuting row contractions*


### Isometric Lifts, Schäffer's Minimal Isometric Lift, and Parrott's Completion Theorem

`PaperLib.Analysis.OperatorDilation.SchafferLift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorDilation/SchafferLift.lean) · 29 public theorems · 10 definitions · 879 lines

This module develops the single-operator Sz.-Nagy–Foias isometric lift theory, Schäffer's canonical minimal isometric lift, uniqueness of minimal isometric lifts up to unitary equivalence, and Parrott's $2 \times 2$ contraction completion theorem on complex Hilbert spaces:

1. **Isometric lifts and minimal reducing subspaces**: `OperatorDilation.IsIsometricLift`, `OperatorDilation.IsMinimalIsometricLift`, `OperatorDilation.minimalSubspace`, and restriction to the minimal reducing subspace (`OperatorDilation.minimalLiftOp`, `OperatorDilation.minimalLiftEmbed`, `OperatorDilation.isMinimalIsometricLift_minimalLift`).
2. **Schäffer's minimal isometric lift and unitary uniqueness**: `OperatorDilation.schafferEmbed`, `OperatorDilation.schafferIsometricLift`, `OperatorDilation.isMinimalIsometricLift_schafferIsometricLift`, and `OperatorDilation.existsUnique_unitary_between_minimalIsometricLifts`.
3. **Parrott's $2 \times 2$ contraction completion theorem**: `OperatorDilation.parrott_twoByTwo_contraction_completion` via Douglas's domain factorization, alongside the concrete witness `OperatorDilation.parrott_completion_euclideanSpace_fin_two_witness`.

**Main declarations**

- `OperatorDilation.IsIsometricLift`, `OperatorDilation.IsMinimalIsometricLift`, `OperatorDilation.minimalSubspace`, `OperatorDilation.minimalLiftOp`, `OperatorDilation.minimalLiftEmbed`, `OperatorDilation.isMinimalIsometricLift_minimalLift`.
- `OperatorDilation.schafferEmbed`, `OperatorDilation.schafferIsometricLift`, `OperatorDilation.isMinimalIsometricLift_schafferIsometricLift`, `OperatorDilation.existsUnique_unitary_between_minimalIsometricLifts`.
- `OperatorDilation.parrott_twoByTwo_contraction_completion`.
- `OperatorDilation.parrott_completion_euclideanSpace_fin_two_witness`.

**Literature-linked results**

- *theorem, close match* — Schaffer's explicit minimal isometric lift construction, unitary uniqueness, and Parrott's 2x2 contraction completion theorem. (29 declarations; Schäffer 1955; Parrott 1978)

**Sources**: [Sz.-Nagy, Foias, Bercovici & Kérchy 2010](https://doi.org/10.1007/978-1-4419-6094-8), *Harmonic Analysis of Operators on Hilbert Space*; [Foias & Frazho 1990](https://doi.org/10.1007/978-3-0348-7712-1), *The Commutant Lifting Approach to Interpolation Problems*; [Schäffer 1955](https://doi.org/10.1090/s0002-9939-1955-0068740-7), *On unitary dilations of contractions*; [Parrott 1978](https://doi.org/10.1016/0022-1236(78)90060-5), *On a quotient norm and the Sz.-Nagy-Foiaş lifting theorem*


### Schur--Agler Realization, Bidisc Ando Theorem, and Hilbert-Space Weak Compactness

`PaperLib.Analysis.OperatorDilation.SchurAglerRealization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorDilation/SchurAglerRealization.lean) · 14 public theorems · 9 definitions · 1,480 lines

Proves Agler's representation and unitary realization theorem for `IsSchurAgler` on `polydisc d` (`0 < d`), Ando's inequality on the bidisc (`d = 2`), and weak sequential compactness of bounded sequences in separable complex Hilbert spaces, all under standard Lean axioms.

**Main declarations**

- `OperatorDilation.exists_subseq_weaklyConvergent_of_bounded`, `OperatorDilation.tendsto_norm_of_weak_and_norm`, `OperatorDilation.PolydiscAglerDecomp.isSchurAgler`
- `OperatorDilation.IsSchurAgler.exists_separable_polydiscAglerDecomp`, `OperatorDilation.IsSchurAgler.exists_separable_unitaryRealization`, `OperatorDilation.isSchurAgler_iff_exists_polydiscAglerDecomp`, `OperatorDilation.isSchurAgler_iff_exists_separable_polydiscAglerDecomp`, `OperatorDilation.isSchurAgler_iff_exists_unitaryRealization`
- `OperatorDilation.norm_polydiscCalc_le_of_norm_le_two`, `OperatorDilation.IsSchurOn.isSchurAgler_two`, `OperatorDilation.isSchurAgler_two_iff_isSchurOn`
- `OperatorDilation.witness_coord_zero_bidisc_unitaryRealization`, `OperatorDilation.witness_const_two_ando_not_schurAgler`, `OperatorDilation.witness_tridisc_prod_isSchurAgler`

**Literature-linked results**

- *theorem, close match* — Agler Schur-Agler realization equivalence on polydiscs, separable-model reduction, Ando bidisc inequality, and Hilbert weak compactness. (14 declarations; Ball & Trent 1998; Agler & Young 1999; Barik, Das, Haria & Sarkar 2018)

**Sources**: [Agler & McCarthy 2002](https://doi.org/10.1090/gsm/044), *Pick Interpolation and Hilbert Function Spaces*; [Agler, McCarthy & Young 2020](https://doi.org/10.1017/9781108751292), *Operator Analysis*; [Ball & Trent 1998](https://doi.org/10.1006/jfan.1998.3278), *Unitary Colligations, Reproducing Kernel Hilbert Spaces, and Nevanlinna–Pick Interpolation in Several Variables*; [Agler & Young 1999](https://doi.org/10.1006/jfan.1998.3362), *A Commutant Lifting Theorem for a Domain in C2 and Spectral Interpolation*; [Barik, Das, Haria & Sarkar 2018](https://doi.org/10.1090/tran/7676), *Isometric dilations and von Neumann inequality for a class of tuples in the polydisc*


### Skew-Commuting Unitary Extensions and Coextensions

`PaperLib.Analysis.OperatorDilation.SkewCommutingExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorDilation/SkewCommutingExtension.lean) · 10 public theorems · 14 definitions · 892 lines

This module generalizes Itô's simultaneous commuting unitary extension theorem to skew-commuting (`q`-commuting) families of bounded operators and isometries on an arbitrary complex Hilbert space `H : Type u` (Dey, *Colloq. Math.* 107 (2007), 141–165; Keshari–Mallick, *Proc. Amer. Math. Soc.* 147 (2019), 655–669).

**Main declarations**

- `OperatorDilation.IsSkewSystem`: predicate for a unimodular Hermitian-symmetric scalar matrix `q : ι → ι → ℂ` with unit diagonal.
- `OperatorDilation.exists_unitary_extension_with_skewCommuting_family`: simultaneous unitary extension of an isometry alongside a family `T i` satisfying `T i ∘L V = q i • (V ∘L T i)`.
- `OperatorDilation.exists_skewCommuting_unitary_extension_fin`: simultaneous `q`-commuting unitary extension of `n` `q`-commuting isometries.
- `OperatorDilation.exists_skewCommuting_unitary_extension_fintype`: finite-index version of `exists_skewCommuting_unitary_extension_fin`.
- `OperatorDilation.exists_skewCommuting_unitary_coextension_fintype`: simultaneous `q`-commuting unitary coextension of finite families of `q`-commuting coisometries.
- `OperatorDilation.exists_skewCommuting_unitary_extension_witness`: concrete anti-commuting (`q 0 1 = -1`) Pauli witness on `EuclideanSpace ℂ (Fin 2)`.

**Literature-linked results**

- *theorem, close match* — Dey and Keshari-Mallick simultaneous q-commuting unitary extension and coextension theorems with Pauli witnesses. (10 declarations; Dey 2007; Gerhold & Shalit 2020; Jørgensen, Proskurin & Samoilenko 2005)

**Sources**: [Paulsen 2003](https://doi.org/10.1017/cbo9780511546631), *Completely Bounded Maps and Operator Algebras*; [Pisier 2003](https://doi.org/10.1017/cbo9781107360235), *Introduction to Operator Space Theory*; [Dey 2007](https://doi.org/10.4064/cm107-1-12), *Standard dilations of q-commuting tuples*; [Gerhold & Shalit 2020](https://doi.org/10.1093/imrn/rnaa093), *Dilations of q-Commuting Unitaries*; [Jørgensen, Proskurin & Samoilenko 2005](https://doi.org/10.1088/0305-4470/38/12/009), *On C*-algebras generated by pairs of q-commuting isometries*


### Matrix Norm on `C(X, ℂ)`, Matrix-Valued von Neumann Inequality, and Disk Polynomial Algebra

`PaperLib.Analysis.OperatorDilation.VonNeumannInequality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorDilation/VonNeumannInequality.lean) · 23 public theorems · 5 definitions · 725 lines

This module develops the canonical operator space norm on commutative C⋆-algebras `C(X, ℂ)`, the matrix-valued von Neumann inequality for unitary operators and contractions on complex Hilbert spaces, and the operator-algebra realization of `(ℂ[z], ‖·‖_{closedBall 0 1})`:

1. **Exact matrix norm on `C(X, ℂ)`** (`CStarAlgebra`): For any compact topological space `X`, the diagonal multiplication representation `CStarAlgebra.diagMulContinuousMap : C(X, ℂ) →⋆ₐ[ℂ] (ℓ²(X, ℂ) →L[ℂ] ℓ²(X, ℂ))` is faithful, yielding the exact matrix norm formula `CStarAlgebra.matrixNorm_continuousMap_eq`: `OperatorSpace.matrixNorm ℂ m n F = ⨆ x : X, Matrix.l2OpNorm (F.map fun f ↦ f x)` when `X` is nonempty, and `0` when `X` is empty (`CStarAlgebra.matrixNorm_continuousMap_of_isEmpty`).
2. **Matrix-valued von Neumann inequality** (`OperatorDilation`): For every unitary operator `U : K ≃ₗᵢ[ℂ] K` on a complex Hilbert space `K`, restricting continuous functions on `Circle` to `spectrum ℂ U` and applying the continuous functional calculus yields a unital `⋆`-homomorphism `C(Circle, ℂ) →⋆ₐ[ℂ] (K →L[ℂ] K)` extending `p ↦ Polynomial.aeval U p`, which is a complete contraction (`OperatorDilation.matrixNorm_aeval_unitary_le_circle`, `OperatorDilation.matrixNorm_aeval_unitary_le_closedBall`). Combining this with Sz.-Nagy's unitary dilation (`OperatorDilation.szNagy_unitary_dilation`) proves the matrix-valued von Neumann inequality for arbitrary Hilbert-space contractions `‖T‖ ≤ 1` (`OperatorDilation.matrixNorm_aeval_contraction_le_circle`, `OperatorDilation.matrixNorm_aeval_contraction_le_closedBall`).
3. **Operator-algebra realization of `(ℂ[z], ‖·‖_{closedBall 0 1})`** (`OperatorDilation`): The algebra homomorphism `OperatorDilation.closedDiskPolyRep` embeds `Polynomial ℂ` faithfully as a unital subalgebra `OperatorDilation.closedDiskPolyOpAlg` of `B(ℓ²(closedBall 0 1, ℂ))` via `OperatorDilation.closedDiskPolyAlgEquiv`, realizing the closed-disk matrix sup-norms identically (`OperatorDilation.matrixNorm_closedDiskPolyRep_eq`, `OperatorDilation.norm_closedDiskPolyRep_eq`).
4. **Concrete `[Nontrivial]` witnesses**: Positive contraction witness `T = (1 / 2 : ℂ) • 1` and sharpness counterexample `T = (2 : ℂ) • 1` on `EuclideanSpace ℂ (Fin 2)`, together with nontriviality and matrix-norm computations on `closedDiskPolyOpAlg`.

**Main declarations**

- `CStarAlgebra.diagMulContinuousMap`, `CStarAlgebra.injective_diagMulContinuousMap`, `CStarAlgebra.bddAbove_l2OpNorm_continuousMap`, `CStarAlgebra.matrixNorm_continuousMap_of_isEmpty`, `CStarAlgebra.matrixNorm_continuousMap_eq`.
- `OperatorDilation.matrixNorm_aeval_unitary_le_circle`, `OperatorDilation.matrixNorm_aeval_unitary_le_closedBall`, `OperatorDilation.matrixNorm_aeval_contraction_le_circle`, `OperatorDilation.matrixNorm_aeval_contraction_le_closedBall`.
- `OperatorDilation.closedDiskPolyRep`, `OperatorDilation.injective_closedDiskPolyRep`, `OperatorDilation.closedDiskPolyOpAlg`, `OperatorDilation.closedDiskPolyAlgEquiv`, `OperatorDilation.matrixNorm_closedDiskPolyRep_eq`, `OperatorDilation.norm_closedDiskPolyRep_eq`, `OperatorDilation.matrixNorm_aeval_contraction_le_closedDiskPolyRep`.
- `OperatorDilation.exists_contraction_matrix_vonNeumann_witness`, `OperatorDilation.exists_not_matrix_vonNeumann_two_smul_witness`, `OperatorDilation.closedDiskPolyOpAlg_witness`.

**Literature-linked results**

- *theorem, close match* — Exact operator-space matrix norm on C(X, C) and matrix-valued von Neumann inequalities for unitaries and contractions. (23 declarations; Varopoulos 1974; Lebow 1963)

**Sources**: [Paulsen 2003](https://doi.org/10.1017/cbo9780511546631), *Completely Bounded Maps and Operator Algebras*; [Pisier 2003](https://doi.org/10.1017/cbo9781107360235), *Introduction to Operator Space Theory*; [Varopoulos 1974](https://doi.org/10.1016/0022-1236(74)90071-8), *On an inequality of von Neumann and an application of the metric theory of tensor products to operators theory*; [Lebow 1963](https://doi.org/10.1016/0022-247x(63)90078-7), *On von Neumann's theory of spectral sets*


### Single-Variable Von Neumann's Inequality and Holomorphic-Calculus Adjoints

`PaperLib.Analysis.OperatorDilation.VonNeumannInequalityExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorDilation/VonNeumannInequalityExt.lean) · 5 public theorems · 1 definitions · 319 lines

This module deduces single-variable von Neumann inequalities from Ando's bidisc theorem and proves the adjoint symmetry of the Riesz–Dunford holomorphic functional calculus on open discs:

1. **Polynomial von Neumann's inequality**: `OperatorDilation.vonNeumann_polynomial_norm_le` and `OperatorDilation.vonNeumann_polynomial_norm_le_closedBall` bound `‖Polynomial.aeval T p‖` by the supremum of `‖p.eval z‖` on `Circle` and on `Metric.closedBall (0 : ℂ) 1` for every contraction `T : H →L[ℂ] H`.
2. **Holomorphic von Neumann's inequality**: `OperatorDilation.vonNeumann_holoCalc_norm_le` extends the bound to any function `φ` complex differentiable on `Metric.ball 0 R` (`1 < R`).
3. **Adjoint symmetry on open discs**: `OperatorDilation.differentiableOn_schwarzReflect_ball` and `OperatorDilation.holoCalc_adjoint_ball` show that for `‖T‖ < R`, `(holoCalc (Metric.ball 0 R) φ T)† = holoCalc (Metric.ball 0 R) (fun z ↦ starRingEnd ℂ (φ (starRingEnd ℂ z))) (T†)`.

**Main declarations**

- `OperatorDilation.vonNeumann_polynomial_norm_le`, `OperatorDilation.vonNeumann_polynomial_norm_le_closedBall`.
- `OperatorDilation.differentiableOn_schwarzReflect_ball`, `OperatorDilation.holoCalc_adjoint_ball`, `OperatorDilation.vonNeumann_holoCalc_norm_le`.

**Literature-linked results**

- *theorem, close match* — Single-variable polynomial and holomorphic von Neumann inequalities via Ando's theorem and holomorphic-calculus adjoint symmetry. (5 declarations; Crabb & Davie 1975; Drury 1978)

**Sources**: [Sz.-Nagy, Foias, Bercovici & Kérchy 2010](https://doi.org/10.1007/978-1-4419-6094-8), *Harmonic Analysis of Operators on Hilbert Space*; [Peller 2003](https://doi.org/10.1007/978-0-387-21681-2), *Hankel Operators and Their Applications*; [Crabb & Davie 1975](https://doi.org/10.1112/blms/7.1.49), *Von Neumann's Inequality for Hilbert Space Operators*; [Drury 1978](https://doi.org/10.1090/s0002-9939-1978-0480362-8), *A generalization of von Neumann’s inequality to the complex ball*


### Unilateral Operator-Weighted Shifts and Buchała's Polynomial Realization

`PaperLib.Analysis.OperatorDilation.WeightedShift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorDilation/WeightedShift.lean) · 38 public theorems · 7 definitions · 1,021 lines

This module develops unilateral operator-weighted shifts on the Hilbert sequence space `lp (fun _ : ℕ ↦ H) 2` over an arbitrary `RCLike 𝕜` and Hilbert space `H`, together with Buchała's polynomial realization theorem for $m$-isometric weighted shifts:

1. **Strict positivity of square roots**: `IsStrictlyPositive.posSqrt` shows that the positive square root `A.posSqrt` of a strictly positive Hilbert-space operator `A` is again strictly positive.
2. **Unilateral operator-weighted shifts**: `weightedShift` associates to any uniformly bounded weight sequence `w : ℕ → H →L[𝕜] H` the bounded shift `f ↦ (0, w 0 (f 0), w 1 (f 1), ...)`, with operator norm `⨆ n : ℕ, ‖w n‖`, explicit adjoint action, block products `shiftBlock`, partial weight products `partialWeightProd`, and power formulas.
3. **Block-diagonal formula and polynomial criterion**: `betaOp_weightedShift_apply` identifies `((weightedShift w hw).betaOp m f) j` with the block operator `shiftDiagBlock w m j (f j)`, `conj_partialWeightProd_shiftDiagBlock` relates `shiftDiagBlock w m j` to `Δ_[1]^[m] (k ↦ (partialWeightProd w k)† ∘L partialWeightProd w k) j`, and `isMIsometric_weightedShift_iff_denseRange` / `isMIsometric_weightedShift_iff_finiteDimensional` characterize $m$-isometric shifts under dense-range or finite-dimensional assumptions, with `exists_fwdDiff_eq_zero_not_isMIsometric_weightedShift` witnessing sharpness of dense range.
4. **Buchała's polynomial realization**: `exists_weightedShift_of_polynomial` constructs a strictly positive weight sequence realizing any operator polynomial `p : ℕ → H →L[𝕜] H` satisfying `Δ_[1]^[m] p = 0`, `p 0 = 1`, strict positivity, and quadratic step bounds, and `exists_strictMIsometric_polynomial_shift` constructs the canonical strictly $m$-isometric polynomial shift witness.

**Main declarations**

- `IsStrictlyPositive.posSqrt`.
- `OperatorDilation.weightedShift`, `OperatorDilation.weightedShift_def`, `OperatorDilation.weightedShift_apply_zero`, `OperatorDilation.weightedShift_apply_succ`, `OperatorDilation.weightedShift_single`, `OperatorDilation.weightedShift_apply`, `OperatorDilation.opNorm_weightedShift_eq`, `OperatorDilation.adjoint_weightedShift_apply`.
- `OperatorDilation.shiftBlock`, `OperatorDilation.shiftBlock_def`, `OperatorDilation.shiftBlock_zero`, `OperatorDilation.shiftBlock_succ`, `OperatorDilation.shiftBlock_one`, `OperatorDilation.shiftBlock_add`, `OperatorDilation.shiftBlock_succ_right`, `OperatorDilation.partialWeightProd`, `OperatorDilation.partialWeightProd_def`, `OperatorDilation.partialWeightProd_zero`, `OperatorDilation.partialWeightProd_succ`, `OperatorDilation.shiftBlock_comp_partialWeightProd`.
- `OperatorDilation.pow_weightedShift_apply_add`, `OperatorDilation.pow_weightedShift_apply_of_lt`, `OperatorDilation.pow_adjoint_weightedShift_apply`, `OperatorDilation.pow_adjoint_comp_pow_weightedShift_apply`.
- `OperatorDilation.shiftDiagBlock`, `OperatorDilation.shiftDiagBlock_def`, `OperatorDilation.betaOp_weightedShift_apply`, `OperatorDilation.conj_partialWeightProd_shiftDiagBlock`, `OperatorDilation.isUnit_partialWeightProd_of_forall_isUnit`, `OperatorDilation.shiftDiagBlock_eq_of_isUnit`, `OperatorDilation.fwdDiff_partialWeightProd_eq_zero_of_isMIsometric`, `OperatorDilation.isMIsometric_weightedShift_iff_denseRange`, `OperatorDilation.isMIsometric_weightedShift_iff_finiteDimensional`.
- `OperatorDilation.unweightedShift`, `OperatorDilation.unweightedShift_def`, `OperatorDilation.unweightedShift_apply_zero`, `OperatorDilation.unweightedShift_apply_succ`, `OperatorDilation.unweightedShift_single`, `OperatorDilation.adjoint_comp_unweightedShift`, `OperatorDilation.exists_fwdDiff_eq_zero_not_isMIsometric_weightedShift`.
- `OperatorDilation.exists_weightedShift_of_polynomial`, `OperatorDilation.exists_strictMIsometric_polynomial_shift`.

**Literature-linked results**

- *theorem, close match* — Block-diagonal m-isometric characterization and Buchala's polynomial realization theorem for operator-weighted shifts. (38 declarations; Abdullah & Le 2016; Agler & Stankus 1995; Gleason & Richter 2006)

**Sources**: [Nikolski 1986](https://doi.org/10.1007/978-3-642-70151-1), *Treatise on the Shift Operator*; [Böttcher & Silbermann 1990](https://doi.org/10.1007/978-3-662-02652-6), *Analysis of Toeplitz Operators*; [Abdullah & Le 2016](https://doi.org/10.7153/oam-10-17), *The structure of m-isometric weighted shift operators*; [Agler & Stankus 1995](https://doi.org/10.1007/bf01222016), *m-Isometric transformations of Hilbert space, I*; [Gleason & Richter 2006](https://doi.org/10.1007/s00020-006-1424-6), *m-Isometric Commuting Tuples of Operators on a Hilbert Space*


### WOT-Holomorphy Criterion and WOT-Montel Compactness for Operator-Valued Holomorphic Maps

`PaperLib.Analysis.OperatorDilation.WotMontel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorDilation/WotMontel.lean) · 19 public theorems · 4 definitions · 983 lines

This module develops normal-family and holomorphy principles for bounded Hilbert-space-operator maps `f : G → (H →L[ℂ] H)` in one and finitely many complex variables:

1. **WOT-holomorphy criterion**: if `f` is locally bounded in operator norm on an open domain and every matrix coefficient `z ↦ ⟪k, f z h⟫_ℂ` is holomorphic, then `f` is continuous and Fréchet holomorphic in operator norm (`norm_sub_le_of_sphere_bound_inner_complex`, `differentiableOn_of_locallyBounded_inner_complex`, `differentiableOn_of_locallyBounded_inner`, `differentiableOn_iff_locallyBounded_inner`).
2. **WOT-Montel compactness**: any uniformly norm-bounded sequence `F n : G → (H →L[ℂ] H)` of holomorphic maps on an open subset `G` of a finite-dimensional complex normed space `V` into bounded operators on a separable complex Hilbert space `H` admits a subsequence `F ∘ φ` and a holomorphic limit `f` with the same norm bound whose matrix coefficients converge uniformly on compact subsets of `G` (`exists_subseq_tendstoUniformlyOn_wot_of_bounded`, `tendsto_wot_of_tendstoUniformlyOn_inner`, `exists_subseq_tendsto_wot_of_bounded`).
3. **Concrete positive and sharpness witnesses**: an explicit non-scalar holomorphic sequence on `EuclideanSpace ℂ (Fin 2)` and sharpness counterexamples showing that WOT-holomorphy, domain openness, the uniform norm bound, and the WOT topology in Montel's theorem are each essential.

**Main declarations**

- `OperatorDilation.norm_sub_le_of_sphere_bound_inner_complex`, `OperatorDilation.continuousOn_of_locallyBounded_inner_complex`, `OperatorDilation.differentiableOn_of_locallyBounded_inner_complex`, `OperatorDilation.differentiableOn_iff_locallyBounded_inner_complex`
- `OperatorDilation.norm_sub_le_of_ball_bound_inner`, `OperatorDilation.continuousOn_of_locallyBounded_inner`, `OperatorDilation.differentiableOn_of_locallyBounded_inner`, `OperatorDilation.differentiableOn_iff_locallyBounded_inner`
- `OperatorDilation.exists_subseq_tendstoUniformlyOn_wot_of_bounded`, `OperatorDilation.tendsto_wot_of_tendstoUniformlyOn_inner`, `OperatorDilation.tendstoLocallyUniformlyOn_inner_of_tendstoUniformlyOn_compact`, `OperatorDilation.exists_subseq_tendsto_wot_of_bounded`
- `OperatorDilation.witnessUpperShiftSeq`, `OperatorDilation.exists_wot_subseq_witnessUpperShiftSeq`, `OperatorDilation.not_differentiableOn_conj_smul_id`, `OperatorDilation.not_differentiableOn_nonOpen_lp_seq`, `OperatorDilation.not_exists_wot_subseq_nat_smul_id`, `OperatorDilation.not_exists_norm_subseq_coordProj_lp`

**Literature-linked results**

- *theorem, close match* — Weak-operator-topology holomorphy criterion and WOT-Montel sequential compactness for bounded operator-valued holomorphic maps. (19 declarations; Bartle, Dunford & Schwartz 1955; Agler & McCarthy 2014)

**Sources**: [Dineen 1999](https://doi.org/10.1007/978-1-4471-0869-6), *Complex Analysis on Infinite Dimensional Spaces*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Bartle, Dunford & Schwartz 1955](https://doi.org/10.4153/cjm-1955-032-1), *Weak Compactness and Vector Measures*; [Agler & McCarthy 2014](https://doi.org/10.4153/cjm-2014-024-1), *Global Holomorphic Functions in Several Noncommuting Variables*


