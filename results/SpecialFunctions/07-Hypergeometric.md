# Special Functions — Hypergeometric

Area `PaperLib.Analysis.SpecialFunctions` of DeepMind's PaperLib: 925 modules, 24,980 public theorems, 2,699 definitions. This file is part 7 of 12 (36 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Hypergeometric/NegativeHalfAsymptotics` | 12 | Pfaff Continuation and Negative-Argument Asymptotics of ${}_2F_1(1/2, m/2; 3/2; -u^2)$ |
| `Hypergeometric/ParabolicCylinder` | 45 | Weber Parabolic Cylinder Functions and Affine Quadratic-Potential ODE Solver |
| `Hypergeometric/ParabolicCylinderIntegral` | 3 | Order-Entireness and Gaussian Integral Representation of Parabolic Cylinder Functions |
| `Hypergeometric/PartialSum` | 22 | Complex Gamma-Pochhammer Symbols, Hypergeometric Partial-Sum Reversal, Thomae's Transformation, |
| `Hypergeometric/Pfaff` | 22 | Pfaff Transformations and Half-Line Continuation of Gauss's Hypergeometric Function |
| `Hypergeometric/PfaffExtension` | 26 | Half-Plane Pfaff Analytic Continuation, ODE, and DLMF 15.8.2 Inversion for `₂F₁` |
| `Hypergeometric/PochhammerBounds` | 31 | Pochhammer Nonvanishing, Duplication, Quantitative Bounds, and Conjugate Pairing |
| `Hypergeometric/PowerIntegral` | 27 | Hypergeometric Power Integrals and Binomial Power ODEs |
| `Hypergeometric/PowerProductRecurrence` | 10 | Hypergeometric Power-Product Recurrences, Digamma Sums, and Barnard–Richards–Tiedeman |
| `Hypergeometric/Quadratic` | 19 | Quadratic Transformations of `₂F₁` and Symmetric Beta–`₃F₂` Integrals |
| `Hypergeometric/SU2ClebschGordan` | 14 | Doubled-Spin `SU(2)` Clebsch–Gordan Coefficients, Hypergeometric Forms, and Three-Term Recurrences |
| `Hypergeometric/SlitContinuation` | 26 | Analytic Continuation of Generalized Hypergeometric Functions on the Cut Plane |
| `Hypergeometric/SrivastavaDaoust` | 26 | Integer-Indexed Pochhammer Symbols and Srivastava–Daoust Hypergeometric Series |
| `Hypergeometric/Summation` | 4 | Gauss's Summation Theorem at `z = 1` |
| `Hypergeometric/SymmetricGauss` | 31 | Symmetric Half-Integer Gauss Hypergeometric Functions `${}_2F_1(1/2 - m, 1/2 + m; 1; z)` |
| `Hypergeometric/SymmetricGaussLog` | 2 | Logarithmic Singularity of Symmetric Half-Integer Gauss Hypergeometric Functions |
| `Hypergeometric/TailIntegral` | 11 | Binomial-Power Tail Integrals, Laplace Transform Derivatives, and Alternating Laplace Comparison |
| `Hypergeometric/Terminating` | 31 | Terminating Hypergeometric Series and Leibniz–Hypergeometric Identities |
| `Hypergeometric/Thomae` | 11 | Kummer–Thomae and Thomae Transformations for Unit-Argument Regularized `₃F₂(1)` |
| `Hypergeometric/ThomaeClebschGordan` | 18 | Thomae's Terminating `₃F₂(1)` Transformation, Confluent Overlaps, and Integer Racah Sum |
| `Hypergeometric/ThreeFTwo` | 23 | Generalized `${}_{m+1}F_m` Convergence, Prudnikov's `${}_3F_2(1)` Formula, and Dixon's Theorem |
| `Hypergeometric/Transform` | 26 | Hypergeometric Transformations, Analytic ODE Uniqueness, and Contiguous Relations |
| `Hypergeometric/Tricomi` | 8 | Tricomi's Confluent Hypergeometric Function and Laplace–Gegenbauer Integrals |
| `Hypergeometric/TricomiConnection` | 9 | Tricomi Confluent Hypergeometric Connection Formula and Small-Argument Asymptotics |
| `Hypergeometric/TricomiRecurrence` | 8 | Tricomi Confluent Hypergeometric Contiguous Recurrences and First-Parameter Analyticity |
| `Hypergeometric/TricomiSpecialValues` | 21 | Special Values and Unit-Interval Representation of Tricomi's `U` |
| `Hypergeometric/WellPoised` | 7 | Very-Well-Poised Hypergeometric Transformations: Dougall and Whipple |
| `Hypergeometric/Whittaker` | 27 | Whittaker Confluent Hypergeometric Functions `M_{κ,μ}` and `W_{κ,μ}` |
| `Hypergeometric/WhittakerSlit` | 44 | Slit-Plane Analytic Continuation of Tricomi's `U` and Whittaker's `W` |
| `Hypergeometric/WilsonAlgebra` | 30 | Algebraic and Trigonometric Reduction for the Complex de Branges--Wilson Residue Sum |
| `Hypergeometric/WilsonContour` | 11 | Regularized Wilson Integral, Analytic Continuation, and Shift Step |
| `Hypergeometric/WilsonRectangle` | 4 | Rectangle Contour Residue Evaluation for the Complex de Branges--Wilson Integrand |
| `Hypergeometric/WilsonResidues` | 7 | Dougall Pole Summation and Full Parameter Reduction for the de Branges--Wilson Integral |
| `Hypergeometric/Wronskian` | 23 | Contiguous Derivative Shifts, Second Frobenius Solution, and Wronskian for `₂F₁` |
| `Hypergeometric/ZeroBalanced` | 4 | Zero-Balanced Gauss Hypergeometric Logarithmic Expansion and Boundary Asymptotics |
| `Hypergeometric/ZwillingerIntegral` | 14 | Zwillinger Trigonometric-Beta Integrals and Diagonal Vandermonde `₃F₂` Summation |

### Pfaff Continuation and Negative-Argument Asymptotics of ${}_2F_1(1/2, m/2; 3/2; -u^2)$

`PaperLib.Analysis.SpecialFunctions.Hypergeometric.NegativeHalfAsymptotics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SpecialFunctions/Hypergeometric/NegativeHalfAsymptotics.lean) · 12 public theorems · 1 definitions · 625 lines

Flags: 1 formalization caveat

This module develops the real-analytic Pfaff continuation of the Gaussian hypergeometric function ${}_2F_1(a, b; c; x)$ to the negative real half-line $x \le 0$ and establishes explicit integral identities, improper limits, tail asymptotics, and elementary $\arctan$ reductions for the family ${}_2F_1(1/2, m/2; 3/2; -u^2)$ ($m > 1$, $u \in \mathbb{R}$).

**Main declarations**

- `Real.pfaffHypergeometric`: analytic continuation $(1 - x)^{-a} {}_2F_1(a, c - b; c; x / (x - 1))$ of ${}_2F_1(a, b; c; x)$ valid for all $x \le 0$.
- `Real.pfaffHypergeometric_eq_ordinaryHypergeometric`: agreement with `ordinaryHypergeometric` on $(-1, 0]$.
- `Real.integral_zero_to_one_add_sq_rpow_neg_half` and `Real.integral_zero_to_rpow_add_sq_rpow_neg_half`: evaluation of $\int_0^s (r^2 + v^2)^{-m/2}\,dv$ via `Real.pfaffHypergeometric (1 / 2) (m / 2) (3 / 2) (-(s / r) ^ 2)`.
- `Real.integral_Ioi_rpow_add_sq_rpow_neg_half` and `Real.integral_rpow_add_sq_rpow_neg_half`: improper integrals on $(0, \infty)$ and $\mathbb{R}$ in terms of `Real.Gamma`.
- `Real.integral_Ioi_from_rpow_add_sq_rpow_neg_half`: upper tail integral $\int_R^\infty (r^2 + v^2)^{-m/2}\,dv$ ($R \ge 0$) in closed hypergeometric form.
- `Real.integral_Ioi_from_rpow_add_sq_rpow_neg_half_le` and `Real.tendsto_tail_rpow_add_sq_div_asymptotic`: sharp algebraic upper bound and large-$R$ asymptotic $\frac{1}{(m - 1) R^{m - 1}}$.
- `Real.pfaffHypergeometric_half_one_three_halves`: elementary reduction $u \, \mathrm{pfaffHypergeometric}(1/2, 1, 3/2, -u^2) = \arctan u$.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas establishing Pfaff continuation and negative-argument asymptotics of Gauss hypergeometric functions. (12 declarations; Becken & Schmelcher 2000; Temme 2003)

**Sources**: [Becken & Schmelcher 2000](https://doi.org/10.1016/s0377-0427(00)00267-3), *The analytic continuation of the Gaussian hypergeometric function 2F1(a,b;c;z) for arbitrary parameters*; [Temme 2003](https://doi.org/10.1016/s0377-0427(02)00627-1), *Large parameter cases of the Gauss hypergeometric function*; [Temme 1996](https://doi.org/10.1002/9781118032572), *Special Functions*; [Beals & Wong 2010](https://doi.org/10.1017/cbo9780511762543), *Special Functions*


### Weber Parabolic Cylinder Functions and Affine Quadratic-Potential ODE Solver

`PaperLib.Analysis.SpecialFunctions.Hypergeometric.ParabolicCylinder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SpecialFunctions/Hypergeometric/ParabolicCylinder.lean) · 45 public theorems · 3 definitions · 1,208 lines

Flags: 1 formalization caveat

This module develops Weber's parabolic cylinder functions in the complex plane on top of Kummer's confluent hypergeometric function `Complex.kummerM`:

1. **Even and odd canonical Weber solutions** (`Complex.parabolicCylinderEven`, `Complex.parabolicCylinderOdd`): Kummer-series definitions, origin evaluations, parity, entireness on `ℂ`, first derivatives, and unconditional verification of Weber's differential equation `y'' + (ν + 1 / 2 - z ^ 2 / 4) * y = 0`.
2. **Standard Weber parabolic cylinder function** (`Complex.parabolicCylinderD`): standard Gamma-weighted linear combination of even and odd Weber solutions, origin value and slope, entireness, base-case witnesses at orders `ν = 0` and `ν = 1`, and Weber's differential equation for both `z ↦ D_ν(z)` and its companion `z ↦ D_{-ν-1}(i z)`.
3. **Exact Wronskian and linear independence**: constancy of the Wronskian on `ℂ`, exact evaluation `W(D_ν, D_{-ν-1}(i ·))(z) = exp (-i π (ν + 1) / 2) ≠ 0`, and `ℂ`-linear independence of the companion pair over both `ℂ → ℂ` and `ℝ → ℂ`.
4. **Affine-scaled quadratic potential solver**: general reduction of `Y'' + (C₁ + C₂ (z - a) + C₃ (z - a)²) Y = 0` (`C₃ ≠ 0`, `ω⁴ = -4 C₃`) to Weber's equation with `γ = ω (C₂ - 2 a C₃) / (2 C₃)` and `ν = -1 / 2 + (C₁ - C₂² / (4 C₃)) / ω²`, linear independence over `ℂ` and `ℝ`, and explicit principal-branch formulas for `ω` and `ν`.

**Main declarations**

- `Complex.parabolicCylinderEven`, `Complex.parabolicCylinderEven_def`, `Complex.parabolicCylinderEven_apply`, `Complex.parabolicCylinderEven_zero`, `Complex.parabolicCylinderEven_neg`, `Complex.analyticOnNhd_parabolicCylinderEven`, `Complex.hasDerivAt_parabolicCylinderEven`, `Complex.parabolicCylinderEven_ode`.
- `Complex.parabolicCylinderOdd`, `Complex.parabolicCylinderOdd_def`, `Complex.parabolicCylinderOdd_apply`, `Complex.parabolicCylinderOdd_zero`, `Complex.parabolicCylinderOdd_neg`, `Complex.analyticOnNhd_parabolicCylinderOdd`, `Complex.hasDerivAt_parabolicCylinderOdd`, `Complex.parabolicCylinderOdd_ode`.
- `Complex.parabolicCylinderD`, `Complex.parabolicCylinderD_def`, `Complex.parabolicCylinderD_apply`, `Complex.parabolicCylinderD_zero`, `Complex.deriv_parabolicCylinderD_zero`, `Complex.analyticOnNhd_parabolicCylinderD`, `Complex.differentiable_parabolicCylinderD`, `Complex.differentiableAt_parabolicCylinderD`, `Complex.hasDerivAt_parabolicCylinderD_deriv`, `Complex.parabolicCylinderD_zero_order`, `Complex.parabolicCylinderD_one_order`, `Complex.parabolicCylinderD_ode`, `Complex.parabolicCylinderD_companion_ode`.
- `Complex.wronskian_parabolicCylinderD_companion`, `Complex.wronskian_parabolicCylinderD_companion_ne_zero`, `Complex.linearIndependent_parabolicCylinderD_companion`, `Complex.linearIndependent_parabolicCylinderD_companion_real`.
- `Complex.parabolicCylinderD_affine_ode`, `Complex.parabolicCylinderD_companion_affine_ode`, `Complex.parabolicCylinderD_affine_linearComb_ode`, `Complex.parabolicCylinderD_affine_linearComb_real_ode`, `Complex.linearIndependent_parabolicCylinderD_affine`, `Complex.linearIndependent_parabolicCylinderD_affine_real`, `Complex.omega_pow_four_principal`, `Complex.omega_principal_ne_zero`, `Complex.nu_principal_eq`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas establishing Weber parabolic cylinder functions and affine quadratic-potential ODE solutions. (45 declarations; Olver 1959; Temme 2000)

**Sources**: [Olver 1959](https://doi.org/10.6028/jres.063b.014), *Uniform asymptotic expansions for Weber parabolic cylinder functions of large orders*; [Temme 2000](https://doi.org/10.1016/s0377-0427(00)00347-2), *Numerical and asymptotic aspects of parabolic cylinder functions*; [Whittaker & Watson 1996](https://doi.org/10.1017/9781009004091), *A Course of Modern Analysis*; [Temme 1996](https://doi.org/10.1002/9781118032572), *Special Functions*; [Slavyanov, Lay & Seeger 2000](https://doi.org/10.1093/oso/9780198505730.001.0001), *Special Functions: A Unified Theory Based on Singularities*


### Order-Entireness and Gaussian Integral Representation of Parabolic Cylinder Functions

`PaperLib.Analysis.SpecialFunctions.Hypergeometric.ParabolicCylinderIntegral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SpecialFunctions/Hypergeometric/ParabolicCylinderIntegral.lean) · 3 public theorems · 0 definitions · 1,028 lines

This module extends `Complex.parabolicCylinderD` (`D_ν(z)`) from `PaperLib.Analysis.SpecialFunctions.Hypergeometric.ParabolicCylinder` with entire holomorphicity in the complex order `ν` and the Gaussian Laplace–Fourier integral representation on the open right half-plane `Re(λ) > 0`.

**Main declarations**

- `Complex.differentiable_parabolicCylinderD_left`: for every fixed `z : ℂ`, the map `ν ↦ D_ν(z)` is entire on `ℂ`.
- `Complex.integrable_add_mul_I_cpow_mul_gaussian`: for every `ν : ℂ` and `lam : ℂ` with `0 < lam.re`, `t ↦ (lam + t * I) ^ ν * exp (-t^2 / 2)` is Lebesgue integrable on `ℝ`.
- `Complex.integral_cpow_mul_gaussian_eq_parabolicCylinderD`: for every `ν : ℂ` and `lam : ℂ` with `0 < lam.re`, `∫ t : ℝ, (lam + t * I) ^ ν * exp (-t^2 / 2) = √(2π) * exp (lam^2 / 4) * D_ν(lam)`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas establishing order-entireness and Gaussian integral representations of parabolic cylinder functions. (3 declarations; Goldstein 1932; Temme 2000)

**Sources**: [Goldstein 1932](https://doi.org/10.1112/plms/s2-34.1.103), *Operational Representations of Whittaker's Confluent Hypergeometric Function and Weber's Parabolic Cylinder Function*; [Temme 2000](https://doi.org/10.1016/s0377-0427(00)00347-2), *Numerical and asymptotic aspects of parabolic cylinder functions*; [Whittaker & Watson 1996](https://doi.org/10.1017/9781009004091), *A Course of Modern Analysis*; [Buchholz 1969](https://doi.org/10.1007/978-3-642-88396-5), *The Confluent Hypergeometric Function*


### Complex Gamma-Pochhammer Symbols, Hypergeometric Partial-Sum Reversal, Thomae's Transformation,

`PaperLib.Analysis.SpecialFunctions.Hypergeometric.PartialSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SpecialFunctions/Hypergeometric/PartialSum.lean) · 22 public theorems · 1 definitions · 964 lines

Flags: 1 formalization caveat

**Main declarations**

