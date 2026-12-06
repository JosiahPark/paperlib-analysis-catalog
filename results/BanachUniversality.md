# Banach Universality

Area `PaperLib.Analysis.BanachUniversality` of DeepMind's PaperLib: 17 modules, 215 public theorems, 69 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AlmostDisjoint` | 6 | Almost-Disjoint Uncountable Family of Subsets of `ℕ` |
| `Basic` | 35 | Complemented Factorization, $C_0$ Complexification, and Complementable Universality |
| `C0Dual` | 16 | Duality and Weak*-Compactness for Countable $c_0$-Sums of Finite-Dimensional Spaces |
| `CotypeLp` | 8 | Cotype-$p$ Bounds for $\ell_r^N$ and $\ell_1$-Direct Sums |
| `DavieCauchy` | 9 | Cauchy Trace Stability for Davie's Space |
| `DaviePartition` | 23 | Davie's Hadamard Block Partition and Sign Selection |
| `DavieSpace` | 27 | Davie's Space `Z_α` and Test System `(u_{α,k}, φ_{α,k})` |
| `DavieTrace` | 2 | Rademacher Bounds for Davie's Space |
| `FactorAvg` | 2 | Average-Rademacher Trace-Factorization Decay Bounds |
| `FactorDecay` | 5 | Factorization Decay Through $\ell_1$-Sums of $\ell_r^d$ Spaces |
| `Hadamard` | 14 | Explicit Real Hadamard Matrices of Order `12 * 2^m` |
| `Hoeffding` | 4 | Finite Hoeffding Concentration Bound |
| `JohnsonSzankowski` | 19 | Johnson–Szankowski Non-Universality Pillar and Corollaries |
| `KahaneCotype` | 9 | Elementary Kahane Inequality for Finite Rademacher Sums |
| `QuotientC0` | 18 | Johnson–Zippin Dual Quotient Embedding into $C_0(\mathbb{N}, \mathbb{R})$ |
| `SeparableUniversal` | 16 | Banach–Mazur Universality Theorems for Separable Banach Spaces |
| `TraceSeparation` | 2 | Abstract Trace-Separation Obstruction for Separable Banach Spaces |

### Almost-Disjoint Uncountable Family of Subsets of `ℕ`

`PaperLib.Analysis.BanachUniversality.AlmostDisjoint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachUniversality/AlmostDisjoint.lean) · 6 public theorems · 2 definitions · 127 lines

Constructs an uncountable index type `Γ := ℕ → Bool` and an explicit map `almostDisjointSet : (ℕ → Bool) → Set ℕ` such that each `almostDisjointSet α` is infinite, and for `α ≠ β` the set difference `almostDisjointSet α \ almostDisjointSet β` is infinite.

**Public declarations** (extracted from source; the module docstring lists none)

`prefixCode`, `prefixCode_pos_of_succ`, `prefixCode_lt_succ`, `prefixCode_strictMono`, `prefixCode_inj`, `almostDisjointSet`, `almostDisjointSet_infinite`, `almostDisjointSet_diff_infinite`

**Literature-linked results**

- *theorem, close match* — Proves injectivity of prefix coding, pairwise finite intersection of almost-disjoint branches, and continuum indexing. (6 declarations; Johnson & Szankowski 1976; Albiac & Kalton 2016)

**Sources**: [Lindenstrauss & Tzafriri 1977](https://doi.org/10.1007/978-3-642-66557-8), *Classical Banach Spaces I*; [Wojtaszczyk 1991](https://doi.org/10.1017/cbo9780511608735), *Banach Spaces for Analysts*; [Johnson & Szankowski 1976](https://doi.org/10.4064/sm-58-1-91-97), *Complementably universal Banach spaces*; [Albiac & Kalton 2016](https://doi.org/10.1007/978-3-319-31557-7), *Topics in Banach Space Theory*


### Complemented Factorization, $C_0$ Complexification, and Complementable Universality

`PaperLib.Analysis.BanachUniversality.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachUniversality/Basic.lean) · 35 public theorems · 4 definitions · 842 lines

Under standard Lean axioms, functional-analytic foundations for complementably universal Banach spaces with respect to the family $\mathcal{D}_0^{\mathbb{K}} = \{X^* : X \le C_0(\mathbb{N}, \mathbb{K}) \text{ closed}\}$ of duals of closed subspaces of $c_0(\mathbb{K})$ ($\mathbb{K} \in \{\mathbb{R}, \mathbb{C}\}$).

**Main declarations**

- `ContinuousLinearMap.IsComplementedSubspaceIso.restrictScalars`, `ContinuousLinearMap.IsComplementedSubspaceIso.dual`, `ContinuousLinearMap.IsComplementedSubspaceIso.surjective_inclusionInDoubleDual`, `ContinuousLinearMap.norm_le_opNorm_mul_norm_of_comp_eq_id`, `ContinuousLinearMap.isClosedEmbedding_of_comp_eq_id`, `ContinuousLinearMap.isComplementedSubspaceIso_iff_exists_closedComplemented`, `ContinuousLinearMap.isComplementedSubspaceIso_iff_exists_isTopCompl`, `ContinuousLinearMap.isComplementedSubspaceIso_iff_exists_isClosedEmbedding_proj`.
- `ZeroAtInftyContinuousMap.separableSpace_strongDual`, `ZeroAtInftyContinuousMap.separableSpace_strongDual_submodule`.
- `ZeroAtInftyContinuousMap.complexificationEquiv`, `ZeroAtInftyContinuousMap.complexifySubmodule`, `ZeroAtInftyContinuousMap.isClosed_complexifySubmodule`, `ZeroAtInftyContinuousMap.complexificationSubmoduleEquiv`.
- `NormedSpace.IsComplementablyUniversalDualC0`, `NormedSpace.isComplementablyUniversalDualC0_restrictScalars_of_complex`.
- `ContinuousLinearMap.isComplementedSubspaceIso_of_finiteDimensional_of_injective`, `ZeroAtInftyContinuousMap.isComplementedSubspaceIso_strongDual_of_finiteDimensional`, `NormedSpace.not_isComplementedSubspaceIso_strongDual_c0_of_reflexive`, `NormedSpace.not_isComplementablyUniversalDualC0_of_reflexive`, `NormedSpace.not_isComplementablyUniversalDualC0_lp_two`, `NormedSpace.not_isComplementablyUniversalDualC0_self`.
- `NormedSpace.isComplementablyUniversalDualC0_lp_one_strongDual_closedSubmodule`, `NormedSpace.not_separableSpace_lp_one_strongDual_closedSubmodule`, `NormedSpace.exists_nonseparable_banach_isComplementablyUniversalDualC0`.

