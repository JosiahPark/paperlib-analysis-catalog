# Free Boundary

Area `PaperLib.Analysis.FreeBoundary` of DeepMind's PaperLib: 16 modules, 414 public theorems, 123 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AnnularDomain` | 32 | Annular Domains and Boundary Geometry |
| `AnnularHarmonicProblems` | 19 | Annular Harmonic Boundary Value Problems and Kohn–Vogelius Energy |
| `BoundaryHolder` | 60 | Boundary Hölder Spaces and Smooth Tubular Collars |
| `CampanatoPerturbation` | 3 | Campanato Perturbation Regularity for Perturbed Dirichlet Minimizers |
| `DropletFlow` | 18 | Quasi-Static Droplet Free-Boundary Flow |
| `LongRangeSegregation` | 42 | Long-Range Segregation Elliptic PDE Systems and Singular-Limit Configurations |
| `NormalChart` | 6 | Local `C^{2,α}` Chart Construction and Inverse-Hessian Hölder Bounds |
| `NormalGraph` | 17 | Admissible `C^{2,α}` Normal-Graph Domains |
| `PoissonGradientHolder` | 5 | Interior Gradient Hölder Regularity for Poisson Equations on Euclidean Balls |
| `QuasiNormalFlow` | 56 | Quasi-normal vector fields, tubular strips, and space-time Banach norms |
| `Rescaling` | 18 | Perturbed Dirichlet Energies and Ball Rescaling in Sobolev Space |
| `SegregationFreeBoundary` | 56 | Free-Boundary Decomposition, Asymptotic Cone, and Generalized Angle for Long-Range Segregation |
| `SmoothDomain` | 8 | Smooth Bounded Domains, `C^{2,α}` Charts, and Smooth Outward Normal Extensions |
| `StripFlatteningCalculus` | 49 | Free-Boundary Strip Domains, Flattening Diffeomorphisms, and Transformed Stokes Operators |
| `Torsion` | 18 | Normalized Elastic Torsion Problem and Boundary Hopf Nondegeneracy |
| `TubularCollarCoarea` | 7 | Eikonal Tubular Collar Geometry and Coarea Integral Bounds on Smooth Domains |

### Annular Domains and Boundary Geometry

`PaperLib.Analysis.FreeBoundary.AnnularDomain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FreeBoundary/AnnularDomain.lean) · 32 public theorems · 2 definitions · 723 lines

This module develops the topological and differential-geometric properties of annular regions `D \ closure ω` formed by removing the closure of an inner domain `ω` from a strictly larger outer domain `D`.

**Main Definitions**

- `FreeBoundary.annularRegion`: the annular region `D \ closure ω` associated with sets `D` and `ω` in a topological space.
- `FreeBoundary.IsAdmissibleC2AlphaInclusion`: predicate stating that `D, ω ⊆ ℝⁿ` are simply connected `C^{2,α}` domains with `closure ω ⊆ D` such that `D \ closure ω` is connected.

**Main Results**

- `FreeBoundary.disjoint_frontier_of_closure_subset`, `FreeBoundary.closure_annularRegion_eq`, `FreeBoundary.frontier_annularRegion_eq`: topological separation, closure, and frontier identities for `D \ closure ω`.
- `FreeBoundary.exists_pos_dist_closure_frontier`, `FreeBoundary.exists_pos_norm_sub_closure_frontier`: positive separation between `closure ω` and `frontier D` in proper metric and normed spaces.
- `FreeBoundary.isC2AlphaDomain_annularRegion` and `FreeBoundary.IsAdmissibleC2AlphaInclusion.isC2AlphaDomain_annularRegion`: the annular region of nested `C^{2,α}` domains is again a `C^{2,α}` domain.
- `FreeBoundary.c1OutwardNormal_annularRegion_outer` and `FreeBoundary.c1OutwardNormal_annularRegion_inner`: the outward unit normal of `D \ closure ω` coincides with the outward unit normal of `D` on `frontier D` and with the negation of the outward unit normal of `ω` on `frontier ω`.
- `FreeBoundary.isAdmissibleC2AlphaInclusion_concentricBalls`, `FreeBoundary.not_isAdmissibleC2AlphaInclusion_concentricBalls_dim1`, `FreeBoundary.not_isAdmissibleC2AlphaInclusion_self`: non-degenerate witness in dimension `n ≥ 2` and sharpness counterexamples.

**Literature-linked results**

- *theorem, close match* — Formalizes annular Euclidean domains bounded by nested C2,alpha domains, proving connectedness, disjoint boundary decomposition, C2,alpha boundary regularity, and inner/outer unit-normal orientation identities. (32 declarations; Delfour & Zolésio 2011; Prüss & Simonett 2016)

**Sources**: [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Caffarelli & Salsa 2005](https://doi.org/10.1090/gsm/068), *A Geometric Approach to Free Boundary Problems*; [Delfour & Zolésio 2011](https://doi.org/10.1137/1.9780898719826), *Shapes and Geometries*; [Prüss & Simonett 2016](https://doi.org/10.1007/978-3-319-27698-4), *Moving Interfaces and Quasilinear Parabolic Evolution Equations*


### Annular Harmonic Boundary Value Problems and Kohn–Vogelius Energy

`PaperLib.Analysis.FreeBoundary.AnnularHarmonicProblems` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FreeBoundary/AnnularHarmonicProblems.lean) · 19 public theorems · 4 definitions · 694 lines

Boundary value problems, uniqueness, and Kohn–Vogelius energy functional for harmonic functions on annular domains `D \ closure ω` in `EuclideanSpace ℝ (Fin n)` (`n ≥ 1`), proved under standard Lean axioms:

1. **Annular Dirichlet problem** (`EllipticPDE.IsAnnularDirichletSol`): harmonicity on `D \ closure ω`, continuous gradient up to `closure (D \ closure ω)`, homogeneous Dirichlet condition `u = 0` on `frontier ω`, and inhomogeneous Dirichlet condition `u = f` on `frontier D`, together with uniqueness (`EllipticPDE.unique_of_isAnnularDirichletSol`) on `C¹` annular domains via the weak maximum principle.
2. **Annular mixed Dirichlet–Neumann problem** (`EllipticPDE.IsAnnularMixedNeumannSol`): harmonicity on `D \ closure ω`, continuous gradient up to `closure (D \ closure ω)`, `u = 0` on `frontier ω`, and outward normal derivative `⟪grad_u x, ν_D x⟫_ℝ = g x` on `frontier D`.
3. **Kohn–Vogelius energy** (`EllipticPDE.kohnVogeliusEnergy`): the squared `L²` gradient gap `∫ x in Ω, ‖grad_uD x - grad_uN x‖ ^ 2`, non-negativity, and characterization of vanishing energy (`EllipticPDE.kohnVogeliusEnergy_eq_zero_iff_eqOn_closure`) on connected `C¹` annular domains.
4. **Explicit radial witness and counterexample**: concentric-ball 2D radial logarithmic potential (`EllipticPDE.exists_annular_dirichlet_and_mixedNeumann_2D`) and non-solution witness for the constant function `1` (`EllipticPDE.not_isAnnularDirichletSol_one`).

**Public declarations** (extracted from source; the module docstring lists none)

`IsAnnularDirichletSol`, `isAnnularDirichletSol_def`, `isAnnularDirichletSol_iff`, `IsAnnularDirichletSol.harmonicOnNhd`, `IsAnnularDirichletSol.hasContinuousGradOnClosure`, `IsAnnularDirichletSol.eq_zero_on_frontier_inner`, `IsAnnularDirichletSol.eq_on_frontier_outer`, `unique_of_isAnnularDirichletSol`, `IsAnnularMixedNeumannSol`, `isAnnularMixedNeumannSol_def`, `isAnnularMixedNeumannSol_iff`, `IsAnnularMixedNeumannSol.harmonicOnNhd`, `IsAnnularMixedNeumannSol.hasContinuousGradOnClosure`, `IsAnnularMixedNeumannSol.eq_zero_on_frontier_inner`, `IsAnnularMixedNeumannSol.normalDeriv_eq_on_frontier_outer`, `kohnVogeliusEnergy`, `kohnVogeliusEnergy_def`, `kohnVogeliusEnergy_apply`, `kohnVogeliusEnergy_nonneg`, `kohnVogeliusEnergy_eq_zero_iff_eqOn_closure`, `exists_annular_dirichlet_and_mixedNeumann_2D`, `not_isAnnularDirichletSol_one`

**Literature-linked results**

- *theorem, close match* — Formalizes annular harmonic Dirichlet and mixed Dirichlet-Neumann boundary value problems together with the Kohn-Vogelius mismatch energy and its vanishing iff Cauchy-data solutions coincide. (19 declarations; Kohn & Vogelius 1984; Kohn & Vogelius 1985; Delfour & Zolésio 2011)

**Sources**: [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Caffarelli & Salsa 2005](https://doi.org/10.1090/gsm/068), *A Geometric Approach to Free Boundary Problems*; [Kohn & Vogelius 1984](https://doi.org/10.1002/cpa.3160370302), *Determining conductivity by boundary measurements*; [Kohn & Vogelius 1985](https://doi.org/10.1002/cpa.3160380513), *Determining conductivity by boundary measurements II. Interior results*; [Delfour & Zolésio 2011](https://doi.org/10.1137/1.9780898719826), *Shapes and Geometries*


### Boundary Hölder Spaces and Smooth Tubular Collars

`PaperLib.Analysis.FreeBoundary.BoundaryHolder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FreeBoundary/BoundaryHolder.lean) · 60 public theorems · 14 definitions · 1,276 lines

