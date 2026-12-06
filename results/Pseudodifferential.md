# Pseudodifferential

Area `PaperLib.Analysis.Pseudodifferential` of DeepMind's PaperLib: 32 modules, 610 public theorems, 107 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ClassicalAdjoint` | 25 | Classical Formal Adjoints and Subprincipal Conjugate-Symmetry |
| `CoordinateSymbolCalculus` | 29 | Normal-Coordinate Symbol Calculus on `CoordinateSpace n` |
| `DiagonalHyperbolicEnergy` | 13 | Energy Estimates, Uniqueness, and Double-Mollified ODE Bounds for Diagonal Hyperbolic Systems |
| `DiagonalHyperbolicSystem` | 3 | Existence and Well-Posedness for Diagonal-Real Pseudodifferential Hyperbolic Systems |
| `FriedrichsCommutator` | 16 | Friedrichs Mollifier Symbol and Uniform Commutator Estimates |
| `Garding/Scalar` | 2 | High-Frequency Scalar Pseudodifferential Gårding Inequality and Sharpness |
| `KatoMajdaParaproduct` | 46 | Littlewood–Paley Paraproduct and Tame Product Estimate |
| `KatoPonceKernel` | 21 | Enlarged Dyadic Symbol Pieces, Kernel Decay, and Spatial Mollification |
| `NormalParametrix` | 4 | Normal-Coordinate Classical Parametrix and Residue Symbol |
| `PhaseSpaceFactor` | 26 | Symplectic Alignment, Implicit Derivative Bounds, and Coordinate Splitting |
| `PseudodifferentialHyperbolic/CaseTwoBounds` | 1 | Case 2 Local Model Bounds for the Fefferman–Phong Induction |
| `PseudodifferentialHyperbolic/EnergyEstimate` | 6 | Hyperbolic Pseudodifferential Evolution, `H^s` Energy Bounds, and Cauchy Uniqueness |
| `PseudodifferentialHyperbolic/HormanderHypoellipticity` | 55 | Hörmander's Sum-of-Squares Lie Bracket Hypoellipticity Theorem |
| `PseudodifferentialHyperbolic/SharpGarding` | 15 | The Lax–Nirenberg and Hörmander Sharp Gårding Inequality |
| `SobolevCalculus/Algebra` | 17 | Sobolev Operator Algebra, `L²`-Adjoint Duality, and Smoothing Compactness |
| `SobolevCalculus/Elliptic` | 14 | Localized Elliptic Parametrices and Quantitative Sobolev Regularity |
| `SobolevCalculus/Fredholm` | 7 | Fredholm Stability and Index Invariance for Pseudodifferential Operators on Sobolev Spaces |
| `SphericalMoments` | 3 | Isotropic Spherical Fourth Moments on Unit Spheres |
| `Subprincipal` | 43 | Subprincipal Symbols, Cotangent Poisson Brackets, and Composition Laws |
| `Toroidal/Defs` | 87 | Toroidal Pseudodifferential and Periodic FIOs: Definitions and Difference Calculus |
| `Toroidal/KernelWeightedLp` | 10 | Toroidal Pseudodifferential and Periodic FIOs: Kernels, Weighted $L^p$, and Sharpness |
| `Toroidal/PhaseSharpness` | 3 | Zero-Dimensional Base Case and Translation-Phase Weighted Sharpness |
| `Toroidal/SpatialDecay` | 38 | Toroidal Pseudodifferential Operators: Binomial Expansion, Summation by Parts, and Spatial Decay |
| `UniformAdjointBounds` | 4 | Quantitative Uniform Adjoint Seminorm Bounds, `S⁰` Operator Bounds, and Real-Symbol Energy |
| `UniformAdjointSlice` | 6 | Quantitative Fourier Decay of Translated Cutoff Slices for Uniform Adjoints |
| `UniformSharpBounds` | 8 | Quantitative Seminorm Estimates and Continuity for Uniform Composition Calculus |
| `UniformSharpSlice` | 11 | Quantitative Slice Estimates for Uniform Pseudodifferential Composition |
| `UniformSobolevBounds` | 15 | General-Order Sobolev Composition, Bessel Conjugation, and Quantitative Operator Bounds |
| `WeylCommutator` | 8 | Global Weyl Commutator, Anticommutator, and Sandwich Remainder Bounds |
| `WeylIdentities` | 16 | Exact Weyl Operator Identities for Coordinate Derivatives and Fourier Multipliers |
| `WeylSliceBounds` | 11 | Weyl Coordinate-Slice Integrability and Quadratic-Factor Lower Bounds |
| `WodzickiResidue` | 47 | Wodzicki Residue and Second-Order Laplace-Type Symbol Calculus |

### Classical Formal Adjoints and Subprincipal Conjugate-Symmetry

`PaperLib.Analysis.Pseudodifferential.ClassicalAdjoint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Pseudodifferential/ClassicalAdjoint.lean) · 25 public theorems · 1 definitions · 590 lines

This module develops pointwise Hilbert-space adjunction on classical pseudodifferential symbols and establishes the Duistermaat–Hörmander subprincipal conjugate-symmetry identity `σ^sub(a*) = (σ^sub(a))†` on top of `TauCeti.ClassicalSymbol.adjoint` and `TauCeti.ClassicalSymbol.adjointTerm`, proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.ClassicalSymbol.pointwiseAdjoint`: classical promotion of the naive pointwise Hilbert-space adjoint `a†(x, ξ) = (a(x, ξ))†`, requiring no compact spatial support.

**Main results**

- `PaperLib.HomogeneousSymbol.adjoint_smul`, `PaperLib.HomogeneousSymbol.spatialDeriv_adjoint`, `PaperLib.HomogeneousSymbol.frequencyDeriv_adjoint`, `PaperLib.HomogeneousSymbol.poissonBracket_adjoint`: conjugate-linearity of pointwise Hilbert-space adjunction on homogeneous symbols, commutativity with spatial and frequency directional derivatives, and reversal of the operator-valued cotangent Poisson bracket.
- `PaperLib.HomogeneousSymbol.coefficient_adjointTerm_succ`: pointwise recursive evaluation of `TauCeti.HomogeneousSymbol.adjointTerm (k + 1) p`.
- `PaperLib.ClassicalSymbol.toSymbol_pointwiseAdjoint`, `PaperLib.ClassicalSymbol.term_pointwiseAdjoint`, `PaperLib.ClassicalSymbol.principal_pointwiseAdjoint`, `PaperLib.ClassicalSymbol.pointwiseAdjoint_pointwiseAdjoint`, `PaperLib.ClassicalSymbol.pointwiseAdjoint_zero`, `PaperLib.ClassicalSymbol.pointwiseAdjoint_add`, `PaperLib.ClassicalSymbol.pointwiseAdjoint_neg`, `PaperLib.ClassicalSymbol.pointwiseAdjoint_sub`, `PaperLib.ClassicalSymbol.pointwiseAdjoint_smul`, `PaperLib.ClassicalSymbol.subprincipal_pointwiseAdjoint`: algebraic laws and subprincipal formula for `pointwiseAdjoint`, exhibiting the sign-reversed half-divergence term.
- `PaperLib.ClassicalSymbol.adjointTerm_zero`, `PaperLib.ClassicalSymbol.adjointTerm_succ`: base and recursive step identities for `TauCeti.ClassicalSymbol.adjointTerm`.
- `PaperLib.ClassicalSymbol.eq_adjoint_of_toSymbol_eq`, `PaperLib.ClassicalSymbol.adjoint_add`, `PaperLib.ClassicalSymbol.adjoint_smul`, `PaperLib.ClassicalSymbol.adjoint_inclusion`: uniqueness, additivity, conjugate-linearity, and order-inclusion compatibility for `TauCeti.ClassicalSymbol.adjoint`.
- `PaperLib.ClassicalSymbol.subprincipal_adjoint`, `PaperLib.ClassicalSymbol.principal_adjoint_eq_self_of_isSmoothing_sub`, `PaperLib.ClassicalSymbol.subprincipal_adjoint_eq_self_of_isSmoothing_sub`: exact subprincipal conjugate-symmetry `σ^sub(a*) = (σ^sub(a))†` and formal self-adjointness corollaries modulo smoothing symbols.
- `PaperLib.ClassicalSymbol.exists_subprincipal_pointwiseAdjoint_ne_and_adjoint_ne_zero`: separation theorem on `CoordinateSpace 1` exhibiting a compactly spatially supported classical symbol of order `1` whose pointwise adjoint fails subprincipal conjugate-symmetry while its Kohn–Nirenberg formal adjoint satisfies `σ^sub(a*) = (σ^sub(a))† ≠ 0`.

**Sources**: Hörmander 1985, *The Analysis of Linear Partial Differential Operators III: Pseudo-Differential Operators*; [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; Rudin 1991, *Functional Analysis*


### Normal-Coordinate Symbol Calculus on `CoordinateSpace n`

`PaperLib.Analysis.Pseudodifferential.CoordinateSymbolCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Pseudodifferential/CoordinateSymbolCalculus.lean) · 29 public theorems · 5 definitions · 540 lines

Reusable building blocks and derivative identities for homogeneous and classical symbols in normal coordinates on `TauCeti.CoordinateSpace n`, supporting explicit Kohn–Nirenberg composition and parametrix computations.

**Public declarations** (extracted from source; the module docstring lists none)

`constEndo`, `coefficient_constEndo`, `constEndo_spatialDeriv`, `constEndo_frequencyDeriv`, `id_spatialDeriv`, `id_frequencyDeriv`, `xCoord`, `coefficient_xCoord`, `coefficient_xCoord_zero`, `xCoord_spatialDeriv`, `xCoord_frequencyDeriv`, `xiCoord`, `coefficient_xiCoord`, `xiCoord_spatialDeriv`, `xiCoord_frequencyDeriv`, `normRpow_spatialDeriv`, `normRpow_frequencyDeriv`, `sum_spatialDeriv`, `sum_frequencyDeriv`, `coefficient_frequencyDeriv_congr_zero`, `coefficient_frequencyDeriv2_congr_zero`, `xCoordPair_spatialDeriv_zero`, `xCoordPair_spatialDeriv2_zero`, `mkThreeTermSymbol`, `mkThreeTermSymbol_term_zero`, `mkThreeTermSymbol_term_one`, `mkThreeTermSymbol_term_two`, `mkThreeTermSymbol_term_zero_eq`, `mkThreeTermSymbol_term_one_eq`, `mkThreeTermSymbol_term_two_eq`, `coefficient_sharpTerm_zero`, `coefficient_sharpTerm_one`, `coefficient_sharpTerm_two_zero`

**Literature-linked results**

- *theorem, close match* — Proves derivative identities, homogeneous coefficient expansions, and Kohn-Nirenberg composition compatibility formulas for normal-coordinate symbol building blocks. (29 declarations; Kohn & Nirenberg 1965; Duistermaat & Hörmander 1972; Wodzicki 1984)

**Sources**: [Hörmander 2007](https://doi.org/10.1007/978-3-540-49938-1), *The Analysis of Linear Partial Differential Operators III*; [Shubin 2001](https://doi.org/10.1007/978-3-642-56579-3), *Pseudodifferential Operators and Spectral Theory*; [Kohn & Nirenberg 1965](https://doi.org/10.1002/cpa.3160180121), *An algebra of pseudo-differential operators*; [Duistermaat & Hörmander 1972](https://doi.org/10.1007/bf02392165), *Fourier integral operators. II*; [Wodzicki 1984](https://doi.org/10.1007/bf01403095), *Local invariants of spectral asymmetry*


### Energy Estimates, Uniqueness, and Double-Mollified ODE Bounds for Diagonal Hyperbolic Systems

`PaperLib.Analysis.Pseudodifferential.DiagonalHyperbolicEnergy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Pseudodifferential/DiagonalHyperbolicEnergy.lean) · 13 public theorems · 4 definitions · 1,401 lines

This module establishes the energy-method infrastructure for first-order diagonal pseudodifferential hyperbolic systems on `[0, T] × ℝⁿ` of the form `(-i) ∂_t U_j = Op(a_j(t)) U_j + ∑_k Op(b_{jk}(t)) U_k + G_j(t)` with real-valued first-order diagonal symbols `a_j ∈ C([0, T], S¹_{\mathrm{unif}})` and zero-order coupling symbols `b_{jk} ∈ C([0, T], S⁰_{\mathrm{unif}})`:

1. **System and solution predicates**: `PaperLib.PseudodifferentialHyperbolic.IsDiagonalHyperbolicSys`, `PaperLib.PseudodifferentialHyperbolic.IsDiagonalHyperbolicSol`, and linearity under subtraction `PaperLib.PseudodifferentialHyperbolic.isDiagonalHyperbolicSol_sub`.
2. **Differential Gronwall inequality**: `PaperLib.PseudodifferentialHyperbolic.gronwall_Icc_of_hasDerivWithinAt` and its nonnegative-forcing corollary `PaperLib.PseudodifferentialHyperbolic.gronwall_Icc_of_hasDerivWithinAt_nonneg`.
3. **Uniqueness of `H⁰` solutions**: `PaperLib.PseudodifferentialHyperbolic.diagonalHyperbolic_unique`.
4. **Double-mollified Friedrichs regularization and uniform `H⁰` / `H²` ODE bounds**: `PaperLib.PseudodifferentialHyperbolic.doubleMollDiagCLM`, `PaperLib.PseudodifferentialHyperbolic.regLowerCLM`, `PaperLib.PseudodifferentialHyperbolic.exists_uniform_H0_energy_const`, `PaperLib.PseudodifferentialHyperbolic.exists_doubleMoll_H0_ode_sol`, and `PaperLib.PseudodifferentialHyperbolic.exists_doubleMoll_H2_ode_sol_and_uniform_bound`.

**Public declarations** (extracted from source; the module docstring lists none)

`IsDiagonalHyperbolicSys`, `isDiagonalHyperbolicSys_iff`, `IsDiagonalHyperbolicSol`, `isDiagonalHyperbolicSol_iff`, `isDiagonalHyperbolicSol_sub`, `gronwall_Icc_of_hasDerivWithinAt`, `gronwall_Icc_of_hasDerivWithinAt_nonneg`, `diagonalHyperbolic_unique`, `doubleMollDiagCLM`, `doubleMollDiagCLM_apply`, `continuousOn_doubleMollDiagCLM`, `regLowerCLM`, `regLowerCLM_apply`, `continuousOn_regLowerCLM`, `exists_uniform_H0_energy_const`, `exists_doubleMoll_H0_ode_sol`, `exists_doubleMoll_H2_ode_sol_and_uniform_bound`

**Literature-linked results**

- *theorem, close match* — Proves differential Gronwall bounds, H^0 solution uniqueness, existence of double-mollified H^0 and H^2 ODE approximations, and uniform energy constants. (13 declarations; Friedrichs 1944; Lax & Nirenberg 1966; Hörmander 1966)

