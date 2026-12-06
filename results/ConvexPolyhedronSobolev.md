# Convex Polyhedron Sobolev

Area `PaperLib.Analysis.ConvexPolyhedronSobolev` of DeepMind's PaperLib: 10 modules, 258 public theorems, 76 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BochnerReilly` | 18 | Pointwise Bochner--Reilly Differential Identity and Rellich Vector Field |
| `BoxRegularity` | 3 | Global $H^2$ Regularity and Exact Grisvard Equality on Orthogonal Polyhedral Boxes |
| `ComplexHelmholtz` | 83 | Complex Polyhedral Traces, Green's Identity, and Impedance Helmholtz Forms |
| `ConvexLipschitzDomain` | 7 | Quantitative Lipschitz Regularity of Open Convex Domains |
| `CornerObstruction` | 11 | Non-Convex Polygonal Corner Obstruction to Global $H^2$ Regularity |
| `FacetGaussGreen` | 11 | Facet-by-Facet Gauss--Green Divergence, Green's Identity, and Rellich--Pohozaev Formula |
| `FacetRegularity` | 20 | Grisvard's Polyhedral $H^2$ Identity, Open-Facet Regularity, and Box Presentations |
| `FacetStratification` | 50 | Unit-Normal Polyhedral Presentations, Facet Stratification, and Ridge Nullity |
| `FacetTrace` | 23 | Sobolev Extension, Embeddings, Facet Trace Operators, and Zero-Trace Characterization |
| `RectangleInfSup` | 32 | Continuous Mixed-Boundary Velocity--Pressure LBB Inf--Sup Condition on 2D Rectangles |

### Pointwise Bochner--Reilly Differential Identity and Rellich Vector Field

`PaperLib.Analysis.ConvexPolyhedronSobolev.BochnerReilly` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ConvexPolyhedronSobolev/BochnerReilly.lean) · 18 public theorems · 2 definitions · 951 lines

This module establishes the pointwise Bochner--Reilly--Grisvard differential identity $\mathrm{tr}(D\mathcal{B}_u(x)) = (\Delta u(x))^2 - \lVert D(\nabla u)(x) \rVert_{\mathrm{HS}}^2$ for the Bochner--Reilly vector field $\mathcal{B}_u(x) = \Delta u(x)\,\nabla u(x) - D(\nabla u)(x)\,\nabla u(x)$ of a $C^3$ scalar function on a finite-dimensional real Hilbert space, proves its boundary normal vanishing on flat hyperplanes under tangential Dirichlet constancy or Neumann vanishing and its boundary normal nonnegativity on convex $C^2$ level sets under Dirichlet vanishing, and records the pointwise divergence and flat-facet normal flux of the Rellich radial multiplier field $\mathcal{R}_{u, x_0}(x) = \langle x - x_0, \nabla u(x) \rangle \nabla u(x)

**Main declarations**

- `TauCeti.bochnerReillyField`, `TauCeti.bochnerReillyField_def`, `TauCeti.bochnerReillyField_apply`, `TauCeti.contDiffAt_bochnerReillyField`, `TauCeti.contDiffOn_bochnerReillyField`, `TauCeti.contDiff_bochnerReillyField`: the Bochner--Reilly vector field $\mathcal{B}_u(x)$ and its $C^1$ regularity for $u \in C^3$.
- `TauCeti.trace_fderiv_bochnerReillyField`: pointwise Bochner--Reilly divergence identity $\mathrm{tr}(D\mathcal{B}_u(x)) = (\Delta u(x))^2 - \lVert D(\nabla u)(x) \rVert_{\mathrm{HS}}^2$.
- `TauCeti.inner_bochnerReillyField_eq_zero_of_const_on_hyperplane`, `TauCeti.inner_bochnerReillyField_eq_zero_of_normalDeriv_eq_zero_on_hyperplane`, `TauCeti.inner_bochnerReillyField_eq_zero_on_hyperplane`: vanishing of $\langle \mathcal{B}_u(x), \nu \rangle$ at interior points of flat hyperplane patches under constant Dirichlet or zero Neumann boundary conditions.
- `TauCeti.inner_bochnerReillyField_nonneg_of_convexOn_levelSet`: nonnegativity $\langle \mathcal{B}_u(x), \nu(x) \rangle \ge 0$ along nondegenerate level sets of convex $C^2$ defining functions $\psi$ when $u = 0$ on $\{\psi = 0\}$.
- `TauCeti.rellichVectorField`, `TauCeti.rellichVectorField_def`, `TauCeti.rellichVectorField_apply`, `TauCeti.contDiff_rellichVectorField`, `TauCeti.trace_fderiv_rellichVectorField`, `TauCeti.inner_rellichVectorField_eq_on_hyperplane_of_const`: pointwise Rellich multiplier field, its divergence $\langle x - x_0, \nabla u(x) \rangle \Delta u(x)
- \frac{n - 2}{2}\lVert \nabla u(x) \rVert^2$, and its normal flux on flat hyperplanes where $u$ is locally constant.

