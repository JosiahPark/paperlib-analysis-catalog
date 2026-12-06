# Discrete BMO

Area `PaperLib.Analysis.DiscreteBMO` of DeepMind's PaperLib: 8 modules, 285 public theorems, 17 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BMO` | 53 | Discrete `BMO(ℤ)` Seminorm and Infimum Characterization |
| `CalderonZygmund` | 26 | Discrete Fractional Calderón–Zygmund Decomposition on `ℤ` |
| `FeffermanStein` | 16 | Discrete Fefferman–Stein Sharp Maximal Inequality |
| `GoodLambda` | 14 | Pointwise Sharp-Maximal Domination and Discrete Good-λ Inequality |
| `Maximal` | 85 | Centered, Uncentered, and Dyadic Discrete Maximal Operators on `ℤ` |
| `MaximalLp` | 20 | Strong-Type `ℓ^p` Comparisons and Unconditional Bounds for Discrete Maximal Operators |
| `MaximalWeak` | 18 | Dyadic Level Sets, Sharp Weak-Type `(1, 1)`, and `3 I_j` Distribution Bounds |
| `Oscillation` | 53 | Discrete Mean Oscillation and Sharp Maximal Operator on `ℤ` |

### Discrete `BMO(ℤ)` Seminorm and Infimum Characterization

`PaperLib.Analysis.DiscreteBMO.BMO` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DiscreteBMO/BMO.lean) · 53 public theorems · 2 definitions · 1,325 lines

The space `BMO(ℤ)` of sequences on `ℤ` of bounded mean oscillation (`PaperLib.Analysis.DiscreteBMO.MemDiscreteBMO` and `PaperLib.Analysis.DiscreteBMO.discreteBMOSeminorm`), its interval-supremum identity, the infimum-constant characterization of both `M^#` and the `BMO(ℤ)` seminorm, the sharp Cauchy–Schwarz `ℓ^∞` bound `‖a‖_* ≤ ‖a‖_∞`, the strict inclusion `ℓ^∞(ℤ) ⊂neq BMO(ℤ)` via `k ↦ log (|k| + 1)`, exact evaluation `‖δ₀‖_* = 1 / 2`, sharpness of the factor `2` in `M^#(|a|) ≤ 2 M^# a` via `δ₀ - δ₁`, and the linear non-membership witness `M^# id(m) = ⊤`.

**Main definitions**

- `PaperLib.Analysis.DiscreteBMO.discreteBMOSeminorm`: the `ℝ≥0∞`-valued `BMO(ℤ)` seminorm `‖a‖_* = sup_{m ∈ ℤ} M^# a(m)`.
- `PaperLib.Analysis.DiscreteBMO.MemDiscreteBMO`: membership predicate `discreteBMOSeminorm a < ⊤`.

**Main results**

- `PaperLib.Analysis.DiscreteBMO.memDiscreteBMO_iff`, `PaperLib.Analysis.DiscreteBMO.discreteBMOSeminorm_eq_iSup_interval`: interval-supremum identity, constant invariance, absolute homogeneity, subadditivity, and `|a|` bounds.
- Infimum characterization of `discreteSharpMaximalENorm` and `discreteBMOSeminorm`: `PaperLib.Analysis.DiscreteBMO.half_mul_discreteSharpMaximalENorm_le_iSup_iInf`, `PaperLib.Analysis.DiscreteBMO.iSup_iInf_le_discreteSharpMaximalENorm`, `PaperLib.Analysis.DiscreteBMO.half_mul_discreteBMOSeminorm_le_iSup_iInf`, `PaperLib.Analysis.DiscreteBMO.iSup_iInf_le_discreteBMOSeminorm`, `PaperLib.Analysis.DiscreteBMO.half_mul_toReal_discreteBMOSeminorm_le`, `PaperLib.Analysis.DiscreteBMO.toReal_iSup_iInf_le_discreteBMOSeminorm`, `PaperLib.Analysis.DiscreteBMO.half_mul_discreteBMOSeminorm_toReal_le_sSup`, `PaperLib.Analysis.DiscreteBMO.sSup_sInf_le_discreteBMOSeminorm_toReal`.
- Sharp Cauchy–Schwarz `ℓ^∞` embedding and strict inclusion `ℓ^∞(ℤ) ⊂neq BMO(ℤ)`: `PaperLib.Analysis.DiscreteBMO.discreteMeanOsc_le_of_bdd`, `PaperLib.Analysis.DiscreteBMO.discreteBMOSeminorm_le_of_bdd`, `PaperLib.Analysis.DiscreteBMO.memDiscreteBMO_of_bdd`, `PaperLib.Analysis.DiscreteBMO.discreteBMOSeminorm_log_abs_add_one_le`, `PaperLib.Analysis.DiscreteBMO.memDiscreteBMO_log_abs_add_one`, `PaperLib.Analysis.DiscreteBMO.not_bdd_log_abs_add_one`.
- Sharpness of factor `2` in `M^#(|a|) ≤ 2 M^# a` via `δ₀ - δ₁` (in `PaperLib.Analysis.DiscreteBMO`): `discreteSharpMaximalENorm_single_zero_sub_single_one_of_ge_four`, `discreteSharpMaximalENorm_abs_single_zero_sub_single_one_of_ge_four`, `discreteSharpMaximalENorm_lt_abs_single_zero_sub_single_one`, `discreteSharpMaximalENorm_single_zero_sub_single_one_at_three`, `discreteSharpMaximalENorm_abs_single_zero_sub_single_one_at_three`, `tendsto_discreteSharpMaximal_abs_div_single_zero_sub_single_one`, `exists_lt_mul_discreteSharpMaximalENorm_abs`.
- Canonical witnesses: `PaperLib.Analysis.DiscreteBMO.discreteBMOSeminorm_single_zero`, `PaperLib.Analysis.DiscreteBMO.memDiscreteBMO_single_zero`, `PaperLib.Analysis.DiscreteBMO.discreteSharpMaximalENorm_id_eq_top`, `PaperLib.Analysis.DiscreteBMO.not_memDiscreteBMO_id`, `PaperLib.Analysis.DiscreteBMO.discreteBMOSeminorm_id_eq_top`.

