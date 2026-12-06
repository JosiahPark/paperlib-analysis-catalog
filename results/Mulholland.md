# Mulholland

Area `PaperLib.Analysis.Mulholland` of DeepMind's PaperLib: 4 modules, 231 public theorems, 36 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Characteristic` | 32 | Piecewise-Linear Mulholland Characteristics and Complementary $\Delta_2$ Criteria |
| `Defs` | 83 | Mulholland Young Functions, Asymptotic $\Delta_2$, $F$-Spaces, and Banach Envelopes |
| `FSpace` | 73 | Banach Envelopes, Maximal Banach Subspaces, and HBEP for $F$-Spaces |
| `Inequality` | 43 | Mulholland's Minkowski Inequality and Log-Log Scaling Monotonicity |

### Piecewise-Linear Mulholland Characteristics and Complementary $\Delta_2$ Criteria

`PaperLib.Analysis.Mulholland.Characteristic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Mulholland/Characteristic.lean) · 32 public theorems · 4 definitions · 1,010 lines

This module develops the piecewise-linear characteristic constructor `MeasureTheory.piecewiseChar` for Mulholland Young functions, establishing global convexity, continuity, monotonicity, $N$-function regularity, global $\Delta_2$ growth bounds, non-affine characteristic oscillation, and complementary $\Delta_2$ criteria under two-sided power bounds:

1. **Piecewise-linear characteristics (`MeasureTheory.piecewiseChar`)**: affine `c₀ + m₀ * s` on `(-∞, 0]` and continuous piecewise-linear with slope `m r` on `[r * step, (r + 1) * step]`. Supporting affine lines (`MeasureTheory.piecewiseCharLine`) yield global convexity, continuity, monotonicity, `IsMulhollandYoung`, and `IsNFunction` regularity for `mulhollandOfChar (piecewiseChar m₀ c₀ step m)`.
2. **Growth, $\Delta_2$, and non-affine oscillation**: uniform slope bounds `∀ r, m r ≤ M` yield `χ (s + d) - χ s ≤ M * d` and global `Δ₂`; strictly increasing bounded slopes `(StrictMono m, Tendsto m atTop (𝓝 M))` ensure every step `d > 0` exhibits varying characteristic increments `χ (s₁ + d) - χ s₁ ≠ χ (s₂ + d) - χ s₂`, preventing multiplicative homogeneity of `mulhollandOfChar χ` at every positive scale `c > 0`.
3. **Asymptote sandwich and complementary $\Delta_2$ under power bounds**: partial-sum deficit bounds yield `M * s + (c₀ - step * B) ≤ χ s ≤ M * s + c₀` for `s ≥ 0`, and two-sided power bounds near `+∞` (and on `[0, 1]`) imply `AsymptoticDelta2 (nComplement Φ)` (respectively `SatisfiesDelta2 (toYoungFunction (nComplement Φ))`).
4. **Witnesses**: a concrete dyadic characteristic witness satisfying `IsMulhollandYoung`, `IsNFunction`, global `Δ₂` for both `Φ` and `nComplement Φ`, and universal non-homogeneity, alongside negative convexity and $N$-function sharpness witnesses.

**Main declarations**

- `MeasureTheory.piecewiseChar`, `MeasureTheory.piecewiseChar_def`, `MeasureTheory.piecewiseChar_zero`, `MeasureTheory.piecewiseChar_of_nonpos`, `MeasureTheory.piecewiseChar_nat_mul_step`, `MeasureTheory.piecewiseChar_of_mem_Icc`.
- `MeasureTheory.piecewiseCharLine`, `MeasureTheory.piecewiseCharLine_def`, `MeasureTheory.piecewiseCharLine_le_piecewiseChar`, `MeasureTheory.convexOn_piecewiseChar`, `MeasureTheory.continuous_piecewiseChar`, `MeasureTheory.monotone_piecewiseChar`, `MeasureTheory.isMulhollandYoung_mulhollandOfChar_piecewiseChar`, `MeasureTheory.isNFunction_mulhollandOfChar_piecewiseChar`.
- `MeasureTheory.piecewiseChar_add_sub_le_of_bdd`, `MeasureTheory.asymptoticDelta2_mulhollandOfChar_piecewiseChar`, `MeasureTheory.satisfiesDelta2_mulhollandOfChar_piecewiseChar`, `MeasureTheory.exists_diff_ne_of_strictMono_piecewiseChar`, `MeasureTheory.exists_ne_mul_nFunctionInv_two_of_nonconst_char_diff`, `MeasureTheory.piecewiseChar_between_asymptote`.
- `MeasureTheory.asymptoticDelta2_nComplement_of_rpow_bounds`, `MeasureTheory.satisfiesDelta2_nComplement_of_rpow_bounds`.
- Witnesses: `MeasureTheory.dyadicPiecewiseChar`, `MeasureTheory.isMulhollandYoung_dyadicPiecewiseChar`, `MeasureTheory.isNFunction_dyadicPiecewiseChar`, `MeasureTheory.satisfiesDelta2_dyadicPiecewiseChar`, `MeasureTheory.satisfiesDelta2_nComplement_dyadicPiecewiseChar`, `MeasureTheory.exists_ne_mul_nFunctionInv_two_dyadicPiecewiseChar`, `MeasureTheory.not_convexOn_piecewiseChar_nonmonotone`, `MeasureTheory.not_isNFunction_mulhollandOfChar_piecewiseChar_zero`.

**Literature-linked results**

- *theorem, close match* — Global convexity, N-function regularity, global Delta2 bounds, and complementary Delta2 failure criteria for piecewise-linear Mulholland characteristics. (32 declarations; Mulholland 1949; Kalton 1977)

**Sources**: [Musielak 1983](https://doi.org/10.1007/bfb0072210), *Orlicz Spaces and Modular Spaces*; [Kalton, Peck & Roberts 1984](https://doi.org/10.1017/cbo9780511662447), *An F-space Sampler*; [Mulholland 1949](https://doi.org/10.1112/plms/s2-51.4.294), *On Generalizations of Minkowski's Inequality in the Form of a Triangle Inequality*; [Kalton 1977](https://doi.org/10.1007/bf03007663), *Compact and strictly singular operators on Orlicz spaces*


### Mulholland Young Functions, Asymptotic $\Delta_2$, $F$-Spaces, and Banach Envelopes

`PaperLib.Analysis.Mulholland.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Mulholland/Defs.lean) · 83 public theorems · 10 definitions · 1,064 lines