**Literature-linked results**

- *theorem, close match* — Proves complemented factorization lemmas, C_0 complexification preservation, and structural criteria for complementable universality. (35 declarations; Johnson & Szankowski 1976; Kadec 1971; Albiac & Kalton 2016)

**Sources**: [Lindenstrauss & Tzafriri 1977](https://doi.org/10.1007/978-3-642-66557-8), *Classical Banach Spaces I*; [Wojtaszczyk 1991](https://doi.org/10.1017/cbo9780511608735), *Banach Spaces for Analysts*; [Johnson & Szankowski 1976](https://doi.org/10.4064/sm-58-1-91-97), *Complementably universal Banach spaces*; [Albiac & Kalton 2016](https://doi.org/10.1007/978-3-319-31557-7), *Topics in Banach Space Theory*; [Kadec 1971](https://doi.org/10.4064/sm-40-1-85-89), *On complementably universal Banach spaces*


### Duality and Weak*-Compactness for Countable $c_0$-Sums of Finite-Dimensional Spaces

`PaperLib.Analysis.BanachUniversality.C0Dual` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachUniversality/C0Dual.lean) · 16 public theorems · 7 definitions · 723 lines

Establishes the isometric duality `(c0Sum (fun m ↦ StrongDual ℝ (G m)))* ≃ₗᵢ[ℝ] lp G 1` for finite-dimensional normed spaces `G m`, the quotient dual equivalence `(c0Sum ⧸ W)* ≃L[ℝ] Wᗮ`, and coordinatewise sequential weak*-compactness of the unit ball of `Wᗮ` inside `lp G 1`.

**Public declarations** (extracted from source; the module docstring lists none)

`c0Sum`, `mem_c0Sum`, `isClosed_c0Sum`, `singleC0`, `singleC0_apply_same`, `singleC0_apply_ne`, `coe_sum_singleC0`, `norm_singleC0_sum_le`, `tendsto_sum_singleC0`, `summable_pairing`, `pairing_bound`, `pairingCLM`, `lpOnePairing`, `lpOnePairing_apply`, `annihilatorSubmodule`, `mem_annihilatorSubmodule`, `c0SumDualEquiv`, `c0SumDualEquiv_apply`, `quotientDualEquiv`, `quotientDualEquiv_val`, `quotientDualEquiv_symm_apply_mk`, `quotientDualEquiv_symm_apply_mkQL`, `annihilator_ball_seqCompact`

**Literature-linked results**

- *theorem, close match* — Proves the isometric dual identification (c_0(X_n))^* = l_1(X_n^*) and weak* sequential compactness of dual balls. (16 declarations; Johnson & Zippin 1974; Albiac & Kalton 2016)

**Sources**: [Lindenstrauss & Tzafriri 1977](https://doi.org/10.1007/978-3-642-66557-8), *Classical Banach Spaces I*; [Defant & Floret 1993](https://doi.org/10.1016/s0304-0208(08)x7019-7), *Tensor Norms and Operator Ideals*; [Johnson & Zippin 1974](https://doi.org/10.1007/bf02756824), *Subspaces and quotient spaces of (Sigma G_n)_lp and (Sigma G_n)_c0*; [Albiac & Kalton 2016](https://doi.org/10.1007/978-3-319-31557-7), *Topics in Banach Space Theory*


### Cotype-$p$ Bounds for $\ell_r^N$ and $\ell_1$-Direct Sums

`PaperLib.Analysis.BanachUniversality.CotypeLp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachUniversality/CotypeLp.lean) · 8 public theorems · 0 definitions · 425 lines

Proves scalar Khintchine lower bounds, cotype-$p$ (`2 ≤ r ≤ p ≤ 4`) for finite-dimensional `PiLp` spaces `PiLp (ENNReal.ofReal r) (fun _ : Fin N ↦ ℝ)`, and stability of Rademacher cotype-$p$ under $\ell_1$-direct sums `lp X 1`.

**Public declarations** (extracted from source; the module docstring lists none)

`bool_mean_rpow_le`, `sum_rpow_le_rpow_sum`, `sum_boolSign_mul`, `rademacher_l2_scalar`, `khintchine_lower_scalar`, `piLp_cotype_self`, `piLp_cotype_l1`, `lp_one_cotype_l1`

**Literature-linked results**

- *theorem, close match* — Proves finite-dimensional cotype bounds for l_r^N and l_1-direct sums used in universality obstructions. (8 declarations; Hytönen, van Neerven, Veraar & Weis 2016; Haagerup 1981; Johnson & Szankowski 1976)

**Sources**: [Lindenstrauss & Tzafriri 1979](https://doi.org/10.1007/978-3-662-35347-9), *Classical Banach Spaces II*; [Wojtaszczyk 1991](https://doi.org/10.1017/cbo9780511608735), *Banach Spaces for Analysts*; [Hytönen, van Neerven, Veraar & Weis 2016](https://doi.org/10.1007/978-3-319-48520-1), *Analysis in Banach Spaces*; [Haagerup 1981](https://doi.org/10.4064/sm-70-3-231-283), *The best constants in the Khintchine inequality*; [Johnson & Szankowski 1976](https://doi.org/10.4064/sm-58-1-91-97), *Complementably universal Banach spaces*


### Cauchy Trace Stability for Davie's Space

`PaperLib.Analysis.BanachUniversality.DavieCauchy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachUniversality/DavieCauchy.lean) · 9 public theorems · 5 definitions · 912 lines

