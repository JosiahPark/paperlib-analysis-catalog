# Fractional Evolution

Area `PaperLib.Analysis.FractionalEvolution` of DeepMind's PaperLib: 20 modules, 643 public theorems, 93 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `EnergyBlowup` | 9 | Levine Energy-Virial, Kaplan Blow-Up, and Ferreira–de Pablo Monotonicity for `L²` PDEs |
| `FractionalCosine` | 39 | Strongly Continuous Fractional Cosine, Sine, and Riemann–Liouville Operator Families |
| `FractionalHeatGlobal` | 8 | Supercritical Small-Data Global Existence for the Fractional Heat Cauchy Problem |
| `FractionalHeatSemigroup` | 34 | Fractional Heat Kernel Bridge and `L∞`/`C₀`/`L¹` Contraction Semigroups on `ℝ^m` |
| `FractionalVolterra` | 16 | Compactness Inheritance and Fractional Volterra Convolution Compactness |
| `FujitaBlowup` | 20 | Fractional Heat Cauchy Problem on `ℝ^m`: Duhamel Predicate and Fujita–Hayakawa–Sugitani Blow-Up |
| `FujitaExponent` | 42 | Fractional Heat Kernels, Fujita Critical Exponents, and Semilinear Evolution Dichotomies |
| `GraphDomainSemilinear` | 52 | Graph-Norm Hilbert Space and Classical/Strong Semilinear PDE Solution Predicates |
| `HalfLaplacian` | 78 | Singular-Integral Half-Laplacian, Peierls–Nabarro Evaluations, and 2D-to-1D Slice Reduction |
| `HelmholtzKernel` | 52 | One-Dimensional Helmholtz Green's Kernels and the Kato–Balakrishnan Fractional Laplacian |
| `KatoPower` | 44 | Kato Fractional Powers, Balakrishnan Formulas, and Closed Convex Cone Invariance |
| `MittagLefflerCosine` | 20 | Spectral Mittag–Leffler Fractional Cosine Families on Hilbert Spaces |
| `PoissonHeatEvolution` | 33 | Fractional Half-Laplacian Heat Evolution and Poisson–Radon Integrals |
| `PoissonMeasureUniqueness` | 1 | Measure Uniqueness for Poisson–Radon Integrals |
| `RealFracPower` | 47 | Fractional Powers of Real Nonnegative Self-Adjoint Operators and Analytic Smoothing |
| `RightCaputo` | 59 | Right-Sided Riemann–Liouville and Caputo Fractional Calculus, $L^2$ Duality, and Caputo IBP |
| `SemilinearBlowUp` | 22 | Semilinear Mild Well-Posedness, Finite-Time Blow-Up, and Cone-Positivity Propagation |
| `SemilinearWellPosedness` | 5 | Classical and Strong Semilinear Well-Posedness via Graph-Norm and Smoothing Spaces |
| `SpectralCosineCompact` | 21 | Spectral Multipliers, Boundedness, and Compactness for Fractional Cosine Families |
| `SubdiffusionKernel` | 41 | Subdiffusion Mittag-Leffler Kernels, Pollard Complete Monotonicity, and Weak Caputo ODEs |

### Levine Energy-Virial, Kaplan Blow-Up, and Ferreira–de Pablo Monotonicity for `L²` PDEs

`PaperLib.Analysis.FractionalEvolution.EnergyBlowup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalEvolution/EnergyBlowup.lean) · 9 public theorems · 5 definitions · 1,469 lines

Derives Levine's concavity finite-time blow-up bound (`levine_pde_blowup`, `levine_pde_no_global`), Kaplan's principal-eigenfunction blow-up bound (`kaplan_selfAdjoint_pde_blowup`, `kaplan_selfAdjoint_pde_no_global`, `kaplan_selfAdjoint_of_isClassicalSemilinearSolution`), and Ferreira–de Pablo time-monotonicity (`ferreira_de_pablo_lp_pde_monotone`) directly from `Lp ℝ 2 μ` PDE trajectories satisfying `u'(t) = -B u(t) + u(t)^p` or `u'(t) = -A^α u(t) + u(t)^p`, together with concrete non-vacuity witnesses.

**Main declarations**

- `FractionalEvolution.levine_pde_blowup`, `levine_pde_no_global`: `Lp` Levine PDE blow-up.
- `FractionalEvolution.kaplan_selfAdjoint_pde_blowup`, `kaplan_selfAdjoint_pde_no_global`, `FractionalEvolution.kaplan_selfAdjoint_of_isClassicalSemilinearSolution`: `Lp` Kaplan fractional eigenfunction blow-up.
- `FractionalEvolution.ferreira_de_pablo_lp_pde_monotone`: Ferreira–de Pablo time-monotonicity for nonnegative `Lp ℝ 2 μ` semilinear PDE solutions.
- `FractionalEvolution.exists_semilinearStrong_wellposedness_witness`, `FractionalEvolution.exists_intermediate_space_wellposedness_witness`, `FractionalEvolution.exists_semilinearStrong_blowup_witness`: concrete non-vacuity witnesses.

**Literature-linked results**

- *theorem, close match* — Proves L2 energy-virial finite-time blow-up via Levine's concavity method, Kaplan principal-eigenfunction blow-up for self-adjoint fractional generators, time-monotonicity for nonnegative semilinear trajectories, and concrete well-posedness and blow-up witnesses. (9 declarations; Levine 1973; Kirane, Laskri & Tatar 2005)

**Sources**: [Quittner & Souplet 2019](https://doi.org/10.1007/978-3-030-18222-9), *Superlinear Parabolic Problems*; [Pazy 1983](https://doi.org/10.1007/978-1-4612-5561-1), *Semigroups of Linear Operators and Applications to Partial Differential Equations*; [Levine 1973](https://doi.org/10.1007/bf00263041), *Some nonexistence and instability theorems for solutions of formally parabolic equations of the form Put = -Au + F(u)*; [Kirane, Laskri & Tatar 2005](https://doi.org/10.1016/j.jmaa.2005.03.054), *Critical exponents of Fujita type for certain evolution equations and systems with spatio-temporal fractional derivatives*


### Strongly Continuous Fractional Cosine, Sine, and Riemann–Liouville Operator Families

`PaperLib.Analysis.FractionalEvolution.FractionalCosine` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalEvolution/FractionalCosine.lean) · 39 public theorems · 6 definitions · 688 lines

Flags: 2 formalization caveats

Develops the operator-theoretic calculus of strongly continuous $q$-order fractional cosine families $\{C_q(\theta)\}_{\theta \ge 0}$ generated by a partially defined linear operator $A : Z \to_{\mathrm{p}} Z$ on a real normed or Banach space $Z$, together with their associated fractional sine families $\{S_q(\theta)\}_{\theta \ge 0}$ and Riemann–Liouville fractional families $\{P_q(\theta)\}_{\theta \ge 0}$ ($P_q(\theta) z = I_{0^+}^{q - 1}(C_q(\cdot) z)(\theta)$) on compact intervals $[0, a]$.

**Main declarations**

- `FractionalEvolution.FractionalCosineFamily`: strongly continuous $q$-order fractional cosine family $C_q : \mathbb{R} \to (Z \to_L[\mathbb{R}] Z)$ associated with $A : Z \to_{l.}[\mathbb{R}] Z$, satisfying $C_q(0) = I$, strong orbit continuity on $[0, \infty)$, domain invariance and commutation with $A$, and the fractional integral equation $C_q(\theta)\xi = \xi + I_{0^+}^q(\nu \mapsto C_q(\nu) A\xi)(\theta)$ for $\xi \in D(A)$.
- `FractionalEvolution.FractionalCosineFamily.IsExponentiallyBounded`, `FractionalEvolution.FractionalCosineFamily.IsUniformlyBoundedOn`, `FractionalEvolution.FractionalCosineFamily.exists_isUniformlyBoundedOn`: exponential growth and compact-time operator-norm boundedness via Banach–Steinhaus.
- `FractionalEvolution.FractionalCosineFamily.sinOp`, `FractionalEvolution.FractionalCosineFamily.rlOp`, `FractionalEvolution.FractionalCosineFamily.rlOp_two_eq_sinOp`: bundled bounded linear sine and Riemann–Liouville operator families $S_q(\theta), P_q(\theta) \in \mathcal{B}(Z)$ on Banach spaces and coincidence $P_2 = S_2$ at $q = 2$.
- `FractionalEvolution.FractionalCosineFamily.norm_rlOp_apply_theta_le`, `FractionalEvolution.FractionalCosineFamily.norm_rlOp_le`, `FractionalEvolution.FractionalCosineFamily.norm_rlOp_sub_le`, `FractionalEvolution.FractionalCosineFamily.continuousOn_rlOp`: sharp $O(\theta^{q - 1} / \Gamma(q))$ norm bounds and operator-norm $(q - 1)$-Hölder continuity on $[0, a]$ for $1 < q \le 2$.
- `FractionalEvolution.FractionalCosineFamily.zeroGen`, `FractionalEvolution.FractionalCosineFamily.norm_zeroGen_rlOp`: canonical identity family for $A = 0$ and sharpness of the $a^{q - 1} / \Gamma(q)$ operator-norm bound.

**Literature-linked results**

- *theorem, close match* — Establishes Banach-Steinhaus uniform boundedness on compact intervals, coincidence of the Riemann-Liouville and sine families at order two, Gamma-weighted operator-norm estimates, and Holder continuity of the Riemann-Liouville operator family. (39 declarations; Arendt 1987; Zhou & Jiao 2010; Mainardi & Gorenflo 2000)

**Sources**: [Arendt, Batty, Hieber & Neubrander 2011](https://doi.org/10.1007/978-3-0348-0087-7), *Vector-valued Laplace Transforms and Cauchy Problems*; [Engel & Nagel 2000](https://doi.org/10.1007/b97696), *One-Parameter Semigroups for Linear Evolution Equations*; [Arendt 1987](https://doi.org/10.1007/bf02774144), *Vector-valued Laplace transforms and Cauchy problems*; [Zhou & Jiao 2010](https://doi.org/10.1016/j.nonrwa.2010.05.029), *Nonlocal Cauchy problem for fractional evolution equations*; [Mainardi & Gorenflo 2000](https://doi.org/10.1016/s0377-0427(00)00294-6), *On Mittag-Leffler-type functions in fractional evolution processes*


### Supercritical Small-Data Global Existence for the Fractional Heat Cauchy Problem

`PaperLib.Analysis.FractionalEvolution.FractionalHeatGlobal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalEvolution/FractionalHeatGlobal.lean) · 8 public theorems · 11 definitions · 1,234 lines

