# Sobolev Symmetrization

Area `PaperLib.Analysis.SobolevSymmetrization` of DeepMind's PaperLib: 19 modules, 346 public theorems, 82 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BrothersZiemer` | 7 | Brothers–Ziemer Equality Theorem and Domain-Symmetry Sharpness |
| `CoareaDistribution` | 9 | Distribution Continuity and Pólya–Szegő Equality / Perimeter-Deficit Bridge |
| `CoareaRadialProfile` | 2 | Radial Weak-Derivative Calculus and Exact Coarea Energy Identity for `u*` |
| `CoareaShell` | 31 | Fleming–Rishel Coarea Shell Identity and Distribution-Function Derivative Bounds |
| `CriticalMoserTrudinger` | 20 | The Critical Moser–Trudinger Inequality and Truncated Exponential Estimates in `W^{1,n}_0(Ω)` |
| `DistributionAC` | 3 | Absolute Continuity of the Distribution Function Under Non-Flatness |
| `Extremal` | 7 | Sobolev Extremals, Euler–Lagrange Equations, and Critical Non-Attainment |
| `GlobalPolyaSzego` | 28 | Whole-Space Symmetric Decreasing Rearrangement and Pólya–Szegő Inequality in `W^{1,p}(E)` |
| `HeatKernelDirichlet` | 15 | Heat-Kernel Characterization of Dirichlet Energy and `D^{1,2}_0` Lifting |
| `MoserTrudinger` | 25 | The Sharp Subcritical Moser–Trudinger Inequality in `W^{1,n}_0(Ω)` |
| `PolyaSzego` | 34 | The Pólya–Szegő Symmetrization Inequality in `W^{1,p}_0(Ω)` |
| `PolyaSzegoStability` | 8 | Cianchi–Esposito–Fusco–Trombetti Quantitative Pólya–Szegő Theorem |
| `QuantitativePolyaSzego` | 25 | Quantitative Pólya–Szegő Deficit, Flat-Gradient Ratio, and Brothers–Ziemer Rigidity |
| `RadialPLaplacian` | 43 | Radial `p`-Laplacian Sobolev Calculus, Ball Green Functions, and Moser Log Profiles |
| `SobolevConstant` | 27 | Sharp Sobolev Constants and Complex-Pair Sobolev Modulus |
| `SplicedBubble` | 11 | Three-Piece Spliced Radial Talenti Bubble Profiles and Sobolev Assembly |
| `Talenti` | 19 | Talenti's Sharp Critical Sobolev Inequality |
| `TalentiSplicing` | 5 | Sharp Critical Sobolev Constant and Spliced Talenti Potentials on Balls |
| `WholeSpace` | 27 | Whole-Space Schwarz Symmetrization, Pólya–Szegő Inequality, and Riesz–Choquard Monotonicity |

### Brothers–Ziemer Equality Theorem and Domain-Symmetry Sharpness

`PaperLib.Analysis.SobolevSymmetrization.BrothersZiemer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SobolevSymmetrization/BrothersZiemer.lean) · 7 public theorems · 7 definitions · 895 lines

This module proves the Pólya–Szegő equality characterization of J. E. Brothers and W. P. Ziemer, *Minimal rearrangements of Sobolev functions*, J. Reine Angew. Math. **384** (1988), 153–179, Theorem 1.1, completely under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Brothers–Ziemer equality theorem (`SobolevSymmetrization.brothers_ziemer_eq`)**: for `n ≥ 2`, `1 < p < ∞`, any bounded open set `Ω ⊆ ℝⁿ`, and any almost-everywhere nonnegative `u ∈ W^{1,p}_0(Ω)` attaining equality in the Pólya–Szegő inequality whose Schwarz symmetrization `u*` has measure-zero flat-gradient set inside `{0 < u* < essSup_Ω u}` (compared in `ℝ≥0∞` so unbounded `u` when `1 < p ≤ n` are handled soundly), there exists `x₀ ∈ ℝⁿ` such that the zero-extensions of `u` and `u*(· + x₀)` agree almost everywhere on `ℝⁿ`.
2. **Domain-rigidity and specialization corollaries**:
- `SobolevSymmetrization.exists_translate_ae_eq_of_polyaSzego_eq_of_pos_ae`: when `0 < u` almost everywhere on `Ω`, domain translation equality `volume (symmDiff Ω ((-x₀) +ᵥ Ω*)) = 0` (equivalently `Ω =ᵐ[volume] (-x₀) +ᵥ Ω*`) holds in addition to function translation equality.
- `SobolevSymmetrization.exists_translate_ae_eq_of_polyaSzego_eq_of_essSup_ne_top` and `SobolevSymmetrization.exists_translate_ae_eq_of_polyaSzego_eq_two`: ergonomic interfaces when `essSup_Ω u` is finite and for `p = 2`.
3. **Base-case and hypothesis-sharpness theorems**:
- `SobolevSymmetrization.polyaSzego_and_translate_eq_of_radial_antitone`: unconditional radial equality base case on `B(0, R)` for all `n ≥ 1` and `1 < p < ∞`.
- `SobolevSymmetrization.exists_domain_asymmetry_polyaSzego_eq_witness` and `SobolevSymmetrization.not_brothersZiemerStatement_two`: on the connected planar open set `Ω = B(0, 2) ∪ B((2, 0), 1) ⊆ ℝ²`, the zero-extension of the radial unit cone on `B(0, 1)` satisfies Pólya–Szegő equality, `0 < volume {u > 0}`, and measure-zero flat-gradient set on `{0 < u*}` (hence inside `{0 < u* < essSup u}`), yet `0 < volume (symmDiff Ω ((-x₀) +ᵥ Ω*))` for every `x₀ ∈ ℝ²`, refuting `BrothersZiemerStatement 2 p hp1 hp_top` for all `1 < p < ∞` when almost-everywhere positivity on `Ω` is omitted.

**Main results**

- `SobolevSymmetrization.brothers_ziemer_eq`, `SobolevSymmetrization.exists_translate_ae_eq_of_polyaSzego_eq_of_pos_ae`, `SobolevSymmetrization.exists_translate_ae_eq_of_polyaSzego_eq_of_essSup_ne_top`, `SobolevSymmetrization.exists_translate_ae_eq_of_polyaSzego_eq_two`.
- `SobolevSymmetrization.polyaSzego_and_translate_eq_of_radial_antitone`, `SobolevSymmetrization.exists_domain_asymmetry_polyaSzego_eq_witness`, `SobolevSymmetrization.not_brothersZiemerStatement_two`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for Brothers-Ziemer equality characterization in the Polya-Szego symmetrization inequality and domain-asymmetry sharpness witnesses. (3 declarations; Brothers & Ziemer 1988; Pólya & Szegő 1951; Fleming & Rishel 1960; Chlebík, Cianchi & Fusco 2005)
- *theorem, exact match* — Brothers-Ziemer equality theorem characterizing nonnegative W^(1,p)_0 functions attaining equality in the Polya-Szego inequality as translates of their Schwarz rearrangement. (1 declaration; Brothers & Ziemer 1988; Chlebík, Cianchi & Fusco 2005; Almgren & Lieb 1989)
- *theorem, close match* — Corollary specializing Brothers-Ziemer rigidity to almost-everywhere strictly positive Sobolev functions with Polya-Szego equality. (1 declaration; Brothers & Ziemer 1988; Chlebík, Cianchi & Fusco 2005)
- *theorem, close match* — Corollary specializing Brothers-Ziemer rigidity to essentially bounded nonnegative Sobolev functions attaining Polya-Szego equality. (1 declaration; Brothers & Ziemer 1988; Chlebík, Cianchi & Fusco 2005)
- *theorem, close match* — Corollary giving the Hilbert-space p = 2 specialization of the Brothers-Ziemer equality theorem. (1 declaration; Brothers & Ziemer 1988; Cianchi, Esposito, Fusco & Trombetti 2008)

**Sources**: [Kawohl 1985](https://doi.org/10.1007/bfb0075060), *Rearrangements and Convexity of Level Sets in PDE*; [Baernstein II 2019](https://doi.org/10.1017/9781139020244), *Symmetrization in Analysis*; [Brothers & Ziemer 1988](https://doi.org/10.1515/crll.1988.384.153), *Minimal rearrangements of Sobolev functions*; [Pólya & Szegő 1951](https://doi.org/10.1515/9781400882663), *Isoperimetric Inequalities in Mathematical Physics*; [Fleming & Rishel 1960](https://doi.org/10.1007/bf01236935), *An integral formula for total gradient variation*; [Chlebík, Cianchi & Fusco 2005](https://doi.org/10.4007/annals.2005.162.525), *The perimeter inequality under Steiner symmetrization: Cases of equality*; [Almgren & Lieb 1989](https://doi.org/10.1090/s0894-0347-1989-1002633-4), *Symmetric Decreasing Rearrangement Is Sometimes Continuous*; [Cianchi, Esposito, Fusco & Trombetti 2008](https://doi.org/10.1515/crelle.2008.005), *A quantitative Pólya-Szegö principle*


### Distribution Continuity and Pólya–Szegő Equality / Perimeter-Deficit Bridge

`PaperLib.Analysis.SobolevSymmetrization.CoareaDistribution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SobolevSymmetrization/CoareaDistribution.lean) · 9 public theorems · 0 definitions · 971 lines

This module builds on `PaperLib.Analysis.SobolevSymmetrization.CoareaRadialProfile` to establish the coarea-distribution bridge for Schwarz symmetrization `u*` of `u ∈ W^{1,p}_0(Ω)` (`1 < p < ∞`) on bounded open subsets `Ω ⊆ ℝⁿ`:

1. **Distribution equality and continuity under non-flatness**: `μ_{u*}(t) = μ_u(t)` on `[0, ∞)`, and `μ_u` is continuous on `(0, M₀)` whenever `{∇u* = 0} ∩ {0 < u* < M₀}` is null.
2. **Pólya–Szegő equality and `p = 2` perimeter-deficit bridge**: under Pólya–Szegő equality `∫_Ω ‖∇u‖^p = ∫_{Ω*} ‖∇u*‖^p`, superlevel perimeters agree a.e. on `(0, ∞)`; for `p = 2`, we obtain the quantitative Cianchi–Esposito–Fusco–Trombetti (CEFT) perimeter-deficit inequalities.
3. **Non-vacuity witness**: explicit verification on the planar unit-disk torsion stress function.

**Main declarations**