**Literature-linked results**

- *theorem, close match* — Proved results on discrete bounded mean oscillation on Z, Hardy-Littlewood maximal operators, good-lambda estimates, and Fefferman-Stein sharp inequalities in DiscreteBMO.BMO (Discrete BMO(Z) Seminorm and Infimum Characterization). (15 declarations; Fefferman & Stein 1972; John & Nirenberg 1961; Coifman & Fefferman 1974)
- *theorem, close match* — Proved results on discrete bounded mean oscillation on Z, Hardy-Littlewood maximal operators, good-lambda estimates, and Fefferman-Stein sharp inequalities in DiscreteBMO.BMO (Discrete BMO(Z) Seminorm and Infimum Characterization). (15 declarations; Fefferman & Stein 1972; John & Nirenberg 1961; Coifman & Fefferman 1974)
- *theorem, close match* — Proved results on discrete bounded mean oscillation on Z, Hardy-Littlewood maximal operators, good-lambda estimates, and Fefferman-Stein sharp inequalities in DiscreteBMO.BMO (Discrete BMO(Z) Seminorm and Infimum Characterization). (15 declarations; Fefferman & Stein 1972; John & Nirenberg 1961; Coifman & Fefferman 1974)
- *theorem, close match* — Proved results on discrete bounded mean oscillation on Z, Hardy-Littlewood maximal operators, good-lambda estimates, and Fefferman-Stein sharp inequalities in DiscreteBMO.BMO (Discrete BMO(Z) Seminorm and Infimum Characterization). (8 declarations; Fefferman & Stein 1972; John & Nirenberg 1961; Coifman & Fefferman 1974)

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1230-8), *Modern Fourier Analysis*; [Fefferman & Stein 1972](https://doi.org/10.1007/bf02392215), *Hp spaces of several variables*; [John & Nirenberg 1961](https://doi.org/10.1002/cpa.3160140317), *On functions of bounded mean oscillation*; [Coifman & Fefferman 1974](https://doi.org/10.4064/sm-51-3-241-250), *Weighted norm inequalities for maximal functions and singular integrals*


### Discrete Fractional Calderón–Zygmund Decomposition on `ℤ`

`PaperLib.Analysis.DiscreteBMO.CalderonZygmund` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DiscreteBMO/CalderonZygmund.lean) · 26 public theorems · 2 definitions · 737 lines

Flags: 1 formalization caveat

Foundational theory of the discrete (fractional) Calderón–Zygmund stopping-time decomposition on `ℤ` over canonical dyadic intervals `I_{N,j} = {(j - 1) 2^N + 1, ..., j 2^N}`, covering the fractional `ℓ^1`-average `discreteFracAvg`, the maximal stopping-time family `discreteCZIntervals`, `ℓ^p`-decay and stopping-time existence (`α < 1` and `α ≤ 1 / p`), upper average bounds, pairwise disjointness, pointwise exterior bounds, nesting under threshold decrease, finiteness (`α ≤ 1 / p`), symmetric 2-fold dilation monotonicity, adjacent dyadic covering of short discrete intervals, and concrete non-vacuity, scale-sharpness, and critical-endpoint witnesses.

