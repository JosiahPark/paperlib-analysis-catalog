# Z Transform

Area `PaperLib.Analysis.ZTransform` of DeepMind's PaperLib: 3 modules, 221 public theorems, 14 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 71 | One-Dimensional Bilateral Z-Transforms, Finite Stencils, and Unit-Disk Stability |
| `BasicExt` | 49 | Unilateral $\mathcal{Z}$-Transform and Exponentially Bounded Sequences |
| `Separable` | 101 | Two-Dimensional Separable Bilateral Z-Transforms and Bicircle Stability |

### One-Dimensional Bilateral Z-Transforms, Finite Stencils, and Unit-Disk Stability

`PaperLib.Analysis.ZTransform.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ZTransform/Basic.lean) · 71 public theorems · 4 definitions · 684 lines

Flags: 1 formalization caveat

This module develops the foundational theory of the one-dimensional bilateral Z-transform `Complex.zTransform1D X z = ∑' n : ℤ, X n * z ^ (-n)` for complex-valued sequences `X : ℤ → ℂ` at `z : ℂ`:

1. **Definition, summability predicate, and linearity**: `Complex.zTransform1D`, `Complex.zTransform1DSummable`, linearity under `0`, negation, addition, subtraction, scalar multiplication, finite sums, unit impulses `Pi.single`, and automatic summability for finitely supported sequences.
2. **Bilateral shifting and Laurent polynomial bridge**: invariance of `zTransform1DSummable` under integer shifts for `z ≠ 0`, exact shift laws `zTransform1D (fun n ↦ X (n + k)) z = z ^ k * zTransform1D X z` and `zTransform1D (fun n ↦ X (n - k)) z = z ^ (-k) * zTransform1D X z`, and identification with `LaurentPolynomial.eval₂` for coefficients of `p : LaurentPolynomial ℂ`.
3. **Finite-stencil difference operators and rational transfer functions**: `Complex.stencilApply1D c X n = ∑ k ∈ c.support, c k * X (n + k)`, the difference-equation Z-transform convolution theorem, and the 1D difference-equation rational transfer theorem.
4. **Causal geometric modes and unit-disk stability**: `Complex.causalGeom1D a n = if 0 ≤ n then a ^ n.toNat else 0`, sharp region of convergence `‖a‖ < ‖z‖` on `ℂ \ {0}` with closed form `z / (z - a)`, asymptotic decay for `‖a‖ < 1`, sustained unit-modulus `±1` oscillation and non-summability on `0 < ‖z‖ ≤ 1` for `a = -1`, and concrete convergence/oscillation witnesses.

**Main declarations**

- `Complex.zTransform1D`, `Complex.zTransform1DSummable`: bilateral 1D Z-transform and its unconditional summability predicate.
- `Complex.zTransform1D_zero`, `Complex.zTransform1D_neg`, `Complex.zTransform1D_add`, `Complex.zTransform1D_sub`, `Complex.zTransform1D_const_mul`, `Complex.zTransform1D_single`, `Complex.zTransform1DSummable_of_finite_support`: algebraic linearity and finite-support sums.
- `Complex.zTransform1DSummable_shift_iff`, `Complex.zTransform1D_shift_add`, `Complex.zTransform1D_shift_sub`: bilateral time-shifting identities.
- `Complex.zTransform1D_laurentCoeff_neg`, `Complex.zTransform1D_laurentCoeff`: bridge to `LaurentPolynomial.eval₂` on `ℂˣ`.
- `Complex.stencilApply1D`, `Complex.zTransform1DSummable_stencilApply1D`, `Complex.zTransform1D_stencilApply1D`, `Complex.zTransform1D_div_eq_of_stencilApply1D_eq`: finite-stencil difference operator, convolution theorem, and rational transfer formula.
- `Complex.causalGeom1D`, `Complex.zTransform1DSummable_causalGeom1D_iff`, `Complex.hasSum_zTransform1D_causalGeom1D`, `Complex.zTransform1D_causalGeom1D`, `Complex.tendsto_causalGeom1D_atTop_nhds_zero`, `Complex.not_zTransform1DSummable_causalGeom1D_neg_one`, `Complex.causalGeom1D_half_witness`, `Complex.causalGeom1D_neg_one_witness`: unit-disk geometric stability, boundary oscillation at `-1`, and explicit witnesses.

**Literature-linked results**

- *theorem, close match* — Formalized theorems in ZTransform.Basic. (25 declarations; Bellman & Jury 1965; Sugiyama 1986)
- *theorem, close match* — Formalized theorems in ZTransform.Basic. (25 declarations; Bellman & Jury 1965; Sugiyama 1986)
- *theorem, close match* — Formalized theorems in ZTransform.Basic. (21 declarations; Bellman & Jury 1965; Sugiyama 1986)

