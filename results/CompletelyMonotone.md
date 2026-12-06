# Completely Monotone

Area `PaperLib.Analysis.CompletelyMonotone` of DeepMind's PaperLib: 19 modules, 689 public theorems, 66 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BergDuran` | 35 | Subordinator Potential Measures and Berg–Durán Reciprocity |
| `GeneralizedStieltjes` | 53 | Generalized Stieltjes Functions, Slit-Plane Extensions, and Scaling |
| `GeometricMean` | 5 | Geometric Means and Power Rescalings of Complete Bernstein Functions |
| `HankelKernel` | 43 | Additive Hankel Kernels, Logarithmic Convexity, and Turán–Fink Inequalities |
| `HarmonicKernel` | 49 | Harmonic Kernels, Harmonic Transforms, and Bernstein Representation |
| `HausdorffMoment` | 77 | Completely Monotone Sequences and the Hausdorff Moment Theorem |
| `Hyperbolic` | 46 | Hyperbolically Completely Monotone Functions and Hyperbolic Bessel Kernels |
| `HyperbolicLaplace` | 2 | Complex Hyperbolic Bessel–Laplace Transforms and Thorin–Bernstein Criterion |
| `LogCompletelyMonotone` | 25 | Logarithmically Completely Monotone and Horn–Bernstein Functions |
| `LogMonotoneLimit` | 4 | Pointwise Limit Closure of Logarithmically Completely Monotone Functions |
| `Logarithmic` | 69 | Logarithmically Completely Monotone and Logarithmically Absolutely Monotone Functions |
| `PostWidder` | 24 | Laplace Boundary Asymptotics, All-Order Moments, and Widder–Feller Inversion |
| `Schoenberg` | 64 | Conditionally Negative-Definite Kernels and Schoenberg's Theorems |
| `SectorialStieltjes` | 63 | Complex Herglotz–Nevanlinna Stieltjes Transforms and Sectorial Pick Subclasses |
| `SteutelKristiansen` | 6 | Steutel–Kristiansen Inclusion $\mathcal{S}_2 \setminus \{0\} \subseteq \mathcal{LCM}$ |
| `StieltjesBoundary` | 1 | Stieltjes–Perron Boundary Density Recovery on the Complex Slit Plane |
| `StieltjesClosure` | 19 | Closure, Composition, Bounded Duality, and Limit Properties of Stieltjes and CBFs |
| `Subordination` | 37 | Bochner Subordination of Contraction Semigroups and Phillips' Generator Theorem |
| `ThorinBernstein` | 67 | Thorin–Bernstein Functions and the Strict Bernstein Hierarchy |

### Subordinator Potential Measures and Berg–Durán Reciprocity

`PaperLib.Analysis.CompletelyMonotone.BergDuran` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CompletelyMonotone/BergDuran.lean) · 35 public theorems · 4 definitions · 694 lines

Flags: 1 formalization caveat

This module constructs the subordinator potential measure of a Bernstein function on `ℝ≥0` and `unitInterval`, establishes the Berg–Durán harmonic reciprocal measure for finite Borel measures on `[0, 1]`, and proves the Berg–Durán reciprocity theorems on completely monotone sequences and on the closed complex right half-plane:

1. **Subordinator potential measure**: `HarmonicMoment.measurable_subordinatorMeasure` and `HarmonicMoment.bernsteinPotentialMeasure` (mixing `subordinatorMeasure f t` against `TauCeti.nnvolume`), `HarmonicMoment.lintegral_bernsteinPotentialMeasure`, Laplace representation `HarmonicMoment.representsLaplaceOnIoi_bernsteinPotentialMeasure` of `(f s)⁻¹` on `(0, ∞)` when `∀ s > 0, 0 < f s`, and pushforward `HarmonicMoment.unitIntervalPotentialMeasure` along `HarmonicMoment.expNegUnitInterval` with Mellin moment formula `∫ t, (t : ℝ) ^ s ∂_ = (f s)⁻¹`.
2. **Berg–Durán harmonic reciprocal measure**: `HarmonicMoment.harmonicReciprocalMeasure ν` (equal to `0` when `ν = 0`, and density `(t : ℝ)` against `unitIntervalPotentialMeasure (harmonicBernsteinTransform ν)` otherwise), with finiteness and total mass `(ν.real Set.univ)⁻¹`, zero origin mass `harmonicReciprocalMeasure ν {0} = 0`, Mellin moments `(harmonicBernsteinTransform ν (s + 1))⁻¹` for `s ≥ 0`, and Hausdorff representation of `(∑ k ∈ Finset.range (n + 1), ∫ t, t ^ k ∂ν)⁻¹` (and of `n ↦ (∑ k ∈ Finset.range (n + 1), a k)⁻¹` for completely monotone sequences `a`).
3. **Right-half-plane reciprocity identity**: for every nonzero finite Borel measure `ν` on `unitInterval` and every `z : ℂ` with `0 ≤ z.re`, `harmonicMomentTransform ν z * ∫ t, (t : ℂ) ^ z ∂(harmonicReciprocalMeasure ν) = 1`, proved on `{z : ℂ | 0 < z.re}` by holomorphicity and the identity theorem, then extended to `{z : ℂ | 0 ≤ z.re}` by dominated convergence along `z + 1 / (n + 1)`.
4. **Positive and negative witnesses**: `harmonicReciprocalMeasure (Measure.dirac 1) = volume`, `harmonicReciprocalMeasure (Measure.dirac 0) = Measure.dirac 1`, `harmonicReciprocalMeasure 0 = 0`, failure of reciprocity at `ν = 0`, and boundary discontinuity of `harmonicBernsteinKernel 0`.

**Main declarations**

- `HarmonicMoment.expNegUnitInterval`, `HarmonicMoment.measurable_subordinatorMeasure`, `HarmonicMoment.measurable_subordinatorMeasure_apply`, `HarmonicMoment.bernsteinPotentialMeasure`, `HarmonicMoment.lintegral_bernsteinPotentialMeasure`, `HarmonicMoment.representsLaplaceOnIoi_bernsteinPotentialMeasure`, `HarmonicMoment.unitIntervalPotentialMeasure`, `HarmonicMoment.unitIntervalPotentialMeasure_singleton_zero`, `HarmonicMoment.integral_rpow_unitIntervalPotentialMeasure`
- `HarmonicMoment.harmonicReciprocalMeasure`, `HarmonicMoment.isFiniteMeasure_harmonicReciprocalMeasure`, `HarmonicMoment.harmonicReciprocalMeasure_real_univ`, `HarmonicMoment.harmonicReciprocalMeasure_singleton_zero`, `HarmonicMoment.integral_rpow_harmonicReciprocalMeasure`, `HarmonicMoment.representsHausdorffMoment_harmonicReciprocalMeasure`, `HarmonicMoment.isCompletelyMonotoneSeq_inv_sum_range_of_isCompletelyMonotoneSeq`
- `HarmonicMoment.integrable_cpow_harmonicReciprocalMeasure`, `HarmonicMoment.differentiableOn_integral_cpow_harmonicReciprocalMeasure`, `HarmonicMoment.harmonicMomentTransform_mul_integral_cpow_harmonicReciprocalMeasure`
- `HarmonicMoment.harmonicReciprocalMeasure_dirac_one`, `HarmonicMoment.harmonicReciprocalMeasure_dirac_zero`, `HarmonicMoment.harmonicReciprocalMeasure_zero`, `HarmonicMoment.not_harmonicMomentTransform_mul_zero_eq_one`, `HarmonicMoment.not_continuousAt_harmonicBernsteinKernel_zero`, `HarmonicMoment.harmonicReciprocalMeasure_dirac_one_ne_dirac_one`

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for subordinator potential measures of Bernstein functions and Berg-Duran reciprocity. (35 declarations; Bertoin 1999; Akhiezer 2020)

**Sources**: [Bertoin 1999](https://doi.org/10.1007/978-3-540-48115-7_1), *Subordinators: Examples and Applications*; [Akhiezer 2020](https://doi.org/10.1137/1.9781611976397), *The Classical Moment Problem and Some Related Questions in Analysis*; [Schilling, Song & Vondracek 2012](https://doi.org/10.1515/9783110269338), *Bernstein Functions*; [Berg, Christensen & Ressel 1984](https://doi.org/10.1007/978-1-4612-1128-0), *Harmonic Analysis on Semigroups*


### Generalized Stieltjes Functions, Slit-Plane Extensions, and Scaling

`PaperLib.Analysis.CompletelyMonotone.GeneralizedStieltjes` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CompletelyMonotone/GeneralizedStieltjes.lean) · 53 public theorems · 4 definitions · 962 lines

This module develops the theory of generalized Stieltjes functions $\mathcal{S}_\lambda$ of order $\lambda > 0$ on $(0, \infty)$, defined by representations \[ f(t) = c + \int_{[0, \infty)} \frac{\mathrm{d}\mu(x)}{(t + x)^\lambda} \qquad (t > 0), \] where $c \ge 0$ and $\mu$ is a Borel measure on $[0, \infty)$ satisfying the sharp weighted integrability condition $\int_{[0, \infty)} (1 + x)^{-\lambda} \, \mathrm{d}\mu(x) < \infty$. We establish equivalence of $\mathcal{S}_1$ with the classical Stieltjes class $\mathcal{S}$, construct the holomorphic extension to the slit plane $\mathbb{C} \setminus (-\infty, 0]$, prove complete monotonicity on $(0, \infty)$ and differentiation into $\mathcal{S}_{\lambda + 1}$, prove the order-raising inclusion $\mathcal{S}_\lambda \subseteq \mathcal{S}_{\lambda + 1}$ (in particular $\mathcal{S} \subseteq \mathcal{S}_2$), show that derivatives of complete Bernstein functions belong to $\mathcal{S}_2$, establish positive scaling invariance across $\mathcal{S}$, $\mathcal{CBF}$, and $\mathcal{BF}$, and separate $\mathcal{S}_2$ strictly from $\mathcal{S}$ via $t \mapsto (t + 1)^{-2}$.

