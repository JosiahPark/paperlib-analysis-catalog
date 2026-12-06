# Viscosity

Area `PaperLib.Analysis.Viscosity` of DeepMind's PaperLib: 26 modules, 907 public theorems, 120 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ConeComparison` | 25 | Cone Comparison for Infinity-Superharmonic Functions and the Viscosity Convexity Criterion |
| `CrandallIshii` | 6 | The Crandall–Ishii Lemma for Quadratic Coupling |
| `DiscontinuousHJ` | 44 | Discontinuous Hamilton–Jacobi Viscosity Solutions and Bellman DPP Bridges |
| `EllipticComparison` | 55 | Elliptic Viscosity Solutions, Stability, Two-Function Crandall–Ishii, and Comparison Principles |
| `EvolutionComparison` | 32 | Backward Evolutionary Hamilton–Jacobi Viscosity Comparison |
| `GeneralCrandallIshii` | 3 | General Symmetric-Operator Elliptic Crandall–Ishii Lemma |
| `HamiltonJacobi` | 54 | Evolutionary First-Order Hamilton–Jacobi Viscosity Solutions |
| `HamiltonJacobiComparison` | 10 | Finite-Speed Cone Comparison Principle for Hamilton–Jacobi Viscosity Solutions |
| `ImplicitFormula` | 38 | Evolutive Hamilton--Jacobi Cauchy Solutions and the Implicit Formula |
| `LinearDistributional` | 18 | Ishii's Theorem: Linear Elliptic Viscosity Subsolutions Are Distributional Subsolutions |
| `LocalCrandallIshii` | 7 | Local-Compactness Parabolic Crandall–Ishii Theorem Under Condition (8.5) |
| `NonautonomousHamiltonJacobi` | 32 | Non-Autonomous Forward and Backward Evolutionary Hamilton–Jacobi Viscosity Solutions |
| `NormalizedPLaplacian/Jet` | 80 | Normalized $p$-Laplace Jet Symbols, Extremal Eigenvalues, and Differential Operators |
| `NormalizedPLaplacian/Viscosity` | 58 | Viscosity Solutions, Armstrong–Smart Equivalence, and Boundary Conditions for $\Delta_p^N$ |
| `ObstacleComparison` | 7 | Comparison Principles and Uniqueness for Obstacle Hamilton–Jacobi Equations |
| `ObstacleHJB` | 34 | Signed Distance Functions and Obstacle Hamilton–Jacobi Viscosity Solutions |
| `OrderedEigenvalue` | 73 | Ordered Eigenvalue Operators, Rank-One Spectra, Radial $C^2$ Calculus, and Truncated Laplacians |
| `ParabolicCrandallIshii` | 3 | Parabolic Crandall–Ishii Theorem on Sums and Radial Specialization |
| `ParabolicSemijet` | 56 | Parabolic Second-Order Semijets and Their Closures |
| `ParabolicTimeJet` | 6 | Uniform Local Temporal Slope Bounds and `δ`-Step Parabolic Crandall–Ishii Estimate |
| `Perron` | 9 | Perron's Method for Elliptic Viscosity Solutions |
| `SemicontinuousCrandallIshii` | 11 | Semicontinuous Crandall–Ishii Lemma for Quadratic Coupling |
| `Semijet` | 77 | Second-Order Semijets, Touching Test Functions, Stability, and Monotone Change of Variable |
| `StationaryHJ` | 79 | Stationary and Backward-Time First-Order Hamilton–Jacobi Viscosity Solutions |
| `StationaryHJExt` | 58 | Stationary First-Order Hamilton–Jacobi Viscosity Solutions |
| `SupConvolution` | 32 | Sup-Convolution, Inf-Convolution, Semiconvexity, and Jensen's Lemma |

### Cone Comparison for Infinity-Superharmonic Functions and the Viscosity Convexity Criterion

`PaperLib.Analysis.Viscosity.ConeComparison` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Viscosity/ConeComparison.lean) · 25 public theorems · 2 definitions · 877 lines

This module develops two canonical reusable geometric theorems in second-order viscosity PDE theory on finite-dimensional real inner product spaces:

1. **Downward-cone comparison and interior gradient bound**: viscosity $\infty$-superharmonicity `TauCeti.PDE.IsInftySuperharmonicOn`, comparison with downward radial cones on balls `TauCeti.PDE.le_of_isInftySuperharmonicOn_ball_cone`, and the Crandall–Evans–Gariepy interior pointwise gradient estimate `TauCeti.PDE.norm_gradient_le_div_of_isInftySuperharmonicOn_ball` (together with its unit-ball form in $\eta = 1 - \|x_0\|^2$).
2. **Viscosity convexity criterion**: viscosity convexity `TauCeti.PDE.IsViscosityConvexOn`, the equivalence `ConvexOn ℝ Ω v ↔ IsViscosityConvexOn Ω v` for continuous functions on open convex sets in finite dimensions (`TauCeti.PDE.convexOn_of_isViscosityConvexOn`, `TauCeti.PDE.convexOn_iff_isViscosityConvexOn`), automatic local Lipschitz regularity `TauCeti.PDE.locallyLipschitzOn_of_isViscosityConvexOn`, and the Euclidean smallest-eigenvalue bridge `TauCeti.PDE.minEigenvalue_hessianMatrix_nonneg_iff` and `TauCeti.PDE.convexOn_of_viscosity_minEigenvalue_nonneg`.

**Main declarations**

- `IsInftySuperharmonicOn`, `isInftySuperharmonicOn_def`, `isInftySuperharmonicOn_iff`, `IsInftySuperharmonicOn.mono`, `IsInftySuperharmonicOn.add_const`, `IsInftySuperharmonicOn.const_smul_of_pos`, `isInftySuperharmonicOn_const`, `IsInftySuperharmonicOn.const_smul`, `isInftySuperharmonicOn_of_contDiffOn`, `isInftySuperharmonicOn_neg_norm_sq`, `not_isInftySuperharmonicOn_norm_sq`.
- `le_of_isInftySuperharmonicOn_ball_cone`, `norm_gradient_le_div_of_isInftySuperharmonicOn_ball`, `norm_gradient_le_two_mul_div_eta_of_isInftySuperharmonicOn_unitBall`.
- `IsViscosityConvexOn`, `isViscosityConvexOn_def`, `isViscosityConvexOn_iff`, `IsViscosityConvexOn.mono`, `IsViscosityConvexOn.sub_affine`, `isViscosityConvexOn_of_convexOn`, `isViscosityConvexOn_norm_sq`, `not_isViscosityConvexOn_neg_norm_sq`.
- `convexOn_of_isViscosityConvexOn`, `convexOn_iff_isViscosityConvexOn`, `locallyLipschitzOn_of_isViscosityConvexOn`, `minEigenvalue_hessianMatrix_nonneg_iff`, `convexOn_of_viscosity_minEigenvalue_nonneg`.

**Literature-linked results**

- *theorem, exact match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.Viscosity.ConeComparison: comparison with cones characterization for infinity-superharmonic and infinity-harmonic functions. (25 declarations; Barron, Evans & Jensen 2007; Juutinen, Lindqvist & Manfredi 2001; Armstrong & Smart 2012)

**Sources**: [Caffarelli & Cabré 1995](https://doi.org/10.1090/coll/043), *Fully Nonlinear Elliptic Equations*; [Bardi & Capuzzo-Dolcetta 1997](https://doi.org/10.1007/978-0-8176-4755-1), *Optimal Control and Viscosity Solutions of Hamilton-Jacobi-Bellman Equations*; [Barron, Evans & Jensen 2007](https://doi.org/10.1090/s0002-9947-07-04338-3), *The infinity Laplacian, Aronsson's equation and their generalizations*; [Juutinen, Lindqvist & Manfredi 2001](https://doi.org/10.1137/s0036141000372179), *On the Equivalence of Viscosity Solutions and Weak Solutions for a Quasi-Linear Equation*; [Armstrong & Smart 2012](https://doi.org/10.1090/s0002-9947-2011-05289-x), *A finite difference approach to the infinity Laplace equation and tug-of-war games*


### The Crandall–Ishii Lemma for Quadratic Coupling

`PaperLib.Analysis.Viscosity.CrandallIshii` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Viscosity/CrandallIshii.lean) · 6 public theorems · 0 definitions · 1,249 lines

The Crandall–Ishii theorem on sums of second-order semijets for the canonical quadratic doubling coupling $\frac{1}{2\varepsilon}\|x - y\|^2$ on finite-dimensional real inner product spaces.

**Main declarations**

- `TauCeti.PDE.crandall_ishii_quadratic`: the Crandall–Ishii lemma on closed balls inside an open set $\Omega \subseteq E$, producing symmetric operators $X, Y \in \mathcal{L}(E)$ with $(\varepsilon^{-1}(x_0 - y_0), X) \in \overline{J}^{2,+}_\Omega u(x_0)$, $(\varepsilon^{-1}(x_0 - y_0), Y) \in \overline{J}^{2,-}_\Omega v(y_0)$, and the two-sided quadratic form estimate $-\frac{3}{\varepsilon}(\|v\|^2 + \|w\|^2) \le \langle X v, v\rangle - \langle Y w, w\rangle \le \frac{3}{\varepsilon}\|v - w\|^2$.
- `TauCeti.PDE.crandall_ishii_quadratic_of_isLocalMaxOn`: the equivalent formulation assuming `IsLocalMaxOn` on $\Omega \times \Omega$.
- `TauCeti.PDE.crandall_ishii_loewner` and `TauCeti.PDE.crandall_ishii_loewner_of_isLocalMaxOn`: the Loewner-order corollary $\langle X v, v\rangle \le \langle Y v, v\rangle$ for all $v \in E$.
- `TauCeti.PDE.crandall_ishii_quadratic_opNorm`: explicit operator-norm bounds $\|X\| \le 3 / \varepsilon$ and $\|Y\| \le 3 / \varepsilon$ alongside the Loewner comparison and closed-semijet membership.
- `TauCeti.PDE.witness_crandall_ishii_real`: non-vacuity witness on $\mathbb{R}$.

**Literature-linked results**

- *theorem, exact match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.Viscosity.CrandallIshii: the elliptic Crandall-Ishii theorem on sums of second-order semijets for quadratic test coupling. (6 declarations; Crandall, Ishii & Lions 1992; Ishii & Lions 1990; Jensen 1988)

**Sources**: [Bardi & Capuzzo-Dolcetta 1997](https://doi.org/10.1007/978-0-8176-4755-1), *Optimal Control and Viscosity Solutions of Hamilton-Jacobi-Bellman Equations*; [Fleming & Soner 2006](https://doi.org/10.1007/0-387-31071-1), *Controlled Markov Processes and Viscosity Solutions*; [Crandall, Ishii & Lions 1992](https://doi.org/10.1090/s0273-0979-1992-00266-5), *User’s guide to viscosity solutions of second order partial differential equations*; [Ishii & Lions 1990](https://doi.org/10.1016/0022-0396(90)90068-z), *Viscosity solutions of fully nonlinear second-order elliptic partial differential equations*; [Jensen 1988](https://doi.org/10.1007/bf00281780), *The maximum principle for viscosity solutions of fully nonlinear second order partial differential equations*


### Discontinuous Hamilton–Jacobi Viscosity Solutions and Bellman DPP Bridges

`PaperLib.Analysis.Viscosity.DiscontinuousHJ` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Viscosity/DiscontinuousHJ.lean) · 44 public theorems · 11 definitions · 1,325 lines

Flags: 2 formalization caveats

Junk-free semicontinuous envelopes via extended-real (`EReal`) filter limits, discontinuous stationary and backward-time Hamilton–Jacobi viscosity solutions in the sense of Bardi–Capuzzo-Dolcetta and Crandall–Lions, general optimal-control Bellman Hamiltonians with dynamic-programming sub-optimality and super-optimality bridges, and a genuinely discontinuous step solution witness on `EuclideanSpace ℝ (Fin 1)`:

1. **Semicontinuous envelopes** (`IsLocallyBoundedOn`, `uscEnvelopeERealOn`, `lscEnvelopeERealOn`, `uscEnvelopeOn`, `lscEnvelopeOn`) with negation duality, local filter congruence, open-restriction invariance, pointwise sandwich bounds, semicontinuity, and consistency at points of continuity.
2. **Discontinuous viscosity solutions** (`IsDiscontinuousStationaryHJSolutionOn`, `IsDiscontinuousBackwardHJSolutionOnSet`, `IsDiscontinuousBackwardHJSolutionOn`), collapsing to ordinary viscosity solutions under `ContinuousOn` and satisfying open-subdomain monotonicity and open-union gluing.
3. **Optimal-control Bellman Hamiltonian and dynamic-programming bridges** (`bellmanHamiltonian`, `neg_bellmanHamiltonian`, `isBackwardHJSubsolutionOnSet_of_suboptimality`, `isStationaryHJSubsolutionOn_of_suboptimality`, `isBackwardHJSupersolutionOnSet_of_superoptimality`, `isStationaryHJSupersolutionOn_of_superoptimality`).
4. **Genuinely discontinuous step witness** on `EuclideanSpace ℝ (Fin 1)` (`stepWitnessFin1`, `not_continuous_stepWitness_fin1`, `isDiscontinuousBackwardHJSolutionOn_step_fin1`).

**Main declarations**

- `Viscosity.IsLocallyBoundedOn`, `Viscosity.uscEnvelopeERealOn`, `Viscosity.lscEnvelopeERealOn`, `Viscosity.uscEnvelopeOn`, `Viscosity.lscEnvelopeOn`.
- `Viscosity.IsDiscontinuousStationaryHJSolutionOn`, `Viscosity.IsDiscontinuousBackwardHJSolutionOnSet`, `Viscosity.IsDiscontinuousBackwardHJSolutionOn`, `Viscosity.isDiscontinuousStationaryHJSolutionOn_iff_of_continuousOn`, `Viscosity.isDiscontinuousBackwardHJSolutionOnSet_iff_of_continuousOn`, `Viscosity.IsDiscontinuousStationaryHJSolutionOn.union`, `Viscosity.IsDiscontinuousBackwardHJSolutionOnSet.union`.
- `Viscosity.bellmanHamiltonian`, `Viscosity.neg_bellmanHamiltonian`, `Viscosity.isBackwardHJSubsolutionOnSet_of_suboptimality`, `Viscosity.isStationaryHJSubsolutionOn_of_suboptimality`, `Viscosity.isBackwardHJSupersolutionOnSet_of_superoptimality`, `Viscosity.isStationaryHJSupersolutionOn_of_superoptimality`.
- `Viscosity.stepWitnessFin1`, `Viscosity.not_continuous_stepWitness_fin1`, `Viscosity.isDiscontinuousBackwardHJSolutionOn_step_fin1`.

**Literature-linked results**

- *theorem, close match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.Viscosity.DiscontinuousHJ: discontinuous Hamilton-Jacobi viscosity solutions via extended-real semicontinuous envelopes and Bellman comparison. (44 declarations; Ishii 1987; Barron & Jensen 1991; Crandall, Ishii & Lions 1992)

**Sources**: [Bardi & Capuzzo-Dolcetta 1997](https://doi.org/10.1007/978-0-8176-4755-1), *Optimal Control and Viscosity Solutions of Hamilton-Jacobi-Bellman Equations*; [Cannarsa & Sinestrari 2004](https://doi.org/10.1007/b138356), *Semiconcave Functions, Hamilton—Jacobi Equations, and Optimal Control*; [Ishii 1987](https://doi.org/10.1215/s0012-7094-87-05521-9), *Perron’s method for Hamilton-Jacobi equations*; [Barron & Jensen 1991](https://doi.org/10.1090/s0002-9939-1991-1076572-8), *Optimal control and semicontinuous viscosity solutions*; [Crandall, Ishii & Lions 1992](https://doi.org/10.1090/s0273-0979-1992-00266-5), *User’s guide to viscosity solutions of second order partial differential equations*


### Elliptic Viscosity Solutions, Stability, Two-Function Crandall–Ishii, and Comparison Principles

`PaperLib.Analysis.Viscosity.EllipticComparison` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Viscosity/EllipticComparison.lean) · 55 public theorems · 4 definitions · 1,479 lines

Core viscosity solution theory for second-order degenerate elliptic PDEs $F(x, u(x), \nabla u(x), D^2 u(x)) = 0$ on real Hilbert spaces and Euclidean spaces.

**Main declarations**

- `Viscosity.IsSubsolutionOn`, `Viscosity.IsSupersolutionOn`, `Viscosity.IsSolutionOn`, `Viscosity.tfae_isSubsolutionOn`, `Viscosity.tfae_isSupersolutionOn`, `Viscosity.isSubsolutionOn_iff_classical`, `Viscosity.isSupersolutionOn_iff_classical`, `Viscosity.isSolutionOn_iff_classical`, scaling, translation, and isometry invariance.
- `Viscosity.isSubsolutionOn_uscEnvelope_sSup`, `Viscosity.isSubsolutionOn_sSup_of_usc`, `Viscosity.isSupersolutionOn_lscEnvelope_sInf`, `Viscosity.isSupersolutionOn_sInf_of_lsc`, `Viscosity.isSubsolutionOn_max`, `Viscosity.isSupersolutionOn_min`.
- `Viscosity.isSubsolutionOn_of_tendstoLocallyUniformlyOn`, `Viscosity.isSupersolutionOn_of_tendstoLocallyUniformlyOn`, `Viscosity.isSolutionOn_of_tendstoLocallyUniformlyOn`, and `*_proper` variants.
- `Viscosity.mem_upperSemijet_of_mem_ellipticSuperjet`, `Viscosity.mem_closedUpperSemijet_of_mem_ellipticSuperjetClosure`, `Viscosity.mem_closedLowerSemijet_of_mem_ellipticSubjetClosure`, `Viscosity.crandallIshii_two_usc`, `Viscosity.crandallIshii_quadratic_usc_lsc`.
- `Viscosity.comparison_of_proper_elliptic`, `Viscosity.comparison_of_strict_subsolution`, `Viscosity.le_of_strict_classical_supersolution`, `Viscosity.ge_of_strict_classical_subsolution`.

**Literature-linked results**

- *theorem, exact match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.Viscosity.EllipticComparison: degenerate elliptic viscosity solutions, Barles-Perthame stability, and Crandall-Ishii comparison uniqueness. (55 declarations; Crandall, Ishii & Lions 1992; Ishii & Lions 1990; Ishii 1989; Jensen 1988)

**Sources**: [Caffarelli & Cabré 1995](https://doi.org/10.1090/coll/043), *Fully Nonlinear Elliptic Equations*; [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Crandall, Ishii & Lions 1992](https://doi.org/10.1090/s0273-0979-1992-00266-5), *User’s guide to viscosity solutions of second order partial differential equations*; [Ishii & Lions 1990](https://doi.org/10.1016/0022-0396(90)90068-z), *Viscosity solutions of fully nonlinear second-order elliptic partial differential equations*; [Ishii 1989](https://doi.org/10.1002/cpa.3160420103), *On uniqueness and existence of viscosity solutions of fully nonlinear second-order elliptic PDE's*; [Jensen 1988](https://doi.org/10.1007/bf00281780), *The maximum principle for viscosity solutions of fully nonlinear second order partial differential equations*


### Backward Evolutionary Hamilton–Jacobi Viscosity Comparison

`PaperLib.Analysis.Viscosity.EvolutionComparison` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Viscosity/EvolutionComparison.lean) · 32 public theorems · 5 definitions · 1,445 lines

Foundational theory of viscosity subsolutions, supersolutions, and solutions for backward evolutionary first-order Hamilton–Jacobi equations $\partial_t u + H(t, x, \nabla_x u) = 0$ on space-time domains $I \times \Omega \subseteq \mathbb{R} \times E$, together with coordinate-change invariance and bounded-domain viscosity comparison principles:

1. Viscosity subsolutions, supersolutions, and solutions (`IsBackwardEvolutiveHJSubsolutionOn`, `IsBackwardEvolutiveHJSupersolutionOn`, `IsBackwardEvolutiveHJSolutionOn`) with `_def`, `@[simp, grind =]` `_iff`, negation duality, open-subdomain monotonicity, and congruence.
2. Classical $C^1$ characterization on open space-time domains (`isBackwardEvolutiveHJSolutionOn_iff_classical`, `isBackwardEvolutiveHJSolutionOn_time_independent_iff_classical`).
3. Coordinate-change and $C^1$-diffeomorphism pullback invariance (`gradient_comp_eq_adjoint_fderiv`, `isBackwardEvolutiveHJSolutionOn_comp_classical`, `isBackwardEvolutiveHJSolutionOn_comp_of_diffeo`, `isBackwardEvolutiveHJSolutionOn_comp_of_diffeo_of_hamEq`).
4. Parabolic boundary (`parabolicBoundary`) and bounded-domain viscosity comparison principles via variable doubling when the subsolution Hamiltonian (`backwardEvolutiveHJ_comparison_stateIndep_left`) or supersolution Hamiltonian (`backwardEvolutiveHJ_comparison_stateIndep_right`) is state-independent and continuous.
5. Concrete non-vacuity and sharpness witnesses on `EuclideanSpace ℝ (Fin 1)`.

**Main declarations**

- `Viscosity.IsBackwardEvolutiveHJSubsolutionOn`, `Viscosity.IsBackwardEvolutiveHJSupersolutionOn`, `Viscosity.IsBackwardEvolutiveHJSolutionOn`.
- `Viscosity.isBackwardEvolutiveHJSolutionOn_iff_classical`, `Viscosity.isBackwardEvolutiveHJSolutionOn_time_independent_iff_classical`.
- `Viscosity.gradient_comp_eq_adjoint_fderiv`, `Viscosity.isBackwardEvolutiveHJSolutionOn_comp_classical`, `Viscosity.isBackwardEvolutiveHJSolutionOn_comp_of_diffeo`, `Viscosity.isBackwardEvolutiveHJSolutionOn_comp_of_diffeo_of_hamEq`.
- `Viscosity.parabolicBoundary`, `Viscosity.backwardEvolutiveHJ_comparison_stateIndep_left`, `Viscosity.backwardEvolutiveHJ_comparison_stateIndep_right`.
- `Viscosity.isBackwardEvolutiveHJSolutionOn_timeQuad_fin1`, `Viscosity.exists_backwardEvolutiveHJ_comparison_fin1`, `Viscosity.not_backwardEvolutiveHJ_comparison_without_boundary_fin1`.

**Literature-linked results**

- *theorem, exact match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.Viscosity.EvolutionComparison: backward evolutionary first-order Hamilton-Jacobi viscosity subsolutions, supersolutions, and comparison principles. (32 declarations; Crandall & Lions 1983; Crandall, Evans & Lions 1984; Souganidis 1985)

**Sources**: [Fleming & Soner 2006](https://doi.org/10.1007/0-387-31071-1), *Controlled Markov Processes and Viscosity Solutions*; [Bardi & Capuzzo-Dolcetta 1997](https://doi.org/10.1007/978-0-8176-4755-1), *Optimal Control and Viscosity Solutions of Hamilton-Jacobi-Bellman Equations*; [Crandall & Lions 1983](https://doi.org/10.1090/s0002-9947-1983-0690039-8), *Viscosity Solutions of Hamilton-Jacobi Equations*; [Crandall, Evans & Lions 1984](https://doi.org/10.1090/s0002-9947-1984-0732102-x), *Some properties of viscosity solutions of Hamilton-Jacobi equations*; [Souganidis 1985](https://doi.org/10.1016/0022-0396(85)90136-6), *Approximation schemes for viscosity solutions of Hamilton-Jacobi equations*


### General Symmetric-Operator Elliptic Crandall–Ishii Lemma

`PaperLib.Analysis.Viscosity.GeneralCrandallIshii` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Viscosity/GeneralCrandallIshii.lean) · 3 public theorems · 0 definitions · 818 lines

The general symmetric-operator elliptic Crandall–Ishii lemma on finite-dimensional real inner product spaces, producing limiting second-order semijets for continuous functions coupled by an arbitrary symmetric quadratic form `A` on `WithLp 2 (H × H)`.

**Main declarations**