- `TauCeti.distributionFun_schwarzSymmetrization_eq_of_nonneg`, `TauCeti.continuousAt_distributionFun_of_schwarzSymmetrization_flat_null`, `TauCeti.continuousOn_distributionFun_Ioo_of_schwarzSymmetrization_flat_null`.
- `TauCeti.ae_perimeter_eq_perimeter_schwarzSymmetrization_of_polyaSzego_eq`, `TauCeti.continuousOn_and_ae_perimeter_eq_of_polyaSzego_eq`.
- `TauCeti.setIntegral_perimeter_sq_sub_schwarzSymmetrization_sq_div_le`, `TauCeti.setIntegral_perimeter_sub_schwarzSymmetrization_sq_div_le`, `TauCeti.sq_setIntegral_perimeter_sub_schwarzSymmetrization_Ioo_le`.
- `TauCeti.exists_coarea_distribution_witness`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for distribution-function continuity and the coarea-perimeter deficit bridge for Schwarz symmetrization of W^(1,p)_0 functions. (9 declarations; Fleming & Rishel 1960; Brothers & Ziemer 1988; Cianchi, Esposito, Fusco & Trombetti 2008; Chlebík, Cianchi & Fusco 2005)

**Sources**: [Evans & Gariepy 2015](https://doi.org/10.1201/b18333), *Measure Theory and Fine Properties of Functions, Revised Edition*; [Ziemer 1989](https://doi.org/10.1007/978-1-4612-1015-3), *Weakly Differentiable Functions*; [Fleming & Rishel 1960](https://doi.org/10.1007/bf01236935), *An integral formula for total gradient variation*; [Brothers & Ziemer 1988](https://doi.org/10.1515/crll.1988.384.153), *Minimal rearrangements of Sobolev functions*; [Cianchi, Esposito, Fusco & Trombetti 2008](https://doi.org/10.1515/crelle.2008.005), *A quantitative Pólya-Szegö principle*; [Chlebík, Cianchi & Fusco 2005](https://doi.org/10.4007/annals.2005.162.525), *The perimeter inequality under Steiner symmetrization: Cases of equality*


### Radial Weak-Derivative Calculus and Exact Coarea Energy Identity for `u*`

`PaperLib.Analysis.SobolevSymmetrization.CoareaRadialProfile` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SobolevSymmetrization/CoareaRadialProfile.lean) · 2 public theorems · 1 definitions · 1,312 lines

This module develops the radial weak-derivative calculus for the Schwarz symmetrization `u*` of `u ∈ W^{1,p}_0(Ω)` (`0 < n`, `1 < p < ∞`) on bounded open subsets `Ω ⊆ ℝⁿ`, establishing:

1. **Radial weak-derivative identification**: the radial profile `g₀` of `u*` satisfies `HasWeakLineDerivOn` on `(0, ∞)` with derivative given by the spherical average `g'` of the radial component of `∇u*`, admitting a continuous antitone representative `v` vanishing on `[R, ∞)` with `∇u*(x) = (g'(|x|) / |x|) x` a.e. on `B(0, R)`.
2. **Exact coarea energy identity**: `∫_{Ω*} ‖∇u*‖^p = ∫_0^∞ P({u* > t})^p / (-μ_{u*}'(t))^{p-1} dt`.

**Main declarations**

- `TauCeti.radialProfile_continuous_and_gradient_ae`;
- `TauCeti.setIntegral_norm_gradient_rpow_schwarzSymmetrization_eq_perimeter_div`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for radial weak-derivative calculus and exact coarea energy identity for the Schwarz symmetrization of W^(1,p)_0 functions. (2 declarations; Fleming & Rishel 1960; Brothers & Ziemer 1988; Pólya & Szegő 1951)

**Sources**: [Ziemer 1989](https://doi.org/10.1007/978-1-4612-1015-3), *Weakly Differentiable Functions*; [Kesavan 2006](https://doi.org/10.1142/6071), *Symmetrization and Applications*; [Fleming & Rishel 1960](https://doi.org/10.1007/bf01236935), *An integral formula for total gradient variation*; [Brothers & Ziemer 1988](https://doi.org/10.1515/crll.1988.384.153), *Minimal rearrangements of Sobolev functions*; [Pólya & Szegő 1951](https://doi.org/10.1515/9781400882663), *Isoperimetric Inequalities in Mathematical Physics*


### Fleming–Rishel Coarea Shell Identity and Distribution-Function Derivative Bounds

`PaperLib.Analysis.SobolevSymmetrization.CoareaShell` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SobolevSymmetrization/CoareaShell.lean) · 31 public theorems · 1 definitions · 1,367 lines

This module provides reusable (under standard Lean axioms) coarea shell, distribution-function derivative, and radial measure/spherical-average machinery for `u ∈ W^{1,p}_0(Ω)` (`1 ≤ p < ∞` and `1 < p < ∞`) on bounded open subsets `Ω ⊆ ℝⁿ`:

1. **Fleming–Rishel coarea shell identity**: for `0 ≤ t₁` and `u ∈ W^{1,p}_0(Ω)` (`1 ≤ p < ∞`), superlevel sets `{x ∈ Ω | t < |u x|}` have finite perimeter for almost every `t ∈ (0, ∞)` and `∫_{t₁}^{t₂} P({x ∈ Ω | t < |u x|}) dt = ∫_{{x ∈ Ω | t₁ < |u x| ≤ t₂}} ‖∇u x‖ dx` (together with the `0 ≤ u` version without `|·|`).
2. **Shell Hölder and distribution-function derivative bounds**: for `1 < p < ∞`, `(∫_{t₁}^{t₂} P({x ∈ Ω | t < |u x|}) dt)^p ≤ (μ_u(t₁) - μ_u(t₂))^{p-1} ∫_{t₁ < |u| ≤ t₂} ‖∇u‖^p` (and `p = 2`), plus differentiation to the pointwise / integral inequality `∫_A P({t < |u|})^p / (-μ_u'(t))^{p-1} dt ≤ ∫_{|u| ∈ A} ‖∇u‖^p`.
3. **Measure and radial spherical-average helpers**: `measure_le_volume_of_Ioc_le`, `antitoneOn_of_continuousOn_ae_eq`, `norm_integral_rpow_le_of_isFiniteMeasure`, and `radialAvg_measurable_and_integrableOn`.

**Main declarations**

- `TauCeti.distributionFun_restrict_eq`, `TauCeti.distributionFun_restrict_eq_of_nonneg`, `TauCeti.measureReal_shell_abs_eq`.
- `TauCeti.ae_perimeter_setOf_lt_abs_lt_top`, `TauCeti.ae_perimeter_setOf_lt_abs_lt_top_Ioi`, `TauCeti.ae_perimeter_setOf_lt_lt_top_of_nonneg`, `TauCeti.integrableOn_perimeter_setOf_lt_abs_Ioo`, `TauCeti.setIntegral_perimeter_setOf_lt_abs_Ioo`, `TauCeti.setIntegral_perimeter_setOf_lt_Ioo_of_nonneg`.
- `TauCeti.rpow_setIntegral_perimeter_Ioo_le`, `TauCeti.sq_setIntegral_perimeter_Ioo_le`, `TauCeti.rpow_setIntegral_perimeter_Ioo_le_of_nonneg`, `TauCeti.sq_setIntegral_perimeter_Ioo_le_of_nonneg`.
- `TauCeti.ae_hasDerivAt_distributionFun`, `TauCeti.deriv_distributionFun_nonpos`, `TauCeti.integrable_neg_deriv_distributionFun`, `TauCeti.setIntegral_neg_deriv_distributionFun_le`, `TauCeti.ae_neg_deriv_distributionFun_pos_of_perimeter_pos`, `TauCeti.integrableOn_perimeter_rpow_div_neg_deriv_distributionFun`, `TauCeti.setIntegral_perimeter_rpow_div_neg_deriv_distributionFun_le`, `TauCeti.setIntegral_perimeter_rpow_div_neg_deriv_distributionFun_le_of_nonneg`.
- `TauCeti.measure_le_volume_of_Ioc_le`, `TauCeti.exists_mem_Ioo_ae_eq`, `TauCeti.antitoneOn_of_continuousOn_ae_eq`, `TauCeti.norm_integral_rpow_le_of_isFiniteMeasure`, `TauCeti.radialAvg_measurable_and_integrableOn`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for Fleming-Rishel coarea shell identities, distribution-function derivative bounds, and radial spherical-average calculus on bounded domains. (31 declarations; Fleming & Rishel 1960; Brothers & Ziemer 1988; Lions, Alvino & Trombetti 1990)

**Sources**: [Evans & Gariepy 2015](https://doi.org/10.1201/b18333), *Measure Theory and Fine Properties of Functions, Revised Edition*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Fleming & Rishel 1960](https://doi.org/10.1007/bf01236935), *An integral formula for total gradient variation*; [Brothers & Ziemer 1988](https://doi.org/10.1515/crll.1988.384.153), *Minimal rearrangements of Sobolev functions*; [Lions, Alvino & Trombetti 1990](https://doi.org/10.1016/s0294-1449(16)30303-1), *Comparison results for elliptic and parabolic equations via Schwarz symmetrization*


### The Critical Moser–Trudinger Inequality and Truncated Exponential Estimates in `W^{1,n}_0(Ω)`

`PaperLib.Analysis.SobolevSymmetrization.CriticalMoserTrudinger` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SobolevSymmetrization/CriticalMoserTrudinger.lean) · 20 public theorems · 5 definitions · 1,428 lines

This module establishes the **critical** (`β = moserCritExp n = α_n`) Moser–Trudinger inequality in `W^{1,n}_0(Ω)` on bounded open domains `Ω ⊆ ℝⁿ` (`2 ≤ n`) **under standard Lean axioms** via Schwarz symmetrization (`PolyaSzego`), 1D Hölder decomposition on radial Lipschitz profiles, and Fatou's lemma, together with the truncated exponential series `truncatedMoserExp` and its superhomogeneity and critical energy-scaled integral estimates:

