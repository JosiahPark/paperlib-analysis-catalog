# Potential Theory

Area `PaperLib.Analysis.PotentialTheory` of DeepMind's PaperLib: 31 modules, 1,138 public theorems, 176 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BalayageSpace/Basic` | 67 | Balayage Spaces: Lower Semicontinuous Regularization, Réduite, and Potentials |
| `BalayageSpace/HarmonicMeasure` | 45 | Balayage Measures and Harmonicity on Balayage Spaces |
| `BalayageSpace/PotentialKernel` | 14 | Subharmonicity, the Domination Principle, and Compact Kernel Operators on Balayage Spaces |
| `Core/PoissonGreenBall` | 57 | Poisson Kernel, Sharp Harnack Inequality, Kelvin Reflection, and Green Kernel on Euclidean Balls |
| `Core/RieszCapacityEnergy` | 68 | Riesz, Newtonian, and Logarithmic Energies, Capacities, Equilibrium Measures, and Frostman Theory |
| `CoulombEnergy3D/Basic` | 35 | Three-Dimensional Coulomb Bilinear Form and Energy |
| `CoulombEnergy3D/ShellTheorem` | 21 | 3D Spherical Projection Averages and Newton's Shell Theorem |
| `ExponentialPotential/Basic` | 98 | Exponential Potential, Energy, Equilibrium Measures, and Maximum Diversity |
| `ExponentialPotential/ElectrifiedDisk` | 20 | Copson's Electrified Disk and Unique 2D Coulomb Energy Minimization |
| `ExponentialPotential/KernelIdentities` | 31 | Exponential Potential Kernel Identities |
| `ExponentialPotential/PlanarPotential` | 58 | 2D Coulomb and Yukawa Potentials, Near-Field Estimates, and 3D Traces |
| `ExponentialPotential/PlanarResolvent` | 27 | Planar Modified Helmholtz Resolvent and Screened Lévy Jump Density |
| `HarmonicMeasure/Basic` | 20 | Dirichlet-Regular Domains and Harmonic Measure |
| `HarmonicMeasure/DiskPoisson` | 4 | Harmonic Measure of Planar Disks and Identification with the Poisson Integral |
| `HarmonicMeasure/JordanConformal` | 5 | Conformal Invariance and the F. and M. Riesz Theorem on Jordan Domains |
| `HarmonicMeasure/PlanarBarrier` | 12 | Planar Perron Barriers and Punctured-Disk Non-Regularity |
| `HarmonicNetwork` | 57 | Hookean Network Laplacians, Dirichlet Static Equilibrium, and Series--Parallel Reduction |
| `HarnackDistance` | 53 | Harnack's Inequality and Harnack Distance on Domains |
| `NetworkPotential` | 72 | Nonlinear Geometric Spring Networks, Conservation Laws, and Stiffness Linearization |
| `NewtonShell` | 23 | Newton's Ball Potential, Radial Windows, and Coulomb Convolution Monotonicity |
| `PairPotential/Basic` | 39 | Pairwise Cluster Energies and Classical Radial Pair Potentials |
| `PairPotential/Stability` | 25 | Fisher–Ruelle Stability, Ground-State Subadditivity, and Thermodynamic Limits |
| `PointSourceExtrema` | 20 | Harmonicity, Subharmonicity, and Maximum Principles for Inverse-Square Potentials |
| `PointSourcePotential` | 29 | Inverse-Square Point-Source Potential in Inner Product and Euclidean Spaces |
| `ResistanceForm/CompactForm` | 23 | Compact Kigami Resistance Forms and Stone–Weierstrass Density |
| `ResistanceForm/CompactResistanceHunt` | 44 | Compact Resistance Metrics, VSRW Hunt Processes, and Spatial Scaling Limits |
| `ResistanceForm/CompactResolvent` | 1 | Compact Kigami Resistance Resolvents and Feller Semigroups |
| `ResistanceForm/FiniteNetworkTrace` | 15 | Finite-Network Kron Trace and Resistance-Metric Uniqueness |
| `ResistanceForm/HarmonicStructure` | 99 | Harmonic Structures, Self-Similar Resistance Forms, and Spectral Exponents |
| `ResistanceForm/ResistanceEnergy` | 52 | Open-Domain Resistance Energies and Decoupled Cell Bracketing |
| `ResistanceForm/ResolventConvergence` | 4 | Uniform Ambient Resolvent Convergence for Compact Kigami Resistance Spaces |

### Balayage Spaces: Lower Semicontinuous Regularization, Réduite, and Potentials

`PaperLib.Analysis.PotentialTheory.BalayageSpace.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PotentialTheory/BalayageSpace/Basic.lean) · 67 public theorems · 9 definitions · 848 lines

Flags: 1 formalization caveat

Foundational cone-theoretic potential theory on topological spaces following Bliedtner and Hansen (*Potential Theory — An Analytic and Probabilistic Approach to Balayage*, Springer, 1986, Chapter II) and Hansen (*Rev. Roumaine Math. Pures Appl.* **66**, 2021, 179–189). Starting from an arbitrary topological space `X` and a cone `W : Set (X → ℝ≥0∞)` of `[0, ∞]`-valued functions, we develop:

1. Pointwise lower semicontinuous regularization `PaperLib.MeasureTheory.lscRegularization`, the fine topology `PaperLib.MeasureTheory.fineTopology W`, and fine lower semicontinuous regularization `PaperLib.MeasureTheory.fineLscRegularization W`.
2. The réduite `PaperLib.MeasureTheory.reduite W f A` and balayage `PaperLib.MeasureTheory.balayage W f A`, together with monotonicity, idempotence on `A` for cone elements, `ℝ≥0`-homogeneity, and subadditivity.
3. Continuous real potentials `PaperLib.MeasureTheory.IsContinuousPotential` (`continuousPotentials W`), general potentials `PaperLib.MeasureTheory.IsPotential`, and the inclusion `PaperLib.MeasureTheory.IsContinuousPotential.isPotential`.
4. The Bliedtner–Hansen axiomatic class `PaperLib.MeasureTheory.IsBalayageSpace X W`, its order-algebraic stability (`iSup_mem_of_monotone`, `inf_mem`, `balayage_mem_of_mem`, convex-cone and `⊓`-closure of `continuousPotentials W`), and exact additivity of `reduite` on finite cone elements and on `continuousPotentials W` via Riesz decomposition (`reduite_add_continuousPotentials`).
5. Parametric Fatou lower semicontinuity of Lebesgue kernel integrals on first-countable spaces (`PaperLib.MeasureTheory.lowerSemicontinuous_lintegral`, `PaperLib.MeasureTheory.lowerSemicontinuous_lintegral_mul`) and continuity of nonnegative lower semicontinuous summands of a finite continuous function (`PaperLib.MeasureTheory.continuous_of_lowerSemicontinuous_add`).

**Main declarations**

- `PaperLib.MeasureTheory.lscRegularization`, `PaperLib.MeasureTheory.lowerSemicontinuous_lscRegularization`, `PaperLib.MeasureTheory.lscRegularization_le`, `PaperLib.MeasureTheory.LowerSemicontinuous.lscRegularization_eq`, `PaperLib.MeasureTheory.lscRegularization_mono`, `PaperLib.MeasureTheory.lscRegularization_inf_of_lowerSemicontinuous`.
- `PaperLib.MeasureTheory.fineTopology`, `PaperLib.MeasureTheory.fineTopology_le`, `PaperLib.MeasureTheory.continuous_fineTopology_of_mem`, `PaperLib.MeasureTheory.fineLscRegularization`.
- `PaperLib.MeasureTheory.reduite`, `PaperLib.MeasureTheory.balayage`, `PaperLib.MeasureTheory.reduite_le_of_mem`, `PaperLib.MeasureTheory.reduite_le_self_of_mem`, `PaperLib.MeasureTheory.reduite_eq_self_on`, `PaperLib.MeasureTheory.reduite_mono_fun`, `PaperLib.MeasureTheory.reduite_mono_set`, `PaperLib.MeasureTheory.reduite_zero`, `PaperLib.MeasureTheory.reduite_smul`, `PaperLib.MeasureTheory.reduite_add_le`.
- `PaperLib.MeasureTheory.IsContinuousPotential`, `PaperLib.MeasureTheory.continuousPotentials`, `PaperLib.MeasureTheory.IsPotential`, `PaperLib.MeasureTheory.IsContinuousPotential.isPotential`.
- `PaperLib.MeasureTheory.IsBalayageSpace`, `PaperLib.MeasureTheory.IsBalayageSpace.iSup_mem_of_monotone`, `PaperLib.MeasureTheory.IsBalayageSpace.inf_mem`, `PaperLib.MeasureTheory.balayage_mem_of_mem`, `PaperLib.MeasureTheory.IsBalayageSpace.reduite_zero`, `PaperLib.MeasureTheory.IsBalayageSpace.reduite_empty`, `PaperLib.MeasureTheory.IsBalayageSpace.reduite_smul`, `PaperLib.MeasureTheory.IsBalayageSpace.reduite_add_le`, `PaperLib.MeasureTheory.zero_mem_continuousPotentials`, `PaperLib.MeasureTheory.add_mem_continuousPotentials`, `PaperLib.MeasureTheory.smul_mem_continuousPotentials`, `PaperLib.MeasureTheory.inf_mem_continuousPotentials`, `PaperLib.MeasureTheory.isPotential_of_mem_continuousPotentials`, `PaperLib.MeasureTheory.reduite_add_of_mem_of_lt_top`, `PaperLib.MeasureTheory.reduite_add_continuousPotentials`.
- `PaperLib.MeasureTheory.lowerSemicontinuous_lintegral`, `PaperLib.MeasureTheory.lowerSemicontinuous_lintegral_mul`, `PaperLib.MeasureTheory.continuous_of_lowerSemicontinuous_add`.

**Literature-linked results**

- *theorem, close match* — Order-algebraic stability of balayage cones, Riesz decomposition additivity of reduite on continuous potentials, and Fatou lower semicontinuity of kernel integrals. (67 declarations; Constantinescu & Cornea 1965)

**Sources**: [Bliedtner & Hansen 1986](https://doi.org/10.1007/978-3-642-71131-2), *Potential Theory*; [Armitage & Gardiner 2001](https://doi.org/10.1007/978-1-4471-0233-5), *Classical Potential Theory*; [Constantinescu & Cornea 1965](https://doi.org/10.1017/s0027763000011454), *Compactifications of Harmonic Spaces*


### Balayage Measures and Harmonicity on Balayage Spaces

`PaperLib.Analysis.PotentialTheory.BalayageSpace.HarmonicMeasure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PotentialTheory/BalayageSpace/HarmonicMeasure.lean) · 45 public theorems · 13 definitions · 1,037 lines

Existence, uniqueness, superharmonic domination, and exterior concentration of Bliedtner–Hansen balayage measures, together with harmonicity on open subsets, following Bliedtner and Hansen (*Potential Theory — An Analytic and Probabilistic Approach to Balayage*, Springer, 1986, Ch. II, §5) and Hansen (*Rev. Roumaine Math. Pures Appl.* **66**, 2021, 179–189).

**Main declarations**

- `PaperLib.MeasureTheory.continuousPotentialDiffs`, `PaperLib.MeasureTheory.continuousPotentialDiffSubmodule`, `PaperLib.MeasureTheory.exists_continuousPotential_pos_lower_bound_of_isCompact`, `PaperLib.MeasureTheory.closure_restrict_continuousPotentialDiffs_eq_top`.
- `PaperLib.MeasureTheory.balayageMeasure`, `PaperLib.MeasureTheory.instRegular_balayageMeasure`, `PaperLib.MeasureTheory.lintegral_balayageMeasure_eq_reduite`, `PaperLib.MeasureTheory.eq_balayageMeasure_of_forall_continuousPotentials`, `PaperLib.MeasureTheory.lintegral_balayageMeasure_le_reduite`, `PaperLib.MeasureTheory.balayageMeasure_compl_apply_eq_zero`.
- `PaperLib.MeasureTheory.IsBalayageHarmonicOn`, `PaperLib.MeasureTheory.isBalayageHarmonicOn_zero`, `PaperLib.MeasureTheory.IsBalayageHarmonicOn.add`, `PaperLib.MeasureTheory.IsBalayageHarmonicOn.smul`, `PaperLib.MeasureTheory.IsBalayageHarmonicOn.mono`.

**Literature-linked results**

- *theorem, close match* — Stone-Weierstrass density of continuous-potential differences, existence and uniqueness of Bliedtner-Hansen balayage measures, exterior vanishing, and open-set harmonicity properties. (45 declarations; Hansen 1988; Hansen 2003; Constantinescu & Cornea 1965)