- `TauCeti.PDE.opNorm_le_of_isSymmetric_quad`: polarization bound `‖T‖ ≤ M` for a symmetric continuous linear operator `T` with `|⟪T v, v⟫_ℝ| ≤ M * ‖v‖ ^ 2`.
- `TauCeti.PDE.crandall_ishii_general`: general symmetric-operator elliptic Crandall–Ishii lemma on any finite-dimensional real inner product space `H`.
- `TauCeti.PDE.witness_crandall_ishii_general_euclidean`: non-vacuity witness on `EuclideanSpace ℝ (Fin 2)`.

**Literature-linked results**

- *theorem, exact match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.Viscosity.GeneralCrandallIshii: the general symmetric-operator elliptic Crandall-Ishii theorem on sums of second-order semijets. (3 declarations; Crandall, Ishii & Lions 1992; Ishii 1989; Jensen 1988)

**Sources**: [Fleming & Soner 2006](https://doi.org/10.1007/0-387-31071-1), *Controlled Markov Processes and Viscosity Solutions*; [Caffarelli & Cabré 1995](https://doi.org/10.1090/coll/043), *Fully Nonlinear Elliptic Equations*; [Crandall, Ishii & Lions 1992](https://doi.org/10.1090/s0273-0979-1992-00266-5), *User’s guide to viscosity solutions of second order partial differential equations*; [Ishii 1989](https://doi.org/10.1002/cpa.3160420103), *On uniqueness and existence of viscosity solutions of fully nonlinear second-order elliptic PDE's*; [Jensen 1988](https://doi.org/10.1007/bf00281780), *The maximum principle for viscosity solutions of fully nonlinear second order partial differential equations*


### Evolutionary First-Order Hamilton–Jacobi Viscosity Solutions

`PaperLib.Analysis.Viscosity.HamiltonJacobi` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Viscosity/HamiltonJacobi.lean) · 54 public theorems · 7 definitions · 1,187 lines

Foundational theory of viscosity subsolutions, supersolutions, and solutions for evolutionary first-order Hamilton–Jacobi equations $\partial_t u + H(x, \nabla_x u) = 0$ on space-time domains $I \times \Omega \subseteq \mathbb{R} \times E$:

1. Space-time touching and strict touching predicates (`TouchesEvoFromAboveOn`, `TouchesEvoFromBelowOn`, `StrictTouchesEvoFromAboveOn`, `StrictTouchesEvoFromBelowOn`) with `_def`, `@[simp, grind =]` `_iff`, punctured-neighborhood characterizations, negation duality, subdomain monotonicity, and bridges to `TauCeti.PDE.TouchesFromAboveOn` / `TauCeti.PDE.TouchesFromBelowOn`.
2. Evolutionary first-order Hamilton–Jacobi viscosity subsolutions, supersolutions, and solutions (`IsEvolutiveHJSubsolutionOn`, `IsEvolutiveHJSupersolutionOn`, `IsEvolutiveHJSolutionOn`) with `_def`, `_iff`, open-subdomain monotonicity, function and Hamiltonian congruence, negation duality, strict-touching equivalence, and classical $C^1$ equivalence on open space-time domains.
3. Space-time Crandall–Lions stability, compact-fiber perturbed test function lemmas for homogenization / WKB limits (`exists_localMax_perturbed_of_tendstoLocallyUniformlyOn`, `exists_localMin_perturbed_of_tendstoLocallyUniformlyOn`), and stability of evolutionary Hamilton–Jacobi viscosity solutions under locally uniform convergence of solutions and Hamiltonians (`isEvolutiveHJSolutionOn_of_tendstoLocallyUniformlyOn`).
4. Positive and negative non-vacuity witnesses on `EuclideanSpace ℝ (Fin 1)`.

**Main declarations**

- `TauCeti.PDE.TouchesEvoFromAboveOn`, `TauCeti.PDE.TouchesEvoFromBelowOn`, `TauCeti.PDE.StrictTouchesEvoFromAboveOn`, `TauCeti.PDE.StrictTouchesEvoFromBelowOn`.
- `TauCeti.PDE.IsEvolutiveHJSubsolutionOn`, `TauCeti.PDE.IsEvolutiveHJSupersolutionOn`, `TauCeti.PDE.IsEvolutiveHJSolutionOn`, `TauCeti.PDE.isEvolutiveHJSubsolutionOn_iff_strict`, `TauCeti.PDE.isEvolutiveHJSupersolutionOn_iff_strict`, `TauCeti.PDE.isEvolutiveHJSolutionOn_iff_classical`.
- `TauCeti.PDE.exists_touchesEvoFromAboveOn_of_tendstoLocallyUniformlyOn`, `TauCeti.PDE.exists_touchesEvoFromBelowOn_of_tendstoLocallyUniformlyOn`, `TauCeti.PDE.exists_localMax_perturbed_of_tendstoLocallyUniformlyOn`, `TauCeti.PDE.exists_localMin_perturbed_of_tendstoLocallyUniformlyOn`, `TauCeti.PDE.isEvolutiveHJSolutionOn_of_tendstoLocallyUniformlyOn`.
- `TauCeti.PDE.exists_isEvolutiveHJSolutionOn_fin1`, `TauCeti.PDE.not_isEvolutiveHJSolutionOn_zero_fin1`.

**Literature-linked results**

- *theorem, exact match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.Viscosity.HamiltonJacobi: evolutionary first-order Hamilton-Jacobi viscosity solutions, touching test functions, and finite-speed comparison. (54 declarations; Crandall & Lions 1983; Crandall, Evans & Lions 1984; Crandall, Ishii & Lions 1992)

**Sources**: [Bardi & Capuzzo-Dolcetta 1997](https://doi.org/10.1007/978-0-8176-4755-1), *Optimal Control and Viscosity Solutions of Hamilton-Jacobi-Bellman Equations*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Crandall & Lions 1983](https://doi.org/10.1090/s0002-9947-1983-0690039-8), *Viscosity Solutions of Hamilton-Jacobi Equations*; [Crandall, Evans & Lions 1984](https://doi.org/10.1090/s0002-9947-1984-0732102-x), *Some properties of viscosity solutions of Hamilton-Jacobi equations*; [Crandall, Ishii & Lions 1992](https://doi.org/10.1090/s0273-0979-1992-00266-5), *User’s guide to viscosity solutions of second order partial differential equations*


### Finite-Speed Cone Comparison Principle for Hamilton–Jacobi Viscosity Solutions

`PaperLib.Analysis.Viscosity.HamiltonJacobiComparison` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Viscosity/HamiltonJacobiComparison.lean) · 10 public theorems · 3 definitions · 1,448 lines

Finite-speed cone comparison principles and global uniqueness theorems for non-autonomous backward-in-time and forward evolutionary first-order Hamilton–Jacobi equations on $[t_0, T] \times \Omega \subseteq \mathbb{R} \times E$:

1. Smooth cone weight and singular cone barrier estimates on normed and real Hilbert spaces (`coneWeight`, `coneBarrier`, with derivative, gradient, and Lipschitz controls).
2. Finite-speed cone comparison (`le_on_cone_of_isBackwardHJSubsolutionOn`) and cone uniqueness (`eq_on_cone_of_isBackwardHJSolutionOn`) on $[t_0, T] \times \overline{B}(x_1, C(T-t_1)+\rho)$ via two-time, two-space variable doubling without growth hypotheses on $u, v$ or time-Lipschitz assumptions on $F$, together with global backward comparison and uniqueness (`le_of_isBackwardHJSubsolutionOn`, `eq_of_isBackwardHJSolutionOn`) and forward evolutionary counterparts via time reversal (`le_on_cone_of_isNonautEvolutiveHJSubsolutionOn`, `le_of_isNonautEvolutiveHJSubsolutionOn`, `eq_of_isNonautEvolutiveHJSolutionOn`).
3. Positive and negative/sharpness witnesses on `EuclideanSpace ℝ (Fin 1)` (`exists_le_backwardHJSolutionOn_fin1`, `not_le_backwardHJSolutionOn_of_terminal_violation_fin1`, `not_le_backwardHJSolutionOn_of_speed_violation_fin1`).

**Main declarations**

- `TauCeti.PDE.le_on_cone_of_isBackwardHJSubsolutionOn`, `TauCeti.PDE.le_of_isBackwardHJSubsolutionOn`, `TauCeti.PDE.eq_on_cone_of_isBackwardHJSolutionOn`, `TauCeti.PDE.eq_of_isBackwardHJSolutionOn`.
- `TauCeti.PDE.le_on_cone_of_isNonautEvolutiveHJSubsolutionOn`, `TauCeti.PDE.le_of_isNonautEvolutiveHJSubsolutionOn`, `TauCeti.PDE.eq_of_isNonautEvolutiveHJSolutionOn`.
- `TauCeti.PDE.exists_le_backwardHJSolutionOn_fin1`, `TauCeti.PDE.not_le_backwardHJSolutionOn_of_terminal_violation_fin1`, `TauCeti.PDE.not_le_backwardHJSolutionOn_of_speed_violation_fin1`.

**Literature-linked results**

- *theorem, exact match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.Viscosity.HamiltonJacobiComparison: finite-speed backward-cone comparison principles and global uniqueness for evolutionary Hamilton-Jacobi equations. (10 declarations; Crandall & Lions 1983; Crandall, Evans & Lions 1984)

**Sources**: [Cannarsa & Sinestrari 2004](https://doi.org/10.1007/b138356), *Semiconcave Functions, Hamilton—Jacobi Equations, and Optimal Control*; [Bardi & Capuzzo-Dolcetta 1997](https://doi.org/10.1007/978-0-8176-4755-1), *Optimal Control and Viscosity Solutions of Hamilton-Jacobi-Bellman Equations*; [Crandall & Lions 1983](https://doi.org/10.1090/s0002-9947-1983-0690039-8), *Viscosity Solutions of Hamilton-Jacobi Equations*; [Crandall, Evans & Lions 1984](https://doi.org/10.1090/s0002-9947-1984-0732102-x), *Some properties of viscosity solutions of Hamilton-Jacobi equations*


### Evolutive Hamilton--Jacobi Cauchy Solutions and the Implicit Formula

`PaperLib.Analysis.Viscosity.ImplicitFormula` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Viscosity/ImplicitFormula.lean) · 38 public theorems · 6 definitions · 1,340 lines

Flags: states conjecture(s)

Domain-level Cauchy viscosity solution predicates (`PDE.IsEvolutiveHJCauchySolutionOn`, `PDE.IsEvolutiveHJCauchySolution`), the Hopf--Lax Cauchy extension (`PDE.hopfLaxCauchy`), the implicit Hamilton--Jacobi solution residual (`PDE.implicitHJResidual`, `PDE.SatisfiesImplicitHJFormula`), unconditional superlinear Hopf--Lax existence, continuity, initial-value convergence, and Rademacher almost-everywhere implicit representation theorems, plus the conditional hypothesis `PDE.ImplicitFormulaViscosityHypothesis` for general viscosity solutions and non-vacuity / sharpness witnesses in `EuclideanSpace ℝ (Fin 1)`.

**Main declarations**

- **Cauchy viscosity solutions and Hopf--Lax extension**: `PDE.IsEvolutiveHJCauchySolutionOn`, `PDE.IsEvolutiveHJCauchySolution`, `PDE.hopfLaxCauchy`, and `PDE.isEvolutiveHJSolutionOn_of_action`.
- **Implicit formula & superlinear Hopf--Lax theory**: `PDE.implicitHJResidual`, `PDE.SatisfiesImplicitHJFormula`, `PDE.fenchelConjugate_ne_top_of_superlinear`, `PDE.hopfLax_exists_min_of_superlinear`, `PDE.lowerSemicontinuousOn_hopfLax_of_superlinear`, `PDE.continuousOn_hopfLax_of_superlinear`, `PDE.tendsto_hopfLax_zero_of_superlinear`, `PDE.hopfLaxCauchy_isEvolutiveHJCauchySolution`, `PDE.hopfLax_lipschitzWith`, `PDE.hopfLaxCauchy_lipschitzWith`.
- **Unconditional Rademacher a.e. implicit formula**: `PDE.hopfLax_satisfiesImplicitHJFormula_of_hasFDerivAt`, `PDE.hopfLax_satisfiesImplicitHJFormula_ae`, `PDE.hopfLax_halfNormSq_locallyLipschitzOn`, `PDE.hopfLax_halfNormSq_exists_min`, `PDE.hopfLax_halfNormSq_satisfiesImplicitHJFormula_ae`, `PDE.hopfLax_halfNormSq_isEvolutiveHJCauchySolution`.
- **Preprint hypothesis and witnesses**: `PDE.ImplicitFormulaViscosityHypothesis`, `PDE.satisfiesImplicitHJFormula_ae_of_hypothesis`, `PDE.hopfLax_halfNormSq_satisfies_implicitFormula`, `PDE.exists_implicitFormula_halfNormSq_fin1`, `PDE.not_isEvolutiveHJCauchySolution_piecewise_const_fin1`.

