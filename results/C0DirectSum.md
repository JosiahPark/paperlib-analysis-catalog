# C0 Direct Sum

Area `PaperLib.Analysis.C0DirectSum` of DeepMind's PaperLib: 5 modules, 109 public theorems, 32 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ComplementedDichotomy` | 10 | Unified Complemented-Subspace Dichotomy for Unique-Unconditional-Basis $c_0$-Direct Sums |
| `Defs` | 53 | $c_0$-Direct Sums of Normed Spaces, Coordinate Operators, and Pełczyński Stabilization |
| `Order` | 36 | Pointwise Order, Lattice Structure, Order-Continuous Norms, and Krengel's Operator |
| `ProjectionLower` | 5 | Pairwise Non-Isomorphism of $c_0$, `c0SumL1`, and `c0SumL2` |
| `Theory` | 5 | Continuous Duals of $c_0$-Direct Sums and the Model Spaces `c0SumL1` and `c0SumL2` |

### Unified Complemented-Subspace Dichotomy for Unique-Unconditional-Basis $c_0$-Direct Sums

`PaperLib.Analysis.C0DirectSum.ComplementedDichotomy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/C0DirectSum/ComplementedDichotomy.lean) · 10 public theorems · 1 definitions · 1,065 lines

Flags: **1 megatheorem** (stated, not proved) · 6 results depend on megatheorems

This module formalizes the unified complemented-subspace dichotomy for the $c_0$-direct sum `b.c0InitSum` ($(\bigoplus_{n=0}^\infty \mathrm{span}_{\mathbb{K}}\{e_0, \dots, e_n\})_{c_0}$) of the initial finite-dimensional spans of any normalized unconditional basis `b` of a Banach space `E` over `𝕜 ∈ {ℝ, ℂ}` (`[RCLike 𝕜]`) having a unique normalized unconditional basis up to equivalence (`HasUniqueUnconditionalBasis 𝕜 E`).

**Megatheorems (literature results taken as axioms)**

- `c0InitSum_complemented_dichotomy_of_hasUniqueUnconditionalBasis` — Unified Complemented-Subspace Dichotomy for Unique-Unconditional-Basis $c_0$-Direct Sums [Lindenstrauss & Zippin 1969; Pełczyński 1960; Casazza, Kottman & Lin 1977; Bourgain, Casazza, Lindenstrauss & Tzafriri 1985]

**Main results**

- **Standard-axiom base cases and sharpness counterexamples**:
- `PaperLib.NormedSpace.exists_closedComplemented_finrank_eq_one_c0SumLp`: every `c0SumLp 𝕜 p` contains a `1`-dimensional closed complemented subspace (showing that the infinite-dimensionality hypothesis `¬ FiniteDimensional 𝕜 W` cannot be omitted).
- `PaperLib.NormedSpace.exists_closedComplemented_not_dichotomy_prod_c0SumL1_c0SumL2`: the Cartesian product `c0SumL1 𝕜 × c0SumL2 𝕜` fails the two-value dichotomy.
- `PaperLib.NormedSpace.exists_closedComplemented_iso_zeroAtInfty_c0InitSum` and `PaperLib.NormedSpace.dichotomy_top_c0InitSum`: standard-axiom base cases realizing both branches (`W ≃L[𝕜] C₀(ℕ, 𝕜)` and `W = ⊤ ≃L[𝕜] b.c0InitSum`) for every normalized unconditional basis `b`.
- `PaperLib.NormedSpace.exists_normalizedUnconditionalBasis_not_dichotomy_c0InitSum`: sharpness of `HasUniqueUnconditionalBasis 𝕜 E`, exhibiting an explicit interleaved normalized unconditional basis `b` of `lp (fun _ : ℕ ↦ 𝕜) 1 × lp (fun _ : ℕ ↦ 𝕜) 2` for which `b.c0InitSum` fails the two-value complemented-subspace dichotomy.
- **Single canonical published megatheorem**:
- `PaperLib.NormedSpace.c0InitSum_complemented_dichotomy_of_hasUniqueUnconditionalBasis`: if `E` is a Banach space over `𝕜 ∈ {ℝ, ℂ}` with a unique normalized unconditional basis up to equivalence and `b` is a normalized unconditional basis of `E`, then every closed, topologically complemented, infinite-dimensional subspace `W` of `b.c0InitSum` is topologically `𝕜`-linearly isomorphic either to `C₀(ℕ, 𝕜)` or to `b.c0InitSum`.
- **Unconditional `@[megatheorem_corollary]` consequences**:
- `PaperLib.NormedSpace.bclt_c0SumL1_complemented_dichotomy` and `PaperLib.NormedSpace.bclt_c0SumL2_complemented_dichotomy`: the `c0SumL1` and `c0SumL2` complemented-subspace dichotomies, deduced directly from the unified theorem via `hasUniqueUnconditionalBasis_lp_one` and `hasUniqueUnconditionalBasis_lp_two`.
- `PaperLib.NormedSpace.bclt_c0SumL1_and_c0SumL2_complemented_dichotomy`: joint complemented dichotomy for `c0SumL1 𝕜` and `c0SumL2 𝕜`.
- `PaperLib.NormedSpace.nonempty_prod_decomp_c0SumL1_c0SumL2` and `PaperLib.NormedSpace.nonempty_isTopCompl_decomp_c0SumL1_c0SumL2`: failure of maximal projectively incomparable splitting for `c0SumL1 𝕜` and `c0SumL2 𝕜`.

**Literature-linked results**

- *theorem, exact match* — Unified complemented-subspace dichotomy for the initial-span c0-direct sum b.c0InitSum of any normalized unconditional basis b of a Banach space E having a unique normalized unconditional basis up to equivalence (Lindenstrauss-Zippin 1969 Theorem 1.1 combined with Pelczynski 1960 Theorem 1, Casazza-Kottman-Lin 1977 Theorems 8 and 11, and Bourgain-Casazza-Lindenstrauss-Tzafriri 1985 Section 8). (1 declaration; Lindenstrauss & Zippin 1969; Pełczyński 1960; Casazza, Kottman & Lin 1977; Bourgain, Casazza, Lindenstrauss & Tzafriri 1985)
- *theorem, close match* — Complemented-subspace dichotomy for c0SumL1, deduced as a corollary of the unified unique-unconditional-basis dichotomy via the Lindenstrauss-Pelczynski uniqueness theorem for l1. (1 declaration; Casazza, Kottman & Lin 1977; Bourgain, Casazza, Lindenstrauss & Tzafriri 1985; Pełczyński 1960)
- *theorem, close match* — Complemented-subspace dichotomy for c0SumL2, deduced as a corollary of the unified unique-unconditional-basis dichotomy via the Kothe-Toeplitz uniqueness theorem for l2. (1 declaration; Casazza, Kottman & Lin 1977; Bourgain, Casazza, Lindenstrauss & Tzafriri 1985; Pełczyński 1960)
- *theorem, exact match* — Joint complemented-subspace dichotomy for c0SumL1 and c0SumL2. (1 declaration; Casazza, Kottman & Lin 1977; Bourgain, Casazza, Lindenstrauss & Tzafriri 1985)
- *theorem, close match* — Unconditional product-decomposition and topological-complement direct-sum splitting corollaries of the BCLT dichotomy for c0SumL1 and c0SumL2. (2 declarations; Casazza, Kottman & Lin 1977; Bourgain, Casazza, Lindenstrauss & Tzafriri 1985; Pełczyński 1960)
- *theorem, related* — Standard-axiom base cases and sharpness counterexamples for the complemented-subspace dichotomy (finite-dimensionality sharpness, product counterexample, c0 and ambient base cases, and HasUniqueUnconditionalBasis sharpness via interleaved l1 x l2 basis). (5 declarations; Bourgain, Casazza, Lindenstrauss & Tzafriri 1985; Pełczyński 1960)

**Sources**: [Lindenstrauss & Tzafriri 1996](https://doi.org/10.1007/978-3-662-53294-2), *Classical Banach Spaces I and II*; [Albiac & Kalton 2016](https://doi.org/10.1007/978-3-319-31557-7), *Topics in Banach Space Theory*; [Fabian, Habala, Hájek et al. 2010](https://doi.org/10.1007/978-1-4419-7515-7), *Banach Space Theory*; [Lindenstrauss & Zippin 1969](https://doi.org/10.1016/0022-1236(69)90054-8), *Banach spaces with a unique unconditional basis*; [Pełczyński 1960](https://doi.org/10.4064/sm-19-2-209-228), *Projections in certain Banach spaces*; [Casazza, Kottman & Lin 1977](https://doi.org/10.4153/cjm-1977-088-7), *On Some Classes of Primary Banach Spaces*; [Bourgain, Casazza, Lindenstrauss & Tzafriri 1985](https://doi.org/10.1090/memo/0322), *Banach spaces with a unique unconditional basis, up to permutation*


### $c_0$-Direct Sums of Normed Spaces, Coordinate Operators, and Pełczyński Stabilization

`PaperLib.Analysis.C0DirectSum.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/C0DirectSum/Defs.lean) · 53 public theorems · 17 definitions · 1,054 lines

