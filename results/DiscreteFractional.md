# Discrete Fractional

Area `PaperLib.Analysis.DiscreteFractional` of DeepMind's PaperLib: 14 modules, 550 public theorems, 61 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CaputoDifference` | 75 | Causal Discrete Convolution, Cesàro Fractional Sums, and Caputo Fractional Differences |
| `CesaroKernel` | 31 | Cesàro Kernels and Discrete Fractional Binomial Coefficients |
| `Defs` | 58 | Discrete Fractional Operators, Caputo Differences, and Volterra Map Stability |
| `DelayedBoundary` | 38 | Stability Boundary and Disk Zero-Freeness for Delayed Discrete Fractional Systems |
| `DelayedStability` | 28 | Resolvent, Variation of Constants, and Linearized Stability for Delayed Fractional Systems |
| `DeltaLaplace` | 24 | Discrete Ray Convolutions and Unit-Step Discrete Laplace Transforms |
| `DeltaMittagLeffler` | 16 | Discrete Delta Mittag-Leffler Functions and Kernel Recurrences |
| `Equivalence` | 10 | Chu–Vandermonde Convolution, Caputo–Volterra Equivalence, and Non-Periodicity |
| `FactorialPower` | 55 | Falling and Rising Factorial Powers, Discrete Rays, and Ray Sums |
| `LinearStability` | 44 | Linearized Asymptotic Stability of Discrete Fractional Volterra Equations |
| `MittagLeffler` | 75 | Discrete Nabla Mittag-Leffler Kernels and Atangana--Baleanu / Caputo--Fabrizio Operators |
| `NablaComposition` | 20 | Nabla Composition Laws, Riemann--Liouville Power Rules, and Cesàro Growth Bounds |
| `RiemannLiouville` | 42 | Discrete Fractional Sums and Riemann--Liouville / Caputo Differences |
| `ZTransform` | 34 | Unilateral Z-Transforms, Discrete Causal Convolutions, and Binomial Kernels |

### Causal Discrete Convolution, Cesàro Fractional Sums, and Caputo Fractional Differences

`PaperLib.Analysis.DiscreteFractional.CaputoDifference` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DiscreteFractional/CaputoDifference.lean) · 75 public theorems · 4 definitions · 802 lines

Develops the causal discrete fractional calculus on sequences `f : ℕ → E` taking values in any real module `E` (and any real vector space with negation for differences):

- `DiscreteFractional.discreteConv`: causal discrete convolution $(k * f)(n) = \sum_{j=0}^{n} k(n - j) \bullet f(j)$ with bilinearity, prefix congruence, Kronecker-delta identity, associativity, and scalar commutativity.
- `DiscreteFractional.cesaroFracSum`: Cesàro discrete fractional sum of arbitrary real order $\nu \in \mathbb{R}$, $$(I^\nu f)(n) = \sum_{j=0}^{n} k^\nu(n - j) \bullet f(j),$$ satisfying the exact semigroup law $I^\alpha(I^\beta f) = I^{\alpha + \beta} f$ for all $\alpha, \beta \in \mathbb{R}$, unconditional two-sided invertibility $I^{-\nu} \circ I^\nu = \mathrm{id} = I^\nu \circ I^{-\nu}$, Gamma-quotient reduction away from nonpositive integer poles, and continuous dependence on $\nu$ in topological vector spaces.
- `DiscreteFractional.caputoFracDiff`: left Caputo discrete fractional difference of real order $\nu \in \mathbb{R}$, $$(\Delta_C^\nu x)(n) = \bigl(I^{1 - \nu} (\Delta x)\bigr)(n) = \sum_{j=0}^{n} k^{1 - \nu}(n - j) \bullet (x(j + 1) - x(j)),$$ annihilating constants, reducing to the forward difference $\Delta x(n)$ at $\nu = 1$, to the telescoping increment $x(n + 1) - x(0)$ at $\nu = 0$, and to the classical Gamma-quotient formula for $\nu < 1$.
- `DiscreteFractional.shiftedFracSum`: the shifted Volterra sum $(J^\nu f)(0) = 0$, $(J^\nu f)(n + 1) = (I^\nu f)(n) = \sum_{j=1}^{n+1} k^\nu(n + 1 - j) \bullet f(j - 1)$, matching the Wu–Baleanu discrete fractional Volterra form, together with the forward-difference identity $\Delta(J^\nu f) = I^{\nu - 1} f$, the discrete fractional Fundamental Theorem of Calculus $J^\nu(\Delta_C^\nu x)(n) = x(n) - x(0)$, and the exact finite-horizon and global Caputo–Volterra equivalence theorems.

**Main declarations**

- `DiscreteFractional.discreteConv`, `DiscreteFractional.discreteConv_def`, `DiscreteFractional.discreteConv_eq_sum_antidiagonal`, `DiscreteFractional.discreteConv_zero`, `DiscreteFractional.discreteConv_zero_kernel`, `DiscreteFractional.discreteConv_zero_fun`, `DiscreteFractional.discreteConv_add_right`, `DiscreteFractional.discreteConv_add_left`, `DiscreteFractional.discreteConv_smul_right`, `DiscreteFractional.discreteConv_smul_left`, `DiscreteFractional.discreteConv_congr`, `DiscreteFractional.discreteConv_delta`, `DiscreteFractional.discreteConv_assoc`, `DiscreteFractional.discreteConv_comm_scalar`.
- `DiscreteFractional.cesaroFracSum`, `DiscreteFractional.cesaroFracSum_def`, `DiscreteFractional.cesaroFracSum_eq_discreteConv`, `DiscreteFractional.cesaroFracSum_at_zero`, `DiscreteFractional.cesaroFracSum_zero_order`, `DiscreteFractional.cesaroFracSum_one_order`, `DiscreteFractional.cesaroFracSum_zero_fun`, `DiscreteFractional.cesaroFracSum_add`, `DiscreteFractional.cesaroFracSum_smul`, `DiscreteFractional.cesaroFracSum_sub`, `DiscreteFractional.cesaroFracSum_neg`, `DiscreteFractional.cesaroFracSum_congr`, `DiscreteFractional.cesaroFracSum_eq_gamma_sum`, `DiscreteFractional.cesaroFracSum_eq_gamma_sum_of_pos`, `DiscreteFractional.cesaroFracSum_cesaroFracSum`, `DiscreteFractional.cesaroFracSum_succ_order`, `DiscreteFractional.cesaroFracSum_neg_leftInverse`, `DiscreteFractional.cesaroFracSum_neg_rightInverse`, `DiscreteFractional.cesaroFracSum_injective`, `DiscreteFractional.continuous_cesaroFracSum`.
- `DiscreteFractional.caputoFracDiff`, `DiscreteFractional.caputoFracDiff_def`, `DiscreteFractional.caputoFracDiff_eq_sum`, `DiscreteFractional.caputoFracDiff_const`, `DiscreteFractional.caputoFracDiff_zero_fun`, `DiscreteFractional.caputoFracDiff_at_zero`, `DiscreteFractional.caputoFracDiff_one`, `DiscreteFractional.caputoFracDiff_zero_order`, `DiscreteFractional.caputoFracDiff_add`, `DiscreteFractional.caputoFracDiff_sub`, `DiscreteFractional.caputoFracDiff_neg`, `DiscreteFractional.caputoFracDiff_smul`, `DiscreteFractional.caputoFracDiff_const_add`, `DiscreteFractional.caputoFracDiff_congr`, `DiscreteFractional.caputoFracDiff_eq_gamma_sum`, `DiscreteFractional.caputoFracDiff_eq_gamma_sum_of_lt_one`, `DiscreteFractional.continuous_caputoFracDiff`.
- `DiscreteFractional.shiftedFracSum`, `DiscreteFractional.shiftedFracSum_zero`, `DiscreteFractional.shiftedFracSum_succ`, `DiscreteFractional.shiftedFracSum_one`, `DiscreteFractional.shiftedFracSum_one_order`, `DiscreteFractional.shiftedFracSum_eq_sum_Icc`, `DiscreteFractional.shiftedFracSum_eq_gamma_sum`, `DiscreteFractional.shiftedFracSum_eq_gamma_sum_of_pos`, `DiscreteFractional.shiftedFracSum_zero_fun`, `DiscreteFractional.shiftedFracSum_add`, `DiscreteFractional.shiftedFracSum_smul`, `DiscreteFractional.shiftedFracSum_sub`, `DiscreteFractional.shiftedFracSum_neg`, `DiscreteFractional.shiftedFracSum_congr`, `DiscreteFractional.fwdDiff_shiftedFracSum`, `DiscreteFractional.caputoFracDiff_shiftedFracSum`, `DiscreteFractional.shiftedFracSum_caputoFracDiff`, `DiscreteFractional.caputoFracDiff_eq_iff_lt`, `DiscreteFractional.caputoFracDiff_eq_iff`, `DiscreteFractional.continuous_shiftedFracSum`.
- `DiscreteFractional.caputoFracDiff_natCast`, `DiscreteFractional.caputoFracDiff_half_sq_one`, `DiscreteFractional.caputoFracDiff_zero_sq_two`, `DiscreteFractional.shiftedFracSum_half_const_two`, `DiscreteFractional.caputoFracDiff_half_const_solution_witness`, `DiscreteFractional.gamma_caputo_at_one_ne_caputoFracDiff`: explicit evaluations, Volterra solution witness, and $\nu = 1$ pole-contrast witness.

**Literature-linked results**

- *theorem, close match* — Proved results on discrete delta and nabla Riemann-Liouville and Caputo fractional differences, discrete Mittag-Leffler kernels, and Z/Laplace stability theory in DiscreteFractional.CaputoDifference (Causal Discrete Convolution, Cesàro Fractional Sums, and Caputo Fractional Differences). (15 declarations; Atici & Eloe 2008; Abdeljawad 2011; Čermák, Győri & Nechvátal 2015)
- *theorem, close match* — Proved results on discrete delta and nabla Riemann-Liouville and Caputo fractional differences, discrete Mittag-Leffler kernels, and Z/Laplace stability theory in DiscreteFractional.CaputoDifference (Causal Discrete Convolution, Cesàro Fractional Sums, and Caputo Fractional Differences). (15 declarations; Atici & Eloe 2008; Abdeljawad 2011; Čermák, Győri & Nechvátal 2015)
- *theorem, close match* — Proved results on discrete delta and nabla Riemann-Liouville and Caputo fractional differences, discrete Mittag-Leffler kernels, and Z/Laplace stability theory in DiscreteFractional.CaputoDifference (Causal Discrete Convolution, Cesàro Fractional Sums, and Caputo Fractional Differences). (15 declarations; Atici & Eloe 2008; Abdeljawad 2011; Čermák, Győri & Nechvátal 2015)
- *theorem, close match* — Proved results on discrete delta and nabla Riemann-Liouville and Caputo fractional differences, discrete Mittag-Leffler kernels, and Z/Laplace stability theory in DiscreteFractional.CaputoDifference (Causal Discrete Convolution, Cesàro Fractional Sums, and Caputo Fractional Differences). (15 declarations; Atici & Eloe 2008; Abdeljawad 2011; Čermák, Győri & Nechvátal 2015)
- *theorem, close match* — Proved results on discrete delta and nabla Riemann-Liouville and Caputo fractional differences, discrete Mittag-Leffler kernels, and Z/Laplace stability theory in DiscreteFractional.CaputoDifference (Causal Discrete Convolution, Cesàro Fractional Sums, and Caputo Fractional Differences). (15 declarations; Atici & Eloe 2008; Abdeljawad 2011; Čermák, Győri & Nechvátal 2015)

