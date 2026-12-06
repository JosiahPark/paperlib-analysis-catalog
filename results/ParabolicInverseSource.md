# Parabolic Inverse Source

Area `PaperLib.Analysis.ParabolicInverseSource` of DeepMind's PaperLib: 15 modules, 168 public theorems, 28 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CarlemanEstimate` | 6 | Global Parabolic Carleman Estimates on Gauss--Green Domains |
| `DirichletApproximation` | 3 | Smooth $C^2(\mathbb{R}^n)$ Dirichlet Approximation from Weak Green's Identity |
| `DirichletTrace` | 4 | Smooth-Domain Normal Extensions, $H^1_0$ Divergence Lifting, and Rellich Trace Bounds |
| `FoldedConvolution` | 23 | Folded Temporal Kernel Convolutions and Strong $H^{2,1}$ Mollified Identities |
| `GlobalCarleman` | 10 | Global Fursikov--Imanuvilov Parabolic Carleman Estimates and Inverse Source Stability |
| `InverseSourceStability` | 8 | Bukhgeim--Klibanov Parabolic Inverse Source Stability |
| `LionsMagenesTrace` | 1 | Lions--Magenes $H^1(\Omega)$ Endpoint Trace Convergence for Strong $H^{2,1}$ Solutions |
| `MorsePhase` | 2 | Fursikov--Imanuvilov Global Morse Carleman Phase Functions |
| `ParabolicApproximation` | 1 | Globally $C^2$ Space--Time Homogeneous Dirichlet Approximation for Strong $H^{2,1}$ Solutions |
| `RellichMorawetz` | 25 | Pointwise Rellich--Morawetz Parabolic Carleman Divergence Identity |
| `SmoothBoundary` | 14 | Smooth-Boundary Outward Normals and `hnorm`-Free Parabolic Carleman Estimates |
| `StrongCarleman` | 1 | Strong $H^{2,1}$ Parabolic Carleman Estimate on Smooth Connected Domains |
| `StrongH21` | 15 | Strong $H^{2,1}$ Regularity and Weight-Free Exterior-Center Parabolic Stability |
| `TimeMollification` | 22 | Temporal Reflection, Smooth Mollification, and $L^2$ Convolution Convergence |
| `Weights` | 33 | Exponential Parabolic Carleman Weights, Operators, and Level-Set Gradients |

### Global Parabolic Carleman Estimates on Gauss--Green Domains

`PaperLib.Analysis.ParabolicInverseSource.CarlemanEstimate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParabolicInverseSource/CarlemanEstimate.lean) · 6 public theorems · 1 definitions · 1,134 lines

This module establishes dimension-independent ($n \ge 1$) global parabolic Carleman estimates for the heat operator $L_0 = \partial_t - \Delta$ and lower-order perturbations $L_{b,c} = \partial_t - \Delta - b \cdot \nabla - c$ on bounded open Euclidean Gauss--Green domains carried by `MeasureTheory.GaussGreenBundle`:

1. **Time-slice energy**: `carlemanSliceEnergy` and nonnegativity `carlemanSliceEnergy_nonneg`.
2. **Global parabolic Carleman estimate for $L_0$**: `parabolic_carleman_estimate` on any bounded open `IsGaussGreenBoundaryDomain` with partial boundary observation on a measurable subset $\Gamma \subseteq \partial\Omega$.
3. **Lower-order perturbation absorption**: `parabolic_carleman_estimate_perturbed` absorbing bounded measurable drift $b$ and zeroth-order potential $c$ for sufficiently large $s \ge s_1$.
4. **Active geometric witness**: `exists_carleman_geometry_unitBall2` verifying all Carleman geometric hypotheses on the two-dimensional Euclidean unit ball $B(0, 1) \subset \mathbb{R}^2$ with linear weight phase $d(x) = x_0 + 2$ and open eastern hemisphere observation boundary $\Gamma = \partial B(0, 1) \cap \{x_0 > 0\}$.

**Main declarations**

- `TauCeti.PDE.carlemanSliceEnergy`, `TauCeti.PDE.carlemanSliceEnergy_nonneg`
- `TauCeti.PDE.parabolic_carleman_estimate`
- `TauCeti.PDE.parabolic_carleman_estimate_perturbed`
- `TauCeti.PDE.exists_carleman_geometry_unitBall2`

**Literature-linked results**

- *theorem, close match* — Proves dimension-independent global parabolic Carleman estimates for the heat operator and lower-order bounded perturbations on Gauss-Green domains. (6 declarations; Isakov 1998; Yamamoto 2009; Emanuilov 1995)

**Sources**: [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Lions & Magenes 1972](https://doi.org/10.1007/978-3-642-65217-2), *Non-Homogeneous Boundary Value Problems and Applications*; [Isakov 1998](https://doi.org/10.1007/978-1-4899-0030-2), *Inverse Problems for Partial Differential Equations*; [Yamamoto 2009](https://doi.org/10.1088/0266-5611/25/12/123013), *Carleman estimates for parabolic equations and applications*; [Emanuilov 1995](https://doi.org/10.1070/sm1995v186n06abeh000047), *Controllability of parabolic equations*


### Smooth $C^2(\mathbb{R}^n)$ Dirichlet Approximation from Weak Green's Identity

`PaperLib.Analysis.ParabolicInverseSource.DirichletApproximation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParabolicInverseSource/DirichletApproximation.lean) · 3 public theorems · 0 definitions · 929 lines

Given a smooth bounded connected domain $\Omega \subset \mathbb{R}^n$ ($n \ge 1$) with Gauss--Green bundle $D$ and weak Dirichlet data $(u, g, L, h)$ satisfying $u \in L^2(\Omega)$, $g \in L^2(\Omega; \mathbb{R}^n)$, $L \in L^2(\Omega)$, $h \in L^2(\sigma)$, global divergence integration by parts (putting $(u, g)$ in $W^{1,2}_0(\Omega)$), and Green's first identity $\int_\Omega (L \psi + \langle g, \nabla \psi \rangle) = \int_{\partial\Omega} \psi h\,d\sigma$ for all $\psi \in C^1(\mathbb{R}^n)$, this module constructs globally $C^2(\mathbb{R}^n)$ functions $v_k$ vanishing on $\partial\Omega$ such that $v_k \to u$ in $L^2(\Omega)$, $\nabla v_k \to g$ in $L^2(\Omega; \mathbb{R}^n)$, $\Delta v_k \to L$ in $L^2(\Omega)$, and $\langle \nabla v_k, \nu \rangle \to h$ in $L^2(\partial\Omega)$.