**Main declarations**

- `MeasureTheory.discreteFracAvg`: fractional `ℓ^1`-average `|J|^{α - 1} ∑_{k ∈ J} |a(k)|` on a nonempty `Finset ℤ` (and `0` on `∅`), with `discreteFracAvg_def`, `discreteFracAvg_empty`, `discreteFracAvg_of_nonempty`, `discreteFracAvg_nonneg`, `discreteFracAvg_zero_alpha`, `discreteFracAvg_singleton`, and `discreteFracAvg_const_mul`.
- `MeasureTheory.discreteCZIntervals`: maximal dyadic intervals at scale `N ≥ Nmin` whose fractional average strictly exceeds `t` while all strictly coarser dyadic ancestors have average at most `t`, with `discreteCZIntervals_def`, `mem_discreteCZIntervals`, `le_scale_of_mem_discreteCZIntervals`, `lt_discreteFracAvg_of_mem_discreteCZIntervals`, and `parent_discreteFracAvg_le_of_mem_discreteCZIntervals`.
- `MeasureTheory.discreteFracAvg_dyadic_le_of_memℓp`, `MeasureTheory.tendsto_discreteFracAvg_dyadic_atTop`, `MeasureTheory.exists_mem_discreteCZIntervals_of_lt_discreteFracAvg`: `ℓ^p(ℤ)` upper bound, large-scale vanishing for `α < 1` and `α ≤ 1 / p`, and existence of a maximal Calderón–Zygmund ancestor.
- `MeasureTheory.discreteFracAvg_le_two_rpow_mul_of_mem_discreteCZIntervals`, `MeasureTheory.discreteFracAvg_le_two_mul_of_mem_discreteCZIntervals`: upper bounds `≤ 2^{1-α} t` and (for `0 ≤ α`) `≤ 2 t` on Calderón–Zygmund intervals.
- `MeasureTheory.pairwiseDisjoint_discreteCZIntervals`, `MeasureTheory.abs_le_of_notMem_discreteCZIntervals`, `MeasureTheory.exists_superset_mem_discreteCZIntervals_of_lt`, `MeasureTheory.finite_discreteCZIntervals`, `MeasureTheory.finite_biUnion_discreteCZIntervals`: pairwise disjointness, exterior pointwise bound `|a(n)| ≤ t` when `Nmin = 0` (for `α < 1`, `α ≤ 1 / p`), nesting under threshold decrease (for `α < 1`, `α ≤ 1 / p`), and finiteness of the Calderón–Zygmund family and its union (for `α ≤ 1 / p`).
- `MeasureTheory.discreteDyadicInterval_subset_symmDilate_of_subset`, `MeasureTheory.discreteInterval_subset_adjacent_dyadic`: symmetric 2-fold dilation monotonicity and adjacent-dyadic covering / symmetric-dilation containment for short discrete intervals.
- `MeasureTheory.discreteCZIntervals_zero_single_zero`, `MeasureTheory.discreteCZIntervals_half_single_zero`: concrete non-vacuity, scale-sharpness, and critical-endpoint (`p = 2`, `α = 1 / 2`) witnesses on `Pi.single 0 (2 : ℝ)`.

**Literature-linked results**

- *theorem, close match* — Proved results on discrete bounded mean oscillation on Z, Hardy-Littlewood maximal operators, good-lambda estimates, and Fefferman-Stein sharp inequalities in DiscreteBMO.CalderonZygmund (Discrete Fractional Calderón-Zygmund Decomposition on). (15 declarations; Coifman & Fefferman 1974; Magyar, Stein & Wainger 2002; Fefferman & Stein 1972)
- *theorem, close match* — Proved results on discrete bounded mean oscillation on Z, Hardy-Littlewood maximal operators, good-lambda estimates, and Fefferman-Stein sharp inequalities in DiscreteBMO.CalderonZygmund (Discrete Fractional Calderón-Zygmund Decomposition on). (11 declarations; Coifman & Fefferman 1974; Magyar, Stein & Wainger 2002; Fefferman & Stein 1972)

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1230-8), *Modern Fourier Analysis*; [Coifman & Fefferman 1974](https://doi.org/10.4064/sm-51-3-241-250), *Weighted norm inequalities for maximal functions and singular integrals*; [Magyar, Stein & Wainger 2002](https://doi.org/10.2307/3062154), *Discrete Analogues in Harmonic Analysis: Spherical Averages*; [Fefferman & Stein 1972](https://doi.org/10.1007/bf02392215), *Hp spaces of several variables*


### Discrete Fefferman–Stein Sharp Maximal Inequality

`PaperLib.Analysis.DiscreteBMO.FeffermanStein` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DiscreteBMO/FeffermanStein.lean) · 16 public theorems · 0 definitions · 699 lines

