# Parabolic Cauchy Regularity

Area `PaperLib.Analysis.ParabolicCauchyRegularity` of DeepMind's PaperLib: 48 modules, 867 public theorems, 144 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CaloricInterior/Distributional` | 4 | Viscosity-to-Distributional Bridge for the Heat Equation |
| `CaloricInterior/SecondDiffFatou` | 8 | Symmetric Second Differences, Fatou's Lemma, and Time Integration by Parts |
| `CaloricInterior/Viscosity` | 26 | Viscosity Solutions of the Heat Equation |
| `CaloricInterior/Weyl` | 28 | Smooth Heat Kernel Extension and Cutoff Duhamel Representation |
| `CauchyIsomorphism` | 12 | Global Forward, Backward, and Exponentially Weighted Parabolic Cauchy Isomorphisms |
| `ClassicalGradientGronwall` | 1 | Classical Weighted Gradient Grönwall Estimate on Compact Parameter Sets |
| `ClassicalMomentEvolution` | 20 | Classical Moment Evolution and Weighted Grönwall Estimates |
| `CoupledContinuation` | 2 | Precompact Continuation and Complete Proof of Coupled Parabolic–ODE Well-Posedness |
| `CoupledLocalExistence` | 3 | Local regular existence for coupled parabolic–ODE Cauchy problems |
| `CoupledSymmetry` | 1 | Orthogonal Rotational Symmetry of Coupled Parabolic–ODE Solutions |
| `CoupledUniqueness` | 1 | Uniqueness of regular coupled parabolic–ODE solutions |
| `CoupledWellPosedness` | 21 | Coupled Parabolic–ODE Cauchy Well-Posedness and Interior Moment–Gradient Regularity |
| `CoupledWitnesses` | 60 | Explicit Coupled Parabolic–ODE Base-Case Witnesses and Sharpness Counterexamples |
| `DiffusionMollification` | 41 | Spatial Bump Mollification of Uniformly Elliptic Diffusion Matrices |
| `DivergenceSystem` | 44 | Divergence-Form Coupled Parabolic–ODE Systems, Compatibility, and Maximal Horizons |
| `GlobalSchauder` | 1 | Horizon-Independent Unabsorbed Variable-Coefficient Parabolic Schauder Estimate |
| `InteriorSmoothing/Barrier` | 3 | Parabolic Hölder Value Interpolation and Cylinder Barrier Bounds |
| `InteriorSmoothing/Smoothing` | 2 | Positive-Time Variable-Coefficient Interior Parabolic Schauder Smoothing |
| `JapaneseBracketHolder` | 17 | Japanese Bracket Smooth Calculus, Exponential Integrability, and Divergence Bridge |
| `LiYauWidder` | 13 | Widder's Nonnegative Gaussian Lower Bounds, Uniqueness, and Gauss–Weierstrass Representation |
| `LinearParabolicFlow` | 12 | Linear divergence-form parabolic flow on `X_d` |
| `LinearParabolicSolver` | 29 | Weighted Classical Forward and Backward Parabolic Cauchy Solvers |
| `MaximalContinuation` | 26 | Maximal Continuation, Glued Regular Solutions, and Moment–Gradient Propagation |
| `ParabolicBernstein` | 19 | Nonnegativity, Backward Bernstein Gradient Bound, and Volterra Kernel Estimates |
| `ParabolicCalculus` | 15 | Calculus, Gronwall, and Smooth `L¹₁` Duality Helpers |
| `ParabolicDuality` | 13 | Forward-Backward Duality and `L¹₁` A Priori Bounds for Regularized Parabolic Flows |
| `ParabolicEnergyBounds` | 4 | `L²` and `H¹` Energy and Difference Estimates for Parabolic Divergence Equations |
| `ParabolicHolderDiff` | 27 | Parabolic Hölder Space Casts and Spatial Differentiation |
| `ParabolicL1Stability` | 2 | Forward `L¹₁`-Gradient Bound and Two-Curve `L¹₁` Stability |
| `ParabolicSolutionDecay` | 26 | Decay and Growth Regularity for Classical Parabolic Solutions |
| `ParabolicSpaceDensity` | 15 | Integral conversions and smooth nonnegative density in `X_d` |
| `ParabolicSpaceLimit` | 3 | Completeness of `X_d`-continuous curves and weak parabolic limits |
| `SchauderEstimate` | 26 | Variable-Coefficient Parabolic Schauder Estimates on Time Slabs |
| `SlabCoeffRegularity` | 6 | Slab Coefficient Regularity and Zero-Dimensional Parabolic Regularity |
| `TemperedMomentDeriv` | 2 | Tempered Moment Evolution at Interior Times |
| `TemporalCutoff` | 28 | Quantitative Interval Absorption Iteration and Temporal Parabolic Cutoffs |
| `TychonoffUniqueness/Barrier` | 47 | Tychonoff Quadratic-Exponential Growth Classes, Gaussian Barriers, and Time-Shift Regularity |
| `TychonoffUniqueness/Nonuniqueness` | 51 | Viscous Heat-Kernel Uniqueness and Tychonoff Null-Solution Non-Uniqueness |
| `TychonoffUniqueness/TacklindUniqueness` | 24 | Täcklind Growth Classes and Whole-Space Heat-Equation Uniqueness |
| `TychonoffUniqueness/Uniqueness` | 30 | Tychonoff Maximum Principles, Whole-Space Comparison, Uniqueness, and Gaussian Blow-Up |
| `WeakEnergyDissipation` | 4 | Gelfand-Triple Weak $L^2$ Energy Dissipation and Contraction |
| `WeakParabolicUniqueness` | 8 | Uniqueness of weak divergence-form parabolic solutions on whole space |
| `WeightedClassicalSolver` | 27 | Exponentially Decaying Classical Parabolic Solver |
| `WeightedGradSmoothing` | 3 | Positive-Time Weighted Gradient Smoothing |
| `WeightedGradientGronwall` | 1 | Weighted $L^2$-Gradient Grönwall Propagation and Full Interior Regularity Assembly |
| `WeightedMomentPersistence` | 10 | Weighted Moment Persistence, Mass Conservation, and Tempered Continuity |
| `WeightedSobolev` | 97 | Weighted Moment Spaces, Whole-Space Sobolev $H^1(\mathbb{R}^d)$, and Parabolic Initial Spaces |
| `WeightedSobolevDensity` | 4 | Smooth Compactly Supported Density in Weighted $H^1_\gamma(\mathbb{R}^d)$ |

### Viscosity-to-Distributional Bridge for the Heat Equation

`PaperLib.Analysis.ParabolicCauchyRegularity.CaloricInterior.Distributional` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParabolicCauchyRegularity/CaloricInterior/Distributional.lean) · 4 public theorems · 0 definitions · 1,028 lines

Pure-proof under standard Lean axioms that every continuous viscosity subsolution of $\partial_t u

**Main declarations**

- `TauCeti.PDE.integral_heatAdjoint_mul_nonpos_of_smooth_tests`: distributional subsolution inequality assuming the viscosity subsolution test only for globally $C^\infty$ space-time test functions.
- `TauCeti.PDE.integral_heatAdjoint_mul_eq_zero_of_smooth_tests`: distributional heat equation identity assuming the viscosity subsolution test for $u$ and $-u$ against globally $C^\infty$ space-time test functions.
- `TauCeti.PDE.integral_heatAdjoint_mul_nonpos_of_isHeatViscositySubsolutionOn`: distributional subsolution inequality for nonnegative compactly supported $C^2$ test functions on `Ω ×ˢ I`.
- `TauCeti.PDE.integral_heatAdjoint_mul_eq_zero_of_isHeatViscositySolutionOn`: distributional heat equation identity for all nonnegative compactly supported $C^2$ test functions on `Ω ×ˢ I`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for viscosity-to-distributional bridge showing continuous viscosity subsolutions and solutions of the heat equation are distributional. (4 declarations; Crandall, Ishii & Lions 1992; Weyl 1940; Wang 1992; Wang 1992)

**Sources**: [Bardi & Capuzzo-Dolcetta 1997](https://doi.org/10.1007/978-0-8176-4755-1), *Optimal Control and Viscosity Solutions of Hamilton-Jacobi-Bellman Equations*; [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Crandall, Ishii & Lions 1992](https://doi.org/10.1090/s0273-0979-1992-00266-5), *User’s guide to viscosity solutions of second order partial differential equations*; [Weyl 1940](https://doi.org/10.1215/s0012-7094-40-00725-6), *The method of orthogonal projection in potential theory*; [Wang 1992](https://doi.org/10.1002/cpa.3160450103), *On the regularity theory of fully nonlinear parabolic equations: I*; [Wang 1992](https://doi.org/10.1002/cpa.3160450202), *On the regularity theory of fully nonlinear parabolic equations: II*


### Symmetric Second Differences, Fatou's Lemma, and Time Integration by Parts

`PaperLib.Analysis.ParabolicCauchyRegularity.CaloricInterior.SecondDiffFatou` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParabolicCauchyRegularity/CaloricInterior/SecondDiffFatou.lean) · 8 public theorems · 2 definitions · 730 lines

Auxiliary analytical lemmas supporting the viscosity-to-distributional bridge for the heat equation:

- `TauCeti.PDE.SpaceTime` and `TauCeti.PDE.spaceTimeCLE`: the $L^2$ inner product space $\mathbb{R}^n \times \mathbb{R}$ (`WithLp 2 (EuclideanSpace ℝ (Fin n) × ℝ)`) and its canonical continuous linear equivalence with the Cartesian product.
- `TauCeti.PDE.convex_secondDiff_nonneg`: nonnegativity of symmetric second differences of globally convex functions.
- `TauCeti.PDE.tendsto_secondDiff_of_isLittleO`: convergence of symmetric second difference quotients to $\langle A v, v \rangle$ at a second-order Alexandrov differentiability point.
- `TauCeti.PDE.integral_mul_alexandrov_le`: Fatou inequality $\int \psi(z)\,q(z)\,dz \le \int g(z)\,D^2\psi(z)(v, v)\,dz$ for convex $g$, nonnegative $\psi \in C_c^2$, and the a.e. limit $q$ of symmetric second difference quotients.
- `TauCeti.PDE.integral_mul_deriv_time_eq_neg`: time integration by parts against $C_c^2$ test functions for locally Lipschitz functions on space-time.

**Public declarations** (extracted from source; the module docstring lists none)

`SpaceTime`, `spaceTimeCLE`, `convex_secondDiff_nonneg`, `tendsto_secondDiff_of_isLittleO`, `integral_mul_alexandrov_le`, `integral_mul_deriv_time_eq_neg`

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for symmetric second differences, Fatou bounds, Alexandrov integral inequalities, and time integration by parts on Euclidean spacetime. (8 declarations; Crandall, Ishii & Lions 1992; Wang 1990; Wang 1992)

**Sources**: [Bardi & Capuzzo-Dolcetta 1997](https://doi.org/10.1007/978-0-8176-4755-1), *Optimal Control and Viscosity Solutions of Hamilton-Jacobi-Bellman Equations*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Crandall, Ishii & Lions 1992](https://doi.org/10.1090/s0273-0979-1992-00266-5), *User’s guide to viscosity solutions of second order partial differential equations*; [Wang 1990](https://doi.org/10.1090/s0273-0979-1990-15854-9), *On the regularity theory of fully nonlinear parabolic equations*; [Wang 1992](https://doi.org/10.1002/cpa.3160450103), *On the regularity theory of fully nonlinear parabolic equations: I*


### Viscosity Solutions of the Heat Equation

`PaperLib.Analysis.ParabolicCauchyRegularity.CaloricInterior.Viscosity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParabolicCauchyRegularity/CaloricInterior/Viscosity.lean) · 26 public theorems · 5 definitions · 455 lines

Definitions and foundational properties for space-time viscosity subsolutions, supersolutions, and solutions of the heat equation $\partial_t u - \Delta u = 0$ on subsets of $\mathbb{R}^n \times \mathbb{R}$.

**Main declarations**

- `TauCeti.PDE.TouchesSpaceTimeFromAbove` and `TauCeti.PDE.TouchesSpaceTimeFromBelow`: local space-time contact predicates on `Ω ×ˢ I`, with `_def`, `_iff`, and negation duality.
- `TauCeti.PDE.IsHeatViscositySubsolutionOn`, `TauCeti.PDE.IsHeatViscositySupersolutionOn`, and `TauCeti.PDE.IsHeatViscositySolutionOn`: viscosity subsolutions, supersolutions, and solutions of $\partial_t u - \Delta u = 0$ tested against functions differentiable in time at `t₀` and $C^2$ in space at `x₀` (along the contact slices).
- `TauCeti.PDE.IsHeatViscositySubsolutionOn.of_smooth` and `TauCeti.PDE.IsHeatViscositySolutionOn.of_classical`: smooth/classical bridges, monotonicity on open subdomains, negation duality, and congruence.
- Non-vacuity and sharpness witnesses on `EuclideanSpace ℝ (Fin 2)`: $u(x, t) = \|x\|^2 + 4 t$ is a heat viscosity solution while $u(x, t) = \|x\|^2$ is not.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for space-time touching tests and foundational viscosity subsolution, supersolution, and solution predicates for the heat equation. (26 declarations; Crandall, Ishii & Lions 1992; Wang 1990; Wang 1992; Wang 1992)

**Sources**: [Bardi & Capuzzo-Dolcetta 1997](https://doi.org/10.1007/978-0-8176-4755-1), *Optimal Control and Viscosity Solutions of Hamilton-Jacobi-Bellman Equations*; [Lieberman 1996](https://doi.org/10.1142/3302), *Second Order Parabolic Differential Equations*; [Crandall, Ishii & Lions 1992](https://doi.org/10.1090/s0273-0979-1992-00266-5), *User’s guide to viscosity solutions of second order partial differential equations*; [Wang 1990](https://doi.org/10.1090/s0273-0979-1990-15854-9), *On the regularity theory of fully nonlinear parabolic equations*; [Wang 1992](https://doi.org/10.1002/cpa.3160450103), *On the regularity theory of fully nonlinear parabolic equations: I*; [Wang 1992](https://doi.org/10.1002/cpa.3160450202), *On the regularity theory of fully nonlinear parabolic equations: II*


### Smooth Heat Kernel Extension and Cutoff Duhamel Representation

`PaperLib.Analysis.ParabolicCauchyRegularity.CaloricInterior.Weyl` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParabolicCauchyRegularity/CaloricInterior/Weyl.lean) · 28 public theorems · 6 definitions · 1,188 lines

Flags: 2 formalization caveats

This module constructs the smooth extension of the heat kernel across $\tau = 0$ away from $z = 0$ and proves the derivative-free cutoff Duhamel representation formula for smooth caloric functions on space-time cylinders.

**Main declarations**

- `TauCeti.PDE.rpowExpNegInv` and `TauCeti.PDE.contDiff_rpowExpNegInv`: smoothness of $u \mapsto \mathbf{1}_{u > 0} u^a e^{-1/u}$.
- `TauCeti.PDE.heatKernelExt` and `TauCeti.PDE.gradHeatKernelExt`: smooth extensions of the heat kernel and its spatial gradient across `τ = 0` away from `z = 0`, with `contDiffOn_heatKernelExt_of_fst_pos`, `contDiffOn_heatKernelExt_of_snd_ne_zero`, `contDiffOn_gradHeatKernelExt_of_fst_pos`, `contDiffOn_gradHeatKernelExt_of_snd_ne_zero`.
- `TauCeti.PDE.spatialRadialCutoff`, `TauCeti.PDE.temporalTransition`, and `TauCeti.PDE.caloricCutKernel`: smooth cutoffs and the derivative-free cutoff Duhamel kernel, with `contDiffOn_caloricCutKernel`.
- `TauCeti.PDE.caloric_eq_setIntegral_cutKernel_of_smooth`: derivative-free cutoff Duhamel representation for smooth caloric functions.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for smooth extension of the heat kernel across zero lag away from the origin and derivative-free cutoff Duhamel representations. (28 declarations; Weyl 1940; Cannon & Browder 1984; John 1971)

**Sources**: [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Taylor 2010](https://doi.org/10.1007/978-1-4419-7055-8), *Partial Differential Equations I*; [Weyl 1940](https://doi.org/10.1215/s0012-7094-40-00725-6), *The method of orthogonal projection in potential theory*; [Cannon & Browder 1984](https://doi.org/10.1017/cbo9781139086967), *The One-Dimensional Heat Equation*; [John 1971](https://doi.org/10.1007/978-1-4615-9966-1), *Partial Differential Equations*


### Global Forward, Backward, and Exponentially Weighted Parabolic Cauchy Isomorphisms

`PaperLib.Analysis.ParabolicCauchyRegularity.CauchyIsomorphism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParabolicCauchyRegularity/CauchyIsomorphism.lean) · 12 public theorems · 1 definitions · 704 lines

Building on the coercive variable-coefficient parabolic Schauder estimates of `PaperLib.Analysis.ParabolicCauchyRegularity.SchauderEstimate`, the forward and backward Cauchy isomorphisms of `PaperLib.Analysis.ParabolicEllipticSchauder.CauchyProblem`, and spatial weight conjugation (`TauCeti.ParabolicC2HolderSpace.exp_mul_euclideanParabolicOperatorL_eq`), this module establishes convex homotopy bounds, quantitative coefficient-and-data perturbation stability, and exponentially weighted unique classical solvability for variable-coefficient parabolic equations on closed space-time slabs `ℝⁿ × [t₀, t₁]`.

**Main declarations**

