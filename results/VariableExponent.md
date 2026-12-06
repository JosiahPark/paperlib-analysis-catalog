# Variable Exponent

Area `PaperLib.Analysis.VariableExponent` of DeepMind's PaperLib: 12 modules, 522 public theorems, 76 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BallIndicator` | 18 | Diening's Ball Indicator Norm Equivalences and Izuki's Subset Bounds |
| `Exponents` | 107 | Variable-Exponent Bounds, Conjugate Exponents, Extended Luxemburg Norms, and Generalized Hölder |
| `FractionalIntegral` | 14 | Fractional Integral (Riesz Potential) Boundedness on Variable Lebesgue Spaces |
| `HorizontalGradient` | 49 | Horizontal Gradients, Formal Adjoints, Sub-Laplacians, and Weak Horizontal Derivatives |
| `Lebesgue` | 125 | Variable-Exponent Lebesgue Spaces $L^{p(\cdot)}(\mu; E)$ |
| `LogHolder` | 77 | Log-Hölder Continuous Variable Exponents and Indicator Sandwich Bounds |
| `Maximal` | 14 | Hardy–Littlewood Maximal Operator Boundedness on Variable Lebesgue Spaces |
| `Potential` | 23 | Variable-Exponent Energy Potentials and Compact Sublevels |
| `PotentialSubdifferential` | 16 | Subdifferentials and Nonautonomous Potential Families for Variable-Exponent Energies |
| `RoughFractionalIntegral` | 18 | Rough Fractional Integral Operators and Constant-Exponent Boundedness |
| `RoughRieszPotential` | 5 | Rough Fractional Integral (Rough Riesz Potential) Boundedness on Variable Lebesgue Spaces |
| `Sobolev` | 56 | Variable-Exponent Sobolev Spaces $W^{1,p(\cdot)}(\Omega)$ |

### Diening's Ball Indicator Norm Equivalences and Izuki's Subset Bounds