**Main declarations**

- `ParabolicInverseSource.exists_contDiff_two_dirichlet_approx_of_green`
- `ParabolicInverseSource.elliptic_h1_energy_le_of_green`
- `ParabolicInverseSource.boundary_norm_gradient_sq_le_of_green`

**Literature-linked results**

- *theorem, close match* — Constructs global C^2(R^n) homogeneous Dirichlet approximations for weak Green-identity tuples and transfers H^1 and Rellich normal-trace bounds. (3 declarations; Lions & Magenes 1972; Friedrichs 1944)

**Sources**: [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Krylov 2008](https://doi.org/10.1090/gsm/096), *Lectures on Elliptic and Parabolic Equations in Sobolev Spaces*; [Lions & Magenes 1972](https://doi.org/10.1007/978-3-642-65217-2), *Non-Homogeneous Boundary Value Problems and Applications*; [Friedrichs 1944](https://doi.org/10.1090/s0002-9947-1944-0009701-0), *The identity of weak and strong extensions of differential operators*


### Smooth-Domain Normal Extensions, $H^1_0$ Divergence Lifting, and Rellich Trace Bounds

`PaperLib.Analysis.ParabolicInverseSource.DirichletTrace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParabolicInverseSource/DirichletTrace.lean) · 4 public theorems · 0 definitions · 1,238 lines

This module proves three boundary-regularity and elliptic trace pillars needed to approximate strong $H^{2,1}$ parabolic Dirichlet solutions by globally $C^2$ homogeneous Dirichlet functions:

1. **Global smooth outward-normal extension (`exists_smoothOutwardNormalExtension_of_smoothConnectedDomain`)**: for every dimension $n \ge 1$ and smooth bounded connected domain $\Omega \subset \mathbb{R}^n$ with Gauss--Green bundle $D$, there exists $\nu_{\mathrm{ext}} \in C^\infty(\mathbb{R}^n; \mathbb{R}^n)$ agreeing everywhere on $\partial\Omega$ with `(TauCeti.PDE.smoothNormalBundle hΩ.isSmoothBoundedDomain D).outwardNormal`.
2. **$H^1_0(\Omega)$ membership from global divergence IBP (`mem_w1p0Submodule_of_div_ibp`)**: if $(u, g) \in L^2(\Omega) \times L^2(\Omega; \mathbb{R}^n)$ satisfies $\int_\Omega u\,\mathrm{div}\,W = -\int_\Omega \langle g, W \rangle$ for all globally $C^1$ vector fields $W$, then zero extension lifts $(u, g)$ to $W^{1,2}(\mathbb{R}^n)$, and a smooth partition of unity with inward/outward boundary translations puts $(u, g) \in W^{1,2}_0(\Omega)$.
3. **Elliptic $H^1$ and Rellich trace bounds (`elliptic_h1_energy_le_of_contDiff_two_dirichlet`, `boundary_norm_gradient_sq_le_mul_laplacian_sq`)**: for every $v \in C^2(\mathbb{R}^n)$ vanishing on $\partial\Omega$, Poincaré's inequality and the Rellich vector field $R(v) = \|\nabla v\|^2 \nu_{\mathrm{ext}} - 2 \langle \nu_{\mathrm{ext}}, \nabla v \rangle \nabla v$ yield domain-only constants $C_{\mathrm{bulk}}, C_{\mathrm{tr}} > 0$ such that $\|v\|_{H^1(\Omega)}^2 \le C_{\mathrm{bulk}} \|\Delta v\|_{L^2(\Omega)}^2$ and $\|\partial_\nu v\|_{L^2(\partial\Omega)}^2 \le C_{\mathrm{tr}} \|\Delta v\|_{L^2(\Omega)}^2$.

**Main declarations**

- `ParabolicInverseSource.exists_smoothOutwardNormalExtension_of_smoothConnectedDomain`
- `ParabolicInverseSource.mem_w1p0Submodule_of_div_ibp`
- `ParabolicInverseSource.elliptic_h1_energy_le_of_contDiff_two_dirichlet`
- `ParabolicInverseSource.boundary_norm_gradient_sq_le_mul_laplacian_sq`

**Literature-linked results**

- *theorem, close match* — Proves global smooth outward-normal extensions, H^1_0 divergence lifting, and Rellich boundary normal-trace estimates on smooth connected domains. (4 declarations; Lions & Magenes 1972; Rellich 1940; Choulli 2009)

**Sources**: [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Isakov 1998](https://doi.org/10.1007/978-1-4899-0030-2), *Inverse Problems for Partial Differential Equations*; [Lions & Magenes 1972](https://doi.org/10.1007/978-3-642-65217-2), *Non-Homogeneous Boundary Value Problems and Applications*; [Rellich 1940](https://doi.org/10.1007/bf01181459), *Darstellung der Eigenwerte von Delta u + lambda u = 0 durch ein Randintegral*; [Choulli 2009](https://doi.org/10.1007/978-3-642-02460-3), *Une introduction aux problèmes inverses elliptiques et paraboliques*


### Folded Temporal Kernel Convolutions and Strong $H^{2,1}$ Mollified Identities

`PaperLib.Analysis.ParabolicInverseSource.FoldedConvolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParabolicInverseSource/FoldedConvolution.lean) · 23 public theorems · 3 definitions · 1,113 lines

This module develops temporal mollification with even endpoint reflection (`foldTime`) for square-integrable product fields and strong parabolic Sobolev functions `TauCeti.PDE.IsParabolicStrongH21Dirichlet` on finite time intervals $[a, b]$ ($a < b$):

1. **Folded temporal convolutions (`timeFoldConv`, `timeFoldDerivConv`)**: defines $(K_\varepsilon *_t^{\mathrm{fold}} F)(x, t) = \int_{a'}^{b'} K_\varepsilon(t - \tau)\, F(x, \theta_{a,b}(\tau))\,d\tau$ and its time-derivative kernel convolution using `deriv (scaledMollifier K ε)`, establishing joint measurability, slice $L^2(\mu)$ regularity, joint $L^2(\mu \otimes \mathrm{Leb}|_{[a,b]})$ integrability, everywhere temporal differentiability, and $L^2$ convergence (including $\partial_t z_\varepsilon \to \partial_t z$ via integration by parts in time).
2. **Strong $H^{2,1}$ mollified weak identities**: establishes pointwise-in-$t$ weak divergence integration by parts ($H^1_0(\Omega)$) and Green's first identity for both $(z_\varepsilon, g_\varepsilon, L_\varepsilon, h_\varepsilon)$ and $(\partial_t z_\varepsilon, \partial_t g_\varepsilon, \partial_t L_\varepsilon, \partial_t h_\varepsilon)$.