Flags: 1 formalization caveat

Constructs the closed intersection submodules `L1CapCb` and `L1CapC0`, establishes weighted `C₀`–`L¹` dispersive Duhamel contraction estimates, proves global existence and sharp `(1 + t)^{-γ}` decay (`exists_fractionalHeat_supercritical_global`) directly for `IsFractionalHeatDuhamelSolution` when `p > 1 + 2α / m`, and exhibits a nontrivial global supercritical PDE witness.

**Main declarations**

- `FractionalEvolution.L1CapCb`, `mem_L1CapCb_iff`, `isClosed_L1CapCb`.
- `FractionalEvolution.L1CapC0`, `mem_L1CapC0_iff`, `isClosed_L1CapC0`.
- `FractionalEvolution.exists_fractionalHeat_supercritical_global`.
- `FractionalEvolution.witness_fractionalHeatDuhamel_supercritical_global`.

**Literature-linked results**

- *theorem, close match* — Proves closedness of the L1-intersection function spaces and establishes small-data global Duhamel existence with sharp algebraic time decay above the Fujita critical exponent for the semilinear fractional heat equation. (8 declarations; Kirane, Laskri & Tatar 2005; Zhou & Jiao 2010)

**Sources**: [Quittner & Souplet 2019](https://doi.org/10.1007/978-3-030-18222-9), *Superlinear Parabolic Problems*; [Pazy 1983](https://doi.org/10.1007/978-1-4612-5561-1), *Semigroups of Linear Operators and Applications to Partial Differential Equations*; [Kirane, Laskri & Tatar 2005](https://doi.org/10.1016/j.jmaa.2005.03.054), *Critical exponents of Fujita type for certain evolution equations and systems with spatio-temporal fractional derivatives*; [Caffarelli & Silvestre 2007](https://doi.org/10.1080/03605300600987306), *An Extension Problem Related to the Fractional Laplacian*; [Zhou & Jiao 2010](https://doi.org/10.1016/j.nonrwa.2010.05.029), *Nonlocal Cauchy problem for fractional evolution equations*


### Fractional Heat Kernel Bridge and `L∞`/`C₀`/`L¹` Contraction Semigroups on `ℝ^m`

`PaperLib.Analysis.FractionalEvolution.FractionalHeatSemigroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalEvolution/FractionalHeatSemigroup.lean) · 34 public theorems · 4 definitions · 896 lines

Flags: 3 formalization caveats

Connects `fractionalHeatKernel m α t` on `EuclideanSpace ℝ (Fin m)` with `TauCeti.RealFracSobolev.fracHeatKernel α t` (`0 < α < 1`) and `TauCeti.heatKernel t` (`α = 1`), and constructs unified `0 < α ≤ 1` positivity, mass conservation, Chapman–Kolmogorov convolution, approximate-identity convergence, and strongly continuous `C₀(ℝ^m, ℝ)` and `L¹(ℝ^m)` contraction semigroups.

**Main declarations**

- `FractionalEvolution.continuous_fracHeatKernel`, `fractionalHeatKernel_eq_fracHeatKernel`, `fractionalHeatKernel_one_eq_heatKernel`, `fractionalHeatKernel_pos`, `fractionalHeatKernel_nonneg`, `integrable_fractionalHeatKernel`, `integral_fractionalHeatKernel`, `fractionalHeatKernel_convolution`, `tendsto_setIntegral_compl_ball_fractionalHeatKernel`.
- `FractionalEvolution.fractionalHeatSemigroup_eq_convolution`, `fractionalHeatSemigroup_nonneg`, `fractionalHeatSemigroup_mono`, `abs_fractionalHeatSemigroup_le_sup`, `fractionalHeatSemigroup_continuous`, `fractionalHeatSemigroup_add`, `fractionalHeatSemigroup_add_bcf`, `integrable_fractionalHeatSemigroup`, `integral_abs_fractionalHeatSemigroup_le`, `integral_fractionalHeatSemigroup`, `fractionalHeatOp`, `tendstoUniformly_fractionalHeatSemigroup`, `fractionalHeatC0Map`, `fractionalHeatC0Semigroup`, `fractionalHeatL1Semigroup`, `norm_fractionalHeatC0Semigroup_le`, `norm_fractionalHeatL1Semigroup_le`.

**Literature-linked results**

- *theorem, close match* — Establishes positivity, unit mass, Chapman-Kolmogorov convolution, approximate-identity concentration, uniform C0 continuity at zero time, and C0 and L1 contraction bounds for the Euclidean fractional heat semigroup. (34 declarations; Caffarelli & Silvestre 2007; Balakrishnan 1960; Komatsu 1966)

**Sources**: [Engel & Nagel 2000](https://doi.org/10.1007/b97696), *One-Parameter Semigroups for Linear Evolution Equations*; [Schilling, Song & Vondracek 2012](https://doi.org/10.1515/9783110269338), *Bernstein Functions*; [Caffarelli & Silvestre 2007](https://doi.org/10.1080/03605300600987306), *An Extension Problem Related to the Fractional Laplacian*; [Balakrishnan 1960](https://doi.org/10.2140/pjm.1960.10.419), *Fractional powers of closed operators and the semigroups generated by them*; [Komatsu 1966](https://doi.org/10.2140/pjm.1966.19.285), *Fractional powers of operators*


### Compactness Inheritance and Fractional Volterra Convolution Compactness

`PaperLib.Analysis.FractionalEvolution.FractionalVolterra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalEvolution/FractionalVolterra.lean) · 16 public theorems · 2 definitions · 699 lines

Flags: 1 formalization caveat

Establishes compactness inheritance from a strongly continuous $q$-order fractional cosine family $\{C_q(\theta)\}_{\theta > 0}$ ($1 < q \le 2$) to the associated sine family $\{S_q(\theta)\}_{\theta \ge 0}$ and Riemann–Liouville family $\{P_q(\theta)\}_{\theta \ge 0}$, together with sharp Bochner-integrability, $(q - 1)$-Hölder equicontinuity, and Arzelà–Ascoli relative compactness in $Z$ and $C([0, a], Z)$ for the fractional Volterra convolution $(V_q h)(\theta) = \int_{(0, \theta)} P_q(\theta - \nu) h(\nu)\,\mathrm{d}\nu$.

**Main declarations**

- `FractionalEvolution.FractionalCosineFamily.isCompactOperator_sinOp`, `FractionalEvolution.FractionalCosineFamily.isCompactOperator_rlOp`: inheritance of compactness from $C_q$ on $(0, a]$ to $S_q$ and $P_q$ on $[0, a]$.
- `FractionalEvolution.FractionalCosineFamily.volterraConv`, `FractionalEvolution.FractionalCosineFamily.volterraConv_def`, `FractionalEvolution.FractionalCosineFamily.volterraConv_of_nonpos`, `FractionalEvolution.FractionalCosineFamily.volterraConv_zero`: fractional Volterra convolution operator $(V_q h)(\theta) = \int_{(0, \theta)} P_q(\theta - \nu) h(\nu)\,\mathrm{d}\nu$.
- `FractionalEvolution.FractionalCosineFamily.integrableOn_rlOp_volterra`, `FractionalEvolution.FractionalCosineFamily.norm_volterraConv_le_div_gamma_add_one`, `FractionalEvolution.FractionalCosineFamily.norm_volterraConv_theta_le`, `FractionalEvolution.FractionalCosineFamily.norm_volterraConv_le`, `FractionalEvolution.FractionalCosineFamily.norm_volterraConv_sub_le`, `FractionalEvolution.FractionalCosineFamily.continuousOn_volterraConv`: Bochner integrability, norm estimates, $(q - 1)$-Hölder continuity, and $[0, a]$-continuity of $V_q h$.
- `FractionalEvolution.FractionalCosineFamily.volterraMap`, `FractionalEvolution.FractionalCosineFamily.volterraMap_apply_of_continuousOn`, `FractionalEvolution.FractionalCosineFamily.volterraMap_of_not_continuousOn`, `FractionalEvolution.FractionalCosineFamily.volterraMap_apply`, `FractionalEvolution.FractionalCosineFamily.isCompact_closure_volterraConv`, `FractionalEvolution.FractionalCosineFamily.isCompact_closure_volterraMap`: bundled continuous Volterra map into $C([0, a], Z)$ and relative compactness in $Z$ and $C([0, a], Z)$ on bounded measurable subsets via Mazur's convex-hull theorem and Arzelà–Ascoli.