Discrete Fefferman–Stein sharp-maximal `ℓ^p` inequality (`1 < p`) with explicit constant `2 ^ (p ^ 2 + 3 * p + 1)` proved via truncated layer-cake absorption from the discrete good-`λ` inequality, two-sided `ℓ^p` norm equivalences among `a`, `M^# a`, `M a`, `M' a`, and `M_d a`, and concrete non-vacuity and hypothesis-sharpness witnesses.

**Main declarations**

- Discrete Fefferman–Stein inequalities (`1 < p`) with explicit constant `2 ^ (p ^ 2 + 3 * p + 1)`: `MeasureTheory.tsum_rpow_discreteDyadicMaximalPosENorm_le_sharp`, `MeasureTheory.tsum_rpow_discreteDyadicMaximalENorm_le_sharp`, `MeasureTheory.tsum_rpow_discreteDyadicMaximalPosENorm_le_sharp_of_tsum_lt_top`, `MeasureTheory.tsum_rpow_discreteDyadicMaximalENorm_le_sharp_of_tsum_lt_top`, `MeasureTheory.tsum_rpow_discreteDyadicMaximalPosENorm_le_sharp_of_memℓp`, `MeasureTheory.tsum_rpow_discreteDyadicMaximalENorm_le_sharp_of_memℓp`, `MeasureTheory.exists_tsum_rpow_discreteDyadicMaximalPosENorm_le_sharp`, `MeasureTheory.exists_tsum_rpow_discreteDyadicMaximalENorm_le_sharp`, `MeasureTheory.tsum_rpow_discreteDyadicMaximalPos_le_sharp`, `MeasureTheory.tsum_rpow_discreteDyadicMaximal_le_sharp`, `MeasureTheory.lp_norm_discreteDyadicMaximalPos_le_sharp`, `MeasureTheory.lp_norm_discreteDyadicMaximal_le_sharp`.
- Two-sided `ℓ^p` norm equivalences with `M^#`: `MeasureTheory.lp_norm_discreteSharpMaximal_equiv_pos`, `MeasureTheory.lp_norm_discreteSharpMaximal_equiv`.
- Concrete non-vacuity and sharpness witnesses: `MeasureTheory.feffermanStein_witness_single_zero`, `MeasureTheory.not_feffermanStein_const_one`.

**Literature-linked results**

- *theorem, close match* — Proved results on discrete bounded mean oscillation on Z, Hardy-Littlewood maximal operators, good-lambda estimates, and Fefferman-Stein sharp inequalities in DiscreteBMO.FeffermanStein (Discrete Fefferman-Stein Sharp Maximal Inequality). (15 declarations; Fefferman & Stein 1972; John & Nirenberg 1961; Coifman & Fefferman 1974)
- *theorem, close match* — Proved results on discrete bounded mean oscillation on Z, Hardy-Littlewood maximal operators, good-lambda estimates, and Fefferman-Stein sharp inequalities in DiscreteBMO.FeffermanStein (Discrete Fefferman-Stein Sharp Maximal Inequality). (1 declaration; Fefferman & Stein 1972; John & Nirenberg 1961; Coifman & Fefferman 1974)

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1230-8), *Modern Fourier Analysis*; [Fefferman & Stein 1972](https://doi.org/10.1007/bf02392215), *Hp spaces of several variables*; [John & Nirenberg 1961](https://doi.org/10.1002/cpa.3160140317), *On functions of bounded mean oscillation*; [Coifman & Fefferman 1974](https://doi.org/10.4064/sm-51-3-241-250), *Weighted norm inequalities for maximal functions and singular integrals*


### Pointwise Sharp-Maximal Domination and Discrete Good-λ Inequality

`PaperLib.Analysis.DiscreteBMO.GoodLambda` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DiscreteBMO/GoodLambda.lean) · 14 public theorems · 0 definitions · 513 lines

