# Nest Algebra

Area `PaperLib.Analysis.NestAlgebra` of DeepMind's PaperLib: 7 modules, 434 public theorems, 53 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BanachNest` | 68 | Banach-Space Nests, Nest Algebras, and Ringrose–Spivac Rank-One Criterion |
| `Basic` | 73 | Nest Algebras, Rank-One Calculus, Support Projections, and Finite Nest Partitions |
| `CSL` | 39 | Commutative Subspace Lattices, Reflexivity, and Hopenwasser's Interpolation Theorem |
| `FiniteChain` | 47 | Finite Subspace Chains and the Power--Arveson Nilpotent Distance Formula |
| `LieModule` | 32 | Lie Modules of Associative Algebras and Peirce Corner Compressions |
| `SubspaceLattice` | 131 | Subspace Lattices, Nests, and Strong-Operator Projection Topology |
| `Volterra` | 44 | The Volterra Continuous Nest on $L^2(\mathbb{R})$ |

### Banach-Space Nests, Nest Algebras, and Ringrose–Spivac Rank-One Criterion

`PaperLib.Analysis.NestAlgebra.BanachNest` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/NestAlgebra/BanachNest.lean) · 68 public theorems · 11 definitions · 782 lines

This module develops the foundational theory of nests and nest algebras on a general real or complex Banach space `X`, modeled canonically on `ClosedSubmodule 𝕜 X`, `StrongDual 𝕜 X`, and `X →L[𝕜] X`.

**Main declarations**

- `BanachNest.dualAnnihilator`: norm-closed annihilator `N⊥` inside `StrongDual 𝕜 X` of a closed subspace `N : ClosedSubmodule 𝕜 X`.
- `BanachNest.precomp_smulRight`, `BanachNest.smulRight_mul_smulRight`: rank-one operator adjoint and composition formulas for `ContinuousLinearMap.smulRight`.
- `BanachNest.IsNest`, `BanachNest.predSubspace`, `BanachNest.succSubspace`: Banach-space nests (complete chains of closed subspaces containing `⊥` and `⊤`) and their immediate predecessor/successor subspaces `N₋` and `N₊`.
- `BanachNest.nestAlgebra`, `BanachNest.isClosed_nestAlgebra`, `BanachNest.inv_smul_one_sub_mem_nestAlgebra`: the nest algebra `Alg 𝒩`, its norm-closedness, and invariance under resolvents `(μ • 1 - T)⁻¹ʳ` for `‖T‖ < ‖μ‖`.
- `BanachNest.suppSubspace`, `BanachNest.smulRight_mem_nestAlgebra_iff`: support subspaces and the Ringrose–Spivac characterization of rank-one operators `f.smulRight x ∈ nestAlgebra 𝒩`.
- `BanachNest.leftDenseSubspace`, `BanachNest.dense_leftDenseSubspace`, `BanachNest.rightAnnihilatorSubspace`: the canonical subspaces `𝒟₁(𝒩)` (norm-dense in `X`) and `𝒟₂(𝒩) ⊆ StrongDual 𝕜 X`, together with invariance under `nestAlgebra 𝒩`.

**Literature-linked results**

- *theorem, close match* — Hahn-Banach rank-one operator calculus, Ringrose-Spivac rank-one membership criterion for Banach nest algebras, resolvent invariance, and structural properties of predecessor/successor gaps. (68 declarations; Ringrose 1965; Ringrose 1966; Spivack 1985; Davidson 1988)

