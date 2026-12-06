# Symmetric Fock

Area `PaperLib.Analysis.SymmetricFock` of DeepMind's PaperLib: 42 modules, 1,630 public theorems, 383 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 92 | Symmetric Bosonic Fock Space, Sectors, and Coherent Vectors |
| `BipartiteTensor` | 24 | Bipartite Tensor Factorization of Multi-Mode Symmetric Fock Space |
| `BogoliubovConjugation` | 3 | Bogoliubov Conjugation of Generalized Second Quantization and Wick's Theorem |
| `BogoliubovDynamics` | 92 | Symplectic Form, Bogoliubov Transformations, and Non-Autonomous Fock Propagators |
| `BogoliubovMatrix` | 75 | Symplectic Bogoliubov Matrices and the Bloch–Messiah Decomposition |
| `BogoliubovWick` | 9 | Bogoliubov–Vacuum Wick Theorem and Gaussian Expectation Identities |
| `CompactComposition` | 4 | Compact Composition Operators on Segal–Bargmann Spaces |
| `CompositionOperator` | 35 | Composition Operators on Segal–Bargmann Spaces |
| `ContractionTrace` | 3 | Contraction Second Quantization Trace Class and Gaussian Weyl Representation |
| `Core` | 10 | Coherent-Vector Core Density in the $(N + 1)^{1/2}$ Graph Norm |
| `CreationAnnihilation` | 42 | Bosonic Creation, Annihilation, Field Operators, CCR, and Energy Bounds |
| `DirectSum` | 25 | $\ell^2$ Direct Sums of Unbounded Self-Adjoint Operators and Spectral Shift Calculus |
| `FiniteModeBasis` | 31 | Finite-Mode Bosonic Occupation Basis, Mode Hopping, and $\mathrm{d}\Gamma$ Lie Algebra |
| `GeneralizedField` | 76 | Generalized Bosonic Field Operators, Higher Number Domains, and Vacuum Wick's Theorem |
| `GeneralizedSecondQuant` | 15 | Generalized Second Quantization on Bosonic Symmetric Fock Space |
| `ModeSqueezer` | 41 | Multi-Mode Orthogonal Bosonic Squeezing Unitaries and Uniform Moment Bounds |
| `NumberBasis` | 99 | Single-Mode Fock Number Basis, Finite-Particle Endomorphisms, Shifts, and Newton Normal Ordering |
| `NumberOperator` | 89 | Functorial Second Quantization, Number Operator, and Bounded $\mathrm{d}\Gamma$ |
| `OccupationBasis` | 48 | Multi-Mode Fock Occupation Bases, Displaced Thermal States, and Coherent Overlaps |
| `OneModeSqueezer` | 35 | Single-Mode Bosonic Squeezing Unitary and Bogoliubov Conjugation |
| `PairOperators` | 68 | Admissible Doubled-Space Operators and Bosonic Pair Creation/Annihilation |
| `PhotonStatistics` | 10 | Photon-Number Distributions, Laguerre Formulas, and Moment Generating Functions |
| `QuantumBochner` | 7 | Quantum Bochner Theorem on Finite-Mode Bosonic Fock Spaces |
| `QuantumCharFun` | 27 | Normal Quantum States and Quantum Characteristic Functions on Symmetric Fock Space |
| `SecondQuantWeyl` | 15 | Weyl-Shift Laws and Hilbert-Basis Expansions for Generalized Second Quantization |
| `SecondQuantization` | 30 | Unbounded Differential Second Quantization $\mathrm{d}\Gamma(A)$ |
| `SegalBargmann` | 100 | Holomorphic Segal–Bargmann Realization and Two-Space Second Quantization |
| `ShaleStinespring` | 42 | Infinite-Mode Bogoliubov Transformations and Shale–Stinespring Unitaries |
| `ShaleStinespringCore` | 35 | Shale–Stinespring Core Infrastructure: Functorial Fock Equivalences and Tensor Squeezing |
| `SiteOperators` | 145 | Multi-Mode Site Operators, Site Number Operators, and Occupation Projections |
| `SqueezedVacuum` | 12 | Squeezed Vacuum Distribution and Quantitative Moment Bounds |
| `Squeezing` | 46 | Fock Number Basis, Hermite–Fock Correspondence, Position Dilation, and Phase Rotation |
| `SqueezingGenerator` | 22 | Squeezing Generator, Sobolev Norms, Strong Derivative, and Quadratic Bogoliubov Laws |
| `SqueezingUnitary` | 39 | One-Mode Bosonic Squeezing Unitary, Strongly Continuous Group, and Stone Generator |
| `ThermalState` | 14 | Total Photon-Number Threshold Projections and Purification Fidelity of Displaced Thermal States |
| `TwoModeBargmann` | 15 | Two-Mode Segal–Bargmann Equivalence and Schwartz Characterization |
| `TwoModeSchwartz` | 70 | Two-Mode Bosonic Fock Space, Rapid-Decay Schwartz Core, and Two-Mode CCRs |
| `TwoModeSqueezing` | 26 | Two-Mode Squeezing Unitary Group, Vacuum Expansion, and Bogoliubov Conjugation |
| `Weyl` | 25 | Bosonic Weyl Unitary Operators, CCR, Difference Bounds, and Stone Generator |
| `WeylConjugation` | 14 | Weyl Conjugation, Domain Preservation, and $\mathrm{d}\Gamma(A)$ Shift Identities |
| `WeylInversion` | 6 | Glauber Schur Orthogonality and Weyl Inversion on Finite-Mode Symmetric Fock Spaces |
| `WeylKernel` | 14 | Weyl-Contraction Kernels and Multi-Mode Fock Product Factorization |

### Symmetric Bosonic Fock Space, Sectors, and Coherent Vectors

`PaperLib.Analysis.SymmetricFock.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SymmetricFock/Basic.lean) · 92 public theorems · 22 definitions · 1,014 lines

Construction of completed $n$-fold Hilbert tensor powers `PaperLib.SymmetricFock.TensorPow`, symmetric $n$-particle Hilbert sectors `PaperLib.SymmetricFock.SymSector`, bounded sector creation and annihilation operators with exact canonical commutation relations (CCR), and the symmetric (bosonic) Fock space `PaperLib.SymmetricFock.SymFock` over an arbitrary complex Hilbert space $H$, together with the vacuum, dense finite-particle subspace, exponential (coherent) vectors, normalized coherent states, and totality. All results are proved under standard Lean axioms.

**Main declarations**

- `PaperLib.SymmetricFock.TensorPow`, `PaperLib.SymmetricFock.TensorPow.zeroEquiv`, `PaperLib.SymmetricFock.TensorPow.succIncl`, `PaperLib.SymmetricFock.TensorPow.purePow`, `PaperLib.SymmetricFock.TensorPow.liftSucc`, `PaperLib.SymmetricFock.TensorPow.contractFirst`, `PaperLib.SymmetricFock.TensorPow.dirDerivPurePow`
- `PaperLib.SymmetricFock.symSubmodule`, `PaperLib.SymmetricFock.SymSector`, `PaperLib.SymmetricFock.symPow`, `PaperLib.SymmetricFock.symSectorZeroEquiv`, `PaperLib.SymmetricFock.dense_span_range_symPow`, `PaperLib.SymmetricFock.ext_symSector_clm`, `PaperLib.SymmetricFock.eq_of_inner_symPow_right`, `PaperLib.SymmetricFock.dirDerivSymPow`
- `PaperLib.SymmetricFock.annihilSector`, `PaperLib.SymmetricFock.createSector`, `PaperLib.SymmetricFock.annihilSector_comp_createSector_zero`, `PaperLib.SymmetricFock.annihilSector_createSector_succ_comp`, `PaperLib.SymmetricFock.annihilSector_comm`, `PaperLib.SymmetricFock.createSector_comm`
- `PaperLib.SymmetricFock.SymFock`, `PaperLib.SymmetricFock.sectorIncl`, `PaperLib.SymmetricFock.vacuum`, `PaperLib.SymmetricFock.FiniteParticleSubmodule`, `PaperLib.SymmetricFock.dense_finiteParticleSubmodule`, `PaperLib.SymmetricFock.expVec`, `PaperLib.SymmetricFock.coherentState`, `PaperLib.SymmetricFock.inner_expVec`, `PaperLib.SymmetricFock.continuous_expVec`, `PaperLib.SymmetricFock.dense_span_range_expVec`

**Literature-linked results**

- *theorem, close match* — Completed Hilbert tensor powers, symmetric n-particle subspaces and sectors, symmetric pure tensor powers, and dense symmetric span characterizations. (37 declarations; Cook 1953; Bargmann 1961)
- *theorem, close match* — Bounded sector creation and annihilation operators, Hilbert-adjoint duality, and finite-sector canonical commutation relations. (20 declarations; Cook 1953; Araki & Woods 1963)
- *theorem, close match* — Symmetric bosonic Fock direct sum, vacuum vector, dense finite-particle subspace, exponential coherent vectors, normalized coherent states, and totality. (38 declarations; Bargmann 1961; Hudson & Parthasarathy 1984)

**Sources**: [Bratteli & Robinson 1997](https://doi.org/10.1007/978-3-662-03444-6), *Operator Algebras and Quantum Statistical Mechanics*; [Parthasarathy 1992](https://doi.org/10.1007/978-3-0348-0566-7), *An Introduction to Quantum Stochastic Calculus*; [Cook 1953](https://doi.org/10.1090/s0002-9947-1953-0053784-4), *The mathematics of second quantization*; [Bargmann 1961](https://doi.org/10.1002/cpa.3160140303), *On a Hilbert space of analytic functions and an associated integral transform. Part I*; [Araki & Woods 1963](https://doi.org/10.1063/1.1704002), *Representations of the Canonical Commutation Relations Describing a Nonrelativistic Infinite Free Bose Gas*; [Hudson & Parthasarathy 1984](https://doi.org/10.1007/bf01258530), *Quantum Ito's formula and stochastic evolutions*


### Bipartite Tensor Factorization of Multi-Mode Symmetric Fock Space

`PaperLib.Analysis.SymmetricFock.BipartiteTensor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SymmetricFock/BipartiteTensor.lean) · 24 public theorems · 4 definitions · 468 lines

Canonical unitary equivalence `SymmetricFock.bipartiteFockEquiv l r` identifying `SymFock (EuclideanSpace ℂ (Fin (l + r)))` with the completed Hilbert tensor product `HilbertTensor ℂ (SymFock (EuclideanSpace ℂ (Fin l))) (SymFock (EuclideanSpace ℂ (Fin r)))`, sending multi-mode Fock occupation basis vectors to tensor products of left- and right-region occupation basis vectors, together with unitary conjugation of product-weight diagonal operators, single-site occupation projections, and multi-site cutoff projections.

**Main declarations**

- `SymmetricFock.finAddFunEquiv`, `SymmetricFock.lpAddEquiv`, `SymmetricFock.bipartiteTensorBasis`
- `SymmetricFock.bipartiteFockEquiv`, `SymmetricFock.bipartiteFockEquiv_fockOccupationBasis`, `SymmetricFock.bipartiteFockEquiv_symm_tmul_fockOccupationBasis`, `SymmetricFock.bipartiteFockEquiv_vacuum`
- `SymmetricFock.bipartiteFockEquiv_conj_fockDiagOp`, `SymmetricFock.bipartiteFockEquiv_conj_siteOccLeProj_castAdd`, `SymmetricFock.bipartiteFockEquiv_conj_siteOccLeProj_natAdd`, `SymmetricFock.bipartiteFockEquiv_conj_multiSiteCutoffProj`

**Literature-linked results**

- *theorem, close match* — Canonical unitary equivalence factoring multi-mode symmetric Fock space into completed left- and right-region Fock tensor products on occupation bases. (20 declarations; Hudson & Parthasarathy 1984; Araki & Woods 1963)
- *theorem, narrower than source* — Unitary conjugation of product-weight diagonal Fock operators and single- and multi-site occupation cutoff projections across bipartite factorization. (4 declarations; Hudson & Parthasarathy 1984)

**Sources**: [Parthasarathy 1992](https://doi.org/10.1007/978-3-0348-0566-7), *An Introduction to Quantum Stochastic Calculus*; [Meyer 1993](https://doi.org/10.1007/978-3-662-21558-6), *Quantum Probability for Probabilists*; [Hudson & Parthasarathy 1984](https://doi.org/10.1007/bf01258530), *Quantum Ito's formula and stochastic evolutions*; [Araki & Woods 1963](https://doi.org/10.1063/1.1704002), *Representations of the Canonical Commutation Relations Describing a Nonrelativistic Infinite Free Bose Gas*


### Bogoliubov Conjugation of Generalized Second Quantization and Wick's Theorem

`PaperLib.Analysis.SymmetricFock.BogoliubovConjugation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SymmetricFock/BogoliubovConjugation.lean) · 3 public theorems · 1 definitions · 1,457 lines

Paper-independent Bogoliubov conjugation identities on `SymmetricFock.SymFock H` for generalized second quantization `SymmetricFock.dGammaGen` and quasifree vacuum expectations under `SymmetricFock.bogoliubovUnitary`:

1. **Conjugation of `dGammaGen`** (`bogoliubovUnitary_dGammaGen_bogoliubovUnitary_symm` and `bogoliubovUnitary_symm_dGammaGen_bogoliubovUnitary`): exact formula $$U_B\,\mathrm{d}\Gamma_J[T, y]\,U_B^\star = \mathrm{d}\Gamma_J\bigl[B T B^\star,\, \tfrac{1}{2} q_J^*(B q_J(y))\bigr]$$ on $\mathcal{D}(\mathcal{N})$ for every admissible `T` and `y : H`.
2. **Concrete non-vacuity witness** (`bogoliubov_complex_witness`): explicit nontrivial squeezing on `H = ℂ` verifying nontrivial `dGammaGen` conjugation shifts under `bogoliubovUnitary`.

**Public declarations** (extracted from source; the module docstring lists none)

`bogoliubovUnitary_dGammaGen_bogoliubovUnitary_symm`, `bogoliubovUnitary_symm_dGammaGen_bogoliubovUnitary`, `bogoliubov_complex_witness`

**Literature-linked results**

- *theorem, close match* — Exact conjugation identities for generalized second quantization under Shale-Stinespring Bogoliubov unitaries on the number-operator domain and squeezing witnesses. (3 declarations; Shale 1962; Bruneau & Dereziński 2007)

**Sources**: [Dereziński & Gérard 2013](https://doi.org/10.1017/cbo9780511894541), *Mathematics of Quantization and Quantum Fields*; [Bratteli & Robinson 1997](https://doi.org/10.1007/978-3-662-03444-6), *Operator Algebras and Quantum Statistical Mechanics*; [Shale 1962](https://doi.org/10.1090/s0002-9947-1962-0137504-6), *Linear Symmetries of Free Boson Fields*; [Bruneau & Dereziński 2007](https://doi.org/10.1063/1.2435597), *Bogoliubov Hamiltonians and one-parameter groups of Bogoliubov transformations*


### Symplectic Form, Bogoliubov Transformations, and Non-Autonomous Fock Propagators

`PaperLib.Analysis.SymmetricFock.BogoliubovDynamics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SymmetricFock/BogoliubovDynamics.lean) · 92 public theorems · 15 definitions · 1,217 lines

Foundational theory of linear Bogoliubov transformations on a complex Hilbert space `H`, their unitary implementations on symmetric bosonic Fock space `SymFock H`, and non-autonomous unitary propagators solving quadratic-form Schrödinger evolution equations, proved under standard Lean axioms:

- Canonical real symplectic form `symplecticForm f g = (⟪f, g⟫_ℂ).im`, symplectic maps `IsSymplecticMap`, and Bogoliubov transformations `IsBogoliubovTransform`, together with group closure, embedding of complex unitaries, decomposition into complex-linear and conjugate-linear parts (`bogoliubovLinearPart`, `bogoliubovAntilinearPart`), the canonical norm identity `‖U_T f‖² - ‖V_T f‖² = ‖f‖²`, injectivity of `U_T`, characterization of unitary Bogoliubov maps (`V_T = 0`), and the 1-mode bosonic squeezing transformation `squeezeTransform r`;
- Unitary Bogoliubov implementation `ImplementsBogoliubov T 𝒰` on `SymFock H`, group closure, automatic symplectic invariance from Weyl CCR implementation, second-quantized unitary implementation `implementsBogoliubov_secondQuantUnitary`, coherent-state transformation, and number-operator invariance;
- Two-parameter strongly continuous unitary propagators `IsUnitaryPropagator` and quadratic-form evolution `IsQuadraticFormPropagator`, realized on `SymFock H` both by autonomous Stone propagators (`stonePropagator`, `secondQuantPropagator`) and by non-autonomous time-dependent frequency propagators (`phaseShiftPropagator`, `secondQuantPhasePropagator`) with respect to the time-dependent number quadratic form `numberForm ω`;
- Non-degenerate positive and negative witnesses on `H = ℂ` and `SymFock ℂ`.

**Main declarations**

- `SymmetricFock.symplecticForm`, `SymmetricFock.IsSymplecticMap`, `SymmetricFock.IsBogoliubovTransform`, `SymmetricFock.bogoliubovLinearPart`, `SymmetricFock.bogoliubovAntilinearPart`, `SymmetricFock.squeezeTransform`
- `SymmetricFock.ImplementsBogoliubov`, `SymmetricFock.implementsBogoliubov_secondQuantUnitary`, `SymmetricFock.ImplementsBogoliubov.isBogoliubovTransform`, `SymmetricFock.secondQuantUnitary_numberOp`
- `SymmetricFock.IsUnitaryPropagator`, `SymmetricFock.IsQuadraticFormPropagator`, `SymmetricFock.stonePropagator`, `SymmetricFock.secondQuantPropagator`, `SymmetricFock.phaseUnit`, `SymmetricFock.phaseShiftPropagator`, `SymmetricFock.secondQuantPhasePropagator`, `SymmetricFock.numberForm`
- `SymmetricFock.exists_nonUnitary_bogoliubovTransform`, `SymmetricFock.not_isSymplecticMap_two_smul_id`, `SymmetricFock.isQuadraticFormPropagator_secondQuantPhasePropagator_quad`, `SymmetricFock.secondQuantPhasePropagator_quad_nonAutonomous`, `SymmetricFock.not_isUnitaryPropagator_phaseUnit_sq`

**Literature-linked results**

- *theorem, close match* — Canonical imaginary-part symplectic form, real-linear symplectic and Bogoliubov transformations, linear-antilinear decomposition, norm identity, and single-mode squeezing. (46 declarations; Shale 1962; Ruijsenaars 1978)
- *theorem, close match* — Unitary Fock-space implementation of Bogoliubov transformations, group closure, Weyl symplectic compatibility, and second-quantized unitary implementation. (19 declarations; Shale 1962; Bruneau & Dereziński 2007)
- *theorem, close match* — Strongly continuous two-parameter unitary propagators and autonomous or time-dependent frequency quadratic-form Schrödinger evolution on symmetric Fock space. (27 declarations; Bruneau & Dereziński 2007)

