# Passive Scalar Transport

Area `PaperLib.Analysis.PassiveScalarTransport` of DeepMind's PaperLib: 9 modules, 242 public theorems, 51 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AlternatingShearMixing` | 4 | The Drivas–Elgindi–Iyer–Jeong Anomalous Dissipation Theorem and Corollaries |
| `Basic` | 38 | Admissible Velocity Spaces, Weak Energy Advection-Diffusion, and Anomalous Dissipation |
| `Compactness` | 3 | Weak Sequential Compactness and Vanishing-Viscosity Limits |
| `Mollifier` | 41 | Trigonometric Periodic Mollifiers and Spatial Mollification on the Unit Flat Torus |
| `Operators` | 97 | Periodic Differential Operators and Sobolev Spaces on the Unit Flat Torus |
| `Renormalization` | 2 | Bounded-Derivative $C^2$ Renormalization of Weak Energy Advection-Diffusion Solutions |
| `Sharpness` | 6 | Hypothesis Sharpness in Dimension One and for Spatially Lipschitz Drift |
| `Stampacchia` | 42 | Quantitative $L^2$ Tail Dissipation, Stampacchia $L^\infty$ Principle, and Vanishing Viscosity |
| `TimePrimitive` | 9 | One-Dimensional Time-Primitive Chain Rule and Mollified Weak Energy Time Primitives |

### The Drivas–Elgindi–Iyer–Jeong Anomalous Dissipation Theorem and Corollaries

`PaperLib.Analysis.PassiveScalarTransport.AlternatingShearMixing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PassiveScalarTransport/AlternatingShearMixing.lean) · 4 public theorems · 0 definitions · 159 lines

Universal passive-scalar anomalous dissipation on the $d$-dimensional unit flat torus $\mathbb{T}^d = (\mathbb{R}/\mathbb{Z})^d$ (`UnitAddTorus (Fin d)`) for $d \ge 2$ and spatial Hölder exponents $\alpha \in [0, 1)$, following Drivas, Elgindi, Iyer, and Jeong (2022), proved unconditionally under standard Lean axioms together with mean-zero, arbitrary-horizon, and time-reversed vanishing-viscosity weak-$L^2$ transport corollaries.

**Main declarations**

- `UnitAddTorus.drivas_elgindi_iyer_jeong_anomalousDissipation`: Drivas–Elgindi–Iyer–Jeong universal anomalous dissipation on $[0, T / 2]$ for every almost everywhere non-constant $\theta_0 \in H^2(\mathbb{T}^d)$ ($d \ge 2$, $\alpha \in [0, 1)$, $T > 0$) via an admissible half-interval velocity `uStar` and its time-reversed extension `timeReversedVelocity T uStar` on $[0, T]$.
- `UnitAddTorus.exists_anomalousDissipation_of_memH2_of_isMeanZero`: mean-zero specialization for $\theta_0 \in H^2(\mathbb{T}^d)$ satisfying `IsMeanZero θ₀` and `¬ (θ₀ =ᵐ[volume] 0)`.
- `UnitAddTorus.exists_arbitraryHorizon_anomalousDissipation_of_memH2`: arbitrary-horizon anomalous dissipation on $[0, T_0]$ ($T_0 > 0$) by instantiating the theorem at horizon $T = 2 T_0$.
- `UnitAddTorus.exists_timeReversed_vanishingViscosity_weakL2_limit_of_memH2`: existence of a strictly decreasing vanishing-viscosity sequence $\kappa_n \to 0^+$ and a weak-$L^2((0, T] \times \mathbb{T}^d)$ limit $\theta$ solving the weak transport equation for `timeReversedVelocity T uStar` with quantitative second-half $L^2$ energy depletion $\int_{T/2}^T \|\theta(t)\|_{L^2}^2 \, dt \le \frac{T}{2} (\|\theta_0\|_{L^2}^2 - 2 c)$.

**Literature-linked results**

- *theorem, exact match* — Drivas-Elgindi-Iyer-Jeong universal passive-scalar anomalous dissipation theorem on the d-dimensional unit flat torus for d ≥ 2 and Hölder velocity regularity α ∈ [0, 1). (1 declaration; Drivas, Elgindi, Iyer & Jeong 2022)
- *theorem, close match* — Mean-zero H² initial-datum corollary of the Drivas-Elgindi-Iyer-Jeong universal anomalous dissipation theorem. (1 declaration; Drivas, Elgindi, Iyer & Jeong 2022)
- *theorem, close match* — Arbitrary time-horizon anomalous dissipation corollary for nonconstant H² initial data. (1 declaration; Drivas, Elgindi, Iyer & Jeong 2022)
- *theorem, close match* — Time-reversed vanishing-viscosity weak-L² transport limit corollary yielding non-uniqueness / energy drop from H² data. (1 declaration; Drivas, Elgindi, Iyer & Jeong 2022; DiPerna & Lions 1989)

**Sources**: [Majda & Bertozzi 2001](https://doi.org/10.1017/cbo9780511613203), *Vorticity and Incompressible Flow*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Bahouri, Chemin & Danchin 2011](https://doi.org/10.1007/978-3-642-16830-7), *Fourier Analysis and Nonlinear Partial Differential Equations*; [Drivas, Elgindi, Iyer & Jeong 2022](https://doi.org/10.1007/s00205-021-01736-2), *Anomalous Dissipation in Passive Scalar Transport*; [DiPerna & Lions 1989](https://doi.org/10.1007/bf01393835), *Ordinary differential equations, transport theory and Sobolev spaces*


### Admissible Velocity Spaces, Weak Energy Advection-Diffusion, and Anomalous Dissipation

`PaperLib.Analysis.PassiveScalarTransport.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PassiveScalarTransport/Basic.lean) · 38 public theorems · 18 definitions · 933 lines

