# Difference Equation

Area `PaperLib.Analysis.DifferenceEquation` of DeepMind's PaperLib: 31 modules, 1,693 public theorems, 206 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AsymptoticStability/GronwallSchurStein` | 19 | Discrete Grönwall–Bihari Inequalities, Schur–Cohn–Jury Criteria, and Stein Lyapunov Stability |
| `AsymptoticStability/PoincarePerronVolterra` | 22 | Discrete Exponential Dichotomy, Poincaré–Perron Persistence, and Volterra Resolvent Stability |
| `Basic` | 58 | Homogeneous Order-Two Difference Equations, Casoratians, and Minimal Solutions |
| `BirkhoffAdams` | 22 | Birkhoff–Adams Super-Polynomial Perturbations and Variation-of-Parameters Contractions |
| `BirkhoffAdamsDistinct` | 11 | Birkhoff–Adams Analytic Realizations for Simple Roots and Subexponential Double Roots |
| `BirkhoffAdamsFormal` | 94 | Birkhoff–Adams Formal Series, Borel–Ritt Ansätze, and Casoratian Asymptotics |
| `BirkhoffAdamsFrobenius` | 11 | Birkhoff–Adams Double-Root Frobenius Realizations and Minimal Solutions |
| `BoundedVariation` | 24 | Bounded-Variation Oscillatory Asymptotics for Second-Order Difference Equations |
| `DiscreteHardy/Basic` | 61 | Discrete Lattice Hardy Spaces, Energies, and Shell Counts |
| `DiscreteHardy/ContinuumUpper` | 22 | Continuum Rayleigh Upper Bound for the Discrete Hardy Constant |
| `DiscreteHardy/EdgeDecomposition` | 32 | Reciprocal Edge Decompositions, Finite Gluing, and Affine Minorants |
| `DiscreteODE` | 33 | Discrete Ordinary Differential Equations and Initial Value Problems |
| `FractionalDifference/Basic` | 107 | Discrete Fractional Sums, Caputo-Like Differences, and Z-Transforms |
| `FractionalDifference/BinomialKernel` | 60 | Generalized Binomial Memory Kernel and Fractional Difference Convolutions |
| `FractionalDifference/CardioidRegion` | 26 | Fractional-Difference Cardioid Stability Region |
| `FractionalDifference/CausalWiener` | 109 | Causal $\ell^1(\mathbb{N}, \mathbb{C})$ Convolution Algebra and the Analytic Wiener $1/f$ Theorem |
| `FractionalDifference/LinearStability` | 51 | Asymptotic Stability of Constant-Order Linear Fractional Difference Systems |
| `FractionalDifference/ZTransform` | 140 | Discrete Fractional Calculus, Volterra Equivalence, and Unilateral Z-Transforms |
| `LatticeDifferential/BesselKernel` | 74 | Lattice Heat Kernels, Dirichlet Kernels, and Laurent Generating Series |
| `LatticeDifferential/BesselLaplace` | 38 | Laplace Transforms of Integer-Order Modified Bessel Functions and Lattice Heat Kernels |
| `LatticeDifferential/ExponentialShiftLimit` | 20 | Asymptotic Limits of Exponential Shift Integral Equations |
| `LatticeDifferential/LaplaceAsymptotics` | 25 | Laplace-Type and Oscillatory Integral Asymptotics on `[0, π]` |
| `LatticeDifferential/LinearEquation` | 30 | Linear Lattice Differential Equations |
| `LinearCasorati/CasoratiAbelVariation` | 62 | Falling-Power Finite Calculus, Casorati–Abel Determinants, and Discrete Variation of Constants |
| `PoincarePerron` | 20 | Pincherle, Poincaré–Perron, Levinson–Elaydi, Coffman, and Kreuser–Perron Theorems |
| `TimeScale/Defs` | 207 | Time Scales, Jump Operators, and the Hilger Delta Derivative |
| `TimeScale/Exponential` | 60 | The Time-Scale Exponential Function and Variation of Parameters |
| `TimeScale/FloorProj` | 52 | Left-Endpoint Floor Projection, Step Extensions, and Mean Value Inequalities |
| `TimeScale/Integral` | 43 | The Hilger Delta Integral, Fundamental Theorem of Calculus, and Quadratic Extensions |
| `TimeScale/RdContinuous` | 72 | Right-Dense Continuity and Regularity Spaces on Time Scales |
| `TimeScale/Regressive` | 88 | Regressive Functions, the Hilger Circle Group, and the Cylinder Transform |

### Discrete Grönwall–Bihari Inequalities, Schur–Cohn–Jury Criteria, and Stein Lyapunov Stability

`PaperLib.Analysis.DifferenceEquation.AsymptoticStability.GronwallSchurStein` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DifferenceEquation/AsymptoticStability/GronwallSchurStein.lean) · 19 public theorems · 2 definitions · 579 lines

This module develops classical stability inequalities and algebraic matrix/polynomial stability criteria for linear and nonlinear difference equations on `ℕ`, proved completely under standard Lean axioms:

1. **Discrete Grönwall and Bihari–LaSalle inequalities**: `PaperLib.Analysis.DifferenceCalculus.discreteGronwall_multiplicative_le`, exponential and monotone forcing variants, `PaperLib.Analysis.DifferenceCalculus.discreteBihari_integral_le` on the canonical primitive `ODE.bihariPrimitive`, and its power-law specialization `PaperLib.Analysis.DifferenceCalculus.discreteBihari_rpow_le`.
2. **Schur–Cohn–Jury unit-disk root criteria**: `PaperLib.Analysis.DifferenceCalculus.schurCohn_quadratic_cubic_iff`, `Fin 2` and `Fin 3` companion-matrix Schur-stability characterizations, and necessary Jury positivity at `z = 1`.
3. **Stein discrete Lyapunov characterization**: `PaperLib.Analysis.DifferenceCalculus.discreteLyapunov_stein_stability_iff` characterizing complex Schur stability `spectralRadius ℂ A < 1` via unique positive-definite solutions of `Aᴴ * P * A - P = -Q`, together with its existential and real-matrix specializations.

**Public declarations** (extracted from source; the module docstring lists none)

`discreteGronwall_multiplicative_le`, `discreteGronwall_exp_le`, `discreteGronwall_monotone_le`, `discreteBihari_integral_le`, `discreteBihari_rpow_le`, `schurCohn_quadratic_cubic_iff`, `companionMatrix_finTwo_isSchurStable_iff`, `charpoly_companionMatrix_finThree`, `companionMatrix_finThree_isSchurStable_iff`, `jury_necessary_eval_one_pos`, `complexSteinOp`, `complexSteinOp_def`, `complexSteinSeries`, `complexSteinSeries_def`, `summable_complexSteinSeries`, `complexSteinOp_complexSteinSeries`, `eq_complexSteinSeries_of_eq`, `posDef_complexSteinSeries`, `discreteLyapunov_stein_exists_iff`, `discreteLyapunov_stein_stability_iff`, `discreteLyapunov_stein_real_stability_iff`

**Literature-linked results**

- *theorem, close match* — Proved results on discrete Gronwall-Volterra stability, exponential dichotomies, conservation-law schemes, and Gauss contiguous hypergeometric recurrences in DifferenceEquation.AsymptoticStability.GronwallSchurStein (Discrete Grönwall-Bihari Inequalities, Schur-Cohn-Jury Criteria, and Stein Lyapunov Stability). (15 declarations; Dixon & McKee 1986; Clark 1987; Pituk 2002)
- *theorem, close match* — Proved results on discrete Gronwall-Volterra stability, exponential dichotomies, conservation-law schemes, and Gauss contiguous hypergeometric recurrences in DifferenceEquation.AsymptoticStability.GronwallSchurStein (Discrete Grönwall-Bihari Inequalities, Schur-Cohn-Jury Criteria, and Stein Lyapunov Stability). (4 declarations; Dixon & McKee 1986; Clark 1987; Pituk 2002)

**Sources**: [Elaydi 1999](https://doi.org/10.1007/978-1-4757-3110-1), *An Introduction to Difference Equations*; [Cesari 1959](https://doi.org/10.1007/978-3-662-40368-6), *Asymptotic Behavior and Stability Problems in Ordinary Differential Equations*; [Dixon & McKee 1986](https://doi.org/10.1002/zamm.19860661107), *Weakly Singular Discrete Gronwall Inequalities*; [Clark 1987](https://doi.org/10.1016/0166-218x(87)90064-3), *Short proof of a discrete Gronwall inequality*; [Pituk 2002](https://doi.org/10.1080/10236190211954), *More on Poincaré's and Perron's Theorems for Difference Equations*


### Discrete Exponential Dichotomy, Poincaré–Perron Persistence, and Volterra Resolvent Stability

`PaperLib.Analysis.DifferenceEquation.AsymptoticStability.PoincarePerronVolterra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DifferenceEquation/AsymptoticStability/PoincarePerronVolterra.lean) · 22 public theorems · 9 definitions · 960 lines

This module establishes the Banach-space dichotomy perturbation theory and causal `ℓ¹` convolution resolvent stability theory for difference equations on `ℕ`, proved completely under standard Lean axioms:

1. **Discrete exponential dichotomy and `ℓ^∞`/`c_0` persistence (Poincaré-type growth)**: `PaperLib.Analysis.DifferenceCalculus.DiscreteExpDichotomy`, the discrete Green operator `PaperLib.Analysis.DifferenceCalculus.DiscreteExpDichotomy.greenOp`, persistence and uniqueness of bounded and exponentially decaying solutions under small `ℓ^∞` perturbations via Banach contraction (`PaperLib.Analysis.DifferenceCalculus.discreteDichotomy_lInf_perturbation_expDecay`), and tail exponential decay under `c_0` perturbations (`PaperLib.Analysis.DifferenceCalculus.poincarePerron_c0_perturbation_expDecay`).
2. **Discrete Volterra convolution equations and Paley–Wiener `ℓ¹`-resolvent stability**: built directly on the canonical causal Banach algebra `PaperLib.DiscreteConvolution.CausalLpOneAlgebra` (`PaperLib.Analysis.DifferenceEquation.FractionalDifference.CausalWiener`), establishing exact resolvent variation of constants (`PaperLib.Analysis.DifferenceCalculus.volterra_variationOfConstants`), solution producers (`PaperLib.Analysis.DifferenceCalculus.isVolterraDiffSol_volterraResolvent` and `PaperLib.Analysis.DifferenceCalculus.isVolterraDiffSol_variationOfConstants`), the full bidirectional resolvent stability theorem `PaperLib.Analysis.DifferenceCalculus.volterraDifference_l1_resolvent_stability`, `ℓ¹`/BIBO bounds, and private non-vacuity and sharpness witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`opTransition`, `opTransition_self`, `opTransition_succ_left`, `DiscreteExpDichotomy`, `DiscreteExpDichotomy.shift`, `DiscreteExpDichotomy.weightedGreenConst`, `DiscreteExpDichotomy.weightedGreenConst_pos`, `DiscreteExpDichotomy.greenOp`, `DiscreteExpDichotomy.norm_greenOp_le`, `DiscreteExpDichotomy.greenOp_step`, `DiscreteExpDichotomy.proj_zero_greenOp`, `DiscreteExpDichotomy.greenOp_sub`, `DiscreteExpDichotomy.eq_hom_add_greenOp_of_bounded`, `discreteDichotomy_lInf_perturbation_expDecay`, `poincarePerron_c0_perturbation_expDecay`, `IsVolterraDiffSol`, `isVolterraDiffSol_def`, `isVolterraDiffSol_iff`, `volterraResolvent`, `volterraResolvent_zero`, `volterraResolvent_succ`, `isVolterraDiffSol_volterraResolvent`, `volterra_variationOfConstants`, `isVolterraDiffSol_variationOfConstants`, `volterraSymbol`, `evalDisk_volterraSymbol`, `volterraDifference_l1_resolvent_stability`, `volterraDifference_hom_l1_and_tendsto_zero`, `volterraDifference_bibo_bound`, `volterraDifference_l1_of_norm_sum_lt_one`

**Literature-linked results**

- *theorem, close match* — Proved results on discrete Gronwall-Volterra stability, exponential dichotomies, conservation-law schemes, and Gauss contiguous hypergeometric recurrences in DifferenceEquation.AsymptoticStability.PoincarePerronVolterra (Discrete Exponential Dichotomy, Poincaré-Perron Persistence, and Volterra Resolvent Stability). (15 declarations; Dixon & McKee 1986; Clark 1987; Pituk 2002)
- *theorem, close match* — Proved results on discrete Gronwall-Volterra stability, exponential dichotomies, conservation-law schemes, and Gauss contiguous hypergeometric recurrences in DifferenceEquation.AsymptoticStability.PoincarePerronVolterra (Discrete Exponential Dichotomy, Poincaré-Perron Persistence, and Volterra Resolvent Stability). (7 declarations; Dixon & McKee 1986; Clark 1987; Pituk 2002)

**Sources**: [Elaydi 1999](https://doi.org/10.1007/978-1-4757-3110-1), *An Introduction to Difference Equations*; [Cesari 1959](https://doi.org/10.1007/978-3-662-40368-6), *Asymptotic Behavior and Stability Problems in Ordinary Differential Equations*; [Dixon & McKee 1986](https://doi.org/10.1002/zamm.19860661107), *Weakly Singular Discrete Gronwall Inequalities*; [Clark 1987](https://doi.org/10.1016/0166-218x(87)90064-3), *Short proof of a discrete Gronwall inequality*; [Pituk 2002](https://doi.org/10.1080/10236190211954), *More on Poincaré's and Perron's Theorems for Difference Equations*


### Homogeneous Order-Two Difference Equations, Casoratians, and Minimal Solutions

`PaperLib.Analysis.DifferenceEquation.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DifferenceEquation/Basic.lean) · 58 public theorems · 6 definitions · 1,193 lines

Flags: 1 formalization caveat

This module develops foundational algebraic and analytic infrastructure for linear homogeneous second-order difference equations `x (n + 2) = p n * x (n + 1) + q n * x n`:

1. **Tail and global solution predicates (`DifferenceEquation.IsOrderTwoSolFrom`, `DifferenceEquation.IsOrderTwoSol`)**: linearity, uniqueness from two consecutive values, shift equivalence, and explicit backward extension from a tail index `N` whenever `q k ≠ 0` for `k < N` (`DifferenceEquation.extendFromTail`).
2. **Discrete Casoratian and variation of parameters (`DifferenceEquation.casoratian`)**: one-step and `m`-step product identities, basis spanning without nonvanishing hypotheses on `q`, and discrete Lagrange variation of parameters (`DifferenceEquation.isOrderTwoSolFrom_of_casoratian_variation`).
3. **Minimal (subdominant) solutions (`DifferenceEquation.IsMinimalSol`)**: uniqueness up to nonzero scalar multiple, automatic nonvanishing of the Casoratian with any non-proportional eventually nonzero solution (`DifferenceEquation.casoratian_ne_zero_of_tendsto_div_zero`), and characterization and backward extension of minimality without requiring `q n ≠ 0` on the tail (`DifferenceEquation.isMinimalSol_of_tendsto_div_zero`, `DifferenceEquation.isMinimalSol_extendFromTail`).
4. **Weighted sequence contractions, discrete tail envelopes, and infinite products**: pointwise-box Banach fixed-point theorem (`DifferenceEquation.exists_seq_fixedPoint_of_contraction`), backward one-step fixed points (`DifferenceEquation.exists_tail_backward_fixedPoint`), `c₀`/`ℓ¹`/`ℓ²` step-envelope propagation (`DifferenceEquation.tendsto_zero_of_le_add_mul`, `DifferenceEquation.summable_of_le_add_mul`, `DifferenceEquation.summable_sq_of_le_add_mul`), and convergent nonvanishing infinite products over complete normed fields (`DifferenceEquation.tendsto_prod_one_add_of_summable_norm`, `DifferenceEquation.tendsto_div_prod_of_ratio_summable`).

**Main declarations**

- `DifferenceEquation.IsOrderTwoSolFrom`, `DifferenceEquation.IsOrderTwoSol`, `DifferenceEquation.extendFromTail`, `DifferenceEquation.isOrderTwoSol_extendFromTail`
- `DifferenceEquation.casoratian`, `DifferenceEquation.casoratian_eq_prod_of_isOrderTwoSol`, `DifferenceEquation.exists_linear_comb_of_casoratian_ne_zero`, `DifferenceEquation.isOrderTwoSolFrom_of_casoratian_variation`
- `DifferenceEquation.IsMinimalSol`, `DifferenceEquation.IsMinimalSol.unique_up_to_const`, `DifferenceEquation.casoratian_ne_zero_of_tendsto_div_zero`, `DifferenceEquation.isMinimalSol_of_tendsto_div_zero`, `DifferenceEquation.isMinimalSol_extendFromTail`
- `DifferenceEquation.exists_seq_fixedPoint_of_contraction`, `DifferenceEquation.exists_tail_backward_fixedPoint`
- `DifferenceEquation.tendsto_zero_of_le_add_mul`, `DifferenceEquation.summable_of_le_add_mul`, `DifferenceEquation.summable_sq_of_le_add_mul`
- `DifferenceEquation.tendsto_prod_one_add_of_summable_norm`, `DifferenceEquation.tendsto_div_prod_of_ratio_summable`

**Literature-linked results**

- *theorem, close match* — Proved results on linear recurrence equations, Poincare-Perron asymptotic ratios, Pincherle's theorem, and Birkhoff-Adams formal series in DifferenceEquation.Basic (Homogeneous Order-Two Difference Equations, Casoratians, and Minimal Solutions). (15 declarations; Gautschi 1967; Pituk 2002; Birkhoff 1930)
- *theorem, close match* — Proved results on linear recurrence equations, Poincare-Perron asymptotic ratios, Pincherle's theorem, and Birkhoff-Adams formal series in DifferenceEquation.Basic (Homogeneous Order-Two Difference Equations, Casoratians, and Minimal Solutions). (15 declarations; Gautschi 1967; Pituk 2002; Birkhoff 1930)
- *theorem, close match* — Proved results on linear recurrence equations, Poincare-Perron asymptotic ratios, Pincherle's theorem, and Birkhoff-Adams formal series in DifferenceEquation.Basic (Homogeneous Order-Two Difference Equations, Casoratians, and Minimal Solutions). (15 declarations; Gautschi 1967; Pituk 2002; Birkhoff 1930)
- *theorem, close match* — Proved results on linear recurrence equations, Poincare-Perron asymptotic ratios, Pincherle's theorem, and Birkhoff-Adams formal series in DifferenceEquation.Basic (Homogeneous Order-Two Difference Equations, Casoratians, and Minimal Solutions). (13 declarations; Gautschi 1967; Pituk 2002; Birkhoff 1930)

**Sources**: [Elaydi 1999](https://doi.org/10.1007/978-1-4757-3110-1), *An Introduction to Difference Equations*; [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*; [Gautschi 1967](https://doi.org/10.1137/1009002), *Computational Aspects of Three-Term Recurrence Relations*; [Pituk 2002](https://doi.org/10.1080/10236190211954), *More on Poincaré's and Perron's Theorems for Difference Equations*; [Birkhoff 1930](https://doi.org/10.1007/bf02547522), *Formal theory of irregular linear difference equations*


### Birkhoff–Adams Super-Polynomial Perturbations and Variation-of-Parameters Contractions

`PaperLib.Analysis.DifferenceEquation.BirkhoffAdams` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DifferenceEquation/BirkhoffAdams.lean) · 22 public theorems · 0 definitions · 1,284 lines