**Sources**: [Dereziński & Gérard 2013](https://doi.org/10.1017/cbo9780511894541), *Mathematics of Quantization and Quantum Fields*; [de Gosson 2006](https://doi.org/10.1007/3-7643-7575-2), *Symplectic Geometry and Quantum Mechanics*; [Shale 1962](https://doi.org/10.1090/s0002-9947-1962-0137504-6), *Linear Symmetries of Free Boson Fields*; [Ruijsenaars 1978](https://doi.org/10.1016/0003-4916(78)90006-4), *On Bogoliubov transformations. II. The general case*; [Bruneau & Dereziński 2007](https://doi.org/10.1063/1.2435597), *Bogoliubov Hamiltonians and one-parameter groups of Bogoliubov transformations*


### Symplectic Bogoliubov Matrices and the Bloch–Messiah Decomposition

`PaperLib.Analysis.SymmetricFock.BogoliubovMatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SymmetricFock/BogoliubovMatrix.lean) · 75 public theorems · 14 definitions · 1,239 lines

Operator-theoretic theory of bosonic Shale–Stinespring Bogoliubov generator matrices on a complex Hilbert space `H` with conjugation `J : H ≃ₗᵢ⋆[ℂ] H` (`PaperLib.InnerProductSpace.IsConjugation J`):

1. **Conjugation calculus (`PaperLib.InnerProductSpace.conjOp`)**: adjoint, positivity, continuous functional calculus (`conjOp_cfc`, `conjOp_sqrt`), Hilbert–Schmidt/trace-class invariance, `operatorTrace_conjOp`, and real-linear functional-calculus intertwining.
2. **Bogoliubov generator matrices (`SymmetricFock.BogoliubovMap`)**: `2 × 2` symplectic block representation `toBlockOp`, invertibility `isUnit_U`, and polar factorization `polarUnitaryU`.
3. **Group structure & constructors**: `one`, `inv`, `comp`, `ofUnitary`, `ofPosComm`, `ofDiag`.
4. **Functional-calculus intertwining**: `cfc f (V V†) (J (U x)) = J (U (cfc f (V† V) x))`, `cfc f (V V†) (V x) = V (cfc f (V† V) x)`, shifted inverses, square roots, and real powers.
5. **Bloch–Messiah / Autonne–Takagi decomposition** (`exists_blochMessiah_decomp`) and explicit non-vacuity witnesses on `ℂ` and `EuclideanSpace ℂ (Fin 2)`.

**Public declarations** (extracted from source; the module docstring lists none)

`conjOp_conjOp`, `conjOp_zero`, `conjOp_add`, `conjOp_neg`, `conjOp_sub`, `conjOp_smul`, `conjOp_smul_real`, `conjOp_comp`, `norm_conjOp`, `conjOp_adjoint`, `conjOp_isSelfAdjoint`, `conjOp_isPositive`, `conjOpStarAlgEquiv`, `conjOpStarAlgEquiv_apply`, `conjOpStarAlgEquiv_symm`, `continuous_conjOpStarAlgEquiv`, `conjOp_cfc`, `conjOp_sqrt`, `conjOp_isHilbertSchmidt`, `hilbertSchmidtNorm_conjOp`, `conjOp_mem_traceClass`, `operatorTrace_conjOp`, `cfc_intertwine_of_intertwine`, `BogoliubovMap`, `toBlockOp`, `toBlockOp_def`, `toBlockOp_apply`, `toBlockOp_injective`, `toBlockOp_symplectic_left`, `toBlockOp_symplectic_right`, `adjoint_U_comp_U_eq`, `U_comp_adjoint_U_eq`, `adjoint_U_comp_J_V_apply`, `V_comp_adjoint_U_apply`, `isUnit_U`, `polarUnitaryU`, `polarUnitaryU_toContinuousLinearMap`, `polarUnitaryU_symm_toContinuousLinearMap`, `U_eq_polarUnitaryU_comp_sqrt`, `one` …

**Literature-linked results**

- *theorem, close match* — Antiunitary conjugation calculus for bounded Hilbert-space operators, continuous functional calculus intertwining, and Hilbert-Schmidt and trace-class invariance. (21 declarations; Ruijsenaars 1977; Ruijsenaars 1978)
- *theorem, close match* — Shale-Stinespring bosonic Bogoliubov block matrices, group operations, polar factorization, and functional-calculus intertwining identities. (51 declarations; Shale 1962; Ruijsenaars 1978)
- *theorem, close match* — Bloch-Messiah singular-value diagonalization of bosonic Bogoliubov generator matrices and finite-mode non-vacuity witnesses. (3 declarations; Ruijsenaars 1978; Bruneau & Dereziński 2007)

**Sources**: [Dereziński & Gérard 2013](https://doi.org/10.1017/cbo9780511894541), *Mathematics of Quantization and Quantum Fields*; [Perelomov 1986](https://doi.org/10.1007/978-3-642-61629-7), *Generalized Coherent States and Their Applications*; [Ruijsenaars 1977](https://doi.org/10.1063/1.523295), *On Bogoliubov transformations for systems of relativistic charged particles*; [Ruijsenaars 1978](https://doi.org/10.1016/0003-4916(78)90006-4), *On Bogoliubov transformations. II. The general case*; [Shale 1962](https://doi.org/10.1090/s0002-9947-1962-0137504-6), *Linear Symmetries of Free Boson Fields*; [Bruneau & Dereziński 2007](https://doi.org/10.1063/1.2435597), *Bogoliubov Hamiltonians and one-parameter groups of Bogoliubov transformations*


### Bogoliubov–Vacuum Wick Theorem and Gaussian Expectation Identities

`PaperLib.Analysis.SymmetricFock.BogoliubovWick` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SymmetricFock/BogoliubovWick.lean) · 9 public theorems · 1 definitions · 418 lines

Bogoliubov–vacuum expectation identities on `SymmetricFock.SymFock H` for `SymmetricFock.bogoliubovUnitary`:

1. **Bogoliubov–vacuum two-point contraction (`bogoliubovVacuumPair`)**: definition `bogoliubovVacuumPair B F₁ F₂ = vacuumPair J (B.toBlockOp F₁) (B.toBlockOp F₂)` and explicit block-entry inner-product expansion `bogoliubovVacuumPair_eq_inner`.
2. **Bogoliubov–Vacuum Wick Theorem**: arbitrary odd- and even-order vacuum expectation identities (`inner_bogoliubovUnitary_symm_vacuum_genAnnihilProd_odd`, `inner_bogoliubovUnitary_symm_vacuum_genAnnihilProd_even`), together with explicit 1-, 2-, 3-, and 4-point specialization formulas (`inner_bogoliubovUnitary_symm_vacuum_genAnnihilOp_{one,two,three,four}`).

**Public declarations** (extracted from source; the module docstring lists none)

`bogoliubovVacuumPair`, `bogoliubovVacuumPair_def`, `bogoliubovVacuumPair_eq_inner`, `inner_bogoliubovUnitary_symm_vacuum_genAnnihilProd_odd`, `inner_bogoliubovUnitary_symm_vacuum_genAnnihilProd_even`, `inner_bogoliubovUnitary_symm_vacuum_genAnnihilOp_one`, `inner_bogoliubovUnitary_symm_vacuum_genAnnihilOp_two`, `inner_bogoliubovUnitary_symm_vacuum_genAnnihilOp_three`, `inner_bogoliubovUnitary_symm_vacuum_genAnnihilOp_four`, `bogoliubovWick_complex_witness`

**Literature-linked results**

- *theorem, close match* — Bogoliubov-vacuum two-point contraction covariance and odd- and even-order quasifree Wick expectation identities for generalized annihilation products. (9 declarations; Araki & Woods 1963; Shale 1962)

**Sources**: [Dereziński & Gérard 2013](https://doi.org/10.1017/cbo9780511894541), *Mathematics of Quantization and Quantum Fields*; [Bratteli & Robinson 1997](https://doi.org/10.1007/978-3-662-03444-6), *Operator Algebras and Quantum Statistical Mechanics*; [Araki & Woods 1963](https://doi.org/10.1063/1.1704002), *Representations of the Canonical Commutation Relations Describing a Nonrelativistic Infinite Free Bose Gas*; [Shale 1962](https://doi.org/10.1090/s0002-9947-1962-0137504-6), *Linear Symmetries of Free Boson Fields*


### Compact Composition Operators on Segal–Bargmann Spaces

`PaperLib.Analysis.SymmetricFock.CompactComposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SymmetricFock/CompactComposition.lean) · 4 public theorems · 3 definitions · 592 lines

Compactness of second quantization $\Gamma(K)$ for compact strict contractions $\|K\| < 1$, Trieu Le's compactness characterization for bounded composition operators $C_\varphi : \mathcal{H}(H_2) \to_L \mathcal{H}(H_1)$ ($\varphi(z) = A z + b$ with $A$ compact and $\|A\| < 1$), and its finite-dimensional specialization.

**Main declarations**

- `SymmetricFock.isCompactOperator_secondQuantContraction₂`
- `SymmetricFock.SegalBargmann.isCompactOperator_compOp_iff`
- `SymmetricFock.SegalBargmann.isCompactOperator_compOp_iff_finiteDimensional`
- `SymmetricFock.SegalBargmann.isCompactOperator_compOp_zero_complex`

**Literature-linked results**

- *theorem, exact match* — Compactness of contraction second quantization for compact strict contractions and Trieu Le's compactness characterization for bounded composition operators between Segal-Bargmann spaces. (4 declarations; Le 2017; Le 2014)

**Sources**: [Zhu 2012](https://doi.org/10.1007/978-1-4419-8801-0), *Analysis on Fock Spaces*; [Folland 1989](https://doi.org/10.1515/9781400882427), *Harmonic Analysis in Phase Space*; [Le 2017](https://doi.org/10.7900/jot.2016jun10.2102), *Composition operators between Segal-Bargmann spaces*; [Le 2014](https://doi.org/10.1112/blms/bdu046), *Normal and isometric weighted composition operators on the Fock space*


### Composition Operators on Segal–Bargmann Spaces

`PaperLib.Analysis.SymmetricFock.CompositionOperator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SymmetricFock/CompositionOperator.lean) · 35 public theorems · 13 definitions · 1,496 lines

Flags: 2 formalization caveats

Boundedness, exact operator norm, essential norm, compactness, and finite-dimensional characterizations for composition operators $C_\varphi f = f \circ \varphi$ acting between holomorphic Segal–Bargmann spaces $\mathcal{H}(\mathfrak{h}_2) \to \mathcal{H}(\mathfrak{h}_1)$ over complex Hilbert spaces $\mathfrak{h}_1, \mathfrak{h}_2$.

**Main declarations**

- Minimal-norm preimages and contraction defect operators: `SymmetricFock.IsMinNormPreimage`, `SymmetricFock.minNormPreimage`, `SymmetricFock.existsUnique_isMinNormPreimage`, `SymmetricFock.norm_sq_eq_of_isMinNormPreimage`, `SymmetricFock.defectOp`, `SymmetricFock.defectOp_mul_self`, `SymmetricFock.norm_defectOp_sq`, `SymmetricFock.comp_defectOp`, `SymmetricFock.defectOp_comp_adjoint`, `SymmetricFock.isMinNormPreimage_defectOp_adjoint_iff`, `SymmetricFock.norm_affine_sq_sub_norm_sq`.
- Bounded composition operators and reproducing-kernel adjoint identities: `SymmetricFock.SegalBargmann.IsBoundedCompSymbol`, `SymmetricFock.SegalBargmann.compOp`, `SymmetricFock.SegalBargmann.compOp_apply`, `SymmetricFock.SegalBargmann.compOp_adjoint_scalarKer`, `SymmetricFock.SegalBargmann.compOp_adjoint_normKerFun`, `SymmetricFock.SegalBargmann.norm_compOp_adjoint_normKerFun`.
- Trieu Le's boundedness, exact norm, and essential norm theorems, and Carswell–MacCluer–Schuster's finite-dimensional characterization (see also `PaperLib.Analysis.SymmetricFock.CompactComposition` for compactness): `SymmetricFock.SegalBargmann.norm_compOp_eq_of_isMinNormPreimage`, `SymmetricFock.SegalBargmann.norm_compOp_sq_eq_of_isMinNormPreimage`, `SymmetricFock.SegalBargmann.isBoundedCompSymbol_iff`, `SymmetricFock.SegalBargmann.essentialNorm_compOp_eq_opNorm_of_opNorm_eq_one`, `SymmetricFock.SegalBargmann.isBoundedCompSymbol_iff_finiteDimensional`, `SymmetricFock.SegalBargmann.norm_compOp_eq_of_finiteDimensional`.

**Literature-linked results**

- *theorem, close match* — Minimal-norm preimages for bounded self-adjoint operators and contraction defect operator identities underlying infinite-dimensional Fock composition norms. (19 declarations; Le 2017)
- *theorem, exact match* — Bounded affine composition symbols on Segal-Bargmann spaces over Hilbert spaces, reproducing-kernel adjoint action, exact operator norm, and essential norm formulas. (16 declarations; Le 2017; Le 2014)

**Sources**: [Zhu 2012](https://doi.org/10.1007/978-1-4419-8801-0), *Analysis on Fock Spaces*; [Parthasarathy 1992](https://doi.org/10.1007/978-3-0348-0566-7), *An Introduction to Quantum Stochastic Calculus*; [Le 2017](https://doi.org/10.7900/jot.2016jun10.2102), *Composition operators between Segal-Bargmann spaces*; [Le 2014](https://doi.org/10.1112/blms/bdu046), *Normal and isometric weighted composition operators on the Fock space*


### Contraction Second Quantization Trace Class and Gaussian Weyl Representation

`PaperLib.Analysis.SymmetricFock.ContractionTrace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SymmetricFock/ContractionTrace.lean) · 3 public theorems · 7 definitions · 395 lines

Finite-mode symmetric tensor sector dimension bounds (`Nat.multichoose n k`), positivity and trace-class membership of contraction second quantizations $\Gamma(r I_{\mathbb{C}^n})$ for $0 \le r < 1$, and their Gaussian-weighted strong Weyl integral representation on `SymFock (EuclideanSpace ℂ (Fin n))`.

**Main declarations**

- `SymmetricFock.finrank_symSector_le`
- `SymmetricFock.mem_traceClass_secondQuantContraction_smul`
- `SymmetricFock.strongIntegral_gaussian_weylOp_eq_secondQuantContraction`

**Literature-linked results**

- *theorem, close match* — Symmetric sector dimension bounds, trace-class membership of strict scalar contraction second quantizations, and Gaussian-weighted strong Weyl integral representations. (3 declarations; Cahill & Glauber 1969; Bargmann 1961)

**Sources**: [Parthasarathy 1992](https://doi.org/10.1007/978-3-0348-0566-7), *An Introduction to Quantum Stochastic Calculus*; [Holevo 2011](https://doi.org/10.1007/978-88-7642-378-9), *Probabilistic and Statistical Aspects of Quantum Theory*; [Cahill & Glauber 1969](https://doi.org/10.1103/physrev.177.1857), *Ordered Expansions in Boson Amplitude Operators*; [Bargmann 1961](https://doi.org/10.1002/cpa.3160140303), *On a Hilbert space of analytic functions and an associated integral transform. Part I*


### Coherent-Vector Core Density in the $(N + 1)^{1/2}$ Graph Norm

`PaperLib.Analysis.SymmetricFock.Core` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SymmetricFock/Core.lean) · 10 public theorems · 5 definitions · 517 lines

Proves that finite linear combinations of exponential vectors (`SymmetricFock.expCombo`) form a core for $(N + 1)^{1/2}$ (and hence $N^{1/2}$), approximating any $\Psi \in \mathcal{D}(N^{1/2})$ simultaneously in $\mathcal{F}_s(H)$ norm and $N^{1/2}$ graph norm via discrete Fourier averaging with roots of unity.

**Main declarations**

- `SymmetricFock.mem_shiftSqrt_of_mem_sqrt`, `SymmetricFock.toShiftSqrtDomain`, `SymmetricFock.shiftSqrtMap`, `SymmetricFock.norm_sq_toShiftSqrtDomain`, `SymmetricFock.norm_le_norm_numberOpShiftSqrt`, `SymmetricFock.norm_numberOpSqrt_le_norm_numberOpShiftSqrt`
- `SymmetricFock.expCombo`, `SymmetricFock.expComboDom`, `SymmetricFock.expComboDom_eq_sum`, `SymmetricFock.sectorInclDom`, `SymmetricFock.exists_expCombo_approx_shiftSqrt`

**Literature-linked results**

- *theorem, close match* — Shifted square-root number-operator graph norm equivalence and core density of finite linear combinations of exponential vectors via root-of-unity Fourier averaging. (10 declarations; Hudson & Parthasarathy 1984; Cook 1953)