This module defines the $c_0$-direct sum `C0DirectSum 𝕜 X` ($(\bigoplus_{i \in \iota} X_i)_{c_0}$) of an arbitrary family `(X : ι → Type*)` of normed `𝕜`-vector spaces, equips it with its sup-norm Banach space structure, coordinate inclusions and projections, finite-block projections converging unconditionally to the identity, reindexing and Pełczyński stabilization equivalences, and the canonical identification `C0DirectSum 𝕜 (fun _ : ℕ ↦ E) ≃ₗᵢ[𝕜] C₀(ℕ, E)`.

**Main declarations**

- `C0DirectSum`: the $c_0$-direct sum of a family of normed `𝕜`-vector spaces.
- `C0DirectSum.instNormedAddCommGroup`, `C0DirectSum.instNormedSpace`, `C0DirectSum.instCompleteSpace`, `C0DirectSum.instNontrivial`: Banach space and nontriviality instances.
- `C0DirectSum.single`, `C0DirectSum.singleLI`, `C0DirectSum.proj`, `C0DirectSum.projFinset`, `C0DirectSum.tendsto_projFinset`, `C0DirectSum.hasSum_single`, `C0DirectSum.finPrefixEquiv`: coordinate operators, finite-block projections, and unconditional coordinate expansions.
- `C0DirectSum.equivZeroAtInfty`, `C0DirectSum.equivZeroAtInftyNat`, `C0DirectSum.congr`, `C0DirectSum.sumEquivProd`, `C0DirectSum.curryEquiv`, `C0DirectSum.natProdStabilizeEquiv`, `C0DirectSum.natStabilizeEquiv`, `C0DirectSum.pelczynskiHeadSplitEquiv`, `C0DirectSum.nonempty_continuousLinearEquiv_of_c0_pelczynski`: identification with `C₀(ι, E)`, reindexing, splitting, currying, and Pełczyński stabilization.

