# Planar Euler

Area `PaperLib.Analysis.PlanarEuler` of DeepMind's PaperLib: 12 modules, 484 public theorems, 85 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BiotSavartKernel` | 60 | Planar and Disk Newtonian Potentials, Biot–Savart Kernels, and Explicit Disk Integrals |
| `ClassicalFlowRegularity` | 17 | Classical Flow Regularity, Transport PDE, and Smooth Odd Step Vorticity |
| `DiskBiotSavart` | 63 | Biot–Savart operator on the tangent unit disk |
| `FlowTubeTopology` | 62 | Planar Flow-Tube Topology and Horizontal Slice Exit Measures |
| `KiselevSverakKernel` | 40 | Kiselev–Šverák key lemma and polar-sector integral bounds on the tangent disk |
| `OsgoodDiskFlow` | 48 | Log-Lipschitz Osgood Flow on Closed Balls and Super-Exponential ODE Barriers |
| `RegularizedFlow` | 23 | Smooth Regularization of Disk Biot–Savart Flows and Liouville Measure Preservation |
| `RotatingVortexPatch` | 82 | Steady Rotating Planar Euler Weak Solutions, Rankine Vortices, and Admissible Patches |
| `StripSobolevLower` | 22 | Supercritical Strip Sobolev and Gagliardo--Slobodeckij Lower Bounds |
| `VelocityRegularity` | 15 | Classical $C^1$ Velocity Regularity and Vorticity Recovery on the Unit Disk |
| `YudovichFlow` | 24 | Global Yudovich Flow Existence and Odd Half-Disk Symmetries on the Tangent Unit Disk |
| `YudovichUniqueness` | 28 | Yudovich Flow Definitions, Uniqueness, and Classical PDE Bridge on the Tangent Unit Disk |

### Planar and Disk Newtonian Potentials, Biot–Savart Kernels, and Explicit Disk Integrals

`PaperLib.Analysis.PlanarEuler.BiotSavartKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PlanarEuler/BiotSavartKernel.lean) · 60 public theorems · 6 definitions · 938 lines

Canonical complex identification of `EuclideanSpace ℝ (Fin 2)`, planar/disk Newtonian kernels, dihedral symmetry preservation for the disk Poisson operator, planar/disk Biot–Savart kernels with gradient identities and boundary tangency, and explicit unit-disk potential integrals.

**Public declarations** (extracted from source; the module docstring lists none)

`euclideanFinTwoEquivComplex`, `euclideanFinTwoEquivComplex_def`, `euclideanFinTwoEquivComplex_apply`, `euclideanFinTwoEquivComplex_symm_apply`, `norm_euclideanFinTwoEquivComplex`, `inner_euclideanFinTwoEquivComplex`, `euclideanFinTwoEquivComplex_rot2Dₗᵢ`, `euclideanFinTwoEquivComplex_rotQuarterFinTwoₗᵢ`, `euclideanFinTwoEquivComplex_reflectAxis1`, `measurePreserving_euclideanFinTwoEquivComplex`, `measurePreserving_euclideanFinTwoEquivComplex_symm`, `planarNewtonianKernelPos`, `planarNewtonianKernelPos_def`, `planarNewtonianKernelPos_apply`, `planarNewtonianKernelPos_eq_neg_tauCeti`, `planarNewtonianKernelPos_zero`, `planarNewtonianKernelPos_neg`, `planarNewtonianKernelPos_eq_of_norm_eq`, `planarNewtonianKernelPos_isometry`, `hasGradientAt_planarNewtonianKernelPos`, `gradient_planarNewtonianKernelPos`, `diskNewtonianKernel`, `diskNewtonianKernel_def`, `diskNewtonianKernel_apply`, `diskNewtonianKernel_zero`, `diskNewtonianKernel_symm`, `diskNewtonianKernel_linearIsometry`, `diskNewtonianKernel_rot2Dₗᵢ`, `diskNewtonianKernel_reflectAxis1`, `diskNewtonianKernel_denom_pos`, `diskNewtonianKernel_eq_neg_planarGreenKernel`, `diskNewtonianKernel_one_eq_neg_planarGreenKernel`, `diskPoissonOp`, `diskPoissonOp_def`, `diskPoissonOp_apply`, `diskPoissonOpOn`, `diskPoissonOpOn_def`, `diskPoissonOpOn_apply`, `diskPoissonOp_linearIsometry_eq`, `isDihedralSymmetricFun_diskPoissonOp` …

**Literature-linked results**

- *theorem, exact match* — Gradient identities, boundary tangency, explicit disk integral evaluations, and dihedral symmetry preservation for the Biot-Savart kernel. (60 declarations; Yudovich 1963; Kiselev & Šverák 2014)

**Sources**: [Majda & Bertozzi 2001](https://doi.org/10.1017/cbo9780511613203), *Vorticity and Incompressible Flow*; [Marchioro & Pulvirenti 1994](https://doi.org/10.1007/978-1-4612-4284-0), *Mathematical Theory of Incompressible Nonviscous Fluids*; [Yudovich 1963](https://doi.org/10.1016/0041-5553(63)90247-7), *Non-stationary flow of an ideal incompressible liquid*; [Kiselev & Šverák 2014](https://doi.org/10.4007/annals.2014.180.3.9), *Small scale creation for solutions of the incompressible two-dimensional Euler equation*


### Classical Flow Regularity, Transport PDE, and Smooth Odd Step Vorticity

`PaperLib.Analysis.PlanarEuler.ClassicalFlowRegularity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PlanarEuler/ClassicalFlowRegularity.lean) · 17 public theorems · 1 definitions · 842 lines

