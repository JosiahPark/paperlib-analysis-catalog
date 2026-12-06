# Boundary Green

Area `PaperLib.Analysis.BoundaryGreen` of DeepMind's PaperLib: 16 modules, 229 public theorems, 23 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BallBetaIntegral` | 54 | Unit-Ball Euler Beta Integrals, Torsion Function, and Radial Power Barriers |
| `CollarBarrier` | 6 | Collar Barrier Calculus and Boundary-Strip Integrability |
| `CollarHardy` | 2 | Boundary-Distance `L²` Hardy Inequality on `W^{1,2}_0(Ω)` |
| `DirichletGreen` | 26 | Dirichlet Green Function, Positivity, Orthogonal Invariance, and Boundary-Strip Bounds |
| `DirichletGreenBounds` | 6 | Collar Superharmonic Barriers, Planar Reflection, and Boundary Estimates |
| `DirichletGreenComparison` | 2 | Comparison Principle for the Dirichlet Green Operator |
| `DirichletGreenGradient` | 2 | Kelvin Boundary Decay and Gradient Estimates for the Dirichlet Green Kernel |
| `DirichletGreenRepresentation` | 2 | Green Representation Formula and Unit-Ball Torsion |
| `DirichletGreenSymmetry` | 11 | Mollified Dirichlet Green Kernel and Kernel Symmetry |
| `DistanceCollar` | 31 | Bounded `C²` Domains, Inward Unit Normals, Distance Blow-Up, and Collar Functions |
| `FundamentalSolution` | 36 | Unified Fundamental Solution and Critical Newtonian Potential Regularity |
| `GreenCollarCutoff` | 24 | Boundary-Collar Cutoffs, Strip Volume Bounds, and Green's Identities |
| `GreenKernelKelvin` | 3 | Radial Power Integrability and Boundary-Weighted Kelvin Kernel Bounds |
| `PlanarGreenGradient` | 1 | Two-Dimensional Gradient Estimates for the Dirichlet Green Kernel |
| `SingularPoisson` | 1 | Singular Dirichlet Poisson Solvability, Weight Sandwich, and Weighted $L^1 \to W_0^{1,p}$ Bounds |
| `WeightedGreenBounds` | 22 | Boundary-Distance Weight Profiles and Non-Critical Green Potential Bounds |

### Unit-Ball Euler Beta Integrals, Torsion Function, and Radial Power Barriers

`PaperLib.Analysis.BoundaryGreen.BallBetaIntegral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BoundaryGreen/BallBetaIntegral.lean) · 54 public theorems · 3 definitions · 778 lines

This module develops explicit radial integration and barrier calculus on the Euclidean unit ball `B_1(0) ⊂ ℝ^N` (`EuclideanSpace ℝ (Fin N)`):

1. **Unit-ball radial Euler Beta integrals**: the sharp integrability criterion (`α > -1`) and exact Beta-function formula for `∫_{B_1(0)} (1 - ‖x‖ ^ 2) ^ α dx`, together with evaluation of `B(1 / 2, 2) = 4 / 3` and antitone monotonicity of `ProbabilityTheory.beta` in either argument.
2. **Unit-ball and radius-`R` torsion functions**: `TauCeti.PDE.ballTorsion` and `TauCeti.PDE.ballTorsionRadius`, their smoothness, positivity, boundary vanishing, exact pointwise PDE `-Δ w = 1`, weighted unit-ball singular integrals, and scale-explicit integral ratios.
3. **Radial power barrier profiles**: `TauCeti.PDE.ballPowerProfile` (`x ↦ κ * (1 - ‖x‖ ^ 2) ^ γ`), orthogonal invariance, interior `C^∞` smoothness, global continuity and sharp `γ`-Hölder regularity on `closedBall 0 1` for `γ ∈ (0, 1)`, two-sided comparison with `(Metric.boundaryDist (ball 0 1) x) ^ γ`, the exact pointwise Laplacian decomposition on `ball 0 1`, its specialization at `γ = 2 / 3`, and boundedness of `|Δ v|` on compact interior balls `closedBall 0 r` (`0 ≤ r < 1`).

**Main declarations**

- `TauCeti.PDE.integrableOn_unitBall_one_sub_norm_sq_rpow_iff`, `TauCeti.PDE.integrableOn_unitBall_one_sub_norm_sq_rpow`, `TauCeti.PDE.not_integrableOn_unitBall_inv_one_sub_norm_sq`, `TauCeti.PDE.setIntegral_unitBall_one_sub_norm_sq_rpow`: sharp integrability threshold and exact Euler Beta integral of `(1 - ‖x‖ ^ 2) ^ α` on `B_1(0)`.
- `TauCeti.PDE.beta_one_half_two`, `TauCeti.PDE.beta_anti_right`, `TauCeti.PDE.beta_anti_left`, `TauCeti.PDE.four_div_three_le_beta_one_half_two_sub_two_mul`: `B(1 / 2, 2) = 4 / 3`, monotonicity of the Beta function, and uniform `4 / 3` lower bound on `[0, 2 / 3]`.
- `TauCeti.PDE.ballTorsion`, `TauCeti.PDE.ballTorsionRadius`, `TauCeti.PDE.neg_laplacian_ballTorsion`, `TauCeti.PDE.neg_laplacian_ballTorsionRadius`, `TauCeti.PDE.integrableOn_unitBall_ballTorsion_div_sq_iff`, `TauCeti.PDE.setIntegral_unitBall_ballTorsion_div_sq`, `TauCeti.PDE.setIntegral_unitBall_mul_rpow_div_ballTorsion_div_sq`: Euclidean ball torsion function, `-Δ w = 1`, and weighted Beta integral identities.
- `TauCeti.PDE.ballPowerProfile`, `TauCeti.PDE.contDiffOn_ballPowerProfile`, `TauCeti.PDE.continuousOn_ballPowerProfile`, `TauCeti.PDE.holderOnWith_ballPowerProfile`, `TauCeti.PDE.ballPowerProfile_bounds_boundaryDist`, `TauCeti.PDE.neg_laplacian_ballPowerProfile`, `TauCeti.PDE.neg_laplacian_ballPowerProfile_two_thirds`, `TauCeti.PDE.le_neg_laplacian_ballPowerProfile_two_thirds`, `TauCeti.PDE.abs_laplacian_ballPowerProfile_le_of_mem_closedBall`, `TauCeti.PDE.bddAbove_abs_laplacian_ballPowerProfile_closedBall`, `TauCeti.PDE.exists_abs_laplacian_ballPowerProfile_le_closedBall`: radial boundary-power barrier profile, global `C^{0, γ}` regularity, boundary-distance bounds, pointwise Laplacian formula, `γ = 2 / 3` barrier estimate, and interior Laplacian bounds.

**Sources**: [Widman 1967](https://doi.org/10.7146/math.scand.a-10841), *Inequalities for the Green Function and Boundary Continuity of the Gradient of Solutions of Elliptic Differential Equations*; [Grüter & Widman 1982](https://doi.org/10.1007/bf01166225), *The Green function for uniformly elliptic equations*; [Axler, Bourdon & Ramey 1992](https://doi.org/10.1007/978-1-4757-8137-3), *Harmonic Function Theory*; [Armitage & Gardiner 2001](https://doi.org/10.1007/978-1-4471-0233-5), *Classical Potential Theory*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*


### Collar Barrier Calculus and Boundary-Strip Integrability

`PaperLib.Analysis.BoundaryGreen.CollarBarrier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BoundaryGreen/CollarBarrier.lean) · 6 public theorems · 1 definitions · 1,098 lines