**Sources**: [Ringrose 1965](https://doi.org/10.1112/plms/s3-15.1.61), *On Some Algebras of Operators*; [Ringrose 1966](https://doi.org/10.1112/plms/s3-16.1.385), *On Some Algebras of Operators. II*; [Spivack 1985](https://doi.org/10.1007/bf02761400), *Derivations and nest algebras on Banach space*; [Davidson 1988](https://openalex.org/W566343642), *Nest Algebras: Triangular Forms for Operator Algebras on Hilbert Space*; [Albiac & Kalton 2016](https://doi.org/10.1007/978-3-319-31557-7), *Topics in Banach Space Theory*


### Nest Algebras, Rank-One Calculus, Support Projections, and Finite Nest Partitions

`PaperLib.Analysis.NestAlgebra.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/NestAlgebra/Basic.lean) · 73 public theorems · 8 definitions · 958 lines

This module develops the foundational operator-algebraic infrastructure for invariant-subspace algebras and nest algebras on a complete real or complex Hilbert space $H$, built directly on `ClosedSubmodule 𝕜 H` and `SubspaceLattice` from `PaperLib.Analysis.NestAlgebra.SubspaceLattice`.

**Main declarations**

- `NestAlgebra.nestAlgebra`, `NestAlgebra.mem_nestAlgebra_iff`, `NestAlgebra.mem_nestAlgebra_iff_proj_mul_proj_eq`, `NestAlgebra.mem_nestAlgebra_iff_proj_orthogonal_mul_proj_eq_zero`, `NestAlgebra.isClosed_nestAlgebra`, `NestAlgebra.nestAlgebra_anti`, `NestAlgebra.proj_mem_nestAlgebra_of_isNest`, `NestAlgebra.star_mem_nestAlgebra_perpSet_iff`: invariant-subspace / nest algebra subalgebra API.
- `NestAlgebra.proj_mul_rankOne`, `NestAlgebra.rankOne_mul_proj`, `NestAlgebra.proj_mul_rankOne_mul_proj`, `NestAlgebra.lie_rankOne_rankOne`: rank-one projection compression and Lie-commutator identities.
- `NestAlgebra.suppProj`, `NestAlgebra.annProj`, `NestAlgebra.annProj_eq_orthogonal_suppProj_perpSet`, `NestAlgebra.annProj_lt_suppProj_iff_of_isNest`: support and annihilator projections with full lattice and duality API.
- `NestAlgebra.rankOne_mem_nestAlgebra_tfae`, `NestAlgebra.rankOne_mem_nestAlgebra_iff`, `NestAlgebra.rankOne_mem_nestAlgebra_of_le`, `NestAlgebra.rankOne_mem_nestAlgebra_iff_of_isContinuousNest`, `NestAlgebra.inner_eq_zero_of_rankOne_mem_nestAlgebra`: Ringrose's rank-one membership criterion.
- `NestAlgebra.exists_lt_norm_sub_proj_lt`, `NestAlgebra.exists_gt_norm_sub_proj_lt`, `NestAlgebra.mem_of_isClosed_of_forall_lt_suppProj`, `NestAlgebra.mem_of_isClosed_of_forall_gt_annProj`: strong-operator projection approximation at continuous points of a nest.
- `NestAlgebra.NestPartition`, `NestAlgebra.NestPartition.stepProj`, `NestAlgebra.upperPart`, `NestAlgebra.lowerPart`, `NestAlgebra.diagPart`, `NestAlgebra.upperPart_add_lowerPart_add_diagPart`, `NestAlgebra.upperPart_mem_nestAlgebra`, `NestAlgebra.star_lowerPart_mem_nestAlgebra`, `NestAlgebra.diagPart_rankOne`, `NestAlgebra.norm_diagPart_rankOne_le`, `NestAlgebra.exists_nestPartition_forall_norm_stepProj_le`, `NestAlgebra.exists_nestPartition_norm_diagPart_rankOne_lt`, `NestAlgebra.mem_of_isClosed_of_forall_upperPart_add_lowerPart_mem`: finite nest partitions and Ringrose–Davidson diagonal norm convergence.
- `NestAlgebra.rankOne_upper_mem_nestAlgebra_fin2Chain`, `NestAlgebra.rankOne_lower_not_mem_nestAlgebra_fin2Chain`: nontrivial positive and negative witnesses on `EuclideanSpace 𝕜 (Fin 2)`.

**Literature-linked results**

- *theorem, close match* — SOT/WOT closedness, adjoint-orthocomplement duality, Ringrose rank-one membership theorem, rank-one Lie commutators, and Ringrose-Davidson finite nest partition block approximation. (73 declarations; Davidson 1988; Ringrose 1965; Erdos 1968)

**Sources**: [Davidson 1988](https://openalex.org/W566343642), *Nest Algebras: Triangular Forms for Operator Algebras on Hilbert Space*; [Ringrose 1965](https://doi.org/10.1112/plms/s3-15.1.61), *On Some Algebras of Operators*; [Erdos 1968](https://doi.org/10.1112/jlms/s1-43.1.391), *Operators of Finite Rank in Nest Algebras*; Conway 1990, *A Course in Functional Analysis*


### Commutative Subspace Lattices, Reflexivity, and Hopenwasser's Interpolation Theorem

`PaperLib.Analysis.NestAlgebra.CSL` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/NestAlgebra/CSL.lean) · 39 public theorems · 7 definitions · 1,465 lines

This module develops the theory of invariant subspace lattices $\mathrm{Lat}(\mathcal{S})$, reflexive operator algebras, commutative subspace lattices (CSLs), directed finite sub-CSL exhaustions on arbitrary (not necessarily separable) Hilbert spaces, and Hopenwasser's single-equation contraction interpolation theorem for finite CSLs.

**Main declarations**

- `SubspaceLattice.latOp`, `SubspaceLattice.mem_latOp_iff`, `SubspaceLattice.mem_latOp_iff_proj_orthogonal_mul_proj_eq_zero`, `SubspaceLattice.latOp_anti`, `SubspaceLattice.isSubspaceLattice_latOp`, `SubspaceLattice.mem_latOp_vonNeumannAlgebra_iff_proj_mem_commutant`: invariant subspace lattice API, automatic subspace-lattice structure, and von Neumann algebra commutant characterization.
- `NestAlgebra.subset_nestAlgebra_iff_subset_latOp`, `NestAlgebra.nestAlgebra_latOp_nestAlgebra`, `SubspaceLattice.latOp_nestAlgebra_latOp`, `NestAlgebra.IsReflexiveAlgebra`, `NestAlgebra.isReflexiveAlgebra_nestAlgebra`, `NestAlgebra.isWOTClosed_nestAlgebra`: Galois connection, reflexivity, and WOT-closedness.
- `SubspaceLattice.IsCSL`, `SubspaceLattice.isCSL_of_isNest`, `SubspaceLattice.isCSL_perpSet`, `ClosedSubmodule.proj_inf_of_commute`, `ClosedSubmodule.proj_sup_of_commute`, `ClosedSubmodule.inf_sup_left_of_commute`, `ClosedSubmodule.commute_proj_orthogonal`: commuting-projection calculus and commutative subspace lattices.
- `SubspaceLattice.finSubCSL`, `SubspaceLattice.subset_finSubCSL`, `SubspaceLattice.finSubCSL_subset`, `SubspaceLattice.finite_finSubCSL`, `SubspaceLattice.isCSL_finSubCSL`, `SubspaceLattice.finSubCSL_mono`, `SubspaceLattice.iUnion_finSubCSL`, `NestAlgebra.iInter_nestAlgebra_finSubCSL`: directed finite sub-CSL generation and exhaustion without separability.
- `NestAlgebra.exists_contraction_apply_eq_of_isCSL_finite`, `NestAlgebra.exists_contraction_adjoint_apply_eq_of_isCSL_finite`: Hopenwasser's single-equation contraction interpolation theorem and its adjoint dual for finite CSLs.
- `SubspaceLattice.isCSL_fin2Chain`, `SubspaceLattice.latOp_nestAlgebra_fin2Chain`, `NestAlgebra.exists_contraction_apply_eq_fin2Chain_witness`, `NestAlgebra.not_exists_contraction_apply_eq_fin2Chain_witness`: nontrivial positive and negative witnesses on `EuclideanSpace ℂ (Fin 2)`.

**Literature-linked results**

- *theorem, close match* — Alg-Lat Galois connection, WOT-closed reflexivity criteria, directed finite sub-CSL exhaustion, Birkhoff upper-set correspondence, and single-equation contraction interpolation. (39 declarations; Arveson 1974; Arveson 1975; Hopenwasser & Larson 1979; Hopenwasser & Moore 1983)

**Sources**: [Arveson 1974](https://doi.org/10.2307/1970956), *Operator Algebras and Invariant Subspaces*; [Hopenwasser & Larson 1979](https://doi.org/10.2140/pjm.1979.81.417), *The carrier space of a reflexive operator algebra*; Birkhoff 1940, *Lattice Theory*; [Arveson 1975](https://doi.org/10.1016/0022-1236(75)90041-5), *Interpolation problems in nest algebras*; [Hopenwasser & Moore 1983](https://doi.org/10.1112/jlms/s2-27.2.331), *Finite Rank Operators in Reflexive Operator Algebras*; Conway 1990, *A Course in Functional Analysis*


### Finite Subspace Chains and the Power--Arveson Nilpotent Distance Formula

`PaperLib.Analysis.NestAlgebra.FiniteChain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/NestAlgebra/FiniteChain.lean) · 47 public theorems · 6 definitions · 1,154 lines

