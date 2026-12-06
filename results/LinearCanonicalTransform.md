# Linear Canonical Transform

Area `PaperLib.Analysis.LinearCanonicalTransform` of DeepMind's PaperLib: 14 modules, 734 public theorems, 154 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BandLimited` | 49 | Band-Limited Spaces and Fourier Equivalences for the 1D LCT |
| `Discrete` | 54 | Discrete-Time and Discrete Linear Canonical Transforms |
| `Offset` | 62 | One-Dimensional Offset Linear Canonical Transform |
| `OffsetConvolution` | 15 | Convolution and Product Theorems for the One-Dimensional OLCT |
| `OffsetMoments` | 13 | Higher-Order Moments, Reductions, and PPR Identity for the 1D OLCT |
| `OneDim` | 89 | One-Dimensional Linear Canonical Transform |
| `Quaternion` | 86 | Two-Dimensional Two-Sided Quaternionic Linear Canonical Transform |
| `QuaternionTwoSided` | 49 | The Two-Sided Quaternionic Linear Canonical Transform |
| `QuaternionUncertainty` | 13 | Uncertainty Principles for the Two-Sided Quaternionic Linear Canonical Transform |
| `SL2Factorization` | 83 | Shear–Scale–Rotation Factorization of `SL(2, ℝ)` |
| `SL2Topology` | 88 | Global Homeomorphism Type, Deformation Retraction, and Loop Winding of `SL(2, ℝ)` |
| `Series` | 40 | Sampling and Linear Canonical Series for the 1D LCT |
| `TwoDim` | 38 | Two-Dimensional Complex Linear Canonical Transform |
| `TwoDimConvolution` | 55 | Convolution and Product Theorems for the Two-Dimensional Complex LCT |

### Band-Limited Spaces and Fourier Equivalences for the 1D LCT

`PaperLib.Analysis.LinearCanonicalTransform.BandLimited` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LinearCanonicalTransform/BandLimited.lean) · 49 public theorems · 6 definitions · 445 lines

This module develops the band-limited function spaces associated with the one-dimensional linear canonical transform `lct1DLIE A` for canonical matrices `A : SL(2, ℝ)`:

1. **Chirp modulation**: quadratic phase factors `lctChirp A t = exp(i A₀₀ t² / (2 A₀₁))` and unitary operators `upChirp A` and `downChirp A` on `ℝ → ℂ`, bridged to `chirpMulLIE`.
2. **LCT band-limited spaces**: the `L²` predicate `Lp.IsLCTBandLimited A Ω`, the complex submodule `Lp.lctBandLimitedSubspace A Ω`, the function-level predicate `IsLCTBandLimited A Ω`, continuous representative extraction `IsLCTBandLimited.exists_continuous_ae_eq`, and exact equivalences with `IsBandLimited` and `IsPaleyWiener` via chirp demodulation when `A 0 1 ≠ 0` (and directly at the Fourier quarter-turn).

**Main declarations**

- `MeasureTheory.lctChirp`, `MeasureTheory.upChirp`, `MeasureTheory.downChirp`, `MeasureTheory.toLp_upChirp_eq_chirpMulLIE`
- `MeasureTheory.Lp.IsLCTBandLimited`, `MeasureTheory.Lp.lctBandLimitedSubspace`, `MeasureTheory.IsLCTBandLimited`, `MeasureTheory.Lp.isLCTBandLimited_iff_isBandLimited_chirpMulLIE`, `MeasureTheory.isLCTBandLimited_iff_isBandLimited_upChirp`, `MeasureTheory.isLCTBandLimited_iff_isPaleyWiener_upChirp`, `MeasureTheory.IsLCTBandLimited.exists_continuous_ae_eq`, `MeasureTheory.isLCTBandLimited_fourier_iff`

**Sources**: [Healy, Kutay, Ozaktas & Sheridan 2016](https://doi.org/10.1007/978-1-4939-3028-9), *Linear Canonical Transforms: Theory and Applications*; [Folland 1989](https://doi.org/10.1515/9781400882427), *Harmonic Analysis in Phase Space*; [de Gosson 2006](https://doi.org/10.1007/3-7643-7575-2), *Symplectic Geometry and Quantum Mechanics*; [Stern 2006](https://doi.org/10.1016/j.sigpro.2005.07.031), *Sampling of linear canonical transformed signals*; [Almeida 1994](https://doi.org/10.1109/78.330368), *The fractional Fourier transform and time-frequency representations*; [Moshinsky & Quesne 1971](https://doi.org/10.1063/1.1665805), *Linear Canonical Transformations and Their Unitary Representations*


### Discrete-Time and Discrete Linear Canonical Transforms

`PaperLib.Analysis.LinearCanonicalTransform.Discrete` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LinearCanonicalTransform/Discrete.lean) · 54 public theorems · 13 definitions · 1,180 lines

This module develops the discrete-time linear canonical transform (DTLCT), the discrete linear canonical transform (DLCT), chirp-modulated discrete LCT convolution, and first- and second-order discrete LCT difference filters.

**Main declarations**

- `MeasureTheory.discreteChirp`, `MeasureTheory.upChirpSeq`, `MeasureTheory.downChirpSeq`, `MeasureTheory.lctStepPhase`, `MeasureTheory.star_discreteChirp_mul_pred`: discrete quadratic chirp modulation and step-phase identities.
- `MeasureTheory.dtlct`, `MeasureTheory.idtlct`, `MeasureTheory.idtlct_eq_intervalIntegral_of_pos`, `MeasureTheory.integral_lctKernel1D_mul_inv`, `MeasureTheory.idtlct_dtlct`, `MeasureTheory.idtlct_dtlct_of_finite`, `MeasureTheory.integral_norm_sq_dtlct`: discrete-time LCT, bandlimited kernel orthogonality, exact inversion, and Parseval identity.
- `MeasureTheory.dlct`, `MeasureTheory.idlctFrom`, `MeasureTheory.idlctSymm`, `MeasureTheory.idlctSymm_eq_idlctFrom`, `MeasureTheory.idlctFrom_dlct`, `MeasureTheory.idlctSymm_dlct`, `MeasureTheory.sum_norm_sq_dlct`, `MeasureTheory.dlct_downChirp_sparse`, `MeasureTheory.sqrt_omega0_mul_lctNormConst_of_pos`: discrete LCT, shifted and symmetric inversions, discrete Parseval identity, and sparse down-chirp exponential-sum reduction.
- `MeasureTheory.lctConv`, `MeasureTheory.upChirpSeq_lctConv`, `MeasureTheory.lctConv_comm`, `MeasureTheory.lctConv_assoc`, `MeasureTheory.dtlct_lctConv`, `MeasureTheory.lctDiffSpectrum`, `MeasureTheory.lctDiffFilter`, `MeasureTheory.norm_lctDiffSpectrum`, `MeasureTheory.dtlct_lctDiffFilter`, `MeasureTheory.idtlct_lctDiffSpectrum`, `MeasureTheory.lctConv_lctDiffFilter_eq_backwardDiff`, `MeasureTheory.lctConv_lctDiffFilter`, `MeasureTheory.lctConv_lctDiffFilter_second`: LCT discrete convolution theorem and discrete difference filter API.

