# Wavelet MRA

Area `PaperLib.Analysis.WaveletMRA` of DeepMind's PaperLib: 9 modules, 413 public theorems, 76 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CalderonInequality` | 15 | Calderón Inequality for Wavelet Frames in $L^2(\mathbb{R}, \mathbb{C})$ |
| `DiscreteHaar/ATrous` | 69 | Causal Haar *À Trous* Transform, Local Band Energies, and Fluctuation-to-Trend Ratio |
| `DiscreteHaar/Basic` | 50 | Discrete Haar Wavelets and Multiresolution Analysis |
| `DiscreteHaar/MODWT` | 43 | Periodic Haar Maximal Overlap Discrete Wavelet Transform (MODWT) |
| `GeneralizedMeyer` | 74 | Generalized Meyer Wavelets from Continuous Cutoff Functions |
| `HaarMRA` | 24 | Haar Multiresolution Analysis and Haar Wavelet Hilbert Basis |
| `MallatWavelet` | 58 | Mallat–Meyer Wavelet Construction for Complex Dyadic MRAs |
| `ShannonSampling` | 32 | Whittaker–Shannon–Kotelnikov Sampling Theorem |
| `ShiftOrthogonality` | 48 | Shift Orthogonality, Spectral Periodization, and QMF Identities |

### Calderón Inequality for Wavelet Frames in $L^2(\mathbb{R}, \mathbb{C})$

