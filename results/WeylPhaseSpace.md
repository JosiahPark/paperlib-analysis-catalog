# Weyl Phase Space

Area `PaperLib.Analysis.WeylPhaseSpace` of DeepMind's PaperLib: 14 modules, 421 public theorems, 105 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CalderonVaillancourt` | 7 | Coherent-State Form Integral and Operator-Valued Calderón–Vaillancourt Theorem |
| `CoherentTransform` | 21 | Coherent-State Transform and Creation/Annihilation Ladder Identities |
| `FormDeriv` | 66 | Phase-Space Translations and Form Derivatives on Continuous Sesquilinear Forms |
| `FormESA` | 9 | Phase-Space Oscillation and Essential Self-Adjointness of Weyl Operators |
| `FormOperator` | 17 | Schwartz-Domain Form Operators, Weyl Kernel Isomorphism, and Husimi Symbols |
| `HarmonicOscillator` | 27 | Quantum Harmonic Oscillator on Schwartz Space and `L²` |
| `ModulationInversion` | 6 | Short-Time Fourier Transform Inversion and Window Independence of `M_{∞,1}` |
| `ModulationSpace` | 41 | Short-Time Fourier Transform, Sjöstrand Modulation Space, and Coherent Wigner Kernels |
| `SesquilinearForm` | 70 | Continuous Sesquilinear Forms, Canonical Extensions, and Riesz Representation |
| `ToeplitzOperator` | 15 | Phase-Space Toeplitz Operators and Essential Self-Adjointness |
| `VectorSchwartz` | 48 | Vector-Valued Schwartz Hermite Expansions and Polynomial-Growth Distributions |
| `WeylGroup` | 43 | Phase-Space Symplectic Form, Canonical Observables, and the Weyl Group |
| `WeylQuantization` | 23 | Weyl Quantization of Tempered Distributions |
| `WignerTransform` | 28 | Partial Fourier Transform and the Cross-Wigner Schwartz Transform |

### Coherent-State Form Integral and Operator-Valued Calderón–Vaillancourt Theorem

