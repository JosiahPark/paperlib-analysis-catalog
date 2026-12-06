# Fixed Time Differentiator

Area `PaperLib.Analysis.FixedTimeDifferentiator` of DeepMind's PaperLib: 9 modules, 132 public theorems, 32 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AnguloMorenoFridman` | 8 | Angulo–Moreno–Fridman Uniform Arbitrary-Order Differentiator |
| `Defs` | 30 | Observer Companion Matrices and Uniform Differentiator Inclusions |
| `HomogeneousBackstepping` | 15 | Homogeneous Backstepping Integral for Arbitrary-Order Differentiators |
| `HomogeneousPreStage` | 16 | Positive-Degree Homogeneous Pre-Stage Observer Lyapunov Theory |
| `LevantDifferentiator` | 10 | Levant Arbitrary-Order Sliding-Mode Differentiator Lyapunov Theory |
| `OrderOne` | 23 | Unconditional First-Order Uniform Differentiator Theory and Gain Sharpness |
| `PostStageAccuracy` | 2 | Post-Stage Finite-Time Settling and Optimal Noisy Accuracy |
| `PreStageCompression` | 2 | Pre-Stage Carathéodory Existence and Uniform Switching-Time Compression |
| `SlidingModeExistence` | 26 | Levant Higher-Order Sliding-Mode Filippov Existence and Regularized Nonlinearities |

### Angulo–Moreno–Fridman Uniform Arbitrary-Order Differentiator

`PaperLib.Analysis.FixedTimeDifferentiator.AnguloMorenoFridman` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FixedTimeDifferentiator/AnguloMorenoFridman.lean) · 8 public theorems · 0 definitions · 519 lines

Complete proof under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`) of the Angulo–Moreno–Fridman arbitrary-order uniform Filippov differentiator theorem, its noisy and noiseless corollaries, and base-case and hypothesis-sharpness witnesses in `ODE`:

1. **Uniform arbitrary-order differentiator theorem** (`ODE.anguloMorenoFridman_uniform_differentiator`): for every order `m ≥ 1`, top-derivative Lipschitz bound `L ≥ 0`, and Hurwitz observer gain vector `k : Fin m → ℝ`, there exist a homogeneity degree threshold `αBar > 0` and positive sliding-mode gains `κ : Fin m → ℝ` with `κ_{m-1} > L` such that for every `α ∈ (0, αBar)` and switching time `Tu > 0`, global forward Filippov solutions exist from every initial state `z₀` and achieve initial-state-independent optimal noisy derivative-estimation bounds `|z t i - y^(i)(t)| ≤ c i * η ^ ((m - i) / m)` after `tConv η > Tu`.
2. **Almost-everywhere noisy, smooth $C^m$, and noiseless fixed-time corollaries** (`ODE.isUniformDifferentiatorSol_congr_ae`, `ODE.anguloMorenoFridman_lipschitz_ae_noisy`, `ODE.anguloMorenoFridman_lipschitz_ae_noiseless`, `ODE.anguloMorenoFridman_contDiff_noisy`, `ODE.anguloMorenoFridman_noiseless_exact`): almost-everywhere measurement congruence on `[0, ∞)`, extension to almost-everywhere bounded measurable noise on `[0, ∞)`, global boundedness of all differentiation errors on `[0, ∞)`, global observer-state boundedness and ultimate state bounds whenever the true derivative jet is bounded on `[0, ∞)`, smooth `C^m` signal specialization, and uniform exact fixed-time convergence `z t i = y^(i)(t)` in the noiseless regime.
3. **Constant-signal invariance and ramp unboundedness witnesses** (`ODE.isUniformDifferentiatorSol_signalJet_const`, `ODE.not_bddAbove_state_of_ramp_exact_convergence`): global exact invariance of constant-signal derivative jets across the entire horizon `[0, ∞)` (including `[0, Tu]`), and unboundedness of the observer state on `[0, ∞)` along the admissible ramp `y(t) = t` (`m ≥ 2`), proving sharpness of the bounded-jet hypothesis for global observer-state boundedness.

**Main declarations**

- `ODE.anguloMorenoFridman_uniform_differentiator`.
- `ODE.isUniformDifferentiatorSol_congr_ae`, `ODE.anguloMorenoFridman_lipschitz_ae_noisy`, `ODE.anguloMorenoFridman_lipschitz_ae_noiseless`, `ODE.anguloMorenoFridman_contDiff_noisy`, `ODE.anguloMorenoFridman_noiseless_exact`.
- `ODE.isUniformDifferentiatorSol_signalJet_const`, `ODE.not_bddAbove_state_of_ramp_exact_convergence`.

**Sources**: [Filippov 1988](https://doi.org/10.1007/978-94-015-7793-9), *Differential Equations with Discontinuous Righthand Sides*; [Deimling 1985](https://doi.org/10.1007/978-3-662-00547-7), *Nonlinear Functional Analysis*; [Lu, Liu & Chen 2016](https://doi.org/10.1016/j.neunet.2016.04.011), *A note on finite-time and fixed-time stability*


### Observer Companion Matrices and Uniform Differentiator Inclusions

`PaperLib.Analysis.FixedTimeDifferentiator.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FixedTimeDifferentiator/Defs.lean) · 30 public theorems · 7 definitions · 799 lines