Flags: 1 formalization caveat

This module develops Hilbert-space projection order bridges, matrix-to-Euclidean-operator bridges for positive semidefiniteness and the modulus `|X| = CFC.sqrt (Xᴴ * X)`, finite closed subspace and projection chains, and Power's finite-step version of Arveson's distance formula for the operator-norm distance `powNilpotentDist n A` from `A : H →L[𝕜] H` to `{N : H →L[𝕜] H | N ^ n = 0}`.

**Main declarations**

- `ContinuousLinearMap.norm_modulus_comp_adjoint_modulus_eq`, `ContinuousLinearMap.norm_modulus_mul_adjoint_modulus`: modulus product norm identity `‖|X| ∘L |Y†|‖ = ‖X ∘L Y‖`.
- `ClosedSubmodule.proj_le_proj_iff`, `StarProjection.nonneg_of_isStarProjection`, `StarProjection.loewner_le_one`, `StarProjection.loewner_le_iff_mul_eq_left`, `StarProjection.loewner_le_iff_mul_eq_right`, `StarProjection.isStarProjection_sub_of_loewner_le`, `StarProjection.loewner_le_iff_isStarProjection_sub`: Loewner-order projection bridges on `H →L[𝕜] H`.
- `Matrix.PosSemidef.nonneg_toEuclideanCLM`, `Matrix.toEuclideanCLM_isStarProjection_iff`, `Matrix.toEuclideanCLM_cfcSqrt_nonneg`, `Matrix.PosSemidef.toEuclideanCLM_cfcSqrt_mul_self`, `Matrix.PosSemidef.toEuclideanCLM_cfcSqrt_eq`, `Matrix.toEuclideanCLM_modulus`, `Matrix.l2_opNorm_cfcSqrt_conjTranspose_mul_self_mul_cfcSqrt`: `Matrix.toEuclideanCLM` bridges for projections, `CFC.sqrt`, and the matrix modulus norm identity `‖CFC.sqrt (Xᴴ * X) * CFC.sqrt (Y * Yᴴ)‖ = ‖X * Y‖` (complementing `Matrix.toEuclideanCLM_nonneg_iff` and `Matrix.toEuclideanCLM_le_iff` from `PowerOrder`).
- `ClosedSubmodule.IsFiniteChain`, `ClosedSubmodule.IsFiniteChain.orthogonal`, `ClosedSubmodule.IsFiniteChain.toNestPartition`, `StarProjection.IsFiniteProjChain`, `StarProjection.IsFiniteProjChain.toFiniteChain`, `ClosedSubmodule.isFiniteProjChain_proj_iff`: finite chains of closed subspaces and orthogonal projections.
- `ContinuousLinearMap.powNilpotentDist`, `ContinuousLinearMap.powNilpotentDist_nonneg`, `ContinuousLinearMap.powNilpotentDist_le_norm_sub`, `ContinuousLinearMap.powNilpotentDist_le_norm`, `ContinuousLinearMap.abs_powNilpotentDist_sub_le`, `ContinuousLinearMap.powNilpotentDist_smul`, `ContinuousLinearMap.powNilpotentDist_conj_linearIsometryEquiv`, `ContinuousLinearMap.powNilpotentDist_one_nat`, `ContinuousLinearMap.powNilpotentDist_one`, `ContinuousLinearMap.exists_pow_eq_zero_norm_sub_le_of_isFiniteChain`, `ContinuousLinearMap.powNilpotentDist_eq_sInf_isFiniteChain`, `ContinuousLinearMap.powNilpotentDist_eq_sInf_isFiniteProjChain`: operator distance to index-`n` nilpotents and the Power--Arveson distance formula.
- `ClosedSubmodule.isFiniteChain_fin2Chain`, `ClosedSubmodule.not_isFiniteChain_const_top`, `ContinuousLinearMap.powNilpotentDist_rankOne_shift_fin_two`, `ContinuousLinearMap.powNilpotentDist_one_fin_two`: concrete positive and negative witnesses on `EuclideanSpace 𝕜 (Fin 2)`.

