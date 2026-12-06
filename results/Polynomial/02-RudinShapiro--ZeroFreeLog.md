# Polynomial — RudinShapiro – ZeroFreeLog

Area `PaperLib.Analysis.Polynomial` of DeepMind's PaperLib: 112 modules, 3,238 public theorems, 419 definitions. This file is part 2 of 2 (25 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `RudinShapiro/Basic` | 65 | Unimodular Polynomials and Rudin–Shapiro Algebraic Identities |
| `RudinShapiro/BihomogeneousRigidity` | 18 | Bihomogeneous Functional Equation Rigidity and Contraction Iterate Convergence |
| `RudinShapiro/BombieriWalsh` | 30 | Bombieri Bihomogeneous Hilbert Space and Walsh Substitution Unitarity |
| `RudinShapiro/ContinuousEquidistribution` | 11 | Closed-Unit-Disk Continuous Equidistribution and Saffari's $L^q$-Mean Asymptotics |
| `RudinShapiro/DyadicSpectrum` | 28 | Normalized Rudin–Shapiro Circle Functions, Dyadic Spectrum, and Zero Bounds |
| `RudinShapiro/HomogeneousRigidity` | 10 | Homogeneous Binary Forms and Rudin–Shapiro Functional Equation Rigidity |
| `RudinShapiro/MixedMoments` | 15 | Dyadic Fourier Moment Recursion and Rodgers's Mixed-Moment Theorem |
| `RudinShapiro/MontgomeryDistribution` | 9 | Montgomery's Unit-Disk Equidistribution and Borel-Measurable Sharpness |
| `RudinShapiro/SaffariDistribution` | 12 | Saffari's Uniform Squared-Modulus Distribution and Eventual Concentration |
| `RudinShapiro/TransferOperator` | 32 | Bombieri Transfer Operator, Contraction Identity, and Unimodular Eigenvectors |
| `SchurCohn` | 35 | Schur–Cohn Disk Root Counting and Rational Certificate |
| `SchurCohnMatrix` | 39 | The Schur–Cohn Hermitian Matrix Criterion and Companion Stein Identity |
| `SelfInversive` | 49 | Self-Inversive Polynomials, Schinzel–Lakatos Dominance, and Trigonometric Variation Criteria |
| `ShiftedCircle` | 40 | Shifted-Circle Polynomial Supremum Norms, Quotient Bounds, and Multiplicity Estimates |
| `SignChange` | 33 | Single-Sign-Change Real Polynomials and Taylor-Shifted Root Isolation |
| `Sikkema` | 8 | Sikkema's Sharp Constant for Bernstein Polynomial Approximation |
| `SikkemaCore` | 26 | Sikkema's Bernstein Step-Moment Core: Fourth Moment, Hoeffding Tails, and Small Degrees |
| `Stable/Basic` | 68 | Upper-Half-Plane Stable Polynomials, Closure Laws, and Laguerre Polar Derivatives |
| `Stable/GardingHyperbolic` | 48 | Gårding Hyperbolic Polynomials and Real-Rooted Line Restrictions |
| `Stable/Symbol` | 26 | Bivariate Linear Extensions and the Univariate Borcea–Brändén Symbol Theorem |
| `SubarcLowerBound` | 26 | Borwein--Erdélyi Subarc Lower Bounds |
| `TorusNorm` | 68 | Multivariate Torus Supremum Norm, Polydisc Maximum Modulus, and Sub-Littlewood Bounds |
| `UniformGridBound` | 23 | Uniform-Grid Lagrange Interpolation and Coefficient Length Bounds |
| `ZeroClustering` | 47 | Polynomial Zero-Counting Measure, Radial Localization, and Bounded-Lipschitz Discrepancy |
| `ZeroFreeLog` | 67 | Taylor--Logarithm Approximation for Zero-Free Polynomials |

### Unimodular Polynomials and Rudin–Shapiro Algebraic Identities

`PaperLib.Analysis.Polynomial.RudinShapiro.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Polynomial/RudinShapiro/Basic.lean) · 65 public theorems · 3 definitions · 591 lines

This module develops the algebraic and unit-circle norm theory of unimodular polynomials $\mathcal{K}_n$ and the Rudin–Shapiro polynomials $P_k, Q_k \in \mathbb{C}[X]$:

1. **Unimodular polynomials (`Polynomial.IsUnimodularPoly`)**: degree-$n$ complex polynomials with $|p_k| = 1$ for $0 \le k \le n$, their exact $\ell^2$ and $L^2(\mathbb{T})$ norm $\sqrt{n + 1}$, Landau's Mahler measure bound $M(p) \le \sqrt{n + 1}$, bridges to `Polynomial.IsLittlewoodPoly`, and concrete membership/non-membership witnesses.
2. **Rudin–Shapiro polynomials (`Polynomial.rudinShapiroP`, `Polynomial.rudinShapiroQ`)**: lifting `TauCeti.rudinShapiroPolyP` and `TauCeti.rudinShapiroPolyQ` to $\mathbb{C}[X]$, coefficient, degree, unimodularity, Littlewood shift, and conjugation laws, the unit-circle parallelogram identity $|P_k(z)|^2 + |Q_k(z)|^2 = 2^{k+1}$ ($|z| = 1$), exact signed reversal-negation identities $Q_k(-z) = (-1)^{k-1} P_k^{\mathrm{rev}}(z)$ and $P_k(-z) = (-1)^k Q_k^{\mathrm{rev}}(z)$ ($k \ge 1$), antipodal modulus symmetry $|Q_k(-z)| = |P_k(z)|$, and equality of $L^q(\mathbb{T})$ norms and Mahler measures for $P_k$ and $Q_k$.

**Main declarations**

- `Polynomial.IsUnimodularPoly`, `Polynomial.isUnimodularPoly_def`, `Polynomial.isUnimodularPoly_iff`, `Polynomial.IsUnimodularPoly.natDegree_eq`, `Polynomial.IsUnimodularPoly.ne_zero`, `Polynomial.IsUnimodularPoly.l2Norm_eq_sqrt`, `Polynomial.IsUnimodularPoly.circleLpNorm_two_eq_sqrt`, `Polynomial.IsUnimodularPoly.mahlerMeasure_le_sqrt`, `Polynomial.isLittlewoodPoly_X_mul_iff`, `Polynomial.isUnimodularPoly_of_isLittlewoodPoly_X_mul`, `Polynomial.IsLittlewoodPoly.isUnimodularPoly_divX`, `Polynomial.isUnimodularPoly_one_add_X`, `Polynomial.not_isUnimodularPoly_zero`, `Polynomial.not_isUnimodularPoly_one_X`.
- `Polynomial.rudinShapiroP`, `Polynomial.rudinShapiroQ`, `Polynomial.rudinShapiroP_def`, `Polynomial.rudinShapiroQ_def`, `Polynomial.rudinShapiroP_zero`, `Polynomial.rudinShapiroQ_zero`, `Polynomial.rudinShapiroP_succ`, `Polynomial.rudinShapiroQ_succ`, `Polynomial.eval_rudinShapiroP`, `Polynomial.eval_rudinShapiroQ`, `Polynomial.coeff_rudinShapiroP`, `Polynomial.coeff_rudinShapiroQ`, `Polynomial.im_coeff_rudinShapiroP`, `Polynomial.im_coeff_rudinShapiroQ`, `Polynomial.natDegree_rudinShapiroP`, `Polynomial.natDegree_rudinShapiroQ`, `Polynomial.eval_zero_rudinShapiroP`, `Polynomial.eval_zero_rudinShapiroQ`, `Polynomial.isUnimodularPoly_rudinShapiroP`, `Polynomial.isUnimodularPoly_rudinShapiroQ`, `Polynomial.isLittlewoodPoly_X_mul_rudinShapiroP`, `Polynomial.isLittlewoodPoly_X_mul_rudinShapiroQ`, `Polynomial.norm_eval_rudinShapiroP_sq_add_Q_sq_succ`, `Polynomial.norm_eval_rudinShapiroP_sq_add_Q_sq`, `Polynomial.norm_eval_rudinShapiroP_exp_sq_add_Q_sq`, `Polynomial.eval_reverse_eq_pow_mul_eval_inv`, `Polynomial.reverse_rudinShapiroP_succ`, `Polynomial.reverse_rudinShapiroQ_succ`, `Polynomial.eval_rudinShapiroQ_neg_eq_reverse`, `Polynomial.eval_rudinShapiroP_neg_eq_reverse`, `Polynomial.eval_rudinShapiroQ_neg_eq_pow_eval_inv`, `Polynomial.eval_rudinShapiroP_neg_eq_pow_eval_inv`, `Polynomial.norm_eval_rudinShapiroQ_neg_eq_P`, `Polynomial.norm_eval_rudinShapiroP_neg_eq_Q`, `Polynomial.norm_eval_rudinShapiroP_exp_add_pi`, `Polynomial.norm_eval_rudinShapiroQ_exp_add_pi`, `Polynomial.circleLpNorm_rudinShapiroP_eq_Q`, `Polynomial.mahlerMeasure_rudinShapiroP_eq_Q`.

**Literature-linked results**

- *theorem, exact match* — Unimodular polynomials, Rudin-Shapiro recursion, parallelogram law on the unit circle, and supremum bounds. (65 declarations; Rudin 1959; Brillhart 1973; Brillhart, Erdős & Morton 1983; Brillhart & Morton 1996)

**Sources**: [Borwein & Erdélyi 1995](https://doi.org/10.1007/978-1-4612-0793-1), *Polynomials and Polynomial Inequalities*; [Queffélec 2010](https://doi.org/10.1007/978-3-642-11212-6), *Substitution Dynamical Systems — Spectral Analysis*; [Rudin 1959](https://doi.org/10.1090/s0002-9939-1959-0116184-5), *Some Theorems on Fourier Coefficients*; [Brillhart 1973](https://doi.org/10.1215/s0012-7094-73-04028-3), *On the Rudin-Shapiro polynomials*; [Brillhart, Erdős & Morton 1983](https://doi.org/10.2140/pjm.1983.107.39), *On sums of Rudin-Shapiro coefficients. II*; [Brillhart & Morton 1996](https://doi.org/10.1080/00029890.1996.12004830), *A Case Study in Mathematical Research: The Golay-Rudin-Shapiro Sequence*


### Bihomogeneous Functional Equation Rigidity and Contraction Iterate Convergence

`PaperLib.Analysis.Polynomial.RudinShapiro.BihomogeneousRigidity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Polynomial/RudinShapiro/BihomogeneousRigidity.lean) · 18 public theorems · 4 definitions · 672 lines

This module establishes the skew-diagonal kernel factorization and spectral rigidity of the bihomogeneous Rudin–Shapiro functional equation together with iterate convergence for linear contractions on finite-dimensional complex inner product spaces:

1. **Bihomogeneous forms and canonical invariant vector**: defines `Polynomial.evalBihomog` and `Polynomial.bihomogInvVec` representing `(u * u' + v * v') ^ a`, with linearity and coefficient-uniqueness lemmas (`Polynomial.evalBihomog_eq_zero_iff`).
2. **Skew-diagonal kernel and bihomogeneous rigidity**: proves boundary vanishing (`Polynomial.evalBihomog_zero_left_eq_zero_of_diag_eq_zero`, `Polynomial.evalBihomog_zero_right_eq_zero_of_diag_eq_zero`), alternating diagonal factorization through `u * u' + v * v'` (`Polynomial.exists_bihomog_factor_of_diag_eq_zero`), off-diagonal vanishing (`Polynomial.bihomog_functionalEq_eq_zero_of_ne`), diagonal rigidity (`Polynomial.bihomog_functionalEq_diag`), and invariance of `Polynomial.bihomogInvVec` (`Polynomial.bihomogInvVec_satisfies_functionalEq`) under standard Lean axioms.
3. **Finite-dimensional Hilbert contraction convergence**: proves `LinearMap.tendsto_iterate_contraction_zero` for universe-polymorphic finite-dimensional complex inner product spaces without unimodular eigenvalues, accompanied by positive and negative sharpness witnesses (`LinearMap.tendsto_iterate_half_id_zero`, `LinearMap.not_tendsto_iterate_id_zero`).

**Main declarations**

- `Polynomial.evalBihomog`, `Polynomial.evalBihomog_def`, `Polynomial.evalBihomog_zero`, `Polynomial.evalBihomog_add`, `Polynomial.evalBihomog_sub`, `Polynomial.evalBihomog_smul`, `Polynomial.evalBihomog_eq_zero_iff`.
- `Polynomial.bihomogInvVec`, `Polynomial.bihomogInvVec_def`, `Polynomial.bihomogInvVec_apply`, `Polynomial.evalBihomog_bihomogInvVec`.
- `Polynomial.evalBihomog_zero_left_eq_zero_of_diag_eq_zero`, `Polynomial.evalBihomog_zero_right_eq_zero_of_diag_eq_zero`, `Polynomial.exists_bihomog_factor_of_diag_eq_zero`.
- `Polynomial.bihomog_functionalEq_eq_zero_of_ne`, `Polynomial.bihomog_functionalEq_diag`, `Polynomial.bihomogInvVec_satisfies_functionalEq`.
- `LinearMap.tendsto_iterate_contraction_zero`, `LinearMap.tendsto_iterate_half_id_zero`, `LinearMap.not_tendsto_iterate_id_zero`.

**Literature-linked results**

- *theorem, close match* — Bihomogeneous Rudin-Shapiro functional-equation rigidity and contraction iterate convergence. (18 declarations; Bombieri & Bourgain 2009; Rudin 1959; Brillhart 1973)

**Sources**: [Queffélec 2010](https://doi.org/10.1007/978-3-642-11212-6), *Substitution Dynamical Systems — Spectral Analysis*; [Borwein & Erdélyi 1995](https://doi.org/10.1007/978-1-4612-0793-1), *Polynomials and Polynomial Inequalities*; [Bombieri & Bourgain 2009](https://doi.org/10.4171/jems/163), *On Kahane's ultraflat polynomials*; [Rudin 1959](https://doi.org/10.1090/s0002-9939-1959-0116184-5), *Some Theorems on Fourier Coefficients*; [Brillhart 1973](https://doi.org/10.1215/s0012-7094-73-04028-3), *On the Rudin-Shapiro polynomials*


### Bombieri Bihomogeneous Hilbert Space and Walsh Substitution Unitarity

`PaperLib.Analysis.Polynomial.RudinShapiro.BombieriWalsh` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Polynomial/RudinShapiro/BombieriWalsh.lean) · 30 public theorems · 9 definitions · 542 lines