**Sources**: [Grisvard 2011](https://doi.org/10.1137/1.9781611972030), *Elliptic Problems in Nonsmooth Domains*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Cummings & Feng 2006](https://doi.org/10.1142/s021820250600108x), *Sharp Regularity Coefficient Estimates for Complex-Valued Acoustic and Elastic Helmholtz Equations*; [Maz'ya & Rossmann 1991](https://doi.org/10.1007/bf00136815), *On the Agmon-Miranda maximum principle for solutions of elliptic equations in polyhedral and polygonal domains*; [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*


### Global $H^2$ Regularity and Exact Grisvard Equality on Orthogonal Polyhedral Boxes

`PaperLib.Analysis.ConvexPolyhedronSobolev.BoxRegularity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ConvexPolyhedronSobolev/BoxRegularity.lean) · 3 public theorems · 7 definitions · 988 lines

This module establishes global $W^{2,2}(Q)$ elliptic regularity and the exact Miranda--Talenti--Grisvard $L^2$ Hessian--Laplacian equality on nonempty bounded open orthogonal polyhedral boxes $Q = \prod_m (a_m, b_m) \subset \mathbb{R}^n$ ($n \ge 1$). Combining one-dimensional Fourier sine completeness (`TauCeti.ae_eq_zero_of_forall_integral_mul_sin_eq_zero`), Fubini tensor-product density in $L^2(Q)$, and Grisvard's polyhedral $L^2$ Hessian--Laplacian identity on finite linear combinations of smooth Dirichlet sine modes, we prove that for every $f \in L^2(Q)$, the unique weak Dirichlet Poisson solution $u \in H^1_0(Q)$ of $-\Delta u = f$ lifts uniquely to $W \in W^{2,2}(Q)$ whose weak Hessian $H_W$ satisfies $-\mathrm{tr}(H_W) = f$ almost everywhere on $Q$, $\int_Q \lVert H_W \rVert_{\mathrm{HS}}^2 = \int_Q f^2$, and $\lVert H_W \rVert_{L^2(Q)} \le \lVert f \rVert_{L^2(Q)}$.

**Main declarations**

- `TauCeti.PDE.existsUnique_isWeakSolutionDirichlet_laplacian_polyhedronBox`: existence and uniqueness of the weak Dirichlet solution $u \in W^{1,2}_0(Q)$ of $-\Delta u = f$ on an orthogonal polyhedral box $Q$ in positive dimension.
- `TauCeti.PDE.existsUnique_wkp_two_of_isWeakSolutionDirichlet_polyhedronBox`: unique global $W^{2,2}(Q)$ lifting $W$ of the weak Dirichlet Poisson solution $u \in W^{1,2}_0(Q)$.
- `TauCeti.PDE.neg_trace_iteratedGradient_ae_eq_and_setIntegral_sq_polyhedronBox`: strong almost- everywhere Poisson equation $-\mathrm{tr}(H_W) = f$, exact $L^2$ Hilbert--Schmidt equality $\int_Q \lVert H_W \rVert_{\mathrm{HS}}^2 = \int_Q f^2$, and operator-norm $L^2$ bound $\lVert H_W \rVert \le \lVert f \rVert$.

**Sources**: [Grisvard 2011](https://doi.org/10.1137/1.9781611972030), *Elliptic Problems in Nonsmooth Domains*; [Dauge 1988](https://doi.org/10.1007/bfb0086682), *Elliptic Boundary Value Problems on Corner Domains*; [Maz'ya & Rossmann 1991](https://doi.org/10.1007/bf00136815), *On the Agmon-Miranda maximum principle for solutions of elliptic equations in polyhedral and polygonal domains*; [Verchota 1984](https://doi.org/10.1016/0022-1236(84)90066-1), *Layer potentials and regularity for the Dirichlet problem for Laplace's equation in Lipschitz domains*; [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*


### Complex Polyhedral Traces, Green's Identity, and Impedance Helmholtz Forms

`PaperLib.Analysis.ConvexPolyhedronSobolev.ComplexHelmholtz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ConvexPolyhedronSobolev/ComplexHelmholtz.lean) · 83 public theorems · 16 definitions · 1,472 lines

Flags: 1 formalization caveat

Complex-valued differential operators, boundary traces, Green's first identity, and the interior impedance Helmholtz sesquilinear form on bounded open convex polyhedra in finite-dimensional real Hilbert spaces.

**Main declarations**