**Sources**: [Healy, Kutay, Ozaktas & Sheridan 2016](https://doi.org/10.1007/978-1-4939-3028-9), *Linear Canonical Transforms: Theory and Applications*; [Folland 1989](https://doi.org/10.1515/9781400882427), *Harmonic Analysis in Phase Space*; [de Gosson 2006](https://doi.org/10.1007/3-7643-7575-2), *Symplectic Geometry and Quantum Mechanics*; [Oktem & Ozaktas 2009](https://doi.org/10.1109/lsp.2009.2023940), *Exact Relation Between Continuous and Discrete Linear Canonical Transforms*; [Zhao, Healy & Sheridan 2013](https://doi.org/10.1364/ao.52.000c30), *Unitary discrete linear canonical transform: analysis and application*; [Stern 2006](https://doi.org/10.1016/j.sigpro.2005.07.031), *Sampling of linear canonical transformed signals*


### One-Dimensional Offset Linear Canonical Transform

`PaperLib.Analysis.LinearCanonicalTransform.Offset` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LinearCanonicalTransform/Offset.lean) · 62 public theorems · 13 definitions · 1,065 lines

This module develops the one-dimensional complex Offset Linear Canonical Transform (OLCT) on Schwartz space `𝓢(ℝ, ℂ)`, `L¹(ℝ, ℂ)`, and `Lp ℂ 2 (volume : Measure ℝ)`, extending `PaperLib.Analysis.LinearCanonicalTransform.OneDim` by affine time-shift and frequency-modulation parameters `(p, q) ∈ ℝ²`.

**Main declarations**

- `MeasureTheory.offsetConj`, `MeasureTheory.offsetInvP`, `MeasureTheory.offsetInvQ`, `MeasureTheory.offsetInvPhase`: affine-symplectic conjugation matrix `(A, -B, -C, D)` and semidirect-product inverse parameters `(Bq - Dp, Cp - Aq)` with constant inverse phase defect `(A B q² - 2 A D p q + C D p²) / 2`.
- `MeasureTheory.olctKernel1D`, `MeasureTheory.olctKernel1D_eq_exp`, `MeasureTheory.norm_olctKernel1D`, `MeasureTheory.star_olctKernel1D`, `MeasureTheory.olctKernel1D_inv`: the 1D OLCT kernel, expanded exponential form, constant modulus bound, conjugate-kernel identity, and inverse-parameter phase relation.
- `MeasureTheory.translateCLE`, `MeasureTheory.translateLIE`, `MeasureTheory.coeFn_translateLIE`, `MeasureTheory.modulateCLE`, `MeasureTheory.modulateLIE`, `MeasureTheory.coeFn_modulateLIE`: unitary translation and frequency modulation equivalences on `𝓢(ℝ, ℂ)` and `Lp ℂ 2 volume`.
- `MeasureTheory.olct1DSchwartzEquiv`, `MeasureTheory.olct1DSchwartz`, `MeasureTheory.olct1DLIE`, `MeasureTheory.olct1D`: 1D OLCT operators on `𝓢(ℝ, ℂ)`, `Lp ℂ 2 volume`, and `L¹(ℝ, ℂ)`.
- `MeasureTheory.olct1DSchwartz_apply_of_ne_zero`, `MeasureTheory.coeFn_olct1DLIE_toLp`, `MeasureTheory.memLp_olct1D_two`, `MeasureTheory.eLpNorm_olct1D_two`, `MeasureTheory.integral_star_mul_olct1D`, `MeasureTheory.olct1D_inv_ae`, `MeasureTheory.olct1D_inv_of_continuous`: integral formulas, `L¹ ∩ L²` agreement, Plancherel isometry, Parseval inner-product preservation, and conjugate-kernel / phase-compensated inversion.

