# Magnetic Schrodinger

Area `PaperLib.Analysis.MagneticSchrodinger` of DeepMind's PaperLib: 12 modules, 643 public theorems, 161 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ComplexSobolev` | 76 | Complex Sobolev Spaces and Magnetic Quadratic Forms |
| `CovariantCalculus` | 27 | Abelian Covariant Derivative Calculus, Curvature Commutators, and Distributional Diamagnetism |
| `Diamagnetic` | 18 | Diamagnetic Inequality, Radial-Orthogonality Rigidity, and Confined Compactness |
| `FormOperator` | 64 | Kato Closed-Form Operators, Semigroups, Rayleigh–Ritz Ground States, and Spectral Bridges |
| `HarmonicOscillator` | 41 | Quantum Harmonic Oscillator Form, Factorization Identity, and Ground-State Uniqueness |
| `LaptevWeidl` | 11 | Laptev–Weidl Magnetic Hardy Inequalities and Sharpness Witnesses |
| `MagneticLattice` | 61 | Planar Magnetic Lattices, Automorphy Cocycles, and Lowest Landau Level Theta Functions |
| `MagneticW1p` | 104 | General-`p` Magnetic Sobolev Spaces `W^{1,p}_{0,A}(\Omega)` |
| `PlanarCalculus` | 97 | Planar Symplectic Vector Calculus and Magnetic Covariant Operators |
| `PolarMagnetic` | 20 | Polar Magnetic Energy Identities and Aharonov–Bohm Hardy Inequality |
| `RadialLaguerre` | 24 | Generalized Laguerre Radial Hilbert Basis and Sturm–Liouville ODE |
| `TransverseGauge` | 100 | Planar Transverse Gauge, Magnetic Flux, and Angular Spectral Decomposition |

### Complex Sobolev Spaces and Magnetic Quadratic Forms

`PaperLib.Analysis.MagneticSchrodinger.ComplexSobolev` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MagneticSchrodinger/ComplexSobolev.lean) · 76 public theorems · 21 definitions · 833 lines

Constructs the complex Hilbert Sobolev space `ComplexW12 μ Ω` on `WithLp 2 (W1p μ Ω 2 × W1p μ Ω 2)`, its real/imaginary projections, weak gradients, injective contractive `L²` embedding, test-function density on `Ω = ⊤`, and the magnetic gradient and quadratic form `(∇ - i A) u` for a real vector potential `A : E → E` with boundedness and Gårding coercivity estimates.

**Main declarations**

- `MagneticSchrodinger.ComplexW12`: complex Sobolev space on `WithLp 2 (W1p μ Ω 2 × W1p μ Ω 2)`, with `NormedAddCommGroup`, `InnerProductSpace ℂ`, `CompleteSpace`, `SeparableSpace`, projections `re`, `im`, `rePart`, `imPart`, `reGrad`, `imGrad`, real embedding `ofRealW1p`, injective contractive `toLp`, test-function embeddings `ofTestFunction`, `ofComplexTestFunction`, `ofContDiffCompactSupport`, and density on `Ω = ⊤`.
- `MagneticSchrodinger.magGradRe`, `MagneticSchrodinger.magGradIm`, `MagneticSchrodinger.magneticGradNormSq`, `MagneticSchrodinger.magneticGradInner`, `MagneticSchrodinger.magneticEnergy`, `MagneticSchrodinger.magneticForm`: magnetic gradient forms, boundedness (`magneticEnergy_le_of_bounded`, `norm_magneticForm_le_of_bounded`), and Gårding coercivity (`garding_magneticEnergy_of_bounded`) for bounded measurable potentials.
- `MagneticSchrodinger.exists_nonzero_complexW12_plane`: non-vacuity witness and `Nontrivial` instance on `ℝ²`.

**Literature-linked results**

- *theorem, close match* — Proves Hilbert completeness, separability, whole-space smooth compactly supported density, form boundedness, and Garding coercivity for bounded measurable vector potentials. (76 declarations; Avron, Herbst & Simon 1978; Shubin 2001)