- `TauCeti.ParabolicC2HolderSpace.isUniformlyParabolic_convex_homotopy`, `TauCeti.ParabolicC2HolderSpace.convex_homotopy_parabolic_bounds`: preservation of uniform parabolicity, coefficient Hölder bounds, and operator-homotopy identity along `(1 - θ) (∂ₜ - Δ) + θ P`.
- `TauCeti.ParabolicC2HolderSpace.euclideanCauchyDataL`, `TauCeti.ParabolicC2HolderSpace.euclideanCauchyDataCLE` (re-exported from `PaperLib.Analysis.ParabolicEllipticSchauder.CauchyProblem`): bundled forward variable-coefficient Cauchy data operator `u ↦ (P u, u(·, t₀))` and its continuous linear equivalence onto `HolderSpace α (slab t₀ t₁) ℝ × CkHolderSpace 2 α (EuclideanSpace ℝ ι) ℝ`.
- `TauCeti.ParabolicC2HolderSpace.euclideanCoeffDist`, `TauCeti.ParabolicC2HolderSpace.norm_euclideanParabolicOperatorL_sub_apply_le`, `TauCeti.ParabolicC2HolderSpace.norm_sub_le_norm_euclideanCauchyDataCLE_symm_mul`, `TauCeti.ParabolicC2HolderSpace.exists_norm_sub_le_of_euclideanCauchyDataL_eq`: parabolic `α`-Hölder coefficient discrepancy `max_{i,j} ‖a i j - a' i j‖ + max_i ‖b i - b' i‖ + ‖c - c'‖` controlling operator differences and quantitative solution perturbations.
- `TauCeti.ParabolicC2HolderSpace.euclideanTerminalDataL`, `TauCeti.ParabolicC2HolderSpace.euclideanTerminalDataCLE` (re-exported from `PaperLib.Analysis.ParabolicEllipticSchauder.CauchyProblem`): bundled backward parabolic terminal-data operator `u ↦ (P_back u, u(·, t₁))` and its continuous linear equivalence obtained by isometric time reversal `t ↦ t₀ + t₁ - t`.
- `TauCeti.ParabolicC2HolderSpace.existsUnique_exp_mul_eq_of_euclideanParabolicOperatorL`, `TauCeti.ParabolicC2HolderSpace.existsUnique_one_add_exp_coord_mul_eq`, `TauCeti.ParabolicC2HolderSpace.exists_nontrivial_cauchy_isomorphism_and_weighted_witness`: unique classical solvability and weighted Schauder estimates for exponentially growing Cauchy problems conjugated by general `C²` spatial log-weights `ℓ` with bounded `α`-Hölder first and second partial derivatives, specialized to the unbounded asymmetric weight `x ↦ 1 + exp (x i₀)`, together with a multi-dimensional (`[Nontrivial ι]`) non-vacuity and perturbation witness.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for global forward, backward, and exponentially weighted parabolic Cauchy isomorphisms via continuity method and coefficient homotopy. (12 declarations; Amann 1993; Il'in, Kalashnikov & Oleinik 1962; Simon 1997; Friedman 1957)

**Sources**: [Krylov 1996](https://doi.org/10.1090/gsm/012), *Lectures on Elliptic and Parabolic Equations in Hölder Spaces*; [Lunardi 1995](https://doi.org/10.1007/978-3-0348-0557-5), *Analytic Semigroups and Optimal Regularity in Parabolic Problems*; [Amann 1993](https://doi.org/10.1007/978-3-663-11336-2_1), *Nonhomogeneous Linear and Quasilinear Elliptic and Parabolic Boundary Value Problems*; [Il'in, Kalashnikov & Oleinik 1962](https://doi.org/10.1070/rm1962v017n03abeh004115), *Linear Equations of the Second Order of Parabolic Type*; [Simon 1997](https://doi.org/10.1007/s005260050072), *Schauder estimates by scaling*; [Friedman 1957](https://doi.org/10.1215/s0012-7094-57-02450-x), *Classes of solutions of linear systems of partial differential equations of parabolic type*


### Classical Weighted Gradient Grönwall Estimate on Compact Parameter Sets

`PaperLib.Analysis.ParabolicCauchyRegularity.ClassicalGradientGronwall` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParabolicCauchyRegularity/ClassicalGradientGronwall.lean) · 1 public theorems · 0 definitions · 1,441 lines

Establishes the uniform-in-initial-data exponential Grönwall estimate for the Japanese-bracket weighted $L^2$-gradient energy $$\Phi(t) = \int_{\mathbb{R}^d} \langle v \rangle^\gamma \|\nabla_v w(t, v)\|^2 \, dv$$ of any exponentially decaying classical parabolic solution `ClassicalExpDecaySolution` whose ODE trajectory $y([0, t])$ remains inside a fixed compact subset $K \subseteq U$.

**Main declarations**

- `TauCeti.PDE.exists_classical_weighted_grad_gronwall_const`: uniform exponential Grönwall bound for the weighted $L^2$-gradient energy of classical exponentially decaying solutions on compact parameter subsets $K \subseteq U$.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for uniform-in-initial-data exponential Gronwall estimate for Japanese-bracket weighted L^2-gradient energy of decaying classical parabolic solutions. (1 declaration; Bellman 1948; Il'in, Kalashnikov & Oleinik 1962; Amann 1993; Roubíček 2012)

**Sources**: [Ladyzhenskaya, Solonnikov & Ural'tseva 1968](https://doi.org/10.1090/mmono/023), *Linear and Quasi-linear Equations of Parabolic Type*; [Lieberman 1996](https://doi.org/10.1142/3302), *Second Order Parabolic Differential Equations*; [Bellman 1948](https://doi.org/10.1090/s0002-9947-1948-0025667-5), *On the Existence and Boundedness of Solutions of Nonlinear Partial Differential Equations of Parabolic Type*; [Il'in, Kalashnikov & Oleinik 1962](https://doi.org/10.1070/rm1962v017n03abeh004115), *Linear Equations of the Second Order of Parabolic Type*; [Amann 1993](https://doi.org/10.1007/978-3-663-11336-2_1), *Nonhomogeneous Linear and Quasilinear Elliptic and Parabolic Boundary Value Problems*; [Roubíček 2012](https://doi.org/10.1007/978-3-0348-0513-1), *Nonlinear Partial Differential Equations with Applications*


### Classical Moment Evolution and Weighted Grönwall Estimates

`PaperLib.Analysis.ParabolicCauchyRegularity.ClassicalMomentEvolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParabolicCauchyRegularity/ClassicalMomentEvolution.lean) · 20 public theorems · 2 definitions · 1,495 lines

This module establishes scaled smooth radial cutoffs on $\mathbb{R}^d$, the global $C^1_c$ divergence theorem, smooth nonnegative splittings of $C_c^\infty$ functions, uniform slab diffusion bounds, global spatial integration-by-parts identities against exponentially bounded $C^2$ weights, the time-integrated moment identity, and weighted $L^1_\gamma$ Grönwall estimates for exponentially decaying classical solutions of divergence-form parabolic equations $\partial_t w = \mathrm{div}_x(A(t, x) \nabla_x w)$. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.Analysis.ParabolicCauchyRegularity.baseRadialBump`: unit smooth radial bump function on $\mathbb{R}^d$, equal to $1$ on $\overline{B}(0, 1)$ and supported in $\overline{B}(0, 2)$.
- `PaperLib.Analysis.ParabolicCauchyRegularity.radialCutoff`: scaled smooth radial cutoff $\zeta_R(x) = \zeta_1(R^{-1} x)$ on $\mathbb{R}^d$.

**Main results**

- `PaperLib.Analysis.ParabolicCauchyRegularity.exists_bound_gradient_radialCutoff`: uniform $O(R^{-1})$ gradient bound for `radialCutoff R` on $\mathbb{R}^d$.
- `PaperLib.Analysis.ParabolicCauchyRegularity.pointwiseDiv_smul_apply`, `PaperLib.Analysis.ParabolicCauchyRegularity.integral_pointwiseDiv_eq_zero_of_compactSupport`: product rule and global divergence theorem for $C^1_c(\mathbb{R}^d; \mathbb{R}^d)$.
- `PaperLib.Analysis.ParabolicCauchyRegularity.exists_smooth_pos_neg_approx`: nonnegative splitting $g = g_+ - g_-$ with $g_+ + g_- \le |g| + \varepsilon \psi$.
- `PaperLib.Analysis.ParabolicCauchyRegularity.exists_slab_A_bounds`: uniform bounds for a uniformly elliptic diffusion matrix along a continuous curve.
- `PaperLib.Analysis.ParabolicCauchyRegularity.integral_mul_pointwiseDiv_eq_neg_integral_inner`, `ClassicalExpDecaySolution.integral_mul_deriv_eq_neg_integral_inner`, `neg_integral_inner_eq_integral_pointwiseDiv_mul`: spatial IBP identities.
- `ClassicalExpDecaySolution.integral_sub_eq_neg_intervalIntegral_inner`: time-integrated moment identity on $[t_1, t_2] \subseteq [0, T_1]$.
- `ClassicalExpDecaySolution.integral_mul_le_exp_mul_init_of_nonneg`, `PaperLib.Analysis.ParabolicCauchyRegularity.exists_classical_weightedL1_gronwall`: weighted Grönwall inequalities for nonnegative and signed solutions.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for radial cutoffs, global spatial integration by parts, time-integrated moment identities, and weighted L^1 Gronwall bounds for classical parabolic solutions. (20 declarations; Bellman 1948; Il'in, Kalashnikov & Oleinik 1962; Ladyzhenskaya, Solonnikov & Ural'tseva 1968; Lieberman 1996)

**Sources**: [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Bellman 1948](https://doi.org/10.1090/s0002-9947-1948-0025667-5), *On the Existence and Boundedness of Solutions of Nonlinear Partial Differential Equations of Parabolic Type*; [Il'in, Kalashnikov & Oleinik 1962](https://doi.org/10.1070/rm1962v017n03abeh004115), *Linear Equations of the Second Order of Parabolic Type*; [Ladyzhenskaya, Solonnikov & Ural'tseva 1968](https://doi.org/10.1090/mmono/023), *Linear and Quasi-linear Equations of Parabolic Type*; [Lieberman 1996](https://doi.org/10.1142/3302), *Second Order Parabolic Differential Equations*


### Precompact Continuation and Complete Proof of Coupled Parabolic–ODE Well-Posedness

`PaperLib.Analysis.ParabolicCauchyRegularity.CoupledContinuation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParabolicCauchyRegularity/CoupledContinuation.lean) · 2 public theorems · 0 definitions · 611 lines

This module proves precompact finite-horizon continuation (`exists_regular_parabolicODE_continuation_of_precompact_proof`) by restarting from an interior point via the uniform local existence theorem (`exists_uniform_local_regular_parabolicODE_solution`), identifying the overlap by uniqueness (`regular_parabolicODE_solution_unique_proof`), and gluing the weak parabolic equation across the overlap using a smooth temporal partition of unity (`Real.smoothTransition`). It then assembles the complete four-part theorem under standard Lean axioms `coupled_parabolicODE_cauchy_wellPosedness_proof`.

**Main declarations**

- `TauCeti.PDE.exists_regular_parabolicODE_continuation_of_precompact_proof`: finite-horizon continuation of a regular coupled solution with a precompact trajectory in `U`.
- `TauCeti.PDE.coupled_parabolicODE_cauchy_wellPosedness_proof`: complete proof in Lean with standard axioms of local regular existence, uniqueness, $\mathrm{O}(d)$ symmetry preservation, and precompact continuation.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for precompact finite-horizon continuation and assembly of coupled nonlocal divergence-form parabolic-ODE Cauchy well-posedness. (2 declarations; Amann 1993; Lunardi 1995; Pazy 1983; Meyer & Needham 2015)

**Sources**: [Amann 1995](https://doi.org/10.1007/978-3-0348-9221-6), *Linear and Quasilinear Parabolic Problems*; [Cazenave & Haraux 1998](https://doi.org/10.1093/oso/9780198502777.001.0001), *An Introduction to Semilinear Evolution Equations*; [Amann 1993](https://doi.org/10.1007/978-3-663-11336-2_1), *Nonhomogeneous Linear and Quasilinear Elliptic and Parabolic Boundary Value Problems*; [Lunardi 1995](https://doi.org/10.1007/978-3-0348-0557-5), *Analytic Semigroups and Optimal Regularity in Parabolic Problems*; [Pazy 1983](https://doi.org/10.1007/978-1-4612-5561-1), *Semigroups of Linear Operators and Applications to Partial Differential Equations*; [Meyer & Needham 2015](https://doi.org/10.1017/cbo9781316151037), *The Cauchy Problem for Non-Lipschitz Semi-Linear Parabolic Partial Differential Equations*


### Local regular existence for coupled parabolic–ODE Cauchy problems

`PaperLib.Analysis.ParabolicCauchyRegularity.CoupledLocalExistence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParabolicCauchyRegularity/CoupledLocalExistence.lean) · 3 public theorems · 0 definitions · 474 lines

Constructs uniform-horizon local regular coupled solutions `IsRegularParabolicODESolutionOn U A B u₀ y₀ τ u y` for initial data `(u₀, y₀)` with `y₀ ∈ K` (a compact subset of the open set `U`) and `weightedSpaceLNorm 1 u₀ ≤ M₀`, via Banach fixed-point iteration on Lipschitz curves in `C([0, τ], ℝ^m)` coupled with the linear parabolic flow (`exists_linearParabolicFlow`) and its `L_y`- and `H¹`-independent stability estimate (`linearParabolicFlow_weightedSpaceLNorm_sub_le`).

**Main declarations**

- `TauCeti.PDE.exists_odeField_lipschitz_and_bound`: simultaneous uniform Lipschitz and norm bounds for a locally Lipschitz ODE field `B` on a compact parameter subset `K' ⊆ U` and a `weightedSpaceLNorm 1` ball.
- `TauCeti.PDE.exists_uniform_local_regular_parabolicODE_solution`: uniform-horizon local regular existence on `[0, τ)` for initial data in a compact subset `K ⊆ U` with bounded `weightedSpaceLNorm 1`.
- `TauCeti.PDE.exists_local_regular_parabolicODE_solution_proof`: local regular existence for any admissible initial datum `(u₀, y₀)`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for uniform-horizon local regular existence for coupled parabolic-ODE Cauchy problems via Banach fixed-point iteration. (3 declarations; Amann 1993; Cazenave & Haraux 1998; Lunardi 1995; Bellman 1948)

**Sources**: [Amann 1995](https://doi.org/10.1007/978-3-0348-9221-6), *Linear and Quasilinear Parabolic Problems*; [Pazy 1983](https://doi.org/10.1007/978-1-4612-5561-1), *Semigroups of Linear Operators and Applications to Partial Differential Equations*; [Amann 1993](https://doi.org/10.1007/978-3-663-11336-2_1), *Nonhomogeneous Linear and Quasilinear Elliptic and Parabolic Boundary Value Problems*; [Cazenave & Haraux 1998](https://doi.org/10.1093/oso/9780198502777.001.0001), *An Introduction to Semilinear Evolution Equations*; [Lunardi 1995](https://doi.org/10.1007/978-3-0348-0557-5), *Analytic Semigroups and Optimal Regularity in Parabolic Problems*; [Bellman 1948](https://doi.org/10.1090/s0002-9947-1948-0025667-5), *On the Existence and Boundedness of Solutions of Nonlinear Partial Differential Equations of Parabolic Type*


### Orthogonal Rotational Symmetry of Coupled Parabolic–ODE Solutions

`PaperLib.Analysis.ParabolicCauchyRegularity.CoupledSymmetry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParabolicCauchyRegularity/CoupledSymmetry.lean) · 1 public theorems · 0 definitions · 349 lines

This module proves preservation of $\mathrm{O}(d)$ rotational symmetry for coupled parabolic–ODE Cauchy problems: when the coupled system `(U, A, B)` is `O(d)`-equivariant and the initial profile `u₀` is `O(d)`-invariant, every regular solution `(u, y)` on `[0, T)` admits a pointwise `O(d)`-invariant almost-everywhere representative at every `t ∈ [0, T)`.

**Main declarations**

- `TauCeti.PDE.regular_parabolicODE_solution_rotational_symmetry_proof`: existence of a pointwise `O(d)`-invariant almost-everywhere representative of `u t` for every `t ∈ [0, T)`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for preservation of orthogonal rotational symmetry for equivariant coupled nonlocal parabolic-ODE Cauchy problems. (1 declaration; Amann 1993; Taylor 2010; Cholewa & Dlotko 2000)

**Sources**: [Amann 2019](https://doi.org/10.1007/978-3-030-11763-4), *Linear and Quasilinear Parabolic Problems*; [Volpert, Volpert, Volpert & Heyda 1994](https://doi.org/10.1090/mmono/140), *Traveling Wave Solutions of Parabolic Systems*; [Amann 1993](https://doi.org/10.1007/978-3-663-11336-2_1), *Nonhomogeneous Linear and Quasilinear Elliptic and Parabolic Boundary Value Problems*; [Taylor 2010](https://doi.org/10.1007/978-1-4419-7049-7), *Partial Differential Equations III*; [Cholewa & Dlotko 2000](https://doi.org/10.1017/cbo9780511526404), *Global Attractors in Abstract Parabolic Problems*


### Uniqueness of regular coupled parabolic–ODE solutions

`PaperLib.Analysis.ParabolicCauchyRegularity.CoupledUniqueness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParabolicCauchyRegularity/CoupledUniqueness.lean) · 1 public theorems · 0 definitions · 545 lines

This module proves uniqueness for coupled parabolic–ODE Cauchy problems: any two regular solutions `(u₁, y₁)` and `(u₂, y₂)` on `[0, T)` sharing the same admissible initial data `(u₀, y₀)` satisfy `y₁ = y₂` on `[0, T)` and `u₁ t =ᵐ[volume] u₂ t` for every `t ∈ (0, T)`.

**Main declarations**

- `TauCeti.PDE.regular_parabolicODE_solution_unique_proof`: uniqueness of regular coupled parabolic–ODE solutions on a common horizon `[0, T)`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for uniqueness of regular solutions for coupled nonlocal divergence-form parabolic-ODE Cauchy problems. (1 declaration; Amann 1993; Bellman 1948; Lions & Magenes 1973; Temam 1997)

**Sources**: [Amann 1995](https://doi.org/10.1007/978-3-0348-9221-6), *Linear and Quasilinear Parabolic Problems*; [Showalter 2013](https://doi.org/10.1090/surv/049), *Monotone Operators in Banach Space and Nonlinear Partial Differential Equations*; [Amann 1993](https://doi.org/10.1007/978-3-663-11336-2_1), *Nonhomogeneous Linear and Quasilinear Elliptic and Parabolic Boundary Value Problems*; [Bellman 1948](https://doi.org/10.1090/s0002-9947-1948-0025667-5), *On the Existence and Boundedness of Solutions of Nonlinear Partial Differential Equations of Parabolic Type*; [Lions & Magenes 1973](https://doi.org/10.1007/978-3-642-65393-3), *Non-Homogeneous Boundary Value Problems and Applications*; [Temam 1997](https://doi.org/10.1007/978-1-4612-0645-3), *Infinite-Dimensional Dynamical Systems in Mechanics and Physics*


### Coupled Parabolic–ODE Cauchy Well-Posedness and Interior Moment–Gradient Regularity

`PaperLib.Analysis.ParabolicCauchyRegularity.CoupledWellPosedness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParabolicCauchyRegularity/CoupledWellPosedness.lean) · 21 public theorems · 0 definitions · 418 lines

Proved (under standard Lean axioms) well-posedness theorem, proved interior conservation/moment/weighted-gradient regularity theorem, and direct corollaries under standard Lean axioms for coupled nonlocal divergence-form parabolic–ODE Cauchy problems $\partial_t u = \mathrm{div}_v(A(y(t), v) \nabla_v u)$, $\dot{y} = B(u, y)$ on $\mathbb{R}^d \times U$ ($U \subseteq \mathbb{R}^m$): local regular existence, uniqueness on common and overlapping horizons, $\mathrm{O}(d)$ rotational-symmetry preservation, finite-horizon continuation from precompact trajectories, $L^1$ mass conservation, $L^2$ energy dissipation, weighted moment propagation and tempered-weight differentiation, and weighted $L^2$-gradient Grönwall bounds on compact parameter subsets.

**Main declarations**

- `TauCeti.PDE.coupled_parabolicODE_cauchy_wellPosedness`: theorem under standard Lean axioms establishing local regular existence, uniqueness, $\mathrm{O}(d)$ symmetry preservation, and precompact continuation.
- `TauCeti.PDE.parabolic_interior_moment_and_gradient_regularity`: theorem in Lean with standard axioms establishing $L^1$ mass conservation, $L^2$ energy dissipation, weighted $\mathcal{L}_\gamma$ moment propagation and tempered-weight differentiation, and weighted $L^2$-gradient Grönwall bounds.
- `TauCeti.PDE.exists_local_regular_parabolicODE_solution`, `TauCeti.PDE.regular_parabolicODE_solution_unique`, `TauCeti.PDE.regular_parabolicODE_solution_unique_on_min`, `TauCeti.PDE.regular_parabolicODE_solution_rotational_symmetry`, `TauCeti.PDE.exists_regular_parabolicODE_continuation_of_precompact`: direct (Lean with standard axioms) eliminators of `coupled_parabolicODE_cauchy_wellPosedness`.
- `TauCeti.PDE.regular_parabolicODE_mass_conservation`, `TauCeti.PDE.regular_parabolicODE_l2_eLpNorm_le`, `TauCeti.PDE.regular_parabolicODE_l2_norm_le`, `TauCeti.PDE.regular_parabolicODE_memWeightedSpaceL`, `TauCeti.PDE.regular_parabolicODE_tendsto_weightedSpaceLENorm_zero`, `TauCeti.PDE.regular_parabolicODE_tendsto_weightedSpaceLNorm_zero`, `TauCeti.PDE.regular_parabolicODE_moment_continuousOn`, `TauCeti.PDE.regular_parabolicODE_moment_hasDerivAt_weak`, `TauCeti.PDE.regular_parabolicODE_moment_hasDerivAt_div`, `TauCeti.PDE.regular_parabolicODE_moment_integrable`, `TauCeti.PDE.regular_parabolicODE_memLp_weighted_gradient`, `TauCeti.PDE.regular_parabolicODE_weighted_gradient_gronwall`, `TauCeti.PDE.regular_parabolicODE_weighted_gradient_gronwall_of_norm_rpow`, `TauCeti.PDE.regular_parabolicODE_h1_gradient_gronwall`: direct corollaries in Lean with standard axioms and equivalences derived from `parabolic_interior_moment_and_gradient_regularity`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for main coupled parabolic-ODE Cauchy well-posedness theorem, interior moment-gradient regularity, and structural corollaries. (21 declarations; Amann 1993; Lunardi 1995; Roubíček 2012; Cazenave & Haraux 1998)

**Sources**: [Amann 1995](https://doi.org/10.1007/978-3-0348-9221-6), *Linear and Quasilinear Parabolic Problems*; [Amann 2019](https://doi.org/10.1007/978-3-030-11763-4), *Linear and Quasilinear Parabolic Problems*; [Amann 1993](https://doi.org/10.1007/978-3-663-11336-2_1), *Nonhomogeneous Linear and Quasilinear Elliptic and Parabolic Boundary Value Problems*; [Lunardi 1995](https://doi.org/10.1007/978-3-0348-0557-5), *Analytic Semigroups and Optimal Regularity in Parabolic Problems*; [Roubíček 2012](https://doi.org/10.1007/978-3-0348-0513-1), *Nonlinear Partial Differential Equations with Applications*; [Cazenave & Haraux 1998](https://doi.org/10.1093/oso/9780198502777.001.0001), *An Introduction to Semilinear Evolution Equations*


### Explicit Coupled Parabolic–ODE Base-Case Witnesses and Sharpness Counterexamples

`PaperLib.Analysis.ParabolicCauchyRegularity.CoupledWitnesses` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParabolicCauchyRegularity/CoupledWitnesses.lean) · 60 public theorems · 12 definitions · 1,064 lines

Explicit base-case trajectories and hypothesis-sharpness counterexamples for coupled nonlocal divergence-form parabolic–ODE Cauchy problems on $\mathbb{R}^d \times U$.

**Main declarations**

- **Base cases**: `PDE.heatGaussianProfile`, `PDE.heatMassDecayODE`, `PDE.isRegularParabolicODESolutionOn_heatMassDecay`, `PDE.hasPrecompactParabolicODETrajectoryOn_heatMassDecay`, `PDE.maximalExistenceHorizon_heatMassDecay_eq_top`, `PDE.integral_heatGaussianProfile`, `PDE.eLpNorm_two_heatGaussianProfile`, `PDE.eLpNorm_two_gradient_heatGaussianProfile`, `PDE.linearDecayODE`, `PDE.isRegularParabolicODESolutionOn_zero_linearDecay`, `PDE.hasPrecompactParabolicODETrajectoryOn_zero_linearDecay`, `PDE.maximalExistenceHorizon_zero_linearDecay_eq_top`.
- **Sharpness counterexamples**: `PDE.isTemperedMomentWeightOn_const_one`, `PDE.not_isTemperedMomentWeightOn_exp_sq_norm`, `PDE.not_isClassicalParabolicDivSolutionOn_linear_gaussian`, `PDE.not_isAdmissibleParabolicODESystem_empty`, `PDE.not_isUniformlyEllipticDiffusion_neg_identity`, `PDE.not_isAdmissibleParabolicODEInitialData_zero_heatMassDecay`, `PDE.not_isAdmissibleParabolicODEInitialData_const_one`, `PDE.not_isWeakParabolicDivSolutionOn_const_one`, `PDE.not_isRegularParabolicODESolutionOn_const_one`, `PDE.not_hasPrecompactParabolicODETrajectoryOn_boundaryCollapse`, `PDE.not_exists_regular_continuation_boundaryCollapse`, `PDE.not_isLocallyLipschitzODEField_peano`, `PDE.isRegularParabolicODESolutionOn_peano_zero`, `PDE.isRegularParabolicODESolutionOn_peano_sq`, `PDE.isWeakParabolicDivSolutionOn_backwardHeatGaussian`, `PDE.eLpNorm_two_backwardHeatGaussian_gt`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for explicit base-case Gaussian trajectories and sharpness counterexamples for coupled nonlocal parabolic-ODE Cauchy problems. (60 declarations; Volpert, Volpert, Volpert & Heyda 1994; Temam 1997; Meyer & Needham 2015; Bellman 1948)

**Sources**: [Cazenave & Haraux 1998](https://doi.org/10.1093/oso/9780198502777.001.0001), *An Introduction to Semilinear Evolution Equations*; [Cholewa & Dlotko 2000](https://doi.org/10.1017/cbo9780511526404), *Global Attractors in Abstract Parabolic Problems*; [Volpert, Volpert, Volpert & Heyda 1994](https://doi.org/10.1090/mmono/140), *Traveling Wave Solutions of Parabolic Systems*; [Temam 1997](https://doi.org/10.1007/978-1-4612-0645-3), *Infinite-Dimensional Dynamical Systems in Mechanics and Physics*; [Meyer & Needham 2015](https://doi.org/10.1017/cbo9781316151037), *The Cauchy Problem for Non-Lipschitz Semi-Linear Parabolic Partial Differential Equations*; [Bellman 1948](https://doi.org/10.1090/s0002-9947-1948-0025667-5), *On the Existence and Boundedness of Solutions of Nonlinear Partial Differential Equations of Parabolic Type*


### Spatial Bump Mollification of Uniformly Elliptic Diffusion Matrices

`PaperLib.Analysis.ParabolicCauchyRegularity.DiffusionMollification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParabolicCauchyRegularity/DiffusionMollification.lean) · 41 public theorems · 5 definitions · 1,116 lines

Spatial bump mollification `ρ_normed * M` for matrix fields `M : EuclideanSpace ℝ (Fin d) → Matrix (Fin d) (Fin d) ℝ` and arbitrary smooth bumps `ρ : ContDiffBump (0 : EuclideanSpace ℝ (Fin d))`: differentiation under the convolution integral, preservation of symmetry, uniform ellipticity, and `ρ`-independent first- and second-order spatial derivative bounds, quantitative `O(ρ.rOut)` approximation in `C⁰` and `C¹`, and parameter-dependent corollaries yielding `HolderSpace α` divergence-form parabolic coefficients `(a, b, ∂_k a, ∂_k b)` along Lipschitz parameter curves for any `α ≤ 1`. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.PDE.mollifierBump`: canonical smooth bump centered at `0` with inner radius `ε / 2` and outer radius `ε`.
- `PaperLib.PDE.mollifyDiffusionEntry`, `PaperLib.PDE.mollifyDiffusion`: spatial bump mollification of a matrix field `M : EuclideanSpace ℝ (Fin d) → Matrix (Fin d) (Fin d) ℝ` against an arbitrary smooth bump `ρ`.
- `PaperLib.PDE.DiffusionBoundsOn`: uniform ellipticity, symmetry, smoothness, and derivative bounds on a compact convex parameter subset `K ⊆ U`.
- `PaperLib.PDE.MollifiedParabolicCoeffs`: bundled `HolderSpace α` divergence-form parabolic coefficients `(a, b)` and their first spatial coordinate derivatives `(da, db)` along a curve.

**Main results**

- `PaperLib.PDE.hasFDerivAt_bump_convolution_on_right`, `PaperLib.PDE.fderiv_bump_convolution_apply_eq_conv`, `PaperLib.PDE.fderiv_fderiv_bump_convolution_apply_eq_conv`: differentiation of normalized bump convolutions on the right through second order.
- `PaperLib.PDE.mollifyDiffusion_isSymm`, `PaperLib.PDE.mollifyDiffusion_elliptic`, `PaperLib.PDE.mollifyDiffusionEntry_contDiff`, `PaperLib.PDE.mollifyDiffusionEntry_abs_le`, `PaperLib.PDE.mollifyDiffusionEntry_abs_fderiv_le`, `PaperLib.PDE.mollifyDiffusionEntry_abs_fderiv_fderiv_le`, `PaperLib.PDE.mollifyDiffusionEntry_approx_le`, `PaperLib.PDE.mollifyDiffusionEntry_fderiv_approx_le`, `PaperLib.PDE.mollifyDiffusionEntry_sub_le`: preservation of symmetry, ellipticity, smoothness, uniform derivative bounds, `O(ρ.rOut)` approximation, and stability for spatial matrix fields.
- `PaperLib.PDE.exists_diffusionBoundsOn`, `PaperLib.PDE.DiffusionBoundsOn.mollifyDiffusion_elliptic`, `PaperLib.PDE.DiffusionBoundsOn.mollifyDiffusionEntry_param_sub_le`, `PaperLib.PDE.exists_mollifiedParabolicCoeffs`: compact-subset parameter-family corollaries and existence of bundled `HolderSpace α` coefficients along Lipschitz parameter curves.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for spatial bump mollification of uniformly elliptic diffusion matrices and HolderSpace regularity along Lipschitz parameter curves. (41 declarations; Krylov 1996; Hörmander 2003; Evans 2010)

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Krylov 1996](https://doi.org/10.1090/gsm/012), *Lectures on Elliptic and Parabolic Equations in Hölder Spaces*; [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*


### Divergence-Form Coupled Parabolic–ODE Systems, Compatibility, and Maximal Horizons

`PaperLib.Analysis.ParabolicCauchyRegularity.DivergenceSystem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParabolicCauchyRegularity/DivergenceSystem.lean) · 44 public theorems · 16 definitions · 995 lines

Flags: 3 formalization caveats

Foundational predicates and theorems under standard Lean axioms for coupled nonlocal divergence-form parabolic–ODE Cauchy problems $\partial_t u = \mathrm{div}_v(A(y(t), v) \nabla_v u)$, $\dot{y} = B(u, y)$ on $\mathbb{R}^d \times U$ ($U \subseteq \mathbb{R}^m$): Euclidean coordinate-sum divergence (reusing `TauCeti.PDE.pointwiseDiv`), admissible and $\mathrm{O}(d)$-equivariant systems, spacetime test functions, weak and classical interior $C^{1,2}$ solutions with compatibility, regular coupled trajectories, precompactness and tempered moment weights, and the maximal existence horizon and glued trajectory.

**Main declarations**

- `TauCeti.PDE.pointwiseDiv_eq_sum`, `TauCeti.PDE.pointwiseDiv_congr_of_eventuallyEq`: Euclidean coordinate-sum and local-congruence lemmas for `TauCeti.PDE.pointwiseDiv`.
- `TauCeti.PDE.IsUniformlyEllipticDiffusion`, `TauCeti.PDE.IsLocallyLipschitzODEField`, `TauCeti.PDE.IsAdmissibleParabolicODESystem`, `TauCeti.PDE.IsRotationallySymmetricParabolicODE`, `TauCeti.PDE.IsAdmissibleParabolicODEInitialData`, `TauCeti.PDE.IsUniformlyEllipticDiffusion.norm_toEuclideanLin_le`, `TauCeti.PDE.IsUniformlyEllipticDiffusion.norm_toEuclideanLin_le_japaneseBracket`: system admissibility, operator bounds, rotational symmetry, and initial data.
- `TauCeti.PDE.IsSpacetimeTestFunctionOn`, `TauCeti.PDE.exists_nonzero_isSpacetimeTestFunctionOn`, `TauCeti.PDE.not_isSpacetimeTestFunctionOn_const_one`: spacetime test functions and witnesses.
- `TauCeti.PDE.IsWeakParabolicDivSolutionOn`, `TauCeti.PDE.IsClassicalParabolicDivSolutionOn`, `TauCeti.PDE.IsClassicalParabolicDivSolutionOn.isWeakParabolicDivSolutionOn`: weak and classical solutions, restriction, congruence, and classical-to-weak compatibility.
- `TauCeti.PDE.IsRegularParabolicODESolutionOn`, `TauCeti.PDE.HasPrecompactParabolicODETrajectoryOn`, `TauCeti.PDE.IsTemperedMomentWeightOn`: regular trajectories, ODE continuity, restriction, congruence, precompactness, tempered weights.
- `TauCeti.PDE.regularExistenceHorizons`, `TauCeti.PDE.maximalExistenceHorizon`, `TauCeti.PDE.HasCoveringRegularSolutionAt`, `TauCeti.PDE.maximalParabolicSolution`, `TauCeti.PDE.maximalODESolution`: proved under standard Lean axioms, maximal horizon and glued maximal trajectory.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for foundational predicates, compatibility conditions, maximal existence horizons, and glued solutions for coupled divergence-form parabolic-ODE systems. (44 declarations; Amann 1993; Lions & Magenes 1973; Showalter 2013; Ladyzhenskaya, Solonnikov & Ural'tseva 1968)

**Sources**: [Amann 1995](https://doi.org/10.1007/978-3-0348-9221-6), *Linear and Quasilinear Parabolic Problems*; [Roubíček 2012](https://doi.org/10.1007/978-3-0348-0513-1), *Nonlinear Partial Differential Equations with Applications*; [Amann 1993](https://doi.org/10.1007/978-3-663-11336-2_1), *Nonhomogeneous Linear and Quasilinear Elliptic and Parabolic Boundary Value Problems*; [Lions & Magenes 1973](https://doi.org/10.1007/978-3-642-65393-3), *Non-Homogeneous Boundary Value Problems and Applications*; [Showalter 2013](https://doi.org/10.1090/surv/049), *Monotone Operators in Banach Space and Nonlinear Partial Differential Equations*; [Ladyzhenskaya, Solonnikov & Ural'tseva 1968](https://doi.org/10.1090/mmono/023), *Linear and Quasi-linear Equations of Parabolic Type*


### Horizon-Independent Unabsorbed Variable-Coefficient Parabolic Schauder Estimate

`PaperLib.Analysis.ParabolicCauchyRegularity.GlobalSchauder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParabolicCauchyRegularity/GlobalSchauder.lean) · 1 public theorems · 0 definitions · 610 lines

In `PaperLib.Analysis.ParabolicCauchyRegularity.SchauderEstimate`, freezing principal coefficients and absorbing lower-order terms on bounded horizons `t₁ - t₀ ≤ T_max` yields a constant `C` depending on `T_max` because the constant-coefficient Duhamel potential bound grows linearly with slab duration. On arbitrary closed space-time slabs `ℝⁿ × [t₀, t₁]` (`ℝⁿ = EuclideanSpace ℝ ι`), localizing around each center `(x₀, s₀)` by a parabolic cutoff of radius `ρ = 1 / 3` and restricting to the length-`2` sub-slab `[max t₀ (s₀ - 1), min t₁ (s₀ + 1)]` invokes the bounded-horizon Schauder estimate at fixed `T_max = 2`; ball patching across `ℝⁿ × [t₀, t₁]` then absorbs the localization commutator and eliminates `T_max` completely.

**Main declarations**

- `exists_norm_le_euclideanParabolicOperatorL_add_norm_valueL_global` (in namespace `PaperLib.Analysis.ParabolicCauchyRegularity`) — horizon-independent unabsorbed variable-coefficient parabolic Schauder inequality on arbitrary nondegenerate closed slabs `[t₀, t₁]`.

**Literature-linked results**

- *theorem, close match* — Horizon-independent unabsorbed variable-coefficient parabolic Schauder estimates on closed spacetime slabs. (1 declaration; Simon 1997; Il'in, Kalashnikov & Oleinik 1962; Wang 1992; Wang 1992)

**Sources**: [Krylov 1996](https://doi.org/10.1090/gsm/012), *Lectures on Elliptic and Parabolic Equations in Hölder Spaces*; [Lieberman 1996](https://doi.org/10.1142/3302), *Second Order Parabolic Differential Equations*; [Simon 1997](https://doi.org/10.1007/s005260050072), *Schauder estimates by scaling*; [Il'in, Kalashnikov & Oleinik 1962](https://doi.org/10.1070/rm1962v017n03abeh004115), *Linear Equations of the Second Order of Parabolic Type*; [Wang 1992](https://doi.org/10.1002/cpa.3160450103), *On the regularity theory of fully nonlinear parabolic equations: I*; [Wang 1992](https://doi.org/10.1002/cpa.3160450202), *On the regularity theory of fully nonlinear parabolic equations: II*


### Parabolic Hölder Value Interpolation and Cylinder Barrier Bounds

`PaperLib.Analysis.ParabolicCauchyRegularity.InteriorSmoothing.Barrier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParabolicCauchyRegularity/InteriorSmoothing/Barrier.lean) · 3 public theorems · 0 definitions · 660 lines

This module provides the two quantitative local estimates powering positive-time interior parabolic Schauder smoothing on closed space-time slabs `ℝⁿ × [t₀, t₁]`:

1. parabolic `α`-Hölder value interpolation (`nnHolderNorm_valueHolderL_le_interpolate`), interpolating the uniform oscillation bound `2 * ‖valueL u‖` against the short-distance parabolic Lipschitz bound `2 * ‖u‖ * dist p q` on arbitrary real normed spaces;
2. the parabolic cylinder barrier bound (`rpow_neg_mul_norm_euclideanParabolicOperatorL_le`), comparing `±exp (-K * (t - t_*)) * u` against a quadratic barrier on `closedBall x₀ √σ × [t_*, t_* + σ]` via `TauCeti.Analysis.PDE.MaximumPrinciple.Parabolic.NonDivergence`.

**Main declarations**

- `TauCeti.ParabolicC2HolderSpace.nnHolderNorm_valueHolderL_le_interpolate`: parabolic `α`-Hölder interpolation bound `[u]_{α, par} ≤ 2 * ‖valueL u‖ ^ (1 - α) * ‖u‖ ^ α` on arbitrary real normed spaces (`α ≤ 1`).
- `TauCeti.ParabolicC2HolderSpace.IsUniformlyParabolic.card_mul_Lam_nonneg`: nonnegativity of `(Fintype.card ι : ℝ) * Lam` for uniformly parabolic Euclidean coefficients on nonempty slabs.
- `TauCeti.ParabolicC2HolderSpace.rpow_neg_mul_norm_euclideanParabolicOperatorL_le`: parabolic cylinder barrier bound controlling `σ ^ (-α / 2) * ‖(P u).toBoundedContinuousFunction‖` by `3 * [P u]_{α, par} + exp K * (C_a + 2 * C_b) * σ ^ (-(1 + α / 2)) * ‖valueL u‖`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for parabolic Holder value interpolation and cylinder barrier bounds supporting interior parabolic Schauder smoothing. (3 declarations; Simon 1997; Gilbarg & Trudinger 2001; Wang 1992)

**Sources**: [Krylov 1996](https://doi.org/10.1090/gsm/012), *Lectures on Elliptic and Parabolic Equations in Hölder Spaces*; [Giaquinta & Martinazzi 2012](https://doi.org/10.1007/978-88-7642-443-4), *An Introduction to the Regularity Theory for Elliptic Systems, Harmonic Maps and Minimal Graphs*; [Simon 1997](https://doi.org/10.1007/s005260050072), *Schauder estimates by scaling*; [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Wang 1992](https://doi.org/10.1002/cpa.3160450202), *On the regularity theory of fully nonlinear parabolic equations: II*


### Positive-Time Variable-Coefficient Interior Parabolic Schauder Smoothing

`PaperLib.Analysis.ParabolicCauchyRegularity.InteriorSmoothing.Smoothing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParabolicCauchyRegularity/InteriorSmoothing/Smoothing.lean) · 2 public theorems · 2 definitions · 693 lines

This module combines temporal cubic Hermite cutoffs (`temporalHermiteCutoff`), the parabolic cylinder barrier bound (`rpow_neg_mul_norm_euclideanParabolicOperatorL_le`), parabolic `α`-Hölder value interpolation (`nnHolderNorm_valueHolderL_le_interpolate`), horizon-independent unabsorbed Schauder bounds (`GlobalSchauder`), Young's inequality, and geometric-subinterval absorption iteration (`exists_apply_add_le_mul_add_mul_rpow_neg`) to prove positive-time interior parabolic Schauder smoothing on `[t₀ + τ, t₁]` (`0 < τ ≤ 1`) with singular weight `τ ^ (-((2 + α) / (1 - α)))` and zero dependence on the initial `C_b^{2,α}` trace norm at `t = t₀`.

**Main declarations**

- All declarations live in `TauCeti.ParabolicC2HolderSpace`:
- `exists_norm_restrictL_le_euclideanParabolicOperatorL_add_rpow_mul_norm_valueL`: positive-time variable-coefficient interior Schauder smoothing on `[t₀ + τ, t₁]` (`0 < τ ≤ 1`) with singular weight `τ ^ (-((2 + α) / (1 - α)))` and zero dependence on `‖u.spatialTrace t₀‖`.
- `exists_nontrivial_interior_smoothing_witness`: domain-authentic non-vacuity witness on `EuclideanSpace ℝ ι` (`[Nontrivial ι]`).

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for positive-time variable-coefficient interior parabolic Schauder smoothing on closed spacetime slabs. (2 declarations; Simon 1997; Giaquinta & Martinazzi 2012; Wang 1992; Il'in, Kalashnikov & Oleinik 1962)

**Sources**: [Krylov 1996](https://doi.org/10.1090/gsm/012), *Lectures on Elliptic and Parabolic Equations in Hölder Spaces*; [Lunardi 1995](https://doi.org/10.1007/978-3-0348-0557-5), *Analytic Semigroups and Optimal Regularity in Parabolic Problems*; [Simon 1997](https://doi.org/10.1007/s005260050072), *Schauder estimates by scaling*; [Giaquinta & Martinazzi 2012](https://doi.org/10.1007/978-88-7642-443-4), *An Introduction to the Regularity Theory for Elliptic Systems, Harmonic Maps and Minimal Graphs*; [Wang 1992](https://doi.org/10.1002/cpa.3160450202), *On the regularity theory of fully nonlinear parabolic equations: II*; [Il'in, Kalashnikov & Oleinik 1962](https://doi.org/10.1070/rm1962v017n03abeh004115), *Linear Equations of the Second Order of Parabolic Type*


### Japanese Bracket Smooth Calculus, Exponential Integrability, and Divergence Bridge

`PaperLib.Analysis.ParabolicCauchyRegularity.JapaneseBracketHolder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParabolicCauchyRegularity/JapaneseBracketHolder.lean) · 17 public theorems · 1 definitions · 864 lines

Smooth calculus and center-independent $C^{1/2}$ derivative bounds for the shifted Japanese bracket log-weight $\ell(x) = -c \langle x - x_0 \rangle$, exponential-polynomial integrability, the $C_c^\infty(\mathbb{R}^d) \hookrightarrow C^{2, 1/2}(\mathbb{R}^d)$ embedding, the divergence-form to non-divergence-form algebraic bridge, and dominated $L^1$/$L^2$ convergence helpers.

**Main declarations**

- `TauCeti.PDE.japaneseBracket_add_le`, `TauCeti.PDE.japaneseBracket_le_mul_sub`, `TauCeti.PDE.japaneseBracket_rpow_le_mul_sub`: Peetre's inequality and its shifted and nonnegative-power forms for the Japanese bracket $\langle x \rangle$.
- `TauCeti.PDE.contDiff_japaneseBracket`, `TauCeti.PDE.hasFDerivAt_japaneseBracket`, `TauCeti.PDE.fderiv_japaneseBracket_apply`, `TauCeti.PDE.fderiv_fderiv_japaneseBracket_apply`, `TauCeti.PDE.norm_fderiv_japaneseBracket_le`, `TauCeti.PDE.norm_fderiv_fderiv_japaneseBracket_le`: smoothness, explicit first and second Fréchet derivatives, and global operator-norm bounds on $\mathbb{R}^d$.
- `TauCeti.PDE.exists_holderSpace_derivs_neg_mul_japaneseBracket_sub`: center-independent $C^{1/2}(\mathbb{R}^d)$ first and second partial derivative representatives for $\ell(x) = -c \langle x - x_0 \rangle$.
- `TauCeti.PDE.integrable_japaneseBracket_rpow_mul_exp_neg`, `TauCeti.PDE.memLp_two_exp_neg_japaneseBracket`: $L^1$ integrability of $\langle x \rangle^\gamma e^{-c \langle x - x_0 \rangle}$ and $L^2$ membership of $e^{-c \langle x - x_0 \rangle}$ for $c > 0$.
- `TauCeti.PDE.ckHolderSpaceTwoHalfOfCompactSupport`, `TauCeti.PDE.ckHolderSpaceTwoHalfOfCompactSupport_apply`: embedding of $C_c^\infty(\mathbb{R}^d)$ into `TauCeti.CkHolderSpace 2 (1 / 2)`.
- `TauCeti.PDE.gradient_apply_eq_fderiv_single`, `TauCeti.PDE.pointwiseDiv_toEuclideanLin_gradient_eq`: coordinate gradient identity and divergence-form to non-divergence-form expansion of $\mathrm{div}_x(M(x)\nabla w(x))$.
- `TauCeti.PDE.tendsto_eLpNorm_one_zero_of_dominated`, `TauCeti.PDE.tendsto_eLpNorm_two_zero_of_dominated`: dominated convergence to $0$ in $L^1$ and $L^2$ `eLpNorm` along a countably generated filter on $\mathbb{R}$.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for shifted Japanese-bracket smooth calculus, Holder derivative bounds, exponential integrability, and divergence bridges. (17 declarations; Krylov 1996; Brezis 2010; Eidelman & Zhitarashu 1998)

**Sources**: [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Taylor 2010](https://doi.org/10.1007/978-1-4419-7055-8), *Partial Differential Equations I*; [Krylov 1996](https://doi.org/10.1090/gsm/012), *Lectures on Elliptic and Parabolic Equations in Hölder Spaces*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Eidelman & Zhitarashu 1998](https://doi.org/10.1007/978-3-0348-8767-0), *Parabolic Boundary Value Problems*


### Widder's Nonnegative Gaussian Lower Bounds, Uniqueness, and Gauss–Weierstrass Representation

`PaperLib.Analysis.ParabolicCauchyRegularity.LiYauWidder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParabolicCauchyRegularity/LiYauWidder.lean) · 13 public theorems · 1 definitions · 1,032 lines

Complementing the Li–Yau differential and path-integrated parabolic Harnack inequalities of `PaperLib.Analysis.ParabolicCauchyRegularity.LiYauHarnack`, this module establishes Widder's rigidity theory for nonnegative classical solutions of the heat equation `∂ₜ u = Δ u` on `[0, T] × ℝⁿ` (`ℝⁿ = EuclideanSpace ℝ ι`): nonnegativity `u ≥ 0` alone — with **no** a priori spatial growth assumption at infinity — forces the lower convolution bound `∫ y, K_{t - s}(x - y) u(s, y) dy ≤ u(t, x)`, global Gaussian-weighted `L¹` integrability, instantaneous strong positivity, Cauchy uniqueness among nonnegative `C([0, T] × ℝⁿ) ∩ C^{1, 2}((0, T) × ℝⁿ)` solutions, and the Gauss–Weierstrass integral representation `u(t, x) = ∫ y, K_t(x - y) u(0, y) dy`.

**Main declarations**

- `TauCeti.PDE.setIntegral_ball_heatKernel_mul_le_of_nonneg`, `TauCeti.PDE.integrable_heatKernel_mul_of_nonneg`, `TauCeti.PDE.integral_heatKernel_mul_le_of_nonneg`, `TauCeti.PDE.pos_of_nonneg_of_pos`: truncated lower convolution bound, global Gaussian-weighted `L¹` integrability and upper bound, and instantaneous strong positivity (alongside open-slab `_Ioo` generalizations).
- `TauCeti.PDE.eq_of_deriv_eq_laplacian_of_nonneg`, `TauCeti.PDE.eq_integral_heatKernel_mul_of_nonneg`, `TauCeti.PDE.eq_heatCauchyPotential_of_nonneg_of_bddAbove`, `TauCeti.PDE.eq_integral_heatKernel_mul_Ioc_of_nonneg_of_bddAbove`: Widder's nonnegative Cauchy uniqueness theorem and Gauss–Weierstrass representation on `(0, T) × ℝⁿ` and `(0, T] × ℝⁿ`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for Widder nonnegative Gaussian lower bounds, uniqueness, and Gauss-Weierstrass representation complementing Li-Yau parabolic Harnack estimates. (13 declarations; Li & Yau 1986; Widder 1944; Aronson 1967; Varadhan 1967)

**Sources**: [Cannon & Browder 1984](https://doi.org/10.1017/cbo9781139086967), *The One-Dimensional Heat Equation*; [Protter & Weinberger 1984](https://doi.org/10.1007/978-1-4612-5282-5), *Maximum Principles in Differential Equations*; [Li & Yau 1986](https://doi.org/10.1007/bf02399203), *On the parabolic kernel of the Schrödinger operator*; [Widder 1944](https://doi.org/10.1090/s0002-9947-1944-0009795-2), *Positive Temperatures on an Infinite Rod*; [Aronson 1967](https://doi.org/10.1090/s0002-9904-1967-11830-5), *Bounds for the fundamental solution of a parabolic equation*; [Varadhan 1967](https://doi.org/10.1002/cpa.3160200210), *On the behavior of the fundamental solution of the heat equation with variable coefficients*


### Linear divergence-form parabolic flow on `X_d`

`PaperLib.Analysis.ParabolicCauchyRegularity.LinearParabolicFlow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParabolicCauchyRegularity/LinearParabolicFlow.lean) · 12 public theorems · 5 definitions · 1,495 lines

For a uniformly elliptic diffusion family `A(y, v)` satisfying `DiffusionBoundsOn U K A lam Lam C_A` and a Lipschitz parameter curve `y : [t₀, t₁] → K`, this module constructs the linear parabolic evolution flow on the nonnegative cone of `X_d = L¹₁(ℝ^d) ∩ H¹(ℝ^d)` and proves the `L_y`- and `H¹`-independent two-curve stability estimate in `weightedSpaceLNorm 1`.

**Main declarations**

- `TauCeti.PDE.weightedFlowBoundConst`, `TauCeti.PDE.weightedFlowStabConst`: explicit horizon-dependent growth and two-curve stability constants, with positivity, nonnegativity, and horizon-monotonicity lemmas (`l1StabilityConst_mono`, `weightedFlowStabConst_mono`, etc.).
- `TauCeti.PDE.LinearParabolicFlow`: bundled solution structure on `[t₀, t₁]` encoding the initial datum, `X_d`-membership, a.e. nonnegativity, `X_d`-continuity, and weak parabolic solvability.
- `TauCeti.PDE.exists_linearParabolicFlow`: existence of a `LinearParabolicFlow` on `[t₀, t₁]` with the `L_y`-independent `weightedSpaceLNorm 1` growth bound.
- `TauCeti.PDE.linearParabolicFlow_weightedSpaceLNorm_sub_le`: `L_y`- and `H¹`-independent two-curve stability estimate in `weightedSpaceLNorm 1`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for linear divergence-form parabolic evolution flow on the nonnegative cone of weighted L^1 intersect H^1 and stability bounds. (12 declarations; Amann 1993; Lunardi 1995; Ladyzhenskaya, Solonnikov & Ural'tseva 1968; Il'in, Kalashnikov & Oleinik 1962)

**Sources**: [Pazy 1983](https://doi.org/10.1007/978-1-4612-5561-1), *Semigroups of Linear Operators and Applications to Partial Differential Equations*; [Engel & Nagel 2000](https://doi.org/10.1007/b97696), *One-Parameter Semigroups for Linear Evolution Equations*; [Amann 1993](https://doi.org/10.1007/978-3-663-11336-2_1), *Nonhomogeneous Linear and Quasilinear Elliptic and Parabolic Boundary Value Problems*; [Lunardi 1995](https://doi.org/10.1007/978-3-0348-0557-5), *Analytic Semigroups and Optimal Regularity in Parabolic Problems*; [Ladyzhenskaya, Solonnikov & Ural'tseva 1968](https://doi.org/10.1090/mmono/023), *Linear and Quasi-linear Equations of Parabolic Type*; [Il'in, Kalashnikov & Oleinik 1962](https://doi.org/10.1070/rm1962v017n03abeh004115), *Linear Equations of the Second Order of Parabolic Type*


### Weighted Classical Forward and Backward Parabolic Cauchy Solvers

`PaperLib.Analysis.ParabolicCauchyRegularity.LinearParabolicSolver` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParabolicCauchyRegularity/LinearParabolicSolver.lean) · 29 public theorems · 14 definitions · 1,142 lines

General `⟨·⟩^r`-weighted classical forward and backward parabolic Cauchy solvers on closed Euclidean space-time slabs `[t₀, t₁] × ℝ^d` in `ParabolicC2HolderSpace α` with spatial first derivatives in `ParabolicC2HolderSpace α'` (`0 < α' < α < 1`), together with their mollified divergence-form rapidly decaying (`r = -(d + 3)`) forward and bracket-growing (`r = 1`) backward specializations. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.Analysis.ParabolicCauchyRegularity.weightedFirstOrderDeriv`, `PaperLib.Analysis.ParabolicCauchyRegularity.weightedZerothOrderDeriv`: spatial partial derivatives of the `r * log ⟨·⟩`-conjugated first- and zeroth-order parabolic coefficients in `HolderSpace α`.
- `PaperLib.Analysis.ParabolicCauchyRegularity.WeightedForwardSolution`, `PaperLib.Analysis.ParabolicCauchyRegularity.WeightedForwardSolution.u`: bundled `⟨·⟩^r`-weighted classical forward parabolic solution in `ParabolicC2HolderSpace α` with `ParabolicC2HolderSpace α'` spatial first derivatives, and its unweighted profile `u(t, x) = ⟨x⟩^r v(x, projIcc t)`.
- `PaperLib.Analysis.ParabolicCauchyRegularity.WeightedBackwardSolution`, `PaperLib.Analysis.ParabolicCauchyRegularity.WeightedBackwardSolution.psi`: bundled `⟨·⟩^r`-weighted classical backward parabolic solution in `ParabolicC2HolderSpace α` with `ParabolicC2HolderSpace α'` spatial first derivatives, and its unweighted profile `ψ(t, x) = ⟨x⟩^r v(x, projIcc t)`.
- `PaperLib.Analysis.ParabolicCauchyRegularity.DecayingForwardSolution`, `PaperLib.Analysis.ParabolicCauchyRegularity.DecayingForwardSolution.v`, `PaperLib.Analysis.ParabolicCauchyRegularity.DecayingForwardSolution.dv`, `PaperLib.Analysis.ParabolicCauchyRegularity.DecayingForwardSolution.u`: rapidly decaying (`r = -(d + 3)`) forward specialization for mollified divergence-form diffusions.
- `PaperLib.Analysis.ParabolicCauchyRegularity.BracketBackwardSolution`, `PaperLib.Analysis.ParabolicCauchyRegularity.BracketBackwardSolution.v`, `PaperLib.Analysis.ParabolicCauchyRegularity.BracketBackwardSolution.dv`, `PaperLib.Analysis.ParabolicCauchyRegularity.BracketBackwardSolution.psi`: bracket-growing (`r = 1`) backward specialization for mollified divergence-form diffusions.

**Main results**

- `PaperLib.Analysis.ParabolicCauchyRegularity.exp_mul_euclideanBackwardParabolicOperatorL_eq`: spatial weight conjugation identity for the backward parabolic operator `euclideanBackwardParabolicOperatorL`.
- `PaperLib.Analysis.ParabolicCauchyRegularity.WeightedForwardSolution.u_init`, `PaperLib.Analysis.ParabolicCauchyRegularity.WeightedForwardSolution.u_pde`, `PaperLib.Analysis.ParabolicCauchyRegularity.WeightedForwardSolution.u_nonneg`, `PaperLib.Analysis.ParabolicCauchyRegularity.exists_weightedForwardSolution`: initial trace, classical forward PDE, nonnegativity via the parabolic maximum principle, and existence for general uniformly elliptic `HolderSpace α` coefficients (`0 < α' < α < 1`) and `g ∈ C_c^∞`.
- `PaperLib.Analysis.ParabolicCauchyRegularity.WeightedBackwardSolution.psi_term`, `PaperLib.Analysis.ParabolicCauchyRegularity.WeightedBackwardSolution.psi_pde`, `PaperLib.Analysis.ParabolicCauchyRegularity.exists_weightedBackwardSolution`: terminal trace, classical backward PDE, and existence for general uniformly elliptic `HolderSpace α` coefficients (`0 < α' < α < 1`) and `F ∈ C_c^∞`.
- `PaperLib.Analysis.ParabolicCauchyRegularity.exists_decayingForwardSolution`, `PaperLib.Analysis.ParabolicCauchyRegularity.exists_bracketBackwardSolution`: mollified divergence-form forward decaying and backward bracket-growing solver corollaries.

**Literature-linked results**

- *theorem, close match* — Theorems for backward weight conjugation, general Japanese-bracket-weighted forward and backward classical parabolic Cauchy solvers, nonnegativity, and mollified divergence-form corollaries. (29 declarations; Il'in, Kalashnikov & Oleinik 1962; Friedman 1957; Dressel 1940; Dressel 1946)

**Sources**: [Ladyzhenskaya, Solonnikov & Ural'tseva 1968](https://doi.org/10.1090/mmono/023), *Linear and Quasi-linear Equations of Parabolic Type*; [Eidelman & Zhitarashu 1998](https://doi.org/10.1007/978-3-0348-8767-0), *Parabolic Boundary Value Problems*; [Il'in, Kalashnikov & Oleinik 1962](https://doi.org/10.1070/rm1962v017n03abeh004115), *Linear Equations of the Second Order of Parabolic Type*; [Friedman 1957](https://doi.org/10.1215/s0012-7094-57-02450-x), *Classes of solutions of linear systems of partial differential equations of parabolic type*; [Dressel 1940](https://doi.org/10.1215/s0012-7094-40-00711-6), *The fundamental solution of the parabolic equation*; [Dressel 1946](https://doi.org/10.1215/s0012-7094-46-01307-5), *The fundamental solution of the parabolic equation, II*


### Maximal Continuation, Glued Regular Solutions, and Moment–Gradient Propagation

`PaperLib.Analysis.ParabolicCauchyRegularity.MaximalContinuation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParabolicCauchyRegularity/MaximalContinuation.lean) · 26 public theorems · 0 definitions · 594 lines

Flags: 11 results depend on megatheorems

Maximal-interval gluing, finite-time continuation alternative, pointwise ODE and symmetry laws, conservation, tempered-weight moment differentiation, and weighted $L^2$-gradient Grönwall bounds along the canonical maximal regular trajectory `(maximalParabolicSolution, maximalODESolution)` on `[0, maximalExistenceHorizon)` for coupled nonlocal divergence-form parabolic–ODE Cauchy problems.

**Main declarations**

- `TauCeti.PDE.maximalExistenceHorizon_pos`, `TauCeti.PDE.exists_regular_gt_of_lt_maximalExistenceHorizon`, `TauCeti.PDE.maximalSolution_agrees_with_regular`, `TauCeti.PDE.maximalSolution_isRegular_on_lt`, `TauCeti.PDE.maximalSolution_isRegular_of_lt_top`, `TauCeti.PDE.isRegular_maximalSolution_iff_le_maximalExistenceHorizon`: canonical maximal existence horizon, uniqueness agreement, and finite-horizon gluing.
- `TauCeti.PDE.not_hasPrecompactParabolicODETrajectoryOn_of_maximalExistenceHorizon_lt_top`, `TauCeti.PDE.maximalExistenceHorizon_eq_top_of_precompact_on_finite`, `TauCeti.PDE.maximalExistenceHorizon_eq_top_iff_forall_regular`: finite-time blow-up / precompactness continuation alternative and global existence characterizations.
- `TauCeti.PDE.maximalODESolution_mem_domain`, `TauCeti.PDE.maximalParabolicSolution_mem_initialSpace`, `TauCeti.PDE.maximalParabolicSolution_nonneg_ae`, `TauCeti.PDE.hasDerivAt_maximalODESolution`, `TauCeti.PDE.deriv_maximalODESolution_eq`, `TauCeti.PDE.maximalParabolicSolution_rotational_symmetry`: pointwise domain membership, initial-space regularity, nonnegativity, ODE evolution law, and $\mathrm{O}(d)$ symmetry.
- `TauCeti.PDE.maximalParabolicSolution_mass_conservation`, `TauCeti.PDE.maximalParabolicSolution_l2_eLpNorm_le`, `TauCeti.PDE.maximalParabolicSolution_l2_norm_le`, `TauCeti.PDE.maximalParabolicSolution_memWeightedSpaceL`, `TauCeti.PDE.maximalParabolicSolution_moment_continuousOn`, `TauCeti.PDE.maximalParabolicSolution_moment_hasDerivAt_weak`, `TauCeti.PDE.maximalParabolicSolution_moment_hasDerivAt_div`, `TauCeti.PDE.maximalParabolicSolution_memLp_weighted_gradient`, `TauCeti.PDE.maximalParabolicSolution_weighted_gradient_gronwall`, `TauCeti.PDE.maximalParabolicSolution_weighted_gradient_gronwall_of_norm_rpow`, `TauCeti.PDE.maximalParabolicSolution_h1_gradient_gronwall`: $L^1$ mass conservation, $L^2$ dissipation, weighted moment testing, and weighted $L^2$-gradient Grönwall bounds on `[0, maximalExistenceHorizon)`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for maximal-interval gluing, precompact continuation alternatives, and canonical maximal trajectories for coupled parabolic-ODE systems. (15 declarations; Amann 1993; Lunardi 1995; Cazenave & Haraux 1998; Roubíček 2012)
- *theorem, close match* — Corollary asserting L^1 mass conservation along the canonical maximal regular parabolic-ODE trajectory. (1 declaration; Amann 1993; Lieberman 1996; Roubíček 2012)
- *theorem, close match* — Corollary giving extended L^2 norm dissipation along the canonical maximal regular parabolic solution. (1 declaration; Amann 1993; Lions & Magenes 1973; Showalter 2013)
- *theorem, close match* — Corollary giving real L^2 norm contraction relative to initial data along the canonical maximal regular parabolic solution. (1 declaration; Amann 1993; Lions & Magenes 1973; Showalter 2013)
- *theorem, close match* — Corollary establishing persistence in weighted L^1 moment spaces along the canonical maximal regular trajectory. (1 declaration; Amann 1993; Lieberman 1996; Roubíček 2012)
- *theorem, close match* — Corollary establishing continuity in time of tempered-weight moments along the canonical maximal regular trajectory. (1 declaration; Amann 1993; Lieberman 1996; Roubíček 2012)
- *theorem, close match* — Corollary giving the weak-form interior time-derivative identity for tempered-weight moments along the maximal trajectory. (1 declaration; Amann 1993; Lions & Magenes 1973; Roubíček 2012)
- *theorem, close match* — Corollary giving the divergence-form interior time-derivative identity for tempered-weight moments along the maximal trajectory. (1 declaration; Amann 1993; Lieberman 1996; Roubíček 2012)
- … 4 more in `data/results.jsonl.gz`

**Sources**: [Amann 1995](https://doi.org/10.1007/978-3-0348-9221-6), *Linear and Quasilinear Parabolic Problems*; [Ladyzhenskaya, Solonnikov & Ural'tseva 1968](https://doi.org/10.1090/mmono/023), *Linear and Quasi-linear Equations of Parabolic Type*; [Amann 1993](https://doi.org/10.1007/978-3-663-11336-2_1), *Nonhomogeneous Linear and Quasilinear Elliptic and Parabolic Boundary Value Problems*; [Lunardi 1995](https://doi.org/10.1007/978-3-0348-0557-5), *Analytic Semigroups and Optimal Regularity in Parabolic Problems*; [Cazenave & Haraux 1998](https://doi.org/10.1093/oso/9780198502777.001.0001), *An Introduction to Semilinear Evolution Equations*; [Roubíček 2012](https://doi.org/10.1007/978-3-0348-0513-1), *Nonlinear Partial Differential Equations with Applications*; [Lieberman 1996](https://doi.org/10.1142/3302), *Second Order Parabolic Differential Equations*; [Lions & Magenes 1973](https://doi.org/10.1007/978-3-642-65393-3), *Non-Homogeneous Boundary Value Problems and Applications*; [Showalter 2013](https://doi.org/10.1090/surv/049), *Monotone Operators in Banach Space and Nonlinear Partial Differential Equations*; [Bellman 1948](https://doi.org/10.1090/s0002-9947-1948-0025667-5), *On the Existence and Boundedness of Solutions of Nonlinear Partial Differential Equations of Parabolic Type*


### Nonnegativity, Backward Bernstein Gradient Bound, and Volterra Kernel Estimates

`PaperLib.Analysis.ParabolicCauchyRegularity.ParabolicBernstein` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParabolicCauchyRegularity/ParabolicBernstein.lean) · 19 public theorems · 5 definitions · 1,456 lines

This module establishes the `ε`-independent and `L_y`-independent building blocks for two-curve `L¹₁` stability of regularized parabolic flows: pointwise nonnegativity preservation for forward solutions, explicit Bernstein and `L¹₁`-stability constants, the backward Bernstein gradient bound, and elementary 1D singular Volterra kernel estimates.

**Main declarations**

- `PaperLib.Analysis.ParabolicCauchyRegularity.DecayingForwardSolution.nonneg_u`: pointwise nonnegativity preservation `g ≥ 0 → u ≥ 0` on `[t₀, t₁] × ℝ^d`.
- `PaperLib.Analysis.ParabolicCauchyRegularity.bernsteinGamma`, `PaperLib.Analysis.ParabolicCauchyRegularity.bernsteinConst`, `PaperLib.Analysis.ParabolicCauchyRegularity.l1GradExponent`, `PaperLib.Analysis.ParabolicCauchyRegularity.l1GradConst`, `PaperLib.Analysis.ParabolicCauchyRegularity.l1StabilityConst`: explicit `ε`-independent and `L_y`-independent constants with unfolding, nonnegativity, and horizon-monotonicity lemmas.
- `PaperLib.Analysis.ParabolicCauchyRegularity.BracketBackwardSolution.abs_partialDeriv_psi_le`: `ε`-independent and `L_y`-independent backward Bernstein gradient bound `|∂_k ψ(s, x)| ≤ (C_B / √(t₁ - s)) M_F ⟨x⟩`.
- `PaperLib.Analysis.ParabolicCauchyRegularity.intervalIntegrable_inv_sqrt_sub_left`, `PaperLib.Analysis.ParabolicCauchyRegularity.intervalIntegrable_inv_sqrt_sub_right`, `PaperLib.Analysis.ParabolicCauchyRegularity.integral_inv_sqrt_sub_left`, `PaperLib.Analysis.ParabolicCauchyRegularity.integral_inv_sqrt_sub_right`, `PaperLib.Analysis.ParabolicCauchyRegularity.intervalIntegrable_exp_div_sqrt_mul_sqrt`, `PaperLib.Analysis.ParabolicCauchyRegularity.integral_exp_div_sqrt_mul_sqrt_le`, `PaperLib.Analysis.ParabolicCauchyRegularity.intervalIntegrable_inv_sqrt_mul_sqrt`, `PaperLib.Analysis.ParabolicCauchyRegularity.integral_inv_sqrt_mul_sqrt_le`: 1D singular Volterra kernel integrability and Beta-type bounds.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for nonnegativity preservation, backward Bernstein gradient bounds, and Volterra kernel constants for regularized parabolic flows. (19 declarations; Il'in, Kalashnikov & Oleinik 1962; Aronson 1967; Vázquez 1984; Bellman 1948)

**Sources**: [Protter & Weinberger 1984](https://doi.org/10.1007/978-1-4612-5282-5), *Maximum Principles in Differential Equations*; [Kresin & Maz’ya 2012](https://doi.org/10.1090/surv/183), *Maximum Principles and Sharp Constants for Solutions of Elliptic and Parabolic Systems*; [Il'in, Kalashnikov & Oleinik 1962](https://doi.org/10.1070/rm1962v017n03abeh004115), *Linear Equations of the Second Order of Parabolic Type*; [Aronson 1967](https://doi.org/10.1090/s0002-9904-1967-11830-5), *Bounds for the fundamental solution of a parabolic equation*; [Vázquez 1984](https://doi.org/10.1007/bf01449041), *A Strong Maximum Principle for some quasilinear elliptic equations*; [Bellman 1948](https://doi.org/10.1090/s0002-9947-1948-0025667-5), *On the Existence and Boundedness of Solutions of Nonlinear Partial Differential Equations of Parabolic Type*


### Calculus, Gronwall, and Smooth `L¹₁` Duality Helpers

`PaperLib.Analysis.ParabolicCauchyRegularity.ParabolicCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParabolicCauchyRegularity/ParabolicCalculus.lean) · 15 public theorems · 1 definitions · 484 lines

Coordinate partial derivatives, Schwarz symmetry, whole-space integration by parts, algebraic Cauchy–Schwarz/Young absorption, differential Gronwall inequalities, Japanese-bracket integrability, and smooth `L¹₁` duality pairing on `ℝ^d`.

**Main declarations**

- `TauCeti.PDE.partialDeriv`, `TauCeti.PDE.partialDeriv_apply`, `TauCeti.PDE.partialDeriv_add`, `TauCeti.PDE.partialDeriv_sub`, `TauCeti.PDE.partialDeriv_mul`, `TauCeti.PDE.partialDeriv_sum`, `TauCeti.PDE.partialDeriv_eq_fderiv_fderiv`, `TauCeti.PDE.partialDeriv_comm`, `TauCeti.PDE.sum_partialDeriv_sq_eq_norm_gradient_sq`: coordinate partial derivatives on `ℝ^d`, linearity and product rules, Schwarz symmetry, and Euclidean gradient norm identity.
- `TauCeti.PDE.integral_mul_partialDeriv_eq_neg`, `TauCeti.PDE.mollifyDiffusion_sum_partial_ge`, `TauCeti.PDE.two_mul_abs_sum_mul_le`, `TauCeti.PDE.gronwall_energy_le_of_hasDerivAt`: whole-space integration by parts, coordinate coercivity of mollified diffusions, bilinear Cauchy–Schwarz/Young absorption, and differential Gronwall inequality with dissipation.
- `TauCeti.PDE.integrable_of_abs_le_japaneseBracket_neg`, `TauCeti.PDE.exists_smooth_compactSupport_pairing_ge`, `TauCeti.PDE.integral_japaneseBracket_abs_le_of_pairing`: Japanese-bracket integrability criterion and smooth compactly supported `L¹₁` duality pairing.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for coordinate partial derivatives, Schwarz symmetry, whole-space integration by parts, differential Gronwall bounds, and weighted L^1 duality helpers. (15 declarations; Bellman 1948; Bogachev 2007; Hörmander 2003)

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Bellman 1948](https://doi.org/10.1090/s0002-9947-1948-0025667-5), *On the Existence and Boundedness of Solutions of Nonlinear Partial Differential Equations of Parabolic Type*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*


### Forward-Backward Duality and `L¹₁` A Priori Bounds for Regularized Parabolic Flows

`PaperLib.Analysis.ParabolicCauchyRegularity.ParabolicDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParabolicCauchyRegularity/ParabolicDuality.lean) · 13 public theorems · 0 definitions · 1,194 lines

This module establishes the `ε`-independent and `L_y`-independent backward `L^∞` estimates, forward–backward duality pairing, `L¹₁` a priori and initial-data stability bounds, and reusable `L²` / `H¹` differentiation, flux decay, and double integration-by-parts helpers for classical rapidly decaying forward solutions `DecayingForwardSolution` and bracket-growing backward solutions `BracketBackwardSolution`.

**Main declarations**

- `PaperLib.Analysis.ParabolicCauchyRegularity.BracketBackwardSolution.abs_v_le`, `PaperLib.Analysis.ParabolicCauchyRegularity.BracketBackwardSolution.abs_psi_le`: explicit `ε`-independent and `L_y`-independent backward `L^∞` and bracket-weighted pointwise bounds.
- `PaperLib.Analysis.ParabolicCauchyRegularity.DecayingForwardSolution.duality_pairing`: forward–backward duality identity `∫ u(t', x) ⟨x⟩ F(x) dx = ∫ g(x) ψ(t₀, x) dx`.
- `DecayingForwardSolution.integral_japaneseBracket_abs_le` and `DecayingForwardSolution.integral_japaneseBracket_abs_sub_le` (in `PaperLib.Analysis.ParabolicCauchyRegularity`): `ε`-independent and `L_y`-independent `L¹₁` a priori and initial-data difference bounds.
- `PaperLib.Analysis.ParabolicCauchyRegularity.sq_abs_le_rpow_of_decay`, `PaperLib.Analysis.ParabolicCauchyRegularity.continuousOn_integral_sq_of_decay`, `PaperLib.Analysis.ParabolicCauchyRegularity.continuousOn_and_hasDerivAt_integral_sq_of_decay`, `PaperLib.Analysis.ParabolicCauchyRegularity.continuous_ut`, `PaperLib.Analysis.ParabolicCauchyRegularity.continuous_dkt`, `PaperLib.Analysis.ParabolicCauchyRegularity.continuous_partialDeriv_partialDeriv_u`, `PaperLib.Analysis.ParabolicCauchyRegularity.flux_contDiff_and_decay`, `PaperLib.Analysis.ParabolicCauchyRegularity.integral_partialDeriv_partialDeriv_mul_div_eq`: reusable `L²` / `H¹` energy differentiation, continuity, spatial flux decay, and double-IBP helpers.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for forward-backward duality pairing, backward L^infty estimates, and weighted L^1 a priori bounds for regularized parabolic flows. (13 declarations; Ladyzhenskaya, Solonnikov & Ural'tseva 1968; Il'in, Kalashnikov & Oleinik 1962; Aronson 1967; Bellman 1948)

**Sources**: [Lions & Magenes 1973](https://doi.org/10.1007/978-3-642-65393-3), *Non-Homogeneous Boundary Value Problems and Applications*; [Showalter 2013](https://doi.org/10.1090/surv/049), *Monotone Operators in Banach Space and Nonlinear Partial Differential Equations*; [Ladyzhenskaya, Solonnikov & Ural'tseva 1968](https://doi.org/10.1090/mmono/023), *Linear and Quasi-linear Equations of Parabolic Type*; [Il'in, Kalashnikov & Oleinik 1962](https://doi.org/10.1070/rm1962v017n03abeh004115), *Linear Equations of the Second Order of Parabolic Type*; [Aronson 1967](https://doi.org/10.1090/s0002-9904-1967-11830-5), *Bounds for the fundamental solution of a parabolic equation*; [Bellman 1948](https://doi.org/10.1090/s0002-9947-1948-0025667-5), *On the Existence and Boundedness of Solutions of Nonlinear Partial Differential Equations of Parabolic Type*


### `L²` and `H¹` Energy and Difference Estimates for Parabolic Divergence Equations

`PaperLib.Analysis.ParabolicCauchyRegularity.ParabolicEnergyBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParabolicCauchyRegularity/ParabolicEnergyBounds.lean) · 4 public theorems · 2 definitions · 1,498 lines

This module establishes textbook-general `L²` and `H¹` energy dissipation bounds and two-solution difference estimates on `[t₀, t₁] × ℝ^d` for classical rapidly decaying solutions of divergence-form parabolic equations `∂_t u = div(A(t, ·) ∇u)` with time-space uniformly elliptic smooth diffusion coefficients `A(t, x)`. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.Analysis.ParabolicCauchyRegularity.IsDecayingParabolicDivSolution`: classical `⟨·⟩^{-(d+3)}`-decaying solutions of `∂_t u = div(A(t, ·) ∇u)` on `[t₀, t₁] × ℝ^d`.
- `PaperLib.Analysis.ParabolicCauchyRegularity.IsH1DecayingParabolicDivSolution`: `H¹`-regular `⟨·⟩^{-(d+3)}`-decaying solutions carrying continuous time derivatives of spatial partials.

**Main results**

- `PaperLib.Analysis.ParabolicCauchyRegularity.l2_energy_le`: `L²` + `L²(H¹)` energy dissipation bound for a single decaying solution.
- `PaperLib.Analysis.ParabolicCauchyRegularity.l2_diff_le`: two-solution `L²` + `L²(H¹)` difference estimate controlled by initial `L²` discrepancy and `C⁰` diffusion differences.
- `PaperLib.Analysis.ParabolicCauchyRegularity.h1_energy_le`: `H¹` + `L²(H²)` energy estimate with exponential Gronwall factor depending only on `d`, `C_A`, and `lam`.
- `PaperLib.Analysis.ParabolicCauchyRegularity.h1_diff_le`: two-solution `H¹` + `L²(H²)` difference estimate controlled by initial `H¹` discrepancy and `C⁰`/`C¹` diffusion differences.

**Literature-linked results**

- *theorem, close match* — Theorems establishing L^2 and H^1 energy dissipation/Gronwall bounds and two-solution difference estimates for rapidly decaying classical divergence-form parabolic solutions with uniformly elliptic time-space diffusion matrices. (4 declarations; Ladyzhenskaya, Solonnikov & Ural'tseva 1968; Showalter 2013; Roubíček 2012; Bellman 1948)

**Sources**: [Lions & Magenes 1973](https://doi.org/10.1007/978-3-642-65393-3), *Non-Homogeneous Boundary Value Problems and Applications*; [Temam 1997](https://doi.org/10.1007/978-1-4612-0645-3), *Infinite-Dimensional Dynamical Systems in Mechanics and Physics*; [Ladyzhenskaya, Solonnikov & Ural'tseva 1968](https://doi.org/10.1090/mmono/023), *Linear and Quasi-linear Equations of Parabolic Type*; [Showalter 2013](https://doi.org/10.1090/surv/049), *Monotone Operators in Banach Space and Nonlinear Partial Differential Equations*; [Roubíček 2012](https://doi.org/10.1007/978-3-0348-0513-1), *Nonlinear Partial Differential Equations with Applications*; [Bellman 1948](https://doi.org/10.1090/s0002-9947-1948-0025667-5), *On the Existence and Boundedness of Solutions of Nonlinear Partial Differential Equations of Parabolic Type*


### Parabolic Hölder Space Casts and Spatial Differentiation

`PaperLib.Analysis.ParabolicCauchyRegularity.ParabolicHolderDiff` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParabolicCauchyRegularity/ParabolicHolderDiff.lean) · 27 public theorems · 9 definitions · 1,349 lines

Global Hölder exponent downgrade (`holderSpaceCast`, `parabolicC2Cast`), bounded-Lipschitz, bi-Lipschitz slab, and compact-support $C^3$ embeddings into `HolderSpace` and `CkHolderSpace`, spatial translation and difference-quotient convergence in `HolderSpace` and `CkHolderSpace`, and spatial differentiation of classical $C^{2+\alpha, 1+\alpha/2}$ solutions to forward and backward variable-coefficient parabolic Cauchy problems in `ParabolicC2HolderSpace` for any $0 < \beta < \alpha \le 1$. All declarations in this module are proved under standard Lean axioms.

**Main declarations**

- `PaperLib.Analysis.ParabolicCauchyRegularity.holderSpaceOfBoundedLipschitz`, `PaperLib.Analysis.ParabolicCauchyRegularity.holderSpaceOfBoundedSlab`, `PaperLib.Analysis.ParabolicCauchyRegularity.ckHolderSpaceOfCompactSupport`: constructors embedding bounded Lipschitz maps, bounded bi-Lipschitz slab functions, and compactly supported $C^3$ maps into `HolderSpace` and `CkHolderSpace 2`.
- `PaperLib.Analysis.ParabolicCauchyRegularity.holderSpaceCast`, `PaperLib.Analysis.ParabolicCauchyRegularity.norm_holderSpaceCast_le`, `PaperLib.Analysis.ParabolicCauchyRegularity.tendsto_holderSpaceCast_zero`, `PaperLib.Analysis.ParabolicCauchyRegularity.parabolicC2Cast`: global Hölder exponent downgrade by interpolation with the supremum norm, together with `HolderSpace` convergence under uniform convergence and higher-exponent boundedness.
- `PaperLib.Analysis.ParabolicCauchyRegularity.lipschitzWith_slabTranslate`, `PaperLib.Analysis.ParabolicCauchyRegularity.holderSpaceTranslate`, `PaperLib.Analysis.ParabolicCauchyRegularity.parabolicTranslate`, `PaperLib.Analysis.ParabolicCauchyRegularity.tendsto_holderSpaceTranslate_cast`, `PaperLib.Analysis.ParabolicCauchyRegularity.tendsto_holderSpace_diffQuot_cast`, `PaperLib.Analysis.ParabolicCauchyRegularity.tendsto_ckHolderSpace_diffQuot_of_compactSupport`: spatial translation operators on slabs and lower-exponent convergence of translations and spatial difference quotients.
- `PaperLib.Analysis.ParabolicCauchyRegularity.parabolicSpatialPartialHolder`, `PaperLib.Analysis.ParabolicCauchyRegularity.parabolicSpatialSecondPartialHolder`, `PaperLib.Analysis.ParabolicCauchyRegularity.exists_spatialPartial_forward`, `PaperLib.Analysis.ParabolicCauchyRegularity.exists_spatialPartial_backward`: coordinate partial derivatives in `HolderSpace` and spatial differentiation of classical $C^{2+\alpha, 1+\alpha/2}$ solutions to forward and backward parabolic Cauchy problems into $C^{2+\beta, 1+\beta/2}$ for any $0 < \beta < \alpha \le 1$.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for parabolic Holder exponent casts, compact-support embeddings, difference-quotient convergence, and spatial differentiation in Holder spaces. (27 declarations; Simon 1997; Lunardi 1995; Eidelman & Zhitarashu 1998)

**Sources**: [Krylov 1996](https://doi.org/10.1090/gsm/012), *Lectures on Elliptic and Parabolic Equations in Hölder Spaces*; [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Simon 1997](https://doi.org/10.1007/s005260050072), *Schauder estimates by scaling*; [Lunardi 1995](https://doi.org/10.1007/978-3-0348-0557-5), *Analytic Semigroups and Optimal Regularity in Parabolic Problems*; [Eidelman & Zhitarashu 1998](https://doi.org/10.1007/978-3-0348-8767-0), *Parabolic Boundary Value Problems*


### Forward `L¹₁`-Gradient Bound and Two-Curve `L¹₁` Stability

`PaperLib.Analysis.ParabolicCauchyRegularity.ParabolicL1Stability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParabolicCauchyRegularity/ParabolicL1Stability.lean) · 2 public theorems · 0 definitions · 1,497 lines

This module completes the `ε`-independent and `L_y`-independent `L¹₁` parabolic stability theory for classical rapidly decaying forward solutions `DecayingForwardSolution`.

**Main declarations**

- All declarations live in `PaperLib.Analysis.ParabolicCauchyRegularity`:
- `DecayingForwardSolution.sum_integral_japaneseBracket_abs_partialDeriv_le`: `ε`-independent and `L_y`-independent forward `L¹₁`-gradient estimate `∑_k ∫ ⟨x⟩ |∂_k u(t, x)| ≤ (C_grad / √(t - t₀)) ∫ ⟨x⟩ |g(x)|` with `C_grad = l1GradConst d lam Lam C_A (t₁ - t₀)`, proved by forward–backward duality against `BracketBackwardSolution.abs_partialDeriv_psi_le` and a weighted maximum-principle Volterra closure.
- `DecayingForwardSolution.integral_japaneseBracket_abs_sub_two_curves_le`: `ε`-independent and `L_y`-independent two-curve `L¹₁` stability estimate `∫ ⟨x⟩ |u₁(t, x) - u₂(t, x)| ≤ e^{C₀ (t - t₀)} ∫ ⟨x⟩ |g₁ - g₂| + C_stab Δ ∫ ⟨x⟩ |g₂|` under uniform diffusion difference `|A_{y₁, ε₁} - A_{y₂, ε₂}| ≤ Δ`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for forward weighted L^1-gradient bounds and two-curve weighted L^1 stability for classical rapidly decaying parabolic flows. (2 declarations; Il'in, Kalashnikov & Oleinik 1962; Aronson 1967; Bellman 1948; Amann 1993)

**Sources**: [Ladyzhenskaya, Solonnikov & Ural'tseva 1968](https://doi.org/10.1090/mmono/023), *Linear and Quasi-linear Equations of Parabolic Type*; [Lieberman 1996](https://doi.org/10.1142/3302), *Second Order Parabolic Differential Equations*; [Il'in, Kalashnikov & Oleinik 1962](https://doi.org/10.1070/rm1962v017n03abeh004115), *Linear Equations of the Second Order of Parabolic Type*; [Aronson 1967](https://doi.org/10.1090/s0002-9904-1967-11830-5), *Bounds for the fundamental solution of a parabolic equation*; [Bellman 1948](https://doi.org/10.1090/s0002-9947-1948-0025667-5), *On the Existence and Boundedness of Solutions of Nonlinear Partial Differential Equations of Parabolic Type*; [Amann 1993](https://doi.org/10.1007/978-3-663-11336-2_1), *Nonhomogeneous Linear and Quasilinear Elliptic and Parabolic Boundary Value Problems*


### Decay and Growth Regularity for Classical Parabolic Solutions

`PaperLib.Analysis.ParabolicCauchyRegularity.ParabolicSolutionDecay` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParabolicCauchyRegularity/ParabolicSolutionDecay.lean) · 26 public theorems · 3 definitions · 1,356 lines

Uniform `O(⟨x⟩^{-(d+3)})` decay, spatial smoothness, temporal differentiability and continuity, `X_d` membership, and time-space integration by parts for `DecayingForwardSolution`, together with uniform `O(⟨x⟩)` growth and temporal regularity for `BracketBackwardSolution`.

**Main declarations**

- `PaperLib.Analysis.ParabolicCauchyRegularity.abs_dLogJapaneseBracket_le`, `PaperLib.Analysis.ParabolicCauchyRegularity.abs_d2LogJapaneseBracket_le`, `PaperLib.Analysis.ParabolicCauchyRegularity.contDiff_japaneseBracket_rpow`, `PaperLib.Analysis.ParabolicCauchyRegularity.partialDeriv_japaneseBracket_rpow`, `PaperLib.Analysis.ParabolicCauchyRegularity.norm_spatialFDerivL_le`: derivative bounds and smoothness of Japanese-bracket powers and the first-derivative norm bound on `ParabolicC2HolderSpace`.
- `PaperLib.Analysis.ParabolicCauchyRegularity.DecayingForwardSolution.ut`, `PaperLib.Analysis.ParabolicCauchyRegularity.DecayingForwardSolution.dkt`, `PaperLib.Analysis.ParabolicCauchyRegularity.DecayingForwardSolution.contDiff_u`, `PaperLib.Analysis.ParabolicCauchyRegularity.DecayingForwardSolution.partialDeriv_u_eq`, `PaperLib.Analysis.ParabolicCauchyRegularity.DecayingForwardSolution.contDiff_partialDeriv_u`, `PaperLib.Analysis.ParabolicCauchyRegularity.DecayingForwardSolution.hasDerivWithinAt_u`, `PaperLib.Analysis.ParabolicCauchyRegularity.DecayingForwardSolution.hasDerivAt_u`, `PaperLib.Analysis.ParabolicCauchyRegularity.DecayingForwardSolution.hasDerivAt_partialDeriv_u`, `PaperLib.Analysis.ParabolicCauchyRegularity.DecayingForwardSolution.ut_eq_pde`, `PaperLib.Analysis.ParabolicCauchyRegularity.DecayingForwardSolution.ut_eq_div`, `PaperLib.Analysis.ParabolicCauchyRegularity.DecayingForwardSolution.exists_decay_bound`, `PaperLib.Analysis.ParabolicCauchyRegularity.DecayingForwardSolution.continuous_time_fields`, `PaperLib.Analysis.ParabolicCauchyRegularity.DecayingForwardSolution.memParabolicInitialSpace_u`, `PaperLib.Analysis.ParabolicCauchyRegularity.DecayingForwardSolution.integral_mul_dkt_eq_neg`: regularity, divergence-form evolution, uniform `O(⟨x⟩^{-(d+3)})` decay, `X_d` membership, and time-space integration by parts for decaying forward solutions.
- `PaperLib.Analysis.ParabolicCauchyRegularity.BracketBackwardSolution.psit`, `PaperLib.Analysis.ParabolicCauchyRegularity.BracketBackwardSolution.contDiff_psi`, `PaperLib.Analysis.ParabolicCauchyRegularity.BracketBackwardSolution.hasDerivWithinAt_psi`, `PaperLib.Analysis.ParabolicCauchyRegularity.BracketBackwardSolution.hasDerivAt_psi`, `PaperLib.Analysis.ParabolicCauchyRegularity.BracketBackwardSolution.psit_eq_neg_div`, `PaperLib.Analysis.ParabolicCauchyRegularity.BracketBackwardSolution.exists_growth_bound`, `PaperLib.Analysis.ParabolicCauchyRegularity.BracketBackwardSolution.continuous_time_fields`: regularity, divergence-form evolution, and uniform `O(⟨x⟩)` growth bounds for bracket-growing backward solutions.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for uniform polynomial decay, smoothness, and time-space integration by parts for classical forward decaying and backward growing parabolic solutions. (26 declarations; Il'in, Kalashnikov & Oleinik 1962; Aronson 1967; Friedman 1957; Dressel 1946)

**Sources**: [Eidelman & Zhitarashu 1998](https://doi.org/10.1007/978-3-0348-8767-0), *Parabolic Boundary Value Problems*; [Eidelman, Kochubei & Ivasyshen 2004](https://doi.org/10.1007/978-3-0348-7844-9), *Analytic Methods in the Theory of Differential and Pseudo-Differential Equations of Parabolic Type*; [Il'in, Kalashnikov & Oleinik 1962](https://doi.org/10.1070/rm1962v017n03abeh004115), *Linear Equations of the Second Order of Parabolic Type*; [Aronson 1967](https://doi.org/10.1090/s0002-9904-1967-11830-5), *Bounds for the fundamental solution of a parabolic equation*; [Friedman 1957](https://doi.org/10.1215/s0012-7094-57-02450-x), *Classes of solutions of linear systems of partial differential equations of parabolic type*; [Dressel 1946](https://doi.org/10.1215/s0012-7094-46-01307-5), *The fundamental solution of the parabolic equation, II*


### Integral conversions and smooth nonnegative density in `X_d`

`PaperLib.Analysis.ParabolicCauchyRegularity.ParabolicSpaceDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParabolicCauchyRegularity/ParabolicSpaceDensity.lean) · 15 public theorems · 0 definitions · 764 lines

This module provides integral formulas and seminorm inequalities for `weightedSpaceLNorm 1` and `parabolicInitialSpaceNorm`, together with smooth, compactly supported, pointwise nonnegative approximation in the positive cone of $X_d = L^1_1(\mathbb{R}^d) \cap H^1(\mathbb{R}^d)$.

**Main declarations**

- `TauCeti.PDE.gradient_inner_eq_fderiv`: identifies `inner ℝ (gradient f x) w` with `fderiv ℝ f x w` for differentiable `f`.
- `TauCeti.PDE.lpNorm_one_eq_integral_abs`, `TauCeti.PDE.lpNorm_weighted_one_eq_integral`, `TauCeti.PDE.lpNorm_two_sq_eq_integral_norm_sq`, `TauCeti.PDE.lpNorm_two_sq_eq_integral_sq`, `TauCeti.PDE.lpNorm_gradient_sq_eq_integral_sum_partialDeriv_sq`, `TauCeti.PDE.weightedSpaceLNorm_one_eq_integrals`, `TauCeti.PDE.parabolicInitialSpaceNorm_sub_eq_integrals`: integral representations of $L^1$, weighted $L^1_1$, $L^2$, weak-gradient, and $X_d$ norms.
- `TauCeti.PDE.weightedSpaceLNorm_one_add_le`, `TauCeti.PDE.weightedSpaceLNorm_one_neg`, `TauCeti.PDE.weightedSpaceLNorm_one_sub_le`, `TauCeti.PDE.parabolicInitialSpaceNorm_neg`, `TauCeti.PDE.parabolicInitialSpaceNorm_sub_le`, `TauCeti.PDE.weightedSpaceLNorm_one_le_parabolicInitialSpaceNorm`: triangle, negation, and monotonicity inequalities for `weightedSpaceLNorm 1` and `parabolicInitialSpaceNorm`.
- `TauCeti.PDE.exists_smooth_nonneg_approx_parabolicInitialSpace`: density of smooth, compactly supported, pointwise nonnegative functions in the nonnegative cone of $X_d$.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for integral formulas and smooth compactly supported nonnegative density in the positive cone of weighted L^1 intersect H^1. (15 declarations; Lions & Magenes 1973; Hörmander 2003; Evans 2010)

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Lions & Magenes 1973](https://doi.org/10.1007/978-3-642-65393-3), *Non-Homogeneous Boundary Value Problems and Applications*; [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*


### Completeness of `X_d`-continuous curves and weak parabolic limits

`PaperLib.Analysis.ParabolicCauchyRegularity.ParabolicSpaceLimit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParabolicCauchyRegularity/ParabolicSpaceLimit.lean) · 3 public theorems · 1 definitions · 1,249 lines

This module establishes uniform Cauchy completeness for $X_d$-continuous curves on compact time intervals $[t_0, t_1]$ and passage to the limit in the weak divergence-form parabolic identity on open time intervals $(a, b)$.

**Main declarations**

- `TauCeti.PDE.exists_parabolicInitialSpace_limit`: uniform Cauchy completeness for $X_d$-continuous curves on $[t_0, t_1]$, preserving membership, $X_d$-continuity, uniform convergence, and almost-everywhere nonnegativity.
- `TauCeti.PDE.norm_toEuclideanLin_le_of_entry_le`: Euclidean operator-norm bound for a $d \times d$ real matrix in terms of a uniform entrywise bound.
- `TauCeti.PDE.isWeakParabolicDivSolutionOnIoo_of_tendsto`: passage to the limit in the weak divergence-form parabolic equation on $(a, b)$ under uniform $X_d$ convergence of solutions and uniform entrywise convergence of bounded diffusion matrices.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for uniform Cauchy completeness of weighted-space continuous curves and passage to the limit in weak divergence-form parabolic equations. (3 declarations; Lions & Magenes 1973; Temam 1997; Brezis 2010)

**Sources**: [Showalter 2013](https://doi.org/10.1090/surv/049), *Monotone Operators in Banach Space and Nonlinear Partial Differential Equations*; [Roubíček 2012](https://doi.org/10.1007/978-3-0348-0513-1), *Nonlinear Partial Differential Equations with Applications*; [Lions & Magenes 1973](https://doi.org/10.1007/978-3-642-65393-3), *Non-Homogeneous Boundary Value Problems and Applications*; [Temam 1997](https://doi.org/10.1007/978-1-4612-0645-3), *Infinite-Dimensional Dynamical Systems in Mechanics and Physics*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*


### Variable-Coefficient Parabolic Schauder Estimates on Time Slabs

`PaperLib.Analysis.ParabolicCauchyRegularity.SchauderEstimate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParabolicCauchyRegularity/SchauderEstimate.lean) · 26 public theorems · 1 definitions · 433 lines

This module develops the `IsUniformlyParabolic` predicate API for scalar Euclidean principal coefficients on closed space-time slabs, slab-restriction and trace-cutoff calculus for `TauCeti.ParabolicC2HolderSpace`, sharp Euclidean coefficient operator-norm bounds, and the bounded-horizon variable-coefficient parabolic Schauder estimates obtained by delegating to `PaperLib.Analysis.ParabolicEllipticSchauder.ParabolicEstimate`.

**Main declarations**

- `TauCeti.ParabolicC2HolderSpace.IsUniformlyParabolic`, `TauCeti.ParabolicC2HolderSpace.IsUniformlyParabolic.slabTimeShiftLIE`, `TauCeti.ParabolicC2HolderSpace.IsUniformlyParabolic.compLipschitz_slab`: uniform parabolicity of scalar Euclidean principal coefficients `a : ι → ι → HolderSpace α (slab t₀ t₁) ℝ` with bounds `0 < lam` and `Lam`, and its invariance under time translation and slab restriction.
- `TauCeti.ParabolicSpaceTime.timeShift`, `TauCeti.ParabolicSpaceTime.slabTimeShift`, `TauCeti.ParabolicC2HolderSpace.timeShiftLIE` (re-exported from `PaperLib.Analysis.ParabolicEllipticSchauder.TimeShift`): isometric translations in the time variable on parabolic space-time and between closed time slabs.
- `TauCeti.ParabolicC2HolderSpace.euclideanParabolicOperatorL_restrictL`: commutation of `euclideanParabolicOperatorL` with `restrictL` and `HolderSpace.compLipschitzL`.
- `TauCeti.ParabolicC2HolderSpace.spatialTrace_compParabolicC2Holder₂`, `TauCeti.ParabolicC2HolderSpace.spatialTrace_compParabolicC2Holder₂_lsmul`, `TauCeti.ParabolicC2HolderSpace.spatialTrace_compParabolicC2Holder₂_mul`, `TauCeti.ParabolicC2HolderSpace.norm_spatialTrace_compParabolicC2Holder₂_lsmul_le`, `TauCeti.ParabolicC2HolderSpace.norm_spatialTrace_compParabolicC2Holder₂_mul_le`, `TauCeti.ParabolicC2HolderSpace.norm_valueL_compParabolicC2Holder₂_mul_le_of_mem_Icc`: commutation of spatial traces with pointwise bilinear operations, the sharp `36 * ‖χ‖ * ‖u(·, t)‖` trace-cutoff bounds, and value-norm contraction under `[0, 1]`-valued cutoffs.
- `TauCeti.ParabolicC2HolderSpace.exists_norm_le_euclideanParabolicOperatorL_add_norm_valueL`, `TauCeti.ParabolicC2HolderSpace.exists_norm_le_euclideanParabolicOperatorL_of_isUniformlyParabolic`, `TauCeti.ParabolicC2HolderSpace.exists_norm_le_euclideanParabolicOperatorL_of_lower`: uniform unabsorbed, uniform coercive, and fixed-coefficient coercive variable-coefficient parabolic Schauder estimates on bounded horizons, delegated to `PaperLib.Analysis.ParabolicEllipticSchauder.ParabolicEstimate`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for uniform parabolicity predicate API, slab-restriction calculus, and variable-coefficient parabolic Schauder estimates on time slabs. (26 declarations; Simon 1997; Il'in, Kalashnikov & Oleinik 1962; Wang 1992; Fabes 1966)

**Sources**: [Krylov 1996](https://doi.org/10.1090/gsm/012), *Lectures on Elliptic and Parabolic Equations in Hölder Spaces*; [Lieberman 1996](https://doi.org/10.1142/3302), *Second Order Parabolic Differential Equations*; [Simon 1997](https://doi.org/10.1007/s005260050072), *Schauder estimates by scaling*; [Il'in, Kalashnikov & Oleinik 1962](https://doi.org/10.1070/rm1962v017n03abeh004115), *Linear Equations of the Second Order of Parabolic Type*; [Wang 1992](https://doi.org/10.1002/cpa.3160450103), *On the regularity theory of fully nonlinear parabolic equations: I*; [Fabes 1966](https://doi.org/10.4064/sm-28-1-81-131), *Singular integrals and partial differential equations of parabolic type*


### Slab Coefficient Regularity and Zero-Dimensional Parabolic Regularity

`PaperLib.Analysis.ParabolicCauchyRegularity.SlabCoeffRegularity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParabolicCauchyRegularity/SlabCoeffRegularity.lean) · 6 public theorems · 1 definitions · 994 lines

Foundational regularity infrastructure for regular solutions $(u, y)$ of admissible coupled divergence-form parabolic–ODE systems on $[0, T)$:

1. The degenerate dimension-zero case (`d = 0`), where `EuclideanSpace ℝ (Fin 0)` is a singleton and the weak parabolic equation forces $u(t) = u_0$ on $[0, T)$.
2. Weighted seminorm triangle bounds, trajectory Lipschitzness of $y$ on every compact subinterval $[0, T_1] \subset [0, T)$, and parabolic $C^{1/2, 1/4}$ Hölder bounds for the divergence-form diffusion coefficients $a_{ij}(x, t) = A(y(t), x)_{ij}$ and drift $b_j(x, t) = \sum_i \partial_{x_i} A(y(t), x)_{ij}$ with uniform parabolicity on $\mathbb{R}^d \times [0, T_1]$.

**Main declarations**

- `TauCeti.PDE.parabolic_interior_moment_and_gradient_regularity_dim_zero`: full statement of `parabolic_interior_moment_and_gradient_regularity` in dimension `d = 0`.
- `TauCeti.PDE.weightedSpaceLNorm_add_le`, `TauCeti.PDE.weightedSpaceLNorm_neg`, `TauCeti.PDE.abs_weightedSpaceLNorm_sub_le`: triangle bounds for `weightedSpaceLNorm`.
- `TauCeti.PDE.IsRegularParabolicODESolutionOn.exists_lipschitz_ode_on_Icc`: uniform Lipschitz bound on the ODE curve $y$ on every closed subinterval $[0, T_1] \subset [0, T)$.
- `TauCeti.PDE.IsRegularParabolicODESolutionOn.exists_parabolic_holder_coeffs_on_slab`: parabolic `HolderSpace (1 / 2)` realizations of $a_{ij}$ and $b_j$ with uniform parabolicity on $\mathbb{R}^d \times [0, T_1]$.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for slab coefficient Holder regularity and the degenerate zero-dimensional case for coupled divergence-form parabolic-ODE systems. (6 declarations; Amann 1993; Lunardi 1995; Il'in, Kalashnikov & Oleinik 1962)

**Sources**: [Amann 1995](https://doi.org/10.1007/978-3-0348-9221-6), *Linear and Quasilinear Parabolic Problems*; [Krylov 1996](https://doi.org/10.1090/gsm/012), *Lectures on Elliptic and Parabolic Equations in Hölder Spaces*; [Amann 1993](https://doi.org/10.1007/978-3-663-11336-2_1), *Nonhomogeneous Linear and Quasilinear Elliptic and Parabolic Boundary Value Problems*; [Lunardi 1995](https://doi.org/10.1007/978-3-0348-0557-5), *Analytic Semigroups and Optimal Regularity in Parabolic Problems*; [Il'in, Kalashnikov & Oleinik 1962](https://doi.org/10.1070/rm1962v017n03abeh004115), *Linear Equations of the Second Order of Parabolic Type*


### Tempered Moment Evolution at Interior Times

`PaperLib.Analysis.ParabolicCauchyRegularity.TemperedMomentDeriv` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParabolicCauchyRegularity/TemperedMomentDeriv.lean) · 2 public theorems · 0 definitions · 1,499 lines

This module passes the positive-time $L^1_\gamma \to W^{1,1}_\gamma$ gradient smoothing estimate from classical solutions to the weak gradient of a regular coupled parabolic–ODE solution and establishes interior integrability together with both weak and divergence-form time-derivative identities for all tempered moment weights $\chi$ at interior times $t \in (0, T)$, proved unconditionally under standard Lean axioms.

**Main declarations**

- `PaperLib.Analysis.ParabolicCauchyRegularity.weighted_weakGradient_regularity_on_Icc`: interior weighted $W^{1,1}_\gamma$ weak-gradient integrability and uniform approximation by classical $C^{1,2}$ divergence-form parabolic solutions on $[t_1, t_2] \subset (0, T)$.
- `PaperLib.Analysis.ParabolicCauchyRegularity.temperedMomentWeight_interior_deriv`: interior integrability and both weak and pointwise-divergence time-derivative identities for tempered moment weights on $(0, T)$.

**Literature-linked results**

- *theorem, close match* — Theorems for positive-time weighted W^{1,1}_gamma weak-gradient regularity with classical approximation and interior weak and divergence-form time-derivative identities for tempered moments. (2 declarations; Il'in, Kalashnikov & Oleinik 1962; Amann 1993; Lions & Magenes 1973)

**Sources**: [Ladyzhenskaya, Solonnikov & Ural'tseva 1968](https://doi.org/10.1090/mmono/023), *Linear and Quasi-linear Equations of Parabolic Type*; [Roubíček 2012](https://doi.org/10.1007/978-3-0348-0513-1), *Nonlinear Partial Differential Equations with Applications*; [Il'in, Kalashnikov & Oleinik 1962](https://doi.org/10.1070/rm1962v017n03abeh004115), *Linear Equations of the Second Order of Parabolic Type*; [Amann 1993](https://doi.org/10.1007/978-3-663-11336-2_1), *Nonhomogeneous Linear and Quasilinear Elliptic and Parabolic Boundary Value Problems*; [Lions & Magenes 1973](https://doi.org/10.1007/978-3-642-65393-3), *Non-Homogeneous Boundary Value Problems and Applications*


### Quantitative Interval Absorption Iteration and Temporal Parabolic Cutoffs

`PaperLib.Analysis.ParabolicCauchyRegularity.TemporalCutoff` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParabolicCauchyRegularity/TemporalCutoff.lean) · 28 public theorems · 5 definitions · 585 lines

Positive-time parabolic interior smoothing relies on two domain-agnostic analytical tools on closed time slabs `E × [s, t₁]`: a quantitative Giaquinta–Giusti–Simon geometric-subinterval absorption-iteration lemma eliminating non-coercive higher norms across `[t₀, t₀ + τ]`, and a purely temporal clamped cubic Hermite cutoff `χ_{s, σ}(x, t) = ψ((t - s) / σ)` in `ParabolicC2HolderSpace α E ℝ hst₁` with identically vanishing spatial derivatives and sharp singular-width bounds as `σ → 0⁺`.

**Main declarations**

- `TauCeti.apply_add_le_max_inv_mul_add_mul_rpow_neg`, `TauCeti.exists_apply_add_le_mul_add_mul_rpow_neg`: quantitative interval absorption-iteration inequality along geometric subintervals `s_k = t₀ + θ ^ k * τ`.
- `TauCeti.hermiteRamp`, `TauCeti.hermiteRampDeriv`, `TauCeti.hasDerivAt_hermiteRamp`, `TauCeti.lipschitzWith_hermiteRamp`, `TauCeti.lipschitzWith_hermiteRampDeriv`: the clamped cubic Hermite ramp `ψ(z) = 3 z² - 2 z³` on `[0, 1]` and its piecewise quadratic derivative `ψ'`.
- `TauCeti.ParabolicC2HolderSpace.temporalHermiteCutoff`: purely temporal cutoff in `ParabolicC2HolderSpace α E ℝ hst₁` (`α ≤ 1`, `s < t₁`, `0 < σ`), vanishing at `t = s` and equal to `1` on `E × [s + σ, t₁]`, with `spatialFDerivL = 0` and `spatialSecondFDerivL = 0`.
- `TauCeti.ParabolicC2HolderSpace.norm_timeDerivL_temporalHermiteCutoff_le`, `TauCeti.ParabolicC2HolderSpace.nnHolderNorm_timeDerivL_temporalHermiteCutoff_le`, `TauCeti.ParabolicC2HolderSpace.nnHolderNorm_valueHolderL_temporalHermiteCutoff_le`: sharp `σ⁻¹`, `σ ^ (-(1 + α / 2))`, and `σ ^ (-α / 2)` bounds for `temporalHermiteCutoff`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for quantitative geometric-subinterval absorption iteration and temporal cubic Hermite cutoffs on closed parabolic time slabs. (28 declarations; Simon 1997; Krylov 1996; Wang 1992)

**Sources**: [Giaquinta & Martinazzi 2012](https://doi.org/10.1007/978-88-7642-443-4), *An Introduction to the Regularity Theory for Elliptic Systems, Harmonic Maps and Minimal Graphs*; [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Simon 1997](https://doi.org/10.1007/s005260050072), *Schauder estimates by scaling*; [Krylov 1996](https://doi.org/10.1090/gsm/012), *Lectures on Elliptic and Parabolic Equations in Hölder Spaces*; [Wang 1992](https://doi.org/10.1002/cpa.3160450202), *On the regularity theory of fully nonlinear parabolic equations: II*


### Tychonoff Quadratic-Exponential Growth Classes, Gaussian Barriers, and Time-Shift Regularity

`PaperLib.Analysis.ParabolicCauchyRegularity.TychonoffUniqueness.Barrier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParabolicCauchyRegularity/TychonoffUniqueness/Barrier.lean) · 47 public theorems · 3 definitions · 626 lines

Foundational definitions, barrier calculus, and parabolic time-shift lemmas for Tychonoff uniqueness on `[0, T] × ℝⁿ` (`ℝⁿ = EuclideanSpace ℝ ι`):

- One-sided and two-sided quadratic-exponential growth classes `HasTychonoffUpperBoundOn` and `HasTychonoffGrowthOn`, together with algebraic closure, sub-horizon monotonicity, bounded and polynomial inclusions, forward time-shifting, and unbounded/super-quadratic witnesses.
- The accelerating Tychonoff upward-Gaussian barrier `Ψ(t, x) = exp (K t + μ ‖x‖² / (1 - κ t))`, its spatial and temporal derivative formulas, quantitative spatial-infinity domination of `M exp (A ‖x‖²)` (`A < μ`), and the strict non-divergence parabolic supersolution inequality `Ψ ≤ P Ψ` on short slabs `κ τ ≤ 1 / 2`.
- Forward time-shift preservation of joint continuity, time differentiability, and time-derivative continuity on parabolic slabs.

**Main declarations**

- `TauCeti.PDE.HasTychonoffUpperBoundOn`, `TauCeti.PDE.HasTychonoffGrowthOn`, `TauCeti.PDE.hasTychonoffGrowthOn_iff_upper_and_neg`: one-sided and two-sided Tychonoff quadratic-exponential growth predicates on `[0, T] × ℝⁿ`.
- `TauCeti.PDE.tychonoffBarrier`, `TauCeti.PDE.contDiff_tychonoffBarrier`, `TauCeti.PDE.contDiffOn_uncurry_tychonoffBarrier`, `TauCeti.PDE.hasDerivAt_tychonoffBarrier`, `TauCeti.PDE.fderiv_tychonoffBarrier_apply`, `TauCeti.PDE.fderiv_fderiv_tychonoffBarrier_apply`: the Tychonoff Gaussian barrier and its smoothness and derivative calculus.
- `TauCeti.PDE.exists_pos_sub_mul_tychonoffBarrier_neg`, `TauCeti.PDE.exists_pos_sub_mul_tychonoffBarrier_add_one_neg`, `TauCeti.PDE.exp_mul_norm_sq_div_tychonoffBarrier_le`, `TauCeti.PDE.tychonoffBarrier_le_deriv_sub`: spatial-infinity domination and the strict parabolic supersolution inequality on short slabs.
- `TauCeti.PDE.continuousOn_uncurry_add_time`, `TauCeti.PDE.differentiableAt_add_time`, `TauCeti.PDE.continuousOn_deriv_add_time`: forward time-shift regularity helpers on slabs.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for Tychonoff quadratic-exponential growth classes, Gaussian barrier calculus, and parabolic time-shift regularity on whole space. (47 declarations; Widder 1944; John 1971; Il'in, Kalashnikov & Oleinik 1962)

**Sources**: [Cannon & Browder 1984](https://doi.org/10.1017/cbo9781139086967), *The One-Dimensional Heat Equation*; [Protter & Weinberger 1984](https://doi.org/10.1007/978-1-4612-5282-5), *Maximum Principles in Differential Equations*; [Widder 1944](https://doi.org/10.1090/s0002-9947-1944-0009795-2), *Positive Temperatures on an Infinite Rod*; [John 1971](https://doi.org/10.1007/978-1-4615-9966-1), *Partial Differential Equations*; [Il'in, Kalashnikov & Oleinik 1962](https://doi.org/10.1070/rm1962v017n03abeh004115), *Linear Equations of the Second Order of Parabolic Type*


### Viscous Heat-Kernel Uniqueness and Tychonoff Null-Solution Non-Uniqueness

`PaperLib.Analysis.ParabolicCauchyRegularity.TychonoffUniqueness.Nonuniqueness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParabolicCauchyRegularity/TychonoffUniqueness/Nonuniqueness.lean) · 51 public theorems · 7 definitions · 1,237 lines

Building on `PaperLib.Analysis.ParabolicCauchyRegularity.TychonoffUniqueness.Uniqueness` and `TauCeti.Analysis.PDE.HeatKernel.CauchyPotential`, this module develops two complementary halves of the parabolic Cauchy uniqueness theory for the viscous heat equation `∂ₜ w = ν Δ w` (`ν > 0`):

1. **Viscous heat kernel, Cauchy potential, and shifted-time Tychonoff uniqueness**: rescaling time by `ν` yields `viscousHeatKernel ν t x = TauCeti.heatKernel (ν * t) x` and `viscousHeatCauchyPotential ν g t x = TauCeti.heatCauchyPotential g (ν * t) x`. Any classical solution `w` of `∂ₜ w = ν Δ w` on `(t', T) × ℝⁿ`, continuous on `[t', T] × ℝⁿ`, with bounded initial datum `w(t', ·)` and Tychonoff growth on `[t', T] × ℝⁿ`, coincides with `viscousHeatCauchyPotential ν (w t') (t - t')`. Both scalar (`ℝ`-valued) and vector (`EuclideanSpace ℝ κ`-valued, e.g. `Fin 3`) forms are proved, plus the bounded-slab corollary.
2. **Tychonoff's classical smooth zero-initial-data non-uniqueness solutions**: starting from the flat Gevrey-2 profile `tychonoffFlatProfile t = exp (-(t ^ 2)⁻¹)` for `t > 0` (`0` for `t ≤ 0`), Cauchy's estimate in `ℂ` yields the uniform derivative bound `‖iteratedDeriv n tychonoffFlatProfile t‖ ≤ n! * √(n!) * 9 ^ n` for all `n : ℕ` and `t : ℝ`. The even and odd infinite-series solutions `tychonoffHeatSolEven` and `tychonoffHeatSolOdd` are jointly `C^∞` on `ℝ × ℝ`, vanish for `t ≤ t'`, solve `∂ₜ u = ν ∂ₓ² u` everywhere, satisfy `∂ₓ tychonoffHeatSolOdd = tychonoffHeatSolEven`, are non-trivial for every `t > t'`, and fail `HasTychonoffGrowthOn` on every slab `[t', T]` with `t' < T`.

**Main declarations**

- `TauCeti.PDE.viscousHeatKernel`, `TauCeti.PDE.viscousHeatCauchyPotential`: viscous heat kernel and Cauchy potential for viscosity `ν`, with `_def`, positivity, unit mass, convolution formula, sup-norm contraction, joint continuity, spatial `C^∞` smoothing, exact PDE `∂ₜ u = ν • Δ u`, and `HasTychonoffGrowthOn`.
- `TauCeti.PDE.eq_viscousHeatCauchyPotential_of_hasTychonoffGrowthOn`, `TauCeti.PDE.eq_viscousHeatCauchyPotential_of_bddOn`, `TauCeti.PDE.vec_eq_viscousHeatCauchyPotential_of_hasTychonoffGrowthOn`: shifted-time viscous Tychonoff uniqueness identifying scalar and vector solutions with the viscous Cauchy potential.
- `TauCeti.PDE.tychonoffFlatProfile`, `TauCeti.PDE.contDiff_tychonoffFlatProfile`, `TauCeti.PDE.norm_iteratedDeriv_tychonoffFlatProfile_le`: the flat Gevrey-2 profile, its smoothness, and its uniform Cauchy derivative bound.
- `TauCeti.PDE.tychonoffHeatSolEven`, `TauCeti.PDE.tychonoffHeatSolOdd`: the classical even and odd 1D Tychonoff null-solution series, with vanishing on `t ≤ t'`, values at `x = 0`, spatial derivative relation `hasDerivAt_tychonoffHeatSolOdd_space`, joint `C^∞` smoothness, and exact 1D viscous heat equations.
- `TauCeti.PDE.not_hasTychonoffGrowthOn_tychonoffHeatSolEven`, `TauCeti.PDE.not_hasTychonoffGrowthOn_tychonoffHeatSolOdd`: sharpness witnesses showing both Tychonoff null solutions violate quadratic-exponential growth on every positive-length slab.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for viscous heat-kernel Cauchy uniqueness and Tychonoff even and odd null-solution non-uniqueness examples for the heat equation. (51 declarations; Widder 1944; Evans 2010; Protter & Weinberger 1984; Il'in, Kalashnikov & Oleinik 1962)

**Sources**: [Cannon & Browder 1984](https://doi.org/10.1017/cbo9781139086967), *The One-Dimensional Heat Equation*; [John 1971](https://doi.org/10.1007/978-1-4615-9966-1), *Partial Differential Equations*; [Widder 1944](https://doi.org/10.1090/s0002-9947-1944-0009795-2), *Positive Temperatures on an Infinite Rod*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Protter & Weinberger 1984](https://doi.org/10.1007/978-1-4612-5282-5), *Maximum Principles in Differential Equations*; [Il'in, Kalashnikov & Oleinik 1962](https://doi.org/10.1070/rm1962v017n03abeh004115), *Linear Equations of the Second Order of Parabolic Type*


### Täcklind Growth Classes and Whole-Space Heat-Equation Uniqueness

`PaperLib.Analysis.ParabolicCauchyRegularity.TychonoffUniqueness.TacklindUniqueness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParabolicCauchyRegularity/TychonoffUniqueness/TacklindUniqueness.lean) · 24 public theorems · 7 definitions · 1,331 lines

This module formalizes Täcklind's sharp integral criterion for uniqueness of the Cauchy problem for the scaled heat equation $\partial_t u = \kappa \Delta u$ ($\kappa > 0$) on $[0, T] \times \mathbb{R}^n$ (Täcklind, *Sur les classes quasianalytiques des solutions des équations aux dérivées partielles du type parabolique*, Nova Acta Regiae Soc. Sci. Upsaliensis (4) 10 (1936), no. 3, 1–57).

**Main declarations**

- `ParabolicPDE.IsTacklindFunction`, `ParabolicPDE.isTacklindFunction_def`, `ParabolicPDE.isTacklindFunction_iff`: Täcklind admissible growth functions and basic criteria (`isTacklindFunction_of_tendsto_integral`, `isTacklindFunction_of_le`, `isTacklindFunction_const`, `isTacklindFunction_linear`, `isTacklindFunction_log_add`, `ParabolicPDE.IsTacklindFunction.div_sum_tendsto_atTop`).
- `ParabolicPDE.HasTacklindGrowthOn`, `ParabolicPDE.hasTacklindGrowthOn_def`, `ParabolicPDE.hasTacklindGrowthOn_iff`: Täcklind growth class on `[0, T] × EuclideanSpace ℝ ι`, linearity closure (`.add`, `.sub`, `.neg`, `.const_mul`), and embedding `ParabolicPDE.HasTychonoffGrowthOn.hasTacklindGrowthOn` of Tychonoff quadratic-exponential growth.
- `ParabolicPDE.eq_zero_of_hasTacklindGrowthOn`, `ParabolicPDE.eq_of_hasTacklindGrowthOn`: Täcklind uniqueness theorems for $\partial_t u = \kappa \Delta u$ ($\kappa > 0$) on `[0, T] × EuclideanSpace ℝ ι`.
- `ParabolicPDE.HasTacklindGrowthOnReal`, `ParabolicPDE.eq_zero_of_hasTacklindGrowthOnReal`, `ParabolicPDE.eq_of_hasTacklindGrowthOnReal`: one-dimensional specializations on `[0, T] × ℝ`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for Tacklind sharp integral growth classes and whole-space Cauchy uniqueness for the scaled heat equation. (24 declarations; Widder 1944; Il'in, Kalashnikov & Oleinik 1962; John 1971)

**Sources**: [Cannon & Browder 1984](https://doi.org/10.1017/cbo9781139086967), *The One-Dimensional Heat Equation*; [Kresin & Maz’ya 2012](https://doi.org/10.1090/surv/183), *Maximum Principles and Sharp Constants for Solutions of Elliptic and Parabolic Systems*; [Widder 1944](https://doi.org/10.1090/s0002-9947-1944-0009795-2), *Positive Temperatures on an Infinite Rod*; [Il'in, Kalashnikov & Oleinik 1962](https://doi.org/10.1070/rm1962v017n03abeh004115), *Linear Equations of the Second Order of Parabolic Type*; [John 1971](https://doi.org/10.1007/978-1-4615-9966-1), *Partial Differential Equations*


### Tychonoff Maximum Principles, Whole-Space Comparison, Uniqueness, and Gaussian Blow-Up

`PaperLib.Analysis.ParabolicCauchyRegularity.TychonoffUniqueness.Uniqueness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParabolicCauchyRegularity/TychonoffUniqueness/Uniqueness.lean) · 30 public theorems · 1 definitions · 732 lines

Building on `PaperLib.Analysis.ParabolicCauchyRegularity.TychonoffUniqueness.Barrier`, this module establishes the short-slab and multi-step whole-space Tychonoff maximum principles, quantitative a priori subsolution and solution bounds, whole-space comparison and Cauchy uniqueness for non-divergence parabolic operators and the heat equation, and the upward-blowing Gaussian heat profile up to its critical blow-up horizon `t = (4 α)⁻¹`.

**Main declarations**

- `TauCeti.PDE.nonpos_of_hasTychonoffUpperBoundOn_short_slab`, `TauCeti.PDE.nonpos_of_hasTychonoffUpperBoundOn`: short-slab and whole-slab Tychonoff maximum principles for `c ≤ 0`.
- `TauCeti.PDE.le_exp_mul_of_hasTychonoffUpperBoundOn`, `TauCeti.PDE.abs_le_exp_mul_of_hasTychonoffGrowthOn`, `TauCeti.PDE.le_of_hasTychonoffUpperBoundOn_sub`: quantitative Tychonoff a priori bounds and whole-space comparison principle.
- `TauCeti.PDE.laplacian_eq_sum_fderiv_fderiv_single`, `TauCeti.PDE.sum_one_mul_fderiv_fderiv_single_eq_laplacian`: coordinate-trace identities identifying the Euclidean Laplacian `Δ` with the identity-matrix second-derivative contraction.
- `TauCeti.PDE.eq_of_hasTychonoffGrowthOn_sub`, `TauCeti.PDE.eq_of_hasTychonoffGrowthOn`, `TauCeti.PDE.eq_of_deriv_sub_laplacian_eq_of_hasTychonoffGrowthOn`, `TauCeti.PDE.eq_of_deriv_eq_laplacian_of_hasTychonoffGrowthOn`: Tychonoff Cauchy uniqueness for general non-divergence parabolic operators and the heat equation.
- `TauCeti.PDE.upwardGaussianHeat`, `TauCeti.PDE.hasDerivAt_upwardGaussianHeat`, `TauCeti.PDE.hasTychonoffGrowthOn_upwardGaussianHeat`, `TauCeti.PDE.eq_upwardGaussianHeat_of_hasTychonoffGrowthOn`, `TauCeti.PDE.not_bddAbove_upwardGaussianHeat`, `TauCeti.PDE.tendsto_upwardGaussianHeat_origin_atTop`, `TauCeti.PDE.tendsto_upwardGaussianHeat_atTop`, `TauCeti.PDE.tendsto_upwardGaussianHeat_atTop_of_ne_zero`: upward-Gaussian heat solution with unbounded Tychonoff growth and finite-time blow-up at `t = (4 α)⁻¹`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for short-slab and multi-step Tychonoff maximum principles, comparison, whole-space uniqueness, and upward Gaussian blow-up profiles. (30 declarations; Widder 1944; Il'in, Kalashnikov & Oleinik 1962; Vázquez 1984; Evans 2010)

**Sources**: [Protter & Weinberger 1984](https://doi.org/10.1007/978-1-4612-5282-5), *Maximum Principles in Differential Equations*; [Cannon & Browder 1984](https://doi.org/10.1017/cbo9781139086967), *The One-Dimensional Heat Equation*; [Widder 1944](https://doi.org/10.1090/s0002-9947-1944-0009795-2), *Positive Temperatures on an Infinite Rod*; [Il'in, Kalashnikov & Oleinik 1962](https://doi.org/10.1070/rm1962v017n03abeh004115), *Linear Equations of the Second Order of Parabolic Type*; [Vázquez 1984](https://doi.org/10.1007/bf01449041), *A Strong Maximum Principle for some quasilinear elliptic equations*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*


### Gelfand-Triple Weak $L^2$ Energy Dissipation and Contraction

`PaperLib.Analysis.ParabolicCauchyRegularity.WeakEnergyDissipation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParabolicCauchyRegularity/WeakEnergyDissipation.lean) · 4 public theorems · 1 definitions · 1,033 lines

Gelfand-triple energy dissipation on `W1p volume ⊤ 2 ↪ Lp ℝ 2` for weak divergence-form parabolic solutions on $(0, T_1) \times \mathbb{R}^d$, yielding both $L^2$ energy dissipation $\|u(t)\|_{L^2} \le \|u_0\|_{L^2}$ and the $L^2$ contraction estimate $\|u(t) - w(t)\|_{L^2} \le \|u_0 - w_0\|_{L^2}$ against any comparison weak solution $w$ in $C((0, T_1); H^1(\mathbb{R}^d))$ with $L^2$ trace $w_0$ at $0^+$.

**Main declarations**

- `TauCeti.PDE.IsWeakParabolicDivSolutionOn.sub`: linearity of weak parabolic solutions.
- `TauCeti.PDE.eLpNorm_two_le_of_isWeakParabolicDivSolutionOn`: Gelfand-triple $L^2$ energy dissipation for weak solutions in $C((0, T_1); H^1(\mathbb{R}^d))$ with $L^2$ trace at $0^+$.
- `TauCeti.PDE.IsRegularParabolicODESolutionOn.eLpNorm_two_le`: $L^2$ energy dissipation `eLpNorm (u t) 2 volume ≤ eLpNorm u₀ 2 volume` for all $t \in [0, T)$.
- `TauCeti.PDE.IsRegularParabolicODESolutionOn.eLpNorm_two_sub_le`: $L^2$ contraction `eLpNorm (u t - w t) 2 volume ≤ eLpNorm (u₀ - w₀) 2 volume` against a comparison weak solution.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for Gelfand-triple weak L^2 energy dissipation and contraction estimates for whole-space divergence-form parabolic equations. (4 declarations; Temam 1997; Roubíček 2012; Brezis 2010)

**Sources**: [Lions & Magenes 1973](https://doi.org/10.1007/978-3-642-65393-3), *Non-Homogeneous Boundary Value Problems and Applications*; [Showalter 2013](https://doi.org/10.1090/surv/049), *Monotone Operators in Banach Space and Nonlinear Partial Differential Equations*; [Temam 1997](https://doi.org/10.1007/978-1-4612-0645-3), *Infinite-Dimensional Dynamical Systems in Mechanics and Physics*; [Roubíček 2012](https://doi.org/10.1007/978-3-0348-0513-1), *Nonlinear Partial Differential Equations with Applications*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*


### Uniqueness of weak divergence-form parabolic solutions on whole space

`PaperLib.Analysis.ParabolicCauchyRegularity.WeakParabolicUniqueness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParabolicCauchyRegularity/WeakParabolicUniqueness.lean) · 8 public theorems · 6 definitions · 1,113 lines

This module establishes the `L²` energy stability and uniqueness theorem for weak divergence-form parabolic solutions `∂ₜ u = ∇ · (A(y(t), ·) ∇ u)` on `(a, b) × ℝ^d` by lifting `H¹(ℝ^d)`-valued solutions to the Gelfand triple `H¹(ℝ^d) ↪ L²(ℝ^d) ↪ H⁻¹(ℝ^d)` (using `H¹₀(ℝ^d) = H¹(ℝ^d)`) and applying `TauCeti.HasWeakLineDerivOn.norm_sq_add_mul_integral_le_of_gelfandDual`.

**Main declarations**

- `TauCeti.PDE.IsWeakParabolicDivSolutionOnIoo`: weak divergence-form parabolic solution on a general open time interval `(a, b) × ℝ^d`.
- `TauCeti.PDE.isWeakParabolicDivSolutionOn_iff_Ioo`: equivalence with `IsWeakParabolicDivSolutionOn T` on `(0, T)`.
- `TauCeti.PDE.IsWeakParabolicDivSolutionOnIoo.mono`, `TauCeti.PDE.IsWeakParabolicDivSolutionOnIoo.shift`: interval restriction and time-translation invariance of weak solutions.
- `TauCeti.PDE.isWeakParabolicDivSolutionOnIoo_zero`, `TauCeti.PDE.not_isWeakParabolicDivSolutionOnIoo_const_one`: positive and negative non-vacuity witnesses for `IsWeakParabolicDivSolutionOnIoo`.
- `TauCeti.PDE.weak_parabolic_unique_on_Ioo`, `TauCeti.PDE.weak_parabolic_unique_on`: uniqueness of weak divergence-form parabolic solutions for a prescribed continuous curve `y` on `(a, b)` and `(0, T)`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for L^2 energy stability and uniqueness for whole-space weak divergence-form parabolic solutions via Gelfand-triple lifting. (8 declarations; Showalter 2013; Roubíček 2012; Evans 2010)

**Sources**: [Lions & Magenes 1973](https://doi.org/10.1007/978-3-642-65393-3), *Non-Homogeneous Boundary Value Problems and Applications*; [Temam 1997](https://doi.org/10.1007/978-1-4612-0645-3), *Infinite-Dimensional Dynamical Systems in Mechanics and Physics*; [Showalter 2013](https://doi.org/10.1090/surv/049), *Monotone Operators in Banach Space and Nonlinear Partial Differential Equations*; [Roubíček 2012](https://doi.org/10.1007/978-3-0348-0513-1), *Nonlinear Partial Differential Equations with Applications*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*


### Exponentially Decaying Classical Parabolic Solver

`PaperLib.Analysis.ParabolicCauchyRegularity.WeightedClassicalSolver` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParabolicCauchyRegularity/WeightedClassicalSolver.lean) · 27 public theorems · 7 definitions · 1,499 lines

Constructs classical $C^{2+\alpha, 1+\alpha/2}$ ($\alpha \in (0, 1)$) solutions with uniform exponential spatial decay $w(t, x) = e^{-c \langle x - x_0 \rangle} v(x, t)$ to the linear divergence-form parabolic equation $\partial_t w = \mathrm{div}_x (A(t, x) \nabla_x w)$ on a closed space-time slab $[0, T_1]$ ($T_1 > 0$) for smooth compactly supported initial data $g \in C_c^\infty(\mathbb{R}^d)$, together with derivative and Sobolev decay estimates, maximum-principle nonnegativity, $L^2$ contraction against weak comparison solutions, uniqueness, and finite-sum linearity.

**Main declarations**

- `PaperLib.Analysis.ParabolicCauchyRegularity.japaneseBracketWeightFirstDeriv`, `PaperLib.Analysis.ParabolicCauchyRegularity.japaneseBracketWeightSecondDeriv`: canonical $C^\alpha(\mathbb{R}^d)$ first and second partial derivative representatives of the exponential weight exponent $\ell(x) = -c \langle x - x_0 \rangle$ for any $\alpha \le 1$.
- `PaperLib.Analysis.ParabolicCauchyRegularity.ckHolderSpaceTwoOfCompactSupport`: embedding of $C_c^\infty(\mathbb{R}^d)$ into `TauCeti.CkHolderSpace 2 α` for any $\alpha \le 1$.
- `PaperLib.Analysis.ParabolicCauchyRegularity.ClassicalExpDecaySolution`: minimal canonical structure for an exponentially decaying classical parabolic solution $w(t, x) = e^{-c \langle x - x_0 \rangle} v(x, t)$ on $[0, T_1]$ with conjugated slab profile $v \in C^{2+\alpha, 1+\alpha/2}$.
- `PaperLib.Analysis.ParabolicCauchyRegularity.ClassicalExpDecaySolution.w`, `PaperLib.Analysis.ParabolicCauchyRegularity.ClassicalExpDecaySolution.decayBound`, `PaperLib.Analysis.ParabolicCauchyRegularity.ClassicalExpDecaySolution.contDiff_two`, `PaperLib.Analysis.ParabolicCauchyRegularity.ClassicalExpDecaySolution.memWholeSpaceSobolevH1`, `PaperLib.Analysis.ParabolicCauchyRegularity.ClassicalExpDecaySolution.memWeightedSpaceL`, `ClassicalExpDecaySolution.isWeakParabolicDivSolutionOn`, `PaperLib.Analysis.ParabolicCauchyRegularity.ClassicalExpDecaySolution.nonneg_of_init_nonneg`: standalone decay bounds, Sobolev/weighted-$L^1$ regularity, weak-solution compatibility, and nonnegativity derived from `ClassicalExpDecaySolution`.
- `PaperLib.Analysis.ParabolicCauchyRegularity.exists_classicalExpDecaySolution_of_coeffs`: constructs a `ClassicalExpDecaySolution` for any $\alpha \in (0, 1)$ from uniformly parabolic `α`-Hölder slab coefficients $(a, b)$ representing $A(t, x)$ and its divergence drift.
- `PaperLib.Analysis.ParabolicCauchyRegularity.ClassicalExpDecaySolution.eLpNorm_two_sub_le`: $L^2$ contraction between any weak solution $u \in C((0, T_1); H^1(\mathbb{R}^d))$ with $L^2$ trace $u_0$ at $0^+$ and a `ClassicalExpDecaySolution` on $(0, T_1)$.
- `PaperLib.Analysis.ParabolicCauchyRegularity.ClassicalExpDecaySolution.eq_linear_sum`, `PaperLib.Analysis.ParabolicCauchyRegularity.ClassicalExpDecaySolution.eq_of_eq_init`, `PaperLib.Analysis.ParabolicCauchyRegularity.ClassicalExpDecaySolution.eq_linear_comb`: finite-sum linearity, weight/exponent-independent uniqueness, and two-term linearity on $[0, T_1] \times \mathbb{R}^d$.

**Literature-linked results**

- *theorem, close match* — Existence, standalone decay/Sobolev/weak-compatibility/nonnegativity theorems, L2 contraction, linearity, and uniqueness for exponentially decaying classical C^(2+α, 1+α/2) parabolic solutions on closed slabs. (27 declarations; Il'in, Kalashnikov & Oleinik 1962; Friedman 1957; Amann 1993)

**Sources**: [Krylov 1996](https://doi.org/10.1090/gsm/012), *Lectures on Elliptic and Parabolic Equations in Hölder Spaces*; [Eidelman & Zhitarashu 1998](https://doi.org/10.1007/978-3-0348-8767-0), *Parabolic Boundary Value Problems*; [Il'in, Kalashnikov & Oleinik 1962](https://doi.org/10.1070/rm1962v017n03abeh004115), *Linear Equations of the Second Order of Parabolic Type*; [Friedman 1957](https://doi.org/10.1215/s0012-7094-57-02450-x), *Classes of solutions of linear systems of partial differential equations of parabolic type*; [Amann 1993](https://doi.org/10.1007/978-3-663-11336-2_1), *Nonhomogeneous Linear and Quasilinear Elliptic and Parabolic Boundary Value Problems*


### Positive-Time Weighted Gradient Smoothing

`PaperLib.Analysis.ParabolicCauchyRegularity.WeightedGradSmoothing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParabolicCauchyRegularity/WeightedGradSmoothing.lean) · 3 public theorems · 0 definitions · 1,402 lines

This module establishes positive-time $L^1_\gamma \to W^{1,1}_\gamma$ gradient smoothing for regular coupled parabolic–ODE solutions via translation-invariant exponential Grönwall bounds, localized Schauder-plus-averaging ultracontractivity, and a peeling partition of unity.

**Main declarations**

- `TauCeti.PDE.japaneseBracket_rpow_le_mul_exp`: polynomial-by-exponential domination for the Japanese bracket.
- `TauCeti.PDE.IsRegularParabolicODESolutionOn.exists_classical_exp_gronwall_of_nonneg`: translation-invariant exponential weight Grönwall estimate for nonnegative classical solutions.
- `TauCeti.PDE.IsRegularParabolicODESolutionOn.exists_classical_weighted_grad_smoothing`: positive-time weighted $L^1_\gamma$ gradient smoothing for `ClassicalExpDecaySolution`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for positive-time weighted L^1 to W^(1,1) gradient smoothing via exponential Gronwall bounds, Schauder ultracontractivity, and peeling partitions. (3 declarations; Simon 1997; Il'in, Kalashnikov & Oleinik 1962; Bellman 1948; Aronson 1967)

**Sources**: [Lieberman 1996](https://doi.org/10.1142/3302), *Second Order Parabolic Differential Equations*; [Lunardi 1995](https://doi.org/10.1007/978-3-0348-0557-5), *Analytic Semigroups and Optimal Regularity in Parabolic Problems*; [Simon 1997](https://doi.org/10.1007/s005260050072), *Schauder estimates by scaling*; [Il'in, Kalashnikov & Oleinik 1962](https://doi.org/10.1070/rm1962v017n03abeh004115), *Linear Equations of the Second Order of Parabolic Type*; [Bellman 1948](https://doi.org/10.1090/s0002-9947-1948-0025667-5), *On the Existence and Boundedness of Solutions of Nonlinear Partial Differential Equations of Parabolic Type*; [Aronson 1967](https://doi.org/10.1090/s0002-9904-1967-11830-5), *Bounds for the fundamental solution of a parabolic equation*


### Weighted $L^2$-Gradient Grönwall Propagation and Full Interior Regularity Assembly

`PaperLib.Analysis.ParabolicCauchyRegularity.WeightedGradientGronwall` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParabolicCauchyRegularity/WeightedGradientGronwall.lean) · 1 public theorems · 0 definitions · 626 lines

Completes the final pillar of `TauCeti.PDE.parabolic_interior_moment_and_gradient_regularity`: passing the compact-set classical weighted $L^2$-gradient Grönwall inequality from `ClassicalGradientGronwall` to arbitrary regular solutions via $C_c^\infty$ weighted $H^1_\gamma$ density (`WeightedSobolevDensity`) and closedness of the whole-space weak gradient operator (`TauCeti.isClosed_weakGradientPMap`), then assembling all three parts of the main interior regularity theorem across both $d = 0$ and $d \ge 1$.

**Main declarations**

- `TauCeti.PDE.parabolic_interior_moment_and_gradient_regularity_proof`: complete proof of $L^1$ mass conservation, $L^2$ energy dissipation, weighted $\mathcal{L}_\gamma$ moment propagation and tempered-weight differentiation, and weighted $L^2$-gradient Grönwall bounds on compact subsets $K \subseteq U$.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for weighted L^2-gradient Gronwall propagation and assembly of interior moment-gradient regularity for coupled parabolic-ODE solutions. (1 declaration; Amann 1993; Bellman 1948; Lions & Magenes 1973; Lieberman 1996)

**Sources**: [Ladyzhenskaya, Solonnikov & Ural'tseva 1968](https://doi.org/10.1090/mmono/023), *Linear and Quasi-linear Equations of Parabolic Type*; [Roubíček 2012](https://doi.org/10.1007/978-3-0348-0513-1), *Nonlinear Partial Differential Equations with Applications*; [Amann 1993](https://doi.org/10.1007/978-3-663-11336-2_1), *Nonhomogeneous Linear and Quasilinear Elliptic and Parabolic Boundary Value Problems*; [Bellman 1948](https://doi.org/10.1090/s0002-9947-1948-0025667-5), *On the Existence and Boundedness of Solutions of Nonlinear Partial Differential Equations of Parabolic Type*; [Lions & Magenes 1973](https://doi.org/10.1007/978-3-642-65393-3), *Non-Homogeneous Boundary Value Problems and Applications*; [Lieberman 1996](https://doi.org/10.1142/3302), *Second Order Parabolic Differential Equations*


### Weighted Moment Persistence, Mass Conservation, and Tempered Continuity

`PaperLib.Analysis.ParabolicCauchyRegularity.WeightedMomentPersistence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParabolicCauchyRegularity/WeightedMomentPersistence.lean) · 10 public theorems · 0 definitions · 1,144 lines

This module proves the density of $C_c^\infty(\mathbb{R}^d)$ in $\mathcal{L}_\gamma(\mathbb{R}^d)$, bridges regular coupled parabolic–ODE solutions into exponentially decaying classical solutions and weighted $L^1_\gamma$ Grönwall estimates, and establishes $L^1$ mass conservation, $\mathcal{L}_\gamma$ moment persistence and continuity on $[0, T)$ (including initial trace continuity at $0^+$), and continuity of tempered moment pairings $t \mapsto \int_{\mathbb{R}^d} \chi(t, v) u(t, v)\,dv$. All results are proved unconditionally under standard Lean axioms.

**Main declarations**

- `TauCeti.PDE.exists_smooth_compactSupport_approx_weightedSpaceL`: density of $C_c^\infty(\mathbb{R}^d)$ in $\mathcal{L}_\gamma(\mathbb{R}^d)$ for all $\gamma \ge 0$.
- `TauCeti.PDE.IsRegularParabolicODESolutionOn.exists_timeDep_diffusion_bounds`: time-dependent diffusion bounds `(Lam, L_t)` and regularity for `t ↦ A (y t)` on `(0, T₁)`.
- `TauCeti.PDE.IsRegularParabolicODESolutionOn.exists_classicalExpDecaySolution`: existence of an exponentially decaying classical solution on `[0, T₁]` for the frozen-ODE parabolic operator with $C_c^\infty$ initial data.
- `TauCeti.PDE.IsRegularParabolicODESolutionOn.exists_classical_weightedL1_gronwall`: uniform weighted $L^1_\gamma$ Grönwall estimate for signed `ClassicalExpDecaySolution`s along the frozen-ODE trajectory.
- `TauCeti.PDE.IsRegularParabolicODESolutionOn.weightedL1_regularity_and_approx`: persistence of $\mathcal{L}_\gamma$ regularity on $[0, T_1)$ and uniform weighted $L^1_\gamma$ error estimate against any `ClassicalExpDecaySolution`.
- `PaperLib.Analysis.ParabolicCauchyRegularity.ClassicalExpDecaySolution.integral_eq_init`: classical mass conservation $\int w(t) = \int g$ on $[0, T_1]$.
- `TauCeti.PDE.IsRegularParabolicODESolutionOn.integral_eq_init`: mass conservation $\int u(t) = \int u_0$ on $[0, T)$.
- `TauCeti.PDE.IsRegularParabolicODESolutionOn.memWeightedSpaceL_on_Ico`: $\mathcal{L}_\gamma$ persistence on $[0, T)$.
- `TauCeti.PDE.IsRegularParabolicODESolutionOn.tendsto_weightedSpaceLENorm_on_Ico`: $\mathcal{L}_\gamma$ continuity on $[0, T)$ (including initial trace continuity at $0^+$).
- `TauCeti.PDE.IsRegularParabolicODESolutionOn.continuousOn_integral_temperedMomentWeight`: continuity of $t \mapsto \int \chi(t, v) u(t, v)\,dv$ on $[0, T)$ for every tempered moment weight $\chi$.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for smooth compactly supported density in weighted moment spaces, coupled parabolic-ODE classical bridges and weighted L^1 Gronwall bounds, L^1 mass conservation, moment persistence, and tempered continuity. (10 declarations; Lions & Magenes 1973; Il'in, Kalashnikov & Oleinik 1962; Ladyzhenskaya, Solonnikov & Ural'tseva 1968)

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Roubíček 2012](https://doi.org/10.1007/978-3-0348-0513-1), *Nonlinear Partial Differential Equations with Applications*; [Lions & Magenes 1973](https://doi.org/10.1007/978-3-642-65393-3), *Non-Homogeneous Boundary Value Problems and Applications*; [Il'in, Kalashnikov & Oleinik 1962](https://doi.org/10.1070/rm1962v017n03abeh004115), *Linear Equations of the Second Order of Parabolic Type*; [Ladyzhenskaya, Solonnikov & Ural'tseva 1968](https://doi.org/10.1090/mmono/023), *Linear and Quasi-linear Equations of Parabolic Type*


### Weighted Moment Spaces, Whole-Space Sobolev $H^1(\mathbb{R}^d)$, and Parabolic Initial Spaces

`PaperLib.Analysis.ParabolicCauchyRegularity.WeightedSobolev` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParabolicCauchyRegularity/WeightedSobolev.lean) · 97 public theorems · 12 definitions · 1,061 lines

Flags: 1 formalization caveat

Functional-analytic spaces for whole-space divergence-form parabolic Cauchy problems and coupled nonlocal parabolic–ODE systems on $\mathbb{R}^d$: the Japanese bracket $\langle v \rangle = \sqrt{1 + \|v\|^2}$, weighted moment spaces $\mathcal{L}_\gamma(\mathbb{R}^d) = L^1_\gamma(\mathbb{R}^d) \cap L^2(\mathbb{R}^d)$, the whole-space Sobolev space $H^1(\mathbb{R}^d)$ built on `TauCeti.HasWeakFDerivOn` and bridged to `TauCeti.W1p`, the parabolic initial space $X_d = \mathcal{L}_1(\mathbb{R}^d) \cap H^1(\mathbb{R}^d)$ with guarded extended and real seminorms, weighted $L^2$ gradient-moment equivalence, $\mathrm{O}(d)$ rotational invariance via unit-sphere transitivity, and radial Gaussian / constant-profile witnesses.

**Main declarations**

- `TauCeti.PDE.japaneseBracket`: Japanese bracket $\langle v \rangle = \sqrt{1 + \|v\|^2}$.
- `TauCeti.PDE.MemWeightedL1`, `TauCeti.PDE.MemWeightedSpaceL`, `TauCeti.PDE.weightedSpaceLENorm`, `TauCeti.PDE.weightedSpaceLNorm`, `TauCeti.PDE.abs_integral_le_weightedSpaceLNorm_one`: weighted $L^1_\gamma \cap L^2$ moment spaces, seminorms, monotonicity, convergence, and first-moment integral bound.
- `TauCeti.PDE.MemWholeSpaceSobolevH1`, `TauCeti.PDE.wholeSpaceWeakGradient`, `TauCeti.PDE.MemWholeSpaceSobolevH1.exists_w1p`, `TauCeti.PDE.memWholeSpaceSobolevH1_w1p_value`: whole-space $H^1(\mathbb{R}^d)$ via `TauCeti.HasWeakFDerivOn`, weak-gradient calculus, and `TauCeti.W1p volume ⊤ 2` bridges.
- `TauCeti.PDE.MemParabolicInitialSpace`, `TauCeti.PDE.parabolicInitialSpaceENorm`, `TauCeti.PDE.parabolicInitialSpaceNorm`, `TauCeti.PDE.memLp_japaneseBracket_rpow_smul_iff`: parabolic initial space $X_d$, seminorm finiteness/triangle inequality/convergence, and weighted $L^2$ gradient-moment equivalence.
- `TauCeti.PDE.IsRotationallyInvariantProfile`, `TauCeti.PDE.isRotationallyInvariantProfile_iff_norm_eq`, `TauCeti.PDE.wholeSpaceGaussian`: $\mathrm{O}(d)$ invariance, norm-radiality equivalence, and Gaussian/constant witnesses.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for Japanese bracket, weighted L^1 moment spaces, whole-space Sobolev space H^1, weak gradients, and parabolic initial spaces. (97 declarations; Evans 2010; Hörmander 2003; Showalter 2013)

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Lions & Magenes 1973](https://doi.org/10.1007/978-3-642-65393-3), *Non-Homogeneous Boundary Value Problems and Applications*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Showalter 2013](https://doi.org/10.1090/surv/049), *Monotone Operators in Banach Space and Nonlinear Partial Differential Equations*


### Smooth Compactly Supported Density in Weighted $H^1_\gamma(\mathbb{R}^d)$

`PaperLib.Analysis.ParabolicCauchyRegularity.WeightedSobolevDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParabolicCauchyRegularity/WeightedSobolevDensity.lean) · 4 public theorems · 0 definitions · 1,078 lines

This module proves that every whole-space Sobolev function $f \in H^1(\mathbb{R}^d)$ with weighted gradient $\langle \cdot \rangle^{\gamma/2} \nabla_w f \in L^2(\mathbb{R}^d; \mathbb{R}^d)$ ($\gamma \ge 0$, $d \ge 1$) can be approximated simultaneously in $L^2(\mathbb{R}^d)$ and in the weighted $L^2$ gradient norm by functions $g_n \in C_c^\infty(\mathbb{R}^d)$.

**Main declarations**

- `TauCeti.PDE.abs_japaneseBracket_sub_le`: $1$-Lipschitz bound for `japaneseBracket`.
- `TauCeti.PDE.tendsto_weighted_eLpNorm_two_normed_convolution_sub`: weighted $L^2$ convergence of normalized bump mollifications.
- `TauCeti.PDE.memLp_two_japaneseBracket_sub_one_mul_of_contDiff`: weighted Hardy inequality for $C^2 \cap L^2$ functions in dimension $d \ge 1$.
- `TauCeti.PDE.exists_smooth_compactSupport_approx_weightedH1`: $C_c^\infty(\mathbb{R}^d)$ density in weighted $H^1_\gamma(\mathbb{R}^d)$.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for simultaneous L^2 and weighted-gradient smooth compactly supported approximation in weighted H^1 spaces on Euclidean space. (4 declarations; Evans 2010; Lions & Magenes 1973; Gilbarg & Trudinger 2001)

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Lions & Magenes 1973](https://doi.org/10.1007/978-3-642-65393-3), *Non-Homogeneous Boundary Value Problems and Applications*; [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*