**Literature-linked results**

- *theorem, close match* — Proves compactness inheritance from fractional cosine families to their sine and Riemann-Liouville families, Bochner integrability, Holder equicontinuity, and Arzela-Ascoli relative compactness of fractional Volterra convolutions. (16 declarations; Zhou & Jiao 2010; Arendt 1987)

**Sources**: [Arendt, Batty, Hieber & Neubrander 2011](https://doi.org/10.1007/978-3-0348-0087-7), *Vector-valued Laplace Transforms and Cauchy Problems*; [Hytönen, van Neerven, Veraar & Weis 2016](https://doi.org/10.1007/978-3-319-48520-1), *Analysis in Banach Spaces*; [Zhou & Jiao 2010](https://doi.org/10.1016/j.nonrwa.2010.05.029), *Nonlocal Cauchy problem for fractional evolution equations*; [Arendt 1987](https://doi.org/10.1007/bf02774144), *Vector-valued Laplace transforms and Cauchy problems*


### Fractional Heat Cauchy Problem on `ℝ^m`: Duhamel Predicate and Fujita–Hayakawa–Sugitani Blow-Up

`PaperLib.Analysis.FractionalEvolution.FujitaBlowup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalEvolution/FujitaBlowup.lean) · 20 public theorems · 3 definitions · 963 lines

Defines nonnegative bounded continuous Duhamel mild solutions `IsFractionalHeatDuhamelSolution` to `∂_t u + (-Δ)^α u = u^p` on `ℝ^m` (`0 < α ≤ 1`, `p > 1`), proves the restart and test-profile integral inequalities via Jensen's inequality against the fractional heat kernel, establishes the parabolic ball kernel lower bound, and proves subcritical, critical (Hayakawa–Sugitani `log T`), and large-data supercritical finite-time blow-up directly for PDE solutions.

**Main declarations**

- `FractionalEvolution.IsFractionalHeatDuhamelSolution`, `fractionalHeatDuhamel_restart`, `fractionalHeatDuhamel_test_profile_ineq`, `exists_pos_le_fractionalHeatSemigroup_closedBall`, `exists_pos_le_fractionalHeatSemigroup`.
- `FractionalEvolution.fujita_pde_subcritical_blowup`, `fujita_pde_critical_blowup`, `fujita_pde_supercritical_large_data_blowup`, `fujita_pde_large_data_blowup_smul`.
- `FractionalEvolution.witness_fractionalHeatDuhamel_zero`, `witness_not_fractionalHeatDuhamel_one`, `witness_fractionalHeatDuhamel_subcritical_blowup`, `witness_fractionalHeatDuhamel_critical_blowup`.

**Literature-linked results**

- *theorem, close match* — Establishes Duhamel time-restart and Jensen test-profile integral inequalities, parabolic ball lower bounds for the fractional heat semigroup, and subcritical, critical, and large-data supercritical finite-time blow-up theorems. (20 declarations; Kirane, Laskri & Tatar 2005; Levine 1973)

**Sources**: [Quittner & Souplet 2019](https://doi.org/10.1007/978-3-030-18222-9), *Superlinear Parabolic Problems*; [Pazy 1983](https://doi.org/10.1007/978-1-4612-5561-1), *Semigroups of Linear Operators and Applications to Partial Differential Equations*; [Kirane, Laskri & Tatar 2005](https://doi.org/10.1016/j.jmaa.2005.03.054), *Critical exponents of Fujita type for certain evolution equations and systems with spatio-temporal fractional derivatives*; [Levine 1973](https://doi.org/10.1007/bf00263041), *Some nonexistence and instability theorems for solutions of formally parabolic equations of the form Put = -Au + F(u)*


### Fractional Heat Kernels, Fujita Critical Exponents, and Semilinear Evolution Dichotomies

`PaperLib.Analysis.FractionalEvolution.FujitaExponent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalEvolution/FujitaExponent.lean) · 42 public theorems · 5 definitions · 1,295 lines

This module develops the Fourier-transform fractional heat kernel $G_{\alpha}(t, x) = \mathrm{Re}\!\int_{\mathbb{R}^m} e^{2\pi i \langle x, \xi \rangle} e^{-t (2\pi \|\xi\|)^{2\alpha}} \, d\xi$ on $\mathbb{R}^m$ (`EuclideanSpace ℝ (Fin m)`), its self-similar scaling, dispersive $L^1 \to L^\infty$ decay, and Gaussian specialization at $\alpha = 1$; the Fujita–Hayakawa–Sugitani critical exponent $p_{\mathrm{F}}(m, \alpha) = 1 + 2\alpha / m$ and its improper-integral dichotomy; supercritical dispersive convolution bounds and a Banach-contraction small-data global mild solution theorem on arbitrary Banach spaces for strongly continuous semigroups; and the Sugitani integral-inequality blow-up bound yielding subcritical, supercritical large-data, and critical blow-up criteria.

**Main declarations**

- `FractionalEvolution.fractionalHeatSymbol`, `FractionalEvolution.fractionalHeatKernel`, `FractionalEvolution.fractionalHeatSemigroup`: Fourier multiplier symbol, fractional heat kernel $G_\alpha(t, x)$ on `EuclideanSpace ℝ (Fin m)`, and convolution semigroup.
- `FractionalEvolution.integrable_fractionalHeatSymbol`, `FractionalEvolution.fractionalHeatKernel_self_similar`, `FractionalEvolution.fractionalHeatKernel_zero_pos`, `FractionalEvolution.abs_fractionalHeatKernel_le`, `FractionalEvolution.fractionalHeatKernel_even`, `FractionalEvolution.fractionalHeatKernel_one_eq_gaussian`, `FractionalEvolution.abs_fractionalHeatSemigroup_le`: integrability, scaling, positivity, $L^\infty$ decay, parity, Gaussian specialization, and $L^1 \to L^\infty$ dispersive bound.
- `FractionalEvolution.fujitaExponent`, `FractionalEvolution.fujita_integrability_dichotomy`: the Fujita exponent $p_{\mathrm{F}}(m, \alpha) = 1 + 2\alpha / m$ and its sharp integrability dichotomy.
- `FractionalEvolution.integral_fujita_supercritical_le`, `FractionalEvolution.integral_dispersive_conv_le`, `FractionalEvolution.exists_global_dispersive_mild_solution`: supercritical time-integrability, dispersive Duhamel convolution bound, and Banach-contraction small-data global existence.
- `FractionalEvolution.sugitani_integral_blowup_bound`, `FractionalEvolution.fujita_subcritical_blowup`, `FractionalEvolution.fujita_supercritical_large_data_blowup`, `FractionalEvolution.fujita_critical_blowup_of_gt_threshold`, `FractionalEvolution.fujita_critical_blowup_of_unbounded_rescaled`: Sugitani integral inequality lifespan bound and blow-up criteria with concrete non-vacuity witnesses.

**Literature-linked results**

- *theorem, close match* — Proves self-similar scaling, dispersive L1-to-L-infinity decay, Gaussian specialization, the Fujita improper-integral dichotomy, Banach-contraction global mild existence in the supercritical regime, and integral-inequality blow-up criteria. (42 declarations; Kirane, Laskri & Tatar 2005; Levine 1973; Caffarelli & Silvestre 2007)

**Sources**: [Quittner & Souplet 2019](https://doi.org/10.1007/978-3-030-18222-9), *Superlinear Parabolic Problems*; [Schilling, Song & Vondracek 2012](https://doi.org/10.1515/9783110269338), *Bernstein Functions*; [Kirane, Laskri & Tatar 2005](https://doi.org/10.1016/j.jmaa.2005.03.054), *Critical exponents of Fujita type for certain evolution equations and systems with spatio-temporal fractional derivatives*; [Caffarelli & Silvestre 2007](https://doi.org/10.1080/03605300600987306), *An Extension Problem Related to the Fractional Laplacian*; [Levine 1973](https://doi.org/10.1007/bf00263041), *Some nonexistence and instability theorems for solutions of formally parabolic equations of the form Put = -Au + F(u)*


### Graph-Norm Hilbert Space and Classical/Strong Semilinear PDE Solution Predicates

`PaperLib.Analysis.FractionalEvolution.GraphDomainSemilinear` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalEvolution/GraphDomainSemilinear.lean) · 52 public theorems · 11 definitions · 588 lines

Constructs the closed graph submodule `graphSubmodule B`, the graph-norm Hilbert space `GraphDom B`, and the restricted contraction semigroup `graphSemigroup B` for a nonnegative self-adjoint unbounded operator `B : H →ₗ.[ℝ] H`, together with finite-interval classical, strong, and inhomogeneous PDE solution predicates and their mild Duhamel uniqueness bridges.

**Main declarations**