**Literature-linked results**

- *theorem, close match* — Loewner projection order and CFC modulus bridges, downward Parrott contraction completion, and Power's finite-chain version of Arveson's nilpotent distance formula. (47 declarations; Power 1980; Arveson 1975; Davidson 1988)

**Sources**: [Power 1980](https://doi.org/10.1017/s0305004100057637), *The distance to upper triangular operators*; [Arveson 1975](https://doi.org/10.1016/0022-1236(75)90041-5), *Interpolation problems in nest algebras*; [Davidson 1988](https://openalex.org/W566343642), *Nest Algebras: Triangular Forms for Operator Algebras on Hilbert Space*; [Halmos 1982](https://doi.org/10.1007/978-1-4684-9330-6), *A Hilbert Space Problem Book*


### Lie Modules of Associative Algebras and Peirce Corner Compressions

`PaperLib.Analysis.NestAlgebra.LieModule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/NestAlgebra/LieModule.lean) · 32 public theorems · 3 definitions · 446 lines

This module develops the general theory of Lie modules of associative subalgebras together with the Oliveira–Santos Peirce off-diagonal corner compression theorems and rank-one corner commutator identities for subalgebras of bounded linear operators on a Hilbert space.

**Main declarations**

- `NestAlgebra.IsLieModule`, `NestAlgebra.isLieModule_def`, `NestAlgebra.isLieModule_iff`: Lie modules of an associative subalgebra $A \subseteq B$ under the ring commutator.
- `NestAlgebra.IsLieModule.lie_mem`, `NestAlgebra.IsLieModule.lie_mem_left`, `NestAlgebra.IsLieModule.sub_mul_mem`, `NestAlgebra.IsLieModule.mono_subalgebra`, `NestAlgebra.isLieModule_of_mul_mem`, `NestAlgebra.isLieModule_self`, `NestAlgebra.isLieModule_span_one`, `NestAlgebra.isLieModule_bot`, `NestAlgebra.isLieModule_top`, `NestAlgebra.IsLieModule.inf`, `NestAlgebra.IsLieModule.sup`, `NestAlgebra.isLieModule_sInf`, `NestAlgebra.isLieModule_iInf`, `NestAlgebra.isLieModule_sSup`, `NestAlgebra.isLieModule_iSup`, `NestAlgebra.IsLieModule.topologicalClosure`: algebraic, lattice, and topological closure API.
- `NestAlgebra.lie_proj_eq_sub`, `NestAlgebra.lie_lie_proj_eq_add`, `NestAlgebra.proj_orthogonal_mul_mul_proj_eq`, `NestAlgebra.proj_mul_mul_proj_orthogonal_eq`: Peirce off-diagonal commutator identities for orthogonal projections `ClosedSubmodule.proj`.
- `NestAlgebra.IsLieModule.proj_orthogonal_mul_mul_proj_mem`, `NestAlgebra.IsLieModule.proj_mul_mul_proj_orthogonal_mem`, `NestAlgebra.IsLieModule.proj_mul_mul_proj_orthogonal_add_mem`: Oliveira–Santos off-diagonal corner compression membership theorems.
- `NestAlgebra.lie_proj_orthogonal_mul_mul_proj_rankOne`, `NestAlgebra.lie_proj_mul_mul_proj_orthogonal_rankOne`, `NestAlgebra.IsLieModule.rankOne_proj_orthogonal_mul_apply_mem_of_le`, `NestAlgebra.IsLieModule.rankOne_proj_mul_orthogonal_apply_mem_of_le`: commutator identities and membership rules for Peirce off-diagonal corners against rank-one operators.
- `NestAlgebra.not_isLieModule_top_span_fin2Axis0_proj`, `NestAlgebra.exists_nontrivial_isLieModule`, `NestAlgebra.exists_nontrivial_not_isLieModule`: nontrivial positive and negative witnesses on `EuclideanSpace 𝕜 (Fin 2)`.

**Literature-linked results**

- *theorem, close match* — Lattice and closure stability of Lie A-modules, Oliveira-Santos Peirce off-diagonal corner compression formulas, rank-one corner commutator membership identities, and fin-2 witnesses. (32 declarations; Davidson 1988; Zhang, Wu & Cao 2006; Marcoux & Sourour 1999)

**Sources**: [Davidson 1988](https://openalex.org/W566343642), *Nest Algebras: Triangular Forms for Operator Algebras on Hilbert Space*; [Zhang, Wu & Cao 2006](https://doi.org/10.1016/j.laa.2005.12.003), *Lie triple derivations of nest algebras*; [Marcoux & Sourour 1999](https://doi.org/10.1006/jfan.1999.3388), *Lie Isomorphisms of Nest Algebras*; Conway 1990, *A Course in Functional Analysis*


### Subspace Lattices, Nests, and Strong-Operator Projection Topology

`PaperLib.Analysis.NestAlgebra.SubspaceLattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/NestAlgebra/SubspaceLattice.lean) · 131 public theorems · 14 definitions · 1,050 lines