`PaperLib.Analysis.WeylPhaseSpace.CalderonVaillancourt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/WeylPhaseSpace/CalderonVaillancourt.lean) · 7 public theorems · 2 definitions · 1,063 lines

This module establishes the coherent-state double phase-space integral representation for continuous sesquilinear forms and proves the operator-valued Calderón–Vaillancourt theorem for Weyl pseudodifferential operators with symbols in the Sjöstrand modulation space `M_{∞,1}(ℝ^{2d}; K →L[ℂ] K)`:

1. **Coherent-state reconstruction**: `SchwartzMap.coherent_reconstruction_clm` and `PhaseSpace.ContSesqForm.extendVec_apply_coherent_integral`, expressing any continuous linear functional on `𝓢(ℝ^d, ℂ)` and the vector extension `A.extendVec` of any operator-valued continuous sesquilinear form as phase-space integrals over coherent states.
2. **Operator-valued `M_{∞,1}` Calderón–Vaillancourt bound**: `TemperedDistribution.exists_lpNorm_extendVec_weylForm_le_modulationInfOneNorm` and `TemperedDistribution.lpNorm_extendVec_weylForm_lt_top`, proving that every symbol `g ∈ M_{∞,1}(ℝ^{2d}; K →L[ℂ] K)` defines an `L²(ℝ^d; K)`-bounded Weyl form with operator norm controlled by `modulationInfOneNorm Φ₀ g`, without finite-dimensionality or separability restrictions on `K`.
3. **Smooth bounded-derivative Calderón–Vaillancourt corollary**: `TemperedDistribution.lpNorm_extendVec_weylForm_lt_top_of_contDiff_bounded`, specializing to `C^{2d+1}_b(ℝ^{2d}, K →L[ℂ] K)`, plus an infinite-dimensional non-vacuity witness on `ℓ²(ℕ)`.

**Main declarations**

- `SchwartzMap.coherent_reconstruction_clm`
- `PhaseSpace.ContSesqForm.extendVec_apply_coherent_integral`
- `TemperedDistribution.exists_lpNorm_extendVec_weylForm_le_modulationInfOneNorm`, `TemperedDistribution.lpNorm_extendVec_weylForm_lt_top`, `TemperedDistribution.lpNorm_weylForm_lt_top_of_inModulationSpaceInfOne`, `TemperedDistribution.lpNorm_extendVec_weylForm_lt_top_of_contDiff_bounded`, `TemperedDistribution.lpNorm_extendVec_weylForm_gaussian_l2_witness`

**Sources**: [Folland 1989](https://doi.org/10.1515/9781400882427), *Harmonic Analysis in Phase Space*; [Shubin 1987](https://doi.org/10.1007/978-3-642-96854-9), *Pseudodifferential Operators and Spectral Theory*; [Nicola & Rodino 2010](https://doi.org/10.1007/978-3-7643-8512-5), *Global Pseudo-Differential Calculus on Euclidean Spaces*; [Calderón & Vaillancourt 1971](https://doi.org/10.2969/jmsj/02320374), *On the boundedness of pseudo-differential operators*; [Calderón & Vaillancourt 1972](https://doi.org/10.1073/pnas.69.5.1185), *A Class of Bounded Pseudo-Differential Operators*; [Boulkhemair 1999](https://doi.org/10.1006/jfan.1999.3423), *L2 Estimates for Weyl Quantization*


### Coherent-State Transform and Creation/Annihilation Ladder Identities

`PaperLib.Analysis.WeylPhaseSpace.CoherentTransform` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/WeylPhaseSpace/CoherentTransform.lean) · 21 public theorems · 12 definitions · 1,102 lines

This module develops coherent states, the coherent-state (Gabor / FBI) transform on vector-valued Schwartz spaces, and creation and annihilation ladder identities:

1. **Normalized Gaussian ground state & coherent states**: `SchwartzMap.gaussianGroundState` and `SchwartzMap.coherentState` with explicit pointwise formulas and `L²` normalization.
2. **Coherent-state transform & Moyal isometry**: `SchwartzMap.coherentTransform` mapping `𝓢(ℝ^d, K) →L[ℂ] 𝓢(ℝ^{2d}, K)` with integral representation `coherentTransform_apply`, Moyal isometry `integral_inner_coherentTransform`, and non-vanishing on the Gaussian ground state (`coherentTransform_gaussianGroundState_zero_ne_zero`).
3. **Creation and annihilation ladder identities**: `SchwartzMap.annihilOpCLM` and `SchwartzMap.createOpCLM` with `annihilOpCLM_coherentState`, `coherentTransform_createOpCLM`, `coherentTransform_annihilOpCLM`, and `wirtinger_conj_coherentTransform`.

**Main declarations**

- `SchwartzMap.gaussianGroundState`, `SchwartzMap.gaussianGroundState_apply`, `SchwartzMap.gaussianGroundState_apply_exp`, `SchwartzMap.conjCLE_gaussianGroundState`, `SchwartzMap.inner_toLp_gaussianGroundState`, `SchwartzMap.norm_toLp_gaussianGroundState`
- `SchwartzMap.coherentState`, `SchwartzMap.coherentState_apply`, `SchwartzMap.coherentState_zero`, `SchwartzMap.inner_toLp_coherentState`, `SchwartzMap.norm_toLp_coherentState`
- `SchwartzMap.coherentTransform`, `SchwartzMap.coherentTransform_apply`, `SchwartzMap.coherentTransform_smulVec`, `SchwartzMap.integral_inner_coherentTransform`, `SchwartzMap.coherentTransform_gaussianGroundState_zero`, `SchwartzMap.coherentTransform_gaussianGroundState_zero_ne_zero`
- `SchwartzMap.annihilOpCLM`, `SchwartzMap.createOpCLM`, `SchwartzMap.annihilOpCLM_apply`, `SchwartzMap.createOpCLM_apply`, `SchwartzMap.annihilOpCLM_gaussianGroundState`, `SchwartzMap.annihilOpCLM_coherentState`, `SchwartzMap.coherentTransform_createOpCLM`, `SchwartzMap.coherentTransform_annihilOpCLM`, `SchwartzMap.wirtinger_conj_coherentTransform`

**Sources**: [Folland 1989](https://doi.org/10.1515/9781400882427), *Harmonic Analysis in Phase Space*; [Ali, Antoine & Gazeau 2000](https://doi.org/10.1007/978-1-4612-1258-4), *Coherent States, Wavelets and Their Generalizations*; [Gröchenig 2001](https://doi.org/10.1007/978-1-4612-0003-1), *Foundations of Time-Frequency Analysis*; [Bargmann 1961](https://doi.org/10.1002/cpa.3160140303), *On a Hilbert space of analytic functions and an associated integral transform. Part I*; [Bargmann 1962](https://doi.org/10.1073/pnas.48.2.199), *Remarks on a Hilbert Space of Analytic Functions*; [Grossmann, Loupias & Stein 1968](https://doi.org/10.5802/aif.305), *An algebra of pseudo-differential operators and quantum mechanics in phase space*


### Phase-Space Translations and Form Derivatives on Continuous Sesquilinear Forms

`PaperLib.Analysis.WeylPhaseSpace.FormDeriv` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/WeylPhaseSpace/FormDeriv.lean) · 66 public theorems · 7 definitions · 994 lines

This module develops phase-space translations `α_z A` (`PhaseSpace.ContSesqForm.translateForm`, `PhaseSpace.ContSesqForm.translatePhaseForm`) and directional/coordinate phase-space derivatives `∇_w A = i[σ(w, R), A]` (`PhaseSpace.ContSesqForm.phaseDeriv`, `PhaseSpace.ContSesqForm.phaseCoordDeriv`, `PhaseSpace.ContSesqForm.iteratedPhaseCoordDeriv`) on jointly continuous sesquilinear forms `PhaseSpace.ContSesqForm`:

1. Group-action law `translateForm (z₁ + z₂) A = translateForm z₁ (translateForm z₂ A)` via cancellation of the projective Weyl cocycle between the linear and conjugate-linear slots, preservation of Hermitian symmetry, and `L²`-form norm invariance via `MeasureTheory.Lp.weylOpLp`.
2. Directional, coordinate, and iterated phase-space derivatives on `ContSesqForm`, linearity in both arguments, and preservation of Hermitian symmetry.
3. Exact commutation of `translateForm`, `translatePhaseForm`, `phaseDeriv`, `phaseCoordDeriv`, and `iteratedPhaseCoordDeriv` with canonical vector extension `ContSesqForm.extendVec`.
4. Shift covariance `phaseDeriv_translateForm`, directional differentiability `hasDerivAt_translateForm_apply`, Fréchet differentiability `hasFDerivAt_translatePhaseForm_apply`, smoothness `contDiff_translatePhaseForm_apply`, fundamental theorem of calculus along `[0, 1]` (`translatePhaseForm_sub_apply`), and linear `L²`-form oscillation bounds from bounded second derivatives (`lpNorm_translatePhaseForm_sub_le_of_secondDeriv`).
5. Identity and canonical coordinate observable forms `identityForm` and `coordObsForm`, obeying `translateForm z (coordObsForm u) = coordObsForm u + (⟪u.1, z.1⟫_ℝ + ⟪u.2, z.2⟫_ℝ) • 1`.

**Main declarations**

- `PhaseSpace.ContSesqForm.translateForm`, `PhaseSpace.ContSesqForm.translatePhaseForm`, `PhaseSpace.ContSesqForm.translateForm_apply`, `PhaseSpace.ContSesqForm.translatePhaseForm_apply`, `PhaseSpace.ContSesqForm.translateForm_zero`, `PhaseSpace.ContSesqForm.translatePhaseForm_zero`, `PhaseSpace.ContSesqForm.translateForm_add`, `PhaseSpace.ContSesqForm.translatePhaseForm_add`, `PhaseSpace.ContSesqForm.translateForm_zero_right`, `PhaseSpace.ContSesqForm.translateForm_add_right`, `PhaseSpace.ContSesqForm.translateForm_sub`, `PhaseSpace.ContSesqForm.translateForm_neg`, `PhaseSpace.ContSesqForm.translateForm_smul`, `PhaseSpace.ContSesqForm.isHermitian_translateForm`, `PhaseSpace.ContSesqForm.isHermitian_translatePhaseForm`, `PhaseSpace.ContSesqForm.lpNorm_translateForm`, `PhaseSpace.ContSesqForm.lpNorm_translatePhaseForm`
- `PhaseSpace.ContSesqForm.phaseDeriv`, `PhaseSpace.ContSesqForm.phaseCoordDeriv`, `PhaseSpace.ContSesqForm.iteratedPhaseCoordDeriv`, `PhaseSpace.ContSesqForm.iteratedPhaseCoordDeriv_nil`, `PhaseSpace.ContSesqForm.iteratedPhaseCoordDeriv_cons`, `PhaseSpace.ContSesqForm.iteratedPhaseCoordDeriv_append`, `PhaseSpace.ContSesqForm.phaseDeriv_apply`, `PhaseSpace.ContSesqForm.phaseCoordDeriv_apply`, `PhaseSpace.ContSesqForm.phaseDeriv_add_left`, `PhaseSpace.ContSesqForm.phaseDeriv_smul_left`, `PhaseSpace.ContSesqForm.phaseDeriv_add_right`, `PhaseSpace.ContSesqForm.phaseDeriv_smul_right`, `PhaseSpace.ContSesqForm.isHermitian_phaseDeriv`, `PhaseSpace.ContSesqForm.isHermitian_phaseCoordDeriv`
- `PhaseSpace.ContSesqForm.extendVec_translateForm`, `PhaseSpace.ContSesqForm.extendVec_translatePhaseForm`, `PhaseSpace.ContSesqForm.extendVec_phaseDeriv`, `PhaseSpace.ContSesqForm.extendVec_phaseCoordDeriv`, `PhaseSpace.ContSesqForm.extendVec_iteratedPhaseCoordDeriv`, `PhaseSpace.ContSesqForm.phaseDeriv_translateForm`, `PhaseSpace.ContSesqForm.phaseCoordDeriv_translatePhaseForm`
- `PhaseSpace.ContSesqForm.continuous_translateForm_apply`, `PhaseSpace.ContSesqForm.continuous_translatePhaseForm_apply`, `PhaseSpace.ContSesqForm.hasDerivAt_translateForm_apply`, `PhaseSpace.ContSesqForm.hasFDerivAt_translatePhaseForm_apply`, `PhaseSpace.ContSesqForm.contDiff_translatePhaseForm_apply`, `PhaseSpace.ContSesqForm.translatePhaseForm_sub_apply`, `PhaseSpace.ContSesqForm.lpNorm_translatePhaseForm_sub_le_of_secondDeriv`
- `PhaseSpace.ContSesqForm.identityForm`, `PhaseSpace.ContSesqForm.coordObsForm`, `PhaseSpace.ContSesqForm.translateForm_identityForm`, `PhaseSpace.ContSesqForm.translateForm_coordObsForm`, `PhaseSpace.ContSesqForm.phaseDeriv_identityForm`, `PhaseSpace.ContSesqForm.phaseDeriv_coordObsForm`

**Sources**: [Folland 1989](https://doi.org/10.1515/9781400882427), *Harmonic Analysis in Phase Space*; [de Gosson 2011](https://doi.org/10.1007/978-3-7643-9992-4), *Symplectic Methods in Harmonic Analysis and in Mathematical Physics*; [Shubin 1987](https://doi.org/10.1007/978-3-642-96854-9), *Pseudodifferential Operators and Spectral Theory*; [Hörmander 1979](https://doi.org/10.1002/cpa.3160320304), *The Weyl calculus of pseudo-differential operators*; [Howe 1980](https://doi.org/10.1016/0022-1236(80)90064-6), *Quantum mechanics and partial differential equations*; [Kohn & Nirenberg 1965](https://doi.org/10.1002/cpa.3160180121), *An algebra of pseudo-differential operators*


### Phase-Space Oscillation and Essential Self-Adjointness of Weyl Operators

`PaperLib.Analysis.WeylPhaseSpace.FormESA` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/WeylPhaseSpace/FormESA.lean) · 9 public theorems · 4 definitions · 1,475 lines

Phase-space oscillation criterion for essential self-adjointness of operator-valued continuous sesquilinear forms on Schwartz space and deduced criteria for Weyl pseudodifferential operators:

1. **Husimi–Toeplitz decomposition and Gaussian heat remainder**: for `A : ContSesqForm ℝ^d ℂ (K →L[ℂ] K)`, the Toeplitz operator of `A.husimiSymbol` defines a continuous sesquilinear form on `𝓢(ℝ^d, K)` equal to `(2π)^{-d} ∫_{ℝ^{2d}} e^{-‖w‖²/2} (α_w A) dw`, with `L²(ℝ^d; K)`-bounded self-adjoint remainder when the first coordinate phase-space derivatives have linearly bounded `L²(ℝ^d; K)` oscillation.
2. **Essential self-adjointness criteria for Weyl operators**: applying the form criterion and the operator-valued Calderón–Vaillancourt theorem for `M_{∞,1}(ℝ^{2d}; B(K))` yields essential self-adjointness of `op^w(f)` on `L²(ℝ^d; K)` with domain `𝓢(ℝ^d; K)`.

**Main declarations**

- `PhaseSpace.ContSesqForm.hasSchwartzOperator_of_phaseCoordDeriv_osc`, `isEssentiallySelfAdjoint_schwartzPMap_of_osc`, `isEssentiallySelfAdjoint_schwartzPMap_of_secondDeriv`, `isEssentiallySelfAdjoint_schwartzPMap_of_osc_finiteDimensional`
- `TemperedDistribution.isEssentiallySelfAdjoint_weylForm_of_osc`, `isEssentiallySelfAdjoint_weylForm_of_secondDeriv`, `isEssentiallySelfAdjoint_weylForm_of_inModulationSpaceInfOne`, `isEssentiallySelfAdjoint_weylForm_of_contDiff_bounded`, `exists_weylForm_esa_l2_witness`

**Sources**: [Folland 1989](https://doi.org/10.1515/9781400882427), *Harmonic Analysis in Phase Space*; [Schmüdgen 2012](https://doi.org/10.1007/978-94-007-4753-1), *Unbounded Self-adjoint Operators on Hilbert Space*; [Dubin, Hennings & Smith 2000](https://doi.org/10.1142/4140), *Mathematical Aspects of Weyl Quantization and Phase*; [Pool 1966](https://doi.org/10.1063/1.1704817), *Mathematical Aspects of the Weyl Correspondence*; [Daubechies 1980](https://doi.org/10.1007/bf01212710), *On the distributions corresponding to bounded operators in the Weyl quantization*; [Howe 1980](https://doi.org/10.1016/0022-1236(80)90064-6), *Quantum mechanics and partial differential equations*


### Schwartz-Domain Form Operators, Weyl Kernel Isomorphism, and Husimi Symbols

`PaperLib.Analysis.WeylPhaseSpace.FormOperator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/WeylPhaseSpace/FormOperator.lean) · 17 public theorems · 9 definitions · 512 lines