Proves the uniform Cauchy tail estimate for `davieTrace α k T` as `k → ∞` using the Hadamard/Hoeffding discrepancy bounds `σIdx_gram_le` and `θSign_sum_le`.

**Public declarations** (extracted from source; the module docstring lists none)

`davieTrace`, `sigAvg`, `tauAvg`, `davieTrace_eq`, `tauAvg_eq_sigAvg_succ`, `davieV`, `sigAvg_sub_tauAvg_eq`, `norm_davieV_le`, `sigAvg_sub_tauAvg_abs_le`, `davieTrace_succ_sub_abs_le`, `davieTail`, `davieTail_zero`, `tendsto_davieTail`, `davie_hCauchy`

**Literature-linked results**

- *theorem, close match* — Proves Cauchy trace stability across adjacent Hadamard blocks in Davie's space. (9 declarations; Davie 1973; Enflo 1973; Szankowski 1978)

**Sources**: [Lindenstrauss & Tzafriri 1977](https://doi.org/10.1007/978-3-642-66557-8), *Classical Banach Spaces I*; [Wojtaszczyk 1991](https://doi.org/10.1017/cbo9780511608735), *Banach Spaces for Analysts*; [Davie 1973](https://doi.org/10.1112/blms/5.3.261), *The Approximation Problem for Banach Spaces*; [Enflo 1973](https://doi.org/10.1007/bf02392270), *A counterexample to the approximation problem in Banach spaces*; [Szankowski 1978](https://doi.org/10.1007/bf02760833), *Subspaces without the approximation property*


### Davie's Hadamard Block Partition and Sign Selection

`PaperLib.Analysis.BanachUniversality.DaviePartition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachUniversality/DaviePartition.lean) · 23 public theorems · 12 definitions · 308 lines

Defines the block dimensions `d m = 12 * 2^m` and `M m = 4 * 2^m`, chooses the `1/3` vs `2/3` index partition `σIdx m : Fin (M m) → Fin (d m)` and `τIdx m : Fin (2 * M m) → Fin (d m)`, and constructs random coupling signs `θSign m : Fin (2 * M m) → Bool` with small off-diagonal overlap bounds via `hoeffding_exists`.

**Public declarations** (extracted from source; the module docstring lists none)

`d`, `M`, `d_pos`, `M_pos`, `d_eq_mul_three`, `two_mul_M`, `tripleEquiv`, `pairMEquiv`, `other3`, `other3_ne`, `other3_inj`, `sum_fin3_split`, `bound1`, `bound1_nonneg`, `exists_cSeq`, `cSeq`, `σIdx`, `τIdx`, `πIdx`, `σIdx_gram_le`, `σIdx_inj`, `τIdx_inj`, `σIdx_ne_τIdx`, `sum_split_σ_τ`, `bound2`, `bound2_nonneg`, `exists_θSign`, `θSign`, `θSign_sum_le`, `d_zero`, `M_zero`, `d_def`, `M_def`, `bound1_def`, `bound2_def`

**Literature-linked results**

- *theorem, close match* — Proves via Hoeffding concentration the existence of deterministic partitions and signs satisfying Davie's off-diagonal cancellation bounds. (23 declarations; Davie 1973; Hoeffding 1963; Szankowski 1978)

**Sources**: [Lindenstrauss & Tzafriri 1977](https://doi.org/10.1007/978-3-642-66557-8), *Classical Banach Spaces I*; [Wojtaszczyk 1991](https://doi.org/10.1017/cbo9780511608735), *Banach Spaces for Analysts*; [Davie 1973](https://doi.org/10.1112/blms/5.3.261), *The Approximation Problem for Banach Spaces*; [Hoeffding 1963](https://doi.org/10.1080/01621459.1963.10500830), *Probability Inequalities for Sums of Bounded Random Variables*; [Szankowski 1978](https://doi.org/10.1007/bf02760833), *Subspaces without the approximation property*


### Davie's Space `Z_α` and Test System `(u_{α,k}, φ_{α,k})`

`PaperLib.Analysis.BanachUniversality.DavieSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachUniversality/DavieSpace.lean) · 27 public theorems · 14 definitions · 508 lines

Constructs Davie's subspace `davieZ α ≤ lp (davieG α) 1` as the annihilator of a closed subspace `davieW α ≤ c0Sum (fun m ↦ StrongDual ℝ (davieG α m))` for `α ∈ Set.Ioo (3 : ℝ) 4`, along with the canonical test vectors `davieU α k` and dual functionals `daviePhi α k`.

**Public declarations** (extracted from source; the module docstring lists none)