**Sources**: [Parthasarathy 1992](https://doi.org/10.1007/978-3-0348-0566-7), *An Introduction to Quantum Stochastic Calculus*; [Bratteli & Robinson 1997](https://doi.org/10.1007/978-3-662-03444-6), *Operator Algebras and Quantum Statistical Mechanics*; [Hudson & Parthasarathy 1984](https://doi.org/10.1007/bf01258530), *Quantum Ito's formula and stochastic evolutions*; [Cook 1953](https://doi.org/10.1090/s0002-9947-1953-0053784-4), *The mathematics of second quantization*


### Bosonic Creation, Annihilation, Field Operators, CCR, and Energy Bounds

`PaperLib.Analysis.SymmetricFock.CreationAnnihilation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SymmetricFock/CreationAnnihilation.lean) · 42 public theorems · 7 definitions · 1,028 lines

Unbounded Fock-space creation, annihilation, Segal field, and skew-Hermitian field operators on $\mathcal{D}(N^{1/2})$, canonical commutation relations on $\mathcal{D}(N)$ and on sectors with $\mathrm{d}\Gamma_n(A)$, higher-order $(N + 1)^{s/2}$ relative bounds, and energy-weighted $\mathrm{d}\Gamma(A)^{1/2}$ bounds.

**Main declarations**

- `SymmetricFock.annihilOp`, `SymmetricFock.norm_annihilOp_le`, `SymmetricFock.annihilOp_expVec`, `SymmetricFock.annihilOp_vacuum`, `SymmetricFock.numberOp_expVec_eq_createOp_expVec`
- `SymmetricFock.createOp`, `SymmetricFock.norm_sq_createOp`, `SymmetricFock.norm_createOp_le`, `SymmetricFock.inner_annihilOp_eq_inner_createOp`, `SymmetricFock.annihilOp_isFormalAdjoint_createOp`
- `SymmetricFock.annihilOp_createOp_sub_createOp_annihilOp`, `SymmetricFock.annihilOp_comm_on_numberOp_domain`, `SymmetricFock.createOp_comm_on_numberOp_domain`
- `SymmetricFock.fieldOp`, `SymmetricFock.fieldOp_isSymmetric`, `SymmetricFock.norm_fieldOp_le`, `SymmetricFock.antiFieldOp`, `SymmetricFock.inner_antiFieldOp_left`, `SymmetricFock.norm_antiFieldOp_le`, `SymmetricFock.fieldOp_antiFieldOp_sub_antiFieldOp_fieldOp`, `SymmetricFock.inner_numberOpSqrt_expVec`
- `SymmetricFock.norm_rpow_numberOp_addBounded_one_annihilOp_le`, `SymmetricFock.norm_rpow_numberOp_addBounded_one_createOp_le`
- `SymmetricFock.symMap_createSector`, `SymmetricFock.dGammaSectorOp_createSector_sub`, `SymmetricFock.norm_annihilOp_le_dGamma_rpow_half`, `SymmetricFock.norm_sq_createOp_le_dGamma_rpow_half`

**Literature-linked results**

- *theorem, close match* — Unbounded bosonic annihilation and creation operators on the square-root number domain, formal adjointness, coherent-vector actions, and canonical commutation relations. (26 declarations; Cook 1953; Araki & Woods 1963)
- *theorem, close match* — Symmetric Segal field and skew-Hermitian field operators, higher number-power relative bounds, and differential second-quantization energy form bounds. (16 declarations; Cook 1953; Bruneau & Dereziński 2007)

**Sources**: [Bratteli & Robinson 1997](https://doi.org/10.1007/978-3-662-03444-6), *Operator Algebras and Quantum Statistical Mechanics*; [Arai 2018](https://doi.org/10.1142/10367), *Analysis on Fock Spaces and Mathematical Theory of Quantum Fields*; [Cook 1953](https://doi.org/10.1090/s0002-9947-1953-0053784-4), *The mathematics of second quantization*; [Araki & Woods 1963](https://doi.org/10.1063/1.1704002), *Representations of the Canonical Commutation Relations Describing a Nonrelativistic Infinite Free Bose Gas*; [Bruneau & Dereziński 2007](https://doi.org/10.1063/1.2435597), *Bogoliubov Hamiltonians and one-parameter groups of Bogoliubov transformations*


### $\ell^2$ Direct Sums of Unbounded Self-Adjoint Operators and Spectral Shift Calculus

`PaperLib.Analysis.SymmetricFock.DirectSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SymmetricFock/DirectSum.lean) · 25 public theorems · 9 definitions · 827 lines

General Layer 3 infrastructure for $\ell^2$-direct sums `SymmetricFock.lpDirectSum` of partial linear operators on `lp E 2`, proving self-adjointness, nonnegativity, spectral PVM decomposition, unitary group decomposition, fractional power decomposition `SymmetricFock.rpow_lpDirectSum`, and spectral shift identities for $(T + 1)^{1/2}$ and scalar operators.

**Main declarations**

- `SymmetricFock.expISymbol`, `SymmetricFock.pvmUnitaryGroup`, `SymmetricFock.isUnitary_pvmUnitaryGroup`, `SymmetricFock.eq_spectralPVM_of_integral_resolvent`, `SymmetricFock.complexGenerator_pvmUnitaryGroup_spectralPVM`
- `SymmetricFock.addBounded_one_rpow_half_domain`, `SymmetricFock.norm_sq_addBounded_one_rpow_half`, `SymmetricFock.rpow_scalar_toPMap_top`
- `SymmetricFock.lp_norm_sq_eq_tsum`, `SymmetricFock.lpDirectSumDomain`, `SymmetricFock.lpDirectSum`, `SymmetricFock.isNonnegative_lpDirectSum`, `SymmetricFock.isSelfAdjoint_lpDirectSum`, `SymmetricFock.addBounded_one_lpDirectSum`, `SymmetricFock.rpow_lpDirectSum`, `SymmetricFock.pvmUnitaryGroup_lpDirectSum_apply`

**Literature-linked results**

- *theorem, close match* — Unbounded l2-direct sums of partial linear operators, self-adjointness, nonnegativity, Stone unitary groups, projection-valued measure decomposition, and fractional spectral powers. (25 declarations; Cook 1953; Bruneau & Dereziński 2007)

**Sources**: [Hall 2013](https://doi.org/10.1007/978-1-4614-7116-5), *Quantum Theory for Mathematicians*; [Arai 2018](https://doi.org/10.1142/10367), *Analysis on Fock Spaces and Mathematical Theory of Quantum Fields*; [Cook 1953](https://doi.org/10.1090/s0002-9947-1953-0053784-4), *The mathematics of second quantization*; [Bruneau & Dereziński 2007](https://doi.org/10.1063/1.2435597), *Bogoliubov Hamiltonians and one-parameter groups of Bogoliubov transformations*


### Finite-Mode Bosonic Occupation Basis, Mode Hopping, and $\mathrm{d}\Gamma$ Lie Algebra

`PaperLib.Analysis.SymmetricFock.FiniteModeBasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SymmetricFock/FiniteModeBasis.lean) · 31 public theorems · 13 definitions · 788 lines

Develops the Lie algebra homomorphism property of sector-wise differential second quantization `SymmetricFock.dGammaSector` on an arbitrary complex inner product space, together with the finite-mode occupation-number basis `SymmetricFock.fockOrthonormalBasis` of `SymmetricFock.SymSector` associated to an orthonormal basis `b : OrthonormalBasis ι ℂ H`, mode-hopping and mode-number operators `SymmetricFock.modeHop` and `SymmetricFock.modeNumber`, the second-quantized matrix expansion of `dGammaSector`, and diagonal unitary action on occupation states.

**Main declarations**

- `SymmetricFock.TensorPow.derivPow_lie`, `SymmetricFock.dGammaSector_lie`
- `SymmetricFock.OccupationConfig`, `SymmetricFock.OccupationConfig.zero`, `SymmetricFock.OccupationConfig.inc`, `SymmetricFock.OccupationConfig.dec`
- `SymmetricFock.fockBasisVec`, `SymmetricFock.createSector_fockBasisVec`, `SymmetricFock.annihilSector_fockBasisVec_of_eq_zero`, `SymmetricFock.annihilSector_fockBasisVec_of_pos`, `SymmetricFock.orthonormal_fockBasisVec`, `SymmetricFock.span_range_fockBasisVec`, `SymmetricFock.fockOrthonormalBasis`, `SymmetricFock.finiteDimensional_symSector_of_basis`, `SymmetricFock.finiteDimensional_symSector`, `SymmetricFock.finrank_symSector_eq_card`
- `SymmetricFock.modeHop`, `SymmetricFock.modeNumber`, `SymmetricFock.modeNumber_fockBasisVec`, `SymmetricFock.modeHop_fockBasisVec_of_eq_zero`, `SymmetricFock.modeHop_fockBasisVec_of_pos`, `SymmetricFock.modeHop_adjoint`, `SymmetricFock.isSelfAdjoint_modeNumber`, `SymmetricFock.modeHop_commutator`, `SymmetricFock.dGammaSector_eq_sum_modeHop`, `SymmetricFock.symEquiv_fockBasisVec_of_diag`

**Literature-linked results**

- *theorem, close match* — Lie-algebra commutator homomorphism for sector differential second quantization and matrix-element expansion in mode-hopping operators. (4 declarations; Cook 1953)
- *theorem, close match* — Finite-mode bosonic occupation configurations, orthonormal Fock number bases of symmetric sectors, sector dimension formula, and mode-hopping and mode-number operator algebra. (28 declarations; Cook 1953; Bargmann 1961)

**Sources**: [Bratteli & Robinson 1997](https://doi.org/10.1007/978-3-662-03444-6), *Operator Algebras and Quantum Statistical Mechanics*; [Dereziński & Gérard 2013](https://doi.org/10.1017/cbo9780511894541), *Mathematics of Quantization and Quantum Fields*; [Cook 1953](https://doi.org/10.1090/s0002-9947-1953-0053784-4), *The mathematics of second quantization*; [Bargmann 1961](https://doi.org/10.1002/cpa.3160140303), *On a Hilbert space of analytic functions and an associated integral transform. Part I*


### Generalized Bosonic Field Operators, Higher Number Domains, and Vacuum Wick's Theorem

`PaperLib.Analysis.SymmetricFock.GeneralizedField` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SymmetricFock/GeneralizedField.lean) · 76 public theorems · 15 definitions · 1,206 lines

Doubled-space formalism for generalized bosonic field operators $A_J^\star(F), A_J(F)$ on `SymmetricFock.SymFock H` over a complex inner product space `H` with antiunitary `J : H ≃ₗᵢ⋆[ℂ] H`: doubled-space maps (`qMap`, `swapConj`, `symplecticSign`), higher number domains `numberOpPowDomain k` ($\mathcal{D}(\mathcal{N}^{k/2})$), generalized CCR, exact Weyl shifts, iterated products `genAnnihilProd`, pairings `Pairings`, and Vacuum Wick's theorem.

**Main declarations**

- `SymmetricFock.qMap`, `SymmetricFock.swapConj`, `SymmetricFock.symplecticSign`, `SymmetricFock.numberOpPowDomain`, `SymmetricFock.annihilOp_mem_numberOpPowDomain`, `SymmetricFock.createOp_mem_numberOpPowDomain`, `SymmetricFock.dGammaBounded_mem_numberOpPowDomain`
- `SymmetricFock.genCreateOp`, `SymmetricFock.genAnnihilOp`, `SymmetricFock.genAnnihilOp_genCreateOp_sub`, `SymmetricFock.genAnnihilOp_comm_sub`, `SymmetricFock.weylShift`, `SymmetricFock.weylOp_symm_numberOp_weylOp`, `SymmetricFock.weylOp_mem_numberOpPowDomain`, `SymmetricFock.weylShift_genAnnihilOp_weylShift_symm`, `SymmetricFock.weylShift_genCreateOp_weylShift_symm`
- `SymmetricFock.genAnnihilProd`, `SymmetricFock.vacuumPair`, `SymmetricFock.Pairings`, `SymmetricFock.inner_vacuum_genAnnihilProd_odd`, `SymmetricFock.inner_vacuum_genAnnihilProd_even`

**Literature-linked results**

- *theorem, close match* — Doubled Hilbert-space embeddings, higher number-operator power domains, generalized bosonic creation and annihilation operators, canonical commutation relations, and Weyl-shift conjugation. (67 declarations; Araki & Woods 1963; Ruijsenaars 1978)
- *theorem, close match* — Iterated generalized field products, pair-partition matchings, and odd- and even-order vacuum Wick expectation theorems. (9 declarations; Araki & Woods 1963; Cahill & Glauber 1969)

**Sources**: [Dereziński & Gérard 2013](https://doi.org/10.1017/cbo9780511894541), *Mathematics of Quantization and Quantum Fields*; [Bratteli & Robinson 1997](https://doi.org/10.1007/978-3-662-03444-6), *Operator Algebras and Quantum Statistical Mechanics*; [Araki & Woods 1963](https://doi.org/10.1063/1.1704002), *Representations of the Canonical Commutation Relations Describing a Nonrelativistic Infinite Free Bose Gas*; [Ruijsenaars 1978](https://doi.org/10.1016/0003-4916(78)90006-4), *On Bogoliubov transformations. II. The general case*; [Cahill & Glauber 1969](https://doi.org/10.1103/physrev.177.1857), *Ordered Expansions in Boson Amplitude Operators*


### Generalized Second Quantization on Bosonic Symmetric Fock Space

`PaperLib.Analysis.SymmetricFock.GeneralizedSecondQuant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SymmetricFock/GeneralizedSecondQuant.lean) · 15 public theorems · 2 definitions · 816 lines

Basis-independent generalized second quantization $\mathrm{d}\Gamma_J[T, y]$ on `SymmetricFock.SymFock H` over a complex Hilbert space `H` with antiunitary `J : H ≃ₗᵢ⋆[ℂ] H`:

1. **Definition and domain properties (`dGammaGen`, `dGammaGenLinear`)**: operator on $\mathcal{D}(\mathcal{N})$, linearity in $(T, y)$, higher domain stability $\mathcal{D}(\mathcal{N}^{(k+2)/2}) \to \mathcal{D}(\mathcal{N}^{k/2})$, formal adjointness, and coherent-vector matrix elements (`inner_expVec_dGammaGen_expVec`).
2. **Identifications**: equality with `dGammaBounded` on upper-left blocks (`dGammaGen_block11_zero`), rank-one products $A_J^\star(F) A_J(G)$ (`dGammaGen_rankOne_zero_pair`, `dGammaGen_rankOne_zero`), and squared field operators $\Phi_S(g)^2$ (`dGammaGen_rankOne_qMap_zero`).

**Main declarations**

- `SymmetricFock.dGammaGenLinear`, `SymmetricFock.dGammaGen`, `SymmetricFock.dGammaGen_domain`, `SymmetricFock.dGammaGen_apply`, `SymmetricFock.dGammaGen_apply_of_isConjugation`
- `SymmetricFock.dGammaGen_zero`, `SymmetricFock.dGammaGen_add`, `SymmetricFock.dGammaGen_smul_zero`, `SymmetricFock.dGammaGen_mem_numberOpPowDomain`, `SymmetricFock.inner_dGammaGen_eq_inner_dGammaGen_adjoint`, `SymmetricFock.dGammaGen_isFormalAdjoint`, `SymmetricFock.inner_expVec_dGammaGen_expVec`, `SymmetricFock.inner_expVec_dGammaGen_expVec_of_isConjugation`
- `SymmetricFock.dGammaGen_block11_zero`, `SymmetricFock.dGammaGen_rankOne_zero_pair`, `SymmetricFock.dGammaGen_rankOne_zero`, `SymmetricFock.dGammaGen_rankOne_qMap_zero`

**Literature-linked results**

- *theorem, close match* — Basis-independent generalized second quantization on the number domain, higher number-domain stability, formal adjointness, coherent-vector matrix elements, and rank-one identifications. (15 declarations; Bruneau & Dereziński 2007; Ruijsenaars 1977)

**Sources**: [Dereziński & Gérard 2013](https://doi.org/10.1017/cbo9780511894541), *Mathematics of Quantization and Quantum Fields*; [Arai 2018](https://doi.org/10.1142/10367), *Analysis on Fock Spaces and Mathematical Theory of Quantum Fields*; [Bruneau & Dereziński 2007](https://doi.org/10.1063/1.2435597), *Bogoliubov Hamiltonians and one-parameter groups of Bogoliubov transformations*; [Ruijsenaars 1977](https://doi.org/10.1063/1.523295), *On Bogoliubov transformations for systems of relativistic charged particles*


### Multi-Mode Orthogonal Bosonic Squeezing Unitaries and Uniform Moment Bounds

`PaperLib.Analysis.SymmetricFock.ModeSqueezer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SymmetricFock/ModeSqueezer.lean) · 41 public theorems · 19 definitions · 1,446 lines

Mode-by-mode and finite-subset diagonal bosonic squeezing unitaries on `SymmetricFock.SymFock H` over a Hilbert basis `b : HilbertBasis ι ℂ H`:

1. **Single-mode squeezer (`modeSqueezer`)**: conjugation of `directSumOneModeSqueezer r` along the orthogonal decomposition $H \simeq \mathbb{C} b_i \oplus_2 (\mathrm{span}\{b_i\})^\perp$, commutativity on distinct modes (`modeSqueezer_comm`), higher number-domain invariance, exact Bogoliubov conjugation on $\mathcal{D}(\mathcal{N}^{1/2})$, and orthogonal coherent overlap.
2. **Finite-subset diagonal squeezer (`diagSqueezerFinset`)**: commuting finite products of single-mode squeezers over $S \in \mathrm{Finset}(\iota)$, exact Bogoliubov intertwining with `coshFinsetOp` and `sinhFinsetOp` (including antiunitary conjugation `J` intertwining).
3. **Uniform-in-$S$ moment bounds, overlap, and witness**: quantitative polynomial moment bounds $\sum_n (n+1)^k \|(U_S \Psi)_n\|^2 \le 2^{k^2+2k}(1+M)^k \sum_n (n+1)^k \|\Psi_n\|^2$ depending only on $M \ge \sum_{i \in S} s_i^2$, coherent overlaps, $L^2$ distance bounds, and a concrete two-mode witness on `EuclideanSpace ℂ (Fin 2)`.

**Public declarations** (extracted from source; the module docstring lists none)

`modeSqueezer`, `modeSqueezer_def`, `modeSqueezer_zero`, `modeSqueezer_symm`, `modeSqueezer_mem_numberOpPowDomain`, `modeSqueezer_mem_numberOpSqrt_domain`, `modeSqueezer_symm_mem_numberOpSqrt_domain`, `modeSqueezer_comm`, `modeSqueezer_annihilOp_basis_self`, `modeSqueezer_createOp_basis_self`, `modeSqueezer_annihilOp_of_orth`, `modeSqueezer_createOp_of_orth`, `modeSqueezer_annihilOp_basis_of_ne`, `modeSqueezer_createOp_basis_of_ne`, `inner_expVec_modeSqueezer_expVec_of_orth`, `diagSqueezerFinset`, `diagSqueezerFinset_empty`, `diagSqueezerFinset_insert`, `diagSqueezerFinset_symm`, `diagSqueezerFinset_union`, `diagSqueezerFinset_mem_numberOpPowDomain`, `diagSqueezerFinset_mem_numberOpSqrt_domain`, `diagSqueezerFinset_symm_mem_numberOpSqrt_domain`, `diagSqueezerFinset_annihilOp_of_orth`, `diagSqueezerFinset_createOp_of_orth`, `diagSqueezerFinset_annihilOp_of_notMem`, `diagSqueezerFinset_createOp_of_notMem`, `diagSqueezerFinset_annihilOp_of_mem`, `diagSqueezerFinset_createOp_of_mem`, `coshFinsetOp`, `coshFinsetOp_def`, `coshFinsetOp_basis`, `coshFinsetOp_adjoint`, `sinhFinsetOp`, `sinhFinsetOp_def`, `sinhFinsetOp_basis`, `sinhFinsetOp_adjoint`, `diagSqueezerFinset_annihilOp_eq`, `diagSqueezerFinset_createOp_eq`, `diagSqueezerFinset_annihilOp_of_isConjugation` …

**Literature-linked results**

- *theorem, close match* — Single-mode and commuting finite-subset diagonal bosonic squeezing unitaries over Hilbert bases and exact Bogoliubov field intertwining. (21 declarations; Shale 1962; Stoler 1970)
- *theorem, close match* — Uniform polynomial particle-number moment bounds, coherent overlaps, and L2 convergence estimates for finite-mode diagonal squeezers. (20 declarations; Shale 1962; Bruneau & Dereziński 2007)

**Sources**: [Perelomov 1986](https://doi.org/10.1007/978-3-642-61629-7), *Generalized Coherent States and Their Applications*; [Dereziński & Gérard 2013](https://doi.org/10.1017/cbo9780511894541), *Mathematics of Quantization and Quantum Fields*; [Shale 1962](https://doi.org/10.1090/s0002-9947-1962-0137504-6), *Linear Symmetries of Free Boson Fields*; [Stoler 1970](https://doi.org/10.1103/physrevd.1.3217), *Equivalence Classes of Minimum Uncertainty Packets*; [Bruneau & Dereziński 2007](https://doi.org/10.1063/1.2435597), *Bogoliubov Hamiltonians and one-parameter groups of Bogoliubov transformations*


### Single-Mode Fock Number Basis, Finite-Particle Endomorphisms, Shifts, and Newton Normal Ordering

`PaperLib.Analysis.SymmetricFock.NumberBasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SymmetricFock/NumberBasis.lean) · 99 public theorems · 15 definitions · 1,092 lines

