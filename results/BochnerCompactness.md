# Bochner Compactness

Area `PaperLib.Analysis.BochnerCompactness` of DeepMind's PaperLib: 4 modules, 131 public theorems, 22 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ConeCompactness` | 23 | Cone-Valued Bochner `Lᵖ` Compactness and Chen–Jüngel–Liu Criterion |
| `GaugedCone` | 43 | Compactly Gauged Cones and the Nonlinear Ehrling Inequality |
| `IntervalEquicontinuity` | 31 | Interval `Lᵖ`-Equicontinuity, Power-Norm Transfer, and Zero Extension |
| `KolmogorovRiesz` | 34 | Kolmogorov–Riesz–Aubin–Simon Compactness and Uniform `Lᵖ`-Integrability |

### Cone-Valued Bochner `Lᵖ` Compactness and Chen–Jüngel–Liu Criterion

`PaperLib.Analysis.BochnerCompactness.ConeCompactness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BochnerCompactness/ConeCompactness.lean) · 23 public theorems · 3 definitions · 682 lines

This module develops cone-valued Bochner `Lᵖ` membership (`MeasureTheory.MemLpCone`) and the associated `Lᵖ` gauge norm (`MeasureTheory.lpGaugeNorm`), proves the compactness criterion for families bounded in a compactly gauged cone (`MeasureTheory.totallyBounded_of_memLpCone`), deduces the Chen–Jüngel–Liu compactness theorem for compatibly embedded spaces (`MeasureTheory.totallyBounded_range_of_memLpCone_of_equicontinuous_compatible`) and its continuous-embedding corollary (`MeasureTheory.totallyBounded_of_memLpCone_of_equicontinuous_compLp`), and provides an infinite-dimensional Sobolev witness on `W^{1,2}_0(0, 1) ↪ L²(0, 1)`.

**Main declarations**

- `MeasureTheory.MemLpCone`, `MeasureTheory.memLpCone_def`, `MeasureTheory.memLpCone_zero`, `MeasureTheory.MemLpCone.congr_ae`, `MeasureTheory.MemLpCone.memLp`, `MeasureTheory.MemLpCone.of_ae_mem_ofLinearMap`: cone-valued `Lᵖ` membership, a.e.-invariance, ambient `Lᵖ` membership for compactly gauged cones, and the linear-operator bridge.
- `MeasureTheory.lpGaugeNorm`, `MeasureTheory.lpGaugeNorm_def`, `MeasureTheory.lpGaugeNorm_zero`, `MeasureTheory.lpGaugeNorm_nonneg`, `MeasureTheory.lpGaugeNorm_congr_ae`, `MeasureTheory.lpGaugeNorm_smul`, `MeasureTheory.lpGaugeNorm_comp_add_right`, `MeasureTheory.lpGaugeNorm_eq_rpow_integral`, `MeasureTheory.MemLpCone.lpGaugeNorm_eq_eLpNorm_toReal`, `MeasureTheory.MemLpCone.eLpNorm_le_mul_lpGaugeNorm`: `Lᵖ` gauge norm and its homogeneity, translation-invariance, integral, and domination identities.
- `MeasureTheory.totallyBounded_of_memLpCone`: cone-valued Bochner `Lᵖ` compactness criterion on finite-dimensional real normed spaces with additive Haar measure (`1 ≤ p < ∞`).
- `MeasureTheory.totallyBounded_range_of_memLpCone_of_equicontinuous_compatible` and `MeasureTheory.totallyBounded_of_memLpCone_of_equicontinuous_compLp`: Chen–Jüngel–Liu compactness theorems reducing `Lᵖ(E; B)`-equicontinuity to `Lᵖ(E; Y)`-equicontinuity under sequential zero-limit compatibility or an injective continuous linear embedding.
- `MeasureTheory.sobolevConeTrajectories`, `MeasureTheory.exists_nonzero_mem_sobolevConeTrajectories`, `MeasureTheory.totallyBounded_sobolevConeTrajectories`: concrete infinite-dimensional witness instantiating `totallyBounded_of_memLpCone` on `GaugedCone.w1p0Ioo` for a nontrivial family of compactly supported `W^{1,2}_0(0, 1)`-valued trajectories in `L²(ℝ; L²(0, 1))`.

**Sources**: [Chen, Jüngel & Liu 2013](https://doi.org/10.1007/s10440-013-9858-8), *A Note on Aubin-Lions-Dubinskiĭ Lemmas*; [Simon 1986](https://doi.org/10.1007/bf01762360), *Compact sets in the space Lp(0, T; B)*; [Roubíček 2012](https://doi.org/10.1007/978-3-0348-0513-1), *Nonlinear Partial Differential Equations with Applications*; [Hytönen, van Neerven, Veraar & Weis 2016](https://doi.org/10.1007/978-3-319-48520-1), *Analysis in Banach Spaces*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*


### Compactly Gauged Cones and the Nonlinear Ehrling Inequality

`PaperLib.Analysis.BochnerCompactness.GaugedCone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BochnerCompactness/GaugedCone.lean) · 43 public theorems · 7 definitions · 889 lines