Flags: 2 formalization caveats

Constructs the intrinsic boundary Hölder Banach space `TauCeti.PDE.BoundaryCkAlphaSpace k α Ω₀` as the quotient of `DomainCkHolderSpace k α (domainBoundingOpen Ω₀) ℝ` by functions vanishing on `frontier Ω₀`, together with evaluation and order-lowering bounded linear operators and smooth tubular collar coordinates `(tubularProj Ω₀, tubularSignedDist Ω₀)` over any smooth connected bounded domain `Ω₀ ⊆ ℝⁿ` (`n ≥ 2`).

**Main declarations**

- `TauCeti.PDE.domainBoundingRadius`, `TauCeti.PDE.domainBoundingOpen`: ambient enclosing open ball `B_R(0) ⊇ closure Ω₀`.
- `TauCeti.PDE.boundaryVanishingSubmodule`, `TauCeti.PDE.BoundaryCkAlphaSpace`: boundary vanishing closed subspace and quotient Banach space `C^{k,α}(frontier Ω₀)`.
- `TauCeti.PDE.boundaryEval`, `TauCeti.PDE.boundaryEvalCLM`, `TauCeti.PDE.boundaryInclusionOrderL`, `TauCeti.PDE.boundaryC1Norm`: boundary evaluation, order-lowering inclusion `C^{k+1,α}(∂Ω₀) →L[ℝ] C^{k,γ}(∂Ω₀)`, and `C^1` norm.
- `TauCeti.PDE.normalGraphSurface`: shifted normal graph `{z + ρ(z) ν₀(z) | z ∈ frontier Ω₀}`.
- `TauCeti.PDE.tubularCollarRadius`, `TauCeti.PDE.tubularCollar`, `TauCeti.PDE.tubularProj`, `TauCeti.PDE.tubularSignedDist`, `TauCeti.PDE.tubular_bijective_and_smooth`: canonical `C^∞` tubular collar coordinates over `frontier Ω₀`.

**Literature-linked results**

- *theorem, close match* — Constructs normal-graph hypersurfaces and smooth tubular collars around bounded smooth domains with smooth nearest-point projection and signed distance. (21 declarations; Prüss & Simonett 2016; Delfour & Zolésio 2011)
- *theorem, close match* — Constructs quotient Banach spaces of Ck,alpha boundary functions modulo ambient functions vanishing on the frontier, together with bounded boundary evaluation and C1 seminorms. (40 declarations; Prüss & Simonett 2016; Escher & Simonett 1997)

**Sources**: [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Evans & Gariepy 2015](https://doi.org/10.1201/b18333), *Measure Theory and Fine Properties of Functions, Revised Edition*; [Prüss & Simonett 2016](https://doi.org/10.1007/978-3-319-27698-4), *Moving Interfaces and Quasilinear Parabolic Evolution Equations*; [Delfour & Zolésio 2011](https://doi.org/10.1137/1.9780898719826), *Shapes and Geometries*; [Escher & Simonett 1997](https://doi.org/10.57262/ade/1366741151), *Classical solutions for Hele-Shaw models with surface tension*


### Campanato Perturbation Regularity for Perturbed Dirichlet Minimizers

`PaperLib.Analysis.FreeBoundary.CampanatoPerturbation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FreeBoundary/CampanatoPerturbation.lean) · 3 public theorems · 5 definitions · 1,475 lines

Establishes Campanato's interior oscillation decay and $C^{0,\alpha}$ Hölder regularity theory for local minimizers of quadratically growing perturbations of the Dirichlet energy $$\mathcal{F}_\delta(v, B_1(0)) = \int_{B_1(0)} \left(\|\nabla v(x)\|^2 + \delta F(x, v(x))\right) dx$$ in arbitrary dimension $d \ge 1$, where $0 \le F(x, z) \le K(1 + z^2)$ for $K \ge 1$ and small $\delta > 0$, together with an explicit non-constant minimizer benchmark.

**Main declarations**

- All declarations are in the `PDE` namespace:
- `exists_setAverage_ball_sub_sq_le_of_isPerturbedDirichletMinimizer`: one-step Campanato $L^2$-oscillation decay for perturbed Dirichlet minimizers on `TauCeti.unitBallOpens (EuclideanSpace ℝ (Fin d))`.
- `exists_holderOnWith_preciseRepresentative_of_isPerturbedDirichletMinimizer`: all-scales Campanato oscillation decay, uniform interior $L^\infty$ bound, and interior $C^{0,\alpha}$ Hölder regularity on `closedBall 0 (1 / 2)`.
- `exists_nonconstant_isPerturbedDirichletMinimizer_unitBall`: explicit non-constant affine minimizer witness $u(x) = \frac{1}{2} x_{i_0}$ with zero potential energy in every dimension $d \ge 1$.

**Literature-linked results**

- *theorem, close match* — Proves interior Campanato square-oscillation decay and local Hölder continuity of precise representatives for local minimizers of bounded-perturbation Dirichlet energies. (3 declarations; Giaquinta & Martinazzi 2012; Alt & Caffarelli 1981)

**Sources**: [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Caffarelli & Salsa 2005](https://doi.org/10.1090/gsm/068), *A Geometric Approach to Free Boundary Problems*; [Giaquinta & Martinazzi 2012](https://doi.org/10.1007/978-88-7642-443-4), *An Introduction to the Regularity Theory for Elliptic Systems, Harmonic Maps and Minimal Graphs*; [Alt & Caffarelli 1981](https://doi.org/10.1515/crll.1981.325.105), *Existence and regularity for a minimum problem with free boundary*


### Quasi-Static Droplet Free-Boundary Flow

`PaperLib.Analysis.FreeBoundary.DropletFlow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FreeBoundary/DropletFlow.lean) · 18 public theorems · 3 definitions · 441 lines

Formulates the quasi-static droplet free-boundary evolution over any smooth connected bounded domain `Ω₀ ⊆ ℝⁿ` (`n ≥ 2`) in normal-graph coordinates `Ω(ρ(t))`, defining the outward normal velocity `TauCeti.PDE.dropletNormalVelocity`, classical solutions `TauCeti.PDE.IsClassicalDropletSolution`, and the contact-line concavity growth condition `TauCeti.PDE.IsConcavityGrowthSpeed`, together with initial-velocity extraction and positive and negative power-law mobility witnesses.