**Literature-linked results**

- *conjecture, exact match* — Open named implicit Hamilton-Jacobi viscosity solution hypothesis PDE.ImplicitFormulaViscosityHypothesis for superlinear Legendre-transformed HJB Cauchy problems. (1 declaration; Crandall & Lions 1983; Bardi & Evans 1984)
- *theorem, close match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.Viscosity.ImplicitFormula: Cauchy Hopf-Lax formulas, Rademacher almost-everywhere implicit Hamilton-Jacobi identities, and open viscosity conjecture. (38 declarations; Crandall & Lions 1983; Bardi & Evans 1984; Evans, Soner & Souganidis 1992)

**Sources**: [Bardi & Capuzzo-Dolcetta 1997](https://doi.org/10.1007/978-0-8176-4755-1), *Optimal Control and Viscosity Solutions of Hamilton-Jacobi-Bellman Equations*; [Cannarsa & Sinestrari 2004](https://doi.org/10.1007/b138356), *Semiconcave Functions, Hamilton—Jacobi Equations, and Optimal Control*; [Crandall & Lions 1983](https://doi.org/10.1090/s0002-9947-1983-0690039-8), *Viscosity Solutions of Hamilton-Jacobi Equations*; [Bardi & Evans 1984](https://doi.org/10.1016/0362-546x(84)90020-8), *On Hopf's formulas for solutions of Hamilton-Jacobi equations*; [Evans, Soner & Souganidis 1992](https://doi.org/10.1002/cpa.3160450903), *Phase transitions and generalized motion by mean curvature*


### Ishii's Theorem: Linear Elliptic Viscosity Subsolutions Are Distributional Subsolutions

`PaperLib.Analysis.Viscosity.LinearDistributional` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Viscosity/LinearDistributional.lean) · 18 public theorems · 3 definitions · 1,473 lines

This file proves Ishii's (1995) viscosity-to-distributional subsolution theorem for linear elliptic operators with radial inward drift `L v = Δ v + α ⟪x, ∇ v⟫ + λ v` (`α ≤ 0`, `λ ∈ ℝ`) on open subsets of `ℝⁿ` (`EuclideanSpace ℝ (Fin n)`), together with its Laplacian (`α = 0`) and Ornstein–Uhlenbeck (`α = -1`, Lebesgue and standard Gaussian measure) specializations:

1. A touching-from-below comparison principle showing that pointwise $C^2$ lower barriers imply the viscosity subsolution inequality for all $C^2$ upper test functions.
2. The Alexandrov Laplacian `TauCeti.PDE.alexandrovLaplacian` of a convex function on an open convex set $U \subseteq \mathbb{R}^n$, proved nonnegative and bounded above distributionally by $\Delta w$ via central differences, Lebesgue translation invariance, dominated convergence, and Fatou's lemma.
3. Sup-convolution `supConvOn K v ε` (`PaperLib.Analysis.Viscosity.SupConvolution`), whose semijet transfer maps the drift monotonically when `α ≤ 0` (`α ⟪y, p⟫ ≤ α ⟪x, p⟫`), combined with Alexandrov's theorem, Lipschitz integration by parts, Green's identity for `‖x‖²`, and dominated convergence as `ε → 0⁺`.

**Main declarations**

- `TauCeti.PDE.isViscositySubsolution_of_exists_touchesFromBelow`: pointwise $C^2$ lower barriers satisfying `0 ≤ Δ ψ + α ⟪x, ∇ ψ⟫ + λ ψ` imply the viscosity subsolution inequality.
- `TauCeti.PDE.alexandrovHessian`, `TauCeti.PDE.alexandrovLaplacian`: Alexandrov Hessian operator and its trace (Alexandrov Laplacian), with `_def`, positivity/nonnegativity, and uniqueness APIs.
- `TauCeti.PDE.integrableOn_alexandrovLaplacian_mul_of_convexOn`, `TauCeti.PDE.setIntegral_mul_laplacian_ge_of_convexOn`: integrability and distributional bound `∫_U alexandrovLaplacian U w x * φ x ≤ ∫_U w x * Δ φ x` for convex `w` and `0 ≤ φ ∈ C_c^∞(U)`.
- `TauCeti.PDE.isDistributionalSubsolution_of_isViscositySubsolution_laplacian_add_drift`: Ishii's theorem for `Δ v + α ⟪x, ∇ v⟫ + λ v ≥ 0` with `α ≤ 0`.
- `TauCeti.PDE.isDistributionalSubsolution_laplacian_of_isViscositySubsolution`, `TauCeti.PDE.isDistributionalSubsolution_ou_of_isViscositySubsolution`, and `TauCeti.PDE.isDistributionalSubsolution_ou_gaussian_of_isViscositySubsolution`: Laplacian (`α = 0`) and Ornstein–Uhlenbeck (`α = -1`, Lebesgue and `ProbabilityTheory.stdGaussian`) forms.
- `TauCeti.PDE.isViscositySubsolution_abs_finOne`, `TauCeti.PDE.isDistributionalSubsolution_abs_finOne`, `TauCeti.PDE.isDistributionalSubsolution_abs_ou_gaussian_finOne`, and `TauCeti.PDE.not_isViscositySubsolution_neg_abs_finOne`: positive and negative `ℝ¹` witnesses.

**Literature-linked results**

- *theorem, exact match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.Viscosity.LinearDistributional: Ishii's viscosity-to-distributional subsolution equivalence for linear second-order elliptic PDEs via Alexandrov Hessians. (18 declarations; Juutinen, Lindqvist & Manfredi 2001; Crandall, Ishii & Lions 1992; Kawohl & Kutev 1998)

**Sources**: [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Caffarelli & Cabré 1995](https://doi.org/10.1090/coll/043), *Fully Nonlinear Elliptic Equations*; [Juutinen, Lindqvist & Manfredi 2001](https://doi.org/10.1137/s0036141000372179), *On the Equivalence of Viscosity Solutions and Weak Solutions for a Quasi-Linear Equation*; [Crandall, Ishii & Lions 1992](https://doi.org/10.1090/s0273-0979-1992-00266-5), *User’s guide to viscosity solutions of second order partial differential equations*; [Kawohl & Kutev 1998](https://doi.org/10.1007/s000130050221), *Strong maximum principle for semicontinuous viscosity solutions of nonlinear partial differential equations*


### Local-Compactness Parabolic Crandall–Ishii Theorem Under Condition (8.5)

`PaperLib.Analysis.Viscosity.LocalCrandallIshii` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Viscosity/LocalCrandallIshii.lean) · 7 public theorems · 0 definitions · 601 lines

Proves the parabolic Crandall–Ishii theorem on sums for semicontinuous functions on locally compact spatial domains without continuity or time-Lipschitz regularity, assuming the uniform local temporal slope bounds (Condition (8.5)) defined in `PaperLib.Analysis.Viscosity.ParabolicTimeJet`, together with a positive boundary-maximum witness and a sharpness counterexample.

**Main declarations**

- `TauCeti.PDE.parabolic_crandall_ishii_closed`: Crandall–Ishii theorem on sums for upper/lower semicontinuous functions `u, v` on locally compact spatial domains `Ω₁, Ω₂` and an open time interval `I` under uniform local temporal slope bounds.
- `TauCeti.PDE.parabolic_crandall_ishii_closed_of_isCompact`, `TauCeti.PDE.parabolic_crandall_ishii_closed_of_isClosed`, `TauCeti.PDE.parabolic_crandall_ishii_closed_of_isOpen`: domain specializations.
- `TauCeti.PDE.witness_parabolic_crandall_ishii_closed_boundary`: positive boundary-maximum witness on `closedBall (0 : EuclideanSpace ℝ (Fin 2)) 1`.
- `TauCeti.PDE.closedParabolicUpperSemijet_sqrt_abs_empty`, `TauCeti.PDE.witness_parabolic_crandall_ishii_closed_sharpness`: sharpness counterexample for `u(x, t) = √|t - 1|` without the upper temporal slope bound.

**Literature-linked results**

- *theorem, exact match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.Viscosity.LocalCrandallIshii: local-compactness parabolic Crandall-Ishii theorem on sums for semicontinuous subsolutions and supersolutions. (7 declarations; Crandall, Ishii & Lions 1992; Jakobsen & Karlsen 2002; Ishii 1989)

**Sources**: [Fleming & Soner 2006](https://doi.org/10.1007/0-387-31071-1), *Controlled Markov Processes and Viscosity Solutions*; [Bardi & Capuzzo-Dolcetta 1997](https://doi.org/10.1007/978-0-8176-4755-1), *Optimal Control and Viscosity Solutions of Hamilton-Jacobi-Bellman Equations*; [Crandall, Ishii & Lions 1992](https://doi.org/10.1090/s0273-0979-1992-00266-5), *User’s guide to viscosity solutions of second order partial differential equations*; [Jakobsen & Karlsen 2002](https://doi.org/10.1006/jdeq.2001.4136), *Continuous Dependence Estimates for Viscosity Solutions of Fully Nonlinear Degenerate Parabolic Equations*; [Ishii 1989](https://doi.org/10.1002/cpa.3160420103), *On uniqueness and existence of viscosity solutions of fully nonlinear second-order elliptic PDE's*


### Non-Autonomous Forward and Backward Evolutionary Hamilton–Jacobi Viscosity Solutions

`PaperLib.Analysis.Viscosity.NonautonomousHamiltonJacobi` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Viscosity/NonautonomousHamiltonJacobi.lean) · 32 public theorems · 6 definitions · 750 lines

Non-autonomous forward evolutionary and backward-in-time first-order viscosity solution predicates on space-time domains $I \times \Omega \subseteq \mathbb{R} \times E$:

1. Non-autonomous forward evolutionary viscosity subsolutions, supersolutions, and solutions of $\partial_t u + F(t, x, u, \nabla_x u) = 0$ (`IsNonautEvolutiveHJSubsolutionOn`, `IsNonautEvolutiveHJSupersolutionOn`, `IsNonautEvolutiveHJSolutionOn`), together with autonomous bridges to `IsEvolutiveHJSubsolutionOn`, `IsEvolutiveHJSupersolutionOn`, and `IsEvolutiveHJSolutionOn`.
2. Non-autonomous backward-in-time viscosity subsolutions, supersolutions, and solutions of $\partial_t u + F(t, x, u, \nabla_x u) = 0$ (`IsBackwardHJSubsolutionOn`, `IsBackwardHJSupersolutionOn`, `IsBackwardHJSolutionOn`), obeying the terminal-value sign convention, with time-reversal equivalences, negation duality, subdomain monotonicity, congruence, strict-touching equivalences, and classical $C^1$ equivalences.

**Main declarations**

- `TauCeti.PDE.IsNonautEvolutiveHJSubsolutionOn`, `TauCeti.PDE.IsNonautEvolutiveHJSupersolutionOn`, `TauCeti.PDE.IsNonautEvolutiveHJSolutionOn`, `TauCeti.PDE.isNonautEvolutiveHJSubsolutionOn_iff_autonomous`, `TauCeti.PDE.isNonautEvolutiveHJSolutionOn_iff_classical`.
- `TauCeti.PDE.IsBackwardHJSubsolutionOn`, `TauCeti.PDE.IsBackwardHJSupersolutionOn`, `TauCeti.PDE.IsBackwardHJSolutionOn`, `TauCeti.PDE.isBackwardHJSubsolutionOn_iff_timeRev`, `TauCeti.PDE.isBackwardHJSupersolutionOn_iff_timeRev`, `TauCeti.PDE.isBackwardHJSolutionOn_iff_timeRev`, `TauCeti.PDE.isBackwardHJSubsolutionOn_iff_strict`, `TauCeti.PDE.isBackwardHJSupersolutionOn_iff_strict`, `TauCeti.PDE.isBackwardHJSolutionOn_iff_classical`.

**Literature-linked results**