This module constructs the Bombieri-orthonormalized bihomogeneous Hilbert spaces and the Hadamard–Walsh substitution operators governing dyadic Fourier moments of Rudin–Shapiro polynomials under standard Lean axioms:

1. **Bombieri-orthonormalized bihomogeneous and transfer state spaces**: defines the dyadic frequency window `Polynomial.rsFreqRange a b = {-b, ..., a}`, the Bombieri Hilbert space `Polynomial.BihomogHilb a b`, the direct-sum state space `Polynomial.TransferHilb a b`, and the Bombieri scaling map `Polynomial.toBihomogCoeff` via `Polynomial.bombieriWeight`, proving exact Bombieri norm and inner-product identities (`Polynomial.norm_sq_bihomogHilb_eq_bombieri`, `Polynomial.inner_bihomogHilb_eq_bombieri`).
2. **Hadamard–Walsh substitution operators and Bombieri unitarity**: defines the Walsh polynomial coefficients `Polynomial.walshCoeff`, the homogeneous operator `Polynomial.walshHomogOp`, and its bihomogeneous tensor product `Polynomial.walshBihomogOp`, proving Bombieri unitarity (`Polynomial.inner_walshHomogOp`, `Polynomial.inner_walshBihomogOp`) and the polynomial substitution identity (`Polynomial.evalBihomog_toBihomogCoeff_walshBihomogOp`).

**Main declarations**

- `Polynomial.rsFreqRange`, `Polynomial.rsFreqRange_def`, `Polynomial.mem_rsFreqRange`, `Polynomial.zero_mem_rsFreqRange`, `Polynomial.BihomogHilb`, `Polynomial.TransferHilb`.
- `Polynomial.bombieriWeight`, `Polynomial.bombieriWeight_def`, `Polynomial.bombieriWeight_pos`, `Polynomial.bombieriWeight_eq_mul`, `Polynomial.bombieriWeight_sq`, `Polynomial.toBihomogCoeff`, `Polynomial.toBihomogCoeff_def`, `Polynomial.toBihomogCoeff_apply`, `Polynomial.toBihomogCoeff_injective`, `Polynomial.norm_sq_bihomogHilb_eq_bombieri`, `Polynomial.inner_bihomogHilb_eq_bombieri`.
- `Polynomial.walshCoeff`, `Polynomial.walshCoeff_def`, `Polynomial.sum_walshCoeff_mul_pow`, `Polynomial.walshHomogOp`, `Polynomial.walshHomogOp_ofLp`, `Polynomial.inner_walshHomogOp`, `Polynomial.norm_walshHomogOp`, `Polynomial.walshBihomogOp`, `Polynomial.walshBihomogOp_ofLp`, `Polynomial.inner_walshBihomogOp`, `Polynomial.norm_walshBihomogOp`, `Polynomial.evalBihomog_toBihomogCoeff_walshBihomogOp`.

**Literature-linked results**

- *theorem, close match* — Bombieri-weighted bihomogeneous Hilbert spaces and unitarity of Hadamard-Walsh substitutions. (30 declarations; Bombieri & Bourgain 2009; Borwein & Mossinghoff 2000; Brillhart 1973)

**Sources**: [Queffélec 2010](https://doi.org/10.1007/978-3-642-11212-6), *Substitution Dynamical Systems — Spectral Analysis*; [Borwein & Erdélyi 1995](https://doi.org/10.1007/978-1-4612-0793-1), *Polynomials and Polynomial Inequalities*; [Bombieri & Bourgain 2009](https://doi.org/10.4171/jems/163), *On Kahane's ultraflat polynomials*; [Borwein & Mossinghoff 2000](https://doi.org/10.1090/s0025-5718-00-01221-7), *Rudin-Shapiro-like polynomials in L4*; [Brillhart 1973](https://doi.org/10.1215/s0012-7094-73-04028-3), *On the Rudin-Shapiro polynomials*


### Closed-Unit-Disk Continuous Equidistribution and Saffari's $L^q$-Mean Asymptotics

`PaperLib.Analysis.Polynomial.RudinShapiro.ContinuousEquidistribution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Polynomial/RudinShapiro/ContinuousEquidistribution.lean) · 11 public theorems · 0 definitions · 545 lines

This module lifts Rodgers's Mixed-Moment Theorem for the normalized Rudin–Shapiro circle functions $u_k(t) = P_k(e^{it}) / \sqrt{2^{k+1}}$ and $v_k(t) = Q_k(e^{it}) / \sqrt{2^{k+1}}$ to continuous test functions on the closed unit disk $\overline{D} = \{z \in \mathbb{C} : |z| \le 1\}$ and deduces Saffari's $L^q$-mean asymptotics under standard Lean axioms:

1. **Polar unit-disk integrals and monomial area moments**: evaluates the normalized Lebesgue area moments $\pi^{-1} \int_{\overline{D}} z^a \overline{z}^b\,\mathrm{d}A(z) = \delta_{a,b}/(a+1)$ via polar coordinates (`Polynomial.integral_closedBall_pow_mul_conj`) together with the radial reduction formulas `Polynomial.integral_closedBall_radial` and `Polynomial.integral_closedBall_comp_norm_sq`.
2. **Continuous equidistribution on $\overline{D}$**: applies the complex Stone–Weierstrass theorem on $\overline{D}$ to establish $(2\pi)^{-1} \int_0^{2\pi} f(u_k(t))\,\mathrm{d}t \to \pi^{-1} \int_{\overline{D}} f(z)\, \mathrm{d}A(z)$ (and identically for $v_k$) for all complex-valued and real-valued continuous functions on $\overline{D}$.
3. **Saffari's $L^q$-mean asymptotics**: specializes real continuous equidistribution to $z \mapsto |z|^q$ ($q > 0$) to prove $M_q(P_k) / \sqrt{2^{k+1}} = M_q(Q_k) / \sqrt{2^{k+1}} \to (q/2 + 1)^{-1/q}$ and the asymptotic equivalences $M_q(P_k) \sim \sqrt{2^{k+1}} / (q/2 + 1)^{1/q}$ and $M_q(Q_k) \sim \sqrt{2^{k+1}} / (q/2 + 1)^{1/q}$.

**Main declarations**

- `Polynomial.integral_closedBall_pow_mul_conj`, `Polynomial.integral_closedBall_radial`, `Polynomial.integral_closedBall_comp_norm_sq`.
- `Polynomial.tendsto_circleAverage_comp_rudinShapiroNormP`, `Polynomial.tendsto_circleAverage_comp_rudinShapiroNormQ`, `Polynomial.tendsto_circleAverage_real_comp_rudinShapiroNormP`, `Polynomial.tendsto_circleAverage_real_comp_rudinShapiroNormQ`.
- `Polynomial.tendsto_circleLpNorm_rudinShapiroP_div_sqrt`, `Polynomial.tendsto_circleLpNorm_rudinShapiroQ_div_sqrt`, `Polynomial.isEquivalent_circleLpNorm_rudinShapiroP`, `Polynomial.isEquivalent_circleLpNorm_rudinShapiroQ`.

**Literature-linked results**

- *theorem, close match* — Closed-unit-disk continuous joint equidistribution and Saffari L^q-mean asymptotics for Rudin-Shapiro polynomials. (11 declarations; Rudin 1959; Brillhart 1973; Borwein & Mossinghoff 2000)

**Sources**: [Queffélec 2010](https://doi.org/10.1007/978-3-642-11212-6), *Substitution Dynamical Systems — Spectral Analysis*; [Zygmund 2003](https://doi.org/10.1017/cbo9781316036587), *Trigonometric Series*; [Rudin 1959](https://doi.org/10.1090/s0002-9939-1959-0116184-5), *Some Theorems on Fourier Coefficients*; [Brillhart 1973](https://doi.org/10.1215/s0012-7094-73-04028-3), *On the Rudin-Shapiro polynomials*; [Borwein & Mossinghoff 2000](https://doi.org/10.1090/s0025-5718-00-01221-7), *Rudin-Shapiro-like polynomials in L4*


### Normalized Rudin–Shapiro Circle Functions, Dyadic Spectrum, and Zero Bounds

`PaperLib.Analysis.Polynomial.RudinShapiro.DyadicSpectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Polynomial/RudinShapiro/DyadicSpectrum.lean) · 28 public theorems · 3 definitions · 526 lines

This module develops the analytic unit-circle properties of the normalized Rudin–Shapiro pair and the algebraic zero-counting bound for modulus level sets of real-coefficient polynomials:

1. **Normalized unit-circle functions (`Polynomial.rudinShapiroNormP`, `Polynomial.rudinShapiroNormQ`)**: the unit-sphere pair $u_k(t) = P_k(e^{it}) / \sqrt{2^{k+1}}$ and $v_k(t) = Q_k(e^{it}) / \sqrt{2^{k+1}}$, their coupled recurrence, continuity, $2\pi$-periodicity, closed-unit-disk membership, and dyadic Fourier spectrum vanishing for $u_k^i v_k^{a-i} \overline{u_k}^j \overline{v_k}^{b-j}$ at frequencies $\ell \cdot 2^k$ outside $[-b, a]$.
2. **Trigonometric polynomial zero-counting bound**: for real-coefficient $p \in \mathbb{C}[X]$ with $p(0) \neq 0$ and $\deg p \ge 1$, $\{t \in [0, 2\pi) : |p(e^{it})|^2 = c\}$ and its quotient image in `AddCircle (2 * π)` are finite with equal cardinality at most $2 \deg p$, with specializations to $P_k$ and $Q_k$ ($k \ge 1$).

**Main declarations**

- `Polynomial.rudinShapiroNormP`, `Polynomial.rudinShapiroNormQ`, `Polynomial.rudinShapiroNormP_def`, `Polynomial.rudinShapiroNormQ_def`, `Polynomial.rudinShapiroNormP_zero`, `Polynomial.rudinShapiroNormQ_zero`, `Polynomial.rudinShapiroNormP_succ`, `Polynomial.rudinShapiroNormQ_succ`, `Polynomial.continuous_rudinShapiroNormP`, `Polynomial.continuous_rudinShapiroNormQ`, `Polynomial.periodic_rudinShapiroNormP`, `Polynomial.periodic_rudinShapiroNormQ`, `Polynomial.norm_rudinShapiroNormP_sq_add_Q_sq`, `Polynomial.norm_rudinShapiroNormP_le_one`, `Polynomial.norm_rudinShapiroNormQ_le_one`, `Polynomial.mem_closedBall_rudinShapiroNormP`, `Polynomial.mem_closedBall_rudinShapiroNormQ`, `Polynomial.integral_exp_neg_mul_rudinShapiroNorm_eq_zero_of_not_mem_Icc`.
- `Polynomial.finite_zeros_norm_eval_exp_sq_sub`, `Polynomial.ncard_zeros_norm_eval_exp_sq_sub_le`, `Polynomial.toAddCircle_coe_eq_eval_exp`, `Polynomial.ncard_zeros_norm_toAddCircle_sq_eq_Ico`, `Polynomial.finite_zeros_norm_toAddCircle_sq_sub`, `Polynomial.ncard_zeros_norm_toAddCircle_sq_sub_le`, `Polynomial.finite_zeros_norm_eval_rudinShapiroP_exp_sq`, `Polynomial.finite_zeros_norm_eval_rudinShapiroQ_exp_sq`, `Polynomial.ncard_zeros_norm_eval_rudinShapiroP_exp_sq_le`, `Polynomial.ncard_zeros_norm_eval_rudinShapiroQ_exp_sq_le`, `Polynomial.ncard_zeros_norm_toAddCircle_rudinShapiroP_sq_le`, `Polynomial.ncard_zeros_norm_toAddCircle_rudinShapiroQ_sq_le`.

**Literature-linked results**

- *theorem, exact match* — Normalized Rudin-Shapiro unit-circle pairs, dyadic Fourier spectrum, and angular zero-count bounds. (28 declarations; Brillhart 1973; Brillhart, Erdős & Morton 1983; Brillhart & Morton 1996)