**Sources**: [Treves 1980](https://doi.org/10.1007/978-1-4684-8780-0), *Introduction to Pseudodifferential and Fourier Integral Operators*; [Taylor 1981](https://doi.org/10.1515/9781400886104), *Pseudodifferential Operators*; [Friedrichs 1944](https://doi.org/10.1090/s0002-9947-1944-0009701-0), *The identity of weak and strong extensions of differential operators*; [Lax & Nirenberg 1966](https://doi.org/10.1002/cpa.3160190409), *On stability for difference schemes; a sharp form of Gårding's inequality*; [Hörmander 1966](https://doi.org/10.2307/1970473), *Pseudo-differential Operators and Non-elliptic Boundary Problems*


### Existence and Well-Posedness for Diagonal-Real Pseudodifferential Hyperbolic Systems

`PaperLib.Analysis.Pseudodifferential.DiagonalHyperbolicSystem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Pseudodifferential/DiagonalHyperbolicSystem.lean) · 3 public theorems · 1 definitions · 1,402 lines

This module completes the `H⁰` existence and well-posedness theory for diagonal-real first-order pseudodifferential hyperbolic systems on `[0, T] × ℝⁿ` of the form `(-i) ∂_t U_j = Op(a_j(t)) U_j + ∑_k Op(b_{jk}(t)) U_k + G_j(t)`, `U(0) = U₀`, building on the energy estimates, uniqueness theorem, and double-mollified `H²` ODE bounds in `PaperLib.Analysis.Pseudodifferential.DiagonalHyperbolicEnergy`:

1. `PaperLib.PseudodifferentialHyperbolic.exists_diagonalHyperbolicSol_of_H2_data`: for regular data `U₀ ∈ H²(ℝⁿ, ℂ)^m`, `G ∈ C([0, T], H²(ℝⁿ, ℂ)^m)`, constructs an `H⁰`-solution with an `L²`-energy constant `C₀ > 0` independent of `U₀` and `G`, as a uniform `H⁰` limit of double-mollified `H²` ODE solutions.
2. `PaperLib.PseudodifferentialHyperbolic.diagonalHyperbolic_exists`: extends existence to arbitrary `H⁰` initial data and continuous `H⁰` forcing via Friedrichs mollifier density approximation, uniqueness, and the uniform `H⁰` energy bound.
3. `PaperLib.PseudodifferentialHyperbolic.diagonalHyperbolic_wellPosed`: combines existence and uniqueness into full `H⁰` well-posedness on `[0, T]`.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_diagonalHyperbolicSol_of_H2_data`, `diagonalHyperbolic_exists`, `diagonalHyperbolic_wellPosed`

**Literature-linked results**

- *theorem, close match* — Proves H^0 existence from H^2 regularized ODE limits, density extension to arbitrary H^0 initial data and forcing via Friedrichs mollifiers, and full H^0 well-posedness. (3 declarations; Friedrichs 1944; Lax & Nirenberg 1966; Calderón & Vaillancourt 1972)

**Sources**: [Hörmander 2007](https://doi.org/10.1007/978-3-540-49938-1), *The Analysis of Linear Partial Differential Operators III*; [Taylor 1981](https://doi.org/10.1515/9781400886104), *Pseudodifferential Operators*; [Friedrichs 1944](https://doi.org/10.1090/s0002-9947-1944-0009701-0), *The identity of weak and strong extensions of differential operators*; [Lax & Nirenberg 1966](https://doi.org/10.1002/cpa.3160190409), *On stability for difference schemes; a sharp form of Gårding's inequality*; [Calderón & Vaillancourt 1972](https://doi.org/10.1073/pnas.69.5.1185), *A Class of Bounded Pseudo-Differential Operators*


### Friedrichs Mollifier Symbol and Uniform Commutator Estimates

`PaperLib.Analysis.Pseudodifferential.FriedrichsCommutator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Pseudodifferential/FriedrichsCommutator.lean) · 16 public theorems · 3 definitions · 809 lines

This module realizes the Friedrichs mollifier `J_ε` (`ε ∈ ℝ`) with Fourier symbol `(ε² ‖ζ‖² + 1)⁻¹` as a spatially constant uniform order-`0` Kohn–Nirenberg symbol `mollifierSymbol n ε`, establishes uniform `S⁰` seminorm bounds over `ε ∈ [0, 1]`, proves commutation of the isometric Bessel shift `besselShiftCLM` with `mollifierCLM`, `mollifierLift1CLM`, and `mollifierLiftCLM`, and develops the Friedrichs commutator `[J_ε, Op(a)]` for first-order scalar uniform symbols `a ∈ S¹_{\mathrm{unif}}(ℝⁿ; 𝓛(ℂ, ℂ))`.

**Main declarations**

- `PaperLib.PseudodifferentialHyperbolic.mollifierSymbol`, `PaperLib.PseudodifferentialHyperbolic.coefficient_mollifierSymbol`, `PaperLib.PseudodifferentialHyperbolic.isSpatialConst_mollifierSymbol`, `PaperLib.PseudodifferentialHyperbolic.isUniform_mollifierSymbol`, `PaperLib.PseudodifferentialHyperbolic.toDistr_sobolevMap_mollifierSymbol`, `PaperLib.PseudodifferentialHyperbolic.sobolevMap_mollifierSymbol`, `PaperLib.PseudodifferentialHyperbolic.exists_uniformSeminorm_mollifierSymbol_le`
- `PaperLib.PseudodifferentialHyperbolic.besselShiftCLM_mollifierCLM`, `PaperLib.PseudodifferentialHyperbolic.besselShiftCLM_mollifierLift1CLM`, `PaperLib.PseudodifferentialHyperbolic.besselShiftCLM_mollifierLiftCLM`, `PaperLib.PseudodifferentialHyperbolic.inclusion_mollifierLift1CLM_comm`
- `PaperLib.PseudodifferentialHyperbolic.mollifierCommSymbol`, `PaperLib.PseudodifferentialHyperbolic.mollifierCommSymbol_def`, `PaperLib.PseudodifferentialHyperbolic.isUniform_mollifierCommSymbol`, `PaperLib.PseudodifferentialHyperbolic.mollifierCommCLM`, `PaperLib.PseudodifferentialHyperbolic.mollifierCommCLM_def`, `PaperLib.PseudodifferentialHyperbolic.toDistr_mollifierCommCLM`, `PaperLib.PseudodifferentialHyperbolic.exists_norm_mollifierCommCLM_le`, `PaperLib.PseudodifferentialHyperbolic.uniform_tendsto_mollifierCommCLM_zero_on_Icc`

**Literature-linked results**

- *theorem, close match* — Proves uniform S^0 seminorm bounds over epsilon in [0, 1], Bessel shift commutation, uniform S^0 boundedness of [J_epsilon, Op(a)], and operator-norm convergence to zero as epsilon -> 0+. (16 declarations; Friedrichs 1944; Kohn & Nirenberg 1965; Beals 1975)

**Sources**: [Taylor 1981](https://doi.org/10.1515/9781400886104), *Pseudodifferential Operators*; [Taylor 2010](https://doi.org/10.1007/978-1-4419-7055-8), *Partial Differential Equations I*; [Friedrichs 1944](https://doi.org/10.1090/s0002-9947-1944-0009701-0), *The identity of weak and strong extensions of differential operators*; [Kohn & Nirenberg 1965](https://doi.org/10.1002/cpa.3160180121), *An algebra of pseudo-differential operators*; [Beals 1975](https://doi.org/10.1215/s0012-7094-75-04201-5), *A general calculus of pseudodifferential operators*


### High-Frequency Scalar Pseudodifferential Gårding Inequality and Sharpness

`PaperLib.Analysis.Pseudodifferential.Garding.Scalar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Pseudodifferential/Garding/Scalar.lean) · 2 public theorems · 1 definitions · 495 lines

This module proves the high-frequency order-zero scalar pseudodifferential Gårding inequality on `ℝⁿ` via smooth positive-real postcomposition (`Real.sqrt`) and reduction to the Hilbert-bundle Gram-sum Gårding inequality, and establishes sharpness of the asymptotic spatial positivity threshold `p_∞ ≥ c₀ - ε` in positive dimension. Both results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main declarations**

- `PaperLib.Analysis.Pseudodifferential.garding_scalar`: high-frequency order-zero scalar Gårding inequality on `ℝⁿ`.
- `PaperLib.Analysis.Pseudodifferential.not_exists_garding_scalar_of_lt`: sharpness of asymptotic spatial positivity in positive dimension when `p_∞ < c₀ - ε`.

**Literature-linked results**

- *theorem, close match* — High-frequency order-zero scalar pseudodifferential Garding inequality and asymptotic spatial positivity sharpness in positive dimension. (2 declarations; Hörmander 1966; Lax & Nirenberg 1966)

**Sources**: [Hörmander 1966](https://doi.org/10.2307/1970473), *Pseudo-differential Operators and Non-elliptic Boundary Problems*; [Lax & Nirenberg 1966](https://doi.org/10.1002/cpa.3160190409), *On stability for difference schemes; a sharp form of Gårding's inequality*; [Taylor 1981](https://doi.org/10.1515/9781400886104), *Pseudodifferential Operators*; [Alinhac & Gérard 2007](https://doi.org/10.1090/gsm/082), *Pseudo-differential Operators and the Nash–Moser Theorem*


### Littlewood–Paley Paraproduct and Tame Product Estimate

`PaperLib.Analysis.Pseudodifferential.KatoMajdaParaproduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Pseudodifferential/KatoMajdaParaproduct.lean) · 46 public theorems · 6 definitions · 1,482 lines

This module builds the Littlewood–Paley and Bony paraproduct infrastructure on scalar Schwartz functions `𝓢(E, ℂ)` parameterized by an arbitrary radial bump `φ : ContDiffBump (0 : E)` and proves the tame product estimate on `𝓢(E, ℂ)` (`r > 0`) and `H^r(E, ℂ)` (`dim E < 2 r`) under standard Lean axioms:

1. **Littlewood–Paley operators & frequency support**: `lpBlock`, `lpLow`, `mollBessel`, `enlargedBesselSymbol`, annular and ball frequency-support lemmas, `enlargedLittlewoodPaley_eq_one`, and Plancherel shell lemmas (`exists_sum_sq_lpBlock_le`, `exists_norm_sum_bessel_sq_le_of_annular_support`, `exists_norm_sum_bessel_sq_le_of_ball_support`).
2. **Uniform `L^∞`, gradient, and reverse Bernstein bounds**: uniform `L^∞` bounds for `lpBlock`, `lpLow`, and `mollBessel`, gradient stability of `lpLow`, and reverse Bernstein `‖lpBlock φ j f‖_∞ ≤ C 2^{-j} ‖∇ f‖_∞` (`j ≥ 1`).
3. **Finite-`N` Bony paraproduct & Tame Product Estimate**: `bonyPara`, `bonyRem`, `pairing_lpLow_eq_bony`, convergence in `H^r`, `exists_norm_pairing_bessel_le_tame`, and `exists_norm_besselMul_le_tame` (`‖u · v‖_{H^r} ≤ C (‖u‖_{C₀} ‖v‖_{H^r} + ‖v‖_{C₀} ‖u‖_{H^r})`).

**Public declarations** (extracted from source; the module docstring lists none)

`norm_toLp_pairing_mul_le_left`, `norm_toLp_schwartz_sq_eq_integral`, `norm_toLp_schwartz_sq_eq_integral_fourier`, `norm_toBesselPotentialSpaceCLM_sq`, `mollBessel`, `hasTemperateGrowth_mollBesselSymbol`, `fourier_mollBessel_apply`, `toLp_mollBessel_eq_kmMollCLM`, `toLp_mollBessel_eq_kmMollLiftCLM`, `norm_toLp_mollBessel_le`, `lpBlock`, `lpBlock_apply`, `fourier_lpBlock_apply`, `lpLow`, `lpLow_apply`, `lpLow_zero`, `lpLow_succ_eq`, `fourier_lpLow_succ_apply`, `support_fourier_lpBlock_subset_ball`, `support_fourier_lpBlock_subset_annulus`, `support_fourier_lpLow_subset_ball`, `support_fourier_pairing_lpLow_lpBlock_subset`, `support_fourier_pairing_lpBlock_subset`, `enlargedLittlewoodPaley_eq_one`, `enlargedBesselSymbol`, `enlargedBesselSymbol_apply`, `mollBessel_eq_enlarged`, `mollBessel_lpBlock_eq_enlarged`, `mollBessel_pairing_lpLow_eq_enlarged`, `exists_sum_sq_lpBlock_le`, `exists_norm_sum_bessel_sq_le_of_annular_support`, `norm_sum_toLp_sq_le_of_annular_support`, `exists_norm_lpLow_bessel_sq_le`, `exists_norm_sum_bessel_sq_le_of_ball_support`, `norm_fourierMultiplierCLM_apply_le`, `exists_norm_lpLow_le`, `exists_norm_lpBlock_le`, `exists_norm_mollBessel_lpBlock_le`, `lpLow_lineDerivOp`, `exists_norm_fderiv_lpLow_le` …

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas establishing Bony paraproduct decompositions and tame Sobolev product estimates. (46 declarations; Bony 1981; Kato & Ponce 1988)

**Sources**: [Bony 1981](https://doi.org/10.24033/asens.1404), *Calcul symbolique et propagation des singularités pour les équations aux dérivées partielles non linéaires*; [Kato & Ponce 1988](https://doi.org/10.1002/cpa.3160410704), *Commutator estimates and the euler and navier‐stokes equations*; [Bahouri, Chemin & Danchin 2011](https://doi.org/10.1007/978-3-642-16830-7), *Fourier Analysis and Nonlinear Partial Differential Equations*; [Taylor 2007](https://doi.org/10.1090/surv/081), *Tools for PDE*


### Enlarged Dyadic Symbol Pieces, Kernel Decay, and Spatial Mollification

`PaperLib.Analysis.Pseudodifferential.KatoPonceKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Pseudodifferential/KatoPonceKernel.lean) · 21 public theorems · 7 definitions · 1,410 lines

This module develops enlarged dyadic frequency truncations for uniform Kohn–Nirenberg pseudodifferential symbols `p ∈ S^s_{\mathrm{unif}}(ℝⁿ; 𝓛(V, W))`, establishes exact frequency-band agreement with Sobolev extensions, proves uniform off-diagonal kernel decay of arbitrary polynomial order together with a spatial translation fundamental-theorem-of-calculus identity, and decomposes the resulting dyadic integral kernels at spatial scale `2^r` via convolution with a Schwartz mollifier of unit integral.

**Main definitions**

- `PaperLib.Analysis.Pseudodifferential.enlargedDyadicPiece`: enlarged dyadic frequency piece `p_{φ, L, j} ∈ S^{-(n + 1)}(ℝⁿ; 𝓛(V, W))` formed from a smooth bump `φ` and radius `L`.
- `PaperLib.Analysis.Pseudodifferential.lpSchwartzBump`: inhomogeneous Littlewood–Paley cutoff packaged as a complex Schwartz function.
- `PaperLib.Analysis.Pseudodifferential.enlargedDyadicCut`: enlarged Schwartz frequency cutoff `∑_{m ∈ [j + 1 - L, j + L)} ψ_{ψ, m}`.
- `PaperLib.Analysis.Pseudodifferential.enlargedDyadicKernel`: integral kernel of `enlargedDyadicPiece φ L p j`.
- `PaperLib.Analysis.Pseudodifferential.schwartzFirstMoment`: first moment `∫ ‖z‖ · ‖η z‖ dz` of a complex Schwartz function `η`.
- `PaperLib.Analysis.Pseudodifferential.mollifiedDyadicKernelLo` and `PaperLib.Analysis.Pseudodifferential.mollifiedDyadicKernelHi`: low- and high-spatial-frequency pieces of `enlargedDyadicKernel` at scale `2^r`.

**Main results**

- `PaperLib.Analysis.Pseudodifferential.enlargedDyadicPiece_isUniform` and `PaperLib.Analysis.Pseudodifferential.exists_integral_norm_mixedDeriv_enlargedDyadicPiece_le`: uniformity and `L¹_ξ` derivative estimates for enlarged dyadic symbol pieces.
- `PaperLib.Analysis.Pseudodifferential.enlargedDyadicCut_eq_one`, `PaperLib.Analysis.Pseudodifferential.quantizeLp_enlargedDyadicPiece_eq_toLp`, and `PaperLib.Analysis.Pseudodifferential.enlargedLittlewoodPaley_eq_one_of_enlargedDyadicCut_ne_zero` establish cutoff plateau, overlap, and exact agreement between Sobolev extensions of `Op(p)` and `Op(p_{φ, L, j})` on band-limited `L²` functions.
- `PaperLib.Analysis.Pseudodifferential.exists_one_add_mul_norm_enlargedDyadicKernel_le`, `PaperLib.Analysis.Pseudodifferential.exists_enlargedDyadicKernel_bounds`, and `PaperLib.Analysis.Pseudodifferential.enlargedDyadicKernel_sub_translate`: uniform off-diagonal kernel decay of every polynomial order, first-moment decay, and spatial difference representation.
- `PaperLib.Analysis.Pseudodifferential.integral_fourierInv_schwartz_eq_one`, `PaperLib.Analysis.Pseudodifferential.continuous_mollifiedDyadicKernelLo`, `PaperLib.Analysis.Pseudodifferential.continuous_mollifiedDyadicKernelHi`, and `PaperLib.Analysis.Pseudodifferential.exists_mollifiedDyadicKernelLoHi_bounds`: continuity and uniform decay / first-moment estimates for spatially mollified dyadic kernels, gaining `2^{-r}` on the high-spatial-frequency remainder.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas establishing enlarged dyadic pseudodifferential symbol kernel decay, frequency-band agreement, and spatial mollification. (21 declarations; Kato & Ponce 1988; Kohn & Nirenberg 1965)

**Sources**: [Kato & Ponce 1988](https://doi.org/10.1002/cpa.3160410704), *Commutator estimates and the euler and navier‐stokes equations*; [Kohn & Nirenberg 1965](https://doi.org/10.1002/cpa.3160180121), *An algebra of pseudo-differential operators*; [Bahouri, Chemin & Danchin 2011](https://doi.org/10.1007/978-3-642-16830-7), *Fourier Analysis and Nonlinear Partial Differential Equations*; [Stein 1993](https://doi.org/10.1515/9781400883929), *Harmonic Analysis (PMS-43)*


### Normal-Coordinate Classical Parametrix and Residue Symbol

`PaperLib.Analysis.Pseudodifferential.NormalParametrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Pseudodifferential/NormalParametrix.lean) · 4 public theorems · 4 definitions · 1,489 lines

Connects the normal-coordinate jets `WodzickiResidue.SecondOrderSymbolJet` and `WodzickiResidue.LaplaceSymbolJet` directly to `TauCeti.ClassicalSymbol` and its Kohn–Nirenberg composition expansion `TauCeti.ClassicalSymbol.sharpTerms`.

**Public declarations** (extracted from source; the module docstring lists none)

`SecondOrderSymbolJet.toClassicalSymbol`, `LaplaceSymbolJet.toClassicalSymbol`, `invPowerClassicalSymbol`, `invClassicalSymbol`, `invClassicalSymbol_term_coe`, `invClassicalSymbol_param`, `invPowerClassicalSymbol_step`, `compResidueSymbol_eq_homogeneousSharpTerms`

**Literature-linked results**

- *theorem, close match* — Proves Kohn-Nirenberg asymptotic composition identities equating L^m # L^(-m) with the identity through residue order. (4 declarations; Seeley 1967; Wodzicki 1984; Kohn & Nirenberg 1965)

**Sources**: [Scott 2010](https://doi.org/10.1093/acprof:oso/9780198568360.001.0001), *Traces and Determinants of Pseudodifferential Operators*; [Rosenberg 1997](https://doi.org/10.1017/cbo9780511623783), *The Laplacian on a Riemannian Manifold*; [Seeley 1967](https://doi.org/10.1090/pspum/010/0237943), *Complex powers of an elliptic operator*; [Wodzicki 1984](https://doi.org/10.1007/bf01403095), *Local invariants of spectral asymmetry*; [Kohn & Nirenberg 1965](https://doi.org/10.1002/cpa.3160180121), *An algebra of pseudo-differential operators*


### Symplectic Alignment, Implicit Derivative Bounds, and Coordinate Splitting

`PaperLib.Analysis.Pseudodifferential.PhaseSpaceFactor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Pseudodifferential/PhaseSpaceFactor.lean) · 26 public theorems · 5 definitions · 1,051 lines

Flags: 1 formalization caveat

This module provides general geometric and analytic tools in phase space `CoordinateSpace (n + n)` under standard Lean axioms, organized into three sections:

- `SymplecticAlignment`: bounded symplectic affine alignment (`coordZeroVec`, `phaseSndZeroVec`, `exists_householder_map_e0`, `rankTwoShear`, `exists_symplectic_alignment`) sending the `0`-th frequency basis vector `(0, e₀)` to a positive multiple `λ • v` (`1 ≤ λ ≤ 2`) of any unit phase-space direction `v` via a linear symplectic map `L` with `‖L‖ ≤ 3` and `‖L⁻¹‖ ≤ 3`, together with an invertible unitary metaplectic intertwiner `(U, U_inv)` on Schwartz space.
- `InverseAndImplicit`: uniform `C^K` derivative bounds for reciprocals (`invDerivBound`, `norm_iteratedFDeriv_inv_on_le`) and smooth implicit solutions `h (θ y, y) = 0` (`exists_implicit_deriv_bound`), together with the 1D Hadamard quadratic factorization identity at a critical point (`hadamard_quad_eq`).
- `CoordinateSplitting`: continuous linear equivalence (`splitSndZero`) isolating the `0`-th frequency coordinate `ζ₀` from `(x₀, (x', ζ'))` with explicit operator-norm bounds (`norm_splitSndZero_le`, `norm_splitSndZero_symm_le`).

**Public declarations** (extracted from source; the module docstring lists none)

`coordZeroVec`, `norm_coordZeroVec`, `inner_coordZeroVec_left`, `inner_coordZeroVec_right`, `coordZeroVec_apply_zero`, `phaseSndZeroVec`, `phaseFst_phaseSndZeroVec`, `phaseSnd_phaseSndZeroVec`, `norm_phaseSndZeroVec`, `exists_householder_map_e0`, `rankTwoShear`, `rankTwoShear_apply`, `rankTwoShear_symm`, `rankTwoShear_coordZeroVec`, `norm_rankTwoShear_sq_le`, `norm_phaseChirp_rankTwoShear_le`, `norm_phaseChirp_rankTwoShear_symm_le`, `exists_symplectic_alignment`, `invDerivBound`, `invDerivBound_nonneg`, `norm_iteratedFDeriv_inv_on_le`, `norm_iteratedFDeriv_prodMk_le`, `norm_iteratedFDeriv_id_le`, `exists_implicit_deriv_bound`, `hadamard_quad_eq`, `splitSndZero`, `splitSndZero_apply`, `splitSndZero_symm_apply`, `splitSndZero_symm_one_zero`, `norm_splitSndZero_le`, `norm_splitSndZero_symm_le`

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas establishing symplectic alignment maps, derivative bounds, and 1D Hadamard quadratic factorization. (26 declarations; Fefferman & Phong 1978; Fefferman 1983)

**Sources**: [Fefferman & Phong 1978](https://doi.org/10.1073/pnas.75.10.4673), *On positivity of pseudo-differential operators*; [Fefferman 1983](https://doi.org/10.1090/s0273-0979-1983-15154-6), *The uncertainty principle*; [Lerner 2010](https://doi.org/10.1007/978-3-7643-8510-1), *Metrics on the Phase Space and Non-Selfadjoint Pseudo-Differential Operators*; [Zworski 2012](https://doi.org/10.1090/gsm/138), *Semiclassical Analysis*


### Case 2 Local Model Bounds for the Fefferman–Phong Induction

`PaperLib.Analysis.Pseudodifferential.PseudodifferentialHyperbolic.CaseTwoBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Pseudodifferential/PseudodifferentialHyperbolic/CaseTwoBounds.lean) · 1 public theorems · 0 definitions · 294 lines

This module constructs the Case 2 local model symbol `a_x` at any phase-space point `z₀` where `a z₀ < fpDelta0 * M_sc * ρ₀⁴` and `‖D² a z₀‖ ≥ fpDelta2 * M_sc * ρ₀²`, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`) by combining rescaled quadratic factorization (`TauCeti.Symbol.exists_case2_factorization`) with the general Weyl coordinate-slice and quadratic-factor bounds in `PaperLib.Analysis.Pseudodifferential.WeylSliceBounds`:

1. A dimension-reduced slice term `R_slice (phaseFst z 0) (phaseTail z)`, bounded by the dimension-`m` induction hypothesis integrated along `x₀` via `PaperLib.Analysis.Pseudodifferential.slicedQuadHalf_lowerBound_of_order`;
2. A localized elliptic quadratic factor `(ζ₀ - Re Θ)² E`, controlled by `PaperLib.Analysis.Pseudodifferential.quadFactor_deriv_bounds` and `PaperLib.Analysis.Pseudodifferential.quadFactor_lowerBound`.

**Main results**

- `PaperLib.Analysis.Pseudodifferential.exists_local_case2_model`: Case 2 local symbol model and `L²` Weyl lower bound for the dimension-`m + 1` Fefferman–Phong induction step.

**Literature-linked results**

- *theorem, close match* — Local quadratic-factorization model and lower bound for Case 2 of the Fefferman-Phong dimension induction. (1 declaration; Fefferman & Phong 1978; Fefferman & Phong 1981)

**Sources**: [Fefferman & Phong 1978](https://doi.org/10.1073/pnas.75.10.4673), *On positivity of pseudo-differential operators*; [Fefferman & Phong 1981](https://doi.org/10.1002/cpa.3160340302), *The uncertainty principle and sharp Gårding inequalities*; [Lerner 2010](https://doi.org/10.1007/978-3-7643-8510-1), *Metrics on the Phase Space and Non-Selfadjoint Pseudo-Differential Operators*; [Zworski 2012](https://doi.org/10.1090/gsm/138), *Semiclassical Analysis*


### Hyperbolic Pseudodifferential Evolution, `H^s` Energy Bounds, and Cauchy Uniqueness

`PaperLib.Analysis.Pseudodifferential.PseudodifferentialHyperbolic.EnergyEstimate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Pseudodifferential/PseudodifferentialHyperbolic/EnergyEstimate.lean) · 6 public theorems · 0 definitions · 1,074 lines

This module combines the skew-adjoint commutator calculus and cutoff Lagrange–Kreiss quantized energy functional with an integrating-factor Grönwall inequality and Bessel-potential commutators to establish a priori `L²` and `H^s` (`s ∈ ℝ`) energy bounds without loss of derivatives and Cauchy uniqueness for first-order hyperbolic pseudodifferential evolution equations on Schwartz curves, proved under standard Lean axioms.

**Main results**

- `PaperLib.Symbol.norm_toLp_sq_le_exp_mul_add_integral_of_skewAdjoint`: `L²` Grönwall stability estimate for a first-order pseudodifferential evolution `u'(t) = Op(L)(u(t)) + f(t)` with skew-adjoint principal part.
- `PaperLib.Symbol.eq_zero_of_skewAdjoint_cauchy`: `L²` Cauchy uniqueness for a homogeneous first-order pseudodifferential evolution with skew-adjoint principal part.
- `PaperLib.HomogeneousSymbol.exists_strictly_hyperbolic_L2_energy_bound`: `L²` a priori energy estimate for classical order-one systems with compact spatial support and spatially localized strictly hyperbolic principal symbol.
- `PaperLib.HomogeneousSymbol.exists_strictly_hyperbolic_Hs_energy_bound`: `H^s` (`s ∈ ℝ`) a priori energy estimate without loss of derivatives for strictly hyperbolic classical order-one systems.
- `PaperLib.HomogeneousSymbol.eq_zero_of_strictly_hyperbolic_Hs_cauchy`: `H^s` Cauchy uniqueness for homogeneous first-order strictly hyperbolic classical systems.
- `PaperLib.HomogeneousSymbol.exists_selfAdjoint_unbounded_L2_commutator`: sharpness counterexample showing that an order-one compactly supported classical symbol with self-adjoint principal symbol fails the `L²` commutator bound.

**Sources**: [Taylor 2010](https://doi.org/10.1007/978-1-4419-7055-8), *Partial Differential Equations I*; [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*


### Hörmander's Sum-of-Squares Lie Bracket Hypoellipticity Theorem

`PaperLib.Analysis.Pseudodifferential.PseudodifferentialHyperbolic.HormanderHypoellipticity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Pseudodifferential/PseudodifferentialHyperbolic/HormanderHypoellipticity.lean) · 55 public theorems · 7 definitions · 925 lines

This module develops smooth real vector fields and Hörmander sum-of-squares differential operators `P = X₀ + ∑ j, X_j² + c` on `𝓓'(Ω, ℂ)` over open `Ω ⊆ ℝⁿ`, defines Hörmander's iterated Lie-bracket spanning condition via `VectorField.lieBracket`, and proves Hörmander's sum-of-squares hypoellipticity theorem under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`), together with microlocality, pseudolocality, elliptic base cases (Euclidean Laplacian and 1D transport), non-elliptic bracket-spanning examples (heat, Kolmogorov, and Heisenberg operators), hypothesis-sharpness counterexamples (`∂_{e₀}` and `∂_{e₀}²` on `ℝ²`), and standard corollaries.

**Main definitions**

- `PaperLib.Distribution.vecFieldDistCLM`: distributional action `X u = ∑ i, X_i • ∂_{e_i} u` of a smooth real vector field `X` on `𝓓'(Ω, ℂ)`.
- `PaperLib.Distribution.sumOfSquaresDistCLM`: second-order Hörmander sum-of-squares operator `P = X₀ + ∑ j, X_j² + c` on `𝓓'(Ω, ℂ)`.
- `PaperLib.Distribution.hormanderLieBracketSet`, `PaperLib.Distribution.hormanderLieBracketSpanAt`, `PaperLib.Distribution.SatisfiesHormanderBracketOn`: Hörmander's iterated Lie-bracket spanning condition on real normed vector spaces.
- `PaperLib.Distribution.heisenbergVecField`: left-invariant generating vector fields of the three-dimensional Heisenberg group on `ℝ³`.

**Main results**

- `PaperLib.Distribution.waveFrontSet_vecFieldDistCLM_subset`, `PaperLib.Distribution.singularSupport_vecFieldDistCLM_subset`, `PaperLib.Distribution.waveFrontSet_sumOfSquaresDistCLM_subset`, `PaperLib.Distribution.singularSupport_sumOfSquaresDistCLM_subset`: microlocality and pseudolocality for smooth vector fields and sum-of-squares operators.
- `PaperLib.Distribution.not_satisfiesHormanderBracketOn_zero`: identically zero fields fail Hörmander's bracket condition on nonempty subsets of nontrivial spaces.
- `PaperLib.Distribution.singularSupport_sumOfSquares_laplacian_eq`, `PaperLib.Distribution.singularSupport_sumOfSquares_transport_one_eq`: elliptic base cases for the Euclidean Laplacian on `ℝⁿ` and one-dimensional transport on `ℝ¹`.
- `PaperLib.Distribution.satisfiesHormanderBracketOn_heat`, `PaperLib.Distribution.satisfiesHormanderBracketOn_kolmogorov`, `PaperLib.Distribution.satisfiesHormanderBracketOn_heisenberg`: non-elliptic bracket-spanning examples for the heat, Kolmogorov, and Heisenberg operators.
- `PaperLib.Distribution.exists_transport_not_hypoelliptic`, `PaperLib.Distribution.exists_degenerate_secondOrder_not_hypoelliptic`: hypothesis-sharpness counterexamples for `∂_{e₀}` and `∂_{e₀}²` on `ℝ²`.
- `PaperLib.Distribution.hormander_sumOfSquares_hypoelliptic`: Hörmander's sum-of-squares Lie bracket hypoellipticity theorem `singsupp(u) ⊆ singsupp(P u)`.
- `PaperLib.Distribution.singularSupport_sumOfSquaresDistCLM_eq`, `PaperLib.Distribution.isSmoothNear_of_sumOfSquaresDistCLM`, `PaperLib.Distribution.isSmoothNear_of_sumOfSquaresDistCLM_eq_zero`, `PaperLib.Distribution.singularSupport_eq_empty_of_sumOfSquaresDistCLM_eq_zero`, `PaperLib.Distribution.isSmoothNear_of_hasSmoothRepOn_sumOfSquaresDistCLM`, `PaperLib.Distribution.singularSupport_heat_eq`, `PaperLib.Distribution.singularSupport_kolmogorov_eq`, `PaperLib.Distribution.singularSupport_heisenberg_eq`: singular-support preservation, local smoothness transfer, and concrete hypoellipticity corollaries.

**Literature-linked results**

- *theorem, close match* — Proves microlocality and pseudolocality, base-case hypoellipticity, non-elliptic heat, Kolmogorov, and Heisenberg examples, transport counterexamples, and Hormander sum-of-squares hypoellipticity theorem. (55 declarations; Hörmander 1967; Rothschild & Stein 1976; Folland & Stein 1974)

**Sources**: [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Hörmander 2007](https://doi.org/10.1007/978-3-540-49938-1), *The Analysis of Linear Partial Differential Operators III*; [Hörmander 1967](https://doi.org/10.1007/bf02392081), *Hypoelliptic second order differential equations*; [Rothschild & Stein 1976](https://doi.org/10.1007/bf02392419), *Hypoelliptic differential operators and nilpotent groups*; [Folland & Stein 1974](https://doi.org/10.1002/cpa.3160270403), *Estimates for the tangential Cauchy-Riemann complex and analysis on the Heisenberg group*


### The Lax–Nirenberg and Hörmander Sharp Gårding Inequality

`PaperLib.Analysis.Pseudodifferential.PseudodifferentialHyperbolic.SharpGarding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Pseudodifferential/PseudodifferentialHyperbolic/SharpGarding.lean) · 15 public theorems · 1 definitions · 919 lines

This module establishes the Lax–Nirenberg / Hörmander sharp Gårding inequality for uniform first-order pseudodifferential systems `P ∈ S¹_{\mathrm{unif}}(ℝⁿ; 𝓛(V, V))` on finite-dimensional complex Hilbert spaces, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`) via Friedrichs symmetrization and the Calderón–Vaillancourt `S⁰_{0,0}` `L²` bound, together with elementary base cases, standard corollaries, and hypothesis-sharpness counterexamples.

**Main results**

- `PaperLib.Analysis.Pseudodifferential.sharpGarding_ofFrequency_of_highFreq_nonneg`, `PaperLib.Analysis.Pseudodifferential.sharpGarding_ofSpatial_nonneg`, `PaperLib.Analysis.Pseudodifferential.sharpGarding_ofSpatial_bound`, `PaperLib.Analysis.Pseudodifferential.sharpGarding_ofSpatial_norm_le`, `PaperLib.Analysis.Pseudodifferential.sharpGarding_of_order_zero`: base cases for high-frequency nonnegative frequency-only symbols, spatial `C^∞_b` symbols, and uniform order-`0` symbols.
- `PaperLib.Analysis.Pseudodifferential.laxNirenberg_matrix_sharpGarding`: Lax–Nirenberg / Hörmander sharp Gårding inequality for first-order systems on finite-dimensional complex Hilbert spaces.
- `PaperLib.Analysis.Pseudodifferential.hormander_scalar_sharpGarding`, `PaperLib.Analysis.Pseudodifferential.laxNirenberg_matrix_sharpGarding_fin`, `PaperLib.Analysis.Pseudodifferential.sharpGarding_shifted`, `PaperLib.Analysis.Pseudodifferential.sharpGarding_elliptic_coercive`, `PaperLib.Analysis.Pseudodifferential.sharpGarding_monotone`, `PaperLib.Analysis.Pseudodifferential.sharpGarding_global_nonneg`: scalar specialization, `M × M` matrix systems, shifted bounds, `H^{1/2}` elliptic coercivity, monotonicity modulo `L²`, and global nonnegativity.
- `PaperLib.Analysis.Pseudodifferential.not_sharpGarding_neg_besselPotential_one`, `PaperLib.Analysis.Pseudodifferential.not_sharpGarding_of_lowFreq_nonneg`, `PaperLib.Analysis.Pseudodifferential.exists_nonneg_symbol_neg_quadraticForm`: hypothesis-sharpness counterexamples showing that high-frequency positivity cannot be dropped or restricted to a bounded ball and that the `-C ‖u‖_{L²}²` error term cannot be replaced by `0`.

**Sources**: [Lax & Nirenberg 1966](https://doi.org/10.1002/cpa.3160190409), *On stability for difference schemes; a sharp form of Gårding's inequality*; [Hörmander 1966](https://doi.org/10.2307/1970473), *Pseudo-differential Operators and Non-elliptic Boundary Problems*; Hörmander 1985, *The Analysis of Linear Partial Differential Operators III: Pseudo-Differential Operators*; [Taylor 1981](https://doi.org/10.1515/9781400886104), *Pseudodifferential Operators*; [Taylor 2010](https://doi.org/10.1007/978-1-4419-7055-8), *Partial Differential Equations I*


### Sobolev Operator Algebra, `L²`-Adjoint Duality, and Smoothing Compactness

`PaperLib.Analysis.Pseudodifferential.SobolevCalculus.Algebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Pseudodifferential/SobolevCalculus/Algebra.lean) · 17 public theorems · 2 definitions · 471 lines

This module develops the operator-level Sobolev algebra of compactly spatially supported pseudodifferential symbols on the `L²` Bessel-potential scale `H^{s}(CoordinateSpace n, V)`: spatial Schwartz multiplication symbols, order-inclusion and source-inclusion compatibility of `Symbol.quantizeSobolev`, operator-level `#` composition functoriality, the `H^{0}` Calderón–Vaillancourt extension `Symbol.quantizeUniformOrderZero`, Hilbert-space `L²`-adjoint duality on `H^{0}`, compactness of smoothing quantizations, and the obstruction ruling out simultaneous global ellipticity and global compact spatial support in positive dimension.

**Main declarations**

- `TauCeti.Symbol.ofSpatialSchwartz`, `TauCeti.Symbol.ofSpatialSchwartz_def`, `TauCeti.Symbol.coefficient_ofSpatialSchwartz`, `TauCeti.Symbol.hasCompactSpatialSupport_ofSpatialSchwartz`
- `TauCeti.Symbol.quantizeSobolev_inclusion_algebra`, `TauCeti.Symbol.inclusion_comp_quantizeSobolev`, `TauCeti.Symbol.quantizeSobolev_ofSpatial_eq_smulLeftCLM`, `TauCeti.Symbol.quantizeSobolev_ofSpatialSchwartz_eq_smulLeftCLM`, `TauCeti.Symbol.quantizeSobolev_sharp_algebra`
- `TauCeti.Symbol.quantizeUniformOrderZero`, `TauCeti.Symbol.quantizeUniformOrderZero_def`, `TauCeti.Symbol.toDistr_quantizeUniformOrderZero_toBesselPotentialSpaceCLM_apply`, `TauCeti.Symbol.eq_quantizeUniformOrderZero_of_forall`, `TauCeti.Symbol.quantizeUniformOrderZero_eq_quantizeSobolev`
- `TauCeti.Symbol.inner_quantizeSobolev_zero_eq`, `TauCeti.Symbol.adjoint_quantizeSobolev_zero`, `TauCeti.Symbol.adjoint_quantizeSobolev_zero_of_hasCompactSpatialSupport`
- `TauCeti.Symbol.isCompactOperator_inclusion_comp_quantizeSobolev_of_isSmoothing`
- `TauCeti.Symbol.not_isElliptic_and_hasCompactSpatialSupport`

**Literature-linked results**

- *theorem, close match* — Proves Sobolev order and source inclusions, sharp-composition algebra functoriality, L^2-adjoint duality, compactness of negative-order smoothing quantizations, and global ellipticity-support obstructions. (17 declarations; Kohn & Nirenberg 1965; Calderón & Vaillancourt 1971; Calderón & Vaillancourt 1972)

**Sources**: [Shubin 2001](https://doi.org/10.1007/978-3-642-56579-3), *Pseudodifferential Operators and Spectral Theory*; [Hörmander 2007](https://doi.org/10.1007/978-3-540-49938-1), *The Analysis of Linear Partial Differential Operators III*; [Kohn & Nirenberg 1965](https://doi.org/10.1002/cpa.3160180121), *An algebra of pseudo-differential operators*; [Calderón & Vaillancourt 1971](https://doi.org/10.2969/jmsj/02320374), *On the boundedness of pseudo-differential operators*; [Calderón & Vaillancourt 1972](https://doi.org/10.1073/pnas.69.5.1185), *A Class of Bounded Pseudo-Differential Operators*


### Localized Elliptic Parametrices and Quantitative Sobolev Regularity

`PaperLib.Analysis.Pseudodifferential.SobolevCalculus.Elliptic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Pseudodifferential/SobolevCalculus/Elliptic.lean) · 14 public theorems · 2 definitions · 665 lines

This module lifts frequency-independent spatial multipliers to classical symbols (`ClassicalSymbol.ofSpatial`, `ClassicalSymbol.ofSpatialSchwartz`), constructs localized Sobolev left parametrices for elliptic classical symbols matching a compactly spatially supported symbol near `tsupport χ`, and derives quantitative elliptic a priori estimates, cutoff-invariant norm bounds, Sobolev regularity lifting on the `L²` Bessel-potential scale `H^{s}(CoordinateSpace n, V)`, and a concrete `ℝ¹` non-vacuity witness.

**Main declarations**

- `TauCeti.ClassicalSymbol.ofSpatial`, `TauCeti.ClassicalSymbol.ofSpatial_def`, `TauCeti.ClassicalSymbol.toSymbol_ofSpatial`, `TauCeti.ClassicalSymbol.term_ofSpatial_succ`, `TauCeti.ClassicalSymbol.coefficient_principal_ofSpatial_of_ne_zero`, `TauCeti.ClassicalSymbol.frequencyDeriv_principal_ofSpatial`
- `TauCeti.ClassicalSymbol.ofSpatialSchwartz`, `TauCeti.ClassicalSymbol.ofSpatialSchwartz_def`, `TauCeti.ClassicalSymbol.toSymbol_ofSpatialSchwartz`, `TauCeti.ClassicalSymbol.term_ofSpatialSchwartz_succ`, `TauCeti.ClassicalSymbol.coefficient_principal_ofSpatialSchwartz_of_ne_zero`
- `TauCeti.ClassicalSymbol.exists_localized_left_parametrix`, `TauCeti.ClassicalSymbol.exists_norm_smulLeftCLM_le_quantizeSobolev`, `TauCeti.ClassicalSymbol.exists_norm_le_quantizeSobolev_of_smulLeftCLM_eq`, `TauCeti.ClassicalSymbol.exists_inclusion_eq_smulLeftCLM_of_quantizeSobolev_eq`
- `TauCeti.ClassicalSymbol.exists_nontrivial_localized_elliptic_witness`

**Literature-linked results**

- *theorem, close match* — Proves existence of localized left parametrices near cutoff supports, quantitative elliptic a priori Sobolev estimates, and localized Sobolev regularity lifting. (14 declarations; Kohn & Nirenberg 1965; Hörmander 1966; Cordes 1979)

**Sources**: [Grubb 1986](https://doi.org/10.1007/978-1-4757-1898-0), *Functional Calculus of Pseudo-Differential Boundary Problems*; [Haroske & Triebel 2007](https://doi.org/10.4171/042), *Distributions, Sobolev Spaces, Elliptic Equations*; [Kohn & Nirenberg 1965](https://doi.org/10.1002/cpa.3160180121), *An algebra of pseudo-differential operators*; [Hörmander 1966](https://doi.org/10.2307/1970473), *Pseudo-differential Operators and Non-elliptic Boundary Problems*; [Cordes 1979](https://doi.org/10.1007/bfb0069813), *Elliptic Pseudo-Differential Operators — An Abstract Theory*


### Fredholm Stability and Index Invariance for Pseudodifferential Operators on Sobolev Spaces

`PaperLib.Analysis.Pseudodifferential.SobolevCalculus.Fredholm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Pseudodifferential/SobolevCalculus/Fredholm.lean) · 7 public theorems · 0 definitions · 196 lines

This module applies the Rellich compactness of localized negative-order pseudodifferential quantizations (`TauCeti.Symbol.isCompactOperator_inclusion_comp_quantizeSobolev`) and Atkinson's compact-perturbation theory (`TauCeti.Analysis.Fredholm.CompactPerturbation`) to establish Fredholmness and index stability for lower-order localized perturbations, negative-order perturbations of the identity, left parametrices (finite-dimensional kernel and closed range), two-sided parametrix pairs, and a concrete `ℝ¹` non-vacuity witness.

**Main declarations**

- `TauCeti.Symbol.isFredholm_add_inclusion_comp_quantizeSobolev`, `TauCeti.Symbol.index_add_inclusion_comp_quantizeSobolev`
- `TauCeti.Symbol.isFredholm_one_add_inclusion_comp_quantizeSobolev`, `TauCeti.Symbol.index_one_add_inclusion_comp_quantizeSobolev`, `TauCeti.Symbol.finiteDimensional_ker_and_isClosed_range_of_quantizeSobolev_left_parametrix`
- `TauCeti.Symbol.isFredholm_of_quantizeSobolev_parametrix_pair`
- `TauCeti.Symbol.exists_nontrivial_fredholm_perturbation_witness`

**Literature-linked results**

- *theorem, close match* — Proves Fredholmness and index invariance under localized lower-order and negative-order perturbations, finite-dimensional kernel and closed range from left parametrices, and two-sided parametrix Fredholmness. (7 declarations; Kohn & Nirenberg 1965; Hörmander 1966; Shubin 2001)

**Sources**: [Hörmander 2007](https://doi.org/10.1007/978-3-540-49938-1), *The Analysis of Linear Partial Differential Operators III*; [Grubb 1986](https://doi.org/10.1007/978-1-4757-1898-0), *Functional Calculus of Pseudo-Differential Boundary Problems*; [Kohn & Nirenberg 1965](https://doi.org/10.1002/cpa.3160180121), *An algebra of pseudo-differential operators*; [Hörmander 1966](https://doi.org/10.2307/1970473), *Pseudo-differential Operators and Non-elliptic Boundary Problems*; [Shubin 2001](https://doi.org/10.1007/978-3-642-56579-3), *Pseudodifferential Operators and Spectral Theory*


### Isotropic Spherical Fourth Moments on Unit Spheres

`PaperLib.Analysis.Pseudodifferential.SphericalMoments` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Pseudodifferential/SphericalMoments.lean) · 3 public theorems · 2 definitions · 321 lines

Computes the uniform-sphere expectations `𝔼[ξ_i^4]`, `𝔼[ξ_i^2 ξ_j^2]`, and the general isotropic fourth-order moment `𝔼[ξ_a ξ_b ξ_c ξ_d]` on `S^{n-1} ⊆ ℝⁿ` (`n ≥ 2`) using the symmetric Dirichlet / Beta coordinate-square marginals from `TauCeti.Probability` and orthogonal coordinate reflection symmetry.

**Main declarations**

- `SphericalMoments.expect_uniformSphere_pow_four`: `𝔼[ξ_i^4] = 3 / (n (n + 2))`.
- `SphericalMoments.expect_uniformSphere_sq_mul_sq`: `𝔼[ξ_i^2 ξ_j^2] = 1 / (n (n + 2))` (`i ≠ j`).
- `SphericalMoments.expect_uniformSphere_coord_four`: `𝔼[ξ_a ξ_b ξ_c ξ_d] = (δ_{ab} δ_{cd} + δ_{ac} δ_{bd} + δ_{ad} δ_{bc}) / (n (n + 2))`.

**Literature-linked results**

- *theorem, related* — Proves isotropic fourth-order moment formulas E[xi_i^4], E[xi_i^2 xi_j^2], and E[xi_a xi_b xi_c xi_d] on Euclidean unit spheres. (3 declarations; Wodzicki 1984; Connes 1988)

**Sources**: [Rosenberg 1997](https://doi.org/10.1017/cbo9780511623783), *The Laplacian on a Riemannian Manifold*; [Scott 2010](https://doi.org/10.1093/acprof:oso/9780198568360.001.0001), *Traces and Determinants of Pseudodifferential Operators*; [Wodzicki 1984](https://doi.org/10.1007/bf01403095), *Local invariants of spectral asymmetry*; [Connes 1988](https://doi.org/10.1007/bf01218391), *The action functional in non-commutative geometry*


### Subprincipal Symbols, Cotangent Poisson Brackets, and Composition Laws

`PaperLib.Analysis.Pseudodifferential.Subprincipal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Pseudodifferential/Subprincipal.lean) · 43 public theorems · 3 definitions · 786 lines

This module develops the intrinsic subprincipal calculus of classical (one-step polyhomogeneous) pseudodifferential symbols on Euclidean phase space `CoordinateSpace n × CoordinateSpace n`: commutativity of second spatial and frequency partial derivatives on general homogeneous symbols, the operator-valued cotangent Poisson bracket `{p, q}` of homogeneous symbols, the divergence-corrected subprincipal symbol `σ^sub(a) = a_{m - 1} + (i / 2) ∑ⱼ ∂_{xⱼ} ∂_{ξⱼ} a_m` of a classical symbol `a ∈ S^m_cl`, its behavior under single-term quantization, order inclusions, and smoothing perturbations, the Duistermaat–Hörmander noncommutative subprincipal composition formula for `a # b`, its commutator specializations, and concrete nontriviality and vanishing witnesses on `CoordinateSpace 1`.

**Main declarations**

- `TauCeti.HomogeneousSymbol.spatialDeriv_spatialDeriv_comm`, `TauCeti.HomogeneousSymbol.frequencyDeriv_frequencyDeriv_comm`, `TauCeti.HomogeneousSymbol.spatialDeriv_frequencyDeriv_comm`: symmetry of second spatial, frequency, and mixed directional derivatives on homogeneous symbols over general normed spaces.
- `TauCeti.HomogeneousSymbol.poissonBracket`: operator-valued cotangent Poisson bracket `{p, q}` of homogeneous symbols of degrees `m'` and `m`, producing a homogeneous symbol of degree `m' + m - 1`, together with `ℂ`-bilinearity, degree-transport compatibility, and skew-symmetry under commuting first partial derivatives (`poissonBracket_swap_of_comm`, `poissonBracket_swap_scalar`, `poissonBracket_self_scalar`).
- `TauCeti.ClassicalSymbol.subprincipal`, `TauCeti.ClassicalSymbol.subprincipalLinearMap`: the Duistermaat–Hörmander subprincipal symbol of a classical symbol of order `m` as a homogeneous symbol of degree `m - 1` and bundled `ℂ`-linear map, together with single-term evaluation (`subprincipal_ofHomogeneous`, `subprincipal_ofHomogeneous_eq_zero_of_spatialDeriv_eq_zero`), order-inclusion laws (`subprincipal_inclusion_zero`, `subprincipal_inclusion_one`, `subprincipal_inclusion_of_two_le`), and smoothing vanishing (`subprincipal_eq_zero_of_isSmoothing`, `subprincipal_ofIsSmoothing`).
- `TauCeti.ClassicalSymbol.subprincipal_sharp`, `TauCeti.ClassicalSymbol.subprincipal_sharpCommutator`, `TauCeti.ClassicalSymbol.subprincipal_sharpCommutator_of_comm`, `TauCeti.ClassicalSymbol.subprincipal_sharpCommutator_scalar`: the Duistermaat–Hörmander subprincipal composition law `σ^sub(a # b) = σ(a) ∘ σ^sub(b) + σ^sub(a) ∘ σ(b) - (i / 2) {σ(a), σ(b)}` and its operator-valued and scalar commutator specializations.
- `TauCeti.ClassicalSymbol.exists_subprincipal_ne_zero`, `TauCeti.ClassicalSymbol.exists_ne_zero_and_subprincipal_eq_zero`: concrete scalar classical symbols of order `1` in dimension `1` witnessing both nonvanishing and nontrivial vanishing of the subprincipal symbol.

**Literature-linked results**

- *theorem, close match* — Proves mixed partial derivative symmetry, Poisson bracket skew-symmetry and bilinearity, single-term and smoothing subprincipal reductions, and the Duistermaat-Hormander composition formula for a # b. (43 declarations; Duistermaat & Hörmander 1972; Hörmander 1979)

**Sources**: [Hörmander 2009](https://doi.org/10.1007/978-3-642-00136-9), *The Analysis of Linear Partial Differential Operators IV*; [Martinez 2002](https://doi.org/10.1007/978-1-4757-4495-8), *An Introduction to Semiclassical and Microlocal Analysis*; [Duistermaat & Hörmander 1972](https://doi.org/10.1007/bf02392165), *Fourier integral operators. II*; [Hörmander 1979](https://doi.org/10.1002/cpa.3160320304), *The Weyl calculus of pseudo-differential operators*


### Toroidal Pseudodifferential and Periodic FIOs: Definitions and Difference Calculus

`PaperLib.Analysis.Pseudodifferential.Toroidal.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Pseudodifferential/Toroidal/Defs.lean) · 87 public theorems · 14 definitions · 937 lines

This module defines the discrete Japanese bracket `PaperLib.UnitAddTorus.japaneseBracket` on the frequency lattice `Fin n → ℤ`, forward, backward, and opposite-sign forward partial and multi-index lattice difference operators (`fwdDiff1`, `bwdDiff1`, `negFwdDiff1`, `fwdDiff`, `bwdDiff`, `negFwdDiff`), iterated spatial partial derivatives `torusPartialDeriv` on `UnitAddTorus (Fin n)`, the toroidal Hörmander symbol class `IsToroidalSymbol m ρ δ a` ($S^m_{\rho,\delta}(\mathbb{T}^n \times \mathbb{Z}^n)$), periodic Fourier integral operators `periodicFIO`, and their integral kernels `periodicFIOKernel`, under standard Lean axioms.

**Main declarations**

- `PaperLib.UnitAddTorus.japaneseBracket`, `PaperLib.UnitAddTorus.one_le_japaneseBracket`, `PaperLib.UnitAddTorus.japaneseBracket_peetre`, `PaperLib.UnitAddTorus.summable_japaneseBracket_rpow`: discrete Japanese bracket $\langle \xi \rangle = (1 + \sum_i \xi_i^2)^{1/2}$ on `Fin n → ℤ`, norm bounds, Peetre's inequality, and lattice $p$-series summability for $s < -n$.
- `PaperLib.UnitAddTorus.latticeBasisVec`, `PaperLib.UnitAddTorus.fwdDiff1`, `PaperLib.UnitAddTorus.bwdDiff1`, `PaperLib.UnitAddTorus.negFwdDiff1`, `PaperLib.UnitAddTorus.fwdDiff`, `PaperLib.UnitAddTorus.bwdDiff`, `PaperLib.UnitAddTorus.negFwdDiff`: canonical basis vectors $\delta_j \in \mathbb{Z}^n$ and partial and multi-index lattice difference operators $\Delta_\xi^\alpha$, $\widetilde{\Delta}_\xi^\alpha$, and $\overline{\Delta}_\xi^{\mathrm{neg},\alpha}$, together with commutativity, linearity, and sign/shift relations.
- `PaperLib.UnitAddTorus.torusPartialDeriv`: iterated spatial partial derivatives $\partial_x^\beta$ on `UnitAddTorus (Fin n)` via coordinate directional derivatives, preserving smoothness and commuting across coordinates.
- `PaperLib.UnitAddTorus.IsToroidalSymbol`: toroidal Hörmander symbol class $S^m_{\rho,\delta}(\mathbb{T}^n \times \mathbb{Z}^n)$.
- `PaperLib.UnitAddTorus.periodicFIO`, `PaperLib.UnitAddTorus.periodicFIOKernel`: periodic Fourier integral operator $A_{\phi, a}$ and its distributional integral kernel $K_{\phi, a}$.
- `PaperLib.UnitAddTorus.norm_unitAddTorus_le_half`, `PaperLib.UnitAddTorus.ball_zero_one_eq_univ`: torus sup-norm bound `‖z‖ ≤ 1 / 2` and full-torus ball identity `Metric.ball 0 1 = Set.univ`.

**Literature-linked results**

- *theorem, close match* — Establishes Peetre-type discrete bracket bounds, commutator rules for lattice differences, and kernel representation identities for periodic FIOs. (87 declarations; Ruzhansky, Turunen & Wirth 2014; Toft 2016)

**Sources**: [Ruzhansky & Turunen 2009](https://doi.org/10.1007/978-3-7643-8514-9), *Pseudo-Differential Operators and Symmetries*; [Treves 1980](https://doi.org/10.1007/978-1-4684-8780-0), *Introduction to Pseudodifferential and Fourier Integral Operators*; [Ruzhansky, Turunen & Wirth 2014](https://doi.org/10.1007/s00041-014-9322-9), *Hörmander Class of Pseudo-Differential Operators on Compact Lie Groups and Global Hypoellipticity*; [Toft 2016](https://doi.org/10.1142/s0219530516500159), *Continuity and compactness for pseudo-differential operators with symbols in quasi-Banach spaces or Hörmander classes*


### Toroidal Pseudodifferential and Periodic FIOs: Kernels, Weighted $L^p$, and Sharpness

`PaperLib.Analysis.Pseudodifferential.Toroidal.KernelWeightedLp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Pseudodifferential/Toroidal/KernelWeightedLp.lean) · 10 public theorems · 2 definitions · 1,464 lines

This module establishes the low-order kernel bounds, integral kernel representation, weak-type $(1, 1)$ inequality, first-order kernel derivative estimates, weighted Muckenhoupt $L^{p_0}_w(\mathbb{T}^n)$ boundedness ($m < -n$), $L^2(\mathbb{T}^n)$ boundedness of Fourier-modulated toroidal operators via spatial Fourier decomposition ($m + (n + 1)\delta \le 0$), and sharpness counterexamples refuting $L^2$ boundedness for degenerate constant phases at orders $m \ge -n / 2$ ($n \ge 1$) and for positive-order symbols $m > 0$.

**Main declarations**

- `PaperLib.UnitAddTorus.IsToroidalSymbol.exists_periodicFIOKernel_le_and_integral_eq`: for $m < -n$, uniform kernel bound $|K_{\phi,a}(x, y)| \le M$, integral representation $(A_{\phi,a} f)(x) = \int_{\mathbb{T}^n} K_{\phi,a}(x, y) f(y)\,\mathrm{d}y$ on $L^1(\mathbb{T}^n)$, and $L^1 \to L^\infty$ estimate.
- `PaperLib.UnitAddTorus.IsToroidalSymbol.weak_type_one_one_periodicFIO`: weak-type $(1, 1)$ bound $\mu\{x : \|(A_{\phi,a} f)(x)\| > \lambda\} \le (M / \lambda) \|f\|_{L^1}$ for $m < -n$.
- `PaperLib.UnitAddTorus.IsToroidalSymbol.exists_norm_torusPartialDeriv1_periodicFIOKernel_le`: termwise differentiation and uniform first-order spatial derivative bounds for $K_{\phi,a}(x, y)$ when $\delta \le 1$ and $m < -(n + 1)$.
- `PaperLib.UnitAddTorus.IsToroidalSymbol.exists_lintegral_periodicFIO_rpow_mul_weight_le`: weighted Muckenhoupt $L^{p_0}_w(\mathbb{T}^n)$ boundedness of `periodicFIO φ a` for $m < -n$, all $1 < p_0 < \infty$, and all $w \in A_{p_0}(\mathbb{T}^n)$, with sharp linear dependence on `muckenhouptConst volume p₀ w` (giving $[w]_{A_{p_0}}^{1/p_0}$ in seminorm form).
- `PaperLib.UnitAddTorus.modulatedToroidalOp`, `PaperLib.UnitAddTorus.IsToroidalSymbol.exists_L2_norm_modulatedToroidalOp_le`: Fourier-modulated toroidal pseudodifferential operator $T_{\psi,a}$, spatial Fourier multiplier decomposition, smoothness preservation $C^\infty(\mathbb{T}^n) \to C^\infty(\mathbb{T}^n)$, and uniform $L^2(\mathbb{T}^n)$ boundedness whenever $\delta \ge 0$ and $m + (n + 1)\delta \le 0$.
- `PaperLib.UnitAddTorus.not_exists_L2_bound_periodicFIO_zero_phase`, `PaperLib.UnitAddTorus.not_exists_L2_bound_modulatedToroidalOp_pos_order`: sharpness counterexamples refuting $L^2(\mathbb{T}^n)$ boundedness for the degenerate constant phase $\phi \equiv 0$ at orders $m \ge -n / 2$ ($n \ge 1$) and refuting $L^2(\mathbb{T}^n)$ boundedness for positive order $m > 0$ ($n \ge 1$).

**Literature-linked results**

- *theorem, close match* — Proves weak-type (1,1) and Muckenhoupt A_p weighted L^p bounds in subcritical regimes and establishes critical L^2 failure witnesses at negative order. (10 declarations; Ruzhansky, Turunen & Wirth 2014; Auscher & Martell 2006)

**Sources**: [Ruzhansky & Turunen 2009](https://doi.org/10.1007/978-3-7643-8514-9), *Pseudo-Differential Operators and Symmetries*; [Toft 2016](https://doi.org/10.1142/s0219530516500159), *Continuity and compactness for pseudo-differential operators with symbols in quasi-Banach spaces or Hörmander classes*; [Fischer 2015](https://doi.org/10.1016/j.jfa.2015.03.015), *Intrinsic pseudo-differential calculi on any compact Lie group*; [Ruzhansky, Turunen & Wirth 2014](https://doi.org/10.1007/s00041-014-9322-9), *Hörmander Class of Pseudo-Differential Operators on Compact Lie Groups and Global Hypoellipticity*; [Auscher & Martell 2006](https://doi.org/10.1016/j.aim.2006.10.002), *Weighted norm inequalities, off-diagonal estimates and elliptic operators. Part I: General operator theory and weights*


### Zero-Dimensional Base Case and Translation-Phase Weighted Sharpness

`PaperLib.Analysis.Pseudodifferential.Toroidal.PhaseSharpness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Pseudodifferential/Toroidal/PhaseSharpness.lean) · 3 public theorems · 2 definitions · 995 lines

This module provides two results (under standard Lean axioms) complementing the critical-order weighted $L^p_w(\mathbb{T}^n)$ Calderón–Zygmund theory for toroidal pseudodifferential operators:

1. **Zero-dimensional unconditional bound** (`exists_weighted_lp_toroidalQuantize_zero_dim`): for $n = 0$, `modulatedToroidalOp 0 a` reduces to pointwise multiplication by `a 0 0` on a one-point probability space, yielding an unconditional weighted $L^{p_0}_w(\mathbb{T}^0)$ bound under standard Lean axioms.
2. **Non-degenerate translation-phase $A_2(\mathbb{T}^1)$ sharpness** (`isMuckenhouptWeight_power_three_quarters`, `not_exists_weighted_L2_bound_halfShift_neg_quarter`): for $n = 1$, symbol $a(x, \xi) = \langle \xi \rangle^{-1/4} \in S^{-1/4}_{1, 0}$, and half-period translation phase $\psi(\xi) = \xi / 2$, the power weight $w(x) = \|x\|_{\mathbb{T}^1}^{3/4}$ lies in $A_2(\mathbb{T}^1)$, yet `modulatedToroidalOp ψ a` fails to be bounded on $L^2_w(\mathbb{T}^1)$, as shown via Fejér trigonometric polynomials.

**Main declarations**

- `PaperLib.UnitAddTorus.exists_weighted_lp_toroidalQuantize_zero_dim`: unconditional $n = 0$ weighted $L^{p_0}_w$ bound.
- `PaperLib.UnitAddTorus.isMuckenhouptWeight_power_three_quarters`: $w(x) = \|x\|_{\mathbb{T}^1}^{3/4}$ lies in $A_2(\mathbb{T}^1)$.
- `PaperLib.UnitAddTorus.not_exists_weighted_L2_bound_halfShift_neg_quarter`: failure of weighted $L^2_w(\mathbb{T}^1)$ boundedness for the half-period translation phase at order $m = -1/4$.

**Literature-linked results**

- *theorem, close match* — Constructs Muckenhoupt power weights demonstrating failure of weighted L^2 bounds for critical negative-order phase shifts. (3 declarations; Ruzhansky & Turunen 2009; Ruzhansky, Turunen & Wirth 2014)

**Sources**: [Cruz-Uribe, Martell & Pérez 2011](https://doi.org/10.1007/978-3-0348-0072-3), *Weights, Extrapolation and the Theory of Rubio de Francia*; [Ruzhansky & Turunen 2009](https://doi.org/10.1007/978-3-7643-8514-9), *Pseudo-Differential Operators and Symmetries*; [Ruzhansky, Turunen & Wirth 2014](https://doi.org/10.1007/s00041-014-9322-9), *Hörmander Class of Pseudo-Differential Operators on Compact Lie Groups and Global Hypoellipticity*


### Toroidal Pseudodifferential Operators: Binomial Expansion, Summation by Parts, and Spatial Decay

`PaperLib.Analysis.Pseudodifferential.Toroidal.SpatialDecay` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Pseudodifferential/Toroidal/SpatialDecay.lean) · 38 public theorems · 3 definitions · 1,282 lines

This module develops the discrete binomial expansion for multi-index lattice differences `PaperLib.UnitAddTorus.fwdDiff`, discrete summation by parts on `Fin n → ℤ` pairing `fwdDiff` with the backward difference `bwdDiff` (and the translated identity for `negFwdDiff`), exact difference identities for periodic torus characters `mFourier` together with off-diagonal oscillatory division, commutation of `fwdDiff` and `torusPartialDeriv`, Euclidean frequency-symbol restriction and Bessel-potential toroidal symbols `japaneseBracket ^ m`, rapid Fourier coefficient decay of smooth torus functions, and Ruzhansky–Turunen's spatial Fourier expansion and decay lemma for toroidal Hörmander symbols $a \in S^m_{\rho,\delta}(\mathbb{T}^n \times \mathbb{Z}^n)$, under standard Lean axioms.

**Main declarations**

- `PaperLib.UnitAddTorus.multiIndexBox`, `PaperLib.UnitAddTorus.multiIndexChoose`, `PaperLib.UnitAddTorus.fwdDiff_eq_sum_multiIndexBox`, `PaperLib.UnitAddTorus.bwdDiff_eq_sum_multiIndexBox`: multi-index box $\{\gamma \le \alpha\}$, multi-index binomials $\binom{\alpha}{\gamma}$, and discrete multi-index binomial expansions for $\Delta_\xi^\alpha$ and $\widetilde{\Delta}_\xi^\alpha$.
- `PaperLib.UnitAddTorus.tsum_mul_fwdDiff_eq_neg_one_pow_mul_tsum_bwdDiff`, `PaperLib.UnitAddTorus.tsum_mul_fwdDiff_eq_tsum_negFwdDiff_sub`, `PaperLib.UnitAddTorus.tsum_negFwdDiff_mul_shift_eq_tsum_mul_fwdDiff`, `PaperLib.UnitAddTorus.summable_norm_mul_shift_of_japaneseBracket`: discrete summation by parts on $\mathbb{Z}^n$ (both under direct shift-summability and under Japanese-bracket weighted growth/decay hypotheses).
- `PaperLib.UnitAddTorus.fwdDiff_mFourier`, `PaperLib.UnitAddTorus.negFwdDiff_mFourier`, `PaperLib.UnitAddTorus.bwdDiff_mFourier`, `PaperLib.UnitAddTorus.prod_fourier_one_sub_one_ne_zero`, `PaperLib.UnitAddTorus.tsum_mFourier_mul_eq_inv_prod_mul_tsum_negFwdDiff`, `PaperLib.UnitAddTorus.tsum_mFourier_mul_eq_inv_prod_mul_tsum_fwdDiff`: lattice difference formulas on `mFourier` and off-diagonal oscillatory division.
- `PaperLib.UnitAddTorus.fwdDiff_torusPartialDeriv_comm`, `PaperLib.UnitAddTorus.IsToroidalSymbol.add`, `PaperLib.UnitAddTorus.IsToroidalSymbol.smul`, `PaperLib.UnitAddTorus.isToroidalSymbol_of_euclideanFrequency`, `PaperLib.UnitAddTorus.isToroidalSymbol_japaneseBracket_rpow`, `PaperLib.UnitAddTorus.exists_norm_mFourierCoeff_le_japaneseBracket_rpow`, `PaperLib.UnitAddTorus.IsToroidalSymbol.summable_periodicFIO_of_smooth`: commutation of $\Delta_\xi^\alpha$ and $\partial_x^\beta$, symbol algebra, Euclidean restriction and discrete Bessel-potential symbols, rapid decay of smooth Fourier coefficients, and absolute convergence of `periodicFIO` on $C^\infty(\mathbb{T}^n)$.
- `PaperLib.UnitAddTorus.IsToroidalSymbol.hasSum_spatial_mFourier`, `PaperLib.UnitAddTorus.IsToroidalSymbol.spatial_mFourier_expansion`, `PaperLib.UnitAddTorus.IsToroidalSymbol.exists_fwdDiff_mFourierCoeff_le`: spatial Fourier expansion $a(x, \xi) = \sum_\eta e_\eta(x)\,\widehat{a}(\eta, \xi)$ and rapid spatial-frequency decay $|\Delta_\xi^\alpha \widehat{a}(\eta, \xi)| \le C_{r,\alpha} \langle \eta \rangle^{-r} \langle \xi \rangle^{m - \rho|\alpha| + r\delta}$.

**Literature-linked results**

- *theorem, close match* — Proves discrete Leibniz and summation-by-parts formulas converting symbol difference bounds into rapid spatial off-diagonal decay of periodic kernels. (38 declarations; Ruzhansky & Turunen 2009; Toft 2016)

**Sources**: [Treves 1980](https://doi.org/10.1007/978-1-4684-8780-0), *Introduction to Pseudodifferential and Fourier Integral Operators*; [Ruzhansky & Turunen 2009](https://doi.org/10.1007/978-3-7643-8514-9), *Pseudo-Differential Operators and Symmetries*; [Fischer 2015](https://doi.org/10.1016/j.jfa.2015.03.015), *Intrinsic pseudo-differential calculi on any compact Lie group*; [Toft 2016](https://doi.org/10.1142/s0219530516500159), *Continuity and compactness for pseudo-differential operators with symbols in quasi-Banach spaces or Hörmander classes*


### Quantitative Uniform Adjoint Seminorm Bounds, `S⁰` Operator Bounds, and Real-Symbol Energy

`PaperLib.Analysis.Pseudodifferential.UniformAdjointBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Pseudodifferential/UniformAdjointBounds.lean) · 4 public theorems · 3 definitions · 1,171 lines

This module establishes quantitative global uniform seminorm bounds for the formal `L²` adjoint and adjoint remainders of uniform Hörmander symbols, a quantitative Calderón–Vaillancourt operator-norm bound on `H⁰(ℝⁿ, V)`, and the `L²` skew-adjointness energy estimate for real-valued scalar `S¹` symbols.

**Main declarations**

- `PaperLib.PseudodifferentialHyperbolic.exists_uniformSeminorm_uniformAdjointRemainder_le`: quantitative uniform seminorm bound for `Symbol.uniformAdjointRemainder a ha N` with constants and derivative orders `(C, K₁, K₂)` independent of `a`.
- `PaperLib.PseudodifferentialHyperbolic.exists_uniformSeminorm_uniformAdjoint_le`: quantitative uniform seminorm bound for `Symbol.uniformAdjoint a ha`.
- `PaperLib.PseudodifferentialHyperbolic.exists_norm_sobolevMap_zero_le`: quantitative Calderón–Vaillancourt operator-norm bound `‖sobolevMap 0 a ha‖ ≤ C * Ma` on `H⁰(ℝⁿ, V)`.
- `PaperLib.PseudodifferentialHyperbolic.exists_abs_re_inner_I_smul_sobolevMap_le`: `L²` skew-adjointness energy bound `|Re ⟪i Op(a) u, u⟫| ≤ C * Ma * ‖u‖_{L²}²` for real-valued scalar uniform symbols `a ∈ S¹`.
- All results are proved under standard Lean axioms.

**Literature-linked results**

- *theorem, close match* — Proves quantitative uniform seminorm bounds for formal adjoints and remainders, explicit Calderon-Vaillancourt H^0 operator bounds, and L^2 skew-adjointness energy estimates for real S^1 symbols. (4 declarations; Calderón & Vaillancourt 1972; Calderón & Vaillancourt 1971; Beals 1975)

**Sources**: [Taylor 1981](https://doi.org/10.1515/9781400886104), *Pseudodifferential Operators*; [Treves 1980](https://doi.org/10.1007/978-1-4684-8780-0), *Introduction to Pseudodifferential and Fourier Integral Operators*; [Calderón & Vaillancourt 1972](https://doi.org/10.1073/pnas.69.5.1185), *A Class of Bounded Pseudo-Differential Operators*; [Calderón & Vaillancourt 1971](https://doi.org/10.2969/jmsj/02320374), *On the boundedness of pseudo-differential operators*; [Beals 1975](https://doi.org/10.1215/s0012-7094-75-04201-5), *A general calculus of pseudodifferential operators*


### Quantitative Fourier Decay of Translated Cutoff Slices for Uniform Adjoints

`PaperLib.Analysis.Pseudodifferential.UniformAdjointSlice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Pseudodifferential/UniformAdjointSlice.lean) · 6 public theorems · 1 definitions · 531 lines

This module isolates the translated spatial cutoff slice `adjSlice` used in the oscillatory integral representation of localized formal `L²` adjoints of uniform Hörmander symbols, together with its smoothness, Fourier representation, and quantitative uniform rapid decay of iterated frequency-shift derivatives.

**Main declarations**

- `PaperLib.PseudodifferentialHyperbolic.exists_uniformSeminorm_bound`: finite common upper bound for all `uniformSeminorm γ δ a` with `γ.length ≤ K₁`, `δ.length ≤ K₂`.
- `PaperLib.PseudodifferentialHyperbolic.adjSlice`: the translated cutoff Fourier slice `θ ↦ 𝓕 (z ↦ φ z • a(z + c, ξ - s • θ)) θ`.
- `PaperLib.PseudodifferentialHyperbolic.integral_shiftIntegrand_cutoffSymbol_eq_fourier_adjSlice`: identifies the localized adjoint shift integral with `𝓕 (adjSlice φ c a s ξ) (c - x)`.
- `PaperLib.PseudodifferentialHyperbolic.contDiff_adjSlice`: smoothness of `adjSlice φ c a s ξ` in the shift variable `θ`.
- `PaperLib.PseudodifferentialHyperbolic.exists_norm_coordinateDeriv_adjSlice_le_quant`: quantitative uniform rapid decay in `θ` for iterated coordinate derivatives of `adjSlice`.
- All results are proved under standard Lean axioms.

**Literature-linked results**

- *theorem, close match* — Proves finite uniform seminorm bounds, Fourier slice representations of localized adjoint shift integrals, smoothness, and quantitative rapid decay of iterated frequency-shift derivatives. (6 declarations; Hörmander 1979; Beals 1975; Calderón & Vaillancourt 1972)

**Sources**: [Hörmander 2007](https://doi.org/10.1007/978-3-540-49938-1), *The Analysis of Linear Partial Differential Operators III*; [Taylor 1981](https://doi.org/10.1515/9781400886104), *Pseudodifferential Operators*; [Hörmander 1979](https://doi.org/10.1002/cpa.3160320304), *The Weyl calculus of pseudo-differential operators*; [Beals 1975](https://doi.org/10.1215/s0012-7094-75-04201-5), *A general calculus of pseudodifferential operators*; [Calderón & Vaillancourt 1972](https://doi.org/10.1073/pnas.69.5.1185), *A Class of Bounded Pseudo-Differential Operators*


### Quantitative Seminorm Estimates and Continuity for Uniform Composition Calculus

`PaperLib.Analysis.Pseudodifferential.UniformSharpBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Pseudodifferential/UniformSharpBounds.lean) · 8 public theorems · 2 definitions · 1,213 lines

This module establishes quantitative bilinear uniform-seminorm estimates, algebraic subtractivity, and continuity on `C(S, S^m_{\mathrm{unif}})` for the global uniform Kohn–Nirenberg composition symbol `TauCeti.Symbol.uniformSharp` and its asymptotic remainders `TauCeti.Symbol.uniformSharpRemainder`:

1. **Quantitative bilinear seminorm bounds**: `PaperLib.PseudodifferentialHyperbolic.exists_uniformSeminorm_uniformSharpRemainder_le` and `PaperLib.PseudodifferentialHyperbolic.exists_uniformSeminorm_uniformSharp_le` bound every global uniform seminorm of `a #_u b` and its `N`-th remainder by `C * Ma * Mb` with constant `C` and derivative orders `K₁, K₂, L₁, L₂` depending only on `n, m', m, N, α, β`.
2. **Bilinear subtractivity**: `PaperLib.PseudodifferentialHyperbolic.uniformSharpRemainder_sub_left` and `PaperLib.PseudodifferentialHyperbolic.uniformSharpRemainder_sub_right` show that `uniformSharpRemainder` is subtractive in each symbol argument.
3. **Time-dependent uniform continuity and compact-interval bounds**: `PaperLib.PseudodifferentialHyperbolic.ContinuousOnUniform.exists_uniformSeminorm_bound_on_Icc`, `PaperLib.PseudodifferentialHyperbolic.ContinuousOnUniform.uniformSharpRemainder`, and `PaperLib.PseudodifferentialHyperbolic.ContinuousOnUniform.uniformSharp` yield finite-order uniform seminorm bounds on `[0, T]` and closure of `ContinuousOnUniform` under global uniform composition and remainders.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_uniformSeminorm_uniformSharpRemainder_le`, `exists_uniformSeminorm_uniformSharp_le`, `uniformSharpRemainder_sub_left`, `uniformSharpRemainder_sub_right`, `ContinuousOnUniform.continuousOn_uniformSeminorm`, `ContinuousOnUniform.exists_uniformSeminorm_bound_on_Icc`, `ContinuousOnUniform.uniformSharpRemainder`, `ContinuousOnUniform.uniformSharp`

**Literature-linked results**

- *theorem, close match* — Proves quantitative bilinear uniform seminorm bounds for uniformSharp and its remainders, algebraic subtractivity, and continuity of time-dependent uniform symbol families. (8 declarations; Hörmander 1979; Beals 1975; Lax & Nirenberg 1966)

**Sources**: [Hörmander 2007](https://doi.org/10.1007/978-3-540-49938-1), *The Analysis of Linear Partial Differential Operators III*; [Treves 1980](https://doi.org/10.1007/978-1-4684-8780-0), *Introduction to Pseudodifferential and Fourier Integral Operators*; [Hörmander 1979](https://doi.org/10.1002/cpa.3160320304), *The Weyl calculus of pseudo-differential operators*; [Beals 1975](https://doi.org/10.1215/s0012-7094-75-04201-5), *A general calculus of pseudodifferential operators*; [Lax & Nirenberg 1966](https://doi.org/10.1002/cpa.3160190409), *On stability for difference schemes; a sharp form of Gårding's inequality*


### Quantitative Slice Estimates for Uniform Pseudodifferential Composition

`PaperLib.Analysis.Pseudodifferential.UniformSharpSlice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Pseudodifferential/UniformSharpSlice.lean) · 11 public theorems · 3 definitions · 546 lines

This module develops the translated cutoff-slice machinery needed for quantitative bilinear seminorm bounds on global uniform Kohn–Nirenberg composition symbols:

1. **Finite uniform-seminorm sums and uniformity closure**: `uniformSeminormSum`, `uniformSeminormSum_nonneg`, `uniformSeminorm_le_uniformSeminormSum`, `isUniform_neg`, and `isUniform_sub`.
2. **Translated composition slices**: `compSlice` expresses the shifted composition integral of `a` with a spatially localized piece `Symbol.cutoffSymbol φ hφ hφs c b` as a Fourier transform (`integral_sharpIntegrand_cutoffSymbol_eq_fourier_compSlice`), establishes smoothness (`contDiff_compSlice`), and proves quantitative polynomial decay bounds for all coordinate derivatives (`exists_norm_coordinateDeriv_compSlice_le`) with constants independent of the symbols and their seminorm bounds.
3. **Spatial derivative order bookkeeping**: `baseSpatialOrder` and `baseSpatialOrder_sub_one_le`.

**Public declarations** (extracted from source; the module docstring lists none)

`uniformSeminormSum`, `uniformSeminormSum_def`, `uniformSeminormSum_nonneg`, `uniformSeminorm_le_uniformSeminormSum`, `isUniform_neg`, `isUniform_sub`, `baseSpatialOrder`, `baseSpatialOrder_def`, `baseSpatialOrder_sub_one_le`, `compSlice`, `compSlice_apply`, `integral_sharpIntegrand_cutoffSymbol_eq_fourier_compSlice`, `contDiff_compSlice`, `exists_norm_coordinateDeriv_compSlice_le`

**Literature-linked results**

- *theorem, close match* — Proves uniformity closure under negation and subtraction, Fourier slice representations, smoothness, and quantitative rapid polynomial decay bounds for coordinate derivatives of compSlice. (11 declarations; Hörmander 1979; Beals 1975; Kohn & Nirenberg 1965)

**Sources**: [Taylor 1981](https://doi.org/10.1515/9781400886104), *Pseudodifferential Operators*; [Shubin 2001](https://doi.org/10.1007/978-3-642-56579-3), *Pseudodifferential Operators and Spectral Theory*; [Hörmander 1979](https://doi.org/10.1002/cpa.3160320304), *The Weyl calculus of pseudo-differential operators*; [Beals 1975](https://doi.org/10.1215/s0012-7094-75-04201-5), *A general calculus of pseudodifferential operators*; [Kohn & Nirenberg 1965](https://doi.org/10.1002/cpa.3160180121), *An algebra of pseudo-differential operators*


### General-Order Sobolev Composition, Bessel Conjugation, and Quantitative Operator Bounds

`PaperLib.Analysis.Pseudodifferential.UniformSobolevBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Pseudodifferential/UniformSobolevBounds.lean) · 15 public theorems · 2 definitions · 620 lines

This module extends the uniform Kohn–Nirenberg Sobolev calculus on `CoordinateSpace n` (`ℝⁿ`) to general-order composition, Bessel-potential conjugation, quantitative operator-norm bounds on `H^s(ℝⁿ, V) →L[ℂ] H^{s - m}(ℝⁿ, V)`, and operator-norm continuity of time-dependent uniform symbol families:

1. **General Sobolev composition**: `PaperLib.PseudodifferentialHyperbolic.toDistr_sobolevMap_comp_sobolevMap` identifies `sobolevMap (s - m) a ∘ sobolevMap s b` with `sobolevMap s (a #_u b)` as tempered distributions.
2. **Bessel-potential conjugation**: `PaperLib.PseudodifferentialHyperbolic.isSpatialConst_besselPotential`, `PaperLib.PseudodifferentialHyperbolic.besselShiftCLM_eq_sobolevMap`, `PaperLib.PseudodifferentialHyperbolic.besselConjSymbol`, and `PaperLib.PseudodifferentialHyperbolic.toDistr_besselShiftCLM_sobolevMap` represent the conjugated operator `Λ^{r₁} Op(a) Λ^{-r₂}` by the uniform symbol `besselConjSymbol r₁ r₂ a ha`.
3. **Quantitative general-order operator bounds and continuity**: `PaperLib.PseudodifferentialHyperbolic.exists_norm_sobolevMap_le`, `PaperLib.PseudodifferentialHyperbolic.ContinuousOnUniform.continuousOn_sobolevMap_general`, and `PaperLib.PseudodifferentialHyperbolic.ContinuousOnUniform.exists_norm_sobolevMap_bound_on_Icc` lift the `H⁰` Calderón–Vaillancourt bound to every Sobolev order `s` and symbol order `m`, and prove operator-norm continuity and compact-interval bounds for `C(S, S^m_{\mathrm{unif}})` families without spatial-constancy assumptions.
4. **Scalar Bessel conjugation decomposition**: `PaperLib.PseudodifferentialHyperbolic.besselConjRemainder`, `PaperLib.PseudodifferentialHyperbolic.coefficient_besselConjSymbol_eq_add_remainder`, and `PaperLib.PseudodifferentialHyperbolic.toDistr_besselShiftCLM_sobolevMap_same_order` split `Λ^r Op(a) Λ^{-r}` for scalar symbols `a ∈ S^m_{\mathrm{unif}}(ℝⁿ; 𝓛(ℂ, ℂ))` into `Op(a)` plus an order-`(m - 1)` uniform remainder.

**Public declarations** (extracted from source; the module docstring lists none)

`toDistr_sobolevMap_comp_sobolevMap`, `isSpatialConst_besselPotential`, `besselShiftCLM_eq_sobolevMap`, `besselConjSymbol`, `besselConjSymbol_def`, `isUniform_besselConjSymbol`, `ContinuousOnUniform.besselConjSymbol`, `toDistr_besselShiftCLM_sobolevMap`, `exists_norm_sobolevMap_le`, `ContinuousOnUniform.continuousOn_sobolevMap_general`, `ContinuousOnUniform.exists_norm_sobolevMap_bound_on_Icc`, `besselConjRemainder`, `besselConjRemainder_def`, `isUniform_besselConjRemainder`, `ContinuousOnUniform.besselConjRemainder`, `coefficient_besselConjSymbol_eq_add_remainder`, `toDistr_besselShiftCLM_sobolevMap_same_order`

**Literature-linked results**

- *theorem, close match* — Proves general-order Sobolev composition, Bessel conjugation symbol identities, quantitative H^s -> H^(s-m) operator bounds, and operator-norm continuity on compact parameter intervals. (15 declarations; Beals 1975; Calderón & Vaillancourt 1972; Kohn & Nirenberg 1965)

**Sources**: [Taylor 1981](https://doi.org/10.1515/9781400886104), *Pseudodifferential Operators*; [Shubin 2001](https://doi.org/10.1007/978-3-642-56579-3), *Pseudodifferential Operators and Spectral Theory*; [Beals 1975](https://doi.org/10.1215/s0012-7094-75-04201-5), *A general calculus of pseudodifferential operators*; [Calderón & Vaillancourt 1972](https://doi.org/10.1073/pnas.69.5.1185), *A Class of Bounded Pseudo-Differential Operators*; [Kohn & Nirenberg 1965](https://doi.org/10.1002/cpa.3160180121), *An algebra of pseudo-differential operators*


### Global Weyl Commutator, Anticommutator, and Sandwich Remainder Bounds

`PaperLib.Analysis.Pseudodifferential.WeylCommutator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Pseudodifferential/WeylCommutator.lean) · 8 public theorems · 0 definitions · 1,472 lines

This module proves global `C^N` Weyl calculus remainder estimates parameterized by general Fourier moments `∫ ‖w‖^p * ‖𝓕 Θ w‖` of a Schwartz cutoff `Θ : 𝓢(CoordinateSpace (n + n), ℂ)` and derivative bounds on symbols `h`, `q`, `e`, together with their `S⁰₀,₀` specializations for rescaled compactly supported phase-space cutoffs `Θ = (ρ₀ : ℂ) • schwartzRescaleBump z₀ hρ φ` (`ρ₀ ≥ 1`), proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main results**

- `PaperLib.Analysis.Pseudodifferential.weylAnticomm_sub_two_mul_eq_integral`: exact symmetric second-order Taylor integral representation for `weylProdLeft Θ h z + weylProdRight h Θ z - 2 * Θ z * h z`.
- `PaperLib.Analysis.Pseudodifferential.weylAnticomm_sub_two_mul_bounds`: global `C^N` derivative bounds on the Weyl anticommutator remainder in terms of `∫ ‖w‖^(i+2) * ‖𝓕 Θ w‖`.
- `PaperLib.Analysis.Pseudodifferential.exists_weylAnticomm_sub_two_mul_bounds`: `S⁰₀,₀` anticommutator remainder bound for rescaled compactly supported cutoffs.
- `PaperLib.Analysis.Pseudodifferential.weylComm_eq_integral`: exact symmetric first-order integral representation for the Weyl commutator `weylProdRight q Θ z - weylProdLeft Θ q z`.
- `PaperLib.Analysis.Pseudodifferential.weylComm_bounds`: global `C^N` derivative bounds on the Weyl commutator in terms of `∫ ‖w‖^(i+1) * ‖𝓕 Θ w‖`.
- `PaperLib.Analysis.Pseudodifferential.exists_weylComm_bounds`: `S⁰₀,₀` commutator bound for rescaled compactly supported cutoffs.
- `PaperLib.Analysis.Pseudodifferential.weylSandwich_sub_mul_sq_bounds`: global `C^N` derivative bounds on the Weyl sandwich remainder `weylSandwich Θ e Θ z - Θ z * Θ z * e z` in terms of Fourier moments of `Θ`.
- `PaperLib.Analysis.Pseudodifferential.exists_weylSandwich_sub_mul_sq_global_S00`: `S⁰₀,₀` sandwich remainder bound for rescaled compactly supported cutoffs.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas establishing Fourier-moment and global zero-order Weyl commutator, anticommutator, and sandwich remainder bounds. (8 declarations; Hörmander 1979; Fefferman & Phong 1978)

**Sources**: [Hörmander 1979](https://doi.org/10.1002/cpa.3160320304), *The Weyl calculus of pseudo-differential operators*; [Fefferman & Phong 1978](https://doi.org/10.1073/pnas.75.10.4673), *On positivity of pseudo-differential operators*; [Lerner 2010](https://doi.org/10.1007/978-3-7643-8510-1), *Metrics on the Phase Space and Non-Selfadjoint Pseudo-Differential Operators*; [Zworski 2012](https://doi.org/10.1090/gsm/138), *Semiclassical Analysis*


### Exact Weyl Operator Identities for Coordinate Derivatives and Fourier Multipliers

`PaperLib.Analysis.Pseudodifferential.WeylIdentities` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Pseudodifferential/WeylIdentities.lean) · 16 public theorems · 3 definitions · 1,354 lines

This module proves two exact algebraic identities for the Weyl Wigner distribution `wignerTau (1/2)` and its quadratic form `quadTau (1/2)` under standard Lean axioms:

1. **Exact `Op^W(ζ_j)` identities** (`PaperLib.schwartzCoordDiff j u = (2πi)⁻¹ ∂_{x_j} u` on `CoordinateSpace n` for `j : Fin n`):
- `PaperLib.quadHalf_schwartzCoordDiff_left`: `quadTau (1/2) e (schwartzCoordDiff j u) v =` ` quadTau (1/2) (ζ_j e - (4πi)⁻¹ ∂_{x_j} e) u v`
- `PaperLib.quadHalf_schwartzCoordDiff_right`: `quadTau (1/2) e u (schwartzCoordDiff j v) =` ` quadTau (1/2) (ζ_j e + (4πi)⁻¹ ∂_{x_j} e) u v`
- `PaperLib.quadHalf_schwartzCoordDiff_both`: `quadTau (1/2) e (schwartzCoordDiff j u) (schwartzCoordDiff j v) =` ` quadTau (1/2) (ζ_j² e + (16π²)⁻¹ ∂_{x_j}² e) u v`
2. **Exact Fourier-multiplier Wigner convolution**: for `φ ∈ 𝓢(CoordinateSpace n, ℂ)` and `M_φ u = 𝓕⁻ (φ • 𝓕 u)`, `quadTau (1/2) a (M_φ u) (M_φ v) = quadTau (1/2) (PaperLib.fourierConvSymbol φ a) u v` where `fourierConvSymbol φ a (x, ζ) = ∫ w, freqWignerKernel φ w ζ * a (x + w, ζ)`, and `PaperLib.freqWignerKernel φ w ζ = W_{1/2}(𝓕⁻ φ, 𝓕⁻ φ)(w, ζ)` satisfies:
- `∫ w, freqWignerKernel φ w ζ = φ ζ * conj (φ ζ)`
- `freqWignerKernel φ (-w) ζ = freqWignerKernel φ w ζ` (for real-valued `φ`)
- `freqWignerKernel φ w ζ = 0` for `‖ζ‖ > R` whenever `φ` is supported in `‖ξ‖ ≤ R`
- Exact dilation covariance under `φ ↦ (ξ ↦ φ (s⁻¹ • ξ))`.

**Main definitions**

- `PaperLib.schwartzCoordDiff`: normalized coordinate differentiation operator `D_j = (2πi)⁻¹ ∂_{x_j}` on `𝓢(CoordinateSpace n, ℂ)`.
- `PaperLib.freqWignerKernel`: spatial Wigner kernel `W_{1/2}(𝓕⁻ φ, 𝓕⁻ φ)(w, ζ)` associated with a Schwartz Fourier multiplier `φ`.
- `PaperLib.fourierConvSymbol`: spatial convolution of a phase-space symbol `a` with `PaperLib.freqWignerKernel φ`.

**Main results**

- `PaperLib.schwartzCoordDiff_apply`, `PaperLib.wignerHalf_schwartzCoordDeriv_sub`, `PaperLib.wignerHalf_schwartzCoordDiff_left`, `PaperLib.wignerHalf_schwartzCoordDiff_right`, `PaperLib.quadHalf_schwartzCoordDiff_left`, `PaperLib.quadHalf_schwartzCoordDiff_right`, `PaperLib.quadHalf_schwartzCoordDiff_both`: exact Wigner and Weyl quadratic-form identities for coordinate differentiation `D_j`.
- `PaperLib.wignerHalf_eq_fourier_integral`, `PaperLib.freqWignerKernel_eq_fourier`, `PaperLib.integral_freqWignerKernel`, `PaperLib.freqWignerKernel_neg_left`, `PaperLib.freqWignerKernel_eq_zero_of_lt_norm`, `PaperLib.freqWignerKernel_dilate`: frequency representation, total integral, evenness, support localization, and dilation covariance of `PaperLib.freqWignerKernel`.
- `PaperLib.wignerHalf_fourierMultiplier`, `PaperLib.fourierConvSymbol_apply`, `PaperLib.quadHalf_fourierMultiplier_eq`: exact spatial convolution formulas for Fourier multipliers in the Weyl calculus.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas establishing exact algebraic identities for Weyl operators and Fourier multipliers. (16 declarations; Hörmander 1979; Fefferman & Phong 1978)

**Sources**: [Hörmander 1979](https://doi.org/10.1002/cpa.3160320304), *The Weyl calculus of pseudo-differential operators*; [Fefferman & Phong 1978](https://doi.org/10.1073/pnas.75.10.4673), *On positivity of pseudo-differential operators*; [Folland 1989](https://doi.org/10.1515/9781400882427), *Harmonic Analysis in Phase Space*; [Zworski 2012](https://doi.org/10.1090/gsm/138), *Semiclassical Analysis*


### Weyl Coordinate-Slice Integrability and Quadratic-Factor Lower Bounds

`PaperLib.Analysis.Pseudodifferential.WeylSliceBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Pseudodifferential/WeylSliceBounds.lean) · 11 public theorems · 1 definitions · 1,321 lines

This module establishes general Weyl-calculus and phase-space slicing bounds on `CoordinateSpace ((m + 1) + (m + 1))`, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Frequency-zero projection & directional derivatives**: `sndZeroCLM`, `sndZeroCLM_apply`, `norm_sndZeroCLM_le`, `iteratedFDeriv_sndZeroCLM_eq_zero`, and `norm_iteratedFDeriv_fderiv_apply_le`.
2. **Coordinate-slice integrability & lower bounds**: `integrable_quadHalf_sliceZero`, the order-free slicewise lower bound `slicedQuadHalf_lowerBound`, and its arbitrary-order semiclassical specialization `slicedQuadHalf_lowerBound_of_order`.
3. **Localized quadratic-factor bounds**: uniform derivative bounds (`quadFactor_deriv_bounds`), exact 4-term Weyl calculus expansion (`quadFactor_weyl_expansion`), uniform `S⁰₀,₀` remainder bounds (`quadFactor_weylRemainder_S00_bounds`), and the `L²` lower bound (`quadFactor_lowerBound`) for `(ζ₀ - Re Θ(z))² E(z)` parameterized over arbitrary cutoff radius `R_cut > 0`, exterior constant `cE : ℝ`, and ellipticity constant `c_ell > 0`.

**Main definitions**

- `PaperLib.Analysis.Pseudodifferential.sndZeroCLM`: continuous linear projection onto the `0`-th frequency coordinate `z ↦ phaseSnd z 0`.

**Main results**

- `PaperLib.Analysis.Pseudodifferential.sndZeroCLM_apply`, `PaperLib.Analysis.Pseudodifferential.norm_sndZeroCLM_le`, `PaperLib.Analysis.Pseudodifferential.iteratedFDeriv_sndZeroCLM_eq_zero`, `PaperLib.Analysis.Pseudodifferential.norm_iteratedFDeriv_fderiv_apply_le`: norm and higher-derivative estimates for `sndZeroCLM` and directional derivatives.
- `PaperLib.Analysis.Pseudodifferential.integrable_quadHalf_sliceZero`: Lebesgue integrability of the sliced Weyl quadratic form `x₀ ↦ quadTau (1 / 2) (g x₀) (u_{x₀}) (v_{x₀})`.
- `PaperLib.Analysis.Pseudodifferential.slicedQuadHalf_lowerBound`, `PaperLib.Analysis.Pseudodifferential.slicedQuadHalf_lowerBound_of_order`: slice-by-slice lower bounds for `ζ₀`-independent symbols and arbitrary semiclassical symbol orders `d : ℤ`.
- `PaperLib.Analysis.Pseudodifferential.quadFactor_deriv_bounds`: uniform interior derivative bounds and exterior vanishing of order `≥ 3` derivatives for `(ζ₀ - Re Θ)² E`.
- `PaperLib.Analysis.Pseudodifferential.quadFactor_weylRemainder_S00_bounds`: uniform `S⁰₀,₀` derivative bounds on the four Weyl remainder symbols for arbitrary cutoff radius `R_cut > 0` and exterior constant `cE`.
- `PaperLib.Analysis.Pseudodifferential.quadFactor_weyl_expansion`: exact 4-term Weyl calculus expansion of `Q_{1/2}(E; (D₀ - Θ^w) u, (D₀ - Θ^w) u)` for any real-valued Schwartz `Θ`.
- `PaperLib.Analysis.Pseudodifferential.quadFactor_lowerBound`: `L²` lower bound for localized elliptic quadratic-factor symbols `(ζ₀ - Re Θ)² E` at arbitrary cutoff radius `R_cut > 0` and ellipticity constant `c_ell > 0`.

**Literature-linked results**

- *theorem, close match* — General Weyl coordinate-slice integrability, slicewise lower bounds, and localized quadratic-factor Weyl calculus expansions and lower bounds. (11 declarations; Fefferman & Phong 1978; Fefferman & Phong 1981)

**Sources**: [Lerner 2010](https://doi.org/10.1007/978-3-7643-8510-1), *Metrics on the Phase Space and Non-Selfadjoint Pseudo-Differential Operators*; [Zworski 2012](https://doi.org/10.1090/gsm/138), *Semiclassical Analysis*; [Fefferman & Phong 1978](https://doi.org/10.1073/pnas.75.10.4673), *On positivity of pseudo-differential operators*; [Fefferman & Phong 1981](https://doi.org/10.1002/cpa.3160340302), *The uncertainty principle and sharp Gårding inequalities*


### Wodzicki Residue and Second-Order Laplace-Type Symbol Calculus

`PaperLib.Analysis.Pseudodifferential.WodzickiResidue` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Pseudodifferential/WodzickiResidue.lean) · 47 public theorems · 17 definitions · 1,470 lines

Flags: 2 formalization caveats

Spherical moment identities on unit spheres `S^{n-1} ⊆ ℝⁿ`, normal-coordinate symbol jets for second-order differential operators and Laplace-type operators on finite-dimensional complex vector bundles over closed Riemannian manifolds, Levi-Civita curvature bridges, and the Gilkey–Wodzicki residue trace formulas for `Wres(O L^{-m})` and `Wres(E L^{-m+1})`.

**Main declarations**

- Spherical moments: `WodzickiResidue.unitSphereArea`, `WodzickiResidue.unitSphereArea_zero`, `WodzickiResidue.unitSphereArea_pos`, `WodzickiResidue.unitSphereArea_two`, `WodzickiResidue.unitSphereArea_four`, `WodzickiResidue.unitSphereArea_six`, `WodzickiResidue.integral_sphere_coord_two`, `WodzickiResidue.integral_sphere_coord_four`.
- Normal-coordinate symbol jets & curvature bridge: `WodzickiResidue.SecondOrderSymbolJet`, `WodzickiResidue.LaplaceSymbolJet`, `WodzickiResidue.LaplaceSymbolJet.invPowerSubprincipal`, `WodzickiResidue.LaplaceSymbolJet.invPowerSubsubprincipalEven`, `WodzickiResidue.LaplaceSymbolJet.compResidueSymbol`, `WodzickiResidue.LaplaceSymbolJet.ofLeviCivita`, `WodzickiResidue.LaplaceSymbolJet.laplaceBeltramiJet`.
- Wodzicki residue & Gilkey–Wodzicki formulas: `WodzickiResidue.SecondOrderSymbolJet.IsContinuous`, `WodzickiResidue.LaplaceSymbolJet.IsContinuous`, `WodzickiResidue.wodzickiDensity`, `WodzickiResidue.wodzickiDensity_eq`, `WodzickiResidue.wodzickiDensity_integrable`, `WodzickiResidue.wodzickiResidue`, `WodzickiResidue.wodzickiResidue_of_finrank`, `WodzickiResidue.wodzickiResidue_eq_of_finrank`, `WodzickiResidue.wodzickiResidue_eq`, `WodzickiResidue.wodzickiResidue_zeroOrder_of_finrank`, `WodzickiResidue.wodzickiResidue_zeroOrder`, `WodzickiResidue.wodzickiDensity_sub_trace`, `WodzickiResidue.wodzickiResidue_sub_trace`.

**Literature-linked results**

- *theorem, close match* — Proves spherical fourth-moment trace reductions and the Gilkey-Wodzicki noncommutative residue trace formulas for Wres(O L^(-m)) and Wres(E L^(-m+1)). (47 declarations; Wodzicki 1984; Connes 1988; Seeley 1967)

**Sources**: [Scott 2010](https://doi.org/10.1093/acprof:oso/9780198568360.001.0001), *Traces and Determinants of Pseudodifferential Operators*; [Rosenberg 1997](https://doi.org/10.1017/cbo9780511623783), *The Laplacian on a Riemannian Manifold*; [Wodzicki 1984](https://doi.org/10.1007/bf01403095), *Local invariants of spectral asymmetry*; [Connes 1988](https://doi.org/10.1007/bf01218391), *The action functional in non-commutative geometry*; [Seeley 1967](https://doi.org/10.1090/pspum/010/0237943), *Complex powers of an elliptic operator*


