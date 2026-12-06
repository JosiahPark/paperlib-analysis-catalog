# Schauder Frame

Area `PaperLib.Analysis.SchauderFrame` of DeepMind's PaperLib: 9 modules, 488 public theorems, 54 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Approximate` | 78 | Approximate Schauder Frames, Localization, and Approximate Riesz Sequences |
| `Basic` | 91 | Schauder Frames in Normed and Banach Spaces |
| `Besselian` | 74 | Besselian Pairs and Besselian Schauder Frames |
| `Continuous` | 20 | Continuous Approximate Schauder Frames |
| `KernelDecay` | 38 | Gröchenig's Localized Kernel Decay Bounds |
| `PFrame` | 69 | Indexed Approximate Frames and the Banach `p`-Frame Hierarchy |
| `Unconditional` | 28 | Unconditional Schauder Frames, Dual Frames, and Hilbert Frames |
| `UnconditionalFamily` | 74 | Unconditional Schauder Frame Families, Multipliers, and Reflexive Duality |
| `UnconditionalStabilization` | 16 | Cotype Averaging, Approximate Unconditional Frames, and Dual Stabilization |

### Approximate Schauder Frames, Localization, and Approximate Riesz Sequences

`PaperLib.Analysis.SchauderFrame.Approximate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SchauderFrame/Approximate.lean) · 78 public theorems · 14 definitions · 1,276 lines

Flags: states conjecture(s)

Banach-space theory of approximate Schauder frames (ASFs), bounded-below pairs, intrinsically localized pairs, diagonally dominant partitions / approximate Riesz sequences (ARSs), the Banach-space Feichtinger conjecture in diagonal-dominance form (which fails in general on `lp (fun _ : ℕ ↦ 𝕜) 2` yet holds for localized ASFs), the localization-to-partition theorem, the Hilbert-space Schur bridge to finite unions of Riesz sequences, and non-vacuity and sharpness witnesses on `lp (fun _ : ℕ ↦ 𝕜) 2`.

**Main declarations**

- Approximate Schauder frames (`NormedSpace`): `IsApproxSchauderFrame`, `IsUnconditionalApproxSchauderFrame`, `isApproxSchauderFrame_def`, `isApproxSchauderFrame_iff`, `isApproxSchauderFrame_iff_tendsto_sum`, `isUnconditionalApproxSchauderFrame_def`, `isUnconditionalApproxSchauderFrame_iff`, `IsSchauderFrame.isApproxSchauderFrame`, `IsUnconditionalSchauderFrame.isUnconditionalApproxSchauderFrame`, `IsUnconditionalApproxSchauderFrame.isApproxSchauderFrame`, `IsApproxSchauderFrame.isSchauderFrame_map_symm`, `IsUnconditionalApproxSchauderFrame.isUnconditionalSchauderFrame_map_symm`, `IsApproxSchauderFrame.topologicalClosure_span_eq_top`, `IsApproxSchauderFrame.separableSpace`, `IsApproxSchauderFrame.bddAbove_opNorm_partialSum`, `IsApproxSchauderFrame.map_equiv`, `IsUnconditionalApproxSchauderFrame.map_equiv`, `IsApproxSchauderFrame.splice_zero_left`, `IsUnconditionalApproxSchauderFrame.splice_zero_left`, `eq_of_tendsto_schauderFramePartialSum`, `eq_of_hasSum_dual_smul`, `IsApproxSchauderFrame.existsUnique_equiv`, `IsUnconditionalApproxSchauderFrame.existsUnique_equiv`, `isApproxSchauderFrame_iff_bijective_clm`, `isApproxSchauderFrame_iff_bijective_tendsto`, `isUnconditionalApproxSchauderFrame_iff_bijective_clm`, `isUnconditionalApproxSchauderFrame_iff_bijective_hasSum`, `sum_Icc_pnat_eq_sum_range`, `tendsto_Icc_pnat_iff_range`, `tendsto_Icc_one_iff_range`.
- Bounded-below and localized pairs (`NormedSpace`): `IsBoundedBelowPair`, `isBoundedBelowPair_def`, `isBoundedBelowPair_iff`, `isBoundedBelowPair_iff_pos_iInf`, `not_isBoundedBelowPair_of_subsingleton`, `IsBoundedBelowPair.map_equiv`, `IsLocalizedPairWith`, `isLocalizedPairWith_def`, `isLocalizedPairWith_iff`, `IsLocalizedPairWith.summable_norm_dual_apply`, `IsLocalizedPairWith.summable_norm_dual_apply_offDiag`, `IsLocalizedPairWith.map_equiv`, `IsLocalizedPair`, `isLocalizedPair_def`, `isLocalizedPair_iff`, `IsLocalizedPair.map_equiv`.
- Diagonally dominant pairs and approximate Riesz sequences (`NormedSpace`): `IsDiagDominantPairOn`, `isDiagDominantPairOn_def`, `isDiagDominantPairOn_iff`, `isDiagDominantPairOn_iff_pos_iInf`, `IsDiagDominantPairOn.map_equiv`, `IsFiniteUnionOfDiagDominantPairs`, `isFiniteUnionOfDiagDominantPairs_def`, `isFiniteUnionOfDiagDominantPairs_iff`, `IsFiniteUnionOfDiagDominantPairs.isBoundedBelowPair`, `IsFiniteUnionOfDiagDominantPairs.map_equiv`, `IsApproxRieszSequence`, `isApproxRieszSequence_def`, `isApproxRieszSequence_iff`, `IsApproxRieszSequence.map_equiv`.
- Banach-space Feichtinger conjecture (`NormedSpace`, diagonal-dominance form): `BanachFeichtingerConjectureFor`, `banachFeichtingerConjectureFor_def`, `banachFeichtingerConjectureFor_iff`, `BanachFeichtingerConjectureUniv`, `banachFeichtingerConjectureUniv_def`, `banachFeichtingerConjectureUniv_iff`, `BanachFeichtingerConjecture`, `banachFeichtingerConjecture_def`, `banachFeichtingerConjecture_iff`, `banachFeichtingerConjectureFor_congr`, `banachFeichtingerConjectureFor_of_subsingleton`.
- Localization-to-partition theorem (`NormedSpace`): `isDiagDominantPairOn_mod_of_isLocalizedPairWith`, `IsFiniteUnionOfDiagDominantPairs.of_isBoundedBelow_of_isLocalized`, `IsApproxRieszSequence.of_isBoundedBelow_of_isLocalized`.
- Hilbert-space Schur bridge (`InnerProductSpace`): `InnerProductSpace.isRieszSequence_of_isDiagDominantPairOn`, `InnerProductSpace.IsApproxSchauderFrame.norm_sq_le_two_mul_const`, `InnerProductSpace.IsApproxRieszSequence.isFiniteUnionOfRieszSequences`.
- Non-vacuity and sharpness witnesses (`NormedSpace`): `isUnconditionalApproxSchauderFrame_lp_two_dup`, `isApproxSchauderFrame_lp_two_dup`, `isBoundedBelowPair_lp_two_dup`, `isLocalizedPairWith_lp_two_dup`, `isLocalizedPair_lp_two_dup`, `not_isDiagDominantPairOn_univ_lp_two_dup`, `isFiniteUnionOfDiagDominantPairs_lp_two_dup`, `isApproxRieszSequence_lp_two_dup`, `not_isBoundedBelowPair_zero`, `not_isApproxSchauderFrame_zero`.

**Literature-linked results**

- *conjecture, close match* — States the Banach-space Feichtinger conjecture in diagonal-dominance form for a fixed localized bounded-below approximate Schauder frame pair on a seminormed space. (1 declaration; Casazza, Christensen, Lindner & Vershynin 2004; Bownik, Casazza, Marcus & Speegle 2016)
- *conjecture, close match* — States the universal Banach-space Feichtinger conjecture over a fixed Banach space and scalar field asserting that every bounded-below localized approximate Schauder frame admits a finite diagonally dominant partition. (1 declaration; Casazza, Christensen, Lindner & Vershynin 2004; Marcus, Spielman & Srivastava 2015)
- *conjecture, close match* — States the full Banach-space Feichtinger conjecture over all Banach spaces, formulating whether every localized bounded-below approximate Schauder frame decomposes into finitely many approximate Riesz sequences. (1 declaration; Casazza, Christensen, Lindner & Vershynin 2004; Bownik, Casazza, Marcus & Speegle 2016; Marcus, Spielman & Srivastava 2015)

**Sources**: [Christensen 2003](https://doi.org/10.1007/978-0-8176-8224-8), *An Introduction to Frames and Riesz Bases*; [Gröchenig 2001](https://doi.org/10.1007/978-1-4612-0003-1), *Foundations of Time-Frequency Analysis*; [Heil 2010](https://doi.org/10.1007/978-0-8176-4687-5), *A Basis Theory Primer*; [Gröchenig 2003](https://doi.org/10.1023/a:1021368609918), *Localized Frames Are Finite Unions of Riesz Sequences*; [Casazza, Christensen, Lindner & Vershynin 2004](https://doi.org/10.1090/s0002-9939-04-07594-x), *Frames and the Feichtinger conjecture*; [Bownik, Casazza, Marcus & Speegle 2016](https://doi.org/10.1515/crelle-2016-0032), *Improved bounds in Weaver and Feichtinger conjectures*; [Marcus, Spielman & Srivastava 2015](https://doi.org/10.4007/annals.2015.182.1.8), *Interlacing families II: Mixed characteristic polynomials and the Kadison–Singer problem*


### Schauder Frames in Normed and Banach Spaces

`PaperLib.Analysis.SchauderFrame.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SchauderFrame/Basic.lean) · 91 public theorems · 13 definitions · 969 lines

