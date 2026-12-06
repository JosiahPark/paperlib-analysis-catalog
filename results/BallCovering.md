# Ball Covering

Area `PaperLib.Analysis.BallCovering` of DeepMind's PaperLib: 2 modules, 118 public theorems, 13 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BasisConstants` | 75 | Basis Constants, `1`-Complementation, and Shrinking Markushevich Bases |
| `Defs` | 43 | Ball Covering Properties in Seminormed and Normed Spaces |

### Basis Constants, `1`-Complementation, and Shrinking Markushevich Bases

`PaperLib.Analysis.BallCovering.BasisConstants` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BallCovering/BasisConstants.lean) · 75 public theorems · 10 definitions · 1,434 lines

Flags: 1 formalization caveat

This module develops quantitative projection constants, unconditional basis constants, block sequences, and shrinking Markushevich bases in seminormed, normed, and Banach spaces:

1. **`1`-complemented subspaces and monotone/bimonotone Schauder bases**: `IsOneComplemented`, `ClosedComplemented.completeSpace`, `IsMonotone`, `IsBimonotone`, interval-projection equivalence `isBimonotone_iff_norm_proj_sub_le_one`, and compact tail decay `tendsto_id_sub_proj_comp_of_isCompactOperator` from any seminormed domain.
2. **Unconditional constant of an unconditional Schauder basis**: `unconditionalConstant`, finite Abel multiplier bounds, two-sided `nnnormProjBound` comparison (`4 *` over `ℝ`/`ℂ` and `2 *` over `ℝ`), exact `ℓ^∞`-multiplier identity `‖b.multiplier‖ = b.unconditionalConstant`, rescaling/normalization invariance, bimonotonicity when `unconditionalConstant ≤ 1`, exact evaluation `= 1` on `ℓ^p(ι, 𝕜)` and `C₀(ι, 𝕜)`, and a non-monotone shear witness on `ℓ^2(ℕ, ℝ)`.
3. **Block sequences, shrinking Markushevich bases, and sharpness benchmarks**: `IsBlockSequence`, `IsShrinkingMarkushevichBasis`, seminormed dual-to-primal separability, weak-null bounded block sequences, tail-span kernel identities for fundamental biorthogonal systems and M-bases, compact-operator complete continuity, Markushevich's theorem, and benchmarks on `C₀(ℕ, 𝕜)`, `ℓ^p(ℕ, 𝕜)` (`1 < p < ∞`), finite-dimensional spaces, and `ℓ^1(ℕ, 𝕜)`.

**Main declarations**

- `ClosedComplemented.completeSpace`, `IsOneComplemented`, `IsOneComplemented.closedComplemented`, `isOneComplemented_iff_exists_norm_eq_one`, `IsMonotone`, `IsBimonotone`, `isBimonotone_iff_norm_proj_sub_le_one`, `tendsto_id_sub_proj_comp_of_isCompactOperator`
- `unconditionalConstant`, `one_le_unconditionalConstant`, `bddAbove_unconditionalConstantSet`, `nnnormProjBound_le_unconditionalConstant`, `norm_sum_smul_coord_smul_le_four_mul_nnnormProjBound`, `norm_sum_real_smul_coord_smul_le_two_mul_nnnormProjBound`, `unconditionalConstant_le_four_mul_nnnormProjBound`, `norm_sum_le_unconditionalConstant_mul`, `unconditionalConstant_le_two_mul_nnnormProjBound`, `unconditionalConstant_le_iff`, `norm_multiplier_le_unconditionalConstant`, `norm_multiplier_eq_unconditionalConstant`, `unconditionalConstant_eq_sSup_norm_multiplier`, `unconditionalConstant_le_iff_norm_multiplier`, `norm_proj_le_unconditionalConstant`, `unconditionalConstant_scale`, `unconditionalConstant_normalize`, `isBimonotone_toSchauderBasis_of_unconditionalConstant_le_one`, `lp.unconditionalConstant_unconditionalBasis`, `ZeroAtInftyContinuousMap.unconditionalConstant_unconditionalBasis`
- `IsBlockSequence`, `IsBlockSequence.subseq`, `isBlockSequence_iff_exists_intervals`, `IsShrinkingMarkushevichBasis`, `separableSpace_of_separableSpace_strongDual_seminormed`, `Submodule.separableSpace_strongDual`, `tendsto_weak_zero_of_isBlockSequence`, `tendsto_weak_zero`, `IsBiorthogonal.closure_span_gt_eq_iInter_ker`, `IsBiorthogonal.closure_span_ge_eq_iInter_ker`, `tendsto_norm_zero_of_weak_null`, `IsMarkushevichBasis.closure_span_gt_eq_iInter_ker`, `tendsto_norm_zero_of_weak_null'`, `IsMarkushevichBasis.closure_span_ge_eq_iInter_ker`, `not_isBiorthogonal_of_finiteDimensional`, `exists_normalized_isShrinkingMarkushevichBasis`, `not_separableSpace_infty`, `not_isShrinkingMarkushevichBasis_of_finiteDimensional`, `not_separableSpace_strongDual_one`, `ZeroAtInftyContinuousMap.isShrinkingMarkushevichBasis_unconditionalBasis`, `lp.isShrinkingMarkushevichBasis_unconditionalBasis`, `not_isShrinkingMarkushevichBasis_one`