**Main declarations**

- `ParabolicInverseSource.timeFoldConv`, `ParabolicInverseSource.timeFoldConv_def`, `ParabolicInverseSource.timeFoldConv_apply`
- `ParabolicInverseSource.timeFoldDerivConv`, `ParabolicInverseSource.timeFoldDerivConv_def`, `ParabolicInverseSource.timeFoldDerivConv_apply`
- `ParabolicInverseSource.sq_intervalIntegral_le_mul_integral_sq`, `ParabolicInverseSource.integrableOn_sq_foldTime`
- `ParabolicInverseSource.measurable_timeFoldConv`, `ParabolicInverseSource.measurable_timeFoldDerivConv`
- `ParabolicInverseSource.memLp_timeFoldConv_slice`, `ParabolicInverseSource.memLp_timeFoldDerivConv_slice`
- `ParabolicInverseSource.integrableOn_sq_timeFoldConv`, `ParabolicInverseSource.integrableOn_sq_timeFoldDerivConv`
- `ParabolicInverseSource.hasDerivAt_timeFoldConv`, `ParabolicInverseSource.continuous_timeFoldDerivConv_slice`
- `ParabolicInverseSource.tendsto_timeFoldConv_L2`, `ParabolicInverseSource.tendsto_timeFoldConv_euclidean_L2`, `ParabolicInverseSource.tendsto_timeFoldDerivConv_L2_of_ftc`
- `ParabolicInverseSource.strongH21_bulk_sq_integrableOn`, `ParabolicInverseSource.strongH21_bdry_sq_integrableOn`
- `ParabolicInverseSource.timeFoldConv_strongH21_div_ibp`, `ParabolicInverseSource.timeFoldDerivConv_strongH21_div_ibp`, `ParabolicInverseSource.timeFoldConv_strongH21_green`, `ParabolicInverseSource.timeFoldDerivConv_strongH21_green`

**Literature-linked results**

- *theorem, related* — Proves L^2 slice/bulk regularity, temporal differentiation by parts, and pointwise-in-time weak Green identities for folded mollifications. (23 declarations; Lions & Magenes 1972; Friedrichs 1944)

**Sources**: [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Krylov 2008](https://doi.org/10.1090/gsm/096), *Lectures on Elliptic and Parabolic Equations in Sobolev Spaces*; [Lions & Magenes 1972](https://doi.org/10.1007/978-3-642-65217-2), *Non-Homogeneous Boundary Value Problems and Applications*; [Friedrichs 1944](https://doi.org/10.1090/s0002-9947-1944-0009701-0), *The identity of weak and strong extensions of differential operators*


### Global Fursikov--Imanuvilov Parabolic Carleman Estimates and Inverse Source Stability

`PaperLib.Analysis.ParabolicInverseSource.GlobalCarleman` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParabolicInverseSource/GlobalCarleman.lean) · 10 public theorems · 0 definitions · 1,460 lines

This module establishes under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`) the global parabolic Carleman estimate and Bukhgeim--Klibanov inverse source stability and uniqueness theory on arbitrary smooth bounded connected domains $\Omega \subset \mathbb{R}^n$ ($n \ge 1$) with lateral Neumann observations on an arbitrary nonempty relatively open boundary patch $\Gamma \subseteq \partial\Omega$, in `IsParabolicStrongH21Dirichlet` and with $L^2_t L^\infty_x$ zero-order potentials:

1. **Morse Phase Sharpness Counterexamples**: `not_exists_morse_carleman_phase_empty_observation` (sharpness of `Γ.Nonempty`) and `not_exists_morse_carleman_phase_disconnected` (sharpness of `IsSmoothConnectedDomain Ω`).
2. **Unit-Ball Spherical-Cap Base Cases**: `parabolic_carleman_estimate_unitBall_cap` and `parabolic_inverse_source_holder_stability_unitBall_cap` on $B(0, 1) \subset \mathbb{R}^n$ ($n \ge 2$) via the exterior center $x_{\mathrm{ext}} = -2 e_0$.
3. **Global Fursikov--Imanuvilov Parabolic Carleman Estimate**: `fursikov_imanuvilov_global_carleman` proves the Fursikov--Imanuvilov (1996, Ch. 1, Lemma 1.1 & Theorem 1.1) / Imanuvilov (1995, *Sb. Math.* 186(6)) boundary-adapted Morse phase and global strong $H^{2,1}$ parabolic Carleman estimate by combining `exists_fursikov_imanuvilov_morsePhase` with `parabolic_carleman_estimate_strongH21`.
4. **Global Perturbed Carleman, H\"older Stability, and Uniqueness**: `global_parabolic_carleman_estimate_perturbed` (absorbing $L^\infty$ drift and $L^2_t L^\infty_x$ potential), `global_parabolic_carleman_estimate_perturbed_const`, `global_parabolic_inverse_source_holder_stability` ($\overline{\Omega_0} \subseteq \Omega \cup \Gamma$), `global_parabolic_inverse_source_uniqueness`, and `global_parabolic_inverse_source_uniqueness_full`.

**Main declarations**

- `TauCeti.PDE.not_exists_morse_carleman_phase_empty_observation`, `TauCeti.PDE.not_exists_morse_carleman_phase_disconnected`
- `TauCeti.PDE.parabolic_carleman_estimate_unitBall_cap`, `TauCeti.PDE.parabolic_inverse_source_holder_stability_unitBall_cap`
- `TauCeti.PDE.fursikov_imanuvilov_global_carleman`
- `TauCeti.PDE.global_parabolic_carleman_estimate_perturbed`, `TauCeti.PDE.global_parabolic_carleman_estimate_perturbed_const`, `TauCeti.PDE.global_parabolic_inverse_source_holder_stability`, `TauCeti.PDE.global_parabolic_inverse_source_uniqueness`, `TauCeti.PDE.global_parabolic_inverse_source_uniqueness_full`

**Literature-linked results**

- *theorem, close match* — Proves global Fursikov-Imanuvilov Carleman estimates and Bukhgeim-Klibanov conditional Holder stability with lateral Neumann patch observations. (10 declarations; Emanuilov 1995; Imanuvilov & Yamamoto 1998; Yamamoto 2009)

**Sources**: [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Choulli 2009](https://doi.org/10.1007/978-3-642-02460-3), *Une introduction aux problèmes inverses elliptiques et paraboliques*; [Emanuilov 1995](https://doi.org/10.1070/sm1995v186n06abeh000047), *Controllability of parabolic equations*; [Imanuvilov & Yamamoto 1998](https://doi.org/10.1088/0266-5611/14/5/009), *Lipschitz stability in inverse parabolic problems by the Carleman estimate*; [Yamamoto 2009](https://doi.org/10.1088/0266-5611/25/12/123013), *Carleman estimates for parabolic equations and applications*


### Bukhgeim--Klibanov Parabolic Inverse Source Stability

`PaperLib.Analysis.ParabolicInverseSource.InverseSourceStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParabolicInverseSource/InverseSourceStability.lean) · 8 public theorems · 0 definitions · 1,200 lines