**Main declarations**

- `TauCeti.PDE.dropletNormalVelocity`, `TauCeti.PDE.dropletNormalVelocity_def`, `TauCeti.PDE.dropletNormalVelocity_eq_of_hasDerivWithinAt`, `TauCeti.PDE.dropletNormalVelocity_zero`: outward normal velocity `V_ρ(z, t)` of the moving normal-graph boundary `normalGraphDomain`.
- `TauCeti.PDE.IsClassicalDropletSolution`, `TauCeti.PDE.isClassicalDropletSolution_def`, `TauCeti.PDE.isClassicalDropletSolution_iff`: classical solution predicate for `ρ ∈ C([0, T], C^{2,α}(∂Ω₀)) ∩ C¹([0, T], C^{1,α}(∂Ω₀))` obeying `V = F(‖∇ u_t‖)`.
- `TauCeti.PDE.IsClassicalDropletSolution.pos_time`, `TauCeti.PDE.IsClassicalDropletSolution.init_eq_zero`, `TauCeti.PDE.IsClassicalDropletSolution.continuousOn`, `TauCeti.PDE.IsClassicalDropletSolution.boundaryC1Norm_lt_threshold`, `TauCeti.PDE.IsClassicalDropletSolution.boundaryC1Norm_le_threshold`, `TauCeti.PDE.IsClassicalDropletSolution.isC2AlphaDomain`, `TauCeti.PDE.hasDerivWithinAt_boundaryEval_zero_of_isClassicalDropletSolution`: extraction API and initial normal-velocity identity at `t = 0`.
- `TauCeti.PDE.IsConcavityGrowthSpeed`, `TauCeti.PDE.isConcavityGrowthSpeed_def`, `TauCeti.PDE.isConcavityGrowthSpeed_iff`: real-analytic strictly increasing speed law with `lim_{r → 0⁺} F''(r) / F'(r) ≥ γ > 0`.
- `TauCeti.PDE.isConcavityGrowthSpeed_cube_sub_one`, `TauCeti.PDE.isConcavityGrowthSpeed_sq_sub_one`, `TauCeti.PDE.not_isConcavityGrowthSpeed_id`, `TauCeti.PDE.not_isConcavityGrowthSpeed_neg`: canonical positive and negative speed-law witnesses (`r³ - 1`, `r² - 1`, `r`, `-r`).

**Literature-linked results**

- *theorem, exact match* — Formalizes classical normal-graph solutions and concavity-type contact-line speed laws for the quasi-stationary torsion-driven droplet free-boundary flow. (18 declarations; Escher & Guidotti 2015; Escher & Simonett 1997)

**Sources**: [Prüss & Simonett 2016](https://doi.org/10.1007/978-3-319-27698-4), *Moving Interfaces and Quasilinear Parabolic Evolution Equations*; [Caffarelli & Salsa 2005](https://doi.org/10.1090/gsm/068), *A Geometric Approach to Free Boundary Problems*; [Escher & Guidotti 2015](https://doi.org/10.1007/s00526-015-0820-7), *Local well-posedness for a quasi-stationary droplet model*; [Escher & Simonett 1997](https://doi.org/10.57262/ade/1366741151), *Classical solutions for Hele-Shaw models with surface tension*


### Long-Range Segregation Elliptic PDE Systems and Singular-Limit Configurations

`PaperLib.Analysis.FreeBoundary.LongRangeSegregation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FreeBoundary/LongRangeSegregation.lean) · 42 public theorems · 12 definitions · 895 lines

Flags: 2 formalization caveats

Canonical carriers and foundational API for long-range segregation elliptic PDE systems in `EuclideanSpace ℝ (Fin n)`: outer `R`-neighborhoods of a domain, average-type and supremum-type nonlocal interaction operators `H_R`, boundary supports and admissible Hölder boundary data with uniform support density and mutual `R`-separation, viscosity solutions of the penalized elliptic system, and singular-limit configurations as `ε → 0⁺`.

**Main declarations**

- `FreeBoundary.boundaryNeighborhood`, `FreeBoundary.frontier_subset_boundaryNeighborhood`, `FreeBoundary.disjoint_boundaryNeighborhood`, `FreeBoundary.isClosed_boundaryNeighborhood`, `FreeBoundary.isBounded_boundaryNeighborhood`: outer `R`-neighborhood of `Ω`.
- `FreeBoundary.NonlocalInteractionKind`, `FreeBoundary.ballAverageInteraction`, `FreeBoundary.ballSupInteraction`, `FreeBoundary.nonlocalInteraction`: average and supremum nonlocal interaction operators and nonnegativity/vanishing properties.
- `FreeBoundary.boundarySupport`, `FreeBoundary.IsAdmissibleSegregationBoundaryData`: boundary supports and admissible boundary data for `K` segregated populations.
- `FreeBoundary.segregationEllipticOp`, `FreeBoundary.IsSegregationViscositySolution`, `FreeBoundary.IsSegregationLimitConfig`, `FreeBoundary.nonneg_of_isSegregationLimitConfig`, `FreeBoundary.continuousOn_of_isSegregationLimitConfig`: viscosity system and singular-limit configurations.
- `FreeBoundary.exists_isAdmissibleSegregationBoundaryData_witness`: positive witness for admissible boundary data.
- `FreeBoundary.exists_isSegregationViscositySolution_witness`, `FreeBoundary.not_isSegregationViscositySolution_neg_const`, `FreeBoundary.not_isAdmissibleSegregationBoundaryData_radius_two`: solution and sharpness witnesses.

**Literature-linked results**

- *theorem, exact match* — Formalizes outer R-neighborhoods, ball-average and ball-supremum nonlocal competition operators, separated Hölder boundary data, penalized viscosity solutions, and singular-limit configurations for long-range spatial segregation systems. (42 declarations; Caffarelli, Patrizi & Quitalo 2017; Conti, Terracini & Verzini 2005; Caffarelli & Lin 2008)

**Sources**: [Caffarelli & Salsa 2005](https://doi.org/10.1090/gsm/068), *A Geometric Approach to Free Boundary Problems*; [Petrosyan, Shahgholian & Uraltseva 2012](https://doi.org/10.1090/gsm/136), *Regularity of Free Boundaries in Obstacle-Type Problems*; [Caffarelli, Patrizi & Quitalo 2017](https://doi.org/10.4171/jems/747), *On a long range segregation model*; [Conti, Terracini & Verzini 2005](https://doi.org/10.1016/j.aim.2004.08.006), *Asymptotic estimates for the spatial segregation of competitive systems*; [Caffarelli & Lin 2008](https://doi.org/10.1090/s0894-0347-08-00593-6), *Singularly perturbed elliptic systems and multi-valued harmonic functions with free boundaries*


### Local `C^{2,α}` Chart Construction and Inverse-Hessian Hölder Bounds

`PaperLib.Analysis.FreeBoundary.NormalChart` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FreeBoundary/NormalChart.lean) · 6 public theorems · 5 definitions · 569 lines

Local Lipschitz and Hölder bounds on balls, bilinear second-derivative Hölder composition bounds, local `C²` flattening charts from defining functions, and `C^{2,α}` regularity for local inverse diffeomorphisms.

**Main declarations**

- `PaperLib.exists_bound_and_lipschitzOnWith_ball`, `PaperLib.holderOnWith_ball_of_lipschitzOnWith`, `PaperLib.holderOnWith_comp_of_lipschitzOnWith`: ball-restricted Lipschitz and Hölder bounds.
- `PaperLib.holderOnWith_bilin_sum`: `α`-Hölder bound for bilinear combinations of second-order and first-order Fréchet derivatives.
- `PaperLib.exists_c2_chart_of_defining`: constructs a local `C²` flattening diffeomorphism around a point from a `C²` defining function whose differential evaluates to `1` along a unit vector `u`.
- `PaperLib.holderOnWith_fderiv2_inverse_ball`: propagates `α`-Hölder second-derivative bounds to a local `C²` inverse diffeomorphism `Ψ` on any proper real normed space via the second-order inverse chain rule.

**Literature-linked results**

- *theorem, close match* — Establishes local ball Lipschitz-to-Hölder bounds, bilinear second-derivative Hölder composition estimates, local C2 flattening charts from defining functions along a unit vector, and C2,alpha inverse-diffeomorphism regularity on proper real normed spaces. (6 declarations; Gilbarg & Trudinger 2001; Prüss & Simonett 2016)

**Sources**: [Caffarelli & Salsa 2005](https://doi.org/10.1090/gsm/068), *A Geometric Approach to Free Boundary Problems*; [Delfour & Zolésio 2011](https://doi.org/10.1137/1.9780898719826), *Shapes and Geometries*; [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Prüss & Simonett 2016](https://doi.org/10.1007/978-3-319-27698-4), *Moving Interfaces and Quasilinear Parabolic Evolution Equations*


### Admissible `C^{2,α}` Normal-Graph Domains

`PaperLib.Analysis.FreeBoundary.NormalGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FreeBoundary/NormalGraph.lean) · 17 public theorems · 6 definitions · 1,108 lines

