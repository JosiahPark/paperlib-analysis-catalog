# Positive Trace

Area `PaperLib.Analysis.PositiveTrace` of DeepMind's PaperLib: 1 modules, 32 public theorems, 0 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `PositiveTrace` | 32 | Positive Trace-Class Monotonicity, Monotone SOT Convergence, and Spectral Expansion |

### Positive Trace-Class Monotonicity, Monotone SOT Convergence, and Spectral Expansion

`PaperLib.Analysis.PositiveTrace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PositiveTrace.lean) · 32 public theorems · 0 definitions · 884 lines

Reusable positive-operator trace-class theory on real and complex Hilbert spaces (`[RCLike 𝕜]`, `[CompleteSpace H]`), building on `ContinuousLinearMap.nuclearENorm`, `TauCeti.OperatorIdealFamily.traceClass`, `ContinuousLinearMap.operatorTrace`, and `ContinuousLinearMap.posSqrt`:

1. **Loewner monotonicity of nuclear gauge and trace class**: `0 ≤ S ≤ T` implies `S.nuclearENorm ≤ T.nuclearENorm`, closure downwards in the trace-class ideal, and compactness of positive operators dominated by a trace-class operator.
2. **Positivity, reality, definiteness, and monotone SOT convergence of `operatorTrace`**: unconditional reality and nonnegativity of `T.operatorTrace` for positive `T`; equivalence of diagonal `re ⟪b i, T (b i)⟫` summability with trace-class membership; basis independence of the real diagonal trace sum; identification `re T.operatorTrace = T.nuclearENorm.toReal` and faithfulness (`T.operatorTrace = 0 → T = 0`) for positive trace-class `T`; Loewner monotonicity of `re T.operatorTrace`; strong operator limit continuity `R n → R_inf` along antitone trace-class sequences via Tannery's dominated convergence theorem; and Hilbert–Schmidt square-root trace lower bounds `α * re tr(T) ≤ re tr(√T A √T)` from quadratic form bounds on `overline{ran √T}`.
3. **Compact positive operator spectral rank-one expansion**: countable orthonormal family of positive-eigenvalue eigenvectors `(u r)` in `range T` with `ev r → 0` along `cofinite`, operator-norm `HasSum (fun r ↦ (ev r : 𝕜) • rankOne 𝕜 (u r) (u r)) T`, quadratic-form and vector expansions in terms of `√(ev r) • u r`, and exact trace equality `∑' r, ev r = RCLike.re T.operatorTrace`.
4. **Non-vacuity and sharpness witnesses on `ℓ²(ℕ, ℂ)`**: explicit trace-class geometric diagonal operator (`n ↦ 2⁻ⁿ`) with `operatorTrace = 2`, strict Loewner monotonicity against a rank-one projection (`operatorTrace = 1`), and atomic spectral rank-one sum, together with the sharpness witness `(1 : ℓ²(ℕ, ℂ) →L[ℂ] ℓ²(ℕ, ℂ)).nuclearENorm = ⊤`.

**Main declarations**

- `ContinuousLinearMap.IsPositive.nuclearENorm_le_of_le`, `ContinuousLinearMap.nuclearENorm_le_of_nonneg_of_le`, `ContinuousLinearMap.mem_traceClass_of_nonneg_of_le`, `ContinuousLinearMap.isCompactOperator_of_nonneg_of_le_traceClass`: Loewner monotonicity of nuclear gauge, trace-class membership, and compactness.
- `ContinuousLinearMap.IsPositive.re_inner_self_nonneg`, `ContinuousLinearMap.IsPositive.operatorTrace_eq_ofReal_re`, `ContinuousLinearMap.IsPositive.re_operatorTrace_nonneg`, `ContinuousLinearMap.summable_re_inner_of_mem_traceClass`, `ContinuousLinearMap.tsum_re_inner_eq_re_operatorTrace_of_mem_traceClass`, `ContinuousLinearMap.IsPositive.summable_re_inner_iff_mem_traceClass`, `ContinuousLinearMap.IsPositive.tsum_re_inner_eq_re_operatorTrace`, `ContinuousLinearMap.IsPositive.re_operatorTrace_eq_nuclearENorm_toReal`, `ContinuousLinearMap.IsPositive.re_operatorTrace_eq_zero_iff`, `ContinuousLinearMap.IsPositive.eq_zero_of_operatorTrace_eq_zero`, `ContinuousLinearMap.IsPositive.operatorTrace_eq_zero_iff`, `ContinuousLinearMap.IsPositive.re_operatorTrace_pos_iff`, `ContinuousLinearMap.IsPositive.re_operatorTrace_le_of_le`: positivity, reality, basis independence, trace-norm evaluation, definiteness, and Loewner monotonicity of `operatorTrace`.
- `ContinuousLinearMap.tendsto_re_operatorTrace_of_antitone_sot`, `ContinuousLinearMap.tendsto_operatorTrace_of_antitone_sot`: monotone SOT convergence of the canonical trace along antitone positive trace-class sequences.
- `ContinuousLinearMap.IsPositive.isHilbertSchmidt_posSqrt`, `ContinuousLinearMap.IsPositive.hilbertSchmidtNorm_posSqrt_sq`, `ContinuousLinearMap.posSqrt_comp_comp_posSqrt_mem_traceClass`, `ContinuousLinearMap.re_operatorTrace_conj_posSqrt_ge`, `ContinuousLinearMap.re_operatorTrace_conj_posSqrt_sum_ge`, `ContinuousLinearMap.re_operatorTrace_conj_posSqrt_proj_sum_ge`, `ContinuousLinearMap.posSqrt_comp_isStarProjection_comp_posSqrt_nonneg`: Hilbert–Schmidt square-root trace bounds under conjugation.
- `ContinuousLinearMap.exists_countable_orthonormal_hasSum_rankOne_of_isCompact_nonneg`, `ContinuousLinearMap.summable_eigenvalues_of_hasSum_rankOne`, `ContinuousLinearMap.summable_eigenvalues_iff_mem_traceClass_of_hasSum_rankOne`, `ContinuousLinearMap.tsum_eigenvalues_eq_re_operatorTrace_of_hasSum_rankOne`: spectral rank-one expansion of compact positive operators and eigenvalue trace sum.
- `ContinuousLinearMap.exists_pos_traceClass_diagonal_witness`, `ContinuousLinearMap.nuclearENorm_one_lp_nat_eq_top`: concrete `ℓ²(ℕ, ℂ)` non-vacuity and sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Formalized theorems in PositiveTrace. (25 declarations; Azizov, Behrndt, Jonas & Trunk 2009)
- *theorem, close match* — Formalized theorems in PositiveTrace. (7 declarations; Azizov, Behrndt, Jonas & Trunk 2009)

**Sources**: [Simon 2010](https://doi.org/10.1090/surv/120), *Trace Ideals and Their Applications*; [Azizov, Behrndt, Jonas & Trunk 2009](https://doi.org/10.1007/s00020-008-1650-1), *Compact and Finite Rank Perturbations of Closed Linear Operators and Relations in Hilbert Spaces*