`PaperLib.Analysis.VariableExponent.BallIndicator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/VariableExponent/BallIndicator.lean) · 18 public theorems · 0 definitions · 1,246 lines

This module develops the ball indicator norm theory for log-Hölder continuous variable exponents on finite-dimensional real normed spaces `(E, μ)` equipped with an additive Haar measure:

1. **Local oscillation bounds under additive Haar measures**: equality of closed- and open-ball variable-exponent Luxemburg norms (`eVarLpNorm_indicator_closedBall_eq_ball`) and uniform local oscillation bounds for `|Real.log (μ.real (Metric.ball x₀ r))| * |p x - p y|`, `(μ.real (Metric.ball x₀ r)) ^ (1 / p y - 1 / p x)`, and `(μ.real (Metric.ball x₀ r)) ^ (-(p x - p y) / p y)`.
2. **Diening's ball indicator norm equivalences**: two-sided equivalence of `eVarLpNorm p (B.indicator 1) μ` with `(μ B) ^ (1 / p x)` for small/bounded-volume balls (`μ B ≤ M₀`) and with `(μ B) ^ (1 / varExpInfty p)` for large balls (`1 ≤ μ B`), upper bound for arbitrary measurable sets `S` with `1 ≤ μ S < ⊤`, and Nakai–Sawano ball indicator equivalence (both for open and closed balls).
3. **Izuki's bounds**: two-sided conjugate ball product equivalence `‖χ_B‖_{p(·)} * ‖χ_B‖_{p'(·)} ≃ μ(B)` and subset-to-ball power decay `‖χ_S‖_{p(·)} / ‖χ_B‖_{p(·)} ≤ C * (μ S / μ B) ^ δ` for `0 < δ ≤ 1 / p_+` (both in `ℝ≥0∞` and real quotient form, for open and closed balls).

**Main declarations**

- `MeasureTheory.enormVarLpNorm_indicator_closedBall_eq_ball`, `MeasureTheory.eVarLpNorm_indicator_closedBall_eq_ball`, `MeasureTheory.exists_abs_log_measure_ball_mul_abs_sub_le`, `MeasureTheory.exists_ball_measure_rpow_osc_le`, `MeasureTheory.exists_ball_measure_rpow_neg_sub_div_le`: local Haar oscillation bounds.
- `MeasureTheory.exists_eVarLpNorm_indicator_ball_equiv_of_le`, `MeasureTheory.exists_eVarLpNorm_indicator_closedBall_equiv_of_le`, `MeasureTheory.exists_eVarLpNorm_indicator_le_rpow_varExpInfty`, `MeasureTheory.exists_eVarLpNorm_indicator_ball_equiv_of_one_le`, `MeasureTheory.exists_eVarLpNorm_indicator_closedBall_equiv_of_one_le`, `MeasureTheory.exists_eVarLpNorm_indicator_ball_nakaiSawano_equiv`, `MeasureTheory.exists_eVarLpNorm_indicator_closedBall_nakaiSawano_equiv`: Diening's ball indicator norm equivalences.
- `MeasureTheory.exists_eVarLpNorm_indicator_ball_mul_conjVarExp_equiv`, `MeasureTheory.exists_eVarLpNorm_indicator_closedBall_mul_conjVarExp_equiv`, `MeasureTheory.exists_eVarLpNorm_indicator_subset_ball_le`, `MeasureTheory.exists_eVarLpNorm_indicator_subset_closedBall_le`, `MeasureTheory.exists_varLpNorm_indicator_subset_ball_div_le`, `MeasureTheory.exists_varLpNorm_indicator_subset_closedBall_div_le`: Izuki's conjugate product and subset-to-ball power bounds.

**Literature-linked results**

- *theorem, exact match* — Proves theorems and lemmas for log-Holder continuity of variable exponents, ball-indicator norm equivalences, and Hardy-Littlewood maximal boundedness. (18 declarations; Diening 2004; Nekvinda 2004; Lerner 2005)

**Sources**: [Diening, Harjulehto, Hästö & Ruzicka 2011](https://doi.org/10.1007/978-3-642-18363-8), *Lebesgue and Sobolev Spaces with Variable Exponents*; [Cruz-Uribe & Fiorenza 2013](https://doi.org/10.1007/978-3-0348-0548-3), *Variable Lebesgue Spaces: Foundations and Harmonic Analysis*; [Diening 2004](https://doi.org/10.7153/mia-07-27), *Maximal function on generalized Lebesgue spaces L^p(.)*; [Nekvinda 2004](https://doi.org/10.7153/mia-07-28), *Hardy-Littlewood maximal operator on L^p(x) (R)*; [Lerner 2005](https://doi.org/10.1007/s00209-005-0818-5), *Some remarks on the Hardy-Littlewood maximal function on variable Lp spaces*


### Variable-Exponent Bounds, Conjugate Exponents, Extended Luxemburg Norms, and Generalized Hölder

`PaperLib.Analysis.VariableExponent.Exponents` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/VariableExponent/Exponents.lean) · 107 public theorems · 11 definitions · 1,481 lines

Flags: 6 formalization caveats

Building directly on the canonical variable-exponent Lebesgue carriers (`eVarLpModular`, `eVarLpNorm`, `varLpNorm`, `MemVarLp`, `VariableLp`, `IsBoundedExponent`, `IsBoundedVarExponent`) in `PaperLib.Analysis.VariableExponent.Lebesgue`, this module develops:

1. **Admissible bounded variable exponents** (`IsVariableExponent μ p`): essential minimum and maximum exponents `eVarExpMin`, `eVarExpMax`, `varExpMin`, `varExpMax` defined via `ℝ≥0∞`, bridges to `IsBoundedExponent` and `IsBoundedVarExponent`, and constant-exponent instances.
2. **Conjugate and Nakai–Sawano mixed exponents** (`conjVarExp`, `nakaiSawanoExp`): reciprocal identities, involution, stability of `IsVariableExponent`, and exact formulas for `varExpMin` and `varExpMax`.
3. **Extended `[ENorm E]` / `ℝ≥0∞` Luxemburg seminorm** (`enormVarLpModular`, `enormVarLpNorm`) agreeing with `eVarLpModular` and `eVarLpNorm` on every `SeminormedAddCommGroup` (`enormVarLpNorm_eq_eVarLpNorm`), together with indicator restriction, unit-ball and threshold equivalences, nullity and a.e. finiteness characterizations, modular-norm comparison bounds, `ℝ≥0∞` positive homogeneity, countable `tsum` subadditivity, `varLpSubmodule`, and constant-exponent coincidence with `eLpNorm`.
4. **Generalized Hölder inequalities**: the Kováčik–Rákosník generalized Hölder inequality with sharp constant `1 + 1 / p_- - 1 / p_+` (`ℝ≥0∞`, `enorm`, and real Bochner forms) and the Nakai–Sawano mixed variable-exponent Hölder inequality.
5. **Intended-domain non-vacuity witnesses on `(ℝ, volume)`**: explicit variable exponent `p(x) = 2 + 1 / (1 + x^2)` with `p_- = 2` and `p_+ = 3`, together with positive and negative `MemVarLp` witnesses.

**Main declarations**

- `MeasureTheory.eVarExpMin`, `MeasureTheory.eVarExpMax`, `MeasureTheory.varExpMin`, `MeasureTheory.varExpMax`, `MeasureTheory.IsVariableExponent`, `MeasureTheory.IsVariableExponent.isBoundedExponent`, `MeasureTheory.IsVariableExponent.isBoundedVarExponent`: essential exponent bounds and bridges to `IsBoundedExponent` / `IsBoundedVarExponent`.
- `MeasureTheory.conjVarExp`, `MeasureTheory.nakaiSawanoExp`, `MeasureTheory.IsVariableExponent.conjVarExp`, `MeasureTheory.IsVariableExponent.nakaiSawanoExp`, `MeasureTheory.varExpMin_conjVarExp`, `MeasureTheory.varExpMax_conjVarExp`: pointwise conjugate and Nakai–Sawano mixed variable exponents.
- `MeasureTheory.enormVarLpModular`, `MeasureTheory.enormVarLpNorm`, `MeasureTheory.enormVarLpModular_eq_eVarLpModular`, `MeasureTheory.enormVarLpNorm_eq_eVarLpNorm`, `MeasureTheory.enormVarLpNorm_eq_sInf`, `MeasureTheory.enormVarLpNorm_tsum_le`, `MeasureTheory.ae_lt_top_of_enormVarLpNorm_lt_top`, `MeasureTheory.eVarLpNorm_indicator_eq_restrict`, `MeasureTheory.eVarLpNorm_le_iff`, `MeasureTheory.eVarLpModular_div_eVarLpNorm_le_one`, `MeasureTheory.varLpSubmodule`: extended `[ENorm E]` Luxemburg API and `eVarLpNorm` extensions.
- `MeasureTheory.lintegral_mul_le_enormVarLpNorm_mul_conjVarExp`, `MeasureTheory.lintegral_enorm_mul_le_eVarLpNorm_mul_conjVarExp`, `MeasureTheory.integral_abs_mul_le_varLpNorm_mul_conjVarExp`, `MeasureTheory.enormVarLpNorm_enorm_mul_le_nakaiSawanoExp_mul_eLpNorm`, `MeasureTheory.eVarLpNorm_mul_le_nakaiSawanoExp_mul_eLpNorm`: Kováčik–Rákosník and Nakai–Sawano generalized Hölder inequalities.
- `MeasureTheory.benchmarkVarExp`, `MeasureTheory.isVariableExponent_benchmarkVarExp`, `MeasureTheory.varExpMin_benchmarkVarExp`, `MeasureTheory.varExpMax_benchmarkVarExp`, `MeasureTheory.exists_memVarLp_and_not_memVarLp_benchmarkVarExp`: non-vacuity witnesses on `ℝ`.

**Literature-linked results**

- *theorem, exact match* — Proves theorems and lemmas for variable-exponent Lebesgue modulars, Luxemburg norms, conjugate exponents, and generalized Holder inequalities. (20 declarations; Kováčik & Rákosník 1991; Fan & Zhao 2001; Harjulehto, Hästö & Pere 2005)
- *theorem, exact match* — Proves theorems and lemmas for variable-exponent Lebesgue modulars, Luxemburg norms, conjugate exponents, and generalized Holder inequalities. (20 declarations; Kováčik & Rákosník 1991; Fan & Zhao 2001; Harjulehto, Hästö & Pere 2005)
- *theorem, exact match* — Proves theorems and lemmas for variable-exponent Lebesgue modulars, Luxemburg norms, conjugate exponents, and generalized Holder inequalities. (20 declarations; Kováčik & Rákosník 1991; Fan & Zhao 2001; Harjulehto, Hästö & Pere 2005)
- *theorem, exact match* — Proves theorems and lemmas for variable-exponent Lebesgue modulars, Luxemburg norms, conjugate exponents, and generalized Holder inequalities. (20 declarations; Kováčik & Rákosník 1991; Fan & Zhao 2001; Harjulehto, Hästö & Pere 2005)
- *theorem, exact match* — Proves theorems and lemmas for variable-exponent Lebesgue modulars, Luxemburg norms, conjugate exponents, and generalized Holder inequalities. (20 declarations; Kováčik & Rákosník 1991; Fan & Zhao 2001; Harjulehto, Hästö & Pere 2005)
- *theorem, exact match* — Proves theorems and lemmas for variable-exponent Lebesgue modulars, Luxemburg norms, conjugate exponents, and generalized Holder inequalities. (7 declarations; Kováčik & Rákosník 1991; Fan & Zhao 2001; Harjulehto, Hästö & Pere 2005)

**Sources**: [Diening, Harjulehto, Hästö & Ruzicka 2011](https://doi.org/10.1007/978-3-642-18363-8), *Lebesgue and Sobolev Spaces with Variable Exponents*; [Cruz-Uribe & Fiorenza 2013](https://doi.org/10.1007/978-3-0348-0548-3), *Variable Lebesgue Spaces: Foundations and Harmonic Analysis*; [Kováčik & Rákosník 1991](https://doi.org/10.21136/cmj.1991.102493), *On spaces L^(p(x)) and W^(k, p(x))*; [Fan & Zhao 2001](https://doi.org/10.1006/jmaa.2000.7617), *On the Spaces Lp(x)(Ω) and Wm,p(x)(Ω)*; [Harjulehto, Hästö & Pere 2005](https://doi.org/10.14321/realanalexch.30.1.0087), *Variable Exponent Lebesgue Spaces on Metric Spaces: The Hardy-Littlewood Maximal Operator*


### Fractional Integral (Riesz Potential) Boundedness on Variable Lebesgue Spaces

`PaperLib.Analysis.VariableExponent.FractionalIntegral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/VariableExponent/FractionalIntegral.lean) · 14 public theorems · 1 definitions · 1,478 lines

This module proves the Capone–Cruz-Uribe–Fiorenza / Diening–Harjulehto–Hästö–Růžička fractional integral theorem on variable-exponent Lebesgue spaces $L^{p(\cdot)}(E, \mu)$ under standard Lean axioms, together with its ball-indicator norm shift corollaries:

1. **Riesz potential boundedness on $\mathcal{P}^{\log}_+(E, \mu)$**: if $E$ is a nontrivial finite-dimensional real normed space of dimension $n = \dim_{\mathbb{R}} E$ with an additive Haar measure $\mu$, $0 < \theta$, $p_1 \in \mathcal{P}^{\log}(E, \mu)$ satisfies $1 < (p_1)_-$ and $(p_1)_+ < n / \theta$, and $1 / p_2(x) = 1 / p_1(x) - \theta / n$ everywhere, then `TauCeti.rieszPotential μ θ` maps $L^{p_1(\cdot)}(E, \mu)$ boundedly into $L^{p_2(\cdot)}(E, \mu)$ (`exists_enormVarLpNorm_rieszPotential_ennreal_le`, `exists_enormVarLpNorm_rieszPotential_le`, `exists_varLpNorm_rieszPotential_le`, `MemVarLp.rieszPotential`), as does the Bochner-integral Riesz potential operator for vector-valued functions (`exists_eVarLpNorm_integral_rieszKernel_le`).
2. **Ball-indicator lower bound and norm shift**: pointwise domination of ball indicators by the Riesz potential (`ball_indicator_le_rieszPotential`, `closedBall_indicator_le_rieszPotential`) yields the uniform radius shift $r^\theta \lVert \mathbf{1}_B \rVert_{L^{p_2(\cdot)}} \le C \lVert \mathbf{1}_B \rVert_{L^{p_1(\cdot)}}$ (`exists_eVarLpNorm_indicator_ball_rpow_le`, `exists_eVarLpNorm_indicator_closedBall_rpow_le`) and, via Izuki's conjugate ball-product equivalence, the dual conjugate shift $\lVert \mathbf{1}_B \rVert_{L^{p_1'(\cdot)}} r^\theta \le C \lVert \mathbf{1}_B \rVert_{L^{p_2'(\cdot)}}$ and its reciprocal form (`exists_eVarLpNorm_indicator_ball_conjVarExp_mul_rpow_le`, `exists_eVarLpNorm_indicator_closedBall_conjVarExp_mul_rpow_le`, `exists_inv_eVarLpNorm_indicator_closedBall_conjVarExp_le`).
3. **Non-vacuity witnesses**: explicit constant-exponent and non-constant radial log-Hölder instances (`exists_enormVarLpNorm_rieszPotential_const_le`, `exists_enormVarLpNorm_rieszPotential_radialLogHolderVarExp_le`).

**Main declarations**

- `MeasureTheory.exists_enormVarLpNorm_rieszPotential_ennreal_le`, `MeasureTheory.exists_enormVarLpNorm_rieszPotential_le`, `MeasureTheory.exists_varLpNorm_rieszPotential_le`, `MeasureTheory.MemVarLp.rieszPotential`, `MeasureTheory.exists_eVarLpNorm_integral_rieszKernel_le`: Riesz potential boundedness on variable Lebesgue spaces.
- `MeasureTheory.ball_indicator_le_rieszPotential`, `MeasureTheory.closedBall_indicator_le_rieszPotential`, `MeasureTheory.exists_eVarLpNorm_indicator_ball_rpow_le`, `MeasureTheory.exists_eVarLpNorm_indicator_closedBall_rpow_le`, `MeasureTheory.exists_eVarLpNorm_indicator_ball_conjVarExp_mul_rpow_le`, `MeasureTheory.exists_eVarLpNorm_indicator_closedBall_conjVarExp_mul_rpow_le`, `MeasureTheory.exists_inv_eVarLpNorm_indicator_closedBall_conjVarExp_le`: ball-indicator lower bounds and primal/conjugate radius shifts.
- `MeasureTheory.exists_enormVarLpNorm_rieszPotential_const_le`, `MeasureTheory.exists_enormVarLpNorm_rieszPotential_radialLogHolderVarExp_le`: constant and radial log-Hölder witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves theorems and lemmas for Riesz potential and rough fractional integral operator boundedness on variable Lebesgue spaces. (14 declarations; Capone, Cruz-Uribe & Fiorenza 2007; Diening 2004; Kokilashvili & Samko 2003; Izuki 2010)

**Sources**: [Diening, Harjulehto, Hästö & Ruzicka 2011](https://doi.org/10.1007/978-3-642-18363-8), *Lebesgue and Sobolev Spaces with Variable Exponents*; [Kokilashvili, Meskhi, Rafeiro & Samko 2016](https://doi.org/10.1007/978-3-319-21015-5), *Integral Operators in Non-Standard Function Spaces*; [Capone, Cruz-Uribe & Fiorenza 2007](https://doi.org/10.4171/rmi/511), *The fractional maximal operator and fractional integrals on variable L^p spaces*; [Diening 2004](https://doi.org/10.1002/mana.200310157), *Riesz potential and Sobolev embeddings on generalized Lebesgue and Sobolev spaces Lp(.) and Wk,p(.)*; [Kokilashvili & Samko 2003](https://doi.org/10.1515/gmj.2003.145), *Singular Integrals in Weighted Lebesgue Spaces with Variable Exponent*; [Izuki 2010](https://doi.org/10.32917/hmj/1291818849), *Fractional integrals on Herz-Morrey spaces with variable exponent*


### Horizontal Gradients, Formal Adjoints, Sub-Laplacians, and Weak Horizontal Derivatives

`PaperLib.Analysis.VariableExponent.HorizontalGradient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/VariableExponent/HorizontalGradient.lean) · 49 public theorems · 11 definitions · 1,306 lines

Flags: 1 formalization caveat

On an arbitrary smooth manifold `M` equipped with a finite family of tangent vector fields `{X_k}_{k ∈ κ}` and a measure `μ`, this module develops:

1. **Horizontal directional derivatives and horizontal gradients**: `horizDeriv I X k u x := mvfderiv I u x (X k x)` and `horizGrad I X u x : EuclideanSpace ℝ κ := WithLp.toLp 2 (fun k ↦ mvfderiv I u x (X k x))`, with inner-product and Euclidean-norm identities.
2. **Pointwise horizontal differential calculus**: linearity, Leibniz product rule, 1D chain rule, quotient rule with exact zero characterization, logarithmic derivative, and variable-exponent power rules (`horizGrad_rpow_of_pos` and the unified nonnegative case `horizGrad_rpow_of_nonneg` including `u x = 0` when `1 < q x`).
3. **Formal adjoints, canonical and `p(x)`-sub-Laplacians, and weak horizontal derivatives**: the formal adjoint predicate `IsFormalAdjointField`, its canonical Riemannian divergence instantiation `riemannianFormalAdjoint` and Euclidean coordinate instantiation `euclideanFormalAdjoint`, genuine sub-Riemannian frame instantiations on the Heisenberg group (`ℝ × ℝ × ℝ`, `N = 2 < 3`) and Grushin plane (`EuclideanSpace ℝ (Fin 2)`), classical `canonicalSubLaplacian`, `horizAdjointDiv`, and `pSubLaplacian` with classical-to-weak integration by parts, and the distributional weak horizontal gradient `HasWeakHorizGrad` with `C¹` consistency, linearity, a.e. congruence, and a.e. uniqueness.

**Main declarations**

- `Manifold.horizDeriv`, `Manifold.horizDeriv_def`, `Manifold.horizDeriv_apply`, `Manifold.horizGrad`, `Manifold.horizGrad_def`, `Manifold.horizGrad_apply`, `Manifold.inner_horizGrad_eq_sum`, `Manifold.norm_sq_horizGrad_eq_sum`, `Manifold.norm_horizGrad_eq_sqrt_sum`
- `Manifold.horizGrad_const`, `Manifold.horizGrad_zero`, `Manifold.horizGrad_add`, `Manifold.horizGrad_sub`, `Manifold.horizGrad_neg`, `Manifold.horizGrad_const_smul`, `Manifold.horizGrad_mul`, `Manifold.horizGrad_comp_hasDerivAt`, `Manifold.horizGrad_div`, `Manifold.horizGrad_div_eq_zero_iff`, `Manifold.horizGrad_log`, `Manifold.mdifferentiableAt_rpow_of_pos`, `Manifold.horizGrad_rpow_of_pos`, `Manifold.mdifferentiableAt_rpow_of_nonneg`, `Manifold.horizGrad_rpow_of_nonneg`
- `Manifold.IsFormalAdjointField`, `Manifold.isFormalAdjointField_def`, `Manifold.riemannianFormalAdjoint`, `Manifold.riemannianFormalAdjoint_def`, `Manifold.riemannianFormalAdjoint_eq_sub`, `Manifold.isFormalAdjointField_riemannianFormalAdjoint`, `Manifold.euclideanFormalAdjoint`, `Manifold.euclideanFormalAdjoint_def`, `Manifold.isFormalAdjointField_euclideanFormalAdjoint`
- `Manifold.heisenbergHorizFrame`, `Manifold.heisenbergHorizFrame_def`, `Manifold.isFormalAdjointField_heisenbergHorizFrame`, `Manifold.grushinHorizFrame`, `Manifold.grushinHorizFrame_def`, `Manifold.isFormalAdjointField_grushinHorizFrame`
- `Manifold.canonicalSubLaplacian`, `Manifold.canonicalSubLaplacian_def`, `Manifold.horizAdjointDiv`, `Manifold.horizAdjointDiv_def`, `Manifold.pSubLaplacian`, `Manifold.pSubLaplacian_def`, `Manifold.integral_neg_pSubLaplacian_mul_eq`, `Manifold.integral_neg_pSubLaplacian_mul_eq_riemannian`, `Manifold.integral_neg_pSubLaplacian_mul_eq_euclidean`
- `Manifold.HasWeakHorizGrad`, `Manifold.hasWeakHorizGrad_def`, `Manifold.HasWeakHorizGrad.of_contMDiffOn_one`, `Manifold.HasWeakHorizGrad.zero`, `Manifold.HasWeakHorizGrad.add`, `Manifold.HasWeakHorizGrad.sub`, `Manifold.HasWeakHorizGrad.neg`, `Manifold.HasWeakHorizGrad.const_smul`, `Manifold.HasWeakHorizGrad.congr_ae`, `Manifold.HasWeakHorizGrad.ae_eq`, `Manifold.HasWeakHorizGrad.ae_eq_riemannianVolume`, `Manifold.HasWeakHorizGrad.ae_eq_euclidean`

**Literature-linked results**

- *theorem, exact match* — Proves theorems and lemmas for horizontal gradients, formal adjoints, sub-Laplacians, Heisenberg frames, and weak horizontal derivatives on smooth manifolds. (20 declarations; Hörmander 1967; Folland & Stein 1974)
- *theorem, exact match* — Proves theorems and lemmas for horizontal gradients, formal adjoints, sub-Laplacians, Heisenberg frames, and weak horizontal derivatives on smooth manifolds. (20 declarations; Hörmander 1967; Folland & Stein 1974)
- *theorem, exact match* — Proves theorems and lemmas for horizontal gradients, formal adjoints, sub-Laplacians, Heisenberg frames, and weak horizontal derivatives on smooth manifolds. (9 declarations; Hörmander 1967; Folland & Stein 1974)

**Sources**: [Bonfiglioli, Lanconelli & Uguzzoni 2007](https://doi.org/10.1007/978-3-540-71897-0), *Stratified Lie Groups and Potential Theory for their Sub-Laplacians*; [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Hörmander 1967](https://doi.org/10.1007/bf02392081), *Hypoelliptic second order differential equations*; [Folland & Stein 1974](https://doi.org/10.1002/cpa.3160270403), *Estimates for the tangential Cauchy-Riemann complex and analysis on the Heisenberg group*


### Variable-Exponent Lebesgue Spaces $L^{p(\cdot)}(\mu; E)$

`PaperLib.Analysis.VariableExponent.Lebesgue` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/VariableExponent/Lebesgue.lean) · 125 public theorems · 10 definitions · 1,442 lines

Flags: 2 formalization caveats

Theory of variable-exponent Lebesgue spaces $L^{p(\cdot)}(\mu; E)$ for a measure space `(α, μ)`, bounded variable exponent `p : α → ℝ` (`1 ≤ pMin ≤ p x ≤ pMax < ∞` a.e.), and normed / Banach target `E`: classical and $\varepsilon$-modified Young inequalities, modulars and Luxemburg seminorms, unit-ball and sandwich comparisons, Riesz–Fischer completeness of `VariableLp E p μ`, constant-exponent reduction to `eLpNorm`, and the Kov\'a\v{c}ik–R\'akosn\'ik generalized H\"older inequality.

**Main declarations**

- `Real.mul_le_rpow_div_add_rpow_div`, `Real.mul_eq_rpow_div_add_rpow_div_iff`, `Real.HolderConjugate.mul_le_rpow_div_add_rpow_div`, `Real.HolderConjugate.mul_eq_rpow_div_add_rpow_div_iff`, `Real.mul_rpow_sub_one_le_div_rpow_add`, `Real.mul_rpow_sub_one_eq_div_rpow_add_iff`.
- `MeasureTheory.IsBoundedExponent`, `MeasureTheory.IsBoundedVarExponent`, `MeasureTheory.essInf_ge_of_isBoundedExponent`, `MeasureTheory.essSup_le_of_isBoundedExponent`, `MeasureTheory.IsBoundedExponent.of_essInf_essSup`, `MeasureTheory.eVarLpModular`, `MeasureTheory.varLpModular`, `MeasureTheory.eVarLpNorm`, `MeasureTheory.varLpNorm`, `MeasureTheory.varLpNorm_eq_sInf`, `MeasureTheory.MemVarLp`, `MeasureTheory.memVarLp_iff_eVarLpModular_lt_top`, `MeasureTheory.memVarLp_iff_integrable_rpow`.
- `MeasureTheory.eVarLpNorm_le_coe_iff`, `MeasureTheory.varLpModular_div_varLpNorm_eq_one`, `MeasureTheory.varLpNorm_lt_one_iff_modular_lt_one`, `MeasureTheory.varLpNorm_eq_one_iff_modular_eq_one`, `MeasureTheory.one_lt_varLpNorm_iff_one_lt_modular`, `MeasureTheory.varLpNorm_rpow_le_modular_and_le_of_le_one`, `MeasureTheory.varLpNorm_rpow_le_modular_and_le_of_one_le`, `MeasureTheory.tendsto_varLpNorm_sub_iff_tendsto_modular`, `MeasureTheory.min_rpow_le_modular_and_modular_le_max_rpow`.
- `MeasureTheory.VariableLp`, `MeasureTheory.MemVarLp.toVariableLp`, `MeasureTheory.VariableLp.instNormedAddCommGroup`, `MeasureTheory.VariableLp.instNormedSpace`, `MeasureTheory.VariableLp.instCompleteSpace`, `MeasureTheory.eVarLpNorm_const`, `MeasureTheory.nontrivial_variableLp_sin`, `MeasureTheory.not_memVarLp_const_one_volume`.
- `MeasureTheory.IsBoundedExponent.conjugate`, `MeasureTheory.integrable_norm_mul_of_memVarLp`, `MeasureTheory.integral_norm_mul_le_of_memVarLp`, `MeasureTheory.VariableLp.integrable_mul`, `MeasureTheory.VariableLp.integral_abs_mul_le`, `MeasureTheory.VariableLp.integrable_inner`, `MeasureTheory.VariableLp.integral_abs_inner_le`.

**Literature-linked results**

- *theorem, exact match* — Proves theorems and lemmas for variable-exponent Lebesgue modulars, Luxemburg norms, conjugate exponents, and generalized Holder inequalities. (20 declarations; Kováčik & Rákosník 1991; Fan & Zhao 2001; Harjulehto, Hästö & Pere 2005)
- *theorem, exact match* — Proves theorems and lemmas for variable-exponent Lebesgue modulars, Luxemburg norms, conjugate exponents, and generalized Holder inequalities. (20 declarations; Kováčik & Rákosník 1991; Fan & Zhao 2001; Harjulehto, Hästö & Pere 2005)
- *theorem, exact match* — Proves theorems and lemmas for variable-exponent Lebesgue modulars, Luxemburg norms, conjugate exponents, and generalized Holder inequalities. (20 declarations; Kováčik & Rákosník 1991; Fan & Zhao 2001; Harjulehto, Hästö & Pere 2005)
- *theorem, exact match* — Proves theorems and lemmas for variable-exponent Lebesgue modulars, Luxemburg norms, conjugate exponents, and generalized Holder inequalities. (20 declarations; Kováčik & Rákosník 1991; Fan & Zhao 2001; Harjulehto, Hästö & Pere 2005)
- *theorem, exact match* — Proves theorems and lemmas for variable-exponent Lebesgue modulars, Luxemburg norms, conjugate exponents, and generalized Holder inequalities. (20 declarations; Kováčik & Rákosník 1991; Fan & Zhao 2001; Harjulehto, Hästö & Pere 2005)
- *theorem, exact match* — Proves theorems and lemmas for variable-exponent Lebesgue modulars, Luxemburg norms, conjugate exponents, and generalized Holder inequalities. (20 declarations; Kováčik & Rákosník 1991; Fan & Zhao 2001; Harjulehto, Hästö & Pere 2005)
- *theorem, exact match* — Proves theorems and lemmas for variable-exponent Lebesgue modulars, Luxemburg norms, conjugate exponents, and generalized Holder inequalities. (5 declarations; Kováčik & Rákosník 1991; Fan & Zhao 2001; Harjulehto, Hästö & Pere 2005)

**Sources**: [Diening, Harjulehto, Hästö & Ruzicka 2011](https://doi.org/10.1007/978-3-642-18363-8), *Lebesgue and Sobolev Spaces with Variable Exponents*; [Cruz-Uribe & Fiorenza 2013](https://doi.org/10.1007/978-3-0348-0548-3), *Variable Lebesgue Spaces: Foundations and Harmonic Analysis*; [Kováčik & Rákosník 1991](https://doi.org/10.21136/cmj.1991.102493), *On spaces L^(p(x)) and W^(k, p(x))*; [Fan & Zhao 2001](https://doi.org/10.1006/jmaa.2000.7617), *On the Spaces Lp(x)(Ω) and Wm,p(x)(Ω)*; [Harjulehto, Hästö & Pere 2005](https://doi.org/10.14321/realanalexch.30.1.0087), *Variable Exponent Lebesgue Spaces on Metric Spaces: The Hardy-Littlewood Maximal Operator*


### Log-Hölder Continuous Variable Exponents and Indicator Sandwich Bounds

`PaperLib.Analysis.VariableExponent.LogHolder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/VariableExponent/LogHolder.lean) · 77 public theorems · 11 definitions · 1,447 lines

Flags: 1 formalization caveat

This module develops the log-Hölder continuity theory of variable exponents on normed spaces `(E, μ)` together with Euclidean log-Hölder classes, Dalmasso–Scotto Gaussian decay classes, Cruz-Uribe–Fiorenza tail modular bounds, and general measurable-set indicator sandwich bounds:

1. **Log-Hölder predicates and limit at infinity** (`IsLocalLogHolder`, `IsLogHolderAtInfinity`, `IsNekvindaLogHolderAtInfinity`, `varExpInfty`, `IsGlobalLogHolderVarExp`): equivalence with Nekvinda's two-point decay condition, continuity of locally log-Hölder exponents, pointwise range bounds `varExpMin μ p ≤ p x ≤ varExpMax μ p`, and limit-at-infinity bounds `varExpMin μ p ≤ varExpInfty p ≤ varExpMax μ p`.
2. **Algebraic and Lipschitz stability**: closure of `IsGlobalLogHolderVarExp` under constants, Lipschitz compositions on `[p_-, p_+]`, Hölder conjugation `conjVarExp`, Nakai–Sawano mixed exponents `nakaiSawanoExp`, constant rescaling `p / q₀`, and reciprocal shifts `1 / p₂ = 1 / p₁ - θ`.
3. **General indicator sandwich bounds**: sharp `min`/`max` power sandwich (pointwise and almost-everywhere) and positivity/finiteness for measurable set indicators in variable Lebesgue spaces on arbitrary measure spaces.
4. **Non-vacuity witnesses**: radial globally log-Hölder family `radialLogHolderVarExp c ε x = c + ε / (1 + ‖x‖ ^ 2)` with exact `varExpInfty = c`, `varExpMin = c`, and `varExpMax = c + ε`.
5. **Euclidean log-Hölder, Gaussian, and tail comparison theory** (`VariableLebesgue`): subset classes $LH_0(E)$, $LH_\infty(E)$, $LH(E)$, reciprocal class $\mathcal{P}_d^{\log}$, Dalmasso–Scotto Gaussian class $\mathcal{P}_{\gamma_d}^\infty(\mathbb{R}^d)$, Cruz-Uribe–Fiorenza modular tail inequalities, and bridges to `MeasureTheory` log-Hölder predicates.

**Main declarations**

- `MeasureTheory.IsLocalLogHolder`, `MeasureTheory.IsLogHolderAtInfinity`, `MeasureTheory.IsNekvindaLogHolderAtInfinity`, `MeasureTheory.varExpInfty`, `MeasureTheory.IsGlobalLogHolderVarExp`, `MeasureTheory.isLogHolderAtInfinity_iff_isNekvindaLogHolderAtInfinity`, `MeasureTheory.continuous_of_isLocalLogHolder`: log-Hölder predicates and limit at infinity.
- `MeasureTheory.isGlobalLogHolderVarExp_const`, `MeasureTheory.IsGlobalLogHolderVarExp.comp_lipschitzOn`, `MeasureTheory.IsGlobalLogHolderVarExp.conjVarExp`, `MeasureTheory.IsGlobalLogHolderVarExp.nakaiSawanoExp`, `MeasureTheory.IsGlobalLogHolderVarExp.div_const`, `MeasureTheory.IsGlobalLogHolderVarExp.of_inv_sub_const`: stability of global log-Hölder exponents.
- `MeasureTheory.lintegral_indicator_one_div_rpow`, `MeasureTheory.eVarLpNorm_indicator_one_le_max_rpow_ae`, `MeasureTheory.min_rpow_le_eVarLpNorm_indicator_one_ae`, `MeasureTheory.eVarLpNorm_indicator_one_le_max_rpow`, `MeasureTheory.min_rpow_le_eVarLpNorm_indicator_one`, `MeasureTheory.eVarLpNorm_indicator_one_pos`, `MeasureTheory.eVarLpNorm_indicator_one_lt_top`: indicator modular and sandwich bounds.
- `MeasureTheory.radialLogHolderVarExp`, `MeasureTheory.isGlobalLogHolderVarExp_radialLogHolderVarExp`, `MeasureTheory.varExpInfty_radialLogHolderVarExp`, `MeasureTheory.varExpMin_radialLogHolderVarExp`, `MeasureTheory.varExpMax_radialLogHolderVarExp`: non-vacuity witnesses.
- `MeasureTheory.VariableLebesgue.IsLocalLogHolder`, `MeasureTheory.VariableLebesgue.IsLogHolderAtInf`, `MeasureTheory.VariableLebesgue.IsLogHolder`, `MeasureTheory.VariableLebesgue.MemPdLog`, `MeasureTheory.VariableLebesgue.MemPGammaInf`, `MeasureTheory.VariableLebesgue.MemPGammaInf.isLogHolderAtInf`, `MeasureTheory.VariableLebesgue.memPGammaInf_iff_exp_bounds`, `MeasureTheory.VariableLebesgue.rpow_le_exp_mul_rpow_add_tail`, `MeasureTheory.VariableLebesgue.rpow_expInf_le_exp_mul_rpow_add_tail`, `MeasureTheory.VariableLebesgue.integral_rpow_le_rpow_expInf_add_tail`, `MeasureTheory.VariableLebesgue.integral_rpow_expInf_le_rpow_add_tail`, `MeasureTheory.VariableLebesgue.isLogHolderAtInf_univ_iff`, `MeasureTheory.VariableLebesgue.IsLocalLogHolder.toMeasureTheory`, `MeasureTheory.VariableLebesgue.IsLocalLogHolder.continuous`, `MeasureTheory.VariableLebesgue.IsLogHolder.isGlobalLogHolderVarExp`: Euclidean classes, Dalmasso–Scotto characterization, tail comparison, and `MeasureTheory` bridges.

**Literature-linked results**

- *theorem, exact match* — Proves theorems and lemmas for log-Holder continuity of variable exponents, ball-indicator norm equivalences, and Hardy-Littlewood maximal boundedness. (20 declarations; Diening 2004; Nekvinda 2004; Lerner 2005)
- *theorem, exact match* — Proves theorems and lemmas for log-Holder continuity of variable exponents, ball-indicator norm equivalences, and Hardy-Littlewood maximal boundedness. (20 declarations; Diening 2004; Nekvinda 2004; Lerner 2005)
- *theorem, exact match* — Proves theorems and lemmas for log-Holder continuity of variable exponents, ball-indicator norm equivalences, and Hardy-Littlewood maximal boundedness. (11 declarations; Diening 2004; Nekvinda 2004; Lerner 2005)
- *theorem, exact match* — Proves theorems and lemmas for log-Holder variable exponents, tail modular comparisons, and maximal operator boundedness on L^p(.)(R^n). (20 declarations; Diening 2004; Nekvinda 2004; Lerner 2005)
- *theorem, exact match* — Proves integral modular tail comparisons and bridges between Euclidean and normed-space log-Holder variable exponent classes. (6 declarations; Diening 2004; Nekvinda 2004; Lerner 2005)

**Sources**: [Diening, Harjulehto, Hästö & Ruzicka 2011](https://doi.org/10.1007/978-3-642-18363-8), *Lebesgue and Sobolev Spaces with Variable Exponents*; [Cruz-Uribe & Fiorenza 2013](https://doi.org/10.1007/978-3-0348-0548-3), *Variable Lebesgue Spaces: Foundations and Harmonic Analysis*; [Diening 2004](https://doi.org/10.7153/mia-07-27), *Maximal function on generalized Lebesgue spaces L^p(.)*; [Nekvinda 2004](https://doi.org/10.7153/mia-07-28), *Hardy-Littlewood maximal operator on L^p(x) (R)*; [Lerner 2005](https://doi.org/10.1007/s00209-005-0818-5), *Some remarks on the Hardy-Littlewood maximal function on variable Lp spaces*


### Hardy–Littlewood Maximal Operator Boundedness on Variable Lebesgue Spaces

`PaperLib.Analysis.VariableExponent.Maximal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/VariableExponent/Maximal.lean) · 14 public theorems · 1 definitions · 904 lines

This module develops the boundedness theory of the centred Hardy–Littlewood maximal operator `TauCeti.maximalFunction` on variable-exponent Lebesgue spaces $L^{p(\cdot)}(E, \mu)$:

1. **Integrable power decay and Diening's pointwise log-Hölder comparison**: integrability of $(e + \lVert x \rVert)^{-\gamma}$ for $\gamma > \dim_{\mathbb{R}} E$ (`lintegral_exp_one_add_norm_rpow_neg_lt_top`) and Diening's pointwise power-comparison lemma for values in $[0, 1]$ under log-Hölder oscillation (`rpow_le_const_mul_rpow_add_decay`).
2. **The maximal-boundedness class $\mathcal{B}(E, \mu)$** (`IsMaximalBoundedVarExp`): boundedness of `TauCeti.maximalFunction` on $L^{p(\cdot)}(E, \mu)$ for extended nonnegative measurable functions, with universe-polymorphic transfer to arbitrary extended-normed and seminormed targets (`IsMaximalBoundedVarExp.enormVarLpNorm_maximalFunction_le`, `IsMaximalBoundedVarExp.varLpNorm_maximalFunction_le`, `IsMaximalBoundedVarExp.memVarLp_maximalFunction`).
3. **Cruz-Uribe–Fiorenza–Neugebauer / Nekvinda theorem**: every globally log-Hölder variable exponent `p` with `1 < varExpMin μ p` on a nontrivial finite-dimensional real normed space with an additive Haar measure belongs to $\mathcal{B}(E, \mu)$ (`IsGlobalLogHolderVarExp.isMaximalBoundedVarExp`), together with conjugate stability (`IsGlobalLogHolderVarExp.conjVarExp_isMaximalBoundedVarExp`) and explicit constant and radial non-vacuity witnesses (`isMaximalBoundedVarExp_const`, `isMaximalBoundedVarExp_radialLogHolderVarExp`).
4. **Izuki's conjugate ball-product bound from $\mathcal{B}(E, \mu)$**: every exponent `p ∈ \mathcal{B}(E, \mu)` with `1 < varExpMin μ p` satisfies the uniform ball-product estimate $\lVert \mathbf{1}_B \rVert_{L^{p(\cdot)}} \lVert \mathbf{1}_B \rVert_{L^{p'(\cdot)}} \le C\,\mu(B)$ for open and closed balls (`IsMaximalBoundedVarExp.exists_eVarLpNorm_indicator_ball_mul_conjVarExp_le`, `IsMaximalBoundedVarExp.exists_eVarLpNorm_indicator_closedBall_mul_conjVarExp_le`).

