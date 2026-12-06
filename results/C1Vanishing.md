# C1 Vanishing

Area `PaperLib.Analysis.C1Vanishing` of DeepMind's PaperLib: 2 modules, 97 public theorems, 17 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 65 | The Banach Space $C^1_0(\mathbb{R})$ and Density of Test Functions |
| `Dual` | 32 | Riesz Dual Representation and Integration-by-Parts Non-Uniqueness on $C^1_0(\mathbb{R})$ |

### The Banach Space $C^1_0(\mathbb{R})$ and Density of Test Functions

`PaperLib.Analysis.C1Vanishing.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/C1Vanishing/Basic.lean) · 65 public theorems · 15 definitions · 1,019 lines

Flags: 4 formalization caveats

This module defines the Banach space `C1VanishingMap` ($C^1_0(\mathbb{R})$) of continuously differentiable functions `ℝ → ℝ` that vanish along `Filter.cocompact ℝ` together with their derivative, equips it with the complete norm `‖f‖ = ‖f.toC0‖ + ‖f.derivC0‖` via the linear isometry `C1VanishingMap.toPairLi` into `PiLp 1 (fun _ : Fin 2 ↦ C₀(ℝ, ℝ))`, embeds test functions `𝓓(⊤, ℝ)` into `C1VanishingMap` with derivative supremum norm `derivNorm`, and proves norm convergence of explicit mollification--cutoff approximants and density of test functions in `C1VanishingMap`.

**Main declarations**

- `C1VanishingMap`, `toC0`, `derivC0`, `toC0CLM`, `derivC0CLM`, `instNormedAddCommGroup`, `instNormedSpace`, `toPairLi`, `instCompleteSpace`, `tendsto_iff_tendstoUniformly`: Banach space $C^1_0(\mathbb{R})$, projections to $C_0(\mathbb{R})$, linear isometry into `PiLp 1`, completeness, and characterization of convergence.
- `ofTestFunction`, `derivNorm`, `compAffine`, `rescaleAffine`, `derivNorm_comp_affine`, `derivNorm_rescale_affine`: test-function inclusion `𝓓(⊤, ℝ) →ₗ[ℝ] C1VanishingMap` and derivative supremum norm calculus.
- `exists_mollifier_and_cutoff_testFunctions`, `mollifyCutoff`, `mollifyCutoffCLM`, `tendsto_ofTestFunction_mollifyCutoff`, `denseRange_ofTestFunction`, `continuousLinearMap_ext`: mollification--cutoff operators, convergence as `T → atTop`, density, and CLM extensionality.
- `bumpTestFunction`, `ofTestFunction_bumpTestFunction_ne_zero`, `instNontrivial`, `not_tendsto_const_one_cocompact`, `not_exists_c1VanishingMap_eq_one`, `oscillatoryCounterexample_mem_c0_not_deriv_zero_at_infty`: positive and negative witnesses.

**Literature-linked results**

- *theorem, close match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.C1Vanishing.Basic: the Banach space C^1_0(R) of continuously differentiable functions vanishing with their derivative at infinity, mollification-cutoff operators, and norm density of compactly supported smooth test functions. (68 declarations; Friedrichs 1944; Buck 1958)

**Sources**: [Maz'ja 1985](https://doi.org/10.1007/978-3-662-09922-3), *Sobolev Spaces*; [Leoni 2017](https://doi.org/10.1090/gsm/181), *A First Course in Sobolev Spaces*; [Conway 1985](https://doi.org/10.1007/978-1-4757-3828-5), *A Course in Functional Analysis*; [Friedrichs 1944](https://doi.org/10.1090/s0002-9947-1944-0009701-0), *The identity of weak and strong extensions of differential operators*; [Buck 1958](https://doi.org/10.1307/mmj/1028998054), *Bounded continuous functions on a locally compact space.*


### Riesz Dual Representation and Integration-by-Parts Non-Uniqueness on $C^1_0(\mathbb{R})$

`PaperLib.Analysis.C1Vanishing.Dual` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/C1Vanishing/Dual.lean) · 32 public theorems · 2 definitions · 757 lines

Establishes the signed and complex Riesz dual representation theorems for continuous linear functionals on `C1VanishingMap` ($C^1_0(\mathbb{R})$), together with the integration-by-parts kernel description and explicit non-uniqueness witnesses.

**Main declarations**

- **Signed dual pairing and representation**:
- `C1VanishingMap.signedDualPairing`, `C1VanishingMap.signedDualPairing_def`, `C1VanishingMap.signedDualPairing_apply`, `C1VanishingMap.signedDualPairing_eq_integral`, `C1VanishingMap.signedDualPairing_ofTestFunction`, `C1VanishingMap.norm_signedDualPairing_le`, `C1VanishingMap.exists_regular_signedDualPairing_eq`: every `ℓ : StrongDual ℝ C1VanishingMap` is represented by regular finite signed Borel measures `(ν, μ)` with `signedDualPairing ν μ = ℓ` and `max ν.radonNorm μ.radonNorm = ‖ℓ‖`.
- **Complex dual pairing and representation**:
- `C1VanishingMap.complexDualPairing`, `C1VanishingMap.complexDualPairing_def`, `C1VanishingMap.complexDualPairing_apply`, `C1VanishingMap.complexDualPairing_eq_integral`, `C1VanishingMap.complexDualPairing_ofTestFunction`, `C1VanishingMap.re_complexDualPairing_apply`, `C1VanishingMap.im_complexDualPairing_apply`, `C1VanishingMap.norm_complexDualPairing_le`, `C1VanishingMap.exists_regular_complexDualPairing_eq`: every continuous `ℝ`-linear map `Λ : C1VanishingMap →L[ℝ] ℂ` is represented by regular complex Borel measures `(ν, μ)` via `Λ(f) = ∫ f dν + i ∫ f' dμ`, with `ν.variation.real Set.univ ≤ 2 * ‖Λ‖` and `μ.variation.real Set.univ ≤ 2 * ‖Λ‖`.
- **Integration-by-parts kernel and concrete witnesses**:
- `C1VanishingMap.complexDualPairing_dirac`, `C1VanishingMap.exists_regular_complexDualPairing_dirac_witness`, `C1VanishingMap.complexDualPairing_ibp_kernel_eq_zero`, `C1VanishingMap.complexDualPairing_add_ibp_kernel`, `C1VanishingMap.complexDualPairing_smooth_ibp_kernel_eq_zero`, `C1VanishingMap.exists_nonzero_regular_complexDualPairing_eq_zero`, `C1VanishingMap.exists_nonzero_regular_signedDualPairing_eq_zero`.

**Literature-linked results**

- *theorem, close match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.C1Vanishing.Dual: signed and complex Riesz-Markov dual representations for continuous linear functionals on C^1_0(R) together with integration-by-parts kernel characterizations. (32 declarations; Kakutani 1941; Kakutani 1941; Buck 1958)

**Sources**: [Conway 1985](https://doi.org/10.1007/978-1-4757-3828-5), *A Course in Functional Analysis*; [Leoni 2017](https://doi.org/10.1090/gsm/181), *A First Course in Sobolev Spaces*; [Kakutani 1941](https://doi.org/10.2307/1968778), *Concrete Representation of Abstract (M)-Spaces (A characterization of the Space of Continuous Functions)*; [Kakutani 1941](https://doi.org/10.2307/1968915), *Concrete Representation of Abstract (L)-Spaces and the Mean Ergodic Theorem*; [Buck 1958](https://doi.org/10.1307/mmj/1028998054), *Bounded continuous functions on a locally compact space.*


