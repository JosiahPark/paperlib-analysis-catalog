# Variational — SpatialOrbitalPadding – YosidaDomination

Area `PaperLib.Analysis.Variational` of DeepMind's PaperLib: 111 modules, 3,197 public theorems, 509 definitions. This file is part 2 of 2 (23 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `SpatialOrbitalPadding` | 1 | Spatial-Infinity Padding of Smooth Orthonormal Spin-Orbitals |
| `SphereMinimax` | 46 | Hilbert Sphere Minimax Theory, Lagrange Multipliers, and Augmented Palais--Smale Sequences |
| `SpinProductIntegrals` | 8 | Many-Body Product-Measure Integral Identities |
| `SubdifferentialGraph` | 24 | Closed Subdifferential Graphs, Distance-Squared Projections, and Positive-Recession Infima |
| `SzulkinDeformation` | 1 | Clarke–Lebourg Descent Deformation for Szulkin Functionals |
| `SzulkinFunctional` | 37 | Szulkin Variational Functionals, Critical Points, and Weak Palais–Smale |
| `SzulkinMinMax` | 3 | Szulkin–Ghoussoub–Preiss Homotopy-Stable Min-Max Principle |
| `SzulkinSaddlePoint` | 23 | Szulkin's Minimum Principle and Saddle Point Theorem |
| `SzulkinWitnesses` | 2 | Counterexamples and Non-Vacuity Witnesses for Nonsmooth Min-Max Theory |
| `TaylorModel` | 52 | Growth Functions, Taylor-Like Model Functions, and Metric Stationarity |
| `ThomasFermiScaling` | 6 | Thomas–Fermi Scaling, Near-Minimizers, and Mass-Deficit Stability |
| `ThomasFermiStability` | 2 | Quantitative Thomas–Fermi Stability and Siedentop's Müller–Hartree–Fock Asymptotics |
| `TikhonovViscosity` | 57 | Tikhonov Regularization, Viscosity Selection, and Viscosity-Curve Calculus |
| `VariationalBracketing` | 65 | Variational Spectral Theory and Dirichlet--Neumann Bracketing |
| `VariationalGMT/RectifiabilityCoarea` | 37 | Rectifiable Sets, Approximate Tangent Planes, Area and Coarea Formulas, and Covering Theorems |
| `VariationalGMT/WassersteinGradientFlows` | 17 | Wasserstein Optimal Transport, Benamou–Brenier Dynamics, JKO Schemes, and EVI Gradient Flows |
| `VariationalValueFunction` | 45 | Variational Value Functions, Nonautonomous Tonelli Theory, and Hamilton–Jacobi Viscosity |
| `VaryingFormSemigroup` | 20 | Equivalence of Mosco, Strong Resolvent, and Strong Semigroup Convergence |
| `VaryingHilbert` | 29 | Kuwae–Shioya Convergence of Varying Real Hilbert Spaces |
| `VaryingMosco` | 13 | Mosco Convergence of Quadratic Forms on Varying Real Hilbert Spaces |
| `WeakStarCompactness` | 10 | Weak-$^*$ Compactness on Finite-Measure Bochner Spaces and Hilbert Subsequences |
| `WeierstrassCounterexample` | 44 | Weierstrass's Counterexample to the Naive Dirichlet Principle |
| `YosidaDomination` | 53 | Yosida Approximation, Scalar Domination Transfer, and Interior Coercivity |

### Spatial-Infinity Padding of Smooth Orthonormal Spin-Orbitals

`PaperLib.Analysis.Variational.SpatialOrbitalPadding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Variational/SpatialOrbitalPadding.lean) · 1 public theorems · 5 definitions · 808 lines

This module provides Step 4 of Lieb's variational principle (`PaperLib.LiebThirring.exists_padded_smooth_orthonormal_hartreeFockEnergy`): any family of $k \le Z$ smooth, compactly supported, orthonormal spin-orbitals in $L^2(\mathbb{R}^3 \times \mathrm{Fin}\,q; \mathbb{C})$ (with $q \ge 1$) can be extended to $Z$ such orbitals with arbitrarily small increase in neutral atomic Hartree–Fock energy, by adding $Z - k$ dilated and widely separated $L^2$-normalized real bump orbitals at spatial infinity.

**Main declarations**

- `PaperLib.LiebThirring.exists_padded_smooth_orthonormal_hartreeFockEnergy`

**Literature-linked results**

- *theorem, close match* — Appending Z - k dilated, widely separated smooth bump orbitals at infinity preserves orthonormality and raises the Hartree-Fock energy by at most epsilon. (1 declaration; Lieb 1981; Lieb & Seiringer 2009)

**Sources**: [Lieb & Seiringer 2009](https://doi.org/10.1017/cbo9780511819681), *The Stability of Matter in Quantum Mechanics*; [Lieb & Loss 2001](https://doi.org/10.1090/gsm/014), *Analysis*; [Lieb 1981](https://doi.org/10.1103/physrevlett.46.457), *Variational Principle for Many-Fermion Systems*


### Hilbert Sphere Minimax Theory, Lagrange Multipliers, and Augmented Palais--Smale Sequences

`PaperLib.Analysis.Variational.SphereMinimax` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Variational/SphereMinimax.lean) · 46 public theorems · 12 definitions · 1,498 lines

This module develops constrained first-order differential calculus and scaling-augmented Ekeland mountain-pass minimax theory on Hilbert spheres defined by `T : X →L[ℝ] H`:

1. **Hilbert constraint Lagrange multiplier and tangent derivative norm (`Variational.lagrangeMultiplier`, `Variational.norm_sub_lagrangeMultiplier_smul_eq`, `Variational.exists_norm_fderiv_sub_smul_eq_ker`, `Variational.exists_norm_fderiv_sub_smul_eq_ker_comp`)**: Willem's Proposition 5.12 identifying the tangent restriction norm `‖dJ.comp (LinearMap.ker (dΨ : X →ₗ[ℝ] ℝ)).subtypeL‖` with the minimal dual residual `‖dJ - lagrangeMultiplier dJ dΨ • dΨ‖`, together with its smooth functional and bounded-linear-sphere specializations `Ψ(u) = (1 / 2) * ‖T u‖ ^ 2`.
2. **Hilbert $T$-spheres, constrained paths, and minimax levels (`Variational.linearSphere`, `Variational.spherePaths`, `Variational.augSpherePaths`, `Variational.spherePathsTo`, `Variational.augSpherePathsTo`, `Variational.sphereMountainPassLevel`, `Variational.augSphereMountainPassLevel`, `Variational.isClosed_augSpherePaths`)**: constrained path spaces on `linearSphere T a` and `linearSphere T a × ℝ`, path lifting `Variational.liftSpherePath`, closedness in `C(Set.Icc (0 : ℝ) 1, X × ℝ)`, and minimax level bounds.
3. **Quantitative augmented Ekeland deformation and Palais--Smale sequences (`Variational.exists_approx_critical_augSphere_at`, `Variational.exists_approx_critical_augSphere`, `Variational.exists_approx_critical_augSphere_of_spherePath`, `Variational.exists_ps_seq_augSphere_of_seq`, `Variational.exists_ps_seq_augSphere`, `Variational.exists_ps_seq_augSphereTo`, `Variational.exists_ps_seq_augSphere_of_paths`)**: Jeanjean--Chen--Tang augmented minimax deformation via `TauCeti.ekeland_on_isClosed`, tangent projection `z ↦ z - (⟪T v, T z⟫_ℝ / a ^ 2) • v`, radial sphere retraction, and fixed- and variable-endpoint Palais--Smale sequence extraction with `s n → 0`.
4. **Finite-dimensional Euclidean sphere non-vacuity witnesses (`Variational.unitCircleWitness_lagrangeMultiplier`, `Variational.unitCircleWitness_augSpherePaths_nonempty`, `Variational.unitCircleWitness_ps_seq`)**: concrete verification of Willem's multiplier identity, path nonemptiness, and augmented mountain-pass Palais--Smale extraction on `S¹ ⊂ ℝ²`.

**Main declarations**

- `Variational.lagrangeMultiplier`, `Variational.norm_ker_subtypeL_le_norm_sub_smul`, `Variational.norm_sub_lagrangeMultiplier_smul_eq`, `Variational.norm_sub_lagrangeMultiplier_smul_le`, `Variational.exists_norm_fderiv_sub_smul_eq_ker`, `Variational.hasFDerivAt_half_norm_sq_comp`, `Variational.fderiv_half_norm_sq_comp_ne_zero`, `Variational.ker_fderiv_half_norm_sq_comp`, `Variational.exists_norm_fderiv_sub_smul_eq_ker_comp`.
- `Variational.linearSphere`, `Variational.spherePaths`, `Variational.augSpherePaths`, `Variational.spherePathsTo`, `Variational.augSpherePathsTo`, `Variational.liftSpherePath`, `Variational.isClosed_augSpherePaths`, `Variational.sphereMountainPassLevel`, `Variational.augSphereMountainPassLevel`, `Variational.sphereMountainPassLevelTo`, `Variational.augSphereMountainPassLevelTo`.
- `Variational.exists_approx_critical_augSphere_at`, `Variational.exists_approx_critical_augSphere`, `Variational.exists_approx_critical_augSphere_of_spherePath`, `Variational.exists_ps_seq_augSphere_of_seq`, `Variational.exists_ps_seq_augSphere`, `Variational.exists_ps_seq_augSphereTo`, `Variational.exists_ps_seq_augSphere_of_paths`.
- `Variational.unitCircleWitness_lagrangeMultiplier`, `Variational.unitCircleWitness_augSpherePaths_nonempty`, `Variational.unitCircleWitness_ps_seq`.

**Literature-linked results**

- *theorem, close match* — Willem's tangent restriction norm identity, scaling-augmented Ekeland mountain-pass minimax on Hilbert spheres, and unit-circle witnesses. (30 declarations; Jeanjean 1999; Ekeland 1974; Ambrosetti & Rabinowitz 1973)

**Sources**: [Mawhin & Willem 1989](https://doi.org/10.1007/978-1-4757-2061-7), *Critical Point Theory and Hamiltonian Systems*; [Ghoussoub 1993](https://doi.org/10.1017/cbo9780511551703), *Duality and Perturbation Methods in Critical Point Theory*; [Jeanjean 1999](https://doi.org/10.1017/s0308210500013147), *On the existence of bounded Palais-Smale sequences and application to a Landesman-Lazer-type problem set on R^N*; [Ekeland 1974](https://doi.org/10.1016/0022-247x(74)90025-0), *On the variational principle*; [Ambrosetti & Rabinowitz 1973](https://doi.org/10.1016/0022-1236(73)90051-7), *Dual variational methods in critical point theory and applications*


### Many-Body Product-Measure Integral Identities

`PaperLib.Analysis.Variational.SpinProductIntegrals` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Variational/SpinProductIntegrals.lean) · 8 public theorems · 4 definitions · 378 lines

This module provides Fubini and product-measure factorization identities on the $N$-electron spatial configuration space `CoulombEigenfunction.Config N` and the $N$-electron spin-position configuration space `ManyBodySpinConfig N q`.

**Main results**

- `PaperLib.LiebThirring.aestronglyMeasurable_spinMeasure`
- `PaperLib.LiebThirring.integrable_spinMeasure_of_forall`
- `PaperLib.LiebThirring.integrable_config_prod`
- `PaperLib.LiebThirring.integral_config_prod`
- `PaperLib.LiebThirring.integral_manyBody_prod`
- `PaperLib.LiebThirring.integral_config_twoBody_prod`
- `PaperLib.LiebThirring.integral_manyBody_twoBody_prod`

**Literature-linked results**

- *theorem, close match* — One-body and two-body Fubini factorization lemmas on (R^3)^N x (Fin N -> Fin q) supporting Slater determinant normalization and Slater-Condon rules. (8 declarations; Lieb & Loss 2001)

**Sources**: [Lieb & Seiringer 2009](https://doi.org/10.1017/cbo9780511819681), *The Stability of Matter in Quantum Mechanics*; [Lieb & Loss 2001](https://doi.org/10.1090/gsm/014), *Analysis*


### Closed Subdifferential Graphs, Distance-Squared Projections, and Positive-Recession Infima

`PaperLib.Analysis.Variational.SubdifferentialGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Variational/SubdifferentialGraph.lean) · 24 public theorems · 0 definitions · 938 lines