- *theorem, exact match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.Viscosity.NonautonomousHamiltonJacobi: non-autonomous forward and backward evolutionary first-order Hamilton-Jacobi viscosity comparison theory. (32 declarations; Crandall, Evans & Lions 1984; Bardi & Evans 1984; Barron & Jensen 1991)

**Sources**: [Bardi & Capuzzo-Dolcetta 1997](https://doi.org/10.1007/978-0-8176-4755-1), *Optimal Control and Viscosity Solutions of Hamilton-Jacobi-Bellman Equations*; [Fleming & Soner 2006](https://doi.org/10.1007/0-387-31071-1), *Controlled Markov Processes and Viscosity Solutions*; [Crandall, Evans & Lions 1984](https://doi.org/10.1090/s0002-9947-1984-0732102-x), *Some properties of viscosity solutions of Hamilton-Jacobi equations*; [Crandall & Lions 1983](https://doi.org/10.1090/s0002-9947-1983-0690039-8), *Viscosity Solutions of Hamilton-Jacobi Equations*; [Bardi & Evans 1984](https://doi.org/10.1016/0362-546x(84)90020-8), *On Hopf's formulas for solutions of Hamilton-Jacobi equations*; [Barron & Jensen 1991](https://doi.org/10.1090/s0002-9939-1991-1076572-8), *Optimal control and semicontinuous viscosity solutions*


### Normalized $p$-Laplace Jet Symbols, Extremal Eigenvalues, and Differential Operators

`PaperLib.Analysis.Viscosity.NormalizedPLaplacian.Jet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Viscosity/NormalizedPLaplacian/Jet.lean) · 80 public theorems · 9 definitions · 1,079 lines

Flags: 3 formalization caveats

Foundational operator theory for the normalized $p$-Laplacian $\Delta_p^N$ ($1 \le p \le \infty$) on real inner product spaces:

1. **Extremal Rayleigh eigenvalues & sorted spectrum**: `symmMinEigenvalue`, `symmMaxEigenvalue`, Rayleigh bounds, compactness attainment on `Metric.sphere 0 1`, negation/scaling/Loewner/ Lipschitz/isometry-invariance properties, and `sortedSymmEigenvalues`.
2. **Normalized $p$-Laplace jet & differential operators**: `normPLaplaceJet`, `upperNormPLaplaceJet`, `lowerNormPLaplaceJet`, `normPLaplacian`, `upperNormPLaplacian`, `lowerNormPLaplacian`, sorted-eigenvalue sum formulas at $q = 0$, divergence and `classicalPLaplacian` bridges, convex decomposition, limit at $\infty$, duality, scaling, envelopes, Loewner monotonicity ($1 \le p$), continuity away from $q = 0$, and equivariance.

**Main declarations**

- `TauCeti.PDE.symmMinEigenvalue`, `TauCeti.PDE.symmMaxEigenvalue`, `TauCeti.PDE.sortedSymmEigenvalues`.
- `TauCeti.PDE.normPLaplaceJet`, `TauCeti.PDE.upperNormPLaplaceJet`, `TauCeti.PDE.lowerNormPLaplaceJet`.
- `TauCeti.PDE.normPLaplacian`, `TauCeti.PDE.upperNormPLaplacian`, `TauCeti.PDE.lowerNormPLaplacian`.

**Literature-linked results**

- *theorem, close match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.Viscosity.NormalizedPLaplacian.Jet: normalized p-Laplace jet symbols, extremal Rayleigh quotients, and semicontinuous envelopes at vanishing gradient. (80 declarations; Manfredi, Parviainen & Rossi 2009; Lu & Wang 2008; Attouchi, Parviainen & Ruosteenoja 2017)

**Sources**: [Caffarelli & Cabré 1995](https://doi.org/10.1090/coll/043), *Fully Nonlinear Elliptic Equations*; [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Manfredi, Parviainen & Rossi 2009](https://doi.org/10.1090/s0002-9939-09-10183-1), *An asymptotic mean value characterization for p-harmonic functions*; [Lu & Wang 2008](https://doi.org/10.1080/03605300802289253), *A PDE Perspective of the Normalized Infinity Laplacian*; [Does 2011](https://doi.org/10.3934/cpaa.2011.10.361), *An evolution equation involving the normalized p-Laplacian*; [Attouchi, Parviainen & Ruosteenoja 2017](https://doi.org/10.1016/j.matpur.2017.05.003), *C1,alpha regularity for the normalized p-Poisson problem*


### Viscosity Solutions, Armstrong–Smart Equivalence, and Boundary Conditions for $\Delta_p^N$

`PaperLib.Analysis.Viscosity.NormalizedPLaplacian.Viscosity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Viscosity/NormalizedPLaplacian/Viscosity.lean) · 58 public theorems · 8 definitions · 874 lines

Viscosity solution theory for the normalized $p$-Laplace equation $-\Delta_p^N u = f$ ($1 \le p \le \infty$) on real inner product spaces:

1. **Viscosity subsolutions, supersolutions, and solutions**: `IsNormPLaplaceSubsolOn`, `IsNormPLaplaceSupersolOn`, `IsNormPLaplaceSolOn`, local-$C^2$ and semijet equivalences, closed-semijet transfer, structural invariances, and $C^2$ bridges.
2. **Armstrong–Smart equivalence (`p = ⊤, f = 0`)**: equivalence with `IsInftySubharmonicOn` and `IsInftySuperharmonicOn`.
3. **Boundary predicates and witnesses**: `IsNormPLaplaceDirichletSubsol`, `IsNormPLaplaceDirichletSupersol`, `IsNormPLaplaceDirichletSol`, `SatisfiesViscNeumannOn`, and concrete positive/negative benchmark witnesses on `EuclideanSpace ℝ (Fin 2)`.

**Main declarations**

- `TauCeti.PDE.IsNormPLaplaceSubsolOn`, `TauCeti.PDE.IsNormPLaplaceSupersolOn`, `TauCeti.PDE.IsNormPLaplaceSolOn`, `TauCeti.PDE.IsInftySubharmonicOn`.
- `TauCeti.PDE.IsNormPLaplaceDirichletSubsol`, `TauCeti.PDE.IsNormPLaplaceDirichletSupersol`, `TauCeti.PDE.IsNormPLaplaceDirichletSol`, `TauCeti.PDE.SatisfiesViscNeumannOn`.
- `TauCeti.PDE.radialQuad_isNormPLaplaceDirichletSol_and_neumann`.

**Literature-linked results**

- *theorem, close match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.Viscosity.NormalizedPLaplacian.Viscosity: viscosity solutions and Armstrong-Smart asymptotic mean-value equivalence for the normalized p-Laplace equation. (58 declarations; Armstrong & Smart 2012; Manfredi, Parviainen & Rossi 2009; Charro, García Azorero & Rossi 2008; Does 2011)

**Sources**: [Caffarelli & Cabré 1995](https://doi.org/10.1090/coll/043), *Fully Nonlinear Elliptic Equations*; [Bardi & Capuzzo-Dolcetta 1997](https://doi.org/10.1007/978-0-8176-4755-1), *Optimal Control and Viscosity Solutions of Hamilton-Jacobi-Bellman Equations*; [Armstrong & Smart 2012](https://doi.org/10.1090/s0002-9947-2011-05289-x), *A finite difference approach to the infinity Laplace equation and tug-of-war games*; [Manfredi, Parviainen & Rossi 2009](https://doi.org/10.1090/s0002-9939-09-10183-1), *An asymptotic mean value characterization for p-harmonic functions*; [Juutinen, Lindqvist & Manfredi 2001](https://doi.org/10.1137/s0036141000372179), *On the Equivalence of Viscosity Solutions and Weak Solutions for a Quasi-Linear Equation*; [Charro, García Azorero & Rossi 2008](https://doi.org/10.1007/s00526-008-0185-2), *A mixed problem for the infinity Laplacian via Tug-of-War games*; [Does 2011](https://doi.org/10.3934/cpaa.2011.10.361), *An evolution equation involving the normalized p-Laplacian*


### Comparison Principles and Uniqueness for Obstacle Hamilton–Jacobi Equations

`PaperLib.Analysis.Viscosity.ObstacleComparison` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Viscosity/ObstacleComparison.lean) · 7 public theorems · 1 definitions · 1,390 lines

Variable-doubling comparison principles and uniqueness theorems on `EuclideanSpace ℝ (Fin d)` for continuous viscosity solutions with at most linear growth of both stationary discounted and terminal-value evolutionary first-order obstacle Hamilton–Jacobi equations:

1. **Stationary discounted obstacle comparison**: `HamiltonJacobi.le_of_isStationaryObstacleHJSolutionOn` and `HamiltonJacobi.eq_of_isStationaryObstacleHJSolutionOn` under linear spatial growth in momentum (`|H x p - H x q| ≤ (C₁ + L₁ ‖x‖) ‖p - q‖` with `L₁ < lam`).
2. **Evolutionary terminal-value obstacle comparison**: `HamiltonJacobi.le_of_isEvolutiveObstacleHJSolutionOn` and `HamiltonJacobi.eq_of_isEvolutiveObstacleHJSolutionOn` under linear spatial growth in momentum (`|H x p - H x q| ≤ C₁ (1 + ‖x‖) ‖p - q‖`).
3. **Non-vacuity witnesses**: positive and negative witnesses on `EuclideanSpace ℝ (Fin 1)` (`HamiltonJacobi.witness_stationaryObstacleHJ_fin1`, `HamiltonJacobi.witness_stationaryObstacleHJ_linearGrowth_fin1`, `HamiltonJacobi.witness_evolutiveObstacleHJ_fin1`).

**Main declarations**

- `HamiltonJacobi.le_of_isStationaryObstacleHJSolutionOn`, `HamiltonJacobi.eq_of_isStationaryObstacleHJSolutionOn`.
- `HamiltonJacobi.le_of_isEvolutiveObstacleHJSolutionOn`, `HamiltonJacobi.eq_of_isEvolutiveObstacleHJSolutionOn`.
- `HamiltonJacobi.witness_stationaryObstacleHJ_fin1`, `HamiltonJacobi.witness_stationaryObstacleHJ_linearGrowth_fin1`, `HamiltonJacobi.witness_evolutiveObstacleHJ_fin1`.

**Literature-linked results**

- *theorem, exact match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.Viscosity.ObstacleComparison: variable-doubling comparison principles and uniqueness for obstacle Hamilton-Jacobi-Bellman equations. (7 declarations; Crandall & Lions 1983; Lions & Stampacchia 1967; Crandall, Ishii & Lions 1992)

**Sources**: [Kinderlehrer & Stampacchia 2000](https://doi.org/10.1137/1.9780898719451), *An Introduction to Variational Inequalities and Their Applications*; [Bardi & Capuzzo-Dolcetta 1997](https://doi.org/10.1007/978-0-8176-4755-1), *Optimal Control and Viscosity Solutions of Hamilton-Jacobi-Bellman Equations*; [Crandall & Lions 1983](https://doi.org/10.1090/s0002-9947-1983-0690039-8), *Viscosity Solutions of Hamilton-Jacobi Equations*; [Lions & Stampacchia 1967](https://doi.org/10.1002/cpa.3160200302), *Variational inequalities*; [Crandall, Ishii & Lions 1992](https://doi.org/10.1090/s0273-0979-1992-00266-5), *User’s guide to viscosity solutions of second order partial differential equations*


### Signed Distance Functions and Obstacle Hamilton–Jacobi Viscosity Solutions

`PaperLib.Analysis.Viscosity.ObstacleHJB` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Viscosity/ObstacleHJB.lean) · 34 public theorems · 7 definitions · 607 lines

Foundational definitions and structural API for signed distance penalty functions and first-order obstacle Hamilton–Jacobi equations:

1. **Signed distance function**: `HamiltonJacobi.signedDist` relative to an ambient set `Ω`, nonpositivity characterization on closed sets (`HamiltonJacobi.signedDist_nonpos_iff`), strict negativity on the interior (`HamiltonJacobi.signedDist_neg_of_mem_interior`), invariance under ambient enlargement (`HamiltonJacobi.signedDist_eq_univ_of_subset_interior`), subset monotonicity (`HamiltonJacobi.signedDist_le_signedDist_of_subset`), pointwise triangle bound (`HamiltonJacobi.abs_signedDist_le_add_dist`), and $1$-Lipschitz regularity on convex domains (`HamiltonJacobi.lipschitzOnWith_signedDist`, `HamiltonJacobi.lipschitzWith_signedDist_univ`).
2. **Evolutionary first-order obstacle Hamilton–Jacobi viscosity solutions**: subsolutions, supersolutions, and solutions (`HamiltonJacobi.IsEvolutiveObstacleHJSubsolutionOn`, `HamiltonJacobi.IsEvolutiveObstacleHJSupersolutionOn`, `HamiltonJacobi.IsEvolutiveObstacleHJSolutionOn`) for $\min(-\partial_t u(t, x) + H(x, \nabla_x u(t, x)),\, u(t, x) - g(x)) = 0$ on $I \times U$, with `_def`, `@[simp, grind =]` `_iff`, congruence, and open-subdomain monotonicity.
3. **Stationary discounted first-order obstacle Hamilton–Jacobi viscosity solutions**: subsolutions, supersolutions, and solutions (`HamiltonJacobi.IsStationaryObstacleHJSubsolutionOn`, `HamiltonJacobi.IsStationaryObstacleHJSupersolutionOn`, `HamiltonJacobi.IsStationaryObstacleHJSolutionOn`) for $\min(\lambda u(x) + H(x, \nabla u(x)),\, u(x) - g(x)) = 0$ on $U$, with `_def`, `@[simp, grind =]` `_iff`, congruence, and open-subdomain monotonicity.

**Main declarations**

- `HamiltonJacobi.signedDist`, `HamiltonJacobi.signedDist_def`, `HamiltonJacobi.signedDist_nonpos_iff`, `HamiltonJacobi.signedDist_neg_of_mem_interior`, `HamiltonJacobi.signedDist_eq_univ_of_subset_interior`, `HamiltonJacobi.signedDist_le_signedDist_of_subset`, `HamiltonJacobi.abs_signedDist_le_add_dist`, `HamiltonJacobi.lipschitzOnWith_signedDist`, `HamiltonJacobi.lipschitzWith_signedDist_univ`.
- `HamiltonJacobi.IsEvolutiveObstacleHJSubsolutionOn`, `HamiltonJacobi.IsEvolutiveObstacleHJSupersolutionOn`, `HamiltonJacobi.IsEvolutiveObstacleHJSolutionOn`.
- `HamiltonJacobi.IsStationaryObstacleHJSubsolutionOn`, `HamiltonJacobi.IsStationaryObstacleHJSupersolutionOn`, `HamiltonJacobi.IsStationaryObstacleHJSolutionOn`.

**Literature-linked results**

- *theorem, close match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.Viscosity.ObstacleHJB: signed distance functions and obstacle Hamilton-Jacobi-Bellman viscosity subsolution and supersolution formulations. (34 declarations; Crandall & Lions 1983; Bardi & Da Lio 2001; Barron & Jensen 1991)

**Sources**: [Cannarsa & Sinestrari 2004](https://doi.org/10.1007/b138356), *Semiconcave Functions, Hamilton—Jacobi Equations, and Optimal Control*; [Bardi & Capuzzo-Dolcetta 1997](https://doi.org/10.1007/978-0-8176-4755-1), *Optimal Control and Viscosity Solutions of Hamilton-Jacobi-Bellman Equations*; [Crandall & Lions 1983](https://doi.org/10.1090/s0002-9947-1983-0690039-8), *Viscosity Solutions of Hamilton-Jacobi Equations*; [Bardi & Evans 1984](https://doi.org/10.1016/0362-546x(84)90020-8), *On Hopf's formulas for solutions of Hamilton-Jacobi equations*; [Bardi & Da Lio 2001](https://doi.org/10.1016/s0362-546x(99)00317-x), *Propagation of maxima and strong maximum principle for viscosity solutions of degenerate elliptic equations. I: Convex operators*; [Barron & Jensen 1991](https://doi.org/10.1090/s0002-9939-1991-1076572-8), *Optimal control and semicontinuous viscosity solutions*


### Ordered Eigenvalue Operators, Rank-One Spectra, Radial $C^2$ Calculus, and Truncated Laplacians

`PaperLib.Analysis.Viscosity.OrderedEigenvalue` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Viscosity/OrderedEigenvalue.lean) · 73 public theorems · 4 definitions · 803 lines

Spectral and radial-calculus toolkit for degenerate elliptic viscosity PDEs.

**Public declarations** (extracted from source; the module docstring lists none)

`symmPart`, `symmPart_def`, `isSymmetric_symmPart`, `symmPart_eq_self`, `symmPart_zero`, `symmPart_id`, `symmPart_add`, `symmPart_smul`, `symmPart_neg`, `symmPart_sub`, `inner_symmPart_self`, `norm_symmPart_le`, `continuous_symmPart`, `orderedEig`, `orderedEig_def`, `orderedEig_eq_of_isSymmetric`, `orderedEig_symmPart`, `orderedEig_eq_of_eigenbasis`, `orderedEig_monotone_index`, `orderedEig_mono_of_isSymmetric`, `orderedEig_mono`, `orderedEig_smul_nonneg`, `orderedEig_neg`, `abs_orderedEig_sub_le_norm`, `continuous_orderedEig`, `orderedEig_smul_id`, `orderedEig_zero`, `orderedEig_id`, `orderedEig_add_smul_id`, `orderedEig_conj_linearIsometryEquiv`, `orderedEig_last_ge_rayleigh`, `orderedEig_zero_le_rayleigh`, `orderedEig_last_le_of_rayleigh`, `orderedEig_zero_ge_of_rayleigh`, `isDegenerateElliptic_neg_orderedEig`, `orderedEig_toEuclideanCLM`, `orderedEig_rankOne`, `orderedEig_rankOne_eq_min`, `orderedEig_rankOne_eq_max`, `orderedEig_rankOne_eq_of_lt_of_lt` …

**Literature-linked results**

- *theorem, exact match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.Viscosity.OrderedEigenvalue: symmetric adjoint projections, ordered eigenvalue bounds, and radial-Hessian calculus for degenerate elliptic PDEs. (73 declarations; Ishii & Lions 1990; Manfredi, Parviainen & Rossi 2009; Crandall, Ishii & Lions 1992)

**Sources**: [Caffarelli & Cabré 1995](https://doi.org/10.1090/coll/043), *Fully Nonlinear Elliptic Equations*; [Protter & Weinberger 1984](https://doi.org/10.1007/978-1-4612-5282-5), *Maximum Principles in Differential Equations*; [Ishii & Lions 1990](https://doi.org/10.1016/0022-0396(90)90068-z), *Viscosity solutions of fully nonlinear second-order elliptic partial differential equations*; [Manfredi, Parviainen & Rossi 2009](https://doi.org/10.1090/s0002-9939-09-10183-1), *An asymptotic mean value characterization for p-harmonic functions*; [Crandall, Ishii & Lions 1992](https://doi.org/10.1090/s0273-0979-1992-00266-5), *User’s guide to viscosity solutions of second order partial differential equations*


### Parabolic Crandall–Ishii Theorem on Sums and Radial Specialization

`PaperLib.Analysis.Viscosity.ParabolicCrandallIshii` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Viscosity/ParabolicCrandallIshii.lean) · 3 public theorems · 1 definitions · 1,390 lines

