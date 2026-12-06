# Discrete Harmonic

Area `PaperLib.Analysis.DiscreteHarmonic` of DeepMind's PaperLib: 12 modules, 497 public theorems, 83 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `FractionalBoundedness` | 5 | Weighted Weak and Strong Boundedness of Discrete Fractional Maximal Operators |
| `FractionalOperators` | 36 | Discrete Fractional Maximal Operators and Discrete Riesz Potentials on `ℤ` |
| `Maximal` | 38 | Discrete Hardy–Littlewood Maximal Operators on `ℤ^d` and `ℤ` |
| `Morrey` | 67 | Unweighted Discrete Morrey Spaces on `ℤ^d` and `ℤ` |
| `Muckenhoupt` | 86 | Discrete Muckenhoupt `A₁`, `Aₚ`, and `A_∞` Weight Classes |
| `PowerWeight` | 37 | Discrete Power Weights, Power-Sum Asymptotics, and Muckenhoupt Characterizations |
| `ReverseHolder` | 27 | Discrete Reverse Hölder Classes, Gehring Self-Improvement, and `Aₚ` Open-Endedness |
| `RieszBoundedness` | 2 | Weighted Strong-Type Boundedness of Discrete Riesz Potentials |
| `RieszGoodLambda` | 3 | Discrete Good-λ Inequalities and Local $\ell^q_v$ Domination for $I_\alpha$ |
| `SymmCube` | 128 | Discrete Symmetric Cubes, Dyadic Intervals, Weights, and Weighted `ℓ^p` Spaces |
| `TwoWeightMuckenhoupt` | 62 | Two-Weight Fractional Muckenhoupt Classes, Discrete Weak `ℓ^p`, and Discrete BMO on `ℤ` |
| `UniformReverseHolder` | 6 | Uniform Quantitative Discrete Reverse Hölder and `Aₚ(ℤ)` Open-Endedness |

### Weighted Weak and Strong Boundedness of Discrete Fractional Maximal Operators

`PaperLib.Analysis.DiscreteHarmonic.FractionalBoundedness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DiscreteHarmonic/FractionalBoundedness.lean) · 5 public theorems · 1 definitions · 1,208 lines

This module establishes the weighted norm inequalities for the discrete fractional maximal operator $M_\alpha$ on $\mathbb{Z}$:

1. **One-dimensional Besicovitch overlap-2 covering lemma** (`exists_besicovitch_overlap_two_int`): any finite family of symmetric integer intervals $\{S_{k, N_k}\}_{k \in E}$ admits a subcollection covering $E$ with pointwise multiplicity at most $2$.
2. **Weighted weak-type $(1, q)$ and $(p, q)$ boundedness of $M_\alpha$** (`discreteIntFractionalMaximal_weak_one_q`, `discreteIntFractionalMaximal_weak_pq`): for $0 < \alpha < 1$, $1 \le p < 1 / \alpha$, $1 / q = 1 / p - \alpha$, and $\omega \in \mathcal{A}(p, q)$, $M_\alpha$ maps $\ell^p_{\omega^p}(\mathbb{Z})$ into $\ell^{q, \mathrm{weak}}_{\omega^q}(\mathbb{Z})$.
3. **Weighted strong-type $(p, q)$ boundedness of $M_\alpha$** (`discreteIntFractionalMaximal_strong_pq`, `discreteIntFractionalMaximal_real_strong_pq`): for $0 < \alpha < 1$, $1 < p < 1 / \alpha$, $1 / q = 1 / p - \alpha$, and $\omega \in \mathcal{A}(p, q)$, $M_\alpha$ is bounded from $\ell^p_{\omega^p}(\mathbb{Z})$ to $\ell^q_{\omega^q}(\mathbb{Z})$ via off-diagonal Marcinkiewicz interpolation.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_besicovitch_overlap_two_int`, `discreteIntFractionalMaximal_weak_one_q`, `discreteIntFractionalMaximal_weak_pq`, `discreteIntFractionalMaximal_strong_pq`, `discreteIntFractionalMaximal_real_strong_pq`

**Literature-linked results**

- *theorem, exact match* — One-dimensional Besicovitch overlap-two covering lemma on ℤ and weighted weak-type and strong-type boundedness of the discrete fractional maximal operator under A(p, q) weights. (5 declarations; Muckenhoupt & Wheeden 1974; Besicovitch 1945; Hao, Li & Yang 2024)

**Sources**: [García-Cuerva & Rubio de Francia 1985](https://doi.org/10.1016/s0304-0208(08)x7154-3), *Weighted Norm Inequalities and Related Topics*; [Duoandikoetxea 2000](https://doi.org/10.1090/gsm/029), *Fourier Analysis*; [Muckenhoupt & Wheeden 1974](https://doi.org/10.1090/s0002-9947-1974-0340523-6), *Weighted norm inequalities for fractional integrals*; [Besicovitch 1945](https://doi.org/10.1017/s0305004100022453), *A general form of the covering principle and relative differentiation of additive functions*; [Hao, Li & Yang 2024](https://doi.org/10.1007/s43034-024-00357-6), *Estimates of discrete Riesz potentials on discrete weighted Lebesgue spaces*


### Discrete Fractional Maximal Operators and Discrete Riesz Potentials on `ℤ`

`PaperLib.Analysis.DiscreteHarmonic.FractionalOperators` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DiscreteHarmonic/FractionalOperators.lean) · 36 public theorems · 7 definitions · 1,321 lines

Definitions, algebraic properties, order-`0` specialization, central–noncentral comparability, power-sum and off-diagonal kernel smoothness estimates, and Hedberg–Welland dyadic splitting and geometric-mean domination for the discrete fractional maximal operators $M_\alpha$, $\overline{M}_\alpha$ and the discrete Riesz potential $I_\alpha$ on $\mathbb{Z}$.

**Main declarations**