1. **Truncated Moser exponential**: `truncatedMoserExp n α y = exp(α |y|^{n/(n-1)}) - ∑_{k=0}^{n-2} (α |y|^{n/(n-1)})^k / k!`, with nonnegativity, `≤ exp`, monotone dependence on `|y|` and `α`, power-series representation, single-term lower bounds `x^m / m! ≤ truncatedMoserExp`, and superhomogeneity `truncatedMoserExp n α y ≤ c^n · truncatedMoserExp n α (y / c)` for `0 < c ≤ 1`.
2. **Critical 1D radial estimate**: for radial Lipschitz profiles `g` on `[0, R]` with `g(R) = 0` and `ω_{n-1} ∫_0^R |g'(r)|^n r^{n-1} dr ≤ 1`, splitting `{r ∈ (0, R) | -λ ≤ α_n g(r)^q - n log(R/r)}` at `n log(R/r) = 2(n-1)λ` and applying Hölder on `(r₂, R]` and `(r₁, r₂]` plus Bernoulli's inequality bounds the logarithmic measure of each layer `λ = k + 1` linearly in `λ`, yielding `∫_{B_R} exp(α_n g(|x|)^{n/(n-1)}) dx ≤ moserCriticalConstant n · |B_R|`.
3. **Critical Moser–Trudinger inequality on `W^{1,n}_0(Ω)`**: for bounded open `Ω ⊆ ℝⁿ` (`2 ≤ n`) and `u ∈ W^{1,n}_0(Ω)` with `‖∇ u‖_{L^n(Ω)} ≤ M` (`M > 0`), `∫_Ω exp(α_n (|u| / M)^{n/(n-1)}) ≤ moserCriticalConstant n · |Ω|` (in `∫⁻`, `IntegrableOn`, and `∫` forms).
4. **Energy-scaled truncated exponential bound**: for `u ∈ W^{1,n}_0(Ω)` with `‖∇ u‖_{L^n(Ω)} ≤ 1`, `∫_Ω truncatedMoserExp n (α_n) u ≤ moserCriticalConstant n · |Ω| · ∫_Ω ‖∇ u‖^n`.

**Main declarations**

- `SobolevSymmetrization.truncatedMoserExp`, `SobolevSymmetrization.truncatedMoserExp_nonneg`, `SobolevSymmetrization.truncatedMoserExp_le_exp`, `SobolevSymmetrization.truncatedMoserExp_mono_abs`, `SobolevSymmetrization.truncatedMoserExp_mono_alpha`, `SobolevSymmetrization.truncatedMoserExp_eq_tsum`, `SobolevSymmetrization.truncatedMoserExp_le_pow_mul_div`, `SobolevSymmetrization.inv_mul_truncatedMoserExp_le_div`, `SobolevSymmetrization.rpow_div_factorial_le_truncatedMoserExp`.
- `SobolevSymmetrization.moserCriticalConstant`, `SobolevSymmetrization.moserCriticalConstant_pos`.
- `SobolevSymmetrization.setLIntegral_exp_criticalMoserTrudinger_le_of_norm_gradient_le`, `SobolevSymmetrization.integrableOn_exp_criticalMoserTrudinger_of_norm_gradient_le`, `SobolevSymmetrization.setIntegral_exp_criticalMoserTrudinger_le_of_norm_gradient_le`, `SobolevSymmetrization.setLIntegral_exp_criticalMoserTrudinger_le_of_norm_gradient_le_one`, `SobolevSymmetrization.integrableOn_exp_criticalMoserTrudinger_of_norm_gradient_le_one`, `SobolevSymmetrization.setIntegral_exp_criticalMoserTrudinger_le_of_norm_gradient_le_one`, `SobolevSymmetrization.integrableOn_truncatedMoserExp_critical_of_norm_gradient_le_one`, `SobolevSymmetrization.setIntegral_truncatedMoserExp_critical_le`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for the critical Moser-Trudinger inequality and truncated exponential integral bounds in W^(1,n)_0 via Schwarz symmetrization. (20 declarations; Trudinger 1967; Ruf 2005; Li & Ruf 2008; Lam & Lu 2013)

**Sources**: [Kesavan 2006](https://doi.org/10.1142/6071), *Symmetrization and Applications*; [Baernstein II 2019](https://doi.org/10.1017/9781139020244), *Symmetrization in Analysis*; [Trudinger 1967](https://doi.org/10.1512/iumj.1968.17.17028), *On Imbeddings into Orlicz Spaces and Some Applications*; [Ruf 2005](https://doi.org/10.1016/j.jfa.2004.06.013), *A sharp Trudinger–Moser type inequality for unbounded domains in R2*; [Li & Ruf 2008](https://doi.org/10.1512/iumj.2008.57.3137), *A sharp Trudinger-Moser type inequality for unbounded domains in R^n*; [Lam & Lu 2013](https://doi.org/10.1016/j.jde.2013.04.005), *A new approach to sharp Moser–Trudinger and Adams type inequalities: A rearrangement-free argument*; [Yang 2006](https://doi.org/10.1016/j.jfa.2006.06.002), *A sharp form of Moser–Trudinger inequality in high dimension*


### Absolute Continuity of the Distribution Function Under Non-Flatness

`PaperLib.Analysis.SobolevSymmetrization.DistributionAC` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SobolevSymmetrization/DistributionAC.lean) · 3 public theorems · 0 definitions · 767 lines

This module establishes the Brothers–Ziemer characterization of local absolute continuity of the distribution function `μ_u(t) = |{x ∈ Ω : |u(x)| > t}|` for `u ∈ W^{1,p}_0(Ω)` (`0 < n`, `1 < p < ∞`) on bounded open subsets `Ω ⊆ ℝⁿ`:

1. **Distribution absolute-continuity equivalence on `(0, M₀)`**: `μ_u` is absolutely continuous on every compact subinterval `[a, b] ⊆ (0, M₀)` if and only if the flat-gradient set of the Schwarz symmetrization `{x ∈ Ω* | ∇u*(x) = 0 ∧ 0 < u*(x) < M₀}` has Lebesgue measure zero.
2. **Essential-supremum specialization**: equivalence in `ℝ≥0∞` for `‖u‖_{L^∞(Ω)} ∈ [0, ∞]` (handling both bounded and unbounded `W^{1,p}_0` functions when `1 < p ≤ n`).
3. **Witness (under standard Lean axioms)**: explicit verification on the planar unit-disk torsion stress function on `(0, 1 / 4)`.

**Main declarations**

- `SobolevSymmetrization.absolutelyContinuousOnInterval_distributionFun_iff_flat_null`;
- `SobolevSymmetrization.absolutelyContinuousOnInterval_distributionFun_iff_flat_null_essSup`;
- `SobolevSymmetrization.exists_distributionFun_absolutelyContinuous_witness`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for Brothers-Ziemer characterization of local absolute continuity of the distribution function under measure-zero flat-gradient sets. (3 declarations; Brothers & Ziemer 1988; Fleming & Rishel 1960; Chlebík, Cianchi & Fusco 2005)