**Sources**: [Goodrich & Peterson 2015](https://doi.org/10.1007/978-3-319-25562-0), *Discrete Fractional Calculus*; [Kilbas, Srivastava & Trujillo 2006](https://doi.org/10.1016/s0304-0208(06)x8001-5), *Theory and Applications of Fractional Differential Equations*; [Atici & Eloe 2008](https://doi.org/10.1090/s0002-9939-08-09626-3), *Initial value problems in discrete fractional calculus*; [Abdeljawad 2011](https://doi.org/10.1016/j.camwa.2011.03.036), *On Riemann and Caputo fractional differences*; [Čermák, Győri & Nechvátal 2015](https://doi.org/10.1515/fca-2015-0040), *On explicit stability conditions for a linear fractional difference system*


### Cesàro Kernels and Discrete Fractional Binomial Coefficients

`PaperLib.Analysis.DiscreteFractional.CesaroKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DiscreteFractional/CesaroKernel.lean) · 31 public theorems · 1 definitions · 387 lines

Defines the Cesàro kernel (discrete fractional binomial coefficient) `DiscreteFractional.cesaroKernel` of arbitrary real order $\nu \in \mathbb{R}$ and integer lag $j \in \mathbb{N}$ via the binomial-ring multichoose operation `Ring.multichoose ν j`. Unlike the naive Gamma-ratio formula $\Gamma(\nu + j) / (\Gamma(\nu)\,\Gamma(j + 1))$, which degenerates to $0$ at nonpositive integer orders $\nu \in -\mathbb{N}$ under totalized Gamma division by zero, defining `cesaroKernel` combinatorially via ascending Pochhammer polynomials preserves exact boundary behavior at every $\nu \in \mathbb{R}$, including the Kronecker identity $k^0(j) = \delta_{j, 0}$ and the backward-difference kernel $k^{-1}(j)$.

**Main declarations**

- `DiscreteFractional.cesaroKernel`, `DiscreteFractional.cesaroKernel_def`, `DiscreteFractional.cesaroKernel_apply`: Cesàro kernel $k^\nu(j) = \mathrm{multichoose}(\nu, j)$ and its definitional unfolding lemmas.
- `DiscreteFractional.cesaroKernel_zero_right`, `DiscreteFractional.cesaroKernel_one_right`, `DiscreteFractional.cesaroKernel_zero_left`, `DiscreteFractional.cesaroKernel_one_left`, `DiscreteFractional.cesaroKernel_neg_one`, `DiscreteFractional.cesaroKernel_two_left`, `DiscreteFractional.cesaroKernel_natCast_succ`, `DiscreteFractional.cesaroKernel_natCast`: exact closed-form evaluations at boundary lags and integer orders.
- `DiscreteFractional.cesaroKernel_eq_ascPochhammer`, `DiscreteFractional.cesaroKernel_eq_prod_range`, `DiscreteFractional.cesaroKernel_succ_right`, `DiscreteFractional.cesaroKernel_succ_succ`, `DiscreteFractional.cesaroKernel_succ_left`: Pochhammer closed form, ratio recurrence in $j$, Pascal relation, and cumulative-sum recurrence in $\nu$.
- `DiscreteFractional.cesaroKernel_pos`, `DiscreteFractional.cesaroKernel_nonneg`, `DiscreteFractional.one_le_cesaroKernel`, `DiscreteFractional.cesaroKernel_succ_le_of_le_one`, `DiscreteFractional.cesaroKernel_mono_left`: positivity, nonnegativity, and monotonicity regimes for $\nu \ge 0$.
- `DiscreteFractional.cesaroKernel_eq_gamma_div`, `DiscreteFractional.cesaroKernel_eq_gamma_div_of_pos`, `DiscreteFractional.cesaroKernel_eq_gammaChoose`, `DiscreteFractional.gamma_div_zero_zero_ne_cesaroKernel`, `DiscreteFractional.gamma_div_neg_one_one_ne_cesaroKernel`: exact Euler Gamma-ratio bridge away from nonpositive integer poles and sharp totalized-Gamma contrast witnesses.
- `DiscreteFractional.sum_antidiagonal_cesaroKernel`, `DiscreteFractional.sum_range_cesaroKernel_mul`, `DiscreteFractional.sum_range_cesaroKernel_neg_cancel`: unconditional Chu–Vandermonde Cauchy product / semigroup convolution identity for all $\alpha, \beta \in \mathbb{R}$.
- `DiscreteFractional.contDiff_cesaroKernel`, `DiscreteFractional.continuous_cesaroKernel`: $C^\infty$-smoothness and continuity in the fractional order $\nu \in \mathbb{R}$.

**Literature-linked results**

- *theorem, close match* — Proved results on discrete delta and nabla Riemann-Liouville and Caputo fractional differences, discrete Mittag-Leffler kernels, and Z/Laplace stability theory in DiscreteFractional.CesaroKernel (Cesàro Kernels and Discrete Fractional Binomial Coefficients). (15 declarations; Atici & Eloe 2008; Abdeljawad 2011; Čermák, Győri & Nechvátal 2015)
- *theorem, close match* — Proved results on discrete delta and nabla Riemann-Liouville and Caputo fractional differences, discrete Mittag-Leffler kernels, and Z/Laplace stability theory in DiscreteFractional.CesaroKernel (Cesàro Kernels and Discrete Fractional Binomial Coefficients). (15 declarations; Atici & Eloe 2008; Abdeljawad 2011; Čermák, Győri & Nechvátal 2015)
- *theorem, close match* — Proved results on discrete delta and nabla Riemann-Liouville and Caputo fractional differences, discrete Mittag-Leffler kernels, and Z/Laplace stability theory in DiscreteFractional.CesaroKernel (Cesàro Kernels and Discrete Fractional Binomial Coefficients). (1 declaration; Atici & Eloe 2008; Abdeljawad 2011; Čermák, Győri & Nechvátal 2015)

**Sources**: [Goodrich & Peterson 2015](https://doi.org/10.1007/978-3-319-25562-0), *Discrete Fractional Calculus*; [Kilbas, Srivastava & Trujillo 2006](https://doi.org/10.1016/s0304-0208(06)x8001-5), *Theory and Applications of Fractional Differential Equations*; [Atici & Eloe 2008](https://doi.org/10.1090/s0002-9939-08-09626-3), *Initial value problems in discrete fractional calculus*; [Abdeljawad 2011](https://doi.org/10.1016/j.camwa.2011.03.036), *On Riemann and Caputo fractional differences*; [Čermák, Győri & Nechvátal 2015](https://doi.org/10.1515/fca-2015-0040), *On explicit stability conditions for a linear fractional difference system*


### Discrete Fractional Operators, Caputo Differences, and Volterra Map Stability

`PaperLib.Analysis.DiscreteFractional.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DiscreteFractional/Defs.lean) · 58 public theorems · 18 definitions · 765 lines

Flags: 2 formalization caveats

Foundational definitions and algebraic APIs for discrete fractional calculus on shifted lattices $(h \mathbb{N})_a$ and $\mathbb{N}_a$:

1. **Shifted lattices and forward $h$-differences**: `DiscreteFractional.shiftedGrid`, `DiscreteFractional.shiftedNat`, `DiscreteFractional.forwardHDiff` ($\Delta_h x(t) = (x(t + h) - x(t)) / h$).
2. **Discrete fractional kernel, fractional sums, and Caputo-like fractional differences**: `DiscreteFractional.fracKernel` ($\frac{\Gamma(\beta + k)}{\Gamma(\beta)\Gamma(k + 1)}$), its identification with `Ring.multichoose`, `DiscreteFractional.discreteFracSum`, `DiscreteFractional.discreteFracSumOn`, `DiscreteFractional.caputoDiffOrder`, `DiscreteFractional.caputoDiff`, and `DiscreteFractional.caputoDiffOn`.
3. **Volterra summation difference equations and stability**: `DiscreteFractional.volterraMapOrbit`, `DiscreteFractional.volterraMapSol`, `DiscreteFractional.IsEquilibrium`, `DiscreteFractional.IsStable`, `DiscreteFractional.IsAsymptoticallyStable`, together with the delayed-feedback analogues `DiscreteFractional.delayedVolterraOrbit`, `DiscreteFractional.delayedVolterraSol`, `DiscreteFractional.IsDelayedStable`, and `DiscreteFractional.IsDelayedAsymptoticallyStable`.

**Main declarations**

- `DiscreteFractional.shiftedGrid`, `DiscreteFractional.shiftedNat`, `DiscreteFractional.forwardHDiff`.
- `DiscreteFractional.fracKernel`, `DiscreteFractional.fracKernel_eq_multichoose`, `DiscreteFractional.discreteFracSum`, `DiscreteFractional.discreteFracSumOn`, `DiscreteFractional.caputoDiffOrder`, `DiscreteFractional.caputoDiff`, `DiscreteFractional.caputoDiffOn`, `DiscreteFractional.caputoDiff_eq_sum_binomial`.
- `DiscreteFractional.volterraMapOrbit`, `DiscreteFractional.volterraMapSol`, `DiscreteFractional.volterraMapSol_iff_eq_volterraMapOrbit`.
- `DiscreteFractional.IsEquilibrium`, `DiscreteFractional.IsStable`, `DiscreteFractional.IsAsymptoticallyStable`.
- `DiscreteFractional.delayedVolterraOrbit`, `DiscreteFractional.delayedVolterraSol`, `DiscreteFractional.delayedVolterraSol_iff_eq_delayedVolterraOrbit`, `DiscreteFractional.IsDelayedStable`, `DiscreteFractional.IsDelayedAsymptoticallyStable`.

**Literature-linked results**