Analytic perturbation infrastructure and variation-of-parameters Banach contraction engines for realizing formal Birkhoff–Adams asymptotic series as genuine solutions of second-order linear difference equations $x(n + 2) = p(n)\,x(n + 1) + q(n)\,x(n)$:

1. **Super-polynomial Poincaré scale perturbations and growth bounds**: invariance of all-orders Poincaré asymptotic expansions along `invNatScale` and `invSqrtNatScale` under super-polynomial $O(n^{-M})$ perturbations (`hasAllOrders_add_superpoly_invNat`, `hasAllOrders_add_superpoly_invSqrtNat`), closure of super-polynomial decay under polynomial and logarithmic multiplication and index shifts, leading limits of Borel–Ritt realizations, and subexponential decay bounds (`exp_neg_mul_sqrt_isBigO`, `sqrt_sub_sqrt_ge`).
2. **Casoratian perturbation limit (`casoratian_perturb_tendsto`)**: preservation of weighted normalized Casoratian limits $w(n)\,W(x_1, x_2)(n + 1) / (s_1(n + 1)\,s_2(n + 1)) \to L$ when $(x_i - y_i) / s_i$ decays super-polynomially to all orders.
3. **Super-polynomial variation-of-parameters contraction engines**: backward-only, subdominant, and dominant weighted-box contractions (`exists_variation_backward`, `exists_variation_subdominant`, `exists_variation_dominant`) converting ansatz pairs with super-polynomial residuals into genuine tail solutions whose variation coefficients match prescribed constants up to super-polynomial $O(n^{-M})$ error for every $M \in \mathbb{N}$.

**Main declarations**

- `DifferenceEquation.invNatScale_isBigO_of_superpoly`, `DifferenceEquation.invSqrtNatScale_isBigO_of_superpoly`, `DifferenceEquation.hasAllOrders_add_superpoly_invNat`, `DifferenceEquation.hasAllOrders_add_superpoly_invSqrtNat`
- `DifferenceEquation.isBigO_superpoly_mul_pow`, `DifferenceEquation.isBigO_superpoly_mul_one`, `DifferenceEquation.isBigO_superpoly_mul_log`, `DifferenceEquation.isBigO_superpoly_shift`, `DifferenceEquation.isBigO_shift_one`
- `DifferenceEquation.tendsto_borelRittNat_atTop`, `DifferenceEquation.tendsto_borelRittSqrtNat_atTop`, `DifferenceEquation.tendsto_one_add_inv_cpow_atTop`, `DifferenceEquation.isBigO_cpow_nat_le`, `DifferenceEquation.tendsto_rpow_zero_of_re_neg`, `DifferenceEquation.tendsto_exp_neg_sqrt_zero`, `DifferenceEquation.exp_neg_mul_sqrt_isBigO`, `DifferenceEquation.sqrt_sub_sqrt_ge`, `DifferenceEquation.tendsto_pow_nat_mul_rpow_zero`
- `DifferenceEquation.casoratian_perturb_tendsto`
- `DifferenceEquation.exists_variation_backward`, `DifferenceEquation.exists_variation_subdominant`, `DifferenceEquation.exists_variation_dominant`

**Literature-linked results**

- *theorem, close match* — Proved results on linear recurrence equations, Poincare-Perron asymptotic ratios, Pincherle's theorem, and Birkhoff-Adams formal series in DifferenceEquation.BirkhoffAdams (Birkhoff-Adams Super-Polynomial Perturbations and Variation-of-Parameters Contractions). (15 declarations; Birkhoff 1930; Adams 1928; Pituk 2002)
- *theorem, close match* — Proved results on linear recurrence equations, Poincare-Perron asymptotic ratios, Pincherle's theorem, and Birkhoff-Adams formal series in DifferenceEquation.BirkhoffAdams (Birkhoff-Adams Super-Polynomial Perturbations and Variation-of-Parameters Contractions). (7 declarations; Birkhoff 1930; Adams 1928; Pituk 2002)

**Sources**: [Elaydi 1999](https://doi.org/10.1007/978-1-4757-3110-1), *An Introduction to Difference Equations*; [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*; [Birkhoff 1930](https://doi.org/10.1007/bf02547522), *Formal theory of irregular linear difference equations*; [Adams 1928](https://doi.org/10.1090/s0002-9947-1928-1501443-6), *On the Irregular Cases of the Linear Ordinary Difference Equation*; [Pituk 2002](https://doi.org/10.1080/10236190211954), *More on Poincaré's and Perron's Theorems for Difference Equations*


### Birkhoff–Adams Analytic Realizations for Simple Roots and Subexponential Double Roots

`PaperLib.Analysis.DifferenceEquation.BirkhoffAdamsDistinct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DifferenceEquation/BirkhoffAdamsDistinct.lean) · 11 public theorems · 2 definitions · 1,489 lines

Analytic existence, Poincaré asymptotic expansions, global extension, minimality, and equimodular non-minimality for second-order homogeneous linear difference equations $y(n + 2) + A(n)\,y(n + 1) + B(n)\,y(n) = 0$ whose coefficients $A, B \colon \mathbb{N} \to \mathbb{C}$ admit all-orders Poincaré expansions along `invNatScale`:

1. **Real–complex minimal solution bridge**: exact equivalence between real and complex minimal solutions (`exists_isMinimalSol_real_iff_complex`), plus initial-ratio reality and normalized real minimal solution extraction (`exists_isMinimalSol_real_of_complex_ne_zero`).
2. **Simple characteristic roots (`r₁ ≠ r₂`)**: algebraic root identities (`ba_distinct_char_props`), tail and global analytic bases with all-orders `invNatScale` expansions and Casoratian limit `r₂ - r₁` (`exists_birkhoff_adams_distinct`, `exists_birkhoff_adams_distinct_global`), subdominant minimality, and non-existence of minimal solutions in the equimodular equal-exponent regime (`not_exists_isMinimalSol_of_birkhoff_adams_distinct_equimodular`).
3. **Subexponential double-root regime (`a 0 = -2 * r`, `b 0 = r ^ 2`, `a 1 * r + b 1 ≠ 0`)**: tail and global analytic bases with all-orders `invSqrtNatScale` expansions, Casoratian limit `r * γ`, and subdominant minimality when `0 < γ.re` (`exists_birkhoff_adams_subexp`, `exists_birkhoff_adams_subexp_global`).
4. **Concrete examples**: a non-constant rational distinct-root equation with a real minimal solution, an equimodular constant-coefficient equation admitting no minimal solution, and a non-constant rational subexponential double-root equation with a real minimal solution.

**Main declarations**

- `DifferenceEquation.exists_isMinimalSol_real_iff_complex`, `DifferenceEquation.exists_isMinimalSol_real_of_complex_ne_zero`
- `DifferenceEquation.ba_distinct_char_props`, `DifferenceEquation.exists_birkhoff_adams_distinct`, `DifferenceEquation.exists_birkhoff_adams_distinct_global`, `DifferenceEquation.not_exists_isMinimalSol_of_birkhoff_adams_distinct_equimodular`
- `DifferenceEquation.exists_birkhoff_adams_subexp`, `DifferenceEquation.exists_birkhoff_adams_subexp_global`
- `DifferenceEquation.witness_rational_distinct_minimal`, `DifferenceEquation.witness_equimodular_no_minimal`, `DifferenceEquation.witness_rational_subexp_minimal`

**Literature-linked results**

- *theorem, close match* — Proved results on linear recurrence equations, Poincare-Perron asymptotic ratios, Pincherle's theorem, and Birkhoff-Adams formal series in DifferenceEquation.BirkhoffAdamsDistinct (Birkhoff-Adams Analytic Realizations for Simple Roots and Subexponential Double Roots). (11 declarations; Birkhoff 1930; Adams 1928; Pituk 2002)

**Sources**: [Elaydi 1999](https://doi.org/10.1007/978-1-4757-3110-1), *An Introduction to Difference Equations*; [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*; [Birkhoff 1930](https://doi.org/10.1007/bf02547522), *Formal theory of irregular linear difference equations*; [Adams 1928](https://doi.org/10.1090/s0002-9947-1928-1501443-6), *On the Irregular Cases of the Linear Ordinary Difference Equation*; [Pituk 2002](https://doi.org/10.1080/10236190211954), *More on Poincaré's and Perron's Theorems for Difference Equations*


### Birkhoff–Adams Formal Series, Borel–Ritt Ansätze, and Casoratian Asymptotics

`PaperLib.Analysis.DifferenceEquation.BirkhoffAdamsFormal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DifferenceEquation/BirkhoffAdamsFormal.lean) · 94 public theorems · 26 definitions · 1,485 lines

Flags: 6 formalization caveats

Formal asymptotic series, Borel–Ritt realizations, super-polynomial residual bounds, and Casoratian limits for $y(n + 2) + A(n)\,y(n + 1) + B(n)\,y(n) = 0$ with all-orders Poincaré expansions along $n^{-k}$ and $b_0 \neq 0$.

**Main declarations**

- **Scales & shift calculus**: `invNatScale`, `invSqrtNatScale`, `borelRittNat`, `borelRittSqrtNat`, `hasAllOrdersPoincareExpansion_of_hasFPowerSeriesAt`, `genBinom`, `baLogCoeff`, `hasAllOrdersPoincareExpansion_shift_invNat`, `baOpCoeff`, `hasAllOrdersPoincareExpansion_baPowerOp`, `baSubShiftFun`, `baSubShiftCoeff`, `baSubOpCoeff`, `hasAllOrdersPoincareExpansion_baSubOp`.
- **Distinct roots**: `baDistinctExp`, `baDistinctCoeff`, `baDistinctAnsatz`, `baDistinctAnsatz_residual_isBigO`, `baDistinctAnsatz_casoratian_tendsto`.
- **Subexponential double root**: `baSubExp`, `baSubCoeff`, `baSubCoeff_one`, `baSubAnsatz`, `baSubAnsatz_residual_isBigO`, `baSubAnsatz_casoratian_tendsto`.
- **Frobenius double root**: `baIndicial`, `baFrobCoeff`, `baFrobAnsatz`, `baLogForcingCoeff`, `baFrobLogConst`, `baFrobLogShiftCoeff`, `baFrobLogAnsatzPos`, `baFrobEqualCoeff`, `baFrobEqualAnsatzPos`, and their residual and Casoratian theorems.

**Literature-linked results**

- *theorem, close match* — Proved results on linear recurrence equations, Poincare-Perron asymptotic ratios, Pincherle's theorem, and Birkhoff-Adams formal series in DifferenceEquation.BirkhoffAdamsFormal (Birkhoff-Adams Formal Series, Borel-Ritt Ansätze, and Casoratian Asymptotics). (15 declarations; Birkhoff 1930; Adams 1928; Pituk 2002)
- *theorem, close match* — Proved results on linear recurrence equations, Poincare-Perron asymptotic ratios, Pincherle's theorem, and Birkhoff-Adams formal series in DifferenceEquation.BirkhoffAdamsFormal (Birkhoff-Adams Formal Series, Borel-Ritt Ansätze, and Casoratian Asymptotics). (15 declarations; Birkhoff 1930; Adams 1928; Pituk 2002)
- *theorem, close match* — Proved results on linear recurrence equations, Poincare-Perron asymptotic ratios, Pincherle's theorem, and Birkhoff-Adams formal series in DifferenceEquation.BirkhoffAdamsFormal (Birkhoff-Adams Formal Series, Borel-Ritt Ansätze, and Casoratian Asymptotics). (15 declarations; Birkhoff 1930; Adams 1928; Pituk 2002)
- *theorem, close match* — Proved results on linear recurrence equations, Poincare-Perron asymptotic ratios, Pincherle's theorem, and Birkhoff-Adams formal series in DifferenceEquation.BirkhoffAdamsFormal (Birkhoff-Adams Formal Series, Borel-Ritt Ansätze, and Casoratian Asymptotics). (15 declarations; Birkhoff 1930; Adams 1928; Pituk 2002)
- *theorem, close match* — Proved results on linear recurrence equations, Poincare-Perron asymptotic ratios, Pincherle's theorem, and Birkhoff-Adams formal series in DifferenceEquation.BirkhoffAdamsFormal (Birkhoff-Adams Formal Series, Borel-Ritt Ansätze, and Casoratian Asymptotics). (15 declarations; Birkhoff 1930; Adams 1928; Pituk 2002)
- *theorem, close match* — Proved results on linear recurrence equations, Poincare-Perron asymptotic ratios, Pincherle's theorem, and Birkhoff-Adams formal series in DifferenceEquation.BirkhoffAdamsFormal (Birkhoff-Adams Formal Series, Borel-Ritt Ansätze, and Casoratian Asymptotics). (15 declarations; Birkhoff 1930; Adams 1928; Pituk 2002)
- *theorem, close match* — Proved results on linear recurrence equations, Poincare-Perron asymptotic ratios, Pincherle's theorem, and Birkhoff-Adams formal series in DifferenceEquation.BirkhoffAdamsFormal (Birkhoff-Adams Formal Series, Borel-Ritt Ansätze, and Casoratian Asymptotics). (4 declarations; Birkhoff 1930; Adams 1928; Pituk 2002)

**Sources**: [Elaydi 1999](https://doi.org/10.1007/978-1-4757-3110-1), *An Introduction to Difference Equations*; [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*; [Birkhoff 1930](https://doi.org/10.1007/bf02547522), *Formal theory of irregular linear difference equations*; [Adams 1928](https://doi.org/10.1090/s0002-9947-1928-1501443-6), *On the Irregular Cases of the Linear Ordinary Difference Equation*; [Pituk 2002](https://doi.org/10.1080/10236190211954), *More on Poincaré's and Perron's Theorems for Difference Equations*


### Birkhoff–Adams Double-Root Frobenius Realizations and Minimal Solutions

`PaperLib.Analysis.DifferenceEquation.BirkhoffAdamsFrobenius` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DifferenceEquation/BirkhoffAdamsFrobenius.lean) · 11 public theorems · 0 definitions · 1,395 lines

Analytic realization and Casoratian/minimality theory for homogeneous second-order complex linear difference equations $x(n + 2) + A(n)\,x(n + 1) + B(n)\,x(n) = 0$ whose coefficient sequences admit all-orders Poincaré expansions $A(n) \sim \sum_{k=0}^\infty a_k n^{-k}$ and $B(n) \sim \sum_{k=0}^\infty b_k n^{-k}$ in the regular-singular Frobenius double-root case $a_0 = -2 r$, $b_0 = r^2$ ($r \neq 0$), and $a_1 r + b_1 = 0$:

1. **Indicial polynomial factorizations**: algebraic factorization of the indicial quadratic `baIndicial a b r β` for distinct roots (`baIndicial_eq_mul_of_roots`) and characterization of repeated indicial roots (`baIndicial_eq_sq_iff`).
2. **Nonresonant Frobenius regime**: tail and global asymptotic bases (`exists_birkhoff_adams_frob_nonres`, `exists_birkhoff_adams_frob_nonres_global`) when the indicial roots $\alpha_1 \neq \alpha_2$ do not differ by a nonzero integer, together with minimality of $x_1$ when $\mathrm{Re}(\alpha_1) < \mathrm{Re}(\alpha_2)$.
3. **Resonant integer-difference logarithmic Frobenius regime**: tail and global asymptotic bases (`exists_birkhoff_adams_frob_log_res`, `exists_birkhoff_adams_frob_log_res_global`) when $\alpha_+ - \alpha_- = k \ge 1$, realizing the logarithmic coupling term `baFrobLogConst a b r αp αm k * xMinus n * Complex.log n` and unconditional minimality of `xMinus`.
4. **Equal indicial-root logarithmic Frobenius regime**: tail and global asymptotic bases (`exists_birkhoff_adams_frob_equal`, `exists_birkhoff_adams_frob_equal_global`) when $\mathrm{baIndicial}(\beta) = r^2 (\beta - \alpha)^2$, realizing the pure logarithmic second solution $x_+(n) \sim x_-(n) \log n$ and unconditional minimality of `xMinus`.
5. **Active rational-coefficient witnesses**: explicit rational-coefficient difference equations instantiating the equal-root, nonresonant fractional-exponent, and resonant integer-difference Frobenius regimes with global minimal solutions (`exists_frob_equal_harmonic_witness`, `exists_frob_nonres_half_witness`, `exists_frob_log_res_witness`).

**Main declarations**

- `DifferenceEquation.baIndicial_eq_mul_of_roots`, `DifferenceEquation.baIndicial_eq_sq_iff`
- `DifferenceEquation.exists_birkhoff_adams_frob_nonres`, `DifferenceEquation.exists_birkhoff_adams_frob_nonres_global`
- `DifferenceEquation.exists_birkhoff_adams_frob_log_res`, `DifferenceEquation.exists_birkhoff_adams_frob_log_res_global`
- `DifferenceEquation.exists_birkhoff_adams_frob_equal`, `DifferenceEquation.exists_birkhoff_adams_frob_equal_global`
- `DifferenceEquation.exists_frob_equal_harmonic_witness`, `DifferenceEquation.exists_frob_nonres_half_witness`, `DifferenceEquation.exists_frob_log_res_witness`

**Literature-linked results**

- *theorem, close match* — Proved results on linear recurrence equations, Poincare-Perron asymptotic ratios, Pincherle's theorem, and Birkhoff-Adams formal series in DifferenceEquation.BirkhoffAdamsFrobenius (Birkhoff-Adams Double-Root Frobenius Realizations and Minimal Solutions). (11 declarations; Birkhoff 1930; Adams 1928; Pituk 2002)

