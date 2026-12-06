# Painlevé I

Area `PaperLib.Analysis.PainleveI` of DeepMind's PaperLib: 6 modules, 119 public theorems, 27 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BoutrouxContraction` | 2 | Positive-Branch Boutroux Green's Contraction and Maximum Principle |
| `Defs` | 73 | The First Painlevé Equation: Movable Poles, Formal Recurrence, and Real Asymptotics |
| `FormalTruncation` | 29 | Formal Asymptotic Truncations and Boutroux Coordinates for the First Painlevé Equation |
| `OscillatoryVolterra` | 2 | Negative-Branch Oscillatory Volterra Contraction and Liouville Uniqueness |
| `RealAnalyticity` | 2 | Local Real-Analyticity of Solutions to the First Painlevé Equation |
| `Tritronquee` | 11 | Boutroux Tronquée and Tritronquée Solutions and the Painlevé I Stokes Constant |

### Positive-Branch Boutroux Green's Contraction and Maximum Principle

`PaperLib.Analysis.PainleveI.BoutrouxContraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PainleveI/BoutrouxContraction.lean) · 2 public theorems · 1 definitions · 977 lines

This module constructs a smooth real Painlevé I solution realizing the positive (*tronquée*) formal asymptotic series branch $Y^+(x) \sim +\sqrt{x / 6}$ as $x \to +\infty$:

1. **Hyperbolic Green's contraction (`ODE.exists_isPainleveIOn_sub_sqrt_isBigO`)**: a two-sided hyperbolic Green's operator contraction on $\mathbb{R} \to^b \mathbb{R}$ in the Boutroux coordinate $s = \frac{4}{5} \cdot 24^{1/4} x^{5/4}$ at truncation order $M = 0$ constructs a classical Painlevé I solution $y_+$ on $(x_0, \infty)$ satisfying $y_+(x) - \sqrt{x / 6} = O(x^{-2})$.
2. **Elliptic maximum-principle upgrade (`ODE.hasPainleveIPosExpansion_of_tendsto_sub_sqrt`)**: an elementary comparison-barrier argument proves that *every* classical Painlevé I solution on a right half-line satisfying $y(x) - \sqrt{x / 6} \to 0$ admits the full all-orders positive Poincaré asymptotic expansion `ODE.HasPainleveIPosExpansion`.

**Main declarations**

- `ODE.exists_isPainleveIOn_sub_sqrt_isBigO`: existence of a positive-branch Painlevé I solution with $O(x^{-2})$ remainder.
- `ODE.hasPainleveIPosExpansion_of_tendsto_sub_sqrt`: maximum-principle upgrade from leading asymptotic convergence to `ODE.HasPainleveIPosExpansion`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for positive-branch Boutroux Green's contraction, maximum principle, and tronquee asymptotic expansions for the first Painleve equation. (2 declarations; Boutroux 1913; Boutroux 1914; Joshi & Kitaev 2001; Costin, Huang & Tanveer 2014)

**Sources**: [Fokas, Its, Kapaev & Novokshenov 2006](https://doi.org/10.1090/surv/128), *Painlevé Transcendents*; [Costin 2008](https://doi.org/10.1201/9781420070323), *Asymptotics and Borel Summability*; [Boutroux 1913](https://doi.org/10.24033/asens.661), *Recherches sur les transcendantes de M. Painlevé et l'étude asymptotique des équations différentielles du second ordre*; [Boutroux 1914](https://doi.org/10.24033/asens.672), *Recherches sur les transcendantes de M. Painlevé et l'étude asymptotique des équations différentielles du second ordre (suite)*; [Joshi & Kitaev 2001](https://doi.org/10.1111/1467-9590.00187), *On Boutroux's Tritronquée Solutions of the First Painlevé Equation*; [Costin, Huang & Tanveer 2014](https://doi.org/10.1215/00127094-2429589), *Proof of the Dubrovin conjecture and analysis of the tritronquée solutions of PI*; [Dubrovin, Grava & Klein 2008](https://doi.org/10.1007/s00332-008-9025-y), *On Universality of Critical Behavior in the Focusing Nonlinear Schrödinger Equation, Elliptic Umbilic Catastrophe and the Tritronquée Solution to the Painlevé-I Equation*


### The First Painlevé Equation: Movable Poles, Formal Recurrence, and Real Asymptotics

`PaperLib.Analysis.PainleveI.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PainleveI/Defs.lean) · 73 public theorems · 12 definitions · 1,252 lines

