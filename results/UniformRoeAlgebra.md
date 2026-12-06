# Uniform Roe Algebra

Area `PaperLib.Analysis.UniformRoeAlgebra` of DeepMind's PaperLib: 3 modules, 227 public theorems, 39 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 139 | Matrix Elements, Bounded-Geometry Schur Estimates, and the Uniform Roe Algebra |
| `OffDiagonalAveraging` | 28 | Closed Kernel-Propagation Subspaces and Lorentz--Willett Off-Diagonal Averaging |
| `SpatialCohomology` | 60 | Spatial Bounded Hochschild Cohomology and the Helemskii--Chernoff Theorem |

### Matrix Elements, Bounded-Geometry Schur Estimates, and the Uniform Roe Algebra

`PaperLib.Analysis.UniformRoeAlgebra.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/UniformRoeAlgebra/Basic.lean) · 139 public theorems · 20 definitions · 1,051 lines

Operator-matrix calculus on $\ell^2$-spaces over arbitrary index types, diagonal multipliers and coordinate projections, rectangular kernel propagation and the bounded-geometry Schur operator-norm estimate, and the uniform Roe $C^*$-algebra $C_u^*(X)$ of a pseudometric space $X$.

**Main declarations**

- `lp.ell2Basis`, `lp.matrixElem`, `lp.ext_matrixElem`, `lp.matrixElem_adjoint`, `lp.matrixElem_comp`, `lp.matrixElem_rankOne`: coordinate basis and matrix calculus on $\ell^2$.
- `lp.star_diagonalCLM`, `lp.diagonalStarAlgHom`, `BoundedContinuousFunction.toEll2Diagonal`, `lp.diagSeq`, `lp.diagPart`, `lp.offDiagPart`, `lp.subsetProj`, `lp.matrixElem_mul_diagonalCLM_sub`: diagonal $*$-embeddings, extraction, projections, and commutator formulas.
- `ContinuousLinearMap.HasKernelPropagationLE`, `ContinuousLinearMap.HasFiniteKernelPropagation`, `lp.mkKernelCLM`, `lp.norm_le_of_ncard_matrixElem_le`: kernel propagation and Schur norm bound.
- `Metric.HasPropagationLE`, `Metric.HasFinitePropagation`, `Metric.finitePropagationStarSubalgebra`, `Metric.uniformRoeAlgebra`, `Metric.isClosed_uniformRoeAlgebra`, `Metric.coe_compactTwoSidedIdeal_subset_uniformRoeAlgebra`, `lp.intShiftCLM`, `Metric.hasPropagationLE_one_intShiftCLM`, `Metric.intShiftCLM_mem_uniformRoeAlgebra`, `Metric.intReflectCLM_notMem_uniformRoeAlgebra`: $C_u^*(X)$, compact ideal inclusion, and $\mathbb{Z}$ separation witnesses.

**Literature-linked results**

- *theorem, close match* — Proves bounded-geometry Schur operator-norm bounds, C*-subalgebra closure of finite-propagation operators, and basic properties of C_u^*(X). (139 declarations; Chen & Wang 2004; Li & Willett 2018)

**Sources**: [Roe 2003](https://doi.org/10.1090/ulect/031), *Lectures on Coarse Geometry*; [Nowak & Yu 2012](https://doi.org/10.4171/112), *Large Scale Geometry*; [Willett & Yu 2020](https://doi.org/10.1017/9781108867351), *Higher Index Theory*; [Chen & Wang 2004](https://doi.org/10.1016/j.jfa.2003.11.015), *Ideal structure of uniform Roe algebras of coarse spaces*; [Li & Willett 2018](https://doi.org/10.1112/jlms.12100), *Low‐dimensional properties of uniform Roe algebras*


### Closed Kernel-Propagation Subspaces and Lorentz--Willett Off-Diagonal Averaging

`PaperLib.Analysis.UniformRoeAlgebra.OffDiagonalAveraging` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/UniformRoeAlgebra/OffDiagonalAveraging.lean) · 28 public theorems · 7 definitions · 1,036 lines

For arbitrary sets `X, Y` and any real-valued kernel cost `δ : X → Y → ℝ`, the bounded operators `a : ℓ^2(Y, ℂ) →L[ℂ] ℓ^2(X, ℂ)` of finite `δ`-propagation form a `ℂ`-linear subspace `ContinuousLinearMap.kernelPropagationSubmodule δ`, whose operator-norm closure `ContinuousLinearMap.closedKernelPropagationSubmodule δ` is stable under left `ℓ^∞(X, ℂ)`-diagonal and right `ℓ^∞(Y, ℂ)`-diagonal multiplication and contains all compact operators `compactOperator (RingHom.id ℂ) ℓ^2(Y, ℂ) ℓ^2(X, ℂ)`.

**Main declarations**

- `ContinuousLinearMap.kernelPropagationSubmodule`, `ContinuousLinearMap.closedKernelPropagationSubmodule`, `ContinuousLinearMap.isClosed_closedKernelPropagationSubmodule`, `ContinuousLinearMap.diagonalCLM_comp_mem_closedKernelPropagationSubmodule`, `ContinuousLinearMap.comp_diagonalCLM_mem_closedKernelPropagationSubmodule`, `ContinuousLinearMap.compactOperator_le_closedKernelPropagationSubmodule`, `Metric.coe_closedKernelPropagationSubmodule_dist_eq_uniformRoeAlgebra`: finite and closed kernel-propagation submodules, diagonal bimodule stability, compact containment, and equality with `Metric.uniformRoeAlgebra` for `δ = dist`.
- `lp.exists_nat_hasKernelPropagationLE_commutator_norm_sub_lt`: Baire-category uniform propagation approximation across the closed unit ball of `ℓ^∞(X, ℂ)`.
- `lp.mem_closedKernelPropagationSubmodule_of_offDiag_commutator`, `lp.mem_closedKernelPropagationSubmodule_of_offDiag_toEll2Diagonal_commutator`, `Metric.mem_uniformRoeAlgebra_of_offDiag_commutator`, `Metric.mem_uniformRoeAlgebra_of_offDiag_toEll2Diagonal_commutator`: Lorentz--Willett off-diagonal commutator theorems for `closedKernelPropagationSubmodule δ` and `C_u^*(X)`.
- `lp.one_notMem_closedKernelPropagationSubmodule_int_norm_add`, `Metric.offDiagPart_intReflectCLM_notMem_uniformRoeAlgebra`: sharpness witnesses showing neither off-diagonality nor the commutator hypothesis can be omitted.

**Literature-linked results**

- *theorem, close match* — Proves compact operators have approximable finite propagation and establishes the Lorentz-Willett off-diagonal averaging theorem. (28 declarations; Lorentz & Willett 2020; Ara, Li, Lledó & Wu 2017)

**Sources**: [Roe 2003](https://doi.org/10.1090/ulect/031), *Lectures on Coarse Geometry*; [Willett & Yu 2020](https://doi.org/10.1017/9781108867351), *Higher Index Theory*; [Lorentz & Willett 2020](https://doi.org/10.1216/rmj.2020.50.1747), *Bounded derivations on uniform Roe algebras*; [Chen & Wang 2004](https://doi.org/10.1016/j.jfa.2003.11.015), *Ideal structure of uniform Roe algebras of coarse spaces*; [Ara, Li, Lledó & Wu 2017](https://doi.org/10.1016/j.jmaa.2017.10.063), *Amenability and uniform Roe algebras*


### Spatial Bounded Hochschild Cohomology and the Helemskii--Chernoff Theorem

`PaperLib.Analysis.UniformRoeAlgebra.SpatialCohomology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/UniformRoeAlgebra/SpatialCohomology.lean) · 60 public theorems · 12 definitions · 960 lines