**Main declarations**

- `CompletelyMonotone.genStieltjesWeight`, `CompletelyMonotone.RepresentsGenStieltjes`, `CompletelyMonotone.IsGenStieltjesFunction`: the weight $x \mapsto ((1 + x)^\lambda)^{-1}$, the representation predicate, and the class $\mathcal{S}_\lambda$.
- `CompletelyMonotone.measurable_genStieltjesWeight`, `CompletelyMonotone.genStieltjesWeight_one_eq_stieltjesWeight`, `CompletelyMonotone.integrable_genStieltjesKernel_of_integrable_weight`, `CompletelyMonotone.isGenStieltjesFunction_const`, `CompletelyMonotone.isGenStieltjesFunction_inv_add_rpow`, `CompletelyMonotone.isGenStieltjesFunction_one_iff_isStieltjesFunction`: weight calculus, basic examples, and equivalence $\mathcal{S}_1 = \mathcal{S}$.
- `CompletelyMonotone.genStieltjesExtension`, `CompletelyMonotone.hasDerivAt_genStieltjesExtension`, `CompletelyMonotone.analyticOnNhd_genStieltjesExtension`, `CompletelyMonotone.genStieltjesExtension_ofReal`, `CompletelyMonotone.IsGenStieltjesFunction.exists_analyticOnNhd_slitPlane`, `CompletelyMonotone.IsGenStieltjesFunction.isCompletelyMonotoneOnIoi`, `CompletelyMonotone.IsGenStieltjesFunction.deriv_neg_div_isGenStieltjesFunction`: holomorphic slit-plane extension, complete monotonicity on $(0, \infty)$, and differentiation into $\mathcal{S}_{\lambda + 1}$.
- `CompletelyMonotone.IsGenStieltjesFunction.add_one`, `TauCeti.IsStieltjesFunction.isGenStieltjesFunction_two`, `TauCeti.IsCompleteBernsteinFunction.deriv_isGenStieltjesFunction_two`: order-raising inclusions $\mathcal{S}_\lambda \subseteq \mathcal{S}_{\lambda + 1}$ and $\mathcal{S} \subseteq \mathcal{S}_2$, and $f' \in \mathcal{S}_2$ for $f \in \mathcal{CBF}$.
- `TauCeti.IsStieltjesFunction.comp_const_mul`, `TauCeti.IsCompleteBernsteinFunction.comp_const_mul`, `TauCeti.IsBernsteinFunction.comp_const_mul`: scaling invariance of Stieltjes, complete Bernstein, and Bernstein functions.
- `CompletelyMonotone.isGenStieltjesFunction_two_inv_add_one_sq`, `CompletelyMonotone.not_isStieltjesFunction_inv_add_one_sq`, `CompletelyMonotone.exists_isGenStieltjesFunction_two_and_not_isStieltjesFunction`: strictness of $\mathcal{S} \subsetneq \mathcal{S}_2$.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for generalized Stieltjes functions, slit-plane analytic extensions, and order scaling. (53 declarations; Kwaśnicki & Mucha 2018; Donoghue 1974)

**Sources**: [Kwaśnicki & Mucha 2018](https://doi.org/10.1007/s00028-018-0444-4), *Extension technique for complete Bernstein functions of the Laplace operator*; [Donoghue 1974](https://doi.org/10.1007/978-3-642-65755-9), *Monotone Matrix Functions and Analytic Continuation*; [Schilling, Song & Vondracek 2012](https://doi.org/10.1515/9783110269338), *Bernstein Functions*; [Akhiezer 2020](https://doi.org/10.1137/1.9781611976397), *The Classical Moment Problem and Some Related Questions in Analysis*


### Geometric Means and Power Rescalings of Complete Bernstein Functions

`PaperLib.Analysis.CompletelyMonotone.GeometricMean` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CompletelyMonotone/GeometricMean.lean) · 5 public theorems · 1 definitions · 543 lines

This module establishes closure properties of complete Bernstein functions under shifted fractional powers, weighted geometric means, and fractional power rescalings: if $f, g : \mathbb{R} \to \mathbb{R}$ are complete Bernstein functions, $c \ge 0$, $\gamma, \theta \in [0, 1]$, and $\varepsilon \in (0, 1]$, then $s \mapsto (s + c)^\gamma$, $s \mapsto f(s)^\theta g(s)^{1-\theta}$, and $s \mapsto f(s^\varepsilon)^{1/\varepsilon}$ are complete Bernstein functions.

**Main declarations**

- `CompletelyMonotone.isCompleteBernsteinFunction_add_const_rpow`: $s \mapsto (s + c)^\gamma$ is a complete Bernstein function for $0 \le c$ and $0 \le \gamma \le 1$.
- `TauCeti.IsCompleteBernsteinFunction.rpow_mul_rpow`: the weighted geometric mean $s \mapsto f(s)^\theta g(s)^{1-\theta}$ of two complete Bernstein functions with $0 \le \theta \le 1$ is a complete Bernstein function.
- `TauCeti.IsCompleteBernsteinFunction.comp_rpow_rpow_inv`: the power-rescaled composition $s \mapsto f(s^\varepsilon)^{1/\varepsilon}$ of a complete Bernstein function with $0 < \varepsilon \le 1$ is a complete Bernstein function.
- `CompletelyMonotone.exists_nonconst_rpow_mul_rpow`, `CompletelyMonotone.not_isCompleteBernsteinFunction_sq`: non-trivial witness and exponent-range sharpness.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for geometric means and power rescaling closure of complete Bernstein functions. (5 declarations; Guo & Qi 2014; Kwaśnicki & Mucha 2018)

**Sources**: [Guo & Qi 2014](https://doi.org/10.1007/s13370-014-0279-2), *On the degree of the weighted geometric mean as a complete Bernstein function*; [Kwaśnicki & Mucha 2018](https://doi.org/10.1007/s00028-018-0444-4), *Extension technique for complete Bernstein functions of the Laplace operator*; [Schilling, Song & Vondracek 2012](https://doi.org/10.1515/9783110269338), *Bernstein Functions*; [Berg, Christensen & Ressel 1984](https://doi.org/10.1007/978-1-4612-1128-0), *Harmonic Analysis on Semigroups*


### Additive Hankel Kernels, Logarithmic Convexity, and Turán–Fink Inequalities

`PaperLib.Analysis.CompletelyMonotone.HankelKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CompletelyMonotone/HankelKernel.lean) · 43 public theorems · 1 definitions · 934 lines

This module establishes four structural results for completely monotone functions on `(0, ∞)` and `[0, ∞)`:

1. **Strict positivity dichotomy**: a function completely monotone on `(0, ∞)` that vanishes at some `t₀ > 0` vanishes on all of `(0, ∞)` (and on `[0, ∞)` when continuous on `[0, ∞)`), yielding `(∀ t > 0, f t = 0) ∨ (∀ t > 0, 0 < f t)`.
2. **Bounded additive Hankel characterizations**: `TauCeti.additiveHankelKernel` `(t, u) ↦ f (t + u)` on `ℝ≥0` characterizes `TauCeti.IsDifferenceCompletelyMonotone` when paired with boundedness on `[0, ∞)`, and characterizes `TauCeti.IsContinuousCompletelyMonotoneOnIoi` when further paired with right-continuity at `0`. Moreover, every difference-completely monotone function on `[0, ∞)` is automatically smooth and completely monotone on `(0, ∞)`.
3. **Sharpness counterexamples**: `Real.exp` shows boundedness cannot be omitted in the Hankel criterion, while `Set.indicator {0} 1` shows right-continuity at `0` cannot be omitted for the closed-half-line upgrade.
4. **Multiplicative/logarithmic convexity and Turán–Fink inequalities**: Hölder's inequality on Laplace representations yields `f ((1 - θ) * s + θ * t) ≤ f s ^ (1 - θ) * f t ^ θ`, midpoint bounds `f ((s + t) / 2) ^ 2 ≤ f s * f t`, convexity of `t ↦ Real.log (f t)` when `f` is not identically zero, and `(iteratedDeriv (n + 1) f t) ^ 2 ≤ iteratedDeriv n f t * iteratedDeriv (n + 2) f t`.

**Main declarations**

- `TauCeti.IsCompletelyMonotoneOnIoi.eq_zero_of_eq_zero`, `TauCeti.IsCompletelyMonotoneOnIoi.pos_of_ne_zero`, `TauCeti.IsCompletelyMonotoneOnIoi.eq_zero_or_forall_pos`, `TauCeti.IsContinuousCompletelyMonotoneOnIoi.eq_zero_of_eq_zero`, `TauCeti.IsContinuousCompletelyMonotoneOnIoi.eq_zero_or_forall_pos`: strict positivity dichotomy on `(0, ∞)` and `[0, ∞)`.
- `TauCeti.additiveHankelKernel`, `TauCeti.additiveHankelKernel_def`, `TauCeti.additiveHankelKernel_apply`, `TauCeti.isPositiveDefinite_ofReal_iff_posSemidef_additiveHankelKernel`, `TauCeti.posSemidef_additiveHankelKernel_iff_real_sum`: the additive Hankel kernel on `ℝ≥0` and equivalence of complex and real quadratic forms.
- `TauCeti.IsDifferenceCompletelyMonotone.continuousOn_Ioi`, `TauCeti.IsDifferenceCompletelyMonotone.isCompletelyMonotoneOnIoi`, `TauCeti.isDifferenceCompletelyMonotone_iff_bdd_and_posSemidef`, `TauCeti.isContinuousCompletelyMonotoneOnIoi_iff_posSemidef`: interior regularity and bounded additive Hankel kernel characterizations.
- `TauCeti.sharpness_additiveHankelKernel_exp`, `TauCeti.sharpness_additiveHankelKernel_indicator_zero_one`, `TauCeti.not_posSemidef_additiveHankelKernel_neg_one`: sharpness and non-tautology witnesses.
- `TauCeti.IsCompletelyMonotoneOnIoi.apply_combo_le_rpow_mul_rpow`, `TauCeti.IsCompletelyMonotoneOnIoi.sq_apply_midpoint_le`, `TauCeti.IsContinuousCompletelyMonotoneOnIoi.apply_combo_le_rpow_mul_rpow`, `TauCeti.IsContinuousCompletelyMonotoneOnIoi.sq_apply_midpoint_le`, `TauCeti.IsCompletelyMonotoneOnIoi.convexOn_log`, `TauCeti.IsContinuousCompletelyMonotoneOnIoi.convexOn_log`: multiplicative and logarithmic convexity on `(0, ∞)` and `[0, ∞)`.
- `TauCeti.IsCompletelyMonotoneOnIoi.sq_deriv_le_mul_iteratedDeriv_two`, `TauCeti.IsCompletelyMonotoneOnIoi.sq_iteratedDeriv_succ_le`, `TauCeti.IsCompletelyMonotone.sq_derivWithin_le_mul_iteratedDerivWithin_two`, `TauCeti.IsCompletelyMonotone.sq_iteratedDerivWithin_succ_le`: Turán–Fink iterated derivative inequalities on `(0, ∞)` and `[0, ∞)`.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for additive Hankel kernels, logarithmic convexity, and Turan-Fink inequalities for completely monotone functions. (43 declarations; Doetsch 1974; Bernstein 1929; Hausdorff 1921)

**Sources**: [Doetsch 1974](https://doi.org/10.1007/978-3-642-65690-3), *Introduction to the Theory and Application of the Laplace Transformation*; [Bernstein 1929](https://doi.org/10.1007/bf02547400), *Sur les fonctions absolument monotones*; [Hausdorff 1921](https://doi.org/10.1007/bf01378337), *Summationsmethoden und Momentfolgen. I*; [Schilling, Song & Vondracek 2012](https://doi.org/10.1515/9783110269338), *Bernstein Functions*; [Berg, Christensen & Ressel 1984](https://doi.org/10.1007/978-1-4612-1128-0), *Harmonic Analysis on Semigroups*


### Harmonic Kernels, Harmonic Transforms, and Bernstein Representation

`PaperLib.Analysis.CompletelyMonotone.HarmonicKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CompletelyMonotone/HarmonicKernel.lean) · 49 public theorems · 5 definitions · 890 lines