This module proves the dimension-independent ($n \ge 1$) (under standard Lean axioms) Bukhgeim--Klibanov conditional H\"older stability and uniqueness pipeline for parabolic inverse source problems on arbitrary bounded open Euclidean Gauss--Green domains:

1. **Temporal slice bound**: `integral_sq_mul_carlemanWeight_slice_le` bounds the weighted central-time slice $\int_\Omega z(x, t_0)^2 w(x, t_0)\,dx$ by the initial-time slice energy plus $O(s^{-1})$ times the full Carleman left-hand side via the fundamental theorem of calculus on $[t_0 - \delta, t_0]$ and AM--GM.
2. **Real-analysis optimization**: `eq_zero_of_exponential_tradeoff_zero` and `conditional_holder_stability_of_exponential_tradeoff` convert any Carleman exponential trade-off $A^2 \le C (e^{2 s \alpha} D^2 + e^{-2 s \gamma} M^2)$ ($s \ge s_0$) into the sharp conditional H\"older bound $A \le \max(\sqrt{2 C}, e^{s_0 \gamma}) M^{1 - \kappa} D^\kappa$ with $\kappa = \gamma / (\alpha + \gamma) \in (0, 1)$, and uniqueness $A = 0$ when $D = 0$.
3. **Weighted inverse source estimate, conditional H\"older stability, and uniqueness**: `parabolic_inverse_source_weighted_bound`, `parabolic_inverse_source_holder_stability`, `parabolic_inverse_source_holder_stability_of_le`, and `parabolic_inverse_source_uniqueness` absorb the spatial source $f$ from $L_{b,c} z = R_t f$ and $r_0 |f| \le |z(\cdot, t_0)| + |g_0|$ into the Carleman estimate and deduce conditional H\"older stability and uniqueness on any measurable subdomain $\Omega_0 \subseteq \Omega$ where the weight dominates its endpoint values.
4. **Active geometric witness**: `exists_inverse_source_geometry_unitBall2` verifies all inverse-source geometric separation hypotheses on the two-dimensional unit ball $B(0, 1) \subset \mathbb{R}^2$ with $d(x) = x_0 + 2$, $\Gamma = S^1 \cap \{x_0 > 0\}$, $\Omega_0 = B(0, 1) \cap \{x_0 > 1/2\}$, and $\beta = \delta = 1$.

**Main declarations**

- `TauCeti.PDE.integral_sq_mul_carlemanWeight_slice_le`
- `TauCeti.PDE.eq_zero_of_exponential_tradeoff_zero`
- `TauCeti.PDE.conditional_holder_stability_of_exponential_tradeoff`
- `TauCeti.PDE.parabolic_inverse_source_weighted_bound`
- `TauCeti.PDE.parabolic_inverse_source_holder_stability`
- `TauCeti.PDE.parabolic_inverse_source_holder_stability_of_le`
- `TauCeti.PDE.parabolic_inverse_source_uniqueness`
- `TauCeti.PDE.exists_inverse_source_geometry_unitBall2`

**Literature-linked results**

- *theorem, close match* — Establishes central-time weighted slice bounds and the Bukhgeim-Klibanov conditional Holder stability and uniqueness pipeline. (8 declarations; Isakov 1998; Klibanov 1992; Imanuvilov & Yamamoto 1998)