`DavieParam`, `davieParam_uncountable`, `davieG`, `singleLp`, `singleLp_apply_same`, `singleLp_apply_ne`, `norm_singleLp`, `lpOnePairing_singleC0`, `hadamardVec`, `hadamardVec_apply`, `norm_hadamardVec`, `rowFun`, `rowFun_apply`, `rowFun_hadamardVec`, `genW`, `davieW`, `davieZ`, `mem_davieZ_iff`, `lpOnePairing_genW`, `davieG0Val`, `davieG0Val_mem`, `davieG0`, `davieGVal`, `davieGVal_mem`, `davieGVec`, `davieU`, `davieU_zero`, `davieU_succ`, `davieG0_coord_zero`, `davieG0_coord_ne`, `davieGVec_coord_self`, `davieGVec_coord_succ`, `davieGVec_coord_ne`, `lp_finset_sum_apply`, `piLp_finset_sum_apply`, `davieU_coord_self`, `daviePhi`, `daviePhi_apply`, `norm_daviePhi_le`, `daviePhi_davieU_self` …

**Literature-linked results**

- *theorem, close match* — Proves norm estimates on Hadamard test vectors and dual functionals in Davie's space. (27 declarations; Davie 1973; Enflo 1973; Szankowski 1978)

**Sources**: [Lindenstrauss & Tzafriri 1977](https://doi.org/10.1007/978-3-642-66557-8), *Classical Banach Spaces I*; [Wojtaszczyk 1991](https://doi.org/10.1017/cbo9780511608735), *Banach Spaces for Analysts*; [Davie 1973](https://doi.org/10.1112/blms/5.3.261), *The Approximation Problem for Banach Spaces*; [Enflo 1973](https://doi.org/10.1007/bf02392270), *A counterexample to the approximation problem in Banach spaces*; [Szankowski 1978](https://doi.org/10.1007/bf02760833), *Subspaces without the approximation property*


### Rademacher Bounds for Davie's Space

`PaperLib.Analysis.BanachUniversality.DavieTrace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachUniversality/DavieTrace.lean) · 2 public theorems · 0 definitions · 561 lines

Proves average Rademacher upper bounds for `ℓ_p^L` vectors and for the block vectors `davieU α k` in Davie's space (`α : DavieParam`).

**Main results**

- `NormedSpace.JohnsonSzankowski.piLp_rademacher_avg_le`: average Rademacher `ℓ_p^L` norm bound `3 * L ^ (1 / p)` for `1 ≤ p ≤ 4` when each coordinate vector has `ℓ_2` norm at most `1`.
- `NormedSpace.JohnsonSzankowski.davieU_rademacher_avg_le`: uniform average Rademacher bound `(2 ^ d k)⁻¹ * ∑ ε, ‖rademacherSum (davieU α k) ε‖ ≤ 10 * (d k) ^ (1 / α.1)`.

**Literature-linked results**

- *theorem, close match* — Proves Rademacher and Cauchy trace bounds for operators factoring through Davie's space. (2 declarations; Davie 1973; Enflo 1973; Szankowski 1978)

**Sources**: [Lindenstrauss & Tzafriri 1977](https://doi.org/10.1007/978-3-642-66557-8), *Classical Banach Spaces I*; [Wojtaszczyk 1991](https://doi.org/10.1017/cbo9780511608735), *Banach Spaces for Analysts*; [Davie 1973](https://doi.org/10.1112/blms/5.3.261), *The Approximation Problem for Banach Spaces*; [Enflo 1973](https://doi.org/10.1007/bf02392270), *A counterexample to the approximation problem in Banach spaces*; [Szankowski 1978](https://doi.org/10.1007/bf02760833), *Subspaces without the approximation property*


### Average-Rademacher Trace-Factorization Decay Bounds

`PaperLib.Analysis.BanachUniversality.FactorAvg` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachUniversality/FactorAvg.lean) · 2 public theorems · 0 definitions · 153 lines

Proves a general trace-factorization decay bound for operators factoring through a normed space satisfying an `L₁`-Rademacher cotype-`q` inequality, together with its specialization to subspaces of `ℓ₁`-direct sums of finite-dimensional `ℓ_r` spaces (`2 ≤ r m ≤ q ≤ 4`).

**Main declarations**

- `PaperLib.NormedSpace.factor_trace_bound_of_cotype_l1`: abstract average-Rademacher trace-factorization bound through a space satisfying an `L₁`-Rademacher cotype-`q` inequality.
- `PaperLib.NormedSpace.factor_trace_bound_avg`: specialization to subspaces of `ℓ₁`-direct sums of finite-dimensional `PiLp` spaces with `2 ≤ r m ≤ q ≤ 4`.

**Literature-linked results**

- *theorem, close match* — Proves the average-Rademacher trace-factorization decay bound for subspaces of l1-sums of finite-dimensional l_r spaces. (1 declaration; Davie 1973; Johnson & Szankowski 1976)

**Sources**: [Lindenstrauss & Tzafriri 1977](https://doi.org/10.1007/978-3-642-66557-8), *Classical Banach Spaces I*; [Defant & Floret 1993](https://doi.org/10.1016/s0304-0208(08)x7019-7), *Tensor Norms and Operator Ideals*; [Davie 1973](https://doi.org/10.1112/blms/5.3.261), *The Approximation Problem for Banach Spaces*; [Johnson & Szankowski 1976](https://doi.org/10.4064/sm-58-1-91-97), *Complementably universal Banach spaces*


### Factorization Decay Through $\ell_1$-Sums of $\ell_r^d$ Spaces

`PaperLib.Analysis.BanachUniversality.FactorDecay` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachUniversality/FactorDecay.lean) · 5 public theorems · 0 definitions · 406 lines

Proves the key trace-factorization decay bound needed for the Johnson–Szankowski theorem: if an operator on `Zα` factors through a subspace `Zβ ≤ lp G 1` where `G m = ℓ_{r m}^{d m}` and all tail coordinates `m ∉ F` satisfy `2 ≤ r m ≤ q ≤ 4`, then the normalized trace over an `N`-element system `u` with upper Rademacher bound `N^{1/p}` decays like `D * N^{1/p - 1} + 6 * N^{1/p - 1/q}`, where `D = ∑ m ∈ F, d m`.

**Public declarations** (extracted from source; the module docstring lists none)

`finset_mean_rpow_le`, `sum_le_card_rpow`, `piLp_norm_le_sum_abs`, `sum_abs_functional_le_rademacher`, `factor_trace_bound`

**Literature-linked results**

- *theorem, close match* — Proves quantitative decay of trace functionals for operators factoring through l_1-sums of finite-dimensional l_r spaces. (5 declarations; Johnson & Szankowski 1976; Szankowski 1978; Davie 1973)

**Sources**: [Lindenstrauss & Tzafriri 1979](https://doi.org/10.1007/978-3-662-35347-9), *Classical Banach Spaces II*; [Defant & Floret 1993](https://doi.org/10.1016/s0304-0208(08)x7019-7), *Tensor Norms and Operator Ideals*; [Johnson & Szankowski 1976](https://doi.org/10.4064/sm-58-1-91-97), *Complementably universal Banach spaces*; [Szankowski 1978](https://doi.org/10.1007/bf02760833), *Subspaces without the approximation property*; [Davie 1973](https://doi.org/10.1112/blms/5.3.261), *The Approximation Problem for Banach Spaces*


### Explicit Real Hadamard Matrices of Order `12 * 2^m`

`PaperLib.Analysis.BanachUniversality.Hadamard` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachUniversality/Hadamard.lean) · 14 public theorems · 5 definitions · 240 lines

Constructs an explicit `12 × 12` Paley-type Hadamard matrix `H12`, the `2^m × 2^m` Walsh–Hadamard matrices `walsh m`, and their Kronecker product `hadamardMat m` of order `12 * 2^m`, proving `±1` entry bounds and row/column orthogonality.

**Public declarations** (extracted from source; the module docstring lists none)

`h12Z`, `h12Z_pm`, `h12Z_row_ortho`, `h12Z_col_ortho`, `h12`, `abs_h12`, `h12_row_ortho`, `h12_col_ortho`, `pow2Equiv`, `walsh`, `abs_walsh`, `walsh_symm`, `walsh_row_ortho`, `walsh_col_ortho`, `hadamardMat`, `abs_hadamardMat`, `hadamardMat_row_ortho`, `hadamardMat_col_ortho`, `hadamardMat_sq`

**Literature-linked results**

- *theorem, close match* — Proves +/-1 entry bounds and exact row and column orthogonality of the 12 * 2^m Hadamard matrices. (14 declarations; Paley 1933; Davie 1973)

**Sources**: [Lindenstrauss & Tzafriri 1977](https://doi.org/10.1007/978-3-642-66557-8), *Classical Banach Spaces I*; [Wojtaszczyk 1991](https://doi.org/10.1017/cbo9780511608735), *Banach Spaces for Analysts*; [Paley 1933](https://doi.org/10.1002/sapm1933121311), *On Orthogonal Matrices*; [Davie 1973](https://doi.org/10.1112/blms/5.3.261), *The Approximation Problem for Banach Spaces*


### Finite Hoeffding Concentration Bound

`PaperLib.Analysis.BanachUniversality.Hoeffding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachUniversality/Hoeffding.lean) · 4 public theorems · 0 definitions · 265 lines