**Main declarations**

- `MeasureTheory.lintegral_exp_one_add_norm_rpow_neg_lt_top`, `MeasureTheory.rpow_le_const_mul_rpow_add_decay`: decay integrability and Diening's pointwise comparison lemma.
- `MeasureTheory.IsMaximalBoundedVarExp`, `MeasureTheory.isMaximalBoundedVarExp_iff`, `MeasureTheory.IsMaximalBoundedVarExp.isVariableExponent`, `MeasureTheory.IsMaximalBoundedVarExp.congr_ae`, `MeasureTheory.IsMaximalBoundedVarExp.enormVarLpNorm_maximalFunction_le`, `MeasureTheory.IsMaximalBoundedVarExp.varLpNorm_maximalFunction_le`, `MeasureTheory.IsMaximalBoundedVarExp.memVarLp_maximalFunction`: the class $\mathcal{B}(E, \mu)$ and its norm-transfer API.
- `MeasureTheory.IsGlobalLogHolderVarExp.isMaximalBoundedVarExp`, `MeasureTheory.IsGlobalLogHolderVarExp.conjVarExp_isMaximalBoundedVarExp`, `MeasureTheory.isMaximalBoundedVarExp_const`, `MeasureTheory.isMaximalBoundedVarExp_radialLogHolderVarExp`: the Cruz-Uribe–Fiorenza–Neugebauer / Nekvinda maximal theorem and witnesses.
- `MeasureTheory.IsMaximalBoundedVarExp.exists_eVarLpNorm_indicator_ball_mul_conjVarExp_le`, `MeasureTheory.IsMaximalBoundedVarExp.exists_eVarLpNorm_indicator_closedBall_mul_conjVarExp_le`: Izuki's conjugate ball-product bound from $\mathcal{B}(E, \mu)$.

