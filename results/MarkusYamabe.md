# Markus Yamabe

Area `PaperLib.Analysis.MarkusYamabe` of DeepMind's PaperLib: 2 modules, 71 public theorems, 9 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 62 | The Markus–Yamabe Global Stability Problem: One-Dimensional, Coercive, and Sharpness Theory |
| `FesslerGutierrez` | 9 | The Planar Markus–Yamabe Theorem (Feßler–Glutsyuk–Gutiérrez) and Global Corollaries |

### The Markus–Yamabe Global Stability Problem: One-Dimensional, Coercive, and Sharpness Theory

`PaperLib.Analysis.MarkusYamabe.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MarkusYamabe/Basic.lean) · 62 public theorems · 9 definitions · 1,078 lines

Foundational infrastructure, unconditional positive regimes, and hypothesis-sharpness counterexamples under standard Lean axioms for the Markus–Yamabe global asymptotic stability problem on real normed and inner product spaces:

1. **Affine-equivariant transfer (`ODE`)**: invariance of global forward ODE solutions, Lyapunov stability, and global asymptotic stability in `Set.univ` under conjugation by continuous linear equivalences `e : E ≃L[ℝ] F` and spatial translations `x ↦ x + x₀`.
2. **Coordinate-free low-dimensional Hurwitz characterizations (`ContinuousLinearMap`)**: scalar and `Module.finrank ℝ E = 1` trace characterizations, the coordinate-free planar (`Module.finrank ℝ E = 2`) trace-determinant characterization, and the `EuclideanSpace ℝ ι` / `EuclideanSpace ℝ (Fin 2)` orthonormal-basis matrix bridges.
3. **Unconditional one-dimensional Markus–Yamabe theorem (`ODE`)**: strict antitonicity, global injectivity, global forward existence, and global asymptotic stability in `Set.univ` for `C¹` scalar fields (`ODE.markus_yamabe_real`) and coordinate-free Hurwitz fields on one-dimensional spaces (`ODE.markus_yamabe_finrank_one`).
4. **Krasovskii–Hadamard coercive symmetric-Jacobian global stability (`ODE`)**: global dissipative monotonicity `⟪x - y, f x - f y⟫_ℝ ≤ -c * ‖x - y‖ ^ 2`, global injectivity, exponential trajectory contraction `‖x t - x_star‖ ≤ Real.exp (-c * t) * ‖x 0 - x_star‖`, global forward existence, and global asymptotic stability on finite-dimensional real inner product spaces (`ODE.markus_yamabe_of_inner_fderiv_le_neg`).
5. **Dimension and hypothesis sharpness counterexamples (`ODE`)**:
- *Dimension `n = 3`*: `ODE.cimaThreeDimField` (Cima, van den Essen, Gasull, Hubbers, and Mañosas 1997) fixing `0` with Jacobian characteristic polynomial `(X + 1) ^ 3` everywhere and closed-form unbounded trajectory `ODE.cimaRunawayCurve`.
- *Equilibrium existence (`n = 2`)*: `ODE.planarExpDriftField` with Hurwitz Jacobian everywhere, no equilibrium, and explicit logarithmic runaway trajectory `ODE.planarExpDriftCurve`.
- *Strict left-half-plane eigenvalues (`n = 2`)*: `ODE.planarCenterField` fixing `0` with purely imaginary eigenvalues (`z.re = 0`) and unit-circle periodic orbit `ODE.planarCenterOrbit`.

**Main declarations**

- `ODE.IsGlobalForwardODESol.comp_continuousLinearEquiv`, `ODE.isGlobalForwardODESol_univ_conj_iff`, `ODE.forall_exists_isGlobalForwardODESol_univ_conj_iff`, `ODE.isGloballyAsymptoticallyStableIn_univ_conj_iff`, `ODE.isGlobalForwardODESol_univ_translate_iff`, `ODE.forall_exists_isGlobalForwardODESol_univ_translate_iff`, `ODE.isLyapunovStable_translate_iff`, `ODE.isGloballyAsymptoticallyStableIn_univ_translate_iff`.
- `ContinuousLinearMap.isHurwitzStable_real_iff`, `ContinuousLinearMap.isHurwitzStable_iff_trace_neg`, `ContinuousLinearMap.isHurwitzStable_iff_trace_neg_and_det_pos`, `ContinuousLinearMap.isHurwitzStable_euclideanSpace_iff_toMatrix`, `ContinuousLinearMap.isHurwitzStable_euclideanSpace_fin_two_iff`.
- `ODE.strictAnti_of_deriv_neg`, `ODE.injective_of_deriv_neg`, `ODE.markus_yamabe_real`, `ODE.injective_of_isHurwitzStable_finrank_one`, `ODE.markus_yamabe_finrank_one`.
- `ODE.inner_sub_apply_le_neg_mul_norm_sq`, `ODE.injective_of_inner_fderiv_le_neg`, `ODE.norm_sub_le_exp_mul_of_inner_fderiv_le_neg`, `ODE.markus_yamabe_of_inner_fderiv_le_neg`.
- `ODE.cimaThreeDimField`, `ODE.contDiff_cimaThreeDimField`, `ODE.charpoly_fderiv_cimaThreeDimField`, `ODE.isHurwitzStable_fderiv_cimaThreeDimField`, `ODE.cimaRunawayCurve`, `ODE.isGlobalForwardODESol_cimaRunawayCurve`, `ODE.tendsto_norm_cimaRunawayCurve_atTop`, `ODE.not_isGloballyAsymptoticallyStableIn_cimaThreeDimField`, `ODE.planarExpDriftField`, `ODE.contDiff_planarExpDriftField`, `ODE.isHurwitzStable_fderiv_planarExpDriftField`, `ODE.planarExpDriftField_ne_zero`, `ODE.planarExpDriftCurve`, `ODE.isGlobalForwardODESol_planarExpDriftCurve`, `ODE.tendsto_norm_planarExpDriftCurve_atTop`, `ODE.not_isGloballyAsymptoticallyStableIn_planarExpDriftField`, `ODE.planarCenterField`, `ODE.contDiff_planarCenterField`, `ODE.charpoly_fderiv_planarCenterField`, `ODE.re_eq_zero_of_aeval_charpoly_fderiv_planarCenterField`, `ODE.planarCenterOrbit`, `ODE.isGlobalForwardODESol_planarCenterOrbit`, `ODE.norm_planarCenterOrbit`, `ODE.not_isGloballyAsymptoticallyStableIn_planarCenterField`.

**Literature-linked results**

- *theorem, close match* — Establishes affine-equivariant invariance of global asymptotic stability, one-dimensional and planar trace-determinant Hurwitz characterizations, one-dimensional and Krasovskii-Hadamard coercive Markus-Yamabe theorems, and failure of the Markus-Yamabe conjecture in dimension three. (62 declarations; Cima, van den Essen, Gasull et al. 1997; Parthasarathy 1983; Gutierrez 1995)

**Sources**: [Hartman 2002](https://doi.org/10.1137/1.9780898719222), *Ordinary Differential Equations*; [Teschl 2012](https://doi.org/10.1090/gsm/140), *Ordinary Differential Equations and Dynamical Systems*; [Cima, van den Essen, Gasull et al. 1997](https://doi.org/10.1006/aima.1997.1673), *A Polynomial Counterexample to the Markus-Yamabe Conjecture*; [Parthasarathy 1983](https://doi.org/10.1007/bfb0065573), *On the global stability of an autonomous system on the plane*; [Gutierrez 1995](https://doi.org/10.1016/s0294-1449(16)30147-0), *A solution to the bidimensional Global Asymptotic Stability Conjecture*


### The Planar Markus–Yamabe Theorem (Feßler–Glutsyuk–Gutiérrez) and Global Corollaries

`PaperLib.Analysis.MarkusYamabe.FesslerGutierrez` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MarkusYamabe/FesslerGutierrez.lean) · 9 public theorems · 0 definitions · 211 lines

Flags: **1 megatheorem** (stated, not proved) · 9 results depend on megatheorems

Canonical missing-pillar megatheorem leaf stating the two-dimensional Markus–Yamabe global asymptotic stability theorem proved independently by A. A. Glutsyuk (1994), R. Feßler (1995), and C. Gutiérrez (1995), together with its `@[megatheorem_corollary]` consequences:

1. **Coordinate-free planar Markus–Yamabe pillar**: `ODE.fessler_gutierrez_glutsyuk_markus_yamabe_two` on any two-dimensional real normed vector space `E` (`Module.finrank ℝ E = 2`).
2. **Global forward existence, uniqueness on `[0, ∞)`, and trajectory convergence**: `ODE.exists_globalForwardODESol_of_markus_yamabe_two`, `ODE.isGloballyAsymptoticallyStableIn_of_markus_yamabe_two`, and `ODE.tendsto_of_isGlobalForwardODESol_of_markus_yamabe_two`.
3. **Trace-determinant and coordinate-model specializations**: `ODE.markus_yamabe_two_of_trace_neg_det_pos`, `ODE.markus_yamabe_euclidean_fin_two`, `ODE.markus_yamabe_euclidean_fin_two_zero`, and `ODE.markus_yamabe_prod_real`.
4. **Global planar Hurwitz injectivity without an equilibrium and equilibrium uniqueness**: `ODE.injective_of_isHurwitzStable_two` and `ODE.eq_iff_of_markus_yamabe_two`.

**Megatheorems (literature results taken as axioms)**

- `fessler_gutierrez_glutsyuk_markus_yamabe_two` — Planar Markus–Yamabe Global Stability Theorem [Gutierrez 1995; Feßler 1995]

**Main declarations**

- `ODE.fessler_gutierrez_glutsyuk_markus_yamabe_two`
- `ODE.exists_globalForwardODESol_of_markus_yamabe_two`, `ODE.isGloballyAsymptoticallyStableIn_of_markus_yamabe_two`, `ODE.tendsto_of_isGlobalForwardODESol_of_markus_yamabe_two`
- `ODE.markus_yamabe_two_of_trace_neg_det_pos`, `ODE.markus_yamabe_euclidean_fin_two`, `ODE.markus_yamabe_euclidean_fin_two_zero`, `ODE.markus_yamabe_prod_real`
- `ODE.injective_of_isHurwitzStable_two`, `ODE.eq_iff_of_markus_yamabe_two`

**Literature-linked results**

- *theorem, exact match* — Axiomatized as a PaperLib megatheorem. States the planar Markus-Yamabe global asymptotic stability theorem proved independently by Fessler and Gutierrez: every C1 vector field on a two-dimensional real normed space with an equilibrium and everywhere-Hurwitz derivative admits global forward trajectories and is globally asymptotically stable. (1 declaration; Gutierrez 1995; Feßler 1995)
- *theorem, close match* — Deduces global forward ODE existence and uniqueness from every initial state for C1 everywhere-Hurwitz planar vector fields possessing an equilibrium. (1 declaration; Gutierrez 1995; Feßler 1995)
- *theorem, close match* — Deduces global asymptotic stability of the equilibrium across the entire two-dimensional state space from the planar Markus-Yamabe megatheorem. (1 declaration; Gutierrez 1995; Feßler 1995)
- *theorem, close match* — Deduces asymptotic convergence as t -> +infinity to the equilibrium for every global forward trajectory of a C1 everywhere-Hurwitz planar vector field. (1 declaration; Gutierrez 1995; Feßler 1995)
- *theorem, close match* — Specializes the coordinate-free planar Markus-Yamabe theorem to the pointwise negative-trace and positive-determinant Jacobian criterion. (1 declaration; Gutierrez 1995; Feßler 1995)
- *theorem, close match* — Instantiates the planar Markus-Yamabe global stability theorem on two-dimensional Euclidean space. (1 declaration; Gutierrez 1995; Feßler 1995)
- *theorem, close match* — States the two-dimensional Euclidean Markus-Yamabe theorem at the origin in terms of 2x2 Jacobian matrix trace and determinant signs. (1 declaration; Gutierrez 1995; Feßler 1995)
- *theorem, close match* — Instantiates the planar Markus-Yamabe global stability theorem on the Cartesian plane R x R. (1 declaration; Gutierrez 1995; Feßler 1995)
- … 2 more in `data/results.jsonl.gz`

**Sources**: [Chicone 2006](https://doi.org/10.1007/0-387-35794-7), *Ordinary Differential Equations with Applications*; [Hartman 2002](https://doi.org/10.1137/1.9780898719222), *Ordinary Differential Equations*; [Gutierrez 1995](https://doi.org/10.1016/s0294-1449(16)30147-0), *A solution to the bidimensional Global Asymptotic Stability Conjecture*; [Feßler 1995](https://doi.org/10.4064/ap-62-1-45-74), *A proof of the two-dimensional Markus-Yamabe Stability Conjecture and a generalization*


