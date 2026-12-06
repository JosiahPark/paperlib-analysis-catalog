# Triebel Lizorkin

Area `PaperLib.Analysis.TriebelLizorkin` of DeepMind's PaperLib: 2 modules, 109 public theorems, 18 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 80 | Full-Range Inhomogeneous Besov and Triebel–Lizorkin Spaces |
| `PeetreMaximal` | 29 | Peetre maximal function and full-range band-limited convolution bounds |

### Full-Range Inhomogeneous Besov and Triebel–Lizorkin Spaces

`PaperLib.Analysis.TriebelLizorkin.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TriebelLizorkin/Basic.lean) · 80 public theorems · 11 definitions · 1,418 lines

Flags: 1 formalization caveat

On a finite-dimensional real inner product space `E` with Lebesgue measure and a complex Banach space `F`, relative to a smooth radial bump `φ : ContDiffBump (0 : E)` with inhomogeneous Littlewood–Paley partition `(ψⱼ)_{j ∈ ℕ}`, this module establishes:

1. **Smooth pointwise dyadic blocks**: `ContDiffBump.lpSymbol`, `ContDiffBump.lpKernel`, `SchwartzMap.reflectTranslate`, `TemperedDistribution.schwartzConvVal`, and `TemperedDistribution.lpBlockVal`, with continuity, translation equivariance, Fourier multiplier composition, and compatibility with Schwartz and `Lᵖ` convolutions.
2. **Full-range Besov and Triebel–Lizorkin extended quasinorms** (`s ∈ ℝ`, `0 < p, q ≤ ∞`): `TemperedDistribution.eBesovNorm`, `TemperedDistribution.MemBesovFull`, `TemperedDistribution.eTriebelLizorkinFiniteNorm`, `TemperedDistribution.eTriebelLizorkinInftyNorm`, `TemperedDistribution.eTriebelLizorkinNorm`, and `TemperedDistribution.MemTriebelLizorkin`.
3. **Structural properties, Banach bridge, and nontriviality**: zero, homogeneity, quasi-triangle inequalities, subspace closure, translation invariance, diagonal identity `F^s_{p,p} = B^s_{p,p}` (including `p = ∞`), agreement with `TauCeti.BesovSpace` and `TemperedDistribution.MemBesov`, and low-frequency Schwartz witnesses across `0 < p, q ≤ ∞`.
4. **Rychkov's discrete convolution inequality**: boundedness of `(a_j) ↦ (∑_j 2^{-δ|j - k|} a_j)_k` on `ℓ^q(ℕ)`, `L^p(α, μ; ℓ^q(ℕ))`, and `μ.restrict s`.

**Main declarations**

- `ContDiffBump.lpSymbol`, `ContDiffBump.lpKernel`, `SchwartzMap.reflectTranslate`
- `TemperedDistribution.schwartzConvVal`, `TemperedDistribution.lpBlockVal`, `TemperedDistribution.schwartzConvVal_fourierMultiplierCLM`, `TemperedDistribution.lpBlockVal_ae_eq_of_littlewoodPaleyBlock_eq`
- `TemperedDistribution.eBesovNorm`, `TemperedDistribution.MemBesovFull`, `TemperedDistribution.eTriebelLizorkinFiniteNorm`, `TemperedDistribution.eTriebelLizorkinInftyNorm`, `TemperedDistribution.eTriebelLizorkinNorm`, `TemperedDistribution.MemTriebelLizorkin`
- `TemperedDistribution.eBesovNorm_add_le`, `TemperedDistribution.eTriebelLizorkinNorm_add_le`, `TemperedDistribution.eBesovNorm_translateCLM`, `TemperedDistribution.eTriebelLizorkinNorm_translateCLM`, `TemperedDistribution.eTriebelLizorkinNorm_diag_eq_eBesovNorm`, `TemperedDistribution.eBesovNorm_eq_enorm_besovSpace`, `TemperedDistribution.memBesovFull_of_memBesov`, `TemperedDistribution.exists_schwartz_eBesovNorm_pos_and_lt_top`, `TemperedDistribution.exists_schwartz_eTriebelLizorkinNorm_pos_and_lt_top`
- `MeasureTheory.eLpNorm_count_tsum_two_rpow_neg_abs_sub_le`, `MeasureTheory.eLpNorm_eLpNorm_count_tsum_two_rpow_neg_abs_sub_le`, `MeasureTheory.eLpNorm_restrict_eLpNorm_count_tsum_two_rpow_neg_abs_sub_le`

**Literature-linked results**

- *theorem, exact match* — Smoothness, support, and partition properties of inhomogeneous dyadic blocks and basic quasinorm/monotonicity laws for Besov and Triebel-Lizorkin spaces. (80 declarations; Peetre 1975; Frazier & Jawerth 1990)

**Sources**: [Triebel 1983](https://doi.org/10.1007/978-3-0346-0416-1), *Theory of Function Spaces*; [Triebel 1992](https://doi.org/10.1007/978-3-0346-0419-2), *Theory of Function Spaces II*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1230-8), *Modern Fourier Analysis*; [Bahouri, Chemin & Danchin 2011](https://doi.org/10.1007/978-3-642-16830-7), *Fourier Analysis and Nonlinear Partial Differential Equations*; [Peetre 1975](https://doi.org/10.1007/bf02386201), *On spaces of Triebel—Lizorkin type*; [Frazier & Jawerth 1990](https://doi.org/10.1016/0022-1236(90)90137-a), *A discrete transform and decompositions of distribution spaces*


### Peetre maximal function and full-range band-limited convolution bounds

`PaperLib.Analysis.TriebelLizorkin.PeetreMaximal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TriebelLizorkin/PeetreMaximal.lean) · 29 public theorems · 7 definitions · 1,430 lines