**Sources**: [Bliedtner & Hansen 1986](https://doi.org/10.1007/978-3-642-71131-2), *Potential Theory*; [Armitage & Gardiner 2001](https://doi.org/10.1007/978-1-4471-0233-5), *Classical Potential Theory*; [Hansen 1988](https://doi.org/10.1007/bfb0103346), *Balayage spaces - a natural setting for potential theory*; [Hansen 2003](https://doi.org/10.1017/s002776300000845x), *Modification of balayage spaces by transitions with application to coupling of PDE's*; [Constantinescu & Cornea 1965](https://doi.org/10.1017/s0027763000011454), *Compactifications of Harmonic Spaces*


### Subharmonicity, the Domination Principle, and Compact Kernel Operators on Balayage Spaces

`PaperLib.Analysis.PotentialTheory.BalayageSpace.PotentialKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PotentialTheory/BalayageSpace/PotentialKernel.lean) · 14 public theorems · 1 definitions · 1,470 lines

Subharmonic functions on open sets, the Bliedtner–Hansen domination principle, harmonicity of kernel potentials off the support of the charge, uniform equicontinuity of potential-kernel integrals, and compactness of weighted kernel operators on bounded Borel functions on locally compact Hausdorff second-countable balayage spaces (Bliedtner and Hansen, *Potential Theory — An Analytic and Probabilistic Approach to Balayage*, Springer, 1986, Chapter III, §4; Hansen, *Rev. Roumaine Math. Pures Appl.* **66**, 2021, 179–189, §2 & Proposition 4.1).

**Main declarations**

- `PaperLib.MeasureTheory.IsSubharmonicOn`, `PaperLib.MeasureTheory.isSubharmonicOn_def`, `PaperLib.MeasureTheory.isSubharmonicOn_iff`, `PaperLib.MeasureTheory.IsBalayageHarmonicOn.isSubharmonicOn`, `PaperLib.MeasureTheory.IsSubharmonicOn.mono`, `PaperLib.MeasureTheory.IsSubharmonicOn.add`, `PaperLib.MeasureTheory.IsSubharmonicOn.smul`, `PaperLib.MeasureTheory.IsSubharmonicOn.abs_sub_toReal`.
- `PaperLib.MeasureTheory.le_of_isSubharmonicOn_of_le_on_compact`, `PaperLib.MeasureTheory.le_of_isContinuousPotential_of_isBalayageHarmonicOn`.
- `PaperLib.MeasureTheory.isBalayageHarmonicOn_compl_lintegral_kernel_mul`, `PaperLib.MeasureTheory.tendsto_sup_setLIntegral_kernel_compl`, `PaperLib.MeasureTheory.iInf_iSup_setLIntegral_kernel_compl_eq_zero`, `PaperLib.MeasureTheory.equicontinuous_lintegral_kernel_mul`, `PaperLib.MeasureTheory.isCompactOperator_weightedKernel_of_isCompact_support`.

**Literature-linked results**

- *theorem, close match* — Bliedtner-Hansen domination principle, harmonicity of kernel potentials off charge support, equicontinuity, and compactness of weighted kernel operators. (14 declarations; Hansen 1988; Hansen 2003; Constantinescu & Cornea 1965)

**Sources**: [Bliedtner & Hansen 1986](https://doi.org/10.1007/978-3-642-71131-2), *Potential Theory*; [Armitage & Gardiner 2001](https://doi.org/10.1007/978-1-4471-0233-5), *Classical Potential Theory*; [Hansen 1988](https://doi.org/10.1007/bfb0103346), *Balayage spaces - a natural setting for potential theory*; [Hansen 2003](https://doi.org/10.1017/s002776300000845x), *Modification of balayage spaces by transitions with application to coupling of PDE's*; [Constantinescu & Cornea 1965](https://doi.org/10.1017/s0027763000011454), *Compactifications of Harmonic Spaces*


### Poisson Kernel, Sharp Harnack Inequality, Kelvin Reflection, and Green Kernel on Euclidean Balls

`PaperLib.Analysis.PotentialTheory.Core.PoissonGreenBall` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PotentialTheory/Core/PoissonGreenBall.lean) · 57 public theorems · 5 definitions · 1,446 lines

Flags: 3 formalization caveats

This module develops the classical potential-theoretic kernels and estimates on arbitrary open Euclidean balls `B(x₀, R) ⊆ ℝᵈ`, proved entirely under standard Lean axioms on top of the unit-ball harmonic analysis API.

**Main declarations**

- `PotentialTheory.euclideanPoissonKernel`: the Poisson kernel of `B(x₀, R)` in `ℝᵈ`, its scaling law to `TauCeti.ballPoissonKernel`, positivity, boundary vanishing, harmonicity, spherical normalization, and approximate-identity boundary concentration.
- `PotentialTheory.euclideanBallPoissonIntegral`, `PotentialTheory.euclideanBallDirichletSolution`, `PotentialTheory.poissonIntegral_solves_ballDirichlet`: the Poisson integral operator on `B(x₀, R)`, linearity, monotonicity, boundary limits, and existence and uniqueness of the Schwarz solution to the Dirichlet problem on `B(x₀, R)`.
- `PotentialTheory.harnack_inequality_positiveHarmonic`: the sharp Harnack inequality for nonnegative harmonic functions on `B(x₀, R)` without boundary continuity hypotheses.
- `PotentialTheory.liouville_of_harmonicOnNhd_boundedBelow`, `PotentialTheory.liouville_of_harmonicOnNhd_bounded`: Liouville's theorem for one-sided and two-sided bounded entire harmonic functions.
- `PotentialTheory.norm_fderiv_le_of_harmonicOnNhd_nonneg`, `PotentialTheory.norm_fderiv_le_of_harmonicOnNhd_bounded`: sharp Cauchy gradient estimates deduced from the Harnack inequality.
- `PotentialTheory.kelvinReflectBall`: Kelvin inversion across a sphere `S(x₀, R)` in a real inner product space, with involution, sphere fixed-point, and Apollonius distance identities.
- `PotentialTheory.euclideanBallGreenKernel`: the Dirichlet Green kernel of `B(x₀, R)` in all dimensions (the smooth logarithmic kernel for `d = 2` and the rescaled Newtonian method-of-images kernel for `d ≠ 2`), with symmetry, positivity, boundary vanishing, Kelvin-reflection representation, harmonicity off the pole, and outward normal derivative equal to the negative Poisson kernel.

**Literature-linked results**

- *theorem, close match* — Theorems proved in PotentialTheory.Core.PoissonGreenBall: Poisson kernel, ball Dirichlet solution, sharp Harnack inequality, Liouville estimates, Kelvin reflection, and Dirichlet Green kernel on Euclidean balls. (57 declarations; Gilbarg & Trudinger 2001; Varopoulos 1981; Kenig & Toro 1999)

**Sources**: [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Armitage & Gardiner 2001](https://doi.org/10.1007/978-1-4471-0233-5), *Classical Potential Theory*; [Protter & Weinberger 1984](https://doi.org/10.1007/978-1-4612-5282-5), *Maximum Principles in Differential Equations*; [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Varopoulos 1981](https://doi.org/10.1016/0022-1236(81)90015-x), *The Poisson Kernel on positively curved manifolds*; [Kenig & Toro 1999](https://doi.org/10.2307/121086), *Free Boundary Regularity for Harmonic Measures and Poisson Kernels*


### Riesz, Newtonian, and Logarithmic Energies, Capacities, Equilibrium Measures, and Frostman Theory

`PaperLib.Analysis.PotentialTheory.Core.RieszCapacityEnergy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PotentialTheory/Core/RieszCapacityEnergy.lean) · 68 public theorems · 8 definitions · 1,449 lines

This module develops the core energy-and-capacity framework of classical potential theory on pseudo-extended-metric, metric, and normed spaces under standard Lean axioms.

**Main Definitions**

- `PotentialTheory.rieszMutualEnergy`: the Riesz `α`-mutual energy `I_α(μ, ν) = ∫⁻ x, ∫⁻ y, edist x y ^ (-α) ∂ν ∂μ` of two measures `μ, ν`.
- `PotentialTheory.rieszEnergy`: the Riesz `α`-energy `I_α(μ) = I_α(μ, μ)` (agreeing with `MeasureTheory.rieszEnergy`).
- `PotentialTheory.newtonianEnergy`: the Newtonian energy `I_{d - 2}(μ)` on `EuclideanSpace ℝ (Fin d)`.
- `PotentialTheory.logarithmicMutualEnergy`, `PotentialTheory.logarithmicEnergy`: the signed extended-real logarithmic mutual energy and self-energy defined via `ENNReal.log (edist x y)`, avoiding the `Real.log 0 = 0` junk value on the diagonal.
- `PotentialTheory.rieszCapacity`, `PotentialTheory.newtonianCapacity`, `PotentialTheory.logarithmicCapacity`: the Riesz `α`-capacity, Newtonian capacity, and logarithmic capacity of a subset `E`.

**Main Results**

- Linearity, symmetry, monotonicity, isometry invariance, and scaling of Riesz, Newtonian, and logarithmic energies and capacities (`rieszCapacity_image_isometryEquiv`, `rieszCapacity_vadd`, `rieszCapacity_image_linearIsometryEquiv`, `rieszCapacity_smul`, `logarithmicCapacity_smul`).
- `PotentialTheory.rieszCapacity_iUnion_le`: countable subadditivity of Riesz `α`-capacity on measurable sequences of sets.
- `PotentialTheory.lowerSemicontinuous_rieszEnergy`: weak lower semicontinuity of Riesz energy on `ProbabilityMeasure X` for separable metric spaces `X`.
- `PotentialTheory.exists_equilibriumMeasure_of_isCompact`: existence of an energy-minimizing equilibrium probability measure supported on any compact subset `K` of positive capacity in a metric Borel space.
- `PotentialTheory.hausdorffMeasure_ne_zero_of_rieszCapacity_pos`, `PotentialTheory.ofReal_le_dimH_of_rieszCapacity_pos`, `PotentialTheory.rieszCapacity_pos_of_analyticSet_of_hausdorffMeasure_pos`, `PotentialTheory.dimH_eq_iSup_rieszCapacity_of_analyticSet`, and the combined headline theorem `PotentialTheory.rieszCapacity_frostman_subadditivity`.
- Non-vacuity witnesses on `[0, 1] ⊆ ℝ` (`rieszCapacity_Icc_pos_iff`, `rieszCapacity_Icc_half_pos`, `rieszCapacity_Icc_one`, `exists_equilibriumMeasure_Icc_half`).

**Literature-linked results**

- *theorem, close match* — Theorems proved in PotentialTheory.Core.RieszCapacityEnergy: Riesz, Newtonian, and logarithmic mutual energies and capacities, equilibrium measures on compact sets, and Frostman-Hausdorff dimension theory. (68 declarations; Fuglede 1960; Betsakos 2003; Ransford 1995)

**Sources**: [Landkof 1972](https://doi.org/10.1007/978-3-642-65183-0), *Foundations of Modern Potential Theory*; [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Fuglede 1960](https://doi.org/10.1007/bf02546356), *On the theory of potentials in locally compact spaces*; [Betsakos 2003](https://doi.org/10.1090/s0002-9947-03-03298-7), *Symmetrization, symmetric stable processes, and Riesz capacities*; [Ransford 1995](https://doi.org/10.1017/cbo9780511623776), *Potential Theory in the Complex Plane*


### Three-Dimensional Coulomb Bilinear Form and Energy

`PaperLib.Analysis.PotentialTheory.CoulombEnergy3D.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PotentialTheory/CoulombEnergy3D/Basic.lean) · 35 public theorems · 2 definitions · 1,305 lines

Flags: 2 formalization caveats

The three-dimensional Coulomb bilinear form `coulombBilin3D f g = (1 / 2) * ∫ x, ∫ y, (f x * g y) / ‖x - y‖` and Coulomb energy `coulombEnergy3D f = coulombBilin3D f f` on `EuclideanSpace ℝ (Fin 3)` with respect to canonical Lebesgue measure `volume`.

**Main definitions**

- `PaperLib.PotentialTheory.coulombBilin3D`: the three-dimensional Coulomb bilinear form `(1 / 2) * ∫ x, ∫ y, (f x * g y) / ‖x - y‖`.
- `PaperLib.PotentialTheory.coulombEnergy3D`: the three-dimensional Coulomb self-energy `coulombBilin3D f f`.

**Main results**

- Basic API:
- `PaperLib.PotentialTheory.coulombBilin3D_def`, `PaperLib.PotentialTheory.coulombEnergy3D_def`
- `PaperLib.PotentialTheory.coulombBilin3D_congr_ae`, `PaperLib.PotentialTheory.coulombEnergy3D_congr_ae`
- `PaperLib.PotentialTheory.coulombBilin3D_zero_left`, `PaperLib.PotentialTheory.coulombBilin3D_zero_right`, `PaperLib.PotentialTheory.coulombEnergy3D_zero`
- Integrability, bounds, and symmetries on `L¹(ℝ³) ∩ L²(ℝ³)`:
- `PaperLib.PotentialTheory.integrable_coulomb_prod`, `PaperLib.PotentialTheory.abs_coulombBilin3D_le`
- `PaperLib.PotentialTheory.coulombBilin3D_comm`
- `PaperLib.PotentialTheory.coulombBilin3D_add_left`, `PaperLib.PotentialTheory.coulombBilin3D_add_right`
- `PaperLib.PotentialTheory.coulombBilin3D_smul_left`, `PaperLib.PotentialTheory.coulombBilin3D_smul_right`
- `PaperLib.PotentialTheory.coulombBilin3D_sub_left`, `PaperLib.PotentialTheory.coulombBilin3D_sub_right`
- `PaperLib.PotentialTheory.coulombBilin3D_neg_left`, `PaperLib.PotentialTheory.coulombBilin3D_neg_right`
- `PaperLib.PotentialTheory.coulombEnergy3D_add`, `PaperLib.PotentialTheory.coulombEnergy3D_sub`, `PaperLib.PotentialTheory.coulombEnergy3D_smul`
- `PaperLib.PotentialTheory.coulombBilin3D_translate`
- `PaperLib.PotentialTheory.coulombBilin3D_dilate`, `PaperLib.PotentialTheory.coulombEnergy3D_dilate`
- `PaperLib.PotentialTheory.coulombBilin3D_nonneg_of_nonneg`, `PaperLib.PotentialTheory.coulombBilin3D_mono`
- Gaussian representation, positive semidefiniteness, and Cauchy–Schwarz:
- `PaperLib.PotentialTheory.inv_norm_sub_eq_integral_gaussian_fin3`
- `PaperLib.PotentialTheory.coulombEnergy3D_nonneg`, `PaperLib.PotentialTheory.abs_coulombBilin3D_le_sqrt`
- Benguria–Brezis–Lieb attraction control:
- `PaperLib.PotentialTheory.integrable_div_norm_of_l1_l2`, `PaperLib.PotentialTheory.integral_abs_div_norm_le_of_l1_l2`
- `PaperLib.PotentialTheory.exists_coulomb_attraction_bound`
- Fatou lower semicontinuity:
- `PaperLib.PotentialTheory.ofReal_coulombBilin3D_le_liminf`, `PaperLib.PotentialTheory.ofReal_coulombEnergy3D_le_liminf`, `PaperLib.PotentialTheory.coulombEnergy3D_le_liminf`

**Sources**: [Serfaty 2015](https://doi.org/10.4171/152), *Coulomb Gases and Ginzburg–Landau Vortices*; [Landkof 1972](https://doi.org/10.1007/978-3-642-65183-0), *Foundations of Modern Potential Theory*; [Lieb & Loss 2001](https://doi.org/10.1090/gsm/014), *Analysis*; [Carlson & Rushbrooke 1950](https://doi.org/10.1017/s0305004100026190), *On the expansion of a Coulomb potential in spherical harmonics*; [Sandier & Serfaty 2015](https://doi.org/10.1214/14-aop927), *2D Coulomb gases and the renormalized energy*


### 3D Spherical Projection Averages and Newton's Shell Theorem

`PaperLib.Analysis.PotentialTheory.CoulombEnergy3D.ShellTheorem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PotentialTheory/CoulombEnergy3D/ShellTheorem.lean) · 21 public theorems · 0 definitions · 977 lines

Three-dimensional Euclidean spherical projection identities, Newton's shell theorem for the Coulomb kernel `‖x - y‖⁻¹` on `EuclideanSpace ℝ (Fin 3)`, radial Coulomb interaction bounds, and exact singular ball integrals.

**Main results**

- 3D spherical projection averages:
- `PaperLib.PotentialTheory.integral_uniformSphereMeasure_inner_fin3`
- `PaperLib.PotentialTheory.integral_abs_inner_uniformSphereMeasure_fin3`
- `PaperLib.PotentialTheory.integral_posPart_inner_uniformSphereMeasure_fin3`
- Newton's shell theorem on spheres and `ℝ³`:
- `PaperLib.PotentialTheory.integral_inv_norm_sub_smul_uniformSphereMeasure_fin3`
- `PaperLib.PotentialTheory.lintegral_radial_div_norm_sub_eq`
- `PaperLib.PotentialTheory.integrable_radial_div_norm_sub_iff`
- `PaperLib.PotentialTheory.integrable_radial_div_norm_sub_of_ne_zero`
- `PaperLib.PotentialTheory.integrable_radial_div_norm_sub_of_div_norm`
- `PaperLib.PotentialTheory.integral_radial_div_norm_sub_eq`
- `PaperLib.PotentialTheory.integral_radial_div_norm_sub_le`
- `PaperLib.PotentialTheory.integral_radial_div_norm_sub_le_integral_div_norm`
- `PaperLib.PotentialTheory.integral_radial_div_norm_sub_eq_of_support_subset_closedBall`
- `PaperLib.PotentialTheory.lintegral_mul_radial_div_norm_sub_le`
- `PaperLib.PotentialTheory.integrable_prod_mul_radial_div_norm_sub`
- `PaperLib.PotentialTheory.integrable_mul_radial_div_norm_sub`
- `PaperLib.PotentialTheory.integral_mul_radial_div_norm_sub_le`
- Exact 3D ball integrals:
- `PaperLib.PotentialTheory.volume_ball_fin3`
- `PaperLib.PotentialTheory.integrableOn_inv_norm_sq_ball_fin3`
- `PaperLib.PotentialTheory.integral_inv_norm_sq_ball_fin3`
- `PaperLib.PotentialTheory.integrableOn_inv_norm_ball_fin3`
- `PaperLib.PotentialTheory.integral_inv_norm_ball_fin3`