**Sources**: [Elaydi 1999](https://doi.org/10.1007/978-1-4757-3110-1), *An Introduction to Difference Equations*; [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*; [Birkhoff 1930](https://doi.org/10.1007/bf02547522), *Formal theory of irregular linear difference equations*; [Adams 1928](https://doi.org/10.1090/s0002-9947-1928-1501443-6), *On the Irregular Cases of the Linear Ordinary Difference Equation*; [Pituk 2002](https://doi.org/10.1080/10236190211954), *More on Poincaré's and Perron's Theorems for Difference Equations*


### Bounded-Variation Oscillatory Asymptotics for Second-Order Difference Equations

`PaperLib.Analysis.DifferenceEquation.BoundedVariation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DifferenceEquation/BoundedVariation.lean) · 24 public theorems · 3 definitions · 1,025 lines

This module develops the discrete Levinson–Elaydi bounded-variation asymptotic basis and the resulting non-existence of minimal solutions for normalized real-coefficient second-order linear difference equations `y (n + 2) = 2 * y (n + 1) - c n * y n` in the elliptic (oscillatory) regime where `c : ℕ → ℝ` satisfies `c n → q` with `1 < q` and `∑ |c (n + 1) - c n| < ∞`.

**Main declarations**

- `DifferenceEquation.bvRootPos`, `DifferenceEquation.bvRootNeg`
- `DifferenceEquation.exists_boundedVariation_asymptotic_tail`, `DifferenceEquation.exists_boundedVariation_asymptotic_global`
- `DifferenceEquation.not_exists_isMinimalSol_of_boundedVariation_complex`, `DifferenceEquation.not_exists_isMinimalSol_of_boundedVariation_real`
- `DifferenceEquation.exists_boundedVariation_witness`, `DifferenceEquation.exists_minimalSol_of_boundedVariation_zero_init`

**Literature-linked results**

- *theorem, close match* — Proved results on linear recurrence equations, Poincare-Perron asymptotic ratios, Pincherle's theorem, and Birkhoff-Adams formal series in DifferenceEquation.BoundedVariation (Bounded-Variation Oscillatory Asymptotics for Second-Order Difference Equations). (15 declarations; Pituk 2002; Gautschi 1967)
- *theorem, close match* — Proved results on linear recurrence equations, Poincare-Perron asymptotic ratios, Pincherle's theorem, and Birkhoff-Adams formal series in DifferenceEquation.BoundedVariation (Bounded-Variation Oscillatory Asymptotics for Second-Order Difference Equations). (9 declarations; Pituk 2002; Gautschi 1967)

**Sources**: [Elaydi 1999](https://doi.org/10.1007/978-1-4757-3110-1), *An Introduction to Difference Equations*; [Ambrosio, Fusco & Pallara 2000](https://doi.org/10.1093/oso/9780198502456.001.0001), *Functions of Bounded Variation and Free Discontinuity Problems*; [Pituk 2002](https://doi.org/10.1080/10236190211954), *More on Poincaré's and Perron's Theorems for Difference Equations*; [Gautschi 1967](https://doi.org/10.1137/1009002), *Computational Aspects of Three-Term Recurrence Relations*


### Discrete Lattice Hardy Spaces, Energies, and Shell Counts

`PaperLib.Analysis.DifferenceEquation.DiscreteHardy.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DifferenceEquation/DiscreteHardy/Basic.lean) · 61 public theorems · 13 definitions · 1,008 lines

Flags: 1 formalization caveat

Foundational infrastructure for nearest-neighbor discrete Hardy inequalities on the integer lattice `ℤ^d` (`Fin d → ℤ`), proved under standard Lean axioms:

1. **Lattice geometry**: the integer squared norm `PaperLib.Lattice.latticeNormSq`, nearest-neighbor adjacency `PaperLib.Lattice.LatticeAdj`, the neighbor finset `PaperLib.Lattice.latticeNeighbors` of cardinality `2 * d`, and signed coordinate-permutation automorphisms `PaperLib.Lattice.signedPermEquiv`.
2. **Discrete Dirichlet energy and Hardy mass**: edge support `PaperLib.Lattice.edgeSupport`, Dirichlet energy `PaperLib.Lattice.dirichletEnergy`, inverse-square Hardy mass `PaperLib.Lattice.hardyMass`, the origin-vanishing submodule `PaperLib.Lattice.zeroOriginSubmodule`, the continuum constant `PaperLib.Lattice.continuumHardyConst`, and the variational discrete Hardy constant `PaperLib.Lattice.discreteHardyConst`.
3. **Radial shell counts and reductions**: finite Euclidean shells `PaperLib.Lattice.latticeShellFinset`, shell cardinalities `PaperLib.Lattice.latticeShellCard` with dimensional recursion, radial finitely supported functions `PaperLib.Lattice.radialFinsupp`, and exact radial formulas for `hardyMass` and `dirichletEnergy`.

**Main definitions**

- `PaperLib.Lattice.latticeNormSq`, `PaperLib.Lattice.LatticeAdj`, `PaperLib.Lattice.latticeNeighbors`, `PaperLib.Lattice.signedPermEquiv`.
- `PaperLib.Lattice.edgeSupport`, `PaperLib.Lattice.dirichletEnergy`, `PaperLib.Lattice.hardyMass`, `PaperLib.Lattice.zeroOriginSubmodule`, `PaperLib.Lattice.continuumHardyConst`, `PaperLib.Lattice.discreteHardyConst`.
- `PaperLib.Lattice.latticeShellFinset`, `PaperLib.Lattice.latticeShellCard`, `PaperLib.Lattice.radialFinsupp`.

**Main results**

- `PaperLib.Lattice.latticeNormSq_zero`, `PaperLib.Lattice.latticeNormSq_neg`, `PaperLib.Lattice.latticeNormSq_single`, `PaperLib.Lattice.latticeNormSq_eq_zero_iff`, `PaperLib.Lattice.latticeNormSq_pos_iff`, `PaperLib.Lattice.cast_latticeNormSq`, `PaperLib.Lattice.intCast_latticeNormSq`, `PaperLib.Lattice.latticeNormSq_add_single`, `PaperLib.Lattice.latticeNormSq_sub_single`, `PaperLib.Lattice.abs_coord_sq_le_latticeNormSq`, `PaperLib.Lattice.abs_coord_le_latticeNormSq`.
- `PaperLib.Lattice.LatticeAdj.symm`, `PaperLib.Lattice.LatticeAdj.ne`, `PaperLib.Lattice.latticeAdj_zero_iff`, `PaperLib.Lattice.mem_latticeNeighbors_iff`, `PaperLib.Lattice.card_latticeNeighbors`, `PaperLib.Lattice.sum_latticeNeighbors`, `PaperLib.Lattice.latticeNormSq_signedPermEquiv`, `PaperLib.Lattice.latticeAdj_signedPermEquiv_iff`, `PaperLib.Lattice.sum_latticeNeighbors_signedPermEquiv`.
- `PaperLib.Lattice.dirichletEnergy_eq_sum_of_subset`, `PaperLib.Lattice.dirichletEnergy_eq_tsum`, `PaperLib.Lattice.dirichletEnergy_pos_of_ne_zero`, `PaperLib.Lattice.dirichletEnergy_smul`, `PaperLib.Lattice.dirichletEnergy_single`, `PaperLib.Lattice.hardyMass_pos_of_ne_zero`, `PaperLib.Lattice.hardyMass_eq_sum_of_subset`, `PaperLib.Lattice.hardyMass_eq_tsum`, `PaperLib.Lattice.hardyMass_smul`, `PaperLib.Lattice.hardyMass_single_of_ne_zero`.
- `PaperLib.Lattice.discreteHardyConst_nonneg`, `PaperLib.Lattice.le_discreteHardyConst_iff`, `PaperLib.Lattice.mul_hardyMass_le_dirichletEnergy`, `PaperLib.Lattice.discreteHardyConst_lt_of_lt`.
- `PaperLib.Lattice.latticeShellCard_zero_dim`, `PaperLib.Lattice.latticeShellCard_succ`, `PaperLib.Lattice.hardyMass_radialFinsupp`, `PaperLib.Lattice.dirichletEnergy_radialFinsupp`.

**Literature-linked results**

- *theorem, close match* — Symmetry invariance, energy/mass identities, positivity, and variational infimum characterizations for the discrete Hardy constant on ℤ^d. (61 declarations; Hardy 1920; Golénia 2014; Keller, Pinchover & Pogorzelski 2018)

**Sources**: [Balinsky, Evans & Lewis 2015](https://doi.org/10.1007/978-3-319-22870-9), *The Analysis and Geometry of Hardy's Inequality*; [Beckenbach & Bellman 1961](https://doi.org/10.1007/978-3-642-64971-4), *Inequalities*; [Hardy 1920](https://doi.org/10.1007/bf01199965), *Note on a theorem of Hilbert*; [Golénia 2014](https://doi.org/10.1016/j.jfa.2013.10.012), *Hardy inequality and asymptotic eigenvalue distribution for discrete Laplacians*; [Keller, Pinchover & Pogorzelski 2018](https://doi.org/10.1080/00029890.2018.1420995), *An Improved Discrete Hardy Inequality*


### Continuum Rayleigh Upper Bound for the Discrete Hardy Constant

`PaperLib.Analysis.DifferenceEquation.DiscreteHardy.ContinuumUpper` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DifferenceEquation/DiscreteHardy/ContinuumUpper.lean) · 22 public theorems · 6 definitions · 1,217 lines

Flags: 1 formalization caveat

Formalization of the continuum approximation upper bound `PaperLib.Lattice.discreteHardyConst d ≤ PaperLib.Lattice.continuumHardyConst d` for every `d ≥ 3`, proved under standard Lean axioms:

1. **Lattice Riemann sums**: `PaperLib.Lattice.latticeRiemannCube`, `PaperLib.Lattice.tendsto_latticeRiemannSum_integral`, and `PaperLib.Lattice.tendsto_euclidLatticeRiemannSum_integral`, proving convergence of scaled lattice Riemann sums to Lebesgue integrals on `Fin d → ℝ` and `EuclideanSpace ℝ (Fin d)`.
2. **Smooth radial test function**: `PaperLib.Lattice.radialBump`, `PaperLib.Lattice.radialProfile`, and `PaperLib.Lattice.radialTestFun`, together with exact polar-coordinate evaluations of the continuum Hardy mass and Dirichlet energy integrals (`PaperLib.Lattice.integral_radialTestFun_div_norm_sq`, `PaperLib.Lattice.integral_norm_gradient_radialTestFun_sq`, `PaperLib.Lattice.continuum_rayleigh_radialTestFun`).
3. **Lattice sampling and sharp upper bound**: `PaperLib.Lattice.sampledTestFinsupp`, convergence of the scaled discrete functionals `PaperLib.Lattice.tendsto_hardyMass_sampledTestFinsupp` and `PaperLib.Lattice.tendsto_dirichletEnergy_sampledTestFinsupp`, existence of an approaching sequence `PaperLib.Lattice.exists_seq_tendsto_discreteHardyConst`, and `PaperLib.Lattice.discreteHardyConst_le`.

**Main definitions**

- `PaperLib.Lattice.latticeRiemannCube`, `PaperLib.Lattice.radialBump`, `PaperLib.Lattice.radialProfile`, `PaperLib.Lattice.radialTestFun`, `PaperLib.Lattice.sampledTestFinsupp`.

**Main results**

- `PaperLib.Lattice.latticeRiemannCube_def`, `PaperLib.Lattice.mem_latticeRiemannCube`, `PaperLib.Lattice.tendsto_latticeRiemannSum_integral`, `PaperLib.Lattice.tendsto_euclidLatticeRiemannSum_integral`.
- `PaperLib.Lattice.radialBump_def`, `PaperLib.Lattice.radialProfile_def`, `PaperLib.Lattice.radialTestFun_def`, `PaperLib.Lattice.radialTestFun_eq_zero_of_le_exp`, `PaperLib.Lattice.radialTestFun_eq_zero_of_mem_ball_one`, `PaperLib.Lattice.radialTestFun_eq_zero_of_exp_le`, `PaperLib.Lattice.contDiff_radialTestFun`, `PaperLib.Lattice.hasCompactSupport_radialTestFun`, `PaperLib.Lattice.integral_radialTestFun_div_norm_sq`, `PaperLib.Lattice.integral_radialTestFun_div_norm_sq_pos`, `PaperLib.Lattice.integral_norm_gradient_radialTestFun_sq`, `PaperLib.Lattice.continuum_rayleigh_radialTestFun`.
- `PaperLib.Lattice.sampledTestFinsupp_apply`, `PaperLib.Lattice.sampledTestFinsupp_zero_apply`, `PaperLib.Lattice.tendsto_hardyMass_sampledTestFinsupp`, `PaperLib.Lattice.tendsto_dirichletEnergy_sampledTestFinsupp`, `PaperLib.Lattice.exists_seq_tendsto_discreteHardyConst`, `PaperLib.Lattice.discreteHardyConst_le`.

**Literature-linked results**

- *theorem, exact match* — Convergence of lattice Riemann sums to Lebesgue integrals and proof that the optimal discrete Hardy constant on ℤ^d is bounded above by the continuum constant for d ≥ 3. (22 declarations; Kapitanski & Laptev 2016; Gupta 2023; Golénia 2014)

**Sources**: [Balinsky, Evans & Lewis 2015](https://doi.org/10.1007/978-3-319-22870-9), *The Analysis and Geometry of Hardy's Inequality*; [Maz'ya 2011](https://doi.org/10.1007/978-3-642-15564-2), *Sobolev Spaces*; [Kapitanski & Laptev 2016](https://doi.org/10.4171/jst/144), *On continuous and discrete Hardy inequalities*; [Gupta 2023](https://doi.org/10.1007/s00526-022-02407-0), *Hardy and Rellich inequality on lattices*; [Golénia 2014](https://doi.org/10.1016/j.jfa.2013.10.012), *Hardy inequality and asymptotic eigenvalue distribution for discrete Laplacians*


### Reciprocal Edge Decompositions, Finite Gluing, and Affine Minorants

`PaperLib.Analysis.DifferenceEquation.DiscreteHardy.EdgeDecomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DifferenceEquation/DiscreteHardy/EdgeDecomposition.lean) · 32 public theorems · 5 definitions · 809 lines

Reciprocal-edge completion-of-squares identities, vertex-weight criteria, finite core gluing, and affine minorant principles for discrete Hardy inequalities on `ℤ^d` (`Fin d → ℤ`), proved under standard Lean axioms:

1. **Two-point identity**: `PaperLib.Lattice.norm_sub_sq_eq_reciprocal_decomp`, rewriting `‖z - w‖ ^ 2` for any `a > 0` as `(1 - a) * ‖z‖ ^ 2 + (1 - a⁻¹) * ‖w‖ ^ 2 + ‖√a z - (√a)⁻¹ w‖ ^ 2`.
2. **Vertex weights**: the full-lattice weight `PaperLib.Lattice.fullLatticeWeight` and punctured origin-excluding weight `PaperLib.Lattice.puncturedLatticeWeight`, with neighbor-sum representations.
3. **Full-lattice and punctured decompositions**: exact decompositions of `dirichletEnergy u - ∑ x, W(x) ‖u(x)‖^2` for reciprocal weights `a` on full `ℤ^d` and on `ℤ^d \ {0}` for origin-vanishing `u`, together with nonnegativity and strict positivity criteria against `κ * hardyMass u`.
4. **Finite gluing**: `PaperLib.Lattice.coreDiagonal`, `PaperLib.Lattice.coreOperator`, and `PaperLib.Lattice.gluedReciprocalField`, proving `PaperLib.Lattice.exists_glued_reciprocal_field` and `PaperLib.Lattice.exists_glued_reciprocal_field_strict` for modifying a reciprocal field on a finite core `S ⊆ ℤ^d \ {0}`.
5. **Affine minorant principle**: `PaperLib.Lattice.sum_ge_of_affine_minorant_general`, `PaperLib.Lattice.sum_ge_of_affine_minorant`, and `PaperLib.Lattice.sum_gt_of_affine_minorant_strict` for summing pointwise affine lower bounds on `[0, n]`.

**Main definitions**

- `PaperLib.Lattice.fullLatticeWeight`, `PaperLib.Lattice.puncturedLatticeWeight`.
- `PaperLib.Lattice.coreDiagonal`, `PaperLib.Lattice.coreOperator`, `PaperLib.Lattice.gluedReciprocalField`.

**Main results**

- `PaperLib.Lattice.norm_sub_sq_eq_reciprocal_decomp`.
- `PaperLib.Lattice.fullLatticeWeight_def`, `PaperLib.Lattice.fullLatticeWeight_eq_sum_sub`, `PaperLib.Lattice.fullLatticeWeight_eq_sum_neighbors`, `PaperLib.Lattice.fullLatticeWeight_zero`, `PaperLib.Lattice.fullLatticeWeight_one`.
- `PaperLib.Lattice.puncturedLatticeWeight_def`, `PaperLib.Lattice.puncturedLatticeWeight_eq_sum_neighbors`, `PaperLib.Lattice.puncturedLatticeWeight_eq_fullLatticeWeight_of_not_adj`, `PaperLib.Lattice.puncturedLatticeWeight_zero`.
- `PaperLib.Lattice.dirichletEnergy_sub_fullLatticeWeight`, `PaperLib.Lattice.dirichletEnergy_sub_mul_hardyMass_ge_sum_of_fullLatticeWeight`, `PaperLib.Lattice.mul_hardyMass_le_dirichletEnergy_of_fullLatticeWeight`, `PaperLib.Lattice.mul_hardyMass_lt_dirichletEnergy_of_fullLatticeWeight`.
- `PaperLib.Lattice.dirichletEnergy_sub_puncturedLatticeWeight`, `PaperLib.Lattice.dirichletEnergy_sub_mul_hardyMass_ge_sum_of_puncturedLatticeWeight`, `PaperLib.Lattice.mul_hardyMass_le_dirichletEnergy_of_puncturedLatticeWeight`, `PaperLib.Lattice.mul_hardyMass_lt_dirichletEnergy_of_puncturedLatticeWeight`.
- `PaperLib.Lattice.coreDiagonal_def`, `PaperLib.Lattice.coreOperator_def`, `PaperLib.Lattice.gluedReciprocalField_def`, `PaperLib.Lattice.gluedReciprocalField_mem`, `PaperLib.Lattice.gluedReciprocalField_not_mem`, `PaperLib.Lattice.gluedReciprocalField_pos`, `PaperLib.Lattice.gluedReciprocalField_recip`, `PaperLib.Lattice.puncturedLatticeWeight_gluedReciprocalField_outside`, `PaperLib.Lattice.puncturedLatticeWeight_gluedReciprocalField_inside`, `PaperLib.Lattice.exists_glued_reciprocal_field`, `PaperLib.Lattice.exists_glued_reciprocal_field_strict`.
- `PaperLib.Lattice.sum_ge_of_affine_minorant_general`, `PaperLib.Lattice.sum_ge_of_affine_minorant`, `PaperLib.Lattice.sum_gt_of_affine_minorant_strict`.

**Literature-linked results**

- *theorem, close match* — Two-point reciprocal completion-of-squares identity, finite-gluing bounds, and vertex-weight sufficient criteria for discrete Hardy inequalities on ℤ^d. (32 declarations; Keller, Pinchover & Pogorzelski 2018; Kapitanski & Laptev 2016; Gupta 2023)

**Sources**: [Balinsky, Evans & Lewis 2015](https://doi.org/10.1007/978-3-319-22870-9), *The Analysis and Geometry of Hardy's Inequality*; [Beckenbach & Bellman 1961](https://doi.org/10.1007/978-3-642-64971-4), *Inequalities*; [Keller, Pinchover & Pogorzelski 2018](https://doi.org/10.1080/00029890.2018.1420995), *An Improved Discrete Hardy Inequality*; [Kapitanski & Laptev 2016](https://doi.org/10.4171/jst/144), *On continuous and discrete Hardy inequalities*; [Gupta 2023](https://doi.org/10.1007/s00526-022-02407-0), *Hardy and Rellich inequality on lattices*


### Discrete Ordinary Differential Equations and Initial Value Problems

`PaperLib.Analysis.DifferenceEquation.DiscreteODE` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DifferenceEquation/DiscreteODE.lean) · 33 public theorems · 9 definitions · 596 lines

This module develops the general theory of one-dimensional discrete $\lambda$-ordinary differential equations ($\lambda$-ODEs) and discrete initial value problems under standard Lean axioms. Given an initial condition $g : Y \to R$, a derivation scale $\lambda : \mathbb{N} \to Y \to R$, and a right-hand side $u : \mathbb{N} \to Y \to R \to R$, a function $f : \mathbb{N} \to Y \to R$ solves the discrete $\lambda$-ODE initial value problem when $f(0, y) = g(y)$ and $$f(x + 1, y) - f(x, y) = (\lambda(x + 1, y) - \lambda(x, y)) \cdot u(x, y, f(x, y)).$$

**Main definitions**

- `PaperLib.DifferenceEquation.forwardDiff`: the forward difference operator $\Delta f(x) = f(x + 1) - f(x)$.
- `PaperLib.DifferenceEquation.IsLambdaODE`: solution predicate for the discrete $\lambda$-ODE initial value problem.
- `PaperLib.DifferenceEquation.lambdaODESolution`: unique recursive solution of a discrete $\lambda$-ODE initial value problem.
- `PaperLib.DifferenceEquation.intSign`: integer threshold sign function returning $1$ on positive integers and $0$ otherwise.
- `PaperLib.DifferenceEquation.IsConjunctiveODE`, `PaperLib.DifferenceEquation.IsDisjunctiveODE`, `PaperLib.DifferenceEquation.IsCountingODE`, `PaperLib.DifferenceEquation.IsModCountingODE`: paradigmatic bounded-search, counting, and modular-counting discrete ODE schemas.
- `PaperLib.DifferenceEquation.natSizeIter`: compressed jump-point recurrence along the binary length function `Nat.size`.

**Main results**

- `PaperLib.DifferenceEquation.existsUnique_isLambdaODE`: existence and uniqueness of solutions to every discrete $\lambda$-ODE initial value problem.
- `PaperLib.DifferenceEquation.linear_ivp_closed_form`: closed-form product-sum formula for linear discrete initial value problems over any commutative ring.
- `PaperLib.DifferenceEquation.IsConjunctiveODE.eq_one_iff`, `PaperLib.DifferenceEquation.IsDisjunctiveODE.eq_one_iff`, `PaperLib.DifferenceEquation.IsCountingODE.eq_add_sum`, `PaperLib.DifferenceEquation.IsModCountingODE.eq_mod_sum`: exact bounded-quantifier, counting, and modular-counting characterizations of linear discrete ODE schemas.
- `PaperLib.DifferenceEquation.IsLambdaODE.eq_natSizeIter`: every discrete ODE derived along `Nat.size` depends only on `x.size` and coincides with the `x.size`-step recurrence evaluated at dyadic jump points $2^m - 1$.

**Sources**: [Bournez & Durand 2023](https://doi.org/10.1007/s00037-023-00240-1), *A Characterization of Functions over the Integers Computable in Polynomial Time Using Discrete Ordinary Differential Equations*; [Elaydi 2005](https://doi.org/10.1007/0-387-27602-5), *An Introduction to Difference Equations*


### Discrete Fractional Sums, Caputo-Like Differences, and Z-Transforms

`PaperLib.Analysis.DifferenceEquation.FractionalDifference.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DifferenceEquation/FractionalDifference/Basic.lean) · 107 public theorems · 8 definitions · 1,440 lines