This module connects continuous sesquilinear forms on Schwartz space with unbounded operators on `L²(ℝ^d; F)`, establishes the Schwartz–Weyl kernel isomorphism with tempered distributions on `ℝ^{2d}`, and develops the regularity and growth theory of coherent-state (Husimi) symbols:

1. **Canonical Schwartz-domain unbounded operators (`schwartzPMap`)**: `PhaseSpace.ContSesqForm.HasSchwartzOperator` characterizes when a continuous sesquilinear form `B : ContSesqForm ℝ^d F ℂ` defines an unbounded operator `B.schwartzPMap hB` on `L²(ℝ^d; F)` with domain `SchwartzMap.schwartzSubmodule d F`, satisfying `⟪Φ, B.schwartzPMap hB Ψ⟫_ℂ = B Ψ Φ`, formal self-adjointness when `B` is Hermitian, and uniqueness on the Schwartz domain.
2. **Schwartz–Weyl kernel isomorphism (`weylSymbol`)**: Every jointly continuous sesquilinear form `A : ContSesqForm ℝ^d ℂ G` into a complex Banach space `G` arises uniquely as `TemperedDistribution.weylForm A.weylSymbol` for a tempered distribution `A.weylSymbol : 𝓢'(ℝ^{2d}, G)`, giving mutual inverses `weylForm_weylSymbol` and `weylSymbol_weylForm`.
3. **Coherent-state (Husimi) symbols (`husimiSymbol`)**: For `A : ContSesqForm ℝ^d ℂ (K →L[ℂ] K)`, `A.husimiSymbol z = A (Ω_z) (Ω_z)` is smooth (`C^∞`), pointwise self-adjoint when `A` is Hermitian, and satisfies quadratic growth and linear gradient bounds whenever the first coordinate phase-space derivatives of `A` have linearly bounded oscillation.

**Main declarations**