Flags: 1 formalization caveat

Develops the single-mode bosonic number basis `SymmetricFock.fockKet` on `SymFock ℂ`, total ladder/number/weight endomorphisms on `FiniteParticleSubmodule H`, finite-dimensional physical cutoff blocks `SymmetricFock.physicalSubmodule`, discrete shift identities on finite-particle and unbounded domains, and falling-factorial normal ordering via Newton forward-difference series.

**Main declarations**

- `SymmetricFock.fockKet`, `SymmetricFock.orthonormal_fockKet`, `SymmetricFock.orthogonal_span_fockKet_eq_bot`, `SymmetricFock.fockHilbertBasis`, `SymmetricFock.numberOp_fockKet`, `SymmetricFock.annihilOp_fockKet`, `SymmetricFock.createOp_fockKet`, `SymmetricFock.fockWeightOp_fockKet`
- `SymmetricFock.finiteParticleSubmodule_le_fockWeightDomain`, `SymmetricFock.finiteParticleSubmodule_le_numberOp_domain`, `SymmetricFock.annihilFin`, `SymmetricFock.createFin`, `SymmetricFock.numberFin`, `SymmetricFock.weightFin`, `SymmetricFock.weightFinZ`, `SymmetricFock.numberFin_eq_createFin_comp_annihilFin`, `SymmetricFock.annihilFin_one_comp_createFin_one_sub`
- `SymmetricFock.physicalSubmodule`, `SymmetricFock.physicalBasis`, `SymmetricFock.finrank_physicalSubmodule`, `SymmetricFock.physicalProj`, `SymmetricFock.blockCompress`, `SymmetricFock.blockMatrix`, `SymmetricFock.blockMatrix_apply`
- `SymmetricFock.shiftDown`, `SymmetricFock.annihilFin_one_comp_weightFin`, `SymmetricFock.weightFin_comp_createFin_one`, `SymmetricFock.weightFin_comp_annihilFin_one`, `SymmetricFock.createFin_one_comp_weightFin`, `SymmetricFock.annihilFin_one_comp_weightFinZ`, `SymmetricFock.weightFinZ_comp_createFin_one`, `SymmetricFock.weightFinZ_comp_annihilFin_one`, `SymmetricFock.createFin_one_comp_weightFinZ`, `SymmetricFock.annihilOp_one_fockWeightOp`, `SymmetricFock.fockWeightOp_createOp_one`
- `SymmetricFock.fwdDiff`, `SymmetricFock.fwdDiff_iter_eq_binomial_sum`, `SymmetricFock.newtonInterp`, `SymmetricFock.newtonInterp_eq_of_le`, `SymmetricFock.createFin_pow_mul_annihilFin_pow`, `SymmetricFock.newton_normal_order_eq`, `SymmetricFock.newton_normal_order_physicalSubmodule`

**Literature-linked results**

- *theorem, close match* — Single-mode orthonormal Fock number basis, ladder actions, and finite-dimensional photon-cutoff subspace projections and matrix compressions. (47 declarations; Bargmann 1961; Cahill & Glauber 1969)
- *theorem, close match* — Finite-particle ladder and weight endomorphisms, discrete number-shift commutation identities, forward differences, and Newton falling-factorial normal ordering. (53 declarations; Cahill & Glauber 1969; Cook 1953)

**Sources**: [Perelomov 1986](https://doi.org/10.1007/978-3-642-61629-7), *Generalized Coherent States and Their Applications*; [Hall 2013](https://doi.org/10.1007/978-1-4614-7116-5), *Quantum Theory for Mathematicians*; [Bargmann 1961](https://doi.org/10.1002/cpa.3160140303), *On a Hilbert space of analytic functions and an associated integral transform. Part I*; [Cahill & Glauber 1969](https://doi.org/10.1103/physrev.177.1857), *Ordered Expansions in Boson Amplitude Operators*; [Cook 1953](https://doi.org/10.1090/s0002-9947-1953-0053784-4), *The mathematics of second quantization*


### Functorial Second Quantization, Number Operator, and Bounded $\mathrm{d}\Gamma$

`PaperLib.Analysis.SymmetricFock.NumberOperator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SymmetricFock/NumberOperator.lean) · 89 public theorems · 18 definitions · 994 lines

Functorial contraction and unitary second quantization `SymmetricFock.secondQuantContraction` and `SymmetricFock.secondQuantUnitary`, sector-diagonal weight operators `SymmetricFock.fockWeightOp`, the bosonic number operator `SymmetricFock.numberOp` with `SymmetricFock.numberOpSqrt` and `SymmetricFock.numberOpShiftSqrt` (and their identification with spectral fractional powers), bounded differential second quantization `SymmetricFock.dGammaBounded`, and the first-factor tensor contraction identity for sector energy bounds.

**Main declarations**

- `SymmetricFock.TensorPow.mapPow`, `SymmetricFock.TensorPow.derivPow`, `SymmetricFock.symMap`, `SymmetricFock.symEquiv`, `SymmetricFock.dGammaSector`
- `SymmetricFock.secondQuantContraction`, `SymmetricFock.secondQuantUnitary`
- `SymmetricFock.fockSectorDomain`, `SymmetricFock.fockSectorOp`, `SymmetricFock.fockWeightDomain`, `SymmetricFock.fockWeightOp`
- `SymmetricFock.numberOp`, `SymmetricFock.numberOpSqrt`, `SymmetricFock.numberOpShiftSqrt`, `SymmetricFock.rpow_numberOp_eq`, `SymmetricFock.numberOp_rpow_half_eq_numberOpSqrt`, `SymmetricFock.rpow_numberOp_addBounded_one_eq`, `SymmetricFock.numberOp_addBounded_one_rpow_half_eq_numberOpShiftSqrt`, `SymmetricFock.expVec_mem_numberOp_addBounded_one_rpow_domain`
- `SymmetricFock.dGammaBoundedDomain`, `SymmetricFock.dGammaBounded`
- `SymmetricFock.firstMap`, `SymmetricFock.idTensorMap`, `SymmetricFock.inner_dGammaSector_comp_adjoint_self`, `SymmetricFock.re_inner_dGammaSector_comp_adjoint_self`, `SymmetricFock.norm_sq_annihilSector_adjoint_le`

**Literature-linked results**

- *theorem, close match* — Functorial symmetric tensor powers, contraction and unitary second quantization on bosonic Fock space, and sector differential second quantization. (35 declarations; Cook 1953; Hudson & Parthasarathy 1984)
- *theorem, close match* — Sector-diagonal weight operators, self-adjoint bosonic number operator and spectral square roots, bounded differential second quantization, and sector contraction energy identities. (54 declarations; Cook 1953; Bruneau & Dereziński 2007)

**Sources**: [Bratteli & Robinson 1997](https://doi.org/10.1007/978-3-662-03444-6), *Operator Algebras and Quantum Statistical Mechanics*; [Parthasarathy 1992](https://doi.org/10.1007/978-3-0348-0566-7), *An Introduction to Quantum Stochastic Calculus*; [Cook 1953](https://doi.org/10.1090/s0002-9947-1953-0053784-4), *The mathematics of second quantization*; [Hudson & Parthasarathy 1984](https://doi.org/10.1007/bf01258530), *Quantum Ito's formula and stochastic evolutions*; [Bruneau & Dereziński 2007](https://doi.org/10.1063/1.2435597), *Bogoliubov Hamiltonians and one-parameter groups of Bogoliubov transformations*


### Multi-Mode Fock Occupation Bases, Displaced Thermal States, and Coherent Overlaps

`PaperLib.Analysis.SymmetricFock.OccupationBasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SymmetricFock/OccupationBasis.lean) · 48 public theorems · 14 definitions · 1,202 lines

Flags: 1 formalization caveat

Multi-mode bosonic Fock occupation bases, geometric thermal states, displaced thermal states, and coherent-state overlap formulas on $\Gamma_{\mathrm{sym}}(\mathbb{C}^k)$:

1. **Bargmann occupation isometry and Fock occupation basis**: canonical linear isometric equivalence `SymmetricFock.bargmannIsometry` $\Phi_k : \Gamma_{\mathrm{sym}}(\mathbb{C}^k) \simeq_{\ell i} \ell^2(\mathbb{N}^k, \mathbb{C})$ and orthonormal Hilbert basis `SymmetricFock.fockOccupationBasis` $(|n\rangle)_{n \in \mathbb{N}^k}$ with $|0\rangle = \Omega$.
2. **Diagonal occupation operators and displaced thermal states**: bounded diagonal operators `SymmetricFock.fockDiagOp` in the Fock occupation basis, single-mode geometric thermal weights `SymmetricFock.thermalWeight` $w_N(n)$ ($N \ge 0$), multi-mode thermal state `SymmetricFock.thermalState` $S_N^k(0)$, and displaced thermal state `SymmetricFock.displacedThermalState` $S_N^k(\alpha) = W(\alpha) S_N^k(0) W(\alpha)^*$, together with density-operator membership and the noiseless limit $S_0^k(\alpha) = |C(\alpha)\rangle\langle C(\alpha)|$.
3. **Coherent-state overlap identity**: $\mathrm{tr}(S_N^k(\alpha) |C(\beta)\rangle\langle C(\beta)|) = (N + 1)^{-k} \exp(-\|\alpha - \beta\|^2 / (N + 1)) \le \exp(-\|\alpha - \beta\|^2 / (N + 1))$.

**Main declarations**

- `SymmetricFock.bargmannIsometry`, `SymmetricFock.fockOccupationBasis`, `SymmetricFock.fockOccupationBasis_zero`: Bargmann occupation isomorphism and Fock basis.
- `SymmetricFock.fockDiagOp`, `SymmetricFock.fockDiagOp_apply_basis`, `SymmetricFock.fockDiagOp_nonneg_of_real`, `SymmetricFock.fockDiagOp_le_one_of_real`, `SymmetricFock.fockDiagOp_mem_traceClass_of_real`, `SymmetricFock.fockDiagOp_posSqrt_of_real`: diagonal occupation operators, Loewner order, trace-class membership, and square roots.
- `SymmetricFock.thermalWeight`, `SymmetricFock.multiThermalWeight`, `SymmetricFock.thermalState`, `SymmetricFock.displacedThermalState`, `SymmetricFock.isDensityOperator_displacedThermalState`, `SymmetricFock.displacedThermalState_zero_eq_rankOne_coherentState`: thermal and displaced thermal states and noiseless limit.
- `SymmetricFock.operatorTrace_displacedThermalState_comp_rankOne_coherentState`, `SymmetricFock.re_operatorTrace_displacedThermalState_comp_rankOne_coherentState_le_exp`: exact coherent-state overlap and exponential upper bound.

**Literature-linked results**

- *theorem, close match* — Multi-mode Bargmann occupation isomorphism, orthonormal Fock occupation basis, and trace-class and Loewner-order calculus for diagonal occupation operators. (25 declarations; Bargmann 1961; Cahill & Glauber 1969)
- *theorem, close match* — Geometric bosonic thermal weights, multi-mode thermal and Weyl-displaced thermal density operators, vacuum noiseless limit, and exact Gaussian coherent-state overlap. (23 declarations; Cahill & Glauber 1969; Araki & Woods 1963)

**Sources**: [Holevo 2011](https://doi.org/10.1007/978-88-7642-378-9), *Probabilistic and Statistical Aspects of Quantum Theory*; [Parthasarathy 1992](https://doi.org/10.1007/978-3-0348-0566-7), *An Introduction to Quantum Stochastic Calculus*; [Bargmann 1961](https://doi.org/10.1002/cpa.3160140303), *On a Hilbert space of analytic functions and an associated integral transform. Part I*; [Cahill & Glauber 1969](https://doi.org/10.1103/physrev.177.1857), *Ordered Expansions in Boson Amplitude Operators*; [Araki & Woods 1963](https://doi.org/10.1063/1.1704002), *Representations of the Canonical Commutation Relations Describing a Nonrelativistic Infinite Free Bose Gas*


### Single-Mode Bosonic Squeezing Unitary and Bogoliubov Conjugation

`PaperLib.Analysis.SymmetricFock.OneModeSqueezer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SymmetricFock/OneModeSqueezer.lean) · 35 public theorems · 7 definitions · 1,033 lines

Constructive realization of the single-mode bosonic squeezing unitary $U_s$ on the symmetric Fock space `SymmetricFock.SymFock ℂ` via the Schrödinger–Hermite identification with $L^2(\mathbb{R})$ and real-line dilations, together with exact Bogoliubov conjugation of creation and annihilation operators and invariance of higher number-operator domains $\mathcal{D}(\mathcal{N}^{k/2})$:

1. **Occupation basis (`SymmetricFock.oneModeBasis`)**: orthonormal Hilbert basis $e_n = \iota_n(1^{\otimes n})$ of `SymFock ℂ`, coordinate expansion, and exact ladder actions of $a(1)$ and $a^*(1)$.
2. **Hermite unitary equivalence (`SymmetricFock.oneModeHermiteEquiv`)**: unitary isomorphism $\Phi : \mathcal{F}_s(\mathbb{C}) \xrightarrow{\sim} L^2(\mathbb{R}, \mathbb{C})$ sending $e_n \mapsto \psi_n$.
3. **Dilation unitary (`SymmetricFock.dilationUnitary`)**: unitary group $(D_r f)(x) = \sqrt{r}\, f(r x)$ on $L^2(\mathbb{R}, \mathbb{C})$ for $r > 0$.
4. **Single-mode squeezer (`SymmetricFock.oneModeSqueezer`)**: $U_s = \Phi^{-1} D_{\lambda(s)} \Phi$ with $\lambda(s) = \sqrt{1 + s^2} + s$, satisfying $U_0 = I$ and $U_s^{-1} = U_{-s}$.
5. **Exact Bogoliubov conjugation and domain invariance**: integration by parts on Hermite functions and formal adjointness yield $U_s a(1) U_s^{-1} = \sqrt{1 + s^2}\, a(1) + s\, a^*(1)$ and $U_s a^*(1) U_s^{-1} = \sqrt{1 + s^2}\, a^*(1) + s\, a(1)$ on $\mathcal{D}(\mathcal{N}^{1/2})$, and $U_s(\mathcal{D}(\mathcal{N}^{k/2})) \subseteq \mathcal{D}(\mathcal{N}^{k/2})$ for all $k \in \mathbb{N}$.

**Public declarations** (extracted from source; the module docstring lists none)

`oneModeBasis`, `oneModeBasis_apply`, `oneModeBasis_zero`, `oneModeBasis_mem_finiteParticleSubmodule`, `oneModeBasis_mem_numberOpPowDomain`, `oneModeBasis_mem_numberOpSqrt_domain`, `apply_eq_inner_oneModeBasis_smul`, `norm_apply_eq_norm_inner_oneModeBasis`, `annihilOp_one_oneModeBasis_zero`, `annihilOp_one_oneModeBasis_succ`, `annihilOp_one_oneModeBasis`, `createOp_one_oneModeBasis`, `oneModeHermiteEquiv`, `oneModeHermiteEquiv_def`, `oneModeHermiteEquiv_oneModeBasis`, `oneModeHermiteEquiv_symm_hermiteHilbertBasis`, `oneModeHermiteEquiv_vacuum`, `dilationUnitary`, `dilationUnitary_ae_apply`, `dilationUnitary_one`, `dilationUnitary_trans`, `dilationUnitary_symm`, `squeezeScale`, `squeezeScale_def`, `squeezeScale_pos`, `squeezeScale_zero`, `squeezeScale_mul_neg`, `squeezeScale_inv`, `oneModeSqueezer`, `oneModeSqueezer_def`, `oneModeSqueezer_zero`, `oneModeSqueezer_symm`, `inner_oneModeBasis_oneModeSqueezer`, `oneModeSqueezer_mem_numberOpSqrt_domain`, `oneModeSqueezer_symm_mem_numberOpSqrt_domain`, `annihilOp_one_oneModeSqueezer`, `createOp_one_oneModeSqueezer`, `oneModeSqueezer_annihilOp_one`, `oneModeSqueezer_createOp_one`, `oneModeSqueezer_mem_numberOpPowDomain` …

**Literature-linked results**

- *theorem, close match* — Single-mode occupation basis, unitary Schrödinger-Hermite isomorphism with L2(ℝ), scale dilation group, and constructive single-mode squeezing unitary. (25 declarations; Bargmann 1961; Stoler 1970)
- *theorem, close match* — Exact Bogoliubov conjugation of creation and annihilation operators under single-mode squeezing and invariance of higher number-operator domains. (10 declarations; Stoler 1970; Shale 1962)

**Sources**: [Perelomov 1986](https://doi.org/10.1007/978-3-642-61629-7), *Generalized Coherent States and Their Applications*; [Folland 1989](https://doi.org/10.1515/9781400882427), *Harmonic Analysis in Phase Space*; [Bargmann 1961](https://doi.org/10.1002/cpa.3160140303), *On a Hilbert space of analytic functions and an associated integral transform. Part I*; [Stoler 1970](https://doi.org/10.1103/physrevd.1.3217), *Equivalence Classes of Minimum Uncertainty Packets*; [Shale 1962](https://doi.org/10.1090/s0002-9947-1962-0137504-6), *Linear Symmetries of Free Boson Fields*


### Admissible Doubled-Space Operators and Bosonic Pair Creation/Annihilation

`PaperLib.Analysis.SymmetricFock.PairOperators` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SymmetricFock/PairOperators.lean) · 68 public theorems · 12 definitions · 1,079 lines

Foundations for quadratic bosonic operators on `SymmetricFock.SymFock H` over a complex Hilbert space `H` equipped with an antiunitary operator `J : H ≃ₗᵢ⋆[ℂ] H`:

1. **Antiunitary conjugation, `qMapAdjoint`, and admissible block operators (`IsGenSecondQuantAdmissible`)**: operators $T = \begin{pmatrix} T_{11} & T_{12} \\ T_{21} & T_{22} \end{pmatrix}$ on $H \oplus_2 H$ with $T_{12}, T_{21}$ Hilbert–Schmidt and $T_{22}$ trace class, closed under linear combinations, adjoints, rank-one operators, trace-class operators, and Bogoliubov conjugation.
2. **Pair creation and annihilation (`pairCreateOp`, `pairAnnihilOp`)**: basis-independent sector and Fock-space operators for Hilbert–Schmidt kernels $K$, sharp $\sqrt{(n+1)(n+2)}\|K\|_{\mathrm{HS}}$ sector bounds and number-operator relative bounds, stability of higher number domains $\mathcal{D}(\mathcal{N}^{k/2})$, coherent-vector matrix elements, formal adjointness, linearity, rank-one reduction, and concrete witnesses on `ℂ`.

**Main declarations**

- `SymmetricFock.antiConjOp`, `SymmetricFock.qMapAdjoint`, `SymmetricFock.re_inner_qMap_eq`, `SymmetricFock.swapConj_toBlockOp`, `SymmetricFock.isHilbertSchmidt_rankOne`
- `SymmetricFock.IsGenSecondQuantAdmissible`, `SymmetricFock.isGenSecondQuantAdmissible_blockOp_iff`, `SymmetricFock.isGenSecondQuantAdmissible_block11`, `SymmetricFock.isGenSecondQuantAdmissible_rankOne`, `SymmetricFock.isGenSecondQuantAdmissible_of_mem_traceClass`, `SymmetricFock.isGenSecondQuantAdmissible_bogoliubovConj`
- `SymmetricFock.pairAnnihilSector`, `SymmetricFock.pairCreateSector`, `SymmetricFock.norm_pairAnnihilSector_le`, `SymmetricFock.norm_pairCreateSector_le`, `SymmetricFock.pairAnnihilSector_rankOne`, `SymmetricFock.pairCreateSector_rankOne`
- `SymmetricFock.pairAnnihilOpLinear`, `SymmetricFock.pairAnnihilOp`, `SymmetricFock.pairCreateOpLinear`, `SymmetricFock.pairCreateOp`, `SymmetricFock.norm_pairAnnihilOp_le`, `SymmetricFock.norm_pairCreateOp_le`, `SymmetricFock.pairAnnihilOp_mem_numberOpPowDomain`, `SymmetricFock.pairCreateOp_mem_numberOpPowDomain`, `SymmetricFock.inner_pairCreateOp_eq_inner_pairAnnihilOp`, `SymmetricFock.inner_pairAnnihilOp_eq_inner_pairCreateOp`, `SymmetricFock.pairAnnihilOp_expVec`, `SymmetricFock.inner_expVec_pairAnnihilOp_expVec`, `SymmetricFock.inner_expVec_pairCreateOp_expVec`, `SymmetricFock.pairAnnihilOp_rankOne`, `SymmetricFock.pairCreateOp_rankOne`, `SymmetricFock.pairOp_complex_witness`

**Literature-linked results**

- *theorem, close match* — Antiunitary operator conjugation, doubled-space adjoint projections, and closure of Shale-Stinespring admissible block operators under adjoints, trace class, and Bogoliubov conjugation. (28 declarations; Ruijsenaars 1977; Bruneau & Dereziński 2007)
- *theorem, close match* — Basis-independent bosonic pair creation and annihilation operators for Hilbert-Schmidt kernels, sharp number-operator relative bounds, formal adjointness, and coherent matrix elements. (40 declarations; Shale 1962; Bruneau & Dereziński 2007)

**Sources**: [Dereziński & Gérard 2013](https://doi.org/10.1017/cbo9780511894541), *Mathematics of Quantization and Quantum Fields*; [Arai 2018](https://doi.org/10.1142/10367), *Analysis on Fock Spaces and Mathematical Theory of Quantum Fields*; [Ruijsenaars 1977](https://doi.org/10.1063/1.523295), *On Bogoliubov transformations for systems of relativistic charged particles*; [Bruneau & Dereziński 2007](https://doi.org/10.1063/1.2435597), *Bogoliubov Hamiltonians and one-parameter groups of Bogoliubov transformations*; [Shale 1962](https://doi.org/10.1090/s0002-9947-1962-0137504-6), *Linear Symmetries of Free Boson Fields*


### Photon-Number Distributions, Laguerre Formulas, and Moment Generating Functions

`PaperLib.Analysis.SymmetricFock.PhotonStatistics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SymmetricFock/PhotonStatistics.lean) · 10 public theorems · 3 definitions · 588 lines