**Sources**: [Ziemer 1989](https://doi.org/10.1007/978-1-4612-1015-3), *Weakly Differentiable Functions*; [Kawohl 1985](https://doi.org/10.1007/bfb0075060), *Rearrangements and Convexity of Level Sets in PDE*; [Brothers & Ziemer 1988](https://doi.org/10.1515/crll.1988.384.153), *Minimal rearrangements of Sobolev functions*; [Fleming & Rishel 1960](https://doi.org/10.1007/bf01236935), *An integral formula for total gradient variation*; [Chlebík, Cianchi & Fusco 2005](https://doi.org/10.4007/annals.2005.162.525), *The perimeter inequality under Steiner symmetrization: Cases of equality*


### Sobolev Extremals, Euler–Lagrange Equations, and Critical Non-Attainment

`PaperLib.Analysis.SobolevSymmetrization.Extremal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SobolevSymmetrization/Extremal.lean) · 7 public theorems · 2 definitions · 869 lines

Variational attainment, Euler–Lagrange equations, and critical non-attainment for the sharp Sobolev constants `TauCeti.esobolevConstant` / `TauCeti.sobolevConstant` on `W^{1,p}_0(Ω, μ)` (`TauCeti.W1p0`) over a finite-dimensional real inner product space `E` with additive Haar measure `μ`:

**Main declarations**

- `TauCeti.exists_nonneg_extremal_subcritical`: direct-method existence of nonnegative extremals on bounded nonempty open `Ω` in the subcritical/borderline regime (`1 < p < ∞`, `1 ≤ q < ∞`, `p⁻¹ < q⁻¹ + (finrank ℝ E)⁻¹`).
- `TauCeti.exists_nonneg_extremal_top`: existence of nonnegative continuous extremals attaining the sharp supercritical `L^∞` Sobolev constant (`finrank ℝ E < p < ∞`).
- `TauCeti.eulerLagrange_of_extremal`, `TauCeti.eulerLagrange_of_nonneg_extremal`: weak `p`-Laplace Euler–Lagrange equations satisfied by nontrivial and nonnegative extremals (`1 < p < ∞`, `1 < q < ∞`).
- `TauCeti.not_exists_extremal_critical`: non-attainment of the critical Sobolev constant on bounded open domains (`1 < p < finrank ℝ E`, `q⁻¹ + (finrank ℝ E)⁻¹ = p⁻¹`).
- `TauCeti.exists_nonneg_extremal_unitBall_two`, `TauCeti.not_exists_extremal_critical_unitBall`: concrete non-vacuity witnesses on Euclidean unit balls in `EuclideanSpace ℝ (Fin 2)` and `EuclideanSpace ℝ (Fin 3)`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for variational attainment of subcritical Sobolev extremals, Euler-Lagrange equations, and critical non-attainment on bounded domains. (7 declarations; Talenti 1976; Aubin 1976; Brézis & Lieb 1983; Cordero-Erausquin, Nazaret & Villani 2003)

**Sources**: [Struwe 1996](https://doi.org/10.1007/978-3-662-03212-1), *Variational Methods*; [Attouch, Buttazzo & Michaille 2006](https://doi.org/10.1137/1.9780898718782), *Variational Analysis in Sobolev and BV Spaces*; [Talenti 1976](https://doi.org/10.1007/bf02418013), *Best constant in Sobolev inequality*; [Aubin 1976](https://doi.org/10.4310/jdg/1214433725), *Problèmes isopérimétriques et espaces de Sobolev*; [Brézis & Lieb 1983](https://doi.org/10.1090/s0002-9939-1983-0699419-3), *A Relation Between Pointwise Convergence of Functions and Convergence of Functionals*; [Cordero-Erausquin, Nazaret & Villani 2003](https://doi.org/10.1016/s0001-8708(03)00080-x), *A mass-transportation approach to sharp Sobolev and Gagliardo–Nirenberg inequalities*


### Whole-Space Symmetric Decreasing Rearrangement and Pólya–Szegő Inequality in `W^{1,p}(E)`

`PaperLib.Analysis.SobolevSymmetrization.GlobalPolyaSzego` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SobolevSymmetrization/GlobalPolyaSzego.lean) · 28 public theorems · 2 definitions · 984 lines

This module constructs the whole-space symmetric decreasing (Schwarz) rearrangement operator on `TauCeti.W1p μ (⊤ : Opens E) p` for every `1 < p < ∞` and additive Haar measure `μ` on a finite-dimensional real inner product space `E`, and proves the whole-space Pólya–Szegő gradient inequality under standard Lean axioms:

1. **Whole-space Sobolev Schwarz symmetrization** (`MeasureTheory.w1pSchwarzSymmetrization`): combines density of smooth compactly supported test functions `C_c^∞(E)` in `W^{1,p}(E)` (`TauCeti.W1p.denseRange_ofTestFunctionₗ_top`), the compact-support Lipschitz Pólya–Szegő inequality (`TauCeti.integral_norm_gradient_toReal_schwarzRearrangement_rpow_le`), `L^p` contraction of Schwarz rearrangement (`TauCeti.eLpNorm_edist_schwarzRearrangement_le`), weak sequential compactness (`TauCeti.W1p.exists_subseq_tendsto_toWeakSpace`), and weak lower semicontinuity of the `L^p` gradient norm.
2. **Algebraic, order, and invariance properties**: almost-everywhere nonnegativity, behavior on `0`, `-u`, and `|u|`, idempotence, dependence only on the almost-everywhere modulus `|u|`, and invariance under rigid affine isometries (`MeasureTheory.w1pSchwarzSymmetrization_compAffineIsometryEquivL`).
3. **Whole-space Pólya–Szegő gradient inequality**: norm, `eLpNorm`, `p`-th power Bochner integral, and `H^1` (`p = 2`) Dirichlet energy forms.
4. **Equimeasurability and `L^q` preservation**: equimeasurability of `‖u*‖ₑ` with `‖u‖ₑ`, preservation of `eLpNorm` and `MemLp` for all `q ∈ [0, ∞]`, `L^p` value norm equality, and `L^q` power lower/Bochner integral and `Integrable` preservation for all `0 < q < ∞`.
5. **Radial decreasing profile and `H^1_{\mathrm{rad}}(E)` membership**: explicit profile identity via `TauCeti.schwarzRearrangementProfile`, existence of a nonnegative radially antitone profile on `(0, ∞)`, orthogonal invariance and membership in `TauCeti.w1pRadialSubspace E` for `p = 2`, and an explicit translated radial bump witness on `ℝ^3`.

**Main declarations**

- `MeasureTheory.w1pSchwarzSymmetrization`, `MeasureTheory.schwarzRearrangement_ofReal_abs_value_ae_ne_top`, `MeasureTheory.w1pSchwarzSymmetrization_value_ae`, `MeasureTheory.w1pSchwarzSymmetrization_value_ae_restrict`, `MeasureTheory.w1pSchwarzSymmetrization_eq_of_value_ae`, `MeasureTheory.w1pSchwarzSymmetrization_eq_of_value_ae_restrict`.
- `MeasureTheory.w1pSchwarzSymmetrization_nonneg_ae`, `MeasureTheory.w1pSchwarzSymmetrization_zero`, `MeasureTheory.w1pSchwarzSymmetrization_neg`, `MeasureTheory.w1pSchwarzSymmetrization_congr_abs_ae`, `MeasureTheory.w1pSchwarzSymmetrization_abs_eq`, `MeasureTheory.w1pSchwarzSymmetrization_idem`, `MeasureTheory.w1pSchwarzSymmetrization_compAffineIsometryEquivL`.
- `MeasureTheory.norm_gradient_w1pSchwarzSymmetrization_le`, `MeasureTheory.eLpNorm_gradient_w1pSchwarzSymmetrization_le`, `MeasureTheory.integral_norm_gradient_w1pSchwarzSymmetrization_rpow_le`, `MeasureTheory.integral_norm_gradient_w1pSchwarzSymmetrization_sq_le`.
- `MeasureTheory.equimeasurable_w1pSchwarzSymmetrization`, `MeasureTheory.eLpNorm_value_w1pSchwarzSymmetrization`, `MeasureTheory.memLp_value_w1pSchwarzSymmetrization_iff`, `MeasureTheory.norm_value_w1pSchwarzSymmetrization`, `MeasureTheory.lintegral_enorm_rpow_w1pSchwarzSymmetrization`, `MeasureTheory.integrable_abs_rpow_w1pSchwarzSymmetrization_iff`, `MeasureTheory.integral_abs_rpow_w1pSchwarzSymmetrization`.
- `MeasureTheory.value_w1pSchwarzSymmetrization_eq_profile_ae`, `MeasureTheory.exists_radial_profile_w1pSchwarzSymmetrization`, `MeasureTheory.w1pLinearIsometryEquiv_w1pSchwarzSymmetrization`, `MeasureTheory.mem_w1pRadialSubspace_w1pSchwarzSymmetrization`, `MeasureTheory.exists_nonradial_w1pSchwarzSymmetrization_euclidean_fin_three`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for whole-space symmetric decreasing Schwarz rearrangement operator and Polya-Szego inequality on W^(1,p)(E). (28 declarations; Pólya & Szegő 1951; Almgren & Lieb 1989; Burchard 1997; Haberl, Schuster & Xiao 2011)

**Sources**: [Lieb & Loss 2001](https://doi.org/10.1090/gsm/014), *Analysis*; [Baernstein II 2019](https://doi.org/10.1017/9781139020244), *Symmetrization in Analysis*; [Pólya & Szegő 1951](https://doi.org/10.1515/9781400882663), *Isoperimetric Inequalities in Mathematical Physics*; [Almgren & Lieb 1989](https://doi.org/10.1090/s0894-0347-1989-1002633-4), *Symmetric Decreasing Rearrangement Is Sometimes Continuous*; [Burchard 1997](https://doi.org/10.1007/s000390050027), *Steiner Symmetrization is Continuous in W 1, p*; [Haberl, Schuster & Xiao 2011](https://doi.org/10.1007/s00208-011-0640-9), *An asymmetric affine Pólya-Szegö principle*


### Heat-Kernel Characterization of Dirichlet Energy and `D^{1,2}_0` Lifting

`PaperLib.Analysis.SobolevSymmetrization.HeatKernelDirichlet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SobolevSymmetrization/HeatKernelDirichlet.lean) · 15 public theorems · 4 definitions · 1,484 lines

Characterizes `∫ ‖∇u‖²` on `W^{1,2}(E)` via `s⁻¹ (∫ u² - ⟨u, K_s ⋆ u⟩)` and develops weak-gradient existence, `D^{1,2}_0(ℝᵈ)` characterization, truncation, and `L^{2^*}`-limit lifting (`d > 2`).

**Main declarations**

- `TauCeti.integral_heatKernel_mul_inner_sq`, `TauCeti.integral_heatKernel_mul_inner_mul_inner`, `TauCeti.integral_heatKernel_mul_inner_clm`, `TauCeti.integral_sq_sub_integral_heatKernel_eq`.
- `TauCeti.heatKernel_dirichlet_le`, `TauCeti.exists_hasWeakFDerivOn_of_heatKernel_dirichlet_le`.
- `TauCeti.exists_hasWeakFDerivOn_of_heatKernel_ge`, `TauCeti.exists_d1p0_of_heatKernel_ge`.
- `TauCeti.exists_d1p0_of_memLp_hasWeakFDerivOn`, `TauCeti.memLp_two_posPart_sub_of_d1p0`, `TauCeti.hasWeakFDerivOn_posPart_sub_of_d1p0`, `TauCeti.tendsto_eLpNorm_posPart_sub_d1p0`.
- `TauCeti.exists_d1p0_of_tendsto_sobolevEmbeddingL`, `TauCeti.tendsto_norm_nhdsWithin_Ici_of_antitone`, `TauCeti.exists_nonzero_heatKernel_dirichlet_witness`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for heat-kernel characterization of Dirichlet energy on W^(1,2), weak-gradient criteria, and D^(1,2)_0 limit lifting. (15 declarations; Almgren & Lieb 1989; Simon 1982; Talenti 1976)

**Sources**: [Lieb & Loss 2001](https://doi.org/10.1090/gsm/014), *Analysis*; [Saloff-Coste 2001](https://doi.org/10.1017/cbo9780511549762), *Aspects of Sobolev-Type Inequalities*; [Almgren & Lieb 1989](https://doi.org/10.1090/s0894-0347-1989-1002633-4), *Symmetric Decreasing Rearrangement Is Sometimes Continuous*; [Simon 1982](https://doi.org/10.1090/s0273-0979-1982-15041-8), *Schrödinger semigroups*; [Talenti 1976](https://doi.org/10.1007/bf02418013), *Best constant in Sobolev inequality*


### The Sharp Subcritical Moser–Trudinger Inequality in `W^{1,n}_0(Ω)`

`PaperLib.Analysis.SobolevSymmetrization.MoserTrudinger` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SobolevSymmetrization/MoserTrudinger.lean) · 25 public theorems · 3 definitions · 1,082 lines

This module establishes the sharp subcritical `n`-dimensional Moser–Trudinger inequality (`n ≥ 2`) on bounded open domains `Ω ⊆ ℝⁿ` via Schwarz symmetrization (`PolyaSzego`), radial `W^{1,n}_0` calculus (`RadialPLaplacian`), 1D Hölder estimates, and Fatou's lemma, together with subcritical exponential Vitali convergence:

1. **Sharp Moser–Trudinger constants**: `unitSphereArea n = ω_{n-1}`, `moserAlpha n = (n^{n-1} ω_{n-1})^{1/n}`, and the sharp critical exponent `moserCritExp n = α_n = n ω_{n-1}^{1/(n-1)}` (with `moserCritExp 2 = 4π`).
2. **Sharp subcritical Moser–Trudinger inequality**: for `2 ≤ n`, bounded open `Ω ⊆ ℝⁿ`, `0 ≤ β < α_n`, `0 < M`, and `u ∈ W^{1,n}_0(Ω)` with `‖∇ u‖_{L^n(Ω)} ≤ M`, `∫_Ω exp(β (|u| / M)^{n/(n-1)}) ≤ |Ω| / (1 - β / α_n)` in both `ℝ≥0∞` (`∫⁻`) and Bochner (`∫`) forms, specialized to `M = ‖∇ u‖_{L^n(Ω)}` and `M = 1`.
3. **Subcritical exponential Vitali convergence**: for continuous `Φ` with subcritical exponential growth `|Φ(t)| ≤ C exp(c t^{1/(n-1)})` (`0 ≤ c < α_n`), any a.e.-convergent sequence in the unit gradient ball of `W^{1,n}_0(Ω)` satisfies `∫_Ω Φ(|u_k|^n) → ∫_Ω Φ(|u₀|^n)`.
4. **Non-vacuity witness**: in dimension `n = 2` on the unit disk `B_1(0)`, the truncated-log Moser function `moserLogW1p0` has nonzero gradient norm and strictly positive subcritical exponential integral bounded by `2π`.

**Main declarations**