- `MeasureTheory.discreteIntFractionalMaximalENorm`, `MeasureTheory.discreteIntFractionalMaximal`, `MeasureTheory.noncentralDiscreteIntFractionalMaximalENorm`, `MeasureTheory.noncentralDiscreteIntFractionalMaximal`, `MeasureTheory.discreteIntRieszPotential`: centered and noncentral discrete fractional maximal operators and discrete Riesz potential.
- `MeasureTheory.discreteIntFractionalMaximalENorm_zero_eq`, `MeasureTheory.discreteIntFractionalMaximal_zero_eq`, `MeasureTheory.discreteIntFractionalMaximalENorm_le_noncentral`, `MeasureTheory.discreteIntFractionalMaximal_le_noncentral`, `MeasureTheory.noncentralDiscreteIntFractionalMaximalENorm_le_two_rpow_mul`, `MeasureTheory.noncentralDiscreteIntFractionalMaximal_le_two_rpow_mul`, `MeasureTheory.discreteIntFractionalMaximal_comparable`: order-`0` identification and central–noncentral comparability $M_\alpha \le \overline{M}_\alpha \le 2^{1 - \alpha} M_\alpha$.
- `MeasureTheory.sum_Icc_rpow_sub_one_le`, `MeasureTheory.sum_Icc_rpow_sub_one_ge`, `MeasureTheory.sum_Ioc_inv_le_log`, `MeasureTheory.abs_rpow_sub_rpow_le_of_mem_symmInterval`, `MeasureTheory.abs_rpow_le_two_rpow_mul_center_of_not_mem`: power-sum bounds and off-diagonal Lipschitz smoothness for the discrete Riesz kernel $|k - i|^{\alpha - 1}$.
- `MeasureTheory.discreteIntRieszPotential_abs_le_dyadic_split`, `MeasureTheory.discreteIntRieszPotential_abs_le_geom_mean`, `MeasureTheory.discreteIntRieszPotential_abs_le_interp`: Hedberg–Welland dyadic splitting and pointwise geometric-mean / interpolation domination of $I_\alpha$ by $M_{\alpha_1}, M_{\alpha_2}$.

**Literature-linked results**

- *theorem, exact match* — Order-zero specialization, central-noncentral comparability, kernel smoothness estimates, and Hedberg-Welland dyadic splitting and geometric-mean domination on ℤ. (36 declarations; Muckenhoupt & Wheeden 1974; Welland 1975; Hedberg 1972; Hao, Li & Yang 2024)