Foundational matrix-gain and set-valued differentiator definitions in `PaperLib.Matrix` and `PaperLib.ODE`, proved under standard Lean axioms:

1. **Observer companion matrices and Hurwitz gains** (`PaperLib.Matrix.observerCompanion`, `PaperLib.Matrix.charpoly_observerCompanion`, `PaperLib.ODE.IsHurwitzObserverGains`, `PaperLib.ODE.IsHurwitzObserverGains.pos`, `PaperLib.ODE.binomialObserverGains`, `PaperLib.ODE.isHurwitzObserverGains_binomialObserverGains`): characteristic polynomial $\det(s I_m - A_k) = s^m + \sum_{j=1}^m k_j s^{m - j}$, positivity of Hurwitz observer gains, and binomial gains $(s + c)^m$ for $c > 0$.
2. **Angulo–Moreno–Fridman uniform differentiator inclusion and sliding-manifold invariance** (`PaperLib.ODE.differentiatorSwitch`, `PaperLib.ODE.uniformDifferentiatorField`, `PaperLib.ODE.IsUniformDifferentiatorSol`, `PaperLib.ODE.signalJet`, `PaperLib.ODE.lipschitzWith_iteratedDeriv_sub_one_of_contDiff`, `PaperLib.ODE.isNonautDiffInclusionSolFrom_signalJet_of_lipschitz`, `PaperLib.ODE.isNonautDiffInclusionSolFrom_signalJet_of_contDiff`, `PaperLib.ODE.not_isNonautDiffInclusionSolOn_signalJet_id`): switching schedule $\theta_{T_u}(t)$, non-autonomous Filippov inclusion with nonempty convex values, exact forward invariance of the true derivative jet on $[T_u, \infty)$ when $|y^{(m)}| \le L \le \kappa_m$, and pre-switching failure on $[0, T_u]$.

**Main declarations**

- `PaperLib.Matrix.observerCompanion`, `PaperLib.Matrix.observerCompanion_apply`, `PaperLib.Matrix.observerCompanion_mulVec_apply`, `PaperLib.Matrix.charpoly_observerCompanion`.
- `PaperLib.ODE.IsHurwitzObserverGains`, `PaperLib.ODE.isHurwitzObserverGains_iff`, `PaperLib.ODE.isHurwitzObserverGains_iff_aeval`, `PaperLib.ODE.isHurwitzObserverGains_fin_one_iff`, `PaperLib.ODE.IsHurwitzObserverGains.pos`, `PaperLib.ODE.not_isHurwitzObserverGains_of_nonpos`, `PaperLib.ODE.binomialObserverGains`, `PaperLib.ODE.binomialObserverGains_apply`, `PaperLib.ODE.binomialObserverGains_poly_eq`, `PaperLib.ODE.isHurwitzObserverGains_binomialObserverGains`.
- `PaperLib.ODE.differentiatorSwitch`, `PaperLib.ODE.differentiatorSwitch_def`, `PaperLib.ODE.differentiatorSwitch_of_lt`, `PaperLib.ODE.differentiatorSwitch_self`, `PaperLib.ODE.differentiatorSwitch_of_gt`, `PaperLib.ODE.differentiatorSwitch_nonneg`, `PaperLib.ODE.differentiatorSwitch_le_one`, `PaperLib.ODE.measurable_differentiatorSwitch`.
- `PaperLib.ODE.uniformDifferentiatorField`, `PaperLib.ODE.mem_uniformDifferentiatorField_iff`, `PaperLib.ODE.uniformDifferentiatorField_nonempty`, `PaperLib.ODE.convex_uniformDifferentiatorField`, `PaperLib.ODE.IsUniformDifferentiatorSol`, `PaperLib.ODE.isUniformDifferentiatorSol_iff`, `PaperLib.ODE.IsUniformDifferentiatorSol.continuousOn`.
- `PaperLib.ODE.signalJet`, `PaperLib.ODE.signalJet_apply`, `PaperLib.ODE.continuous_signalJet`, `PaperLib.ODE.lipschitzWith_iteratedDeriv_sub_one_of_contDiff`, `PaperLib.ODE.isNonautDiffInclusionSolFrom_signalJet_of_lipschitz`, `PaperLib.ODE.isNonautDiffInclusionSolFrom_signalJet_of_contDiff`, `PaperLib.ODE.not_isNonautDiffInclusionSolOn_signalJet_id`, `PaperLib.ODE.not_isUniformDifferentiatorSol_signalJet_id`.

