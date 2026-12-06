# Operator Ideal — AdditiveSNumber – PartialTraceSlicing

Area `PaperLib.Analysis.OperatorIdeal` of DeepMind's PaperLib: 151 modules, 4,414 public theorems, 798 definitions. This file is part 1 of 2 (94 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AdditiveSNumber` | 66 | Additive $s$-Number Sequences, Prefix Sums, and Quasi-Normed Banach Operator Ideals |
| `ArakiExpansional/Basic` | 45 | Spectral Unitary Groups and Araki's Dyson Simplex Expansional |
| `ArakiExpansional/FunctionalCalculus` | 28 | Laplace–Resolvent Identity and Araki's Perturbed Fourier Functional Calculus |
| `ArakiExpansional/TraceClass` | 25 | Schatten Factorization and Trace-Class Analyticity of Araki's Perturbed Calculus |
| `BennettSumming` | 6 | Bennett's Summing Theorems for Operators out of `ℓ_1` |
| `BilinearTrace` | 78 | Riesz Bilinear Operators and Hilbert–Schmidt Bilinear Traces |
| `BipartitePartialTrace` | 47 | Bipartite Trace-Class Partial-Trace Superoperators |
| `BipartiteTrace` | 49 | Trace-Class Partial Trace, Tensor Products, and Unitary Conjugation Continuity |
| `BirmanSolomyakSobolev/Cwikel` | 29 | Exact Hilbert–Schmidt Kernels, Bessel Multipliers, and Elementary Cwikel Bounds |
| `BirmanSolomyakSobolev/SobolevKernel` | 28 | Birman–Solomyak Sobolev-Kernel Singular-Value Bounds via Cube Fourier Series |
| `BirmanSolomyakSobolev/TailBound` | 5 | Abstract Birman–Solomyak Singular-Value Tail Bounds |
| `BorelHilbertSchmidt` | 69 | Strong Borel Measurability of Hilbert–Schmidt Operators and Weighted Enlargements |
| `BrislawnTrace` | 28 | Brislawn–Birman Box-Averaging Trace Formula for $L^2$ Integral Operators |
| `Calkin` | 15 | Hilbert Essential-Norm Identities and Calkin Simplicity |
| `CarlemanSeries` | 37 | Multilinear Hilbert–Schmidt Traces and the Carleman Series |
| `CompletelyDirichletForm` | 15 | Completely Dirichlet Forms and Completely Markovian Semigroups |
| `ComplexPowers` | 64 | Complex Powers of Positive Trace-Class Operators and Schatten Interpolation Norms |
| `DiagonalNuclear` | 17 | Nuclear Diagonal Operators Between Sequence Spaces (Tong's Theorem) |
| `DiagonalOperator` | 77 | Diagonal Sequence Operators on $\ell^p$ and $\ell^2$ Spaces |
| `DoubleOperatorIntegral/Basic` | 45 | Trace-Class Double Operator Integrals and Borel Schur Multipliers |
| `DoubleOperatorIntegral/CompactProductPvm` | 49 | Joint product projection-valued measure on compact spaces |
| `DoubleOperatorIntegral/HilbertSchmidt` | 61 | Hilbert–Schmidt Double Operator Integrals |
| `DoubleOperatorIntegral/ProductPvm` | 16 | Joint product projection-valued measure on standard Borel spaces |
| `EntanglementEntropy` | 41 | Schmidt Decomposition Numbers, Entanglement Entropy, and Approximate Ground-State Projections |
| `Factorable` | 35 | Pietsch Banach Operator Ideals and $p$-Factorable Operators |
| `FiniteRank` | 32 | Finite-Rank Operator Ideals, Biorthogonal Separation, Idempotent Span, and Primality |
| `GammaRadonifying` | 63 | $\gamma$-Radonifying and Iterated $\gamma$-Radonifying Operators |
| `GelfandBernstein/Basic` | 39 | Gelfand Numbers, Bernstein Numbers, and Algebraic $s$-Number Calculus |
| `GelfandBernstein/Duality` | 9 | Tikhomirov–Borsuk–Ulam Inequality, Adjoint Duality, and Hilbert-Space $s$-Number Collapse |
| `GelfandBernstein/FiniteSequenceWidths` | 25 | Gelfand Numbers Between Finite-Dimensional Sequence Spaces |
| `GelfandBernstein/GaussianComparison` | 8 | Gaussian Integration by Parts and Kahane–Gordon Interpolation |
| `GelfandBernstein/GaussianSection` | 1 | Gaussian Random Sections for High-Codimension $\ell_p^N / \ell_q^N$ Widths |
| `GelfandBernstein/GordonEscape` | 2 | Gordon's Escape Through a Mesh and Low $M^*$-Estimate for $\ell_p^N \to \ell_2^N$ |
| `GelfandBernstein/GordonMinMax` | 2 | Gordon's Finite Gaussian Min-Max Comparison Inequality |
| `GelfandBernstein/KolmogorovCalculus` | 17 | Kolmogorov-Number Calculus, Metric-Surjection Invariance, and Hilbert–Schmidt Spectral |
| `GelfandBernstein/Pietsch` | 8 | Pietsch's Approximation-to-Gelfand and Approximation-to-Kolmogorov Inequalities |
| `GelfandBernstein/QuasiLpLower` | 1 | Sharp Lower Bounds for Quasi-Banach Finite Sequence-Space Gelfand Widths |
| `GelfandBernstein/QuasiLpUpper` | 1 | Sharp Upper Bounds for Quasi-Banach Finite Sequence-Space Gelfand Widths |
| `GelfandBernstein/RademacherSection` | 2 | Rademacher Sections for High-Codimension $\ell_1^N / \ell_\infty^N$ Widths |
| `GelfandBernstein/Separation` | 14 | Three-Dimensional Banach-Space $s$-Number Separation |
| `GelfandBernstein/SequenceLowerBounds` | 3 | Lower Bounds for Finite-Dimensional Banach Sequence-Space Gelfand Numbers |
| `GelfandBernstein/SequenceUpperBounds` | 2 | Upper Bounds for Finite-Dimensional Banach Sequence-Space Gelfand Numbers |
| `GibbsState` | 82 | Faithful Density States, KMS Inner Product, and Gibbs States |
| `GrothendieckConstant` | 55 | Grothendieck's Inequality, the Real Grothendieck Constant, and Krivine Rounding |
| `GrothendieckOptima` | 42 | Discrete Sign Optimum and Hilbert-Space Relaxation for Real Matrices |
| `HilbertSchmidtAlgebra` | 39 | Hilbert–Schmidt Operator Hilbert Space and Banach Algebra Structure |
| `HilbertSchmidtBlock` | 24 | Hilbert–Schmidt Block Matrices and Matrix Amplifications |
| `HilbertSchmidtEquiv` | 45 | Hilbert–Schmidt Operator Ideal Bridges, Adjoint, Composition, and Tensor Isomorphism |
| `HilbertSchmidtTrace` | 41 | Hilbert–Schmidt Integral Isometry, Unitary Trace Invariance, Truncation, and Positive Trace |
| `HoffmanWielandtCompact` | 20 | Compact and Hilbert–Schmidt Hoffman–Wielandt Inequalities |
| `HomogeneousAsymptotics/AllOrderBounds` | 11 | All-Order Weak Schatten Bounds for Spatially Localized Fourier Multipliers |
| `HomogeneousAsymptotics/BandLimitedShell` | 2 | Band-Limited Convolution Kernels and Single-Shell Singular-Value Bounds |
| `HomogeneousAsymptotics/CubeWeyl` | 7 | Orthogonal Counting Additivity and Cube Weyl Asymptotics |
| `HomogeneousAsymptotics/GlobalWeyl` | 4 | Global Birman–Solomyak Weyl Asymptotics for Homogeneous Multipliers |
| `HomogeneousAsymptotics/IntegralBridge` | 6 | Homogeneous Integral Operators and Fourier-Multiplier Factorization |
| `HomogeneousAsymptotics/KernelExamples` | 16 | Weyl Asymptotics for Homogeneous Integral Operators, Power Kernels, and Bessel Multipliers |
| `HomogeneousAsymptotics/LocalizedBounds` | 56 | Weak Schatten Compactness, Operator Multipliers, and Localized Cube Fourier Bases |
| `HomogeneousAsymptotics/PeriodicModel` | 18 | Pseudolocality and Periodic Cube Operator Multipliers |
| `HomogeneousAsymptotics/PoissonCube` | 2 | Poisson Summation Cube Comparison for Homogeneous Pseudodifferential Multipliers |
| `HomogeneousAsymptotics/PowerSymbols` | 14 | Power and Gradient Homogeneous Principal Symbols and Spherical Beta Marginals |
| `HomogeneousAsymptotics/WeylPeriodic` | 2 | Periodic Collar Bounds and Exact Weyl Counting on Cubes |
| `HomogeneousFourier/Asymptotics` | 1 | Fourier Asymptotics of Smoothly Cut-Off Homogeneous Kernels |
| `HomogeneousFourier/Constants` | 17 | Distributional Fourier Constants and Sublevel Volumes for Homogeneous Kernels |
| `HomogeneousFourier/GradientAsymptotics` | 1 | Gradient Homogeneous Kernel Fourier Asymptotics |
| `HomogeneousFourier/PrincipalSymbol` | 14 | Principal Fourier Symbol of Homogeneous Kernels |
| `HomogeneousFourier/WeylCounting` | 10 | Weyl Lattice-Point Counting Asymptotics on $\mathbb{Z}^d$ |
| `IntegralKernel` | 61 | Compactness of Hilbert–Schmidt Operators and $L^2$ Integral Kernel Operators |
| `IntegralOperator` | 15 | $p$-Integral Linear Operators |
| `LiftingExtension` | 17 | Metric Lifting, Metric Extension, and $s$-Number Equalities |
| `LindbladSemigroup/Bimodule` | 42 | Trace-Class Bimodule Superoperators and Bochner Integration |
| `LindbladSemigroup/CompletelyPositive` | 56 | Trace-Class Density States, Completely Positive Maps, and Trace-Norm Contraction |
| `LindbladSemigroup/DysonPerturbation` | 16 | Truncated Dyson Perturbation Series and Propagator Replacement Bounds |
| `LindbladSemigroup/JumpSeries` | 9 | Countable Operator-Norm-Summable GKSL Jump Dissipator Series |
| `LindbladSemigroup/Propagator` | 36 | Bounded GKSL Generators and Non-Autonomous CPTP Propagators |
| `LindbladSemigroup/UnboundedCPTP` | 10 | Spectral Truncation Approximation and CPTP for Unbounded GKSL Semigroups |
| `LindbladSemigroup/UnboundedGenerator` | 14 | Generator Identification and Semigroup Laws for Unbounded GKSL Dynamics |
| `LindbladSemigroup/UnboundedLiouvillian` | 14 | Unbounded Hamiltonian Liouvillians, GKSL Generators, and Unitary Conjugation Semigroups |
| `LindbladSemigroup/UnboundedWitness` | 16 | Infinite-Dimensional Unbounded GKSL Witnesses and Hypothesis Sharpness on `ℓ²(ℕ, ℂ)` |
| `LindbladSemigroup/UnitaryTwirl` | 26 | Strongly Continuous Unitary Twirling Channels on Trace-Class Operators |
| `LipschitzIdeal` | 52 | Lipschitz Operator Ideals and Saadi Composition Ideals |
| `LipschitzMaximalIdeal` | 22 | Maximal Gauges, Regularity, and Ultrastability of Banach Lipschitz Ideals |
| `LipschitzPointwiseUltrastability` | 3 | Pointwise Lower Semicontinuity and Ultrastability of Maximal Lipschitz Ideals |
| `LipschitzSumming` | 39 | Lipschitz $p$-Summing, $p$-Factorable, and $p$-Integral Operators |
| `LpNuclearKernel` | 19 | Metric Approximation Property and Integral Kernel Representation of Nuclear Operators on `Lᵖ` |
| `LuftIdeal` | 54 | Luft's Characterization of Norm-Closed Two-Sided Ideals of $\mathcal{B}(H)$ |
| `MaureyStableSumming` | 2 | Grothendieck's Theorem on `ℓ_1(I)` and Maurey's `ℓ_∞ → ℓ_r` Summing Theorem |
| `MultilinearHilbertSchmidt` | 72 | Hilbert–Schmidt Operator Hilbert Space and Multilinear Hilbert–Schmidt Spaces |
| `MultilinearIdeal` | 57 | Ideals of Multilinear Operators, Homogeneous Polynomials, Hyper-Ideals, and Coherence |
| `NaorRegevOptimality` | 5 | Naor–Regev Optimality of Mixed Krivine Schemes and Grothendieck Lower Bounds |
| `NuclearTraceClass` | 39 | Isometric Nuclear–Trace-Class Equivalence and the Lidskii–Schmidt Canonical Trace |
| `OperatorDilation/PartialTrace` | 49 | Trace-Class Tensor Products and Partial Traces on Completed Hilbert Tensor Products |
| `OperatorPowers` | 53 | Positive Operator Resolvents, Diagonal Functional Calculus, and Hermitian Dilations |
| `PartialTrace` | 65 | Partial Trace, Hilbert–Schmidt Bipartite Representation, and Reduced Density Bounds |
| `PartialTraceSlicing` | 10 | Operator-Level Partial Trace Slicing on Trace-Class Bipartite Operators |

### Additive $s$-Number Sequences, Prefix Sums, and Quasi-Normed Banach Operator Ideals

`PaperLib.Analysis.OperatorIdeal.AdditiveSNumber` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/AdditiveSNumber.lean) · 66 public theorems · 15 definitions · 1,262 lines

This module develops additive $s$-number sequences in the sense of Pietsch, their finite prefix sums $K_k^{(s)}(T) = \sum_{j < k} s_j(T)$, and universe-polymorphic quasi-normed Banach operator ideals under standard Lean axioms.

**Main declarations**

- `LinearMap.rank_smulRight_le_one`, `ContinuousLinearMap.rank_smulRight_le_one`: rank at most one for rank-one linear and continuous linear maps.
- `OperatorIdeal.IsAdditiveSNumberSequence`, `OperatorIdeal.IsAdditiveSNumberSequence.of_add_index_le`, `OperatorIdeal.isAdditiveSNumberSequence_approximation`, `OperatorIdeal.isAdditiveSNumberSequence_kolmogorov`, `OperatorIdeal.isAdditiveSNumberSequence_gelfand`: additive $s$-number sequences and their classical instances.
- `OperatorIdeal.sNumberPrefixSum`, `OperatorIdeal.sNumberPrefixSum_add_le`, `OperatorIdeal.sNumberPrefixSum_smulRight`, `OperatorIdeal.abs_sNumberPrefixSum_sub_le`: prefix sums of $s$-numbers, factor-$2$ subadditivity, and rank-one evaluation.
- `OperatorIdeal.BanachOperatorIdeal`, `OperatorIdeal.IsClosedBanachIdeal`, `OperatorIdeal.BanachOperatorIdeal.finiteRank_mem`, `OperatorIdeal.IsClosedBanachIdeal.completeSpace_submodule`, `OperatorIdeal.BanachIdealQuasiNorm`, `OperatorIdeal.BanachIdealQuasiNorm.norm_le_of_mem`, `OperatorIdeal.IsCompleteBanachIdeal`: Banach operator ideals, quasi-norms, completeness, and Pietsch's automatic norm domination.
- `OperatorIdeal.boundedOperatorIdeal`, `OperatorIdeal.operatorNormQuasiNorm`, `OperatorIdeal.prefixSumQuasiNorm`, `OperatorIdeal.approximableOperatorIdeal`, `OperatorIdeal.sNumberPrefixSum_id_euclidFinTwo`, `OperatorIdeal.exists_sNumberPrefixSum_add_gt_add_piLpFinTwo`, `OperatorIdeal.exists_prefixSumQuasiNorm_add_gt_add`: concrete witnesses and strict quasi-triangle separation.

**Sources**: [Defant & Floret 1993](https://doi.org/10.1016/s0304-0208(08)x7019-7), *Tensor Norms and Operator Ideals*; [Diestel, Jarchow & Tonge 1995](https://doi.org/10.1017/cbo9780511526138), *Absolutely Summing Operators*; [Carl & Stephani 1990](https://doi.org/10.1017/cbo9780511897467), *Entropy, Compactness and the Approximation of Operators*; [Gohberg & Kreĭn 1969](https://doi.org/10.1090/mmono/018), *Introduction to the Theory of Linear Nonselfadjoint Operators in Hilbert Space*


### Spectral Unitary Groups and Araki's Dyson Simplex Expansional

`PaperLib.Analysis.OperatorIdeal.ArakiExpansional.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/ArakiExpansional/Basic.lean) · 45 public theorems · 7 definitions · 1,176 lines

This module constructs the one-parameter spectral unitary group `LinearPMap.expUnitary` (`e^{i t D}`) of an unbounded self-adjoint operator `D` on a complex Hilbert space `H` together with Araki's time-ordered Dyson simplex terms `LinearPMap.arakiExpansionalTerm` and norm-convergent Dyson expansional `LinearPMap.arakiExpansional` (`e^{i ξ (D + t R)}`) for bounded, not necessarily self-adjoint or normal perturbations `R : H →L[ℂ] H`.

**Main declarations**

- `LinearPMap.expUnitarySymbol`, `LinearPMap.expUnitary`: bounded Borel symbol `r ↦ exp(i t r)` and spectral unitary group `e^{i t D} : H →L[ℂ] H` of a self-adjoint operator `D`.
- `LinearPMap.expUnitary_zero`, `LinearPMap.expUnitary_add`, `LinearPMap.adjoint_expUnitary`, `LinearPMap.norm_expUnitary_apply`, `LinearPMap.norm_expUnitary_le_one`, `LinearPMap.continuous_expUnitary_apply`, `LinearPMap.continuous_expUnitary_prod`, `LinearPMap.expUnitary_apply_of_apply_eq_smul`: algebraic, isometric, strong/joint continuity, and eigenvector properties of `e^{i t D}`.
- `LinearPMap.dysonChain`, `LinearPMap.simplexWeights`, `LinearPMap.simplexWeights_simplexMapAmbient`, `LinearPMap.arakiExpansionalTerm`: time-ordered Dyson operator chains, simplex barycentric weights, and the `n`-th Dyson simplex operator `E_n(D, R; ξ) : H →L[ℂ] H`.
- `LinearPMap.norm_arakiExpansionalTerm_le`, `LinearPMap.continuous_arakiExpansionalTerm_apply`, `LinearPMap.arakiExpansionalTerm_succ_eq_integral_Icc`, `LinearPMap.arakiExpansionalTerm_succ_eq_intervalIntegral`: factorial operator-norm bound, strong continuity, and Volterra step recurrences for `E_n(D, R; ξ)`.
- `LinearPMap.arakiExpansional`, `LinearPMap.summable_norm_arakiExpansionalTerm`, `LinearPMap.summable_arakiExpansionalTerm`, `LinearPMap.hasSum_arakiExpansionalTerm`, `LinearPMap.arakiExpansional_apply`, `LinearPMap.norm_arakiExpansional_le`, `LinearPMap.continuous_arakiExpansional_apply`: Araki's Dyson expansional `ℰ(D, R; t, ξ)`, absolute operator-norm convergence, exponential norm bound `exp(|t| |ξ| ‖R‖)`, and strong continuity.
- `LinearPMap.arakiExpansional_eq_add_intervalIntegral`, `LinearPMap.arakiExpansional_add`: Duhamel Volterra integral equation and cocycle semigroup law.

**Literature-linked results**

- *theorem, related* — Theorems proved under standard Lean axioms in Spectral Unitary Groups and Araki's Dyson Simplex Expansional. (25 declarations; Araki 1973; Potapov & Sukochev 2011)
- *theorem, related* — Theorems proved under standard Lean axioms in Spectral Unitary Groups and Araki's Dyson Simplex Expansional. (20 declarations; Araki 1973; Potapov & Sukochev 2011)

**Sources**: [Bratteli & Robinson 1997](https://doi.org/10.1007/978-3-662-03444-6), *Operator Algebras and Quantum Statistical Mechanics*; [Simon 2010](https://doi.org/10.1090/surv/120), *Trace Ideals and Their Applications*; [Araki 1973](https://doi.org/10.24033/asens.1243), *Expansional in banach algebras*; [Potapov & Sukochev 2011](https://doi.org/10.1007/s11511-012-0072-8), *Operator-Lipschitz functions in Schatten–von Neumann classes*


### Laplace–Resolvent Identity and Araki's Perturbed Fourier Functional Calculus

`PaperLib.Analysis.OperatorIdeal.ArakiExpansional.FunctionalCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/ArakiExpansional/FunctionalCalculus.lean) · 28 public theorems · 6 definitions · 1,062 lines

Flags: 2 formalization caveats

Building on the spectral unitary group `LinearPMap.expUnitary` and Dyson simplex expansional `LinearPMap.arakiExpansional` from `PaperLib.Analysis.OperatorIdeal.ArakiExpansional.Basic`, this module establishes the Laplace–resolvent representation of the perturbed expansional and constructs the analytic Fourier functional calculus `LinearPMap.arakiFuncCalc` (`f(D + t R)`) for an unbounded self-adjoint operator `D` on a complex Hilbert space `H` perturbed by a bounded, not necessarily self-adjoint or normal operator `R : H →L[ℂ] H`.

**Main declarations**

- `LinearPMap.laplace_expUnitary_neg`, `LinearPMap.laplace_arakiExpansionalTerm_neg`, `LinearPMap.laplace_arakiExpansional_neg`: half-line Laplace transform identities expressing the unperturbed resolvent and Neumann-perturbed resolvent via negative-time Dyson expansionals.
- `LinearPMap.IsArakiAdmissible`, `LinearPMap.isArakiAdmissible_iff`, `LinearPMap.IsArakiAdmissible.integrable_mul_exp`: Fourier representation predicate with factorial `L¹` moment growth `∫ |fHat ξ| |ξ|^n ≤ C^(n+1) n!` and exponential moment integrability.
- `LinearPMap.arakiFuncCalcTerm`, `LinearPMap.norm_arakiFuncCalcTerm_le`: `n`-th Taylor operator coefficient of the perturbed functional calculus and its operator-norm bound `C^(n+1) ‖R‖^n`.
- `LinearPMap.arakiFuncCalc`, `LinearPMap.arakiFuncCalc_congr_ae`, `LinearPMap.norm_arakiFuncCalc_le`, `LinearPMap.summable_norm_arakiFuncCalcTerm`, `LinearPMap.hasSum_arakiFuncCalcTerm`, `LinearPMap.arakiFuncCalc_eq_tsum`, `LinearPMap.arakiFuncCalc_zero_apply_of_apply_eq_smul`: perturbed Araki functional calculus `f(D + t R)`, operator-norm bound `C / (1 - |t| C ‖R‖)`, norm-convergent perturbation series, and unperturbed eigenvector evaluation.
- `LinearPMap.arakiGaussianWeight`, `LinearPMap.isArakiAdmissible_gaussian`, `LinearPMap.not_isArakiAdmissible_cauchyWeight`: concrete Gaussian witness and Cauchy moment-divergence counterexample.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Laplace–Resolvent Identity and Araki's Perturbed Fourier Functional Calculus. (25 declarations; Araki 1973; Potapov & Sukochev 2011)
- *theorem, close match* — Theorems proved under standard Lean axioms in Laplace–Resolvent Identity and Araki's Perturbed Fourier Functional Calculus. (3 declarations; Araki 1973; Potapov & Sukochev 2011)

**Sources**: [Bratteli & Robinson 1997](https://doi.org/10.1007/978-3-662-03444-6), *Operator Algebras and Quantum Statistical Mechanics*; [Simon 2010](https://doi.org/10.1090/surv/120), *Trace Ideals and Their Applications*; [Araki 1973](https://doi.org/10.24033/asens.1243), *Expansional in banach algebras*; [Potapov & Sukochev 2011](https://doi.org/10.1007/s11511-012-0072-8), *Operator-Lipschitz functions in Schatten–von Neumann classes*


### Schatten Factorization and Trace-Class Analyticity of Araki's Perturbed Calculus

`PaperLib.Analysis.OperatorIdeal.ArakiExpansional.TraceClass` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/ArakiExpansional/TraceClass.lean) · 25 public theorems · 3 definitions · 1,187 lines

This module introduces the smooth spectral-action class `LinearPMap.IsArakiSmoothClass` ($\mathcal{E}^s$), proves normal resolvent Schatten factorization, establishes exact resolvent factorization of `LinearPMap.arakiFuncCalc`, and derives trace-class convergence, real analyticity, smoothness, and exact Taylor trace derivatives for $s$-summable self-adjoint operators under bounded, not necessarily self-adjoint perturbations.

**Main declarations**

- `LinearPMap.IsArakiSmoothClass`, `LinearPMap.IsResolventTraceClass`: smooth class $\mathcal{E}^s$ and $s$-summability.
- `LinearPMap.isStarNormal_resolvent`, `LinearPMap.singularValue_pow_of_isStarNormal`, `LinearPMap.mem_schatten_of_pow_mem_traceClass`, `LinearPMap.nuclearENorm_listProd_comp_le_of_pow_mem_traceClass`, `LinearPMap.finiteDimensional_of_one_mem_traceClass`: normal resolvent Schatten bounds.
- `LinearPMap.arakiFuncCalc_step_resolvent`, `LinearPMap.arakiFuncCalc_eq_comp_resolvent_pow`, `LinearPMap.arakiFuncCalc_mem_traceClass`, `LinearPMap.arakiFuncCalcTerm_mem_traceClass`, `LinearPMap.hasSum_traceClass_arakiFuncCalcTerm`, `LinearPMap.hasSum_operatorTrace_arakiFuncCalcTerm`, `LinearPMap.analyticAt_operatorTrace_arakiFuncCalc`, `LinearPMap.contDiffAt_operatorTrace_arakiFuncCalc`, `LinearPMap.iteratedDeriv_operatorTrace_arakiFuncCalc_zero`: resolvent factorization, trace-class analyticity, and Taylor derivative formula.
- `LinearPMap.isArakiSmoothClass_zero_gaussian`, `LinearPMap.not_isArakiSmoothClass_cauchyWeight`: Gaussian $\mathcal{E}^0$ witness and Cauchy $\mathcal{E}^s$ moment-divergence counterexample.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Schatten Factorization and Trace-Class Analyticity of Araki's Perturbed Calculus. (25 declarations; Araki 1973; Potapov & Sukochev 2011)

**Sources**: [Bratteli & Robinson 1997](https://doi.org/10.1007/978-3-662-03444-6), *Operator Algebras and Quantum Statistical Mechanics*; [Simon 2010](https://doi.org/10.1090/surv/120), *Trace Ideals and Their Applications*; [Araki 1973](https://doi.org/10.24033/asens.1243), *Expansional in banach algebras*; [Potapov & Sukochev 2011](https://doi.org/10.1007/s11511-012-0072-8), *Operator-Lipschitz functions in Schatten–von Neumann classes*


### Bennett's Summing Theorems for Operators out of `ℓ_1`

`PaperLib.Analysis.OperatorIdeal.BennettSumming` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/BennettSumming.lean) · 6 public theorems · 0 definitions · 526 lines

standard Lean axioms `(q, p)`-summability theorems for bounded linear operators `ℓ_1(I, 𝕜) → Y` and `ℓ_1(I, 𝕜) → ℓ_p(J, 𝕜)` (Bennett 1977, Proposition 5.2(i) and (iv)):

1. **Cotype `2` of `ℓ_1(I, 𝕜)`**: every bounded linear operator `ℓ_1(I, 𝕜) → Y` into any seminormed space over `ℝ` or `ℂ` is `(2, 1)`-summing (`lp.isQPSumming_two_one_any`).
2. **Bennett's Proposition 5.2(i)**: for `2 ≤ p < ∞` and arbitrary index types `I, J`, every bounded operator `T : ℓ_1(I, 𝕜) → ℓ_p(J, 𝕜)` has `(2p/(2+p), 1)`-summing and `(p, 2)`-summing gauges bounded by `16 * ‖T‖` (`lp.qpSummingENorm_two_mul_div_add_one_le`, `lp.qpSummingENorm_self_two_le`), and in particular is `(2p/(2+p), 1)`-summing (`lp.isQPSumming_two_mul_div_add_one`) and `(p, 2)`-summing (`lp.isQPSumming_self_two`), via Grothendieck's theorem (`lp.summingENorm_one_to_innerProductSpace`) combined with diagonal factorization `ℓ_p(F) → ℓ_2(F)`.
3. **Bennett's Proposition 5.2(iv)**: for `2 ≤ r < p < ∞` and `p ≤ q`, every bounded operator `T : ℓ_1(I, 𝕜) → ℓ_p(J, 𝕜)` is `(q, r)`-summing (`lp.isQPSumming_of_two_le_of_lt_of_le`), deduced by finite-dimensional duality from Maurey's `ℓ_∞(F) → ℓ_r(G)` `p`-summing theorem (`ContinuousLinearMap.exists_summingENorm_piLp_top_le`).

**Main declarations**

- `lp.isQPSumming_two_one_any`.
- `lp.qpSummingENorm_two_mul_div_add_one_le`, `lp.isQPSumming_two_mul_div_add_one`.
- `lp.qpSummingENorm_self_two_le`, `lp.isQPSumming_self_two`.
- `lp.isQPSumming_of_two_le_of_lt_of_le`.

**Sources**: [Diestel, Jarchow & Tonge 1995](https://doi.org/10.1017/cbo9780511526138), *Absolutely Summing Operators*; [Bennett 1977](https://doi.org/10.1215/s0012-7094-77-04426-x), *Schur multipliers*; [Kwapień 1968](https://doi.org/10.4064/sm-29-3-327-337), *Some remarks on (p,q)-absolutely summing operators in lp-spaces*; [Lindenstrauss & Pełczyński 1968](https://doi.org/10.4064/sm-29-3-275-326), *Absolutely summing operators in Lp-spaces and their applications*


### Riesz Bilinear Operators and Hilbert–Schmidt Bilinear Traces

`PaperLib.Analysis.OperatorIdeal.BilinearTrace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/BilinearTrace.lean) · 78 public theorems · 6 definitions · 876 lines

Develops the canonical Riesz linear isometric equivalence `InnerProductSpace.bilinToOperator` between bounded real bilinear forms `H →L[ℝ] H →L[ℝ] ℝ` and bounded linear endomorphisms `H →L[ℝ] H` on a complete real Hilbert space `H`, the Fréchet gradient vector `ContDiff.gradVec` and Fréchet Hessian operator `ContDiff.hessianOp`, Hilbert-basis bilinear and quadratic trace pairings `ContinuousLinearMap.bilinearTrace` and `ContinuousLinearMap.quadraticTrace` along Hilbert–Schmidt operators, exact bridges to `ContinuousLinearMap.hilbertSchmidtInner` and `ContinuousLinearMap.operatorTrace`, Meise–Vogt bimodule factorization and symmetric difference estimates, and concrete witnesses on `EuclideanSpace ℝ (Fin 2)`.

**Main declarations**

- `InnerProductSpace.bilinToOperator`, `InnerProductSpace.inner_bilinToOperator_left`, `InnerProductSpace.inner_bilinToOperator_right`, `InnerProductSpace.bilinToOperator_symm_apply`, `InnerProductSpace.norm_bilinToOperator`, `InnerProductSpace.adjoint_bilinToOperator`, `InnerProductSpace.isSelfAdjoint_bilinToOperator_iff`: Riesz linear isometric equivalence between bounded bilinear forms and bounded operators, with inner-product, norm, adjoint, and symmetry characterizations.
- `ContDiff.gradVec`, `ContDiff.hessianOp`, `ContDiff.inner_gradVec_left`, `ContDiff.inner_hessianOp_left`, `ContDiff.norm_gradVec`, `ContDiff.norm_hessianOp`, `ContDiffAt.isSelfAdjoint_hessianOp`, `ContDiff.gradVec_half_inner_self_of_isSelfAdjoint`, `ContDiff.hessianOp_half_inner_self_of_isSelfAdjoint`: Fréchet gradient vector and Hessian operator, norm equalities, linearity, self-adjointness at `C²` points, and quadratic evaluation.
- `ContinuousLinearMap.bilinearTrace`, `ContinuousLinearMap.quadraticTrace`, `ContinuousLinearMap.bilinearTrace_eq_quadraticTrace`, `ContinuousLinearMap.quadraticTrace_eq_hilbertSchmidtInner`, `ContinuousLinearMap.quadraticTrace_eq_of_hilbertBasis`, `ContinuousLinearMap.bilinearTrace_eq_of_hilbertBasis`, `ContinuousLinearMap.IsHilbertSchmidt.adjoint_comp_comp_mem_traceClass`, `ContinuousLinearMap.quadraticTrace_eq_operatorTrace`, `ContinuousLinearMap.quadraticTrace_self_eq_operatorTrace`, `ContinuousLinearMap.abs_quadraticTrace_le`, `ContinuousLinearMap.abs_bilinearTrace_le`: Hilbert-basis trace pairings, basis independence, trace-class bridge, and Cauchy–Schwarz bounds.
- `ContinuousLinearMap.quadraticTrace_adjoint_comp_left`, `ContinuousLinearMap.quadraticTrace_comp_right`, `ContinuousLinearMap.abs_quadraticTrace_comp_le`, `ContinuousLinearMap.quadraticTrace_self_sub_self`, `ContinuousLinearMap.bilinearTrace_self_sub_self`, `ContinuousLinearMap.abs_quadraticTrace_self_sub_self_le`, `ContinuousLinearMap.quadraticTrace_self_sub_self_eq_adjoint_comp_right`, `ContinuousLinearMap.quadraticTrace_self_sub_self_eq_comp_left`, `ContinuousLinearMap.quadraticTrace_self_sub_self_of_sub_eq_comp`, `ContinuousLinearMap.abs_quadraticTrace_self_sub_self_le_of_sub_eq_comp`: Meise–Vogt bimodule operator shifts, factorized Hilbert–Schmidt bounds, and symmetric trace difference estimates.
- `ContDiff.hessianOp_half_inner_self_euclid_two`, `ContinuousLinearMap.quadraticTrace_diag_euclid_two`, `InnerProductSpace.exists_not_isSelfAdjoint_bilinToOperator_fin_two`: concrete witnesses on `EuclideanSpace ℝ (Fin 2)`.

**Sources**: [Simon 2010](https://doi.org/10.1090/surv/120), *Trace Ideals and Their Applications*; [Halmos 1982](https://doi.org/10.1007/978-1-4684-9330-6), *A Hilbert Space Problem Book*; [Defant & Floret 1993](https://doi.org/10.1016/s0304-0208(08)x7019-7), *Tensor Norms and Operator Ideals*; [Pełczyński 1967](https://doi.org/10.4064/sm-28-3-355-360), *A characterization of Hilbert-Schmidt operators*; [Grothendieck 1955](https://doi.org/10.1090/memo/0016), *Produits tensoriels topologiques et espaces nucléaires*


### Bipartite Trace-Class Partial-Trace Superoperators

`PaperLib.Analysis.OperatorIdeal.BipartitePartialTrace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/BipartitePartialTrace.lean) · 47 public theorems · 11 definitions · 852 lines

This module constructs the bipartite trace-class flip `PaperLib.HilbertTensor.commTraceClassLIE` and the right and left Schrödinger-picture partial-trace superoperators `PaperLib.HilbertTensor.partialTraceRightCLM` ($\mathrm{Tr}_{H_2}$) and `PaperLib.HilbertTensor.partialTraceLeftCLM` ($\mathrm{Tr}_{H_1}$) on `PaperLib.OperatorIdeal.TraceClassEnd (HilbertTensor ℂ H₁ H₂)` for universe-polymorphic complete complex Hilbert spaces `H₁` and `H₂`, under standard Lean axioms.

**Main declarations**

- `PaperLib.HilbertTensor.commTraceClassLIE`: linear isometric flip on bipartite trace-class endomorphisms.
- `PaperLib.HilbertTensor.partialTraceRightCLM`, `PaperLib.HilbertTensor.partialTraceLeftCLM`: contractive partial-trace superoperators with expectation duality, positivity, and Kraus pull-through laws.

**Sources**: [Simon 2010](https://doi.org/10.1090/surv/120), *Trace Ideals and Their Applications*; [Reed & Simon 1972](https://doi.org/10.1016/b978-0-12-585001-8.x5001-6), *Methods of Modern Mathematical Physics*; [Paulsen 2003](https://doi.org/10.1017/cbo9780511546631), *Completely Bounded Maps and Operator Algebras*; [Grothendieck 1955](https://doi.org/10.1090/memo/0016), *Produits tensoriels topologiques et espaces nucléaires*


### Trace-Class Partial Trace, Tensor Products, and Unitary Conjugation Continuity

`PaperLib.Analysis.OperatorIdeal.BipartiteTrace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/BipartiteTrace.lean) · 49 public theorems · 12 definitions · 1,435 lines

This module develops the Banach-space calculus of bipartite trace-class operators on the completed Hilbert tensor product `UniformSpace.Completion (H₁ ⊗[ℂ] H₂)` of arbitrary complete complex Hilbert spaces `H₁` and `H₂` without finite-dimensionality or separability assumptions, together with strong continuity of unitary conjugation on `TraceClassEnd H`.

**Main declarations**

- `PaperLib.ContinuousLinearMap.norm_toContinuousLinearMap_le_traceClassEnd`, `PaperLib.ContinuousLinearMap.norm_toContinuousLinearMap_le_one_of_isDensityState`, `PaperLib.ContinuousLinearMap.exists_orthonormal_hasSum_traceClassRankOne`: operator-norm domination by the trace norm and trace-norm convergent Schmidt rank-one expansion in `PaperLib.OperatorIdeal.TraceClassEnd H`.
- `PaperLib.ContinuousLinearMap.unitaryConjCLM_traceClassRankOne`, `PaperLib.ContinuousLinearMap.continuous_unitaryConjCLM_apply`, `PaperLib.ContinuousLinearMap.unitaryGroupCLM`, `PaperLib.ContinuousLinearMap.continuous_unitaryConjCLM_stronglyContinuousGroup`, `PaperLib.ContinuousLinearMap.continuous_unitaryConjCLM_stronglyContinuousGroup_neg`: strong trace-norm continuity of unitary conjugation along strongly continuous unitary families and unitary `C₀`-groups.
- `PaperLib.ContinuousLinearMap.traceClassPartialTraceSnd`, `PaperLib.ContinuousLinearMap.traceClassCompletionComm`, `PaperLib.ContinuousLinearMap.traceClassPartialTraceFst`: basis-independent bounded linear partial traces on `PaperLib.OperatorIdeal.TraceClassEnd (UniformSpace.Completion (H₁ ⊗[ℂ] H₂))`, characterized uniquely by expectation duality, contracting the trace norm, and preserving canonical trace, positivity, and density states.
- `PaperLib.ContinuousLinearMap.traceClassTensorProduct`, `PaperLib.ContinuousLinearMap.traceClassPartialTraceSnd_traceClassTensorProduct`, `PaperLib.ContinuousLinearMap.traceClassPartialTraceFst_traceClassTensorProduct`, `PaperLib.ContinuousLinearMap.isDensityState_traceClassTensorProduct`: trace-class tensor product bilinear map and partial-trace reduction on factorized operators.

**Sources**: [Simon 2010](https://doi.org/10.1090/surv/120), *Trace Ideals and Their Applications*; [Ryan 2002](https://doi.org/10.1007/978-1-4471-3903-4), *Introduction to Tensor Products of Banach Spaces*; [Grothendieck 1955](https://doi.org/10.1090/memo/0016), *Produits tensoriels topologiques et espaces nucléaires*; [Paulsen 2003](https://doi.org/10.1017/cbo9780511546631), *Completely Bounded Maps and Operator Algebras*


### Exact Hilbert–Schmidt Kernels, Bessel Multipliers, and Elementary Cwikel Bounds

`PaperLib.Analysis.OperatorIdeal.BirmanSolomyakSobolev.Cwikel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/BirmanSolomyakSobolev/Cwikel.lean) · 29 public theorems · 5 definitions · 664 lines

Flags: 1 formalization caveat

Exact Hilbert–Schmidt norms for $L^2$-kernel integral operators and spatially localized Fourier multipliers, together with the elementary frequency-splitting Cwikel weak-Schatten singular-value bounds for homogeneous-decay and Bessel symbols on finite-dimensional Euclidean spaces.

**Main declarations**

- `MeasureTheory.hilbertSchmidtEnergy_hilbertSchmidtIntegralCLM_eq_of_sigmaFinite`, `MeasureTheory.hilbertSchmidtNorm_hilbertSchmidtIntegralCLM_eq_of_sigmaFinite`: exact Hilbert–Schmidt energy and norm $\|\mathcal{T}_K\|_{\mathrm{HS}} = \|K\|_{L^2(\mu \otimes \nu)}$ of $L^2$-kernel integral operators.
- `MeasureTheory.Lp.indicatorMulCLM`: spatial multiplication operator $\mathbf{1}_S$ on $L^2(\mu, F)$.
- `MeasureTheory.Lp.besselSymbol`, `MeasureTheory.Lp.besselMultiplierCLM`: the Bessel symbol $\langle \xi \rangle^{-s} = (1 + \|\xi\|^2)^{-s/2} \in L^\infty(E)$ and multiplier $\langle D \rangle^{-s}$.
- `MeasureTheory.Lp.hilbertSchmidtEnergy_indicatorMulCLM_comp_fourierMultiplierCLM`, `MeasureTheory.Lp.sq_hilbertSchmidtNorm_indicatorMulCLM_comp_fourierMultiplierCLM`: Plancherel– Hilbert–Schmidt identity $\|\mathbf{1}_S \circ T_m\|_{\mathrm{HS}}^2 = \mathrm{vol}(S) \int_E \|m(\xi)\|^2\,d\xi$.
- `MeasureTheory.Lp.cwikelConstant`, `MeasureTheory.Lp.mul_singularValue_indicatorMulCLM_comp_fourierMultiplierCLM_le`, `MeasureTheory.Lp.mul_singularValue_indicatorMulCLM_comp_besselMultiplierCLM_le`, `MeasureTheory.Lp.mul_singularValue_indicatorMulCLM_comp_fourierMultiplierCLM_le_of_compl_ball`: elementary Cwikel singular-value bounds for homogeneous-decay, Bessel, and asymptotically decaying symbols.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Exact Hilbert–Schmidt Kernels, Bessel Multipliers, and Elementary Cwikel Bounds. (25 declarations; Cwikel 1977; Birman & Solomyak 1977; Frank 2014)
- *theorem, close match* — Theorems proved under standard Lean axioms in Exact Hilbert–Schmidt Kernels, Bessel Multipliers, and Elementary Cwikel Bounds. (4 declarations; Cwikel 1977; Birman & Solomyak 1977; Frank 2014)

**Sources**: [Simon 2010](https://doi.org/10.1090/surv/120), *Trace Ideals and Their Applications*; [Birman & Solomjak 1987](https://doi.org/10.1007/978-94-009-4586-9), *Spectral Theory of Self-Adjoint Operators in Hilbert Space*; [Cwikel 1977](https://doi.org/10.2307/1971160), *Weak Type Estimates for Singular Values and the Number of Bound States of Schrodinger Operators*; [Birman & Solomyak 1977](https://doi.org/10.1070/rm1977v032n01abeh001592), *Estimates of Singular Numbers of Integral Operators*; [Frank 2014](https://doi.org/10.4171/jst/59), *Cwikel's theorem and the CLR inequality*


### Birman–Solomyak Sobolev-Kernel Singular-Value Bounds via Cube Fourier Series

`PaperLib.Analysis.OperatorIdeal.BirmanSolomyakSobolev.SobolevKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/BirmanSolomyakSobolev/SobolevKernel.lean) · 28 public theorems · 7 definitions · 1,310 lines

Quantitative finite-rank approximation and singular-value decay bounds for $L^2$-kernel integral operators $\mathcal{T}_K \circ M_a$ on $L^2(\mathbb{R}^d) \to L^2(X, \mu)$, where the spatial slices $K(\omega, \cdot)$ belong to $C^l$ with compact support in $(-L, L)^d$ and square-integrable coordinate derivatives $\partial_{x_j}^l K \in L^2(\mu \otimes \mathrm{vol})$.

**Main declarations**

- `MeasureTheory.euclideanCube`, `MeasureTheory.volume_euclideanCube`: closed coordinate cube $Q_{c, L} = \{x \in \mathbb{R}^d \mid \forall i,\, |x_i - c_i| \le L / 2\}$ and its volume.
- `MeasureTheory.torusCutoff1D`, `MeasureTheory.torusCubeCutoffSchwartz`: smooth bump cutoff on `euclideanCube 0 (1 / 2)` supported inside `euclideanCube 0 (3 / 4)`.
- `MeasureTheory.openCube`, `MeasureTheory.volume_openCube`: open coordinate cube $(-L, L)^d \subseteq \mathbb{R}^d$.
- `MeasureTheory.cubeFourierMode`, `MeasureTheory.orthonormal_cubeFourierMode`: orthonormal Fourier basis $e_{L, k}(x) = (2L)^{-d/2} \exp(\pi i L^{-1} \sum_j k_j x_j)$ on $(-L, L)^d$.
- `MeasureTheory.latticeBox`, `MeasureTheory.card_latticeBox`: finite frequency box $[-R, R]^d \cap \mathbb{Z}^d$ of cardinality $(2R + 1)^d$.
- `MeasureTheory.exists_finiteRank_sub_hilbertSchmidt_eq_tail`: Fourier-truncation rank-$\le (2R + 1)^d$ approximation with exact tail energy and Sobolev derivative bound $(L / (\pi (R + 1)))^{2l} \sum_{j=1}^d \|\partial_{x_j}^l K\|_{L^2}^2$.
- `MeasureTheory.singularValue_hilbertSchmidtIntegralCLM_comp_mul_le_of_sobolev`: full Birman– Solomyak Sobolev-kernel singular-value bound $s_n(\mathcal{T}_K \circ M_a) \le 2^{1/2 + l/d} (4L/\pi)^l \|a\|_\infty M (n + 1)^{-(1/2 + l/d)}$.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Birman–Solomyak Sobolev-Kernel Singular-Value Bounds via Cube Fourier Series. (25 declarations; Cwikel 1977; Birman & Solomyak 1977; Frank 2014)
- *theorem, close match* — Theorems proved under standard Lean axioms in Birman–Solomyak Sobolev-Kernel Singular-Value Bounds via Cube Fourier Series. (3 declarations; Cwikel 1977; Birman & Solomyak 1977; Frank 2014)

**Sources**: [Simon 2010](https://doi.org/10.1090/surv/120), *Trace Ideals and Their Applications*; [Birman & Solomjak 1987](https://doi.org/10.1007/978-94-009-4586-9), *Spectral Theory of Self-Adjoint Operators in Hilbert Space*; [Cwikel 1977](https://doi.org/10.2307/1971160), *Weak Type Estimates for Singular Values and the Number of Bound States of Schrodinger Operators*; [Birman & Solomyak 1977](https://doi.org/10.1070/rm1977v032n01abeh001592), *Estimates of Singular Numbers of Integral Operators*; [Frank 2014](https://doi.org/10.4171/jst/59), *Cwikel's theorem and the CLR inequality*


### Abstract Birman–Solomyak Singular-Value Tail Bounds

`PaperLib.Analysis.OperatorIdeal.BirmanSolomyakSobolev.TailBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/BirmanSolomyakSobolev/TailBound.lean) · 5 public theorems · 0 definitions · 457 lines

Abstract finite-rank Hilbert–Schmidt tail criteria converting polynomial or dyadic-summable finite-rank approximation errors into pointwise weak-$\ell^p$ singular-value decay, weighted $\ell^2$ singular-value summability, and little-$o$ decay for antitone sequences.

**Main declarations**

- `ContinuousLinearMap.singularValue_le_hilbertSchmidtNorm_div_sqrt`: Chebyshev bound $s_n(T) \le \|T\|_{\mathrm{HS}} / \sqrt{n + 1}$.
- `ContinuousLinearMap.singularValue_le_of_rank_pow_hilbertSchmidt_tail`: pointwise polynomial singular-value bound $(n + 1)^{-(1/2 + \beta / d)}$ from rank-$\le (2N + 1)^d$ approximants for $N \ge 1$.
- `ContinuousLinearMap.singularValue_le_of_rank_pow_hilbertSchmidt_tail_of_pos`: homogeneous singular-value bound for $n \ge 1$ when the $N = 0$ rank-$1$ approximant is included.
- `ContinuousLinearMap.summable_rpow_mul_singularValue_sq_of_dyadic_hilbertSchmidt`: weighted $\ell^2$ summability $\sum_k (k + 1)^{2\beta/d} s_k(T)^2 < \infty$ from dyadic tail errors.
- `ContinuousLinearMap.tendsto_rpow_mul_antitone_zero_of_summable_sq`: little-$o$ decay $(k + 1)^{1/2 + \gamma / 2} s_k \to 0$ and quantitative sup bound from weighted $\ell^2$ summability.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Abstract Birman–Solomyak Singular-Value Tail Bounds. (5 declarations; Cwikel 1977; Birman & Solomyak 1977; Frank 2014)

**Sources**: [Simon 2010](https://doi.org/10.1090/surv/120), *Trace Ideals and Their Applications*; [Birman & Solomjak 1987](https://doi.org/10.1007/978-94-009-4586-9), *Spectral Theory of Self-Adjoint Operators in Hilbert Space*; [Cwikel 1977](https://doi.org/10.2307/1971160), *Weak Type Estimates for Singular Values and the Number of Bound States of Schrodinger Operators*; [Birman & Solomyak 1977](https://doi.org/10.1070/rm1977v032n01abeh001592), *Estimates of Singular Numbers of Integral Operators*; [Frank 2014](https://doi.org/10.4171/jst/59), *Cwikel's theorem and the CLR inequality*


### Strong Borel Measurability of Hilbert–Schmidt Operators and Weighted Enlargements

`PaperLib.Analysis.OperatorIdeal.BorelHilbertSchmidt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/BorelHilbertSchmidt.lean) · 69 public theorems · 9 definitions · 929 lines

This module develops two foundational tools for stochastic analysis and operator ideals on real Hilbert spaces:

1. **Strong Borel measurability for operator-valued and Hilbert–Schmidt-valued maps:**
- `OperatorIdeal.IsStronglyBorelOp` (`∀ k : K, Measurable (fun x ↦ f x k)`) and `OperatorIdeal.IsStronglyBorelHS` (pointwise Hilbert–Schmidt plus strong Borel measurability), closed under algebraic operations, measurable precomposition, continuous maps, and left/right operator composition.
- Measurability of the Hilbert–Schmidt energy `x ↦ (f x).hilbertSchmidtEnergy b`, the Hilbert–Schmidt norm `x ↦ (f x).hilbertSchmidtNorm`, and the Hilbert–Schmidt inner product `x ↦ (f x).hilbertSchmidtInner (g x)` whenever `K` admits a countable `HilbertBasis`.
- Block-diagonal operator construction `OperatorIdeal.diagCLM` on `WithLp 2 (K₁ × K₂)` into `WithLp 2 (E₁ × E₂)`, proving the Hilbert–Schmidt characterization, Pythagorean norm identity `‖diag(T₁, T₂)‖_HS² = ‖T₁‖_HS² + ‖T₂‖_HS²`, and preservation of strong Borel measurability.
2. **Weighted Hilbert–Schmidt enlargement spaces:**
- Given a separable real Hilbert space `U` with a countable orthonormal basis `e : HilbertBasis ℕ ℝ U` and square-summable weights `w : ℕ → ℝ`, the weighted embedding `OperatorIdeal.weightedEnlargementCLM : U →L[ℝ] WeightedSeqSpace` sending `u ↦ (k ↦ w k * ⟪u, e k⟫_ℝ)` is Hilbert–Schmidt with `‖J‖_HS² = ∑' k, (w k) ^ 2`, and is injective with dense range whenever `∀ k, w k ≠ 0`.
- The canonical harmonic specialization `OperatorIdeal.harmonicEnlargementCLM` with weights `w k = ((k : ℝ) + 1)⁻¹`, together with non-degenerate positive and negative witnesses on `ℓ²(ℕ, ℝ)` showing why a Hilbert–Schmidt enlargement is necessary in infinite dimensions.

**Main declarations**

- `OperatorIdeal.IsStronglyBorelOp`, `OperatorIdeal.IsStronglyBorelHS`: strong Borel measurability predicates for bounded and Hilbert–Schmidt operator-valued maps.
- `OperatorIdeal.IsStronglyBorelOp.measurable_hilbertSchmidtEnergy`, `OperatorIdeal.IsStronglyBorelOp.measurable_hilbertSchmidtNorm`, `OperatorIdeal.IsStronglyBorelHS.measurable_tsum_inner`, `OperatorIdeal.IsStronglyBorelHS.measurable_hilbertSchmidtInner`: measurability of Hilbert–Schmidt energies, norms, and inner products.
- `OperatorIdeal.diagCLM`, `OperatorIdeal.isHilbertSchmidt_diagCLM_iff`, `OperatorIdeal.hilbertSchmidtNorm_sq_diagCLM`, `OperatorIdeal.IsStronglyBorelHS.diagCLM`: block-diagonal Hilbert–Schmidt operators and strong Borel measurability.
- `OperatorIdeal.WeightedSeqSpace`, `OperatorIdeal.weightedEnlargementCLM`, `OperatorIdeal.injective_weightedEnlargementCLM`, `OperatorIdeal.denseRange_weightedEnlargementCLM`, `OperatorIdeal.isHilbertSchmidt_weightedEnlargementCLM`, `OperatorIdeal.hilbertSchmidtNorm_sq_weightedEnlargementCLM`, `OperatorIdeal.harmonicEnlargementCLM`: weighted and harmonic Hilbert–Schmidt enlargements.
- `OperatorIdeal.witness_harmonicEnlargement_seqSpace`, `OperatorIdeal.not_isHilbertSchmidt_id_seqSpace`, `OperatorIdeal.witness_diagCLM_harmonicEnlargement`, `OperatorIdeal.witness_isStronglyBorelHS_rankOne`: non-degenerate positive and negative witnesses.

**Sources**: [Hytönen, van Neerven, Veraar & Weis 2016](https://doi.org/10.1007/978-3-319-48520-1), *Analysis in Banach Spaces*; [Diestel & Uhl 1977](https://doi.org/10.1090/surv/015), *Vector Measures*; [Pełczyński 1967](https://doi.org/10.4064/sm-28-3-355-360), *A characterization of Hilbert-Schmidt operators*; [Ledoux & Talagrand 1991](https://doi.org/10.1007/978-3-642-20212-4), *Probability in Banach Spaces*


### Brislawn–Birman Box-Averaging Trace Formula for $L^2$ Integral Operators

`PaperLib.Analysis.OperatorIdeal.BrislawnTrace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/BrislawnTrace.lean) · 28 public theorems · 4 definitions · 1,351 lines

Flags: 3 formalization caveats

Let $\mathbb{K} \in \{\mathbb{R}, \mathbb{C}\}$ (`[RCLike 𝕜]`). When an $L^2$ kernel $K$ is merely measurable rather than continuous, restricting $K$ directly to the diagonal $\{(t, t)\}$ is ill-defined because the diagonal has product measure zero. Brislawn (1988) proved that for any trace-class integral operator $\mathcal{T}_K$ on $L^2(E)$ ($E \subseteq \mathbb{R}$ measurable), symmetric $2\varepsilon \times 2\varepsilon$ box averaging around the diagonal regularizes the zero-extended kernel $K^\circ \in L^2(\mathbb{R}^2)$ so that the diagonal integral of the box averages converges as $\varepsilon \to 0^+$ to the canonical operator trace $\mathrm{tr}(\mathcal{T}_K)$. Birman (1989/2015) gave a transparent operator-theoretic proof by factoring $K = K_1 \diamond K_2$ in $L^2$ and reducing 2D diagonal box averaging to strong $L^2$ continuity of 1D symmetric coordinate averages.

**Main declarations**

- `PaperLib.MeasureTheory.operatorTrace_hilbertSchmidtIntegralCLM_compKernelL2`, `PaperLib.MeasureTheory.nuclearENorm_hilbertSchmidtIntegralCLM_lt_top_iff_exists_compKernelL2`, `PaperLib.MeasureTheory.mem_traceClass_hilbertSchmidtIntegralCLM_iff_exists_compKernelL2`, `PaperLib.MeasureTheory.exists_compKernelL2_and_operatorTrace_eq`, `PaperLib.MeasureTheory.summable_norm_inner_hilbertSchmidtIntegralCLM`.
- `PaperLib.MeasureTheory.memLp_indicator_prod_kernel`, `PaperLib.MeasureTheory.extendZeroKernelL2`, `PaperLib.MeasureTheory.extendZeroKernelL2_def`, `PaperLib.MeasureTheory.coeFn_extendZeroKernelL2`, `PaperLib.MeasureTheory.coeFn_extendZeroKernelL2_of_ae_eq`, `PaperLib.MeasureTheory.extendZeroKernelL2_compKernelL2`, `PaperLib.MeasureTheory.integral_swap_mul_extendZeroKernelL2`.
- `PaperLib.MeasureTheory.fstBoxAvgFun`, `PaperLib.MeasureTheory.memLp_fstBoxAvgFun`, `PaperLib.MeasureTheory.fstBoxAvgL2`, `PaperLib.MeasureTheory.fstBoxAvgL2_def`, `PaperLib.MeasureTheory.coeFn_fstBoxAvgL2`, `PaperLib.MeasureTheory.norm_fstBoxAvgL2_apply_le`, `PaperLib.MeasureTheory.norm_fstBoxAvgL2_le`, `PaperLib.MeasureTheory.tendsto_fstBoxAvgL2`.
- `PaperLib.MeasureTheory.kernelBoxAvg`, `PaperLib.MeasureTheory.kernelBoxAvg_def`, `PaperLib.MeasureTheory.kernelBoxAvg_eq_setIntegral_abs`, `PaperLib.MeasureTheory.kernelBoxAvg_eq_of_ae_eq`, `PaperLib.MeasureTheory.integrableOn_kernelBoxAvg_diag`, `PaperLib.MeasureTheory.tendsto_setIntegral_kernelBoxAvg_diag_operatorTrace`, `PaperLib.MeasureTheory.tendsto_setIntegral_kernelBoxAvg_diag_tsum`, `PaperLib.MeasureTheory.integrableOn_Icc_kernelBoxAvg_diag`, `PaperLib.MeasureTheory.tendsto_setIntegral_Icc_kernelBoxAvg_diag_operatorTrace`, `PaperLib.MeasureTheory.tendsto_setIntegral_Icc_kernelBoxAvg_diag_tsum`.
- `PaperLib.MeasureTheory.unitIcc_const_one_trace_and_kernelBoxAvg`, `PaperLib.MeasureTheory.exists_unitIcc_hilbertSchmidt_nuclearENorm_eq_top_not_summable_diag`.

**Literature-linked results**

- *theorem, exact match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.OperatorIdeal.BrislawnTrace: Hilbert-Schmidt kernel factorizations of trace-class integral operators and Brislawn's symmetric box-averaging diagonal trace formula on L2(E). (28 declarations; Brislawn 1988; Brislawn 1991)

**Sources**: [Simon 2010](https://doi.org/10.1090/surv/120), *Trace Ideals and Their Applications*; [Conway 1985](https://doi.org/10.1007/978-1-4757-3828-5), *A Course in Functional Analysis*; [Brislawn 1988](https://doi.org/10.1090/s0002-9939-1988-0929421-x), *Kernels of trace class operators*; [Brislawn 1991](https://doi.org/10.2140/pjm.1991.150.229), *Traceable integral kernels on countably generated measure spaces*


### Hilbert Essential-Norm Identities and Calkin Simplicity

`PaperLib.Analysis.OperatorIdeal.Calkin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/Calkin.lean) · 15 public theorems · 0 definitions · 455 lines

Building on the canonical compact two-sided ideal `ContinuousLinearMap.compactTwoSidedIdeal`, the Calkin algebra `ContinuousLinearMap.CalkinAlgebra`, the essential norm `ContinuousLinearMap.essentialNorm`, and Atkinson's theorem from `PaperLib.Analysis.Fredholm.CalkinAlgebra`, this module establishes:

1. Rectangular positivity and `⨅`-form approximation-number characterizations of the essential norm, together with the real-and-complex Hilbert-space `C⋆`-identities `‖T† ∘L T‖_ess = ‖T ∘L T†‖_ess = ‖T‖_ess ^ 2`.
2. Calkin's ideal classification and simplicity theorem on infinite-dimensional separable Hilbert spaces over `ℝ` or `ℂ`: every nonzero two-sided ideal of `H →L[𝕜] H` contains all bounded finite-rank operators, every proper two-sided ideal is contained in `compactTwoSidedIdeal 𝕜 H`, `compactTwoSidedIdeal 𝕜 H` is both the unique maximal two-sided ideal and the unique proper nonzero norm-closed two-sided ideal of `H →L[𝕜] H`, and `CalkinAlgebra 𝕜 H` is a simple ring.

**Main declarations**

- `ContinuousLinearMap.essentialNorm_pos_iff`, `ContinuousLinearMap.essentialNorm_eq_iInf_singularValue`, `ContinuousLinearMap.essentialNorm_comp_adjoint_self`, `ContinuousLinearMap.essentialNorm_comp_self_adjoint`: positivity characterization, indexed-infimum approximation-number formula, and real/complex Hilbert-space `C⋆`-identities for the essential norm.
- `ContinuousLinearMap.rankOne_mem_of_ne_bot`, `ContinuousLinearMap.mem_of_hasFiniteRange_of_ne_bot`, `ContinuousLinearMap.compactTwoSidedIdeal_le_of_isClosed_of_ne_bot`, `ContinuousLinearMap.exists_comp_eq_id_of_not_isCompactOperator`, `ContinuousLinearMap.eq_top_of_not_isCompactOperator_mem`, `ContinuousLinearMap.le_compactTwoSidedIdeal_of_ne_top`, `ContinuousLinearMap.isMaximal_compactTwoSidedIdeal`, `ContinuousLinearMap.isMaximal_iff_eq_compactTwoSidedIdeal`, `ContinuousLinearMap.ne_bot_and_ne_top_and_isClosed_iff_eq_compactTwoSidedIdeal`, `ContinuousLinearMap.isSimpleRing_calkinAlgebra`: Calkin's theorem classifying two-sided ideals of `H →L[𝕜] H` and establishing simplicity of `CalkinAlgebra 𝕜 H` on infinite-dimensional separable Hilbert spaces, with concrete witnesses on `ℓ²(ℕ, ℂ)` (`ContinuousLinearMap.instIsSimpleRingCalkinAlgebraL2NatComplex`, `ContinuousLinearMap.exists_mem_and_not_mem_compactTwoSidedIdeal_l2_nat_complex`).

**Sources**: [Conway 1985](https://doi.org/10.1007/978-1-4757-3828-5), *A Course in Functional Analysis*; [Halmos 1982](https://doi.org/10.1007/978-1-4684-9330-6), *A Hilbert Space Problem Book*; [Segal 1949](https://doi.org/10.2307/1969582), *Two-Sided Ideals in Operator Algebras*; [Brown, Douglas & Fillmore 1973](https://doi.org/10.1090/s0002-9904-1973-13284-7), *Extensions of C*-algebras, operators with compact self-commutators, and K-homology*


### Multilinear Hilbert–Schmidt Traces and the Carleman Series

`PaperLib.Analysis.OperatorIdeal.CarlemanSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/CarlemanSeries.lean) · 37 public theorems · 3 definitions · 1,225 lines

$\sum_{\ell \ge 2} \frac{1}{\ell}\mathrm{tr}(A^\ell)$

**Main declarations**

- `ContinuousLinearMap.IsHilbertSchmidt.norm_le`, `ContinuousLinearMap.IsHilbertSchmidt.hilbertSchmidtNorm_comp_le`: basis-free operator-norm domination $\|T\| \le \|T\|_{\mathrm{HS}}$ and submultiplicativity $\|A \circ B\|_{\mathrm{HS}} \le \|A\|_{\mathrm{HS}}\,\|B\|_{\mathrm{HS}}$.
- `ContinuousLinearMap.IsHilbertSchmidt.listProd_mem_traceClass`, `ContinuousLinearMap.IsHilbertSchmidt.norm_operatorTrace_listProd_le`, `ContinuousLinearMap.IsHilbertSchmidt.pow_mem_traceClass`, `ContinuousLinearMap.IsHilbertSchmidt.norm_operatorTrace_pow_le`, `ContinuousLinearMap.IsHilbertSchmidt.pow_comp_mem_traceClass`, `ContinuousLinearMap.IsHilbertSchmidt.norm_operatorTrace_pow_comp_le`, `ContinuousLinearMap.IsHilbertSchmidt.operatorTrace_pow_comp_pow`: trace-class membership, multilinear Hilbert–Schmidt trace bounds, and cyclic power traces for products of length $\ge 2$.
- `ContinuousLinearMap.operatorTrace_sq_of_isSelfAdjoint`, `ContinuousLinearMap.star_operatorTrace_pow_of_isSelfAdjoint`, `ContinuousLinearMap.ofReal_re_operatorTrace_pow_of_isSelfAdjoint`: exact quadratic trace identity $\mathrm{tr}(A^2) = \|A\|_{\mathrm{HS}}^2$ and reality of $\mathrm{tr}(A^n)$ for self-adjoint Hilbert–Schmidt operators.
- `ContinuousLinearMap.carlemanSeries`, `ContinuousLinearMap.carlemanSeriesDerivFun`, `ContinuousLinearMap.norm_carlemanSeries_sub_half_sq_le`, `ContinuousLinearMap.sq_hilbertSchmidtNorm_div_three_le_re_carlemanSeries`, `ContinuousLinearMap.re_carlemanSeries_le_two_mul_sq_div_three`, `ContinuousLinearMap.ofReal_re_carlemanSeries`: Carleman series, coercivity bounds on $\|A\|_{\mathrm{HS}} \le \frac{1}{3}$, and derivative functional.
- `TauCeti.HilbertSchmidtOp.carlemanSeriesFDeriv`, `TauCeti.HilbertSchmidtOp.carlemanSeriesFDeriv_apply`, `TauCeti.HilbertSchmidtOp.carlemanSeriesFDeriv_zero`, `TauCeti.HilbertSchmidtOp.norm_carlemanSeriesFDeriv_sub_le`, `TauCeti.HilbertSchmidtOp.hasFDerivAt_carlemanSeries`, `ContinuousLinearMap.contDiffOn_carlemanSeries`, `ContinuousLinearMap.contDiffOn_real_carlemanSeries`, `ContinuousLinearMap.hasDerivAt_carlemanSeries_comp`, `ContinuousLinearMap.exists_closedNeighborhood_carlemanSeries_c1`: Fréchet differentiability and $C^1$ regularity on the open unit Hilbert–Schmidt ball, plus curve differentiation and the local coercivity lemma.
- `ContinuousLinearMap.rankOne_quarter_carlemanSeries_coercive`, `ContinuousLinearMap.not_summable_carlemanSeriesDerivFun_rankOne_unit`: nontrivial rank-one witness on $\ell^2(\mathbb{N}, \mathbb{C})$ and sharpness at $\|A\|_{\mathrm{HS}} = 1$.

**Sources**: [Kress 1999](https://doi.org/10.1007/978-1-4612-0559-3), *Linear Integral Equations*; [Halmos 1982](https://doi.org/10.1007/978-1-4684-9330-6), *A Hilbert Space Problem Book*; [Simon 2010](https://doi.org/10.1090/surv/120), *Trace Ideals and Their Applications*; [Gohberg & Kreĭn 1969](https://doi.org/10.1090/mmono/018), *Introduction to the Theory of Linear Nonselfadjoint Operators in Hilbert Space*


### Completely Dirichlet Forms and Completely Markovian Semigroups

`PaperLib.Analysis.OperatorIdeal.CompletelyDirichletForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/CompletelyDirichletForm.lean) · 15 public theorems · 11 definitions · 738 lines

This module develops matrix-amplified closed accretive forms `matrixAmplifyHS`, `n`-Dirichlet and completely Dirichlet forms (`IsNDirichletFormHS`, `IsCompletelyDirichletFormHS`), matrix amplifications of contraction semigroups (`matrixAmplifySemigroup`), and completely Markovian semigroups (`IsCompletelyMarkovSemigroupHS`) on the Hilbert–Schmidt algebra `𝒯₂(H)`.

**Main declarations**

- `PaperLib.OperatorIdeal.matrixAmplifyDomain`, `PaperLib.OperatorIdeal.matrixAmplifyHS`: `n`-fold matrix amplification of a closed accretive form on `𝒯₂(H)` to `𝒯₂(PiLp 2 (fun _ : Fin n ↦ H))`.
- `PaperLib.OperatorIdeal.IsNDirichletFormHS`, `PaperLib.OperatorIdeal.IsCompletelyDirichletFormHS`, `PaperLib.OperatorIdeal.IsCompletelyDirichletFormHS.isDirichletFormHS`: `n`-Dirichlet and completely Dirichlet forms relative to `ω`.
- `PaperLib.OperatorIdeal.matrixAmplifySemigroup`, `PaperLib.OperatorIdeal.IsCompletelyMarkovSemigroupHS`, `PaperLib.OperatorIdeal.IsCompletelyMarkovSemigroupHS.isMarkovSemigroupHS`: `n`-fold matrix-amplified contraction semigroups and completely Markovian semigroups relative to `ω`.

**Sources**: [Reed & Simon 1972](https://doi.org/10.1016/b978-0-12-585001-8.x5001-6), *Methods of Modern Mathematical Physics*; [Sz.-Nagy, Foias, Bercovici & Kérchy 2010](https://doi.org/10.1007/978-1-4419-6094-8), *Harmonic Analysis of Operators on Hilbert Space*; [Cipriani & Sauvageot 2003](https://doi.org/10.1016/s0022-1236(03)00085-5), *Derivations as square roots of Dirichlet forms*; [Paulsen 2003](https://doi.org/10.1017/cbo9780511546631), *Completely Bounded Maps and Operator Algebras*; [Davies 1989](https://doi.org/10.1017/cbo9780511566158), *Heat Kernels and Spectral Theory*


### Complex Powers of Positive Trace-Class Operators and Schatten Interpolation Norms

`PaperLib.Analysis.OperatorIdeal.ComplexPowers` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/ComplexPowers.lean) · 64 public theorems · 14 definitions · 1,276 lines

Flags: 1 formalization caveat

This module constructs bounded and unbounded complex powers `ρ ^ z` of a positive trace-class operator `ρ : PaperLib.OperatorIdeal.TraceClassEnd H` (`hρ : PaperLib.OperatorIdeal.IsTraceClassPositive ρ`) on an arbitrary complete complex Hilbert space `H` under standard Lean axioms, and establishes their algebraic, spectral, Schatten-ideal, functional-calculus, and analyticity properties.

**Main declarations**

- Spectral decomposition: `PaperLib.OperatorIdeal.traceClassEigenIndex`, `PaperLib.OperatorIdeal.traceClassEigenbasis`, `PaperLib.OperatorIdeal.traceClassEigenvalue`, `PaperLib.OperatorIdeal.summable_traceClassEigenvalue`, `PaperLib.OperatorIdeal.tsum_traceClassEigenvalue`.
- Bounded complex powers and algebraic laws: `PaperLib.OperatorIdeal.traceClassCpow`, `PaperLib.OperatorIdeal.traceClassCpow_apply_eigenvector`, `PaperLib.OperatorIdeal.traceClassCpow_add`, `PaperLib.OperatorIdeal.traceClassCpow_adjoint`, `PaperLib.OperatorIdeal.traceClassCpow_one`, `PaperLib.OperatorIdeal.traceClassCpow_half_comp_self`, `PaperLib.OperatorIdeal.traceClassCpow_zero_isStarProjection`, `PaperLib.OperatorIdeal.traceClassCpow_zero_eq_starProjection`, `PaperLib.OperatorIdeal.ker_traceClassCpow_eq`, `PaperLib.OperatorIdeal.isometryOn_ortho_ker_traceClassCpow_it`, `PaperLib.OperatorIdeal.norm_traceClassCpow_le`.
- Schatten interpolation: `PaperLib.OperatorIdeal.gauge_schatten_traceClassCpow`, `PaperLib.OperatorIdeal.traceClassCpow_mem_schatten`, `PaperLib.OperatorIdeal.traceClassCpow_half_mem_hilbertSchmidt`, `PaperLib.OperatorIdeal.hilbertSchmidtNorm_sq_traceClassCpow_half`, `PaperLib.OperatorIdeal.traceClassCpow_quarter_add_it_mem_schatten_four`.
- Basis independence, functional calculus, and analyticity: `PaperLib.OperatorIdeal.traceClassCpow_indep`, `PaperLib.OperatorIdeal.traceClassCpow_eq_borelCalculus`, `PaperLib.OperatorIdeal.traceClassCpow_ofReal_eq_rpow`, `PaperLib.OperatorIdeal.differentiableOn_traceClassCpow`, `PaperLib.OperatorIdeal.continuousOn_traceClassCpow_apply`.
- Unbounded complex powers: `PaperLib.OperatorIdeal.traceClassUnboundedCpow`, `PaperLib.OperatorIdeal.mem_traceClassUnboundedCpow_domain_iff`, `PaperLib.OperatorIdeal.traceClassUnboundedCpow_apply`, `PaperLib.OperatorIdeal.dense_traceClassUnboundedCpow_domain`.

**Sources**: [Reed & Simon 1972](https://doi.org/10.1016/b978-0-12-585001-8.x5001-6), *Methods of Modern Mathematical Physics*; [Bhatia 1997](https://doi.org/10.1007/978-1-4612-0653-8), *Matrix Analysis*; [Simon 2010](https://doi.org/10.1090/surv/120), *Trace Ideals and Their Applications*; [Bergh & Löfström 1976](https://doi.org/10.1007/978-3-642-66451-9), *Interpolation Spaces*; [Stein 1956](https://doi.org/10.1090/s0002-9947-1956-0082586-0), *Interpolation of linear operators*; [Balakrishnan 1960](https://doi.org/10.2140/pjm.1960.10.419), *Fractional powers of closed operators and the semigroups generated by them*


### Nuclear Diagonal Operators Between Sequence Spaces (Tong's Theorem)

`PaperLib.Analysis.OperatorIdeal.DiagonalNuclear` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/DiagonalNuclear.lean) · 17 public theorems · 1 definitions · 1,175 lines

Tong's 1969 exact characterization of nuclear diagonal operators `lp.diagonalMapCLM p q d hd : ℓ^p(ι, 𝕜) →L[𝕜] ℓ^q(ι, 𝕜)` and their projective nuclear gauge across both exponent regimes (`1 ≤ q ≤ p < ∞` and `1 ≤ p < q < ∞`), together with concrete harmonic-weight separation witnesses on `ℓ^p(ℕ, ℝ)`.

**Main declarations**

- **Tong's Theorem (`1 ≤ q ≤ p < ∞`)**: `lp.nuclearGauge_diagonalMapCLM_le_tsum_enorm_of_le`, `lp.tsum_enorm_le_nuclearGauge_diagonalMapCLM_of_le`, `lp.nuclearGauge_diagonalMapCLM_eq_tsum_enorm_of_le`, `lp.mem_nuclearOperators_diagonalMapCLM_iff_of_le`, `lp.nuclearGauge_diagonalMapCLM_eq_of_le`, `lp.mem_nuclearOperators_diagonalMapCLM_iff`, `lp.nuclearGauge_diagonalMapCLM_eq`.
- **Tong's Theorem (`1 ≤ p < q < ∞`)**: `lp.summable_rpow_of_diagonalMapCLM_mem_nuclearOperators`, `lp.tsum_enorm_rpow_le_nuclearGauge_diagonalMapCLM_of_lt`, `lp.le_nuclearGauge_diagonalMapCLM_of_lt`, `lp.nuclearGauge_diagonalMapCLM_le_of_lt`, `lp.mem_nuclearOperators_diagonalMapCLM_iff_of_lt`.
- **Concrete Separation and Non-Vacuity Witnesses**: `lp.harmonicDiagonal_one_two_mem_nuclearOperators`, `lp.harmonicDiagonal_two_q_mem_nuclearOperators`, `lp.harmonicDiagonal_two_four_mem_nuclearOperators`, `lp.harmonicDiagonal_two_two_compact_not_mem_nuclearOperators`, `lp.id_two_not_mem_nuclearOperators`.

**Sources**: [Defant & Floret 1993](https://doi.org/10.1016/s0304-0208(08)x7019-7), *Tensor Norms and Operator Ideals*; [Diestel, Jarchow & Tonge 1995](https://doi.org/10.1017/cbo9780511526138), *Absolutely Summing Operators*; [Tong 1969](https://doi.org/10.1090/s0002-9947-1969-0251559-6), *Diagonal nuclear operators on lp spaces*


### Diagonal Sequence Operators on $\ell^p$ and $\ell^2$ Spaces

`PaperLib.Analysis.OperatorIdeal.DiagonalOperator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/DiagonalOperator.lean) · 77 public theorems · 10 definitions · 1,277 lines

Bounded diagonal multiplication operators on sequence spaces $\ell^p(\iota, \mathbb{K})$ and the complex Hilbert sequence space $\ell^2(\mathbb{N}, \mathbb{C})$:

1. **Cross-exponent diagonal operators and finite-support truncations**: `PaperLib.lp.diagonalMapCLM p q d hd : ℓ^p(ι, 𝕜) →L[𝕜] ℓ^q(ι, 𝕜)` for arbitrary index types `ι`, `[RCLike 𝕜]`, and `1 ≤ p, q ≤ ∞`, constructed via the closed graph theorem, with Hölder and `ℓ^∞` constructors (`PaperLib.lp.diagonalCLMOfLe`, `PaperLib.lp.diagonalCLMOfMemℓpTop`), exact operator norms, automatic `ℓ^s`-summability for `1 ≤ q < p < ∞`, and finite-support truncations `PaperLib.lp.diagonalMapTruncation`.
2. **Pitt's compactness equivalence for diagonal operators**: exact characterization of compactness across `1 ≤ q < p < ∞`, `1 ≤ p < q ≤ ∞`, and `1 ≤ p = q ≤ ∞`.
3. **Hilbert-space $\ell^2(\mathbb{N}, \mathbb{C})$ diagonal $*$-representation and spectral calculus**: standard orthonormal basis (`PaperLib.OperatorTheory.stdBasisVec`, `PaperLib.OperatorTheory.stdHilbertBasis`), the isometric unital $*$-algebra homomorphism `PaperLib.OperatorTheory.diagOpInfty` built on `lp.diagonalCLM (p := 2)`, guarded diagonal operators `PaperLib.OperatorTheory.diagOp`, unitary, polynomial, initial-span, positivity, and continuous functional calculus square-root API, exact spectrum $\sigma(M_w) = \overline{\{w_n : n \in \mathbb{N}\}}$, and compactness and Riesz--Schauder spectrum $\{0\} \cup \{w_n : n \in \mathbb{N}\}$ for null sequences.

**Main definitions**

- `PaperLib.lp.diagonalMapCLM`, `PaperLib.lp.diagonalCLMOfLe`, `PaperLib.lp.diagonalCLMOfMemℓpTop`, `PaperLib.lp.diagonalCLMOfBound`, `PaperLib.lp.diagonalMapTruncation`: cross-exponent and bounded-coefficient diagonal operators on `ℓ^p(ι, 𝕜)` and their finite-support truncations.
- `PaperLib.OperatorTheory.stdBasisVec`, `PaperLib.OperatorTheory.stdHilbertBasis`: the standard orthonormal basis vectors and canonical `HilbertBasis ℕ ℂ ℓ²(ℕ, ℂ)`.
- `PaperLib.OperatorTheory.diagOpInfty`, `PaperLib.OperatorTheory.diagOp`: the isometric unital $*$-algebra homomorphism `ℓ^∞(ℕ, ℂ) →⋆ₐ[ℂ] (ℓ²(ℕ, ℂ) →L[ℂ] ℓ²(ℕ, ℂ))` and guarded diagonal operators on `ℓ²(ℕ, ℂ)`.

**Main results**

- `PaperLib.lp.norm_diagonalCLMOfLe`, `PaperLib.lp.norm_diagonalCLMOfMemℓpTop`, `PaperLib.lp.norm_diagonalCLMOfBound_le`, `PaperLib.lp.memℓp_of_diagonalMapCLM_of_lt`, `PaperLib.lp.tendsto_diagonalMapTruncation_of_le`: exact operator norms, norm bounds, automatic `ℓ^s`-summability, and finite-rank approximation of diagonal operators.
- `PaperLib.lp.isCompactOperator_diagonalMapCLM_iff_of_lt`, `PaperLib.lp.isCompactOperator_diagonalMapCLM_iff_of_gt`, `PaperLib.lp.isCompactOperator_diagonalCLM_iff`: Pitt's compactness equivalence for diagonal operators.
- `PaperLib.OperatorTheory.isometry_diagOpInfty`, `PaperLib.OperatorTheory.diagOpInfty_mem_unitary_of_norm_eq_one`, `PaperLib.OperatorTheory.aeval_diagOp`, `PaperLib.OperatorTheory.diagOp_ofReal_nonneg`, `PaperLib.OperatorTheory.cfc_sqrt_diagOp_ofReal`: isometric $*$-homomorphism, unitary, polynomial, positivity, and `CFC.sqrt` properties of diagonal operators on `ℓ²(ℕ, ℂ)`.
- `PaperLib.OperatorTheory.spectrum_diagOp_eq_closure_range`, `PaperLib.OperatorTheory.spectrum_diagOpInfty_eq_closure_range`, `PaperLib.OperatorTheory.isCompactOperator_diagOp_of_tendsto_zero`, `PaperLib.OperatorTheory.spectrum_diagOp_of_tendsto_zero`: exact spectra and compactness for bounded and null-sequence diagonal operators on `ℓ²(ℕ, ℂ)`.

**Literature-linked results**

- *theorem, broader than source* — Proves orthonormality, algebraic properties, spectral closure-range characterizations, unitary criteria, and compactness for c_0 diagonal sequences. (50 declarations; Abramovich & Aliprantis 2002; Conway 1999)

**Sources**: [Megginson 1998](https://doi.org/10.1007/978-1-4612-0603-3), *An Introduction to Banach Space Theory*; [Fabian, Habala, Hájek et al. 2001](https://doi.org/10.1007/978-1-4757-3480-5), *Functional Analysis and Infinite-Dimensional Geometry*; [Conway 1985](https://doi.org/10.1007/978-1-4757-3828-5), *A Course in Functional Analysis*; [Douglas 1998](https://doi.org/10.1007/978-1-4612-1656-8), *Banach Algebra Techniques in Operator Theory*; [Diestel, Jarchow & Tonge 1995](https://doi.org/10.1017/cbo9780511526138), *Absolutely Summing Operators*; [Defant & Floret 1993](https://doi.org/10.1016/s0304-0208(08)x7019-7), *Tensor Norms and Operator Ideals*; [Lindenstrauss & Pełczyński 1968](https://doi.org/10.4064/sm-29-3-275-326), *Absolutely summing operators in Lp-spaces and their applications*; [Abramovich & Aliprantis 2002](https://doi.org/10.1090/gsm/050), *An Invitation to Operator Theory*; [Conway 1999](https://doi.org/10.1090/gsm/021), *A Course in Operator Theory*


### Trace-Class Double Operator Integrals and Borel Schur Multipliers

`PaperLib.Analysis.OperatorIdeal.DoubleOperatorIntegral.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/DoubleOperatorIntegral/Basic.lean) · 45 public theorems · 19 definitions · 1,492 lines

Flags: 2 formalization caveats

Given projection-valued measures `E₁ : TauCeti.ProjValMeasure X H` and `E₂ : TauCeti.ProjValMeasure Y H` on standard Borel spaces `X` and `Y` acting on a complex Hilbert space `H`, this module develops trace-class (`S₁`) Schur multipliers, `(S₁)* ≅ B(H)` duality with the bounded transformer `doubleOpIntegralOp`, Birman–Solomyak Haagerup-series sufficiency, and universal Borel Schur multipliers including their contractive inclusion into discrete Schur multipliers.

**Main declarations**

- `DoubleOperatorIntegral.TraceClassSpace`, `DoubleOperatorIntegral.traceClassDualEquiv`, `DoubleOperatorIntegral.IsSchurMultiplier`, `DoubleOperatorIntegral.schurMultiplierNorm`, `DoubleOperatorIntegral.doubleOpIntegralOp`: trace-class Schur multipliers, predual representation, transpose symmetry, and isometric `B(H)` transformer.
- `DoubleOperatorIntegral.isSchurMultiplier_of_hasSum_mul`, `DoubleOperatorIntegral.schurMultiplierNorm_le_of_hasSum_mul`: Haagerup-series sufficiency.
- `DoubleOperatorIntegral.IsBorelSchurMultiplier`, `DoubleOperatorIntegral.borelSchurNorm`, `DoubleOperatorIntegral.discreteSchurNorm_le_borelSchurNorm`: universal Borel Schur multipliers and contractive inclusion into discrete Schur multipliers, with positive and Livshits witnesses.

**Literature-linked results**

- *theorem, related* — Theorems proved under standard Lean axioms in Trace-Class Double Operator Integrals and Borel Schur Multipliers. (25 declarations; de Pagter, Witvliet & Sukochev 2002; Birman & Solomyak 2003; Potapov & Sukochev 2010)
- *theorem, related* — Theorems proved under standard Lean axioms in Trace-Class Double Operator Integrals and Borel Schur Multipliers. (20 declarations; de Pagter, Witvliet & Sukochev 2002; Birman & Solomyak 2003; Potapov & Sukochev 2010)

**Sources**: [Simon 2010](https://doi.org/10.1090/surv/120), *Trace Ideals and Their Applications*; [Birman & Solomjak 1987](https://doi.org/10.1007/978-94-009-4586-9), *Spectral Theory of Self-Adjoint Operators in Hilbert Space*; [de Pagter, Witvliet & Sukochev 2002](https://doi.org/10.1006/jfan.2001.3898), *Double Operator Integrals*; [Birman & Solomyak 2003](https://doi.org/10.1007/s00020-003-1157-8), *Double Operator Integrals in a Hilbert Space*; [Potapov & Sukochev 2010](https://doi.org/10.1051/mmnp/20105414), *Double Operator Integrals and Submajorization*


### Joint product projection-valued measure on compact spaces

`PaperLib.Analysis.OperatorIdeal.DoubleOperatorIntegral.CompactProductPvm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/DoubleOperatorIntegral/CompactProductPvm.lean) · 49 public theorems · 11 definitions · 1,031 lines

For two commuting projection-valued measures `P : ProjValMeasure K₁ H` and `Q : ProjValMeasure K₂ H` on compact Hausdorff second-countable Borel spaces `K₁` and `K₂` acting on a complex Hilbert space `H`, this module constructs their joint product projection-valued measure `TauCeti.ProjValMeasure.compactProdPVM P Q hcomm` on `K₁ × K₂`.

**Main declarations**

- `TauCeti.BoundedBorelFunction.prod`: pointwise product of bounded Borel symbols.
- `TauCeti.BoundedBorelFunction.prodCLM`: continuous bilinear product map on bounded Borel symbols.
- `TauCeti.ProjValMeasure.algProdSubalg`: algebraic tensor star subalgebra of `C(K₁ × K₂, ℂ)`.
- `TauCeti.ProjValMeasure.algProdRep`: joint star representation on `algProdSubalg K₁ K₂`.
- `TauCeti.ProjValMeasure.compactProdRep`: joint continuous-function representation of `C(K₁ × K₂, ℂ)`.
- `TauCeti.ProjValMeasure.compactProdPVM`: the joint product projection-valued measure on `K₁ × K₂`.
- `TauCeti.ProjValMeasure.compactProdPVM_map_fst`, `TauCeti.ProjValMeasure.compactProdPVM_map_snd`: coordinate marginals recover `P` and `Q`.
- `TauCeti.ProjValMeasure.compactProdPVM_proj_prod`, `TauCeti.ProjValMeasure.compactProdPVM_diag_prod`: projections and diagonal measures on measurable rectangles `A ×ˢ B`.
- `TauCeti.ProjValMeasure.compactProdPVM_integral_prod`: integration of `f.prod g` factors as `P.integral f * Q.integral g`.

**Literature-linked results**

- *theorem, related* — Theorems proved under standard Lean axioms in Joint product projection-valued measure on compact spaces. (25 declarations; de Pagter, Witvliet & Sukochev 2002; Birman & Solomyak 2003; Potapov & Sukochev 2010)
- *theorem, related* — Theorems proved under standard Lean axioms in Joint product projection-valued measure on compact spaces. (24 declarations; de Pagter, Witvliet & Sukochev 2002; Birman & Solomyak 2003; Potapov & Sukochev 2010)

**Sources**: [Simon 2010](https://doi.org/10.1090/surv/120), *Trace Ideals and Their Applications*; [Birman & Solomjak 1987](https://doi.org/10.1007/978-94-009-4586-9), *Spectral Theory of Self-Adjoint Operators in Hilbert Space*; [de Pagter, Witvliet & Sukochev 2002](https://doi.org/10.1006/jfan.2001.3898), *Double Operator Integrals*; [Birman & Solomyak 2003](https://doi.org/10.1007/s00020-003-1157-8), *Double Operator Integrals in a Hilbert Space*; [Potapov & Sukochev 2010](https://doi.org/10.1051/mmnp/20105414), *Double Operator Integrals and Submajorization*


### Hilbert–Schmidt Double Operator Integrals

`PaperLib.Analysis.OperatorIdeal.DoubleOperatorIntegral.HilbertSchmidt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/DoubleOperatorIntegral/HilbertSchmidt.lean) · 61 public theorems · 15 definitions · 740 lines

Given projection-valued measures `E₁ : TauCeti.ProjValMeasure X H` and `E₂ : TauCeti.ProjValMeasure Y H` on standard Borel spaces `X` and `Y` acting on a complex Hilbert space `H`, this module constructs the Hilbert–Schmidt Hilbert space `HilbertSchmidtSpace H`, the commuting left/right multiplication spectral measures `leftSchattenPVM` and `rightSchattenPVM`, their joint product measure `schattenProdPVM`, and the Birman–Solomyak double operator integral `doubleOpIntegralHS` together with dominated convergence, rectangle induction, adjoint symmetry, and trace-pairing laws.

**Main declarations**

- `DoubleOperatorIntegral.HilbertSchmidtSpace`, `DoubleOperatorIntegral.HilbertSchmidtSpace.op`, `DoubleOperatorIntegral.HilbertSchmidtSpace.opCLM`, `DoubleOperatorIntegral.HilbertSchmidtSpace.adjoint`: the Hilbert–Schmidt Hilbert space.
- `DoubleOperatorIntegral.leftSchattenPVM`, `DoubleOperatorIntegral.rightSchattenPVM`, `DoubleOperatorIntegral.schattenProdPVM`: commuting left/right spectral measures and joint product PVM on `HilbertSchmidtSpace H`.
- `DoubleOperatorIntegral.doubleOpIntegralHS`, `DoubleOperatorIntegral.doubleOpIntegralHS_adjoint_op`, `DoubleOperatorIntegral.operatorTrace_doubleOpIntegralHS_comp`: the `S₂` double operator integral, adjoint law, and trace pairing symmetry.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Hilbert–Schmidt Double Operator Integrals. (25 declarations; de Pagter, Witvliet & Sukochev 2002; Birman & Solomyak 2003; Potapov & Sukochev 2010)
- *theorem, close match* — Theorems proved under standard Lean axioms in Hilbert–Schmidt Double Operator Integrals. (25 declarations; de Pagter, Witvliet & Sukochev 2002; Birman & Solomyak 2003; Potapov & Sukochev 2010)
- *theorem, close match* — Theorems proved under standard Lean axioms in Hilbert–Schmidt Double Operator Integrals. (11 declarations; de Pagter, Witvliet & Sukochev 2002; Birman & Solomyak 2003; Potapov & Sukochev 2010)

**Sources**: [Simon 2010](https://doi.org/10.1090/surv/120), *Trace Ideals and Their Applications*; [Birman & Solomjak 1987](https://doi.org/10.1007/978-94-009-4586-9), *Spectral Theory of Self-Adjoint Operators in Hilbert Space*; [de Pagter, Witvliet & Sukochev 2002](https://doi.org/10.1006/jfan.2001.3898), *Double Operator Integrals*; [Birman & Solomyak 2003](https://doi.org/10.1007/s00020-003-1157-8), *Double Operator Integrals in a Hilbert Space*; [Potapov & Sukochev 2010](https://doi.org/10.1051/mmnp/20105414), *Double Operator Integrals and Submajorization*


### Joint product projection-valued measure on standard Borel spaces

`PaperLib.Analysis.OperatorIdeal.DoubleOperatorIntegral.ProductPvm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/DoubleOperatorIntegral/ProductPvm.lean) · 16 public theorems · 8 definitions · 580 lines

Given two commuting projection-valued measures `P : ProjValMeasure X H` and `Q : ProjValMeasure Y H` on standard Borel spaces `X` and `Y` acting on a complex Hilbert space `H`, this module constructs their unique joint product projection-valued measure `TauCeti.ProjValMeasure.prodPVM P Q hcomm` on `X × Y` under standard Lean axioms.

**Main declarations**

- `TauCeti.ProjValMeasure.ext_of_proj_prod`, `TauCeti.ProjValMeasure.ext_iff_proj_prod`: uniqueness of projection-valued measures on `X × Y` from measurable rectangles.
- `TauCeti.ProjValMeasure.prodPVM`: joint product projection-valued measure on `X × Y` for commuting projection-valued measures on standard Borel spaces.
- `TauCeti.ProjValMeasure.prodPVM_map_fst`, `TauCeti.ProjValMeasure.prodPVM_map_snd`, `TauCeti.ProjValMeasure.prodPVM_map_swap`, `TauCeti.ProjValMeasure.prodPVM_map_prodMap`: marginal, swap, and product-map functoriality of `prodPVM`.
- `TauCeti.ProjValMeasure.prodPVM_proj_prod`, `TauCeti.ProjValMeasure.prodPVM_diag_prod`, `TauCeti.ProjValMeasure.prodPVM_inner_proj_prod`: evaluation of projections, diagonal measures, and inner products on measurable rectangles `A ×ˢ B`.
- `TauCeti.ProjValMeasure.prodPVM_integral_prod`: integration of `f.prod g` against `prodPVM P Q hcomm` factors as `P.integral f * Q.integral g`.
- `TauCeti.ProjValMeasure.prodPVM_unique`, `TauCeti.ProjValMeasure.eq_prodPVM_iff`, `TauCeti.ProjValMeasure.prodPVM_eq_compactProdPVM`: rectangle uniqueness characterization and compatibility with `compactProdPVM`.
- `TauCeti.ProjValMeasure.exists_nontrivial_prodPVM_real`: non-degenerate witness on `ℝ × ℝ` acting on `EuclideanSpace ℂ (Fin 2)`.

**Literature-linked results**

- *theorem, related* — Theorems proved under standard Lean axioms in Joint product projection-valued measure on standard Borel spaces. (16 declarations; de Pagter, Witvliet & Sukochev 2002; Birman & Solomyak 2003; Potapov & Sukochev 2010)

**Sources**: [Simon 2010](https://doi.org/10.1090/surv/120), *Trace Ideals and Their Applications*; [Birman & Solomjak 1987](https://doi.org/10.1007/978-94-009-4586-9), *Spectral Theory of Self-Adjoint Operators in Hilbert Space*; [de Pagter, Witvliet & Sukochev 2002](https://doi.org/10.1006/jfan.2001.3898), *Double Operator Integrals*; [Birman & Solomyak 2003](https://doi.org/10.1007/s00020-003-1157-8), *Double Operator Integrals in a Hilbert Space*; [Potapov & Sukochev 2010](https://doi.org/10.1051/mmnp/20105414), *Double Operator Integrals and Submajorization*


### Schmidt Decomposition Numbers, Entanglement Entropy, and Approximate Ground-State Projections

`PaperLib.Analysis.OperatorIdeal.EntanglementEntropy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/EntanglementEntropy.lean) · 41 public theorems · 5 definitions · 771 lines

For bipartite states `Ψ ∈ HilbertTensor ℂ H₁ H₂` on completed complex Hilbert tensor products and bounded bipartite operators `O : HilbertTensor ℂ H₁ H₂ →L[ℂ] HilbertTensor ℂ H₁ H₂`, this module defines:

- `HilbertTensor.schmidtCoeff`: the Schmidt coefficients `λⱼ(Ψ) = aⱼ(bipartiteToHS Ψ)` defined via the approximation numbers of the Hilbert–Schmidt bipartite representation.
- `HilbertTensor.schmidtRank`: the Schmidt rank of a bipartite state `Ψ` in `ℕ∞`, defined as the infimum number of pure-tensor summands representing `Ψ`.
- `HilbertTensor.opSchmidtRank`: the operator Schmidt rank of `O` in `ℕ∞`, defined as the infimum number of product-operator summands `mapL (A i) (B i)` representing `O`.
- `HilbertTensor.entanglementEntropy`: the von Neumann entanglement entropy in `ℝ≥0∞`, `S(Ψ) = ∑' j, ENNReal.ofReal (Real.negMulLog (schmidtCoeff Ψ j ^ 2))`.
- `HilbertTensor.IsAGSP`: approximate ground-state projections `(δ, ε, D)`-AGSP relative to a target unit state `Ω` and approximate ground state `Ω_K`.

**Main results**

- Monotonicity, operator-norm identity, norm bound, finiteness characterization, and product-state formulas for `schmidtCoeff` and `entanglementEntropy`.
- Subadditive and submultiplicative calculus for `schmidtRank` and `opSchmidtRank`, including `opSchmidtRank_comp_le`, `opSchmidtRank_pow_le`, and `schmidtRank_apply_le`.
- Contraction on the orthogonal complement of `Ω_K` (`HilbertTensor.IsAGSP.norm_apply_orthogonal_le`) and parameter monotonicity (`HilbertTensor.IsAGSP.mono`).
- Concrete zero-axiom positive and negative witnesses on `EuclideanSpace ℂ (Fin 2)` for product states, maximally entangled Bell states, rank-one AGSPs, and the zero operator.

**Sources**: [Bhatia 1997](https://doi.org/10.1007/978-1-4612-0653-8), *Matrix Analysis*; [Reed & Simon 1972](https://doi.org/10.1016/b978-0-12-585001-8.x5001-6), *Methods of Modern Mathematical Physics*; [Brandão & Horodecki 2014](https://doi.org/10.1007/s00220-014-2213-8), *Exponential Decay of Correlations Implies Area Law*; [Fuchs & van de Graaf 1999](https://doi.org/10.1109/18.761271), *Cryptographic distinguishability measures for quantum-mechanical states*; [Wilde, Winter & Yang 2014](https://doi.org/10.1007/s00220-014-2122-x), *Strong Converse for the Classical Capacity of Entanglement-Breaking and Hadamard Channels via a Sandwiched Rényi Relative Entropy*


### Pietsch Banach Operator Ideals and $p$-Factorable Operators

`PaperLib.Analysis.OperatorIdeal.Factorable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/Factorable.lean) · 35 public theorems · 12 definitions · 1,449 lines

Develops Pietsch's axiomatic framework of Banach operator ideals over $\mathbb{R}$ or $\mathbb{C}$ and the operator ideal of $p$-factorable operators ($\Gamma_p$, Pietsch §19.4), together with canonical probability-measure $L^\infty \to L^q \to L^p$ inclusions and the Kwapień–Lindenstrauss–Pełczyński quadratic domination characterization of $2$-factorable operators.

**Main declarations**

- `NormedSpace.BanachOperatorIdeal`: Pietsch's Banach operator ideal with extended ideal gauge, rank-one cross-norm identity, two-sided ideal bound, and componentwise completeness, plus `gauge`, `Component`, `ofLowerSemicontinuous`, `absolutelySumming`, and `factorableTwo`.
- `MeasureTheory.Lp.lpToLp`, `MeasureTheory.Lp.inftyToLp`: canonical contractive inclusions $L^\infty(\mu) \to L^q(\mu) \to L^p(\mu)$ on probability spaces.
- `ContinuousLinearMap.factorableENorm`: extended $p$-factorable gauge $\gamma_p(T)$, Hilbert factorization bound `factorableENorm_two_le_of_hilbert`, Kwapień's quadratic domination theorem `factorableENorm_two_le_ofReal_iff_quadratic`, subadditivity `factorableENorm_two_add_le`, and lower semicontinuity `lowerSemicontinuous_factorableENorm_two`.

**Sources**: [Defant & Floret 1993](https://doi.org/10.1016/s0304-0208(08)x7019-7), *Tensor Norms and Operator Ideals*; [Diestel, Jarchow & Tonge 1995](https://doi.org/10.1017/cbo9780511526138), *Absolutely Summing Operators*; [Cohen 1973](https://doi.org/10.1007/bf01427941), *Absolutely p-summing, p-nuclear operators and their conjugates*; [Kwapień 1972](https://doi.org/10.4064/sm-44-6-583-595), *Isomorphic characterizations of inner product spaces by orthogonal series with vector valued coefficients*; [Lindenstrauss & Pełczyński 1968](https://doi.org/10.4064/sm-29-3-275-326), *Absolutely summing operators in Lp-spaces and their applications*


### Finite-Rank Operator Ideals, Biorthogonal Separation, Idempotent Span, and Primality

`PaperLib.Analysis.OperatorIdeal.FiniteRank` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/FiniteRank.lean) · 32 public theorems · 2 definitions · 954 lines

This module develops the structural theory of the two-sided ideal of bounded finite-rank endomorphisms on topological vector spaces and applies it to operator subalgebras, complementing `PaperLib.Analysis.OperatorIdeal.Calkin` without creating an import dependency on Calkin quotients.

**Main declarations**

- `ContinuousLinearMap.finiteRankTwoSidedIdeal`, `ContinuousLinearMap.finiteRankTwoSidedIdeal_def`, `ContinuousLinearMap.mem_finiteRankTwoSidedIdeal_iff`, `ContinuousLinearMap.coe_finiteRankTwoSidedIdeal`, `ContinuousLinearMap.one_mem_finiteRankTwoSidedIdeal_iff`, `ContinuousLinearMap.finiteRankTwoSidedIdeal_eq_top_iff`, `ContinuousLinearMap.hasFiniteRange_smulRight`, `ContinuousLinearMap.smulRight_mem_finiteRankTwoSidedIdeal`, `ContinuousLinearMap.isIdempotentElem_smulRight_of_apply_eq_one`, `ContinuousLinearMap.isIdempotentElem_smulRight_iff`, `ContinuousLinearMap.isCompactOperator_of_hasFiniteRange`, `ContinuousLinearMap.isCompactOperator_of_mem_finiteRankTwoSidedIdeal`, `ContinuousLinearMap.finiteRankTwoSidedIdeal_ne_bot`.
- `ContinuousLinearMap.exists_eq_sum_smulRight_of_hasFiniteRange`, `ContinuousLinearMap.mem_span_isIdempotentElem_finiteRank_smulRight`, `ContinuousLinearMap.mem_span_isIdempotentElem_smulRight`, `ContinuousLinearMap.mem_span_isIdempotentElem_of_hasFiniteRange`, `ContinuousLinearMap.finiteRankTwoSidedIdeal_subset_span_isIdempotentElem_finiteRank`, `ContinuousLinearMap.finiteRankTwoSidedIdeal_subset_span_isIdempotentElem`.
- `Submodule.exists_linearIndependent_mkQ_of_not_finiteDimensional`, `SeparatingDual.exists_strongDual_biorthogonal_eqOn_zero`.
- `ContinuousLinearMap.isPrimeRing`, `ContinuousLinearMap.instIsPrimeRing`, `Subalgebra.isPrimeRing_of_finiteRankTwoSidedIdeal_le`, `Subalgebra.isCentral_of_finiteRankTwoSidedIdeal_le`, `Subalgebra.exists_twoSidedIdeal_idempotent_of_finiteRank_le`, `Subalgebra.algEquiv_or_mulOpposite_of_bijective_isJordanRingHom`, `Subalgebra.exists_smul_algEquiv_of_isZeroProductPreserving`.
- `lp.not_finiteDimensional_l2_nat_complex`, `ContinuousLinearMap.l2NatComplex_finiteRank_witness`, `ContinuousLinearMap.l2NatComplex_properSubalgebra_witness`, `ContinuousLinearMap.l2NatComplex_biorthogonal_witness`, `ContinuousLinearMap.not_isPrimeRing_punit_witness`, `ContinuousLinearMap.finiteRankTwoSidedIdeal_fin_one_eq_top`.

**Sources**: [Conway 1985](https://doi.org/10.1007/978-1-4757-3828-5), *A Course in Functional Analysis*; [Yosida 1965](https://doi.org/10.1007/978-3-642-52814-9), *Functional Analysis*; [Segal 1949](https://doi.org/10.2307/1969582), *Two-Sided Ideals in Operator Algebras*; [Gohberg & Kreĭn 1969](https://doi.org/10.1090/mmono/018), *Introduction to the Theory of Linear Nonselfadjoint Operators in Hilbert Space*


### $\gamma$-Radonifying and Iterated $\gamma$-Radonifying Operators

`PaperLib.Analysis.OperatorIdeal.GammaRadonifying` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/GammaRadonifying.lean) · 63 public theorems · 20 definitions · 1,026 lines

Banach ideal $\gamma(H, Y)$ of $\gamma$-radonifying operators from a real Hilbert space $H$ into a real Banach space $Y$, and iterated spaces $\gamma^i(H, Y)$ for all $i \in \mathbb{N}$.

**Main declarations**

- `ContinuousLinearMap.gammaENorm`, `gammaOperatorGauge`: extended $\gamma$-radonifying gauge, ideal bounds, finite-rank evaluation, and Hilbert--Schmidt coincidence.
- `TauCeti.GammaRadonifyingOp`: Banach space $\gamma(H, Y)$, `toContinuousLinearMapL`, `rankOne`, `finiteRankSubmodule`, `compLeft`/`compRight`, and `equivHilbertSchmidt`.
- `TauCeti.IteratedGammaRadonifying`: recursive Banach spaces $\gamma^i(H, Y)$, `toContinuousMultilinearMap`, `pureTensor` with exact cross-norm, density, and witnesses.

**Sources**: [Hytönen, van Neerven, Veraar & Weis 2016](https://doi.org/10.1007/978-3-319-48520-1), *Analysis in Banach Spaces*; [Ledoux & Talagrand 1991](https://doi.org/10.1007/978-3-642-20212-4), *Probability in Banach Spaces*; [Diestel, Jarchow & Tonge 1995](https://doi.org/10.1017/cbo9780511526138), *Absolutely Summing Operators*; [Kwapień 1972](https://doi.org/10.4064/sm-44-6-583-595), *Isomorphic characterizations of inner product spaces by orthogonal series with vector valued coefficients*; [Defant & Floret 1993](https://doi.org/10.1016/s0304-0208(08)x7019-7), *Tensor Norms and Operator Ideals*


### Gelfand Numbers, Bernstein Numbers, and Algebraic $s$-Number Calculus

`PaperLib.Analysis.OperatorIdeal.GelfandBernstein.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/GelfandBernstein/Basic.lean) · 39 public theorems · 3 definitions · 440 lines

Gelfand numbers `ContinuousLinearMap.gelfandNumber` ($c_n(T)$), Bernstein numbers `ContinuousLinearMap.bernsteinNumber` ($b_n(T)$), their algebraic calculus over arbitrary nontrivially normed fields, the universal algebraic hierarchy $b_n(T) \le c_n(T) \le a_n(T)$ and $d_n(T) \le a_n(T)$, and the strict Pietsch $s$-number sequence structure on `TauCeti.SNumbers.gelfand`.

**Main declarations**

- `ContinuousLinearMap.gelfandNumber`, `ContinuousLinearMap.gelfandNumber_def`, `ContinuousLinearMap.gelfandNumber_le`, `ContinuousLinearMap.le_gelfandNumber_iff`, `ContinuousLinearMap.exists_nnnorm_comp_subtypeL_lt_of_gelfandNumber_lt`: definition and characterization of Gelfand numbers $c_n(T)$ via subspaces of codimension at most $n$.
- `ContinuousLinearMap.gelfandNumber_add_index_le`, `ContinuousLinearMap.gelfandNumber_comp_add_le_mul`, `ContinuousLinearMap.gelfandNumber_linearIsometry_comp`, `ContinuousLinearMap.gelfandNumber_id`: algebraic calculus, codomain isometric extension invariance, and identity normalization for $c_n(T)$.
- `ContinuousLinearMap.bernsteinNumber`, `ContinuousLinearMap.bernsteinNumber_def`, `ContinuousLinearMap.le_bernsteinNumber`, `ContinuousLinearMap.bernsteinNumber_le_iff`, `ContinuousLinearMap.bernsteinNumber_comp_comp_le`, `ContinuousLinearMap.bernsteinNumber_id`: definition, characterization, two-sided ideal bound, and identity normalization for $b_n(T)$.
- `ContinuousLinearMap.bernsteinNumber_le_gelfandNumber`, `ContinuousLinearMap.gelfandNumber_le_singularValue`, `ContinuousLinearMap.kolmogorovNumber_le_singularValue`, `ContinuousLinearMap.max_gelfandNumber_kolmogorovNumber_le_singularValue`: algebraic inequalities $b_n(T) \le c_n(T) \le a_n(T)$ and $d_n(T) \le a_n(T)$ over any nontrivially normed field.
- `TauCeti.SNumbers.gelfand`, `TauCeti.SNumbers.gelfand_apply`, `TauCeti.SNumbers.isStrictSNumberSequence_gelfand`, `TauCeti.SNumbers.isSNumberSequence_gelfand`: strict Pietsch $s$-number sequence structure.

**Literature-linked results**

- *theorem, related* — Theorems proved under standard Lean axioms in Gelfand Numbers, Bernstein Numbers, and Algebraic s-Number Calculus. (25 declarations; Pietsch 1974; Carl 1981; Carl & Pajor 1988)
- *theorem, related* — Theorems proved under standard Lean axioms in Gelfand Numbers, Bernstein Numbers, and Algebraic s-Number Calculus. (14 declarations; Pietsch 1974; Carl 1981; Carl & Pajor 1988)

**Sources**: [Pinkus 1985](https://doi.org/10.1007/978-3-642-69894-1), *n-Widths in Approximation Theory*; [Diestel, Jarchow & Tonge 1995](https://doi.org/10.1017/cbo9780511526138), *Absolutely Summing Operators*; [Pietsch 1974](https://doi.org/10.4064/sm-51-3-201-223), *s-Numbers of operators in Banach spaces*; [Carl 1981](https://doi.org/10.1016/0022-1236(81)90076-8), *Entropy numbers, s-numbers, and eigenvalue problems*; [Carl & Pajor 1988](https://doi.org/10.1007/bf01394273), *Gelfand numbers of operators with values in a Hilbert space*


### Tikhomirov–Borsuk–Ulam Inequality, Adjoint Duality, and Hilbert-Space $s$-Number Collapse

`PaperLib.Analysis.OperatorIdeal.GelfandBernstein.Duality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/GelfandBernstein/Duality.lean) · 9 public theorems · 0 definitions · 559 lines

Tikhomirov's Borsuk–Ulam inequality $b_n(T) \le d_n(T)$, Banach-adjoint duality between Gelfand and Kolmogorov numbers ($d_n(T^*) = c_n(T)$ unconditionally and $c_n(T^*) \le d_n(T)$ with equality on reflexive codomains), and one-sided and two-sided Hilbert-space collapse $b_n = c_n = d_n = a_n$ over $\mathbb{R}$ and $\mathbb{C}$.

**Main declarations**

- `ContinuousLinearMap.bernsteinNumber_le_kolmogorovNumber`, `ContinuousLinearMap.bernsteinNumber_le_min_gelfandNumber_kolmogorovNumber`: Tikhomirov's Borsuk–Ulam inequality $b_n(T) \le d_n(T)$ and $b_n(T) \le \min(c_n(T), d_n(T))$.
- `ContinuousLinearMap.kolmogorovNumber_precomp`, `ContinuousLinearMap.gelfandNumber_precomp_le_kolmogorovNumber`, `ContinuousLinearMap.gelfandNumber_precomp_eq_kolmogorovNumber`: Banach-adjoint duality between Kolmogorov and Gelfand numbers.
- `ContinuousLinearMap.gelfandNumber_eq_singularValue`, `ContinuousLinearMap.kolmogorovNumber_eq_singularValue`, `ContinuousLinearMap.bernsteinNumber_eq_singularValue`, `ContinuousLinearMap.snumber_hilbert_collapse`: one-sided and two-sided Hilbert-space collapse.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Tikhomirov–Borsuk–Ulam Inequality, Adjoint Duality, and Hilbert-Space s-Number Collapse. (9 declarations; Pietsch 1974; Carl 1981; Carl & Pajor 1988)

**Sources**: [Pinkus 1985](https://doi.org/10.1007/978-3-642-69894-1), *n-Widths in Approximation Theory*; [Diestel, Jarchow & Tonge 1995](https://doi.org/10.1017/cbo9780511526138), *Absolutely Summing Operators*; [Pietsch 1974](https://doi.org/10.4064/sm-51-3-201-223), *s-Numbers of operators in Banach spaces*; [Carl 1981](https://doi.org/10.1016/0022-1236(81)90076-8), *Entropy numbers, s-numbers, and eigenvalue problems*; [Carl & Pajor 1988](https://doi.org/10.1007/bf01394273), *Gelfand numbers of operators with values in a Hilbert space*


### Gelfand Numbers Between Finite-Dimensional Sequence Spaces

`PaperLib.Analysis.OperatorIdeal.GelfandBernstein.FiniteSequenceWidths` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/GelfandBernstein/FiniteSequenceWidths.lean) · 25 public theorems · 5 definitions · 701 lines

This module introduces the extended-valued operator norm `PaperLib.NormedSpace.quasiOpENorm` and Gelfand numbers `PaperLib.NormedSpace.quasiGelfandNumber` for linear maps between quasi-normed spaces over any nontrivially normed field (covering $\ell_p^N$ for the full quasi-Banach range $0 < p \le \infty$), establishes exact bridges to `ContinuousLinearMap.gelfandNumber` in the Banach range $1 \le p$, proves both the Foucart–Pajor–Rauhut–Ullrich (2010, quasi-Banach/$\ell_1$ range $0 < p \le 1$) and the Vybíral (2008) / Gluskin (1983) / Kashin (1977) (Banach range $1 \le p \le 2$) finite-dimensional Gelfand-number theorems under standard Lean axioms, and proves unmarked base-case and sharpness theorems under standard Lean axioms.

**Main definitions**

- `PaperLib.NormedSpace.quasiOpENorm`, `PaperLib.NormedSpace.quasiSubmoduleENorm`, `PaperLib.NormedSpace.quasiGelfandNumber`: extended-valued unit-ball operator supremum and Gelfand numbers for linear maps between quasi-normed spaces.
- `PaperLib.NormedSpace.lpFiniteId`: canonical `𝕜`-linear identity map between finite-dimensional sequence spaces `lp (fun _ : Fin N ↦ 𝕜) p` and `lp (fun _ : Fin N ↦ 𝕜) q`.
- `PaperLib.NormedSpace.invExponent`: extended reciprocal exponent `1 / q` with `1 / ∞ = 0`.

**Main results**

- `PaperLib.NormedSpace.quasiOpENorm_clm_eq`, `PaperLib.NormedSpace.quasiGelfandNumber_clm_eq`: exact agreement with `ContinuousLinearMap.opNorm` and `ContinuousLinearMap.gelfandNumber` over `RCLike 𝕜`.
- `PaperLib.NormedSpace.fpru_quasiGelfandNumber_id_lpFin`: Foucart–Pajor–Rauhut–Ullrich (2010, Thm. 1.1) two-sided Gelfand-number bounds for $\ell_p^N \hookrightarrow \ell_q^N$ ($0 < p \le 1$, $p < q \le 2$), proved under standard Lean axioms.
- `PaperLib.NormedSpace.vybiral_quasiGelfandNumber_id_lpFin`: Vybíral (2008, Lem. 4.7) / Gluskin (1983, Thm. 1) / Kashin (1977) Gelfand-number bounds for $\ell_p^N \hookrightarrow \ell_q^N$ in the Banach regimes ($1 < p < q \le 2$, $1 < p \le 2 \le q \le \infty$, and $p = 1$, $2 \le q \le \infty$), proved under standard Lean axioms.
- `PaperLib.NormedSpace.fpru_gelfandNumber_id_lpFin_real`: real-valued corollary of `fpru_quasiGelfandNumber_id_lpFin` proved under standard Lean axioms.
- `PaperLib.NormedSpace.vybiral_gelfandNumber_id_lpFin_lt_two_real`: real-valued corollary of `vybiral_quasiGelfandNumber_id_lpFin` proved under standard Lean axioms.
- `PaperLib.NormedSpace.quasiGelfandNumber_id_lpFin_eq_zero_of_le`, `PaperLib.NormedSpace.quasiGelfandNumber_id_lpFin_two_two`, `PaperLib.NormedSpace.not_fpru_lowerBound_at_eq`: unmarked base-case and sharpness theorems under standard Lean axioms.

**Literature-linked results**

- *theorem, exact match* — Foucart-Pajor-Rauhut-Ullrich finite-dimensional Gelfand width estimate for 0 &lt; p &lt;= 1, p &lt; q &lt;= 2 proved under standard Lean axioms in Gelfand Numbers Between Finite-Dimensional Sequence Spaces. (1 declaration; Foucart, Pajor, Rauhut & Ullrich 2010)
- *theorem, exact match* — Vybiral-Gluskin-Kashin finite-dimensional Gelfand width estimate proved under standard Lean axioms in Gelfand Numbers Between Finite-Dimensional Sequence Spaces. (1 declaration; Vybíral 2008; Gluskin 1984)
- *theorem, close match* — Real-valued corollary of Foucart-Pajor-Rauhut-Ullrich Gelfand width estimate proved under standard Lean axioms in Gelfand Numbers Between Finite-Dimensional Sequence Spaces. (1 declaration; Foucart, Pajor, Rauhut & Ullrich 2010)
- *theorem, close match* — Real-valued corollary of Vybiral-Gluskin-Kashin Gelfand width estimate proved under standard Lean axioms in Gelfand Numbers Between Finite-Dimensional Sequence Spaces. (1 declaration; Vybíral 2008; Gluskin 1984)
- *theorem, close match* — Theorems proved under standard Lean axioms in Gelfand Numbers Between Finite-Dimensional Sequence Spaces. (21 declarations; Foucart, Pajor, Rauhut & Ullrich 2010; Vybíral 2008; Gluskin 1984)

**Sources**: [Pinkus 1985](https://doi.org/10.1007/978-3-642-69894-1), *n-Widths in Approximation Theory*; [Diestel, Jarchow & Tonge 1995](https://doi.org/10.1017/cbo9780511526138), *Absolutely Summing Operators*; [Foucart, Pajor, Rauhut & Ullrich 2010](https://doi.org/10.1016/j.jco.2010.04.004), *The Gelfand widths of ℓ_p-balls for 0 &lt; p ≤ 1*; [Vybíral 2008](https://doi.org/10.1016/j.jco.2008.01.002), *Widths of embeddings in function spaces*; [Gluskin 1984](https://doi.org/10.1070/sm1984v048n01abeh002667), *Norms of random matrices and widths of finite-dimensional sets*


### Gaussian Integration by Parts and Kahane–Gordon Interpolation

`PaperLib.Analysis.OperatorIdeal.GelfandBernstein.GaussianComparison` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/GelfandBernstein/GaussianComparison.lean) · 8 public theorems · 1 definitions · 840 lines

This module defines the product standard Gaussian probability measure `stdGaussianPi` on `α → ℝ`, proves one-dimensional and multivariate Gaussian integration by parts (Stein's lemma), and establishes the Kahane–Gordon Gaussian interpolation inequality for `C²` observables with uniformly bounded first and second partial derivatives, all under standard Lean axioms.

**Main definitions**

- `PaperLib.NormedSpace.stdGaussianPi`: product standard Gaussian probability measure $\mathcal{N}(0, 1)^{\otimes \alpha}$ on `α → ℝ`.

**Main results**

- `PaperLib.NormedSpace.integral_mul_gaussianReal_eq_integral_deriv`: 1D Stein's lemma.
- `PaperLib.NormedSpace.integral_coord_mul_stdGaussianPi`: multivariate Gaussian integration by parts on `α → ℝ`.
- `PaperLib.NormedSpace.gaussian_interpolation_le`: Kahane–Gordon Gaussian interpolation inequality.
- *:
- `\label{lem:oi-gb-stein-ibp}`: `integral_mul_gaussianReal_eq_integral_deriv`, `integral_coord_mul_stdGaussianPi`.
- `\label{thm:oi-gb-gaussian-interp}`: `gaussian_interpolation_le`.

**Literature-linked results**

- *theorem, close match* — Gaussian integration by parts (Stein's lemma) and Kahane-Gordon smooth Gaussian interpolation proved under standard Lean axioms. (8 declarations; Gordon 1985; Vershynin 2018)

**Sources**: [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability*; [Gordon 1985](https://doi.org/10.1007/bf02759761), *Some inequalities for Gaussian processes and applications*


### Gaussian Random Sections for High-Codimension $\ell_p^N / \ell_q^N$ Widths

`PaperLib.Analysis.OperatorIdeal.GelfandBernstein.GaussianSection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/GelfandBernstein/GaussianSection.lean) · 1 public theorems · 0 definitions · 851 lines

This module constructs deterministic injective linear sections $S : (\mathrm{Fin}\,k \to \mathbb{R}) \to (\mathrm{Fin}\,N \to \mathbb{R})$ in the high-codimension regime $1 \le k \le N / K_0$ (for $1 < p \le 2 \le q < \infty$) whose images simultaneously satisfy a sharp lower bound in $\ell_p^N$ and upper bound in $\ell_q^N$. The construction uses Gaussian Lipschitz concentration (`Dvoretzky.lean`) and volumetric sphere nets (`TauCeti.Analysis.Normed.Module.CoveringNumber`), under standard Lean axioms.

**Main results**

- `PaperLib.NormedSpace.exists_gaussian_section_lp_lq`: for $1 < p \le 2 \le q < \infty$, existence of $K_0 \ge 1$ and $C > 0$ such that whenever $1 \le k$ and $K_0 k \le N$, there exists an injective linear map $S$ obeying $\|S a\|_q \le C \max(N^{1/q - 1/p}, \sqrt{k} N^{-1/p}) \|S a\|_p$.
- *:
- `\label{thm:oi-gb-gaussian-section}`: `exists_gaussian_section_lp_lq`.

**Literature-linked results**

- *theorem, exact match* — Existence of a high-codimension Gaussian random section for 1 &lt; p &lt;= 2 &lt;= q &lt; infinity proved under standard Lean axioms. (1 declaration; Gluskin 1984; Vybíral 2008)

**Sources**: [Pinkus 1985](https://doi.org/10.1007/978-3-642-69894-1), *n-Widths in Approximation Theory*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability*; [Gluskin 1984](https://doi.org/10.1070/sm1984v048n01abeh002667), *Norms of random matrices and widths of finite-dimensional sets*; [Vybíral 2008](https://doi.org/10.1016/j.jco.2008.01.002), *Widths of embeddings in function spaces*


### Gordon's Escape Through a Mesh and Low $M^*$-Estimate for $\ell_p^N \to \ell_2^N$

`PaperLib.Analysis.OperatorIdeal.GelfandBernstein.GordonEscape` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/GelfandBernstein/GordonEscape.lean) · 2 public theorems · 0 definitions · 828 lines

This module proves Gordon's escape-through-a-mesh theorem (1988) from `gordon_gaussian_minmax` and derives the Low $M^*$-estimate upper bound for finite-dimensional Gelfand numbers $c_m(\mathrm{id} : \ell_p^N(\mathbb{R}) \to \ell_2^N(\mathbb{R}))$ ($1 < p \le 2$), under standard Lean axioms.

**Main results**

- `PaperLib.NormedSpace.gordon_escape_through_mesh`: Gordon's escape-through-a-mesh theorem.
- `PaperLib.NormedSpace.gelfandNumber_lpFin_two_real_le`: Low $M^*$-estimate yielding a real `m × N` matrix whose kernel obeys `‖x‖₂ ≤ C_p min(1, N^(1 - 1/p) m^(-1/2)) ‖x‖_p`.
- *:
- `\label{thm:oi-gb-gordon-escape}`: `gordon_escape_through_mesh`, `gelfandNumber_lpFin_two_real_le`.

**Literature-linked results**

- *theorem, exact match* — Gordon's escape through a mesh theorem (1988; Vershynin 2018, Cor. 9.2.6) and resulting l_p^N to l_2^N Gelfand width upper bound proved under standard Lean axioms. (2 declarations; Gordon 1985; Vershynin 2018)

**Sources**: [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability*; [Gordon 1985](https://doi.org/10.1007/bf02759761), *Some inequalities for Gaussian processes and applications*


### Gordon's Finite Gaussian Min-Max Comparison Inequality

`PaperLib.Analysis.OperatorIdeal.GelfandBernstein.GordonMinMax` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/GelfandBernstein/GordonMinMax.lean) · 2 public theorems · 7 definitions · 886 lines

This module introduces the smooth $\beta$-soft-min-max approximation `softMinMax` and proves Gordon's finite Gaussian min-max comparison theorem (1985) via `gaussian_interpolation_le`, under standard Lean axioms.

**Main definitions**

- `PaperLib.NormedSpace.softMinMax`: smooth $\beta$-soft-min-max functional on `ι × κ → ℝ`.

**Main results**

- `PaperLib.NormedSpace.gordon_gaussian_minmax`: Gordon's finite Gaussian min-max inequality.
- *:
- `\label{thm:oi-gb-gordon-minmax}`: `softMinMax`, `gordon_gaussian_minmax`.

**Literature-linked results**

- *theorem, exact match* — Gordon's Gaussian min-max inequality (1985, Theorem 1.1) proved under standard Lean axioms. (2 declarations; Gordon 1985)

**Sources**: [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability*; [Gordon 1985](https://doi.org/10.1007/bf02759761), *Some inequalities for Gaussian processes and applications*


### Kolmogorov-Number Calculus, Metric-Surjection Invariance, and Hilbert–Schmidt Spectral

`PaperLib.Analysis.OperatorIdeal.GelfandBernstein.KolmogorovCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/GelfandBernstein/KolmogorovCalculus.lean) · 17 public theorems · 1 definitions · 882 lines

Extraction

**Main declarations**

- `ContinuousLinearMap.kolmogorovNumber_add_index_le`: mixed-index subadditivity `d_{m+n}(S + T) ≤ d_m(S) + d_n(T)`.
- `ContinuousLinearMap.opNNNorm_comp_eq_of_ball_subset_image`, `ContinuousLinearMap.kolmogorovNumber_comp_of_ball_subset_image`, `ContinuousLinearMap.kolmogorovNumber_comp_of_ball_subset_image_closedBall`, `ContinuousLinearMap.kolmogorovNumber_comp_of_closedBall_subset_image`, `ContinuousLinearMap.kolmogorovNumber_comp_mkQL`, `ContinuousLinearMap.kolmogorovNumber_comp_of_comp_eq_id`: metric-surjection invariance for operator norms and Kolmogorov numbers.
- `ContinuousLinearMap.singularValue_self_comp_adjoint`, `ContinuousLinearMap.singularValue_adjoint_comp_self`, `ContinuousLinearMap.mem_hilbertSchmidt_iff_comp_adjoint_mem_traceClass`, `ContinuousLinearMap.mem_hilbertSchmidt_iff_adjoint_comp_mem_traceClass`, `ContinuousLinearMap.sq_hilbertSchmidtNorm_eq_nuclearENorm_self_comp_adjoint`, `ContinuousLinearMap.sq_hilbertSchmidtNorm_eq_tsum_inner_self_comp_adjoint`: Hilbert–Schmidt vs. trace-class equivalence and squared-norm trace identity.
- `ContinuousLinearMap.exists_countable_orthonormal_svd_of_hilbertSchmidt`: countable compact SVD spectral extraction and Parseval identity for Hilbert–Schmidt operators.
- `ContinuousLinearMap.exists_kolmogorovNumber_add_index_witness_euclidFinTwo`, `ContinuousLinearMap.exists_kolmogorovNumber_comp_surjection_witness_euclidFinTwo`: finite-dimensional witnesses on `EuclideanSpace ℝ (Fin 2)`.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Kolmogorov-Number Calculus, Metric-Surjection Invariance, and Hilbert–Schmidt Spectral. (17 declarations; Pietsch 1974; Carl 1981; Carl & Pajor 1988)

**Sources**: [Pinkus 1985](https://doi.org/10.1007/978-3-642-69894-1), *n-Widths in Approximation Theory*; [Diestel, Jarchow & Tonge 1995](https://doi.org/10.1017/cbo9780511526138), *Absolutely Summing Operators*; [Pietsch 1974](https://doi.org/10.4064/sm-51-3-201-223), *s-Numbers of operators in Banach spaces*; [Carl 1981](https://doi.org/10.1016/0022-1236(81)90076-8), *Entropy numbers, s-numbers, and eigenvalue problems*; [Carl & Pajor 1988](https://doi.org/10.1007/bf01394273), *Gelfand numbers of operators with values in a Hilbert space*


### Pietsch's Approximation-to-Gelfand and Approximation-to-Kolmogorov Inequalities

`PaperLib.Analysis.OperatorIdeal.GelfandBernstein.Pietsch` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/GelfandBernstein/Pietsch.lean) · 8 public theorems · 0 definitions · 242 lines

Over $\mathbb{R}$ or $\mathbb{C}$, the approximation numbers $a_n(T)$ of any bounded linear operator $T : E \to F$ between normed spaces are universally bounded above in terms of its Gelfand numbers $c_n(T)$ and Kolmogorov numbers $d_n(T)$ with factor $1 + \sqrt{n}$ (hence $2\sqrt{n}$ for $n \ge 1$). The Gelfand bound combines topological closure of finite-codimension subspaces with the Garling–Gordon projection theorem, while the Kolmogorov bound applies the Kadec–Snobar projection theorem to finite-dimensional subspaces of the codomain. Together with the three-dimensional operators `ContinuousLinearMap.banachSeparationOp` ($\ell_\infty^3(\mathbb{R}) \to \ell_2^3(\mathbb{R})$) and `ContinuousLinearMap.banachSeparationDualOp` ($\ell_2^3(\mathbb{R}) \to \ell_1^3(\mathbb{R})$), this exhibits nontrivial strict separation sandwiched inside Pietsch's universal bound under standard Lean axioms.

**Main declarations**

- `ContinuousLinearMap.singularValue_le_one_add_sqrt_mul_gelfandNumber`, `ContinuousLinearMap.singularValue_le_two_sqrt_mul_gelfandNumber`: Pietsch's universal upper bounds $a_n(T) \le (1 + \sqrt{n})\,c_n(T)$ and (for $n \ge 1$) $a_n(T) \le 2\sqrt{n}\,c_n(T)$.
- `ContinuousLinearMap.singularValue_le_one_add_sqrt_mul_kolmogorovNumber`, `ContinuousLinearMap.singularValue_le_two_sqrt_mul_kolmogorovNumber`: Pietsch's universal upper bounds $a_n(T) \le (1 + \sqrt{n})\,d_n(T)$ and (for $n \ge 1$) $a_n(T) \le 2\sqrt{n}\,d_n(T)$.
- `ContinuousLinearMap.singularValue_le_one_add_sqrt_mul_min_gelfandNumber_kolmogorovNumber`, `ContinuousLinearMap.singularValue_le_two_sqrt_mul_min_gelfandNumber_kolmogorovNumber`: combined upper bounds against $\min(c_n(T), d_n(T))$.
- `ContinuousLinearMap.banachSeparationOp_gelfandNumber_one_lt_singularValue_and_le_pietsch`, `ContinuousLinearMap.banachSeparationDualOp_kolmogorovNumber_one_lt_singularValue_and_le_pietsch`: explicit three-dimensional sandwich witnesses at $n = 1$.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Pietsch's Approximation-to-Gelfand and Approximation-to-Kolmogorov Inequalities. (8 declarations; Pietsch 1974; Carl 1981; Carl & Pajor 1988)

**Sources**: [Pinkus 1985](https://doi.org/10.1007/978-3-642-69894-1), *n-Widths in Approximation Theory*; [Diestel, Jarchow & Tonge 1995](https://doi.org/10.1017/cbo9780511526138), *Absolutely Summing Operators*; [Pietsch 1974](https://doi.org/10.4064/sm-51-3-201-223), *s-Numbers of operators in Banach spaces*; [Carl 1981](https://doi.org/10.1016/0022-1236(81)90076-8), *Entropy numbers, s-numbers, and eigenvalue problems*; [Carl & Pajor 1988](https://doi.org/10.1007/bf01394273), *Gelfand numbers of operators with values in a Hilbert space*


### Sharp Lower Bounds for Quasi-Banach Finite Sequence-Space Gelfand Widths

`PaperLib.Analysis.OperatorIdeal.GelfandBernstein.QuasiLpLower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/GelfandBernstein/QuasiLpLower.lean) · 1 public theorems · 0 definitions · 1,444 lines

This module proves the sharp lower bound of the Foucart–Pajor–Rauhut–Ullrich (2010) finite-dimensional Gelfand-width theorem for `id : ℓ_p^N(𝕜) → ℓ_q^N(𝕜)` across the full quasi-Banach range `0 < p ≤ 1`, `p < q ≤ 2` over any `[RCLike 𝕜]` field (`ℝ` or `ℂ`), completely under standard Lean axioms.

**Main results**

- `PaperLib.NormedSpace.lpFin_fpru_lower_bound`: sharp lower bound for `0 < p ≤ 1`, `p < q ≤ 2`.

**Literature-linked results**

- *theorem, exact match* — Foucart-Pajor-Rauhut-Ullrich finite-dimensional Gelfand width lower bound for 0 &lt; p &lt;= 1, p &lt; q &lt;= 2 proved under standard Lean axioms. (1 declaration; Foucart, Pajor, Rauhut & Ullrich 2010)

**Sources**: [Pinkus 1985](https://doi.org/10.1007/978-3-642-69894-1), *n-Widths in Approximation Theory*; [Diestel, Jarchow & Tonge 1995](https://doi.org/10.1017/cbo9780511526138), *Absolutely Summing Operators*; [Foucart, Pajor, Rauhut & Ullrich 2010](https://doi.org/10.1016/j.jco.2010.04.004), *The Gelfand widths of ℓ_p-balls for 0 &lt; p ≤ 1*


### Sharp Upper Bounds for Quasi-Banach Finite Sequence-Space Gelfand Widths

`PaperLib.Analysis.OperatorIdeal.GelfandBernstein.QuasiLpUpper` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/GelfandBernstein/QuasiLpUpper.lean) · 1 public theorems · 0 definitions · 872 lines

This module proves the sharp upper bound of the Foucart–Pajor–Rauhut–Ullrich (2010) finite-dimensional Gelfand-width theorem for `id : ℓ_p^N(𝕜) → ℓ_q^N(𝕜)` across the full quasi-Banach range `0 < p ≤ 1`, `p < q ≤ 2` over any `[RCLike 𝕜]` field (`ℝ` or `ℂ`), completely under standard Lean axioms.

**Main results**

- `PaperLib.NormedSpace.lpFin_fpru_upper_bound`: sharp upper bound for `0 < p ≤ 1`, `p < q ≤ 2`.

**Literature-linked results**

- *theorem, exact match* — Foucart-Pajor-Rauhut-Ullrich finite-dimensional Gelfand width upper bound for 0 &lt; p &lt;= 1, p &lt; q &lt;= 2 proved under standard Lean axioms. (1 declaration; Foucart, Pajor, Rauhut & Ullrich 2010)

**Sources**: [Pinkus 1985](https://doi.org/10.1007/978-3-642-69894-1), *n-Widths in Approximation Theory*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability*; [Foucart, Pajor, Rauhut & Ullrich 2010](https://doi.org/10.1016/j.jco.2010.04.004), *The Gelfand widths of ℓ_p-balls for 0 &lt; p ≤ 1*


### Rademacher Sections for High-Codimension $\ell_1^N / \ell_\infty^N$ Widths

`PaperLib.Analysis.OperatorIdeal.GelfandBernstein.RademacherSection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/GelfandBernstein/RademacherSection.lean) · 2 public theorems · 2 definitions · 1,449 lines

This module constructs deterministic $\pm 1$ matrices $A \in \{-1, 1\}^{N \times k}$ in the high-codimension regime $1 \le k \le N / 1000$ whose image embeds $\ell_2^k$ into $\ell_1^N$ with distortion $O(1)$ while keeping all row entries bounded by $\sqrt{k}$, as well as sparse Rademacher restricted bi-Lipschitz matrices $A \in \{-1, 1\}^{m \times N}$ on all $s$-sparse vectors. This finite-sum probabilistic construction supplies the sharp $q = \infty$ upper bound in the Gluskin–Kashin–Vybíral finite-dimensional Gelfand-width theorem and the $0 < p \le 1$ upper bound in the Foucart–Pajor–Rauhut–Ullrich theorem without requiring measure-theoretic product spaces.

**Main results**

- `PaperLib.NormedSpace.exists_rademacher_section_l1_linfty`: for $1 \le k$ and $1000 k \le N$, there exists $A : \mathrm{Fin}\,N \to \mathrm{Fin}\,k \to \mathbb{R}$ such that for every $a \in \mathbb{R}^k$,
- $\max_i |(A a)_i| \le \sqrt{k} \|a\|_2$, and
- $\frac{1}{80} N \|a\|_2 \le \sum_i |(A a)_i|$.
- `PaperLib.NormedSpace.exists_rademacher_sparse_embedding`: for $1 \le m$, $1 \le s \le N$ with $\binom{N}{s} 641^s e^{-m/25} < 1/2$, there exists $A : \mathrm{Fin}\,m \to \mathrm{Fin}\,N \to \mathbb{R}$ satisfying $\frac{1}{80}\sqrt{m}\|z\|_2 \le \|A z\|_2 \le 4\sqrt{m}\|z\|_2$ for every $s$-sparse vector $z \in \mathbb{R}^N$.
- *:
- `\label{thm:oi-gb-rademacher-section}`: `exists_rademacher_section_l1_linfty`.
- `\label{thm:oi-gb-rademacher-sparse}`: `exists_rademacher_sparse_embedding`.

**Literature-linked results**

- *theorem, exact match* — Existence of a high-codimension Rademacher section with sharp l_1 to l_infty bound proved under standard Lean axioms. (1 declaration; Gluskin 1984; Vybíral 2008)
- *theorem, close match* — Sparse Rademacher restricted bi-Lipschitz matrix theorem proved under standard Lean axioms. (1 declaration; Foucart, Pajor, Rauhut & Ullrich 2010)

**Sources**: [Pinkus 1985](https://doi.org/10.1007/978-3-642-69894-1), *n-Widths in Approximation Theory*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability*; [Gluskin 1984](https://doi.org/10.1070/sm1984v048n01abeh002667), *Norms of random matrices and widths of finite-dimensional sets*; [Vybíral 2008](https://doi.org/10.1016/j.jco.2008.01.002), *Widths of embeddings in function spaces*; [Foucart, Pajor, Rauhut & Ullrich 2010](https://doi.org/10.1016/j.jco.2010.04.004), *The Gelfand widths of ℓ_p-balls for 0 &lt; p ≤ 1*


### Three-Dimensional Banach-Space $s$-Number Separation

`PaperLib.Analysis.OperatorIdeal.GelfandBernstein.Separation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/GelfandBernstein/Separation.lean) · 14 public theorems · 3 definitions · 497 lines

Exact evaluation of $(b_1, c_1, d_1, a_1)$ on the three-dimensional operator `ContinuousLinearMap.banachSeparationOp` ($\ell_\infty^3(\mathbb{R}) \to \ell_2^3(\mathbb{R})$) and its transpose `ContinuousLinearMap.banachSeparationDualOp` ($\ell_2^3(\mathbb{R}) \to \ell_1^3(\mathbb{R})$), proving the strict separations $b_1(B) = c_1(B) = \sqrt{2} < \sqrt{8/3} = d_1(B) = a_1(B)$ and $b_1(B^\top) = d_1(B^\top) = \sqrt{2} < \sqrt{8/3} = c_1(B^\top) = a_1(B^\top)$.

**Main declarations**

- `ContinuousLinearMap.banachSeparationOp`, `ContinuousLinearMap.banachSeparationOp_def`, `ContinuousLinearMap.banachSeparationOp_apply`: the 3D operator $(x_0, x_1, x_2) \mapsto (x_0 + x_1, x_0 + x_2, x_1 + x_2)$ from $\ell_\infty^3(\mathbb{R})$ to $\ell_2^3(\mathbb{R})$.
- `ContinuousLinearMap.banachSeparationDualOp`, `ContinuousLinearMap.banachSeparationDualOp_def`, `ContinuousLinearMap.banachSeparationDualOp_apply`: the 3D dual operator $\ell_2^3(\mathbb{R}) \to \ell_1^3(\mathbb{R})$.
- `ContinuousLinearMap.bernsteinNumber_banachSeparationOp_one`, `ContinuousLinearMap.gelfandNumber_banachSeparationOp_one`, `ContinuousLinearMap.kolmogorovNumber_banachSeparationOp_one`, `ContinuousLinearMap.singularValue_banachSeparationOp_one`, `ContinuousLinearMap.gelfandNumber_banachSeparationOp_one_lt_kolmogorovNumber`: exact values and strict separation $c_1(B) < d_1(B)$ at $\sqrt{2} < \sqrt{8/3}$.
- `ContinuousLinearMap.gelfandNumber_banachSeparationDualOp_one`, `ContinuousLinearMap.singularValue_banachSeparationDualOp_one`, `ContinuousLinearMap.kolmogorovNumber_banachSeparationDualOp_one`, `ContinuousLinearMap.bernsteinNumber_banachSeparationDualOp_one`, `ContinuousLinearMap.kolmogorovNumber_banachSeparationDualOp_one_lt_gelfandNumber`: exact values and strict separation $d_1(B^\top) < c_1(B^\top)$ at $\sqrt{2} < \sqrt{8/3}$.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Three-Dimensional Banach-Space s-Number Separation. (14 declarations; Pietsch 1974; Carl 1981; Carl & Pajor 1988)

**Sources**: [Pinkus 1985](https://doi.org/10.1007/978-3-642-69894-1), *n-Widths in Approximation Theory*; [Diestel, Jarchow & Tonge 1995](https://doi.org/10.1017/cbo9780511526138), *Absolutely Summing Operators*; [Pietsch 1974](https://doi.org/10.4064/sm-51-3-201-223), *s-Numbers of operators in Banach spaces*; [Carl 1981](https://doi.org/10.1016/0022-1236(81)90076-8), *Entropy numbers, s-numbers, and eigenvalue problems*; [Carl & Pajor 1988](https://doi.org/10.1007/bf01394273), *Gelfand numbers of operators with values in a Hilbert space*


### Lower Bounds for Finite-Dimensional Banach Sequence-Space Gelfand Numbers

`PaperLib.Analysis.OperatorIdeal.GelfandBernstein.SequenceLowerBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/GelfandBernstein/SequenceLowerBounds.lean) · 3 public theorems · 2 definitions · 1,460 lines

This module proves all lower bounds in the Vybíral (2008) / Gluskin (1983) / Kashin (1977) characterization of Gelfand numbers `c_m(id : ℓ_p^N(𝕜) → ℓ_q^N(𝕜))` over an arbitrary `RCLike 𝕜` field (`ℝ` or `ℂ`), completely under standard Lean axioms:

1. **Universal Hölder lower bound** (`1 ≤ p ≤ q ≤ ∞`, `m < N`): `c_m ≥ N^(1/q - 1/p)`.
2. **Hahn–Banach trace–Frobenius lower bound** (`1 ≤ p ≤ 2 ≤ q ≤ ∞`, `1 ≤ m < N`): `c_m ≥ (1 / 2) * min 1 (N^(1 - 1/p) * m^(-1/2)) * √(1 - m/N)`.
3. **$s$-sparse sign-vector averaging lower bound** (`1 < p < q ≤ 2`, `1 ≤ m < N`): `c_m ≥ c_{p,q} * (min 1 (N^(1 - 1/p) * m^(-1/2))) ^ ((1/p - 1/q) / (1/p - 1/2))`.

**Main results**

- `PaperLib.NormedSpace.lpFin_holder_lower_bound`: universal Hölder lower bound.
- `PaperLib.NormedSpace.lpFin_trace_frobenius_lower_bound`: Hahn–Banach trace–Frobenius lower bound covering `1 ≤ p ≤ 2 ≤ q ≤ ∞`.
- `PaperLib.NormedSpace.lpFin_sparse_sign_lower_bound`: sharp lower bound for `1 < p < q ≤ 2`.
- *:
- `\label{lem:oi-gb-holder-lower}`: `lpFin_holder_lower_bound`.
- `\label{lem:oi-gb-trace-frobenius-lower}`: `lpFin_trace_frobenius_lower_bound`.
- `\label{thm:oi-gb-sparse-sign-lower}`: `lpFin_sparse_sign_lower_bound`.

**Literature-linked results**

- *theorem, exact match* — Holder, trace-Frobenius, and Gluskin sparse-sign Gelfand width lower bounds for l_p^N to l_q^N proved under standard Lean axioms. (3 declarations; Vybíral 2008; Gluskin 1984)

**Sources**: [Pinkus 1985](https://doi.org/10.1007/978-3-642-69894-1), *n-Widths in Approximation Theory*; [Diestel, Jarchow & Tonge 1995](https://doi.org/10.1017/cbo9780511526138), *Absolutely Summing Operators*; [Vybíral 2008](https://doi.org/10.1016/j.jco.2008.01.002), *Widths of embeddings in function spaces*; [Gluskin 1984](https://doi.org/10.1070/sm1984v048n01abeh002667), *Norms of random matrices and widths of finite-dimensional sets*


### Upper Bounds for Finite-Dimensional Banach Sequence-Space Gelfand Numbers

`PaperLib.Analysis.OperatorIdeal.GelfandBernstein.SequenceUpperBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/GelfandBernstein/SequenceUpperBounds.lean) · 2 public theorems · 0 definitions · 830 lines

This module proves all upper bounds in the Vybíral (2008) / Gluskin (1983) / Kashin (1977) characterization of Gelfand numbers `c_m(id : ℓ_p^N(𝕜) → ℓ_q^N(𝕜))` in the Banach range `1 < p ≤ 2` over an arbitrary `RCLike 𝕜` field (`ℝ` or `ℂ`), completely under standard Lean axioms:

1. **Range `1 < p < q ≤ 2`**: combines Gordon's Low $M^*$-estimate (`gelfandNumber_lpFin_two_real_le` in `GordonEscape.lean`) with Hölder interpolation between `ℓ_p^N` and `ℓ_2^N` and real-to-`RCLike` lifting.
2. **Range `1 < p ≤ 2 ≤ q ≤ ∞`**:
- In the low-codimension regime `N < K (N - m)`, reduces directly to `q = 2`.
- In the high-codimension regime `N ≥ K (N - m)` with `q = ∞`, uses the Rademacher `ℓ_1 / ℓ_∞` section theorem (`exists_rademacher_section_l1_linfty` in `RademacherSection.lean`).
- In the high-codimension regime `N ≥ K (N - m)` with finite `2 ≤ q < ∞`, uses the Gaussian section theorem (`exists_gaussian_section_lp_lq` in `GaussianSection.lean`).

**Main results**

- `PaperLib.NormedSpace.lpFin_upper_lt_two`: sharp upper bound for `1 < p < q ≤ 2`.
- `PaperLib.NormedSpace.lpFin_upper_ge_two`: sharp upper bound for `1 < p ≤ 2 ≤ q ≤ ∞`.
- *:
- `\label{thm:oi-gb-upper-lt-two}`: `lpFin_upper_lt_two`.
- `\label{thm:oi-gb-upper-ge-two}`: `lpFin_upper_ge_two`.

**Literature-linked results**

- *theorem, exact match* — Full Banach-range Gelfand width upper bounds (1 &lt; p &lt; q &lt;= 2 and 1 &lt; p &lt;= 2 &lt;= q &lt;= infinity) over R and C proved under standard Lean axioms. (2 declarations; Vybíral 2008; Gluskin 1984; Vershynin 2018)

**Sources**: [Pinkus 1985](https://doi.org/10.1007/978-3-642-69894-1), *n-Widths in Approximation Theory*; [Diestel, Jarchow & Tonge 1995](https://doi.org/10.1017/cbo9780511526138), *Absolutely Summing Operators*; [Vybíral 2008](https://doi.org/10.1016/j.jco.2008.01.002), *Widths of embeddings in function spaces*; [Gluskin 1984](https://doi.org/10.1070/sm1984v048n01abeh002667), *Norms of random matrices and widths of finite-dimensional sets*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability*


### Faithful Density States, KMS Inner Product, and Gibbs States

`PaperLib.Analysis.OperatorIdeal.GibbsState` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/GibbsState.lean) · 82 public theorems · 15 definitions · 1,040 lines

This module develops operator-ideal foundations for faithful density states, fractional powers of positive trace-class operators, the symmetric Kubo–Martin–Schwinger (KMS) inner product and contractive KMS embedding `ι₂ : 𝒯₂(H) →L[ℂ] 𝒯₁(H)`, Boltzmann operators `e^{-β T}` for lower-bounded self-adjoint operators `T` via Borel functional calculus, Gibbs density states, Bohr frequencies, singleton spectral projections, and trace-class order intervals.

**Main declarations**

- `PaperLib.OperatorIdeal.IsFaithfulDensityState`: density state with trivial kernel.
- `PaperLib.OperatorIdeal.stateRpow`, `PaperLib.OperatorIdeal.stateSqrtHS`: fractional powers `ω ^ s` and the Hilbert–Schmidt square root `ω^{1/2}`.
- `PaperLib.OperatorIdeal.kmsInner`: the symmetric KMS sesquilinear form `Tr(ω^{1/2} X† ω^{1/2} Y)`.
- `PaperLib.OperatorIdeal.kmsEmbedding`: the bounded linear map `x ↦ ω^{1/4} x ω^{1/4}` from `HilbertSchmidtOp ℂ H H` into `PaperLib.OperatorIdeal.TraceClassEnd H`.
- `PaperLib.OperatorIdeal.boltzmannSymbol`, `PaperLib.OperatorIdeal.boltzmannOperator`: bounded Borel symbol and functional-calculus operator `e^{-β T}` for a lower-bounded self-adjoint operator `T`.
- `PaperLib.OperatorIdeal.IsGibbsTraceClass`, `PaperLib.OperatorIdeal.boltzmannTraceClass`, `PaperLib.OperatorIdeal.partitionFunction`, `PaperLib.OperatorIdeal.gibbsDensityState`: trace-class Gibbs states, with general finite-dimensional and summable-eigenbasis sufficient criteria.
- `PaperLib.OperatorIdeal.bohrFrequencies`, `PaperLib.OperatorIdeal.spectralProjAt`, `PaperLib.OperatorIdeal.orderInterval`: spectral transition frequencies, point spectral projections, and order intervals.

**Sources**: [Reed & Simon 1972](https://doi.org/10.1016/b978-0-12-585001-8.x5001-6), *Methods of Modern Mathematical Physics*; [Simon 2010](https://doi.org/10.1090/surv/120), *Trace Ideals and Their Applications*; [Fagnola & Rebolledo 2003](https://doi.org/10.1007/s00440-003-0268-0), *Transience and recurrence of quantum Markov semigroups*; [Cipriani & Sauvageot 2003](https://doi.org/10.1016/s0022-1236(03)00085-5), *Derivations as square roots of Dirichlet forms*; [Davies 1989](https://doi.org/10.1017/cbo9780511566158), *Heat Kernels and Spectral Theory*


### Grothendieck's Inequality, the Real Grothendieck Constant, and Krivine Rounding

`PaperLib.Analysis.OperatorIdeal.GrothendieckConstant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/GrothendieckConstant.lean) · 55 public theorems · 11 definitions · 1,077 lines

This module constructs the real Grothendieck constant `grothendieckConstant` (`K_G`) under standard Lean axioms atop the discrete sign optimum `signOpt` and Hilbert-space relaxation `hilbertOpt` from `PaperLib.Analysis.OperatorIdeal.GrothendieckOptima`. It establishes the universal optimality and characterization of `grothendieckConstant`, proves Krivine's pure and mixed Gaussian rounding theorems together with Krivine's classical hyperplane upper bound `grothendieckConstant ≤ π / (2 * log (1 + √2))`, derives the qualitative Gaussian-truncation bound `grothendieckConstant ≤ 8`, Grothendieck's inequality over arbitrary real inner product spaces, and the classical `1 < √2 ≤ K_G` (CHSH) lower bounds.

**Main definitions**

- `PaperLib.Grothendieck.IsGrothendieckBound`: universal upper-bound predicate for Grothendieck's inequality across all finite real matrices.
- `PaperLib.Grothendieck.grothendieckConstant`: the real Grothendieck constant `K_G`, defined as the infimum of all valid Grothendieck bounds.
- `PaperLib.Grothendieck.IsOddSignFun`: odd measurable Gaussian sign partition `ℝ^k → ℝ` taking values in `{-1, 1}` almost everywhere with respect to standard Gaussian measure.
- `PaperLib.Grothendieck.gaussianCorr`: arcsine-normalized Gaussian correlation function `H_{f,g}(t) = (π / 2) * 𝔼[f(X) g(Y)]` for `t`-correlated standard Gaussian vectors `(X, Y)`.
- `PaperLib.Grothendieck.IsInverseMajorantAdmissible`: inverse-majorant admissibility of a parameter `γ > 0` for a correlation function `H` via a power series `∑ r, a r * z ^ r`.
- `PaperLib.Grothendieck.realSign`, `PaperLib.Grothendieck.hyperplaneSign`: odd sign function on `ℝ` and the associated one-dimensional hyperplane rounding partition.
- `PaperLib.Grothendieck.krivineRadius`, `PaperLib.Grothendieck.krivineBound`: classical hyperplane admissibility radius `log (1 + √2) = arsinh 1` and Krivine bound `π / (2 * log (1 + √2))`.

**Main results**

- `PaperLib.Grothendieck.gaussianCorr_eq_tsum_hermiteCoeff`: Mehler–Hermite series representation of `gaussianCorr f g t` on `[-1, 1]`.
- `PaperLib.Grothendieck.grothendieckConstant_le_of_mixed_krivine`: mixed Krivine tensor-power preprocessing and Gaussian projection theorem (`K_G ≤ π / (2 * γ)`).
- `PaperLib.Grothendieck.grothendieckConstant_le_of_krivine`: pure Krivine rounding theorem.
- `PaperLib.Grothendieck.gaussianCorr_hyperplaneSign`: Grothendieck's arcsine identity `H_{sgn, sgn}(t) = arcsin t` for `|t| ≤ 1`.
- `PaperLib.Grothendieck.grothendieckConstant_le_krivineBound`: Krivine's classical upper bound `grothendieckConstant ≤ π / (2 * log (1 + √2))`.
- `PaperLib.Grothendieck.grothendieckConstant_le_eight`: Gaussian-truncation upper bound `grothendieckConstant ≤ 8`.
- `PaperLib.Grothendieck.hilbertOpt_le_grothendieckConstant_mul_signOpt` and `PaperLib.Grothendieck.abs_sum_inner_le_grothendieckConstant_mul_signOpt`: Grothendieck's inequality with sharp constant `grothendieckConstant`.
- `PaperLib.Grothendieck.grothendieckConstant_le_iff_fin` and `PaperLib.Grothendieck.grothendieckConstant_le_iff_univ`: universal characterizations of upper bounds on `grothendieckConstant`.
- `PaperLib.Grothendieck.sqrt_two_le_grothendieckConstant` and `PaperLib.Grothendieck.one_lt_grothendieckConstant`: CHSH lower bound `1 < √2 ≤ K_G`.

**Literature-linked results**

- *theorem, exact match* — Krivine's pure and mixed Gaussian rounding theorems, Grothendieck's arcsine identity, Krivine's hyperplane upper bound, Gaussian truncation bound &lt;= 8, optimality characterizations, and 1 &lt; sqrt(2) &lt;= K_G lower bounds. (55 declarations; Pisier 2011; Krivine 1979; Braverman, Makarychev, Makarychev & Naor 2013)

**Sources**: [Pisier 2001](https://doi.org/10.1007/b55674), *Similarity Problems and Completely Bounded Maps*; [Paulsen 2003](https://doi.org/10.1017/cbo9780511546631), *Completely Bounded Maps and Operator Algebras*; [Pisier 2011](https://doi.org/10.1090/s0273-0979-2011-01348-9), *Grothendieck's Theorem, past and present*; [Krivine 1979](https://doi.org/10.1016/0001-8708(79)90017-3), *Constantes de Grothendieck et fonctions de type positif sur les sphères*; [Braverman, Makarychev, Makarychev & Naor 2013](https://doi.org/10.1017/fmp.2013.4), *The Grothendieck constant is strictly smaller than Krivine's bound*


### Discrete Sign Optimum and Hilbert-Space Relaxation for Real Matrices

`PaperLib.Analysis.OperatorIdeal.GrothendieckOptima` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/GrothendieckOptima.lean) · 42 public theorems · 3 definitions · 925 lines

This module develops the two canonical bilinear optima underlying Grothendieck's inequality for finite real matrices `A : Matrix μ ν ℝ`:

1. The discrete bilinear sign optimum `PaperLib.Grothendieck.signOpt`, defined as the maximum of `|∑ i, ∑ j, A i j * (x i * y j)|` over sign vectors `x : μ → {-1, 1}`, `y : ν → {-1, 1}`, together with its equivalence to the `ℓ_∞` unit-cube scalar supremum `|x i| ≤ 1, |y j| ≤ 1`, finitary attainment, definiteness, homogeneity, and symmetry under negation, transposition, and bijective reindexing.
2. The Hilbert unit-sphere (semidefinite programming) relaxation `PaperLib.Grothendieck.hilbertOpt`, defined as the supremum of `|∑ i, ∑ j, A i j * ⟪u i, w j⟫_ℝ|` over finite-dimensional Euclidean unit vectors. Using compactness of closed unit balls in `EuclideanSpace ℝ (μ ⊕ ν)` and coordinatewise boundary dilation onto the unit sphere, we prove that `hilbertOpt A` coincides with `A.innerProductSup`, attains its value on the unit sphere in `EuclideanSpace ℝ (Fin (Fintype.card μ + Fintype.card ν))` whenever `0 < Fintype.card μ + Fintype.card ν`, and dominates unit-ball inner-product bilinear forms in every real inner product space.
3. Exact evaluation of both optima on the `2 × 2` Hadamard (CHSH) matrix `!![(1 : ℝ), 1; 1, -1]`, giving `signOpt = 2` and `hilbertOpt = 2 * √2`.

**Main definitions**

- `PaperLib.Grothendieck.IsSignVec`: predicate that every coordinate of `x : μ → ℝ` lies in `{-1, 1}`.
- `PaperLib.Grothendieck.signOpt`: discrete bilinear sign optimum `max_{x, y ∈ {-1, 1}} |∑ i, ∑ j, A i j * (x i * y j)|`.
- `PaperLib.Grothendieck.hilbertOpt`: Hilbert unit-sphere bilinear optimum `sup_{d, ‖u_i‖ = ‖w_j‖ = 1} |∑ i, ∑ j, A i j * ⟪u i, w j⟫_ℝ|`.

**Main results**

- `PaperLib.Grothendieck.exists_isSignVec_eq_signOpt`: attainment of `signOpt A` by sign vectors.
- `PaperLib.Grothendieck.abs_sum_le_signOpt_of_abs_le_one` and `PaperLib.Grothendieck.signOpt_eq_sSup_scalar`: equivalence of `signOpt A` with the scalar `[-1, 1]` unit-cube supremum.
- `PaperLib.Grothendieck.hilbertOpt_eq_innerProductSup`: identification `hilbertOpt A = A.innerProductSup` for all finite index types.
- `PaperLib.Grothendieck.exists_unit_attainment_hilbertOpt`: spherical attainment of `hilbertOpt A` in dimension `Fintype.card μ + Fintype.card ν` whenever `0 < Fintype.card μ + Fintype.card ν`.
- `PaperLib.Grothendieck.abs_sum_inner_le_hilbertOpt`: domination of unit-ball bilinear forms in any real inner product space by `hilbertOpt A`.
- `PaperLib.Grothendieck.signOpt_le_hilbertOpt`: relaxation inequality `signOpt A ≤ hilbertOpt A`.
- `PaperLib.Grothendieck.signOpt_hadamardTwo` and `PaperLib.Grothendieck.hilbertOpt_hadamardTwo`: exact values `2` and `2 * √2` on the `2 × 2` Hadamard matrix.

**Literature-linked results**

- *theorem, exact match* — Equivalence of signOpt with scalar supremum, identification of hilbertOpt with Matrix.innerProductSup, spherical attainment, invariances, and exact evaluation on the 2x2 Hadamard witness. (42 declarations; Pisier 2011; Krivine 1979; Braverman, Makarychev, Makarychev & Naor 2013)

**Sources**: [Pisier 2001](https://doi.org/10.1007/b55674), *Similarity Problems and Completely Bounded Maps*; [Paulsen 2003](https://doi.org/10.1017/cbo9780511546631), *Completely Bounded Maps and Operator Algebras*; [Pisier 2011](https://doi.org/10.1090/s0273-0979-2011-01348-9), *Grothendieck's Theorem, past and present*; [Krivine 1979](https://doi.org/10.1016/0001-8708(79)90017-3), *Constantes de Grothendieck et fonctions de type positif sur les sphères*; [Braverman, Makarychev, Makarychev & Naor 2013](https://doi.org/10.1017/fmp.2013.4), *The Grothendieck constant is strictly smaller than Krivine's bound*


### Hilbert–Schmidt Operator Hilbert Space and Banach Algebra Structure

`PaperLib.Analysis.OperatorIdeal.HilbertSchmidtAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/HilbertSchmidtAlgebra.lean) · 39 public theorems · 13 definitions · 858 lines

For complete Hilbert spaces `E` and `F` over `𝕜` (`ℝ` or `ℂ`), `TauCeti` models the Banach space of Hilbert–Schmidt operators as the gauge carrier `((TauCeti.OperatorIdealFamily.hilbertSchmidt 𝕜).operatorGauge E F).Carrier`. This module upgrades that canonical carrier (`HilbertSchmidtOp 𝕜 E F`) to:

1. a complete **Hilbert space** (`InnerProductSpace 𝕜`, `CompleteSpace`) with inner product `⟪S, T⟫_𝕜 = S.toContinuousLinearMap.hilbertSchmidtInner T.toContinuousLinearMap = Tr(S† ∘L T)`,
2. a **Banach $*$-algebra** (`NonUnitalNormedRing`, `IsScalarTower`, `SMulCommClass`, `StarRing`) on `HilbertSchmidtOp 𝕜 H H` under operator composition and Hilbert-space adjoint, with `‖S * T‖ ≤ ‖S‖ * ‖T‖`, `‖star S‖ = ‖S‖`, and the Hilbert–Schmidt adjoint identities,
3. the **orthonormal matrix-unit Hilbert basis** `{e_{ij} = |e_i⟩⟨e_j|}` of `HilbertSchmidtOp 𝕜 H H` attached to any `HilbertBasis ι 𝕜 H`, satisfying `e_{ij} * e_{kl} = δ_{j,k} e_{il}` and `star e_{ij} = e_{ji}`,
4. the **metric approximation property** for every complete Hilbert space `H`, and
5. the **isometric projective-tensor / trace-class identifications** for complete Hilbert spaces `H₁, H₂`:
- `CompletedProjectiveTensor 𝕜 (StrongDual 𝕜 H₁) H₂ ≃ₗᵢ[𝕜] TraceClassOp 𝕜 H₁ H₂` (linear),
- `CompletedProjectiveTensor 𝕜 H₁ H₂ ≃ₗᵢ⋆[𝕜] TraceClassOp 𝕜 H₁ (HilbertDual 𝕜 H₂)` (conjugate-linear, sending `x ⊗ₜ y` to `z ↦ ⟪x, z⟫ • ⟪y, ·⟫`, i.e. `θ(x ⊗ y)(z)(w) = ⟪x, z⟫ * ⟪y, w⟫` in Mathlib's conjugate-linear-first inner product).

**Main declarations**

- `PaperLib.OperatorIdeal.HilbertSchmidtOp`, `PaperLib.OperatorIdeal.TraceClassOp`: canonical abbreviations for the `TauCeti` Hilbert–Schmidt and trace-class Banach carriers.
- `PaperLib.OperatorIdeal.HilbertSchmidtOp.instInner`, `PaperLib.OperatorIdeal.HilbertSchmidtOp.instInnerProductSpace`, `PaperLib.OperatorIdeal.HilbertSchmidtOp.instNonUnitalNormedRing`, `PaperLib.OperatorIdeal.HilbertSchmidtOp.instStarRing`: Hilbert space and Banach $*$-algebra structures on `HilbertSchmidtOp 𝕜 H H`.
- `PaperLib.OperatorIdeal.HilbertSchmidtOp.rankOne`, `PaperLib.OperatorIdeal.HilbertSchmidtOp.matrixUnit`, `PaperLib.OperatorIdeal.HilbertSchmidtOp.matrixUnit_mul`, `PaperLib.OperatorIdeal.HilbertSchmidtOp.matrixUnit_star`, `PaperLib.OperatorIdeal.HilbertSchmidtOp.matrixUnitHilbertBasis`: rank-one operators and matrix-unit Hilbert basis of `HilbertSchmidtOp 𝕜 H H`.
- `PaperLib.OperatorIdeal.ConjSpace`: conjugate normed vector space $\overline{V}$ of a normed `𝕜`-space.
- `PaperLib.OperatorIdeal.hasMetricApproximationProperty_hilbertSpace`: every complete Hilbert space has the metric approximation property.
- `PaperLib.OperatorIdeal.projectiveTensorDualEquivTraceClass`: canonical `𝕜`-linear isometric equivalence `CompletedProjectiveTensor 𝕜 (StrongDual 𝕜 H₁) H₂ ≃ₗᵢ[𝕜] TraceClassOp 𝕜 H₁ H₂`.
- `PaperLib.OperatorIdeal.completedProjectiveTensorConjEquiv`: conjugate-linear isometric equivalence `CompletedProjectiveTensor 𝕜 E F ≃ₗᵢ⋆[𝕜] CompletedProjectiveTensor 𝕜 E' F'` induced by conjugate-linear isometries `E ≃ₗᵢ⋆[𝕜] E'` and `F ≃ₗᵢ⋆[𝕜] F'`.
- `PaperLib.OperatorIdeal.projectiveTensorConjEquivTraceClassDual`: canonical conjugate-linear isometric equivalence `CompletedProjectiveTensor 𝕜 H₁ H₂ ≃ₗᵢ⋆[𝕜] TraceClassOp 𝕜 H₁ (HilbertDual 𝕜 H₂)`.

**Sources**: [Simon 2010](https://doi.org/10.1090/surv/120), *Trace Ideals and Their Applications*; [Conway 1985](https://doi.org/10.1007/978-1-4757-3828-5), *A Course in Functional Analysis*; [Pełczyński 1967](https://doi.org/10.4064/sm-28-3-355-360), *A characterization of Hilbert-Schmidt operators*; [Gohberg & Kreĭn 1969](https://doi.org/10.1090/mmono/018), *Introduction to the Theory of Linear Nonselfadjoint Operators in Hilbert Space*


### Hilbert–Schmidt Block Matrices and Matrix Amplifications

`PaperLib.Analysis.OperatorIdeal.HilbertSchmidtBlock` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/HilbertSchmidtBlock.lean) · 24 public theorems · 7 definitions · 608 lines

This module develops `n × n` Hilbert–Schmidt block-matrix decompositions on `PiLp 2 (fun _ : Fin n ↦ H)`, `n`-fold matrix amplifications of trace-class reference operators `τ_n ⊗ ω`, and the canonical unitary identification `H ≃ₗᵢ[ℂ] PiLp 2 (fun _ : Fin 1 ↦ H)` intertwining the functional-calculus positive part, truncation, and adjoint operations.

**Main declarations**

- `PaperLib.OperatorIdeal.finOneEquiv`, `PaperLib.OperatorIdeal.finOneEquiv_apply`, `PaperLib.OperatorIdeal.finOneEquiv_symm_apply`: canonical isometric identification for `n = 1`.
- `PaperLib.OperatorIdeal.matrixAmplifyState`: `n`-fold amplified state `τ_n ⊗ ω` preserving positivity, trace, density-state normalization, and faithfulness.
- `PaperLib.OperatorIdeal.hsBlockEntry`, `PaperLib.OperatorIdeal.hsOfBlock`, `PaperLib.OperatorIdeal.norm_sq_eq_sum_hsBlockEntry`: block-entry extraction, block reconstruction, and the Pythagorean Hilbert–Schmidt norm identity.
- `PaperLib.OperatorIdeal.continuous_finOne_conjStarAlgEquiv`, `PaperLib.OperatorIdeal.finOne_hsOfBlock_toCLM`, `PaperLib.OperatorIdeal.finOne_matrixAmplifyState_toCLM`, `PaperLib.OperatorIdeal.finOne_stateSqrtHS`, `PaperLib.OperatorIdeal.finOne_hsPosPart`, `PaperLib.OperatorIdeal.finOne_hsTruncate`, `PaperLib.OperatorIdeal.finOne_star`: intertwining lemmas at `n = 1`.

**Sources**: [Bhatia 1997](https://doi.org/10.1007/978-1-4612-0653-8), *Matrix Analysis*; [Horn & Johnson 1991](https://doi.org/10.1017/cbo9780511840371), *Topics in Matrix Analysis*; [Paulsen 2003](https://doi.org/10.1017/cbo9780511546631), *Completely Bounded Maps and Operator Algebras*; [Simon 2010](https://doi.org/10.1090/surv/120), *Trace Ideals and Their Applications*


### Hilbert–Schmidt Operator Ideal Bridges, Adjoint, Composition, and Tensor Isomorphism

`PaperLib.Analysis.OperatorIdeal.HilbertSchmidtEquiv` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/HilbertSchmidtEquiv.lean) · 45 public theorems · 6 definitions · 532 lines

Develops the operator-ideal, adjoint, two-sided composition, rank-one calculus, finite-rank approximation, real completed Hilbert tensor isomorphism, and scalar/sequence-space benchmark witnesses on the canonical Hilbert–Schmidt carrier `TauCeti.HilbertSchmidtOp 𝕜 E F`, building directly on `PaperLib.Analysis.OperatorIdeal.MultilinearHilbertSchmidt` and `PaperLib.Analysis.LocallyCompactQuantumGroups.HilbertTensor.Basic`.

**Main declarations**

- Operator-norm pointwise bound, finite sums, trace identity, and compactness (`TauCeti.HilbertSchmidtOp`): `norm_apply_le`, `toContinuousLinearMap_sum`, `inner_eq_operatorTrace`, `isCompactOperator`.
- Column coordinate evaluation and inner-product preservation (`TauCeti.HilbertSchmidtOp`): `columnEquiv_apply`, `columnEquiv_apply_self`, `inner_columnEquiv`.
- Conjugate-linear isometric adjoint (`TauCeti.HilbertSchmidtOp`): `adjoint`, `adjoint_def`, `toContinuousLinearMap_adjoint`, `adjoint_symm`, `adjoint_adjoint`, `norm_adjoint`, `adjoint_inner_left`, `adjoint_inner_right`.
- Composition functoriality and pre-composition equivalence (`TauCeti.HilbertSchmidtOp`): `postComp_apply`, `postComp_id`, `postComp_comp`, `preComp_apply`, `preComp_id`, `preComp_comp`, `preCompEquiv`, `coe_preCompEquiv`, `toContinuousLinearMap_preCompEquiv`, `preCompEquiv_apply`, `preCompEquiv_symm`, `preCompEquiv_symm_apply`.
- Rank-one calculus and sequential finite-rank approximation (`TauCeti.HilbertSchmidtOp`): `rankOne_apply`, `inner_rankOne_left`, `inner_rankOne_right`, `adjoint_rankOne`, `postComp_rankOne`, `preComp_rankOne`, `topologicalClosure_span_rankOne`, `exists_seq_tendsto_finiteRank`.
- Completed real Hilbert tensor isomorphism (`TauCeti.HilbertSchmidtOp`): `inner_rankOne_real`, `tensorEquivReal`, `tensorEquivReal_tmul`, `tensorEquivReal_symm_rankOne`, `inner_tensorEquivReal`, `eq_tensorEquivReal_of_tmul`.
- Scalar and sequence-space benchmark witnesses (`ContinuousLinearMap`, `TauCeti.HilbertSchmidtOp`): `ContinuousLinearMap.isHilbertSchmidt_id_scalar`, `TauCeti.HilbertSchmidtOp.idScalar`, `TauCeti.HilbertSchmidtOp.idScalar_def`, `TauCeti.HilbertSchmidtOp.toContinuousLinearMap_idScalar`, `TauCeti.HilbertSchmidtOp.idScalar_apply`, `TauCeti.HilbertSchmidtOp.idScalar_eq_rankOne`, `TauCeti.HilbertSchmidtOp.norm_idScalar`, `ContinuousLinearMap.not_isHilbertSchmidt_id_lp`.

**Sources**: [Simon 2010](https://doi.org/10.1090/surv/120), *Trace Ideals and Their Applications*; [Halmos 1982](https://doi.org/10.1007/978-1-4684-9330-6), *A Hilbert Space Problem Book*; [Pełczyński 1967](https://doi.org/10.4064/sm-28-3-355-360), *A characterization of Hilbert-Schmidt operators*; [Defant & Floret 1993](https://doi.org/10.1016/s0304-0208(08)x7019-7), *Tensor Norms and Operator Ideals*; [Gohberg & Kreĭn 1969](https://doi.org/10.1090/mmono/018), *Introduction to the Theory of Linear Nonselfadjoint Operators in Hilbert Space*


### Hilbert–Schmidt Integral Isometry, Unitary Trace Invariance, Truncation, and Positive Trace

`PaperLib.Analysis.OperatorIdeal.HilbertSchmidtTrace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/HilbertSchmidtTrace.lean) · 41 public theorems · 1 definitions · 1,119 lines

This module develops core Hilbert–Schmidt and trace-class operator-ideal theory on Hilbert spaces over `[RCLike 𝕜]` under standard Lean axioms:

1. **Exact Hilbert–Schmidt energy, norm, inner product, and composition trace of $L^2$-kernel integral operators**: using the pointwise conjugated Hilbert basis `PaperLib.MeasureTheory.hilbertBasisStar`, the integral operator assignment `MeasureTheory.hilbertSchmidtIntegralCLM` is an isometry identifying `L²(μ ⊗ ν; 𝕜)` with the Hilbert–Schmidt ideal `𝒮₂(L²(ν), L²(μ))`, preserving Hilbert–Schmidt inner products, making compositions of two $L^2$-kernel operators trace-class and nuclear, and evaluating their canonical operator trace as the swapped kernel product and iterated integrals. Separable-source variants requiring only `[SFinite ν]` are also included.
2. **Singular-value tail bounds and rank-`k` Hilbert–Schmidt truncation**: antitone summable sequence tail inequalities lift to arbitrary trace-class operators `T : E →L[𝕜] F`, yielding `T.hilbertSchmidtNorm ≤ T.nuclearENorm.toReal` and rank-`≤ k` approximations `T_k` with `(T - T_k).hilbertSchmidtNorm ≤ (1 / (2 * Real.sqrt k)) * T.nuclearENorm.toReal`.
3. **Positive trace-class operators**: spectral diagonalization identifies `T.operatorTrace` with `T.nuclearENorm.toReal` for positive trace-class endomorphisms `T : H →L[𝕜] H`, yielding `‖(S ∘L V).operatorTrace‖ ≤ ‖S‖ * RCLike.re V.operatorTrace` and nonnegativity for compositions of positive operators.
4. **Unitary conjugation invariance and trace linearity**: conjugation by a linear isometric equivalence `U : H₁ ≃ₗᵢ[𝕜] H₂` preserves Hilbert–Schmidt status, Hilbert–Schmidt norm, trace-class and nuclear membership, and canonical operator trace, together with linearity of `operatorTrace` on differences of trace-class operators.

**Main definitions**

- `PaperLib.MeasureTheory.hilbertBasisStar`: pointwise conjugate of a Hilbert basis of `Lp 𝕜 2 μ`.

**Main results**

- `PaperLib.MeasureTheory.hilbertBasisStar_apply`, `PaperLib.MeasureTheory.hilbertBasisStar_def`, `PaperLib.MeasureTheory.isHilbertSchmidt_hilbertSchmidtIntegralCLM`, `PaperLib.MeasureTheory.hilbertSchmidtIntegralCLM_comp_mem_traceClass`, `PaperLib.MeasureTheory.hilbertSchmidtIntegralCLM_comp_mem_nuclearOperators`, `PaperLib.MeasureTheory.integrable_kernel_mul_swap`, `PaperLib.MeasureTheory.inner_prod_star_eq_inner_hilbertSchmidtIntegralCLM`, `PaperLib.MeasureTheory.hilbertSchmidtEnergy_hilbertSchmidtIntegralCLM_eq`, `PaperLib.MeasureTheory.hilbertSchmidtNorm_hilbertSchmidtIntegralCLM`, `PaperLib.MeasureTheory.hilbertSchmidtIntegralCLM_injective`, `PaperLib.MeasureTheory.hilbertSchmidtIntegralCLM_injective_of_separable`, `PaperLib.MeasureTheory.existsUnique_hilbertSchmidtIntegralCLM_eq`, `PaperLib.MeasureTheory.hilbertSchmidtInner_hilbertSchmidtIntegralCLM`, `PaperLib.MeasureTheory.hilbertSchmidtInner_hilbertSchmidtIntegralCLM_of_separable`, `PaperLib.MeasureTheory.operatorTrace_comp_hilbertSchmidtIntegralCLM`, `PaperLib.MeasureTheory.operatorTrace_hilbertSchmidtIntegralCLM_comp`, `PaperLib.MeasureTheory.operatorTrace_hilbertSchmidtIntegralCLM_comp_of_separable`, `PaperLib.MeasureTheory.operatorTrace_hilbertSchmidtIntegralCLM_comp_iterated`, `PaperLib.MeasureTheory.operatorTrace_hilbertSchmidtIntegralCLM_comp_iterated_of_separable`.
- `PaperLib.Real.mul_le_sum_range_of_antitone`, `PaperLib.Real.mul_pred_le_sum_range_of_antitone`, `PaperLib.Real.tsum_tail_sq_le_sq_tsum_div_four_mul`, `PaperLib.Real.tsum_tail_pred_sq_le_sq_tsum_div`.
- `PaperLib.ContinuousLinearMap.sqrt_tsum_singularValue_tail_le`, `PaperLib.ContinuousLinearMap.sqrt_tsum_singularValue_tail_le_inv_sqrt`, `PaperLib.ContinuousLinearMap.sqrt_tsum_singularValue_pred_tail_le`, `PaperLib.ContinuousLinearMap.hilbertSchmidtNorm_le_nuclearENorm_toReal`, `PaperLib.ContinuousLinearMap.exists_rank_le_hilbertSchmidtNorm_sub_le`, `PaperLib.ContinuousLinearMap.exists_rank_le_hilbertSchmidtNorm_sub_le_inv_sqrt`.
- `PaperLib.ContinuousLinearMap.operatorTrace_eq_nuclearENorm_of_isPositive`, `PaperLib.ContinuousLinearMap.re_operatorTrace_eq_nuclearENorm_of_isPositive`, `PaperLib.ContinuousLinearMap.operatorTrace_eq_nuclearENorm_real_of_isPositive`, `PaperLib.ContinuousLinearMap.norm_operatorTrace_comp_le_of_isPositive`, `PaperLib.ContinuousLinearMap.re_operatorTrace_comp_nonneg_of_isPositive`.
- `PaperLib.ContinuousLinearMap.adjoint_linearIsometryEquiv`, `PaperLib.ContinuousLinearMap.hilbertSchmidtNorm_conj_linearIsometryEquiv`, `PaperLib.ContinuousLinearMap.isHilbertSchmidt_conj_linearIsometryEquiv_iff`, `PaperLib.ContinuousLinearMap.mem_traceClass_conj_linearIsometryEquiv_iff`, `PaperLib.ContinuousLinearMap.mem_nuclearOperators_conj_linearIsometryEquiv_iff`, `PaperLib.ContinuousLinearMap.operatorTrace_conj_linearIsometryEquiv`, `PaperLib.ContinuousLinearMap.operatorTrace_sub_of_mem_traceClass`.

**Literature-linked results**

- *theorem, close match* — Proves the exact L2-to-Hilbert-Schmidt isometric identity and composition trace formulas for integral operators, singular-value tail bounds and rank-k truncations, and positive trace-norm equality. (34 declarations; Ferreira & Menegatto 2009; Steinwart & Scovel 2012; Gohberg, Goldberg & Kaashoek 1990)
- *theorem, close match* — Proves unitary conjugation invariance of Hilbert-Schmidt status, Hilbert-Schmidt norm, trace-class and nuclear membership, and canonical operator trace, together with linearity of operatorTrace on differences. (7 declarations; Gohberg, Goldberg & Kaashoek 1990; Connes 1999)

**Sources**: [Simon 2010](https://doi.org/10.1090/surv/120), *Trace Ideals and Their Applications*; [Gohberg & Kreĭn 1969](https://doi.org/10.1090/mmono/018), *Introduction to the Theory of Linear Nonselfadjoint Operators in Hilbert Space*; [Paulsen & Raghupathi 2016](https://doi.org/10.1017/cbo9781316219232), *An Introduction to the Theory of Reproducing Kernel Hilbert Spaces*; [Ferreira & Menegatto 2009](https://doi.org/10.1007/s00020-009-1680-3), *Eigenvalues of Integral Operators Defined by Smooth Positive Definite Kernels*; [Steinwart & Scovel 2012](https://doi.org/10.1007/s00365-012-9153-3), *Mercer’s Theorem on General Domains: On the Interaction between Measures, Kernels, and RKHSs*; [Gohberg, Goldberg & Kaashoek 1990](https://doi.org/10.1007/978-3-0348-7509-7), *Classes of Linear Operators Vol. I*; [Connes 1999](https://doi.org/10.1007/s000290050042), *Trace formula in noncommutative geometry and the zeros of the Riemann zeta function*


### Compact and Hilbert–Schmidt Hoffman–Wielandt Inequalities

`PaperLib.Analysis.OperatorIdeal.HoffmanWielandtCompact` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/HoffmanWielandtCompact.lean) · 20 public theorems · 0 definitions · 1,183 lines

Establishes the infinite-dimensional Hoffman–Wielandt (Mirsky) singular-value and eigenvalue perturbation inequalities for Hilbert–Schmidt operators on arbitrary Hilbert spaces over `ℝ` or `ℂ`, together with `L²` integral-kernel specializations on compact measure spaces and intervals `[a, b]`, under standard Lean axioms.

**Main declarations**

- **Decreasing singular values of rank-one expansions**:
- `ContinuousLinearMap.singularValue_eq_of_antitone_hasSum_rankOne`: for an orthonormal rank-one expansion `T = ∑' k, ev k • rankOne (u k) (u k)` with antitone nonnegative `ev : ℕ → ℝ`, `(T.singularValue k : ℝ) = ev k`.
- `ContinuousLinearMap.isHilbertSchmidt_iff_summable_sq_of_hasSum_rankOne` and `ContinuousLinearMap.sq_hilbertSchmidtNorm_eq_tsum_sq_of_hasSum_rankOne`: Hilbert–Schmidt characterization and squared norm formula for orthonormal rank-one expansions.
- **Hilbert–Schmidt Hoffman–Wielandt inequalities**:
- `ContinuousLinearMap.sum_range_singularValue_sub_sq_le_sq_hilbertSchmidtNorm_sub`: for any Hilbert–Schmidt operators `T, S : E →L[𝕜] F` and `K : ℕ`, `∑ k ∈ Finset.range K, (σ_k(T) - σ_k(S))² ≤ ‖T - S‖_{HS}²`.
- `ContinuousLinearMap.summable_singularValue_sub_sq` and `ContinuousLinearMap.tsum_singularValue_sub_sq_le_sq_hilbertSchmidtNorm_sub`: the `ℓ²` series bound `∑' k, (σ_k(T) - σ_k(S))² ≤ ‖T - S‖_{HS}²`.
- `ContinuousLinearMap.sum_range_abs_singularValue_sub_le_sqrt_mul_hilbertSchmidtNorm`: Cauchy–Schwarz `ℓ¹` truncation bound `∑_{k < K} |σ_k(T) - σ_k(S)| ≤ √K ‖T - S‖_{HS}`.
- `ContinuousLinearMap.sum_range_singularValue_sub_sq_le_of_sub_isHilbertSchmidt` and `ContinuousLinearMap.tsum_eigenvalue_sub_sq_le_of_hasSum_rankOne`, `ContinuousLinearMap.sum_range_abs_eigenvalue_sub_le_of_hasSum_rankOne`: variants assuming `T` and `T - S` are Hilbert–Schmidt or given by antitone rank-one expansions.
- **Integral-kernel spectral perturbation and trace identities**:
- `MeasureTheory.sum_range_singularValue_sub_sq_hilbertSchmidtIntegralCLM_le`, `MeasureTheory.tsum_singularValue_sub_sq_hilbertSchmidtIntegralCLM_le`, `MeasureTheory.sum_range_abs_singularValue_sub_hilbertSchmidtIntegralCLM_le`.
- `MeasureTheory.sq_norm_toLp_continuousMap_eq_integral_sq`, `MeasureTheory.sq_norm_toLp_continuousMap_Icc_eq_intervalIntegral`, `MeasureTheory.tsum_singularValue_hilbertSchmidtIntegralCLM_eq_intervalIntegral`, `MeasureTheory.tsum_sq_singularValue_hilbertSchmidtIntegralCLM_eq_intervalIntegral`, `MeasureTheory.sum_range_abs_singularValue_sub_continuousMap_Icc_le`.
- **Non-vacuity and sharpness witnesses**:
- `ContinuousLinearMap.exists_hoffmanWielandt_equality_witness_lp_real`: infinite-dimensional diagonal operators on `ℓ²(ℕ, ℝ)` attaining exact equality.
- `ContinuousLinearMap.exists_hoffmanWielandt_strict_witness_fin_two`: non-commuting positive operators on `ℝ²` exhibiting strict inequality.

**Sources**: [Bhatia 1997](https://doi.org/10.1007/978-1-4612-0653-8), *Matrix Analysis*; [Horn & Johnson 1991](https://doi.org/10.1017/cbo9780511840371), *Topics in Matrix Analysis*; [Hoffman & Wielandt 1953](https://doi.org/10.1215/s0012-7094-53-02004-3), *The variation of the spectrum of a normal matrix*; [Birman & Solomyak 2003](https://doi.org/10.1007/s00020-003-1157-8), *Double Operator Integrals in a Hilbert Space*


### All-Order Weak Schatten Bounds for Spatially Localized Fourier Multipliers

`PaperLib.Analysis.OperatorIdeal.HomogeneousAsymptotics.AllOrderBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/HomogeneousAsymptotics/AllOrderBounds.lean) · 11 public theorems · 3 definitions · 1,285 lines

On $\mathbb{R}^d$ (`EuclideanSpace ℝ (Fin d)`, $d \ge 1$), we establish weak-Schatten bounds of **arbitrary** order $\tau > 0$ ($p = d / \tau \in (0, \infty)$, including trace-class and sub-trace-class regimes $0 < p \le 2$) for spatially localized scalar and operator-valued $L^2$ Fourier multipliers by summing the single band-limited shell bound (`MeasureTheory.Lp.exists_singularValue_indicator_fourierMultiplierCLM_shell_le`) over $4^j$-dyadic frequency shells:

1. **$4^j$-Dyadic shell summation**: choosing Sobolev order $l = 2 d (2 \lceil \tau \rceil + 1)$ and decomposing any symbol satisfying $\|m(\eta)\| \le M (1 + \|\eta\|^2)^{-\tau / 2}$ into shells $B(0, 4^j) \setminus B(0, 4^{j-1})$ ($0 \le j \le J$) plus the high-frequency tail $B(0, 4^J)^c$, the singular-value budget $k_j = 4^{j d} 2^{J - j}$ cancels all factors of $4^j$ identically and sums geometrically to give $\mathbf{1}_S \circ T_m \in \mathcal{S}_{d/\tau, \infty}$ for **all** $\tau > 0$ and **all** $d \ge 1$.
2. **Asymptotic cobounded big-$O$, little-$o$, collar, and operator-valued corollaries**:
- Big-$O$ decay $\|m(\eta)\| \le M_0 \|\eta\|^{-\tau}$ on $\{\|\eta\| \ge R\}$ implies $\mathbf{1}_S \circ T_m \in \mathcal{S}_{d/\tau, \infty}$.
- Little-$o$ decay $\|m(\eta)\| \cdot \|\eta\|^\tau \to 0$ as $\|\eta\| \to \infty$ implies $\mathbf{1}_S \circ T_m \in \mathcal{S}_{d/\tau, \infty}^0$.
- Factorization $\mathbf{1}_S \circ T_m \circ \mathbf{1}_{Q'} = (\mathbf{1}_S \circ \langle D \rangle^{-s}) \circ (T_{\langle \cdot \rangle^s m} \circ \mathbf{1}_{Q'})$ with $s = \min(\tau / 2, d / 4) < d / 2$ combines Cwikel's small-volume factor $(\mathrm{vol}\;S)^{s / d}$ with the all-order bound on $Q'$.
- Matrix-entry expansion lifts all three bounds to `operatorFourierMultiplierCLM` between finite-dimensional Hilbert fibers.

**Main declarations**

- `MeasureTheory.Lp.exists_weakSchattenENorm_indicator_fourierMultiplierCLM_japanese_le`: all-order $\mathcal{S}_{d/\tau, \infty}$ bound under Japanese-bracket symbol decay.
- `MeasureTheory.Lp.exists_weakSchattenENorm_indicator_fourierMultiplierCLM_le`, `MeasureTheory.Lp.exists_weakSchattenENorm_fourierMultiplierCLM_indicator_le`: all-order $\mathcal{S}_{d/\tau, \infty}$ bounds under large-frequency homogeneous decay.
- `MeasureTheory.Lp.memWeakSchattenZero_indicator_fourierMultiplierCLM_of_cobounded`, `MeasureTheory.Lp.memWeakSchattenZero_fourierMultiplierCLM_indicator_of_cobounded`: $\mathcal{S}_{d/\tau, \infty}^0$ membership for $o(\|\eta\|^{-\tau})$ symbols.
- `MeasureTheory.Lp.exists_collar_weakSchattenENorm_indicator_fourierMultiplierCLM_japanese_le`, `MeasureTheory.Lp.exists_collar_weakSchattenENorm_indicator_fourierMultiplierCLM_le`: all-order two-sided bounds with small-volume factor $(\mathrm{vol}\;S)^{\min(\tau / 2, d / 4) / d}$.
- `MeasureTheory.Lp.exists_weakSchattenENorm_indicator_operatorFourierMultiplierCLM_le`, `MeasureTheory.Lp.memWeakSchattenZero_indicator_operatorFourierMultiplierCLM_of_cobounded`, `MeasureTheory.Lp.exists_collar_weakSchattenENorm_indicator_operatorFourierMultiplierCLM_le`: operator-valued lifts for finite-dimensional Hilbert fibers.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in All-Order Weak Schatten Bounds for Spatially Localized Fourier Multipliers. (11 declarations; Birman & Solomyak 1977; Heil, Ramanathan & Topiwala 1997; Lord, Sedaev & Sukochev 2005)

**Sources**: [Birman & Solomjak 1987](https://doi.org/10.1007/978-94-009-4586-9), *Spectral Theory of Self-Adjoint Operators in Hilbert Space*; [Hörmander 2009](https://doi.org/10.1007/978-3-642-00136-9), *The Analysis of Linear Partial Differential Operators IV*; [Birman & Solomyak 1977](https://doi.org/10.1070/rm1977v032n01abeh001592), *Estimates of Singular Numbers of Integral Operators*; [Heil, Ramanathan & Topiwala 1997](https://doi.org/10.1006/jfan.1997.3127), *Singular Values of Compact Pseudodifferential Operators*; [Lord, Sedaev & Sukochev 2005](https://doi.org/10.1016/j.jfa.2005.01.002), *Dixmier traces as singular symmetric functionals and applications to measurable operators*


### Band-Limited Convolution Kernels and Single-Shell Singular-Value Bounds

`PaperLib.Analysis.OperatorIdeal.HomogeneousAsymptotics.BandLimitedShell` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/HomogeneousAsymptotics/BandLimitedShell.lean) · 2 public theorems · 0 definitions · 1,039 lines

Establishes the single band-limited frequency-shell singular-value bound on $\mathbb{R}^d$ (`EuclideanSpace ℝ (Fin d)`, $d \ge 1$) that underpins all-order weak-Schatten estimates for spatially localized Fourier multipliers:

1. **Finite-sum Ky Fan subadditivity** (`ContinuousLinearMap.singularValue_sum_le`): if $\sum_{i \in s} k_i \le n$, then $s_n\bigl(\sum_{i \in s} T_i\bigr) \le \sum_{i \in s} s_{k_i}(T_i)$.
2. **Convolution representation of integrable $L^2$ multipliers** (`MeasureTheory.Lp.coeFn_fourierMultiplierCLM_of_integrable`): for $g \in L^\infty \cap L^1$ and $u \in L^2 \cap L^1$, $T_g u(x) = \int (\mathcal{F}^{-1} g)(x - y) u(y)\,dy$ a.e.
3. **Gram + Birman–Solomyak Sobolev-kernel shell bound** (`MeasureTheory.Lp.exists_singularValue_indicator_fourierMultiplierCLM_shell_le`): if $m_0 \in L^\infty(\mathbb{R}^d)$ vanishes a.e. outside $B(0, \Lambda)$ ($\Lambda \ge 1$) with $\|m_0(\eta)\| \le M_0$ a.e. and $S \subseteq \mathbb{R}^d$ is bounded measurable, then for every Sobolev order $l \in \mathbb{N}$ the Gram operator $$(\mathbf{1}_S \circ T_{m_0}) (\mathbf{1}_S \circ T_{m_0})^\dagger = \mathbf{1}_S \circ T_{|m_0|^2} \circ \mathbf{1}_S$$ equals $\mathcal{T}_K \circ \mathbf{1}_S$ with smooth compactly supported $y$-slices $K(x, y) = \mathbf{1}_S(x) (\mathcal{F}^{-1} |m_0|^2)(x - y) \chi_S(y)$ whose $L^2$ Sobolev $y$-energy of order $l$ is $O_{S, l}(\Lambda^{2l + d} M_0^4)$. Taking square roots yields $$s_k(\mathbf{1}_S \circ T_{m_0}) \le C_{S, l} M_0 \Lambda^{l / 2 + d / 4} (k + 1)^{-(1 / 4 + l / (2d))}.$$

**Main declarations**

- `ContinuousLinearMap.singularValue_sum_le`: finite-sum Ky Fan singular-value subadditivity.
- `MeasureTheory.Lp.coeFn_fourierMultiplierCLM_of_integrable`: convolution kernel identity on $L^1 \cap L^2$ inputs for $L^1 \cap L^\infty$ multipliers.
- `MeasureTheory.Lp.exists_singularValue_indicator_fourierMultiplierCLM_shell_le`: single band-limited shell singular-value bound via Gram + Birman–Solomyak Sobolev kernel.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Band-Limited Convolution Kernels and Single-Shell Singular-Value Bounds. (2 declarations; Birman & Solomyak 1977; Heil, Ramanathan & Topiwala 1997; Lord, Sedaev & Sukochev 2005)

**Sources**: [Birman & Solomjak 1987](https://doi.org/10.1007/978-94-009-4586-9), *Spectral Theory of Self-Adjoint Operators in Hilbert Space*; [Hörmander 2009](https://doi.org/10.1007/978-3-642-00136-9), *The Analysis of Linear Partial Differential Operators IV*; [Birman & Solomyak 1977](https://doi.org/10.1070/rm1977v032n01abeh001592), *Estimates of Singular Numbers of Integral Operators*; [Heil, Ramanathan & Topiwala 1997](https://doi.org/10.1006/jfan.1997.3127), *Singular Values of Compact Pseudodifferential Operators*; [Lord, Sedaev & Sukochev 2005](https://doi.org/10.1016/j.jfa.2005.01.002), *Dixmier traces as singular symmetric functionals and applications to measurable operators*


### Orthogonal Counting Additivity and Cube Weyl Asymptotics

`PaperLib.Analysis.OperatorIdeal.HomogeneousAsymptotics.CubeWeyl` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/HomogeneousAsymptotics/CubeWeyl.lean) · 7 public theorems · 0 definitions · 1,449 lines

Establishes Steps 1–2 of the Birman–Solomyak weak-Schatten Weyl asymptotics on $L^2(\mathbb{R}^d)$ ($d \ge 1$, $\tau > 0$, $p = d / \tau$):

1. **Orthogonal counting-function additivity & periodic adjoints**: exact counting-function additivity `ContinuousLinearMap.singularValueCount_sum_eq_of_pairwise_orthogonal`, additive weak-Schatten limits `ContinuousLinearMap.tendsto_asymptotic_sum_of_pairwise_orthogonal`, and right-side collar bounds via `adjoint_periodicCubeOperatorCLM`.
2. **Single-cube Weyl asymptotics (Step 1)**: on an open cube $Q = Q^\circ_{c, L}$, $\mathbf{1}_Q (B_0 T_{b(2\pi \cdot)} A_0) \mathbf{1}_Q - P_{c, L} \in \mathcal{S}_{d/\tau, \infty}^0$, transferring `periodicCubeAsymptotics_cutoffHomog` to `cubeAsymptotics_cutoffHomog`.
3. **Disjoint-cube off-diagonal pseudolocality & finite-union asymptotics (Step 2)**: for disjoint open cubes $Q_1, Q_2$, $\mathbf{1}_{Q_2} (B_0 T_{b(2\pi \cdot)} A_0) \mathbf{1}_{Q_1} \in \mathcal{S}_{d/\tau, \infty}^0$, so finite pairwise-disjoint cube families add their Weyl limits in `disjointCubesAsymptotics_cutoffHomog`.

**Main declarations**

- `ContinuousLinearMap.singularValueCount_sum_eq_of_pairwise_orthogonal`
- `ContinuousLinearMap.tendsto_asymptotic_sum_of_pairwise_orthogonal`
- `MeasureTheory.Lp.exists_right_collar_weakSchattenENorm_operatorFourierMultiplierCLM_le`
- `MeasureTheory.Lp.memWeakSchattenZero_openEuclideanCube_sub_periodic_cutoffHomog`
- `MeasureTheory.Lp.cubeAsymptotics_cutoffHomog`
- `MeasureTheory.Lp.memWeakSchattenZero_offDiagonal_openEuclideanCube_cutoffHomog`
- `MeasureTheory.Lp.disjointCubesAsymptotics_cutoffHomog`

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Orthogonal Counting Additivity and Cube Weyl Asymptotics. (7 declarations; Birman & Solomyak 1977; Heil, Ramanathan & Topiwala 1997; Lord, Sedaev & Sukochev 2005)

**Sources**: [Birman & Solomjak 1987](https://doi.org/10.1007/978-94-009-4586-9), *Spectral Theory of Self-Adjoint Operators in Hilbert Space*; [Hörmander 2009](https://doi.org/10.1007/978-3-642-00136-9), *The Analysis of Linear Partial Differential Operators IV*; [Birman & Solomyak 1977](https://doi.org/10.1070/rm1977v032n01abeh001592), *Estimates of Singular Numbers of Integral Operators*; [Heil, Ramanathan & Topiwala 1997](https://doi.org/10.1006/jfan.1997.3127), *Singular Values of Compact Pseudodifferential Operators*; [Lord, Sedaev & Sukochev 2005](https://doi.org/10.1016/j.jfa.2005.01.002), *Dixmier traces as singular symmetric functionals and applications to measurable operators*


### Global Birman–Solomyak Weyl Asymptotics for Homogeneous Multipliers

`PaperLib.Analysis.OperatorIdeal.HomogeneousAsymptotics.GlobalWeyl` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/HomogeneousAsymptotics/GlobalWeyl.lean) · 4 public theorems · 2 definitions · 1,373 lines

Establishes Steps 3–4 and the complete global theorem of Birman–Solomyak weak-Schatten Weyl asymptotics on $L^2(\mathbb{R}^d)$ for arbitrary dimension $d \ge 1$, decay order $\tau > 0$, and critical weak Schatten exponent $p = d / \tau$:

1. **General polar-coordinate sphere normalization (Step 4)**: `MeasureTheory.volume_real_homog_gt_one_eq_toSphere` evaluates $\mathrm{vol}\{\xi \in \mathbb{R}^d : f(\xi) > 1\} = d^{-1} \int_{\mathbb{S}^{d-1}} f(\omega)^{d/\tau}\,d\sigma(\omega)$ for arbitrary $d \ge 1$ and continuous nonnegative $(-\tau)$-homogeneous $f$.
2. **Global Weyl asymptotics for smooth cut-off homogeneous multipliers**: `MeasureTheory.Lp.weylAsymptotics_cutoffHomog` handles arbitrary continuous compactly supported matrix-valued border coefficients $A \in C_c(\mathbb{R}^d; \mathcal{L}(H_1, M_1))$ and $B \in C_c(\mathbb{R}^d; \mathcal{L}(M_2, H_2))$ via dyadic cube subdivision, uniform-continuity operator approximation in $\mathcal{S}_{p, \infty}$, and Riemann-sum convergence.
3. **Full Birman–Solomyak theorem (`\label{thm:oi-ha-prop-homo}`)**: `MeasureTheory.Lp.weylAsymptotics_operatorHomog` extends the asymptotics to any bounded symbol $X \in L^\infty(\mathbb{R}^d; \mathcal{L}(M_1, M_2))$ satisfying $\|\xi\|^\tau \|X(\xi) - X_\infty(\xi)\| \to 0$ as $\|\xi\| \to \infty$, proving both the superlevel-volume and spherical-integral formulas for $\Lambda_p(T)^p = \lambda_p(T)^p$.

**Main declarations**

- `MeasureTheory.volume_real_homog_gt_one_eq_toSphere`
- `MeasureTheory.Lp.compactSupportToBCF`, `MeasureTheory.Lp.compactSupportToBCF_apply`
- `MeasureTheory.Lp.weylAsymptotics_cutoffHomog`
- `MeasureTheory.Lp.weylAsymptotics_operatorHomog`

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Global Birman–Solomyak Weyl Asymptotics for Homogeneous Multipliers. (4 declarations; Birman & Solomyak 1977; Heil, Ramanathan & Topiwala 1997; Lord, Sedaev & Sukochev 2005)

**Sources**: [Birman & Solomjak 1987](https://doi.org/10.1007/978-94-009-4586-9), *Spectral Theory of Self-Adjoint Operators in Hilbert Space*; [Hörmander 2009](https://doi.org/10.1007/978-3-642-00136-9), *The Analysis of Linear Partial Differential Operators IV*; [Birman & Solomyak 1977](https://doi.org/10.1070/rm1977v032n01abeh001592), *Estimates of Singular Numbers of Integral Operators*; [Heil, Ramanathan & Topiwala 1997](https://doi.org/10.1006/jfan.1997.3127), *Singular Values of Compact Pseudodifferential Operators*; [Lord, Sedaev & Sukochev 2005](https://doi.org/10.1016/j.jfa.2005.01.002), *Dixmier traces as singular symmetric functionals and applications to measurable operators*


### Homogeneous Integral Operators and Fourier-Multiplier Factorization

`PaperLib.Analysis.OperatorIdeal.HomogeneousAsymptotics.IntegralBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/HomogeneousAsymptotics/IntegralBridge.lean) · 6 public theorems · 3 definitions · 581 lines

Develops the cutoff-free integral-operator interface and Fourier-multiplier reduction on $L^2(\mathbb{R}^d; H)$ ($d \ge 1$, $\alpha > -d$, $p = d / (d + \alpha) > 0$):

1. **Integrable operator convolution vs. Fourier multipliers**: constructs `MeasureTheory.Lp.integrableKernelConvCLM` via Schur's test and proves in `integrableKernelConvCLM_eq_operatorFourierMultiplierCLM` that it equals the operator Fourier multiplier with symbol $X_K(2\pi \cdot)$.
2. **Cutoff-free homogeneous integral operators and $\mathcal{S}_{p,\infty}^0$ reduction**: constructs `MeasureTheory.Lp.homogKernelIntegralCLM` directly on $L^2(\mathbb{R}^d; H_1) \to L^2(\mathbb{R}^d; H_2)$, proves its cutoff-free integral action `coeFn_homogKernelIntegralCLM`, identifies it with $M_B \circ T_{X_\zeta(2\pi \cdot)} \circ M_A$, and proves in `homogKernelIntegralCLM_sub_cutoffHomogFreq_memWeakSchattenZero` its $\mathcal{S}_{p,\infty}^0$ equivalence to the cut-off homogeneous multiplier for `homogPrincipalSymbol Φ`.

**Main declarations**

- `MeasureTheory.Lp.integrableKernelConvCLM`, `MeasureTheory.Lp.coeFn_integrableKernelConvCLM`, `MeasureTheory.Lp.memLp_fourier_integrableKernel_two_pi`, `MeasureTheory.Lp.integrableKernelConvCLM_eq_operatorFourierMultiplierCLM`
- `MeasureTheory.Lp.homogKernelIntegralCLM`, `MeasureTheory.Lp.coeFn_homogKernelIntegralCLM`, `MeasureTheory.Lp.homogKernelIntegralCLM_eq_mulLp_operatorFourierMultiplierCLM`, `MeasureTheory.Lp.homogKernelIntegralCLM_sub_cutoffHomogFreq_memWeakSchattenZero`

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Homogeneous Integral Operators and Fourier-Multiplier Factorization. (6 declarations; Birman & Solomyak 1977; Heil, Ramanathan & Topiwala 1997; Lord, Sedaev & Sukochev 2005)

**Sources**: [Birman & Solomjak 1987](https://doi.org/10.1007/978-94-009-4586-9), *Spectral Theory of Self-Adjoint Operators in Hilbert Space*; [Hörmander 2009](https://doi.org/10.1007/978-3-642-00136-9), *The Analysis of Linear Partial Differential Operators IV*; [Birman & Solomyak 1977](https://doi.org/10.1070/rm1977v032n01abeh001592), *Estimates of Singular Numbers of Integral Operators*; [Heil, Ramanathan & Topiwala 1997](https://doi.org/10.1006/jfan.1997.3127), *Singular Values of Compact Pseudodifferential Operators*; [Lord, Sedaev & Sukochev 2005](https://doi.org/10.1016/j.jfa.2005.01.002), *Dixmier traces as singular symmetric functionals and applications to measurable operators*


### Weyl Asymptotics for Homogeneous Integral Operators, Power Kernels, and Bessel Multipliers

`PaperLib.Analysis.OperatorIdeal.HomogeneousAsymptotics.KernelExamples` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/HomogeneousAsymptotics/KernelExamples.lean) · 16 public theorems · 4 definitions · 1,040 lines

Completes the Birman–Solomyak weak-Schatten Weyl asymptotics for homogeneous integral operators, rank-one vector-valued kernels, scalar and gradient power kernels, and Bessel-bordered Fourier multipliers on $L^2(\mathbb{R}^d; H)$ ($d \ge 1$, $\alpha > -d$, $p = d / (d + \alpha) > 0$). All results in this module are proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.Analysis.OperatorIdeal.homogVecContractedCLM`: contracted rank-one vector-valued homogeneous integral operator on $L^2(\mathbb{R}^d; \mathbb{C})$.
- `PaperLib.Analysis.OperatorIdeal.homogVecOutputCLM`: vector-output rank-one homogeneous integral operator $L^2(\mathbb{R}^d; \mathbb{C}) \to L^2(\mathbb{R}^d; \mathbb{C}^m)$.
- `PaperLib.Analysis.OperatorIdeal.scalarPowerKernelCLM`: scalar power kernel integral operator with kernel $b(x) \|x - y\|^\alpha a(y)$.
- `PaperLib.Analysis.OperatorIdeal.gradPowerKernelCLM`: gradient power kernel integral operator with kernel $a(y) \langle b(x), \nabla \|x - y\|^{\alpha + 1} \rangle$.

**Main results**

- `PaperLib.Analysis.OperatorIdeal.homogKernelIntegralCLM_weylAsymptotics`: general Birman–Solomyak weak-Schatten Weyl asymptotics for matrix-valued homogeneous integral operators.
- `PaperLib.Analysis.OperatorIdeal.coeFn_homogVecContractedCLM`, `PaperLib.Analysis.OperatorIdeal.homogVecContractedCLM_zero_left`, `PaperLib.Analysis.OperatorIdeal.homogVecContractedCLM_weylAsymptotics`: integral action, vanishing, and Weyl asymptotics for contracted rank-one vector-valued operators.
- `PaperLib.Analysis.OperatorIdeal.coeFn_homogVecOutputCLM`, `PaperLib.Analysis.OperatorIdeal.homogVecOutputCLM_zero_left`, `PaperLib.Analysis.OperatorIdeal.homogVecOutputCLM_weylAsymptotics`: integral action, vanishing, and Weyl asymptotics for vector-output rank-one homogeneous operators.
- `PaperLib.Analysis.OperatorIdeal.coeFn_scalarPowerKernelCLM`, `PaperLib.Analysis.OperatorIdeal.scalarPowerKernelCLM_zero_left`, `PaperLib.Analysis.OperatorIdeal.scalarPowerKernelCLM_weylAsymptotics`: integral action, vanishing, and Weyl asymptotics for scalar power kernels with constant $\mu_{\alpha, d}$.
- `PaperLib.Analysis.OperatorIdeal.coeFn_gradPowerKernelCLM`, `PaperLib.Analysis.OperatorIdeal.gradPowerKernelCLM_zero_left`, `PaperLib.Analysis.OperatorIdeal.gradPowerKernelCLM_weylAsymptotics`, `PaperLib.Analysis.OperatorIdeal.gradPowerKernelCLM_weylAsymptotics_real`: integral action, vanishing, and complex/real Weyl asymptotics for gradient power kernels with $\nu_{\alpha, d}$.
- `PaperLib.Analysis.OperatorIdeal.memLp_besselOpSymbol`, `PaperLib.Analysis.OperatorIdeal.besselMultiplier_weylAsymptotics`: boundedness of the Bessel multiplier symbol and strict positivity of its weak-Schatten Weyl limit in $\mathcal{S}_{p, \infty} \setminus \mathcal{S}_{p, \infty}^0$.

**Sources**: [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; McLean 2000, *Strongly Elliptic Systems and Boundary Integral Equations*; [Taylor 2010](https://doi.org/10.1007/978-1-4419-7055-8), *Partial Differential Equations I*


### Weak Schatten Compactness, Operator Multipliers, and Localized Cube Fourier Bases

`PaperLib.Analysis.OperatorIdeal.HomogeneousAsymptotics.LocalizedBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/HomogeneousAsymptotics/LocalizedBounds.lean) · 56 public theorems · 9 definitions · 1,362 lines

Foundational operator-ideal, Fourier-multiplier, and spatial-localization building blocks for Birman–Solomyak weak-Schatten spectral asymptotics on $L^2(\mathbb{R}^d; H)$:

1. **Compactness and completeness properties of $\mathcal{S}_{p,\infty}$ and $\mathcal{S}_{p,\infty}^0$**: every weak Schatten operator ($p > 0$) is compact, finite-rank operators belong to $\mathcal{S}_{p,\infty}^0$, and $\mathcal{S}_{p,\infty}^0$ is closed under weak-Schatten quasi-norm convergence.
2. **Spatial indicator projections**: algebra, disjointness, and union decomposition identities for `MeasureTheory.Lp.indicatorMulCLM`.
3. **Operator-valued $L^2$ Fourier multipliers**: `MeasureTheory.Lp.operatorFourierMultiplierCLM` for $M \in L^\infty(E; H_1 \toL[\mathbb{C}] H_2)$, with Plancherel norm bound, composition, adjoint, finite-dimensional matrix-entry expansion, and oscillatory-integral kernel formula on integrable-Fourier inputs.
4. **Elementary Cwikel weak-Schatten bounds** ($2s < d$): explicit $\mathcal{S}_{d/s,\infty}$ bounds for $\mathbf{1}_S \circ \langle D \rangle^{-s}$ and $\mathbf{1}_S \circ T_m$, yielding small-volume collar bounds with factor $(\mathrm{vol}\;S)^{s/d}$.
5. **Open Euclidean cubes and periodic Fourier bases**: scaled $L^2$ linear isometric equivalence $L^2(Q^\circ_{c,L}) \simeq L^2((\mathbb{R}/\mathbb{Z})^d)$ and the orthonormal periodic Fourier basis $L^{-d/2} e^{2\pi i \langle k, (x - c)/L\rangle}$ on $L^2(Q^\circ_{c,L})$.

**Main declarations**

- `ContinuousLinearMap.MemWeakSchatten.isCompactOperator`: every $T \in \mathcal{S}_{p,\infty}$ ($p > 0$) into a Hilbert space is compact.
- `ContinuousLinearMap.MemWeakSchattenZero.of_finiteDimensional_left`, `ContinuousLinearMap.MemWeakSchattenZero.of_finiteDimensional_right`, `ContinuousLinearMap.MemWeakSchattenZero.of_rank_le`, `ContinuousLinearMap.MemWeakSchattenZero.of_tendsto_weakSchattenENorm`: finite-rank membership and weak-Schatten quasi-norm closure of $\mathcal{S}_{p,\infty}^0$.
- `MeasureTheory.Lp.operatorFourierMultiplierCLM`, `MeasureTheory.Lp.norm_operatorFourierMultiplierCLM_le`, `MeasureTheory.Lp.operatorFourierMultiplierCLM_eq_sum_fourierMultiplierCLM`, `MeasureTheory.Lp.coeFn_mulLp_operatorFourierMultiplierCLM_mulLp_of_integrable`: operator-valued $L^2$ Fourier multipliers, finite-dimensional reduction, and oscillatory-integral representation.
- `MeasureTheory.Lp.weakSchattenENorm_indicatorMulCLM_comp_besselMultiplierCLM_le`, `MeasureTheory.Lp.weakSchattenENorm_indicatorMulCLM_comp_fourierMultiplierCLM_le`: explicit weak-Schatten Cwikel bounds with $(\mathrm{vol}\;S)^{s/d}$ scaling ($0 < s < d/2$).
- `MeasureTheory.openEuclideanCube`, `MeasureTheory.euclideanCubeTorusEquiv`, `MeasureTheory.cubeFourierBasis`: open cubes $(c_i - L/2, c_i + L/2)^d$, scaled torus isometry, and orthonormal cube Fourier basis.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Weak Schatten Compactness, Operator Multipliers, and Localized Cube Fourier Bases. (25 declarations; Birman & Solomyak 1977; Heil, Ramanathan & Topiwala 1997; Lord, Sedaev & Sukochev 2005)
- *theorem, close match* — Theorems proved under standard Lean axioms in Weak Schatten Compactness, Operator Multipliers, and Localized Cube Fourier Bases. (25 declarations; Birman & Solomyak 1977; Heil, Ramanathan & Topiwala 1997; Lord, Sedaev & Sukochev 2005)
- *theorem, close match* — Theorems proved under standard Lean axioms in Weak Schatten Compactness, Operator Multipliers, and Localized Cube Fourier Bases. (6 declarations; Birman & Solomyak 1977; Heil, Ramanathan & Topiwala 1997; Lord, Sedaev & Sukochev 2005)

**Sources**: [Birman & Solomjak 1987](https://doi.org/10.1007/978-94-009-4586-9), *Spectral Theory of Self-Adjoint Operators in Hilbert Space*; [Hörmander 2009](https://doi.org/10.1007/978-3-642-00136-9), *The Analysis of Linear Partial Differential Operators IV*; [Birman & Solomyak 1977](https://doi.org/10.1070/rm1977v032n01abeh001592), *Estimates of Singular Numbers of Integral Operators*; [Heil, Ramanathan & Topiwala 1997](https://doi.org/10.1006/jfan.1997.3127), *Singular Values of Compact Pseudodifferential Operators*; [Lord, Sedaev & Sukochev 2005](https://doi.org/10.1016/j.jfa.2005.01.002), *Dixmier traces as singular symmetric functionals and applications to measurable operators*


### Pseudolocality and Periodic Cube Operator Multipliers

`PaperLib.Analysis.OperatorIdeal.HomogeneousAsymptotics.PeriodicModel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/HomogeneousAsymptotics/PeriodicModel.lean) · 18 public theorems · 6 definitions · 1,120 lines

Develops smooth cut-off homogeneous operator symbols of negative order $-\tau$ ($\tau > 0$), off-diagonal pseudolocality in $\mathcal{S}_{p, \infty}^0$ ($p > 0$), and ambient periodic cube Fourier multipliers on `EuclideanSpace ℝ (Fin d)` ($d \ge 1$):

1. **Smooth cut-off homogeneous operator symbols** (`MeasureTheory.Lp.cutoffHomogSymbol`, `MeasureTheory.Lp.cutoffHomogFreq`): packages a smooth $(-\tau)$-homogeneous map $X_\infty : \mathbb{R}^d \setminus \{0\} \to \mathcal{L}(H_1, H_2)$ into a smooth $S^{-\tau}$ frequency multiplier agreeing with $X_\infty(\xi)$ for $\|\xi\| \ge 2$, and proves cobounded little-$o$ replacement in $\mathcal{S}_{d / \tau, \infty}^0$.
2. **Off-diagonal pseudolocality** (`MeasureTheory.Lp.memWeakSchattenZero_offDiagonal_symbol`, `MeasureTheory.Lp.memWeakSchattenZero_offDiagonal_operatorHomog`): for bounded measurable $S_1, S_2 \subseteq \mathbb{R}^d$ with disjoint closures, $\mathbf{1}_{S_1} \circ T_{b(2\pi \cdot)} \circ \mathbf{1}_{S_2}$ agrees with a smooth compactly supported integral operator via `TauCeti.Symbol.offDiagonalKernel`, hence lies in $\mathcal{S}_{p, \infty}^0$ for every $p > 0$.
3. **Periodic cube operator multipliers** (`MeasureTheory.Lp.periodicFourierMultiplierCLM`, `MeasureTheory.Lp.periodicCubeOperatorCLM`): constructs periodic Fourier multipliers on $Q^\circ_{c, L}$ extended by zero to $L^2(\mathbb{R}^d)$, diagonalized on `MeasureTheory.Lp.cubeFourierLp`.

**Main declarations**

- `MeasureTheory.Lp.homogSymbolOfMap`, `MeasureTheory.Lp.cutoffHomogSymbol`, `MeasureTheory.Lp.cutoffHomogFreq`, `MeasureTheory.Lp.memLp_cutoffHomogFreq_two_pi`, `MeasureTheory.Lp.memWeakSchattenZero_indicator_sub_cutoffHomogFreq`: smooth cut-off homogeneous symbols and cobounded little-$o$ replacement.
- `MeasureTheory.Lp.memWeakSchattenZero_hilbertSchmidtIntegralCLM_of_contDiff_hasCompactSupport`, `MeasureTheory.Lp.memWeakSchattenZero_offDiagonal_symbol`, `MeasureTheory.Lp.memWeakSchattenZero_offDiagonal_operatorHomog`: off-diagonal pseudolocality in $\mathcal{S}_{p, \infty}^0$.
- `MeasureTheory.Lp.periodicFourierMultiplierCLM`, `MeasureTheory.Lp.mkBoundedSeq`, `MeasureTheory.Lp.periodicCubeOperatorCLM`, `MeasureTheory.Lp.periodicCubeOperatorCLM_toSpanSingleton_cubeFourierLp`, `MeasureTheory.Lp.indicatorMulCLM_comp_periodicCubeOperatorCLM_comp`: periodic cube operator multiplier API.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Pseudolocality and Periodic Cube Operator Multipliers. (18 declarations; Birman & Solomyak 1977; Heil, Ramanathan & Topiwala 1997; Lord, Sedaev & Sukochev 2005)

**Sources**: [Birman & Solomjak 1987](https://doi.org/10.1007/978-94-009-4586-9), *Spectral Theory of Self-Adjoint Operators in Hilbert Space*; [Hörmander 2009](https://doi.org/10.1007/978-3-642-00136-9), *The Analysis of Linear Partial Differential Operators IV*; [Birman & Solomyak 1977](https://doi.org/10.1070/rm1977v032n01abeh001592), *Estimates of Singular Numbers of Integral Operators*; [Heil, Ramanathan & Topiwala 1997](https://doi.org/10.1006/jfan.1997.3127), *Singular Values of Compact Pseudodifferential Operators*; [Lord, Sedaev & Sukochev 2005](https://doi.org/10.1016/j.jfa.2005.01.002), *Dixmier traces as singular symmetric functionals and applications to measurable operators*


### Poisson Summation Cube Comparison for Homogeneous Pseudodifferential Multipliers

`PaperLib.Analysis.OperatorIdeal.HomogeneousAsymptotics.PoissonCube` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/HomogeneousAsymptotics/PoissonCube.lean) · 2 public theorems · 0 definitions · 1,475 lines

Bridges the ambient homogeneous Fourier multiplier $B_0 \circ T_{b(2\pi \cdot)} \circ A_0$ on an open cube $Q^\circ_{c, L} \subseteq \mathbb{R}^d$ ($d \ge 1$, $\tau > 0$) and the periodic cube operator $P_{c, L}$ via Poisson summation and smooth off-diagonal lattice kernels:

- **Interior periodic comparison** (`MeasureTheory.Lp.memWeakSchattenZero_interior_sub_periodic_symbol`, `MeasureTheory.Lp.memWeakSchattenZero_interior_sub_periodic_operatorHomog`): on any strictly shrunk subcube $Q_\delta = Q^\circ_{c, L - 2\delta}$ ($0 < 2\delta < L$), the difference between the periodic cube multiplier and the Euclidean multiplier is represented by a $C^\infty$ compactly supported kernel obtained by summing the translated off-diagonal lattice kernels over $k \in \mathbb{Z}^d \setminus \{0\}$, hence belongs to $\mathcal{S}_{p, \infty}^0$ for every $p > 0$.

**Main declarations**

- `MeasureTheory.Lp.memWeakSchattenZero_interior_sub_periodic_symbol`
- `MeasureTheory.Lp.memWeakSchattenZero_interior_sub_periodic_operatorHomog`

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Poisson Summation Cube Comparison for Homogeneous Pseudodifferential Multipliers. (2 declarations; Birman & Solomyak 1977; Heil, Ramanathan & Topiwala 1997; Lord, Sedaev & Sukochev 2005)

**Sources**: [Birman & Solomjak 1987](https://doi.org/10.1007/978-94-009-4586-9), *Spectral Theory of Self-Adjoint Operators in Hilbert Space*; [Hörmander 2009](https://doi.org/10.1007/978-3-642-00136-9), *The Analysis of Linear Partial Differential Operators IV*; [Birman & Solomyak 1977](https://doi.org/10.1070/rm1977v032n01abeh001592), *Estimates of Singular Numbers of Integral Operators*; [Heil, Ramanathan & Topiwala 1997](https://doi.org/10.1006/jfan.1997.3127), *Singular Values of Compact Pseudodifferential Operators*; [Lord, Sedaev & Sukochev 2005](https://doi.org/10.1016/j.jfa.2005.01.002), *Dixmier traces as singular symmetric functionals and applications to measurable operators*


### Power and Gradient Homogeneous Principal Symbols and Spherical Beta Marginals

`PaperLib.Analysis.OperatorIdeal.HomogeneousAsymptotics.PowerSymbols` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/HomogeneousAsymptotics/PowerSymbols.lean) · 14 public theorems · 1 definitions · 514 lines

Develops the explicit distributional principal Fourier symbols, spherical marginals, and singular-value rank-one collapse lemmas for scalar and gradient power kernels on $\mathbb{R}^d \setminus \{0\}$ ($d \ge 1$, $\alpha > -d$, $p = d / (d + \alpha) > 0$):

1. **Rank-one singular-value identities on $\mathbb{C} \toL[\mathbb{C}] V$**: `ContinuousLinearMap.singularValues_zero_domain_complex` and `ContinuousLinearMap.sum_singularValues_rpow_domain_complex` collapse the singular-value sum to $\|T(1)\|^p$.
2. **Principal symbols of $\|z\|^\alpha$ and $\nabla \|z\|^{\alpha + 1}$**: `MeasureTheory.homogPrincipalSymbol_norm_rpow`, `MeasureTheory.homogPrincipalSymbol_gradNormRpowKernel_apply`, and `MeasureTheory.norm_homogPrincipalSymbol_gradNormRpowKernel` identify `homogPrincipalSymbol` for $z \mapsto \|z\|^\alpha$ and $z \mapsto (\alpha + 1)\|z\|^{\alpha - 1} z$.
3. **Spherical marginal Beta integral and $(d, \alpha) = (3, -2)$ sign-sharpness witness**: `MeasureTheory.integral_toSphere_abs_inner_rpow` evaluates $\int_{\mathbb{S}^{d-1}} |\langle v, \theta\rangle|^p \,d\sigma(\theta)$ via Householder reflection invariance and Euler Beta integrals, yielding `MeasureTheory.gradHomogConst_toSphere_real_vec_eq` and `MeasureTheory.gradHomogConst_erratum_three_neg_two`.

**Main declarations**

- `ContinuousLinearMap.singularValues_zero_domain_complex`
- `ContinuousLinearMap.sum_singularValues_rpow_domain_complex`
- `MeasureTheory.contDiffOn_norm_rpow_complex`, `MeasureTheory.norm_rpow_complex_smul`
- `MeasureTheory.homogPrincipalSymbol_norm_rpow`
- `MeasureTheory.gradNormRpowKernel`, `MeasureTheory.gradNormRpowKernel_apply`, `MeasureTheory.contDiffOn_gradNormRpowKernel`, `MeasureTheory.gradNormRpowKernel_smul`
- `MeasureTheory.homogPrincipalSymbol_gradNormRpowKernel_apply`, `MeasureTheory.norm_homogPrincipalSymbol_gradNormRpowKernel`
- `MeasureTheory.integral_toSphere_abs_inner_rpow`
- `MeasureTheory.gradHomogConst_toSphere_real_vec_eq`
- `MeasureTheory.gradHomogConst_erratum_three_neg_two`

**Literature-linked results**

- *theorem, related* — Theorems proved under standard Lean axioms in Power and Gradient Homogeneous Principal Symbols and Spherical Beta Marginals. (14 declarations; Birman & Solomyak 1977; Heil, Ramanathan & Topiwala 1997; Lord, Sedaev & Sukochev 2005)

**Sources**: [Birman & Solomjak 1987](https://doi.org/10.1007/978-94-009-4586-9), *Spectral Theory of Self-Adjoint Operators in Hilbert Space*; [Hörmander 2009](https://doi.org/10.1007/978-3-642-00136-9), *The Analysis of Linear Partial Differential Operators IV*; [Birman & Solomyak 1977](https://doi.org/10.1070/rm1977v032n01abeh001592), *Estimates of Singular Numbers of Integral Operators*; [Heil, Ramanathan & Topiwala 1997](https://doi.org/10.1006/jfan.1997.3127), *Singular Values of Compact Pseudodifferential Operators*; [Lord, Sedaev & Sukochev 2005](https://doi.org/10.1016/j.jfa.2005.01.002), *Dixmier traces as singular symmetric functionals and applications to measurable operators*


### Periodic Collar Bounds and Exact Weyl Counting on Cubes

`PaperLib.Analysis.OperatorIdeal.HomogeneousAsymptotics.WeylPeriodic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/HomogeneousAsymptotics/WeylPeriodic.lean) · 2 public theorems · 0 definitions · 1,396 lines

Establishes small-volume periodic collar bounds and exact Weyl singular-value asymptotics on open cubes $Q^\circ_{c, L} \subseteq \mathbb{R}^d$ ($d \ge 1$, $\tau > 0$) for homogeneous operator multipliers (`exists_collar_weakSchattenENorm_periodicCubeOperatorCLM_le` and `periodicCubeAsymptotics_cutoffHomog`).

**Main declarations**

- `MeasureTheory.Lp.exists_collar_weakSchattenENorm_periodicCubeOperatorCLM_le`
- `MeasureTheory.Lp.periodicCubeAsymptotics_cutoffHomog`

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Periodic Collar Bounds and Exact Weyl Counting on Cubes. (2 declarations; Birman & Solomyak 1977; Heil, Ramanathan & Topiwala 1997; Lord, Sedaev & Sukochev 2005)

**Sources**: [Birman & Solomjak 1987](https://doi.org/10.1007/978-94-009-4586-9), *Spectral Theory of Self-Adjoint Operators in Hilbert Space*; [Hörmander 2009](https://doi.org/10.1007/978-3-642-00136-9), *The Analysis of Linear Partial Differential Operators IV*; [Birman & Solomyak 1977](https://doi.org/10.1070/rm1977v032n01abeh001592), *Estimates of Singular Numbers of Integral Operators*; [Heil, Ramanathan & Topiwala 1997](https://doi.org/10.1006/jfan.1997.3127), *Singular Values of Compact Pseudodifferential Operators*; [Lord, Sedaev & Sukochev 2005](https://doi.org/10.1016/j.jfa.2005.01.002), *Dixmier traces as singular symmetric functionals and applications to measurable operators*


### Fourier Asymptotics of Smoothly Cut-Off Homogeneous Kernels

`PaperLib.Analysis.OperatorIdeal.HomogeneousFourier.Asymptotics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/HomogeneousFourier/Asymptotics.lean) · 1 public theorems · 1 definitions · 1,222 lines

Proves high-frequency Fourier asymptotics for smoothly cut-off scalar homogeneous kernels on `EuclideanSpace ℝ (Fin d)` ($d \ge 1$) for all $\alpha > -d$: given any smooth compactly supported cutoff $\zeta$ equal to $1$ on a neighborhood of $0$, the unnormalized Fourier integral of $\zeta(x) \|x\|^\alpha$ agrees with $c_{d,\alpha} \|\xi\|^{-d-\alpha}$ up to $O(\|\xi\|^{-M})$ for every $M \in \mathbb{N}$.

**Main declarations**

- `MeasureTheory.exists_bound_norm_fourier_cutoff_norm_rpow_sub`: scalar homogeneous kernel Fourier asymptotics for all $\alpha > -d$ via subtracted Gamma integrals and Gaussian Fourier transforms.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Fourier Asymptotics of Smoothly Cut-Off Homogeneous Kernels. (1 declaration; Heil, Ramanathan & Topiwala 1997; Birman & Solomyak 1977)

**Sources**: [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Hörmander 2007](https://doi.org/10.1007/978-3-540-49938-1), *The Analysis of Linear Partial Differential Operators III*; [Heil, Ramanathan & Topiwala 1997](https://doi.org/10.1006/jfan.1997.3127), *Singular Values of Compact Pseudodifferential Operators*; [Birman & Solomyak 1977](https://doi.org/10.1070/rm1977v032n01abeh001592), *Estimates of Singular Numbers of Integral Operators*


### Distributional Fourier Constants and Sublevel Volumes for Homogeneous Kernels

`PaperLib.Analysis.OperatorIdeal.HomogeneousFourier.Constants` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/HomogeneousFourier/Constants.lean) · 17 public theorems · 4 definitions · 313 lines

Defines the canonical scalar and gradient distributional Fourier constants `homogFourierConst` and `gradHomogFourierConst` for homogeneous kernels $\|x\|^\alpha$ and $\nabla (\|x\|^{\alpha+1})$ on `EuclideanSpace ℝ (Fin d)`, together with the spectral asymptotic constants `scalarHomogConst` ($\mu_{\alpha, d}$) and `gradHomogConst` ($\nu_{\alpha, d}$), their exact sublevel volume identifications via `EuclideanSpace.volume_ball`, and explicit evaluations at $(d, \alpha) = (3, 1)$ and $(3, 0)$.

**Main declarations**

- `MeasureTheory.homogFourierConst`, `MeasureTheory.gradHomogFourierConst`, `MeasureTheory.scalarHomogConst`, `MeasureTheory.gradHomogConst`: distributional Fourier constants and spectral asymptotic constants.
- `MeasureTheory.homogFourierConst_add_two`, `MeasureTheory.gradHomogFourierConst_eq_neg_homogFourierConst_add_one`: recurrence and shift identities.
- `MeasureTheory.volume_rpow_neg_gt_one`, `MeasureTheory.scalarHomogConst_eq_volume_div_two_pi_pow`, `MeasureTheory.gradHomogConst_eq_volume_div_two_pi_pow`: sublevel volume formulas.
- `MeasureTheory.scalarHomogConst_three_one`, `MeasureTheory.gradHomogConst_three_zero`: exact evaluations $\mu_{1, 3} = \frac{1}{3}(2/\pi)^{5/4}$ and $\nu_{0, 3} = \frac{4}{3\pi}$.

**Literature-linked results**

- *theorem, related* — Theorems proved under standard Lean axioms in Distributional Fourier Constants and Sublevel Volumes for Homogeneous Kernels. (17 declarations; Heil, Ramanathan & Topiwala 1997; Birman & Solomyak 1977)

**Sources**: [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Hörmander 2007](https://doi.org/10.1007/978-3-540-49938-1), *The Analysis of Linear Partial Differential Operators III*; [Heil, Ramanathan & Topiwala 1997](https://doi.org/10.1006/jfan.1997.3127), *Singular Values of Compact Pseudodifferential Operators*; [Birman & Solomyak 1977](https://doi.org/10.1070/rm1977v032n01abeh001592), *Estimates of Singular Numbers of Integral Operators*


### Gradient Homogeneous Kernel Fourier Asymptotics

`PaperLib.Analysis.OperatorIdeal.HomogeneousFourier.GradientAsymptotics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/HomogeneousFourier/GradientAsymptotics.lean) · 1 public theorems · 0 definitions · 380 lines

Deduces high-frequency Fourier asymptotics for smoothly cut-off gradient homogeneous kernels $\zeta(x) (\alpha + 1) \|x\|^{\alpha - 1} x_j$ on `EuclideanSpace ℝ (Fin d)` ($d \ge 1$) for all $\alpha > -d$ from the scalar theorem `exists_bound_norm_fourier_cutoff_norm_rpow_sub` via $\varepsilon$-regularized integration by parts and dominated convergence.

**Main declarations**

- `MeasureTheory.exists_bound_norm_fourier_cutoff_grad_norm_rpow_sub`: gradient homogeneous kernel Fourier asymptotics up to $O(\|\xi\|^{-M})$ for every $M \in \mathbb{N}$.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Gradient Homogeneous Kernel Fourier Asymptotics. (1 declaration; Heil, Ramanathan & Topiwala 1997; Birman & Solomyak 1977)

**Sources**: [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Hörmander 2007](https://doi.org/10.1007/978-3-540-49938-1), *The Analysis of Linear Partial Differential Operators III*; [Heil, Ramanathan & Topiwala 1997](https://doi.org/10.1006/jfan.1997.3127), *Singular Values of Compact Pseudodifferential Operators*; [Birman & Solomyak 1977](https://doi.org/10.1070/rm1977v032n01abeh001592), *Estimates of Singular Numbers of Integral Operators*


### Principal Fourier Symbol of Homogeneous Kernels

`PaperLib.Analysis.OperatorIdeal.HomogeneousFourier.PrincipalSymbol` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/HomogeneousFourier/PrincipalSymbol.lean) · 14 public theorems · 7 definitions · 1,365 lines

Flags: 1 formalization caveat

Constructs the distributional principal Fourier symbol `MeasureTheory.homogPrincipalSymbol` ($X_\infty(\xi)$) for smooth vector- or operator-valued kernels $\Phi : \mathbb{R}^d \setminus \{0\} \to E$ ($d \ge 1$) positively homogeneous of degree $\alpha > -d$ taking values in a complete normed $\mathbb{C}$-vector space $E$, via dyadic Littlewood–Paley annulus decomposition of the radial smooth cutoff.

**Main declarations**

- `MeasureTheory.homogPrincipalSymbol`, `MeasureTheory.homogPrincipalSymbol_def`, `MeasureTheory.homogPrincipalSymbol_zero`, `MeasureTheory.homogPrincipalSymbol_zero_fun`.
- `MeasureTheory.exists_bound_norm_fourier_of_hasCompactSupport_contDiff`, `MeasureTheory.integrable_cutoff_smul_homog`, `MeasureTheory.exists_bound_norm_fourier_cutoff_homog`, `MeasureTheory.contDiff_fourier_cutoff_homog`.
- `MeasureTheory.exists_bound_norm_fourier_cutoff_sub_homogPrincipalSymbol`, `MeasureTheory.homogPrincipalSymbol_smul`, `MeasureTheory.tendsto_fourier_cutoff_inv_smul_homogPrincipalSymbol`, `MeasureTheory.tendsto_rpow_smul_fourier_cutoff_homogPrincipalSymbol`, `MeasureTheory.contDiffOn_homogPrincipalSymbol`, `MeasureTheory.homogPrincipalSymbol_eq_of_bound`, `ContinuousLinearMap.map_homogPrincipalSymbol`.

**Literature-linked results**

- *theorem, related* — Theorems proved under standard Lean axioms in Principal Fourier Symbol of Homogeneous Kernels. (14 declarations; Heil, Ramanathan & Topiwala 1997; Birman & Solomyak 1977)

**Sources**: [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Hörmander 2007](https://doi.org/10.1007/978-3-540-49938-1), *The Analysis of Linear Partial Differential Operators III*; [Heil, Ramanathan & Topiwala 1997](https://doi.org/10.1006/jfan.1997.3127), *Singular Values of Compact Pseudodifferential Operators*; [Birman & Solomyak 1977](https://doi.org/10.1070/rm1977v032n01abeh001592), *Estimates of Singular Numbers of Integral Operators*


### Weyl Lattice-Point Counting Asymptotics on $\mathbb{Z}^d$

`PaperLib.Analysis.OperatorIdeal.HomogeneousFourier.WeylCounting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/HomogeneousFourier/WeylCounting.lean) · 10 public theorems · 2 definitions · 438 lines

Develops elementary Weyl lattice-point counting on `EuclideanSpace ℝ (Fin d)` via scaled unit-cube tilings: for any bounded set $U \subseteq \mathbb{R}^d$ whose topological frontier has Lebesgue measure $0$, $R^{-d} \#\{k \in \mathbb{Z}^d : k \in R \cdot U\} \to \mathrm{vol}(U)$ as $R \to \infty$. Specializes to superlevel sets $\{\xi : g(\xi) > t\}$ of continuous $(-\tau)$-homogeneous symbols ($\tau > 0$).

**Main declarations**

- `MeasureTheory.intLatticePoint`: canonical embedding of `Fin d → ℤ` into `EuclideanSpace ℝ (Fin d)`, with `_def`, `_apply`, `_zero`, `_injective`, and `_eq_zero_iff`.
- `MeasureTheory.tendsto_rpow_neg_mul_ncard_intLatticePoint_smul`: Weyl lattice-point counting asymptotics for bounded sets with null frontier.
- `MeasureTheory.volume_homog_gt_eq`: positive-homogeneity volume scaling $\mathrm{vol}\{g > t\} = t^{-d/\tau} \mathrm{vol}\{g > 1\}$.
- `MeasureTheory.isBounded_homog_gt_one`, `MeasureTheory.volume_frontier_homog_gt_one_eq_zero`: boundedness and null frontier of superlevel sets of continuous $(-\tau)$-homogeneous functions.
- `MeasureTheory.tendsto_rpow_div_mul_ncard_intLatticePoint_homog_gt`: Weyl counting asymptotics $t^{d/\tau} \#\{k \in \mathbb{Z}^d \setminus \{0\} : g(k) > t\} \to \mathrm{vol}\{g > 1\}$ as $t \to 0^+$.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Weyl Lattice-Point Counting Asymptotics on Z^d. (10 declarations; Heil, Ramanathan & Topiwala 1997; Birman & Solomyak 1977)

**Sources**: [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Hörmander 2007](https://doi.org/10.1007/978-3-540-49938-1), *The Analysis of Linear Partial Differential Operators III*; [Heil, Ramanathan & Topiwala 1997](https://doi.org/10.1006/jfan.1997.3127), *Singular Values of Compact Pseudodifferential Operators*; [Birman & Solomyak 1977](https://doi.org/10.1070/rm1977v032n01abeh001592), *Estimates of Singular Numbers of Integral Operators*


### Compactness of Hilbert–Schmidt Operators and $L^2$ Integral Kernel Operators

`PaperLib.Analysis.OperatorIdeal.IntegralKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/IntegralKernel.lean) · 61 public theorems · 8 definitions · 885 lines

Establishes compactness of arbitrary Hilbert–Schmidt operators between real or complex Hilbert spaces and develops the Hilbert–Schmidt operator-ideal API on `MeasureTheory.Lp` for integral operators induced by square-integrable kernels $K \in L^2(X \times Y, \mu \otimes \nu; \mathbb{K})$ under standard Lean axioms.

**Main declarations**

- `ContinuousLinearMap.IsHilbertSchmidt.isCompactOperator`: every Hilbert–Schmidt operator between complete real or complex Hilbert spaces is compact.
- `MeasureTheory.Lp.hilbertSchmidtIntegralCLM`, `MeasureTheory.Lp.hilbertSchmidtIntegralOpCLM`: the integral operator $f \mapsto \bigl(x \mapsto \int_Y K(x, y)\,f(y)\,d\nu(y)\bigr)$ from $L^2(\nu)$ to $L^2(\mu)$ and the contractive continuous linear assignment $K \mapsto T_K$.
- `MeasureTheory.Lp.isHilbertSchmidt_hilbertSchmidtIntegralCLM`, `MeasureTheory.Lp.isCompactOperator_hilbertSchmidtIntegralCLM`, `MeasureTheory.Lp.hilbertSchmidtNorm_hilbertSchmidtIntegralCLM_le`, `MeasureTheory.Lp.hilbertSchmidtNorm_hilbertSchmidtIntegralCLM`, `MeasureTheory.Lp.hilbertSchmidtNorm_hilbertSchmidtIntegralCLM_of_separable`, `MeasureTheory.Lp.hilbertSchmidtIntegralEquiv`: unconditional Hilbert–Schmidt membership, compactness, norm bounds on $s$-finite spaces, exact Parseval norm equalities under $\sigma$-finiteness or separability, and the isometric Hilbert–Schmidt kernel equivalence $L^2(\mu \otimes \nu) \simeq \mathcal{L}_2(L^2(\nu), L^2(\mu))$.
- `MeasureTheory.Lp.inner_hilbertSchmidtIntegralCLM`, `MeasureTheory.Lp.adjointKernel`, `MeasureTheory.Lp.adjoint_hilbertSchmidtIntegralCLM`, `MeasureTheory.Lp.isSelfAdjoint_hilbertSchmidtIntegralCLM`, `MeasureTheory.Lp.hilbertSchmidtIntegralCLM_rankOne`: double-integral inner-product pairing, conjugate-transpose adjoint kernel, self-adjointness criterion, and rank-one product kernels.
- `MeasureTheory.Lp.hilbertSchmidtIntegralOfKernel`, `MeasureTheory.Lp.hilbertSchmidtNorm_hilbertSchmidtIntegralOfKernel_sub_le`, `MeasureTheory.Lp.tendsto_hilbertSchmidtNorm_of_dominated`, `MeasureTheory.Lp.tendsto_hilbertSchmidtIntegralOfKernel_of_dominated`: raw curried kernel constructor $k \colon X \to Y \to \mathbb{K}$ and dominated convergence in Hilbert–Schmidt and operator norms, together with concrete examples and non-examples on $L^2(\mathbb{R})$.

**Sources**: [Kress 1999](https://doi.org/10.1007/978-1-4612-0559-3), *Linear Integral Equations*; [Reed & Simon 1972](https://doi.org/10.1016/b978-0-12-585001-8.x5001-6), *Methods of Modern Mathematical Physics*; [Simon 2010](https://doi.org/10.1090/surv/120), *Trace Ideals and Their Applications*; [Pełczyński 1967](https://doi.org/10.4064/sm-28-3-355-360), *A characterization of Hilbert-Schmidt operators*


### $p$-Integral Linear Operators

`PaperLib.Analysis.OperatorIdeal.IntegralOperator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/IntegralOperator.lean) · 15 public theorems · 4 definitions · 1,279 lines

Develops Pietsch's extended $p$-integral gauge `ContinuousLinearMap.integralOpENorm` ($i_p(T)$ for $1 \le p \le \infty$, Pietsch §19.2), defined via factorizations of $\kappa_F \circ T$ through the canonical inclusion $J_{\infty, p} : L^\infty(\mu) \to L^p(\mu)$ on a probability space $(\Omega, \mu)$.

**Main declarations**

- `ContinuousLinearMap.integralOpENorm`: extended $p$-integral gauge $i_p(T) \in [0, \infty]$.
- `ContinuousLinearMap.factorableENorm_le_integralOpENorm`, `ContinuousLinearMap.enorm_le_integralOpENorm`, `ContinuousLinearMap.integralOpENorm_anti`: comparison $\gamma_p(T) \le i_p(T)$, operator-norm domination $\|T\|_e \le i_p(T)$, and exponent antitonicity $i_q(T) \le i_p(T)$ for $p \le q$.
- `ContinuousLinearMap.summingENorm_le_integralOpENorm`: domination of the $p$-summing gauge $\pi_p(T) \le i_p(T)$ for $1 \le p < \infty$.
- `ContinuousLinearMap.integralOpENorm_add_le`: subadditivity of $i_p$ via convex disjoint-sum probability measures.

**Sources**: [Defant & Floret 1993](https://doi.org/10.1016/s0304-0208(08)x7019-7), *Tensor Norms and Operator Ideals*; [Diestel & Uhl 1977](https://doi.org/10.1090/surv/015), *Vector Measures*; [Stegall & Retherford 1972](https://doi.org/10.1090/s0002-9947-1972-0415277-3), *Fully nuclear and completely nuclear operators with applications to L_1- and L_infty-spaces*; [Cohen 1973](https://doi.org/10.1007/bf01427941), *Absolutely p-summing, p-nuclear operators and their conjugates*; [Diestel, Jarchow & Tonge 1995](https://doi.org/10.1017/cbo9780511526138), *Absolutely Summing Operators*


### Metric Lifting, Metric Extension, and $s$-Number Equalities

`PaperLib.Analysis.OperatorIdeal.LiftingExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/LiftingExtension.lean) · 17 public theorems · 2 definitions · 905 lines

The metric lifting property and metric extension property for Banach spaces, their canonical realizations on $\ell_1(I, \mathbb{K})$ and $\ell_\infty(I, \mathbb{K})$, the resulting coincidence of approximation numbers with Kolmogorov numbers ($a_n(T) = \delta_n(T)$) and Gelfand numbers ($a_n(T) = c_n(T)$), Runde's finite-dimensional quotient characterization of compact operators, the dual Gelfand--Kolmogorov identity $c_n(T^*) = \delta_n(T)$, Hutton's theorem $a_n(T^*) = a_n(T)$ for compact operators, and the lifting/extension dualities $\delta_n(T^*) = \delta_n(T)$ and $c_n(T^*) = c_n(T)$.

**Main declarations**

- `NormedSpace.HasMetricLiftingProperty`, `NormedSpace.hasMetricLiftingProperty_def`, `NormedSpace.hasMetricLiftingProperty_iff`: the $(1 + \varepsilon)$-lifting property for bounded linear operators into quotients by closed subspaces.
- `NormedSpace.HasMetricExtensionProperty`, `NormedSpace.hasMetricExtensionProperty_def`, `NormedSpace.hasMetricExtensionProperty_iff`, `NormedSpace.isLambdaInjective_one_iff_hasMetricExtensionProperty`: the norm-preserving extension property from closed subspaces and its equivalence with $1$-injectivity.
- `NormedSpace.hasMetricLiftingProperty_lp_one`, `NormedSpace.hasMetricExtensionProperty_lp_infty`: $\ell_1(I, \mathbb{K})$ has the metric lifting property and $\ell_\infty(I, \mathbb{K})$ has the metric extension property.
- `ContinuousLinearMap.singularValue_eq_kolmogorovNumber_of_hasMetricLiftingProperty`, `ContinuousLinearMap.singularValue_eq_kolmogorovNumber_lp_one`, `ContinuousLinearMap.singularValue_eq_gelfandNumber_of_hasMetricExtensionProperty`, `ContinuousLinearMap.singularValue_eq_gelfandNumber_lp_infty`: equality $a_n(T) = \delta_n(T)$ on metric-lifting domains (and arbitrary-universe $\ell_1(I, \mathbb{K})$) and $a_n(T) = c_n(T)$ on metric-extending codomains (and arbitrary-universe $\ell_\infty(I, \mathbb{K})$).
- `ContinuousLinearMap.isCompactOperator_iff_forall_exists_finiteDimensional_quotient`: characterization of compact operators into a Banach space by arbitrarily small finite-dimensional quotient norms.
- `ContinuousLinearMap.gelfandNumber_precomp_eq_kolmogorovNumber_of_isCompactOperator`: equality $c_n(T^*) = \delta_n(T)$ for every compact operator $T$.
- `ContinuousLinearMap.singularValue_precomp_le`, `ContinuousLinearMap.singularValue_precomp_eq_of_isCompactOperator`: unconditional adjoint bound $a_n(T^*) \le a_n(T)$ and Hutton's theorem $a_n(T^*) = a_n(T)$ for compact operators.
- `ContinuousLinearMap.kolmogorovNumber_precomp_eq_of_lifting_of_extension`, `ContinuousLinearMap.gelfandNumber_precomp_eq_of_compact_of_lifting_of_extension`: adjoint identities $\delta_n(T^*) = \delta_n(T)$ and $c_n(T^*) = c_n(T)$ under lifting and extension.

**Sources**: [Megginson 1998](https://doi.org/10.1007/978-1-4612-0603-3), *An Introduction to Banach Space Theory*; [Fabian, Habala, Hájek et al. 2001](https://doi.org/10.1007/978-1-4757-3480-5), *Functional Analysis and Infinite-Dimensional Geometry*; [Carl & Stephani 1990](https://doi.org/10.1017/cbo9780511897467), *Entropy, Compactness and the Approximation of Operators*; [Harmand, Werner & Werner 1993](https://doi.org/10.1007/bfb0084355), *M-Ideals in Banach Spaces and Banach Algebras*; [Stegall & Retherford 1972](https://doi.org/10.1090/s0002-9947-1972-0415277-3), *Fully nuclear and completely nuclear operators with applications to L_1- and L_infty-spaces*; [Diestel, Jarchow & Tonge 1995](https://doi.org/10.1017/cbo9780511526138), *Absolutely Summing Operators*


### Trace-Class Bimodule Superoperators and Bochner Integration

`PaperLib.Analysis.OperatorIdeal.LindbladSemigroup.Bimodule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/LindbladSemigroup/Bimodule.lean) · 42 public theorems · 8 definitions · 497 lines

This module develops the Banach `ℬ(H)`-bimodule calculus of bounded superoperators on the trace-class endomorphism space `PaperLib.OperatorIdeal.TraceClassEnd H` of an arbitrary complete complex Hilbert space `H`, without finite-dimensionality or separability assumptions, under standard Lean axioms: rank-one trace-class operators, left/right multiplication and Kraus sandwich superoperators, isometric adjoint involution, unitary conjugation, exact superoperator norms, cyclic and unitary trace identities, contraction Lipschitz bounds, and Bochner `intervalIntegral` commutation.

**Main declarations**

- `PaperLib.OperatorIdeal.TraceClassEnd`: Banach space of trace-class bounded `ℂ`-linear endomorphisms of `H`.
- `PaperLib.OperatorIdeal.traceClassRankOne`, `PaperLib.OperatorIdeal.norm_traceClassRankOne`, `PaperLib.OperatorIdeal.traceClassTraceCLM_traceClassRankOne`: rank-one operators `|v⟩⟨u|` in `TraceClassEnd H`.
- `PaperLib.OperatorIdeal.mulLeftCLM`, `PaperLib.OperatorIdeal.mulRightCLM`, `PaperLib.OperatorIdeal.sandwichCLM`, `PaperLib.OperatorIdeal.norm_mulLeftCLM`, `PaperLib.OperatorIdeal.norm_mulRightCLM`, `PaperLib.OperatorIdeal.norm_sandwichCLM_le`: left, right, and two-sided multiplication superoperators and their operator norms.
- `PaperLib.OperatorIdeal.traceClassAdjointLIE`, `PaperLib.OperatorIdeal.traceClassTraceCLM_adjoint`, `PaperLib.OperatorIdeal.traceClassTraceCLM_mulLeft_eq_mulRight`, `PaperLib.OperatorIdeal.traceClassTraceCLM_sandwichCLM`: isometric conjugate-linear adjoint involution and cyclic trace identities.
- `PaperLib.OperatorIdeal.unitaryConjCLM`, `PaperLib.OperatorIdeal.unitaryConjLIE`, `PaperLib.OperatorIdeal.norm_unitaryConjCLM_apply_of_mem_unitary`, `PaperLib.OperatorIdeal.unitaryConjCLM_comp_adjoint_of_mem_unitary`, `PaperLib.OperatorIdeal.unitaryConjCLM_adjoint_comp_of_mem_unitary`, `PaperLib.OperatorIdeal.traceClassTraceCLM_unitaryConjCLM_of_mem_unitary`, `PaperLib.OperatorIdeal.norm_unitaryConjCLM_sub_le`: Kraus / unitary conjugation superoperator, isometric equivalence and trace invariance for unitary operators, and contraction Lipschitz bound.
- `PaperLib.OperatorIdeal.toContinuousLinearMap_intervalIntegral`, `PaperLib.OperatorIdeal.traceClassTraceCLM_intervalIntegral`, `PaperLib.OperatorIdeal.mulLeftCLM_intervalIntegral`, `PaperLib.OperatorIdeal.mulRightCLM_intervalIntegral`, `PaperLib.OperatorIdeal.sandwichCLM_intervalIntegral`, `PaperLib.OperatorIdeal.unitaryConjCLM_intervalIntegral`: Bochner `intervalIntegral` commutation lemmas.

**Literature-linked results**

- *theorem, related* — Theorems proved under standard Lean axioms in Trace-Class Bimodule Superoperators and Bochner Integration. (25 declarations; Lindblad 1976; Gorini, Kossakowski & Sudarshan 1976; Davies 1977)
- *theorem, related* — Theorems proved under standard Lean axioms in Trace-Class Bimodule Superoperators and Bochner Integration. (17 declarations; Lindblad 1976; Gorini, Kossakowski & Sudarshan 1976; Davies 1977)

**Sources**: [Bratteli & Robinson 1997](https://doi.org/10.1007/978-3-662-03444-6), *Operator Algebras and Quantum Statistical Mechanics*; [Simon 2010](https://doi.org/10.1090/surv/120), *Trace Ideals and Their Applications*; [Lindblad 1976](https://doi.org/10.1007/bf01608499), *On the generators of quantum dynamical semigroups*; [Gorini, Kossakowski & Sudarshan 1976](https://doi.org/10.1063/1.522979), *Completely positive dynamical semigroups of N-level systems*; [Davies 1977](https://doi.org/10.1016/0034-4877(77)90059-3), *Quantum dynamical semigroups and the neutron diffusion equation*


### Trace-Class Density States, Completely Positive Maps, and Trace-Norm Contraction

`PaperLib.Analysis.OperatorIdeal.LindbladSemigroup.CompletelyPositive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/LindbladSemigroup/CompletelyPositive.lean) · 56 public theorems · 7 definitions · 991 lines

This module develops positive trace-class operators, Schrödinger-picture density states, and completely positive, trace-preserving (CPTP) bounded superoperators on `PaperLib.OperatorIdeal.TraceClassEnd H` over an arbitrary complete complex Hilbert space `H` under standard Lean axioms: intrinsic `CStarMatrix` complete positivity, Kraus operator sums and projective pinchings, closure under composition, conic/convex combinations, Bochner `intervalIntegral`, and norm limits, global trace-norm contraction (`‖Φ ρ‖ ≤ ‖ρ‖`, `‖Φ‖ ≤ 1`, and `‖Φ‖ = 1` when `[Nontrivial H]`), and witnesses on `EuclideanSpace ℂ (Fin 2)`.

**Main declarations**

- `PaperLib.OperatorIdeal.IsTraceClassPositive`, `PaperLib.OperatorIdeal.IsDensityState`, `PaperLib.OperatorIdeal.IsTraceClassPositive.traceClassTraceCLM_eq_ofReal_norm`, `PaperLib.OperatorIdeal.IsDensityState.norm_eq_one`.
- `PaperLib.OperatorIdeal.IsTracePreserving`, `PaperLib.OperatorIdeal.IsTraceClassCP`, `PaperLib.OperatorIdeal.IsTraceClassCPTP`, `PaperLib.OperatorIdeal.krausSumCLM`, `PaperLib.OperatorIdeal.isTraceClassCPTP_krausSumCLM`, `PaperLib.OperatorIdeal.isTraceClassCPTP_pinching`, `PaperLib.OperatorIdeal.isTraceClassCP_intervalIntegral`, `PaperLib.OperatorIdeal.IsTraceClassCPTP.convex_add`, `PaperLib.OperatorIdeal.isTraceClassCPTP_of_tendsto`.
- `PaperLib.OperatorIdeal.IsTraceClassCP.map_adjoint`, `PaperLib.OperatorIdeal.IsTraceClassCPTP.norm_apply_le`, `PaperLib.OperatorIdeal.IsTraceClassCPTP.norm_le_one`, `PaperLib.OperatorIdeal.IsTraceClassCPTP.norm_eq_one`.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Trace-Class Density States, Completely Positive Maps, and Trace-Norm Contraction. (25 declarations; Lindblad 1976; Gorini, Kossakowski & Sudarshan 1976; Davies 1977)
- *theorem, close match* — Theorems proved under standard Lean axioms in Trace-Class Density States, Completely Positive Maps, and Trace-Norm Contraction. (25 declarations; Lindblad 1976; Gorini, Kossakowski & Sudarshan 1976; Davies 1977)
- *theorem, close match* — Theorems proved under standard Lean axioms in Trace-Class Density States, Completely Positive Maps, and Trace-Norm Contraction. (6 declarations; Lindblad 1976; Gorini, Kossakowski & Sudarshan 1976; Davies 1977)

**Sources**: [Bratteli & Robinson 1997](https://doi.org/10.1007/978-3-662-03444-6), *Operator Algebras and Quantum Statistical Mechanics*; [Simon 2010](https://doi.org/10.1090/surv/120), *Trace Ideals and Their Applications*; [Lindblad 1976](https://doi.org/10.1007/bf01608499), *On the generators of quantum dynamical semigroups*; [Gorini, Kossakowski & Sudarshan 1976](https://doi.org/10.1063/1.522979), *Completely positive dynamical semigroups of N-level systems*; [Davies 1977](https://doi.org/10.1016/0034-4877(77)90059-3), *Quantum dynamical semigroups and the neutron diffusion equation*


### Truncated Dyson Perturbation Series and Propagator Replacement Bounds

`PaperLib.Analysis.OperatorIdeal.LindbladSemigroup.DysonPerturbation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/LindbladSemigroup/DysonPerturbation.lean) · 16 public theorems · 1 definitions · 538 lines

Ordered simplex iterated Dyson perturbation integrals in a real Banach algebra and quantitative remainder bounds for truncated Dyson perturbation expansions and approximate-propagator replacement.

**Main declarations**

- `TauCeti.iteratedDysonIntegral`, `TauCeti.iteratedDysonIntegral_def`, `TauCeti.iteratedDysonIntegral_zero`, `TauCeti.iteratedDysonIntegral_succ`, `TauCeti.iteratedDysonIntegral_one`, `TauCeti.iteratedDysonIntegral_succ_same`.
- `TauCeti.continuousOn_iteratedDysonIntegral`, `TauCeti.norm_iteratedDysonIntegral_le`, `TauCeti.norm_iteratedDysonIntegral_sub_le`.
- `TauCeti.norm_truncated_dyson_perturbation_le`, `TauCeti.exists_truncated_dyson_perturbation`, `TauCeti.norm_truncated_dyson_replacement_keep_zero_le`, `TauCeti.norm_truncated_dyson_replacement_le`, `TauCeti.norm_truncated_dyson_replacement_keep_zero_linear_le`.
- `Matrix.iteratedDysonIntegral_one_const_shearFinTwo`, `Matrix.iteratedDysonIntegral_one_const_shearFinTwo_ne_zero`, `Matrix.norm_iteratedDysonIntegral_one_const_shearFinTwo_le`.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Truncated Dyson Perturbation Series and Propagator Replacement Bounds. (16 declarations; Lindblad 1976; Gorini, Kossakowski & Sudarshan 1976; Davies 1977)

**Sources**: [Bratteli & Robinson 1997](https://doi.org/10.1007/978-3-662-03444-6), *Operator Algebras and Quantum Statistical Mechanics*; [Simon 2010](https://doi.org/10.1090/surv/120), *Trace Ideals and Their Applications*; [Lindblad 1976](https://doi.org/10.1007/bf01608499), *On the generators of quantum dynamical semigroups*; [Gorini, Kossakowski & Sudarshan 1976](https://doi.org/10.1063/1.522979), *Completely positive dynamical semigroups of N-level systems*; [Davies 1977](https://doi.org/10.1016/0034-4877(77)90059-3), *Quantum dynamical semigroups and the neutron diffusion equation*


### Countable Operator-Norm-Summable GKSL Jump Dissipator Series

`PaperLib.Analysis.OperatorIdeal.LindbladSemigroup.JumpSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/LindbladSemigroup/JumpSeries.lean) · 9 public theorems · 1 definitions · 318 lines

This module constructs countable Gorini–Kossakowski–Sudarshan–Lindblad (GKSL) jump dissipator superoperators `PaperLib.QuantumDynamics.jumpDissipatorSeriesCLM` on `PaperLib.OperatorIdeal.TraceClassEnd H` over an arbitrary complete complex Hilbert space `H` whenever `∑_{j=0}^{N-1} W_j† W_j` converges in operator norm on `H →L[ℂ] H`.

**Main declarations**

- `PaperLib.QuantumDynamics.norm_sum_jumpDissipatorCLM_le`: Hilbert–Schmidt finite-sum trace-norm estimate.
- `PaperLib.QuantumDynamics.summable_jumpDissipatorCLM`: unconditional superoperator-norm summability.
- `PaperLib.QuantumDynamics.jumpDissipatorSeriesCLM`, `PaperLib.QuantumDynamics.jumpDissipatorSeriesCLM_def`, `PaperLib.QuantumDynamics.hasSum_jumpDissipatorCLM`, `PaperLib.QuantumDynamics.jumpDissipatorSeriesCLM_apply`, `PaperLib.QuantumDynamics.tendsto_sum_jumpDissipatorCLM`: countable GKSL jump dissipator superoperator.
- `PaperLib.QuantumDynamics.norm_jumpDissipatorSeriesCLM_le`: superoperator norm bound `≤ 2 * ‖S‖`.
- `PaperLib.QuantumDynamics.traceClassTraceCLM_jumpDissipatorSeriesCLM`: trace annihilation.
- `PaperLib.QuantumDynamics.jumpDissipatorSeriesCLM_adjoint`: commutation with `traceClassAdjointLIE`.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Countable Operator-Norm-Summable GKSL Jump Dissipator Series. (9 declarations; Lindblad 1976; Gorini, Kossakowski & Sudarshan 1976; Davies 1977)

**Sources**: [Bratteli & Robinson 1997](https://doi.org/10.1007/978-3-662-03444-6), *Operator Algebras and Quantum Statistical Mechanics*; [Simon 2010](https://doi.org/10.1090/surv/120), *Trace Ideals and Their Applications*; [Lindblad 1976](https://doi.org/10.1007/bf01608499), *On the generators of quantum dynamical semigroups*; [Gorini, Kossakowski & Sudarshan 1976](https://doi.org/10.1063/1.522979), *Completely positive dynamical semigroups of N-level systems*; [Davies 1977](https://doi.org/10.1016/0034-4877(77)90059-3), *Quantum dynamical semigroups and the neutron diffusion equation*


### Bounded GKSL Generators and Non-Autonomous CPTP Propagators

`PaperLib.Analysis.OperatorIdeal.LindbladSemigroup.Propagator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/LindbladSemigroup/Propagator.lean) · 36 public theorems · 7 definitions · 634 lines

Bounded Gorini–Kossakowski–Sudarshan–Lindblad (GKSL) generators, autonomous quantum Markov semigroups, and non-autonomous two-parameter Dyson propagators on `PaperLib.OperatorIdeal.TraceClassEnd H` over an arbitrary complete complex Hilbert space `H`.

**Main declarations**

- `PaperLib.OperatorIdeal.hamiltonianLiouvillianCLM`, `PaperLib.OperatorIdeal.jumpDissipatorCLM`, `PaperLib.OperatorIdeal.lindbladianCLM`, `PaperLib.OperatorIdeal.lindbladPropagator`: bounded GKSL generators and non-autonomous propagator.
- `PaperLib.OperatorIdeal.traceClassTraceCLM_lindbladianCLM`, `PaperLib.OperatorIdeal.lindbladianCLM_adjoint`: trace-annihilation and adjoint-commutation symmetries (with component lemmas).
- `PaperLib.OperatorIdeal.lindbladPropagator_self`, `PaperLib.OperatorIdeal.lindbladPropagator_mul_lindbladPropagator`, `PaperLib.OperatorIdeal.continuous_lindbladPropagator`, `PaperLib.OperatorIdeal.hasDerivAt_lindbladPropagator_left`, `PaperLib.OperatorIdeal.hasDerivAt_lindbladPropagator_right`, `PaperLib.OperatorIdeal.lindbladPropagator_zero_eq_unitaryConjCLM`: cocycle, ODEs, and zero-jump unitary limit.
- `PaperLib.OperatorIdeal.isTraceClassCP_lindbladPropagator`, `PaperLib.OperatorIdeal.isTraceClassCPTP_lindbladPropagator`, `PaperLib.OperatorIdeal.norm_lindbladPropagator_le_one`, `PaperLib.OperatorIdeal.norm_lindbladPropagator_eq_one`, `PaperLib.OperatorIdeal.isTraceClassCPTP_exp_smul_lindbladianCLM`, `PaperLib.OperatorIdeal.norm_exp_smul_lindbladianCLM_le_one`, `PaperLib.OperatorIdeal.norm_exp_smul_lindbladianCLM_eq_one`: CPTP and contraction.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Bounded GKSL Generators and Non-Autonomous CPTP Propagators. (29 declarations; Lindblad 1976; Gorini, Kossakowski & Sudarshan 1976; Davies 1977)
- *theorem, close match* — Theorems proved under standard Lean axioms in Bounded GKSL Generators and Non-Autonomous CPTP Propagators. (7 declarations; Lindblad 1976; Gorini, Kossakowski & Sudarshan 1976; Davies 1977)

**Sources**: [Bratteli & Robinson 1997](https://doi.org/10.1007/978-3-662-03444-6), *Operator Algebras and Quantum Statistical Mechanics*; [Simon 2010](https://doi.org/10.1090/surv/120), *Trace Ideals and Their Applications*; [Lindblad 1976](https://doi.org/10.1007/bf01608499), *On the generators of quantum dynamical semigroups*; [Gorini, Kossakowski & Sudarshan 1976](https://doi.org/10.1063/1.522979), *Completely positive dynamical semigroups of N-level systems*; [Davies 1977](https://doi.org/10.1016/0034-4877(77)90059-3), *Quantum dynamical semigroups and the neutron diffusion equation*


### Spectral Truncation Approximation and CPTP for Unbounded GKSL Semigroups

`PaperLib.Analysis.OperatorIdeal.LindbladSemigroup.UnboundedCPTP` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/LindbladSemigroup/UnboundedCPTP.lean) · 10 public theorems · 5 definitions · 869 lines

This module constructs bounded spectral truncations `spectralCutHamiltonian H₀ hH₀ N` of an unbounded self-adjoint Hamiltonian `H₀`, proves strong trace-norm convergence `tendsto_exp_smul_lindbladianCLM_spectralCut` via Duhamel's variation-of-constants identity and Gronwall's inequality, and deduces complete positivity, trace preservation, positivity preservation, density-state preservation, and exact trace-norm contraction for `PaperLib.QuantumDynamics.unboundedLindbladSemigroup`.

**Main declarations**

- `PaperLib.QuantumDynamics.spectralCutSymbol`, `PaperLib.QuantumDynamics.spectralCutSymbol_apply`, `PaperLib.QuantumDynamics.spectralCutHamiltonian`, `PaperLib.QuantumDynamics.isSelfAdjoint_spectralCutHamiltonian`: bounded spectral cutoffs `H_N = ∫_{[-N, N]} λ dP_{H₀}(λ)`.
- `PaperLib.QuantumDynamics.tendsto_exp_smul_lindbladianCLM_spectralCut`: strong trace-norm convergence of truncated bounded GKSL semigroups to `unboundedLindbladSemigroup`.
- `PaperLib.QuantumDynamics.isTraceClassCPTP_unboundedLindbladSemigroup`, `PaperLib.QuantumDynamics.isTraceClassPositive_unboundedLindbladSemigroup`, `PaperLib.QuantumDynamics.isDensityState_unboundedLindbladSemigroup`, `PaperLib.QuantumDynamics.traceClassTraceCLM_unboundedLindbladSemigroup`, `PaperLib.QuantumDynamics.norm_unboundedLindbladSemigroup_apply_le`, `PaperLib.QuantumDynamics.norm_unboundedLindbladSemigroup_le_one`, `PaperLib.QuantumDynamics.norm_unboundedLindbladSemigroup_eq_one`: CPTP and contraction theorems.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Spectral Truncation Approximation and CPTP for Unbounded GKSL Semigroups. (10 declarations; Chebotarev & Fagnola 1998; Chebotarev & Fagnola 1993; Lindblad 1976)

**Sources**: [Bratteli & Robinson 1997](https://doi.org/10.1007/978-3-662-03444-6), *Operator Algebras and Quantum Statistical Mechanics*; [Simon 2010](https://doi.org/10.1090/surv/120), *Trace Ideals and Their Applications*; [Chebotarev & Fagnola 1998](https://doi.org/10.1006/jfan.1997.3189), *Sufficient Conditions for Conservativity of Minimal Quantum Dynamical Semigroups*; [Chebotarev & Fagnola 1993](https://doi.org/10.1006/jfan.1993.1140), *Sufficient Conditions for Conservativity of Quantum Dynamical Semigroups*; [Lindblad 1976](https://doi.org/10.1007/bf01608499), *On the generators of quantum dynamical semigroups*


### Generator Identification and Semigroup Laws for Unbounded GKSL Dynamics

`PaperLib.Analysis.OperatorIdeal.LindbladSemigroup.UnboundedGenerator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/LindbladSemigroup/UnboundedGenerator.lean) · 14 public theorems · 2 definitions · 651 lines

This module proves Stone–Liouvillian generator identification for `PaperLib.QuantumDynamics.unitaryConjSemigroup`, trace annihilation of `unboundedHamiltonianLiouvillian` and `unboundedLindbladian`, constructs `PaperLib.QuantumDynamics.unboundedLindbladSemigroup` via Phillips' bounded perturbation theorem on `PaperLib.OperatorIdeal.TraceClassEnd H`, and establishes its generator identification, semigroup laws, strong continuity, and strong differentiability on `[0, ∞)`.

**Main declarations**

- `PaperLib.QuantumDynamics.complexGenerator_unitaryConjSemigroup`: the complex generator of `unitaryConjSemigroup H₀ hH₀` equals `unboundedHamiltonianLiouvillian H₀ hH₀`.
- `PaperLib.QuantumDynamics.traceClassTraceCLM_unboundedHamiltonianLiouvillian`, `PaperLib.QuantumDynamics.traceClassTraceCLM_unboundedLindbladian`: trace annihilation on the domain.
- `PaperLib.QuantumDynamics.unboundedLindbladStronglyContinuousSemigroup`, `PaperLib.QuantumDynamics.generator_unboundedLindbladStronglyContinuousSemigroup`, `PaperLib.QuantumDynamics.isComplexLinear_unboundedLindbladStronglyContinuousSemigroup`, `PaperLib.QuantumDynamics.complexGenerator_unboundedLindbladStronglyContinuousSemigroup`: real/complex semigroup construction and generator identification.
- `PaperLib.QuantumDynamics.unboundedLindbladSemigroup`, `PaperLib.QuantumDynamics.unboundedLindbladSemigroup_def`, `PaperLib.QuantumDynamics.unboundedLindbladSemigroup_zero`, `PaperLib.QuantumDynamics.unboundedLindbladSemigroup_zero_apply`, `PaperLib.QuantumDynamics.unboundedLindbladSemigroup_add`, `PaperLib.QuantumDynamics.unboundedLindbladSemigroup_add_apply`, `PaperLib.QuantumDynamics.continuous_unboundedLindbladSemigroup_apply`, `PaperLib.QuantumDynamics.hasDerivWithinAt_unboundedLindbladSemigroup`, `PaperLib.QuantumDynamics.hasDerivWithinAt_unboundedLindbladSemigroup_apply`: unbounded quantum dynamical semigroup and strong differentiability.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Generator Identification and Semigroup Laws for Unbounded GKSL Dynamics. (14 declarations; Chebotarev & Fagnola 1998; Chebotarev & Fagnola 1993; Lindblad 1976)

**Sources**: [Bratteli & Robinson 1997](https://doi.org/10.1007/978-3-662-03444-6), *Operator Algebras and Quantum Statistical Mechanics*; [Simon 2010](https://doi.org/10.1090/surv/120), *Trace Ideals and Their Applications*; [Chebotarev & Fagnola 1998](https://doi.org/10.1006/jfan.1997.3189), *Sufficient Conditions for Conservativity of Minimal Quantum Dynamical Semigroups*; [Chebotarev & Fagnola 1993](https://doi.org/10.1006/jfan.1993.1140), *Sufficient Conditions for Conservativity of Quantum Dynamical Semigroups*; [Lindblad 1976](https://doi.org/10.1007/bf01608499), *On the generators of quantum dynamical semigroups*


### Unbounded Hamiltonian Liouvillians, GKSL Generators, and Unitary Conjugation Semigroups

`PaperLib.Analysis.OperatorIdeal.LindbladSemigroup.UnboundedLiouvillian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/LindbladSemigroup/UnboundedLiouvillian.lean) · 14 public theorems · 4 definitions · 543 lines

This module constructs the unbounded Hamiltonian Liouvillian `ρ ↦ -i (H₀ ρ - ρ H₀)` and the unbounded Gorini–Kossakowski–Sudarshan–Lindblad (GKSL) generator `ρ ↦ -i (H₀ ρ - ρ H₀) + D_W(ρ)` on `PaperLib.OperatorIdeal.TraceClassEnd H` over an arbitrary complete complex Hilbert space `H`, together with finite-rank trace-norm approximation and the unitary conjugation contraction semigroup `T₀(t) ρ := U(-t) ρ U(t)`.

**Main declarations**

- `PaperLib.QuantumDynamics.unboundedHamiltonianLiouvillianDomain`, `PaperLib.QuantumDynamics.mem_unboundedHamiltonianLiouvillianDomain_iff`: commutator domain of `H₀` on `TraceClassEnd H`.
- `PaperLib.QuantumDynamics.unboundedHamiltonianLiouvillian`, `PaperLib.QuantumDynamics.unboundedHamiltonianLiouvillian_apply_eq`, `PaperLib.QuantumDynamics.unboundedHamiltonianLiouvillian_eq_iff`: unbounded Hamiltonian Liouvillian `ρ ↦ -i (H₀ ρ - ρ H₀)`.
- `PaperLib.QuantumDynamics.unboundedLindbladian`, `PaperLib.QuantumDynamics.unboundedLindbladian_domain`, `PaperLib.QuantumDynamics.unboundedLindbladian_apply`: unbounded GKSL generator `L = D_W + L₀`.
- `PaperLib.QuantumDynamics.exists_finset_sum_rankOne_near`: finite-rank trace-norm approximation on `TraceClassEnd H`.
- `PaperLib.QuantumDynamics.continuous_unitaryConjCLM_orbit`, `PaperLib.QuantumDynamics.unitaryConjSemigroup`, `PaperLib.QuantumDynamics.isComplexLinear_unitaryConjSemigroup`: unitary conjugation contraction semigroup associated with the Stone unitary group of `H₀`.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Unbounded Hamiltonian Liouvillians, GKSL Generators, and Unitary Conjugation Semigroups. (14 declarations; Chebotarev & Fagnola 1998; Chebotarev & Fagnola 1993; Lindblad 1976)

**Sources**: [Bratteli & Robinson 1997](https://doi.org/10.1007/978-3-662-03444-6), *Operator Algebras and Quantum Statistical Mechanics*; [Simon 2010](https://doi.org/10.1090/surv/120), *Trace Ideals and Their Applications*; [Chebotarev & Fagnola 1998](https://doi.org/10.1006/jfan.1997.3189), *Sufficient Conditions for Conservativity of Minimal Quantum Dynamical Semigroups*; [Chebotarev & Fagnola 1993](https://doi.org/10.1006/jfan.1993.1140), *Sufficient Conditions for Conservativity of Quantum Dynamical Semigroups*; [Lindblad 1976](https://doi.org/10.1007/bf01608499), *On the generators of quantum dynamical semigroups*


### Infinite-Dimensional Unbounded GKSL Witnesses and Hypothesis Sharpness on `ℓ²(ℕ, ℂ)`

`PaperLib.Analysis.OperatorIdeal.LindbladSemigroup.UnboundedWitness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/LindbladSemigroup/UnboundedWitness.lean) · 16 public theorems · 5 definitions · 551 lines

This module establishes non-vacuity, non-triviality, and hypothesis sharpness of the unbounded GKSL semigroup framework on `PaperLib.QuantumDynamics.L2Nat` (`ℓ²(ℕ, ℂ)`):

1. Private positive witness (`exists_unbounded_lindblad_semigroup_l2Nat_witness`) using the unbounded self-adjoint number operator `PaperLib.QuantumDynamics.natNumDiag` and the countable family of nonzero damped annihilation jump operators `PaperLib.QuantumDynamics.dampedAnnihilationJump n = 2⁻ⁿ |e₀⟩⟨e_{n+1}|`, verifying CPTP dynamics, stationarity of `|e₀⟩⟨e₀|`, and exponential trace-norm decay of `|e₀⟩⟨e₁|`.
2. Sharpness counterexamples refuting unconditional summability when operator-norm convergence of `∑_{j < N} W_j† W_j` is relaxed to uniform partial-sum boundedness (`PaperLib.QuantumDynamics.not_summable_jumpDissipatorCLM_undampedAnnihilationJump`), establishing strict properness of the generator domain (`PaperLib.QuantumDynamics.unboundedLindbladian_natNumDiag_domain_ne_top`), and ruling out CPTP backward-time inverses for `t > 0` (`PaperLib.QuantumDynamics.not_exists_isTraceClassCPTP_comp_unboundedLindbladSemigroup_eq_id`).

**Main declarations**

- `PaperLib.QuantumDynamics.L2Nat`, `PaperLib.QuantumDynamics.eNat`, `PaperLib.QuantumDynamics.norm_eNat`, `PaperLib.QuantumDynamics.inner_eNat_self`: sequence Hilbert space `ℓ²(ℕ, ℂ)` and standard orthonormal basis vectors.
- `PaperLib.QuantumDynamics.natNumDiag`, `PaperLib.QuantumDynamics.natNumDiag_domain`, `PaperLib.QuantumDynamics.isSelfAdjoint_natNumDiag`, `PaperLib.QuantumDynamics.natNumDiag_domain_ne_top`, `PaperLib.QuantumDynamics.single_mem_natNumDiag_domain`, `PaperLib.QuantumDynamics.natNumDiag_single`: unbounded self-adjoint number operator Hamiltonian `N eₙ = n eₙ`.
- `PaperLib.QuantumDynamics.dampedAnnihilationJump`, `PaperLib.QuantumDynamics.dampedAnnihilationJump_apply`, `PaperLib.QuantumDynamics.dampedAnnihilationJump_ne_zero`, `PaperLib.QuantumDynamics.exists_tendsto_sum_adjoint_mul_dampedAnnihilationJump`: norm-summable nonzero damped annihilation jump operators.
- `PaperLib.QuantumDynamics.undampedAnnihilationJump`, `PaperLib.QuantumDynamics.undampedAnnihilationJump_apply`, `PaperLib.QuantumDynamics.norm_sum_adjoint_mul_undampedAnnihilationJump_le_one`, `PaperLib.QuantumDynamics.not_exists_tendsto_sum_adjoint_mul_undampedAnnihilationJump`, `PaperLib.QuantumDynamics.not_summable_jumpDissipatorCLM_undampedAnnihilationJump`, `PaperLib.QuantumDynamics.unboundedLindbladian_natNumDiag_domain_ne_top`, `PaperLib.QuantumDynamics.not_exists_isTraceClassCPTP_comp_unboundedLindbladSemigroup_eq_id`: hypothesis-sharpness counterexamples on `ℓ²(ℕ, ℂ)`.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Infinite-Dimensional Unbounded GKSL Witnesses and Hypothesis Sharpness on ℓ²(ℕ, ℂ). (16 declarations; Chebotarev & Fagnola 1998; Chebotarev & Fagnola 1993; Lindblad 1976)

**Sources**: [Bratteli & Robinson 1997](https://doi.org/10.1007/978-3-662-03444-6), *Operator Algebras and Quantum Statistical Mechanics*; [Simon 2010](https://doi.org/10.1090/surv/120), *Trace Ideals and Their Applications*; [Chebotarev & Fagnola 1998](https://doi.org/10.1006/jfan.1997.3189), *Sufficient Conditions for Conservativity of Minimal Quantum Dynamical Semigroups*; [Chebotarev & Fagnola 1993](https://doi.org/10.1006/jfan.1993.1140), *Sufficient Conditions for Conservativity of Quantum Dynamical Semigroups*; [Lindblad 1976](https://doi.org/10.1007/bf01608499), *On the generators of quantum dynamical semigroups*


### Strongly Continuous Unitary Twirling Channels on Trace-Class Operators

`PaperLib.Analysis.OperatorIdeal.LindbladSemigroup.UnitaryTwirl` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/LindbladSemigroup/UnitaryTwirl.lean) · 26 public theorems · 1 definitions · 1,042 lines

This module constructs unitary twirling superoperators on the trace-class endomorphism Banach space `PaperLib.OperatorIdeal.TraceClassEnd H` over an arbitrary complete complex Hilbert space `H` for families of unitaries `U : G → H →L[ℂ] H` that are only strongly continuous (`g ↦ U g x` continuous for every `x : H`), without requiring operator-norm continuity or finite dimensionality of `H`.

**Main declarations**

- `PaperLib.OperatorIdeal.exists_finset_sum_traceClassRankOne_norm_sub_lt`: trace-norm approximation of trace-class operators by finite positive linear combinations of rank-one operators.
- `PaperLib.OperatorIdeal.norm_apply_of_mem_unitary`, `PaperLib.OperatorIdeal.norm_le_one_of_mem_unitary`, `PaperLib.OperatorIdeal.norm_unitaryConjCLM_le`, `PaperLib.OperatorIdeal.norm_unitaryConjCLM_apply_le_of_mem_unitary`, `PaperLib.OperatorIdeal.continuous_unitaryConjCLM_apply`, `PaperLib.OperatorIdeal.stronglyMeasurable_unitaryConjCLM_apply`, `PaperLib.OperatorIdeal.integrable_unitaryConjCLM_apply`, `PaperLib.OperatorIdeal.integrable_unitaryConjCLM_apply_of_mem_unitary`: unitary norm bounds and strong-to-trace-norm continuity, strong measurability, and Bochner integrability of `g ↦ unitaryConjCLM (U g) ρ`.
- `PaperLib.OperatorIdeal.unitaryTwirlCLM`, `PaperLib.OperatorIdeal.unitaryTwirlCLM_def`, `PaperLib.OperatorIdeal.unitaryTwirlCLM_apply`, `PaperLib.OperatorIdeal.norm_unitaryTwirlCLM_le_one`, `PaperLib.OperatorIdeal.isTracePreserving_unitaryTwirlCLM`, `PaperLib.OperatorIdeal.isTraceClassCP_unitaryTwirlCLM`, `PaperLib.OperatorIdeal.isTraceClassCPTP_unitaryTwirlCLM`, `PaperLib.OperatorIdeal.isDensityState_unitaryTwirlCLM`: the Bochner unitary twirling channel, its contraction norm bound, complete positivity, trace preservation, and state preservation.
- `PaperLib.OperatorIdeal.unitaryTwirlCLM_diracProba`, `PaperLib.OperatorIdeal.unitaryTwirlCLM_twoPointProba`, `PaperLib.OperatorIdeal.traceClassTraceCLM_mulLeft_unitaryTwirlCLM`, `PaperLib.OperatorIdeal.inner_toContinuousLinearMap_unitaryTwirlCLM_rankOne`: specialization to Dirac and symmetric two-point measures, observable expectation commutation, and diagonal overlaps.
- `PaperLib.OperatorIdeal.unitaryTwirlCLM_mconv_left_of_mul`, `PaperLib.OperatorIdeal.unitaryTwirlCLM_addConv_left`, `PaperLib.OperatorIdeal.unitaryTwirlCLM_mconv_left`, `PaperLib.OperatorIdeal.unitaryTwirlCLM_mconv_right_of_mul`, `PaperLib.OperatorIdeal.unitaryTwirlCLM_addConv_right`, `PaperLib.OperatorIdeal.unitaryTwirlCLM_mconv_right`: left and right convolution composition laws for multiplicative and additive probability measures.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Strongly Continuous Unitary Twirling Channels on Trace-Class Operators. (26 declarations; Lindblad 1976; Gorini, Kossakowski & Sudarshan 1976; Davies 1977)

**Sources**: [Bratteli & Robinson 1997](https://doi.org/10.1007/978-3-662-03444-6), *Operator Algebras and Quantum Statistical Mechanics*; [Simon 2010](https://doi.org/10.1090/surv/120), *Trace Ideals and Their Applications*; [Lindblad 1976](https://doi.org/10.1007/bf01608499), *On the generators of quantum dynamical semigroups*; [Gorini, Kossakowski & Sudarshan 1976](https://doi.org/10.1063/1.522979), *Completely positive dynamical semigroups of N-level systems*; [Davies 1977](https://doi.org/10.1016/0034-4877(77)90059-3), *Quantum dynamical semigroups and the neutron diffusion equation*


### Lipschitz Operator Ideals and Saadi Composition Ideals

`PaperLib.Analysis.OperatorIdeal.LipschitzIdeal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/LipschitzIdeal.lean) · 52 public theorems · 12 definitions · 897 lines

Banach ideal theory of pointed Lipschitz maps on Banach spaces: ultraproducts of pointed Lipschitz maps, extended Lipschitz gauges, Banach Lipschitz ideals (Achour–Rueda–Sánchez-Pérez–Yahi 2016), and Saadi's Lipschitz composition ideal $\mathcal{A} \circ \mathrm{Lip}_0$ (2017).

**Main declarations**

- `NormedSpace.PointedLipschitz.ultraproduct`: ultraproduct of uniformly Lipschitz maps.
- `NormedSpace.LipschitzGauge`, `NormedSpace.BanachLipschitzIdeal`: extended gauges and Banach Lipschitz ideals with component completeness and LSC constructors.
- `NormedSpace.BanachOperatorIdeal.compPointedLipschitz`: Saadi's ideal $\mathcal{A} \circ \mathrm{Lip}_0$.

**Sources**: [Defant & Floret 1993](https://doi.org/10.1016/s0304-0208(08)x7019-7), *Tensor Norms and Operator Ideals*; [Diestel, Jarchow & Tonge 1995](https://doi.org/10.1017/cbo9780511526138), *Absolutely Summing Operators*; [Farmer & Johnson 2009](https://doi.org/10.1090/s0002-9939-09-09865-7), *Lipschitz p-summing operators*; [Chávez-Domínguez 2011](https://doi.org/10.1016/j.jfa.2011.03.013), *Duality for Lipschitz p-summing operators*


### Maximal Gauges, Regularity, and Ultrastability of Banach Lipschitz Ideals

`PaperLib.Analysis.OperatorIdeal.LipschitzMaximalIdeal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/LipschitzMaximalIdeal.lean) · 22 public theorems · 33 definitions · 957 lines

Finite-dimensional subspace embeddings (`FinSubspace`), closed cofinite-dimensional quotient projections (`CofinSubspace`), universe-small bidual realization (`SmallDoubleDual`), regularity, ultrastability, maximal gauges, and the Albarracín–Turco (2024) maximality and regularity theorems for Banach Lipschitz ideals.

**Main declarations**

- `NormedSpace.FinSubspace`, `NormedSpace.CofinSubspace`, `NormedSpace.SmallDoubleDual`: finite-dimensional subspaces, cofinite-dimensional quotients, and universe-small biduals.
- `NormedSpace.BanachLipschitzIdeal.IsRegular`, `IsUltrastable`, `maxEnorm`, `IsMaximal`: regularity, ultrastability, maximal gauges, and maximality.
- `NormedSpace.BanachLipschitzIdeal.IsMaximal.isRegular`, `NormedSpace.BanachLipschitzIdeal.isMaximal_of_isRegular_of_isUltrastable`: Albarracín–Turco regularity and maximality theorems.

**Sources**: [Defant & Floret 1993](https://doi.org/10.1016/s0304-0208(08)x7019-7), *Tensor Norms and Operator Ideals*; [Diestel, Jarchow & Tonge 1995](https://doi.org/10.1017/cbo9780511526138), *Absolutely Summing Operators*; [Farmer & Johnson 2009](https://doi.org/10.1090/s0002-9939-09-09865-7), *Lipschitz p-summing operators*; [Chávez-Domínguez 2011](https://doi.org/10.1016/j.jfa.2011.03.013), *Duality for Lipschitz p-summing operators*


### Pointwise Lower Semicontinuity and Ultrastability of Maximal Lipschitz Ideals

`PaperLib.Analysis.OperatorIdeal.LipschitzPointwiseUltrastability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/LipschitzPointwiseUltrastability.lean) · 3 public theorems · 4 definitions · 1,219 lines

This module proves the Albarracín–Turco converse under pointwise lower semicontinuity: every maximal Banach Lipschitz ideal whose ideal gauges are pointwise lower semicontinuous on uniformly Lipschitz nets is ultrastable. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.NormedSpace.BanachLipschitzIdeal.PointwiseLsc`: pointwise lower semicontinuity of a Banach Lipschitz ideal along uniformly Lipschitz nets, with characterization `PaperLib.NormedSpace.BanachLipschitzIdeal.pointwiseLsc_iff` and eliminator `PaperLib.NormedSpace.BanachLipschitzIdeal.PointwiseLsc.enorm_le_liminf`.

**Main results**

- `PaperLib.NormedSpace.BanachLipschitzIdeal.isUltrastable_of_isMaximal_of_pointwiseLsc`: every maximal Banach Lipschitz ideal satisfying `PointwiseLsc` is ultrastable.

**Sources**: [Heinrich 1980](https://doi.org/10.1515/crll.1980.313.72), *Ultraproducts in Banach space theory*; Pietsch 1980, *Operator Ideals*; [Diestel, Jarchow & Tonge 1995](https://doi.org/10.1017/cbo9780511526138), *Absolutely Summing Operators*; [Albiac & Kalton 2016](https://doi.org/10.1007/978-3-319-31557-7), *Topics in Banach Space Theory*; Rudin 1991, *Functional Analysis*


### Lipschitz $p$-Summing, $p$-Factorable, and $p$-Integral Operators

`PaperLib.Analysis.OperatorIdeal.LipschitzSumming` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/LipschitzSumming.lean) · 39 public theorems · 6 definitions · 1,200 lines

Develops the Lipschitz $p$-summing Banach Lipschitz ideal ($\Pi_p^{\mathrm{Lip}_0}$, Farmer–Johnson 2009), the Lipschitz $p$-factorable gauge ($\Gamma_p^{\mathrm{Lip}_0}$, Achour–Tiaiba 2024), and the Lipschitz $p$-integral gauge ($\mathcal{I}_p^{\mathrm{Lip}_0}$, Achour–Rueda–Yahi 2017) between pointed metric / Banach spaces.

**Main declarations**

- `NormedSpace.PointedLipschitz.weakLipLpNorm`: Lipschitz weak $\ell_p$ functional `sup_{‖g‖ ≤ 1} (∑ k, ‖g (x k) - g (y k)‖^p)^{1/p}` over `g ∈ B_{Lip_0(X, 𝕜)}`.
- `NormedSpace.PointedLipschitz.lipschitzSummingENorm`, `NormedSpace.BanachLipschitzIdeal.lipschitzSumming`: Farmer–Johnson Lipschitz $p$-summing gauge and Banach Lipschitz ideal $\Pi_p^{\mathrm{Lip}_0}$ ($1 \le p < \infty$), together with the weighted characterization `lipschitzSummingENorm_le_ofReal_iff_weighted` and the linear comparison `lipschitzSummingENorm_toPointedLipschitz_le_summingENorm`.
- `NormedSpace.PointedLipschitz.lipschitzFactorableENorm`: Lipschitz $p$-factorable gauge $\gamma_p^{\mathrm{Lip}_0}$, together with the ideal inequality `lipschitzFactorableENorm_comp_le` and linear composition comparison `lipschitzFactorableENorm_comp_toPointedLipschitz_le` and `lipschitzFactorableENorm_two_le_compPointedLipschitz`.
- `NormedSpace.PointedLipschitz.lipschitzIntegralENorm`: Lipschitz $p$-integral gauge $i_p^{\mathrm{Lip}_0}$ ($1 \le p \le \infty$), exponent antitonicity `lipschitzIntegralENorm_anti`, factorable domination `lipschitzFactorableENorm_le_lipschitzIntegralENorm`, and linear composition bound `lipschitzIntegralENorm_comp_toPointedLipschitz_le`.

**Sources**: [Defant & Floret 1993](https://doi.org/10.1016/s0304-0208(08)x7019-7), *Tensor Norms and Operator Ideals*; [Diestel, Jarchow & Tonge 1995](https://doi.org/10.1017/cbo9780511526138), *Absolutely Summing Operators*; [Farmer & Johnson 2009](https://doi.org/10.1090/s0002-9939-09-09865-7), *Lipschitz p-summing operators*; [Chávez-Domínguez 2011](https://doi.org/10.1016/j.jfa.2011.03.013), *Duality for Lipschitz p-summing operators*


### Metric Approximation Property and Integral Kernel Representation of Nuclear Operators on `Lᵖ`

`PaperLib.Analysis.OperatorIdeal.LpNuclearKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/LpNuclearKernel.lean) · 19 public theorems · 5 definitions · 1,443 lines

Flags: 1 formalization caveat

This module establishes the metric approximation property for Lebesgue spaces `Lᵖ(μ)` (`1 ≤ p < ∞`), defines the canonical nuclear trace functional on Banach spaces with the approximation property, and proves Delgado's integral kernel characterization and diagonal trace formula for nuclear operators between `Lᵖ` spaces on `σ`-finite measure spaces (as well as their discrete `ℓᵖ` counterparts).

**Main declarations**

- `MeasureTheory.Lp.hasMetricApproximationProperty`: `Lᵖ(μ)` has the metric approximation property for all `1 ≤ p < ∞` and arbitrary measures `μ`.
- `NormedSpace.nuclearTraceCLM`, `NormedSpace.nuclearTrace`, `NormedSpace.nuclearTrace_def`, `NormedSpace.nuclearTrace_of_not_mem`, `NormedSpace.nuclearTrace_eq_tsum_of_hasSum`, `NormedSpace.nuclearTrace_add`, `NormedSpace.nuclearTrace_smul`: the well-defined nuclear trace on Banach spaces with the approximation property.
- `MeasureTheory.Lp.ae_summable_kernel_of_summable_norm_mul`, `MeasureTheory.Lp.mem_nuclearOperators_iff_exists_kernel`, `MeasureTheory.Lp.nuclearTrace_eq_integral_diag`: Delgado's integral kernel characterization of nuclear operators `L^{p₁}(μ₁) → L^{p₂}(μ₂)` on `σ`-finite measure spaces and the diagonal integral trace formula `tr(T) = ∫ K(x, x) dμ(x)`.
- `lp.summable_kernel_of_summable_norm_mul`, `lp.mem_nuclearOperators_iff_exists_kernel`, `lp.nuclearTrace_eq_tsum_diag`, `lp.nuclearTrace_eq_tsum_single`: discrete kernel matrix characterization and diagonal trace formula on `ℓᵖ`.
- `MeasureTheory.Lp.nuclearKernel_volume_witness`, `lp.nuclearKernel_nat_witness`: concrete non-vacuity witnesses on `L¹(ℝ)` and `ℓ¹(ℕ)`.

**Sources**: [Ryan 2002](https://doi.org/10.1007/978-1-4471-3903-4), *Introduction to Tensor Products of Banach Spaces*; [Diestel & Uhl 1977](https://doi.org/10.1090/surv/015), *Vector Measures*; [Stegall & Retherford 1972](https://doi.org/10.1090/s0002-9947-1972-0415277-3), *Fully nuclear and completely nuclear operators with applications to L_1- and L_infty-spaces*; [Grothendieck 1955](https://doi.org/10.1090/memo/0016), *Produits tensoriels topologiques et espaces nucléaires*


### Luft's Characterization of Norm-Closed Two-Sided Ideals of $\mathcal{B}(H)$

`PaperLib.Analysis.OperatorIdeal.LuftIdeal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/LuftIdeal.lean) · 54 public theorems · 10 definitions · 1,490 lines

This module formalizes E. Luft's 1968 classification of all norm-closed two-sided ideals of the $C^*$-algebra $\mathcal{B}(H) = H \to_L[\mathbb{C}] H$ of bounded linear operators on an arbitrary (possibly non-separable) complex Hilbert space $H$.

**Main definitions**

- `PaperLib.OperatorIdeal.luftSet`, `PaperLib.OperatorIdeal.luftIdeal`: the Luft set and norm-closed two-sided $*$-ideal $\mathcal{K}_\alpha(H)$ for $\alpha \ge \aleph_0$.
- `PaperLib.OperatorIdeal.alphaBoundedRangeSet`, `PaperLib.OperatorIdeal.alphaBoundedRangeIdeal`: the two-sided $*$-ideal $\mathcal{F}_\alpha(H)$ of operators whose closed range has Hilbert dimension strictly less than $\alpha$.
- `PaperLib.OperatorIdeal.luftAlphaMax`, `PaperLib.OperatorIdeal.luftIdealIndex`: the upper threshold $\alpha_{\max}(H) = \max(\aleph_0, (\dim_{\mathrm{Hilb}}(H))^+)$ and the canonical cardinal invariant $\alpha(I)$ attached to a nonzero norm-closed two-sided ideal $I$.

**Main results**

- `PaperLib.OperatorIdeal.hilbertDim_prodLp`: orthogonal direct-sum additivity of Hilbert dimension for `WithLp 2 (H₁ × H₂)`.
- `PaperLib.OperatorIdeal.kalpha_char_tfae`, `PaperLib.OperatorIdeal.coe_luftIdeal_eq_closure_alphaBoundedRangeSet`: five-way equivalence characterizing $T \in \mathcal{K}_\alpha(H)$ via orthogonal projections, bounded-below subspaces, spectral projections $\mathbb{P}_{T^* T > \delta}$, and operator-norm closure $\overline{\mathcal{F}_\alpha(H)}$.
- `PaperLib.OperatorIdeal.luftIdeal_aleph0_eq_compactTwoSidedIdeal`, `PaperLib.OperatorIdeal.luftIdeal_eq_top_iff`: identification of $\mathcal{K}_{\aleph_0}(H)$ with the compact operator ideal and criterion for $\mathcal{K}_\alpha(H) = \mathcal{B}(H)$.
- `PaperLib.OperatorIdeal.luftIdeal_strict_ssubset`, `PaperLib.OperatorIdeal.luftIdeal_le_iff`, `PaperLib.OperatorIdeal.luftIdeal_eq_iff`: strict monotonicity of the hierarchy $\alpha \mapsto \mathcal{K}_\alpha(H)$ on $[\aleph_0, \alpha_{\max}(H)]$.
- `PaperLib.OperatorIdeal.eq_luftIdeal_luftIdealIndex`, `PaperLib.OperatorIdeal.existsUnique_eq_luftIdeal`, `PaperLib.OperatorIdeal.luftIdealOrderIso`: Luft's classification theorem and order isomorphism between $[\aleph_0, \alpha_{\max}(H)]$ and nonzero norm-closed two-sided ideals of $\mathcal{B}(H)$.
- `PaperLib.OperatorIdeal.calkin_dichotomy_of_hilbertDim_eq_aleph0`, `PaperLib.OperatorIdeal.strict_ideal_chain_lp_set_nat`, `PaperLib.OperatorIdeal.not_add_closed_luftSet_euclideanSpace_fin_two_two`: separable Calkin dichotomy, strict non-separable ideal chain on $\ell^2(\mathcal{P}(\mathbb{N}), \mathbb{C})$, and sharpness of $\alpha \ge \aleph_0$.

**Literature-linked results**

- *theorem, close match* — Five-way spectral and norm-closure characterization of K_alpha(H), strict cardinality hierarchy, Luft's classification theorem (Czechoslovak Math. J. 18(93), 1968, 595-605, Corollary 6.1), separable Calkin dichotomy, strict non-separable ideal chain on l^2(P(N), C), and sharpness witness for alpha >= aleph_0. (54 declarations; Kadison & Ringrose 1997; Conway 1985; Calkin 1941)

**Sources**: [Kadison & Ringrose 1997](https://doi.org/10.1090/gsm/016), *Fundamentals of the Theory of Operator Algebras. Volume II*; [Conway 1985](https://doi.org/10.1007/978-1-4757-3828-5), *A Course in Functional Analysis*; [Murphy 1990](https://doi.org/10.1016/c2009-0-22289-6), *C*–Algebras and Operator Theory*; [Calkin 1941](https://doi.org/10.2307/1968771), *Two-Sided Ideals and Congruences in the Ring of Bounded Operators in Hilbert Space*


### Grothendieck's Theorem on `ℓ_1(I)` and Maurey's `ℓ_∞ → ℓ_r` Summing Theorem

`PaperLib.Analysis.OperatorIdeal.MaureyStableSumming` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/MaureyStableSumming.lean) · 2 public theorems · 4 definitions · 1,189 lines

Under standard Lean axioms, summing theorems for operators on `ℓ_1(I)` and finite-dimensional `ℓ_∞(F) → ℓ_r(G)`:

1. **Grothendieck's theorem on `ℓ_1(I, 𝕜)`**: `π₁(S) ≤ 16 ‖S‖` for every bounded linear operator `S : ℓ_1(I, 𝕜) → H` into an inner product space over `ℝ` or `ℂ` (`lp.summingENorm_one_to_innerProductSpace`).
2. **Maurey's `ℓ_∞(F) → ℓ_r(G)` `p`-summing theorem (`2 ≤ r < p < ∞`)**: uniform constant `C(p, r) ≥ 0`, independent of finite index types `F, G`, such that every bounded linear operator `V : PiLp ∞ (fun _ : F ↦ 𝕜) →L[𝕜] PiLp r (fun _ : G ↦ 𝕜)` satisfies `V.summingENorm p ≤ ENNReal.ofReal (C * ‖V‖)` (`ContinuousLinearMap.exists_summingENorm_piLp_top_le`). The boundary case `r = 2` follows from Grothendieck duality on `ℓ_1(F)`; the interior regime `2 < r < p < ∞` uses symmetric `p'`-stable Gaussian-mixture laws with `p' = p / (p - 1) < r' = r / (r - 1) < 2`.

**Main declarations**

- `lp.summingENorm_one_to_innerProductSpace`.
- `ContinuousLinearMap.exists_summingENorm_piLp_top_le`.

**Sources**: [Diestel, Jarchow & Tonge 1995](https://doi.org/10.1017/cbo9780511526138), *Absolutely Summing Operators*; [Ledoux & Talagrand 1991](https://doi.org/10.1007/978-3-642-20212-4), *Probability in Banach Spaces*; [Lindenstrauss & Pełczyński 1968](https://doi.org/10.4064/sm-29-3-275-326), *Absolutely summing operators in Lp-spaces and their applications*; [Kwapień 1970](https://doi.org/10.4064/sm-38-1-193-201), *On a theorem of L. Schwartz and its applications to absolutely summing operators*


### Hilbert–Schmidt Operator Hilbert Space and Multilinear Hilbert–Schmidt Spaces

`PaperLib.Analysis.OperatorIdeal.MultilinearHilbertSchmidt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/MultilinearHilbertSchmidt.lean) · 72 public theorems · 17 definitions · 948 lines

Equips `((TauCeti.OperatorIdealFamily.hilbertSchmidt 𝕜).operatorGauge E F).Carrier` (abbreviated `TauCeti.HilbertSchmidtOp 𝕜 E F`) with its canonical Hilbert-space structure and develops the iterated multilinear Hilbert–Schmidt spaces `TauCeti.MultilinearHilbertSchmidt 𝕜 H Y i` for all arities $i \in \mathbb{N}$ over real or complex Hilbert spaces $H$ and $Y$.

**Main declarations**

- `ContinuousLinearMap.hilbertSchmidtEnergy_rankOne`, `isHilbertSchmidt_rankOne`, `hilbertSchmidtNorm_rankOne`, `hilbertSchmidtInner_rankOne`: rank-one Hilbert–Schmidt formulas.
- `TauCeti.HilbertSchmidtOp`, `instInnerHilbertSchmidtCarrier`, `instInnerProductSpaceHilbertSchmidtCarrier`, `instSeparableSpaceHilbertSchmidtCarrier`: Hilbert-space and separability instances on the Hilbert–Schmidt operator carrier.
- `TauCeti.HilbertSchmidtOp.ofIsHilbertSchmidt`, `columnEquiv`, `postComp`, `postCompLinearIsometryEquiv`, `preComp`, `rankOne`, `dense_span_rankOne`: column $\ell^2$-isometry, ideal composition maps, rank-one tensors, and finite-rank density.
- `TauCeti.MultilinearHilbertSchmidt`, `zeroEquiv`, `curryLeftEquiv`, `oneEquiv`, `toContinuousMultilinearMap`, `sq_norm_eq_tsum`, `inner_eq_tsum`: recursive spaces $\mathcal{L}_2^i(H, Y)$, contractive embedding into continuous $i$-linear maps, and multi-index orthonormal basis formulas.
- `TauCeti.MultilinearHilbertSchmidt.pureTensor`, `norm_pureTensor`, `inner_pureTensor`, `continuous_pureTensor`, `pureTensorMultilinear`, `dense_span_pureTensor`: pure tensors, multiplicative cross-norm, joint continuity, real multilinearity, and span density.

**Sources**: [Simon 2010](https://doi.org/10.1090/surv/120), *Trace Ideals and Their Applications*; [Defant & Floret 1993](https://doi.org/10.1016/s0304-0208(08)x7019-7), *Tensor Norms and Operator Ideals*; [Çalışkan & Pellegrino 2007](https://doi.org/10.1216/rmjm/1187453101), *On the Multilinear Generalizations of the Concept of Absolutely Summing Operators*; [Pełczyński 1967](https://doi.org/10.4064/sm-28-3-355-360), *A characterization of Hilbert-Schmidt operators*; [Botelho, Pellegrino & Rueda 2007](https://doi.org/10.2977/prims/1201012383), *On Composition Ideals of Multilinear Mappings and Homogeneous Polynomials*


### Ideals of Multilinear Operators, Homogeneous Polynomials, Hyper-Ideals, and Coherence

`PaperLib.Analysis.OperatorIdeal.MultilinearIdeal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/MultilinearIdeal.lean) · 57 public theorems · 27 definitions · 968 lines

Develops the Banach-space theory of ideals of continuous multilinear mappings and homogeneous polynomials, following Pietsch (1983), Floret and García (2003), Pellegrino and Ribeiro (2014), Botelho and Torres (2015), and Ribeiro, Santos, and Torres (2022) under standard Lean axioms.

**Main declarations**

- `ContinuousMultilinearMap`: `symmetrize`, `polarize_ofMultilinear`, `ofFunctionals`, `finiteTypeSubmodule`, `mulLinearRight`, `mulScalarForm`, `compMultilinearBlocks`.
- `PaperLib.ContinuousHomogeneousPoly`: `compRightCLM`, `polarize_compRightCLM`, `mulScalar`, `polarize_mulScalar`, `polarize_mulScalar_ofCLM`, `evalFirst`, `polarize_evalFirst`, `continuousMultilinearCurryFin1_polarize`.
- `MultilinearIdeal`: `IsBanachOperatorIdeal`, `IsBanachMultiIdeal`, `IsSymmetricMultiIdeal`, `IsStronglySymmetricMultiIdeal`, `IsBanachPolyIdeal`, `isBanachPolyIdeal_of_polarize`, `IsHyperIdeal`, `IsHyperIdeal.isBanachMultiIdeal`, `IsHyperIdeal.comp_deg_one`, `IsCoherentCompatible`, `isCoherentCompatible_of_polarize`, `IsStronglyCoherent`, `isStronglyCoherent_of_polarize`, `isHyperIdeal_top`, `isStronglyCoherent_top`, `isBanachOperatorIdeal_compactOperator`, `dunfordPettisSubmodule`, `isBanachOperatorIdeal_dunfordPettis`.

**Sources**: [Dineen 1999](https://doi.org/10.1007/978-1-4471-0869-6), *Complex Analysis on Infinite Dimensional Spaces*; [Defant & Floret 1993](https://doi.org/10.1016/s0304-0208(08)x7019-7), *Tensor Norms and Operator Ideals*; [Çalışkan & Pellegrino 2007](https://doi.org/10.1216/rmjm/1187453101), *On the Multilinear Generalizations of the Concept of Absolutely Summing Operators*; [Botelho, Pellegrino & Rueda 2007](https://doi.org/10.2977/prims/1201012383), *On Composition Ideals of Multilinear Mappings and Homogeneous Polynomials*; [Floret & Hunfeld 2001](https://doi.org/10.1090/s0002-9939-01-06228-1), *Ultrastability of ideals of homogeneous polynomials and multilinear mappings on Banach spaces*


### Naor–Regev Optimality of Mixed Krivine Schemes and Grothendieck Lower Bounds

`PaperLib.Analysis.OperatorIdeal.NaorRegevOptimality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/NaorRegevOptimality.lean) · 5 public theorems · 2 definitions · 1,220 lines

This module proves the Naor–Regev theorem that convex mixtures of finite-dimensional Krivine Gaussian rounding schemes achieve the exact real Grothendieck constant `grothendieckConstant`, deduces Grothendieck's classical lower bound `π / 2 ≤ grothendieckConstant`, and establishes the general reduction from any universal affine `(b_1, b_3)` inequality across Krivine schemes to an unconditional lower bound on `grothendieckConstant`.

**Main results**

- `PaperLib.Grothendieck.pi_div_two_le_grothendieckConstant`: Grothendieck's classical lower bound `π / 2 ≤ grothendieckConstant`.
- `PaperLib.Grothendieck.hasSum_mixed_gaussianCorrCoeff`: Maclaurin expansion of a finite convex mixture of Gaussian correlation functions.
- `PaperLib.Grothendieck.exists_mixed_krivine_admissible_of_lt`: for every `0 < γ < π / (2 * grothendieckConstant)`, there exists a finite convex mixture of odd Gaussian sign schemes in a single dimension `k ≥ 1` that is strictly inverse-majorant admissible at `γ`.
- `PaperLib.Grothendieck.sInf_mixed_krivine_eq_grothendieckConstant`: the infimum of `π / (2 * γ)` over all finite mixed Krivine schemes equals `grothendieckConstant`.
- `PaperLib.Grothendieck.grothendieckConstant_ge_of_affine_coeff_bound`: if `λ ≥ 1 / 2` and every finite-dimensional Krivine scheme satisfies `b_3 ≥ (1 + λ) * b_1 - (λ + 5 / 6)`, then `π * (1 + λ) / (2 * (λ + 5 / 6)) ≤ grothendieckConstant`.

**Sources**: [Grothendieck 1953](https://mathscinet.ams.org/mathscinet-getitem?mr=MR0094682), *Résumé de la théorie métrique des produits tensoriels topologiques*


### Isometric Nuclear–Trace-Class Equivalence and the Lidskii–Schmidt Canonical Trace

`PaperLib.Analysis.OperatorIdeal.NuclearTraceClass` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/NuclearTraceClass.lean) · 39 public theorems · 2 definitions · 930 lines

This module proves discrete equimeasurability of `TauCeti.decreasingRearrangement` for nonnegative cofinitely null families, establishes the isometric identification between Grothendieck's projective nuclear operators (`TauCeti.nuclearGauge`, `TauCeti.nuclearOperators`, `TauCeti.NuclearOperator`) and the trace-class singular-value ideal (`ContinuousLinearMap.nuclearENorm`, `TauCeti.OperatorIdealFamily.traceClass`) on Hilbert spaces together with exact Hilbert–Schmidt factorization, and develops the basis-independent canonical trace functional (`ContinuousLinearMap.operatorTrace`, `TauCeti.traceClassTraceCLM`), its exact dual norm, rectangular bimodule traciality, and nontrivial separation from Dixmier singular traces (`TauCeti.dixmierTrace`) on `ℓ²(ℕ, ℂ)`.

**Main declarations**

- `TauCeti.tsum_comp_ofReal_decreasingRearrangement`, `TauCeti.tsum_ofReal_decreasingRearrangement_rpow`, `TauCeti.tsum_ofReal_decreasingRearrangement`, `TauCeti.summable_decreasingRearrangement_iff`, `TauCeti.tsum_decreasingRearrangement`: discrete equimeasurability of `TauCeti.decreasingRearrangement` for nonnegative families tending to `0` along `Filter.cofinite`.
- `TauCeti.nuclearGauge_eq_nuclearENorm`, `TauCeti.mem_nuclearOperators_iff_mem_traceClass`, `TauCeti.nuclearOperators_eq_finiteSubmodule_traceClass`, `TauCeti.mem_nuclearOperators_iff_nuclearENorm_lt_top`, `TauCeti.mem_nuclearOperators_iff_summable_singularValue`, `TauCeti.NuclearOperator.traceClassEquiv`: equality `ν(T) = ‖T‖₁` of projective nuclear and singular-value gauges on Hilbert spaces and the resulting `𝕜`-linear isometric equivalence `NuclearOperator 𝕜 E F ≃ₗᵢ[𝕜] ((OperatorIdealFamily.traceClass 𝕜).operatorGauge E F).Carrier`.
- `ContinuousLinearMap.exists_isHilbertSchmidt_adjoint_comp_of_mem_traceClass`, `ContinuousLinearMap.IsHilbertSchmidt.nuclearENorm_comp_le_ofReal`, `ContinuousLinearMap.IsHilbertSchmidt.comp_mem_traceClass`: exact Hilbert–Schmidt factorization `T = S₂† ∘L S₁` of trace-class operators with `‖S₁‖_HS² = ‖S₂‖_HS² = ‖T‖₁` and converse composition bound `‖A ∘L B‖₁ ≤ ‖A‖_HS ‖B‖_HS`.
- `ContinuousLinearMap.summable_norm_inner_apply_of_mem_traceClass`, `ContinuousLinearMap.tsum_norm_inner_apply_le_nuclearENorm`, `ContinuousLinearMap.tsum_inner_apply_eq_operatorTrace_of_mem_traceClass`, `ContinuousLinearMap.operatorTrace_adjoint`, `ContinuousLinearMap.rankOne_mem_traceClass`, `ContinuousLinearMap.operatorTrace_rankOne`, `ContinuousLinearMap.operatorTrace_comp_comm`: absolute diagonal summability, basis independence, adjoint conjugation, rank-one evaluation, and rectangular bimodule traciality `(A ∘L T).operatorTrace = (T ∘L A).operatorTrace`.
- `TauCeti.traceClassTraceCLM`, `TauCeti.norm_traceClassTraceCLM`, `TauCeti.exists_mem_traceClass_operatorTrace_eq_one_dixmierTrace_eq_zero`, `TauCeti.exists_mem_logarithmic_notMem_traceClass_dixmierTrace_eq_one`: continuous linear trace functional on the trace-class Banach carrier, exact dual norm `1` on nontrivial Hilbert spaces, and domain-authentic separation from Dixmier traces on `ℓ²(ℕ, ℂ)`.

**Sources**: [Simon 2010](https://doi.org/10.1090/surv/120), *Trace Ideals and Their Applications*; [Ryan 2002](https://doi.org/10.1007/978-1-4471-3903-4), *Introduction to Tensor Products of Banach Spaces*; [Gohberg & Kreĭn 1969](https://doi.org/10.1090/mmono/018), *Introduction to the Theory of Linear Nonselfadjoint Operators in Hilbert Space*; [Grothendieck 1955](https://doi.org/10.1090/memo/0016), *Produits tensoriels topologiques et espaces nucléaires*; [Pełczyński 1967](https://doi.org/10.4064/sm-28-3-355-360), *A characterization of Hilbert-Schmidt operators*


### Trace-Class Tensor Products and Partial Traces on Completed Hilbert Tensor Products

`PaperLib.Analysis.OperatorIdeal.OperatorDilation.PartialTrace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/OperatorDilation/PartialTrace.lean) · 49 public theorems · 14 definitions · 1,486 lines

This module constructs the swap unitary, completed trace-class tensor product, and partial trace superoperators on trace-class endomorphism spaces `PaperLib.OperatorIdeal.TraceClassEnd` over completed complex Hilbert tensor products `UniformSpace.Completion (H₁ ⊗[ℂ] H₂)` under standard Lean axioms.

**Main declarations**

- `PaperLib.OperatorDilation.completionTensorSwap`, `PaperLib.OperatorDilation.traceClassCompletionTensorSwap`, and associated `@[simp]` / conjugation / trace / positivity / density-state lemmas: unitary swap equivalence on completed Hilbert tensor products and bipartite trace-class endomorphisms.
- `PaperLib.OperatorDilation.traceClassCompletionTensor` and associated norm, rank-one, positivity, trace, and density-state lemmas: completed tensor product of trace-class endomorphisms.
- `PaperLib.OperatorDilation.partialTraceFirstCLM`, `PaperLib.OperatorDilation.partialTraceSecondCLM`, and Riesz, bounded-operator duality, trace-preservation, positivity, density-state, rank-one, product-state, and swap lemmas: partial trace superoperators over the second and first factors.

**Literature-linked results**

- *theorem, close match* — Trace-norm contractivity, positivity, trace preservation, and bipartite tensor identities for partial traces. (49 declarations; Kaftal, Larson & Zhang 2009; Varopoulos 1974)

**Sources**: [Ryan 2002](https://doi.org/10.1007/978-1-4471-3903-4), *Introduction to Tensor Products of Banach Spaces*; [Takesaki 2003](https://doi.org/10.1007/978-3-662-10451-4), *Theory of Operator Algebras II*; [Kaftal, Larson & Zhang 2009](https://doi.org/10.1090/s0002-9947-09-04915-0), *Operator-valued frames*; [Varopoulos 1974](https://doi.org/10.1016/0022-1236(74)90071-8), *On an inequality of von Neumann and an application of the metric theory of tensor products to operators theory*


### Positive Operator Resolvents, Diagonal Functional Calculus, and Hermitian Dilations

`PaperLib.Analysis.OperatorIdeal.OperatorPowers` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/OperatorPowers.lean) · 53 public theorems · 4 definitions · 846 lines

Flags: 1 formalization caveat

This module provides a universe-polymorphic API for bounded operators on real Hilbert spaces, developed using only standard Lean axioms:

1. An elementary spectral-filter inequality `Real.rpow_div_add_le`.
2. Bounded inverses `ContinuousLinearMap.posAddSmulInv` of `A + lam • id` for positive operators `A` and positive scalars `lam`, together with positivity and operator-norm bounds.
3. Algebraic, Hilbert-Schmidt, and trace identities for real rank-one operators.
4. Loewner-order monotonicity for Bochner integrals of positive operators and for the operator trace on positive trace-class operators.
5. Diagonal operators `HilbertBasis.diagCLM` on an arbitrary Hilbert basis, including norm, Loewner order, continuous functional calculus, square roots, resolvents, and trace.
6. Continuous Hermitian dilations `ContinuousLinearMap.hermitianDilation` on `WithLp 2 (E × F)`, including self-adjointness, operator-norm preservation, and even power formulas.
7. An infinite-dimensional non-vacuity witness on `lp (fun _ : ℕ ↦ ℝ) 2`.

**Public declarations** (extracted from source; the module docstring lists none)

`rpow_div_add_le`, `isUnit_add_smul_id_of_isPositive`, `isStrictlyPositive_add_smul_id`, `posAddSmulInv`, `posAddSmulInv_def`, `posAddSmulInv_comp_self`, `self_comp_posAddSmulInv`, `posAddSmulInv_apply_add_smul`, `add_smul_posAddSmulInv_apply`, `isSelfAdjoint_posAddSmulInv`, `isPositive_posAddSmulInv`, `norm_posAddSmulInv_le`, `comp_posAddSmulInv_norm_le_one`, `adjoint_rankOne_real`, `adjoint_rankOne_comp_rankOne`, `rankOne_comp_adjoint_rankOne`, `rankOne_self_pow_succ`, `hilbertSchmidtNorm_rankOne_real`, `operatorTrace_rankOne_self`, `isPositive_integral_of_ae`, `integral_le_integral_of_ae_le`, `nuclearENorm_lt_top_of_le`, `operatorTrace_nonneg_of_isPositive`, `operatorTrace_mono_of_le`, `opNorm_le_operatorTrace_of_isPositive`, `diagCLM`, `diagCLM_def`, `diagCLM_repr_apply`, `diagCLM_apply_basis`, `diagCLM_zero`, `diagCLM_one`, `diagCLM_add`, `diagCLM_smul`, `diagCLM_mul`, `opNorm_diagCLM`, `isSelfAdjoint_diagCLM`, `isPositive_diagCLM`, `diagCLM_le_diagCLM`, `cfc_diagCLM_apply_basis`, `cfc_sqrt_diagCLM_apply_basis` …

**Sources**: [Reed & Simon 1972](https://doi.org/10.1016/b978-0-12-585001-8.x5001-6), *Methods of Modern Mathematical Physics*; [Simon 2010](https://doi.org/10.1090/surv/120), *Trace Ideals and Their Applications*; [Bhatia 1997](https://doi.org/10.1007/978-1-4612-0653-8), *Matrix Analysis*; [Birman & Solomyak 2003](https://doi.org/10.1007/s00020-003-1157-8), *Double Operator Integrals in a Hilbert Space*; [Balakrishnan 1960](https://doi.org/10.2140/pjm.1960.10.419), *Fractional powers of closed operators and the semigroups generated by them*


### Partial Trace, Hilbert–Schmidt Bipartite Representation, and Reduced Density Bounds

`PaperLib.Analysis.OperatorIdeal.PartialTrace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/PartialTrace.lean) · 65 public theorems · 14 definitions · 984 lines

This module develops the basis-independent partial trace and Hilbert–Schmidt representation of bipartite states on the completed Hilbert tensor product `UniformSpace.Completion (TensorProduct 𝕜 H₁ H₂)` of complete inner product spaces `H₁` and `H₂` over `𝕜` (`[RCLike 𝕜]`, covering both `ℝ` and `ℂ`), together with trace-norm perturbation estimates for reduced density operators and exact trace-norm evaluation for positive trace-class operators.

**Main declarations**

- `ContinuousLinearMap.nuclearENorm_eq_ofReal_re_operatorTrace_of_isPositive`: for any positive trace-class endomorphism `T : H →L[𝕜] H`, `T.nuclearENorm = ENNReal.ofReal (RCLike.re T.operatorTrace)`.
- `ContinuousLinearMap.nuclearENorm_sub_rankOne_le_of_decomp`: abstract reduced one-body density trace-norm estimate for operators decomposed as `γ = |φ⟩⟨φ| + |φ⟩⟨w| + |w⟩⟨φ| + γ_rem` with `γ_rem` positive and trace-class.
- `ContinuousLinearMap.HilbertDual`, `ContinuousLinearMap.HilbertDual.toDualEquiv`: canonical Hilbert-space structure on the continuous dual `StrongDual 𝕜 H` obtained via the conjugate-linear Riesz isometry, used to realize bipartite states as Hilbert–Schmidt operators.
- `ContinuousLinearMap.bipartiteToHS`: canonical `𝕜`-linear isometry mapping a bipartite state `Ψ ∈ UniformSpace.Completion (TensorProduct 𝕜 H₁ H₂)` to a Hilbert–Schmidt operator `K_Ψ : HilbertDual 𝕜 H₂ →L[𝕜] H₁` satisfying `K_{u ⊗ v}(f) = f(v) • u`, `(bipartiteToHS Ψ).IsHilbertSchmidt`, and `(bipartiteToHS Ψ).hilbertSchmidtNorm = ‖Ψ‖`.
- `ContinuousLinearMap.partialTraceSnd`, `ContinuousLinearMap.partialTraceFst`: partial traces `Tr_{H₂}(|Ψ⟩⟨Φ|) : H₁ →L[𝕜] H₁` and `Tr_{H₁}(|Ψ⟩⟨Φ|) : H₂ →L[𝕜] H₂` constructed via `K_Ψ ∘L K_Φ†`, with exact pure-tensor formulas, trace-class membership, trace-norm bound `nuclearENorm (partialTraceSnd Ψ Φ) ≤ ENNReal.ofReal (‖Ψ‖ * ‖Φ‖)`, perturbation bound `nuclearENorm (partialTraceSnd Ψ Ψ - partialTraceSnd Φ Φ)` `≤ ENNReal.ofReal ((‖Ψ‖ + ‖Φ‖) * ‖Ψ - Φ‖)`, positivity and self-adjointness on the diagonal, and expectation duality `operatorTrace (A ∘L partialTraceSnd Ψ Φ) = ⟪Φ, (A.rTensor H₂).completion Ψ⟫_𝕜`.
- Non-vacuity witnesses on `EuclideanSpace ℂ (Fin 2)`: product state (rank-one partial trace) and entangled Bell-type state `(e₀ ⊗ e₀ + e₁ ⊗ e₁) / √2` whose partial trace is `(1/2) • id` and is not rank-one.

**Sources**: [Simon 2010](https://doi.org/10.1090/surv/120), *Trace Ideals and Their Applications*; [Ryan 2002](https://doi.org/10.1007/978-1-4471-3903-4), *Introduction to Tensor Products of Banach Spaces*; [Paulsen 2003](https://doi.org/10.1017/cbo9780511546631), *Completely Bounded Maps and Operator Algebras*; [Grothendieck 1955](https://doi.org/10.1090/memo/0016), *Produits tensoriels topologiques et espaces nucléaires*


### Operator-Level Partial Trace Slicing on Trace-Class Bipartite Operators

`PaperLib.Analysis.OperatorIdeal.PartialTraceSlicing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorIdeal/PartialTraceSlicing.lean) · 10 public theorems · 3 definitions · 480 lines

This module lifts the bipartite state partial trace `ContinuousLinearMap.partialTraceSnd` to a contractive `ℂ`-linear operator `PaperLib.ContinuousLinearMap.partialTraceSndOp :` `PaperLib.OperatorIdeal.TraceClassEnd (UniformSpace.Completion (H₁ ⊗[ℂ] H₂)) →L[ℂ]` `PaperLib.OperatorIdeal.TraceClassEnd H₁` (`I ⊗ Tr`), establishing:

1. **Rank-one evaluation and contractivity**: `partialTraceSndOp` sends `|Ψ⟩⟨Φ|` to `Tr_{H₂}(|Ψ⟩⟨Φ|)` (`PaperLib.ContinuousLinearMap.partialTraceSndOp_traceClassRankOne`), evaluates on pure-tensor rank-one operators as `(I ⊗ Tr)(|u₁ ⊗ v₁⟩⟨u₂ ⊗ v₂|) = ⟪v₂, v₁⟫_ℂ • |u₁⟩⟨u₂|` (`PaperLib.ContinuousLinearMap.partialTraceSndOp_traceClassRankOne_tmul`), and is contractive: `‖partialTraceSndOp R‖ ≤ ‖R‖` (`PaperLib.ContinuousLinearMap.norm_partialTraceSndOp_le`).
2. **Trace slicing duality (`Tr(C (I ⊗ Tr)(R)) = Tr((C ⊗ I) R)`)**: for every bounded operator `C : H₁ →L[ℂ] H₁` and trace-class operator `R` on `UniformSpace.Completion (H₁ ⊗[ℂ] H₂)`, `TauCeti.traceClassTraceCLM ℂ H₁ (PaperLib.OperatorIdeal.mulLeftCLM C (partialTraceSndOp R)) =` `TauCeti.traceClassTraceCLM ℂ _ (PaperLib.OperatorIdeal.mulLeftCLM ((C.rTensor H₂).completion)` `R)` (`PaperLib.ContinuousLinearMap.traceClassTraceCLM_mulLeft_partialTraceSndOp`).
3. **Total trace preservation (`Tr((I ⊗ Tr)(R)) = Tr(R)`)**: specializing trace slicing duality to the identity operator gives `TauCeti.traceClassTraceCLM ℂ H₁ (partialTraceSndOp R) =` `TauCeti.traceClassTraceCLM ℂ _ R` (`PaperLib.ContinuousLinearMap.traceClassTraceCLM_partialTraceSndOp`).

**Main declarations**

- `PaperLib.ContinuousLinearMap.traceClassPartialSnd`: rank-one partial trace `Tr_{H₂}(|Ψ⟩⟨Φ|)` packaged in `PaperLib.OperatorIdeal.TraceClassEnd H₁`.
- `PaperLib.ContinuousLinearMap.partialTraceSndOp`: contractive `ℂ`-linear operator `PaperLib.OperatorIdeal.TraceClassEnd (UniformSpace.Completion (H₁ ⊗[ℂ] H₂)) →L[ℂ]` `PaperLib.OperatorIdeal.TraceClassEnd H₁`.
- `PaperLib.ContinuousLinearMap.partialTraceSndOp_traceClassRankOne`, `PaperLib.ContinuousLinearMap.partialTraceSndOp_traceClassRankOne_tmul`, `PaperLib.ContinuousLinearMap.norm_partialTraceSndOp_le`: evaluation and contractivity properties.
- `PaperLib.ContinuousLinearMap.traceClassTraceCLM_mulLeft_partialTraceSndOp`, `PaperLib.ContinuousLinearMap.traceClassTraceCLM_partialTraceSndOp`: cyclic trace duality `Tr(C (I ⊗ Tr)(R)) = Tr((C ⊗ I) R)` and total trace preservation `Tr((I ⊗ Tr)(R)) = Tr(R)`.

**Sources**: [Simon 2010](https://doi.org/10.1090/surv/120), *Trace Ideals and Their Applications*; [Ryan 2002](https://doi.org/10.1007/978-1-4471-3903-4), *Introduction to Tensor Products of Banach Spaces*; [Paulsen 2003](https://doi.org/10.1017/cbo9780511546631), *Completely Bounded Maps and Operator Algebras*; [Grothendieck 1955](https://doi.org/10.1090/memo/0016), *Produits tensoriels topologiques et espaces nucléaires*