Open-disk $C^1$ differentiability of the global Osgood flow `osgoodBallFlow` (requiring $C^1$ regularity of the velocity field only on the open disk `diskUnit`, rather than up to the boundary `diskUnitClosed`), joint space-time differentiability of the inverse flow `(t, x) ↦ Φ t 0 x`, classical vorticity transport along characteristics, the coupled Biot–Savart Hölder-to-$C^1$ classical regularity upgrade on `diskUnit`, and the smooth odd step initial vorticity family `smoothOddStep`.

**Main declarations**

- `PlanarEuler.hasFDerivAt_osgoodBallFlow_diskUnit`: spatial Fréchet differentiability of `osgoodBallFlow` on `diskUnit` under open-disk $C^1$ hypotheses on the velocity field.
- `PlanarEuler.hasDerivAt_osgoodBallFlow_fst_diskUnit`: initial-time differentiability of `s ↦ osgoodBallFlow s t x` for `x ∈ diskUnit`.
- `PlanarEuler.hasFDerivAt_osgoodBallFlow_inv_joint`: joint space-time Fréchet differentiability of `(t, x) ↦ osgoodBallFlow t 0 x` at every `(t₀, x₀) ∈ ℝ × diskUnit`.
- `PlanarEuler.hasFDerivAt_comp_osgoodBallFlow_inv`, `PlanarEuler.transport_pde_of_comp_osgoodBallFlow_inv`: joint differentiability and exact classical transport PDE `∂ₜ ω + (Dₓ ω)(v) = 0` for advected profiles `ω t x = ω₀ (Φ t 0 x)`.
- `PlanarEuler.classical_transport_of_coupled_biotSavart_flow`: coupled Hölder-to-$C^1$ classical regularity upgrade for the Biot–Savart flow driven by a $C^1$ initial vorticity `ω₀`.
- `PlanarEuler.smoothOddStep`: smooth odd step profile `smoothTransition (z.re / c) - smoothTransition (-z.re / c)` with $C^\infty$ regularity, vertical-reflection oddness, exact $L^\infty(D)$ norm `1`, and `2 * c` defect measure bound on `diskUnitRight`.

**Literature-linked results**

- *theorem, exact match* — Open-disk C¹ differentiability and joint space-time regularity of the global Osgood flow map and vorticity transport PDE. (17 declarations; Yudovich 1963; Kiselev & Šverák 2014)

**Sources**: [Marchioro & Pulvirenti 1994](https://doi.org/10.1007/978-1-4612-4284-0), *Mathematical Theory of Incompressible Nonviscous Fluids*; [Majda & Bertozzi 2001](https://doi.org/10.1017/cbo9780511613203), *Vorticity and Incompressible Flow*; [Yudovich 1963](https://doi.org/10.1016/0041-5553(63)90247-7), *Non-stationary flow of an ideal incompressible liquid*; [Kiselev & Šverák 2014](https://doi.org/10.4007/annals.2014.180.3.9), *Small scale creation for solutions of the incompressible two-dimensional Euler equation*


### Biot–Savart operator on the tangent unit disk

`PaperLib.Analysis.PlanarEuler.DiskBiotSavart` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PlanarEuler/DiskBiotSavart.lean) · 63 public theorems · 11 definitions · 1,001 lines

Dirichlet Green function, Biot–Savart kernel, and Biot–Savart velocity operator on the open unit disk `D = B₁(i) ⊂ ℂ` tangent to the real axis at `0`, with vertical reflection symmetry, exact boundary tangency, uniform `L^∞` velocity bound, and log-Lipschitz regularity in both arguments.

**Main declarations**

- `PlanarEuler.diskUnit`, `PlanarEuler.diskUnitClosed`, `PlanarEuler.diskUnitRight`, `PlanarEuler.diskUnitLeft`, `PlanarEuler.reflectVert`, `PlanarEuler.kelvinReflect`: domain, half-disks, vertical reflection, and Kelvin inversion.
- `PlanarEuler.diskGreen`, `PlanarEuler.diskGreen_eq_kelvin`, `PlanarEuler.diskGreen_eq_neg_planarGreenKernelDisk`: Dirichlet Green function and `TauCeti` bridge.
- `PlanarEuler.diskBiotSavartKernel`, `PlanarEuler.diskBiotSavartFoldedKernel`, `PlanarEuler.diskBiotSavart`: Biot–Savart kernel, folded kernel on `D⁺`, and velocity operator.
- `PlanarEuler.inner_diskBiotSavartKernel_boundary`, `PlanarEuler.inner_diskBiotSavart_boundary`, `PlanarEuler.diskBiotSavart_reflectVert`, `PlanarEuler.diskBiotSavart_re_eq_zero`, `PlanarEuler.diskBiotSavart_eq_folded`: boundary tangency and odd-vorticity symmetries.
- `PlanarEuler.norm_diskBiotSavart_le`, `PlanarEuler.norm_diskBiotSavart_sub_le`, `PlanarEuler.continuousOn_diskBiotSavart`, `PlanarEuler.integral_norm_diskBiotSavartKernel_sub_snd_le`: uniform bound and log-Lipschitz estimates in both kernel arguments.

**Literature-linked results**

- *theorem, exact match* — Vertical reflection symmetry, exact boundary tangency, uniform L^∞ velocity bound, and log-Lipschitz regularity of diskBiotSavart. (63 declarations; Kiselev & Šverák 2014; Yudovich 1963)