Flags: 1 formalization caveat

This module develops positively homogeneous gauged cones (`MeasureTheory.GaugedCone`), compactly gauged cones (`MeasureTheory.GaugedCone.IsCompactlyGauged`), their equivalence with compact linear operators, the nonlinear Ehrling / Chen–Jüngel–Liu interpolation inequality for compatible ambient embeddings, and concrete infinite-dimensional, non-convex, non-measurable-gauge, and sharpness witnesses.

**Main declarations**

- `MeasureTheory.GaugedCone`, `MeasureTheory.GaugedCone.ofNonempty`, `MeasureTheory.GaugedCone.sublevel`: positively homogeneous gauged cones, nonempty constructor, sublevel sets, and positive-homogeneity scaling (`sublevel_eq_smul_one`).
- `MeasureTheory.GaugedCone.IsCompactlyGauged`, `MeasureTheory.GaugedCone.isCompactlyGauged_iff_totallyBounded`, `MeasureTheory.GaugedCone.IsCompactlyGauged.isCompact_closure_sublevel`, `MeasureTheory.GaugedCone.IsCompactlyGauged.totallyBounded_sublevel`, `MeasureTheory.GaugedCone.IsCompactlyGauged.isBounded_sublevel`, `MeasureTheory.GaugedCone.IsCompactlyGauged.exists_norm_le_mul_gauge`: compactly gauged cones, total boundedness equivalence in Banach spaces, and linear norm domination.
- `MeasureTheory.GaugedCone.ofLinearMap`, `MeasureTheory.GaugedCone.sublevel_ofLinearMap_eq_image_closedBall`, `MeasureTheory.GaugedCone.isCompactlyGauged_ofLinearMap_iff`: canonical gauged cone of an injective linear map from a normed space, compactly gauged iff the operator is compact.
- `MeasureTheory.GaugedCone.IsCompactlyGauged.exists_norm_sub_le_mul_add_mul_norm`, `MeasureTheory.GaugedCone.IsCompactlyGauged.exists_norm_sub_le_of_continuousLinearMap`, `MeasureTheory.GaugedCone.exists_norm_le_of_isCompactOperator`: nonlinear Ehrling / Chen–Jüngel–Liu interpolation inequality and Aubin–Lions–Dubinskiĭ corollaries.
- `MeasureTheory.GaugedCone.w1p0Ioo`, `MeasureTheory.GaugedCone.isCompactlyGauged_w1p0Ioo`, `MeasureTheory.GaugedCone.exists_nonzero_mem_w1p0Ioo`: infinite-dimensional Sobolev witness `W^{1,2}_0(0, 1) ↪ L²(0, 1)`.
- `MeasureTheory.GaugedCone.axesCone`, `MeasureTheory.GaugedCone.isCompactlyGauged_axesCone`, `MeasureTheory.GaugedCone.not_convex_axesCone`: non-convex compactly gauged cone in `ℝ × ℝ`.
- `MeasureTheory.GaugedCone.exists_compactlyGaugedCone_nonMeasurable_gauge`: compactly gauged cone in `ℂ` admitting a continuous path whose composed gauge is not a.e.-measurable.
- `MeasureTheory.GaugedCone.not_isCompactlyGauged_ofLinearMap_id_L2`: sharpness showing that the identity cone on `L²(ℝ)` is not compactly gauged.

