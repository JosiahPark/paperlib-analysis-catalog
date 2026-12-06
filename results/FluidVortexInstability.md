# Fluid Vortex Instability

Area `PaperLib.Analysis.FluidVortexInstability` of DeepMind's PaperLib: 6 modules, 357 public theorems, 54 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ArnoldCasimir` | 41 | Arnold's Energy–Casimir Convexity Method for Nonlinear Vortex Stability |
| `HalfPlaneVortex` | 55 | Routh–Kirchhoff Method-of-Images Point-Vortex Dynamics on the Upper Half-Plane |
| `KelvinHelmholtz` | 64 | Centrifugal Vortex Stability and Kelvin–Helmholtz Interfacial Dispersion |
| `KirchhoffVortex` | 61 | Planar Biot–Savart Kernel and Kirchhoff–Routh Point-Vortex Hamiltonian Dynamics |
| `PolygonalCrystal` | 72 | Polygonal Vortex Crystals and Roots-of-Unity Interaction Sums |
| `RayleighShear` | 64 | Linearized Shear-Flow Stability: Rayleigh, Fjørtoft, and Howard Semicircle Theorems |

### Arnold's Energy–Casimir Convexity Method for Nonlinear Vortex Stability

`PaperLib.Analysis.FluidVortexInstability.ArnoldCasimir` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FluidVortexInstability/ArnoldCasimir.lean) · 41 public theorems · 6 definitions · 804 lines

This module develops Vladimir Arnold's nonlinear Lyapunov stability method for steady two-dimensional incompressible Euler equilibria via Bregman Casimir remainders and combined energy–Casimir variational functionals:

1. **Arnold Bregman Casimir remainder and energy–Casimir functionals**: for a Casimir density $\Phi : \mathbb{R} \to \mathbb{R}$, we define the pointwise Bregman remainder $\mathcal{B}_{\Phi}(\omega_0, \xi) = \Phi(\omega_0 + \xi) - \Phi(\omega_0) - \Phi'(\omega_0)\xi$, the energy–Casimir functional $\mathcal{H}_{\Phi}(u, \omega)$ on an arbitrary measure space $(\Omega, \mu)$ and normed velocity target $F$, the quadratic–Bregman perturbation functional $\mathcal{A}_{\Phi, \omega_0}(\delta u, \delta \omega)$, and the Arnold steady equilibrium relation $\psi_0(x) = \Phi'(\omega_0(x))$.
2. **Taylor–Bregman quadratic coercivity bounds**: for twice-differentiable $\Phi$ satisfying $c_1 \le \Phi''(s) \le c_2$ across $\mathbb{R}$, we prove the global two-sided quadratic enclosure $\frac{c_1}{2} \xi^2 \le \mathcal{B}_{\Phi}(\omega_0, \xi) \le \frac{c_2}{2} \xi^2$, exact quadratic identity for the enstrophy Casimir $\Phi_\alpha(s) = \frac{\alpha}{2} s^2$, and explicit non-quadratic strictly convex cosine-perturbed Casimir models $\Phi(s) = \frac{\alpha}{2} s^2 + \beta \cos s$ ($0 < \beta < \alpha$).
3. **Arnold's first and second nonlinear $L^2$ stability theorems**: we establish exact cancellation of the linear variation $\mathcal{H}_{\Phi}(u_0 + \delta u, \omega_0 + \delta\omega)
- \mathcal{H}_{\Phi}(u_0, \omega_0) = \mathcal{A}_{\Phi, \omega_0}(\delta u, \delta\omega)$ under the Green velocity–vorticity pairing identity, Arnold's first stability theorem under uniform convexity $0 &lt; c_1 \le \Phi'' \le c_2$, Arnold's second stability theorem under uniform concavity $-C_2 \le \Phi'' \le -C_1 &lt; 0$ when a Poincaré spectral constant $\lambda_1 > 0$ satisfies $C_1 > \lambda_1^{-1}$, and concrete sinusoidal fluid witnesses on $[0, \pi]$.

**Main declarations**