Pointwise domination `M^# a(m) ≤ 2 M a(m)` between the discrete sharp maximal operator and the uncentered Hardy–Littlewood maximal operator, consequent `ℓ^p(ℤ)` finiteness of `M^# a` for `1 < p` and `a ∈ ℓ^p(ℤ)`, and the discrete good-`λ` inequalities for the dyadic maximal operators `M_d^{(1)}` (`N ≥ 1`) and `M_d^{(0)}` (`N ≥ 0`) against `M^#`.

**Main declarations**

- `MeasureTheory.discreteSharpMaximalENorm_le_two_mul_discreteUncenteredMaximalENorm`, `MeasureTheory.discreteSharpMaximal_le_two_mul_discreteUncenteredMaximal`, `MeasureTheory.tsum_rpow_discreteSharpMaximalENorm_lt_top`, `MeasureTheory.memℓp_discreteSharpMaximal`: pointwise domination `M^# ≤ 2 M` and `ℓ^p` finiteness of `M^# a` for `1 < p`.
- Discrete good-`λ` inequalities in `ncard`, `encard` (`ℝ≥0∞`), `Measure.count`, and real-valued forms: `MeasureTheory.ncard_lt_discreteDyadicMaximalPosENorm_and_sharp_le`, `MeasureTheory.encard_lt_discreteDyadicMaximalPosENorm_and_sharp_le`, `MeasureTheory.count_lt_discreteDyadicMaximalPosENorm_and_sharp_le`, `MeasureTheory.ncard_lt_discreteDyadicMaximalENorm_and_sharp_le`, `MeasureTheory.encard_lt_discreteDyadicMaximalENorm_and_sharp_le`, `MeasureTheory.count_lt_discreteDyadicMaximalENorm_and_sharp_le` (and real-valued variants).

**Literature-linked results**