**Literature-linked results**

- *theorem, exact match* — Proves theorems and lemmas for log-Holder continuity of variable exponents, ball-indicator norm equivalences, and Hardy-Littlewood maximal boundedness. (14 declarations; Diening 2004; Nekvinda 2004; Lerner 2005)

**Sources**: [Diening, Harjulehto, Hästö & Ruzicka 2011](https://doi.org/10.1007/978-3-642-18363-8), *Lebesgue and Sobolev Spaces with Variable Exponents*; [Cruz-Uribe & Fiorenza 2013](https://doi.org/10.1007/978-3-0348-0548-3), *Variable Lebesgue Spaces: Foundations and Harmonic Analysis*; [Diening 2004](https://doi.org/10.7153/mia-07-27), *Maximal function on generalized Lebesgue spaces L^p(.)*; [Nekvinda 2004](https://doi.org/10.7153/mia-07-28), *Hardy-Littlewood maximal operator on L^p(x) (R)*; [Lerner 2005](https://doi.org/10.1007/s00209-005-0818-5), *Some remarks on the Hardy-Littlewood maximal function on variable Lp spaces*


### Variable-Exponent Energy Potentials and Compact Sublevels

`PaperLib.Analysis.VariableExponent.Potential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/VariableExponent/Potential.lean) · 23 public theorems · 2 definitions · 739 lines

Flags: 2 formalization caveats

Variational theory of the weighted variable-exponent Dirichlet–absorption energy \[ \Phi_{p, a}(u) = \int_{\Omega} \frac{a(x)}{p(x)} \|\nabla u(x)\|^{p(x)} \, \mathrm{d}\mu(x) + \int_{\Omega} \frac{1}{p(x)} |u(x)|^{p(x)} \, \mathrm{d}\mu(x) \] on $W^{1,p(\cdot)}(\Omega)$ and its extension by $+\infty$ to $L^2(\Omega)$ (proved under standard Lean axioms):

- Weighted energy (`MeasureTheory.varWeightedEnergyVal`): integrability, convexity, and coercivity (`MeasureTheory.norm_toW1pTwoL_sq_le_varWeightedEnergyVal`, `MeasureTheory.norm_variableW1p_bound_of_varWeightedEnergyVal`).
- Extended-real $L^2(\Omega)$ potential (`MeasureTheory.varWeightedEnergy`): effective domain, convex epigraph, lower semicontinuity (`MeasureTheory.lowerSemicontinuous_varWeightedEnergy`), weak sublevel closedness, and bounded sublevel compactness on bounded Lipschitz domains (`MeasureTheory.isCompact_inter_closedBall_sublevel_varWeightedEnergy`, `MeasureTheory.hasCompactSublevelOnBounded_varWeightedEnergy`).

**Public declarations** (extracted from source; the module docstring lists none)

`varWeightedEnergyVal`, `varWeightedEnergyVal_def`, `integrable_varWeightedEnergyVal_grad`, `integrable_varWeightedEnergyVal_val`, `varWeightedEnergyVal_nonneg`, `varWeightedEnergyVal_zero`, `varWeightedEnergyVal_mono_weight`, `convexOn_varWeightedEnergyVal`, `varLpModular_add_le_varWeightedEnergyVal`, `norm_variableW1p_bound_of_varWeightedEnergyVal`, `norm_toW1pTwoL_sq_le_varWeightedEnergyVal`, `varWeightedEnergy`, `varWeightedEnergy_def`, `varWeightedEnergy_toL2L`, `varWeightedEnergy_eq_top_iff`, `varWeightedEnergy_ne_top_iff`, `effectiveDomain_varWeightedEnergy_eq_range_toL2L`, `varWeightedEnergy_ne_bot`, `varWeightedEnergy_nonneg`, `varWeightedEnergy_zero`, `convex_epigraph_varWeightedEnergy`, `lowerSemicontinuous_varWeightedEnergy`, `isClosed_weak_sublevel_varWeightedEnergy`, `isCompact_inter_closedBall_sublevel_varWeightedEnergy`, `hasCompactSublevelOnBounded_varWeightedEnergy`

**Literature-linked results**

- *theorem, exact match* — Proves theorems and lemmas for weighted variable-exponent Dirichlet-absorption energy potentials, subdifferential characterizations, and Yotsutani evolution families. (20 declarations; Yotsutani 1979; Fan & Zhang 2002; Fan & Guan 2010)
- *theorem, exact match* — Proves theorems and lemmas for weighted variable-exponent Dirichlet-absorption energy potentials, subdifferential characterizations, and Yotsutani evolution families. (3 declarations; Yotsutani 1979; Fan & Zhang 2002; Fan & Guan 2010)

**Sources**: [Růžička 2000](https://doi.org/10.1007/bfb0104029), *Electrorheological Fluids: Modeling and Mathematical Theory*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Yotsutani 1979](https://doi.org/10.2969/jmsj/03140623), *Evolution equations associated with the subdifferentials*; [Fan & Zhang 2002](https://doi.org/10.1016/s0362-546x(02)00150-5), *Existence of solutions for p(x)-Laplacian Dirichlet problem*; [Fan & Guan 2010](https://doi.org/10.1016/j.na.2010.03.010), *Uniform convexity of Musielak–Orlicz–Sobolev spaces and applications*


### Subdifferentials and Nonautonomous Potential Families for Variable-Exponent Energies

`PaperLib.Analysis.VariableExponent.PotentialSubdifferential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/VariableExponent/PotentialSubdifferential.lean) · 16 public theorems · 4 definitions · 1,023 lines