For a normed algebra `A` acting spatially on the algebra `H →L[𝕜] H` of bounded linear operators on an inner product space `H` over `𝕜` (`ℝ` or `ℂ`), and in particular for any normed subalgebra, non-unital normed subalgebra, or $C^*$-subalgebra `s` of `H →L[𝕜] H` containing all rank-one operators `InnerProductSpace.rankOne 𝕜 u v` (for instance whenever `compactTwoSidedIdeal 𝕜 H ⊆ s`), fixing a unit vector `ξ₀ : H` produces an explicit family of bounded linear contracting homotopies on the bounded Hochschild cochain complex `ContinuousLinearMap.hochschildBimoduleCochainComplex`.

**Main declarations**

- `ContinuousLinearMap.spatialLeftAction`, `ContinuousLinearMap.spatialRightAction`, `ContinuousLinearMap.subalgebraSubtypeCLM`, `ContinuousLinearMap.subalgebraLeftAction`, `ContinuousLinearMap.subalgebraRightAction`: canonical spatial left and right bounded bimodule actions on `E →L[𝕜] E` and their associativity laws.
- `ContinuousLinearMap.rankOne_mem_compactTwoSidedIdeal`, `ContinuousLinearMap.rankOne_mem_of_compactTwoSidedIdeal_subset`, `ContinuousLinearMap.subalgebraRankOneCLM`, `ContinuousLinearMap.spatialEvalCompCLM`, `ContinuousLinearMap.spatialHomotopyOfCLM`, `ContinuousLinearMap.spatialHomotopy`, `ContinuousLinearMap.hochschildBimoduleCoboundary_spatialHomotopyOfCLM_add`, `ContinuousLinearMap.hochschildBimoduleCoboundary_spatialHomotopy_add`: compactness of rank-one operators, spatial contracting homotopies, and `δ^n (s_n φ) + s_{n+1} (δ^{n+1} φ) = φ`.
- `ContinuousLinearMap.mem_hochschildBimoduleCoboundaries_succ_of_rankOne_mem`, `ContinuousLinearMap.subsingleton_hochschildCohomology_of_rankOne_mem`, `ContinuousLinearMap.mem_hochschildCoboundaries_succ_of_compactIdeal_subset`, `ContinuousLinearMap.subsingleton_hochschildCohomology_of_compactIdeal_subset`, `ContinuousLinearMap.exists_inner_of_derivation_of_rankOne_mem`, `ContinuousLinearMap.exists_inner_of_derivation_of_compactIdeal_subset`: Helemskii--Chernoff spatial cohomology vanishing in degrees `n ≥ 1` and innerness of bounded derivations.
- `ContinuousLinearMap.forall_rankOne_mul_eq_iff_mem_range_algebraMap`, `ContinuousLinearMap.forall_compactIdeal_mul_eq_iff_mem_range_algebraMap`, `ContinuousLinearMap.hochschildCohomologyZeroEquivOfRankOneMem`, `ContinuousLinearMap.hochschildCohomologyZeroEquiv`, `ContinuousLinearMap.nontrivial_hochschildCohomology_zero_of_compactIdeal_subset`, `ContinuousLinearMap.exists_spatial_cohomology_witnesses_lp_nat_two`: scalar commutant characterization, degree-`0` isomorphism with `𝕜`, degree-`0` sharpness, and `ℓ²(ℕ, ℂ)` witness.

**Literature-linked results**

- *theorem, close match* — Proves the explicit cochain homotopy identity and deduces the Helemskii-Chernoff spatial bounded Hochschild cohomology vanishing theorem. (60 declarations; Christensen & Evans 1979; Connes 1978)

**Sources**: [Helemskii 1989](https://doi.org/10.1007/978-94-009-2354-6), *The Homology of Banach and Topological Algebras*; [Sinclair & Smith 1995](https://doi.org/10.1017/cbo9780511526190), *Hochschild Cohomology of Von Neumann Algebras*; [Kadison & Ringrose 1971](https://doi.org/10.1007/bf02392032), *Cohomology of operator algebras: I. Type I von Neumann algebras*; [Johnson, Kadison & Ringrose 1972](https://doi.org/10.24033/bsmf.1731), *Cohomology of operator algebras. III : reduction to normal cohomology*; [Christensen & Evans 1979](https://doi.org/10.1112/jlms/s2-20.2.358), *Cohomology of Operator Algebras and Quantum Dynamical Semigroups*; [Connes 1978](https://doi.org/10.1016/0022-1236(78)90088-5), *On the cohomology of operator algebras*