Flags: 1 formalization caveat

This module develops the foundational theory of discrete fractional difference operators on real vector spaces and sequences over $\mathbb{N}$:

- forward $h$-differences `forwardHDiff` and integer-order iterated forward differences `iterForwardDiff` compatible with Mathlib's `Δ_[1]^[m]` and `TauCeti`'s alternating formulas;
- the generalized fractional binomial kernel `fracBinom α n = (ascPochhammer ℝ n).eval α / n!` (equal to $\binom{n + \alpha - 1}{n} = (-1)^n \binom{-\alpha}{n}$ for all $\alpha \in \mathbb{R}$), together with its Gamma representation for $\alpha > 0$, $\ell^1(\mathbb{N})$ summability of `fracBinom (-α)` for $\alpha > 0$, and $c_0$ decay of `fracBinom (1 - α)` for $0 < \alpha < 1$;
- discrete causal convolution `discreteConv` and the Chu–Vandermonde semigroup law `discreteConv (fracBinom α) (fracBinom β) = fracBinom (α + β)`;
- the discrete fractional sum `fracSum`, the Caputo-like fractional difference `caputoFracDiff`, and the exact Caputo initial-value problem equivalence;
- the unilateral Z-transform `unilateralZTransform` with absolute convergence predicate `ZTransformConverges`, linearity, shift and convolution theorems, the generating identity `Z[fracBinom α](z) = (1 - z⁻¹)^{-α}` for $1 < \|z\|$, and the closed-unit-disk boundary binomial identity for `fracBinom (-α)` ($\alpha > 0$, $\|w\| \le 1$).

**Main declarations**

- `PaperLib.FractionalDifference.forwardHDiff`, `PaperLib.FractionalDifference.forwardHDiff_def`, `PaperLib.FractionalDifference.forwardHDiff_apply`, `PaperLib.FractionalDifference.forwardHDiff_one`.
- `PaperLib.FractionalDifference.iterForwardDiff`, `PaperLib.FractionalDifference.iterForwardDiff_def`, `PaperLib.FractionalDifference.iterForwardDiff_zero`, `PaperLib.FractionalDifference.iterForwardDiff_one`, `PaperLib.FractionalDifference.iterForwardDiff_succ`, `PaperLib.FractionalDifference.iterForwardDiff_eq_fwdDiff_iter`.
- `PaperLib.FractionalDifference.fracBinom`, `PaperLib.FractionalDifference.fracBinom_def`, `PaperLib.FractionalDifference.fracBinom_zero`, `PaperLib.FractionalDifference.fracBinom_one`, `PaperLib.FractionalDifference.fracBinom_succ`, `PaperLib.FractionalDifference.fracBinom_one_order`, `PaperLib.FractionalDifference.fracBinom_zero_order`, `PaperLib.FractionalDifference.fracBinom_eq_neg_one_pow_choose`, `PaperLib.FractionalDifference.fracBinom_eq_gamma_div`, `PaperLib.FractionalDifference.fracBinom_eq_gammaChoose`, `PaperLib.FractionalDifference.fracBinom_pos_of_pos`, `PaperLib.FractionalDifference.summable_norm_fracBinom_neg`, `PaperLib.FractionalDifference.tendsto_fracBinom_one_sub_atTop`.
- `PaperLib.FractionalDifference.discreteConv`, `PaperLib.FractionalDifference.discreteConv_def`, `PaperLib.FractionalDifference.discreteConv_comm`, `PaperLib.FractionalDifference.discreteConv_assoc`, `PaperLib.FractionalDifference.discreteConv_delta_left`, `PaperLib.FractionalDifference.discreteConv_add_right`, `PaperLib.FractionalDifference.discreteConv_smul_right`, `PaperLib.FractionalDifference.ofReal_discreteConv`, `PaperLib.FractionalDifference.discreteConv_fracBinom`, `PaperLib.FractionalDifference.discreteConv_fracBinom_neg`, `PaperLib.FractionalDifference.discreteConv_fracBinom_one_sub`.
- `PaperLib.FractionalDifference.fracSum`, `PaperLib.FractionalDifference.fracSum_eq_discreteConv`, `PaperLib.FractionalDifference.caputoFracDiff`, `PaperLib.FractionalDifference.caputoFracDiff_eq_discreteConv`, `PaperLib.FractionalDifference.caputoFracDiff_eq_iff`, `PaperLib.FractionalDifference.caputoFracDiff_eq_iff_succ`, `PaperLib.FractionalDifference.caputoFracDiff_eq_iff_succ_of_eq`.
- `PaperLib.FractionalDifference.unilateralZTransform`, `PaperLib.FractionalDifference.ZTransformConverges`, `PaperLib.FractionalDifference.unilateralZTransform_add`, `PaperLib.FractionalDifference.unilateralZTransform_smul`, `PaperLib.FractionalDifference.unilateralZTransform_shift`, `PaperLib.FractionalDifference.unilateralZTransform_discreteConv`, `PaperLib.FractionalDifference.unilateralZTransform_fracBinom`, `PaperLib.FractionalDifference.hasSum_fracBinom_neg_mul_pow`.

**Literature-linked results**

- *theorem, close match* — Establishes the Gamma representation, l1 summability, and c0 decay of generalized binomial kernels, the Chu-Vandermonde discrete convolution semigroup law, the Caputo initial-value equivalence, and operational shift, convolution, and generating-function identities for the unilateral Z-transform. (107 declarations; Atici & Eloe 2008; Atıcı & Şengül 2010; Atıcı & Eloe 2011)

**Sources**: [Goodrich & Peterson 2015](https://doi.org/10.1007/978-3-319-25562-0), *Discrete Fractional Calculus*; [Elaydi 2005](https://doi.org/10.1007/0-387-27602-5), *An Introduction to Difference Equations*; [Atici & Eloe 2008](https://doi.org/10.1090/s0002-9939-08-09626-3), *Initial value problems in discrete fractional calculus*; [Atıcı & Şengül 2010](https://doi.org/10.1016/j.jmaa.2010.02.009), *Modeling with fractional difference equations*; [Atıcı & Eloe 2011](https://doi.org/10.1080/10236190903029241), *Two-point boundary value problems for finite fractional difference equations*


### Generalized Binomial Memory Kernel and Fractional Difference Convolutions

`PaperLib.Analysis.DifferenceEquation.FractionalDifference.BinomialKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DifferenceEquation/FractionalDifference/BinomialKernel.lean) · 60 public theorems · 3 definitions · 952 lines

Flags: 1 formalization caveat

This module develops the generalized binomial memory kernel for Grünwald–Letnikov and fractional difference operators on $\mathbb{N}$ and $\mathbb{Z}$: $$k^\alpha(n) := (-1)^n \binom{-\alpha}{n} = \binom{n + \alpha - 1}{n} = \frac{\Gamma(n + \alpha)}{\Gamma(\alpha)\,\Gamma(n + 1)} \qquad (n \in \mathbb{N}),$$ extended causally by $0$ on negative integers via `PaperLib.FractionalDifference.binomKernel`.

**Main declarations**

- **Generalized binomial memory kernel**: `binomSeq`, `binomSeq_def`, `binomKernel`, `binomKernel_def`, `binomKernel_ofNat`, `binomKernel_of_neg`, `binomKernel_of_nonneg`, `binomKernel_zero`, `binomKernel_one_right`.
- **Equivalences, recurrence, Gamma representation, and order properties**: `binomSeq_eq_choose_add_sub_one`, `binomSeq_eq_multichoose`, `binomSeq_zero`, `binomSeq_one_right`, `binomSeq_succ`, `binomSeq_eq_prod`, `binomSeq_one_left`, `binomSeq_zero_succ`, `binomSeq_zero_left`, `binomSeq_eq_gamma_div`, `binomSeq_eq_gamma_div_factorial`, `binomKernel_eq_gamma_div`, `binomSeq_pos`, `binomSeq_nonneg`, `binomSeq_le_one`, `binomSeq_antitone`, `binomSeq_strictAnti`, `binomSeq_mono_left_of_nonneg`, `binomSeq_mono_left`, `binomSeq_lt_left_of_nonneg`, `binomSeq_lt_left`.
- **Chu–Vandermonde convolution semigroup and partial sums**: `binomSeq_addRingConvolution`, `addConvolutionExists_binomKernel`, `binomKernel_addRingConvolution`, `sum_range_binomSeq_mul_binomSeq`, `sum_range_binomSeq`, `sum_range_binomSeq_mul_binomSeq_one_sub`, `sum_range_binomSeq_mul_binomSeq_neg`.
- **Asymptotic decay, $\ell^1$ summability, and binomial series on open/closed unit disks**: `tendsto_binomSeq_zero`, `tendsto_binomSeq_zero_of_nonneg`, `binomSeq_neg_succ_nonpos_of_nonneg`, `binomSeq_neg_succ_nonpos`, `binomSeq_neg_succ_neg`, `sum_range_abs_binomSeq_neg`, `summable_abs_binomSeq_neg`, `summable_binomSeq_neg`, `summable_abs_binomKernel_neg`, `tsum_binomSeq_neg_eq_zero`, `tsum_abs_binomSeq_neg_eq_two`, `hasSum_binomSeq_mul_pow`, `hasSum_binomSeq_neg_mul_pow_closedBall`.
- **Unit-disk teardrop real-part inequalities**: `re_one_add_two_rpow_mul_cpow_neg_nonneg`, `re_one_add_mul_cpow_neg_ge`, `re_one_add_mul_cpow_neg_nonneg`, `re_one_add_mul_cpow_neg_pos`, `re_one_add_mul_tsum_binomSeq_neg_inv_ge`.
- **Concrete benchmark and sharpness witnesses**: `binomSeq_one_half_one`, `binomSeq_one_half_two`, `binomSeq_neg_one_half_two`, `div_succ_le_binomSeq_succ`, `not_summable_binomSeq_of_pos`, `not_summable_binomSeq_one_half`, `re_one_add_mul_cpow_neg_at_neg_one`.

**Literature-linked results**

- *theorem, close match* — Proves rising-factorial and Euler Gamma equivalences, monotonicity in order and index, Chu-Vandermonde additive convolution identities on natural numbers and integers, harmonic decay, closed-unit-disk Abel-binomial series evaluations, and the punctured-disk real-part inequality used in fractional stability analysis. (60 declarations; Atici & Eloe 2008; Čermák, Győri & Nechvátal 2015; Abu-Saris & Al-Mdallal 2013)

**Sources**: [Goodrich & Peterson 2015](https://doi.org/10.1007/978-3-319-25562-0), *Discrete Fractional Calculus*; [Diethelm 2010](https://doi.org/10.1007/978-3-642-14574-2), *The Analysis of Fractional Differential Equations*; [Atici & Eloe 2008](https://doi.org/10.1090/s0002-9939-08-09626-3), *Initial value problems in discrete fractional calculus*; [Čermák, Győri & Nechvátal 2015](https://doi.org/10.1515/fca-2015-0040), *On explicit stability conditions for a linear fractional difference system*; [Abu-Saris & Al-Mdallal 2013](https://doi.org/10.2478/s13540-013-0039-2), *On the asymptotic stability of linear system of fractional-order difference equations*


### Fractional-Difference Cardioid Stability Region

`PaperLib.Analysis.DifferenceEquation.FractionalDifference.CardioidRegion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DifferenceEquation/FractionalDifference/CardioidRegion.lean) · 26 public theorems · 3 definitions · 1,445 lines

This module develops the boundary curve and open cardioid stability region of linear fractional-order difference equations of order $\alpha \in (0, 1]$: $$ \Omega_\alpha = \left\{ \lambda \in \mathbb{C} \setminus \{1\} \;\middle|\; |\arg(1 - \lambda)| &lt; \pi\left(1 - \frac{\alpha}{2}\right) \;\text{and}\; \|1 - \lambda\| &lt; 2^\alpha \cos^\alpha\!\left(\frac{\arg(1 - \lambda)}{2 - \alpha}\right) \right\}, $$ together with its boundary parametrization $\beta_\alpha(t) = 1 + e^{it}(1 - e^{-it})^\alpha$ ($t \in [0, 2\pi]$) and the fundamental root-location characterization showing that $\lambda \in \Omega_\alpha$ if and only if the characteristic function $z(1 - z^{-1})^\alpha - (\lambda - 1)$ has no roots with $\|z\| \ge 1$ (equivalently, $(1 - w)^\alpha - w(\lambda - 1)$ has no roots with $\|w\| \le 1$).

**Main declarations**

- Boundary curve: `PaperLib.FractionalDifference.fractionalStabilityCurve`, `fractionalStabilityCurve_def`, `fractionalStabilityCurve_zero`, `fractionalStabilityCurve_two_pi`, `fractionalStabilityCurve_pi`, `fractionalStabilityCurve_two_pi_sub`, `continuous_fractionalStabilityCurve`, `fractionalStabilityCurve_eq_parametric`, `re_fractionalStabilityCurve`, `im_fractionalStabilityCurve`, `re_fractionalStabilityCurve_ge`.
- Stability region: `PaperLib.FractionalDifference.fractionalStabilityRegion`, `fractionalStabilityRegion_def`, `mem_fractionalStabilityRegion_iff`, `one_notMem_fractionalStabilityRegion`, `isOpen_fractionalStabilityRegion`, `conj_mem_fractionalStabilityRegion_iff`, `ofReal_mem_fractionalStabilityRegion_iff`, `one_sub_two_rpow_lt_re_of_mem_fractionalStabilityRegion`, `mem_fractionalStabilityRegion_of_re_lt_one_of_abs_im_le`, `mem_fractionalStabilityRegion_of_pos_mul_im_le`, `fractionalStabilityRegion_one`.
- Root-location & frontier: `mem_fractionalStabilityRegion_iff_forall_norm_le_one`, `mem_fractionalStabilityRegion_iff_forall_norm_ge_one`, `frontier_fractionalStabilityRegion_eq`.
- Witnesses: `zero_mem_fractionalStabilityRegion_half`, `neg_one_notMem_fractionalStabilityRegion_half`, `quarter_I_mem_fractionalStabilityRegion_half`.

**Literature-linked results**

- *theorem, close match* — Establishes continuity, symmetry, openness, frontier identification, real-axis slice bounds, and the equivalence between membership in the cardioid stability region and absence of characteristic roots outside the open unit disk. (26 declarations; Čermák, Győri & Nechvátal 2015; Abu-Saris & Al-Mdallal 2013)

**Sources**: [Goodrich & Peterson 2015](https://doi.org/10.1007/978-3-319-25562-0), *Discrete Fractional Calculus*; [Elaydi 2005](https://doi.org/10.1007/0-387-27602-5), *An Introduction to Difference Equations*; [Čermák, Győri & Nechvátal 2015](https://doi.org/10.1515/fca-2015-0040), *On explicit stability conditions for a linear fractional difference system*; [Abu-Saris & Al-Mdallal 2013](https://doi.org/10.2478/s13540-013-0039-2), *On the asymptotic stability of linear system of fractional-order difference equations*


### Causal $\ell^1(\mathbb{N}, \mathbb{C})$ Convolution Algebra and the Analytic Wiener $1/f$ Theorem

`PaperLib.Analysis.DifferenceEquation.FractionalDifference.CausalWiener` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DifferenceEquation/FractionalDifference/CausalWiener.lean) · 109 public theorems · 12 definitions · 1,020 lines

Flags: 1 formalization caveat

This module develops the one-sided (causal) Cauchy convolution algebra on $\mathbb{N}$, connecting Mathlib's `DiscreteConvolution.addRingConvolution` (`⋆ᵣ₊`) on `ℕ → R` with finite antidiagonal and range sums, establishing lower-triangular Toeplitz injectivity, constructing the unital commutative complex Banach algebra `PaperLib.DiscreteConvolution.CausalLpOneAlgebra` wrapping `lp (fun _ : ℕ ↦ ℂ) 1`, classifying its Gelfand character space as evaluation on `Metric.closedBall (0 : ℂ) 1`, proving the scalar and matrix causal analytic Wiener $1/f$ invertibility theorems, and proving the $\ell^1 * c_0 \to 0$ and $\ell^1 * c \to (\sum a) \cdot L$ asymptotic convolution lemmas.

**Main declarations**