- `Helmholtz.planeWave`, `Helmholtz.complexGradInner`, `Helmholtz.complexNormalDeriv`, `Helmholtz.impedanceTrace`, `Helmholtz.complexLaplacian`, `Helmholtz.complexLaplacian_planeWave`, `Helmholtz.polyhedronOutwardNormal`, `Helmholtz.norm_polyhedronOutwardNormal_ae_eq_one`, `Helmholtz.setIntegral_openPolyhedron_complex_green_first`, `Helmholtz.setIntegral_openPolyhedron_complex_green_first_frontier`.
- `Helmholtz.sobolevComplexGradInner`, `Helmholtz.helmholtzWeightedH1Inner`, `TauCeti.W12Complex.polyhedronFrontierTrace`, `TauCeti.W12Complex.polyhedronFacetTrace`, `Helmholtz.mem_w12ZeroSubmodule_iff_polyhedronFrontierTrace_eq_zero`, `Helmholtz.helmholtzImpedanceForm`, `Helmholtz.garding_helmholtzImpedanceForm`, `Helmholtz.im_helmholtzImpedanceForm_self`.
- `TauCeti.W12Complex.ofContDiff`, `Helmholtz.helmholtzImpedanceForm_ofContDiff_left`, `Helmholtz.helmholtzImpedanceForm_eq_of_pde`, `Helmholtz.helmholtz_residual_eq_neg_helmholtzImpedanceForm`, `Helmholtz.exists_planeWave_helmholtzImpedanceForm_unitSquare`.

**Sources**: [Grisvard 2011](https://doi.org/10.1137/1.9781611972030), *Elliptic Problems in Nonsmooth Domains*; [Leoni 2017](https://doi.org/10.1090/gsm/181), *A First Course in Sobolev Spaces*; [Cummings & Feng 2006](https://doi.org/10.1142/s021820250600108x), *Sharp Regularity Coefficient Estimates for Complex-Valued Acoustic and Elastic Helmholtz Equations*; [Chandler-Wilde, Graham, Langdon & Spence 2012](https://doi.org/10.1017/s0962492912000037), *Numerical-asymptotic boundary integral methods in high-frequency acoustic scattering*; [Groth, Hewett & Langdon 2013](https://doi.org/10.1093/imamat/hxt040), *Hybrid numerical-asymptotic approximation for high-frequency scattering by penetrable convex polygons*


### Quantitative Lipschitz Regularity of Open Convex Domains

`PaperLib.Analysis.ConvexPolyhedronSobolev.ConvexLipschitzDomain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ConvexPolyhedronSobolev/ConvexLipschitzDomain.lean) · 7 public theorems · 0 definitions · 500 lines

This module proves that every open convex subset of `WithLp 2 (ℝ × E)` or of any normed real space isometric to `WithLp 2 (ℝ × E)` is a Lipschitz domain, with explicit uniform Lipschitz constant `L_η = (1 + η) R / ((1 - η) r)` (`η ∈ (0, 1)`), `3 R / r`, and every `L > R / r` whenever `ball x₀ r ⊆ Ω ⊆ ball x₀ R`.

**Main declarations**

- `Convex.isLipschitzDomainWith_of_ball_subset_of_subset_ball`, `Convex.isLipschitzDomainWith_three_mul_div`, `Convex.isLipschitzDomainWith_of_div_lt`: quantitative inradius--circumradius Lipschitz bounds `L_η = (1 + η) R / ((1 - η) r)` (`η ∈ (0, 1)`), `3 R / r`, and every `L > R / r` for open convex domains `ball x₀ r ⊆ Ω ⊆ ball x₀ R` in `WithLp 2 (ℝ × E)`.
- `Convex.isLipschitzDomain`, `Convex.exists_isLipschitzDomainWith_of_isBounded`, `Convex.isLipschitzDomain_of_affineIsometryEquiv`, `Convex.exists_isLipschitzDomainWith_image_of_isBounded`: unconditional `Set.IsLipschitzDomain` regularity of open convex sets (empty, bounded, or unbounded) and uniform `Set.IsLipschitzDomainWith` regularity of bounded open convex sets.

**Sources**: [Grisvard 2011](https://doi.org/10.1137/1.9781611972030), *Elliptic Problems in Nonsmooth Domains*; [Maz'ya 2011](https://doi.org/10.1007/978-3-642-15564-2), *Sobolev Spaces*; [Verchota 1984](https://doi.org/10.1016/0022-1236(84)90066-1), *Layer potentials and regularity for the Dirichlet problem for Laplace's equation in Lipschitz domains*; [Harrington 2008](https://doi.org/10.4310/mrl.2008.v15.n3.a8), *The Order of Plurisubharmonicity on Pseudoconvex Domains with Lipschitz Boundaries*; [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*


### Non-Convex Polygonal Corner Obstruction to Global $H^2$ Regularity

`PaperLib.Analysis.ConvexPolyhedronSobolev.CornerObstruction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ConvexPolyhedronSobolev/CornerObstruction.lean) · 11 public theorems · 4 definitions · 883 lines