**Sources**: [Lions & Magenes 1972](https://doi.org/10.1007/978-3-642-65217-2), *Non-Homogeneous Boundary Value Problems and Applications*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Isakov 1998](https://doi.org/10.1007/978-1-4899-0030-2), *Inverse Problems for Partial Differential Equations*; [Klibanov 1992](https://doi.org/10.1088/0266-5611/8/4/009), *Inverse problems and Carleman estimates*; [Imanuvilov & Yamamoto 1998](https://doi.org/10.1088/0266-5611/14/5/009), *Lipschitz stability in inverse parabolic problems by the Carleman estimate*


### Lions--Magenes $H^1(\Omega)$ Endpoint Trace Convergence for Strong $H^{2,1}$ Solutions

`PaperLib.Analysis.ParabolicInverseSource.LionsMagenesTrace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParabolicInverseSource/LionsMagenesTrace.lean) · 1 public theorems · 0 definitions · 1,241 lines

This module establishes the Lions--Magenes endpoint $H^1(\Omega)$ trace convergence for folded temporal mollifications of any strong parabolic Sobolev Dirichlet function `TauCeti.PDE.IsParabolicStrongH21Dirichlet` on $\Omega \times [a, b]$ ($a < b$):

- At both temporal endpoints $t_0 \in \{a, b\}$, the mollified solutions $z_{\varepsilon_k}(\cdot, t_0)$ converge to $z(\cdot, t_0)$ in $L^2(\Omega)$ (from the temporal fundamental theorem of calculus and Cauchy--Schwarz) and their mollified spatial gradients $g_{\varepsilon_k}(\cdot, t_0)$ converge to $\nabla_x z(\cdot, t_0)$ in $L^2(\Omega; \mathbb{R}^n)$ (by lifting the time-derivative differences into $W^{1,2}_0(\Omega)$ via `mem_w1p0Submodule_of_div_ibp`, testing Green's first identity for $z_{\varepsilon_j} - z_{\varepsilon_k}$ against smooth compactly supported approximants, and integrating the resulting energy identity in time).

**Main declarations**

- `ParabolicInverseSource.tendsto_timeFoldConv_endpoints_strongH21`

**Literature-linked results**

- *theorem, close match* — Proves Lions-Magenes H^1(Omega) endpoint trace convergence at initial and terminal times for folded temporal mollifications of strong H^{2,1} functions. (1 declaration; Lions & Magenes 1972; Yamamoto 2009)

**Sources**: [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Krylov 2008](https://doi.org/10.1090/gsm/096), *Lectures on Elliptic and Parabolic Equations in Sobolev Spaces*; [Lions & Magenes 1972](https://doi.org/10.1007/978-3-642-65217-2), *Non-Homogeneous Boundary Value Problems and Applications*; [Yamamoto 2009](https://doi.org/10.1088/0266-5611/25/12/123013), *Carleman estimates for parabolic equations and applications*


### Fursikov--Imanuvilov Global Morse Carleman Phase Functions

`PaperLib.Analysis.ParabolicInverseSource.MorsePhase` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParabolicInverseSource/MorsePhase.lean) · 2 public theorems · 0 definitions · 1,458 lines

This module proves Fursikov--Imanuvilov (1996, Ch. 1, Lemma 1.1) and Imanuvilov (1995) in every dimension $n \ge 1$: for any smooth bounded connected domain $\Omega \subset \mathbb{R}^n$, any nonempty relatively open boundary observation patch $\Gamma \subseteq \partial\Omega$, and any compact subset $K \subseteq \Omega \cup \Gamma$, there exists a global $C^4$ (in fact $C^\infty$) weight function $d : \mathbb{R}^n \to \mathbb{R}$ satisfying:

- uniform non-degeneracy $\|\nabla d(x)\| \ge c_d > 0$ on $\overline{\Omega}$,
- strict positivity $d(x) > 0$ on $\Omega \cup K$, and
- homogeneous Dirichlet vanishing $d(x) = 0$ on $\partial\Omega \setminus \Gamma$.

**Main declarations**

- `ParabolicInverseSource.exists_Ioo_of_isSmoothConnectedDomain_oneDim`: every one-dimensional smooth bounded connected domain in `EuclideanSpace ℝ (Fin 1)` is a bounded open interval `{x | a < x 0 ∧ x 0 < b}` with `a < b`.
- `ParabolicInverseSource.exists_fursikov_imanuvilov_morsePhase`: constructs the global boundary-adapted critical-point-free Morse weight `d` and gradient lower bound `c_d > 0` for all `1 ≤ n`.

**Literature-linked results**

- *theorem, close match* — Constructs global C^infty critical-point-free Carleman phase functions adapted to arbitrary nonempty open boundary patches in every dimension. (2 declarations; Emanuilov 1995; Imanuvilov & Yamamoto 1998)

**Sources**: [Isakov 1998](https://doi.org/10.1007/978-1-4899-0030-2), *Inverse Problems for Partial Differential Equations*; [Choulli 2009](https://doi.org/10.1007/978-3-642-02460-3), *Une introduction aux problèmes inverses elliptiques et paraboliques*; [Emanuilov 1995](https://doi.org/10.1070/sm1995v186n06abeh000047), *Controllability of parabolic equations*; [Imanuvilov & Yamamoto 1998](https://doi.org/10.1088/0266-5611/14/5/009), *Lipschitz stability in inverse parabolic problems by the Carleman estimate*


### Globally $C^2$ Space--Time Homogeneous Dirichlet Approximation for Strong $H^{2,1}$ Solutions

`PaperLib.Analysis.ParabolicInverseSource.ParabolicApproximation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParabolicInverseSource/ParabolicApproximation.lean) · 1 public theorems · 1 definitions · 1,474 lines

Given a smooth bounded connected domain $\Omega \subset \mathbb{R}^n$ ($n \ge 1$) with Gauss--Green bundle $D$, $a < b$, and any strong parabolic Sobolev Dirichlet function `TauCeti.PDE.IsParabolicStrongH21Dirichlet Ω D a b z`, this module constructs a sequence of globally $C^2(\mathbb{R}^n \times \mathbb{R})$ functions $v_k$ satisfying exact homogeneous Dirichlet boundary conditions $v_k = 0$ on $\partial\Omega \times [a, b]$ and converging to $z$:

- in $L^2(a, b; L^2(\Omega))$ for $v_k$, $\nabla_x v_k$, $\partial_t v_k$, and $\Delta_x v_k$,
- in $L^2(a, b; L^2(\partial\Omega))$ for the normal trace $\langle \nabla_x v_k, \nu \rangle$,
- and in $H^1(\Omega)$ at both temporal endpoints $t \in \{a, b\}$.

**Main declarations**

- `ParabolicInverseSource.exists_contDiff_two_parabolic_approx`

**Literature-linked results**

- *theorem, close match* — Constructs global C^2 space-time functions vanishing on the lateral boundary and converging simultaneously in H^{2,1}, boundary trace, and endpoint H^1 norms. (1 declaration; Lions & Magenes 1972; Yamamoto 2009)