**Sources**: [Healy, Kutay, Ozaktas & Sheridan 2016](https://doi.org/10.1007/978-1-4939-3028-9), *Linear Canonical Transforms: Theory and Applications*; [Folland 1989](https://doi.org/10.1515/9781400882427), *Harmonic Analysis in Phase Space*; [de Gosson 2006](https://doi.org/10.1007/3-7643-7575-2), *Symplectic Geometry and Quantum Mechanics*; [Stern 2007](https://doi.org/10.1007/s11760-007-0029-0), *Sampling of compact signals in offset linear canonical transform domains*; [Xiang & Qin 2014](https://doi.org/10.1007/s11760-012-0342-0), *Convolution, correlation, and sampling theorems for the offset linear canonical transform*; [Wei & Li 2019](https://doi.org/10.1109/tsp.2019.2951191), *Convolution and Multichannel Sampling for the Offset Linear Canonical Transform and Their Applications*


### Convolution and Product Theorems for the One-Dimensional OLCT

`PaperLib.Analysis.LinearCanonicalTransform.OffsetConvolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LinearCanonicalTransform/OffsetConvolution.lean) · 15 public theorems · 4 definitions · 1,106 lines

This module develops the chirp-weighted convolution and dual convolution operators for the one-dimensional complex Offset Linear Canonical Transform (OLCT) on `L¹(ℝ, ℂ)` and `Lp ℂ 2 (volume : Measure ℝ)`:

- **Forward OLCT convolution (`MeasureTheory.olctConv1D`)**: for `M : SL(2, ℝ)` with `M 0 1 ≠ 0` and offset `p : ℝ`, `olctConv1D M p f g t =` `lctNormConst (M 0 1) * exp(i (D p² - A t²) / (2B)) *` `∫ τ, f τ * g (t - τ) * exp(i A (τ² + (t - τ)²) / (2B))`. We prove `L¹ × L¹ → L¹` integrability, `L² × L¹ → L²` Young boundedness via `MeasureTheory.eLpNorm_convolution_le`, commutativity, the pointwise `L¹ × L¹` convolution theorem via `Real.fourier_mul_convolution_eq`, and the `L² × L¹` convolution theorem in `Lp ℂ 2 (volume : Measure ℝ)`.
- **Dual OLCT convolution (`MeasureTheory.olctDualConv1D`)**: `olctDualConv1D M p U V w =` `star (lctNormConst (M 0 1)) * exp(-i D p² / (2B)) *` `∫ ξ, U ξ * V (w - ξ) * exp(i D ξ (w - ξ) / B)`. For every `u, v ∈ L²(ℝ, ℂ)` and every `w : ℝ`, we prove the exact OLCT product theorem: `olct1D M p q (fun t ↦ u t * v t * exp(i (A t² + 2 p t) / (2B))) w =` `olctDualConv1D M p (olct1DLIE M p q (hu.toLp u)) (olct1DLIE M p q (hv.toLp v)) w`.

**Main declarations**

- `MeasureTheory.olctConv1D`, `MeasureTheory.olctConv1D_def`, `MeasureTheory.olctConv1D_apply`, `MeasureTheory.olctConv1D_comm`, `MeasureTheory.integrable_olctConv1D`, `MeasureTheory.eLpNorm_olctConv1D_le`, `MeasureTheory.memLp_olctConv1D_two`: complex OLCT convolution, symmetry, `L¹` integrability, and `L² × L¹ → L²` Young bound.
- `MeasureTheory.olct1D_olctConv1D_of_integrable`, `MeasureTheory.coeFn_olct1DLIE_olctConv1D`: pointwise `L¹ × L¹` and almost-everywhere `L² × L¹` complex OLCT convolution theorems.
- `MeasureTheory.olctDualConv1D`, `MeasureTheory.olctDualConv1D_def`, `MeasureTheory.olctDualConv1D_apply`, `MeasureTheory.integrable_olctDualConv1D_integrand`, `MeasureTheory.olct1D_mul_chirp_eq_olctDualConv1D`, `MeasureTheory.olct1D_mul_chirp_eq_olctDualConv1D_of_integrable`: dual convolution, `L² × L²` integrability, and pointwise complex OLCT product theorem.

**Sources**: [Healy, Kutay, Ozaktas & Sheridan 2016](https://doi.org/10.1007/978-1-4939-3028-9), *Linear Canonical Transforms: Theory and Applications*; [Folland 1989](https://doi.org/10.1515/9781400882427), *Harmonic Analysis in Phase Space*; [de Gosson 2006](https://doi.org/10.1007/3-7643-7575-2), *Symplectic Geometry and Quantum Mechanics*; [Xiang & Qin 2014](https://doi.org/10.1007/s11760-012-0342-0), *Convolution, correlation, and sampling theorems for the offset linear canonical transform*; [Wei & Li 2019](https://doi.org/10.1109/tsp.2019.2951191), *Convolution and Multichannel Sampling for the Offset Linear Canonical Transform and Their Applications*; [Stern 2007](https://doi.org/10.1007/s11760-007-0029-0), *Sampling of compact signals in offset linear canonical transform domains*


### Higher-Order Moments, Reductions, and PPR Identity for the 1D OLCT

`PaperLib.Analysis.LinearCanonicalTransform.OffsetMoments` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LinearCanonicalTransform/OffsetMoments.lean) · 13 public theorems · 1 definitions · 647 lines

This module extends `PaperLib.Analysis.LinearCanonicalTransform.Offset` with:

1. **Degenerate `M 0 1 = 0` Schwartz and `L²(ℝ)` evaluations** (`MeasureTheory.olct1DSchwartz_apply_of_eq_zero`, `MeasureTheory.coeFn_olct1DLIE_toLp_of_eq_zero`), plus Parseval energy conservation (`MeasureTheory.integral_norm_sq_olct1D`, `MeasureTheory.integral_norm_sq_olct1DSchwartz`).
2. **Classical zero-offset LCT and Fourier reductions** (`MeasureTheory.olct1D_zero_offset`, `MeasureTheory.olct1DSchwartz_zero_offset`, `MeasureTheory.olct1DLIE_zero_offset`, `MeasureTheory.olct1D_fourierMatrix`, `MeasureTheory.olct1DSchwartz_fourierMatrix`, `MeasureTheory.olct1DLIE_fourierMatrix`).
3. **Higher-order OLCT Plancherel–Parseval–Rayleigh (PPR) identity** (`MeasureTheory.olct1D_ppr_identity`, `MeasureTheory.olct1DSchwartz_ppr_identity`, `MeasureTheory.exists_olct1D_ppr_witness`) relating `2n`-th frequency moments of `olct1D M p q f` to `L²` norms of `n`-th derivatives of chirp-modulated signals.

**Main declarations**

- `MeasureTheory.olct1DSchwartz_apply_of_eq_zero`: degenerate (`M 0 1 = 0`) pointwise evaluation of `olct1DSchwartz M p q`.
- `MeasureTheory.coeFn_olct1DLIE_toLp_of_eq_zero`: almost-everywhere representation of `olct1DLIE M p q` in the degenerate case `M 0 1 = 0`.
- `MeasureTheory.integral_norm_sq_olct1D`, `MeasureTheory.integral_norm_sq_olct1DSchwartz`: Parseval energy conservation `∫ w, ‖olct1D M p q f w‖ ^ 2 = ∫ t, ‖f t‖ ^ 2` on `L¹ ∩ L²` (when `M 0 1 ≠ 0`) and on `𝓢(ℝ, ℂ)` (for all `M : SL(2, ℝ)`).
- `MeasureTheory.olct1D_zero_offset`, `MeasureTheory.olct1DSchwartz_zero_offset`, `MeasureTheory.olct1DLIE_zero_offset`: reduction of the 1D OLCT at zero offsets `(0, 0)` to the 1D LCT.
- `MeasureTheory.olct1D_fourierMatrix`, `MeasureTheory.olct1DSchwartz_fourierMatrix`, `MeasureTheory.olct1DLIE_fourierMatrix`: reduction at `Matrix.SpecialLinearGroup.fourierMatrix` and zero offsets `(0, 0)` to the unitary angular Fourier transform.
- `MeasureTheory.olct1D_ppr_identity`, `MeasureTheory.olct1DSchwartz_ppr_identity`, `MeasureTheory.exists_olct1D_ppr_witness`: OLCT Plancherel–Parseval–Rayleigh (PPR) identity and non-vacuity witness.

**Sources**: [Healy, Kutay, Ozaktas & Sheridan 2016](https://doi.org/10.1007/978-1-4939-3028-9), *Linear Canonical Transforms: Theory and Applications*; [Folland 1989](https://doi.org/10.1515/9781400882427), *Harmonic Analysis in Phase Space*; [de Gosson 2006](https://doi.org/10.1007/3-7643-7575-2), *Symplectic Geometry and Quantum Mechanics*; [Huo 2019](https://doi.org/10.1007/s00034-018-0863-z), *Uncertainty Principles for the Offset Linear Canonical Transform*; [Xiang & Qin 2014](https://doi.org/10.1007/s11760-012-0342-0), *Convolution, correlation, and sampling theorems for the offset linear canonical transform*; [Wei & Li 2019](https://doi.org/10.1109/tsp.2019.2951191), *Convolution and Multichannel Sampling for the Offset Linear Canonical Transform and Their Applications*


### One-Dimensional Linear Canonical Transform

`PaperLib.Analysis.LinearCanonicalTransform.OneDim` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LinearCanonicalTransform/OneDim.lean) · 89 public theorems · 18 definitions · 1,454 lines

This module develops the one-dimensional linear canonical transform (LCT) parameterized by canonical matrices `A : SL(2, ℝ)` on Schwartz space `𝓢(ℝ, ℂ)` and its unitary extension to `Lp ℂ 2 (volume : Measure ℝ)`, together with the unitary angular Fourier transform bridge on finite-dimensional real inner product spaces.

**Main declarations**

- `MeasureTheory.angularFourierCLM`, `MeasureTheory.angularFourierCLE`, `MeasureTheory.angularFourierLIE`, `MeasureTheory.angularFourierLIE_eq_bochnerPlancherelEquiv`: unitary angular Fourier transform `f ↦ (2π)^{-n/2} ∫ f(x) exp(-i ⟪x, ω⟫) dx` on `𝓢(E, ℂ)` and `Lp ℂ 2 (volume : Measure E)`, bridged directly to `Lp.bochnerPlancherelEquiv E ℂ`.
- `MeasureTheory.lctNormConst`, `MeasureTheory.norm_lctNormConst`, `MeasureTheory.lctPhaseFactor`: principal normalization `(i 2π b)^{-1/2}`, its modulus `(2π |b|)^{-1/2}`, and unit-modulus phase `|b|^{1/2} / (i b)^{1/2}`.
- `MeasureTheory.chirpMulCLM`, `MeasureTheory.chirpMulCLE`, `MeasureTheory.chirpMulLIE`: quadratic chirp multiplication `f(x) ↦ exp(i r x² / 2) f(x)`.
- `MeasureTheory.scaleCLE`, `MeasureTheory.scaleLIE`, `MeasureTheory.scaleLIE_eq_dilateLinearIsometryEquiv`: `L²`-normalized dilation `f(u) ↦ |b|^{-1/2} f(u / b)` for `b ≠ 0`, bridged directly to `Lp.dilateLinearIsometryEquiv ℝ ℂ b⁻¹`.
- `MeasureTheory.lctKernel1D`, `MeasureTheory.lct1DSchwartzEquiv`, `MeasureTheory.lct1DSchwartz`, `MeasureTheory.lct1DLIE`, `MeasureTheory.lct1DLIE_unique`: 1D LCT kernel, Schwartz-space operator, and unique unitary `L²(ℝ)` linear isometry equivalence.
- `MeasureTheory.lct1DSchwartz_apply_of_ne_zero`, `MeasureTheory.lct1DSchwartz_apply_of_eq_zero`, `MeasureTheory.lct1DSchwartz_dirac_of_eq_zero`: integral and Dirac representations.
- `MeasureTheory.lct1DSchwartz_inv_comp_of_ne_zero`, `MeasureTheory.lct1DSchwartzEquiv_symm_apply_of_ne_zero`, `MeasureTheory.lct1DLIE_symm_eq_inv_of_ne_zero`, `MeasureTheory.lct1DSchwartz_inv_comp_of_pos`, `MeasureTheory.lct1DSchwartzEquiv_symm_apply_of_pos`, `MeasureTheory.lct1DLIE_symm_eq_inv_of_pos`, `MeasureTheory.lct1DSchwartz_inv_comp_of_neg`, `MeasureTheory.lct1DSchwartzEquiv_symm_apply_of_neg`, `MeasureTheory.lct1DLIE_inv_comp_of_neg`, `MeasureTheory.lct1DLIE_symm_apply_of_neg`, `MeasureTheory.lct1DSchwartz_neg_one_comp`: inversion and metaplectic sign.
- `MeasureTheory.continuousAt_lct1DLIE`, `MeasureTheory.continuousOn_lct1DLIE`, `MeasureTheory.tendsto_eLpNorm_lct1DSchwartz`: strong `L²` parameter continuity on `{A : SL(2, ℝ) | A 0 1 ≠ 0}`.
- `MeasureTheory.lct1DSchwartz_one`, `MeasureTheory.lct1DSchwartz_fourier`, `MeasureTheory.lct1DSchwartz_chirp`, `MeasureTheory.lct1DSchwartz_scale_of_pos`: classical special cases.

**Sources**: [Healy, Kutay, Ozaktas & Sheridan 2016](https://doi.org/10.1007/978-1-4939-3028-9), *Linear Canonical Transforms: Theory and Applications*; [Folland 1989](https://doi.org/10.1515/9781400882427), *Harmonic Analysis in Phase Space*; [de Gosson 2006](https://doi.org/10.1007/3-7643-7575-2), *Symplectic Geometry and Quantum Mechanics*; [Moshinsky & Quesne 1971](https://doi.org/10.1063/1.1665805), *Linear Canonical Transformations and Their Unitary Representations*; [Almeida 1994](https://doi.org/10.1109/78.330368), *The fractional Fourier transform and time-frequency representations*; [Stern 2006](https://doi.org/10.1016/j.sigpro.2005.07.031), *Sampling of linear canonical transformed signals*


### Two-Dimensional Two-Sided Quaternionic Linear Canonical Transform

`PaperLib.Analysis.LinearCanonicalTransform.Quaternion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LinearCanonicalTransform/Quaternion.lean) · 86 public theorems · 21 definitions · 1,425 lines