- `PDE.bregmanCasimirRemainder`, `PDE.energyCasimirFunctional`, `PDE.arnoldPerturbationFunctional`, `PDE.IsArnoldEquilibrium`: Bregman Casimir remainder, energy–Casimir functional, quadratic–Bregman perturbation functional, and steady streamfunction–vorticity equilibrium predicate.
- `PDE.le_bregmanCasimirRemainder_of_le_second_deriv`, `PDE.bregmanCasimirRemainder_le_of_second_deriv_le`, `PDE.bregmanCasimirRemainder_bounds`: global Taylor–Bregman quadratic lower and upper enclosures.
- `PDE.enstrophyCasimir`, `PDE.bregmanCasimirRemainder_enstrophyCasimir`, `PDE.cosineEnstrophyCasimir`, `PDE.second_deriv_cosineEnstrophyCasimir_bounds`, `PDE.bregmanCasimirRemainder_cosineEnstrophyCasimir_ne`: quadratic and genuine non-quadratic Casimir models.
- `PDE.energyCasimirFunctional_add_sub_eq`, `PDE.energyCasimirFunctional_add_sub_eq_of_memLp`: exact energy–Casimir first-variation cancellation at an Arnold equilibrium.
- `PDE.arnold_first_stability_bound`, `PDE.arnold_first_stability_of_energyCasimir_eq`: Arnold's first nonlinear $L^2$ kinetic-plus-enstrophy Lyapunov bound.
- `PDE.arnold_second_stability_enstrophy_chain`, `PDE.arnold_second_stability_enstrophy_le`, `PDE.arnold_second_stability_velocity_le`, `PDE.arnold_second_stability_of_energyCasimir_eq`: Arnold's second nonlinear $L^2$ stability theorem under Poincaré-subcritical concavity.
- `PDE.exists_isArnoldEquilibrium`, `PDE.exists_not_isArnoldEquilibrium`, `PDE.exists_sinusoidal_arnold_second_stability_witness`: non-vacuity and non-tautology witnesses on $[0, \pi]$.