**Sources**: [García-Cuerva & Rubio de Francia 1985](https://doi.org/10.1016/s0304-0208(08)x7154-3), *Weighted Norm Inequalities and Related Topics*; [Stein 1971](https://doi.org/10.1515/9781400883882), *Singular Integrals and Differentiability Properties of Functions*; [Muckenhoupt & Wheeden 1974](https://doi.org/10.1090/s0002-9947-1974-0340523-6), *Weighted norm inequalities for fractional integrals*; [Welland 1975](https://doi.org/10.1090/s0002-9939-1975-0369641-x), *Weighted norm inequalities for fractional integrals*; [Hedberg 1972](https://doi.org/10.1090/s0002-9939-1972-0312232-4), *On Certain Convolution Inequalities*; [Hao, Li & Yang 2024](https://doi.org/10.1007/s43034-024-00357-6), *Estimates of discrete Riesz potentials on discrete weighted Lebesgue spaces*


### Discrete Hardy–Littlewood Maximal Operators on `ℤ^d` and `ℤ`

`PaperLib.Analysis.DiscreteHarmonic.Maximal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DiscreteHarmonic/Maximal.lean) · 38 public theorems · 4 definitions · 829 lines

The centered discrete Hardy–Littlewood maximal operators on `ℤ^d` and `ℤ` over symmetric discrete cubes `S_{m,N} ⊂ ℤ^d` and symmetric discrete intervals `S_{m,N} ⊂ ℤ`, together with the finite discrete Vitali 3-covering lemma, the weak-type `(1, 1)` inequality, strong-type `(p, p)` boundedness on `ℓ^p(ℤ^d)` and `ℓ^p(ℤ)` via Marcinkiewicz interpolation, and Gunawan–Schwanke boundedness on unweighted discrete Morrey spaces `l^p_q(ℤ^d)` and `l^p_q(ℤ)` for `1 < p ≤ q`.

**Main declarations**

- `MeasureTheory.discreteCubeMaximalENorm`, `MeasureTheory.discreteCubeMaximal`: the `ℝ≥0∞`-valued and real-valued discrete Hardy–Littlewood maximal operators on `ℤ^d`, with nonnegativity, zero and constant evaluations, pointwise lower bounds (`MeasureTheory.abs_le_discreteCubeMaximal`), sublinearity (`MeasureTheory.discreteCubeMaximalENorm_add_le`), absolute homogeneity (`MeasureTheory.discreteCubeMaximalENorm_smul`), monotonicity in `|x|`, `ℓ^∞` bound (`MeasureTheory.discreteCubeMaximalENorm_le_of_bdd`), and Morrey finiteness (`MeasureTheory.discreteCubeMaximalENorm_lt_top_of_memMorrey`).
- `MeasureTheory.discreteMaximalENorm`, `MeasureTheory.discreteMaximal`: the 1D discrete Hardy–Littlewood maximal operators on `ℤ` and their exact `d = 1` cube identification (`MeasureTheory.discreteMaximalENorm_eq_cube`, `MeasureTheory.discreteMaximal_eq_cube`).
- `MeasureTheory.exists_discreteSymmCube_vitali`: the finite discrete Vitali 3-covering lemma for symmetric cubes in `ℤ^d`.
- `MeasureTheory.discreteCubeMaximal_weak_one_one`, `MeasureTheory.discreteMaximal_weak_one_one`: weak-type `(1, 1)` inequalities on `ℤ^d` and `ℤ` with constants `3^d` and `3`.
- `MeasureTheory.discreteCubeMaximal_lp_bound`, `MeasureTheory.discreteMaximal_lp_bound`: strong-type `(p, p)` boundedness on `ℓ^p(ℤ^d)` and `ℓ^p(ℤ)` for `1 < p`, proved via `TauCeti.lintegral_rpow_le_of_mul_meas_lt_le_of_le_eLpNormEssSup`.
- `MeasureTheory.discreteCubeMaximal_morrey_bound`, `MeasureTheory.discreteMaximal_morrey_bound`: Gunawan–Schwanke boundedness of the discrete Hardy–Littlewood maximal operator on `l^p_q(ℤ^d)` and `l^p_q(ℤ)` for `1 < p ≤ q`.

**Literature-linked results**

- *theorem, exact match* — Finite discrete Vitali three-covering lemma, weak-type (1, 1) inequality, strong-type (p, p) boundedness via Marcinkiewicz interpolation, and boundedness on unweighted discrete Morrey spaces. (38 declarations; Hardy & Littlewood 1930; Gunawan & Schwanke 2019; Zygmund 1989)

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Stein 1971](https://doi.org/10.1515/9781400883882), *Singular Integrals and Differentiability Properties of Functions*; [Hardy & Littlewood 1930](https://doi.org/10.1007/bf02547518), *A maximal theorem with function-theoretic applications*; [Gunawan & Schwanke 2019](https://doi.org/10.1007/s00009-018-1277-7), *The Hardy–Littlewood Maximal Operator on Discrete Morrey Spaces*; [Gunawan, Kikianty & Schwanke 2017](https://doi.org/10.1002/mana.201700054), *Discrete Morrey spaces and their inclusion properties*; [Zygmund 1989](https://doi.org/10.1007/978-94-009-1045-4_12), *On a theorem of Marcinkiewicz concerning interpolation of operations*


### Unweighted Discrete Morrey Spaces on `ℤ^d` and `ℤ`

`PaperLib.Analysis.DiscreteHarmonic.Morrey` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DiscreteHarmonic/Morrey.lean) · 67 public theorems · 7 definitions · 782 lines

Unweighted discrete Morrey spaces `l^p_q(ℤ^d)` and `l^p_q(ℤ)` in the Gunawan–Kikianty–Schwanke convention over symmetric discrete cubes `S_{m,N} ⊂ ℤ^d` and symmetric discrete intervals `S_{m,N} ⊂ ℤ`, including their extended norms, real norms, membership predicates, norm axioms, monotonicity in both exponents, `ℓ^p` diagonal identification, non-vacuity and non-tautology witnesses, and the Banach space structure on `DiscreteCubeMorreySpace d p q`.

**Main declarations**

- `MeasureTheory.discreteCubeMorreyENorm`, `MeasureTheory.discreteCubeMorreyNorm`, `MeasureTheory.MemDiscreteCubeMorrey`: the `ℝ≥0∞`-valued norm, real norm, and membership predicate for the `d`-dimensional discrete Morrey space `l^p_q(ℤ^d)`, together with pointwise bounds (`MeasureTheory.abs_le_discreteCubeMorreyNorm`), zero characterization, homogeneity, Minkowski triangle inequality (`MeasureTheory.discreteCubeMorreyENorm_add_le`), exponent monotonicity (`MeasureTheory.discreteCubeMorreyENorm_le_of_le_right`, `MeasureTheory.discreteCubeMorreyENorm_le_of_le_left`), diagonal `ℓ^p(ℤ^d)` identification (`MeasureTheory.discreteCubeMorreyENorm_diag_eq_tsum`), Kronecker delta norm (`MeasureTheory.discreteCubeMorreyENorm_single`), and the non-tautology witness `MeasureTheory.not_memDiscreteCubeMorrey_const_one`.
- `MeasureTheory.DiscreteCubeMorreySpace`: the bundled Banach space `l^p_q(ℤ^d)` equipped with `AddCommGroup`, `Module ℝ`, `NormedAddCommGroup`, `NormedSpace ℝ`, `CompleteSpace` (`MeasureTheory.instCompleteSpaceDiscreteCubeMorreySpace`), and `Nontrivial` witness (`MeasureTheory.instNontrivialDiscreteCubeMorreySpace`).
- `MeasureTheory.discreteMorreyENorm`, `MeasureTheory.discreteMorreyNorm`, `MeasureTheory.MemDiscreteMorrey`: the 1D unweighted discrete Morrey space `l^p_q(ℤ)`, the exact 1D-cube bridge (`MeasureTheory.discreteMorreyENorm_eq_cube`), diagonal identification with unweighted `discreteWeightedLpENorm` (`MeasureTheory.discreteMorreyENorm_diag_eq_weightedLp`), and witnesses.

**Literature-linked results**

- *theorem, exact match* — Norm axioms, monotonicity and inclusion properties in both exponents, ℓ^p diagonal identification, non-vacuity witnesses, and Banach-space completeness of discrete Morrey spaces. (67 declarations; Gunawan, Kikianty & Schwanke 2017; Gunawan & Schwanke 2019)

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Duoandikoetxea 2000](https://doi.org/10.1090/gsm/029), *Fourier Analysis*; [Gunawan, Kikianty & Schwanke 2017](https://doi.org/10.1002/mana.201700054), *Discrete Morrey spaces and their inclusion properties*; [Gunawan & Schwanke 2019](https://doi.org/10.1007/s00009-018-1277-7), *The Hardy–Littlewood Maximal Operator on Discrete Morrey Spaces*


### Discrete Muckenhoupt `A₁`, `Aₚ`, and `A_∞` Weight Classes

`PaperLib.Analysis.DiscreteHarmonic.Muckenhoupt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DiscreteHarmonic/Muckenhoupt.lean) · 86 public theorems · 19 definitions · 1,007 lines

Flags: 1 formalization caveat