This module develops two foundational analytic estimates on bounded `C²` domains `Ω ⊆ ℝ^N` (`EuclideanSpace ℝ (Fin N)`, `1 ≤ N`):

1. **Elliptic collar barrier calculus**: power barriers `ρ_tilde(x) ^ τ` (`0 < τ < 2`, `τ ≠ 1`, superharmonic for `0 < τ < 1` and subharmonic for `1 < τ < 2`) and logarithmic barriers `ρ_tilde(x) * log (1 / ρ_tilde(x))` built from a `C²` collar defining function `ρ_tilde`, with two-sided `-Δ` bounds comparable to `(Metric.boundaryDist Ω x) ^ (τ - 2)` and `(Metric.boundaryDist Ω x)⁻¹` on a boundary strip.
2. **Linear boundary-strip volume bound and distance integrability**: `O(δ)` Lebesgue volume bound `volume.real (Metric.boundaryStrip Ω δ) ≤ C_strip * δ`, sharp integrability of `(Metric.boundaryDist Ω x) ^ α` for `α > -1` (with `1D` sharpness witness for `α ≤ -1`), and integrability of `|Real.log (Metric.boundaryDist Ω x)|` on `Ω`.

**Main declarations**

- `TauCeti.PDE.IsC2Domain.exists_collar_rpow_barrier`: two-sided `-Δ (ρ_tilde ^ τ)` barrier bounds on a boundary strip for `0 < τ < 2`, `τ ≠ 1`.
- `TauCeti.PDE.IsC2Domain.exists_collar_log_barrier`: two-sided `-Δ (ρ_tilde * log (1 / ρ_tilde))` supersolution barrier bounds on a boundary strip.
- `TauCeti.PDE.IsC2Domain.exists_volume_real_boundaryStrip_le`: linear boundary-strip volume bound `volume.real (Metric.boundaryStrip Ω δ) ≤ C_strip * δ` for all `δ > 0`.
- `TauCeti.PDE.IsC2Domain.integrableOn_boundaryDist_rpow`: `IntegrableOn` of `(Metric.boundaryDist Ω x) ^ α` on `Ω` for `α > -1`.
- `TauCeti.PDE.not_integrableOn_Ioo_zero_one_boundaryDist_rpow`: `1D` non-integrability witness for `α ≤ -1`.
- `TauCeti.PDE.IsC2Domain.integrableOn_abs_log_boundaryDist`: `IntegrableOn` of `|Real.log (Metric.boundaryDist Ω x)|` on `Ω`.