Flags: 1 formalization caveat

Standard Lean axioms for the first Painlevé differential equation $$y''(x) = 6 y(x)^2 - x$$ on open subsets of $\mathbb{R}$, its autonomous Weierstrass double-pole model $y'' = 6 y^2$, finite-time movable-pole blowup on every left half-line $(-\infty, x_0)$ (and consequent nonexistence of global real solutions on $\mathbb{R}$), the formal asymptotic recurrence sequence `ODE.painleveIAlpha` and its unconditional Joshi–Kitaev normalized limit `ODE.painleveIStokesConst`, Poincaré asymptotic series predicates as $x \to +\infty$ for both branches $\pm\sqrt{x / 6}$ with asymptotic coefficient uniqueness, and the Legendre-duplication Gamma asymptotic bridge.

**Main declarations**

- **Painlevé I and autonomous Weierstrass limit**: `ODE.IsPainleveIOn`, `ODE.IsPainleveI`, `ODE.isPainleveI_iff_isPainleveIOn_univ`, `ODE.IsAutonomousPainleveIOn`, `ODE.doublePoleModel`, `ODE.isAutonomousPainleveIOn_doublePoleModel`, `ODE.isAutonomousPainleveIOn_doublePoleModel_Ioi`, `ODE.isAutonomousPainleveIOn_doublePoleModel_Iio`, `ODE.not_isPainleveIOn_doublePoleModel`.
- **Movable-pole blowup and global nonexistence (sharpness (under standard Lean axioms))**: `ODE.not_exists_isPainleveIOn_Iio`, `ODE.not_exists_isPainleveIOn_of_Iio_subset`, `ODE.not_exists_isPainleveI`.
- **Formal Painlevé I recurrence and Joshi–Kitaev convergence**: `ODE.painleveIAlpha`, `ODE.painleveIAlpha_pos`, `ODE.painleveIAlpha_succ`, `ODE.painleveIAlpha_succ_full`, `ODE.painleveIStokesConst`, `ODE.tendsto_painleveIAlpha_div_factorial_sq`, `ODE.painleveIStokesConst_pos`, `ODE.painleveIStokesConst_mem_Icc`, `ODE.not_summable_painleveIAlpha_mul_pow`.
- **Poincaré asymptotic expansions as $x \to +\infty$ and uniqueness**: `ODE.painleveIPosTerm`, `ODE.painleveINegTerm`, `ODE.painleveIPosTerm_zero`, `ODE.painleveIPosTerm_one`, `ODE.painleveINegTerm_zero`, `ODE.painleveINegTerm_one`, `ODE.HasPainleveIScaleExpansion`, `ODE.HasPainleveIPosExpansion`, `ODE.HasPainleveINegExpansion`, `ODE.HasPainleveIPosExpansion.tendsto_div_sqrt`, `ODE.HasPainleveINegExpansion.tendsto_div_sqrt`, `ODE.not_hasPainleveIPosExpansion_and_negExpansion`, `ODE.painleveIScaleExpansion_unique`.
- **Gamma-function duplication bridge**: `ODE.tendsto_gamma_two_mul_sub_half_div_factorial_sq`, `ODE.tendsto_painleveIAlpha_div_gamma_eq_stokes_div`, `ODE.stokesTargetConst_approx`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for foundational definitions for the first Painleve differential equation, movable double-pole blowup, formal asymptotic recurrence coefficients, and Stokes limit constant. (73 declarations; Boutroux 1913; Fokas, Mugan & Zhou 1992; Gromak, Laine & Shimomura 2002; Conte & Musette 2020)