**Sources**: [Williamson 1999](https://doi.org/10.1007/978-1-4471-0541-1), *Discrete-time Signal Processing*; [Bellman & Jury 1965](https://doi.org/10.2307/1910370), *Theory and Application of the Z-Transform Method*; [Sugiyama 1986](https://doi.org/10.1109/tit.1986.1057178), *An algorithm for solving discrete-time Wiener-Hopf equations based upon Euclid's algorithm*


### Unilateral $\mathcal{Z}$-Transform and Exponentially Bounded Sequences

`PaperLib.Analysis.ZTransform.BasicExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ZTransform/BasicExt.lean) · 49 public theorems · 3 definitions · 865 lines

Flags: 1 formalization caveat

This module develops the unilateral $\mathcal{Z}$-transform on $\mathbb{N}$-indexed sequences taking values in complete normed vector spaces and algebras over a nontrivially normed field, together with exponential boundedness and causal discrete convolution.

**Main declarations**

- `Analysis.IsExpBounded`, `Analysis.isExpBounded_iff`, `Analysis.IsExpBounded.const`, `Analysis.IsExpBounded.of_norm_le_mul_pow`, `Analysis.IsExpBounded.of_norm_le_mul`, `Analysis.IsExpBounded.smul`, `Analysis.IsExpBounded.add`, `Analysis.IsExpBounded.neg`, `Analysis.IsExpBounded.sub`, `Analysis.IsExpBounded.shift`, `Analysis.IsExpBounded.comp_bounded`, `Analysis.IsExpBounded.comp_continuousLinearMap`, `Analysis.IsExpBounded.of_norm_le_nat_add_pow`, `Analysis.IsExpBounded.choose_sub_one`: exponential boundedness and its closure properties.
- `Analysis.causalConv`, `Analysis.causalConv_def`, `Analysis.causalConv_eq_sum_antidiagonal`, `Analysis.causalConv_zero`, `Analysis.causalConv_single_left`, `Analysis.causalConv_single_right`, `Analysis.causalConv_delta_left`, `Analysis.causalConv_delta_right`, `Analysis.causalConv_add_left`, `Analysis.causalConv_add_right`, `Analysis.IsExpBounded.causalConv`: general bilinear causal convolution on $\mathbb{N}$.
- `Analysis.zTransform`, `Analysis.zTransform_def`, `Analysis.zTransform_zero`, `Analysis.summable_norm_zTransform`, `Analysis.summable_zTransform`, `Analysis.hasSum_zTransform`, `Analysis.norm_zTransform_le`, `Analysis.IsExpBounded.eventually_summable_norm`, `Analysis.tendsto_zPow_smul_sub_sum_zTransform`, `Analysis.eq_of_frequently_zTransform_eq`, `Analysis.eq_of_zTransform_eq_on_norm_gt`, `Analysis.eq_of_zTransform_eq_on_gt`: convergence outside the exponential growth radius and uniqueness from large-$z$ behavior.
- `Analysis.zTransform_add`, `Analysis.zTransform_neg`, `Analysis.zTransform_smul`, `Analysis.zTransform_linear`, `Analysis.zTransform_continuousLinearMap`, `Analysis.zTransform_mul_left`, `Analysis.zTransform_mul_right`, `Analysis.zTransform_single`, `Analysis.zTransform_const`, `Analysis.zTransform_one`, `Analysis.zTransform_choose_sub_one`, `Analysis.zTransform_shift`, `Analysis.zTransform_int_sub`, `Analysis.zTransform_causalConv`, `Analysis.zTransform_causalConv_mul`: linearity, continuous linear map commutation, Kronecker delta, step, shifted binomial powers for $l \ge 1$, forward and delay shifts, and the causal convolution theorem.

**Literature-linked results**

- *theorem, close match* — Formalized theorems in ZTransform.BasicExt. (25 declarations; Bellman & Jury 1965)
- *theorem, close match* — Formalized theorems in ZTransform.BasicExt. (24 declarations; Bellman & Jury 1965)

**Sources**: [Williamson 1999](https://doi.org/10.1007/978-1-4471-0541-1), *Discrete-time Signal Processing*; [Bellman & Jury 1965](https://doi.org/10.2307/1910370), *Theory and Application of the Z-Transform Method*


### Two-Dimensional Separable Bilateral Z-Transforms and Bicircle Stability

`PaperLib.Analysis.ZTransform.Separable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ZTransform/Separable.lean) · 101 public theorems · 7 definitions · 878 lines

Flags: 1 formalization caveat

