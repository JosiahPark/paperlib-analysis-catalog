# Degenerate Exponential

Area `PaperLib.Analysis.DegenerateExponential` of DeepMind's PaperLib: 1 modules, 29 public theorems, 2 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `DegenerateExponential` | 29 | Carlitz Degenerate Exponential and Degenerate Falling Factorials |

### Carlitz Degenerate Exponential and Degenerate Falling Factorials

`PaperLib.Analysis.DegenerateExponential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DegenerateExponential.lean) · 29 public theorems · 2 definitions · 461 lines

Flags: 1 formalization caveat

Algebraic and real-analytic theory of Carlitz's degenerate falling factorials $(x)_{n, \lambda} = \prod_{k=0}^{n-1} (x - k\lambda)$ and the real degenerate exponential function $e_\lambda(u) = (1 + \lambda u)^{1 / \lambda}$, formalized under standard Lean axioms:

1. **Degenerate falling factorials (`degFallingFactorial`)**: definition over arbitrary rings, commutative finite-product formula (`degFallingFactorial_def`), base evaluations and right/left successor recurrences, classical ($\lambda = 0$) and descending Pochhammer ($\lambda = 1$) specializations, field scaling `degFallingFactorial_eq_pow_mul_descPochhammer`, and positivity `degFallingFactorial_one_pos`.
2. **Real degenerate exponential (`Real.expDeg`)**: definition, origin evaluation `Real.expDeg_zero`, strict positivity `Real.expDeg_pos`, unit evaluation `Real.expDeg_one`, and convex-segment domain positivity `Real.one_add_mul_pos_of_mem_Ioi` on $(-1/\lambda, \infty)$ for $\lambda > 0$.
3. **Smoothness and iterated derivatives**: $C^\infty$ regularity (`Real.contDiffOn_one_add_mul_rpow`, `Real.contDiffOn_expDeg`) and closed-form $k$-th derivatives (`Real.iteratedDeriv_one_add_mul_rpow`, `Real.iteratedDeriv_one_add_mul_div_rpow`, `Real.iteratedDeriv_expDeg`, `Real.iteratedDeriv_expDeg_zero`).
4. **Generalized binomial series expansion**: `HasSum` and `tsum` expansions on $\{|\lambda u| < 1\}$ (`Real.hasSum_degFallingFactorial_mul_pow_div_factorial`, `Real.tsum_degFallingFactorial_mul_pow_div_factorial`, `Real.hasSum_expDeg`, `Real.tsum_expDeg`).
5. **Uniform compact domination and classical limit**: explicit two-sided and power bounds on $[a, b] \times [0, 1]$ (`Real.exists_abs_one_add_mul_rpow_le`) and the classical limit $\lim_{\lambda \to 0^+} e_\lambda(u) = e^u$ (`Real.tendsto_expDeg_nhdsGT_zero`).
6. **Non-vacuity and sharpness witnesses**: `Real.expDeg_half_two`, `degFallingFactorial_one_three_half`, and `Real.not_summable_degFallingFactorial_boundary`.

**Main declarations**

- `degFallingFactorial`, `degFallingFactorial_def`, `degFallingFactorial_zero`, `degFallingFactorial_one`, `degFallingFactorial_succ_right`, `degFallingFactorial_succ_left`, `degFallingFactorial_zero_right`, `degFallingFactorial_one_right`, `degFallingFactorial_eq_pow_mul_descPochhammer`, `degFallingFactorial_one_pos`.
- `Real.expDeg`, `Real.expDeg_def`, `Real.expDeg_zero`, `Real.expDeg_pos`, `Real.expDeg_one`, `Real.one_add_mul_pos_of_mem_Ioi`, `Real.contDiffOn_one_add_mul_rpow`, `Real.contDiffOn_expDeg`, `Real.iteratedDeriv_one_add_mul_rpow`, `Real.iteratedDeriv_one_add_mul_div_rpow`, `Real.iteratedDeriv_expDeg`, `Real.iteratedDeriv_expDeg_zero`.
- `Real.hasSum_degFallingFactorial_mul_pow_div_factorial`, `Real.tsum_degFallingFactorial_mul_pow_div_factorial`, `Real.hasSum_expDeg`, `Real.tsum_expDeg`.
- `Real.exists_abs_one_add_mul_rpow_le`, `Real.tendsto_expDeg_nhdsGT_zero`.
- `Real.expDeg_half_two`, `degFallingFactorial_one_three_half`, `Real.not_summable_degFallingFactorial_boundary`.

**Literature-linked results**

- *theorem, close match* — Formalized theorems in DegenerateExponential. (25 declarations; Carlitz 1956; Young 2007)
- *theorem, close match* — Formalized theorems in DegenerateExponential. (4 declarations; Carlitz 1956; Young 2007)

**Sources**: [Lieb & Loss 2001](https://doi.org/10.1090/gsm/014), *Analysis*; [Carlitz 1956](https://doi.org/10.1007/bf01900520), *A degenerate Staudt-Clausen theorem*; [Young 2007](https://doi.org/10.1016/j.jnt.2007.02.007), *Degenerate Bernoulli polynomials, generalized factorial sums, and their applications*