- `TauCeti.unitSphereArea`, `TauCeti.unitSphereArea_pos`, `TauCeti.unitSphereArea_eq_roundSphereVolume`, `TauCeti.unitSphereArea_two`.
- `TauCeti.moserAlpha`, `TauCeti.moserAlpha_pos`, `TauCeti.moserAlpha_rpow_nat`, `TauCeti.moserCritExp`, `TauCeti.moserCritExp_pos`, `TauCeti.moserAlpha_rpow_eq_moserCritExp`, `TauCeti.moserCritExp_two`.
- `TauCeti.setLIntegral_exp_moserTrudinger_le_of_norm_gradient_le`, `TauCeti.setLIntegral_exp_moserTrudinger_le`, `TauCeti.integrableOn_exp_moserTrudinger`, `TauCeti.setIntegral_exp_moserTrudinger_le`, `TauCeti.setLIntegral_exp_moserTrudinger_le_of_norm_gradient_le_one`, `TauCeti.integrableOn_exp_moserTrudinger_of_norm_gradient_le_one`, `TauCeti.setIntegral_exp_moserTrudinger_le_of_norm_gradient_le_one`.
- `TauCeti.integrableOn_comp_of_moserTrudinger`, `TauCeti.tendsto_setIntegral_comp_of_moserTrudinger`.
- `TauCeti.exists_moserTrudinger_witness_dim_two`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for the sharp subcritical n-dimensional Moser-Trudinger inequality in W^(1,n)_0 on bounded open domains via Schwarz symmetrization. (25 declarations; Trudinger 1967; de Figueiredo, Marcos do Ó & Ruf 2001; Ruf 2005; Lam & Lu 2013)

**Sources**: [Kawohl 1985](https://doi.org/10.1007/bfb0075060), *Rearrangements and Convexity of Level Sets in PDE*; [Kesavan 2006](https://doi.org/10.1142/6071), *Symmetrization and Applications*; [Trudinger 1967](https://doi.org/10.1512/iumj.1968.17.17028), *On Imbeddings into Orlicz Spaces and Some Applications*; [de Figueiredo, Marcos do Ó & Ruf 2001](https://doi.org/10.1002/cpa.10015), *On an inequality by N. Trudinger and J. Moser and related elliptic equations*; [Ruf 2005](https://doi.org/10.1016/j.jfa.2004.06.013), *A sharp Trudinger–Moser type inequality for unbounded domains in R2*; [Lam & Lu 2013](https://doi.org/10.1016/j.jde.2013.04.005), *A new approach to sharp Moser–Trudinger and Adams type inequalities: A rearrangement-free argument*


### The Pólya–Szegő Symmetrization Inequality in `W^{1,p}_0(Ω)`

`PaperLib.Analysis.SobolevSymmetrization.PolyaSzego` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SobolevSymmetrization/PolyaSzego.lean) · 34 public theorems · 7 definitions · 1,478 lines

Flags: 1 formalization caveat

This module establishes the Pólya–Szegő inequality for symmetric decreasing (Schwarz) rearrangement on bounded open subsets `Ω` of a finite-dimensional real inner product space `E`, for every `1 < p < ∞`, under standard Lean axioms via Riesz rearrangement and difference quotients:

1. **Symmetrized ball, radius, and radial profile**: `symmetrizedBallOpens`, `symmetrizedRadius`, and `schwarzRearrangementProfile` (nonnegative, antitone, vanishing for `r ≥ R`, preserving Lipschitz constants on `[0, ∞)`).
2. **Lipschitz Pólya–Szegő inequality**: for nonnegative compactly supported `K`-Lipschitz `f` and `1 < p`, `TauCeti.edist_rpow_eq_lintegral` and the set Riesz rearrangement inequality (`MeasureTheory.lintegral_indicator_riesz_le_symmetrizedBall`) give monotonicity of scale-`ε` difference-quotient energies; Rademacher's theorem, DCT, and orthogonal invariance of Lebesgue measure yield `∫ ‖∇ f*‖^p ∂μ ≤ ∫ ‖∇ f‖^p ∂μ`.
3. **Full `W^{1,p}_0(Ω)` Schwarz symmetrization**: test-function approximation, `L^p` contraction, weak sequential compactness (`W1p0.exists_subseq_tendsto_toWeakSpace`), and weak l.s.c. define `W1p0.schwarzSymmetrization` and yield the gradient inequality, equimeasurability, `L^q` and Orlicz/Bochner integral preservation, radial decreasing profiles, and a non-vacuity witness.

**Main declarations**

- `TauCeti.symmetrizedBallOpens`, `TauCeti.symmetrizedRadius`, `TauCeti.schwarzRearrangementProfile`.
- `TauCeti.integral_norm_gradient_toReal_schwarzRearrangement_rpow_le`, `TauCeti.setIntegral_norm_gradient_toReal_schwarzRearrangement_rpow_le`.
- `TauCeti.W1p0.schwarzSymmetrization`, `TauCeti.W1p0.eLpNorm_gradient_schwarzSymmetrization_le`, `TauCeti.W1p0.integral_norm_gradient_schwarzSymmetrization_rpow_le`, `TauCeti.W1p0.eLpNorm_value_schwarzSymmetrization`, `TauCeti.W1p0.setLIntegral_comp_enorm_schwarzSymmetrization`, `TauCeti.W1p0.setIntegral_comp_abs_schwarzSymmetrization`, `TauCeti.W1p0.exists_radial_profile_schwarzSymmetrization`, `TauCeti.W1p0.exists_lipschitz_radial_profile_ofTestFunction`, `TauCeti.W1p0.exists_nonzero_schwarzSymmetrization_polyaSzego`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for the Polya-Szego symmetrization inequality for symmetric decreasing rearrangement in W^(1,p)_0 on bounded open sets. (34 declarations; Pólya & Szegő 1951; Almgren & Lieb 1989; Burchard 1997; Lions, Alvino & Trombetti 1990)