Flags: 1 formalization caveat

This module develops the core definitions and foundational bridges needed for the theory of Mulholland-type Young functions and $F$-spaces generated by them:

1. **Mulholland Young functions (`MeasureTheory.IsMulhollandYoung`)**: even, convex, vanishing at `0`, strictly increasing on `[0, ∞)`, coercive at `+∞` functions `Φ : ℝ → ℝ` whose log-log transform `Convex.logLogTransform Φ` is globally convex on `ℝ`. We establish continuity, nonnegativity, surjectivity onto `[0, ∞)`, Young-function embedding (`IsYoungFunction`), and full `nFunctionInv` inverse regularity (`IsMulhollandYoung.apply_nFunctionInv`, `IsMulhollandYoung.nFunctionInv_apply`, `IsMulhollandYoung.continuous_nFunctionInv`, `IsMulhollandYoung.tendsto_nFunctionInv_atTop`).
2. **Characteristic representation (`MeasureTheory.mulhollandOfChar`)**: `mulhollandOfChar χ t = |t| * exp (χ (log |t|))` (extended by `0` at `0`), together with the exact log-log formula `logLogTransform_mulhollandOfChar`, sufficiency `isMulhollandYoung_mulhollandOfChar` for monotone convex `χ`, and the converse `exists_char_of_isMulhollandYoung` via `χ s = Convex.logLogTransform Φ s - s`.
3. **Asymptotic and global $\Delta_2$ equivalence (`MeasureTheory.AsymptoticDelta2`)**: log-log convexity implies monotonicity of `x ↦ Φ (2 * x) / Φ x` on `(0, ∞)`, so global `SatisfiesDelta2 (toYoungFunction Φ)` is equivalent to `AsymptoticDelta2 Φ` (`IsMulhollandYoung.satisfiesDelta2_iff_asymptoticDelta2`).
4. **$F$-spaces, local boundedness, HBEP, non-homogeneity, and Banach envelopes (`NormedSpace`)**: `NormedSpace.IsFSpace`, `NormedSpace.fNorm`, `NormedSpace.LocallyBoundedTVS`, `NormedSpace.HasHBEP`, `NormedSpace.nonHomogeneityCoeff`, `NormedSpace.banachEnvelopeBall`, and `NormedSpace.banachEnvelopeGauge`, with normed/Banach verification theorems and witnesses.