This module develops the real and complex harmonic kernels on `[0, 1]` and the associated harmonic Bernstein and harmonic moment transforms of finite Borel measures on `unitInterval`:

1. **Harmonic-number kernels (totalization-guarded)**: `HarmonicMoment.harmonicBernsteinKernel` and `HarmonicMoment.harmonicMomentKernel`, guarding the removable singularities at `t = 0` and `t = 1` so that `harmonicBernsteinKernel 0 t = if t = 0 then 1 else 0`, `harmonicBernsteinKernel 1 t = 1`, and `harmonicMomentKernel 0 t = 1`.
2. **Kernel estimates and calculus**: nonnegativity, uniform upper bounds, monotonicity in `s`, continuity on `[0, 1]` for `s > 0`, and measurability of `harmonicBernsteinKernel`; FTC uniform bound `‖harmonicMomentKernel z t‖ ≤ ‖z + 1‖` on `{z : ℂ | 0 ≤ z.re} × [0, 1]` via `intervalIntegral.integral_cpow`, complex derivative formula on `{z : ℂ | 0 < z.re}`, and uniform derivative bound `‖deriv (fun w : ℂ ↦ harmonicMomentKernel w t) z‖ ≤ 1`.
3. **Harmonic transforms and Lévy–Khintchine theorem**: `HarmonicMoment.harmonicBernsteinTransform` and `HarmonicMoment.harmonicMomentTransform`, integrability, real-to-complex bridge, evaluation at `0`, `1`, and natural numbers, explicit construction of the Lévy measure `HarmonicMoment.harmonicLevyMeasure` proving `HarmonicMoment.isBernsteinFunction_harmonicBernsteinTransform`, strict positivity dichotomy on `(0, ∞)` for nonzero measures, half-step concavity inequality, holomorphicity on `{z : ℂ | 0 < z.re}`, and continuity on `{z : ℂ | 0 ≤ z.re}`.

**Main declarations**

- `HarmonicMoment.harmonicBernsteinKernel`, `HarmonicMoment.harmonicBernsteinKernel_def`, `HarmonicMoment.harmonicBernsteinKernel_natCast_add_one`, `HarmonicMoment.harmonicBernsteinKernel_nonneg`, `HarmonicMoment.harmonicBernsteinKernel_le_of_mem_Icc`, `HarmonicMoment.harmonicBernsteinKernel_monotoneOn`, `HarmonicMoment.continuousOn_harmonicBernsteinKernel_Icc`, `HarmonicMoment.measurable_harmonicBernsteinKernel`
- `HarmonicMoment.harmonicMomentKernel`, `HarmonicMoment.harmonicMomentKernel_def`, `HarmonicMoment.harmonicMomentKernel_natCast`, `HarmonicMoment.harmonicMomentKernel_ofReal`, `HarmonicMoment.norm_harmonicMomentKernel_le`, `HarmonicMoment.hasDerivAt_harmonicMomentKernel`, `HarmonicMoment.norm_deriv_harmonicMomentKernel_le`
- `HarmonicMoment.harmonicBernsteinTransform`, `HarmonicMoment.harmonicMomentTransform`, `HarmonicMoment.harmonicLevyMeasure`, `HarmonicMoment.isBernsteinLevyMeasure_harmonicLevyMeasure`, `HarmonicMoment.harmonicBernsteinTransform_eq_bernsteinLevyKhintchineExponent`, `HarmonicMoment.isBernsteinFunction_harmonicBernsteinTransform`, `HarmonicMoment.harmonicBernsteinTransform_pos`, `HarmonicMoment.harmonicBernsteinTransform_add_half_le_two_mul`, `HarmonicMoment.differentiableOn_harmonicMomentTransform`, `HarmonicMoment.continuousOn_harmonicMomentTransform`

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for harmonic kernels, harmonic transforms, and Bernstein integral representations on the unit interval. (49 declarations; Berg, Christensen & Ressel 1984; Bertoin 1999)

**Sources**: [Berg, Christensen & Ressel 1984](https://doi.org/10.1007/978-1-4612-1128-0), *Harmonic Analysis on Semigroups*; [Bertoin 1999](https://doi.org/10.1007/978-3-540-48115-7_1), *Subordinators: Examples and Applications*; [Schilling, Song & Vondracek 2012](https://doi.org/10.1515/9783110269338), *Bernstein Functions*; [Akhiezer 2020](https://doi.org/10.1137/1.9781611976397), *The Classical Moment Problem and Some Related Questions in Analysis*


### Completely Monotone Sequences and the Hausdorff Moment Theorem

`PaperLib.Analysis.CompletelyMonotone.HausdorffMoment` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CompletelyMonotone/HausdorffMoment.lean) · 77 public theorems · 4 definitions · 951 lines

Flags: 1 formalization caveat

This module develops completely monotone real sequences `a : ℕ → ℝ` and proves Hausdorff's moment theorem characterizing them as the power-moment sequences of finite (unique and regular) Borel measures on the compact unit interval `[0, 1]` (`unitInterval`):

1. `TauCeti.IsCompletelyMonotoneSeq` via iterated unit-step forward differences and `TauCeti.RepresentsHausdorffMoment` for finite Borel measures on `unitInterval`, with cone operations, Dirac representations, and moment-determinacy (`RepresentsHausdorffMoment.unique`).
2. Alternating binomial-sum characterization `TauCeti.isCompletelyMonotoneSeq_iff_alternating_sum`, order bounds, cone/shift closure, signed discrete Leibniz rule `TauCeti.neg_one_pow_mul_fwdDiff_iter_mul_eq_sum`, product/power closure, geometric and origin-atom sequences, and half-line restriction bridges.
3. The `ℝ`-linear map `TauCeti.hausdorffPolyFunctional` (`X ^ n ↦ a n`), evaluation on `bernsteinPolynomial ℝ m j`, exact monomial expansion `TauCeti.X_pow_eq_sum_bernsteinPolynomial`, positivity `TauCeti.hausdorffPolyFunctional_nonneg_of_eval_nonneg`, and uniform norm bound `TauCeti.abs_hausdorffPolyFunctional_le`.
4. `TauCeti.hausdorff_moment`, `TauCeti.hausdorff_moment_existsUnique`, the canonical regular measure `TauCeti.hausdorffMeasure`, its algebraic/atomic API, and the Bernstein-measure pushforward bridge `TauCeti.hausdorffMeasure_natCast_eq_map_bernsteinMeasure` with `TauCeti.hausdorffMeasure_natCast_singleton_zero`.
5. Lebesgue measure on `unitInterval` representing `n ↦ ((n : ℝ) + 1)⁻¹`, and negative witnesses `n ↦ (n : ℝ)` and `n ↦ (2 : ℝ) ^ n`.