Foundational theory of discrete Muckenhoupt weights on `ℤ` and `ℕ`: local pairing functionals, `ℝ≥0∞`-valued characteristics and real norms, classes `IsDiscreteA1`, `IsDiscreteAp`, `IsDiscreteAInfty` (and `ℕ` counterparts), `ℓ^∞` inverse characterization of `A₁`, weighted `ℓ^p` averaging characterization of `Aₚ`, monotonicity in `p`, conjugate duality, constant/exponential witnesses, and the step-weight bridge to continuous Muckenhoupt classes on `(0, ∞)`.

**Main declarations**

- `MeasureTheory.discreteA1Term`, `MeasureTheory.discreteApTerm`, `MeasureTheory.discreteA1Char`, `MeasureTheory.discreteApChar`, `MeasureTheory.discreteA1Norm`, `MeasureTheory.discreteApNorm`, `MeasureTheory.IsDiscreteA1`, `MeasureTheory.IsDiscreteAp`, `MeasureTheory.IsDiscreteAInfty`, and `ℕ` counterparts (`natDiscrete*`, `IsNatDiscrete*`).
- `MeasureTheory.isDiscreteA1_iff_max_inv`, `MeasureTheory.isDiscreteA1_iff_sup'_inv`, `MeasureTheory.avg_abs_le_apNorm_rpow_mul_weighted_avg`, `MeasureTheory.isDiscreteAp_iff_avg_le_weighted_lp`, `MeasureTheory.discreteApChar_le_of_le`, `MeasureTheory.IsDiscreteAp.mono`, `MeasureTheory.discreteApChar_dual`, `MeasureTheory.isDiscreteAp_dual_iff`, `MeasureTheory.discreteStepWeight`, `MeasureTheory.isMuckenhouptA1_discreteStepWeight_iff`, `MeasureTheory.isMuckenhouptAp_discreteStepWeight_iff`.

**Literature-linked results**

- *theorem, exact match* — Inverse ℓ^∞ characterization of discrete A_1, weighted averaging characterization of discrete A_p, monotonicity, conjugate duality, constant/exponential witnesses, and step-weight transference. (86 declarations; Muckenhoupt 1972; Coifman & Fefferman 1974)

**Sources**: [García-Cuerva & Rubio de Francia 1985](https://doi.org/10.1016/s0304-0208(08)x7154-3), *Weighted Norm Inequalities and Related Topics*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1230-8), *Modern Fourier Analysis*; [Duoandikoetxea 2000](https://doi.org/10.1090/gsm/029), *Fourier Analysis*; [Muckenhoupt 1972](https://doi.org/10.1090/s0002-9947-1972-0293384-6), *Weighted norm inequalities for the Hardy maximal function*; [Coifman & Fefferman 1974](https://doi.org/10.4064/sm-51-3-241-250), *Weighted norm inequalities for maximal functions and singular integrals*


### Discrete Power Weights, Power-Sum Asymptotics, and Muckenhoupt Characterizations

`PaperLib.Analysis.DiscreteHarmonic.PowerWeight` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DiscreteHarmonic/PowerWeight.lean) · 37 public theorems · 2 definitions · 845 lines

Foundational theory of discrete power weights `ω_β(k) = |k|^β` (`k ≠ 0`), `ω_β(0) = 1` on `ℤ` and their restrictions to `ℕ`, including algebraic and positivity API, sharp two-sided finite power-sum asymptotics on `Icc 1 N`, origin-centered symmetric intervals `S_{0, N}`, far-from-origin (Type II) symmetric intervals `S_{m, N}`, and general bounded discrete intervals, culminating in the complete characterizations of `ω_β ∈ A₁`, `ω_β ∈ Aₚ` (`1 < p`), and `ω_β ∈ A_∞` on `ℤ` and `ℕ`.

**Main declarations**

- `MeasureTheory.discretePowerWeight`, `MeasureTheory.natDiscretePowerWeight`: discrete power weights on `ℤ` and `ℕ`, with positivity, symmetry, scaling, and `rpow` algebraic API.
- `MeasureTheory.sum_Icc_rpow_le`, `MeasureTheory.le_sum_Icc_rpow`, `MeasureTheory.discreteWeightSum_powerWeight_symmZero`, `MeasureTheory.discreteWeightSum_powerWeight_symmZero_bounds`: sharp two-sided finite power-sum asymptotics on `Finset.Icc 1 N` and origin-centered intervals `S_{0, N}` for `-1 < β`.
- `MeasureTheory.abs_bounds_of_mem_discreteSymmInterval_typeII`, `MeasureTheory.discretePowerWeight_bounds_of_typeII`, `MeasureTheory.discreteWeightSum_powerWeight_typeII_bounds`: pointwise and weight-sum equivalence on Type II symmetric intervals (`m ≠ 0`, `2 * N ≤ m.natAbs`) for arbitrary `β : ℝ`.
- `MeasureTheory.natDiscreteWeightSum_powerWeight_Icc_avg_bounds`, `MeasureTheory.discreteWeightSum_powerWeight_Icc_avg_bounds`: uniform two-sided interval-average asymptotics on arbitrary bounded discrete intervals in `ℕ` and `ℤ` for `-1 < β`.
- `MeasureTheory.isDiscreteA1_discretePowerWeight_iff`, `MeasureTheory.isDiscreteAp_discretePowerWeight_iff`, `MeasureTheory.isDiscreteAInfty_discretePowerWeight_iff`, and `ℕ` counterparts (`isNatDiscreteA1_natDiscretePowerWeight_iff`, `isNatDiscreteAp_natDiscretePowerWeight_iff`, `isNatDiscreteAInfty_natDiscretePowerWeight_iff`): sharp Muckenhoupt characterizations of discrete power weights.

**Literature-linked results**

- *theorem, exact match* — Sharp two-sided finite power-sum asymptotics on origin-centered, far-from-origin, and general discrete intervals, yielding complete discrete A_1, A_p, and A_∞ classifications of power weights. (37 declarations; Muckenhoupt 1972; Coifman & Fefferman 1974)