- `Complex.gammaPochhammer`, `Complex.gammaPochhammer_zero`, `Complex.gammaPochhammer_natCast`, `Complex.gammaPochhammer_add`, `Complex.gammaPochhammer_neg_natCast_mul_ascPochhammer`, `Complex.gammaPochhammer_neg_natCast`, `Complex.neg_one_zpow_div_gammaPochhammer_refl_of_even`, `Complex.neg_one_zpow_div_gammaPochhammer_refl_of_odd`.
- `Hypergeometric.sum_range_generalizedCoeff_eq_terminatingGeneralized`, `Hypergeometric.sum_range_pochhammer_three_three_eq_terminatingGeneralized`, `Hypergeometric.thomae_terminating_3F2_sum`, `Hypergeometric.terminatingGeneralized_thomae_3F2`.
- `PowerSeries.coeff_rescale_neg_one_binomialSeries_eq_ascPochhammer_div_factorial`, `PowerSeries.coeff_rescale_neg_one_binomialSeries_mul_eq_terminatingGeneralized`, `PowerSeries.laurentSeries_coeff_zero_rescale_neg_one_binomialSeries_mul_single`, `PowerSeries.coeff_rescale_binomialSeries_mul_eq_jacobiPoly`, `PowerSeries.laurentSeries_coeff_zero_rescale_binomialSeries_mul_single`.
- `Polynomial.jacobiPoly_eval_eq_terminatingGeneralized_pfaff`.
- `Complex.neg_one_zpow_div_gammaPochhammer_refl_one_one_sixth`, `Hypergeometric.terminatingGeneralized_thomae_3F2_witness_rat`, `Hypergeometric.sum_range_pochhammer_three_three_witness_rat`, `Polynomial.jacobiPoly_eval_pfaff_witness_rat`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas establishing complex Gamma-Pochhammer symbols, partial-sum reversal, and Thomae transformations. (22 declarations; Whipple 1927; Bailey 1929)

**Sources**: [Whipple 1927](https://doi.org/10.1112/plms/s2-26.1.257), *Some Transformations of Generalized Hypergeometric Series*; [Bailey 1929](https://doi.org/10.1112/plms/s2-29.1.495), *Transformations of Generalized Hypergeometric Series*; [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*; [Gasper & Rahman 2004](https://doi.org/10.1017/cbo9780511526251), *Basic Hypergeometric Series*


### Pfaff Transformations and Half-Line Continuation of Gauss's Hypergeometric Function

`PaperLib.Analysis.SpecialFunctions.Hypergeometric.Pfaff` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SpecialFunctions/Hypergeometric/Pfaff.lean) · 22 public theorems · 1 definitions · 667 lines

Flags: 1 formalization caveat

This module establishes Pfaff's linear transformations for Gauss's ordinary hypergeometric function `ordinaryHypergeometric` (`₂F₁`) and constructs its canonical real analytic continuation `Real.gaussHypergeometric` on the half-line `(-∞, 1)`, proved entirely in Lean with standard axioms:

1. **Möbius argument identities**: for `x < 1 / 2`, `|x / (x - 1)| < 1` (`Real.abs_div_sub_one_lt_one_of_lt_half`), together with the involution `(x / (x - 1)) / (x / (x - 1) - 1) = x` and `1 - x / (x - 1) = (1 - x)⁻¹` for `x ≠ 1`.
2. **Pfaff's linear transformations on `(-1, 1 / 2)`**: `Real.ordinaryHypergeometric_pfaff_left` and `Real.ordinaryHypergeometric_pfaff_right`, proved by expanding `(1 - x) ^ (-a)` and `(1 - x) ^ (-(a + k))` in binomial power series on `(-1 / 3, 1 / 3)`, regrouping the absolutely summable double series via Chu–Vandermonde (`ordinaryHypergeometric_neg_natCast_one`), and extending across `(-1, 1 / 2)` by uniqueness of real-analytic functions.
3. **Canonical half-line continuation (`Real.gaussHypergeometric`)**: piecewise glued via Pfaff's transformation on `(-∞, 0]` and the hypergeometric series on `(0, ∞)`, satisfying agreement with `ordinaryHypergeometric` on `(-1, 1)`, upper-parameter symmetry on `(-∞, 1)` (via Euler's transformation), global Pfaff transformations on `(-∞, 1)`, Euler's left and right Beta integral representations on `(-∞, 1)`, real analyticity and `C^∞` smoothness on `(-∞, 1)`, the zero-parameter normalization `Real.gaussHypergeometric_zero_left`, and the divergence witness at `x = -2` (`Real.gaussHypergeometric_witness_neg_two`).

**Main declarations**

- `Real.abs_div_sub_one_lt_one_of_lt_half`, `Real.div_sub_one_involutive`, `Real.one_sub_div_sub_one`.
- `Real.ordinaryHypergeometric_pfaff_left`, `Real.ordinaryHypergeometric_pfaff_right`.
- `Real.gaussHypergeometric`, `Real.gaussHypergeometric_def`, `Real.gaussHypergeometric_zero`, `Real.gaussHypergeometric_of_nonpos`, `Real.gaussHypergeometric_of_pos`.
- `Real.gaussHypergeometric_eq_ordinaryHypergeometric`, `Real.gaussHypergeometric_symm`, `Real.gaussHypergeometric_eq_pfaff_ordinary_left`, `Real.gaussHypergeometric_eq_pfaff_ordinary_right`, `Real.gaussHypergeometric_pfaff_left`, `Real.gaussHypergeometric_pfaff_right`.
- `Real.gaussHypergeometric_eq_euler_integral_left`, `Real.gaussHypergeometric_eq_euler_integral_right`.
- `Real.analyticOnNhd_gaussHypergeometric`, `Real.contDiffOn_gaussHypergeometric`.
- `Real.gaussHypergeometric_zero_left`, `Real.gaussHypergeometric_self_right`, `Real.gaussHypergeometric_witness_neg_two`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas establishing Pfaff transformations and half-line continuation of Gauss hypergeometric functions. (22 declarations; Vidūnas 2009; Becken & Schmelcher 2000)

**Sources**: [Vidūnas 2009](https://doi.org/10.1619/fesi.52.139), *Algebraic Transformations of Gauss Hypergeometric Functions*; [Becken & Schmelcher 2000](https://doi.org/10.1016/s0377-0427(00)00267-3), *The analytic continuation of the Gaussian hypergeometric function 2F1(a,b;c;z) for arbitrary parameters*; [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*; [Beals & Wong 2010](https://doi.org/10.1017/cbo9780511762543), *Special Functions*


### Half-Plane Pfaff Analytic Continuation, ODE, and DLMF 15.8.2 Inversion for `₂F₁`

`PaperLib.Analysis.SpecialFunctions.Hypergeometric.PfaffExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SpecialFunctions/Hypergeometric/PfaffExtension.lean) · 26 public theorems · 2 definitions · 801 lines

Flags: 2 formalization caveats

This module develops the Pfaff analytic continuation of Gauss's ordinary hypergeometric function `ordinaryHypergeometric` (`₂F₁`) to the complex left half-plane `{z : ℂ | z.re < 1 / 2}` and the real half-line `Set.Iio (1 / 2 : ℝ)`, together with its differential equation, symmetry, DLMF 15.8.2 inversion formula (`z → 1 / z`) on negative real arguments, and large-argument asymptotics as `x → -∞`:

1. **Complex half-plane Pfaff extension (`Complex.ordinaryHypergeometricPfaff`)**: defined by `(1 - z) ^ (-a) * ₂F₁(a, c - b; c; z / (z - 1))`, matching `₂F₁(a, b; c; z)` on `‖z‖ < 1` with `z.re < 1 / 2`, analytic on `{z : ℂ | z.re < 1 / 2}`, and satisfying the hypergeometric derivative formula, Gauss's ODE, parameter symmetry `a ↔ b`, and Euler's transformation across the full half-plane `{z : ℂ | z.re < 1 / 2}`.
2. **Real half-line Pfaff extension (`Real.ordinaryHypergeometricPfaff`)**: `C^∞` smoothness, termwise derivative, Gauss's ODE, symmetry, and Euler transformation on `Set.Iio (1 / 2 : ℝ)`.
3. **DLMF 15.8.2 inversion and `x → -∞` asymptotics**: unconditional proof of the two-branch inversion identity on `x < 0` (`Real.ordinaryHypergeometricPfaff_connection_inv`, `Real.ordinaryHypergeometricPfaff_inv_neg`, and `Real.ordinaryHypergeometricPfaff_inv_lt_neg_one` with convergent series at `1 / x ∈ (-1, 0)`), plus the leading-order limit and `O((-x) ^ (-min 1 (b - a)))` remainder estimate as `x → -∞`.
4. **Non-vacuity and sharpness witnesses**: exact evaluation at `x = -2` (outside the unit disk) and a counterexample showing failure of DLMF 15.8.2 when `b - a ∈ ℤ`.

**Main declarations**

- `Complex.ordinaryHypergeometricPfaff`, `Complex.ordinaryHypergeometricPfaff_def`, `Complex.ordinaryHypergeometricPfaff_zero`, `Complex.ordinaryHypergeometricPfaff_eq_of_norm_lt_one`, `Complex.analyticOnNhd_ordinaryHypergeometricPfaff`, `Complex.hasDerivAt_ordinaryHypergeometricPfaff`, `Complex.deriv_ordinaryHypergeometricPfaff`, `Complex.ordinaryHypergeometricPfaff_ode`, `Complex.ordinaryHypergeometricPfaff_symm`, `Complex.ordinaryHypergeometricPfaff_euler_transform`.
- `Real.ordinaryHypergeometricPfaff`, `Real.ordinaryHypergeometricPfaff_def`, `Real.ordinaryHypergeometricPfaff_zero`, `Real.ordinaryHypergeometricPfaff_ofReal`, `Real.ordinaryHypergeometricPfaff_eq_of_Ioo`, `Real.ordinaryHypergeometricPfaff_symm`, `Real.ordinaryHypergeometricPfaff_euler_transform`, `Real.contDiffOn_ordinaryHypergeometricPfaff`, `Real.hasDerivAt_ordinaryHypergeometricPfaff`, `Real.deriv_ordinaryHypergeometricPfaff`, `Real.ordinaryHypergeometricPfaff_ode`, `Real.ordinaryHypergeometricPfaff_connection_inv`, `Real.ordinaryHypergeometricPfaff_inv_neg`, `Real.ordinaryHypergeometricPfaff_inv_lt_neg_one`, `Real.tendsto_rpow_mul_ordinaryHypergeometricPfaff_atBot`, `Real.rpow_mul_ordinaryHypergeometricPfaff_sub_isBigO`.
- `Real.ordinaryHypergeometricPfaff_witness`, `Real.ordinaryHypergeometricPfaff_pole_counterexample`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas establishing half-plane Pfaff analytic continuation, differential equation, and inversion identities. (26 declarations; Becken & Schmelcher 2000; Temme 2003)

**Sources**: [Becken & Schmelcher 2000](https://doi.org/10.1016/s0377-0427(00)00267-3), *The analytic continuation of the Gaussian hypergeometric function 2F1(a,b;c;z) for arbitrary parameters*; [Temme 2003](https://doi.org/10.1016/s0377-0427(02)00627-1), *Large parameter cases of the Gauss hypergeometric function*; [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*; [Temme 1996](https://doi.org/10.1002/9781118032572), *Special Functions*


### Pochhammer Nonvanishing, Duplication, Quantitative Bounds, and Conjugate Pairing

`PaperLib.Analysis.SpecialFunctions.Hypergeometric.PochhammerBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SpecialFunctions/Hypergeometric/PochhammerBounds.lean) · 31 public theorems · 0 definitions · 810 lines

Analytic and algebraic estimates for rising Pochhammer symbols `(ascPochhammer ℂ n).eval u`, power-polynomial series summability, and conjugation-invariant Gamma multisets:

1. **Pochhammer nonvanishing, duplication, and Gamma ratios**: nonvanishing in the open right half-plane (`Hypergeometric.ascPochhammer_eval_ne_zero`, `Hypergeometric.ascPochhammer_eval_ne_zero_of_re_pos`, shifted `natCast` forms), complex Gamma-quotient representations (`Hypergeometric.Gamma_add_natCast_eq_Gamma_mul_ascPochhammer`, `Hypergeometric.ascPochhammer_eval_eq_Gamma_div`, `Hypergeometric.ascPochhammer_eval_eq_Gamma_div_of_re_pos`), the characteristic-zero duplication formula (`Hypergeometric.ascPochhammer_two_mul_eq`, `Hypergeometric.factorial_two_mul_complex`), and the reciprocal central binomial bound `Hypergeometric.centralBinom_div_four_pow_le`.
2. **Quantitative Pochhammer bounds**: right-half-plane factorial lower bound `Hypergeometric.le_norm_ascPochhammer`, reciprocal bound `Hypergeometric.inv_norm_ascPochhammer_le`, Bernoulli-telescoping factorial-polynomial upper bounds `Hypergeometric.norm_ascPochhammer_div_factorial_le`, `Hypergeometric.norm_ascPochhammer_le`, `Hypergeometric.norm_ascPochhammer_add_sub_le`, `Hypergeometric.norm_ascPochhammer_add_natCast_sub_le`, and the uniform shifted ratio bound `Hypergeometric.norm_ascPochhammer_add_div_le` (with its `v + k`, `u + k` variant `Hypergeometric.norm_ascPochhammer_add_natCast_div_le`).
3. **Power-polynomial series and Multiset conjugate pairing**: convergence of `∑' n, (1 + n)^σ * ‖ρ‖^n` (`‖ρ‖ < 1`) and `∑' n, (1 + n)^σ * R^n / n!` (`0 ≤ R`), squared modulus factorization `Hypergeometric.normSq_prod_Gamma_add_mul_I_eq_of_conj`, and canonical conjugate-pair decompositions for 2-, 3-, and 4-element conjugation-invariant multisets in the open right half-plane (`Hypergeometric.exists_conj_pair`, `Hypergeometric.exists_conj_pair_triple`, `Hypergeometric.exists_conj_pair_quad`).
4. **Non-vacuity and sharpness witnesses**: concrete modulus checks and counterexamples verifying the necessity of `1 ≤ j`, `0 < u.re`, `max (u.re⁻¹) 1`, and the global non-pole hypothesis in `Hypergeometric.ascPochhammer_eval_eq_Gamma_div`.

**Main declarations**

- `Hypergeometric.ascPochhammer_eval_ne_zero`, `Hypergeometric.ascPochhammer_eval_ne_zero_of_re_pos`, `Hypergeometric.ascPochhammer_eval_natCast_add_ne_zero_of_re_pos`, `Hypergeometric.ascPochhammer_eval_add_natCast_ne_zero_of_re_pos`, `Hypergeometric.Gamma_add_natCast_eq_Gamma_mul_ascPochhammer`, `Hypergeometric.ascPochhammer_eval_eq_Gamma_div`, `Hypergeometric.ascPochhammer_eval_eq_Gamma_div_of_re_pos`, `Hypergeometric.ascPochhammer_two_mul_eq`, `Hypergeometric.factorial_two_mul_complex`, `Hypergeometric.centralBinom_div_four_pow_le`.
- `Hypergeometric.le_norm_ascPochhammer`, `Hypergeometric.inv_norm_ascPochhammer_le`, `Hypergeometric.norm_ascPochhammer_div_factorial_le`, `Hypergeometric.norm_ascPochhammer_le`, `Hypergeometric.norm_ascPochhammer_add_sub_le`, `Hypergeometric.norm_ascPochhammer_add_natCast_sub_le`, `Hypergeometric.norm_ascPochhammer_add_div_le`, `Hypergeometric.norm_ascPochhammer_add_natCast_div_le`.
- `Hypergeometric.summable_one_add_nat_rpow_mul_pow`, `Hypergeometric.summable_one_add_nat_rpow_mul_div_factorial`, `Hypergeometric.normSq_prod_Gamma_add_mul_I_eq_of_conj`, `Hypergeometric.exists_conj_pair`, `Hypergeometric.exists_conj_pair_triple`, `Hypergeometric.exists_conj_pair_quad`.
- `Hypergeometric.norm_ascPochhammer_div_factorial_le_witness`, `Hypergeometric.ascPochhammer_eval_zero_one`, `Hypergeometric.ascPochhammer_eval_neg_one_two`, `Hypergeometric.not_le_norm_ascPochhammer_zero_index`, `Hypergeometric.ascPochhammer_eval_eq_Gamma_div_pole`, `Hypergeometric.not_norm_ascPochhammer_add_div_le_without_inv`, `Hypergeometric.exists_conj_pair_triple_witness`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas establishing Pochhammer nonvanishing, duplication, quantitative bounds, and conjugate pairing. (31 declarations; Wright 1935; Ancarani & Gasaneo 2009)

