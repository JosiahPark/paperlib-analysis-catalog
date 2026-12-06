# Square-Root Regularity

Area `PaperLib.Analysis.SqrtRegularity` of DeepMind's PaperLib: 1 modules, 7 public theorems, 0 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `SqrtRegularity` | 7 | Square-Root Regularity for Absolutely Continuous Functions |

### Square-Root Regularity for Absolutely Continuous Functions

`PaperLib.Analysis.SqrtRegularity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SqrtRegularity.lean) · 7 public theorems · 0 definitions · 577 lines

This module proves that if `K : ℝ → ℝ` is nonnegative and absolutely continuous on `[a, b]` (`a ≤ b`) and satisfies the one-sided differential inequality `deriv K t ≤ 2 * Real.sqrt (K t) * g t` almost everywhere on `[a, b]` for an interval-integrable function `g` that is almost everywhere nonnegative on the zero locus `{t | K t = 0}`, then `t ↦ Real.sqrt (K t)` is itself absolutely continuous on `[a, b]` with `deriv (fun t ↦ Real.sqrt (K t)) t ≤ g t` almost everywhere on `[a, b]`, even when `K` vanishes on subsets of `[a, b]` or `g < 0` on `{t | 0 < K t}`.

**Main declarations**

- `AbsolutelyContinuousOnInterval.sqrt_of_ae_deriv_le_of_eq_zero` / `sqrt_of_ae_deriv_le`: absolute continuity and a.e. derivative bound for `t ↦ Real.sqrt (K t)` on `[a, b]`.
- `AbsolutelyContinuousOnInterval.sqrt_div_of_ae_deriv_le_of_eq_zero` / `sqrt_div_of_ae_deriv_le`: scaled version for `t ↦ Real.sqrt (2 * K t / m)` under `deriv K t ≤ Real.sqrt (2 * m * K t) * g t`.
- `AbsolutelyContinuousOnInterval.half_mul_sq_of_ae_deriv_le`: quadratic-energy converse for nonnegative absolutely continuous velocities.
- `AbsolutelyContinuousOnInterval.sqrt_sq_sub_one_witness`: zero-touching corner witness `K t = (t - 1) ^ 2` on `[0, 2]`.
- `AbsolutelyContinuousOnInterval.sqrt_deriv_le_sharpness_neg_bound`: sharpness counterexample showing `K t = 0 → 0 ≤ g t` cannot be dropped.

**Literature-linked results**

- *theorem, close match* — Formalized theorems in SqrtRegularity. (7 declarations; Dieudonné 1970)

**Sources**: [Ziemer 1989](https://doi.org/10.1007/978-1-4612-1015-3), *Weakly Differentiable Functions*; [Dieudonné 1970](https://doi.org/10.1007/bf02795491), *Sur un théorème de Glaeser*


