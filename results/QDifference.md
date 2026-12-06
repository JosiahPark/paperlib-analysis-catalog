# q-Difference

Area `PaperLib.Analysis.QDifference` of DeepMind's PaperLib: 14 modules, 373 public theorems, 83 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BorelContinuation` | 2 | Sectorial Analytic Continuation and $q$-Exponential Growth for Pure-Slope Operators |
| `ClassicalLimit` | 15 | Classical $q = 1 + \varepsilon \to 1$ Differential Limits for Quadratic $q$-Difference Equations |
| `ConvergentSeries` | 48 | Convergent Power Series $\mathbb{C}\{x\}$ and Meromorphic Laurent Germs $\mathbb{C}[x^{-1}]\{x\}$ |
| `GaugeTransform` | 47 | Three-Term $q$-Difference Equations, Matrix Lax Elimination, and Gauge Transformations |
| `HeunODE` | 37 | Second-Order Linear ODEs and the Heun Differential Equation Hierarchy |
| `LaplaceAcceleration` | 5 | Analytic Properties and Acceleration of Zhang's $q$-Laplace Transform |
| `Multisummability` | 5 | Analytic Multisummability of Formal Solutions to Linear $q$-Difference Equations |
| `NewtonPolygon` | 58 | Newton Polygons and Integer Slopes for $q$-Difference Operators |
| `NonpositiveSlope` | 10 | Slope-Shift Automorphism and Nonpositive-Slope Convergence for $q$-Difference Operators |
| `Operator` | 54 | Linear $q$-Difference Operator Rings and Rescaling Automorphisms |
| `PureSlopeBorel` | 11 | Pure-Slope $q$-Borel Functional Equations and Local Convergence |
| `Quadratic` | 40 | Quadratic Three-Term $q$-Difference Equations, Newton Polygons, and Symmetries |
| `SlopeFactorization` | 2 | Analytic Slope Factorization for $q$-Difference Operators |
| `Summability` | 39 | $q$-Borel–Laplace Transforms and Multi-Level $Gq$-Summability |

### Sectorial Analytic Continuation and $q$-Exponential Growth for Pure-Slope Operators

`PaperLib.Analysis.QDifference.BorelContinuation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/QDifference/BorelContinuation.lean) · 2 public theorems · 5 definitions · 941 lines

Sectorial analytic continuation and $q$-exponential growth bounds for solutions of pure-slope $q$-Borel functional equations ($q > 1$), covering both the same-slope ($k = \ell$) and higher-slope ($k < \ell$) regimes.

**Main declarations**

- `QDifference.exists_continuation_sameSlope`: same-slope ($k = \ell$) sectorial analytic continuation and $q$-exponential growth of order $k^{-1}$ along any non-singular direction.
- `QDifference.exists_continuation_higherSlope`: higher-slope ($k < \ell$) pushdown analytic continuation and $q$-exponential growth of order $\delta \in (0, k^{-1} - \ell^{-1}]$ on the entire sector without angle shrinking.

**Sources**: [Kac & Cheung 2002](https://doi.org/10.1007/978-1-4613-0071-7), *Quantum Calculus*; [Annaby & Mansour 2012](https://doi.org/10.1007/978-3-642-30898-7), *q-Fractional Calculus and Equations*; [Marotte & Zhang 2000](https://doi.org/10.5802/aif.1809), *Multisommabilité des séries entières solutions formelles d'une équation aux q-différences linéaire analytique*; [Zhang 2000](https://doi.org/10.1016/s0764-4442(00)00327-x), *Transformations de q-Borel–Laplace au moyen de la fonction thêta de Jacobi*


### Classical $q = 1 + \varepsilon \to 1$ Differential Limits for Quadratic $q$-Difference Equations

`PaperLib.Analysis.QDifference.ClassicalLimit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/QDifference/ClassicalLimit.lean) · 15 public theorems · 0 definitions · 701 lines

Reusable theory of second-order Taylor expansions of $g((1 + \varepsilon) x)$ and $g(x / (1 + \varepsilon))$ around $\varepsilon = 0$ over `[RCLike 𝕜]` (`ℝ` and `ℂ`), the limit ordinary differential equation as $q = 1 + \varepsilon \to 1$, and boundary-coefficient vanishings characterizing degenerations to confluent, biconfluent, and doubly confluent Heun differential equations.

**Main declarations**

- `QCalculus.taylor_second_order_isLittleO`, `QCalculus.taylor_second_order_isBigO_of_contDiffAt`.
- `QCalculus.qShift_mul_taylor_isLittleO`, `QCalculus.qShift_mul_taylor_isBigO_of_contDiffAt`, `QCalculus.qShift_div_taylor_isLittleO`, `QCalculus.qShift_div_taylor_isBigO_of_contDiffAt`.
- `QCalculus.tendsto_coeffs_of_scaled_qShift_limits`, `QCalculus.tendsto_scaled_qShift_residual`, `QCalculus.isLimitHeunODESolOn_of_eventually_qShiftEq`, `QCalculus.isLimitHeunODESolOn_of_eventually_isQuadQShiftEqOn`.
- `QCalculus.eq_zero_of_tendsto_half_sum_of_pos_eq_zero`, `QCalculus.eq_zero_of_tendsto_half_sum_of_neg_eq_zero`, `QCalculus.eq_zero_of_tendsto_diff_div_of_zero`.
- `QCalculus.tendsto_scaled_qShift_exp_witness`, `QCalculus.not_isLimitHeunODESolOn_mismatch_witness`.

