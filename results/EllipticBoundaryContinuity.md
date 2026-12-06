# Elliptic Boundary Continuity

Area `PaperLib.Analysis.EllipticBoundaryContinuity` of DeepMind's PaperLib: 29 modules, 466 public theorems, 77 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AdjointComparison` | 21 | Formal Adjoint Ellipticity, Low-Dimensional Solvability, and Pointwise Comparison |
| `Barrier` | 41 | Elliptic Barriers, Harmonic Bridges, and Zaremba's Punctured-Ball Dichotomy |
| `BarrierNecessity` | 1 | Barrier Necessity for Wiener's Capacity Criterion |
| `BoundaryOscillation` | 13 | Zero-Extension Subsolutions and De Giorgi Boundary Oscillation Decay |
| `CapacitaryBounds` | 11 | Quantitative Upper Bounds for `a`-Capacitary Potentials |
| `CapacitaryLower` | 2 | Annulus Harnack Lower Bound and Ball Capacity Doubling |
| `CapacitaryPotential` | 49 | Capacitary Equilibrium Potentials for Symmetric Uniformly Elliptic Operators |
| `ContinuousRepresentative` | 32 | Continuous Zero-Boundary Sobolev Representatives and Global Hölder Patching |
| `Counterexamples` | 8 | Sharpness and Non-Vacuity Counterexamples for Elliptic Boundary Continuity |
| `EquilibriumMeasure` | 5 | Equilibrium Measure of Capacitary Potentials |
| `ExteriorCone` | 30 | Angular-Exponential Conical Barriers and Non-Convex Corner Separation |
| `ExteriorDensity` | 32 | Exterior Measure Density, Corkscrew Balls, and Lipschitz Boundaries |
| `ExteriorSphere` | 35 | Radial Power Barriers and Exterior Sphere Geometry |
| `GreenPotential` | 44 | Unit-Ball Green Potentials of Finite Measures |
| `InteriorDensity` | 17 | Interior Measure Density, Frontier Distance, and Boundary Collar Volume |
| `Modulus/BoundaryRegularity` | 12 | Exterior-Sphere and Exterior-Cone Boundary Regularity and Dirichlet Solvability |
| `Modulus/Comparison` | 7 | Quantitative Perron Barrier Moduli and Bouligand Comparison |
| `StampacchiaRegularity/HolderContinuity` | 15 | Stampacchia--De Giorgi--Nash--Moser Global Boundary Continuity and Hölder Regularity |
| `StampacchiaRegularity/OscillationUpgrade` | 6 | Sobolev Coercivity, Reaction Absorption, and Pointwise Oscillation Upgrade |
| `WienerBarrier` | 2 | Wiener Barrier Construction and Littman--Stampacchia--Weinberger Equivalence |
| `WienerCriterion` | 11 | Wiener's Capacity Criterion and the Littman--Stampacchia--Weinberger Theorem |
| `WienerCriterion/BarrierConstruction` | 1 | Necessity, Barrier Construction, and Wiener's Criterion |
| `WienerCriterion/CapacitaryPotential` | 4 | Classical and Sobolev Capacitary Potentials in the Unit Ball |
| `WienerCriterion/Capacity` | 17 | Variational Dirichlet 2-Capacity and Dyadic Wiener Capacity Series |
| `WienerCriterion/CapacityScaling` | 17 | Scaling Invariance and Outer Regularity of Variational Dirichlet Capacity |
| `WienerCriterion/DivRegular` | 6 | Divergence-Form Regular Boundary Points and Sharpness Witnesses (under standard Lean axioms) |
| `WienerCriterion/EquilibriumMeasure` | 9 | Equilibrium Measures and Continuous Capacitary Potentials |
| `WienerCriterion/GreenBounds` | 14 | Energy-Capacity Identity, Equilibrium Functional, and Green Bounds |
| `WienerRegularity` | 4 | Wiener Criterion for Divergence-Form Uniformly Elliptic Operators |

### Formal Adjoint Ellipticity, Low-Dimensional Solvability, and Pointwise Comparison

`PaperLib.Analysis.EllipticBoundaryContinuity.AdjointComparison` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/EllipticBoundaryContinuity/AdjointComparison.lean) · 21 public theorems · 5 definitions · 973 lines

This module develops the formal adjoint coefficient field `adjointMatrixField` for divergence-form elliptic operators, proves adjoint ellipticity/measurability invariance, zero-drift transposition, and Green's duality identity, establishes `L^p(Ω, μ)` (`p ≥ 6/5`, `1 ≤ n ≤ 3`) and 1D `L^1((a₀, b₀))` Lax--Milgram solvability with continuous zero-boundary representatives, and proves global pointwise comparison and maximum principles on `ℝ^n`.

**Main declarations**

- `TauCeti.PDE.adjointMatrixField`: pointwise transpose `(a x)ᵀ` of `a : X → Matrix n n ℝ`, with `@[simp, grind =]` API, and 2D symmetric and nonsymmetric uniformly elliptic witnesses.
- `TauCeti.PDE.uniformlyEllipticOn_adjointMatrixField_iff`, `TauCeti.PDE.aestronglyMeasurable_adjointMatrixField_iff`, `TauCeti.PDE.energyFormH1_adjointMatrixField_zero_drift`, `TauCeti.PDE.setIntegral_mul_value_eq_of_adjointMatrixField`: adjoint invariance, zero-drift energy transposition, and Green's duality identity `∫_Ω g u dμ = ∫_Ω f p dμ`.
- `TauCeti.PDE.UniformlyEllipticOn.exists_constant_low_dim_dirichlet`, `TauCeti.PDE.UniformlyEllipticOn.existsUnique_energyFormH1_eq_of_card_le_three`: quantitative `W_0^{1,2}` bounds and unique solvability for `f ∈ L^p(Ω, μ)` (`p ≥ 6/5`, `1 ≤ n ≤ 3`).
- `TauCeti.PDE.intervalEnergyForm`, `TauCeti.PDE.exists_constant_interval_dirichlet_L1`, `TauCeti.PDE.existsUnique_intervalEnergyForm_eq_setIntegral_of_integrableOn`: 1D `L^1((a₀, b₀))` Dirichlet solvability, continuous zero-boundary representative, and `dirichletSupNorm` bound.
- `TauCeti.PDE.UniformlyEllipticOn.isContinuousRepresentative_le_of_energyFormH1_le`, `TauCeti.PDE.UniformlyEllipticOn.isContinuousRepresentative_le_of_ae_le_bounded`, `TauCeti.PDE.UniformlyEllipticOn.isContinuousRepresentative_nonneg_of_ae_nonneg_bounded`, `TauCeti.PDE.UniformlyEllipticOn.isContinuousRepresentative_le_of_ae_le_memLp`, `TauCeti.PDE.UniformlyEllipticOn.isContinuousRepresentative_nonneg_of_ae_nonneg_memLp`: global pointwise comparison and nonnegativity on `ℝ^n`.

**Literature-linked results**

- *theorem, close match* — Proves measurability and uniform-ellipticity invariance of adjoint matrix fields, low-dimensional and 1D Lax-Milgram solvability, and pointwise comparison principles. (21 declarations; Stampacchia 1965)

**Sources**: [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Stampacchia 1965](https://doi.org/10.5802/aif.204), *Le problème de Dirichlet pour les équations elliptiques du second ordre à coefficients discontinus*


### Elliptic Barriers, Harmonic Bridges, and Zaremba's Punctured-Ball Dichotomy

`PaperLib.Analysis.EllipticBoundaryContinuity.Barrier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/EllipticBoundaryContinuity/Barrier.lean) · 41 public theorems · 3 definitions · 805 lines

This module develops classical differential barriers (`TauCeti.PDE.IsEllipticBarrier`) and strong differential barriers (`TauCeti.PDE.IsStrongEllipticBarrier`) for second-order linear operators in non-divergence form `ℒ_{a,b,0}` on `ℝⁿ`, establishes their domain monotonicity, conic combination stability, and concave increasing post-composition stability, connects Laplacian differential barriers to continuous superharmonic Perron barriers (`TauCeti.IsBarrier`), constructs the explicit smooth quadratic ball barrier (`TauCeti.PDE.ballQuadraticBarrier`), and proves Zaremba's sharp dimensional dichotomy characterizing boundary regularity of the punctured ball `B_R(x₀) \ {x₀}` at `x₀` by `n ≤ 1`.

**Main declarations**

- `TauCeti.PDE.IsEllipticBarrier`: classical `C²(Ω) ∩ C⁰(closure Ω)` differential barrier at `ξ` relative to `Ω` satisfying `w(ξ) = 0`, `w > 0` on `closure Ω \ {ξ}`, and `ℒ_{a,b,0} w ≤ 0` on `Ω`.
- `TauCeti.PDE.IsStrongEllipticBarrier`: strong differential barrier satisfying the uniform strict supersolution bound `ℒ_{a,b,0} w ≤ -1` on `Ω`.
- `TauCeti.PDE.IsEllipticBarrier.smul_add_smul`, `TauCeti.PDE.IsStrongEllipticBarrier.smul_add_smul_of_isEllipticBarrier`, `TauCeti.PDE.isStrongEllipticBarrier_inv_smul_of_le_neg`: conic stability and strong normalization of elliptic barriers.
- `TauCeti.PDE.IsEllipticBarrier.comp_of_concave`: concave increasing `C²((0, ∞)) ∩ C⁰([0, ∞))` post-composition stability of elliptic barriers under nonnegative principal quadratic form.
- `TauCeti.PDE.IsEllipticBarrier.isBarrier`: every classical Laplacian barrier on an open set `Ω` is a continuous superharmonic Perron barrier (`TauCeti.IsBarrier Ω ξ w`).
- `TauCeti.PDE.ballQuadraticBarrier`, `TauCeti.PDE.isStrongEllipticBarrier_ballQuadraticBarrier`: explicit quadratic polynomial strong barrier on `Metric.ball x₀ R` at `ξ ∈ Metric.sphere x₀ R` with exact Laplacian `-1` and quadratic lower bound `(2 n)⁻¹ ‖x - ξ‖²` on `Metric.closedBall x₀ R`.
- `TauCeti.PDE.exists_isBarrier_punctured_ball_iff`, `TauCeti.PDE.not_exists_harmonicOnNhd_punctured_ball_eqOn_dist`: Zaremba's punctured-ball regularity dichotomy (`∃ w, IsBarrier (B_R(x₀) \ {x₀}) x₀ w ↔ n ≤ 1`) and non-existence of a classical harmonic Dirichlet solution for boundary datum `dist · x₀` when `2 ≤ n`.

**Literature-linked results**

- *theorem, close match* — Proves barrier monotonicity, conic and concave-composition stability, equivalence with superharmonic Perron barriers, and strong quadratic ball barriers. (35 declarations; Gilbarg & Trudinger 2001)
- *theorem, close match* — Establishes Zarembas punctured-ball dichotomy showing the sharp radial harmonic non-existence obstruction for classical barriers at isolated boundary points. (6 declarations; Zaremba 1911)

**Sources**: [Kellogg 1967](https://doi.org/10.1007/978-3-642-86748-4), *Foundations of Potential Theory*; [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Zaremba 1911](https://doi.org/10.1007/bf02393130), *Sur le principe de Dirichlet*


### Barrier Necessity for Wiener's Capacity Criterion

`PaperLib.Analysis.EllipticBoundaryContinuity.BarrierNecessity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/EllipticBoundaryContinuity/BarrierNecessity.lean) · 1 public theorems · 5 definitions · 972 lines