- *theorem, close match* — Proved results on discrete delta and nabla Riemann-Liouville and Caputo fractional differences, discrete Mittag-Leffler kernels, and Z/Laplace stability theory in DiscreteFractional.Defs (Discrete Fractional Operators, Caputo Differences, and Volterra Map Stability). (15 declarations; Atici & Eloe 2008; Abdeljawad 2011; Čermák, Győri & Nechvátal 2015)
- *theorem, close match* — Proved results on discrete delta and nabla Riemann-Liouville and Caputo fractional differences, discrete Mittag-Leffler kernels, and Z/Laplace stability theory in DiscreteFractional.Defs (Discrete Fractional Operators, Caputo Differences, and Volterra Map Stability). (15 declarations; Atici & Eloe 2008; Abdeljawad 2011; Čermák, Győri & Nechvátal 2015)
- *theorem, close match* — Proved results on discrete delta and nabla Riemann-Liouville and Caputo fractional differences, discrete Mittag-Leffler kernels, and Z/Laplace stability theory in DiscreteFractional.Defs (Discrete Fractional Operators, Caputo Differences, and Volterra Map Stability). (15 declarations; Atici & Eloe 2008; Abdeljawad 2011; Čermák, Győri & Nechvátal 2015)
- *theorem, close match* — Proved results on discrete delta and nabla Riemann-Liouville and Caputo fractional differences, discrete Mittag-Leffler kernels, and Z/Laplace stability theory in DiscreteFractional.Defs (Discrete Fractional Operators, Caputo Differences, and Volterra Map Stability). (13 declarations; Atici & Eloe 2008; Abdeljawad 2011; Čermák, Győri & Nechvátal 2015)

**Sources**: [Goodrich & Peterson 2015](https://doi.org/10.1007/978-3-319-25562-0), *Discrete Fractional Calculus*; [Kilbas, Srivastava & Trujillo 2006](https://doi.org/10.1016/s0304-0208(06)x8001-5), *Theory and Applications of Fractional Differential Equations*; [Atici & Eloe 2008](https://doi.org/10.1090/s0002-9939-08-09626-3), *Initial value problems in discrete fractional calculus*; [Abdeljawad 2011](https://doi.org/10.1016/j.camwa.2011.03.036), *On Riemann and Caputo fractional differences*; [Čermák, Győri & Nechvátal 2015](https://doi.org/10.1515/fca-2015-0040), *On explicit stability conditions for a linear fractional difference system*


### Stability Boundary and Disk Zero-Freeness for Delayed Discrete Fractional Systems

`PaperLib.Analysis.DiscreteFractional.DelayedBoundary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DiscreteFractional/DelayedBoundary.lean) · 38 public theorems · 5 definitions · 1,155 lines

Develops the parametric stability boundary curve, two-parameter stability region, and closed unit disk root-exclusion theory for scalar discrete fractional difference equations of order $0 < \alpha \le 1$ with a one-step linear delay term under standard Lean axioms:

1. **Parametric stability boundary curve**: definitions of `DiscreteFractional.delayedBoundaryB` and `DiscreteFractional.delayedBoundaryA`, cotangent and sine-quotient representations, positivity of the denominator angle on $(0, \pi)$, reflection symmetry under $t \mapsto 2\pi - t$, and closed-form reduction at integer order $\alpha = 1$.
2. **Monotonicity, endpoint limits, and curve bounds**: strict monotonicity of `DiscreteFractional.delayedBoundaryB` and strict antitonicity of `DiscreteFractional.delayedBoundaryA` on $(0, \pi)$, one-sided limits as $t \to 0^+$ and $t \to \pi^-$, order bijection onto $(1, 2/\alpha - 1)$ for $0 < \alpha < 1$, and strict separation between the lower line $1 - 2^\alpha(1 + b)$ and the upper parametric arc.
3. **Stability region and closed-disk zero-freeness**: definition of `DiscreteFractional.delayedCharSymbol` and `DiscreteFractional.delayedStabilityRegion`, slice characterizations at $b = 0$ and $\alpha = 1$, openness and connectedness of the stability region, exact unit-circle root characterization at $z = 1$, $z = -1$, and $z = e^{-i t}$, and zero-freeness of $(1 - b z)(1 - z)^\alpha - (a - 1) z$ on the closed unit disk $\{z \in \mathbb{C} \mid \|z\| \le 1\}$ throughout the stability region via Hurwitz's theorem.

**Public declarations** (extracted from source; the module docstring lists none)

`delayedBoundaryB`, `delayedBoundaryB_def`, `delayedBoundaryB_apply`, `delayedBoundaryA`, `delayedBoundaryA_def`, `delayedBoundaryA_apply`, `delayedBoundaryA_eq_cot`, `sin_delayedAngle_pos`, `delayedBoundaryB_eq_sin_div`, `delayedBoundaryA_eq_one_sub`, `delayedBoundaryB_two_pi_sub`, `delayedBoundaryA_two_pi_sub`, `delayedBoundaryB_one`, `delayedBoundaryA_one`, `one_lt_delayedBoundaryB`, `strictMonoOn_delayedBoundaryB`, `strictAntiOn_delayedBoundaryA`, `tendsto_delayedBoundaryB_nhdsWithin_zero`, `tendsto_delayedBoundaryB_nhdsWithin_pi`, `tendsto_delayedBoundaryA_nhdsWithin_zero`, `tendsto_delayedBoundaryA_nhdsWithin_pi`, `image_delayedBoundaryB_Ioo`, `bijOn_delayedBoundaryB`, `lower_lt_delayedBoundaryA`, `delayedBoundaryA_lt_one`, `delayedCharSymbol`, `delayedCharSymbol_def`, `delayedCharSymbol_apply`, `delayedCharSymbol_zero_right`, `delayedCharSymbol_at_zero`, `delayedStabilityRegion`, `delayedStabilityRegion_def`, `mem_delayedStabilityRegion_iff`, `zero_left_mem_delayedStabilityRegion_iff`, `mem_delayedStabilityRegion_one_iff`, `isOpen_delayedStabilityRegion`, `isConnected_delayedStabilityRegion`, `delayedCharSymbol_at_one_eq_zero_iff`, `delayedCharSymbol_at_neg_one_eq_zero_iff`, `delayedCharSymbol_exp_neg_mul_I_eq_zero` …

**Literature-linked results**

- *theorem, close match* — Proved results on discrete delta and nabla Riemann-Liouville and Caputo fractional differences, discrete Mittag-Leffler kernels, and Z/Laplace stability theory in DiscreteFractional.DelayedBoundary (Stability Boundary and Disk Zero-Freeness for Delayed Discrete Fractional Systems). (15 declarations; Čermák, Győri & Nechvátal 2015; Atici & Eloe 2008; Abdeljawad 2011)
- *theorem, close match* — Proved results on discrete delta and nabla Riemann-Liouville and Caputo fractional differences, discrete Mittag-Leffler kernels, and Z/Laplace stability theory in DiscreteFractional.DelayedBoundary (Stability Boundary and Disk Zero-Freeness for Delayed Discrete Fractional Systems). (15 declarations; Čermák, Győri & Nechvátal 2015; Atici & Eloe 2008; Abdeljawad 2011)
- *theorem, close match* — Proved results on discrete delta and nabla Riemann-Liouville and Caputo fractional differences, discrete Mittag-Leffler kernels, and Z/Laplace stability theory in DiscreteFractional.DelayedBoundary (Stability Boundary and Disk Zero-Freeness for Delayed Discrete Fractional Systems). (8 declarations; Čermák, Győri & Nechvátal 2015; Atici & Eloe 2008; Abdeljawad 2011)

**Sources**: [Goodrich & Peterson 2015](https://doi.org/10.1007/978-3-319-25562-0), *Discrete Fractional Calculus*; [Gorenflo, Kilbas, Mainardi & Rogosin 2014](https://doi.org/10.1007/978-3-662-43930-2), *Mittag-Leffler Functions, Related Topics and Applications*; [Čermák, Győri & Nechvátal 2015](https://doi.org/10.1515/fca-2015-0040), *On explicit stability conditions for a linear fractional difference system*; [Atici & Eloe 2008](https://doi.org/10.1090/s0002-9939-08-09626-3), *Initial value problems in discrete fractional calculus*; [Abdeljawad 2011](https://doi.org/10.1016/j.camwa.2011.03.036), *On Riemann and Caputo fractional differences*


### Resolvent, Variation of Constants, and Linearized Stability for Delayed Fractional Systems

`PaperLib.Analysis.DiscreteFractional.DelayedStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DiscreteFractional/DelayedStability.lean) · 28 public theorems · 3 definitions · 1,163 lines

Flags: 1 formalization caveat

Develops the causal $\ell^1(\mathbb{N})$ resolvent calculus, variation-of-constants formula, and linearized asymptotic stability theory for scalar discrete fractional Volterra equations of order $0 < \alpha \le 1$ with unit-step linear feedback delay under standard Lean axioms:

1. **Delayed characteristic coefficients and closed-disk power series**: `DiscreteFractional.delayedCharCoeff`, its reduction at $b = 0$ to `DiscreteFractional.volterraCharCoeff`, $\ell^1(\mathbb{N})$ absolute summability, and uniform closed-unit-disk power-series identity converging to `DiscreteFractional.delayedCharSymbol`.
2. **Causal $\ell^1(\mathbb{N})$ delayed resolvent via the Wiener algebra**: `DiscreteFractional.exists_delayed_causal_resolvent` and `DiscreteFractional.delayedResolventCoeff` on `DiscreteFractional.delayedStabilityRegion` via Wiener's $1/f$ theorem on `AddLpOneAlgebra ℤ` and Cauchy power series on the open unit disk.
3. **Delayed fundamental solution and variation of constants**: `DiscreteFractional.delayedLinearFund`, uniform $\ell^1(\mathbb{N})$ boundedness and decay to zero across all $0 < \alpha \le 1$, and `DiscreteFractional.delayed_variation_of_constants`.
4. **Linearized asymptotic stability and boundary sharpness**: `DiscreteFractional.delayedLinearOrbit_eq_mul_fund`, `DiscreteFractional.tendsto_delayedLinearOrbit_zero`, `DiscreteFractional.nonautonomous_delayed_asymptotically_stable`, `DiscreteFractional.isDelayedAsymptoticallyStable_zero_of_mem_delayedStabilityRegion`, and sharpness/stabilization witnesses at $(b, a) = (0, 1)$, $(\alpha, b, a) = (1, 1, 0)$ (period-6 oscillation), and $(\alpha, b, a) = (1/2, 1, -1)$.

**Public declarations** (extracted from source; the module docstring lists none)