This module develops the two-dimensional two-sided quaternionic Linear Canonical Transform (QLCT) parameterized by `μ, ν ∈ Quaternion.imaginaryUnitSphere` and `A₁, A₂ : SL(2, ℝ)` on `ℝ × ℝ → ℍ`, Schwartz space `𝓢(ℝ × ℝ, ℍ)`, and `Lp ℍ 2 volume`:

1. **Slice projections, exponentials, and eigenspaces (`Quaternion`)**: `sliceProj`, `sliceProjCLM`, `expSlice`, `sliceSplitCLE_eq_add_mul_star`, and orthogonal eigenspaces `eigPlus`/`eigMinus`.
2. **1D kernel and 2D QLCT (`MeasureTheory`)**: `qlctKernel1D`, four-branch `qlct2D`, `L¹` bounds, linearity, `qlct2D_sliceEmbed_eq`, and `ℂ_μ`-left / `ℂ_ν`-right linearity.
3. **Splitting, continuity, and $L^1$ inversion**: eigenspace splitting to `(A₁, A₂)` and `(A₁, offsetConj A₂)` 2D complex transforms, `continuous_qlct2D`, `qlct2D_inv_ae`, and `qlct2D_inv_of_continuous`.
4. **Schwartz & unitary $L^2$ theory**: `qlct2DSchwartzEquiv`, `qlct2DL2`, `L¹ ∩ L²` agreement, Plancherel and Parseval identities, `eLpNorm_quatConvolution_le` (`1 ≤ p ≤ ⊤`), and the non-vacuity witness `exists_nonzero_qlct2D_inv`.

**Main declarations**

- `Quaternion.sliceProj`, `Quaternion.sliceProjCLM`, `Quaternion.expSlice`, `Quaternion.sliceSplitCLE_eq_add_mul_star`, `Quaternion.eigPlus`, `Quaternion.eigMinus`.
- `MeasureTheory.qlctKernel1D`, `MeasureTheory.qlct2D`, `MeasureTheory.continuous_qlct2D`, `MeasureTheory.qlct2D_inv_ae`, `MeasureTheory.qlct2D_inv_of_continuous`.
- `MeasureTheory.qlct2DSchwartzEquiv`, `MeasureTheory.qlct2DSchwartz`, `MeasureTheory.qlct2DL2`, `MeasureTheory.coeFn_qlct2DL2_toLp`, `MeasureTheory.eLpNorm_qlct2D_two`, `MeasureTheory.integral_norm_sq_qlct2D`, `MeasureTheory.integral_inner_qlct2D`.
- `MeasureTheory.eLpNorm_quatConvolution_le`, `MeasureTheory.memLp_quatConvolution`, `MeasureTheory.integrable_quatConvolution`.
- `MeasureTheory.exists_nonzero_qlct2D_inv`.

**Sources**: [Healy, Kutay, Ozaktas & Sheridan 2016](https://doi.org/10.1007/978-1-4939-3028-9), *Linear Canonical Transforms: Theory and Applications*; [Folland 1989](https://doi.org/10.1515/9781400882427), *Harmonic Analysis in Phase Space*; [de Gosson 2006](https://doi.org/10.1007/3-7643-7575-2), *Symplectic Geometry and Quantum Mechanics*; [Kou, Ou & Morais 2013](https://doi.org/10.1155/2013/725952), *On Uncertainty Principle for Quaternionic Linear Canonical Transform*; [Kou, Ou & Morais 2016](https://doi.org/10.1002/mma.3724), *Uncertainty principles associated with quaternionic linear canonical transforms*; [Moshinsky & Quesne 1971](https://doi.org/10.1063/1.1665805), *Linear Canonical Transformations and Their Unitary Representations*


### The Two-Sided Quaternionic Linear Canonical Transform

`PaperLib.Analysis.LinearCanonicalTransform.QuaternionTwoSided` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LinearCanonicalTransform/QuaternionTwoSided.lean) · 49 public theorems · 20 definitions · 1,456 lines

