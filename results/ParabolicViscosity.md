# Parabolic Viscosity

Area `PaperLib.Analysis.ParabolicViscosity` of DeepMind's PaperLib: 11 modules, 408 public theorems, 46 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BarlesSouganidis1D` | 28 | One-Dimensional Barles--Souganidis Convergence |
| `EllipticSums` | 33 | The Crandall–Ishii Elliptic Theorem on Sums |
| `JensenLemma` | 26 | Jensen's Lemma and the Crandall–Ishii Sup-Convolution Matrix Estimate |
| `OneDimComparison` | 3 | One-Dimensional Parabolic Comparison Principle and Strong Uniqueness |
| `OneDimViscosity` | 47 | One-Dimensional Parabolic Viscosity Solutions, Consistency, and Stability |
| `OpenTimeBridge` | 48 | Parabolic `C^{1,2}` Test Functions, Two-Sided Viscosity Solutions, and Open-Time Semijet Bridge |
| `ParabolicMaxPrinciple` | 20 | Multi-Time Parabolic Maximum Principles and First-Touching Lemmas |
| `ParabolicSums` | 44 | Multi-Time One-Sided Parabolic Theorem on Sums |
| `Semijet` | 99 | Elliptic and Multi-Time One-Sided Parabolic Semijets |
| `SemijetCalculus` | 51 | Semijet Calculus for Elliptic and One-Sided Parabolic Viscosity Solutions |
| `SemijetChainRule` | 9 | Monotone `C²` Scalar Chain Rule for Second-Order Semijets |

### One-Dimensional Barles--Souganidis Convergence

`PaperLib.Analysis.ParabolicViscosity.BarlesSouganidis1D` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParabolicViscosity/BarlesSouganidis1D.lean) · 28 public theorems · 7 definitions · 1,471 lines

Flags: 4 formalization caveats

standard Lean axioms Barles--Souganidis convergence of monotone, stable, consistent explicit finite-difference schemes to one-dimensional parabolic viscosity solutions on `ℝ × [0, T]`, together with the Erratum 1 sharpness counterexample showing that singleton-family monotonicity is insufficient.

**Main declarations**

- `TauCeti.PDE.fdStep1D`, `TauCeti.PDE.fdGrid1D`, `TauCeti.PDE.fdScheme1D`, `TauCeti.PDE.dualFD1D`: explicit 3-point finite-difference step, grid, piecewise-constant scheme, and dual discrete operator.
- `TauCeti.PDE.upperHalfLim1D`, `TauCeti.PDE.lowerHalfLim1D`, `TauCeti.PDE.upperHalfLim1D_smoothBoundedSubsol1D`, `TauCeti.PDE.lowerHalfLim1D_smoothBoundedSupersol1D`: Barles--Souganidis half-relaxed limits and their viscosity sub- and supersolution properties.
- `TauCeti.PDE.barles_souganidis_1D`, `TauCeti.PDE.barles_souganidis_1D_of_shift_equivariant`: repaired Barles--Souganidis convergence theorems.
- `TauCeti.PDE.exists_erratum1_singleton_monotonicity_counterexample`: Erratum 1 sharpness counterexample.

**Literature-linked results**

- *theorem, close match* — Proves Barles-Souganidis convergence of monotone, stable, consistent schemes to 1D parabolic viscosity solutions and gives a singleton-monotonicity counterexample. (28 declarations; Barles & Souganidis 1991; Crandall, Ishii & Lions 1992)

**Sources**: [Bardi & Capuzzo-Dolcetta 1997](https://doi.org/10.1007/978-0-8176-4755-1), *Optimal Control and Viscosity Solutions of Hamilton-Jacobi-Bellman Equations*; [Lieberman 1996](https://doi.org/10.1142/3302), *Second Order Parabolic Differential Equations*; [Barles & Souganidis 1991](https://doi.org/10.3233/asy-1991-4305), *Convergence of approximation schemes for fully nonlinear second order equations*; [Crandall, Ishii & Lions 1992](https://doi.org/10.1090/s0273-0979-1992-00266-5), *User’s guide to viscosity solutions of second order partial differential equations*


### The Crandall–Ishii Elliptic Theorem on Sums

`PaperLib.Analysis.ParabolicViscosity.EllipticSums` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParabolicViscosity/EllipticSums.lean) · 33 public theorems · 4 definitions · 1,174 lines

Flags: 1 formalization caveat

Pure-proof under standard Lean axioms of the Crandall–Ishii elliptic theorem on sums (maximum principle for semicontinuous functions) on `PaperLib.Analysis.ParabolicViscosity.{Semijet,JensenLemma}`:

1. **Product packing (`sigmaPack`, `sigmaUnpack`)**: identifies `∀ i, EuclideanSpace ℝ (α i)` with `EuclideanSpace ℝ (Σ i, α i)`, preserving inner products, norms, and `blockDiagonal'`.
2. **Quadratic sup-convolution (`quadSupConv`)**: attainment, domination, `lam⁻¹`-semiconvexity, continuity, magic jet transfer (`quadSupConv_jet_transfer`), and the global resolvent bound (`sum_quadSupConv_le_crandallIshiiResolvent`).
3. **Jensen–Alexandrov perturbation & Crandall–Ishii theorem**: separable Hessian splitting, Loewner compactness, core compact theorem (`crandallIshii_elliptic_of_quad_bound`), full locally compact theorem (`crandallIshii_elliptic`), compact/closed/open/`C²` test-function corollaries, and a `Fin 2` non-vacuity witness (`crandallIshii_elliptic_witness`).

**Main declarations**

- `TauCeti.PDE.sigmaPack`, `TauCeti.PDE.sigmaUnpack`: isometric packing/unpacking of product Euclidean spaces.
- `TauCeti.PDE.quadSupConv`, `TauCeti.PDE.quadSupConv_jet_transfer`, `TauCeti.PDE.sum_quadSupConv_le_crandallIshiiResolvent`: quadratic sup-convolution, magic jet transfer, and global Crandall–Ishii resolvent bound.
- `TauCeti.PDE.crandallIshii_elliptic_of_quad_bound`, `TauCeti.PDE.crandallIshii_elliptic`, `TauCeti.PDE.crandallIshii_elliptic_of_isCompact`, `TauCeti.PDE.crandallIshii_elliptic_of_isClosed`, `TauCeti.PDE.crandallIshii_elliptic_of_isOpen`, `TauCeti.PDE.crandallIshii_elliptic_of_isLocalMax_sub`, `TauCeti.PDE.crandallIshii_elliptic_witness`.

**Literature-linked results**

- *theorem, close match* — Proves the general elliptic Crandall-Ishii theorem on sums using Jensen's lemma and quadratic sup-convolution jet transfer. (33 declarations; Crandall, Ishii & Lions 1992; Ishii 1989)

**Sources**: [Bardi & Capuzzo-Dolcetta 1997](https://doi.org/10.1007/978-0-8176-4755-1), *Optimal Control and Viscosity Solutions of Hamilton-Jacobi-Bellman Equations*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Crandall, Ishii & Lions 1992](https://doi.org/10.1090/s0273-0979-1992-00266-5), *User’s guide to viscosity solutions of second order partial differential equations*; [Ishii 1989](https://doi.org/10.1002/cpa.3160420103), *On uniqueness and existence of viscosity solutions of fully nonlinear second-order elliptic PDE's*


### Jensen's Lemma and the Crandall–Ishii Sup-Convolution Matrix Estimate

`PaperLib.Analysis.ParabolicViscosity.JensenLemma` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParabolicViscosity/JensenLemma.lean) · 26 public theorems · 2 definitions · 986 lines

Flags: 1 formalization caveat

This module develops the two core analytical and linear-algebraic pillars behind the Crandall–Ishii theorem on sums for viscosity solutions of second-order elliptic partial differential equations:

1. **Jensen's Lemma and Alexandrov second-order expansion** (`namespace Viscosity`): Let `E` be a finite-dimensional real inner product space with an additive Haar measure `μ`, and let `w : E → ℝ` be semiconvex on an open ball `B(x₀, r)` (meaning `x ↦ w x + (K / 2) * ‖x‖ ^ 2` is convex on `B(x₀, r)` for some `K ≥ 0`). If `w` attains a strict maximum on `closedBall x₀ r₁` (`0 < r₁ < r`) at `x₀`, then for every `δ > 0` the Jensen contact set `jensenContactSet w x₀ r₁ δ` of points `x ∈ ball x₀ r₁` at which `y ↦ w y - ⟪p, y⟫_ℝ` attains a maximum on `closedBall x₀ r₁` for some `p ∈ closedBall 0 δ` has strictly positive Haar measure (`Viscosity.jensen_measure_pos`). Combining this with Alexandrov's theorem (`ConvexOn.ae_existsUnique_isPositive_isLittleO`) yields a point `x ∈ ball x₀ r₁`, a slope `p ∈ closedBall 0 δ`, and a symmetric operator `M` with `-K I ≤ M ≤ 0` giving a second-order Taylor expansion of `w` at `x` (`Viscosity.exists_hasSecondOrderTaylor_of_semiconvex_strictMax`), together with its symmetric matrix specialization on `EuclideanSpace ℝ ι` (`Viscosity.exists_matrix_hasSecondOrderTaylor_of_semiconvex_strictMax`).
2. **Positive semidefinite trace monotonicity and the Crandall–Ishii resolvent** (`namespace Matrix`): We prove trace nonnegativity and Loewner monotonicity of the matrix trace pairing against positive semidefinite matrices (`Matrix.PosSemidef.trace_mul_nonneg`, `Matrix.PosSemidef.trace_mul_le_trace_mul_of_le`, `Matrix.PosSemidef.trace_mul_le_trace_mul_of_le_left`), define the Crandall–Ishii sup-convolution resolvent `Matrix.crandallIshiiResolvent A lam = A * (1 - lam • A)⁻¹`, prove its exact quadratic sup-convolution identity (`Matrix.crandallIshii_quad_identity`, `Matrix.crandallIshii_quad_identity_euclidean`) and inequality (`Matrix.crandallIshii_quad_le`, `Matrix.crandallIshii_quad_le_euclidean`), prove positive definiteness of `1 - lam • A` for `0 ≤ lam` with `lam * ‖A‖ < 1` (`Matrix.posDef_one_sub_smul_of_mul_norm_lt_one`), and establish the Loewner upper bound `crandallIshiiResolvent A lam ≤ A + κ • A ^ 2` for `κ > 0` and `0 < lam ≤ κ / (1 + κ * ‖A‖)` (`Matrix.crandallIshii_resolvent_le_add_sq_of_le`, `Matrix.crandallIshii_resolvent_le_add_sq`).