**Sources**: [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Ladyzhenskaya, Solonnikov & Ural'tseva 1968](https://doi.org/10.1090/mmono/023), *Linear and Quasi-linear Equations of Parabolic Type*; [Lions & Magenes 1972](https://doi.org/10.1007/978-3-642-65217-2), *Non-Homogeneous Boundary Value Problems and Applications*; [Yamamoto 2009](https://doi.org/10.1088/0266-5611/25/12/123013), *Carleman estimates for parabolic equations and applications*


### Pointwise Rellich--Morawetz Parabolic Carleman Divergence Identity

`PaperLib.Analysis.ParabolicInverseSource.RellichMorawetz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParabolicInverseSource/RellichMorawetz.lean) · 25 public theorems · 5 definitions · 1,196 lines

This module establishes the dimension-independent ($n \ge 1$) symmetric--skew decomposition of the exponentially conjugated heat operator and its exact pointwise Rellich--Morawetz divergence identity:

1. **Symmetric--skew splitting**: `carlemanConjPot` ($q = \|\nabla_x \psi\|^2 + \partial_t \psi$), `carlemanSymOp` ($M_1 v = -\Delta_x v - q v$), `carlemanSkewOp` ($M_2 v = \partial_t v + 2 \langle \nabla_x \psi, \nabla_x v \rangle + 2 (\Delta_x \psi) v$), and the exact additive decomposition `carlemanSymOp_add_carlemanSkewOp`.
2. **Space-time regularity helpers**: `contDiff_deriv_time`, `contDiff_gradient_space`, `contDiff_laplacian_space`, `contDiff_carlemanConjPot`, `contDiff_carlemanFluxField`, `continuous_deriv_carlemanEnergy`, and `hasDerivAt_carlemanEnergy_time`.
3. **Pointwise divergence identity**: `carlemanFluxField`, `carlemanZeroOrderPot`, and `carleman_pointwise_identity` decomposing $2 (M_1 v)(M_2 v)$ into a time derivative, a spatial Fr\'echet divergence, a Hessian quadratic form, and a zero-order bulk potential.
4. **Boundary normal-flux reduction**: `inner_carlemanFluxField_eq_of_boundary_zero`, showing that under homogeneous Dirichlet data with normal-aligned gradient the outward normal flux simplifies to $2 \langle \nabla_x \psi, \nu \rangle (\partial_\nu v)^2$.

**Main declarations**

- `TauCeti.PDE.carlemanConjPot`, `TauCeti.PDE.carlemanSymOp`, `TauCeti.PDE.carlemanSkewOp`, `TauCeti.PDE.carlemanSymOp_add_carlemanSkewOp`
- `TauCeti.PDE.carlemanFluxField`, `TauCeti.PDE.carlemanZeroOrderPot`
- `TauCeti.PDE.contDiff_deriv_time`, `TauCeti.PDE.contDiff_gradient_space`, `TauCeti.PDE.contDiff_laplacian_space`, `TauCeti.PDE.contDiff_carlemanConjPot`, `TauCeti.PDE.contDiff_carlemanFluxField`
- `TauCeti.PDE.carleman_pointwise_identity`, `TauCeti.PDE.inner_carlemanFluxField_eq_of_boundary_zero`, `TauCeti.PDE.continuous_deriv_carlemanEnergy`, `TauCeti.PDE.continuous_deriv_carlemanEnergy_time`, `TauCeti.PDE.hasDerivAt_carlemanEnergy_time`, `TauCeti.PDE.carlemanZeroOrderPot_smul_carlemanPhi`, `TauCeti.PDE.carleman_pointwise_back_bound`

**Literature-linked results**

- *theorem, close match* — Establishes the exact pointwise Rellich-Morawetz parabolic Carleman divergence identity relating symmetric-skew commutators to boundary fluxes. (25 declarations; Klibanov 1992; Rellich 1940; Lax, Morawetz & Phillips 1963)

**Sources**: [Isakov 1998](https://doi.org/10.1007/978-1-4899-0030-2), *Inverse Problems for Partial Differential Equations*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Klibanov 1992](https://doi.org/10.1088/0266-5611/8/4/009), *Inverse problems and Carleman estimates*; [Rellich 1940](https://doi.org/10.1007/bf01181459), *Darstellung der Eigenwerte von Delta u + lambda u = 0 durch ein Randintegral*; [Lax, Morawetz & Phillips 1963](https://doi.org/10.1002/cpa.3160160407), *Exponential decay of solutions of the wave equation in the exterior of a star-shaped obstacle*


### Smooth-Boundary Outward Normals and `hnorm`-Free Parabolic Carleman Estimates

`PaperLib.Analysis.ParabolicInverseSource.SmoothBoundary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParabolicInverseSource/SmoothBoundary.lean) · 14 public theorems · 5 definitions · 1,205 lines

This module bridges smooth Euclidean domain geometry (`IsSmoothBoundedDomain`) with Gauss--Green boundary bundles (`IsGaussGreenBoundaryDomain`) and eliminates manual boundary-gradient alignment hypotheses from parabolic Carleman and Bukhgeim--Klibanov inverse source estimates:

1. **Smooth outward-normal identification (`smoothNormalBundle`)**: on any smooth bounded domain $\Omega \subset \mathbb{R}^n$ carrying a Gauss--Green bundle $D$, testing the divergence theorem against exponentially decaying boundary-layer fields $e^{k \varphi} W$ identifies `D.outwardNormal` $D.\mathrm{boundaryMeasure}$-almost everywhere on each boundary flattening chart with the normalized level-set gradient $\|\nabla\varphi\|^{-1} \nabla\varphi$. Gluing a finite chart cover of the compact boundary $\partial\Omega$ produces `smoothNormalBundle hΩ D`, which preserves `D.boundaryMeasure`, agrees $D.\mathrm{boundaryMeasure}$-almost everywhere with `D.outwardNormal`, satisfies `IsGaussGreenBoundaryDomain`, aligns $C^1$ Dirichlet boundary gradients with its outward normal everywhere on $\partial\Omega$, and satisfies $\langle \nabla d, \nu \rangle \le 0$ wherever $d \ge 0$ in $\Omega$ vanishes on $\partial\Omega$.
2. **`hnorm`-free Carleman and Bukhgeim--Klibanov inverse source estimates**: `parabolic_carleman_estimate_of_smoothDomain`, `parabolic_carleman_estimate_perturbed_of_smoothDomain`, `parabolic_inverse_source_holder_stability_of_smoothDomain`, `parabolic_inverse_source_holder_stability_of_le_of_smoothDomain`, `parabolic_inverse_source_uniqueness_of_smoothDomain`, and `parabolic_inverse_source_holder_stability_auto` eliminate the boundary normal-alignment hypothesis and construct $(\beta, \lambda, \Phi_{\mathrm{end}}, \Phi_0, \Phi_{\max})$ automatically on smooth bounded domains.

**Main declarations**

- `TauCeti.PDE.smoothNormalBundle`, `TauCeti.PDE.smoothNormalBundle_boundaryMeasure`, `TauCeti.PDE.smoothNormalBundle_outwardNormal_ae_eq`, `TauCeti.PDE.isGaussGreenBoundaryDomain_smoothNormalBundle`, `TauCeti.PDE.gradient_eq_inner_smoothNormalBundle_of_eq_zero`, `TauCeti.PDE.inner_gradient_smoothNormalBundle_nonpos_of_eq_zero`
- `TauCeti.PDE.parabolic_carleman_estimate_of_smoothDomain`, `TauCeti.PDE.parabolic_carleman_estimate_perturbed_of_smoothDomain`, `TauCeti.PDE.parabolic_inverse_source_holder_stability_of_smoothDomain`, `TauCeti.PDE.parabolic_inverse_source_holder_stability_of_le_of_smoothDomain`, `TauCeti.PDE.parabolic_inverse_source_uniqueness_of_smoothDomain`, `TauCeti.PDE.parabolic_inverse_source_holder_stability_auto`

**Literature-linked results**

- *theorem, related* — Eliminates auxiliary normal-alignment hypotheses from parabolic Carleman and Bukhgeim-Klibanov inverse source estimates. (14 declarations; Isakov 1998; Choulli 2009)