**Sources**: [Serfaty 2015](https://doi.org/10.4171/152), *Coulomb Gases and Ginzburg–Landau Vortices*; [Landkof 1972](https://doi.org/10.1007/978-3-642-65183-0), *Foundations of Modern Potential Theory*; [Lieb & Loss 2001](https://doi.org/10.1090/gsm/014), *Analysis*; [Carlson & Rushbrooke 1950](https://doi.org/10.1017/s0305004100026190), *On the expansion of a Coulomb potential in spherical harmonics*; [Sandier & Serfaty 2015](https://doi.org/10.1214/14-aop927), *2D Coulomb gases and the renormalized energy*


### Exponential Potential, Energy, Equilibrium Measures, and Maximum Diversity

`PaperLib.Analysis.PotentialTheory.ExponentialPotential.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PotentialTheory/ExponentialPotential/Basic.lean) · 98 public theorems · 11 definitions · 1,487 lines

General potential theory for the exponential (Matérn-$1/2$) kernel $K(x, y) = e^{-\|x - y\|}$ on normed and finite-dimensional real inner product spaces: potential, energy, minimum energy, maximum diversity (magnitude capacity), equilibrium measures, regularity and weak continuity, strict positive definiteness, existence, uniqueness, variational characterizations, subsets, scaling, isometry invariance, radial disintegration, discrete $h$-net bounds, and witnesses.

**Main declarations**

- `expPotential`, `expPotentialScaled`, `expEnergyBilin`, `expEnergy`, `expEnergyScaled`, `minExpEnergy`, `maxDiversity`, `IsEquilibriumMeasure`, `radialLiftMeasure`.
- `lipschitzWith_expPotential`, `continuous_expPotential`, `expEnergyBilin_symm`, `continuous_expPotential_probabilityMeasure`, `continuous_expEnergy_probabilityMeasure_subtype`, `continuous_expEnergy_probabilityMeasure`.
- `expEnergyBilin_eq_integral_charFun`, `expEnergy_sub_eq_integral_charFun`, `expEnergy_sub_nonneg`, `expEnergy_sub_eq_zero_iff`, `expEnergy_strictConvex_combo`.
- `exists_isEquilibriumMeasure`, `isEquilibriumMeasure_unique`, `existsUnique_isEquilibriumMeasure`, `isEquilibriumMeasure_iff_forall_le_expPotential`, `expPotential_eq_expEnergy_on_support`, `isEquilibriumMeasure_iff_exists_const`, `eq_expEnergy_of_equilibrium_const`.
- `isEquilibriumMeasure_of_subset`, `maxDiversity_eq_of_subset`, `minExpEnergy_smul_eq`, `maxDiversity_smul_eq`, `map_isometryEquiv_eq_of_isEquilibriumMeasure`, `eq_radialLiftMeasure_of_linearIsometryEquiv_invariant`, `isEquilibriumMeasure_closedBall_eq_radialLiftMeasure`, `expPotential_eq_expEnergy_of_mem_support_map_norm`.
- `maxDiversity_le_exp_mul_maxDiversity_of_net`, `isEquilibriumMeasure_singleton`, `isEquilibriumMeasure_pair`, `not_isEquilibriumMeasure_pair_dirac`.

**Literature-linked results**

- *theorem, close match* — Energy positivity, uniqueness of equilibrium measures for exponential kernels, and radial averaging potential identities. (98 declarations; Schoenberg 1938; Alfonsi & Schied 2013; Feller 1968)

**Sources**: [Landkof 1972](https://doi.org/10.1007/978-3-642-65183-0), *Foundations of Modern Potential Theory*; [Saff & Totik 1997](https://doi.org/10.1007/978-3-662-03329-6), *Logarithmic Potentials with External Fields*; [Wendland 2004](https://doi.org/10.1017/cbo9780511617539), *Scattered Data Approximation*; [Schoenberg 1938](https://doi.org/10.2307/1968466), *Metric Spaces and Completely Monotone Functions*; [Alfonsi & Schied 2013](https://doi.org/10.1137/120862223), *Capacitary Measures for Completely Monotone Kernels via Singular Control*; [Feller 1968](https://doi.org/10.1080/00029890.1968.11970991), *On Müntz' Theorem and Completely Monotone Functions*


### Copson's Electrified Disk and Unique 2D Coulomb Energy Minimization

`PaperLib.Analysis.PotentialTheory.ExponentialPotential.ElectrifiedDisk` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PotentialTheory/ExponentialPotential/ElectrifiedDisk.lean) · 20 public theorems · 3 definitions · 845 lines

Copson's electrified disk density `(2 π √(1 - ‖x‖²))⁻¹` on the open unit disk `Metric.ball 0 1` in `EuclideanSpace ℝ (Fin 2)`, its associated probability measure `electrifiedDiskMeasure`, constant 2D Coulomb potential `π / 2` throughout the closed unit disk `Metric.closedBall 0 1`, strict positive definiteness of the 2D Coulomb energy on finite Borel measures of finite energy, unique minimization of the 2D Coulomb energy among probability measures on `Metric.closedBall 0 1`, and weak lower semicontinuity of `coulombEnergyENNReal` on `ProbabilityMeasure`.

**Main declarations**

- **Copson's electrified disk measure**: `electrifiedDiskDensity`, `electrifiedDiskMeasure`, `isProbabilityMeasure_electrifiedDiskMeasure`, `electrifiedDiskMeasure_compl_closedBall`, `electrifiedDiskMeasure_singleton`, `electrifiedDiskMeasure_map_isometry`.
- **Constant Coulomb potential & energy on `Metric.closedBall 0 1`**: `coulombPotentialENNReal_electrifiedDiskMeasure`, `coulombPotential_electrifiedDiskMeasure`, `coulombEnergyENNReal_electrifiedDiskMeasure`.
- **Strict positive definiteness, unique minimization, and lower semicontinuity**: `coulombBilinearENNReal_lt_top`, `coulombEnergy_strict_posDef`, `coulombEnergyENNReal_le_of_supported_closedBall`, `coulombEnergyENNReal_eq_iff_eq_electrifiedDiskMeasure`, `lowerSemicontinuous_coulombEnergyENNReal`.
- **Non-vacuity witnesses**: `coulombPotentialENNReal_electrifiedDiskMeasure_zero`, `coulombEnergyENNReal_ne_electrifiedDiskMeasure_of_dirac`.

**Literature-linked results**

- *theorem, close match* — Constant electrostatic Coulomb potential of the electrified disk measure on the unit disk. (20 declarations; Copson 1947; Alfonsi & Schied 2013)

**Sources**: [Landkof 1972](https://doi.org/10.1007/978-3-642-65183-0), *Foundations of Modern Potential Theory*; [Ransford 1995](https://doi.org/10.1017/cbo9780511623776), *Potential Theory in the Complex Plane*; [Copson 1947](https://doi.org/10.1017/s0013091500027644), *On the problem of the electrified disc*; [Alfonsi & Schied 2013](https://doi.org/10.1137/120862223), *Capacitary Measures for Completely Monotone Kernels via Singular Control*


### Exponential Potential Kernel Identities

`PaperLib.Analysis.PotentialTheory.ExponentialPotential.KernelIdentities` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PotentialTheory/ExponentialPotential/KernelIdentities.lean) · 31 public theorems · 2 definitions · 1,275 lines

Reusable analytic identities for the Euclidean exponential kernel `K(x) = exp (-‖x‖)` and the screened Yukawa kernel `L(x) = exp (-‖x‖) / ‖x‖` on `EuclideanSpace ℝ (Fin N)`, including Gaussian subordination, classical and distributional Helmholtz and biharmonic PDE identities, semiconcavity, angular-frequency Fourier transforms, and 3D spherical shell averages and radial jump regularity.

**Main declarations**

- Gaussian subordination: `PaperLib.ExponentialPotential.integral_rpow_neg_half_exp`, `PaperLib.ExponentialPotential.integral_rpow_neg_three_halves_exp`, `PaperLib.ExponentialPotential.exp_neg_eq_integral_gaussian`, `PaperLib.ExponentialPotential.exp_neg_div_eq_integral_gaussian`.
- Helmholtz PDE: `PaperLib.ExponentialPotential.contDiffAt_exp_neg_norm`, `PaperLib.ExponentialPotential.contDiffAt_exp_neg_norm_div_norm`, `PaperLib.ExponentialPotential.exp_neg_norm_sub_laplacian`, `PaperLib.ExponentialPotential.laplacian_exp_neg_norm_div_norm`, `PaperLib.ExponentialPotential.exp_neg_norm_div_norm_sub_laplacian`, `PaperLib.ExponentialPotential.exp_neg_norm_div_norm_sub_laplacian_three`, `PaperLib.ExponentialPotential.integral_sub_laplacian_mul_exp_neg_norm`.
- Semiconcavity: `PaperLib.ExponentialPotential.semiconcavity_exp_neg_norm`, `PaperLib.ExponentialPotential.semiconcavity_integral_exp_neg_norm`.
- Fourier transforms: `PaperLib.ExponentialPotential.integral_cexp_neg_inner_mul_exp_neg_norm`, `PaperLib.ExponentialPotential.integral_cexp_neg_inner_mul_exp_neg_norm_two`, `PaperLib.ExponentialPotential.integral_cexp_neg_inner_mul_exp_neg_norm_three`, `PaperLib.ExponentialPotential.integral_cexp_neg_inner_mul_yukawaReg2D`, `PaperLib.ExponentialPotential.integral_cexp_neg_inner_mul_exp_neg_norm_div_norm_two`.
- 3D shells & biharmonic Green identity: `PaperLib.ExponentialPotential.shellExpKernel3D`, `PaperLib.ExponentialPotential.shellYukawaKernel3D`, `PaperLib.ExponentialPotential.integral_uniformSphereMeasure_exp_neg_norm_three`, `PaperLib.ExponentialPotential.integral_uniformSphereMeasure_exp_neg_norm_div_norm_three`, `PaperLib.ExponentialPotential.integral_biharmonic_mul_exp_neg_norm_three`, `PaperLib.ExponentialPotential.contDiffOn_mul_shellExpKernel3D`, `PaperLib.ExponentialPotential.tendsto_iteratedDeriv_three_mul_shellExpKernel3D_jump`.

**Literature-linked results**

- *theorem, close match* — Closed-form spherical shell integral evaluations and continuity bounds for 3D Yukawa and exponential kernels. (31 declarations; Copson 1947; Schoenberg 1938; Alfonsi & Schied 2013)

**Sources**: [Landkof 1972](https://doi.org/10.1007/978-3-642-65183-0), *Foundations of Modern Potential Theory*; [Wendland 2004](https://doi.org/10.1017/cbo9780511617539), *Scattered Data Approximation*; [Copson 1947](https://doi.org/10.1017/s0013091500027644), *On the problem of the electrified disc*; [Schoenberg 1938](https://doi.org/10.2307/1968466), *Metric Spaces and Completely Monotone Functions*; [Alfonsi & Schied 2013](https://doi.org/10.1137/120862223), *Capacitary Measures for Completely Monotone Kernels via Singular Control*


### 2D Coulomb and Yukawa Potentials, Near-Field Estimates, and 3D Traces

`PaperLib.Analysis.PotentialTheory.ExponentialPotential.PlanarPotential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PotentialTheory/ExponentialPotential/PlanarPotential.lean) · 58 public theorems · 15 definitions · 1,026 lines

Flags: 1 formalization caveat

Two-dimensional Coulomb and Yukawa kernels, potentials, and energies on `EuclideanSpace ℝ (Fin 2)`, near-field local-mass and layer-cake estimates on `EuclideanSpace ℝ (Fin d)`, and continuity, decay at infinity, and planar trace properties of 3D Yukawa potentials of edge-singular planar densities.

**Main declarations**

- **2D Coulomb & Yukawa kernels, potentials, and energies**: `coulombKernelENNReal`, `coulombPotentialENNReal`, `coulombBilinearENNReal`, `coulombEnergyENNReal`, `yukawaKernelENNReal`, `yukawaPotentialENNReal`, `coulombPotential`, `yukawaPotential`, `yukawaKernelENNReal_le_coulombKernelENNReal`, `ofReal_coulombPotential_eq`, `exp_neg_two_mul_coulombKernelENNReal_le_yukawaKernelENNReal`, `coulombPotential_eq_toReal`, `yukawaPotentialENNReal_le_coulombPotentialENNReal`, `ofReal_yukawaPotential_eq`, `exp_neg_two_mul_coulombPotentialENNReal_le_yukawaPotentialENNReal`, `yukawaPotential_eq_toReal`, `integrable_coulombKernel_of_potential_lt_top`, `integrable_yukawaKernel_of_potential_lt_top`.
- **Local mass and layer-cake estimates**: `measure_closedBall_le_mul_coulombPotentialENNReal`, `measure_closedBall_le_mul_yukawaPotentialENNReal`, `lintegral_Ioo_of_hasDerivAt`, `setLIntegral_coulombKernel_ball_eq`, `setLIntegral_yukawaKernelENNReal_ball_le`, `setLIntegral_coulombKernel_ball_le_of_localMass`, `lintegral_inv_sqrt_sub_sq_ball`, `lintegral_inv_sqrt_sub_sq_ball_le`.
- **Planar embedding, polar coordinates, and 3D Yukawa trace**: `embedPlane`, `polarVec`, `lintegral_polar`, `rotateToPosX`, `yukawaPotential3D`, `localMass_edgeSingular_le`, `integrableOn_yukawa3D_of_edgeSingular`, `continuous_yukawaPotential3D_of_edgeSingular`, `tendsto_yukawaPotential3D_cocompact_of_edgeSingular`, `yukawaPotential3D_embedPlane`, `continuous_yukawaPotential_planar_of_edgeSingular`.
- **Non-vacuity witnesses**: `coulombEnergyENNReal_dirac_zero`, `coulombPotentialENNReal_dirac_ne`.

**Literature-linked results**

- *theorem, close match* — Measurability, rotational symmetry, and 3D equatorial comparison formulas for planar Coulomb and Yukawa potentials. (58 declarations; Copson 1947; Alfonsi & Schied 2013; Feller 1968)