`PaperLib.Analysis.WaveletMRA.CalderonInequality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/WaveletMRA/CalderonInequality.lean) · 15 public theorems · 10 definitions · 1,207 lines

This module defines continuous-parameter affine wavelet systems $\psi_{j,k} = D_{a^j} T_{k b} \psi$ ($j, k \in \mathbb{Z}$) in $L^2(\mathbb{R}, \mathbb{C})$ for any dilation base $a > 0$ and translation step $b \in \mathbb{R}$. For $a > 1$ and $b > 0$, it proves the Calderón admissibility inequalities for every wavelet Hilbert frame with frame bounds $A, B > 0$: $$b A \le \sum_{j \in \mathbb{Z}} |\widehat{\psi}(a^j \gamma)|^2 \le b B \qquad \text{for almost every } \gamma \in \mathbb{R},$$ and constructs explicit band-limited Parseval wavelet frames alongside negative witnesses.

**Main declarations**

- `MeasureTheory.affineWaveletAtomLp`, `MeasureTheory.coeFn_affineWaveletAtomLp`, `MeasureTheory.affineWaveletAtomLp_two_one_eq_dyadicAtomLp`, `MeasureTheory.affineWaveletAtomLp_eq_waveletAtomLp`, `MeasureTheory.fourierTransform_affineWaveletAtomLp`, `MeasureTheory.waveletSystemLp`, `MeasureTheory.IsWaveletFrameLp`, `MeasureTheory.IsWaveletFrame`.
- `MeasureTheory.calderon_inequality_of_isHilbertFrame_waveletSystemLp`, `MeasureTheory.calderon_inequality_ae_eq`.
- `MeasureTheory.exists_bandLimited_isWaveletFrame`, `MeasureTheory.not_isWaveletFrameLp_zero`.

**Sources**: [Ali, Antoine & Gazeau 2000](https://doi.org/10.1007/978-1-4612-1258-4), *Coherent States, Wavelets and Their Generalizations*; [Wojtaszczyk 1997](https://doi.org/10.1017/cbo9780511623790), *A Mathematical Introduction to Wavelets*; [Hernández & Weiss 1996](https://doi.org/10.1201/9781420049985), *A First Course on Wavelets*; [Grossmann & Morlet 1984](https://doi.org/10.1137/0515056), *Decomposition of Hardy Functions into Square Integrable Wavelets of Constant Shape*; [Daubechies 1990](https://doi.org/10.1109/18.57199), *The wavelet transform, time-frequency localization and signal analysis*; [Ron & Shen 1995](https://doi.org/10.4153/cjm-1995-056-1), *Frames and Stable Bases for Shift-Invariant Subspaces of L2(ℝd)*


### Causal Haar *À Trous* Transform, Local Band Energies, and Fluctuation-to-Trend Ratio

`PaperLib.Analysis.WaveletMRA.DiscreteHaar.ATrous` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/WaveletMRA/DiscreteHaar/ATrous.lean) · 69 public theorems · 9 definitions · 797 lines

Flags: 5 formalization caveats

Foundational theory of the non-decimated causal Haar *à trous* wavelet transform on discrete-time signals `x : ℕ → ℝ`, local causal scale and band wavelet energies, and the median-normalized causal fluctuation-to-trend ratio:

- `Analysis.atrousApprox`, `Analysis.atrousDetail`: scale-`j` causal Haar *à trous* moving-average approximation and inter-scale detail operators on `x : ℕ → ℝ`.
- `Analysis.atrousApprox_succ_eq_avg`, `Analysis.atrousDetail_succ_eq_half_diff`, `Analysis.atrousApprox_succ_add_atrousDetail_succ`: two-scale dyadic recurrence and synthesis identities.
- `Analysis.atrous_exact_reconstruction`, `Analysis.atrous_exact_reconstruction_of_le`: exact pointwise causal reconstruction across $J$ resolution scales.
- `Analysis.atrousApprox_congr_window`, `Analysis.atrousDetail_congr_window`: strict causality of the approximation and detail operators on the `2 ^ j`-tap causal window.
- `Analysis.atrousApprox_eq_modwtApprox`, `Analysis.atrousDetail_eq_modwtDetail`, `Analysis.atrousApprox_eq_modwtApprox_oneBased`, `Analysis.atrousDetail_eq_modwtDetail_oneBased`: interior bridge identifying the causal Haar *à trous* transform with the periodic Haar MODWT away from the initial boundary.
- `Analysis.atrousCausalWindow`, `Analysis.atrousScaleEnergy`, `Analysis.atrousBandEnergy`, `Analysis.atrousWaveletVariance`: rolling causal window, scale energy, band energy, and wavelet variance with nonnegativity, disjoint union additivity, band monotonicity, and causal receptive field invariance (`Analysis.atrousBandEnergy_congr_window`).
- `Analysis.atrousRecentWindow`, `Analysis.atrousWindowMedian`, `Analysis.atrousFluctuationRatio`: causal sample-median trend baseline and fluctuation-to-trend ratio with positivity preservation, positive scale invariance (`Analysis.atrousFluctuationRatio_smul_pos`), constant vanishing, and concrete 4-point benchmarks (`Analysis.atrousFluctuationRatio_benchmark_increasing`, `Analysis.atrousFluctuationRatio_benchmark_oscillating`).

**Public declarations** (extracted from source; the module docstring lists none)

`atrousApprox`, `atrousApprox_def`, `atrousApprox_zero`, `atrousApprox_const`, `atrousApprox_add`, `atrousApprox_smul`, `atrousDetail`, `atrousDetail_def`, `atrousDetail_zero`, `atrousDetail_const`, `atrousDetail_succ`, `atrousDetail_add`, `atrousDetail_smul`, `atrousApprox_succ_eq_avg`, `atrousDetail_succ_eq_half_diff`, `atrousApprox_succ_add_atrousDetail_succ`, `atrousApprox_succ_sub_atrousDetail_succ`, `atrousDetail_succ_eq_sum_sub`, `atrous_exact_reconstruction`, `atrousApprox_eq_sum_Icc`, `atrous_exact_reconstruction_of_le`, `atrousApprox_congr_window`, `atrousDetail_congr_window`, `atrousApprox_eq_modwtApprox`, `atrousDetail_eq_modwtDetail`, `atrousApprox_eq_modwtApprox_oneBased`, `atrousDetail_eq_modwtDetail_oneBased`, `atrousCausalWindow`, `atrousCausalWindow_def`, `mem_atrousCausalWindow`, `atrousCausalWindow_zero`, `atrousCausalWindow_one`, `card_atrousCausalWindow`, `atrousScaleEnergy`, `atrousScaleEnergy_def`, `atrousScaleEnergy_zero_scale`, `atrousScaleEnergy_zero_window`, `atrousScaleEnergy_one_window`, `atrousScaleEnergy_const`, `atrousScaleEnergy_nonneg` …

**Sources**: [Percival & Walden 2000](https://doi.org/10.1017/cbo9780511841040), *Wavelet Methods for Time Series Analysis*; [Lepik & Hein 2014](https://doi.org/10.1007/978-3-319-04295-4), *Haar Wavelets*; [Mallat 2009](https://doi.org/10.1016/b978-0-12-374370-1.x0001-8), *A Wavelet Tour of Signal Processing*; [Shensa 1992](https://doi.org/10.1109/78.157290), *The discrete wavelet transform: wedding the a trous and Mallat algorithms*; [Mallat 1989](https://doi.org/10.1090/s0002-9947-1989-1008470-5), *Multiresolution Approximations and Wavelet Orthonormal Bases of L^2(R)*; [Stanković & Falkowski 2002](https://doi.org/10.1016/s0045-7906(01)00011-8), *The Haar wavelet transform: its status and achievements*


### Discrete Haar Wavelets and Multiresolution Analysis

`PaperLib.Analysis.WaveletMRA.DiscreteHaar.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/WaveletMRA/DiscreteHaar/Basic.lean) · 50 public theorems · 8 definitions · 606 lines

Foundational theory of the discrete Haar wavelet filter bank, Euclidean filter embeddings, the recursive $J$-level dyadic discrete Haar wavelet transform (DWT) pyramid, discrete Parseval's energy conservation across resolution scales, and exact multiresolution analysis (MRA) reconstruction on `ℕ → ℝ`.

**Main declarations**