**Sources**: [Chen, Jüngel & Liu 2013](https://doi.org/10.1007/s10440-013-9858-8), *A Note on Aubin-Lions-Dubinskiĭ Lemmas*; [Simon 1986](https://doi.org/10.1007/bf01762360), *Compact sets in the space Lp(0, T; B)*; [Roubíček 2012](https://doi.org/10.1007/978-3-0348-0513-1), *Nonlinear Partial Differential Equations with Applications*; [Zeidler 1990](https://doi.org/10.1007/978-1-4612-0985-0), *Nonlinear Functional Analysis and Its Applications*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*


### Interval `Lᵖ`-Equicontinuity, Power-Norm Transfer, and Zero Extension

`PaperLib.Analysis.BochnerCompactness.IntervalEquicontinuity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BochnerCompactness/IntervalEquicontinuity.lean) · 31 public theorems · 5 definitions · 1,116 lines

This module develops translation `Lᵖ`-equicontinuity on bounded intervals `(0, T)` (`MeasureTheory.IsIntervalLpEquicontinuous`), the isometric zero-extension operator `MeasureTheory.extendByZeroIoo` from `Lᵖ(0, T; B)` to `Lᵖ(ℝ; B)`, the power-norm map `MeasureTheory.Lp.normRpow` sending `f ∈ Lᵖ(μ; B)` to `‖f‖ᵖ ∈ L¹(μ; ℝ)` together with its interval equicontinuity transfer, uniform vanishing of left and right boundary `Lᵖ` tails, the equivalence between interval `Lᵖ`-equicontinuity and whole-line `Lᵖ`-equicontinuity of zero extensions for bounded families, and a sharpness counterexample showing that boundedness cannot be omitted.

**Main declarations**

- `MeasureTheory.IsIntervalLpEquicontinuous`, `MeasureTheory.isIntervalLpEquicontinuous_def`, `MeasureTheory.isIntervalLpEquicontinuous_iff_integral`, `MeasureTheory.isIntervalLpEquicontinuous_top_iff`, `MeasureTheory.IsIntervalLpEquicontinuous.subset`, `MeasureTheory.isIntervalLpEquicontinuous_empty`, `MeasureTheory.isIntervalLpEquicontinuous_singleton`, `MeasureTheory.isIntervalLpEquicontinuous_union`, `Set.Finite.isIntervalLpEquicontinuous`: uniform right-shift `Lᵖ`-equicontinuity on `(0, T)` for `0 ≤ p ≤ ∞`, its integral and essential-supremum characterizations, and closure properties.
- `MeasureTheory.extendByZeroIoo`, `MeasureTheory.extendByZeroIoo_def`, `MeasureTheory.coeFn_extendByZeroIoo`, `MeasureTheory.coeFn_extendByZeroIoo_restrict`, `MeasureTheory.norm_extendByZeroIoo`, `MeasureTheory.IsIntervalLpEquicontinuous.of_extendByZeroIoo`, `MeasureTheory.isLpEquivanishing_extendByZeroIoo`: linear isometric zero extension `Lᵖ(0, T; B) →ₗᵢ[ℝ] Lᵖ(ℝ; B)`, automatic `Lᵖ`-equivanishing of zero-extended families, and deduction of interval `Lᵖ`-equicontinuity from whole-line `Lᵖ`-equicontinuity.
- `MeasureTheory.Lp.normRpow`, `MeasureTheory.Lp.normRpow_def`, `MeasureTheory.Lp.coeFn_normRpow`, `MeasureTheory.Lp.norm_normRpow`, `MeasureTheory.Lp.normRpow_zero`, `MeasureTheory.Lp.nonneg_normRpow`, `MeasureTheory.IsIntervalLpEquicontinuous.normRpow`: the `Lᵖ → L¹` power-norm map `f ↦ ‖f‖ᵖ` and transfer of interval `Lᵖ`-equicontinuity to interval `L¹`-equicontinuity on bounded families (`1 ≤ p < ∞`).
- `MeasureTheory.IsIntervalLpEquicontinuous.tendsto_left_tail`, `MeasureTheory.IsIntervalLpEquicontinuous.tendsto_left_tail_volume`, `MeasureTheory.IsIntervalLpEquicontinuous.tendsto_right_tail`, `MeasureTheory.IsIntervalLpEquicontinuous.tendsto_right_tail_volume`, `MeasureTheory.IsIntervalLpEquicontinuous.isLpEquicontinuous_extendByZeroIoo`, `MeasureTheory.isLpEquicontinuous_extendByZeroIoo_iff_of_isBounded`: uniform vanishing of endpoint `Lᵖ` integrals as `h → 0⁺` and preservation of `Lᵖ`-equicontinuity under zero extension to `ℝ` for bounded families (`1 ≤ p < ∞`).
- `MeasureTheory.unboundedConstIoo`, `MeasureTheory.not_isBounded_unboundedConstIoo`, `MeasureTheory.isIntervalLpEquicontinuous_unboundedConstIoo`, `MeasureTheory.not_isLpEquicontinuous_extendByZeroIoo_unboundedConstIoo`: unbounded family of constant functions `n • 1_{(0, 1)}` witnessing sharpness of boundedness in zero-extension `Lᵖ`-equicontinuity.

**Sources**: [Simon 1986](https://doi.org/10.1007/bf01762360), *Compact sets in the space Lp(0, T; B)*; [Hanche-Olsen, Holden & Malinnikova 2018](https://doi.org/10.1016/j.exmath.2018.03.002), *An improvement of the Kolmogorov-Riesz compactness theorem*; [Hytönen, van Neerven, Veraar & Weis 2016](https://doi.org/10.1007/978-3-319-48520-1), *Analysis in Banach Spaces*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*


### Kolmogorov–Riesz–Aubin–Simon Compactness and Uniform `Lᵖ`-Integrability

`PaperLib.Analysis.BochnerCompactness.KolmogorovRiesz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BochnerCompactness/KolmogorovRiesz.lean) · 34 public theorems · 7 definitions · 1,277 lines