**Main declarations**

- `Viscosity.jensenContactSet`, `Viscosity.jensenContactSet_def`, `Viscosity.mem_jensenContactSet_iff`, `Viscosity.jensenContactSet_mono_delta`
- `Viscosity.jensen_measure_pos`
- `Viscosity.exists_hasSecondOrderTaylor_of_semiconvex_strictMax`
- `Viscosity.exists_matrix_hasSecondOrderTaylor_of_semiconvex_strictMax`
- `Matrix.PosSemidef.trace_mul_nonneg`, `Matrix.PosSemidef.trace_mul_le_trace_mul_of_le`, `Matrix.PosSemidef.trace_mul_le_trace_mul_of_le_left`
- `Matrix.crandallIshiiResolvent`, `Matrix.crandallIshiiResolvent_def`, `Matrix.crandallIshiiResolvent_zero`, `Matrix.crandallIshiiResolvent_zero_left`, `Matrix.crandallIshiiResolvent_eq_inv_mul`, `Matrix.isSymm_crandallIshiiResolvent`
- `Matrix.IsSymm.abs_eigenvalues_le_norm`, `Matrix.inv_crandallIshiiParam`, `Matrix.posDef_one_sub_smul_of_mul_norm_lt_one`, `Matrix.posDef_one_sub_crandallIshiiParam`
- `Matrix.crandallIshii_quad_identity`, `Matrix.crandallIshii_quad_identity_euclidean`, `Matrix.crandallIshii_quad_le`, `Matrix.crandallIshii_quad_le_euclidean`
- `Matrix.crandallIshii_resolvent_le_add_sq_of_le`, `Matrix.crandallIshii_resolvent_le_add_sq`
- `Viscosity.jensenContactSet_witness`, `Matrix.crandallIshiiResolvent_witness`

**Literature-linked results**

- *theorem, close match* — Proves Jensen's measure-positivity lemma for linear tilts, Alexandrov differentiability transfer, and the sharp Loewner matrix inequality. (26 declarations; Jensen 1988; Ishii 1989; Crandall, Ishii & Lions 1992)

**Sources**: [Bardi & Capuzzo-Dolcetta 1997](https://doi.org/10.1007/978-0-8176-4755-1), *Optimal Control and Viscosity Solutions of Hamilton-Jacobi-Bellman Equations*; [Taylor 2010](https://doi.org/10.1007/978-1-4419-7055-8), *Partial Differential Equations I*; [Jensen 1988](https://doi.org/10.1007/bf00281780), *The maximum principle for viscosity solutions of fully nonlinear second order partial differential equations*; [Crandall, Ishii & Lions 1992](https://doi.org/10.1090/s0273-0979-1992-00266-5), *User’s guide to viscosity solutions of second order partial differential equations*; [Ishii 1989](https://doi.org/10.1002/cpa.3160420103), *On uniqueness and existence of viscosity solutions of fully nonlinear second-order elliptic PDE's*


### One-Dimensional Parabolic Comparison Principle and Strong Uniqueness

`PaperLib.Analysis.ParabolicViscosity.OneDimComparison` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParabolicViscosity/OneDimComparison.lean) · 3 public theorems · 0 definitions · 456 lines

Comparison principle and strong uniqueness for bounded uniformly continuous one-dimensional parabolic viscosity solutions via `TauCeti.PDE.parabolic_min_principle_two_var`.

**Main declarations**

- `TauCeti.PDE.parabolic_comparison_1D_core`: comparison core on `ℝ × (0, T]` for bounded semicontinuous `SmoothBoundedSubsol1D` pairs satisfying a uniform initial-layer bound.
- `TauCeti.PDE.parabolic_comparison_1D`: 1D parabolic comparison principle on `ℝ × [0, T]`.
- `TauCeti.PDE.parabolic_viscosity_uniqueness_1D`: strong uniqueness for bounded uniformly continuous 1D parabolic viscosity solutions on `ℝ × [0, T]`.

**Literature-linked results**

- *theorem, close match* — Proves the comparison principle and strong uniqueness for 1D bounded uniformly continuous parabolic viscosity solutions via variable-doubling. (3 declarations; Crandall, Ishii & Lions 1992; Crandall & Lions 1983; Jensen 1988)