- `Analysis.haarMotherVec`, `Analysis.haarScalingVec`: the normalized 2-tap Haar mother wavelet `(1 / √2, -1 / √2)` and scaling filter `(1 / √2, 1 / √2)` on `Fin 2 → ℝ`.
- `Analysis.haarMotherEuclidean`, `Analysis.haarScalingEuclidean`: embeddings of the Haar mother and scaling filters into `EuclideanSpace ℝ (Fin 2)` forming an orthonormal pair (`Analysis.orthonormal_haarEuclidean`).
- `Analysis.sum_haarMotherVec_eq_zero`, `Analysis.sum_haarScalingVec_eq_sqrt_two`, `Analysis.sum_sq_haarMotherVec_eq_one`, `Analysis.norm_sq_haarMotherEuclidean_eq_one`, `Analysis.sum_sq_haarScalingVec_eq_one`, `Analysis.norm_sq_haarScalingEuclidean_eq_one`, `Analysis.dot_haarScalingVec_haarMotherVec_eq_zero`, `Analysis.inner_haarScalingEuclidean_haarMotherEuclidean_eq_zero`, `Analysis.two_point_haar_energy_conservation`: algebraic and Euclidean filter identities.
- `Analysis.haarDwtApprox`, `Analysis.haarDwtDetail`: recursive $J$-level dyadic Haar DWT approximation and detail pyramids on `f : ℕ → ℝ`.
- `Analysis.sum_sq_haarDwtApprox_succ_add_detail`, `Analysis.haarMra_parseval_energy`: one-step dyadic energy conservation and Discrete Parseval's Theorem across $J$ resolution levels.
- `Analysis.haarMraApprox`, `Analysis.haarMraDetail`, `Analysis.haarMra_decomposition`, `Analysis.haarMra_signal_parseval_energy`: piecewise-constant dyadic MRA approximation and detail signals with exact pointwise MRA reconstruction and signal-domain Parseval identity.

**Sources**: [Lepik & Hein 2014](https://doi.org/10.1007/978-3-319-04295-4), *Haar Wavelets*; [Percival & Walden 2000](https://doi.org/10.1017/cbo9780511841040), *Wavelet Methods for Time Series Analysis*; [Wojtaszczyk 1997](https://doi.org/10.1017/cbo9780511623790), *A Mathematical Introduction to Wavelets*; [Mallat 1989](https://doi.org/10.1090/s0002-9947-1989-1008470-5), *Multiresolution Approximations and Wavelet Orthonormal Bases of L^2(R)*; [Stanković & Falkowski 2002](https://doi.org/10.1016/s0045-7906(01)00011-8), *The Haar wavelet transform: its status and achievements*; [Shensa 1992](https://doi.org/10.1109/78.157290), *The discrete wavelet transform: wedding the a trous and Mallat algorithms*


### Periodic Haar Maximal Overlap Discrete Wavelet Transform (MODWT)

`PaperLib.Analysis.WaveletMRA.DiscreteHaar.MODWT` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/WaveletMRA/DiscreteHaar/MODWT.lean) · 43 public theorems · 5 definitions · 501 lines

Foundational theory of the periodic Haar Maximal Overlap Discrete Wavelet Transform (MODWT) on finite signals `f : Fin N → ℝ`, covering the un-decimated MODWT scaling and detail filter pair, circular negative shift permutations `Analysis.circShiftNegPerm`, multi-scale MODWT approximation and detail pyramids (`Analysis.modwtApprox`, `Analysis.modwtDetail`), scale-by-scale and total energy conservation (`Analysis.modwt_step_energy_conservation`, `Analysis.modwt_energy_conservation`), exact pointwise reconstruction (`Analysis.modwt_reconstruction`), and circular shift equivariance (`Analysis.modwtApprox_circShiftNegPerm`, `Analysis.modwtDetail_circShiftNegPerm`, `Analysis.sum_sq_modwtDetail_circShiftNegPerm`).

**Main declarations**

- `Analysis.modwtScalingFilter`, `Analysis.modwtDetailFilter`: the 2-tap Haar MODWT scaling filter `(1 / 2, 1 / 2)` and detail filter `(1 / 2, -1 / 2)` on `Fin 2 → ℝ`, with filter-sum, half-energy, and orthogonality identities.
- `Analysis.circShiftNegPerm`: circular negative shift permutation `n ↦ (n - h) mod N` on `Fin N` for all `N h : ℕ`, with additive composition, commutativity, and sum invariance (`Analysis.sum_comp_circShiftNegPerm`).
- `Analysis.modwtApprox`, `Analysis.modwtDetail`: recursive $j$-level periodic Haar MODWT approximation and detail coefficients on `f : Fin N → ℝ`.
- `Analysis.modwt_step_energy_conservation`, `Analysis.modwt_energy_conservation`: one-step parallelogram energy identity and total MODWT energy conservation across $J$ resolution levels.
- `Analysis.modwt_reconstruction`: exact pointwise reconstruction `f n = modwtApprox f J n + ∑ j ∈ Finset.Icc 1 J, modwtDetail f j n`.
- `Analysis.modwtApprox_circShiftNegPerm`, `Analysis.modwtDetail_circShiftNegPerm`, `Analysis.sum_sq_modwtDetail_circShiftNegPerm`: circular shift equivariance of MODWT coefficients and shift invariance of detail energy at every scale.