**Sources**: [Lieb & Loss 2001](https://doi.org/10.1090/gsm/014), *Analysis*; [Fournais & Helffer 2010](https://doi.org/10.1007/978-0-8176-4797-1), *Spectral Methods in Surface Superconductivity*; [Avron, Herbst & Simon 1978](https://doi.org/10.1215/s0012-7094-78-04540-4), *Schrödinger operators with magnetic fields. I. general interactions*; [Shubin 2001](https://doi.org/10.1006/jfan.2001.3778), *Essential Self-Adjointness for Semi-bounded Magnetic Schrödinger Operators on Non-compact Manifolds*


### Abelian Covariant Derivative Calculus, Curvature Commutators, and Distributional Diamagnetism

`PaperLib.Analysis.MagneticSchrodinger.CovariantCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MagneticSchrodinger/CovariantCalculus.lean) · 27 public theorems · 4 definitions · 888 lines

Develops the differential and distributional calculus of abelian $U(1)$ connections $A \colon \mathbb{R}^d \to \mathbb{R}^d$ acting on complex scalar fields $\Phi \colon \mathbb{R}^d \to \mathbb{C}$ via the covariant directional derivatives $\mathbf{D}_a \Phi = \partial_a \Phi - i A_a \Phi$:

1. **Covariant derivatives and magnetic curvature**: coordinate covariant derivatives `MagneticSchrodinger.covariantCoordDeriv`, exact curvature two-form components `MagneticSchrodinger.magneticCurvature` ($F_{ab} = \partial_a A_b - \partial_b A_a$), and exact $U(1)$ gauge covariance under $(A, \Phi) \mapsto (A + \nabla \chi, e^{i \chi} \Phi)$.
2. **Curvature, Bianchi, and covariant Laplacian commutator identities**: proves $[\mathbf{D}_a, \mathbf{D}_b]\Phi = -i F_{ab} \Phi$, the Bianchi identity $\partial_a F_{bc} = \partial_b F_{ac} - \partial_c F_{ab}$, and the covariant Laplacian commutator identity $[\mathbf{D}_a, \sum_{j \in S} \mathbf{D}_j \mathbf{D}_j]\Phi = \sum_{j \in S} (-2i F_{aj} \mathbf{D}_j \Phi - i (\partial_j F_{aj}) \Phi)$ over any index finset $S \subseteq \mathrm{Fin}\,d$ (covering both full Euclidean Laplacians and spatial Laplacians on spacetime $\mathbb{R} \times \mathbb{R}^n$).
3. **Covariant Hermitian product rule and modulus-squared derivatives**: proves $\partial_a (\overline{\Phi} \Psi) = \overline{\mathbf{D}_a \Phi} \Psi + \overline{\Phi} \mathbf{D}_a \Psi$ and the first and second derivatives of $\lVert \Phi \rVert^2$.
4. **Pointwise, regularized, and distributional diamagnetic inequalities**: proves $\lvert \partial_a \lVert \Phi \rVert \rvert \le \lVert \mathbf{D}_a \Phi \rVert$ away from zeros, the global smooth bound for $\sqrt{\lVert \Phi \rVert^2 + \varepsilon^2}$, and the distributional pairing inequality against non-negative test functions $\eta \in \mathcal{D}(\mathbb{R}^d; \mathbb{R})$.

**Main declarations**

- `MagneticSchrodinger.covariantCoordDeriv`, `MagneticSchrodinger.covariantCoordDeriv_def`, `MagneticSchrodinger.covariantCoordDeriv_gaugeTransform`.
- `MagneticSchrodinger.magneticCurvature`, `MagneticSchrodinger.magneticCurvature_def`, `MagneticSchrodinger.magneticCurvature_gaugeTransform`, `MagneticSchrodinger.covariant_commutator_eq`, `MagneticSchrodinger.magneticCurvature_bianchi`.
- `MagneticSchrodinger.covariantLaplacianOn`, `MagneticSchrodinger.covariant_sq_commutator`, `MagneticSchrodinger.covariant_laplacian_commutator`.
- `MagneticSchrodinger.covariant_mul_conj_deriv`, `MagneticSchrodinger.covariant_norm_sq_deriv`, `MagneticSchrodinger.covariant_norm_sq_second_deriv`.
- `MagneticSchrodinger.abs_lineDeriv_norm_le_covariantCoordDeriv`, `MagneticSchrodinger.abs_lineDeriv_sqrt_norm_sq_add_le`, `MagneticSchrodinger.diamagnetic_testFunction_le`, `MagneticSchrodinger.exists_noncommuting_covariantCoordDeriv_plane`.

**Literature-linked results**

- *theorem, close match* — Proves U(1) gauge covariance, curvature commutator and Bianchi identities, covariant Laplacian commutators, and pointwise, epsilon-regularized, and distributional diamagnetic inequalities. (27 declarations; Avron, Herbst & Simon 1978; Shubin 2001)

**Sources**: [Lieb & Loss 2001](https://doi.org/10.1090/gsm/014), *Analysis*; [Cycon, Froese, Kirsch & Simon 1987](https://doi.org/10.1007/978-3-540-77522-5), *Schrödinger Operators*; [Avron, Herbst & Simon 1978](https://doi.org/10.1215/s0012-7094-78-04540-4), *Schrödinger operators with magnetic fields. I. general interactions*; [Shubin 2001](https://doi.org/10.1006/jfan.2001.3778), *Essential Self-Adjointness for Semi-bounded Magnetic Schrödinger Operators on Non-compact Manifolds*


### Diamagnetic Inequality, Radial-Orthogonality Rigidity, and Confined Compactness

`PaperLib.Analysis.MagneticSchrodinger.Diamagnetic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MagneticSchrodinger/Diamagnetic.lean) · 18 public theorems · 12 definitions · 1,222 lines

Establishes weak differentiability of the modulus `|u|` for `u : ComplexW12 μ ⊤`, the pointwise and integrated diamagnetic inequalities with phase-factorization rigidity under radial orthogonality `⟪x, A x⟫_ℝ = 0`, and the confined Hilbert Sobolev space `ConfinedW12 E = W^{1,2}(E; ℂ) ∩ L²(E, ‖x‖² dx; ℂ)` with its compact dense `L²` embedding.

**Main declarations**

- `MagneticSchrodinger.absW12`, `MagneticSchrodinger.W1p_value_absW12_ae`, `MagneticSchrodinger.diamagnetic_ae`, `MagneticSchrodinger.diamagnetic_integral`, `MagneticSchrodinger.eq_zero_of_diamagnetic_eq_of_radial_orth`: modulus in `W^{1,2}`, pointwise and integrated diamagnetic inequalities, and phase-factorization rigidity under radial orthogonality `⟪x, A x⟫_ℝ = 0`.
- `MagneticSchrodinger.confinedW12Submodule`, `MagneticSchrodinger.ConfinedW12`, `MagneticSchrodinger.ConfinedW12.toComplexW12`, `MagneticSchrodinger.ConfinedW12.weightMul`, `MagneticSchrodinger.ConfinedW12.toLp`, `MagneticSchrodinger.ConfinedW12.ofTestFunction`, `MagneticSchrodinger.ConfinedW12.denseRange_toLp`, `MagneticSchrodinger.ConfinedW12.isCompactOperator_toLp`: confined Sobolev space and compactness of its dense `L²` embedding.
- `MagneticSchrodinger.exists_nonzero_confinedW12_plane`, `MagneticSchrodinger.exists_not_mem_confinedW12Submodule_plane`: positive and negative non-vacuity witnesses on `ℝ²`.