**Main declarations**

- `TauCeti.IsCompletelyMonotoneSeq`, `TauCeti.isCompletelyMonotoneSeq_iff`, `TauCeti.isCompletelyMonotoneSeq_iff_alternating_sum`
- `TauCeti.RepresentsHausdorffMoment`, `TauCeti.RepresentsHausdorffMoment.unique`, `TauCeti.RepresentsHausdorffMoment.regular`
- `TauCeti.neg_one_pow_mul_fwdDiff_iter_mul_eq_sum`, `TauCeti.IsCompletelyMonotoneSeq.mul`, `TauCeti.IsDifferenceCompletelyMonotone.isCompletelyMonotoneSeq_natCast`, `TauCeti.IsContinuousCompletelyMonotoneOnIoi.isCompletelyMonotoneSeq_natCast`
- `TauCeti.hausdorffPolyFunctional`, `TauCeti.hausdorffPolyFunctional_bernsteinPolynomial`, `TauCeti.X_pow_eq_sum_bernsteinPolynomial`, `TauCeti.hausdorffPolyFunctional_nonneg_of_eval_nonneg`, `TauCeti.abs_hausdorffPolyFunctional_le`
- `TauCeti.exists_representsHausdorffMoment_of_isCompletelyMonotoneSeq`, `TauCeti.hausdorff_moment`, `TauCeti.hausdorff_moment_existsUnique`, `TauCeti.hausdorffMeasure`, `TauCeti.hausdorffMeasure_natCast_eq_map_bernsteinMeasure`, `TauCeti.hausdorffMeasure_natCast_singleton_zero`
- `TauCeti.representsHausdorffMoment_volume`, `TauCeti.isCompletelyMonotoneSeq_inv_add_one`, `TauCeti.not_isCompletelyMonotoneSeq_natCast`, `TauCeti.not_isCompletelyMonotoneSeq_two_pow`

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for completely monotone sequences and the Hausdorff moment representation theorem. (77 declarations; Hausdorff 1921; Hausdorff 1921; Bernstein 1929)

**Sources**: [Hausdorff 1921](https://doi.org/10.1007/bf01378337), *Summationsmethoden und Momentfolgen. I*; [Hausdorff 1921](https://doi.org/10.1007/bf01279032), *Summationsmethoden und Momentfolgen. II*; [Bernstein 1929](https://doi.org/10.1007/bf02547400), *Sur les fonctions absolument monotones*; [Akhiezer 2020](https://doi.org/10.1137/1.9781611976397), *The Classical Moment Problem and Some Related Questions in Analysis*; [Krein & Nudelman 1977](https://doi.org/10.1090/mmono/050), *The Markov Moment Problem and Extremal Problems*


### Hyperbolically Completely Monotone Functions and Hyperbolic Bessel Kernels

`PaperLib.Analysis.CompletelyMonotone.Hyperbolic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CompletelyMonotone/Hyperbolic.lean) · 46 public theorems · 5 definitions · 549 lines

Flags: 1 formalization caveat

This module develops the real-variable theory of hyperbolically completely monotone (HCM) functions on `(0, ∞)`, establishes elementary HCM families and positive/negative witnesses, and constructs the hyperbolic Bessel–Laplace integral kernel, measure, moments, and real Laplace representation. For the complex right-half-plane extension and the sector-analytic Strong-HCM to Thorin–Bernstein theorem, see `PaperLib.Analysis.CompletelyMonotone.HyperbolicLaplace`.

**Main declarations**

- `TauCeti.hyperbolicFactor`, `TauCeti.hyperbolicProd`, `TauCeti.IsHyperbolicallyCompletelyMonotone`: hyperbolic factor $v(w) = (w + \sqrt{w^2 - 4})/2$, hyperbolic product $H_f(u, w) = f(u v(w)) f(u / v(w))$, and HCM predicate with closure lemmas.
- `TauCeti.isHyperbolicallyCompletelyMonotone_const`, `_rpow`, `_exp_neg_mul`, `_exp_neg_div`, `_add_rpow_neg`, `_exp_neg_id`, `TauCeti.not_isHyperbolicallyCompletelyMonotone_one_add_log_sq`: elementary HCM families and positive/negative witnesses.
- `TauCeti.integral_exp_neg_hyperbolic_div`, `TauCeti.exp_neg_mul_sqrt_eq_integral_rpow_exp`, `TauCeti.hyperbolicBesselKernel`, `TauCeti.hyperbolicBesselMeasure`, `TauCeti.integrableOn_pow_mul_exp_neg_add_inv_div`, `TauCeti.integrableOn_pow_mul_hyperbolicBesselKernel`, `TauCeti.integrable_pow_hyperbolicBesselMeasure`, `TauCeti.integral_exp_neg_sqrt_hyperbolic_eq_laplace`, `TauCeti.isCompletelyMonotone_integral_exp_neg_sqrt_hyperbolic`, `TauCeti.representsLaplace_hyperbolicBesselMeasure`, `TauCeti.exists_representsLaplace_hyperbolicKernel`: hyperbolic Bessel–Laplace kernel, measure, polynomial moments, and real Laplace representations.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for hyperbolically completely monotone functions and hyperbolic Bessel-Laplace kernels. (46 declarations; James, Roynette & Yor 2008; Bernstein 1929; Doetsch 1974)

**Sources**: [James, Roynette & Yor 2008](https://doi.org/10.1214/07-ps118), *Generalized Gamma Convolutions, Dirichlet means, Thorin measures, with explicit examples*; [Bernstein 1929](https://doi.org/10.1007/bf02547400), *Sur les fonctions absolument monotones*; [Doetsch 1974](https://doi.org/10.1007/978-3-642-65690-3), *Introduction to the Theory and Application of the Laplace Transformation*; [Bondesson 1992](https://doi.org/10.1007/978-1-4612-2948-3), *Generalized Gamma Convolutions and Related Classes of Distributions and Densities*; [Schilling, Song & Vondracek 2012](https://doi.org/10.1515/9783110269338), *Bernstein Functions*


### Complex Hyperbolic Bessel–Laplace Transforms and Thorin–Bernstein Criterion

`PaperLib.Analysis.CompletelyMonotone.HyperbolicLaplace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CompletelyMonotone/HyperbolicLaplace.lean) · 2 public theorems · 2 definitions · 1,368 lines

This module extends the hyperbolic Bessel–Laplace representation from `PaperLib.Analysis.CompletelyMonotone.Hyperbolic` to the open right half-plane `{v : ℂ | 0 < v.re}`, and proves the sector-analytic Strong-HCM to Thorin–Bernstein theorem via Cauchy contour rotation, hyperbolic change of variables, and the Pick characterization of complete Bernstein functions.

**Main declarations**

- `HyperbolicLaplace.integral_cexp_neg_hyperbolic_div_eq_integral_hyperbolicBesselMeasure`: complex-analytic extension of the hyperbolic Bessel Laplace representation to `{v : ℂ | 0 < v.re}`.
- `HyperbolicLaplace.isThorinBernsteinFunction_neg_log_laplace_of_sector_hyperbolic_laplace`: the sector-analytic Strong-HCM to Thorin–Bernstein theorem.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for complex hyperbolic Bessel-Laplace transforms and Thorin-Bernstein characterization. (2 declarations; Schilling, Song & Vondracek 2012; James, Roynette & Yor 2008)

