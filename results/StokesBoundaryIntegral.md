# Stokes Boundary Integral

Area `PaperLib.Analysis.StokesBoundaryIntegral` of DeepMind's PaperLib: 9 modules, 146 public theorems, 30 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CapillaryTraction` | 15 | Capillary Traction Jump, Surface Gradient, and Mean Curvature |
| `ExteriorSomigliana` | 4 | Exterior Somigliana Representation, Jump Relations, and Two-Viscosity Interface Equation |
| `GaussGreenC1` | 8 | The $C^1$ Gauss–Green Divergence Theorem and Boundary Integration by Parts |
| `LayerPotentials` | 30 | Three-Dimensional Stokes Boundary Layer Potentials and Lorentz Reciprocal Flux |
| `LorentzReciprocal` | 4 | Lorentz Reciprocal Divergence Identity and Cauchy Stress Regularity |
| `OutwardNormal` | 27 | Intrinsic Geometric Outward Unit Normals and Boundary Graph-Chart Regularity |
| `Somigliana` | 12 | Interior Somigliana Boundary Integral Representation in Three Dimensions |
| `StressletGauss` | 36 | Three-Dimensional Stokeslet, Stresslet Kernel, and Stresslet Gauss Identity |
| `TangentAlignedChart` | 10 | Regular Sublevel Normals, Tangent-Aligned Charts, and $C^2$ Normal Chord Bounds |

### Capillary Traction Jump, Surface Gradient, and Mean Curvature

