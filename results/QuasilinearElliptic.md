# Quasilinear Elliptic

Area `PaperLib.Analysis.QuasilinearElliptic` of DeepMind's PaperLib: 7 modules, 57 public theorems, 35 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Defs` | 36 | Local Sobolev Spaces, Carathéodory Operators, and Weak Quasilinear Equations |
| `Existence` | 2 | Global Browder–Minty / Leray–Lions Existence in `D^{1,p}_0(ℝ^N)` |
| `Galerkin` | 2 | Finite-Dimensional Galerkin Approximation in `D^{1,p}_0(ℝ^N)` |
| `LogCrossover` | 13 | Real-Valued Essential Infimum, Negative-Power Caccioppoli, and Ball Sobolev Helpers |
| `MintyLimit` | 1 | Reflexive Weak Compactness and Minty–Leray–Lions Limit in `D^{1,p}_0(ℝ^N)` |
| `WolffEstimate` | 2 | Global Pointwise Upper Wolff Potential Estimate in $D^{1,p}_0(\mathbb{R}^N)$ |
| `WolffStep` | 1 | Scale-Invariant Kilpeläinen–Malý Step for Quasilinear Elliptic Solutions |

### Local Sobolev Spaces, Carathéodory Operators, and Weak Quasilinear Equations

`PaperLib.Analysis.QuasilinearElliptic.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/QuasilinearElliptic/Defs.lean) · 36 public theorems · 8 definitions · 1,223 lines

Foundational definitions and test-function extension tools for divergence-form second-order quasilinear elliptic operators $-\mathrm{div}\, A(x, u, \nabla u)$ on open sets $\Omega \subseteq \mathbb{R}^N$:

1. Local Sobolev membership `HasWeakGradLoc` and `MemW1pLoc` grounded in `TauCeti.HasWeakFDerivOn`, `TauCeti.W1p`, and `TauCeti.D1p0`.
2. Carathéodory measurability-continuity (`IsCaratheodoryOp`), $p$-structure coercivity and $(p - 1)$-growth (`IsPStructure`), and gradient-slot monotonicity (`IsMonotonePStructure`), together with non-degenerate $p$-Laplace and $u$-modulated witnesses.
3. Weak quasilinear supersolutions (`IsWeakQuasilinearSupersol`) and equations (`IsWeakQuasilinearSol`), together with nonnegative bounded $W^{1,p}_0(V)$ test-function approximation via Stampacchia clamping and smooth mollification.

**Main declarations**

- `PDE.HasWeakGradLoc`, `PDE.MemW1pLoc`, `PDE.HasWeakGradLoc.ae_eq`, `PDE.HasWeakGradLoc.exists_w1p`, `PDE.HasWeakGradLoc.of_d1p0`.
- `PDE.IsCaratheodoryOp`, `PDE.IsPStructure`, `PDE.IsMonotonePStructure`, `PDE.IsCaratheodoryOp.aestronglyMeasurable_comp`, `PDE.IsPStructure.memLp_comp`, `PDE.pLaplaceVec_isCaratheodoryOp`, `PDE.pLaplaceVec_isMonotonePStructure`, `PDE.sinWeightedPLaplaceVec`, `PDE.sinWeightedPLaplaceVec_isCaratheodoryOp`, `PDE.sinWeightedPLaplaceVec_isMonotonePStructure`.
- `PDE.IsWeakQuasilinearSupersol`, `PDE.IsWeakQuasilinearSol`, `PDE.exists_testFunction_seq_tendsto_w1p0_of_Icc`, `PDE.IsWeakQuasilinearSupersol.integral_le_of_w1p0_bounded`, `PDE.IsWeakQuasilinearSupersol.integral_nonneg_of_w1p0`, `PDE.IsWeakQuasilinearSol.integral_eq_of_w1p0_bounded`.

**Literature-linked results**

- *theorem, close match* — Weak-gradient locality, truncation, test-function extension, and structural coercivity properties of divergence-form quasilinear elliptic operators. (36 declarations; Gilbarg & Trudinger 2001; Malý & Ziemer 1997; Lindqvist 2019)

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Kinderlehrer & Stampacchia 2000](https://doi.org/10.1137/1.9780898719451), *An Introduction to Variational Inequalities and Their Applications*; [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Malý & Ziemer 1997](https://doi.org/10.1090/surv/051), *Fine Regularity of Solutions of Elliptic Partial Differential Equations*; [Lindqvist 2019](https://doi.org/10.1007/978-3-030-14501-9), *Notes on the Stationary p-Laplace Equation*


### Global Browder–Minty / Leray–Lions Existence in `D^{1,p}_0(ℝ^N)`

`PaperLib.Analysis.QuasilinearElliptic.Existence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/QuasilinearElliptic/Existence.lean) · 2 public theorems · 6 definitions · 1,086 lines