**Sources**: [Widman 1967](https://doi.org/10.7146/math.scand.a-10841), *Inequalities for the Green Function and Boundary Continuity of the Gradient of Solutions of Elliptic Differential Equations*; [Crandall, Rabinowitz & Tartar 1977](https://doi.org/10.1080/03605307708820029), *On a Dirichlet problem with a singular nonlinearity*; [Lazer & McKenna 1991](https://doi.org/10.1090/s0002-9939-1991-1037213-9), *On a Singular Nonlinear Elliptic Boundary-Value Problem*; [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Armitage & Gardiner 2001](https://doi.org/10.1007/978-1-4471-0233-5), *Classical Potential Theory*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*


### Boundary-Distance `L²` Hardy Inequality on `W^{1,2}_0(Ω)`

`PaperLib.Analysis.BoundaryGreen.CollarHardy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BoundaryGreen/CollarHardy.lean) · 2 public theorems · 1 definitions · 1,298 lines

This module proves the boundary-distance `L²` Hardy inequality on `W^{1,2}_0(Ω)` for every bounded `C²` domain `Ω ⊆ ℝ^N` (`EuclideanSpace ℝ (Fin N)`, `1 ≤ N`), together with the failure of `IntegrableOn (fun x ↦ (1 / Metric.boundaryDist Ω x) ^ 2) Ω volume` without zero boundary trace:

- `TauCeti.PDE.IsC2Domain.exists_boundary_hardy_w1p0`: there exists `C_H > 0` such that `∫ x in Ω, (TauCeti.W1p.value u x / Metric.boundaryDist Ω x) ^ 2 ≤` `C_H * ∫ x in Ω, ‖TauCeti.W1p.gradient u x‖ ^ 2` for every `u ∈ TauCeti.w1p0Submodule volume Omega 2`.
- `TauCeti.PDE.IsC2Domain.not_integrableOn_inv_boundaryDist_sq`: failure of `1 / (Metric.boundaryDist Ω x) ^ 2 ∈ L¹(Ω)` for constant functions.

**Public declarations** (extracted from source; the module docstring lists none)

`IsC2Domain.exists_boundary_hardy_w1p0`, `IsC2Domain.not_integrableOn_inv_boundaryDist_sq`

**Sources**: [Marcus, Mizel & Pinchover 1998](https://doi.org/10.1090/s0002-9947-98-02122-9), *On the best constant for Hardy's inequality in Rn*; [Davies 1999](https://doi.org/10.1007/978-3-0348-8672-7_5), *A review of Hardy inequalities*; [Maz'ya 2011](https://doi.org/10.1007/978-3-642-15564-2), *Sobolev Spaces*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*


### Dirichlet Green Function, Positivity, Orthogonal Invariance, and Boundary-Strip Bounds

`PaperLib.Analysis.BoundaryGreen.DirichletGreen` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BoundaryGreen/DirichletGreen.lean) · 26 public theorems · 3 definitions · 1,042 lines

Flags: 2 formalization caveats

This module constructs the Dirichlet Green function $G_\Omega(x, y)$ and Green potential operator $\mathcal{G}_\Omega f(x) = \int_\Omega G_\Omega(x, y)\,f(y)\,dy$ on any bounded $C^2$ domain $\Omega \subset \mathbb{R}^N$ ($N \ge 1$) via Perron's method, and establishes:

1. Harmonicity of the boundary corrector $h^x$, global continuity up to $\overline{\Omega}$, and exact matching $h^x(z) = \Gamma_N(x - z)$ on $\partial\Omega$.
2. Linear boundary decay $|v(x)| \le C\,\mathrm{dist}(x, \partial\Omega)$ for harmonic functions vanishing on $\partial\Omega$.
3. Nonnegativity $G_\Omega(x, y) \ge 0$, strict positivity $G_\Omega(x, y) > 0$ on connected components of $\Omega$, strict positivity of $\mathcal{G}_\Omega f$ for positive continuous $f$, orthogonal invariance on the unit ball $B_1(0)$, and boundary-strip decay and gradient bounds for $G_\Omega(x, \cdot)$.

**Main declarations**

- `TauCeti.PDE.boundaryGreenCorrector`, `TauCeti.PDE.boundaryGreenKernel`, `TauCeti.PDE.dirichletGreenOp`: harmonic corrector, Dirichlet Green kernel, and Green potential operator on $\Omega \subseteq \mathbb{R}^N$.
- `TauCeti.PDE.harmonicOnNhd_boundaryGreenCorrector`, `TauCeti.PDE.continuousOn_boundaryGreenCorrector`, `TauCeti.PDE.boundaryGreenCorrector_eq_of_mem_frontier`: interior harmonicity and continuous boundary matching of the corrector on bounded $C^2$ domains.
- `TauCeti.PDE.IsC2Domain.exists_linear_boundary_bound_of_harmonicOnNhd`: linear boundary decay $|v(x)| \le C\,\mathrm{dist}(x, \partial\Omega)$ for harmonic functions vanishing on $\partial\Omega$.
- `TauCeti.PDE.boundaryGreenKernel_nonneg`, `TauCeti.PDE.boundaryGreenKernel_pos_of_same_component`, `TauCeti.PDE.boundaryGreenKernel_pos_of_connected`, `TauCeti.PDE.dirichletGreenOp_pos_of_continuousOn_pos`: nonnegativity and strict positivity of the Dirichlet Green kernel and operator.
- `TauCeti.PDE.boundaryGreenKernel_ball_map_linearIsometryEquiv`, `TauCeti.PDE.dirichletGreenOp_ball_map_linearIsometryEquiv`: orthogonal invariance of the unit-ball Dirichlet Green kernel and operator.
- `TauCeti.PDE.IsC2Domain.exists_linear_boundary_and_grad_bound_boundaryGreenKernel`: interior boundary-strip linear decay and gradient bound for $G_\Omega(x, \cdot)$.

**Sources**: [Widman 1967](https://doi.org/10.7146/math.scand.a-10841), *Inequalities for the Green Function and Boundary Continuity of the Gradient of Solutions of Elliptic Differential Equations*; [Grüter & Widman 1982](https://doi.org/10.1007/bf01166225), *The Green function for uniformly elliptic equations*; [Zhao 1986](https://doi.org/10.1016/s0022-247x(86)80001-4), *Green function for Schrödinger operator and conditioned Feynman-Kac gauge*; [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Armitage & Gardiner 2001](https://doi.org/10.1007/978-1-4471-0233-5), *Classical Potential Theory*; [Helms 2014](https://doi.org/10.1007/978-1-4471-6422-7), *Potential Theory*


### Collar Superharmonic Barriers, Planar Reflection, and Boundary Estimates

`PaperLib.Analysis.BoundaryGreen.DirichletGreenBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BoundaryGreen/DirichletGreenBounds.lean) · 6 public theorems · 0 definitions · 1,469 lines

This module constructs the `C²` collar superharmonic barriers, local collar barrier comparison estimates, 1D affine boundary decay bound, and 2D boundary-reflection Green kernel upper bound on bounded `C²` domains `Ω ⊆ ℝ^N` (`1 ≤ N`):

1. `TauCeti.PDE.exists_boundaryGreenKernel_le_fundamentalSolution_add` and `TauCeti.PDE.exists_boundaryGreenKernel_interior_bounds`: global interior fundamental-solution upper bounds for `G_Ω(x, y)`.
2. `TauCeti.PDE.boundaryGreenKernel_one_le_boundaryDist`: linear boundary decay `G_Ω(x, y) ≤ dist(y, ∂Ω)` in dimension `N = 1`.
3. `TauCeti.PDE.IsC2Domain.exists_superharmonic_collar_barrier` and `TauCeti.PDE.IsC2Domain.exists_collar_barrier_bound`: scale-adapted quadratic-plus-collar superharmonic barriers and local boundary-strip comparison bounds.
4. `TauCeti.PDE.IsC2Domain.exists_boundaryGreenKernel_two_reflection_bound`: planar boundary reflection upper bound for `N = 2` near `∂Ω`.

**Main declarations**

- `TauCeti.PDE.exists_boundaryGreenKernel_le_fundamentalSolution_add`
- `TauCeti.PDE.exists_boundaryGreenKernel_interior_bounds`
- `TauCeti.PDE.boundaryGreenKernel_one_le_boundaryDist`
- `TauCeti.PDE.IsC2Domain.exists_superharmonic_collar_barrier`
- `TauCeti.PDE.IsC2Domain.exists_collar_barrier_bound`
- `TauCeti.PDE.IsC2Domain.exists_boundaryGreenKernel_two_reflection_bound`