**Sources**: [Percival & Walden 2000](https://doi.org/10.1017/cbo9780511841040), *Wavelet Methods for Time Series Analysis*; [Lepik & Hein 2014](https://doi.org/10.1007/978-3-319-04295-4), *Haar Wavelets*; [Mallat 2009](https://doi.org/10.1016/b978-0-12-374370-1.x0001-8), *A Wavelet Tour of Signal Processing*; [Shensa 1992](https://doi.org/10.1109/78.157290), *The discrete wavelet transform: wedding the a trous and Mallat algorithms*; [Stanković & Falkowski 2002](https://doi.org/10.1016/s0045-7906(01)00011-8), *The Haar wavelet transform: its status and achievements*; [Cohen, Daubechies & Vial 1993](https://doi.org/10.1006/acha.1993.1005), *Wavelets on the Interval and Fast Wavelet Transforms*


### Generalized Meyer Wavelets from Continuous Cutoff Functions

`PaperLib.Analysis.WaveletMRA.GeneralizedMeyer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/WaveletMRA/GeneralizedMeyer.lean) · 74 public theorems · 10 definitions · 1,445 lines

Flags: 2 formalization caveats

Given a bandwidth overlap parameter $a \in (0, \pi / 3)$ and a continuous cutoff function $\theta : \mathbb{R} \to \mathbb{R}$ satisfying $\theta(x) = 0$ for $x \le -a$, $\theta(x) = \pi / 2$ for $x \ge a$, and $\theta(-x) + \theta(x) = \pi / 2$ for all $x \in \mathbb{R}$, this module constructs the generalized Meyer scaling profile $b_a(\xi) = \cos(\theta(|\xi| - \pi))$ and wavelet profile $b_{\mathrm{w}}(\xi) = \sin(\theta(|\xi| - \pi))\,b_a(\xi / 2)$, proves the $2\pi$-periodic spectral partition of unity $\sum_{k \in \mathbb{Z}} b_a(\xi + 2\pi k)^2 = 1$, constructs the generalized Meyer scaling function $\varphi \in L^2(\mathbb{R}, \mathbb{C})$ and complex dyadic MRA $(V_k)_{k \in \mathbb{Z}}$ sandwiched between band-limited subspaces $B_{2^k(\pi - a)}(\mathbb{R}) \subseteq V_k \subseteq B_{2^k(\pi + a)}(\mathbb{R})$, identifies the low-pass filter $m_0$, and derives the generalized Meyer mother wavelet $\psi$ and orthonormal wavelet Hilbert basis $\{\psi_{k, n}\}_{(k, n) \in \mathbb{Z}^2}$ of $L^2(\mathbb{R}, \mathbb{C})$ together with its normalized angular-frequency Fourier formulas.

**Main declarations**

- `MeasureTheory.IsGeneralizedMeyerCutoff`, `MeasureTheory.sinRampCutoff`, `MeasureTheory.isGeneralizedMeyerCutoff_sinRampCutoff`, `MeasureTheory.exists_isGeneralizedMeyerCutoff`, `MeasureTheory.not_isGeneralizedMeyerCutoff_of_nonpos`, `MeasureTheory.not_isGeneralizedMeyerCutoff_of_pi_div_three_le`
- `MeasureTheory.generalizedMeyerScalingProfile`, `MeasureTheory.spectralPeriodization_generalizedMeyerScalingProfile_eq_one`, `MeasureTheory.generalizedMeyerScalingLp`, `MeasureTheory.bochnerPlancherelEquiv_generalizedMeyerScalingLp`, `MeasureTheory.coeFn_generalizedMeyerScalingLp`, `MeasureTheory.orthonormal_translateLp_generalizedMeyerScalingLp`
- `MeasureTheory.generalizedMeyerSubspace`, `MeasureTheory.bandLimitedSubspace_le_generalizedMeyerSubspace`, `MeasureTheory.generalizedMeyerSubspace_le_bandLimitedSubspace`, `MeasureTheory.generalizedMeyerMRA`
- `MeasureTheory.generalizedMeyerLowPassFilter`, `MeasureTheory.mraLowPassFilter_generalizedMeyerMRA_ae_eq`, `MeasureTheory.generalizedMeyerWaveletProfile`, `MeasureTheory.generalizedMeyerWaveletProfile_support`
- `MeasureTheory.generalizedMeyerMotherWavelet`, `MeasureTheory.generalizedMeyerWaveletHilbertBasis`, `MeasureTheory.bochnerPlancherelEquiv_generalizedMeyerMotherWavelet`, `MeasureTheory.generalizedMeyerMotherFun`, `MeasureTheory.coeFn_generalizedMeyerMotherWavelet`, `MeasureTheory.generalizedMeyerMotherFun_eq_angularFourierScaled`, `MeasureTheory.generalizedMeyerMotherFun_im_eq_zero`, `MeasureTheory.angularFourierScaled_generalizedMeyerMotherFun`, `MeasureTheory.angularInvFourier_generalizedMeyerMotherFun`

**Sources**: [Hernández & Weiss 1996](https://doi.org/10.1201/9781420049985), *A First Course on Wavelets*; [Meyer & Salinger 1989](https://doi.org/10.1017/cbo9780511623820), *Wavelets and Operators*; [Pinsky 2009](https://doi.org/10.1090/gsm/102), *Introduction to Fourier Analysis and Wavelets*; [Mallat 1989](https://doi.org/10.1090/s0002-9947-1989-1008470-5), *Multiresolution Approximations and Wavelet Orthonormal Bases of L^2(R)*; [Ron & Shen 1995](https://doi.org/10.4153/cjm-1995-056-1), *Frames and Stable Bases for Shift-Invariant Subspaces of L2(ℝd)*


### Haar Multiresolution Analysis and Haar Wavelet Hilbert Basis

`PaperLib.Analysis.WaveletMRA.HaarMRA` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/WaveletMRA/HaarMRA.lean) · 24 public theorems · 2 definitions · 971 lines

Constructs the classical Haar multiresolution analysis (MRA) in $L^2(\mathbb{R}, \mathbb{C})$ from the scaling function $\varphi = \mathbf{1}_{[0, 1)}$ (`haarScalingLp`), defines the nested dyadic piecewise-constant subspaces $V_k = \overline{\mathrm{span}}\{D_{2^k} T_n \varphi : n \in \mathbb{Z}\}$, proves the five complex dyadic MRA axioms (`haarMRA_isComplexDyadicMRA`), evaluates the Haar two-scale scaling and Mallat–Meyer wavelet coefficients, identifies the resulting mother wavelet as $-\mathbf{1}_{[0, 1/2)} + \mathbf{1}_{[1/2, 1)}$ almost everywhere, and constructs the Haar wavelet Hilbert basis of $L^2(\mathbb{R}, \mathbb{C})$.

**Main declarations**

- `MeasureTheory.coeFn_dyadicAtomLp_haarScalingLp`, `MeasureTheory.dyadicAtomLp_haarScalingLp_twoScale`: almost-everywhere dyadic-interval indicator formula and two-scale refinement identity for `dyadicAtomLp haarScalingLp k n`.
- `MeasureTheory.haarMRASpace`, `MeasureTheory.haarMRASpace_def`, `MeasureTheory.isClosed_haarMRASpace`, `MeasureTheory.completeSpace_haarMRASpace`, `MeasureTheory.dyadicAtomLp_haarScalingLp_mem`, `MeasureTheory.haarMRASpace_mono`, `MeasureTheory.haarMRASpace_dilate_iff`, `MeasureTheory.iInter_haarMRASpace_eq_singleton_zero`, `MeasureTheory.closure_iUnion_haarMRASpace_eq_univ`: Haar MRA subspaces and verification of closedness, nesting, dyadic self-similarity, trivial intersection, and density.
- `MeasureTheory.haarMRA_isComplexDyadicMRA`: verification of `IsComplexDyadicMRA haarMRASpace haarScalingLp`.
- `MeasureTheory.mraScalingCoeff_haarScalingLp`, `MeasureTheory.mraScalingCoeff_haarScalingLp_zero`, `MeasureTheory.mraScalingCoeff_haarScalingLp_one`, `MeasureTheory.mraScalingCoeff_haarScalingLp_of_ne`, `MeasureTheory.mraWaveletCoeff_haarScalingLp`, `MeasureTheory.mraWaveletCoeff_haarScalingLp_zero`, `MeasureTheory.mraWaveletCoeff_haarScalingLp_one`, `MeasureTheory.mraWaveletCoeff_haarScalingLp_of_ne`, `MeasureTheory.mallatMotherWavelet_haarMRA_eq`, `MeasureTheory.coeFn_mallatMotherWavelet_haarMRA`: exact Haar scaling and Mallat–Meyer wavelet coefficients and explicit mother wavelet formula.
- `MeasureTheory.haarWaveletHilbertBasis`, `MeasureTheory.haarWaveletHilbertBasis_def`, `MeasureTheory.coe_haarWaveletHilbertBasis`, `MeasureTheory.haarScalingLp_mem_haarMRASpace_zero`, `MeasureTheory.mallatMotherWavelet_haarMRA_ne_zero`: Haar wavelet Hilbert basis of $L^2(\mathbb{R}, \mathbb{C})$ and concrete non-vacuity checks.

**Sources**: [Wojtaszczyk 1997](https://doi.org/10.1017/cbo9780511623790), *A Mathematical Introduction to Wavelets*; [Lepik & Hein 2014](https://doi.org/10.1007/978-3-319-04295-4), *Haar Wavelets*; [Hernández & Weiss 1996](https://doi.org/10.1201/9781420049985), *A First Course on Wavelets*; [Mallat 1989](https://doi.org/10.1090/s0002-9947-1989-1008470-5), *Multiresolution Approximations and Wavelet Orthonormal Bases of L^2(R)*; [Stanković & Falkowski 2002](https://doi.org/10.1016/s0045-7906(01)00011-8), *The Haar wavelet transform: its status and achievements*


### Mallat–Meyer Wavelet Construction for Complex Dyadic MRAs

`PaperLib.Analysis.WaveletMRA.MallatWavelet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/WaveletMRA/MallatWavelet.lean) · 58 public theorems · 18 definitions · 1,411 lines