This module formalizes the planar L-shaped polygon $\Omega_L = (-1, 1)^2 \setminus [0, 1)^2 \subset \mathbb{R}^2$ as an open subset `CornerObstruction.lShapedPolygonOpens` of `EuclideanSpace ℝ (Fin 2)`, bridges its metric, convexity, and Lipschitz-domain geometry to `TauCeti.lShapedPolygon`, and proves the non-convex polygonal corner obstruction to global $W^{2,2}$ regularity for the homogeneous Dirichlet Poisson problem: despite $\Omega_L$ being a bounded Lipschitz polygon with flat boundary segments, its re-entrant corner of interior angle $3\pi/2 > \pi$ at the origin admits a smooth forcing $f \in C^\infty(\mathbb{R}^2)$ (hence $C^\infty$ on $\overline{\Omega_L}$ and square-integrable on $\Omega_L$) whose unique weak Dirichlet solution $u \in H^1_0(\Omega_L)$ of $-\Delta u = f$ is not the first-order part of any element of $W^{2,2}(\Omega_L)$.

**Main declarations**

- `CornerObstruction.lShapedPolygonOpens`, `CornerObstruction.lShapedPolygonOpens_def`, `CornerObstruction.mem_lShapedPolygonOpens_iff`, `CornerObstruction.coe_lShapedPolygonOpens`: the planar L-shaped polygon $(-1, 1)^2 \setminus [0, 1)^2$ bundled in `Opens (EuclideanSpace ℝ (Fin 2))`.
- `CornerObstruction.preimage_finTwoEquivProd_lShapedPolygon`, `CornerObstruction.image_symm_finTwoEquivProd_lShapedPolygon`, `CornerObstruction.image_finTwoEquivProd_lShapedPolygonOpens`, `CornerObstruction.lShapedPolygonOpens_subset_ball`, `CornerObstruction.isBounded_lShapedPolygonOpens`, `CornerObstruction.not_convex_lShapedPolygonOpens`, `CornerObstruction.isLipschitzDomain_lShapedPolygonOpens`: isometric bridge to `TauCeti.lShapedPolygon` under `EuclideanSpace.finTwoEquivProd ℝ`, boundedness, non-convexity, and Lipschitz-domain regularity.
- `CornerObstruction.exists_smooth_rhs_isWeakSolutionDirichlet_not_wkp_two_lShapedPolygonOpens`: existence of a globally smooth right-hand side $F \in C^\infty(\mathbb{R}^2; \mathbb{R})$ (hence smooth on $\overline{\Omega_L}$ and in $L^2(\Omega_L)$) and the unique weak Dirichlet Poisson solution $u \in W^{1,2}_0(\Omega_L)$ of $-\Delta u = F$ such that no $W \in W^{2,2}(\Omega_L)$ has first-order part equal to $u$.

**Sources**: [Grisvard 2011](https://doi.org/10.1137/1.9781611972030), *Elliptic Problems in Nonsmooth Domains*; [Dauge 1988](https://doi.org/10.1007/bfb0086682), *Elliptic Boundary Value Problems on Corner Domains*; [Maz'ya & Rossmann 1991](https://doi.org/10.1007/bf00136815), *On the Agmon-Miranda maximum principle for solutions of elliptic equations in polyhedral and polygonal domains*; [Verchota 1984](https://doi.org/10.1016/0022-1236(84)90066-1), *Layer potentials and regularity for the Dirichlet problem for Laplace's equation in Lipschitz domains*; [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*


### Facet-by-Facet Gauss--Green Divergence, Green's Identity, and Rellich--Pohozaev Formula

`PaperLib.Analysis.ConvexPolyhedronSobolev.FacetGaussGreen` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ConvexPolyhedronSobolev/FacetGaussGreen.lean) · 11 public theorems · 0 definitions · 1,027 lines

This module establishes the facet-by-facet Gauss--Green divergence theorem on presented open convex polyhedra $\Omega(\nu, c)$ with pairwise distinct unit outer normals, first for compactly supported $C^1$ vector and scalar fields on arbitrary (possibly unbounded or empty) open convex polyhedra and then for arbitrary $C^1$ vector and scalar fields on bounded open convex polyhedra, and deduces polyhedral Green's first identity together with the polyhedral Rellich--Pohozaev radial multiplier identity and its homogeneous Dirichlet facet nonnegativity.

**Main declarations**