This module proves the necessity half of Wiener's criterion for classical harmonic barriers: if a boundary point $x_0 \in \partial\Omega$ of a bounded open set $\Omega \subseteq \mathbb{R}^\iota$ ($|\iota| \ge 3$) admits a Perron barrier (`TauCeti.IsBarrier`), then $\Omega$ satisfies Wiener's capacity divergence condition at $x_0$ (`MeasureTheory.HasWienerConditionAt`).

**Main declarations**

- `TauCeti.PDE.exists_isBarrier_imp_hasWienerConditionAt`: existence of a classical harmonic barrier at $x_0 \in \partial\Omega$ implies Wiener's capacity divergence condition at $x_0$.

**Literature-linked results**

- *theorem, close match* — Proves the necessity direction of Wieners criterion showing that existence of a Perron barrier implies dyadic capacity divergence. (1 declaration; Wiener 1924)

**Sources**: [Doob 1984](https://doi.org/10.1007/978-1-4612-5208-5), *Classical Potential Theory and Its Probabilistic Counterpart*; [Wiener 1924](https://doi.org/10.1002/sapm192433127), *The Dirichlet Problem*


### Zero-Extension Subsolutions and De Giorgi Boundary Oscillation Decay

`PaperLib.Analysis.EllipticBoundaryContinuity.BoundaryOscillation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/EllipticBoundaryContinuity/BoundaryOscillation.lean) · 13 public theorems · 3 definitions · 995 lines

Zero-extension weak subsolutions and boundary De Giorgi--Stampacchia oscillation decay for nonsymmetric second-order divergence-form uniformly elliptic equations. Extending `(H - k₀)⁺ ∈ W_0^{1,2}(Ω, μ)` (`k₀ ≥ 0`) by zero across `∂Ω` and extending `a` outside `Ω ∩ B` by `λ • 1` yields a global weak subsolution on `B`, forcing geometric contraction and power-law boundary decay under exterior ball measure density.

**Main declarations**

- `TauCeti.PDE.extendEllipticMatrix`, `TauCeti.PDE.UniformlyEllipticOn.extendEllipticMatrix_univ`, `MeasureTheory.AEStronglyMeasurable.extendEllipticMatrix`, `TauCeti.PDE.exists_extendEllipticMatrix_uniformlyEllipticOn_univ`.
- `TauCeti.PDE.energyFormH1_extendByZeroL_posPartAbove_nonpos`: zero-extending `(H - k₀)⁺` (`k₀ ≥ 0`) of a weak subsolution on `Ω ∩ B` yields a global weak subsolution on `B`.
- `TauCeti.PDE.exists_ae_abs_value_le_one_sub_mul_of_ball_diff`, `TauCeti.PDE.exists_ae_abs_value_le_mul_div_rpow_of_ball_diff`, `TauCeti.PDE.exists_ae_abs_value_le_mul_div_rpow_of_hasExteriorMeasureDensityAt`: homogeneous De Giorgi boundary contraction and power-law decay.
- `TauCeti.PDE.exists_ae_abs_value_le_mul_div_rpow_add_of_memLp_boundary`, `TauCeti.PDE.exists_ae_abs_value_le_mul_div_rpow_add_of_hasExteriorMeasureDensityAt`: inhomogeneous De Giorgi--Stampacchia boundary decay (`f ∈ Lʳ`, `r > max(1, n/2)`).

**Literature-linked results**

- *theorem, close match* — Proves global zero-extension subsolution inequalities and geometric De Giorgi-Stampacchia boundary oscillation decay under exterior ball density. (13 declarations; Stampacchia 1965)

**Sources**: [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Stampacchia 1965](https://doi.org/10.5802/aif.204), *Le problème de Dirichlet pour les équations elliptiques du second ordre à coefficients discontinus*


### Quantitative Upper Bounds for `a`-Capacitary Potentials

`PaperLib.Analysis.EllipticBoundaryContinuity.CapacitaryBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/EllipticBoundaryContinuity/CapacitaryBounds.lean) · 11 public theorems · 0 definitions · 798 lines

This module establishes the level-set energy identity, weak-$L^{n/(n-2)}$ tail bound, layer-cake $L^1$ ball integral bound, and local $L^\infty$ upper bound for `TauCeti.PDE.capPotential` in dimension $n \ge 3$:

1. **Level-set truncation energy identity** (`TauCeti.PDE.capPotential_energy_w1pTrunc_eq`): for every $t \in [0, 1]$, $a(T_t w, T_t w) = t \, a(w, w)$, where $T_t w = \min(w, t)$.
2. **Weak-$L^{n/(n-2)}$ level-set estimate** (`TauCeti.PDE.capPotential_meas_level_le`) and **layer-cake $L^1$ ball integral bound** (`TauCeti.PDE.capPotential_setIntegral_ball_le`).
3. **$L^\infty$ local upper bound** (`TauCeti.PDE.exists_capPotential_ae_le_mul_cap_div`): away from the condenser $K$, $w \le C \, \mathrm{cap}_2(K, B) / r^{n-2}$ a.e. on $B_r(x_0)$.
4. **Constant-shift energy identities** (`TauCeti.PDE.energyFormH1_sub_const_left`, `TauCeti.PDE.energyFormH1_const_sub_smul_left`) and **concentric ball capacity scaling** (`TauCeti.PDE.lsw_cap_closedBall_eq_rpow_mul`).

**Public declarations** (extracted from source; the module docstring lists none)

`w1pTrunc_sub_smul_mem_range_extendByZeroL`, `capPotential_energy_w1pTrunc_eq`, `capPotential_meas_level_le`, `capPotential_setIntegral_ball_le`, `exists_capPotential_ae_le_mul_cap_div`, `w1p_value_const_ae`, `w1p0_extendByZeroL_nonneg_ae`, `w1p_value_restrictL_extendByZeroL_ae`, `energyFormH1_sub_const_left`, `energyFormH1_const_sub_smul_left`, `lsw_cap_closedBall_eq_rpow_mul`

**Literature-linked results**

- *theorem, close match* — Proves level-set truncation energy identities, weak-L^{n/(n-2)} tail estimates, local L^infty upper bounds, and closed-ball capacity evaluations. (11 declarations; Littman, Stampacchia & Weinberger 1963)