Photon-number distributions, Laguerre polynomial representations, and moment generating functions for $k$-mode displaced thermal states $S_N^k(\alpha)$ on $\Gamma_{\mathrm{sym}}(\mathbb{C}^k)$:

1. **Photon-number distribution and product factorization**: $p_N^k(n \mid \alpha) = \mathrm{Re}\,\langle |n\rangle, S_N^k(\alpha)|n\rangle \rangle$ and mode-wise factorization $p_N^k(n \mid \alpha) = \prod_{j=0}^{k-1} p_N^1(n_j \mid \alpha_j)$, together with the explicit binomial-sum formula on a single mode.
2. **Laguerre polynomial representation**: $p_N^1(m \mid \gamma) = w_N(m) e^{-|\gamma|^2 / (N + 1)} L_m(-|\gamma|^2 / (N(N + 1)))$ for $N > 0$.
3. **Moment generating functions**: single-mode and $k$-mode generating functions $\sum_{n \in \mathbb{N}^k} p_N^k(n \mid \alpha) z^{\sum_j n_j} = (N + 1 - N z)^{-k} \exp(-\|\alpha\|^2 (1 - z) / (N + 1 - N z))$ for $N |z| < N + 1$.

**Main declarations**

- `SymmetricFock.photonNumberProb`, `SymmetricFock.photonNumberProb_def`, `SymmetricFock.photonNumberProb_nonneg`, `SymmetricFock.summable_photonNumberProb`, `SymmetricFock.tsum_photonNumberProb`, `SymmetricFock.photonNumberProb_zero_disp`: multi-mode photon-number distribution and basic probability properties.
- `SymmetricFock.photonNumberProb_single`, `SymmetricFock.photonNumberProb_eq_prod`, `SymmetricFock.photonNumberProb_single_laguerre`: single-mode binomial sum, multi-mode product factorization, and Laguerre polynomial representation.
- `SymmetricFock.hasSum_photonNumberProb_single_mul_pow`, `SymmetricFock.hasSum_photonNumberProb_mul_pow`: single-mode and multi-mode moment generating functions.

**Literature-linked results**

- *theorem, close match* — Multi-mode photon-number distributions of displaced thermal states, product factorization, Laguerre polynomial representation, and exact moment generating functions. (10 declarations; Cahill & Glauber 1969; Prauzner-Bechcicki 2004)

**Sources**: [Holevo 2011](https://doi.org/10.1007/978-88-7642-378-9), *Probabilistic and Statistical Aspects of Quantum Theory*; [Perelomov 1986](https://doi.org/10.1007/978-3-642-61629-7), *Generalized Coherent States and Their Applications*; [Cahill & Glauber 1969](https://doi.org/10.1103/physrev.177.1857), *Ordered Expansions in Boson Amplitude Operators*; [Prauzner-Bechcicki 2004](https://doi.org/10.1088/0305-4470/37/15/l04), *Two-mode squeezed vacuum state coupled to the common thermal reservoir*


### Quantum Bochner Theorem on Finite-Mode Bosonic Fock Spaces

`PaperLib.Analysis.SymmetricFock.QuantumBochner` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SymmetricFock/QuantumBochner.lean) · 7 public theorems · 11 definitions · 1,475 lines

Quantum Bochner functions on complex inner product spaces and the Hudson–Parthasarathy–Cushen–Hudson quantum Bochner theorem identifying quantum Bochner functions on `EuclideanSpace ℂ (Fin n)` with quantum characteristic functions of unique normal quantum states on `SymFock (EuclideanSpace ℂ (Fin n))`.

**Main declarations**

- `SymmetricFock.IsQuantumBochner`, `SymmetricFock.isQuantumBochner_def`, `SymmetricFock.isQuantumBochner_iff`
- `SymmetricFock.quantum_bochner`, `SymmetricFock.existsUnique_isQuantumState_quantumCharFun_eq`
- `SymmetricFock.convex_setOf_isQuantumBochner`, `SymmetricFock.isQuantumBochner_vacuum`, `SymmetricFock.not_isQuantumBochner_const_two`

**Literature-linked results**

- *theorem, exact match* — Twisted positive-semidefinite quantum Bochner functions and unique normal quantum-state reconstruction on finite-mode symmetric Fock spaces. (7 declarations; Cushen & Hudson 1971; Hudson & Parthasarathy 1984)

**Sources**: [Parthasarathy 1992](https://doi.org/10.1007/978-3-0348-0566-7), *An Introduction to Quantum Stochastic Calculus*; [Holevo 2011](https://doi.org/10.1007/978-88-7642-378-9), *Probabilistic and Statistical Aspects of Quantum Theory*; [Cushen & Hudson 1971](https://doi.org/10.1017/s0021900200035555), *A quantum-mechanical central limit theorem*; [Hudson & Parthasarathy 1984](https://doi.org/10.1007/bf01258530), *Quantum Ito's formula and stochastic evolutions*


### Normal Quantum States and Quantum Characteristic Functions on Symmetric Fock Space

`PaperLib.Analysis.SymmetricFock.QuantumCharFun` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SymmetricFock/QuantumCharFun.lean) · 27 public theorems · 4 definitions · 511 lines

Normal quantum states (positive trace-class operators of unit trace) on complex Hilbert spaces, strong continuity of Weyl displacement orbits, quantum characteristic functions $\hat{\rho}(z) = \mathrm{Tr}(\rho\,W(z))$ on symmetric bosonic Fock spaces `SymmetricFock.SymFock H`, and continuity, boundedness, conjugate symmetry, and twisted Weyl-kernel positive semidefiniteness in arbitrary Hilbert dimension.

**Main declarations**

- `ContinuousLinearMap.IsQuantumState`, `ContinuousLinearMap.isQuantumState_iff`, `ContinuousLinearMap.isQuantumState_rankOne`, `ContinuousLinearMap.convex_setOf_isQuantumState`
- `SymmetricFock.weylCLM`, `SymmetricFock.continuous_weylOp_apply`
- `SymmetricFock.quantumCharFun`, `SymmetricFock.continuous_quantumCharFun`, `SymmetricFock.norm_quantumCharFun_le_one`, `SymmetricFock.quantumCharFun_neg_of_isQuantumState`
- `SymmetricFock.weylKernel`, `SymmetricFock.posSemidef_weylKernel_quantumCharFun`

**Literature-linked results**

- *theorem, close match* — Unit-trace positive normal quantum states, strong continuity of Weyl orbits, and continuity, boundedness, conjugate symmetry, and twisted Weyl-kernel positivity of quantum characteristic functions. (27 declarations; Cushen & Hudson 1971; Cahill & Glauber 1969)

**Sources**: [Holevo 2011](https://doi.org/10.1007/978-88-7642-378-9), *Probabilistic and Statistical Aspects of Quantum Theory*; [Parthasarathy 1992](https://doi.org/10.1007/978-3-0348-0566-7), *An Introduction to Quantum Stochastic Calculus*; [Cushen & Hudson 1971](https://doi.org/10.1017/s0021900200035555), *A quantum-mechanical central limit theorem*; [Cahill & Glauber 1969](https://doi.org/10.1103/physrev.177.1857), *Ordered Expansions in Boson Amplitude Operators*


### Weyl-Shift Laws and Hilbert-Basis Expansions for Generalized Second Quantization

`PaperLib.Analysis.SymmetricFock.SecondQuantWeyl` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SymmetricFock/SecondQuantWeyl.lean) · 15 public theorems · 2 definitions · 1,458 lines

Weyl-shift conjugation of `SymmetricFock.dGammaGen` and orthonormal Hilbert-basis expansions for `SymmetricFock.genCreateOp`, `SymmetricFock.genAnnihilOp`, `SymmetricFock.dGammaBounded`, and `SymmetricFock.dGammaGen` on `SymmetricFock.SymFock H`:

1. **Weyl-shift domain invariance & conjugation of `dGammaGen`**: preservation of `(numberOp (H := H)).domain` under `weylShift η` and `(weylShift η).symm`, the real-part identity `inner_qMap_self_eq_re_inner_qMapAdjoint`, and the repaired Weyl-shift formula `weylShift_dGammaGen_weylShift_symm` (plus `weylOp_symm_dGammaGen_weylOp`).
2. **Hilbert-basis expansions for generalized field operators**: unconditional `HasSum` expansions `hasSum_genCreateOp_hilbertBasis` and `hasSum_genAnnihilOp_hilbertBasis`.
3. **Hilbert-basis expansion for `dGammaBounded`**: rank-one factorization `dGammaBounded_rankOne` and strong convergence of finite-basis double sums `tendsto_dGammaBounded_hilbertBasis`.
4. **Hilbert-basis expansions for `dGammaGen`**: split-basis strong convergence `tendsto_dGammaGen_splitHilbertBasis` for arbitrary admissible `T` via `splitBasisVec`, and arbitrary-basis convergence `tendsto_dGammaGen_hilbertBasis_of_mem_traceClass` when `T` is trace class.
5. **Concrete non-vacuity witness**: `dGammaGen_weylShift_complex_witness` on `H = ℂ`.

**Main declarations**

- `SymmetricFock.weylShift_mem_numberOp_domain`, `SymmetricFock.weylShift_symm_mem_numberOp_domain`
- `SymmetricFock.inner_qMap_self_eq_re_inner_qMapAdjoint`, `SymmetricFock.weylShift_dGammaGen_weylShift_symm`, `SymmetricFock.weylOp_symm_dGammaGen_weylOp`
- `SymmetricFock.hasSum_genCreateOp_hilbertBasis`, `SymmetricFock.hasSum_genAnnihilOp_hilbertBasis`
- `SymmetricFock.dGammaBounded_rankOne`, `SymmetricFock.tendsto_dGammaBounded_hilbertBasis`
- `SymmetricFock.splitBasisVec`, `SymmetricFock.splitBasisVec_def`, `SymmetricFock.splitBasisVec_false`, `SymmetricFock.splitBasisVec_true`, `SymmetricFock.tendsto_dGammaGen_splitHilbertBasis`, `SymmetricFock.tendsto_dGammaGen_hilbertBasis_of_mem_traceClass`
- `SymmetricFock.dGammaGen_weylShift_complex_witness`

**Literature-linked results**

- *theorem, close match* — Weyl-shift invariance and conjugation formulas for generalized second quantization and strong orthonormal Hilbert-basis series expansions. (15 declarations; Bruneau & Dereziński 2007; Hudson & Parthasarathy 1984)