This module completes global surjectivity and nonnegativity with vanishing essential infimum for divergence-form second-order quasilinear elliptic operators $-\mathrm{div}\, A(x, u, \nabla u)$ on the homogeneous Sobolev space $D^{1,p}_0(\mathbb{R}^N)$ ($1 < p < N$, $N \ge 1$):

1. **Global surjectivity onto `D^{1,p}_0(ℝ^N)^*`** (`exists_d1p0_weakQuasilinearSol_of_dual`): applying Minty's trick ($v = u - t w$, $t \to 0^+$) to `exists_monotone_limit_d1p0` yields $\langle \mathcal{A}(u), v \rangle = F(v)$ for every $F \in D^{1,p}_0(\mathbb{R}^N)^*$.
2. **Nonnegativity and vanishing global essential infimum** (`exists_d1p0_weakQuasilinearSol_nonneg_of_rhs`): when $F$ is represented on $C_c^\infty(\mathbb{R}^N)$ by $g \in L^1_{\mathrm{loc}}(\mathbb{R}^N)$ and $F(v) \le 0$ whenever $v \le 0$ a.e., testing with Hardy-weighted radial cutoffs of $-\max(-u, 0)$ as $R \to \infty$ yields $u \in W^{1,p}_{\mathrm{loc}}(\mathbb{R}^N)$, $u \ge 0$ a.e., and $\mathrm{ess\,inf}_{\mathbb{R}^N} u = 0$.

**Main declarations**

- `PDE.exists_d1p0_weakQuasilinearSol_of_dual`: global surjectivity onto $D^{1,p}_0(\mathbb{R}^N)^*$ for Carathéodory monotone $p$-structure operators ($1 < p < N$).
- `PDE.exists_d1p0_weakQuasilinearSol_nonneg_of_rhs`: weak solution in $W^{1,p}_{\mathrm{loc}}(\mathbb{R}^N)$, almost-everywhere nonnegativity, and zero global essential infimum when $F$ is represented by a nonnegative source density.

**Literature-linked results**