**Sources**: [Malý & Ziemer 1997](https://doi.org/10.1090/surv/051), *Fine Regularity of Solutions of Elliptic Partial Differential Equations*; [Littman, Stampacchia & Weinberger 1963](https://openalex.org/W2002996216), *Regular points for elliptic equations with discontinuous coefficients*


### Annulus Harnack Lower Bound and Ball Capacity Doubling

`PaperLib.Analysis.EllipticBoundaryContinuity.CapacitaryLower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/EllipticBoundaryContinuity/CapacitaryLower.lean) · 2 public theorems · 0 definitions · 1,438 lines

This module establishes the quantitative Littman--Stampacchia--Weinberger lower bound for `TauCeti.PDE.capPotential` in dimension $n \ge 3$, together with ball capacity doubling:

1. **Annulus Harnack + Caccioppoli lower bound** (`TauCeti.PDE.exists_mul_cap_div_le_capPotential_ae`): for $K \subseteq \overline{B}_r(x_0)$ in $B_{4r}(x_0)$, $c \, \mathrm{cap}_2(K, B_{4r}(x_0)) / r^{n-2} \le w$ a.e. on $B_{2r}(x_0)$.
2. **Ball capacity doubling** (`TauCeti.PDE.exists_dirichletCapacity_ball_two_le_mul_four`): $\mathrm{cap}_2(E, B_{2r}(x_0)) \le C_{\mathrm{dbl}} \, \mathrm{cap}_2(E, B_{4r}(x_0))$ for $E \subseteq \overline{B}_r(x_0)$.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_mul_cap_div_le_capPotential_ae`, `exists_dirichletCapacity_ball_two_le_mul_four`

**Literature-linked results**

- *theorem, close match* — Proves the annulus Harnack-Caccioppoli lower bound for capacitary potentials and capacity doubling on concentric Euclidean balls. (2 declarations; Littman, Stampacchia & Weinberger 1963)

**Sources**: [Malý & Ziemer 1997](https://doi.org/10.1090/surv/051), *Fine Regularity of Solutions of Elliptic Partial Differential Equations*; [Littman, Stampacchia & Weinberger 1963](https://openalex.org/W2002996216), *Regular points for elliptic equations with discontinuous coefficients*


### Capacitary Equilibrium Potentials for Symmetric Uniformly Elliptic Operators

`PaperLib.Analysis.EllipticBoundaryContinuity.CapacitaryPotential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/EllipticBoundaryContinuity/CapacitaryPotential.lean) · 49 public theorems · 5 definitions · 1,490 lines

This module develops the variational $a$-capacitary equilibrium potential for a compact condenser $K \subseteq B$ inside a finite-measure open set $B \subseteq \mathbb{R}^\iota$ and a symmetric measurable uniformly $(\lambda, \Lambda)$-elliptic coefficient matrix field $a$.

**Main declarations**

- `TauCeti.PDE.w1pInf`, `TauCeti.PDE.w1pTrunc`: Sobolev pointwise infimum and upper truncation.
- `TauCeti.PDE.capSmoothSet`, `TauCeti.PDE.capAdmissibleSet`: smooth and $W_0^{1,2}$-closed capacitary obstacle classes.
- `TauCeti.PDE.mem_capAdmissibleSet_of_ae_ge_one_nhd`: mollification membership criterion.
- `TauCeti.PDE.existsUnique_capPotential`, `TauCeti.PDE.capPotential`: existence, uniqueness, and canonical choice of the $a$-capacitary equilibrium potential, with variational inequality, two-sided capacity comparison, $[0, 1]$ bounds, supersolution/harmonicity, comparison, and subadditivity.

**Literature-linked results**

- *theorem, close match* — Establishes existence, uniqueness, variational inequalities, energy-capacity comparability, and subsolution/supersolution properties of a-capacitary potentials. (49 declarations; Littman, Stampacchia & Weinberger 1963)

**Sources**: [Ziemer 1989](https://doi.org/10.1007/978-1-4612-1015-3), *Weakly Differentiable Functions*; [Littman, Stampacchia & Weinberger 1963](https://openalex.org/W2002996216), *Regular points for elliptic equations with discontinuous coefficients*


### Continuous Zero-Boundary Sobolev Representatives and Global Hölder Patching

`PaperLib.Analysis.EllipticBoundaryContinuity.ContinuousRepresentative` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/EllipticBoundaryContinuity/ContinuousRepresentative.lean) · 32 public theorems · 3 definitions · 814 lines

Flags: 2 formalization caveats

This module develops continuous zero-boundary representatives for homogeneous Dirichlet Sobolev classes `W^{1,p}_0(Ω, μ)` on finite-dimensional real inner product spaces, establishes the converse zero-trace characterization and essential supremum norm identity on bounded open domains, proves the geometric global Hölder patching theorem combining interior Hölder oscillation bounds with boundary power-law decay, and constructs the canonical one-dimensional `W^{1,2}_0((a, b))` continuous zero-boundary representative with sharp `1/2`-Hölder and uniform gradient bounds.

**Main declarations**

- `TauCeti.closureSupNorm`: the closure supremum norm `sup_{x ∈ closure S} |g x|`.
- `TauCeti.W1p0.IsContinuousRepresentative`: predicate asserting that `uc : E → ℝ` is continuous on `closure Ω`, vanishes outside `Ω`, and agrees `μ`-almost everywhere on `Ω` with `u ∈ W^{1,p}_0`.
- `TauCeti.W1p0.dirichletSupNorm`: combined Dirichlet--uniform norm `‖u‖_{W^{1,p}} + ‖uc‖_{C(Ω̄)}`.
- `TauCeti.W1p0.IsContinuousRepresentative.continuous`, `TauCeti.W1p0.IsContinuousRepresentative.unique`: global continuity on `E` and pointwise uniqueness of continuous zero-boundary representatives.
- `TauCeti.W1p.exists_mem_w1p0Submodule_and_isContinuousRepresentative`: converse zero-trace characterization on bounded open sets for `1 ≤ p < ∞`.
- `TauCeti.W1p0.IsContinuousRepresentative.memLp_top`, `TauCeti.W1p0.IsContinuousRepresentative.toReal_eLpNorm_top_eq`: `L^∞(Ω, μ)` membership and equality `‖u‖_{L^∞(Ω, μ)} = ‖uc‖_{C(Ω̄)}` on bounded open sets.
- `TauCeti.exists_holderWith_of_interior_and_boundary_decay`, `TauCeti.exists_holderWith_of_interior_and_min_boundary_decay`: global `α`-Hölder regularity on all of `E` from interior ball Hölder estimates and boundary power-law decay.
- `TauCeti.W1p0.exists_isContinuousRepresentative_Ioo`: existence, global `1/2`-Hölder bound, and sharp `√((b - a) / 2)` uniform bound for `u ∈ W^{1,2}_0((a, b))`.

**Literature-linked results**

- *theorem, close match* — Proves uniqueness, algebraic stability, converse zero-trace characterizations, 1D continuous embeddings, and global Holder patching theorems. (32 declarations; Stampacchia 1965)

**Sources**: [Ziemer 1989](https://doi.org/10.1007/978-1-4612-1015-3), *Weakly Differentiable Functions*; [Stampacchia 1965](https://doi.org/10.5802/aif.204), *Le problème de Dirichlet pour les équations elliptiques du second ordre à coefficients discontinus*


### Sharpness and Non-Vacuity Counterexamples for Elliptic Boundary Continuity

`PaperLib.Analysis.EllipticBoundaryContinuity.Counterexamples` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/EllipticBoundaryContinuity/Counterexamples.lean) · 8 public theorems · 0 definitions · 810 lines

This module establishes the joint non-vacuity of the Stampacchia--De Giorgi--Nash--Moser boundary continuity hypotheses and the independent necessity of both uniform exterior measure density and supercritical source integrability $r > n / 2$ for global uniform bounds up to the boundary:

1. **Nontrivial positive witness (`\label{prop:ebc-sharpness-counterexamples}`(a))**: on the planar unit disk $B_1(0) \subseteq \mathbb{R}^2$ with $a \equiv I_2$, $c \equiv 1$, and $f \equiv 1 \in L^2(B_1(0))$ (more generally on any open ball $B_R(c_0) \subseteq \mathbb{R}^\iota$ in low dimensions $|\iota| < 4$), all geometric, ellipticity, reaction, and supercritical $L^2$ integrability hypotheses hold simultaneously, the homogeneous Dirichlet problem admits a unique nonzero weak solution $u \in W_0^{1,2}$, and every continuous zero-boundary representative of $u$ has strictly positive closure supremum norm $\|u_{\mathrm{cont}}\|_{C(\overline{\Omega})} > 0$.
2. **Necessity of exterior measure density (`\label{prop:ebc-sharpness-counterexamples}`(b))**: on the three-dimensional punctured unit ball $\Omega = B_1(0) \setminus \{0\} \subseteq \mathbb{R}^3$ (and in every dimension $|\iota| \ge 3$), $\Omega$ is bounded and open with $0 \in \partial\Omega$ failing exterior measure density, yet capacity vanishing of $\{0\}$ places the smooth radial bump restriction $u = \varphi|_\Omega$ inside $W_0^{1,2}(\Omega)$ as a weak Dirichlet solution of $-\Delta u = f$ with $f = -\Delta \varphi \in L^\infty(\Omega) \cap \bigcap_{r} L^r(\Omega)$ admitting no continuous zero-boundary representative on $\overline{\Omega}$.
3. **Necessity of supercritical integrability $r > n / 2$ (`\label{prop:ebc-sharpness-counterexamples}`(c))**: in every dimension $n = |\iota| \ge 1$ and for every subcritical exponent $0 < r < n / 2$ (including $1 \le r < n / 2$), rescaling a smooth compactly supported bump $\varphi_\varepsilon(x) = \varphi_0(x / \varepsilon)$ on $B_1(0)$ forces $\|-\Delta \varphi_\varepsilon\|_{L^r(B_1(0))} = \varepsilon^{n/r - 2} \|-\Delta \varphi_0\|_{L^r(\mathbb{R}^n)} \to 0$ as $\varepsilon \downarrow 0$ while $\|\varphi_\varepsilon\|_{C(\overline{B_1(0)})} \ge 1$, ruling out any uniform $L^r \to C(\overline{B_1(0)})$ a priori estimate even across smooth compactly supported Poisson solutions.

**Main declarations**

- `TauCeti.PDE.existsUnique_dirichlet_witness_ball_of_card_lt_four`, `TauCeti.PDE.existsUnique_dirichlet_witness_unitDisk2D`: joint non-vacuity and strictly positive `closureSupNorm` witness for the homogeneous Dirichlet problem on low-dimensional Euclidean balls and on the planar unit disk $B_1(0) \subseteq \mathbb{R}^2$.
- `TauCeti.PDE.exists_puncturedBall_not_exists_isContinuousRepresentative_of_three_le_card`, `TauCeti.PDE.exists_puncturedBall3D_not_exists_isContinuousRepresentative`: punctured-ball Poisson weak Dirichlet solution in $W_0^{1,2}(B_1(0) \setminus \{0\})$ with $L^\infty$ (and arbitrary $L^r$) source admitting no continuous zero-boundary representative in dimensions $|\iota| \ge 3$ and specifically in $\mathbb{R}^3$.
- `TauCeti.PDE.not_exists_closureSupNorm_le_of_two_mul_lt_card_testFunction`, `TauCeti.PDE.not_exists_closureSupNorm_le_of_two_mul_lt_card`, `TauCeti.PDE.not_exists_closureSupNorm_le_of_one_le_of_two_mul_lt_card_testFunction`, `TauCeti.PDE.not_exists_closureSupNorm_le_of_one_le_of_two_mul_lt_card`: impossibility of uniform $L^r(B_1(0)) \to C(\overline{B_1(0)})$ bounds for smooth compactly supported and $W_0^{1,2}(B_1(0))$ Poisson solutions whenever $0 < r$ (or $1 \le r$) and $2 r < |\iota|$.

**Literature-linked results**

- *theorem, close match* — Constructs positive solvability witnesses and counterexamples proving necessity of exterior measure density and supercritical source integrability. (8 declarations; Stampacchia 1965)

**Sources**: [Malý & Ziemer 1997](https://doi.org/10.1090/surv/051), *Fine Regularity of Solutions of Elliptic Partial Differential Equations*; [Stampacchia 1965](https://doi.org/10.5802/aif.204), *Le problème de Dirichlet pour les équations elliptiques du second ordre à coefficients discontinus*


### Equilibrium Measure of Capacitary Potentials

`PaperLib.Analysis.EllipticBoundaryContinuity.EquilibriumMeasure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/EllipticBoundaryContinuity/EquilibriumMeasure.lean) · 5 public theorems · 3 definitions · 1,499 lines

This module constructs the Riesz equilibrium measure $\nu$ associated with the Laplacian capacitary potential $w_K \in W_0^{1,2}(B)$ of a compact subset $K \subseteq B$ in a finite-volume open set $B \subseteq \mathbb{R}^\iota$. In $\mathbb{R}^n$ ($n \ge 3$) on the unit ball $B_1$, for $K \subseteq \overline{B}_{1/4}$, it identifies the unit-ball Green potential $G_{B_1}\nu$ with $w_K$ almost everywhere on $B_1$ via Weyl's lemma and a radial annulus barrier, deduces the pointwise upper bound $G_{B_1}\nu \le 1$ on $B_1$ and explicit outer decay, and proves that $G_{B_1}\nu(0) = 1$ when $K = \Omega^c \cap \overline{B}_\rho$ at a Wiener point $0$ of $\Omega$.

**Main declarations**

- `PaperLib.Analysis.EllipticBoundaryContinuity.lapCapPot`: Laplacian capacitary potential of a compact subset $K \subseteq B$ in a finite-volume open set $B \subseteq \mathbb{R}^\iota$.
- `PaperLib.Analysis.EllipticBoundaryContinuity.exists_compact_cutoff`: smooth compactly supported cutoff in $B$ equal to $1$ on a neighborhood of $K$.
- `PaperLib.Analysis.EllipticBoundaryContinuity.energyFormH1_capPotential_cutoff`: identity equating the Dirichlet energy pairing of `lapCapPot` against a cutoff with `dirichletCapacity`.
- `PaperLib.Analysis.EllipticBoundaryContinuity.exists_equilibriumMeasure_of_capPotential`: Riesz equilibrium measure of a compact subset $K \subseteq B$ in a finite-volume open set $B$.
- `PaperLib.Analysis.EllipticBoundaryContinuity.greenPot_le_equilibriumDecayConst`: explicit outer decay bound for equilibrium Green potentials of compact subsets of $\overline{B}_\rho$.
- `PaperLib.Analysis.EllipticBoundaryContinuity.exists_wiener_equilibriumMeasure`: equilibrium measure of $\Omega^c \cap \overline{B}_\rho$ at a Wiener point $0$ of $\Omega$ satisfying $G_{B_1}\nu(0) = 1$, $G_{B_1}\nu \le 1$ on $B_1$, and explicit outer decay.

**Literature-linked results**

- *theorem, close match* — Constructs the Riesz equilibrium measure of a capacitary potential on general finite-volume open sets and proves unit-ball Green-potential bounds. (6 declarations; Grüter & Widman 1982)

**Sources**: [Landkof 1972](https://doi.org/10.1007/978-3-642-65183-0), *Foundations of Modern Potential Theory*; [Grüter & Widman 1982](https://doi.org/10.1007/bf01166225), *The Green function for uniformly elliptic equations*


### Angular-Exponential Conical Barriers and Non-Convex Corner Separation

`PaperLib.Analysis.EllipticBoundaryContinuity.ExteriorCone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/EllipticBoundaryContinuity/ExteriorCone.lean) · 30 public theorems · 4 definitions · 1,119 lines

This module develops the local exterior cone condition (`TauCeti.PDE.HasExteriorConeAt`), its geometric relations with exterior spheres, punctured balls, and the non-convex planar L-shaped disk (`TauCeti.PDE.planarLShapedDisk`), and the Miller–Lieberman universal angular-exponential conical barrier (`TauCeti.PDE.coneBarrier`) for second-order uniformly elliptic operators in non-divergence form in dimension `n ≥ 2`.

**Main declarations**

- `TauCeti.PDE.HasExteriorConeAt`: local exterior cone condition at `ξ` with unit axis `ν`, cosine bound `κ < 1`, and radius `ρ > 0`.
- `TauCeti.PDE.hasExteriorConeAt_of_exterior_sphere`: an exterior ball of radius `R` implies an exterior cone with cosine bound `1 / 2` and radius `R`.
- `TauCeti.PDE.not_hasExteriorConeAt_punctured_ball`: punctured balls in `ℝⁿ` fail the exterior cone condition at their puncture.
- `TauCeti.PDE.planarLShapedDisk`: the non-convex three-quadrant planar L-shaped disk, satisfying the exterior cone condition at every frontier point while failing any local exterior sphere condition at the re-entrant origin.
- `TauCeti.PDE.coneBarrier`: Miller–Lieberman angular-exponential conical profile `Ψ(x) = ‖x - ξ‖^p (K - exp(γ ⟪x - ξ, ν⟫ / ‖x - ξ‖))`.
- `TauCeti.PDE.exists_angular_profile_hessian_le`: uniform principal-part concavity bound `∑ᵢ ∑ⱼ Aᵢⱼ D²ψ_γ(z)(eᵢ, eⱼ) ≤ -c₁ ‖z‖⁻²` for the zero-homogeneous angular profile on cones.
- `TauCeti.PDE.exists_coneBarrier_strong_supersolution`: Miller–Lieberman universal conical barrier theorem yielding `(ℒ_{a,b,0} Ψ)(x) ≤ -c₀ ‖x - ξ‖^(p - 2) ≤ -c₀ ρ₁^(p - 2) < 0`.

**Literature-linked results**

- *theorem, close match* — Proves geometric exterior-cone comparisons, planar corner separation, and strong supersolution bounds for angular-exponential conical barriers. (30 declarations; Miller 1967)

**Sources**: [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Miller 1967](https://doi.org/10.1007/bf02412230), *Barriers on cones for uniformly elliptic operators*


### Exterior Measure Density, Corkscrew Balls, and Lipschitz Boundaries

`PaperLib.Analysis.EllipticBoundaryContinuity.ExteriorDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/EllipticBoundaryContinuity/ExteriorDensity.lean) · 32 public theorems · 2 definitions · 767 lines

This module formulates the scale-invariant pointwise and uniform exterior measure density conditions on metric-measure spaces, establishes parameter and domain monotonicity, density upper bounds at topological boundary points, and measure-preserving isometric invariance together with one-dimensional interval, slit-union, and punctured-ball witnesses, and proves that Lipschitz boundary graph charts carry explicit exterior corkscrew balls and hence uniform exterior measure density on bounded Lipschitz domains and Euclidean balls.

**Main declarations**

- `MeasureTheory.HasExteriorMeasureDensityAt`, `MeasureTheory.HasExteriorMeasureDensity`: pointwise and uniform exterior measure density conditions with `@[simp]` unfolding API and restricted-complement measure bounds.
- `MeasureTheory.HasExteriorMeasureDensityAt.mono_params`, `MeasureTheory.HasExteriorMeasureDensity.mono_params`, `MeasureTheory.HasExteriorMeasureDensityAt.anti_set`, `MeasureTheory.HasExteriorMeasureDensityAt.lt_one`, `MeasureTheory.HasExteriorMeasureDensity.lt_one`: monotonicity in parameters and domains, and strict upper bound $\theta_0 < 1$ at boundary points of open sets under additive Haar measure.
- `MeasureTheory.hasExteriorMeasureDensityAt_image_iff`, `MeasureTheory.hasExteriorMeasureDensity_image_iff`, `MeasureTheory.hasExteriorMeasureDensityAt_image_affineIsometryEquiv_iff`, `MeasureTheory.hasExteriorMeasureDensity_image_affineIsometryEquiv_iff`: invariance under measure-preserving surjective isometries and affine isometries.
- `MeasureTheory.hasExteriorMeasureDensity_Ioo`, `MeasureTheory.not_hasExteriorMeasureDensityAt_Ioo_union_one`, `MeasureTheory.not_hasExteriorMeasureDensity_Ioo_union`, `MeasureTheory.zero_mem_frontier_ball_diff_singleton`, `MeasureTheory.not_hasExteriorMeasureDensityAt_puncturedBall`, `MeasureTheory.not_hasExteriorMeasureDensity_puncturedBall`: positive witness on $(a, b) \subseteq \mathbb{R}$ and negative witnesses on the slit union $(0, 1) \cup (1, 2)$ and punctured unit ball $B_1(0) \setminus \{0\}$.
- `MeasureTheory.corkscrew_ball_subset_of_isLipschitzChartWith`, `MeasureTheory.hasExteriorMeasureDensityAt_of_isLipschitzChartWith`, `MeasureTheory.exists_hasExteriorMeasureDensity_of_isLipschitzDomainWith`, `MeasureTheory.exists_hasExteriorMeasureDensity_of_isLipschitzDomain`, `MeasureTheory.HasLipschitzBoundary.hasExteriorMeasureDensity`, `MeasureTheory.HasLipschitzBoundary.exists_hasExteriorMeasureDensity`, `MeasureTheory.IsBoundedLipschitzDomain.exists_hasExteriorMeasureDensity`, `MeasureTheory.exists_hasExteriorMeasureDensity_ball`: explicit exterior corkscrew balls and uniform exterior measure density for Lipschitz charts, bounded Lipschitz domains, uniform Euclidean boundary graph charts, and open Euclidean balls.

**Literature-linked results**

- *theorem, close match* — Proves monotonicity, isometric invariance, counterexamples on slits and punctured balls, and corkscrew exterior density for bounded Lipschitz domains. (32 declarations; Lieberman 1985)

**Sources**: [Grisvard 2011](https://doi.org/10.1137/1.9781611972030), *Elliptic Problems in Nonsmooth Domains*; [Lieberman 1985](https://doi.org/10.2140/pjm.1985.117.329), *Regularized distance and its applications*


### Radial Power Barriers and Exterior Sphere Geometry

`PaperLib.Analysis.EllipticBoundaryContinuity.ExteriorSphere` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/EllipticBoundaryContinuity/ExteriorSphere.lean) · 35 public theorems · 3 definitions · 859 lines

Flags: 1 formalization caveat

This module develops universal radial negative-power barriers `Φ_{R,q,y}(x) = (R²)⁻ᵍ - (‖x - y‖²)⁻ᵍ` for classical second-order linear elliptic operators `TauCeti.PDE.nonDivergenceOp a b 0` with variable principal matrix `a` and drift `b`, together with Apollonius quadratic collar separation for interpolated exterior spheres and automatic exterior sphere regularity of supporting half-spaces and convex open domains in `ℝⁿ`.

**Main declarations**

- `TauCeti.PDE.radialPowerBarrier`: radial negative-power barrier `Φ_{R,q,y}(x) = (R²)⁻ᵍ - (‖x - y‖²)⁻ᵍ`.
- `TauCeti.PDE.nonDivergenceOp_radialPowerBarrier`: exact evaluation of `ℒ_{a,b,0} Φ_{R,q,y}(x)` away from the pole `y`.
- `TauCeti.PDE.interpolatedPole`: affine interpolation `y_t = (1 - t) ξ + t y` shrinking an exterior ball tangent at `ξ`.
- `TauCeti.PDE.add_mul_norm_sub_sq_le_norm_sub_interpolatedPole_sq`: Apollonius quadratic collar lower bound `(t R)² + (1 - t) ‖x - ξ‖² ≤ ‖x - y_t‖²`.
- `TauCeti.PDE.exists_supporting_unit_normal_of_convex_isOpen` and `TauCeti.PDE.exists_exterior_sphere_of_convex_isOpen`: supporting unit inward normal and exterior balls of arbitrary radius at boundary points of convex open sets in `ℝⁿ`.
- `TauCeti.PDE.exteriorSphereExponent`: universal exponent `q = max 1 ((T + 2 R β) / (2 λ))` dominating trace and drift.
- `TauCeti.PDE.scale_invariant_radialPowerBarrier` and `TauCeti.PDE.strong_radialPowerBarrier`: homogeneous scale-invariant barrier family `(r²)ᵍ Φ_{r,q,y_r}` and fixed strong barrier `W` satisfying `ℒ_{a,b,0} W ≤ -1` on `Ω ∩ B_{R/2}(ξ)`.

**Literature-linked results**

- *theorem, close match* — Proves regularity, subsolution scaling, strong barrier bounds for variable non-divergence operators, and supporting-sphere geometry of convex open sets. (35 declarations; Miller 1971)

**Sources**: [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Miller 1971](https://doi.org/10.1007/bf02415053), *Extremal barriers on cones with Phragmèn-Lindelöf theorems and other applications*


### Unit-Ball Green Potentials of Finite Measures

`PaperLib.Analysis.EllipticBoundaryContinuity.GreenPotential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/EllipticBoundaryContinuity/GreenPotential.lean) · 44 public theorems · 8 definitions · 1,203 lines

Flags: 3 formalization caveats

This module develops the potential-theoretic properties of the Dirichlet Green potential $$G_{B_1}\mu(x) = \int G_{B_1}(x, y)\,d\mu(y)$$ on the unit ball $B_1 \subset \mathbb{R}^n$ ($n \ge 3$) for finite Borel measures $\mu$ supported in $\overline{B}_{1/4}$:

1. Extended-nonnegative kernels `newtonianKernelExt`, `ballGreenKernelExt`, and potentials `greenPotExt`, `greenPot`, together with smooth monotone approximants `smoothNewtonian` and `smoothBallGreen`.
2. Lower semicontinuity on $B_1$ (`lowerSemicontinuousOn_greenPotExt`, `lowerSemicontinuousOn_greenPot`) and Bochner integral representation when finite (`greenPot_eq_integral`).
3. Harmonicity away from a closed support $F \subseteq \overline{B}_{1/4}$ (`harmonicOnNhd_greenPot_sdiff`) via Weyl's lemma.
4. Super-mean-value inequality on balls (`lintegral_ball_greenPotExt_le`) via the Yamabe bubble Laplacian identity and `mul_le_setIntegral_ball_of_laplacian_nonneg`.
5. Quantitative boundary decay of `ballGreenKernel` on the outer annulus $1/2 < \|x\| < 1$.

**Public declarations** (extracted from source; the module docstring lists none)

`newtonianKernelExt`, `ballGreenKernelExt`, `greenPotExt`, `greenPot`, `equilibriumDecayConst`, `newtonConst`, `newtonianKernelExt_zero`, `ballGreenKernelExt_self`, `greenPotExt_zero`, `greenPot_zero`, `newtonConst_eq`, `equilibriumDecayConst_eq`, `greenPot_nonneg`, `ballGreenKernelExt_comm`, `greenPotExt_add_measure`, `greenPotExt_mono_measure`, `greenPotExt_def`, `greenPot_def`, `ballGreenKernelExt_of_ne`, `greenPot_mono_measure`, `greenPot_add_measure`, `lsw_newtC_pos`, `lsw_ballGreenCorr_nonneg`, `ballGreenKernel_nonneg`, `ballGreenKernel_le_newtonianKernel`, `ballGreenKernelExt_le_newtonianKernelExt`, `measurable_newtonianKernel`, `measurable_ballGreenCorrector`, `measurable_ballGreenKernel`, `measurable_ballGreenKernelExt`, `measurable_newtonianKernelExt`, `smoothNewtonian`, `smoothBallGreen`, `smoothNewtonian_def`, `smoothBallGreen_def`, `smoothNewtonian_nonneg`, `smoothNewtonian_le_of_le`, `smoothNewtonian_le_zero`, `smoothBallGreen_le_smoothNewtonian`, `measurable_smoothBallGreen` …

**Literature-linked results**

- *theorem, close match* — Proves monotonicity, measurability, lower semicontinuity, Bochner integral representations, off-support harmonicity, and L^1 Green-potential bounds. (44 declarations; Grüter & Widman 1982)

**Sources**: [Landkof 1972](https://doi.org/10.1007/978-3-642-65183-0), *Foundations of Modern Potential Theory*; [Grüter & Widman 1982](https://doi.org/10.1007/bf01166225), *The Green function for uniformly elliptic equations*


### Interior Measure Density, Frontier Distance, and Boundary Collar Volume

`PaperLib.Analysis.EllipticBoundaryContinuity.InteriorDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/EllipticBoundaryContinuity/InteriorDensity.lean) · 17 public theorems · 2 definitions · 916 lines

This module establishes the interior measure-theoretic geometry complementary to exterior measure density for Euclidean Lipschitz domains:

1. **Frontier distance equality (`\label{lem:ebc-infdist-frontier}`)**: in any real normed space, every set $\Omega$ with nonempty complement satisfies `Metric.infDist x Ωᶜ = Metric.infDist x (frontier Ω)` for all $x \in \Omega$, while any nonempty proper subset of a preconnected space has nonempty frontier.
2. **Interior corkscrew balls and two-sided ball volume bounds (`\label{thm:ebc-interior-corkscrew}`)**: every Euclidean domain $\Omega \subseteq \mathbb{R}^n$ with `HasLipschitzBoundary r₀ M Ω` contains an interior corkscrew ball of radius $\min(\tau, r_0) / (4(M + 2))$ inside $B_\tau(x) \cap \Omega$ for every $x \in \Omega$ and $\tau > 0$, yielding the uniform interior measure density bound $c \tau^n \le \mathcal{L}^n(B_\tau(x) \cap \Omega) \le C \tau^n$ on bounded Lipschitz domains.
3. **Linear boundary collar volume estimate (`\label{thm:ebc-boundary-collar-volume}`)**: every bounded Lipschitz domain $\Omega \subseteq \mathbb{R}^n$ satisfies the linear collar measure bound $\mathcal{L}^n(\{x \in \Omega : \mathrm{dist}(x, \partial\Omega) < \tau\}) \le C \tau$ for all $\tau \ge 0$, proved via a finite boundary chart cover and $K$-grid box decomposition.
4. **Witnesses and sharpness counterexamples**: a positive non-vacuous witness on the three-dimensional unit ball $B_1(0) \subseteq \mathbb{R}^3$ and negative sharpness witnesses on both unbounded and bounded unions of shrinking disjoint open balls in $\mathbb{R}^1$ showing that the uniform interior ball volume lower bound fails without uniform Lipschitz boundary regularity.

**Main declarations**

- `MeasureTheory.frontier_nonempty_of_nonempty_compl`, `MeasureTheory.infDist_frontier_eq_compl`: nonemptiness of the topological frontier and equality of distances to $\Omega^{\mathrm{c}}$ and to $\partial\Omega$ from interior points.
- `MeasureTheory.exists_interiorCorkscrewBall_of_hasLipschitzBoundary`, `MeasureTheory.volumeReal_ball_inter_le`, `MeasureTheory.interiorBall_volumeReal_lower_of_hasLipschitzBoundary`, `MeasureTheory.exists_interiorBall_volumeReal_lower_of_hasLipschitzBoundary`, `MeasureTheory.IsBoundedLipschitzDomain.exists_interiorBall_volumeReal_bounds`: interior corkscrew balls and two-sided Ahlfors-type ball volume bounds.
- `MeasureTheory.IsBoundedLipschitzDomain.exists_collar_volumeReal_le`: linear $\tau$-collar volume bound for bounded Lipschitz domains.
- `MeasureTheory.exists_interiorBall_volumeReal_bounds_and_collar_unitBall3`, `MeasureTheory.shrinkingBallsUnion`, `MeasureTheory.not_exists_interiorBall_volumeReal_lower_shrinkingBallsUnion`, `MeasureTheory.not_hasLipschitzBoundary_shrinkingBallsUnion`, `MeasureTheory.boundedShrinkingBallsUnion`, `MeasureTheory.not_exists_interiorBall_volumeReal_lower_boundedShrinkingBallsUnion`, `MeasureTheory.not_hasLipschitzBoundary_boundedShrinkingBallsUnion`: positive 3D unit-ball witness and negative shrinking-ball counterexamples.

**Literature-linked results**

- *theorem, close match* — Proves frontier distance equalities, interior corkscrew volume bounds, boundary collar estimates on bounded Lipschitz domains, and shrinking-ball sharpness witnesses. (17 declarations; Evans 2010)

**Sources**: [Grisvard 2011](https://doi.org/10.1137/1.9781611972030), *Elliptic Problems in Nonsmooth Domains*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*


### Exterior-Sphere and Exterior-Cone Boundary Regularity and Dirichlet Solvability

`PaperLib.Analysis.EllipticBoundaryContinuity.Modulus.BoundaryRegularity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/EllipticBoundaryContinuity/Modulus/BoundaryRegularity.lean) · 12 public theorems · 0 definitions · 662 lines

This module combines Bouligand's two-barrier comparison and two-scale Hölder interpolation (`Modulus.Comparison`) with the universal radial negative-power barriers on exterior-sphere and convex domains (`ExteriorSphere`) and the Miller–Lieberman angular-exponential conical barriers (`ExteriorCone`) to establish quantitative boundary Lipschitz and Hölder estimates for variable-coefficient non-divergence operators `ℒ_{a,b,c}` (`c ≤ 0`), as well as global classical Dirichlet solvability and uniqueness for Laplace's and Poisson's equations on bounded exterior-cone domains, including the non-convex planar L-shaped disk `TauCeti.PDE.planarLShapedDisk`.

**Main declarations**

- `TauCeti.PDE.exists_abs_sub_le_mul_norm_sub_of_exterior_sphere`, `TauCeti.PDE.exists_abs_sub_le_mul_rpow_of_exterior_sphere`, `TauCeti.PDE.exists_abs_sub_le_mul_norm_sub_of_convex_isOpen`, `TauCeti.PDE.exists_abs_sub_le_mul_rpow_of_convex_isOpen`: quantitative boundary Lipschitz and `α / (1 + α)`-Hölder estimates under exterior spheres and on convex open domains.
- `TauCeti.PDE.exists_isStrongEllipticBarrier_coneBarrier`: Miller–Lieberman rescaled strong elliptic barrier `(c₀ ρ₁^(p - 2))⁻¹ • w` on `Ω ∩ ball ξ ρ₁` and scale-invariant elliptic barriers `r^(-p) • w` on `Ω ∩ ball ξ r` (`r ∈ (0, ρ₁]`) when `ξ ∉ Ω`.
- `TauCeti.PDE.exists_boundary_holder_of_hasExteriorConeAt`: universal boundary `p`-Hölder and `α p / (α + p)`-Hölder estimates for variable-coefficient non-divergence operators at an exterior-cone frontier point in dimension `n ≥ 2`.
- `TauCeti.PDE.exists_isBarrier_of_hasExteriorConeAt`, `TauCeti.PDE.existsUnique_harmonic_dirichlet_of_exterior_cone`, `TauCeti.PDE.existsUnique_poisson_dirichlet_of_exterior_cone`: global superharmonic Perron barriers and unique classical solvability of the harmonic and Poisson Dirichlet problems on bounded open exterior-cone domains in `ℝⁿ` (`n ≥ 2`), with concrete non-convex instantiations `TauCeti.PDE.existsUnique_harmonic_dirichlet_planarLShapedDisk`, `TauCeti.PDE.existsUnique_poisson_dirichlet_planarLShapedDisk`, and `TauCeti.PDE.exists_modulus_and_dirichlet_witnesses_fin_two`.

**Literature-linked results**

- *theorem, close match* — Establishes quantitative boundary Lipschitz and Holder modulus estimates and classical Dirichlet solvability on exterior-cone, exterior-sphere, and convex domains. (12 declarations; Miller 1967)

**Sources**: [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Miller 1967](https://doi.org/10.1007/bf02412230), *Barriers on cones for uniformly elliptic operators*


### Quantitative Perron Barrier Moduli and Bouligand Comparison

`PaperLib.Analysis.EllipticBoundaryContinuity.Modulus.Comparison` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/EllipticBoundaryContinuity/Modulus/Comparison.lean) · 7 public theorems · 0 definitions · 729 lines

This module converts quantitative upper and lower shell bounds on classical and superharmonic barriers into explicit boundary moduli of continuity and Hölder estimates, first for Perron solutions of Laplace's equation (`TauCeti.perronSolution`) on finite-dimensional real inner product spaces, and then via Bouligand's quantitative local barrier comparison theorem for inhomogeneous variable-coefficient equations `ℒ_{a,b,c} u = f` (`TauCeti.PDE.nonDivergenceOp`) with `c ≤ 0`, culminating in two-scale Hölder interpolation from a fixed strong elliptic barrier and a scale-invariant family of local elliptic barriers.

**Main declarations**

- `TauCeti.PDE.abs_perronSolution_sub_le_of_isBarrier`, `TauCeti.PDE.abs_perronSolution_sub_le_rpow_of_isBarrier`, `TauCeti.PDE.exists_abs_perronSolution_sub_le_rpow_of_isBarrier`: quantitative barrier modulus and explicit `α p / (α + p)`-Hölder continuity at `ξ` for Perron solutions.
- `TauCeti.PDE.le_of_nonDivergenceOp_ge_neg_of_le_frontier`: local differential comparison principle on bounded open subsets of `ℝⁿ` for `ℒ_{a,b,c}` with `c ≤ 0` against strict nonnegative supersolutions of `ℒ_{a,b,0}`.
- `TauCeti.PDE.abs_sub_le_of_isStrongEllipticBarrier`, `TauCeti.PDE.abs_sub_le_of_two_ellipticBarriers`: Bouligand's single-strong-barrier and two-barrier local boundary oscillation and interior forcing estimates.
- `TauCeti.PDE.abs_sub_le_rpow_of_two_scale_barriers`: quantitative `α p / (α + p)`-Hölder interpolation from a fixed strong elliptic barrier and a scale-invariant family of local elliptic barriers.

**Literature-linked results**

- *theorem, close match* — Proves quantitative Perron-solution barrier moduli, Bouligand local barrier comparison for non-divergence equations, and two-scale Holder interpolation. (7 declarations; Lieberman 1987)

**Sources**: [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Lieberman 1987](https://doi.org/10.1090/s0002-9947-1987-0906819-0), *Local Estimates for Subsolutions and Supersolutions of Oblique Derivative Problems for General Second Order Elliptic Equations*


### Stampacchia--De Giorgi--Nash--Moser Global Boundary Continuity and Hölder Regularity

`PaperLib.Analysis.EllipticBoundaryContinuity.StampacchiaRegularity.HolderContinuity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/EllipticBoundaryContinuity/StampacchiaRegularity/HolderContinuity.lean) · 15 public theorems · 0 definitions · 776 lines

Under standard Lean axioms, global boundary continuity, global $\alpha$-Hölder continuity, and combined $W_0^{1,2} + C(\overline{\Omega})$ a priori estimates for divergence-form uniformly elliptic Dirichlet problems $-\mathrm{div}(a \nabla u) + c u = f$ in $\Omega$, $u = 0$ on $\partial\Omega$, with measurable uniformly elliptic $a$ (not assumed symmetric), bounded nonnegative $c$, and $f \in L^r(\Omega, \mu)$ ($r > \max(1, n / 2)$), on bounded open domains with uniform exterior measure density (including bounded Lipschitz domains and Euclidean balls), together with adjoint, $L^\infty$, low-dimensional ($1 \le n \le 3$) $L^2$, difference-stability, and pointwise comparison corollaries plus the planar unit-disk positive witness.

**Main declarations**

- `TauCeti.PDE.exists_holderWith_and_dirichletSupNorm_le_of_hasExteriorMeasureDensity`, `TauCeti.PDE.exists_holderWith_and_dirichletSupNorm_le_of_isLipschitzDomain`, `TauCeti.PDE.exists_holderWith_and_dirichletSupNorm_le_of_hasLipschitzBoundary`, `TauCeti.PDE.exists_holderWith_and_dirichletSupNorm_le_of_isBoundedLipschitzDomain`, `TauCeti.PDE.exists_holderWith_and_dirichletSupNorm_le_ball`: global boundary continuity, $\alpha$-Hölder regularity, and combined $W_0^{1,2} + C(\overline{\Omega})$ bounds under exterior measure density, on Lipschitz domains, and on balls.
- `TauCeti.PDE.exists_adjoint_holderWith_and_dirichletSupNorm_le_of_hasExteriorMeasureDensity`, `TauCeti.PDE.exists_memLp_top_and_isContinuousRepresentative_of_hasExteriorMeasureDensity`, `TauCeti.PDE.exists_l2_holderWith_and_dirichletSupNorm_le_of_card_le_three`, `TauCeti.PDE.exists_adjoint_l2_holderWith_and_dirichletSupNorm_le_of_card_le_three`, `TauCeti.PDE.exists_diff_dirichletSupNorm_le_of_hasExteriorMeasureDensity`, `TauCeti.PDE.exists_diff_l2_dirichletSupNorm_le_of_card_le_three`, `TauCeti.PDE.exists_l2_holderWith_and_dirichletSupNorm_le_of_isBoundedLipschitzDomain`, `TauCeti.PDE.exists_isContinuousRepresentative_le_of_ae_le`, `TauCeti.PDE.exists_isContinuousRepresentative_nonneg_of_ae_nonneg`: formal adjoint, $L^\infty$, low-dimensional $L^2$, Lipschitz difference-stability, and unconditional pointwise comparison/nonnegativity corollaries.
- `TauCeti.PDE.existsUnique_holder_dirichlet_witness_unitDisk2D`: planar unit-disk non-vacuity witness with globally Hölder continuous zero-boundary representative, strictly positive closure supremum norm, and global nonnegativity.

**Literature-linked results**

- *theorem, close match* — Proves global boundary continuity, global Holder continuity, and uniform a priori estimates for divergence-form elliptic Dirichlet problems. (15 declarations; Stampacchia 1965)

**Sources**: [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Stampacchia 1965](https://doi.org/10.5802/aif.204), *Le problème de Dirichlet pour les équations elliptiques du second ordre à coefficients discontinus*


### Sobolev Coercivity, Reaction Absorption, and Pointwise Oscillation Upgrade

`PaperLib.Analysis.EllipticBoundaryContinuity.StampacchiaRegularity.OscillationUpgrade` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/EllipticBoundaryContinuity/StampacchiaRegularity/OscillationUpgrade.lean) · 6 public theorems · 0 definitions · 703 lines

This module collects the analytical bridge estimates used in the proof of the Stampacchia--De Giorgi--Nash--Moser global boundary continuity and Hölder regularity theorem for divergence-form second-order linear uniformly elliptic Dirichlet problems $-\mathrm{div}(a \nabla u) + c u = f$ in $\Omega$, $u = 0$ on $\partial\Omega$, with $f \in L^r(\Omega, \mu)$ ($r > \max(1, n / 2)$):

1. Uniform Poincaré coercivity on finite-measure open domains for zero-drift uniformly elliptic forms with bounded nonnegative potential $c$.
2. Quantitative $W_0^{1,2}(\Omega, \mu)$ a priori norm bounds deduced from coercivity together with an a.e. $L^\infty$ bound $|u| \le K_{\mathrm{st}} \|f\|_{L^r(\Omega, \mu)}$.
3. Sobolev--Hölder pairing integrability of $f v$ for $f \in L^r(\Omega, \mu)$ and $v \in W_0^{1,2}(\Omega, \mu)$.
4. Absorption of the zeroth-order reaction term $c u$ into the modified supercritical forcing $g = f - c u \in L^r(\Omega, \mu)$ to reduce the weak equation to pure principal form.
5. Interior continuity of the zero-extended precise representative and scale-invariant interior ball oscillation bounds matching the global Hölder patching theorem.
6. Pointwise boundary power-law decay upgraded from a.e. boundary oscillation decay under uniform exterior measure density.

**Main declarations**

- `TauCeti.PDE.exists_poincare_coercive_constant`: uniform Poincaré coercivity constant on a finite-measure open domain for zero-drift uniformly elliptic forms.
- `TauCeti.PDE.norm_w1p0_le_of_coercive_and_ae_abs_le`: $W_0^{1,2}$ a priori norm estimate from coercivity and an a.e. $L^\infty$ bound in terms of $\|f\|_{L^r}$.
- `TauCeti.PDE.integrable_mul_value_of_memLp`: integrability of $f \cdot v$ for supercritical $f \in L^r(\Omega, \mu)$ and $v \in W_0^{1,2}(\Omega, \mu)$.
- `TauCeti.PDE.absorb_reaction_term`: absorption of $c u$ into $g = f - c u \in L^r(\Omega, \mu)$ with uniform $L^r$ norm control and reduction to pure principal weak form.
- `TauCeti.PDE.interior_continuity_and_ball_oscillation`: interior continuity, uniform bound, and scale-invariant interior ball oscillation estimate for the indicator precise representative.
- `TauCeti.PDE.boundary_decay_of_hasExteriorMeasureDensity`: pointwise boundary power-law decay upgraded from inhomogeneous a.e. boundary decay under uniform exterior measure density.

**Literature-linked results**

- *theorem, close match* — Proves uniform Poincare coercivity, reaction-term absorption, and interior continuity plus boundary decay oscillation estimates. (6 declarations; Moser 1961)

**Sources**: [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Moser 1961](https://doi.org/10.1002/cpa.3160140329), *On Harnack's theorem for elliptic differential equations*


### Wiener Barrier Construction and Littman--Stampacchia--Weinberger Equivalence

`PaperLib.Analysis.EllipticBoundaryContinuity.WienerBarrier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/EllipticBoundaryContinuity/WienerBarrier.lean) · 2 public theorems · 2 definitions · 1,139 lines

This module proves the sufficiency direction of Wiener's capacity criterion on Euclidean spaces $\mathbb{R}^\iota$ ($|\iota| \ge 3$) and combines all four (under standard Lean axioms) directions to establish the Littman--Stampacchia--Weinberger boundary regularity invariance theorem.

**Main declarations**

- `TauCeti.PDE.hasWienerConditionAt_imp_exists_isBarrier`: Wiener capacity divergence implies the existence of a classical Laplacian Perron barrier in $\mathbb{R}^\iota$ ($|\iota| \ge 3$).
- `TauCeti.PDE.littman_stampacchia_weinberger_iff_proof`: complete proof in Lean with standard axioms of the Littman--Stampacchia--Weinberger boundary regularity invariance theorem.

**Literature-linked results**

- *theorem, close match* — Proves the sufficiency direction of Wieners capacity criterion constructing a Perron barrier and derives the four-way Littman-Stampacchia-Weinberger equivalence. (2 declarations; Wiener 1924)

**Sources**: [Doob 1984](https://doi.org/10.1007/978-1-4612-5208-5), *Classical Potential Theory and Its Probabilistic Counterpart*; [Wiener 1924](https://doi.org/10.1002/sapm19243124), *Certain Notions in Potential Theory*


### Wiener's Capacity Criterion and the Littman--Stampacchia--Weinberger Theorem

`PaperLib.Analysis.EllipticBoundaryContinuity.WienerCriterion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/EllipticBoundaryContinuity/WienerCriterion.lean) · 11 public theorems · 0 definitions · 324 lines

Flags: 3 results depend on megatheorems

This module proves **Wiener's Capacity Criterion (1924)** (`TauCeti.wiener_criterion_iff`) under standard Lean axioms and states the **Littman--Stampacchia--Weinberger Theorem (1963)** (`TauCeti.PDE.littman_stampacchia_weinberger_iff`) as a canonical proved `megatheorem` pillar in dimensions $n \ge 3$, together with their standard corollaries, building on the (Lean with standard axioms) variational Dirichlet $2$-capacity theory in `PaperLib.Analysis.EllipticBoundaryContinuity.WienerCriterion.Capacity` and the (Lean with standard axioms) divergence-form boundary regularity theory in `PaperLib.Analysis.EllipticBoundaryContinuity.WienerCriterion.DivRegular`:

1. **Wiener's Criterion (1924)** (`TauCeti.wiener_criterion_iff`, proved in Lean with standard axioms via `PaperLib.Analysis.EllipticBoundaryContinuity.WienerCriterion.BarrierConstruction`): a boundary point $x_0 \in \partial\Omega$ of a bounded open set $\Omega \subseteq E$ ($\dim E \ge 3$) admits a Laplacian Perron barrier if and only if the dyadic Wiener $2$-capacity series diverges at $x_0$.
2. **Littman--Stampacchia--Weinberger Theorem (1963)** (`TauCeti.PDE.littman_stampacchia_weinberger_iff`, canonical `megatheorem`): for any symmetric measurable uniformly elliptic matrix field $a$ on a bounded open set $\Omega \subseteq \mathbb{R}^\iota$ ($|\iota| \ge 3$), $x_0 \in \partial\Omega$ is a regular boundary point for $-\mathrm{div}(a \nabla \cdot)$ if and only if it is regular for $-\Delta$.

**Main declarations**

- `TauCeti.wiener_criterion_iff`: theorem under standard Lean axioms (Wiener 1924).
- `TauCeti.PDE.littman_stampacchia_weinberger_iff`: canonical `megatheorem` (Littman--Stampacchia--Weinberger 1963).
- `TauCeti.exists_isBarrier_of_hasExteriorMeasureDensityAt`, `TauCeti.exists_harmonicOnNhd_of_hasExteriorMeasureDensity`, `TauCeti.forall_mem_frontier_hasWienerConditionAt_iff_dirichlet_solvable`: proved in Lean with standard axioms, Laplacian corollaries of Wiener's criterion.
- `TauCeti.PDE.isDivRegularBoundaryPoint_iff_hasWienerConditionAt`, `TauCeti.PDE.isDivRegularBoundaryPoint_iff_of_uniformlyEllipticOn`, `TauCeti.PDE.isDivRegularBoundaryPoint_iff_of_inter_eq`, `TauCeti.PDE.isDivRegularBoundaryPoint_of_hasExteriorConeAt`: corollaries under standard Lean axioms of `TauCeti.PDE.littman_stampacchia_weinberger_iff`.
- `TauCeti.PDE.isDivRegularBoundaryPoint_iff_hasWienerConditionAt`, `TauCeti.PDE.isDivRegularBoundaryPoint_of_hasExteriorMeasureDensityAt`, `TauCeti.PDE.isDivRegularBoundaryPoint_of_hasExteriorConeAt`, `TauCeti.PDE.forall_mem_frontier_isDivRegularBoundaryPoint_of_isBoundedLipschitzDomain`: standard `@[megatheorem_corollary]` consequences of `littman_stampacchia_weinberger_iff`.

**Literature-linked results**

- *theorem, close match* — States the proved megatheorem corollary identifying divergence-form variational regular boundary points with Wieners dyadic capacity condition. (1 declaration; Littman, Stampacchia & Weinberger 1963)
- *theorem, close match* — States the proved megatheorem corollary deducing divergence-form boundary regularity from pointwise exterior measure density. (1 declaration; Littman, Stampacchia & Weinberger 1963)
- *theorem, close match* — States the proved megatheorem corollary showing every frontier point of a bounded Lipschitz domain is regular for uniformly elliptic divergence operators. (1 declaration; Grisvard 2011)
- *theorem, close match* — Establishes Wieners capacity criterion for harmonic boundary regularity and exterior-density Dirichlet solvability equivalences. (4 declarations; Wiener 1924)
- *theorem, close match* — Proves the Littman-Stampacchia-Weinberger boundary regularity invariance equivalence and local/conical divergence-form boundary regularity reductions. (4 declarations; Littman, Stampacchia & Weinberger 1963)

**Sources**: [Doob 1984](https://doi.org/10.1007/978-1-4612-5208-5), *Classical Potential Theory and Its Probabilistic Counterpart*; [Littman, Stampacchia & Weinberger 1963](https://openalex.org/W2002996216), *Regular points for elliptic equations with discontinuous coefficients*; [Grisvard 2011](https://doi.org/10.1137/1.9781611972030), *Elliptic Problems in Nonsmooth Domains*; [Wiener 1924](https://doi.org/10.1002/sapm192433127), *The Dirichlet Problem*


### Necessity, Barrier Construction, and Wiener's Criterion

`PaperLib.Analysis.EllipticBoundaryContinuity.WienerCriterion.BarrierConstruction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/EllipticBoundaryContinuity/WienerCriterion/BarrierConstruction.lean) · 1 public theorems · 4 definitions · 935 lines

Combines the necessity and sufficiency proofs of Wiener's capacity criterion in `ℝ^{m+3}` (`m ≥ 0`) and transfers the equivalence to any finite-dimensional real inner product space of dimension at least `3`.

**Public declarations** (extracted from source; the module docstring lists none)

`wiener_criterion_iff_proved`

**Literature-linked results**

- *theorem, close match* — Combines necessity and sufficiency to establish Wieners capacity criterion on finite-dimensional inner product spaces of dimension at least three. (1 declaration; Wiener 1924)

**Sources**: [Kellogg 1967](https://doi.org/10.1007/978-3-642-86748-4), *Foundations of Potential Theory*; [Wiener 1924](https://doi.org/10.1002/sapm192433127), *The Dirichlet Problem*


### Classical and Sobolev Capacitary Potentials in the Unit Ball

`PaperLib.Analysis.EllipticBoundaryContinuity.WienerCriterion.CapacitaryPotential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/EllipticBoundaryContinuity/WienerCriterion/CapacitaryPotential.lean) · 4 public theorems · 2 definitions · 940 lines

This module constructs the classical continuous and Sobolev $W^{1,2}_0(B_1)$ capacitary potential of any finite union of positive-radius closed balls inside the unit ball of $\mathbb{R}^{m+3}$, using the Hilbert-space Dirichlet solver, Weyl's lemma, and exterior-sphere Newtonian barriers.

**Public declarations** (extracted from source; the module docstring lists none)

`unitBallOpen`, `unitBallOpen_eq_ball_two_mul_half`, `posPart_add_mem_w1p0Submodule_of_nonpos`, `CapacitaryPotential`, `CapacitaryPotential.eventually_setAverage_le`, `exists_capacitaryPotential`

**Literature-linked results**

- *theorem, close match* — Constructs classical continuous W_0^{1,2} capacitary potentials for finite closed-ball condensers with subharmonic and set-average bounds. (4 declarations; Littman, Stampacchia & Weinberger 1963)

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Littman, Stampacchia & Weinberger 1963](https://openalex.org/W2002996216), *Regular points for elliptic equations with discontinuous coefficients*


### Variational Dirichlet 2-Capacity and Dyadic Wiener Capacity Series

`PaperLib.Analysis.EllipticBoundaryContinuity.WienerCriterion.Capacity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/EllipticBoundaryContinuity/WienerCriterion/Capacity.lean) · 17 public theorems · 3 definitions · 658 lines

Flags: 2 formalization caveats

This module develops variational Dirichlet $2$-capacity (`MeasureTheory.dirichletCapacity`) and the normalized dyadic Wiener capacity series (`MeasureTheory.wienerSeries`, `MeasureTheory.HasWienerConditionAt`) on real inner product spaces under standard Lean axioms.

**Main declarations**

- `MeasureTheory.dirichletCapacity`: variational $2$-capacity $\mathrm{cap}_2(K, U)$ in $\mathbb{R}_{\ge 0}^\infty$ via smooth compactly supported test functions on $U$.
- `MeasureTheory.dirichletCapacity_def`, `MeasureTheory.dirichletCapacity_le_of_testFunction`, `MeasureTheory.dirichletCapacity_empty`, `MeasureTheory.dirichletCapacity_mono_left`, `MeasureTheory.dirichletCapacity_anti_right`: unfolding and elementary monotonicity API.
- `MeasureTheory.wienerSeries`, `MeasureTheory.wienerSeries_def`, `MeasureTheory.HasWienerConditionAt`, `MeasureTheory.hasWienerConditionAt_def`, `MeasureTheory.hasWienerConditionAt_iff`: normalized dyadic Wiener $2$-capacity series and divergence condition at $x_0$.
- `MeasureTheory.HasWienerConditionAt.anti_set`, `MeasureTheory.hasWienerConditionAt_iff_of_inter_eq`: domain antimonotonicity and locality of Wiener's capacity condition.
- `MeasureTheory.dirichletCapacity_closedBall_lt_top`, `MeasureTheory.measure_div_four_sq_le_dirichletCapacity_ball`, `MeasureTheory.dirichletCapacity_closedBall_pos`, `MeasureTheory.dirichletCapacity_singleton_eq_zero`: proved under standard Lean axioms, ball capacity bounds, positivity witness, and vanishing capacity of singletons in dimensions $n \ge 3$.
- `MeasureTheory.HasExteriorMeasureDensityAt.hasWienerConditionAt`, `MeasureTheory.hasWienerConditionAt_ball`, `MeasureTheory.not_hasWienerConditionAt_puncturedBall`: exterior-density sufficiency, Euclidean ball witness, and punctured-ball sharpness counterexample.

**Literature-linked results**

- *theorem, close match* — Proves monotonicity, rescaled ball upper/lower capacity bounds, vanishing of singletons in higher dimensions, and exterior-density Wiener criteria. (17 declarations; Littman, Stampacchia & Weinberger 1963)

**Sources**: [Malý & Ziemer 1997](https://doi.org/10.1090/surv/051), *Fine Regularity of Solutions of Elliptic Partial Differential Equations*; [Littman, Stampacchia & Weinberger 1963](https://openalex.org/W2002996216), *Regular points for elliptic equations with discontinuous coefficients*


### Scaling Invariance and Outer Regularity of Variational Dirichlet Capacity

`PaperLib.Analysis.EllipticBoundaryContinuity.WienerCriterion.CapacityScaling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/EllipticBoundaryContinuity/WienerCriterion/CapacityScaling.lean) · 17 public theorems · 2 definitions · 817 lines