This module develops the metric approximation lemma for total boundedness, the three characterizing properties of totally bounded subsets of Bochner `Lᵖ` spaces (`Lᵖ`-equivanishing, `Lᵖ`-equicontinuity, and total boundedness in the mean), the Kolmogorov–Riesz–Aubin–Simon compactness characterization in `Lᵖ(E, μ; B)` for any finite-dimensional real normed space `E` carrying an additive Haar measure `μ`, any real Banach space `B`, and any `1 ≤ p < ∞`, together with uniform `Lᵖ`-integrability and an explicit sharpness witness on `ℝ`.

**Main declarations**

- `Metric.totallyBounded_of_approx`, `Metric.totallyBounded_univ_of_approx`: metric approximation criteria for total boundedness via finite-resolution maps into pseudometric spaces.
- `MeasureTheory.IsLpEquivanishing`: uniform smallness of `Lᵖ` tails outside large balls, with `isLpEquivanishing_def`, `isLpEquivanishing_iff_exists_single`, `IsLpEquivanishing.subset`, `isLpEquivanishing_empty`, `isLpEquivanishing_singleton`, `isLpEquivanishing_union`, `Set.Finite.isLpEquivanishing`, and `TotallyBounded.isLpEquivanishing`.
- `MeasureTheory.IsLpEquicontinuous`: uniform `Lᵖ` continuity of translations, with `isLpEquicontinuous_def`, `isLpEquicontinuous_iff_integral`, `IsLpEquicontinuous.subset`, `isLpEquicontinuous_empty`, `isLpEquicontinuous_singleton`, `isLpEquicontinuous_union`, `Set.Finite.isLpEquicontinuous`, and `TotallyBounded.isLpEquicontinuous`.
- `MeasureTheory.IsTotallyBoundedInMean`: total boundedness of set integrals over bounded measurable sets, with `isTotallyBoundedInMean_def`, `IsTotallyBoundedInMean.subset`, `isTotallyBoundedInMean_empty`, and `TotallyBounded.isTotallyBoundedInMean`.
- `MeasureTheory.IsUniformlyLpIntegrable`: uniform `Lᵖ`-integrability on arbitrary measure spaces, with `isUniformlyLpIntegrable_def`, `IsUniformlyLpIntegrable.subset`, `isUniformlyLpIntegrable_empty`, `isUniformlyLpIntegrable_singleton`, `isUniformlyLpIntegrable_union`, `Set.Finite.isUniformlyLpIntegrable`, and `TotallyBounded.isUniformlyLpIntegrable`.
- `MeasureTheory.totallyBounded_Lp_iff`: the Kolmogorov–Riesz–Aubin–Simon theorem characterizing total boundedness in `Lᵖ(E, μ; B)` (`1 ≤ p < ∞`) by `Lᵖ`-equivanishing, `Lᵖ`-equicontinuity, and total boundedness in the mean.
- `MeasureTheory.IsUniformlyLpIntegrable.of_isBounded_of_equivanishing_of_equicontinuous` and `MeasureTheory.IsUniformlyLpIntegrable.exists_setIntegral_norm_rpow_lt`: deduction of uniform `Lᵖ`-integrability from boundedness, `Lᵖ`-equivanishing, and `Lᵖ`-equicontinuity, and uniform absolute continuity of `Lᵖ` integrals on sets of small measure.
- `MeasureTheory.escapingIndicators`, `MeasureTheory.not_isLpEquivanishing_escapingIndicators`, `MeasureTheory.not_totallyBounded_escapingIndicators`: concrete sharpness witness in `L²(ℝ; ℝ)` showing that boundedness and `L²`-equicontinuity alone do not imply total boundedness.

**Sources**: [Simon 1986](https://doi.org/10.1007/bf01762360), *Compact sets in the space Lp(0, T; B)*; [Hanche-Olsen, Holden & Malinnikova 2018](https://doi.org/10.1016/j.exmath.2018.03.002), *An improvement of the Kolmogorov-Riesz compactness theorem*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Hytönen, van Neerven, Veraar & Weis 2016](https://doi.org/10.1007/978-3-319-48520-1), *Analysis in Banach Spaces*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*