**Sources**: [Iwasaki, Kimura, Shimomura & Yoshida 1991](https://doi.org/10.1007/978-3-322-90163-7), *From Gauss to Painlevé*; [Noumi 2004](https://doi.org/10.1090/mmono/223), *Painlevé Equations through Symmetry*; [Boutroux 1913](https://doi.org/10.24033/asens.661), *Recherches sur les transcendantes de M. Painlevé et l'étude asymptotique des équations différentielles du second ordre*; [Fokas, Mugan & Zhou 1992](https://doi.org/10.1088/0266-5611/8/5/006), *On the solvability of Painleve I, III and V*; [Gromak, Laine & Shimomura 2002](https://doi.org/10.1515/9783110198096), *Painlevé Differential Equations in the Complex Plane*; [Conte & Musette 2020](https://doi.org/10.1007/978-3-030-53340-3), *The Painlevé Handbook*


### Formal Asymptotic Truncations and Boutroux Coordinates for the First Painlevé Equation

`PaperLib.Analysis.PainleveI.FormalTruncation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PainleveI/FormalTruncation.lean) · 29 public theorems · 11 definitions · 893 lines

This module develops the formal asymptotic partial-sum algebra and Boutroux–Liouville coordinate transformation for the first Painlevé differential equation $y''(x) = 6 y(x)^2 - x$ on $(0, \infty)$:

1. **Unified formal asymptotic truncations and exact residual cancellation (`ODE.painleveIBranchTerm`, `ODE.painleveIFormalSum`, `ODE.painleveIFormalResidual`)**: unified positive/negative ($\sigma = \pm 1$) formal series partial sums $Y_N^\sigma(x)$ on $(0, \infty)$, exact cancellation of all powers $x^{(2 - 5m)/2}$ for $0 \le m \le N$ via the full convolutional recurrence `ODE.painleveIAlpha_succ_full`, and uniform $O(x^{-(5N + 3)/2})$ residual bounds on $[1, \infty)$ for all $N \in \mathbb{N}$.
2. **Boutroux–Liouville coordinate transformation (`ODE.boutrouxVar`, `ODE.boutrouxInv`, `ODE.isPainleveIOn_of_boutrouxEq`)**: the coordinate bijection $s = \frac{4}{5} \cdot 24^{1/4} x^{5/4}$ on $(0, \infty)$ and exact $C^2$ pullback from the normal-form second-order equation for $w(s)$ to $y(x) = Y_M^\sigma(x) + x^{-1/8} w(s(x))$.

**Main declarations**

- **Unified formal truncations and residuals**: `ODE.painleveIBranchTerm`, `ODE.painleveIFormalSum`, `ODE.painleveIFormalResidual`, `ODE.painleveIFormalResidual_eq`, `ODE.exists_abs_painleveIFormalResidual_le`, `ODE.exists_abs_painleveIFormalTail_le`.
- **Boutroux–Liouville coordinate transformation**: `ODE.boutrouxScale`, `ODE.boutrouxVar`, `ODE.boutrouxInv`, `ODE.boutrouxNonlinearRHS`, `ODE.boutrouxLinCoeff`, `ODE.boutrouxQuadCoeff`, `ODE.boutrouxForcing`, `ODE.boutrouxNonlinearRHS_eq_decomp`, `ODE.continuousOn_boutrouxCoeffs`, `ODE.exists_boutrouxCoeff_bounds`, `ODE.isPainleveIOn_of_boutrouxEq`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for formal asymptotic partial-sum truncations, exact residuals, and Boutroux-Liouville coordinate transformations for Painleve I. (29 declarations; Boutroux 1913; Boutroux 1914; Olde Daalhuis 2005; Costin & Dunne 2019)

**Sources**: [Its & Novokshenov 1986](https://doi.org/10.1007/bfb0076661), *The Isomonodromic Deformation Method in the Theory of Painlevé Equations*; [Van Assche 2017](https://doi.org/10.1017/9781108644860), *Orthogonal Polynomials and Painlevé Equations*; [Boutroux 1913](https://doi.org/10.24033/asens.661), *Recherches sur les transcendantes de M. Painlevé et l'étude asymptotique des équations différentielles du second ordre*; [Boutroux 1914](https://doi.org/10.24033/asens.672), *Recherches sur les transcendantes de M. Painlevé et l'étude asymptotique des équations différentielles du second ordre (suite)*; [Olde Daalhuis 2005](https://doi.org/10.1098/rspa.2005.1463), *Hyperasymptotics for nonlinear ODEs II. The first Painlevé equation and a second-order Riccati equation*; [Costin & Dunne 2019](https://doi.org/10.1088/1751-8121/ab477b), *Resurgent extrapolation: rebuilding a function from asymptotic data. Painlevé I*; [van Spaendonck & Vonk 2022](https://doi.org/10.1088/1751-8121/ac9e29), *Painlevé I and exact WKB: Stokes phenomenon for two-parameter transseries*


### Negative-Branch Oscillatory Volterra Contraction and Liouville Uniqueness

`PaperLib.Analysis.PainleveI.OscillatoryVolterra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PainleveI/OscillatoryVolterra.lean) · 2 public theorems · 1 definitions · 1,041 lines