**Literature-linked results**

- *theorem, close match* — Multiplier norm characterizations of unconditional constants, dual-to-primal separability, Markushevich's theorem, and classical sequence-space benchmarks. (75 declarations; Gowers & Maurey 1993; Donoho 1993; Wojtaszczyk 2000)

**Sources**: [Albiac & Kalton 2016](https://doi.org/10.1007/978-3-319-31557-7), *Topics in Banach Space Theory*; [Hájek, Montesinos Santalucía, Vanderwerff & Zizler 2007](https://doi.org/10.1007/978-0-387-68915-9), *Biorthogonal Systems in Banach Spaces*; [Gowers & Maurey 1993](https://doi.org/10.1090/s0894-0347-1993-1201238-0), *The unconditional basic sequence problem*; [Donoho 1993](https://doi.org/10.1006/acha.1993.1008), *Unconditional Bases Are Optimal Bases for Data Compression and for Statistical Estimation*; [Wojtaszczyk 2000](https://doi.org/10.1006/jath.2000.3512), *Greedy Algorithm for General Biorthogonal Systems*


### Ball Covering Properties in Seminormed and Normed Spaces

`PaperLib.Analysis.BallCovering.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BallCovering/Defs.lean) · 43 public theorems · 3 definitions · 867 lines

This module develops the foundational definitions, equivalences, separability criteria, and non-separable obstruction principles for the ball-covering hierarchy in seminormed and normed spaces:

1. **Core ball-covering predicates** (`NormedSpace.HasBallCoveringProperty`, `NormedSpace.HasStrongBallCoveringProperty`, `NormedSpace.HasUniformBallCoveringProperty`), defined on arbitrary `[SeminormedAddCommGroup X]` via countable families `s : Set (X × ℝ)` of open balls `Metric.ball p.1 p.2` covering the unit sphere `Metric.sphere (0 : X) 1` while excluding the origin (with uniformly bounded radii `R > 0` for SBCP and uniform disjointness from `Metric.ball (0 : X) δ` for UBCP).
2. **Implication hierarchy and linear-isometry invariance**: UBCP implies SBCP, SBCP implies BCP, and all three properties are preserved and reflected by linear isometric equivalences `e : X ≃ₗᵢ[𝕜] Y`.
3. **Metric disjointness criteria and sequential `ℕ`-indexed characterizations**: exact norm-gap criteria `δ ≤ ‖x‖ - r` for an open or closed ball to be disjoint from `Metric.ball (0 : X) δ` in seminormed spaces over `[RCLike 𝕜]`, equivalences of `HasBallCoveringProperty` and `HasStrongBallCoveringProperty` with countable closed-ball coverings avoiding `0` in any `[SeminormedAddCommGroup X]`, and `ℕ`-indexed open-ball, closed-ball, and radius-gap characterizations for BCP, SBCP, and UBCP on nontrivial normed spaces over `[RCLike 𝕜]`.
4. **Countable-center UBCP criterion, separability, obstruction lemma, and benchmarks**: subsingleton and separable seminormed groups satisfy UBCP via a general countable-center norm-gap criterion (yielding UBCP, SBCP, and BCP for `[RCLike 𝕜]`, `ℝ`, and `ℂ`), while an uncountable-support obstruction refutes BCP, SBCP, and UBCP on `ℓ²(ℝ, 𝕜)` for `[RCLike 𝕜]`.

**Main declarations**

- `NormedSpace.HasBallCoveringProperty`, `NormedSpace.hasBallCoveringProperty_def`, `NormedSpace.hasBallCoveringProperty_iff`: the ball-covering property (BCP) and unfolding API.
- `NormedSpace.HasStrongBallCoveringProperty`, `NormedSpace.hasStrongBallCoveringProperty_def`, `NormedSpace.hasStrongBallCoveringProperty_iff`: the strong ball-covering property (SBCP) and unfolding API.
- `NormedSpace.HasUniformBallCoveringProperty`, `NormedSpace.hasUniformBallCoveringProperty_def`, `NormedSpace.hasUniformBallCoveringProperty_iff`: the uniform ball-covering property (UBCP) and unfolding API.
- `NormedSpace.HasUniformBallCoveringProperty.hasStrongBallCoveringProperty`, `NormedSpace.HasStrongBallCoveringProperty.hasBallCoveringProperty`, `NormedSpace.HasUniformBallCoveringProperty.hasBallCoveringProperty`, `LinearIsometryEquiv.hasBallCoveringProperty_iff`, `LinearIsometryEquiv.hasStrongBallCoveringProperty_iff`, `LinearIsometryEquiv.hasUniformBallCoveringProperty_iff`: hierarchy and isometric invariance.
- `NormedSpace.disjoint_ball_ball_zero_iff`, `NormedSpace.disjoint_closedBall_ball_zero_iff`: metric norm-gap criteria for open and closed balls to be disjoint from `Metric.ball (0 : X) δ`.
- `NormedSpace.hasBallCoveringProperty_iff_nat_of_sphere_nonempty`, `NormedSpace.hasStrongBallCoveringProperty_iff_nat_of_sphere_nonempty`, `NormedSpace.hasBallCoveringProperty_iff_closedBall_nat`, `NormedSpace.hasStrongBallCoveringProperty_iff_closedBall_nat`, `NormedSpace.hasBallCoveringProperty_iff_nat`, `NormedSpace.hasStrongBallCoveringProperty_iff_nat`, `NormedSpace.hasUniformBallCoveringProperty_iff_nat`, `NormedSpace.hasUniformBallCoveringProperty_iff_closedBall_nat`: sequential open-ball, closed-ball, and radius-gap characterizations.
- `NormedSpace.hasUniformBallCoveringProperty_of_subsingleton`, `NormedSpace.hasStrongBallCoveringProperty_of_subsingleton`, `NormedSpace.hasBallCoveringProperty_of_subsingleton`, `NormedSpace.hasUniformBallCoveringProperty_of_countable_centers`, `NormedSpace.hasUniformBallCoveringProperty_of_separableSpace`, `NormedSpace.hasStrongBallCoveringProperty_of_separableSpace`, `NormedSpace.hasBallCoveringProperty_of_separableSpace`, `NormedSpace.not_hasBallCoveringProperty_of_forall_seq_exists_sphere`, `NormedSpace.hasUniformBallCoveringProperty_rclike`, `NormedSpace.hasStrongBallCoveringProperty_rclike`, `NormedSpace.hasBallCoveringProperty_rclike`, `NormedSpace.hasUniformBallCoveringProperty_real`, `NormedSpace.hasStrongBallCoveringProperty_real`, `NormedSpace.hasBallCoveringProperty_real`, `NormedSpace.hasUniformBallCoveringProperty_complex`, `NormedSpace.hasStrongBallCoveringProperty_complex`, `NormedSpace.hasBallCoveringProperty_complex`, `lp.not_hasBallCoveringProperty_real_rclike_two`, `lp.not_hasStrongBallCoveringProperty_real_rclike_two`, `lp.not_hasUniformBallCoveringProperty_real_rclike_two`, `lp.not_hasBallCoveringProperty_real_two`: countable-center criterion, separability, sequence obstruction, and positive/negative benchmarks on `𝕜`, `ℝ`, `ℂ`, and `ℓ²(ℝ, 𝕜)`.

**Literature-linked results**

- *theorem, close match* — Implication hierarchy UBCP -> SBCP -> BCP, linear-isometry invariance, countable closed-ball and norm-gap characterizations, separable UBCP criteria, and non-separable Hilbert counterexamples. (43 declarations; Cheng 2006; Cheng, Cheng & Liu 2007)

**Sources**: [Albiac & Kalton 2016](https://doi.org/10.1007/978-3-319-31557-7), *Topics in Banach Space Theory*; [Hájek, Montesinos Santalucía, Vanderwerff & Zizler 2007](https://doi.org/10.1007/978-0-387-68915-9), *Biorthogonal Systems in Banach Spaces*; [Cheng 2006](https://doi.org/10.1007/bf02773827), *Ball-covering property of Banach spaces*; [Cheng, Cheng & Liu 2007](https://doi.org/10.1007/s11425-007-0102-8), *Ball-covering property of Banach spaces that is not preserved under linear isomorphisms*