**Sources**: [Bardi & Capuzzo-Dolcetta 1997](https://doi.org/10.1007/978-0-8176-4755-1), *Optimal Control and Viscosity Solutions of Hamilton-Jacobi-Bellman Equations*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Crandall, Ishii & Lions 1992](https://doi.org/10.1090/s0273-0979-1992-00266-5), *User’s guide to viscosity solutions of second order partial differential equations*; [Crandall & Lions 1983](https://doi.org/10.1090/s0002-9947-1983-0690039-8), *Viscosity Solutions of Hamilton-Jacobi Equations*; [Jensen 1988](https://doi.org/10.1007/bf00281780), *The maximum principle for viscosity solutions of fully nonlinear second order partial differential equations*


### One-Dimensional Parabolic Viscosity Solutions, Consistency, and Stability

`PaperLib.Analysis.ParabolicViscosity.OneDimViscosity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParabolicViscosity/OneDimViscosity.lean) · 47 public theorems · 8 definitions · 1,378 lines

Foundations (under standard Lean axioms) for one-dimensional parabolic viscosity solutions of `v_t + G(v_x, v_{xx}) = 0` on `ℝ × (0, T]`, semijet bridge to `parabolicSuperjet1Closure`, classical-to-viscosity consistency, and Crandall--Lions stability.

**Main declarations**

- `TauCeti.PDE.IsDegenerateElliptic1D`, `TauCeti.PDE.dualOp1D`, `TauCeti.PDE.IsParabolicTestFun1D`, `TauCeti.PDE.IsParabolicViscositySubsol1D`, `TauCeti.PDE.IsParabolicViscositySupersol1D`, `TauCeti.PDE.IsParabolicViscositySol1D`: 1D parabolic viscosity definitions and sign duality.
- `TauCeti.PDE.SmoothBoundedSubsol1D`, `TauCeti.PDE.le_zero_of_mem_parabolicSuperjet1Closure_of_subsol`, `TauCeti.PDE.zero_le_of_mem_parabolicSubjet1Closure_of_supersol`: semijet closure bridges.
- `TauCeti.PDE.isParabolicViscositySubsol1D_of_classical`, `TauCeti.PDE.isParabolicViscositySupersol1D_of_classical`, `TauCeti.PDE.isParabolicViscositySol1D_of_classical`, `TauCeti.PDE.isParabolicViscositySubsol1D_of_tendstoLocallyUniformly`, `TauCeti.PDE.isParabolicViscositySupersol1D_of_tendstoLocallyUniformly`: classical-to-viscosity consistency and Crandall--Lions stability.
- `TauCeti.PDE.isDegenerateElliptic1D_neg_snd`, `TauCeti.PDE.not_isDegenerateElliptic1D_snd`, `TauCeti.PDE.not_isParabolicViscositySubsol1D_time_linear`, `TauCeti.PDE.heat_quadratic_isParabolicViscositySol1D`: non-vacuity and separation witnesses.

**Literature-linked results**

- *theorem, close match* — Proves equivalence with parabolic superjets, classical-to-viscosity consistency, and Crandall-Lions stability under local uniform convergence. (47 declarations; Crandall & Lions 1983; Crandall, Evans & Lions 1984; Crandall, Ishii & Lions 1992)

**Sources**: [Bardi & Capuzzo-Dolcetta 1997](https://doi.org/10.1007/978-0-8176-4755-1), *Optimal Control and Viscosity Solutions of Hamilton-Jacobi-Bellman Equations*; [Lieberman 1996](https://doi.org/10.1142/3302), *Second Order Parabolic Differential Equations*; [Crandall & Lions 1983](https://doi.org/10.1090/s0002-9947-1983-0690039-8), *Viscosity Solutions of Hamilton-Jacobi Equations*; [Crandall, Evans & Lions 1984](https://doi.org/10.2307/1999247), *Some properties of viscosity solutions of Hamilton-Jacobi equations*; [Crandall, Ishii & Lions 1992](https://doi.org/10.1090/s0273-0979-1992-00266-5), *User’s guide to viscosity solutions of second order partial differential equations*


### Parabolic `C^{1,2}` Test Functions, Two-Sided Viscosity Solutions, and Open-Time Semijet Bridge

`PaperLib.Analysis.ParabolicViscosity.OpenTimeBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParabolicViscosity/OpenTimeBridge.lean) · 48 public theorems · 5 definitions · 1,211 lines