**Literature-linked results**

- *theorem, close match* — Proves pointwise and integrated W1,2 diamagnetic inequalities, vanishing rigidity under radial orthogonality of the vector potential, and dense compact L2 embedding of the confined Sobolev space. (18 declarations; Avron, Herbst & Simon 1978; Laptev & Weidl 1999)

**Sources**: [Lieb & Loss 2001](https://doi.org/10.1090/gsm/014), *Analysis*; [Fournais & Helffer 2010](https://doi.org/10.1007/978-0-8176-4797-1), *Spectral Methods in Surface Superconductivity*; [Avron, Herbst & Simon 1978](https://doi.org/10.1215/s0012-7094-78-04540-4), *Schrödinger operators with magnetic fields. I. general interactions*; [Laptev & Weidl 1999](https://doi.org/10.1007/978-3-0348-8745-8_28), *Hardy inequalities for magnetic Dirichlet forms*


### Kato Closed-Form Operators, Semigroups, Rayleigh–Ritz Ground States, and Spectral Bridges

`PaperLib.Analysis.MagneticSchrodinger.FormOperator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MagneticSchrodinger/FormOperator.lean) · 64 public theorems · 13 definitions · 1,346 lines

Flags: 1 formalization caveat

Abstract Hilbert-space theory for a closed nonnegative Hermitian sesquilinear form `q : V →L⋆[ℂ] V →L[ℂ] ℂ` with continuous injective dense-range embedding `ι : V →L[ℂ] H`:

1. **Kato First Representation Theorem**: `formOperator`, `formInvV`, `formInv`, `formResolventV`, `formResolvent`, `isSelfAdjoint_formOperator`, `dense_formOperator_domain`.
2. **Contraction Semigroup via Lumer–Phillips**: `formSemigroup : ℝ≥0 → H →L[ℂ] H` generated by `-formOperator`, orbit derivatives, weak parabolic equation, and energy dissipation.
3. **Compact Resolvent & Rayleigh–Ritz Ground State**: `isCompactOperator_formInv`, `hasCompactResolvent_formOperator`, `formGroundState`, `norm_formInv_eq_inv_formGroundState`, and `exists_formGroundState_eigenfunction`.
4. **Strong-to-Norm Resolvent & Ground-State Convergence**: `tendsto_norm_sub_of_strong_tendsto_of_compact_factor`, `tendsto_formGroundState_of_strong_resolvent`.
5. **Hilbert-Basis Spectrum Bridge**: `norm_eq_inv_iInf_of_hilbertBasis`, `spectrum_eq_range_of_hilbertBasis`, `spectrum_formOperator_eq_range`.
6. **Non-vacuity witness** on `EuclideanSpace ℂ (Fin 2)`.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_map_ne_zero_of_denseRange`, `shiftedForm`, `shiftedForm_def`, `shiftedForm_apply`, `shiftedForm_herm`, `isSesqCoercive_shiftedForm`, `formOperatorDomain`, `formOperator`, `mem_formOperator_domain_iff`, `exists_preimage_formOperator`, `formOperator_apply_eq`, `inner_formOperator_apply`, `formOperator_isFormalAdjoint`, `formOperator_hasLowerBound`, `formOperator_nonneg`, `formInvV`, `formInv`, `formInvV_def`, `formInv_def`, `formInv_apply`, `apply_formInvV`, `norm_formInvV_le`, `inner_formInv_eq`, `formInv_isSymmetric`, `formInv_isPositive`, `norm_formInv_le`, `formInv_mem_domain`, `formOperator_formInv`, `formInv_formOperator`, `formResolventV`, `formResolvent`, `formResolvent_def`, `apply_formResolventV`, `formResolvent_isPositive`, `norm_formResolvent_le`, `formResolvent_mem_domain`, `formOperator_formResolvent`, `formResolvent_formOperator`, `isResolventAt_neg_formResolvent`, `formInv_isSelfAdjoint` …

**Literature-linked results**

- *theorem, close match* — Proves self-adjointness and domain density of the form operator, parabolic energy dissipation, compact resolvent and ground-state eigenfunction attainment under compact form embedding, and ground-state continuity under strong resolvent convergence. (64 declarations; Avron, Herbst & Simon 1978; Shubin 2001)

**Sources**: [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Fournais & Helffer 2010](https://doi.org/10.1007/978-0-8176-4797-1), *Spectral Methods in Surface Superconductivity*; [Avron, Herbst & Simon 1978](https://doi.org/10.1215/s0012-7094-78-04540-4), *Schrödinger operators with magnetic fields. I. general interactions*; [Shubin 2001](https://doi.org/10.1006/jfan.2001.3778), *Essential Self-Adjointness for Semi-bounded Magnetic Schrödinger Operators on Non-compact Manifolds*


### Quantum Harmonic Oscillator Form, Factorization Identity, and Ground-State Uniqueness

`PaperLib.Analysis.MagneticSchrodinger.HarmonicOscillator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MagneticSchrodinger/HarmonicOscillator.lean) · 41 public theorems · 9 definitions · 1,436 lines

Develops the confined sesquilinear and quadratic forms of the quantum harmonic oscillator `-\Delta + \frac{1}{16} ‖y‖^2` on `ConfinedW12 (EuclideanSpace ℝ (Fin 2))` (together with general finite-dimensional building blocks on `ConfinedW12 E`), proves the exact completion-of-the- square (Bogomol'nyi / creation-annihilation) factorization identity, deduces the sharp spectral lower bound `≥ 1/2` and its diamagnetic extension to bounded magnetic potentials, constructs the Gaussian ground state `y ↦ exp (-‖y‖^2 / 8)`, characterizes equality `= 1/2` uniquely up to a complex (or positive real) scalar, and connects the form to its self-adjoint Kato `formOperator`.

**Main declarations**

- `MagneticSchrodinger.inner_complexW12_sub_toLp`, `MagneticSchrodinger.norm_complexW12_sq_eq_toLp_add_magneticEnergy_zero`: `ComplexW12` inner product and squared-norm decomposition into `L²` and `magneticEnergy 0`.
- `MagneticSchrodinger.absConfinedW12`: confined modulus `v ↦ |v|` on `ConfinedW12 E`.
- `MagneticSchrodinger.harmonicOscillatorForm`, `MagneticSchrodinger.harmonicOscillatorEnergy`, `MagneticSchrodinger.harmonicOscillatorEnergy_sub_half_eq_integral`: planar harmonic oscillator form, energy, and completion-of-the-square factorization identity.
- `MagneticSchrodinger.half_mul_norm_sq_le_harmonicOscillatorEnergy`, `MagneticSchrodinger.half_mul_norm_sq_le_magneticEnergy_add_potential`: sharp `≥ 1/2` lower bound and diamagnetic extension to bounded measurable magnetic potentials.
- `MagneticSchrodinger.harmonicOscillatorGroundState`, `MagneticSchrodinger.harmonicOscillatorEnergy_eq_half_iff`, `MagneticSchrodinger.exists_pos_eq_smul_groundState_of_energy_eq_half`: Gaussian ground state and minimizer uniqueness.
- `MagneticSchrodinger.harmonicOscillatorOperator`, `MagneticSchrodinger.isSelfAdjoint_harmonicOscillatorOperator`, `MagneticSchrodinger.hasCompactResolvent_harmonicOscillatorOperator`, `MagneticSchrodinger.formGroundState_harmonicOscillatorForm`: Kato form operator and ground-state energy `1/2`.

**Literature-linked results**

- *theorem, close match* — Proves completion-of-the-square Bogomol'nyi factorization, the sharp 1/2 spectral lower bound and its diamagnetic magnetic extension, uniqueness of the Gaussian ground state up to scalar multiples, and compact resolvent. (41 declarations; Avron, Herbst & Simon 1978; Aharonov & Casher 1979)

**Sources**: [Fournais & Helffer 2010](https://doi.org/10.1007/978-0-8176-4797-1), *Spectral Methods in Surface Superconductivity*; [Teschl 2009](https://doi.org/10.1090/gsm/099), *Mathematical Methods in Quantum Mechanics*; [Avron, Herbst & Simon 1978](https://doi.org/10.1215/s0012-7094-78-04540-4), *Schrödinger operators with magnetic fields. I. general interactions*; [Aharonov & Casher 1979](https://doi.org/10.1103/physreva.19.2461), *Ground state of a spin-1/2 charged particle in a two-dimensional magnetic field*


### Laptev–Weidl Magnetic Hardy Inequalities and Sharpness Witnesses

`PaperLib.Analysis.MagneticSchrodinger.LaptevWeidl` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MagneticSchrodinger/LaptevWeidl.lean) · 11 public theorems · 3 definitions · 1,032 lines

Proves the planar Laptev–Weidl magnetic Hardy inequality and its uniform self-similarly rescaled counterpart on `ComplexW12 volume ⊤` for compactly supported continuous magnetic fields with non-integer total flux (`0 < fluxDist B`), together with concrete positive (`radialTentField`) and negative (`B = 0`) sharpness witnesses.

**Main declarations**

- `MagneticSchrodinger.laptevWeidlConst`, `MagneticSchrodinger.laptevWeidlConst_def`, `MagneticSchrodinger.laptevWeidlConst_pos`: explicit positive constant `((fluxDist B)⁻¹² + 8 R² / (3 fluxDist B²) + 4 R²)⁻¹` when `B` vanishes outside radius `R > 0`.
- `MagneticSchrodinger.laptevWeidl_hardy_ofContDiffCompactSupport`: explicit-constant Laptev–Weidl magnetic Hardy inequality on `C¹_c(ℝ²; ℂ)`.
- `MagneticSchrodinger.laptevWeidl_hardy`, `MagneticSchrodinger.exists_laptevWeidl_hardy`: explicit-constant and existential Laptev–Weidl magnetic Hardy inequalities on all of `ComplexW12 volume ⊤` by test-function density.
- `MagneticSchrodinger.rescaled_laptevWeidl_hardy`, `MagneticSchrodinger.exists_rescaled_laptevWeidl_hardy`: uniform-in-`s` self-similarly rescaled Laptev–Weidl magnetic Hardy inequality with weight `(exp (-s) + ‖y‖²)⁻¹`.
- `MagneticSchrodinger.exists_laptevWeidl_hardy_radialTentField`, `MagneticSchrodinger.exists_rescaled_laptevWeidl_hardy_radialTentField`: positive non-vacuity witnesses for `radialTentField` (`fluxDist = 1 / 6 > 0`) with explicit constant `1 / 136`.
- `MagneticSchrodinger.not_laptevWeidl_hardy_zero`, `MagneticSchrodinger.not_laptevWeidl_hardy_transversePotential_zero`: sharpness / criticality refutation showing that no positive Hardy constant exists when `B = 0` (`fluxDist 0 = 0`).

**Literature-linked results**

- *theorem, close match* — Proves the planar Laptev-Weidl magnetic Hardy inequality and its self-similarly rescaled counterpart on W1,2(R^2) for non-integer magnetic flux, together with radial-tent positive witnesses and zero-field criticality refutation. (11 declarations; Laptev & Weidl 1999; Balinsky, Laptev & Sobolev 2004; Avron, Herbst & Simon 1978)

**Sources**: [Fournais & Helffer 2010](https://doi.org/10.1007/978-0-8176-4797-1), *Spectral Methods in Surface Superconductivity*; [Lieb & Loss 2001](https://doi.org/10.1090/gsm/014), *Analysis*; [Laptev & Weidl 1999](https://doi.org/10.1007/978-3-0348-8745-8_28), *Hardy inequalities for magnetic Dirichlet forms*; [Balinsky, Laptev & Sobolev 2004](https://doi.org/10.1023/b:joss.0000037228.35518.ca), *Generalized Hardy Inequality for the Magnetic Dirichlet Forms*; [Avron, Herbst & Simon 1978](https://doi.org/10.1215/s0012-7094-78-04540-4), *Schrödinger operators with magnetic fields. I. general interactions*


### Planar Magnetic Lattices, Automorphy Cocycles, and Lowest Landau Level Theta Functions

`PaperLib.Analysis.MagneticSchrodinger.MagneticLattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MagneticSchrodinger/MagneticLattice.lean) · 61 public theorems · 23 definitions · 930 lines

Develops planar lattice shape parameterizations on `UpperHalfPlane`, magnetic automorphy cocycles with Chern-number flux quantization, magnetic-translation covariance of covariant derivatives, and lowest Landau level Jacobi theta functions on `EuclideanSpace ℝ (Fin 2)`. All results are proved under standard Lean axioms.

**Main declarations**

- `MagneticSchrodinger.latticeShapeMatrix`, `MagneticSchrodinger.latticeShapeMatrixInv`, `MagneticSchrodinger.latticeShapeLinearMap`, `MagneticSchrodinger.latticeShapeEquiv`, `MagneticSchrodinger.latticeShapePullback`: unimodular shape map `m_τ`, Lebesgue measure preservation, and exact chain-rule identities for `partialDeriv`.
- `MagneticSchrodinger.latticeBasis`, `MagneticSchrodinger.rescaledLatticeBasis`, `MagneticSchrodinger.planarLattice`, `MagneticSchrodinger.fundamentalParallelogram`, `MagneticSchrodinger.hexagonalShape`, `MagneticSchrodinger.squareShape`: planar lattice bases, covolume identities, lattice subgroups, fundamental parallelograms, and modular shapes.
- `MagneticSchrodinger.IsAutomorphyExponent`, `MagneticSchrodinger.cocycleChern`, `MagneticSchrodinger.IsMagneticPhaseOffset`, `MagneticSchrodinger.magneticCocycle`, `MagneticSchrodinger.canonicalMagneticPhaseOffset`: automorphy cocycles, integer Chern numbers, and canonical phase offsets under flux quantization.
- `MagneticSchrodinger.IsLatticePeriodic`, `MagneticSchrodinger.IsMagneticEquivariant`, `MagneticSchrodinger.IsLandauPotentialEquivariant`, `MagneticSchrodinger.lowestLandauGaussian`, `MagneticSchrodinger.lowestLandauTheta`: magnetic equivariance, covariance of `magDeriv`/`magDbar`, Gaussian intertwining, and evenness, annihilation, and magnetic equivariance of `lowestLandauTheta`.

**Literature-linked results**

- *theorem, close match* — Establishes measure preservation of lattice shape maps, integer Chern-number flux quantization, covariance of magnetic derivatives under magnetic translations, and holomorphic lowest Landau level annihilation of magnetic theta functions. (61 declarations; Zak 1964; Aharonov & Casher 1979; Avron, Herbst & Simon 1978)

**Sources**: [Fournais & Helffer 2010](https://doi.org/10.1007/978-0-8176-4797-1), *Spectral Methods in Surface Superconductivity*; [Cycon, Froese, Kirsch & Simon 1987](https://doi.org/10.1007/978-3-540-77522-5), *Schrödinger Operators*; [Zak 1964](https://doi.org/10.1103/physrev.134.a1602), *Magnetic Translation Group*; [Aharonov & Casher 1979](https://doi.org/10.1103/physreva.19.2461), *Ground state of a spin-1/2 charged particle in a two-dimensional magnetic field*; [Avron, Herbst & Simon 1978](https://doi.org/10.1215/s0012-7094-78-04540-4), *Schrödinger operators with magnetic fields. I. general interactions*


### General-`p` Magnetic Sobolev Spaces `W^{1,p}_{0,A}(\Omega)`

`PaperLib.Analysis.MagneticSchrodinger.MagneticW1p` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MagneticSchrodinger/MagneticW1p.lean) · 104 public theorems · 30 definitions · 1,492 lines

Develops complexified vector spaces `ComplexVec E`, the classical magnetic gradient `(∇ + i A) u`, the ambient `L^p` magnetic jet space `MagneticJetLp μ Ω p`, and the zero-boundary magnetic Sobolev space `MagneticW1p0 μ Ω A p` (`W^{1,p}_{0,A}(Ω)`) for all `1 ≤ p ≤ ∞`, together with its canonical test-pair and `C¹_c` embeddings (`ofTestPair`, `ofTestPairOfContinuousOn`, `ofContDiffCompactSupport`).

**Main declarations**

- `MagneticSchrodinger.ComplexVec`, `MagneticSchrodinger.magneticClassicalGrad`, `MagneticSchrodinger.magneticClassicalGrad_phaseShift`: complexified tangent-vector fiber `E ⊕ i E` and classical magnetic gradient `(∇ + i A) f`.
- `MagneticSchrodinger.MagneticJetLp`, `MagneticSchrodinger.magneticTestJetSubmodule`, `MagneticSchrodinger.magneticW1p0Submodule`, `MagneticSchrodinger.MagneticW1p0`: general-`p` zero-boundary magnetic Sobolev space defined as the closure of complex test jets.
- `MagneticSchrodinger.MagneticW1p0.ofTestPair`, `MagneticSchrodinger.MagneticW1p0.ofTestPairOfContinuousOn`, `MagneticSchrodinger.MagneticW1p0.ofContDiffCompactSupport`: embeddings from complex test-function pairs and compactly supported `C¹` functions.

**Literature-linked results**

- *theorem, close match* — Establishes isometric real-pair equivalences, U(1) phase-shift covariance of classical magnetic gradients, Banach completeness of magnetic jet closures, and canonical C1 compact-support embeddings. (104 declarations; Avron, Herbst & Simon 1978; Shubin 2001)

**Sources**: [Lieb & Loss 2001](https://doi.org/10.1090/gsm/014), *Analysis*; [Leoni 2017](https://doi.org/10.1090/gsm/181), *A First Course in Sobolev Spaces*; [Avron, Herbst & Simon 1978](https://doi.org/10.1215/s0012-7094-78-04540-4), *Schrödinger operators with magnetic fields. I. general interactions*; [Shubin 2001](https://doi.org/10.1006/jfan.2001.3778), *Essential Self-Adjointness for Semi-bounded Magnetic Schrödinger Operators on Non-compact Manifolds*


### Planar Symplectic Vector Calculus and Magnetic Covariant Operators

`PaperLib.Analysis.MagneticSchrodinger.PlanarCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MagneticSchrodinger/PlanarCalculus.lean) · 97 public theorems · 20 definitions · 1,020 lines

Develops planar (two-dimensional) symplectic algebra, coordinate partial derivatives, classical vector calculus identities, and magnetic covariant differential operators on `EuclideanSpace ℝ (Fin 2)`, together with the symmetric-gauge Landau vector potential. All results are proved under standard Lean axioms.

**Main declarations**

- `MagneticSchrodinger.symplecticJ`, `MagneticSchrodinger.symplecticJVec`, `MagneticSchrodinger.symplecticJComplex`, `MagneticSchrodinger.cross2D`, `MagneticSchrodinger.chiralVec`: standard planar symplectic matrix, quarter-turn action on vectors, two-dimensional cross product, chiral eigenvectors of `i J`, and algebraic identities (`symplecticJ_mul_symplecticJ`, `symplecticJ_transpose`, `symplecticJ_det`, `isHermitian_I_smul_symplecticJ`, `cross2D_eq_dot_symplecticJVec`, `I_smul_symplecticJVec_chiralVec`).
- `MagneticSchrodinger.partialDeriv`, `MagneticSchrodinger.grad2D`, `MagneticSchrodinger.div2D`, `MagneticSchrodinger.curl2D`, `MagneticSchrodinger.curlAdj2D`, `MagneticSchrodinger.laplacian2D`: coordinate partial derivatives and planar differential operators on `EuclideanSpace ℝ (Fin 2)`, with Schwarz symmetry (`partialDeriv_comm`) and the four second-order vector calculus identities (`curl2D_grad2D_eq_zero`, `div2D_curlAdj2D_eq_zero`, `curl2D_curlAdj2D_eq_neg_laplacian2D`, `curlAdj2D_curl2D_sub_grad2D_div2D`, `curlAdj2D_curl2D_eq_neg_laplacian2D_of_div_zero`).
- `MagneticSchrodinger.magDeriv`, `MagneticSchrodinger.magCurl`, `MagneticSchrodinger.magCurlAdj`, `MagneticSchrodinger.magDiv`, `MagneticSchrodinger.magLaplacian`, `MagneticSchrodinger.magDbar`, `MagneticSchrodinger.magDel`: magnetic covariant differential operators, commutator identity (`magDeriv_commutator`), Lichnerowicz/Landau factorization (`neg_magLaplacian_eq_magDel_magDbar`), chiral curl identity (`magCurl_chiral`), potential shift formula (`magCurl_add_potential`), and gauge covariance (`magDeriv_gauge_covariant`).
- `MagneticSchrodinger.landauPotential`: symmetric-gauge constant magnetic field potential `a^b(x) = (b / 2)(-x₁, x₀)`, with smoothness (`contDiff_landauPotential`), curl and divergence (`curl2D_landauPotential`, `div2D_landauPotential`), and Landau creation-annihilation identity (`neg_magLaplacian_landauPotential_sub`).

**Literature-linked results**

- *theorem, close match* — Proves planar vector-calculus identities, magnetic commutator formulas, the Aharonov-Casher/Landau factorization of the magnetic Laplacian via chiral operators, and gauge covariance. (97 declarations; Aharonov & Casher 1979; Avron, Herbst & Simon 1978)

**Sources**: [Fournais & Helffer 2010](https://doi.org/10.1007/978-0-8176-4797-1), *Spectral Methods in Surface Superconductivity*; [Teschl 2009](https://doi.org/10.1090/gsm/099), *Mathematical Methods in Quantum Mechanics*; [Aharonov & Casher 1979](https://doi.org/10.1103/physreva.19.2461), *Ground state of a spin-1/2 charged particle in a two-dimensional magnetic field*; [Avron, Herbst & Simon 1978](https://doi.org/10.1215/s0012-7094-78-04540-4), *Schrödinger operators with magnetic fields. I. general interactions*


### Polar Magnetic Energy Identities and Aharonov–Bohm Hardy Inequality

`PaperLib.Analysis.MagneticSchrodinger.PolarMagnetic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MagneticSchrodinger/PolarMagnetic.lean) · 20 public theorems · 0 definitions · 747 lines

Develops the polar-coordinate decomposition of the planar magnetic Dirichlet form in the transverse gauge on `EuclideanSpace ℝ (Fin 2)` and derives the Aharonov–Bohm magnetic Hardy inequality for compactly supported `C¹` test functions vanishing near the origin.

**Main declarations**

- `MagneticSchrodinger.polarPoint2_eq_polarPoint`: compatibility lemma identifying `polarPoint2` from `RadialLaguerre` with `polarPoint` from `TransverseGauge`.
- `MagneticSchrodinger.polar_magnetic_gradient_norm_sq`, `MagneticSchrodinger.polar_magnetic_fderiv_norm_sq`: pointwise polar decomposition of the squared magnetic gradient `‖∇(Re f)(x) + (Im f)(x) • v‖² + ‖∇(Im f)(x) - (Re f)(x) • v‖²` at `x = polarPoint r θ` (`r > 0`) for any transverse vector `v = (α / r) • rotVec (polarPoint 1 θ)`.
- `MagneticSchrodinger.magneticEnergy_ofContDiffCompactSupport_eq_integral`: classical integral formula for `magneticEnergy A (ComplexW12.ofContDiffCompactSupport hf hfs)`.
- `MagneticSchrodinger.magneticEnergy_ofContDiffCompactSupport_eq_polar`, `MagneticSchrodinger.magneticEnergy_rescaled_ofContDiffCompactSupport_eq_polar`, `MagneticSchrodinger.magneticEnergy_aharonovBohm_ofContDiffCompactSupport_eq_polar`: integrated polar magnetic energy identities for `transversePotential B`, `rescaledPotential B s`, and `aharonovBohmPotential B`.
- `MagneticSchrodinger.aharonovBohm_hardy_ofContDiffCompactSupport`: Aharonov–Bohm magnetic Hardy inequality `fluxDist B ^ 2 * ∫ ‖f x‖² / ‖x‖² ≤ magneticEnergy (aharonovBohmPotential B) u` for `f ∈ C¹_c(ℝ² \ {0})`.

**Literature-linked results**

- *theorem, close match* — Proves pointwise and integrated polar-coordinate decompositions of planar magnetic Dirichlet energy in the transverse gauge and derives the sharp Aharonov-Bohm magnetic Hardy inequality on punctured-plane test functions. (20 declarations; Laptev & Weidl 1999; Balinsky, Laptev & Sobolev 2004)

**Sources**: [Fournais & Helffer 2010](https://doi.org/10.1007/978-0-8176-4797-1), *Spectral Methods in Surface Superconductivity*; [Lieb & Loss 2001](https://doi.org/10.1090/gsm/014), *Analysis*; [Laptev & Weidl 1999](https://doi.org/10.1007/978-3-0348-8745-8_28), *Hardy inequalities for magnetic Dirichlet forms*; [Balinsky, Laptev & Sobolev 2004](https://doi.org/10.1023/b:joss.0000037228.35518.ca), *Generalized Hardy Inequality for the Magnetic Dirichlet Forms*


### Generalized Laguerre Radial Hilbert Basis and Sturm–Liouville ODE

`PaperLib.Analysis.MagneticSchrodinger.RadialLaguerre` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MagneticSchrodinger/RadialLaguerre.lean) · 24 public theorems · 10 definitions · 1,076 lines

Develops the radial generalized Laguerre eigenfunction basis on `L²((0, ∞), r dr)` and its exact radial Sturm–Liouville eigenvalue equation for arbitrary positive scale `a > 0` and angular-momentum index `μ > -1`:

1. **Radial Laguerre Hilbert basis**: for any `a > 0` and `μ > -1`, the unnormalized radial functions `radialLaguerreRaw a μ n r = r ^ μ * exp (-a * r ^ 2 / 2) * L_n^{(μ)}(a * r ^ 2)`, their `L²(radialMeasure)`-normalized counterparts `radialLaguerreFun a μ n r` (matching standard physics sign convention without `(-1)^n`), rescaling identities to unit scale `a = 1`, the unitary equivalence `radialToGammaL2Equiv`, and the complete orthonormal Hilbert basis `radialLaguerreHilbertBasis ha μ hμ` of `Lp ℂ 2 radialMeasure`.
2. **Exact radial Sturm–Liouville ODE and energy integration-by-parts**: derivation of the radial eigenvalue equation with potential `μ² / r² + a² r²` and eigenvalue `2 a (2 n + μ + 1)` from `Polynomial.genLaguerre_ode`, integration by parts against `C¹` compactly supported test functions on `(0, ∞)`, and radial weighted energy integrability bounds.
3. **Concrete witnesses**: explicit evaluations at unit scale `a = 1` (including odd `n = 1`) and quarter scale `a = 1 / 4`.

**Main declarations**

- `PaperLib.Analysis.MagneticSchrodinger.radialLaguerreRaw`, `PaperLib.Analysis.MagneticSchrodinger.radialLaguerreNormConst`, `PaperLib.Analysis.MagneticSchrodinger.radialLaguerreFun`, `PaperLib.Analysis.MagneticSchrodinger.radialLaguerreFun_eq_unit_rescaled`, `PaperLib.Analysis.MagneticSchrodinger.radialToGammaL2Equiv`, `PaperLib.Analysis.MagneticSchrodinger.radialLaguerreHilbertBasis`, `PaperLib.Analysis.MagneticSchrodinger.coeFn_radialLaguerreHilbertBasis`, `PaperLib.Analysis.MagneticSchrodinger.integral_radialLaguerreFun_mul_mul_r`.
- `PaperLib.Analysis.MagneticSchrodinger.radialLaguerreRaw_ode`, `PaperLib.Analysis.MagneticSchrodinger.radialLaguerreFun_ode`, `PaperLib.Analysis.MagneticSchrodinger.radialLaguerreFun_energy_ibp`, `PaperLib.Analysis.MagneticSchrodinger.integrableOn_deriv_radialLaguerreFun_sq_mul_r`, `PaperLib.Analysis.MagneticSchrodinger.integrableOn_sq_mul_radialLaguerreFun_sq_mul_r`, `PaperLib.Analysis.MagneticSchrodinger.integrableOn_radialLaguerreFun_sq_div_r`.

**Literature-linked results**

- *theorem, close match* — Establishes rescaling identities, orthonormality and completeness of the radial Laguerre Hilbert basis for a > 0 and mu > -1, radial Sturm-Liouville eigenvalue identities, energy integration by parts, energy integrability, and concrete witnesses. (24 declarations; Laptev & Weidl 1999; Balinsky, Laptev & Sobolev 2004; Avron, Herbst & Simon 1978)

**Sources**: [Teschl 2009](https://doi.org/10.1090/gsm/099), *Mathematical Methods in Quantum Mechanics*; [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*; [Laptev & Weidl 1999](https://doi.org/10.1007/978-3-0348-8745-8_28), *Hardy inequalities for magnetic Dirichlet forms*; [Balinsky, Laptev & Sobolev 2004](https://doi.org/10.1023/b:joss.0000037228.35518.ca), *Generalized Hardy Inequality for the Magnetic Dirichlet Forms*; [Avron, Herbst & Simon 1978](https://doi.org/10.1215/s0012-7094-78-04540-4), *Schrödinger operators with magnetic fields. I. general interactions*


### Planar Transverse Gauge, Magnetic Flux, and Angular Spectral Decomposition

`PaperLib.Analysis.MagneticSchrodinger.TransverseGauge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MagneticSchrodinger/TransverseGauge.lean) · 100 public theorems · 16 definitions · 1,311 lines

Flags: 1 formalization caveat

Planar geometric, analytic, and spectral infrastructure for magnetic vector potentials in the transverse (multipolar / Poincaré) gauge on `EuclideanSpace ℝ (Fin 2)`: planar rotation `rotVec` and polar coordinates (`polarPoint`, `polarAngle`); total flux `totalFlux`, lattice distance `fluxDist`, transverse potential `transversePotential`, polar profiles (`polarAlpha`, `polarAlphaInf`, `discFlux`), self-similar rescaling `rescaledPotential`, and Aharonov–Bohm limit `aharonovBohmPotential` (with ray-FTC faithfulness, polar flux recovery, uniform Hardy bound, eventual equality off `0`, and uniform continuity in `s`); the 1D periodic magnetic Poincaré inequality `periodic_magnetic_poincare` and complete orthonormal angular basis `angularHilbertBasis` of `L²(0, 2π)`; and explicit radial tent witnesses (`radialTentField`, `scaledRadialTentField`).

**Main declarations**

- `MagneticSchrodinger.rotVec`, `MagneticSchrodinger.polarPoint`, `MagneticSchrodinger.polarAngle`: planar quarter-turn rotation and polar coordinate maps on `EuclideanSpace ℝ (Fin 2)`.
- `MagneticSchrodinger.totalFlux`, `MagneticSchrodinger.fluxDist`: total magnetic flux and its distance to `ℤ`.
- `MagneticSchrodinger.transversePotential`, `MagneticSchrodinger.polarAlpha`, `MagneticSchrodinger.polarAlphaInf`, `MagneticSchrodinger.discFlux`, `MagneticSchrodinger.rescaledPotential`, `MagneticSchrodinger.aharonovBohmPotential`: transverse-gauge potential, polar flux profiles, rescaled family, and Aharonov–Bohm limit.
- `MagneticSchrodinger.eq_zero_of_transversePotential_eq_zero`, `MagneticSchrodinger.average_polarAlphaInf_eq_totalFlux`, `MagneticSchrodinger.exists_rescaledPotential_hardy_bound`, `MagneticSchrodinger.rescaledPotential_eventually_eq_aharonovBohm`, `MagneticSchrodinger.rescaledPotential_uniformContinuous_in_time`.
- `MagneticSchrodinger.periodic_magnetic_poincare`, `MagneticSchrodinger.angularEigenfun`, `MagneticSchrodinger.angularEigenfunLp`, `MagneticSchrodinger.angularHilbertBasis`.
- `MagneticSchrodinger.radialTentField`, `MagneticSchrodinger.scaledRadialTentField`, `MagneticSchrodinger.exists_compactSupport_fluxDist_witnesses`.

**Literature-linked results**

- *theorem, close match* — Proves curl recovery of the magnetic field in the transverse gauge, convergence of rescaled potentials to the Aharonov-Bohm limit away from the origin, and the one-dimensional periodic magnetic Poincare inequality. (100 declarations; Laptev & Weidl 1999; Balinsky, Laptev & Sobolev 2004; Avron, Herbst & Simon 1978)

**Sources**: [Fournais & Helffer 2010](https://doi.org/10.1007/978-0-8176-4797-1), *Spectral Methods in Surface Superconductivity*; [Cycon, Froese, Kirsch & Simon 1987](https://doi.org/10.1007/978-3-540-77522-5), *Schrödinger Operators*; [Laptev & Weidl 1999](https://doi.org/10.1007/978-3-0348-8745-8_28), *Hardy inequalities for magnetic Dirichlet forms*; [Balinsky, Laptev & Sobolev 2004](https://doi.org/10.1023/b:joss.0000037228.35518.ca), *Generalized Hardy Inequality for the Magnetic Dirichlet Forms*; [Avron, Herbst & Simon 1978](https://doi.org/10.1215/s0012-7094-78-04540-4), *Schrödinger operators with magnetic fields. I. general interactions*