This module establishes the scaling, translation, and linear-isometry invariance of variational Dirichlet $2$-capacity, the dyadic Wiener series, and classical barriers, together with the exact unit-ball dyadic rescaling identity and outer regularity of capacity by finite unions of closed balls.

**Public declarations** (extracted from source; the module docstring lists none)

`setLIntegral_enorm_fderiv_sq_eq_ofReal_integral`, `dirichletCapacity_smul`, `wienerSeries_smul`, `wienerSeries_eq_of_isAddHaarMeasure`, `dirichletCapacity_image_add_right`, `dirichletCapacity_linearIsometryEquiv`, `hasWienerConditionAt_iff_linearIsometryEquiv_sub`, `dirichletCapacity_smul_set`, `wienerSeries_term_eq_unitBall`, `dirichletCapacity_closedBall_eq_rpow_mul`, `subharmonicOn_comp_linearIsometryEquiv_sub`, `exists_isBarrier_iff_linearIsometryEquiv_sub`, `isFiniteClosedBallUnionIn`, `closedBallUnion`, `mem_closedBallUnion`, `closedBallUnion_singleton`, `isCompact_closedBallUnion`, `closedBallUnion_subset`, `exists_finiteClosedBallUnion_dirichletCapacity_lt`

**Literature-linked results**

