# Unit Interval Carleson

Area `PaperLib.Analysis.UnitIntervalCarleson` of DeepMind's PaperLib: 3 modules, 84 public theorems, 8 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 45 | Carleson and Vanishing Carleson Measures on `[0, 1)` |
| `Moment` | 14 | Fubini Moment Identity, Gamma Estimate, and Carleson Moment Asymptotics on `[0, 1)` |
| `WeightChange` | 25 | Power-Weight Density Changes for Carleson Measures on `[0, 1)` |

### Carleson and Vanishing Carleson Measures on `[0, 1)`

`PaperLib.Analysis.UnitIntervalCarleson.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/UnitIntervalCarleson/Basic.lean) · 45 public theorems · 3 definitions · 592 lines

This module defines $s$-Carleson and vanishing $s$-Carleson Borel measures on the half-open unit interval $[0, 1)$, establishes finiteness, limit characterizations at $1^-$, cone and exponent closure laws, exponent-slackness upgrading to vanishing Carleson measures, and sharp positive and negative witnesses.

**Main declarations**

- `MeasureTheory.IsUnitCarlesonWith`, `MeasureTheory.isUnitCarlesonWith_def`, `MeasureTheory.isUnitCarlesonWith_iff`: explicit-constant $s$-Carleson predicate on `[0, 1)`.
- `MeasureTheory.IsUnitCarleson`, `MeasureTheory.isUnitCarleson_def`, `MeasureTheory.isUnitCarleson_iff`, `MeasureTheory.IsUnitCarlesonWith.isUnitCarleson`: existential $s$-Carleson predicate.
- `MeasureTheory.IsVanishingUnitCarleson`, `MeasureTheory.isVanishingUnitCarleson_def`, `MeasureTheory.isVanishingUnitCarleson_iff`: vanishing $s$-Carleson predicate on `[0, 1)`.
- `MeasureTheory.IsUnitCarlesonWith.isFiniteMeasure`, `MeasureTheory.IsUnitCarleson.isFiniteMeasure`, `MeasureTheory.IsVanishingUnitCarleson.isFiniteMeasure`: automatic total finiteness.
- `MeasureTheory.isVanishingUnitCarleson_iff_tendsto`: equivalence with `Tendsto (fun t : ℝ ↦ μ.real (Set.Ico t 1) / (1 - t) ^ s) (nhdsWithin 1 (Set.Iio 1)) (nhds 0)` for finite measures supported on `[0, 1)`.
- `MeasureTheory.IsUnitCarlesonWith.mono`, `MeasureTheory.IsUnitCarlesonWith.anti`, `MeasureTheory.isUnitCarlesonWith_zero`, `MeasureTheory.IsUnitCarlesonWith.smul`, `MeasureTheory.IsUnitCarlesonWith.add`, `MeasureTheory.IsUnitCarleson.anti`, `MeasureTheory.isUnitCarleson_zero`, `MeasureTheory.IsUnitCarleson.smul`, `MeasureTheory.IsUnitCarleson.add`, `MeasureTheory.IsVanishingUnitCarleson.anti`, `MeasureTheory.isVanishingUnitCarleson_zero`, `MeasureTheory.IsVanishingUnitCarleson.smul`, `MeasureTheory.IsVanishingUnitCarleson.add`, `MeasureTheory.IsVanishingUnitCarleson.of_lt`: monotonicity, exponent anti-monotonicity, cone closure, and strict exponent-slackness upgrade.
- `MeasureTheory.isUnitCarlesonWith_dirac_zero`, `MeasureTheory.isVanishingUnitCarleson_dirac_zero`, `MeasureTheory.isUnitCarlesonWith_volume_Ico`, `MeasureTheory.isVanishingUnitCarleson_volume_Ico`, `MeasureTheory.not_isVanishingUnitCarleson_volume_Ico`, `MeasureTheory.not_isUnitCarleson_volume_Ico`: concrete positive and negative witnesses.

**Literature-linked results**

- *theorem, close match* — Proves finiteness, cone/scaling invariance, vanishing boundary characterizations, Dirac mass examples, and non-Carleson failure of Lebesgue measure. (45 declarations; Carleson 1962; Power 1980; Duren & Schuster 2004)

**Sources**: [Garnett 1981](https://doi.org/10.1016/s0079-8169(08)x6067-2), *Bounded Analytic Functions*; [Stein 1993](https://doi.org/10.1515/9781400883929), *Harmonic Analysis (PMS-43)*; [Carleson 1962](https://doi.org/10.2307/1970375), *Interpolations by Bounded Analytic Functions and the Corona Problem*; [Power 1980](https://doi.org/10.1112/blms/12.3.207), *Vanishing Carleson Measures*; [Duren & Schuster 2004](https://doi.org/10.1090/surv/100), *Bergman Spaces*


### Fubini Moment Identity, Gamma Estimate, and Carleson Moment Asymptotics on `[0, 1)`

`PaperLib.Analysis.UnitIntervalCarleson.Moment` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/UnitIntervalCarleson/Moment.lean) · 14 public theorems · 0 definitions · 563 lines

This module develops power-moment identities and asymptotic decay bounds for $s$-Carleson and vanishing $s$-Carleson measures on $[0, 1)$:

1. **Fubini moment identity**: for any finite measure `ν` and exponent `a > 0`, `∫ t in Set.Ico (0 : ℝ) 1, t ^ a ∂ν` equals `a * ∫ t in Set.Ioo (0 : ℝ) 1, t ^ (a - 1) * ν.real (Set.Ico t 1)` via Tonelli's theorem (`lintegral_lintegral_swap`).
2. **Elementary Gamma bound**: for `a > 0` and `s ≥ 0`, `∫ t in Set.Ioo (0 : ℝ) 1, t ^ (a - 1) * (1 - t) ^ s ≤ Real.Gamma (s + 1) / a ^ (s + 1)` via the change of variables `t = Real.exp (-v)` on `(0, ∞)` and `1 - Real.exp (-v) ≤ v`.
3. **$O(z^{-s})$ Carleson moment bound**: for `s > 0`, `IsUnitCarlesonWith s C ν`, and `z > 1`, `∫ t in Set.Ico (0 : ℝ) 1, t ^ (z - 1) ∂ν` is bounded by `(C : ℝ) * (2 ^ s * max 1 (Real.Gamma (s + 2))) * z ^ (-s)`.
4. **$o(z^{-s})$ vanishing Carleson asymptotics**: for `s > 0` and `IsVanishingUnitCarleson s ν`, `∫ t in Set.Ico (0 : ℝ) 1, t ^ (z - 1) ∂ν = o(z ^ (-s))` as `z → +∞`.
5. **Sharpness and concrete checks**: exact evaluation on `volume.restrict (Set.Ico 0 1)` (`∫ t in Ico 0 1, t ^ (z - 1) = z⁻¹`) showing sharpness of the `z ^ (-s)` rate and failure of little-o decay without the vanishing hypothesis, alongside exponential decay for point masses.

**Main declarations**

- `MeasureTheory.integral_rpow_Ico_eq_integral_Ioo`, `MeasureTheory.integral_rpow_eq_integral_Ioo`, `MeasureTheory.integrableOn_rpow_mul_measureReal_Ico`: Fubini moment identity and integrability.
- `MeasureTheory.integrableOn_Ioo_rpow_mul_one_sub_rpow`, `MeasureTheory.integral_Ioo_rpow_mul_one_sub_rpow_le`: elementary Gamma bound.
- `MeasureTheory.integral_rpow_sub_one_le_of_isUnitCarlesonWith`: uniform `z ^ (-s)` bound for `s`-Carleson measures.
- `MeasureTheory.exists_forall_ge_integral_rpow_sub_one_le`, `MeasureTheory.tendsto_rpow_mul_integral_rpow_sub_one_zero`: uniform little-o bound and limit for vanishing `s`-Carleson measures.
- `MeasureTheory.integral_rpow_sub_one_volume_Ico`, `MeasureTheory.not_exists_forall_ge_integral_rpow_sub_one_le_volume_Ico`, `MeasureTheory.integral_rpow_sub_one_dirac_zero`, `MeasureTheory.integral_rpow_sub_one_dirac_half`: concrete witness evaluations and sharpness.

**Literature-linked results**

- *theorem, close match* — Proves Fubini boundary-moment identities, Beta/Gamma bounds, uniform Carleson embedding bounds, and vanishing-Carleson zero asymptotics on [0, 1). (14 declarations; Carleson 1962; Power 1980; Hastings 1975)

**Sources**: [Garnett 1981](https://doi.org/10.1016/s0079-8169(08)x6067-2), *Bounded Analytic Functions*; [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Carleson 1962](https://doi.org/10.2307/1970375), *Interpolations by Bounded Analytic Functions and the Corona Problem*; [Power 1980](https://doi.org/10.1112/blms/12.3.207), *Vanishing Carleson Measures*; [Hastings 1975](https://doi.org/10.1090/s0002-9939-1975-0374886-9), *A Carleson measure theorem for Bergman spaces*


### Power-Weight Density Changes for Carleson Measures on `[0, 1)`

`PaperLib.Analysis.UnitIntervalCarleson.WeightChange` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/UnitIntervalCarleson/WeightChange.lean) · 25 public theorems · 5 definitions · 694 lines

This module defines the boundary power density `MeasureTheory.unitPowerDensity` and the power-weighted measure `MeasureTheory.weightedUnitMeasure μ r` on `[0, 1)`, proves the basic algebraic and measure-theoretic simplification API, establishes the sharp generalized Bao--Sun--Wulan power-weight equivalence for both $s$-Carleson and vanishing $s$-Carleson measures when $s > 0$ and $s + r > 0$, and constructs sharpness counterexamples at the borderline $s + r = 0$ ($s = 1 / 2$, $r = -1 / 2$).

**Main declarations**

- `MeasureTheory.unitPowerDensity`, `MeasureTheory.unitPowerDensity_def`, `MeasureTheory.unitPowerDensity_apply`, `MeasureTheory.measurable_unitPowerDensity`: the boundary power weight `(1 - t) ^ r` in `ℝ≥0∞`.
- `MeasureTheory.weightedUnitMeasure`, `MeasureTheory.weightedUnitMeasure_def`, `MeasureTheory.weightedUnitMeasure_compl_Ico`, `MeasureTheory.weightedUnitMeasure_zero_exp`, `MeasureTheory.weightedUnitMeasure_add`, `MeasureTheory.weightedUnitMeasure_neg_cancel`, `MeasureTheory.weightedUnitMeasure_Ico_apply`: the power-weighted measure `(μ.restrict (Set.Ico (0 : ℝ) 1)).withDensity (unitPowerDensity r)` and its algebraic calculus.
- `MeasureTheory.IsUnitCarlesonWith.weightedUnitMeasure_of_nonneg`, `MeasureTheory.IsUnitCarlesonWith.weightedUnitMeasure`, `MeasureTheory.IsUnitCarleson.weightedUnitMeasure`, `MeasureTheory.IsVanishingUnitCarleson.weightedUnitMeasure`: quantitative and qualitative forward transfer for `0 < s + r`.
- `MeasureTheory.isUnitCarleson_weightedUnitMeasure_iff`, `MeasureTheory.isVanishingUnitCarleson_weightedUnitMeasure_iff`, `MeasureTheory.isUnitCarleson_weightedUnitMeasure_iff_abs_lt`, `MeasureTheory.isVanishingUnitCarleson_weightedUnitMeasure_iff_abs_lt`: sharp generalized Bao--Sun--Wulan power-weight equivalences.
- `MeasureTheory.not_isUnitCarleson_weightedUnitMeasure_half_neg_half`, `MeasureTheory.exists_isVanishingUnitCarleson_not_weightedUnitCarleson_half_neg_half`: sharpness witnesses showing failure at `s = 1 / 2`, `r = -1 / 2` (`s + r = 0`).

**Literature-linked results**

- *theorem, close match* — Establishes exact exponent shifts for power-weighted Carleson and vanishing Carleson measures together with critical threshold counterexamples. (25 declarations; Hastings 1975; Duren & Schuster 2004; Fefferman & Stein 1972)

**Sources**: [Stein 1993](https://doi.org/10.1515/9781400883929), *Harmonic Analysis (PMS-43)*; [Garnett 1981](https://doi.org/10.1016/s0079-8169(08)x6067-2), *Bounded Analytic Functions*; [Hastings 1975](https://doi.org/10.1090/s0002-9939-1975-0374886-9), *A Carleson measure theorem for Bergman spaces*; [Duren & Schuster 2004](https://doi.org/10.1090/surv/100), *Bergman Spaces*; [Fefferman & Stein 1972](https://doi.org/10.1007/bf02392215), *Hp spaces of several variables*