- `TauCeti.integrableOn_polyhedronFacet_inner_of_hasCompactSupport`, `TauCeti.setIntegral_openPolyhedron_trace_fderiv_of_hasCompactSupport`, `TauCeti.setIntegral_openPolyhedron_fderiv_apply_of_hasCompactSupport`: facet-by-facet Gauss--Green divergence theorem and directional derivative formula for compactly supported $C^1$ fields on arbitrary open convex polyhedra with pairwise distinct unit outer normals.
- `TauCeti.euclideanHausdorffMeasure_polyhedronFacet_lt_top`, `TauCeti.euclideanHausdorffMeasure_frontier_openPolyhedron_eq_sum`, `TauCeti.setIntegral_openPolyhedron_trace_fderiv`, `TauCeti.setIntegral_openPolyhedron_fderiv_apply`: finite $(n - 1)$-dimensional Hausdorff surface area of bounded open convex polyhedra and facet-by-facet Gauss--Green theorem for arbitrary $C^1$ fields.
- `TauCeti.setIntegral_openPolyhedron_green_first`: facet-by-facet Green's first identity $\int_\Omega (v \Delta u + \langle \nabla u, \nabla v \rangle) = \sum_i \int_{\Gamma_i} v \langle \nabla u, \nu_i \rangle\,\mathrm{d}\mathcal{H}^{n-1}$.
- `TauCeti.setIntegral_openPolyhedron_rellich_pohozaev`, `TauCeti.setIntegral_openPolyhedron_rellich_pohozaev_of_eq_zero_on_facets`, `TauCeti.nonneg_rellich_pohozaev_boundary_of_mem_closedPolyhedron`: polyhedral Rellich--Pohozaev multiplier identity, simplified normal-derivative form under facet vanishing, and nonnegativity for anchors $x_0 \in P(\nu, c)$.

**Sources**: [Grisvard 2011](https://doi.org/10.1137/1.9781611972030), *Elliptic Problems in Nonsmooth Domains*; [Evans & Gariepy 2015](https://doi.org/10.1201/b18333), *Measure Theory and Fine Properties of Functions, Revised Edition*; [Cummings & Feng 2006](https://doi.org/10.1142/s021820250600108x), *Sharp Regularity Coefficient Estimates for Complex-Valued Acoustic and Elastic Helmholtz Equations*; [Maz'ya & Rossmann 1991](https://doi.org/10.1007/bf00136815), *On the Agmon-Miranda maximum principle for solutions of elliptic equations in polyhedral and polygonal domains*; [Verchota 1984](https://doi.org/10.1016/0022-1236(84)90066-1), *Layer potentials and regularity for the Dirichlet problem for Laplace's equation in Lipschitz domains*


### Grisvard's Polyhedral $H^2$ Identity, Open-Facet Regularity, and Box Presentations

`PaperLib.Analysis.ConvexPolyhedronSobolev.FacetRegularity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ConvexPolyhedronSobolev/FacetRegularity.lean) · 20 public theorems · 3 definitions · 550 lines

This module proves Grisvard's classical $L^2$ Hessian--Laplacian identity on bounded open convex polyhedra, establishes local $H^2$ elliptic regularity up to every open facet away from the codimension-two ridge locus, and formulates open orthogonal polyhedral boxes together with their canonical $2|\iota|$-facet unit-normal half-space presentations:

1. **Grisvard's classical $L^2$ Hessian--Laplacian identity on polyhedra**: on a bounded open convex polyhedron $\Omega(\nu, c)$ in a finite-dimensional real Hilbert space $F$ with pairwise distinct unit outer normals, every $u \in C^3(F; \mathbb{R})$ constant or normal-derivative-free on each open facet $\Gamma_i^\circ(\nu, c)$ satisfies $\int_{\Omega(\nu, c)} \lVert D(\nabla u) \rVert_{\mathrm{HS}}^2 = \int_{\Omega(\nu, c)} (\Delta u)^2$.
2. **Local $H^2$ regularity up to every open facet**: away from the codimension-two ridge locus $\Sigma(\nu, c)$, every weak Dirichlet solution $u \in H^1_0(\Omega)$ of a uniformly elliptic second-order PDE with Lipschitz principal part restricts to $W^{2,2}(\Omega \cap V)$.
3. **Orthogonal polyhedral boxes**: `TauCeti.polyhedronBox a b` and its canonical signed-coordinate unit-normal presentation `(TauCeti.polyhedronBoxNormal, TauCeti.polyhedronBoxThreshold a b)`.

**Main declarations**

- `TauCeti.setIntegral_openPolyhedron_sq_hilbertSchmidtNorm_eq_sq_laplacian`, `TauCeti.setIntegral_openPolyhedron_sq_hilbertSchmidtNorm_eq_of_eq_zero_on_facets`.
- `TauCeti.openPolyhedron_sdiff_polyhedronRidgeLocus`, `TauCeti.PDE.UniformlyEllipticOn.exists_lowerOrder_eq_restrictL_openPolyhedron`, `TauCeti.PDE.exists_lowerOrder_eq_restrictL_openPolyhedron_laplacian`.
- `TauCeti.polyhedronBox`, `TauCeti.polyhedronBox_def`, `TauCeti.coe_polyhedronBox`, `TauCeti.mem_polyhedronBox_iff`, `TauCeti.isBounded_polyhedronBox`, `TauCeti.nonempty_polyhedronBox`, `TauCeti.polyhedronBoxNormal`, `TauCeti.polyhedronBoxNormal_def`, `TauCeti.polyhedronBoxThreshold`, `TauCeti.polyhedronBoxThreshold_def`, `TauCeti.openPolyhedron_polyhedronBox`, `TauCeti.openPolyhedronOpens_polyhedronBox`.

**Sources**: [Grisvard 2011](https://doi.org/10.1137/1.9781611972030), *Elliptic Problems in Nonsmooth Domains*; [Dauge 1988](https://doi.org/10.1007/bfb0086682), *Elliptic Boundary Value Problems on Corner Domains*; [Maz'ya & Rossmann 1991](https://doi.org/10.1007/bf00136815), *On the Agmon-Miranda maximum principle for solutions of elliptic equations in polyhedral and polygonal domains*; [Verchota 1984](https://doi.org/10.1016/0022-1236(84)90066-1), *Layer potentials and regularity for the Dirichlet problem for Laplace's equation in Lipschitz domains*; [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*


### Unit-Normal Polyhedral Presentations, Facet Stratification, and Ridge Nullity

`PaperLib.Analysis.ConvexPolyhedronSobolev.FacetStratification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ConvexPolyhedronSobolev/FacetStratification.lean) · 50 public theorems · 10 definitions · 977 lines