**Sources**: [Kawohl 1985](https://doi.org/10.1007/bfb0075060), *Rearrangements and Convexity of Level Sets in PDE*; [Kesavan 2006](https://doi.org/10.1142/6071), *Symmetrization and Applications*; [Pólya & Szegő 1951](https://doi.org/10.1515/9781400882663), *Isoperimetric Inequalities in Mathematical Physics*; [Almgren & Lieb 1989](https://doi.org/10.1090/s0894-0347-1989-1002633-4), *Symmetric Decreasing Rearrangement Is Sometimes Continuous*; [Burchard 1997](https://doi.org/10.1007/s000390050027), *Steiner Symmetrization is Continuous in W 1, p*; [Lions, Alvino & Trombetti 1990](https://doi.org/10.1016/s0294-1449(16)30303-1), *Comparison results for elliptic and parabolic equations via Schwarz symmetrization*


### Cianchi–Esposito–Fusco–Trombetti Quantitative Pólya–Szegő Theorem

`PaperLib.Analysis.SobolevSymmetrization.PolyaSzegoStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SobolevSymmetrization/PolyaSzegoStability.lean) · 8 public theorems · 9 definitions · 1,032 lines

This module provides the canonical pillar leaf for the scale-invariant quantitative Pólya–Szegő inequality of A. Cianchi, L. Esposito, N. Fusco, and C. Trombetti, *A quantitative Pólya–Szegő principle*, J. Reine Angew. Math. **614** (2008), 153–189, Theorem 1.1:

1. **Main quantitative Pólya–Szegő theorem (`SobolevSymmetrization.cianchi_esposito_fusco_trombetti_polyaSzego`)**: for every dimension `n ≥ 2`, `NormalizedQuantitativePolyaSzegoStatement n` holds on bounded open domains `Ω ⊆ ℝⁿ` and zero-boundary Sobolev functions `u ∈ W^{1,2}_0(Ω)`.
2. **Corollary interfaces**: the planar specialization `SobolevSymmetrization.cianchi_esposito_fusco_trombetti_polyaSzego_two`, the cleared-denominator bound `SobolevSymmetrization.exists_constants_schwarzL1Distance_le`, and the nonnegative-function bound `SobolevSymmetrization.exists_constants_schwarzL1DistanceNonneg_le`.
3. **Base-case and hypothesis-sharpness theorems**:
- `SobolevSymmetrization.schwarzL1Distance_and_polyaSzegoDeficit_eq_zero_of_radial_antitone`: exact vanishing of `schwarzL1DistanceNonneg`, `schwarzL1Distance`, and `polyaSzegoDeficit` for radial continuous nonnegative nonincreasing functions `u ∈ W^{1,2}_0(B(0, R))` (`n ≥ 1`).
- `SobolevSymmetrization.exists_eccentric_plateau_polyaSzego_sharpness_witness` and `SobolevSymmetrization.not_exists_schwarzL1Distance_le_polyaSzegoDeficit_rpow_two`: planar eccentric plateau-shift construction `u = u₁ + W1p0.extendByZeroL hsub u₂ ∈ W^{1,2}_0(B(0, 3))` having `polyaSzegoDeficit hΩ u = 0` yet `0 < schwarzL1Distance hΩ u` (and `0 < normalizedFlatGradientRatio hΩ u 0`), refuting any quantitative Pólya–Szegő bound that omits `normalizedFlatGradientRatio`.

**Main declarations**

- `SobolevSymmetrization.cianchi_esposito_fusco_trombetti_polyaSzego`, `SobolevSymmetrization.cianchi_esposito_fusco_trombetti_polyaSzego_two`, `SobolevSymmetrization.exists_constants_schwarzL1Distance_le`, `SobolevSymmetrization.exists_constants_schwarzL1DistanceNonneg_le`.
- `SobolevSymmetrization.schwarzL1Distance_and_polyaSzegoDeficit_eq_zero_of_radial_antitone`, `SobolevSymmetrization.exists_eccentric_plateau_polyaSzego_sharpness_witness`, `SobolevSymmetrization.not_exists_schwarzL1Distance_le_polyaSzegoDeficit_rpow_two`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for Cianchi-Esposito-Fusco-Trombetti scale-invariant quantitative Polya-Szego stability and eccentric-plateau sharpness witnesses. (4 declarations; Cianchi, Esposito, Fusco & Trombetti 2008; Cianchi, Fusco, Maggi & Pratelli 2009; Brothers & Ziemer 1988; Pólya & Szegő 1951)
- *theorem, exact match* — Cianchi-Esposito-Fusco-Trombetti quantitative Polya-Szego inequality bounding normalized L^1 rearrangement distance by the Polya-Szego deficit. (1 declaration; Cianchi, Esposito, Fusco & Trombetti 2008; Cianchi, Fusco, Maggi & Pratelli 2009; Brothers & Ziemer 1988)
- *theorem, close match* — Corollary unpacking the quantitative Polya-Szego stability estimate for W^(1,2)_0 functions. (1 declaration; Cianchi, Esposito, Fusco & Trombetti 2008; Cianchi, Fusco, Maggi & Pratelli 2009)
- *theorem, close match* — Corollary providing explicit dimensional constants bounding the unnormalized L^1 Schwarz rearrangement distance. (1 declaration; Cianchi, Esposito, Fusco & Trombetti 2008; Cianchi, Fusco, Maggi & Pratelli 2009)
- *theorem, close match* — Corollary specializing the quantitative Polya-Szego L^1 distance estimate to nonnegative W^(1,2)_0 functions. (1 declaration; Cianchi, Esposito, Fusco & Trombetti 2008; Brothers & Ziemer 1988)

**Sources**: [Baernstein II 2019](https://doi.org/10.1017/9781139020244), *Symmetrization in Analysis*; [Dubinin 2014](https://doi.org/10.1007/978-3-0348-0843-9), *Condenser Capacities and Symmetrization in Geometric Function Theory*; [Cianchi, Esposito, Fusco & Trombetti 2008](https://doi.org/10.1515/crelle.2008.005), *A quantitative Pólya-Szegö principle*; [Cianchi, Fusco, Maggi & Pratelli 2009](https://doi.org/10.4171/jems/176), *The sharp Sobolev inequality in quantitative form*; [Brothers & Ziemer 1988](https://doi.org/10.1515/crll.1988.384.153), *Minimal rearrangements of Sobolev functions*; [Pólya & Szegő 1951](https://doi.org/10.1515/9781400882663), *Isoperimetric Inequalities in Mathematical Physics*


### Quantitative Pólya–Szegő Deficit, Flat-Gradient Ratio, and Brothers–Ziemer Rigidity

`PaperLib.Analysis.SobolevSymmetrization.QuantitativePolyaSzego` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SobolevSymmetrization/QuantitativePolyaSzego.lean) · 25 public theorems · 7 definitions · 1,387 lines

This module provides domain-agnostic definitions and foundational properties for quantitative stability and equality characterization in the Pólya–Szegő symmetrization inequality on bounded open subsets `Ω ⊆ ℝⁿ`:

1. **Pólya–Szegő deficit, flat-gradient ratio, and `L¹` symmetrization distance**: `polyaSzegoDeficit` (for `1 < p < ∞`), `flatGradientRatio`, `schwarzL1Distance`, and `schwarzL1DistanceNonneg`, together with simplification, nonnegativity, upper-bound, monotonicity, and sign-reduction properties proved under standard Lean axioms.
2. **Canonical `Prop` statements**: `BrothersZiemerStatement` (Brothers–Ziemer equality characterization for `1 < p < ∞`) and `QuantitativePolyaSzegoStatement` (Cianchi–Esposito–Fusco–Trombetti quantitative Pólya–Szegő stability for `p = 2`).
3. **Radial invariance and concrete examples**: exact Schwarz symmetrization of radial nonincreasing functions on open balls, the planar unit-disk torsion stress function (`polyaSzegoDeficit = 0`, `schwarzL1DistanceNonneg = 0`, `flatGradientRatio hΩ u δ ≤ 4 * δ ^ 2`), and a truncated radial plateau function on `B(0, 2) ⊆ ℝ²` with strictly positive flat-gradient ratio.

**Main declarations**

- `PaperLib.Analysis.SobolevSymmetrization.polyaSzegoDeficit`, `PaperLib.Analysis.SobolevSymmetrization.polyaSzegoDeficit_eq_of_pos`, `PaperLib.Analysis.SobolevSymmetrization.polyaSzegoDeficit_eq_zero_of_energy_eq`, `PaperLib.Analysis.SobolevSymmetrization.polyaSzegoDeficit_zero`, `PaperLib.Analysis.SobolevSymmetrization.polyaSzegoDeficit_nonneg`.
- `PaperLib.Analysis.SobolevSymmetrization.flatGradientRatio`, `PaperLib.Analysis.SobolevSymmetrization.flatGradientRatio_eq_of_essSup_ne_top`, `PaperLib.Analysis.SobolevSymmetrization.flatGradientRatio_nonpos`, `PaperLib.Analysis.SobolevSymmetrization.flatGradientRatio_nonneg`, `PaperLib.Analysis.SobolevSymmetrization.flatGradientRatio_mono`, `PaperLib.Analysis.SobolevSymmetrization.flatGradientRatio_le_one`, `PaperLib.Analysis.SobolevSymmetrization.flatGradientRatio_le_measureReal_div`.
- `PaperLib.Analysis.SobolevSymmetrization.schwarzL1Distance`, `PaperLib.Analysis.SobolevSymmetrization.schwarzL1Distance_zero`, `PaperLib.Analysis.SobolevSymmetrization.schwarzL1Distance_nonneg`, `PaperLib.Analysis.SobolevSymmetrization.schwarzL1Distance_le`, `PaperLib.Analysis.SobolevSymmetrization.schwarzL1DistanceNonneg`, `PaperLib.Analysis.SobolevSymmetrization.schwarzL1DistanceNonneg_zero`, `PaperLib.Analysis.SobolevSymmetrization.schwarzL1DistanceNonneg_nonneg`, `PaperLib.Analysis.SobolevSymmetrization.schwarzL1DistanceNonneg_le`, `PaperLib.Analysis.SobolevSymmetrization.le_schwarzL1DistanceNonneg`, `PaperLib.Analysis.SobolevSymmetrization.schwarzL1Distance_le_schwarzL1DistanceNonneg`, `PaperLib.Analysis.SobolevSymmetrization.schwarzL1Distance_eq_schwarzL1DistanceNonneg_of_nonneg`.
- `PaperLib.Analysis.SobolevSymmetrization.BrothersZiemerStatement`, `PaperLib.Analysis.SobolevSymmetrization.brothersZiemerStatement_iff`.
- `PaperLib.Analysis.SobolevSymmetrization.QuantitativePolyaSzegoStatement`, `PaperLib.Analysis.SobolevSymmetrization.quantitativePolyaSzegoStatement_iff`.
- `PaperLib.Analysis.SobolevSymmetrization.symmetrizedBallOpens_ballOpen_zero`, `PaperLib.Analysis.SobolevSymmetrization.schwarzSymmetrization_ballOpen_of_radial_antitone`, `PaperLib.Analysis.SobolevSymmetrization.torsionStress_unitDisk_polyaSzego`, `PaperLib.Analysis.SobolevSymmetrization.exists_radialPlateau_positive_flatGradientRatio`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for Polya-Szego deficit, flat-gradient ratio, L^1 rearrangement distance, radial ball invariance, and Brothers-Ziemer rigidity predicates. (25 declarations; Cianchi, Esposito, Fusco & Trombetti 2008; Esposito & Ronca 2009; Brothers & Ziemer 1988; Cianchi, Fusco, Maggi & Pratelli 2009)

**Sources**: [Baernstein II 2019](https://doi.org/10.1017/9781139020244), *Symmetrization in Analysis*; [Kesavan 2006](https://doi.org/10.1142/6071), *Symmetrization and Applications*; [Cianchi, Esposito, Fusco & Trombetti 2008](https://doi.org/10.1515/crelle.2008.005), *A quantitative Pólya-Szegö principle*; [Esposito & Ronca 2009](https://doi.org/10.1007/s00229-009-0297-9), *Quantitative Pólya-Szegö principle for convex symmetrization*; [Brothers & Ziemer 1988](https://doi.org/10.1515/crll.1988.384.153), *Minimal rearrangements of Sobolev functions*; [Cianchi, Fusco, Maggi & Pratelli 2009](https://doi.org/10.4171/jems/176), *The sharp Sobolev inequality in quantitative form*


### Radial `p`-Laplacian Sobolev Calculus, Ball Green Functions, and Moser Log Profiles

`PaperLib.Analysis.SobolevSymmetrization.RadialPLaplacian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SobolevSymmetrization/RadialPLaplacian.lean) · 43 public theorems · 8 definitions · 1,191 lines

Flags: 1 formalization caveat

This module develops reusable polar integration identities on Euclidean balls and annuli, radial `W^{1,p}_0(B_R)` Sobolev constructors for both Lipschitz (including piecewise-`C¹`) and singular-at-the-origin radial profiles, the explicit supercritical (`p > n`) ball Green function with its exact Dirichlet energy, weak Dirac `p`-Laplacian identity, and sharp origin pointwise bound, and the explicit critical (`p = n`) truncated-log Moser test functions.

**Main declarations**

- `MeasureTheory.integrableOn_fun_norm_ball_iff`, `MeasureTheory.setIntegral_fun_norm_ball`, `MeasureTheory.setIntegral_fun_norm_annulus`, `MeasureTheory.setLIntegral_fun_norm_ball`, `MeasureTheory.setLIntegral_fun_norm_annulus`, `MeasureTheory.ae_ball_of_ae_Ioo`, `MeasureTheory.integral_eq_integral_toSphere_Ioi`.
- `TauCeti.PDE.hasFDerivAt_comp_norm`, `TauCeti.PDE.radialW1p0OfLipschitz`, `TauCeti.PDE.value_radialW1p0OfLipschitz_ae`, `TauCeti.PDE.gradient_radialW1p0OfLipschitz_ae`, `TauCeti.PDE.integral_norm_gradient_rpow_radialW1p0OfLipschitz`, `TauCeti.PDE.radialW1p0`, `TauCeti.PDE.value_radialW1p0_ae`, `TauCeti.PDE.gradient_radialW1p0_ae`, `TauCeti.PDE.integral_norm_gradient_rpow_radialW1p0`.
- `TauCeti.PDE.ballGreenProfile`, `TauCeti.PDE.ballGreenEnergy`, `TauCeti.PDE.ballGreenW1p0`, `TauCeti.PDE.value_ballGreenW1p0_ae`, `TauCeti.PDE.gradient_ballGreenW1p0_ae`, `TauCeti.PDE.pLaplaceVec_gradient_ballGreenW1p0_ae`, `TauCeti.PDE.integral_norm_gradient_rpow_ballGreenW1p0`, `TauCeti.PDE.norm_gradient_rpow_ballGreenW1p0`, `TauCeti.PDE.pLaplacePairing_ballGreenW1p0_ofTestFunctionₗ`, `TauCeti.PDE.integral_inner_pLaplaceVec_gradient_ballGreenW1p0`, `TauCeti.PDE.abs_apply_zero_le_ballGreenEnergy_mul_norm`, `TauCeti.PDE.abs_apply_zero_le_ballGreenEnergy`.
- `TauCeti.PDE.moserLogProfile`, `TauCeti.PDE.moserLogW1p0`, `TauCeti.PDE.value_moserLogW1p0_ae`, `TauCeti.PDE.gradient_moserLogW1p0_ae`, `TauCeti.PDE.integral_norm_gradient_rpow_moserLogW1p0`.
- `TauCeti.PDE.ballGreenEnergy_one_two_one`, `TauCeti.PDE.ballGreenProfile_one_two_one`, `TauCeti.PDE.integral_norm_gradient_sq_ballGreenW1p0_one_two_one`, `TauCeti.PDE.integral_norm_gradient_sq_moserLogW1p0_two_exp`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for polar integration identities, radial W^(1,p)_0 ball Sobolev constructors, p-Laplacian Green profiles, and Moser logarithmic test profiles. (43 declarations; Talenti 1976; Trudinger 1967; Lions, Alvino & Trombetti 1990; de Figueiredo, Marcos do Ó & Ruf 2001)