**Sources**: [Filippov 1988](https://doi.org/10.1007/978-94-015-7793-9), *Differential Equations with Discontinuous Righthand Sides*; [Deimling 1985](https://doi.org/10.1007/978-3-662-00547-7), *Nonlinear Functional Analysis*; [Lu, Liu & Chen 2016](https://doi.org/10.1016/j.neunet.2016.04.011), *A note on finite-time and fixed-time stability*


### Homogeneous Backstepping Integral for Arbitrary-Order Differentiators

`PaperLib.Analysis.FixedTimeDifferentiator.HomogeneousBackstepping` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FixedTimeDifferentiator/HomogeneousBackstepping.lean) · 15 public theorems · 3 definitions · 740 lines

Analytic properties and $C^1$ Fréchet differentiability of the Cruz-Zavala–Moreno homogeneous backstepping integral $$I_{\mu,\nu}(y, b) = \int_{\lfloor b \rceil^\mu}^{y} \bigl\lfloor \lfloor s \rceil^{1/\mu} - b \bigr\rceil^\nu \, ds$$ for exponents `1 < μ` and `2 < ν`:

1. **Signed-power scaling and inversion** (`PaperLib.ODE.signedRpow_mul_pos`, `PaperLib.ODE.signedRpow_inv_comp`, `PaperLib.ODE.signedRpow_comp_inv`): positive homogeneous scaling `signedRpow p (ρ * u) = ρ ^ p * signedRpow p u` and exact mutual inverses `signedRpow (1 / μ) (signedRpow μ x) = x` and `signedRpow μ (signedRpow (1 / μ) x) = x`.
2. **Strict positivity, weighted homogeneity, and coercivity** (`PaperLib.ODE.levantIntegral_nonneg_and_pos`, `PaperLib.ODE.levantIntegral_eq_zero_iff`, `PaperLib.ODE.levantIntegral_scale`, `PaperLib.ODE.gt_one_levantIntegral_of_abs_sigma_ge`): `I_{\mu,\nu}(y, b) ≥ 0` with equality iff `y = signedRpow μ b`, exact weighted homogeneity `I_{d/m', (p - d)/m'}(ρ^d y, ρ^{m'} b) = ρ^p I_{d/m', (p - d)/m'}(y, b)` for nonzero real `d, m'` and arbitrary `p : ℝ`, and coercivity in `σ` when `y = signedRpow μ (b + σ)` with `|b| ≤ B`.
3. **Global $C^1$ Fréchet differentiability** (`PaperLib.ODE.hasFDerivAt_levantIntegral`, `PaperLib.ODE.continuous_levantIntegralDerivB`): joint Fréchet derivative of `I_{\mu,\nu}` on `ℝ × ℝ` without differentiating the non-$C^1$ integrand argument `signedRpow (1 / μ) s` at `s = 0`, by exploiting vanishing of the integrand at the lower limit `s = signedRpow μ b`.

**Main declarations**

