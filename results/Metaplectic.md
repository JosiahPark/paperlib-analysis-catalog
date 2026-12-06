# Metaplectic

Area `PaperLib.Analysis.Metaplectic` of DeepMind's PaperLib: 8 modules, 387 public theorems, 58 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Metaplectic` | 1 | Multidimensional Time-Frequency Shifts, Tempered Kernels, and Metaplectic Operators |
| `Irreducibility` | 9 | Topological Irreducibility, Integrable Eigendistributions, and Distributional Schur Lemma |
| `Operator` | 48 | Metaplectic Operators via Five-Shear Symplectic Factorizations |
| `OperatorLaws` | 28 | Projective Group Laws, Dilations, Tensor Products, and Symmetries of Metaplectic Operators |
| `QuadraticChirp` | 54 | Multidimensional Quadratic Chirps and Upper-Shear Metaplectic Generators |
| `SchwartzKernel` | 52 | Sum-Indexed Schwartz Tensor Products, Tempered Kernel Theorems, and Invariant Distributions |
| `SymplecticDecomp` | 31 | Symplectic Group Factorizations and Real Orthogonal Unitary SVD |
| `TimeFrequencyShift` | 164 | Phase-Space Geometry and Symmetric Time-Frequency Shifts |

### Multidimensional Time-Frequency Shifts, Tempered Kernels, and Metaplectic Operators

`PaperLib.Analysis.Metaplectic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Metaplectic.lean) · 1 public theorems · 0 definitions · 79 lines

Umbrella module re-exporting the reusable Layer 3 metaplectic harmonic analysis infrastructure:

- `PaperLib.Analysis.Metaplectic.TimeFrequencyShift`: phase-space geometry on `EuclideanSpace ℝ (ι ⊕ ι)`, standard symplectic form, symmetric time-frequency shifts on `𝓢`, `Lᵖ`, and `𝓢'`, projective representation laws, orbit continuity, faithfulness, and tensor-product factorization.
- `PaperLib.Analysis.Metaplectic.SchwartzKernel`: sum-indexed Schwartz and `L²` tensor products, completed projective tensor isomorphism, multi-space tensor density, sequential vs topological weak* continuity, linear and bilinear tempered Schwartz kernel theorems, and characterization of translation- and modulation-invariant tempered distributions.
- `PaperLib.Analysis.Metaplectic.QuadraticChirp`: multidimensional symmetric quadratic chirp automorphisms and Fourier-conjugated upper-shear generators on `𝓢`, `L²`, and `𝓢'`.
- `PaperLib.Analysis.Metaplectic.Operator`: generator intertwining and explicit five-shear construction of compatible metaplectic automorphisms on `𝓢`, `L²`, and `𝓢'` for every symplectic matrix `A ∈ Sp(ι, ℝ)`.
- `PaperLib.Analysis.Metaplectic.Irreducibility`: topological cyclicity of nonzero Schwartz vectors under symmetric time-frequency shifts, nonexistence of nonzero `Lᵖ` eigendistributions (`1 ≤ p < ∞`), the distributional Schur lemma, and projective uniqueness of unitary metaplectic intertwiners.

**Main declarations**

- `Metaplectic.existsUnique_eq_smul_metaplecticLp_of_intertwine`: projective uniqueness of any unitary metaplectic intertwiner `U : L² ≃ₗᵢ[ℂ] L²` for `A : Matrix.symplecticGroup ι ℝ` up to a unimodular scalar `c : ℂ` (`‖c‖ = 1`), and its Schwartz-space restriction `Metaplectic.metaplecticSchwartz A`.

**Literature-linked results**

- *theorem, close match* — Formalized theorems in Metaplectic. (1 declaration; Cordero & Nicola 2007)

**Sources**: [Gröchenig 2001](https://doi.org/10.1007/978-1-4612-0003-1), *Foundations of Time-Frequency Analysis*; [Cordero & Nicola 2007](https://doi.org/10.1016/j.jfa.2007.09.015), *Metaplectic representation on Wiener amalgam spaces and applications to the Schrödinger equation*


### Topological Irreducibility, Integrable Eigendistributions, and Distributional Schur Lemma

`PaperLib.Analysis.Metaplectic.Irreducibility` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Metaplectic/Irreducibility.lean) · 9 public theorems · 2 definitions · 1,363 lines