Spacetime velocity regularity classes, time-reversal gluing across $t = T / 2$, weak transport and weak energy advection-diffusion PDE formulations, anomalous dissipation, and the exact trigonometric heat-mode base case on `UnitAddTorus (Fin d)`.

**Main declarations**

- `UnitAddTorus.MemL1Holder`, `UnitAddTorus.MemLinftySpacetime`, `UnitAddTorus.MemLinftyHalfSpacetime`, `UnitAddTorus.SmoothOffSingularTime`, `UnitAddTorus.SmoothOnHalfInterval`, `UnitAddTorus.IsAdmissibleSingularVelocity`, `UnitAddTorus.IsAdmissibleHalfTimeVelocity`, `UnitAddTorus.timeReversedVelocity`, `UnitAddTorus.isAdmissibleSingularVelocity_timeReversedVelocity`: spacetime velocity regularity classes and time-reversal admissibility gluing across $t = T / 2$.
- `UnitAddTorus.timeDeriv`, `UnitAddTorus.IsMacroTestFunction`, `UnitAddTorus.IsStrongAdvectionDiffusionSolution`, `UnitAddTorus.IsWeakTransportSolution`, `UnitAddTorus.IsWeakAdvectionDiffusionSolution`, `UnitAddTorus.IsWeakEnergyAdvectionDiffusionSolution`, `UnitAddTorus.IsWeakRenormalizedSolution`, `UnitAddTorus.cumulativeDissipation`, `UnitAddTorus.HasAnomalousDissipation`, `UnitAddTorus.heatCosMode`, `UnitAddTorus.cumulativeDissipation_heatCosMode_eq`, `UnitAddTorus.isWeakEnergyAdvectionDiffusionSolution_heatCosMode`, `UnitAddTorus.not_hasAnomalousDissipation_of_energy_bound`, `UnitAddTorus.not_hasAnomalousDissipation_dim_zero`.

**Literature-linked results**

- *theorem, exact match* — Structural properties of weak advection-diffusion solutions, time-reversal invariance, and the exact trigonometric heat-mode base case. (38 declarations; DiPerna & Lions 1989; Drivas, Elgindi, Iyer & Jeong 2022)