Parabolic `C^{1,2}` test functions (`IsParabolicC12On`, `IsParabolicC12At`), two-sided viscosity sub/supersolutions for `∂_t u + L(t, x, u, ∇u, D²u) = 0`, classical consistency, the `Ioo` vs `Ioc` semijet bridge and Ishii barrier reduction, Perron closure stability on `uscEnvelope`, and `Fin 2` non-vacuity and separation witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`IsParabolicC12On`, `isParabolicC12On_def`, `isParabolicC12On_iff`, `IsParabolicC12On.mono`, `IsParabolicC12At`, `isParabolicC12At_def`, `isParabolicC12At_iff`, `IsParabolicC12On.isParabolicC12At`, `IsParabolicC12At.continuousAt`, `IsParabolicC12At.differentiableAt_time`, `IsParabolicC12At.contDiffAt_space`, `IsParabolicC12At.continuousAt_deriv_time`, `IsParabolicC12At.continuousAt_grad`, `IsParabolicC12At.continuousAt_hessian`, `isParabolicC12On_of_contDiffOn`, `isParabolicC12At_of_contDiffAt`, `isParabolicC12On_const_smul`, `isParabolicC12On_neg`, `isParabolicC12On_add`, `isParabolicC12On_sub`, `isParabolicC12At_neg`, `isParabolicC12At_add`, `isParabolicC12At_sub`, `isParabolicC12At_const_smul`, `isParabolicC12On_of_time_add_spatial`, `isParabolicC12At_of_time_add_spatial`, `isParabolicC12At_add_time`, `IsTwoSidedParabolicSubsolutionOn`, `isTwoSidedParabolicSubsolutionOn_def`, `isTwoSidedParabolicSubsolutionOn_iff`, `IsTwoSidedParabolicSupersolutionOn`, `isTwoSidedParabolicSupersolutionOn_def`, `isTwoSidedParabolicSupersolutionOn_iff`, `isTwoSidedParabolicSupersolutionOn_iff_neg`, `isTwoSidedParabolicSubsolutionOn_mono`, `isTwoSidedParabolicSupersolutionOn_mono`, `isTwoSidedParabolicSubsolutionOn_of_classical`, `isTwoSidedParabolicSupersolutionOn_of_classical`, `mem_parabolicSuperjet1_Ioc_iff_Ioo`, `mem_parabolicSubjet1_Ioc_iff_Ioo` …

**Literature-linked results**

- *theorem, close match* — Proves classical consistency, Ishii's barrier bridge between open and half-open time cylinders, Perron supremum closure, and separation witnesses. (48 declarations; Crandall, Ishii & Lions 1992; Ishii 1987; Crandall & Lions 1983)

**Sources**: [Bardi & Capuzzo-Dolcetta 1997](https://doi.org/10.1007/978-0-8176-4755-1), *Optimal Control and Viscosity Solutions of Hamilton-Jacobi-Bellman Equations*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Crandall, Ishii & Lions 1992](https://doi.org/10.1090/s0273-0979-1992-00266-5), *User’s guide to viscosity solutions of second order partial differential equations*; [Ishii 1987](https://doi.org/10.1215/s0012-7094-87-05521-9), *Perron’s method for Hamilton-Jacobi equations*; [Crandall & Lions 1983](https://doi.org/10.1090/s0002-9947-1983-0690039-8), *Viscosity Solutions of Hamilton-Jacobi Equations*


### Multi-Time Parabolic Maximum Principles and First-Touching Lemmas

`PaperLib.Analysis.ParabolicViscosity.ParabolicMaxPrinciple` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParabolicViscosity/ParabolicMaxPrinciple.lean) · 20 public theorems · 3 definitions · 1,205 lines

Parabolic maximum and minimum principles for sums of semicontinuous functions with smooth test functions, two-variable `(x, y; t, s)` difference specialization, first-touching predicates and backward-cone reductions under left-continuity, and a sharp counterexample showing left-continuity cannot be dropped for discontinuous upper semicontinuous functions.

**Main declarations**

- `TauCeti.PDE.mem_parabolicSuperjet_of_taylor`, `TauCeti.PDE.parabolic_taylor_of_contDiffAt_spatial_time`, `TauCeti.PDE.mem_parabolicSuperjet_of_contDiffAt_spatial_time`, `TauCeti.PDE.mem_parabolicSubjet_of_contDiffAt_spatial_time`: multi-time parabolic Taylor superjet and subjet characterizations.
- `TauCeti.PDE.parabolic_max_principle_superjet`, `TauCeti.PDE.parabolic_min_principle_subjet`, `TauCeti.PDE.parabolic_max_principle_of_contDiff`, `TauCeti.PDE.parabolic_min_principle_of_contDiff`: multi-time parabolic maximum and minimum principles for semicontinuous functions.
- `TauCeti.PDE.parabolic_min_principle_two_var`: two-variable `(x, y; t, s)` difference specialization returning `X, Y : Matrix (Fin d) (Fin d) ℝ` with `H - κ • H ^ 2 ≤ Matrix.fromBlocks X 0 0 (-Y) ≤ (κ⁻¹ + ‖H‖) • 1`.
- `TauCeti.PDE.TouchesFirstTimeFromBelow`, `TauCeti.PDE.TouchesFirstTimeFromAbove`: first-touching predicates relative to the Euclidean norm on time tuples.
- `TauCeti.PDE.backward_le_of_touchesFirstTimeFromBelow`, `TauCeti.PDE.backward_ge_of_touchesFirstTimeFromAbove`, `TauCeti.PDE.parabolic_max_principle_of_touchesFirstTimeFromBelow`, `TauCeti.PDE.parabolic_min_principle_of_touchesFirstTimeFromAbove`: backward-cone reduction and first-touching parabolic maximum/minimum principles.
- `TauCeti.PDE.exists_discontinuous_usc_counterexample_first_touching`: sharp counterexample showing left-continuity cannot be dropped from first-touching backward-cone reductions.
- `TauCeti.PDE.parabolic_min_principle_two_var_witness`: nontrivial `Fin 2` non-vacuity witness.