This module develops the lattice-theoretic and strong-operator-topological theory of closed subspaces, subspace lattices, nests, and continuous nests on a complete real or complex Hilbert space $H$, modeled directly on Mathlib's canonical carrier `ClosedSubmodule 𝕜 H`.

**Main declarations**

- `ClosedSubmodule.orthogonal_involutive`, `ClosedSubmodule.orthogonal_le_orthogonal_iff`, `ClosedSubmodule.orthogonal_lt_orthogonal_iff`, `ClosedSubmodule.iSup_orthogonal`, `ClosedSubmodule.sSup_orthogonal`, `ClosedSubmodule.sSup_image_orthogonal`, `ClosedSubmodule.sInf_image_orthogonal`, `ClosedSubmodule.exists_norm_eq_one_of_lt`: De Morgan, order-reversing, and strict-gap unit-vector calculus on `ClosedSubmodule 𝕜 H`.
- `ClosedSubmodule.proj`, `ClosedSubmodule.projOrderIso`, `ClosedSubmodule.toSOT`: projection API, order isomorphism onto `StarProjection.starProjectionSet (H →L[𝕜] H)`, and SOT embedding.
- `ClosedSubmodule.tendsto_proj_iSup_of_directed`, `ClosedSubmodule.tendsto_proj_iInf_of_directed`, `ClosedSubmodule.tendsto_proj_iSup`, `ClosedSubmodule.tendsto_proj_iInf`: monotone/antitone directed-net and sequential SOT convergence of orthogonal projections.
- `SubspaceLattice.IsSubspaceLattice`, `SubspaceLattice.IsSubspaceLattice.of_isChain_complete`, `SubspaceLattice.isSubspaceLattice_iff_lattice_and_isClosed_toSOT`, `SubspaceLattice.IsSubspaceLattice.toCompleteSublattice`: subspace lattices, binary-lattice + SOT-closedness equivalence, automatic SOT-closedness of complete chains, and bundling.
- `SubspaceLattice.perpSet`, `SubspaceLattice.IsNest`, `SubspaceLattice.predProj`, `SubspaceLattice.succProj`, `SubspaceLattice.IsContinuousNest`: orthogonal dual lattices, nests, predecessor/successor projections $P_-$ and $P_+$, and continuous nests.
- `SubspaceLattice.IsNest.exists_strictMono_iSup_eq_of_predProj_eq`, `SubspaceLattice.IsNest.exists_strictAnti_iInf_eq_of_succProj_eq`: Buhagiar–Chetcuti–Weber countable cofinality and coinitiality on separable Hilbert spaces.
- `SubspaceLattice.not_isSubspaceLattice_singleton_bot`, `SubspaceLattice.not_isContinuousNest_of_finiteDimensional`, `SubspaceLattice.isNest_fin2Chain`, `SubspaceLattice.isSubspaceLattice_fin2Boolean`, `SubspaceLattice.not_isNest_fin2Boolean`: nontrivial positive and negative witnesses.