- `FractionalEvolution.graphSubmodule`, `GraphDom`, `graphSemigroup`: graph-norm Hilbert space.
- `FractionalEvolution.IsInhomogeneousClassicalSolutionOn`, `IsClassicalSemilinearSolution`, `IsStrongSemilinearSolution`: classical and strong PDE solution predicates and Duhamel bridge.

**Literature-linked results**

- *theorem, close match* — Establishes completeness of the graph-norm Hilbert space, strong continuity of the restricted graph semigroup, reduction of classical and strong semilinear solutions to Duhamel mild solutions, and trajectory uniqueness. (52 declarations; Kato 1961; Komatsu 1966; Arendt 1987)

**Sources**: [Pazy 1983](https://doi.org/10.1007/978-1-4612-5561-1), *Semigroups of Linear Operators and Applications to Partial Differential Equations*; [Engel & Nagel 2000](https://doi.org/10.1007/b97696), *One-Parameter Semigroups for Linear Evolution Equations*; [Kato 1961](https://doi.org/10.2969/jmsj/01330246), *Fractional powers of dissipative operators*; [Komatsu 1966](https://doi.org/10.2140/pjm.1966.19.285), *Fractional powers of operators*; [Arendt 1987](https://doi.org/10.1007/bf02774144), *Vector-valued Laplace transforms and Cauchy problems*


### Singular-Integral Half-Laplacian, Peierls–Nabarro Evaluations, and 2D-to-1D Slice Reduction

`PaperLib.Analysis.FractionalEvolution.HalfLaplacian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalEvolution/HalfLaplacian.lean) · 78 public theorems · 11 definitions · 971 lines

Unnormalized singular-integral half-Laplacian $\mathcal{A} = -(-\Delta)^{1/2}$ in one and $n$ Euclidean dimensions, its exact bridge to `FractionalEvolution.fracLaplacian1D (1 / 2)`, explicit evaluations on $\arctan(x / \alpha)$ and $\alpha^2 / (\alpha^2 + x^2)$, and the exact 2D-to-1D slice reduction identity.

**Main declarations**

- `secondDiffKernel1D`, `halfLaplacian1D`, `halfLaplacian1DInner`, `halfLaplacian1DOuter`, `halfLaplacianDecomp1D`: 1D kernel, half-Laplacian, cutoff pieces, and decomposed form.
- `fracLaplacianConst1D_half`, `halfLaplacian1D_eq_neg_pi_mul_fracLaplacian1D`: $c_{1, 1/2} = \pi^{-1}$ and $\mathcal{A} u(x) = -\pi (-\Delta)^{1/2} u(x)$.
- `halfLaplacian1D_rescale`, `halfLaplacianDecomp1D_eq_halfLaplacian1D`, `halfLaplacianDecomp1D_eq_of_pos`, `halfLaplacian1D_nonpos_of_isMaxOn`, `halfLaplacian1D_nonneg_of_isMinOn`, `halfLaplacian1D_le_of_le_of_eq`, `abs_halfLaplacian1D_le_two_mul_add_four_div`: symmetries, $\rho$-independence, extremum signs, monotonicity, and $C^2 + L^\infty$ cutoff interpolation.
- `halfLaplacian1D_arctan`, `halfLaplacian1D_arctan_div`, `halfLaplacian1D_inv_one_add_sq`, `halfLaplacian1D_rescaled_inv_sq`: exact Hilbert-transform / Peierls–Nabarro evaluations.
- `secondDiffKernelND`, `halfLaplacianND`, `halfLaplacianDecomp`, `halfLaplacianND_nonpos_of_isMaxOn`, `halfLaplacianND_nonneg_of_isMinOn`, `halfLaplacianND_le_of_le_of_eq`, `halfLaplacianND_comp_linearIsometryEquiv`: $n$D half-Laplacian, decomposed form, extremum signs, monotonicity, and orthogonal invariance.
- `sliceExtension2D`, `integral_fiber_rpow_neg_three_halves`, `integral_fiber_add_sq_rpow_neg_three_halves`, `halfLaplacianND_sliceExtension2D`: planar slice extension, fiber integral $\int_{\mathbb{R}} (1 + s^2)^{-3/2}\,ds = 2$, and 2D-to-1D reduction.

**Literature-linked results**

- *theorem, close match* — Proves cutoff-radius independence, maximum and minimum sign principles, Peierls-Nabarro closed-form evaluations on arctangent and Lorentzian profiles, orthogonal invariance, and planar-to-line slice reduction for the half-Laplacian. (78 declarations; Caffarelli & Silvestre 2007; Di Nezza, Palatucci & Valdinoci 2011; Ros-Oton & Serra 2013)

**Sources**: [Taylor 2010](https://doi.org/10.1007/978-1-4419-7055-8), *Partial Differential Equations I*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Caffarelli & Silvestre 2007](https://doi.org/10.1080/03605300600987306), *An Extension Problem Related to the Fractional Laplacian*; [Di Nezza, Palatucci & Valdinoci 2011](https://doi.org/10.1016/j.bulsci.2011.12.004), *Hitchhiker's guide to the fractional Sobolev spaces*; [Ros-Oton & Serra 2013](https://doi.org/10.1016/j.matpur.2013.06.003), *The Dirichlet problem for the fractional Laplacian: Regularity up to the boundary*


### One-Dimensional Helmholtz Green's Kernels and the Kato–Balakrishnan Fractional Laplacian

`PaperLib.Analysis.FractionalEvolution.HelmholtzKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalEvolution/HelmholtzKernel.lean) · 52 public theorems · 7 definitions · 866 lines

Explicit Green's kernels for $(s - d^2/dx^2)^{-1}$ ($s > 0$) on $\mathbb{R}$, periodic $(-\pi, \pi)$, Dirichlet $[0, 1]$, and Neumann $[0, 1]$, plus the exact Fubini derivation of the hypersingular integral $(-\Delta)^\alpha$ ($0 < \alpha < 1$) on $\mathbb{R}$ from the Kato–Balakrishnan resolvent integral.

**Main declarations**

- `lineHelmholtzKernel`, `integrable_lineHelmholtzKernel`, `integral_lineHelmholtzKernel`, `integral_exp_mul_I_mul_lineHelmholtzKernel`, `fourier_lineHelmholtzKernel`: whole-line 1D Helmholtz kernel, mass $s^{-1}$, oscillatory pairing, and Fourier symbol.
- `lineHelmholtzResolvent`, `lineHelmholtzResolvent_nonneg`, `abs_lineHelmholtzResolvent_le`, `lineHelmholtzResolvent_const`: whole-line resolvent, positivity, $L^\infty$ bound, constants.
- `fracLaplacianConst1D`, `fracLaplacianConst1D_pos`, `integral_kato_lineHelmholtzKernel`, `fracLaplacian1D`, `fracLaplacian1D_const`, `integrable_fracLaplacian1D_integrand`, `kato_eq_fracLaplacian1D`: 1D fractional Laplacian constant, Kato–Gamma identity, singular integral, integrability, and Kato–Balakrishnan Fubini equivalence.
- `periodicHelmholtzKernel`, `integral_periodicHelmholtzKernel`, `dirichletHelmholtzKernel`, `integral_dirichletHelmholtzKernel`, `integral_dirichletHelmholtzKernel_le`, `neumannHelmholtzKernel`, `integral_neumannHelmholtzKernel`: bounded-domain 1D Helmholtz kernels.
- `integral_mul_nonneg_of_kernel_nonneg`, `intervalIntegral_mul_nonneg_of_kernel_nonneg`: positivity transfer for integral operators with nonnegative kernels.

**Literature-linked results**

- *theorem, close match* — Establishes mass, positivity, and Fourier-transform formulas for one-dimensional Helmholtz Green's kernels and derives the hypersingular fractional Laplacian from the Kato-Balakrishnan resolvent integral via Fubini's theorem. (52 declarations; Balakrishnan 1960; Kato 1961; Di Nezza, Palatucci & Valdinoci 2011)