- `PaperLib.ODE.signedRpow_mul_pos`, `PaperLib.ODE.signedRpow_inv_comp`, `PaperLib.ODE.signedRpow_comp_inv`.
- `PaperLib.ODE.levantIntegral`, `PaperLib.ODE.levantIntegral_def`, `PaperLib.ODE.levantIntegral_self`, `PaperLib.ODE.levantIntegralDerivY`, `PaperLib.ODE.levantIntegralDerivY_def`, `PaperLib.ODE.levantIntegralDerivY_zero_zero`, `PaperLib.ODE.levantIntegralDerivB`, `PaperLib.ODE.levantIntegralDerivB_def`, `PaperLib.ODE.levantIntegralDerivB_self`.
- `PaperLib.ODE.levantIntegral_nonneg_and_pos`, `PaperLib.ODE.levantIntegral_eq_zero_iff`, `PaperLib.ODE.levantIntegral_scale`, `PaperLib.ODE.gt_one_levantIntegral_of_abs_sigma_ge`.
- `PaperLib.ODE.hasFDerivAt_levantIntegral`, `PaperLib.ODE.continuous_levantIntegralDerivB`.

**Sources**: [Filippov 1988](https://doi.org/10.1007/978-94-015-7793-9), *Differential Equations with Discontinuous Righthand Sides*; [Deimling 1985](https://doi.org/10.1007/978-3-662-00547-7), *Nonlinear Functional Analysis*; [Lu, Liu & Chen 2016](https://doi.org/10.1016/j.neunet.2016.04.011), *A note on finite-time and fixed-time stability*


### Positive-Degree Homogeneous Pre-Stage Observer Lyapunov Theory

`PaperLib.Analysis.FixedTimeDifferentiator.HomogeneousPreStage` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FixedTimeDifferentiator/HomogeneousPreStage.lean) · 16 public theorems · 5 definitions · 1,353 lines

Weighted positive-degree homogeneity and implicit homogeneous Lyapunov construction for Hurwitz observer companion systems in `ODE`:

1. **Positive-degree homogeneous weights, dilations, and observer vector fields** (`ODE.preStageWeight`, `ODE.preStageDilate`, `ODE.preStageField`, `ODE.preStageErrorField`, `ODE.preStageField_zero_eq_observerCompanion_mulVec`, `ODE.preStageDilate_inv_preStageField`): weights $r_i(\alpha) = 1 + \alpha i / m$, dilation $\Lambda_\rho^\alpha$, exact recovery of `PaperLib.Matrix.observerCompanion k *ᵥ x` at `α = 0`, and degree-`α / m` weighted homogeneity.
2. **Implicit positive-degree homogeneous Lyapunov construction** (`ODE.exists_preStageLyapunov`, `ODE.exists_binomial_preStageLyapunov`): for every order `1 ≤ m` and Hurwitz observer gain vector `k : Fin m → ℝ`, there exists an exponent threshold `αBar > 0` such that for all `0 < α < αBar`, the implicit unit-level equation $\langle P_k \Lambda_{V(x)^{-1}}^\alpha x, \Lambda_{V(x)^{-1}}^\alpha x \rangle = 1$ defines a continuous positive-definite function `V : (Fin m → ℝ) → ℝ`, continuously Fréchet differentiable away from the origin with bounded derivative norm on `{x | 1 / 4 ≤ V x}`, satisfying weighted coordinate bounds and superlinear homogeneous dissipation under signal Lipschitz disturbance `L` and measurement noise `η`.

**Main declarations**

- `ODE.preStageWeight`, `ODE.preStageWeight_def`, `ODE.one_le_preStageWeight`, `ODE.preStageWeight_le_two`.
- `ODE.preStageDilate`, `ODE.preStageDilate_def`, `ODE.preStageDilate_apply`, `ODE.preStageDilate_one`, `ODE.preStageDilate_mul`.
- `ODE.preStageField`, `ODE.preStageField_def`, `ODE.preStageField_apply`, `ODE.preStageField_zero_eq_observerCompanion_mulVec`, `ODE.preStageDilate_inv_preStageField`.
- `ODE.preStageErrorField`, `ODE.preStageErrorField_def`, `ODE.preStageErrorField_apply`, `ODE.preStageErrorField_zero_eq_preStageField`.
- `ODE.exists_preStageLyapunov`, `ODE.exists_binomial_preStageLyapunov`.