**Sources**: [Arnold & Khesin 1998](https://doi.org/10.1007/b97593), *Topological Methods in Hydrodynamics*; [Marchioro & Pulvirenti 1994](https://doi.org/10.1007/978-1-4612-4284-0), *Mathematical Theory of Incompressible Nonviscous Fluids*; [Holm, Marsden, Ratiu & Weinstein 1985](https://doi.org/10.1016/0370-1573(85)90028-6), *Nonlinear stability of fluid and plasma equilibria*; [Bregman 1967](https://doi.org/10.1016/0041-5553(67)90040-7), *The relaxation method of finding the common point of convex sets and its application to the solution of problems in convex programming*


### Routh–Kirchhoff Method-of-Images Point-Vortex Dynamics on the Upper Half-Plane

`PaperLib.Analysis.FluidVortexInstability.HalfPlaneVortex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FluidVortexInstability/HalfPlaneVortex.lean) · 55 public theorems · 10 definitions · 985 lines

This module develops the method-of-images formulation for finitely many inviscid point vortices on the open upper half-plane $\mathbb{R}^2_+ \cong \{z \in \mathbb{C} : \mathrm{Im}\,z > 0\}$ bounded by an impermeable slip wall $\mathrm{Im}\,z = 0$. Reflecting each vortex at $z_k$ with circulation $\Gamma_k$ to an opposite-signed mirror image at $\overline{z_k}$ with circulation $-\Gamma_k$ embeds upper half-plane Routh–Kirchhoff vortex dynamics into whole-plane Kirchhoff dynamics on $\iota \oplus \iota$, yielding smoothness and local Lipschitz regularity of the half-plane velocity field, the Routh–Kirchhoff logarithmic Hamiltonian with boundary self-interaction, symplectic coordinate partial derivatives, conservation of horizontal impulse and energy, and uniform horizontal translation of a single half-plane vortex.

**Main declarations**

- `TauCeti.PDE.IsUpperHalfPlaneVortexConfig`, `TauCeti.PDE.upperHalfPlaneConfigSet`: collision-free configurations $z : \iota \to \mathbb{C}$ in the open upper half-plane $\mathrm{Im}\,z_j > 0$, forming an open subset of $\mathbb{C}^\iota$ when $\iota$ is finite.
- `TauCeti.PDE.mirrorCirculation`, `TauCeti.PDE.mirrorConfig`: doubled circulation tuple $(\Gamma, -\Gamma)$ and reflected position tuple $(z, \overline{z})$ on $\iota \oplus \iota$.
- `TauCeti.PDE.conj_planarBiotSavartKernel`: conjugation anti-equivariance $\overline{K(w)} = -K(\overline{w})$ of the planar Biot–Savart kernel.
- `TauCeti.PDE.halfPlaneVortexVelocity`, `TauCeti.PDE.IsHalfPlaneVortexTrajectoryOn`: Routh–Kirchhoff method-of-images velocity field and trajectory predicate on the upper half-plane, with smoothness (`TauCeti.PDE.contDiffOn_halfPlaneVortexVelocity`), local Lipschitz regularity (`TauCeti.PDE.locallyLipschitzOn_halfPlaneVortexVelocity`), and exact equivalence to whole-plane Kirchhoff trajectories of the mirror system (`TauCeti.PDE.isHalfPlaneVortexTrajectoryOn_iff_mirror`).
- `TauCeti.PDE.halfPlaneVortexHamiltonian`: Routh–Kirchhoff Hamiltonian $H^{\mathbb{H}}_\Gamma(z) = \frac{1}{2} H_{(\Gamma, -\Gamma)}(z, \overline{z})$, its explicit logarithmic decomposition (`TauCeti.PDE.halfPlaneVortexHamiltonian_eq_sum_erase`), symplectic Fréchet and coordinate derivatives (`TauCeti.PDE.hasFDerivAt_halfPlaneVortexHamiltonian`, `TauCeti.PDE.hasDerivAt_halfPlaneVortexHamiltonian_re`, `TauCeti.PDE.hasDerivAt_halfPlaneVortexHamiltonian_im`), horizontal translation invariance, and positive dilation law.
- `TauCeti.PDE.halfPlaneImpulse`, `TauCeti.PDE.IsHalfPlaneVortexTrajectoryOn.halfPlaneImpulse_eq`, `TauCeti.PDE.IsHalfPlaneVortexTrajectoryOn.halfPlaneVortexHamiltonian_eq`: horizontal impulse $I_\Gamma(z) = \sum_j \Gamma_j \mathrm{Im}\,z_j$ and exact conservation laws on convex time sets.
- `TauCeti.PDE.singleHalfPlaneVortex`, `TauCeti.PDE.isHalfPlaneVortexTrajectoryOn_singleHalfPlaneVortex`, `TauCeti.PDE.not_isHalfPlaneVortexTrajectoryOn_const_single`: uniform horizontal propagation of a single vortex parallel to the boundary at speed $\frac{|\gamma|}{4 \pi y_0}$, contrasted with the impossibility of stationary single-vortex equilibria for $\gamma \neq 0$.

**Sources**: [Marchioro & Pulvirenti 1994](https://doi.org/10.1007/978-1-4612-4284-0), *Mathematical Theory of Incompressible Nonviscous Fluids*; [Newton 2001](https://doi.org/10.1007/978-1-4684-9290-3), *The N-Vortex Problem*; [Majda & Bertozzi 2001](https://doi.org/10.1017/cbo9780511613203), *Vorticity and Incompressible Flow*; [Cabral & Schmidt 2000](https://doi.org/10.1137/s0036141098302124), *Stability of Relative Equilibria in the Problem of N +1 Vortices*


### Centrifugal Vortex Stability and Kelvin–Helmholtz Interfacial Dispersion

`PaperLib.Analysis.FluidVortexInstability.KelvinHelmholtz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FluidVortexInstability/KelvinHelmholtz.lean) · 64 public theorems · 13 definitions · 945 lines

