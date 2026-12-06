# Spectral — TitchmarshWeyl – WeylVonNeumann

Area `PaperLib.Analysis.Spectral` of DeepMind's PaperLib: 356 modules, 11,732 public theorems, 2,196 definitions. This file is part 5 of 5 (35 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `TitchmarshWeyl/Fundamental` | 88 | Foundational ODE and Entire-Function Theory for 1D Titchmarsh–Weyl Theory |
| `TitchmarshWeyl/HalfLineAlternative` | 22 | Weyl's Alternative and Half-Line ODE Propagator on $(0, \infty)$ |
| `TitchmarshWeyl/HalfLineSchrodinger` | 24 | Minimal 1D Schrödinger Operator on the Half-Line $(0, \infty)$ |
| `TitchmarshWeyl/HalfLineWeyl` | 8 | Weyl's Essential Self-Adjointness Criterion on the Half-Line $(0, \infty)$ |
| `TitchmarshWeyl/HighEnergyAsymptotics` | 3 | High-Energy Asymptotics of `weylMPlus` for Bounded Potentials |
| `TitchmarshWeyl/LimitPointCriteria` | 17 | Limit-Point Criteria, Holomorphy, and Riccati Equation |
| `TitchmarshWeyl/WeylDisks` | 67 | Weyl Disks, Titchmarsh–Weyl $m$-Functions, and Weyl's Limit-Point / Limit-Circle Alternative |
| `TorsionalRigidity/Basic` | 58 | Torsional Rigidity and Torsion Stress Function on `W^{1,2}_0(Ω)` |
| `TorsionalRigidity/BoundaryDistance` | 45 | Boundary-Distance Moments, Profile Test Functions, and Comparison Bounds for Torsional Rigidity |
| `TorsionalRigidity/Ellipsoid` | 24 | Ellipsoid Torsional Rigidity, Rigid-Motion Invariance, and Geometric Bounds |
| `TorsionalRigidity/MultiplyConnected` | 106 | Torsional Rigidity of Multiply Connected Domains |
| `TorsionalRigidity/QuantitativeSaintVenant` | 29 | Pólya–Saint-Venant Inequality, Planar Ellipses, and Quantitative Saint-Venant Stability |
| `TransferCocycle/Convexity` | 12 | Convexity, Acceleration, Schwarz Reflection, and Global Regime Trichotomy |
| `TransferCocycle/Defs` | 42 | Linear $\mathrm{SL}(2, \mathbb{C})$ Transfer Cocycles: Definitions and Symplectic Norm |
| `TransferCocycle/Lyapunov` | 34 | Spectral Radius Criterion, Subadditive Lyapunov Convergence, and Complexified Iterates |
| `UnitCircleDichotomy` | 76 | Unit-Circle Spectral Dichotomy and Complementary Closed Subspaces |
| `UnitaryCircle` | 46 | Circle Spectral Measure, Eigenspaces, and Spectral Riemann–Lebesgue Decay of Unitary Operators |
| `UnitaryGroupObservInterop/UnitaryGroupAdmissibleObservabilityBridge` | 51 | Interoperability Between Unitary $C_0$-Groups, Stone Generators, and Admissible Observability |
| `UnitaryMultiplicity` | 16 | Simple and Continuous Unitary Spectrum and Ergodic Koopman Operators |
| `UnitaryPower` | 34 | Principal-Branch Fractional Powers of Unitary Operators |
| `UnitarySpectralPVM` | 29 | Unitary Spectral Projection-Valued Measures and Circle Multiplication |
| `UnitaryTensorSpectrum` | 37 | Unitary Tensor Spectrum, Circle Convolution Powers, and Symmetric Fock Sectors |
| `VariationalInertia` | 142 | Variational Inertia, Courant–Fischer Min-Max Eigenvalues, and Involution Merging |
| `VectorSpectralMeasure` | 29 | Vector Spectral Measure, Active Spectrum, and Vector Resolvent of Hermitian Matrices |
| `WeightedDiagonalBlock` | 30 | Weighted Hilbert Spaces and Exact Operator Norms of Spectral Block Operators |
| `WeightedHilbertScale` | 93 | Intrinsic Weighted $\ell^2$ Fractional Hilbert Scales |
| `WeightedRobinSteklov/Basic` | 69 | Weighted Robin–Steklov Variational Forms, Symmetry, Coercivity, and Embedding |
| `WeightedRobinSteklov/Spectrum` | 39 | Weighted Robin–Steklov Discrete Spectrum, Parity Eigenfunctions, and Variational Duality |
| `WeightedRobinSteklov/Trace` | 54 | Critical Sobolev Exponents, Coordinate-Split Transfer, and Euclidean Frontier Traces |
| `WellBounded` | 53 | Well-Bounded Operators, Spectral Families, and Type (B) Operators |
| `WeylCriterion` | 6 | Weyl's Criterion for Self-Adjoint Operators and Projection Sums |
| `WeylRemainder` | 11 | Seeley Weyl Remainder Estimates, Eigenvalue Inversion, and One-Dimensional Sharpness |
| `WeylRiesz/LipschitzTube` | 19 | Tubular Frontier and Collar Volume Bounds for Bounded Lipschitz Domains |
| `WeylTitchmarsh/Semigroup` | 51 | Semigroups and Sectorial Resolvents of Upper-Semibounded Self-Adjoint Operators |
| `WeylVonNeumann` | 22 | The Weyl--von Neumann Theorem |

### Foundational ODE and Entire-Function Theory for 1D Titchmarsh–Weyl Theory

`PaperLib.Analysis.Spectral.TitchmarshWeyl.Fundamental` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Spectral/TitchmarshWeyl/Fundamental.lean) · 88 public theorems · 11 definitions · 1,476 lines

Develops the integral Carathéodory ODE theory, Wronskian and Lagrange–Green identities, canonical fundamental solutions $(\theta, \phi)$, Schwarz and reflection symmetries, holomorphic entireness in $\lambda \in \mathbb{C}$, and explicit order-$1/2$ exponential growth bounds for the 1D Schrödinger eigenvalue equation $-u'' + V(x) u = \lambda u$ ($x \in \mathbb{R}$, $\lambda \in \mathbb{C}$) with locally integrable real potential $V \in L^1_{\mathrm{loc}}$.

**Main declarations**

- `TitchmarshWeyl.IsSchrodingerSolOn`, `TitchmarshWeyl.isSchrodingerSolOn_def`, `TitchmarshWeyl.isSchrodingerSolOn_iff`: Carathéodory integral solutions of $-u'' + V u = \lambda u$ on $S \subseteq \mathbb{R}$, with `continuousOn`, `continuousOn_deriv`, `mono`, `zero`, `neg`, `const_mul`, `add`, `sub`, `conj`, `reflect`, `shift_potential`, `of_hasDerivWithinAt`, and `of_hasDerivAt`.
- `TitchmarshWeyl.scalarWronskian_sub_eq_integral`, `TitchmarshWeyl.scalarWronskian_eq_of_isSchrodingerSolOn`, `TitchmarshWeyl.scalarWronskian_eq_of_isSchrodingerSolOn_uIcc`, `TitchmarshWeyl.conj_mul_deriv_sub`, `TitchmarshWeyl.im_conj_mul_deriv_sub`, `TitchmarshWeyl.im_conj_mul_deriv_sub_uIcc`: Lagrange–Green Wronskian identity, constancy of the scalar Wronskian, and imaginary-part Green's identity.
- `TitchmarshWeyl.schrodingerGenerator`, `TitchmarshWeyl.thetaSol`, `TitchmarshWeyl.thetaDeriv`, `TitchmarshWeyl.phiSol`, `TitchmarshWeyl.phiDeriv`: companion operator on $\mathbb{C} \times \mathbb{C}$ and fundamental solutions via `ODE.l1LinearPropagator`, with `@[simp]` initial values at $x_0$, global solution theorems `isSchrodingerSolOn_thetaSol` and `isSchrodingerSolOn_phiSol`, unit Wronskian `scalarWronskian_thetaSol_phiSol` and `thetaSol_mul_phiDeriv_sub_thetaDeriv_mul_phiSol`, Cauchy span `eq_linear_comb_theta_phi` and uniqueness `eqOn_of_isSchrodingerSolOn`, Schwarz symmetry, reality on $\mathbb{R}$, reflection symmetry, and basepoint transition.
- `TitchmarshWeyl.differentiable_thetaSol`, `TitchmarshWeyl.differentiable_thetaDeriv`, `TitchmarshWeyl.differentiable_phiSol`, `TitchmarshWeyl.differentiable_phiDeriv`: holomorphic entireness in $\lambda \in \mathbb{C}$ via uniform convergence of polynomial Picard iterates.
- `TitchmarshWeyl.norm_thetaSol_le_exp_sqrt`, `TitchmarshWeyl.norm_thetaDeriv_le_sqrt_mul_exp_sqrt`, `TitchmarshWeyl.norm_phiSol_le_inv_sqrt_mul_exp_sqrt`, `TitchmarshWeyl.norm_phiDeriv_le_exp_sqrt`, `TitchmarshWeyl.norm_thetaSol_le_exp_rpow_half`, `TitchmarshWeyl.norm_thetaDeriv_le_exp_rpow_half`, `TitchmarshWeyl.norm_phiSol_le_exp_rpow_half`, `TitchmarshWeyl.norm_phiDeriv_le_exp_rpow_half`: order-$1/2$ exponential growth bounds in $\lambda$.
- `TitchmarshWeyl.thetaSol_zero_zero`, `TitchmarshWeyl.phiSol_zero_zero`, `TitchmarshWeyl.thetaSol_zero_sq`, `TitchmarshWeyl.phiSol_zero_sq`, `TitchmarshWeyl.thetaSol_sub_mul_phiSol_zero_neg_sq`: free-particle ($V = 0$) witnesses.

**Literature-linked results**

- *theorem, close match* — Establishes the main estimates, identities, and structural theorems for Caratheodory differential solutions, Wronskians, and entire-function theory for Titchmarsh-Weyl equations. (88 declarations; Hinton & Shaw 1981; Ćurgus & Langer 1989)

**Sources**: [Levitan & Sargsjan 1991](https://doi.org/10.1007/978-94-011-3748-5), *Sturm—Liouville and Dirac Operators*; [Teschl 2012](https://doi.org/10.1090/gsm/140), *Ordinary Differential Equations and Dynamical Systems*; [Teschl 2014](https://doi.org/10.1090/gsm/157), *Mathematical Methods in Quantum Mechanics*; [Hinton & Shaw 1981](https://doi.org/10.1016/0022-0396(81)90002-4), *On Titchmarsh-Weyl M-functions for linear Hamiltonian systems*; [Ćurgus & Langer 1989](https://doi.org/10.1016/0022-0396(89)90112-5), *A Krein space approach to symmetric ordinary differential operators with an indefinite weight function*


### Weyl's Alternative and Half-Line ODE Propagator on $(0, \infty)$

`PaperLib.Analysis.Spectral.TitchmarshWeyl.HalfLineAlternative` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Spectral/TitchmarshWeyl/HalfLineAlternative.lean) · 22 public theorems · 5 definitions · 827 lines

Defines the singular-endpoint limit-point predicates `IsLimitPointZero` (at $0^+$) and `IsLimitPointInfty` (at $+\infty$) on $(0, \infty)$, constructs the truncated-potential half-line propagator `(halfLineSol, halfLineSolDeriv)` solving $-u'' + V u = \lambda u$ across all of $(0, \infty)$ for locally integrable $V \in L^1_{\mathrm{loc}}((0, \infty))$, and establishes Weyl's limit-point / limit-circle alternative at both $0^+$ and $+\infty$.

**Main declarations**

- `TitchmarshWeyl.IsLimitPointZero`, `TitchmarshWeyl.isLimitPointZero_def`, `TitchmarshWeyl.IsLimitPointInfty`, `TitchmarshWeyl.isLimitPointInfty_def`: endpoint limit-point predicates at $0^+$ and $+\infty$.
- `TitchmarshWeyl.halfLineCut`, `TitchmarshWeyl.halfLineCut_def`, `TitchmarshWeyl.halfLineCut_of_le`, `TitchmarshWeyl.locallyIntegrable_halfLineCut`: full-line cutoff extension $V \cdot \mathbf{1}_{[a, \infty)}$ of a potential locally integrable on $(0, \infty)$.
- `TitchmarshWeyl.halfLineSol`, `TitchmarshWeyl.halfLineSolDeriv`, `TitchmarshWeyl.isSchrodingerSolOn_halfLineSol`, `TitchmarshWeyl.eq_halfLineSol_of_isSchrodingerSolOn`, `TitchmarshWeyl.isSchrodingerSolOn_congr_pot`: canonical initial-value propagator on $(0, \infty)$ with prescribed Cauchy data at $x_0 > 0$.
- `TitchmarshWeyl.isLimitPointInfty_iff_isLimitPointPos_cutoff`, `TitchmarshWeyl.isLimitPointInfty_iff_isLimitPointPos_halfLineCut`, `TitchmarshWeyl.isLimitPointInfty_iff_not_both_memLp_Ioi`, `TitchmarshWeyl.isLimitPointZero_iff_not_both_memLp_Ioo`: cutoff equivalence and Weyl's alternative at $+\infty$ and $0^+$.

**Literature-linked results**

- *theorem, close match* — Establishes the main estimates, identities, and structural theorems for Weyl's limit-point/limit-circle alternative and half-line ODE propagators. (22 declarations; Hinton & Shaw 1981; Ćurgus & Langer 1989)

**Sources**: [Levitan & Sargsjan 1991](https://doi.org/10.1007/978-94-011-3748-5), *Sturm—Liouville and Dirac Operators*; [Teschl 2012](https://doi.org/10.1090/gsm/140), *Ordinary Differential Equations and Dynamical Systems*; [Weidmann 1980](https://doi.org/10.1007/978-1-4612-6027-1), *Linear Operators in Hilbert Spaces*; [Hinton & Shaw 1981](https://doi.org/10.1016/0022-0396(81)90002-4), *On Titchmarsh-Weyl M-functions for linear Hamiltonian systems*; [Ćurgus & Langer 1989](https://doi.org/10.1016/0022-0396(89)90112-5), *A Krein space approach to symmetric ordinary differential operators with an indefinite weight function*


### Minimal 1D Schrödinger Operator on the Half-Line $(0, \infty)$

`PaperLib.Analysis.Spectral.TitchmarshWeyl.HalfLineSchrodinger` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Spectral/TitchmarshWeyl/HalfLineSchrodinger.lean) · 24 public theorems · 5 definitions · 1,260 lines

Constructs the minimal 1D Schrödinger operator $T_0 = -\frac{d^2}{dx^2} + V(x)$ on smooth compactly supported test functions $\mathcal{D}((0, \infty), \mathbb{C}) \subset L^2((0, \infty))$ for any measurable real potential $V \in L^2_{\mathrm{loc}}((0, \infty))$, proves density and formal self-adjointness of $T_0$, and characterizes the deficiency subspaces $\ker(T_0^* - \lambda I)$ in terms of Carathéodory $L^2((0, \infty))$ solutions of $-v'' + V v = \lambda v$.

**Main declarations**

- `TitchmarshWeyl.posHalfLine`, `TitchmarshWeyl.csmulPosHalfLineTest`, `TitchmarshWeyl.posHalfLineTestToLp`, `TitchmarshWeyl.posHalfLineTestSubmodule`, `TitchmarshWeyl.injective_ambientToLp_posHalfLine`, `TitchmarshWeyl.denseRange_ambientToLp_posHalfLine`, `TitchmarshWeyl.dense_posHalfLineTestSubmodule`: complex test-function domain on $(0, \infty)$, injective embedding, and density in $L^2((0, \infty); \mathbb{C})$.
- `TitchmarshWeyl.locallyIntegrableOn_of_sq`, `TitchmarshWeyl.memLp_posHalfLineSchrodingerApply`, `TitchmarshWeyl.posHalfLineSchrodingerOp`, `TitchmarshWeyl.posHalfLineSchrodingerOp_domain`, `TitchmarshWeyl.dense_posHalfLineSchrodingerOp_domain`, `TitchmarshWeyl.isFormalAdjoint_posHalfLineSchrodingerOp`: minimal Schrödinger operator $T_0 = -\partial_x^2 + V$ on $\mathcal{D}((0, \infty), \mathbb{C})$, dense domain, and symmetry.
- `TitchmarshWeyl.isSchrodingerSolOn_of_mem_deficiencySubspace`, `TitchmarshWeyl.mem_deficiencySubspace_of_isSchrodingerSolOn`: exact identification of the deficiency subspaces $\ker(T_0^* - \lambda I)$ with $L^2((0, \infty))$ Carathéodory solutions.

**Literature-linked results**

- *theorem, close match* — Establishes the main estimates, identities, and structural theorems for the minimal half-line Schrodinger symmetric operator and deficiency adjoint identities. (24 declarations; Kato 1972; Hinton & Shaw 1981)

**Sources**: [Weidmann 1980](https://doi.org/10.1007/978-1-4612-6027-1), *Linear Operators in Hilbert Spaces*; [Schmüdgen 2012](https://doi.org/10.1007/978-94-007-4753-1), *Unbounded Self-adjoint Operators on Hilbert Space*; [Levitan & Sargsjan 1991](https://doi.org/10.1007/978-94-011-3748-5), *Sturm—Liouville and Dirac Operators*; [Kato 1972](https://doi.org/10.1007/bf02760233), *Schrödinger operators with singular potentials*; [Hinton & Shaw 1981](https://doi.org/10.1016/0022-0396(81)90002-4), *On Titchmarsh-Weyl M-functions for linear Hamiltonian systems*


### Weyl's Essential Self-Adjointness Criterion on the Half-Line $(0, \infty)$

`PaperLib.Analysis.Spectral.TitchmarshWeyl.HalfLineWeyl` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Spectral/TitchmarshWeyl/HalfLineWeyl.lean) · 8 public theorems · 1 definitions · 834 lines