Given a complex dyadic multiresolution analysis (MRA) $(V_k)_{k \in \mathbb{Z}}$ in $L^2(\mathbb{R}, \mathbb{C})$ with scaling function $\varphi \in V_0$, this module constructs the detail subspaces $W_k = V_{k+1} \cap V_k^\perp$, proves the orthogonal Hilbert decomposition $L^2(\mathbb{R}, \mathbb{C}) = \bigoplus_{k \in \mathbb{Z}} W_k$, constructs the canonical Mallat–Meyer mother wavelet $$\psi = \sum_{k \in \mathbb{Z}} (-1)^{1 - k}\,\overline{c_{1 - k}}\,\varphi_{1, k} \in W_0$$ from $c_n = \langle \varphi_{1, n}, \varphi \rangle$, proves via $L^2(\mathbb{T}_{2\pi})$ spectral transfer and the QMF identities of `ShiftOrthogonality` that $\{T_n \psi\}_{n \in \mathbb{Z}}$ is a Hilbert basis of $W_0$ and $\{\psi_{k, n}\}_{(k, n) \in \mathbb{Z}^2}$ is a Hilbert basis of $L^2(\mathbb{R}, \mathbb{C})$, and verifies the classical Shannon MRA as a concrete non-vacuity witness.

**Main declarations**