**Sources**: [Landkof 1972](https://doi.org/10.1007/978-3-642-65183-0), *Foundations of Modern Potential Theory*; [Ransford 1995](https://doi.org/10.1017/cbo9780511623776), *Potential Theory in the Complex Plane*; [Saff & Totik 1997](https://doi.org/10.1007/978-3-662-03329-6), *Logarithmic Potentials with External Fields*; [Copson 1947](https://doi.org/10.1017/s0013091500027644), *On the problem of the electrified disc*; [Alfonsi & Schied 2013](https://doi.org/10.1137/120862223), *Capacitary Measures for Completely Monotone Kernels via Singular Control*; [Feller 1968](https://doi.org/10.1080/00029890.1968.11970991), *On Müntz' Theorem and Completely Monotone Functions*


### Planar Modified Helmholtz Resolvent and Screened Lévy Jump Density

`PaperLib.Analysis.PotentialTheory.ExponentialPotential.PlanarResolvent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PotentialTheory/ExponentialPotential/PlanarResolvent.lean) · 27 public theorems · 3 definitions · 1,011 lines

Reusable 2D analytic infrastructure for the modified Helmholtz resolvent kernel `G = (1 - Δ)⁻¹` and the screened Lévy jump density `n(z) = (1 + ‖z‖) exp (-‖z‖) / (2π ‖z‖³)` on `EuclideanSpace ℝ (Fin 2)`.

**Main declarations**

- 2D modified Helmholtz resolvent kernel `G = (1 - Δ)⁻¹`: `PaperLib.ExponentialPotential.resolventKernel2D`, `PaperLib.ExponentialPotential.resolventKernel2D_def`, `PaperLib.ExponentialPotential.resolventKernel2D_zero`, `PaperLib.ExponentialPotential.resolventKernel2D_neg`, `PaperLib.ExponentialPotential.resolventKernel2D_eq_of_norm_eq`, `PaperLib.ExponentialPotential.resolventKernel2D_eq_besselK`, `PaperLib.ExponentialPotential.resolventKernel2D_pos`, `PaperLib.ExponentialPotential.resolventKernel2D_nonneg`, `PaperLib.ExponentialPotential.integrable_resolventKernel2D`, `PaperLib.ExponentialPotential.integral_resolventKernel2D`, `PaperLib.ExponentialPotential.integrable_sq_resolventKernel2D`, `PaperLib.ExponentialPotential.integral_cexp_neg_inner_mul_resolventKernel2D`.
- Resolvent-Yukawa convolution factorization `K = G * L` and comparison principles: `PaperLib.ExponentialPotential.exp_neg_norm_eq_integral_resolventKernel2D_mul`, `PaperLib.ExponentialPotential.lintegral_resolventKernel2D_mul_yukawa`, `PaperLib.ExponentialPotential.integrable_resolventKernel2D_sub_mul_of_integrable_sq`, `PaperLib.ExponentialPotential.integral_resolventKernel2D_mul_pos`, `PaperLib.ExponentialPotential.integral_resolventKernel2D_mul_lt_one`, `PaperLib.ExponentialPotential.integral_resolventKernel2D_mul_exp_neg_norm_lt_one`.
- Planar screened Lévy jump density `n(z)` and fractional-power subordination: `PaperLib.ExponentialPotential.levyDensity2D`, `PaperLib.ExponentialPotential.levyDensity2D_def`, `PaperLib.ExponentialPotential.levyDensity2D_zero`, `PaperLib.ExponentialPotential.levyDensity2D_neg`, `PaperLib.ExponentialPotential.levyDensity2D_eq_of_norm_eq`, `PaperLib.ExponentialPotential.levyDensity2D_pos`, `PaperLib.ExponentialPotential.levyDensity2D_nonneg`, `PaperLib.ExponentialPotential.integrableOn_levyDensity2D_compl_ball`, `PaperLib.ExponentialPotential.levyDensity2D_eq_integral_exp`, `PaperLib.ExponentialPotential.levyDensity2D_eq_integral_heatKernel`, `PaperLib.ExponentialPotential.sqrt_eq_integral_one_sub_exp`.

**Literature-linked results**

- *theorem, close match* — Positivity, integrability, and integral representations relating 2D resolvent kernels and completely monotone Levy densities. (27 declarations; Feller 1968; Alfonsi & Schied 2013; Schoenberg 1938)

**Sources**: [Landkof 1972](https://doi.org/10.1007/978-3-642-65183-0), *Foundations of Modern Potential Theory*; [Ransford 1995](https://doi.org/10.1017/cbo9780511623776), *Potential Theory in the Complex Plane*; [Feller 1968](https://doi.org/10.1080/00029890.1968.11970991), *On Müntz' Theorem and Completely Monotone Functions*; [Alfonsi & Schied 2013](https://doi.org/10.1137/120862223), *Capacitary Measures for Completely Monotone Kernels via Singular Control*; [Schoenberg 1938](https://doi.org/10.2307/1968466), *Metric Spaces and Completely Monotone Functions*


### Dirichlet-Regular Domains and Harmonic Measure

`PaperLib.Analysis.PotentialTheory.HarmonicMeasure.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PotentialTheory/HarmonicMeasure/Basic.lean) · 20 public theorems · 2 definitions · 655 lines

Flags: 1 formalization caveat

This module defines Dirichlet regularity `PaperLib.InnerProductSpace.IsDirichletRegular` via Perron barriers and constructs the Dirichlet harmonic measure `PaperLib.InnerProductSpace.dirichletHarmonicMeasure` on a bounded Dirichlet-regular open subset `Ω` of a nontrivial finite-dimensional real inner product space `E` by applying the Riesz--Markov--Kakutani representation theorem to the unique continuous Dirichlet solution operator on `C(frontier Ω, ℝ)` and pushing forward to `E`.

**Main definitions**

- `PaperLib.InnerProductSpace.IsDirichletRegular`: every frontier point of `Ω` admits a Perron barrier.
- `PaperLib.InnerProductSpace.dirichletHarmonicMeasure`: the Dirichlet harmonic measure on `E` pushed forward from `frontier Ω`.

**Main results**

- `PaperLib.InnerProductSpace.eqOn_closure_of_harmonicOnNhd_of_eqOn_frontier`: uniqueness of continuous solutions to the Dirichlet problem on bounded open sets.
- `PaperLib.InnerProductSpace.exists_regular_measure_frontier_integral_eq`: Riesz--Markov--Kakutani representation of interior harmonic evaluation on `frontier Ω`.
- `PaperLib.InnerProductSpace.isProbabilityMeasure_dirichletHarmonicMeasure`, `PaperLib.InnerProductSpace.dirichletHarmonicMeasure_compl_frontier`, `PaperLib.InnerProductSpace.ae_mem_frontier_dirichletHarmonicMeasure`: probability normalization and frontier concentration.
- `PaperLib.InnerProductSpace.integral_dirichletHarmonicMeasure_eq_of_harmonicOnNhd`, `PaperLib.InnerProductSpace.exists_harmonicOnNhd_eq_integral_dirichletHarmonicMeasure`, `PaperLib.InnerProductSpace.harmonicOnNhd_integral_dirichletHarmonicMeasure`: reproduction of continuous harmonic functions, Dirichlet solvability, and interior harmonicity.
- `PaperLib.InnerProductSpace.dirichletHarmonicMeasure_real_le_of_harmonicOnNhd`: open-frontier harmonic majorant bound `(dirichletHarmonicMeasure Ω a).real (frontier Ω ∩ U) ≤ H a`.
- `PaperLib.InnerProductSpace.exists_harmonicOnNhd_between_compact_open`, `PaperLib.InnerProductSpace.setIntegral_dirichletHarmonicMeasure_mono_subdomain`, `PaperLib.InnerProductSpace.dirichletHarmonicMeasure_real_mono_subdomain`: Urysohn harmonic interpolation and subdomain monotonicity on shared frontier pieces.
- `PaperLib.InnerProductSpace.exists_harnack_dirichletHarmonicMeasure`, `PaperLib.InnerProductSpace.exists_harnack_dirichletHarmonicMeasure_real`: uniform Harnack comparability of harmonic measures across compact subsets of preconnected domains.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for Dirichlet-regular domains, Perron barriers, and harmonic measure. (20 declarations; Dahlberg 1977; Kenig & Toro 1997)

**Sources**: [Dahlberg 1977](https://doi.org/10.1007/bf00280445), *Estimates of harmonic measure*; [Kenig & Toro 1997](https://doi.org/10.1215/s0012-7094-97-08717-2), *Harmonic measure on locally flat domains*; [Garnett & Marshall 2005](https://doi.org/10.1017/cbo9780511546617), *Harmonic Measure*; [Ransford 1995](https://doi.org/10.1017/cbo9780511623776), *Potential Theory in the Complex Plane*


### Harmonic Measure of Planar Disks and Identification with the Poisson Integral

`PaperLib.Analysis.PotentialTheory.HarmonicMeasure.DiskPoisson` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PotentialTheory/HarmonicMeasure/DiskPoisson.lean) · 4 public theorems · 0 definitions · 153 lines

This module proves that every open Euclidean disk `Metric.ball c R` in `ℂ` is Dirichlet-regular (`PaperLib.Complex.isDirichletRegular_ball`), identifies integration against `PaperLib.InnerProductSpace.dirichletHarmonicMeasure (Metric.ball c R) a` of continuous circle data `g` with `TauCeti.planarPoissonIntegral g c R a` (`PaperLib.Complex.integral_dirichletHarmonicMeasure_ball_eq_planarPoissonIntegral`) and at `a = c` with the circumferential mean `Real.circleAverage g c R` (`PaperLib.Complex.integral_dirichletHarmonicMeasure_ball_center_eq_circleAverage`), and records that the punctured unit disk `Metric.ball (0 : ℂ) 1 \ {0}` is not Dirichlet-regular (`PaperLib.Complex.not_isDirichletRegular_punctured_unitBall`).

**Main results**

- `PaperLib.Complex.isDirichletRegular_ball`: every open disk `Metric.ball c R` in `ℂ` is Dirichlet-regular.
- `PaperLib.Complex.integral_dirichletHarmonicMeasure_ball_eq_planarPoissonIntegral`: harmonic-measure integration on `Metric.ball c R` agrees with `TauCeti.planarPoissonIntegral` for continuous boundary data on `Metric.sphere c R`.
- `PaperLib.Complex.integral_dirichletHarmonicMeasure_ball_center_eq_circleAverage`: at the center `c`, harmonic-measure integration on `Metric.ball c R` agrees with `Real.circleAverage g c R`.
- `PaperLib.Complex.not_isDirichletRegular_punctured_unitBall`: the punctured unit disk `Metric.ball (0 : ℂ) 1 \ {0}` fails `PaperLib.InnerProductSpace.IsDirichletRegular`.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for harmonic measure of planar Euclidean disks and Poisson integral representation. (4 declarations; Evans 2010; Conway 1978)

**Sources**: [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Conway 1978](https://doi.org/10.1007/978-1-4612-6313-5), *Functions of One Complex Variable I*; [Ransford 1995](https://doi.org/10.1017/cbo9780511623776), *Potential Theory in the Complex Plane*; [Garnett & Marshall 2005](https://doi.org/10.1017/cbo9780511546617), *Harmonic Measure*


### Conformal Invariance and the F. and M. Riesz Theorem on Jordan Domains

`PaperLib.Analysis.PotentialTheory.HarmonicMeasure.JordanConformal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PotentialTheory/HarmonicMeasure/JordanConformal.lean) · 5 public theorems · 0 definitions · 1,302 lines

This module establishes conformal pushforward identities for Dirichlet harmonic measure on bounded Jordan domains in `ℂ` and proves the **F. and M. Riesz Theorem** for rectifiable Jordan curves under standard Lean axioms:

1. **Disk normalization and conformal pushforward**:
- `PaperLib.Complex.dirichletHarmonicMeasure_ball_zero_eq_unitCircleMeasure`: `dirichletHarmonicMeasure (ball (0 : ℂ) 1) 0 = unitCircleMeasure`.
- `PaperLib.Complex.dirichletHarmonicMeasure_eq_map_unitCircleMeasure_of_continuousOn_closedBall` gives the pushforward identity `dirichletHarmonicMeasure Ω a = unitCircleMeasure.map g` for any boundary-continuous conformal map `g : closedBall 0 1 → closure Ω` with `g 0 = a`.
- `PaperLib.Complex.harmonicMeasureOfMap_eq_map_coe_dirichletHarmonicMeasure`: agreement of `Complex.harmonicMeasureOfMap φ` on `OnePoint ℂ` with the pushforward of `dirichletHarmonicMeasure Ω (φ 0)` for any Riemann map `φ : ball 0 1 → Ω` onto a bounded Dirichlet-regular Jordan domain `Ω`.
2. **F. and M. Riesz Theorem for rectifiable Jordan curves**:
- `PaperLib.Complex.hausdorffMeasure_one_eq_zero_of_dirichletHarmonicMeasure_eq_zero`: if `Ω` is a bounded connected Dirichlet-regular open set whose frontier is a rectifiable Jordan curve (`μH[1] (frontier Ω) < ∞`), then every `E ⊆ frontier Ω` of zero harmonic measure satisfies `μH[1] E = 0`.
- `PaperLib.Complex.dirichletHarmonicMeasure_pos_of_hausdorffMeasure_one_pos`: contrapositive formulation: `0 < μH[1] E → 0 < dirichletHarmonicMeasure Ω a E`.

**Main results**

- `PaperLib.Complex.dirichletHarmonicMeasure_ball_zero_eq_unitCircleMeasure`
- `PaperLib.Complex.dirichletHarmonicMeasure_eq_map_unitCircleMeasure_of_continuousOn_closedBall`
- `PaperLib.Complex.harmonicMeasureOfMap_eq_map_coe_dirichletHarmonicMeasure`
- `PaperLib.Complex.hausdorffMeasure_one_eq_zero_of_dirichletHarmonicMeasure_eq_zero`
- `PaperLib.Complex.dirichletHarmonicMeasure_pos_of_hausdorffMeasure_one_pos`

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for conformal invariance of harmonic measure and F. and M. Riesz boundary regularity. (5 declarations; Dahlberg 1977; Kenig & Toro 1999)

**Sources**: [Dahlberg 1977](https://doi.org/10.1007/bf00280445), *Estimates of harmonic measure*; [Kenig & Toro 1999](https://doi.org/10.2307/121086), *Free Boundary Regularity for Harmonic Measures and Poisson Kernels*; [Garnett & Marshall 2005](https://doi.org/10.1017/cbo9780511546617), *Harmonic Measure*; [Pommerenke 1992](https://doi.org/10.1007/978-3-662-02770-7), *Boundary Behaviour of Conformal Maps*


### Planar Perron Barriers and Punctured-Disk Non-Regularity

`PaperLib.Analysis.PotentialTheory.HarmonicMeasure.PlanarBarrier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PotentialTheory/HarmonicMeasure/PlanarBarrier.lean) · 12 public theorems · 1 definitions · 452 lines

This module constructs two fundamental classes of planar Perron barriers on open subsets of `ℂ` and establishes the sharpness of continuum-based regularity criteria at isolated boundary punctures:

1. **Universal cube-root slit barrier (`PaperLib.Complex.slitCubeRootBarrier`)**: the globally continuous function `ζ ↦ ‖ζ‖ ^ (1 / 3) * cos (arccos (ζ.re / ‖ζ‖) / 3)` on `ℂ`, which satisfies the global pinching bounds `(1 / 2) * ‖ζ‖ ^ (1 / 3) ≤ slitCubeRootBarrier ζ ≤ ‖ζ‖ ^ (1 / 3)` and agrees on `Complex.slitPlane` with the harmonic real part `(ζ ^ ((1 / 3 : ℝ) : ℂ)).re` of the principal complex cube root. Composing with a rigid similarity map around an exterior line segment yields `PaperLib.Complex.exists_isBarrier_of_disjoint_segment`.
2. **Affine disk and sphere barrier (`PaperLib.Complex.isBarrier_sq_sub_re_conj_mul`)**: for any domain `Ω ⊆ Metric.ball c R` (`R > 0`) and boundary point `ξ ∈ Metric.sphere c R`, the affine harmonic function `z ↦ R ^ 2 - (star (ξ - c) * (z - c)).re` is a Perron barrier for `Ω` at `ξ`, proving Dirichlet regularity of every boundary point of an open disk (`PaperLib.Complex.forall_mem_frontier_ball_exists_isBarrier`).
3. **Punctured-disk non-regularity** (`PaperLib.Complex.not_exists_isBarrier_punctured_ball_center`): on the punctured unit disk `Ω = Metric.ball 0 1 \ {0}`, the puncture `0` lies in `frontier Ω` yet admits no Perron barrier, demonstrating that non-degenerate exterior continua cannot be shrunk to isolated points in two dimensions.

**Main definitions**

- `PaperLib.Complex.slitCubeRootBarrier`: universal continuous cube-root barrier on `ℂ`.

**Main results**

- `PaperLib.Complex.slitCubeRootBarrier_def`: defining formula for `PaperLib.Complex.slitCubeRootBarrier`.
- `PaperLib.Complex.slitCubeRootBarrier_zero`: evaluation of `PaperLib.Complex.slitCubeRootBarrier` at `0`.
- `PaperLib.Complex.half_mul_rpow_le_slitCubeRootBarrier`: global lower bound by `(1 / 2) * ‖ζ‖ ^ (1 / 3)`.
- `PaperLib.Complex.slitCubeRootBarrier_le_rpow`: global upper bound on `|slitCubeRootBarrier ζ|`.
- `PaperLib.Complex.slitCubeRootBarrier_pos`: strict positivity away from `0`.
- `PaperLib.Complex.continuous_slitCubeRootBarrier`: continuity of `PaperLib.Complex.slitCubeRootBarrier` on `ℂ`.
- `PaperLib.Complex.slitCubeRootBarrier_eq_re_cpow`: agreement with `(ζ ^ ((1 / 3 : ℝ) : ℂ)).re` on `Complex.slitPlane`.
- `PaperLib.Complex.harmonicOnNhd_slitCubeRootBarrier`: harmonicity on `Complex.slitPlane`.
- `PaperLib.Complex.exists_isBarrier_of_disjoint_segment`: existence of a Perron barrier at any exterior point admitting a short exterior line segment disjoint from `Ω`.
- `PaperLib.Complex.isBarrier_sq_sub_re_conj_mul`: explicit affine Perron barrier on subsets of an open disk at points of the bounding circle.
- `PaperLib.Complex.forall_mem_frontier_ball_exists_isBarrier`: every frontier point of an open disk in `ℂ` admits a Perron barrier.
- `PaperLib.Complex.not_exists_isBarrier_punctured_ball_center`: the center `0` belongs to the frontier of `Metric.ball (0 : ℂ) 1 \ {0}` and admits no Perron barrier.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for planar Perron barriers and punctured-disk Dirichlet non-regularity. (12 declarations; Gilbarg & Trudinger 2001; Evans 2010)