Proves vanishing of the boundary Wronskian terms $\mathrm{Im}(\overline{v(x)}\,v'(x))$ at $0^+$ and $+\infty$ under `IsLimitPointZero` and `IsLimitPointInfty` via nested Weyl disks, characterizes the deficiency subspaces and essential self-adjointness of `posHalfLineSchrodingerOp` (and its negative) by `IsLimitPointZero V ∧ IsLimitPointInfty V`, and supplies concrete limit-circle ($V = 0$) and limit-point ($V(x) = 3 / (4x^2)$) witnesses.

**Main declarations**

- `TitchmarshWeyl.tendsto_im_conj_mul_deriv_atTop_of_isLimitPointInfty`, `TitchmarshWeyl.tendsto_im_conj_mul_deriv_nhdsGT_zero_of_isLimitPointZero`: vanishing of $\mathrm{Im}(\overline{v(x)}\,v'(x))$ at limit-point endpoints for $L^2$ solutions.
- `TitchmarshWeyl.deficiencyPlus_posHalfLineSchrodingerOp_eq_bot_iff`, `TitchmarshWeyl.deficiencyMinus_posHalfLineSchrodingerOp_eq_bot_iff`, `TitchmarshWeyl.isEssentiallySelfAdjoint_posHalfLineSchrodingerOp_iff`, `TitchmarshWeyl.isEssentiallySelfAdjoint_neg_posHalfLineSchrodingerOp_iff`: Weyl's essential self-adjointness criterion for the minimal Schrödinger operator on $(0, \infty)$.
- `TitchmarshWeyl.not_isEssentiallySelfAdjoint_posHalfLineSchrodingerOp_zero`, `TitchmarshWeyl.isEssentiallySelfAdjoint_posHalfLineSchrodingerOp_three_fourths_inv_sq`: concrete witnesses for $V = 0$ and $V(x) = 3 / (4x^2)$.

**Literature-linked results**

- *theorem, close match* — Establishes the main estimates, identities, and structural theorems for Weyl's essential self-adjointness criterion on the half-line via vanishing boundary Wronskians. (8 declarations; Hinton & Shaw 1981; Ćurgus & Langer 1989; Kato 1972)

**Sources**: [Weidmann 1980](https://doi.org/10.1007/978-1-4612-6027-1), *Linear Operators in Hilbert Spaces*; [Schmüdgen 2012](https://doi.org/10.1007/978-94-007-4753-1), *Unbounded Self-adjoint Operators on Hilbert Space*; [Levitan & Sargsjan 1991](https://doi.org/10.1007/978-94-011-3748-5), *Sturm—Liouville and Dirac Operators*; [Hinton & Shaw 1981](https://doi.org/10.1016/0022-0396(81)90002-4), *On Titchmarsh-Weyl M-functions for linear Hamiltonian systems*; [Ćurgus & Langer 1989](https://doi.org/10.1016/0022-0396(89)90112-5), *A Krein space approach to symmetric ordinary differential operators with an indefinite weight function*; [Kato 1972](https://doi.org/10.1007/bf02760233), *Schrödinger operators with singular potentials*


### High-Energy Asymptotics of `weylMPlus` for Bounded Potentials

`PaperLib.Analysis.Spectral.TitchmarshWeyl.HighEnergyAsymptotics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Spectral/TitchmarshWeyl/HighEnergyAsymptotics.lean) · 3 public theorems · 1 definitions · 775 lines

Establishes quantitative high-energy asymptotics $m_+(x_0, \lambda) = -\sqrt{-\lambda} + O(1)$ and vertical-ray convergence $m_+(x_0, x + \mathrm{i} y) + \sqrt{-(x + \mathrm{i} y)} \to 0$ as $y \to +\infty$ for essentially bounded real potentials $V \in L^\infty(\mathbb{R})$ via Banach fixed-point contraction on the half-line Dirichlet Green's kernel.

**Main declarations**

- `TitchmarshWeyl.norm_weylMPlus_add_sqrt_neg_le`: quantitative resolvent-kernel bound $\|m_+(x_0, \lambda) + (-\lambda)^{1/2}\| \le 2 \|V\|_{L^\infty} / \mathrm{Re}((-\lambda)^{1/2})$ for $\mathrm{Im}(\lambda) > 0$ and $2 \|V\|_{L^\infty} \le (\mathrm{Re}((-\lambda)^{1/2}))^2$.
- `TitchmarshWeyl.tendsto_weylMPlus_add_sqrt_neg_zero`: general filter convergence $m_+(x_0, \lambda) + (-\lambda)^{1/2} \to 0$ as $\mathrm{Re}((-\lambda)^{1/2}) \to +\infty$.
- `TitchmarshWeyl.tendsto_weylMPlus_add_sqrt_neg_zero_im`: convergence along vertical rays $\lambda = x + \mathrm{i} y$ as $y \to +\infty$.

**Literature-linked results**

- *theorem, close match* — Establishes the main estimates, identities, and structural theorems for high-energy spectral asymptotics of the Titchmarsh-Weyl m-function for bounded potentials. (3 declarations; Hinton & Shaw 1981; Ćurgus & Langer 1989)

**Sources**: [Levitan & Sargsjan 1991](https://doi.org/10.1007/978-94-011-3748-5), *Sturm—Liouville and Dirac Operators*; [Teschl 2014](https://doi.org/10.1090/gsm/157), *Mathematical Methods in Quantum Mechanics*; [Davies 1995](https://doi.org/10.1017/cbo9780511623721), *Spectral Theory and Differential Operators*; [Hinton & Shaw 1981](https://doi.org/10.1016/0022-0396(81)90002-4), *On Titchmarsh-Weyl M-functions for linear Hamiltonian systems*; [Ćurgus & Langer 1989](https://doi.org/10.1016/0022-0396(89)90112-5), *A Krein space approach to symmetric ordinary differential operators with an indefinite weight function*


### Limit-Point Criteria, Holomorphy, and Riccati Equation

`PaperLib.Analysis.Spectral.TitchmarshWeyl.LimitPointCriteria` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Spectral/TitchmarshWeyl/LimitPointCriteria.lean) · 17 public theorems · 0 definitions · 1,106 lines

Establishes sufficient limit-point criteria at $\\pm\\infty$ (the Reed–Simon comparison criterion, quadratic lower bounds, semiboundedness, and $L^\\infty(\\mathbb{R})$ potentials), holomorphy of the Titchmarsh–Weyl $m$-functions $m_\\pm(x_0, \\lambda)$ on $\\mathbb{C} \\setminus \\mathbb{R}$, and the logarithmic-derivative identity and Riccati differential and integral equations in $x_0$.

**Main declarations**

- `TitchmarshWeyl.isLimitPointPos_of_bound_below_pos_deriv`, `TitchmarshWeyl.isLimitPointNeg_of_bound_below_neg_deriv`: Reed–Simon limit-point criteria at $+\\infty$ and $-\\infty$ for potentials bounded below by $-M(x)$ with $\\int M^{-1/2} = \\infty$ and $|M'| / M^{3/2}$ bounded.
- `TitchmarshWeyl.isLimitPointPos_of_quad_lower_bound`, `TitchmarshWeyl.isLimitPointNeg_of_quad_lower_bound`, `TitchmarshWeyl.isLimitPointPos_of_bddBelow_on`, `TitchmarshWeyl.isLimitPointNeg_of_bddBelow_on`, `TitchmarshWeyl.isLimitPointPos_of_memLp_top`, `TitchmarshWeyl.isLimitPointNeg_of_memLp_top`: quadratic lower-bound ($V(x) \\ge -k x^2$), semibounded, and $L^\\infty(\\mathbb{R})$ limit-point corollaries.
- `TitchmarshWeyl.tendstoLocallyUniformlyOn_dirichletM_weylMPlus`, `TitchmarshWeyl.differentiableOn_weylMPlus`, `TitchmarshWeyl.differentiableOn_weylMMinus`: locally uniform convergence of finite-interval Dirichlet $m$-functions and holomorphy of $m_\\pm(x_0, \\cdot)$ on $\\mathbb{C} \\setminus \\mathbb{R}$ in the limit-point case.
- `TitchmarshWeyl.weylSolPlus_ne_zero`, `TitchmarshWeyl.eq_weylMPlus_of_weylSolPlus`, `TitchmarshWeyl.weylSolMinus_ne_zero`, `TitchmarshWeyl.eq_weylMMinus_of_weylSolMinus`, `TitchmarshWeyl.riccati_integral_weylMPlus`, `TitchmarshWeyl.hasDerivAt_weylMPlus`: non-vanishing of Weyl solutions, $m_\\pm(x, \\lambda) = \\psi'_\\pm(x) / \\psi_\\pm(x)$, and the integral and differential Riccati equations in $x$.

**Literature-linked results**

- *theorem, close match* — Establishes the main estimates, identities, and structural theorems for limit-point sufficiency criteria, holomorphy of m-functions, and the Riccati differential equation. (17 declarations; Hinton & Shaw 1981; Ćurgus & Langer 1989; Kato 1972)

**Sources**: [Levitan & Sargsjan 1991](https://doi.org/10.1007/978-94-011-3748-5), *Sturm—Liouville and Dirac Operators*; [Weidmann 1980](https://doi.org/10.1007/978-1-4612-6027-1), *Linear Operators in Hilbert Spaces*; [Schmüdgen 2012](https://doi.org/10.1007/978-94-007-4753-1), *Unbounded Self-adjoint Operators on Hilbert Space*; [Hinton & Shaw 1981](https://doi.org/10.1016/0022-0396(81)90002-4), *On Titchmarsh-Weyl M-functions for linear Hamiltonian systems*; [Ćurgus & Langer 1989](https://doi.org/10.1016/0022-0396(89)90112-5), *A Krein space approach to symmetric ordinary differential operators with an indefinite weight function*; [Kato 1972](https://doi.org/10.1007/bf02760233), *Schrödinger operators with singular potentials*


### Weyl Disks, Titchmarsh–Weyl $m$-Functions, and Weyl's Limit-Point / Limit-Circle Alternative

`PaperLib.Analysis.Spectral.TitchmarshWeyl.WeylDisks` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Spectral/TitchmarshWeyl/WeylDisks.lean) · 67 public theorems · 12 definitions · 1,481 lines

Flags: 5 formalization caveats

Develops the geometric Weyl-disk theory on $\mathbb{C} \setminus \mathbb{R}$, the canonical Titchmarsh–Weyl $m$-functions $m_\pm(x_0, \lambda)$ and $L^2$ Weyl solutions $\psi_\pm(x; x_0, \lambda)$, and Weyl's limit-point / limit-circle alternative for the 1D Schrödinger operator $L = -\partial_x^2 + V(x)$ with $V \in L^1_{\mathrm{loc}}(\mathbb{R})$.

**Main declarations**

- `TitchmarshWeyl.memLp_two_Ici_iff_bddAbove_integral`, `TitchmarshWeyl.tendsto_integral_norm_sq_Ici`, `TitchmarshWeyl.integral_norm_sq_Ici_eq_sSup`, `TitchmarshWeyl.memLp_two_Iic_iff_reflect`: half-line $L^2([x_0, \infty))$ bounded-integral characterization and reflection duality between $L^2((-\infty, x_0])$ and $L^2([x_0, \infty))$.
- `TitchmarshWeyl.dirichletM`, `TitchmarshWeyl.dirichletM_def`, `TitchmarshWeyl.integral_norm_sq_phiSol_pos`, `TitchmarshWeyl.integral_norm_sq_thetaSol_add_mul_phiSol_pos`, `TitchmarshWeyl.phiSol_ne_zero_of_im_ne_zero`, `TitchmarshWeyl.differentiableOn_dirichletM`, `TitchmarshWeyl.im_dirichletM`, `TitchmarshWeyl.im_dirichletM_of_lt`, `TitchmarshWeyl.conj_dirichletM`, `TitchmarshWeyl.dirichletM_reflect`: finite-interval Dirichlet $m$-function $m_D(x_0, b, \lambda) = -\theta(b) / \phi(b)$, strict positivity of fundamental square integrals, non-vanishing denominator off $\mathbb{R}$, holomorphy, Herglotz imaginary-part identities, Schwarz symmetry, and reflection duality.
- `TitchmarshWeyl.weylCenter`, `TitchmarshWeyl.weylRadius`, `TitchmarshWeyl.weylDisk`, `TitchmarshWeyl.weylDisk_eq_closedBall`, `TitchmarshWeyl.dirichletM_mem_weylSphere`, `TitchmarshWeyl.dirichletM_mem_weylDisk`, `TitchmarshWeyl.weylDisk_anti`, `TitchmarshWeyl.conj_mem_weylDisk_iff`, `TitchmarshWeyl.nonempty_iInter_weylDisk`: nested compact Weyl disks $D_b(x_0, \lambda) = \overline{B}(c_b(x_0, \lambda), r_b(x_0, \lambda))$ and Cantor intersection nonemptiness.
- `TitchmarshWeyl.weylMPlus`, `TitchmarshWeyl.weylMMinus`, `TitchmarshWeyl.weylSolPlus`, `TitchmarshWeyl.weylSolPlusDeriv`, `TitchmarshWeyl.weylSolMinus`, `TitchmarshWeyl.weylSolMinusDeriv`, `TitchmarshWeyl.memLp_weylSolPlus`, `TitchmarshWeyl.im_weylMPlus_pos`, `TitchmarshWeyl.memLp_weylSolMinus`, `TitchmarshWeyl.im_weylMMinus_neg`, `TitchmarshWeyl.exists_weylSol_right`, `TitchmarshWeyl.exists_weylSol_left`: canonical right/left Weyl $m$-functions and $L^2$ Weyl solutions.
- `TitchmarshWeyl.IsLimitPointPos`, `TitchmarshWeyl.IsLimitPointNeg`, `TitchmarshWeyl.isLimitPointNeg_iff_reflect`, `TitchmarshWeyl.memLp_of_memLp_thetaSol_phiSol`, `TitchmarshWeyl.isLimitPointPos_of_exists_not_memLp`, `TitchmarshWeyl.eqOn_weylSolPlus_of_memLp`, `TitchmarshWeyl.eq_weylMPlus_of_memLp`, `TitchmarshWeyl.eq_weylMMinus_of_memLp`, `TitchmarshWeyl.not_memLp_phiSol_of_isLimitPointPos`, `TitchmarshWeyl.tendsto_weylRadius_zero`, `TitchmarshWeyl.tendsto_dirichletM_weylMPlus`, `TitchmarshWeyl.conj_weylMPlus`, `TitchmarshWeyl.conj_weylMMinus`: Weyl's alternative, invariance in $(x_0, \lambda)$, uniqueness of the $L^2$ Weyl solution, radius collapse $r_b \to 0$, convergence $m_D(x_0, b, \lambda) \to m_+(x_0, \lambda)$, and Schwarz symmetry.
- `TitchmarshWeyl.isLimitPointPos_zero`, `TitchmarshWeyl.weylMPlus_zero_neg_sq`, `TitchmarshWeyl.exists_not_isLimitPointPos`: free-particle limit-point witness and rapid negative potential $V(x) = 1 - e^{4x}$ limit-circle witness.

**Literature-linked results**

- *theorem, close match* — Establishes the main estimates, identities, and structural theorems for nested Weyl disks, Titchmarsh-Weyl m-functions, and the limit-point/limit-circle alternative. (67 declarations; Hinton & Shaw 1981; Ćurgus & Langer 1989)

**Sources**: [Levitan & Sargsjan 1991](https://doi.org/10.1007/978-94-011-3748-5), *Sturm—Liouville and Dirac Operators*; [Teschl 2012](https://doi.org/10.1090/gsm/140), *Ordinary Differential Equations and Dynamical Systems*; [Weidmann 1980](https://doi.org/10.1007/978-1-4612-6027-1), *Linear Operators in Hilbert Spaces*; [Hinton & Shaw 1981](https://doi.org/10.1016/0022-0396(81)90002-4), *On Titchmarsh-Weyl M-functions for linear Hamiltonian systems*; [Ćurgus & Langer 1989](https://doi.org/10.1016/0022-0396(89)90112-5), *A Krein space approach to symmetric ordinary differential operators with an indefinite weight function*


### Torsional Rigidity and Torsion Stress Function on `W^{1,2}_0(Ω)`

`PaperLib.Analysis.Spectral.TorsionalRigidity.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Spectral/TorsionalRigidity/Basic.lean) · 58 public theorems · 8 definitions · 1,251 lines

Flags: 2 formalization caveats

Variational theory of Saint-Venant torsional rigidity `T(Ω)` and the weak torsion stress equation `-Δu = 1` in `W^{1,2}_0(Ω) = TauCeti.W1p0 volume Ω 2` for open sets `Ω ⊆ ℝ^d` (`d : ℕ`).

**Main declarations**

- `TauCeti.PDE.torsionPairing`, `TauCeti.PDE.torsionFunctional`, `TauCeti.PDE.torsionRayleighQuotient`, `TauCeti.PDE.IsTorsionStressFunction`, `TauCeti.PDE.torsionalRigidity`: Saint-Venant linear pairing, quadratic torsion functional, torsional Rayleigh quotient, weak torsion stress predicate, and elasticity-normalized torsional rigidity `T(Ω)`.
- `TauCeti.PDE.not_bddAbove_range_torsionFunctional_dim_zero`: positive-dimension necessity witness showing `torsionFunctional` is unbounded above on `⊤ : Opens (EuclideanSpace ℝ (Fin 0))`.
- `TauCeti.PDE.torsionStressFunction`, `TauCeti.PDE.isTorsionStressFunction_torsionStressFunction`, `TauCeti.PDE.eq_torsionStressFunction_of_isTorsionStressFunction`, `TauCeti.PDE.existsUnique_isTorsionStressFunction`, `TauCeti.PDE.value_torsionStressFunction_ae_nonneg`, `TauCeti.PDE.dirichletEnergy_torsionStressFunction`, `TauCeti.PDE.torsionFunctional_eq_sub_dirichletEnergy`: existence, uniqueness, a.e. nonnegativity, energy identity, and completion of the square for the stress function on bounded domains in dimension `d ≥ 1`.
- `TauCeti.PDE.torsionalRigidity_eq_four_mul_integral_torsionStressFunction`, `TauCeti.PDE.torsionalRigidity_eq_four_mul_dirichletEnergy_torsionStressFunction`, `TauCeti.PDE.four_mul_torsionFunctional_le_torsionalRigidity`, `TauCeti.PDE.torsionalRigidity_eq_four_mul_sSup_torsionRayleighQuotient`, `TauCeti.PDE.torsionalRigidity_mono`, `TauCeti.PDE.torsionalRigidity_translate`, `TauCeti.PDE.torsionalRigidity_dilate`, `TauCeti.PDE.torsionalRigidity_nonneg`, `TauCeti.PDE.torsionalRigidity_bot`, `TauCeti.PDE.torsionalRigidity_pos`: variational characterizations and geometric properties of `T(Ω)`.
- `TauCeti.PDE.ballOpen`, `TauCeti.PDE.value_torsionStressFunction_ball_ae`, `TauCeti.PDE.gradient_torsionStressFunction_ball_ae`, `TauCeti.PDE.torsionalRigidity_ball`, `TauCeti.PDE.not_isTorsionStressFunction_zero_ball`: exact torsion stress function and torsional rigidity of an open Euclidean ball `B(x₀, R) ⊆ ℝ^d`, plus `[Nontrivial]` separation witnesses.

**Literature-linked results**

- *theorem, close match* — Establishes the main estimates, identities, and structural theorems for Saint-Venant torsional rigidity and weak torsion stress variational problems. (58 declarations; Pólya 1948; Payne 1967; Talenti 1976; Toupin 1965)

**Sources**: [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Lieb & Loss 2001](https://doi.org/10.1090/gsm/014), *Analysis*; [Pólya 1948](https://doi.org/10.1090/qam/26817), *Torsional rigidity, principal frequency, electrostatic capacity and symmetrization*; [Payne 1967](https://doi.org/10.1137/1009070), *Isoperimetric Inequalities and Their Applications*; [Talenti 1976](https://doi.org/10.1007/bf02418013), *Best constant in Sobolev inequality*; [Toupin 1965](https://doi.org/10.1007/bf00282253), *Saint-Venant's Principle*


### Boundary-Distance Moments, Profile Test Functions, and Comparison Bounds for Torsional Rigidity

`PaperLib.Analysis.Spectral.TorsionalRigidity.BoundaryDistance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Spectral/TorsionalRigidity/BoundaryDistance.lean) · 45 public theorems · 5 definitions · 1,165 lines

Flags: 1 formalization caveat

Boundary-distance geometry (`δ_Ω`, inradius `ρ(Ω)`, second boundary-distance moment `I_2(Ω)`), Lipschitz boundary-distance profile test functions `φ ∘ δ_Ω ∈ W^{1,2}_0(Ω)`, the universal dimension-free lower bound `I_2(Ω) ≤ T(Ω)`, the pointwise parabolic barrier and Bañuelos–van den Berg–Carroll lower bound `(2 / d) I_2(Ω) ≤ T(Ω)`, and exact Euclidean ball formulas `T(B(x₀, R)) = (2 (d + 1) / d) I_2(B(x₀, R))` for open sets `Ω ⊆ ℝ^d`.

**Main declarations**

- `TauCeti.PDE.boundaryDist`, `TauCeti.PDE.inradius`, `TauCeti.PDE.boundaryDistMoment`: distance to the complement `δ_Ω(x) = dist(x, Ωᶜ)`, domain inradius `ρ(Ω) = sup_{x ∈ Ω} δ_Ω(x)`, and second boundary-distance moment `I_2(Ω) = ∫_Ω δ_Ω(x)² dx`.
- `TauCeti.PDE.boundaryDist_eq_infDist_frontier_of_mem`, `TauCeti.PDE.boundaryDistMoment_eq_integral_infDist_frontier_sq`: frontier-distance bridge on bounded open domains in dimension `d ≥ 1`.
- `TauCeti.PDE.boundaryDistMoment_nonneg`, `TauCeti.PDE.boundaryDistMoment_bot`, `TauCeti.PDE.boundaryDistMoment_pos`, `TauCeti.PDE.boundaryDistMoment_mono`, `TauCeti.PDE.boundaryDistMoment_translate`, `TauCeti.PDE.boundaryDistMoment_dilate`: basic positivity, domain monotonicity, translation invariance, and scaling of `I_2(Ω)`.
- `TauCeti.PDE.boundaryDistProfileW1p0`, `TauCeti.PDE.value_boundaryDistProfileW1p0_ae`, `TauCeti.PDE.norm_gradient_boundaryDistProfileW1p0_ae`, `TauCeti.PDE.norm_gradient_boundaryDistProfileW1p0_le_ae`, `TauCeti.PDE.integrableOn_two_mul_profile_sub_deriv_sq`, `TauCeti.PDE.four_mul_integral_profile_le_torsionalRigidity`: Lipschitz boundary-distance profile embedding `φ ∘ δ_Ω ∈ W^{1,2}_0(Ω)`, weak gradient norm identity `‖∇(φ ∘ δ_Ω)‖ = |φ'(δ_Ω)|` a.e., and variational lower bound.
- `TauCeti.PDE.boundaryDistMoment_le_torsionalRigidity`, `TauCeti.PDE.boundaryDist_sq_div_two_mul_le_torsionStressFunction_ae`, `TauCeti.PDE.two_div_dim_mul_boundaryDistMoment_le_torsionalRigidity`: universal dimension-free lower bound `I_2(Ω) ≤ T(Ω)`, pointwise parabolic barrier `δ_Ω(x)² / (2d) ≤ u_Ω(x)` a.e., and Bañuelos–van den Berg–Carroll lower bound `(2 / d) I_2(Ω) ≤ T(Ω)`.
- `TauCeti.PDE.boundaryDist_ballOpen_of_mem`, `TauCeti.PDE.inradius_ballOpen`, `TauCeti.PDE.boundaryDistMoment_ball`, `TauCeti.PDE.torsionalRigidity_ball_eq_mul_boundaryDistMoment`, `TauCeti.PDE.two_div_dim_mul_boundaryDistMoment_lt_torsionalRigidity_unitBall`: exact Euclidean ball formulas and strict suboptimality witness for the `2 / d` constant on balls.

**Literature-linked results**

- *theorem, close match* — Establishes the main estimates, identities, and structural theorems for boundary-distance moments, inradius bounds, and comparison estimates for torsional rigidity. (45 declarations; Pólya 1948; Payne & Weinberger 1961; Bañuelos, Van Den Berg & Carroll 2002; Bañuelos & Carroll 1994)

**Sources**: [Fraenkel 2000](https://doi.org/10.1017/cbo9780511569203), *An Introduction to Maximum Principles and Symmetry in Elliptic Problems*; [Ziemer 1989](https://doi.org/10.1007/978-1-4612-1015-3), *Weakly Differentiable Functions*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Pólya 1948](https://doi.org/10.1090/qam/26817), *Torsional rigidity, principal frequency, electrostatic capacity and symmetrization*; [Payne & Weinberger 1961](https://doi.org/10.1016/0022-247x(61)90031-2), *Some isoperimetric inequalities for membrane frequencies and torsional rigidity*; [Bañuelos, Van Den Berg & Carroll 2002](https://doi.org/10.1112/s0024610702003460), *Torsional Rigidity and Expected Lifetime of Brownian Motion*; [Bañuelos & Carroll 1994](https://doi.org/10.1215/s0012-7094-94-07517-0), *Brownian motion and the fundamental frequency of a drum*


### Ellipsoid Torsional Rigidity, Rigid-Motion Invariance, and Geometric Bounds

`PaperLib.Analysis.Spectral.TorsionalRigidity.Ellipsoid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Spectral/TorsionalRigidity/Ellipsoid.lean) · 24 public theorems · 5 definitions · 1,457 lines

Exact torsional rigidity of axis-aligned ellipsoids, rigid-motion invariance, the de Saint-Venant isoperimetric inequality, the convex slab-width upper bound, and planar removable-singularity invariance for `TauCeti.PDE.torsionalRigidity`.

**Main declarations**

- `TorsionalRigidity.openEllipsoidOpen`, `TorsionalRigidity.openEllipsoidOpen_def`, `TorsionalRigidity.coe_openEllipsoidOpen`, `TorsionalRigidity.mem_openEllipsoidOpen`, `TorsionalRigidity.isBounded_openEllipsoidOpen`, `TorsionalRigidity.nonempty_openEllipsoidOpen`, `TorsionalRigidity.convex_openEllipsoidOpen`, `TorsionalRigidity.volume_real_openEllipsoidOpen`, `TorsionalRigidity.inradius_openEllipsoidOpen`: `Opens` wrapper and geometric API for `Convex.openEllipsoid`.
- `TorsionalRigidity.inradius_eq_convexInradius`: identification of `TauCeti.PDE.inradius` with `Convex.inradius`.
- `TorsionalRigidity.mapOpens`, `TorsionalRigidity.torsionalRigidity_mapOpens`: image of an open set under an affine isometry equivalence and invariance of `T(Ω)` under rigid motions.
- `TorsionalRigidity.value_torsionStressFunction_openEllipsoid_ae`, `TorsionalRigidity.torsionalRigidity_openEllipsoid`: exact torsion stress function and torsional rigidity of an axis-aligned ellipsoid.
- `TorsionalRigidity.torsionalRigidity_le_symmetrizedBall`, `TorsionalRigidity.torsionalRigidity_le_saintVenant_volume`: de Saint-Venant isoperimetric inequality in symmetrized-ball and volume-power forms.
- `TorsionalRigidity.torsionalRigidity_le_slab_width`: `T(Ω) / 4 ≤ (w² / 12) |Ω|` for bounded convex open sets contained in a slab of width `w`.
- `TorsionalRigidity.torsionalRigidity_sdiff_singleton_finTwo`, `TorsionalRigidity.torsionalRigidity_sdiff_finset_finTwo`: invariance of planar torsional rigidity under removal of a point or finite set.

**Literature-linked results**

- *theorem, close match* — Establishes the main estimates, identities, and structural theorems for exact torsional rigidity of ellipsoids, rigid-motion invariance, and Polya-Saint-Venant bounds. (24 declarations; Pólya 1948; Payne 1967; Knowles 1966; Toupin 1965)

**Sources**: [Fraenkel 2000](https://doi.org/10.1017/cbo9780511569203), *An Introduction to Maximum Principles and Symmetry in Elliptic Problems*; [Lieb & Loss 2001](https://doi.org/10.1090/gsm/014), *Analysis*; [Courant & Hilbert 1954](https://doi.org/10.1002/9783527617234), *Methods of Mathematical Physics*; [Pólya 1948](https://doi.org/10.1090/qam/26817), *Torsional rigidity, principal frequency, electrostatic capacity and symmetrization*; [Payne 1967](https://doi.org/10.1137/1009070), *Isoperimetric Inequalities and Their Applications*; [Knowles 1966](https://doi.org/10.1007/bf00253046), *On Saint-Venant's principle in the two-dimensional linear theory of elasticity*; [Toupin 1965](https://doi.org/10.1007/bf00282253), *Saint-Venant's Principle*


### Torsional Rigidity of Multiply Connected Domains

`PaperLib.Analysis.Spectral.TorsionalRigidity.MultiplyConnected` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Spectral/TorsionalRigidity/MultiplyConnected.lean) · 106 public theorems · 19 definitions · 1,471 lines

Flags: 4 formalization caveats

Variational theory of Saint-Venant torsional rigidity on bounded multiply connected domains `Ω = G \ ⋃ i, closure (holes i) ⊆ ℝ^d` (`d : ℕ`), directly on canonical `TauCeti.W1p0 volume G 2` carriers following Pólya–Weinstein (1950) and Buonocore (1989).

**Main declarations**

- **Multiply connected domains**: `holeUnion`, `multiplyConnectedSet`, `multiplyConnectedOpen`, `IsMultiplyConnectedDomain`, `volume_frontier_eq_zero_of_isLipschitzDomain`, `volume_closure_eq_of_isLipschitzDomain`, `IsMultiplyConnectedDomain.volume_holeUnion_eq_sum`, `IsMultiplyConnectedDomain.volume_multiplyConnectedSet_add_holeUnion`.
- **Admissible Sobolev subspace**: `IsConstOnHoles`, `constOnHolesSubmodule`, `isClosed_constOnHolesSubmodule`, Stampacchia lattice/truncation closure (`posPart`, `posPartAbove`, `negPart`, `abs`, `sup`, `inf`, `min_const`), `gradient_ae_eq_zero_on_hole`.
- **Multiply-connected torsional rigidity**: `mcTorsionRayleigh`, `mcTorsionalRigidity`, `IsMcTorsionStressFunction`, `existsUnique_isMcTorsionStressFunction`, `mcTorsionStressFunction`, `mcTorsionStressFunction_ae_nonneg`, `dirichletEnergy_mcTorsionStressFunction`, `mcTorsionalRigidity_eq_torsionPairing`, `mcTorsionalRigidity_eq_dirichletEnergy`, `mcTorsionalRigidity_eq_sSup_rayleigh`, `four_mul_mcTorsionalRigidity_empty_holes`, `four_mul_mcTorsionalRigidity_le_torsionalRigidity`.
- **Weighted rigidity**: `weightedEnergy`, `weightedMcTorsionRayleigh`, `weightedMcTorsionalRigidity`, `weightedMcTorsionalRigidity_one_eq_mcTorsionalRigidity`, `weightedMcTorsionalRigidity_anti_matrix`.
- **Concentric annulus & witnesses**: `annulusTorsionProfile`, `annulusTorsionStressFunction`, `isMcTorsionStressFunction_annulusTorsionStressFunction`, `mcTorsionalRigidity_concentricAnnulus`, `mcTorsionalRigidity_concentricAnnulus_volume`, `mcTorsionalRigidity_planarAnnulus`, `isMultiplyConnectedDomain_concentricAnnulus`, `mcTorsionalRigidity_planarAnnulus_one_two`.

**Literature-linked results**

- *theorem, close match* — Establishes the main estimates, identities, and structural theorems for variational torsional rigidity and Polya-Weinstein bounds on multiply connected domains. (106 declarations; Polya & Weinstein 1950; Payne & Weinberger 1961; Buonocore 1985; Payne 1967)

**Sources**: [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Fraenkel 2000](https://doi.org/10.1017/cbo9780511569203), *An Introduction to Maximum Principles and Symmetry in Elliptic Problems*; [Courant & Hilbert 1954](https://doi.org/10.1002/9783527617234), *Methods of Mathematical Physics*; [Polya & Weinstein 1950](https://doi.org/10.2307/1969516), *On the Torsional Rigidity of Multiply Connected Cross-Sections*; [Payne & Weinberger 1961](https://doi.org/10.1016/0022-247x(61)90031-2), *Some isoperimetric inequalities for membrane frequencies and torsional rigidity*; [Buonocore 1985](https://doi.org/10.1007/bf00949032), *Isoperimetric inequalities in the torsion problem for multiply connected domains*; [Payne 1967](https://doi.org/10.1137/1009070), *Isoperimetric Inequalities and Their Applications*


### Pólya–Saint-Venant Inequality, Planar Ellipses, and Quantitative Saint-Venant Stability

`PaperLib.Analysis.Spectral.TorsionalRigidity.QuantitativeSaintVenant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Spectral/TorsionalRigidity/QuantitativeSaintVenant.lean) · 29 public theorems · 5 definitions · 1,445 lines

Flags: **1 megatheorem** (stated, not proved) · 2 results depend on megatheorems

This module establishes the variational symmetrization and quantitative stability theory for Saint-Venant torsional rigidity `TauCeti.PDE.torsionalRigidity` on `W^{1,2}_0(Ω)`:

1. **Scale-invariant ball formulas, Pólya–Saint-Venant inequality, and disjoint-domain additivity**: exact evaluation of `|B(x₀, R)|^{-(d+2)/d} T(B(x₀, R))` and `T(Ω*)` under standard Lean axioms, the classical Pólya–Saint-Venant inequality `T(Ω) ≤ T(Ω*)` for bounded (and general finite-measure) open sets `Ω ⊆ ℝ^d` (`d ≥ 1`) via Schwarz symmetrization in `W^{1,2}_0`, additivity `T(U₁ ⊔ U₂) = T(U₁) + T(U₂)` over disjoint bounded open sets, and a `d = 1` punctured-interval counterexample showing that `(Ω : Set _) =ᵐ[volume] B(0, R)` does not imply `T(Ω) = T(Ω*)`.
2. **Exact planar ellipse stress function and torsional rigidity**: pullback of the unit disk torsion stress function along `!₂[x 0 / a, x 1 / b]` via `TauCeti.W1p.compL` under standard Lean axioms, yielding `u_{E_{a,b}}(x) = a² b² / (2 (a² + b²)) * (1 - (x 0 / a)² - (x 1 / b)²)` a.e., `|E_{a,b}| = π a b`, and `T(E_{a,b}) = π a³ b³ / (a² + b²)`.
3. **Sharpness of the quadratic Fraenkel-asymmetry exponent `2`**: two-sided asymptotic bounds on the unit-area ellipse family `E_ε = planarEllipseOpen (1 + ε) (1 + ε)⁻¹` (`O(ε²)` rigidity deficit vs `Ω(ε)` Fraenkel asymmetry), proving under standard Lean axioms that no dimensional constant `C > 0` can hold with exponent `p < 2` even over nonempty bounded open sets in `ℝ²`.
4. **Brasco–De Philippis–Velichkov quantitative Saint-Venant inequality**: canonical missing-pillar `megatheorem brasco_dePhilippis_velichkov_torsionalRigidity` for `d ≥ 2`, together with its equimeasurable-ball corollary `quantitative_saint_venant_symmetrizedBall` and equality-rigidity implication `exists_ae_eq_ball_of_torsionalRigidity_eq_symmetrizedBall`.

**Megatheorems (literature results taken as axioms)**

- `brasco_dePhilippis_velichkov_torsionalRigidity` — Brasco–De Philippis–Velichkov Quantitative Saint-Venant Inequality [Brasco, De Philippis & Velichkov 2015; van den Berg, Ferone, Nitsch & Trombetti 2016; Fusco, Maggi & Pratelli 2008; Cicalese & Leonardi 2012]

**Main declarations**

- `PaperLib.TorsionalRigidity.volume_rpow_mul_torsionalRigidity_ball`, `PaperLib.TorsionalRigidity.volume_rpow_mul_torsionalRigidity_ball_eq`, `PaperLib.TorsionalRigidity.torsionalRigidity_symmetrizedBallOpens`: scale-invariant ball value and exact formula for `T(Ω*)`.
- `PaperLib.TorsionalRigidity.torsionalRigidity_le_symmetrizedBallOpens`, `PaperLib.TorsionalRigidity.bddAbove_range_torsionFunctional_of_volume_ne_top`, `PaperLib.TorsionalRigidity.torsionalRigidity_le_symmetrizedBallOpens_of_volume_ne_top`: Pólya–Saint-Venant inequality under standard Lean axioms.
- `PaperLib.TorsionalRigidity.torsionalRigidity_sup_of_disjoint`, `PaperLib.TorsionalRigidity.exists_punctured_interval_ae_eq_ball_torsionalRigidity_lt`: disjoint-domain additivity and capacity-vs-measure counterexample to the naive equality converse.
- `PaperLib.TorsionalRigidity.planarEllipseOpen`, `PaperLib.TorsionalRigidity.isBounded_planarEllipseOpen`, `PaperLib.TorsionalRigidity.volume_planarEllipse`, `PaperLib.TorsionalRigidity.volume_real_planarEllipse`, `PaperLib.TorsionalRigidity.value_torsionStressFunction_planarEllipse_ae`, `PaperLib.TorsionalRigidity.torsionalRigidity_planarEllipse`: exact planar ellipse geometry and torsion formulas.
- `PaperLib.TorsionalRigidity.torsionalRigidity_deficit_planarEllipse_unitArea_le`, `PaperLib.TorsionalRigidity.fraenkelAsymmetry_planarEllipse_unitArea_ge`, `PaperLib.TorsionalRigidity.exists_planarEllipse_pos_asymmetry_strict_deficit`, `PaperLib.TorsionalRigidity.not_exists_bounded_saint_venant_exponent_lt_two`, `PaperLib.TorsionalRigidity.not_exists_saint_venant_exponent_lt_two`: exponent-`2` optimality under standard Lean axioms.
- `PaperLib.TorsionalRigidity.brasco_dePhilippis_velichkov_torsionalRigidity`, `PaperLib.TorsionalRigidity.quantitative_saint_venant_symmetrizedBall`, `PaperLib.TorsionalRigidity.exists_ae_eq_ball_of_torsionalRigidity_eq_symmetrizedBall`: Brasco–De Philippis–Velichkov quantitative Saint-Venant pillar and `@[megatheorem_corollary]` consequences.

**Literature-linked results**

- *theorem, exact match* — States the quantitative stability version of the Polya-Saint-Venant torsional rigidity inequality controlling the Fraenkel asymmetry deficit from the ball. (1 declaration; Brasco, De Philippis & Velichkov 2015; van den Berg, Ferone, Nitsch & Trombetti 2016; Fusco, Maggi & Pratelli 2008; Cicalese & Leonardi 2012)
- *theorem, close match* — Corollary statement `PaperLib.TorsionalRigidity.quantitative_saint_venant_symmetrizedBall` derived from the pillar theory for rearrangement, Polya-Saint-Venant inequality, and quantitative geometric stability for torsional rigidity. (1 declaration; Brasco, De Philippis & Velichkov 2015; van den Berg, Ferone, Nitsch & Trombetti 2016; Fusco, Maggi & Pratelli 2008; Pólya 1948)
- *theorem, close match* — Corollary statement `PaperLib.TorsionalRigidity.exists_ae_eq_ball_of_torsionalRigidity_eq_symmetrizedBall` derived from the pillar theory for rearrangement, Polya-Saint-Venant inequality, and quantitative geometric stability for torsional rigidity. (1 declaration; Brasco, De Philippis & Velichkov 2015; Fusco, Maggi & Pratelli 2008; Cicalese & Leonardi 2012; Pólya 1948)
- *theorem, close match* — Establishes the main estimates, identities, and structural theorems for rearrangement, Polya-Saint-Venant inequality, and quantitative geometric stability for torsional rigidity. (27 declarations; Pólya 1948; Fusco, Maggi & Pratelli 2008; Cicalese & Leonardi 2012; van den Berg, Ferone, Nitsch & Trombetti 2016)

**Sources**: [Maggi 2012](https://doi.org/10.1017/cbo9781139108133), *Sets of Finite Perimeter and Geometric Variational Problems*; [Lieb & Loss 2001](https://doi.org/10.1090/gsm/014), *Analysis*; [Fraenkel 2000](https://doi.org/10.1017/cbo9780511569203), *An Introduction to Maximum Principles and Symmetry in Elliptic Problems*; [Brasco, De Philippis & Velichkov 2015](https://doi.org/10.1215/00127094-3120167), *Faber–Krahn inequalities in sharp quantitative form*; [van den Berg, Ferone, Nitsch & Trombetti 2016](https://doi.org/10.1007/s00020-016-2334-x), *On Pólya's Inequality for Torsional Rigidity and First Dirichlet Eigenvalue*; [Fusco, Maggi & Pratelli 2008](https://doi.org/10.4007/annals.2008.168.941), *The sharp quantitative isoperimetric inequality*; [Cicalese & Leonardi 2012](https://doi.org/10.1007/s00205-012-0544-1), *A Selection Principle for the Sharp Quantitative Isoperimetric Inequality*; [Pólya 1948](https://doi.org/10.1090/qam/26817), *Torsional rigidity, principal frequency, electrostatic capacity and symmetrization*


### Convexity, Acceleration, Schwarz Reflection, and Global Regime Trichotomy

`PaperLib.Analysis.Spectral.TransferCocycle.Convexity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Spectral/TransferCocycle/Convexity.lean) · 12 public theorems · 0 definitions · 657 lines

This module proves Avila's convexity and continuity theorems for the complexified Lyapunov exponent $\varepsilon \mapsto L(\alpha, A_\varepsilon)$ on $(-\delta_0, \delta_0)$ via local subharmonic circle-average bounds, establishes the existence and monotonicity of Avila's acceleration $\omega(\alpha, A_\varepsilon)$, proves Schwarz reflection and even-monotonicity symmetries under `HasRealSlice A`, and deduces Avila's global regime trichotomy (subcritical, critical, or supercritical).

**Main declarations**

- `TransferCocycle.IsAnalyticCocycle.convexOn_complexifiedLyapunov`, `TransferCocycle.IsAnalyticCocycle.continuousOn_complexifiedLyapunov`: convexity and continuity of $\varepsilon \mapsto L(\alpha, A_\varepsilon)$ on $(-\delta_0, \delta_0)$.
- `TransferCocycle.IsAnalyticCocycle.tendsto_acceleration`, `TransferCocycle.IsAnalyticCocycle.monotoneOn_acceleration`: existence and monotonicity of Avila's acceleration on $(-\delta_0, \delta_0)$.
- `TransferCocycle.IsAnalyticCocycle.conj_apply_eq`, `TransferCocycle.IsAnalyticCocycle.complexifiedLyapunov_neg`, `TransferCocycle.IsAnalyticCocycle.complexifiedLyapunov_zero_le`, `TransferCocycle.IsAnalyticCocycle.monotoneOn_complexifiedLyapunov`: Schwarz reflection, even symmetry, minimum at $0$, and monotonicity on $[0, \delta_0)$ under `HasRealSlice A`.
- `TransferCocycle.not_isSubcritical_and_isCritical`, `TransferCocycle.not_isSubcritical_and_isSupercritical`, `TransferCocycle.not_isCritical_and_isSupercritical`, `TransferCocycle.IsAnalyticCocycle.regime_trichotomy`: mutual exclusivity and global regime trichotomy for non-uniformly-hyperbolic analytic real-slice cocycles.

**Literature-linked results**

- *theorem, close match* — Establishes the main estimates, identities, and structural theorems for Avila's convexity, quantization of acceleration, and global regime trichotomy for analytic transfer cocycles. (12 declarations; Avila 2015; Craig 1983; Pastur 1980)

**Sources**: [Carmona & Lacroix 1990](https://doi.org/10.1007/978-1-4612-4488-2), *Spectral Theory of Random Schrödinger Operators*; [Teschl 1999](https://doi.org/10.1090/surv/072), *Jacobi Operators and Completely Integrable Nonlinear Lattices*; [Avila 2015](https://doi.org/10.1007/s11511-015-0128-7), *Global theory of one-frequency Schrödinger operators*; [Craig 1983](https://doi.org/10.1007/bf01206883), *Pure point spectrum for discrete almost periodic Schrödinger operators*; [Pastur 1980](https://doi.org/10.1007/bf01222516), *Spectral properties of disordered systems in the one-body approximation*


### Linear $\mathrm{SL}(2, \mathbb{C})$ Transfer Cocycles: Definitions and Symplectic Norm

`PaperLib.Analysis.Spectral.TransferCocycle.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Spectral/TransferCocycle/Defs.lean) · 42 public theorems · 14 definitions · 454 lines

Flags: 2 formalization caveats

This module defines the Borel measurable structure and symplectic Euclidean operator-norm properties on $\mathrm{SL}(2, \mathbb{C})$, forward ergodic cocycle iterates and Lyapunov exponents, two-sided quasiperiodic cocycle iterates and Lyapunov exponents, uniform hyperbolicity, horizontal strips, analytic $1$-periodic cocycles, phase-complexified slices and Lyapunov exponents, Avila's acceleration, real-slice cocycles, and Avila's global regimes (subcritical, critical, and supercritical).

**Main declarations**

- `Matrix.SpecialLinearGroup.instMeasurableSpace`, `Matrix.SpecialLinearGroup.instBorelSpace`, `Matrix.SpecialLinearGroup.l2_opNorm_map_conj`, `Matrix.SpecialLinearGroup.l2_opNorm_coe_inv`, `Matrix.SpecialLinearGroup.one_le_l2_opNorm_coe`: Borel structure, conjugation invariance, symplectic inversion symmetry, and unit lower bound for the Euclidean operator norm on $\mathrm{SL}(2, \mathbb{C})$.
- `TransferCocycle.ergodicIterate`, `TransferCocycle.ergodicLyapunov`, `TransferCocycle.qpIterate`, `TransferCocycle.qpLyapunov`, `TransferCocycle.IsUniformlyHyperbolic`: ergodic and two-sided quasiperiodic cocycle iterates, Lyapunov exponents, and uniform hyperbolicity.
- `TransferCocycle.horizontalStrip`, `TransferCocycle.isOpen_horizontalStrip`, `TransferCocycle.isPreconnected_horizontalStrip`, `TransferCocycle.IsAnalyticCocycle`, `TransferCocycle.complexifiedSlice`, `TransferCocycle.complexifiedLyapunov`, `TransferCocycle.acceleration`, `TransferCocycle.HasRealSlice`, `TransferCocycle.IsSubcritical`, `TransferCocycle.IsCritical`, `TransferCocycle.IsSupercritical`: horizontal strips, analytic cocycles, complexified Lyapunov profiles, acceleration, and Avila's global regimes.

**Literature-linked results**

- *theorem, close match* — Establishes the main estimates, identities, and structural theorems for measurable Borel structures and symplectic norms for linear SL2C transfer cocycles. (43 declarations; Avila 2015; Pastur 1980; Craig 1983)

**Sources**: [Carmona & Lacroix 1990](https://doi.org/10.1007/978-1-4612-4488-2), *Spectral Theory of Random Schrödinger Operators*; [Teschl 1999](https://doi.org/10.1090/surv/072), *Jacobi Operators and Completely Integrable Nonlinear Lattices*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Avila 2015](https://doi.org/10.1007/s11511-015-0128-7), *Global theory of one-frequency Schrödinger operators*; [Pastur 1980](https://doi.org/10.1007/bf01222516), *Spectral properties of disordered systems in the one-body approximation*; [Craig 1983](https://doi.org/10.1007/bf01206883), *Pure point spectrum for discrete almost periodic Schrödinger operators*


### Spectral Radius Criterion, Subadditive Lyapunov Convergence, and Complexified Iterates

`PaperLib.Analysis.Spectral.TransferCocycle.Lyapunov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Spectral/TransferCocycle/Lyapunov.lean) · 34 public theorems · 4 definitions · 505 lines

Flags: 1 formalization caveat

This module proves the eigenvalue-modulus spectral radius trace criterion on $\mathrm{SL}(2, \mathbb{C})$, establishes subadditive Fekete convergence and nonnegativity for both ergodic and quasiperiodic Lyapunov exponents (including positivity under uniform hyperbolicity), and develops complexified cocycle iterates together with holomorphic matrix helpers on horizontal strips.

**Main declarations**

- `TransferCocycle.sl2SpectralRadius`, `TransferCocycle.nonempty_charpoly_roots`, `TransferCocycle.bddAbove_norm_image_charpoly_roots`, `TransferCocycle.exists_sl2_eigenvalues`, `TransferCocycle.one_le_sl2SpectralRadius`, `TransferCocycle.sl2SpectralRadius_eq_one_iff`, `TransferCocycle.one_lt_sl2SpectralRadius_iff`: spectral radius and trace criterion on $\mathrm{SL}(2, \mathbb{C})$.
- `TransferCocycle.integrable_log_norm_ergodicIterate`, `TransferCocycle.subadditive_integral_log_norm_ergodicIterate`, `TransferCocycle.ergodicLyapunov_nonneg`, `TransferCocycle.tendsto_ergodicLyapunov`: subadditive Fekete convergence for ergodic cocycles.
- `TransferCocycle.continuous_log_norm_qpIterate`, `TransferCocycle.subadditive_integral_log_norm_qpIterate`, `TransferCocycle.qpLyapunov_nonneg`, `TransferCocycle.tendsto_qpLyapunov`, `TransferCocycle.le_qpLyapunov_of_exp_growth`, `TransferCocycle.IsUniformlyHyperbolic.qpLyapunov_pos`: subadditive Fekete convergence and hyperbolic positivity for quasiperiodic cocycles.
- `TransferCocycle.complexIterate`, `TransferCocycle.complexIterate_add`, `TransferCocycle.qpIterate_complexifiedSlice_natCast`, `TransferCocycle.add_ofReal_mem_horizontalStrip`, `TransferCocycle.conj_mem_horizontalStrip`, `TransferCocycle.slice_mem_horizontalStrip`, `TransferCocycle.differentiableOn_matrix_entry`, `TransferCocycle.differentiableOn_matrix_of_entry`, `TransferCocycle.differentiableOn_matrix_mul`, `TransferCocycle.differentiableOn_matrix_adjugate`, `TransferCocycle.differentiableOn_complexIterate`, `TransferCocycle.periodic_complexIterate`, `TransferCocycle.IsAnalyticCocycle.continuous_complexifiedSlice`, `TransferCocycle.IsAnalyticCocycle.periodic_complexifiedSlice`: complexified iterates, strip invariance, and holomorphic matrix API.

**Literature-linked results**

- *theorem, close match* — Establishes the main estimates, identities, and structural theorems for spectral radius criteria, subadditive Lyapunov convergence, and complexified cocycle iterates. (34 declarations; Avila 2015; Craig 1983; Pastur 1980)

**Sources**: [Carmona & Lacroix 1990](https://doi.org/10.1007/978-1-4612-4488-2), *Spectral Theory of Random Schrödinger Operators*; [Teschl 1999](https://doi.org/10.1090/surv/072), *Jacobi Operators and Completely Integrable Nonlinear Lattices*; [Horn & Johnson 1985](https://doi.org/10.1017/cbo9780511810817), *Matrix Analysis*; [Avila 2015](https://doi.org/10.1007/s11511-015-0128-7), *Global theory of one-frequency Schrödinger operators*; [Craig 1983](https://doi.org/10.1007/bf01206883), *Pure point spectrum for discrete almost periodic Schrödinger operators*; [Pastur 1980](https://doi.org/10.1007/bf01222516), *Spectral properties of disordered systems in the one-body approximation*


### Unit-Circle Spectral Dichotomy and Complementary Closed Subspaces

`PaperLib.Analysis.Spectral.UnitCircleDichotomy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Spectral/UnitCircleDichotomy.lean) · 76 public theorems · 9 definitions · 1,439 lines

Spectral dichotomy with respect to the unit circle `Metric.sphere (0 : ℂ) 1` for bounded linear operators on complex Banach spaces, together with Banach-space complementary-subspace geometry:

- Continuous projections `Submodule.projAlong` onto a closed subspace `M` along a closed complement `N` (reusing `Submodule.IsCompl.isTopCompl_of_isClosed` and `Submodule.projectionL`), graph characterization of all closed complements of `M`, quotient conjugacy of compressed operators on complementary subspaces for an `A`-invariant subspace `M`, and block-triangular spectral inclusion (`spectrum 𝕜 A ⊆ spectrum 𝕜 A_M ∪ spectrum 𝕜 A_N`).
- Unit-circle dichotomy `ContinuousLinearMap.IsUnitCircleDichotomous A` (`Disjoint (spectrum ℂ A) (Metric.sphere 0 1)`), conjugacy and unit-inverse invariance, circle Riesz spectral projection `unitCircleSpectralProj A`, direct-sum splitting into closed `A`-invariant stable and anti-stable subspaces `unitCircleStableSubspace` and `unitCircleAntiStableSubspace`, exact spectral characterization of `unitCircleStablePart` (`σ(A_s) = σ(A) ∩ B(0, 1)`) and `unitCircleAntiStablePart` (`σ(A_u) = σ(A) \ B(0, 1)`, invertibility with `σ(A_u⁻¹) ⊆ B(0, 1)`), and uniqueness of any closed invariant dichotomous splitting.
- Concrete non-degenerate positive, non-orthogonal upper-triangular, and negative sharpness witnesses on `EuclideanSpace ℂ (Fin 2)` under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`projAlong`, `projAlong_def`, `toLinearMap_projAlong`, `coe_projAlong`, `projAlong_apply_mem`, `projAlong_apply_left`, `projAlong_apply_of_mem_left`, `projAlong_apply_right`, `projAlong_apply_of_mem_right`, `projAlong_apply_eq_zero_iff`, `projAlong_eq_self_iff`, `isIdempotentElem_projAlong`, `projAlong_mul_self`, `range_projAlong`, `ker_projAlong`, `projAlong_add_symm_eq_id`, `projAlong_add_symm_apply`, `projAlong_symm_eq_id_sub`, `projAlong_eq_of_isIdempotentElem`, `isCompl_range_graphMap`, `isCompl_iff_existsUnique_graph`, `isCompl_iff_existsUnique_range_graph`, `projAlong_graph_right`, `projAlong_graph_left`, `ContinuousLinearEquiv.spectrum_conj`, `ContinuousLinearMap.spectrum_eq_of_conj`, `Submodule.complEquiv`, `Submodule.complEquiv_def`, `Submodule.coe_complEquiv_apply`, `Submodule.coe_symm_complEquiv_apply`, `ContinuousLinearMap.complProj_conj_eq`, `ContinuousLinearMap.spectrum_restrict_projAlong_eq`, `ContinuousLinearMap.mem_resolventSet_of_invariant_compl`, `ContinuousLinearMap.spectrum_subset_union_of_invariant_compl`, `IsUnitCircleDichotomous`, `isUnitCircleDichotomous_def`, `isUnitCircleDichotomous_iff`, `isUnitCircleDichotomous_iff_sphere_subset_resolventSet`, `IsUnitCircleDichotomous.conj`, `isUnitCircleDichotomous_conj_iff` …

**Literature-linked results**

- *theorem, close match* — Exponential decay on stable subspaces, backward contraction on anti-stable parts, and spectral projection decomposition theorems. (76 declarations; Rosenblum 1956; Bhatia & Davis 1984; Lebow & Schechter 1971)

**Sources**: [Müller 2003](https://doi.org/10.1007/978-3-0348-7788-6), *Spectral Theory of Linear Operators and Spectral Systems in Banach Algebras*; [Pazy 1983](https://doi.org/10.1007/978-1-4612-5561-1), *Semigroups of Linear Operators and Applications to Partial Differential Equations*; [Rosenblum 1956](https://doi.org/10.1215/s0012-7094-56-02324-9), *On the operator equation BX - XA = Q*; [Bhatia & Davis 1984](https://doi.org/10.1080/03081088408817578), *A bound for the spectral variation of a unitary operator*; [Lebow & Schechter 1971](https://doi.org/10.1016/0022-1236(71)90041-3), *Semigroups of operators and measures of noncompactness*


### Circle Spectral Measure, Eigenspaces, and Spectral Riemann–Lebesgue Decay of Unitary Operators

`PaperLib.Analysis.Spectral.UnitaryCircle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Spectral/UnitaryCircle.lean) · 46 public theorems · 10 definitions · 923 lines

For a unitary operator `U : H →L[ℂ] H` on a complex Hilbert space `H`, this module constructs the normalized Borel Haar probability measure `Circle.haarCircle` on `Circle` and the pushed-forward Borel projection-valued spectral measure `ContinuousLinearMap.circleSpectralPVM` on `Circle`, establishing unitary power functional calculus, singleton eigenspace projections, spectral Riemann–Lebesgue decay, weak-operator decay on locally absolutely continuous Borel sets, accumulation-point persistence in the deflated spectrum, and concrete coordinate-multiplication and identity sharpness witnesses, all proved under standard Lean axioms.

**Main declarations**

- Circle Haar measure and Riemann–Lebesgue decay (`Circle`): `haarCircle`, `haarCircle_def`, `measurableEquivAddCircleOne`, `measurableEquivAddCircleOne_def`, `measurableEquivAddCircleOne_apply`, `measurableEmbedding_toCircle_one`, `instIsProbabilityMeasureHaarCircle`, `instNoAtomsHaarCircle`, `haarCircle_singleton`, `instIsOpenPosMeasureHaarCircle`, `integrable_haarCircle_iff`, `integral_haarCircle`, `tendsto_integral_pow_mul_haarCircle`.
- Unitary circle spectral measure and eigenspaces (`ContinuousLinearMap`): `mem_unitSphere_of_mem_spectrum_of_mem_unitary`, `isStarNormal_of_mem_unitary`, `spectrumToCircle`, `coe_spectrumToCircle`, `continuous_spectrumToCircle`, `measurable_spectrumToCircle`, `circleSpectralPVM`, `circleSpectralPVM_def`, `circleSpectralPVM_proj`, `circleSpectralPVM_diag`, `integral_circleSpectralPVM`, `commute_circleSpectralPVM_proj`, `integral_circleSpectralPVM_pow`, `inner_pow_eq_integral_circleSpectralPVM_diag`, `norm_sq_integral_circleSpectralPVM_apply`, `ker_sub_smul_eq_range_circleSpectralPVM_singleton`, `circleSpectralPVM_proj_singleton_eq_starProjection`, `instCompleteSpaceEqLocusOne`, `circleSpectralPVM_proj_one_eq_starProjection_eqLocus`, `comp_circleSpectralPVM_proj_singleton`, `comp_circleSpectralPVM_proj_one`, `circleSpectralPVM_proj_one_comp`, `circleSpectralPVM_diag_sub_proj_singleton_apply_singleton`, `pow_comp_circleSpectralPVM_proj_compl_one`.
- Weak-operator decay and accumulation-point spectrum (`ContinuousLinearMap`): `tendsto_inner_pow_comp_circleSpectralPVM_proj_zero`, `tendsto_inner_pow_comp_circleSpectralPVM_proj_zero_left`, `mem_spectrum_comp_circleSpectralPVM_proj_compl_singleton_of_accPt`.
- Coordinate multiplication unitary and sharpness witnesses (`Circle`, `ContinuousLinearMap`): `Circle.memLp_mulZ`, `Circle.mulZUnitary`, `Circle.mulZUnitary_def`, `Circle.coeFn_mulZUnitary`, `Circle.mulZUnitary_mem_unitary`, `Circle.constOneLp`, `Circle.constOneLp_def`, `Circle.coeFn_constOneLp`, `Circle.circleSpectralPVM_diag_mulZUnitary`, `Circle.circleSpectralPVM_diag_mulZUnitary_constOneLp`, `Circle.spectrum_mulZUnitary`, `Circle.accPt_spectrum_mulZUnitary`, `Circle.accPt_one_spectrum_mulZUnitary`, `Circle.mem_spectrum_mulZUnitary_comp_proj_compl_one`, `Circle.tendsto_inner_pow_mulZUnitary_zero`, `ContinuousLinearMap.exists_not_tendsto_inner_pow_id_zero`.

**Literature-linked results**

- *theorem, close match* — Normalization, translation invariance, and correspondence identities between unit-circle operators and circle projection-valued measures. (46 declarations; Ambrose 1944; Bhatia & Davis 1984)

**Sources**: [Sz.-Nagy, Foias, Bercovici & Kérchy 2010](https://doi.org/10.1007/978-1-4419-6094-8), *Harmonic Analysis of Operators on Hilbert Space*; [Conway 1985](https://doi.org/10.1007/978-1-4757-3828-5), *A Course in Functional Analysis*; [Ambrose 1944](https://doi.org/10.1215/s0012-7094-44-01151-8), *Spectral resolution of groups of unitary operators*; [Bhatia & Davis 1984](https://doi.org/10.1080/03081088408817578), *A bound for the spectral variation of a unitary operator*


### Interoperability Between Unitary $C_0$-Groups, Stone Generators, and Admissible Observability

`PaperLib.Analysis.Spectral.UnitaryGroupObservInterop.UnitaryGroupAdmissibleObservabilityBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Spectral/UnitaryGroupObservInterop/UnitaryGroupAdmissibleObservabilityBridge.lean) · 51 public theorems · 10 definitions · 1,385 lines

Bridges `TauCeti.Semigroups.StronglyContinuousGroup` (`IsUnitary`, `complexDomain`, `complexGenerator`, `stoneGenerator`, `reflect`, `toSemigroup`) and `SemigroupObservability` (`orbitInDomain`, `IsGraphBounded`, `IsAdmissibleObservationOperator`, `IsInfiniteTimeAdmissibleObservationOperator`, `IsExactObservableFiniteTime`, `IsExactObservableInfiniteTime`, `IsApproxObservableInfiniteTime`, `SatisfiesHautusTest`).

**Main declarations**

- Domain invariance, equivalences, and two-sided unitary orbits: `unitaryGroup_map_mem_complexDomain`, `unitaryGroup_map_mem_complexGenerator_domain`, `unitaryGroup_map_mem_stoneGenerator_domain`, `stoneToComplexDomainEquiv`, `reflectDomainEquiv`, `reflectObs`, `stoneObs`, `unitaryOrbit`, `stoneGenerator_unitaryOrbit`, `complexGenerator_unitaryOrbit`.
- Graph-boundedness transport and bounded-observation admissibility: `isGraphBounded_stoneGenerator_iff`, `isGraphBounded_reflect_iff`, `isGraphBounded_unitaryOrbit_norm_le`, `boundedObs_intervalIntegral_le`, `boundedObs_isGraphBounded_admissible`.
- Unitary time-reversal symmetry for admissibility and observability: `unitaryGroup_reflect_intervalIntegral_eq`, `unitaryGroup_admissible_forall_pos_bound`, `unitaryGroup_admissibleObs_timeReversal`, `unitaryGroup_infiniteAdmissible_timeReversal`.
- Observation map, self-adjoint observability Gramian, coercivity equivalence, infinite-time admissibility no-go theorem, and Stone spectral decomposition: `unitaryObsMap`, `unitaryObsGramian`, `isSelfAdjoint_unitaryObsGramian`, `re_inner_unitaryObsGramian_reflect`, `exactObservable_unitaryGroup_gramianLower`, `unitaryGroup_not_infiniteTimeAdmissible_of_isExactObservableFiniteTime`, `norm_sq_sub_complexGenerator_eq`, `unitaryGroup_satisfiesHautusTest`.
- Concrete positive and negative witnesses: `phaseRotationGroup_stoneObs_witness`, `diagTwoUnitaryGroup_sumObs_exact_witness`, `diagTwoUnitaryGroup_fstObs_not_observable_witness`.

**Literature-linked results**

- *theorem, close match* — Establishes the main estimates, identities, and structural theorems for interoperability between unitary operator groups, Stone generators, and admissible observability. (51 declarations; Weiss 1989; Weiss 1989; Russell & Weiss 1994)

**Sources**: [Tucsnak & Weiss 2009](https://doi.org/10.1007/978-3-7643-8994-9), *Observation and Control for Operator Semigroups*; [Engel & Nagel 2000](https://doi.org/10.1007/b97696), *One-Parameter Semigroups for Linear Evolution Equations*; [Pazy 1983](https://doi.org/10.1007/978-1-4612-5561-1), *Semigroups of Linear Operators and Applications to Partial Differential Equations*; [Weiss 1989](https://doi.org/10.1137/0327028), *Admissibility of Unbounded Control Operators*; [Weiss 1989](https://doi.org/10.1007/bf02788172), *Admissible observation operators for linear semigroups*; [Russell & Weiss 1994](https://doi.org/10.1137/s036301299119795x), *A General Necessary Condition for Exact Observability*


### Simple and Continuous Unitary Spectrum and Ergodic Koopman Operators

`PaperLib.Analysis.Spectral.UnitaryMultiplicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Spectral/UnitaryMultiplicity.lean) · 16 public theorems · 4 definitions · 752 lines

Spectral-multiplicity and continuous-spectrum theory for unitary operators `U : H ≃ₗᵢ[ℂ] H` on a complex Hilbert space `H` via `MeasureTheory.unitaryEquivSpectralPVM U`:

1. **Simple unitary spectrum (`HasSimpleUnitarySpectrum`)**: unitary conjugacy invariance, the Laurent-span characterization of cyclic vectors, the circle multiplication-model characterization `mulCircleEquiv σ`, and a monotone cyclic-subspace criterion (`exists_isCyclicVector_of_monotone_cyclicSubspace`, `hasSimpleUnitarySpectrum_of_monotone_cyclicSubspace`).
2. **Continuous unitary spectrum (`HasContinuousUnitarySpectrum`)**: unitary conjugacy invariance, atomless diagonal spectral measures, the eigenspace projection characterization, equivalence with having no nonzero eigenvectors, preservation of cyclicity under nonzero Laurent polynomial operators (`isCyclicVector_laurentSum_of_continuous`), continuous spectrum of infinite-measure ergodic Koopman operators, and witness `not_hasContinuousUnitarySpectrum_refl_complex`.

**Public declarations** (extracted from source; the module docstring lists none)

`HasSimpleUnitarySpectrum`, `hasSimpleUnitarySpectrum_iff`, `hasSimpleUnitarySpectrum_iff_of_intertwines`, `isCyclicVector_unitaryEquivSpectralPVM_iff_closure_span_zpow`, `hasSimpleUnitarySpectrum_iff_exists_mulCircleEquiv`, `exists_isCyclicVector_of_monotone_cyclicSubspace`, `hasSimpleUnitarySpectrum_of_monotone_cyclicSubspace`, `HasContinuousUnitarySpectrum`, `hasContinuousUnitarySpectrum_iff`, `hasContinuousUnitarySpectrum_iff_of_intertwines`, `unitaryEquivSpectralPVM_proj_singleton_eq_self_iff`, `hasContinuousUnitarySpectrum_iff_no_eigenvector`, `isCyclicVector_laurentSum_of_continuous`, `hasContinuousUnitarySpectrum_koopmanL2Equiv_of_ergodic_infinite`, `hasContinuousUnitarySpectrum_koopmanL2Equiv_measurableEquiv_of_ergodic_infinite`, `not_hasContinuousUnitarySpectrum_refl_complex`

**Literature-linked results**

- *theorem, close match* — Intertwining invariants and measure-theoretic equivalences characterizing cyclic vectors and simple unitary spectral multiplicity. (16 declarations; Ambrose 1944; Karaev 2006; Simon & Wolff 1986)

**Sources**: [Sz.-Nagy, Foias, Bercovici & Kérchy 2010](https://doi.org/10.1007/978-1-4419-6094-8), *Harmonic Analysis of Operators on Hilbert Space*; [Birman & Solomjak 1987](https://doi.org/10.1007/978-94-009-4586-9), *Spectral Theory of Self-Adjoint Operators in Hilbert Space*; [Ambrose 1944](https://doi.org/10.1215/s0012-7094-44-01151-8), *Spectral resolution of groups of unitary operators*; [Karaev 2006](https://doi.org/10.1016/j.jfa.2006.04.030), *Berezin symbol and invertibility of operators on the functional Hilbert spaces*; [Simon & Wolff 1986](https://doi.org/10.1002/cpa.3160390105), *Singular continuous spectrum under rank one perturbations and localization for random hamiltonians*


### Principal-Branch Fractional Powers of Unitary Operators

`PaperLib.Analysis.Spectral.UnitaryPower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Spectral/UnitaryPower.lean) · 34 public theorems · 4 definitions · 671 lines

For a unitary operator `U : H →L[ℂ] H` on a complex Hilbert space `H`, this module defines the principal-branch Borel functional calculus symbol `circlePowSymbol α` on `Circle` (`z ↦ z ^ (α : ℂ)` via `Complex.arg ∈ (-π, π]`) and the unitary fractional power operator `ContinuousLinearMap.circlePow U hU α : H →L[ℂ] H` obtained by integrating `circlePowSymbol α` against `U.circleSpectralPVM hU`. We prove the group-homomorphism, adjoint, unitarity, operator-norm Lipschitz continuity, eigenvector/Hilbert-basis diagonalization, and unitary conjugation laws, together with concrete non-vacuity witnesses on `Circle.mulZUnitary` and a `EuclideanSpace ℂ (Fin 2)` rotation.

**Main declarations**

- `ContinuousLinearMap.circlePowSymbol`, `ContinuousLinearMap.circlePowSymbol_def`, `ContinuousLinearMap.circlePowSymbol_apply`, `ContinuousLinearMap.circlePowSymbol_apply_eq_cpow`, `ContinuousLinearMap.circlePowSymbol_zero`, `ContinuousLinearMap.circlePowSymbol_one`, `ContinuousLinearMap.circlePowSymbol_add`, `ContinuousLinearMap.star_circlePowSymbol`, `ContinuousLinearMap.norm_circlePowSymbol_sub_le`.
- `ContinuousLinearMap.circlePow`, `ContinuousLinearMap.circlePow_def`, `ContinuousLinearMap.circlePow_zero`, `ContinuousLinearMap.circlePow_one`, `ContinuousLinearMap.circlePow_add`, `ContinuousLinearMap.circlePow_sub`, `ContinuousLinearMap.adjoint_circlePow`, `ContinuousLinearMap.circlePow_neg`, `ContinuousLinearMap.circlePow_mem_unitary`, `ContinuousLinearMap.norm_circlePow_le`, `ContinuousLinearMap.isometry_circlePow`, `ContinuousLinearMap.norm_circlePow_apply`, `ContinuousLinearMap.circlePow_natCast`, `ContinuousLinearMap.circlePow_neg_one`, `ContinuousLinearMap.circlePow_intCast`, `ContinuousLinearMap.commute_circlePow`, `ContinuousLinearMap.commute_circlePow_self`, `ContinuousLinearMap.circlePowEquiv`, `ContinuousLinearMap.circlePowEquiv_apply`, `ContinuousLinearMap.circlePowEquiv_symm_apply`, `ContinuousLinearMap.norm_circlePow_sub_le`, `ContinuousLinearMap.continuous_circlePow`.
- `ContinuousLinearMap.circlePow_apply_of_apply_eq_smul`, `ContinuousLinearMap.circlePow_apply_hilbertBasis`, `ContinuousLinearMap.hasSum_circlePow_hilbertBasis`, `ContinuousLinearMap.conj_linearIsometryEquiv_mem_unitary`, `ContinuousLinearMap.circlePow_conj_unitary`.
- `ContinuousLinearMap.exists_circlePow_witness`.

**Literature-linked results**

- *theorem, close match* — Unitarity, semigroup/group composition laws under branch assumptions, and norm equivalence properties of circle fractional powers. (34 declarations; Ambrose 1944; Bhatia & Davis 1984)

**Sources**: [Sz.-Nagy, Foias, Bercovici & Kérchy 2010](https://doi.org/10.1007/978-1-4419-6094-8), *Harmonic Analysis of Operators on Hilbert Space*; [Murphy 1990](https://doi.org/10.1016/c2009-0-22289-6), *C*–Algebras and Operator Theory*; [Ambrose 1944](https://doi.org/10.1215/s0012-7094-44-01151-8), *Spectral resolution of groups of unitary operators*; [Bhatia & Davis 1984](https://doi.org/10.1080/03081088408817578), *A bound for the spectral variation of a unitary operator*


### Unitary Spectral Projection-Valued Measures and Circle Multiplication

`PaperLib.Analysis.Spectral.UnitarySpectralPVM` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Spectral/UnitarySpectralPVM.lean) · 29 public theorems · 7 definitions · 504 lines

Projection-valued spectral measure bridge for surjective complex-linear isometries `U : H ≃ₗᵢ[ℂ] H` on a complex Hilbert space `H` via `MeasureTheory.unitaryEquivSpectralPVM U` on `Metric.sphere (0 : ℂ) 1`, integer-power unitary group actions (`unitaryEquivZPow`), unitary conjugacy invariance of spectral PVMs, unit-modulus `L²`-multiplication operators (`mulUnitModulusEquiv`), and the canonical circle multiplication operator `mulCircleEquiv`.

**Public declarations** (extracted from source; the module docstring lists none)

`mulUnitModulusEquiv`, `coeFn_mulUnitModulusEquiv`, `coeFn_mulUnitModulusEquiv_symm`, `linearIsometryEquiv_toCLM_mem_unitary`, `unitaryEquivSpectralPVM`, `unitaryEquivSpectralPVM_diag_univ`, `unitaryEquivSpectralPVM_integral_id`, `unitaryEquivZPow`, `unitaryEquivZPow_add`, `unitaryEquivZPow_neg`, `unitaryEquivZPow_zpow`, `unitaryEquivZPow_natCast`, `unitaryEquivZPow_neg_natCast`, `unitaryEquivZPow_toCLM`, `unitaryEquivSpectralPVM_integral_zpow`, `inner_unitaryEquivZPow_right`, `inner_unitaryEquivZPow_left`, `unitaryEquivSpectralPVM_eq_unitaryConj`, `unitaryEquivSpectralPVM_diag_of_intertwines`, `unitaryEquivSpectralPVM_proj_of_intertwines`, `mulCircleEquiv`, `coeFn_mulCircleEquiv`, `coeFn_mulCircleEquiv_symm`, `coeFn_mulCircleEquiv_zpow`, `unitaryEquivSpectralPVM_mulCircleEquiv`, `unitaryEquivSpectralPVM_mulCircleEquiv_diag`, `unitaryEquivSpectralPVM_mulCircleEquiv_diag_const_one`

**Literature-linked results**

- *theorem, close match* — Full unitary spectral theorem proofs identifying powers of unitary operators with Z-multiplication on L2 spectral spaces. (29 declarations; Ambrose 1944; Karaev 2006)

**Sources**: [Sz.-Nagy, Foias, Bercovici & Kérchy 2010](https://doi.org/10.1007/978-1-4419-6094-8), *Harmonic Analysis of Operators on Hilbert Space*; [Schmüdgen 2012](https://doi.org/10.1007/978-94-007-4753-1), *Unbounded Self-adjoint Operators on Hilbert Space*; [Ambrose 1944](https://doi.org/10.1215/s0012-7094-44-01151-8), *Spectral resolution of groups of unitary operators*; [Karaev 2006](https://doi.org/10.1016/j.jfa.2006.04.030), *Berezin symbol and invertibility of operators on the functional Hilbert spaces*


### Unitary Tensor Spectrum, Circle Convolution Powers, and Symmetric Fock Sectors

`PaperLib.Analysis.Spectral.UnitaryTensorSpectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Spectral/UnitaryTensorSpectrum.lean) · 37 public theorems · 28 definitions · 1,462 lines

Spectral theory of tensor powers `SymmetricFock.TensorPow` and symmetric Bosonic sectors `SymmetricFock.SymSector` for unitary operators `U : H ≃ₗᵢ[ℂ] H` on a complex Hilbert space `H`:

1. **Circle convolution powers (`MeasureTheory.circleConvPow`)**: `n`-fold multiplicative convolution power of a Borel measure on `Metric.sphere (0 : ℂ) 1`, Fourier moments, and preservation of absolute continuity.
2. **Diagonal spectral measures and Lebesgue spectrum criterion**: identification of the diagonal spectral measure of `TensorPow.unitaryPow U n` and `SymmetricFock.symEquiv n U` with `circleConvPow ((unitaryEquivSpectralPVM U).diag ξ) n`, multiplication model `mulCirclePiEquiv`, and Lebesgue spectrum criteria on `SymSector H n`.
3. **Polarized symmetric tensors (`SymmetricFock.symPolarized`)**: polarization via inclusion-exclusion, permanent inner products, equivariance, multilinearity, continuity, and totality from any dense linear span.
4. **Tensor-square decomposition for simple continuous spectrum**: `tensorPowTwoEquivHilbertTensor`, `unitaryPow_two_intertwines_symSector_prod`, and non-vacuity / sharpness witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`circleConvPow`, `circleConvPow_zero`, `circleConvPow_succ`, `circleConvPow_one`, `integral_zpow_circleConvPow`, `circleConvPow_absolutelyContinuous`, `circleConvPow_equiv`, `mulCirclePiEquiv`, `coeFn_mulCirclePiEquiv`, `unitaryEquivZPow_tensorPow_purePow`, `unitaryEquivZPow_symSectorUnitary_symPow`, `diag_tensorPow_purePow`, `diag_symSectorUnitary`, `diag_symSectorUnitary_symPow`, `tensorPowEquivMulCirclePi`, `tensorPowEquivMulCirclePi_unitaryPow`, `diag_tensorPow_ac_of_isCyclicVector`, `diag_symSectorUnitary_ac_of_isCyclicVector`, `hasLebesgueUnitarySpectrum_symSectorUnitary_of_circleConvPow_equiv`, `hasLebesgueUnitarySpectrum_symSectorUnitary_of_tendsto_fourier_sq`, `symPolarized`, `inner_symPolarized_symPow`, `inner_symPolarized`, `symSectorUnitary_symPolarized`, `symPolarized_add`, `symPolarized_smul`, `symPolarized_perm`, `continuous_symPolarized_update`, `symPolarized_const`, `dense_span_symPolarized_of_dense_span`, `tensorPowTwoEquivHilbertTensor`, `tensorPowTwoEquivHilbertTensor_purePow`, `tensorPowTwoEquivHilbertTensor_unitaryPow`, `unitaryPow_two_intertwines_symSector_prod`, `circleConvPow_uniformSphereMeasure_succ`, `hasLebesgueUnitarySpectrum_symSectorUnitary_mulCircleEquiv_uniformSphere`, `hasLebesgueUnitarySpectrum_symSectorUnitary_bilateralShift`, `not_hasLebesgueUnitarySpectrum_symSectorUnitary_zero`, `exists_unitaryPow_two_intertwines_symSector_prod_mulExpUnitIntervalEquiv`, `not_exists_equiv_tensorPow_two_symSector_prod_complex` …

**Literature-linked results**

- *theorem, close match* — Spectral measure convolution identities for tensor powers of unitary operators and symmetric Fock-space equivariance theorems. (37 declarations; Ambrose 1944; Kurlberg & Rudnick 2001; Arbabi & Mezić 2017)

**Sources**: [Sz.-Nagy, Foias, Bercovici & Kérchy 2010](https://doi.org/10.1007/978-1-4419-6094-8), *Harmonic Analysis of Operators on Hilbert Space*; [Parthasarathy 1992](https://doi.org/10.1007/978-3-0348-0566-7), *An Introduction to Quantum Stochastic Calculus*; [Ambrose 1944](https://doi.org/10.1215/s0012-7094-44-01151-8), *Spectral resolution of groups of unitary operators*; [Kurlberg & Rudnick 2001](https://doi.org/10.1007/s002200100501), *On Quantum Ergodicity for Linear Maps of the Torus*; [Arbabi & Mezić 2017](https://doi.org/10.1137/17m1125236), *Ergodic Theory, Dynamic Mode Decomposition, and Computation of Spectral Properties of the Koopman Operator*


### Variational Inertia, Courant–Fischer Min-Max Eigenvalues, and Involution Merging

`PaperLib.Analysis.Spectral.VariationalInertia` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Spectral/VariationalInertia.lean) · 142 public theorems · 18 definitions · 1,219 lines

Flags: 4 formalization caveats

Variational spectral theory for pairs of bilinear forms `(a, b)` on real vector spaces: submodule definiteness, negative inertia (Morse) index, orthogonal splitting invariance (projection-bundled and projection-free), generalized eigenspaces, Courant–Fischer min-max eigenvalues with Rayleigh boundedness and eigenbasis characterization, principal eigenvalue and ground-state criteria, and linear involution parity decomposition with two-pointer sorted spectral merging.

**Main declarations**

- Definiteness & orthogonality: `LinearMap.BilinForm.IsNegDefOn`, `LinearMap.BilinForm.IsPosDefOn`, `LinearMap.BilinForm.IsNonnegOn`, `LinearMap.BilinForm.IsSubmoduleOrtho`, and `ℝ` witnesses.
- Negative inertia & splitting: `LinearMap.BilinForm.negDefDims`, `LinearMap.BilinForm.negInertiaIndex`, `LinearMap.BilinForm.negInertiaIndex_mono`, `LinearMap.BilinForm.negInertiaIndex_bot`, `LinearMap.BilinForm.negDefDims_eq_of_orthogonal_proj`, `LinearMap.BilinForm.negInertiaIndex_eq_of_orthogonal_proj`, `LinearMap.BilinForm.negInertiaIndex_eq_of_orthogonal_proj_of_isPosDefOn`, `LinearMap.BilinForm.negDefDims_eq_of_exists_ortho_decomp`, `LinearMap.BilinForm.negInertiaIndex_eq_of_exists_ortho_decomp`.
- Generalized eigenspaces & inertia count: `LinearMap.BilinForm.genEigenspace`, `LinearMap.BilinForm.IsGenEigenvec`, `LinearMap.BilinForm.negInertiaIndex_eq_of_b_orthonormal_neg_eigenvecs`, `LinearMap.BilinForm.neg_eigenvalue_count_eq_of_orthogonal_proj`, `LinearMap.BilinForm.neg_eigenvalue_count_eq_of_exists_ortho_decomp`.
- Courant–Fischer min-max: `LinearMap.BilinForm.rayleighQuotient`, `LinearMap.BilinForm.subspaceRayleighSet`, `LinearMap.BilinForm.subspaceRayleighSup`, `LinearMap.BilinForm.courantFischerSet`, `LinearMap.BilinForm.courantFischer`, `LinearMap.BilinForm.bddAbove_subspaceRayleighSet_of_finite`, `LinearMap.BilinForm.exists_submodule_le_finrank_eq`, `LinearMap.BilinForm.exists_ne_zero_of_finrank_pos`, `LinearMap.BilinForm.courantFischer_le_of_le`, `LinearMap.BilinForm.courantFischer_le_succ`, `LinearMap.BilinForm.courantFischer_lt_of_disjoint_genEigenspace`, `LinearMap.BilinForm.courantFischer_eq_eigenvalue_of_b_orthonormal`.
- Principal eigenvalue, involution parity & sorted merge: `LinearMap.BilinForm.principal_eigenvalue_neg_of_zero_eigenvec_of_b_ortho`, `LinearMap.BilinForm.ground_state_eigenvalue_eq_zero_of_b_ne_zero`, `LinearMap.BilinForm.zero_eigenvec_mem_span_of_b_ne_zero`, `LinearMap.BilinForm.evenSubmodule`, `LinearMap.BilinForm.oddSubmodule`, `LinearMap.BilinForm.symmetrize_ne_zero_or_antisymmetrize_ne_zero`, `LinearMap.BilinForm.mergeIndices`, `LinearMap.BilinForm.sortedMerge`, `LinearMap.BilinForm.sortedMergeEigenvec`, `LinearMap.BilinForm.sortedMerge_monotone`, `LinearMap.BilinForm.sortedMerge_eigenvec_mem_genEigenspace`, `LinearMap.BilinForm.sortedMerge_eigenvec_orthonormal`, `LinearMap.BilinForm.sortedMerge_courantFischer_eq`.

**Literature-linked results**

- *theorem, close match* — Courant-Fischer characterization of variational eigenvalues, monotonicity under subspace inclusions, and inertial parity-decomposition inequalities. (142 declarations; Haynsworth 1968; Leissa 2005; Knyazev 1985)

**Sources**: [Horn & Johnson 1991](https://doi.org/10.1017/cbo9780511840371), *Topics in Matrix Analysis*; [Bhatia 1997](https://doi.org/10.1007/978-1-4612-0653-8), *Matrix Analysis*; [Haynsworth 1968](https://doi.org/10.1016/0024-3795(68)90050-5), *Determination of the inertia of a partitioned Hermitian matrix*; [Leissa 2005](https://doi.org/10.1016/j.jsv.2004.12.021), *The historical bases of the Rayleigh and Ritz methods*; [Knyazev 1985](https://doi.org/10.1007/bf01157020), *Sharp a priori error estimates of the Rayleigh-Ritz method without assumptions of fixed sign or compactness*


### Vector Spectral Measure, Active Spectrum, and Vector Resolvent of Hermitian Matrices

`PaperLib.Analysis.Spectral.VectorSpectralMeasure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Spectral/VectorSpectralMeasure.lean) · 29 public theorems · 6 definitions · 806 lines

Flags: 2 formalization caveats

For a complex Hermitian matrix `T : Matrix n n ℂ` (`hT : T.IsHermitian`) and a state vector `φ : EuclideanSpace ℂ n`, this module develops the diagonal scalar spectral measure $\mu_{T,\varphi}$ on $\mathbb{R}$, the active (bright) spectrum $\sigma_{\mathrm{act}}(T, \varphi)$, the complex and real vector resolvents $R_{T,\varphi}(z) = \langle \varphi, (T - z I)^{-1} \varphi \rangle$, and the continuous Riemann-sphere extension of $R_{T,\varphi}$ to `OnePoint ℂ`.

**Main declarations**

- `Matrix.IsHermitian.vectorSpectralMeasure`, `Matrix.IsHermitian.vectorSpectralMeasure_def`, `Matrix.IsHermitian.vectorSpectralMeasure_apply`, `Matrix.IsHermitian.vectorSpectralMeasure_real_apply`, `Matrix.IsHermitian.isFiniteMeasure_vectorSpectralMeasure`, `Matrix.IsHermitian.vectorSpectralMeasure_univ`, `Matrix.IsHermitian.integral_vectorSpectralMeasure`: diagonal scalar spectral measure $\mu_{T,\varphi} = \sum_i |\langle u_i, \varphi \rangle|^2 \delta_{\lambda_i}$, finiteness, total mass $\|\varphi\|^2$, and Bochner integration formula.
- `Matrix.IsHermitian.activeSpectrum`, `Matrix.IsHermitian.activeSpectrum_def`, `Matrix.IsHermitian.mem_activeSpectrum_iff`, `Matrix.IsHermitian.activeSpectrumFinset`, `Matrix.IsHermitian.activeSpectrumFinset_def`, `Matrix.IsHermitian.mem_activeSpectrumFinset_iff`, `Matrix.IsHermitian.activeSpectrum_subset_range_eigenvalues`, `Matrix.IsHermitian.vectorSpectralMeasure_singleton_eq_zero_iff`: active spectrum of `(T, φ)` and characterization as the point-mass support of $\mu_{T,\varphi}$.
- `Matrix.IsHermitian.vectorResolvent`, `Matrix.IsHermitian.vectorResolvent_def`, `Matrix.IsHermitian.vectorResolvent_apply`, `Matrix.IsHermitian.vectorResolventReal`, `Matrix.IsHermitian.vectorResolventReal_def`, `Matrix.IsHermitian.vectorResolventReal_apply`, `Matrix.IsHermitian.vectorResolvent_ofReal_eq_of_notMem_activeSpectrum`, `Matrix.IsHermitian.resolventTransform_vectorSpectralMeasure`, `Matrix.IsHermitian.vectorResolvent_eq_inner_inv`, `Matrix.IsHermitian.im_vectorResolvent_ge_of_mem_Icc`, `Matrix.IsHermitian.strictMonoOn_vectorResolventReal`: complex and real vector resolvents, identification with `MeasureTheory.resolventTransform` and $\langle \varphi, (T - z)^{-1}\varphi \rangle$, quantitative imaginary-part lower bound on intervals, and strict monotonicity on convex subsets outside the active spectrum.
- `Matrix.IsHermitian.vectorResolventOnePoint`, `Matrix.IsHermitian.vectorResolventOnePoint_def`, `Matrix.IsHermitian.vectorResolventOnePoint_infty`, `Matrix.IsHermitian.vectorResolventOnePoint_coe`, `Matrix.IsHermitian.vectorResolventOnePoint_coe_eq_top_iff`, `Matrix.IsHermitian.continuous_vectorResolventOnePoint`: continuous extension of the vector resolvent to the Riemann sphere `OnePoint ℂ`.
- `Matrix.IsHermitian.activeSpectrum_k2_single`, `Matrix.IsHermitian.one_mem_activeSpectrum_k2_const_one`, `Matrix.IsHermitian.neg_one_notMem_activeSpectrum_k2_const_one`, `Matrix.exists_k2_activeSpectrum_witnesses`: positive and dark-eigenvalue witnesses on $K_2$.

**Literature-linked results**

- *theorem, close match* — Positivity, total mass normalization, and Stieltjes inversion identities linking vector resolvents to discrete Hermitian spectral weights. (29 declarations; Karaev 2006; Simon & Wolff 1986)

**Sources**: [Horn & Johnson 1991](https://doi.org/10.1017/cbo9780511840371), *Topics in Matrix Analysis*; [Bhatia 1997](https://doi.org/10.1007/978-1-4612-0653-8), *Matrix Analysis*; [Karaev 2006](https://doi.org/10.1016/j.jfa.2006.04.030), *Berezin symbol and invertibility of operators on the functional Hilbert spaces*; [Simon & Wolff 1986](https://doi.org/10.1002/cpa.3160390105), *Singular continuous spectrum under rank one perturbations and localization for random hamiltonians*


### Weighted Hilbert Spaces and Exact Operator Norms of Spectral Block Operators

`PaperLib.Analysis.Spectral.WeightedDiagonalBlock` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Spectral/WeightedDiagonalBlock.lean) · 30 public theorems · 5 definitions · 1,069 lines

Flags: 1 formalization caveat

Isometric weighted Hilbert-space theory via `HilbertBasis.HilbertScale`, product-space firm nonexpansiveness preservation, exact quadratic-form maximum eigenvalue identities, and exact operator-norm formulas for $2 \times 2$ upper-triangular and $1 \times 2$ block operators whose blocks are diagonal in an orthonormal Hilbert basis.

**Main declarations**

- **Product firm nonexpansiveness**: `IsFirmlyNonexpansive.prodMap`, `IsFirmlyNonexpansive.prodSndId`.
- **Exact $2 \times 2$ positive-semidefinite block maximum eigenvalue**: `Real.diagQuadMaxEig`, `Real.diagQuadMaxEig_def`, `Real.diagQuadMaxEig_nonneg`, `Real.left_le_diagQuadMaxEig`, `Real.add_le_diagQuadMaxEig`, `Real.diagQuadMaxEig_zero_right`, `Real.diagQuadForm_le_diagQuadMaxEig`, `Real.exists_unit_diagQuadForm_eq_diagQuadMaxEig`.
- **Weighted Hilbert spaces & bounded equivalence**: `HilbertBasis.WeightedScale`, `HilbertBasis.memWeightedScale_of_bdd`, `HilbertBasis.weightedEquiv`, `HilbertBasis.weightedEquiv_apply`, `HilbertBasis.weightedEquiv_symm_val`, `HilbertBasis.weightedToLpEquiv`, `HilbertBasis.norm_sq_weightedScale_eq`, `HilbertBasis.inner_weightedScale_eq`, `HilbertBasis.norm_weightedEquiv_le`, `HilbertBasis.norm_weightedEquiv_symm_le`, `HilbertBasis.weightedBasisElem`.
- **Exact operator norms of weighted diagonal block operators**: `HilbertBasis.opNorm_sq_blockOp_weighted_eq`, `HilbertBasis.opNorm_sq_fstL_comp_blockOp_weighted_eq`, `HilbertBasis.opNorm_sq_blockColOp_weighted_eq`, `HilbertBasis.opNorm_sq_diagonalCLM_comp_weightedEquiv_eq`.
- **Concrete nontrivial witnesses on $\ell^2(\mathbb{N}, \mathbb{R})$**: `HilbertBasis.weightedDiagonalBlock_stdL2_witness`, `HilbertBasis.weightedBlockOp_stdL2_nonisometric_witness`.

**Literature-linked results**

- *theorem, close match* — Boundedness, weighted embedding estimates, and closed-form maximal eigenvalue comparisons for coupled 2x2 diagonal blocks. (30 declarations; Rellich 1937; Lebow & Schechter 1971)

**Sources**: [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Schmüdgen 2012](https://doi.org/10.1007/978-94-007-4753-1), *Unbounded Self-adjoint Operators on Hilbert Space*; [Rellich 1937](https://doi.org/10.1007/bf01571652), *Störungstheorie der Spektralzerlegung*; [Lebow & Schechter 1971](https://doi.org/10.1016/0022-1236(71)90041-3), *Semigroups of operators and measures of noncompactness*


### Intrinsic Weighted $\ell^2$ Fractional Hilbert Scales

`PaperLib.Analysis.Spectral.WeightedHilbertScale` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Spectral/WeightedHilbertScale.lean) · 93 public theorems · 17 definitions · 1,349 lines

Given an index type `ι`, a strictly positive spectral weight function `weight : ι → ℝ`, and an arbitrary real scale exponent `p : ℝ`, this module constructs the intrinsic weighted $\ell^2$ fractional Hilbert scale space `InnerProductSpace.WeightedHilbertScale weight hpos p` of real sequences `coeff : ι → ℝ` satisfying $\sum_i w_i^{2p} u_i^2 < \infty$, endowed with the weighted inner product $\langle u, v \rangle_p = \sum_i w_i^{2p} u_i v_i$.

**Main declarations**

- `InnerProductSpace.WeightedHilbertScale`: bundled weighted $\ell^2$ space with `AddCommGroup`, `Module ℝ`, `NormedAddCommGroup`, `InnerProductSpace ℝ`, `MeasurableSpace`, `BorelSpace`, `CompleteSpace`, and (for `[Countable ι]`) `SeparableSpace` and `SecondCountableTopology`.
- `InnerProductSpace.WeightedHilbertScale.toLpEquiv`: linear isometric equivalence with `lp (fun _ : ι ↦ ℝ) 2` for all `p : ℝ` and all positive weights.
- `InnerProductSpace.WeightedHilbertScale.coordCLM`, `InnerProductSpace.WeightedHilbertScale.mode`, `InnerProductSpace.WeightedHilbertScale.basis`: continuous coordinate functionals, elementary spectral modes, and canonical Hilbert basis.
- `InnerProductSpace.WeightedHilbertScale.zeroEquiv`, `InnerProductSpace.WeightedHilbertScale.equivHilbertScale`, `InnerProductSpace.WeightedHilbertScale.toAmbientCLM`: canonical bridges for `p ≥ 0` to an ambient Hilbert space `H` and `HilbertBasis.HilbertScale`.
- `InnerProductSpace.WeightedHilbertScale.inclusionCLM`, `InnerProductSpace.WeightedHilbertScale.diagMap`, `InnerProductSpace.WeightedHilbertScale.diagCLM`, `InnerProductSpace.WeightedHilbertScale.projFinset`, `InnerProductSpace.WeightedHilbertScale.powerEquiv`: continuous scale embeddings, diagonal operators, finite-set orthogonal projections, and fractional power isometries.
- `InnerProductSpace.WeightedHilbertScale.dualityPairing`, `InnerProductSpace.WeightedHilbertScale.dualityEquiv`, `InnerProductSpace.WeightedHilbertScale.gelfandDual_toAmbientCLM_eq`: dual pairing, Riesz duality identification `StrongDual ℝ H^p ≃ₗᵢ[ℝ] H^{-p}`, and Gelfand-triple compatibility.
- Concrete witnesses on `ℕ` with `weight n = n + 1`: `nontrivial_nat`, `invSqrtNegOne`, and `invSqrtNegOne_notMem_range_inclusionCLM`.

**Literature-linked results**

- *theorem, close match* — Continuous scale embeddings, moment interpolation inequalities, compact inclusion results, and duality identifications for weighted Hilbert scales. (93 declarations; Natterer 1984; Nair, Pereverzev & Tautenhahn 2005; Lebow & Schechter 1971)

**Sources**: [Engl, Hanke & Neubauer 1996](https://doi.org/10.1007/978-94-009-1740-8), *Regularization of Inverse Problems*; [Pazy 1983](https://doi.org/10.1007/978-1-4612-5561-1), *Semigroups of Linear Operators and Applications to Partial Differential Equations*; [Natterer 1984](https://doi.org/10.1080/00036818408839508), *Error bounds for tikhonov regularization in hilbert scales*; [Nair, Pereverzev & Tautenhahn 2005](https://doi.org/10.1088/0266-5611/21/6/003), *Regularization in Hilbert scales under general smoothing conditions*; [Lebow & Schechter 1971](https://doi.org/10.1016/0022-1236(71)90041-3), *Semigroups of operators and measures of noncompactness*


### Weighted Robin–Steklov Variational Forms, Symmetry, Coercivity, and Embedding

`PaperLib.Analysis.Spectral.WeightedRobinSteklov.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Spectral/WeightedRobinSteklov/Basic.lean) · 69 public theorems · 13 definitions · 1,162 lines

Weighted Sobolev variational forms, Stampacchia modulus trace identity, origin-reflection symmetry, shifted Robin coercivity, and compact weighted `L²` embedding on bounded Lipschitz domains `\Omega \subset \mathbb{R}^m` with continuous strictly positive weight `w` on `\overline{\Omega}`:

1. **Weights and symmetric bilinear forms**: `IsContinuousPositiveWeight`, `realInnerBilin`, `weightedLpInnerFormL`, `bilinAddSmul`, `exists_bilinOpNorm_bound`, `weightedGradFormL`, `weightedMassFormL`, `weightedBoundaryFormL`, and `weightedRobinFormL`.
2. **Stampacchia modulus trace and origin-reflection symmetry**: `euclideanFrontierTraceL_abs`, isometric involution `negW1pL`, and invariance of all four forms under `W1p.abs` and `negW1pL`.
3. **Coercivity and weighted `L²` embedding**: weighted Young trace inequality, shifted Robin coercivity, and compact dense infinite-dimensional embedding `weightedValueL` into `L^2(\Omega; w\,dx)`.

**Public declarations** (extracted from source; the module docstring lists none)

`IsContinuousPositiveWeight`, `isContinuousPositiveWeight_def`, `isContinuousPositiveWeight_iff`, `IsContinuousPositiveWeight.exists_bounds`, `IsContinuousPositiveWeight.memLp_top_volume`, `IsContinuousPositiveWeight.memLp_top_surface`, `isContinuousPositiveWeight_const`, `isContinuousPositiveWeight_exp_norm`, `not_isContinuousPositiveWeight_zero`, `realInnerBilin`, `smulConstLp`, `smulConstLp_ae`, `weightedLpInnerFormL`, `weightedLpInnerFormL_def`, `weightedLpInnerFormL_apply`, `bilinAddSmul`, `bilinAddSmul_apply`, `exists_bilinOpNorm_bound`, `weightedGradFormL`, `weightedGradFormL_def`, `weightedGradFormL_apply`, `weightedGradFormL_symm`, `weightedGradFormL_self_nonneg`, `weightedGradFormL_self_eq_zero_iff`, `weightedGradFormL_constOneW1p_right`, `weightedGradFormL_constOneW1p_left`, `weightedMassFormL`, `weightedMassFormL_def`, `weightedMassFormL_apply`, `weightedMassFormL_symm`, `weightedMassFormL_self_nonneg`, `weightedMassFormL_self_pos`, `weightedMassFormL_constOneW1p_pos_of_nonneg`, `weightedBoundaryFormL`, `weightedBoundaryFormL_def`, `weightedBoundaryFormL_apply`, `weightedBoundaryFormL_symm`, `weightedBoundaryFormL_self_nonneg`, `weightedBoundaryFormL_self_pos`, `weightedBoundaryFormL_self_eq_zero_iff` …

**Literature-linked results**

- *theorem, close match* — Establishes the main estimates, identities, and structural theorems for weighted Robin-Steklov Sobolev variational forms, Stampacchia modulus identities, and coercivity. (69 declarations; Behrndt & ter Elst 2015; Levitin & Parnovski 2008; Talenti 1976)

**Sources**: [Grisvard 2011](https://doi.org/10.1137/1.9781611972030), *Elliptic Problems in Nonsmooth Domains*; [Leoni 2017](https://doi.org/10.1090/gsm/181), *A First Course in Sobolev Spaces*; [Maz'ya 2011](https://doi.org/10.1007/978-3-642-15564-2), *Sobolev Spaces*; [Behrndt & ter Elst 2015](https://doi.org/10.1016/j.jde.2015.07.012), *Dirichlet-to-Neumann maps on bounded Lipschitz domains*; [Levitin & Parnovski 2008](https://doi.org/10.1002/mana.200510600), *On the principal eigenvalue of a Robin problem with a large parameter*; [Bogdan 1999](https://doi.org/10.4064/sm-133-1-53-92), *Potential theory for the α-stable Schrödinger operator on bounded Lipschitz domains*; [Talenti 1976](https://doi.org/10.1007/bf02418013), *Best constant in Sobolev inequality*


### Weighted Robin–Steklov Discrete Spectrum, Parity Eigenfunctions, and Variational Duality

`PaperLib.Analysis.Spectral.WeightedRobinSteklov.Spectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Spectral/WeightedRobinSteklov/Spectrum.lean) · 39 public theorems · 3 definitions · 1,468 lines

Flags: 3 formalization caveats

Spectral theory and variational duality for weighted Robin and Steklov eigenvalue problems on bounded Lipschitz domains `\Omega \subset \mathbb{R}^m` with continuous strictly positive weight `w : \mathbb{R}^m \to \mathbb{R}` on `\overline{\Omega}`:

1. **Discrete weighted Robin spectrum and variational eigenvalues**: complete orthonormal eigenbasis of `L^2(\Omega; w\,dx)` with `\lambda_0 \le \lambda_1 \le \cdots \to +\infty`, variational eigenvalues `weightedRobinFirstEig` (`\lambda_{1,\alpha}`) and `weightedRobinSecondEig` (`\lambda_{2,\alpha}`), Rayleigh and Courant–Fischer min-max characterizations, orthogonal Rayleigh principle, monotonicity, and continuity in `\alpha`.
2. **Rayleigh minimizers, nonnegative first eigenfunctions, and even-odd parity**: proves that every Rayleigh minimizer is a weak first Robin eigenfunction, deduces existence of nonzero a.e.-nonnegative first eigenfunctions via `W1p.abs`, constructs an even nonnegative first Robin eigenfunction on origin-symmetric domains with even weights, and derives the odd trial-function lower bound `\lambda_{2,\alpha} M(v, v) \le B_\alpha(v, v)`.
3. **Connected zero-gradient constancy and first nonzero weighted Steklov eigenvalue**: characterizes zero-gradient `W^{1,2}(\Omega)` functions on preconnected domains as scalar multiples of `constOneW1p`, defines `weightedSteklovFirstEig` (`\sigma_1(\Omega; w)`), proves admissible test-function existence, the universal multiplicative Steklov inequality, the extended-real quotient identity over all `u \ne 0`, and strict positivity on connected domains.
4. **Universal Robin–Steklov variational duality**: establishes `0 \le \lambda_{2,\alpha}` for `\alpha \ge -\sigma_1`, exact vanishing `\lambda_{2,-\sigma_1} = 0`, the connected equivalence `\lambda_{2,-\beta} \le 0 \iff \sigma_1 \le \beta`, and the domain-comparison transfer from `\lambda_{2,-\sigma_1}` to `\sigma_1`, together with a concrete witness on the unit disk with weight `e^{\|x\|^2}`.

**Main declarations**

- `TauCeti.PDE.exists_hilbertBasis_nat_weightedRobin`, `TauCeti.PDE.weightedRobinFirstEig`, `TauCeti.PDE.weightedRobinSecondEig`, `TauCeti.PDE.isLeast_weightedRobinFirstEig_rayleigh`, `TauCeti.PDE.weightedRobinSecondEig_le_of_finrank`, `TauCeti.PDE.exists_weightedRobinSecondEig_eigenfunction`, `TauCeti.PDE.isLeast_weightedRobinSecondEig_orth_rayleigh`, `TauCeti.PDE.monotone_weightedRobinFirstEig`, `TauCeti.PDE.monotone_weightedRobinSecondEig`, `TauCeti.PDE.continuous_weightedRobinFirstEig`, `TauCeti.PDE.continuous_weightedRobinSecondEig`.
- `TauCeti.PDE.weightedRobinFormL_eq_of_rayleigh_eq`, `TauCeti.PDE.exists_nonneg_weightedRobinFirstEig_eigenfunction`, `TauCeti.PDE.exists_even_weightedRobinFirstEig_eigenfunction`, `TauCeti.PDE.weightedMassFormL_eq_zero_of_odd_even`, `TauCeti.PDE.weightedRobinSecondEig_mul_le_of_odd`.
- `TauCeti.PDE.exists_eq_smul_constOneW1p_of_gradient_eq_zero`, `TauCeti.PDE.eq_zero_of_gradient_eq_zero_of_weightedBoundaryFormL_eq_zero`, `TauCeti.PDE.weightedSteklovFirstEig`, `TauCeti.PDE.exists_steklov_admissible`, `TauCeti.PDE.weightedSteklovFirstEig_mul_le`, `TauCeti.PDE.sInf_ennreal_steklovQuotient_eq`, `TauCeti.PDE.weightedSteklovFirstEig_pos`.
- `TauCeti.PDE.weightedRobinSecondEig_nonneg_of_neg_weightedSteklovFirstEig_le`, `TauCeti.PDE.weightedRobinSecondEig_neg_weightedSteklovFirstEig`, `TauCeti.PDE.weightedRobinSecondEig_neg_le_zero_iff`, `TauCeti.PDE.weightedSteklovFirstEig_le_of_weightedRobinSecondEig_le`.

**Literature-linked results**

- *theorem, close match* — Establishes the main estimates, identities, and structural theorems for discrete spectrum, parity eigenfunctions, and variational duality for weighted Robin-Steklov problems. (39 declarations; Girouard & Polterovich 2017; Levitin & Parnovski 2008; Fraser & Schoen 2010; Weinstock 1954)

**Sources**: [Grisvard 2011](https://doi.org/10.1137/1.9781611972030), *Elliptic Problems in Nonsmooth Domains*; [Courant & Hilbert 1954](https://doi.org/10.1002/9783527617234), *Methods of Mathematical Physics*; [Davies 1995](https://doi.org/10.1017/cbo9780511623721), *Spectral Theory and Differential Operators*; [Levitin & Parnovski 2008](https://doi.org/10.1002/mana.200510600), *On the principal eigenvalue of a Robin problem with a large parameter*; [Girouard & Polterovich 2017](https://doi.org/10.4171/jst/164), *Spectral geometry of the Steklov problem (Survey article)*; [Behrndt & ter Elst 2015](https://doi.org/10.1016/j.jde.2015.07.012), *Dirichlet-to-Neumann maps on bounded Lipschitz domains*; [Fraser & Schoen 2010](https://doi.org/10.1016/j.aim.2010.11.007), *The first Steklov eigenvalue, conformal geometry, and minimal surfaces*; [Weinstock 1954](https://doi.org/10.1512/iumj.1954.3.53036), *Inequalities for a Classical Eigenvalue Problem*


### Critical Sobolev Exponents, Coordinate-Split Transfer, and Euclidean Frontier Traces

`PaperLib.Analysis.Spectral.WeightedRobinSteklov.Trace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Spectral/WeightedRobinSteklov/Trace.lean) · 54 public theorems · 11 definitions · 1,155 lines

Under standard Lean axioms, this module develops bounded Lipschitz domain geometry, critical Sobolev and boundary-trace exponent inequalities, Euclidean coordinate-split equivalences, Rellich--Kondrachov compactness, subcritical interior embeddings, and the canonical general-$p$ and $L^2$ Euclidean frontier trace operators on bounded Lipschitz domains $\Omega \subset \mathbb{R}^m$:

**Main definitions**

- `PaperLib.Analysis.Sobolev.sobolevCriticalExp`, `PaperLib.Analysis.Sobolev.traceCriticalExp`: critical interior conjugate exponent $p^* = m p / (m - p)$ and critical boundary-trace exponent $p_* = (m - 1) p / (m - p)$.
- `PaperLib.Analysis.Sobolev.euclideanSplitOpens`, `PaperLib.Analysis.Sobolev.w1pEuclideanSplitEquivL`, `PaperLib.Analysis.Sobolev.lpInteriorSplitEquiv`, `PaperLib.Analysis.Sobolev.lpSurfaceSplitEquiv`: orthogonal first-coordinate splitting of open domains and induced Sobolev and interior/surface $L^q$ equivalences.
- `PaperLib.Analysis.Sobolev.subcriticalInteriorEmbeddingL`: compact subcritical interior Sobolev embedding $W^{1,p}(\Omega) \to_L L^r(\Omega)$ ($1 \le r < p^*$).
- `PaperLib.Analysis.Sobolev.constOneW1p`: constant function $1$ in $W^{1,2}(\Omega)$.
- `PaperLib.Analysis.Sobolev.euclideanFrontierTraceLpL`, `PaperLib.Analysis.Sobolev.euclideanFrontierTraceL`: continuous linear Euclidean frontier trace operators $W^{1,q}(\Omega) \to_L L^q(\partial\Omega, \sigma_{\partial\Omega})$ ($1 \le q < \infty$) and the Hilbert $q = 2$ specialization.

**Main results**

- `PaperLib.Analysis.Sobolev.isBounded_of_isBoundedLipschitzDomain`, `PaperLib.Analysis.Sobolev.dim_pos_of_isBoundedLipschitzDomain`, `PaperLib.Analysis.Sobolev.isFiniteMeasure_restrict_of_isBounded`, `PaperLib.Analysis.Sobolev.isFiniteMeasure_restrict_of_isBoundedLipschitzDomain`, `PaperLib.Analysis.Sobolev.isFiniteMeasure_euclideanSurfaceMeasure`, `PaperLib.Analysis.Sobolev.euclideanSurfaceMeasure_ball_pos_of_mem_frontier`, `PaperLib.Analysis.Sobolev.eqOn_frontier_of_continuousOn_of_ae_eq`: finiteness, local surface positivity, and continuous boundary uniqueness.
- `PaperLib.Analysis.Sobolev.lt_traceCriticalExp`, `PaperLib.Analysis.Sobolev.traceCriticalExp_lt_sobolevCriticalExp`, `PaperLib.Analysis.Sobolev.lt_sobolevCriticalExp`, `PaperLib.Analysis.Sobolev.traceAuxExp_lt_sobolevCriticalExp`, `PaperLib.Analysis.Sobolev.inv_ofReal_lt_inv_ofReal_add_inv_natCast`: critical exponent orderings and reciprocal gain inequalities.
- `PaperLib.Analysis.Sobolev.isCompactOperator_valueL_of_isBoundedLipschitzDomain`, `PaperLib.Analysis.Sobolev.denseRange_restrictL_ofTestFunction_of_isBoundedLipschitzDomain`, `PaperLib.Analysis.Sobolev.isCompactOperator_subcriticalInteriorEmbeddingL`: Rellich--Kondrachov interior compactness and smooth test-function density.
- `PaperLib.Analysis.Sobolev.euclideanFrontierTraceLpL_ae_eq_of_continuousOn`, `PaperLib.Analysis.Sobolev.eq_euclideanFrontierTraceLpL`, `PaperLib.Analysis.Sobolev.mem_w1p0Submodule_iff_euclideanFrontierTraceLpL_eq_zero`, `PaperLib.Analysis.Sobolev.euclideanFrontierTraceLpL_posPartAbove_ae`, `PaperLib.Analysis.Sobolev.euclideanFrontierTraceLpL_abs_ae`, `PaperLib.Analysis.Sobolev.exists_norm_euclideanFrontierTraceL_le_mul_rpow`, `PaperLib.Analysis.Sobolev.isCompactOperator_euclideanFrontierTraceL`, `PaperLib.Analysis.Sobolev.denseRange_euclideanFrontierTraceL`: continuous boundary evaluation, uniqueness, $W^{1,q}_0$ kernel characterization, Stampacchia lattice compatibility, multiplicative trace interpolation, compactness, and dense range.

**Literature-linked results**

- *theorem, close match* — Establishes domain measure finiteness, local surface positivity, critical exponent orderings, coordinate-split compactness and test-function density, subcritical interior embeddings, general-q and L^2 boundary trace evaluations, kernel characterizations, lattice commutation, multiplicative trace bounds, compactness, and dense range. (54 declarations; Behrndt & ter Elst 2015; Bogdan 1999; Costabel 1988; Jerison & Kenig 1995)

**Sources**: [Grisvard 2011](https://doi.org/10.1137/1.9781611972030), *Elliptic Problems in Nonsmooth Domains*; [Leoni 2017](https://doi.org/10.1090/gsm/181), *A First Course in Sobolev Spaces*; [Dauge 1988](https://doi.org/10.1007/bfb0086682), *Elliptic Boundary Value Problems on Corner Domains*; [Ziemer 1989](https://doi.org/10.1007/978-1-4612-1015-3), *Weakly Differentiable Functions*; [Behrndt & ter Elst 2015](https://doi.org/10.1016/j.jde.2015.07.012), *Dirichlet-to-Neumann maps on bounded Lipschitz domains*; [Costabel 1988](https://doi.org/10.1137/0519043), *Boundary Integral Operators on Lipschitz Domains: Elementary Results*; [Marschall 1987](https://doi.org/10.1007/bf01169082), *The trace of Sobolev-Slobodeckij spaces on Lipschitz domains*; [Bogdan 1999](https://doi.org/10.4064/sm-133-1-53-92), *Potential theory for the α-stable Schrödinger operator on bounded Lipschitz domains*; [Jerison & Kenig 1995](https://doi.org/10.1006/jfan.1995.1067), *The Inhomogeneous Dirichlet Problem in Lipschitz Domains*; [Talenti 1976](https://doi.org/10.1007/bf02418013), *Best constant in Sobolev inequality*


### Well-Bounded Operators, Spectral Families, and Type (B) Operators

`PaperLib.Analysis.Spectral.WellBounded` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Spectral/WellBounded.lean) · 53 public theorems · 10 definitions · 1,338 lines

A bounded linear operator `T` on a normed space `X` over `ℝ` or `ℂ` is *well-bounded* (Smart 1960) if it admits an `AC[a, b]` functional-calculus polynomial bound

**Main declarations**

- **Well-bounded operators**: `ContinuousLinearMap.IsWellBounded`, `ContinuousLinearMap.isWellBounded_def`, `ContinuousLinearMap.isWellBounded_iff`, `ContinuousLinearMap.isWellBounded_iff_intervalIntegral`.
- **Spectral families of projections**: `ContinuousLinearMap.IsConcentratedOn`, `ContinuousLinearMap.isConcentratedOn_def`, `ContinuousLinearMap.isConcentratedOn_iff`, `ContinuousLinearMap.IsSpectralFamily`, `ContinuousLinearMap.isSpectralFamily_def`, `ContinuousLinearMap.isSpectralFamily_iff`, `ContinuousLinearMap.IsSpectralFamily.commute`.
- **Interval partitions and Riemann–Stieltjes operator integrals**: `ContinuousLinearMap.IntervalPartition`, `ContinuousLinearMap.IntervalPartition.twoPoint`, `ContinuousLinearMap.IntervalPartition.insertPt`, `ContinuousLinearMap.IntervalPartition.atTop_neBot`, `ContinuousLinearMap.IntervalPartition.orderEmbOfFin_zero_eq_a`, `ContinuousLinearMap.IntervalPartition.orderEmbOfFin_last_eq_b`, `ContinuousLinearMap.riemannStieltjesSum`, `ContinuousLinearMap.riemannStieltjesSum_const`, `ContinuousLinearMap.comp_sub_orderEmbOfFin`, `ContinuousLinearMap.sum_smul_sub_eq`, `ContinuousLinearMap.aeval_riemannStieltjesSum`, `ContinuousLinearMap.HasRiemannStieltjesIntegral`.
- **Type (B) well-bounded operators, base cases, and sharpness**: `ContinuousLinearMap.IsWellBoundedTypeB`, `ContinuousLinearMap.isWellBounded_of_hasRiemannStieltjesIntegral_id`, `ContinuousLinearMap.isWellBoundedTypeB_of_hasRiemannStieltjesIntegral_id`, `ContinuousLinearMap.isWellBoundedTypeB_real_smul_id`, `ContinuousLinearMap.isWellBoundedTypeB_zero`, `ContinuousLinearMap.isWellBoundedTypeB_id`, `ContinuousLinearMap.isWellBoundedTypeB_of_isIdempotentElem`, `ContinuousLinearMap.not_isWellBounded_I_smul_id`.
- **Increasing sequences of projections**: `ContinuousLinearMap.IsIncreasingProjSeq`, `ContinuousLinearMap.isIncreasingProjSeq_def`, `ContinuousLinearMap.isIncreasingProjSeq_iff`, `ContinuousLinearMap.IsIncreasingProjSeq.commute`, `ContinuousLinearMap.IsIncreasingProjSeq.ne_of_ne`.

**Literature-linked results**

- *theorem, close match* — Structural characterizations of well-bounded and type-(B) operators via uniformly bounded families of projections and Stieltjes representations. (53 declarations; Ringrose 1960; Ringrose 1963; Berkson & Gillespie 1984)

**Sources**: [Albiac & Kalton 2016](https://doi.org/10.1007/978-3-319-31557-7), *Topics in Banach Space Theory*; [Müller 2003](https://doi.org/10.1007/978-3-0348-7788-6), *Spectral Theory of Linear Operators and Spectral Systems in Banach Algebras*; [Ringrose 1960](https://doi.org/10.1017/s1446788700026008), *On well-bounded operators*; [Ringrose 1963](https://doi.org/10.1112/plms/s3-13.1.613), *On Well-Bounded Operators. II*; [Berkson & Gillespie 1984](https://doi.org/10.1112/jlms/s2-30.2.305), *Absolutely Continuous Functions of Two Variables and Well-Bounded Operators*


### Weyl's Criterion for Self-Adjoint Operators and Projection Sums

`PaperLib.Analysis.Spectral.WeylCriterion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Spectral/WeylCriterion.lean) · 6 public theorems · 0 definitions · 317 lines

Weyl's approximate-eigenvector characterization of the spectrum for bounded self-adjoint operators on complete complex Hilbert spaces, together with spectral confinement and midpoint reflection symmetry for the sum of two orthogonal projections:

1. **Bounded-below invertibility and Weyl's criterion**: every bounded-below self-adjoint operator is invertible (`ContinuousLinearMap.isUnit_of_isSelfAdjoint_of_boundedBelow`), yielding both the `ε`-approximate eigenvector characterization (`ContinuousLinearMap.mem_spectrum_iff_exists_unit_approxEigenvector`) and the sequential unit approximate eigenvector characterization (`ContinuousLinearMap.mem_spectrum_iff_exists_seq_unit_approxEigenvector`), as well as vanishing of self-adjoint operators with spectrum contained in `{0}` (`ContinuousLinearMap.eq_zero_of_isSelfAdjoint_of_spectrum_subset_zero`).
2. **Spectrum of the sum of two orthogonal projections**: for orthogonal projections `P, Q` (`IsStarProjection P`, `IsStarProjection Q`), every point of `spectrum ℂ (P + Q)` is real and lies in `[0, 2]` (`ContinuousLinearMap.mem_spectrum_add_of_isStarProjection`), and the open interval `(0, 2)` is invariant under `μ ↦ 2 - μ` (`ContinuousLinearMap.two_sub_mem_spectrum_add_of_isStarProjection`).

**Main declarations**

- `ContinuousLinearMap.isUnit_of_isSelfAdjoint_of_boundedBelow`
- `ContinuousLinearMap.mem_spectrum_iff_exists_unit_approxEigenvector`
- `ContinuousLinearMap.mem_spectrum_iff_exists_seq_unit_approxEigenvector`
- `ContinuousLinearMap.eq_zero_of_isSelfAdjoint_of_spectrum_subset_zero`
- `ContinuousLinearMap.mem_spectrum_add_of_isStarProjection`
- `ContinuousLinearMap.two_sub_mem_spectrum_add_of_isStarProjection`

**Literature-linked results**

- *theorem, close match* — Theorems proving boundedness-below invertibility and Weyl approximate-eigenvector equivalences for membership in the spectrum of self-adjoint operators. (8 declarations; Fuglede 1950; Davis & Kahan 1970)

**Sources**: [Schmüdgen 2012](https://doi.org/10.1007/978-94-007-4753-1), *Unbounded Self-adjoint Operators on Hilbert Space*; [Weidmann 1980](https://doi.org/10.1007/978-1-4612-6027-1), *Linear Operators in Hilbert Spaces*; [Fuglede 1950](https://doi.org/10.1073/pnas.36.1.35), *A Commutativity Theorem for Normal Operators*; [Davis & Kahan 1970](https://doi.org/10.1137/0707001), *The Rotation of Eigenvectors by a Perturbation. III*


### Seeley Weyl Remainder Estimates, Eigenvalue Inversion, and One-Dimensional Sharpness

`PaperLib.Analysis.Spectral.WeylRemainder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Spectral/WeylRemainder.lean) · 11 public theorems · 2 definitions · 846 lines

Flags: **1 megatheorem** (stated, not proved) · 4 results depend on megatheorems · 1 formalization caveat

Sharp $O(\lambda^{(d-1)/2})$ Weyl counting-function remainder theory for variational Laplacians on nonempty smooth bounded Euclidean domains $\Omega \subset \mathbb{R}^d$ ($d \ge 1$) sandwiched between the Neumann and Dirichlet energy forms, specializing to the Dirichlet and Robin Laplacians, asymptotic inversion from counting remainders to distinct-eigenvalue remainders $O(k^{1/d})$, and unconditional one-dimensional base-case and sharpness results:

1. **Eigenvalue counting function (`PaperLib.MeasureTheory.eigenvalueCountingLe`)**: cardinal $\#\{k \in \mathbb{N} : \nu_k \le \lambda\}$ of sublevel indices, monotonicity under $\nu_k \to +\infty$, and positivity when $\nu_0 \le \lambda$.
2. **Asymptotic counting-to-eigenvalue inversion (`PaperLib.MeasureTheory.eigenvalue_weyl_remainder_of_counting_remainder`)**: proved under standard Lean axioms via the mean value inequality on positive real powers, converting $\kappa_\ell - W \mu_\ell^{d/2} = O(\mu_\ell^{(d-1)/2})$ into $\mu_\ell - W^{-2/d} \kappa_\ell^{2/d} = O(\kappa_\ell^{1/d})$.
3. **One-dimensional base case and sharpness under standard Lean axioms (`PaperLib.MeasureTheory.interval_dirichlet_weyl_remainder`, `PaperLib.MeasureTheory.not_exists_two_term_weyl_counting_interval`, `PaperLib.MeasureTheory.not_weyl_remainder_of_scaled_interval_dirichlet`)**: exact bound $|N_\nu(\lambda) - L_{0,1}(b-a)\lambda^{1/2}| \le 1$ on $(a, b)$, impossibility of any two-term Weyl counting expansion $c_1 \lambda^{1/2}(1 + c_2 \lambda^{-1/2}(1 + \eta(\lambda)))$ with $c_1 > 0$ and $\eta(\lambda) \to 0$ on $(0, \pi)$, and failure of the $O(1)$ remainder for non-unit principal-symbol scaling $c (k + 1)^2$ ($c > 0$, $c \neq 1$).
4. **Unified Seeley--Ivrii--Pham The Lai--Hörmander--Safarov--Vassiliev variational Weyl remainder megatheorem and corollaries**: `PaperLib.MeasureTheory.seeley_ivrii_hormander_variational_weyl_remainder`, deriving `PaperLib.MeasureTheory.seeley_dirichlet_weyl_remainder`, `PaperLib.MeasureTheory.seeley_robin_weyl_remainder`, `PaperLib.MeasureTheory.dirichlet_distinct_eigenvalue_weyl_remainder`, and `PaperLib.MeasureTheory.robin_distinct_eigenvalue_weyl_remainder`.

**Megatheorems (literature results taken as axioms)**

- `seeley_ivrii_hormander_variational_weyl_remainder` — Seeley--Ivrii--Pham The Lai--Hörmander--Safarov--Vassiliev Sharp Weyl Remainder for Variational Laplacians [Seeley 1978; Seeley 1980; Ivrii 1980; Hörmander 2009]

**Main definitions**

- `PaperLib.MeasureTheory.eigenvalueCountingLe`: eigenvalue counting function $\#\{k \in \mathbb{N} : \nu_k \le \lambda\}$.

**Main results**

- `PaperLib.MeasureTheory.eigenvalueCountingLe_def`, `PaperLib.MeasureTheory.eigenvalueCountingLe_mono`, `PaperLib.MeasureTheory.one_le_eigenvalueCountingLe`: basic properties of the counting function.
- `PaperLib.MeasureTheory.eigenvalue_weyl_remainder_of_counting_remainder`: asymptotic inversion from counting-function remainders to eigenvalue remainders.
- `PaperLib.MeasureTheory.interval_dirichlet_weyl_remainder`, `PaperLib.MeasureTheory.not_exists_two_term_weyl_counting_interval`, `PaperLib.MeasureTheory.not_weyl_remainder_of_scaled_interval_dirichlet`: one-dimensional Dirichlet base case, failure of a two-term Weyl counting expansion on $(0, \pi)$, and sharpness of the unit-symbol variational bracket.
- `PaperLib.MeasureTheory.seeley_ivrii_hormander_variational_weyl_remainder`: unified sharp $O(\lambda^{(d-1)/2})$ Weyl remainder pillar for symmetric variational forms sandwiched between the Neumann and Dirichlet forms on smooth bounded Euclidean domains.
- `PaperLib.MeasureTheory.seeley_dirichlet_weyl_remainder`, `PaperLib.MeasureTheory.seeley_robin_weyl_remainder`, `PaperLib.MeasureTheory.dirichlet_distinct_eigenvalue_weyl_remainder`, `PaperLib.MeasureTheory.robin_distinct_eigenvalue_weyl_remainder`: Dirichlet and Robin counting and distinct-eigenvalue Weyl remainders derived as `@[megatheorem_corollary]` consequences.

**Literature-linked results**

- *theorem, close match* — Monotonicity and positivity of the eigenvalue counting function, asymptotic counting-to-eigenvalue inversion, one-dimensional Dirichlet remainder bound, failure of a two-term Weyl counting expansion on (0, pi), and sharpness of the unit-symbol variational bracket under non-unit scaling. (7 declarations; Seeley 1978; Seeley 1980; Ivrii 1980)
- *theorem, exact match* — Formalization of the unified Seeley-Ivrii-Hormander-Safarov-Vassiliev sharp O(lambda^((d-1)/2)) Weyl remainder estimate for symmetric variational forms sandwiched between the Neumann and Dirichlet energy forms on smooth bounded Euclidean domains (Hormander Vol. IV, Thm. 29.3.3; Safarov-Vassiliev, Ch. 1, Thm. 1.6.1 & Cor. 1.6.2). (1 declaration; Seeley 1978; Seeley 1980; Ivrii 1980; Hörmander 2009)
- *theorem, exact match* — Corollary of the unified variational Weyl remainder pillar establishing the Seeley-Ivrii-Hormander sharp O(lambda^((d-1)/2)) remainder estimate for the Dirichlet Laplacian on smooth bounded Euclidean domains. (1 declaration; Seeley 1978; Seeley 1980; Ivrii 1980; Hörmander 2009)
- *theorem, exact match* — Corollary of the unified variational Weyl remainder pillar establishing the Seeley-Ivrii-Hormander sharp O(lambda^((d-1)/2)) remainder estimate for the Robin Laplacian on smooth bounded Euclidean domains. (1 declaration; Seeley 1980; Ivrii 1980; Hörmander 2009)
- *theorem, close match* — Distinct-eigenvalue Weyl remainder formulation for the Dirichlet Laplacian derived from the sharp Dirichlet counting asymptotics. (1 declaration; Seeley 1978; Seeley 1980; Ivrii 1980; Hörmander 2009)
- *theorem, close match* — Distinct-eigenvalue Weyl remainder formulation for the Robin Laplacian derived from the sharp Robin counting asymptotics. (1 declaration; Seeley 1980; Ivrii 1980; Hörmander 2009)

**Sources**: [Dimassi & Sjöstrand 1999](https://doi.org/10.1017/cbo9780511662195), *Spectral Asymptotics in the Semi-Classical Limit*; [Hörmander 2009](https://doi.org/10.1007/978-3-642-00136-9), *The Analysis of Linear Partial Differential Operators IV*; [Safarov & Vassiliev 1996](https://doi.org/10.1090/mmono/155), *The Asymptotic Distribution of Eigenvalues of Partial Differential Operators*; [Seeley 1978](https://doi.org/10.1016/0001-8708(78)90013-0), *A sharp asymptotic remainder estimate for the eigenvalues of the Laplacian in a domain of R3*; [Seeley 1980](https://doi.org/10.2307/2374196), *An Estimate Near the Boundary for the Spectral Function of the Laplace Operator*; [Ivrii 1980](https://doi.org/10.1007/bf01086550), *Second term of the spectral asymptotic expansion of the Laplace-Beltrami operator on manifolds with boundary*


### Tubular Frontier and Collar Volume Bounds for Bounded Lipschitz Domains

`PaperLib.Analysis.Spectral.WeylRiesz.LipschitzTube` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Spectral/WeylRiesz/LipschitzTube.lean) · 19 public theorems · 0 definitions · 712 lines

Quantitative `O(ε)` volume bounds for tubular closed thickenings of the frontier and inner/outer boundary collars of bounded Lipschitz domains, together with Euclidean ball instantiations and a unit-ball collar sharpness witness.

**Main declarations**

- `MeasureTheory.volume_graphBand`, `MeasureTheory.volume_real_graphBand`: exact Lebesgue measure formulas `2 * τ * volume B` for vertical bands `|z.fst - γ z.snd| ≤ τ` over `z.snd ∈ B` in `WithLp 2 (ℝ × E)`.
- `Bornology.IsBounded.volume_cthickening_frontier_lt_top`: finiteness of `volume (Metric.cthickening ε (frontier Ω))` for bounded `Ω`.
- `Set.IsLipschitzDomain.exists_volume_cthickening_frontier_le`, `Set.IsLipschitzDomain.isBigO_volume_cthickening_frontier`: tubular frontier volume bound `volume.real (Metric.cthickening ε (frontier Ω)) ≤ C * ε` on `(0, R]` and `=O[𝓝[>] 0] id` asymptotics for bounded Lipschitz domains.
- `Set.sdiff_infDist_frontier_subset_cthickening`, `Set.thickening_sdiff_subset_cthickening_frontier`: geometric inclusions of the inner and outer `ε`-collars into `Metric.cthickening ε (frontier Ω)`.
- `Set.IsLipschitzDomain.volume_real_sdiff_infDist_frontier`, `Set.IsLipschitzDomain.exists_volume_sdiff_infDist_frontier_le`, `Set.IsLipschitzDomain.exists_volume_sub_infDist_frontier_le`, `Set.IsLipschitzDomain.exists_volume_thickening_sdiff_le`, `Set.IsLipschitzDomain.isBigO_volume_sdiff_infDist_frontier`, `Set.IsLipschitzDomain.isBigO_volume_sub_infDist_frontier`, `Set.IsLipschitzDomain.isBigO_volume_thickening_sdiff`: inner and outer collar `O(ε)` volume bounds and `=O[𝓝[>] 0] id` asymptotics for bounded Lipschitz domains.
- `Set.isLipschitzDomain_ball`, `Set.ball_inter_infDist_frontier_gt_eq`, `MeasureTheory.volume_real_unitBall_sdiff_infDist_frontier`, `MeasureTheory.exists_le_volume_unitBall_sdiff_infDist_frontier`, `MeasureTheory.not_isLittleO_volume_unitBall_sdiff_infDist_frontier`: Euclidean ball Lipschitz domain instantiation `(Metric.ball x₀ r).IsLipschitzDomain (EuclideanSpace ℝ (Fin (d - 1)))`, exact inner-collar characterization `{x ∈ ball x₀ r | ε < infDist x (∂ ball x₀ r)} = ball x₀ (r - ε)`, exact unit-ball collar volume `(1 - (1 - ε) ^ d) |B(0, 1)|`, and linear lower bound `c * ε ≤ ...` witnessing sharpness of the `O(ε)` rate.

**Literature-linked results**

- *theorem, close match* — Establishes the main estimates, identities, and structural theorems for tubular frontier and collar volume asymptotics on bounded Lipschitz domains. (19 declarations; Bogdan 1999; Behrndt & ter Elst 2015)

**Sources**: [Maggi 2012](https://doi.org/10.1017/cbo9781139108133), *Sets of Finite Perimeter and Geometric Variational Problems*; [Grisvard 2011](https://doi.org/10.1137/1.9781611972030), *Elliptic Problems in Nonsmooth Domains*; [Leoni 2017](https://doi.org/10.1090/gsm/181), *A First Course in Sobolev Spaces*; [Bogdan 1999](https://doi.org/10.4064/sm-133-1-53-92), *Potential theory for the α-stable Schrödinger operator on bounded Lipschitz domains*; [Behrndt & ter Elst 2015](https://doi.org/10.1016/j.jde.2015.07.012), *Dirichlet-to-Neumann maps on bounded Lipschitz domains*


### Semigroups and Sectorial Resolvents of Upper-Semibounded Self-Adjoint Operators

`PaperLib.Analysis.Spectral.WeylTitchmarsh.Semigroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Spectral/WeylTitchmarsh/Semigroup.lean) · 51 public theorems · 6 definitions · 841 lines

Reusable Hilbert-space semigroup generation, uniqueness, and exterior sectorial resolvent decay for upper-semibounded self-adjoint operators `A : H →ₗ.[ℂ] H` via `LinearPMap.realSpectralPVM`.

**Main declarations**

- `TauCeti.ProjValMeasure`: `expUpperSymbol`, `expUpperSymbol_zero`, `expUpperSymbol_apply_of_le`, `expUpperSymbol_add`, `star_expUpperSymbol`, `norm_expUpperSymbol_le`, `isSelfAdjoint_integral_expUpperSymbol`, `norm_integral_expUpperSymbol_le`.
- `LinearPMap`: `eq_of_resolvent_eq`, `realSpectralPVM_proj_Ioi_eq_zero`, `eventually_le_realSpectralPVM_ae`, `isSelfAdjoint_integral_realSpectralPVM_expUpperSymbol`, `norm_integral_realSpectralPVM_expUpperSymbol_le`, `spectrum_re_le_of_complexGenerator_eq`, `mem_resolventSet_and_norm_resolvent_le_of_le`, `exists_norm_resolvent_le_div_norm_outside_sector`, `complexScalarPMap`, `semiboundedSemigroup_complexScalarPMap_witness`, `natDiagDomain`, `natDiagPMap`, `isSelfAdjoint_natDiagPMap`, `not_exists_complexGenerator_eq_natDiagPMap`, `not_exists_generator_eq_natDiagPMap`.
- `IsSelfAdjoint`: `semiboundedSemigroup`, `isComplexLinear_semiboundedSemigroup`, `semiboundedSemigroup_realOperator_of_nonneg`, `hasGrowthBound_semiboundedSemigroup`, `complexGenerator_semiboundedSemigroup`, `eq_semiboundedSemigroup_of_complexGenerator_eq`, `realOperator_apply_of_complexGenerator_eq`, `exists_complexGenerator_eq_iff`.

**Literature-linked results**

- *theorem, close match* — Establishes the main estimates, identities, and structural theorems for strongly continuous semigroups and exterior sectorial resolvent estimates for semibounded operators. (51 declarations; Hess, Schrader & Uhlenbrock 1977; Borichev & Tomilov 2010; Weiss 1989)

**Sources**: [Schmüdgen 2012](https://doi.org/10.1007/978-94-007-4753-1), *Unbounded Self-adjoint Operators on Hilbert Space*; [Engel & Nagel 2000](https://doi.org/10.1007/b97696), *One-Parameter Semigroups for Linear Evolution Equations*; [Pazy 1983](https://doi.org/10.1007/978-1-4612-5561-1), *Semigroups of Linear Operators and Applications to Partial Differential Equations*; [Hess, Schrader & Uhlenbrock 1977](https://doi.org/10.1215/s0012-7094-77-04443-x), *Domination of semigroups and generalization of Kato's inequality*; [Borichev & Tomilov 2010](https://doi.org/10.1007/s00208-009-0439-0), *Optimal polynomial decay of functions and operator semigroups*; [Weiss 1989](https://doi.org/10.1137/0327028), *Admissibility of Unbounded Control Operators*


### The Weyl--von Neumann Theorem

`PaperLib.Analysis.Spectral.WeylVonNeumann` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Spectral/WeylVonNeumann.lean) · 22 public theorems · 5 definitions · 1,179 lines

This module develops bounded diagonal operators on complex Hilbert spaces and proves the Weyl--von Neumann theorem for both bounded self-adjoint operators and unitary operators on separable complex Hilbert spaces.

**Main declarations**

- `ContinuousLinearMap.IsDiagonalOperator`, `ContinuousLinearMap.isDiagonalOperator_def`, `ContinuousLinearMap.isDiagonalOperator_of_hilbertBasis`, `ContinuousLinearMap.isDiagonalOperator_iff_exists_hilbertBasis_nat`: diagonal operators on complex Hilbert spaces and their natural-number basis characterization on separable infinite-dimensional spaces.
- `ContinuousLinearMap.isDiagonalOperator_of_isCompactOperator_isStarNormal`, `ContinuousLinearMap.isDiagonalOperator_of_isSelfAdjoint_finiteDimensional`, `ContinuousLinearMap.isDiagonalOperator_zero`, `ContinuousLinearMap.isDiagonalOperator_one`, `ContinuousLinearMap.IsDiagonalOperator.smul`, `ContinuousLinearMap.IsDiagonalOperator.adjoint`, `ContinuousLinearMap.IsDiagonalOperator.isStarNormal`, `ContinuousLinearMap.IsDiagonalOperator.conj`, `ContinuousLinearMap.IsDiagonalOperator.piLpDirectSum`, `ContinuousLinearMap.IsDiagonalOperator.exp`, `ContinuousLinearMap.opNorm_le_of_hilbertBasis_apply_eq_smul`, `ContinuousLinearMap.IsDiagonalOperator.opNorm_le_of_forall_norm_le`: spectral examples, closure properties, exponential action, and eigenvalue operator-norm bounds for diagonal operators.
- `ContinuousLinearMap.exists_finiteDim_reducing_sub_finiteRank`: single-step finite-rank self-adjoint perturbation isolating a finite-dimensional reducing subspace containing a given vector.
- `IsSelfAdjoint.exists_isDiagonalOperator_add_isCompactOperator`: the Weyl--von Neumann theorem for bounded self-adjoint operators on separable complex Hilbert spaces.
- `ContinuousLinearMap.exists_isDiagonalOperator_add_isCompactOperator_of_unitary`: the Weyl--von Neumann theorem for unitary operators on separable complex Hilbert spaces.
- `ContinuousLinearMap.isDiagonalOperator_diagonalCLM`, `ContinuousLinearMap.exists_isDiagonalOperator_l2`, `ContinuousLinearMap.not_isDiagonalOperator_jordanShiftFinTwo`, `ContinuousLinearMap.exists_not_isDiagonalOperator`: positive and negative non-vacuity witnesses.

**Literature-linked results**

- *theorem, close match* — Algebraic closure properties and approximate unitary diagonalization lemmas underlying compact-perturbation diagonalization theorems. (22 declarations; Berg 1971; Halmos 1970; Voiculescu 1993)

**Sources**: [Conway 1999](https://doi.org/10.1090/gsm/021), *A Course in Operator Theory*; [Weidmann 1980](https://doi.org/10.1007/978-1-4612-6027-1), *Linear Operators in Hilbert Spaces*; [Berg 1971](https://doi.org/10.1090/s0002-9947-1971-0283610-0), *An extension of the Weyl-von Neumann theorem to normal operators*; [Halmos 1970](https://doi.org/10.1090/s0002-9904-1970-12502-2), *Ten problems in Hilbert space*; [Voiculescu 1993](https://doi.org/10.1007/bf01322551), *Around quasidiagonal operators*