This module develops three reusable convex-variational primitives built on `TauCeti` and `Metric.nearestPointProj`:

1. **Closedness of subdifferential graphs**: for any proper, lower semicontinuous functional `φ : E → EReal` (without convexity or interior continuity) paired with `F` by a jointly continuous map `B`, `{p : E × F | p.2 ∈ subdifferential B φ p.1}` is closed in `E × F`, yielding filter-limit membership `mem_subdifferential_of_tendsto` and its Hilbert specialization `mem_subdifferential_innerₗ_of_tendsto`.
2. **Indicator proximal and distance-squared projection calculus**: identification of `proximalMap (erealIndicator S) τ` with `Metric.nearestPointProj S` for nonempty closed convex subsets `S` of a Hilbert space `H`, firm nonexpansiveness and `1`-Lipschitzness of `nearestPointProj S`, explicit formula `(2 * τ)⁻¹ * infDist z S ^ 2` for `moreauEnvelope (erealIndicator S) τ`, global convexity and Fréchet gradient `μ • (z - nearestPointProj S z)` of `(μ / 2) * infDist z S ^ 2`, and the penalized optimality equivalence `proximalMap φ μ⁻¹ (nearestPointProj S y) = y ↔ μ • (nearestPointProj S y - y) ∈ ∂φ(y) ↔ IsMinOn (φ + (μ / 2) * dist_S^2) univ y`.
3. **Recession additivity, positive-recession coercivity, and parametric infimal projections**: lower semicontinuity of guarded `EReal` sums, additivity `(f₁ + f₂)∞ = (f₁)∞ + (f₂)∞` at a common effective-domain point, compactness of sublevels, norm coercivity, and global minimizer existence under `∀ d ≠ 0, 0 < recessionFun ψ d` in finite dimensions, and convexity, slice attainment, properness, and lower semicontinuity of `u ↦ ⨅ x, Φ (u, x)` under `∀ d ≠ 0, 0 < recessionFun Φ (0, d)`.
4. **Boundary and sharpness witnesses**: subdifferential limit witness on `|·|`, non-compactness and non-attainment of `x ↦ exp (-x)`, and failure of lower semicontinuity of infimal projection for `{(u, x) | u > 0 ∧ 1 ≤ u * x}`.

**Main declarations**

- `VariationalAnalysis.isClosed_realEpigraph`, `VariationalAnalysis.isClosed_graph_subdifferential`, `VariationalAnalysis.mem_subdifferential_of_tendsto`, `VariationalAnalysis.isClosed_graph_subdifferential_innerₗ`, `VariationalAnalysis.mem_subdifferential_innerₗ_of_tendsto`.
- `VariationalAnalysis.proximalMap_erealIndicator`, `VariationalAnalysis.moreauEnvelope_erealIndicator`, `Metric.norm_nearestPointProj_sub_sq_le_inner`, `Metric.lipschitzWith_nearestPointProj`, `VariationalAnalysis.hasGradientAt_half_infDist_sq`, `VariationalAnalysis.convexOn_half_infDist_sq`, `VariationalAnalysis.hasGradientAt_half_mul_infDist_sq`, `VariationalAnalysis.convexOn_half_mul_infDist_sq`, `VariationalAnalysis.proximalMap_nearestPointProj_eq_self_iff_mem_subdifferential`, `VariationalAnalysis.proximalMap_nearestPointProj_eq_self_iff_isMinOn`.
- `VariationalAnalysis.lowerSemicontinuous_add_ereal`, `VariationalAnalysis.recessionFun_add_eq`, `VariationalAnalysis.isCompact_sublevel_of_recessionFun_pos`, `VariationalAnalysis.exists_isMinOn_of_recessionFun_pos`, `VariationalAnalysis.convex_epigraph_iInf`, `VariationalAnalysis.exists_isMinOn_and_lowerSemicontinuous_iInf_of_recessionFun_pos`.
- `VariationalAnalysis.exists_subdifferential_boundary_limit_abs`, `VariationalAnalysis.exists_noncompact_sublevel_without_pos_recession`, `VariationalAnalysis.exists_not_lowerSemicontinuous_iInf_without_pos_recession`.

**Literature-linked results**

- *theorem, close match* — Weak-norm closedness of subdifferential graphs, convexity of parametric infimal projections, distance-squared minimization, and positive-recession existence. (24 declarations; Moreau 1965; Rockafellar & Wets 1998)

**Sources**: [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Moreau 1965](https://doi.org/10.24033/bsmf.1625), *Proximité et dualité dans un espace hilbertien*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*


### Clarke–Lebourg Descent Deformation for Szulkin Functionals

`PaperLib.Analysis.Variational.SzulkinDeformation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Variational/SzulkinDeformation.lean) · 1 public theorems · 0 definitions · 510 lines

Compact-set Clarke–Lebourg descent deformation lemma (`TauCeti.exists_clarke_descent_deformation`) for `TauCeti.SzulkinFunctional`, constructing a continuous bounded vector field vanishing on a closed sublevel set and boundary set while decreasing `F.action` along line segments in `F.domPhi`.

**Main declarations**

- `TauCeti.exists_clarke_descent_deformation`.

**Literature-linked results**

- *theorem, close match* — Compact-set Clarke-Lebourg descent deformation lemma for singular Szulkin decompositions I = psi + Phi. (1 declaration; Szulkin 1986; Clarke 1975)

**Sources**: [Clarke 1990](https://doi.org/10.1137/1.9781611971309), *Optimization and Nonsmooth Analysis*; [Ghoussoub 1993](https://doi.org/10.1017/cbo9780511551703), *Duality and Perturbation Methods in Critical Point Theory*; [Szulkin 1986](https://doi.org/10.1016/s0294-1449(16)30389-4), *Minimax principles for lower semicontinuous functions and applications to nonlinear boundary value problems*; [Clarke 1975](https://doi.org/10.1090/s0002-9947-1975-0367131-6), *Generalized gradients and applications*


### Szulkin Variational Functionals, Critical Points, and Weak Palais–Smale

`PaperLib.Analysis.Variational.SzulkinFunctional` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Variational/SzulkinFunctional.lean) · 37 public theorems · 8 definitions · 543 lines

Abstract nonsmooth critical-point setup for singular Szulkin decompositions `I = ψ + Φ : X → (-∞, +∞]` on real normed spaces:

1. **Szulkin decomposition (`TauCeti.SzulkinFunctional`)**: bundles `psi : X → EReal` (proper on `domPsi ∩ domPhi`, never `⊥`, convex epigraph, lower semicontinuous on `X`, continuous on nonempty compact sets where `psi` is bounded above) and `phiFun : X → ℝ` locally Lipschitz on an open set `domPhi`, with boundary blow-up `I(xₙ) → ⊤` as `infEDist (xₙ) (frontier domPhi) → 0`. Proves `lowerSemicontinuous_action`, `isClosed_sublevel_action`, `Metric.infDist` equivalence, and uniform open-domain safety margins on sublevel sets.
2. **Nonsmooth critical points and weak Palais–Smale (`TauCeti.IsSzulkinCriticalPoint`, `TauCeti.IsSzulkinPSSeq`, `TauCeti.IsWeakPalaisSmaleAt`)**: variational inequality formulation with `clarkeDirDeriv` and continuous linear embeddings `ι : X →L[ℝ] Y`.

**Main declarations**

- `TauCeti.SzulkinFunctional`, `TauCeti.SzulkinFunctional.domPsi`, `TauCeti.SzulkinFunctional.domAction`, `TauCeti.SzulkinFunctional.phi`, `TauCeti.SzulkinFunctional.action`, `TauCeti.SzulkinFunctional.lowerSemicontinuous_action`, `TauCeti.SzulkinFunctional.isClosed_sublevel_action`, `TauCeti.SzulkinFunctional.tendsto_action_atTop_of_tendsto_infDist`.
- `TauCeti.IsSzulkinCriticalPoint`, `TauCeti.IsSzulkinPSSeq`, `TauCeti.IsWeakPalaisSmaleAt`.

**Literature-linked results**

- *theorem, exact match* — Extended-real domain calculus, directional derivative slope identities, and basic critical point properties of Szulkin functionals. (22 declarations; Szulkin 1986; Clarke 1975)

**Sources**: [Clarke 1990](https://doi.org/10.1137/1.9781611971309), *Optimization and Nonsmooth Analysis*; [Chang 1993](https://doi.org/10.1007/978-1-4612-0385-8), *Infinite Dimensional Morse Theory and Multiple Solution Problems*; [Szulkin 1986](https://doi.org/10.1016/s0294-1449(16)30389-4), *Minimax principles for lower semicontinuous functions and applications to nonlinear boundary value problems*; [Clarke 1975](https://doi.org/10.1090/s0002-9947-1975-0367131-6), *Generalized gradients and applications*


### Szulkin–Ghoussoub–Preiss Homotopy-Stable Min-Max Principle

`PaperLib.Analysis.Variational.SzulkinMinMax` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Variational/SzulkinMinMax.lean) · 3 public theorems · 0 definitions · 835 lines

standard Lean axioms Ghoussoub–Preiss / Szulkin homotopy-stable min-max Palais–Smale principle (`thm:vecchio`) for `TauCeti.SzulkinFunctional`:

- `TauCeti.exists_szulkin_approx_critical_of_homotopyStable`: single-step `ekeland_on_isClosed` localization on bounded continuous homotopies `unitInterval × X →ᵇ X` using `TauCeti.exists_clarke_descent_deformation`.
- `TauCeti.exists_szulkinPSSeq_of_homotopyStable`, `TauCeti.exists_szulkinPSSeq_of_homotopyStable_empty`: proves `thm:vecchio` in full localization and in the unlocalized `B = ∅`, `E = Set.univ` case.

**Main declarations**

- `TauCeti.exists_szulkin_approx_critical_of_homotopyStable`, `TauCeti.exists_szulkinPSSeq_of_homotopyStable`, `TauCeti.exists_szulkinPSSeq_of_homotopyStable_empty`.

**Literature-linked results**

- *theorem, exact match* — Homotopy-stable localized and unlocalized Szulkin-Ghoussoub-Preiss min-max Palais-Smale principles. (3 declarations; Ghoussoub & Preiss 1989; Szulkin 1986)

**Sources**: [Ghoussoub 1993](https://doi.org/10.1017/cbo9780511551703), *Duality and Perturbation Methods in Critical Point Theory*; [Clarke 1990](https://doi.org/10.1137/1.9781611971309), *Optimization and Nonsmooth Analysis*; [Ghoussoub & Preiss 1989](https://doi.org/10.1016/s0294-1449(16)30313-4), *A general mountain pass principle for locating and classifying critical points*; [Szulkin 1986](https://doi.org/10.1016/s0294-1449(16)30389-4), *Minimax principles for lower semicontinuous functions and applications to nonlinear boundary value problems*


### Szulkin's Minimum Principle and Saddle Point Theorem

`PaperLib.Analysis.Variational.SzulkinSaddlePoint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Variational/SzulkinSaddlePoint.lean) · 23 public theorems · 3 definitions · 1,462 lines