**Sources**: [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Ransford 1995](https://doi.org/10.1017/cbo9780511623776), *Potential Theory in the Complex Plane*; [Garnett & Marshall 2005](https://doi.org/10.1017/cbo9780511546617), *Harmonic Measure*


### Hookean Network Laplacians, Dirichlet Static Equilibrium, and Series--Parallel Reduction

`PaperLib.Analysis.PotentialTheory.HarmonicNetwork` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PotentialTheory/HarmonicNetwork.lean) · 57 public theorems · 7 definitions · 1,018 lines

This module develops the vector-valued theory of zero-rest-length Hookean spring networks (and transverse displacements of prestressed elastic networks) over arbitrary finite vertex sets, real vector spaces, real seminormed spaces, and real inner product spaces (`PaperLib.PotentialTheory` namespace), proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.PotentialTheory.hookeanLaplacian`: vector-valued Hookean network Laplacian $(L_c u)_i = \sum_{j \in V} c_{i j} (u_i - u_j)$.
- `PaperLib.PotentialTheory.hookeanEnergy`: Hookean elastic (discrete Dirichlet) energy $\mathcal{E}_c(u) = \frac{1}{4} \sum_{i, j \in V} c_{i j} \|u_i - u_j\|^2$.
- `PaperLib.PotentialTheory.hookeanTotalPotential`: total Hookean potential energy $\mathcal{J}_{c, f}(u) = \mathcal{E}_c(u) - \sum_{i \in V} \langle f_i, u_i \rangle$.
- `PaperLib.PotentialTheory.posStiffnessGraph`: undirected positive-stiffness graph $G_+(c)$ on $V$.
- `PaperLib.PotentialTheory.seriesStiffness`, `PaperLib.PotentialTheory.seriesMidpoint`: effective series stiffness and equilibrium internal midpoint of two springs in series.

**Main results**

- `PaperLib.PotentialTheory.hookeanLaplacian_threeParticle_eq_neg_threeParticleForceMatrix`, `PaperLib.PotentialTheory.hookeanEnergy_fin_two_eq_springPotential`: bridges to `TauCeti.threeParticleForceMatrix` and `TauCeti.springPotential`.
- `PaperLib.PotentialTheory.sum_inner_hookeanLaplacian_eq`, `PaperLib.PotentialTheory.sum_inner_hookeanLaplacian_comm`, `PaperLib.PotentialTheory.sum_inner_hookeanLaplacian_self`, `PaperLib.PotentialTheory.sum_hookeanLaplacian_eq_zero`, `PaperLib.PotentialTheory.sum_eq_zero_of_hookeanLaplacian_eq`, `PaperLib.PotentialTheory.hookeanLaplacian_eq_zero_tfae`, `PaperLib.PotentialTheory.hookeanLaplacian_eq_zero_iff_exists_const_of_connected`: discrete Green's identities, zero net internal force, three-way kernel equivalence, and connected constant-field rigidity.
- `PaperLib.PotentialTheory.hookeanTotalPotential_sub_eq_hookeanEnergy`, `PaperLib.PotentialTheory.forall_le_hookeanTotalPotential_iff_equilibrium`, `PaperLib.PotentialTheory.eq_of_hookeanLaplacian_eq_on_compl_of_reachable`, `PaperLib.PotentialTheory.hookeanTotalPotential_lt_of_ne_of_reachable`: exact quadratic excess identity, Dirichlet variational principle, grounded equilibrium uniqueness, and strict global optimality.
- `PaperLib.PotentialTheory.hookeanLaplacian_add_stiffness`, `PaperLib.PotentialTheory.hookeanEnergy_add_stiffness`, `PaperLib.PotentialTheory.hookeanEnergy_mono`, `PaperLib.PotentialTheory.hookeanEnergy_equilibrium_le_of_le`, `PaperLib.PotentialTheory.inv_seriesStiffness`, `PaperLib.PotentialTheory.seriesMidpoint_force_balance`, `PaperLib.PotentialTheory.series_spring_energy_eq`, `PaperLib.PotentialTheory.series_spring_energy_ge`, `PaperLib.PotentialTheory.series_spring_energy_eq_iff`: parallel stiffness addition, Rayleigh's monotonicity principle, and exact variational series elimination.

**Literature-linked results**

- *theorem, close match* — Weighted graph connectivity, three-particle path realization, and kernel characterization of connected Hookean Laplacians. (7 declarations; Fiedler 1973; de Abreu 2006)
- *theorem, close match* — Series-parallel stiffness reciprocity, midpoint force balance, and variational series energy minimization. (14 declarations; Perelomov 1990)
- *theorem, close match* — Dirichlet static equilibrium variational principle, uniqueness on connected grounded graphs, and stiffness monotonicity. (36 declarations; Fiedler 1973; Perelomov 1990)

**Sources**: [Arnold 1989](https://doi.org/10.1007/978-1-4757-2063-1), *Mathematical Methods of Classical Mechanics*; [Teschl 2012](https://doi.org/10.1090/gsm/140), *Ordinary Differential Equations and Dynamical Systems*; [Fiedler 1973](https://doi.org/10.21136/cmj.1973.101168), *Algebraic connectivity of graphs*; [Perelomov 1990](https://doi.org/10.1007/978-3-0348-9257-5), *Integrable Systems of Classical Mechanics and Lie Algebras*; [de Abreu 2006](https://doi.org/10.1016/j.laa.2006.08.017), *Old and new results on algebraic connectivity of graphs*


### Harnack's Inequality and Harnack Distance on Domains

`PaperLib.Analysis.PotentialTheory.HarnackDistance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PotentialTheory/HarnackDistance.lean) · 53 public theorems · 5 definitions · 1,139 lines

Flags: 2 formalization caveats

This module develops quantitative ball and planar-disk Harnack inequalities, compact-set and two-point Harnack inequalities on open preconnected domains in finite-dimensional real inner product spaces, the zero--positivity dichotomy for nonnegative harmonic functions, and the theory of the Harnack distance $d_D(z, w)$ and logarithmic Harnack pseudometric $\rho_D(z, w) = \log d_D(z, w)$, proved entirely under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.PotentialTheory.admissibleHarnackConstants`: the set $\mathcal{H}_D(z, w)$ of positive constants $d > 0$ satisfying $d^{-1} h(w) \le h(z) \le d\, h(w)$ for all positive harmonic functions $h$ on $D$.
- `PaperLib.PotentialTheory.harnackDist`: the Harnack distance $d_D(z, w) = \inf \mathcal{H}_D(z, w)$ on $D \subseteq E$.
- `PaperLib.PotentialTheory.logHarnackDist`: the logarithmic Harnack pseudometric $\rho_D(z, w) = \log d_D(z, w)$.
- `PaperLib.PotentialTheory.harnackRatioSet`: the ratio set $\mathcal{R}_D(z, w) = \{\max(h(z)/h(w), h(w)/h(z)) : h \text{ harmonic, } h > 0 \text{ on } D\}$.

**Main results**

- `PaperLib.PotentialTheory.harnack_ball_le`, `PaperLib.PotentialTheory.harnack_complex_ball`: quantitative Harnack inequalities on Euclidean balls in arbitrary finite dimension and on planar complex disks.
- `PaperLib.PotentialTheory.local_harnack_comparison`, `PaperLib.PotentialTheory.local_harnack_two_pow`: two-sided local Harnack comparisons on $B(y, R/4)$ when $B(y, R) \subseteq D$.
- `PaperLib.PotentialTheory.harnack_isCompact`, `PaperLib.PotentialTheory.harnack_two_point`: compact-set and two-point Harnack inequalities on open preconnected domains.
- `PaperLib.PotentialTheory.eqOn_zero_of_harmonicOnNhd_nonneg_of_eq_zero`, `PaperLib.PotentialTheory.harmonicOnNhd_nonneg_eq_zero_or_pos`: zero--positivity dichotomy for nonnegative harmonic functions on open preconnected sets.
- `PaperLib.PotentialTheory.one_le_of_mem_admissibleHarnackConstants`, `PaperLib.PotentialTheory.nonempty_admissibleHarnackConstants`, `PaperLib.PotentialTheory.mem_admissibleHarnackConstants_iff_nonneg`, `PaperLib.PotentialTheory.mem_admissibleHarnackConstants_iff_mul`: structural properties of $\mathcal{H}_D(z, w)$ and equivalence between positive and nonnegative harmonic test functions.
- `PaperLib.PotentialTheory.one_le_harnackDist`, `PaperLib.PotentialTheory.harnackDist_mem_admissibleHarnackConstants`, `PaperLib.PotentialTheory.harnackDist_ineq_of_nonneg`, `PaperLib.PotentialTheory.harnackDist_le_iff`, `PaperLib.PotentialTheory.harnackDist_eq_sSup_harnackRatioSet`: attainment of the infimum, membership characterization, and supremum formula for $d_D(z, w)$.
- `PaperLib.PotentialTheory.harnackDist_self`, `PaperLib.PotentialTheory.harnackDist_comm`, `PaperLib.PotentialTheory.harnackDist_mul_triangle`, `PaperLib.PotentialTheory.logHarnackDist_nonneg`, `PaperLib.PotentialTheory.logHarnackDist_self`, `PaperLib.PotentialTheory.logHarnackDist_comm`, `PaperLib.PotentialTheory.logHarnackDist_triangle`, `PaperLib.PotentialTheory.harnackDist_anti_domain`, `PaperLib.PotentialTheory.logHarnackDist_anti_domain`: metric-like axioms for $d_D$, pseudometric axioms for $\rho_D$, and domain monotonicity.
- `PaperLib.PotentialTheory.harnackDist_le_of_mem_ball_quarter`, `PaperLib.PotentialTheory.tendsto_harnackDist_left`, `PaperLib.PotentialTheory.continuousOn_harnackDist`, `PaperLib.PotentialTheory.continuousOn_logHarnackDist`: local oscillation estimate and joint continuity on $D \times D$.
- `PaperLib.PotentialTheory.harnackDist_image_add_right`, `PaperLib.PotentialTheory.harnackDist_smul`, `PaperLib.PotentialTheory.harnackDist_linearIsometryEquiv`, `PaperLib.PotentialTheory.harnackDist_complex_affine`: translation, dilation, linear-isometry, and complex-affine invariance of Harnack distance.
- `PaperLib.PotentialTheory.eq_of_harmonicOnNhd_univ_bddBelow`, `PaperLib.PotentialTheory.harnackDist_univ`, `PaperLib.PotentialTheory.logHarnackDist_univ`, `PaperLib.PotentialTheory.harnackDist_complex_ball_center`, `PaperLib.PotentialTheory.logHarnackDist_complex_ball_center`: Liouville rigidity, triviality on the whole space, and the exact planar disk formula.
- `PaperLib.PotentialTheory.harnackDist_unitDisk_zero_half`, `PaperLib.PotentialTheory.harnackDist_ball_two_zero_half`, `PaperLib.PotentialTheory.harnackDist_complex_univ_zero_one`, `PaperLib.PotentialTheory.admissibleHarnackConstants_two_balls_eq_empty`, `PaperLib.PotentialTheory.harnackDist_two_balls_eq_zero`: explicit evaluations and sharpness boundary examples.

**Literature-linked results**

- *theorem, close match* — Theorems proved in PaperLib.Analysis.PotentialTheory.HarnackDistance: ball and compact Harnack inequalities, zero-positivity dichotomy, infimum attainment and supremum characterization, pseudometric axioms, domain monotonicity, continuity, similarity invariance, Liouville rigidity, planar disk formula, and sharpness witnesses. (53 declarations; Ransford 1995; Armitage & Gardiner 2001; Evans 2010)

**Sources**: [Ransford 1995](https://doi.org/10.1017/cbo9780511623776), *Potential Theory in the Complex Plane*; [Armitage & Gardiner 2001](https://doi.org/10.1007/978-1-4471-0233-5), *Classical Potential Theory*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*


### Nonlinear Geometric Spring Networks, Conservation Laws, and Stiffness Linearization

`PaperLib.Analysis.PotentialTheory.NetworkPotential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PotentialTheory/NetworkPotential.lean) · 72 public theorems · 8 definitions · 1,056 lines