**Sources**: [Filippov 1988](https://doi.org/10.1007/978-94-015-7793-9), *Differential Equations with Discontinuous Righthand Sides*; [Deimling 1985](https://doi.org/10.1007/978-3-662-00547-7), *Nonlinear Functional Analysis*; [Lu, Liu & Chen 2016](https://doi.org/10.1016/j.neunet.2016.04.011), *A note on finite-time and fixed-time stability*


### Levant Arbitrary-Order Sliding-Mode Differentiator Lyapunov Theory

`PaperLib.Analysis.FixedTimeDifferentiator.LevantDifferentiator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FixedTimeDifferentiator/LevantDifferentiator.lean) · 10 public theorems · 3 definitions · 1,196 lines

Recursive $C^1$ negative-degree homogeneous Lyapunov construction (Cruz-Zavala & Moreno) and noisy homogeneous dissipation for Levant's arbitrary-order sliding-mode differentiator in `ODE`:

1. **Negative-degree homogeneous dilation and set-valued error inclusion** (`ODE.levantDilate`, `ODE.levantErrorField`, `ODE.mem_levantErrorField_scale_inv`): dilation $(\Delta_\rho^{(d)} x)_i = \rho^{d - i} x_i$ (`0 ≤ i < d`), set-valued Levant error inclusion driven by measurement noise sample `n_t` and signal disturbance `|d_y| ≤ L`, and exact degree-`(-1)` scaling invariance.
2. **Recursive $C^1$ homogeneous Lyapunov construction and noisy perturbation bound** (`ODE.exists_levantLyapunov`, `ODE.levant_noiseless_lyapunov_witness`): for every order `1 ≤ m` and disturbance bound `0 ≤ L`, induction on dimension via `ODE.levantIntegral` constructs positive gains `κ : Fin m → ℝ` with `L < κ ⟨m - 1, _⟩` and a globally $C^1$ positive-definite function `V : (Fin m → ℝ) → ℝ` of homogeneity degree `p = 4 m` satisfying weighted coordinate bounds and strict negative-degree homogeneous dissipation `gradV x w ≤ -c₀ * (V x) ^ ((p - 1) / p)` outside an optimal noise sublevel `C_η * η ^ (p / m)`.

**Main declarations**

- `ODE.levantDilate`, `ODE.levantDilate_def`, `ODE.levantDilate_apply`, `ODE.levantDilate_one`, `ODE.levantDilate_mul`.
- `ODE.levantErrorField`, `ODE.levantErrorField_def`, `ODE.mem_levantErrorField_iff`, `ODE.levantErrorField_nonempty`, `ODE.mem_levantErrorField_scale_inv`.
- `ODE.exists_levantLyapunov`, `ODE.levant_noiseless_lyapunov_witness`.

**Sources**: [Filippov 1988](https://doi.org/10.1007/978-94-015-7793-9), *Differential Equations with Discontinuous Righthand Sides*; [Deimling 1985](https://doi.org/10.1007/978-3-662-00547-7), *Nonlinear Functional Analysis*; [Lu, Liu & Chen 2016](https://doi.org/10.1016/j.neunet.2016.04.011), *A note on finite-time and fixed-time stability*


### Unconditional First-Order Uniform Differentiator Theory and Gain Sharpness

`PaperLib.Analysis.FixedTimeDifferentiator.OrderOne` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FixedTimeDifferentiator/OrderOne.lean) · 23 public theorems · 8 definitions · 1,492 lines

Complete first-order (`m = 1`) existence, uniform noisy accuracy, noiseless exact fixed-time convergence, and gain-sharpness counterexamples for the Angulo–Moreno–Fridman uniform differentiator in `ODE`:

1. **First-order inclusion characterization, pre-stage radius, and uniform settling horizon** (`ODE.mem_uniformDifferentiatorField_one_iff`, `ODE.orderOnePreStageRadius`, `ODE.orderOneSettlingTime`, `ODE.lt_orderOneSettlingTime`): explicit pre-stage compression radius $R_u = \max\bigl((2 L / k_1)^{1/(1 + \alpha)},\, (\alpha k_1 T_u / 2)^{-1/\alpha}\bigr)$ and initial-state- and noise-independent settling horizon $T_* = T_u + (R_u + 1) / (\kappa_1 - L) > T_u$.
2. **Global Filippov existence for $m = 1$** (`ODE.exists_isUniformDifferentiatorSol_one`, `ODE.exists_isUniformDifferentiatorSol_one_noiseless`): for every $L$-Lipschitz signal $y$, bounded Lebesgue-measurable noise $n$ (`|n t| ≤ η` on `[0, ∞)`), and initial state `z₀ : Fin 1 → ℝ`, global forward Filippov solutions exist on `[0, ∞)` by clamped Carathéodory integration on `[0, Tu]` concatenated with Lipschitz-regularized Arzelà–Ascoli compactness on `[Tu, ∞)`.
3. **Uniform noisy $\eta$-accuracy and noiseless exact convergence** (`ODE.abs_sub_le_add_orderOnePreStageRadius_at_switch`, `ODE.abs_sub_le_of_isUniformDifferentiatorSol_one`, `ODE.eq_of_isUniformDifferentiatorSol_one_noiseless`): deadzone quadratic Lyapunov analysis of $w(t) = \frac{1}{2}\max(0, |z_1(t) - y(t)| - \eta)^2$ proves $|z_1(T_u) - y(T_u)| \le \eta + R_u$ at the switching instant and $|z_1(t) - y(t)| \le \eta$ for all $t \ge T_*$ (reducing to $z_1(t) = y(t)$ when $n = 0$).
4. **First-order gain-sharpness counterexamples** (`ODE.error_le_of_lt_lipschitz_one`, `ODE.tendsto_atBot_error_of_lt_lipschitz_one`, `ODE.not_exists_settling_of_lt_lipschitz_one`, `ODE.zeroPreStageTrajectory`, `ODE.isUniformDifferentiatorSol_zeroPreStageTrajectory`, `ODE.eq_zeroPreStageTrajectory_of_isUniformDifferentiatorSol`, `ODE.zeroPreStageTrajectory_ne_zero_of_lt`, `ODE.not_exists_uniform_settling_zero_prestage_one`): divergence to $-\infty$ against $y(t) = L t$ when $0 < \kappa_1 < L$, and exact linear growth $T_u + |z_1(0)| / \kappa_1$ of the settling time when $k_1 = 0$.

**Main declarations**

- `ODE.mem_uniformDifferentiatorField_one_iff`, `ODE.orderOnePreStageRadius`, `ODE.orderOnePreStageRadius_def`, `ODE.orderOnePreStageRadius_pos`, `ODE.orderOnePreStageRadius_nonneg`, `ODE.orderOneSettlingTime`, `ODE.orderOneSettlingTime_def`, `ODE.lt_orderOneSettlingTime`, `ODE.orderOneSettlingTime_pos`, `ODE.exists_isUniformDifferentiatorSol_one`, `ODE.exists_isUniformDifferentiatorSol_one_noiseless`, `ODE.abs_sub_le_add_orderOnePreStageRadius_at_switch`, `ODE.abs_sub_le_of_isUniformDifferentiatorSol_one`, `ODE.eq_of_isUniformDifferentiatorSol_one_noiseless`, `ODE.error_le_of_lt_lipschitz_one`, `ODE.tendsto_atBot_error_of_lt_lipschitz_one`, `ODE.not_exists_settling_of_lt_lipschitz_one`, `ODE.zeroPreStageTrajectory`, `ODE.zeroPreStageTrajectory_def`, `ODE.zeroPreStageTrajectory_apply`, `ODE.zeroPreStageTrajectory_zero`, `ODE.isUniformDifferentiatorSol_zeroPreStageTrajectory`, `ODE.eq_zeroPreStageTrajectory_of_isUniformDifferentiatorSol`, `ODE.zeroPreStageTrajectory_ne_zero_of_lt`, `ODE.zeroPreStageTrajectory_eq_zero_of_ge`, `ODE.not_exists_uniform_settling_zero_prestage_one`.

**Sources**: [Filippov 1988](https://doi.org/10.1007/978-94-015-7793-9), *Differential Equations with Discontinuous Righthand Sides*; [Deimling 1985](https://doi.org/10.1007/978-3-662-00547-7), *Nonlinear Functional Analysis*; [Lu, Liu & Chen 2016](https://doi.org/10.1016/j.neunet.2016.04.011), *A note on finite-time and fixed-time stability*


### Post-Stage Finite-Time Settling and Optimal Noisy Accuracy

`PaperLib.Analysis.FixedTimeDifferentiator.PostStageAccuracy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FixedTimeDifferentiator/PostStageAccuracy.lean) · 2 public theorems · 0 definitions · 636 lines