**Sources**: [Queffélec 2010](https://doi.org/10.1007/978-3-642-11212-6), *Substitution Dynamical Systems — Spectral Analysis*; [Borwein & Erdélyi 1995](https://doi.org/10.1007/978-1-4612-0793-1), *Polynomials and Polynomial Inequalities*; [Brillhart 1973](https://doi.org/10.1215/s0012-7094-73-04028-3), *On the Rudin-Shapiro polynomials*; [Brillhart, Erdős & Morton 1983](https://doi.org/10.2140/pjm.1983.107.39), *On sums of Rudin-Shapiro coefficients. II*; [Brillhart & Morton 1996](https://doi.org/10.1080/00029890.1996.12004830), *A Case Study in Mathematical Research: The Golay-Rudin-Shapiro Sequence*


### Homogeneous Binary Forms and Rudin–Shapiro Functional Equation Rigidity

`PaperLib.Analysis.Polynomial.RudinShapiro.HomogeneousRigidity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Polynomial/RudinShapiro/HomogeneousRigidity.lean) · 10 public theorems · 2 definitions · 453 lines

This module establishes the algebraic rigidity of the homogeneous Rudin–Shapiro functional equation for finite Laurent polynomials taking values in complex homogeneous binary forms:

1. **Homogeneous degree-`d` binary forms**: defines `Polynomial.evalHomog` together with its linearity API, proves coefficient uniqueness (`Polynomial.evalHomog_eq_zero_iff`), linear independence of the shifted basis `(x + y) ^ (d - r) * (x - y) ^ r` (`Polynomial.eq_zero_of_sum_add_sub_pow_eq_zero`), and Laurent coefficient extraction on `ℂ \ {0}` (`Polynomial.eq_zero_of_sum_zpow_eq_zero`).
2. **Homogeneous functional equation rigidity and sharpness**: proves under standard Lean axioms that for `1 ≤ d` and `‖μ‖ = 1`, any finite Laurent polynomial satisfying the homogeneous Rudin–Shapiro functional equation vanishes identically (`Polynomial.eq_zero_of_homogFunctionalEq`), while at `d = 0` a nonzero constant solution exists (`Polynomial.exists_nonzero_homogFunctionalEq_zero`).

**Main declarations**

- `Polynomial.evalHomog`, `Polynomial.evalHomog_def`, `Polynomial.evalHomog_zero`, `Polynomial.evalHomog_add`, `Polynomial.evalHomog_sub`, `Polynomial.evalHomog_smul`.
- `Polynomial.evalHomog_eq_zero_iff`, `Polynomial.eq_zero_of_sum_add_sub_pow_eq_zero`, `Polynomial.eq_zero_of_sum_zpow_eq_zero`.
- `Polynomial.eq_zero_of_homogFunctionalEq`, `Polynomial.exists_nonzero_homogFunctionalEq_zero`.

**Literature-linked results**

- *theorem, close match* — Algebraic rigidity of homogeneous binary forms under the Rudin-Shapiro Walsh substitution. (10 declarations; Brillhart 1973; Bombieri & Bourgain 2009; Brillhart & Morton 1996)

**Sources**: [Queffélec 2010](https://doi.org/10.1007/978-3-642-11212-6), *Substitution Dynamical Systems — Spectral Analysis*; [Prasolov 2004](https://doi.org/10.1007/978-3-642-03980-5), *Polynomials*; [Brillhart 1973](https://doi.org/10.1215/s0012-7094-73-04028-3), *On the Rudin-Shapiro polynomials*; [Bombieri & Bourgain 2009](https://doi.org/10.4171/jems/163), *On Kahane's ultraflat polynomials*; [Brillhart & Morton 1996](https://doi.org/10.1080/00029890.1996.12004830), *A Case Study in Mathematical Research: The Golay-Rudin-Shapiro Sequence*


### Dyadic Fourier Moment Recursion and Rodgers's Mixed-Moment Theorem

`PaperLib.Analysis.Polynomial.RudinShapiro.MixedMoments` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Polynomial/RudinShapiro/MixedMoments.lean) · 15 public theorems · 2 definitions · 499 lines

This module connects the Bombieri transfer operator on `Polynomial.TransferHilb a b` to the dyadic Fourier mixed moments of the normalized Rudin–Shapiro unit-circle functions and proves Rodgers's Mixed-Moment Theorem under standard Lean axioms:

1. **Dyadic Fourier mixed moments and Bombieri moment vectors**: defines `Polynomial.rsDyadicMoment` and assembles the frequency-indexed state vectors `Polynomial.rsMomentVec a b k` in `Polynomial.TransferHilb a b`, proving vanishing outside `Polynomial.rsFreqRange a b`, exact base-step values at `k = 0`, and the polynomial integral formula `Polynomial.evalBihomog_toBihomogCoeff_sliceOf_rsMomentVec`.
2. **Moment recursion and Rodgers's Mixed-Moment Theorem**: proves the linear iteration `Polynomial.rsMomentVec_succ` (`Φ_{k+1} = T_{a, b} Φ_k`) and `Polynomial.rsMomentVec_eq_pow` (`Φ_k = T_{a, b}^k Φ_0`), establishes off-diagonal and diagonal Hilbert-space convergence (`Polynomial.tendsto_rsMomentVec_of_ne`, `Polynomial.tendsto_rsMomentVec_diag`) via `LinearMap.tendsto_iterate_contraction_zero`, and deduces Rodgers's Mixed-Moment Theorem for both `Polynomial.rudinShapiroNormP` and `Polynomial.rudinShapiroNormQ` together with their `Real.circleAverage` forms.

**Main declarations**

- `Polynomial.rsDyadicMoment`, `Polynomial.rsDyadicMoment_def`, `Polynomial.rsDyadicMoment_eq_zero_of_not_mem_rsFreqRange`, `Polynomial.rsDyadicMoment_zero_zero`, `Polynomial.rsMomentVec`, `Polynomial.rsMomentVec_def`, `Polynomial.sliceOf_rsMomentVec`, `Polynomial.evalBihomog_toBihomogCoeff_sliceOf_rsMomentVec`.
- `Polynomial.rsMomentVec_succ`, `Polynomial.rsMomentVec_eq_pow`, `Polynomial.inner_rsInvTransferVec_rsMomentVec_zero`.
- `Polynomial.tendsto_rsMomentVec_of_ne`, `Polynomial.tendsto_rsMomentVec_diag`, `Polynomial.tendsto_circleAverage_rudinShapiroNormP_pow_mul_conj`, `Polynomial.tendsto_circleAverage_rudinShapiroNormQ_pow_mul_conj`, `Polynomial.tendsto_realCircleAverage_rudinShapiroP_pow_mul_conj`, `Polynomial.tendsto_realCircleAverage_rudinShapiroQ_pow_mul_conj`.

**Literature-linked results**

- *theorem, close match* — Dyadic Fourier moment recursions and mixed-moment convergence for normalized Rudin-Shapiro polynomials. (15 declarations; Bombieri & Bourgain 2009; Borwein & Mossinghoff 2000; Brillhart, Erdős & Morton 1983)

**Sources**: [Queffélec 2010](https://doi.org/10.1007/978-3-642-11212-6), *Substitution Dynamical Systems — Spectral Analysis*; [Zygmund 2003](https://doi.org/10.1017/cbo9781316036587), *Trigonometric Series*; [Bombieri & Bourgain 2009](https://doi.org/10.4171/jems/163), *On Kahane's ultraflat polynomials*; [Borwein & Mossinghoff 2000](https://doi.org/10.1090/s0025-5718-00-01221-7), *Rudin-Shapiro-like polynomials in L4*; [Brillhart, Erdős & Morton 1983](https://doi.org/10.2140/pjm.1983.107.39), *On sums of Rudin-Shapiro coefficients. II*


### Montgomery's Unit-Disk Equidistribution and Borel-Measurable Sharpness

`PaperLib.Analysis.Polynomial.RudinShapiro.MontgomeryDistribution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Polynomial/RudinShapiro/MontgomeryDistribution.lean) · 9 public theorems · 0 definitions · 570 lines

This module establishes Montgomery's Conjecture (proved by B. Rodgers) for the normalized Rudin–Shapiro circle functions $u_k(t) = P_k(e^{it}) / \sqrt{2^{k+1}}$ and $v_k(t) = Q_k(e^{it}) / \sqrt{2^{k+1}}$ together with the sharpness of the Jordan-measurability hypothesis against general Borel subsets of the open unit disk $D = \{z \in \mathbb{C} : |z| < 1\}$:

1. **Montgomery's Equidistribution Theorem**: for every Jordan-measurable subset $E \subseteq D$ ($m_2(\partial E) = 0$), approximates $\mathbf{1}_{\overline{E}}$ from above and $\mathbf{1}_{E^\circ}$ from below on $\overline{D}$ via infimal-distance functions, applies closed-unit-disk continuous equidistribution and the dominated convergence theorem to obtain $m(\{t \in [0, 2\pi) : u_k(t) \in E\}) \to 2 m_2(E)$ (and identically for $v_k$, in both `toReal` and `ENNReal` measure forms and on `AddCircle (2 * Real.pi)`).
2. **Sharpness against general Borel sets**: constructs a Borel subset $E \subseteq D$ of planar Lebesgue measure $m_2(E) = 0$ such that both $\{t \in [0, 2\pi) : u_k(t) \in E\}$ and $\{t \in [0, 2\pi) : v_k(t) \in E\}$ have full measure $2\pi$ for every $k \in \mathbb{N}$, so neither sequence of measures converges to $2 m_2(E) = 0$.

**Main declarations**

- `Polynomial.tendsto_volume_rudinShapiroNormP_mem`, `Polynomial.tendsto_volume_rudinShapiroNormQ_mem`, `Polynomial.tendsto_volume_rudinShapiroNormP_mem_ennreal`, `Polynomial.tendsto_volume_rudinShapiroNormQ_mem_ennreal`.
- `Polynomial.tendsto_volume_addCircle_rudinShapiroP_mem`, `Polynomial.tendsto_volume_addCircle_rudinShapiroQ_mem`, `Polynomial.tendsto_volume_addCircle_rudinShapiroP_mem_ennreal`, `Polynomial.tendsto_volume_addCircle_rudinShapiroQ_mem_ennreal`.
- `Polynomial.exists_measurableSet_subset_ball_not_tendsto_montgomery`.

**Literature-linked results**

- *theorem, close match* — Montgomery's uniform unit-disk value-distribution theorem for normalized Rudin-Shapiro polynomials. (9 declarations; Rudin 1959; Brillhart 1973; Borwein & Mossinghoff 2000)

**Sources**: [Queffélec 2010](https://doi.org/10.1007/978-3-642-11212-6), *Substitution Dynamical Systems — Spectral Analysis*; [Zygmund 2003](https://doi.org/10.1017/cbo9781316036587), *Trigonometric Series*; [Rudin 1959](https://doi.org/10.1090/s0002-9939-1959-0116184-5), *Some Theorems on Fourier Coefficients*; [Brillhart 1973](https://doi.org/10.1215/s0012-7094-73-04028-3), *On the Rudin-Shapiro polynomials*; [Borwein & Mossinghoff 2000](https://doi.org/10.1090/s0025-5718-00-01221-7), *Rudin-Shapiro-like polynomials in L4*


### Saffari's Uniform Squared-Modulus Distribution and Eventual Concentration

`PaperLib.Analysis.Polynomial.RudinShapiro.SaffariDistribution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Polynomial/RudinShapiro/SaffariDistribution.lean) · 12 public theorems · 1 definitions · 488 lines

This module proves the distribution-function form of Saffari's Conjecture (established by B. Rodgers) for the Rudin–Shapiro polynomials $P_k, Q_k$ and their normalized unit-circle functions $u_k(t) = P_k(e^{it}) / \sqrt{2^{k+1}}$ and $v_k(t) = Q_k(e^{it}) / \sqrt{2^{k+1}}$, together with the eventual measure concentration bound around $|P_k(e^{it})|^2 = 2^k$:

1. **Uniform squared-modulus distribution on $[0, 2\pi)$ and `AddCircle (2 * π)`**: approximates $\mathbf{1}_{[\alpha, \beta]}$ above and below by continuous piecewise-linear tent functions and applies closed-unit-disk continuous equidistribution together with `Polynomial.integral_closedBall_comp_norm_sq` to prove $m(\{t \in [0, 2\pi) : |u_k(t)|^2 \in [\alpha, \beta]\}) \to 2\pi(\beta - \alpha)$ for all $0 \le \alpha \le \beta \le 1$ (and identically for $v_k$, in both `toReal` and `ENNReal` measure forms and on `AddCircle (2 * Real.pi)`).
2. **Eventual concentration around $2^k$**: specializes uniform squared-modulus distribution to the symmetric band $[(1 - |\eta|)/2, (1 + |\eta|)/2]$ ($|\eta| \le 1$, $\eta \ne 0$) to prove that for every $\varepsilon > 0$, eventually $m(\{t \in [0, 2\pi) : ||P_k(e^{it})|^2 - 2^k| \le |\eta|\, 2^k\}) < 2\pi(1 + \varepsilon)|\eta|$ (and identically for $Q_k$ and on `AddCircle (2 * Real.pi)`).

**Main declarations**

- `Polynomial.tendsto_volume_rudinShapiroNormP_sq_mem_Icc`, `Polynomial.tendsto_volume_rudinShapiroNormQ_sq_mem_Icc`, `Polynomial.tendsto_volume_rudinShapiroNormP_sq_mem_Icc_ennreal`, `Polynomial.tendsto_volume_rudinShapiroNormQ_sq_mem_Icc_ennreal`.
- `Polynomial.tendsto_volume_addCircle_rudinShapiroP_sq_mem_Icc`, `Polynomial.tendsto_volume_addCircle_rudinShapiroQ_sq_mem_Icc`, `Polynomial.tendsto_volume_addCircle_rudinShapiroP_sq_mem_Icc_ennreal`, `Polynomial.tendsto_volume_addCircle_rudinShapiroQ_sq_mem_Icc_ennreal`.
- `Polynomial.eventually_volume_norm_eval_rudinShapiroP_sq_sub_le`, `Polynomial.eventually_volume_norm_eval_rudinShapiroQ_sq_sub_le`, `Polynomial.eventually_volume_addCircle_norm_rudinShapiroP_sq_sub_le`, `Polynomial.eventually_volume_addCircle_norm_rudinShapiroQ_sq_sub_le`.

**Literature-linked results**

- *theorem, close match* — Saffari's uniform squared-modulus distribution on [0, 2] for normalized Rudin-Shapiro polynomials. (12 declarations; Rudin 1959; Borwein & Mossinghoff 2000; Brillhart 1973)

**Sources**: [Queffélec 2010](https://doi.org/10.1007/978-3-642-11212-6), *Substitution Dynamical Systems — Spectral Analysis*; [Borwein & Erdélyi 1995](https://doi.org/10.1007/978-1-4612-0793-1), *Polynomials and Polynomial Inequalities*; [Rudin 1959](https://doi.org/10.1090/s0002-9939-1959-0116184-5), *Some Theorems on Fourier Coefficients*; [Borwein & Mossinghoff 2000](https://doi.org/10.1090/s0025-5718-00-01221-7), *Rudin-Shapiro-like polynomials in L4*; [Brillhart 1973](https://doi.org/10.1215/s0012-7094-73-04028-3), *On the Rudin-Shapiro polynomials*


### Bombieri Transfer Operator, Contraction Identity, and Unimodular Eigenvectors

`PaperLib.Analysis.Polynomial.RudinShapiro.TransferOperator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Polynomial/RudinShapiro/TransferOperator.lean) · 32 public theorems · 6 definitions · 534 lines

This module constructs the Rudin–Shapiro Bombieri transfer operator on the frequency-indexed Hilbert space `Polynomial.TransferHilb a b` and classifies all of its unimodular eigenvectors under standard Lean axioms:

1. **Monomial weight projections and frequency slices**: defines the monomial weight `Polynomial.rsWeight a b (i, j) = (a - i) - (b - j)` in `Polynomial.rsFreqRange a b`, the orthogonal weight projections `Polynomial.projWeight a b r`, and the slice operators `Polynomial.sliceOf` and `Polynomial.ofSlices`, establishing orthogonal resolution of the identity, Pythagorean norm decomposition, and the twisted Walsh substitution formula (`Polynomial.evalBihomog_toBihomogCoeff_projWeight_twisted`).
2. **Transfer operator, contraction identity, and unimodular eigenvector rigidity**: defines `Polynomial.rsTransferOp a b`, proves the odd-parity squared-norm defect identity `Polynomial.norm_rsTransferOp_sq_add_odd_sq` and contractivity `Polynomial.norm_rsTransferOp_le`, bridges unimodular eigenvectors to the bihomogeneous Rudin–Shapiro functional equation (`Polynomial.rsTransferOp_eq_smul_iff_functionalEq`), constructs the fixed invariant vector `Polynomial.rsInvTransferVec a`, and proves off-diagonal and diagonal unimodular eigenvector rigidity (`Polynomial.rsTransferOp_eq_zero_of_eigen_ne`, `Polynomial.rsTransferOp_eigen_diag`).

**Main declarations**

- `Polynomial.rsWeight`, `Polynomial.rsWeight_def`, `Polynomial.rsWeight_mem_rsFreqRange`, `Polynomial.projWeight`, `Polynomial.projWeight_ofLp`, `Polynomial.sum_projWeight`, `Polynomial.norm_sq_sum_projWeight`, `Polynomial.sum_norm_sq_projWeight`, `Polynomial.evalBihomog_toBihomogCoeff_projWeight_twisted`.
- `Polynomial.sliceOf`, `Polynomial.sliceOf_def`, `Polynomial.sliceOf_ofLp`, `Polynomial.sliceOf_of_not_mem`, `Polynomial.transferHilb_ext_sliceOf`, `Polynomial.norm_sq_transferHilb_eq_sum_sliceOf`, `Polynomial.inner_transferHilb_eq_sum_sliceOf`, `Polynomial.ofSlices`, `Polynomial.ofSlices_def`, `Polynomial.ofSlices_ofLp`, `Polynomial.sliceOf_ofSlices`.
- `Polynomial.rsTransferOp`, `Polynomial.sliceOf_rsTransferOp`, `Polynomial.norm_rsTransferOp_sq_add_odd_sq`, `Polynomial.norm_rsTransferOp_le`, `Polynomial.projWeight_sliceOf_eq_zero_of_norm_rsTransferOp_eq`, `Polynomial.rsTransferOp_eq_smul_iff_functionalEq`.
- `Polynomial.rsInvTransferVec`, `Polynomial.rsInvTransferVec_def`, `Polynomial.sliceOf_rsInvTransferVec`, `Polynomial.toBihomogCoeff_sliceOf_rsInvTransferVec_zero`, `Polynomial.norm_sq_rsInvTransferVec`, `Polynomial.inner_self_rsInvTransferVec`, `Polynomial.rsTransferOp_rsInvTransferVec`, `Polynomial.rsTransferOp_eq_zero_of_eigen_ne`, `Polynomial.rsTransferOp_eigen_diag`.

**Literature-linked results**

- *theorem, close match* — Bombieri transfer operators, contraction identities, and unimodular fixed-point eigenvectors for Rudin-Shapiro moments. (32 declarations; Bombieri & Bourgain 2009; Brillhart 1973; Brillhart, Erdős & Morton 1983)

**Sources**: [Queffélec 2010](https://doi.org/10.1007/978-3-642-11212-6), *Substitution Dynamical Systems — Spectral Analysis*; [Borwein & Erdélyi 1995](https://doi.org/10.1007/978-1-4612-0793-1), *Polynomials and Polynomial Inequalities*; [Bombieri & Bourgain 2009](https://doi.org/10.4171/jems/163), *On Kahane's ultraflat polynomials*; [Brillhart 1973](https://doi.org/10.1215/s0012-7094-73-04028-3), *On the Rudin-Shapiro polynomials*; [Brillhart, Erdős & Morton 1983](https://doi.org/10.2140/pjm.1983.107.39), *On sums of Rudin-Shapiro coefficients. II*


### Schur–Cohn Disk Root Counting and Rational Certificate

`PaperLib.Analysis.Polynomial.SchurCohn` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Polynomial/SchurCohn.lean) · 35 public theorems · 4 definitions · 762 lines

This module develops the Schur–Cohn algorithm for counting roots of complex and rational polynomials inside open disks $\{z \in \mathbb{C} : \|z\| < r\}$:

1. **Degree-`d` conjugate-reciprocal reversal and root-count duality**: reusing `Polynomial.conjReverse` (`PaperLib.Analysis.Polynomial.BernsteinLax`) and `Polynomial.natDegree_conjReverse_le` (`PaperLib.Analysis.Polynomial.CohnDerivative`), we establish unit-circle modulus preservation `Polynomial.norm_eval_conjReverse_eq_on_sphere`, identification with `(p.map (starRingEnd ℂ)).reflect d` (`Polynomial.conjReverse_eq_reflect_map_conj`), and the open-unit-disk root-count duality `Polynomial.card_roots_lt_one_conjReverse_add_card_roots_lt_one` for circle-zero-free polynomials.
2. **Schur–Cohn contraction and expansion steps**: for `p : ℂ[X]` with `p.natDegree ≤ d` and `Polynomial.schurCohnTransform d p = C (starRingEnd ℂ (p.coeff 0)) * p - C (p.coeff d) * p.conjReverse d`:
- *Contraction* (`‖p.coeff d‖ < ‖p.coeff 0‖`): degree drops to at most `d - 1` (`Polynomial.natDegree_schurCohnTransform_le`), `schurCohnTransform d p ≠ 0`, unit-circle zero-freeness transfers from `schurCohnTransform d p` to `p`, and `TauCeti.rouche` with `Polynomial.finsum_analyticOrderNatAt_eval_ball` equates the open-unit-disk root counts (`Polynomial.card_roots_lt_one_eq_schurCohnTransform`).
- *Expansion* (`‖p.coeff 0‖ < ‖p.coeff d‖`): applying contraction to `p.conjReverse d` yields degree drop, circle zero-freeness transfer, and the complementary root-count formula `Polynomial.card_roots_lt_one_eq_sub_schurCohnTransform_conjReverse`.
3. **Computable rational Schur–Cohn certifier and witnesses**: we define the computable coefficient-list certifier `Polynomial.schurCohnListCount`, the rational-polynomial wrappers `Polynomial.schurCohnUnitCount` and `Polynomial.schurCohnRootCount`, the soundness theorem `Polynomial.schurCohnRootCount_eq_some` (with closed-disk zero-freeness and open-disk root existence corollaries), and concrete degree-2 and degree-4 rational witnesses proved without `native_decide`.

**Main declarations**

- `Polynomial.eval_conjReverse_of_natDegree_le_of_norm_eq_one`, `Polynomial.norm_eval_conjReverse_of_natDegree_le_of_norm_eq_one`, `Polynomial.norm_eval_conjReverse_eq_on_sphere`, `Polynomial.conjReverse_eq_reflect_map_conj`, `Polynomial.card_roots_lt_one_conjReverse_add_card_roots_lt_one`.
- `Polynomial.schurCohnTransform`, `Polynomial.schurCohnTransform_def`, `Polynomial.natDegree_schurCohnTransform_le`, `Polynomial.schurCohnTransform_ne_zero_of_norm_lt`, `Polynomial.eval_ne_zero_sphere_of_schurCohnTransform`, `Polynomial.card_roots_lt_one_eq_schurCohnTransform`, `Polynomial.natDegree_schurCohnTransform_conjReverse_le`, `Polynomial.eval_ne_zero_sphere_of_schurCohnTransform_conjReverse`, `Polynomial.card_roots_lt_one_eq_sub_schurCohnTransform_conjReverse`.
- `Polynomial.schurCohnListCount`, `Polynomial.schurCohnUnitCount`, `Polynomial.schurCohnRootCount`, `Polynomial.schurCohnUnitCount_eq_schurCohnListCount`, `Polynomial.schurCohnRootCount_eq_schurCohnListCount`, `Polynomial.schurCohnUnitCount_eq_some`, `Polynomial.schurCohnRootCount_eq_some`, `Polynomial.aeval_ne_zero_of_schurCohnRootCount_eq_some_zero`, `Polynomial.exists_norm_lt_aeval_eq_zero_of_schurCohnRootCount_eq_some`.
- Degree-2 and degree-4 witnesses: `Polynomial.schurCohnRootCount_quadratic_zero`, `Polynomial.schurCohnRootCount_quadratic_one`, `Polynomial.schurCohnRootCount_quadratic_two`, `Polynomial.schurCohnRootCount_quadratic_none`, `Polynomial.schurCohnRootCount_quartic_two`, `Polynomial.schurCohnRootCount_quartic_half_zero`, `Polynomial.schurCohnRootCount_quartic_three_four`.

**Literature-linked results**

- *theorem, exact match* — Schur-Cohn transforms, Rouché open-disk root-counting steps, and rational unit-disk root certifiers. (35 declarations; Cohn 1922; Anderson & Jury 1973; Vieira & Kailath 1977)

**Sources**: [Marden 1949](https://doi.org/10.1090/surv/003), *Geometry of Polynomials*; [Rahman & Schmeisser 2002](https://doi.org/10.1093/oso/9780198534938.001.0001), *Analytic Theory of Polynomials*; [Cohn 1922](https://doi.org/10.1007/bf01215894), *Über die Anzahl der Wurzeln einer algebraischen Gleichung in einem Kreise*; [Anderson & Jury 1973](https://doi.org/10.1109/tac.1973.1100253), *A simplified Schur-Cohn test*; [Vieira & Kailath 1977](https://doi.org/10.1109/tcs.1977.1084319), *On another approach to the Schur-Cohn criterion*


### The Schur–Cohn Hermitian Matrix Criterion and Companion Stein Identity

`PaperLib.Analysis.Polynomial.SchurCohnMatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Polynomial/SchurCohnMatrix.lean) · 39 public theorems · 15 definitions · 903 lines

This module develops the real Schur–Cohn matrix `Polynomial.schurCohnMatrix n a` for `Polynomial.schurCohnRecipPoly n a`, its multivariate lift `MvPolynomial.schurCohnPolyMatrix`, its Bezoutian and Stein–Lyapunov identities, the positive-definiteness stability equivalence, and topological and margin consequences.

**Main declarations**

- Core objects: `Polynomial.schurCohnMatrix`, `Polynomial.schurCohnRecipPoly`, `Polynomial.schurCohnCompanion`, and `MvPolynomial.schurCohnPolyMatrix`.
- Identities & criterion: symmetry, persymmetry, Bezoutian and Stein identities, `Matrix.posDef_schurCohnMatrix_iff_hasRootsInUnitDisk`, margin openness/closedness, witnesses.

**Literature-linked results**

- *theorem, exact match* — Real Schur-Cohn Bezoutian/Toeplitz matrix factorizations and companion-matrix Stein Lyapunov identities. (39 declarations; Vieira & Kailath 1977; Anderson & Jury 1973; Cohn 1922)

**Sources**: [Basu, Pollack & Roy 2003](https://doi.org/10.1007/978-3-662-05355-3), *Algorithms in Real Algebraic Geometry*; [Rahman & Schmeisser 2002](https://doi.org/10.1093/oso/9780198534938.001.0001), *Analytic Theory of Polynomials*; [Vieira & Kailath 1977](https://doi.org/10.1109/tcs.1977.1084319), *On another approach to the Schur-Cohn criterion*; [Anderson & Jury 1973](https://doi.org/10.1109/tac.1973.1100253), *A simplified Schur-Cohn test*; [Cohn 1922](https://doi.org/10.1007/bf01215894), *Über die Anzahl der Wurzeln einer algebraischen Gleichung in einem Kreise*


### Self-Inversive Polynomials, Schinzel–Lakatos Dominance, and Trigonometric Variation Criteria

`PaperLib.Analysis.Polynomial.SelfInversive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Polynomial/SelfInversive.lean) · 49 public theorems · 4 definitions · 1,240 lines

This module develops unit-circle root location and simplicity criteria for self-inversive complex polynomials and symmetric real polynomials:

1. **Self-inversive polynomials (`Polynomial.IsSelfInversive`)**: $p^{*, \deg p} = \omega p$ ($\|\omega\| = 1$), coefficient symmetry, real self-reciprocal embedding, peripheral norm equality, conjugate-inverse root symmetry $z \mapsto (\overline{z})^{-1}$, and product closure.
2. **Schinzel's (2005) dominance theorem**: `Polynomial.schinzelSum`, `Polynomial.schinzelInf`, compact attainment, and an algebraic Blaschke proof of unit-circle root location ($\le \|a_k\|$) and separability / root simplicity ($< \|a_k\|$).
3. **Lakatos's (2002) theorem**: real self-reciprocal specialization at $c = d = 1$.
4. **Trigonometric total-variation criteria**: U-shaped total-variation identity, simple unit-circle roots away from $1$ under variation $< 2 a_0$, and nonreal unit-circle roots for $q(X^2)$.
5. **Sharpness witnesses**: $X^2 + (1 + \mathrm{i}/2) X + 1 \in \mathbb{C}[X]$ and $(X + 1)^2 \in \mathbb{R}[X]$.

**Main declarations**