This module formulates finite unit-normal half-space presentations of convex polyhedra on finite-dimensional real Hilbert spaces, proves their topological closure, facet stratification, local half-space neighborhood structure around open facets, and `(finrank ℝ F - 1)`-dimensional Euclidean Hausdorff nullity of codimension-two boundary ridges under pairwise distinct outer normals, and constructs both the positive unit-cube witness `(0, 1)^n` and the non-convex planar L-shaped Lipschitz polygon `(-1, 1)^2 \ [0, 1)^2`.

**Main declarations**

- `TauCeti.polyhedronHyperplane`, `TauCeti.openPolyhedron`, `TauCeti.closedPolyhedron`, `TauCeti.polyhedronFacet`, `TauCeti.openPolyhedronFacet`, `TauCeti.polyhedronRidge`, `TauCeti.polyhedronRidgeLocus`: bounding hyperplanes $H_i(\nu, c)$, open polyhedron $\Omega(\nu, c)$, closed half-space intersection $P(\nu, c)$, boundary facets $\Gamma_i(\nu, c)$, open facets $\Gamma_i^\circ(\nu, c)$, pairwise boundary ridges $R_{ij}(\nu, c)$, and singular ridge locus $\Sigma(\nu, c)$, with `_def` and `@[simp, grind =]` membership APIs.
- `TauCeti.isLipschitzDomain_openPolyhedron`, `TauCeti.isOpen_openPolyhedron`, `TauCeti.convex_openPolyhedron`, `TauCeti.interior_closedPolyhedron`, `TauCeti.closure_openPolyhedron_eq_closedPolyhedron`, `TauCeti.polyhedronFacet_eq_closedPolyhedron_inter`, `TauCeti.frontier_openPolyhedron_eq_iUnion_polyhedronFacet`, `TauCeti.frontier_openPolyhedron_eq_iUnion_openPolyhedronFacet_union_ridgeLocus`, `TauCeti.pairwise_disjoint_openPolyhedronFacet`, `TauCeti.exists_ball_inter_openPolyhedron_eq_halfSpace`: Lipschitz domain regularity, topological closure, facet decomposition, and local flat half-space neighborhoods of open facets.
- `TauCeti.euclideanHausdorffMeasure_inter_hyperplanes_eq_zero`, `TauCeti.euclideanHausdorffMeasure_polyhedronRidge_eq_zero`, `TauCeti.euclideanHausdorffMeasure_polyhedronRidgeLocus_eq_zero`, `TauCeti.euclideanHausdorffMeasure_polyhedronFacet_diff_open_eq_zero`: codimension-two boundary ridge $\mathcal{H}^{n-1}$-nullity under pairwise distinct unit outer normals.
- `TauCeti.unitCubeNormal`, `TauCeti.unitCubeThreshold`, `TauCeti.openPolyhedron_unitCube`, `TauCeti.euclideanHausdorffMeasure_polyhedronFacet_unitCube`, `TauCeti.lShapedPolygon`, `TauCeti.not_convex_lShapedPolygon`, `TauCeti.isLipschitzDomain_lShapedPolygon`: concrete unit-cube and non-convex L-shaped polygon witnesses.