Flags: 1 formalization caveat

Foundational theory for countable Schauder frames and unconditional Schauder frames on seminormed, normed, and Banach spaces over a nontrivially normed field `𝕜`.

**Main declarations**

- `NormedSpace.schauderFramePartialSum`: finite-rank partial sum operator `∑ k ∈ Finset.range n, (bDual k).smulRight (a k)`, with `_def`, `_zero`, `_succ`, `_apply`, `_succ_sub`, `opNorm_smulRight_le_add_opNorm_partialSum`, `norm_smul_le_add_opNorm_partialSum`.
- `NormedSpace.IsSchauderFrame`, `NormedSpace.IsUnconditionalSchauderFrame`: conditional and unconditional Schauder frames, Banach–Steinhaus bound (`bddAbove_opNorm_partialSum`), dense span (`topologicalClosure_span_eq_top`), separability (`separableSpace`), and finite-dimensional reductions (`eq_sum_range_of_vanish`, `finiteDimensional_and_finrank_le_of_vanish`, `finiteDimensional_and_finrank_le_of_vec_eq_zero`, `finiteDimensional_and_finrank_le_of_dual_eq_zero`).
- `NormedSpace.schauderFrameConst`: frame constant `⨆ n, ‖schauderFramePartialSum 𝕜 a bDual n‖`, `2 K` rank-one bounds, `IsSchauderFrame.one_le_const`, and closed-unit-ball supremum equivalence over densely normed fields (`schauderFrameConst_eq_sSup_closedBall`, `const_eq_sSup_closedBall`).
- `NormedSpace.AreIsoEquivalentSeq`, `NormedSpace.AreIsoEquivalentDualSeq`: isomorphism equivalence on primal/dual sequences, `NormedSpace.dualPrecompCLE`, `NormedSpace.map_topologicalClosure_span`, `NormedSpace.closedSpanMapCLE`, `NormedSpace.closedSpanMapEqCLE`, `NormedSpace.closedSpanImageCLE`, `NormedSpace.closedSpanDualMapCLE`, and `NormedSpace.closedSpanDualImageCLE`.
- `NormedSpace.isSchauderFrame_map_symm_of_tendsto`, `NormedSpace.isUnconditionalSchauderFrame_map_symm_of_hasSum`, `NormedSpace.IsSchauderFrame.map_equiv`, `NormedSpace.IsUnconditionalSchauderFrame.map_equiv`.
- `NormedSpace.exists_seq_topologicalClosure_span_eq`, `NormedSpace.topologicalClosure_span_smul_image_eq`, `NormedSpace.topologicalClosure_span_smul_eq`.
- `NormedSpace.spliceSeq`, `NormedSpace.spliceSeq_nth_mem`, `NormedSpace.spliceSeq_nth_compl`, `NormedSpace.image_spliceSeq_eq_range`, `NormedSpace.image_spliceSeq_compl_eq_range`, `NormedSpace.sum_range_spliceSeq`, `NormedSpace.tendsto_count_atTop_of_infinite`, `NormedSpace.IsSchauderFrame.splice_zero_left`, `NormedSpace.IsUnconditionalSchauderFrame.splice_zero_left`.
- `NormedSpace.exists_ne_zero_norm_le`: nonzero scalars of arbitrarily small norm.
- Positive and negative `[Nontrivial]` witnesses on `lp (fun _ : ℕ ↦ 𝕜) 2`, `EuclideanSpace 𝕜 (Fin 2)`, zero pairs, shifted `ℓ²` frames, and sequence equivalence.