- `PaperLib.DiscreteConvolution.nat_addRingConvolution_apply`, `PaperLib.DiscreteConvolution.nat_addRingConvolution_apply_swap`, `PaperLib.DiscreteConvolution.nat_addRingConvolution_apply_zero`, `PaperLib.DiscreteConvolution.nat_addRingConvolution_add`, `PaperLib.DiscreteConvolution.nat_add_addRingConvolution`, `PaperLib.DiscreteConvolution.nat_addRingConvolution_assoc`, `PaperLib.DiscreteConvolution.nat_addRingConvolution_right_injective`, `PaperLib.DiscreteConvolution.nat_addRingConvolution_left_injective`: finite-sum formulas, unconditional associativity, and lower-triangular Toeplitz injectivity for `addRingConvolution` on `ℕ → R`.
- `PaperLib.DiscreteConvolution.CausalLpOneAlgebra`, `PaperLib.DiscreteConvolution.CausalLpOneAlgebra.coeff`, `PaperLib.DiscreteConvolution.CausalLpOneAlgebra.ofCoeff`, `PaperLib.DiscreteConvolution.CausalLpOneAlgebra.linearIsometryEquiv`, `PaperLib.DiscreteConvolution.CausalLpOneAlgebra.single`, `PaperLib.DiscreteConvolution.CausalLpOneAlgebra.single_mul_single`, `PaperLib.DiscreteConvolution.CausalLpOneAlgebra.single_one_pow`, `PaperLib.DiscreteConvolution.CausalLpOneAlgebra.hasSum_single`: causal $\ell^1(\mathbb{N}, \mathbb{C})$ unital commutative Banach algebra under Cauchy convolution.
- `PaperLib.DiscreteConvolution.CausalLpOneAlgebra.evalDisk`, `PaperLib.DiscreteConvolution.CausalLpOneAlgebra.continuousOn_evalDisk`, `PaperLib.DiscreteConvolution.CausalLpOneAlgebra.evalDiskAlgHom`, `PaperLib.DiscreteConvolution.CausalLpOneAlgebra.algHom_apply_eq_evalDisk`, `PaperLib.DiscreteConvolution.CausalLpOneAlgebra.algHomEquivClosedBall`, `PaperLib.DiscreteConvolution.CausalLpOneAlgebra.characterSpace_apply_eq_evalDisk`: closed-disk power series evaluation and Gelfand character classification.
- `PaperLib.DiscreteConvolution.CausalLpOneAlgebra.isUnit_iff_forall_evalDisk_ne_zero`, `PaperLib.DiscreteConvolution.CausalLpOneAlgebra.spectrum_eq_image_evalDisk`, `PaperLib.DiscreteConvolution.exists_summable_nat_addRingConvolution_inv_iff`, `PaperLib.DiscreteConvolution.CausalLpOneAlgebra.isUnit_matrix_iff_forall_det_ne_zero`: scalar and matrix causal analytic Wiener $1/f$ invertibility theorems.
- Discrete Cauchy convolution limit lemmas for $\ell^1 * c_0$ and $\ell^1 * c$: `PaperLib.DiscreteConvolution.tendsto_nat_addRingConvolution_zero_of_summable_norm_of_tendsto_zero` and `PaperLib.DiscreteConvolution.tendsto_nat_addRingConvolution_of_summable_norm_of_tendsto`.
- `PaperLib.DiscreteConvolution.CausalLpOneAlgebra.halfGeom`, `PaperLib.DiscreteConvolution.CausalLpOneAlgebra.isUnit_one_sub_half_shift`, `PaperLib.DiscreteConvolution.CausalLpOneAlgebra.evalDisk_one_sub_shift_ne_zero_of_mem_ball`, `PaperLib.DiscreteConvolution.CausalLpOneAlgebra.not_isUnit_one_sub_shift`: positive geometric witness and boundary sharpness witness for `Metric.closedBall (0 : ℂ) 1`.

**Literature-linked results**

- *theorem, close match* — Proves lower-triangular Toeplitz injectivity of causal convolution, classification of characters via closed-disk evaluation, scalar and matrix causal analytic Wiener 1/f invertibility theorems, and asymptotic l1 convolution limits against c0 and convergent sequences. (109 declarations; Čermák, Győri & Nechvátal 2015; Abu-Saris & Al-Mdallal 2013; Arendt 1987)

**Sources**: [Elaydi 2005](https://doi.org/10.1007/0-387-27602-5), *An Introduction to Difference Equations*; [Goodrich & Peterson 2015](https://doi.org/10.1007/978-3-319-25562-0), *Discrete Fractional Calculus*; [Arendt 1987](https://doi.org/10.1007/bf02774144), *Vector-valued Laplace transforms and Cauchy problems*; [Čermák, Győri & Nechvátal 2015](https://doi.org/10.1515/fca-2015-0040), *On explicit stability conditions for a linear fractional difference system*; [Abu-Saris & Al-Mdallal 2013](https://doi.org/10.2478/s13540-013-0039-2), *On the asymptotic stability of linear system of fractional-order difference equations*


### Asymptotic Stability of Constant-Order Linear Fractional Difference Systems

`PaperLib.Analysis.DifferenceEquation.FractionalDifference.LinearStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DifferenceEquation/FractionalDifference/LinearStability.lean) · 51 public theorems · 14 definitions · 1,411 lines

This module formalizes equilibrium, Lyapunov stability, and asymptotic stability for discrete Caputo-like fractional Volterra recurrences on $\mathbb{R}^N$ (`EuclideanSpace ℝ (Fin N)`), develops the matrix propagator $\Phi_\alpha(t)$ and causal convolution kernel equation $(\tilde{\phi}_{-\alpha} I - \delta_1 B) * X = \tilde{\phi}_{1 - \alpha} X(0)$ for constant-order linear fractional difference systems $$X(t + 1) = X(0) + \sum_{j=0}^t \tilde{\phi}_\alpha(t - j)\,(A - I)\,X(j) \qquad (t \in \mathbb{N}),$$ and proves the **Čermák–Győri–Nechvátal / Abu-Saris–Al-Mdallal matrix stability theorem**: for any dimension $N \in \mathbb{N}$, fractional order $0 < \alpha \le 1$, and real matrix $A \in M_N(\mathbb{R})$, the zero solution is asymptotically stable if and only if every nonzero complex root $z \in \mathbb{C} \setminus \{0\}$ of the characteristic determinant equation $\det(z(1 - z^{-1})^\alpha I - (A - I)) = 0$ satisfies $\|z\| < 1$.

**Main declarations**

- **Fractional Volterra recurrences, equilibria, and Lyapunov/asymptotic stability**: `fracRecurrenceTrajectory`, `fracRecurrenceTrajectory_zero`, `fracRecurrenceTrajectory_succ`, `fracRecurrenceTrajectory_succ_eq_gamma_sum`, `IsFracEquilibrium`, `isFracEquilibrium_def`, `fracRecurrenceTrajectory_of_isFracEquilibrium`, `IsStableFracEquilibrium`, `isStableFracEquilibrium_def`, `isStableFracEquilibrium_iff_forall_nat`, `IsAsymptoticallyStableFracEquilibrium`, `isAsymptoticallyStableFracEquilibrium_def`, `IsAsymptoticallyStableFracEquilibrium.isStableFracEquilibrium`.
- **Constant-order linear fractional difference trajectories and zero-equilibrium stability**: `linearFracTrajectory`, `linearFracTrajectory_zero`, `linearFracTrajectory_succ`, `linearFracTrajectory_succ_eq_gamma_sum`, `linearFracTrajectory_eq_fracRecurrenceTrajectory`, `isFracEquilibrium_zero_linear`, `IsStableZeroLinearFrac`, `isStableZeroLinearFrac_def`, `isStableZeroLinearFrac_iff_forall_nat`, `isStableZeroLinearFrac_iff_isStableFracEquilibrium`, `IsAsymptoticallyStableZeroLinearFrac`, `isAsymptoticallyStableZeroLinearFrac_def`, `IsAsymptoticallyStableZeroLinearFrac.isStableZeroLinearFrac`, `isAsymptoticallyStableZeroLinearFrac_iff_isAsymptoticallyStableFracEquilibrium`.
- **Matrix propagator, linearity, and causal Wiener kernel equation**: `linearFracPropagator`, `linearFracPropagator_zero`, `linearFracPropagator_succ`, `ofLp_linearFracTrajectory`, `linearFracTrajectory_eq_propagator_mulVec`, `linearFracTrajectory_zero_left`, `linearFracTrajectory_add`, `linearFracTrajectory_smul`, `linearFracTrajectoryLinearMap`, `linearFracTrajectoryLinearMap_apply`, `isStableZeroLinearFrac_of_tendsto_propagator`, `isAsymptoticallyStableZeroLinearFrac_iff_tendsto_propagator`, `isAsymptoticallyStableZeroLinearFrac_iff_forall_tendsto`, `complexLinearFracRecurrence_iff_conv`.
- **Characteristic determinant and Čermák–Győri–Nechvátal matrix stability theorem**: `linearFracCharDet`, `linearFracCharDet_def`, `forall_linearFracCharDet_lt_one_iff_forall_eigenvalue`, `isAsymptoticallyStableZeroLinearFrac_iff`, `isAsymptoticallyStableZeroLinearFrac_of_isUpperTriangular_iff`, `isAsymptoticallyStableZeroLinearFrac_diagonal_iff`.
- **Scalar stability interval and concrete matrix/scalar benchmark witnesses**: `linearFracCharDet_one`, `isAsymptoticallyStableZeroLinearFrac_one_iff`, `scalarLinearFracTrajectory`, `scalarLinearFracTrajectory_zero`, `scalarLinearFracTrajectory_succ`, `scalarLinearFracTrajectory_succ_eq_gamma_sum`, `tendsto_scalarLinearFracTrajectory_zero_iff`, `linearFracTrajectory_one`, `isStableZeroLinearFrac_one`, `not_isAsymptoticallyStableZeroLinearFrac_one`, `isAsymptoticallyStableZeroLinearFrac_one_neg_half`, `not_isAsymptoticallyStableZeroLinearFrac_half_neg_half`, `isAsymptoticallyStableZeroLinearFrac_half_jordan`, `not_isAsymptoticallyStableZeroLinearFrac_half_two_half`, `not_isAsymptoticallyStableZeroLinearFrac_half_neg_half_half`.

**Literature-linked results**

- *theorem, close match* — Proves the Cermak-Gyori-Nechvatal and Abu-Saris-Al-Mdallal matrix asymptotic stability characterization via characteristic determinant roots inside the open unit disk, triangular and diagonal eigenvalue criteria, and the sharp scalar stability interval. (51 declarations; Čermák, Győri & Nechvátal 2015; Abu-Saris & Al-Mdallal 2013; Atici & Eloe 2008)

**Sources**: [Goodrich & Peterson 2015](https://doi.org/10.1007/978-3-319-25562-0), *Discrete Fractional Calculus*; [Elaydi 2005](https://doi.org/10.1007/0-387-27602-5), *An Introduction to Difference Equations*; [Čermák, Győri & Nechvátal 2015](https://doi.org/10.1515/fca-2015-0040), *On explicit stability conditions for a linear fractional difference system*; [Abu-Saris & Al-Mdallal 2013](https://doi.org/10.2478/s13540-013-0039-2), *On the asymptotic stability of linear system of fractional-order difference equations*; [Atici & Eloe 2008](https://doi.org/10.1090/s0002-9939-08-09626-3), *Initial value problems in discrete fractional calculus*


### Discrete Fractional Calculus, Volterra Equivalence, and Unilateral Z-Transforms

`PaperLib.Analysis.DifferenceEquation.FractionalDifference.ZTransform` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DifferenceEquation/FractionalDifference/ZTransform.lean) · 140 public theorems · 13 definitions · 1,396 lines

Flags: 2 formalization caveats

This module develops discrete fractional sums and Caputo-like fractional differences on shifted grids, proves the Fulai–Xiannan–Yong discrete Volterra summation equivalence on $(0, 1]$, develops the operational calculus and Cauchy convolution / binomial-kernel laws for the unilateral Z-transform, and establishes the root-of-unity $T$-decimation Z-transform identity together with explicit period-$2$ and period-$3$ binomial memory kernel decimation formulas.

**Main declarations**

- **Shifted grids and forward differences**: `shiftedGrid`, `unitGrid`, `unitGrid_eq_shiftedGrid_one`, `add_natCast_mul_mem_shiftedGrid`, `add_natCast_mem_unitGrid`, `fwdStepDiff`, `fwdStepDiff_one`, `iterFwdDiff`, `iterFwdDiff_eq_sum`.
- **Discrete fractional sums and Caputo-like fractional differences**: `fractionalSum`, `fractionalSum_eq_addRingConvolution`, `fractionalSum_fractionalSum`, `caputoDiffOfOrder`, `caputoDiffOfOrder_eq_addRingConvolution`, `caputoDiff`, `caputoDiff_eq_caputoDiffOfOrder`, `caputoDiff_of_mem_Ioo`, `caputoDiff_one`, `caputoDiff_eq_addRingConvolution`, `caputoDiff_const`, `caputoDiff_natCast_id`.
- **Fulai–Xiannan–Yong Volterra summation equivalence**: `caputoDiff_eq_iff_addRingConvolution`, `caputoDiff_eq_iff_volterra_range`, `caputoDiff_eq_iff_volterra`, `caputoDiff_coord_eq_iff_volterra`.
- **Unilateral Z-transform, operational rules, convolution, and binomial kernel**: `HasZTransformAt`, `zTransformROC`, `zTransform`, `HasRealZTransformAt`, `realZTransform`, `hasZTransformAt_of_norm_le_mul_pow`, `zTransform_add`, `zTransform_sub`, `zTransform_smul`, `zTransform_const_mul`, `hasZTransformAt_shift_one`, `zTransform_shift_one`, `zTransform_shift`, `hasZTransformAt_const`, `zTransform_const`, `hasZTransformAt_addRingConvolution`, `zTransform_addRingConvolution`, `realZTransform_addRingConvolution`, `hasRealZTransformAt_binomSeq`, `realZTransform_binomSeq`, `realZTransform_binomSeq_eq_cpow_neg`, `realZTransform_binomSeq_neg_of_one_le_norm`, `not_hasZTransformAt_one_of_norm_le_one`, `not_hasRealZTransformAt_binomSeq_one`.
- **$T$-decimation Z-transform identity and period-$2$ / period-$3$ specializations**: `unitRoot`, `sum_exp_two_pi_I_sub_div_eq_ite`, `sum_unitRoot_zpow_mul_pow_eq_ite`, `hasZTransformAt_decimation`, `zTransform_decimation`, `zTransform_decimation_shift`, `zTransform_decimation_shift_one`, `realZTransform_binomSeq_decimation`, `realZTransform_binomSeq_two_mul`, `realZTransform_binomSeq_two_mul_add_one`, `realZTransform_binomSeq_two_mul_add_two`, `realZTransform_binomSeq_three_mul`, `realZTransform_binomSeq_three_mul_add_one`, `realZTransform_binomSeq_three_mul_add_two`, `realZTransform_binomSeq_three_mul_add_three`, `realZTransform_binomSeq_three_mul_add_four`.

**Literature-linked results**

- *theorem, close match* — Establishes the discrete Volterra summation equivalence for Caputo difference equations, linearity, shift, and Cauchy convolution rules for the unilateral Z-transform, binomial kernel generating functions, and root-of-unity decimation identities. (140 declarations; Atici & Eloe 2008; Atıcı & Şengül 2010; Atıcı & Eloe 2011)

**Sources**: [Goodrich & Peterson 2015](https://doi.org/10.1007/978-3-319-25562-0), *Discrete Fractional Calculus*; [Elaydi 2005](https://doi.org/10.1007/0-387-27602-5), *An Introduction to Difference Equations*; [Atici & Eloe 2008](https://doi.org/10.1090/s0002-9939-08-09626-3), *Initial value problems in discrete fractional calculus*; [Atıcı & Şengül 2010](https://doi.org/10.1016/j.jmaa.2010.02.009), *Modeling with fractional difference equations*; [Atıcı & Eloe 2011](https://doi.org/10.1080/10236190903029241), *Two-point boundary value problems for finite fractional difference equations*


### Lattice Heat Kernels, Dirichlet Kernels, and Laurent Generating Series

`PaperLib.Analysis.DifferenceEquation.LatticeDifferential.BesselKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DifferenceEquation/LatticeDifferential/BesselKernel.lean) · 74 public theorems · 6 definitions · 1,082 lines

Laurent generating series for integer-order modified Bessel functions `Complex.besselI` and general exponential Laurent series `exp (α z + β + γ / z)`, together with the real and complex lattice heat kernels on `ℤ`, the half-line lattice Dirichlet kernel, and the antisymmetric lattice step kernel, proved under standard Lean axioms.

**Main definitions**

- `PaperLib.Complex.laurentExpCoeff`: `ℓ`-th Laurent coefficient of `z ↦ exp (α * z + β + γ / z)`.
- `PaperLib.Lattice.heatKernel`, `PaperLib.Lattice.complexHeatKernel`: real and complex lattice heat kernels on `ℤ`.
- `PaperLib.Lattice.dirichletKernel`, `PaperLib.Lattice.complexDirichletKernel`: real and complex half-line lattice Dirichlet kernels on `ℤ`.
- `PaperLib.Lattice.stepKernel`: antisymmetric lattice step kernel on `ℤ`.

**Main results**

- `PaperLib.Complex.hasSum_besselI_mul_zpow`, `PaperLib.Complex.laurentExpCoeff_def`, `PaperLib.Complex.laurentExpCoeff_neg`, `PaperLib.Complex.hasSum_exp_add_div`, `PaperLib.Complex.norm_laurentExpCoeff_le`, `PaperLib.Complex.laurentExpCoeff_eq_besselI_left`, `PaperLib.Complex.laurentExpCoeff_eq_besselI_right`: modified Bessel Laurent generating series and explicit coefficients of `exp (α z + β + γ / z)`.
- `PaperLib.Real.besselI_nat_nonneg`, `PaperLib.Real.besselI_int_nonneg`, `PaperLib.Real.besselI_le_factorial`, `PaperLib.Real.besselI_nat_succ_succ_le`: nonnegativity, factorial decay, and two-step order monotonicity.
- `PaperLib.Lattice.hasDerivAt_heatKernel`, `PaperLib.Lattice.hasDerivAt_complexHeatKernel`, `PaperLib.Lattice.hasSum_heatKernel`, `PaperLib.Lattice.hasSum_complexHeatKernel`, `PaperLib.Lattice.heatKernel_eq_integral`, `PaperLib.Lattice.complexHeatKernel_eq_integral`, `PaperLib.Lattice.heatKernel_nonneg`, `PaperLib.Lattice.heatKernel_pos`, `PaperLib.Lattice.abs_heatKernel_le_factorial`, `PaperLib.Lattice.norm_complexHeatKernel_le`, `PaperLib.Lattice.norm_complexHeatKernel_le_factorial`, `PaperLib.Lattice.tendsto_heatKernel_atTop`: discrete heat equation, mass conservation, integrals, positivity, factorial bounds, and long-time decay.
- `PaperLib.Lattice.hasDerivAt_dirichletKernel`, `PaperLib.Lattice.dirichletKernel_eq_integral`, `PaperLib.Lattice.complexDirichletKernel_eq_integral`, `PaperLib.Lattice.dirichletKernel_nonneg`, `PaperLib.Lattice.hasSum_dirichletKernel_pos`, `PaperLib.Lattice.tsum_dirichletKernel_le_one`, `PaperLib.Lattice.tendsto_tsum_dirichletKernel_atTop`, `PaperLib.Lattice.tendsto_intervalIntegral_dirichletKernel_atTop`: sine-product integrals, nonnegativity, exact sum, decay, and Green's function integral `min x y / a`.
- `PaperLib.Lattice.stepKernel_pos_eq_finite_sum`, `PaperLib.Lattice.stepKernel_add_one_sub`, `PaperLib.Lattice.hasDerivAt_stepKernel`, `PaperLib.Lattice.stepKernel_zero_time`, `PaperLib.Lattice.stepKernel_antitoneOn_pos`, `PaperLib.Lattice.tendsto_stepKernel_atTop_time`, `PaperLib.Lattice.tendsto_stepKernel_atTop_space`: finite-sum reduction, discrete heat equation, monotonicity, and spatial/temporal limits.