**Sources**: [Pazy 1983](https://doi.org/10.1007/978-1-4612-5561-1), *Semigroups of Linear Operators and Applications to Partial Differential Equations*; [Taylor 2010](https://doi.org/10.1007/978-1-4419-7055-8), *Partial Differential Equations I*; [Balakrishnan 1960](https://doi.org/10.2140/pjm.1960.10.419), *Fractional powers of closed operators and the semigroups generated by them*; [Kato 1961](https://doi.org/10.2969/jmsj/01330246), *Fractional powers of dissipative operators*; [Di Nezza, Palatucci & Valdinoci 2011](https://doi.org/10.1016/j.bulsci.2011.12.004), *Hitchhiker's guide to the fractional Sobolev spaces*


### Kato Fractional Powers, Balakrishnan Formulas, and Closed Convex Cone Invariance

`PaperLib.Analysis.FractionalEvolution.KatoPower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalEvolution/KatoPower.lean) · 44 public theorems · 7 definitions · 852 lines

This module develops the real-variable Balakrishnan and Kato integral calculus for resolvent families on real Banach spaces, together with closed convex cone invariance, a direct bridge to contraction-semigroup backward-Euler convergence, and spectral domain inclusions:

1. **Balakrishnan normalization constant and scalar Beta–Gamma identities**: defines `balakrishnanConst α = sin (π α) / π` and evaluates the scalar fractional-power integrals `balakrishnanConst α * ∫ s in Ioi 0, s ^ (-α) / (s + κ) = κ ^ (-α)` and `balakrishnanConst α * ∫ s in Ioi 0, s ^ (α - 1) * (κ / (s + κ)) = κ ^ α` for `0 < α < 1` and `0 < κ` via `TauCeti.integral_rpow_div_add`.
2. **Kato resolvent kernel and step resolvent kernel**: defines `katoResolventKernel α lam s` and `katoStepResolventKernel α τ s`, proves strict positivity, the uniform domination bound by `s ^ (-α)`, scaling `katoStepResolventKernel α τ s = τ⁻¹ * katoResolventKernel α τ⁻¹ s`, integrability against `(s + κ)⁻¹` on `Ioi 0`, and the exact `α = 1 / 2` scalar Kato resolvent identity `∫ s in Ioi 0, katoResolventKernel (1 / 2) lam s / (s + κ) = (lam + √κ)⁻¹`.
3. **Banach-space Kato fractional powers and resolvent integral operators**: defines `katoNegPower`, `balakrishnanPower`, `katoResolvent`, and `katoStepResolvent` for an arbitrary resolvent family `R : ℝ → E →L[ℝ] E` on a real normed space, proves the eigenvector reproduction theorems on `(s + κ)⁻¹`-eigenvectors of `R`, and establishes closed convex cone invariance (`integral_mem_closed_convexCone`, `katoNegPower_mem_cone`, `katoResolvent_mem_cone`, `katoStepResolvent_mem_cone`).
4. **Contraction semigroup cone invariance and backward-Euler bridge**: combines `StronglyContinuousSemigroup.mapsTo_convexCone_iff_mapsTo_resolvent` and `ContractionSemigroup.tendsto_backwardEuler_pos` to deduce simultaneous semigroup cone invariance, backward-Euler iterate cone invariance, and strong backward-Euler convergence.
5. **Spectral domain inclusion and nontrivial witnesses**: proves the elementary spectral weight inequality `κ ^ (2 * α) ≤ 1 + κ ^ (2 * β)` for `0 ≤ κ`, `0 ≤ α ≤ β`, deduces summability inclusion for spectral Sobolev scales, and provides nontrivial positive and negative witnesses on `ℝ` with `ConvexCone.positive ℝ ℝ`.

**Main declarations**

- `FractionalEvolution.balakrishnanConst`, `FractionalEvolution.balakrishnanConst_pos`, `FractionalEvolution.balakrishnanConst_one_sub`: Balakrishnan normalization constant.
- `FractionalEvolution.integrableOn_katoNegPower_scalar`, `FractionalEvolution.integral_katoNegPower_scalar`, `FractionalEvolution.integrableOn_balakrishnanPower_scalar`, `FractionalEvolution.integral_balakrishnanPower_scalar`: scalar Beta–Gamma identities.
- `FractionalEvolution.katoResolventKernel`, `FractionalEvolution.katoStepResolventKernel`, `FractionalEvolution.katoResolventKernel_pos`, `FractionalEvolution.katoStepResolventKernel_pos`, `FractionalEvolution.katoStepResolventKernel_eq_inv_mul_katoResolventKernel`, `FractionalEvolution.integrableOn_katoResolventKernel_div_add`, `FractionalEvolution.integrableOn_katoStepResolventKernel_div_add`, `FractionalEvolution.integral_katoResolventKernel_one_half_div_add`, `FractionalEvolution.integral_katoStepResolventKernel_one_half_div_add`: Kato resolvent kernels, positivity, integrability, and exact `α = 1 / 2` scalar identities.
- `FractionalEvolution.katoNegPower`, `FractionalEvolution.balakrishnanPower`, `FractionalEvolution.katoResolvent`, `FractionalEvolution.katoStepResolvent`: Banach-space Kato fractional powers and resolvent integral operators.
- `FractionalEvolution.katoNegPower_of_resolvent_eigen`, `FractionalEvolution.balakrishnanPower_of_resolvent_eigen`, `FractionalEvolution.katoResolvent_one_half_of_resolvent_eigen`, `FractionalEvolution.katoStepResolvent_one_half_of_resolvent_eigen`: Banach-space eigenvector reproduction theorems.
- `FractionalEvolution.integral_mem_closed_convexCone`, `FractionalEvolution.katoNegPower_mem_cone`, `FractionalEvolution.katoResolvent_mem_cone`, `FractionalEvolution.katoStepResolvent_mem_cone`: closed convex cone invariance for Bochner integrals and Kato operators.
- `TauCeti.Semigroups.ContractionSemigroup.mapsTo_convexCone_and_tendsto_backwardEuler`: contraction semigroup cone invariance and backward-Euler convergence bridge.
- `FractionalEvolution.rpow_two_mul_le_one_add_rpow_two_mul`, `FractionalEvolution.summable_spectral_rpow_of_le`: spectral domain inclusion.
- `FractionalEvolution.exists_katoPower_and_cone_invariance_witness`: nontrivial positive and negative witnesses on `ℝ`.

**Literature-linked results**

- *theorem, close match* — Proves scalar Beta-Gamma fractional-power identities, eigenvector reproduction, closed convex cone invariance for Kato fractional powers and resolvents, and cone-preserving backward-Euler convergence for contraction semigroups. (44 declarations; Kato 1961; Balakrishnan 1960; Komatsu 1966)

**Sources**: [Pazy 1983](https://doi.org/10.1007/978-1-4612-5561-1), *Semigroups of Linear Operators and Applications to Partial Differential Equations*; [Engel & Nagel 2000](https://doi.org/10.1007/b97696), *One-Parameter Semigroups for Linear Evolution Equations*; [Kato 1961](https://doi.org/10.2969/jmsj/01330246), *Fractional powers of dissipative operators*; [Balakrishnan 1960](https://doi.org/10.2140/pjm.1960.10.419), *Fractional powers of closed operators and the semigroups generated by them*; [Komatsu 1966](https://doi.org/10.2140/pjm.1966.19.285), *Fractional powers of operators*


### Spectral Mittag–Leffler Fractional Cosine Families on Hilbert Spaces

`PaperLib.Analysis.FractionalEvolution.MittagLefflerCosine` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalEvolution/MittagLefflerCosine.lean) · 20 public theorems · 3 definitions · 519 lines

Constructs canonical strongly continuous $q$-order fractional cosine operator families $\{C_q(\theta)\}_{\theta \ge 0}$ ($1 < q < 2$) on real Hilbert spaces via spectral Mittag–Leffler multipliers associated with an orthonormal `HilbertBasis` $\{e_i\}_{i \in \iota}$ and nonnegative eigenvalues $\{\mu_i\}_{i \in \iota}$:

- Negative-axis sectorial decay $|E_{q, \beta}(-\xi)| \le C / (1 + \xi)$ ($C \ge 1$, $\xi \ge 0$, $0 < q < 2$) and the termwise Euler–Beta Riemann–Liouville fractional integral formula $I_{0^+}^\beta(\nu \mapsto E_{q, 1}(w \nu^q))(\theta) = \theta^\beta E_{q, \beta + 1}(w \theta^q)$ (`Real.riemannLiouvilleIntegral_mittagLeffler_one`).
- Unbounded negative diagonal generator $A = -\sum_{i \in \iota} \mu_i \langle e_i, \cdot \rangle e_i$ (`HilbertBasis.negSpectralGen`) on the $\ell^2$-weighted domain $D(A) = \{\xi \in H : \sum_i \mu_i^2 |\langle e_i, \xi \rangle|^2 < \infty\}$, together with basis membership, eigenvalue action, orthogonal series expansion, and domain density in $H$.
- Coordinate commutation `HilbertBasis.repr_setIntegral_apply` and `HilbertBasis.repr_riemannLiouvilleIntegral_apply` for Bochner and Riemann–Liouville integrals.
- Spectral $q$-order fractional cosine family `HilbertBasis.fractionalCosineFamily` with symbol $E_{q, 1}(-\mu_i \theta^q)$ ($\theta \ge 0$), coordinate evaluation, orthogonal expansion, and basis vector action.

**Main declarations**

- `Real.exists_one_le_abs_mittagLeffler_neg_le_div_one_add`, `Real.riemannLiouvilleIntegral_mittagLeffler_one`, `Real.one_add_riemannLiouvilleIntegral_mul_mittagLeffler_one`: negative-axis sectorial decay with $C \ge 1$ and Riemann–Liouville Beta identities for $E_{q, 1}(w \nu^q)$.
- `HilbertBasis.negSpectralGen`, `HilbertBasis.negSpectralGen_def`, `HilbertBasis.mem_negSpectralGen_domain_iff`, `HilbertBasis.mem_negSpectralGen_domain_iff_summable`, `HilbertBasis.repr_negSpectralGen_apply`, `HilbertBasis.hasSum_negSpectralGen`, `HilbertBasis.mem_negSpectralGen_domain_basis`, `HilbertBasis.negSpectralGen_basis`, `HilbertBasis.dense_negSpectralGen_domain`: unbounded negative diagonal spectral generator $A$ and density of $D(A)$.
- `HilbertBasis.repr_setIntegral_apply`, `HilbertBasis.repr_riemannLiouvilleIntegral_apply`: commutation of Hilbert-basis coordinates with Bochner and Riemann–Liouville integrals.
- `HilbertBasis.exists_one_le_abs_mittagLeffler_neg_symbol`, `HilbertBasis.bdd_mittagLeffler_one_symbol`, `HilbertBasis.fractionalCosineFamily`, `HilbertBasis.cosOp_fractionalCosineFamily_of_nonneg`, `HilbertBasis.cosOp_fractionalCosineFamily_of_nonpos`, `HilbertBasis.repr_cosOp_apply`, `HilbertBasis.hasSum_cosOp_apply`, `HilbertBasis.cosOp_basis`: spectral $q$-order fractional cosine family $C_q(\theta)$ ($1 < q < 2$).

**Literature-linked results**

- *theorem, close match* — Establishes negative-axis rational decay and Euler-Beta Riemann-Liouville integral identities for Mittag-Leffler functions, domain density of the diagonal spectral generator, and orthogonal-series properties of spectral fractional cosine families. (20 declarations; Mainardi & Gorenflo 2000; Pollard 1948; Zhou & Jiao 2010)

**Sources**: [Diethelm 2010](https://doi.org/10.1007/978-3-642-14574-2), *The Analysis of Fractional Differential Equations*; [Arendt, Batty, Hieber & Neubrander 2011](https://doi.org/10.1007/978-3-0348-0087-7), *Vector-valued Laplace Transforms and Cauchy Problems*; [Mainardi & Gorenflo 2000](https://doi.org/10.1016/s0377-0427(00)00294-6), *On Mittag-Leffler-type functions in fractional evolution processes*; [Zhou & Jiao 2010](https://doi.org/10.1016/j.nonrwa.2010.05.029), *Nonlocal Cauchy problem for fractional evolution equations*; [Pollard 1948](https://doi.org/10.1090/s0002-9904-1948-09132-7), *The completely monotonic character of the Mittag-Leffler function E_a(-x)*


### Fractional Half-Laplacian Heat Evolution and Poisson–Radon Integrals

`PaperLib.Analysis.FractionalEvolution.PoissonHeatEvolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalEvolution/PoissonHeatEvolution.lean) · 33 public theorems · 5 definitions · 1,467 lines