**Sources**: [Widman 1967](https://doi.org/10.7146/math.scand.a-10841), *Inequalities for the Green Function and Boundary Continuity of the Gradient of Solutions of Elliptic Differential Equations*; [Grüter & Widman 1982](https://doi.org/10.1007/bf01166225), *The Green function for uniformly elliptic equations*; [Zhao 1986](https://doi.org/10.1016/s0022-247x(86)80001-4), *Green function for Schrödinger operator and conditioned Feynman-Kac gauge*; [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Armitage & Gardiner 2001](https://doi.org/10.1007/978-1-4471-0233-5), *Classical Potential Theory*; [Helms 2014](https://doi.org/10.1007/978-1-4471-6422-7), *Potential Theory*


### Comparison Principle for the Dirichlet Green Operator

`PaperLib.Analysis.BoundaryGreen.DirichletGreenComparison` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BoundaryGreen/DirichletGreenComparison.lean) · 2 public theorems · 1 definitions · 1,280 lines

This module establishes the one-sided comparison principle for the Dirichlet Green potential operator $\mathcal{G}_\Omega$ on bounded $C^2$ domains $\Omega \subset \mathbb{R}^N$ ($N \ge 1$): if $u \in C^2(\Omega) \cap C(\overline{\Omega})$ satisfies $u \le 0$ on $\partial\Omega$ and $-\Delta u \le f$ on $\Omega$ with $y \mapsto G_\Omega(x, y) f(y) \in L^1(\Omega)$, then $u(x) \le \mathcal{G}_\Omega f(x)$ on $\overline{\Omega}$, together with the dual supersolution inequality.

**Main declarations**

- `TauCeti.PDE.le_dirichletGreenOp_of_sub_laplacian`: subsolution comparison $u(x) \le \mathcal{G}_\Omega f(x)$ on $\overline{\Omega}$ when $u \le 0$ on $\partial\Omega$ and $-\Delta u \le f$ on $\Omega$.
- `TauCeti.PDE.dirichletGreenOp_le_of_super_laplacian`: dual supersolution inequality $\mathcal{G}_\Omega f(x) \le u(x)$ on $\overline{\Omega}$ when $u \ge 0$ on $\partial\Omega$ and $f \le -\Delta u$ on $\Omega$.