**Literature-linked results**

- *theorem, close match* — De Morgan orthocomplement duality, SOT completeness and binary-lattice equivalence, countable cofinality/coinitiality of nests on separable Hilbert spaces, and finite-dimensional absence of continuous nests. (131 declarations; Ringrose 1965; Longstaff 1975; Davidson 1988; Birkhoff 1940)

**Sources**: [Ringrose 1965](https://doi.org/10.1112/plms/s3-15.1.61), *On Some Algebras of Operators*; [Longstaff 1975](https://doi.org/10.1112/jlms/s2-11.4.491), *Strongly Reflexive Lattices*; [Davidson 1988](https://openalex.org/W566343642), *Nest Algebras: Triangular Forms for Operator Algebras on Hilbert Space*; Birkhoff 1940, *Lattice Theory*; [Halmos 1982](https://doi.org/10.1007/978-1-4684-9330-6), *A Hilbert Space Problem Book*


### The Volterra Continuous Nest on $L^2(\mathbb{R})$

`PaperLib.Analysis.NestAlgebra.Volterra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/NestAlgebra/Volterra.lean) · 44 public theorems · 4 definitions · 756 lines

This module constructs the canonical continuous nest of closed subspaces of $L^2(\mathbb{R}, \mathbb{K})$ (for any scalar field $\mathbb{K}$ with `[RCLike 𝕜]`, in particular $\mathbb{R}$ and $\mathbb{C}$), known as the **Volterra nest**.

**Main declarations**

- `SubspaceLattice.volterraSubspace`: the closed subspace of $L^2(\mathbb{R}, \mathbb{K})$ consisting of functions vanishing a.e. on $(t, \infty)$.
- `SubspaceLattice.mem_volterraSubspace_iff`, `SubspaceLattice.mem_orthogonal_volterraSubspace_iff`, `SubspaceLattice.starProjection_volterraSubspace_ae_eq`: membership, orthogonal complement, and explicit orthogonal projection formulas.
- `SubspaceLattice.volterraIndicator`: the $L^2$ indicator $\mathbf{1}_{(a, b]}$ used as an explicit separating witness across intervals.
- `SubspaceLattice.volterraSubspace_strictMono`, `SubspaceLattice.iSup_volterraSubspace_eq_top`, `SubspaceLattice.iInf_volterraSubspace_eq_bot`, `SubspaceLattice.sSup_volterraSubspace_Iio`, `SubspaceLattice.sInf_volterraSubspace_Ioi`: strict monotonicity, extreme limits, and left/right order-continuity.
- `SubspaceLattice.sSup_volterraSubspace_image`, `SubspaceLattice.sInf_volterraSubspace_image`: exact characterization of suprema and infima of arbitrary images.
- `SubspaceLattice.volterraNest`: the Volterra continuous nest $\{\bot, \top\} \cup \{\mathrm{volterraSubspace}\; t \mid t \in \mathbb{R}\}$, together with chain, completeness (`sSup_mem_volterraNest`, `sInf_mem_volterraNest`), and zero-atom (`volterraNest_pred_eq`, `volterraNest_succ_eq`) theorems.
- `SubspaceLattice.nontrivial_lp_real`, `SubspaceLattice.separableSpace_lp_two_volume`: non-triviality and separability of the ambient Hilbert space $L^2(\mathbb{R}, \mathbb{K})$.

**Literature-linked results**

- *theorem, close match* — Almost-everywhere indicator projection characterization, strict monotonicity, completeness, continuous-nest property without gaps, and non-triviality on L2(R). (44 declarations; Ringrose 1962; Davidson 1988; Halmos 1982)

**Sources**: [Ringrose 1962](https://doi.org/10.1112/plms/s3-12.1.367), *Super-Diagonal Forms for Compact Linear Operators*; [Davidson 1988](https://openalex.org/W566343642), *Nest Algebras: Triangular Forms for Operator Algebras on Hilbert Space*; [Halmos 1982](https://doi.org/10.1007/978-1-4684-9330-6), *A Hilbert Space Problem Book*; [Gohberg & Krein 2004](https://doi.org/10.1090/mmono/024), *Theory and Applications of Volterra Operators in Hilbert Space*