This module lifts `TauCeti.springPotential` and `TauCeti.springForce` from a single spring to a finite ensemble `V` of particles in a real seminormed, normed, or inner product space, proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`). Self-pairs (`j = i`) contribute zero energy and force, and inactive pairs (`κ i j = 0`) require no non-collision hypothesis in differentiability and linearization theorems.

**Main definitions**

- `PaperLib.PotentialTheory.networkSpringPotential`: nonlinear pair-spring potential energy of a finite particle configuration `q : V → E`.
- `PaperLib.PotentialTheory.networkSpringForce`: net internal spring force on particle `i : V`.
- `PaperLib.PotentialTheory.networkLinearMomentum`, `PaperLib.PotentialTheory.networkAngularMomentum`, `PaperLib.PotentialTheory.networkMechanicalEnergy`: linear momentum, skew-adjoint angular momentum, and total mechanical energy.
- `PaperLib.PotentialTheory.IsInfinitesimalRigidMotion`: infinitesimal rigid motion predicate `u i = c + Ω (p i)` with skew-symmetric linear map `Ω`.
- `PaperLib.PotentialTheory.stiffnessOperator`: geometric stiffness operator `(V → F) →L[ℝ] (V → F)` at reference configuration `p`.

**Main results**

- `PaperLib.PotentialTheory.springPotential_zero_stiffness`, `PaperLib.PotentialTheory.springPotential_self_norm`, `PaperLib.PotentialTheory.springPotential_linearIsometry`, `PaperLib.PotentialTheory.springForce_zero_stiffness`, `PaperLib.PotentialTheory.springForce_zero`, `PaperLib.PotentialTheory.springForce_self_norm`, `PaperLib.PotentialTheory.springForce_linearIsometry`: invariance and vanishing properties of `TauCeti.springPotential` and `TauCeti.springForce`.
- `PaperLib.PotentialTheory.networkSpringPotential_eq_quarter_sum`, `PaperLib.PotentialTheory.networkSpringPotential_eq_sum_erase`, `PaperLib.PotentialTheory.networkSpringPotential_eq_sum_lt`, `PaperLib.PotentialTheory.networkSpringPotential_eq_sum_Ioi`, `PaperLib.PotentialTheory.networkSpringPotential_fin_two`, `PaperLib.PotentialTheory.networkSpringPotential_nonneg`, `PaperLib.PotentialTheory.networkSpringPotential_eq_zero_iff`, `PaperLib.PotentialTheory.networkSpringForce_eq_sum`, `PaperLib.PotentialTheory.networkSpringForce_eq_sum_erase`, `PaperLib.PotentialTheory.networkSpringForce_fin_two_zero`, `PaperLib.PotentialTheory.networkSpringForce_fin_two_one`: sum decompositions, two-body specializations, and nonnegativity/zero-energy characterizations.
- `PaperLib.PotentialTheory.networkSpringPotential_add_const`, `PaperLib.PotentialTheory.networkSpringForce_add_const`, `PaperLib.PotentialTheory.networkSpringPotential_comp_linearIsometry`, `PaperLib.PotentialTheory.networkSpringForce_comp_linearIsometry`, `PaperLib.PotentialTheory.sum_networkSpringForce_eq_zero`, `PaperLib.PotentialTheory.sum_inner_networkSpringForce_skew_eq_zero`: Euclidean invariance, Newton's third law, and skew-adjoint torque balance.
- `PaperLib.PotentialTheory.hasFDerivAt_networkSpringPotential`, `PaperLib.PotentialTheory.fderiv_networkSpringPotential_apply`, `PaperLib.PotentialTheory.hasDerivAt_networkLinearMomentum_eq_zero`, `PaperLib.PotentialTheory.networkLinearMomentum_eq_of_newton`, `PaperLib.PotentialTheory.hasDerivAt_networkAngularMomentum_eq_zero`, `PaperLib.PotentialTheory.networkAngularMomentum_eq_of_newton`, `PaperLib.PotentialTheory.hasDerivAt_networkMechanicalEnergy_eq_zero`, `PaperLib.PotentialTheory.networkMechanicalEnergy_eq_of_newton`: Fréchet gradient of the network potential and Noether conservation laws along Newton trajectories.
- `PaperLib.PotentialTheory.isInfinitesimalRigidMotion_zero`, `PaperLib.PotentialTheory.isInfinitesimalRigidMotion_const`, `PaperLib.PotentialTheory.IsInfinitesimalRigidMotion.add`, `PaperLib.PotentialTheory.IsInfinitesimalRigidMotion.neg`, `PaperLib.PotentialTheory.IsInfinitesimalRigidMotion.sub`, `PaperLib.PotentialTheory.IsInfinitesimalRigidMotion.smul`, `PaperLib.PotentialTheory.IsInfinitesimalRigidMotion.inner_sub_eq_zero`: subspace structure and first-order bar preservation of infinitesimal rigid motions.
- `PaperLib.PotentialTheory.sum_inner_stiffnessOperator_eq`, `PaperLib.PotentialTheory.sum_inner_stiffnessOperator_comm`, `PaperLib.PotentialTheory.sum_inner_stiffnessOperator_self_eq`, `PaperLib.PotentialTheory.sum_inner_stiffnessOperator_self_nonneg`, `PaperLib.PotentialTheory.stiffnessOperator_eq_zero_tfae`, `PaperLib.PotentialTheory.stiffnessOperator_eq_zero_iff`, `PaperLib.PotentialTheory.stiffnessOperator_eq_zero_iff_sum_inner_eq_zero`, `PaperLib.PotentialTheory.IsInfinitesimalRigidMotion.stiffnessOperator_eq_zero`, `PaperLib.PotentialTheory.networkSpringForce_rest_eq_zero`, `PaperLib.PotentialTheory.hasFDerivAt_networkSpringForce_rest`, `PaperLib.PotentialTheory.fderiv_networkSpringForce_rest_apply`: symmetry, positive semidefiniteness, infinitesimal bar-rigidity kernel equivalence, and exact Fréchet linearization at rest.

**Literature-linked results**

- *theorem, close match* — Symmetry and Euclidean isometry invariance of pairwise spring potential and force. (7 declarations; Arnold 1988)
- *theorem, close match* — Conservation of linear momentum, angular momentum, and mechanical energy along Newton's equations and gradient representation of spring forces. (44 declarations; Perelomov 1990)
- *theorem, close match* — Subspace structure of infinitesimal rigid motions, positive semidefiniteness and kernel equivalence of the stiffness operator, and rest-state force linearization. (21 declarations; Arnold 1988; Fabrizio & Morro 1992)

**Sources**: [Arnold 1989](https://doi.org/10.1007/978-1-4757-2063-1), *Mathematical Methods of Classical Mechanics*; [Hartman 2002](https://doi.org/10.1137/1.9780898719222), *Ordinary Differential Equations*; [Arnold 1988](https://doi.org/10.1007/978-1-4612-1037-5), *Geometrical Methods in the Theory of Ordinary Differential Equations*; [Perelomov 1990](https://doi.org/10.1007/978-3-0348-9257-5), *Integrable Systems of Classical Mechanics and Lie Algebras*; [Fabrizio & Morro 1992](https://doi.org/10.1137/1.9781611970807), *Mathematical Problems in Linear Viscoelasticity*


### Newton's Ball Potential, Radial Windows, and Coulomb Convolution Monotonicity

`PaperLib.Analysis.PotentialTheory.NewtonShell` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PotentialTheory/NewtonShell.lean) · 23 public theorems · 6 definitions · 1,499 lines

This module proves Newton's three-dimensional ball-potential evaluation, deduces the spherical-shell domination bound used in Thomas--Fermi mass-escape estimates, constructs an explicit $C^1_c$ radial coherent-state window $g_\ell$ satisfying Newton's exterior Coulomb averaging identity, and proves that convolving a nonnegative three-dimensional density with any probability density never increases its direct Coulomb energy.

**Main definitions**

- `PaperLib.PotentialTheory.radialWindowNormConst`: normalization constant $\sqrt{3465 / (512\pi)}$.
- `PaperLib.PotentialTheory.radialWindow`: unit radial window $g_0(x) = c_0 (1 - \|x\|^2)_+^2$.
- `PaperLib.PotentialTheory.scaledRadialWindow`: rescaled window $g_\ell(x) = \ell^{-3/2} g_0(x/\ell)$.

**Main results**

- `PaperLib.PotentialTheory.integrable_inv_norm_sub_ball`, `PaperLib.PotentialTheory.integral_inv_norm_sub_ball_eq`: Newton's three-dimensional ball potential.
- `PaperLib.PotentialTheory.integral_inv_norm_sub_shell_le`: spherical-shell Coulomb domination.
- `PaperLib.PotentialTheory.integral_scaledRadialWindow_sq`, `PaperLib.PotentialTheory.scaledRadialWindow_mem_w12`, `PaperLib.PotentialTheory.dirichletEnergy_scaledRadialWindow`, `PaperLib.PotentialTheory.integral_scaledRadialWindow_sq_div_norm_sub_le`, `PaperLib.PotentialTheory.integral_scaledRadialWindow_sq_div_norm_sub_eq`: normalization, $W^{1,2}$ regularity, Dirichlet energy $11 / \ell^2$, and Newton exterior Coulomb identity for $g_\ell$.
- `PaperLib.PotentialTheory.directCoulombEnergy_conv_le`: direct Coulomb monotonicity under convolution with a nonnegative probability density.

**Literature-linked results**

- *theorem, exact match* — Newton's three-dimensional ball potential and spherical-shell Coulomb domination (Lieb-Loss, Analysis, Chapter 9). (2 declarations; Lieb & Loss 2001)
- *theorem, close match* — Direct Coulomb energy monotonicity under convolution with a nonnegative probability density deduced via the Fefferman-de la Llave ball identity and Cauchy-Schwarz. (1 declaration; Lieb & Seiringer 2009; Fefferman & de la Llave 1986)

**Sources**: [Lieb & Loss 2001](https://doi.org/10.1090/gsm/014), *Analysis*; [Lieb & Seiringer 2009](https://doi.org/10.1017/cbo9780511819681), *The Stability of Matter in Quantum Mechanics*; [Fefferman & de la Llave 1986](https://doi.org/10.4171/rmi/30), *Relativistic Stability of Matter - I*


### Pairwise Cluster Energies and Classical Radial Pair Potentials

`PaperLib.Analysis.PotentialTheory.PairPotential.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PotentialTheory/PairPotential/Basic.lean) · 39 public theorems · 4 definitions · 668 lines

Flags: 2 formalization caveats

This module develops foundational combinatorics, partition decompositions, isometric invariance, and pointwise analytical bounds for finite-particle pairwise interaction energies on Euclidean space $\mathbb{R}^d$ (`EuclideanSpace ℝ (Fin d)`) and the classical unit-normalized Lennard–Jones, Morse, and Mie radial pair potentials:

1. **Pairwise cluster energy (`PotentialTheory.PairPotential.clusterEnergy`)**: half-sum over ordered distinct pairs in a finite configuration $X \subset \mathbb{R}^d$, evaluation on empty, singleton, and two-point clusters, off-diagonal double-sum identity, disjoint-union and finite-partition (`biUnion`) decompositions, invariance under arbitrary isometries and translations, ordered-index summation for injective enumerations `Fin m ↪ EuclideanSpace ℝ (Fin d)`, and quadratic $\binom{|X|}{2}$ lower and upper comparison bounds.
2. **Lennard–Jones $(12, 6)$ potential (`PotentialTheory.PairPotential.lennardJones`)**: equilibrium-normalized potential $V_{\mathrm{LJ}}(r) = (r^{12})^{-1} - 2(r^6)^{-1}$, real-power representation on $(0, \infty)$, exact values at $0, 1, 2$, even symmetry, global well lower bound $-1$, strict negativity on $[1, \infty)$ and nonpositivity on $[\sqrt{2}, \infty)$, antitonicity of $-V_{\mathrm{LJ}}$ on $[1, \infty)$, global $-2(r^6)^{-1}$ attractive tail bound, and short-range $\frac{1}{2}(r^{12})^{-1}$ repulsive core bound on $(0, 1/2]$.
3. **Normalized Morse potential (`PotentialTheory.PairPotential.morse`)**: exponential pair potential $V_{\mathrm{Morse}, a}(r) = e^{-2a(r - 1)} - 2 e^{-a(r - 1)}$, global well minimum $-1$ at $r = 1$, strict negativity on $[1, \infty)$ and nonpositivity on $[\sqrt{2}, \infty)$ for $a > 0$, and soft-core origin attraction $V_{\mathrm{Morse}, a}(0) < 0$ for $0 < a < \ln 2$.
4. **Unit-normalized Mie $(p, q)$ potential (`PotentialTheory.PairPotential.mie`)**: generalized power-law pair potential $V_{\mathrm{Mie}, p, q}(r) = \frac{q}{p - q} r^{-p} - \frac{p}{p - q} r^{-q}$ for $0 < q < p$, specialization to `lennardJones` at $(p, q) = (12, 6)$, global well lower bound $-1$ on $(0, \infty)$ attained at $r = 1$, strict negativity on $[1, \infty)$, global $-\frac{p}{p - q} r^{-q}$ attractive tail bound, and short-range $\frac{q}{2(p - q)} r^{-p}$ repulsive core bound on $(0, (q / (2p))^{1/(p - q)}]$.

**Main declarations**

- `PotentialTheory.PairPotential.clusterEnergy`: pairwise interaction energy of a finite configuration in `EuclideanSpace ℝ (Fin d)`.
- `PotentialTheory.PairPotential.two_mul_clusterEnergy_eq_offDiag`, `PotentialTheory.PairPotential.clusterEnergy_disjoint_union`, `PotentialTheory.PairPotential.clusterEnergy_biUnion_fin`, `PotentialTheory.PairPotential.clusterEnergy_map_fin_eq_sum_Ioi`: off-diagonal, disjoint-union, finite-partition, and ordered-enumeration energy identities.
- `PotentialTheory.PairPotential.clusterEnergy_image_isometry`, `PotentialTheory.PairPotential.clusterEnergy_translate`, `PotentialTheory.PairPotential.mul_choose_two_le_clusterEnergy`, `PotentialTheory.PairPotential.clusterEnergy_le_mul_choose_two`: isometric/translational invariance and pairwise comparison bounds.
- `PotentialTheory.PairPotential.lennardJones`, `PotentialTheory.PairPotential.neg_one_le_lennardJones`, `PotentialTheory.PairPotential.antitoneOn_neg_lennardJones`, `PotentialTheory.PairPotential.half_inv_pow_twelve_le_lennardJones`: Lennard–Jones $(12, 6)$ potential and analytical bounds.
- `PotentialTheory.PairPotential.morse`, `PotentialTheory.PairPotential.neg_one_le_morse`, `PotentialTheory.PairPotential.morse_zero_neg_of_lt_log_two`: normalized Morse potential and soft-core origin attraction.
- `PotentialTheory.PairPotential.mie`, `PotentialTheory.PairPotential.mie_twelve_six_eq_lennardJones`, `PotentialTheory.PairPotential.neg_one_le_mie`, `PotentialTheory.PairPotential.half_div_mul_rpow_le_mie`: unit-normalized Mie $(p, q)$ potential and short- and long-range bounds.

**Literature-linked results**

- *theorem, close match* — Theorems proved in PotentialTheory.PairPotential.Basic: Finite-particle pairwise cluster energy, isometric invariance, and analytic bounds for normalized Lennard-Jones, Morse, and Mie pair potentials. (39 declarations; Fisher & Ruelle 1966; Fisher 1964)

