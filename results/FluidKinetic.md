# Fluid Kinetic

Area `PaperLib.Analysis.FluidKinetic` of DeepMind's PaperLib: 1 modules, 90 public theorems, 29 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BoltzmannVlasovKinetic` | 90 | Boltzmann and Landau Collision Operators, Linearized Coercivity, and Vlasov–Maxwell Kinetics |

### Boltzmann and Landau Collision Operators, Linearized Coercivity, and Vlasov–Maxwell Kinetics

`PaperLib.Analysis.FluidKinetic.BoltzmannVlasovKinetic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FluidKinetic/BoltzmannVlasovKinetic.lean) · 90 public theorems · 29 definitions · 1,473 lines

Flags: 2 formalization caveats

Foundational kinetic carriers, collision operators, conservation laws, entropy dissipation, linearized spectral-gap and hypocoercivity structures, grazing-limit anisotropic Landau collision operators, and relativistic Vlasov–Maxwell electrodynamics proved under standard Lean axioms, unifying and extending `BoltzmannCollision`, `PDE.CollisionInvariant`, `BoltzmannVelocityAvg`, `VelocityAveraging`, `VelocityDispersion`, and `VlasovPoisson`:

1. **Power-law / Maxwell-molecule kernels and bilinear Boltzmann operator `Q(f, g)`**: `powerLawBoltzmannKernel`, `maxwellMoleculeKernel`, admissibility of bounded measurable Maxwell-molecule cross-sections (`isBoltzmannCollisionKernel_maxwellMoleculeKernel`), `boltzmannBilinearGainOp`, `boltzmannBilinearLossOp`, `boltzmannBilinearOp`, `boltzmannSymBilinearOp`, polarization, and Maxwellian detailed-balance vanishing.
2. **Linearized Boltzmann operator, Dirichlet form, Arkeryd–Cercignani kernel, and spectral gap**: `linearizedBoltzmannOp`, `linearizedBoltzmannDirichlet`, exact linearization from `boltzmannBilinearOp`, Cauchy–Schwarz, characterization of the Dirichlet nullspace as the $(d + 2)$-dimensional quadratic collision-invariant span for $d \ge 2$ (`linearizedBoltzmannDirichlet_self_eq_zero_iff_ae_eq_quadratic`), `IsMicroscopicPerturbation`, `HasLinearizedSpectralGap`, exponential decay, and `hypocoerciveTwistedLyapunov`.
3. **Anisotropic grazing-limit Landau collision matrix, operator, and $H$-theorem**: `landauKernelMatrix` $\Pi_\gamma(z) = \lVert z\rVert^{\gamma + 2} I - \lVert z\rVert^\gamma z \otimes z$, symmetry, Cauchy–Schwarz deficiency, positive semidefiniteness, kernel along relative velocity and quadratic collision invariants, trace $(d - 1)\lVert z\rVert^{\gamma + 2}$, `landauDiffusionMatrix`, `landauCollisionFlux`, `landauCollisionOp`, `landauCollisionDissipation`, Maxwellian equilibria, and nonnegative Landau dissipation.
4. **Relativistic Vlasov–Maxwell system, Liouville theorem, Poynting balance, and averaging**: 3D vector calculus (`euclidCross3`, `euclidDiv3`, `euclidCurl3`), `relativisticLorentzForce`, magnetic workless orthogonality, momentum-space Liouville incompressibility, subluminal current bound $\lVert J\rVert \le \rho$, `IsClassicalVlasovMaxwellOn`, characteristic constancy, local Poynting energy balance, and relativistic Lions–Perthame $L^{(d + 1) / d}$ / 3D $L^{4 / 3}$ velocity-averaging density bounds.

**Main declarations**

- Bilinear Boltzmann & kernels: `KineticTransport.powerLawBoltzmannKernel`, `KineticTransport.maxwellMoleculeKernel`, `KineticTransport.isBoltzmannCollisionKernel_maxwellMoleculeKernel`, `KineticTransport.boltzmannBilinearOp`, `KineticTransport.boltzmannSymBilinearOp`, `KineticTransport.boltzmannCollisionOp_add_eq`, `KineticTransport.boltzmannBilinearOp_globalMaxwellian`.
- Linearized Boltzmann & hypocoercivity: `KineticTransport.linearizedBoltzmannOp`, `KineticTransport.linearizedBoltzmannDirichlet`, `KineticTransport.mul_linearizedBoltzmannOp_eq_neg_bilinear`, `KineticTransport.sq_linearizedBoltzmannDirichlet_le`, `KineticTransport.linearizedBoltzmannDirichlet_self_eq_zero_iff_ae_eq_quadratic`, `KineticTransport.HasLinearizedSpectralGap`, `KineticTransport.spectralGap_exponential_decay`, `KineticTransport.hypocoerciveTwistedLyapunov_equiv`.
- Anisotropic Landau operator: `KineticTransport.landauKernelMatrix`, `KineticTransport.inner_landauKernelMatrix_self`, `KineticTransport.trace_landauKernelMatrix`, `KineticTransport.landauDiffusionMatrix`, `KineticTransport.landauCollisionFlux`, `KineticTransport.landauCollisionOp`, `KineticTransport.landauCollisionDissipation`, `KineticTransport.landauCollisionOp_globalMaxwellian`, `KineticTransport.landauCollisionDissipation_nonneg`.
- Relativistic Vlasov–Maxwell & averaging: `KineticTransport.euclidCross3`, `KineticTransport.euclidDiv3`, `KineticTransport.euclidCurl3`, `KineticTransport.relativisticLorentzForce`, `KineticTransport.euclidDiv3_relativisticLorentzForce_eq_zero`, `KineticTransport.IsClassicalVlasovMaxwellOn`, `KineticTransport.hasDerivAt_emEnergyDensity_add_div_poynting`, `KineticTransport.eLpNorm_velocityDensity_le_of_lorentzFactor`.

**Sources**: [Cercignani, Illner & Pulvirenti 1994](https://doi.org/10.1007/978-1-4419-8524-8), *The Mathematical Theory of Dilute Gases*; [Villani 2008](https://doi.org/10.1007/978-3-540-71050-9), *Optimal Transport*; [Desvillettes & Villani 2000](https://doi.org/10.1080/03605300008821512), *On the spatially homogeneous landau equation for hard potentials part i : existence, uniqueness and smoothness*; [Glassey & Strauss 1986](https://doi.org/10.1007/bf00250732), *Singularity formation in a collisionless plasma could occur only at high velocities*