This module develops the two-sided Quaternionic Linear Canonical Transform (QLCT) on `EuclideanSpace ℝ (Fin 2)` with values in `ℍ := Quaternion ℝ`, parameterized by unimodular matrices `M₁, M₂ : Matrix.SpecialLinearGroup (Fin 2) ℝ` with `M₁ 0 1 ≠ 0` and `M₂ 0 1 ≠ 0`: `twoSidedQLCT M₁ M₂ h₁ h₂ f w =` ` ∫ x, lctKernel M₁ h₁ quatI (x 0) (w 0) * f x * lctKernel M₂ h₂ quatJ (x 1) (w 1)`. Via inner and outer quadratic chirps (`qlctInnerChirp`, `qlctOuterChirp`) and frequency scaling `qlctScaleEquiv`, the transform factors through `twoSidedQFT`. Combined with `splitPlusCLM` and `splitMinusCLM`, we obtain `L¹` bounds and continuity, the unitary `L²` extension `twoSidedQLCTL2`, `L¹ ∩ L²` Plancherel and inversion, real inner-product preservation alongside non-preservation of the full `ℍ`-valued inner product, the Schwartz automorphism `twoSidedQLCTSchwartz`, and the Fourier quarter-turn specialization at `Matrix.SpecialLinearGroup.fourierMatrix`.

**Main declarations**

- `Quaternion.lctKernel`, `Quaternion.lctKernel_def`, `Quaternion.star_lctKernel`, `Quaternion.norm_lctKernel`, `Quaternion.continuous_lctKernel`, `Quaternion.continuous_lctKernel_left`, `Quaternion.continuous_lctKernel_right`.
- `Quaternion.qlctInnerChirp`, `Quaternion.qlctOuterChirp`, `Quaternion.qlctScaleEquiv`, `Quaternion.integral_comp_qlctScaleEquiv`, `Quaternion.splitPlusCLM_qlctInnerChirp`, `Quaternion.splitMinusCLM_qlctInnerChirp`, `Quaternion.splitPlusCLM_qlctOuterChirp`, `Quaternion.splitMinusCLM_qlctOuterChirp`.
- `Quaternion.twoSidedQLCT`, `Quaternion.twoSidedQLCTInv`, `Quaternion.twoSidedQLCT_eq_qlctOuterChirp_twoSidedQFT`, `Quaternion.twoSidedQLCT_add`, `Quaternion.twoSidedQLCT_smul`, `Quaternion.norm_twoSidedQLCT_le`, `Quaternion.twoSidedQLCT_congr_ae`, `Quaternion.twoSidedQLCTInv_congr_ae`, `Quaternion.continuous_twoSidedQLCT`, `Quaternion.continuous_twoSidedQLCTInv`.
- `Quaternion.twoSidedQLCTL2`, `Quaternion.norm_twoSidedQLCTL2`, `Quaternion.integral_norm_twoSidedQLCTL2_sq`, `Quaternion.re_quatL2Inner_twoSidedQLCTL2_eq`, `Quaternion.coeFn_twoSidedQLCTL2_toLp`, `Quaternion.coeFn_twoSidedQLCTL2_symm_toLp`, `Quaternion.eLpNorm_twoSidedQLCT_two_eq`, `Quaternion.memLp_twoSidedQLCT_two`, `Quaternion.integral_norm_twoSidedQLCT_sq`, `Quaternion.re_quatL2Inner_twoSidedQLCT_eq`, `Quaternion.twoSidedQLCTInv_twoSidedQLCT_ae`, `Quaternion.twoSidedQLCTInv_twoSidedQLCT_of_continuous`.
- `Quaternion.twoSidedQLCTSchwartz`, `Quaternion.twoSidedQLCTInv_twoSidedQLCT_schwartz`, `Quaternion.twoSidedQLCT_fourierMatrix_eq`, `Quaternion.exists_quatL2Inner_twoSidedQLCT_ne`.

**Sources**: [Healy, Kutay, Ozaktas & Sheridan 2016](https://doi.org/10.1007/978-1-4939-3028-9), *Linear Canonical Transforms: Theory and Applications*; [Folland 1989](https://doi.org/10.1515/9781400882427), *Harmonic Analysis in Phase Space*; [de Gosson 2006](https://doi.org/10.1007/3-7643-7575-2), *Symplectic Geometry and Quantum Mechanics*; [Kou, Ou & Morais 2013](https://doi.org/10.1155/2013/725952), *On Uncertainty Principle for Quaternionic Linear Canonical Transform*; [Kou, Ou & Morais 2016](https://doi.org/10.1002/mma.3724), *Uncertainty principles associated with quaternionic linear canonical transforms*


### Uncertainty Principles for the Two-Sided Quaternionic Linear Canonical Transform

`PaperLib.Analysis.LinearCanonicalTransform.QuaternionUncertainty` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LinearCanonicalTransform/QuaternionUncertainty.lean) · 13 public theorems · 4 definitions · 1,173 lines

This module establishes directional $L^2$ Heisenberg–Pauli–Weyl uncertainty principles and Beckner's sharp 2D logarithmic uncertainty principle for the two-sided Quaternionic Linear Canonical Transform (`twoSidedQLCT`, `twoSidedQLCTL2`) on `EuclideanSpace ℝ (Fin 2)` with values in `ℍ := Quaternion ℝ`.

**Main declarations**

- `Quaternion.heisenberg_twoSidedQFTL2`, `Quaternion.sqrt_heisenberg_twoSidedQFTL2`, `Quaternion.lintegral_heisenberg_twoSidedQFTL2`: directional $L^2$ Heisenberg uncertainty for `twoSidedQFTL2` in squared, square-root, and unconditional `ℝ≥0∞` forms.
- `Quaternion.heisenberg_twoSidedQLCTL2`, `Quaternion.sqrt_heisenberg_twoSidedQLCTL2`, `Quaternion.lintegral_heisenberg_twoSidedQLCTL2`: directional $L^2$ Heisenberg uncertainty for `twoSidedQLCTL2` in squared, square-root, and unconditional `ℝ≥0∞` forms.
- `Quaternion.heisenberg_twoSidedQLCT`, `Quaternion.sqrt_heisenberg_twoSidedQLCT`, `Quaternion.heisenberg_twoSidedQLCT_gaussian_eq`: $L^1 \cap L^2$ directional Heisenberg uncertainty for `twoSidedQLCT` and Gaussian saturation at `Matrix.SpecialLinearGroup.fourierMatrix`.
- `Quaternion.integrable_log_norm_mul_norm_sq_quat`, `Quaternion.beckner_logarithmic_uncertainty_twoSidedQFT`, `Quaternion.integrable_log_norm_mul_norm_twoSidedQLCT_sq`, `Quaternion.beckner_logarithmic_uncertainty_twoSidedQLCT`, `Quaternion.beckner_logarithmic_uncertainty_twoSidedQLCT_lt_without_log_B`: logarithmic moment integrability on `𝓢(EuclideanSpace ℝ (Fin 2), ℍ)`, Beckner's sharp logarithmic uncertainty for `twoSidedQFT` and `twoSidedQLCT`, and sharpness witness.