**Sources**: [Slavyanov, Lay & Seeger 2000](https://doi.org/10.1093/oso/9780198505730.001.0001), *Special Functions: A Unified Theory Based on Singularities*; [Ernst 2012](https://doi.org/10.1007/978-3-0348-0431-8), *A Comprehensive Treatment of q-Calculus*; [Carmichael 1912](https://doi.org/10.2307/2369887), *The General Theory of Linear q-Difference Equations*; [Adams 1928](https://doi.org/10.2307/1968274), *On the Linear Ordinary q-Difference Equation*


### Convergent Power Series $\mathbb{C}\{x\}$ and Meromorphic Laurent Germs $\mathbb{C}[x^{-1}]\{x\}$

`PaperLib.Analysis.QDifference.ConvergentSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/QDifference/ConvergentSeries.lean) · 48 public theorems · 7 definitions · 728 lines

Foundational theory of formal power series and Laurent series with positive radius of convergence over normed rings and normed fields, modeling the analytic germs $\mathbb{C}\{x\}$ and their fraction field $\mathbb{C}[x^{-1}]\{x\}$ inside `K⟦X⟧` and `K⸨X⸩`:

1. **Convergent power series (`PowerSeries.IsConvergent`)**: defined by positivity of `PowerSeries.radius f`, closed under the ring operations, scalar multiplication, polynomials, monomial shifts $X^k f$, rescalings $f(c X)$, and power-series inversion whenever the constant coefficient is nonzero (`PowerSeries.IsConvergent.inv`), packaged as `PowerSeries.convergentSubalgebra`.
2. **Convergent Laurent germs (`LaurentSeries.IsConvergent`)**: defined by convergence of the canonical power-series part `LaurentSeries.powerSeriesPart f` (equivalently $f = x^n g$ for some $n \in \mathbb{Z}$ and convergent power series $g$), forming the subfield `LaurentSeries.convergentSubfield` of `K⸨X⸩` stable under unit rescaling $f \mapsto f(q x)$.
3. **Positive and negative witnesses**: geometric series $(1 - x)^{-1}$ and its Laurent shift $x^{-1}(1 - x)^{-1}$ are convergent, while the divergent Euler series $\sum (-1)^n n! x^n$ fails convergence both in `ℂ⟦X⟧` and in `ℂ⸨X⸩`.

**Main declarations**

- `PowerSeries.IsConvergent`, `PowerSeries.isConvergent_def`, `PowerSeries.isConvergent_iff`: positive-radius convergence predicate on `R⟦X⟧`.
- `PowerSeries.IsConvergent.inv`: multiplicative inversion of convergent power series with nonzero constant term over a normed field.
- `PowerSeries.IsConvergent.rescale`: stability under variable rescaling $X \mapsto c X$.
- `PowerSeries.convergentSubalgebra`: the $K$-subalgebra $K\{x\} \subseteq K⟦X⟧$ of convergent power series.
- `LaurentSeries.IsConvergent`, `LaurentSeries.isConvergent_iff_exists_single_mul`: convergence of formal Laurent series and characterization via $x^n g$.
- `LaurentSeries.convergentSubfield`, `LaurentSeries.convergentSubalgebra`: the subfield $K[x^{-1}]\{x\} \subseteq K⸨X⸩$ of convergent Laurent germs.

**Sources**: [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Ernst 2012](https://doi.org/10.1007/978-3-0348-0431-8), *A Comprehensive Treatment of q-Calculus*; [Adams 1928](https://doi.org/10.2307/1968274), *On the Linear Ordinary q-Difference Equation*; [Trjitzinsky 1933](https://doi.org/10.1007/bf02547785), *Analytic theory of linear q-difference equations*


### Three-Term $q$-Difference Equations, Matrix Lax Elimination, and Gauge Transformations

`PaperLib.Analysis.QDifference.GaugeTransform` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/QDifference/GaugeTransform.lean) · 47 public theorems · 5 definitions · 690 lines

Reusable theory of three-term multiplicative $q$-difference equations $a(x) y(x / q) + b(x) y(x) + c(x) y(q x) = 0$, $2 \times 2$ matrix $q$-difference Lax systems $Y(q x) = A(x) Y(x)$, scalar $q$-shift Lax operator reductions, inversion symmetry $x \mapsto x^{-1}$, the power, infinite $q$-Pochhammer, and Jacobi $q$-theta gauge transformations, and explicit construction of meromorphic linear shift multipliers $u(q x) = (x - c) u(x)$.

**Main declarations**

- `QCalculus.IsQShiftEqOn`, `QCalculus.isQShiftEqOn_def`, `QCalculus.isQShiftEqOn_iff`, `QCalculus.IsQShiftEqOn.mono`, `QCalculus.IsQShiftEqOn.congr`, `QCalculus.IsQShiftEqOn.zero`, `QCalculus.IsQShiftEqOn.add`, `QCalculus.IsQShiftEqOn.neg`, `QCalculus.IsQShiftEqOn.sub`, `QCalculus.IsQShiftEqOn.smul`, `QCalculus.IsQShiftEqOn.mul_left`, `QCalculus.isQShiftEqOn_mul_left_iff`, `QCalculus.IsQShiftEqOn.invSubst`.
- `QCalculus.IsQMatrixShiftEqOn`, `QCalculus.isQMatrixShiftEqOn_def`, `QCalculus.isQMatrixShiftEqOn_iff`, `QCalculus.IsQMatrixShiftEqOn.mono`, `QCalculus.fst_qShift_poly_eq_zero_of_isQMatrixShiftEqOn`, `QCalculus.fst_qShift_div_eq_zero_of_isQMatrixShiftEqOn`, `QCalculus.isQShiftEqOn_fst_of_isQMatrixShiftEqOn`, `QCalculus.isQShiftEqOn_of_scalarLax`.
- `QCalculus.thetaQ`, `QCalculus.thetaQ_def`, `QCalculus.thetaQ_zero`, `QCalculus.thetaQ_neg_one`, `QCalculus.thetaQ_mul_left`, `QCalculus.thetaQ_ne_zero`.
- `QCalculus.isQShiftEqOn_character_gauge`, `QCalculus.isQShiftEqOn_character_gauge_iff`, `QCalculus.isQShiftEqOn_cpow_gauge`, `QCalculus.isQShiftEqOn_rpow_gauge`, `QCalculus.isQShiftEqOn_zpow_gauge`, `QCalculus.qPochhammerInf_gauge_residual`, `QCalculus.isQShiftEqOn_qPochhammerInf_gauge`, `QCalculus.isQShiftEqOn_qPochhammerInf_gauge_iff`, `QCalculus.isQShiftEqOn_qPochhammerInf_rev_gauge`, `QCalculus.thetaQ_gauge_residual`, `QCalculus.isQShiftEqOn_thetaQ_gauge`, `QCalculus.isQShiftEqOn_thetaQ_gauge_iff`, `QCalculus.isQShiftEqOn_multiplier_gauge`.
- `QCalculus.thetaRatio`, `QCalculus.thetaRatio_def`, `QCalculus.thetaRatio_one`, `QCalculus.thetaRatio_mul_left`, `QCalculus.thetaRatio_ne_zero`, `QCalculus.linearShiftMultiplier`, `QCalculus.linearShiftMultiplier_def`, `QCalculus.linearShiftMultiplier_zero`, `QCalculus.linearShiftMultiplier_mul_left`, `QCalculus.linearShiftMultiplier_ne_zero`.
- `QCalculus.exists_isQShiftEqOn_witness`, `QCalculus.not_isQShiftEqOn_witness`.

**Sources**: [Slavyanov, Lay & Seeger 2000](https://doi.org/10.1093/oso/9780198505730.001.0001), *Special Functions: A Unified Theory Based on Singularities*; [Ernst 2012](https://doi.org/10.1007/978-3-0348-0431-8), *A Comprehensive Treatment of q-Calculus*; [Birkhoff 1913](https://doi.org/10.2307/20025482), *The Generalized Riemann Problem for Linear Differential Equations and the Allied Problems for Linear Difference and q-Difference Equations*; [Sauloy 2003](https://doi.org/10.1016/j.ansens.2002.10.001), *Galois theory of fuchsian q-difference equations*


### Second-Order Linear ODEs and the Heun Differential Equation Hierarchy

`PaperLib.Analysis.QDifference.HeunODE` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/QDifference/HeunODE.lean) · 37 public theorems · 10 definitions · 1,038 lines

Reusable theory of second-order linear ordinary differential equations on domains in $\mathbb{C}$ (or any normed field), coordinate scaling and power gauge invariance, the canonical Heun (HE), confluent Heun (CHE, including reduced CHE), biconfluent Heun (BHE), doubly confluent Heun (DHE, including reduced and doubly-reduced DHE), and triconfluent Heun (THE) differential equations, and exact reductions of the $q \to 1$ limit equation to this hierarchy.

**Main declarations**

- `ODE.IsSecondOrderLinearODESolOn`, `ODE.isSecondOrderLinearODESolOn_def`, `ODE.isSecondOrderLinearODESolOn_iff`, `ODE.IsSecondOrderLinearODESolOn.mono`, `ODE.IsSecondOrderLinearODESolOn.congr`, `ODE.IsSecondOrderLinearODESolOn.zero`, `ODE.IsSecondOrderLinearODESolOn.add`, `ODE.IsSecondOrderLinearODESolOn.neg`, `ODE.IsSecondOrderLinearODESolOn.sub`, `ODE.IsSecondOrderLinearODESolOn.smul`, `ODE.IsSecondOrderLinearODESolOn.mul_left`, `ODE.isSecondOrderLinearODESolOn_mul_left_iff`, `ODE.isSecondOrderLinearODESolOn_comp_const_mul`.
- `ODE.IsHeunODESolOn`, `ODE.IsConfluentHeunODESolOn`, `ODE.IsReducedConfluentHeunODESolOn`, `ODE.IsBiconfluentHeunODESolOn`, `ODE.IsDoublyConfluentHeunODESolOn`, `ODE.IsReducedDoublyConfluentHeunODESolOn`, `ODE.IsDoublyReducedDoublyConfluentHeunODESolOn`, `ODE.IsTriconfluentHeunODESolOn`, `ODE.IsLimitHeunODESolOn`.
- `ODE.isLimitHeunODESolOn_cpow_gauge_iff`, `ODE.exists_cpow_elim_limitHeun_zero`, `ODE.not_exists_cpow_elim_limitHeun_of_b0_zero_of_b01_zero`.
- `ODE.isHeunODESolOn_of_isLimitHeunODESolOn_zero`, `ODE.exists_isHeunODESolOn_of_isLimitHeunODESolOn`, `ODE.isConfluentHeunODESolOn_of_isLimitHeunODESolOn_zero`, `ODE.exists_isConfluentHeunODESolOn_of_isLimitHeunODESolOn`, `ODE.isReducedConfluentHeunODESolOn_of_isLimitHeunODESolOn`, `ODE.isBiconfluentHeunODESolOn_of_isLimitHeunODESolOn_zero`, `ODE.exists_isBiconfluentHeunODESolOn_of_isLimitHeunODESolOn`, `ODE.isDoublyConfluentHeunODESolOn_of_isLimitHeunODESolOn_zero`, `ODE.exists_isDoublyConfluentHeunODESolOn_of_isLimitHeunODESolOn`, `ODE.isReducedDoublyConfluentHeunODESolOn_of_isLimitHeunODESolOn_zero`, `ODE.isDoublyReducedDoublyConfluentHeunODESolOn_of_isLimitHeunODESolOn_zero`.
- `ODE.exists_isHeunODESolOn_witness`, `ODE.not_isConfluentHeunODESolOn_witness`.

**Sources**: [Slavyanov, Lay & Seeger 2000](https://doi.org/10.1093/oso/9780198505730.001.0001), *Special Functions: A Unified Theory Based on Singularities*; [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*; [Birkhoff 1913](https://doi.org/10.2307/20025482), *The Generalized Riemann Problem for Linear Differential Equations and the Allied Problems for Linear Difference and q-Difference Equations*; [Mimachi 1989](https://doi.org/10.1017/s0027763000001744), *Connection problem in holonomic q-difference system associated with a Jackson integral of Jordan-Pochhammer type*


### Analytic Properties and Acceleration of Zhang's $q$-Laplace Transform

`PaperLib.Analysis.QDifference.LaplaceAcceleration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/QDifference/LaplaceAcceleration.lean) · 5 public theorems · 1 definitions · 1,338 lines