Constructs normal-graph perturbations `TauCeti.PDE.normalGraphDomain` over any smooth connected bounded domain `Ω₀ ⊆ ℝⁿ` (`n ≥ 2`) below the intrinsic `C¹` threshold `TauCeti.PDE.normalGraphThreshold`, builds the ambient homeomorphism `homeomorph_normalGraph` mapping `(Ω₀, frontier Ω₀)` onto `(normalGraphDomain, normalGraphSurface)`, proves openness, boundedness, nonemptiness, connectedness, frontier identification, `C^{2,α}` boundary regularity (`IsC2AlphaDomain`), and outward-normal transversality, and supplies positive and negative unit-ball witnesses.

**Main declarations**

- `TauCeti.PDE.normalGraphThreshold`, `TauCeti.PDE.normalGraphThreshold_pos`: positive `C¹` admissibility threshold `σ(Ω₀) > 0` for normal-graph perturbations.
- `TauCeti.PDE.normalGraphDomain`, `TauCeti.PDE.normalGraphDomain_def`, `TauCeti.PDE.normalGraphDomain_zero`, `TauCeti.PDE.mem_normalGraphDomain_tubularCollar_iff`: perturbed domain `Ω(ρ)` defined via smooth tubular collar coordinates.
- `TauCeti.PDE.homeomorph_normalGraph`: global ambient homeomorphism `ℝⁿ ≃ₜ ℝⁿ` sending `Ω₀` to `normalGraphDomain` and `frontier Ω₀` to `normalGraphSurface`.
- `TauCeti.PDE.isOpen_normalGraphDomain`, `TauCeti.PDE.isBounded_normalGraphDomain`, `TauCeti.PDE.nonempty_normalGraphDomain`, `TauCeti.PDE.isConnected_normalGraphDomain`, `TauCeti.PDE.frontier_normalGraphDomain`, `TauCeti.PDE.mem_closure_normalGraphDomain_tubularCollar_iff`: topological and boundary properties of admissible normal-graph domains.
- `TauCeti.PDE.isC2AlphaDomain_normalGraphDomain`: `C^{2,α}` boundary regularity of `normalGraphDomain` for `α ≤ 1`.
- `TauCeti.PDE.inner_c1OutwardNormal_normalGraphDomain_pos`: strict positivity of `⟪ν₀(z), n_ρ(z + ρ(z) ν₀(z))⟫` along `frontier Ω₀`.
- `TauCeti.PDE.normalGraphDomain_unitBall_zero`, `TauCeti.PDE.isC2AlphaDomain_normalGraphDomain_unitBall`, `TauCeti.PDE.frontier_normalGraphDomain_unitBall_neg_one_ne`: positive and negative unit-ball witnesses.

**Literature-linked results**

- *theorem, close match* — Constructs admissible C2,alpha normal-graph domain perturbations over smooth connected bounded domains, ambient homeomorphisms, frontier identifications, and outward-normal transversality bounds. (17 declarations; Prüss & Simonett 2016; Escher & Simonett 1997; Delfour & Zolésio 2011)

**Sources**: [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Caffarelli & Salsa 2005](https://doi.org/10.1090/gsm/068), *A Geometric Approach to Free Boundary Problems*; [Prüss & Simonett 2016](https://doi.org/10.1007/978-3-319-27698-4), *Moving Interfaces and Quasilinear Parabolic Evolution Equations*; [Escher & Simonett 1997](https://doi.org/10.57262/ade/1366741151), *Classical solutions for Hele-Shaw models with surface tension*; [Delfour & Zolésio 2011](https://doi.org/10.1137/1.9780898719826), *Shapes and Geometries*


### Interior Gradient Hölder Regularity for Poisson Equations on Euclidean Balls

`PaperLib.Analysis.FreeBoundary.PoissonGradientHolder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FreeBoundary/PoissonGradientHolder.lean) · 5 public theorems · 1 definitions · 835 lines

Establishes interior $C^{1,\alpha}$ gradient Hölder estimates and weak-to-classical gradient identifications for weak solutions $u \in W^{1,2}(B_\rho(x_0))$ of Poisson's equation $-\Delta u = f$ on Euclidean balls $B_\rho(x_0) \subseteq \mathbb{R}^d$ ($d \ge 1$) when the forcing term $f$ is bounded and $\alpha$-Hölder continuous ($0 < \alpha < 1$).

**Main declarations**

- All declarations live in the `PDE` namespace:
- `exists_holderOnWith_primitive_of_bounded_holderOnWith`: represents a bounded $\alpha$-Hölder function $f$ on $B_\rho(x_0)$ as $-\mathrm{div}\, G$ for the single-coordinate primitive field $G(y) = \bigl(\int_{(x_0)_0}^{y_0} f(\mathrm{update}\, y \, 0 \, t) \, dt\bigr) e_0$, with explicit sup bound $\rho M_0$, $\alpha$-Hölder bound $2(\rho^{1 - \alpha} M_0 + \rho K_\alpha)$, and weak divergence identity proved via Fubini coordinate splitting and one-dimensional integration by parts.
- `exists_holderOnWith_gradient_ball_of_poisson`: deduces the interior $C^{1,\alpha}$ gradient Hölder bound for the precise representative of $\nabla u$ on the concentric half-ball $B_{\rho/2}(x_0)$ by applying `TauCeti.PDE.exists_holderOnWith_preciseRepresentative_gradient` to $-G$.
- `exists_contDiffOn_one_of_holderOnWith_gradient`: proves that any $u \in W^{1,2}(\Omega)$ whose value and weak gradient agree almost everywhere on an open set $\Omega$ with continuous representatives $u^*$ and $g^*$ is Fréchet differentiable everywhere on $\Omega$ with $\nabla u^*(x) = g^*(x)$ for all $x \in \Omega$.
- `contDiffOn_one_of_continuousOn_gradient`: upgrades $u^*$ to $C^1(\Omega)$ under the same hypotheses.
- `exists_poisson_ball_quadratic_witness`: verifies joint satisfiability on the explicit non-constant radial torsion profile $w(y) = \frac{1}{2d}(\rho^2 - \|y - x_0\|^2)$ solving $-\Delta w = 1$ on $B_\rho(x_0)$.

**Literature-linked results**

- *theorem, close match* — Establishes interior C1,alpha gradient Hölder estimates and classical differentiability for weak W1,2 solutions of Poisson's equation with bounded Hölder forcing on Euclidean balls. (5 declarations; Gilbarg & Trudinger 2001; Giaquinta & Martinazzi 2012)

**Sources**: [Caffarelli & Salsa 2005](https://doi.org/10.1090/gsm/068), *A Geometric Approach to Free Boundary Problems*; [Petrosyan, Shahgholian & Uraltseva 2012](https://doi.org/10.1090/gsm/136), *Regularity of Free Boundaries in Obstacle-Type Problems*; [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Giaquinta & Martinazzi 2012](https://doi.org/10.1007/978-88-7642-443-4), *An Introduction to the Regularity Theory for Elliptic Systems, Harmonic Maps and Minimal Graphs*


### Quasi-normal vector fields, tubular strips, and space-time Banach norms

`PaperLib.Analysis.FreeBoundary.QuasiNormalFlow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FreeBoundary/QuasiNormalFlow.lean) · 56 public theorems · 11 definitions · 779 lines