`delayedCharCoeff`, `delayedCharCoeff_def`, `delayedCharCoeff_zero`, `delayedCharCoeff_one`, `delayedCharCoeff_of_two_le`, `delayedCharCoeff_zero_right`, `summable_abs_delayedCharCoeff`, `hasSum_delayedCharCoeff_mul_zpow`, `exists_delayed_causal_resolvent`, `delayedResolventCoeff`, `summable_norm_delayedResolventCoeff`, `sum_delayedChar_mul_resolvent`, `eq_delayedResolventCoeff_of_sum_delayedChar_mul`, `delayedResolventCoeff_zero`, `tsum_norm_delayedResolventCoeff_pos`, `delayedLinearFund`, `delayedLinearFund_def`, `delayedLinearFund_zero`, `abs_delayedLinearFund_le`, `delayedLinearFund_tendsto_zero`, `delayed_variation_of_constants`, `delayedLinearOrbit_eq_mul_fund`, `tendsto_delayedLinearOrbit_zero`, `nonautonomous_delayed_asymptotically_stable`, `isDelayedAsymptoticallyStable_zero_of_mem_delayedStabilityRegion`, `isDelayedStable_id_zero_gain`, `not_isDelayedAsymptoticallyStable_id_zero_gain`, `delayedVolterraOrbit_one_one_zero_periodic`, `isDelayedStable_one_one_const_zero`, `not_isDelayedAsymptoticallyStable_one_one_const_zero`, `isDelayedAsymptoticallyStable_neg_id_add_sq_half_one`

**Literature-linked results**

- *theorem, close match* — Proved results on discrete delta and nabla Riemann-Liouville and Caputo fractional differences, discrete Mittag-Leffler kernels, and Z/Laplace stability theory in DiscreteFractional.DelayedStability (Resolvent, Variation of Constants, and Linearized Stability for Delayed Fractional Systems). (15 declarations; Čermák, Győri & Nechvátal 2015; Atici & Eloe 2008; Abdeljawad 2011)
- *theorem, close match* — Proved results on discrete delta and nabla Riemann-Liouville and Caputo fractional differences, discrete Mittag-Leffler kernels, and Z/Laplace stability theory in DiscreteFractional.DelayedStability (Resolvent, Variation of Constants, and Linearized Stability for Delayed Fractional Systems). (12 declarations; Čermák, Győri & Nechvátal 2015; Atici & Eloe 2008; Abdeljawad 2011)