This module develops two complementary analytical stability mechanisms for concentrated circular vortices and density-stratified interfacial vortex sheets under standard Lean axioms:

1. **Rayleigh's centrifugal circulation criterion and Taylor–Couette stability**: for circular profiles $\Omega : \mathbb{R} \to \mathbb{R}$ with $V(r) = r \Omega(r)$, $\Gamma_c(\Omega)(r) = r^2 \Omega(r)$, $\omega_{\mathrm{circ}}(\Omega)(r) = 2 \Omega(r) + r \Omega'(r)$, and $\Phi_{\mathrm{Ray}}(\Omega)(r) = 2 \Omega(r) \omega_{\mathrm{circ}}(\Omega)(r)$, we prove $r^{-3} (\Gamma_c(\Omega)^2)'(r) = \Phi_{\mathrm{Ray}}(\Omega)(r)$, Kelvin's ring-exchange energy variation $\Delta E(\Omega; r_1, r_2)$, Rankine and irrotational vortex identities, Synge's two-way stability iff for $\Omega_{\mathrm{TC}}(r) = A + B r^{-2}$, and stationary-outer instability.
2. **Kelvin–Helmholtz interfacial dispersion and capillary cutoff**: for densities $\rho_1, \rho_2 > 0$, velocities $U_1, U_2$, gravity $g$, surface tension $\sigma \ge 0$, and wavenumber $k > 0$, we prove quadratic completion around $\bar{U}$, the spectral dichotomy between real roots ($\Delta_{\mathrm{KH}} \ge 0$) and a unique unstable mode $\nu_+ = k \bar{U} + i \sqrt{-\Delta_{\mathrm{KH}}}$ ($\Delta_{\mathrm{KH}} < 0$), pure vortex-sheet ultraviolet growth, Kelvin's minimum wind-speed bound, and high-wavenumber capillary cutoff.

**Main declarations**

- `PDE.azimuthalVelocity`, `PDE.reducedCirculation`, `PDE.circularVorticity`, `PDE.rayleighDiscriminant`, `PDE.ringExchangeEnergy`, `PDE.taylorCouetteA`, `PDE.taylorCouetteB`, `PDE.taylorCouetteProfile`: circular vortex kinematics, Rayleigh discriminant, Kelvin's ring-exchange energy, and cylindrical Couette profile $A + B r^{-2}$.
- `PDE.hasDerivAt_reducedCirculation`, `PDE.hasDerivAt_reducedCirculation_sq`, `PDE.inv_cube_mul_deriv_reducedCirculation_sq`, `PDE.ringExchangeEnergy_eq_div`, `PDE.ringExchangeEnergy_pos_of_rayleighDiscriminant_pos`, `PDE.ringExchangeEnergy_nonneg_of_rayleighDiscriminant_nonneg`, `PDE.ringExchangeEnergy_neg_of_rayleighDiscriminant_neg`: Rayleigh circulation-derivative identities and mean-value ring-exchange energy barriers.
- `PDE.taylorCouetteProfile_left`, `PDE.taylorCouetteProfile_right`, `PDE.circularVorticity_taylorCouetteProfile`, `PDE.rayleighDiscriminant_taylorCouetteProfile`, `PDE.forall_Icc_rayleighDiscriminant_taylorCouetteProfile_pos_iff`, `PDE.rayleighDiscriminant_taylorCouetteProfile_stationary_outer_neg`: Taylor–Couette boundary matching, constant vorticity, Synge's stability iff, and stationary-outer instability.
- `PDE.kelvinHelmholtzMeanVel`, `PDE.kelvinHelmholtzDiscriminant`, `PDE.SatisfiesKHDispersion`, `PDE.kelvinHelmholtzUnstableRoot`, `PDE.capillaryCutoffWavenumber`, `PDE.satisfiesKHDispersion_iff_sq_eq`, `PDE.forall_satisfiesKHDispersion_im_eq_zero_iff`, `PDE.exists_satisfiesKHDispersion_im_pos_iff`, `PDE.existsUnique_satisfiesKHDispersion_im_pos`, `PDE.kelvinHelmholtzDiscriminant_vortexSheet_neg`, `PDE.forall_pos_kelvinHelmholtzDiscriminant_nonneg_iff`, `PDE.exists_capillaryCutoff_kelvinHelmholtzDiscriminant_pos`: Kelvin–Helmholtz dispersion quadratic completion, spectral dichotomy, vortex-sheet growth, Kelvin's wind bound, and capillary cutoff.