- `Polynomial.IsSelfInversive`, `Polynomial.isSelfInversive_iff_coeff`, `Polynomial.IsSelfReciprocal.isSelfInversive_map_real`, `Polynomial.IsSelfInversive.isRoot_inv_conj`, `Polynomial.IsSelfInversive.mul`.
- `Polynomial.schinzelSum`, `Polynomial.schinzelInf`, `Polynomial.exists_schinzelSum_eq_schinzelInf`, `Polynomial.IsSelfInversive.norm_eq_one_of_schinzelSum_le`, `Polynomial.IsSelfInversive.norm_eq_one_of_schinzelInf_le`, `Polynomial.IsSelfInversive.separable_of_schinzelSum_lt`, `Polynomial.IsSelfInversive.norm_eq_one_and_rootMultiplicity_eq_one_of_schinzelSum_lt`, `Polynomial.IsSelfInversive.separable_of_schinzelInf_lt`, `Polynomial.IsSelfInversive.norm_eq_one_and_rootMultiplicity_eq_one_of_schinzelInf_lt`.
- `Polynomial.IsSelfReciprocal.norm_eq_one_of_lakatos`, `Polynomial.IsSelfReciprocal.separable_of_lakatos_lt`, `Polynomial.IsSelfReciprocal.norm_eq_one_and_rootMultiplicity_eq_one_of_lakatos_lt`.
- `Polynomial.sum_Icc_abs_sub_eq_two_mul_sub_of_antitone_half`, `Polynomial.sum_Icc_abs_sub_lt_two_mul_of_antitone_half`, `Polynomial.trig_variation_unit_circle_roots_simple`, `Polynomial.trig_variation_even_poly_roots_nonreal_unit_circle_simple`.
- `Polynomial.complexReciprocalCounterexample`, `Polynomial.not_isSelfInversive_complexReciprocalCounterexample`, `Polynomial.norm_ne_one_of_isRoot_complexReciprocalCounterexample`, `Polynomial.lakatos_sum_X_add_one_sq_eq`, `Polynomial.rootMultiplicity_neg_one_X_add_one_sq`.

**Literature-linked results**

- *theorem, exact match* — Self-inversive polynomials, Schinzel-Lakatos coefficient dominance, and trigonometric sign-variation unit-circle root criteria. (49 declarations; Schinzel 2005; Cohn 1922; Białas & Garloff 1985)

**Sources**: [Rahman & Schmeisser 2002](https://doi.org/10.1093/oso/9780198534938.001.0001), *Analytic Theory of Polynomials*; [Sheil-Small 2002](https://doi.org/10.1017/cbo9780511543074), *Complex Polynomials*; [Schinzel 2005](https://doi.org/10.1007/s11139-005-0821-9), *Self-Inversive Polynomials with All Zeros on the Unit Circle*; [Cohn 1922](https://doi.org/10.1007/bf01215894), *Über die Anzahl der Wurzeln einer algebraischen Gleichung in einem Kreise*; [Białas & Garloff 1985](https://doi.org/10.1016/0016-0032(85)90057-2), *Convex combinations of stable polynomials*


### Shifted-Circle Polynomial Supremum Norms, Quotient Bounds, and Multiplicity Estimates

`PaperLib.Analysis.Polynomial.ShiftedCircle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Polynomial/ShiftedCircle.lean) · 40 public theorems · 1 definitions · 768 lines

Flags: 1 formalization caveat

This module develops reusable complex and polynomial analysis on shifted circles $\partial B(z_0; r) = \mathrm{Metric.sphere}\, z_0\, r \subset \mathbb{C}$, with particular attention to the internally tangent circle $\partial B(p; 1 - p)$ ($0 < p < 1$) passing through $1$:

1. The shifted-circle supremum norm `Polynomial.shiftedCircleSupNorm`, its affine composition bridge `(p.comp (C z₀ + C (r : ℂ) * X)).circleSupNorm = p.shiftedCircleSupNorm z₀ r` for $r \ge 0$, compact attainment, seminorm and submultiplicativity laws, and closed-disk maximum modulus principle.
2. Telescoping identities, degree-drop vanishing, binomial coefficient bounds, the Borwein--Erdélyi--Kós $\ell^1$ inequality $\|g\|_1 \le (n + 1)(e n / k)^k M$, and the iterated degree-power $\ell^1$ inequality $\|g\|_1 \le n^{k + 1} M$ for $(X - 1)^k$ quotients.
3. Exact differentiation and angular derivative bounds for $t \mapsto \mathrm{Re}\,f(z_0 + q e^{i t})$ along shifted circles.
4. The concave quadratic cosine bound $|\cos x| \le 1 - (2x / \pi)^2$ on $[-\pi / 2, \pi / 2]$ (`Real.abs_cos_le_one_sub_sq_div_pi_sq`).

**Main declarations**

- `Polynomial.shiftedCircleSupNorm`, `Polynomial.shiftedCircleSupNorm_def`, `Polynomial.circleSupNorm_comp_C_add_C_mul_X`, `Polynomial.shiftedCircleSupNorm_eq_sSup_exp`, `Polynomial.exists_mem_sphere_norm_eval_eq_shiftedCircleSupNorm`, `Polynomial.norm_eval_le_shiftedCircleSupNorm`, `Polynomial.shiftedCircleSupNorm_le_iff`, `Polynomial.shiftedCircleSupNorm_le_of_forall_le`, `Polynomial.shiftedCircleSupNorm_zero`, `Polynomial.shiftedCircleSupNorm_neg`, `Polynomial.shiftedCircleSupNorm_C`, `Polynomial.shiftedCircleSupNorm_zero_one`, `Polynomial.shiftedCircleSupNorm_nonneg`, `Polynomial.sSup_norm_eval_closedBall_eq_shiftedCircleSupNorm`.
- `Polynomial.coeff_eq_neg_sum_range_of_eq_X_sub_one_mul`, `Polynomial.coeff_eq_sum_Ico_of_eq_X_sub_one_mul`, `Polynomial.norm_coeff_le_mul_min_of_eq_X_sub_one_mul`, `Polynomial.l1Norm_le_half_mul_of_eq_X_sub_one_mul`, `Polynomial.l1Norm_le_sq_mul_of_eq_X_sub_one_mul`, `Polynomial.norm_coeff_le_choose_mul_of_eq_X_sub_one_pow_mul`, `Polynomial.l1Norm_le_choose_mul_of_eq_X_sub_one_pow_mul`, `Polynomial.l1Norm_le_borwein_erdelyi_of_eq_X_sub_one_pow_mul`, `Polynomial.l1Norm_le_borwein_erdelyi_of_norm_coeff_le_one`, `Polynomial.l1Norm_le_pow_succ_mul_of_eq_X_sub_one_pow_mul`.
- `Polynomial.hasDerivAt_re_eval_add_mul_exp`, `Polynomial.abs_deriv_re_eval_add_mul_exp_le`, `Polynomial.abs_deriv_re_eval_add_mul_exp_le_sum_support`, `Polynomial.abs_deriv_re_eval_add_mul_exp_le_mul_l1Norm`.
- `Real.abs_cos_le_one_sub_sq_div_pi_sq`.

**Literature-linked results**

- *theorem, close match* — Shifted-circle polynomial supremum norms, single-root quotient bounds, and root-multiplicity estimates. (40 declarations; Borwein, Erdélyi, Ferguson & Lockhart 2008; Mahler 1962)

**Sources**: [Borwein & Erdélyi 1995](https://doi.org/10.1007/978-1-4612-0793-1), *Polynomials and Polynomial Inequalities*; [Rahman & Schmeisser 2002](https://doi.org/10.1093/oso/9780198534938.001.0001), *Analytic Theory of Polynomials*; [Borwein, Erdélyi, Ferguson & Lockhart 2008](https://doi.org/10.4007/annals.2008.167.1109), *On the zeros of cosine polynomials: solution to a problem of Littlewood*; [Mahler 1962](https://doi.org/10.1112/jlms/s1-37.1.341), *On Some Inequalities for Polynomials in Several Variables*


### Single-Sign-Change Real Polynomials and Taylor-Shifted Root Isolation

`PaperLib.Analysis.Polynomial.SignChange` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Polynomial/SignChange.lean) · 33 public theorems · 5 definitions · 631 lines

Formalizes Cauchy's single-sign-change positive-root uniqueness, strict monotonicity of the normalized evaluation `x ↦ p.eval x / x ^ k` on `(0, ∞)`, sign partitioning around the unique positive root, separator-based root ordering on `(0, ∞)` and `(1, ∞)`, and a computable integer coefficient-list Taylor shift (`X ↦ X + 1`) with boolean sign-change and positivity certificates, accompanied by `[Nontrivial]` positive and negative witnesses on `ℝ[X]`.

**Main declarations**

- `Polynomial.HasSingleSignChange`, `Polynomial.hasSingleSignChange_def`, `Polynomial.hasSingleSignChange_iff`
- `Polynomial.HasSingleSignChange.strictMonoOn_eval_div_pow`, `Polynomial.HasSingleSignChange.existsUnique_pos_root`, `Polynomial.HasSingleSignChange.eval_neg_of_lt_root`, `Polynomial.HasSingleSignChange.eval_pos_of_root_lt`, `Polynomial.HasSingleSignChange.eval_le_zero_iff_le_root`, `Polynomial.HasSingleSignChange.eval_neg_iff_lt_root`, `Polynomial.HasSingleSignChange.eval_nonneg_iff_root_le`, `Polynomial.HasSingleSignChange.eval_pos_iff_root_lt`, `Polynomial.HasSingleSignChange.eval_neg_of_eval_le_zero_of_separator`
- `Polynomial.HasSingleSignChange.existsUnique_root_gt_one`, `Polynomial.eval_neg_of_eval_le_zero_gt_one_of_separator`, `Polynomial.eval_pos_of_gt_one_of_nonneg_shift`
- `Polynomial.shiftOneStep`, `Polynomial.shiftOneCoeffList`, `Polynomial.ofCoeffList_shiftOneCoeffList`, `Polynomial.map_intCast_ofCoeffList_comp_X_add_one`, `Polynomial.isSingleSignChangeList`, `Polynomial.isPosCoeffList`, `Polynomial.isSingleSignChangeList_eq_true_iff`, `Polynomial.isPosCoeffList_eq_true_iff`, `Polynomial.hasSingleSignChange_comp_X_add_one_of_isSingleSignChangeList`, `Polynomial.eval_pos_of_gt_one_of_isPosCoeffList`, `Polynomial.eval_ofCoeffList_eq_foldr`
- `Polynomial.hasSingleSignChange_X_sq_sub_one`, `Polynomial.not_hasSingleSignChange_X_sq_sub_three_X_add_two`

**Literature-linked results**

- *theorem, exact match* — Cauchy's single-sign-change positive-root uniqueness, strict sign transitions, and Taylor-shifted root isolation. (33 declarations; Curtiss 1918; Kioustelidis 1986)

**Sources**: [Basu, Pollack & Roy 2003](https://doi.org/10.1007/978-3-662-05355-3), *Algorithms in Real Algebraic Geometry*; [Prasolov 2004](https://doi.org/10.1007/978-3-642-03980-5), *Polynomials*; [Curtiss 1918](https://doi.org/10.2307/1967494), *Recent extensions of Descartes' rule of signs*; [Kioustelidis 1986](https://doi.org/10.1016/0377-0427(86)90096-8), *Bounds for positive roots of polynomials*


### Sikkema's Sharp Constant for Bernstein Polynomial Approximation

`PaperLib.Analysis.Polynomial.Sikkema` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Polynomial/Sikkema.lean) · 8 public theorems · 6 definitions · 1,141 lines

This module completes Sikkema's sharp first-modulus theorem for the algebraic Bernstein polynomial operator on $[0, 1]$ (`Polynomial.sikkemaConst`), combining the foundational modulus, fourth central moment, Hoeffding tail, and De Casteljau results in `PaperLib.Analysis.Polynomial.SikkemaCore` with Robbins–Stirling plus Kullback–Leibler geometric tail majorants for $n \ge 36$, and establishing exact optimality across all $n \ge 1$ via continuous piecewise-linear witness functions near Sikkema's degree-$6$ extremal node $x_0 = (5 - \sqrt{6}) / 6$:

- **Robbins–Stirling and Kullback–Leibler tail majorant ($n \ge 36$)**: Robbins' factorial upper bound $n! \le \sqrt{2\pi n}\,(n / e)^n \exp\bigl(\frac{1}{12 n}\bigr)$, quadratic Kullback–Leibler bound via the mean value theorem, geometric binomial tail majorization, and uniform $10$-subinterval certification on $[21 / 100, 1 / 2]$.
- **Sikkema's universal inequality**: `Polynomial.bernsteinStepSum_le_sikkemaConst`, `Polynomial.abs_eval_bernsteinOperator_sub_le_sikkema_of_le`, and `Polynomial.abs_eval_bernsteinOperator_sub_le_sikkema`.
- **Exact optimality and sharpness witnesses**: `Polynomial.sikkema_sharp_lower`, `Polynomial.iSup_bernsteinStepSum_eq_sikkemaConst`, and `Polynomial.not_forall_abs_eval_bernsteinOperator_sub_le_of_lt_sikkema`.

**Main declarations**

- `Polynomial.bernsteinStepSum_le_sikkemaConst`: $S_n(x) \le \kappa_{\mathrm{Sik}}$ for all $n \ge 1$ and $x \in [0, 1]$.
- `Polynomial.abs_eval_bernsteinOperator_sub_le_sikkema_of_le`, `Polynomial.abs_eval_bernsteinOperator_sub_le_sikkema`: Sikkema's sharp error bound $|B_n(f)(x) - f(x)| \le \kappa_{\mathrm{Sik}}\,\omega(f, 1 / \sqrt{n})$.
- `Polynomial.sikkema_sharp_lower`, `Polynomial.iSup_bernsteinStepSum_eq_sikkemaConst`, `Polynomial.not_forall_abs_eval_bernsteinOperator_sub_le_of_lt_sikkema`: exact optimality on continuous functions and exact supremum evaluation.

**Literature-linked results**

- *theorem, exact match* — Sikkema's sharp first-modulus-of-continuity constant (4306 + 837*sqrt(6)) / 5832 for Bernstein operators on [0, 1]. (8 declarations; Sikkema 1961; Li 2000; Bajšanski & Bojanić 1964)

**Sources**: [Bustamante 2017](https://doi.org/10.1007/978-3-319-55402-0), *Bernstein Operators and Their Properties*; [DeVore & Lorentz 1993](https://doi.org/10.1007/978-3-662-02888-9), *Constructive Approximation*; [Sikkema 1961](https://doi.org/10.1007/bf01386008), *Der Wert einiger Konstanten in der Theorie der Approximation mit Bernstein-Polynomen*; [Li 2000](https://doi.org/10.1006/jath.1999.3374), *Bernstein Polynomials and Modulus of Continuity*; [Bajšanski & Bojanić 1964](https://doi.org/10.1090/s0002-9904-1964-11156-3), *A note on approximation by Bernstein polynomials*


### Sikkema's Bernstein Step-Moment Core: Fourth Moment, Hoeffding Tails, and Small Degrees

`PaperLib.Analysis.Polynomial.SikkemaCore` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Polynomial/SikkemaCore.lean) · 26 public theorems · 11 definitions · 1,400 lines

Flags: 3 formalization caveats

This module develops the algebraic and small-degree core of Sikkema's sharp first-modulus bound for the Bernstein polynomial operator on $[0, 1]$ (`Polynomial.sikkemaConst`):

- **Modulus of continuity and Bernstein step-moment functional**: `Polynomial.modulusOnIcc`, `Polynomial.sikkemaConst`, `Polynomial.bernsteinStepSum`, reflection symmetry $S_n(1 - x) = S_n(x)$, and modulus-majorization $|B_n(f)(x) - f(x)| \le S_n(x)\,\omega(f, 1 / \sqrt{n})$.
- **Exact fourth central moment and Hoeffding tail majorant**: exact polynomial identity $\sum_{k=0}^n (n X - k)^4 b_{n, k}(X) = n X(1 - X)\bigl(3(n - 2)X(1 - X) + 1\bigr)$, variance-regime bound $S_n(x) \le \kappa_{\mathrm{Sik}}$ whenever $x(1 - x) \le 1 / 6$, and sub-Gaussian tail bound $\sum_{m \ge 2} T_{n, m}(x) \le 1 / 1000$.
- **De Casteljau certificates and exact degree-$6$ analysis**: division-free integer De Casteljau subdivision certificates proving $S_n(x) \le \kappa_{\mathrm{Sik}}$ on $[21 / 100, 1 / 2]$ for $1 \le n \le 35$ ($n \ne 6$), together with the exact piecewise-polynomial analysis of $S_6(x)$ attaining $\kappa_{\mathrm{Sik}}$ at $x_0 = (5 - \sqrt{6}) / 6$.

**Main declarations**

- `Polynomial.modulusOnIcc`, `Polynomial.modulusOnIcc_def`, `Polynomial.modulusOnIcc_nonneg`, `Polynomial.abs_sub_le_modulusOnIcc`, `Polynomial.modulusOnIcc_mono`: modulus of continuity on $[0, 1]$.
- `Polynomial.sikkemaConst`, `Polynomial.sikkemaConst_def`, `Polynomial.one_lt_sikkemaConst`, `Polynomial.sikkemaConst_lt_five_fourths`, `Polynomial.bernsteinStepSum`, `Polynomial.bernsteinStepSum_def`, `Polynomial.bernsteinStepSum_one_sub`: Sikkema's constant and the Bernstein step-moment functional.
- `Polynomial.bernsteinPolynomial_fourth_central_moment`, `Polynomial.bernsteinStepSum_le_one_add_sum_tail`, `Polynomial.bernsteinStepSum_le_sikkemaConst_of_mul_le_one_sixth`, `Polynomial.sum_Ico_two_bernsteinTailSum_le`: fourth central moment, layer-cake upper bound, variance-regime bound, and Hoeffding tail sum bound.
- `Polynomial.sikkema_poly_six_eval_extremizer`, `Polynomial.bernsteinStepSum_six_le_sikkemaConst`, `Polynomial.bernsteinStepSum_le_sikkemaConst_of_le_35`: exact degree-$6$ extremizer and universal bound for $1 \le n \le 35$ on $[21 / 100, 1 / 2]$.

**Literature-linked results**

- *theorem, close match* — Fourth central Bernstein moments, Hoeffding tail estimates, and degree-6 extremal attainment for Sikkema's constant. (26 declarations; Sikkema 1961; Li 2000)

**Sources**: [Bustamante 2017](https://doi.org/10.1007/978-3-319-55402-0), *Bernstein Operators and Their Properties*; [Gal 2008](https://doi.org/10.1007/978-0-8176-4703-2), *Shape-Preserving Approximation by Real and Complex Polynomials*; [Sikkema 1961](https://doi.org/10.1007/bf01386008), *Der Wert einiger Konstanten in der Theorie der Approximation mit Bernstein-Polynomen*; [Li 2000](https://doi.org/10.1006/jath.1999.3374), *Bernstein Polynomials and Modulus of Continuity*


### Upper-Half-Plane Stable Polynomials, Closure Laws, and Laguerre Polar Derivatives

`PaperLib.Analysis.Polynomial.Stable.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Polynomial/Stable/Basic.lean) · 68 public theorems · 5 definitions · 818 lines