**Literature-linked results**

- *theorem, close match* — Laurent generating identities, coefficient decay bounds, semigroup conservation, and lattice heat-equation solutions. (74 declarations; Baricz 2010; Oberhettinger & Badii 1973; Segura 2011)

**Sources**: [Teschl 1999](https://doi.org/10.1090/surv/072), *Jacobi Operators and Completely Integrable Nonlinear Lattices*; [Woess 2000](https://doi.org/10.1017/cbo9780511470967), *Random Walks on Infinite Graphs and Groups*; [Baricz 2010](https://doi.org/10.1007/978-3-642-12230-9), *Generalized Bessel Functions of the First Kind*; [Oberhettinger & Badii 1973](https://doi.org/10.1007/978-3-642-65645-3), *Tables of Laplace Transforms*; [Segura 2011](https://doi.org/10.1016/j.jmaa.2010.09.030), *Bounds for ratios of modified Bessel functions and associated Turán-type inequalities*


### Laplace Transforms of Integer-Order Modified Bessel Functions and Lattice Heat Kernels

`PaperLib.Analysis.DifferenceEquation.LatticeDifferential.BesselLaplace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DifferenceEquation/LatticeDifferential/BesselLaplace.lean) · 38 public theorems · 0 definitions · 1,085 lines

Exact complex and real Laplace transforms on `(0, ∞)` of integer-order modified Bessel functions `besselI ℓ (a * t)` and the real and complex lattice heat kernels `PaperLib.Lattice.heatKernel` and `PaperLib.Lattice.complexHeatKernel`, proved under standard Lean axioms via Fubini's theorem, the Poisson kernel Fourier cosine integral, complex square-root branch-cut estimates on the right half-plane, and analytic continuation by the identity theorem.

**Main results**

- `PaperLib.Complex.sq_add_two_mul_mem_slitPlane`, `PaperLib.Complex.sub_sq_mem_slitPlane`, `PaperLib.Complex.sqrt_sub_sq_re_pos`, `PaperLib.Complex.sqrt_sq_add_two_mul_re_pos`, `PaperLib.Complex.sub_sqrt_mul_add_sqrt`, `PaperLib.Complex.add_one_sub_sqrt_mul_add_one_add_sqrt`, `PaperLib.Complex.norm_sub_sqrt_div_lt_one`, `PaperLib.Complex.norm_add_one_sub_sqrt_lt_one`, `PaperLib.Complex.sqrt_ofReal_mul_sq`, `PaperLib.Complex.exp_log_add_one_add_sqrt`, `PaperLib.Complex.exp_neg_log_add_one_add_sqrt`, `PaperLib.Complex.cosh_log_add_one_add_sqrt`, `PaperLib.Complex.sinh_log_add_one_add_sqrt`, `PaperLib.Complex.analyticOnNhd_sqrt_sub_sq`, `PaperLib.Complex.analyticOnNhd_sqrt_sq_add_two_mul`: slit-plane membership, positive real parts, conjugate factorizations, unit-disk contraction, scaling, complex inverse hyperbolic identities, and holomorphy of square-root branches on right half-planes.
- `PaperLib.Real.exp_neg_arcosh_add_one`: shifted real `arcosh` exponential radical formula.
- `PaperLib.Complex.integrableOn_cexp_neg_mul_besselI_int`, `PaperLib.Real.integrableOn_exp_neg_mul_besselI_int`, `PaperLib.Lattice.integrableOn_cexp_neg_mul_heatKernel`, `PaperLib.Lattice.integrableOn_exp_neg_mul_heatKernel`: integrability on `(0, ∞)` for Laplace transforms of `besselI` and lattice heat kernels.
- `PaperLib.Real.integral_poisson_mul_cos`: Poisson kernel Fourier cosine integral `(1 / π) ∫_0^π ((1 - r^2) / (1 - 2 r cos θ + r^2)) cos (n θ) dθ = r^n` for `|r| < 1`.
- `PaperLib.Complex.analyticOnNhd_laplaceBesselI`, `PaperLib.Complex.integral_Ioi_cexp_neg_mul_besselI_int`, `PaperLib.Real.integral_Ioi_exp_neg_mul_besselI_int`, `PaperLib.Real.integral_Ioi_exp_neg_mul_besselI_int_arcosh`, `PaperLib.Real.not_integrableOn_exp_neg_mul_besselI_zero`: holomorphy, exact complex and real Laplace transforms of `besselI ℓ (a * t)`, `arcosh` form, and boundary non-integrability witness.
- `PaperLib.Lattice.analyticOnNhd_laplaceHeatKernel`, `PaperLib.Lattice.integral_Ioi_cexp_neg_mul_heatKernel`, `PaperLib.Lattice.integral_Ioi_cexp_neg_mul_heatKernel_half`, `PaperLib.Lattice.integral_Ioi_cexp_neg_mul_heatKernel_zero`, `PaperLib.Lattice.integral_Ioi_exp_neg_mul_heatKernel`, `PaperLib.Lattice.integral_Ioi_exp_neg_mul_heatKernel_arcosh`, `PaperLib.Lattice.integral_Ioi_exp_neg_mul_heatKernel_half`, `PaperLib.Lattice.integral_Ioi_exp_neg_mul_heatKernel_half_arcosh`, `PaperLib.Lattice.integral_Ioi_exp_neg_heatKernel_half_zero`, `PaperLib.Lattice.integral_Ioi_exp_neg_heatKernel_half_zero_ne_zero`, `PaperLib.Lattice.not_integrableOn_heatKernel_zero`, `PaperLib.Lattice.not_integrableOn_heatKernel_half_zero`: holomorphy and exact complex, real, `a = 1 / 2`, `a = 0`, and `arcosh` Laplace transforms of the lattice heat kernel, together with positive evaluation and boundary non-integrability witnesses.

**Literature-linked results**

- *theorem, close match* — Slit-plane square-root branch properties, Poisson-kernel Fourier evaluation, and closed-form Laplace transforms of I_ell and lattice heat kernels. (38 declarations; Oberhettinger & Badii 1973; Baricz 2010; Zhao, Shi & Chu 2020)

**Sources**: [Teschl 1999](https://doi.org/10.1090/surv/072), *Jacobi Operators and Completely Integrable Nonlinear Lattices*; [Doetsch 1974](https://doi.org/10.1007/978-3-642-65690-3), *Introduction to the Theory and Application of the Laplace Transformation*; [Oberhettinger & Badii 1973](https://doi.org/10.1007/978-3-642-65645-3), *Tables of Laplace Transforms*; [Baricz 2010](https://doi.org/10.1007/978-3-642-12230-9), *Generalized Bessel Functions of the First Kind*; [Zhao, Shi & Chu 2020](https://doi.org/10.1007/s13398-020-00825-3), *Convexity and concavity of the modified Bessel functions of the first kind with respect to Hölder means*


### Asymptotic Limits of Exponential Shift Integral Equations

`PaperLib.Analysis.DifferenceEquation.LatticeDifferential.ExponentialShiftLimit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DifferenceEquation/LatticeDifferential/ExponentialShiftLimit.lean) · 20 public theorems · 1 definitions · 1,485 lines

Formalization of Chen–Guo (2003, Lemma 3.4) for bounded continuous solutions of the exponential shift integral equation `c * θ x = d * exp (∫ s in x..(x + 1), θ s) + d * exp (∫ s in x..(x - 1), θ s) + B + r x` with `c ≠ 0`, `d > 0`, and `r x → 0`, showing convergence at `+∞` and `-∞` to roots of the characteristic function `expShiftChar c d B ω = d * (exp ω + exp (-ω)) + B - c * ω`.

**Main declarations**

- `PaperLib.Lattice.expShiftChar`, `PaperLib.Lattice.expShiftChar_def`, `PaperLib.Lattice.expShiftChar_zero`, `PaperLib.Lattice.expShiftChar_neg_neg`, `PaperLib.Lattice.continuous_expShiftChar`, `PaperLib.Lattice.hasDerivAt_expShiftChar`, `PaperLib.Lattice.strictConvexOn_expShiftChar`, `PaperLib.Lattice.expShiftChar_lt_zero_of_mem_Ioo`, `PaperLib.Lattice.expShiftChar_nonpos_of_mem_Icc`: the characteristic function `d * (exp ω + exp (-ω)) + B - c * ω`, derivatives, and strict convexity.
- `PaperLib.Lattice.hasDerivAt_of_autonomous_exp_shift`, `PaperLib.Lattice.eq_const_of_autonomous_exp_shift_eq_upper`, `PaperLib.Lattice.eq_const_of_autonomous_exp_shift_eq_lower`: differentiability and strong maximum and minimum principles for bounded autonomous solutions.
- `PaperLib.Lattice.exists_subseq_autonomous_exp_shift`: Arzelà–Ascoli compactness of translates yielding locally uniformly convergent autonomous limits.
- `PaperLib.Lattice.tendsto_atTop_of_exp_shift_integral`, `PaperLib.Lattice.tendsto_atBot_of_exp_shift_integral`, `PaperLib.Lattice.tendsto_atTop_of_autonomous_exp_shift_integral`, `PaperLib.Lattice.tendsto_atBot_of_autonomous_exp_shift_integral`: convergence at `+∞` and `-∞` to a root of `expShiftChar c d B` for asymptotically autonomous and autonomous bounded continuous solutions.
- `PaperLib.Lattice.exists_autonomous_exp_shift_const`, `PaperLib.Lattice.exists_nonconst_exp_shift_tendsto_atTop`, `PaperLib.Lattice.exists_autonomous_exp_shift_zero_speed_not_tendsto`, `PaperLib.Lattice.exists_exp_shift_bounded_remainder_not_tendsto`: constant and non-constant converging witnesses together with sharpness counterexamples for `c ≠ 0` and `Tendsto r atTop (𝓝 0)`.

**Literature-linked results**

- *theorem, close match* — Strict convexity and Chen-Guo asymptotic limits at +infinity and -infinity to characteristic roots. (20 declarations; Chen & Guo 2003; Chen, Fu & Guo 2006)

**Sources**: [Teschl 1999](https://doi.org/10.1090/surv/072), *Jacobi Operators and Completely Integrable Nonlinear Lattices*; [Woess 2000](https://doi.org/10.1017/cbo9780511470967), *Random Walks on Infinite Graphs and Groups*; [Chen & Guo 2003](https://doi.org/10.1007/s00208-003-0414-0), *Uniqueness and existence of traveling waves for discrete quasilinear monostable dynamics*; [Chen, Fu & Guo 2006](https://doi.org/10.1137/050627824), *Uniqueness and Asymptotics of Traveling Waves of Monostable Dynamics on Lattices*


### Laplace-Type and Oscillatory Integral Asymptotics on `[0, π]`

`PaperLib.Analysis.DifferenceEquation.LatticeDifferential.LaplaceAsymptotics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DifferenceEquation/LatticeDifferential/LaplaceAsymptotics.lean) · 25 public theorems · 2 definitions · 997 lines

Dispersion-symbol bounds, Laplace stationary-phase expansions on `[0, π]` for the discrete Laplacian symbol `q(θ) = 2 * (1 - cos θ)`, small-angle moment expansions and smoothness of Fourier sine series, and `O(t⁻¹)` integration-by-parts decay of cosine-phase oscillatory integrals.

**Main declarations**

- `PaperLib.Lattice.dispSymbol`, `PaperLib.Lattice.dispSymbol_def`, `PaperLib.Lattice.dispSymbol_zero`, `PaperLib.Lattice.dispSymbol_eq_four_mul_sq_sin`, `PaperLib.Lattice.dispSymbol_nonneg`, `PaperLib.Lattice.dispSymbol_le_sq`, `PaperLib.Lattice.four_div_pi_sq_mul_sq_le_dispSymbol`, `PaperLib.Lattice.sq_sub_dispSymbol_nonneg`, `PaperLib.Lattice.sq_sub_dispSymbol_le`: the 1D discrete Laplacian dispersion symbol `2 * (1 - cos θ)` and its quadratic and quartic comparison bounds.
- `PaperLib.Lattice.laplaceIntegral`, `PaperLib.Lattice.laplaceIntegral_def`, `PaperLib.Lattice.laplaceIntegral_zero`, `PaperLib.Lattice.laplaceIntegral_add`, `PaperLib.Lattice.laplaceIntegral_const_mul`: the Laplace-type integral `∫ θ in 0..π, exp (-d * t * dispSymbol θ) * H θ` and linearity API.
- `PaperLib.Lattice.isBigO_laplaceIntegral_sq`, `PaperLib.Lattice.isLittleO_laplaceIntegral_secondMoment`, `PaperLib.Lattice.isBigO_laplaceIntegral_thirdMoment`: `t^(-3/2)` leading asymptotics with `O(t^(-5/2))` and `o(t^(-2))` remainders on `[0, π]`.
- `PaperLib.Lattice.abs_sin_sub_le_two_mul_sq`, `PaperLib.Lattice.abs_sin_sub_le_cube_div_six`, `PaperLib.Lattice.isLittleO_tsum_sin_secondMoment`, `PaperLib.Lattice.isBigO_tsum_sin_thirdMoment`: sine Taylor remainder bounds and small-angle `o(θ^2)` / `O(θ^3)` expansions of sine series.
- `PaperLib.Lattice.contDiff_tsum_sin_of_moment`, `PaperLib.Lattice.contDiff_tsum_real_sin_of_moment`, `PaperLib.Lattice.contDiff_tsum_sin_of_thirdMoment`, `PaperLib.Lattice.tsum_sin_zero`, `PaperLib.Lattice.tsum_sin_pi`, `PaperLib.Lattice.isBigO_oscillatoryIntegral_cosine`: `C^n` / `C^3` regularity of moment-summable sine series and `O(t⁻¹)` decay of oscillatory cosine-phase integrals via integration by parts.

**Literature-linked results**

- *theorem, close match* — Dispersion symbol bounds, small-angle moment expansions, Laplace stationary-phase asymptotics, and O(t^-1) cosine decay. (25 declarations; Woess 2000; Sogge 2017; Oberhettinger & Badii 1973)

**Sources**: [Teschl 1999](https://doi.org/10.1090/surv/072), *Jacobi Operators and Completely Integrable Nonlinear Lattices*; [Doetsch 1974](https://doi.org/10.1007/978-3-642-65690-3), *Introduction to the Theory and Application of the Laplace Transformation*; [Woess 2000](https://doi.org/10.1017/cbo9780511470967), *Random Walks on Infinite Graphs and Groups*; [Sogge 2017](https://doi.org/10.1017/9781316341186), *Fourier Integrals in Classical Analysis*; [Oberhettinger & Badii 1973](https://doi.org/10.1007/978-3-642-65645-3), *Tables of Laplace Transforms*


### Linear Lattice Differential Equations

`PaperLib.Analysis.DifferenceEquation.LatticeDifferential.LinearEquation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DifferenceEquation/LatticeDifferential/LinearEquation.lean) · 30 public theorems · 2 definitions · 1,067 lines

General theory of linear finite-range lattice differential equations on `ℤ` and `ℕ` over rings, modules, and `[RCLike 𝕜]`: discrete Laplacian and shift-convolution operators, exponential and polynomial-growth uniqueness, parity preservation under even kernels, superposition principles, and Duhamel's formula.

**Main declarations**

- `PaperLib.Lattice.discreteLaplacian`, `PaperLib.Lattice.discreteLaplacian_def`, `PaperLib.Lattice.discreteLaplacian_zero`, `PaperLib.Lattice.discreteLaplacian_add`, `PaperLib.Lattice.discreteLaplacian_sub`, `PaperLib.Lattice.discreteLaplacian_neg`, `PaperLib.Lattice.discreteLaplacian_smul`, `PaperLib.Lattice.discreteLaplacian_const`, `PaperLib.Lattice.discreteLaplacian_reflect`, `PaperLib.Lattice.discreteLaplacian_eq_zero_iff`, `PaperLib.Lattice.exists_discreteLaplacian_ne_zero`: 1D discrete Laplacian and algebraic API.
- `PaperLib.Lattice.shiftConv`, `PaperLib.Lattice.shiftConv_def`, `PaperLib.Lattice.shiftConv_zero_fun`, `PaperLib.Lattice.shiftConv_add`, `PaperLib.Lattice.shiftConv_sub`, `PaperLib.Lattice.shiftConv_neg`, `PaperLib.Lattice.shiftConv_smul`, `PaperLib.Lattice.shiftConv_one_laplacian`, `PaperLib.Lattice.shiftConv_reflect_of_even`: finite-range shift convolution, Laplacian specialization, and reflection equivariance.
- `PaperLib.Lattice.uniqueness_halfLine_exp`, `PaperLib.Lattice.uniqueness_halfLine_poly`, `PaperLib.Lattice.uniqueness_wholeLine_exp`, `PaperLib.Lattice.uniqueness_wholeLine_bounded`: uniqueness under exponential, polynomial, or bounded spatial growth.
- `PaperLib.Lattice.symmetry_odd_wholeLine`, `PaperLib.Lattice.symmetry_odd_wholeLine_zero`, `PaperLib.Lattice.symmetry_even_wholeLine`: parity preservation for even kernels.
- `PaperLib.Lattice.superposition_halfLine`, `PaperLib.Lattice.superposition_wholeLine`: superposition principles and exponential Grönwall bounds on `ℕ × [0, T]` and `ℤ × [0, T]`.
- `PaperLib.Lattice.fundamentalSolution_uniform_l1_bound`, `PaperLib.Lattice.duhamel_wholeLine`, `PaperLib.Lattice.duhamel_wholeLine_unique`: uniform `ℓ¹` fundamental-solution bound and Duhamel's formula.

**Literature-linked results**

- *theorem, close match* — Linearity, parity invariance, exponential/polynomial-growth uniqueness theorems, superposition, and Duhamel's variation-of-constants formula. (30 declarations; Grigor'yan 2018; Chen & Guo 2003; Arendt, Batty, Hieber & Neubrander 2001)