- `PhaseSpace.ContSesqForm.HasSchwartzOperator`, `PhaseSpace.ContSesqForm.hasSchwartzOperator_def`, `PhaseSpace.ContSesqForm.schwartzOpLp`, `PhaseSpace.ContSesqForm.inner_schwartzOpLp`, `PhaseSpace.ContSesqForm.schwartzPMap`, `PhaseSpace.ContSesqForm.schwartzPMap_domain`, `PhaseSpace.ContSesqForm.toLp_mem_schwartzPMap_domain`, `PhaseSpace.ContSesqForm.schwartzPMap_apply`, `PhaseSpace.ContSesqForm.inner_schwartzPMap`, `PhaseSpace.ContSesqForm.inner_schwartzPMap_extendVec_smulVec`, `PhaseSpace.ContSesqForm.isFormalAdjoint_schwartzPMap`, `PhaseSpace.ContSesqForm.schwartzPMap_eq_of_inner`
- `PhaseSpace.ContSesqForm.weylSymbol`, `PhaseSpace.ContSesqForm.weylForm_weylSymbol`, `PhaseSpace.ContSesqForm.weylSymbol_weylForm`
- `PhaseSpace.ContSesqForm.husimiSymbol`, `PhaseSpace.ContSesqForm.husimiSymbol_apply`, `PhaseSpace.ContSesqForm.husimiSymbol_eq_translatePhaseForm`, `PhaseSpace.ContSesqForm.contDiff_husimiSymbol`, `PhaseSpace.ContSesqForm.isSelfAdjoint_husimiSymbol`, `PhaseSpace.ContSesqForm.husimiSymbol_bounds`, `PhaseSpace.ContSesqForm.exists_schwartzPMap_weylSymbol_witness`

**Sources**: [Folland 1989](https://doi.org/10.1515/9781400882427), *Harmonic Analysis in Phase Space*; [de Gosson 2011](https://doi.org/10.1007/978-3-7643-9992-4), *Symplectic Methods in Harmonic Analysis and in Mathematical Physics*; [Dubin, Hennings & Smith 2000](https://doi.org/10.1142/4140), *Mathematical Aspects of Weyl Quantization and Phase*; [Pool 1966](https://doi.org/10.1063/1.1704817), *Mathematical Aspects of the Weyl Correspondence*; [Daubechies 1980](https://doi.org/10.1007/bf01212710), *On the distributions corresponding to bounded operators in the Weyl quantization*; [Voros 1978](https://doi.org/10.1016/0022-1236(78)90049-6), *An algebra of pseudodifferential operators and the asymptotics of quantum mechanics*


### Quantum Harmonic Oscillator on Schwartz Space and `L²`

`PaperLib.Analysis.WeylPhaseSpace.HarmonicOscillator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/WeylPhaseSpace/HarmonicOscillator.lean) · 27 public theorems · 8 definitions · 784 lines

Multidimensional quantum harmonic oscillator `H = I + ∑ j, (Q_j - i P_j)(Q_j + i P_j)` on `𝓢(ℝ^d, K)` and `L²(ℝ^d; K)`: CCR ladder algebra, formal symmetry, Hermite eigenfunctions, ladder bounds, essential self-adjointness on `schwartzSubmodule d K`, coherent-state `L²`-isometry, and ground-state witnesses on `ℓ²(ℕ)`.

**Main declarations**

- `SchwartzMap.harmonicOscillatorSchwartzCLM`, `_def`, `_apply`, `annihilOpCLM_createOpCLM_comm`, `annihilOpCLM_comm`, `createOpCLM_comm`, `integral_inner_createOpCLM`, `integral_inner_annihilOpCLM`, `integral_inner_harmonicOscillatorSchwartzCLM`, `harmonicOscillatorSchwartzCLM_hermitePiSchwartz`, `harmonicOscillatorSchwartzCLM_smulVec`.
- `SchwartzMap.sum_norm_sq_toLp_annihilOpCLM`, `norm_sq_toLp_createOpCLM`, `sum_norm_sq_toLp_createOpCLM`, `sum_norm_sq_toLp_createOpCLM_le`, `norm_sq_toLp_harmonicOscillatorSchwartzCLM`, `sum_norm_sq_toLp_createOpCLM_createOpCLM_le`.
- `SchwartzMap.harmonicOscillatorPMap`, `_domain`, `toLp_mem_harmonicOscillatorPMap_domain`, `_apply`, `isFormalAdjoint_harmonicOscillatorPMap`, `hasLowerBound_harmonicOscillatorPMap`, `dense_harmonicOscillatorPMap_domain`, `isEssentiallySelfAdjoint_harmonicOscillatorPMap`, `isSelfAdjoint_harmonicOscillatorPMap_closure`, `coherentTransformLp`, `coherentTransformLp_toLp`, `harmonicOscillatorPMap_smulVec_gaussianGroundState`, `exists_groundState_witness_harmonicOscillator_l2`.

**Sources**: [Folland 1989](https://doi.org/10.1515/9781400882427), *Harmonic Analysis in Phase Space*; [Ali, Antoine & Gazeau 2000](https://doi.org/10.1007/978-1-4612-1258-4), *Coherent States, Wavelets and Their Generalizations*; [de Gosson 2011](https://doi.org/10.1007/978-3-7643-9992-4), *Symplectic Methods in Harmonic Analysis and in Mathematical Physics*; [Bargmann 1961](https://doi.org/10.1002/cpa.3160140303), *On a Hilbert space of analytic functions and an associated integral transform. Part I*; [Grossmann, Loupias & Stein 1968](https://doi.org/10.5802/aif.305), *An algebra of pseudo-differential operators and quantum mechanics in phase space*; [von Neumann 1931](https://doi.org/10.1007/bf01457956), *Die Eindeutigkeit der Schrödingerschen Operatoren*


### Short-Time Fourier Transform Inversion and Window Independence of `M_{∞,1}`

`PaperLib.Analysis.WeylPhaseSpace.ModulationInversion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/WeylPhaseSpace/ModulationInversion.lean) · 6 public theorems · 2 definitions · 541 lines

STFT inversion formula on vector-valued tempered distributions and window independence / norm equivalence of the Sjöstrand modulation space `M_{∞,1}(ℝ^N; X)`: `stft_inversion`, `inModulationSpaceInfOne_of_ne_zero`, `modulationInfOneNorm_le_of_ne_zero`, `modulationInfOneNorm_pos_of_ne_zero`, and non-vacuity witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`stft_inversion`, `inModulationSpaceInfOne_of_ne_zero`, `modulationInfOneNorm_le_of_ne_zero`, `modulationInfOneNorm_pos_of_ne_zero`, `stft_inversion_hermite_zero`, `modulationInfOneNorm_gaussian_change_window_pos`