**Sources**: [Healy, Kutay, Ozaktas & Sheridan 2016](https://doi.org/10.1007/978-1-4939-3028-9), *Linear Canonical Transforms: Theory and Applications*; [Folland 1989](https://doi.org/10.1515/9781400882427), *Harmonic Analysis in Phase Space*; [de Gosson 2006](https://doi.org/10.1007/3-7643-7575-2), *Symplectic Geometry and Quantum Mechanics*; [Kou, Ou & Morais 2013](https://doi.org/10.1155/2013/725952), *On Uncertainty Principle for Quaternionic Linear Canonical Transform*; [Kou, Ou & Morais 2016](https://doi.org/10.1002/mma.3724), *Uncertainty principles associated with quaternionic linear canonical transforms*


### Shear–Scale–Rotation Factorization of `SL(2, ℝ)`

`PaperLib.Analysis.LinearCanonicalTransform.SL2Factorization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LinearCanonicalTransform/SL2Factorization.lean) · 83 public theorems · 8 definitions · 670 lines

Every canonical phase-space matrix $A = \begin{pmatrix} a & b \\ c & d \end{pmatrix} \in \mathrm{SL}(2, \mathbb{R})$ admits an exact, globally unique opposite Iwasawa (`N A K`) factorization into a lower-unitriangular shear, a positive diagonal scaling (hyperbolic dilation), and a planar rotation: $$A = Q(\kappa)\, S(s)\, R(\theta) = Q(\kappa)\, D(2\eta)\, R(\theta),$$ where $s = \sqrt{a^2 + b^2} > 0$, $\eta = \log s$, $\kappa = (a c + b d) / (a^2 + b^2)$, and $\theta = \arg(a + i b) \in (-\pi, \pi]$ satisfies $\cos\theta = a / s$ and $\sin\theta = b / s$.

**Main declarations**

- `Matrix.SpecialLinearGroup.lowerShear`: the lower-unitriangular shear matrix $\begin{pmatrix} 1 & 0 \\ \kappa & 1 \end{pmatrix} \in \mathrm{SL}(2, \mathbb{R})$, with one-parameter subgroup API (`lowerShear_zero`, `lowerShear_add`, `lowerShear_inv`, `lowerShear_injective`, `continuous_lowerShear`).
- `Matrix.SpecialLinearGroup.posScale`: the positive diagonal scale matrix $\begin{pmatrix} s & 0 \\ 0 & s^{-1} \end{pmatrix} \in \mathrm{SL}(2, \mathbb{R})$ for $s > 0$, identified with `dilation (2 * Real.log s)` via `posScale_eq_dilation` and `dilation_two_mul_eq_posScale`, together with `Matrix.SpecialLinearGroup.continuous_dilation`.
- `Matrix.SpecialLinearGroup.canonicalParam`: the smooth canonical parameterization `lowerShear κ * dilation (2 * η) * rotation θ`, with explicit coordinate formulas, `continuous_canonicalParam`, `contDiff_canonicalParam_apply`, and `contDiff_canonicalParam`.
- `Matrix.SpecialLinearGroup.fourierMatrix`: the canonical Fourier quarter-turn matrix `rotation (Real.pi / 2)`, with entry lemmas, `fourierMatrix_inv`, `fourierMatrix_sq`, and `canonicalParam_zero_zero_pi_div_two`.
- `Matrix.SpecialLinearGroup.rowScale`, `logRowScale`, `rowShear`, `rowAngle`: canonical parameter extractors for any `A : SL(2, ℝ)`.
- `Matrix.SpecialLinearGroup.eq_lowerShear_mul_posScale_mul_rotation`, `eq_canonicalParam`, `canonicalParam_surjective`: existence and surjectivity of the shear–scale–rotation factorization.
- `Matrix.SpecialLinearGroup.lowerShear_mul_posScale_mul_rotation_inj`, `lowerShear_mul_posScale_mul_rotation_inj_of_mem_Ioc`, `canonicalParam_inj`, `canonicalParam_inj_of_mem_Ioc`: uniqueness of the factorization.
- Concrete endpoint and non-degeneracy witnesses (`rowScale_one`, `rowAngle_fourierMatrix`, `exists_rowShear_ne_zero`, `exists_apply_zero_one_ne_zero`, `exists_apply_zero_one_eq_zero`).

**Sources**: [Folland 1989](https://doi.org/10.1515/9781400882427), *Harmonic Analysis in Phase Space*; [de Gosson 2006](https://doi.org/10.1007/3-7643-7575-2), *Symplectic Geometry and Quantum Mechanics*; [Moshinsky & Quesne 1971](https://doi.org/10.1063/1.1665805), *Linear Canonical Transformations and Their Unitary Representations*; [Almeida 1994](https://doi.org/10.1109/78.330368), *The fractional Fourier transform and time-frequency representations*


### Global Homeomorphism Type, Deformation Retraction, and Loop Winding of `SL(2, ℝ)`

`PaperLib.Analysis.LinearCanonicalTransform.SL2Topology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LinearCanonicalTransform/SL2Topology.lean) · 88 public theorems · 15 definitions · 949 lines

This module establishes the global topology, strong deformation retraction, fundamental group, loop winding homomorphism, free homotopy classification, and closed-disk extension criterion for `SL(2, ℝ)` induced by its global shear--scale--rotation (`NAK`) decomposition:

1. **Circle rotation subgroup (`circleRotation`, `circleRotationMap`)**: the continuous injective group homomorphism `Circle →* SL(2, ℝ)` sending `z = x + i y ∈ Circle` to `!![x, y; -y, x]`, compatible with `Circle.exp` and `Matrix.SpecialLinearGroup.rotation`.
2. **Normalized first-row map (`rowUnitCircle`)**: the continuous retraction `C(SL(2, ℝ), Circle)` sending `A` to `(A 0 0 + A 0 1 * I) / A.rowScale`, satisfying `circleRotation (rowUnitCircle A) = rotation A.rowAngle`, `rowUnitCircle (circleRotation z) = z`, and the global factorization `A = lowerShear A.rowShear * dilation (2 * A.logRowScale) * circleRotation (rowUnitCircle A)`.
3. **Global `NAK` homeomorphism and path-connectedness (`nakHomeomorph`, `instPathConnectedSpaceSL2Real`)**: the global homeomorphism `ℝ × ℝ × Circle ≃ₜ SL(2, ℝ)` sending `(κ, η, z)` to `lowerShear κ * dilation (2 * η) * circleRotation z` with inverse `A ↦ (A.rowShear, A.logRowScale, rowUnitCircle A)`, implying `PathConnectedSpace SL(2, ℝ)`.
4. **Strong deformation retraction onto `SO(2)` (`nakHomotopy`, `circleHomotopyEquiv`)**: linear contraction of `A.rowShear` and `A.logRowScale` defines a `HomotopyRel` from `ContinuousMap.id SL(2, ℝ)` to `circleRotationMap.comp rowUnitCircle` relative to `Set.range circleRotation`, inducing `circleHomotopyEquiv : Circle ≃ₕ SL(2, ℝ)`.
5. **Fundamental group (`fundamentalGroupMulEquivInt`)**: explicit group isomorphism `FundamentalGroup SL(2, ℝ) 1 ≃* Multiplicative ℤ` induced by the pointed homotopy equivalence `(SL(2, ℝ), 1) ≃ (Circle, 1)` and `Circle.fundamentalGroupMulEquiv 1`.
6. **Loop winding classification (`windingLoop`, `loopWinding`, `loopWindingMonoidHom`, `homotopicQuotientMulEquivInt`, `nakNullhomotopicFactor`)**: the degree `loopWinding g = (rowUnitCircle.comp g).circleDegree` is a surjective group homomorphism `C(Circle, SL(2, ℝ)) → ℤ` classifying free homotopy classes `[Circle, SL(2, ℝ)] ≃* Multiplicative ℤ`, and every loop `g` factors pointwise as `nakNullhomotopicFactor g z * circleRotation (rowUnitCircle (g z))` with `nakNullhomotopicFactor g` nullhomotopic (`loopWinding = 0`).
7. **Closed-disk extension criterion (`exists_continuous_closedBall_extension_iff_loopWinding_eq_zero`)**: a continuous loop `g : C(Circle, SL(2, ℝ))` extends continuously to `Metric.closedBall (0 : ℂ) 1` if and only if `loopWinding g = 0`.

**Main declarations**