**Sources**: [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Lions & Magenes 1972](https://doi.org/10.1007/978-3-642-65217-2), *Non-Homogeneous Boundary Value Problems and Applications*; [Isakov 1998](https://doi.org/10.1007/978-1-4899-0030-2), *Inverse Problems for Partial Differential Equations*; [Choulli 2009](https://doi.org/10.1007/978-3-642-02460-3), *Une introduction aux problèmes inverses elliptiques et paraboliques*


### Strong $H^{2,1}$ Parabolic Carleman Estimate on Smooth Connected Domains

`PaperLib.Analysis.ParabolicInverseSource.StrongCarleman` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParabolicInverseSource/StrongCarleman.lean) · 1 public theorems · 0 definitions · 612 lines

This module lifts `TauCeti.PDE.parabolic_carleman_estimate_of_smoothDomain` from $C^2(\mathbb{R}^n \times \mathbb{R})$ functions to arbitrary strong parabolic Sobolev Dirichlet functions `TauCeti.PDE.IsParabolicStrongH21Dirichlet Ω D (t₀ - δ) (t₀ + δ) z` via the global $C^2$ space--time Dirichlet approximation `ParabolicInverseSource.exists_contDiff_two_parabolic_approx` and a general bounded-weight $L^2$-norm stability lemma (`Lp` reverse triangle inequality).

**Main declarations**

- `ParabolicInverseSource.parabolic_carleman_estimate_strongH21`

**Literature-linked results**

- *theorem, close match* — Lifts global parabolic Carleman inequalities from C^2 functions to all strong H^{2,1} homogeneous Dirichlet solutions via space-time approximation. (1 declaration; Isakov 1998; Yamamoto 2009; Imanuvilov & Yamamoto 1998)

**Sources**: [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Choulli 2009](https://doi.org/10.1007/978-3-642-02460-3), *Une introduction aux problèmes inverses elliptiques et paraboliques*; [Isakov 1998](https://doi.org/10.1007/978-1-4899-0030-2), *Inverse Problems for Partial Differential Equations*; [Yamamoto 2009](https://doi.org/10.1088/0266-5611/25/12/123013), *Carleman estimates for parabolic equations and applications*; [Imanuvilov & Yamamoto 1998](https://doi.org/10.1088/0266-5611/14/5/009), *Lipschitz stability in inverse parabolic problems by the Carleman estimate*


### Strong $H^{2,1}$ Regularity and Weight-Free Exterior-Center Parabolic Stability

`PaperLib.Analysis.ParabolicInverseSource.StrongH21` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParabolicInverseSource/StrongH21.lean) · 15 public theorems · 2 definitions · 904 lines

This module establishes two core layers of the parabolic Carleman and Bukhgeim--Klibanov inverse source theory on smooth bounded domains:

1. **Strong $H^{2,1}$ parabolic Dirichlet space (`IsParabolicStrongH21Dirichlet`)**: defines the anisotropic parabolic Sobolev Dirichlet class $L^2(I; H^2(\Omega) \cap H^1_0(\Omega)) \cap H^1(I; L^2(\Omega))$ on $\Omega \times [t_1, t_2]$, proves that every $C^2$ homogeneous Dirichlet function belongs to it (`IsParabolicStrongH21Dirichlet.of_contDiff_two`), and extends the uniform Carleman-weighted $L^2(\Omega)$ slice estimate to all strong $H^{2,1}$ functions and all slices $t \in [t_0 - \delta, t_0 + \delta]$ (`integral_sq_mul_carlemanWeight_slice_le_of_strongH21`) via 1D Fubini integration by parts on Lebesgue primitives.
2. **Weight-free exterior-center Carleman and inverse source stability**: constructs the canonical radial weight $d_{x_0}(x) = \frac{1}{2}\|x - x_0\|^2$ (`exteriorRadialWeight`) for any exterior center $x_0 \notin \overline{\Omega}$, proving globally nonvanishing gradient on $\overline{\Omega}$ and deriving completely $d$-free, $c_d$-free, $(\beta, \lambda, \Phi)$-free, and `hnorm`-free global Carleman (`parabolic_carleman_estimate_exteriorCenter`), conditional H\"older stability (`parabolic_inverse_source_holder_stability_exteriorCenter`), and uniqueness (`parabolic_inverse_source_uniqueness_exteriorCenter`) theorems on arbitrary smooth bounded domains $\Omega \subset \mathbb{R}^n$ of any dimension and topology.

**Main declarations**

- `TauCeti.PDE.IsParabolicStrongH21Dirichlet`, `TauCeti.PDE.isParabolicStrongH21Dirichlet_def`, `TauCeti.PDE.isParabolicStrongH21Dirichlet_iff`, `TauCeti.PDE.IsParabolicStrongH21Dirichlet.of_contDiff_two`, `TauCeti.PDE.intervalIntegral_primitive_ibp`, `TauCeti.PDE.integral_sq_mul_carlemanWeight_slice_le_of_strongH21`
- `TauCeti.PDE.exteriorRadialWeight`, `TauCeti.PDE.exteriorRadialWeight_def`, `TauCeti.PDE.exteriorRadialWeight_apply`, `TauCeti.PDE.contDiff_exteriorRadialWeight`, `TauCeti.PDE.gradient_exteriorRadialWeight`, `TauCeti.PDE.parabolic_carleman_estimate_exteriorCenter`, `TauCeti.PDE.parabolic_inverse_source_holder_stability_exteriorCenter`, `TauCeti.PDE.parabolic_inverse_source_uniqueness_exteriorCenter`

**Literature-linked results**

- *theorem, close match* — Proves membership of C^2 Dirichlet functions in strong H^{2,1} and establishes weight-free exterior-center parabolic stability estimates. (15 declarations; Lions & Magenes 1972; Yamamoto 2009)