This module establishes the irreducibility and uniqueness theorems for the projective unitary representation of phase space `EuclideanSpace ℝ (ι ⊕ ι)` by symmetric time-frequency shifts `ρ(z)` on `𝓢(EuclideanSpace ℝ ι, ℂ)`, `Lp ℂ p (volume : Measure (EuclideanSpace ℝ ι))`, and `𝓢'(EuclideanSpace ℝ ι, ℂ)`:

1. **Topological cyclicity of symmetric time-frequency shifts**: for every nonzero Schwartz function `F₀ ∈ 𝓢(EuclideanSpace ℝ ι, ℂ)`, the `ℂ`-linear span of its orbit `{ tfShiftSchwartz z F₀ | z ∈ EuclideanSpace ℝ (ι ⊕ ι) }` is dense in the Fréchet space `𝓢(EuclideanSpace ℝ ι, ℂ)` and norm-dense in `Lp ℂ 2 volume`. Consequently, any continuous `ℂ`-linear map out of `𝓢(EuclideanSpace ℝ ι, ℂ)` into a Hausdorff space that vanishes on the orbit of a single nonzero Schwartz vector is identically zero.
2. **Absence of nonzero integrable eigendistributions**: for `1 ≤ p < ∞`, no nonzero `Lᵖ` function is an eigendistribution of any nontrivial symmetric time-frequency shift `tfShiftTempered z` (`z ≠ 0`), and the only eigenvalue at `z = 0` is `1`.
3. **Distributional Schur lemma and projective uniqueness of unitary intertwiners**: every continuous `ℂ`-linear operator `T₀ : 𝓢(E_ι, ℂ) →L[ℂ] 𝓢'(E_ι, ℂ)` commuting with all symmetric time-frequency shifts is a unique scalar multiple of the canonical embedding `𝓢(E_ι, ℂ) ↪ 𝓢'(E_ι, ℂ)`. Consequently, every unitary (`L²` isometric) automorphism commuting with all `tfShiftLp 2 z` is a unique unimodular scalar multiple of the identity, and any two unitary automorphisms implementing the same conjugation action on `tfShiftLp 2` differ by a unique unimodular scalar.
4. **Non-vacuity and separation witnesses** on `EuclideanSpace ℝ (Fin 1)`.

**Main declarations**

- `Metaplectic.dense_span_tfShiftSchwartz`, `Metaplectic.dense_span_tfShiftLp`, `Metaplectic.continuousLinearMap_eq_zero_of_apply_tfShiftSchwartz_eq_zero`
- `Metaplectic.eq_zero_and_eq_one_of_tfShiftTempered_eq_smul_of_lp`
- `Metaplectic.existsUnique_eq_smul_toTemperedDistribution_of_commute_tfShift`, `Metaplectic.existsUnique_eq_smul_id_of_commute_tfShiftLp`, `Metaplectic.existsUnique_eq_smul_of_intertwine_tfShiftLp`
- `Metaplectic.toTemperedDistributionCLM_commute_tfShift_fin_one`, `Metaplectic.translateSchwartz_not_commute_tfShift_fin_one`