**Sources**: [García-Cuerva & Rubio de Francia 1985](https://doi.org/10.1016/s0304-0208(08)x7154-3), *Weighted Norm Inequalities and Related Topics*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1230-8), *Modern Fourier Analysis*; [Muckenhoupt 1972](https://doi.org/10.1090/s0002-9947-1972-0293384-6), *Weighted norm inequalities for the Hardy maximal function*; [Coifman & Fefferman 1974](https://doi.org/10.4064/sm-51-3-241-250), *Weighted norm inequalities for maximal functions and singular integrals*


### Discrete Reverse Hölder Classes, Gehring Self-Improvement, and `Aₚ` Open-Endedness

`PaperLib.Analysis.DiscreteHarmonic.ReverseHolder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DiscreteHarmonic/ReverseHolder.lean) · 27 public theorems · 4 definitions · 903 lines

Foundational theory of the discrete Reverse Hölder weight classes `RH_r(ℤ)` (`1 < r < ∞`): local functionals, `ℝ≥0∞`-valued characteristics and real norms, basic API and constant / exponential witnesses, monotonicity in the exponent `r`, relative subset weight bounds, the discrete Gehring self-improvement theorem (`A_∞(ℤ) → ∃ r > 1, RH_r(ℤ)`) via a finite binary-tree Calderón–Zygmund stopping-time decomposition, and open-endedness of discrete Muckenhoupt classes (`Aₚ(ℤ) → ∃ ε > 0, A_{p - ε}(ℤ)` for `1 < p`).

**Main declarations**

- `MeasureTheory.discreteRHTerm`, `MeasureTheory.discreteRHChar`, `MeasureTheory.discreteRHNorm`, `MeasureTheory.IsDiscreteRH`: local Reverse Hölder functional, `ℝ≥0∞` characteristic, real norm, and class predicate `RH_r(ℤ)`, with complete `_def`/`_iff` API, constant witnesses (`MeasureTheory.isDiscreteRH_const`, `MeasureTheory.isDiscreteRH_const_one`), and exponential non-membership witness (`MeasureTheory.not_isDiscreteRH_two_zpow`).
- `MeasureTheory.discreteRHChar_le_of_le`, `MeasureTheory.discreteRHNorm_le_of_le`, `MeasureTheory.IsDiscreteRH.mono`: monotonicity `RH_s(ℤ) ⊆ RH_r(ℤ)` for `1 < r ≤ s`.
- `MeasureTheory.IsDiscreteRH.weightSum_div_le`: relative subset weight bound `ω(S) / ω(J) ≤ [ω]_{RH_r} (|S| / |J|)^{1 - 1/r}` for `S ⊆ J`.
- `MeasureTheory.IsDiscreteAInfty.exists_isDiscreteRH`: discrete Gehring self-improvement (`ω ∈ A_∞(ℤ) → ∃ r > 1, ω ∈ RH_r(ℤ)`).
- `MeasureTheory.IsDiscreteAp.exists_lt`: open-endedness of discrete Muckenhoupt classes (`1 < p → ω ∈ Aₚ(ℤ) → ∃ ε > 0, 1 < p - ε ∧ ω ∈ A_{p - ε}(ℤ)`).

**Literature-linked results**

- *theorem, exact match* — Monotonicity in the reverse Hölder exponent, relative subset weight bounds, discrete Gehring self-improvement via binary-tree Calderón-Zygmund stopping times, and open-endedness of discrete A_p. (27 declarations; Gehring 1973; Coifman & Fefferman 1974; Calderón & Zygmund 1952)

**Sources**: [García-Cuerva & Rubio de Francia 1985](https://doi.org/10.1016/s0304-0208(08)x7154-3), *Weighted Norm Inequalities and Related Topics*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1230-8), *Modern Fourier Analysis*; [Stein 1993](https://doi.org/10.1515/9781400883929), *Harmonic Analysis (PMS-43)*; [Gehring 1973](https://doi.org/10.1007/bf02392268), *The Lp-integrability of the partial derivatives of A quasiconformal mapping*; [Coifman & Fefferman 1974](https://doi.org/10.4064/sm-51-3-241-250), *Weighted norm inequalities for maximal functions and singular integrals*; [Muckenhoupt 1972](https://doi.org/10.1090/s0002-9947-1972-0293384-6), *Weighted norm inequalities for the Hardy maximal function*; [Calderón & Zygmund 1952](https://doi.org/10.1007/bf02392130), *On the existence of certain singular integrals*


### Weighted Strong-Type Boundedness of Discrete Riesz Potentials

`PaperLib.Analysis.DiscreteHarmonic.RieszBoundedness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DiscreteHarmonic/RieszBoundedness.lean) · 2 public theorems · 0 definitions · 748 lines

This module establishes the weighted strong-type $(p, q)$ norm inequality for the discrete Riesz potential $I_\alpha$ on $\mathbb{Z}$ (`discreteIntRieszPotential_strong_pq` and `discreteIntRieszPotential_real_strong_pq`): for $0 < \alpha < 1$, $1 < p < 1 / \alpha$, $1 / q = 1 / p - \alpha$, and $\omega \in \mathcal{A}(p, q)(\mathbb{Z})$, $I_\alpha$ maps $\ell^p_{\omega^p}(\mathbb{Z})$ boundedly into $\ell^q_{\omega^q}(\mathbb{Z})$ via Hedberg--Welland geometric-mean domination and open-endedness of $\mathcal{A}(p, q)(\mathbb{Z})$.

**Public declarations** (extracted from source; the module docstring lists none)

`discreteIntRieszPotential_strong_pq`, `discreteIntRieszPotential_real_strong_pq`

**Literature-linked results**

- *theorem, exact match* — Weighted strong-type (p, q) boundedness of the discrete Riesz potential on ℤ for A(p, q) weights. (2 declarations; Muckenhoupt & Wheeden 1974; Welland 1975; Hao, Li & Yang 2024)