**Sources**: [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Ladyzhenskaya, Solonnikov & Ural'tseva 1968](https://doi.org/10.1090/mmono/023), *Linear and Quasi-linear Equations of Parabolic Type*; [Lions & Magenes 1972](https://doi.org/10.1007/978-3-642-65217-2), *Non-Homogeneous Boundary Value Problems and Applications*; [Isakov 1998](https://doi.org/10.1007/978-1-4899-0030-2), *Inverse Problems for Partial Differential Equations*; [Yamamoto 2009](https://doi.org/10.1088/0266-5611/25/12/123013), *Carleman estimates for parabolic equations and applications*


### Temporal Reflection, Smooth Mollification, and $L^2$ Convolution Convergence

`PaperLib.Analysis.ParabolicInverseSource.TimeMollification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParabolicInverseSource/TimeMollification.lean) · 22 public theorems · 5 definitions · 1,397 lines

Flags: 1 formalization caveat

This module provides reusable 1D temporal mollification and even-reflection primitives on finite time intervals $[a, b]$ ($a < b$):

1. **Standard even smooth mollifier (`exists_even_smooth_mollifier`, `scaledMollifier`)**: constructs $\rho \in C^\infty(\mathbb{R})$ with $\rho \ge 0$, $\rho(-t) = \rho(t)$, $\mathrm{supp}(\rho) \subseteq [-1, 1]$, and $\int_{-1}^1 \rho(t)\,dt = 1$, together with rescalings $\rho_\varepsilon(t) = \varepsilon^{-1} \rho(t / \varepsilon)$.
2. **Even endpoint time reflection (`foldTime`, `foldTimeDeriv`)**: maps $[a - \frac{b-a}{2}, b + \frac{b-a}{2}]$ continuously and two-to-one onto $[a, b]$, preserving interval integrability, Lebesgue null sets, and absolute continuity (fundamental theorem of calculus primitives).
3. **$L^2$ temporal convolution convergence (`tendsto_timeConv_L2`, `tendsto_timeConv_euclidean_L2`)**: for any finite measure space $(X, \mu)$ and any scalar or Euclidean-valued $F \in L^2(\mu \otimes \mathrm{Leb}|_{[a - \varepsilon_0, b + \varepsilon_0]})$, the temporal mollifications $\rho_{\varepsilon_k} *_t F$ converge to $F$ in $L^2(\mu \otimes \mathrm{Leb}|_{[a, b]})$.

**Main declarations**

- `ParabolicInverseSource.exists_even_smooth_mollifier`
- `ParabolicInverseSource.scaledMollifier`, `ParabolicInverseSource.scaledMollifier_def`, `ParabolicInverseSource.scaledMollifier_apply`
- `ParabolicInverseSource.foldTime`, `ParabolicInverseSource.foldTime_def`, `ParabolicInverseSource.foldTime_apply`
- `ParabolicInverseSource.foldTimeDeriv`, `ParabolicInverseSource.foldTimeDeriv_def`, `ParabolicInverseSource.foldTimeDeriv_apply`
- `ParabolicInverseSource.tendsto_timeConv_L2`
- `ParabolicInverseSource.tendsto_timeConv_euclidean_L2`

**Literature-linked results**

- *theorem, related* — Constructs smooth compactly supported even mollifiers and proves L^2 convergence of temporal convolutions on product spaces. (22 declarations; Friedrichs 1944; Yamamoto 2009)

**Sources**: [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Lions & Magenes 1972](https://doi.org/10.1007/978-3-642-65217-2), *Non-Homogeneous Boundary Value Problems and Applications*; [Friedrichs 1944](https://doi.org/10.1090/s0002-9947-1944-0009701-0), *The identity of weak and strong extensions of differential operators*; [Yamamoto 2009](https://doi.org/10.1088/0266-5611/25/12/123013), *Carleman estimates for parabolic equations and applications*


### Exponential Parabolic Carleman Weights, Operators, and Level-Set Gradients

`PaperLib.Analysis.ParabolicInverseSource.Weights` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParabolicInverseSource/Weights.lean) · 33 public theorems · 6 definitions · 602 lines

This module develops the foundational calculus for global parabolic Carleman estimates in arbitrary space dimension $n \ge 1$:

1. **Exponential parabolic Carleman weights**: `carlemanPhi` and `carlemanWeight`, positivity, time-reflection symmetry around $t_0$, center domination, smoothness, and exact formulas for $\partial_t \varphi$, $\nabla_x \varphi$, $\Delta_x \varphi$, and the Hessian quadratic form of $\varphi$.
2. **Parabolic operators and exponential conjugation**: `heatOp`, `parabolicLinearOp`, `conjHeatOp`, and the exact conjugation identity $e^{\psi} L_0 (e^{-\psi} v) = \mathrm{conjHeatOp}(\psi, v)$.
3. **Hessian quadratic form and smooth-level-set tangential gradient**: `hessianQuad`, `hessianQuad_smul`, `hessianQuad_carlemanPhi`, and `gradient_eq_inner_smul_of_eq_zero_on_levelSet`, showing via the inverse function theorem that any function vanishing on a regular $C^1$ level set has gradient parallel to the unit normal.

**Main declarations**

- `TauCeti.PDE.carlemanPhi`, `TauCeti.PDE.carlemanWeight`, `TauCeti.PDE.continuous_carlemanWeight`, `TauCeti.PDE.deriv_carlemanPhi_time`, `TauCeti.PDE.gradient_carlemanPhi`, `TauCeti.PDE.laplacian_carlemanPhi`
- `TauCeti.PDE.heatOp`, `TauCeti.PDE.parabolicLinearOp`, `TauCeti.PDE.conjHeatOp`, `TauCeti.PDE.laplacian_exp_neg_mul`, `TauCeti.PDE.deriv_exp_neg_mul_time`, `TauCeti.PDE.gradient_exp_mul_eq`, `TauCeti.PDE.exp_mul_heatOp_exp_neg_mul`
- `TauCeti.PDE.hessianQuad`, `TauCeti.PDE.hessianQuad_smul`, `TauCeti.PDE.hessianQuad_abs_le`, `TauCeti.PDE.continuous_hessianMatrix_entry`, `TauCeti.PDE.hessianQuad_carlemanPhi`, `TauCeti.PDE.gradient_eq_inner_smul_of_eq_zero_on_levelSet`

**Literature-linked results**

- *theorem, close match* — Computes exact spatial-temporal derivatives of Carleman weights, conjugation identities, and positivity of level-set Hessian forms. (33 declarations; Isakov 1998; Klibanov 1992; Yamamoto 2009)

**Sources**: [Choulli 2009](https://doi.org/10.1007/978-3-642-02460-3), *Une introduction aux problèmes inverses elliptiques et paraboliques*; [Lions & Magenes 1972](https://doi.org/10.1007/978-3-642-65217-2), *Non-Homogeneous Boundary Value Problems and Applications*; [Isakov 1998](https://doi.org/10.1007/978-1-4899-0030-2), *Inverse Problems for Partial Differential Equations*; [Klibanov 1992](https://doi.org/10.1088/0266-5611/8/4/009), *Inverse problems and Carleman estimates*; [Yamamoto 2009](https://doi.org/10.1088/0266-5611/25/12/123013), *Carleman estimates for parabolic equations and applications*