Flags: 1 formalization caveat

This module develops reusable geometric and functional-analytic infrastructure for quasi-normal parameterizations of moving hypersurfaces and free-boundary flows:

- `FreeBoundary.IsQuasiNormalField`: a transverse unit vector field along `frontier ω` admitting a `C^{2,α}` extension on the ambient bounding ball of an enclosing domain `D` and vanishing on an open neighborhood of `frontier D`, together with compactness-based uniform positivity of the inner product with the outward unit normal.
- `FreeBoundary.quasiNormalMap`, `FreeBoundary.quasiNormalStrip`, `FreeBoundary.quasiNormalOpenStrip`, `FreeBoundary.quasiNormalGraphSurface`, `FreeBoundary.quasiNormalMovingBoundary`, and `FreeBoundary.normalVelocityOfGraph`: universe-polymorphic tubular maps, closed/open strips, graph hypersurfaces, space-time moving boundaries, and normal velocities along a quasi-normal vector field.
- `FreeBoundary.spaceTimeC0Norm`, `FreeBoundary.spaceTimePairNorm`, `FreeBoundary.MemSpaceTimeC0C1`, and `FreeBoundary.spaceTimeC0C1Norm`: universe-polymorphic supremum norms and `C⁰([a,b]; X) ∩ C¹([a,b]; Y)` regularity on arbitrary normed spaces.
- `FreeBoundary.exists_isQuasiNormalField_concentricBalls` and `FreeBoundary.not_isQuasiNormalField_zero`: a smooth radial witness on concentric balls and a non-degeneracy counterexample for the zero field.

**Public declarations** (extracted from source; the module docstring lists none)

`IsQuasiNormalField`, `isQuasiNormalField_def`, `isQuasiNormalField_iff`, `IsQuasiNormalField.exists_c2Alpha_ext`, `IsQuasiNormalField.vanishes_near_outer`, `IsQuasiNormalField.norm_eq_one`, `IsQuasiNormalField.inner_pos`, `IsQuasiNormalField.continuousOn_frontier`, `IsQuasiNormalField.continuousOn_frontier_of_subset`, `IsQuasiNormalField.exists_pos_lower_bound`, `quasiNormalMap`, `quasiNormalMap_def`, `quasiNormalMap_apply`, `quasiNormalMap_zero`, `quasiNormalStrip`, `quasiNormalStrip_def`, `mem_quasiNormalStrip_iff`, `subset_quasiNormalStrip_of_nonneg`, `quasiNormalOpenStrip`, `quasiNormalOpenStrip_def`, `mem_quasiNormalOpenStrip_iff`, `quasiNormalOpenStrip_subset_quasiNormalStrip`, `subset_quasiNormalOpenStrip_of_pos`, `quasiNormalGraphSurface`, `quasiNormalGraphSurface_def`, `mem_quasiNormalGraphSurface_iff`, `quasiNormalGraphSurface_zero`, `quasiNormalMovingBoundary`, `quasiNormalMovingBoundary_def`, `mem_quasiNormalMovingBoundary_iff`, `normalVelocityOfGraph`, `normalVelocityOfGraph_def`, `normalVelocityOfGraph_apply`, `normalVelocityOfGraph_zero`, `spaceTimeC0Norm`, `spaceTimeC0Norm_def`, `spaceTimeC0Norm_nonneg`, `norm_le_spaceTimeC0Norm`, `spaceTimeC0Norm_le`, `spaceTimeC0Norm_zero` …

**Literature-linked results**

- *theorem, close match* — Develops transverse C2,alpha quasi-normal vector fields, tubular strip neighborhoods, graph hypersurfaces, moving space-time boundaries, and normal velocity formulas. (29 declarations; Prüss & Simonett 2016; Escher & Simonett 1997; Delfour & Zolésio 2011)
- *theorem, close match* — Constructs space-time C0 and C0-cap-C1 Banach norms along continuous linear embeddings for evolving free-boundary parameterizations. (27 declarations; Prüss & Simonett 2016; Escher & Simonett 1997)

**Sources**: [Caffarelli & Salsa 2005](https://doi.org/10.1090/gsm/068), *A Geometric Approach to Free Boundary Problems*; [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Prüss & Simonett 2016](https://doi.org/10.1007/978-3-319-27698-4), *Moving Interfaces and Quasilinear Parabolic Evolution Equations*; [Escher & Simonett 1997](https://doi.org/10.57262/ade/1366741151), *Classical solutions for Hele-Shaw models with surface tension*; [Delfour & Zolésio 2011](https://doi.org/10.1137/1.9780898719826), *Shapes and Geometries*


### Perturbed Dirichlet Energies and Ball Rescaling in Sobolev Space

`PaperLib.Analysis.FreeBoundary.Rescaling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FreeBoundary/Rescaling.lean) · 18 public theorems · 6 definitions · 835 lines

Defines perturbed Dirichlet energies $$\mathcal{F}_\delta(v, \Omega) = \int_\Omega \left(\|\nabla v(x)\|^2 + \delta F(x, v(x))\right) dx$$ and their local minimizers in $W^{1,2}(\Omega)$, together with affine rescaling of functions in $W^{1,2}(B_1(0))$ across subballs $B_r(x_0) \subseteq B_1(0)$ on the canonical open unit ball `TauCeti.unitBallOpens (EuclideanSpace ℝ (Fin d))` and invariance of the perturbed Dirichlet minimizer property under rescaling.

**Main declarations**

- All declarations are in the `PDE` namespace:
- `perturbedDirichletEnergy`, `perturbedDirichletEnergy_def`, `perturbedDirichletEnergy_zero`, `perturbedDirichletEnergy_eq_norm_gradient_sq_add`, `integrableOn_comp_value_of_nonneg_of_le_mul_one_add_sq`: perturbed Dirichlet energy functional on `W1p volume Omega 2` and finiteness under quadratic growth $0 \le F(x, z) \le K(1 + z^2)$.
- `IsPerturbedDirichletMinimizer`, `isPerturbedDirichletMinimizer_def`, `isPerturbedDirichletMinimizer_iff`, `IsPerturbedDirichletMinimizer.le_of_sub_mem`, `IsPerturbedDirichletMinimizer.le_of_add_mem`: local minimizers in `W1p volume Omega 2`.
- `rescaledUnitBallW1p`, `rescaledUnitBallW1p_zero`, `value_rescaledUnitBallW1p_ae`, `gradient_rescaledUnitBallW1p_ae`, `tendsto_setAverage_closedBall_rescaledUnitBallW1p`, `preciseRepresentative_rescaledUnitBallW1p_of_tendsto`, `preciseRepresentative_rescaledUnitBallW1p_ae`, `setAverage_ball_add_smul`, `ae_restrict_ball_add_smul`, `isPerturbedDirichletMinimizer_rescaledUnitBallW1p`, `isPerturbedDirichletMinimizer_rescaledUnitBallW1p_of_bound`: affine change-of-variables and minimizer invariance on subballs `ball x₀ r ⊆ ball 0 1` of `TauCeti.unitBallOpens (EuclideanSpace ℝ (Fin d))`.

**Literature-linked results**

- *theorem, close match* — Defines perturbed Dirichlet energies and local W1,2 minimizers and proves invariance of minimality and precise representatives under affine ball rescalings. (18 declarations; Giaquinta & Martinazzi 2012; Caffarelli & Salsa 2005; Alt & Caffarelli 1981)

**Sources**: [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Petrosyan, Shahgholian & Uraltseva 2012](https://doi.org/10.1090/gsm/136), *Regularity of Free Boundaries in Obstacle-Type Problems*; [Giaquinta & Martinazzi 2012](https://doi.org/10.1007/978-88-7642-443-4), *An Introduction to the Regularity Theory for Elliptic Systems, Harmonic Maps and Minimal Graphs*; [Caffarelli & Salsa 2005](https://doi.org/10.1090/gsm/068), *A Geometric Approach to Free Boundary Problems*; [Alt & Caffarelli 1981](https://doi.org/10.1515/crll.1981.325.105), *Existence and regularity for a minimum problem with free boundary*


### Free-Boundary Decomposition, Asymptotic Cone, and Generalized Angle for Long-Range Segregation

`PaperLib.Analysis.FreeBoundary.SegregationFreeBoundary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FreeBoundary/SegregationFreeBoundary.lean) · 56 public theorems · 19 definitions · 1,195 lines