**Sources**: [de Gosson 2006](https://doi.org/10.1007/3-7643-7575-2), *Symplectic Geometry and Quantum Mechanics*; [Reed & Simon 1972](https://doi.org/10.1016/b978-0-12-585001-8.x5001-6), *Methods of Modern Mathematical Physics*; [Gröchenig 2001](https://doi.org/10.1007/978-1-4612-0003-1), *Foundations of Time-Frequency Analysis*; [Lion & Vergne 1980](https://doi.org/10.1007/978-1-4684-9154-8), *The Weil representation, Maslov index and Theta series*; [Weil 1964](https://doi.org/10.1007/bf02391012), *Sur certains groupes d'opérateurs unitaires*


### Metaplectic Operators via Five-Shear Symplectic Factorizations

`PaperLib.Analysis.Metaplectic.Operator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Metaplectic/Operator.lean) · 48 public theorems · 4 definitions · 967 lines

This module constructs metaplectic operators `Â` on `𝓢(EuclideanSpace ℝ ι, ℂ)`, `Lp ℂ 2 (volume : Measure (EuclideanSpace ℝ ι))`, and `𝓢'(EuclideanSpace ℝ ι, ℂ)` for every real symplectic matrix `A : Matrix.symplecticGroup ι ℝ`, intertwining symmetric time-frequency shifts with the natural linear symplectic action on phase space `EuclideanSpace ℝ (ι ⊕ ι)`: `Â ρ(z) Â⁻¹ = ρ(A z)`.

**Main declarations**

- Phase-space actions (`Metaplectic`): `stdSymplecticMatrix_mem_symplecticGroup`, `toEuclideanLin_J`, `toEuclideanLin_lowerSymplecticShear`, `toEuclideanLin_upperSymplecticShear`.
- Generator intertwining (`Metaplectic`): `chirpSchwartz_tfShiftSchwartz_conj`, `chirpLp_tfShiftLp_conj`, `chirpTempered_tfShiftTempered_conj`, `fourier_tfShiftSchwartz_conj`, `fourierInv_tfShiftSchwartz_conj`, `fourier_tfShiftLp_conj`, `fourierInv_tfShiftLp_conj`, `fourier_tfShiftTempered_conj`, `fourierInv_tfShiftTempered_conj`, `upperChirpSchwartz_tfShiftSchwartz_conj`, `upperChirpLp_tfShiftLp_conj`, `upperChirpTempered_tfShiftTempered_conj`.
- Five-shear metaplectic operators (`Metaplectic`): `metaplecticSchwartz`, `metaplecticLp`, `metaplecticTempered`, `metaplecticLp_norm_eq`, `metaplecticTempered_apply`, `metaplecticTempered_symm_apply`.
- Multi-space embedding compatibility (`Metaplectic`): `toLp_metaplecticSchwartz`, `toLp_metaplecticSchwartz_symm`, `toTemperedDistribution_metaplecticSchwartz`, `toTemperedDistribution_metaplecticSchwartz_symm`, `toTemperedDistribution_metaplecticLp`, `toTemperedDistribution_metaplecticLp_symm`.
- Stone–von Neumann intertwining and existence (`Metaplectic`): `metaplecticSchwartz_tfShiftSchwartz_conj`, `metaplecticSchwartz_tfShiftSchwartz`, `metaplecticSchwartz_symm_tfShiftSchwartz`, `metaplecticSchwartz_symm_tfShiftSchwartz_conj`, `metaplecticLp_tfShiftLp_conj`, `metaplecticLp_tfShiftLp`, `metaplecticLp_symm_tfShiftLp`, `metaplecticLp_symm_tfShiftLp_conj`, `metaplecticTempered_tfShiftTempered_conj`, `metaplecticTempered_tfShiftTempered`, `metaplecticTempered_symm_tfShiftTempered`, `metaplecticTempered_symm_tfShiftTempered_conj`, `exists_metaplectic_intertwiner`.
- Non-vacuity witnesses (`Metaplectic`): `metaplecticSchwartz_ne_refl_of_ne_one`, `metaplecticLp_ne_refl_of_ne_one`, `metaplecticTempered_ne_refl_of_ne_one`, `metaplecticSchwartz_fin_one_stdSymplecticMatrix_witness`.

**Sources**: [de Gosson 2006](https://doi.org/10.1007/3-7643-7575-2), *Symplectic Geometry and Quantum Mechanics*; [Gröchenig 2001](https://doi.org/10.1007/978-1-4612-0003-1), *Foundations of Time-Frequency Analysis*; [Lion & Vergne 1980](https://doi.org/10.1007/978-1-4684-9154-8), *The Weil representation, Maslov index and Theta series*; [Weil 1964](https://doi.org/10.1007/bf02391012), *Sur certains groupes d'opérateurs unitaires*; [de Gosson 2011](https://doi.org/10.1007/978-3-7643-9992-4), *Symplectic Methods in Harmonic Analysis and in Mathematical Physics*


### Projective Group Laws, Dilations, Tensor Products, and Symmetries of Metaplectic Operators

`PaperLib.Analysis.Metaplectic.OperatorLaws` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Metaplectic/OperatorLaws.lean) · 28 public theorems · 8 definitions · 1,120 lines

This module establishes the core operator laws of the `L²` metaplectic representation `Metaplectic.metaplecticLp` on `Lp ℂ 2 (volume : Measure (EuclideanSpace ℝ ι))`:

1. **Unitary linear dilations and spatial reflection**: `Metaplectic.dilateLinearIsometryEquivLp` (`f ↦ |det L|^{-1/2} f(L⁻¹ ·)`) and `Metaplectic.reflectEuclideanLp` (`f ↦ f(-·)`), together with their exact intertwining laws with symmetric time-frequency shifts `tfShiftLp 2`.
2. **Projective group laws and generator identifications**: via distributional Schur uniqueness (`Metaplectic.existsUnique_eq_smul_of_intertwine_tfShiftLp`), `metaplecticLp` satisfies `Â_{A B} = c • (Â_A ∘ Â_B)` and `Â_{A⁻¹} = c • Â_A⁻¹` up to unimodular scalars, and recovers `chirpLp`, `upperChirpLp`, `Lp.fourierTransformₗᵢ`, its inverse, `dilateLinearIsometryEquivLp`, and `reflectEuclideanLp` on the corresponding elementary symplectic matrices.
3. **Block-diagonal tensor products and partial Fourier transform**: `Metaplectic.lpTensor_eq_zero_iff`, `Metaplectic.lpTensor_tfShiftLp`, `Metaplectic.blockDiagSymplectic`, the tensor product law `Metaplectic.metaplecticLp_blockDiagSymplectic_lpTensor_eq_smul`, and the unitary partial Fourier transform `Metaplectic.partialFourierLp` on `EuclideanSpace ℝ (ι₁ ⊕ ι₂)`.
4. **Complex conjugation involution**: `Metaplectic.conjSymplectic` and `Metaplectic.star_metaplecticLp_eq_smul`.

**Main declarations**

- Dilations and reflection (`Metaplectic`): `dilateLinearIsometryEquivLp`, `coeFn_dilateLinearIsometryEquivLp`, `dilateLinearIsometryEquivLp_symm`, `dilateLinearIsometryEquivLp_tfShiftLp_conj`, `reflectEuclideanLp`, `coeFn_reflectEuclideanLp`, `reflectEuclideanLp_tfShiftLp_conj`.
- Projective laws and generators (`Metaplectic`): `metaplecticLp_mul_eq_smul`, `metaplecticLp_inv_eq_smul`, `metaplecticLp_one_eq_smul`, `metaplecticLp_lowerSymplecticShear_eq_smul`, `metaplecticLp_upperSymplecticShear_eq_smul`, `metaplecticLp_stdSymplecticMatrix_eq_smul`, `metaplecticLp_J_eq_smul`, `metaplecticLp_symplecticDiag_eq_smul`, `metaplecticLp_neg_one_eq_smul`.
- Tensor products and partial Fourier (`Metaplectic`): `lpTensor_eq_zero_iff`, `lpTensor_tfShiftLp`, `blockDiagSymplectic`, `blockDiagSymplectic_mem_symplecticGroup`, `metaplecticLp_blockDiagSymplectic_lpTensor_eq_smul`, `partialFourierSymplectic`, `partialFourierSymplectic_mem_symplecticGroup`, `partialFourierLp`, `partialFourierLp_lpTensor`, `partialFourierLp_tfShiftLp_conj`.
- Complex conjugation (`Metaplectic`): `conjSymplectic`, `conjSymplectic_mem_symplecticGroup`, `conjSymplectic_symplecticUnitary`, `star_metaplecticLp_eq_smul`.

**Sources**: [de Gosson 2006](https://doi.org/10.1007/3-7643-7575-2), *Symplectic Geometry and Quantum Mechanics*; [Gröchenig 2001](https://doi.org/10.1007/978-1-4612-0003-1), *Foundations of Time-Frequency Analysis*; [Lion & Vergne 1980](https://doi.org/10.1007/978-1-4684-9154-8), *The Weil representation, Maslov index and Theta series*; [Weil 1964](https://doi.org/10.1007/bf02391012), *Sur certains groupes d'opérateurs unitaires*; [de Gosson 2011](https://doi.org/10.1007/978-3-7643-9992-4), *Symplectic Methods in Harmonic Analysis and in Mathematical Physics*


### Multidimensional Quadratic Chirps and Upper-Shear Metaplectic Generators

`PaperLib.Analysis.Metaplectic.QuadraticChirp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Metaplectic/QuadraticChirp.lean) · 54 public theorems · 8 definitions · 687 lines

This module develops multidimensional quadratic chirp multipliers `γ_C(t) = exp(π i ∑_{i, j} t_i C_{i j} t_j) = exp(π i ⟪t, C t⟫)` on finite-dimensional real Euclidean spaces `EuclideanSpace ℝ ι` indexed by any finite type `ι`, together with their compatible actions on Schwartz space `𝓢(EuclideanSpace ℝ ι, ℂ)`, `L²(EuclideanSpace ℝ ι, ℂ)`, and the tempered dual `𝓢'(EuclideanSpace ℝ ι, ℂ)`.

**Main declarations**

- `Metaplectic.quadraticChirpFun`, `Metaplectic.quadraticChirpFun_def`, `Metaplectic.quadraticChirpFun_apply`, `Metaplectic.quadraticChirpFun_eq_inner`: the quadratic chirp multiplier `t ↦ exp(π i ∑_{i, j} t_i C_{i j} t_j)` and its Euclidean inner product form.
- `Metaplectic.norm_quadraticChirpFun`, `Metaplectic.quadraticChirpFun_zero`, `Metaplectic.quadraticChirpFun_add`, `Metaplectic.quadraticChirpFun_neg`, `Metaplectic.star_quadraticChirpFun`, `Metaplectic.quadraticChirpFun_eval_neg`, `Metaplectic.hasTemperateGrowth_quadraticChirpFun`, `Metaplectic.quadraticChirpFun_mul_neg_sub`: algebraic, temperate-growth, and symmetric quadratic difference identities for `quadraticChirpFun`.
- `Metaplectic.chirpSchwartz`, `Metaplectic.chirpLp`, `Metaplectic.chirpTempered`: quadratic chirp automorphisms on `𝓢(EuclideanSpace ℝ ι, ℂ)`, `Lp ℂ 2 (volume : Measure (EuclideanSpace ℝ ι))`, and `𝓢'(EuclideanSpace ℝ ι, ℂ)`, with compatibility theorems `Metaplectic.toLp_chirpSchwartz`, `Metaplectic.toTemperedDistribution_chirpSchwartz`, and `Metaplectic.toTemperedDistribution_chirpLp`.
- `Metaplectic.upperChirpSchwartz`, `Metaplectic.upperChirpLp`, `Metaplectic.upperChirpTempered`: upper-shear generators `𝔘_B = 𝓕 ∘ ℭ_{-B} ∘ 𝓕⁻¹` on `𝓢`, `L²`, and `𝓢'`, together with group laws and compatibility theorems `Metaplectic.toLp_upperChirpSchwartz`, `Metaplectic.toTemperedDistribution_upperChirpSchwartz`, and `Metaplectic.toTemperedDistribution_upperChirpLp`.
- `Metaplectic.chirpSchwartz_one_ne_refl`, `Metaplectic.chirpSchwartz_fin_one_nonvacuity`: non-vacuity witnesses showing `chirpSchwartz 1 ≠ ContinuousLinearEquiv.refl ℂ _` and `chirpSchwartz 0 = ContinuousLinearEquiv.refl ℂ _`.

**Sources**: [Gröchenig 2001](https://doi.org/10.1007/978-1-4612-0003-1), *Foundations of Time-Frequency Analysis*; [de Gosson 2006](https://doi.org/10.1007/3-7643-7575-2), *Symplectic Geometry and Quantum Mechanics*; [Lion & Vergne 1980](https://doi.org/10.1007/978-1-4684-9154-8), *The Weil representation, Maslov index and Theta series*; [Weil 1964](https://doi.org/10.1007/bf02391012), *Sur certains groupes d'opérateurs unitaires*; [de Gosson 2011](https://doi.org/10.1007/978-3-7643-9992-4), *Symplectic Methods in Harmonic Analysis and in Mathematical Physics*


### Sum-Indexed Schwartz Tensor Products, Tempered Kernel Theorems, and Invariant Distributions

`PaperLib.Analysis.Metaplectic.SchwartzKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Metaplectic/SchwartzKernel.lean) · 52 public theorems · 10 definitions · 1,209 lines

This module develops the sum-indexed tensor-product, density, tempered Schwartz kernel, and invariance infrastructure on finite-dimensional real Euclidean spaces `EuclideanSpace ℝ ι`:

1. **Sum-indexed tensor products on `𝓢` and `L²`**: measure preservation `Metaplectic.measurePreserving_sumEquivProd` for `EuclideanSpace.sumEquivProd`, the Schwartz tensor product `Metaplectic.sumTensor` with its algebraic, vanishing, and continuity API, and the Hilbert `L²` tensor product `Metaplectic.lpTensor` satisfying `‖lpTensor f g‖ = ‖f‖ * ‖g‖` and compatibility with `SchwartzMap.toLp`.
2. **Completed projective tensor isomorphism and multi-space density**: transporting `SchwartzMap.completedProjectiveTensorCLE` to arbitrary finite index types yields `Metaplectic.completedProjectiveTensorSumCLE`, giving density of elementary tensor spans in `𝓢(EuclideanSpace ℝ (ι₁ ⊕ ι₂), ℂ)`, `L²(EuclideanSpace ℝ (ι₁ ⊕ ι₂), ℂ)`, and weak* density in `𝓢'(EuclideanSpace ℝ (ι₁ ⊕ ι₂), ℂ)` via weak* density of `𝓢` in `𝓢'` (`Metaplectic.dense_range_toTemperedDistributionCLM`, proved from unconditional Hermite expansions).
3. **Sequential-topological weak* continuity and Tempered Schwartz Kernel Theorems**: equivalence between continuity and sequential weak* continuity for maps `𝓢(E, ℂ) → 𝓢'(F, ℂ)`, the linear tempered Schwartz kernel isomorphism `Metaplectic.schwartzKernelEquiv`, and the bilinear extension and kernel theorems `Metaplectic.existsUnique_linearExtension_of_bilinear` and `Metaplectic.existsUnique_kernel_of_bilinear`.
4. **Translation-invariant and modulation-invariant tempered distributions**: exact characterizations on any finite-dimensional real inner product space `E` showing that translation-invariant tempered distributions are scalar multiples of Lebesgue measure and modulation-invariant tempered distributions are scalar multiples of `TemperedDistribution.delta 0`.

**Main declarations**

- `Metaplectic.measurePreserving_sumEquivProd`
- `Metaplectic.sumTensor`, `Metaplectic.sumTensor_def`, `Metaplectic.sumTensor_apply`, `Metaplectic.sumTensor_apply_sumEquivProd`, `Metaplectic.sumTensor_eq_zero_iff`, `Metaplectic.sumTensorBilin`, `Metaplectic.continuous_sumTensor`, `Metaplectic.continuous_sumTensor_left`, `Metaplectic.continuous_sumTensor_right`
- `Metaplectic.lpTensor`, `Metaplectic.coeFn_lpTensor`, `Metaplectic.norm_lpTensor`, `Metaplectic.lpTensor_toLp`
- `Metaplectic.completedProjectiveTensorSumCLE`, `Metaplectic.completedProjectiveTensorSumCLE_tmul`
- `Metaplectic.dense_span_sumTensor_schwartz`, `Metaplectic.continuousLinearMap_ext_sumTensor`, `Metaplectic.temperedDistribution_ext_sumTensor`, `Metaplectic.dense_span_sumTensor_lp2`, `Metaplectic.dense_range_toTemperedDistributionCLM`, `Metaplectic.dense_span_sumTensor_tempered`
- `Metaplectic.continuous_toTemperedDistribution_iff_seqContinuous`, `Metaplectic.continuous_toTemperedDistribution_iff_forall_seq_eval`, `Metaplectic.schwartzKernelEquiv`, `Metaplectic.schwartzKernelEquiv_apply`, `Metaplectic.schwartzKernelEquiv_symm_apply`, `Metaplectic.existsUnique_linearExtension_of_bilinear`, `Metaplectic.existsUnique_kernel_of_bilinear`
- `Metaplectic.existsUnique_eq_smul_volume_of_translate_invariant`, `Metaplectic.translate_invariant_iff_exists_smul_volume`, `Metaplectic.existsUnique_eq_smul_delta_of_modulate_invariant`, `Metaplectic.modulate_invariant_iff_exists_smul_delta`
- `Metaplectic.sumTensor_hermite_ne_zero`, `Metaplectic.delta_zero_modulate_invariant_and_not_translate_invariant`, `Metaplectic.volume_translate_invariant_and_not_modulate_invariant`

**Sources**: [Reed & Simon 1972](https://doi.org/10.1016/b978-0-12-585001-8.x5001-6), *Methods of Modern Mathematical Physics*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Ryan 2002](https://doi.org/10.1007/978-1-4471-3903-4), *Introduction to Tensor Products of Banach Spaces*; [Gröchenig 2001](https://doi.org/10.1007/978-1-4612-0003-1), *Foundations of Time-Frequency Analysis*; [de Gosson 2011](https://doi.org/10.1007/978-3-7643-9992-4), *Symplectic Methods in Harmonic Analysis and in Mathematical Physics*


### Symplectic Group Factorizations and Real Orthogonal Unitary SVD

`PaperLib.Analysis.Metaplectic.SymplecticDecomp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Metaplectic/SymplecticDecomp.lean) · 31 public theorems · 2 definitions · 1,148 lines

This module develops the block calculus of elementary symplectic matrices (`Matrix.symplecticDiag` and `Matrix.symplecticUnitary`), the four-factor decomposition of free symplectic matrices, the Führ–Rzeszotnik real orthogonal singular value decomposition of complex unitary matrices, and the unique positive-definite pre-Iwasawa factorization of `Matrix.symplecticGroup ι ℝ`.

**Main declarations**

- Elementary symplectic generators (`Matrix`): `Matrix.symplecticDiag`, `Matrix.symplecticUnitary`, `Matrix.symplecticDiag_mem_symplecticGroup`, `Matrix.mem_symplecticGroup_fromBlocks_zero_offDiag_iff`, `Matrix.symplecticDiag_mul`, `Matrix.symplecticDiag_inv`, `Matrix.symplecticDiag_mul_lowerSymplecticShear_mul_transpose`, `Matrix.stdSymplecticMatrix_mul_symplecticDiag`, `Matrix.symplecticUnitary_mul`, `Matrix.symplecticUnitary_conjTranspose`, `Matrix.symplecticUnitary_mem_symplecticGroup_iff`, `Matrix.symplecticUnitary_mem_orthogonalGroup`, `Matrix.symplecticUnitary_of_real`, `Matrix.symplecticUnitary_I_smul_one`.
- Free symplectic factorization (`Matrix`): `Matrix.fromBlocks_eq_stdSymplecticMatrix_mul_lowerSymplecticShear`, `Matrix.free_symplectic_factorization`.
- Real orthogonal SVD of complex unitary matrices (`Matrix`): `Matrix.exists_orthogonalGroup_mul_diagonal_mul_transpose_of_mem_unitaryGroup`.
- Pre-Iwasawa factorization (`Metaplectic`): `Metaplectic.exists_preIwasawa_factorization`, `Metaplectic.preIwasawa_not_unique_of_isSymm_fin_one`.

**Sources**: [Gröchenig 2001](https://doi.org/10.1007/978-1-4612-0003-1), *Foundations of Time-Frequency Analysis*; [Horn & Johnson 1991](https://doi.org/10.1017/cbo9780511840371), *Topics in Matrix Analysis*; [de Gosson 2006](https://doi.org/10.1007/3-7643-7575-2), *Symplectic Geometry and Quantum Mechanics*; [de Gosson 2011](https://doi.org/10.1007/978-3-7643-9992-4), *Symplectic Methods in Harmonic Analysis and in Mathematical Physics*; [Lion & Vergne 1980](https://doi.org/10.1007/978-1-4684-9154-8), *The Weil representation, Maslov index and Theta series*; [Weil 1964](https://doi.org/10.1007/bf02391012), *Sur certains groupes d'opérateurs unitaires*


### Phase-Space Geometry and Symmetric Time-Frequency Shifts

`PaperLib.Analysis.Metaplectic.TimeFrequencyShift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Metaplectic/TimeFrequencyShift.lean) · 164 public theorems · 24 definitions · 1,478 lines

Phase-space coordinates on `EuclideanSpace ℝ (ι ⊕ ι) ≃L[ℝ] EuclideanSpace ℝ ι × EuclideanSpace ℝ ι`, the standard symplectic form and its equivalence with `Matrix.symplecticGroup`, and symmetric time-frequency shift operators `ρ(x, ω) = T_{x/2} M_ω T_{x/2}` acting compatibly on Schwartz spaces `𝓢(E, ℂ)`, Lebesgue spaces `Lp ℂ p volume` (`1 ≤ p ≤ ∞`), and tempered distributions `𝓢'(E, ℂ)`.

**Main declarations**

- Phase space & symplectic form (`Metaplectic`): `phaseSpaceEquiv`, `phaseSpacePos`, `phaseSpaceFreq`, `phaseSpaceMk`, `stdSymplecticMatrix`, `symplecticForm`, `symplecticForm_eq_inner_stdSymplecticMatrix`, `mem_symplecticGroup_iff_transpose_mul_stdSymplecticMatrix`, `mem_symplecticGroup_iff_symplecticForm`.
- Shift operators (`Metaplectic`): `modulateChar`, `hasTemperateGrowth_modulateChar`, `translateSchwartz`, `modulateSchwartz`, `symmTFShiftSchwartz`, `tfShiftSchwartz`, `conjSchwartz`, `translateLp`, `modulateLp`, `symmTFShiftLp`, `tfShiftLp`, `translateTempered`, `modulateTempered`, `symmTFShiftTempered`, `tfShiftTempered`.
- Projective laws, embeddings, continuity, faithfulness (`Metaplectic`): `tfShiftSchwartz_add`, `tfShiftSchwartz_comm`, `tfShiftSchwartz_nsmul`, `tfShiftSchwartz_zsmul`, `tfShiftLp_add`, `tfShiftLp_comm`, `tfShiftLp_nsmul`, `tfShiftLp_zsmul`, `tfShiftTempered_add`, `tfShiftTempered_comm`, `tfShiftTempered_nsmul`, `tfShiftTempered_zsmul`, `toLp_tfShiftSchwartz`, `toTemperedDistribution_tfShiftSchwartz`, `toTemperedDistribution_tfShiftLp`, `fourier_modulateSchwartz`, `fourier_translateSchwartz`, `continuous_translateSchwartz`, `continuous_modulateSchwartz`, `continuous_symmTFShiftSchwartz`, `continuous_tfShiftSchwartz`, `continuous_tfShiftTempered`, `eq_zero_and_eq_one_of_forall_tfShiftSchwartz_eq_smul`.
- Tensor factorization & witness (`Metaplectic`): `phaseSpaceTensorPerm`, `measurable_phaseSpaceTensorPerm`, `symplecticForm_phaseSpaceTensorPerm`, `tfShiftSchwartz_phaseSpaceTensorPerm_sumTensor`, `exists_noncommuting_tfShiftSchwartz`.

**Sources**: [de Gosson 2006](https://doi.org/10.1007/3-7643-7575-2), *Symplectic Geometry and Quantum Mechanics*; [de Gosson 2011](https://doi.org/10.1007/978-3-7643-9992-4), *Symplectic Methods in Harmonic Analysis and in Mathematical Physics*; [Gröchenig 2001](https://doi.org/10.1007/978-1-4612-0003-1), *Foundations of Time-Frequency Analysis*; [Weil 1964](https://doi.org/10.1007/bf02391012), *Sur certains groupes d'opérateurs unitaires*; [Lion & Vergne 1980](https://doi.org/10.1007/978-1-4684-9154-8), *The Weil representation, Maslov index and Theta series*