**Sources**: [Wright 1935](https://doi.org/10.1112/jlms/s1-10.40.286), *The Asymptotic Expansion of the Generalized Hypergeometric Function*; [Ancarani & Gasaneo 2009](https://doi.org/10.1088/1751-8113/42/39/395208), *Derivatives of any order of the Gaussian hypergeometric function 2F1(a,b,c;z) with respect to the parameters a, b and c*; [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*; [Whittaker & Watson 1996](https://doi.org/10.1017/9781009004091), *A Course of Modern Analysis*


### Hypergeometric Power Integrals and Binomial Power ODEs

`PaperLib.Analysis.SpecialFunctions.Hypergeometric.PowerIntegral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SpecialFunctions/Hypergeometric/PowerIntegral.lean) · 27 public theorems · 1 definitions · 817 lines

This module develops reusable real-variable hypergeometric power-integral evaluations and the canonical solution theory of the first-order binomial power ODE `y * g'(y) - g(y) = (1 - y ^ p) ^ (-α)` on `[0, 1)`:

1. **Pochhammer ratio identities**: closed-form evaluation of `(-1 / p)_k / (1 - 1 / p)_k` for `1 < p` (`Real.ascPochhammer_one_sub_inv_ne_zero`, `Real.ascPochhammer_neg_inv_div_one_sub_inv`, `Real.ascPochhammer_neg_inv_div_one_sub_inv_eq`) and its `p = 2` specialization `Real.ascPochhammer_neg_half_div_half`.
2. **Reciprocal-square binomial power integral**: derivative of `t ↦ t * ₂F₁(-1 / 2, β; 1 / 2; t ^ (-2))` on `(1, ∞)` (`Real.hasDerivAt_mul_ordinaryHypergeometric_neg_half`), right boundary limit at `1⁺` (`Real.tendsto_mul_ordinaryHypergeometric_neg_half_one_right`), integrability (`Real.intervalIntegrable_one_sub_inv_sq_rpow_neg`), exact definite integral evaluation (`Real.integral_one_sub_inv_sq_rpow_neg`), strict monotonicity (`Real.strictMonoOn_integral_one_sub_inv_sq_rpow_neg`), and divergence at `∞` (`Real.tendsto_integral_one_sub_inv_sq_rpow_neg_atTop`) across the sharp range `β < 1`.
3. **Binomial power ODE profile (`Real.binomialPowerODEProfile`)**: definition `g(y) = -₂F₁(α, -1 / p; 1 - 1 / p; y ^ p)`, regularity on `[0, 1)` and `(0, 1)`, zero derivative at `0` for `1 < p`, first-order ODE `y * g'(y) - g(y) = (1 - y ^ p) ^ (-α)` and quotient/second-derivative forms, uniqueness of solutions on `[0, 1)` up to a linear term `C * y`, exact Gamma left limit at `1⁻`, positivity of the `α = 1 / 2` Gamma ratio for `2 < p`, and the sharp boundary witness at `(p, α) = (2, 1 / 2)`.

**Main declarations**

- `Real.ascPochhammer_one_sub_inv_ne_zero`, `Real.ascPochhammer_neg_inv_div_one_sub_inv`, `Real.ascPochhammer_neg_inv_div_one_sub_inv_eq`, `Real.ascPochhammer_neg_half_div_half`.
- `Real.hasDerivAt_mul_ordinaryHypergeometric_neg_half`, `Real.tendsto_mul_ordinaryHypergeometric_neg_half_one_right`, `Real.intervalIntegrable_one_sub_inv_sq_rpow_neg`, `Real.integral_one_sub_inv_sq_rpow_neg`, `Real.strictMonoOn_integral_one_sub_inv_sq_rpow_neg`, `Real.tendsto_integral_one_sub_inv_sq_rpow_neg_atTop`.
- `Real.binomialPowerODEProfile`, `Real.binomialPowerODEProfile_def`, `Real.binomialPowerODEProfile_apply`, `Real.binomialPowerODEProfile_zero`, `Real.continuousOn_binomialPowerODEProfile`, `Real.contDiffOn_binomialPowerODEProfile`, `Real.hasDerivAt_binomialPowerODEProfile_zero`, `Real.hasDerivAt_binomialPowerODEProfile`, `Real.binomialPowerODEProfile_ode`, `Real.hasDerivAt_binomialPowerODEProfile_div_self`, `Real.hasDerivAt_deriv_binomialPowerODEProfile`, `Real.eq_binomialPowerODEProfile_add_mul`, `Real.eq_binomialPowerODEProfile_add_deriv_zero_mul`, `Real.tendsto_binomialPowerODEProfile_one_left`, `Real.tendsto_binomialPowerODEProfile_half_one_left`, `Real.gamma_ratio_half_pos`, `Real.binomialPowerODEProfile_two_half`, `Real.tendsto_binomialPowerODEProfile_two_half_one_left`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas establishing hypergeometric power integrals and binomial power differential equations. (27 declarations; Carlson 1965; Chaudhry, Qadir, Srivastava & Paris 2003)

**Sources**: [Carlson 1965](https://doi.org/10.1090/s0002-9939-1965-0179389-6), *A hypergeometric mean value*; [Chaudhry, Qadir, Srivastava & Paris 2003](https://doi.org/10.1016/j.amc.2003.09.017), *Extended hypergeometric and confluent hypergeometric functions*; [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*; [Beals & Wong 2016](https://doi.org/10.1017/cbo9781316227381), *Special Functions and Orthogonal Polynomials*


### Hypergeometric Power-Product Recurrences, Digamma Sums, and Barnard–Richards–Tiedeman

`PaperLib.Analysis.SpecialFunctions.Hypergeometric.PowerProductRecurrence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SpecialFunctions/Hypergeometric/PowerProductRecurrence.lean) · 10 public theorems · 2 definitions · 903 lines

Flags: states conjecture(s)

This module develops four reusable components around Gauss's ordinary hypergeometric function `ordinaryHypergeometric` (`₂F₁`):

1. **Gauss contiguous identity on the open unit ball** (`Hypergeometric`): `c * ₂F₁(a, b; c; z) - b * (1 - z) * ₂F₁(a + 1, b + 1; c + 1; z) =` `(c - b) * ₂F₁(a + 1, b; c + 1; z)` over `[RCLike 𝕂]` when `c + n ≠ 0` (`∀ n : ℕ`) and `‖z‖ < 1`.
2. **Cauchy-product expansion and three-term recurrence for `(1 - x) ^ p * ₂F₁(a, b; c; x)`** (`Real.rpowMulOrdinaryHypergeometricCoeff`): explicit power-series coefficients `u_n` on `|x| < 1`, initial values `u_0 = 1` and `u_1 = a * b / c - p`, Cauchy-product convergence `Real.rpow_mul_ordinaryHypergeometric_hasSum`, and the general three-term recurrence `Real.rpowMulOrdinaryHypergeometricCoeff_recurrence` for `n ≥ 1` derived from the degree-3 polynomial differential equation satisfied by `U(x) = (1 - x) ^ p * ₂F₁(a, b; c; x)` and power-series coefficient uniqueness.
3. **Digamma-difference Pochhammer series** (`Real.tsum_ascPochhammer_div_mul_inv_eq_digamma_sub`): for `0 < b` and `b < c`, `∑' n : ℕ, ((b)_{n + 1} / (c)_{n + 1}) / (n + 1) = ψ(c) - ψ(c - b)`, proved via Tonelli's theorem on `(0, 1)` against Euler's Beta integral and the integral representation of the digamma difference.
4. **Barnard–Richards–Tiedeman (2010) Conjecture I** (`Hypergeometric.barnardRichardsTiedemanConjecture`): pure `Prop` definition (no extra axioms) of the conjectured second-type power mean comparison for `[₂F₁(-a, b; c; x)] ^ (1 / a)` on `x ∈ (0, 1)` with threshold `p₀* = a * log (1 - b / c) / log (Γ(c) * Γ(c + a - b) / (Γ(c + a) * Γ(c - b)))`, together with concrete rational evaluation witnesses.

**Main declarations**

- `Hypergeometric.mul_ordinaryHypergeometric_sub_one_sub_mul`.
- `Real.rpowMulOrdinaryHypergeometricCoeff`, `Real.rpowMulOrdinaryHypergeometricCoeff_def`, `Real.rpowMulOrdinaryHypergeometricCoeff_zero`, `Real.rpowMulOrdinaryHypergeometricCoeff_one`, `Real.rpow_mul_ordinaryHypergeometric_hasSum`, `Real.rpowMulOrdinaryHypergeometricCoeff_recurrence`.
- `Real.tsum_ascPochhammer_div_mul_inv_eq_digamma_sub`.
- `Hypergeometric.barnardRichardsTiedemanConjecture`, `Hypergeometric.barnardRichardsTiedemanConjecture_def`, `Hypergeometric.barnardRichardsTiedemanConjecture_iff`.
- `Real.rpow_mul_ordinaryHypergeometric_witness`.

**Literature-linked results**

- *conjecture, close match* — Barnard-Richards-Tiedeman open positivity conjecture for coefficients of fractional power products of Gauss hypergeometric functions. (1 declaration; Anderson, Barnard, Richards et al. 1995; Simić & Vuorinen 2012; Wang, Chu & Jiang 2016)
- *theorem, close match* — Theorems and lemmas establishing hypergeometric power-product recurrences and digamma coefficient sums. (10 declarations; Anderson, Barnard, Richards et al. 1995; Simić & Vuorinen 2012)

**Sources**: [Anderson, Barnard, Richards et al. 1995](https://doi.org/10.1090/s0002-9947-1995-1264800-3), *Inequalities for zero-balanced hypergeometric functions*; [Simić & Vuorinen 2012](https://doi.org/10.1155/2012/932061), *Landen Inequalities for Zero-Balanced Hypergeometric Functions*; [Wang, Chu & Jiang 2016](https://doi.org/10.1216/rmj-2016-46-2-679), *Ramanujan's cubic transformation inequalities for zero-balanced hypergeometric functions*; [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*; [Beals & Wong 2016](https://doi.org/10.1017/cbo9781316227381), *Special Functions and Orthogonal Polynomials*


### Quadratic Transformations of `₂F₁` and Symmetric Beta–`₃F₂` Integrals

`PaperLib.Analysis.SpecialFunctions.Hypergeometric.Quadratic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SpecialFunctions/Hypergeometric/Quadratic.lean) · 19 public theorems · 0 definitions · 899 lines

This module develops local and connected-domain uniqueness of analytic solutions of Gauss's hypergeometric differential equation at `0`, Kummer's quadratic transformation for `₂F₁`, rising Pochhammer duplication formulas, and symmetric binomial-weighted Beta–`₃F₂` integral evaluations on `[-1, 1]`:

1. **Uniqueness of analytic solutions of Gauss's hypergeometric ODE at `0`**: over `𝕂` (`[RCLike 𝕂]`) under lower-parameter non-resonance `∀ n : ℕ, c + n ≠ 0`, any function analytic at `0` vanishing at `0` and satisfying Gauss's hypergeometric ODE near `0` vanishes on a neighborhood of `0` (`Hypergeometric.eventuallyEq_zero_of_gauss_ode`) and on any preconnected open analyticity domain containing `0` (`Hypergeometric.eqOn_zero_of_gauss_ode`), yielding an ODE characterization of `ordinaryHypergeometric a b c` (`Hypergeometric.eqOn_ordinaryHypergeometric_of_gauss_ode`).
2. **Kummer's quadratic transformation for `₂F₁`**: on the maximal real interval `-3 + 2 * √2 < v < 1` around `0` where both `v` and `4 * v / (1 + v) ^ 2` lie in `(-1, 1)` and `1 + v > 0` (`Real.abs_four_mul_div_one_add_sq_lt_one`), `₂F₁(a, a + 1 / 2; c; 4 * v / (1 + v) ^ 2) = (1 + v) ^ (2 * a) * ₂F₁(2 * a, 2 * a - c + 1; c; v)` (`Real.ordinaryHypergeometric_quadratic_kummer`) and its nonnegative specialization on `[0, 1)` (`Real.ordinaryHypergeometric_quadratic_kummer_of_nonneg`).
3. **Pochhammer duplication and symmetric Beta–`₃F₂` integral**: rising-factorial duplication `(α)_{2k} = 2 ^ (2 * k) * (α / 2)_k * ((α + 1) / 2)_k` (`Real.ascPochhammer_eval_two_mul`), even factorial factorization `(2 * k)! = 2 ^ (2 * k) * (1 / 2)_k * k!` (`Real.two_mul_factorial_eq_ascPochhammer`), their ratio (`Real.ascPochhammer_eval_two_mul_div_factorial`), the symmetric Beta integral `∫ t in (-1)..1, |t| ^ a * (1 - t ^ 2) ^ b = B((a + 1) / 2, b + 1)` (`Real.integral_abs_rpow_mul_one_sub_sq_rpow`), and the binomial-weighted `₃F₂` integral on `[-1, 1]` for `|u| < 1` (`Real.hasSum_integral_one_sub_mul_rpow_neg_abs_rpow`, `Real.integral_one_sub_mul_rpow_neg_abs_rpow_mul_one_sub_sq_rpow`).
4. **Concrete evaluations and non-resonance sharpness**: origin checks (`v = 0`, `u = 0`), closed-form evaluation `₂F₁(1 / 2, 1; 2; 8 / 9) = 3 / 2` (`Real.ordinaryHypergeometric_half_one_two_eight_ninths`), concrete Beta–`₃F₂` evaluation at `(a, b, α, u) = (0, 0, -2, 1 / 2)` (`Real.integral_one_sub_half_mul_sq`), and a resonant ODE counterexample at `(a, b, c) = (-1, 0, 0)` (`Hypergeometric.gauss_ode_resonant_counterexample`).

**Main declarations**

- `Hypergeometric.eventuallyEq_zero_of_gauss_ode`, `Hypergeometric.eqOn_zero_of_gauss_ode`, `Hypergeometric.eqOn_ordinaryHypergeometric_of_gauss_ode`, `Hypergeometric.gauss_ode_resonant_counterexample`.
- `Real.abs_four_mul_div_one_add_sq_lt_one`, `Real.ordinaryHypergeometric_quadratic_kummer`, `Real.ordinaryHypergeometric_quadratic_kummer_of_nonneg`, `Real.ordinaryHypergeometric_quadratic_kummer_zero`, `Real.ordinaryHypergeometric_half_one_two_eight_ninths`.
- `Real.ascPochhammer_eval_two_mul`, `Real.two_mul_factorial_eq_ascPochhammer`, `Real.ascPochhammer_eval_two_mul_div_factorial`.
- `Real.intervalIntegrable_abs_rpow_mul_one_sub_sq_rpow`, `Real.integral_abs_rpow_mul_one_sub_sq_rpow`, `Real.intervalIntegrable_one_sub_mul_rpow_neg_abs_rpow_mul_one_sub_sq_rpow`, `Real.hasSum_integral_one_sub_mul_rpow_neg_abs_rpow`, `Real.integral_one_sub_mul_rpow_neg_abs_rpow_mul_one_sub_sq_rpow`, `Real.integral_one_sub_mul_rpow_neg_abs_rpow_zero`, `Real.integral_one_sub_half_mul_sq`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas establishing quadratic transformations of Gauss hypergeometric functions and symmetric beta integrals. (19 declarations; Vidūnas 2009; Berndt, Bhargava & Garvan 1995)

**Sources**: [Vidūnas 2009](https://doi.org/10.1619/fesi.52.139), *Algebraic Transformations of Gauss Hypergeometric Functions*; [Berndt, Bhargava & Garvan 1995](https://doi.org/10.1090/s0002-9947-1995-1311903-0), *Ramanujan’s theories of elliptic functions to alternative bases*; [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*; [Askey 1975](https://doi.org/10.1137/1.9781611970470), *Orthogonal Polynomials and Special Functions*


### Doubled-Spin `SU(2)` Clebsch–Gordan Coefficients, Hypergeometric Forms, and Three-Term Recurrences

`PaperLib.Analysis.SpecialFunctions.Hypergeometric.SU2ClebschGordan` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SpecialFunctions/Hypergeometric/SU2ClebschGordan.lean) · 14 public theorems · 5 definitions · 1,383 lines

Flags: 2 formalization caveats

This module develops the classical `SU(2)` Clebsch–Gordan coupling coefficients `Hypergeometric.su2ClebschGordan` indexed by doubled integers `(ta, tb, tc, tal, tbe, tga) = (2a, 2b, 2c, 2α, 2β, 2γ)` so integer and half-integer spins are unified without fractional indices:

1. **Definition, selection-rule vanishing, and swap-negation symmetry** (`ValidSU2ClebschGordan`, `su2ClebschGordan`, `su2ClebschGordanStep`, `su2ClebschGordan_eq_zero_of_not_valid`, `su2ClebschGordan_swap_neg`).
2. **Terminating `₃F₂(1)` representations** (`su2ClebschGordan_eq_terminatingGeneralized` and Thomae-dual `su2ClebschGordan_eq_terminatingGeneralized_thomae`).
3. **Unconditional ladder, Kibler `(tα, tβ)`, and coupled-spin `(tc ± 2)` three-term recurrences** (`su2ClebschGordan_ladder_minus`, `su2ClebschGordan_ladder_plus`, `su2ClebschGordan_kibler_threeTerm`, `su2ClebschGordan_cStep_threeTerm`) and **spin-`1/2` singlet witness** (`su2ClebschGordan_singlet_witness`).

**Main declarations**

- `Hypergeometric.ValidSU2ClebschGordan`, `Hypergeometric.su2ClebschGordan`, `Hypergeometric.su2ClebschGordanStep`.
- `Hypergeometric.su2ClebschGordan_eq_zero_of_not_valid`, `Hypergeometric.su2ClebschGordan_swap_neg`, `Hypergeometric.su2ClebschGordan_eq_terminatingGeneralized`, `Hypergeometric.su2ClebschGordan_eq_terminatingGeneralized_thomae`.
- `Hypergeometric.su2ClebschGordan_ladder_minus`, `Hypergeometric.su2ClebschGordan_ladder_plus`, `Hypergeometric.su2ClebschGordan_kibler_threeTerm`, `Hypergeometric.su2ClebschGordan_cStep_threeTerm`, `Hypergeometric.su2ClebschGordan_singlet_witness`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas establishing doubled-spin SU(2) Clebsch-Gordan coefficients, hypergeometric forms, and three-term recurrences. (14 declarations; Brussaard & Tolhoek 1957; Smirnov, Suslov & Shirokov 1984; Biedenharn, Blatt & Rose 1952)

**Sources**: [Brussaard & Tolhoek 1957](https://doi.org/10.1016/s0031-8914(57)95547-7), *Classical limits of Clebsch-Gordan coefficients, Racah coefficients and Dmnl (φ, ϑ, ψ)-functions*; [Smirnov, Suslov & Shirokov 1984](https://doi.org/10.1088/0305-4470/17/11/013), *Clebsch-Gordan coefficients and Racah coefficients for the SU(2) and SU(1,1) groups as the discrete analogues of the Poschl-Teller potential wavefunctions*; [Biedenharn, Blatt & Rose 1952](https://doi.org/10.1103/revmodphys.24.249), *Some Properties of the Racah and Associated Coefficients*; [Biedenharn, Louck & Carruthers 1984](https://doi.org/10.1017/cbo9780511759888), *Angular Momentum in Quantum Physics*; [Vilenkin 1968](https://doi.org/10.1090/mmono/022), *Special Functions and the Theory of Group Representations*; [Vilenkin & Klimyk 1992](https://doi.org/10.1007/978-94-017-2881-2), *Representation of Lie Groups and Special Functions*


### Analytic Continuation of Generalized Hypergeometric Functions on the Cut Plane

`PaperLib.Analysis.SpecialFunctions.Hypergeometric.SlitContinuation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SpecialFunctions/Hypergeometric/SlitContinuation.lean) · 26 public theorems · 6 definitions · 1,486 lines

Constructs the single-valued analytic continuation `Hypergeometric.generalizedSlit` of `{}_{q+1}F_q(a; b; z)` from `‖z‖ < 1` to `Hypergeometric.cutPlane = ℂ \ [1, ∞)`:

- **Cut plane**: `cutPlane`, geometry, unit-disk inclusion, and Möbius slit-mapping lemmas.
- **Euler–Beta recursion**: `generalizedSlit` on `q : ℕ`, Cauchy derivative estimates, `m`-fold integration by parts, identity principle in `w`, and `l`-fold `eulerThetaOp` shifts.
- **Transformations & witnesses**: unit-disk agreement, uniqueness, `₂F₁` specialization, Pfaff transformation, terminating polynomials, permutation symmetries, and witnesses.

**Main declarations**

- `Hypergeometric.cutPlane`, `cutPlane_def`, `mem_cutPlane_iff`, `mem_cutPlane_iff_not_real_ge_one`, `isOpen_cutPlane`, `starConvex_zero_cutPlane`, `isPreconnected_cutPlane`, `zero_mem_cutPlane`, `ball_subset_cutPlane`, `mem_cutPlane_of_norm_lt_one`, `div_sub_one_mem_cutPlane`, `div_sub_one_mem_cutPlane_iff`, `div_sub_one_mem_cutPlane_of_norm_lt_one`, `neg_four_mul_div_one_sub_sq_mem_cutPlane`, `one_sub_cexp_mul_div_sub_one_mem_cutPlane`.
- `Hypergeometric.generalizedSlit`, `generalizedSlit_zero`, `analyticOnNhd_generalizedSlit`, `generalizedSlit_eq_generalized`, `eqOn_generalizedSlit_of_analyticOnNhd`, `generalizedSlit_two_one_eq_ordinaryHypergeometric`, `generalizedSlit_pfaff`, `generalizedSlit_terminating`, `generalizedSlit_comp_perm_upper`, `generalizedSlit_comp_perm_lower`, `generalizedSlit_one_two_two_neg_three`, `one_notMem_cutPlane`, `neg_one_mem_cutPlane`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas establishing analytic continuation of generalized hypergeometric functions on the slit complex plane. (26 declarations; Becken & Schmelcher 2000; Wright 1940)

**Sources**: [Becken & Schmelcher 2000](https://doi.org/10.1016/s0377-0427(00)00267-3), *The analytic continuation of the Gaussian hypergeometric function 2F1(a,b;c;z) for arbitrary parameters*; [Wright 1940](https://doi.org/10.1112/plms/s2-46.1.389), *The Asymptotic Expansion of the Generalized Hypergeometric Function*; [Dwork 1990](https://doi.org/10.1093/oso/9780198535676.001.0001), *Generalized Hypergeometric Functions*; [Beals & Wong 2010](https://doi.org/10.1017/cbo9780511762543), *Special Functions*


### Integer-Indexed Pochhammer Symbols and Srivastava–Daoust Hypergeometric Series

`PaperLib.Analysis.SpecialFunctions.Hypergeometric.SrivastavaDaoust` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SpecialFunctions/Hypergeometric/SrivastavaDaoust.lean) · 26 public theorems · 8 definitions · 684 lines

Flags: 3 formalization caveats

This module develops integer-indexed Pochhammer symbols over arbitrary fields, Gamma-ratio generalized Pochhammer symbols over `ℝ` and `ℂ`, and the Srivastava–Daoust generalized Lauricella multivariate hypergeometric functions:

1. **Integer-indexed Pochhammer symbol (`Hypergeometric.intPochhammer`)**: extension of the rising factorial $(a)_k$ to $k \in \mathbb{Z}$ over any field `K` via $(a)_n = \prod_{j=0}^{n-1}(a+j)$ for $n \in \mathbb{N}$ and $(a)_{-m} = (-1)^m / (1 - a)_m$ for $m \in \mathbb{N}$, together with the shift-reflection identity $(a)_{-m+p} (1 - a)_m = (-1)^m (a - m)_p$.
2. **Gamma-ratio Pochhammer symbols (`Hypergeometric.realPochhammer`, `Hypergeometric.complexPochhammer`)**: real and complex generalized Pochhammer symbols $(a)_x = \Gamma(a + x) / \Gamma(a)$, bridging to `ascPochhammer` at natural numbers and to `intPochhammer` at integers away from the poles of $\Gamma$, with explicit specialization at $a = -1/2$ and $k = -m + p$.
3. **Srivastava–Daoust generalized Lauricella hypergeometric functions (`Hypergeometric.srivastavaDaoustCoeff`, `Hypergeometric.srivastavaDaoust`, `Hypergeometric.srivastavaDaoustComplexCoeff`, `Hypergeometric.srivastavaDaoustComplex`)**: multi-index Gamma-ratio coefficients and multivariate power series over `ℝ` and `ℂ`, origin normalization, specialization of the bivariate unit-weight case to Kampé de Fériet's `Hypergeometric.kampeDeFerietCoeff`, and iterated triple-series expansion for $n = 3$.

**Main declarations**

- `Hypergeometric.intPochhammer`, `Hypergeometric.intPochhammer_def`, `Hypergeometric.intPochhammer_zero`, `Hypergeometric.intPochhammer_natCast`, `Hypergeometric.intPochhammer_neg_natCast`, `Hypergeometric.intPochhammer_neg_natCast_add_natCast`.
- `Hypergeometric.realPochhammer`, `Hypergeometric.realPochhammer_def`, `Hypergeometric.realPochhammer_zero`, `Hypergeometric.realPochhammer_natCast`, `Hypergeometric.realPochhammer_intCast`, `Hypergeometric.realPochhammer_neg_half_intCast`, `Hypergeometric.realPochhammer_neg_half_intCast_ne_zero`.
- `Hypergeometric.complexPochhammer`, `Hypergeometric.complexPochhammer_def`, `Hypergeometric.complexPochhammer_zero`, `Hypergeometric.complexPochhammer_natCast`.
- `Hypergeometric.srivastavaDaoustCoeff`, `Hypergeometric.srivastavaDaoustCoeff_def`, `Hypergeometric.srivastavaDaoustCoeff_zero`, `Hypergeometric.srivastavaDaoust`, `Hypergeometric.srivastavaDaoust_def`, `Hypergeometric.srivastavaDaoust_zero`.
- `Hypergeometric.srivastavaDaoustComplexCoeff`, `Hypergeometric.srivastavaDaoustComplexCoeff_def`, `Hypergeometric.srivastavaDaoustComplexCoeff_zero`, `Hypergeometric.srivastavaDaoustComplex`, `Hypergeometric.srivastavaDaoustComplex_def`, `Hypergeometric.srivastavaDaoustComplex_zero`.
- `Hypergeometric.srivastavaDaoustCoeff_two_eq_kampeDeFerietCoeff`, `Hypergeometric.srivastavaDaoustComplexCoeff_two_eq_kampeDeFerietCoeff`, `Hypergeometric.srivastavaDaoust_triple_eq_tsum`, `Hypergeometric.srivastavaDaoustComplex_triple_eq_tsum`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas establishing integer-indexed Pochhammer symbols and Srivastava-Daoust multivariable hypergeometric series. (26 declarations; Srivastava & Daoust 1972; Buschman & Srivastava 1982; Opps, Saad & Srivastava 2004)

**Sources**: [Srivastava & Daoust 1972](https://doi.org/10.1002/mana.19720530114), *A Note on the Convergence of Kampé de Fériet's Double Hypergeometric Series*; [Buschman & Srivastava 1982](https://doi.org/10.1017/s0305004100059478), *Series identities and reducibility of Kampé de Fériet functions*; [Opps, Saad & Srivastava 2004](https://doi.org/10.1016/j.jmaa.2004.07.052), *Some reduction and transformation formulas for the Appell hypergeometric function F2*; [Mathai & Saxena 1973](https://doi.org/10.1007/bfb0060468), *Generalized Hypergeometric Functions with Applications in Statistics and Physical Sciences*; [Mathai, Saxena & Haubold 2009](https://doi.org/10.1007/978-1-4419-0916-9), *The H-Function*


### Gauss's Summation Theorem at `z = 1`

`PaperLib.Analysis.SpecialFunctions.Hypergeometric.Summation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SpecialFunctions/Hypergeometric/Summation.lean) · 4 public theorems · 0 definitions · 344 lines

This module proves Gauss's summation theorem for the ordinary hypergeometric series `₂F₁(a, b; c; 1)` under the sharp convergence condition `0 < c - a - b` and non-pole condition `c + n ≠ 0` (`∀ n : ℕ`):

- asymptotic coefficient decay `d_n(a, b, c) ~ (Γ(c) / (Γ(a) * Γ(b))) * n ^ (a + b - c - 1)` via `TauCeti`'s Euler–Gamma ratio asymptotic, yielding absolute summability;
- telescoping contiguous shift `F(a, b, c) = (c - a)(c - b) / (c(c - a - b)) * F(a, b, c + 1)`;
- passage to the limit as `c + k → ∞` via dominated convergence on `ℕ`, establishing `∑' n, ordinaryHypergeometricCoefficient a b c n = Γ(c) * Γ(c - a - b) / (Γ(c - a) * Γ(c - b))`.

**Main declarations**

- `Real.summable_ordinaryHypergeometricCoefficient`: absolute summability at `z = 1` when `c + n ≠ 0` (`∀ n : ℕ`) and `0 < c - a - b`.
- `Real.hasSum_ordinaryHypergeometricCoefficient`: Gauss's summation theorem at `z = 1` in `HasSum` form.
- `Real.tsum_ordinaryHypergeometricCoefficient`: Gauss's summation formula in `tsum` form.
- `Real.hasSum_ordinaryHypergeometricCoefficient_of_pos`: positive-parameter specialization (`0 < a < c`, `0 < c - a - b`).

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas establishing Gauss summation theorem at unit argument. (4 declarations; Gessel & Stanton 1985; Anderson, Barnard, Richards et al. 1995)

**Sources**: [Gessel & Stanton 1985](https://doi.org/10.1016/0097-3165(85)90026-3), *Short Proofs of Saalschütz's and Dixon's theorems*; [Anderson, Barnard, Richards et al. 1995](https://doi.org/10.1090/s0002-9947-1995-1264800-3), *Inequalities for zero-balanced hypergeometric functions*; [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*; [Whittaker & Watson 1996](https://doi.org/10.1017/9781009004091), *A Course of Modern Analysis*


### Symmetric Half-Integer Gauss Hypergeometric Functions `${}_2F_1(1/2 - m, 1/2 + m; 1; z)`

`PaperLib.Analysis.SpecialFunctions.Hypergeometric.SymmetricGauss` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SpecialFunctions/Hypergeometric/SymmetricGauss.lean) · 31 public theorems · 5 definitions · 1,024 lines

Flags: 2 formalization caveats

This module develops the coefficient combinatorics, boundary convergence sharpness, Gevrey-1 factorial series asymptotics, global slit-plane analytic continuation, differential equation, and sectorial ray growth bounds for the symmetric half-integer family `${}_2F_1(1/2 - m, 1/2 + m; 1; z)` (`m : ℤ`) under standard Lean axioms. The logarithmic branch-point expansion at `z = 1` lives in `PaperLib.Analysis.SpecialFunctions.Hypergeometric.SymmetricGaussLog`.

**Main declarations**

- `Hypergeometric.binom_neg_half_mul_binom_eq_coeff`: generalized binomial product identity `Ring.choose (-1 / 2) k * Ring.choose (m + k - 1 / 2) (2 * k) * 4 ^ k = ordinaryHypergeometricCoefficient (1 / 2 - m) (1 / 2 + m) 1 k`.
- `Hypergeometric.hasSum_binom_mul_binom_eq_ordinaryHypergeometric`: power-series evaluation on `‖z‖ < 4` as `ordinaryHypergeometric (1 / 2 - m) (1 / 2 + m) 1 (z / 4)`.
- `Hypergeometric.not_summable_binom_mul_binom_four`, `Hypergeometric.not_summable_binom_mul_binom_of_four_le_norm`, `Hypergeometric.not_summable_factorial_mul_binom_mul_binom`, and `Hypergeometric.isGevreySeries_one_factorial_mul_binom_mul_binom`: convergence sharpness and Gevrey-1 growth.
- `Hypergeometric.symmGaussSlit`, `Hypergeometric.analyticOnNhd_symmGaussSlit`, `Hypergeometric.symmGaussSlit_eq_ordinaryHypergeometric`, `Hypergeometric.symmGaussSlit_ode`, and `Hypergeometric.exists_norm_symmGaussSlit_ray_le`: global slit-plane analytic continuation, Gauss ODE, and polynomial ray bounds.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas establishing symmetric half-integer Gauss hypergeometric functions. (31 declarations; Vidūnas 2009; Froehlich 1994)

**Sources**: [Vidūnas 2009](https://doi.org/10.1619/fesi.52.139), *Algebraic Transformations of Gauss Hypergeometric Functions*; [Froehlich 1994](https://doi.org/10.1080/10652469408819056), *Parameter derivatives of the jacoby polynomials and the gaussian hypergeometric function*; [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*; [Beals & Wong 2010](https://doi.org/10.1017/cbo9780511762543), *Special Functions*


### Logarithmic Singularity of Symmetric Half-Integer Gauss Hypergeometric Functions

`PaperLib.Analysis.SpecialFunctions.Hypergeometric.SymmetricGaussLog` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SpecialFunctions/Hypergeometric/SymmetricGaussLog.lean) · 2 public theorems · 5 definitions · 742 lines

This module establishes the DLMF 15.8.8 logarithmic branch-point expansion at `z = 1` for the slit-plane continuation `Hypergeometric.symmGaussSlit` of `${}_2F_1(1/2 - m, 1/2 + m; 1; z)` (`m : ℤ`) under standard Lean axioms, building on `PaperLib.Analysis.SpecialFunctions.Hypergeometric.SymmetricGauss`.

**Main declarations**

- `Hypergeometric.exists_analyticAt_symmGaussSlit_one_sub`: for every `m : ℤ`, there exists `fReg : ℂ → ℂ` analytic on `Metric.ball 0 1` such that on `Metric.ball 0 1 ∩ Complex.slitPlane`, `symmGaussSlit m (1 - w) = ((-1) ^ (m + 1) / π) * log w * ordinaryHypergeometric (1/2 - m) (1/2 + m) 1 w + fReg w`.
- `Hypergeometric.symmGaussLog_witness`: concrete `m = 0` check of the logarithmic decomposition at `w = 1/2`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas establishing logarithmic singularity of symmetric half-integer Gauss hypergeometric functions. (2 declarations; Anderson, Barnard, Richards et al. 1995; Simić & Vuorinen 2012)

**Sources**: [Anderson, Barnard, Richards et al. 1995](https://doi.org/10.1090/s0002-9947-1995-1264800-3), *Inequalities for zero-balanced hypergeometric functions*; [Simić & Vuorinen 2012](https://doi.org/10.1155/2012/932061), *Landen Inequalities for Zero-Balanced Hypergeometric Functions*; [Temme 1996](https://doi.org/10.1002/9781118032572), *Special Functions*; [Beals & Wong 2010](https://doi.org/10.1017/cbo9780511762543), *Special Functions*


### Binomial-Power Tail Integrals, Laplace Transform Derivatives, and Alternating Laplace Comparison

`PaperLib.Analysis.SpecialFunctions.Hypergeometric.TailIntegral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SpecialFunctions/Hypergeometric/TailIntegral.lean) · 11 public theorems · 0 definitions · 682 lines

This module establishes three analytic and measure-theoretic tools used in tail asymptotics and Laplace-transform comparison arguments:

1. **Binomial-power tail integrals and Gauss hypergeometric evaluations (`Real`)**:
- Sharp integrability threshold on `(A, ∞)` (`Real.integrableOn_one_div_one_add_rpow_Ioi` for `2 < α` and `0 < A`, paired with the critical divergence result `Real.not_integrableOn_one_div_one_add_Ioi` at `α = 2`).
- Exact closed-form evaluation via Pfaff's Euler integral representation (`Real.integral_Ioi_one_div_one_add_rpow_eq_pfaff`) for `2 < α`, `0 < A`, and direct Euler evaluation (`Real.integral_Ioi_one_div_one_add_rpow_eq_ordinaryHypergeometric`) for `2 < α`, `1 < A`, together with explicit specializations at `α = 4`.
2. **Higher-order derivatives of Laplace transforms (`MeasureTheory`)**:
- Moment-exponential integrability (`MeasureTheory.integrable_pow_mul_exp_neg_mul`), differentiation under the integral sign (`MeasureTheory.hasDerivAt_integral_pow_mul_exp_neg_mul`), and the `k`-th iterated derivative formula (`MeasureTheory.iteratedDeriv_integral_exp_neg_mul`) on `(0, ∞)` for nonnegative `P`-a.e. measurable functions on a finite measure space.
3. **Alternating-binomial Laplace comparison (`MeasureTheory`)**:
- Monotonicity of the alternating binomial sum `∑ l ∈ Icc 1 m, C(m, l) (-1)^{l+1} E[e^{-l Y}]` under `P`-a.e. domination `0 ≤ Y₁ ≤ Y₂` (`MeasureTheory.sum_choose_alternating_integral_exp_le`).

**Main declarations**

- `Real.integrableOn_one_div_one_add_rpow_Ioi`, `Real.not_integrableOn_one_div_one_add_Ioi`, `Real.integral_Ioi_one_div_one_add_rpow_eq_pfaff`, `Real.integral_Ioi_one_div_one_add_rpow_eq_ordinaryHypergeometric`.
- `MeasureTheory.integrable_pow_mul_exp_neg_mul`, `MeasureTheory.hasDerivAt_integral_pow_mul_exp_neg_mul`, `MeasureTheory.iteratedDeriv_integral_exp_neg_mul`.
- `MeasureTheory.sum_choose_alternating_integral_exp_le`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas establishing binomial-power tail integrals and alternating Laplace transform derivatives. (11 declarations; Chaudhry, Qadir, Srivastava & Paris 2003; Carlson 1965)

**Sources**: [Chaudhry, Qadir, Srivastava & Paris 2003](https://doi.org/10.1016/j.amc.2003.09.017), *Extended hypergeometric and confluent hypergeometric functions*; [Carlson 1965](https://doi.org/10.1090/s0002-9939-1965-0179389-6), *A hypergeometric mean value*; [Temme 1996](https://doi.org/10.1002/9781118032572), *Special Functions*; [Brychkov 2008](https://doi.org/10.1201/9781584889571), *Handbook of Special Functions*


### Terminating Hypergeometric Series and Leibniz–Hypergeometric Identities

`PaperLib.Analysis.SpecialFunctions.Hypergeometric.Terminating` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SpecialFunctions/Hypergeometric/Terminating.lean) · 31 public theorems · 0 definitions · 575 lines

This module develops a reusable API for terminating generalized hypergeometric polynomials, rising/falling Pochhammer and complex Gamma ratio identities, and Leibniz-rule iterated derivatives at the origin that evaluate directly to terminating `₂F₁` and `₁F₁` polynomials:

1. **Terminating finite-sum evaluations**:
- `Hypergeometric.ordinaryHypergeometric_neg_nat` and `Hypergeometric.ordinaryHypergeometric_neg_nat_second`: unconditional finite-sum formulas for `₂F₁(-n, b; c; z)` and `₂F₁(a, -n; c; z)` in any topological algebra over a field.
- `Hypergeometric.confluentHypergeometric_neg_nat`: unconditional finite-sum formula for `₁F₁(-n; c; z)`.
- `Hypergeometric.generalized_eq_terminatingGeneralized_of_neg_nat`, `Hypergeometric.ordinaryHypergeometric_neg_nat_eq_terminatingGeneralized`, `Hypergeometric.confluentHypergeometric_neg_nat_eq_terminatingGeneralized`, `Hypergeometric.generalized_one_one_eq_confluentHypergeometric`, and explicit coefficient and series expansions for `₃F₂`, `₂F₂`, and `₁F₂`.
2. **Pochhammer and complex Gamma ratio identities**:
- `Hypergeometric.ascPochhammer_eval_neg_nat`, `Hypergeometric.ascPochhammer_eval_neg_nat_eq_descFactorial`, `Hypergeometric.ascPochhammer_eval_neg_nat_of_le`, `Hypergeometric.ascPochhammer_eval_neg_nat_of_lt`, and `Hypergeometric.descPochhammer_eval_eq_neg_one_pow_ascPochhammer`.
- `Hypergeometric.Gamma_add_nat_eq_ascPochhammer_mul_Gamma`, `Hypergeometric.Gamma_add_nat_div_Gamma`, `Hypergeometric.Gamma_add_one_eq_descPochhammer_mul_Gamma`, and `Hypergeometric.Gamma_add_one_div_Gamma_sub_add_one`.
3. **Iterated derivatives at zero and Leibniz–hypergeometric master identities**:
- `Hypergeometric.iteratedDeriv_one_add_mul_cpow`, `Hypergeometric.iteratedDeriv_one_add_mul_cpow_at_zero`, `Hypergeometric.iteratedDeriv_exp_mul_at_zero`, `Hypergeometric.iteratedDeriv_pow_mul_at_zero`, and `Hypergeometric.iteratedDeriv_pow_mul_at_zero_of_lt`.
- `Hypergeometric.iteratedDeriv_one_add_cpow_mul_one_add_mul_cpow_at_zero` and `Hypergeometric.iteratedDeriv_one_add_cpow_mul_exp_at_zero`.
4. **Concrete witnesses**: `Hypergeometric.ordinaryHypergeometric_neg_two_witness` and `Hypergeometric.iteratedDeriv_mul_cpow_cpow_witness`.

**Public declarations** (extracted from source; the module docstring lists none)

`ordinaryHypergeometric_neg_nat`, `ordinaryHypergeometric_neg_nat_second`, `confluentHypergeometric_neg_nat`, `generalized_eq_terminatingGeneralized_of_neg_nat`, `generalized_one_one_eq_confluentHypergeometric`, `ordinaryHypergeometric_neg_nat_eq_terminatingGeneralized`, `confluentHypergeometric_neg_nat_eq_terminatingGeneralized`, `generalizedCoeff_three_two_apply`, `generalized_three_two_apply`, `generalizedCoeff_two_two_apply`, `generalized_two_two_apply`, `generalizedCoeff_one_two_apply`, `generalized_one_two_apply`, `ascPochhammer_eval_neg_nat`, `ascPochhammer_eval_neg_nat_eq_descFactorial`, `ascPochhammer_eval_neg_nat_of_le`, `ascPochhammer_eval_neg_nat_of_lt`, `descPochhammer_eval_eq_neg_one_pow_ascPochhammer`, `Gamma_add_nat_eq_ascPochhammer_mul_Gamma`, `Gamma_add_nat_div_Gamma`, `Gamma_add_one_eq_descPochhammer_mul_Gamma`, `Gamma_add_one_div_Gamma_sub_add_one`, `iteratedDeriv_one_add_mul_cpow`, `iteratedDeriv_one_add_mul_cpow_at_zero`, `iteratedDeriv_exp_mul_at_zero`, `iteratedDeriv_pow_mul_at_zero`, `iteratedDeriv_pow_mul_at_zero_of_lt`, `iteratedDeriv_one_add_cpow_mul_one_add_mul_cpow_at_zero`, `iteratedDeriv_one_add_cpow_mul_exp_at_zero`, `ordinaryHypergeometric_neg_two_witness`, `iteratedDeriv_mul_cpow_cpow_witness`

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas establishing terminating hypergeometric series and Leibniz differentiation identities. (31 declarations; Miller & Srivastava 2010; Whipple 1927)

**Sources**: [Miller & Srivastava 2010](https://doi.org/10.1080/10652460903497259), *Karlsson–Minton summation theorems for the generalized hypergeometric series of unit argument*; [Whipple 1927](https://doi.org/10.1112/plms/s2-26.1.257), *Some Transformations of Generalized Hypergeometric Series*; [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*; [Gasper & Rahman 2004](https://doi.org/10.1017/cbo9780511526251), *Basic Hypergeometric Series*


### Kummer–Thomae and Thomae Transformations for Unit-Argument Regularized `₃F₂(1)`

`PaperLib.Analysis.SpecialFunctions.Hypergeometric.Thomae` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SpecialFunctions/Hypergeometric/Thomae.lean) · 11 public theorems · 2 definitions · 1,057 lines

This module develops the analytic convergence, affine-parameter holomorphy, and classical Kummer–Thomae and Thomae transformations for the regularized generalized hypergeometric function `Complex.regularizedHGFun {a₁, a₂, a₃} {b₁, b₂} 1` (`₃F̃₂(a₁, a₂, a₃; b₁, b₂; 1)`) at unit argument:

1. **Absolute convergence, series representation, and `Hypergeometric.generalized` bridge**:
- locally uniform Stirling power-law decay of `regularizedHGFunCoeff {a₁, a₂, a₃} {b₁, b₂} n` and absolute summability `Complex.summable_norm_regularizedHGFunCoeff_three_two` on the open parametric excess half-space `0 < (b₁ + b₂ - a₁ - a₂ - a₃).re`;
- unconditional series identity `Complex.regularizedHGFun_three_two_one_eq_tsum`, convergent `HasSum` evaluation `Complex.hasSum_regularizedHGFun_three_two_one`, and normalization bridge `Complex.gamma_mul_regularizedHGFun_three_two_one_eq_generalized`.
2. **Holomorphy in affine parameter families**:
- locally uniform convergence on compact subsets and complex analyticity `Complex.analyticOnNhd_regularizedHGFun_three_two_one_of_affine` whenever the parametric excess has positive real part on an open domain `U ⊆ ℂ`.
3. **Kummer–Thomae first transformation and Thomae's second transformation**:
- Kummer–Thomae first transformation `Complex.regularizedHGFun_three_two_one_kummer_thomae` under `0 < (d + e - a - b - c).re` and `0 < (d - c).re`, proved via Euler's `₂F₁` transformation integrated against a Beta kernel on real open intervals and extended by five-variable identity-theorem analytic continuation;
- Thomae's second transformation `Complex.regularizedHGFun_three_two_one_thomae` under `0 < (d + e - a - b - c).re` and `0 < a.re`, deduced by iterating Kummer–Thomae on an open sub-half-plane in `d` and continuing analytically across `0 < (d + e - a - b - c).re`.
4. **Concrete evaluations and boundary sharpness**:
- terminating evaluation at `a = 0` (`Complex.regularizedHGFun_three_two_one_zero_left`), Gauss cancellation `c = e` (`Complex.regularizedHGFun_three_two_one_gauss`), and divergence at zero parametric excess (`Complex.not_summable_regularizedHGFunCoeff_one_one_one_one_two`).

**Main declarations**

- `Complex.regularizedHGFun_three_two_one_eq_tsum`, `Complex.summable_norm_regularizedHGFunCoeff_three_two`, `Complex.summable_regularizedHGFunCoeff_three_two`, `Complex.hasSum_regularizedHGFun_three_two_one`, `Complex.gamma_mul_regularizedHGFun_three_two_one_eq_generalized`.
- `Complex.analyticOnNhd_regularizedHGFun_three_two_one_of_affine`.
- `Complex.regularizedHGFun_three_two_one_kummer_thomae`, `Complex.regularizedHGFun_three_two_one_thomae`.
- `Complex.regularizedHGFun_three_two_one_zero_left`, `Complex.regularizedHGFun_three_two_one_gauss`, `Complex.not_summable_regularizedHGFunCoeff_one_one_one_one_two`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas establishing Kummer-Thomae and Thomae symmetry transformations for unit-argument hypergeometric series. (11 declarations; Whipple 1927; Bailey 1929; Lewanowicz 1997)

**Sources**: [Whipple 1927](https://doi.org/10.1112/plms/s2-26.1.257), *Some Transformations of Generalized Hypergeometric Series*; [Bailey 1929](https://doi.org/10.1112/plms/s2-29.1.495), *Transformations of Generalized Hypergeometric Series*; [Lewanowicz 1997](https://doi.org/10.1016/s0377-0427(97)00170-2), *Generalized Watson's summation formula for 3F2(1)*; [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*; [Gasper & Rahman 2004](https://doi.org/10.1017/cbo9780511526251), *Basic Hypergeometric Series*


### Thomae's Terminating `₃F₂(1)` Transformation, Confluent Overlaps, and Integer Racah Sum

`PaperLib.Analysis.SpecialFunctions.Hypergeometric.ThomaeClebschGordan` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SpecialFunctions/Hypergeometric/ThomaeClebschGordan.lean) · 18 public theorems · 4 definitions · 1,026 lines

Flags: 1 formalization caveat

This module develops Thomae's terminating `₃F₂(1)` transformation over arbitrary characteristic-zero fields, terminating Kummer confluent polynomials `P_{m, b}(X) = ₁F₁(-m; b; X)` together with their bridges to `Complex.kummerM` and `Polynomial.genLaguerre` and their Laplace / double-confluent `₃F₂(1)` overlap integrals on `(0, ∞)`, and the integer-extended Racah sum together with its Pascal recurrence, WZ coupled-spin three-term recurrence, and terminating `₃F₂(1)` evaluation:

1. **Thomae's terminating `₃F₂(1)` transformation** (`terminatingGeneralized_thomae_one`, `generalized_thomae_one`) and **terminating Kummer polynomials** (`terminatingKummerPoly`, `eval_terminatingKummerPoly`, `kummerM_neg_natCast_eq_eval_terminatingKummerPoly`, `genLaguerre_eq_smul_terminatingKummerPoly`).
2. **Laplace and double-confluent `₃F₂(1)` overlap integrals** (`integral_rpow_exp_mul_terminatingKummerPoly`, `integral_rpow_exp_mul_terminatingKummerPoly_self`, `integral_rpow_exp_mul_terminatingKummerPoly_mul`).
3. **Integer-extended Racah sum** (`invFactInt`, `racahSum`, `racahSum_symm_BC_DE`, `racahSum_eq_zero_of_invalid`, `racahSum_pascal`, `racahSum_cStep_threeTerm`, `racahSum_eq_terminatingGeneralized`, `racahSum_witness`).

**Main declarations**

- `Hypergeometric.terminatingGeneralized_thomae_one`, `Hypergeometric.generalized_thomae_one`.
- `Hypergeometric.terminatingKummerPoly`, `Hypergeometric.eval_terminatingKummerPoly`, `Hypergeometric.kummerM_neg_natCast_eq_eval_terminatingKummerPoly`, `Hypergeometric.genLaguerre_eq_smul_terminatingKummerPoly`.
- `Hypergeometric.integral_rpow_exp_mul_terminatingKummerPoly`, `Hypergeometric.integral_rpow_exp_mul_terminatingKummerPoly_self`, `Hypergeometric.integral_rpow_exp_mul_terminatingKummerPoly_mul`.
- `Hypergeometric.invFactInt`, `Hypergeometric.racahSum`, `Hypergeometric.racahSum_symm_BC_DE`, `Hypergeometric.racahSum_eq_zero_of_invalid`, `Hypergeometric.racahSum_pascal`, `Hypergeometric.racahSum_cStep_threeTerm`, `Hypergeometric.racahSum_eq_terminatingGeneralized`, `Hypergeometric.racahSum_witness`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas establishing terminating Thomae transformations, confluent overlaps, and integer Racah sums. (18 declarations; Biedenharn, Blatt & Rose 1952; Whipple 1927; Smirnov, Suslov & Shirokov 1984)

**Sources**: [Biedenharn, Blatt & Rose 1952](https://doi.org/10.1103/revmodphys.24.249), *Some Properties of the Racah and Associated Coefficients*; [Whipple 1927](https://doi.org/10.1112/plms/s2-26.1.257), *Some Transformations of Generalized Hypergeometric Series*; [Smirnov, Suslov & Shirokov 1984](https://doi.org/10.1088/0305-4470/17/11/013), *Clebsch-Gordan coefficients and Racah coefficients for the SU(2) and SU(1,1) groups as the discrete analogues of the Poschl-Teller potential wavefunctions*; [Biedenharn, Louck & Carruthers 1984](https://doi.org/10.1017/cbo9780511759888), *Angular Momentum in Quantum Physics*; [Nikiforov & Uvarov 1988](https://doi.org/10.1007/978-1-4757-1595-8), *Special Functions of Mathematical Physics*


### Generalized `${}_{m+1}F_m` Convergence, Prudnikov's `${}_3F_2(1)` Formula, and Dixon's Theorem

`PaperLib.Analysis.SpecialFunctions.Hypergeometric.ThreeFTwo` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SpecialFunctions/Hypergeometric/ThreeFTwo.lean) · 23 public theorems · 3 definitions · 1,468 lines

This module develops unit-disk and closed-disk absolute convergence and boundary continuity for `${}_{m+1}F_m`, Prudnikov's `${}_3F_2(a, b, 1; c, 2 + a + b - c; 1)` summation formula (7.4.4.28), Dixon's `${}_3F_2(a, b, c; 1 + a - b, 1 + a - c; 1)` summation theorem (regularized and quotient forms), and the complex Gamma half-argument duplication and logarithmic-zeta power series.

**Main declarations**

- `Hypergeometric.summable_norm_generalizedCoeff_of_norm_lt_one`, `Hypergeometric.summable_generalizedCoeff_succ_of_norm_lt_one`, `Hypergeometric.hasSum_generalizedCoeff_of_norm_lt_one`, `Hypergeometric.summable_norm_generalizedCoeff_of_re_pos`, `Hypergeometric.summable_generalizedCoeff_of_re_pos`, `Hypergeometric.hasSum_generalizedCoeff_of_re_pos`, `Hypergeometric.continuousOn_generalized_closedUnitBall`, `Hypergeometric.tendsto_generalized_closedUnitBall_one`, `Hypergeometric.tendsto_generalized_one_left`.
- `Hypergeometric.threeFTwo_prudnikov_regularized`, `Hypergeometric.threeFTwo_prudnikov`, `Hypergeometric.sum_choose_mul_ascPochhammer_div_eq`, `Complex.summable_norm_dixonRegularized`, `Complex.hasSum_dixonRegularized`, `Complex.tsum_dixonRegularized`, `Hypergeometric.threeFTwo_dixon`, `Complex.Gamma_one_sub_div_two_eq`, `Complex.Gamma_one_sub_div_two_eq_exp_tsum_riemannZeta`.
- `Hypergeometric.threeFTwo_prudnikov_one_one_five_halves`, `Hypergeometric.threeFTwo_dixon_one_half_half`, `Hypergeometric.threeFTwo_one_half_one_half_one_three_halves`, `Hypergeometric.threeFTwo_prudnikov_rhs_ne_at_one_half`, `Hypergeometric.threeFTwo_prudnikov_rhs_ne_at_zero_zero_one`, `Hypergeometric.not_summable_dixon_two_one_one`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas establishing generalized unit-argument hypergeometric convergence, Watson-Prudnikov reduction, and Dixon summation. (23 declarations; Gessel & Stanton 1985; Lewanowicz 1997)

**Sources**: [Gessel & Stanton 1985](https://doi.org/10.1016/0097-3165(85)90026-3), *Short Proofs of Saalschütz's and Dixon's theorems*; [Lewanowicz 1997](https://doi.org/10.1016/s0377-0427(97)00170-2), *Generalized Watson's summation formula for 3F2(1)*; [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*; [Brychkov 2008](https://doi.org/10.1201/9781584889571), *Handbook of Special Functions*


### Hypergeometric Transformations, Analytic ODE Uniqueness, and Contiguous Relations

`PaperLib.Analysis.SpecialFunctions.Hypergeometric.Transform` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SpecialFunctions/Hypergeometric/Transform.lean) · 26 public theorems · 1 definitions · 1,227 lines

This module establishes analytic and algebraic transformation laws, local ODE uniqueness, and contiguous relations for Gauss's ordinary hypergeometric function `₂F₁(a, b; c; z)`:

1. **Unit-value bridge and Euler integral variants**:
- algebraic `tsum` formula `Hypergeometric.ordinaryHypergeometric_one_eq_tsum` at `1`;
- complex interval-integral form `Complex.ordinaryHypergeometric_eq_euler_intervalIntegral`;
- swapped-parameter real Euler integral `Real.ordinaryHypergeometric_eq_euler_integral_right`.
2. **Complex open rectangles, tube lemma, and analytic ODE uniqueness at `0`**:
- open rectangle domain `Complex.complexRect` with openness, convexity, and preconnectedness;
- tube lemma `Complex.exists_complexRect_subset_of_isOpen` and norm-bound specialization `Complex.exists_complexRect_norm_lt_one`;
- regular-singular analytic ODE uniqueness `Complex.eq_zero_of_analytic_ode_zero` under the non-resonance condition `∀ n : ℕ, n * deriv P 0 + Q 0 ≠ 0`.
3. **Euler and Pfaff transformations**:
- complex Euler transformation `Complex.ordinaryHypergeometric_euler_ball` on `‖z‖ < 1`;
- complex and real Pfaff transformations `Complex.ordinaryHypergeometric_pfaff_ball` and `Real.ordinaryHypergeometric_pfaff_Ioo`.
4. **Quadratic and cubic transformations**:
- Gauss/Kummer quadratic transformation `Complex.ordinaryHypergeometric_quad_two_mul` on `‖z‖ < 1` and `Real.ordinaryHypergeometric_quad_two_mul` on `|x| < 1`;
- quadratic transformations `Complex.ordinaryHypergeometric_quad_half_add`, `Real.ordinaryHypergeometric_quad_half_add`, `Complex.ordinaryHypergeometric_quad_four_mul`, and `Real.ordinaryHypergeometric_quad_four_mul`;
- Goursat's cubic transformation `Complex.ordinaryHypergeometric_cubic_four_add_five` and `Real.ordinaryHypergeometric_cubic_four_add_five`.
5. **Gauss contiguous relation for `(c - 1, c, c + 1)` and concrete witnesses**:
- `Hypergeometric.ordinaryHypergeometric_contiguous_lower` over `[RCLike 𝕂]`;
- concrete witnesses `Real.ordinaryHypergeometric_pfaff_Ioo_witness`, `Hypergeometric.ordinaryHypergeometric_contiguous_lower_witness_real`, and `Hypergeometric.ordinaryHypergeometric_contiguous_lower_witness_complex`.

**Main declarations**

- `Hypergeometric.ordinaryHypergeometric_one_eq_tsum`, `Complex.ordinaryHypergeometric_eq_euler_intervalIntegral`, `Real.ordinaryHypergeometric_eq_euler_integral_right`.
- `Complex.complexRect`, `Complex.complexRect_def`, `Complex.mem_complexRect_iff`, `Complex.isOpen_complexRect`, `Complex.convex_complexRect`, `Complex.isPreconnected_complexRect`, `Complex.exists_complexRect_subset_of_isOpen`, `Complex.exists_complexRect_norm_lt_one`, `Complex.eq_zero_of_analytic_ode_zero`.
- `Complex.ordinaryHypergeometric_euler_ball`, `Complex.ordinaryHypergeometric_pfaff_ball`, `Real.ordinaryHypergeometric_pfaff_Ioo`.
- `Complex.ordinaryHypergeometric_quad_two_mul`, `Real.ordinaryHypergeometric_quad_two_mul`, `Complex.ordinaryHypergeometric_quad_half_add`, `Real.ordinaryHypergeometric_quad_half_add`, `Complex.ordinaryHypergeometric_quad_four_mul`, `Real.ordinaryHypergeometric_quad_four_mul`, `Complex.ordinaryHypergeometric_cubic_four_add_five`, `Real.ordinaryHypergeometric_cubic_four_add_five`.
- `Hypergeometric.ordinaryHypergeometric_contiguous_lower`, `Real.ordinaryHypergeometric_pfaff_Ioo_witness`, `Hypergeometric.ordinaryHypergeometric_contiguous_lower_witness_real`, `Hypergeometric.ordinaryHypergeometric_contiguous_lower_witness_complex`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas establishing hypergeometric transformations, analytic ODE uniqueness, and contiguous relations. (26 declarations; Vidūnas 2003; Vidūnas 2009)

**Sources**: [Vidūnas 2003](https://doi.org/10.1016/s0377-0427(02)00643-x), *Contiguous relations of hypergeometric series*; [Vidūnas 2009](https://doi.org/10.1619/fesi.52.139), *Algebraic Transformations of Gauss Hypergeometric Functions*; [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*; [Dwork 1990](https://doi.org/10.1093/oso/9780198535676.001.0001), *Generalized Hypergeometric Functions*


### Tricomi's Confluent Hypergeometric Function and Laplace–Gegenbauer Integrals

`PaperLib.Analysis.SpecialFunctions.Hypergeometric.Tricomi` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SpecialFunctions/Hypergeometric/Tricomi.lean) · 8 public theorems · 1 definitions · 1,152 lines

Flags: 1 formalization caveat

This module develops Tricomi's confluent hypergeometric function of the second kind `Real.tricomiPsi a c u` ($\Psi(a, c; u)$) via its convergent Laplace-type integral representation for `0 < a` and `0 < u` (valid uniformly for all real parameters `c : ℝ`, including integer values `c = n ≥ 1`), establishes positivity and Kummer's parameter-reflection transformation $\Psi(a, c; u) = u^{1 - c} \Psi(a - c + 1, 2 - c; u)$, evaluates the closed-form error-function specialization $\Psi(1/2, 1/2; u)$, and proves the Laplace–cosine transform and Gegenbauer trigonometric integral used in resolvent and Green-kernel evaluations.

**Main declarations**

- `Real.tricomiPsi`, `Real.tricomiPsi_def`: Tricomi's confluent hypergeometric function $\Psi(a, c; u)$ defined by Euler–Tricomi's integral on `(0, ∞)`.
- `Real.integrableOn_tricomiPsi_integrand`, `Real.Gamma_mul_tricomiPsi_eq_integral`, `Real.tricomiPsi_pos`: integrability, integral identity, and strict positivity for `0 < a`, `0 < u`.
- `Real.tricomiPsi_kummer_transform`: Kummer's reflection identity $\Psi(a, c; u) = u^{1 - c} \Psi(a - c + 1, 2 - c; u)$ for `0 < a`, `0 < a - c + 1`, `0 < u`.
- `Real.tricomiPsi_one_half_self_eq_erfc`: closed-form witness $\Psi(1/2, 1/2; u) = \sqrt{\pi} e^u \mathrm{erfc}(\sqrt{u})$ for `0 < u`.
- `Real.integral_Ioi_rpow_mul_exp_neg_mul_cos`: Laplace–cosine integral $\int_0^\infty x^{\nu - 1} e^{-\alpha x} \cos(\theta x)\,dx = \Gamma(\nu) (\alpha^2 + \theta^2)^{-\nu/2} \cos(\nu \arctan(\theta / \alpha))$.
- `Real.integral_gegenbauer_cos`: Gegenbauer trigonometric integral $\int_0^\varepsilon (\cos \kappa - \cos \varepsilon)^{n/2 - 1} \cos(n \kappa / 2)\,d\kappa = \frac{\sqrt{\pi}\,\Gamma(n/2)}{2^{n/2}\Gamma((n+1)/2)} (\sin \varepsilon)^{n - 1}$.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas establishing Tricomi confluent hypergeometric function and Laplace-Gegenbauer integral identities. (8 declarations; Baricz & Ismail 2012; Olver 1991)

**Sources**: [Baricz & Ismail 2012](https://doi.org/10.1007/s00365-012-9171-1), *Turán Type Inequalities for Tricomi Confluent Hypergeometric Functions*; [Olver 1991](https://doi.org/10.1137/0522095), *Uniform, Exponentially Improved, Asymptotic Expansions for the Confluent Hypergeometric Function and Other Integral Transforms*; [Temme 1996](https://doi.org/10.1002/9781118032572), *Special Functions*; [Buchholz 1969](https://doi.org/10.1007/978-3-642-88396-5), *The Confluent Hypergeometric Function*


### Tricomi Confluent Hypergeometric Connection Formula and Small-Argument Asymptotics

`PaperLib.Analysis.SpecialFunctions.Hypergeometric.TricomiConnection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SpecialFunctions/Hypergeometric/TricomiConnection.lean) · 9 public theorems · 1 definitions · 1,273 lines

This module establishes the Tricomi–Kummer connection formula and small-argument asymptotic expansions for Tricomi's confluent hypergeometric function `Complex.kummerU`, building on the contiguous recurrences and first-parameter analyticity in `PaperLib.Analysis.SpecialFunctions.Hypergeometric.TricomiRecurrence`:

1. **Tricomi–Kummer connection formula**: for `0 < a.re`, non-integer real `b` (`∀ k : ℤ, b ≠ k`), and `0 < x`, `U(a, b, x) = (π / sin (π * b)) *` `(₁F̃₁(a; b; x) / Γ(a - b + 1) - x ^ (1 - b) * ₁F̃₁(a - b + 1; 2 - b; x) / Γ(a))` (`Complex.kummerU_eq_regularizedHGFun`), yielding the Kummer-function connection formulas `Complex.kummerU_connection_kummerM` and `Real.kummerU_connection_kummerM` for `0 < a`.
2. **Small-argument two-term asymptotics and boundary-layer pair limits**: `Complex.tendsto_kummerU_sub_connection_div`, `Real.tendsto_kummerU_sub_connection_nhdsGT`, `Real.tendsto_rpow_mul_kummerU_pair_nhdsGT`, `Real.tendsto_kummerU_pair_small_argument`, and exact half-integer closed-form witnesses (`Real.kummerU_three_halves_witness`, `Real.kummerU_half_three_halves_witness`).

**Main declarations**

- `Complex.kummerU_eq_regularizedHGFun`, `Complex.kummerU_connection_kummerM`, `Real.kummerU_connection_kummerM`.
- `Complex.tendsto_kummerU_sub_connection_div`, `Real.tendsto_kummerU_sub_connection_nhdsGT`, `Real.tendsto_rpow_mul_kummerU_pair_nhdsGT`, `Real.tendsto_kummerU_pair_small_argument`, `Real.kummerU_three_halves_witness`, `Real.kummerU_half_three_halves_witness`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas establishing Tricomi confluent hypergeometric connection formulas and small-argument asymptotics. (9 declarations; Olver 1991; Baricz & Ismail 2012)

**Sources**: [Olver 1991](https://doi.org/10.1137/0522095), *Uniform, Exponentially Improved, Asymptotic Expansions for the Confluent Hypergeometric Function and Other Integral Transforms*; [Baricz & Ismail 2012](https://doi.org/10.1007/s00365-012-9171-1), *Turán Type Inequalities for Tricomi Confluent Hypergeometric Functions*; [Buchholz 1969](https://doi.org/10.1007/978-3-642-88396-5), *The Confluent Hypergeometric Function*; [Temme 1996](https://doi.org/10.1002/9781118032572), *Special Functions*


### Tricomi Confluent Hypergeometric Contiguous Recurrences and First-Parameter Analyticity

`PaperLib.Analysis.SpecialFunctions.Hypergeometric.TricomiRecurrence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SpecialFunctions/Hypergeometric/TricomiRecurrence.lean) · 8 public theorems · 0 definitions · 480 lines

This module establishes the contiguous parameter recurrences and first-parameter holomorphicity for Tricomi's confluent hypergeometric function `Complex.kummerU` on the open right half-planes `0 < a.re`, `0 < z.re`:

1. **Contiguous recurrences on the right half-plane** (`0 < a.re`, `0 < z.re`):
- `Complex.kummerU_add_one_second`: `U(a, b + 1, z) = U(a, b, z) + a * U(a + 1, b + 1, z)`.
- `Complex.kummerU_sub_one_second`: `U(a, b - 1, z) = U(a, b, z) - a * U(a + 1, b, z)`.
- `Complex.mul_kummerU_add_one_second`: `z * U(a, b + 1, z) = (z + a) * U(a, b, z) + a * (b - a - 1) * U(a + 1, b, z)`.
2. **Holomorphicity in the first parameter**: for `0 < z.re` and `b : ℂ`, `a ↦ kummerU a b z` is holomorphic (`AnalyticOnNhd ℂ` and `DifferentiableOn ℂ`) on `{a : ℂ | 0 < a.re}`.

**Main declarations**

- `Complex.kummerU_add_one_second`, `Complex.kummerU_sub_one_second`, `Complex.mul_kummerU_add_one_second`.
- `Complex.differentiableOn_kummerU_left`, `Complex.analyticOnNhd_kummerU_left`, `Complex.differentiableAt_kummerU_left`, `Complex.continuousAt_kummerU_left`, `Complex.continuousOn_kummerU_left`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas establishing Tricomi contiguous recurrence relations and first-parameter analyticity. (8 declarations; Ancarani & Gasaneo 2008; Muller 2001)

**Sources**: [Ancarani & Gasaneo 2008](https://doi.org/10.1063/1.2939395), *Derivatives of any order of the confluent hypergeometric function 1F1(a,b,z) with respect to the parameter a or b*; [Muller 2001](https://doi.org/10.1007/s002110100285), *Computing the confluent hypergeometric function, M ( a,b,x )*; [Temme 1996](https://doi.org/10.1002/9781118032572), *Special Functions*; [Buchholz 1969](https://doi.org/10.1007/978-3-642-88396-5), *The Confluent Hypergeometric Function*


### Special Values and Unit-Interval Representation of Tricomi's `U`

`PaperLib.Analysis.SpecialFunctions.Hypergeometric.TricomiSpecialValues` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SpecialFunctions/Hypergeometric/TricomiSpecialValues.lean) · 21 public theorems · 0 definitions · 649 lines

This module establishes the unit-interval Euler-type integral representation of Tricomi's confluent hypergeometric function `Complex.tricomiU` on the positive real half-line, its closed-form specializations to the complementary error function `TauCeti.Real.erfc` at `(1 / 2, 1 / 2)`, the scaled and unnormalized upper incomplete Gamma functions `Real.scaledUpperGamma` and `Real.upperIncompleteGamma` at `a = 1`, and the elementary power law at `b = a + 1`. All results are proved under standard Lean axioms.

**Main declarations**

- `Real.tricomiU_ofReal_eq_ofReal_integral`, `Real.tricomiU_ofReal_im`, `Real.tricomiU_ofReal_re_eq_integral`, `Real.tricomiU_pos`: positive-real Laplace integral representation, reality, and strict positivity of `Complex.tricomiU a b x` for `0 < a` and `0 < x`.
- `Real.integrableOn_Ioo_one_sub_rpow_mul_rpow_exp_neg_div`, `Real.integral_Ioo_one_sub_rpow_mul_rpow_exp_neg_div_eq_tricomiU`: unit-interval integral representation `∫ v in Ioo 0 1, (1 - v) ^ (a - 1) * v ^ (-b) * exp (-z / v)` for `0 < a` and `0 < z`.
- `Real.tricomiU_add_one_middle`: real-axis closed form `(tricomiU a (a + 1) x).re = x ^ (-a)` for all `a : ℝ` and `0 < x`.
- `Real.exp_neg_mul_tricomiU_half_half`, `Real.tricomiU_half_half_eq_erfc`, `Real.tricomiU_ofReal_half_half_eq_erfc`: complementary error function identity `tricomiU (1 / 2) (1 / 2) x = √π * exp x * erfc (√x)` for `0 < x`.
- `Real.tricomiU_one_left_eq_scaledUpperGamma`, `Real.tricomiU_ofReal_one_left_eq_scaledUpperGamma`, `Real.exp_neg_mul_tricomiU_one_left`, `Real.tricomiU_one_left_eq_upperIncompleteGamma`: incomplete Gamma evaluations `tricomiU 1 b x = exp x * scaledUpperGamma (b - 1) x` for all `b : ℝ` and `0 < x`.
- `Real.tricomiU_one_two_at_one`, `Real.integral_Ioo_inv_sq_exp_neg_div_at_one`, `Real.tricomiU_one_one_at_one`, `Real.tricomiU_half_half_at_one`, `Real.not_integrableOn_Ioo_one_sub_rpow_mul_rpow_exp_neg_div_nonpos_left`, `Real.not_integrableOn_Ioo_one_sub_rpow_mul_rpow_exp_neg_div_zero_right`, `Real.not_integrableOn_Ioo_one_sub_rpow_mul_rpow_exp_neg_div_neg_right`: concrete evaluations and boundary non-integrability results.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas establishing special values and unit-interval representations of Tricomi's confluent function. (17 declarations; Baricz & Ismail 2012; Chaudhry, Qadir, Srivastava & Paris 2003)

**Sources**: [Baricz & Ismail 2012](https://doi.org/10.1007/s00365-012-9171-1), *Turán Type Inequalities for Tricomi Confluent Hypergeometric Functions*; [Chaudhry, Qadir, Srivastava & Paris 2003](https://doi.org/10.1016/j.amc.2003.09.017), *Extended hypergeometric and confluent hypergeometric functions*; [Temme 1996](https://doi.org/10.1002/9781118032572), *Special Functions*; [Beals & Wong 2010](https://doi.org/10.1017/cbo9780511762543), *Special Functions*


### Very-Well-Poised Hypergeometric Transformations: Dougall and Whipple

`PaperLib.Analysis.SpecialFunctions.Hypergeometric.WellPoised` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SpecialFunctions/Hypergeometric/WellPoised.lean) · 7 public theorems · 0 definitions · 688 lines

Algebraic transformation and summation theory for terminating very-well-poised generalized hypergeometric series over characteristic-zero fields `K`, built on `Hypergeometric.generalizedCoeff`, `Hypergeometric.terminatingGeneralized`, `Hypergeometric.generalized`, and `(ascPochhammer K n).eval`:

1. **Telescoping very-well-poised `₃F₂(1)` and Dougall's terminating `₅F₄(1)` summation**:
- exact closed-form partial sums for `₃F₂(A, 1 + A / 2, -M; A / 2, 1 + A + M; 1)` (`0 ≤ N ≤ M`) and full evaluation `if M = 0 then 1 else 0`;
- Dougall's terminating `₅F₄(1)` summation obtained from a Pfaff–Saalschütz double-sum reduction to the telescoping `₃F₂(1)` sum.
2. **Whipple's well-poised `₇F₆(1)` transformation**:
- reduction of terminating very-well-poised `₇F₆(1)` to balanced `₄F₃(1)` via the shared Pfaff–Saalschütz double-sum identity and Dougall's `₅F₄(1)` summation, in both `terminatingGeneralized` and topological-field `generalized` forms.
3. **Concrete `ℚ` benchmark witness**:
- explicit rational parameter witness verifying non-vacuity and exact evaluation of Whipple's `₇F₆` transformation.

**Main declarations**

- `Hypergeometric.sum_veryWellPoised_three_two_partial`, `Hypergeometric.terminatingGeneralized_veryWellPoised_three_two`, `Hypergeometric.terminatingGeneralized_dougall_five_four`, `Hypergeometric.generalized_dougall_five_four`.
- `Hypergeometric.terminatingGeneralized_whipple_seven_six`, `Hypergeometric.generalized_whipple_seven_six`.
- `Hypergeometric.terminatingGeneralized_whipple_seven_six_witness_rat`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas establishing very-well-poised Dougall and Whipple hypergeometric transformations. (7 declarations; Whipple 1926; van Diejen 1997; Bailey 1929)

**Sources**: [Whipple 1926](https://doi.org/10.1112/plms/s2-24.1.247), *On Well-Poised Series, Generalized Hypergeometric Series having Parameters in Pairs, each Pair with the Same Sum*; [van Diejen 1997](https://doi.org/10.2977/prims/1195145326), *On Certain Multiple Bailey, Rogers and Dougall Type Summation Formulas*; [Bailey 1929](https://doi.org/10.1112/plms/s2-29.1.495), *Transformations of Generalized Hypergeometric Series*; [Gasper & Rahman 2004](https://doi.org/10.1017/cbo9780511526251), *Basic Hypergeometric Series*; [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*


### Whittaker Confluent Hypergeometric Functions `M_{κ,μ}` and `W_{κ,μ}`

`PaperLib.Analysis.SpecialFunctions.Hypergeometric.Whittaker` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SpecialFunctions/Hypergeometric/Whittaker.lean) · 27 public theorems · 2 definitions · 599 lines

Flags: 1 formalization caveat

Complex analytic theory of Whittaker's confluent hypergeometric functions `Complex.Whittaker.whittakerM` ($M_{\kappa,\mu}$) and `Complex.Whittaker.whittakerW` ($W_{\kappa,\mu}$) via Kummer connection formulas on `ℂ` and `Complex.slitPlane`: parameter-reflection symmetry, origin and exponential specializations, holomorphicity, derivatives, Whittaker's ODE, small-argument ray asymptotics, Abel–Liouville Wronskians, `ℂ`-linear independence, and concrete non-vacuity and sharpness witnesses under standard axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`whittakerM`, `whittakerM_def`, `whittakerM_apply`, `whittakerW`, `whittakerW_def`, `whittakerW_apply`, `whittakerW_symm`, `whittakerM_zero_right`, `whittakerM_neg_half_zero_right`, `whittakerM_add_half_left`, `whittakerM_neg_add_half_left`, `whittakerW_add_half_left`, `analyticOnNhd_whittakerM`, `differentiableOn_whittakerM`, `analyticOnNhd_whittakerW`, `differentiableOn_whittakerW`, `hasDerivAt_whittakerM`, `deriv_whittakerM`, `whittakerM_ode`, `whittakerW_ode`, `tendsto_rpow_neg_mul_whittakerM_nhdsGT`, `tendsto_rpow_neg_mul_whittakerW_nhdsGT`, `tendsto_rpow_sub_half_mul_whittakerW_nhdsGT`, `wronskian_eq_const_of_whittaker_ode`, `wronskian_whittakerM_neg`, `wronskian_whittakerM_whittakerW`, `linearIndependent_whittakerM_neg`, `linearIndependent_whittakerM_whittakerW`, `whittaker_witnesses`

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas establishing Whittaker confluent hypergeometric functions M and W. (27 declarations; Goldstein 1932; Dunster 1989)

**Sources**: [Goldstein 1932](https://doi.org/10.1112/plms/s2-34.1.103), *Operational Representations of Whittaker's Confluent Hypergeometric Function and Weber's Parabolic Cylinder Function*; [Dunster 1989](https://doi.org/10.1137/0520052), *Uniform Asymptotic Expansions for Whittaker’s Confluent Hypergeometric Functions*; [Whittaker & Watson 1996](https://doi.org/10.1017/9781009004091), *A Course of Modern Analysis*; [Buchholz 1969](https://doi.org/10.1007/978-3-642-88396-5), *The Confluent Hypergeometric Function*; [Slavyanov, Lay & Seeger 2000](https://doi.org/10.1093/oso/9780198505730.001.0001), *Special Functions: A Unified Theory Based on Singularities*


### Slit-Plane Analytic Continuation of Tricomi's `U` and Whittaker's `W`

`PaperLib.Analysis.SpecialFunctions.Hypergeometric.WhittakerSlit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SpecialFunctions/Hypergeometric/WhittakerSlit.lean) · 44 public theorems · 5 definitions · 1,447 lines

Flags: 2 formalization caveats

Analytic continuation of Tricomi's confluent hypergeometric function and Whittaker's function of the second kind from the open right half-plane `{z : ℂ | 0 < z.re}` to the slit complex plane `Complex.slitPlane = {z : ℂ | 0 < z.re ∨ z.im ≠ 0}`:

1. **Three-sector rotated Laplace integral** (`Complex.kummerUSector`, `Complex.kummerUSlit`): for `0 < a.re`, the rotated contour integral `kummerUSector θ a b z` converges holomorphically on `{z : ℂ | 0 < (z * exp (-I * θ)).re}` for every `θ ∈ (-2π / 3, 2π / 3)`. Differentiating with respect to `θ` yields a boundary term vanishing by the improper fundamental theorem of calculus, gluing `θ = 0` to `θ = ±π / 2` on the open quadrants `{0 < z.re} ∩ {0 < ±z.im}` and giving a holomorphic continuation `kummerUSlit a b` on `Complex.slitPlane`.
2. **Entire-parameter step extension** (`Complex.tricomiUSlit`): iterating the Tricomi contiguous recurrence `Nat.ceil (max 0 (1 - a.re))` times extends `kummerUSlit` to all complex parameters `a, b : ℂ`, agreeing with `Complex.tricomiU` on `{0 < z.re}` and lifting the recurrence, derivative, contiguous relation, Kummer ODE, and closed forms to `slitPlane` by the identity theorem on the preconnected domain `Complex.slitPlane`.
3. **Slit-plane Whittaker function `W_{κ, μ}` and ray ODE basis** (`Complex.whittakerWSlit`): holomorphic continuation on `Complex.slitPlane` agreeing with `Complex.whittakerW` on `{0 < z.re}`, derivative formula, Whittaker's ODE, constant Wronskian `-Γ(1 + 2μ) / Γ(μ - κ + 1 / 2)` with `Complex.whittakerM`, linear independence, and full `C^2` basis spanning / uniqueness along every ray `s ↦ c * s` (`c ∈ slitPlane`, `0 < s`) via Abel variation of parameters.
4. **Closed-form benchmarks and continuation witness**: exact evaluation `whittakerWSlit 0 (1 / 2) z = exp (-z / 2)` on `slitPlane`, value `exp (-I / 2)` at `z = I`, and contrast `whittakerW 0 (1 / 2) I = 0`.

**Main declarations**

- `Complex.kummerUSector`, `Complex.kummerUSector_def`, `Complex.kummerUSector_zero`, `Complex.analyticOnNhd_kummerUSector`, `Complex.kummerUSlit`, `Complex.kummerUSlit_def`, `Complex.kummerUSlit_eq_kummerU`, `Complex.analyticOnNhd_kummerUSlit`.
- `Complex.tricomiUSlit`, `Complex.tricomiUSlit_def`, `Complex.tricomiUSlit_eq_tricomiU`, `Complex.analyticOnNhd_tricomiUSlit`, `Complex.tricomiUSlit_eq_kummerUSlit`, `Complex.tricomiUSlit_recurrence`, `Complex.hasDerivAt_tricomiUSlit`, `Complex.deriv_tricomiUSlit`, `Complex.tricomiUSlit_add_one_middle_sub`, `Complex.tricomiUSlit_ode`, `Complex.tricomiUSlit_add_one_middle`, `Complex.tricomiUSlit_zero_left`, `Complex.tricomiUSlit_neg_one_left`.
- `Complex.whittakerWSlit`, `Complex.whittakerWSlit_def`, `Complex.whittakerWSlit_eq_whittakerW`, `Complex.analyticOnNhd_whittakerM`, `Complex.analyticOnNhd_whittakerWSlit`, `Complex.hasDerivAt_whittakerWSlit`, `Complex.deriv_whittakerWSlit`, `Complex.whittakerWSlit_ode`, `Complex.wronskian_whittakerM_whittakerWSlit`.
- `Complex.mul_ofReal_mem_slitPlane`, `Complex.hasDerivAt_whittakerM_mul`, `Complex.hasDerivAt_whittakerWSlit_mul`, `Complex.whittakerM_mul_ode`, `Complex.whittakerWSlit_mul_ode`, `Complex.wronskian_whittakerM_whittakerWSlit_mul`, `Complex.eq_and_eq_of_eqOn_whittakerM_add_whittakerWSlit`, `Complex.linearIndependent_whittakerM_whittakerWSlit_ray`, `Complex.linearIndependent_whittakerM_whittakerWSlit`, `Complex.whittakerODE_ray_iff_eq_linearComb`, `Complex.whittakerODE_ray_iff_existsUnique`, `Complex.whittakerODE_ray_Ioi_iff_existsUnique`.
- `Complex.whittakerWSlit_add_half`, `Complex.whittakerWSlit_half_zero`, `Complex.whittakerWSlit_zero_half`, `Complex.whittakerWSlit_zero_half_at_I`, `Complex.whittakerWSlit_zero_half_at_neg_I`, `Complex.whittakerW_zero_half_at_I_eq_zero`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas establishing slit-plane analytic continuation of Tricomi and Whittaker confluent functions. (44 declarations; Dunster 1989; Olver 1991)

**Sources**: [Dunster 1989](https://doi.org/10.1137/0520052), *Uniform Asymptotic Expansions for Whittaker’s Confluent Hypergeometric Functions*; [Olver 1991](https://doi.org/10.1137/0522095), *Uniform, Exponentially Improved, Asymptotic Expansions for the Confluent Hypergeometric Function and Other Integral Transforms*; [Whittaker & Watson 1996](https://doi.org/10.1017/9781009004091), *A Course of Modern Analysis*; [Buchholz 1969](https://doi.org/10.1007/978-3-642-88396-5), *The Confluent Hypergeometric Function*


### Algebraic and Trigonometric Reduction for the Complex de Branges--Wilson Residue Sum

`PaperLib.Analysis.SpecialFunctions.Hypergeometric.WilsonAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SpecialFunctions/Hypergeometric/WilsonAlgebra.lean) · 30 public theorems · 8 definitions · 887 lines

This module develops the pure algebraic, combinatorial, and trigonometric identities underlying the residue evaluation of the complex de Branges--Wilson integral, under standard Lean axioms.

**Main declarations**

- `Complex.sum_sin_deBrangesWilson_four`, `Complex.sum_sin_deBrangesWilson_eq`: the four-term trigonometric sine identity $$\sum_{k \in \mathrm{Fin}\,4} \frac{\sin(2\alpha_k) \prod_{p_1 &lt; p_2,\, p_1, p_2 \neq k} \sin(\alpha_{p_1} + \alpha_{p_2})} {\prod_{j \neq k} \sin(\alpha_j - \alpha_k)} = -2 \sin\!\Bigl(\sum_{i \in \mathrm{Fin}\,4} \alpha_i\Bigr).$$
- `Complex.wilsonPoleM`, `Complex.wilsonPoleMt`, `Complex.wilsonPoleEquiv`: the pole-index bijection `ℤ × ℕ ≃ ℕ × ℕ` decoupling the discrete residue sum into independent nonnegative indices `(m, mt)`.
- `Complex.wilsonPoleTerm`, `Complex.wilsonAlpha`, `Complex.wilsonAlphaTilde`, `Complex.wilsonPolePrefactor`, `Complex.wilsonPoleTerm_eq_mul_regularizedDougall`: exact factorization of each residue pole term into a prefactor times the product of two regularized Dougall ${}_5F_4(1)$ summands.
- `Complex.wilsonClosedTerm`, `Complex.sum_wilsonClosedTerm_eq_rhsPos`: exact algebraic collapse of the four closed-form Dougall evaluation products to the six-over-one product of `Complex.complexPairGammaPos` factors.
- `Complex.exists_wilsonAlgebra_params`, `Complex.exists_sum_sin_deBrangesWilson_witness`: concrete non-vacuity witnesses for the parameter and sine-identity hypotheses.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas establishing algebraic and trigonometric reductions for complex de Branges-Wilson residue sums. (30 declarations; Wilson 1980; Askey & Wilson 1985; Askey 1985)

**Sources**: [Wilson 1980](https://doi.org/10.1137/0511064), *Some Hypergeometric Orthogonal Polynomials*; [Askey & Wilson 1985](https://doi.org/10.1090/memo/0319), *Some basic hypergeometric orthogonal polynomials that generalize Jacobi polynomials*; [Askey 1985](https://doi.org/10.1088/0305-4470/18/16/004), *Continuous Hahn polynomials*; [Koekoek, Lesky & Swarttouw 2010](https://doi.org/10.1007/978-3-642-05014-5), *Hypergeometric Orthogonal Polynomials and Their q-Analogues*; [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*


### Regularized Wilson Integral, Analytic Continuation, and Shift Step

`PaperLib.Analysis.SpecialFunctions.Hypergeometric.WilsonContour` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SpecialFunctions/Hypergeometric/WilsonContour.lean) · 11 public theorems · 4 definitions · 1,084 lines

This module develops the analytic and shift-reduction machinery for the complex de Branges--Wilson integral using the regularized complex gamma pair `Complex.complexPairGammaPos`, under standard Lean axioms.

**Main Declarations**

- `Complex.deBrangesWilsonIntegrandPos`, `Complex.deBrangesWilsonRHSPos`, `Complex.integral_deBrangesWilsonIntegrand_eq_pos`, `Complex.deBrangesWilsonRHS_eq_pos`: regularized integrand and right-hand side and their agreement with the `complexPairGamma` forms.
- `Complex.integrable_deBrangesWilsonIntegrandPos`, `Complex.summable_norm_integral_deBrangesWilsonIntegrandPos`, `Complex.deBrangesWilson_eq_of_eq_on_ball`: integrability, absolute summability, and one-dimensional analytic continuation on the balanced domain `Ω = {a | (∀ i, (a i).im < 0) ∧ -2 < ∑ i, (a i).im}`.
- `Complex.deBrangesWilson_neg_u`, `Complex.deBrangesWilson_shift_step`: index-negation symmetry `u ↦ -u` and the discrete parameter shift reduction.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas establishing regularized Wilson integrals, analytic continuation, and contour shift steps. (11 declarations; Wilson 1980; Diejen 1995; Gasper & Rahman 2006)

**Sources**: [Wilson 1980](https://doi.org/10.1137/0511064), *Some Hypergeometric Orthogonal Polynomials*; [Diejen 1995](https://doi.org/10.1088/0305-4470/28/13/003), *Multivariable continuous Hahn and Wilson polynomials related to integrable difference systems*; [Gasper & Rahman 2006](https://doi.org/10.1007/s11139-006-0259-8), *Some systems of multivariable orthogonal q-Racah polynomials*; [Koekoek, Lesky & Swarttouw 2010](https://doi.org/10.1007/978-3-642-05014-5), *Hypergeometric Orthogonal Polynomials and Their q-Analogues*; [Gasper & Rahman 2004](https://doi.org/10.1017/cbo9780511526251), *Basic Hypergeometric Series*


### Rectangle Contour Residue Evaluation for the Complex de Branges--Wilson Integrand

`PaperLib.Analysis.SpecialFunctions.Hypergeometric.WilsonRectangle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SpecialFunctions/Hypergeometric/WilsonRectangle.lean) · 4 public theorems · 5 definitions · 916 lines

This module evaluates the real-line integral of the regularized complex de Branges--Wilson integrand `Complex.deBrangesWilsonIntegrandPos` as the limit of its lower-half-plane simple-pole residue sums over expanding plain rectangles, under standard Lean axioms.

**Main declarations**

- `Complex.meromorphicAt_deBrangesWilsonIntegrandPos_pole`: meromorphicity of `z ↦ deBrangesWilsonIntegrandPos c u y z` at every lower-half-plane simple pole `c k - (m + mt) * I` (`(m : ℤ) - (mt : ℤ) = u k - y`) when `(c j).im < 0` and the real parts `(c j).re` are pairwise distinct.
- `Complex.residue_deBrangesWilsonIntegrandPos_pole`: exact residue identification `-2 * π * I * residue (deBrangesWilsonIntegrandPos c u y) (c k - (m + mt) * I) = wilsonPoleTerm c u k m mt`.
- `Complex.tendsto_sum_wilsonPoleTerm_eq_integral`: convergence of the four-family finite residue sums up to height `2 * N` to `∫ z : ℝ, deBrangesWilsonIntegrandPos c u y (z : ℂ)` on the generic box `‖c k - ((2 * k + 1) - (1 / 8) * I)‖ < 1 / 16`.
- `Complex.exists_wilsonRectangle_box_params`: non-vacuity witness for the box condition.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas establishing rectangular contour residue evaluations for complex de Branges-Wilson integrands. (4 declarations; Wilson 1980; Diejen 1995)

**Sources**: [Wilson 1980](https://doi.org/10.1137/0511064), *Some Hypergeometric Orthogonal Polynomials*; [Diejen 1995](https://doi.org/10.1088/0305-4470/28/13/003), *Multivariable continuous Hahn and Wilson polynomials related to integrable difference systems*; [Koekoek, Lesky & Swarttouw 2010](https://doi.org/10.1007/978-3-642-05014-5), *Hypergeometric Orthogonal Polynomials and Their q-Analogues*; [Beals & Wong 2016](https://doi.org/10.1017/cbo9781316227381), *Special Functions and Orthogonal Polynomials*


### Dougall Pole Summation and Full Parameter Reduction for the de Branges--Wilson Integral

`PaperLib.Analysis.SpecialFunctions.Hypergeometric.WilsonResidues` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SpecialFunctions/Hypergeometric/WilsonResidues.lean) · 7 public theorems · 2 definitions · 635 lines

This module combines the regularized Dougall `${}_5F_4(1)` summation (`Hypergeometric.hasSum_dougallFiveFourRegularized`), the algebraic residue factorization and trigonometric collapse (`WilsonAlgebra`), and the analytic continuation, reflection symmetry, and discrete shift reduction (`WilsonContour`) to:

1. Evaluate the four double-indexed residue pole series on the generic open box `B = {c : Fin 4 → ℂ | ∀ k, ‖c k - ((2k + 1) - (1/8) * I)‖ < 1/16}` when `∑ i, u i = 0`, showing that their total sum equals `Complex.deBrangesWilsonRHSPos c u`.
2. Reduce the full regularized complex de Branges--Wilson integral identity on the entire balanced lower half-plane domain `Ω = {a | (∀ i, (a i).im < 0) ∧ -2 < ∑ i, (a i).im}` and for all integer shifts `u : Fin 4 → ℤ` to the contour residue limit on `B`.

**Main Declarations**

- `Complex.summable_norm_wilsonPoleTerm_prod`, `Complex.hasSum_wilsonPoleTerm_prod`: absolute summability and closed-form Dougall evaluation of `wilsonPoleTerm c u k` on `ℕ × ℕ` for `c ∈ B` and `∑ i, u i = 0`.
- `Complex.summable_norm_wilsonPoleTerm_int_nat`, `Complex.hasSum_wilsonPoleTerm_slice`, `Complex.tsum_int_sum_wilsonPoleTerm_eq_rhsPos`: transport along `wilsonPoleEquiv` to `ℤ × ℕ`, slice summability, and identification of the total pole sum with `Complex.deBrangesWilsonRHSPos c u`.
- `Complex.deBrangesWilsonPos_eq_rhsPos_of_tendsto_poles`: full reduction of the regularized de Branges--Wilson identity for all `a ∈ Ω` and all `u : Fin 4 → ℤ` from the residue-limit hypothesis on `B`, via one-dimensional analytic continuation, downward shift induction on `∑ i, u i ≤ 0`, and `u ↦ -u` symmetry.
- `Complex.exists_wilsonBox_params`: concrete non-vacuity witness for the generic box and zero-sum integer parameter hypotheses.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas establishing Dougall pole summation and full parameter reduction for de Branges-Wilson integrals. (7 declarations; Wilson 1980; van Diejen 1997; Askey & Wilson 1985)

**Sources**: [Wilson 1980](https://doi.org/10.1137/0511064), *Some Hypergeometric Orthogonal Polynomials*; [van Diejen 1997](https://doi.org/10.2977/prims/1195145326), *On Certain Multiple Bailey, Rogers and Dougall Type Summation Formulas*; [Askey & Wilson 1985](https://doi.org/10.1090/memo/0319), *Some basic hypergeometric orthogonal polynomials that generalize Jacobi polynomials*; [Koekoek, Lesky & Swarttouw 2010](https://doi.org/10.1007/978-3-642-05014-5), *Hypergeometric Orthogonal Polynomials and Their q-Analogues*; [Gasper & Rahman 2004](https://doi.org/10.1017/cbo9780511526251), *Basic Hypergeometric Series*


### Contiguous Derivative Shifts, Second Frobenius Solution, and Wronskian for `₂F₁`

`PaperLib.Analysis.SpecialFunctions.Hypergeometric.Wronskian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SpecialFunctions/Hypergeometric/Wronskian.lean) · 23 public theorems · 1 definitions · 756 lines

This module develops local differential and Wronskian theory around `z = 0` for Gauss's ordinary hypergeometric function `ordinaryHypergeometric` (`₂F₁`):

1. **Contiguous derivative shifts for `₂F₁`** (over any `[RCLike 𝕂]` on `‖z‖ < 1`):
- `ordinaryHypergeometric_add_one_second_eq` and `ordinaryHypergeometric_add_one_first_eq`: `z * deriv (₂F₁ a b c) z + b * ₂F₁ a b c z = b * ₂F₁ a (b + 1) c z` and its upper-parameter symmetric counterpart, together with the isolated quotient forms `ordinaryHypergeometric_add_one_second_div` (`b ≠ 0`) and `ordinaryHypergeometric_add_one_first_div` (`a ≠ 0`).
2. **Second Frobenius solution at `z = 0`** (`Complex.hypergeometricSecondSol`):
- `z ^ (1 - c) * ₂F₁(a - c + 1, b - c + 1; 2 - c; z)` with unconditional analyticity on `Complex.slitPlane ∩ Metric.ball 0 1` (`Complex.analyticOnNhd_hypergeometricSecondSol`), explicit first derivative (`Complex.hasDerivAt_hypergeometricSecondSol`, `Complex.deriv_hypergeometricSecondSol`), and verification of Gauss's hypergeometric ODE (`Complex.hypergeometricSecondSol_ode`) when `(2 - c) + n ≠ 0` for all `n : ℕ`.
3. **Connectivity and Abel–Liouville Wronskian on `Complex.slitPlane ∩ Metric.ball 0 1`**:
- star-convexity and preconnectedness of the slit unit disk (`Complex.starConvex_slitPlane_inter_ball`, `Complex.isPreconnected_slitPlane_inter_ball`);
- vanishing derivative of `z ^ c * (1 - z) ^ (a + b + 1 - c) * W(y₁, y₂)(z)` for pairs of solutions to Gauss's ODE (`Complex.hasDerivAt_hypergeometricWronskianFactor_zero`, `Complex.wronskian_eq_const_of_gauss_ode`);
- exact Wronskian evaluation `1 - c` for the weighted Frobenius pair (`Complex.wronskian_ordinaryHypergeometric_hypergeometricSecondSol`), explicit Wronskian formula (`Complex.wronskian_ordinaryHypergeometric_hypergeometricSecondSol_eq`), nonvanishing for `c ≠ 1` (`Complex.wronskian_ordinaryHypergeometric_hypergeometricSecondSol_ne_zero`), and `ℂ`-linear independence (`Complex.linearIndependent_ordinaryHypergeometric_hypergeometricSecondSol`).

**Main declarations**

- `ordinaryHypergeometric_add_one_second_eq`, `ordinaryHypergeometric_add_one_first_eq`, `ordinaryHypergeometric_add_one_second_div`, `ordinaryHypergeometric_add_one_first_div`.
- `Complex.hypergeometricSecondSol`, `Complex.hypergeometricSecondSol_def`, `Complex.hypergeometricSecondSol_apply`, `Complex.hypergeometricSecondSol_one`, `Complex.analyticOnNhd_hypergeometricSecondSol`, `Complex.hasDerivAt_hypergeometricSecondSol`, `Complex.deriv_hypergeometricSecondSol`, `Complex.hypergeometricSecondSol_ode`.
- `Complex.starConvex_slitPlane_inter_ball`, `Complex.isPreconnected_slitPlane_inter_ball`, `Complex.hasDerivAt_hypergeometricWronskianFactor_zero`, `Complex.wronskian_eq_const_of_gauss_ode`, `Complex.wronskian_ordinaryHypergeometric_hypergeometricSecondSol`, `Complex.wronskian_ordinaryHypergeometric_hypergeometricSecondSol_eq`, `Complex.wronskian_ordinaryHypergeometric_hypergeometricSecondSol_ne_zero`, `Complex.linearIndependent_ordinaryHypergeometric_hypergeometricSecondSol`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas establishing contiguous derivative shifts, second Frobenius solutions, and Wronskians for Gauss hypergeometric ODEs. (23 declarations; Vidūnas 2003; Ancarani & Gasaneo 2009)

**Sources**: [Vidūnas 2003](https://doi.org/10.1016/s0377-0427(02)00643-x), *Contiguous relations of hypergeometric series*; [Ancarani & Gasaneo 2009](https://doi.org/10.1088/1751-8113/42/39/395208), *Derivatives of any order of the Gaussian hypergeometric function 2F1(a,b,c;z) with respect to the parameters a, b and c*; [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*; [Dwork 1990](https://doi.org/10.1093/oso/9780198535676.001.0001), *Generalized Hypergeometric Functions*


### Zero-Balanced Gauss Hypergeometric Logarithmic Expansion and Boundary Asymptotics

`PaperLib.Analysis.SpecialFunctions.Hypergeometric.ZeroBalanced` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SpecialFunctions/Hypergeometric/ZeroBalanced.lean) · 4 public theorems · 2 definitions · 699 lines

Logarithmic series expansion on `(0, 1)` and boundary asymptotic limits as `x → 1⁻` for `ordinaryHypergeometric a b (a + b) x` with `0 < a` and `0 < b` (Abramowitz–Stegun 15.3.10 / DLMF 15.8.10; Andrews–Askey–Roy *Special Functions*, Theorem 2.1.3).

**Main declarations**

- `Real.ordinaryHypergeometric_zeroBalanced_eq_tsum`: logarithmic expansion on `(0, 1)`.
- `Real.tendsto_ordinaryHypergeometric_zeroBalanced_add_log`: limit of `₂F₁(a, b; a + b; x) + (Γ(a + b) / (Γ(a) * Γ(b))) * log (1 - x)` as `x → 1⁻`.
- `Real.tendsto_one_sub_mul_ordinaryHypergeometric_zeroBalanced`: `(1 - x) * ₂F₁ → 0` as `x → 1⁻`.
- `Real.tendsto_one_sub_mul_log_mul_ordinaryHypergeometric_zeroBalanced`: `(1 - x) * log (1 - x) * ₂F₁ → 0` as `x → 1⁻`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas establishing zero-balanced Gauss hypergeometric logarithmic expansions and boundary asymptotics. (4 declarations; Anderson, Barnard, Richards et al. 1995; Simić & Vuorinen 2012; Wang, Chu & Jiang 2016)

**Sources**: [Anderson, Barnard, Richards et al. 1995](https://doi.org/10.1090/s0002-9947-1995-1264800-3), *Inequalities for zero-balanced hypergeometric functions*; [Simić & Vuorinen 2012](https://doi.org/10.1155/2012/932061), *Landen Inequalities for Zero-Balanced Hypergeometric Functions*; [Wang, Chu & Jiang 2016](https://doi.org/10.1216/rmj-2016-46-2-679), *Ramanujan's cubic transformation inequalities for zero-balanced hypergeometric functions*; [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*; [Temme 1996](https://doi.org/10.1002/9781118032572), *Special Functions*


### Zwillinger Trigonometric-Beta Integrals and Diagonal Vandermonde `₃F₂` Summation

`PaperLib.Analysis.SpecialFunctions.Hypergeometric.ZwillingerIntegral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SpecialFunctions/Hypergeometric/ZwillingerIntegral.lean) · 14 public theorems · 2 definitions · 1,303 lines

This module establishes two classical hypergeometric identities and their complex and real specializations under standard Lean axioms:

1. **Zwillinger / Gradshteyn–Ryzhik 3.665.2 trigonometric-beta integral**:
- Complex quadratic transformation `Complex.ordinaryHypergeometric_quadratic_transform` on `‖z‖ < 1 / 9`, via Gauss's ODE and analytic uniqueness at `0`.
- `Complex.integral_sin_rpow_div_one_add_two_mul_cos_add_sq` (`0 < μ.re`, `‖a‖ < 1`), `Real.integral_sin_rpow_div_one_add_two_mul_cos_add_sq` (`0 < μ`, `|a| < 1`), and `Real.integral_inv_one_add_two_mul_cos_add_sq_rpow` (`μ = 1 / 2`).
2. **Diagonal Vandermonde summation of `₂F₁` series into `₃F₂`**:
- `Hypergeometric.hasSum_ascPochhammer_sq_mul_ordinaryHypergeometric_eq_three_two` over `[RCLike 𝕂]` (`‖x‖ < 1 / 4`), with real and Gamma specializations.
3. **Non-vacuity and sharpness witnesses**: exact Poisson-kernel evaluation `π / (1 - a ^ 2)` at `m = 1`, divergence at `(m, a) = (1, -1)`, exact `a = -1, x = 1 / 8` evaluation `9 / 8`, and boundary divergence at `a = 2, x = 1 / 4`.

**Public declarations** (extracted from source; the module docstring lists none)

`intervalIntegrable_sin_rpow_mul_one_add_two_mul_cos_add_sq`, `ordinaryHypergeometric_quadratic_transform`, `integral_sin_rpow_div_one_add_two_mul_cos_add_sq`, `intervalIntegrable_sin_rpow_mul_one_add_two_mul_cos_add_sq`, `integral_sin_rpow_div_one_add_two_mul_cos_add_sq`, `integral_inv_one_add_two_mul_cos_add_sq_rpow`, `hasSum_ascPochhammer_sq_mul_ordinaryHypergeometric_eq_three_two`, `hasSum_ascPochhammer_sq_mul_ordinaryHypergeometric_eq_three_two`, `hasSum_gamma_sq_mul_ordinaryHypergeometric_eq_three_two`, `integral_inv_one_add_two_mul_cos_add_sq`, `integral_inv_one_add_two_mul_cos_add_sq_half_witness`, `not_intervalIntegrable_inv_one_sub_two_mul_cos_add_one`, `hasSum_ascPochhammer_sq_neg_one_witness`, `not_summable_three_two_quarter_sharp`

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas establishing Zwillinger trigonometric-beta integrals and diagonal Vandermonde hypergeometric summations. (14 declarations; Gessel & Stanton 1985; Osburn & Schneider 2008; Borwein, Broadhurst & Kamnitzer 2001)

**Sources**: [Gessel & Stanton 1985](https://doi.org/10.1016/0097-3165(85)90026-3), *Short Proofs of Saalschütz's and Dixon's theorems*; [Osburn & Schneider 2008](https://doi.org/10.1090/s0025-5718-08-02118-2), *Gaussian Hypergeometric series and supercongruences*; [Borwein, Broadhurst & Kamnitzer 2001](https://doi.org/10.1080/10586458.2001.10504426), *Central Binomial Sums, Multiple Clausen Values, and Zeta Values*; [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*; [Brychkov 2008](https://doi.org/10.1201/9781584889571), *Handbook of Special Functions*