**Sources**: [Kesavan 2006](https://doi.org/10.1142/6071), *Symmetrization and Applications*; [Maz'ya 2011](https://doi.org/10.1007/978-3-642-15564-2), *Sobolev Spaces*; [Talenti 1976](https://doi.org/10.1007/bf02418013), *Best constant in Sobolev inequality*; [Trudinger 1967](https://doi.org/10.1512/iumj.1968.17.17028), *On Imbeddings into Orlicz Spaces and Some Applications*; [Lions, Alvino & Trombetti 1990](https://doi.org/10.1016/s0294-1449(16)30303-1), *Comparison results for elliptic and parabolic equations via Schwarz symmetrization*; [de Figueiredo, Marcos do Ó & Ruf 2001](https://doi.org/10.1002/cpa.10015), *On an inequality by N. Trudinger and J. Moser and related elliptic equations*


### Sharp Sobolev Constants and Complex-Pair Sobolev Modulus

`PaperLib.Analysis.SobolevSymmetrization.SobolevConstant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SobolevSymmetrization/SobolevConstant.lean) · 27 public theorems · 5 definitions · 1,087 lines

Sharp Sobolev embedding constants on `W^{1,p}_0(Ω, μ)` (`TauCeti.W1p0`) over a finite-dimensional real inner product space `E` with additive Haar measure `μ`, together with the complex-pair Sobolev modulus `W1p0.absPair`:

**Main declarations**

- `TauCeti.esobolevConstant`, `TauCeti.sobolevConstant`: extended-real and real sharp Sobolev constants `K_{q,p}(Ω)` on `W^{1,p}_0(Ω, μ)`, with sharpness characterization (`esobolevConstant_le_iff`), positivity (`esobolevConstant_pos`, `sobolevConstant_pos`), finiteness in critical, subcritical, and Morrey supercritical regimes, domain monotonicity (`esobolevConstant_mono`), translation/dilation scaling (`esobolevConstant_vadd`, `esobolevConstant_smul`), and critical domain invariance (`esobolevConstant_eq_top_of_critical`).
- `TauCeti.W1p0.isContinuousRepresentative_morreyRepresentative`: canonical continuous zero-boundary representative in the Morrey regime `finrank ℝ E < p < ∞`.
- `TauCeti.W1p0.absPair`: complex-pair Sobolev modulus representing `√(uRe² + uIm²)` in `W^{1,p}_0(Ω, μ)` (`1 < p < ∞`), with pointwise gradient inequality `W1p0.norm_gradient_absPair_le_ae`, integrated `p`-energy bound `W1p0.integral_norm_gradient_absPair_rpow_le`, commutativity, and reduction to `W1p.abs`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for sharp Sobolev embedding constants on W^(1,p)_0 and complex-pair Sobolev modulus inequalities. (27 declarations; Talenti 1976; Aubin 1976; Cordero-Erausquin, Nazaret & Villani 2003; Brézis & Lieb 1983)

**Sources**: [Lieb & Loss 2001](https://doi.org/10.1090/gsm/014), *Analysis*; [Struwe 1996](https://doi.org/10.1007/978-3-662-03212-1), *Variational Methods*; [Talenti 1976](https://doi.org/10.1007/bf02418013), *Best constant in Sobolev inequality*; [Aubin 1976](https://doi.org/10.4310/jdg/1214433725), *Problèmes isopérimétriques et espaces de Sobolev*; [Cordero-Erausquin, Nazaret & Villani 2003](https://doi.org/10.1016/s0001-8708(03)00080-x), *A mass-transportation approach to sharp Sobolev and Gagliardo–Nirenberg inequalities*; [Brézis & Lieb 1983](https://doi.org/10.1090/s0002-9939-1983-0699419-3), *A Relation Between Pointwise Convergence of Functions and Convergence of Functionals*


### Three-Piece Spliced Radial Talenti Bubble Profiles and Sobolev Assembly

`PaperLib.Analysis.SobolevSymmetrization.SplicedBubble` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SobolevSymmetrization/SplicedBubble.lean) · 11 public theorems · 10 definitions · 1,471 lines

Flags: 1 formalization caveat

Three-piece $C^1$-matched radial spliced Talenti bubble profiles on Euclidean balls for `1 < p < n`, critical exponent `q = n p / (n - p)`, seam radius `R > 0`, and collar width `δ > 0`:

1. **Three-piece spliced radial profiles and ODE/flux estimates**: `PaperLib.splicedRadius`, `PaperLib.splicedPotentialProfile`, `C^1` seam matching at `R` and `R + δ`, Lipschitz regularity, critical `L^{n/p}` potential bounds (`PaperLib.memLp_splicedPotentialProfile`, `PaperLib.eLpNorm_splicedPotentialProfile_rpow_le`), gradient energy bounds, and ray-by-ray integration by parts under the sharp tail-shift and collar-positivity thresholds.
2. **Radial `W^{1,p}_0` assembly and weak `p`-Laplace PDE**: `PaperLib.splicedRadialW1p0` on `B_{splicedRadius n p R δ}(0)` together with nonnegativity (`PaperLib.splicedRadialW1p0_nonneg`), non-triviality (`PaperLib.splicedRadialW1p0_ne_zero`), weak `p`-Laplace equation (`PaperLib.splicedRadialW1p0_pde`), and sharp critical Sobolev quotient lower bound (`PaperLib.splicedRadialW1p0_quotient_ge`), proved under standard Lean axioms.

**Main definitions**

- `PaperLib.splicedRadius`: outer support radius `R_hat` of the shifted `p`-harmonic tail.
- `PaperLib.splicedPotentialProfile`: radial potential profile `V_w(r)` supported on `[0, R + δ)`.
- `PaperLib.splicedRadialW1p0`: radial `W^{1,p}_0(B_{R_hat}(0))` spliced Talenti bubble.

**Main results**

- `PaperLib.splicedRadius_pos`, `PaperLib.add_lt_splicedRadius`, `PaperLib.splicedPotentialProfile_nonneg`, `PaperLib.memLp_splicedPotentialProfile`, `PaperLib.eLpNorm_splicedPotentialProfile_rpow_le`.
- `PaperLib.splicedRadialW1p0_nonneg`, `PaperLib.splicedRadialW1p0_ne_zero`, `PaperLib.splicedRadialW1p0_pde`, `PaperLib.splicedRadialW1p0_quotient_ge`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for three-piece C^1-matched radial spliced Talenti bubble profiles on balls for critical Sobolev exponent assembly. (11 declarations; Talenti 1976; Aubin 1976; Brézis & Lieb 1983; Cordero-Erausquin, Nazaret & Villani 2003)

**Sources**: [Struwe 1996](https://doi.org/10.1007/978-3-662-03212-1), *Variational Methods*; [Kesavan 2006](https://doi.org/10.1142/6071), *Symmetrization and Applications*; [Talenti 1976](https://doi.org/10.1007/bf02418013), *Best constant in Sobolev inequality*; [Aubin 1976](https://doi.org/10.4310/jdg/1214433725), *Problèmes isopérimétriques et espaces de Sobolev*; [Brézis & Lieb 1983](https://doi.org/10.1090/s0002-9939-1983-0699419-3), *A Relation Between Pointwise Convergence of Functions and Convergence of Functionals*; [Cordero-Erausquin, Nazaret & Villani 2003](https://doi.org/10.1016/s0001-8708(03)00080-x), *A mass-transportation approach to sharp Sobolev and Gagliardo–Nirenberg inequalities*


### Talenti's Sharp Critical Sobolev Inequality

`PaperLib.Analysis.SobolevSymmetrization.Talenti` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SobolevSymmetrization/Talenti.lean) · 19 public theorems · 6 definitions · 1,320 lines

Flags: 2 formalization caveats

Sharp critical Sobolev inequality on bounded open subsets `Ω ⊆ ℝⁿ` for `1 < p < n` (critical exponent `q = n p / (n - p)`), explicit Talenti bubble extremal, and critical potential identity:

1. **Talenti bubble, radial PDE, and sharp critical constant**: `talentiBubbleProfile`, `talentiBubble`, `talentiPotentialProfile`, `talentiBubbleLqIntegral`, `talentiBubbleGradIntegral`, `talentiConstant`, exact derivative and radial `p`-Laplacian flux identity, and `K_Tal^p * ‖V_v‖_{L^{n/p}(ℝⁿ)} = 1`.
2. **Talenti's sharp critical Sobolev inequality**: `eLpNorm_value_le_talentiConstant_mul` on `W^{1,p}_0(Ω)` via Schwarz symmetrization (`PolyaSzego`), 1D monotone transport (weighted AM–GM, integration by parts, Hölder's inequality), test-function density, and Fatou's lemma.

**Main declarations**

- `TauCeti.talentiBubbleProfile`, `TauCeti.talentiBubble`, `TauCeti.talentiPotentialProfile`, `TauCeti.talentiBubbleLqIntegral`, `TauCeti.talentiBubbleGradIntegral`, `TauCeti.talentiConstant`.
- `TauCeti.hasDerivAt_talentiBubbleProfile`, `TauCeti.deriv_talentiBubbleProfile`, `TauCeti.hasDerivAt_talentiRadialFlux`, `TauCeti.integrableOn_talentiBubbleLq`, `TauCeti.integrableOn_talentiBubbleGrad`, `TauCeti.talentiBubbleLqIntegral_pos`, `TauCeti.talentiBubbleGradIntegral_pos`, `TauCeti.talentiBubbleGradIntegral_eq`, `TauCeti.talentiConstant_pos`, `TauCeti.talentiConstant_rpow_mul_potential_eq_one`.
- `TauCeti.eLpNorm_value_le_talentiConstant_mul`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for Talenti's sharp critical Sobolev inequality on bounded open sets, explicit Talenti bubble extremals, and sharp critical constants. (19 declarations; Talenti 1976; Aubin 1976; Cordero-Erausquin, Nazaret & Villani 2003; Pólya & Szegő 1951)

**Sources**: [Kesavan 2006](https://doi.org/10.1142/6071), *Symmetrization and Applications*; [Dubinin 2014](https://doi.org/10.1007/978-3-0348-0843-9), *Condenser Capacities and Symmetrization in Geometric Function Theory*; [Talenti 1976](https://doi.org/10.1007/bf02418013), *Best constant in Sobolev inequality*; [Aubin 1976](https://doi.org/10.4310/jdg/1214433725), *Problèmes isopérimétriques et espaces de Sobolev*; [Cordero-Erausquin, Nazaret & Villani 2003](https://doi.org/10.1016/s0001-8708(03)00080-x), *A mass-transportation approach to sharp Sobolev and Gagliardo–Nirenberg inequalities*; [Pólya & Szegő 1951](https://doi.org/10.1515/9781400882663), *Isoperimetric Inequalities in Mathematical Physics*


### Sharp Critical Sobolev Constant and Spliced Talenti Potentials on Balls

`PaperLib.Analysis.SobolevSymmetrization.TalentiSplicing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SobolevSymmetrization/TalentiSplicing.lean) · 5 public theorems · 3 definitions · 925 lines