**Sources**: [Teschl 1999](https://doi.org/10.1090/surv/072), *Jacobi Operators and Completely Integrable Nonlinear Lattices*; [Woess 2000](https://doi.org/10.1017/cbo9780511470967), *Random Walks on Infinite Graphs and Groups*; [Grigor'yan 2018](https://doi.org/10.1090/ulect/071), *Introduction to Analysis on Graphs*; [Nica 2018](https://doi.org/10.4171/188), *A Brief Introduction to Spectral Graph Theory*; [Chen & Guo 2003](https://doi.org/10.1007/s00208-003-0414-0), *Uniqueness and existence of traveling waves for discrete quasilinear monostable dynamics*; [Arendt, Batty, Hieber & Neubrander 2001](https://doi.org/10.1007/978-3-0348-5075-9), *Vector-valued Laplace Transforms and Cauchy Problems*


### Falling-Power Finite Calculus, Casorati–Abel Determinants, and Discrete Variation of Constants

`PaperLib.Analysis.DifferenceEquation.LinearCasorati.CasoratiAbelVariation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DifferenceEquation/LinearCasorati/CasoratiAbelVariation.lean) · 62 public theorems · 12 definitions · 960 lines

This module develops the foundational falling-power finite-difference calculus and linear nonautonomous difference-equation theory on `ℕ`, proved completely under standard Lean axioms and built on Mathlib's canonical `fwdDiff` (`Mathlib.Algebra.Group.ForwardDiff`) and `PaperLib.NumericalAnalysis.FiniteDifference.DiscreteCalculus.AbelSummation`:

1. **Falling factorial powers and Abel summation**: `PaperLib.Analysis.DifferenceCalculus.fallingPower` over an arbitrary ring `R`, its exact connection with `Nat.descFactorial`, the forward-difference power rule with respect to canonical `PaperLib.Analysis.DifferenceCalculus.forwardDiff` (`_root_.fwdDiff (1 : ℕ)`), iterated forward differences, closed-form finite summation, and ring-valued Abel summation by parts `PaperLib.Analysis.DifferenceCalculus.summationByParts_abel`.
2. **First-order nonautonomous matrix difference systems**: `x(n + 1) = A(n) x(n) + b(n)`, the state-transition cocycle `PaperLib.Analysis.DifferenceCalculus.stateTransition`, its cocycle and determinant product laws, fundamental matrix solutions, and the exact discrete variation-of-constants formula `PaperLib.Analysis.DifferenceCalculus.discreteVariationOfConstants_eq`.
3. **Order-`k` scalar linear difference equations and Casoratians**: companion-matrix reduction `PaperLib.Analysis.DifferenceCalculus.companionMatrix`, the Casoratian matrix `PaperLib.Analysis.DifferenceCalculus.casoratianMatrix` and determinant `PaperLib.Analysis.DifferenceCalculus.casoratian`, the Abel–Liouville step and product identities `PaperLib.Analysis.DifferenceCalculus.liouvilleAbel_casoratian_prod`, the linear-independence criterion for homogeneous solution families, and scalar variation of constants.
4. **Non-vacuity witnesses**: explicit verified order-`2` constant-coefficient, variable-coefficient, and forced matrix-system examples.

**Public declarations** (extracted from source; the module docstring lists none)

`forwardDiff`, `fallingPower`, `fallingPower_zero`, `fallingPower_succ`, `fallingPower_one`, `fallingPower_two`, `fallingPower_eq_prod`, `fallingPower_add_one_succ`, `fallingPower_add_one_sub`, `forwardDiff_fallingPower_shift`, `forwardDiff_fallingPower`, `fallingPower_natCast_eq_descFactorial`, `mul_sum_Ico_fallingPower`, `sum_Ico_fallingPower`, `iterForwardDiff_fallingPower_of_le`, `iterForwardDiff_fallingPower_self`, `iterForwardDiff_fallingPower_of_gt`, `summationByParts_abel`, `IsLinearDiffSystemSol`, `isLinearDiffSystemSol_def`, `isLinearDiffSystemSol_iff`, `IsFundamentalMatrix`, `isFundamentalMatrix_def`, `isFundamentalMatrix_iff`, `stateTransition`, `stateTransition_self`, `stateTransition_of_le`, `stateTransition_succ_left`, `stateTransition_succ_self`, `stateTransition_comp`, `stateTransition_succ_right`, `stateTransition_const`, `det_stateTransition`, `fundamentalMatrix_eq_stateTransition_mul`, `det_fundamentalMatrix_eq_prod`, `discreteVariationOfConstants_eq`, `isLinearDiffSystemSol_variationOfConstants`, `discreteVariationOfConstants_fundamentalMatrix`, `IsScalarLinearDiffSol`, `isScalarLinearDiffSol_def` …

**Literature-linked results**

- *theorem, close match* — Proved results on discrete Gronwall-Volterra stability, exponential dichotomies, conservation-law schemes, and Gauss contiguous hypergeometric recurrences in DifferenceEquation.LinearCasorati.CasoratiAbelVariation (Falling-Power Finite Calculus, Casorati-Abel Determinants, and Discrete Variation of Constants). (15 declarations; Dixon & McKee 1986; Clark 1987; Pituk 2002)
- *theorem, close match* — Proved results on discrete Gronwall-Volterra stability, exponential dichotomies, conservation-law schemes, and Gauss contiguous hypergeometric recurrences in DifferenceEquation.LinearCasorati.CasoratiAbelVariation (Falling-Power Finite Calculus, Casorati-Abel Determinants, and Discrete Variation of Constants). (15 declarations; Dixon & McKee 1986; Clark 1987; Pituk 2002)
- *theorem, close match* — Proved results on discrete Gronwall-Volterra stability, exponential dichotomies, conservation-law schemes, and Gauss contiguous hypergeometric recurrences in DifferenceEquation.LinearCasorati.CasoratiAbelVariation (Falling-Power Finite Calculus, Casorati-Abel Determinants, and Discrete Variation of Constants). (15 declarations; Dixon & McKee 1986; Clark 1987; Pituk 2002)
- *theorem, close match* — Proved results on discrete Gronwall-Volterra stability, exponential dichotomies, conservation-law schemes, and Gauss contiguous hypergeometric recurrences in DifferenceEquation.LinearCasorati.CasoratiAbelVariation (Falling-Power Finite Calculus, Casorati-Abel Determinants, and Discrete Variation of Constants). (15 declarations; Dixon & McKee 1986; Clark 1987; Pituk 2002)
- *theorem, close match* — Proved results on discrete Gronwall-Volterra stability, exponential dichotomies, conservation-law schemes, and Gauss contiguous hypergeometric recurrences in DifferenceEquation.LinearCasorati.CasoratiAbelVariation (Falling-Power Finite Calculus, Casorati-Abel Determinants, and Discrete Variation of Constants). (2 declarations; Dixon & McKee 1986; Clark 1987; Pituk 2002)

**Sources**: [Elaydi 1999](https://doi.org/10.1007/978-1-4757-3110-1), *An Introduction to Difference Equations*; [Cesari 1959](https://doi.org/10.1007/978-3-662-40368-6), *Asymptotic Behavior and Stability Problems in Ordinary Differential Equations*; [Dixon & McKee 1986](https://doi.org/10.1002/zamm.19860661107), *Weakly Singular Discrete Gronwall Inequalities*; [Clark 1987](https://doi.org/10.1016/0166-218x(87)90064-3), *Short proof of a discrete Gronwall inequality*; [Pituk 2002](https://doi.org/10.1080/10236190211954), *More on Poincaré's and Perron's Theorems for Difference Equations*


### Pincherle, Poincaré–Perron, Levinson–Elaydi, Coffman, and Kreuser–Perron Theorems

`PaperLib.Analysis.DifferenceEquation.PoincarePerron` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DifferenceEquation/PoincarePerron.lean) · 20 public theorems · 4 definitions · 1,481 lines

Asymptotic, continued-fraction, and subdominant-solution theory for second-order linear difference equations `x (n + 2) = p n * x (n + 1) + q n * x n`: continuants and Pincherle's theorem (`cfNum`, `cfDen`, `pincherle_tendsto_cf`, `isMinimalSol_of_tendsto_cf`), the second-order Poincaré–Perron theorem (`exists_poincare_perron_tail`, `exists_poincare_perron_minimal`), Levinson–Elaydi `ℓ¹` and `ℓ²` product asymptotics (`exists_asymptotic_pow_of_summable`, `exists_asymptotic_prod_of_summable_sq`), Coffman's double-root theorem (`exists_coffman_tail`, `exists_coffman_minimal`), and Kreuser–Perron power growth (`exists_kreuser_perron_gt`, `exists_kreuser_perron_eq`).

**Public declarations** (extracted from source; the module docstring lists none)

`cfNum`, `cfNum_zero`, `cfNum_one`, `cfNum_succ_succ`, `cfDen`, `cfDen_zero`, `cfDen_one`, `cfDen_succ_succ`, `isOrderTwoSol_cfNum`, `isOrderTwoSol_cfDen`, `casoratian_cfNum_cfDen`, `eq_cfNum_add_cfDen_of_isOrderTwoSol`, `pincherle_tendsto_cf`, `isMinimalSol_of_tendsto_cf`, `exists_poincare_perron_tail`, `exists_poincare_perron_minimal`, `exists_asymptotic_pow_of_summable`, `exists_asymptotic_prod_of_summable_sq`, `exists_coffman_tail`, `exists_coffman_minimal`, `exists_kreuser_perron_gt`, `exists_kreuser_perron_eq`

**Literature-linked results**

- *theorem, close match* — Proved results on linear recurrence equations, Poincare-Perron asymptotic ratios, Pincherle's theorem, and Birkhoff-Adams formal series in DifferenceEquation.PoincarePerron (Pincherle, Poincaré-Perron, Levinson-Elaydi, Coffman, and Kreuser-Perron Theorems). (15 declarations; Gautschi 1967; Pituk 2002; Birkhoff 1930)
- *theorem, close match* — Proved results on linear recurrence equations, Poincare-Perron asymptotic ratios, Pincherle's theorem, and Birkhoff-Adams formal series in DifferenceEquation.PoincarePerron (Pincherle, Poincaré-Perron, Levinson-Elaydi, Coffman, and Kreuser-Perron Theorems). (5 declarations; Gautschi 1967; Pituk 2002; Birkhoff 1930)

**Sources**: [Elaydi 1999](https://doi.org/10.1007/978-1-4757-3110-1), *An Introduction to Difference Equations*; [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*; [Gautschi 1967](https://doi.org/10.1137/1009002), *Computational Aspects of Three-Term Recurrence Relations*; [Pituk 2002](https://doi.org/10.1080/10236190211954), *More on Poincaré's and Perron's Theorems for Difference Equations*; [Birkhoff 1930](https://doi.org/10.1007/bf02547522), *Formal theory of irregular linear difference equations*


### Time Scales, Jump Operators, and the Hilger Delta Derivative

`PaperLib.Analysis.DifferenceEquation.TimeScale.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DifferenceEquation/TimeScale/Defs.lean) · 207 public theorems · 25 definitions · 1,487 lines

Flags: 4 formalization caveats

This module develops the foundational objects of Stefan Hilger's calculus on time scales, unifying continuous real analysis and discrete difference calculus on arbitrary nonempty closed subsets of the real line `ℝ`.

**Main definitions and results**

- `PaperLib.Analysis.TimeScale`: a nonempty closed subset of `ℝ`, equipped with `SetLike` `PaperLib.Analysis.TimeScale ℝ` and canonical restricted intervals `PaperLib.Analysis.TimeScale.icc`, `PaperLib.Analysis.TimeScale.ico`, `PaperLib.Analysis.TimeScale.ioc`, and `PaperLib.Analysis.TimeScale.ioo`.
- `PaperLib.Analysis.TimeScale.sigma`, `PaperLib.Analysis.TimeScale.rho`, `PaperLib.Analysis.TimeScale.mu`: the forward jump operator `σ`, backward jump operator `ρ`, and forward graininess `μ(t) = σ(t) - t`.
- `PaperLib.Analysis.TimeScale.IsRightScattered`, `PaperLib.Analysis.TimeScale.IsRightDense`, `PaperLib.Analysis.TimeScale.IsLeftScattered`, `PaperLib.Analysis.TimeScale.IsLeftDense`: point classification predicates with neighborhood characterizations and non-extremal dichotomies.
- `PaperLib.Analysis.TimeScale.kappa`, `PaperLib.Analysis.TimeScale.kappa2`, `PaperLib.Analysis.TimeScale.kappaTimeScale`: the closed derived domains `𝕋^κ` and `𝕋^{κ²}`, relative-neighborhood invariance on `𝕋^κ`, and `𝕋^κ` viewed as a time scale when nonempty.
- `PaperLib.Analysis.TimeScale.real`, `PaperLib.Analysis.TimeScale.step`, `PaperLib.Analysis.TimeScale.int`, `PaperLib.Analysis.TimeScale.iccSpan`, `PaperLib.Analysis.TimeScale.subinterval`, `PaperLib.Analysis.TimeScale.hybrid`: canonical continuous, uniform-grid, integer, compact-interval, compact-subinterval `[a, b]_𝕋`, and hybrid union time scales.
- `PaperLib.Analysis.TimeScale.HasDeltaDerivAt`, `PaperLib.Analysis.TimeScale.DeltaDifferentiableAt`, `PaperLib.Analysis.TimeScale.deltaDeriv`, `PaperLib.Analysis.TimeScale.deltaDeriv2`: the Hilger first and second delta derivatives `f^Δ(t)` and `f^{ΔΔ}(t)` (defined along `𝕋^κ`), uniqueness on `𝕋^κ`, continuity on `𝕋` from `𝕋^κ`-differentiability, jump identities, right-scattered difference-quotient and dense relative-derivative characterizations, local congruence, algebraic rules (linearity, both product rules, reciprocal, and quotient rules), and specializations to `ℝ`, `hℤ`, and `ℤ`.

**Literature-linked results**