- *theorem, close match* — Proved results on discrete bounded mean oscillation on Z, Hardy-Littlewood maximal operators, good-lambda estimates, and Fefferman-Stein sharp inequalities in DiscreteBMO.GoodLambda (Pointwise Sharp-Maximal Domination and Discrete Good- Inequality). (14 declarations; Coifman & Fefferman 1974; Magyar, Stein & Wainger 2002; Fefferman & Stein 1972)

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1230-8), *Modern Fourier Analysis*; [Coifman & Fefferman 1974](https://doi.org/10.4064/sm-51-3-241-250), *Weighted norm inequalities for maximal functions and singular integrals*; [Magyar, Stein & Wainger 2002](https://doi.org/10.2307/3062154), *Discrete Analogues in Harmonic Analysis: Spherical Averages*; [Fefferman & Stein 1972](https://doi.org/10.1007/bf02392215), *Hp spaces of several variables*


### Centered, Uncentered, and Dyadic Discrete Maximal Operators on `ℤ`

`PaperLib.Analysis.DiscreteBMO.Maximal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DiscreteBMO/Maximal.lean) · 85 public theorems · 9 definitions · 762 lines

Definitions, supremum interfaces, algebraic properties, pointwise equivalences (`M' ≤ M_c ≤ M ≤ 3 M'`, `M_d^{(1)} ≤ M_d^{(0)} ≤ M`), and `ℓ^p` recovery lemmas for the positive-radius centered (`M'`), uncentered (`M`), and dyadic (`M_d^{(1)}`, `M_d^{(0)}`) discrete Hardy–Littlewood maximal operators on `ℤ`.

**Main declarations**

- `MeasureTheory.discreteCenteredPosMaximalENorm`, `MeasureTheory.discreteCenteredPosMaximal`, `MeasureTheory.discreteUncenteredMaximalENorm`, `MeasureTheory.discreteUncenteredMaximal`, `MeasureTheory.discreteDyadicMaximalPosENorm`, `MeasureTheory.discreteDyadicMaximalPos`, `MeasureTheory.discreteDyadicMaximalENorm`, `MeasureTheory.discreteDyadicMaximal` with full APIs.
- Pointwise comparisons (`discreteCenteredPosMaximalENorm_le_discreteUncenteredMaximalENorm`, `discreteUncenteredMaximalENorm_le_three_mul_discreteCenteredPosMaximalENorm`, `discreteDyadicMaximalPosENorm_le_discreteDyadicMaximalENorm`, `discreteDyadicMaximalENorm_le_discreteUncenteredMaximalENorm`, `discreteCenteredPosMaximalENorm_le_discreteMaximalENorm`, `discreteMaximalENorm_le_three_mul_discreteCenteredPosMaximalENorm`) and `ℓ^p` recovery (`MeasureTheory.memℓp_of_tsum_rpow_discreteDyadicMaximalPosENorm`, `MeasureTheory.memℓp_of_memℓp_discreteDyadicMaximalPos`, `MeasureTheory.memℓp_of_tsum_rpow_discreteDyadicMaximalENorm`, `MeasureTheory.memℓp_of_memℓp_discreteDyadicMaximal`).

**Literature-linked results**

- *theorem, close match* — Proved results on discrete bounded mean oscillation on Z, Hardy-Littlewood maximal operators, good-lambda estimates, and Fefferman-Stein sharp inequalities in DiscreteBMO.Maximal (Centered, Uncentered, and Dyadic Discrete Maximal Operators on). (15 declarations; Coifman & Fefferman 1974; Magyar, Stein & Wainger 2002; Fefferman & Stein 1972)
- *theorem, close match* — Proved results on discrete bounded mean oscillation on Z, Hardy-Littlewood maximal operators, good-lambda estimates, and Fefferman-Stein sharp inequalities in DiscreteBMO.Maximal (Centered, Uncentered, and Dyadic Discrete Maximal Operators on). (15 declarations; Coifman & Fefferman 1974; Magyar, Stein & Wainger 2002; Fefferman & Stein 1972)
- *theorem, close match* — Proved results on discrete bounded mean oscillation on Z, Hardy-Littlewood maximal operators, good-lambda estimates, and Fefferman-Stein sharp inequalities in DiscreteBMO.Maximal (Centered, Uncentered, and Dyadic Discrete Maximal Operators on). (15 declarations; Coifman & Fefferman 1974; Magyar, Stein & Wainger 2002; Fefferman & Stein 1972)
- *theorem, close match* — Proved results on discrete bounded mean oscillation on Z, Hardy-Littlewood maximal operators, good-lambda estimates, and Fefferman-Stein sharp inequalities in DiscreteBMO.Maximal (Centered, Uncentered, and Dyadic Discrete Maximal Operators on). (15 declarations; Coifman & Fefferman 1974; Magyar, Stein & Wainger 2002; Fefferman & Stein 1972)
- *theorem, close match* — Proved results on discrete bounded mean oscillation on Z, Hardy-Littlewood maximal operators, good-lambda estimates, and Fefferman-Stein sharp inequalities in DiscreteBMO.Maximal (Centered, Uncentered, and Dyadic Discrete Maximal Operators on). (15 declarations; Coifman & Fefferman 1974; Magyar, Stein & Wainger 2002; Fefferman & Stein 1972)
- *theorem, close match* — Proved results on discrete bounded mean oscillation on Z, Hardy-Littlewood maximal operators, good-lambda estimates, and Fefferman-Stein sharp inequalities in DiscreteBMO.Maximal (Centered, Uncentered, and Dyadic Discrete Maximal Operators on). (10 declarations; Coifman & Fefferman 1974; Magyar, Stein & Wainger 2002; Fefferman & Stein 1972)

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1230-8), *Modern Fourier Analysis*; [Coifman & Fefferman 1974](https://doi.org/10.4064/sm-51-3-241-250), *Weighted norm inequalities for maximal functions and singular integrals*; [Magyar, Stein & Wainger 2002](https://doi.org/10.2307/3062154), *Discrete Analogues in Harmonic Analysis: Spherical Averages*; [Fefferman & Stein 1972](https://doi.org/10.1007/bf02392215), *Hp spaces of several variables*


### Strong-Type `ℓ^p` Comparisons and Unconditional Bounds for Discrete Maximal Operators

`PaperLib.Analysis.DiscreteBMO.MaximalLp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DiscreteBMO/MaximalLp.lean) · 20 public theorems · 0 definitions · 449 lines

Strong-type `ℓ^p` comparisons between `M'`/`M` and `M_d` via Cavalieri's layer-cake formula, and unconditional weak-type `(1, 1)` and strong-type `ℓ^p` (`1 < p`) boundedness for centered, uncentered, and dyadic discrete maximal operators on `ℤ`.

**Main declarations**

- Strong-type `ℓ^p` comparisons: `MeasureTheory.tsum_rpow_discreteUncenteredMaximalENorm_le_dyadic`, `MeasureTheory.tsum_rpow_discreteCenteredPosMaximalENorm_le_dyadic`, `MeasureTheory.lp_norm_discreteCenteredPosMaximal_le_dyadic`, `MeasureTheory.lp_norm_discreteUncenteredMaximal_le_dyadic`.
- Unconditional weak-type `(1, 1)` and `ℓ^p` (`1 < p`) boundedness: `MeasureTheory.discreteCenteredPosMaximal_weak_one_one`, `MeasureTheory.discreteUncenteredMaximal_weak_one_one`, `MeasureTheory.discreteCenteredPosMaximal_lp_bound`, `MeasureTheory.discreteUncenteredMaximal_lp_bound`, `MeasureTheory.discreteDyadicMaximal_lp_bound`, `MeasureTheory.discreteDyadicMaximalPos_lp_bound`.

**Literature-linked results**

- *theorem, close match* — Proved results on discrete bounded mean oscillation on Z, Hardy-Littlewood maximal operators, good-lambda estimates, and Fefferman-Stein sharp inequalities in DiscreteBMO.MaximalLp (Strong-Type ^p Comparisons and Unconditional Bounds for Discrete Maximal Operators). (15 declarations; Coifman & Fefferman 1974; Magyar, Stein & Wainger 2002; Fefferman & Stein 1972)
- *theorem, close match* — Proved results on discrete bounded mean oscillation on Z, Hardy-Littlewood maximal operators, good-lambda estimates, and Fefferman-Stein sharp inequalities in DiscreteBMO.MaximalLp (Strong-Type ^p Comparisons and Unconditional Bounds for Discrete Maximal Operators). (5 declarations; Coifman & Fefferman 1974; Magyar, Stein & Wainger 2002; Fefferman & Stein 1972)

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1230-8), *Modern Fourier Analysis*; [Coifman & Fefferman 1974](https://doi.org/10.4064/sm-51-3-241-250), *Weighted norm inequalities for maximal functions and singular integrals*; [Magyar, Stein & Wainger 2002](https://doi.org/10.2307/3062154), *Discrete Analogues in Harmonic Analysis: Spherical Averages*; [Fefferman & Stein 1972](https://doi.org/10.1007/bf02392215), *Hp spaces of several variables*


### Dyadic Level Sets, Sharp Weak-Type `(1, 1)`, and `3 I_j` Distribution Bounds

`PaperLib.Analysis.DiscreteBMO.MaximalWeak` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DiscreteBMO/MaximalWeak.lean) · 18 public theorems · 0 definitions · 478 lines