**Sources**: [Grisvard 2011](https://doi.org/10.1137/1.9781611972030), *Elliptic Problems in Nonsmooth Domains*; [Brøndsted 1983](https://doi.org/10.1007/978-1-4612-1148-8), *An Introduction to Convex Polytopes*; [Gale, Klee & Rockafellar 1968](https://doi.org/10.1090/s0002-9939-1968-0230219-6), *Convex functions on convex polytopes*; [Maz'ya & Rossmann 1991](https://doi.org/10.1007/bf00136815), *On the Agmon-Miranda maximum principle for solutions of elliptic equations in polyhedral and polygonal domains*


### Sobolev Extension, Embeddings, Facet Trace Operators, and Zero-Trace Characterization

`PaperLib.Analysis.ConvexPolyhedronSobolev.FacetTrace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ConvexPolyhedronSobolev/FacetTrace.lean) · 23 public theorems · 7 definitions · 841 lines

This module transports global $W^{1,p}$ extension, smooth-up-to-boundary density, Rellich--Kondrachov compactness, Sobolev $L^{p^*}$ embeddings ($1 \le p < n$), and Morrey $C^{0, 1 - n/p}$ embeddings ($n < p < \infty$) to bounded open convex polyhedra in arbitrary nontrivial finite-dimensional real Hilbert spaces $F$, constructs the canonical polyhedral frontier trace $T_{\partial\Omega} \colon W^{1,p}(\Omega) \to L^p(\partial\Omega, \mathcal{H}^{n-1})$ and $i$-th facet trace operators $T_i \colon W^{1,p}(\Omega) \to L^p(\Gamma_i, \mathcal{H}^{n-1})$ ($1 \le p < \infty$), proves classical boundary consistency, uniqueness, and Sobolev facet integration by parts, and characterizes $W^{1,p}_0(\Omega)$ as the joint kernel $\bigcap_{i \in I} \ker T_i$ of all facet traces.

**Main declarations**

- `TauCeti.openPolyhedronOpens`: `openPolyhedron ν c` bundled as `TopologicalSpace.Opens F` for finite presentations.
- `TauCeti.W1p.exists_extensionL_openPolyhedron`, `TauCeti.W1p.denseRange_restrictL_ofTestFunctionₗ_openPolyhedron`, `TauCeti.W1p.isCompactOperator_valueL_openPolyhedron`, `TauCeti.W1p.exists_sobolevEmbeddingL_openPolyhedron`, `TauCeti.W1p.exists_isCompactOperator_openPolyhedron`, `TauCeti.W1p.exists_morreyEmbeddingL_openPolyhedron`: global Sobolev extension, smooth-up-to- boundary density, Rellich--Kondrachov compactness, critical/subcritical Sobolev embeddings, and supercritical Morrey Hölder embeddings on bounded open convex polyhedra.
- `TauCeti.W1p.polyhedronFrontierTrace`, `TauCeti.W1p.polyhedronFrontierTrace_zero`, `TauCeti.W1p.polyhedronFrontierTrace_ae_eq_of_continuousOn`, `TauCeti.W1p.eq_polyhedronFrontierTrace`, `TauCeti.W1p.polyhedronFacetTrace`, `TauCeti.W1p.polyhedronFacetTrace_def`, `TauCeti.W1p.polyhedronFacetTrace_apply`, `TauCeti.W1p.polyhedronFacetTrace_zero`, `TauCeti.W1p.polyhedronFacetTrace_ae_eq_polyhedronFrontierTrace`, `TauCeti.W1p.polyhedronFacetTrace_ae_eq_of_continuousOn`, `TauCeti.W1p.eq_polyhedronFacetTrace`: frontier and facet trace operators on bounded open convex polyhedra, continuous-on-closure boundary consistency, and uniqueness.
- `TauCeti.W1p.setIntegral_openPolyhedron_fderiv_mul_value_add_mul_inner_gradient`: first-order Sobolev facet integration by parts in $W^{1,p}(\Omega)$ against facet traces.
- `TauCeti.W1p.mem_w1p0Submodule_openPolyhedron_iff_forall_polyhedronFacetTrace_eq_zero`, `TauCeti.W1p.iInf_ker_polyhedronFacetTrace`: characterization of $W^{1,p}_0(\Omega)$ via simultaneous vanishing of all facet traces.
- `TauCeti.W1p.polyhedronFacetTrace_const_one_unitCube`, `TauCeti.W1p.exists_polyhedronFacetTrace_ne_zero_and_notMem_w1p0Submodule_unitCube`: concrete unit-cube non-vacuity witnesses.

**Sources**: [Grisvard 2011](https://doi.org/10.1137/1.9781611972030), *Elliptic Problems in Nonsmooth Domains*; [Leoni 2017](https://doi.org/10.1090/gsm/181), *A First Course in Sobolev Spaces*; [Maz'ya 2011](https://doi.org/10.1007/978-3-642-15564-2), *Sobolev Spaces*; [Verchota 1984](https://doi.org/10.1016/0022-1236(84)90066-1), *Layer potentials and regularity for the Dirichlet problem for Laplace's equation in Lipschitz domains*; [Maz'ya & Rossmann 1991](https://doi.org/10.1007/bf00136815), *On the Agmon-Miranda maximum principle for solutions of elliptic equations in polyhedral and polygonal domains*


### Continuous Mixed-Boundary Velocity--Pressure LBB Inf--Sup Condition on 2D Rectangles

`PaperLib.Analysis.ConvexPolyhedronSobolev.RectangleInfSup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ConvexPolyhedronSobolev/RectangleInfSup.lean) · 32 public theorems · 27 definitions · 1,496 lines