- **Dyadic atoms & Fourier dilation**: `MeasureTheory.dyadicAtomLp`, `MeasureTheory.dyadicAtomLp_def`, `MeasureTheory.coeFn_dyadicAtomLp`, `MeasureTheory.dyadicAtomLp_zero`, `MeasureTheory.dilate2_dyadicAtomLp`, `MeasureTheory.orthonormal_dyadicAtomLp_level`, `MeasureTheory.bochnerPlancherelEquiv_dilateLinearIsometryEquiv`, `MeasureTheory.bochnerPlancherelEquiv_dyadicAtomLp_one`.
- **Complex dyadic MRA**: `MeasureTheory.IsComplexDyadicMRA`, `MeasureTheory.isComplexDyadicMRA_def`, `MeasureTheory.IsComplexDyadicMRA.orthonormal_translateLp`, `MeasureTheory.IsComplexDyadicMRA.hilbertBasisLevel`, `MeasureTheory.IsComplexDyadicMRA.coe_hilbertBasisLevel`.
- **Detail subspaces & orthogonal decomposition**: `MeasureTheory.mraDetailSpace`, `MeasureTheory.mraDetailSpace_def`, `MeasureTheory.mem_mraDetailSpace_iff`, `MeasureTheory.isClosed_mraDetailSpace`, `MeasureTheory.completeSpace_mraDetailSpace`, `MeasureTheory.mraDetailSpace_dilate_iff`, `MeasureTheory.mraDetailSpace_pairwise_orthogonal`, `MeasureTheory.orthogonal_iSup_mraDetailSpace_eq_bot`, `MeasureTheory.iSup_mraDetailSpace_dense`, `MeasureTheory.mraWaveletHilbertBasisOfDetailBasis`.
- **Mallat–Meyer mother wavelet & completeness theorem**: `MeasureTheory.mraScalingCoeff`, `MeasureTheory.mraWaveletCoeff`, `MeasureTheory.mallatMotherWavelet`, `MeasureTheory.hasSum_mallatMotherWavelet`, `MeasureTheory.mraLevelOneSymbol`, `MeasureTheory.mraLevelOneFilter`, `MeasureTheory.ae_bochnerPlancherelEquiv_two_mul_of_mem_V_one`, `MeasureTheory.mraLowPassSymbol`, `MeasureTheory.mraHighPassSymbol`, `MeasureTheory.mraLowPassFilter`, `MeasureTheory.mraHighPassFilter`, `MeasureTheory.mraLowPassFilter_qmf`, `MeasureTheory.mraHighPassFilter_ae_eq_canonicalHighPass`, `MeasureTheory.orthonormal_translateLp_mallatMotherWavelet`, `MeasureTheory.translateLp_mallatMotherWavelet_mem_mraDetailSpace`, `MeasureTheory.mallatDetailHilbertBasis`, `MeasureTheory.coe_mallatDetailHilbertBasis`, `MeasureTheory.mallatWaveletHilbertBasis`, `MeasureTheory.coe_mallatWaveletHilbertBasis`.
- **Concrete non-vacuity witness**: `MeasureTheory.shannonMRA_isComplexDyadicMRA`, `MeasureTheory.shannonWaveletHilbertBasis`.