Subdifferential characterization and nonautonomous Yotsutani potential-family structure for the weighted variable-exponent Dirichlet–absorption energy `MeasureTheory.varWeightedEnergy` on $L^2(\Omega)$ (proved under standard Lean axioms):

- Continuous dual weak $p(\cdot)$-Laplacian + absorption operator (`MeasureTheory.varWeightedGradDual`): evaluation formula, convex subgradient inequality, monotonicity, coercivity (`MeasureTheory.varWeightedGradDual_coercive`), and hemicontinuity (`MeasureTheory.varWeightedGradDual_hemicontinuous`).
- $L^2(\Omega)$-subdifferential identification (`MeasureTheory.mem_subdifferential_varWeightedEnergy_iff`), single-valuedness (`MeasureTheory.subsingleton_subdifferential_varWeightedEnergy`), and zero subgradient at the origin (`MeasureTheory.zero_mem_subdifferential_varWeightedEnergy_zero`).
- Nonautonomous Yotsutani potential families (`MeasureTheory.varWeightedPotentialFamily`, `MeasureTheory.isYotsutaniPotentialFamily_varWeightedPotentialFamily`, `MeasureTheory.hasCompactSublevelOnBounded_varWeightedPotentialFamily`) and concrete witnesses on $(0, 1) \subseteq \mathbb{R}$, smooth test functions (`-\Delta \varphi + \varphi`), and the two-dimensional unit ball.