Analytic foundation for Zhang's $q$-Laplace integral transform `QDifference.qLaplaceTransform` along a ray direction $\theta \in \mathbb{R}$, proved under standard Lean axioms:

1. **Positive real scaling and exact intertwining (`QDifference.sectorLog_real_mul`, `QDifference.qLaplaceTransform_mul_pow_comp_scale`)**: positive real dilations add $\ln c$ to $\log_\theta(x)$, and for every $G : \mathbb{C} \to \mathbb{C}$, $s \in \mathbb{N}$, $t \in \mathbb{R}$, and $x \neq 0$, $$\mathcal{L}_{q; \delta}^\theta\bigl(\xi \mapsto \xi^s G(q^{-t} \xi)\bigr)(x) = q^{\delta s(s-1)/2} x^s\,\mathcal{L}_{q; \delta}^\theta(G)(q^{s\delta - t} x).$$
2. **Local holomorphy and boundedness at critical order** (`QDifference.exists_holomorphic_bounded_qLaplaceTransform_near_zero`): if $G$ has $q$-exponential growth of order $\delta > 0$ on $S(\theta, \varepsilon)$ ($0 < \varepsilon \le \pi/2$), then $\mathcal{L}_{q; \delta}^\theta(G)$ is holomorphic and uniformly bounded on $S(\theta, \varepsilon) \cap B(0, r)$ for sufficiently small $r > 0$.
3. **Global holomorphy and acceleration growth (`QDifference.hasQExpGrowthOn_qLaplaceTransform`)**: if $0 < \delta < \alpha$ and $G$ has $q$-exponential growth of order $\alpha$ on $S(\theta, \varepsilon)$ ($0 < \varepsilon \le \pi/2$), then $\mathcal{L}_{q; \delta}^\theta(G)$ has $q$-exponential growth of order $\alpha - \delta$ on $S(\theta, \varepsilon)$.
4. **Term-by-term acceleration of shifted series** (`QDifference.qLaplaceTransform_tsum_pureSlopeTerm`): interchange of $\mathcal{L}_{q; k^{-1} - (k')^{-1}}^\theta$ with finite-plus-infinite sums of shifted $q$-Gevrey terms along slopes $k < k' \le \ell$.

**Main declarations**

- `QDifference.sectorLog_real_mul`
- `QDifference.qLaplaceTransform_mul_pow_comp_scale`
- `QDifference.exists_holomorphic_bounded_qLaplaceTransform_near_zero`
- `QDifference.hasQExpGrowthOn_qLaplaceTransform`
- `QDifference.qLaplaceTransform_tsum_pureSlopeTerm`

**Sources**: [Ernst 2012](https://doi.org/10.1007/978-3-0348-0431-8), *A Comprehensive Treatment of q-Calculus*; [Annaby & Mansour 2012](https://doi.org/10.1007/978-3-642-30898-7), *q-Fractional Calculus and Equations*; [Marotte & Zhang 2000](https://doi.org/10.5802/aif.1809), *Multisommabilité des séries entières solutions formelles d'une équation aux q-différences linéaire analytique*; [Zhang 2000](https://doi.org/10.1016/s0764-4442(00)00327-x), *Transformations de q-Borel–Laplace au moyen de la fonction thêta de Jacobi*


### Analytic Multisummability of Formal Solutions to Linear $q$-Difference Equations

`PaperLib.Analysis.QDifference.Multisummability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/QDifference/Multisummability.lean) · 5 public theorems · 2 definitions · 1,080 lines

This module proves the canonical multisummability theorem of Marotte and Zhang (2000) for formal power-series solutions of linear analytic $q$-difference equations with integer Newton slopes, establishes its meromorphic Laurent-operator extension, and proves unconditional base-case and hypothesis-sharpness results, all under standard Lean axioms:

1. **Marotte–Zhang Multisummability Theorem (`QDifference.marotteZhang_isQGqSummable_of_integerSlopes`)**: for $q > 1$ and a linear analytic $q$-difference operator $L = \sum_{j=0}^n a_j \sigma_q^j \in (\mathbb{C}\{x\})[\sigma_q]$ with $a_0 \ne 0$, $a_n \ne 0$, and all Newton slopes in $\mathbb{Z}$, every formal power series $\hat f \in \mathbb{C}[[x]]$ satisfying $L(\hat f) \in \mathbb{C}\{x\}$ is $Gq$-summable of multi-level order $\vec k(L) = \mathrm{sort}(\mathbb{Z}_{>0} \cap \mathcal{S}(L))$ (in particular convergent when $\vec k(L) = \emptyset$).
2. **Meromorphic Laurent-operator corollary (`QDifference.isQGqSummable_of_isConvergent_laurentOp`)**: extends Marotte–Zhang multisummability from $(\mathbb{C}\{x\})[\sigma_q]$ to operators $L \in (\mathbb{C}[x^{-1}]\{x\})[\sigma_q]$ with convergent Laurent-series coefficients by clearing denominators on the left with a monomial $x^N$.
3. **Unconditional order-zero base case (`QDifference.isQGqSummable_of_natDegree_eq_zero`)**: proves directly under standard Lean axioms that every order-zero convergent operator $L = a_0 \ne 0$ forces convergence (hence empty-level $Gq$-summability) of $\hat f$.
4. **Hypothesis-sharpness witnesses under standard Lean axioms**:
- `QDifference.not_isQGqSummable_zero_op_witness`: dropping the non-degeneracy hypothesis $a_0 \ne 0$ allows $L = 0$, under which $\sum_{n \ge 0} q^{n^3} x^n$ satisfies $L(\hat f) = 0$ while failing empty-level $Gq$-summability.
- `QDifference.not_isQGqSummable_halfSlope_op_witness`: dropping the integer-slope hypothesis allows $L = x \sigma_q^2 - 1$, whose Newton slopes are $\{1/2, 1/2\}$ (so $\vec k(L) = \emptyset$), yet $\hat f(x) = \sum_{n \ge 0} q^{n(n-1)} x^n$ solves $L(\hat f) = -1 \in \mathbb{C}\{x\}$ while diverging everywhere.

**Main declarations**

- `QDifference.marotteZhang_isQGqSummable_of_integerSlopes`: Marotte–Zhang (2000, §3.3.5) multisummability theorem for linear analytic $q$-difference equations with integer slopes.
- `QDifference.isQGqSummable_of_isConvergent_laurentOp`: meromorphic Laurent-operator corollary.
- `QDifference.isQGqSummable_of_natDegree_eq_zero`: order-zero base case under standard Lean axioms.
- `QDifference.not_isQGqSummable_zero_op_witness`, `QDifference.not_isQGqSummable_halfSlope_op_witness`: sharpness witnesses under standard Lean axioms.

**Sources**: [Ernst 2012](https://doi.org/10.1007/978-3-0348-0431-8), *A Comprehensive Treatment of q-Calculus*; [Annaby & Mansour 2012](https://doi.org/10.1007/978-3-642-30898-7), *q-Fractional Calculus and Equations*; [Marotte & Zhang 2000](https://doi.org/10.5802/aif.1809), *Multisommabilité des séries entières solutions formelles d'une équation aux q-différences linéaire analytique*; [Zhang 2000](https://doi.org/10.1016/s0764-4442(00)00327-x), *Transformations de q-Borel–Laplace au moyen de la fonction thêta de Jacobi*


### Newton Polygons and Integer Slopes for $q$-Difference Operators

`PaperLib.Analysis.QDifference.NewtonPolygon` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/QDifference/NewtonPolygon.lean) · 58 public theorems · 7 definitions · 817 lines

Newton-polygon theory for skew-polynomial rings `TauCeti.OreExtension σ 0` equipped with a $\sigma$-invariant real additive valuation, specialized to formal and convergent $q$-difference operators `QDifference.LaurentOp` and `QDifference.ConvergentOp` under `LaurentSeries.realAddVal`:

1. **Twisted multiplication coefficients (`OreExtension.coeff_mul_eq_sum_antidiagonal`)**: explicit expansion $(p q)_n = \sum_{i+j=n} p_i \sigma^i(q_j)$ in `OreExtension σ 0`.
2. **Associated polynomial and Ore Newton polygon (`OreExtension.toPolynomial`, `QDifference.oreNewtonPolygon`, `QDifference.oreNewtonSlopes`)**: Minkowski-sum multiplicativity `oreNewtonPolygon_mul` and slope-multiset additivity `oreNewtonSlopes_mul` whenever the twist $\sigma$ preserves the additive valuation $v$.
3. **$q$-Difference Newton polygons and $K^+$ (`QDifference.newtonPolygon`, `QDifference.newtonSlopes`, `QDifference.positiveIntSlopeSet`, `QDifference.positiveIntSlopes`)**: multiplicativity of slopes under products, preservation under left/right multiplication by nonvanishing Laurent or convergent units, exact slopes of order-$1$ factors $a \sigma_q \pm b$, and the strictly increasing positive integer slope list $\vec k = (k_1 < \dots < k_m)$ from $K^+ = \mathbb{Z}_{>0} \cap \{\kappa_j\}$.
4. **Positive and negative witnesses**: explicit computation of slopes `[1, 2]` on $(x \sigma_q + 1)(x^2 \sigma_q - 1)$ and empty slopes on constant operators.

**Main declarations**

- `TauCeti.OreExtension.toPolynomial`, `TauCeti.OreExtension.coeff_mul_eq_sum_antidiagonal`: coefficient-preserving polynomial projection and twisted product formula in `OreExtension σ 0`.
- `QDifference.oreNewtonPolygon`, `QDifference.oreNewtonSlopes`, `QDifference.oreNewtonPolygon_mul`, `QDifference.oreNewtonSlopes_mul`: Minkowski-sum and slope-additivity theorems for valuation-preserving Ore extensions.
- `QDifference.newtonPolygon`, `QDifference.newtonSlopes`, `QDifference.positiveIntSlopeSet`, `QDifference.positiveIntSlopes`: Newton polygons, slope multisets, and sorted positive integer slope levels $K^+$ for $q$-difference operators.
- `QDifference.newtonSlopes_C_mul_X_sub_C`, `QDifference.newtonSlopes_C_mul_X_add_C`, `QDifference.newtonSlopes_list_prod`, `QDifference.mem_positiveIntSlopes_list_prod`: exact slope computations on factored operators.

**Sources**: [Ernst 2012](https://doi.org/10.1007/978-3-0348-0431-8), *A Comprehensive Treatment of q-Calculus*; [Kac & Cheung 2002](https://doi.org/10.1007/978-1-4613-0071-7), *Quantum Calculus*; [Ore 1933](https://doi.org/10.2307/1968173), *Theory of Non-Commutative Polynomials*; [Adams 1928](https://doi.org/10.2307/1968274), *On the Linear Ordinary q-Difference Equation*; [Trjitzinsky 1933](https://doi.org/10.1007/bf02547785), *Analytic theory of linear q-difference equations*


### Slope-Shift Automorphism and Nonpositive-Slope Convergence for $q$-Difference Operators

`PaperLib.Analysis.QDifference.NonpositiveSlope` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/QDifference/NonpositiveSlope.lean) · 10 public theorems · 2 definitions · 514 lines

Slope-shift ring automorphism and Bézivin / Marotte–Zhang nonpositive-slope convergence theory for linear $q$-difference operators with convergent Laurent-series coefficients ($q \in \mathbb{R}$, $q > 1$), proved under standard Lean axioms:

- `QDifference.slopeShiftOp`: the $R$-algebra automorphism of `LaurentOp R q` fixing scalars and sending $\sigma_q \mapsto x^s \sigma_q$, with `coeff_slopeShiftOp`, `newtonSlopes_slopeShiftOp`, and `isConvergent_coeff_slopeShiftOp`.
- `QDifference.isConvergent_of_nonpos_newtonSlopes`: Bézivin / Marotte–Zhang nonpositive-slope convergence theorem.

**Public declarations** (extracted from source; the module docstring lists none)

`slopeShiftOp`, `slopeShiftOp_C`, `slopeShiftOp_X`, `slopeShiftOp_symm`, `slopeShiftOp_slopeShiftOp`, `slopeShiftOp_zero`, `coeff_slopeShiftOp`, `natDegree_slopeShiftOp`, `newtonSlopes_slopeShiftOp`, `isConvergent_coeff_slopeShiftOp`, `isConvergent_of_nonpos_newtonSlopes`

**Sources**: [Ernst 2012](https://doi.org/10.1007/978-3-0348-0431-8), *A Comprehensive Treatment of q-Calculus*; [Annaby & Mansour 2012](https://doi.org/10.1007/978-3-642-30898-7), *q-Fractional Calculus and Equations*; [Marotte & Zhang 2000](https://doi.org/10.5802/aif.1809), *Multisommabilité des séries entières solutions formelles d'une équation aux q-différences linéaire analytique*; [Braaksma & Faber 1996](https://doi.org/10.5802/aif.1511), *Multisummability for some classes of difference equations*; [Trjitzinsky 1933](https://doi.org/10.1007/bf02547785), *Analytic theory of linear q-difference equations*


### Linear $q$-Difference Operator Rings and Rescaling Automorphisms

`PaperLib.Analysis.QDifference.Operator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/QDifference/Operator.lean) · 54 public theorems · 14 definitions · 764 lines

Operator-algebraic foundations for linear $q$-difference equations over formal and convergent power-series and Laurent-series rings (`K⟦X⟧`, `K⸨X⸩`, `PowerSeries.convergentSubalgebra K`, `LaurentSeries.convergentSubalgebra K`):

1. **Multiplicative rescaling automorphisms**: extension of `TauCeti.LaurentSeries.rescale` with variable action (`rescale_X`), iteration (`rescale_iterate`, `rescale_symm_iterate`), and invariance of the real valuation `LaurentSeries.realAddVal` (`realAddVal_rescale`).
2. **Non-commutative rings of $q$-difference operators**: `QDifference.LaurentOp`, `QDifference.ConvergentOp`, and `QDifference.PowerSeriesOp` built on `TauCeti.OreExtension`, connected by the canonical embeddings `QDifference.toLaurentOp` and their operator actions via `OreExtension.liftAlgHom` (`QDifference.apply`), together with the $x^r$-conjugation identity for order-$1$ factors (`QDifference.C_single_mul_orderOne`).
3. **Differential Euler operators**: the Euler derivation $\delta = x \frac{d}{dx}$ via `LaurentSeries.weightDerivation` and its Ore operator ring `QDifference.EulerDiffOp`.
4. **Positive and negative witnesses**: operator non-commutativity (`x σ_q ≠ σ_q x`) and evaluation of the Euler differential operator vs. $q$-difference operator at $q = 2$.

**Main declarations**

- `TauCeti.LaurentSeries.rescale_X`, `TauCeti.LaurentSeries.rescale_iterate`, `TauCeti.LaurentSeries.realAddVal_rescale`: rescaling identities and valuation invariance.
- `PowerSeries.rescaleAlgHom`, `LaurentSeries.convergentRescale`: algebra homomorphisms and automorphisms for $x \mapsto q x$.
- `QDifference.LaurentOp`, `QDifference.ConvergentOp`, `QDifference.PowerSeriesOp`, `QDifference.toLaurentOp`: genuine Ore rings $R[\sigma_q]$ over the four analytic and formal series rings.
- `QDifference.apply`, `QDifference.apply_mul`, `QDifference.apply_C_mul_X_sub`, `QDifference.C_single_mul_orderOne`: action of $R[\sigma_q]$ and $x^r$-conjugation.
- `QDifference.eulerSigmaDerivation`, `QDifference.EulerDiffOp`, `QDifference.diffApply`: Euler differential operators $\mathbb{C}[x^{-1}][[x]][x\partial_x]$.

**Sources**: [Ernst 2012](https://doi.org/10.1007/978-3-0348-0431-8), *A Comprehensive Treatment of q-Calculus*; [Kac & Cheung 2002](https://doi.org/10.1007/978-1-4613-0071-7), *Quantum Calculus*; [Ore 1933](https://doi.org/10.2307/1968173), *Theory of Non-Commutative Polynomials*; [Carmichael 1912](https://doi.org/10.2307/2369887), *The General Theory of Linear q-Difference Equations*


### Pure-Slope $q$-Borel Functional Equations and Local Convergence

`PaperLib.Analysis.QDifference.PureSlopeBorel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/QDifference/PureSlopeBorel.lean) · 11 public theorems · 7 definitions · 778 lines

Analytic $q$-Borel functional equations, characteristic polynomial lower bounds on avoiding sectors, and formal-to-local convergence for pure-slope linear $q$-difference operators ($q > 1$).

**Main declarations**

- `QDifference.pureSlopeCharPoly`, `QDifference.pureSlopeSingularDirs`, `QDifference.pureSlopeBorelTerm`, `QDifference.SatisfiesPureSlopeBorelEq` (with `_def` and `@[simp]` API lemmas).
- `QDifference.exists_sector_lowerBound_pureSlopeCharPoly`: lower bound on avoiding sectors.
- `QDifference.isConvergent_qBorelTransformReal_of_pureSlope`, `QDifference.satisfiesPureSlopeBorelEq_near_zero`: local convergence and functional equation.

**Sources**: [Ernst 2012](https://doi.org/10.1007/978-3-0348-0431-8), *A Comprehensive Treatment of q-Calculus*; [Annaby & Mansour 2012](https://doi.org/10.1007/978-3-642-30898-7), *q-Fractional Calculus and Equations*; [Marotte & Zhang 2000](https://doi.org/10.5802/aif.1809), *Multisommabilité des séries entières solutions formelles d'une équation aux q-différences linéaire analytique*; [Zhang 2000](https://doi.org/10.1016/s0764-4442(00)00327-x), *Transformations de q-Borel–Laplace au moyen de la fonction thêta de Jacobi*


### Quadratic Three-Term $q$-Difference Equations, Newton Polygons, and Symmetries

`PaperLib.Analysis.QDifference.Quadratic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/QDifference/Quadratic.lean) · 40 public theorems · 7 definitions · 641 lines

Reusable theory of quadratic three-term linear $q$-difference equations $$(\alpha_2 x^2 + \alpha_1 x + \alpha_0) f(q x) - (\beta_2 x^2 + \beta_1 x + \beta_0) f(x) + (\gamma_2 x^2 + \gamma_1 x + \gamma_0) f(x / q) = 0,$$ non-degenerate vs. degenerate $q$-Heun and hypergeometric-type classification, Newton supports in $\{-1, 0, 1\} \times \{0, 1, 2\}$, Newton polygons as convex hulls in $\mathbb{R}^2$, inversion symmetry $x \mapsto x^{-1}$, root-factor transfer via infinite $q$-Pochhammer gauges, monomial-factor transfer via Jacobi $q$-theta gauges, and explicit rectangle and hypergeometric strip hulls.

**Main declarations**

- `QCalculus.IsQuadQShiftEqOn`, `QCalculus.isQuadQShiftEqOn_def`, `QCalculus.isQuadQShiftEqOn_iff`, `QCalculus.IsQuadQShiftEqOn.mono`, `QCalculus.IsQuadQShiftEqOn.congr`, `QCalculus.IsQuadQShiftEqOn.congr_coeffs`, `QCalculus.IsQuadQShiftEqOn.zero`, `QCalculus.IsQuadQShiftEqOn.add`, `QCalculus.IsQuadQShiftEqOn.neg`, `QCalculus.IsQuadQShiftEqOn.sub`, `QCalculus.IsQuadQShiftEqOn.smul`, `QCalculus.isQuadQShiftEqOn_const_mul_iff`, `QCalculus.IsQuadQShiftEqOn.invSubst`, `QCalculus.isQuadQShiftEqOn_invSubst_iff`.
- `QCalculus.IsNonDegenQHeun`, `QCalculus.isNonDegenQHeun_iff_ne_zero`, `QCalculus.IsDegenQHeun`, `QCalculus.isDegenQHeun_iff_not_nonDegen`, `QCalculus.IsHypergeomQDiff`.
- `QCalculus.quadCoeffAt`, `QCalculus.quadNewtonSupport`, `QCalculus.mem_quadNewtonSupport_iff`, `QCalculus.quadNewtonSupport_invSubst`, `QCalculus.quadNewtonPolygon`, `QCalculus.convex_quadNewtonPolygon`, `QCalculus.subset_quadNewtonPolygon`, `QCalculus.quadNewtonPolygon_eq_convexHull_of_subset`, `QCalculus.quadNewtonPolygon_eq_rectangle_of_isNonDegenQHeun`, `QCalculus.quadNewtonPolygon_subset_hypergeom_strip`, `QCalculus.quadNewtonPolygon_invSubst`.
- `QCalculus.isQuadQShiftEqOn_qPochhammerInf_gauge_iff`, `QCalculus.isQuadQShiftEqOn_qPochhammerInf_rev_gauge_iff`, `QCalculus.isQuadQShiftEqOn_thetaQ_gauge_iff`.
- `QCalculus.exists_isQuadQShiftEqOn_nonDegen_witness`, `QCalculus.not_isHypergeomQDiff_witness`.

**Sources**: [Slavyanov, Lay & Seeger 2000](https://doi.org/10.1093/oso/9780198505730.001.0001), *Special Functions: A Unified Theory Based on Singularities*; [Ismail 2005](https://doi.org/10.1017/cbo9781107325982), *Classical and Quantum Orthogonal Polynomials in One Variable*; [Baseilhac, Vinet & Zhedanov 2019](https://doi.org/10.1007/s11139-018-0106-8), *The q-Heun operator of big q-Jacobi type and the q-Heun algebra*; [Sauloy 2003](https://doi.org/10.1016/j.ansens.2002.10.001), *Galois theory of fuchsian q-difference equations*; [Carmichael 1912](https://doi.org/10.2307/2369887), *The General Theory of Linear q-Difference Equations*


### Analytic Slope Factorization for $q$-Difference Operators

`PaperLib.Analysis.QDifference.SlopeFactorization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/QDifference/SlopeFactorization.lean) · 2 public theorems · 4 definitions · 1,423 lines

Analytic slope-factorization theory for linear $q$-difference operators with convergent power-series and Laurent-series coefficients ($q \in \mathbb{R}$, $q > 1$), proved under standard Lean axioms:

- `QDifference.exists_convergent_slope_split`: convergent Hensel slope-splitting theorem in $(\mathbb{C}\{x\})[\sigma_q]$.
- `QDifference.exists_pureSlope_factorization`: pure-slope analytic factorization into a nonpositive-slope factor and normalized pure-slope factors for each positive integer slope.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_convergent_slope_split`, `exists_pureSlope_factorization`

**Sources**: [Ernst 2012](https://doi.org/10.1007/978-3-0348-0431-8), *A Comprehensive Treatment of q-Calculus*; [Kac & Cheung 2002](https://doi.org/10.1007/978-1-4613-0071-7), *Quantum Calculus*; [Marotte & Zhang 2000](https://doi.org/10.5802/aif.1809), *Multisommabilité des séries entières solutions formelles d'une équation aux q-différences linéaire analytique*; [Sauloy 2003](https://doi.org/10.1016/j.ansens.2002.10.001), *Galois theory of fuchsian q-difference equations*; [Trjitzinsky 1933](https://doi.org/10.1007/bf02547785), *Analytic theory of linear q-difference equations*


### $q$-Borel–Laplace Transforms and Multi-Level $Gq$-Summability

`PaperLib.Analysis.QDifference.Summability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/QDifference/Summability.lean) · 39 public theorems · 12 definitions · 1,101 lines

Rigorous analytic definition of $q$-Borel–Laplace summability (`Gq`-summability) at one or multiple positive integer levels $\vec k = (k_1 < \dots < k_m)$ along directions $\theta \in \mathbb{R}$ (following Zhang 1999 and Marotte–Zhang 2000):

1. **Directional sectors and continuous logarithm (`QDifference.dirOpenSector`, `QDifference.sectorLog`)**: the rotated open sector $S(\theta, \varepsilon) = \{w \ne 0 : e^{-i\theta} w \in \Sigma_\varepsilon\}$ and the holomorphic logarithm branch $\log_\theta(w) = \log(e^{-i\theta} w) + i\theta$ satisfying $\exp(\log_\theta(w)) = w$.
2. **$q$-Borel transform of order $k$ (`PowerSeries.qBorelTransform`)**: $\hat{\mathcal{B}}_{q; k}(\sum a_n x^n) = \sum a_n q^{-k n(n-1)/2} \xi^n$.
3. **$q$-Exponential growth of order $\delta$ (`QDifference.HasQExpGrowthOn`)**: holomorphic continuation $G$ on $S(\theta, \varepsilon)$ satisfying $\|G(\xi)\| \le C \exp(\frac{1}{2 \delta \ln q} (\ln \|\xi\|)^2 + A |\ln \|\xi\||)$.
4. **Zhang $q$-Laplace integral (`QDifference.qLaplaceTransform`)**: $\mathcal{L}_{q; \delta}^\theta(G)(x) = \frac{1}{\sqrt{2\pi \delta \ln q}} \int_{\mathbb{R}} G(e^{t + i\theta}) \exp\!\big(-\frac{(t + i\theta - \ln_\theta(x))^2}{2 \delta \ln q} - \frac{t + i\theta - \ln_\theta(x)}{2} - \frac{\delta \ln q}{8}\big)\,dt$, together with the Gaussian moment formula `qLaplaceTransform_pow` mapping $\xi^n$ to $q^{\delta n(n-1)/2} x^n$.
5. **Multi-level `Gq`-summability (`QDifference.IsQGqSummableInDir`, `QDifference.IsQGqSummable`)**: inductive multi-level cascade along strictly increasing positive integer slopes $\vec k = (k_1 < \dots < k_m)$, returning convergence when $\vec k = \emptyset$ (`isQGqSummable_empty_iff`).
6. **Witnesses (under standard Lean axioms)**: convergence at level `[]`, unconditional single-level $1$-$Gq$- summability of every convergent power series (`IsConvergent.isQGqSummable_singleton`), exact single-level $1$-$Gq$-summability of the $q$-Euler series $\hat E_q(x) = \sum_{n \ge 0} (-1)^n q^{n(n-1)/2} x^n$ (`isQGqSummable_qEulerSeries_one`), and divergence failure of $Gq$-summability of level `[1]` for the cubic-exponential series $\sum q^{n^3} x^n$ (`not_isQGqSummable_superQuadratic`).

**Main declarations**

- `QDifference.realUnit`, `QDifference.coe_realUnit`: unit in `ℂˣ` attached to a real parameter `q > 1`.
- `QDifference.dirOpenSector`, `QDifference.sectorLog`, `QDifference.exp_sectorLog`, `QDifference.differentiableOn_sectorLog`: rotated sectors and holomorphic logarithm branches.
- `PowerSeries.qBorelTransform`, `PowerSeries.coeff_qBorelTransform`: $q$-Borel transform $\hat{\mathcal{B}}_{q; k}$.
- `QDifference.HasQExpGrowthOn`, `QDifference.qLaplaceTransform`, `QDifference.qLaplaceTransform_pow`: $q$-exponential growth and Zhang's $q$-Laplace integral.
- `QDifference.CanContinueCascade`, `QDifference.IsQGqSummableInDir`, `QDifference.IsQGqSummable`: multi-level `Gq`-summability in a direction and on the circle.
- `QDifference.isQGqSummable_empty_iff`, `QDifference.IsConvergent.isQGqSummable_singleton`, `QDifference.isQGqSummable_qEulerSeries_one`, `QDifference.not_isQGqSummable_superQuadratic`: pure base cases (under standard Lean axioms) and non-trivial witnesses.

**Sources**: [Ernst 2012](https://doi.org/10.1007/978-3-0348-0431-8), *A Comprehensive Treatment of q-Calculus*; [Annaby & Mansour 2012](https://doi.org/10.1007/978-3-642-30898-7), *q-Fractional Calculus and Equations*; [Marotte & Zhang 2000](https://doi.org/10.5802/aif.1809), *Multisommabilité des séries entières solutions formelles d'une équation aux q-différences linéaire analytique*; [Zhang 2000](https://doi.org/10.1016/s0764-4442(00)00327-x), *Transformations de q-Borel–Laplace au moyen de la fonction thêta de Jacobi*