- *theorem, close match* — Proves scaling, translation, and isometry invariance of Dirichlet 2-capacity, dyadic rescaling identities, and outer approximation by closed-ball unions. (17 declarations; Widman 1967)

**Sources**: [Malý & Ziemer 1997](https://doi.org/10.1090/surv/051), *Fine Regularity of Solutions of Elliptic Partial Differential Equations*; [Widman 1967](https://doi.org/10.7146/math.scand.a-10841), *Inequalities for the Green Function and Boundary Continuity of the Gradient of Solutions of Elliptic Differential Equations*


### Divergence-Form Regular Boundary Points and Sharpness Witnesses (under standard Lean axioms)

`PaperLib.Analysis.EllipticBoundaryContinuity.WienerCriterion.DivRegular` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/EllipticBoundaryContinuity/WienerCriterion/DivRegular.lean) · 6 public theorems · 1 definitions · 573 lines

This module defines variational boundary regularity (`TauCeti.PDE.IsDivRegularBoundaryPoint`) for second-order divergence-form operators $-\mathrm{div}(a \nabla \cdot)$ with measurable matrix coefficients on open subsets of $\mathbb{R}^\iota$, and establishes (under standard Lean axioms) regularity witnesses and hypothesis-sharpness counterexamples.

**Main declarations**