**Public declarations** (extracted from source; the module docstring lists none)

`varWeightedGradDual`, `varWeightedGradDual_apply`, `varWeightedEnergyVal_add_gradDual_le`, `varWeightedGradDual_monotone`, `varWeightedGradDual_coercive`, `varWeightedGradDual_hemicontinuous`, `mem_subdifferential_varWeightedEnergy_iff`, `subsingleton_subdifferential_varWeightedEnergy`, `zero_mem_subdifferential_varWeightedEnergy_zero`, `varWeightedPotentialFamily`, `varWeightedPotentialFamily_def`, `varWeightedPotentialFamily_apply`, `isYotsutaniPotentialFamily_varWeightedPotentialFamily`, `hasCompactSublevelOnBounded_varWeightedPotentialFamily`, `varWeightedEnergyVal_pos_sin_Ioo`, `exists_nonzero_mem_subdifferential_varWeightedEnergy_sin`, `mem_subdifferential_varWeightedEnergy_const_two_ofTestFunction`, `isYotsutaniPotentialFamily_and_hasCompactSublevelOnBounded_ball_sin`

**Literature-linked results**

- *theorem, exact match* — Proves theorems and lemmas for weighted variable-exponent Dirichlet-absorption energy potentials, subdifferential characterizations, and Yotsutani evolution families. (16 declarations; Yotsutani 1979; Fan & Zhang 2002; Fan & Guan 2010)