Affine ball rescaling of three-piece spliced Talenti bubbles (`PaperLib.splicedRadialW1p0`) and sharpness of the critical Sobolev constant `q = n p / (n - p)` for `1 < p < n`:

1. **Affine ball rescaling**: translation-dilation pullback between `W^{1,p}_0(B_{R_hat}(0))` and `W^{1,p}_0(B_R(x₀))` preserving the critical Sobolev quotient, the `L^{n/p}` potential norm, and the weak `p`-Laplace equation `-Δ_p u = V |u|^{p - 2} u`.
2. **Asymptotic sharpness and critical Sobolev constant**: `exists_splicedTalenti_ratio_gt`, `esobolevConstant_critical_eq_talentiConstant`, `sobolevConstant_critical_eq_talentiConstant`, `exists_splicedTalenti_potential_lt_on_ball`, and `exists_splicedTalenti_potential_lt`.

**Main declarations**

- `TauCeti.exists_splicedTalenti_ratio_gt`: existence of nontrivial nonnegative `u ∈ W^{1,p}_0(B_R(0))` with critical Sobolev quotient exceeding `talentiConstant n p - ε`.
- `TauCeti.esobolevConstant_critical_eq_talentiConstant` and `TauCeti.sobolevConstant_critical_eq_talentiConstant`: `K_{np/(n-p), p}(Ω) = talentiConstant n p` on every nonempty open `Ω ⊆ ℝⁿ`.
- `TauCeti.exists_splicedTalenti_potential_lt_on_ball` and `TauCeti.exists_splicedTalenti_potential_lt`: existence of nontrivial nonnegative `u ∈ W^{1,p}_0(B_R(x₀))` and `0 ≤ V ∈ L^{n/p}(B_R(x₀))` solving `-Δ_p u = V |u|^{p-2} u` weakly with `(talentiConstant n p) ^ p * ‖V‖_{L^{n/p}(B_R(x₀))} < 1 + ε`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for affine ball rescaling of spliced Talenti bubbles and sharpness of the critical Sobolev constant on Euclidean domains. (5 declarations; Talenti 1976; Aubin 1976; Lions, Alvino & Trombetti 1990; Cordero-Erausquin, Nazaret & Villani 2003)

**Sources**: [Struwe 1996](https://doi.org/10.1007/978-3-662-03212-1), *Variational Methods*; [Baernstein II 2019](https://doi.org/10.1017/9781139020244), *Symmetrization in Analysis*; [Talenti 1976](https://doi.org/10.1007/bf02418013), *Best constant in Sobolev inequality*; [Aubin 1976](https://doi.org/10.4310/jdg/1214433725), *Problèmes isopérimétriques et espaces de Sobolev*; [Lions, Alvino & Trombetti 1990](https://doi.org/10.1016/s0294-1449(16)30303-1), *Comparison results for elliptic and parabolic equations via Schwarz symmetrization*; [Cordero-Erausquin, Nazaret & Villani 2003](https://doi.org/10.1016/s0001-8708(03)00080-x), *A mass-transportation approach to sharp Sobolev and Gagliardo–Nirenberg inequalities*


### Whole-Space Schwarz Symmetrization, Pólya–Szegő Inequality, and Riesz–Choquard Monotonicity

`PaperLib.Analysis.SobolevSymmetrization.WholeSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SobolevSymmetrization/WholeSpace.lean) · 27 public theorems · 2 definitions · 981 lines

This module extends symmetric decreasing (Schwarz) symmetrization and the Pólya–Szegő inequality from bounded open domains to the whole space `⊤ : Opens E` on any finite-dimensional real inner product space `E` equipped with an additive Haar measure `μ`, for `1 < p < ∞`, and establishes nonlocal Riesz–Choquard energy monotonicity under whole-space symmetrization:

1. **Whole-space Schwarz symmetrization (`W1p0.wholeSpaceSchwarzSymmetrization`)**: approximating `u : W1p0 μ (⊤ : Opens E) p` by test functions `φ_n`, enclosing `tsupport φ_n` in an open ball `B_n`, applying bounded-domain `W1p0.schwarzSymmetrization`, and zero-extending back to `⊤` via `W1p0.extendByZeroL` yields a bounded sequence in `W1p0 μ ⊤ p` converging strongly in `L^p(μ)` to the real-valued Schwarz rearrangement of `|u|`. Weak sequential compactness and weak lower semicontinuity yield the unique `u* ∈ W1p0 μ ⊤ p` representing `|u|*` with `‖∇ u*‖_{L^p} ≤ ‖∇ u‖_{L^p}`.
2. **Equimeasurability and infinite-measure Cavalieri / Orlicz preservation**: `‖u*‖ₑ` and `‖u‖ₑ` are equimeasurable on `(E, μ)`, preserving `eLpNorm · q μ` and `MemLp · q μ` for `q ∈ [0, ∞]`, `∫⁻ x, F ‖u* x‖ₑ ∂μ` for measurable `F` with `F 0 = 0`, `∫ x, F (u* x) ∂μ = ∫ x, F |u x| ∂μ` for integrable measurable `F : ℝ → ℝ` with `F 0 = 0`, and `∫ x, |u* x| ^ r ∂μ` for `0 < r`.
3. **Radiality and radial profile**: `u*` agrees `μ`-a.e. with `x ↦ g ‖x‖` for nonnegative `g` antitone on `(0, ∞)`, lies in `w1pRadialSubspace E` for `(volume, 2)`, and satisfies `IsRadialW1p` on `EuclideanSpace ℝ (Fin 3)`.
4. **Nonlocal Riesz–Choquard monotonicity**: for `0 < α < finrank ℝ E` and `0 < q`, if `|u| ^ q ∈ L^{2N/(N+α)}(E)`, Riesz rearrangement and radial self-rearrangement of `‖z‖ ^ (α - N)` yield `choquardPairing volume α (|u| ^ q) (|u| ^ q) ≤ choquardPairing volume α (u* ^ q) (u* ^ q)`, with a `MemLp`-free specialization on `H¹(ℝ³)`.

**Main declarations**

- `TauCeti.W1p0.exists_wholeSpaceSchwarzSymmetrization`, `TauCeti.W1p0.wholeSpaceSchwarzSymmetrization`, `TauCeti.W1p0.wholeSpaceSchwarzSymmetrization_def`, `TauCeti.W1p0.wholeSpaceSchwarzSymmetrization_value_ae`, `TauCeti.W1p0.wholeSpaceSchwarzSymmetrization_eq_of_value_ae`, `TauCeti.W1p0.wholeSpaceSchwarzSymmetrization_nonneg_ae`, `TauCeti.W1p0.wholeSpaceSchwarzSymmetrization_zero`, `TauCeti.W1p0.wholeSpaceSchwarzSymmetrization_neg`.
- `TauCeti.W1p0.norm_gradient_wholeSpaceSchwarzSymmetrization_le`, `TauCeti.W1p0.eLpNorm_gradient_wholeSpaceSchwarzSymmetrization_le`, `TauCeti.W1p0.integral_norm_gradient_wholeSpaceSchwarzSymmetrization_rpow_le`, `TauCeti.W1p0.norm_wholeSpaceSchwarzSymmetrization_two_le`.
- `TauCeti.W1p0.equimeasurable_wholeSpaceSchwarzSymmetrization`, `TauCeti.W1p0.eLpNorm_value_wholeSpaceSchwarzSymmetrization`, `TauCeti.W1p0.memLp_value_wholeSpaceSchwarzSymmetrization_iff`, `TauCeti.W1p0.norm_value_wholeSpaceSchwarzSymmetrization`, `TauCeti.W1p0.value_wholeSpaceSchwarzSymmetrization_eq_zero_iff`, `TauCeti.W1p0.lintegral_comp_enorm_wholeSpaceSchwarzSymmetrization`, `TauCeti.W1p0.integrable_comp_abs_wholeSpaceSchwarzSymmetrization_iff`, `TauCeti.W1p0.integral_comp_abs_wholeSpaceSchwarzSymmetrization`, `TauCeti.W1p0.integral_abs_rpow_wholeSpaceSchwarzSymmetrization`.
- `TauCeti.W1p0.exists_radial_profile_wholeSpaceSchwarzSymmetrization`, `TauCeti.W1p0.wholeSpaceSchwarzSymmetrization_mem_w1pRadialSubspace`, `TauCeti.W1p0.isRadialW1p_wholeSpaceSchwarzSymmetrization`.
- `TauCeti.W1p0.choquardPairing_le_wholeSpaceSchwarzSymmetrization`, `TauCeti.W1p0.choquardPairing_sq_le_wholeSpaceSchwarzSymmetrization_fin3`, `TauCeti.W1p0.choquardPairing_two_sq_le_wholeSpaceSchwarzSymmetrization_fin3`, `TauCeti.W1p0.exists_nonzero_wholeSpaceSchwarzSymmetrization`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for whole-space Schwarz symmetrization on W^(1,p)_0, Polya-Szego gradient inequality, and Riesz-Choquard monotonicity. (27 declarations; Pólya & Szegő 1951; Almgren & Lieb 1989; Burchard 1997; Haberl, Schuster & Xiao 2011)

**Sources**: [Lieb & Loss 2001](https://doi.org/10.1090/gsm/014), *Analysis*; [Dubinin 2014](https://doi.org/10.1007/978-3-0348-0843-9), *Condenser Capacities and Symmetrization in Geometric Function Theory*; [Pólya & Szegő 1951](https://doi.org/10.1515/9781400882663), *Isoperimetric Inequalities in Mathematical Physics*; [Almgren & Lieb 1989](https://doi.org/10.1090/s0894-0347-1989-1002633-4), *Symmetric Decreasing Rearrangement Is Sometimes Continuous*; [Burchard 1997](https://doi.org/10.1007/s000390050027), *Steiner Symmetrization is Continuous in W 1, p*; [Haberl, Schuster & Xiao 2011](https://doi.org/10.1007/s00208-011-0640-9), *An asymmetric affine Pólya-Szegö principle*