- *theorem, close match* — Global Browder-Minty and Leray-Lions surjectivity for divergence-form quasilinear elliptic equations on R^N with vanishing essential infimum. (2 declarations; Leray & Lions 1965; Showalter 2013; Lindqvist 2019)

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Kinderlehrer & Stampacchia 2000](https://doi.org/10.1137/1.9780898719451), *An Introduction to Variational Inequalities and Their Applications*; [Leray & Lions 1965](https://doi.org/10.24033/bsmf.1617), *Quelques résultats de Višik sur les problèmes elliptiques non linéaires par les méthodes de Minty-Browder*; [Showalter 2013](https://doi.org/10.1090/surv/049), *Monotone Operators in Banach Space and Nonlinear Partial Differential Equations*; [Lindqvist 2019](https://doi.org/10.1007/978-3-030-14501-9), *Notes on the Stationary p-Laplace Equation*


### Finite-Dimensional Galerkin Approximation in `D^{1,p}_0(ℝ^N)`

`PaperLib.Analysis.QuasilinearElliptic.Galerkin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/QuasilinearElliptic/Galerkin.lean) · 2 public theorems · 6 definitions · 673 lines

This module establishes the acute-angle Brouwer zero lemma on finite-dimensional Euclidean spaces and the finite-dimensional Galerkin approximation for divergence-form second-order quasilinear elliptic operators $-\mathrm{div}\, A(x, u, \nabla u)$ on the homogeneous Sobolev space $D^{1,p}_0(\mathbb{R}^N)$ ($1 < p < N$, $N \ge 1$):

1. **Acute-angle Brouwer zero lemma** (`exists_zero_of_inner_pos_on_sphere`): continuous vector fields on $\mathbb{R}^m$ with $\langle P(y), y \rangle > 0$ on $\partial B(0, R)$ vanish on $\overline{B}(0, R)$, proved via Schauder's fixed-point theorem on closed convex balls.
2. **Galerkin approximation on finite-dimensional subspaces** (`exists_galerkin_sol_subspace`): existence of $u \in S$ solving $\int_{\mathbb{R}^N} \langle A(x, u, \nabla u), \nabla v \rangle = F(v)$ for every $v \in S$ with uniform norm bound $\|u\|_{D^{1,p}_0} \le (\|F\| / C_1)^{1/(p-1)} + 1$.

**Main declarations**

- `PDE.exists_zero_of_inner_pos_on_sphere`: acute-angle Brouwer zero lemma on finite-dimensional Euclidean spaces.
- `PDE.exists_galerkin_sol_subspace`: finite-dimensional Galerkin approximation in $D^{1,p}_0(\mathbb{R}^N)$.

**Literature-linked results**

- *theorem, close match* — Acute-angle Brouwer fixed-point zero lemma on Euclidean spaces and existence of finite-dimensional Galerkin approximations in D^(1,p)_0(R^N). (2 declarations; Evans 2010; Showalter 2013; Leray & Lions 1965)

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Kinderlehrer & Stampacchia 2000](https://doi.org/10.1137/1.9780898719451), *An Introduction to Variational Inequalities and Their Applications*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Showalter 2013](https://doi.org/10.1090/surv/049), *Monotone Operators in Banach Space and Nonlinear Partial Differential Equations*; [Leray & Lions 1965](https://doi.org/10.24033/bsmf.1617), *Quelques résultats de Višik sur les problèmes elliptiques non linéaires par les méthodes de Minty-Browder*


### Real-Valued Essential Infimum, Negative-Power Caccioppoli, and Ball Sobolev Helpers

`PaperLib.Analysis.QuasilinearElliptic.LogCrossover` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/QuasilinearElliptic/LogCrossover.lean) · 13 public theorems · 3 definitions · 932 lines

Flags: 1 formalization caveat

This module provides the foundational ball essential infimum API, smooth sublinear power clamping, scale-invariant ball Sobolev composition inequality, and negative-power Caccioppoli estimates for nonnegative weak quasilinear supersolutions $-\mathrm{div}\, A(x, u, \nabla u) \ge 0$ on open sets $\Omega \subseteq \mathbb{R}^N$:

1. **Real-valued essential infimum on balls (`ballEssInfReal`)**: wrapper and order/shift API bridging `PaperLib.Analysis.NonlinearPotentialPDE.ballEssInf` on `EReal`-lifted functions to `ℝ`.
2. **Smooth sublinear power clamping and ball Sobolev composition**: `posPowSmoothClamp` and `qe_exists_sobolev_ball_smul_comp` for $\varphi \cdot (\Phi \circ W)$ on balls $B(y, \rho_2)$.
3. **Negative-power Caccioppoli estimate (`qe_negPow_caccioppoli`)**: testing `IsWeakQuasilinearSupersol.integral_nonneg_of_w1p0` against $\eta^n (u + \varepsilon)^{-\beta}$ ($\beta > 0$).

**Main declarations**

- `PDE.ballEssInfReal`, `PDE.ballEssInfReal_def`, `PDE.ballEssInfReal_ae_le`, `PDE.le_ballEssInfReal_iff`, `PDE.ballEssInfReal_mono_radius`, `PDE.ballEssInfReal_sub_const`: real-valued essential infimum on Euclidean balls and its order and shift API.
- `PDE.qe_exists_sobolev_ball_smul_comp`: scale-invariant ball Sobolev inequality for $\varphi \cdot (\Phi \circ W)$.
- `PDE.qe_negPow_caccioppoli`: negative-power Caccioppoli inequality for weak quasilinear supersolutions.

**Literature-linked results**

- *theorem, close match* — Scale-invariant ball Sobolev helpers and negative-power Caccioppoli energy inequalities underlying Moser iteration. (13 declarations; Malý & Ziemer 1997; Trudinger 1967; Serrin 1964)

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Malý & Ziemer 1997](https://doi.org/10.1090/surv/051), *Fine Regularity of Solutions of Elliptic Partial Differential Equations*; [Tolksdorf 1984](https://doi.org/10.1016/0022-0396(84)90105-0), *Regularity for a more general class of quasilinear elliptic equations*; [Trudinger 1967](https://doi.org/10.1002/cpa.3160200406), *On Harnack type inequalities and their application to quasilinear elliptic equations*; [Serrin 1964](https://doi.org/10.1007/bf02391014), *Local behavior of solutions of quasi-linear equations*


### Reflexive Weak Compactness and Minty–Leray–Lions Limit in `D^{1,p}_0(ℝ^N)`

`PaperLib.Analysis.QuasilinearElliptic.MintyLimit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/QuasilinearElliptic/MintyLimit.lean) · 1 public theorems · 8 definitions · 988 lines