- `Matrix.SpecialLinearGroup.circleRotation`, `Matrix.SpecialLinearGroup.circleRotationMap`, `Matrix.SpecialLinearGroup.circleRotation_exp`, `Matrix.SpecialLinearGroup.continuous_circleRotation`, `Matrix.SpecialLinearGroup.circleRotation_injective`: circle rotation embedding `Circle →* SL(2, ℝ)`.
- `Matrix.SpecialLinearGroup.continuous_rowScale`, `Matrix.SpecialLinearGroup.continuous_logRowScale`, `Matrix.SpecialLinearGroup.continuous_rowShear`, `Matrix.SpecialLinearGroup.rowUnitCircle`, `Matrix.SpecialLinearGroup.circleRotation_rowUnitCircle`, `Matrix.SpecialLinearGroup.rowUnitCircle_circleRotation`, `Matrix.SpecialLinearGroup.eq_lowerShear_mul_dilation_mul_circleRotation`: continuity of `NAK` coordinate extractors and normalized first-row retraction `C(SL(2, ℝ), Circle)`.
- `Matrix.SpecialLinearGroup.nakHomeomorph`, `Matrix.SpecialLinearGroup.instPathConnectedSpaceSL2Real`: global homeomorphism `ℝ × ℝ × Circle ≃ₜ SL(2, ℝ)` and path-connectedness of `SL(2, ℝ)`.
- `Matrix.SpecialLinearGroup.nakHomotopy`, `Matrix.SpecialLinearGroup.circleHomotopyEquiv`: strong deformation retraction of `SL(2, ℝ)` onto `Set.range circleRotation` and homotopy equivalence `Circle ≃ₕ SL(2, ℝ)`.
- `Matrix.SpecialLinearGroup.fundamentalGroupMulEquivInt`, `Matrix.SpecialLinearGroup.fundamentalGroupMulEquivInt_fromPath`, `Matrix.SpecialLinearGroup.not_simplyConnectedSpace_sl2`: group isomorphism `FundamentalGroup SL(2, ℝ) 1 ≃* Multiplicative ℤ`, based-loop degree formula, and non-simple-connectivity of `SL(2, ℝ)`.
- `Matrix.SpecialLinearGroup.windingLoop`, `Matrix.SpecialLinearGroup.loopWinding`, `Matrix.SpecialLinearGroup.loopWinding_mul`, `Matrix.SpecialLinearGroup.loopWinding_inv`, `Matrix.SpecialLinearGroup.loopWindingMonoidHom`, `Matrix.SpecialLinearGroup.homotopic_windingLoop_loopWinding`, `Matrix.SpecialLinearGroup.homotopic_iff_loopWinding_eq`, `Matrix.SpecialLinearGroup.nullhomotopic_iff_loopWinding_eq_zero`, `Matrix.SpecialLinearGroup.homotopicQuotientMulEquivInt`, `Matrix.SpecialLinearGroup.nakNullhomotopicFactor`, `Matrix.SpecialLinearGroup.exists_nullhomotopic_mul_circleRotation`: loop winding homomorphism, free homotopy group isomorphism `[Circle, SL(2, ℝ)] ≃* Multiplicative ℤ`, and global `NAK` loop factorization.
- `Matrix.SpecialLinearGroup.exists_continuous_closedBall_extension_iff_loopWinding_eq_zero`, `Matrix.SpecialLinearGroup.not_exists_continuous_closedBall_extension_windingLoop`, `Matrix.SpecialLinearGroup.not_exists_continuous_closedBall_extension_windingLoop_one`, `Matrix.SpecialLinearGroup.exists_continuous_closedBall_extension_nakNullhomotopicFactor`, `Matrix.SpecialLinearGroup.exists_nonconst_continuous_closedBall_extension`: closed unit disk extension characterization and explicit examples.

**Sources**: [Folland 1989](https://doi.org/10.1515/9781400882427), *Harmonic Analysis in Phase Space*; [de Gosson 2006](https://doi.org/10.1007/3-7643-7575-2), *Symplectic Geometry and Quantum Mechanics*; [Moshinsky & Quesne 1971](https://doi.org/10.1063/1.1665805), *Linear Canonical Transformations and Their Unitary Representations*; [Almeida 1994](https://doi.org/10.1109/78.330368), *The fractional Fourier transform and time-frequency representations*


### Sampling and Linear Canonical Series for the 1D LCT

`PaperLib.Analysis.LinearCanonicalTransform.Series` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LinearCanonicalTransform/Series.lean) · 40 public theorems · 8 definitions · 1,242 lines

This module develops sampling expansions and orthogonal series for functions band-limited with respect to the one-dimensional linear canonical transform `lct1DLIE A`:

1. **Whittaker–Shannon–Nyquist sampling and smooth low-pass kernel reproduction**: cardinal `sinc` expansion for Fourier and LCT band-limited functions (`hasSum_sinc_of_isBandLimited`, `tsum_lct_sinc_eq_of_isLCTBandLimited`), general oversampled low-pass kernel reproduction (`tsum_lct_lowpass_eq_of_isLCTBandLimited`), and the explicit de la Vallée Poussin type kernel `stdLowpassKernel` with `L¹` derivative and compactly supported spectrum.
2. **Linear canonical series (`LCS`) on `L²(Ioc 0 τ)`**: the orthonormal Hilbert basis `lcsBasis` on `(0, τ]` for `A 0 1 ≠ 0` and `0 < τ`, series convergence `hasSum_lcs_L2`, and Parseval's identity `tsum_norm_sq_lcsCoeff`.
3. **Non-vacuity and sharpness witnesses**: nonzero LCT band-limited functions for every `Ω > 0` (`exists_nonzero_isLCTBandLimited`) and non-membership of the Gaussian (`not_isLCTBandLimited_gaussian`).

**Main declarations**

- `MeasureTheory.hasSum_sinc_of_isBandLimited`, `MeasureTheory.tsum_sinc_eq_of_isBandLimited`, `MeasureTheory.hasSum_lct_sinc_of_isLCTBandLimited`, `MeasureTheory.tsum_lct_sinc_eq_of_isLCTBandLimited`
- `MeasureTheory.stdLowpassKernel`, `MeasureTheory.continuous_stdLowpassKernel`, `MeasureTheory.integrable_stdLowpassKernel`, `MeasureTheory.tendsto_cocompact_stdLowpassKernel`, `MeasureTheory.integrable_deriv_stdLowpassKernel`, `MeasureTheory.bochnerFourier_stdLowpassKernel_eq_of_abs_le_pi`, `MeasureTheory.bochnerFourier_stdLowpassKernel_eq_zero_of_two_pi_le`, `MeasureTheory.hasSum_lct_lowpass_of_isLCTBandLimited`, `MeasureTheory.tsum_lct_lowpass_eq_of_isLCTBandLimited`, `MeasureTheory.hasSum_lct_stdLowpassKernel`, `MeasureTheory.tsum_lct_stdLowpassKernel_eq`
- `MeasureTheory.lcsOmega0`, `MeasureTheory.lcsScale`, `MeasureTheory.lcsBasisFun`, `MeasureTheory.lcsCoeff`, `MeasureTheory.star_lctKernel1D`, `MeasureTheory.lcsBasisLp`, `MeasureTheory.lcsBasis`, `MeasureTheory.hasSum_lcs_L2`, `MeasureTheory.tsum_lcs_L2`, `MeasureTheory.hasSum_norm_sq_lcsCoeff`, `MeasureTheory.tsum_norm_sq_lcsCoeff`
- `MeasureTheory.exists_nonzero_isLCTBandLimited`, `MeasureTheory.not_isLCTBandLimited_gaussian`