**Sources**: [Marchioro & Pulvirenti 1994](https://doi.org/10.1007/978-1-4612-4284-0), *Mathematical Theory of Incompressible Nonviscous Fluids*; [Majda & Bertozzi 2001](https://doi.org/10.1017/cbo9780511613203), *Vorticity and Incompressible Flow*; [Kiselev & Šverák 2014](https://doi.org/10.4007/annals.2014.180.3.9), *Small scale creation for solutions of the incompressible two-dimensional Euler equation*; [Yudovich 1963](https://doi.org/10.1016/0041-5553(63)90247-7), *Non-stationary flow of an ideal incompressible liquid*


### Planar Flow-Tube Topology and Horizontal Slice Exit Measures

`PaperLib.Analysis.PlanarEuler.FlowTubeTopology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PlanarEuler/FlowTubeTopology.lean) · 62 public theorems · 11 definitions · 1,042 lines

Flags: 1 formalization caveat

Planar flow-tube boundary localization and horizontal-slice measure machinery on $D^+ = \{z \in B(i, 1) \mid \mathrm{Re}\, z > 0\} \subset \mathbb{C}$, parameterized by arbitrary scales $0 < r < \delta \le 1/2$: corner-box geometry (`cornerBox`, `openSquare`, `closedSquare`, `cornerArcBottom`, `cornerEdgeRight`, `cornerEdgeTop`, `cornerEdgeLeft`, `frontier_cornerBox_subset`, `volume_cornerBox_lt`), half-disk flows and non-exiting flow tubes (`IsHalfDiskFlow`, `nonExitingTube`, `isOpen_nonExitingTube`, `volume_nonExitingTube_lt`), boundary localization and segment classification (`frontier_nonExitingTube_subset`, `image_cornerEdgeTop_inter_closure_nonExitingTube_eq_empty`, `image_cornerArcBottom_subset`, `axis_segment_subset_image_cornerEdgeLeft`, `exists_rightHalfBall_subset_nonExitingTube`, `frontier_nonExitingTube_diff_subset`), horizontal slice exit and Fubini–Markov bounds (`sliceExit`, `sliceExit_mem_frontier`, `lowerSemicontinuousOn_sliceExit`, `lintegral_sliceExit_le_volume`, `measure_sliceExit_lt_ge`, `sliceExit_mem_image_cornerEdgeRight`), and non-vacuity / sharpness witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`cornerBox`, `cornerBox_def`, `mem_cornerBox`, `openSquare`, `openSquare_def`, `mem_openSquare`, `closedSquare`, `closedSquare_def`, `mem_closedSquare`, `cornerArcBottom`, `cornerArcBottom_def`, `mem_cornerArcBottom`, `cornerEdgeRight`, `cornerEdgeRight_def`, `mem_cornerEdgeRight`, `cornerEdgeTop`, `cornerEdgeTop_def`, `mem_cornerEdgeTop`, `cornerEdgeLeft`, `cornerEdgeLeft_def`, `mem_cornerEdgeLeft`, `one_sub_sqrt_le_sq`, `one_sub_sqrt_le_self`, `isOpen_openSquare`, `isOpen_cornerBox`, `isClosed_closedSquare`, `isClosed_cornerArcBottom`, `cornerBox_subset_openSquare`, `openSquare_subset_closedSquare`, `closure_openSquare_subset`, `closure_cornerBox_subset`, `frontier_cornerBox_subset`, `volume_openSquare`, `volume_cornerBox_lt`, `IsHalfDiskFlow`, `isHalfDiskFlow_iff`, `nonExitingTube`, `nonExitingTube_def`, `mem_nonExitingTube`, `nonExitingTube_subset_openSquare` …

**Literature-linked results**

- *theorem, exact match* — Topological boundary localization and horizontal-slice measure bounds for flow tubes in the Kiselev-Šverák double-exponential growth mechanism. (62 declarations; Kiselev & Šverák 2014)

**Sources**: [Majda & Bertozzi 2001](https://doi.org/10.1017/cbo9780511613203), *Vorticity and Incompressible Flow*; [Marchioro & Pulvirenti 1994](https://doi.org/10.1007/978-1-4612-4284-0), *Mathematical Theory of Incompressible Nonviscous Fluids*; [Kiselev & Šverák 2014](https://doi.org/10.4007/annals.2014.180.3.9), *Small scale creation for solutions of the incompressible two-dimensional Euler equation*


### Kiselev–Šverák key lemma and polar-sector integral bounds on the tangent disk

`PaperLib.Analysis.PlanarEuler.KiselevSverakKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PlanarEuler/KiselevSverakKernel.lean) · 40 public theorems · 10 definitions · 1,498 lines

Unconditional, pure-proof under standard Lean axioms of the Kiselev–Šverák key lemma decomposing the Biot–Savart velocity on `D = B₁(i)` for odd bounded vorticity into the leading hyperbolic saddle integral over `Q(x) = D⁺ ∩ ([x₁, ∞) × [x₂, ∞))` plus a uniformly bounded remainder on each sector `D₁^γ` and `D₂^γ`, together with polar-sector integrals, logarithmic upper bounds, and measure-defect bounds.

**Main declarations**