This module formalizes Szulkin's nonsmooth critical point theory for functionals $\mathcal{F} = \varphi + \psi$ on real normed and Banach spaces, where $\varphi \colon X \to \mathbb{R}$ is $C^1$ and $\psi \colon X \to [-\infty, +\infty]$ is proper, convex, and lower semicontinuous (A. Szulkin, *Ann. Inst. H. Poincaré Anal. Non Linéaire* 3 (1986), 77--109, Theorems 1.7 and 3.5).

**Main declarations**

- `VariationalAnalysis.isSzulkinCriticalPoint_of_eventually_le`, `VariationalAnalysis.isSzulkinCriticalPoint_of_isMinOn`, `VariationalAnalysis.neg_fderiv_mem_subdifferential_of_isMinOn`: Szulkin's minimum principle (local, global, and subdifferential forms).
- `VariationalAnalysis.szulkinSaddleFamily`, `VariationalAnalysis.szulkinSaddleFamily_def`, `VariationalAnalysis.mem_szulkinSaddleFamily_iff`, `VariationalAnalysis.id_mem_szulkinSaddleFamily`, `VariationalAnalysis.nonempty_szulkinSaddleFamily`, `VariationalAnalysis.isClosed_szulkinSaddleFamily`: admissible continuous maps agreeing with the identity on the sphere $\{v \in \mathrm{im}(P) : \|v\| = R\}$.
- `VariationalAnalysis.szulkinSaddleLevel`, `VariationalAnalysis.szulkinSaddleLevel_def`, `VariationalAnalysis.szulkinSaddleLevel_le_iSup`, `VariationalAnalysis.le_szulkinSaddleLevel`, `VariationalAnalysis.exists_mem_range_ker_of_mem_szulkinSaddleFamily`, `VariationalAnalysis.coe_le_szulkinSaddleLevel`, `VariationalAnalysis.szulkinSaddleLevel_le_coe`, `VariationalAnalysis.szulkinSaddleLevel_eq_coe_toReal`: minimax level, Brouwer fixed-point intersection with $\ker(P)$, and finite real bounds $\beta \le c \le M_0$.
- `VariationalAnalysis.IsSzulkinPalaisSmaleAt`, `VariationalAnalysis.isSzulkinPalaisSmaleAt_def`, `VariationalAnalysis.isSzulkinPalaisSmaleAt_iff`, `VariationalAnalysis.isSzulkinCriticalPointAt_of_isSzulkinPalaisSmaleSeqAt_tendsto`, `VariationalAnalysis.exists_isSzulkinPalaisSmaleSeqAt_szulkinSaddleLevel`, `VariationalAnalysis.szulkin_saddle_point`: levelwise Palais--Smale condition, existence of a $(PS)_c$-sequence, and Szulkin's Saddle Point Theorem.
- `VariationalAnalysis.exists_szulkin_saddle_point_witness`, `VariationalAnalysis.exists_szulkin_saddle_without_ps_witness`, `VariationalAnalysis.szulkin_saddle_real_line_witness`: domain-authentic non-vacuity and sharpness witnesses.

**Literature-linked results**

- *theorem, exact match* — Szulkin's minimum principle and nonsmooth saddle point theorem under the Palais-Smale condition. (23 declarations; Szulkin 1986; Degiovanni & Marzocchi 1994; Ambrosetti & Rabinowitz 1973)

**Sources**: [Clarke 1990](https://doi.org/10.1137/1.9781611971309), *Optimization and Nonsmooth Analysis*; [Mawhin & Willem 1989](https://doi.org/10.1007/978-1-4757-2061-7), *Critical Point Theory and Hamiltonian Systems*; [Szulkin 1986](https://doi.org/10.1016/s0294-1449(16)30389-4), *Minimax principles for lower semicontinuous functions and applications to nonlinear boundary value problems*; [Degiovanni & Marzocchi 1994](https://doi.org/10.1007/bf01760329), *A critical point theory for nonsmooth functional*; [Ambrosetti & Rabinowitz 1973](https://doi.org/10.1016/0022-1236(73)90051-7), *Dual variational methods in critical point theory and applications*


### Counterexamples and Non-Vacuity Witnesses for Nonsmooth Min-Max Theory

`PaperLib.Analysis.Variational.SzulkinWitnesses` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Variational/SzulkinWitnesses.lean) · 2 public theorems · 12 definitions · 1,057 lines

This module provides two complementary witnesses for `TauCeti.szulkin_minmax_infinite_critical_of_eq` (`PaperLib.Analysis.Variational.NonsmoothMinMax`):

1. **Counterexample to multiplicity without connectedness (sharpness of path-connectedness in plateau multiplicity)**: an explicit one-dimensional `SzulkinFunctional ℝ` on the disconnected open domain `discDom = ⋃ k : ℕ, (2k, 2k + 1)` satisfying every remaining hypothesis of the multiplicity theorem (`j₁ = 2 < 3 = j₂`, `c₂ = c₃ = 1 > 0 = inf I`, weak Palais–Smale at every level `c ∈ ℝ`), yet having only two critical points `{5 / 2, 9 / 2}` at level `1`.
2. **Positive `[Nontrivial]` non-smooth witness on `ℝ² × ℝ²`**: a genuinely non-smooth `SzulkinFunctional` on `EuclideanSpace ℝ (Fin 2) × EuclideanSpace ℝ (Fin 2)` over the path-connected domain `{x | x.1 ≠ 0 ∧ x.2 ≠ 0}` satisfying `c₂ = c₃ = 1 > 0 = inf I` and weak Palais–Smale at every level, witnessing infinitely many critical points at level `1` via `TauCeti.szulkin_minmax_infinite_critical_of_eq_id`.

**Main results**

- `Variational.not_szulkin_minmax_infinite_critical_without_isPathConnected`: sharp counterexample showing `IsPathConnected F.domPhi` cannot be dropped from `TauCeti.szulkin_minmax_infinite_critical_of_eq`.
- `Variational.exists_szulkin_infinite_critical_witness`: positive `[Nontrivial]` non-smooth witness attaining infinitely many critical points at a plateau min-max level.

**Literature-linked results**

- *theorem, close match* — Torus multiplicity non-vacuity witness and finite-group gap sharpness counterexample for nonsmooth min-max theory. (2 declarations; Szulkin 1986; Ghoussoub & Preiss 1989)

**Sources**: [Clarke 1990](https://doi.org/10.1137/1.9781611971309), *Optimization and Nonsmooth Analysis*; [Ghoussoub 1993](https://doi.org/10.1017/cbo9780511551703), *Duality and Perturbation Methods in Critical Point Theory*; [Szulkin 1986](https://doi.org/10.1016/s0294-1449(16)30389-4), *Minimax principles for lower semicontinuous functions and applications to nonlinear boundary value problems*; [Ghoussoub & Preiss 1989](https://doi.org/10.1016/s0294-1449(16)30313-4), *A general mountain pass principle for locating and classifying critical points*


### Growth Functions, Taylor-Like Model Functions, and Metric Stationarity

`PaperLib.Analysis.Variational.TaylorModel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Variational/TaylorModel.lean) · 52 public theorems · 4 definitions · 969 lines

This module develops the Drusvyatskiy--Ioffe--Lewis theory of growth functions, Taylor-like model functions, Ekeland perturbation bounds, and subsequence convergence to metric-stationary points on complete metric spaces, together with smooth Fréchet-differentiable specializations on real normed and Banach spaces.

**Main declarations**

- `TauCeti.IsGrowthFunction`, `TauCeti.IsProperGrowthFunction`: growth and proper growth functions.
- `TauCeti.isGrowthFunction_mul_sq`, `TauCeti.isGrowthFunction_mul_rpow`, `TauCeti.isProperGrowthFunction_mul_sq`, `TauCeti.isProperGrowthFunction_mul_rpow`: quadratic and power growth models.
- `TauCeti.limitingSlope`, `TauCeti.IsMetricStationary`, `TauCeti.limitingSlope_coe_eq_enorm_fderiv`, `TauCeti.isMetricStationary_coe_iff_fderiv_eq_zero`: limiting metric slope and metric stationarity.
- `TauCeti.descendingSlope_eq_zero_of_taylorModel_min`, `TauCeti.fderiv_eq_zero_of_taylorModel_min`, `TauCeti.ekeland_taylorModel`, `TauCeti.descendingSlope_eq_zero_of_taylorModel_min_ereal`, `TauCeti.ekeland_taylorModel_ereal`: Ekeland perturbation theorem for Taylor-like models.
- `TauCeti.isMetricStationary_of_taylorModel_seq`, `TauCeti.isMetricStationary_of_taylorModel_seq_ereal`, `TauCeti.isMetricStationary_of_taylorModel_seq_continuous`, `TauCeti.isMetricStationary_of_taylorModel_seq_continuous_ereal`, `TauCeti.fderiv_eq_zero_of_taylorModel_seq`: subsequence convergence to metric-stationary and critical points.
- `TauCeti.exists_nontrivial_taylorModel_seq_euclidean_fin_two`, `TauCeti.not_descendingSlope_zero_without_deriv_zero_growth`: non-vacuity and sharpness witnesses.

**Literature-linked results**

- *theorem, exact match* — Drusvyatskiy-Ioffe-Lewis calculus of growth functions, strong slope, Taylor-like model approximations, and Ekeland model-perturbation stationarity. (30 declarations; Drusvyatskiy, Ioffe & Lewis 2019; Drusvyatskiy, Ioffe & Lewis 2015; Ekeland 1974)

**Sources**: [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Clarke 1990](https://doi.org/10.1137/1.9781611971309), *Optimization and Nonsmooth Analysis*; [Drusvyatskiy, Ioffe & Lewis 2019](https://doi.org/10.1007/s10107-019-01432-w), *Nonsmooth optimization using Taylor-like models: error bounds, convergence, and termination criteria*; [Drusvyatskiy, Ioffe & Lewis 2015](https://doi.org/10.1137/130920216), *Curves of Descent*; [Ekeland 1974](https://doi.org/10.1016/0022-247x(74)90025-0), *On the variational principle*


### Thomas–Fermi Scaling, Near-Minimizers, and Mass-Deficit Stability

`PaperLib.Analysis.Variational.ThomasFermiScaling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Variational/ThomasFermiScaling.lean) · 6 public theorems · 2 definitions · 1,050 lines