Uniform finite-time settling and optimal $\eta^{(m - i)/m}$ derivative-estimation accuracy on `[Tu, ∞)` for the negative-degree homogeneous Levant sliding-mode post-stage in `ODE`:

1. **Post-stage Lyapunov differential inclusion comparison**: along any post-stage Filippov solution on `[Tu, T]`, the differentiation error `e(t) = z(t) - signalJet m y t` is Lipschitz, `t ↦ V(e(t))` is absolutely continuous for the degree-`4 m` $C^1$ homogeneous Lyapunov function `V` from `ODE.exists_levantLyapunov`, and `e'(s) ∈ ODE.levantErrorField m L κ (n s) (e s)` holds almost everywhere.
2. **Uniform finite-time settling and $\eta^{(m - i)/m}$ accuracy** (`ODE.exists_postStageSolFrom_and_accuracy`, `ODE.exists_postStageSolFrom_noiseless_witness`): integrating the fractional power `(V(e(s))) ^ (1 / (4 m))` outside the optimal noise sublevel proves that every trajectory entering an initial-state-independent box `|e(Tu)_i| ≤ rSwitch η i` at `t = Tu` satisfies `|z t i - y^(i)(t)| ≤ c i * η ^ ((m - i) / m)` for all `t ≥ tConv η > Tu`.