One-dimensional half-Laplacian heat evolution $\partial_t u + (-\Delta)^{1/2} u = 0$ on the open strip $S_T = \mathbb{R} \times (0, T)$, Poisson–Radon measure integrals $P_\mu(x, t)$, principal-value equivalence, and classical PDE verification for the Cauchy–Poisson kernel and arbitrary Poisson-tail-integrable Borel measures.

**Main declarations**

- `FractionalEvolution.IsFracHeatHalfSolutionOn`, `FractionalEvolution.IsFracHeatHalfStrongSolutionOn`, `FractionalEvolution.IsFracHeatHalfStrongSolutionGlobal`: classical and strong solution predicates for $\partial_t u + (-\Delta)^{1/2} u = 0$, together with `zero`, `const`, `add`, `const_smul`, and interval-restriction (`mono`) APIs.
- `FractionalEvolution.poissonMeasureIntegral`, `FractionalEvolution.IsPoissonMeasureRep`, `FractionalEvolution.integrable_cauchyPoissonHeatKernel_sub`, `FractionalEvolution.poissonMeasureIntegral_pos`: Poisson–Radon integral $P_\mu(x, t) = \int_{\mathbb{R}} k(x - y, t)\,d\mu(y)$, tail integrability, strict positivity, and strip representation predicate.
- `FractionalEvolution.fracLaplacian1D_half_eq_tendsto_pv`: Cauchy principal-value convergence to `fracLaplacian1D (1 / 2)`.
- `FractionalEvolution.hasDerivAt_cauchyPoissonHeatKernel_real`, `FractionalEvolution.fracLaplacian1D_half_cauchyPoissonHeatKernel`, `FractionalEvolution.isFracHeatHalfSolutionOn_cauchyPoissonHeatKernel`, `FractionalEvolution.isFracHeatHalfStrongSolutionGlobal_cauchyPoissonHeatKernel_shift`: exact PDE verification for the Cauchy–Poisson kernel.
- `FractionalEvolution.isFracHeatHalfSolutionOn_poissonMeasureIntegral`: classical PDE verification for arbitrary Poisson-tail-integrable Borel measures.

**Literature-linked results**

- *theorem, close match* — Proves Cauchy principal-value convergence to the half-Laplacian and verifies that the Cauchy-Poisson kernel and Poisson-Radon integrals of tail-integrable Borel measures solve the one-dimensional fractional heat equation. (33 declarations; Caffarelli & Silvestre 2007; Bonforte, Sire & Vázquez 2016; Widder 1944)

**Sources**: [Taylor 2010](https://doi.org/10.1007/978-1-4419-7055-8), *Partial Differential Equations I*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Caffarelli & Silvestre 2007](https://doi.org/10.1080/03605300600987306), *An Extension Problem Related to the Fractional Laplacian*; [Bonforte, Sire & Vázquez 2016](https://doi.org/10.1016/j.na.2016.08.027), *Optimal existence and uniqueness theory for the fractional heat equation*; [Widder 1944](https://doi.org/10.1090/s0002-9947-1944-0009795-2), *Positive Temperatures on an Infinite Rod*


### Measure Uniqueness for Poisson–Radon Integrals

`PaperLib.Analysis.FractionalEvolution.PoissonMeasureUniqueness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalEvolution/PoissonMeasureUniqueness.lean) · 1 public theorems · 0 definitions · 389 lines

Approximation-to-the-identity limit for continuous compactly supported test functions $\varphi \in C_{\mathrm{c}}(\mathbb{R})$ against the Cauchy–Poisson kernel and Borel measure uniqueness (`FractionalEvolution.eq_of_poissonMeasureIntegral_eq`) on the strip $S_T = \mathbb{R} \times (0, T)$ ($T > 0$).

**Main declarations**

- `FractionalEvolution.eq_of_poissonMeasureIntegral_eq`: if two locally finite Borel measures on $\mathbb{R}$ with finite $(1 + y^2)^{-1}$ moment produce identical Poisson–Radon integrals on $S_T$ ($T > 0$), then the two measures coincide.

**Literature-linked results**

- *theorem, close match* — Proves that locally finite Borel measures with finite Cauchy tail moment on the real line are uniquely determined by their Poisson-Radon integrals on any positive time strip. (1 declaration; Bonforte, Sire & Vázquez 2016; Widder 1944)

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Taylor 2010](https://doi.org/10.1007/978-1-4419-7055-8), *Partial Differential Equations I*; [Bonforte, Sire & Vázquez 2016](https://doi.org/10.1016/j.na.2016.08.027), *Optimal existence and uniqueness theory for the fractional heat equation*; [Widder 1944](https://doi.org/10.1090/s0002-9947-1944-0009795-2), *Positive Temperatures on an Infinite Rod*


### Fractional Powers of Real Nonnegative Self-Adjoint Operators and Analytic Smoothing

`PaperLib.Analysis.FractionalEvolution.RealFracPower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalEvolution/RealFracPower.lean) · 47 public theorems · 4 definitions · 981 lines

Flags: 1 formalization caveat

Real-Hilbert-space semigroup and fractional-power theory for a nonnegative self-adjoint unbounded operator `A : H →ₗ.[ℝ] H`, avoiding complexification while establishing self-adjointness, eigenfunction spectral calculus, closed convex cone invariance, backward-Euler approximation, analytic smoothing, and a concrete `EuclideanSpace ℝ (Fin 2)` witness.

**Main declarations**

- `FractionalEvolution.isDissipative_neg_of_nonneg`, `mem_resolventSet_neg_of_pos`, `norm_resolvent_neg_le`, `resolvent_neg_symm`, `isMDissipative_neg_of_nonneg`, `realSelfAdjointSemigroup`, `generator_realSelfAdjointSemigroup`, `realSelfAdjointSemigroup_symm`, `realSelfAdjointSemigroup_nonneg_inner`, `realSelfAdjointSemigroup_eq_of_generator`.
- `FractionalEvolution.realFracSemigroup`, `realFracPower`, `realFracSemigroup_symm`, `isSelfAdjoint_realFracPower`, `realFracPower_nonneg`, `realFracSemigroup_one`, `realFracPower_one`, `realSelfAdjointSemigroup_realFracPower`.
- `FractionalEvolution.domain_le_realFracPower_domain`, `mem_realFracPower_domain`, `realSelfAdjointSemigroup_eigen`, `realFracSemigroup_eigen`, `mem_realFracPower_domain_of_eigen`, `realFracPower_eigen`.
- `FractionalEvolution.realSelfAdjointSemigroup_mapsTo_cone`, `realFracSemigroup_mapsTo_cone`, `resolvent_realFracPower_mapsTo_cone`, `backwardEuler_realFracPower_mapsTo_cone`, `tendsto_backwardEuler_realFracPower`.
- `FractionalEvolution.realSelfAdjointSemigroup_mem_domain`, `realSelfAdjointSemigroup_comm_apply`, `mem_domain_realSelfAdjointSemigroup`, `norm_apply_realSelfAdjointSemigroup_le`, `mem_domain_apply_realSelfAdjointSemigroup`, `norm_apply_sq_realSelfAdjointSemigroup_le`, `applyRealSelfAdjointSemigroup`, `norm_applyRealSelfAdjointSemigroup_le`, `hasDerivAt_realSelfAdjointSemigroup_pos`, `hasDerivAt_applyRealSelfAdjointSemigroup_pos`, `continuousOn_applyRealSelfAdjointSemigroup`.
- `FractionalEvolution.exists_realFracPower_witness`.