**Sources**: [Goodrich & Peterson 2015](https://doi.org/10.1007/978-3-319-25562-0), *Discrete Fractional Calculus*; [Gorenflo, Kilbas, Mainardi & Rogosin 2014](https://doi.org/10.1007/978-3-662-43930-2), *Mittag-Leffler Functions, Related Topics and Applications*; [Čermák, Győri & Nechvátal 2015](https://doi.org/10.1515/fca-2015-0040), *On explicit stability conditions for a linear fractional difference system*; [Atici & Eloe 2008](https://doi.org/10.1090/s0002-9939-08-09626-3), *Initial value problems in discrete fractional calculus*; [Abdeljawad 2011](https://doi.org/10.1016/j.camwa.2011.03.036), *On Riemann and Caputo fractional differences*


### Discrete Ray Convolutions and Unit-Step Discrete Laplace Transforms

`PaperLib.Analysis.DiscreteFractional.DeltaLaplace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DiscreteFractional/DeltaLaplace.lean) · 24 public theorems · 2 definitions · 830 lines

This module develops finite ray convolutions, the unit-step discrete time-scale Laplace transform on real rays, and its operational laws for falling factorial powers and delta Riemann--Liouville fractional differences under standard Lean axioms:

1. **Discrete ray convolution (`DiscreteFractional.rayConv`)**: finite ray convolution `(f *_{t₀} g)(t) = ∑_{s = t₀}^t f(t - s + t₀) g(s)` with vanishing below `t₀`, natural-step summation, and ray congruence.
2. **Discrete Laplace transform (`DiscreteFractional.discreteLaplace`)**: unit-step Laplace transform `R_{t₀}(f)(s) = ∑' k : ℕ, (1 / (s + 1)) ^ (t₀ + k + 1) * f(t₀ + k)` with ray congruence, linearity, finite-prefix peeling, and shift scaling.
3. **Falling-power, convolution, and Riemann--Liouville transform laws**: binomial-series evaluation `DiscreteFractional.discreteLaplace_fallingPow`, Mertens Cauchy-product convolution theorem `DiscreteFractional.discreteLaplace_rayConv`, multichoose expansions `DiscreteFractional.deltaFracSum_eq_sum_multichoose` and `DiscreteFractional.deltaRLDiff_eq_sum_multichoose`, and the Riemann--Liouville fractional difference Laplace law `DiscreteFractional.discreteLaplace_deltaRLDiff`.

**Main declarations**

- `DiscreteFractional.rayConv`, `DiscreteFractional.rayConv_def`, `DiscreteFractional.rayConv_of_lt`, `DiscreteFractional.rayConv_add_natCast`, `DiscreteFractional.rayConv_congr`, `DiscreteFractional.rayConv_congr_of_mem_discreteRay`: finite discrete ray convolution and congruence properties.
- `DiscreteFractional.discreteLaplace`, `DiscreteFractional.discreteLaplace_def`, `DiscreteFractional.discreteLaplace_congr`, `DiscreteFractional.discreteLaplace_zero`, `DiscreteFractional.discreteLaplace_add`, `DiscreteFractional.discreteLaplace_sub`, `DiscreteFractional.discreteLaplace_smul`, `DiscreteFractional.discreteLaplace_shift_nat`, `DiscreteFractional.discreteLaplace_add_one`, `DiscreteFractional.discreteLaplace_comp_add`: discrete Laplace transform and operational identities.
- `DiscreteFractional.summable_discreteLaplace_fallingPow`, `DiscreteFractional.discreteLaplace_fallingPow`: Laplace transform of falling factorial powers.
- `DiscreteFractional.summable_discreteLaplace_rayConv`, `DiscreteFractional.discreteLaplace_rayConv`: discrete convolution theorem.
- `DiscreteFractional.deltaFracSum_eq_sum_multichoose`, `DiscreteFractional.deltaRLDiff_eq_sum_multichoose`, `DiscreteFractional.summable_norm_discreteLaplace_deltaRLDiff`, `DiscreteFractional.summable_discreteLaplace_deltaRLDiff`, `DiscreteFractional.discreteLaplace_deltaRLDiff`: multichoose expansions and Riemann--Liouville fractional-difference Laplace transform.
- `DiscreteFractional.discreteLaplace_fallingPow_one_witness`: positive evaluation check.

**Literature-linked results**

- *theorem, close match* — Proved results on discrete delta and nabla Riemann-Liouville and Caputo fractional differences, discrete Mittag-Leffler kernels, and Z/Laplace stability theory in DiscreteFractional.DeltaLaplace (Discrete Ray Convolutions and Unit-Step Discrete Laplace Transforms). (15 declarations; Atici & Eloe 2008; Abdeljawad 2011; Čermák, Győri & Nechvátal 2015)
- *theorem, close match* — Proved results on discrete delta and nabla Riemann-Liouville and Caputo fractional differences, discrete Mittag-Leffler kernels, and Z/Laplace stability theory in DiscreteFractional.DeltaLaplace (Discrete Ray Convolutions and Unit-Step Discrete Laplace Transforms). (9 declarations; Atici & Eloe 2008; Abdeljawad 2011; Čermák, Győri & Nechvátal 2015)

**Sources**: [Goodrich & Peterson 2015](https://doi.org/10.1007/978-3-319-25562-0), *Discrete Fractional Calculus*; [Kilbas, Srivastava & Trujillo 2006](https://doi.org/10.1016/s0304-0208(06)x8001-5), *Theory and Applications of Fractional Differential Equations*; [Atici & Eloe 2008](https://doi.org/10.1090/s0002-9939-08-09626-3), *Initial value problems in discrete fractional calculus*; [Abdeljawad 2011](https://doi.org/10.1016/j.camwa.2011.03.036), *On Riemann and Caputo fractional differences*; [Čermák, Győri & Nechvátal 2015](https://doi.org/10.1515/fca-2015-0040), *On explicit stability conditions for a linear fractional difference system*


### Discrete Delta Mittag-Leffler Functions and Kernel Recurrences

`PaperLib.Analysis.DiscreteFractional.DeltaMittagLeffler` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DiscreteFractional/DeltaMittagLeffler.lean) · 16 public theorems · 1 definitions · 489 lines

This module develops two-parameter discrete delta Mittag-Leffler kernels, forward differences of falling factorial powers across Gamma poles, and Chu--Vandermonde discrete kernel recurrences under standard Lean axioms:

1. **Discrete delta Mittag-Leffler function (`Real.discreteDeltaML`)**: defined by `∑' k : ℕ, lam ^ k * fallingPow (x + α * k + β - 1) (α * k + β - 1) / Gamma (α * k + β)`, with its unconditional shift identity `Real.discreteDeltaML_eq_discreteNablaML` to `Real.discreteNablaML`, closed-form evaluations at `lam = 0`, `x = -1`, `x = 0`, and `x = 1`, termwise summability for `0 ≤ α, 0 < β, |lam| < 1` and for general `0 < α, β : ℝ, |lam| < 1` via tail splitting, and divergence for `0 < α, 1 < |lam|`.
2. **Forward difference of falling powers (`Real.fwdDiff_fallingPow`)**: unit-step forward difference law `Δ_t (t^{(υ)}) = υ t^{(υ - 1)}` valid whenever `Γ(t + 1) ≠ 0`, covering all denominator Gamma-pole regimes.
3. **Multichoose expansion and Chu--Vandermonde kernel recurrence**: natural-argument series representation `Real.discreteDeltaML_eq_tsum_multichoose` and telescoping discrete kernel identity `Real.sum_sub_mul_discreteDeltaML_eq`.
4. **Witnesses and sharpness**: concrete evaluations and pole, radius, and parameter-order sharpness counterexamples.

**Main declarations**

- `Real.discreteDeltaML`, `Real.discreteDeltaML_def`, `Real.discreteDeltaML_eq_discreteNablaML`, `Real.discreteDeltaML_zero_lam`, `Real.discreteDeltaML_at_neg_one`, `Real.discreteDeltaML_at_zero`, `Real.discreteDeltaML_at_one`, `Real.summable_discreteDeltaML_term_of_nonneg`, `Real.summable_discreteDeltaML_term`, `Real.not_summable_discreteDeltaML_of_one_lt_abs`: discrete delta Mittag-Leffler kernel, evaluations, summability, and divergence.
- `Real.fwdDiff_fallingPow`: unit-step forward difference of `x ↦ fallingPow x υ`.
- `Real.discreteDeltaML_eq_tsum_multichoose`, `Real.sum_sub_mul_discreteDeltaML_eq`: multichoose power-series representation and Chu--Vandermonde kernel recurrence.
- `Real.discreteDeltaML_one_half_witness`, `Real.not_summable_discreteDeltaML_two_witness`, `Real.fwdDiff_fallingPow_pole_ne`, `Real.not_sum_sub_mul_discreteDeltaML_eq_of_lt`: positive evaluations and hypothesis-sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Proved results on discrete delta and nabla Riemann-Liouville and Caputo fractional differences, discrete Mittag-Leffler kernels, and Z/Laplace stability theory in DiscreteFractional.DeltaMittagLeffler (Discrete Delta Mittag-Leffler Functions and Kernel Recurrences). (15 declarations; Čermák, Győri & Nechvátal 2015; Atici & Eloe 2008; Abdeljawad 2011)
- *theorem, close match* — Proved results on discrete delta and nabla Riemann-Liouville and Caputo fractional differences, discrete Mittag-Leffler kernels, and Z/Laplace stability theory in DiscreteFractional.DeltaMittagLeffler (Discrete Delta Mittag-Leffler Functions and Kernel Recurrences). (1 declaration; Čermák, Győri & Nechvátal 2015; Atici & Eloe 2008; Abdeljawad 2011)

**Sources**: [Goodrich & Peterson 2015](https://doi.org/10.1007/978-3-319-25562-0), *Discrete Fractional Calculus*; [Gorenflo, Kilbas, Mainardi & Rogosin 2014](https://doi.org/10.1007/978-3-662-43930-2), *Mittag-Leffler Functions, Related Topics and Applications*; [Čermák, Győri & Nechvátal 2015](https://doi.org/10.1515/fca-2015-0040), *On explicit stability conditions for a linear fractional difference system*; [Atici & Eloe 2008](https://doi.org/10.1090/s0002-9939-08-09626-3), *Initial value problems in discrete fractional calculus*; [Abdeljawad 2011](https://doi.org/10.1016/j.camwa.2011.03.036), *On Riemann and Caputo fractional differences*


### Chu–Vandermonde Convolution, Caputo–Volterra Equivalence, and Non-Periodicity

`PaperLib.Analysis.DiscreteFractional.Equivalence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DiscreteFractional/Equivalence.lean) · 10 public theorems · 0 definitions · 809 lines

Establishes the fundamental structural theorems of discrete fractional difference calculus:

1. **Chu–Vandermonde kernel convolution**: $$\sum_{k=0}^n \frac{\Gamma(\alpha + k)}{\Gamma(\alpha)\,\Gamma(k + 1)} \frac{\Gamma(\beta + n - k)}{\Gamma(\beta)\,\Gamma(n - k + 1)} = \frac{\Gamma(\alpha + \beta + n)}{\Gamma(\alpha + \beta)\,\Gamma(n + 1)}$$ for all $\alpha, \beta > 0$ and $n \in \mathbb{N}$ (and its complementary unit sum at $\beta = 1 - \alpha$).
2. **Caputo–Volterra equivalence (`DiscreteFractional.caputoDiff_eq_iff_volterraMapSol`)**: for $0 < \alpha \le 1$, the Caputo-like fractional difference equation $\Delta^\alpha x(t) = f(x(t + \alpha - 1)) - x(t + \alpha - 1)$ ($t \in \mathbb{N}_{1-\alpha}$) is equivalent to the Volterra summation equation $x(t) = x(0) + \sum_{j=1}^t \frac{\Gamma(t - j + \alpha)}{\Gamma(\alpha)\,\Gamma(t - j + 1)} (f(x(j - 1)) - x(j - 1))$.
3. **Integer-order specialization and non-existence of non-constant exact periodic orbits**: at $\alpha = 1$, `DiscreteFractional.volterraMapSol 1 f x` reduces to $x(t + 1) = f(x(t))$, whereas for $0 < \alpha < 1$, every exact $T$-periodic solution ($T \ge 1$) of `DiscreteFractional.volterraMapSol α f x` is constant.

**Main declarations**

- `DiscreteFractional.sum_multichoose_mul_multichoose`, `DiscreteFractional.sum_fracKernel_mul_fracKernel`, `DiscreteFractional.sum_fracKernel_mul_compl`.
- `DiscreteFractional.caputoDiff_eq_iff_volterra_forcing`, `DiscreteFractional.caputoDiff_eq_iff_volterraMapSol`, `DiscreteFractional.caputoDiffOn_eq_iff_volterraMapSol`.
- `DiscreteFractional.volterraMapSol_one_iff`, `DiscreteFractional.volterraMapOrbit_one_eq_iterate`, `DiscreteFractional.eq_const_of_periodic_volterraMapSol`.

**Literature-linked results**

- *theorem, close match* — Proved results on discrete delta and nabla Riemann-Liouville and Caputo fractional differences, discrete Mittag-Leffler kernels, and Z/Laplace stability theory in DiscreteFractional.Equivalence (Chu-Vandermonde Convolution, Caputo-Volterra Equivalence, and Non-Periodicity). (10 declarations; Atici & Eloe 2008; Abdeljawad 2011; Čermák, Győri & Nechvátal 2015)

**Sources**: [Goodrich & Peterson 2015](https://doi.org/10.1007/978-3-319-25562-0), *Discrete Fractional Calculus*; [Kilbas, Srivastava & Trujillo 2006](https://doi.org/10.1016/s0304-0208(06)x8001-5), *Theory and Applications of Fractional Differential Equations*; [Atici & Eloe 2008](https://doi.org/10.1090/s0002-9939-08-09626-3), *Initial value problems in discrete fractional calculus*; [Abdeljawad 2011](https://doi.org/10.1016/j.camwa.2011.03.036), *On Riemann and Caputo fractional differences*; [Čermák, Győri & Nechvátal 2015](https://doi.org/10.1515/fca-2015-0040), *On explicit stability conditions for a linear fractional difference system*


### Falling and Rising Factorial Powers, Discrete Rays, and Ray Sums

`PaperLib.Analysis.DiscreteFractional.FactorialPower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DiscreteFractional/FactorialPower.lean) · 55 public theorems · 4 definitions · 643 lines

Flags: 3 formalization caveats

This module develops foundational infrastructure for discrete fractional calculus on unit-stepped real rays:

1. **Real falling and rising factorial powers (`Real.fallingPow`, `Real.risingPow`)**: defined as ratios of real Gamma values, with evaluation at zero and one away from poles, reflection identities between rising and falling powers, identifications with generalized multiset coefficients `Ring.multichoose`, a general Chu--Vandermonde identity for `Ring.multichoose` over binomial commutative rings, and Gamma-ratio Chu--Vandermonde convolutions.
2. **Discrete rays and finite ray sums (`DiscreteFractional.discreteRay`, `DiscreteFractional.raySum`)**: unit-stepped forward rays `x₀ + ℕ`, finite ray sums over `[a, b] ∩ (a + ℕ)`, shift and boundary-peeling identities, telescoping laws for `backwardDiff 1` and `fwdDiff 1`, fundamental theorem identities for ray sums, shift bridges between iterated forward and backward differences, and the backward discrete Leibniz rule for parameter-dependent ray sums.

**Main declarations**

- `Real.fallingPow`, `Real.risingPow`, `Real.fallingPow_def`, `Real.risingPow_def`, `Real.fallingPow_zero`, `Real.risingPow_zero`, `Real.fallingPow_one`, `Real.risingPow_one`, `Real.risingPow_eq_fallingPow`, `Real.fallingPow_eq_risingPow`: real factorial power functions and basic identities.
- `Real.risingPow_natCast_sub_one_div_Gamma`, `Real.fallingPow_add_natCast_div_Gamma`: bridges from normalized Gamma-ratio factorial powers to `Ring.multichoose`.
- `Ring.multichoose_add`, `Ring.multichoose_add_eq_sum_range`: Chu--Vandermonde identity for `Ring.multichoose` over commutative binomial rings.
- `Real.sum_risingPow_div_Gamma_mul`, `Real.sum_fallingPow_div_Gamma_mul`: Gamma-ratio Chu--Vandermonde convolution identities.
- `DiscreteFractional.discreteRay`, `DiscreteFractional.discreteRay_def`, `DiscreteFractional.mem_discreteRay_iff`, `DiscreteFractional.self_mem_discreteRay`, `DiscreteFractional.add_natCast_mem_discreteRay`, `DiscreteFractional.add_one_mem_discreteRay`, `DiscreteFractional.sub_one_mem_discreteRay_of_mem_succ`, `DiscreteFractional.discreteRay_add_one_subset`, `DiscreteFractional.discreteRay_add_natCast_subset`, `DiscreteFractional.add_mem_discreteRay_add_iff`, `DiscreteFractional.sub_mem_discreteRay_iff`, `DiscreteFractional.eq_add_natCast_of_mem_discreteRay`, `DiscreteFractional.le_of_mem_discreteRay`: unit-stepped discrete time-scale rays.
- `DiscreteFractional.raySum`, `DiscreteFractional.raySum_def`, `DiscreteFractional.raySum_of_le`, `DiscreteFractional.raySum_of_lt`, `DiscreteFractional.raySum_self`, `DiscreteFractional.raySum_congr`, `DiscreteFractional.raySum_zero`, `DiscreteFractional.raySum_add`, `DiscreteFractional.raySum_sub`, `DiscreteFractional.raySum_neg`, `DiscreteFractional.raySum_smul`, `DiscreteFractional.raySum_const_mul`, `DiscreteFractional.raySum_mul_const`, `DiscreteFractional.raySum_add_natCast`, `DiscreteFractional.raySum_shift`, `DiscreteFractional.raySum_add_one_sub`, `DiscreteFractional.raySum_sub_pred`: finite ray sums and linearity/boundary API.
- `DiscreteFractional.raySum_backwardDiff_eq_sub`, `DiscreteFractional.raySum_fwdDiff_eq_sub`, `DiscreteFractional.backwardDiff_raySum_eq_self`, `DiscreteFractional.fwdDiff_raySum_eq_self`, `DiscreteFractional.fwdDiff_iter_sub_eq_backwardDiff_iter`, `DiscreteFractional.fwdDiff_iter_eq_backwardDiff_iter_add`, `DiscreteFractional.backwardDiff_raySum_leibniz`: telescoping, fundamental difference-sum identities, iterated difference bridges, and the backward discrete Leibniz rule.
- `Real.risingPow_one_half_eq`, `Real.risingPow_zero_eq_zero`, `Real.fallingPow_neg_one_zero`, `DiscreteFractional.raySum_backwardDiff_sq_witness`, `DiscreteFractional.raySum_backwardDiff_off_ray_ne`, `DiscreteFractional.backwardDiff_raySum_zero_ne`: positive evaluation witnesses, pole behavior, and off-ray failure witnesses.

**Literature-linked results**

- *theorem, close match* — Proved results on discrete delta and nabla Riemann-Liouville and Caputo fractional differences, discrete Mittag-Leffler kernels, and Z/Laplace stability theory in DiscreteFractional.FactorialPower (Falling and Rising Factorial Powers, Discrete Rays, and Ray Sums). (15 declarations; Atici & Eloe 2008; Abdeljawad 2011; Čermák, Győri & Nechvátal 2015)
- *theorem, close match* — Proved results on discrete delta and nabla Riemann-Liouville and Caputo fractional differences, discrete Mittag-Leffler kernels, and Z/Laplace stability theory in DiscreteFractional.FactorialPower (Falling and Rising Factorial Powers, Discrete Rays, and Ray Sums). (15 declarations; Atici & Eloe 2008; Abdeljawad 2011; Čermák, Győri & Nechvátal 2015)
- *theorem, close match* — Proved results on discrete delta and nabla Riemann-Liouville and Caputo fractional differences, discrete Mittag-Leffler kernels, and Z/Laplace stability theory in DiscreteFractional.FactorialPower (Falling and Rising Factorial Powers, Discrete Rays, and Ray Sums). (15 declarations; Atici & Eloe 2008; Abdeljawad 2011; Čermák, Győri & Nechvátal 2015)
- *theorem, close match* — Proved results on discrete delta and nabla Riemann-Liouville and Caputo fractional differences, discrete Mittag-Leffler kernels, and Z/Laplace stability theory in DiscreteFractional.FactorialPower (Falling and Rising Factorial Powers, Discrete Rays, and Ray Sums). (10 declarations; Atici & Eloe 2008; Abdeljawad 2011; Čermák, Győri & Nechvátal 2015)

**Sources**: [Goodrich & Peterson 2015](https://doi.org/10.1007/978-3-319-25562-0), *Discrete Fractional Calculus*; [Kilbas, Srivastava & Trujillo 2006](https://doi.org/10.1016/s0304-0208(06)x8001-5), *Theory and Applications of Fractional Differential Equations*; [Atici & Eloe 2008](https://doi.org/10.1090/s0002-9939-08-09626-3), *Initial value problems in discrete fractional calculus*; [Abdeljawad 2011](https://doi.org/10.1016/j.camwa.2011.03.036), *On Riemann and Caputo fractional differences*; [Čermák, Győri & Nechvátal 2015](https://doi.org/10.1515/fca-2015-0040), *On explicit stability conditions for a linear fractional difference system*


### Linearized Asymptotic Stability of Discrete Fractional Volterra Equations

`PaperLib.Analysis.DiscreteFractional.LinearStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DiscreteFractional/LinearStability.lean) · 44 public theorems · 5 definitions · 1,479 lines

Flags: 1 formalization caveat

Develops the linear and linearized asymptotic stability theory for discrete Caputo and Volterra fractional difference equations of order $0 < \alpha \le 1$ under standard Lean axioms:

1. **Linear Volterra difference equations**: `DiscreteFractional.linearVolterraOrbit`, `DiscreteFractional.linearVolterraSol`, homogeneity in the initial value, and reduction to geometric powers $a^t x_0$ at $\alpha = 1$.
2. **Binomial characteristic kernels and disk zero-freeness**: properties of $b_k = \mathrm{multichoose}(-\alpha, k)$ and $c_k = \mathrm{volterraCharCoeff}(\alpha, a, k)$, partial-sum identity $\sum_{k=0}^N b_k = \mathrm{multichoose}(1 - \alpha, N) \to 0$, uniform power-series identity $\sum_{k=0}^\infty b_k z^k = (1 - z)^\alpha$ on $|z| \le 1$, and zero-freeness of $(1 - z)^\alpha - (a - 1)z$ on $|z| \le 1$ for $1 - 2^\alpha < a < 1$.
3. **Causal $\ell^1(\mathbb{N})$ resolvent via the Wiener algebra**: construction of `DiscreteFractional.volterraResolventCoeff` via Wiener's $1/f$ theorem on `AddLpOneAlgebra ℤ` and Cauchy power series on the open unit disk, causal convolution inversion `DiscreteFractional.sum_volterraChar_mul_resolvent`, and the fundamental solution `DiscreteFractional.linearVolterraFund` with uniform boundedness and decay to zero.
4. **Variation of constants and stability theorems**: `DiscreteFractional.volterra_variation_of_constants`, linear decay `DiscreteFractional.linearVolterraOrbit_tendsto_zero`, nonautonomous small-perturbation asymptotic stability `DiscreteFractional.nonautonomous_volterra_asymptotically_stable`, first-approximation asymptotic stability `DiscreteFractional.isAsymptoticallyStable_of_deriv_mem_Ioo`, boundedness for bounded maps `DiscreteFractional.volterraMapSol_bounded_of_map_bounded`, and boundary sharpness witnesses at $a = 1$ and $a = 1 - 2^1 = -1$.

**Public declarations** (extracted from source; the module docstring lists none)

`linearVolterraOrbit`, `linearVolterraOrbit_def`, `linearVolterraOrbit_zero`, `linearVolterraOrbit_succ`, `linearVolterraOrbit_eq_mul_self`, `linearVolterraOrbit_one_eq_pow_mul`, `linearVolterraSol`, `linearVolterraSol_def`, `linearVolterraSol_iff_eq`, `linearVolterraSol_linearVolterraOrbit`, `linearVolterraSol_iff_forall_eq`, `volterraCharCoeff`, `volterraCharCoeff_def`, `volterraCharCoeff_zero`, `volterraCharCoeff_one`, `volterraCharCoeff_of_two_le`, `multichoose_succ_right`, `multichoose_neg_nonpos_of_pos`, `multichoose_one_sub_nonneg`, `multichoose_one_sub_le_one`, `sum_multichoose_neg_eq`, `tendsto_multichoose_one_sub_zero`, `summable_abs_multichoose_neg`, `summable_abs_volterraCharCoeff`, `hasSum_multichoose_neg_mul_zpow`, `hasSum_volterraCharCoeff_mul_zpow`, `one_sub_cpow_sub_ne_zero_of_norm_le_one`, `exists_causal_resolvent`, `volterraResolventCoeff`, `summable_norm_volterraResolventCoeff`, `sum_volterraChar_mul_resolvent`, `volterraResolventCoeff_zero`, `tsum_norm_volterraResolventCoeff_pos`, `linearVolterraFund`, `linearVolterraFund_def`, `linearVolterraFund_zero`, `abs_linearVolterraFund_le`, `linearVolterraFund_tendsto_zero`, `volterra_variation_of_constants`, `linearVolterraFund_eq_linearVolterraOrbit_one` …

**Literature-linked results**

- *theorem, close match* — Proved results on discrete delta and nabla Riemann-Liouville and Caputo fractional differences, discrete Mittag-Leffler kernels, and Z/Laplace stability theory in DiscreteFractional.LinearStability (Linearized Asymptotic Stability of Discrete Fractional Volterra Equations). (15 declarations; Čermák, Győri & Nechvátal 2015; Atici & Eloe 2008; Abdeljawad 2011)
- *theorem, close match* — Proved results on discrete delta and nabla Riemann-Liouville and Caputo fractional differences, discrete Mittag-Leffler kernels, and Z/Laplace stability theory in DiscreteFractional.LinearStability (Linearized Asymptotic Stability of Discrete Fractional Volterra Equations). (15 declarations; Čermák, Győri & Nechvátal 2015; Atici & Eloe 2008; Abdeljawad 2011)
- *theorem, close match* — Proved results on discrete delta and nabla Riemann-Liouville and Caputo fractional differences, discrete Mittag-Leffler kernels, and Z/Laplace stability theory in DiscreteFractional.LinearStability (Linearized Asymptotic Stability of Discrete Fractional Volterra Equations). (14 declarations; Čermák, Győri & Nechvátal 2015; Atici & Eloe 2008; Abdeljawad 2011)

**Sources**: [Goodrich & Peterson 2015](https://doi.org/10.1007/978-3-319-25562-0), *Discrete Fractional Calculus*; [Gorenflo, Kilbas, Mainardi & Rogosin 2014](https://doi.org/10.1007/978-3-662-43930-2), *Mittag-Leffler Functions, Related Topics and Applications*; [Čermák, Győri & Nechvátal 2015](https://doi.org/10.1515/fca-2015-0040), *On explicit stability conditions for a linear fractional difference system*; [Atici & Eloe 2008](https://doi.org/10.1090/s0002-9939-08-09626-3), *Initial value problems in discrete fractional calculus*; [Abdeljawad 2011](https://doi.org/10.1016/j.camwa.2011.03.036), *On Riemann and Caputo fractional differences*


### Discrete Nabla Mittag-Leffler Kernels and Atangana--Baleanu / Caputo--Fabrizio Operators

`PaperLib.Analysis.DiscreteFractional.MittagLeffler` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DiscreteFractional/MittagLeffler.lean) · 75 public theorems · 8 definitions · 1,032 lines

This module develops discrete nabla Mittag-Leffler kernels and nonsingular-kernel discrete fractional operators on unit-stepped real rays:

1. **Discrete nabla Mittag-Leffler functions (`Real.discreteNablaML`, `Real.discreteNablaMLOne`)**: defined by the power series `∑' k : ℕ, lam ^ k * risingPow t (α * k + β - 1) / Gamma (α * k + β)`, with `lam = 0`, `t = 0`, `t = 1`, and `α = 0` specializations, termwise summability on `(n + 1)` for `0 ≤ α`, `0 < β`, and `|lam| < 1`, and the AB parameter radius bound `|-(α / (1 - α))| < 1` on `[0, 1 / 2)`.
2. **Fractional sum parameter-shift identity (`DiscreteFractional.nablaFracSum_discreteNablaML`)**: applying `nablaFracSum x₀ ν` along `discreteRay (x₀ + 1)` shifts the second parameter from `β` to `β + ν`.
3. **Discrete nabla Atangana--Baleanu and Caputo--Fabrizio operators**: definitions, `_def` lemmas, congruence, linearity, boundary vanishing, and Riemann--Liouville/Caputo bridges for `DiscreteFractional.nablaABSum`, `DiscreteFractional.nablaABRDiff`, `DiscreteFractional.nablaABCDiff`, `DiscreteFractional.nablaCFSum`, `DiscreteFractional.nablaCFRDiff`, and `DiscreteFractional.nablaCFCDiff`.
4. **Witnesses and sharpness checks**: closed-form evaluations at `α = 0, lam = 1 / 2`, divergence at `|lam| = 1` and at the AB threshold `α = 1 / 2`, and off-ray failure of the parameter-shift identity.

**Main declarations**

- `Real.discreteNablaML`, `Real.discreteNablaMLOne`, `Real.discreteNablaML_def`, `Real.discreteNablaMLOne_def`: two- and one-parameter discrete nabla Mittag-Leffler functions.
- `Real.summable_discreteNablaML_term`, `Real.discreteNablaML_zero_lam`, `Real.discreteNablaMLOne_zero_lam`, `Real.discreteNablaML_at_zero`, `Real.discreteNablaML_at_one`, `Real.discreteNablaML_at_one_eq_inv`, `Real.discreteNablaMLOne_at_one`, `Real.discreteNablaMLOne_zero_alpha_natCast`, `Real.abs_div_one_sub_lt_one_of_mem_Ico`: summability, specializations, and AB parameter bound.
- `DiscreteFractional.nablaFracSum_discreteNablaML`, `DiscreteFractional.nablaFracSum_discreteNablaMLOne`: fractional sum parameter-shift law.
- `DiscreteFractional.nablaABSum`, `DiscreteFractional.nablaABRDiff`, `DiscreteFractional.nablaABCDiff`, `DiscreteFractional.nablaCFSum`, `DiscreteFractional.nablaCFRDiff`, `DiscreteFractional.nablaCFCDiff`, with `_def`, `_congr`, linearity, boundary, and Riemann--Liouville/Caputo relation theorems.
- `Real.discreteNablaMLOne_zero_alpha_half_witness`, `Real.not_summable_discreteNablaML_at_one_unit`, `Real.not_summable_discreteNablaMLOne_at_half`, `DiscreteFractional.nablaABSum_const_one_witness`, `DiscreteFractional.nablaFracSum_discreteNablaML_off_ray_ne`: positive evaluation and sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Proved results on discrete delta and nabla Riemann-Liouville and Caputo fractional differences, discrete Mittag-Leffler kernels, and Z/Laplace stability theory in DiscreteFractional.MittagLeffler (Discrete Nabla Mittag-Leffler Kernels and Atangana--Baleanu / Caputo--Fabrizio Operators). (15 declarations; Čermák, Győri & Nechvátal 2015; Atici & Eloe 2008; Abdeljawad 2011)
- *theorem, close match* — Proved results on discrete delta and nabla Riemann-Liouville and Caputo fractional differences, discrete Mittag-Leffler kernels, and Z/Laplace stability theory in DiscreteFractional.MittagLeffler (Discrete Nabla Mittag-Leffler Kernels and Atangana--Baleanu / Caputo--Fabrizio Operators). (15 declarations; Čermák, Győri & Nechvátal 2015; Atici & Eloe 2008; Abdeljawad 2011)
- *theorem, close match* — Proved results on discrete delta and nabla Riemann-Liouville and Caputo fractional differences, discrete Mittag-Leffler kernels, and Z/Laplace stability theory in DiscreteFractional.MittagLeffler (Discrete Nabla Mittag-Leffler Kernels and Atangana--Baleanu / Caputo--Fabrizio Operators). (15 declarations; Čermák, Győri & Nechvátal 2015; Atici & Eloe 2008; Abdeljawad 2011)
- *theorem, close match* — Proved results on discrete delta and nabla Riemann-Liouville and Caputo fractional differences, discrete Mittag-Leffler kernels, and Z/Laplace stability theory in DiscreteFractional.MittagLeffler (Discrete Nabla Mittag-Leffler Kernels and Atangana--Baleanu / Caputo--Fabrizio Operators). (15 declarations; Čermák, Győri & Nechvátal 2015; Atici & Eloe 2008; Abdeljawad 2011)
- *theorem, close match* — Proved results on discrete delta and nabla Riemann-Liouville and Caputo fractional differences, discrete Mittag-Leffler kernels, and Z/Laplace stability theory in DiscreteFractional.MittagLeffler (Discrete Nabla Mittag-Leffler Kernels and Atangana--Baleanu / Caputo--Fabrizio Operators). (15 declarations; Čermák, Győri & Nechvátal 2015; Atici & Eloe 2008; Abdeljawad 2011)

**Sources**: [Goodrich & Peterson 2015](https://doi.org/10.1007/978-3-319-25562-0), *Discrete Fractional Calculus*; [Gorenflo, Kilbas, Mainardi & Rogosin 2014](https://doi.org/10.1007/978-3-662-43930-2), *Mittag-Leffler Functions, Related Topics and Applications*; [Čermák, Győri & Nechvátal 2015](https://doi.org/10.1515/fca-2015-0040), *On explicit stability conditions for a linear fractional difference system*; [Atici & Eloe 2008](https://doi.org/10.1090/s0002-9939-08-09626-3), *Initial value problems in discrete fractional calculus*; [Abdeljawad 2011](https://doi.org/10.1016/j.camwa.2011.03.036), *On Riemann and Caputo fractional differences*


### Nabla Composition Laws, Riemann--Liouville Power Rules, and Cesàro Growth Bounds

`PaperLib.Analysis.DiscreteFractional.NablaComposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DiscreteFractional/NablaComposition.lean) · 20 public theorems · 0 definitions · 589 lines

This module extends `PaperLib.Analysis.DiscreteFractional` with polynomial growth bounds for the Cesàro kernel, the Cesàro-convolution representation of nabla fractional sums and low-order Riemann--Liouville fractional differences, the nabla fractional sum semigroup law, rising-factorial power rules and kernel annihilation for the nabla Riemann--Liouville difference, and the right- and left-inversion formulas relating `nablaFracSum` and `nablaRLDiff`.

**Main declarations**

- `DiscreteFractional.cesaroKernel_linear_le`: positivity and polynomial growth bound in `k` for `cesaroKernel (α * k + β) n` when `0 ≤ α` and `0 < β`.
- `DiscreteFractional.nablaFracSum_eq_sum_cesaroKernel`: finite causal Cesàro-convolution expansion of `nablaFracSum x₀ α y ((x₀ + 1) + n)` whenever `Real.Gamma α ≠ 0`.
- `DiscreteFractional.nablaFracSum_nablaFracSum_of_Gamma_ne_zero`, `DiscreteFractional.nablaFracSum_nablaFracSum`, `DiscreteFractional.nablaFracSum_nablaFracSum_of_le`: nabla fractional sum semigroup law under nonvanishing Gamma conditions on `discreteRay (x₀ + 1)`, for `α, β > 0` on `discreteRay x₀`, and boundary vanishing for `x ≤ x₀`.
- `DiscreteFractional.nablaRLDiff_of_le`, `DiscreteFractional.nablaRLDiff_eq_sum_cesaroKernel`, `DiscreteFractional.nablaRLDiff_eq_raySum_risingPow`, `DiscreteFractional.nablaRLDiff_eq_nablaFracSum_neg`: boundary vanishing, unconditional Cesàro-kernel expansion for `0 ≤ α < 1`, and rising-factorial ray-sum representation for `0 < α < 1`.
- `DiscreteFractional.nablaRLDiff_risingPow_div_Gamma_eq_cesaroKernel`, `DiscreteFractional.nablaRLDiff_risingPow_div_Gamma`, `DiscreteFractional.nablaRLDiff_risingPow_div_Gamma_self`, `DiscreteFractional.nablaRLDiff_risingPow_div_Gamma_self_eq_zero`: Riemann--Liouville nabla power rules and kernel annihilation on `discreteRay (x₀ + 2)`.
- `DiscreteFractional.nablaFracSum_nablaRLDiff`, `DiscreteFractional.nablaRLDiff_nablaFracSum`, `DiscreteFractional.nablaRLDiff_nablaRLDiff`: fractional Fundamental Theorem / inversion identities and Riemann--Liouville difference composition for `0 ≤ α + β < 1`.
- `DiscreteFractional.nablaRLDiff_risingPow_at_one_witness`, `DiscreteFractional.nablaFracSum_nablaRLDiff_witness`, `DiscreteFractional.nablaFracSum_nablaFracSum_off_ray_ne`, `DiscreteFractional.nablaRLDiff_zero_ne_raySum_risingPow`: explicit evaluation and sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Proved results on discrete delta and nabla Riemann-Liouville and Caputo fractional differences, discrete Mittag-Leffler kernels, and Z/Laplace stability theory in DiscreteFractional.NablaComposition (Nabla Composition Laws, Riemann--Liouville Power Rules, and Cesàro Growth Bounds). (15 declarations; Atici & Eloe 2008; Abdeljawad 2011; Čermák, Győri & Nechvátal 2015)
- *theorem, close match* — Proved results on discrete delta and nabla Riemann-Liouville and Caputo fractional differences, discrete Mittag-Leffler kernels, and Z/Laplace stability theory in DiscreteFractional.NablaComposition (Nabla Composition Laws, Riemann--Liouville Power Rules, and Cesàro Growth Bounds). (5 declarations; Atici & Eloe 2008; Abdeljawad 2011; Čermák, Győri & Nechvátal 2015)

**Sources**: [Goodrich & Peterson 2015](https://doi.org/10.1007/978-3-319-25562-0), *Discrete Fractional Calculus*; [Kilbas, Srivastava & Trujillo 2006](https://doi.org/10.1016/s0304-0208(06)x8001-5), *Theory and Applications of Fractional Differential Equations*; [Atici & Eloe 2008](https://doi.org/10.1090/s0002-9939-08-09626-3), *Initial value problems in discrete fractional calculus*; [Abdeljawad 2011](https://doi.org/10.1016/j.camwa.2011.03.036), *On Riemann and Caputo fractional differences*; [Čermák, Győri & Nechvátal 2015](https://doi.org/10.1515/fca-2015-0040), *On explicit stability conditions for a linear fractional difference system*


### Discrete Fractional Sums and Riemann--Liouville / Caputo Differences

`PaperLib.Analysis.DiscreteFractional.RiemannLiouville` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DiscreteFractional/RiemannLiouville.lean) · 42 public theorems · 6 definitions · 569 lines

This module develops discrete fractional sums and differences on unit-stepped real rays:

1. **Discrete fractional sums and differences**: definitions of the delta and nabla fractional sums `DiscreteFractional.deltaFracSum`, `DiscreteFractional.nablaFracSum`, the Riemann--Liouville fractional differences `DiscreteFractional.deltaRLDiff`, `DiscreteFractional.nablaRLDiff`, and the Caputo fractional differences `DiscreteFractional.deltaCaputoDiff`, `DiscreteFractional.nablaCaputoDiff`, together with their order-`< 1` specializations, boundary vanishing, congruence, linearity, and integer-order evaluation laws.
2. **Fractional power rules**: the nabla and delta fractional sum power rules for normalized rising and falling factorial powers (`DiscreteFractional.nablaFracSum_risingPow_div_Gamma_of_Gamma_ne_zero`, `DiscreteFractional.nablaFracSum_risingPow_div_Gamma`, `DiscreteFractional.deltaFracSum_fallingPow_div_Gamma_of_Gamma_ne_zero`, `DiscreteFractional.deltaFracSum_fallingPow_div_Gamma`), proved from the Gamma-ratio Chu--Vandermonde identities.
3. **Dual identities**: Abdeljawad's shift bridges relating delta fractional sums and Riemann--Liouville differences at `x₀ + 1` to nabla fractional sums and differences at `x₀` (`DiscreteFractional.deltaFracSum_add_eq_nablaFracSum`, `DiscreteFractional.deltaRLDiff_sub_eq_nablaRLDiff`).
4. **Witnesses and sharpness checks**: positive evaluation of the half-order nabla fractional sum of the constant function `1`, pole-guard sharpness for the nabla power rule at `μ = -1`, and basepoint-matching sharpness for the delta power rule.

**Main declarations**

- `DiscreteFractional.deltaFracSum`, `DiscreteFractional.nablaFracSum`, `DiscreteFractional.deltaRLDiff`, `DiscreteFractional.nablaRLDiff`, `DiscreteFractional.deltaCaputoDiff`, `DiscreteFractional.nablaCaputoDiff`, `DiscreteFractional.deltaFracSum_def`, `DiscreteFractional.nablaFracSum_def`, `DiscreteFractional.deltaRLDiff_def`, `DiscreteFractional.nablaRLDiff_def`, `DiscreteFractional.deltaCaputoDiff_def`, `DiscreteFractional.nablaCaputoDiff_def`: discrete delta and nabla fractional sums and Riemann--Liouville / Caputo differences.
- `DiscreteFractional.deltaRLDiff_eq_fwdDiff_deltaFracSum`, `DiscreteFractional.nablaRLDiff_eq_backwardDiff_nablaFracSum`, `DiscreteFractional.deltaCaputoDiff_eq_deltaFracSum_fwdDiff`, `DiscreteFractional.nablaCaputoDiff_eq_nablaFracSum_backwardDiff`: order `0 ≤ α < 1` specializations.
- `DiscreteFractional.nablaFracSum_self`, `DiscreteFractional.nablaFracSum_of_le`, `DiscreteFractional.deltaFracSum_of_lt`, `DiscreteFractional.nablaFracSum_congr`, `DiscreteFractional.deltaFracSum_congr`, `DiscreteFractional.nablaFracSum_zero`, `DiscreteFractional.deltaFracSum_zero`, `DiscreteFractional.nablaFracSum_add`, `DiscreteFractional.nablaFracSum_sub`, `DiscreteFractional.nablaFracSum_smul`, `DiscreteFractional.deltaFracSum_add`, `DiscreteFractional.deltaFracSum_sub`, `DiscreteFractional.deltaFracSum_smul`, `DiscreteFractional.nablaRLDiff_add`, `DiscreteFractional.nablaRLDiff_smul`, `DiscreteFractional.nablaCaputoDiff_add`, `DiscreteFractional.nablaCaputoDiff_smul`, `DiscreteFractional.nablaFracSum_one`, `DiscreteFractional.deltaFracSum_one`, `DiscreteFractional.nablaRLDiff_zero`, `DiscreteFractional.deltaRLDiff_zero`, `DiscreteFractional.nablaCaputoDiff_zero`, `DiscreteFractional.deltaCaputoDiff_zero`: boundary, congruence, linearity, and integer-order evaluation laws.
- `DiscreteFractional.nablaFracSum_risingPow_div_Gamma_of_Gamma_ne_zero`, `DiscreteFractional.nablaFracSum_risingPow_div_Gamma`, `DiscreteFractional.deltaFracSum_fallingPow_div_Gamma_of_Gamma_ne_zero`, `DiscreteFractional.deltaFracSum_fallingPow_div_Gamma`: fractional sum power rules for rising and falling factorial powers.
- `DiscreteFractional.deltaFracSum_add_eq_nablaFracSum`, `DiscreteFractional.deltaRLDiff_sub_eq_nablaRLDiff`: delta--nabla dual identities.
- `DiscreteFractional.nablaFracSum_const_one_witness`, `DiscreteFractional.not_nablaFracSum_risingPow_power_rule_at_pole`, `DiscreteFractional.deltaFracSum_basepoint_mismatch_ne`: positive evaluation and sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Proved results on discrete delta and nabla Riemann-Liouville and Caputo fractional differences, discrete Mittag-Leffler kernels, and Z/Laplace stability theory in DiscreteFractional.RiemannLiouville (Discrete Fractional Sums and Riemann--Liouville / Caputo Differences). (15 declarations; Atici & Eloe 2008; Abdeljawad 2011; Čermák, Győri & Nechvátal 2015)
- *theorem, close match* — Proved results on discrete delta and nabla Riemann-Liouville and Caputo fractional differences, discrete Mittag-Leffler kernels, and Z/Laplace stability theory in DiscreteFractional.RiemannLiouville (Discrete Fractional Sums and Riemann--Liouville / Caputo Differences). (15 declarations; Atici & Eloe 2008; Abdeljawad 2011; Čermák, Győri & Nechvátal 2015)
- *theorem, close match* — Proved results on discrete delta and nabla Riemann-Liouville and Caputo fractional differences, discrete Mittag-Leffler kernels, and Z/Laplace stability theory in DiscreteFractional.RiemannLiouville (Discrete Fractional Sums and Riemann--Liouville / Caputo Differences). (12 declarations; Atici & Eloe 2008; Abdeljawad 2011; Čermák, Győri & Nechvátal 2015)

**Sources**: [Goodrich & Peterson 2015](https://doi.org/10.1007/978-3-319-25562-0), *Discrete Fractional Calculus*; [Kilbas, Srivastava & Trujillo 2006](https://doi.org/10.1016/s0304-0208(06)x8001-5), *Theory and Applications of Fractional Differential Equations*; [Atici & Eloe 2008](https://doi.org/10.1090/s0002-9939-08-09626-3), *Initial value problems in discrete fractional calculus*; [Abdeljawad 2011](https://doi.org/10.1016/j.camwa.2011.03.036), *On Riemann and Caputo fractional differences*; [Čermák, Győri & Nechvátal 2015](https://doi.org/10.1515/fca-2015-0040), *On explicit stability conditions for a linear fractional difference system*


### Unilateral Z-Transforms, Discrete Causal Convolutions, and Binomial Kernels

`PaperLib.Analysis.DiscreteFractional.ZTransform` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DiscreteFractional/ZTransform.lean) · 34 public theorems · 4 definitions · 474 lines

Flags: 1 formalization caveat

This module develops the unilateral Z-transform $Z[y](z) = \sum_{k=0}^\infty y(k) z^{-k}$ for complex sequences $y : \mathbb{N} \to \mathbb{C}$, together with the discrete causal convolution $(\phi * x)(n) = \sum_{s=0}^n \phi(n - s) x(s)$ and exact algebraic/analytic formulas for iterated forward differences and generalized binomial kernels:

1. **Unilateral Z-transform (`Complex.zTransform`, `Complex.HasAbsZTransform`)**: linearity, scaling, forward-shift identity $Z[y(\cdot + 1)](z) = z (Z[y](z) - y(0))$, and existence under boundedness assumptions for $|z| > 1$.
2. **Discrete causal convolution (`Complex.discreteConv`)**: commutativity $(\phi * x)(n) = (x * \phi)(n)$, zero laws, and the Cauchy-product convolution theorem `Complex.zTransform_discreteConv` under absolute convergence.
3. **Iterated forward differences (`fwdDiff 1`)**: binomial expansion `(fwdDiff (1 : ℕ))^[k] x n`, preservation of absolute Z-transform summability, and the exact Z-transform identity `Complex.zTransform_fwdDiff_iter`: $$Z[\Delta^k x](z) = (z - 1)^k Z[x](z) - z \sum_{j=0}^{k-1} (z - 1)^{k - j - 1} \Delta^j x(0).$$
4. **Generalized binomial kernels (`Complex.discreteBinomKernel`)**: the binomial kernel $\tilde{\phi}_\mu(n) = \bigl(\!\binom{\mu}{n}\!\bigr)$, its Gamma-ratio evaluation $\Gamma(n + \mu) / (\Gamma(\mu) \Gamma(n + 1))$, absolute summability for $|z| > 1$, and exact Z-transform $Z[\tilde{\phi}_\mu](z) = (z / (z - 1))^\mu$.
5. **Non-vacuity and sharpness witnesses**: geometric sequence Z-transform witness and absolute-summability failure at $z = 1$.

**Main declarations**

- `Complex.zTransform`, `Complex.HasAbsZTransform`, `Complex.zTransform_def`, `Complex.hasAbsZTransform_def`, `Complex.zTransform_zero`, `Complex.zTransform_add`, `Complex.zTransform_const_mul`, `Complex.zTransform_sub`, `Complex.zTransform_shift`, `Complex.hasAbsZTransform_of_norm_le_const`.
- `Complex.discreteConv`, `Complex.discreteConv_def`, `Complex.discreteConv_comm`, `Complex.discreteConv_zero_left`, `Complex.discreteConv_zero_right`, `Complex.hasAbsZTransform_discreteConv`, `Complex.zTransform_discreteConv`.
- `Complex.fwdDiff_nat_eq_sum_choose`, `Complex.hasAbsZTransform_fwdDiff_iter`, `Complex.zTransform_fwdDiff_one`, `Complex.zTransform_fwdDiff_iter`.
- `Complex.discreteBinomKernel`, `Complex.discreteBinomKernel_def`, `Complex.discreteBinomKernel_zero`, `Complex.discreteBinomKernel_eq_gamma_div`, `Complex.hasAbsZTransform_discreteBinomKernel`, `Complex.zTransform_discreteBinomKernel`.
- `Complex.zTransform_geom_witness`, `Complex.not_hasAbsZTransform_const_one_at_one`.

**Literature-linked results**

- *theorem, close match* — Proved results on discrete delta and nabla Riemann-Liouville and Caputo fractional differences, discrete Mittag-Leffler kernels, and Z/Laplace stability theory in DiscreteFractional.ZTransform (Unilateral Z-Transforms, Discrete Causal Convolutions, and Binomial Kernels). (15 declarations; Atici & Eloe 2008; Abdeljawad 2011; Čermák, Győri & Nechvátal 2015)
- *theorem, close match* — Proved results on discrete delta and nabla Riemann-Liouville and Caputo fractional differences, discrete Mittag-Leffler kernels, and Z/Laplace stability theory in DiscreteFractional.ZTransform (Unilateral Z-Transforms, Discrete Causal Convolutions, and Binomial Kernels). (15 declarations; Atici & Eloe 2008; Abdeljawad 2011; Čermák, Győri & Nechvátal 2015)
- *theorem, close match* — Proved results on discrete delta and nabla Riemann-Liouville and Caputo fractional differences, discrete Mittag-Leffler kernels, and Z/Laplace stability theory in DiscreteFractional.ZTransform (Unilateral Z-Transforms, Discrete Causal Convolutions, and Binomial Kernels). (4 declarations; Atici & Eloe 2008; Abdeljawad 2011; Čermák, Győri & Nechvátal 2015)

**Sources**: [Goodrich & Peterson 2015](https://doi.org/10.1007/978-3-319-25562-0), *Discrete Fractional Calculus*; [Kilbas, Srivastava & Trujillo 2006](https://doi.org/10.1016/s0304-0208(06)x8001-5), *Theory and Applications of Fractional Differential Equations*; [Atici & Eloe 2008](https://doi.org/10.1090/s0002-9939-08-09626-3), *Initial value problems in discrete fractional calculus*; [Abdeljawad 2011](https://doi.org/10.1016/j.camwa.2011.03.036), *On Riemann and Caputo fractional differences*; [Čermák, Győri & Nechvátal 2015](https://doi.org/10.1515/fca-2015-0040), *On explicit stability conditions for a linear fractional difference system*