**Main declarations**

- `ODE.exists_postStageSolFrom_and_accuracy`, `ODE.exists_postStageSolFrom_noiseless_witness`.

**Sources**: [Filippov 1988](https://doi.org/10.1007/978-94-015-7793-9), *Differential Equations with Discontinuous Righthand Sides*; [Deimling 1985](https://doi.org/10.1007/978-3-662-00547-7), *Nonlinear Functional Analysis*; [Lu, Liu & Chen 2016](https://doi.org/10.1016/j.neunet.2016.04.011), *A note on finite-time and fixed-time stability*


### Pre-Stage Carathéodory Existence and Uniform Switching-Time Compression

`PaperLib.Analysis.FixedTimeDifferentiator.PreStageCompression` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FixedTimeDifferentiator/PreStageCompression.lean) · 2 public theorems · 2 definitions · 1,090 lines

Global forward Carathéodory existence on `[0, Tu]` and initial-state-independent switching-time compression for the positive-degree homogeneous pre-stage of the Angulo–Moreno–Fridman uniform differentiator in `ODE`:

1. **Clamped Carathéodory existence on `[0, Tu]`** (`ODE.exists_preStageAlphaBar_and_compression`): wrapping the implicit homogeneous Lyapunov function `V` from `ODE.exists_preStageLyapunov` inside the globally $C^1$ deadzone square $U(x) = \frac{1}{2}\max(0, V(x) - \frac{1}{2})^2$ yields an a priori sublevel bound along clamped Carathéodory solutions on `[0, Tu]`, ensuring the clamp never activates and producing unconditional forward solutions from every initial state `z₀ : Fin m → ℝ`.
2. **Initial-state-independent switching-time compression** (`ODE.exists_preStageAlphaBar_and_compression`, `ODE.exists_preStageAlphaBar_noiseless_witness`): superlinear homogeneous dissipation $\dot{V} \le -\frac{c_0}{2} V^{1 + \alpha / m}$ above an explicit signal/noise threshold forces every Filippov solution on `[0, Tu]` into an explicit `z₀`-independent error box `|z Tu i - y^(i)(Tu)| ≤ rSwitch η i` at `t = Tu`.

**Main declarations**

- `ODE.exists_preStageAlphaBar_and_compression`, `ODE.exists_preStageAlphaBar_noiseless_witness`.