**Sources**: [García-Cuerva & Rubio de Francia 1985](https://doi.org/10.1016/s0304-0208(08)x7154-3), *Weighted Norm Inequalities and Related Topics*; [Duoandikoetxea 2000](https://doi.org/10.1090/gsm/029), *Fourier Analysis*; [Muckenhoupt & Wheeden 1974](https://doi.org/10.1090/s0002-9947-1974-0340523-6), *Weighted norm inequalities for fractional integrals*; [Welland 1975](https://doi.org/10.1090/s0002-9939-1975-0369641-x), *Weighted norm inequalities for fractional integrals*; [Hao, Li & Yang 2024](https://doi.org/10.1007/s43034-024-00357-6), *Estimates of discrete Riesz potentials on discrete weighted Lebesgue spaces*


### Discrete Good-λ Inequalities and Local $\ell^q_v$ Domination for $I_\alpha$

`PaperLib.Analysis.DiscreteHarmonic.RieszGoodLambda` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DiscreteHarmonic/RieszGoodLambda.lean) · 3 public theorems · 3 definitions · 1,466 lines

This module establishes the discrete good-$\lambda$ inequality comparing superlevel sets of the discrete Riesz potential $I_\alpha$ and the discrete fractional maximal operator $M_\alpha$ under Muckenhoupt $\mathcal{A}_\infty(\mathbb{Z})$ weights, together with its two primary consequences:

1. **Symmetric-interval good-$\lambda$ inequality** (`discreteIntRieszPotential_good_lambda_symmInterval`): for $0 < \alpha < 1$, $q \in \mathbb{R}$, $v \in \mathcal{A}_\infty(\mathbb{Z})$, $b \ge 6$, and any nonnegative sequence $x$ supported in $S_{m, N}$, there exists $c > 0$ depending only on $\alpha, q, v, b$ such that for all $a > 0$, $$v(\{k \in S_{m, N} : I_\alpha x(k) > a b\}) \le v(\{k \in S_{m, N} : M_\alpha x(k) > a c\}) + \frac{b^{-q}}{2} v(\{k \in S_{m, N} : I_\alpha x(k) > a\}).$$
2. **Local $\ell^q_v(S_{m, N})$ domination** (`sum_rpow_discreteIntRieszPotential_le_maximal`): for $0 < \alpha < 1$, $q > 0$, $v \in \mathcal{A}_\infty(\mathbb{Z})$, and any sequence $x$ supported in $S_{m, N}$, $$\sum_{k \in S_{m, N}} |I_\alpha x(k)|^q v(k) \le C \sum_{k \in S_{m, N}} (M_\alpha x(k))^q v(k).$$
3. **Global weak-type domination** (`discreteIntRieszPotential_weak_le_maximal`): for $0 < \alpha < 1$, $q > 0$, $v \in \mathcal{A}_\infty(\mathbb{Z})$, and any $x \in \ell^1(\mathbb{Z})$, $$\|I_\alpha x\|_{\ell^{q, \mathrm{weak}}_v(\mathbb{Z})} \le C \|M_\alpha x\|_{\ell^{q, \mathrm{weak}}_v(\mathbb{Z})}.$$

**Public declarations** (extracted from source; the module docstring lists none)

`discreteIntRieszPotential_good_lambda_symmInterval`, `sum_rpow_discreteIntRieszPotential_le_maximal`, `discreteIntRieszPotential_weak_le_maximal`

**Literature-linked results**

- *theorem, exact match* — Discrete good-λ inequality on symmetric intervals and local weighted ℓ^q domination of the discrete Riesz potential by the discrete fractional maximal operator under A_∞(ℤ) weights. (3 declarations; Muckenhoupt & Wheeden 1974; Coifman & Fefferman 1974; Hao, Li & Yang 2024)

**Sources**: [García-Cuerva & Rubio de Francia 1985](https://doi.org/10.1016/s0304-0208(08)x7154-3), *Weighted Norm Inequalities and Related Topics*; [Stein 1993](https://doi.org/10.1515/9781400883929), *Harmonic Analysis (PMS-43)*; [Muckenhoupt & Wheeden 1974](https://doi.org/10.1090/s0002-9947-1974-0340523-6), *Weighted norm inequalities for fractional integrals*; [Coifman & Fefferman 1974](https://doi.org/10.4064/sm-51-3-241-250), *Weighted norm inequalities for maximal functions and singular integrals*; [Hao, Li & Yang 2024](https://doi.org/10.1007/s43034-024-00357-6), *Estimates of discrete Riesz potentials on discrete weighted Lebesgue spaces*


### Discrete Symmetric Cubes, Dyadic Intervals, Weights, and Weighted `ℓ^p` Spaces

`PaperLib.Analysis.DiscreteHarmonic.SymmCube` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DiscreteHarmonic/SymmCube.lean) · 128 public theorems · 18 definitions · 925 lines

Foundational discrete harmonic analysis infrastructure on `ℤ` and `ℤ^d`, covering symmetric discrete intervals and cubes, canonical dyadic intervals and their one- and two-sided dilations, positive discrete weights with their associated weighted counting measures, discrete weighted `ℓ^p_ω(ℤ)` spaces, finite weighted Hölder inequalities, and the discrete weighted layer-cake formula.

**Main declarations**