**Sources**: [Meyer & Salinger 1989](https://doi.org/10.1017/cbo9780511623820), *Wavelets and Operators*; [Mallat 2009](https://doi.org/10.1016/b978-0-12-374370-1.x0001-8), *A Wavelet Tour of Signal Processing*; [Wojtaszczyk 1997](https://doi.org/10.1017/cbo9780511623790), *A Mathematical Introduction to Wavelets*; [Mallat 1989](https://doi.org/10.1090/s0002-9947-1989-1008470-5), *Multiresolution Approximations and Wavelet Orthonormal Bases of L^2(R)*; [Daubechies 1988](https://doi.org/10.1002/cpa.3160410705), *Orthonormal bases of compactly supported wavelets*; [Ron & Shen 1995](https://doi.org/10.4153/cjm-1995-056-1), *Frames and Stable Bases for Shift-Invariant Subspaces of L2(ℝd)*


### Whittaker–Shannon–Kotelnikov Sampling Theorem

`PaperLib.Analysis.WaveletMRA.ShannonSampling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/WaveletMRA/ShannonSampling.lean) · 32 public theorems · 7 definitions · 871 lines

Flags: 2 formalization caveats

On $\mathbb{R}$ equipped with Lebesgue measure, the angular-frequency Bochner–Plancherel unitary equivalence `Lp.bochnerPlancherelEquiv ℝ ℂ` defines the $\Omega$-band-limited subspace `Lp.bandLimitedSubspace ℝ ℂ Ω` of functions whose $L^2$ spectrum vanishes almost everywhere on $\{\xi \in \mathbb{R} : |\xi| > \Omega\}$.

**Main declarations**

- `MeasureTheory.sincSampleFun`, `MeasureTheory.sincSampleSpectrum`, `MeasureTheory.sincSampleLp`: sinc sampling functions, their compactly supported exponential spectra, and their `L²` classes.
- `MeasureTheory.bochnerFourierInv_sincSampleSpectrum`, `MeasureTheory.integrable_sincSampleSpectrum`, `MeasureTheory.memLp_two_sincSampleSpectrum`, `MeasureTheory.coeFn_sincSampleLp`, `MeasureTheory.coeFn_bochnerPlancherelEquiv_sincSampleLp`, `MeasureTheory.memLp_two_sincSampleFun`: spectral inversion, integrability, and `L²` representative identities.
- `MeasureTheory.orthonormal_sincSampleLp`, `MeasureTheory.sincSampleLp_mem_bandLimitedSubspace`, `MeasureTheory.isClosed_bandLimitedSubspace`, `MeasureTheory.completeSpace_bandLimitedSubspace`, `MeasureTheory.shannonHilbertBasis`, `MeasureTheory.coe_shannonHilbertBasis`: orthonormality, closedness/completeness of `Lp.bandLimitedSubspace ℝ ℂ Ω`, and the Shannon Hilbert basis.
- `MeasureTheory.bandLimitedContRep`, `MeasureTheory.continuous_bandLimitedContRep`, `MeasureTheory.norm_bandLimitedContRep_le`, `MeasureTheory.bandLimitedEvalCLM`, `MeasureTheory.Lp.IsBandLimited.coeFn_ae_eq_bandLimitedContRep`, `MeasureTheory.IsBandLimited.eq_bandLimitedContRep_of_continuous`: canonical continuous representative, uniform Cauchy–Schwarz bound, and bounded point evaluation.
- `MeasureTheory.inner_sincSampleLp_eq_bandLimitedContRep`, `MeasureTheory.Lp.IsBandLimited.hasSum_shannon_L2`, `MeasureTheory.Lp.IsBandLimited.hasSum_shannon_pointwise`, `MeasureTheory.IsBandLimited.hasSum_shannon`, `MeasureTheory.IsBandLimited.eq_tsum_shannon`, `MeasureTheory.Lp.IsBandLimited.hasSum_norm_sq_samples`: sample inner-product formula, `L²` and pointwise Whittaker–Shannon–Kotelnikov sampling expansions, and Parseval sample energy identity.
- `MeasureTheory.sincSampleFun_zero_bandLimited`, `MeasureTheory.sincSampleLp_ne_zero`: concrete non-vacuity witnesses.

**Sources**: [Marks 1991](https://doi.org/10.1007/978-1-4613-9708-3), *Introduction to Shannon Sampling and Interpolation Theory*; [Seip 2004](https://doi.org/10.1090/ulect/033), *Interpolation and Sampling in Spaces of Analytic Functions*; [Pinsky 2009](https://doi.org/10.1090/gsm/102), *Introduction to Fourier Analysis and Wavelets*; [Jerri 1977](https://doi.org/10.1109/proc.1977.10771), *The Shannon sampling theorem—Its various extensions and applications: A tutorial review*; [Unser 2000](https://doi.org/10.1109/5.843002), *Sampling-50 years after Shannon*; [Landau 1967](https://doi.org/10.1007/bf02395039), *Necessary density conditions for sampling and interpolation of certain entire functions*


### Shift Orthogonality, Spectral Periodization, and QMF Identities

`PaperLib.Analysis.WaveletMRA.ShiftOrthogonality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/WaveletMRA/ShiftOrthogonality.lean) · 48 public theorems · 7 definitions · 1,235 lines