- `PlanarEuler.sectorX1`, `PlanarEuler.sectorX2`, `PlanarEuler.upperRightQuad`, `PlanarEuler.polarSector`, `PlanarEuler.ksIntegrand`, `PlanarEuler.ksMainIntegral`, `PlanarEuler.halfPlaneKernel`, `PlanarEuler.halfPlaneFoldedKernel`, `PlanarEuler.ksErrorConst`.
- `PlanarEuler.diskBiotSavartKernel_sub_halfPlaneKernel`, `PlanarEuler.diskBiotSavartFoldedKernel_sub_halfPlaneFoldedKernel`, `PlanarEuler.halfPlaneFoldedKernel_re`, `PlanarEuler.halfPlaneFoldedKernel_im`.
- `PlanarEuler.kiselev_sverak_u1`, `PlanarEuler.kiselev_sverak_u1_exists`, `PlanarEuler.kiselev_sverak_u2`, `PlanarEuler.kiselev_sverak_u2_exists`.
- `PlanarEuler.integral_ksIntegrand_upperRightQuad_le`, `PlanarEuler.abs_diskBiotSavart_re_le_log`.
- `PlanarEuler.ksIntegrand_polar_sector_integral`, `PlanarEuler.integral_ksIntegrand_sector_pi_div_six_pi_div_three`, `PlanarEuler.integral_ksIntegrand_sector_pi_div_six_pi_div_four`, `PlanarEuler.integral_ksIntegrand_wedge_ge`, `PlanarEuler.integral_ksIntegrand_rect_le`, `PlanarEuler.ksMainIntegral_ge_of_measure_defect`.

**Literature-linked results**

- *theorem, exact match* — Kiselev-Šverák key lemma decomposing the disk Biot-Savart velocity for odd bounded vorticity into the leading hyperbolic saddle integral plus controlled error. (40 declarations; Kiselev & Šverák 2014; Elgindi & Jeong 2019)

**Sources**: [Majda & Bertozzi 2001](https://doi.org/10.1017/cbo9780511613203), *Vorticity and Incompressible Flow*; [Marchioro & Pulvirenti 1994](https://doi.org/10.1007/978-1-4612-4284-0), *Mathematical Theory of Incompressible Nonviscous Fluids*; [Kiselev & Šverák 2014](https://doi.org/10.4007/annals.2014.180.3.9), *Small scale creation for solutions of the incompressible two-dimensional Euler equation*; [Elgindi & Jeong 2019](https://doi.org/10.1002/cpa.21829), *Symmetries and Critical Phenomena in Fluids*


### Log-Lipschitz Osgood Flow on Closed Balls and Super-Exponential ODE Barriers

`PaperLib.Analysis.PlanarEuler.OsgoodDiskFlow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PlanarEuler/OsgoodDiskFlow.lean) · 48 public theorems · 5 definitions · 1,001 lines

Flags: 1 formalization caveat

Reusable non-Lipschitz ODE theory on closed balls in proper real inner product spaces:

1. $C^1$ concave log-Lipschitz Osgood modulus (`PlanarEuler.logLipModulus`) with Bihari–LaSalle Hölder and uniform smallness bounds.
2. Global Osgood flow on `Metric.closedBall c R` (`0 < R`) via radial extension (`PlanarEuler.ballRadialExt`), invariance of `closedBall c R`, `ball c R`, and `sphere c R`, semigroup law, homeomorphisms (`PlanarEuler.osgoodBallFlowHomeomorph`), spatial Hölder modulus, joint continuity, and uniform stability (`PlanarEuler.tendstoUniformlyOn_osgoodBallFlow`).
3. 1D ODE comparison (`PlanarEuler.le_of_deriv_le_of_logLip`), exact affine Grönwall (`PlanarEuler.le_affine_gronwall`), super-exponential barriers, and sharpness witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`logLipModulus`, `logLipModulus_def`, `logLipModulus_of_nonpos`, `logLipModulus_of_pos_le_one`, `logLipModulus_of_one_lt`, `logLipModulus_zero`, `logLipModulus_one`, `logLipModulus_pos`, `logLipModulus_nonneg`, `hasDerivAt_logLipModulus`, `continuous_logLipModulus`, `continuousOn_logLipModulus`, `monotoneOn_logLipModulus`, `concaveOn_logLipModulus`, `mul_two_sub_log_min_le_logLipModulus`, `logLipModulus_le_mul_two_sub_log_min`, `logLipModulus_mul_le`, `isOsgoodModulus_logLipModulus`, `holder_bound_of_le_add_integral_logLipModulus`, `tendsto_zero_of_le_add_integral_logLipModulus`, `ballRadialExt`, `ballRadialExt_def`, `ballRadialExt_of_mem_closedBall`, `continuous_uncurry_ballRadialExt`, `ballRadialExt_logLip`, `inner_ballRadialExt_eq_zero_of_le_norm`, `eq_of_hasDerivAt_closedBall`, `mem_sphere_of_hasDerivAt_closedBall`, `tendstoUniformlyOn_osgoodBallFlow`, `exists_unique_osgoodBallTrajectory`, `osgoodBallFlow`, `osgoodBallFlow_self`, `osgoodBallFlow_mem_closedBall`, `osgoodBallFlow_hasDerivAt`, `osgoodBallFlow_eq_of_hasDerivAt`, `osgoodBallFlow_comp`, `osgoodBallFlow_mem_sphere`, `osgoodBallFlow_mem_ball`, `norm_osgoodBallFlow_sub_le`, `continuousOn_osgoodBallFlow` …

**Literature-linked results**

- *theorem, exact match* — Bihari-LaSalle Hölder continuity bounds, global existence/uniqueness of log-Lipschitz flows, and super-exponential ODE barriers. (48 declarations; Osgood 1898; Bihari 1956; Yudovich 1963)

**Sources**: [Hartman 2002](https://doi.org/10.1137/1.9780898719222), *Ordinary Differential Equations*; [Marchioro & Pulvirenti 1994](https://doi.org/10.1007/978-1-4612-4284-0), *Mathematical Theory of Incompressible Nonviscous Fluids*; [Bahouri, Chemin & Danchin 2011](https://doi.org/10.1007/978-3-642-16830-7), *Fourier Analysis and Nonlinear Partial Differential Equations*; [Osgood 1898](https://doi.org/10.1007/bf01707876), *Beweis der Existenz einer Lösung der Differentialgleichung dy/dx = f(x, y) ohne Hinzunahme der Cauchy-Lipschitz'schen Bedingung*; [Bihari 1956](https://doi.org/10.1007/bf02022967), *A generalization of a lemma of bellman and its application to uniqueness problems of differential equations*; [Yudovich 1963](https://doi.org/10.1016/0041-5553(63)90247-7), *Non-stationary flow of an ideal incompressible liquid*


### Smooth Regularization of Disk Biot–Savart Flows and Liouville Measure Preservation

`PaperLib.Analysis.PlanarEuler.RegularizedFlow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PlanarEuler/RegularizedFlow.lean) · 23 public theorems · 10 definitions · 1,499 lines