This module develops the foundational complex-analytic and algebraic theory of univariate and multivariate upper-half-plane stable polynomials over `ℂ` — polynomials omitting zeros on the open upper half-plane `ℋ = {z : ℂ | 0 < z.im}` (and its Cartesian powers `ℋ^σ`) — together with the real-rootedness and splitting characterizations of real polynomials with stable complexification, Gauss–Lucas stability preservation under differentiation, and general-order Laguerre polar derivative stability preservation proved via Möbius disk inversion under standard Lean axioms.

**Main declarations**

- `PaperLib.Polynomial.IsUpperHalfPlaneStable`, `PaperLib.Polynomial.IsUpperHalfPlaneStableOrZero`: univariate upper-half-plane stability (`∀ z : ℂ, 0 < z.im → p.eval z ≠ 0`) and its zero-adjoining companion, with root-location characterizations (`PaperLib.Polynomial.isUpperHalfPlaneStable_iff_ne_zero_and_im_le_zero`), multiplicative closure, and the real-rootedness / `Polynomial.Splits` equivalences for real polynomials (`PaperLib.Polynomial.isUpperHalfPlaneStable_map_complex_iff_im_eq_zero`, `PaperLib.Polynomial.isUpperHalfPlaneStable_map_complex_iff_splits`).
- `PaperLib.MvPolynomial.IsUpperHalfPlaneStable`, `PaperLib.MvPolynomial.IsUpperHalfPlaneStableOrZero`: multivariate upper-half-plane stability over arbitrary index types `σ`, with variable-renaming transfer (`PaperLib.MvPolynomial.IsUpperHalfPlaneStable.rename`), diagonal specialization (`PaperLib.MvPolynomial.IsUpperHalfPlaneStable.aeval_const_X`), coordinate slices in `Fin 2` (`PaperLib.MvPolynomial.IsUpperHalfPlaneStable.aeval_fin_two_left`, `PaperLib.MvPolynomial.IsUpperHalfPlaneStable.aeval_fin_two_right`), and bivariate additive lifts (`PaperLib.Polynomial.IsUpperHalfPlaneStable.aeval_add_fin_two`).
- `PaperLib.Polynomial.IsUpperHalfPlaneStable.derivative_of_natDegree_pos`, `PaperLib.Polynomial.IsUpperHalfPlaneStableOrZero.derivative`: Gauss–Lucas preservation of upper-half-plane stability under differentiation.
- `PaperLib.Polynomial.IsUpperHalfPlaneStable.polarDeriv_of_natDegree_le`, `PaperLib.Polynomial.iterPolarDeriv`, `PaperLib.Polynomial.IsUpperHalfPlaneStable.iterPolarDeriv`: general-order and iterated Laguerre polar derivatives preserving upper-half-plane stability and reducing polynomials of bounded degree to nonzero constants.
- Canonical stability and instability witnesses (`PaperLib.Polynomial.isUpperHalfPlaneStable_X_sub_one`, `PaperLib.Polynomial.isUpperHalfPlaneStable_X_add_I`, `PaperLib.Polynomial.not_isUpperHalfPlaneStable_X_sub_I`, `PaperLib.MvPolynomial.isUpperHalfPlaneStable_X_zero_add_X_one`, `PaperLib.MvPolynomial.not_isUpperHalfPlaneStable_X_zero_mul_X_one_add_one`).

**Literature-linked results**

- *theorem, close match* — Preservation of upper-half-plane stability under differentiation and Laguerre polar derivatives. (13 declarations; Aziz 1988; Borcea, Brändén & Liggett 2008)
- *theorem, close match* — Root non-positive-imaginary characterization, real-rootedness equivalence, multivariate specialization/diagonalization closure, and test witnesses. (55 declarations; Borcea, Brändén & Liggett 2008; Wagner 2010)

**Sources**: [Rahman & Schmeisser 2002](https://doi.org/10.1093/oso/9780198534938.001.0001), *Analytic Theory of Polynomials*; [Lang 1993](https://doi.org/10.1007/978-1-4612-0897-6), *Real and Functional Analysis*; [Borcea, Brändén & Liggett 2008](https://doi.org/10.1090/s0894-0347-08-00618-8), *Negative dependence and the geometry of polynomials*; [Wagner 2010](https://doi.org/10.1090/s0273-0979-2010-01321-5), *Multivariate stable polynomials: theory and applications*; [Aziz 1988](https://doi.org/10.1016/0021-9045(88)90085-8), *Inequalities for the polar derivative of a polynomial*


### Gårding Hyperbolic Polynomials and Real-Rooted Line Restrictions

`PaperLib.Analysis.Polynomial.Stable.GardingHyperbolic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Polynomial/Stable/GardingHyperbolic.lean) · 48 public theorems · 3 definitions · 647 lines

Univariate affine line restrictions `P_{x, e}(t) = P(x + t e)` of real multivariate polynomials at arbitrary variable index type `σ`, homogeneous top-degree coefficient formulas, Gårding hyperbolicity of degree `m` in direction `e`, the equivalence between complex-root reality and splitting into real linear factors of exact degree `m` with `P(e) ≠ 0`, multiplicative and linear-form closure laws, directional derivations and Nuij's first-order hyperbolicity-preserving operators `P + s ℓ · ∂_e P`, and canonical Lorentzian and elliptic quadratic witnesses, proved under standard Lean axioms.

**Main declarations**

- `PaperLib.MvPolynomial.affineLinePoly`: univariate affine line polynomial `P_{x, e}(t) = P(x + t e) ∈ ℝ[X]` with real and complex evaluation formulas (`eval_affineLinePoly`, `aeval_complex_affineLinePoly`) and line-parameter shift composition (`affineLinePoly_add_smul_left`).
- `PaperLib.MvPolynomial.IsHomogeneous.natDegree_affineLinePoly_le`, `PaperLib.MvPolynomial.IsHomogeneous.degree_affineLinePoly_le`, `PaperLib.MvPolynomial.IsHomogeneous.coeff_affineLinePoly_self`, `PaperLib.MvPolynomial.IsHomogeneous.affineLinePoly_zero_left`: degree bound `≤ m`, `x`-independent `t^m`-coefficient `P(e)`, and origin formula `P_{0, e}(t) = P(e) t^m` for degree-`m` homogeneous polynomials.
- `PaperLib.MvPolynomial.IsGardingHyperbolic`: Gårding hyperbolicity of homogeneous degree `m` in direction `e : σ → ℝ`, together with nonvanishing in direction `e` (`IsGardingHyperbolic.eval_dir_ne_zero`), exact line degree `m` (`IsGardingHyperbolic.natDegree_affineLinePoly`), and real-splitting characterization (`isGardingHyperbolic_iff_eval_ne_zero_and_splits`).
- `PaperLib.MvPolynomial.isGardingHyperbolic_C`, `PaperLib.MvPolynomial.IsGardingHyperbolic.smul`, `PaperLib.MvPolynomial.IsGardingHyperbolic.C_mul`, `PaperLib.MvPolynomial.IsGardingHyperbolic.neg`, `PaperLib.MvPolynomial.IsGardingHyperbolic.mul`, `PaperLib.MvPolynomial.IsGardingHyperbolic.pow`, `PaperLib.MvPolynomial.isGardingHyperbolic_of_isHomogeneous_one`, `PaperLib.MvPolynomial.isGardingHyperbolic_X`, `PaperLib.MvPolynomial.isGardingHyperbolic_X_pow`: algebraic closure and linear-form / pure-power hyperbolicity constructors.
- `PaperLib.MvPolynomial.dirDerivation`, `PaperLib.MvPolynomial.affineLinePoly_dirDerivation`, `PaperLib.MvPolynomial.IsHomogeneous.dirDerivation`, `PaperLib.MvPolynomial.IsHomogeneous.dirDerivation_eq_zero`, `PaperLib.MvPolynomial.dirDerivation_single`, `PaperLib.MvPolynomial.IsGardingHyperbolic.add_mul_dirDerivation`: directional derivation `∂_e` on `MvPolynomial σ ℝ` and Nuij's first-order hyperbolicity preservation theorem.
- `PaperLib.MvPolynomial.isGardingHyperbolic_lorentz_fin_three`, `PaperLib.MvPolynomial.not_isGardingHyperbolic_elliptic_fin_two`: Lorentzian `X_0^2 - X_1^2 - X_2^2` hyperbolicity witness versus elliptic `X_0^2 + X_1^2` non-hyperbolicity witness.

**Literature-linked results**

- *theorem, close match* — Algebraic, evaluation, complexification, and homogeneity degree bounds for affine line polynomials. (18 declarations; Gårding 1959)
- *theorem, close match* — Directional derivation closure, Nuij perturbation identity, Lorentz light-cone witness, and elliptic non-hyperbolic witness. (10 declarations; Nuij 1968; Wagner 2010)
- *theorem, close match* — Real-rootedness characterization, splitting, product/scaling closure, and linear generators for Garding hyperbolic polynomials. (20 declarations; Gårding 1959; Nuij 1968)

**Sources**: [Rahman & Schmeisser 2002](https://doi.org/10.1093/oso/9780198534938.001.0001), *Analytic Theory of Polynomials*; [Lang 1993](https://doi.org/10.1007/978-1-4612-0897-6), *Real and Functional Analysis*; [Gårding 1959](https://doi.org/10.1512/iumj.1959.8.58061), *An Inequality for Hyperbolic Polynomials*; [Nuij 1968](https://doi.org/10.7146/math.scand.a-10898), *A Note on Hyperbolic Polynomials*; [Wagner 2010](https://doi.org/10.1090/s0273-0979-2010-01321-5), *Multivariate stable polynomials: theory and applications*


### Bivariate Linear Extensions and the Univariate Borcea–Brändén Symbol Theorem

`PaperLib.Analysis.Polynomial.Stable.Symbol` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Polynomial/Stable/Symbol.lean) · 26 public theorems · 6 definitions · 1,153 lines

This module formalizes canonical bivariate coefficient extensions of linear maps on bounded-degree polynomial spaces `Polynomial.degreeLE ℂ m`, the Borcea–Brändén algebraic symbol `G_T(z, w) = T̃((z + w)^m)`, iterated polar-derivative duality on `(z + w)^m`, the complete complex analytic proof of the univariate Borcea–Brändén symbol theorem via strict lower-half-plane degree-`m` approximants and Hurwitz's theorem, the closed-form symbol identity for constant-coefficient differential operators, and sharpness counterexamples under standard Lean axioms.

**Main declarations**

- `PaperLib.Polynomial.X_pow_mem_degreeLE`, `PaperLib.MvPolynomial.X_zero_pow_mul_X_one_pow_mem_restrictDegree`, `PaperLib.MvPolynomial.le_of_X_zero_pow_mul_X_one_pow_mem_restrictDegree`, `PaperLib.MvPolynomial.add_X_pow_mem_restrictDegree`: bounded-degree submodule membership lemmas for univariate monomials, bivariate monomials, and binomial powers `(X 0 + X 1) ^ d`.
- `PaperLib.Polynomial.bivariateCoeffLift`, `PaperLib.Polynomial.bivariateExtend`, `PaperLib.Polynomial.borceaBrandenSymbol`: the bivariate coefficient lift `T̃`, its restricted endomorphism `T̄` on `MvPolynomial.restrictDegree (Fin 2) ℂ m`, and the Borcea–Brändén algebraic symbol `G_T(z, w) = T̃((z + w)^m)`.
- `PaperLib.Polynomial.iterPolarDeriv_C_add_X_pow`, `PaperLib.Polynomial.iterPolarDeriv_slice_borceaBrandenSymbol`: iterated polar-derivative evaluation on `(C z + X) ^ m` and on univariate slices of `G_T`.
- `PaperLib.Polynomial.isUpperHalfPlaneStableOrZero_of_borceaBrandenSymbol`, `PaperLib.Polynomial.isUpperHalfPlaneStable_or_eq_zero_of_borceaBrandenSymbol`, `PaperLib.Polynomial.isUpperHalfPlaneStable_or_eq_zero_of_bivariateExtend`: the univariate Borcea–Brändén symbol theorem (`PaperLib.Polynomial.IsUpperHalfPlaneStableOrZero` preservation and stability-or-zero dichotomy).
- `PaperLib.Polynomial.sumIterateDerivativeEnd`, `PaperLib.Polynomial.borceaBrandenSymbol_sum_iterate_derivative`, `PaperLib.Polynomial.exists_bivariateExtend_stable_and_apply_eq_zero`, `PaperLib.Polynomial.exists_bivariateExtend_pow_lt_stable_not_preserves`: closed-form symbol of constant-coefficient differential operators and sharpness witnesses for the zero-polynomial clause and matching symbol exponent `m`.

**Literature-linked results**

- *theorem, close match* — Degree restriction embeddings and canonical bivariate linear extension identities. (14 declarations; Borcea & Brändén 2009)
- *theorem, close match* — Univariate Borcea-Branden symbol stability theorem, slice polar-derivative correspondence, and non-preserving power counterwitnesses. (12 declarations; Borcea & Brändén 2009; Borcea & Brändén 2009)

**Sources**: [Rahman & Schmeisser 2002](https://doi.org/10.1093/oso/9780198534938.001.0001), *Analytic Theory of Polynomials*; [Lang 1993](https://doi.org/10.1007/978-1-4612-0897-6), *Real and Functional Analysis*; [Borcea & Brändén 2009](https://doi.org/10.1007/s00222-009-0189-3), *The Lee-Yang and Pólya-Schur programs. I. Linear operators preserving stability*; [Borcea & Brändén 2009](https://doi.org/10.1002/cpa.20295), *The Lee-Yang and Pólya-Schur programs. II. Theory of stable polynomials and applications*


### Borwein--Erdélyi Subarc Lower Bounds

`PaperLib.Analysis.Polynomial.SubarcLowerBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Polynomial/SubarcLowerBound.lean) · 26 public theorems · 10 definitions · 1,298 lines