**Literature-linked results**

- *theorem, close match* — Establishes m-dissipativity, symmetry, nonnegativity, spectral eigenfunction formulas, closed convex cone invariance, backward-Euler convergence, and positive-time analytic smoothing bounds for real self-adjoint fractional operator powers. (47 declarations; Kato 1961; Balakrishnan 1960; Komatsu 1966)

**Sources**: [Pazy 1983](https://doi.org/10.1007/978-1-4612-5561-1), *Semigroups of Linear Operators and Applications to Partial Differential Equations*; [Engel & Nagel 2000](https://doi.org/10.1007/b97696), *One-Parameter Semigroups for Linear Evolution Equations*; [Kato 1961](https://doi.org/10.2969/jmsj/01330246), *Fractional powers of dissipative operators*; [Balakrishnan 1960](https://doi.org/10.2140/pjm.1960.10.419), *Fractional powers of closed operators and the semigroups generated by them*; [Komatsu 1966](https://doi.org/10.2140/pjm.1966.19.285), *Fractional powers of operators*


### Right-Sided Riemann–Liouville and Caputo Fractional Calculus, $L^2$ Duality, and Caputo IBP

`PaperLib.Analysis.FractionalEvolution.RightCaputo` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalEvolution/RightCaputo.lean) · 59 public theorems · 5 definitions · 1,257 lines

Develops right-sided Riemann–Liouville and Caputo fractional operators on real normed spaces, causal Young convolution and $L^p(0, T)$ / $L^2(0, T)$ fractional integral boundedness, almost-everywhere fractional semigroup and injectivity laws on $L^2(0, T; E)$, Hilbert-space Fubini fractional adjointness, and $C^1([0, T], H)$ Caputo integration by parts.

**Main declarations**

- `MeasureTheory.timeReversal`, `MeasureTheory.rightRiemannLiouvilleIntegral`, `MeasureTheory.RightRiemannLiouvilleIntegrable`, `MeasureTheory.rightRiemannLiouvilleDeriv`, `MeasureTheory.rightCaputoDeriv`: time-reversal involution and right-sided Riemann–Liouville and Caputo fractional operators.
- `MeasureTheory.rightRiemannLiouvilleIntegral_eq_riemannLiouvilleIntegral_timeReversal`, `MeasureTheory.rightCaputoDeriv_eq_caputoDeriv_timeReversal`, `MeasureTheory.continuousOn_rightRiemannLiouvilleIntegral`, `MeasureTheory.rightRiemannLiouvilleIntegral_rightRiemannLiouvilleIntegral`: time-reversal duality, continuity, Euler Beta power rules, and fractional semigroup identity.
- `MeasureTheory.MemLp.causalConv_Ioo`, `MeasureTheory.integral_norm_sq_causalConv_le`, `MeasureTheory.MemLp.riemannLiouvilleIntegral_Ioo`, `MeasureTheory.MemLp.rightRiemannLiouvilleIntegral`, `MeasureTheory.riemannLiouvilleIntegral_riemannLiouvilleIntegral_ae`, `MeasureTheory.ae_eq_zero_of_riemannLiouvilleIntegral_ae_eq_zero`, `MeasureTheory.integral_inner_riemannLiouvilleIntegral_Ioo_eq`, `MeasureTheory.integral_inner_caputoDeriv_sub_rightCaputoDeriv`: causal Young $L^p$/$L^2$ estimates, $L^2$ fractional integral boundedness, a.e. semigroup and injectivity, Fubini fractional adjointness, and $C^1([0, T], H)$ Caputo integration by parts.

**Literature-linked results**

- *theorem, close match* — Establishes time-reversal duality, causal Young Lp convolution bounds, almost-everywhere semigroup and injectivity properties of fractional integrals, Fubini fractional adjointness, and Hilbert-space Caputo integration by parts. (59 declarations; Mainardi & Gorenflo 2000; Zhou & Jiao 2010; Arendt 1987)