Flags: 1 formalization caveat

Canonical definitions and geometric theory for the free boundary of `K`-population long-range segregation configurations:

1. Positivity sets `S_i`, competing unions `C_i`, internal free boundaries `∂S_i ∩ Ω`, and distance-`R` partner sets `Γ_i(x₀)`.
2. Decomposition of the free boundary into regular points (`|Γ_i(x₀)| = 1`) and singular points (`|Γ_i(x₀)| ≥ 2`), further split into Type 1 (multi-component) and Type 2 (single-component) singular points, plus zero-density cusp points.
3. Closed semi-spheres `S⁺(x₀; y)`, the asymptotic convex cone `⋂_{y ∈ Γ_i(x₀)} {p | ⟪p - x₀, y - x₀⟫ ≤ 0}`, the higher-dimensional free-boundary angle `Θ(x₀)`, `|S⁺(x₀; y)|_{n-1} = (ω_{n-1}/2) R^{n-1}`, angle bounds `0 ≤ Θ(x₀) ≤ ω_{n-1}/2`, and equality `Θ(x₀) = ω_{n-1}/2` at regular free-boundary points.
4. The bundled geometric configuration predicate `HasLongRangeSegregationGeometry` with exterior tangent ball disjointness `B_R(y) ∩ S_i = ∅` and two-population exclusion of Type 1 points.
5. Differentiable boundary points via uniqueness of supporting hyperplanes, together with positive and negative witnesses in `ℝ^2`.

**Main declarations**

- `FreeBoundary.positivitySet`, `FreeBoundary.competingUnion`, `FreeBoundary.freeBoundary`, `FreeBoundary.partnerSet`: segregated phase sets and partner geometry.
- `FreeBoundary.IsRegularFreeBoundaryPoint`, `FreeBoundary.IsSingularFreeBoundaryPoint`, `FreeBoundary.regularFreeBoundary`, `FreeBoundary.singularFreeBoundary`, `FreeBoundary.IsType1SingularPoint`, `FreeBoundary.IsType2SingularPoint`, `FreeBoundary.type1SingularFreeBoundary`, `FreeBoundary.type2SingularFreeBoundary`, `FreeBoundary.IsCuspFreeBoundaryPoint`, `FreeBoundary.cuspFreeBoundary`: free-boundary strata.
- `FreeBoundary.closedSemiSphere`, `FreeBoundary.asymptoticConvexCone`, `FreeBoundary.freeBoundaryAngle`, `FreeBoundary.euclideanHausdorffMeasure_closedSemiSphere`, `FreeBoundary.freeBoundaryAngle_le_half_unitSphereArea`, `FreeBoundary.freeBoundaryAngle_eq_half_unitSphereArea_of_regular`: generalized free-boundary angle and sharp bounds.
- `FreeBoundary.HasLongRangeSegregationGeometry`, `FreeBoundary.HasLongRangeSegregationGeometry.ball_partner_disjoint_positivitySet`, `FreeBoundary.type1_empty_of_two_populations`: geometric configuration API.
- `FreeBoundary.IsDifferentiableBoundaryPoint`: supporting-hyperplane differentiability.
- Positive and negative witnesses for regular points (`Θ = π`), Type 1 singular points, differentiable disk boundary points, and non-differentiable square corners in `ℝ^2`.

**Literature-linked results**

- *theorem, exact match* — Defines closed semi-spheres, asymptotic convex cones, and higher-dimensional Hausdorff free-boundary angles at distance-R segregation points, proving hemisphere measure bounds, equality at regular points, and supporting-hyperplane differentiability. (16 declarations; Caffarelli, Patrizi & Quitalo 2017; Conti, Terracini & Verzini 2005)
- *theorem, exact match* — Decomposes long-range segregation free boundaries into regular, multi-component and single-component singular, and zero-density cusp strata, and proves two-population exclusion of multi-component singular points. (40 declarations; Caffarelli, Patrizi & Quitalo 2017; Conti, Terracini & Verzini 2005; Caffarelli & Lin 2008)

**Sources**: [Caffarelli & Salsa 2005](https://doi.org/10.1090/gsm/068), *A Geometric Approach to Free Boundary Problems*; [Federer 1996](https://doi.org/10.1007/978-3-642-62010-2), *Geometric Measure Theory*; [Caffarelli, Patrizi & Quitalo 2017](https://doi.org/10.4171/jems/747), *On a long range segregation model*; [Conti, Terracini & Verzini 2005](https://doi.org/10.1512/iumj.2005.54.2506), *A variational problem for the spatial segregation of reaction-diffusion systems*; [Conti, Terracini & Verzini 2005](https://doi.org/10.1016/j.aim.2004.08.006), *Asymptotic estimates for the spatial segregation of competitive systems*; [Caffarelli & Lin 2008](https://doi.org/10.1090/s0894-0347-08-00593-6), *Singularly perturbed elliptic systems and multi-valued harmonic functions with free boundaries*


### Smooth Bounded Domains, `C^{2,α}` Charts, and Smooth Outward Normal Extensions

`PaperLib.Analysis.FreeBoundary.SmoothDomain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FreeBoundary/SmoothDomain.lean) · 8 public theorems · 0 definitions · 377 lines

Bridges smooth bounded Euclidean domains (`TauCeti.PDE.IsSmoothBoundedDomain` and `TauCeti.PDE.IsSmoothConnectedDomain`) in `EuclideanSpace ℝ (Fin n)` (`n ≥ 2`) to `C^{2,α}` boundary-flattening domains (`TauCeti.PDE.IsC2AlphaDomain`) for every `α ≤ 1`, and identifies the canonical outward unit normal field `TauCeti.PDE.c1OutwardNormal` with `-gradient ψ` for any global smooth defining function `ψ`.

**Main declarations**

- `TauCeti.PDE.IsSmoothBoundedDomain.toIsC2AlphaDomain`: every nonempty smooth bounded domain in `ℝⁿ` (`n ≥ 2`) is a bounded `C^{2,α}` domain for all `α ≤ 1`.
- `TauCeti.PDE.IsSmoothConnectedDomain.toIsC2AlphaDomain`, `TauCeti.PDE.IsSmoothConnectedDomain.isC1Domain`: connected smooth bounded domains are `C^{2,α}` and `C¹` domains.
- `TauCeti.PDE.c1OutwardNormal_eq_neg_gradient_of_definingFunction`: on a smooth bounded nonempty domain `Ω ⊆ ℝⁿ`, the canonical outward unit normal agrees with `-gradient ψ` along `frontier Ω` for any smooth global defining function `ψ` whose gradient gives the inward unit normal.
- `TauCeti.PDE.exists_smoothOutwardNormalExtension`: existence of a global smooth defining function `ψ` and smooth ambient vector field `ν_ext = -gradient ψ` extending `c1OutwardNormal` from `frontier Ω` to `ℝⁿ`.
- `TauCeti.PDE.isSmoothConnectedDomain_unitBall`, `TauCeti.PDE.isC2AlphaDomain_unitBall_of_smooth`: positive witnesses on the open unit Euclidean ball.
- `TauCeti.PDE.not_isSmoothBoundedDomain_univ`: negative witness showing `Set.univ` is not a smooth bounded domain.

**Literature-linked results**

- *theorem, close match* — Upgrades smooth bounded Euclidean domains to C2,alpha boundary-flattening domains and constructs global smooth ambient extensions of the outward unit normal from defining functions. (8 declarations; Gilbarg & Trudinger 2001; Delfour & Zolésio 2011; Prüss & Simonett 2016)

**Sources**: [Caffarelli & Salsa 2005](https://doi.org/10.1090/gsm/068), *A Geometric Approach to Free Boundary Problems*; [Evans & Gariepy 2015](https://doi.org/10.1201/b18333), *Measure Theory and Fine Properties of Functions, Revised Edition*; [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Delfour & Zolésio 2011](https://doi.org/10.1137/1.9780898719826), *Shapes and Geometries*; [Prüss & Simonett 2016](https://doi.org/10.1007/978-3-319-27698-4), *Moving Interfaces and Quasilinear Parabolic Evolution Equations*


### Free-Boundary Strip Domains, Flattening Diffeomorphisms, and Transformed Stokes Operators

`PaperLib.Analysis.FreeBoundary.StripFlatteningCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FreeBoundary/StripFlatteningCalculus.lean) · 49 public theorems · 29 definitions · 800 lines