Flags: 1 formalization caveat

This module develops symmetric unit-circle arcs `Complex.unitArc`, the Parseval full-circle base case for `0 < L ≤ 1`, and an integral-free maximum-modulus proof of the Borwein--Erdélyi (1997) subarc lower bound for univariate complex polynomials whose lowest nonzero coefficient has norm bounded below and all of whose coefficients are uniformly bounded, together with specializations to `{-1, 0, 1}` integer polynomials and non-vacuity and sharpness witnesses.

**Main declarations**

- `Complex.unitArc`, `Complex.unitArc_def`, `Complex.mem_unitArc_iff`, `Complex.norm_eq_one_of_mem_unitArc`, `Complex.unitArc_subset_sphere`, `Complex.one_mem_unitArc`, `Complex.unitArc_nonempty`, `Complex.unitArc_anti`, `Complex.unitArc_eq_sphere_of_le_one`, `Complex.unitArc_eq_image_Icc`, `Complex.isCompact_unitArc`, `Complex.infinite_unitArc`.
- `Polynomial.bddAbove_norm_eval_image_unitArc`, `Polynomial.isGreatest_norm_eval_image_unitArc`, `Polynomial.exists_mem_unitArc_norm_eval_eq_sSup`, `Polynomial.parseval_unitArc_ge_one`.
- `Polynomial.borweinErdelyiConst`, `Polynomial.borweinErdelyiConst_def`, `Polynomial.borweinErdelyiConst_pos`, `Polynomial.borwein_erdelyi_subarc_lower_bound_scaled`, `Polynomial.borwein_erdelyi_sSup_unitArc_lower_bound_scaled`, `Polynomial.borwein_erdelyi_subarc_lower_bound_coeff`, `Polynomial.borwein_erdelyi_sSup_unitArc_lower_bound_coeff`, `Polynomial.borwein_erdelyi_subarc_lower_bound_int`, `Polynomial.borwein_erdelyi_sSup_unitArc_lower_bound_int`.
- `Polynomial.borwein_erdelyi_witness_one_add_X`, `Polynomial.borwein_erdelyi_witness_X_sub_X_sq`, `Polynomial.not_borwein_erdelyi_without_coeff_lower_bound`.

**Literature-linked results**

- *theorem, exact match* — Borwein-Erdelyi symmetric unit-circle subarc lower bounds for polynomials with unimodular constant term. (26 declarations; Borwein, Erdélyi, Ferguson & Lockhart 2008; Mossinghoff 1998; Beck 1991)

**Sources**: [Borwein & Erdélyi 1995](https://doi.org/10.1007/978-1-4612-0793-1), *Polynomials and Polynomial Inequalities*; [Zygmund 2003](https://doi.org/10.1017/cbo9781316036587), *Trigonometric Series*; [Borwein, Erdélyi, Ferguson & Lockhart 2008](https://doi.org/10.4007/annals.2008.167.1109), *On the zeros of cosine polynomials: solution to a problem of Littlewood*; [Mossinghoff 1998](https://doi.org/10.1090/s0025-5718-98-01006-0), *Polynomials with small Mahler measure*; [Beck 1991](https://doi.org/10.1112/blms/23.3.269), *Flat polynomials on the unit circle — Note on a problem of Littlewood*


### Multivariate Torus Supremum Norm, Polydisc Maximum Modulus, and Sub-Littlewood Bounds

`PaperLib.Analysis.Polynomial.TorusNorm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Polynomial/TorusNorm.lean) · 68 public theorems · 3 definitions · 712 lines

This module develops the distinguished unit-torus supremum norm, the closed-polydisc Shilov maximum modulus principle, Cauchy's torus coefficient inequality, and sub-Littlewood modulus lower bounds for complex multivariate polynomials `MvPolynomial σ ℂ` over an arbitrary variable index type `σ`:

1. **Distinguished unit torus and supremum norm**: `MvPolynomial.unitTorus` and `MvPolynomial.torusSupNorm`, algebraic boundedness via the coefficient $\ell^1$ sum $\sum_d |c_d|$, complete seminorm/submultiplicativity calculus, functoriality under variable renaming (`MvPolynomial.torusSupNorm_rename_le`, `MvPolynomial.torusSupNorm_rename_of_injective`), and the univariate embedding bridge `MvPolynomial.torusSupNorm_aeval_X` to `Polynomial.circleSupNorm`.
2. **Compact attainment and polydisc maximum modulus**: Tychonoff compactness of `MvPolynomial.unitTorus`, attainment of `MvPolynomial.torusSupNorm` on the unit torus (`MvPolynomial.exists_forall_norm_eq_one_norm_eval_eq_torusSupNorm`), and the closed-polydisc maximum modulus principle `MvPolynomial.norm_eval_le_torusSupNorm_of_forall_norm_le_one` with Shilov boundary identity `MvPolynomial.sSup_norm_eval_forall_norm_le_one_eq_torusSupNorm`.
3. **Cauchy's torus coefficient inequality and definiteness**: finite-variable slice induction via `MvPolynomial.finSuccEquiv` and variable-support reduction proving `MvPolynomial.exists_forall_norm_eq_one_norm_coeff_le_norm_eval`, `MvPolynomial.norm_coeff_le_torusSupNorm`, and norm definiteness `MvPolynomial.torusSupNorm_eq_zero_iff`.
4. **Multivariate sub-Littlewood polynomials**: `MvPolynomial.IsSubLittlewood` (coefficients in `{-1, 0, 1}`), closure properties, unimodular-coefficient and sub-Littlewood lower bounds (`MvPolynomial.IsSubLittlewood.one_le_torusSupNorm`, `MvPolynomial.IsSubLittlewood.exists_forall_norm_eq_one_one_le_norm_eval`), and nontrivial bivariate witnesses and hypothesis-sharpness counterexamples on `MvPolynomial (Fin 2) ℂ`.

**Main declarations**

- `MvPolynomial.unitTorus`, `MvPolynomial.unitTorus_def`, `MvPolynomial.mem_unitTorus_iff`, `MvPolynomial.unitTorus_nonempty`, `MvPolynomial.isCompact_unitTorus`.
- `MvPolynomial.torusSupNorm`, `MvPolynomial.torusSupNorm_def`, `MvPolynomial.torusSupNorm_nonneg`, `MvPolynomial.norm_eval_le_torusSupNorm_of_mem_unitTorus`, `MvPolynomial.norm_eval_le_torusSupNorm_of_forall_norm_eq_one`, `MvPolynomial.torusSupNorm_le_iff`, `MvPolynomial.torusSupNorm_le_sum_norm_coeff`, `MvPolynomial.torusSupNorm_monomial`, `MvPolynomial.torusSupNorm_smul`, `MvPolynomial.torusSupNorm_add_le`, `MvPolynomial.torusSupNorm_mul_le`, `MvPolynomial.torusSupNorm_rename_le`, `MvPolynomial.torusSupNorm_rename_of_injective`, `MvPolynomial.torusSupNorm_aeval_X`.
- `MvPolynomial.isGreatest_torusSupNorm`, `MvPolynomial.exists_forall_norm_eq_one_norm_eval_eq_torusSupNorm`, `MvPolynomial.norm_eval_le_torusSupNorm_of_forall_norm_le_one`, `MvPolynomial.sSup_norm_eval_forall_norm_le_one_eq_torusSupNorm`.
- `MvPolynomial.exists_forall_norm_eq_one_norm_coeff_le_norm_eval`, `MvPolynomial.norm_coeff_le_torusSupNorm`, `MvPolynomial.torusSupNorm_eq_zero_iff`, `MvPolynomial.torusSupNorm_pos_iff`.
- `MvPolynomial.IsSubLittlewood`, `MvPolynomial.isSubLittlewood_def`, `MvPolynomial.isSubLittlewood_iff`, `MvPolynomial.isSubLittlewood_rename`, `MvPolynomial.one_le_torusSupNorm_of_exists_one_le_norm_coeff`, `MvPolynomial.IsSubLittlewood.one_le_torusSupNorm`, `MvPolynomial.IsSubLittlewood.exists_forall_norm_eq_one_one_le_norm_eval`, `MvPolynomial.exists_isSubLittlewood_ne_zero`, `MvPolynomial.exists_not_isSubLittlewood`, `MvPolynomial.torusSupNorm_X_zero_sub_X_one`, `MvPolynomial.torusSupNorm_zero_lt_one`, `MvPolynomial.C_half_ne_zero_and_torusSupNorm_lt_one`.

**Literature-linked results**

- *theorem, exact match* — Distinguished unit-torus supremum norms, polydisc maximum modulus principle, and sub-Littlewood multivariate polynomials. (68 declarations; Defant & Mastyło 2016; Mahler 1962; Albuquerque, Bayart, Pellegrino & Seoane-Sepúlveda 2016)

**Sources**: [Everest & Ward 1999](https://doi.org/10.1007/978-1-4471-3898-3), *Heights of Polynomials and Entropy in Algebraic Dynamics*; [Dunkl & Xu 2014](https://doi.org/10.1017/cbo9781107786134), *Orthogonal Polynomials of Several Variables*; [Defant & Mastyło 2016](https://doi.org/10.1007/s00365-015-9319-x), *Lp-norms and Mahler's measure of polynomials on the n-dimensional torus*; [Mahler 1962](https://doi.org/10.1112/jlms/s1-37.1.341), *On Some Inequalities for Polynomials in Several Variables*; [Albuquerque, Bayart, Pellegrino & Seoane-Sepúlveda 2016](https://doi.org/10.1007/s11856-015-1264-7), *Optimal Hardy-Littlewood type inequalities for polynomials and multilinear operators*


### Uniform-Grid Lagrange Interpolation and Coefficient Length Bounds

`PaperLib.Analysis.Polynomial.UniformGridBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Polynomial/UniformGridBound.lean) · 23 public theorems · 1 definitions · 610 lines

Flags: 1 formalization caveat

This module develops Sherstov's uniform-grid Lagrange interpolation bound on the coefficient $\ell^1$-norm (`Polynomial.l1Norm`) of a real univariate polynomial. Given a polynomial $p \in \mathbb{R}[X]$ of natural degree at most $n$ ($n \ge 1$) bounded in absolute value by $M$ at the $(n + 1)$ uniform grid nodes $x_{n, j} = j / n \in [0, 1]$ ($0 \le j \le n$), Lagrange interpolation reconstructs $p$ with total coefficient length bounded by $\frac{1}{2}(4e)^n M \le (4e)^n M$. Combining with the constant case $n = 0$ yields the degree-uniform unit-interval bound $p.\mathrm{l1Norm} \le (4e)^n M$ for all $n \in \mathbb{N}$, together with affine rescaling bounds on arbitrary nondegenerate compact intervals $[a, b]$ ($a < b$).