Proves convexity-based exponential moment bounds for centered finite random variables, and deterministic existence of finite sign/partition choices via Hoeffding's union bound.

**Public declarations** (extracted from source; the module docstring lists none)

`cosh_le_exp_half_sq`, `avg_exp_le_of_sum_zero`, `hoeffding_prod_exp`, `hoeffding_exists`

**Literature-linked results**

- *theorem, exact match* — Proves the finite exponential Hoeffding concentration inequality for symmetric +/-1 sums. (4 declarations; Hoeffding 1963)

**Sources**: [Hytönen, van Neerven, Veraar & Weis 2016](https://doi.org/10.1007/978-3-319-48520-1), *Analysis in Banach Spaces*; [Wojtaszczyk 1991](https://doi.org/10.1017/cbo9780511608735), *Banach Spaces for Analysts*; [Hoeffding 1963](https://doi.org/10.1080/01621459.1963.10500830), *Probability Inequalities for Sums of Bounded Random Variables*


### Johnson–Szankowski Non-Universality Pillar and Corollaries

`PaperLib.Analysis.BanachUniversality.JohnsonSzankowski` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachUniversality/JohnsonSzankowski.lean) · 19 public theorems · 5 definitions · 726 lines

This module pairs (under standard Lean axioms) functional-analytic foundations (reflexive and finite-dimensional base cases, general `RCLike` scalar-restriction reduction, universe-polymorphic non-separable Banach sharpness witness, and `Small.{0}` universe-lowering transfer for separable Banach spaces) with the canonical proved megatheorem for the Johnson–Szankowski (2009) non-universality theorem and its unconditional `@[megatheorem_corollary]` consequences:

- **Base cases (under standard Lean axioms), scalar reduction, and non-separable sharpness**:
- Concrete negative base cases showing that $\ell^2(\mathbb{N}, \mathbb{R})$ and $\mathbb{R}$ are not complementably universal for $\mathcal{D}_0^{\mathbb{R}}$ (`NormedSpace.not_isComplementablyUniversalDualC0_lp_two_real`, `NormedSpace.not_isComplementablyUniversalDualC0_real_self`), alongside the positive finite-rank complementability witness (`NormedSpace.isComplementedSubspaceIso_strongDual_c0_finiteDimensional_real`).
- General `RCLike` scalar-restriction reduction (`NormedSpace.isComplementablyUniversalDualC0_restrictScalars`), showing that for any `RCLike` scalar field `𝕜`, complementable universality for $\mathcal{D}_0^{\mathbb{K}}$ descends to complementable universality for $\mathcal{D}_0^{\mathbb{R}}$ on the underlying real space.
- Universe-polymorphic sharpness witness (`NormedSpace.exists_nonseparable_real_banach_isComplementablyUniversalDualC0`), exhibiting in every universe `u` a non-separable real Banach space that is complementably universal for $\mathcal{D}_0^{\mathbb{R}}$.
- Under standard Lean axioms, universe-lowering transfer (`NormedSpace.not_isComplementablyUniversalDualC0_real_of_zero`) lifting non-universality from separable real Banach spaces in `Type 0` to every universe `Type u`.
- **Canonical Johnson–Szankowski megatheorem (`thm:bu-johnson-szankowski`)**:
- `NormedSpace.johnson_szankowski_not_isComplementablyUniversalDualC0_real`: proved missing-pillar theorem (Johnson and Szankowski, *Complementably universal Banach spaces, II*, J. Funct. Anal. 257 (2009), 3395–3408, Theorem 2.3) asserting that no separable real Banach space is complementably universal for $\mathcal{D}_0^{\mathbb{R}}$.
- **Unconditional `@[megatheorem_corollary]` consequences (`cor:bu-johnson-szankowski-complex`)**:
- Non-universality in every universe `u` for separable real Banach spaces (`NormedSpace.not_isComplementablyUniversalDualC0_real`), separable complex Banach spaces (`NormedSpace.not_isComplementablyUniversalDualC0_complex`), and arbitrary separable `RCLike`-Banach spaces (`NormedSpace.not_isComplementablyUniversalDualC0`).
- Existential closed-subspace witnesses in complemented-isomorphism, continuous left-inverse factorization, and closed-complemented submodule forms across $\mathbb{R}$, $\mathbb{C}$, and arbitrary `RCLike` fields.

**Main declarations**

- `NormedSpace.not_isComplementablyUniversalDualC0_lp_two_real`, `NormedSpace.not_isComplementablyUniversalDualC0_real_self`, `NormedSpace.isComplementedSubspaceIso_strongDual_c0_finiteDimensional_real`: proved in Lean with standard axioms, base cases for $\mathcal{D}_0^{\mathbb{R}}$.
- `NormedSpace.isComplementablyUniversalDualC0_restrictScalars`: proved in Lean with standard axioms, scalar-restriction reduction from $\mathcal{D}_0^{\mathbb{K}}$ to $\mathcal{D}_0^{\mathbb{R}}$ for any `RCLike` field `𝕜`.
- `NormedSpace.exists_nonseparable_real_banach_isComplementablyUniversalDualC0`: proved in Lean with standard axioms, non-separable real Banach sharpness witness in every universe `u`.
- `NormedSpace.not_isComplementablyUniversalDualC0_real_of_zero`: proved in Lean with standard axioms, universe transfer from `Type 0` to `Type u`.
- `NormedSpace.johnson_szankowski_not_isComplementablyUniversalDualC0_real`: canonical Johnson–Szankowski (2009, Theorem 2.3) `megatheorem`.
- `NormedSpace.not_isComplementablyUniversalDualC0_real`, `NormedSpace.not_isComplementablyUniversalDualC0_complex`, `NormedSpace.not_isComplementablyUniversalDualC0`, `NormedSpace.exists_closed_submodule_not_isComplementedSubspaceIso_real`, `NormedSpace.exists_closed_submodule_not_isComplementedSubspaceIso_complex`, `NormedSpace.exists_closed_submodule_not_isComplementedSubspaceIso`, `NormedSpace.exists_closed_submodule_dual_not_exists_continuous_leftInverse_real`, `NormedSpace.exists_closed_submodule_dual_not_exists_continuous_leftInverse_complex`, `NormedSpace.exists_closed_submodule_dual_not_exists_continuous_leftInverse`, `NormedSpace.exists_closed_submodule_not_closedComplemented_real`, `NormedSpace.exists_closed_submodule_not_closedComplemented_complex`, `NormedSpace.exists_closed_submodule_not_closedComplemented`: unconditional `@[megatheorem_corollary]` non-universality and existential closed-subspace specializations.

**Literature-linked results**

- *theorem, close match* — Proves the Johnson-Szankowski non-universality theorem showing that no separable Banach space complementably contains all separable Banach spaces (including dual C_0 and dual separable universality obstructions). (19 declarations; Johnson & Szankowski 1976; Szankowski 1978; Davie 1973; Enflo 1973)