Flags: 4 formalization caveats

This module develops the general geometric and differential-operator calculus for free-boundary incompressible viscous fluid layers over an arbitrary cross-section `B` and over Euclidean coordinates `EuclideanSpace ℝ (Fin n)`:

1. **Strip-like graph domains and boundaries**: `stripDomain ζ` (`Ω_ζ = {0 < x_n < ζ(x')}`), `graphSurface ζ` (`Σ_ζ = {x_n = ζ(x')}`), `bottomSurface B` (`Σ_0 = {x_n = 0}`), and the canonical top-boundary projection `topSurfaceEquiv b : Σ_b ≃ B`.
2. **Vertical flattening maps `𝔉_η` and `𝔉_η⁻¹`**: `flatteningMap b η` and `invFlatteningMap b η` between the fixed equilibrium strip `Ω_b` and the perturbed strip `Ω_{b + η}` when `b > 0` and `b + η(x') > 0`, bundled as `flatteningEquiv`, preserving `Σ_0`, mapping `Σ_b` onto `Σ_{b + η}`, and mapping `Ω_b` onto `Ω_{b + η}`.
3. **Jacobian and inverse-transpose geometry matrix `𝒜 = (∇𝔉_η)⁻ᵀ`**: explicit `(d + 1) × (d + 1)` matrices `flatteningJacMatrix`, `flatteningGeomMatrix`, scalar Jacobian `flatteningJacDet` (`𝒥 = 1 + η / b`), and inverse Jacobian `flatteningInvJac` (`𝒦 = b / (b + η)`), with exact determinant identity `det (∇𝔉_η) = 1 + η / b` and exact matrix inversion `(∇𝔉_η)ᵀ * 𝒜 = 1` and `𝒜 * (∇𝔉_η)ᵀ = 1`.
4. **Transformed `𝒜`-differential operators and classical Newtonian stress**: `coordPartial`, `matGrad` (`∇_𝒜`), `matConvect` (`X · ∇_𝒜 u`), `matDiv` (`div_𝒜`), `matSymGrad` (`𝔻_𝒜`), `matStress` (`S_𝒜(p, u) = p I - 𝔻_𝒜 u`), `matTensorDiv` (`div_𝒜 M`), `matLaplacian` (`Δ_𝒜 u`), standard identity-matrix specializations (`euclidGrad`, `euclidDiv`, `symGrad`, `newtonianStress`, `tensorDiv`, `euclidVecLaplacian`), surface normals `nonUnitNormal` and `unitUpperNormal`, `meanCurvatureOp`, and the exact identity `div S(p, u) = ∇p - Δu - ∇(div u)` (reducing to `∇p - Δu` on divergence-free fields).

**Main declarations**

- `StripFlattening.stripDomain`, `StripFlattening.graphSurface`, `StripFlattening.bottomSurface`, `StripFlattening.topSurfaceEquiv`.
- `StripFlattening.flatteningMap`, `StripFlattening.invFlatteningMap`, `StripFlattening.flatteningEquiv`, `StripFlattening.image_stripDomain_flatteningMap`, `StripFlattening.image_graphSurface_flatteningMap`, `StripFlattening.flatteningMap_bottomSurface`.
- `StripFlattening.flatteningJacDet`, `StripFlattening.flatteningInvJac`, `StripFlattening.flatteningJacMatrix`, `StripFlattening.flatteningGeomMatrix`, `StripFlattening.det_flatteningJacMatrix`, `StripFlattening.transpose_flatteningJacMatrix_mul_geomMatrix`, `StripFlattening.geomMatrix_mul_transpose_flatteningJacMatrix`.
- `StripFlattening.coordPartial`, `StripFlattening.matGrad`, `StripFlattening.matConvect`, `StripFlattening.matDiv`, `StripFlattening.matSymGrad`, `StripFlattening.matStress`, `StripFlattening.matTensorDiv`, `StripFlattening.matLaplacian`, `StripFlattening.isSymm_matSymGrad`, `StripFlattening.isSymm_matStress`.
- `StripFlattening.euclidGrad`, `StripFlattening.euclidDiv`, `StripFlattening.symGrad`, `StripFlattening.newtonianStress`, `StripFlattening.tensorDiv`, `StripFlattening.euclidVecLaplacian`, `StripFlattening.nonUnitNormal`, `StripFlattening.unitUpperNormal`, `StripFlattening.meanCurvatureOp`, `StripFlattening.outerProdMatrix`, `StripFlattening.tensorDiv_newtonianStress`, `StripFlattening.tensorDiv_newtonianStress_of_div_eq_zero`.

**Literature-linked results**

- *theorem, exact match* — Constructs strip-like fluid domains, vertical flattening bijections onto an equilibrium slab, and exact Jacobian and inverse-transpose geometry matrices. (20 declarations; Guo & Tice 2013; Beale 1981)
- *theorem, exact match* — Develops transformed gradient, convection, divergence, symmetric-gradient, Newtonian stress, Laplacian, unit upper normal, and mean-curvature operators in flattened strip coordinates. (29 declarations; Guo & Tice 2013; Beale 1981)