**Sources**: [Schilling, Song & Vondracek 2012](https://doi.org/10.1515/9783110269338), *Bernstein Functions*; [James, Roynette & Yor 2008](https://doi.org/10.1214/07-ps118), *Generalized Gamma Convolutions, Dirichlet means, Thorin measures, with explicit examples*; [Bondesson 1992](https://doi.org/10.1007/978-1-4612-2948-3), *Generalized Gamma Convolutions and Related Classes of Distributions and Densities*; [Arendt, Batty, Hieber & Neubrander 2001](https://doi.org/10.1007/978-3-0348-5075-9), *Vector-valued Laplace Transforms and Cauchy Problems*


### Logarithmically Completely Monotone and Horn–Bernstein Functions

`PaperLib.Analysis.CompletelyMonotone.LogCompletelyMonotone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CompletelyMonotone/LogCompletelyMonotone.lean) · 25 public theorems · 2 definitions · 778 lines

This module formalizes logarithmically completely monotone functions ($\mathcal{LCM}$) on $(0, \infty)$ and Horn–Bernstein functions ($\mathcal{HBF}$) on $[0, \infty)$. A positive smooth function $f$ on $(0, \infty)$ is logarithmically completely monotone if its logarithmic derivative $-f' / f = -(\log f)'$ is completely monotone on $(0, \infty)$; a continuous nonnegative function on $[0, \infty)$, smooth on $(0, \infty)$, is a Horn–Bernstein function if it is either constant on $[0, \infty)$ or has derivative in $\mathcal{LCM}$.

**Main declarations**

- `CompletelyMonotone.IsLogCompletelyMonotone`, `CompletelyMonotone.IsHornBernsteinFunction`: predicates for logarithmically completely monotone functions on $(0, \infty)$ and Horn–Bernstein functions on $[0, \infty)$.
- `CompletelyMonotone.IsLogCompletelyMonotone.mul`, `CompletelyMonotone.IsLogCompletelyMonotone.rpow_const`, `CompletelyMonotone.IsLogCompletelyMonotone.smul`, `CompletelyMonotone.isLogCompletelyMonotone_const`, `CompletelyMonotone.isLogCompletelyMonotone_exp_neg_mul`, `CompletelyMonotone.isLogCompletelyMonotone_inv_add_rpow`, `CompletelyMonotone.IsLogCompletelyMonotone.isCompletelyMonotoneOnIoi`: closure properties, basic examples, and the inclusion $\mathcal{LCM} \subseteq \mathcal{CM}$.
- `CompletelyMonotone.IsHornBernsteinFunction.isBernsteinFunction`, `CompletelyMonotone.IsHornBernsteinFunction.smul`, `CompletelyMonotone.isHornBernsteinFunction_const`, `CompletelyMonotone.isHornBernsteinFunction_id`, `CompletelyMonotone.isHornBernsteinFunction_log_one_add`: basic API and examples for $\mathcal{HBF}$ and $\mathcal{HBF} \subseteq \mathcal{BF}$.
- `TauCeti.IsStieltjesFunction.isLogCompletelyMonotone`: every Stieltjes function not vanishing on $(0, \infty)$ is logarithmically completely monotone.
- `CompletelyMonotone.IsLogCompletelyMonotone.ne_zero_of_analyticOnNhd_re_pos`: every holomorphic extension of an $\mathcal{LCM}$ function to $\{\mathrm{Re}\, z > 0\}$ is zero-free there.
- `CompletelyMonotone.not_isLogCompletelyMonotone_genStieltjesThree_witness`, `CompletelyMonotone.exists_isGenStieltjesFunction_three_and_not_isLogCompletelyMonotone`: explicit witness $f(t) = (t + 1)^{-3} + 64 (t + 20)^{-3} \in \mathcal{S}_3 \setminus \mathcal{LCM}$.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for logarithmically completely monotone functions and Horn-Bernstein characterizations. (25 declarations; Kristiansen 1994; Bernstein 1929)

**Sources**: [Kristiansen 1994](https://doi.org/10.1214/aop/1176988867), *A Proof of Steutel's Conjecture*; [Bernstein 1929](https://doi.org/10.1007/bf02547400), *Sur les fonctions absolument monotones*; [Schilling, Song & Vondracek 2012](https://doi.org/10.1515/9783110269338), *Bernstein Functions*; [Bondesson 1992](https://doi.org/10.1007/978-1-4612-2948-3), *Generalized Gamma Convolutions and Related Classes of Distributions and Densities*


### Pointwise Limit Closure of Logarithmically Completely Monotone Functions

`PaperLib.Analysis.CompletelyMonotone.LogMonotoneLimit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CompletelyMonotone/LogMonotoneLimit.lean) · 4 public theorems · 1 definitions · 479 lines

This module establishes pointwise limit closure for logarithmically completely monotone functions ($\mathcal{LCM}$) on $(0, \infty)$, strict positivity of nonvanishing generalized Stieltjes functions, and finite-mixture approximation of order-2 generalized Stieltjes functions ($\mathcal{S}_2$) by positive linear combinations of shifted inverse squares $(t + a_k)^{-2}$ with pairwise distinct positive shifts.

**Main declarations**

- `CompletelyMonotone.isLogCompletelyMonotone_of_tendsto_of_contDiffOn`: pointwise limits of $\mathcal{LCM}$ functions that are strictly positive and smooth on $(0, \infty)$ belong to $\mathcal{LCM}$.
- `CompletelyMonotone.isLogCompletelyMonotone_of_tendsto`: pointwise limits of $\mathcal{LCM}$ functions that are strictly positive on $(0, \infty)$ automatically belong to $\mathcal{LCM}$.
- `CompletelyMonotone.IsGenStieltjesFunction.pos_of_exists_ne_zero`: every generalized Stieltjes function that does not vanish identically on $(0, \infty)$ is strictly positive everywhere on $(0, \infty)$.
- `CompletelyMonotone.exists_tendsto_fin_sum_inv_add_sq_of_isGenStieltjesFunction_two`: every nonvanishing order-2 generalized Stieltjes function is a pointwise limit on $(0, \infty)$ of nonempty finite mixtures $\sum_k p_k (t + a_k)^{-2}$ with $p_k > 0$ and pairwise distinct $a_k > 0$.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for pointwise limit closure of logarithmically completely monotone functions. (4 declarations; Guo & Qi 2014; Kristiansen 1994)

**Sources**: [Guo & Qi 2014](https://doi.org/10.1007/s13370-014-0279-2), *On the degree of the weighted geometric mean as a complete Bernstein function*; [Kristiansen 1994](https://doi.org/10.1214/aop/1176988867), *A Proof of Steutel's Conjecture*; [Schilling, Song & Vondracek 2012](https://doi.org/10.1515/9783110269338), *Bernstein Functions*; [Berg, Christensen & Ressel 1984](https://doi.org/10.1007/978-1-4612-1128-0), *Harmonic Analysis on Semigroups*


### Logarithmically Completely Monotone and Logarithmically Absolutely Monotone Functions

`PaperLib.Analysis.CompletelyMonotone.Logarithmic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CompletelyMonotone/Logarithmic.lean) · 69 public theorems · 2 definitions · 986 lines

This module develops the theory of logarithmically completely monotone (LCM) and logarithmically absolutely monotone (LAM) real-valued functions on arbitrary subsets `s : Set ℝ` and on intervals, following Schilling–Song–Vondraček and Qi–Ward.

**Main declarations**

- `Real.IsLogCompletelyMonotoneOn`, `Real.isLogCompletelyMonotoneOn_def`, `Real.isLogCompletelyMonotoneOn_iff`: predicate and basic unfolding lemmas for logarithmic complete monotonicity on `s : Set ℝ`.
- `Real.IsLogAbsolutelyMonotoneOn`, `Real.isLogAbsolutelyMonotoneOn_def`, `Real.isLogAbsolutelyMonotoneOn_iff`: predicate and basic unfolding lemmas for logarithmic absolute monotonicity on `s : Set ℝ`.
- `Real.isLogCompletelyMonotoneOn_iff_isLogAbsolutelyMonotoneOn_comp_neg`, `Real.isLogAbsolutelyMonotoneOn_iff_isLogCompletelyMonotoneOn_comp_neg`, `Real.IsLogCompletelyMonotoneOn.comp_add_const`, `Real.IsLogAbsolutelyMonotoneOn.comp_const_sub`: reflection duality and affine shift invariance.
- `Real.isLogCompletelyMonotoneOn_of_contDiff`, `Real.isLogAbsolutelyMonotoneOn_of_contDiff`, `Real.isLogAbsolutelyMonotoneOn_of_iteratedDerivWithin_derivWithin_log_nonneg`, `Real.isLogAbsolutelyMonotoneOn_of_absolutelyMonotoneOn_derivWithin_log`, `Real.isLogAbsolutelyMonotoneOn_of_absolutelyMonotoneOn_logDeriv`, `Real.isLogAbsolutelyMonotoneOn_iff_absolutelyMonotoneOn_derivWithin_log`, `Real.isLogCompletelyMonotoneOn_iff_completelyMonotoneOn_neg_derivWithin_log`: constructors and characterizations via the first logarithmic derivative.
- `Real.IsLogAbsolutelyMonotoneOn.absolutelyMonotoneOn`, `Real.IsLogCompletelyMonotoneOn.completelyMonotoneOn`, `Real.IsLogCompletelyMonotoneOn.isCompletelyMonotone`, `Real.IsLogCompletelyMonotoneOn.isCompletelyMonotoneOnIoi`, `Real.IsLogCompletelyMonotoneOn.isContinuousCompletelyMonotoneOnIoi`: every LCM (resp. LAM) function on a uniquely differentiable set is completely monotone (resp. absolutely monotone).
- `Real.isLogCompletelyMonotoneOn_const`, `Real.isLogAbsolutelyMonotoneOn_const`, `Real.isLogCompletelyMonotoneOn_exp_neg_mul`, `Real.isLogAbsolutelyMonotoneOn_exp_mul`, `Real.IsLogCompletelyMonotoneOn.mul`, `Real.IsLogAbsolutelyMonotoneOn.mul`, `Real.IsLogCompletelyMonotoneOn.const_mul`, `Real.IsLogAbsolutelyMonotoneOn.const_mul`, `Real.IsLogCompletelyMonotoneOn.pow`, `Real.IsLogAbsolutelyMonotoneOn.pow`, `Real.IsLogCompletelyMonotoneOn.rpow`, `Real.IsLogAbsolutelyMonotoneOn.rpow`: building blocks and closure under products, positive scalar multiples, and nonnegative powers.
- `Real.IsLogCompletelyMonotoneOn.sq_iteratedDerivWithin_succ_le`, `Real.IsLogCompletelyMonotoneOn.sq_derivWithin_le_mul_iteratedDerivWithin_two`, `Real.IsLogCompletelyMonotoneOn.sq_iteratedDeriv_succ_le`, `Real.IsLogAbsolutelyMonotoneOn.sq_iteratedDerivWithin_succ_le`, `Real.IsLogAbsolutelyMonotoneOn.sq_iteratedDeriv_succ_le`, `Real.IsLogAbsolutelyMonotoneOn.sq_iteratedDeriv_succ_le_of_Iio`: Turán–Fink logarithmic convexity inequalities for iterated derivatives of LCM and LAM functions.
- `Real.exists_completelyMonotone_not_isLogCompletelyMonotoneOn`, `Real.exists_absolutelyMonotoneOn_not_isLogAbsolutelyMonotoneOn`: strict inclusion witnesses showing complete monotonicity does not imply logarithmic complete monotonicity (via `t ↦ 1 / 2 + Real.exp (-t)` on `[0, ∞)`), and dually for absolute monotonicity (via `t ↦ 1 / 2 + Real.exp t` on `(-∞, 0]`).

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for logarithmically completely monotone and logarithmically absolutely monotone functions. (69 declarations; Guo & Qi 2014; Ruscheweyh, Salinas & Sugawa 2009)

**Sources**: [Guo & Qi 2014](https://doi.org/10.1007/s13370-014-0279-2), *On the degree of the weighted geometric mean as a complete Bernstein function*; [Ruscheweyh, Salinas & Sugawa 2009](https://doi.org/10.1007/s11856-009-0050-9), *Completely monotone sequences and universally prestarlike functions*; [Schilling, Song & Vondracek 2012](https://doi.org/10.1515/9783110269338), *Bernstein Functions*; [Doetsch 1974](https://doi.org/10.1007/978-3-642-65690-3), *Introduction to the Theory and Application of the Laplace Transformation*


### Laplace Boundary Asymptotics, All-Order Moments, and Widder–Feller Inversion

`PaperLib.Analysis.CompletelyMonotone.PostWidder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CompletelyMonotone/PostWidder.lean) · 24 public theorems · 2 definitions · 831 lines