**Sources**: [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Majda & Bertozzi 2001](https://doi.org/10.1017/cbo9780511613203), *Vorticity and Incompressible Flow*; [DiPerna & Lions 1989](https://doi.org/10.1007/bf01393835), *Ordinary differential equations, transport theory and Sobolev spaces*; [Drivas, Elgindi, Iyer & Jeong 2022](https://doi.org/10.1007/s00205-021-01736-2), *Anomalous Dissipation in Passive Scalar Transport*


### Weak Sequential Compactness and Vanishing-Viscosity Limits

`PaperLib.Analysis.PassiveScalarTransport.Compactness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PassiveScalarTransport/Compactness.lean) · 3 public theorems · 0 definitions · 425 lines

Weak sequential compactness of norm-bounded sequences in real Hilbert spaces and extraction of weak-$L^2((0, T] \times \mathbb{T}^d)$ vanishing-viscosity transport limits and subinterval energy lower-semicontinuity bounds on `UnitAddTorus (Fin d)`.

**Main declarations**

- `InnerProductSpace.exists_weak_tendsto_subseq_of_norm_le`: weak sequential compactness of closed balls in an arbitrary real Hilbert space via separable closed span reduction and sequential Banach–Alaoglu.
- `UnitAddTorus.exists_weakL2_vanishingViscosity_limit_of_l2_bound`: extraction of a strictly decreasing sequence $\kappa_n \to 0^+$ and a weak-$L^2((0, T] \times \mathbb{T}^d)$ limit $\theta$ solving the weak transport equation from a uniform spacetime-$L^2$ bound.
- `UnitAddTorus.subinterval_l2_le_of_weakL2_tendsto`: weak-$L^2$ lower semicontinuity of spacetime $L^2$ integrals over any subinterval $[a, b] \subseteq [0, T]$.

**Literature-linked results**

- *theorem, exact match* — Extraction of weak-L² vanishing-viscosity transport limits and subinterval energy lower-semicontinuity bounds on the unit flat torus. (3 declarations; DiPerna & Lions 1989; Ambrosio 2004)

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [DiPerna & Lions 1989](https://doi.org/10.1007/bf01393835), *Ordinary differential equations, transport theory and Sobolev spaces*; [Ambrosio 2004](https://doi.org/10.1007/s00222-004-0367-2), *Transport equation and Cauchy problem for BV vector fields*


### Trigonometric Periodic Mollifiers and Spatial Mollification on the Unit Flat Torus

`PaperLib.Analysis.PassiveScalarTransport.Mollifier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PassiveScalarTransport/Mollifier.lean) · 41 public theorems · 5 definitions · 990 lines

Chart-free smooth periodic mollifier `periodicMollifier` and spatial mollification `periodicMollify` on $\mathbb{T}^d = (\mathbb{R}/\mathbb{Z})^d$ (`UnitAddTorus (Fin d)`), together with differentiation under the integral sign, weak-gradient commutation, Young $L^1$/$L^2$/$L^\infty$ contractivity, and $L^2(\mathbb{T}^d)$ approximation of the identity.

**Main declarations**

- `UnitAddTorus.torusTrigEnergy`, `UnitAddTorus.rawPeriodicMollifier`, `UnitAddTorus.periodicMollifier`: chart-free $C^\infty$ even nonnegative probability mollifier on `UnitAddTorus (Fin d)` supported in `{z | dist z 0 < δ}`.
- `UnitAddTorus.periodicMollify`, `UnitAddTorus.isSmoothTorus_periodicMollify`, `UnitAddTorus.coordPartialDeriv_periodicMollify`, `UnitAddTorus.coordPartialDeriv_coordPartialDeriv_periodicMollify`, `UnitAddTorus.laplacian_periodicMollifier_sub`, `UnitAddTorus.laplacian_periodicMollify_eq_integral`, `UnitAddTorus.coordPartialDeriv_periodicMollify_eq_of_ibp`: periodic spatial mollification, smoothness for $L^1$ inputs, first- and second-order differentiation under the integral sign, Laplacian kernel symmetry, and commutation with weak derivatives.
- `UnitAddTorus.abs_periodicMollify_le_of_ae_bound`, `UnitAddTorus.integral_abs_periodicMollify_le`, `UnitAddTorus.l2NormSq_periodicMollify_le`, `UnitAddTorus.tendsto_l2NormSq_periodicMollify_sub_zero`, `UnitAddTorus.tendsto_spacetime_l2_periodicMollify_sub_zero`: Young $L^\infty$/$L^1$/$L^2$ bounds and spatial/spacetime $L^2$ approximation of the identity as $\delta \to 0^+$.

**Literature-linked results**

- *theorem, exact match* — Differentiation under the integral sign, weak-gradient commutation, and L² approximation bounds for periodic mollifiers. (41 declarations; DiPerna & Lions 1989; Ambrosio 2004)