**Sources**: [Lieb & Loss 2001](https://doi.org/10.1090/gsm/014), *Analysis*; [Doob 2001](https://doi.org/10.1007/978-3-642-56573-1), *Classical Potential Theory and Its Probabilistic Counterpart*; [Fisher & Ruelle 1966](https://doi.org/10.1063/1.1704928), *The Stability of Many-Particle Systems*; [Fisher 1964](https://doi.org/10.1007/bf00250473), *The free energy of a macroscopic system*


### Fisher–Ruelle Stability, Ground-State Subadditivity, and Thermodynamic Limits

`PaperLib.Analysis.PotentialTheory.PairPotential.Stability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PotentialTheory/PairPotential/Stability.lean) · 25 public theorems · 12 definitions · 1,292 lines

Flags: 2 formalization caveats

This module develops Fisher–Ruelle thermodynamic stability, quadratic soft-core instability, ground-state subadditivity, and Fekete per-particle ground-state limits for isotropic radial pair potentials on Euclidean space $\mathbb{R}^d$ (`EuclideanSpace ℝ (Fin d)`):

1. **Ruelle stability and cubic-lattice cell packing (`PaperLib.PotentialTheory.PairPotential.IsRuelleStable`)**: linear lower bounds $E_V(X) \ge -B |X|$ on finite point configurations, automatic stability in dimension $0$, the full $d$-dimensional cubic-lattice Fisher–Ruelle theorem `PaperLib.PotentialTheory.PairPotential.isRuelleStable_of_shortRange_power_core` for radial potentials with repulsive power core $c_1 r^{-p}$ and integrable attractive tail $-c_2 r^{-q}$ ($0 < d < q < p$), and specializations to unit-normalized Mie potentials (`PaperLib.PotentialTheory.PairPotential.isRuelleStable_mie`) and Lennard–Jones $(12, 6)$ (`PaperLib.PotentialTheory.PairPotential.isRuelleStable_lennardJones`, `PaperLib.PotentialTheory.PairPotential.isRuelleStable_lennardJones_three`).
2. **Catastrophic instability sharpness**: failure of Ruelle stability in dimensions $d \ge 1$ for negative constant potentials (`PaperLib.PotentialTheory.PairPotential.not_isRuelleStable_const_neg`) and soft-core Morse potentials with $0 < a < \ln 2$ (`PaperLib.PotentialTheory.PairPotential.not_isRuelleStable_morse_of_lt_log_two`).
3. **Ground-state energy, optimal stability constant, and Fekete thermodynamic limit**: the $N$-particle ground-state energy `PaperLib.PotentialTheory.PairPotential.groundEnergy` and optimal stability constant `PaperLib.PotentialTheory.PairPotential.stabilityConst`, universal lower bounds, positive-index subadditivity `PaperLib.PotentialTheory.PairPotential.posSubadditive_groundEnergy` under distant nonpositivity, Fekete convergence `PaperLib.PotentialTheory.PairPotential.tendsto_neg_groundEnergy_div`, and three-dimensional Lennard–Jones specializations including the regular-octahedron bound `PaperLib.PotentialTheory.PairPotential.stabilityConst_lennardJones_three_ge` ($C_{\mathrm{stab}}(3, V_{\mathrm{LJ}}) \ge \frac{211867}{100000}$).

**Main definitions**

- `PaperLib.PotentialTheory.PairPotential.IsRuelleStable`: Ruelle thermodynamic stability predicate $E_V(X) \ge -B|X|$ for finite configurations $X \subset \mathbb{R}^d$.
- `PaperLib.PotentialTheory.PairPotential.groundEnergy`: $N$-particle ground-state infimum energy $E_V^*(N)$ over configurations of cardinality $N$ in $\mathbb{R}^d$.
- `PaperLib.PotentialTheory.PairPotential.stabilityConst`: optimal Ruelle stability constant $C_{\mathrm{stab}}(d, V) = \sup_{N \ge 1} \frac{-E_V^*(N)}{N}$.

**Main results**

- `PaperLib.PotentialTheory.PairPotential.isRuelleStable_zero_dim`, `PaperLib.PotentialTheory.PairPotential.isRuelleStable_of_shortRange_power_core`, `PaperLib.PotentialTheory.PairPotential.isRuelleStable_mie`, `PaperLib.PotentialTheory.PairPotential.isRuelleStable_lennardJones`, `PaperLib.PotentialTheory.PairPotential.isRuelleStable_lennardJones_three`: Fisher–Ruelle stability theorems for repulsive-core power-tail potentials, Mie potentials, and Lennard–Jones.
- `PaperLib.PotentialTheory.PairPotential.not_isRuelleStable_const_neg`, `PaperLib.PotentialTheory.PairPotential.not_isRuelleStable_morse_of_lt_log_two`: soft-core catastrophic quadratic instability theorems.
- `PaperLib.PotentialTheory.PairPotential.neg_stabilityConst_mul_card_le_clusterEnergy`, `PaperLib.PotentialTheory.PairPotential.posSubadditive_groundEnergy`, `PaperLib.PotentialTheory.PairPotential.tendsto_neg_groundEnergy_div`: universal optimal stability inequality, positive-index subadditivity, and Fekete thermodynamic limit.
- `PaperLib.PotentialTheory.PairPotential.groundEnergy_lennardJones_three_nonpos`, `PaperLib.PotentialTheory.PairPotential.tendsto_neg_groundEnergy_lennardJones_three`, `PaperLib.PotentialTheory.PairPotential.stabilityConst_lennardJones_three_ge`: three-dimensional Lennard–Jones ground-state limit and six-atom regular octahedron lower bound.

**Literature-linked results**

- *theorem, close match* — Theorems proved in PaperLib.Analysis.PotentialTheory.PairPotential.Stability: Fisher-Ruelle thermodynamic stability for power-core pair potentials, catastrophic soft-core instability, ground-state subadditivity, and Fekete limit. (25 declarations; Fisher & Ruelle 1966; Fisher 1964)

**Sources**: [Lieb & Loss 2001](https://doi.org/10.1090/gsm/014), *Analysis*; [Armitage & Gardiner 2001](https://doi.org/10.1007/978-1-4471-0233-5), *Classical Potential Theory*; [Fisher & Ruelle 1966](https://doi.org/10.1063/1.1704928), *The Stability of Many-Particle Systems*; [Fisher 1964](https://doi.org/10.1007/bf00250473), *The free energy of a macroscopic system*


### Harmonicity, Subharmonicity, and Maximum Principles for Inverse-Square Potentials

`PaperLib.Analysis.PotentialTheory.PointSourceExtrema` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PotentialTheory/PointSourceExtrema.lean) · 20 public theorems · 0 definitions · 473 lines

This module establishes sign criteria for the Laplacian, harmonicity in dimension four, subharmonicity and superharmonicity across critical dimension four, absence of interior local extrema, and boundary attainment and boundary-only localization of global extrema for the combined inverse-square point-source potential `InnerProductSpace.pointSourcePotential S w x = ∑ i, w i / ‖x - S i‖ ^ 2` in any finite-dimensional real inner product space `E`.

**Main results**

- `InnerProductSpace.laplacian_pointSourcePotential_nonneg`, `InnerProductSpace.laplacian_pointSourcePotential_pos`, `InnerProductSpace.laplacian_pointSourcePotential_nonpos`, `InnerProductSpace.laplacian_pointSourcePotential_neg`, and `InnerProductSpace.laplacian_pointSourcePotential_eq_zero`: sign and vanishing of the Laplacian according to whether `Module.finrank ℝ E` is below, equal to, or above `4`.
- `InnerProductSpace.harmonicAt_pointSourcePotential`, `InnerProductSpace.harmonicOnNhd_pointSourcePotential_compl_range`, and `InnerProductSpace.harmonicContOnCl_pointSourcePotential`: harmonicity away from sources and continuity up to the boundary when `Module.finrank ℝ E = 4`.
- `InnerProductSpace.subharmonicOn_pointSourcePotential` and `InnerProductSpace.subharmonicOn_neg_pointSourcePotential`: continuous subharmonicity for `Module.finrank ℝ E ≤ 4` and superharmonicity for `4 ≤ Module.finrank ℝ E`.
- `InnerProductSpace.not_isLocalMax_pointSourcePotential` and `InnerProductSpace.not_isLocalMin_pointSourcePotential`: absence of local extrema away from positively weighted sources.
- `InnerProductSpace.mem_frontier_of_isMaxOn_pointSourcePotential`, `InnerProductSpace.exists_mem_frontier_isMaxOn_pointSourcePotential`, `InnerProductSpace.mem_frontier_of_isMinOn_pointSourcePotential`, `InnerProductSpace.exists_mem_frontier_isMinOn_pointSourcePotential`, `InnerProductSpace.exists_mem_frontier_isMaxOn_pointSourcePotential_of_nonempty`, `InnerProductSpace.exists_mem_frontier_isMinOn_pointSourcePotential_of_nonempty`, `InnerProductSpace.harmonicOnNhd_and_exists_mem_frontier_extrema_pointSourcePotential`, and `InnerProductSpace.harmonicOnNhd_and_frontier_only_extrema_pointSourcePotential`: boundary attainment and boundary-only localization of global extrema on closures of open sets.
- All results are proved under the standard Lean axioms.

**Literature-linked results**

- *theorem, close match* — Theorems proved in PotentialTheory.PointSourceExtrema: Laplacian sign criteria across critical dimension four, harmonicity, subharmonicity, and boundary-only extrema for inverse-square potentials. (20 declarations; Gilbarg & Trudinger 2001; Varopoulos 1981)

**Sources**: [Armitage & Gardiner 2001](https://doi.org/10.1007/978-1-4471-0233-5), *Classical Potential Theory*; [Protter & Weinberger 1984](https://doi.org/10.1007/978-1-4612-5282-5), *Maximum Principles in Differential Equations*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Varopoulos 1981](https://doi.org/10.1016/0022-1236(81)90015-x), *The Poisson Kernel on positively curved manifolds*


### Inverse-Square Point-Source Potential in Inner Product and Euclidean Spaces

`PaperLib.Analysis.PotentialTheory.PointSourcePotential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PotentialTheory/PointSourcePotential.lean) · 29 public theorems · 1 definitions · 502 lines

Flags: 1 formalization caveat

This module defines and analyzes the combined inverse-square potential `∑ i, w i / ‖x - S i‖ ^ 2` generated by finitely many point sources `S : ι → E` with scalar weights `w : ι → ℝ` in a real inner product space `E` and in `EuclideanSpace ℝ (Fin D)`.

**Main declarations**

- `InnerProductSpace.pointSourcePotential` and algebraic/positivity lemmas (`_def`, `_empty`, `_zero_weight`, `_reindex`, `_single_index`, `_sum_elim`, `_add_weight`, `_smul_weight`, `_nonneg`, `_pos`).
- Regularity and differential calculus in `InnerProductSpace` (`contDiffAt_pointSourcePotential`, `contDiffOn_pointSourcePotential`, `continuousAt_pointSourcePotential`, `continuousOn_pointSourcePotential`, `hasFDerivAt_pointSourcePotential`, `laplacian_pointSourcePotential`).
- Cocompact decay (`tendsto_pointSourcePotential_cocompact`) and local non-constancy (`not_eventuallyEq_const_pointSourcePotential`, `exists_ne_pointSourcePotential_of_isOpen`, `nonempty_and_nontrivial_of_nonconstant_pointSourcePotential`).
- Coordinate expansions (`norm_sq_eq_sum_coord`, `norm_sub_sq_eq_sum_coord`, `pointSourcePotential_eq_sum_coord`), partial derivatives, second derivatives, and Laplacian in `EuclideanSpace ℝ (Fin D)`.
- All results are proved under the standard Lean axioms.

**Literature-linked results**

- *theorem, close match* — Theorems proved in PotentialTheory.PointSourcePotential: Inverse-square point-source potentials in inner product and Euclidean spaces, regularity, cocompact decay, and coordinate Laplacian formulas. (29 declarations; Gilbarg & Trudinger 2001; Doob 2001)

**Sources**: [Armitage & Gardiner 2001](https://doi.org/10.1007/978-1-4471-0233-5), *Classical Potential Theory*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Landkof 1972](https://doi.org/10.1007/978-3-642-65183-0), *Foundations of Modern Potential Theory*; [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Doob 2001](https://doi.org/10.1007/978-3-642-56573-1), *Classical Potential Theory and Its Probabilistic Counterpart*


### Compact Kigami Resistance Forms and Stone–Weierstrass Density

`PaperLib.Analysis.PotentialTheory.ResistanceForm.CompactForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PotentialTheory/ResistanceForm/CompactForm.lean) · 23 public theorems · 2 definitions · 919 lines

Flags: 1 formalization caveat

This module constructs the trace-supremum Kigami resistance form on a resistance metric space `(K, d)`, establishes trace monotonicity, energy-preserving harmonic extension, `1/2`-Hölder regularity, the quadratic parallelogram and bilinear polarization identities, Markovian contraction, pointwise multiplication closure, harmonic point separation, and Stone–Weierstrass density of the finite-energy subalgebra in `C(K, ℝ)` for compact `(K, d)`, all under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Public declarations** (extracted from source; the module docstring lists none)

`traceSupEnergy`, `traceSupEnergy_def`, `tracePolarizedEnergy`, `tracePolarizedEnergy_def`, `networkEnergy_mono_of_kigamiTrace`, `exists_extension_eq_networkEnergy_of_kigamiTrace`, `sq_sub_le_dist_mul_networkEnergy`, `sq_sub_le_dist_mul_traceSupEnergy`, `continuous_of_traceSupEnergy_lt_top`, `traceSupEnergy_const`, `traceSupEnergy_add_const`, `traceSupEnergy_smul`, `traceSupEnergy_smul_lt_top`, `traceSupEnergy_max_zero_le`, `traceSupEnergy_mul_lt_top`, `tracePolarizedEnergy_self`, `tracePolarizedEnergy_symm`, `tracePolarizedEnergy_const_left`, `traceSupEnergy_parallelogram`, `traceSupEnergy_add_lt_top`, `traceSupEnergy_sub_lt_top`, `tracePolarizedEnergy_add_left`, `tracePolarizedEnergy_smul_left`, `exists_finiteEnergy_separating_points`, `dense_finiteEnergy_continuousMap`

**Literature-linked results**

- *theorem, close match* — Theorems proved in PotentialTheory.ResistanceForm.CompactForm: Trace-supremum Kigami resistance forms on compact resistance metric spaces, harmonic extensions, Markovian contraction, and Stone-Weierstrass density. (23 declarations; Kigami 2003; Kigami 2011)

**Sources**: [Kigami 2001](https://doi.org/10.1017/cbo9780511470943), *Analysis on Fractals*; [Soardi 1994](https://doi.org/10.1007/bfb0073995), *Potential Theory on Infinite Networks*; [Kigami 2003](https://doi.org/10.1016/s0022-1236(02)00149-0), *Harmonic analysis for resistance forms*; [Kigami 2011](https://doi.org/10.1090/s0065-9266-2011-00632-5), *Resistance forms, quasisymmetric maps and heat kernel estimates*


### Compact Resistance Metrics, VSRW Hunt Processes, and Spatial Scaling Limits

`PaperLib.Analysis.PotentialTheory.ResistanceForm.CompactResistanceHunt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PotentialTheory/ResistanceForm/CompactResistanceHunt.lean) · 44 public theorems · 12 definitions · 1,254 lines

Flags: 1 formalization caveat

This module develops Kigami resistance metrics on compact spaces, their supremum resistance forms, their Laplace-resolvent Hunt process characterization and uniqueness, the finite-graph variable-speed random walk (VSRW) generator equivalence, Skorokhod-to-compact-uniform transfer at continuous limits, and the Kigami and Croydon scaling-limit pillars.

**Main declarations**

- `PaperLib.Analysis.IsZeroDiagConductance`, `PaperLib.Analysis.IsKigamiResistanceMetric`, `PaperLib.Analysis.traceConductanceWeight`, `PaperLib.Analysis.kigamiResistanceENNReal`, `PaperLib.Analysis.kigamiPolarizedEnergy`, `PaperLib.Analysis.huntResolvent`, `PaperLib.Analysis.skorokhodShift`, `PaperLib.Analysis.skorokhodFiltration`, `PaperLib.Analysis.IsSkorokhodStoppingTime`, `PaperLib.Analysis.IsStoppedPreEvent`, `PaperLib.Analysis.IsResistanceHuntFamily`, `PaperLib.Analysis.IsResistanceHuntFamily.markov_shift_eq`, `PaperLib.Analysis.IsResistanceHuntFamily.chapman_kolmogorov`, `PaperLib.Analysis.isResistanceHuntFamily_unique`.
- `PaperLib.Analysis.IsKigamiResistanceMetric.const_mul`, `PaperLib.Analysis.isKigamiResistanceMetric_twoPoint`, `PaperLib.Analysis.not_isKigamiResistanceMetric_of_nonpos_offDiag`, `PaperLib.Analysis.finite_graph_dirichlet_resolvent_iff_vsrw`.
- `PaperLib.Analysis.compactUniformCadlagDist`, `PaperLib.Analysis.isClosed_setOf_continuous_skorokhodSpace`, `PaperLib.Analysis.tendsto_compactUniformCadlagDist_zero_iff_skorokhod_of_continuous`, `PaperLib.Analysis.ae_tendstoLocallyUniformly_of_ae_skorokhod_continuous`, `PaperLib.Analysis.tendstoInDistribution_of_compactUniform_continuous_functional`.
- `PaperLib.Analysis.kigami_effectiveResistance_isKigamiResistanceMetric`, `PaperLib.Analysis.kigami_exists_resistanceHuntFamily`, `PaperLib.Analysis.croydon_rghpf_resistance_hunt_convergence`, `PaperLib.Analysis.croydon_rghpf_compactUniform_functional_convergence`.

**Literature-linked results**

- *theorem, close match* — VSRW generator equivalence, Hunt-process Laplace resolvent uniqueness, and Kigami-Croydon spatial scaling limits on compact resistance metric spaces. (44 declarations; Kigami 2003; Croydon 2018)