**Main declarations**

- `MeasureTheory.IsMulhollandYoung`, `MeasureTheory.isMulhollandYoung_def`, `MeasureTheory.isMulhollandYoung_iff`, `MeasureTheory.IsMulhollandYoung.isYoungFunction`, `MeasureTheory.IsMulhollandYoung.apply_nFunctionInv`, `MeasureTheory.IsMulhollandYoung.nFunctionInv_apply`, `MeasureTheory.IsMulhollandYoung.continuous_nFunctionInv`.
- `MeasureTheory.mulhollandOfChar`, `MeasureTheory.logLogTransform_mulhollandOfChar`, `MeasureTheory.isMulhollandYoung_mulhollandOfChar`, `MeasureTheory.exists_char_of_isMulhollandYoung`.
- `MeasureTheory.AsymptoticDelta2`, `MeasureTheory.asymptoticDelta2_iff`, `MeasureTheory.IsMulhollandYoung.satisfiesDelta2_iff_asymptoticDelta2`.
- `MeasureTheory.isMulhollandYoung_rpow`, `MeasureTheory.isMulhollandYoung_rpow_div`, `MeasureTheory.not_isMulhollandYoung_zero`, `MeasureTheory.not_isMulhollandYoung_sqrt`, `MeasureTheory.exists_isMulhollandYoung`, `MeasureTheory.exists_not_isMulhollandYoung`, `MeasureTheory.not_asymptoticDelta2_mulhollandOfChar_exp`.
- `NormedSpace.IsFSpace`, `NormedSpace.fNorm`, `NormedSpace.IsFSpace.of_normed`, `NormedSpace.LocallyBoundedTVS`, `NormedSpace.locallyBoundedTVS_of_normed`, `NormedSpace.HasHBEP`, `NormedSpace.hasHBEP_of_normed`, `NormedSpace.nonHomogeneityCoeff`, `NormedSpace.nonHomogeneityCoeff_le_iff`, `NormedSpace.nonHomogeneityCoeff_of_normed`, `NormedSpace.banachEnvelopeBall`, `NormedSpace.banachEnvelopeGauge`, `NormedSpace.convex_banachEnvelopeBall`, `NormedSpace.banachEnvelopeGauge_of_normed`.

**Literature-linked results**

- *theorem, close match* — Convexity, continuity, N-function inverse, asymptotic Delta2, and F-norm properties for Mulholland Young functions and topological vector spaces. (83 declarations; Mulholland 1949; Duren, Romberg & Shields 1969; Kalton 1977)