This module establishes the scaling and quantitative stability properties of the three-dimensional atomic Thomas–Fermi energy functional needed for the proof of Siedentop's theorem comparing the Müller and Hartree–Fock ground state energies.

**Main Results**

- `PaperLib.Variational.thomasFermi_scaling_eq`: exact $Z^{7/3}$ scaling reduction of the spin-$q$ neutral atomic Thomas–Fermi functional to the spin-$1/2$ hydrogen functional.
- `PaperLib.Variational.exists_bounded_compactSupport_thomasFermi_near_minimizer`: existence of bounded, compactly supported near-minimizers of the hydrogen Thomas–Fermi functional.
- `PaperLib.Variational.thomasFermiEnergy_mass_deficit_lower_bound`: quantitative cubic mass-deficit stability $e_{\mathrm{TF}} + c_{\mathrm{def}}\,\delta^3 \le \mathcal{E}_1^{\mathrm{TF}}(\rho)$ for every $\rho \in \mathcal{D}_{1 - \delta}$.
- `PaperLib.Variational.thomasFermi_tail_mass_bound`: uniform exterior tail-mass control for near-minimizers of the hydrogen Thomas–Fermi functional.

**Literature-linked results**

- *theorem, close match* — Exact spin-q Thomas-Fermi scaling to hydrogen, bounded compactly supported near-minimizers, quantitative sub-neutral mass-deficit lower bound, and uniform exterior tail-mass control. (4 declarations; Lieb 1981; Lieb & Seiringer 2009)

**Sources**: [Lieb 1981](https://doi.org/10.1103/revmodphys.53.603), *Thomas-Fermi and related theories of atoms and molecules*; [Lieb & Seiringer 2009](https://doi.org/10.1017/cbo9780511819681), *The Stability of Matter in Quantum Mechanics*


### Quantitative Thomas–Fermi Stability and Siedentop's Müller–Hartree–Fock Asymptotics

`PaperLib.Analysis.Variational.ThomasFermiStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Variational/ThomasFermiStability.lean) · 2 public theorems · 1 definitions · 1,236 lines

This module combines the semiclassical Berezin–Lieb upper bound (`PaperLib.Variational.hartreeFockGroundStateEnergy_upper_bound`), the Husimi phase-space lower bound with quantitative bathtub stability, uniform Thomas–Fermi exterior tail-mass control, and the explicit Müller–Hartree–Fock exchange-gap estimate to prove Siedentop's theorem unconditionally under standard Lean axioms: for every fixed spin multiplicity $q \ge 1$, $$E_{\mathrm{M}}(q, Z) - E_{\mathrm{HF}}(q, Z) = o(Z^{5/3}) \qquad (Z \to \infty).$$

**Main declarations**

- `PaperLib.Variational.muller_near_minimizer_nonIdempotency_bound`: uniform $o(Z)$ non-idempotency bound $\mathrm{Tr}(\gamma(1 - \gamma)) \le \delta Z$ for all particle-bounded Müller near-minimizers $\gamma$ at large $Z$.
- `PaperLib.Variational.muller_sub_hartreeFock_isLittleO`: Siedentop's theorem $E_{\mathrm{M}}(q, Z) - E_{\mathrm{HF}}(q, Z) = o(Z^{5/3})$ as $Z \to \infty$.

**Literature-linked results**

- *theorem, exact match* — Quantitative o(Z) non-idempotency of near-minimizers of the neutral atomic Müller functional and Siedentop's o(Z^(5/3)) equivalence theorem between the Müller and Hartree-Fock ground-state energies. (2 declarations; Siedentop 2009; Frank, Lieb, Seiringer & Siedentop 2007)

**Sources**: [Siedentop 2009](https://doi.org/10.1088/1751-8113/42/8/085201), *The asymptotic behaviour of the ground state energy of the Müller functional for heavy atoms*; [Frank, Lieb, Seiringer & Siedentop 2007](https://doi.org/10.1103/physreva.76.052517), *Müller’s exchange-correlation energy in density-matrix-functional theory*


### Tikhonov Regularization, Viscosity Selection, and Viscosity-Curve Calculus

`PaperLib.Analysis.Variational.TikhonovViscosity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Variational/TikhonovViscosity.lean) · 57 public theorems · 3 definitions · 1,294 lines

Flags: 1 formalization caveat

This module develops Hilbert-space Tikhonov regularization and viscosity-curve calculus for proper continuous convex functions `f : H → ℝ` on arbitrary complete real inner product spaces `H` (with no finite-dimensionality assumption) under standard Lean axioms:

- **Tikhonov objective and viscosity curve (`VariationalAnalysis.tikhonovObjective`, `VariationalAnalysis.viscosityPoint`, `VariationalAnalysis.minNormMinimizer`)**: the quadratically regularized objective `f x + (ε / 2) * ‖x‖ ^ 2`, the viscosity curve `x_ε = prox_{ε⁻¹ f}(0)`, and the canonical minimum-norm minimizer selector.
- **Strong convexity, optimality, and subdifferential calculus**: `ε`-strong convexity of `tikhonovObjective f ε`, Fréchet gradient formula `∇ f x + ε • x`, identification of the Moreau envelope at `τ = ε⁻¹` with the Tikhonov minimum value, strong quadratic minimality, uniqueness of the Tikhonov minimizer, and the optimality inclusion `-(ε • x_ε) ∈ ∂f(x_ε)` (and `∇ f (x_ε) + ε • x_ε = 0` when differentiable).
- **Browder–Tikhonov minimum-norm selection (`VariationalAnalysis.existsUnique_minNorm_isMinOn`, `VariationalAnalysis.norm_viscosityPoint_le_of_isMinOn`, `VariationalAnalysis.tendsto_viscosityPoint_nhdsGT`)**: existence and uniqueness of the minimum-norm minimizer `x^*`, the uniform norm bound `‖x_ε‖ ≤ ‖y‖` against every minimizer `y`, and strong norm convergence `x_ε → x^*` as `ε → 0⁺` via weak sequential compactness, Mazur weak lower semicontinuity, and the Hilbert polarization upgrade.
- **Regularity and differential inequalities along viscosity curves**: monotonicity of `ε ↦ ‖x_ε‖` and `ε ↦ f (x_ε)`, the sharp subdifferential Lipschitz estimate `‖x_{ε₁} - x_{ε₂}‖ ≤ (|ε₁ - ε₂| / ε₁) * ‖x_{ε₂}‖` without differentiability of `f`, local Lipschitz continuity on `(0, ∞)`, differentiation of `t ↦ f_{ε(t)}(x_{ε(t)})` via the Moreau–Yosida time-step derivative, and the viscosity-curve differential inequality `‖v‖ ^ 2 ≤ -(ε' / ε t) * ⟪v, x_{ε(t)}⟫`.
- **Concrete witnesses**: planar Euclidean witness on `EuclideanSpace ℝ (Fin 2)`, infinite-dimensional `ℓ²(ℕ) = lp (fun _ : ℕ ↦ ℝ) 2` witness with non-singleton minimizer set, and non-coercive divergence witnesses (`id` and `fun x ↦ Real.exp (-x)` on `ℝ`).

**Main declarations**

- `VariationalAnalysis.tikhonovObjective`, `VariationalAnalysis.tikhonovObjective_def`, `VariationalAnalysis.tikhonovObjective_zero`, `VariationalAnalysis.viscosityPoint`, `VariationalAnalysis.viscosityPoint_def`, `VariationalAnalysis.viscosityPoint_const`, `VariationalAnalysis.minNormMinimizer`, `VariationalAnalysis.minNormMinimizer_def`, `VariationalAnalysis.minNormMinimizer_const`.
- `VariationalAnalysis.strongConvexOn_tikhonovObjective_iff`, `VariationalAnalysis.strongConvexOn_tikhonovObjective`, `VariationalAnalysis.strictConvexOn_tikhonovObjective`, `VariationalAnalysis.hasGradientAt_tikhonovObjective`, `VariationalAnalysis.moreauEnvelope_inv_eq_tikhonovObjective`, `VariationalAnalysis.viscosityPoint_add_sq_le`, `VariationalAnalysis.isMinOn_tikhonovObjective_viscosityPoint`, `VariationalAnalysis.eq_viscosityPoint_of_isMinOn`, `VariationalAnalysis.neg_smul_viscosityPoint_mem_subdifferential`, `VariationalAnalysis.gradient_viscosityPoint_add_smul_eq_zero`.
- `VariationalAnalysis.existsUnique_minNorm_isMinOn`, `VariationalAnalysis.norm_viscosityPoint_le_of_isMinOn`, `VariationalAnalysis.tendsto_viscosityPoint_nhdsGT`, `VariationalAnalysis.tendsto_viscosityPoint_nhdsGT_minNormMinimizer`.
- `VariationalAnalysis.norm_viscosityPoint_antitoneOn`, `VariationalAnalysis.apply_viscosityPoint_monotoneOn`, `VariationalAnalysis.norm_viscosityPoint_sub_le`, `VariationalAnalysis.lipschitzOnWith_viscosityPoint_Icc`, `VariationalAnalysis.locallyLipschitzOn_viscosityPoint_Ioi`, `VariationalAnalysis.continuousOn_viscosityPoint_Ioi`, `VariationalAnalysis.hasDerivAt_tikhonovObjective_viscosityPoint`, `VariationalAnalysis.hasDerivWithinAt_tikhonovObjective_viscosityPoint`, `VariationalAnalysis.norm_sq_le_of_hasDerivWithinAt_viscosityPoint_comp`, `VariationalAnalysis.norm_sq_le_of_hasDerivAt_viscosityPoint_comp`, `VariationalAnalysis.norm_le_neg_div_mul_norm_of_hasDerivAt_viscosityPoint_comp`.
- `VariationalAnalysis.planar_tikhonov_viscosity_witness`, `VariationalAnalysis.lp_two_tikhonov_viscosity_witness`, `VariationalAnalysis.linear_noncoercive_viscosity_divergence_witness`, `VariationalAnalysis.exp_neg_noncoercive_viscosity_divergence_witness`.