**Literature-linked results**

- *theorem, close match* — Proves multi-time parabolic maximum and minimum principles, first-touching backward-cone reductions, and a left-continuity necessity counterexample. (20 declarations; Crandall, Ishii & Lions 1992; Jensen 1988; Ishii 1989)

**Sources**: [Bardi & Capuzzo-Dolcetta 1997](https://doi.org/10.1007/978-0-8176-4755-1), *Optimal Control and Viscosity Solutions of Hamilton-Jacobi-Bellman Equations*; [Protter & Weinberger 1984](https://doi.org/10.1007/978-1-4612-5282-5), *Maximum Principles in Differential Equations*; [Crandall, Ishii & Lions 1992](https://doi.org/10.1090/s0273-0979-1992-00266-5), *User’s guide to viscosity solutions of second order partial differential equations*; [Jensen 1988](https://doi.org/10.1007/bf00281780), *The maximum principle for viscosity solutions of fully nonlinear second order partial differential equations*; [Ishii 1989](https://doi.org/10.1002/cpa.3160420103), *On uniqueness and existence of viscosity solutions of fully nonlinear second-order elliptic PDE's*


### Multi-Time One-Sided Parabolic Theorem on Sums

`PaperLib.Analysis.ParabolicViscosity.ParabolicSums` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParabolicViscosity/ParabolicSums.lean) · 44 public theorems · 5 definitions · 1,137 lines

Pure-proof under standard Lean axioms of the multi-time one-sided parabolic theorem on sums by space-time lifting and reduction to `TauCeti.PDE.crandallIshii_elliptic_of_quad_bound`:

1. **Space-time packing & spatial matrix lifting**: identifies `EuclideanSpace ℝ β × ℝ` with `EuclideanSpace ℝ (Option β)` via `spaceTimePack`, `spaceTimeSpatial`, and `spaceTimeTime`; lifts spatial block matrices via `liftSpatialMatrix` and projects space-time matrices to their spatial block via `projSpatialMatrix`, preserving symmetry, squares, quadratic forms, and Euclidean operator norms (`l2_opNorm_liftSpatialMatrix`).
2. **Parabolic theorem on sums**: proves `parabolic_theorem_on_sums` for locally compact spatial domains `Ω i` and intervals `I i` (`Set.OrdConnected`), together with compact, closed, open, and dual subjet specializations (`parabolic_theorem_on_sums_of_isCompact`, `parabolic_theorem_on_sums_of_isClosed`, `parabolic_theorem_on_sums_of_isOpen`, `parabolic_theorem_on_sums_subjet`).
3. **Non-vacuity witness**: `parabolic_theorem_on_sums_witness` on `Fin 2`.

**Main declarations**

- `TauCeti.PDE.spaceTimePack`, `TauCeti.PDE.spaceTimeSpatial`, `TauCeti.PDE.spaceTimeTime`, `TauCeti.PDE.liftSpatialMatrix`, `TauCeti.PDE.projSpatialMatrix`, `TauCeti.PDE.l2_opNorm_liftSpatialMatrix`.
- `TauCeti.PDE.parabolic_theorem_on_sums`, `TauCeti.PDE.parabolic_theorem_on_sums_of_isCompact`, `TauCeti.PDE.parabolic_theorem_on_sums_of_isClosed`, `TauCeti.PDE.parabolic_theorem_on_sums_of_isOpen`, `TauCeti.PDE.parabolic_theorem_on_sums_subjet`, `TauCeti.PDE.parabolic_theorem_on_sums_witness`.

**Literature-linked results**

- *theorem, close match* — Proves the multi-time one-sided parabolic theorem on sums by lifting parabolic semijets to the elliptic Crandall-Ishii sum theorem. (44 declarations; Crandall, Ishii & Lions 1992; Ishii 1989)