**Sources**: [Kigami 2001](https://doi.org/10.1017/cbo9780511470943), *Analysis on Fractals*; [Ma & Röckner 1992](https://doi.org/10.1007/978-3-642-77739-4), *Introduction to the Theory of (Non-Symmetric) Dirichlet Forms*; [Kigami 2003](https://doi.org/10.1016/s0022-1236(02)00149-0), *Harmonic analysis for resistance forms*; [Croydon 2018](https://doi.org/10.1214/17-aihp861), *Scaling limits of stochastic processes associated with resistance forms*


### Compact Kigami Resistance Resolvents and Feller Semigroups

`PaperLib.Analysis.PotentialTheory.ResistanceForm.CompactResolvent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PotentialTheory/ResistanceForm/CompactResolvent.lean) · 1 public theorems · 5 definitions · 810 lines

Given a compact Kigami resistance metric space `(K, d)` with a finite full-support Borel measure `μ`, this module establishes completeness of the finite-energy Hilbert space, constructs the Riesz resolvent family on `C(K, ℝ)` via the `α`-energy inner product, verifies the resolvent identity, positivity, conservativity, and dense range, and invokes the Hille–Yosida theorem to construct a conservative positive `TauCeti.Semigroups.ContractionSemigroup C(K, ℝ)` whose Laplace resolvent solves the resistance-form weak Euler–Lagrange equation and quadratic variational minimization inequality, all under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Public declarations** (extracted from source; the module docstring lists none)

`exists_conservative_semigroup_of_kigamiTrace`

**Literature-linked results**

- *theorem, close match* — Theorems proved in PotentialTheory.ResistanceForm.CompactResolvent: Completeness of finite-energy Hilbert spaces, Riesz resolvent families, and Hille-Yosida conservative Feller semigroups on compact resistance spaces. (1 declaration; Kigami 2003; Kumagai 2004)

**Sources**: [Kigami 2001](https://doi.org/10.1017/cbo9780511470943), *Analysis on Fractals*; [Soardi 1994](https://doi.org/10.1007/bfb0073995), *Potential Theory on Infinite Networks*; [Pazy 1983](https://doi.org/10.1007/978-1-4612-5561-1), *Semigroups of Linear Operators and Applications to Partial Differential Equations*; [Kigami 2003](https://doi.org/10.1016/s0022-1236(02)00149-0), *Harmonic analysis for resistance forms*; [Kumagai 2004](https://doi.org/10.2977/prims/1145475493), *Heat Kernel Estimates and Parabolic Harnack Inequalities on Graphs and Resistance Forms*


### Finite-Network Kron Trace and Resistance-Metric Uniqueness

`PaperLib.Analysis.PotentialTheory.ResistanceForm.FiniteNetworkTrace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PotentialTheory/ResistanceForm/FiniteNetworkTrace.lean) · 15 public theorems · 4 definitions · 705 lines

Flags: 1 formalization caveat

This module proves the finite-network trace (Kron reduction / Schur complement) and resistance-metric uniqueness theorems for finite symmetric conductance networks under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions and results**

- `PaperLib.ProbabilityTheory.kronElimConductance`, `PaperLib.ProbabilityTheory.restrictedLaplacianMatrix`: one-vertex Kron reduction and basepoint-restricted graph Laplacian matrix.
- `PaperLib.ProbabilityTheory.networkEnergy_eq_zero_iff_const`, `PaperLib.ProbabilityTheory.vertexConductance_pos_of_effectiveConductance_pos`: energy and degree positivity on connected finite networks.
- `PaperLib.ProbabilityTheory.networkEnergy_eq_kronElim_add`, `PaperLib.ProbabilityTheory.effectiveConductance_kronElim`, `PaperLib.ProbabilityTheory.exists_traceConductance_of_effectiveConductance_pos`: Kron energy decomposition and existence of the trace conductance network.
- `PaperLib.ProbabilityTheory.restrictedLaplacianMatrix_isUnit`, `PaperLib.ProbabilityTheory.greenMatrix_apply_eq`, `PaperLib.ProbabilityTheory.eq_of_effectiveResistance_eq`: Green-matrix formula and uniqueness of a zero-diagonal connected conductance network from its effective resistances, with `Fin 2` zero-diagonal sharpness counterexample.

**Literature-linked results**

- *theorem, close match* — Theorems proved in PotentialTheory.ResistanceForm.FiniteNetworkTrace: One-vertex Kron reduction (Schur complement), energy decomposition, Green matrix formula, and uniqueness of conductance networks from effective resistances. (15 declarations; Dorfler & Bullo 2013; Kigami 2003)

**Sources**: [Soardi 1994](https://doi.org/10.1007/bfb0073995), *Potential Theory on Infinite Networks*; [Grigor'yan 2018](https://doi.org/10.1090/ulect/071), *Introduction to Analysis on Graphs*; [Dorfler & Bullo 2013](https://doi.org/10.1109/tcsi.2012.2215780), *Kron Reduction of Graphs With Applications to Electrical Networks*; [Kigami 2003](https://doi.org/10.1016/s0022-1236(02)00149-0), *Harmonic analysis for resistance forms*


### Harmonic Structures, Self-Similar Resistance Forms, and Spectral Exponents

`PaperLib.Analysis.PotentialTheory.ResistanceForm.HarmonicStructure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PotentialTheory/ResistanceForm/HarmonicStructure.lean) · 99 public theorems · 21 definitions · 1,285 lines

Flags: 2 formalization caveats

Kigami harmonic structures, self-similar resistance forms on p.c.f. self-similar sets, spectral exponents, Kigami--Lapidus spectral asymptotics, and an unconditional $O(1)$ renewal theorem for homogeneous recursive bracketing inequalities.

**Main declarations**

- `PaperLib.Analysis.IsDiscreteLaplacian`, `PaperLib.Analysis.levelZeroEnergy`, `PaperLib.Analysis.levelZeroEnergy_eq_half_sum_sq`, `PaperLib.Analysis.levelZeroEnergy_eq_zero_iff`, `PaperLib.Analysis.levelEnergy`, `PaperLib.Analysis.levelEnergy_succ`: discrete Laplacians and level-$n$ energies.
- `PaperLib.Analysis.IsHarmonicStructure`, `PaperLib.Analysis.IsRegularHarmonicStructure`, `PaperLib.Analysis.IsHarmonicStructure.monotone_levelEnergy`, `PaperLib.Analysis.resistanceEnergy`, `PaperLib.Analysis.resistanceEnergyENNReal`, `PaperLib.Analysis.resistanceEnergy_self_similar`, `PaperLib.Analysis.polarizedEnergy`, `PaperLib.Analysis.cellEnergy`, `PaperLib.Analysis.dirichletEnergyOne`, `PaperLib.Analysis.IsSelfSimilarResistanceForm`, `PaperLib.Analysis.IsSelfSimilarResistanceForm.energy_eq_sum_wordsOfLengthFinset`, `PaperLib.Analysis.IsWeakEigenfunction`: harmonic structures and self-similar resistance forms.
- `PaperLib.Analysis.spectralScaleFactor`, `PaperLib.Analysis.spectralPartitionSum`, `PaperLib.Analysis.existsUnique_spectralExponent`, `PaperLib.Analysis.spectralExponent`, `PaperLib.Analysis.homogeneousSpectralExponent`, `PaperLib.Analysis.spectralExponent_eq_homogeneous`, `PaperLib.Analysis.kigamiCharacteristicQuotient`, `PaperLib.Analysis.kigamiCharacteristicQuotient_homogeneous`, `PaperLib.Analysis.IsKigamiLapidusNonLattice`, `PaperLib.Analysis.IsKigamiLapidusLattice`, `PaperLib.Analysis.IsKigamiLatticeRemainderBound`, `PaperLib.Analysis.exists_periodic_profile_of_homogeneous_bracketing`, `PaperLib.Analysis.isKigamiLatticeRemainderBound_one_of_homogeneous_bracketing`: spectral exponents and renewal asymptotics.
- `PaperLib.Analysis.twoPointLaplacian`, `PaperLib.Analysis.isDiscreteLaplacian_twoPoint`, `PaperLib.Analysis.not_isDiscreteLaplacian_zero`, `PaperLib.Analysis.isRegularHarmonicStructure_dyadic`, `PaperLib.Analysis.not_isHarmonicStructure_unit_scale`, `PaperLib.Analysis.not_isRegularHarmonicStructure_unit_scale`, `PaperLib.Analysis.spectralExponent_dyadic_eq_one`, `PaperLib.Analysis.isSelfSimilarResistanceForm_dyadic_affine`, `PaperLib.Analysis.not_isSelfSimilarResistanceForm_dyadic_unit`: concrete `[Nontrivial]` dyadic witnesses.

**Literature-linked results**

- *theorem, close match* — Existence and uniqueness of self-similar resistance forms, non-lattice/lattice Weyl spectral asymptotics, and renewal remainder bounds. (99 declarations; Kigami 1993; Kigami & Lapidus 1993)

**Sources**: [Kigami 2001](https://doi.org/10.1017/cbo9780511470943), *Analysis on Fractals*; [Ma & Röckner 1992](https://doi.org/10.1007/978-3-642-77739-4), *Introduction to the Theory of (Non-Symmetric) Dirichlet Forms*; [Kigami 1993](https://doi.org/10.1090/s0002-9947-1993-1076617-1), *Harmonic Calculus on P.C.F. Self-Similar Sets*; [Kigami & Lapidus 1993](https://doi.org/10.1007/bf02097233), *Weyl's problem for the spectral distribution of Laplacians on P.C.F. self-similar fractals*


### Open-Domain Resistance Energies and Decoupled Cell Bracketing

`PaperLib.Analysis.PotentialTheory.ResistanceForm.ResistanceEnergy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PotentialTheory/ResistanceForm/ResistanceEnergy.lean) · 52 public theorems · 13 definitions · 1,473 lines

Open-domain resistance energies via cell partitions, finite-codimension vertex-vanishing subspaces, decoupled cell direct sums, recursive Dirichlet--Neumann bracketing (for both `N` and `N⁺` with explicit kernel accounting), and a coupled 3-vertex path graph counterexample proving sharpness of kernel accounting.

**Main declarations**

- `PaperLib.Analysis.wordCylinder`, `PaperLib.Analysis.IsPrefixFree`, `PaperLib.Analysis.IsFiniteCellPartition`, `PaperLib.Analysis.IsCountableCellPartition`, `PaperLib.Analysis.openCellEnergy`, `PaperLib.Analysis.sum_cellEnergy_eq_of_isFiniteCellPartition`, `PaperLib.Analysis.openCellEnergy_eq_of_refinement`, `PaperLib.Analysis.openCellEnergy_eq_of_isCountableCellPartition`: symbolic cell partitions and partition-independence of open-domain resistance energy.
- `PaperLib.Analysis.vanishingSubspace`, `PaperLib.Analysis.finite_quotient_vanishingSubspace`, `PaperLib.Analysis.finrank_quotient_vanishingSubspace_le`, `PaperLib.Analysis.finrank_quotient_vanishingSubspace_prod_le`, `PaperLib.Analysis.isClosed_vanishingSubspace`, `PaperLib.Analysis.variationalEigenCount_vanishingSubspace_le`, `PaperLib.Analysis.variationalEigenCount_le_vanishingSubspace_add_card`, `PaperLib.Analysis.posVariationalEigenCount_vanishingSubspace_le`, `PaperLib.Analysis.posVariationalEigenCount_le_vanishingSubspace_add_card`: vertex-vanishing subspaces, finite-codimension bounds, and variational bracketing.
- `PaperLib.Analysis.variationalEigenCount_congr_norm`, `PaperLib.Analysis.decoupledForm`, `PaperLib.Analysis.decoupledMap`, `PaperLib.Analysis.variationalEigenCount_decoupled`, `PaperLib.Analysis.variationalEigenCount_decoupled_homogeneous`, `PaperLib.Analysis.posVariationalEigenCount_decoupled`, `PaperLib.Analysis.posVariationalEigenCount_decoupled_homogeneous`, `PaperLib.Analysis.finrank_ker_decoupledForm`, `PaperLib.Analysis.dirichlet_recursive_bracketing`, `PaperLib.Analysis.neumann_recursive_bracketing`, `PaperLib.Analysis.neumann_recursive_bracketing_of_jump`, `PaperLib.Analysis.posVariationalEigenCount_neumann_recursive_bracketing`, `PaperLib.Analysis.posVariationalEigenCount_neumann_recursive_bound`: decoupled cell direct sums and open-domain Dirichlet--Neumann recursive bracketing.
- `PaperLib.Analysis.pathThreeGraphForm`, `PaperLib.Analysis.pathThreeMassMap`, `PaperLib.Analysis.pathThreeDecoupleEmbed`, `PaperLib.Analysis.pathThreeGraphForm_eq_decoupled`, `PaperLib.Analysis.norm_pathThreeMassMap_eq_decoupled`, `PaperLib.Analysis.isFiniteCellPartition_finTwo_one`, `PaperLib.Analysis.not_isPrefixFree_finTwo`: concrete counterexample and partition witnesses.

**Literature-linked results**

- *theorem, close match* — Recursive Dirichlet-Neumann bracketing inequalities with explicit vertex-kernel accounting and 3-vertex coupled graph witness. (52 declarations; Kigami & Lapidus 1993; Kigami 2011)

**Sources**: [Kigami 2001](https://doi.org/10.1017/cbo9780511470943), *Analysis on Fractals*; [Ma & Röckner 1992](https://doi.org/10.1007/978-3-642-77739-4), *Introduction to the Theory of (Non-Symmetric) Dirichlet Forms*; [Kigami & Lapidus 1993](https://doi.org/10.1007/bf02097233), *Weyl's problem for the spectral distribution of Laplacians on P.C.F. self-similar fractals*; [Kigami 2011](https://doi.org/10.1090/s0065-9266-2011-00632-5), *Resistance forms, quasisymmetric maps and heat kernel estimates*


### Uniform Ambient Resolvent Convergence for Compact Kigami Resistance Spaces

`PaperLib.Analysis.PotentialTheory.ResistanceForm.ResolventConvergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PotentialTheory/ResistanceForm/ResolventConvergence.lean) · 4 public theorems · 1 definitions · 1,285 lines

This module proves:

1. **Finite-subset harmonic extension** (`PaperLib.Analysis.exists_harmonicExtension_of_kigamiTrace`): on any compact nonempty Kigami resistance space `(K, w)`, any prescribed values `u₀ : A₀ → ℝ` on a nonempty finite subset `A₀ ⊆ K` extend to `h : C(K, ℝ)` with `traceSupEnergy w h = ENNReal.ofReal (networkEnergy (w A₀ hA₀) u₀)`.
2. **Quadratic variational characterization** (`PaperLib.Analysis.variational_le_of_kigamiWeakPairing`): the Kigami `α`-resolvent weak Euler–Lagrange pairing implies the strong quadratic variational minimization inequality with `L²(μ)` coercivity remainder `α ∫ (v - u)² dμ`.
3. **Uniform ambient resolvent convergence** (`PaperLib.Analysis.kigami_resolvent_tendsto_of_ambient` and `PaperLib.Analysis.kigami_semigroup_resolvent_tendsto_of_ambient`): given compact Kigami resistance spaces `(Kn n, wn n, μn n)` and `(K, w, μ)` isometrically embedded into a compact metric space `Z` with two-sided Hausdorff proximity and weak measure convergence on `C(Z, ℝ)`, the Kigami `α`-resolvents converge uniformly on nearby points in `Z`.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_harmonicExtension_of_kigamiTrace`, `variational_le_of_kigamiWeakPairing`, `kigami_resolvent_tendsto_of_ambient`, `kigami_semigroup_resolvent_tendsto_of_ambient`

**Literature-linked results**

- *theorem, close match* — Theorems proved in PotentialTheory.ResistanceForm.ResolventConvergence: Finite-subset harmonic extension, quadratic variational inequalities, and uniform ambient resolvent convergence on compact Kigami resistance spaces. (4 declarations; Kigami 2003; Kigami 2011; Kumagai 2004)

**Sources**: [Kigami 2001](https://doi.org/10.1017/cbo9780511470943), *Analysis on Fractals*; [Soardi 1994](https://doi.org/10.1007/bfb0073995), *Potential Theory on Infinite Networks*; [Kigami 2003](https://doi.org/10.1016/s0022-1236(02)00149-0), *Harmonic analysis for resistance forms*; [Kigami 2011](https://doi.org/10.1090/s0065-9266-2011-00632-5), *Resistance forms, quasisymmetric maps and heat kernel estimates*; [Kumagai 2004](https://doi.org/10.2977/prims/1145475493), *Heat Kernel Estimates and Parabolic Harnack Inequalities on Graphs and Resistance Forms*