- `TauCeti.PDE.IsDivRegularBoundaryPoint`: variational boundary regularity for $-\mathrm{div}(a \nabla \cdot)$ at $x_0$ via the $\mu$-precise representative of weak solutions.
- `TauCeti.PDE.isDivRegularBoundaryPoint_def`, `TauCeti.PDE.isDivRegularBoundaryPoint_iff`: unfolding API for `IsDivRegularBoundaryPoint`.
- `TauCeti.PDE.isDivRegularBoundaryPoint_ball_dim1`: proved under standard Lean axioms, 1D ball regularity witness.
- `TauCeti.PDE.not_isDivRegularBoundaryPoint_puncturedBall`: proved under standard Lean axioms, punctured-ball irregularity counterexample in dimensions $|\iota| \ge 3$.
- `TauCeti.PDE.not_isDivRegularBoundaryPoint_of_mem`: proved under standard Lean axioms, interior-point non-regularity counterexample.
- `TauCeti.PDE.exists_puncturedBall_dim1_isBarrier_and_dim3_not_hasWienerConditionAt`: proved in standard Lean axioms, dimensional separation witness contrasting $n = 1$ and $n = 3$ on the punctured unit ball.

**Literature-linked results**

- *theorem, close match* — Proves dimension-one regularity on open balls, failure of regularity at higher-dimensional punctured-ball centers, and dimensional separation witnesses. (6 declarations; Littman, Stampacchia & Weinberger 1963)