`PaperLib.Analysis.StokesBoundaryIntegral.CapillaryTraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/StokesBoundaryIntegral/CapillaryTraction.lean) · 15 public theorems · 4 definitions · 219 lines

This module defines tangential projections, surface gradients, arithmetic mean curvature along a normal vector field, and the capillary interfacial traction jump $[f] = 2\gamma H \nu - \nabla_S \gamma$ on $\mathbb{R}^3$, and proves the Pythagorean norm-square decomposition and the exact mean curvature $H = R^{-1}$ of a Euclidean sphere of radius $R > 0$.

**Main declarations**

- `TauCeti.PDE.tangentProjOnNormal`, `tangentProjOnNormal_def`, `tangentProjOnNormal_zero_right`, `tangentProjOnNormal_zero_left`, `tangentProjOnNormal_self`, `inner_tangentProjOnNormal_left`, `inner_tangentProjOnNormal_right`.
- `TauCeti.PDE.surfaceGradAlongNormal`, `surfaceGradAlongNormal_def`, `surfaceGradAlongNormal_zero`, `inner_surfaceGradAlongNormal_normal`.
- `TauCeti.PDE.normalArithmeticMeanCurvature`, `normalArithmeticMeanCurvature_def`, `normalArithmeticMeanCurvature_const`.
- `TauCeti.PDE.capillaryTractionJump`, `capillaryTractionJump_def`, `capillaryTractionJump_zero`.
- `TauCeti.PDE.norm_sq_capillaryTractionJump`.
- `TauCeti.PDE.normalArithmeticMeanCurvature_radial_sphere`.

**Literature-linked results**

- *theorem, close match* — Orthogonality of tangential projections and surface gradients, Young-Laplace capillary norm identities, and radial sphere mean curvature. (15 declarations; Ladyzhenskaya & Solonnikov 1978; Kress 1999)

**Sources**: [Galdi 2011](https://doi.org/10.1007/978-0-387-09620-9), *An Introduction to the Mathematical Theory of the Navier-Stokes Equations*; [Constantin & Foias 1988](https://doi.org/10.7208/chicago/9780226764320.001.0001), *Navier-Stokes Equations*; [Ladyzhenskaya & Solonnikov 1978](https://doi.org/10.1007/bf01085325), *Unique solvability of an initial- and boundary-value problem for viscous incompressible nonhomogeneous fluids*; [Kress 1999](https://doi.org/10.1007/978-1-4612-0559-3), *Linear Integral Equations*


### Exterior Somigliana Representation, Jump Relations, and Two-Viscosity Interface Equation

`PaperLib.Analysis.StokesBoundaryIntegral.ExteriorSomigliana` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/StokesBoundaryIntegral/ExteriorSomigliana.lean) · 4 public theorems · 0 definitions · 574 lines

This module establishes the exterior Somigliana boundary integral representation for decaying homogeneous Stokes flows on $\Omega^c$, the single-viscosity Somigliana jump relations across $\partial\Omega$, and the two-viscosity interface boundary integral equation on bounded $C^{2,0}$ domains $\Omega \subset \mathbb{R}^3$:

1. **Exterior Somigliana representation**: proves `TauCeti.PDE.IsBoundedCkHolderDomain.somigliana_exterior` for classical homogeneous Stokes flows $(u, p)$ on an open neighborhood $U_+ \supseteq \Omega^c$ satisfying far-field decay $\|u(x)\| \le C\|x\|^{-1}$ and $|\sigma_{ik}(u, p)(x)| \le C\|x\|^{-2}$ for $\|x\| \ge 1$.
2. **Somigliana jump relations**: proves `TauCeti.PDE.IsBoundedCkHolderDomain.somigliana_jump` and the boundary specialization `TauCeti.PDE.IsBoundedCkHolderDomain.somigliana_jump_frontier`.
3. **Two-viscosity interface BIE**: proves `TauCeti.PDE.IsBoundedCkHolderDomain.twoFluidInterface_integral_eq`, relating interfacial velocity $u^-$ to the single-layer potential of the traction jump $[f] = f^+ - f^-$ and the double-layer potential of $u^-$ with viscosity ratio $\lambda = \mu_1 / \mu_0$.

**Main declarations**

- `TauCeti.PDE.IsBoundedCkHolderDomain.somigliana_exterior`.
- `TauCeti.PDE.IsBoundedCkHolderDomain.somigliana_jump`.
- `TauCeti.PDE.IsBoundedCkHolderDomain.somigliana_jump_frontier`.
- `TauCeti.PDE.IsBoundedCkHolderDomain.twoFluidInterface_integral_eq`.

**Literature-linked results**

- *theorem, close match* — Exterior Somigliana representation for decaying Stokes flows, interior-exterior boundary jump formulas, and two-viscosity interface integral equation. (4 declarations; Kress 1999; Ladyzhenskaya & Solonnikov 1978; McCracken 1981)

**Sources**: [Galdi 2011](https://doi.org/10.1007/978-0-387-09620-9), *An Introduction to the Mathematical Theory of the Navier-Stokes Equations*; [Kress 1989](https://doi.org/10.1007/978-3-642-97146-4), *Linear Integral Equations*; [Kress 1999](https://doi.org/10.1007/978-1-4612-0559-3), *Linear Integral Equations*; [Ladyzhenskaya & Solonnikov 1978](https://doi.org/10.1007/bf01085325), *Unique solvability of an initial- and boundary-value problem for viscous incompressible nonhomogeneous fluids*; [McCracken 1981](https://doi.org/10.1137/0512021), *The Resolvent Problem for the Stokes Equations on Halfspace in L_p*


### The $C^1$ Gauss–Green Divergence Theorem and Boundary Integration by Parts

`PaperLib.Analysis.StokesBoundaryIntegral.GaussGreenC1` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/StokesBoundaryIntegral/GaussGreenC1.lean) · 8 public theorems · 2 definitions · 1,472 lines

This module proves the classical Gauss–Green divergence theorem on bounded $C^1$ domains (`IsBoundedCkHolderDomain k γ Ω`, covering all $k \ge 1$, $\gamma \in [0, 1]$, $d \ge 2$) for both vector fields extending $C^1$ across $\overline{\Omega}$ and vector fields in $C^0(\overline{\Omega}) \cap C^1(\Omega)$ with $L^1(\Omega)$ divergence, together with finiteness of the Euclidean surface measure and coordinate and scalar integration-by-parts corollaries:

1. **Smooth-$C^1$ epigraph divergence identity (`setIntegral_normalEpigraph_pointwiseDiv`)**: flattening $\{w \in \mathbb{R} \times E : \gamma(w_2) < w_1\}$ via `TauCeti.graphFlattening`, decomposing $\mathrm{div}\,\Psi$ into a vertical derivative plus a tangential compactly supported divergence on $E$, and applying Fubini + `HasCompactSupport.integral_Ioi_deriv_eq` + `integral_pointwiseDiv_eq_zero_of_hasCompactSupport`.
2. **Chart localization and partition of unity (`integral_pointwiseDiv_eq_boundary_integral_of_open`)**: glues interior and chart-supported pieces via `SmoothPartitionOfUnity.exists_isSubordinate` and matches the graph integral with `euclideanSurfaceMeasure` via `TauCeti.integral_normalGraphEmbedding_image_eq_integral_sqrt_one_add_norm_fderiv_sq_smul`.
3. **Interior exhaustion up to $\partial\Omega$ (`integral_pointwiseDiv_eq_boundary_integral`)**: extends Gauss–Green to $F \in C^0(\overline{\Omega}) \cap C^1(\Omega)$ with `IntegrableOn (pointwiseDiv F) Ω` by translating localized pieces vertically by $+\delta$ inside shortened boundary graph cylinders and passing to $\delta \downarrow 0^+$ via dominated convergence.

**Main declarations**

- `TauCeti.PDE.IsBoundedCkHolderDomain.isFiniteMeasure_euclideanSurfaceMeasure`: finiteness of the surface measure $\mathcal{H}^{d-1}\llcorner\partial\Omega$ on a bounded $C^{k,\gamma}$ domain.
- `TauCeti.PDE.IsBoundedCkHolderDomain.integrableOn_pointwiseDiv_of_open`, `TauCeti.PDE.IsBoundedCkHolderDomain.integrable_inner_domainOutwardUnitNormal`: volume integrability of `pointwiseDiv F` and boundary integrability of `x ↦ ⟪F x, domainOutwardUnitNormal Ω x⟫_ℝ`.
- `TauCeti.PDE.IsBoundedCkHolderDomain.integral_pointwiseDiv_eq_boundary_integral_of_open`: Gauss–Green for $F \in C^1(U)$ on an open neighborhood $U \supseteq \overline{\Omega}$.
- `TauCeti.PDE.IsBoundedCkHolderDomain.integral_pointwiseDiv_eq_boundary_integral`: Gauss–Green for $F \in C^0(\overline{\Omega}) \cap C^1(\Omega)$ with `IntegrableOn (pointwiseDiv F) Ω`.
- `TauCeti.PDE.IsBoundedCkHolderDomain.integral_fderiv_coord_eq_boundary_integral`, `TauCeti.PDE.IsBoundedCkHolderDomain.integral_fderiv_coord_eq_boundary_integral_of_open`: coordinate integration by parts $\int_\Omega \partial_j u = \int_{\partial\Omega} u \nu_j\,d\sigma$.
- `TauCeti.PDE.IsBoundedCkHolderDomain.integral_inner_gradient_eq_boundary_sub_div`: scalar-vector integration by parts $\int_\Omega \langle \nabla\varphi, F\rangle = \int_{\partial\Omega} \varphi \langle F, \nu\rangle\,d\sigma - \int_\Omega \varphi\,\mathrm{div}\,F$.

**Literature-linked results**

- *theorem, close match* — Finite surface measure, C^1 Gauss-Green divergence theorem, coordinate partial derivative integration by parts, and gradient-divergence formula. (8 declarations; Grisvard 2011; Evans 2010)

**Sources**: [Evans & Gariepy 2015](https://doi.org/10.1201/b18333), *Measure Theory and Fine Properties of Functions, Revised Edition*; [Federer 1996](https://doi.org/10.1007/978-3-642-62010-2), *Geometric Measure Theory*; [Grisvard 2011](https://doi.org/10.1137/1.9781611972030), *Elliptic Problems in Nonsmooth Domains*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*


### Three-Dimensional Stokes Boundary Layer Potentials and Lorentz Reciprocal Flux

`PaperLib.Analysis.StokesBoundaryIntegral.LayerPotentials` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/StokesBoundaryIntegral/LayerPotentials.lean) · 30 public theorems · 5 definitions · 758 lines

This module defines the three-dimensional hydrodynamic Stokes single-layer and double-layer boundary integral potentials, the Newtonian Cauchy traction vector, and the Lorentz reciprocal flux on bounded $C^{2,0}$ domains $\Omega \subset \mathbb{R}^3$, and establishes their linearity, singularity-subtracted double-layer representation, boundary integrability on $\partial\Omega$, and Stokeslet pairing identity:

1. **Single-layer and double-layer potentials**: defines `TauCeti.PDE.stokesSingleLayerPotential` and `TauCeti.PDE.stokesDoubleLayerPotential`, together with coordinate evaluation, zero/additivity/scalar-homogeneity/subtraction rules, and the singularity-subtracted representation `TauCeti.PDE.IsBoundedCkHolderDomain.stokesDoubleLayerPotential_eq_sub`.
2. **Cauchy traction and Lorentz reciprocal flux**: defines `TauCeti.PDE.newtonianCauchyTraction` and `TauCeti.PDE.lorentzReciprocalFlux` with coordinate evaluation and algebraic symmetries.
3. **Boundary integrability and Stokeslet pairing**: establishes pointwise kernel decay bounds, $\sigma_\Omega$-integrability of single-layer and double-layer kernels for continuous densities on $\partial\Omega$, and the fundamental normal-flux pairing `TauCeti.PDE.integrable_and_integral_lorentz_stokeslet_frontier`.

**Main declarations**

- `TauCeti.PDE.stokesSingleLayerPotential`, `stokesSingleLayerPotential_def`, `stokesSingleLayerPotential_ofLp_apply`, `stokesSingleLayerPotential_zero`, `stokesSingleLayerPotential_add`, `stokesSingleLayerPotential_smul`, `stokesSingleLayerPotential_sub`.
- `TauCeti.PDE.stokesDoubleLayerPotential`, `stokesDoubleLayerPotential_def`, `stokesDoubleLayerPotential_ofLp_apply`, `stokesDoubleLayerPotential_zero`, `stokesDoubleLayerPotential_add`, `stokesDoubleLayerPotential_smul`, `stokesDoubleLayerPotential_sub`, `IsBoundedCkHolderDomain.stokesDoubleLayerPotential_eq_sub`, `IsBoundedCkHolderDomain.stokesDoubleLayerPotential_frontier_eq_sub`.
- `TauCeti.PDE.newtonianCauchyTraction`, `newtonianCauchyTraction_def`, `newtonianCauchyTraction_ofLp_apply`, `newtonianCauchyTraction_zero_normal`.
- `TauCeti.PDE.lorentzReciprocalFlux`, `lorentzReciprocalFlux_def`, `lorentzReciprocalFlux_ofLp_apply`, `lorentzReciprocalFlux_self`, `lorentzReciprocalFlux_swap`.
- `TauCeti.PDE.integrable_stokesSingleLayer_mul`, `TauCeti.PDE.integrable_stokesDoubleLayer_mul`, `TauCeti.PDE.integrable_and_integral_lorentz_stokeslet_frontier`.

**Literature-linked results**

- *theorem, close match* — Linearity, kernel bounds, boundary integrability, and double-layer stresslet subtraction identities. (21 declarations; Kress 1999; Kress 2014)
- *theorem, close match* — Newtonian Cauchy traction, Stokeslet stress identity, and decay estimates on singular fundamental solutions. (9 declarations; Ladyzhenskaya & Solonnikov 1978; McCracken 1981)

**Sources**: [Kress 1989](https://doi.org/10.1007/978-3-642-97146-4), *Linear Integral Equations*; [Galdi 2011](https://doi.org/10.1007/978-0-387-09620-9), *An Introduction to the Mathematical Theory of the Navier-Stokes Equations*; [Kress 1999](https://doi.org/10.1007/978-1-4612-0559-3), *Linear Integral Equations*; [Kress 2014](https://doi.org/10.1007/978-1-4614-9593-2), *Linear Integral Equations*; [Ladyzhenskaya & Solonnikov 1978](https://doi.org/10.1007/bf01085325), *Unique solvability of an initial- and boundary-value problem for viscous incompressible nonhomogeneous fluids*; [McCracken 1981](https://doi.org/10.1137/0512021), *The Resolvent Problem for the Stokes Equations on Halfspace in L_p*


### Lorentz Reciprocal Divergence Identity and Cauchy Stress Regularity

`PaperLib.Analysis.StokesBoundaryIntegral.LorentzReciprocal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/StokesBoundaryIntegral/LorentzReciprocal.lean) · 4 public theorems · 0 definitions · 290 lines