**Literature-linked results**

- *theorem, close match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.C0DirectSum.Defs: c0-direct sums of normed spaces, coordinate inclusions and finite-block projections, Pelczynski c0-stabilization isometries, and identification with functions vanishing at infinity. (55 declarations; Pełczyński 1960; Bourgain, Casazza, Lindenstrauss & Tzafriri 1985)

**Sources**: [Albiac & Kalton 2016](https://doi.org/10.1007/978-3-319-31557-7), *Topics in Banach Space Theory*; [Fabian, Habala, Hájek et al. 2010](https://doi.org/10.1007/978-1-4419-7515-7), *Banach Space Theory*; [Megginson 1998](https://doi.org/10.1007/978-1-4612-0603-3), *An Introduction to Banach Space Theory*; [Pełczyński 1960](https://doi.org/10.4064/sm-19-2-209-228), *Projections in certain Banach spaces*; [Bourgain, Casazza, Lindenstrauss & Tzafriri 1985](https://doi.org/10.1090/memo/0322), *Banach spaces with a unique unconditional basis, up to permutation*


### Pointwise Order, Lattice Structure, Order-Continuous Norms, and Krengel's Operator

`PaperLib.Analysis.C0DirectSum.Order` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/C0DirectSum/Order.lean) · 36 public theorems · 7 definitions · 921 lines

This module develops the coordinatewise order, vector lattice, solid norm, order-closed topology, and order-continuous norm structure on $c_0$-direct sums `C0DirectSum 𝕜 X`, together with order-continuity instances for `ℝ`, products `E × F`, finite `PiLp` spaces, and the model spaces `NormedSpace.c0SumLp ℝ p`, `NormedSpace.c0SumL1 ℝ`, and `NormedSpace.c0SumL2 ℝ`, culminating in Krengel's Walsh–Hadamard block-isometry counterexample:

1. **Order, lattice, and solid-norm structure on `C0DirectSum 𝕜 X`**:
- Pointwise `PartialOrder`, `IsOrderedAddMonoid`, `PosSMulMono`, `SMulPosMono`, and `OrderClosedTopology`.
- Pointwise `Lattice`, `DistribLattice`, `HasSolidNorm`, `HasAMNorm`, and `HasOrderContinuousNorm` when the fibers carry compatible lattice and solid-norm structures.
2. **Order-continuity instances**:
- `Real.instHasOrderContinuousNorm`, `Prod.hasSolidNorm`, `Prod.instHasOrderContinuousNorm`, and `PiLp.instHasOrderContinuousNorm` (`1 ≤ p`, finite index type), yielding `NormedSpace.hasOrderContinuousNorm_c0SumLp`, `NormedSpace.hasOrderContinuousNorm_c0SumL1`, and `NormedSpace.hasOrderContinuousNorm_c0SumL2`.
3. **Walsh–Hadamard / Krengel isometric involution**:
- Orthogonal involutive Hadamard matrices `C0DirectSum.hadamardMatrix n` of size `2^n × 2^n` with all entries of magnitude `2^(-n/2)` and nonnegative row sums.
- Isometric involution `C0DirectSum.krengelOperator` on `C0DirectSum.KrengelSpace := C0DirectSum ℝ (fun n : ℕ ↦ PiLp 2 (fun _ : Fin (2 ^ n) ↦ ℝ))` of operator norm `1` that fails `LinearMap.IsOrderBounded` on `[0, krengelWitness]`.

**Main declarations**

- `C0DirectSum.instPartialOrder`, `C0DirectSum.le_def`, `C0DirectSum.lt_def`, `C0DirectSum.instIsOrderedAddMonoid`, `C0DirectSum.instPosSMulMono`, `C0DirectSum.instSMulPosMono`, `C0DirectSum.instOrderClosedTopology`
- `C0DirectSum.instMax`, `C0DirectSum.instMin`, `C0DirectSum.instSemilatticeSup`, `C0DirectSum.instSemilatticeInf`, `C0DirectSum.instLattice`, `C0DirectSum.instDistribLattice`, `C0DirectSum.coe_sup`, `C0DirectSum.sup_apply`, `C0DirectSum.coe_inf`, `C0DirectSum.inf_apply`, `C0DirectSum.abs_apply`, `C0DirectSum.posPart_apply`, `C0DirectSum.negPart_apply`, `C0DirectSum.instHasSolidNorm`, `C0DirectSum.instHasAMNorm`, `C0DirectSum.instHasOrderContinuousNorm`
- `Real.instHasOrderContinuousNorm`, `Prod.hasSolidNorm`, `Prod.instHasOrderContinuousNorm`, `PiLp.instHasOrderContinuousNorm`, `NormedSpace.hasOrderContinuousNorm_c0SumLp`, `NormedSpace.hasOrderContinuousNorm_c0SumL1`, `NormedSpace.hasOrderContinuousNorm_c0SumL2`
- `C0DirectSum.KrengelSpace`, `C0DirectSum.hadamardMatrix`, `C0DirectSum.hadamardMatrix_mul_self`, `C0DirectSum.krengelBlockOp`, `C0DirectSum.krengelOperator`, `C0DirectSum.krengelWitness`, `C0DirectSum.not_bddAbove_krengelOperator_image_Icc`, `C0DirectSum.not_isOrderBounded_krengelOperator`

**Literature-linked results**

- *theorem, close match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.C0DirectSum.Order: Banach lattice order, AM-norms, order-continuous norms on c0-direct sums, Walsh-Hadamard block isometries, and Krengel's non-regular compact operator witness. (46 declarations; Krengel 1966; Kakutani 1941)