This module constructs smooth real Painlevé I solutions realizing the negative (*tritronquée*) formal asymptotic series branch $Y^-(x) \sim -\sqrt{x / 6}$ as $x \to +\infty$ and establishes their eventual uniqueness:

1. **Order-$M$ oscillatory Volterra contraction (`ODE.exists_isPainleveIOn_negBranch_order`)**: for every truncation order $M \ge 1$, the one-sided oscillatory Volterra integral operator $$(\mathcal{V} g)(s) = \cos s \int_s^\infty (\sin t)\, g(t)\,dt
- \sin s \int_s^\infty (\cos t)\, g(t)\,dt$$ is a strict Banach contraction in the weighted norm $w(s) = s^{-(2M + 1/2)} u(s)$ on a right half-line $[S_M, \infty)$, yielding a classical Painlevé I solution $y_{-, M}$ on $(x_M, \infty)$ with $y_{-, M}(x) - Y_M^-(x) = O(x^{-(10M + 3)/4})$ and vanishing Liouville phase-space velocity.
2. **Liouville-energy uniqueness (`ODE.eventuallyEq_of_painleveINeg_decay`)**: any two classical Painlevé I solutions $y_1, y_2$ satisfying $y_i(x) + \sqrt{x / 6} = O(x^{-2})$ and $x^{-1/8}(y_1'(x) - y_2'(x)) \to 0$ as $x \to +\infty$ have a nondecreasing weighted Liouville energy $\Phi(x) = (u(x)^2 + v(x)^2) \exp(-\frac{4}{5} L x^{-5/4})$ tending to $0$ at $+\infty$, forcing $y_1 =ᶠ[\mathrm{atTop}] y_2$.

**Main declarations**

- `ODE.exists_isPainleveIOn_negBranch_order`: order-$M$ negative-branch Volterra existence with $O(x^{-(10M + 3)/4})$ remainder and Liouville derivative decay.
- `ODE.eventuallyEq_of_painleveINeg_decay`: Liouville-energy uniqueness along `atTop` on the negative branch.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for negative-branch oscillatory Volterra contraction and eventual uniqueness for real tritronquee solutions of Painleve I. (2 declarations; Boutroux 1914; Joshi & Kitaev 2001; Masoero 2010; Bertola & Tovbis 2013)