**Sources**: [Gröchenig 2001](https://doi.org/10.1007/978-1-4612-0003-1), *Foundations of Time-Frequency Analysis*; [Folland 1989](https://doi.org/10.1515/9781400882427), *Harmonic Analysis in Phase Space*; [Nicola & Rodino 2010](https://doi.org/10.1007/978-3-7643-8512-5), *Global Pseudo-Differential Calculus on Euclidean Spaces*; [Feichtinger 2006](https://doi.org/10.1007/bf03549447), *Modulation Spaces: Looking Back and Ahead*; [Sjöstrand 1994](https://doi.org/10.4310/mrl.1994.v1.n2.a6), *An algebra of pseudodifferential operators*; [Toft 2003](https://doi.org/10.1016/j.jfa.2003.10.003), *Continuity properties for modulation spaces, with applications to pseudo-differential calculus—I*


### Short-Time Fourier Transform, Sjöstrand Modulation Space, and Coherent Wigner Kernels

`PaperLib.Analysis.WeylPhaseSpace.ModulationSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/WeylPhaseSpace/ModulationSpace.lean) · 41 public theorems · 7 definitions · 1,403 lines

Flags: 1 formalization caveat

This module develops the short-time Fourier transform (STFT) on vector-valued tempered distributions, the Sjöstrand modulation space `M_{∞,1}(ℝ^N; X)`, the exact cross-Wigner function of coherent states, and the embedding of smooth bounded-derivative functions `C^{N+1}_b(ℝ^N, X)` into `M_{∞,1}(ℝ^N; X)`:

1. **STFT window and distributional STFT**: `SchwartzMap.stftWindow` (`w ↦ exp(-2πi ⟪ζ, w⟫) * star (Φ (w - z))`) with joint Schwartz continuity (`SchwartzMap.continuous_stftWindow`), and `TemperedDistribution.stft` (`(z, ζ) ↦ f (stftWindow Φ z ζ)`) with joint continuity (`TemperedDistribution.continuous_stft`) and Bochner integral evaluation on polynomially bounded functions (`TemperedDistribution.stft_ofPolyBound`).
2. **Sjöstrand modulation space `M_{∞,1}(ℝ^N; X)`**: `TemperedDistribution.InModulationSpaceInfOne` and `TemperedDistribution.modulationInfOneNorm` (`∫ ζ, sup_z ‖V_Φ f(z, ζ)‖`), together with vector-space closure, seminorm homogeneity/subadditivity, and translation invariance under `TemperedDistribution.compSubConstCLM`.
3. **Cross-Wigner function of coherent states**: `SchwartzMap.wignerSchwartz_hermitePiSchwartz_zero`, `SchwartzMap.wignerSchwartz_weylOpCLE_hermitePiSchwartz_zero`, and `SchwartzMap.norm_wignerSchwartz_weylOpCLE_hermitePiSchwartz_zero`, establishing the explicit Gaussian and symplectic phase formula for `W(W_{w₁} Ψ_0, W_{w₂} Ψ_0)`.
4. **Smooth bounded-derivative embedding**: `TemperedDistribution.inModulationSpaceInfOne_of_contDiff_bounded`, proving `C^{N+1}_b(ℝ^N, X) ⊆ M_{∞,1}(ℝ^N; X)` by repeated directional integration by parts, plus non-vacuity witnesses on scalar and operator-valued Gaussians.

**Main declarations**

- `SchwartzMap.stftWindow`, `SchwartzMap.stftWindow_apply`, `SchwartzMap.stftWindow_eq_weylOpCLE`, `SchwartzMap.continuous_stftWindow`, `SchwartzMap.compSubConstCLM_neg_stftWindow`
- `TemperedDistribution.stft`, `TemperedDistribution.stft_apply`, `TemperedDistribution.stft_add`, `TemperedDistribution.stft_smul`, `TemperedDistribution.stft_neg`, `TemperedDistribution.stft_sub`, `TemperedDistribution.stft_zero`, `TemperedDistribution.continuous_stft`, `TemperedDistribution.stft_ofPolyBound`, `TemperedDistribution.compSubConstCLM`, `TemperedDistribution.compSubConstCLM_apply_apply`, `TemperedDistribution.stft_compSubConstCLM`
- `TemperedDistribution.InModulationSpaceInfOne`, `TemperedDistribution.inModulationSpaceInfOne_def`, `TemperedDistribution.inModulationSpaceInfOne_iff`, `TemperedDistribution.modulationInfOneNorm`, `TemperedDistribution.modulationInfOneNorm_def`, `TemperedDistribution.modulationInfOneNorm_nonneg`, `TemperedDistribution.norm_stft_le_sSup`, `TemperedDistribution.InModulationSpaceInfOne.zero`, `TemperedDistribution.modulationInfOneNorm_zero`, `TemperedDistribution.InModulationSpaceInfOne.neg`, `TemperedDistribution.modulationInfOneNorm_neg`, `TemperedDistribution.InModulationSpaceInfOne.smul`, `TemperedDistribution.modulationInfOneNorm_smul`, `TemperedDistribution.InModulationSpaceInfOne.add`, `TemperedDistribution.modulationInfOneNorm_add_le`, `TemperedDistribution.InModulationSpaceInfOne.sub`, `TemperedDistribution.modulationInfOneNorm_sub_le`, `TemperedDistribution.InModulationSpaceInfOne.compSubConst`, `TemperedDistribution.modulationInfOneNorm_compSubConst`
- `SchwartzMap.wignerSchwartz_hermitePiSchwartz_zero`, `SchwartzMap.wignerSchwartz_weylOpCLE_hermitePiSchwartz_zero`, `SchwartzMap.norm_wignerSchwartz_weylOpCLE_hermitePiSchwartz_zero`
- `TemperedDistribution.inModulationSpaceInfOne_of_contDiff_bounded`, `TemperedDistribution.inModulationSpaceInfOne_gaussian`, `TemperedDistribution.gaussian_toTemperedDistribution_ne_zero`, `TemperedDistribution.modulationInfOneNorm_gaussian_pos`, `TemperedDistribution.inModulationSpaceInfOne_gaussian_op`, `TemperedDistribution.ofPolyBound_gaussian_op_ne_zero`, `TemperedDistribution.modulationInfOneNorm_gaussian_op_pos`

**Sources**: [Gröchenig 2001](https://doi.org/10.1007/978-1-4612-0003-1), *Foundations of Time-Frequency Analysis*; [Nicola & Rodino 2010](https://doi.org/10.1007/978-3-7643-8512-5), *Global Pseudo-Differential Calculus on Euclidean Spaces*; [Folland 1989](https://doi.org/10.1515/9781400882427), *Harmonic Analysis in Phase Space*; [Feichtinger 2006](https://doi.org/10.1007/bf03549447), *Modulation Spaces: Looking Back and Ahead*; [Sjöstrand 1994](https://doi.org/10.4310/mrl.1994.v1.n2.a6), *An algebra of pseudodifferential operators*; [Toft 2003](https://doi.org/10.1016/j.jfa.2003.10.003), *Continuity properties for modulation spaces, with applications to pseudo-differential calculus—I*


### Continuous Sesquilinear Forms, Canonical Extensions, and Riesz Representation

`PaperLib.Analysis.WeylPhaseSpace.SesquilinearForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/WeylPhaseSpace/SesquilinearForm.lean) · 70 public theorems · 19 definitions · 1,468 lines

Jointly continuous sesquilinear forms on Schwartz spaces `𝓢(E, F)` (`ℂ`-linear in the first slot and conjugate-linear in the second slot), Hermitian symmetry, `L²` form norms, canonical extensions via double Hermite expansions, Riesz representation on `L²(ℝ^d; K)`, and projective tensor lifting to `𝓢(ℝ^{2d}, ℂ)`.

**Main declarations**