Calderón–Zygmund level-set decompositions of `{m | ENNReal.ofReal t < M_d a(m)}`, sharp weak-type `(1, 1)` bounds with constant `1` for the dyadic discrete maximal operators `M_d^{(1)}` and `M_d^{(0)}` (with sharpness counterexamples), and `3 I_j` distribution comparisons between `M'`/`M` and `M_d`.

**Main declarations**

- Calderón–Zygmund level sets and sharp weak-type `(1, 1)` bounds: `MeasureTheory.setOf_lt_discreteDyadicMaximalPosENorm_eq_biUnion`, `MeasureTheory.setOf_lt_discreteDyadicMaximalENorm_eq_biUnion`, `MeasureTheory.discreteDyadicMaximalPos_weak_one_one`, `MeasureTheory.discreteDyadicMaximal_weak_one_one`, `MeasureTheory.discreteDyadicMaximal_weak_one_one_sharp`, `MeasureTheory.discreteDyadicMaximalPos_weak_one_one_sharp`.
- Distribution comparisons via `3 I_j` coverings: `MeasureTheory.encard_lt_discreteUncenteredMaximalENorm_le`, `MeasureTheory.count_lt_discreteUncenteredMaximalENorm_le`, `MeasureTheory.encard_lt_discreteCenteredPosMaximalENorm_le`, `MeasureTheory.count_lt_discreteCenteredPosMaximalENorm_le`, `MeasureTheory.finite_lt_discreteUncenteredMaximalENorm`, `MeasureTheory.finite_lt_discreteCenteredPosMaximalENorm`.

**Literature-linked results**