This module develops the Abelian boundary asymptotics of open-half-line Laplace transforms as $t \to \infty$ and $t \to 0^+$, the equivalence between smooth closed-half-line complete monotonicity and existence of finite moments of all orders for the Bernstein representing measure, the stretched-exponential separation witness $t \mapsto \mathrm{e}^{-\sqrt{t}}$, and the Widder–Feller cumulative real Laplace inversion formula.

**Main declarations**

- `TauCeti.RepresentsLaplaceOnIoi.measure_singleton_zero_lt_top`, `TauCeti.RepresentsLaplaceOnIoi.tendsto_atTop`: atom finiteness $\mu(\{0\}) < \infty$ and large-parameter Abelian limit $\lim_{t \to \infty} f(t) = \mu(\{0\})$.
- `TauCeti.RepresentsLaplaceOnIoi.iSup_ofReal_eq_measure_univ`, `TauCeti.RepresentsLaplaceOnIoi.tendsto_nhdsGT_zero_ennreal`, `TauCeti.RepresentsLaplaceOnIoi.isFiniteMeasure_iff_bddAbove`, `TauCeti.RepresentsLaplaceOnIoi.csSup_image_Ioi_eq_measureReal_univ`: small-parameter Abelian limit $\lim_{t \to 0^+} f(t) = \mu([0, \infty))$ in $[0, \infty]$ and finite-measure boundedness characterization.
- `TauCeti.exists_isContinuousCompletelyMonotoneOnIoi_eqOn_iff`: continuous boundary extension criterion for functions completely monotone on $(0, \infty)$.
- `TauCeti.RepresentsLaplaceOnIoi.integrable_pow_mul_exp_neg_mul`, `TauCeti.RepresentsLaplaceOnIoi.neg_one_pow_mul_iteratedDeriv_eq_integral`: integrability of $x \mapsto x^n \mathrm{e}^{-t x}$ and iterated derivative integral formula on $(0, \infty)$.
- `TauCeti.isCompletelyMonotone_iff_representsLaplace_and_moments`, `TauCeti.IsCompletelyMonotone.integrable_pow_bernsteinMeasure`, `TauCeti.IsCompletelyMonotone.neg_one_pow_mul_iteratedDerivWithin_eq_integral_bernsteinMeasure`, `TauCeti.IsCompletelyMonotone.integral_pow_bernsteinMeasure`: equivalence between smooth complete monotonicity on $[0, \infty)$ and existence of all moments of `bernsteinMeasure f`.
- `TauCeti.isContinuousCompletelyMonotoneOnIoi_exp_neg_sqrt`, `TauCeti.not_differentiableWithinAt_exp_neg_sqrt`, `TauCeti.not_contDiffOn_exp_neg_sqrt`, `TauCeti.not_isCompletelyMonotone_exp_neg_sqrt`: boundary smoothness separation witness $t \mapsto \mathrm{e}^{-\sqrt{t}}$.
- `TauCeti.widderCdfApprox`, `TauCeti.RepresentsLaplace.widderCdfApprox_eq_integral`, `TauCeti.RepresentsLaplace.tendsto_widderCdfApprox`, `TauCeti.IsContinuousCompletelyMonotoneOnIoi.tendsto_widderCdfApprox_bernsteinMeasure`, `TauCeti.tendsto_widderCdfApprox_exp_neg_mul`: Widder–Feller cumulative inversion approximant $W_n(f, x)$ and real cumulative Laplace inversion at continuity points $\mu(\{x\}) = 0$.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for Laplace boundary asymptotics, all-order moments, and Post-Widder-Feller inversion. (24 declarations; Schilling, Song & Vondracek 2012; Bernstein 1929)

**Sources**: [Schilling, Song & Vondracek 2012](https://doi.org/10.1515/9783110269338), *Bernstein Functions*; [Bernstein 1929](https://doi.org/10.1007/bf02547400), *Sur les fonctions absolument monotones*; [Doetsch 1974](https://doi.org/10.1007/978-3-642-65690-3), *Introduction to the Theory and Application of the Laplace Transformation*; [Arendt, Batty, Hieber & Neubrander 2001](https://doi.org/10.1007/978-3-0348-5075-9), *Vector-valued Laplace Transforms and Cauchy Problems*


### Conditionally Negative-Definite Kernels and Schoenberg's Theorems

`PaperLib.Analysis.CompletelyMonotone.Schoenberg` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CompletelyMonotone/Schoenberg.lean) · 64 public theorems · 3 definitions · 873 lines

This module develops conditionally negative-definite kernels on general carriers and real inner-product spaces together with Schoenberg's exponential, composition, and radial positive-definiteness theorems:

1. **Conditionally negative-definite kernels (`TauCeti.IsConditionallyNegDef`)**: cone closure, separable/constant kernels, Hermitian shifts $c - \mathrm{Re}\, P(x, y)$, and $\|x - y\|^2$.
2. **Schoenberg's exponential theorem**: $K$ is conditionally negative definite iff $\mathrm{e}^{-t K}$ is positive semidefinite for all $t > 0$ (equivalently $t \ge 0$).
3. **Bernstein/completely monotone composition**: stability of $f \circ K$ and $g \circ K$, and fractional-power / symmetric $\beta$-stable kernels $\mathrm{e}^{-t \|x - y\|^{\beta}}$.
4. **Schoenberg's radial theorem**: characterizations across all $\mathbb{R}^d$ ($d \in \mathbb{N}$) and on any infinite-dimensional real inner-product space (without completeness).
5. **Fixed-dimension sharpness (`TauCeti.schoenbergCosSqrt`)**: $t \mapsto \cos(\sqrt{t})$ on $\mathbb{R}^1$ is continuous and positive definite yet equals $-1$ at $\pi^2$.

**Main declarations**

- `TauCeti.IsConditionallyNegDef`, `TauCeti.isConditionallyNegDef_def`, `TauCeti.isConditionallyNegDef_iff`, `TauCeti.IsConditionallyNegDef.sum_nonpos`, `TauCeti.IsConditionallyNegDef.comp`, `TauCeti.isConditionallyNegDef_const_sub_re`, `TauCeti.isConditionallyNegDef_norm_sub_sq`.
- `TauCeti.schoenberg_exp_kernel_tfae`, `TauCeti.isConditionallyNegDef_iff_posSemidef_exp_pos`, `TauCeti.isConditionallyNegDef_iff_posSemidef_exp_nonneg`, `TauCeti.isConditionallyNegDef_iff_posSemidef_real_exp_pos`, `TauCeti.isConditionallyNegDef_iff_posSemidef_real_exp_nonneg`.
- `TauCeti.IsContinuousCompletelyMonotoneOnIoi.posSemidef_comp_isConditionallyNegDef`, `TauCeti.IsBernsteinFunction.nonneg_and_isConditionallyNegDef_comp`, `TauCeti.isConditionallyNegDef_norm_sub_rpow`, `TauCeti.posSemidef_exp_neg_mul_norm_sub_rpow`, `TauCeti.isPositiveDefiniteSub_exp_neg_mul_norm_rpow`.
- `TauCeti.schoenberg_radial_tfae`, `TauCeti.isContinuousCompletelyMonotoneOnIoi_iff_posSemidef_euclidean`, `TauCeti.isContinuousCompletelyMonotoneOnIoi_iff_isPositiveDefiniteSub_euclidean`, `TauCeti.isContinuousCompletelyMonotoneOnIoi_iff_posSemidef_norm_sub_sq`.
- `TauCeti.schoenbergCosSqrt`, `TauCeti.continuous_schoenbergCosSqrt_norm_sq`, `TauCeti.isPositiveDefiniteSub_schoenbergCosSqrt_norm_sq`, `TauCeti.schoenbergCosSqrt_pi_sq`, `TauCeti.not_isCompletelyMonotoneOnIoi_schoenbergCosSqrt`, `TauCeti.not_isContinuousCompletelyMonotoneOnIoi_schoenbergCosSqrt`.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for conditionally negative-definite kernels and Schoenberg radial completely monotone characterizations. (64 declarations; Schoenberg 1938; Schoenberg 1938)