**Sources**: [Filippov 1988](https://doi.org/10.1007/978-94-015-7793-9), *Differential Equations with Discontinuous Righthand Sides*; [Deimling 1985](https://doi.org/10.1007/978-3-662-00547-7), *Nonlinear Functional Analysis*; [Lu, Liu & Chen 2016](https://doi.org/10.1016/j.neunet.2016.04.011), *A note on finite-time and fixed-time stability*


### Levant Higher-Order Sliding-Mode Filippov Existence and Regularized Nonlinearities

`PaperLib.Analysis.FixedTimeDifferentiator.SlidingModeExistence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FixedTimeDifferentiator/SlidingModeExistence.lean) · 26 public theorems · 4 definitions · 1,393 lines

General analytical regularization tools, compact-interval Arzelà–Ascoli extraction, and finite- and infinite-horizon Filippov existence for the canonical $m$-th order Levant higher-order sliding-mode differentiator differential inclusion in `PaperLib.ODE`, proved under standard Lean axioms:

1. **Regularized sublinear signed powers and saturation signum** (`PaperLib.ODE.regSignedRpow`, `PaperLib.ODE.satSgn`): smoothing the sublinear signed power `PaperLib.ODE.signedRpow q` (`0 < q < 1`) via `u * (max ε |u|) ^ (q - 1)` and the discontinuous signum via piecewise-linear saturation `max (-1) (min 1 (x / ε))` yields globally Lipschitz continuous approximations with uniform `O(ε ^ q)` accuracy and `ε`-independent linear growth.
2. **Compact-interval Arzelà–Ascoli extraction** (`PaperLib.ODE.exists_subseq_tendstoUniformlyOn_Icc`): any sequence of uniformly `M`-Lipschitz curves mapping `[a, b]` into a compact subset `K` of a normed additive commutative group admits a uniformly convergent subsequence whose limit is `M`-Lipschitz and remains in `K`.
3. **Canonical Levant sliding-mode differential inclusion and Filippov existence** (`PaperLib.ODE.levantDifferentiatorField`, `PaperLib.ODE.exists_levantDifferentiatorSolOn`, `PaperLib.ODE.exists_levantDifferentiatorSolFrom`): forward $L^1$-Grönwall bounds on Carathéodory–Lipschitz regularizations, Arzelà–Ascoli extraction, Lebesgue-point slope passing, and unit-step concatenation yield Filippov solutions on compact intervals `[a, b]` and half-lines `[t₀, ∞)` for arbitrary measurable locally bounded inputs `yHat`.
4. **Post-switching bridge to `ODE.uniformDifferentiatorField`** (`PaperLib.ODE.uniformDifferentiatorField_eq_levantDifferentiatorField_of_gt`, `PaperLib.ODE.isNonautDiffInclusionSolOn_uniformDifferentiatorField_of_levant`, `PaperLib.ODE.isNonautDiffInclusionSolFrom_uniformDifferentiatorField_of_levant`): for `t > Tu`, `ODE.uniformDifferentiatorField` coincides with `PaperLib.ODE.levantDifferentiatorField`, lifting Levant Filippov solutions on `[a, b]` (`Tu ≤ a`) and `[Tu, ∞)` directly to `ODE.uniformDifferentiatorField`.

**Main declarations**

- `PaperLib.ODE.regSignedRpow`, `PaperLib.ODE.regSignedRpow_def`, `PaperLib.ODE.continuous_regSignedRpow`, `PaperLib.ODE.regSignedRpow_neg`, `PaperLib.ODE.regSignedRpow_eq_signedRpow_of_le`, `PaperLib.ODE.abs_regSignedRpow_sub_signedRpow_le`, `PaperLib.ODE.abs_regSignedRpow_le_abs_add_one`, `PaperLib.ODE.abs_regSignedRpow_sub_le`, `PaperLib.ODE.lipschitzWith_regSignedRpow`.
- `PaperLib.ODE.satSgn`, `PaperLib.ODE.satSgn_def`, `PaperLib.ODE.continuous_satSgn`, `PaperLib.ODE.abs_satSgn_le_one`, `PaperLib.ODE.satSgn_neg`, `PaperLib.ODE.satSgn_eq_one_of_le`, `PaperLib.ODE.satSgn_eq_neg_one_of_le`, `PaperLib.ODE.abs_satSgn_sub_le`, `PaperLib.ODE.lipschitzWith_satSgn`.
- `PaperLib.ODE.exists_subseq_tendstoUniformlyOn_Icc`.
- `PaperLib.ODE.levantDifferentiatorField`, `PaperLib.ODE.levantDifferentiatorField_def`, `PaperLib.ODE.mem_levantDifferentiatorField_iff`, `PaperLib.ODE.levantDifferentiatorField_nonempty`, `PaperLib.ODE.convex_levantDifferentiatorField`, `PaperLib.ODE.exists_levantDifferentiatorSolOn`, `PaperLib.ODE.exists_levantDifferentiatorSolFrom`.
- `PaperLib.ODE.uniformDifferentiatorField_eq_levantDifferentiatorField_of_gt`, `PaperLib.ODE.isNonautDiffInclusionSolOn_uniformDifferentiatorField_of_levant`, `PaperLib.ODE.isNonautDiffInclusionSolFrom_uniformDifferentiatorField_of_levant`.

**Sources**: [Filippov 1988](https://doi.org/10.1007/978-94-015-7793-9), *Differential Equations with Discontinuous Righthand Sides*; [Deimling 1985](https://doi.org/10.1007/978-3-662-00547-7), *Nonlinear Functional Analysis*; [Lu, Liu & Chen 2016](https://doi.org/10.1016/j.neunet.2016.04.011), *A note on finite-time and fixed-time stability*