**Sources**: [Lindenstrauss & Tzafriri 1977](https://doi.org/10.1007/978-3-642-66557-8), *Classical Banach Spaces I*; [Lindenstrauss & Tzafriri 1979](https://doi.org/10.1007/978-3-662-35347-9), *Classical Banach Spaces II*; [Johnson & Szankowski 1976](https://doi.org/10.4064/sm-58-1-91-97), *Complementably universal Banach spaces*; [Szankowski 1978](https://doi.org/10.1007/bf02760833), *Subspaces without the approximation property*; [Davie 1973](https://doi.org/10.1112/blms/5.3.261), *The Approximation Problem for Banach Spaces*; [Enflo 1973](https://doi.org/10.1007/bf02392270), *A counterexample to the approximation problem in Banach spaces*


### Elementary Kahane Inequality for Finite Rademacher Sums

`PaperLib.Analysis.BanachUniversality.KahaneCotype` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachUniversality/KahaneCotype.lean) · 9 public theorems · 2 definitions · 447 lines

Proves the Bonami two-point $L_4$-$L_2$ inequality for vectors in any real normed space and deduces the vector-valued Kahane moment comparison inequalities for finite Rademacher sums.

**Public declarations** (extracted from source; the module docstring lists none)

`boolSign`, `boolSign_true`, `boolSign_false`, `abs_boolSign`, `boolSign_sq`, `two_point_bonami_norm`, `finite_minkowski_l2_sq`, `rademacherSum`, `rademacherSum_def`, `kahane_l4_l2`, `kahane_l2_l1`

**Literature-linked results**

- *theorem, close match* — Proves an elementary Bonami-Kahane L_4-L_2 inequality for finite Rademacher sums in real normed spaces. (9 declarations; Hytönen, van Neerven, Veraar & Weis 2016; Haagerup 1981)

**Sources**: [Lindenstrauss & Tzafriri 1979](https://doi.org/10.1007/978-3-662-35347-9), *Classical Banach Spaces II*; [Albiac & Kalton 2016](https://doi.org/10.1007/978-3-319-31557-7), *Topics in Banach Space Theory*; [Hytönen, van Neerven, Veraar & Weis 2016](https://doi.org/10.1007/978-3-319-48520-1), *Analysis in Banach Spaces*; [Haagerup 1981](https://doi.org/10.4064/sm-70-3-231-283), *The best constants in the Khintchine inequality*


### Johnson–Zippin Dual Quotient Embedding into $C_0(\mathbb{N}, \mathbb{R})$

`PaperLib.Analysis.BanachUniversality.QuotientC0` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachUniversality/QuotientC0.lean) · 18 public theorems · 2 definitions · 1,126 lines

Proves the Johnson–Zippin (1974) theorem in the finite-dimensional coordinate case: for any closed subspace `W ≤ c0Sum (fun m ↦ StrongDual ℝ (G m))` with `FiniteDimensional ℝ (G m)`, the quotient `c0Sum (fun m ↦ StrongDual ℝ (G m)) ⧸ W` is isomorphic to a closed subspace of `C₀(ℕ, ℝ)`. Consequently, if `E` is complementably universal for duals of closed subspaces of `C₀(ℕ, ℝ)`, then `annihilatorSubmodule G W` embeds as a complemented subspace of `E`.

**Public declarations** (extracted from source; the module docstring lists none)

`prefixLp`, `tailLp`, `prefixLp_apply`, `tailLp_apply`, `prefixLp_add_tailLp`, `norm_prefixLp_eq_sum`, `norm_tailLp_eq_tsum`, `norm_prefixLp_add_norm_tailLp`, `norm_prefixLp_le_self`, `norm_tailLp_le_self`, `norm_prefixLp_mono`, `norm_tailLp_anti`, `tendsto_norm_tailLp`, `tendsto_norm_prefixLp_of_coord`, `abs_lpOnePairing_tail_le`, `finiteDimensional_range_prefixLp`, `norm_quotientDualEquiv_symm_le`, `johnson_zippin_approx`, `exists_closedSubmodule_c0_iso`, `isComplementedSubspaceIso_annihilator_of_universal`

**Literature-linked results**

- *theorem, close match* — Proves Johnson-Zippin's theorem embedding countable l_1-sums (and separable dual quotients) into C_0(N). (18 declarations; Johnson & Zippin 1974; Pełczyński 1969; Albiac & Kalton 2016)