**Sources**: [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Littman, Stampacchia & Weinberger 1963](https://openalex.org/W2002996216), *Regular points for elliptic equations with discontinuous coefficients*


### Equilibrium Measures and Continuous Capacitary Potentials

`PaperLib.Analysis.EllipticBoundaryContinuity.WienerCriterion.EquilibriumMeasure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/EllipticBoundaryContinuity/WienerCriterion/EquilibriumMeasure.lean) · 9 public theorems · 11 definitions · 1,499 lines

For every dimension $n \ge 3$, center $x_0 \in \mathbb{R}^n$, radii $0 < r < R$, and compact set $K \subseteq \overline{B}_r(x_0)$, this module constructs a regular Borel equilibrium measure $\mu_0$ supported on $K$ via Banach--Alaoglu and Riesz--Markov--Kakutani, develops Newtonian potentials (`extendedNewtonianPotential`, `newtonianPotential`), proves the Evans--Vasilesco continuity principle (`continuous_newtonianPotential_of_continuousOn`) and off-support harmonicity (`harmonicOnNhd_newtonianPotential_compl`), and obtains a globally continuous capacitary potential harmonic on $K^c$ with sharp capacity lower bounds on $\overline{B}_{r_1}(x_0)$ and quantitative decay outside $B_{r_2}(x_0)$ whenever $3r + 2r_1 \le r_2$.

**Public declarations** (extracted from source; the module docstring lists none)

`extendedNewtonianPotential`, `newtonianPotential`, `extendedNewtonianPotential_def`, `newtonianPotential_def`, `newtonianPotential_nonneg`, `newtonianPotential_eq_integral`, `lowerSemicontinuous_newtonianPotential`, `continuous_newtonianPotential_of_continuousOn`, `harmonicOnNhd_newtonianPotential_compl`, `exists_equilibrium_measure`, `exists_continuous_capacitary_potential`

**Literature-linked results**

- *theorem, close match* — Evans-Vasilesco continuity principle for Newtonian potentials of finite non-atomic measures supported on compact sets. (1 declaration; Landkof 1972)
- *theorem, close match* — Constructs a non-atomic regular Borel equilibrium measure on a compact subset of a ball via Banach-Alaoglu and Riesz-Markov-Kakutani. (1 declaration; Landkof 1972)
- *theorem, close match* — Constructs a globally continuous harmonic capacitary potential for compact subsets of a ball in dimension at least 3 with interior lower bound and exterior decay. (1 declaration; Wiener 1924)

**Sources**: [Landkof 1972](https://doi.org/10.1007/978-3-642-65183-0), *Foundations of Modern Potential Theory*; [Wiener 1924](https://doi.org/10.1002/sapm19243124), *Certain Notions in Potential Theory*


### Energy-Capacity Identity, Equilibrium Functional, and Green Bounds

`PaperLib.Analysis.EllipticBoundaryContinuity.WienerCriterion.GreenBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/EllipticBoundaryContinuity/WienerCriterion/GreenBounds.lean) · 14 public theorems · 6 definitions · 1,281 lines