**Sources**: [Meyer-Nieberg 1991](https://doi.org/10.1007/978-3-642-76724-1), *Banach Lattices*; [Lindenstrauss & Tzafriri 1996](https://doi.org/10.1007/978-3-662-53294-2), *Classical Banach Spaces I and II*; [Krengel 1966](https://doi.org/10.1090/s0002-9904-1966-11452-0), *Remark on the modulus of compact operators*; [Kakutani 1941](https://doi.org/10.2307/1968778), *Concrete Representation of Abstract (M)-Spaces (A characterization of the Space of Continuous Functions)*


### Pairwise Non-Isomorphism of $c_0$, `c0SumL1`, and `c0SumL2`

`PaperLib.Analysis.C0DirectSum.ProjectionLower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/C0DirectSum/ProjectionLower.lean) · 5 public theorems · 3 definitions · 783 lines

This module proves the pairwise topological non-isomorphism of the three Banach spaces `C₀(ℕ, 𝕜)`, `NormedSpace.c0SumL1 𝕜`, and `NormedSpace.c0SumL2 𝕜` over `𝕜 ∈ {ℝ, ℂ}` (`[RCLike 𝕜]`):

1. **Rademacher cotype `2` of `ℓ¹`-direct sums and of the duals of `C₀(ℕ, 𝕜)` and `c0SumL2 𝕜`**:
- Any `ℓ¹`-direct sum `lp G 1` of normed spaces with Rademacher cotype `2` and constant `1` has Rademacher cotype `2` with constant `√2`.
- Consequently `(C₀(ℕ, 𝕜))^* ≃ₗᵢ[𝕜] ℓ¹(ℕ, 𝕜)` and `(c0SumL2 𝕜)^* ≃ₗᵢ[𝕜] (⨁_n (ℓ₂^{n+1})^*)_{ℓ¹}` both have Rademacher cotype `2` with constant `√2`.
2. **Failure of Rademacher cotype `2` on `(c0SumL1 𝕜)^*`**:
- `(c0SumL1 𝕜)^* ≃ₗᵢ[𝕜] (⨁_n (ℓ₁^{n+1})^*)_{ℓ¹}` contains isometric copies of `ℓ_∞^n` for every `n`, so it cannot satisfy Rademacher cotype `2` with any constant `C`; hence `c0SumL1 𝕜 ≇ C₀(ℕ, 𝕜)` and `c0SumL1 𝕜 ≇ c0SumL2 𝕜`.
3. **Factorization lower bound and `c0SumL2 𝕜 ≇ C₀(ℕ, 𝕜)`**:
- Any factorization `id_{ℓ₂^n} = A ∘ B` through `ℓ_∞^N` satisfies `n ≤ √3 · √n · ‖A‖ · ‖B‖` (via the Khintchine `L¹`–`L²` bound on `u_σ = n^{-1/2} ∑_k σ_k e_k`).
- Since `C0DirectSum.projFinset` approximates `Φ ∘ single n` uniformly on `ℓ₂^{n+1}` for large `N`, an isomorphism `Φ : c0SumL2 𝕜 ≃L[𝕜] C₀(ℕ, 𝕜)` would yield uniform `ℓ_∞^N` factorizations of `id_{ℓ₂^{n+1}}` with `‖A‖ ‖B‖ ≤ 2 ‖Φ‖ ‖Φ⁻¹‖`, a contradiction for large `n`.

**Main declarations**

- `PaperLib.NormedSpace.hasCotype_two_of_lp_one_of_hasCotype_two`: `ℓ¹`-direct sums of cotype-`(2, 1)` normed spaces have Rademacher cotype `2` with constant `√2`.
- `PaperLib.NormedSpace.isEmpty_continuousLinearEquiv_c0SumL1_zeroAtInfty`: `IsEmpty (c0SumL1 𝕜 ≃L[𝕜] C₀(ℕ, 𝕜))`.
- `PaperLib.NormedSpace.isEmpty_continuousLinearEquiv_c0SumL1_c0SumL2`: `IsEmpty (c0SumL1 𝕜 ≃L[𝕜] c0SumL2 𝕜)`.
- `PaperLib.NormedSpace.factorization_ell2_through_ellInfty_lower_bound`: quantitative lower bound `n ≤ √3 · √n · ‖A‖ · ‖B‖` for any factorization `A ∘ B = id_{ℓ₂^n}` through `ℓ_∞^N`.
- `PaperLib.NormedSpace.isEmpty_continuousLinearEquiv_c0SumL2_zeroAtInfty`: `IsEmpty (c0SumL2 𝕜 ≃L[𝕜] C₀(ℕ, 𝕜))`.

**Literature-linked results**

- *theorem, close match* — Rademacher cotype 2 of l1-direct sums of cotype-(2, 1) normed spaces and quantitative lower bound for factoring the identity on ell2^n through ellInfty^N. (2 declarations; Albiac & Kalton 2016; Lindenstrauss & Tzafriri 1996)
- *theorem, close match* — Pairwise topological non-isomorphism of C0(N, K), c0SumL1, and c0SumL2 via dual Rademacher cotype obstructions and ell2-through-ellInfty factorization lower bounds. (3 declarations; Casazza, Kottman & Lin 1977; Pełczyński 1960)

**Sources**: [Albiac & Kalton 2016](https://doi.org/10.1007/978-3-319-31557-7), *Topics in Banach Space Theory*; [Lindenstrauss & Tzafriri 1996](https://doi.org/10.1007/978-3-662-53294-2), *Classical Banach Spaces I and II*; [Casazza, Kottman & Lin 1977](https://doi.org/10.4153/cjm-1977-088-7), *On Some Classes of Primary Banach Spaces*; [Pełczyński 1960](https://doi.org/10.4064/sm-19-2-209-228), *Projections in certain Banach spaces*


### Continuous Duals of $c_0$-Direct Sums and the Model Spaces `c0SumL1` and `c0SumL2`

`PaperLib.Analysis.C0DirectSum.Theory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/C0DirectSum/Theory.lean) · 5 public theorems · 4 definitions · 514 lines