**Sources**: [Diethelm 2010](https://doi.org/10.1007/978-3-642-14574-2), *The Analysis of Fractional Differential Equations*; [Hytönen, van Neerven, Veraar & Weis 2016](https://doi.org/10.1007/978-3-319-48520-1), *Analysis in Banach Spaces*; [Mainardi & Gorenflo 2000](https://doi.org/10.1016/s0377-0427(00)00294-6), *On Mittag-Leffler-type functions in fractional evolution processes*; [Zhou & Jiao 2010](https://doi.org/10.1016/j.nonrwa.2010.05.029), *Nonlocal Cauchy problem for fractional evolution equations*; [Arendt 1987](https://doi.org/10.1007/bf02774144), *Vector-valued Laplace transforms and Cauchy problems*


### Semilinear Mild Well-Posedness, Finite-Time Blow-Up, and Cone-Positivity Propagation

`PaperLib.Analysis.FractionalEvolution.SemilinearBlowUp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalEvolution/SemilinearBlowUp.lean) · 22 public theorems · 1 definitions · 1,187 lines

Domain-agnostic analytical foundations for semilinear abstract Cauchy problems `u'(t) = A u(t) + F(u(t))` driven by a strongly continuous semigroup `S` on a real Banach space, finite-time blow-up via Levine's concavity and Kaplan's eigenfunction methods, and closed convex cone propagation for linear nonautonomous Duhamel equations.

**Main declarations**

- `FractionalEvolution.IsSemilinearMildSolutionOn`: mild solution predicate on `[0, T]` with `_def`, `_iff`, `continuousOn`, `eq_integral`, `apply_zero`, `eqOn_duhamel`, `congr`, and `mono`.
- `FractionalEvolution.exists_semilinear_mild_solution_local`: Pazy local mild solution existence via the Banach fixed-point theorem on `C([0, T], X)`.
- `FractionalEvolution.unique_semilinear_mild_solution`: uniqueness of semilinear mild solutions on `[0, T]` under local Lipschitz continuity on closed balls.
- `FractionalEvolution.exists_semilinearMildSolutionOn_and_not_const`: concrete positive and negative witnesses on `ℝ` for `F(x) = x ^ 2`.
- `FractionalEvolution.levine_concavity_bound_Icc`, `FractionalEvolution.levine_concavity_blowup_Icc`, `FractionalEvolution.levine_concavity_blowup_Ico`: scalar Levine concavity bounds.
- `FractionalEvolution.levine_hilbert_blowup`, `FractionalEvolution.levine_hilbert_no_global`: Hilbert-space Levine virial blow-up and non-existence of global solutions.
- `FractionalEvolution.kaplan_ode_ge_initial`, `FractionalEvolution.kaplan_ode_blowup`, `FractionalEvolution.kaplan_jensen_rpow`, `FractionalEvolution.kaplan_eigenfunction_blowup`: Kaplan scalar ODI initial lower bound and finite-time blow-up bound, probability-space `L^p` Jensen inequality, and weighted eigenfunction blow-up.
- `FractionalEvolution.cone_positivity_of_linear_duhamel`, `FractionalEvolution.nonneg_of_hasDerivAt_ge_neg_mul`: Ferreira–de Pablo closed convex cone propagation via Picard iteration and scalar differential-inequality nonnegativity.

**Literature-linked results**

- *theorem, close match* — Proves local mild existence and uniqueness under local Lipschitz hypotheses, scalar and Hilbert-space Levine concavity blow-up theorems, Kaplan eigenfunction blow-up bounds, and closed convex cone positivity propagation. (22 declarations; Levine 1973; Kirane, Laskri & Tatar 2005)

**Sources**: [Pazy 1983](https://doi.org/10.1007/978-1-4612-5561-1), *Semigroups of Linear Operators and Applications to Partial Differential Equations*; [Quittner & Souplet 2019](https://doi.org/10.1007/978-3-030-18222-9), *Superlinear Parabolic Problems*; [Levine 1973](https://doi.org/10.1007/bf00263041), *Some nonexistence and instability theorems for solutions of formally parabolic equations of the form Put = -Au + F(u)*; [Kirane, Laskri & Tatar 2005](https://doi.org/10.1016/j.jmaa.2005.03.054), *Critical exponents of Fujita type for certain evolution equations and systems with spatio-temporal fractional derivatives*


### Classical and Strong Semilinear Well-Posedness via Graph-Norm and Smoothing Spaces

`PaperLib.Analysis.FractionalEvolution.SemilinearWellPosedness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalEvolution/SemilinearWellPosedness.lean) · 5 public theorems · 0 definitions · 1,148 lines

Establishes three local well-posedness theorems for semilinear evolution problems `u'(t) = -B u(t) + F(u(t))` driven by a nonnegative self-adjoint `B : H →ₗ.[ℝ] H`:

1. classical well-posedness (`exists_classical_semilinear_of_graphDom_lipschitz`, `unique_classical_semilinear_of_graphDom_lipschitz`) for nonlinearities locally Lipschitz on the graph domain `GraphDom B`;
2. Pazy's classical regularity theorem (`duhamel_isClassical_of_holder`) for inhomogeneous Duhamel integrals with Hölder-continuous forcing;
3. intermediate-space strong well-posedness (`exists_strong_semilinear_of_intermediate_space`, `unique_strong_semilinear_of_intermediate_space`) under analytic semigroup smoothing bounds.

**Main declarations**

- `FractionalEvolution.exists_classical_semilinear_of_graphDom_lipschitz`, `unique_classical_semilinear_of_graphDom_lipschitz`: graph-Lipschitz classical well-posedness.
- `FractionalEvolution.duhamel_isClassical_of_holder`: Pazy Hölder inhomogeneous classicality.
- `FractionalEvolution.exists_strong_semilinear_of_intermediate_space`, `unique_strong_semilinear_of_intermediate_space`: intermediate-space strong well-posedness.

**Literature-linked results**

- *theorem, close match* — Proves local classical existence and uniqueness under graph-domain Lipschitz hypotheses, classical regularity of inhomogeneous Duhamel integrals with Holder forcing, and strong semilinear well-posedness under intermediate-space smoothing bounds. (5 declarations; Kato 1961; Komatsu 1966; Arendt 1987)

**Sources**: [Pazy 1983](https://doi.org/10.1007/978-1-4612-5561-1), *Semigroups of Linear Operators and Applications to Partial Differential Equations*; [Engel & Nagel 2000](https://doi.org/10.1007/b97696), *One-Parameter Semigroups for Linear Evolution Equations*; [Kato 1961](https://doi.org/10.2969/jmsj/01330246), *Fractional powers of dissipative operators*; [Komatsu 1966](https://doi.org/10.2140/pjm.1966.19.285), *Fractional powers of operators*; [Arendt 1987](https://doi.org/10.1007/bf02774144), *Vector-valued Laplace transforms and Cauchy problems*


### Spectral Multipliers, Boundedness, and Compactness for Fractional Cosine Families

`PaperLib.Analysis.FractionalEvolution.SpectralCosineCompact` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalEvolution/SpectralCosineCompact.lean) · 21 public theorems · 0 definitions · 429 lines

Develops global operator-norm boundedness, spectral multiplier representations for the associated sine and Riemann–Liouville operator families $S_q(\theta)$ and $P_q(\theta)$, operator-norm continuity on $(0, \infty)$, operator compactness for $\theta > 0$ under cofinite eigenvalue divergence $\mu_i \to \infty$, boundary non-compactness at $\theta = 0$ in infinite dimensions, and a concrete realization on $\ell^2(\mathbb{N}, \mathbb{R})$.

**Main declarations**

- `HilbertBasis.exists_isUniformlyBounded_all`, `HilbertBasis.isExponentiallyBounded_fractionalCosineFamily`, `HilbertBasis.isUniformlyBoundedOn_fractionalCosineFamily`, `HilbertBasis.exists_isUniformlyBoundedOn_fractionalCosineFamily`: global and compact-interval uniform operator-norm boundedness for `fractionalCosineFamily`.
- `HilbertBasis.bdd_sinOp_symbol`, `HilbertBasis.bdd_rlOp_symbol`, `HilbertBasis.repr_sinOp_apply`, `HilbertBasis.hasSum_sinOp_apply`, `HilbertBasis.sinOp_basis`, `HilbertBasis.sinOp_eq_spectralMultiplier`, `HilbertBasis.repr_rlOp_apply`, `HilbertBasis.hasSum_rlOp_apply`, `HilbertBasis.rlOp_basis`, `HilbertBasis.rlOp_eq_spectralMultiplier`: spectral multiplier formulas for $S_q(\theta)$ and $P_q(\theta)$.
- `HilbertBasis.isCompactOperator_cosOp_of_pos`, `HilbertBasis.continuousOn_cosOp_Ioi`, `HilbertBasis.continuousOn_cosOp_Ioc`, `HilbertBasis.isCompactOperator_sinOp`, `HilbertBasis.isCompactOperator_rlOp`, `HilbertBasis.not_isCompactOperator_cosOp_zero`, `HilbertBasis.exists_compact_fractionalCosineFamily_l2Nat`: operator-norm continuity on $(0, \infty)$, compactness for $\theta > 0$, boundary non-compactness at $\theta = 0$ in infinite dimensions, and concrete $\ell^2(\mathbb{N}, \mathbb{R})$ realization.

**Literature-linked results**

- *theorem, close match* — Establishes global operator-norm boundedness, spectral multiplier formulas for the fractional sine and Riemann-Liouville families, positive-time operator compactness under divergent eigenvalues, and infinite-dimensional non-compactness at time zero. (21 declarations; Zhou & Jiao 2010; Mainardi & Gorenflo 2000; Arendt 1987)

**Sources**: [Arendt, Batty, Hieber & Neubrander 2011](https://doi.org/10.1007/978-3-0348-0087-7), *Vector-valued Laplace Transforms and Cauchy Problems*; [Engel & Nagel 2000](https://doi.org/10.1007/b97696), *One-Parameter Semigroups for Linear Evolution Equations*; [Zhou & Jiao 2010](https://doi.org/10.1016/j.nonrwa.2010.05.029), *Nonlocal Cauchy problem for fractional evolution equations*; [Mainardi & Gorenflo 2000](https://doi.org/10.1016/s0377-0427(00)00294-6), *On Mittag-Leffler-type functions in fractional evolution processes*; [Arendt 1987](https://doi.org/10.1007/bf02774144), *Vector-valued Laplace transforms and Cauchy problems*


### Subdiffusion Mittag-Leffler Kernels, Pollard Complete Monotonicity, and Weak Caputo ODEs

`PaperLib.Analysis.FractionalEvolution.SubdiffusionKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalEvolution/SubdiffusionKernel.lean) · 41 public theorems · 3 definitions · 1,290 lines

Flags: 1 formalization caveat

Develops Pollard's complete monotonicity and Stieltjes–Laplace theory for subdiffusion Mittag-Leffler kernels, exact Riemann–Liouville fractional integral laws and rational decay bounds, and $L^2$ well-posedness and weak Caputo uniqueness of the scalar subdiffusion ODE. Temporal continuity upgrades and the sharp $\gamma = 1 / 2$ regularity dichotomy live in `PaperLib.Analysis.FractionalEvolution.SubdiffusionRegularity`.

**Main declarations**

- `FractionalEvolution.isCompleteBernsteinFunction_rpow`: $s \mapsto s^\alpha$ is a complete Bernstein function on $[0, \infty)$ for $0 \le \alpha \le 1$.
- `FractionalEvolution.subdiffusionHomKernel`, `FractionalEvolution.subdiffusionSourceKernel`, `FractionalEvolution.scalarSubdiffusionSol`: homogeneous kernel $\mathcal{E}_{\gamma, \lambda}(t) = E_\gamma(-\lambda t^\gamma)$, source kernel $\mathcal{K}_{\gamma, \lambda}(t)$, and scalar Duhamel solution $\mathcal{S}_{\gamma, \lambda}$.
- `FractionalEvolution.isCompletelyMonotoneOnIoi_subdiffusionHomKernel`, `FractionalEvolution.subdiffusionHomKernel_pos`, `FractionalEvolution.subdiffusionHomKernel_le_inv_one_add`, `FractionalEvolution.mul_integral_subdiffusionHomKernel_sq_le`: Pollard complete monotonicity, strict positivity, rational decay, and uniform $\lambda$-weighted $L^2$ energy bound.
- `FractionalEvolution.subdiffusionSourceKernel_nonneg`, `FractionalEvolution.subdiffusionSourceKernel_le_rpow_div_gamma`, `FractionalEvolution.integral_mul_subdiffusionSourceKernel`, `FractionalEvolution.integral_subdiffusionSourceKernel_le`: source kernel positivity, singular power upper bound, exact $L^1(0, T)$ mass identity, and $\lambda^{-1}$ bound.
- `FractionalEvolution.memLp_scalarSubdiffusionSol`, `FractionalEvolution.mul_integral_scalarSubdiffusionSol_sq_le`, `FractionalEvolution.riemannLiouvilleIntegral_scalarSubdiffusionSol_sub`, `FractionalEvolution.ae_eq_zero_of_weakCaputo_homogeneous`: $L^2$ well-posedness, energy bound, weak Caputo Volterra identity, and uniqueness.

**Literature-linked results**

- *theorem, close match* — Proves complete Bernstein character of fractional powers, Pollard complete monotonicity and rational decay of the Mittag-Leffler relaxation kernel, L2 energy bounds, and weak Caputo Volterra uniqueness for scalar subdiffusion. (41 declarations; Pollard 1948; Mainardi & Gorenflo 2000)

**Sources**: [Diethelm 2010](https://doi.org/10.1007/978-3-642-14574-2), *The Analysis of Fractional Differential Equations*; [Schilling, Song & Vondracek 2012](https://doi.org/10.1515/9783110269338), *Bernstein Functions*; [Pollard 1948](https://doi.org/10.1090/s0002-9904-1948-09132-7), *The completely monotonic character of the Mittag-Leffler function E_a(-x)*; [Mainardi & Gorenflo 2000](https://doi.org/10.1016/s0377-0427(00)00294-6), *On Mittag-Leffler-type functions in fractional evolution processes*