**Sources**: [Prüss & Simonett 2016](https://doi.org/10.1007/978-3-319-27698-4), *Moving Interfaces and Quasilinear Parabolic Evolution Equations*; [Delfour & Zolésio 2011](https://doi.org/10.1137/1.9780898719826), *Shapes and Geometries*; [Guo & Tice 2013](https://doi.org/10.2140/apde.2013.6.1429), *Decay of viscous surface waves without surface tension in horizontally infinite domains*; [Beale 1981](https://doi.org/10.1002/cpa.3160340305), *The initial value problem for the Navier-Stokes equations with a free surface*


### Normalized Elastic Torsion Problem and Boundary Hopf Nondegeneracy

`PaperLib.Analysis.FreeBoundary.Torsion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FreeBoundary/Torsion.lean) · 18 public theorems · 4 definitions · 919 lines

Flags: 1 formalization caveat

Solves the normalized unit-mass elastic torsion Poisson problem `-Δ u = λ` in `Ω`, `u = 0` on `frontier Ω`, `∫ x in Ω, u x = 1` on any bounded `C^{2,α}` domain `Ω ⊆ ℝⁿ` (`n ≥ 1`, `0 < α < 1`), establishes interior strict positivity, constructs the unique continuous gradient extension `∇ u : closure Ω → ℝⁿ`, proves the uniform interior sphere condition for bounded `C^{2,α}` domains, and deduces strict boundary Hopf normal-derivative nondegeneracy.

**Main declarations**

- `TauCeti.PDE.IsNormalizedTorsionPair`, `TauCeti.PDE.isNormalizedTorsionPair_def`, `TauCeti.PDE.isNormalizedTorsionPair_iff`, `TauCeti.PDE.existsUnique_isNormalizedTorsionPair`: normalized torsion pair predicate and global `C^{2,α}` existence and uniqueness.
- `TauCeti.PDE.normalizedTorsionSol`, `TauCeti.PDE.normalizedTorsionLambda`, `TauCeti.PDE.normalizedTorsionPair_spec`, `TauCeti.PDE.normalizedTorsionLambda_pos`, `TauCeti.PDE.normalizedTorsionSol_pos_of_mem`, `TauCeti.PDE.normalizedTorsionSol_nonneg_of_mem_closure`, `TauCeti.PDE.normalizedTorsionSol_eq_of_isNormalizedTorsionPair`, `TauCeti.PDE.normalizedTorsionLambda_eq_of_isNormalizedTorsionPair`: canonical normalized torsion solution, multiplier positivity, interior strict positivity, and uniqueness.
- `TauCeti.PDE.normalizedTorsionGrad`, `TauCeti.PDE.normalizedTorsionGrad_def`, `TauCeti.PDE.normalizedTorsionGrad_of_notMem_closure`, `TauCeti.PDE.continuousOn_normalizedTorsionGrad`, `TauCeti.PDE.normalizedTorsionGrad_eq_gradient_of_mem`, `TauCeti.PDE.normalizedTorsionGrad_eq_of_isNormalizedTorsionPair`: unique continuous extension of `gradient u` to `closure Ω`.
- `TauCeti.PDE.exists_uniform_interior_sphere_of_isC2AlphaDomain`, `TauCeti.PDE.inner_normalizedTorsionGrad_c1OutwardNormal_neg`, `TauCeti.PDE.norm_normalizedTorsionGrad_pos`: uniform interior sphere property and strict Hopf boundary gradient nondegeneracy.
- `TauCeti.PDE.isNormalizedTorsionPair_unitBall`: explicit quadratic positive witness on the open unit Euclidean ball `ball 0 1`.

**Literature-linked results**

- *theorem, close match* — Establishes existence, uniqueness, interior positivity, uniform interior-sphere conditions, and Hopf outward-normal gradient strict negativity for the unit-integral normalized elastic torsion problem on bounded C2,alpha domains. (18 declarations; Gilbarg & Trudinger 2001; Escher & Guidotti 2015; van den Berg 2012; van den Berg 2009)

**Sources**: [Caffarelli & Salsa 2005](https://doi.org/10.1090/gsm/068), *A Geometric Approach to Free Boundary Problems*; [Delfour & Zolésio 2011](https://doi.org/10.1137/1.9780898719826), *Shapes and Geometries*; [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Escher & Guidotti 2015](https://doi.org/10.1007/s00526-015-0820-7), *Local well-posedness for a quasi-stationary droplet model*; [van den Berg 2012](https://doi.org/10.1007/s11118-011-9246-9), *Estimates for the Torsion Function and Sobolev Constants*; [van den Berg 2009](https://doi.org/10.1112/blms/bdp075), *Hardy inequality and Lp estimates for the torsion function*


### Eikonal Tubular Collar Geometry and Coarea Integral Bounds on Smooth Domains

`PaperLib.Analysis.FreeBoundary.TubularCollarCoarea` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FreeBoundary/TubularCollarCoarea.lean) · 7 public theorems · 2 definitions · 777 lines

This module develops eikonal tubular-collar geometry and singular-profile coarea integral bounds for smooth connected bounded Euclidean domains `Ω ⊆ ℝⁿ` (`n ≥ 2`), proved entirely under standard Lean axioms:

1. **Eikonal identity for the tubular signed distance (`FreeBoundary.gradient_tubularSignedDist`, `FreeBoundary.norm_gradient_tubularSignedDist`)**: inside the smooth tubular collar around `frontier Ω`, the gradient of the signed distance function `TauCeti.PDE.tubularSignedDist` equals the outward unit normal evaluated at the nearest-point boundary projection, and hence has unit Euclidean norm everywhere on the collar.
2. **Eikonal collar structure (`FreeBoundary.isEikonalCollar_tubularSignedDist`)**: for any `0 < δ < tubularCollarRadius`, the sub-collar `{x ∈ tubularCollar | |s x| < δ}` equipped with the tubular signed distance `s` satisfies `TauCeti.Distribution.IsEikonalCollar`, enabling direct signed coarea disintegration over level hypersurfaces.
3. **Uniform fiber Hausdorff measure bound (`FreeBoundary.exists_fiber_hausdorffMeasure_bound`)**: using the global Lipschitz regularity of the outward unit normal on `frontier Ω` together with finiteness of the boundary surface measure, every level hypersurface `{s = t}` (`|t| < δ`) has uniformly bounded `(n - 1)`-dimensional normalized Euclidean Hausdorff measure `μHE[n - 1]`.
4. **Global smooth tubular collar distance and singular-power coarea estimate (`FreeBoundary.exists_global_smooth_tubular_collar`)**: clamping `-s` smoothly outside a sub-collar produces a global `C^∞` function `d : ℝⁿ → ℝ` that is strictly positive on `Ω`, vanishes on `frontier Ω` with outward normal derivative `-1`, has bounded gradient and Laplacian on `closure Ω`, and satisfies the coarea-dominated singular-power estimate `∫_{Ω ∩ {d < w - ε}} (d + ε)^(-α) ≤ J_bar * ∫_0^{w - ε} (s + ε)^(-α) ds`.
5. **Non-vacuity and sharpness witnesses**: concrete application to the planar unit disk (`FreeBoundary.exists_global_smooth_tubular_collar_ball_witness`) and refutation on the empty domain (`FreeBoundary.not_isSmoothConnectedDomain_empty_collar_witness`).

**Main declarations**

- `FreeBoundary.gradient_tubularSignedDist`, `FreeBoundary.norm_gradient_tubularSignedDist`
- `FreeBoundary.isEikonalCollar_tubularSignedDist`
- `FreeBoundary.exists_fiber_hausdorffMeasure_bound`
- `FreeBoundary.exists_global_smooth_tubular_collar`
- `FreeBoundary.exists_global_smooth_tubular_collar_ball_witness`, `FreeBoundary.not_isSmoothConnectedDomain_empty_collar_witness`

**Literature-linked results**

- *theorem, close match* — Establishes the unit-gradient eikonal identity on smooth tubular collars together with uniform Hausdorff level-set surface-area bounds via the coarea formula. (7 declarations; Evans & Gariepy 2015; Federer 1996; Delfour & Zolésio 2011)

**Sources**: [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Prüss & Simonett 2016](https://doi.org/10.1007/978-3-319-27698-4), *Moving Interfaces and Quasilinear Parabolic Evolution Equations*; [Evans & Gariepy 2015](https://doi.org/10.1201/b18333), *Measure Theory and Fine Properties of Functions, Revised Edition*; [Federer 1996](https://doi.org/10.1007/978-3-642-62010-2), *Geometric Measure Theory*; [Delfour & Zolésio 2011](https://doi.org/10.1137/1.9780898719826), *Shapes and Geometries*