Develops the Dirichlet Biot–Savart kernel and its smooth $\varepsilon$-regularization on arbitrary planar disks `Metric.ball c R ⊂ ℂ` (`0 < R`), together with Liouville measure preservation under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Regularized Biot–Savart kernel and operator on `Metric.ball c R`**: `ballBiotSavartKernel`, `ballBiotSavart`, `diskBiotSavartKernelReg`, and `diskBiotSavartReg`, with $C^\infty$ spatial smoothness, $O(\varepsilon^{-1})$ kernel bounds, $O(\varepsilon^{-2})$ gradient bounds, exact classical divergence-freeness (`IsClassicalDivergenceFreeOn`), exact boundary tangency on `Metric.sphere c R`, differentiation under the integral sign for bounded `AEStronglyMeasurable` vorticities, and uniform $O(M \varepsilon)$ convergence on `Metric.closedBall c R`.
2. **Liouville theorem for $C^1$ divergence-free Osgood flows**: global Borel measurability (`measurable_osgoodBallFlow`), spatial Fréchet differentiability via `linearPropagator` (`hasFDerivAt_osgoodBallFlow`), and `MeasurePreserving` on `volume.restrict (Metric.ball c R)` (`measurePreserving_osgoodBallFlow_of_isClassicalDivergenceFreeOn`).
3. **Uniform limits of measure-preserving homeomorphisms and Biot–Savart Liouville theorem**: `measurePreserving_of_tendstoUniformlyOn_homeomorph` and `measurePreserving_osgoodBallFlow_ballBiotSavart` via Bernstein time-mollification and smooth $\varepsilon$-regularization.

**Main declarations**

- `PaperLib.Analysis.PlanarEuler.ballBiotSavartKernel`, `PaperLib.Analysis.PlanarEuler.ballBiotSavart`, `PaperLib.Analysis.PlanarEuler.diskBiotSavartKernelReg`, `PaperLib.Analysis.PlanarEuler.diskBiotSavartReg`: unregularized and $\varepsilon$-regularized Dirichlet Biot–Savart kernels and velocity operators on `Metric.ball c R`.
- `PaperLib.Analysis.PlanarEuler.contDiff_diskBiotSavartKernelReg`, `PaperLib.Analysis.PlanarEuler.norm_diskBiotSavartKernelReg_le`, `PaperLib.Analysis.PlanarEuler.norm_fderiv_diskBiotSavartKernelReg_le`, `PaperLib.Analysis.PlanarEuler.isClassicalDivergenceFreeOn_diskBiotSavartKernelReg`, `PaperLib.Analysis.PlanarEuler.inner_diskBiotSavartKernelReg_boundary`, `PaperLib.Analysis.PlanarEuler.norm_diskBiotSavartKernelReg_sub_le`: regularized kernel regularity, incompressibility, boundary tangency, and pointwise convergence.
- `PaperLib.Analysis.PlanarEuler.hasFDerivAt_diskBiotSavartReg`, `PaperLib.Analysis.PlanarEuler.contDiff_diskBiotSavartReg`, `PaperLib.Analysis.PlanarEuler.norm_fderiv_diskBiotSavartReg_le`, `PaperLib.Analysis.PlanarEuler.isClassicalDivergenceFreeOn_diskBiotSavartReg`, `PaperLib.Analysis.PlanarEuler.inner_diskBiotSavartReg_boundary`, `PaperLib.Analysis.PlanarEuler.norm_diskBiotSavartReg_sub_le`: regularized operator properties for bounded `AEStronglyMeasurable` vorticities.
- `PaperLib.Analysis.PlanarEuler.measurable_osgoodBallFlow`, `PaperLib.Analysis.PlanarEuler.hasFDerivAt_osgoodBallFlow`, `PaperLib.Analysis.PlanarEuler.measurePreserving_osgoodBallFlow_of_isClassicalDivergenceFreeOn`, `PaperLib.Analysis.PlanarEuler.measurePreserving_of_tendstoUniformlyOn_homeomorph`, `PaperLib.Analysis.PlanarEuler.measurePreserving_osgoodBallFlow_ballBiotSavart`: Liouville measure preservation for $C^1$ divergence-free and unregularized Biot–Savart Osgood flows.

**Literature-linked results**

- *theorem, exact match* — Smooth regularization bounds, variational Fréchet differentiability, and Liouville measure preservation on arbitrary planar disks for bounded AEStronglyMeasurable Biot-Savart fields. (23 declarations; Yudovich 1963; DiPerna & Lions 1989)