Euclidean **Peetre maximal function** `M_{a, R} f(x) = sup_y ‖f(x - y)‖ / (1 + R ‖y‖)^a`, commutation of tempered distributions with Schwartz convolutions, Peetre's `Lᵖ` maximal inequality for `0 < p ≤ ∞` (`a > n / p`), and scale-invariant full-range `Lᵖ` convolution bounds for band-limited functions and inhomogeneous Littlewood–Paley blocks.

**Main declarations**

- `SchwartzMap.reflectTranslateCLM`, `ContDiffBump.inhomogeneousLittlewoodPaleySchwartzPeetreMaximal`.
- `TemperedDistribution.integral_smul_compSubConstCLM`, `TemperedDistribution.apply_reflectTranslateCLM_convolution`, `TemperedDistribution.fourierMultiplierCLM_apply_eq_integral_reflectTranslateCLM`, `TemperedDistribution.littlewoodPaleyBlock_apply_eq_integral`, `TemperedDistribution.apply_reflectTranslateCLM_convolution_lp`.
- `TemperedDistribution.peetreMax` with API (`peetreMax_def`, `peetreMax_eq_iSup_sub`, `peetreMax_zero`, `peetreMax_smul`, `peetreMax_translate`, `enorm_le_peetreMax`, `enorm_le_peetreMax_mul`, `peetreMax_sub_le`, `peetreMax_dilation`, `lowerSemicontinuous_peetreMax`, `measurable_peetreMax`, `eLpNorm_peetreMax_top_le`).
- `TemperedDistribution.enorm_integral_schwartz_mul_le_peetreMax`, `TemperedDistribution.lintegral_enorm_dilate_mul_weight`, `TemperedDistribution.lintegral_enorm_schwartz_mul_weight_ne_top`.
- `TemperedDistribution.exists_eLpNorm_peetreMax_le_of_reproducing`, `TemperedDistribution.exists_eLpNorm_convolution_le_of_reproducing`, `TemperedDistribution.exists_eLpNorm_lpBlock_convolution_le`.

**Literature-linked results**

- *theorem, exact match* — Commutation of tempered distributions with Schwartz convolution, Peetre's Lᵖ maximal inequality for 0 &lt; p ≤ ∞ (a > n/p), and full-range band-limited convolution bounds. (29 declarations; Peetre 1975; Frazier & Jawerth 1990)

**Sources**: [Triebel 1983](https://doi.org/10.1007/978-3-0346-0416-1), *Theory of Function Spaces*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1230-8), *Modern Fourier Analysis*; [Peetre 1975](https://doi.org/10.1007/bf02386201), *On spaces of Triebel—Lizorkin type*; [Frazier & Jawerth 1990](https://doi.org/10.1016/0022-1236(90)90137-a), *A discrete transform and decompositions of distribution spaces*