**Sources**: [Grüter & Widman 1982](https://doi.org/10.1007/bf01166225), *The Green function for uniformly elliptic equations*; [Widman 1967](https://doi.org/10.7146/math.scand.a-10841), *Inequalities for the Green Function and Boundary Continuity of the Gradient of Solutions of Elliptic Differential Equations*; [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Armitage & Gardiner 2001](https://doi.org/10.1007/978-1-4471-0233-5), *Classical Potential Theory*


### Kelvin Boundary Decay and Gradient Estimates for the Dirichlet Green Kernel

`PaperLib.Analysis.BoundaryGreen.DirichletGreenGradient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BoundaryGreen/DirichletGreenGradient.lean) · 2 public theorems · 0 definitions · 1,204 lines

This module establishes the global pointwise boundary decay bounds and sharp interior-to-boundary gradient estimates for the Dirichlet Green kernel `boundaryGreenKernel N Ω` on any bounded `C²` domain `Ω ⊆ ℝ^N` (`1 ≤ N`):

1. `TauCeti.PDE.IsC2Domain.exists_boundaryGreenKernel_kelvin_bound`:
- for `N = 1`: `G_Ω(x, y) ≤ C₀ * dist(y, ∂Ω)` (and `≤ C₀ * dist(x, ∂Ω)` by symmetry) and `G_Ω(x, y) ≤ C₀`;
- for `N = 2`: `G_Ω(x, y) ≤ C₀ * log(2 + diam(Ω) / ‖x - y‖)` and, whenever `dist(y, ∂Ω) ≤ 2 * ‖x - y‖`, `G_Ω(x, y) ≤ 3 * C₀ * (dist(y, ∂Ω) / ‖x - y‖)`;
- for `3 ≤ N`: `G_Ω(x, y) ≤ C₀ * min (‖x - y‖ ^ (2 - N)) (dist(y, ∂Ω) * ‖x - y‖ ^ (1 - N))`.
2. `TauCeti.PDE.IsC2Domain.exists_boundaryGreenKernel_gradient_bound`:
- Fréchet differentiability of `z ↦ G_Ω(z, y)` at every `x ∈ Ω \ {y}`,
- `‖fderiv ℝ (fun z ↦ G_Ω(z, y)) x‖ ≤` `C₁ * min (‖x - y‖ ^ (1 - N)) (dist(y, ∂Ω) * ‖x - y‖ ^ (-N))`,
- and the interpolated bound `‖fderiv ℝ (fun z ↦ G_Ω(z, y)) x‖ ≤ C₁ * dist(y, ∂Ω) ^ (1 - β') / ‖x - y‖ ^ (N - β')` for every `β' ∈ (0, 1)`.

**Main declarations**

- `TauCeti.PDE.IsC2Domain.exists_boundaryGreenKernel_kelvin_bound`
- `TauCeti.PDE.IsC2Domain.exists_boundaryGreenKernel_gradient_bound`

**Sources**: [Widman 1967](https://doi.org/10.7146/math.scand.a-10841), *Inequalities for the Green Function and Boundary Continuity of the Gradient of Solutions of Elliptic Differential Equations*; [Grüter & Widman 1982](https://doi.org/10.1007/bf01166225), *The Green function for uniformly elliptic equations*; [Zhao 1986](https://doi.org/10.1016/s0022-247x(86)80001-4), *Green function for Schrödinger operator and conditioned Feynman-Kac gauge*; [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Armitage & Gardiner 2001](https://doi.org/10.1007/978-1-4471-0233-5), *Classical Potential Theory*; [Helms 2014](https://doi.org/10.1007/978-1-4471-6422-7), *Potential Theory*


### Green Representation Formula and Unit-Ball Torsion

`PaperLib.Analysis.BoundaryGreen.DirichletGreenRepresentation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BoundaryGreen/DirichletGreenRepresentation.lean) · 2 public theorems · 0 definitions · 1,481 lines

This module establishes the Green representation formula $u(x) = \mathcal{G}_\Omega(-\Delta u)(x)$ and the exact unit-ball torsion identity $\mathcal{G}_{B_1(0)} 1 = w_0$ on bounded $C^2$ domains $\Omega \subset \mathbb{R}^N$ ($N \ge 1$).

**Main declarations**

- `TauCeti.PDE.dirichletGreenOp_neg_laplacian_eq`: Green representation formula $u(x) = \mathcal{G}_\Omega(-\Delta u)(x)$ for $u \in C^2(\Omega) \cap C(\overline{\Omega})$ vanishing on $\partial\Omega$ with either $-\Delta u \ge 0$ on $\Omega$ or $\rho\,\Delta u \in L^1(\Omega)$.
- `TauCeti.PDE.dirichletGreenOp_unitBall_one`: unit-ball Green potential evaluation $\mathcal{G}_{B_1(0)} 1 = w_0$.

**Sources**: [Grüter & Widman 1982](https://doi.org/10.1007/bf01166225), *The Green function for uniformly elliptic equations*; [Widman 1967](https://doi.org/10.7146/math.scand.a-10841), *Inequalities for the Green Function and Boundary Continuity of the Gradient of Solutions of Elliptic Differential Equations*; [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Armitage & Gardiner 2001](https://doi.org/10.1007/978-1-4471-0233-5), *Classical Potential Theory*


### Mollified Dirichlet Green Kernel and Kernel Symmetry

`PaperLib.Analysis.BoundaryGreen.DirichletGreenSymmetry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BoundaryGreen/DirichletGreenSymmetry.lean) · 11 public theorems · 2 definitions · 1,039 lines

This module constructs the radial mollification `mollifiedFundSol` of the fundamental solution $\Gamma_N$ and the mollified Dirichlet Green function $G_{\Omega, \varepsilon}(x, y) = (\Gamma_N * \eta_\varepsilon)(x - y) - h^x(y)$ on bounded $C^2$ domains $\Omega \subset \mathbb{R}^N$ ($N \ge 1$), establishing exterior agreement with $G_\Omega(x, y)$, nonnegativity, near-pole domination, and symmetry $G_\Omega(x, y) = G_\Omega(y, x)$.

**Main declarations**

- `TauCeti.PDE.mollifiedFundSol`, `TauCeti.PDE.contDiff_mollifiedFundSol`, `TauCeti.PDE.laplacian_mollifiedFundSol`, `TauCeti.PDE.mollifiedFundSol_eq_fundamentalSolution_of_lt_norm`, `TauCeti.PDE.abs_mollifiedFundSol_le`: smooth radial mollification of $\Gamma_N$.
- `TauCeti.PDE.mollifiedGreen`, `TauCeti.PDE.contDiffOn_mollifiedGreen`, `TauCeti.PDE.continuousOn_mollifiedGreen`, `TauCeti.PDE.mollifiedGreen_eq_boundaryGreenKernel_of_lt_dist`, `TauCeti.PDE.mollifiedGreen_eq_zero_of_mem_frontier`, `TauCeti.PDE.laplacian_mollifiedGreen`, `TauCeti.PDE.mollifiedGreen_nonneg`: regularized Dirichlet Green kernel $G_{\Omega, \varepsilon}$.
- `TauCeti.PDE.boundaryGreenKernel_symm`: symmetry $G_\Omega(x, y) = G_\Omega(y, x)$.

**Sources**: [Grüter & Widman 1982](https://doi.org/10.1007/bf01166225), *The Green function for uniformly elliptic equations*; [Widman 1967](https://doi.org/10.7146/math.scand.a-10841), *Inequalities for the Green Function and Boundary Continuity of the Gradient of Solutions of Elliptic Differential Equations*; [Armitage & Gardiner 2001](https://doi.org/10.1007/978-1-4471-0233-5), *Classical Potential Theory*; [Helms 2014](https://doi.org/10.1007/978-1-4471-6422-7), *Potential Theory*; [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*


### Bounded `C²` Domains, Inward Unit Normals, Distance Blow-Up, and Collar Functions

`PaperLib.Analysis.BoundaryGreen.DistanceCollar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BoundaryGreen/DistanceCollar.lean) · 31 public theorems · 3 definitions · 1,415 lines

This module develops geometric, first-order normal, blow-up, and `C²` collar-defining-function foundations on bounded domains `Ω ⊆ ℝ^N` (`EuclideanSpace ℝ (Fin N)`, `1 ≤ N`):

1. **Bounded `C²` domains (`PaperLib.PDE.IsC2Domain`)**: local `C²` boundary-flattening diffeomorphism charts, equivalence with `C^{2,0}` domains (`IsC2AlphaDomain`), inclusion in `C^{1,1}` and `C¹` domains, topological regularity (`interior (closure Ω) = Ω`, `frontier (closure Ω) = frontier Ω`, nonempty frontier for bounded `C¹` domains), and positive/negative geometric witnesses (balls, `1D` intervals, `Set.univ`, and `∅`).
2. **Canonical inward unit normal (`PaperLib.PDE.c1InnerNormal`)**: negation of the canonical outward unit normal `c1OutwardNormal` on `C¹` domains, unit norm and continuity on `frontier Ω`, chart representation, and explicit computation on Euclidean balls.
3. **Boundary distance blow-up (`PaperLib.PDE.tendsto_infDist_compl_rescaled_of_isC1Domain`)**: rescaled boundary distance limit along sequences approaching a boundary point of a bounded `C¹` domain.
4. **`C²` collar defining functions (`PaperLib.PDE.IsC2Domain.exists_collarDefiningFunction`)**: existence of a `C²` function `ρ_tilde` on an open neighborhood `W` of `frontier Ω` vanishing on `frontier Ω` that is two-sidedly comparable to `Metric.boundaryDist Ω` with uniform gradient and Laplacian bounds on a boundary strip `Metric.boundaryStrip Ω δ₀`.

**Main definitions**

- `PaperLib.PDE.IsC2Domain`, `PaperLib.PDE.isC2Domain_def`, `PaperLib.PDE.isC2Domain_iff`: bounded nonempty open domains in `ℝ^N` (`1 ≤ N`) admitting local `C²` boundary-flattening diffeomorphisms at every boundary point.
- `PaperLib.PDE.c1InnerNormal`, `PaperLib.PDE.c1InnerNormal_def`, `PaperLib.PDE.c1InnerNormal_apply`: canonical inward unit normal field on `C¹` domains.

**Main results**

- `PaperLib.PDE.isC2Domain_iff_isC2AlphaDomain_zero`, `PaperLib.PDE.IsC2Domain.isC2AlphaDomain_zero`, `PaperLib.PDE.IsC2AlphaDomain.isC2Domain`, `PaperLib.PDE.IsC2Domain.isC11Domain`, `PaperLib.PDE.IsC2Domain.isC1Domain`: regularity hierarchy bridges for bounded `C²` domains.
- `PaperLib.PDE.IsC2Domain.isOpen`, `PaperLib.PDE.IsC2Domain.isBounded`, `PaperLib.PDE.IsC2Domain.nonempty`, `PaperLib.PDE.IsC2Domain.isCompact_closure`, `PaperLib.PDE.IsC2Domain.isCompact_frontier`, `PaperLib.PDE.isC1Domain_frontier_nonempty`, `PaperLib.PDE.IsC2Domain.frontier_nonempty`, `PaperLib.PDE.IsC2Domain.ne_univ`, `PaperLib.PDE.IsC2Domain.compl_nonempty`, `PaperLib.PDE.IsC2Domain.interior_closure_eq`, `PaperLib.PDE.IsC2Domain.frontier_closure_eq`: topological regularity and nonemptiness of the boundary for bounded `C¹` and `C²` domains.
- `PaperLib.PDE.isC2Domain_ball`, `PaperLib.PDE.isC2Domain_unitBall`, `PaperLib.PDE.isC2Domain_Ioo_oneDim`, `PaperLib.PDE.not_isC2Domain_univ`, `PaperLib.PDE.not_isC2Domain_empty`: positive and negative geometric witnesses.
- `PaperLib.PDE.norm_c1InnerNormal`, `PaperLib.PDE.continuousOn_c1InnerNormal`, `PaperLib.PDE.c1InnerNormal_eq_of_chart`, `PaperLib.PDE.c1InnerNormal_ball`: unit norm, continuity, chart independence, and ball evaluation for `PaperLib.PDE.c1InnerNormal`.
- `PaperLib.PDE.tendsto_infDist_compl_rescaled_of_isC1Domain`: rescaled boundary distance blow-up limit along sequences approaching a boundary point of a bounded `C¹` domain.
- `PaperLib.PDE.IsC2Domain.exists_collarDefiningFunction`: existence of globally controlled `C²` collar defining functions on bounded `C²` domains.

**Sources**: [Widman 1967](https://doi.org/10.7146/math.scand.a-10841), *Inequalities for the Green Function and Boundary Continuity of the Gradient of Solutions of Elliptic Differential Equations*; [Marcus, Mizel & Pinchover 1998](https://doi.org/10.1090/s0002-9947-98-02122-9), *On the best constant for Hardy's inequality in Rn*; [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Foote 1984](https://doi.org/10.1090/s0002-9939-1984-0749908-9), *Regularity of the distance function*; [Maz'ya 2011](https://doi.org/10.1007/978-3-642-15564-2), *Sobolev Spaces*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Grisvard 2011](https://doi.org/10.1137/1.9781611972030), *Elliptic Problems in Nonsmooth Domains*


### Unified Fundamental Solution and Critical Newtonian Potential Regularity

`PaperLib.Analysis.BoundaryGreen.FundamentalSolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BoundaryGreen/FundamentalSolution.lean) · 36 public theorems · 4 definitions · 1,447 lines

Flags: 1 formalization caveat

This module defines the Newtonian fundamental solution `Γ_N` of `-Δ` uniformly across all dimensions `N ≥ 1` on `EuclideanSpace ℝ (Fin N)` together with its Newtonian convolution potential `Γ_N ⋆ g`, and establishes:

1. Orthogonal invariance, local integrability, smooth punctured regularity, explicit gradient, and punctured harmonicity in every dimension `N ≥ 1`.
2. The distributional fundamental-solution identity `-Δ Γ_N = δ_0` (and its translated-pole form) against `C_c^2(ℝ^N)` test functions in every dimension `N ≥ 1`.
3. Critical `L^{3 N / 4}_c(ℝ^N) → C^{0, 2 / 3}(ℝ^N)` global Hölder regularity and the distributional Poisson identity `-Δ(Γ_N ⋆ g) = g` for `N ≥ 2`.
4. Global `L^1_c(ℝ^1) → C^1(ℝ^1)` regularity, explicit sign-kernel Fréchet derivative, uniform Lipschitz gradient bound, and the distributional Poisson identity `-Δ(Γ_1 ⋆ g) = g` for `N = 1`.

**Main declarations**

- `TauCeti.PDE.fundamentalSolution`, `TauCeti.PDE.newtonianPotential`: unified Newtonian fundamental solution `Γ_N` and potential `Γ_N ⋆ g` on `ℝ^N`.
- `TauCeti.PDE.locallyIntegrable_fundamentalSolution`, `TauCeti.PDE.contDiffOn_fundamentalSolution_compl_zero`, `TauCeti.PDE.gradient_fundamentalSolution`, `TauCeti.PDE.norm_gradient_fundamentalSolution`, `TauCeti.PDE.norm_fderiv_fundamentalSolution`, `TauCeti.PDE.harmonicOnNhd_fundamentalSolution_compl_zero`, `TauCeti.PDE.laplacian_fundamentalSolution`: punctured smoothness, gradient formula, harmonicity, and local integrability for `1 ≤ N`.
- `TauCeti.PDE.integrable_fundamentalSolution_mul_laplacian`, `TauCeti.PDE.integral_fundamentalSolution_mul_neg_laplacian`, `TauCeti.PDE.integrable_fundamentalSolution_sub_mul_laplacian`, `TauCeti.PDE.integral_fundamentalSolution_sub_mul_neg_laplacian`: distributional fundamental-solution identity `-Δ Γ_N = δ_0` and translated-pole identity.
- `TauCeti.PDE.exists_holderWith_newtonianPotential_two_thirds`: global `C^{0, 2 / 3}` Hölder continuity and distributional Poisson equation for `2 ≤ N` and `g ∈ L^{3 N / 4}_c(ℝ^N)`.
- `TauCeti.PDE.integrable_fundamentalSolution_one_sub_mul`, `TauCeti.PDE.contDiff_newtonianPotential_one`, `TauCeti.PDE.fderiv_newtonianPotential_one_apply`, `TauCeti.PDE.norm_fderiv_newtonianPotential_one_le`, `TauCeti.PDE.lipschitzWith_newtonianPotential_one`, `TauCeti.PDE.integrable_newtonianPotential_one_mul_laplacian`, `TauCeti.PDE.integral_newtonianPotential_one_mul_neg_laplacian`: global `C^1` regularity, explicit derivative, Lipschitz bound, and distributional Poisson equation for `N = 1` and `g ∈ L^1_c(ℝ^1)`.

**Sources**: [Grüter & Widman 1982](https://doi.org/10.1007/bf01166225), *The Green function for uniformly elliptic equations*; [Widman 1967](https://doi.org/10.7146/math.scand.a-10841), *Inequalities for the Green Function and Boundary Continuity of the Gradient of Solutions of Elliptic Differential Equations*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Axler, Bourdon & Ramey 1992](https://doi.org/10.1007/978-1-4757-8137-3), *Harmonic Function Theory*


### Boundary-Collar Cutoffs, Strip Volume Bounds, and Green's Identities

`PaperLib.Analysis.BoundaryGreen.GreenCollarCutoff` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BoundaryGreen/GreenCollarCutoff.lean) · 24 public theorems · 2 definitions · 1,208 lines

This module provides four foundational analytical tools on bounded `C²` domains `Ω ⊆ ℝ^N` (`EuclideanSpace ℝ (Fin N)`, `1 ≤ N`) used in the construction and regularity theory of the Dirichlet Green function:

1. **Interior and boundary-strip harmonic gradient bounds**: `TauCeti.PDE.norm_fderiv_harmonicOnNhd_le_of_norm_le` (interior gradient estimate on balls) and `TauCeti.PDE.IsC2Domain.exists_harmonic_grad_bound_of_eq_zero_frontier` (uniform gradient bound on a boundary strip `Metric.boundaryStrip Ω (δ / 2)` for harmonic functions vanishing on `frontier Ω`).
2. **Smooth compactly supported collar cutoffs**: `TauCeti.PDE.IsC2Domain.exists_collar_cutoff` constructs `C²` functions `χ_δ ∈ C_c²(Ω)` equal to `1` outside `Metric.boundaryStrip Ω δ` with `‖Dχ_δ‖ ≤ C_g / δ` and `|Δ χ_δ| ≤ C_Δ / δ²`.
3. **Linear boundary-strip volume bound**: `TauCeti.PDE.IsC2Domain.exists_measureReal_boundaryStrip_le` proves `volume.real (Metric.boundaryStrip Ω δ) ≤ C_s * δ` for `0 < δ ≤ δ₀` via local `C²` boundary-flattening charts and Jacobian determinant estimates.
4. **Green's first and second identities on bounded `C²` domains**: `TauCeti.PDE.IsC2Domain.integral_inner_gradient_eq_neg_integral_mul_laplacian` and `TauCeti.PDE.IsC2Domain.integral_mul_laplacian_eq_integral_laplacian_mul`.

**Main declarations**

- `TauCeti.PDE.norm_fderiv_harmonicOnNhd_le_of_norm_le`
- `TauCeti.PDE.IsC2Domain.exists_harmonic_grad_bound_of_eq_zero_frontier`
- `TauCeti.PDE.IsC2Domain.exists_collar_cutoff`
- `TauCeti.PDE.IsC2Domain.exists_measureReal_boundaryStrip_le`
- `TauCeti.PDE.IsC2Domain.integral_inner_gradient_eq_neg_integral_mul_laplacian`
- `TauCeti.PDE.IsC2Domain.integral_mul_laplacian_eq_integral_laplacian_mul`

**Sources**: [Widman 1967](https://doi.org/10.7146/math.scand.a-10841), *Inequalities for the Green Function and Boundary Continuity of the Gradient of Solutions of Elliptic Differential Equations*; [Grüter & Widman 1982](https://doi.org/10.1007/bf01166225), *The Green function for uniformly elliptic equations*; [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Axler, Bourdon & Ramey 1992](https://doi.org/10.1007/978-1-4757-8137-3), *Harmonic Function Theory*


### Radial Power Integrability and Boundary-Weighted Kelvin Kernel Bounds

`PaperLib.Analysis.BoundaryGreen.GreenKernelKelvin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BoundaryGreen/GreenKernelKelvin.lean) · 3 public theorems · 0 definitions · 248 lines

This module establishes radial power integrability and exact ball integral formulas for $\|v\|^\alpha$ ($\alpha > -N$) on Euclidean balls in $\mathbb{R}^N$ ($N \ge 1$), together with the interpolated boundary-weighted Kelvin bound $$ G_\Omega(x, y) \le C_{\mathrm{ker}}\,\mathrm{dist}(y, \partial\Omega)^{1 - \beta'} \|x - y\|^{\beta' - N} $$ for the Dirichlet Green kernel on a bounded $C^2$ domain $\Omega \subset \mathbb{R}^N$ and any $\beta' \in (0, 1)$.

**Main declarations**

- `TauCeti.PDE.integrableOn_ball_norm_rpow_of_gt_neg_dim`: integrability of `v ↦ ‖v‖ ^ α` on `Metric.ball 0 R` in `ℝ^N` (`1 ≤ N`) for `α > -N`.
- `TauCeti.PDE.setIntegral_ball_norm_rpow_of_gt_neg_dim`: exact spherical-coordinate evaluation of `∫ v in Metric.ball 0 R, ‖v‖ ^ α` in `ℝ^N` (`1 ≤ N`) for `α > -N`.
- `TauCeti.PDE.IsC2Domain.exists_boundaryGreenKernel_kelvin_rpow_bound`: boundary-weighted Kelvin bound $G_\Omega(x, y) \le C_{\mathrm{ker}}\,\rho(y)^{1 - \beta'} \|x - y\|^{\beta' - N}$.

**Sources**: [Widman 1967](https://doi.org/10.7146/math.scand.a-10841), *Inequalities for the Green Function and Boundary Continuity of the Gradient of Solutions of Elliptic Differential Equations*; [Zhao 1986](https://doi.org/10.1016/s0022-247x(86)80001-4), *Green function for Schrödinger operator and conditioned Feynman-Kac gauge*; [Grüter & Widman 1982](https://doi.org/10.1007/bf01166225), *The Green function for uniformly elliptic equations*; [Armitage & Gardiner 2001](https://doi.org/10.1007/978-1-4471-0233-5), *Classical Potential Theory*; [Helms 2014](https://doi.org/10.1007/978-1-4471-6422-7), *Potential Theory*; [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*


### Two-Dimensional Gradient Estimates for the Dirichlet Green Kernel

`PaperLib.Analysis.BoundaryGreen.PlanarGreenGradient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BoundaryGreen/PlanarGreenGradient.lean) · 1 public theorems · 0 definitions · 1,481 lines

This module establishes the interior-to-boundary gradient estimate for the two-dimensional Dirichlet Green kernel `boundaryGreenKernel 2 Ω` on any bounded `C²` domain `Ω ⊆ ℝ²` given its logarithmic and collar Kelvin bounds. It serves as the two-dimensional core for `TauCeti.PDE.IsC2Domain.exists_boundaryGreenKernel_gradient_bound` in `PaperLib.Analysis.BoundaryGreen.DirichletGreenGradient`.

**Main declarations**

- `TauCeti.PDE.IsC2Domain.exists_boundaryGreenKernel_two_gradient_bound`

**Sources**: [Widman 1967](https://doi.org/10.7146/math.scand.a-10841), *Inequalities for the Green Function and Boundary Continuity of the Gradient of Solutions of Elliptic Differential Equations*; [Grüter & Widman 1982](https://doi.org/10.1007/bf01166225), *The Green function for uniformly elliptic equations*; [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Armitage & Gardiner 2001](https://doi.org/10.1007/978-1-4471-0233-5), *Classical Potential Theory*; [Helms 2014](https://doi.org/10.1007/978-1-4471-6422-7), *Potential Theory*


### Singular Dirichlet Poisson Solvability, Weight Sandwich, and Weighted $L^1 \to W_0^{1,p}$ Bounds

`PaperLib.Analysis.BoundaryGreen.SingularPoisson` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BoundaryGreen/SingularPoisson.lean) · 1 public theorems · 2 definitions · 1,102 lines

Establishes the two-sided Dirichlet Green potential weight-profile sandwich on bounded $C^2$ domains $\Omega \subset \mathbb{R}^N$ ($N \ge 1$) for all $\tau \in (0, 2)$: $$ c_\tau^{-1} \varrho_\tau(x) \le \mathcal{G}_\Omega[\rho^{\tau - 2}](x) \le c_\tau \varrho_\tau(x), \qquad x \in \Omega, $$ covering the subcritical regime $0 < \tau < 1$, the critical logarithmic exponent $\tau = 1$, and the supercritical regime $1 < \tau < 2$ (`TauCeti.PDE.IsC2Domain.exists_dirichletGreenOp_rpow_bounds`).

**Main declarations**

- `TauCeti.PDE.IsC2Domain.exists_dirichletGreenOp_rpow_bounds`: two-sided boundary-distance weight sandwich for $\mathcal{G}_\Omega[\rho^{\tau - 2}]$ across all $\tau \in (0, 2)$.

**Sources**: [Crandall, Rabinowitz & Tartar 1977](https://doi.org/10.1080/03605307708820029), *On a Dirichlet problem with a singular nonlinearity*; [Lazer & McKenna 1991](https://doi.org/10.1090/s0002-9939-1991-1037213-9), *On a Singular Nonlinear Elliptic Boundary-Value Problem*; [Widman 1967](https://doi.org/10.7146/math.scand.a-10841), *Inequalities for the Green Function and Boundary Continuity of the Gradient of Solutions of Elliptic Differential Equations*; [Marcus & Véron 2013](https://doi.org/10.1515/9783110305319), *Nonlinear Second Order Elliptic Equations Involving Measures*; [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*


### Boundary-Distance Weight Profiles and Non-Critical Green Potential Bounds

`PaperLib.Analysis.BoundaryGreen.WeightedGreenBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BoundaryGreen/WeightedGreenBounds.lean) · 22 public theorems · 1 definitions · 1,483 lines

Flags: 1 formalization caveat

Defines the boundary-distance weight profile $\varrho_\tau$ (`TauCeti.PDE.powerWeightProfile`) and proves two-sided Dirichlet Green potential bounds on bounded $C^2$ domains $\Omega \subset \mathbb{R}^N$ ($N \ge 1$) for unit forcing (`TauCeti.PDE.IsC2Domain.exists_dirichletGreenOp_one_linear_bounds`) and all non-critical power weights $\tau \in (0, 2) \setminus \{1\}$ (`TauCeti.PDE.IsC2Domain.exists_dirichletGreenOp_rpow_upper_bound_of_ne_one`).

**Public declarations** (extracted from source; the module docstring lists none)

`powerWeightProfile`, `powerWeightProfile_def`, `powerWeightProfile_of_ne_one`, `powerWeightProfile_one_of_pos`, `powerWeightProfile_one_of_nonpos`, `powerWeightProfile_nonneg`, `powerWeightProfile_pos`, `powerWeightProfile_eq_zero_of_notMem`, `mul_log_one_div_le_two_mul_sqrt`, `continuous_powerWeightProfile`, `powerWeightProfile_le_rpow_of_le`, `locallyHolder_boundaryDist_rpow`, `holderOnWith_min_const`, `continuousOn_laplacian_of_contDiffOn`, `exists_classical_poisson_of_bounded_holder`, `integrableOn_boundaryGreenKernel_one`, `integrableOn_boundaryGreenKernel_mul_boundaryDist_rpow`, `integrableOn_boundaryGreenKernel_mul_min_rpow`, `le_on_boundaryStrip_half_of_laplacian_le`, `IsC2Domain.exists_dirichletGreenOp_one_linear_bounds`, `IsC2Domain.exists_dirichletGreenOp_rpow_upper_bound_away_from_frontier`, `neg_laplacian_shifted_log_le`, `IsC2Domain.exists_dirichletGreenOp_rpow_upper_bound_of_ne_one`

**Sources**: [Crandall, Rabinowitz & Tartar 1977](https://doi.org/10.1080/03605307708820029), *On a Dirichlet problem with a singular nonlinearity*; [Lazer & McKenna 1991](https://doi.org/10.1090/s0002-9939-1991-1037213-9), *On a Singular Nonlinear Elliptic Boundary-Value Problem*; [Zhao 1986](https://doi.org/10.1016/s0022-247x(86)80001-4), *Green function for Schrödinger operator and conditioned Feynman-Kac gauge*; [Marcus & Véron 2013](https://doi.org/10.1515/9783110305319), *Nonlinear Second Order Elliptic Equations Involving Measures*; [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Armitage & Gardiner 2001](https://doi.org/10.1007/978-1-4471-0233-5), *Classical Potential Theory*