- `PhaseSpace.ContSesqForm` (`mk'`, `ofBound`, `toLinearMap`, `ext`, `ext_iff`, `continuous_uncurry_iff_exists_seminorm_bound`, `exists_seminorm_bound`, `continuous_apply`, `continuous_left`, `continuous_right`, `compCLM`, `precompLeft`, `precompRight`, `commutator`, `postcomp`)
- `PhaseSpace.ContSesqForm.IsHermitian` (`isHermitian_def`, `isHermitian_iff`, `IsHermitian.add`, `IsHermitian.sub`, `IsHermitian.neg`, `IsHermitian.smul_real`, `IsHermitian.compCLM`, `IsHermitian.I_smul_commutator`)
- `PhaseSpace.ContSesqForm.lpNorm` (`lpNorm_def`, `enorm_apply_le_lpNorm`, `lpNorm_le_iff`, `lpNorm_lt_top_iff`, `lpNorm_zero`, `lpNorm_neg`, `lpNorm_add_le`, `lpNorm_sub_le`, `lpNorm_smul`, `lpNorm_postcomp_le`)
- `PhaseSpace.ContSesqForm.extendVec` (`extendVec_smulVec`, `eq_of_smulVec`, `extendVec_eq_of_smulVec`, `extendVec_compCLM_smulVec`, `extendVec_precompLeft_smulVec`, `extendVec_precompRight_smulVec`, `extendVec_commutator_smulVec`, `isHermitian_extendVec`, `lpNorm_le_lpNorm_extendVec`, `lpNorm_extendVec_le_of_finiteDimensional`, `lpNorm_extendVec_complex`)
- `PhaseSpace.ContSesqForm.lpBoundedCLM` (`inner_lpBoundedCLM`, `norm_lpBoundedCLM_le`, `norm_lpBoundedCLM_eq`, `isSelfAdjoint_lpBoundedCLM`, `lpBoundedCLM_unique`)
- `SchwartzMap.phaseTensorMul`, `SchwartzMap.seminorm_phaseTensorMul_le`, `PhaseSpace.ContSesqForm.liftTensor`, `PhaseSpace.ContSesqForm.liftTensor_phaseTensorMul`, `PhaseSpace.ContSesqForm.liftTensor_unique`, `PhaseSpace.ContSesqForm.innerForm_lp_witness`

**Sources**: [Folland 1989](https://doi.org/10.1515/9781400882427), *Harmonic Analysis in Phase Space*; [Shubin 2001](https://doi.org/10.1007/978-3-642-56579-3), *Pseudodifferential Operators and Spectral Theory*; [Nicola & Rodino 2010](https://doi.org/10.1007/978-3-7643-8512-5), *Global Pseudo-Differential Calculus on Euclidean Spaces*; [Pool 1966](https://doi.org/10.1063/1.1704817), *Mathematical Aspects of the Weyl Correspondence*; [Daubechies 1980](https://doi.org/10.1007/bf01212710), *On the distributions corresponding to bounded operators in the Weyl quantization*


### Phase-Space Toeplitz Operators and Essential Self-Adjointness

`PaperLib.Analysis.WeylPhaseSpace.ToeplitzOperator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/WeylPhaseSpace/ToeplitzOperator.lean) · 15 public theorems · 7 definitions · 853 lines

Defines `PhaseSpace.toeplitzPMap a` on `L²(ℝ^d; K)` with Schwartz domain `schwartzSubmodule d K` for continuous symbols `a : ℝ^{2d} → (K →L[ℂ] K)` of at most quadratic growth, proves formal self-adjointness and a second-order harmonic-oscillator bound, and proves essential self-adjointness via Nelson's commutator theorem for `C^1` self-adjoint symbols satisfying `‖a z‖ ≤ C₀ (1 + ‖z‖²)` and `‖Df(z)‖ ≤ C₁ (1 + ‖z‖)`.

**Main declarations**

- `PhaseSpace.memLp_symbol_coherentTransform`, `PhaseSpace.toeplitzOpLp`, `PhaseSpace.toeplitzOpLp_def`, `PhaseSpace.toeplitzOpLp_add`, `PhaseSpace.toeplitzOpLp_smul`, `PhaseSpace.toeplitzPMap`, `PhaseSpace.toeplitzPMap_domain`, `PhaseSpace.toLp_mem_toeplitzPMap_domain`, `PhaseSpace.toeplitzPMap_apply`, `PhaseSpace.dense_toeplitzPMap_domain`, `PhaseSpace.inner_toeplitzPMap`, `PhaseSpace.isFormalAdjoint_toeplitzPMap`, `PhaseSpace.norm_toeplitzPMap_le`, `PhaseSpace.isEssentiallySelfAdjoint_toeplitzPMap`, `PhaseSpace.isSelfAdjoint_toeplitzPMap_closure`, `PhaseSpace.isEssentiallySelfAdjoint_toeplitzPMap_one_add_norm_sq`, `PhaseSpace.exists_toeplitzPMap_witness`.

**Sources**: [Wong 2002](https://doi.org/10.1007/978-3-0348-8217-0), *Wavelet Transforms and Localization Operators*; [Gröchenig 2001](https://doi.org/10.1007/978-1-4612-0003-1), *Foundations of Time-Frequency Analysis*; [Folland 1989](https://doi.org/10.1515/9781400882427), *Harmonic Analysis in Phase Space*; [Berger & Coburn 1987](https://doi.org/10.1090/s0002-9947-1987-0882716-4), *Toeplitz operators on the Segal-Bargmann space*; [Daubechies 1988](https://doi.org/10.1109/18.9761), *Time-frequency localization operators: a geometric phase space approach*


### Vector-Valued Schwartz Hermite Expansions and Polynomial-Growth Distributions

`PaperLib.Analysis.WeylPhaseSpace.VectorSchwartz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/WeylPhaseSpace/VectorSchwartz.lean) · 48 public theorems · 10 definitions · 979 lines

Vector-valued Schwartz space infrastructure for phase-space Weyl analysis:

1. Complex conjugation `SchwartzMap.conjCLE` on `𝓢(E, ℂ)` preserving `hermitePiSchwartz`.
2. Phase-space coordinate splitting `SchwartzMap.phaseCoordLIE` / `SchwartzMap.phaseCoordCLE` of `EuclideanSpace ℝ (Fin (2 * d))` into `EuclideanSpace ℝ (Fin d) × EuclideanSpace ℝ (Fin d)`.
3. Elementary Schwartz-vector tensors `SchwartzMap.smulVec` (`smulVecCLM`, `smulVecLeftCLM`) with seminorm and `L²` norm/inner-product factorization formulas.
4. Vector-valued Hermite expansions (`hermiteVecCoeffCLM`, `hasSum_hermite_expansion_vec`), Bochner integral commutation (`integral_clm_vec_eq_of_seminorm_integrable`, `integral_clm_eq_of_seminorm_integrable`), and `L²` density (`dense_schwartzSubmodule`, `dense_hermiteSpan_lp`) without separability assumptions on `K`.
5. Polynomial-growth functions (`TemperedDistribution.HasPolyBound`) and their tempered distributions (`TemperedDistribution.ofPolyBound`, `lineDerivOp_ofPolyBound`), with non-vacuity witnesses on `‖z‖ ^ 2` and `ℓ²(ℕ, ℂ)`.

**Main declarations**