**Sources**: [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [DiPerna & Lions 1989](https://doi.org/10.1007/bf01393835), *Ordinary differential equations, transport theory and Sobolev spaces*; [Ambrosio 2004](https://doi.org/10.1007/s00222-004-0367-2), *Transport equation and Cauchy problem for BV vector fields*


### Periodic Differential Operators and Sobolev Spaces on the Unit Flat Torus

`PaperLib.Analysis.PassiveScalarTransport.Operators` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PassiveScalarTransport/Operators.lean) · 97 public theorems · 18 definitions · 807 lines

Foundational periodic calculus, spatial integration by parts, trigonometric Fourier modes, and weak Sobolev spaces $H^1(\mathbb{T}^d)$ and $H^2(\mathbb{T}^d)$ on the $d$-dimensional unit flat torus $\mathbb{T}^d = (\mathbb{R}/\mathbb{Z})^d$ (`UnitAddTorus (Fin d)`).

**Main declarations**

- `UnitAddTorus.mk`, `UnitAddTorus.coordTranslate`, `UnitAddTorus.DifferentiableCoord`, `UnitAddTorus.coordPartialDeriv`, `UnitAddTorus.IsSmoothTorus`, `UnitAddTorus.grad`, `UnitAddTorus.gradNormSq`, `UnitAddTorus.dotGrad`, `UnitAddTorus.div`, `UnitAddTorus.IsDivergenceFree`, `UnitAddTorus.laplacian`, `UnitAddTorus.l2NormSq`, `UnitAddTorus.dirichletEnergy`: periodic differential operators and energy functionals on `UnitAddTorus (Fin d)`.
- `UnitAddTorus.integral_coordPartialDeriv_mul`, `UnitAddTorus.integral_mul_laplacian`, `UnitAddTorus.integral_dotGrad_mul_of_isDivergenceFree`: spatial integration by parts, symmetry of `laplacian`, and skew-symmetry of `dotGrad u` for divergence-free `u`.
- `UnitAddTorus.cosMode`, `UnitAddTorus.sinMode`, `UnitAddTorus.IsMeanZero`, `UnitAddTorus.MemH1`, `UnitAddTorus.MemH2`: fundamental trigonometric Fourier modes, zero-mean predicate, and weak Sobolev spaces $H^1(\mathbb{T}^d)$ and $H^2(\mathbb{T}^d)$.

**Literature-linked results**

- *theorem, close match* — Periodic integration by parts, Fourier Parseval and derivative identities, and Poincaré / Sobolev bounds on UnitAddTorus (Fin d). (97 declarations; DiPerna & Lions 1989)

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [DiPerna & Lions 1989](https://doi.org/10.1007/bf01393835), *Ordinary differential equations, transport theory and Sobolev spaces*


### Bounded-Derivative $C^2$ Renormalization of Weak Energy Advection-Diffusion Solutions

`PaperLib.Analysis.PassiveScalarTransport.Renormalization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PassiveScalarTransport/Renormalization.lean) · 2 public theorems · 3 definitions · 1,158 lines

Bounded-derivative $C^2$ renormalization for weak energy solutions of advection-diffusion $\partial_t \theta + u \cdot \nabla \theta = \kappa \Delta \theta$ on $\mathbb{T}^d = (\mathbb{R}/\mathbb{Z})^d$ (`UnitAddTorus (Fin d)`), for general bounded velocity fields that are almost everywhere smooth and divergence-free as well as admissible singular-time velocity fields.

**Main declarations**

- `UnitAddTorus.isWeakRenormalizedSolution_of_isWeakEnergy`: bounded-derivative $C^2$ renormalization for weak energy solutions under bounded, almost-everywhere smooth divergence-free drift on $(0, T]$.
- `UnitAddTorus.isWeakRenormalizedSolution_of_admissible_isWeakEnergy`: specialization to admissible singular-time velocities `IsAdmissibleSingularVelocity τ T α u`.

**Literature-linked results**

- *theorem, exact match* — Bounded-derivative C² renormalization identity for weak energy solutions of passive scalar advection-diffusion on the unit flat torus. (2 declarations; DiPerna & Lions 1989; Ambrosio 2004; Crippa & de Lellis 2008)

**Sources**: [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Bahouri, Chemin & Danchin 2011](https://doi.org/10.1007/978-3-642-16830-7), *Fourier Analysis and Nonlinear Partial Differential Equations*; [DiPerna & Lions 1989](https://doi.org/10.1007/bf01393835), *Ordinary differential equations, transport theory and Sobolev spaces*; [Ambrosio 2004](https://doi.org/10.1007/s00222-004-0367-2), *Transport equation and Cauchy problem for BV vector fields*; [Crippa & de Lellis 2008](https://doi.org/10.1515/crelle.2008.016), *Estimates and regularity results for the DiPerna-Lions flow*


### Hypothesis Sharpness in Dimension One and for Spatially Lipschitz Drift

`PaperLib.Analysis.PassiveScalarTransport.Sharpness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PassiveScalarTransport/Sharpness.lean) · 6 public theorems · 0 definitions · 1,262 lines

Sharpness results under standard Lean axioms for passive scalar advection-diffusion on `UnitAddTorus (Fin d)` establishing that anomalous dissipation is impossible in spatial dimension $d = 1$ for admissible incompressible velocities and $H^1(\mathbb{T}^1)$ initial data, and impossible in arbitrary dimension $d$ whenever the smooth divergence-free drift has uniformly bounded spatial gradient on $[0, \tau] \times \mathbb{T}^d$.

**Main declarations**

- `UnitAddTorus.apply_eq_zero_apply_of_isDivergenceFree_dim_one`: every divergence-free vector field on `UnitAddTorus (Fin 1)` is spatially constant.
- `UnitAddTorus.integral_dirichletEnergy_le_of_dim_one`, `UnitAddTorus.not_hasAnomalousDissipation_dim_one_of_memH1`, `UnitAddTorus.not_hasAnomalousDissipation_dim_one_timeReversed_of_memH2`: uniform $L^2(0, \tau)$ Dirichlet energy bound $\int_0^\tau \mathcal{E}(\theta(t))\,dt \le \tau \|g_0\|_{L^2}^2$ and vanishing cumulative dissipation on $\mathbb{T}^1$ (`d = 1` sharpness).
- `UnitAddTorus.dirichletEnergy_le_exp_of_grad_velocity_bound`, `UnitAddTorus.not_hasAnomalousDissipation_of_grad_velocity_bound`: exponential Grönwall bound $\mathcal{E}(\theta(t)) \le e^{2 d L t} \mathcal{E}(\theta_0)$ and impossibility of anomalous dissipation for smooth incompressible drifts with $|\partial_{x_j} u_i| \le L$ ($\alpha = 1$ endpoint sharpness).

**Literature-linked results**

- *theorem, exact match* — Sharpness showing absence of anomalous dissipation in dimension d = 1 for incompressible flows and for spatially Lipschitz drifts. (6 declarations; DiPerna & Lions 1989; Brué & Nguyen 2021; Drivas, Elgindi, Iyer & Jeong 2022)

**Sources**: [Majda & Bertozzi 2001](https://doi.org/10.1017/cbo9780511613203), *Vorticity and Incompressible Flow*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [DiPerna & Lions 1989](https://doi.org/10.1007/bf01393835), *Ordinary differential equations, transport theory and Sobolev spaces*; [Brué & Nguyen 2021](https://doi.org/10.1007/s00220-021-03993-4), *Advection Diffusion Equations with Sobolev Velocity Field*; [Drivas, Elgindi, Iyer & Jeong 2022](https://doi.org/10.1007/s00205-021-01736-2), *Anomalous Dissipation in Passive Scalar Transport*


### Quantitative $L^2$ Tail Dissipation, Stampacchia $L^\infty$ Principle, and Vanishing Viscosity

`PaperLib.Analysis.PassiveScalarTransport.Stampacchia` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PassiveScalarTransport/Stampacchia.lean) · 42 public theorems · 5 definitions · 1,388 lines

Spatial energy identities for bounded-derivative $C^2$ renormalizations, global $L^2$ energy balance, quantitative level-set $L^2$ tail dissipation bounds, Stampacchia's $L^\infty$ maximum principle, constant-datum rigidity against anomalous dissipation, and unconditional weak-$L^2$ vanishing-viscosity transport limits on `UnitAddTorus (Fin d)`.

**Main declarations**

- `PaperLib.UnitAddTorus.ae_renormalized_energy_eq`: almost-everywhere spatial energy and dissipation identity for bounded-derivative $C^2$ renormalizations of weak energy advection-diffusion solutions.
- `PaperLib.UnitAddTorus.quadDeriv2Approx`, `PaperLib.UnitAddTorus.quadPhiApprox`, `PaperLib.UnitAddTorus.ae_l2NormSq_add_two_mul_cumulativeDissipation_eq`, `PaperLib.UnitAddTorus.ae_l2NormSq_add_two_mul_cumulativeDissipation_le`, `PaperLib.UnitAddTorus.two_mul_cumulativeDissipation_le`: smooth compactly supported quadratic approximations and the global $L^2$ energy equality, inequality, and full-horizon dissipation bound.
- `PaperLib.UnitAddTorus.tailDeriv2Approx`, `PaperLib.UnitAddTorus.tailPhiApprox`, `PaperLib.UnitAddTorus.ae_l2_tail_add_dissipation_eq`, `PaperLib.UnitAddTorus.ae_l2_tail_add_dissipation_le`, `PaperLib.UnitAddTorus.two_mul_tail_dissipation_le`: smooth level-set convex tail approximations and quantitative $L^2$ tail dissipation identities and bounds for thresholds $M \ge 0$.
- `PaperLib.UnitAddTorus.ae_abs_le_of_isWeakEnergy`: Stampacchia $L^\infty$ maximum principle on $(0, T] \times \mathbb{T}^d$.
- `PaperLib.UnitAddTorus.ae_eq_const_and_cumulativeDissipation_eq_zero_of_isWeakEnergy`, `PaperLib.UnitAddTorus.not_hasAnomalousDissipation_of_ae_eq_const`: rigidity of almost-everywhere constant initial data and impossibility of anomalous dissipation.
- `PaperLib.UnitAddTorus.exists_weakL2_vanishingViscosity_limit`, `PaperLib.UnitAddTorus.integral_l2_le_of_hasAnomalousDissipation`: unconditional reflexive weak-$L^2$ vanishing-viscosity transport limits and post-dissipation subinterval energy depletion under anomalous dissipation.

**Literature-linked results**

- *theorem, exact match* — Global L² energy balance, quantitative level-set L² tail dissipation bounds, Stampacchia's L^∞ maximum principle, and constant-datum rigidity. (42 declarations; Stampacchia 1965; DiPerna & Lions 1989)

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Stampacchia 1965](https://doi.org/10.5802/aif.204), *Le problème de Dirichlet pour les équations elliptiques du second ordre à coefficients discontinus*; [DiPerna & Lions 1989](https://doi.org/10.1007/bf01393835), *Ordinary differential equations, transport theory and Sobolev spaces*


### One-Dimensional Time-Primitive Chain Rule and Mollified Weak Energy Time Primitives

`PaperLib.Analysis.PassiveScalarTransport.TimePrimitive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PassiveScalarTransport/TimePrimitive.lean) · 9 public theorems · 2 definitions · 955 lines

Chain rules for $C^1$ functions composed with $L^1(0, T)$ primitives, constant-shift invariance of weak energy advection-diffusion solutions, and almost-everywhere identification of spatially mollified weak energy solutions with absolutely continuous time primitives on `UnitAddTorus (Fin d)`.

**Main declarations**

- `UnitAddTorus.comp_time_primitive_eq_add_integral`, `UnitAddTorus.comp_primitive_eq_add_integral`: chain rules for $C^1$ functions composed with $Y(s) = y_0 + \int_0^s f(r) \, dr$.
- `UnitAddTorus.IsAdmissibleSingularVelocity.ae_smooth_and_divergenceFree`, `UnitAddTorus.memLp_dotGrad_spacetime`, `UnitAddTorus.IsWeakEnergyAdvectionDiffusionSolution.sub_const`: almost-everywhere smoothness and incompressibility of admissible singular velocities, spacetime $L^2$ membership of $u \cdot \nabla \theta$, and constant-shift invariance of weak energy solutions.
- `UnitAddTorus.mollifiedTimeRate`, `UnitAddTorus.mollifiedTimePrimitive`, `UnitAddTorus.ae_periodicMollify_eq_mollifiedTimePrimitive`: mollified time rate, time primitive, and a.e. spatial equality `periodicMollify δ (θ t) x = mollifiedTimePrimitive δ κ u θ₀ θ t x`.

**Literature-linked results**

- *theorem, close match* — Chain rules for C¹ compositions with L¹(0, T) primitives, constant-shift invariance, and almost-everywhere absolute continuity of mollified solutions. (9 declarations; DiPerna & Lions 1989)

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [DiPerna & Lions 1989](https://doi.org/10.1007/bf01393835), *Ordinary differential equations, transport theory and Sobolev spaces*