This module develops the two-dimensional separable bilateral Z-transform `Complex.zTransform2D X z₁ z₂ = ∑' p : ℤ × ℤ, X p.1 p.2 * z₁ ^ (-p.1) * z₂ ^ (-p.2)` for `X : ℤ → ℤ → ℂ` at `(z₁, z₂) : ℂ × ℂ`:

1. **Definition, summability, and linearity**: `Complex.zTransform2D`, `Complex.zTransform2DSummable`, linearity, unit impulses, and finite-support sums.
2. **Fubini iterated sums and separability**: row/column slice summability, Fubini iterated-sum reductions in both orders, and `Complex.zTransform2D_outerSeq2D`.
3. **2D bilateral shifting and reflected finite-support transform**: shift invariance and shift laws on `z₁ ≠ 0, z₂ ≠ 0`, plus positive-exponent evaluation of reflected finite-support maps.
4. **2D finite-stencil operators and rational transfer theorems**: `Complex.stencilApply2D`, `Complex.stencilSymbol2D`, `Complex.outerStencil2D`, convolution, and rational transfer laws.
5. **2D causal geometric modes and unit-bicircle stability**: `Complex.causalGeom2D`, exact product ROC `‖a‖ < ‖z₁‖ ∧ ‖b‖ < ‖z₂‖` on `(ℂ \ {0}) × (ℂ \ {0})`, cofinite/diagonal decay for `‖a‖ < 1 ∧ ‖b‖ < 1`, boundary oscillation and non-summability at `a = -1`, and witnesses.

**Main declarations**

- `Complex.zTransform2D`, `Complex.zTransform2DSummable`, `Complex.zTransform2D_zero`, `Complex.zTransform2D_neg`, `Complex.zTransform2D_add`, `Complex.zTransform2D_sub`, `Complex.zTransform2D_const_mul`, `Complex.zTransform2D_single`, `Complex.zTransform2DSummable_of_finite_support`.
- `Complex.zTransform2DSummable.row`, `Complex.zTransform2DSummable.col`, `Complex.zTransform2D_eq_tsum_tsum`, `Complex.zTransform2D_eq_tsum_tsum_swap`, `Complex.zTransform2D_eq_zTransform1D`, `Complex.outerSeq2D`, `Complex.zTransform2DSummable_outerSeq2D`, `Complex.zTransform2D_outerSeq2D`.
- `Complex.zTransform2DSummable_shift_iff`, `Complex.zTransform2D_shift_add`, `Complex.zTransform2D_shift_sub`, `Complex.zTransform2D_reflect_eq_sum_of_finite_support`.
- `Complex.stencilApply2D`, `Complex.stencilSymbol2D`, `Complex.outerStencil2D`, `Complex.zTransform2DSummable_stencilApply2D`, `Complex.zTransform2D_stencilApply2D`, `Complex.stencilSymbol2D_outerStencil2D`, `Complex.zTransform2D_div_eq_of_stencilApply2D_eq`, `Complex.zTransform2D_div_eq_of_stencilApply2D_outerStencil2D_eq`.
- `Complex.causalGeom2D`, `Complex.zTransform2DSummable_causalGeom2D_iff`, `Complex.zTransform2D_causalGeom2D`, `Complex.tendsto_causalGeom2D_cofinite_nhds_zero`, `Complex.tendsto_causalGeom2D_diag_atTop_nhds_zero`, `Complex.not_tendsto_causalGeom2D_neg_one_slice`, `Complex.not_zTransform2DSummable_causalGeom2D_neg_one`, `Complex.causalGeom2D_half_witness`, `Complex.causalGeom2D_neg_one_half_witness`, `Complex.causalGeom2D_neg_one_neg_one_witness`.

**Literature-linked results**

- *theorem, close match* — Formalized theorems in ZTransform.Separable. (25 declarations; Bellman & Jury 1965; Sugiyama 1986)
- *theorem, close match* — Formalized theorems in ZTransform.Separable. (25 declarations; Bellman & Jury 1965; Sugiyama 1986)
- *theorem, close match* — Formalized theorems in ZTransform.Separable. (25 declarations; Bellman & Jury 1965; Sugiyama 1986)
- *theorem, close match* — Formalized theorems in ZTransform.Separable. (25 declarations; Bellman & Jury 1965; Sugiyama 1986)
- *theorem, close match* — Formalized theorems in ZTransform.Separable. (1 declaration; Bellman & Jury 1965; Sugiyama 1986)

**Sources**: [Williamson 1999](https://doi.org/10.1007/978-1-4471-0541-1), *Discrete-time Signal Processing*; [Bellman & Jury 1965](https://doi.org/10.2307/1910370), *Theory and Application of the Z-Transform Method*; [Sugiyama 1986](https://doi.org/10.1109/tit.1986.1057178), *An algorithm for solving discrete-time Wiener-Hopf equations based upon Euclid's algorithm*