**Sources**: [Dereziński & Gérard 2013](https://doi.org/10.1017/cbo9780511894541), *Mathematics of Quantization and Quantum Fields*; [Parthasarathy 1992](https://doi.org/10.1007/978-3-0348-0566-7), *An Introduction to Quantum Stochastic Calculus*; [Bruneau & Dereziński 2007](https://doi.org/10.1063/1.2435597), *Bogoliubov Hamiltonians and one-parameter groups of Bogoliubov transformations*; [Hudson & Parthasarathy 1984](https://doi.org/10.1007/bf01258530), *Quantum Ito's formula and stochastic evolutions*


### Unbounded Differential Second Quantization $\mathrm{d}\Gamma(A)$

`PaperLib.Analysis.SymmetricFock.SecondQuantization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SymmetricFock/SecondQuantization.lean) · 30 public theorems · 7 definitions · 1,000 lines

Unbounded differential second quantization `SymmetricFock.dGamma` for any self-adjoint operator $A : H \to_L H$ via Stone's theorem on each symmetric tensor sector `SymmetricFock.dGammaSectorOp`, including:

- Positivity and monotonicity of `dGammaSector` for bounded operators;
- Self-adjointness and nonnegativity of `dGamma A hA`;
- Sectorwise spectral fractional powers `(dGamma A hA).rpow ...`;
- Form monotonicity `0 ≤ A ≤ B → ‖(dGamma A)^{1/2} Ψ‖ ≤ ‖(dGamma B)^{1/2} Ψ‖`;
- Identification `dGamma 1 = numberOp` and `dGamma P ≤ numberOp` for `0 ≤ P ≤ 1`;
- Unitary-group second quantization `exp(i t dGamma A) = Γ(exp(i t A))`.

**Main declarations**

- `SymmetricFock.isSelfAdjoint_dGammaSector`, `SymmetricFock.dGammaSector_nonneg`, `SymmetricFock.dGammaSector_mono`
- `SymmetricFock.cutProj`, `SymmetricFock.cutOp`, `SymmetricFock.cutRpowOp`, `SymmetricFock.norm_cutRpowOp_apply_le`, `SymmetricFock.cutSqrtOp_adjoint_comp_self`
- `SymmetricFock.dGammaSectorGroup`, `SymmetricFock.isUnitary_dGammaSectorGroup`, `SymmetricFock.dGammaSectorOp`, `SymmetricFock.isSelfAdjoint_dGammaSectorOp`, `SymmetricFock.isNonnegative_dGammaSectorOp`, `SymmetricFock.symPow_mem_dGammaSectorOp`, `SymmetricFock.dGammaSectorOp_toPMap_top`, `SymmetricFock.re_inner_dGammaSector_cut_le_rpow_half`, `SymmetricFock.mem_dGammaSectorOp_rpow_half_of_cut_le`, `SymmetricFock.dGammaSectorOp_rpow_half_mono`
- `SymmetricFock.dGamma`, `SymmetricFock.isSelfAdjoint_dGamma`, `SymmetricFock.isNonnegative_dGamma`, `SymmetricFock.rpow_dGamma`, `SymmetricFock.dGamma_rpow_half_mono`, `SymmetricFock.re_inner_dGamma_le_of_le`, `SymmetricFock.dGamma_one_eq_numberOp`, `SymmetricFock.dGamma_bounded_le_numberOp`, `SymmetricFock.pvmUnitaryEquiv`, `SymmetricFock.pvmUnitaryGroup_dGamma_eq_secondQuantUnitary`

**Literature-linked results**

- *theorem, close match* — Unbounded differential second quantization of self-adjoint operators via sectorwise Stone groups, spectral fractional powers, quadratic-form monotonicity, and unitary-group intertwining. (30 declarations; Cook 1953; Bruneau & Dereziński 2007)

**Sources**: [Bratteli & Robinson 1997](https://doi.org/10.1007/978-3-662-03444-6), *Operator Algebras and Quantum Statistical Mechanics*; [Arai 2018](https://doi.org/10.1142/10367), *Analysis on Fock Spaces and Mathematical Theory of Quantum Fields*; [Cook 1953](https://doi.org/10.1090/s0002-9947-1953-0053784-4), *The mathematics of second quantization*; [Bruneau & Dereziński 2007](https://doi.org/10.1063/1.2435597), *Bogoliubov Hamiltonians and one-parameter groups of Bogoliubov transformations*


### Holomorphic Segal–Bargmann Realization and Two-Space Second Quantization

`PaperLib.Analysis.SymmetricFock.SegalBargmann` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SymmetricFock/SegalBargmann.lean) · 100 public theorems · 17 definitions · 1,090 lines

Universe-polymorphic two-space functorial symmetric tensor powers `SymmetricFock.symMap₂` and contraction second quantization `SymmetricFock.secondQuantContraction₂`, the conjugate complex Hilbert space `SymmetricFock.ConjHilbert` with conjugate symmetric-sector equivalences `SymmetricFock.conjSymSectorEquiv`, and the holomorphic Segal–Bargmann reproducing kernel Hilbert space `SymmetricFock.SegalBargmann` over any complex inner product space $H$, complete with exponential reproducing kernels, normalized kernels, symmetric-tensor power-series isomorphism, Fréchet holomorphy (entireness), homogeneous sector inclusions, and linear coordinate functions.

**Main declarations**

- `SymmetricFock.TensorPow.mapPow₂`, `SymmetricFock.TensorPow.norm_mapPow₂_le`, `SymmetricFock.TensorPow.norm_mapPow₂_sub_le`, `SymmetricFock.TensorPow.differentiable_purePow`, `SymmetricFock.TensorPow.norm_fderiv_purePow_le`
- `SymmetricFock.symMap₂`, `SymmetricFock.norm_symMap₂_le`, `SymmetricFock.norm_symMap₂_sub_le`, `SymmetricFock.symMap₂_adjoint`, `SymmetricFock.instFiniteDimensionalTensorPow`, `SymmetricFock.instFiniteDimensionalSymSector`, `SymmetricFock.secondQuantContraction₂`
- `SymmetricFock.ConjHilbert`, `SymmetricFock.toConj`, `SymmetricFock.conjCLM`, `SymmetricFock.conjLIE`, `SymmetricFock.conjTensorPowEquiv`, `SymmetricFock.conjSymSectorEquiv`
- `SymmetricFock.SegalBargmann`, `SymmetricFock.SegalBargmann.toSymFockLIE`, `SymmetricFock.SegalBargmann.apply_eq_inner_expVec`, `SymmetricFock.SegalBargmann.scalarKer_eq`, `SymmetricFock.SegalBargmann.scalarKer_apply_eq`, `SymmetricFock.SegalBargmann.norm_scalarKer`, `SymmetricFock.SegalBargmann.dense_span_range_scalarKer`, `SymmetricFock.SegalBargmann.normKerFun_apply_eq`, `SymmetricFock.SegalBargmann.inner_normKerFun_normKerFun`
- `SymmetricFock.SegalBargmann.coeff`, `SymmetricFock.SegalBargmann.ofPowerSeries`, `SymmetricFock.SegalBargmann.hasSum_coeff_eval`, `SymmetricFock.SegalBargmann.hasSum_factorial_norm_sq_coeff`, `SymmetricFock.SegalBargmann.eq_coeff_of_hasSum_eval`, `SymmetricFock.SegalBargmann.differentiable`, `SymmetricFock.SegalBargmann.sectorIncl`, `SymmetricFock.SegalBargmann.linearCoord`

**Literature-linked results**

- *theorem, close match* — Two-space functorial symmetric tensor contractions, conjugate Hilbert spaces, and Fréchet holomorphic homogeneous sector polynomials. (55 declarations; Bargmann 1961; Cook 1953)
- *theorem, close match* — Infinite-dimensional holomorphic Segal-Bargmann reproducing-kernel Hilbert space, unitary Fock isomorphism, exponential reproducing kernels, Taylor series norm identity, and entireness. (50 declarations; Bargmann 1961; Bargmann 1962; Hall 1994)

**Sources**: [Zhu 2012](https://doi.org/10.1007/978-1-4419-8801-0), *Analysis on Fock Spaces*; [Folland 1989](https://doi.org/10.1515/9781400882427), *Harmonic Analysis in Phase Space*; [Bargmann 1961](https://doi.org/10.1002/cpa.3160140303), *On a Hilbert space of analytic functions and an associated integral transform. Part I*; [Cook 1953](https://doi.org/10.1090/s0002-9947-1953-0053784-4), *The mathematics of second quantization*; [Bargmann 1962](https://doi.org/10.1073/pnas.48.2.199), *Remarks on a Hilbert Space of Analytic Functions*; [Hall 1994](https://doi.org/10.1006/jfan.1994.1064), *The Segal-Bargmann "Coherent State" Transform for Compact Lie Groups*


### Infinite-Mode Bogoliubov Transformations and Shale–Stinespring Unitaries

`PaperLib.Analysis.SymmetricFock.ShaleStinespring` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SymmetricFock/ShaleStinespring.lean) · 42 public theorems · 13 definitions · 1,285 lines

Unitary implementation of bosonic Bogoliubov generator matrices satisfying the Shale–Stinespring Hilbert–Schmidt condition on `SymmetricFock.SymFock H`:

1. **Infinite-mode diagonal squeezers (`diagSqueezer`)**: bounded diagonal hyperbolic operators `diagCoshOp`, `diagSinhOp`, strong limit of finite-mode squeezers `diagSqueezerFinset`, higher number-domain preservation $\mathcal{D}(\mathcal{N}^{k/2})$ with uniform moment bounds, and exact Bogoliubov conjugation of creation and annihilation operators.
2. **General Bogoliubov unitaries (`bogoliubovUnitary`)**: Bloch–Messiah construction, domain invariance, generalized field conjugation, classical symplectomorphism `bogoliubovSymplectomorphism`, Weyl unitary conjugation, and homogeneous Bogoliubov uniqueness (`IsHomogeneousBogoliubov`). See `PaperLib.Analysis.SymmetricFock.BogoliubovConjugation` for conjugation of `dGammaGen` and the Bogoliubov–vacuum Wick theorem.

**Public declarations** (extracted from source; the module docstring lists none)

`diagCoshOp`, `diagCoshOp_basis`, `diagCoshOp_adjoint`, `diagCoshOp_eq_ofDiag_U`, `diagSinhOp`, `diagSinhOp_basis`, `diagSinhOp_adjoint`, `diagSinhOp_eq_ofDiag_V`, `diagSqueezer`, `tendsto_diagSqueezerFinset`, `diagSqueezer_symm`, `tsum_add_one_pow_mul_norm_sq_diagSqueezer_le`, `diagSqueezer_mem_numberOpPowDomain`, `diagSqueezer_symm_mem_numberOpPowDomain`, `diagSqueezer_mem_numberOpSqrt_domain`, `diagSqueezer_symm_mem_numberOpSqrt_domain`, `diagSqueezer_mem_numberOp_domain`, `diagSqueezer_symm_mem_numberOp_domain`, `diagSqueezer_annihilOp_of_isConjugation`, `diagSqueezer_createOp_of_isConjugation`, `bogoliubovUnitary`, `bogoliubovUnitary_mem_numberOpPowDomain`, `bogoliubovUnitary_symm_mem_numberOpPowDomain`, `bogoliubovUnitary_mem_numberOpSqrt_domain`, `bogoliubovUnitary_symm_mem_numberOpSqrt_domain`, `bogoliubovUnitary_mem_numberOp_domain`, `bogoliubovUnitary_symm_mem_numberOp_domain`, `bogoliubovUnitary_genAnnihilOp`, `bogoliubovUnitary_genCreateOp`, `bogoliubovUnitary_symm_genAnnihilOp`, `bogoliubovUnitary_symm_genCreateOp`, `bogoliubovUnitary_annihilOp`, `bogoliubovUnitary_createOp`, `bogoliubovSymplectomorphism`, `bogoliubovSymplectomorphism_apply`, `bogoliubovSymplectomorphism_symm_apply`, `im_inner_bogoliubovSymplectomorphism`, `bogoliubovUnitary_antiFieldOp`, `bogoliubovUnitary_weylOp`, `bogoliubovUnitary_symm_weylOp` …

**Literature-linked results**

- *theorem, close match* — Infinite-mode diagonal bosonic squeezing unitaries via strong limits of finite-mode squeezers, higher number-domain preservation, and exact Bogoliubov ladder conjugation. (17 declarations; Shale 1962; Ruijsenaars 1978)
- *theorem, exact match* — Shale-Stinespring unitary implementation of Hilbert-Schmidt bosonic Bogoliubov transformations via Bloch-Messiah factorization, Weyl intertwining, and projective uniqueness. (25 declarations; Shale 1962; Bruneau & Dereziński 2007)

**Sources**: [Dereziński & Gérard 2013](https://doi.org/10.1017/cbo9780511894541), *Mathematics of Quantization and Quantum Fields*; [Bratteli & Robinson 1997](https://doi.org/10.1007/978-3-662-03444-6), *Operator Algebras and Quantum Statistical Mechanics*; [Shale 1962](https://doi.org/10.1090/s0002-9947-1962-0137504-6), *Linear Symmetries of Free Boson Fields*; [Ruijsenaars 1978](https://doi.org/10.1016/0003-4916(78)90006-4), *On Bogoliubov transformations. II. The general case*; [Bruneau & Dereziński 2007](https://doi.org/10.1063/1.2435597), *Bogoliubov Hamiltonians and one-parameter groups of Bogoliubov transformations*


### Shale–Stinespring Core Infrastructure: Functorial Fock Equivalences and Tensor Squeezing

`PaperLib.Analysis.SymmetricFock.ShaleStinespringCore` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SymmetricFock/ShaleStinespringCore.lean) · 35 public theorems · 12 definitions · 1,445 lines

Core Hilbert-tensor and bosonic squeezing infrastructure on `SymmetricFock.SymFock`:

1. **Functorial Fock equivalence (`symFockCongr`)**: lifts `U : H₁ ≃ₗᵢ[ℂ] H₂` across independent universes to `SymFock H₁ ≃ₗᵢ[ℂ] SymFock H₂`, preserving `expVec`, `vacuum`, `numberOpPowDomain`, annihilation, creation, and Weyl operators.
2. **Direct-sum exponential factorization (`symFockDirectSumTensorEquiv`)**: canonical unitary `SymFock (WithLp 2 (H₁ × H₂)) ≃ₗᵢ[ℂ] HilbertTensor ℂ (SymFock H₁) (SymFock H₂)`, sector-sum support, single-mode tensor squeezer `directSumOneModeSqueezer`, `numberOpPowDomain` invariance and moment bounds, exact Bogoliubov intertwining on `numberOpSqrt.domain`, and a concrete two-mode witness on `WithLp 2 (ℂ × ℂ)`.

**Public declarations** (extracted from source; the module docstring lists none)

`congr`, `congr_purePow`, `symSectorCongr`, `symSectorCongr_symPow`, `symSectorCongr_refl`, `symSectorCongr_symm`, `symSectorCongr_trans`, `symFockCongr`, `symFockCongr_apply`, `symFockCongr_refl`, `symFockCongr_symm`, `symFockCongr_trans`, `symFockCongr_expVec`, `symFockCongr_vacuum`, `symFockCongr_mem_numberOpPowDomain`, `symFockCongr_mem_numberOpSqrt_domain`, `symFockCongr_annihilOp`, `symFockCongr_createOp`, `symFockCongr_weylOp`, `symFockDirectSumTensorEquiv`, `symFockDirectSumTensorEquiv_expVec`, `symFockDirectSumTensorEquiv_vacuum`, `symFockDirectSumTensorEquiv_weylOp_inl`, `symFockDirectSumTensorEquiv_weylOp_inr`, `sectorProjIncl`, `sectorProjIncl_apply`, `symFockDirectSumTensorEquiv_symm_mapL_sectorProjIncl_eq_zero`, `directSumOneModeSqueezer`, `directSumOneModeSqueezer_def`, `symFockDirectSumTensorEquiv_directSumOneModeSqueezer`, `directSumOneModeSqueezer_zero`, `directSumOneModeSqueezer_symm`, `directSumOneModeSqueezer_mem_numberOpPowDomain`, `directSumOneModeSqueezer_mem_numberOpSqrt_domain`, `directSumOneModeSqueezer_symm_mem_numberOpSqrt_domain`, `tsum_add_one_pow_mul_norm_sq_directSumOneModeSqueezer_le`, `directSumOneModeSqueezer_createOp_inr`, `directSumOneModeSqueezer_annihilOp_inr`, `directSumOneModeSqueezer_annihilOp_inl`, `directSumOneModeSqueezer_createOp_inl` …

**Literature-linked results**

- *theorem, close match* — Universe-polymorphic unitary Fock equivalences and canonical exponential unitary isomorphism between direct-sum Fock spaces and completed Hilbert tensor products. (23 declarations; Shale 1962; Hudson & Parthasarathy 1984)
- *theorem, close match* — Direct-sum single-mode tensor squeezer, higher number-domain invariance, uniform moment bounds, and Bogoliubov ladder intertwining. (12 declarations; Shale 1962; Stoler 1970)

**Sources**: [Parthasarathy 1992](https://doi.org/10.1007/978-3-0348-0566-7), *An Introduction to Quantum Stochastic Calculus*; [Dereziński & Gérard 2013](https://doi.org/10.1017/cbo9780511894541), *Mathematics of Quantization and Quantum Fields*; [Shale 1962](https://doi.org/10.1090/s0002-9947-1962-0137504-6), *Linear Symmetries of Free Boson Fields*; [Hudson & Parthasarathy 1984](https://doi.org/10.1007/bf01258530), *Quantum Ito's formula and stochastic evolutions*; [Stoler 1970](https://doi.org/10.1103/physrevd.1.3217), *Equivalence Classes of Minimum Uncertainty Packets*


### Multi-Mode Site Operators, Site Number Operators, and Occupation Projections

`PaperLib.Analysis.SymmetricFock.SiteOperators` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SymmetricFock/SiteOperators.lean) · 145 public theorems · 16 definitions · 1,345 lines

Single-site creation, annihilation, quadrature (position and momentum), and unbounded number operators together with bounded site and subset occupation projections on the multi-mode symmetric Fock space `SymFock (EuclideanSpace ℂ (Fin n))`:

1. **Single-site ladder and quadrature operators**: `SymmetricFock.siteBasisVec`, `SymmetricFock.siteAnnihilOp`, `SymmetricFock.siteCreateOp`, `SymmetricFock.sitePositionOp`, and `SymmetricFock.siteMomentumOp`, with formal adjointness and exact canonical commutation relations on `(numberOp).domain`.
2. **Unbounded site number operators**: `SymmetricFock.siteNumberOp` on its maximal Bargmann domain `SymmetricFock.siteNumberOpDomain`, occupation-basis eigenvector equation, self-adjointness, nonnegativity, and inclusion `(numberOp).domain ≤ (siteNumberOp n i).domain`.
3. **Bounded site and subset occupation projections**: `SymmetricFock.siteOccProj`, `SymmetricFock.siteOccGeProj`, `SymmetricFock.siteOccGtProj`, `SymmetricFock.siteOccLtProj`, `SymmetricFock.siteOccLeProj`, `SymmetricFock.subsetOccGeProj`, `SymmetricFock.subsetOccLtProj`, `SymmetricFock.subsetOccLeProj`, and `SymmetricFock.multiSiteCutoffProj`, with orthogonal projection algebra, complementarity, monotonicity, commutativity, and the `siteNumberOp` eigenvalue equation on `siteOccProj n i k Ψ`.

**Main declarations**

- `SymmetricFock.siteBasisVec`, `SymmetricFock.siteAnnihilOp`, `SymmetricFock.siteCreateOp`, `SymmetricFock.sitePositionOp`, `SymmetricFock.siteMomentumOp`
- `SymmetricFock.siteAnnihilOp_createOp_sub_createOp_annihilOp`, `SymmetricFock.sitePositionOp_momentumOp_sub_momentumOp_positionOp`
- `SymmetricFock.siteNumberOpDomain`, `SymmetricFock.siteNumberOp`, `SymmetricFock.isSelfAdjoint_siteNumberOp`, `SymmetricFock.isNonnegative_siteNumberOp`, `SymmetricFock.numberOp_domain_le_siteNumberOp_domain`
- `SymmetricFock.siteOccProj`, `SymmetricFock.siteOccGeProj`, `SymmetricFock.siteOccGtProj`, `SymmetricFock.siteOccLtProj`, `SymmetricFock.siteOccLeProj`, `SymmetricFock.subsetOccGeProj`, `SymmetricFock.subsetOccLtProj`, `SymmetricFock.subsetOccLeProj`, `SymmetricFock.multiSiteCutoffProj`
- `SymmetricFock.siteNumberOp_siteOccProj`

**Literature-linked results**

- *theorem, close match* — Single-site bosonic creation, annihilation, position, and momentum quadrature operators, canonical commutation relations, and self-adjoint site number operators. (51 declarations; Cook 1953; Cahill & Glauber 1969)
- *theorem, close match* — Orthogonal single-site, subset, and multi-site photon-occupation spectral projections, boolean projection algebra, and site-number eigenvalue identities. (94 declarations; Cahill & Glauber 1969; Hudson & Parthasarathy 1984)

**Sources**: [Bratteli & Robinson 1997](https://doi.org/10.1007/978-3-662-03444-6), *Operator Algebras and Quantum Statistical Mechanics*; [Holevo 2011](https://doi.org/10.1007/978-88-7642-378-9), *Probabilistic and Statistical Aspects of Quantum Theory*; [Cook 1953](https://doi.org/10.1090/s0002-9947-1953-0053784-4), *The mathematics of second quantization*; [Cahill & Glauber 1969](https://doi.org/10.1103/physrev.177.1857), *Ordered Expansions in Boson Amplitude Operators*; [Hudson & Parthasarathy 1984](https://doi.org/10.1007/bf01258530), *Quantum Ito's formula and stochastic evolutions*


### Squeezed Vacuum Distribution and Quantitative Moment Bounds

`PaperLib.Analysis.SymmetricFock.SqueezedVacuum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SymmetricFock/SqueezedVacuum.lean) · 12 public theorems · 0 definitions · 680 lines

Exact vacuum overlap, parity and even-sector probability recurrence, exact particle-number expectation, quantitative polynomial moment bounds, and concrete base-case and non-vacuity witnesses for the single-mode bosonic squeezing unitary `SymmetricFock.oneModeSqueezer`:

1. **Squeezed vacuum distribution**: exact overlap $\langle \Omega, U_s \Omega \rangle = (1 + s^2)^{-1/4}$, exact distance identity and bound $\|U_s \Omega - \Omega\|^2 = 2(1 - (1 + s^2)^{-1/4}) \le s^2$, vanishing of all odd sectors, and exact even-sector probability recurrence.
2. **Exact expectation and quantitative moment bounds**: exact vacuum number expectation $\sum_n n \|(U_s \Omega)_n\|^2 = s^2$, higher vacuum moment bounds $\sum_n n^k \|(U_s \Omega)_n\|^2 \le 3^{k^2} s^2 (1 + s^2)^{k-1}$ for all $k \ge 1$, quantitative first-moment bound on $\mathcal{D}(\mathcal{N}^{1/2})$, and general shifted polynomial moment bounds on $\mathcal{D}(\mathcal{N}^{k/2})$.
3. **Base-case and non-vacuity witnesses**: explicit verification at $s = 0$ and $s = 1$.