**Sources**: [Lindenstrauss & Tzafriri 1977](https://doi.org/10.1007/978-3-642-66557-8), *Classical Banach Spaces I*; [Wojtaszczyk 1991](https://doi.org/10.1017/cbo9780511608735), *Banach Spaces for Analysts*; [Johnson & Zippin 1974](https://doi.org/10.1007/bf02756824), *Subspaces and quotient spaces of (Sigma G_n)_lp and (Sigma G_n)_c0*; [Pełczyński 1969](https://doi.org/10.4064/sm-32-3-247-268), *Universal bases*; [Albiac & Kalton 2016](https://doi.org/10.1007/978-3-319-31557-7), *Topics in Banach Space Theory*


### Banach–Mazur Universality Theorems for Separable Banach Spaces

`PaperLib.Analysis.BanachUniversality.SeparableUniversal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachUniversality/SeparableUniversal.lean) · 16 public theorems · 11 definitions · 960 lines

Proves the two classical Banach–Mazur universality theorems for separable Banach spaces over $\mathbb{K} \in \{\mathbb{R}, \mathbb{C}\}$ (`[RCLike 𝕜]`) under standard Lean axioms:

1. **$\ell^1(\mathbb{N}, \mathbb{K})$ Quotient Universality**: Every separable Banach space $E$ admits a contractive continuous $\mathbb{K}$-linear surjection $q : \ell^1(\mathbb{N}, \mathbb{K}) \to_L E$ with near-norm-preserving lifts ($\forall y \in E,\, \forall \varepsilon > 0,\, \exists x \in \ell^1,\, q x = y \land \|x\| < \|y\| + \varepsilon$), inducing a linear isometric equivalence $\ell^1(\mathbb{N}, \mathbb{K}) / \ker q \simeq_{\mathrm{li}} E$ onto a closed submodule $M = \ker q$.
2. **$C([0, 1], \mathbb{K})$ Isometric Embedding Universality**: Every separable normed space $E$ embeds linearly and isometrically into $C([0, 1], \mathbb{K})$ by combining the evaluation isometry into $C(B_{E^*}, \mathbb{K})$ on the weak-* compact metrizable closed unit ball $B_{E^*}$, a continuous surjection from the Cantor set onto $B_{E^*}$ via the Hausdorff–Alexandroff theorem, and the affine-interpolation linear isometric extension `ContinuousMap.cantorExtend` across complementary intervals of the Cantor set in $[0, 1]$. When $E$ is complete, this yields a closed isometric embedding into $C([0, 1], \mathbb{K})$.

**Main declarations**

- `lp.exists_surjective_continuousLinearMap_of_separableSpace`
- `lp.exists_closedSubmodule_quotientLinearIsometryEquiv_of_separableSpace`
- `lp.exists_closedSubmodule_quotientContinuousLinearEquiv_of_separableSpace`
- `lp.exists_closedRange_quotientMap_of_separableSpace`
- `ContinuousMap.cantorExtend`, `ContinuousMap.cantorExtend_def`, `ContinuousMap.cantorExtend_apply_of_mem`, `ContinuousMap.cantorExtend_apply_of_notMem`, `ContinuousMap.cantorExtend_zero`, `ContinuousMap.cantorExtend_one`, `ContinuousMap.cantorExtend_comp_inclusion`, `ContinuousMap.norm_cantorExtend`
- `ContinuousMap.exists_linearIsometry_cantorSet_of_separableSpace`
- `ContinuousMap.exists_linearIsometry_Icc_of_separableSpace`
- `ContinuousLinearMap.exists_isEmbedding_Icc_of_separableSpace`
- `ContinuousLinearMap.exists_isClosedEmbedding_Icc_of_separableSpace`
- `ContinuousMap.exists_closedSubmodule_linearIsometryEquiv_Icc_of_separableSpace`

**Literature-linked results**

- *theorem, close match* — Proves Banach-Mazur universality in C([0, 1]) and positive universality embeddings into universal basis spaces. (16 declarations; Kadec 1971; Pełczyński 1969; Albiac & Kalton 2016; Lindenstrauss & Tzafriri 1977)

**Sources**: [Wojtaszczyk 1991](https://doi.org/10.1017/cbo9780511608735), *Banach Spaces for Analysts*; [Hytönen, van Neerven, Veraar & Weis 2016](https://doi.org/10.1007/978-3-319-48520-1), *Analysis in Banach Spaces*; [Kadec 1971](https://doi.org/10.4064/sm-40-1-85-89), *On complementably universal Banach spaces*; [Pełczyński 1969](https://doi.org/10.4064/sm-32-3-247-268), *Universal bases*; [Albiac & Kalton 2016](https://doi.org/10.1007/978-3-319-31557-7), *Topics in Banach Space Theory*; [Lindenstrauss & Tzafriri 1977](https://doi.org/10.1007/978-3-642-66557-8), *Classical Banach Spaces I*


### Abstract Trace-Separation Obstruction for Separable Banach Spaces

`PaperLib.Analysis.BanachUniversality.TraceSeparation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachUniversality/TraceSeparation.lean) · 2 public theorems · 0 definitions · 449 lines

This module proves an abstract, (under standard Lean axioms) separation principle: no separable real Banach space `E` can simultaneously complementably contain an uncountable family of Banach spaces `Z α` indexed by `α : Γ` equipped with almost-disjoint infinite index sets `M α : Set ℕ` and trace-like linear functionals `β α k` (`k ∈ M α`) satisfying:

1. Uniformly bounded evaluation vectors `u α k j` (`‖u α k j‖ ≤ 1`) and duals `φ α k j` (`‖φ α k j‖ ≤ C`) with `β α k id = 1`,
2. Cauchy tail difference `|β α k T - β α k' T| ≤ tail (min k k') * ‖T‖` with `tail m → 0`,
3. Factorization decay: for `k₁ ∈ M α \ M β` sufficiently large, any operator `Z α →L[ℝ] Z α` factoring through `Z β` with factor norms bounded by `M₀` has `|β α k₁ T| ≤ 1 / 4`.

**Public declarations** (extracted from source; the module docstring lists none)

`not_exists_uncountable_trace_family`, `not_exists_uncountable_trace_family_ordered`

**Literature-linked results**

- *theorem, close match* — Proves an abstract trace-separation obstruction preventing a continuum of trace-separated Banach spaces from embedding complementably into a single separable space. (2 declarations; Johnson & Szankowski 1976; Szankowski 1978; Davie 1973)

**Sources**: [Lindenstrauss & Tzafriri 1977](https://doi.org/10.1007/978-3-642-66557-8), *Classical Banach Spaces I*; [Defant & Floret 1993](https://doi.org/10.1016/s0304-0208(08)x7019-7), *Tensor Norms and Operator Ideals*; [Johnson & Szankowski 1976](https://doi.org/10.4064/sm-58-1-91-97), *Complementably universal Banach spaces*; [Szankowski 1978](https://doi.org/10.1007/bf02760833), *Subspaces without the approximation property*; [Davie 1973](https://doi.org/10.1112/blms/5.3.261), *The Approximation Problem for Banach Spaces*