Flags: 1 formalization caveat

This module proves the Dirichlet energy-capacity identity for finite unions of closed balls in the unit ball of $\mathbb{R}^{m+3}$, establishes monotonicity and capacity bounds for the equilibrium functional $L_F$, and derives the Green-Sobolev pairing identity along with pointwise off-$F$ and ball-average capacity bounds for the capacitary potential $u_F$.

**Public declarations** (extracted from source; the module docstring lists none)

`CapacitaryPotential.equilFun`, `CapacitaryPotential.equilFun_add`, `CapacitaryPotential.equilFun_smul`, `CapacitaryPotential.equilFun_sub`, `CapacitaryPotential.equilFun_eq_cap_of_eq_one_on`, `CapacitaryPotential.equilFun_mono_on`, `CapacitaryPotential.equilFun_bounds_of_on`, `newtonConst`, `newtonConst_pos`, `newtonianKernel_eq_newtonConst_mul`, `ballGreenCorrector_eq_newtonConst_mul`, `newtonianKernel_nonneg`, `ballGreenCorrector_nonneg`, `greenSmooth`, `CapacitaryPotential.integral_mul_eq_equilFun_greenSmooth`, `CapacitaryPotential.bounds_of_ballGreenKernel_on`, `exists_ballAverage_le_rpow_mul_cap`

**Literature-linked results**

- *theorem, close match* — Proves the energy-capacity identity, equilibrium functional monotonicity, Green-Sobolev pairing formulas, and ball-average potential bounds. (14 declarations; Grüter & Widman 1982)

**Sources**: [Kellogg 1967](https://doi.org/10.1007/978-3-642-86748-4), *Foundations of Potential Theory*; [Grüter & Widman 1982](https://doi.org/10.1007/bf01166225), *The Green function for uniformly elliptic equations*


### Wiener Criterion for Divergence-Form Uniformly Elliptic Operators

`PaperLib.Analysis.EllipticBoundaryContinuity.WienerRegularity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/EllipticBoundaryContinuity/WienerRegularity.lean) · 4 public theorems · 0 definitions · 1,496 lines

This module establishes the full equivalence between Wiener's dyadic capacity divergence condition `HasWienerConditionAt mu (Omega : Set _) x₀` and variational boundary regularity `IsDivRegularBoundaryPoint mu Omega a x₀` for second-order divergence-form operators `-div(a ∇·)` with measurable, uniformly elliptic, symmetric matrix coefficients `a` on bounded open subsets `Omega ⊆ ℝ^ι` in dimensions `|ι| ≥ 3`.

**Main declarations**

- `TauCeti.PDE.isSymm_extendEllipticMatrix`: symmetry preservation under isotropic extension.
- `TauCeti.PDE.hasWienerConditionAt_imp_isDivRegularBoundaryPoint`: Wiener's condition implies divergence-form boundary regularity (via capacitary contraction iteration).
- `TauCeti.PDE.not_hasWienerConditionAt_exists_irregular_solution`: failure of Wiener's condition produces a smooth compactly supported boundary datum `0 ≤ g ≤ 1` with `g x₀ = 1` and a weak `a`-harmonic solution whose precise representative takes values `< 1 / 2` arbitrarily close to `x₀` inside `Omega`.
- `TauCeti.PDE.isDivRegularBoundaryPoint_imp_hasWienerConditionAt`: divergence-form boundary regularity implies Wiener's capacity divergence condition.

**Literature-linked results**

- *theorem, close match* — Establishes both directions of Wieners dyadic capacity criterion for variational boundary regularity of symmetric uniformly elliptic operators. (4 declarations; Littman, Stampacchia & Weinberger 1963)

**Sources**: [Malý & Ziemer 1997](https://doi.org/10.1090/surv/051), *Fine Regularity of Solutions of Elliptic Partial Differential Equations*; [Littman, Stampacchia & Weinberger 1963](https://openalex.org/W2002996216), *Regular points for elliptic equations with discontinuous coefficients*