**Public declarations** (extracted from source; the module docstring lists none)

`inner_vacuum_oneModeSqueezer_vacuum`, `norm_sq_oneModeSqueezer_vacuum_sub_vacuum_eq`, `norm_sq_oneModeSqueezer_vacuum_sub_vacuum`, `oneModeSqueezer_vacuum_odd`, `norm_sq_oneModeSqueezer_vacuum_zero`, `norm_sq_oneModeSqueezer_vacuum_even_succ`, `tsum_mul_norm_sq_oneModeSqueezer_vacuum`, `tsum_pow_mul_norm_sq_oneModeSqueezer_vacuum_le`, `tsum_mul_norm_sq_oneModeSqueezer_le`, `tsum_add_one_pow_mul_norm_sq_oneModeSqueezer_le`, `oneModeSqueezer_zero_vacuum`, `oneModeSqueezer_one_vacuum_witness`

**Literature-linked results**

- *theorem, close match* — Exact single-mode squeezed-vacuum overlap, odd-sector vanishing, even-sector recurrence, exact mean photon number, and polynomial higher-moment bounds. (12 declarations; Stoler 1970; Shale 1962)

**Sources**: [Perelomov 1986](https://doi.org/10.1007/978-3-642-61629-7), *Generalized Coherent States and Their Applications*; [Holevo 2011](https://doi.org/10.1007/978-88-7642-378-9), *Probabilistic and Statistical Aspects of Quantum Theory*; [Stoler 1970](https://doi.org/10.1103/physrevd.1.3217), *Equivalence Classes of Minimum Uncertainty Packets*; [Shale 1962](https://doi.org/10.1090/s0002-9947-1962-0137504-6), *Linear Symmetries of Free Boson Fields*


### Fock Number Basis, Hermite–Fock Correspondence, Position Dilation, and Phase Rotation

`PaperLib.Analysis.SymmetricFock.Squeezing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SymmetricFock/Squeezing.lean) · 46 public theorems · 13 definitions · 1,241 lines

Constructs the canonical Fock number basis `SymmetricFock.fockNumberBasis` on `SymFock ℂ`, the unitary Hermite–Fock equivalence `SymmetricFock.hermiteFockEquiv`, the position dilation unitary `SymmetricFock.fockDilate`, and the phase rotation unitary `SymmetricFock.phaseOp`.

**Main declarations**

- `SymmetricFock.fockNumberVec`, `SymmetricFock.fockNumberBasis`, `SymmetricFock.hasSum_fockNumberVec`, `SymmetricFock.tsum_norm_sq_inner_fockNumberVec`, `SymmetricFock.eq_of_inner_fockNumberVec`
- `SymmetricFock.hermiteFockEquiv`
- `SymmetricFock.l2Dilate`, `SymmetricFock.fockDilate`, `SymmetricFock.phaseUnitEquiv`, `SymmetricFock.phaseOp`
- `SymmetricFock.phaseOp_mem_numberOpSqrt_domain`, `SymmetricFock.phaseOp_mem_numberOp_domain`, `SymmetricFock.phaseOp_symm_annihilOp_phaseOp`, `SymmetricFock.phaseOp_symm_createOp_phaseOp`
- `SymmetricFock.createOp_annihilOp_eq_numberOp`, `SymmetricFock.norm_annihilOp_annihilOp_le`, `SymmetricFock.norm_createOp_createOp_le`
- `SymmetricFock.fockDilate_mem_numberOpSqrt_domain`, `SymmetricFock.fockDilate_mem_numberOp_domain`, `SymmetricFock.fockDilate_symm_annihilOp_fockDilate`, `SymmetricFock.fockDilate_symm_createOp_fockDilate`

**Literature-linked results**

- *theorem, close match* — Single-mode Fock number Hilbert basis, unitary Hermite-Fock equivalence, L2 position dilation and Fock phase-rotation unitaries, and Bogoliubov conjugation laws. (43 declarations; Bargmann 1961; Stoler 1970)
- *theorem, close match* — Number-operator factorization and quadratic number-domain norm estimates for squared bosonic creation and annihilation operators. (3 declarations; Stoler 1970; Cook 1953)

**Sources**: [Folland 1989](https://doi.org/10.1515/9781400882427), *Harmonic Analysis in Phase Space*; [Perelomov 1986](https://doi.org/10.1007/978-3-642-61629-7), *Generalized Coherent States and Their Applications*; [Bargmann 1961](https://doi.org/10.1002/cpa.3160140303), *On a Hilbert space of analytic functions and an associated integral transform. Part I*; [Stoler 1970](https://doi.org/10.1103/physrevd.1.3217), *Equivalence Classes of Minimum Uncertainty Packets*; [Cook 1953](https://doi.org/10.1090/s0002-9947-1953-0053784-4), *The mathematics of second quantization*


### Squeezing Generator, Sobolev Norms, Strong Derivative, and Quadratic Bogoliubov Laws

`PaperLib.Analysis.SymmetricFock.SqueezingGenerator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SymmetricFock/SqueezingGenerator.lean) · 22 public theorems · 3 definitions · 1,483 lines