**Sources**: [Bardi & Capuzzo-Dolcetta 1997](https://doi.org/10.1007/978-0-8176-4755-1), *Optimal Control and Viscosity Solutions of Hamilton-Jacobi-Bellman Equations*; [Lieberman 1996](https://doi.org/10.1142/3302), *Second Order Parabolic Differential Equations*; [Crandall, Ishii & Lions 1992](https://doi.org/10.1090/s0273-0979-1992-00266-5), *User’s guide to viscosity solutions of second order partial differential equations*; [Ishii 1989](https://doi.org/10.1002/cpa.3160420103), *On uniqueness and existence of viscosity solutions of fully nonlinear second-order elliptic PDE's*


### Elliptic and Multi-Time One-Sided Parabolic Semijets

`PaperLib.Analysis.ParabolicViscosity.Semijet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParabolicViscosity/Semijet.lean) · 99 public theorems · 12 definitions · 1,456 lines

Second-order elliptic semijets `J^{2,+}_Ω u(x₀)`, `J^{2,-}_Ω u(x₀)` and their closures `J̄^{2,+}_Ω u(x₀)`, `J̄^{2,-}_Ω u(x₀)`, multi-time one-sided parabolic semijets `𝒫^{2,+}_{Ω × S} u(x₀, t₀)`, `𝒫^{2,-}_{Ω × S} u(x₀, t₀)` and their closures, single-time specializations on `Ω × I`, and their fundamental properties: symmetry of the second-order matrix, sign duality, domain monotonicity, spatial and one-sided temporal locality, inclusion in and diagonal-sequence closedness of closures, exact `Fin 1` equivalence, spatial slice restriction, and nontrivial positive and negative witnesses.

**Main declarations**

- `TauCeti.PDE.ellipticSuperjet`, `TauCeti.PDE.ellipticSubjet`, `TauCeti.PDE.ellipticSuperjetClosure`, `TauCeti.PDE.ellipticSubjetClosure`: second-order elliptic semijets and their closures on `EuclideanSpace ℝ ι`.
- `TauCeti.PDE.parabolicSuperjet`, `TauCeti.PDE.parabolicSubjet`, `TauCeti.PDE.parabolicSuperjetClosure`, `TauCeti.PDE.parabolicSubjetClosure`: multi-time one-sided parabolic semijets and their closures.
- `TauCeti.PDE.parabolicSuperjet1`, `TauCeti.PDE.parabolicSubjet1`, `TauCeti.PDE.parabolicSuperjet1Closure`, `TauCeti.PDE.parabolicSubjet1Closure`: single-time one-sided parabolic semijets and their closures, with exact equivalences to `κ = Fin 1`.
- `TauCeti.PDE.mem_ellipticSubjet_iff_neg`, `TauCeti.PDE.mem_parabolicSubjet_iff_neg`, `TauCeti.PDE.mem_parabolicSubjet1_iff_neg`: sign duality between subjets and superjets (and their closures).
- `TauCeti.PDE.ellipticSuperjet_mono`, `TauCeti.PDE.parabolicSuperjet_mono`, `TauCeti.PDE.parabolicSuperjet1_mono`, `TauCeti.PDE.ellipticSuperjet_congr_nhds`, `TauCeti.PDE.parabolicSuperjet_congr_nhds`, `TauCeti.PDE.parabolicSuperjet1_congr_nhds`: domain monotonicity and neighborhood locality.
- `TauCeti.PDE.mem_ellipticSuperjetClosure_of_tendsto`, `TauCeti.PDE.mem_parabolicSuperjetClosure_of_tendsto`, `TauCeti.PDE.mem_parabolicSuperjet1Closure_of_tendsto`: diagonal-sequence closedness of closures.
- `TauCeti.PDE.mem_ellipticSuperjet_of_mem_parabolicSuperjet`: spatial slice restriction from multi-time parabolic semijets to elliptic semijets.

**Literature-linked results**

- *theorem, close match* — Proves matrix symmetry, sign duality, domain monotonicity, locality, and test-function containment for elliptic and parabolic semijets. (99 declarations; Crandall, Ishii & Lions 1992; Crandall & Lions 1983; Crandall, Evans & Lions 1984)

**Sources**: [Bardi & Capuzzo-Dolcetta 1997](https://doi.org/10.1007/978-0-8176-4755-1), *Optimal Control and Viscosity Solutions of Hamilton-Jacobi-Bellman Equations*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Crandall, Ishii & Lions 1992](https://doi.org/10.1090/s0273-0979-1992-00266-5), *User’s guide to viscosity solutions of second order partial differential equations*; [Crandall & Lions 1983](https://doi.org/10.1090/s0002-9947-1983-0690039-8), *Viscosity Solutions of Hamilton-Jacobi Equations*; [Crandall, Evans & Lions 1984](https://doi.org/10.2307/1999247), *Some properties of viscosity solutions of Hamilton-Jacobi equations*


### Semijet Calculus for Elliptic and One-Sided Parabolic Viscosity Solutions

`PaperLib.Analysis.ParabolicViscosity.SemijetCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParabolicViscosity/SemijetCalculus.lean) · 51 public theorems · 0 definitions · 1,349 lines

Second-order semijet calculus rules for `TauCeti.PDE.ellipticSuperjet`, `TauCeti.PDE.ellipticSubjet`, `TauCeti.PDE.parabolicSuperjet1`, `TauCeti.PDE.parabolicSubjet1`, and their sequential closures, reusing `TauCeti.PDE.spatialHessianMatrix` for coordinate Hessians:

1. **Test-function and `C²` Taylor characterizations** for elliptic and single-time parabolic superjets and subjets, plus the quadratic-polynomial converse.
2. **Positive scalar multiplication** (`c > 0`) on elliptic and single-time parabolic superjets, subjets, and their closures.
3. **Smooth spatial and space-time shift rules** (`u + h`, `u - h`, `u + φ`, `u - φ`) on elliptic and single-time parabolic semijets and their closures.
4. **Time-weight product and quotient/inverse rules** (`g(t) * u(x, t)` and `u(x, t) / g(t)`) on single-time parabolic semijets and their closures.
5. **Non-vacuity witness** on `ℝ²` (`Fin 2`) exercising the time-weight product and scaling rules.

**Main declarations**

- `TauCeti.PDE.mem_ellipticSuperjet_of_contDiffAt_isLocalMaxOn_sub`, `TauCeti.PDE.mem_parabolicSuperjet1_of_contDiffAt_isLocalMaxOn_sub`.
- `TauCeti.PDE.mem_parabolicSuperjet1_smul_iff`, `TauCeti.PDE.mem_parabolicSuperjet1Closure_smul_iff`.
- `TauCeti.PDE.mem_parabolicSuperjet1_add_iff`, `TauCeti.PDE.mem_parabolicSuperjet1Closure_add_spatial_iff`, `TauCeti.PDE.mem_parabolicSubjet1Closure_add_spatial_iff`.
- `TauCeti.PDE.mem_parabolicSuperjet1_mul_time_of_nonneg`, `TauCeti.PDE.mem_parabolicSuperjet1Closure_mul_time_of_nonneg`, `TauCeti.PDE.mem_parabolicSubjet1Closure_mul_time_of_nonneg`, `TauCeti.PDE.mem_parabolicSuperjet1Closure_mul_time_iff`, `TauCeti.PDE.mem_parabolicSuperjet1_of_mul_time_pos`, `TauCeti.PDE.mem_parabolicSuperjet1Closure_of_mul_time_pos`, `TauCeti.PDE.mem_parabolicSuperjet1Closure_div_time_iff`.

**Literature-linked results**

- *theorem, close match* — Establishes C^2 test-function and Taylor characterizations, quadratic witnesses, and sum/scaling calculus for elliptic and parabolic semijets. (51 declarations; Crandall, Ishii & Lions 1992; Crandall, Evans & Lions 1984)

**Sources**: [Bardi & Capuzzo-Dolcetta 1997](https://doi.org/10.1007/978-0-8176-4755-1), *Optimal Control and Viscosity Solutions of Hamilton-Jacobi-Bellman Equations*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Crandall, Ishii & Lions 1992](https://doi.org/10.1090/s0273-0979-1992-00266-5), *User’s guide to viscosity solutions of second order partial differential equations*; [Crandall, Evans & Lions 1984](https://doi.org/10.2307/1999247), *Some properties of viscosity solutions of Hamilton-Jacobi equations*


### Monotone `C²` Scalar Chain Rule for Second-Order Semijets

`PaperLib.Analysis.ParabolicViscosity.SemijetChainRule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParabolicViscosity/SemijetChainRule.lean) · 9 public theorems · 0 definitions · 663 lines

Monotone `C²` scalar composition calculus (`v = ψ ∘ u` with `deriv ψ > 0`) for `TauCeti.PDE.parabolicSuperjet1`, `TauCeti.PDE.parabolicSubjet1`, `TauCeti.PDE.ellipticSuperjet`, `TauCeti.PDE.ellipticSubjet`, and their sequential closures, together with concrete `Fin 2` non-vacuity witnesses on single-time parabolic superjets and subjets.

**Main declarations**

- `TauCeti.PDE.mem_parabolicSuperjet1_comp_iff`, `TauCeti.PDE.mem_parabolicSubjet1_comp_iff`, `TauCeti.PDE.mem_parabolicSuperjet1Closure_comp_iff`, `TauCeti.PDE.mem_parabolicSubjet1Closure_comp_iff`.
- `TauCeti.PDE.mem_ellipticSuperjet_comp_iff`, `TauCeti.PDE.mem_ellipticSubjet_comp_iff`, `TauCeti.PDE.mem_ellipticSuperjetClosure_comp_iff`, `TauCeti.PDE.mem_ellipticSubjetClosure_comp_iff`.

**Literature-linked results**

- *theorem, close match* — Proves exact forward and closure chain rules for monotone C^2 scalar compositions across elliptic and parabolic superjets and subjets. (9 declarations; Crandall, Ishii & Lions 1992; Crandall, Evans & Lions 1984)

**Sources**: [Bardi & Capuzzo-Dolcetta 1997](https://doi.org/10.1007/978-0-8176-4755-1), *Optimal Control and Viscosity Solutions of Hamilton-Jacobi-Bellman Equations*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Crandall, Ishii & Lions 1992](https://doi.org/10.1090/s0273-0979-1992-00266-5), *User’s guide to viscosity solutions of second order partial differential equations*; [Crandall, Evans & Lions 1984](https://doi.org/10.2307/1999247), *Some properties of viscosity solutions of Hamilton-Jacobi equations*