**Sources**: [Marchioro & Pulvirenti 1994](https://doi.org/10.1007/978-1-4612-4284-0), *Mathematical Theory of Incompressible Nonviscous Fluids*; [Majda & Bertozzi 2001](https://doi.org/10.1017/cbo9780511613203), *Vorticity and Incompressible Flow*; [Yudovich 1963](https://doi.org/10.1016/0041-5553(63)90247-7), *Non-stationary flow of an ideal incompressible liquid*; [DiPerna & Lions 1989](https://doi.org/10.1007/bf01393835), *Ordinary differential equations, transport theory and Sobolev spaces*


### Steady Rotating Planar Euler Weak Solutions, Rankine Vortices, and Admissible Patches

`PaperLib.Analysis.PlanarEuler.RotatingVortexPatch` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PlanarEuler/RotatingVortexPatch.lean) · 82 public theorems · 14 definitions · 1,327 lines

Reusable planar Euler domain geometry, within-domain perpendicular gradient operator, $C^{1,1}$ boundary normal bridges, closed dihedral-symmetric subspaces of Hölder and log-Lipschitz function spaces, steady rotating weak solutions (`IsSteadyRotatingEulerWeakSol`), the explicit Rankine vortex family, and nondegenerate admissible steady rotating vortex patches (`IsAdmissibleRotatingVortexPatch`).

**Public declarations** (extracted from source; the module docstring lists none)

`gradientWithin_eq_gradient_of_mem_nhds`, `gradientWithin_eq_gradient_of_isOpen`, `gradientWithin_eq_of_hasFDerivWithinAt`, `perpGradWithin`, `perpGradWithin_def`, `perpGradWithin_apply_zero`, `perpGradWithin_apply_one`, `perpGradWithin_univ`, `perpGradWithin_eq_perpGrad2D_of_mem_nhds`, `perpGradWithin_eq_perpGrad2D_of_isOpen`, `inner_perpGradWithin_self`, `inner_gradientWithin_perpGradWithin_self`, `fluidOpenDomain`, `fluidOpenDomain_def`, `fluidOpenDomain_top`, `fluidOpenDomain_coe`, `fluidClosedDomain`, `fluidClosedDomain_def`, `fluidClosedDomain_top`, `fluidClosedDomain_coe`, `fluidBoundary`, `fluidBoundary_def`, `fluidBoundary_top`, `fluidBoundary_coe`, `isOpen_fluidOpenDomain`, `isClosed_fluidClosedDomain`, `fluidOpenDomain_subset_fluidClosedDomain`, `closure_fluidOpenDomain`, `frontier_fluidOpenDomain`, `measurableSet_fluidOpenDomain`, `measurableSet_fluidClosedDomain`, `volume_fluidClosedDomain_diff_fluidOpenDomain`, `measure_restrict_fluidClosedDomain`, `hasDihedralSymmetry_fluidOpenDomain`, `hasDihedralSymmetry_fluidClosedDomain`, `isLocalDefiningFun_neg_of_hasCkHolderDefiningBoundary`, `hasSmoothBoundary_of_hasCkHolderDefiningBoundary`, `boundaryOuterNormal_eq_neg_inwardUnitNormal`, `continuousOn_boundaryOuterNormal_of_hasCkHolderDefiningBoundary`, `norm_boundaryOuterNormal_of_hasCkHolderDefiningBoundary` …

**Literature-linked results**

- *theorem, exact match* — Boundary-normal bridges, Rankine vortex exact-solution verification, and weak-solution characterizations for admissible rotating vortex patches. (82 declarations; Burbea 1982; Hmidi, Mateu & Verdera 2013; Bertozzi & Constantin 1993; Chemin 1993)

**Sources**: [Majda & Bertozzi 2001](https://doi.org/10.1017/cbo9780511613203), *Vorticity and Incompressible Flow*; [Marchioro & Pulvirenti 1994](https://doi.org/10.1007/978-1-4612-4284-0), *Mathematical Theory of Incompressible Nonviscous Fluids*; [Burbea 1982](https://doi.org/10.1007/bf02281165), *Motions of vortex patches*; [Hmidi, Mateu & Verdera 2013](https://doi.org/10.1007/s00205-013-0618-8), *Boundary Regularity of Rotating Vortex Patches*; [Bertozzi & Constantin 1993](https://doi.org/10.1007/bf02097055), *Global regularity for vortex patches*; [Chemin 1993](https://doi.org/10.24033/asens.1679), *Persistance de structures géométriques dans les fluides incompressibles bidimensionnels*


### Supercritical Strip Sobolev and Gagliardo--Slobodeckij Lower Bounds

`PaperLib.Analysis.PlanarEuler.StripSobolevLower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PlanarEuler/StripSobolevLower.lean) · 22 public theorems · 5 definitions · 1,499 lines

Reusable supercritical Sobolev--Slobodeckij ($s p > 1$) lower bounds for real-valued functions on planar domains separating two level sets by an arbitrary threshold $m > 0$ along horizontal slices of an axis-aligned strip rectangle $R = [a_1, a_2] \times [\delta_1, \delta_2] \subset \mathbb{C}$.

**Main declarations**

- `PaperLib.Analysis.Sobolev.stripRect`, `stripRect_subset_ball`, `gagliardoSeminorm_mono_set`: planar strip rectangle geometry and domain monotonicity of `MeasureTheory.gagliardoSeminorm`.
- `osc_le_mul_gagliardoSeminorm_Icc`, `lintegral_horizontal_gagliardo_le`: 1D supercritical oscillation estimate on $[a, b]$ and 2D-to-1D horizontal slice Gagliardo inequality.
- `strip_gagliardoSeminorm_lower`, `holder_diffQuotient_lower`: 2D supercritical $W^{s,p}$ ($s p > 1$) and Hölder ($p = \infty$) level-set separation lower bounds for threshold $m > 0$.
- `strip_W1p_grad_lower`, `strip_W1infty_grad_lower`, `strip_W21_grad_lower`, `stripW1AddSigmaPConst`, `strip_W1_add_sigma_p_lower`: integer-order and $W^{1+\sigma, p}$ bounds.
- `strip_Wkp_norm_lower`, `strip_W1p_norm_lower`: norm lower-bound bridges to `TauCeti.Wkp`/`W1p`.
- `ramp1D`, `ramp2D`, `integral_abs_deriv_ramp1D`: critical-borderline ($s p = 1$) sharpness.

**Literature-linked results**

- *theorem, exact match* — Supercritical Sobolev and Gagliardo-Slobodeckij lower bounds for functions separating two level sets across horizontal slices of a planar strip. (22 declarations; Di Nezza, Palatucci & Valdinoci 2011; Kiselev & Šverák 2014)

**Sources**: [Maz'ya 2011](https://doi.org/10.1007/978-3-642-15564-2), *Sobolev Spaces*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Di Nezza, Palatucci & Valdinoci 2011](https://doi.org/10.1016/j.bulsci.2011.12.004), *Hitchhiker's guide to the fractional Sobolev spaces*; [Kiselev & Šverák 2014](https://doi.org/10.4007/annals.2014.180.3.9), *Small scale creation for solutions of the incompressible two-dimensional Euler equation*


### Classical $C^1$ Velocity Regularity and Vorticity Recovery on the Unit Disk

`PaperLib.Analysis.PlanarEuler.VelocityRegularity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PlanarEuler/VelocityRegularity.lean) · 15 public theorems · 9 definitions · 1,257 lines