**Sources**: [Fokas, Its, Kapaev & Novokshenov 2006](https://doi.org/10.1090/surv/128), *Painlevé Transcendents*; [Conte & Musette 2020](https://doi.org/10.1007/978-3-030-53340-3), *The Painlevé Handbook*; [Boutroux 1914](https://doi.org/10.24033/asens.672), *Recherches sur les transcendantes de M. Painlevé et l'étude asymptotique des équations différentielles du second ordre (suite)*; [Joshi & Kitaev 2001](https://doi.org/10.1111/1467-9590.00187), *On Boutroux's Tritronquée Solutions of the First Painlevé Equation*; [Masoero 2010](https://doi.org/10.1088/1751-8113/43/9/095201), *Poles of integrále tritronquée and anharmonic oscillators. A WKB approach*; [Bertola & Tovbis 2013](https://doi.org/10.1002/cpa.21445), *Universality for the Focusing Nonlinear Schrödinger Equation at the Gradient Catastrophe Point: Rational Breathers and Poles of the Tritronquée Solution to Painlevé I*; [Lisovyy & Roussillon 2017](https://doi.org/10.1088/1751-8121/aa6e12), *On the connection problem for Painlevé I*


### Local Real-Analyticity of Solutions to the First Painlevé Equation

`PaperLib.Analysis.PainleveI.RealAnalyticity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PainleveI/RealAnalyticity.lean) · 2 public theorems · 2 definitions · 621 lines

Via Cauchy's method of majorants and local Grönwall energy uniqueness, every classical $C^2$ real solution $y$ of the first Painlevé differential equation $y''(x) = 6 y(x)^2 - x$ on an open subset $s \subseteq \mathbb{R}$ is real-analytic (`AnalyticOnNhd ℝ y s`) and hence analytic-smooth (`ContDiffOn ℝ ⊤ y s`).

**Main declarations**

- `ODE.IsPainleveIOn.analyticOnNhd`: local real-analyticity on open domains.
- `ODE.IsPainleveIOn.contDiffOn_top`: analytic smoothness (`ContDiffOn ℝ ⊤`) on open domains.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for local real-analyticity and smoothness of classical real solutions of the first Painleve equation via majorants and Gronwall uniqueness. (2 declarations; Boutroux 1913; Gromak, Laine & Shimomura 2002; Fokas, Mugan & Zhou 1992; Baldino, Schiappa, Schwick & Vega 2023)

**Sources**: [Iwasaki, Kimura, Shimomura & Yoshida 1991](https://doi.org/10.1007/978-3-322-90163-7), *From Gauss to Painlevé*; [John 1971](https://doi.org/10.1007/978-1-4615-9966-1), *Partial Differential Equations*; [Boutroux 1913](https://doi.org/10.24033/asens.661), *Recherches sur les transcendantes de M. Painlevé et l'étude asymptotique des équations différentielles du second ordre*; [Gromak, Laine & Shimomura 2002](https://doi.org/10.1515/9783110198096), *Painlevé Differential Equations in the Complex Plane*; [Fokas, Mugan & Zhou 1992](https://doi.org/10.1088/0266-5611/8/5/006), *On the solvability of Painleve I, III and V*; [Baldino, Schiappa, Schwick & Vega 2023](https://doi.org/10.4310/cntp.2023.v17.n2.a5), *Resurgent Stokes data for Painlevé equations and two-dimensional quantum (super) gravity*


### Boutroux Tronquée and Tritronquée Solutions and the Painlevé I Stokes Constant

`PaperLib.Analysis.PainleveI.Tritronquee` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PainleveI/Tritronquee.lean) · 11 public theorems · 0 definitions · 284 lines

This module proves Boutroux's real *tronquée* and *tritronquée* existence and full asymptotic expansion theorem (`ODE.boutroux_painleveI_tronquee_existence`) together with its half-line and movable-pole dichotomy consequences, as well as the exact Takei–Joshi–Kitaev–Kapaev Stokes constant (`ODE.takei_joshi_kitaev_painleveI_stokes`) and its asymptotic consequences for the first Painlevé differential equation $y''(x) = 6 y(x)^2 - x$:

1. **Boutroux tronquée and tritronquée existence** (`ODE.boutroux_painleveI_tronquee_existence`): both formal Painlevé I asymptotic series branches $\pm\sqrt{x / 6}$ as $x \to +\infty$ are realized by real-analytic (`ContDiffOn ℝ ω`) solutions of $y''(x) = 6 y(x)^2 - x$ on right half-lines $(x_0, \infty)$ (Boutroux 1913; Wasow 1965; Kapaev 1988; Joshi–Kitaev 2001; Costin–Huang–Tanveer 2014).
2. **Exact Painlevé I Stokes / formal-asymptotic constant** (`ODE.takei_joshi_kitaev_painleveI_stokes`): $$c_{\mathrm{PI}} = \lim_{n \to \infty} \frac{\alpha_n}{((n - 1)!)^2} = \frac{\sqrt{15}}{20 \pi^2}$$ established via isomonodromy / steepest-descent saddle-point analysis of Kapaev's Lax pair and the Cauchy dispersion relation (Kapaev 1988; Takei 1995; Kapaev–Kitaev 1993; Joshi–Kitaev 2001; Costin 1998; Garoufalidis–Lê–Mariño 2008; Aniceto–Schiappa–Vonk 2012).

**Main results**

- Boutroux existence theorems and half-line corollaries: `ODE.boutroux_painleveI_tronquee_existence`, `ODE.exists_painleveI_posExpansion`, `ODE.exists_painleveI_negExpansion`, `ODE.exists_painleveI_pos_and_neg_common_Ioi`, `ODE.not_exists_global_extension_of_posExpansion`, `ODE.not_exists_global_extension_of_negExpansion`.
- Exact Painlevé I Stokes constant and asymptotic consequences: `ODE.takei_joshi_kitaev_painleveI_stokes`, `ODE.tendsto_painleveIAlpha_div_factorial_sq_eq`, `ODE.tendsto_painleveIAlpha_div_gamma`, `ODE.painleveIStokesConst_approx`, `ODE.abs_painleveIStokesConst_sub_stokesTarget_le`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for Boutroux tronquée and tritronquée existence, full asymptotic expansions, and half-line movable-pole dichotomy for Painlevé I. (6 declarations; Boutroux 1913; Boutroux 1914; Joshi & Kitaev 2001; Kapaev 2004)
- *theorem, exact match* — Exact Painlevé I Stokes and formal-asymptotic limit constant c_PI = sqrt(15) / (20 * pi^2). (1 declaration; Kapaev & Kitaev 1993; Takei 1995; Costin 1998; Joshi & Kitaev 2001)
- *theorem, close match* — Corollaries giving factorial-squared and Euler Gamma-function asymptotics of the formal Painlevé I recurrence coefficients. (2 declarations; Costin 1998; Kapaev & Kitaev 1993; Joshi & Kitaev 2001; Garoufalidis, Its, Kapaev & Mariño 2011)
- *theorem, close match* — Corollary giving a quantitative numerical enclosure for the Painlevé I Stokes constant. (1 declaration; Costin 1998; Joshi & Kitaev 2001; Olde Daalhuis 2005; Garoufalidis, Its, Kapaev & Mariño 2011)

**Sources**: [Fokas, Its, Kapaev & Novokshenov 2006](https://doi.org/10.1090/surv/128), *Painlevé Transcendents*; [Costin 2008](https://doi.org/10.1201/9781420070323), *Asymptotics and Borel Summability*; [Boutroux 1913](https://doi.org/10.24033/asens.661), *Recherches sur les transcendantes de M. Painlevé et l'étude asymptotique des équations différentielles du second ordre*; [Boutroux 1914](https://doi.org/10.24033/asens.672), *Recherches sur les transcendantes de M. Painlevé et l'étude asymptotique des équations différentielles du second ordre (suite)*; [Joshi & Kitaev 2001](https://doi.org/10.1111/1467-9590.00187), *On Boutroux's Tritronquée Solutions of the First Painlevé Equation*; [Kapaev 2004](https://doi.org/10.1088/0305-4470/37/46/005), *Quasi-linear Stokes phenomenon for the Painlevé first equation*; [Gromak, Laine & Shimomura 2002](https://doi.org/10.1515/9783110198096), *Painlevé Differential Equations in the Complex Plane*; [Kapaev & Kitaev 1993](https://doi.org/10.1007/bf00777371), *Connection formulae for the first Painlevé transcendent in the complex domain*; Takei 1995, *On the connection formula for the first Painlevé equation — from the viewpoint of the exact WKB analysis*; [Costin 1998](https://doi.org/10.1215/s0012-7094-98-09311-5), *On Borel summation and Stokes phenomena for rank-1 nonlinear systems of ordinary differential equations*; …