**Sources**: [Růžička 2000](https://doi.org/10.1007/bfb0104029), *Electrorheological Fluids: Modeling and Mathematical Theory*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Yotsutani 1979](https://doi.org/10.2969/jmsj/03140623), *Evolution equations associated with the subdifferentials*; [Fan & Zhang 2002](https://doi.org/10.1016/s0362-546x(02)00150-5), *Existence of solutions for p(x)-Laplacian Dirichlet problem*; [Fan & Guan 2010](https://doi.org/10.1016/j.na.2010.03.010), *Uniform convexity of Musielak–Orlicz–Sobolev spaces and applications*


### Rough Fractional Integral Operators and Constant-Exponent Boundedness

`PaperLib.Analysis.VariableExponent.RoughFractionalIntegral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/VariableExponent/RoughFractionalIntegral.lean) · 18 public theorems · 1 definitions · 941 lines

This module defines the extended nonnegative rough fractional integral operator $$I_{|\Omega|, \theta}(f)(x) := \int_{\mathbb{R}^n} \frac{|\Omega(x - y)|}{|x - y|^{n - \theta}} \lVert f(y) \rVert \, dy$$ on `EuclideanSpace ℝ (Fin n)` (`n ≥ 1`) with Lebesgue measure, establishes its basic API, exterior polar integration, spherical $L^t(S^{n-1})$ monotonicity, Young's convolution inequality for extended nonnegative functions, the local dyadic-ball rough maximal estimate, and constant-exponent boundedness $L^p(\mathbb{R}^n) \to L^q(\mathbb{R}^n)$.

**Main declarations**

- `MeasureTheory.eRoughRieszPotential`: extended nonnegative rough fractional integral operator with complete same-file API (`eRoughRieszPotential_def`, `eRoughRieszPotential_enorm`, `eRoughRieszPotential_mono_ae`, `eRoughRieszPotential_congr_ae`, `eRoughRieszPotential_zero`, `eRoughRieszPotential_const_smul`, `eRoughRieszPotential_const_mul_ennreal`, `eRoughRieszPotential_const_smul_kernel`, `eRoughRieszPotential_add_le`, `eRoughRieszPotential_tsum_le`, `measurable_eRoughRieszPotential`, `enorm_integral_roughRiesz_le`).
- `MeasureTheory.ae_zero_of_eSphereLpNorm_eq_zero`, `MeasureTheory.setLIntegral_compl_ball_roughKernel_rpow_eq`, `MeasureTheory.eSphereLpNorm_le_of_le`: vanishing propagation from the unit sphere, exterior polar integration for rough Riesz kernels, and monotonicity of spherical $L^t(S^{n-1})$ norms.
- `MeasureTheory.lintegral_conv_rpow_le`: Young's convolution inequality for extended nonnegative functions on additive Haar measure spaces.
- `MeasureTheory.setLIntegral_ball_roughRiesz_le`: inner-ball rough Riesz domination by the $s'$-power Hardy–Littlewood maximal function.
- `MeasureTheory.exists_eLpNorm_eRoughRieszPotential_le`: constant-exponent $L^p \to L^q$ boundedness of `eRoughRieszPotential` via Hedberg's dyadic-ball optimization and the Hardy–Littlewood maximal inequality.

**Literature-linked results**

- *theorem, exact match* — Proves theorems and lemmas for Riesz potential and rough fractional integral operator boundedness on variable Lebesgue spaces. (18 declarations; Capone, Cruz-Uribe & Fiorenza 2007; Diening 2004; Kokilashvili & Samko 2003; Izuki 2010)

**Sources**: [Diening, Harjulehto, Hästö & Ruzicka 2011](https://doi.org/10.1007/978-3-642-18363-8), *Lebesgue and Sobolev Spaces with Variable Exponents*; [Kokilashvili, Meskhi, Rafeiro & Samko 2016](https://doi.org/10.1007/978-3-319-21015-5), *Integral Operators in Non-Standard Function Spaces*; [Capone, Cruz-Uribe & Fiorenza 2007](https://doi.org/10.4171/rmi/511), *The fractional maximal operator and fractional integrals on variable L^p spaces*; [Diening 2004](https://doi.org/10.1002/mana.200310157), *Riesz potential and Sobolev embeddings on generalized Lebesgue and Sobolev spaces Lp(.) and Wk,p(.)*; [Kokilashvili & Samko 2003](https://doi.org/10.1515/gmj.2003.145), *Singular Integrals in Weighted Lebesgue Spaces with Variable Exponent*; [Izuki 2010](https://doi.org/10.32917/hmj/1291818849), *Fractional integrals on Herz-Morrey spaces with variable exponent*


### Rough Fractional Integral (Rough Riesz Potential) Boundedness on Variable Lebesgue Spaces

`PaperLib.Analysis.VariableExponent.RoughRieszPotential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/VariableExponent/RoughRieszPotential.lean) · 5 public theorems · 1 definitions · 1,371 lines

This module proves variable-exponent $L^{p_1(\cdot)}(\mathbb{R}^n) \to L^{p_2(\cdot)}(\mathbb{R}^n)$ boundedness of the rough fractional integral operator `MeasureTheory.eRoughRieszPotential` $$I_{|\Omega|, \theta}(f)(x) = \int_{\mathbb{R}^n} \frac{|\Omega(x - y)|}{\lVert x - y \rVert^{n - \theta}} \lVert f(y) \rVert \, dy$$ on `EuclideanSpace ℝ (Fin n)` (`n ≥ 1`), together with its real Luxemburg-norm, `MemVarLp`, Bochner-integral, and worked-example corollaries:

1. **Variable-exponent rough Riesz potential boundedness**: if $n \ge 1$, $0 < \theta$, $1 < s$, $p_1 \in \mathcal{P}^{\log}(\mathbb{R}^n)$ satisfies $1 < (p_1)_-$, $(p_1)_+ < n / \theta$, $(p_1')_+ < s$, and $1 / p_2(x) = 1 / p_1(x) - \theta / n$ everywhere on $\mathbb{R}^n$, then there exists a constant $C > 0$ depending only on $(n, \theta, s, p_1, p_2)$ such that for every degree-zero homogeneous kernel $\Omega \in L^s(S^{n-1})$ and every function $f \colon \mathbb{R}^n \to F$ with $\lVert f(\cdot) \rVert$ Lebesgue-a.e. measurable, $$\lVert I_{|\Omega|, \theta}(f) \rVert_{L^{p_2(\cdot)}(\mathbb{R}^n)} \le C \, \lVert \Omega \rVert_{L^s(S^{n-1})} \lVert f \rVert_{L^{p_1(\cdot)}(\mathbb{R}^n)}$$ (`exists_enormVarLpNorm_eRoughRieszPotential_le`, `exists_varLpNorm_eRoughRieszPotential_le`, `MemVarLp.eRoughRieszPotential`), as well as the corresponding Bochner-integral bound (`exists_eVarLpNorm_integral_roughRiesz_le`).
2. **Worked example (coordinate rough kernel and radial log-Hölder exponent)**: explicit instantiation on the normalized coordinate rough kernel `coordRoughKernel n i` and the non-constant radial log-Hölder exponent `radialLogHolderVarExp c ε` whenever $1 < c$, $0 < \varepsilon$, $c + \varepsilon < n / \theta$, and $c / (c - 1) < s$ (`exists_enormVarLpNorm_eRoughRieszPotential_coordRoughKernel_radialLogHolder`).

**Main declarations**

- `MeasureTheory.exists_enormVarLpNorm_eRoughRieszPotential_le`, `MeasureTheory.exists_varLpNorm_eRoughRieszPotential_le`, `MeasureTheory.MemVarLp.eRoughRieszPotential`, `MeasureTheory.exists_eVarLpNorm_integral_roughRiesz_le`: variable-exponent boundedness of extended-nonnegative and Bochner rough fractional integral operators on $\mathbb{R}^n$.
- `MeasureTheory.exists_enormVarLpNorm_eRoughRieszPotential_coordRoughKernel_radialLogHolder`: worked example for `coordRoughKernel n i` and `radialLogHolderVarExp c ε`.

**Literature-linked results**

- *theorem, exact match* — Proves theorems and lemmas for Riesz potential and rough fractional integral operator boundedness on variable Lebesgue spaces. (5 declarations; Capone, Cruz-Uribe & Fiorenza 2007; Diening 2004; Kokilashvili & Samko 2003; Izuki 2010)

**Sources**: [Diening, Harjulehto, Hästö & Ruzicka 2011](https://doi.org/10.1007/978-3-642-18363-8), *Lebesgue and Sobolev Spaces with Variable Exponents*; [Kokilashvili, Meskhi, Rafeiro & Samko 2016](https://doi.org/10.1007/978-3-319-21015-5), *Integral Operators in Non-Standard Function Spaces*; [Capone, Cruz-Uribe & Fiorenza 2007](https://doi.org/10.4171/rmi/511), *The fractional maximal operator and fractional integrals on variable L^p spaces*; [Diening 2004](https://doi.org/10.1002/mana.200310157), *Riesz potential and Sobolev embeddings on generalized Lebesgue and Sobolev spaces Lp(.) and Wk,p(.)*; [Kokilashvili & Samko 2003](https://doi.org/10.1515/gmj.2003.145), *Singular Integrals in Weighted Lebesgue Spaces with Variable Exponent*; [Izuki 2010](https://doi.org/10.32917/hmj/1291818849), *Fractional integrals on Herz-Morrey spaces with variable exponent*


### Variable-Exponent Sobolev Spaces $W^{1,p(\cdot)}(\Omega)$

`PaperLib.Analysis.VariableExponent.Sobolev` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/VariableExponent/Sobolev.lean) · 56 public theorems · 23 definitions · 1,175 lines

Flags: 1 formalization caveat

Theory of constant-exponent embeddings on finite measure spaces and first-order variable-exponent Sobolev spaces $W^{1,p(\cdot)}(\Omega)$ on open subsets $\Omega$ of real inner product spaces, proved under standard Lean axioms:

- Pointwise power comparison `Real.rpow_le_one_add_rpow` and continuous linear injective embeddings `MeasureTheory.VariableLp.toLpL` ($L^{p(\cdot)}(\mu; F) \hookrightarrow L^q(\mu; F)$ for $1 \le q \le p^-$ on finite measure spaces) and `MeasureTheory.VariableLp.toL2L` (when $2 \le p^-$).
- First-order variable-exponent Sobolev space `MeasureTheory.VariableW1p` as a closed Banach subspace of $L^{p(\cdot)}(\Omega; \mathbb{R}) \times L^{p(\cdot)}(\Omega; E)$ characterized by distributional integration by parts against smooth compactly supported test functions (`MeasureTheory.mem_variableW1pSubmodule_iff`, `MeasureTheory.VariableW1p.hasWeakFDerivOn`).
- Joint Luxemburg Sobolev norm `MeasureTheory.varW1pLuxemburgNorm` and two-sided equivalence with the component norm sum `‖u‖ + ‖∇u‖` (`MeasureTheory.varW1pLuxemburgNorm_eq_max`, `MeasureTheory.half_norm_le_varW1pLuxemburgNorm_and_le_norm`).
- Smooth test-function embedding `MeasureTheory.VariableW1p.ofTestFunctionₗ`, constant-exponent Sobolev embeddings `MeasureTheory.VariableW1p.toW1pL`, `MeasureTheory.VariableW1p.toW1pMinL`, `MeasureTheory.VariableW1p.toW1pTwoL`, and `MeasureTheory.VariableW1p.toL2L`, and norm density of `Set.range MeasureTheory.VariableW1p.toL2L` in $L^2(\Omega)$ (`MeasureTheory.VariableW1p.dense_range_toL2L`, `MeasureTheory.VariableW1p.denseRange_toL2L`).

**Public declarations** (extracted from source; the module docstring lists none)

`rpow_le_one_add_rpow`, `MemVarLp.memLp_of_le`, `MemVarLp.eLpNorm_toReal_le_of_le`, `memLp_of_le`, `toLpL`, `coeFn_toLpL`, `norm_toLpL_le`, `toLpL_injective`, `toL2L`, `coeFn_toL2L`, `norm_toL2L_le`, `toL2L_injective`, `VariableSobolev1Jet`, `variableW1pSubmodule`, `mem_variableW1pSubmodule_iff`, `VariableW1p`, `valueL`, `value`, `valueL_apply`, `gradientL`, `gradient`, `gradientL_apply`, `value_zero`, `gradient_zero`, `value_add`, `gradient_add`, `value_neg`, `gradient_neg`, `value_sub`, `gradient_sub`, `value_smul`, `gradient_smul`, `ext`, `norm_eq_add`, `norm_value_le`, `norm_gradient_le`, `integral_lineDeriv_add_inner_eq_zero`, `hasWeakFDerivOn`, `mk`, `value_mk` …

**Literature-linked results**

- *theorem, exact match* — Proves theorems and lemmas for first-order variable-exponent Sobolev spaces W^(1,p(.))(Omega) and constant-exponent finite-measure embeddings. (20 declarations; Fan & Zhao 2001; Edmunds & Rákosník 2000; Kováčik & Rákosník 1991)
- *theorem, exact match* — Proves theorems and lemmas for first-order variable-exponent Sobolev spaces W^(1,p(.))(Omega) and constant-exponent finite-measure embeddings. (20 declarations; Fan & Zhao 2001; Edmunds & Rákosník 2000; Kováčik & Rákosník 1991)
- *theorem, exact match* — Proves theorems and lemmas for first-order variable-exponent Sobolev spaces W^(1,p(.))(Omega) and constant-exponent finite-measure embeddings. (16 declarations; Fan & Zhao 2001; Edmunds & Rákosník 2000; Kováčik & Rákosník 1991)

**Sources**: [Diening, Harjulehto, Hästö & Ruzicka 2011](https://doi.org/10.1007/978-3-642-18363-8), *Lebesgue and Sobolev Spaces with Variable Exponents*; [Maz'ya 2011](https://doi.org/10.1007/978-3-642-15564-2), *Sobolev Spaces*; [Fan & Zhao 2001](https://doi.org/10.1006/jmaa.2000.7617), *On the Spaces Lp(x)(Ω) and Wm,p(x)(Ω)*; [Edmunds & Rákosník 2000](https://doi.org/10.4064/sm-143-3-267-293), *Sobolev embeddings with variable exponent*; [Kováčik & Rákosník 1991](https://doi.org/10.21136/cmj.1991.102493), *On spaces L^(p(x)) and W^(k, p(x))*