- `MeasureTheory.discreteSymmInterval`, `MeasureTheory.discreteSymmCube`: symmetric discrete intervals `S_{m,N} = [m - N, m + N] ∩ ℤ` and `d`-dimensional cubes `S_{m,N} ⊂ ℤ^d`, with cardinality, monotonicity, doubling containment, dilation ratio bounds, and 1D equivalence.
- `MeasureTheory.discreteDyadicInterval`, `MeasureTheory.discreteDyadicIndex`, `MeasureTheory.discreteDyadicParentIndex`: canonical discrete dyadic intervals `I_{N,j} = {(j - 1) 2^N + 1, ..., j 2^N}` with index characterization, child decomposition, parent inclusion, and nested-or-disjoint dyadic grid property.
- `MeasureTheory.discreteDyadicLeftDilate`, `MeasureTheory.discreteDyadicRightDilate`, `MeasureTheory.discreteDyadicSymmDilate`: one-sided and symmetric integer dilations of dyadic intervals, with inclusions, cardinalities, and parent identification.
- `MeasureTheory.IsDiscreteInterval`, `MeasureTheory.IsNatDiscreteInterval`: finite nonempty discrete interval predicates on `ℤ` and `ℕ`, with non-vacuity and non-tautology witnesses.
- `MeasureTheory.IsDiscreteWeight`, `MeasureTheory.IsNatDiscreteWeight`, `MeasureTheory.discreteWeightSum`, `MeasureTheory.natDiscreteWeightSum`, `MeasureTheory.discreteWeightMeasure`: strictly positive discrete weights, finite weight sums, and the canonical `σ`-finite weighted counting measure on `ℤ`.
- `MeasureTheory.discreteWeightedLpENorm`, `MeasureTheory.discreteWeightedLpNorm`, `MeasureTheory.MemDiscreteWeightedLp`: discrete weighted `ℓ^p_ω(ℤ)` extended norm, real norm, membership predicate, scaling, Lebesgue-integral identification, finite-sum bounds, finite weighted Hölder inequalities (`MeasureTheory.sum_abs_mul_weight_le_rpow_mul_weightSum`, `MeasureTheory.sum_abs_le_rpow_mul_inv_weight`), and the discrete weighted layer-cake identities (`MeasureTheory.tsum_rpow_mul_weight_eq_lintegral`, `MeasureTheory.discreteWeightedLpENorm_rpow_eq_lintegral_distribution`).

**Literature-linked results**

- *theorem, close match* — Cardinality, inclusion, and dilation bounds for symmetric cubes and dyadic intervals, finite weighted Hölder inequalities, and the discrete weighted layer-cake identity. (128 declarations; Muckenhoupt 1972; Gunawan, Kikianty & Schwanke 2017; Hao, Li & Yang 2024)

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [García-Cuerva & Rubio de Francia 1985](https://doi.org/10.1016/s0304-0208(08)x7154-3), *Weighted Norm Inequalities and Related Topics*; [Muckenhoupt 1972](https://doi.org/10.1090/s0002-9947-1972-0293384-6), *Weighted norm inequalities for the Hardy maximal function*; [Gunawan, Kikianty & Schwanke 2017](https://doi.org/10.1002/mana.201700054), *Discrete Morrey spaces and their inclusion properties*; [Hao, Li & Yang 2024](https://doi.org/10.1007/s43034-024-00357-6), *Estimates of discrete Riesz potentials on discrete weighted Lebesgue spaces*


### Two-Weight Fractional Muckenhoupt Classes, Discrete Weak `ℓ^p`, and Discrete BMO on `ℤ`

`PaperLib.Analysis.DiscreteHarmonic.TwoWeightMuckenhoupt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DiscreteHarmonic/TwoWeightMuckenhoupt.lean) · 62 public theorems · 18 definitions · 1,474 lines

Foundational theory of discrete fractional Muckenhoupt weight classes $\mathcal{A}(p, q)(\mathbb{Z})$ ($1 < p, q < \infty$) together with the endpoint classes $\mathcal{A}(1, q)(\mathbb{Z})$ ($1 < q < \infty$) and $\mathcal{A}(p, \infty)(\mathbb{Z})$ ($1 < p < \infty$), discrete weighted weak Lebesgue spaces $\ell^{p, \mathrm{weak}}_\omega(\mathbb{Z})$, and discrete bounded mean oscillation $\mathrm{BMO}(\mathbb{Z})$.

**Main declarations**

- `MeasureTheory.discreteApqTerm`, `MeasureTheory.discreteApqChar`, `MeasureTheory.discreteApqNorm`, `MeasureTheory.IsDiscreteApq`: two-weight discrete Muckenhoupt class $\mathcal{A}(p, q)(\mathbb{Z})$ for $1 < p, q < \infty$.
- `MeasureTheory.discreteA1qTerm`, `MeasureTheory.discreteA1qChar`, `MeasureTheory.discreteA1qNorm`, `MeasureTheory.IsDiscreteA1q`: lower endpoint class $\mathcal{A}(1, q)(\mathbb{Z})$ for $1 < q < \infty$.
- `MeasureTheory.discreteApInftyTerm`, `MeasureTheory.discreteApInftyChar`, `MeasureTheory.discreteApInftyNorm`, `MeasureTheory.IsDiscreteApInfty`: upper endpoint class $\mathcal{A}(p, \infty)(\mathbb{Z})$ for $1 < p < \infty$.
- `MeasureTheory.isDiscreteA1_iff_symmInterval`, `MeasureTheory.isDiscreteAp_iff_symmInterval`, `MeasureTheory.isDiscreteApq_iff_symmInterval`, `MeasureTheory.isDiscreteA1q_iff_symmInterval`, `MeasureTheory.isDiscreteApInfty_iff_symmInterval`: equivalence between arbitrary finite discrete intervals and symmetric discrete intervals $S_{m, N}$.
- `MeasureTheory.isDiscreteApq_iff_rpow_right`, `MeasureTheory.isDiscreteApq_iff_rpow_left`, `MeasureTheory.isDiscreteA1q_iff_rpow`, `MeasureTheory.isDiscreteApInfty_iff_rpow`: power-weight identifications with single-weight discrete Muckenhoupt classes $\mathcal{A}_r(\mathbb{Z})$ and $\mathcal{A}_1(\mathbb{Z})$.
- `MeasureTheory.IsDiscreteApq.exists_open_neighbors`, `MeasureTheory.IsDiscreteA1q.exists_interp_apq`, `MeasureTheory.IsDiscreteApInfty.exists_interp_apq`: reverse-Hölder open-endedness and interpolation stability along $1/q = 1/p - \alpha$.
- `MeasureTheory.discreteWeakLpENorm`, `MeasureTheory.discreteWeakLpNorm`, `MeasureTheory.MemDiscreteWeakLp`, `MeasureTheory.discreteSymmBMOENorm`, `MeasureTheory.discreteSymmBMONorm`, `MeasureTheory.MemDiscreteSymmBMO`: discrete weighted weak Lebesgue and discrete BMO seminorms and spaces.

**Literature-linked results**

- *theorem, exact match* — Structural inclusions, duality, power-weight relations to single-weight A_r classes, weak-type Chebyshev/layer-cake bounds, and basic discrete BMO estimates. (62 declarations; Muckenhoupt & Wheeden 1974; John & Nirenberg 1961; Hao, Li & Yang 2024)

**Sources**: [García-Cuerva & Rubio de Francia 1985](https://doi.org/10.1016/s0304-0208(08)x7154-3), *Weighted Norm Inequalities and Related Topics*; [Duoandikoetxea 2000](https://doi.org/10.1090/gsm/029), *Fourier Analysis*; [Stein 1993](https://doi.org/10.1515/9781400883929), *Harmonic Analysis (PMS-43)*; [Muckenhoupt & Wheeden 1974](https://doi.org/10.1090/s0002-9947-1974-0340523-6), *Weighted norm inequalities for fractional integrals*; [John & Nirenberg 1961](https://doi.org/10.1002/cpa.3160140317), *On functions of bounded mean oscillation*; [Hao, Li & Yang 2024](https://doi.org/10.1007/s43034-024-00357-6), *Estimates of discrete Riesz potentials on discrete weighted Lebesgue spaces*


### Uniform Quantitative Discrete Reverse Hölder and `Aₚ(ℤ)` Open-Endedness

`PaperLib.Analysis.DiscreteHarmonic.UniformReverseHolder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DiscreteHarmonic/UniformReverseHolder.lean) · 6 public theorems · 0 definitions · 696 lines