Classical $C^1$ regularity, exact incompressibility (`TauCeti.PDE.IsClassicalDivergenceFreeOn`), exact vorticity recovery (`-planarCurl u = ω`), and joint space-time continuity of `fderiv ℝ (diskBiotSavart (ω t)) x` for bounded locally Hölder continuous vorticities on `diskUnit = B₁(i) ⊂ ℂ`.

**Main declarations**

- `PlanarEuler.planarCurl`, `PlanarEuler.pointwiseDiv_eq_re_add_im`, `PlanarEuler.planarCurl_rot_mul_const`: planar curl `∇ × u = ∂₁ u₂ - ∂₂ u₁` and divergence bridge.
- `PlanarEuler.integral_inv_star_sub_ball`, `PlanarEuler.integral_directKernel_ball`: exact Gauss–Newton disk potential identity `∫ y in ball x₀ r, (star (x - y))⁻¹ = π * (x - x₀)`.
- `PlanarEuler.diskBiotSavartDeriv`, `PlanarEuler.hasFDerivAt_diskBiotSavart_of_holder`: explicit singular-integral Fréchet derivative, `div u = 0`, and `-planarCurl u = ω`.
- `PlanarEuler.continuousOn_fderiv_diskBiotSavart_time`, `PlanarEuler.contDiffOn_one_diskBiotSavart_of_locallyHolder`: joint space-time Jacobian continuity and global $C^1$ regularity on `diskUnit`.

**Literature-linked results**

- *theorem, exact match* — Classical C¹ regularity, exact incompressibility, vorticity recovery (-curl u = ω), and joint space-time continuity of fderiv(diskBiotSavart ω). (15 declarations; Yudovich 1963; Bertozzi & Constantin 1993; Kiselev & Šverák 2014)