- `SchwartzMap.conjCLE` with `conjCLE_apply`, `conjCLE_symm`, `conjCLE_conjCLE`, `conjCLE_smul_complex`, `conjCLE_hermitePiSchwartz`
- `SchwartzMap.phaseCoordLIE`, `SchwartzMap.phaseCoordCLE` with `phaseCoordCLE_apply`, `phaseCoordCLE_symm_apply`, `norm_sq_phaseCoordCLE`, `measurePreserving_phaseCoordCLE`, `measurePreserving_phaseCoordCLE_symm`
- `SchwartzMap.smulVec`, `SchwartzMap.smulVecCLM`, `SchwartzMap.smulVecLeftCLM` with `smulVec_apply`, `seminorm_smulVec_le`, `inner_toLp_smulVec`, `norm_toLp_smulVec`
- `SchwartzMap.hermiteVecCoeffCLM` with `hermiteVecCoeffCLM_apply`, `hermiteVecCoeffCLM_smulVec`, `exists_pow_mul_norm_hermiteVecCoeffCLM_le`, `SchwartzMap.hasSum_hermite_expansion_vec`, `SchwartzMap.integral_clm_vec_eq_of_seminorm_integrable`, `SchwartzMap.integral_clm_eq_of_seminorm_integrable`, `SchwartzMap.schwartzSubmodule`, `SchwartzMap.mem_schwartzSubmodule_iff`, `SchwartzMap.dense_schwartzSubmodule`, `SchwartzMap.dense_hermiteSpan_lp`
- `TemperedDistribution.HasPolyBound`, `TemperedDistribution.hasPolyBound_def`, `TemperedDistribution.HasPolyBound.of_contDiff_two_bound`, `TemperedDistribution.ofPolyBound`, `TemperedDistribution.ofPolyBound_apply`, `TemperedDistribution.lineDerivOp_ofPolyBound`, `TemperedDistribution.ofPolyBound_norm_sq_ne_zero`, `SchwartzMap.hermiteVecCoeffCLM_lp_single_ne_zero`

**Sources**: [Folland 1989](https://doi.org/10.1515/9781400882427), *Harmonic Analysis in Phase Space*; [Gröchenig 2001](https://doi.org/10.1007/978-1-4612-0003-1), *Foundations of Time-Frequency Analysis*; [Shubin 1987](https://doi.org/10.1007/978-3-642-96854-9), *Pseudodifferential Operators and Spectral Theory*; [Bargmann 1961](https://doi.org/10.1002/cpa.3160140303), *On a Hilbert space of analytic functions and an associated integral transform. Part I*; [Bargmann 1962](https://doi.org/10.1073/pnas.48.2.199), *Remarks on a Hilbert Space of Analytic Functions*


### Phase-Space Symplectic Form, Canonical Observables, and the Weyl Group

`PaperLib.Analysis.WeylPhaseSpace.WeylGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/WeylPhaseSpace/WeylGroup.lean) · 43 public theorems · 8 definitions · 1,400 lines

This module develops the Weyl representation on Schwartz space `𝓢(E, F)` and on `L²(E, K)` for `E := EuclideanSpace ℝ (Fin d)`, together with canonical observables:

1. `PhaseSpace.sympForm`: standard symplectic form `σ((x, ξ), (y, η)) = ⟪x, η⟫_ℝ - ⟪y, ξ⟫_ℝ`.
2. `SchwartzMap.posOpCLM`, `SchwartzMap.momOpCLM`, `SchwartzMap.sympOpCLM`: canonical position, momentum, and symplectic operators with CCR and formal `L²` symmetry.
3. `SchwartzMap.weylOpFun`, `SchwartzMap.weylOpCLE`: projective Weyl representation on `𝓢(E, F)` with cocycle, conjugation of canonical observables, strong continuity, and directional slope differentiability at `0`.
4. `MeasureTheory.Lp.weylOpLp`: unitary Weyl representation on `Lp K 2 volume`.

**Main declarations**

- `PhaseSpace.sympForm`, `PhaseSpace.sympForm_apply`, `PhaseSpace.sympForm_self`, `PhaseSpace.sympForm_skew`, `PhaseSpace.sympForm_add_left`, `PhaseSpace.sympForm_add_right`, `PhaseSpace.sympForm_smul_left`, `PhaseSpace.sympForm_smul_right`, `PhaseSpace.sympForm_neg_left`, `PhaseSpace.sympForm_neg_right`, `PhaseSpace.sympForm_zero_left`, `PhaseSpace.sympForm_zero_right`
- `SchwartzMap.posOpCLM`, `SchwartzMap.momOpCLM`, `SchwartzMap.sympOpCLM`, `SchwartzMap.posOpCLM_apply`, `SchwartzMap.momOpCLM_apply`, `SchwartzMap.sympOpCLM_apply`, `SchwartzMap.sympOpCLM_add`, `SchwartzMap.sympOpCLM_smul`, `SchwartzMap.sympOpCLM_neg`, `SchwartzMap.sympOpCLM_zero`, `SchwartzMap.sympOpCLM_single_zero`, `SchwartzMap.sympOpCLM_zero_single`, `SchwartzMap.sympOpCLM_eq_sum`, `SchwartzMap.posOpCLM_momOpCLM_comm`, `SchwartzMap.sympOpCLM_comm`, `SchwartzMap.integral_inner_posOpCLM`, `SchwartzMap.integral_inner_momOpCLM`, `SchwartzMap.integral_inner_sympOpCLM`
- `SchwartzMap.weylOpFun`, `SchwartzMap.weylOpFun_apply`, `SchwartzMap.weylOpCLE`, `SchwartzMap.weylOpCLE_apply`, `SchwartzMap.weylOpCLE_zero`, `SchwartzMap.weylOpCLE_symm`, `SchwartzMap.weylOpCLE_apply_weylOpCLE`, `SchwartzMap.weylOpCLE_postcompCLM`, `SchwartzMap.weylOpCLE_posOpCLM_weylOpCLE_neg`, `SchwartzMap.weylOpCLE_momOpCLM_weylOpCLE_neg`, `SchwartzMap.weylOpCLE_sympOpCLM_weylOpCLE_neg`, `SchwartzMap.continuous_weylOpCLE_apply`, `SchwartzMap.tendsto_slope_weylOpCLE_neg`, `SchwartzMap.weylOpCLE_neg_add_smul`
- `MeasureTheory.Lp.weylOpLp`, `MeasureTheory.Lp.coeFn_weylOpLp`, `MeasureTheory.Lp.weylOpLp_toLp`, `MeasureTheory.Lp.weylOpLp_zero`, `MeasureTheory.Lp.weylOpLp_symm`, `MeasureTheory.Lp.weylOpLp_apply_weylOpLp`

**Sources**: [Folland 1989](https://doi.org/10.1515/9781400882427), *Harmonic Analysis in Phase Space*; [de Gosson 2011](https://doi.org/10.1007/978-3-7643-9992-4), *Symplectic Methods in Harmonic Analysis and in Mathematical Physics*; [Ali, Antoine & Gazeau 2000](https://doi.org/10.1007/978-1-4612-1258-4), *Coherent States, Wavelets and Their Generalizations*; [Pool 1966](https://doi.org/10.1063/1.1704817), *Mathematical Aspects of the Weyl Correspondence*; [Howe 1980](https://doi.org/10.1016/0022-1236(80)90064-6), *Quantum mechanics and partial differential equations*; [von Neumann 1931](https://doi.org/10.1007/bf01457956), *Die Eindeutigkeit der Schrödingerschen Operatoren*


### Weyl Quantization of Tempered Distributions

`PaperLib.Analysis.WeylPhaseSpace.WeylQuantization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/WeylPhaseSpace/WeylQuantization.lean) · 23 public theorems · 1 definitions · 728 lines

This module defines the Weyl quantization continuous sesquilinear form `TemperedDistribution.weylForm`, associating a jointly continuous sesquilinear form `op^w(f)` on `𝓢(EuclideanSpace ℝ (Fin d), ℂ)` to any `f : 𝓢'(EuclideanSpace ℝ (Fin (2 * d)), G)`:

1. **Weyl quantization form**: `TemperedDistribution.weylForm` with evaluation `weylForm_apply` (`weylForm f φ ψ = f (SchwartzMap.wignerSchwartz φ ψ)`) and `ℂ`-linearity (`weylForm_zero`, `weylForm_add`, `weylForm_neg`, `weylForm_sub`, `weylForm_smul`).
2. **Hermitian characterization**: `TemperedDistribution.weylForm_isHermitian_iff`, showing `(weylForm f).IsHermitian ↔ ∀ Φ, f (conjCLE _ Φ) = star (f Φ)`, and specialization `weylForm_ofPolyBound_isHermitian` to pointwise self-adjoint polynomially bounded symbols.
3. **Phase-space covariance and derivative intertwining**: `translateForm_weylForm`, `translatePhaseForm_weylForm`, `phaseDeriv_weylForm`, `phaseCoordDeriv_weylForm`, and `iteratedPhaseCoordDeriv_weylForm`.
4. **Canonical symbols**: evaluation on constants (`weylForm_const`, `weylForm_one`), position coordinates (`weylForm_posCoord`), and momentum coordinates (`weylForm_momCoord`).
5. **Non-vacuity witnesses**: `weylForm_one_ne_zero`, `weylForm_posCoord_ne_zero`, `weylForm_momCoord_ne_zero`, and `weylForm_id_op_witness`.

**Main declarations**

- `TemperedDistribution.weylForm`, `TemperedDistribution.weylForm_apply`, `TemperedDistribution.weylForm_zero`, `TemperedDistribution.weylForm_add`, `TemperedDistribution.weylForm_neg`, `TemperedDistribution.weylForm_sub`, `TemperedDistribution.weylForm_smul`
- `TemperedDistribution.weylForm_isHermitian_iff`, `TemperedDistribution.weylForm_ofPolyBound_isHermitian`
- `TemperedDistribution.translateForm_weylForm`, `TemperedDistribution.translatePhaseForm_weylForm`, `TemperedDistribution.phaseDeriv_weylForm`, `TemperedDistribution.phaseCoordDeriv_weylForm`, `TemperedDistribution.iteratedPhaseCoordDeriv_weylForm`
- `TemperedDistribution.hasPolyBound_posCoord`, `TemperedDistribution.hasPolyBound_momCoord`, `TemperedDistribution.weylForm_const`, `TemperedDistribution.weylForm_one`, `TemperedDistribution.weylForm_posCoord`, `TemperedDistribution.weylForm_momCoord`
- `TemperedDistribution.weylForm_one_ne_zero`, `TemperedDistribution.weylForm_posCoord_ne_zero`, `TemperedDistribution.weylForm_momCoord_ne_zero`, `TemperedDistribution.weylForm_id_op_witness`

**Sources**: [Folland 1989](https://doi.org/10.1515/9781400882427), *Harmonic Analysis in Phase Space*; [de Gosson 2011](https://doi.org/10.1007/978-3-7643-9992-4), *Symplectic Methods in Harmonic Analysis and in Mathematical Physics*; [Dubin, Hennings & Smith 2000](https://doi.org/10.1142/4140), *Mathematical Aspects of Weyl Quantization and Phase*; [Pool 1966](https://doi.org/10.1063/1.1704817), *Mathematical Aspects of the Weyl Correspondence*; [Hörmander 1979](https://doi.org/10.1002/cpa.3160320304), *The Weyl calculus of pseudo-differential operators*; [Daubechies 1980](https://doi.org/10.1007/bf01212710), *On the distributions corresponding to bounded operators in the Weyl quantization*


### Partial Fourier Transform and the Cross-Wigner Schwartz Transform

`PaperLib.Analysis.WeylPhaseSpace.WignerTransform` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/WeylPhaseSpace/WignerTransform.lean) · 28 public theorems · 9 definitions · 1,307 lines

This module develops the partial Fourier transform in the second variable on product Schwartz spaces and the cross-Wigner transform `SchwartzMap.wignerSchwartz` on phase space:

1. **Partial Fourier transform on product Schwartz spaces**: `SchwartzMap.partialFourierSndCLM` and `SchwartzMap.partialFourierInvSndCLM` on `𝓢(E₁ × E₂, F)` with mutual inversion when `F` is complete and tensor factorization `partialFourierSndCLM_prodMul`.
2. **Cross-Wigner Schwartz transform**: the midpoint-difference shear `SchwartzMap.wignerShear` and the cross-Wigner function `SchwartzMap.wignerSchwartz` mapping `𝓢(ℝ^d, ℂ) × 𝓢(ℝ^d, ℂ)` into `𝓢(ℝ^{2d}, ℂ)`, with explicit integral representation, sesquilinearity, joint Schwartz seminorm continuity, dense linear span (`continuousLinearMap_ext_wignerSchwartz`), conjugation symmetry, marginal integral, Moyal orthogonality, Weyl shift covariance, and the canonical symplectic commutator derivative identity.

**Main declarations**

- `SchwartzMap.partialFourierSndCLM`, `SchwartzMap.partialFourierInvSndCLM` with `partialFourierSndCLM_apply`, `partialFourierInvSndCLM_apply`, `partialFourierInvSndCLM_comp_partialFourierSndCLM`, `partialFourierSndCLM_comp_partialFourierInvSndCLM`, `partialFourierSndCLM_prodMul`
- `SchwartzMap.wignerShear` (`wignerShear_apply`, `wignerShear_symm_apply`)
- `SchwartzMap.wignerSchwartz` with `wignerSchwartz_apply`, `wignerSchwartz_phaseCoordCLE_symm`, `wignerSchwartz_add_left`, `wignerSchwartz_smul_left`, `wignerSchwartz_sub_left`, `wignerSchwartz_neg_left`, `wignerSchwartz_zero_left`, `wignerSchwartz_add_right`, `wignerSchwartz_smul_right`, `wignerSchwartz_sub_right`, `wignerSchwartz_neg_right`, `wignerSchwartz_zero_right`, `exists_seminorm_wignerSchwartz_le`, `continuous_wignerSchwartz`, `continuousLinearMap_ext_wignerSchwartz`
- `SchwartzMap.conjCLE_wignerSchwartz`, `SchwartzMap.integral_wignerSchwartz`, `SchwartzMap.integral_conj_mul_wignerSchwartz`, `SchwartzMap.wignerSchwartz_weylOpCLE_neg`, `SchwartzMap.wignerSchwartz_sympOpCLM_comm`, `SchwartzMap.wignerSchwartz_hermitePiSchwartz_zero_ne_zero`

**Sources**: [Folland 1989](https://doi.org/10.1515/9781400882427), *Harmonic Analysis in Phase Space*; [Gröchenig 2001](https://doi.org/10.1007/978-1-4612-0003-1), *Foundations of Time-Frequency Analysis*; [de Gosson 2011](https://doi.org/10.1007/978-3-7643-9992-4), *Symplectic Methods in Harmonic Analysis and in Mathematical Physics*; [Pool 1966](https://doi.org/10.1063/1.1704817), *Mathematical Aspects of the Weyl Correspondence*; [Grossmann, Loupias & Stein 1968](https://doi.org/10.5802/aif.305), *An algebra of pseudo-differential operators and quantum mechanics in phase space*