Uniform quantitative versions of the discrete Gehring self-improvement theorem and the open-endedness of discrete Muckenhoupt weight classes `Aₚ(ℤ)` (`1 < p < ∞`), showing that both the Reverse Hölder exponent `r > 1`, the `RH_r(ℤ)` bound `R ≥ 1`, the exponent improvement `ε > 0`, and the `A_{p - ε}(ℤ)` bound `K₀ ≥ 1` depend solely on `(p, K)` whenever `[ω]_{Aₚ(ℤ)} ≤ K`. All results are proved under standard Lean axioms.

**Main declarations**

- `MeasureTheory.exists_isDiscreteRH_of_discreteApChar_le`: uniform discrete Gehring theorem — for every `p > 1` and `K ≥ 1`, there exist `r > 1` and `R ≥ 1` depending only on `p` and `K` such that every strictly positive weight `ω : ℤ → ℝ` with `discreteApChar p ω ≤ ENNReal.ofReal K` satisfies `IsDiscreteRH r ω` and `discreteRHChar r ω ≤ ENNReal.ofReal R`.
- `MeasureTheory.discreteRHNorm_le_of_discreteApChar_le`: real `discreteRHNorm r ω ≤ R` corollary of `exists_isDiscreteRH_of_discreteApChar_le`.
- `MeasureTheory.exists_isDiscreteAp_lt_of_discreteApChar_le`: uniform open-endedness of `Aₚ(ℤ)` — for every `p > 1` and `K ≥ 1`, there exist `ε > 0` with `1 < p - ε` and `K₀ ≥ 1` depending only on `p` and `K` such that every strictly positive weight `ω : ℤ → ℝ` with `discreteApChar p ω ≤ ENNReal.ofReal K` satisfies `IsDiscreteAp (p - ε) ω` and `discreteApChar (p - ε) ω ≤ ENNReal.ofReal K₀`.
- `MeasureTheory.discreteApNorm_sub_le_of_discreteApChar_le`: real `discreteApNorm (p - ε) ω ≤ K₀` corollary of `exists_isDiscreteAp_lt_of_discreteApChar_le`.
- `MeasureTheory.exists_isDiscreteRH_and_isDiscreteAp_lt_const_one`, `MeasureTheory.not_exists_isDiscreteAp_lt_at_one`: non-vacuity witness on the constant-`1` weight and endpoint sharpness at `p = 1` (`1 < p` is essential for open-endedness).

**Literature-linked results**

- *theorem, close match* — Uniform quantitative discrete Gehring reverse Hölder self-improvement and A_p(ℤ) open-endedness with exponent and characteristic bounds depending only on (p, [ω]_{A_p}). (6 declarations; Gehring 1973; Coifman & Fefferman 1974; Saker, Rabie, AlNemer & Zakarya 2020; Saker, O’Regan & Agarwal 2021)

**Sources**: [García-Cuerva & Rubio de Francia 1985](https://doi.org/10.1016/s0304-0208(08)x7154-3), *Weighted Norm Inequalities and Related Topics*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1230-8), *Modern Fourier Analysis*; [Gehring 1973](https://doi.org/10.1007/bf02392268), *The Lp-integrability of the partial derivatives of A quasiconformal mapping*; [Coifman & Fefferman 1974](https://doi.org/10.4064/sm-51-3-241-250), *Weighted norm inequalities for maximal functions and singular integrals*; [Saker, Rabie, AlNemer & Zakarya 2020](https://doi.org/10.1186/s13660-020-02497-4), *On structure of discrete Muckenhoupt and discrete Gehring classes*; [Saker, O’Regan & Agarwal 2021](https://doi.org/10.1515/anly-2020-0052), *Self-improving properties of discrete Muckenhoupt weights*