**Sources**: [Drazin & Reid 2004](https://doi.org/10.1017/cbo9780511616938), *Hydrodynamic Stability*; [Majda & Bertozzi 2001](https://doi.org/10.1017/cbo9780511613203), *Vorticity and Incompressible Flow*; [Holm, Marsden, Ratiu & Weinstein 1985](https://doi.org/10.1016/0370-1573(85)90028-6), *Nonlinear stability of fluid and plasma equilibria*


### Planar Biot–Savart Kernel and Kirchhoff–Routh Point-Vortex Hamiltonian Dynamics

`PaperLib.Analysis.FluidVortexInstability.KirchhoffVortex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FluidVortexInstability/KirchhoffVortex.lean) · 61 public theorems · 10 definitions · 909 lines

This module develops the planar Biot–Savart velocity kernel $K(z) = \frac{i z}{2 \pi |z|^2}$ on the complex plane $\mathbb{C}$ (identified with $\mathbb{R}^2$ via $\langle z, w \rangle = \mathrm{Re}(z \overline{w})$) together with Kirchhoff's finite-dimensional Hamiltonian point-vortex system, symplectic gradient structure, exact conservation laws, and two-vortex relative equilibria.

**Main declarations**

- `TauCeti.PDE.planarBiotSavartKernel`: the planar Biot–Savart velocity kernel $K(z) = \frac{i z}{2 \pi |z|^2}$ on $\mathbb{C}$, vanishing at $0$.
- `TauCeti.PDE.kirchhoffVelocity`: Kirchhoff point-vortex velocity $V_\Gamma(z)_j = \sum_k \Gamma_k K(z_j - z_k)$ for circulations $\Gamma : \iota \to \mathbb{R}$.
- `TauCeti.PDE.IsKirchhoffVortexTrajectoryOn`: collision-free trajectories $z : \mathbb{R} \to \iota \to \mathbb{C}$ solving $z_j'(t) = V_\Gamma(z(t))_j$ within $J$.
- `TauCeti.PDE.totalCirculation`, `TauCeti.PDE.linearImpulse`, `TauCeti.PDE.angularImpulse`, `TauCeti.PDE.vortexVirial`, `TauCeti.PDE.kirchhoffHamiltonian`: circulation $\Gamma_{\mathrm{tot}}$, impulses $M_\Gamma(z), L_\Gamma(z)$, virial $W_\Gamma(z)$, and Kirchhoff Hamiltonian $H_\Gamma(z)$.
- `TauCeti.PDE.fderiv_planarNewtonianKernel_eq_inner_I_mul_planarBiotSavartKernel`, `TauCeti.PDE.pointwiseDiv_planarBiotSavartKernel`, `TauCeti.PDE.isClassicalDivergenceFreeOn_planarBiotSavartKernel`, `TauCeti.PDE.scalarCurl_planarBiotSavartKernel`, `TauCeti.PDE.intervalIntegral_planarBiotSavartKernel_circleMap`: perpendicular Newtonian gradient duality, pointwise incompressibility and irrotationality off the pole, and unit circular circulation $\oint_{|z - a| = r} K(z - a) \cdot d\ell = 1$.
- `TauCeti.PDE.hasFDerivAt_kirchhoffHamiltonian`, `TauCeti.PDE.fderiv_kirchhoffHamiltonian_apply`: symplectic gradient representation $D H_\Gamma(z)(\dot{z}) = \sum_j \Gamma_j \langle i V_\Gamma(z)_j, \dot{z}_j \rangle$.
- `TauCeti.PDE.IsKirchhoffVortexTrajectoryOn.linearImpulse_eq`, `TauCeti.PDE.IsKirchhoffVortexTrajectoryOn.angularImpulse_eq`, `TauCeti.PDE.IsKirchhoffVortexTrajectoryOn.kirchhoffHamiltonian_eq`, `TauCeti.PDE.IsKirchhoffVortexTrajectoryOn.vortexVirial_eq`, `TauCeti.PDE.IsKirchhoffVortexTrajectoryOn.norm_sq_le_inv_mul_angularImpulse`: conservation of first integrals along Kirchhoff trajectories on convex time sets and individual vortex radius confinement for non-negative circulations.
- `TauCeti.PDE.twoVortexPair`, `TauCeti.PDE.twoVortexDipole`, `TauCeti.PDE.isKirchhoffVortexTrajectoryOn_twoVortexPair`, `TauCeti.PDE.isKirchhoffVortexTrajectoryOn_twoVortexDipole`, `TauCeti.PDE.not_isKirchhoffVortexTrajectoryOn_const_antipodal`: co-rotating antipodal pair and translating dipole trajectories on `Fin 2`, contrasted with static distinct configurations.

**Sources**: [Marchioro & Pulvirenti 1994](https://doi.org/10.1007/978-1-4612-4284-0), *Mathematical Theory of Incompressible Nonviscous Fluids*; [Newton 2001](https://doi.org/10.1007/978-1-4684-9290-3), *The N-Vortex Problem*; [Majda & Bertozzi 2001](https://doi.org/10.1017/cbo9780511613203), *Vorticity and Incompressible Flow*; [Cabral & Schmidt 2000](https://doi.org/10.1137/s0036141098302124), *Stability of Relative Equilibria in the Problem of N +1 Vortices*


### Polygonal Vortex Crystals and Roots-of-Unity Interaction Sums

`PaperLib.Analysis.FluidVortexInstability.PolygonalCrystal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FluidVortexInstability/PolygonalCrystal.lean) · 72 public theorems · 9 definitions · 1,229 lines