This module establishes the $C^1$ regularity of the Newtonian Cauchy stress tensor and the Lorentz reciprocal flux vector field $W_k = \sum_j (\sigma_{jk}(u, p) v_j - \sigma_{jk}(v, q) u_j)$, continuity of the boundary traction $\sigma(u, p)\,\nu_\Omega$ on $\partial\Omega$, and the Lorentz reciprocal divergence identity $\mathrm{div}\,W = 0$ for classical homogeneous Stokes solutions with $C^1$ pressures on an open set $U \subseteq \mathbb{R}^3$.

**Main declarations**

- `TauCeti.PDE.contDiffOn_newtonianCauchyStress`.
- `TauCeti.PDE.continuousOn_newtonianCauchyTraction_frontier`.
- `TauCeti.PDE.contDiffOn_lorentzReciprocalFlux`.
- `TauCeti.PDE.pointwiseDiv_lorentzReciprocalFlux_eq_zero`.

**Literature-linked results**

- *theorem, close match* — C^1 regularity of Newtonian Cauchy stress and boundary traction and pointwise zero divergence of the Lorentz reciprocal flux. (4 declarations; Ladyzhenskaya & Solonnikov 1978; Kress 1999)

**Sources**: [Galdi 1994](https://doi.org/10.1007/978-1-4757-3866-7), *An Introduction to the Mathematical Theory of the Navier-Stokes Equations*; [Constantin & Foias 1988](https://doi.org/10.7208/chicago/9780226764320.001.0001), *Navier-Stokes Equations*; [Ladyzhenskaya & Solonnikov 1978](https://doi.org/10.1007/bf01085325), *Unique solvability of an initial- and boundary-value problem for viscous incompressible nonhomogeneous fluids*; [Kress 1999](https://doi.org/10.1007/978-1-4612-0559-3), *Linear Integral Equations*


### Intrinsic Geometric Outward Unit Normals and Boundary Graph-Chart Regularity

`PaperLib.Analysis.StokesBoundaryIntegral.OutwardNormal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/StokesBoundaryIntegral/OutwardNormal.lean) · 27 public theorems · 6 definitions · 888 lines

Flags: 1 formalization caveat

This module defines the canonical intrinsic geometric outward unit normal field $\nu_\Omega : \mathbb{R}^d \to \mathbb{R}^d$ on domains $\Omega \subseteq \mathbb{R}^d$ and establishes its uniqueness, explicit coordinate-graph formula, and $C^{k-1}$ regularity in local boundary graph charts:

1. **Intrinsic geometric outward unit normal**: defines `TauCeti.PDE.IsOutwardUnitNormalAt` by unit norm, inward and outward ray transversality, and first-order tangential orthogonality along $\partial\Omega$, together with the canonical choice `TauCeti.PDE.domainOutwardUnitNormal` (vanishing whenever a unique outward unit normal does not exist, and in particular outside $\partial\Omega$).
2. **Uniqueness, graph-chart formula, and $C^{k-1}$ regularity**: proves that in any local $C^1$ boundary graph chart (`MeasureTheory.BoundaryGraphChart.MatchesCylinder`), the vector $Q^{-1}((1 + \|\nabla\psi(y')\|^2)^{-1/2}(\nabla\psi(y'), -1))$ is the unique geometric outward unit normal at every graph point inside the chart cylinder, establishes $C^{k-1}$ regularity of the parametrized normal for $C^k$ profiles ($k \ge 1$), and deduces that `domainOutwardUnitNormal Ω` satisfies `IsBoundaryOutwardNormal` and is continuous along $\partial\Omega$ on bounded $C^{k,\gamma}$ domains.

**Main declarations**

- `TauCeti.PDE.IsOutwardUnitNormalAt`, `TauCeti.PDE.isOutwardUnitNormalAt_def`, `TauCeti.PDE.isOutwardUnitNormalAt_iff`, `TauCeti.PDE.IsOutwardUnitNormalAt.mem_frontier`.
- `TauCeti.PDE.domainOutwardUnitNormal`, `TauCeti.PDE.domainOutwardUnitNormal_def`, `TauCeti.PDE.domainOutwardUnitNormal_eq_of_existsUnique`, `TauCeti.PDE.domainOutwardUnitNormal_eq_zero_of_notMem_frontier`.
- `TauCeti.PDE.isOutwardUnitNormalAt_boundaryGraphChart_iff`, `TauCeti.PDE.domainOutwardUnitNormal_boundaryGraphChart`, `TauCeti.PDE.isOutwardUnitNormalAt_domainOutwardUnitNormal_boundaryGraphChart`, `TauCeti.PDE.contDiffOn_domainOutwardUnitNormal_boundaryGraphChart`.
- `TauCeti.PDE.IsBoundedCkHolderDomain.isOutwardUnitNormalAt_domainOutwardUnitNormal`, `TauCeti.PDE.IsBoundedCkHolderDomain.norm_domainOutwardUnitNormal`, `TauCeti.PDE.IsBoundedCkHolderDomain.isBoundaryOutwardNormal_domainOutwardUnitNormal`, `TauCeti.PDE.IsBoundedCkHolderDomain.continuousOn_domainOutwardUnitNormal`.

**Literature-linked results**

- *theorem, close match* — Coordinate split-join linear maps and C^k regularity of local boundary graph charts. (10 declarations; Evans 2010)
- *theorem, close match* — Intrinsic uniqueness, C^{k-1,gamma} boundary graph regularity, zero-extension convention outside frontier, and compatibility with Gauss-Green outward normals. (17 declarations; Grisvard 2011; Kress 2014)

**Sources**: [Federer 1996](https://doi.org/10.1007/978-3-642-62010-2), *Geometric Measure Theory*; [Evans & Gariepy 2015](https://doi.org/10.1201/b18333), *Measure Theory and Fine Properties of Functions, Revised Edition*; [Grisvard 2011](https://doi.org/10.1137/1.9781611972030), *Elliptic Problems in Nonsmooth Domains*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Kress 2014](https://doi.org/10.1007/978-1-4614-9593-2), *Linear Integral Equations*


### Interior Somigliana Boundary Integral Representation in Three Dimensions

`PaperLib.Analysis.StokesBoundaryIntegral.Somigliana` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/StokesBoundaryIntegral/Somigliana.lean) · 12 public theorems · 2 definitions · 798 lines

This module establishes the interior Somigliana boundary integral representation for classical homogeneous Stokes flows with $C^1$ pressure on bounded $C^{2,0}$ domains $\Omega \subset \mathbb{R}^3$: $$\mu^{-1}\,\mathcal{S}_\Omega[\sigma(u, p)\,\nu_\Omega](y) + \mathcal{D}_\Omega[u](y) = \frac{c_\Omega(y)}{8\pi}\,u(y) \qquad (y \in \mathbb{R}^3),$$ together with smooth radial shell cutoff approximations around the Stokeslet pole $y$ used in both interior and exterior Somigliana representations.

**Main declarations**

- `TauCeti.PDE.somiglianaShellCutoff`, `contDiff_somiglianaShellCutoff`, `somiglianaShellCutoff_eq_one_of_ge`, `contDiffOn_cutoff_smul_compl_singleton`, `tendsto_integral_somiglianaShellCutoff_frontier`, `tendsto_integral_cutoff_stresslet_frontier`, `volume_ball_three`, `surfaceMeasure_ball_three`, `isHomogeneousStokesOn_stokeslet_sub`, `contDiffOn_stokesletPress_sub`, `integral_set_pointwiseDiv_cutoff_W0_eq`, `somigliana_cutoff_tendsto_of_stresslet_tendsto`.
- `TauCeti.PDE.IsBoundedCkHolderDomain.somigliana_interior`.

**Literature-linked results**

- *theorem, close match* — Regularity of shifted Stokeslets away from the singularity, small-ball spherical surface integrals, shell-cutoff divergence limit, and interior Somigliana identity. (12 declarations; Kress 1999; McCracken 1981; Ladyzhenskaya & Solonnikov 1978)

**Sources**: [Galdi 2011](https://doi.org/10.1007/978-0-387-09620-9), *An Introduction to the Mathematical Theory of the Navier-Stokes Equations*; [Kress 1989](https://doi.org/10.1007/978-3-642-97146-4), *Linear Integral Equations*; [Kress 1999](https://doi.org/10.1007/978-1-4612-0559-3), *Linear Integral Equations*; [McCracken 1981](https://doi.org/10.1137/0512021), *The Resolvent Problem for the Stokes Equations on Halfspace in L_p*; [Ladyzhenskaya & Solonnikov 1978](https://doi.org/10.1007/bf01085325), *Unique solvability of an initial- and boundary-value problem for viscous incompressible nonhomogeneous fluids*


### Three-Dimensional Stokeslet, Stresslet Kernel, and Stresslet Gauss Identity

`PaperLib.Analysis.StokesBoundaryIntegral.StressletGauss` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/StokesBoundaryIntegral/StressletGauss.lean) · 36 public theorems · 8 definitions · 1,467 lines

This module develops the coordinate kernels of three-dimensional Stokes boundary integral theory, the Cauchy stress tensor of the three-dimensional fundamental Stokeslet, the divergence-free property of the stresslet kernel, and the three-dimensional stresslet Gauss identity on bounded $C^{1,0}$ and $C^{2,0}$ domains:

1. **Stokeslet matrix, stresslet tensor, solid-angle weight, and Newtonian Cauchy stress**: defines `TauCeti.PDE.stokesletMatrix`, `TauCeti.PDE.stressletTensor`, `TauCeti.PDE.stokesSolidAngleWeight`, and `TauCeti.PDE.newtonianCauchyStress`, establishes their symmetry and totalization properties, links `stokesletMatrix` to `stokesletVel 3 ν`, and proves that the Newtonian Cauchy stress of the three-dimensional Stokeslet equals $(8\pi)^{-1} \sum_j T_{ijk}(y, x) b_j$ away from the pole (`newtonianCauchyStress_stokeslet_eq_stressletTensor`).
2. **Stresslet column vector field, smoothness, divergence-free identity, and sphere integrals**: defines `TauCeti.PDE.stressletColVec`, proves $C^\infty$ smoothness and $\mathrm{div}_x\,T_{ij\cdot}(y, x) = 0$ on $\mathbb{R}^3 \setminus \{y\}$, and evaluates the exact unit-sphere coordinate tensor integral (`integral_frontier_ball_coord_mul`) and the exact sphere stresslet flux (`integral_frontier_ball_stresslet`).
3. **Three-dimensional stresslet Gauss identity and stresslet subtraction formula**: proves that on bounded $C^{1,0}$ domains the stresslet boundary flux equals $0$ outside $\overline{\Omega}$ (`IsBoundedCkHolderDomain.integral_stresslet_eq_of_notMem_closure`) and $8\pi \delta_{ij}$ inside $\Omega$ (`IsBoundedCkHolderDomain.integral_stresslet_eq_of_mem`), establishes surface integrability on $\partial\Omega$ for bounded $C^{2,0}$ domains via the quadratic normal-chord bound (`IsBoundedCkHolderDomain.integrable_stresslet_frontier`), proves the boundary jump value $4\pi \delta_{ij}$ via smooth radial excision, tangent-aligned charts, and antipodal odd symmetry (`IsBoundedCkHolderDomain.integral_stresslet_eq_solidAngleWeight`), and deduces the exact stresslet subtraction identities (`IsBoundedCkHolderDomain.integral_stresslet_sub_eq` and `IsBoundedCkHolderDomain.integral_stresslet_sub_frontier_eq`).

**Main declarations**

- `TauCeti.PDE.stokesletMatrix`, `stokesletMatrix_comm`, `stokesletMatrix_swap`, `sum_stokesletMatrix_mul`.
- `TauCeti.PDE.stressletTensor`, `stressletTensor_comm_left`, `stressletTensor_comm_right`, `stressletTensor_comm_outer`, `stressletTensor_cycle`, `stressletTensor_swap`.
- `TauCeti.PDE.stokesSolidAngleWeight`, `stokesSolidAngleWeight_of_mem`, `stokesSolidAngleWeight_of_mem_frontier`, `stokesSolidAngleWeight_of_notMem_closure`.
- `TauCeti.PDE.newtonianCauchyStress`, `newtonianCauchyStress_stokeslet_eq_stressletTensor`.
- `TauCeti.PDE.stressletColVec`, `contDiffOn_stressletColVec`, `pointwiseDiv_stressletColVec_eq_zero`, `integral_frontier_ball_coord_mul`, `integral_frontier_ball_stresslet`.
- `TauCeti.PDE.IsBoundedCkHolderDomain.integral_stresslet_eq_of_notMem_closure`, `integral_stresslet_eq_of_mem`, `integrable_stresslet_frontier`, `integral_stresslet_eq_solidAngleWeight`, `integral_stresslet_sub_eq`, `integral_stresslet_sub_frontier_eq`.

**Literature-linked results**

- *theorem, close match* — Symmetry properties of Stokeslet and stresslet kernels and interior/boundary/exterior solid-angle jump values. (19 declarations; Kress 1999; Kress 2014)
- *theorem, close match* — Divergence-free property of the stresslet kernel, spherical boundary integrals, and stresslet Gauss identities on C^1 domains. (17 declarations; Kress 1999; McCracken 1981)

**Sources**: [Galdi 1994](https://doi.org/10.1007/978-1-4757-3866-7), *An Introduction to the Mathematical Theory of the Navier-Stokes Equations*; [Kress 1989](https://doi.org/10.1007/978-3-642-97146-4), *Linear Integral Equations*; [Kress 1999](https://doi.org/10.1007/978-1-4612-0559-3), *Linear Integral Equations*; [Kress 2014](https://doi.org/10.1007/978-1-4614-9593-2), *Linear Integral Equations*; [McCracken 1981](https://doi.org/10.1137/0512021), *The Resolvent Problem for the Stokes Equations on Halfspace in L_p*


### Regular Sublevel Normals, Tangent-Aligned Charts, and $C^2$ Normal Chord Bounds

`PaperLib.Analysis.StokesBoundaryIntegral.TangentAlignedChart` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/StokesBoundaryIntegral/TangentAlignedChart.lean) · 10 public theorems · 3 definitions · 975 lines

This module constructs tangent-plane-aligned local $C^k$ boundary graph charts via the implicit function theorem and derives explicit outward unit normal formulas on regular sublevel sets and balls as well as uniform $C^2$ quadratic normal chord and Lipschitz normal bounds:

1. **Regular sublevel sets and Euclidean balls**: computes `domainOutwardUnitNormal Ω x = ‖∇ φ x‖⁻¹ • ∇ φ x` on local and global $C^1$ sublevel domains $\{\varphi < 0\}$ without critical roots, proves `IsBoundedCkHolderDomain k 0 {z | φ z < 0}` for bounded nonempty $C^k$ sublevel sets, and specializes to `domainOutwardUnitNormal (ball x₀ R) x = R⁻¹ • (x - x₀)` on spheres ($d \ge 2$, $R > 0$).
2. **Tangent-plane-aligned $C^k$ charts and $C^2$ quadratic chord bounds**: constructs local $C^k$ boundary graph charts centered at any $x_0 \in \partial\Omega$ with $\psi(0) = 0$, $D\psi(0) = 0$, $\nabla\psi(0) = 0$, and $Q(\nu_\Omega(x_0)) = (0, -1)$, and establishes the uniform quadratic normal chord bound $|\langle x_0 - x, \nu_\Omega(x)\rangle| \le C \|x - x_0\|^2$ and Lipschitz normal bound $\|\nu_\Omega(x) - \nu_\Omega(x_0)\| \le C \|x - x_0\|$ on bounded $C^2$ domains.

**Main declarations**

- `TauCeti.PDE.isOutwardUnitNormalAt_of_sublevel_iff`, `TauCeti.PDE.domainOutwardUnitNormal_of_sublevel`, `TauCeti.PDE.isOutwardUnitNormalAt_ball_iff`, `TauCeti.PDE.domainOutwardUnitNormal_ball`.
- `TauCeti.PDE.closure_sublevel_eq`, `TauCeti.PDE.frontier_sublevel_eq`, `TauCeti.PDE.domainOutwardUnitNormal_sublevel`, `TauCeti.PDE.isBoundedCkHolderDomain_sublevel`.
- `TauCeti.PDE.IsBoundedCkHolderDomain.exists_tangent_aligned_chart`, `TauCeti.PDE.IsBoundedCkHolderDomain.exists_normal_chord_and_lipschitz_bound`.

**Literature-linked results**

- *theorem, close match* — Sublevel domain outward normals, Euclidean ball examples, C^{k,gamma} tangent-aligned boundary charts, and C^2 normal chord Lipschitz bounds. (10 declarations; Grisvard 2011; Gilbarg & Trudinger 2001)

**Sources**: [Evans & Gariepy 2015](https://doi.org/10.1201/b18333), *Measure Theory and Fine Properties of Functions, Revised Edition*; [Federer 1996](https://doi.org/10.1007/978-3-642-62010-2), *Geometric Measure Theory*; [Grisvard 2011](https://doi.org/10.1137/1.9781611972030), *Elliptic Problems in Nonsmooth Domains*; [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*