The parabolic Crandall–Ishii theorem on sums (User's Guide Theorem 8.3) and its radial-coupling matrix bounds on finite-dimensional real inner product spaces.

**Main declarations**

- `TauCeti.PDE.parabolic_crandall_ishii`: the parabolic Crandall–Ishii theorem on sums on `Ω₁ ×ˢ Ω₂ ×ˢ I` for continuous functions `u, v` with `v` uniformly Lipschitz in time, a `C²` spatial coupling `φ`, and a differentiable temporal coupling `ψ`.
- `TauCeti.PDE.parabolic_crandall_ishii_radial`: specialization to radial spatial coupling `φ(x, y) = ρ(‖x - y‖)` with `x₀ ≠ y₀`, `ρ'(d) > 0`, and `ρ''(d) < 0`, yielding the sharp matrix bounds `X ≤ Y`, `⟪X e, e⟫_ℝ - ⟪Y e, e⟫_ℝ ≤ 2 * ρ''(d)`, and `‖X‖ + ‖Y‖ ≤ 12 * (|ρ''(d)| + ρ'(d) / d)`.
- `TauCeti.PDE.witness_parabolic_crandall_ishii_euclidean`: non-vacuity witness on `EuclideanSpace ℝ (Fin 2)`.

**Literature-linked results**

- *theorem, exact match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.Viscosity.ParabolicCrandallIshii: the parabolic Crandall-Ishii theorem on sums and parabolic elliptic comparison principles. (3 declarations; Crandall, Ishii & Lions 1992; Ishii 1989; Jakobsen & Karlsen 2002)

**Sources**: [Fleming & Soner 2006](https://doi.org/10.1007/0-387-31071-1), *Controlled Markov Processes and Viscosity Solutions*; [Bardi & Capuzzo-Dolcetta 1997](https://doi.org/10.1007/978-0-8176-4755-1), *Optimal Control and Viscosity Solutions of Hamilton-Jacobi-Bellman Equations*; [Crandall, Ishii & Lions 1992](https://doi.org/10.1090/s0273-0979-1992-00266-5), *User’s guide to viscosity solutions of second order partial differential equations*; [Ishii 1989](https://doi.org/10.1002/cpa.3160420103), *On uniqueness and existence of viscosity solutions of fully nonlinear second-order elliptic PDE's*; [Jakobsen & Karlsen 2002](https://doi.org/10.1006/jdeq.2001.4136), *Continuous Dependence Estimates for Viscosity Solutions of Fully Nonlinear Degenerate Parabolic Equations*


### Parabolic Second-Order Semijets and Their Closures

`PaperLib.Analysis.Viscosity.ParabolicSemijet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Viscosity/ParabolicSemijet.lean) · 56 public theorems · 4 definitions · 1,121 lines

Second-order parabolic semijets $\mathcal{P}^{2,\pm}_{\Omega \times I} u(x, t)$ and their closures $\overline{\mathcal{P}}^{2,\pm}_{\Omega \times I} u(x, t)$ on real inner product spaces.

**Main declarations**

- `TauCeti.PDE.parabolicUpperSemijet`, `TauCeti.PDE.parabolicLowerSemijet`, `TauCeti.PDE.closedParabolicUpperSemijet`, `TauCeti.PDE.closedParabolicLowerSemijet` with `_def` and `@[simp, grind =]` membership lemmas.
- Negation duality, inclusion into closure, Loewner monotonicity, diagonal closedness, constant-shift and positive-scaling invariance, spatial quadratic addition, separable $C^{2,1}$ addition, positive affine time rescaling, elliptic space-time projection, smooth touching forward bridges, and local time-Lipschitz bounds on the temporal slope `b`.
- Positive and negative non-vacuity witnesses on `EuclideanSpace ℝ (Fin 2)`.

**Literature-linked results**

- *theorem, exact match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.Viscosity.ParabolicSemijet: parabolic second-order semijets P^{2,+-} and closed parabolic semijets with touching test-function characterizations. (56 declarations; Crandall, Ishii & Lions 1992; Jakobsen & Karlsen 2002; Tso 1985)

**Sources**: [Fleming & Soner 2006](https://doi.org/10.1007/0-387-31071-1), *Controlled Markov Processes and Viscosity Solutions*; [Protter & Weinberger 1984](https://doi.org/10.1007/978-1-4612-5282-5), *Maximum Principles in Differential Equations*; [Crandall, Ishii & Lions 1992](https://doi.org/10.1090/s0273-0979-1992-00266-5), *User’s guide to viscosity solutions of second order partial differential equations*; [Tso 1985](https://doi.org/10.1080/03605308508820388), *On an Aleksandrov-Bakel'Man Type Maximum Principle for Second-Order Parabolic Equations*; [Jakobsen & Karlsen 2002](https://doi.org/10.1006/jdeq.2001.4136), *Continuous Dependence Estimates for Viscosity Solutions of Fully Nonlinear Degenerate Parabolic Equations*


### Uniform Local Temporal Slope Bounds and `δ`-Step Parabolic Crandall–Ishii Estimate

`PaperLib.Analysis.Viscosity.ParabolicTimeJet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Viscosity/ParabolicTimeJet.lean) · 6 public theorems · 6 definitions · 1,357 lines

Defines the uniform local temporal slope bounds (Condition (8.5)) on parabolic upper and lower semijets, proves exact negation duality, and establishes the localized `δ`-step parabolic Crandall–Ishii estimate on compact cylinders.

**Main declarations**

- `TauCeti.PDE.ParabolicTimeUpperJetBound`, `TauCeti.PDE.ParabolicTimeLowerJetBound`: uniform local temporal slope bounds on `parabolicUpperSemijet` and `parabolicLowerSemijet` with `_def`, `@[simp, grind =]` `_iff`, and `parabolicTimeLowerJetBound_iff_upper_neg`.
- `TauCeti.PDE.parabolic_crandall_ishii_delta`: localized `δ`-step parabolic Crandall–Ishii theorem on compact local spatial balls.

**Literature-linked results**

- *theorem, exact match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.Viscosity.ParabolicTimeJet: uniform local temporal slope bounds (Condition 8.5) on parabolic semijets for Crandall-Ishii compactness. (6 declarations; Crandall, Ishii & Lions 1992; Jakobsen & Karlsen 2002)

**Sources**: [Fleming & Soner 2006](https://doi.org/10.1007/0-387-31071-1), *Controlled Markov Processes and Viscosity Solutions*; [Bardi & Capuzzo-Dolcetta 1997](https://doi.org/10.1007/978-0-8176-4755-1), *Optimal Control and Viscosity Solutions of Hamilton-Jacobi-Bellman Equations*; [Crandall, Ishii & Lions 1992](https://doi.org/10.1090/s0273-0979-1992-00266-5), *User’s guide to viscosity solutions of second order partial differential equations*; [Jakobsen & Karlsen 2002](https://doi.org/10.1006/jdeq.2001.4136), *Continuous Dependence Estimates for Viscosity Solutions of Fully Nonlinear Degenerate Parabolic Equations*


### Perron's Method for Elliptic Viscosity Solutions

`PaperLib.Analysis.Viscosity.Perron` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Viscosity/Perron.lean) · 9 public theorems · 2 definitions · 737 lines

Flags: 1 formalization caveat

Perron's method (Ishii 1987; Crandall–Ishii–Lions) for degenerate elliptic Dirichlet problems $F(x, u(x), \nabla u(x), D^2 u(x)) = 0$ on open subsets $\Omega$ of real Hilbert spaces and existence-uniqueness on bounded open subsets of $\mathbb{R}^N$ equipped with continuous subsolution/supersolution barriers agreeing on $\partial\Omega$.

**Main declarations**

- `Viscosity.perronAdmissible`, `Viscosity.perronAdmissible_def`, `Viscosity.mem_perronAdmissible_iff`.
- `Viscosity.perronSup`, `Viscosity.perronSup_def`, `Viscosity.perronSup_apply`, `Viscosity.le_perronSup_of_mem`, `Viscosity.perronSup_le_of_mem`.
- `Viscosity.perron_bump_isSubsolution_and_isSupersolution`: envelope barrier inequalities, boundary attainment, subsolution property of `uscEnvelope (closure Ω) W`, and supersolution property of `lscEnvelope (closure Ω) W`.
- `Viscosity.existsUnique_dirichlet_solution_of_proper`: existence and uniqueness of a continuous viscosity solution to $G(\nabla u, D^2 u) + \gamma u - f(x) = 0$ ($\gamma > 0$) on a bounded open subset $\Omega \subseteq \mathrm{EuclideanSpace}\ \mathbb{R}\ \iota$ between matching continuous barriers.
- `Viscosity.existsUnique_dirichlet_solution_ball_fin2`: concrete non-vacuity witness on the unit ball in $\mathbb{R}^2$ for $-\Delta u + u = 0$ with zero boundary data.

**Literature-linked results**

- *theorem, exact match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.Viscosity.Perron: Ishii's Perron method for existence of viscosity solutions to degenerate elliptic fully nonlinear PDEs. (9 declarations; Ishii 1987; Crandall, Ishii & Lions 1992; Kawohl & Kutev 1998)

**Sources**: [Caffarelli & Cabré 1995](https://doi.org/10.1090/coll/043), *Fully Nonlinear Elliptic Equations*; [Bardi & Capuzzo-Dolcetta 1997](https://doi.org/10.1007/978-0-8176-4755-1), *Optimal Control and Viscosity Solutions of Hamilton-Jacobi-Bellman Equations*; [Ishii 1987](https://doi.org/10.1215/s0012-7094-87-05521-9), *Perron’s method for Hamilton-Jacobi equations*; [Crandall, Ishii & Lions 1992](https://doi.org/10.1090/s0273-0979-1992-00266-5), *User’s guide to viscosity solutions of second order partial differential equations*; [Kawohl & Kutev 1998](https://doi.org/10.1007/s000130050221), *Strong maximum principle for semicontinuous viscosity solutions of nonlinear partial differential equations*


### Semicontinuous Crandall–Ishii Lemma for Quadratic Coupling

`PaperLib.Analysis.Viscosity.SemicontinuousCrandallIshii` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Viscosity/SemicontinuousCrandallIshii.lean) · 11 public theorems · 0 definitions · 1,210 lines

Attainment of quadratic sup-convolutions and inf-convolutions on compact sets for upper and lower semicontinuous functions, together with the semicontinuous Crandall–Ishii lemma on sums of second-order semijets (`crandall_ishii_quadratic_usc_lsc`), its `IsLocalMaxOn`, Loewner-order, and operator-norm corollaries, and concrete discontinuous non-vacuity and sharpness witnesses on $\mathbb{R}$.

**Main declarations**

- `TauCeti.PDE.exists_mem_eq_supConvOn_of_upperSemicontinuousOn` and `TauCeti.PDE.exists_mem_eq_infConvOn_of_lowerSemicontinuousOn`: compact attainment of `supConvOn` and `infConvOn` under `UpperSemicontinuousOn` and `LowerSemicontinuousOn`.
- `TauCeti.PDE.crandall_ishii_quadratic_usc_lsc` and `TauCeti.PDE.crandall_ishii_quadratic_of_isLocalMaxOn_usc_lsc`: the Crandall–Ishii theorem on sums for `UpperSemicontinuousOn u Ω` and `LowerSemicontinuousOn v Ω`.
- `TauCeti.PDE.crandall_ishii_loewner_usc_lsc`, `TauCeti.PDE.crandall_ishii_loewner_of_isLocalMaxOn_usc_lsc`, and `TauCeti.PDE.crandall_ishii_quadratic_opNorm_usc_lsc`: Loewner-order and operator-norm corollaries (`X ≤ Y`, `‖X‖ ≤ 3 / ε`, `‖Y‖ ≤ 3 / ε`).
- `TauCeti.PDE.witness_crandall_ishii_usc_lsc_discontinuous_real`, `TauCeti.PDE.not_exists_mem_eq_supConvOn_of_lowerSemicontinuous`, `TauCeti.PDE.not_crandall_ishii_semijet_without_closure`, and `TauCeti.PDE.not_crandall_ishii_loewner_without_max`: non-vacuity and sharpness witnesses on $\mathbb{R}$.

**Literature-linked results**

- *theorem, exact match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.Viscosity.SemicontinuousCrandallIshii: attainment and semijet bounds for quadratic sup-convolutions and inf-convolutions in the Crandall-Ishii lemma. (11 declarations; Crandall, Ishii & Lions 1992; Lasry & Lions 1986; Ishii 1989)

**Sources**: [Bardi & Capuzzo-Dolcetta 1997](https://doi.org/10.1007/978-0-8176-4755-1), *Optimal Control and Viscosity Solutions of Hamilton-Jacobi-Bellman Equations*; [Caffarelli & Cabré 1995](https://doi.org/10.1090/coll/043), *Fully Nonlinear Elliptic Equations*; [Crandall, Ishii & Lions 1992](https://doi.org/10.1090/s0273-0979-1992-00266-5), *User’s guide to viscosity solutions of second order partial differential equations*; [Lasry & Lions 1986](https://doi.org/10.1007/bf02765025), *A remark on regularization in Hilbert spaces*; [Ishii 1989](https://doi.org/10.1002/cpa.3160420103), *On uniqueness and existence of viscosity solutions of fully nonlinear second-order elliptic PDE's*


### Second-Order Semijets, Touching Test Functions, Stability, and Monotone Change of Variable

`PaperLib.Analysis.Viscosity.Semijet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Viscosity/Semijet.lean) · 77 public theorems · 10 definitions · 1,454 lines

Foundational second-order viscosity calculus on real inner product and proper metric spaces: symmetric rank-one operators, upper and lower second-order semijets and their closures, smooth touching test functions, viscosity subsolution and supersolution equivalences, the Crandall–Lions stability lemma, and monotone $C^2$ changes of variable on semijets.

**Main declarations**

- `TauCeti.PDE.symmRankOne`, `TauCeti.PDE.IsDegenerateElliptic`, Loewner order helpers.
- `TauCeti.PDE.upperSemijet`, `TauCeti.PDE.lowerSemijet`, `TauCeti.PDE.closedUpperSemijet`, `TauCeti.PDE.closedLowerSemijet` with duality, monotonicity, shift, and positive scaling APIs.
- `TauCeti.PDE.TouchesFromAboveOn`, `TauCeti.PDE.TouchesFromBelowOn`, `TauCeti.PDE.StrictTouchesFromAboveOn`, `TauCeti.PDE.StrictTouchesFromBelowOn`, forward and quadratic realization bridges, `tfae_viscositySubsolution`, `tfae_viscositySupersolution`, and classical $C^2$ equivalences.
- `TauCeti.PDE.exists_touchesFromAboveOn_of_tendstoLocallyUniformlyOn` and `TauCeti.PDE.exists_touchesFromBelowOn_of_tendstoLocallyUniformlyOn`.
- `TauCeti.PDE.mem_upperSemijet_of_comp`, `TauCeti.PDE.mem_lowerSemijet_of_comp`, `TauCeti.PDE.mem_closedUpperSemijet_of_comp`, `TauCeti.PDE.mem_closedLowerSemijet_of_comp`.
- Non-vacuity and sharpness witnesses on $\mathbb{R}$.

**Literature-linked results**

- *theorem, exact match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.Viscosity.Semijet: second-order elliptic semijets J^{2,+-}, closed semijets, and C^2 touching test-function characterizations. (77 declarations; Crandall, Ishii & Lions 1992; Ishii & Lions 1990; Jensen 1988)

**Sources**: [Bardi & Capuzzo-Dolcetta 1997](https://doi.org/10.1007/978-0-8176-4755-1), *Optimal Control and Viscosity Solutions of Hamilton-Jacobi-Bellman Equations*; [Cannarsa & Sinestrari 2004](https://doi.org/10.1007/b138356), *Semiconcave Functions, Hamilton—Jacobi Equations, and Optimal Control*; [Crandall, Ishii & Lions 1992](https://doi.org/10.1090/s0273-0979-1992-00266-5), *User’s guide to viscosity solutions of second order partial differential equations*; [Crandall, Evans & Lions 1984](https://doi.org/10.1090/s0002-9947-1984-0732102-x), *Some properties of viscosity solutions of Hamilton-Jacobi equations*; [Ishii & Lions 1990](https://doi.org/10.1016/0022-0396(90)90068-z), *Viscosity solutions of fully nonlinear second-order elliptic partial differential equations*; [Jensen 1988](https://doi.org/10.1007/bf00281780), *The maximum principle for viscosity solutions of fully nonlinear second order partial differential equations*


### Stationary and Backward-Time First-Order Hamilton–Jacobi Viscosity Solutions

`PaperLib.Analysis.Viscosity.StationaryHJ` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Viscosity/StationaryHJ.lean) · 79 public theorems · 10 definitions · 1,368 lines

First-order viscosity solution theory for stationary and backward-time Hamilton–Jacobi equations in the Bardi–Capuzzo-Dolcetta and Crandall–Lions conventions:

1. **Stationary first-order Hamilton–Jacobi equations** $F(x, \nabla q(x)) = 0$ on $\Omega \subseteq E$ (`IsStationaryHJSubsolutionOn`, `IsStationaryHJSupersolutionOn`, `IsStationaryHJSolutionOn`), with negation duality, Bellman-sign characterizations, congruence, open-subdomain monotonicity, union gluing, strict-touching equivalence, classical $C^1$ consistency, and exact equivalence with time-independent evolutionary solutions on open nonempty time sets.
2. **Backward-time first-order Hamilton–Jacobi equations** $-\partial_t u(t, x) + F(x, \nabla_x u(t, x)) = 0$ both on arbitrary space-time sets $Q \subseteq \mathbb{R} \times E$ (`IsBackwardHJSubsolutionOnSet`, `IsBackwardHJSupersolutionOnSet`, `IsBackwardHJSolutionOnSet`) and on cylindrical domains $I \times \Omega$ (`IsBackwardHJSubsolutionOn`, `IsBackwardHJSupersolutionOn`, `IsBackwardHJSolutionOn`), together with cylindrical bridges, negation duality, Bellman-sign characterizations, exact time-reversal equivalence $v(s, x) = u(T - s, x)$, strict-touching equivalence, open-subdomain monotonicity, union gluing, and classical $C^1$ consistency.

**Main declarations**

- `Viscosity.IsStationaryHJSubsolutionOn`, `Viscosity.IsStationaryHJSupersolutionOn`, `Viscosity.IsStationaryHJSolutionOn`, `Viscosity.isStationaryHJSolutionOn_iff_classical`, `Viscosity.isStationaryHJSolutionOn_iff_evolutive`.
- `Viscosity.IsBackwardHJSubsolutionOnSet`, `Viscosity.IsBackwardHJSupersolutionOnSet`, `Viscosity.IsBackwardHJSolutionOnSet`, `Viscosity.IsBackwardHJSubsolutionOn`, `Viscosity.IsBackwardHJSupersolutionOn`, `Viscosity.IsBackwardHJSolutionOn`, `Viscosity.isBackwardHJSubsolutionOn_iff_evolutive_timeReversal`, `Viscosity.isBackwardHJSolutionOn_iff_evolutive_timeReversal`, `Viscosity.isBackwardHJSolutionOnSet_iff_classical`.
- `Viscosity.not_differentiableAt_eikonalCone_fin1`, `Viscosity.isStationaryHJSolutionOn_eikonalCone_fin1`, `Viscosity.not_isStationaryHJSolutionOn_neg_eikonalCone_fin1`.

**Literature-linked results**

- *theorem, exact match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.Viscosity.StationaryHJ: stationary and backward-time first-order Hamilton-Jacobi viscosity solutions and comparison uniqueness. (79 declarations; Crandall & Lions 1983; Crandall, Evans & Lions 1984; Bardi & Evans 1984)

**Sources**: [Bardi & Capuzzo-Dolcetta 1997](https://doi.org/10.1007/978-0-8176-4755-1), *Optimal Control and Viscosity Solutions of Hamilton-Jacobi-Bellman Equations*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Crandall & Lions 1983](https://doi.org/10.1090/s0002-9947-1983-0690039-8), *Viscosity Solutions of Hamilton-Jacobi Equations*; [Crandall, Evans & Lions 1984](https://doi.org/10.1090/s0002-9947-1984-0732102-x), *Some properties of viscosity solutions of Hamilton-Jacobi equations*; [Bardi & Evans 1984](https://doi.org/10.1016/0362-546x(84)90020-8), *On Hopf's formulas for solutions of Hamilton-Jacobi equations*


### Stationary First-Order Hamilton–Jacobi Viscosity Solutions

`PaperLib.Analysis.Viscosity.StationaryHJExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Viscosity/StationaryHJExt.lean) · 58 public theorems · 8 definitions · 1,363 lines

Flags: 1 formalization caveat

Foundational theory of viscosity subsolutions, supersolutions, and solutions for stationary first-order Hamilton–Jacobi equations $F(x, u(x), \nabla u(x)) = 0$ on real Hilbert spaces and finite-dimensional Euclidean spaces:

1. Local stationary first-order viscosity predicates (`IsFirstOrderViscositySubsolutionOn`, `IsFirstOrderViscositySupersolutionOn`, `IsFirstOrderViscositySolutionOn`) on $\Omega \subseteq E$ with `_def`, `@[simp, grind =]` `_iff`, negation duality, open-subdomain monotonicity, domain congruence, and equivalence with global $C^1$ strictly touching test functions via radial smooth cutoffs and quartic perturbations $\varphi_1 \pm \|\cdot - x_0\|^4$.
2. Crandall–Lions strict global extremum first-order viscosity predicates (`IsStrictGlobalFirstOrderSubsolution`, `IsStrictGlobalFirstOrderSupersolution`, `IsStrictGlobalFirstOrderSolution`) on $E$, together with their unconditional equivalence on finite-dimensional inner product spaces to `IsFirstOrderViscosity*On Set.univ` via a locally finite smooth radial majorant requiring zero growth restrictions on $u$.
3. Classical $C^1$ consistency on open subdomains $\Omega \subseteq E$ and globally on $E$.
4. Positive smooth multiplier change-of-variable equivalence (`mulTransformHamiltonian`) sending $u \mapsto \chi u$ for positive $C^1$ multipliers $\chi$ and positive prefactors $\alpha$, in both local and strict global viscosity formulations.
5. Nonsmooth $C^0 \setminus C^1$ corner witness $u(x) = -\|x\|$ on `EuclideanSpace ℝ (Fin 1)` solving $u(x) + \sqrt{\|\nabla u(x)\|^2 + 1} = -\|x\| + \sqrt{2}$, contrasted with $+\|x\|$ failing the viscosity supersolution inequality at the origin.

**Main declarations**

- `Viscosity.IsFirstOrderViscositySubsolutionOn`, `Viscosity.IsFirstOrderViscositySupersolutionOn`, `Viscosity.IsFirstOrderViscositySolutionOn`, `Viscosity.isFirstOrderViscositySubsolutionOn_iff_strict`, `Viscosity.isFirstOrderViscositySupersolutionOn_iff_strict`, `Viscosity.isFirstOrderViscositySolutionOn_iff_strict`.
- `Viscosity.IsStrictGlobalFirstOrderSubsolution`, `Viscosity.IsStrictGlobalFirstOrderSupersolution`, `Viscosity.IsStrictGlobalFirstOrderSolution`, `Viscosity.isStrictGlobalFirstOrderSubsolution_iff_isFirstOrderViscositySubsolutionOn_univ`, `Viscosity.isStrictGlobalFirstOrderSupersolution_iff_isFirstOrderViscositySupersolutionOn_univ`, `Viscosity.isStrictGlobalFirstOrderSolution_iff_isFirstOrderViscositySolutionOn_univ`.
- `Viscosity.isFirstOrderViscositySubsolutionOn_iff_classical`, `Viscosity.isFirstOrderViscositySupersolutionOn_iff_classical`, `Viscosity.isFirstOrderViscositySolutionOn_iff_classical`, `Viscosity.isStrictGlobalFirstOrderSolution_iff_classical`.
- `Viscosity.mulTransformHamiltonian`, `Viscosity.isFirstOrderViscositySubsolutionOn_iff_mulTransformHamiltonian`, `Viscosity.isFirstOrderViscositySupersolutionOn_iff_mulTransformHamiltonian`, `Viscosity.isFirstOrderViscositySolutionOn_iff_mulTransformHamiltonian`, `Viscosity.isStrictGlobalFirstOrderSubsolution_iff_mulTransformHamiltonian`, `Viscosity.isStrictGlobalFirstOrderSupersolution_iff_mulTransformHamiltonian`, `Viscosity.isStrictGlobalFirstOrderSolution_iff_mulTransformHamiltonian`.
- `Viscosity.isStrictGlobalFirstOrderSolution_neg_norm_fin1`, `Viscosity.not_contDiff_neg_norm_fin1`, `Viscosity.not_isStrictGlobalFirstOrderSupersolution_norm_fin1`, `Viscosity.not_isStrictGlobalFirstOrderSupersolution_norm_rhs_fin1`.

**Literature-linked results**

- *theorem, close match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.Viscosity.StationaryHJExt: stationary Hamilton-Jacobi multiplicative Kruzhkov transforms, viscosity stability, and uniqueness extensions. (58 declarations; Crandall, Evans & Lions 1984; Ishii 1987; Bardi & Da Lio 2001)

**Sources**: [Cannarsa & Sinestrari 2004](https://doi.org/10.1007/b138356), *Semiconcave Functions, Hamilton—Jacobi Equations, and Optimal Control*; [Bardi & Capuzzo-Dolcetta 1997](https://doi.org/10.1007/978-0-8176-4755-1), *Optimal Control and Viscosity Solutions of Hamilton-Jacobi-Bellman Equations*; [Crandall, Evans & Lions 1984](https://doi.org/10.1090/s0002-9947-1984-0732102-x), *Some properties of viscosity solutions of Hamilton-Jacobi equations*; [Ishii 1987](https://doi.org/10.1215/s0012-7094-87-05521-9), *Perron’s method for Hamilton-Jacobi equations*; [Bardi & Da Lio 2001](https://doi.org/10.1016/s0362-546x(99)00317-x), *Propagation of maxima and strong maximum principle for viscosity solutions of degenerate elliptic equations. I: Convex operators*


### Sup-Convolution, Inf-Convolution, Semiconvexity, and Jensen's Lemma

`PaperLib.Analysis.Viscosity.SupConvolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Viscosity/SupConvolution.lean) · 32 public theorems · 3 definitions · 1,129 lines

Flags: 1 formalization caveat

Quadratic sup-convolution and inf-convolution of bounded functions on real inner product spaces, together with their semiconvexity, local Lipschitz regularity, pointwise approximation, magic semijet transfer properties, and Jensen's measure-theoretic lemma for semiconvex functions.

**Main declarations**

- `TauCeti.PDE.supConvOn`, `TauCeti.PDE.infConvOn` with `_def`, negation duality, pointwise bounds, attainment on compact sets, displacement bounds, and convergence as $\varepsilon \to 0^+$.
- `TauCeti.PDE.convexOn_supConvOn_add_sq` and `TauCeti.PDE.concaveOn_infConvOn_sub_sq`: global $(1 / \varepsilon)$-semiconvexity of `supConvOn` and $(1 / \varepsilon)$-semiconcavity of `infConvOn`.
- `TauCeti.PDE.lipschitzOnWith_supConvOn` and `TauCeti.PDE.lipschitzOnWith_infConvOn`: explicit local Lipschitz regularity on bounded subsets.
- `TauCeti.PDE.mem_upperSemijet_of_supConvOn` and `TauCeti.PDE.mem_lowerSemijet_of_infConvOn`: the magic semijet transfer identities (`y = x + ε • p`, `(p, X) ∈ upperSemijet U u y`, and `-(1 / ε) • id ≤ X`, plus exact duals for `infConvOn`).
- `TauCeti.PDE.perturbedMaximizers`, `TauCeti.PDE.jensen_lemma_measure_pos`, `TauCeti.PDE.jensen_lemma_inter_measure_pos`, and `TauCeti.PDE.jensen_lemma_alexandrov`: Jensen's measure-theoretic lemma on finite-dimensional real inner product spaces with Haar measure, combining the Lipschitz slope-map argument with Alexandrov's theorem.
- Non-vacuity witnesses on $\mathbb{R}$.

**Literature-linked results**

- *theorem, exact match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.Viscosity.SupConvolution: quadratic sup-convolution and inf-convolution regularization, semiconvexity, and Aleksandrov twice-differentiability. (32 declarations; Lasry & Lions 1986; Crandall, Ishii & Lions 1992; Jensen 1988)

**Sources**: [Cannarsa & Sinestrari 2004](https://doi.org/10.1007/b138356), *Semiconcave Functions, Hamilton—Jacobi Equations, and Optimal Control*; [Fleming & Soner 2006](https://doi.org/10.1007/0-387-31071-1), *Controlled Markov Processes and Viscosity Solutions*; [Lasry & Lions 1986](https://doi.org/10.1007/bf02765025), *A remark on regularization in Hilbert spaces*; [Crandall, Ishii & Lions 1992](https://doi.org/10.1090/s0273-0979-1992-00266-5), *User’s guide to viscosity solutions of second order partial differential equations*; [Jensen 1988](https://doi.org/10.1007/bf00281780), *The maximum principle for viscosity solutions of fully nonlinear second order partial differential equations*