**Literature-linked results**

- *theorem, exact match* — Hilbert-space Tikhonov strong convexity, optimality inclusions, minimal-norm selection convergence, and Attouch viscosity-curve calculus. (30 declarations; Attouch 1996)

**Sources**: [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Attouch, Buttazzo & Michaille 2014](https://doi.org/10.1137/1.9781611973488), *Variational Analysis in Sobolev and BV Spaces*; [Attouch 1996](https://doi.org/10.1137/s1052623493259616), *Viscosity Solutions of Minimization Problems*


### Variational Spectral Theory and Dirichlet--Neumann Bracketing

`PaperLib.Analysis.Variational.VariationalBracketing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Variational/VariationalBracketing.lean) · 65 public theorems · 9 definitions · 1,435 lines

Flags: 1 formalization caveat

Variational spectral theory, eigenvalue counting functions, and Dirichlet--Neumann bracketing for continuous symmetric nonnegative bilinear forms `E : V →L[ℝ] V →L[ℝ] ℝ` paired with a continuous linear map `J : V →L[ℝ] H` between real Hilbert spaces, under shift-coercivity (`α ‖u‖² ≤ E u u + ‖J u‖²`) and compactness of `J`. Passing through the unit-shifted coercive form `shiftedForm E J = E + ⟪J ·, J ·⟫` on `closure (range J) ≤ H` permits nontrivial form kernels (such as constants for Neumann Laplacians and resistance forms) without assuming global injectivity or dense range of `J`.

**Main declarations**

- `PaperLib.Analysis.shiftedForm`, `PaperLib.Analysis.IsFormShiftCoercive`, `PaperLib.Analysis.forall_apply_eq_smul_inner_iff_shiftedForm`, `PaperLib.Analysis.apply_self_eq_zero_iff_mem_ker`, `PaperLib.Analysis.nonneg_of_forall_apply_eq_smul_inner`: unit-shifted form and shift-coercivity API.
- `PaperLib.Analysis.variationalEigenCount`, `PaperLib.Analysis.variationalEigenCount_mono`, `PaperLib.Analysis.variationalEigenCount_le_of_form_le`, `PaperLib.Analysis.variationalEigenCount_smul`, `PaperLib.Analysis.variationalEigenCount_inv_smul_sqrt_smul`: variational eigenvalue counting function and rescaling laws.
- `PaperLib.Analysis.exists_hilbertBasis_variationalEigenvalues`, `PaperLib.Analysis.variationalEigenCount_eq_ncard_of_eigenbasis`, `PaperLib.Analysis.variationalEigenCount_eq_countingFunction_of_eigenbasis`, `PaperLib.Analysis.exists_nat_hilbertBasis_variationalEigenvalues_of_infinite`, `PaperLib.Analysis.variationalEigenCount_zero_eq_finrank_ker`: discrete variational eigenbasis, Courant--Fischer spectral counting identity, and kernel dimension at cutoff `0`.
- `PaperLib.Analysis.variationalEigenCount_comp_le`, `PaperLib.Analysis.variationalEigenCount_restrict_le`, `PaperLib.Analysis.variationalEigenCount_le_restrict_add_finrank`, `PaperLib.Analysis.variationalEigenCount_le_restrict_add_finrank_of_ker_le`: Dirichlet--Neumann bracketing and finite-codimension shift inequalities.
- `PaperLib.Analysis.directSumForm`, `PaperLib.Analysis.directSumMap`, `PaperLib.Analysis.variationalEigenCount_directSum`: exact additivity across finite `ℓ²` direct sums.
- `PaperLib.Analysis.posVariationalEigenCount`, `PaperLib.Analysis.posVariationalEigenCount_add_finrank_ker`, `PaperLib.Analysis.posVariationalEigenCount_eq_ncard_of_eigenbasis`, `PaperLib.Analysis.posVariationalEigenCount_restrict_add_finrank_ker_le`, `PaperLib.Analysis.posVariationalEigenCount_add_finrank_ker_le_restrict`, `PaperLib.Analysis.posVariationalEigenCount_directSum`: strictly positive eigenvalue counting with explicit kernel-dimension accounting.
- `PaperLib.Analysis.twoPointGraphForm`, `PaperLib.Analysis.twoPointDirichletSubspace`, `PaperLib.Analysis.isFormShiftCoercive_twoPointGraphForm`, `PaperLib.Analysis.not_isFormShiftCoercive_zero`, `PaperLib.Analysis.variationalEigenCount_twoPointDirichlet_lt_neumann_two`: concrete `[Nontrivial]` witnesses on `EuclideanSpace ℝ (Fin 2)`.

**Literature-linked results**

- *theorem, close match* — Courant-Fischer variational monotonicity, orthogonal direct-sum spectral splitting, and Dirichlet-Neumann bracketing inequalities. (65 declarations; van den Berg 1992; Kigami & Lapidus 1993)

**Sources**: [Weidmann 1980](https://doi.org/10.1007/978-1-4612-6027-1), *Linear Operators in Hilbert Spaces*; [Kigami 2001](https://doi.org/10.1017/cbo9780511470943), *Analysis on Fractals*; [van den Berg 1992](https://doi.org/10.1016/0022-1236(92)90092-w), *Dirichlet-Neumann bracketing for horn-shaped regions*; [Kigami & Lapidus 1993](https://doi.org/10.1007/bf02097233), *Weyl's problem for the spectral distribution of Laplacians on P.C.F. self-similar fractals*


### Rectifiable Sets, Approximate Tangent Planes, Area and Coarea Formulas, and Covering Theorems

`PaperLib.Analysis.Variational.VariationalGMT.RectifiabilityCoarea` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Variational/VariationalGMT/RectifiabilityCoarea.lean) · 37 public theorems · 2 definitions · 636 lines

This module develops reusable geometric measure theory for Federer `(ℋ^k, k)`-rectifiable sets of finite Hausdorff measure (`PaperLib.MeasureTheory.IsRectifiableSet`), `σ`-finiteness of general countably `k`-rectifiable sets, approximate tangent planes, Banach indicatrix multiplicity and Federer area and coarea formulas, and Besicovitch/Vitali covering and Radon–Nikodym differentiation. All results are proved unconditionally under standard Lean axioms:

1. **Finite-measure `k`-rectifiable sets (`IsRectifiableSet`) and `σ`-finiteness**: Boolean and Lipschitz permanence (`empty`, `singleton`, `mono`, `congr`, `union`, `sdiff`, `image_lipschitzOnWith`, `isometryEquiv_image_iff`), automatic finiteness of the restricted Hausdorff measure `μHE[k].restrict M`, zero-dimensional characterizations (`countablyRectifiable_zero_iff_countable` and `isRectifiableSet_zero_iff_finite`), countable finite-`ℋ^k` exhaustion of general `CountablyRectifiable` sets, and Euclidean separation witnesses (`Metric.ball 0 1` vs `Set.univ`).
2. **Approximate tangent planes and Hausdorff density one**: unconditional almost-everywhere existence and uniqueness of `MeasureTheory.approxTangentPlane k M x` together with Euclidean Hausdorff density `1` on every null-measurable `IsRectifiableSet k M`.
3. **Banach indicatrix (`banachIndicatrix`) and Federer area and coarea formulas**: fiber multiplicity `banachIndicatrix f s y`, identity with `μHE[0] (s ∩ f ⁻¹' {y})`, rectifiable area formula with multiplicity and injective specialization, explicit non-injective folding witness `x ↦ |x|` on `[-1, 1]` refuting the unweighted area identity without `InjOn`, rectifiable slicing into finite-measure `(k - finrank ℝ F)`-rectifiable fibers, and the scalar Lipschitz level-set coarea formula `∫⁻ x in s, ‖fderiv ℝ u x‖ₑ = ∫⁻ t, μHE[finrank ℝ E - 1] (s ∩ u⁻¹{t})`.
4. **Besicovitch and Vitali covering and Radon-measure differentiation**: countable pairwise disjoint closed-ball exhaustion up to `μ`-null sets on finite-dimensional normed spaces, `5 ^ finrank ℝ E` satellite multiplicity bound, symmetric closed-ball Radon–Nikodym and Lebesgue density differentiation, and a sharpness witness refuting exhaustion when the fine-radius hypothesis is omitted.

**Main definitions**

- `PaperLib.MeasureTheory.IsRectifiableSet`: countably `k`-rectifiable sets with `μHE[k] s < ∞`.
- `PaperLib.MeasureTheory.banachIndicatrix`: extended fiber cardinality `((s ∩ f ⁻¹' {y}).encard)` coerced to `ℝ≥0∞`.

**Main results**

- `PaperLib.MeasureTheory.countablyRectifiable_zero_iff_countable`, `PaperLib.MeasureTheory.isRectifiableSet_zero_iff_finite`: exact `k = 0` characterizations.
- `PaperLib.MeasureTheory.exists_countable_finite_hausdorff_cover_of_countablyRectifiable`: `σ`-finite `μHE[k]` exhaustion of countably `k`-rectifiable sets.
- `PaperLib.MeasureTheory.IsRectifiableSet.ae_existsUnique_approximateTangentPlane`, `PaperLib.MeasureTheory.IsRectifiableSet.ae_tendsto_hausdorff_density_one`: approximate tangent plane uniqueness and density one a.e. on `IsRectifiableSet`.
- `PaperLib.MeasureTheory.IsRectifiableSet`: `lintegral_approxTangentialJacobian_eq_lintegral_banachIndicatrix`, Federer's rectifiable area formula with Banach indicatrix multiplicity.
- `PaperLib.MeasureTheory.IsRectifiableSet.ae_fiber_isRectifiableSet`, `PaperLib.MeasureTheory.lintegral_enorm_fderiv_eq_lintegral_fiber_hausdorff`: rectifiable coarea slicing and scalar Lipschitz coarea formula.
- `PaperLib.MeasureTheory.exists_vitali_disjoint_closedBall_enlargement`, `PaperLib.MeasureTheory.exists_besicovitch_disjoint_closedBall_exhaustion`, `PaperLib.MeasureTheory.besicovitch_multiplicity_le_five_pow`, `PaperLib.MeasureTheory.ae_tendsto_closedBall_rnDeriv_and_density`: Vitali and Besicovitch covering and differentiation theorems, paired with `PaperLib.MeasureTheory.exists_non_fine_closedBall_not_exhausting`.

**Sources**: [Federer 1996](https://doi.org/10.1007/978-3-642-62010-2), *Geometric Measure Theory*; [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Evans & Gariepy 2025](https://doi.org/10.1201/9781003583004), *Measure Theory and Fine Properties of Functions*; [Füredi & Loeb 1994](https://doi.org/10.1090/s0002-9939-1994-1249875-4), *On the best constant for the Besicovitch covering theorem*


### Wasserstein Optimal Transport, Benamou–Brenier Dynamics, JKO Schemes, and EVI Gradient Flows

`PaperLib.Analysis.Variational.VariationalGMT.WassersteinGradientFlows` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Variational/VariationalGMT/WassersteinGradientFlows.lean) · 17 public theorems · 7 definitions · 621 lines

This module develops reusable optimal-transport and metric-measure gradient-flow constructions on `TauCeti.WassersteinSpace`, proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`), building on `TauCeti`'s Kantorovich duality, Brenier–McCann, Benamou–Brenier, Moreau–Yosida, and `EVI_λ` foundations:

1. **Isometric Dirac embedding and Riemannian free energy on `p`-Wasserstein spaces**: canonical isometric embedding `PaperLib.MeasureTheory.diracWassersteinPoint p` (`X → TauCeti.WassersteinSpace p X` for `1 ≤ p`), Riemannian relative free energy `PaperLib.MeasureTheory.riemannianFreeEnergy I V` combining Boltzmann entropy with respect to `TauCeti.riemannianVolume I M` and potential energy `∫ V dμ` on `C¹` Riemannian manifolds `(M, g)`, and unconditional `W_p` lower semicontinuity and lower finiteness (`≠ ⊥`) on compact Riemannian manifolds.
2. **Atomic non-existence sharpness in Brenier's theorem**: explicit symmetric two-point target law `PaperLib.MeasureTheory.diracSplitTargetMeasure` (`½ δ_{-1} + ½ δ_1`) proving that no deterministic transport map pushes `δ_0` to `½ δ_{-1} + ½ δ_1` when `μ ≪ volume` is dropped.
3. **Benamou–Brenier kinetic `p`-action**: definition of `PaperLib.MeasureTheory.benamouBrenierAction` and zero-velocity action vanishing for `p > 0`.
4. **Jordan–Kinderlehrer–Otto (JKO) minimizing-movement schemes and global `EVI_1` Wasserstein gradient flows**: `PaperLib.MeasureTheory.IsJKOScheme` predicate, unconditional existence of infinite JKO trajectories for lower semicontinuous bounded-below potentials on proper Polish spaces, and the exact global `EVI_1` gradient-flow semigroup `PaperLib.MeasureTheory.wassersteinDriftFlow t μ₀ = (e^{-t} • id)_# μ₀` for the quadratic potential energy `∫ (‖x‖^2 / 2) dμ` on `WassersteinSpace 2 E`.

**Main definitions**

- `PaperLib.MeasureTheory.diracWassersteinPoint`, `PaperLib.MeasureTheory.riemannianFreeEnergy`: canonical Dirac embedding into `TauCeti.WassersteinSpace p X` and Riemannian free energy on `WassersteinSpace p M`.
- `PaperLib.MeasureTheory.diracSplitTargetMeasure`: symmetric two-point target probability measure `½ δ_{-1} + ½ δ_1` on `ℝ`.
- `PaperLib.MeasureTheory.benamouBrenierAction`: Benamou–Brenier kinetic `p`-action for curves of finite measures and velocity fields.
- `PaperLib.MeasureTheory.IsJKOScheme`: Jordan–Kinderlehrer–Otto minimizing-movement scheme predicate on `TauCeti.WassersteinSpace p X`.
- `PaperLib.MeasureTheory.quadraticPotentialEnergy`, `PaperLib.MeasureTheory.wassersteinDriftFlow`: quadratic confining potential energy and linear contraction drift semigroup on `TauCeti.WassersteinSpace 2 E`.

**Main results**

- `PaperLib.MeasureTheory.coe_diracWassersteinPoint`, `PaperLib.MeasureTheory.edist_diracWassersteinPoint`, `PaperLib.MeasureTheory.isometry_diracWassersteinPoint`, `PaperLib.MeasureTheory.dist_diracWassersteinPoint`, `PaperLib.MeasureTheory.lowerSemicontinuous_and_ne_bot_riemannianFreeEnergy`: isometric Dirac embedding and lower semicontinuity / lower finiteness of Riemannian free energy.
- `PaperLib.MeasureTheory.not_exists_pushforward_dirac_to_diracSplitTargetMeasure`: atomic non-existence sharpness of absolute continuity in Brenier's theorem.
- `PaperLib.MeasureTheory.benamouBrenierAction_zero_velocity`: vanishing of kinetic `p`-action for zero velocity fields.
- `PaperLib.MeasureTheory.IsJKOScheme.zero`, `PaperLib.MeasureTheory.IsJKOScheme.step`, `PaperLib.MeasureTheory.exists_isJKOScheme_potentialEnergy`: JKO scheme projections and unconditional existence of infinite JKO trajectories.
- `PaperLib.MeasureTheory.quadraticPotentialEnergy_eq_integral`, `PaperLib.MeasureTheory.lowerSemicontinuous_quadraticPotentialEnergy`, `PaperLib.MeasureTheory.coe_wassersteinDriftFlow`, `PaperLib.MeasureTheory.wassersteinDriftFlow_zero`, `PaperLib.MeasureTheory.wassersteinDriftFlow_add`, `PaperLib.MeasureTheory.continuous_wassersteinDriftFlow`, `PaperLib.MeasureTheory.isEVISolution_wassersteinDriftFlow`: finiteness, lower semicontinuity, semigroup laws, continuity, and global `EVI_1` Wasserstein gradient-flow theorem for `wassersteinDriftFlow`.

**Sources**: [Villani 2008](https://doi.org/10.1007/978-3-540-71050-9), *Optimal Transport*; [Villani 2003](https://doi.org/10.1090/gsm/058), *Topics in Optimal Transportation*; [Santambrogio 2015](https://doi.org/10.1007/978-3-319-20828-2), *Optimal Transport for Applied Mathematicians*


### Variational Value Functions, Nonautonomous Tonelli Theory, and Hamilton–Jacobi Viscosity

`PaperLib.Analysis.Variational.VariationalValueFunction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Variational/VariationalValueFunction.lean) · 45 public theorems · 8 definitions · 773 lines

This module provides a self-contained foundational theory of nonautonomous `C²` Tonelli variational problems, marginal value functions, local semiconcavity, and viscosity verification for evolutionary Hamilton–Jacobi equations and weakly coupled systems on finite-dimensional real inner product spaces `E`:

1. **Nonautonomous `C²` Tonelli Lagrangians and action functionals**:
- `Variational.IsNonautonomousTonelliLagrangian`: global `C²` smoothness on `ℝ × E × E`, fiberwise local uniform convexity `Dynamics.IsLocallyUniformlyConvex` in the velocity variable `v`, global lower bound, uniform superlinearity in `v`, and bounded-interval time-derivative domination `|∂_t L(t, x, v)| ≤ C * (1 + max (L(t, x, v)) 0)` preventing the Lavrentiev phenomenon.
- `Variational.IsNonautonomousActionCurve`, `Variational.nonautonomousMinimalAction`, and `Variational.nonautonomousBolzaValue`, with `@[simp, grind =]` APIs, segment upper bounds, and coercive action bounds.
2. **Infimal semiconcavity and proximal differentiability**:
- `Variational.isSemiConcaveOn_iInf_of_paraboloid`: general paraboloid semiconcavity for pointwise-attained infima of uniform paraboloid families.
- `Variational.eq_gradient_of_infimal_attainment`: envelope slope formula at differentiability points of marginal infimal functions.
- `Variational.hasGradientAt_and_paraboloid_of_isSemiConcaveOn_of_touches_below`: proximal subdifferential differentiability for locally semiconcave functions touched from below by differentiable test functions.
3. **Space-time Hilbert calculus and locally semiconcave viscosity verification**:
- `Variational.hasGradientAt_withLp_of_contDiffAt_uncurry`: Hilbert space-time gradient on `WithLp 2 (ℝ × E)` for `C¹` test functions.
- `Variational.isEvolutiveHJSupersolutionOn_of_locally_isSemiConcaveOn`: viscosity supersolution verification for locally semiconcave functions on open space-time domains `I ×ˢ Ω` satisfying differentiability-point supersolution bounds, together with concrete non-vacuity and sharpness witnesses on `EuclideanSpace ℝ (Fin 1)`.

**Main declarations**

- `Variational.IsNonautonomousTonelliLagrangian`, `Variational.IsNonautonomousActionCurve`, `Variational.nonautonomousMinimalAction`, `Variational.nonautonomousBolzaValue`.
- `Variational.isSemiConcaveOn_iInf_of_paraboloid`, `Variational.eq_gradient_of_infimal_attainment`, `Variational.hasGradientAt_and_paraboloid_of_isSemiConcaveOn_of_touches_below`.
- `Variational.hasGradientAt_withLp_of_contDiffAt_uncurry`, `Variational.isEvolutiveHJSupersolutionOn_of_locally_isSemiConcaveOn`, `Variational.exists_nonautonomousTonelli_witnesses`.

**Literature-linked results**

- *theorem, close match* — Action curve lower bounds, local semiconcavity via paraboloid touching, and viscosity supersolution verification for evolutionary Hamilton-Jacobi problems. (22 declarations; Crandall, Evans & Lions 1984; Cannarsa & Yu 2009)

**Sources**: [Bardi & Capuzzo-Dolcetta 1997](https://doi.org/10.1007/978-0-8176-4755-1), *Optimal Control and Viscosity Solutions of Hamilton-Jacobi-Bellman Equations*; [Clarke 2013](https://doi.org/10.1007/978-1-4471-4820-3), *Functional Analysis, Calculus of Variations and Optimal Control*; [Crandall, Evans & Lions 1984](https://doi.org/10.1090/s0002-9947-1984-0732102-x), *Some properties of viscosity solutions of Hamilton-Jacobi equations*; [Cannarsa & Yu 2009](https://doi.org/10.4171/jems/173), *Singular Dynamics for Semiconcave Functions*


### Equivalence of Mosco, Strong Resolvent, and Strong Semigroup Convergence

`PaperLib.Analysis.Variational.VaryingFormSemigroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Variational/VaryingFormSemigroup.lean) · 20 public theorems · 0 definitions · 1,332 lines

This module establishes the Kuwae–Shioya equivalence theorem for closed nonnegative symmetric quadratic forms on varying real Hilbert spaces (`Variational.HilbertConvergence`): Mosco convergence of closed quadratic forms, strong resolvent convergence at every `α > 0`, strong resolvent convergence at a single `α₀ > 0`, and (when form domains are dense) strong convergence of the associated symmetric contraction semigroups at every `t > 0` are all equivalent, under standard Lean axioms.

**Main declarations**

- `Variational.HilbertConvergence.tendstoStrong_of_tendstoWeak_of_tendsto_norm`, `Variational.HilbertConvergence.tendstoStrong_iff_tendstoWeak_and_tendsto_norm`: weak convergence plus norm convergence characterizes strong convergence along `HilbertConvergence`, without separability assumptions.
- `Variational.HilbertConvergence.TendstoOpStrong.comp`, `Variational.HilbertConvergence.TendstoOpStrong.pow`, `Variational.HilbertConvergence.TendstoOpStrong.add`, `Variational.HilbertConvergence.TendstoOpStrong.smul`, `Variational.HilbertConvergence.tendstoOpStrong_of_dense`, `Variational.HilbertConvergence.TendstoOpStrong.exp_smul`: algebraic, dense-extension, and operator-exponential closure properties of strong operator convergence across varying Hilbert spaces.
- `Variational.ClosedQuadraticForm.eval_le_of_forall_yosidaForm_le`: closedness reconstruction from uniform bounds on the Yosida approximating forms.
- `Variational.tendstoResolventStrong_of_point`, `Variational.tendstoResolventStrong_of_mosco`, `Variational.tendstoMoscoForm_of_tendstoResolventStrong`, `Variational.tendstoMoscoForm_resolvent_tfae`, `Variational.tendstoMoscoForm_iff_tendstoResolventStrong`, `Variational.tendstoMoscoForm_iff_exists_tendstoResolventStrong`: equivalence of Mosco convergence of closed forms and strong resolvent convergence (all `α > 0` or one `α₀ > 0`) under separability of the limit Hilbert space.
- `Variational.tendstoSemigroupStrong_of_tendstoResolventStrong`, `Variational.tendstoResolventStrong_of_tendstoSemigroupStrong`, `Variational.tendstoResolventStrong_iff_tendstoSemigroupStrong`: varying-space Trotter–Kato equivalence between strong resolvent convergence and strong convergence of symmetric contraction semigroups via Yosida approximations and Laplace-transform dominated convergence.
- `Variational.tendstoMoscoForm_semigroup_tfae`, `Variational.tendstoMoscoForm_iff_tendstoSemigroupStrong`: full four-way Kuwae–Shioya equivalence combining Mosco convergence, strong resolvent convergence, and strong semigroup convergence.

**Literature-linked results**

- *theorem, exact match* — Kuwae-Shioya TFAE equivalence among Mosco convergence of closed forms, strong resolvent convergence, and strong symmetric semigroup convergence on varying Hilbert spaces. (20 declarations; Kuwae & Shioya 2003; Mosco 1994)

**Sources**: [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Fukushima, Oshima & Takeda 2010](https://doi.org/10.1515/9783110218091), *Dirichlet Forms and Symmetric Markov Processes*; [Kuwae & Shioya 2003](https://doi.org/10.4310/cag.2003.v11.n4.a1), *Convergence of spectral structures: a functional analytic theory and its applications to spectral geometry*; [Mosco 1994](https://doi.org/10.1006/jfan.1994.1093), *Composite Media and Asymptotic Dirichlet Forms*


### Kuwae–Shioya Convergence of Varying Real Hilbert Spaces

`PaperLib.Analysis.Variational.VaryingHilbert` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Variational/VaryingHilbert.lean) · 29 public theorems · 6 definitions · 880 lines

This module develops Kuwae–Shioya convergence of sequences of real Hilbert spaces, strong and weak vector convergence, strong operator convergence across varying Hilbert spaces, uniform norm boundedness and lower semicontinuity of weak limits, and weak sequential precompactness when the limit Hilbert space is separable, under standard Lean axioms.

**Main declarations**

- `Variational.HilbertConvergence`, `Variational.HilbertConvergence.subseq`, `Variational.HilbertConvergence.ofLinearIsometry`, `Variational.HilbertConvergence.tendsto_inner_embed`: Kuwae–Shioya convergence of real Hilbert spaces via a dense core and asymptotically norm-preserving linear embeddings.
- `Variational.HilbertConvergence.TendstoStrong`, `Variational.HilbertConvergence.tendstoStrong_iff_eventually`, `Variational.HilbertConvergence.ofLinearIsometry_tendstoStrong_iff`, `Variational.HilbertConvergence.tendstoStrong_embed`, `Variational.HilbertConvergence.exists_tendstoStrong`: strong convergence of vector sequences along varying Hilbert spaces, eventual neighborhood characterization, isometric specialization, and diagonal existence of recovery sequences.
- `Variational.HilbertConvergence.TendstoWeak`, `Variational.HilbertConvergence.TendstoOpStrong`, `Variational.HilbertConvergence.TendstoWeak.bddAbove_norm`, `Variational.HilbertConvergence.tendstoWeak_iff_bounded_and_embed`, `Variational.HilbertConvergence.TendstoWeak.norm_le_liminf`, `Variational.HilbertConvergence.exists_subseq_tendstoWeak`: weak vector convergence, strong operator convergence, uniform norm boundedness, core characterization, norm lower semicontinuity, and weak sequential precompactness when the limit space is separable.

**Literature-linked results**

- *theorem, exact match* — Subsequence inheritance, strong-weak inner-product limit calculus, norm lower semicontinuity, and weak sequential compactness along varying Hilbert spaces. (24 declarations; Kuwae & Shioya 2003)

**Sources**: [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Yosida 1965](https://doi.org/10.1007/978-3-642-52814-9), *Functional Analysis*; [Kuwae & Shioya 2003](https://doi.org/10.4310/cag.2003.v11.n4.a1), *Convergence of spectral structures: a functional analytic theory and its applications to spectral geometry*


### Mosco Convergence of Quadratic Forms on Varying Real Hilbert Spaces

`PaperLib.Analysis.Variational.VaryingMosco` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Variational/VaryingMosco.lean) · 13 public theorems · 20 definitions · 1,443 lines

This module defines Mosco convergence of sequences of closed nonnegative symmetric quadratic forms along Kuwae–Shioya converging sequences of real Hilbert spaces (`Variational.HilbertConvergence`), introduces Kolesnikov's core-convergence datum (`Variational.KolesnikovConvergence`) and the induced Hilbert-space convergence of the form spaces, proves the repaired Kolesnikov criterion for Mosco convergence (`Variational.mosco_of_kolesnikov`), and constructs two explicit counterexamples on `ℓ²(ℕ)` demonstrating sharpness of both the subsequence `H¹`-weak hypothesis and the need for `H¹`-weakness even when `H = H¹` with uniformly equivalent norms, under standard Lean axioms.

**Main declarations**

- `Variational.HilbertConvergence.TendstoMoscoForm`, `Variational.HilbertConvergence.tendstoMoscoForm_def`, `Variational.HilbertConvergence.tendstoMoscoForm_iff`, `Variational.HilbertConvergence.TendstoMoscoForm.subseq`, `Variational.HilbertConvergence.tendstoMoscoForm_iff_limsup_le`, `Variational.HilbertConvergence.ofLinearIsometry_tendstoWeak_iff`, `Variational.HilbertConvergence.ofLinearIsometry_tendstoMoscoForm_iff`: Mosco convergence of closed quadratic forms on varying Hilbert spaces, subsequence stability, `limsup` recovery characterization, and isometric specialization.
- `Variational.KolesnikovConvergence`, `Variational.KolesnikovConvergence.formSpaceHilbertConvergence`, `Variational.KolesnikovConvergence.TendstoStrong_formSpace_implies_H`, `Variational.KolesnikovConvergence.TendstoStrong_formSpace_tendsto_eval`: Kolesnikov's dense-form-core convergence datum, induced Hilbert convergence of form spaces `Q.FormSpace`, and compatibility of strong `H¹` convergence with `H`-strong convergence and form values.
- `Variational.mosco_of_kolesnikov`: Mosco convergence from `KolesnikovConvergence` together with `H¹`-weak precompactness along every strictly increasing subsequence of `H`-weakly convergent sequences with uniformly bounded form energies.
- `Variational.exists_fullSeq_kolesnikov_not_mosco`: explicit `ℓ²(ℕ)` counterexample satisfying both `KolesnikovConvergence` and the full-sequence `H¹`-weak hypothesis while failing Mosco convergence.
- `Variational.exists_kolesnikov_H_eq_H1_remark_counterexample`: explicit `ℓ²(ℕ)` counterexample with `D(ξ_n) = D(ξ) = ℓ²(ℕ)` and uniformly equivalent norms `‖u‖² ≤ ‖u‖² + ξ_n(u) ≤ 5 ‖u‖²` where `H`-weak convergence fails to imply `H¹`-weak convergence and Mosco I fails.

**Literature-linked results**

- *theorem, exact match* — Induced form-space Hilbert convergence, repaired Kolesnikov Mosco convergence criterion, and explicit counterexamples showing necessity of its hypotheses. (13 declarations; Kuwae & Shioya 2003; Kolesnikov 2006)

**Sources**: [Dal Maso 1993](https://doi.org/10.1007/978-1-4612-0327-8), *An Introduction to Gamma-Convergence*; [Fukushima, Oshima & Takeda 2010](https://doi.org/10.1515/9783110218091), *Dirichlet Forms and Symmetric Markov Processes*; [Kuwae & Shioya 2003](https://doi.org/10.4310/cag.2003.v11.n4.a1), *Convergence of spectral structures: a functional analytic theory and its applications to spectral geometry*; [Kolesnikov 2006](https://doi.org/10.1016/j.jfa.2005.06.002), *Mosco convergence of Dirichlet forms in infinite dimensions with changing reference measures*


### Weak-$^*$ Compactness on Finite-Measure Bochner Spaces and Hilbert Subsequences

`PaperLib.Analysis.Variational.WeakStarCompactness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Variational/WeakStarCompactness.lean) · 10 public theorems · 0 definitions · 581 lines

This module establishes sequential weak compactness for norm-bounded sequences in real Hilbert spaces, weak sequential closure of uniform almost-everywhere norm balls in `Lp E 2 μ`, the upgrade from weak `L²` convergence with a uniform `L^∞` bound to weak-$^*$ ($\sigma(L^\infty, L^1)$) convergence on finite-measure spaces, and sequential Banach–Alaoglu compactness for `L^∞(μ; E)` in both general Bochner and interval-integral forms.

**Main declarations**

- `TauCeti.exists_subseq_tendsto_toWeakSpace_of_bounded`: every norm-bounded sequence in a real Hilbert space admits a weakly convergent subsequence whose limit satisfies the same norm bound.
- `TauCeti.isClosed_setOf_ae_norm_le_Lp`, `TauCeti.convex_setOf_ae_norm_le_Lp`, and `TauCeti.ae_norm_le_of_tendsto_toWeakSpace_Lp`: norm closure, convexity, and weak sequential closure of uniform a.e.-norm balls in `Lp E 2 μ`.
- `TauCeti.tendsto_integral_inner_of_ae_norm_le_of_tendsto_toWeakSpace_Lp`: on a finite-measure space, weak `L²` convergence combined with a uniform a.e.-norm bound implies weak-$^*$ convergence against every Bochner-integrable test function.
- `TauCeti.exists_subseq_weakStar_of_ae_norm_le` and `TauCeti.exists_subseq_intervalIntegral_weakStar_of_ae_norm_le`: sequential Banach–Alaoglu extraction for uniformly a.e.-bounded measurable sequences on finite-measure spaces and on intervals `[a, b]`.
- `TauCeti.exists_active_weakStar_non_norm_convergent_Ioc`, `TauCeti.exists_L2_bounded_not_weakStar_convergent_Ioc`, and `TauCeti.exists_ae_bounded_not_memLp_and_no_weak_L2_subseq_real`: non-vacuity and sharpness witnesses on `Ioc (0 : ℝ) 1` and `(ℝ, volume)`.

**Literature-linked results**

- *theorem, close match* — Sequential weak compactness of bounded Hilbert sequences, weak L^2 closure of L^infty balls, sequential L^infty weak-* compactness, and non-equivalence witnesses. (10 declarations; Amir & Lindenstrauss 1968; Yosida 1965)

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Amir & Lindenstrauss 1968](https://doi.org/10.2307/1970554), *The Structure of Weakly Compact Sets in Banach Spaces*; [Yosida 1965](https://doi.org/10.1007/978-3-642-52814-9), *Functional Analysis*


### Weierstrass's Counterexample to the Naive Dirichlet Principle

`PaperLib.Analysis.Variational.WeierstrassCounterexample` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Variational/WeierstrassCounterexample.lean) · 44 public theorems · 5 definitions · 634 lines

Weierstrass's 1870 counterexample shows that a variational functional bounded below on `C¹([-1, 1])` with prescribed boundary values need not attain its infimum: the degenerate weighted energy `weierstrassEnergy u = ∫ x in (-1)..1, (x * u'(x)) ^ 2` is strictly positive whenever `a ≠ b`, yet the explicit smooth family `weierstrassApprox a b ε` sends the energy to `0` as `ε → 0⁺` while converging pointwise to a discontinuous step function. By contrast, the unweighted 1D Dirichlet energy `dirichletEnergy1D u = ∫ x in (-1)..1, u'(x) ^ 2` attains its unique minimum at `affineInterpolant a b`, with first variation governed by Euler–Lagrange integration by parts.

**Main declarations**

- `Variational.weierstrassEnergy`, `Variational.dirichletEnergy1D`, `Variational.IsWeierstrassAdmissible`, `Variational.affineInterpolant`, `Variational.weierstrassApprox`.
- `Variational.weierstrassEnergy_nonneg`, `Variational.dirichletEnergy1D_nonneg`, `Variational.weierstrassEnergy_pos_of_ne`.
- `Variational.contDiff_weierstrassApprox`, `Variational.isWeierstrassAdmissible_weierstrassApprox`, `Variational.hasDerivAt_weierstrassApprox`, `Variational.weierstrassEnergy_weierstrassApprox_le`, `Variational.tendsto_weierstrassEnergy_weierstrassApprox`, `Variational.tendsto_weierstrassApprox_of_neg`, `Variational.tendsto_weierstrassApprox_of_pos`.
- `Variational.sInf_weierstrassEnergy_eq_zero`, `Variational.not_exists_isMinOn_weierstrassEnergy`, `Variational.isMinOn_weierstrassEnergy_const`.
- `Variational.isWeierstrassAdmissible_affineInterpolant`, `Variational.dirichletEnergy1D_affineInterpolant`, `Variational.dirichletEnergy1D_eq_add_sub_affineInterpolant`, `Variational.dirichletEnergy1D_affineInterpolant_le`, `Variational.isMinOn_dirichletEnergy1D_affineInterpolant`, `Variational.dirichletEnergy1D_eq_affineInterpolant_iff`.
- `Variational.dirichletEnergy1D_add_smul`, `Variational.hasDerivAt_dirichletEnergy1D`, `Variational.integral_deriv_mul_deriv_eq_neg_integral_deriv_deriv_mul`, `Variational.hasDerivAt_dirichletEnergy1D_eq_neg_two_mul_integral_deriv_deriv`.
- `Variational.exists_weierstrassAdmissible_witnesses`, `Variational.weierstrass_counterexample_unit_step`, `Variational.weierstrass_sharpness_const_one`.

**Literature-linked results**

- *theorem, close match* — Strict positivity and zero infimum of the degenerate weighted energy integral (x u')^2, smooth minimizing step sequence, and affine Dirichlet comparison. (30 declarations; Giaquinta 1984; Dacorogna 1989)

**Sources**: [Giaquinta & Hildebrandt 2004](https://doi.org/10.1007/978-3-662-03278-7), *Calculus of Variations I*; [van Brunt 2004](https://doi.org/10.1007/b97436), *The Calculus of Variations*; [Giaquinta 1984](https://doi.org/10.1515/9781400881628), *Multiple Integrals in the Calculus of Variations and Nonlinear Elliptic Systems*; [Dacorogna 1989](https://doi.org/10.1007/978-3-642-51440-1), *Direct Methods in the Calculus of Variations*


### Yosida Approximation, Scalar Domination Transfer, and Interior Coercivity

`PaperLib.Analysis.Variational.YosidaDomination` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Variational/YosidaDomination.lean) · 53 public theorems · 3 definitions · 954 lines

Flags: 1 formalization caveat

On a real Hilbert space `H`, the Yosida approximation `yosidaApprox φ τ x = τ⁻¹ • (x - prox_{τ φ}(x))` of a proper, lower semicontinuous functional `φ : H → EReal` with convex real epigraph is the `τ⁻¹`-Lipschitz monotone gradient of the Moreau–Yosida envelope `moreauEnvelope φ τ`, taking values in `subdifferential (innerₗ H) φ (proximalMap φ τ x)` and dominated in norm by every subgradient at `x`.

**Main declarations**

- `TauCeti.yosidaApprox`, `TauCeti.yosidaApprox_def`, `TauCeti.yosidaApprox_apply`, `TauCeti.yosidaApprox_zero_param`: Hilbert-space Yosida approximation operator.
- `TauCeti.yosidaApprox_mem_subdifferential_proximalMap`, `TauCeti.norm_yosidaApprox_le_of_mem_subdifferential`, `TauCeti.norm_yosidaApprox_le_norm_minimalSubgradient`, `TauCeti.lipschitzWith_yosidaApprox`, `TauCeti.inner_yosidaApprox_sub_nonneg`, `TauCeti.monotone_proximalMap_real`, `TauCeti.monotone_yosidaApprox_real`, `TauCeti.hasDerivAt_moreauEnvelope_real`: subdifferential inclusion, norm domination, Lipschitz continuity, monotonicity, and scalar derivative identity.
- `TauCeti.moreauEnvelope_nonneg_of_nonneg`, `TauCeti.proximalMap_zero_of_nonneg`, `TauCeti.moreauEnvelope_zero_of_nonneg`, `TauCeti.yosidaApprox_zero_of_nonneg`, `TauCeti.inner_yosidaApprox_nonneg_of_nonneg`, `TauCeti.mul_yosidaApprox_nonneg_real`, `TauCeti.proximalMap_nonneg_and_le_of_nonneg`, `TauCeti.proximalMap_ge_and_nonpos_of_nonpos`: normalization and sign-preservation properties for nonnegative potentials vanishing at `0`.
- `TauCeti.abs_yosidaApprox_le_mul_add` and `TauCeti.abs_yosidaApprox_two_sided_bounds`: Colli–Fukao scalar Yosida domination transfer and two-sided equivalence transfer.
- `TauCeti.exists_pos_coercive_subdifferential_of_mem_interior`, `TauCeti.exists_pos_coercive_subdifferential_of_nonneg`, and `TauCeti.exists_pos_coercive_subdifferential_of_mem_interior_domSubdifferential`: Gilardi–Miranville–Schimperna interior coercivity for subdifferentials and Yosida approximations.
- `TauCeti.realPrimitive`, `TauCeti.realPrimitive_def`, `TauCeti.realPrimitive_zero`, `TauCeti.hasDerivAt_realPrimitive`, `TauCeti.abs_realPrimitive_le_of_lipschitzWith`, `TauCeti.abs_realPrimitive_le_of_lipschitzWith_young`, and `TauCeti.abs_realPrimitive_le_of_lipschitzWith_pos`: primitive of a Lipschitz map and quadratic growth bounds.
- `TauCeti.logDoubleWellPotential`, `TauCeti.isProper_zero_ereal`, `TauCeti.subdifferential_zero_ereal`, `TauCeti.isProper_quartic_ereal`, `TauCeti.subdifferential_quartic_ereal`, `TauCeti.zero_mem_interior_dom_erealIndicator_Icc`, `TauCeti.isProper_logDoubleWellPotential`, `TauCeti.lowerSemicontinuous_logDoubleWellPotential`, `TauCeti.convex_epigraph_logDoubleWellPotential`, `TauCeti.subdifferential_logDoubleWellPotential`, `TauCeti.exists_interior_dom_not_coercive_without_lower_bound`, and `TauCeti.exists_yosida_domination_failure_of_lt_one`: canonical double-well potentials and sharpness counterexamples.

**Literature-linked results**

- *theorem, close match* — Subdifferential inclusion and norm domination for Yosida approximations, Colli-Fukao two-sided domination transfer, interior coercivity, and double-well counterexamples. (30 declarations; Moreau 1965; Brezis 2010)

**Sources**: [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Barbu 2009](https://doi.org/10.1007/978-1-4419-5542-5), *Nonlinear Differential Equations of Monotone Types in Banach Spaces*; [Moreau 1965](https://doi.org/10.24033/bsmf.1625), *Proximité et dualité dans un espace hilbertien*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*