**Sources**: [Kalton, Peck & Roberts 1984](https://doi.org/10.1017/cbo9780511662447), *An F-space Sampler*; [Musielak 1983](https://doi.org/10.1007/bfb0072210), *Orlicz Spaces and Modular Spaces*; [Mulholland 1949](https://doi.org/10.1112/plms/s2-51.4.294), *On Generalizations of Minkowski's Inequality in the Form of a Triangle Inequality*; [Duren, Romberg & Shields 1969](https://doi.org/10.1515/crll.1969.238.32), *Linear functionals on Hp spaces with 0 &lt; p &lt; 1*; [Mendez & Mitrea 2000](https://doi.org/10.1007/bf02511543), *The Banach envelopes of Besov and Triebel-Lizorkin spaces and applications to partial differential equations*; [Kalton 1977](https://doi.org/10.1007/bf03007663), *Compact and strictly singular operators on Orlicz spaces*


### Banach Envelopes, Maximal Banach Subspaces, and HBEP for $F$-Spaces

`PaperLib.Analysis.Mulholland.FSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Mulholland/FSpace.lean) · 73 public theorems · 21 definitions · 1,382 lines

This file develops the Banach-envelope, maximal-Banach-subspace, duality, and Hahn–Banach extension infrastructure for topological vector spaces and $F$-spaces over `𝕜 ∈ {ℝ, ℂ}` (`RCLike 𝕜`), building on `PaperLib.Analysis.Mulholland.Defs`:

1. **Local boundedness and the Hahn–Banach extension property (`HasHBEP`)**: Equivalence between `NormedSpace.LocallyBoundedTVS` and existence of a von Neumann bounded neighborhood of `0` (`NormedSpace.locallyBoundedTVS_iff_exists_isVonNBounded`), sufficiency of `PolynormableSpace 𝕜 X` (`NormedSpace.HasHBEP.of_polynormable`) and `LocallyConvexSpace ℝ X` (`NormedSpace.HasHBEP.of_locallyConvexSpace`), invariance under continuous linear equivalences and closed subspaces, and separation of points (`NormedSpace.HasHBEP.separatingDual`).
2. **Banach envelope seminorm, continuity, and definiteness**: Absorbency (`NormedSpace.absorbent_banachEnvelopeBall`) and balancedness (`NormedSpace.balanced_banachEnvelopeBall`), bundling as a continuous `Seminorm 𝕜 X` (`NormedSpace.banachEnvelopeSeminorm`, `NormedSpace.continuous_banachEnvelopeSeminorm`), the sharp dual bound `NormedSpace.norm_continuousLinearMap_le_sSup_banachEnvelopeGauge`, and norm definiteness `NormedSpace.banachEnvelopeGauge_eq_zero_iff` under `[SeparatingDual 𝕜 X]` and `Bornology.IsVonNBounded 𝕜 (Metric.closedBall (0 : X) 1)`.
3. **Completion `BanachEnvelope`, dual isomorphism, and universal identification**: The type-synonym carrier `NormedSpace.BanachEnvelopePre` with `AddCommGroup`, `Module`, `SeminormedAddCommGroup`, `NormedSpace 𝕜`, and conditional `NormedAddCommGroup`; its completion `NormedSpace.BanachEnvelope` (a Banach space); the canonical dense map `NormedSpace.toBanachEnvelope`; the isometric dual isomorphism `NormedSpace.banachEnvelopeDualEquiv`; and the canonical identification theorem `NormedSpace.banachEnvelopeEquiv` / `NormedSpace.banachEnvelopeEquivOfBall` (specialized to `NormedSpace.banachEnvelopeSelfEquiv` on Banach spaces).
4. **Maximal Banach subspaces**: Homogeneous and closed homogeneous subspaces (`NormedSpace.IsHomogeneousSubspace`, `NormedSpace.IsBanachSubspace`, `NormedSpace.banachSubspaces`), closure stability (`NormedSpace.IsHomogeneousSubspace.topologicalClosure`), induced Banach space structure on Banach subspaces, and Zorn existence `NormedSpace.exists_maximal_banachSubspace`.

**Main declarations**

- `NormedSpace.locallyBoundedTVS_iff_exists_isVonNBounded`, `NormedSpace.HasHBEP.of_polynormable`, `NormedSpace.HasHBEP.of_locallyConvexSpace`, `NormedSpace.HasHBEP.separatingDual`.
- `NormedSpace.absorbent_banachEnvelopeBall`, `NormedSpace.balanced_banachEnvelopeBall`, `NormedSpace.banachEnvelopeSeminorm`, `NormedSpace.continuous_banachEnvelopeSeminorm`, `NormedSpace.banachEnvelopeGauge_eq_zero_iff`.
- `NormedSpace.BanachEnvelopePre`, `NormedSpace.BanachEnvelope`, `NormedSpace.toBanachEnvelopePre`, `NormedSpace.toBanachEnvelope`, `NormedSpace.banachEnvelopeDualEquiv`, `NormedSpace.norm_banachEnvelopeDualEquiv`, `NormedSpace.banachEnvelopeEquiv`, `NormedSpace.banachEnvelopeEquivOfBall`, `NormedSpace.banachEnvelopeSelfEquiv`.
- `NormedSpace.IsHomogeneousSubspace`, `NormedSpace.IsBanachSubspace`, `NormedSpace.banachSubspaces`, `NormedSpace.IsHomogeneousSubspace.topologicalClosure`, `NormedSpace.IsBanachSubspace.of_range`, `NormedSpace.IsHomogeneousSubspace.maximal_isClosed`, `NormedSpace.exists_maximal_banachSubspace`, `NormedSpace.exists_fSpace_separatingDual_banachEnvelopeGauge_eq_zero`.

**Literature-linked results**

- *theorem, close match* — Universal property, dual isometric isomorphism, maximal Banach subspace structure, and Kalton-Shapiro Hahn-Banach extension characterizations for F-spaces. (73 declarations; Duren, Romberg & Shields 1969; Mendez & Mitrea 2000; Kalton 1977)

**Sources**: [Kalton, Peck & Roberts 1984](https://doi.org/10.1017/cbo9780511662447), *An F-space Sampler*; [Megginson 1998](https://doi.org/10.1007/978-1-4612-0603-3), *An Introduction to Banach Space Theory*; [Duren, Romberg & Shields 1969](https://doi.org/10.1515/crll.1969.238.32), *Linear functionals on Hp spaces with 0 &lt; p &lt; 1*; [Mendez & Mitrea 2000](https://doi.org/10.1007/bf02511543), *The Banach envelopes of Besov and Triebel-Lizorkin spaces and applications to partial differential equations*; [Kalton 1977](https://doi.org/10.1007/bf03007663), *Compact and strictly singular operators on Orlicz spaces*


### Mulholland's Minkowski Inequality and Log-Log Scaling Monotonicity

`PaperLib.Analysis.Mulholland.Inequality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Mulholland/Inequality.lean) · 43 public theorems · 1 definitions · 650 lines