This module develops the planar $(1 + N)$-vortex polygonal relative equilibrium (Thomson / Cabral–Schmidt vortex crystal) on $\mathbb{C}$ via `TauCeti.PDE.IsKirchhoffVortexTrajectoryOn`, together with its geometric parameters, roots-of-unity interaction sums $S_{n,k}$, Taylor expansion coefficients $c_{n,k}$, and the critical central-to-outer circulation ratio $\gamma_N^*$.

**Main declarations**

- `PolygonalVortexCrystal.polygonRoot`: the $N$-th root of unity $\zeta_N^k = \exp(2 \pi i k / N)$.
- `PolygonalVortexCrystal.polygonSideLength`, `PolygonalVortexCrystal.crystalMinDist`, `PolygonalVortexCrystal.crystalAngularSpeed`: regular $N$-gon side length $L_N = 2 r \sin(\pi / N)$, characteristic distance $d = \min\{r, L_N\}$, and crystal rotation speed $\frac{\Gamma}{4 \pi r^2} (N - 1 + 2 \gamma)$.
- `PolygonalVortexCrystal.crystalCirculation`, `PolygonalVortexCrystal.crystalOrbit`: $(N + 1)$-vortex circulation vector $(\Gamma, \dots, \Gamma, \gamma \Gamma)$ and rotating regular polygon trajectory with central vortex at the origin on `Fin (N + 1)`.
- `PolygonalVortexCrystal.rootDiffSum`, `PolygonalVortexCrystal.rootDiffSum_add_one`, `PolygonalVortexCrystal.im_rootDiffSum_eq_zero`, `PolygonalVortexCrystal.rootDiffSum_two_two`: roots-of-unity interaction sums $S_{n,k}$, Pascal recursion, real-valuedness, and closed-form evaluations for $n \le 2$.
- `PolygonalVortexCrystal.criticalCentralRatio`, `PolygonalVortexCrystal.taylorLogCoeff`: critical central-to-outer circulation ratio $\gamma_N^* = \frac{(N-1)(N-5)}{12} = -S_{2,2}$ and logarithmic Taylor coefficients $c_{n,k}$.
- `PolygonalVortexCrystal.isKirchhoffVortexTrajectoryOn_crystalOrbit`, `PolygonalVortexCrystal.totalCirculation_crystalCirculation`, `PolygonalVortexCrystal.linearImpulse_crystalOrbit`, `PolygonalVortexCrystal.angularImpulse_crystalOrbit`, `PolygonalVortexCrystal.not_isKirchhoffVortexTrajectoryOn_const_crystalOrbit`: global Kirchhoff relative-equilibrium theorem, conserved invariants, and negative non-stationary witness.