Defines the shifted number operator `SymmetricFock.shiftNumberSchwartz` and Sobolev norms `SymmetricFock.sobolevNorm` on `SymmetricFock.SchwartzFock H`, the anti-Hermitian two-mode squeezing generator `SymmetricFock.squeezeGenSchwartz` ($\hat K = \hat a_0^\dagger \hat a_1^\dagger

**Main declarations**

- `SymmetricFock.shiftNumberSchwartz`, `SymmetricFock.coe_shiftNumberSchwartz`, `SymmetricFock.sobolevNorm`, `SymmetricFock.sobolevNorm_nonneg`, `SymmetricFock.norm_coe_le_sobolevNorm`
- `SymmetricFock.squeezeGenSchwartz`, `SymmetricFock.inner_squeezeGenSchwartz_left`, `SymmetricFock.twoModeSqueezeSchwartz_conj_squeezeGenSchwartz`, `SymmetricFock.twoModeSqueezeSchwartz_comm_squeezeGenSchwartz`
- `SymmetricFock.hasDerivAt_twoModeSqueezeOp_zero`, `SymmetricFock.hasDerivAt_twoModeSqueezeOp`, `SymmetricFock.norm_twoModeSqueezeOp_sub_self_le`, `SymmetricFock.norm_twoModeSqueezeOp_sub_self_sub_smul_le`
- `SymmetricFock.twoModeSqueezeSchwartz_conj_create_zero_annihil_one`, `SymmetricFock.twoModeSqueezeSchwartz_conj_create_one_annihil_zero`, `SymmetricFock.twoModeSqueezeSchwartz_conj_number_diff`, `SymmetricFock.twoModeSqueezeSchwartz_conj_number_sum`

**Literature-linked results**

- *theorem, close match* — Shifted-number Fock-Sobolev norms on the rapid-decay Schwartz core, strong differentiability of the two-mode squeezing group, and quadratic Bogoliubov conjugation of number sums and differences. (22 declarations; Bruneau & Dereziński 2007; Anisimov, Raterman, Chiruvelli et al. 2010)

**Sources**: [Perelomov 1986](https://doi.org/10.1007/978-3-642-61629-7), *Generalized Coherent States and Their Applications*; [Dereziński & Gérard 2013](https://doi.org/10.1017/cbo9780511894541), *Mathematics of Quantization and Quantum Fields*; [Bruneau & Dereziński 2007](https://doi.org/10.1063/1.2435597), *Bogoliubov Hamiltonians and one-parameter groups of Bogoliubov transformations*; [Anisimov, Raterman, Chiruvelli et al. 2010](https://doi.org/10.1103/physrevlett.104.103602), *Quantum Metrology with Two-Mode Squeezed Vacuum: Parity Detection Beats the Heisenberg Limit*


### One-Mode Bosonic Squeezing Unitary, Strongly Continuous Group, and Stone Generator

`PaperLib.Analysis.SymmetricFock.SqueezingUnitary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SymmetricFock/SqueezingUnitary.lean) · 39 public theorems · 17 definitions · 1,102 lines

Constructs the one-mode bosonic squeezing unitary `SymmetricFock.squeezeOp` on `SymFock ℂ` from `SymmetricFock.phaseOp` and `SymmetricFock.fockDilate`, establishes its Bogoliubov identities for `annihilOp (1 : ℂ)` and `createOp (1 : ℂ)`, strong continuity and differentiability of `fockDilate` and `squeezeOp`, the strongly continuous unitary group `SymmetricFock.squeezeGroup`, and its complex and Stone generators on `(numberOp (H := ℂ)).domain`.

**Main declarations**

- `SymmetricFock.squeezePolarOp`, `SymmetricFock.squeezePolarOp_symm_annihilOp_squeezePolarOp`, `SymmetricFock.squeezePolarOp_symm_createOp_squeezePolarOp`, `SymmetricFock.squeezePolarGroup`, `SymmetricFock.squeezePolarOp_eq_of_mul_exp_eq`
- `SymmetricFock.hasDerivAt_fockDilate_fockNumberVec`, `SymmetricFock.continuous_fockDilate`, `SymmetricFock.hasDerivAt_fockDilate_zero`
- `SymmetricFock.squeezeOp`, `SymmetricFock.squeezeOp_polar`, `SymmetricFock.squeezeOp_symm`, `SymmetricFock.squeezeOp_smul_add`, `SymmetricFock.squeezeGroup`, `SymmetricFock.hasDerivAt_squeezeOp_line`, `SymmetricFock.squeezeGroup_complexGenerator_apply`, `SymmetricFock.squeezeGroup_stoneGenerator_apply`
- `SymmetricFock.squeezeOp_symm_annihilOp_squeezeOp_polar`, `SymmetricFock.squeezeOp_symm_createOp_squeezeOp_polar`

**Literature-linked results**

- *theorem, close match* — Polar single-mode bosonic squeezing unitaries, strongly continuous one-parameter squeezing groups, Bogoliubov ladder identities, and Stone generator characterization on the number domain. (39 declarations; Stoler 1970; Bruneau & Dereziński 2007)

**Sources**: [Perelomov 1986](https://doi.org/10.1007/978-3-642-61629-7), *Generalized Coherent States and Their Applications*; [Hall 2013](https://doi.org/10.1007/978-1-4614-7116-5), *Quantum Theory for Mathematicians*; [Stoler 1970](https://doi.org/10.1103/physrevd.1.3217), *Equivalence Classes of Minimum Uncertainty Packets*; [Bruneau & Dereziński 2007](https://doi.org/10.1063/1.2435597), *Bogoliubov Hamiltonians and one-parameter groups of Bogoliubov transformations*


### Total Photon-Number Threshold Projections and Purification Fidelity of Displaced Thermal States

`PaperLib.Analysis.SymmetricFock.ThermalState` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SymmetricFock/ThermalState.lean) · 14 public theorems · 3 definitions · 865 lines

Total photon-number threshold projections and purification fidelity lower bounds for $k$-mode displaced thermal states $S_N^k(\alpha)$ on $\Gamma_{\mathrm{sym}}(\mathbb{C}^k)$:

1. **Total photon-number threshold projections**: orthogonal projections $\Pi_\xi = \sum_{\sum_j n_j \le \xi} |n\rangle\langle n|$, Weyl-displaced projections $W(\alpha)\Pi_\xi W(\alpha)^*$, unitary Weyl covariance $W(-\alpha) S_N^k(\beta) W(\alpha) = S_N^k(\beta - \alpha)$, and exact trace acceptance and rejection probabilities against $S_N^k(\beta)$.
2. **Displaced thermal purification fidelity lower bound**: explicit purification $X_\alpha = W(\alpha) S_N^k(0)^{1/2} W(-c\alpha)$ with $c = 2\sqrt{N(N+1)}/(2N+1)$, satisfying $X_\alpha X_\alpha^* = S_N^k(\alpha)$ and $\exp(-\|\alpha - \beta\|^2 / (2N + 1)) = |\mathrm{tr}(X_\alpha^* X_\beta)|^2 \le F_{\mathrm{sq}}(S_N^k(\alpha), S_N^k(\beta))$, together with concrete non-vacuity witnesses on $\Gamma_{\mathrm{sym}}(\mathbb{C})$.

**Main declarations**

- `SymmetricFock.numberThresholdProj`, `SymmetricFock.weyl_conj_numberThresholdProj_nonneg`, `SymmetricFock.weyl_conj_numberThresholdProj_le_one`, `SymmetricFock.weyl_conj_displacedThermalState`, `SymmetricFock.re_operatorTrace_weyl_conj_numberThresholdProj_comp_displacedThermalState`, `SymmetricFock.one_sub_re_operatorTrace_weyl_conj_numberThresholdProj_comp_displacedThermalState`: total photon-number threshold projections and displaced thermal tail probabilities.
- `SymmetricFock.purificationShiftCoeff`, `SymmetricFock.displacedThermalPurification`, `SymmetricFock.displacedThermalPurification_comp_adjoint`, `SymmetricFock.norm_sq_operatorTrace_adjoint_displacedThermalPurification_comp`, `SymmetricFock.exp_le_squaredQuantumFidelity_displacedThermalState`, `SymmetricFock.exists_displacedThermalState_witnesses`: purification fidelity lower bound and concrete non-vacuity witnesses.

**Literature-linked results**

- *theorem, close match* — Total photon-number threshold projections, Weyl covariance of displaced thermal states, and exact trace tail probabilities. (9 declarations; Cahill & Glauber 1969)
- *theorem, close match* — Explicit Hilbert-Schmidt purifications and exponential Uhlmann squared quantum fidelity lower bounds between multi-mode displaced thermal states. (5 declarations; Uhlmann 1976; Banchi, Braunstein & Pirandola 2015)

**Sources**: [Holevo 2011](https://doi.org/10.1007/978-88-7642-378-9), *Probabilistic and Statistical Aspects of Quantum Theory*; [Bratteli & Robinson 1997](https://doi.org/10.1007/978-3-662-03444-6), *Operator Algebras and Quantum Statistical Mechanics*; [Cahill & Glauber 1969](https://doi.org/10.1103/physrev.177.1857), *Ordered Expansions in Boson Amplitude Operators*; [Uhlmann 1976](https://doi.org/10.1016/0034-4877(76)90060-4), *The “transition probability” in the state space of a *-algebra*; [Banchi, Braunstein & Pirandola 2015](https://doi.org/10.1103/physrevlett.115.260501), *Quantum Fidelity for Arbitrary Gaussian States*


### Two-Mode Segal–Bargmann Equivalence and Schwartz Characterization

`PaperLib.Analysis.SymmetricFock.TwoModeBargmann` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SymmetricFock/TwoModeBargmann.lean) · 15 public theorems · 3 definitions · 513 lines

Constructs the unitary Segal–Bargmann equivalence `SymmetricFock.twoModeBargmannEquiv` between the two-mode bosonic Fock space `SymmetricFock.SymFock SymmetricFock.TwoModeOneParticle` and the two-variable Bargmann–Fock Hilbert space `Complex.MultiBargmannFockSpace 1 2`, proves the Gaussian $L^2$-integrability estimate for quadratic-exponential monomial weights, establishes the reproducing kernel formula on `Complex.MultiBargmannFockSpace 1 2`, and gives the Bargmann-space polynomial moment criterion for membership in `SymmetricFock.SchwartzFock SymmetricFock.TwoModeOneParticle`.

**Main declarations**

- `SymmetricFock.memLp_monomial_mul_exp_quad_gaussianPiMeasure`, `SymmetricFock.integral_exp_conj_mul_exp_gaussianPlanarMeasure`
- `SymmetricFock.bargmannExpVec`, `SymmetricFock.bargmannExpVec_def`, `SymmetricFock.bargmannExpVec_apply`, `SymmetricFock.inner_bargmannExpVec`, `SymmetricFock.inner_multiFockMonomial_bargmannExpVec`
- `SymmetricFock.twoModeBargmannEquiv`, `SymmetricFock.twoModeBargmannEquiv_twoModeKet`, `SymmetricFock.twoModeBargmannEquiv_symm_multiFockMonomial`, `SymmetricFock.twoModeBargmannEquiv_expVec`, `SymmetricFock.twoModeBargmannEquiv_symm_bargmannExpVec`, `SymmetricFock.twoModeBargmannEquiv_vacuum`, `SymmetricFock.multiBargmannFockSpace_apply_eq_inner`, `SymmetricFock.continuous_multiBargmannFockSpace_eval`, `SymmetricFock.dense_span_range_bargmannExpVec`
- `SymmetricFock.schwartzFock_of_mul_monomial_memLp`

**Literature-linked results**

- *theorem, close match* — Unitary equivalence between two-mode symmetric Fock space and two-variable Bargmann-Fock space, planar Gaussian quadratic-exponential integrability, reproducing kernels, and Schwartz-core monomial moment criteria. (15 declarations; Bargmann 1961; Berger & Coburn 1987)

**Sources**: [Folland 1989](https://doi.org/10.1515/9781400882427), *Harmonic Analysis in Phase Space*; [Zhu 2012](https://doi.org/10.1007/978-1-4419-8801-0), *Analysis on Fock Spaces*; [Bargmann 1961](https://doi.org/10.1002/cpa.3160140303), *On a Hilbert space of analytic functions and an associated integral transform. Part I*; [Berger & Coburn 1987](https://doi.org/10.1090/s0002-9947-1987-0882716-4), *Toeplitz operators on the Segal-Bargmann space*


### Two-Mode Bosonic Fock Space, Rapid-Decay Schwartz Core, and Two-Mode CCRs

`PaperLib.Analysis.SymmetricFock.TwoModeSchwartz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SymmetricFock/TwoModeSchwartz.lean) · 70 public theorems · 17 definitions · 1,232 lines

Develops the two-mode bosonic Fock space `SymmetricFock.SymFock SymmetricFock.TwoModeOneParticle`, its Fock-number orthonormal Hilbert basis `SymmetricFock.twoModeHilbertBasis`, the rapid-decay Schwartz core `SymmetricFock.SchwartzFock H` for any complex Hilbert space `H`, total creation, annihilation, number, and polynomially bounded Fock-diagonal weight operators on `SchwartzFock`, and the two-mode canonical commutation relations (CCRs) and number pull-through identities.

**Main declarations**

- `SymmetricFock.TwoModeOneParticle`, `SymmetricFock.twoModeBasisVec`, `SymmetricFock.twoModeKet`, `SymmetricFock.inner_twoModeKet_expVec`, `SymmetricFock.orthonormal_twoModeKet`, `SymmetricFock.twoModeHilbertBasis`
- `SymmetricFock.SchwartzFock`, `SymmetricFock.finiteParticleSubmodule_le_schwartzFock`, `SymmetricFock.expVec_mem_schwartzFock`, `SymmetricFock.schwartzFock_le_numberOp_domain`, `SymmetricFock.schwartzFock_le_fockWeightDomain`, `SymmetricFock.annihilSchwartz`, `SymmetricFock.createSchwartz`, `SymmetricFock.numberSchwartz`, `SymmetricFock.fockWeightSchwartz`
- `SymmetricFock.twoModeKetSchwartz`, `SymmetricFock.expVecSchwartz`, `SymmetricFock.twoModeAnnihil`, `SymmetricFock.twoModeCreate`, `SymmetricFock.twoModeNumber`, `SymmetricFock.twoModeWeight`, and two-mode CCR and number pull-through theorems

**Literature-linked results**

- *theorem, close match* — Two-mode one-particle space, joint photon-number kets, coherent overlaps, and orthonormal Hilbert basis of two-mode symmetric Fock space. (28 declarations; Bargmann 1961; Cook 1953)
- *theorem, close match* — Rapid-decay Schwartz Fock submodule, total creation, annihilation, number, and polynomial weight endomorphisms, two-mode canonical commutation relations, and pull-through identities. (42 declarations; Cook 1953; Cahill & Glauber 1969)

**Sources**: [Folland 1989](https://doi.org/10.1515/9781400882427), *Harmonic Analysis in Phase Space*; [Obata 1994](https://doi.org/10.1007/bfb0073952), *White Noise Calculus and Fock Space*; [Bargmann 1961](https://doi.org/10.1002/cpa.3160140303), *On a Hilbert space of analytic functions and an associated integral transform. Part I*; [Cook 1953](https://doi.org/10.1090/s0002-9947-1953-0053784-4), *The mathematics of second quantization*; [Cahill & Glauber 1969](https://doi.org/10.1103/physrev.177.1857), *Ordered Expansions in Boson Amplitude Operators*


### Two-Mode Squeezing Unitary Group, Vacuum Expansion, and Bogoliubov Conjugation

`PaperLib.Analysis.SymmetricFock.TwoModeSqueezing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SymmetricFock/TwoModeSqueezing.lean) · 26 public theorems · 8 definitions · 1,427 lines

Constructs the one-parameter two-mode squeezing unitary group $$\hat U(r) = \exp\!\bigl[r\bigl(\hat a_0^\dagger \hat a_1^\dagger - \hat a_0 \hat a_1\bigr)\bigr]$$ (`SymmetricFock.twoModeSqueezeOp r`) via its explicit Gaussian integral kernel on `Complex.MultiBargmannFockSpace 1 2`, proves unitarity, the one-parameter group law, the explicit two-mode squeezed-vacuum expansion, invariance of the Schwartz core `SymmetricFock.SchwartzFock SymmetricFock.TwoModeOneParticle`, and the Bogoliubov conjugation identities for two-mode creation and annihilation operators.

**Main declarations**

- `SymmetricFock.bargmannSqueezeVec`, `SymmetricFock.bargmannSqueezeVec_apply`, `SymmetricFock.inner_bargmannSqueezeVec`
- `SymmetricFock.bargmannSqueezeKernel`, `SymmetricFock.inner_bargmannSqueezeKernel_bargmannExpVec`
- `SymmetricFock.bargmannSqueeze`, `SymmetricFock.bargmannSqueeze_bargmannExpVec`, `SymmetricFock.bargmannSqueeze_apply`, `SymmetricFock.bargmannSqueeze_comp`, `SymmetricFock.bargmannSqueeze_zero`, `SymmetricFock.bargmannSqueezeEquiv`, `SymmetricFock.bargmannSqueezeEquiv_apply`, `SymmetricFock.bargmannSqueezeEquiv_symm`
- `SymmetricFock.twoModeSqueezeOp`, `SymmetricFock.twoModeSqueezeOp_expVec`, `SymmetricFock.twoModeSqueezeOp_comp`, `SymmetricFock.twoModeSqueezeOp_zero`, `SymmetricFock.twoModeSqueezeOp_symm`, `SymmetricFock.twoModeSqueezeOp_vacuum`
- `SymmetricFock.twoModeSqueezeOp_mem_schwartzFock`, `SymmetricFock.twoModeSqueezeSchwartz`, `SymmetricFock.coe_twoModeSqueezeSchwartz`, `SymmetricFock.twoModeSqueezeSchwartz_symm`, `SymmetricFock.twoModeSqueezeSchwartz_comp`, `SymmetricFock.twoModeSqueezeSchwartz_zero`, `SymmetricFock.inner_twoModeSqueezeSchwartz_left`, `SymmetricFock.twoModeSqueezeSchwartz_conj_create_zero`, `SymmetricFock.twoModeSqueezeSchwartz_conj_create_one`, `SymmetricFock.twoModeSqueezeSchwartz_conj_annihil_zero`, `SymmetricFock.twoModeSqueezeSchwartz_conj_annihil_one`

**Literature-linked results**

- *theorem, close match* — One-parameter two-mode squeezing unitary group constructed via Bargmann Gaussian integral kernels, group law, twin-beam squeezed-vacuum expansion, Schwartz-core invariance, and two-mode Bogoliubov ladder conjugation. (26 declarations; Bargmann 1961; Prauzner-Bechcicki 2004; Anisimov, Raterman, Chiruvelli et al. 2010)

**Sources**: [Perelomov 1986](https://doi.org/10.1007/978-3-642-61629-7), *Generalized Coherent States and Their Applications*; [Folland 1989](https://doi.org/10.1515/9781400882427), *Harmonic Analysis in Phase Space*; [Bargmann 1961](https://doi.org/10.1002/cpa.3160140303), *On a Hilbert space of analytic functions and an associated integral transform. Part I*; [Prauzner-Bechcicki 2004](https://doi.org/10.1088/0305-4470/37/15/l04), *Two-mode squeezed vacuum state coupled to the common thermal reservoir*; [Anisimov, Raterman, Chiruvelli et al. 2010](https://doi.org/10.1103/physrevlett.104.103602), *Quantum Metrology with Two-Mode Squeezed Vacuum: Parity Detection Beats the Heisenberg Limit*


### Bosonic Weyl Unitary Operators, CCR, Difference Bounds, and Stone Generator

`PaperLib.Analysis.SymmetricFock.Weyl` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SymmetricFock/Weyl.lean) · 25 public theorems · 4 definitions · 958 lines

Unitary Weyl displacement operators `SymmetricFock.weylOp` on `SymFock H` characterized on coherent vectors by `W(f) expVec g = exp (-‖f‖² / 2 - ⟪f, g⟫) • expVec (g + f)`, together with:

- The projective Weyl canonical commutation relations `weylOp_comp_apply` and `weylOp_comp`, unitarity / inversion identities (`weylOp_zero`, `weylOp_symm`, `weylOp_adjoint`), and coherent state displacement (`weylOp_vacuum`, `weylOp_vacuum_eq_coherentState`);
- Strong continuity of one-parameter Weyl lines `continuous_weylOp_line`;
- Quantitative difference bound on $\mathcal{D}(N^{1/2})$: `‖(W(f) - 1) Ψ‖ ≤ ‖antiFieldOp f Ψ‖ ≤ 2 ‖f‖ ‖(N + 1)^{1/2} Ψ‖`;
- Stone generator differentiability `hasDerivAt_weylOp_line` and differentiable trajectory differentiability `hasDerivAt_weylOp_comp` on $\mathcal{D}(N^{1/2})$;
- Non-vacuity and non-commutativity witnesses on `H = ℂ`.

**Main declarations**

- `SymmetricFock.weylScalar`, `SymmetricFock.weylScalar_kernel_eq`, `SymmetricFock.weylCombo`, `SymmetricFock.norm_weylCombo_eq`, `SymmetricFock.denseRange_expCombo`
- `SymmetricFock.weylOp`, `SymmetricFock.weylOp_expVec`, `SymmetricFock.weylOp_zero`, `SymmetricFock.weylOp_comp_apply`, `SymmetricFock.weylOp_comp`, `SymmetricFock.weylOp_symm`, `SymmetricFock.weylOp_adjoint`, `SymmetricFock.weylOp_vacuum`, `SymmetricFock.weylOp_vacuum_eq_coherentState`, `SymmetricFock.continuous_weylOp_line`
- `SymmetricFock.norm_weylOp_sub_id_le`, `SymmetricFock.norm_weylOp_sub_id_le_shiftSqrt`, `SymmetricFock.hasDerivAt_weylOp_line_zero`, `SymmetricFock.hasDerivAt_weylOp_line`, `SymmetricFock.hasDerivAt_weylOp_comp`
- `SymmetricFock.nontrivial_symFock_complex`, `SymmetricFock.coherentState_one_ne_vacuum`, `SymmetricFock.weylOp_one_weylOp_I_ne_weylOp_I_weylOp_one`

**Literature-linked results**

- *theorem, close match* — Unitary Weyl displacement operators on coherent vectors, projective Weyl CCR group law, strong continuity, square-root number difference bounds, and Stone field-operator differentiability. (25 declarations; Hudson & Parthasarathy 1984; Cahill & Glauber 1969)

**Sources**: [Bratteli & Robinson 1997](https://doi.org/10.1007/978-3-662-03444-6), *Operator Algebras and Quantum Statistical Mechanics*; [Parthasarathy 1992](https://doi.org/10.1007/978-3-0348-0566-7), *An Introduction to Quantum Stochastic Calculus*; [Hudson & Parthasarathy 1984](https://doi.org/10.1007/bf01258530), *Quantum Ito's formula and stochastic evolutions*; [Cahill & Glauber 1969](https://doi.org/10.1103/physrev.177.1857), *Ordered Expansions in Boson Amplitude Operators*


### Weyl Conjugation, Domain Preservation, and $\mathrm{d}\Gamma(A)$ Shift Identities

`PaperLib.Analysis.SymmetricFock.WeylConjugation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SymmetricFock/WeylConjugation.lean) · 14 public theorems · 1 definitions · 1,485 lines

Domain preservation, exact Bogoliubov-Weyl conjugation formulas, and quadratic-form bounds for unbounded Fock-space operators conjugated by unitary Weyl operators `SymmetricFock.weylOp`:

- Preservation of $\mathcal{D}(N^{1/2})$ under `weylOp f` (`weylOp_mem_numberOpSqrt_domain`), with relative bounds `norm_numberOpSqrt_weylOp_le`, `norm_numberOpShiftSqrt_weylOp_le`, and the exact number-form shift `norm_sq_numberOpSqrt_weylOp`;
- Exact Bogoliubov-Weyl conjugation formulas for `annihilOp`, `createOp`, `fieldOp`, and `antiFieldOp` on $\mathcal{D}(N^{1/2})$;
- Preservation of $\mathcal{D}(\mathrm{d}\Gamma(A)^{1/2})$ under `weylOp f` for any self-adjoint nonnegative `A` and `f ∈ dom(A^{1/2})`, with the quadratic bound `‖(dGamma A)^{1/2} (W(f) Ψ)‖² ≤ 2 ‖(dGamma A)^{1/2} Ψ‖² + 2 ‖A^{1/2} f‖² ‖Ψ‖²` and the exact shift identity `‖(dGamma A)^{1/2} (W(f) Ψ)‖² = ‖(dGamma A)^{1/2} Ψ‖² + Re ⟪Ψ, φ(A f) Ψ⟫ + ‖A^{1/2} f‖² ‖Ψ‖²` for `f ∈ dom(A)` and `Ψ ∈ D(N^{1/2}) ∩ D((dGamma A)^{1/2})`.

**Main declarations**

- `SymmetricFock.weylOp_mem_numberOpSqrt_domain`, `SymmetricFock.norm_numberOpSqrt_weylOp_le`, `SymmetricFock.norm_numberOpShiftSqrt_weylOp_le`, `SymmetricFock.norm_sq_numberOpSqrt_weylOp`
- `SymmetricFock.weylOp_symm_annihilOp_weylOp`, `SymmetricFock.weylOp_symm_createOp_weylOp`, `SymmetricFock.weylOp_symm_fieldOp_weylOp`, `SymmetricFock.weylOp_symm_antiFieldOp_weylOp`
- `SymmetricFock.dGammaBounded_expVec`, `SymmetricFock.inner_expVec_dGammaBounded_expVec`
- `SymmetricFock.weylOp_mem_dGamma_rpow_half_domain_and_le`, `SymmetricFock.weylOp_mem_dGamma_rpow_half_domain`, `SymmetricFock.norm_sq_dGamma_rpow_half_weylOp_le`, `SymmetricFock.norm_sq_dGamma_rpow_half_weylOp`

**Literature-linked results**

- *theorem, close match* — Invariance of square-root number and differential second-quantization form domains under Weyl unitaries, exact affine field-shift conjugation, and energy-form shift identities. (14 declarations; Hudson & Parthasarathy 1984; Bruneau & Dereziński 2007)

**Sources**: [Bratteli & Robinson 1997](https://doi.org/10.1007/978-3-662-03444-6), *Operator Algebras and Quantum Statistical Mechanics*; [Dereziński & Gérard 2013](https://doi.org/10.1017/cbo9780511894541), *Mathematics of Quantization and Quantum Fields*; [Hudson & Parthasarathy 1984](https://doi.org/10.1007/bf01258530), *Quantum Ito's formula and stochastic evolutions*; [Bruneau & Dereziński 2007](https://doi.org/10.1063/1.2435597), *Bogoliubov Hamiltonians and one-parameter groups of Bogoliubov transformations*


### Glauber Schur Orthogonality and Weyl Inversion on Finite-Mode Symmetric Fock Spaces

`PaperLib.Analysis.SymmetricFock.WeylInversion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SymmetricFock/WeylInversion.lean) · 6 public theorems · 2 definitions · 550 lines

Complex Gaussian integrals with holomorphic and antiholomorphic linear couplings on `EuclideanSpace ℂ (Fin n)`, Glauber coherent-state Schur orthogonality, strong vector-valued Weyl rank-one inversion, scalar Weyl inversion, and injectivity of the quantum characteristic function `SymmetricFock.quantumCharFun` on trace-class operators on `SymFock (EuclideanSpace ℂ (Fin n))`.

**Main declarations**

- `SymmetricFock.integral_euclidComplex_gaussian_linear`, `SymmetricFock.integrable_exp_neg_mul_norm_sq_add`
- `SymmetricFock.integral_conj_inner_weylOp_mul_inner_weylOp`
- `SymmetricFock.strongIntegral_weylOp_eq_rankOne_expVec`
- `SymmetricFock.integral_conj_inner_weylOp_mul_quantumCharFun`
- `SymmetricFock.eq_of_quantumCharFun_eq`

**Literature-linked results**

- *theorem, exact match* — Complex Gaussian linear-coupling integrals, Schur orthogonality of Weyl matrix elements, strong rank-one Weyl inversion, and injectivity of the quantum characteristic function on trace-class operators. (6 declarations; Cahill & Glauber 1969; Cushen & Hudson 1971)

**Sources**: [Holevo 2011](https://doi.org/10.1007/978-88-7642-378-9), *Probabilistic and Statistical Aspects of Quantum Theory*; [Folland 1989](https://doi.org/10.1515/9781400882427), *Harmonic Analysis in Phase Space*; [Cahill & Glauber 1969](https://doi.org/10.1103/physrev.177.1857), *Ordered Expansions in Boson Amplitude Operators*; [Cushen & Hudson 1971](https://doi.org/10.1017/s0021900200035555), *A quantum-mechanical central limit theorem*


### Weyl-Contraction Kernels and Multi-Mode Fock Product Factorization

`PaperLib.Analysis.SymmetricFock.WeylKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SymmetricFock/WeylKernel.lean) · 14 public theorems · 11 definitions · 1,228 lines

Single-mode Weyl-contraction kernels and multi-mode exponential-vector product factorization on $\Gamma_{\mathrm{sym}}(\mathbb{C}^k)$:

1. **Single-mode Weyl-contraction kernel**: exponential-vector matrix element of $D_a W(\gamma_1) D_b W(\gamma_2)$ on $\Gamma_{\mathrm{sym}}(\mathbb{C})$, its diagonal Fock matrix element $\langle |m\rangle_1, D_a W(\gamma_1) D_b W(\gamma_2) |m\rangle_1 \rangle = e^A \sum_{r=0}^m \binom{m}{r} \frac{(B C)^r}{r!} (a b)^{m-r}$, and exact absolute trace sum $e^A (1 - a b)^{-1} \exp(B C / (1 - a b))$ for $\|a b\| < 1$.
2. **Multi-mode Fock product factorization**: extracting product Fock matrix elements $\langle |n\rangle, T |m\rangle \rangle = \prod_{j=0}^{k-1} \langle |n_j\rangle_1, T_j |m_j\rangle_1 \rangle$ and product trace sums from factored real exponential-vector kernels $\langle \varepsilon(s), T \varepsilon(t) \rangle$.

**Main declarations**

- `SymmetricFock.singleModeVec`, `SymmetricFock.singleModeKet`, `SymmetricFock.norm_sq_singleModeVec`, `SymmetricFock.singleModeVec_add`, `SymmetricFock.singleModeVec_sub`, `SymmetricFock.singleModeVec_neg`, `SymmetricFock.singleModeVec_smul`, `SymmetricFock.inner_singleModeVec`: single-mode coherent-amplitude vectors and Fock number states.
- `SymmetricFock.singleContraction`: diagonal Fock contraction $D_a |m\rangle_1 = a^m |m\rangle_1$ for $\|a\| \le 1$.
- `SymmetricFock.inner_expVec_singleContraction_weyl_kernel`, `SymmetricFock.inner_singleModeKet_kernel`, `SymmetricFock.hasSum_inner_singleModeKet_kernel`: single-mode Weyl-contraction kernel, Fock diagonal matrix element, and trace sum.
- `SymmetricFock.realModeVec`, `SymmetricFock.realModeVec_ofLp`, `SymmetricFock.eq_prod_inner_fockOccupationBasis_of_expVec`, `SymmetricFock.hasSum_fockOccupationBasis_prod_of_expVec`: real-coordinate mode embedding, multi-mode Fock matrix-element factorization, and product trace summation.

**Literature-linked results**

- *theorem, close match* — Single-mode Weyl-contraction coherent kernels, diagonal Fock matrix elements and geometric-exponential trace sums, and multi-mode product factorization across occupation bases. (14 declarations; Cahill & Glauber 1969; Bargmann 1961)

**Sources**: [Holevo 2011](https://doi.org/10.1007/978-88-7642-378-9), *Probabilistic and Statistical Aspects of Quantum Theory*; [Perelomov 1986](https://doi.org/10.1007/978-3-642-61629-7), *Generalized Coherent States and Their Applications*; [Cahill & Glauber 1969](https://doi.org/10.1103/physrev.177.1857), *Ordered Expansions in Boson Amplitude Operators*; [Bargmann 1961](https://doi.org/10.1002/cpa.3160140303), *On a Hilbert space of analytic functions and an associated integral transform. Part I*