Flags: 3 formalization caveats

Reusable Fourier-domain theory of integer-shift orthonormal systems in $L^2(\mathbb{R}, \mathbb{C})$, $2\pi$-periodization of integrable functions, Mallat–Meyer spectral periodization brackets, two-scale refinement and quadrature mirror filter (QMF) identities, canonical QMF polyphase matrices and high-pass filters, anti-periodic Fourier coefficient vanishing, and concrete Haar scaling and QMF witnesses.

**Main declarations**

- **Angular-frequency translation law**: `MeasureTheory.bochnerPlancherelEquiv_translateLp`, `MeasureTheory.inner_translateLp_translateLp`, `MeasureTheory.inner_translateLp_eq_integral`.
- **$2\pi$-periodization & spectral brackets**: `MeasureTheory.periodizeTwoPi`, `MeasureTheory.periodizeTwoPi_def`, `MeasureTheory.periodizeTwoPi_apply`, `MeasureTheory.periodizeTwoPi_add_two_pi`, `MeasureTheory.periodizeTwoPi_periodic`, `MeasureTheory.ae_summable_norm_periodizeTwoPi`, `MeasureTheory.ae_summable_periodizeTwoPi`, `MeasureTheory.integrableOn_periodizeTwoPi_Ioc`, `MeasureTheory.integral_periodizeTwoPi_Ioc`, `MeasureTheory.integral_exp_mul_periodizeTwoPi_Ioc`, `MeasureTheory.spectralPeriodization`, `MeasureTheory.spectralPeriodizationNormSq`, `MeasureTheory.spectralPeriodization_self`, `MeasureTheory.fourierCoeffOn_spectralPeriodization`.
- **Mallat–Meyer shift orthogonality & orthonormality**: `MeasureTheory.forall_inner_translateLp_eq_zero_iff`, `MeasureTheory.orthonormal_translateLp_iff_spectralPeriodizationNormSq`, `MeasureTheory.orthonormal_translateLp_iff_fourierTransform`.
- **Two-scale refinement, QMF identities & anti-periodic Fourier coefficients**: `MeasureTheory.qmf_norm_sq_add_shift_pi`, `MeasureTheory.qmf_cross_orthogonality_iff`, `MeasureTheory.qmf_wavelet_orthonormal_iff`, `MeasureTheory.qmfPolyphaseMatrix`, `MeasureTheory.qmfPolyphaseMatrix_mul_conjTranspose_eq_one_iff`, `MeasureTheory.canonicalHighPass`, `MeasureTheory.canonicalHighPass_periodic`, `MeasureTheory.canonicalHighPass_qmf_unitary`, `MeasureTheory.fourierCoeffOn_two_mul_eq_zero_of_antiperiodic`.
- **Concrete non-vacuity witnesses**: `MeasureTheory.haarScalingLp`, `MeasureTheory.orthonormal_translateLp_haarScalingLp`, `MeasureTheory.spectralPeriodizationNormSq_haarScalingLp`, `MeasureTheory.not_orthonormal_translateLp_zero`, `MeasureTheory.haarLowPassFilter`, `MeasureTheory.haarLowPassFilter_qmf_unitary`.

**Sources**: [Wojtaszczyk 1997](https://doi.org/10.1017/cbo9780511623790), *A Mathematical Introduction to Wavelets*; [Hernández & Weiss 1996](https://doi.org/10.1201/9781420049985), *A First Course on Wavelets*; [Meyer & Salinger 1989](https://doi.org/10.1017/cbo9780511623820), *Wavelets and Operators*; [Mallat 1989](https://doi.org/10.1090/s0002-9947-1989-1008470-5), *Multiresolution Approximations and Wavelet Orthonormal Bases of L^2(R)*; [Ron & Shen 1995](https://doi.org/10.4153/cjm-1995-056-1), *Frames and Stable Bases for Shift-Invariant Subspaces of L2(ℝd)*; [Ron & Shen 1997](https://doi.org/10.1215/s0012-7094-97-08913-4), *Weyl-Heisenberg frames and Riesz bases in L2(ℝd)*