**Sources**: [Schoenberg 1938](https://doi.org/10.1090/s0002-9947-1938-1501980-0), *Metric spaces and positive definite functions*; [Schoenberg 1938](https://doi.org/10.2307/1968466), *Metric Spaces and Completely Monotone Functions*; [Berg, Christensen & Ressel 1984](https://doi.org/10.1007/978-1-4612-1128-0), *Harmonic Analysis on Semigroups*; [Schilling, Song & Vondracek 2012](https://doi.org/10.1515/9783110269338), *Bernstein Functions*


### Complex Herglotz–Nevanlinna Stieltjes Transforms and Sectorial Pick Subclasses

`PaperLib.Analysis.CompletelyMonotone.SectorialStieltjes` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CompletelyMonotone/SectorialStieltjes.lean) · 63 public theorems · 8 definitions · 942 lines

Flags: 1 formalization caveat

Herglotz–Nevanlinna functions on `ℂ \ ℝ`, the Kac–Krein complex Stieltjes class `S` on `ℂ \ [0, ∞)` with representation and uniqueness, the unbounded-variation subclass `S₀(R)`, and the sectorial Pick subclasses `S^β` and `S^{β₁, β₂}` with sharp minimal-angle theorems.

**Main declarations**

- `TauCeti.IsHerglotzNevanlinna`: cone closure, positivity dichotomy, negative reciprocal, Möbius.
- `TauCeti.extNonnegReals`, `TauCeti.IsKacKreinStieltjes`, `TauCeti.RepresentsKacKreinStieltjes`: bridge to `TauCeti.stieltjesExtension`, representation & uniqueness, negative-axis monotonicity.
- `TauCeti.IsUnboundedStieltjes`: strict imaginary positivity and vertical asymptotic criterion.
- `TauCeti.sectorialPickKernel`, `TauCeti.IsSectorialStieltjes`, `TauCeti.IsBoundarySectorialStieltjes`: monotonicity, exact quadratic identity, boundary measure characterization, sharp inclusion `S^{β₁, β₂} ⊆ S^{β₂}`, converse `β₂ ≤ β`, arctan corollary.
- Witnesses: `z ↦ (1 - z)⁻¹` and the power-law density `t ↦ t^(-1/4)` on `[1, ∞)`.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for complex Herglotz-Nevanlinna Stieltjes transforms and sectorial Pick subclasses. (63 declarations; Schilling, Song & Vondracek 2012; Ball & Helton 1986; Delsarte, Genin & Kamp 1979)

**Sources**: [Schilling, Song & Vondracek 2012](https://doi.org/10.1515/9783110269338), *Bernstein Functions*; [Ball & Helton 1986](https://doi.org/10.1007/bf01195006), *Interpolation problems of Pick-Nevanlinna and Loewner types for meromorphic matrix functions: Parametrization of the set of all solutions*; [Delsarte, Genin & Kamp 1979](https://doi.org/10.1137/0136005), *The Nevanlinna–Pick Problem for Matrix-Valued Functions*; [Donoghue 1974](https://doi.org/10.1007/978-3-642-65755-9), *Monotone Matrix Functions and Analytic Continuation*; [Akhiezer 2020](https://doi.org/10.1137/1.9781611976397), *The Classical Moment Problem and Some Related Questions in Analysis*


### Steutel–Kristiansen Inclusion $\mathcal{S}_2 \setminus \{0\} \subseteq \mathcal{LCM}$

`PaperLib.Analysis.CompletelyMonotone.SteutelKristiansen` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CompletelyMonotone/SteutelKristiansen.lean) · 6 public theorems · 0 definitions · 648 lines

This module proves unconditionally under standard Lean axioms the classical theorem of F. W. Steutel and G. K. Kristiansen (Kristiansen 1994, *Ann. Probab.* **22**, 442–452; Berg, Koumandos, and Pedersen 2021, *Math. Nachr.* **294**, 426–449, Theorem 2.1): every generalized Stieltjes function of order $2$ that does not vanish identically on $(0, \infty)$ is logarithmically completely monotone ($\mathcal{S}_2 \setminus \{0\} \subseteq \mathcal{LCM}$). Consequently, every complete Bernstein function is a Horn–Bernstein function ($\mathcal{CBF} \subseteq \mathcal{HBF}$).

**Main declarations**

- `CompletelyMonotone.isLogCompletelyMonotone_fin_sum_inv_add_sq`: every nonempty finite positive combination of shifted inverse squares with pairwise distinct positive shifts belongs to $\mathcal{LCM}$.
- `CompletelyMonotone.steutel_kristiansen_isLogCompletelyMonotone`: unconditional proof of $\mathcal{S}_2 \setminus \{0\} \subseteq \mathcal{LCM}$.
- `CompletelyMonotone.IsGenStieltjesFunction.isLogCompletelyMonotone`: dot-notation corollary on `IsGenStieltjesFunction 2 f`.
- `TauCeti.IsCompleteBernsteinFunction.isHornBernsteinFunction`: every complete Bernstein function belongs to $\mathcal{HBF}$.
- `CompletelyMonotone.isLogCompletelyMonotone_inv_add_sq`: base case showing $t \mapsto ((t + x)^2)^{-1} \in \mathcal{S}_2 \cap \mathcal{LCM}$ for every $x \ge 0$.
- `CompletelyMonotone.zero_isGenStieltjesFunction_two_and_not_isLogCompletelyMonotone`: sharpness witness showing that the non-vanishing hypothesis on $(0, \infty)$ is essential, since $0 \in \mathcal{S}_2 \setminus \mathcal{LCM}$.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for Steutel-Kristiansen inclusion of order-two generalized Stieltjes functions in logarithmically completely monotone functions. (6 declarations; Kristiansen 1994; Guo & Qi 2014)

**Sources**: [Kristiansen 1994](https://doi.org/10.1214/aop/1176988867), *A Proof of Steutel's Conjecture*; [Guo & Qi 2014](https://doi.org/10.1007/s13370-014-0279-2), *On the degree of the weighted geometric mean as a complete Bernstein function*; [Bondesson 1992](https://doi.org/10.1007/978-1-4612-2948-3), *Generalized Gamma Convolutions and Related Classes of Distributions and Densities*; [Schilling, Song & Vondracek 2012](https://doi.org/10.1515/9783110269338), *Bernstein Functions*


### Stieltjes–Perron Boundary Density Recovery on the Complex Slit Plane

`PaperLib.Analysis.CompletelyMonotone.StieltjesBoundary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CompletelyMonotone/StieltjesBoundary.lean) · 1 public theorems · 1 definitions · 683 lines

This module proves a general Stieltjes–Perron boundary density theorem on `Complex.slitPlane`: any holomorphic function `F` on `Complex.slitPlane` extending a nonnegative real function `f` on `(0, ∞)`, satisfying the Pick condition `0 ≤ (z * F z).im` on the upper half-plane and vanishing endpoint limits `t * f t → 0` (`t → 0⁺`) and `f t → 0` (`t → ∞`), whose negative real-axis boundary imaginary part tends pointwise to `-π * ψ(ξ)` under local boundedness on compact subintervals `[a, b] ⊂ (0, ∞)` is the pure Stieltjes transform (`a = 0, b = 0`) of the absolutely continuous density measure `ψ(ξ) dξ` on `(0, ∞)`.

**Main declarations**

- `Real.representsStieltjes_withDensity_of_analyticOnNhd_slitPlane`: pure (`a = 0, b = 0`) Stieltjes–Perron boundary density recovery on `Complex.slitPlane`.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for Stieltjes-Perron boundary density recovery on the complex slit plane. (1 declaration; Schilling, Song & Vondracek 2012; Kwaśnicki & Mucha 2018)

**Sources**: [Schilling, Song & Vondracek 2012](https://doi.org/10.1515/9783110269338), *Bernstein Functions*; [Kwaśnicki & Mucha 2018](https://doi.org/10.1007/s00028-018-0444-4), *Extension technique for complete Bernstein functions of the Laplace operator*; [Akhiezer 2020](https://doi.org/10.1137/1.9781611976397), *The Classical Moment Problem and Some Related Questions in Analysis*; [Donoghue 1974](https://doi.org/10.1007/978-3-642-65755-9), *Monotone Matrix Functions and Analytic Continuation*


### Closure, Composition, Bounded Duality, and Limit Properties of Stieltjes and CBFs

`PaperLib.Analysis.CompletelyMonotone.StieltjesClosure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CompletelyMonotone/StieltjesClosure.lean) · 19 public theorems · 3 definitions · 1,305 lines

This module extends `TauCeti.IsStieltjesFunction` and `TauCeti.IsCompleteBernsteinFunction` with the classical structural closure properties from Chapters 2, 6, and 7 of Schilling–Song–Vondraček (*Bernstein Functions: Theory and Applications*, 2nd ed., 2012), proved under standard Lean axioms:

- **Pointwise limit closure**: `CompletelyMonotone.isStieltjesFunction_of_tendsto` and `CompletelyMonotone.isCompleteBernsteinFunction_of_tendsto` via compactification on $[0, 1]$ and Prokhorov compactness.
- **Pick holomorphic sufficiency for Stieltjes functions**: `CompletelyMonotone.isStieltjesFunction_of_analyticOnNhd_im_nonpos`.
- **Power functions, scaling, and constant subtraction**: `CompletelyMonotone.isCompleteBernsteinFunction_rpow`, `CompletelyMonotone.isStieltjesFunction_rpow_neg`, `TauCeti.IsCompleteBernsteinFunction.comp_mul_const`, `TauCeti.IsStieltjesFunction.comp_mul_const`, `TauCeti.IsCompleteBernsteinFunction.sub_const`.
- **Composition closure**: `TauCeti.IsCompleteBernsteinFunction.comp`, `TauCeti.IsCompleteBernsteinFunction.comp_isStieltjesFunction`, and `TauCeti.IsStieltjesFunction.comp_isCompleteBernsteinFunction`.
- **Inversion and shift characterizations**: `TauCeti.IsCompleteBernsteinFunction.exists_isCompleteBernsteinFunction_eqOn_inv_comp_inv`, `CompletelyMonotone.isCompleteBernsteinFunction_iff_inv_comp_inv`, `TauCeti.IsCompleteBernsteinFunction.isStieltjesFunction_add_inv`, and `CompletelyMonotone.isCompleteBernsteinFunction_iff_forall_add_inv_isStieltjesFunction`.
- **Bounded Stieltjes / complete Bernstein duality**: `TauCeti.IsStieltjesFunction.exists_isCompleteBernsteinFunction_eqOn_sub_of_bddAbove`, `TauCeti.IsCompleteBernsteinFunction.exists_isStieltjesFunction_eqOn_sub_of_bddAbove`, and `TauCeti.IsCompleteBernsteinFunction.isStieltjesFunction_const_sub_of_tendsto_atTop`.
- **Positivity of continuous Laplace densities**: `CompletelyMonotone.nonneg_of_realLaplaceTransform_isCompletelyMonotoneOnIoi`.

**Public declarations** (extracted from source; the module docstring lists none)

`isStieltjesFunction_of_tendsto`, `isCompleteBernsteinFunction_of_tendsto`, `isStieltjesFunction_of_analyticOnNhd_im_nonpos`, `isCompleteBernsteinFunction_rpow`, `isStieltjesFunction_rpow_neg`, `comp_mul_const`, `sub_const`, `comp_mul_const`, `comp`, `comp_isStieltjesFunction`, `comp_isCompleteBernsteinFunction`, `exists_isCompleteBernsteinFunction_eqOn_inv_comp_inv`, `isStieltjesFunction_add_inv`, `isCompleteBernsteinFunction_iff_inv_comp_inv`, `isCompleteBernsteinFunction_iff_forall_add_inv_isStieltjesFunction`, `exists_isCompleteBernsteinFunction_eqOn_sub_of_bddAbove`, `exists_isStieltjesFunction_eqOn_sub_of_bddAbove`, `isStieltjesFunction_const_sub_of_tendsto_atTop`, `nonneg_of_realLaplaceTransform_isCompletelyMonotoneOnIoi`

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for closure, composition, bounded duality, and limit properties of Stieltjes and complete Bernstein functions. (19 declarations; Kwaśnicki & Mucha 2018; Berg, Christensen & Ressel 1984)

**Sources**: [Kwaśnicki & Mucha 2018](https://doi.org/10.1007/s00028-018-0444-4), *Extension technique for complete Bernstein functions of the Laplace operator*; [Berg, Christensen & Ressel 1984](https://doi.org/10.1007/978-1-4612-1128-0), *Harmonic Analysis on Semigroups*; [Schilling, Song & Vondracek 2012](https://doi.org/10.1515/9783110269338), *Bernstein Functions*; [Donoghue 1974](https://doi.org/10.1007/978-3-642-65755-9), *Monotone Matrix Functions and Analytic Continuation*


### Bochner Subordination of Contraction Semigroups and Phillips' Generator Theorem

`PaperLib.Analysis.CompletelyMonotone.Subordination` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CompletelyMonotone/Subordination.lean) · 37 public theorems · 12 definitions · 1,039 lines

This module develops vector-valued Laplace continuity for finite Borel measures on `[0, ∞)`, the sub-Markovian subordinator convolution semigroup `(η_t^f)_{t ≥ 0}` of a Bernstein function `f`, Bochner subordination `(S_t^f)_{t ≥ 0}` of strongly continuous contraction semigroups on real Banach spaces with iterated functoriality `(S^f)^g = S^{g ∘ f}`, and Phillips' integral formula for the infinitesimal generator of `S^f` on the generator domain `D(A)` of `S`.

**Main declarations**

- `TauCeti.tendsto_integral_of_tendsto_laplaceTransform_natCast` and its `ℝ≥0 →ᵇ X` form.
- `TauCeti.subordinatorMeasure` and the `TauCeti.IsBernsteinFunction` subordinator semigroup API.
- `TauCeti.Semigroups.ContractionSemigroup.subordinateOp`, `subordinate`, `subordinate_id`, `subordinate_subordinate`, and `exists_subordinate_ne_self`.
- `TauCeti.Semigroups.ContractionSemigroup.integrable_orbit_sub_of_isBernsteinLevyMeasure`, `mem_subordinate_domain`, `subordinate_domain_ge`, and `generator_subordinate`.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for Bochner subordination of contraction semigroups and Phillips generator theorem. (37 declarations; Arendt, Batty, Hieber & Neubrander 2001; Bertoin 1999)

**Sources**: [Arendt, Batty, Hieber & Neubrander 2001](https://doi.org/10.1007/978-3-0348-5075-9), *Vector-valued Laplace Transforms and Cauchy Problems*; [Bertoin 1999](https://doi.org/10.1007/978-3-540-48115-7_1), *Subordinators: Examples and Applications*; [Schilling, Song & Vondracek 2012](https://doi.org/10.1515/9783110269338), *Bernstein Functions*; [Pazy 1983](https://doi.org/10.1007/978-1-4612-5561-1), *Semigroups of Linear Operators and Applications to Partial Differential Equations*


### Thorin–Bernstein Functions and the Strict Bernstein Hierarchy

`PaperLib.Analysis.CompletelyMonotone.ThorinBernstein` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CompletelyMonotone/ThorinBernstein.lean) · 67 public theorems · 6 definitions · 982 lines

Flags: 2 formalization caveats

This module formalizes Thorin's subclass $\mathcal{TBF}$ of complete Bernstein functions whose derivatives on $(0, \infty)$ are Stieltjes functions, develops the analytic calculus of the Thorin weight and Thorin transform, proves the three-way characterization and uniqueness of Thorin–Bernstein representations, and establishes $\mathcal{TBF} \subsetneq \mathcal{CBF} \subsetneq \mathcal{BF}$.

**Main declarations**

- `TauCeti.thorinWeight`, `TauCeti.thorinTransform`, `TauCeti.RepresentsThorinBernstein`, `TauCeti.IsThorinBernsteinFunction`: the Thorin weight $w_{\mathrm{T}}(x) = \log(1 + x^{-1})$ ($0$ at $x = 0$), the Thorin transform $\mathcal{T}(\mu, a, b)$, and the Thorin–Bernstein class.
- `TauCeti.stieltjesWeight_le_thorinWeight`, `TauCeti.integrable_stieltjesWeight_of_integrable_thorinWeight`, `TauCeti.min_mul_thorinWeight_le`, `TauCeti.le_max_mul_thorinWeight`, `TauCeti.integrable_ite_log_one_add_div_iff`, `TauCeti.integrable_log_one_add_div_iff`, `TauCeti.continuousOn_thorinTransform`, `TauCeti.contDiffOn_thorinTransform`, `TauCeti.hasDerivAt_thorinTransform`, `TauCeti.deriv_thorinTransform`, `TauCeti.representsStieltjes_deriv_thorinTransform`: kernel bounds and derivative calculus.
- `TauCeti.isThorinBernsteinFunction_tfae`, `TauCeti.isThorinBernsteinFunction_iff_isBernsteinFunction_and_isStieltjesFunction_deriv`, `TauCeti.isThorinBernsteinFunction_iff_exists_isCompleteBernsteinFunction_mul_deriv`, `TauCeti.RepresentsThorinBernstein.isCompleteBernsteinFunction`, `TauCeti.IsThorinBernsteinFunction.isCompleteBernsteinFunction`, `TauCeti.RepresentsThorinBernstein.unique`, `TauCeti.IsThorinBernsteinFunction.existsUnique_representsThorinBernstein`: characterization, inclusion $\mathcal{TBF} \subseteq \mathcal{CBF}$, and uniqueness of $(\mu, a, b)$.
- `TauCeti.RepresentsThorinBernstein.add`, `TauCeti.RepresentsThorinBernstein.smul`, `TauCeti.IsThorinBernsteinFunction.add`, `TauCeti.IsThorinBernsteinFunction.smul`, `TauCeti.representsThorinBernstein_log_one_add_mul`, `TauCeti.isThorinBernsteinFunction_log_one_add_mul`, `TauCeti.isCompleteBernsteinFunction_ite_div_one_add`, `TauCeti.not_isThorinBernsteinFunction_ite_div_one_add`, `TauCeti.isBernsteinFunction_ite_one_sub_exp_neg`, `TauCeti.not_isCompleteBernsteinFunction_ite_one_sub_exp_neg`: cone closure, logarithmic examples, and strictness witnesses for $\mathcal{TBF} \subsetneq \mathcal{CBF} \subsetneq \mathcal{BF}$.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for Thorin-Bernstein functions and the strict Bernstein hierarchy. (67 declarations; James, Roynette & Yor 2008; Kristiansen 1994)

**Sources**: [James, Roynette & Yor 2008](https://doi.org/10.1214/07-ps118), *Generalized Gamma Convolutions, Dirichlet means, Thorin measures, with explicit examples*; [Kristiansen 1994](https://doi.org/10.1214/aop/1176988867), *A Proof of Steutel's Conjecture*; [Bondesson 1992](https://doi.org/10.1007/978-1-4612-2948-3), *Generalized Gamma Convolutions and Related Classes of Distributions and Densities*; [Schilling, Song & Vondracek 2012](https://doi.org/10.1515/9783110269338), *Bernstein Functions*