This module establishes the reflexive weak-compactness, local Rellich diagonalization, and Minty–Leray–Lions monotone weak-limit extraction step for divergence-form second-order quasilinear elliptic operators $-\mathrm{div}\, A(x, u, \nabla u)$ on $D^{1,p}_0(\mathbb{R}^N)$ ($1 < p < N$, $N \ge 1$):

1. **Local Rellich–Kondrachov diagonalization on $D^{1,p}_0(\mathbb{R}^N)$**: lifting restrictions to balls $B(0, k+1)$ into $W^{1,p}(B(0, k+1))$ via the Sobolev embedding $D^{1,p}_0(\mathbb{R}^N) \hookrightarrow L^{p^*}(\mathbb{R}^N)$ and applying compact embedding on balls to extract a subsequence converging both weakly in $D^{1,p}_0(\mathbb{R}^N)$ and almost everywhere on $\mathbb{R}^N$.
2. **Minty–Leray–Lions variational inequality** (`exists_monotone_limit_d1p0`): passing to the limit in the Galerkin approximations from `Galerkin.lean` to produce $u \in D^{1,p}_0(\mathbb{R}^N)$ satisfying $\int_{\mathbb{R}^N} \langle A(x, u, \nabla v), \nabla u - \nabla v \rangle \le F(u - v)$ for every $v \in D^{1,p}_0(\mathbb{R}^N)$.

**Main declarations**

- `PDE.exists_monotone_limit_d1p0`: weak limit and Minty–Leray–Lions variational inequality in $D^{1,p}_0(\mathbb{R}^N)$.

**Literature-linked results**