**Main declarations**

- `Polynomial.uniformGridNode`, `Polynomial.uniformGridNode_def`, `Polynomial.uniformGridNode_apply`, `Polynomial.uniformGridNode_nonneg`, `Polynomial.uniformGridNode_le_one`, `Polynomial.uniformGridNode_mem_Icc`, `Polynomial.uniformGridNode_injective`: the $(n + 1)$-node uniform grid $j / n$ on $[0, 1]$.
- `Polynomial.prod_abs_sub_uniformGridNode`, `Polynomial.prod_abs_sub_uniformGridNode_eq_div_choose`: exact evaluation of the nodal denominator product $\prod_{i \ne j} |j / n - i / n| = j!\,(n - j)! / n^n = n! / \bigl(n^n \binom{n}{j}\bigr)$.
- `Polynomial.l1Norm_lagrange_basis_uniformGridNode_le`, `Polynomial.sum_l1Norm_lagrange_basis_uniformGridNode_le_half_pow`, `Polynomial.sum_l1Norm_lagrange_basis_uniformGridNode_le`: individual and summed coefficient $\ell^1$-norm bounds for the uniform-grid cardinal Lagrange basis polynomials.
- `Polynomial.l1Norm_le_half_pow_of_abs_eval_uniformGrid_le`, `Polynomial.l1Norm_le_of_abs_eval_uniformGrid_le`, `Polynomial.abs_coeff_le_of_abs_eval_uniformGrid_le`: Sherstov's discrete uniform-grid coefficient length and individual coefficient bounds for $n \ge 1$.
- `Polynomial.l1Norm_le_of_abs_eval_Icc_zero_one_le`, `Polynomial.abs_coeff_le_of_abs_eval_Icc_zero_one_le`: unit-interval $[0, 1]$ coefficient length and individual coefficient bounds valid for all $n \in \mathbb{N}$ (including $n = 0$).
- `Polynomial.l1Norm_comp_affine_le_of_abs_eval_Icc_le`, `Polynomial.l1Norm_le_of_abs_eval_Icc_le`, `Polynomial.abs_coeff_le_of_abs_eval_Icc_le`: compact-interval $[a, b]$ ($a < b$) coefficient length bounds via affine pullback and inverse composition.
- `Polynomial.l1Norm_C_eq_pow_zero_mul_abs`, `Polynomial.abs_eval_one_sub_two_X_le_one_and_l1Norm_eq_three`, `Polynomial.eval_X_mul_X_sub_one_uniformGrid_eq_zero_and_l1Norm_eq_two`, `Polynomial.eval_X_Icc_zero_zero_eq_zero_and_l1Norm_eq_one`: base-case exactness, degree-$1$ length amplification, and hypothesis-sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Uniform-grid Lagrange interpolation on [0, 1] and coefficient l1-length amplification bounds. (23 declarations; Dzjadyk & Ivanov 1983; Farouki & Rajan 1987)

**Sources**: [DeVore & Lorentz 1993](https://doi.org/10.1007/978-3-662-02888-9), *Constructive Approximation*; [Trefethen 2019](https://doi.org/10.1137/1.9781611975949), *Approximation Theory and Approximation Practice, Extended Edition*; [Dzjadyk & Ivanov 1983](https://doi.org/10.1007/bf01982005), *On asymptotics and estimates for the uniform norms of the Lagrange interpolation polynomials corresponding to the Chebyshev nodal points*; [Farouki & Rajan 1987](https://doi.org/10.1016/0167-8396(87)90012-4), *On the numerical condition of polynomials in Bernstein form*


### Polynomial Zero-Counting Measure, Radial Localization, and Bounded-Lipschitz Discrepancy

`PaperLib.Analysis.Polynomial.ZeroClustering` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Polynomial/ZeroClustering.lean) · 47 public theorems · 7 definitions · 1,356 lines

Flags: 2 formalization caveats

This module develops the zero-counting distribution of univariate complex polynomials, its Erdős--Turán discrepancy framework, and convergence to `Complex.unitCircleUniformMeasure`:

1. `Polynomial.zeroCountingMeasure` and `Polynomial.erdosTuranRatio`, with Mahler-measure $\ell^1$ bounds and scaling invariance.
2. `Complex.circleAnnulus`, `Complex.circleSector`, `Complex.unitCircleUniformMeasure`, and `Polynomial.ClustersUniformlyAt` with cyclotomic and non-clustering witnesses.
3. standard Lean axioms Rosenbloom--Jensen radial bounds (`Polynomial.one_sub_zeroCountingMeasure_circleAnnulus_le_log_div`, `Polynomial.one_sub_zeroCountingMeasure_circleAnnulus_le`) and constant-`1` counterexample `Polynomial.not_rosenbloom_const_one`.
4. `Polynomial.HasErdosTuranAngularBound`, sharpness witness `Polynomial.not_hasErdosTuranAngularBound_one_tenth`, and cyclotomic bound `Polynomial.erdosTuranAngularBound_X_pow_sub_one`.
5. Quantitative bounded-Lipschitz discrepancy (`Polynomial.abs_integral_zeroCountingMeasure_sub_unitCircleUniformMeasure_le`, `Polynomial.abs_integral_zeroCountingMeasure_sub_unitCircleUniformMeasure_le_thirtyTwo`) conditional on `Polynomial.HasErdosTuranAngularBound 16`.

**Main declarations**

- `Polynomial.zeroCountingMeasure`, `Polynomial.zeroCountingMeasure_def`, `Polynomial.isProbabilityMeasure_zeroCountingMeasure`, `Polynomial.integral_zeroCountingMeasure`, `Polynomial.zeroCountingMeasure_real_apply`, `Polynomial.zeroCountingMeasure_smul`.
- `Polynomial.erdosTuranRatio`, `Polynomial.erdosTuranRatio_def`, `Polynomial.two_le_erdosTuranRatio`, `Polynomial.one_le_erdosTuranRatio`, `Polynomial.erdosTuranRatio_smul`, `Polynomial.mahlerMeasure_le_l1Norm`, `Polynomial.mahlerMeasure_reverse_le_l1Norm`.
- `Complex.circleAnnulus`, `Complex.circleSector`, `Complex.unitCircleUniformMeasure`, `Complex.isProbabilityMeasure_unitCircleUniformMeasure`, `Complex.integral_unitCircleUniformMeasure`, `Complex.unitCircleUniformMeasure_real_circleSector`.
- `Polynomial.ClustersUniformlyAt`, `Polynomial.clustersUniformlyAt_def`, `Polynomial.clustersUniformlyAt_iff`, `Polynomial.clustersUniformlyAt_X_pow_sub_one`, `Polynomial.not_clustersUniformlyAt_const_X_sub_two`.
- `Polynomial.one_sub_zeroCountingMeasure_circleAnnulus_le_log_div`, `Polynomial.one_sub_zeroCountingMeasure_circleAnnulus_le`, `Polynomial.not_rosenbloom_const_one`.
- `Polynomial.HasErdosTuranAngularBound`, `Polynomial.hasErdosTuranAngularBound_def`, `Polynomial.hasErdosTuranAngularBound_iff`, `Polynomial.HasErdosTuranAngularBound.mono`, `Polynomial.not_hasErdosTuranAngularBound_one_tenth`, `Polynomial.erdosTuranAngularBound_X_pow_sub_one`.
- `Polynomial.abs_integral_zeroCountingMeasure_sub_unitCircleUniformMeasure_le`, `Polynomial.abs_integral_zeroCountingMeasure_sub_unitCircleUniformMeasure_le_thirtyTwo`.

**Literature-linked results**

- *theorem, exact match* — Normalized zero-counting measures, radial annulus localization, and Erdos-Turan angular equidistribution. (47 declarations; Erdős & Turán 1950; Mahler 1962; Rhin & Smyth 1995)

**Sources**: [Everest & Ward 1999](https://doi.org/10.1007/978-1-4471-3898-3), *Heights of Polynomials and Entropy in Algebraic Dynamics*; [Simon 2005](https://doi.org/10.1090/coll/054.2), *Orthogonal Polynomials on the Unit Circle*; [Erdős & Turán 1950](https://doi.org/10.2307/1969500), *On the Distribution of Roots of Polynomials*; [Mahler 1962](https://doi.org/10.1112/jlms/s1-37.1.341), *On Some Inequalities for Polynomials in Several Variables*; [Rhin & Smyth 1995](https://doi.org/10.1090/s0025-5718-1995-1257579-6), *On the absolute Mahler measure of polynomials having all zeros in a sector*


### Taylor--Logarithm Approximation for Zero-Free Polynomials

`PaperLib.Analysis.Polynomial.ZeroFreeLog` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Polynomial/ZeroFreeLog.lean) · 67 public theorems · 5 definitions · 1,103 lines

Flags: 2 formalization caveats

Formal logarithmic derivatives at `0` (`Polynomial.logDerivAtZero`), the degree-$\le m$ Taylor--logarithm polynomial (`Polynomial.logTaylorPoly`), a computable $O(m^2)$ dynamic programming reconstruction (`Polynomial.logTaylorCoeffsFromDerivs`) from `[p(0), ..., p^{(m)}(0)]`, and quantitative exponential approximation bounds for complex polynomials zero-free on an open disk centered at `0`.

**Main declarations**

- `Polynomial.logDerivAtZero`, `Polynomial.logDerivAtZero_def`, `Polynomial.logDerivAtZero_zero`, `Polynomial.logDerivAtZero_succ`, `Polynomial.logDerivAtZero_one`, `Polynomial.eval_zero_mul_logDerivAtZero_add_sum`, `Polynomial.sum_choose_logDerivAtZero_mul_eval_zero`, `Polynomial.eq_logDerivAtZero_of_recurrence`, `Polynomial.logDerivAtZero_C`, `Polynomial.logDerivAtZero_zero_left`, `Polynomial.logDerivAtZero_one_left`, `Polynomial.logDerivAtZero_C_mul`, `Polynomial.logDerivAtZero_mul`, `Polynomial.logDerivAtZero_multiset_prod`, `Polynomial.logDerivAtZero_finset_prod`, `Polynomial.logDerivAtZero_one_sub_C_mul_X`, `Polynomial.Splits.eq_eval_zero_mul_prod_one_sub_inv_mul_X`, `Polynomial.Splits.logDerivAtZero_eq_neg_factorial_mul_sum_roots`, `Polynomial.logDerivAtZero_eq_neg_factorial_mul_sum_roots`.
- `Polynomial.logTaylorPoly`, `Polynomial.logTaylorPoly_def`, `Polynomial.logTaylorPoly_zero`, `Polynomial.logTaylorPoly_succ`, `Polynomial.eval_logTaylorPoly`, `Polynomial.eval_logTaylorPoly_zero`, `Polynomial.coeff_logTaylorPoly`, `Polynomial.degree_logTaylorPoly_le`, `Polynomial.natDegree_logTaylorPoly_le`, `Polynomial.logTaylorPoly_C_mul`, `Polynomial.logTaylorPoly_mul`, `Polynomial.eval_logTaylorPoly_one_sub_C_mul_X_eq_logTaylor`, `Polynomial.eval_logTaylorPoly_eq_sum_logTaylor`.
- `Polynomial.logTaylorCoeffsFromDerivs`, `Polynomial.logTaylorCoeffsFromDerivs_def`, `Polynomial.length_logTaylorCoeffsFromDerivs`, `Polynomial.logTaylorCoeffsFromDerivs_ofFn`, `Polynomial.getElem_logTaylorCoeffsFromDerivs_ofFn`, `Polynomial.logTaylorPoly_eq_sum_logTaylorCoeffsFromDerivs`, `Polynomial.logTaylorOpCount`, `Polynomial.logTaylorOpCount_def`, `Polynomial.logTaylorOpCount_eq`, `Polynomial.logTaylorOpCount_le_sq`, `Polynomial.logTaylorOpCount_eq_foldl`.
- `Polynomial.logTaylorOrder`, `Polynomial.logTaylorOrder_def`, `Polynomial.logTaylorOrder_pos`, `Polynomial.logTaylorOrder_mono_left`, `Polynomial.logTaylorOrder_le`, `Polynomial.logTaylorOrder_le_div_delta`, `Polynomial.exists_exp_eq_eval_and_norm_sub_logTaylorPoly_le`, `Polynomial.norm_exp_logTaylorPoly_sub_le_of_le`, `Polynomial.norm_exp_logTaylorPoly_sub_le`, `Polynomial.norm_exp_log_sub_one_le`.
- `Polynomial.norm_exp_logTaylorPoly_sub_C_eq_zero`, `Polynomial.norm_exp_logTaylorPoly_C_sub_le`, `Polynomial.eval_one_sub_two_X_ne_zero_of_norm_lt_half`, `Polynomial.eval_one_sub_two_X_half_eq_zero`, `Polynomial.not_norm_exp_logTaylorPoly_sub_le_one_sub_two_X_at_half`, `Polynomial.one_lt_norm_exp_logTaylorPoly_sub_one_sub_two_X_at_one`, `Polynomial.not_norm_exp_logTaylorPoly_sub_le_one_sub_two_X_at_one`.

**Literature-linked results**

- *theorem, close match* — Formal logarithmic derivatives at zero, Newton-Leibniz recurrences, and Taylor-logarithm disk approximation for zero-free polynomials. (67 declarations; Cohn 1922; Erdős & Turán 1950)

**Sources**: [Sheil-Small 2002](https://doi.org/10.1017/cbo9780511543074), *Complex Polynomials*; [Rahman & Schmeisser 2002](https://doi.org/10.1093/oso/9780198534938.001.0001), *Analytic Theory of Polynomials*; [Cohn 1922](https://doi.org/10.1007/bf01215894), *Über die Anzahl der Wurzeln einer algebraischen Gleichung in einem Kreise*; [Erdős & Turán 1950](https://doi.org/10.2307/1969500), *On the Distribution of Roots of Polynomials*