**Sources**: [Christensen 2003](https://doi.org/10.1007/978-0-8176-8224-8), *An Introduction to Frames and Riesz Bases*; [Singer 1970](https://doi.org/10.1007/978-3-642-51633-7), *Bases in Banach Spaces I*; [Albiac & Kalton 2006](https://doi.org/10.1007/0-387-28142-8), *Topics in Banach Space Theory*; [Casazza, Freeman & Lynch 2016](https://doi.org/10.1016/j.jat.2016.07.001), *Weaving Schauder frames*; [Liu 2010](https://doi.org/10.1016/j.jmaa.2009.11.001), *On shrinking and boundedly complete Schauder frames of Banach spaces*; [Liu & Zheng 2010](https://doi.org/10.1007/s00041-010-9126-5), *A Characterization of Schauder Frames Which Are Near-Schauder Bases*


### Besselian Pairs and Besselian Schauder Frames

`PaperLib.Analysis.SchauderFrame.Besselian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SchauderFrame/Besselian.lean) · 74 public theorems · 4 definitions · 919 lines

Theory of Besselian pairs and Besselian Schauder frames in seminormed and normed spaces, bridging to Orlicz's 1929 theorem (`PaperLib.Analysis.WeakSeries.OrliczPettis`) in weakly sequentially complete spaces without requiring completeness or separability of the ambient space.

**Main declarations**

- `NormedSpace.IsBesselianPairWith`: quantitative Besselian pair predicate `∀ x yDual, Summable (fun n ↦ ‖bDual n x‖ * ‖yDual (a n)‖) ∧ ∑' n, ... ≤ A * ‖x‖ * ‖yDual‖` (explicitly guarding `Summable` against totalized `tsum = 0` defaults), with `_def`, `_iff`, `_iff_norm_mul`, `_iff_norm_apply_smul`, `.mono`, `.nonneg`, `.add_perturbation`, `.add_perturbation_split`, `.map_left`, `.comp_right`, `.map_equiv`, `.of_summable_norm_mul`, and `.splice_zero_left`.
- `NormedSpace.IsBesselianPair`: existential Besselian pair (`∃ A > 0, IsBesselianPairWith ... A`), equivalent to `∃ A ≥ 0, ...` and `∃ A, ...` via `max A 1`.
- `NormedSpace.IsBesselianSchauderFrame`: pair that is simultaneously a Schauder frame and a Besselian pair, with `.map_equiv`, `.splice_zero_left`, and `isBesselianSchauderFrame_map_symm_of_tendsto`.
- Weakly unconditionally Cauchy bridge and Orlicz's theorem (no `[CompleteSpace E]` needed): `IsBesselianPairWith.isWeaklyUnconditionallyCauchy_smul`, `IsBesselianPair.summable_smul_of_isWeaklySeqComplete`, `IsBesselianPair.hasSum_smul_of_isWeaklySeqComplete`, `IsBesselianSchauderFrame.hasSum_of_isWeaklySeqComplete`, `IsBesselianSchauderFrame.isUnconditionalSchauderFrame_of_isWeaklySeqComplete`.
- Bounded synthesis operator and difference bounds via Hahn--Banach: `NormedSpace.norm_le_of_hasSum_weak_bound`, `IsBesselianPairWith.norm_of_hasSum_le`, `IsBesselianPairWith.norm_tsum_le`, `NormedSpace.besselianSynthesisCLM`, `NormedSpace.besselianSynthesisCLM_apply`, `NormedSpace.norm_besselianSynthesisCLM_le`, `NormedSpace.besselianSynthesisCLM_eq_id`, `NormedSpace.norm_sub_le_of_hasSum_weak_bound`, `NormedSpace.norm_sub_le_of_hasSum_weak_split_bound`, `NormedSpace.norm_tsum_sub_tsum_le`, `NormedSpace.norm_besselianSynthesisCLM_sub_le`, `NormedSpace.norm_besselianSynthesisCLM_sub_id_le`.
- Non-degenerate `[Nontrivial]` positive and negative witnesses on `lp (fun _ : ℕ ↦ 𝕜) 2`, `EuclideanSpace 𝕜 (Fin 2)`, constant-one pair on `ℝ`, zero pairs, and shifted `ℓ²` frames.

**Sources**: [Christensen 2003](https://doi.org/10.1007/978-0-8176-8224-8), *An Introduction to Frames and Riesz Bases*; [Heil 2010](https://doi.org/10.1007/978-0-8176-4687-5), *A Basis Theory Primer*; [Hájek, Montesinos Santalucía, Vanderwerff & Zizler 2007](https://doi.org/10.1007/978-0-387-68915-9), *Biorthogonal Systems in Banach Spaces*; [Holub 1994](https://doi.org/10.1090/s0002-9939-1994-1204376-4), *Pre-Frame Operators, Besselian Frames, and Near-Riesz Bases in Hilbert Spaces*; [Ovsepian & Pełczyński 1975](https://doi.org/10.4064/sm-54-2-149-159), *On the existence of a fundamental total and bounded biorthogonal sequence in every separable Banach space, and related constructions of uniformly bounded orthonormal systems in L^2*; [Wojtaszczyk 2000](https://doi.org/10.1006/jath.2000.3512), *Greedy Algorithm for General Biorthogonal Systems*


### Continuous Approximate Schauder Frames

`PaperLib.Analysis.SchauderFrame.Continuous` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SchauderFrame/Continuous.lean) · 20 public theorems · 3 definitions · 249 lines

Weak/Pettis continuous approximate Schauder frames on normed spaces over general measure spaces `(Ω, μ)`, Hahn--Banach uniqueness of the frame operator, canonical dual frames, the counting-measure bridge to unconditional discrete approximate frames, and separating positive and negative witnesses.

**Main declarations**

- Continuous approximate Schauder frames (`MeasureTheory`): `IsContApproxSchauderFrameWith`, `IsContApproxSchauderFrame`, `isContApproxSchauderFrameWith_def`, `isContApproxSchauderFrameWith_iff`, `IsContApproxSchauderFrameWith.integrable`, `IsContApproxSchauderFrameWith.integral_eq`, `IsContApproxSchauderFrameWith.isContApproxSchauderFrame`, `isContApproxSchauderFrame_def`, `isContApproxSchauderFrame_iff`, `IsContApproxSchauderFrameWith.unique`, `IsContApproxSchauderFrame.frameEquiv`, `IsContApproxSchauderFrame.frameEquiv_spec`, `IsContApproxSchauderFrame.frameEquiv_eq`, `IsContApproxSchauderFrameWith.symm_left`, `IsContApproxSchauderFrameWith.dual_symm_right`, `IsContApproxSchauderFrameWith.map_equiv`.
- Counting-measure bridge & witnesses (`MeasureTheory`): `NormedSpace.IsUnconditionalApproxFrameWith.isContApproxSchauderFrameWith_count`, `NormedSpace.IsUnconditionalApproxFrame.isContApproxSchauderFrame_count`, `IsContApproxSchauderFrameWith.hasSum_of_count`, `isContApproxSchauderFrameWith_count_lp_two_smul`, `isContApproxSchauderFrameWith_restrict_Icc`, `not_isContApproxSchauderFrame_zero`, `not_isContApproxSchauderFrame_zero_measure`.

**Sources**: [Christensen 2003](https://doi.org/10.1007/978-0-8176-8224-8), *An Introduction to Frames and Riesz Bases*; [Diestel & Uhl 1977](https://doi.org/10.1090/surv/015), *Vector Measures*; [Casazza & Kutyniok 2012](https://doi.org/10.1007/978-0-8176-8373-3), *Finite Frames*; [Ali, Antoine & Gazeau 1993](https://doi.org/10.1006/aphy.1993.1016), *Continuous Frames in Hilbert Space*; [Fornasier & Rauhut 2005](https://doi.org/10.1007/s00041-005-4053-6), *Continuous Frames, Function Spaces, and the Discretization Problem*; [Freeman & Speegle 2019](https://doi.org/10.1016/j.aim.2019.01.006), *The discretization problem for continuous frames*; [Talagrand 1984](https://doi.org/10.1090/memo/0307), *Pettis integral and measure theory*


### Gröchenig's Localized Kernel Decay Bounds

`PaperLib.Analysis.SchauderFrame.KernelDecay` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SchauderFrame/KernelDecay.lean) · 38 public theorems · 1 definitions · 718 lines

Flags: 1 formalization caveat

Summability, uniform supremum bounds over `ℝ`, separated-subset decay bounds over `ℝ`, `ℕ`, and `ℕ+`, and sharpness witnesses for the polynomial localization kernel `(1 + |x - y|)⁻ˢ` (`1 < s`).

**Main declarations**

- `Real.grochenigKernelConst`: the localization constant `2 * ∑' k : ℕ, ((k + 1 : ℕ) : ℝ) ^ (-s)`, with `Real.grochenigKernelConst_def`, `Real.two_le_grochenigKernelConst`, and `Real.grochenigKernelConst_pos`.
- Uniform translation-invariant bounds over `ℝ` (`1 < s`): `Real.summable_one_add_abs_sub_int_rpow`, `Real.summable_one_add_abs_sub_nat_rpow`, `Real.summable_one_add_abs_sub_pnat_rpow`, `Real.tsum_one_add_abs_sub_int_rpow_le`, `Real.tsum_one_add_abs_sub_nat_rpow_le`, `Real.tsum_one_add_abs_sub_pnat_rpow_le`, `Real.bddAbove_tsum_one_add_abs_sub_nat_rpow`, `Real.bddAbove_tsum_one_add_abs_sub_pnat_rpow`, `Real.iSup_tsum_one_add_abs_sub_pnat_le`, and `Real.iSup_tsum_one_add_abs_sub_pnat_ennreal_lt_top`.
- Separated-subset decay bounds for `δ`-separated sets (`0 < δ`, `1 < s`): `Real.summable_one_add_abs_sub_rpow_of_separated`, `Real.tsum_one_add_abs_sub_rpow_le_of_separated`, and specializations to `Q : Set ℕ` (`Real.summable_one_add_abs_sub_nat_rpow_of_separated`, `Real.tsum_one_add_abs_sub_nat_rpow_le_of_separated`, `Real.bddAbove_tsum_one_add_abs_sub_nat_of_separated`, `Real.iSup_tsum_one_add_abs_sub_nat_le_of_separated`), `Q : Set ℕ+` (`Real.summable_one_add_abs_sub_pnat_rpow_of_separated`, `Real.tsum_one_add_abs_sub_pnat_rpow_le_of_separated`, `Real.bddAbove_tsum_one_add_abs_sub_pnat_of_separated`, `Real.iSup_tsum_one_add_abs_sub_pnat_le_of_separated`), `Set.univ : Set ℕ+` (`Real.tsum_one_add_abs_sub_pnat_rpow_ne_le_of_separated`, `Real.iSup_tsum_one_add_abs_sub_pnat_ne_le_of_separated`, `Real.iSup_tsum_one_add_abs_sub_pnat_ne_le`), and `sInf`-guarded hypothesis equivalences (`Real.le_sInf_abs_sub_iff_of_nontrivial`, `Real.le_sInf_abs_sub_iff_of_pos`, `Real.le_sInf_abs_sub_pnat_univ_iff`, `Real.iSup_tsum_one_add_abs_sub_nat_le_of_le_sInf`, `Real.iSup_tsum_one_add_abs_sub_pnat_le_of_le_sInf`, `Real.iSup_tsum_one_add_abs_sub_pnat_ne_le_of_le_sInf`).
- Concrete witnesses & sharpness: `Real.grochenigKernelConst_le_four`, `Real.grochenigKernelConst_two_le_four`, `Real.not_summable_one_add_abs_sub_pnat_rpow_of_le_one`, `Real.not_summable_one_add_abs_sub_pnat_one`, `Real.summable_one_add_abs_sub_pnat_rpow_iff`, and `Real.not_le_sInf_abs_sub_singleton`.

**Sources**: [Gröchenig 2001](https://doi.org/10.1007/978-1-4612-0003-1), *Foundations of Time-Frequency Analysis*; [Christensen 2003](https://doi.org/10.1007/978-0-8176-8224-8), *An Introduction to Frames and Riesz Bases*; [Gröchenig 2003](https://doi.org/10.1023/a:1021368609918), *Localized Frames Are Finite Unions of Riesz Sequences*; [Gröchenig & Leinert 2006](https://doi.org/10.1090/s0002-9947-06-03841-4), *Symmetry and inverse-closedness of matrix algebras and functional calculus for infinite matrices*


### Indexed Approximate Frames and the Banach `p`-Frame Hierarchy

`PaperLib.Analysis.SchauderFrame.PFrame` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SchauderFrame/PFrame.lean) · 69 public theorems · 11 definitions · 693 lines

Explicit frame-operator interfaces for sequential and arbitrary-index unconditional approximate Schauder frames, together with the four-level Banach `p`-frame hierarchy over `lp (fun _ : ι ↦ 𝕜) p` (`1 ≤ p ≤ ∞`).

**Main declarations**

- Explicit frame-operator and indexed approximate frames (`NormedSpace`): `IsApproxSchauderFrameWith`, `isApproxSchauderFrameWith_def`, `isApproxSchauderFrameWith_iff`, `isApproxSchauderFrameWith_iff_tendsto_sum`, `isApproxSchauderFrame_iff_exists_with`, `isApproxSchauderFrameWith_refl_iff`, `IsSchauderFrame.isApproxSchauderFrameWith_refl`, `IsApproxSchauderFrameWith.isSchauderFrame_symm_left`, `IsApproxSchauderFrameWith.isSchauderFrame_dual_symm_right`, `IsApproxSchauderFrameWith.map_equiv`, `IsApproxSchauderFrameWith.unique`, `IsApproxSchauderFrame.frameEquiv`, `IsApproxSchauderFrame.frameEquiv_spec`, `IsApproxSchauderFrame.frameEquiv_eq`, `IsUnconditionalApproxFrameWith`, `IsUnconditionalApproxFrame`, `isUnconditionalApproxFrame_nat_iff`, `isUnconditionalApproxFrameWith_comp_equiv_iff`, `isUnconditionalApproxFrame_comp_equiv_iff`, `IsUnconditionalApproxFrameWith.isApproxSchauderFrameWith_comp_equiv`, `IsUnconditionalApproxFrame.isApproxSchauderFrame_comp_equiv`, `IsUnconditionalApproxFrameWith.unique`, `IsUnconditionalApproxFrame.frameEquiv`, `IsUnconditionalApproxFrame.frameEquiv_spec`, `IsUnconditionalApproxFrame.frameEquiv_eq`.
- Banach `p`-frame hierarchy (`NormedSpace`): `IsPApproxBessel`, `IsPApproxSchauderFrame`, `IsPApproxRieszBasis`, `IsPOrthonormalBasis`, `IsPApproxBessel.analysisCLM`, `IsPApproxBessel.synthesisCLM`, `isPApproxSchauderFrame_iff_exists_cle_eq_comp`, `isPApproxSchauderFrame_iff_bijective_comp`, `IsPOrthonormalBasis.isPApproxRieszBasis`, `IsPApproxRieszBasis.isPApproxSchauderFrame`, `IsPApproxSchauderFrame.isPApproxBessel`, `IsPApproxRieszBasis.synthesis_single`, `IsPApproxRieszBasis.vec_ne_zero`, `IsPOrthonormalBasis.symm_single`, `IsPOrthonormalBasis.symm_single_one`, `IsPOrthonormalBasis.biorthogonal`, `IsPOrthonormalBasis.norm_eq_one`, `IsPOrthonormalBasis.hasSum`, `isPApproxRieszBasis_iff_isPApproxSchauderFrame_and_injective`, `isPApproxRieszBasis_iff_isPApproxSchauderFrame_and_surjective`, `isPApproxRieszBasis_iff_bijective_comp`.
- Separating witnesses (`NormedSpace`): `isPOrthonormalBasis_lp`, `isPApproxRieszBasis_lp_two_smul`, `isUnconditionalApproxFrameWith_lp_two_smul`, `not_isPOrthonormalBasis_lp_two_smul`, `isPApproxSchauderFrame_and_not_isPApproxRieszBasis_lp_prepend_zero`, `isPApproxBessel_zero`, `not_isPApproxSchauderFrame_zero`.

**Sources**: [Christensen 2003](https://doi.org/10.1007/978-0-8176-8224-8), *An Introduction to Frames and Riesz Bases*; [Musielak 1983](https://doi.org/10.1007/bfb0072210), *Orlicz Spaces and Modular Spaces*; [Lindenstrauss & Tzafriri 1979](https://doi.org/10.1007/978-3-662-35347-9), *Classical Banach Spaces II*; [Aldroubi, Sun & Tang 2001](https://doi.org/10.1007/s00041-001-0001-2), *p-Frames and Shift Invariant Subspaces of L^p*; [Christensen & Stoeva 2003](https://doi.org/10.1023/a:1021364413257), *p-Frames in Separable Banach Spaces*; [Casazza 2000](https://doi.org/10.11650/twjm/1500407227), *The art of frame theory*


### Unconditional Schauder Frames, Dual Frames, and Hilbert Frames

`PaperLib.Analysis.SchauderFrame.Unconditional` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SchauderFrame/Unconditional.lean) · 28 public theorems · 1 definitions · 685 lines

Bounded multiplier theory for unconditional Schauder frames in Banach spaces, duality of unconditional Schauder frames in reflexive Banach spaces and Hilbert spaces, and the characterization that an unconditional Schauder frame of a Hilbert space whose primal and dual vectors are uniformly bounded below in norm consists of a pair of Hilbert frames.

**Main declarations**

- `NormedSpace.IsKunconditionalSchauderFrame`: quantitative `K`-unconditional Schauder frame predicate (`IsUnconditionalSchauderFrame` together with uniform boundedness of all unit-bounded scalar multipliers), with `isKunconditionalSchauderFrame_def`, `isKunconditionalSchauderFrame_iff`, accessors, monotonicity, `M`-scaled multiplier bounds, finite-set bounds, and subset subseries bounds.
- `NormedSpace.IsUnconditionalSchauderFrame.exists_multiplier_finset_bound`, `NormedSpace.IsUnconditionalSchauderFrame.exists_unconditional_multiplier_bound`, `NormedSpace.IsUnconditionalSchauderFrame.exists_isKunconditionalSchauderFrame`: every unconditional Schauder frame of a real or complex Banach space admits a uniform unconditional multiplier constant `K ≥ 0`.
- `NormedSpace.IsUnconditionalSchauderFrame.strongDual_of_surjective_inclusionInDoubleDual`: in a reflexive real or complex normed space, the dual pair `(bDual, inclusionInDoubleDual ∘ a)` of an unconditional Schauder frame is an unconditional Schauder frame of `StrongDual 𝕜 E`.
- `InnerProductSpace.surjective_inclusionInDoubleDual_of_complete_innerProductSpace`: reflexivity of Hilbert spaces via Riesz representation.
- `NormedSpace.IsUnconditionalSchauderFrame.hilbert_symm`: symmetry between the primal and dual sequences of an unconditional Schauder frame in a Hilbert space.
- `InnerProductSpace.pos_iInf_norm_iff_exists_pos_le`: equivalence between `0 < ⨅ i, ‖v i‖` and a uniform positive lower norm bound.
- `InnerProductSpace.isBesselFamily_of_isUnconditionalSchauderFrame`, `InnerProductSpace.isHilbertFrame_of_isUnconditionalSchauderFrame_of_exists_pos_le`, `InnerProductSpace.isHilbertFrame_of_isUnconditionalSchauderFrame`: Rademacher averaging shows that a uniform positive lower norm bound on the primal vectors forces the dual sequence to be Bessel, and uniform positive lower norm bounds on both sequences force both to be Hilbert frames.
- Non-vacuity and sharpness witnesses on `lp (fun _ : ℕ ↦ 𝕜) 2` and nontrivial normed spaces: `NormedSpace.isKunconditionalSchauderFrame_lp_two`, `NormedSpace.not_isKunconditionalSchauderFrame_zero`, `NormedSpace.not_isKunconditionalSchauderFrame_lp_two_of_lt_one`, and `InnerProductSpace.exists_unconditionalSchauderFrame_not_isHilbertFrame_lp_two`.

**Sources**: [Singer 1981](https://doi.org/10.1007/978-3-642-67844-8), *Bases in Banach Spaces II*; [Christensen 2003](https://doi.org/10.1007/978-0-8176-8224-8), *An Introduction to Frames and Riesz Bases*; [Heil 2010](https://doi.org/10.1007/978-0-8176-4687-5), *A Basis Theory Primer*; [Liu 2010](https://doi.org/10.1016/j.jmaa.2009.11.001), *On shrinking and boundedly complete Schauder frames of Banach spaces*; [Casazza, Freeman & Lynch 2016](https://doi.org/10.1016/j.jat.2016.07.001), *Weaving Schauder frames*; [Liu & Zheng 2010](https://doi.org/10.1007/s00041-010-9126-5), *A Characterization of Schauder Frames Which Are Near-Schauder Bases*


### Unconditional Schauder Frame Families, Multipliers, and Reflexive Duality

`PaperLib.Analysis.SchauderFrame.UnconditionalFamily` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SchauderFrame/UnconditionalFamily.lean) · 74 public theorems · 6 definitions · 869 lines

Flags: 1 formalization caveat

• General-index unconditional Schauder frames (`NormedSpace.IsUnconditionalSchauderFrameFamily`), finite subsum/multiplier operators (`schauderFrameFinsetSum`, `schauderFrameFinsetMul`), constants (`unconditionalFrameConst`, `IsUnconditionalSchauderFrameWith`), and Besselian TFAE.

**Main declarations**

- `NormedSpace.IsUnconditionalSchauderFrameFamily`, `NormedSpace.schauderFrameFinsetSum`, `NormedSpace.schauderFrameFinsetMul`, `NormedSpace.unconditionalFrameConst`, `NormedSpace.IsUnconditionalSchauderFrameWith`: general-index unconditional Schauder frames and their finite-subset operators and unconditional frame constants.
- `NormedSpace.unconditionalFrameMultiplier`, `NormedSpace.isUnconditionalSchauderFrame_tfae_of_isSchauderFrame`, `NormedSpace.isUnconditionalSchauderFrame_tfae_of_isWeaklySeqComplete`: bounded `ℓ^∞`-multiplier operators and characterizations of unconditional Schauder frames.
- `NormedSpace.IsUnconditionalSchauderFrameFamily.dual`, `NormedSpace.IsUnconditionalSchauderFrameFamily.dual_via_equiv`, `NormedSpace.unconditionalFrameConst_dual`: reflexive dual role-swapping with exact constant preservation.

**Sources**: [Singer 1981](https://doi.org/10.1007/978-3-642-67844-8), *Bases in Banach Spaces II*; [Hájek, Montesinos Santalucía, Vanderwerff & Zizler 2007](https://doi.org/10.1007/978-0-387-68915-9), *Biorthogonal Systems in Banach Spaces*; [Albiac & Kalton 2006](https://doi.org/10.1007/0-387-28142-8), *Topics in Banach Space Theory*; [Han & Larson 2000](https://doi.org/10.1090/memo/0697), *Frames, bases and group representations*; [Liu 2010](https://doi.org/10.1016/j.jmaa.2009.11.001), *On shrinking and boundedly complete Schauder frames of Banach spaces*; [Casazza & Christensen 1998](https://doi.org/10.1137/s0036141095294250), *Frames Containing a Riesz Basis and Preservation of This Property Under Perturbations*


### Cotype Averaging, Approximate Unconditional Frames, and Dual Stabilization

`PaperLib.Analysis.SchauderFrame.UnconditionalStabilization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SchauderFrame/UnconditionalStabilization.lean) · 16 public theorems · 1 definitions · 698 lines

• Rademacher cotype averaging (`NormedSpace.summable_rpow_norm_le_of_hasCotype`, `NormedSpace.IsUnconditionalSchauderFrameFamily.tsum_rpow_norm_le_of_hasCotype`, `NormedSpace.IsUnconditionalSchauderFrameFamily.tsum_rpow_norm_block_le_of_hasCotype`, `NormedSpace.IsUnconditionalSchauderFrameFamily.tsum_rpow_iSup_block_le_of_hasCotype`).

**Main declarations**

- `NormedSpace.summable_rpow_norm_le_of_hasCotype`, `NormedSpace.IsUnconditionalSchauderFrameFamily.tsum_rpow_norm_le_of_hasCotype`, `NormedSpace.IsUnconditionalSchauderFrameFamily.tsum_rpow_norm_block_le_of_hasCotype`, `NormedSpace.IsUnconditionalSchauderFrameFamily.tsum_rpow_iSup_block_le_of_hasCotype`.
- `NormedSpace.IsApproxUnconditionalSchauderFrameFamily`, `NormedSpace.IsApproxUnconditionalSchauderFrameFamily.exists_unconditional_dual`, `NormedSpace.isApproxUnconditionalSchauderFrameFamily_of_norm_sub_id_lt`, `NormedSpace.isApproxUnconditionalSchauderFrameFamily_of_tsum_norm_sub_lt`.
- `NormedSpace.exists_seminormalized_dual_of_lp_surjection`.
- `NormedSpace.unconditionalFrameConst_lp_two`, `NormedSpace.isUnconditionalSchauderFrameWith_euclidean_fin_two`, `NormedSpace.exists_unit_multiplier_eq_zero_real`, `NormedSpace.exists_schauderFrame_not_unconditional`.

**Sources**: [Lindenstrauss & Tzafriri 1979](https://doi.org/10.1007/978-3-662-35347-9), *Classical Banach Spaces II*; [Albiac & Kalton 2006](https://doi.org/10.1007/0-387-28142-8), *Topics in Banach Space Theory*; [Singer 1970](https://doi.org/10.1007/978-3-642-51633-7), *Bases in Banach Spaces I*; [Mendel & Naor 2008](https://doi.org/10.4007/annals.2008.168.247), *Metric cotype*; [Casazza & Christensen 1998](https://doi.org/10.1137/s0036141095294250), *Frames Containing a Riesz Basis and Preservation of This Property Under Perturbations*; [Casazza & Christensen 1996](https://doi.org/10.1006/jmaa.1996.0355), *Hilbert Space Frames Containing a Riesz Basis and Banach Spaces Which Have No Subspace Isomorphic to c0*