This module proves Mulholland's generalization of Minkowski's inequality for Young functions whose log-log transform `s ↦ Real.log (Φ (Real.exp s))` is convex on `ℝ`, together with its underlying log-log scaling ratio monotonicity, signed/norm-valued specializations, multi-term extensions, and the sharpness counterexample showing that ordinary convexity alone does not suffice.

**Main declarations**

- Order & inversion API (in `MeasureTheory`): `IsMulhollandYoung.monotoneOn_Ici`, `IsMulhollandYoung.apply_le_apply_iff`, `IsMulhollandYoung.apply_lt_apply_iff`, `IsMulhollandYoung.monotone_nFunctionInv`, `IsMulhollandYoung.nFunctionInv_le_iff`, `IsMulhollandYoung.le_nFunctionInv_iff`, `IsMulhollandYoung.nFunctionInv_le_of_le`, `IsMulhollandYoung.le_nFunctionInv_of_sum_mem`, `IsMulhollandYoung.abs_le_nFunctionInv_of_sum_mem`.
- Log-log scaling ratio monotonicity: `IsMulhollandYoung.div_apply_antitone`, `IsMulhollandYoung.antitoneOn_div_apply`, `IsMulhollandYoung.div_apply_monotone`, `IsMulhollandYoung.monotoneOn_div_apply`, `IsMulhollandYoung.div_mul_le_div_of_le`, `IsMulhollandYoung.doubling_ratio_monotone`.
- Mulholland's Minkowski inequality & specializations: `IsMulhollandYoung.nFunctionInv_sum_add_le`, `IsMulhollandYoung.nFunctionInv_sum_le_add_of_le`, `IsMulhollandYoung.nFunctionInv_sum_le_add_of_abs_le`, `IsMulhollandYoung.nFunctionInv_sum_add_le_real`, `IsMulhollandYoung.nFunctionInv_sum_sub_le`, `IsMulhollandYoung.nFunctionInv_add_le`, `IsMulhollandYoung.nFunctionInv_add_le_of_le`, `IsMulhollandYoung.nFunctionInv_sum_norm_add_le`, `IsMulhollandYoung.nFunctionInv_sum_norm_sub_le`, `IsMulhollandYoung.nFunctionInv_sum_sum_le`, `IsMulhollandYoung.nFunctionInv_sum_smul_le`, `IsMulhollandYoung.mul_nFunctionInv_sum_le`.
- Sharpness & witnesses: `huberProfile`, `convexOn_huberProfile`, `not_convexOn_logLogTransform_huberProfile`, `not_mulholland_ineq_without_logLogConvex`, `nFunctionInv_abs_rpow`, `nFunctionInv_rpow_sum_add_le`, `nFunctionInv_mulhollandOfChar_exp_sum_add_le`.

**Literature-linked results**

- *theorem, exact match* — Mulholland's generalized Minkowski triangle inequality for Young functions with convex log-log transform, together with log-log ratio monotonicity and sharpness. (43 declarations; Mulholland 1949)

**Sources**: [Niculescu & Persson 2018](https://doi.org/10.1007/978-3-319-78337-6), *Convex Functions and Their Applications*; [Musielak 1983](https://doi.org/10.1007/bfb0072210), *Orlicz Spaces and Modular Spaces*; [Mulholland 1949](https://doi.org/10.1112/plms/s2-51.4.294), *On Generalizations of Minkowski's Inequality in the Form of a Triangle Inequality*