- *theorem, close match* — Reflexive weak compactness, diagonal Rellich extraction, and Minty-Leray-Lions passage to the limit for monotone divergence operators. (1 declaration; Leray & Lions 1965; Showalter 2013; Roubíček 2012)

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Kinderlehrer & Stampacchia 2000](https://doi.org/10.1137/1.9780898719451), *An Introduction to Variational Inequalities and Their Applications*; [Leray & Lions 1965](https://doi.org/10.24033/bsmf.1617), *Quelques résultats de Višik sur les problèmes elliptiques non linéaires par les méthodes de Minty-Browder*; [Showalter 2013](https://doi.org/10.1090/surv/049), *Monotone Operators in Banach Space and Nonlinear Partial Differential Equations*; [Roubíček 2012](https://doi.org/10.1007/978-3-0348-0513-1), *Nonlinear Partial Differential Equations with Applications*


### Global Pointwise Upper Wolff Potential Estimate in $D^{1,p}_0(\mathbb{R}^N)$

`PaperLib.Analysis.QuasilinearElliptic.WolffEstimate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/QuasilinearElliptic/WolffEstimate.lean) · 2 public theorems · 2 definitions · 1,149 lines

This module establishes the global pointwise upper Wolff potential estimate for nonnegative weak solutions of divergence-form quasilinear elliptic equations $-\mathrm{div}\, A(x, u, \nabla u) = f$ in $D^{1,p}_0(\mathbb{R}^N)$ by iterating `PDE.exists_km_quasilinear_step_const` across $K$ dyadic balls $B(x_0, 2^{K - j} r_{\min})$, sending $K \to \infty$ via $u \in L^{p^*}(\mathbb{R}^N)$ ($p^* = Np/(N - p) > s$), and passing to Lebesgue points via `IsUnifLocDoublingMeasure.ae_tendsto_average_norm_sub`.

**Main declarations**

- `PDE.sobolevConj_inv_add_finrank_inv`: Sobolev conjugate identity $(Np/(N - p))^{-1} + \dim(\mathbb{R}^N)^{-1} = p^{-1}$ in `ℝ≥0∞`.
- `PDE.exists_wolffUpper_d1p0_const`: global pointwise upper Wolff potential bound $u(x_0) \le K_{\mathrm{up}} \mathbf{W}_{1, p}^{f, \infty}(x_0)$ a.e. on $\mathbb{R}^N$ for nonnegative $D^{1,p}_0(\mathbb{R}^N)$ solutions.

**Literature-linked results**

- *theorem, close match* — Global pointwise upper Wolff potential bound for nonnegative weak solutions of divergence-form quasilinear equations in R^N. (2 declarations; Kilpeläinen & Malý 1994; Malý & Ziemer 1997; Tolksdorf 1984)

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Kilpeläinen & Malý 1994](https://doi.org/10.1007/bf02392793), *The Wiener test and potential estimates for quasilinear elliptic equations*; [Malý & Ziemer 1997](https://doi.org/10.1090/surv/051), *Fine Regularity of Solutions of Elliptic Partial Differential Equations*; [Tolksdorf 1984](https://doi.org/10.1016/0022-0396(84)90105-0), *Regularity for a more general class of quasilinear elliptic equations*


### Scale-Invariant Kilpeläinen–Malý Step for Quasilinear Elliptic Solutions

`PaperLib.Analysis.QuasilinearElliptic.WolffStep` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/QuasilinearElliptic/WolffStep.lean) · 1 public theorems · 2 definitions · 1,186 lines

This module establishes the scale-invariant Kilpeläinen–Malý Caccioppoli–Sobolev step for nonnegative weak solutions of divergence-form quasilinear elliptic equations $-\mathrm{div}\, A(x, u, \nabla u) = f$: testing `IsWeakQuasilinearSol.integral_eq_of_w1p0_bounded` on $B(x_0, r)$ against $\eta^n \psi_{l, d, \delta}(u)$, absorbing the cutoff gradient via Young's inequality, and applying the scale-invariant ball Sobolev composition inequality `PDE.qe_exists_sobolev_ball_smul_comp` to $\eta^n G_{l, d, \gamma}(u)$.

**Main declarations**

- `PDE.exists_km_quasilinear_step_const`: scale-invariant single-step Kilpeläinen–Malý inequality for weak quasilinear solutions $-\mathrm{div}\, A(x, u, \nabla u) = f$.

**Literature-linked results**

- *theorem, close match* — Scale-invariant Kilpelainen-Maly Caccioppoli-Sobolev step inequality estimating level-set oscillations via local right-hand-side averages. (1 declaration; Kilpeläinen & Malý 1994; Malý & Ziemer 1997; Björn & Marola 2006)

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Kilpeläinen & Malý 1994](https://doi.org/10.1007/bf02392793), *The Wiener test and potential estimates for quasilinear elliptic equations*; [Malý & Ziemer 1997](https://doi.org/10.1090/surv/051), *Fine Regularity of Solutions of Elliptic Partial Differential Equations*; [Björn & Marola 2006](https://doi.org/10.1007/s00229-006-0040-8), *Moser iteration for (quasi)minimizers on metric spaces*