**Sources**: [Majda & Bertozzi 2001](https://doi.org/10.1017/cbo9780511613203), *Vorticity and Incompressible Flow*; [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Yudovich 1963](https://doi.org/10.1016/0041-5553(63)90247-7), *Non-stationary flow of an ideal incompressible liquid*; [Bertozzi & Constantin 1993](https://doi.org/10.1007/bf02097055), *Global regularity for vortex patches*; [Kiselev & Šverák 2014](https://doi.org/10.4007/annals.2014.180.3.9), *Small scale creation for solutions of the incompressible two-dimensional Euler equation*


### Global Yudovich Flow Existence and Odd Half-Disk Symmetries on the Tangent Unit Disk

`PaperLib.Analysis.PlanarEuler.YudovichFlow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PlanarEuler/YudovichFlow.lean) · 24 public theorems · 1 definitions · 869 lines

Global existence via Marchioro–Pulvirenti Picard iteration, interior/boundary invariance, vertical reflection equivariance, half-disk flow structure, vorticity positivity and sublevel-set area preservation, and non-vacuity witnesses for 2D incompressible Euler vorticity flows on `diskUnit = Metric.ball Complex.I 1`.

**Main declarations**

- `PlanarEuler.exists_yudovichDiskFlow_of_bounded`, `PlanarEuler.exists_yudovichDiskFlow`: global existence of the Lagrangian Yudovich flow via Marchioro–Pulvirenti Picard iteration.
- `PlanarEuler.IsYudovichDiskFlow.mem_sphere`, `PlanarEuler.IsYudovichDiskFlow.mem_diskUnit`: boundary and interior disk invariance of any Yudovich flow.
- `PlanarEuler.IsYudovichDiskFlow.reflectVert_comm`, `PlanarEuler.IsYudovichDiskFlow.vorticity_reflectVert`, `PlanarEuler.IsYudovichDiskFlow.vorticity_axis_eq_zero`, `PlanarEuler.IsYudovichDiskFlow.re_eq_zero`, `PlanarEuler.IsYudovichDiskFlow.map_zero`, `PlanarEuler.IsYudovichDiskFlow.re_pos_iff`, `PlanarEuler.IsYudovichDiskFlow.mapsTo_diskUnitRight`, `PlanarEuler.IsYudovichDiskFlow.isHalfDiskFlow`, `PlanarEuler.IsYudovichDiskFlow.vorticity_nonneg_of_nonneg`, `PlanarEuler.IsYudovichDiskFlow.volume_sublevel_diskUnitRight`: oddness, axis/origin/half-disk invariance, `PlanarEuler.IsHalfDiskFlow` structure, and area-preserving transport.
- `PlanarEuler.IsClassicalDiskEulerVorticity.vorticity_reflectVert`, `PlanarEuler.IsClassicalDiskEulerVorticity.axis_eq_zero`, `PlanarEuler.IsClassicalDiskEulerVorticity.nonneg_diskUnitRight`, `PlanarEuler.IsClassicalDiskEulerVorticity.volume_sublevel_diskUnitRight`, `PlanarEuler.IsClassicalDiskEulerVorticity.exists_halfDiskFlow`: odd classical Euler corollaries.
- `PlanarEuler.isClassicalDiskEulerVorticity_zero`, `PlanarEuler.not_isClassicalDiskEulerVorticity_time`, `PlanarEuler.isYudovichDiskFlow_zero`, `PlanarEuler.not_isYudovichDiskFlow_const_zero`, `PlanarEuler.exists_nontrivial_yudovichDiskFlow`: positive, negative, and active witnesses.

**Literature-linked results**

- *theorem, exact match* — Global Yudovich flow existence on the tangent unit disk, odd half-disk reflection equivariance, vorticity positivity, and sublevel area preservation. (24 declarations; Yudovich 1963; Kiselev & Šverák 2014)

**Sources**: [Marchioro & Pulvirenti 1994](https://doi.org/10.1007/978-1-4612-4284-0), *Mathematical Theory of Incompressible Nonviscous Fluids*; [Majda & Bertozzi 2001](https://doi.org/10.1017/cbo9780511613203), *Vorticity and Incompressible Flow*; [Yudovich 1963](https://doi.org/10.1016/0041-5553(63)90247-7), *Non-stationary flow of an ideal incompressible liquid*; [Kiselev & Šverák 2014](https://doi.org/10.4007/annals.2014.180.3.9), *Small scale creation for solutions of the incompressible two-dimensional Euler equation*


### Yudovich Flow Definitions, Uniqueness, and Classical PDE Bridge on the Tangent Unit Disk

`PaperLib.Analysis.PlanarEuler.YudovichUniqueness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PlanarEuler/YudovichUniqueness.lean) · 28 public theorems · 2 definitions · 1,153 lines

Canonical solution predicates, Lagrangian transport, $L^1$–Osgood–Jensen uniqueness estimates, and global uniqueness for 2D incompressible Euler vorticity solutions on the tangent unit disk `diskUnit = Metric.ball Complex.I 1`.

**Main declarations**

- `PlanarEuler.IsClassicalDiskEulerVorticity`: classical vorticity PDE solution predicate on `diskUnit × (0, ∞)` with Biot–Savart velocity `diskBiotSavart (ω t)`.
- `PlanarEuler.IsYudovichDiskFlow`: coupled measure-preserving Lagrangian Yudovich flow predicate on `[0, ∞) × [0, ∞) × diskUnitClosed`.
- `PlanarEuler.IsYudovichDiskFlow.comp`, `PlanarEuler.IsYudovichDiskFlow.bijOn_diskUnitClosed`, `PlanarEuler.IsYudovichDiskFlow.diskBiotSavart_eq_lagrangian`: semigroup law, closed-disk bijectivity, and Lagrangian Biot–Savart representation.
- `PlanarEuler.exists_flow_of_isClassicalDiskEulerVorticity`: constructs the Lagrangian flow of any classical Euler vorticity solution and proves vorticity transport along characteristics.
- `PlanarEuler.yudovich_flow_unique`, `PlanarEuler.eq_of_isClassicalDiskEulerVorticity`: global Yudovich uniqueness via the $L^1$–Osgood–Jensen estimate for bounded measurable initial data.
- `PlanarEuler.yudovich_L1_step_bound`, `PlanarEuler.exists_delta_lagrangian_sub_lt`, `PlanarEuler.continuousOn_lagrangian_velocity`, `PlanarEuler.abs_avg_flow_diff_sub_le`, `PlanarEuler.integral_norm_flow_diff_le`: shared $L^1$–Osgood–Jensen and uniform Lagrangian velocity continuity estimates reused by the Picard existence construction.

**Literature-linked results**

- *theorem, exact match* — L¹-Osgood-Jensen uniqueness estimates, global uniqueness of bounded vorticity solutions, and classical PDE equivalence on the unit disk. (28 declarations; Yudovich 1963; Osgood 1898; Bihari 1956)

**Sources**: [Marchioro & Pulvirenti 1994](https://doi.org/10.1007/978-1-4612-4284-0), *Mathematical Theory of Incompressible Nonviscous Fluids*; [Majda & Bertozzi 2001](https://doi.org/10.1017/cbo9780511613203), *Vorticity and Incompressible Flow*; [Yudovich 1963](https://doi.org/10.1016/0041-5553(63)90247-7), *Non-stationary flow of an ideal incompressible liquid*; [Osgood 1898](https://doi.org/10.1007/bf01707876), *Beweis der Existenz einer Lösung der Differentialgleichung dy/dx = f(x, y) ohne Hinzunahme der Cauchy-Lipschitz'schen Bedingung*; [Bihari 1956](https://doi.org/10.1007/bf02022967), *A generalization of a lemma of bellman and its application to uniqueness problems of differential equations*