**Sources**: [Newton 2001](https://doi.org/10.1007/978-1-4684-9290-3), *The N-Vortex Problem*; [Marchioro & Pulvirenti 1994](https://doi.org/10.1007/978-1-4612-4284-0), *Mathematical Theory of Incompressible Nonviscous Fluids*; [Cabral & Schmidt 2000](https://doi.org/10.1137/s0036141098302124), *Stability of Relative Equilibria in the Problem of N +1 Vortices*


### Linearized Shear-Flow Stability: Rayleigh, Fjørtoft, and Howard Semicircle Theorems

`PaperLib.Analysis.FluidVortexInstability.RayleighShear` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FluidVortexInstability/RayleighShear.lean) · 64 public theorems · 6 definitions · 1,025 lines

This module formalizes classical linearized inviscid stability theory for steady parallel shear flows `(U(y), 0)` on `[a, b]` (`a < b`), governed by the Rayleigh eigenvalue problem `(U(y) - c) (φ''(y) - k^2 φ(y)) - U''(y) φ(y) = 0` with `φ(a) = φ(b) = 0`.

**Main declarations**

- `TauCeti.PDE.rayleighDirichletEnergy`, `TauCeti.PDE.IsRayleighEigenmodeOn`, `TauCeti.PDE.IsUnstableRayleighModeOn`: Rayleigh Dirichlet functional, classical shear eigenmodes, complex-conjugate symmetry, and strictly unstable modes (`0 < c.im`).
- `TauCeti.PDE.IsRayleighEigenmodeOn.rayleigh_integral_identity`, `TauCeti.PDE.IsRayleighEigenmodeOn.integral_second_deriv_div_norm_sq_eq_zero`, `TauCeti.PDE.IsRayleighEigenmodeOn.integral_second_deriv_mul_sub_re_eq_neg_energy`, `TauCeti.PDE.IsRayleighEigenmodeOn.rayleighDirichletEnergy_pos`: Rayleigh's quotient integral identities and strict positivity of the $L^2$ and Dirichlet functionals.
- `TauCeti.PDE.IsRayleighEigenmodeOn.exists_inflection_point`, `TauCeti.PDE.IsRayleighEigenmodeOn.exists_fjortoft_point`, `TauCeti.PDE.poiseuilleProfile`, `TauCeti.PDE.cubicShearProfile`: Rayleigh's inflection-point theorem, Fjørtoft's necessary criterion, stability of Poiseuille (`1 - y^2`) and cubic (`y^3`) flows, and neutral witnesses.
- `TauCeti.PDE.howardDisplacement`, `TauCeti.PDE.IsRayleighEigenmodeOn.howard_divergence_eq_zero`, `TauCeti.PDE.IsRayleighEigenmodeOn.howard_semicircle_le`: Howard's reduced displacement `W = φ / (U - c)`, quadratic integral and moment identities, and semicircle bounds.

**Sources**: [Drazin & Reid 2004](https://doi.org/10.1017/cbo9780511616938), *Hydrodynamic Stability*; [Arnold & Khesin 1998](https://doi.org/10.1007/b97593), *Topological Methods in Hydrodynamics*; [Holm, Marsden, Ratiu & Weinstein 1985](https://doi.org/10.1016/0370-1573(85)90028-6), *Nonlinear stability of fluid and plasma equilibria*