- *theorem, exact match* — Closed real time scales, restricted intervals, forward and backward jump operators, graininess, dense and scattered point classifications, derived kappa domains, and canonical continuous, discrete, and hybrid scales. (166 declarations; Hilger 1990; Agarwal, Bohner, O'Regan & Peterson 2002)
- *theorem, exact match* — First and second Hilger delta derivatives, uniqueness on derived domains, jump-quotient and dense-limit characterizations, algebraic product and quotient rules, and continuous and discrete specializations. (40 declarations; Hilger 1990; Hilger 1997)

**Sources**: [Bohner & Peterson 2001](https://doi.org/10.1007/978-1-4612-0201-1), *Dynamic Equations on Time Scales*; [Lakshmikantham, Sivasundaram & Kaymakçalan 1996](https://doi.org/10.1007/978-1-4757-2449-3), *Dynamic Systems on Measure Chains*; [Hilger 1990](https://doi.org/10.1007/bf03323153), *Analysis on Measure Chains - A Unified Approach to Continuous and Discrete Calculus*; [Agarwal, Bohner, O'Regan & Peterson 2002](https://doi.org/10.1016/s0377-0427(01)00432-0), *Dynamic equations on time scales: a survey*; [Hilger 1997](https://doi.org/10.1016/s0362-546x(96)00204-0), *Differential and difference calculus - Unified!*


### The Time-Scale Exponential Function and Variation of Parameters

`PaperLib.Analysis.DifferenceEquation.TimeScale.Exponential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DifferenceEquation/TimeScale/Exponential.lean) · 60 public theorems · 3 definitions · 941 lines

This module constructs Stefan Hilger's real time-scale exponential function `e_p(t, s)` on an arbitrary time scale `𝕋`, establishes its semigroup, jump, regularity, differential, uniqueness, and circle-group homomorphism laws, specializes it to `ℝ`, `hℤ`, and `ℤ` (including the sharpness witness `p ≡ -1` on `ℤ`), and proves the forward and backward variation-of-parameters formulas together with compact-interval Duhamel kernel bounds.

**Main definitions and results**

- `PaperLib.Analysis.TimeScale.exp`: the real time-scale exponential function `e_p(t, s) = (-1) ^ n_p(t, s) * exp(∫_s^t ξ^re_μ(p)(τ) Δτ)`, together with `exp_self`, `exp_zero`, `exp_ne_zero`, `abs_exp`, `exp_pos_of_pos_on_ico`, `IsPosRegressive.exp_pos`, `exp_congr`, `exp_subinterval_eq`, and `exp_kappaTimeScale_eq`.
- `PaperLib.Analysis.TimeScale.IsRegressive.exp_mul_exp`, `PaperLib.Analysis.TimeScale.IsRegressive.exp_swap`, `PaperLib.Analysis.TimeScale.IsRegressive.exp_sigma_left`: Chasles semigroup law `e_p(t, r) e_p(r, s) = e_p(t, s)`, argument-inversion law `e_p(s, t) = e_p(t, s)⁻¹`, and forward-jump relation `e_p(σ(t), s) = (1 + μ(t) p(t)) e_p(t, s)`.
- `PaperLib.Analysis.TimeScale.IsRegressive.continuousOn_exp_left`, `PaperLib.Analysis.TimeScale.IsRegressive.hasDeltaDerivAt_exp_left`, `PaperLib.Analysis.TimeScale.IsRegressive.deltaDeriv_exp_left`, `PaperLib.Analysis.TimeScale.IsRegressive.isCrdDelta_exp_left`, `PaperLib.Analysis.TimeScale.isCrdDelta2_exp_const_left`, `PaperLib.Analysis.TimeScale.deltaDeriv2_exp_const_left`, `PaperLib.Analysis.TimeScale.IsRegressive.eq_mul_exp_of_deltaDeriv_eq`: continuity, first and constant-coefficient second delta derivatives, and global uniqueness for the homogeneous linear initial value problem `y^Δ(t) = p(t) y(t)`.
- `PaperLib.Analysis.TimeScale.IsRegressive.exp_circleAdd`, `PaperLib.Analysis.TimeScale.IsRegressive.exp_circleNeg`, `PaperLib.Analysis.TimeScale.IsRegressive.exp_circleNeg_eq_inv`, `PaperLib.Analysis.TimeScale.IsRegressive.exp_circleSub`, `PaperLib.Analysis.TimeScale.IsRegressive.continuousOn_exp_right`, `PaperLib.Analysis.TimeScale.IsRegressive.hasDeltaDerivAt_exp_right`, `PaperLib.Analysis.TimeScale.IsRegressive.deltaDeriv_exp_right`, `PaperLib.Analysis.TimeScale.IsRegressive.isCrdDelta_exp_right`: Hilger circle-group homomorphism identities and right-argument delta derivative `(e_p(t₀, ·))^Δ(t) = -p(t) e_p(t₀, σ(t))`.
- `PaperLib.Analysis.TimeScale.exp_real`, `PaperLib.Analysis.TimeScale.exp_real_const`, `PaperLib.Analysis.TimeScale.exp_step_const`, `PaperLib.Analysis.TimeScale.deltaDeriv_int_eq_neg_iff`, `PaperLib.Analysis.TimeScale.not_exists_deltaDeriv_int_eq_neg_self`: canonical evaluations on `ℝ` and `hℤ` and nonexistence of global solutions to `y^Δ = -y`, `y(0) = 1` on `ℤ`.
- `PaperLib.Analysis.TimeScale.vopForward`, `PaperLib.Analysis.TimeScale.vopBackward`, `PaperLib.Analysis.TimeScale.IsRegressive.isCrdDelta_vopForward`, `PaperLib.Analysis.TimeScale.IsRegressive.deltaDeriv_vopForward`, `PaperLib.Analysis.TimeScale.IsRegressive.eq_vopForward_of_deltaDeriv_sub_eq`, `PaperLib.Analysis.TimeScale.IsRegressive.isCrdDelta_vopBackward`, `PaperLib.Analysis.TimeScale.IsRegressive.deltaDeriv_vopBackward`, `PaperLib.Analysis.TimeScale.IsRegressive.eq_vopBackward_of_deltaDeriv_sub_eq`, `PaperLib.Analysis.TimeScale.deltaIntegral_exp_const_sigma_of_pos`, `PaperLib.Analysis.TimeScale.IsRegressive.isRdContinuous_abs_exp_sigma`, `PaperLib.Analysis.TimeScale.IsRegressive.bddAbove_duhamel`: forward and backward variation of parameters, positive-constant Duhamel integral identity and `1 / c` bound, and compact-interval boundedness of the Duhamel factor.

**Literature-linked results**

- *theorem, exact match* — Real Hilger time-scale exponential function, Chasles semigroup and circle-group homomorphism laws, delta-differential equation uniqueness, and continuous and discrete evaluations. (42 declarations; Hilger 1990; Agarwal, Bohner, O'Regan & Peterson 2002)
- *theorem, close match* — Forward and backward variation-of-parameters formulas and compact-interval Duhamel kernel bounds for nonhomogeneous linear dynamic equations. (18 declarations; Hilger 1990; Agarwal, Bohner, O'Regan & Peterson 2002)

**Sources**: [Bohner & Peterson 2001](https://doi.org/10.1007/978-1-4612-0201-1), *Dynamic Equations on Time Scales*; [Bohner & Peterson 2003](https://doi.org/10.1007/978-0-8176-8230-9), *Advances in Dynamic Equations on Time Scales*; [Hilger 1990](https://doi.org/10.1007/bf03323153), *Analysis on Measure Chains - A Unified Approach to Continuous and Discrete Calculus*; [Agarwal, Bohner, O'Regan & Peterson 2002](https://doi.org/10.1016/s0377-0427(01)00432-0), *Dynamic equations on time scales: a survey*


### Left-Endpoint Floor Projection, Step Extensions, and Mean Value Inequalities

`PaperLib.Analysis.DifferenceEquation.TimeScale.FloorProj` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DifferenceEquation/TimeScale/FloorProj.lean) · 52 public theorems · 2 definitions · 646 lines

Flags: 1 formalization caveat

This module constructs the left-endpoint floor projection `s_𝕋 : ℝ → ℝ` onto an arbitrary time scale `𝕋`, the associated càdlàg step extension `f̃(x) = f(s_𝕋(x))` used to reduce Hilger's definite delta integral to the Lebesgue integral on half-open real intervals `[a, b)`, and the differential mean value inequalities on `[a, b]_𝕋`.

**Main definitions and results**

- `PaperLib.Analysis.TimeScale.floorProj`: the left-endpoint floor projection `s_𝕋(x) = sup(𝕋 ∩ (-∞, x])` (defaulting to `sInf 𝕋` when `𝕋 ∩ (-∞, x]` is empty), together with unconditional membership in `𝕋`, monotonicity, gap constancy on `[t, σ(t))`, subinterval invariance, and specializations to `ℝ`, `hℤ`, and `ℤ`.
- `PaperLib.Analysis.TimeScale.stepExt`: the càdlàg step extension `f̃(x) = f(s_𝕋(x))` with pointwise algebraic rules and agreement on `[t, σ(t))`.
- `PaperLib.Analysis.TimeScale.countable_isRightScattered`, `PaperLib.Analysis.TimeScale.countable_isLeftScattered`: countability of the sets of right-scattered and left-scattered points of any time scale `𝕋`.
- `PaperLib.Analysis.TimeScale.continuousAt_floorProj_of_isLeftDense`, `PaperLib.Analysis.TimeScale.continuousAt_stepExt_of_not_scattered`, `PaperLib.Analysis.TimeScale.aestronglyMeasurable_stepExt`, `PaperLib.Analysis.TimeScale.integrableOn_stepExt`: continuity of `f̃` away from scattered points of `𝕋` and Lebesgue integrability of `f̃` on `[a, b)` for bounded functions continuous at points with `σ(t) = t`.
- `PaperLib.Analysis.TimeScale.sub_le_mul_sub_of_deltaDeriv_le`, `PaperLib.Analysis.TimeScale.mul_sub_le_sub_of_le_deltaDeriv`, `PaperLib.Analysis.TimeScale.abs_sub_le_mul_sub_of_abs_deltaDeriv_le`, `PaperLib.Analysis.TimeScale.monotoneOn_icc_of_deltaDeriv_nonneg`, `PaperLib.Analysis.TimeScale.eqOn_icc_of_deltaDeriv_eq_zero`, `PaperLib.Analysis.TimeScale.eqOn_icc_of_deltaDeriv_eq`: upper, lower, and absolute differential mean value inequalities, monotonicity criteria, and constancy/uniqueness of antiderivatives on `[a, b]_𝕋`.

**Literature-linked results**

- *theorem, exact match* — Left-endpoint floor projection onto a time scale, cadlag step extension, countability of scattered points, and Lebesgue integrability on real half-open intervals. (45 declarations; Cabada & Vivero 2006; Guseinov 2003)
- *theorem, close match* — Upper, lower, and absolute differential mean value inequalities, monotonicity criteria, and antiderivative uniqueness on compact time-scale intervals. (7 declarations; Hilger 1990; Cabada & Vivero 2006)

**Sources**: [Bohner & Peterson 2001](https://doi.org/10.1007/978-1-4612-0201-1), *Dynamic Equations on Time Scales*; [Bohner & Peterson 2003](https://doi.org/10.1007/978-0-8176-8230-9), *Advances in Dynamic Equations on Time Scales*; [Cabada & Vivero 2006](https://doi.org/10.1016/j.mcm.2005.09.028), *Expression of the Lebesgue Δ-integral on time scales as a usual Lebesgue integral; application to the calculus of Δ-antiderivatives*; [Guseinov 2003](https://doi.org/10.1016/s0022-247x(03)00361-5), *Integration on time scales*; [Hilger 1990](https://doi.org/10.1007/bf03323153), *Analysis on Measure Chains - A Unified Approach to Continuous and Discrete Calculus*


### The Hilger Delta Integral, Fundamental Theorem of Calculus, and Quadratic Extensions

`PaperLib.Analysis.DifferenceEquation.TimeScale.Integral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DifferenceEquation/TimeScale/Integral.lean) · 43 public theorems · 2 definitions · 882 lines

This module constructs Stefan Hilger's definite delta integral on an arbitrary time scale `𝕋` via Lebesgue integration of the càdlàg step extension `TimeScale.stepExt`, establishes its algebraic, order, Chasles, and single-jump properties together with specializations to `ℝ` and `hℤ`, proves Parts I and II of the Fundamental Theorem of Calculus on time scales, and develops the quadratic time-scale monomial `h₂(t, s)` and global `C_rd^{Δ²}` extension from compact subintervals `[a, b]_𝕋`.

**Main definitions and results**

- `PaperLib.Analysis.TimeScale.deltaIntegral`: the definite delta integral `∫_a^b f(τ) Δτ`, together with `PaperLib.Analysis.TimeScale.IsRdContinuous.integrableOn_stepExt`, interval congruence, subinterval invariance, linearity, orientation reversal, and Chasles additivity `PaperLib.Analysis.TimeScale.deltaIntegral_add_adjacent`.
- `PaperLib.Analysis.TimeScale.deltaIntegral_mono_on`, `PaperLib.Analysis.TimeScale.deltaIntegral_nonneg`, `PaperLib.Analysis.TimeScale.abs_deltaIntegral_le`, `PaperLib.Analysis.TimeScale.mul_sub_le_deltaIntegral_of_le`, `PaperLib.Analysis.TimeScale.deltaIntegral_le_mul_sub_of_le`, `PaperLib.Analysis.TimeScale.abs_deltaIntegral_le_mul_sub`: monotonicity, triangle inequality, and integral mean value bounds.
- `PaperLib.Analysis.TimeScale.deltaIntegral_sigma`, `PaperLib.Analysis.TimeScale.deltaIntegral_real_of_le`, `PaperLib.Analysis.TimeScale.deltaIntegral_step_nat`: single-jump formula `∫_t^{σ(t)} f(τ) Δτ = μ(t) f(t)` and canonical specializations to `ℝ` and `hℤ`.
- `PaperLib.Analysis.TimeScale.continuousOn_deltaIntegral_right`, `PaperLib.Analysis.TimeScale.hasDeltaDerivAt_deltaIntegral_right`, `PaperLib.Analysis.TimeScale.deltaDeriv_deltaIntegral_right`, `PaperLib.Analysis.TimeScale.isCrdDelta_deltaIntegral_right`, `PaperLib.Analysis.TimeScale.continuousOn_deltaIntegral_left`, `PaperLib.Analysis.TimeScale.hasDeltaDerivAt_deltaIntegral_left`, `PaperLib.Analysis.TimeScale.deltaDeriv_deltaIntegral_left`, `PaperLib.Analysis.TimeScale.isCrdDelta_deltaIntegral_left`, `PaperLib.Analysis.TimeScale.deltaIntegral_deltaDeriv`: Fundamental Theorem of Calculus Parts I (both endpoints) and II on time scales.
- `PaperLib.Analysis.TimeScale.h2`, `PaperLib.Analysis.TimeScale.h2_nonneg`, `PaperLib.Analysis.TimeScale.deltaDeriv_h2`, `PaperLib.Analysis.TimeScale.deltaDeriv2_h2`, `PaperLib.Analysis.TimeScale.isCrdDelta2_h2`, `PaperLib.Analysis.TimeScale.IsCrdDelta2.exists_global_extension`: the quadratic time-scale monomial `h₂(t, s) = ∫_s^t (τ - s) Δτ` and global `C_rd^{Δ²}(𝕋)` extension from compact subintervals `[a, b]_𝕋` with `[a, b]_𝕋^{κ²} ≠ ∅`.

**Literature-linked results**

- *theorem, exact match* — Definite Hilger delta integral via Lebesgue step-extension integration, Chasles additivity, order and mean-value bounds, single-jump evaluation, and first and second fundamental theorems of delta calculus. (35 declarations; Cabada & Vivero 2006; Guseinov 2003; Hilger 1990)
- *theorem, close match* — Quadratic time-scale Taylor monomial nonnegativity and second delta derivative and global C_rd second-order extension from compact subintervals. (8 declarations; Agarwal, Bohner, O'Regan & Peterson 2002; Hilger 1990)

**Sources**: [Bohner & Peterson 2001](https://doi.org/10.1007/978-1-4612-0201-1), *Dynamic Equations on Time Scales*; [Bohner & Peterson 2003](https://doi.org/10.1007/978-0-8176-8230-9), *Advances in Dynamic Equations on Time Scales*; [Cabada & Vivero 2006](https://doi.org/10.1016/j.mcm.2005.09.028), *Expression of the Lebesgue Δ-integral on time scales as a usual Lebesgue integral; application to the calculus of Δ-antiderivatives*; [Guseinov 2003](https://doi.org/10.1016/s0022-247x(03)00361-5), *Integration on time scales*; [Hilger 1990](https://doi.org/10.1007/bf03323153), *Analysis on Measure Chains - A Unified Approach to Continuous and Discrete Calculus*; [Agarwal, Bohner, O'Regan & Peterson 2002](https://doi.org/10.1016/s0377-0427(01)00432-0), *Dynamic equations on time scales: a survey*


### Right-Dense Continuity and Regularity Spaces on Time Scales

`PaperLib.Analysis.DifferenceEquation.TimeScale.RdContinuous` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DifferenceEquation/TimeScale/RdContinuous.lean) · 72 public theorems · 4 definitions · 1,003 lines

Flags: 1 formalization caveat

This module develops Stefan Hilger's regulated function space `C_rd(𝕋)` of right-dense continuous functions on a time scale `𝕋`, together with the higher delta-regularity spaces `C_rd^Δ(𝕋)` and `C_rd^{Δ²}(𝕋)` used for delta antiderivatives, boundary value problems, and dynamic equations.

**Main definitions and results**

- `PaperLib.Analysis.TimeScale.IsRdContinuous`: right-dense continuity `f ∈ C_rd(𝕋)` (continuity within `𝕋` at every point `t ∈ 𝕋` with `σ(t) = t`, and existence of finite left-sided limits within `𝕋` at every left-dense point of `𝕋`), congruence, derived-domain restriction to `𝕋^κ`, commutative `ℝ`-algebra and absolute-value closure, quotient closure, and specializations to `ℝ`, `[a, b]`, `hℤ`, and `ℤ`.
- `PaperLib.Analysis.TimeScale.IsCrdDelta`, `PaperLib.Analysis.TimeScale.IsCrdDelta2`: the regularity spaces `C_rd^Δ(𝕋)` and `C_rd^{Δ²}(𝕋)`, continuity and rd-continuity inclusions, congruence, derived-domain characterizations, and algebraic closure rules.
- `PaperLib.Analysis.TimeScale.isRdContinuous_sigma`, `PaperLib.Analysis.TimeScale.isRdContinuous_mu`, `PaperLib.Analysis.TimeScale.not_continuousWithinAt_mu_hybrid_one`, `PaperLib.Analysis.TimeScale.isRdContinuous_comp_sigma_of_continuousOn`: rd-continuity of the forward jump `σ`, graininess `μ`, and jump compositions `f ∘ σ`, contrasted with discontinuity of `μ` at the left-dense right-scattered interface `t = 1` of `[0, 1] ∪ [2, 3]`.
- `PaperLib.Analysis.TimeScale.clamp`, `PaperLib.Analysis.TimeScale.isRdContinuous_clamp`, `PaperLib.Analysis.TimeScale.IsRdContinuous.subinterval`, `PaperLib.Analysis.TimeScale.IsRdContinuous.exists_abs_le_icc`, `PaperLib.Analysis.TimeScale.IsRdContinuous.exists_abs_le_of_isCompact`: global constant-endpoint clamping from `[a, b]_𝕋` to `𝕋`, sharp subinterval restriction, and boundedness of rd-continuous functions on compact time-scale intervals and compact time scales.

**Literature-linked results**

- *theorem, exact match* — Right-dense continuous function algebra C_rd and higher delta-differentiable regularity spaces on time scales, rd-continuity of jump and graininess maps, and hybrid interface sharpness. (64 declarations; Hilger 1990; Agarwal, Bohner, O'Regan & Peterson 2002)
- *theorem, close match* — Constant-endpoint interval clamping and uniform boundedness of rd-continuous functions on compact time-scale intervals. (8 declarations; Hilger 1990; Fraňková 1991)

**Sources**: [Bohner & Peterson 2001](https://doi.org/10.1007/978-1-4612-0201-1), *Dynamic Equations on Time Scales*; [Lakshmikantham, Sivasundaram & Kaymakçalan 1996](https://doi.org/10.1007/978-1-4757-2449-3), *Dynamic Systems on Measure Chains*; [Hilger 1990](https://doi.org/10.1007/bf03323153), *Analysis on Measure Chains - A Unified Approach to Continuous and Discrete Calculus*; [Agarwal, Bohner, O'Regan & Peterson 2002](https://doi.org/10.1016/s0377-0427(01)00432-0), *Dynamic equations on time scales: a survey*; [Fraňková 1991](https://doi.org/10.21136/mb.1991.126195), *Regulated functions*


### Regressive Functions, the Hilger Circle Group, and the Cylinder Transform

`PaperLib.Analysis.DifferenceEquation.TimeScale.Regressive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DifferenceEquation/TimeScale/Regressive.lean) · 88 public theorems · 9 definitions · 880 lines

Flags: 1 formalization caveat

This module develops Stefan Hilger's regressive function spaces `ℛ(𝕋, ℝ)` and `ℛ⁺(𝕋, ℝ)` on an arbitrary time scale `𝕋`, the abelian Hilger circle group `(ℛ, ⊕, ⊖, 0)` with positively regressive subgroup `ℛ⁺`, the real modulus cylinder transform `ξ^re_μ(p)`, and the finite negative-jump sign count `n_p(t, s)` governing sign changes of the time-scale exponential across right-scattered jumps.

**Main definitions and results**

- `PaperLib.Analysis.TimeScale.IsRegressive`, `PaperLib.Analysis.TimeScale.IsPosRegressive`: rd-continuous regressive (`1 + μ(t)p(t) ≠ 0`) and positively regressive (`1 + μ(t)p(t) > 0`) predicates on `𝕋`, congruence, canonical evaluations on `ℝ`, `hℤ`, and `ℤ`, and restrictions to `𝕋^κ` and compact subintervals `[a, b]_𝕋`.
- `PaperLib.Analysis.TimeScale.circleAdd`, `PaperLib.Analysis.TimeScale.circleNeg`, `PaperLib.Analysis.TimeScale.circleSub`: Hilger circle addition `p ⊕ q`, circle minus `⊖p`, and circle subtraction `p ⊖ q`, pointwise factorizations of `1 + μ(p ⊕ q)` and `1 + μ(⊖p)`, abelian-group identities, and closure of `IsRegressive` and `IsPosRegressive`.
- `PaperLib.Analysis.TimeScale.cylRe`: the real modulus cylinder transform `ξ^re_μ(p)(t)`, exponential jump recovery `exp(μ(t) ξ^re_μ(p)(t)) = |1 + μ(t) p(t)|`, logarithm-group homomorphism identities for `p ⊕ q` and `⊖p`, and rd-continuity `IsRegressive.isRdContinuous_cylRe`.
- `PaperLib.Analysis.TimeScale.negJumpSet`, `PaperLib.Analysis.TimeScale.negJumpCount`: the negative-jump set `N_p(t, s)` and sign count `n_p(t, s)`, local positivity of `1 + μ p` near `μ(t) = 0` points and left-dense points, finiteness `IsRegressive.finite_negJumpSet`, and the sign-factor identities for `σ(t)`, interval concatenation, `p ⊕ q`, and `⊖p`.

**Literature-linked results**

- *theorem, exact match* — Regressive and positively regressive function spaces, abelian Hilger circle group operations, and real modulus cylinder transformation homomorphism laws. (77 declarations; Hilger 1990; Hilger 1997)
- *theorem, close match* — Finiteness of negative-regressive jump sets on compact time-scale intervals and sign-factor cocycle identities across concatenations and circle additions. (11 declarations; Hilger 1990; Agarwal, Bohner, O'Regan & Peterson 2002)

**Sources**: [Bohner & Peterson 2001](https://doi.org/10.1007/978-1-4612-0201-1), *Dynamic Equations on Time Scales*; [Lakshmikantham, Sivasundaram & Kaymakçalan 1996](https://doi.org/10.1007/978-1-4757-2449-3), *Dynamic Systems on Measure Chains*; [Hilger 1990](https://doi.org/10.1007/bf03323153), *Analysis on Measure Chains - A Unified Approach to Continuous and Discrete Calculus*; [Hilger 1997](https://doi.org/10.1016/s0362-546x(96)00204-0), *Differential and difference calculus - Unified!*; [Agarwal, Bohner, O'Regan & Peterson 2002](https://doi.org/10.1016/s0377-0427(01)00432-0), *Dynamic equations on time scales: a survey*