- *theorem, close match* — Proved results on discrete bounded mean oscillation on Z, Hardy-Littlewood maximal operators, good-lambda estimates, and Fefferman-Stein sharp inequalities in DiscreteBMO.MaximalWeak (Dyadic Level Sets, Sharp Weak-Type (1, 1), and 3 I_j Distribution Bounds). (15 declarations; Coifman & Fefferman 1974; Magyar, Stein & Wainger 2002; Fefferman & Stein 1972)
- *theorem, close match* — Proved results on discrete bounded mean oscillation on Z, Hardy-Littlewood maximal operators, good-lambda estimates, and Fefferman-Stein sharp inequalities in DiscreteBMO.MaximalWeak (Dyadic Level Sets, Sharp Weak-Type (1, 1), and 3 I_j Distribution Bounds). (3 declarations; Coifman & Fefferman 1974; Magyar, Stein & Wainger 2002; Fefferman & Stein 1972)

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1230-8), *Modern Fourier Analysis*; [Coifman & Fefferman 1974](https://doi.org/10.4064/sm-51-3-241-250), *Weighted norm inequalities for maximal functions and singular integrals*; [Magyar, Stein & Wainger 2002](https://doi.org/10.2307/3062154), *Discrete Analogues in Harmonic Analysis: Spherical Averages*; [Fefferman & Stein 1972](https://doi.org/10.1007/bf02392215), *Hp spaces of several variables*


### Discrete Mean Oscillation and Sharp Maximal Operator on `ℤ`

`PaperLib.Analysis.DiscreteBMO.Oscillation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DiscreteBMO/Oscillation.lean) · 53 public theorems · 4 definitions · 494 lines

Flags: 2 formalization caveats

Discrete interval averages `discreteIntervalAvg`, discrete mean oscillation `discreteMeanOsc` on finite subsets of `ℤ`, and the discrete sharp maximal operator `M^#` over nonempty discrete intervals, including algebraic, order, and `|a|` comparison APIs.

**Main declarations**

- `MeasureTheory.discreteIntervalAvg`: discrete interval average `|J|⁻¹ ∑_{k ∈ J} a(k)` (defaulting to `0` on the empty finset), with evaluation, linearity, and absolute-value bounds.
- `MeasureTheory.discreteMeanOsc`: discrete mean oscillation `|J|⁻¹ ∑_{k ∈ J} |a(k) - a_J|`, with nonnegativity, constant invariance, homogeneity, subadditivity, `|a|` comparison (`MeasureTheory.discreteMeanOsc_abs_le_two_mul`), and infimum comparison (`MeasureTheory.discreteMeanOsc_le_two_mul_inf`).
- `MeasureTheory.discreteSharpMaximalENorm`, `MeasureTheory.discreteSharpMaximal`: the `ℝ≥0∞`-valued and real-valued discrete sharp maximal operators `M^# a(m) = sup_{m ∈ J} osc_J(a)` over discrete intervals containing `m`, with supremum interface, constant invariance, homogeneity, subadditivity, and `|a|` comparisons (`MeasureTheory.discreteSharpMaximalENorm_abs_le_two_mul`, `MeasureTheory.discreteSharpMaximalENorm_abs_eq_of_nonneg`).

**Literature-linked results**

- *theorem, close match* — Proved results on discrete bounded mean oscillation on Z, Hardy-Littlewood maximal operators, good-lambda estimates, and Fefferman-Stein sharp inequalities in DiscreteBMO.Oscillation (Discrete Mean Oscillation and Sharp Maximal Operator on). (15 declarations; Fefferman & Stein 1972; John & Nirenberg 1961; Coifman & Fefferman 1974)
- *theorem, close match* — Proved results on discrete bounded mean oscillation on Z, Hardy-Littlewood maximal operators, good-lambda estimates, and Fefferman-Stein sharp inequalities in DiscreteBMO.Oscillation (Discrete Mean Oscillation and Sharp Maximal Operator on). (15 declarations; Fefferman & Stein 1972; John & Nirenberg 1961; Coifman & Fefferman 1974)
- *theorem, close match* — Proved results on discrete bounded mean oscillation on Z, Hardy-Littlewood maximal operators, good-lambda estimates, and Fefferman-Stein sharp inequalities in DiscreteBMO.Oscillation (Discrete Mean Oscillation and Sharp Maximal Operator on). (15 declarations; Fefferman & Stein 1972; John & Nirenberg 1961; Coifman & Fefferman 1974)
- *theorem, close match* — Proved results on discrete bounded mean oscillation on Z, Hardy-Littlewood maximal operators, good-lambda estimates, and Fefferman-Stein sharp inequalities in DiscreteBMO.Oscillation (Discrete Mean Oscillation and Sharp Maximal Operator on). (8 declarations; Fefferman & Stein 1972; John & Nirenberg 1961; Coifman & Fefferman 1974)

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1230-8), *Modern Fourier Analysis*; [Fefferman & Stein 1972](https://doi.org/10.1007/bf02392215), *Hp spaces of several variables*; [John & Nirenberg 1961](https://doi.org/10.1002/cpa.3160140317), *On functions of bounded mean oscillation*; [Coifman & Fefferman 1974](https://doi.org/10.4064/sm-51-3-241-250), *Weighted norm inequalities for maximal functions and singular integrals*