This module proves the exact continuous velocity--pressure Ladyzhenskaya--Babuška--Brezzi (LBB) inf--sup condition on any open planar rectangle $\Omega = (0, L) \times (0, d) \subset \mathbb{R}^2$ ($L > 0$, $d > 0$) for any componentwise mixed-boundary velocity test space $Y_S = \{v \in H^1(\Omega)^2 : \forall c \in \{0, 1\},\, \forall i \in S(c),\, T_i(v_c) = 0\}$ whose Dirichlet boundary mask $S : \mathrm{Fin}\,2 \to \mathrm{Set}\,(\mathrm{Fin}\,4)$ satisfies $S(0) \subseteq \{0, 2, 3\}$ and $S(1) \subseteq \{0\}$ (in particular, the partial-Dirichlet space with $v = 0$ on the left side $\Gamma_0 = \{0\} \times [0, d]$ and the mixed tangential-Dirichlet space with $v = 0$ on $\Gamma_0$ and zero tangential velocity $v_0 = 0$ on the horizontal walls $\Gamma_2 \cup \Gamma_3$, leaving the right side $\Gamma_1 = \{L\} \times [0, d]$ unconstrained), paired with the full pressure space $Q = L^2(\Omega)$ without any zero-mean restriction. It also identifies the full-Dirichlet mask $S(c) = \mathrm{univ}$ with $H^1_0(\Omega)^2$.

**Main declarations**

- Rectangle half-space presentation and facet geometry: `rectNormal`, `rectThreshold`, `rectOpens`, `norm_rectNormal`, `pairwise_ne_rectNormal`, `openPolyhedron_rect_eq`, `isBounded_openPolyhedron_rect`, `polyhedronFacet_rect_zero`, `polyhedronFacet_rect_one`, `polyhedronFacet_rect_two`, `polyhedronFacet_rect_three`.
- Parameterized facet-trace Dirichlet velocity subspaces: `rectFacetZeroVelSubmodule`, `mem_rectFacetZeroVelSubmodule_iff`, `rectFacetZeroVelSubmodule_anti`, `isClosed_rectFacetZeroVelSubmodule`, `completeSpace_rectFacetZeroVelSubmodule`, `rectTangentialSlipMask`, `rectMixedVelSubmodule`, `mem_rectMixedVelSubmodule_iff`, `rectPartialDirichletSubmodule`, `mem_rectPartialDirichletSubmodule_iff`, `rectFullDirichletSubmodule`, `mem_rectFullDirichletSubmodule_iff_mem_w1p0`.
- Divergence bilinear form and right inverse: `rectDivBilin`, `rectDivBilin_apply`, `rectInfSupConst`, `rectInfSupConst_pos`, `rectDivRightInverse`, `sobolevDivL_rectDivRightInverse`, `norm_rectDivRightInverse_le`.
- Continuous LBB inf--sup theorems and non-vacuity witness: `rectDivBilin_flip_satisfiesInfSupWith`, `rectDivBilin_infSup_sSup`, `rectDivRightInverse_const_one_ne_zero`, `rectPartialDirichlet_divBilin_flip_satisfiesInfSupWith`, `rectMixedVel_divBilin_flip_satisfiesInfSupWith`.

**Sources**: [Girault & Raviart 1986](https://doi.org/10.1007/978-3-642-61623-5), *Finite Element Methods for Navier-Stokes Equations*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Brezzi 1974](https://doi.org/10.1051/m2an/197408r201291), *On the existence, uniqueness and approximation of saddle-point problems arising from lagrangian multipliers*; [Chizhonkov & Olshanskii 2000](https://doi.org/10.1051/m2an:2000110), *On the domain geometry dependence of the LBB condition*; [Dobrowolski 2003](https://doi.org/10.1002/mana.200310052), *On the LBB constant on stretched domains*