**Sources**: [Healy, Kutay, Ozaktas & Sheridan 2016](https://doi.org/10.1007/978-1-4939-3028-9), *Linear Canonical Transforms: Theory and Applications*; [Folland 1989](https://doi.org/10.1515/9781400882427), *Harmonic Analysis in Phase Space*; [de Gosson 2006](https://doi.org/10.1007/3-7643-7575-2), *Symplectic Geometry and Quantum Mechanics*; [Stern 2006](https://doi.org/10.1016/j.sigpro.2005.07.031), *Sampling of linear canonical transformed signals*; [Almeida 1994](https://doi.org/10.1109/78.330368), *The fractional Fourier transform and time-frequency representations*


### Two-Dimensional Complex Linear Canonical Transform

`PaperLib.Analysis.LinearCanonicalTransform.TwoDim` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LinearCanonicalTransform/TwoDim.lean) · 38 public theorems · 14 definitions · 1,454 lines

This module develops the two-dimensional separable complex Linear Canonical Transform (LCT) parameterized by canonical matrices `A₁ A₂ : SL(2, ℝ)` on `ℝ × ℝ`, Schwartz space `𝓢(ℝ × ℝ, ℂ)`, and `Lp ℂ 2 (volume : Measure (ℝ × ℝ))`.

**Main declarations**

- `MeasureTheory.lctDegenerateFactor`, `MeasureTheory.lct2D`: pointwise 2D complex LCT on `ℝ × ℝ → ℂ` covering all four `(A₁ 0 1 = 0, A₂ 0 1 = 0)` parameter branches.
- `MeasureTheory.lct2D_apply_of_ne_zero`, `MeasureTheory.lct2D_eq_iterated`, `MeasureTheory.integrable_lct2DIntegrand`, `MeasureTheory.norm_lct2D_le`, `MeasureTheory.continuous_lct2D`: nondegenerate integral formula, Fubini reduction to `olct1D`, uniform `L¹ → L^∞` bound, and continuity.
- `MeasureTheory.lct2DSchwartzEquiv`, `MeasureTheory.lct2DSchwartz`: continuous `ℂ`-linear automorphism on `𝓢(ℝ × ℝ, ℂ)` when `A₁ 0 1 ≠ 0` and `A₂ 0 1 ≠ 0`.
- `MeasureTheory.lct2DLIE`, `MeasureTheory.coeFn_lct2DLIE_toLp`, `MeasureTheory.memLp_lct2D_two`, `MeasureTheory.eLpNorm_lct2D_two`, `MeasureTheory.integral_star_mul_lct2D`: unitary `L²` equivalence, `L¹ ∩ L²` compatibility, Plancherel isometry, and Parseval identity.
- `MeasureTheory.lct2D_inv_ae`, `MeasureTheory.lct2D_inv_of_continuous`, `MeasureTheory.lct2DSchwartz_inv_comp_of_ne_zero`, `MeasureTheory.lct2DSchwartzEquiv_symm_apply_of_ne_zero`, `MeasureTheory.lct2DLIE_symm_eq_inv_of_ne_zero`: `L¹`, Schwartz, and `L²` inversion.
- `MeasureTheory.lct2DSchwartz_fourier_eq`, `MeasureTheory.exists_fourier2D_canonical_matrices`, `MeasureTheory.exists_nonzero_lct2D_inv`: 2D Fourier specialization and non-vacuity witnesses.

**Sources**: [Healy, Kutay, Ozaktas & Sheridan 2016](https://doi.org/10.1007/978-1-4939-3028-9), *Linear Canonical Transforms: Theory and Applications*; [Folland 1989](https://doi.org/10.1515/9781400882427), *Harmonic Analysis in Phase Space*; [de Gosson 2006](https://doi.org/10.1007/3-7643-7575-2), *Symplectic Geometry and Quantum Mechanics*; [Moshinsky & Quesne 1971](https://doi.org/10.1063/1.1665805), *Linear Canonical Transformations and Their Unitary Representations*; [Almeida 1994](https://doi.org/10.1109/78.330368), *The fractional Fourier transform and time-frequency representations*; [Zhao, Healy & Sheridan 2013](https://doi.org/10.1364/ao.52.000c30), *Unitary discrete linear canonical transform: analysis and application*


### Convolution and Product Theorems for the Two-Dimensional Complex LCT

`PaperLib.Analysis.LinearCanonicalTransform.TwoDimConvolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LinearCanonicalTransform/TwoDimConvolution.lean) · 55 public theorems · 9 definitions · 1,418 lines

This module develops the separable chirp-weighted convolution and product theorems for the two-dimensional complex Linear Canonical Transform (`MeasureTheory.lct2D` and `MeasureTheory.lct2DLIE`) parameterized by matrices `A₁ A₂ : SL(2, ℝ)` on `ℝ × ℝ`, together with symplectic chirp-absorbing matrix transformations eliminating output and input quadratic chirps.

**Public declarations** (extracted from source; the module docstring lists none)

`lctConvWeight1D`, `lctConvWeight1D_def`, `lctConvWeight1D_apply`, `norm_lctConvWeight1D`, `continuous_lctConvWeight1D`, `lctConvWeight1D_inv`, `lct2DConv`, `lct2DConv_def`, `lct2DConv_apply`, `lct2DConv_congr_ae`, `lct2DConv_comm`, `lct2DConv_add_left`, `lct2DConv_add_right`, `lct2DConv_add_left_ae`, `lct2DConv_add_right_ae`, `lct2DConv_smul_left`, `lct2DConv_smul_right`, `aestronglyMeasurable_lct2DConv`, `integrable_lct2DConv`, `eLpNorm_lct2DConv_le`, `memLp_lct2DConv`, `lct2D_lct2DConv_of_integrable`, `coeFn_lct2DLIE_lct2DConv`, `integrable_lct2DConv_inv_integrand`, `lct2D_mul_chirp_eq_lct2DConv_inv`, `lct2D_mul_chirp_eq_lct2DConv_inv_of_integrable`, `lctConvTildeMat`, `lctConvTildeMat_def`, `lctConvTildeMat_apply_zero_zero`, `lctConvTildeMat_apply_zero_one`, `lctConvTildeMat_apply_one_zero`, `lctConvTildeMat_apply_one_one`, `lct2D_tilde_eq_chirp`, `lct2D_lct2DConv_eq_mul_tilde_of_integrable`, `coeFn_lct2DLIE_tilde`, `coeFn_lct2DLIE_lct2DConv_eq_mul_tilde`, `lctProdBreveMat`, `lctProdBreveMat_def`, `lctProdBreveMat_apply_zero_zero`, `lctProdBreveMat_apply_zero_one` …

**Sources**: [Healy, Kutay, Ozaktas & Sheridan 2016](https://doi.org/10.1007/978-1-4939-3028-9), *Linear Canonical Transforms: Theory and Applications*; [Folland 1989](https://doi.org/10.1515/9781400882427), *Harmonic Analysis in Phase Space*; [de Gosson 2006](https://doi.org/10.1007/3-7643-7575-2), *Symplectic Geometry and Quantum Mechanics*; [Moshinsky & Quesne 1971](https://doi.org/10.1063/1.1665805), *Linear Canonical Transformations and Their Unitary Representations*; [Wei & Li 2019](https://doi.org/10.1109/tsp.2019.2951191), *Convolution and Multichannel Sampling for the Offset Linear Canonical Transform and Their Applications*; [Stern 2006](https://doi.org/10.1016/j.sigpro.2005.07.031), *Sampling of linear canonical transformed signals*