This module establishes the isometric identification between the continuous dual of a $c_0$-direct sum `C0DirectSum 𝕜 X` and the `ℓ^1`-direct sum `lp (fun i ↦ StrongDual 𝕜 (X i)) 1` over `𝕜 ∈ {ℝ, ℂ}`, defines the model Banach spaces `NormedSpace.c0SumLp 𝕜 p`, `NormedSpace.c0SumL1 𝕜`, and `NormedSpace.c0SumL2 𝕜`, and proves their Pełczyński $c_0$-stabilization and complemented subspace embeddings of `PiLp p (fun _ : Fin (n + 1) ↦ 𝕜)` and `C₀(ℕ, 𝕜)`.

**Main declarations**

- `C0DirectSum.dualEquiv`: isometric dual equivalence `lp (fun i ↦ StrongDual 𝕜 (X i)) 1 ≃ₗᵢ[𝕜] StrongDual 𝕜 (C0DirectSum 𝕜 X)` over `𝕜 ∈ {ℝ, ℂ}`.
- `NormedSpace.c0SumLp`, `NormedSpace.c0SumL1`, `NormedSpace.c0SumL2`: the model spaces `(⨁_n ℓ_p^{n+1})_{c_0}` (`p = 1, 2`).
- `NormedSpace.isComplementedSubspaceIso_piLp_c0SumLp`: `1`-complemented embedding of each block `PiLp p (fun _ : Fin (n + 1) ↦ 𝕜)` into `c0SumLp 𝕜 p`.
- `NormedSpace.isComplementedSubspaceIso_zeroAtInfty_c0SumLp`: `1`-complemented embedding of `C₀(ℕ, 𝕜)` into `c0SumLp 𝕜 p`.
- `NormedSpace.nonempty_c0SumLp_stabilize`: Pełczyński stabilization `c0SumLp 𝕜 p ≃L[𝕜] C0DirectSum 𝕜 (fun _ : ℕ ↦ c0SumLp 𝕜 p)`.

**Literature-linked results**

- *theorem, close match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.C0DirectSum.Theory: isometric l1-direct-sum duals of c0-direct sums, the model spaces c0SumLp, c0SumL1, and c0SumL2, and their Pelczynski stabilization equivalences. (5 declarations; Pełczyński 1960; Bourgain, Casazza, Lindenstrauss & Tzafriri 1985; Casazza, Kottman & Lin 1977)

**Sources**: [Albiac & Kalton 2016](https://doi.org/10.1007/978-3-319-31557-7), *Topics in Banach Space Theory*; [Megginson 1998](https://doi.org/10.1007/978-1-4612-0603-3), *An Introduction to Banach Space Theory*; [Fabian, Habala, Hájek et al. 2010](https://doi.org/10.1007/978-1-4419-7515-7), *Banach Space Theory*; [Pełczyński 1960](https://doi.org/10.4064/sm-19-2-209-228), *Projections in certain Banach spaces*; [Bourgain, Casazza, Lindenstrauss & Tzafriri 1985](https://doi.org/10.1090/memo/0322), *Banach spaces with a unique unconditional basis, up to permutation*; [Casazza, Kottman & Lin 1977](https://doi.org/10.4153/cjm-1977-088-7), *On Some Classes of Primary Banach Spaces*


