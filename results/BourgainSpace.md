# Bourgain Space

Area `PaperLib.Analysis.BourgainSpace` of DeepMind's PaperLib: 14 modules, 527 public theorems, 176 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 57 | Two-Branch Bourgain Spaces and Continuous Time Embedding |
| `BracketCalculus` | 38 | One-Dimensional Absolute Bracket Calculus for Bourgain Spaces |
| `CutoffDuhamel` | 12 | One-dimensional temporal cutoff Duhamel primitive estimate |
| `ModulatedDiscrete` | 24 | Modulated Discrete Bourgain Spaces and Mode Duhamel Operators |
| `PeriodicAiryCutoff` | 30 | Periodic Airy Sharp Time-Indicator Cutoff on Bourgain Spaces |
| `PeriodicAiryDuhamel` | 11 | Periodic Airy Duhamel Estimate in Bourgain Spaces |
| `PeriodicAiryLinear` | 48 | Periodic Airy Group, Smooth Temporal Cutoff, and Linear Bourgain Estimate |
| `PeriodicAiryShift` | 53 | Periodic Airy Time-Translation Isometries and Interval Restriction Norms |
| `PeriodicL4Conv` | 14 | Periodic Airy $X^{0, 1/3}$ Bilinear Spacetime Convolution Estimate |
| `PeriodicL4Strichartz` | 3 | Bourgain's Periodic $L^4_{x,t}$ Airy Strichartz Estimate |
| `PeriodicMixedStrichartz` | 30 | 1D Fractional Sobolev Embeddings and Mixed-Norm Periodic Airy Strichartz Estimates |
| `PeriodicSobolev` | 105 | Scaled Periodic Sobolev Spaces and Admissible Frequency-Lattice Bounds |
| `PeriodicXsb` | 82 | Periodic Airy Bourgain Spaces and Continuous Time-Slice Embeddings |
| `TrilinearDuality` | 20 | Trilinear Convolution-Multiplier Slicing and `L²` Self-Duality |

### Two-Branch Bourgain Spaces and Continuous Time Embedding

`PaperLib.Analysis.BourgainSpace.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BourgainSpace/Basic.lean) · 57 public theorems · 23 definitions · 1,477 lines

Foundational theory of two-branch Bourgain spaces $X_{s,b}(\gamma)$ for continuous, nonnegative, polynomially bounded dispersion relations $\gamma : \mathbb{R} \to \mathbb{R}$, with the even-in-$\tau$ two-branch weight $w_{\gamma,s,b}(\tau,\xi) = (1 + |2\pi|\tau| - \gamma(2\pi\xi)|)^b (1 + |2\pi\xi|)^s$ under Mathlib's $2\pi$-normalized Fourier transform (as distinct from the one-branch weight $(1 + |2\pi\tau - \gamma(2\pi\xi)|)^b (1 + |2\pi\xi|)^s$).

**Main declarations**

- `MeasureTheory.HasPolyDispersion`: polynomial-growth nonnegative dispersion relations.
- `MeasureTheory.bourgainWeight`, `MeasureTheory.BourgainSpace`, `BourgainSpace.toFreqL2ₗᵢ`, `BourgainSpace.fourierFun`: two-branch weight and Hilbert space $X_{s,b}(\gamma)$.
- `MeasureTheory.BourgainSpace.ofSchwartz`, `denseRange_ofSchwartz`, `toDistr`, `toDistr_injective`, `inclusion`, `not_surjective_inclusion_of_lt`: Schwartz density, distribution embedding, and contractive order inclusions.
- `MeasureTheory.BourgainSpace.evalTimeAt`, `evalTimeCLM`: continuous embedding $X_{s,b} \hookrightarrow C_b(\mathbb{R}, H^s(\mathbb{R}))$ for $b > 1/2$.
- `MeasureTheory.BourgainSpace.restrictKernel`, `MeasureTheory.BourgainSpaceRestrict`, `BourgainSpaceRestrict.norm_mkQ_eq_sInf`, `toContinuousMapCLM`, `BourgainSpace.timeShiftₗᵢ`: localized restriction spaces $X_{s,b}^T$ and isometric time shifts.

**Literature-linked results**

- *theorem, close match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.BourgainSpace.Basic: two-branch Bourgain spaces for polynomially bounded dispersion relations, Schwartz density, tempered distribution embeddings, time-slice evaluations, and localized interval restriction spaces. (66 declarations; Bourgain 1993; Bourgain 1993; Ginibre, Tsutsumi & Velo 1997)

**Sources**: [Linares & Ponce 2014](https://doi.org/10.1007/978-1-4939-2181-2), *Introduction to Nonlinear Dispersive Equations*; [Cazenave 2003](https://doi.org/10.1090/cln/010), *Semilinear Schrödinger Equations*; [Bahouri, Chemin & Danchin 2011](https://doi.org/10.1007/978-3-642-16830-7), *Fourier Analysis and Nonlinear Partial Differential Equations*; [Bourgain 1993](https://doi.org/10.1007/bf01895688), *Fourier transform restriction phenomena for certain lattice subsets and applications to nonlinear evolution equations*; [Ginibre, Tsutsumi & Velo 1997](https://doi.org/10.1006/jfan.1997.3148), *On the Cauchy Problem for the Zakharov System*; [Bourgain 1993](https://doi.org/10.1007/bf01896020), *Fourier transform restriction phenomena for certain lattice subsets and applications to nonlinear evolution equations*


### One-Dimensional Absolute Bracket Calculus for Bourgain Spaces

`PaperLib.Analysis.BourgainSpace.BracketCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BourgainSpace/BracketCalculus.lean) · 38 public theorems · 1 definitions · 922 lines

This module develops the one-dimensional bracket calculus for the absolute bracket $\langle x \rangle = 1 + |x|$ on $\mathbb{R}$ used in bilinear and multilinear Fourier restriction ($X_{s,b}$) estimates:

1. **Absolute bracket API and Japanese bracket comparability**: positivity, symmetry, Peetre's inequality, comparability with the Euclidean Japanese bracket $\sqrt{1 + x^2}$, and exact integrability and Bochner/Lebesgue integral evaluation of $\langle x - \alpha \rangle^{-p}$ for $p > 1$.
2. **Ginibre–Tsutsumi–Velo (1997) one-dimensional bracket convolution inequality**: integrability and sharp decay bound $\int_{\mathbb{R}} \langle x - \alpha \rangle^{-p} \langle x - \beta \rangle^{-q}\,dx \le c \langle \alpha - \beta \rangle^{-\min(p, q, p + q - 1)}$ for $p, q > 0$, $p + q > 1$, and $\max(p, q) \ne 1$, together with its `ℝ≥0∞` Lebesgue integral counterpart and sharp logarithmic-divergence counterexamples whenever $\max(p, q) = 1$.
3. **Bekiranov–Ogawa–Ponce (1998) quadratic bracket integral**: integrability and sharp $|a_2|^{-1/2}$-scaled uniform bound on $\int_{\mathbb{R}} \langle a_0 + a_1 x + a_2 x^2 \rangle^{-q}\,dx$ for $q > 1/2$ and $a_2 \ne 0$, uniform bounds under a positive lower bound $m \le |a_2|$ (both Bochner and `ℝ≥0∞` Lebesgue), and sharp counterexamples for $a_1 = a_2 = 0$ and unguarded $a_2 \ne 0$.
4. **Fractional-Leibniz bracket splitting**: power-splitting inequality $\langle \xi \rangle^{s'} \le 2^{s' - s} (\langle \xi \rangle^s \langle \xi_1 \rangle^{s' - s} + \langle \xi \rangle^s \langle \xi - \xi_1 \rangle^{s' - s})$ for $s \le s'$, the sharp constant-$1$ bound for $0 \le s' - s \le 1$, and a sharp counterexample refuting constant $1$ whenever $s' - s > 1$.

**Main declarations**

- `MeasureTheory.absBracket`, `MeasureTheory.absBracket_le_mul`, `MeasureTheory.sqrt_one_add_sq_le_absBracket`, `MeasureTheory.absBracket_le_sqrt_two_mul_sqrt_one_add_sq`, `MeasureTheory.integrable_absBracket_rpow_neg`, `MeasureTheory.integral_absBracket_rpow_neg`, `MeasureTheory.lintegral_absBracket_rpow_neg`
- `MeasureTheory.integrable_absBracket_sub_mul`, `MeasureTheory.exists_integral_absBracket_sub_mul_le`, `MeasureTheory.exists_lintegral_absBracket_sub_mul_le`, `MeasureTheory.not_exists_integral_absBracket_sub_mul_le_of_max_eq_one`, `MeasureTheory.not_exists_integral_absBracket_sub_mul_le_unconditional`
- `MeasureTheory.integrable_absBracket_quadratic`, `MeasureTheory.exists_mul_integral_absBracket_quadratic_le`, `MeasureTheory.exists_integral_absBracket_quadratic_le_of_le_abs`, `MeasureTheory.exists_lintegral_absBracket_quadratic_le_of_le_abs`, `MeasureTheory.not_integrable_absBracket_quadratic_zero`, `MeasureTheory.not_exists_integral_absBracket_quadratic_le_const`
- `MeasureTheory.absBracket_rpow_le_two_rpow_mul_add`, `MeasureTheory.absBracket_rpow_le_add_of_sub_le_one`, `MeasureTheory.not_forall_absBracket_rpow_le_add_of_one_lt_sub`

**Literature-linked results**

- *theorem, close match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.BourgainSpace.BracketCalculus: one-dimensional absolute bracket calculus, Peetre inequalities, Japanese bracket comparability, and dyadic convolution integrals for Fourier restriction estimates. (38 declarations; Kenig, Ponce & Vega 1996; Tao 2001; Colliander, Keel, Staffilani et al. 2003)

**Sources**: [Linares & Ponce 2014](https://doi.org/10.1007/978-1-4939-2181-2), *Introduction to Nonlinear Dispersive Equations*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1230-8), *Modern Fourier Analysis*; [Kenig, Ponce & Vega 1996](https://doi.org/10.1090/s0894-0347-96-00200-7), *A bilinear estimate with applications to the KdV equation*; [Tao 2001](https://doi.org/10.1353/ajm.2001.0035), *Multilinear weighted convolution of L 2 functions, and applications to nonlinear dispersive equations*; [Colliander, Keel, Staffilani et al. 2003](https://doi.org/10.1090/s0894-0347-03-00421-1), *Sharp global well-posedness for KdV and modified KdV on ℝ and 𝕋*


### One-dimensional temporal cutoff Duhamel primitive estimate

`PaperLib.Analysis.BourgainSpace.CutoffDuhamel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BourgainSpace/CutoffDuhamel.lean) · 12 public theorems · 15 definitions · 1,472 lines

Flags: 1 formalization caveat

This file formalizes the fundamental one-dimensional temporal cutoff Duhamel primitive estimate of Ginibre (1996) on Mathlib's Bessel-potential spaces `H^{s}(ℝ) = BesselPotentialSpace ℝ ℂ s 2`, together with sharpness counterexamples showing that the operator norm cannot in general be bounded by `1`.

**Main declarations**

- `MeasureTheory.cutoffPrimitiveFun`: the pointwise temporal cutoff primitive `t ↦ θ (t / T) * ∫ s in (0 : ℝ)..t, g s`.
- `MeasureTheory.cutoffPrimitiveSchwartz`: the cutoff primitive of a Schwartz function as a compactly supported Schwartz function in `𝓢(ℝ, ℂ)`.
- `MeasureTheory.exists_const_bessel_vs_angBracket`: pointwise equivalence of the Bessel weight `(1 + τ ^ 2) ^ (s / 2)` and the angular bracket `(1 + |2 * π * τ|) ^ s` for all `s : ℝ`.
- `MeasureTheory.cutoffPrimitiveCLM`: the bounded extension `H^{b'}(ℝ) →L[ℂ] H^{b}(ℝ)` of the temporal cutoff primitive operator for `-1 / 2 < b' ≤ 0`, `0 ≤ b ≤ b' + 1`, and `0 < T ≤ 1`.
- `MeasureTheory.cutoffPrimitiveCLM_toBesselPotentialSpaceCLM`: agreement of `cutoffPrimitiveCLM` with `cutoffPrimitiveSchwartz` on Schwartz functions.
- `MeasureTheory.exists_norm_cutoffPrimitiveCLM_le`: Ginibre's uniform-in-`T` bound `‖cutoffPrimitiveCLM ...‖ ≤ C * T ^ (1 - (b - b'))`.
- `MeasureTheory.exists_admissible_cutoff_not_norm_le_one`: an explicit admissible cutoff `θ` and `g ∈ H^{0}(ℝ)` at `b = b' = 0`, `T = 1` with `‖cutoffPrimitiveCLM ... g‖ > 1 * ‖g‖`.
- `MeasureTheory.not_norm_cutoffPrimitive_angH1_le_one`: for every compactly supported `θ` with `θ = 1` on `[-1, 1]` and every `T > 0`, there exists `g : 𝓢(ℝ, ℂ)` whose angular `H¹` norm of the cutoff primitive strictly exceeds the `L²` norm of `g`.

**Literature-linked results**

- *theorem, close match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.BourgainSpace.CutoffDuhamel: one-dimensional temporal cutoff Duhamel primitive operators on Bessel-potential Sobolev spaces together with operator-norm bounds and sharpness counterexamples. (12 declarations; Ginibre, Tsutsumi & Velo 1997; Kenig, Ponce & Vega 1996; Bourgain 1993)

**Sources**: [Linares & Ponce 2014](https://doi.org/10.1007/978-1-4939-2181-2), *Introduction to Nonlinear Dispersive Equations*; [Cazenave 2003](https://doi.org/10.1090/cln/010), *Semilinear Schrödinger Equations*; [Ginibre, Tsutsumi & Velo 1997](https://doi.org/10.1006/jfan.1997.3148), *On the Cauchy Problem for the Zakharov System*; [Kenig, Ponce & Vega 1996](https://doi.org/10.1090/s0894-0347-96-00200-7), *A bilinear estimate with applications to the KdV equation*; [Bourgain 1993](https://doi.org/10.1007/bf01896020), *Fourier transform restriction phenomena for certain lattice subsets and applications to nonlinear evolution equations*


### Modulated Discrete Bourgain Spaces and Mode Duhamel Operators

`PaperLib.Analysis.BourgainSpace.ModulatedDiscrete` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BourgainSpace/ModulatedDiscrete.lean) · 24 public theorems · 19 definitions · 411 lines

Flags: 7 formalization caveats

This module develops phase-twisted temporal Fourier--Lebesgue norms, discrete modulated Bourgain spaces $X^s_{q,r,\gamma}(\Lambda)$ over an arbitrary real dispersion sequence $\Lambda \colon \mathbb{N} \to \mathbb{R}$, dyadic Littlewood--Paley envelope norms, and inhomogeneous / time-localized mode Duhamel operators:

1. **Angular and phase-twisted temporal Fourier transforms**: `MeasureTheory.angularFourier` and `MeasureTheory.twistedFourier`, with exact frequency-shift and phase-cancellation identities.
2. **Weighted Fourier--Lebesgue norms and H\"older $L^1$ embedding**: extended (`ℝ≥0∞`) and real norms `MeasureTheory.fourierLebesgueENorm`, `MeasureTheory.twistedFourierLebesgueENorm`, and `MeasureTheory.twistedFLInterENorm`, weight monotonicity, and the quantitative H\"older $L^1$ bound for $1 < q < \infty$ and $\gamma > 1 - 1 / q$.
3. **Discrete modulated Bourgain spaces, dyadic envelopes, and Duhamel operators**: `MeasureTheory.discreteBourgainENorm` (defined purely in `ℝ≥0∞` without inner `.toReal` truncation), Hilbertian specialization `MeasureTheory.discreteXsbENorm`, spatial regularity monotonicity, mode projectors, dyadic $H^\sigma$ envelope norm `MeasureTheory.dyadicHsENorm`, and local agreement of `MeasureTheory.modeCutoffDuhamel` with `MeasureTheory.modeDuhamel` on $[-R T, R T]$ (in particular $[-T / 2, T / 2]$).

**Main declarations**

- `MeasureTheory.twistedFourier`, `MeasureTheory.twistedFourier_def`, `MeasureTheory.twistedFourier_eq_angularFourier_sub`, `MeasureTheory.twistedFourier_mul_neg_phase`
- `MeasureTheory.fourierLebesgueENorm`, `MeasureTheory.fourierLebesgueNorm`, `MeasureTheory.twistedFourierLebesgueENorm`, `MeasureTheory.twistedFourierLebesgueNorm`, `MeasureTheory.twistedFLInterENorm`, `MeasureTheory.twistedFLInterNorm`, `MeasureTheory.twistedFourierLebesgueENorm_mono_weight`, `MeasureTheory.lintegral_enorm_twistedFourier_le`, `MeasureTheory.integrable_twistedFourier_of_lt_top`
- `MeasureTheory.discreteBourgainENorm`, `MeasureTheory.discreteBourgainNorm`, `MeasureTheory.discreteXsbENorm`, `MeasureTheory.discreteXsbNorm`, `MeasureTheory.discreteBourgainENorm_mono_reg`
- `MeasureTheory.modeSpectralProj`, `MeasureTheory.modeDyadicProj`, `MeasureTheory.modeDiagMul`, `MeasureTheory.IsDyadicNat`, `MeasureTheory.dyadicHsENorm`, `MeasureTheory.dyadicHsNorm`, `MeasureTheory.modeDuhamel`, `MeasureTheory.modeCutoffDuhamel`, `MeasureTheory.modeCutoffDuhamel_eq_modeDuhamel_of_le`, `MeasureTheory.modeCutoffDuhamel_eq_modeDuhamel`

**Literature-linked results**

- *theorem, related* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.BourgainSpace.ModulatedDiscrete: phase-twisted temporal Fourier-Lebesgue norms, discrete modulated Bourgain spaces over general dispersion sequences, dyadic Littlewood-Paley envelopes, and mode Duhamel operators. (23 declarations; Bourgain 1993; Bourgain 1994; Ginibre, Tsutsumi & Velo 1997)

**Sources**: [Linares & Ponce 2014](https://doi.org/10.1007/978-1-4939-2181-2), *Introduction to Nonlinear Dispersive Equations*; [Angulo Pava 2009](https://doi.org/10.1090/surv/156), *Nonlinear Dispersive Equations*; [Bourgain 1993](https://doi.org/10.1007/bf01895688), *Fourier transform restriction phenomena for certain lattice subsets and applications to nonlinear evolution equations*; [Bourgain 1994](https://doi.org/10.1007/bf02099299), *Periodic nonlinear Schrödinger equation and invariant measures*; [Kuksin 1997](https://doi.org/10.1007/pl00001622), *Oscillations in space-periodic nonlinear Schrödinger equations*; [Ginibre, Tsutsumi & Velo 1997](https://doi.org/10.1006/jfan.1997.3148), *On the Cauchy Problem for the Zakharov System*


### Periodic Airy Sharp Time-Indicator Cutoff on Bourgain Spaces

`PaperLib.Analysis.BourgainSpace.PeriodicAiryCutoff` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BourgainSpace/PeriodicAiryCutoff.lean) · 30 public theorems · 8 definitions · 1,010 lines

Fourier kernel estimates for $\widehat{\mathbf{1}_{[0, T]}}$ ($0 \le T \le 1$) and sharp time-indicator cutoffs $\mathbf{1}_{[0, T]}$ ($0 < T \le 1$) and $\mathbf{1}_{[0, 1]}$ acting as bounded linear operators $X^{s, 1/2}_{\alpha, L} \to X^{s, b}_{\alpha, L}$ for $0 \le b < 1/2$ with universal constants independent of $(\alpha, L, s, T)$, together with the time-slice integral representation on $Y^s_{\alpha, L}$ and symmetry preservation.

**Main declarations**

- `MeasureTheory.sincIntervalKernel`, `MeasureTheory.sincKernel`, `MeasureTheory.sincIntervalKernel_zero`, `MeasureTheory.sincIntervalKernel_of_ne_zero`, `MeasureTheory.sincIntervalKernel_neg`, `MeasureTheory.norm_sincIntervalKernel_le_max`, `MeasureTheory.norm_sincIntervalKernel_le`.
- `MeasureTheory.cutoffIndicatorIntervalCLM`, `MeasureTheory.cutoffIndicatorCLM`, `MeasureTheory.exists_cutoffIndicatorInterval_bound`, `MeasureTheory.exists_cutoffIndicator_bound`.
- `MeasureTheory.fourier_cutoffIndicatorIntervalCLM_eq`, `MeasureTheory.fourier_cutoffIndicatorCLM_eq`, `MeasureTheory.hasZeroMean_cutoffIndicatorIntervalCLM`, `MeasureTheory.isRealValued_cutoffIndicatorIntervalCLM`, `MeasureTheory.hasZeroMean_cutoffIndicatorCLM`, `MeasureTheory.isRealValued_cutoffIndicatorCLM`.
- `MeasureTheory.fourier_cutoffIndicatorIntervalCLM_eq_integral_evalTimeAt`, `MeasureTheory.fourier_cutoffIndicatorCLM_eq_integral_evalTimeAt`, `MeasureTheory.cutoffIndicatorIntervalCLM_congr_evalTimeAt`, `MeasureTheory.exists_cutoffIndicatorIntervalCLM_ne_zero`.

**Literature-linked results**

- *theorem, close match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.BourgainSpace.PeriodicAiryCutoff: sinc Fourier kernels and sharp time-indicator cutoff operators on periodic Airy Bourgain spaces with scale-uniform operator norm bounds. (29 declarations; Bourgain 1993; Colliander, Keel, Staffilani et al. 2003; Ginibre, Tsutsumi & Velo 1997)

**Sources**: [Linares & Ponce 2014](https://doi.org/10.1007/978-1-4939-2181-2), *Introduction to Nonlinear Dispersive Equations*; [Angulo Pava 2009](https://doi.org/10.1090/surv/156), *Nonlinear Dispersive Equations*; [Bourgain 1993](https://doi.org/10.1007/bf01896020), *Fourier transform restriction phenomena for certain lattice subsets and applications to nonlinear evolution equations*; [Colliander, Keel, Staffilani et al. 2003](https://doi.org/10.1090/s0894-0347-03-00421-1), *Sharp global well-posedness for KdV and modified KdV on ℝ and 𝕋*; [Ginibre, Tsutsumi & Velo 1997](https://doi.org/10.1006/jfan.1997.3148), *On the Cauchy Problem for the Zakharov System*


### Periodic Airy Duhamel Estimate in Bourgain Spaces

`PaperLib.Analysis.BourgainSpace.PeriodicAiryDuhamel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BourgainSpace/PeriodicAiryDuhamel.lean) · 11 public theorems · 18 definitions · 1,407 lines

This module develops the Duhamel Airy integral operator and its universal Bourgain-space estimate $Z^s_{\alpha, L} \to Y^s_{\alpha, L}$ via the Colliander--Keel--Staffilani--Takaoka--Tao low/high-modulation decomposition, using the canonical smooth compactly supported temporal cutoff `MeasureTheory.etaCutoff` from `PeriodicAiryLinear`:

- `MeasureTheory.duhamelKernel`: the oscillatory Duhamel kernel $K(\sigma, t) = \int_0^t e^{i t' \sigma}\,dt' = (e^{i t \sigma} - 1)/(i \sigma)$ for $\sigma \ne 0$ and $K(0, t) = t$.
- `MeasureTheory.cutoffDuhamelCLM`: the bounded linear operator $g \mapsto \eta(t) \int_0^t S_{\alpha, L}(t - t') g(t')\,dt' \in Y^s_{\alpha, L}$.
- `MeasureTheory.exists_duhamel_airy_bound`: universal operator norm bound $\|\eta(t) \int_0^t S_{\alpha, L}(t - t') g(t')\,dt'\|_{Y^s_{\alpha, L}} \le C \|g\|_{Z^s_{\alpha, L}}$ independent of $\alpha, L, s$.
- Exact time-slice Fourier coefficient, vanishing at $t = 0$, time-domain integral representation, zero-mean preservation, and real-valuedness preservation.

**Main declarations**

- `MeasureTheory.duhamelKernel`, `MeasureTheory.duhamelKernel_def`, `MeasureTheory.duhamelKernel_apply`, `MeasureTheory.duhamelKernel_zero_right`, `MeasureTheory.duhamelKernel_eq_intervalIntegral`, `MeasureTheory.duhamelKernel_eq_tsum`.
- `MeasureTheory.cutoffDuhamelCLM`, `MeasureTheory.exists_duhamel_airy_bound`, `MeasureTheory.evalTimeAt_cutoffDuhamelCLM_coeff`, `MeasureTheory.evalTimeAt_cutoffDuhamelCLM_zero`, `MeasureTheory.evalTimeAt_cutoffDuhamelCLM_eq_integral`, `MeasureTheory.hasZeroMean_cutoffDuhamelCLM`, `MeasureTheory.isRealValued_cutoffDuhamelCLM`.

**Literature-linked results**

- *theorem, close match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.BourgainSpace.PeriodicAiryDuhamel: oscillatory Duhamel kernels and smooth-cutoff periodic Airy Duhamel estimates via low-and-high modulation decomposition on scaled tori. (9 declarations; Colliander, Keel, Staffilani et al. 2003; Bourgain 1993; Kenig, Ponce & Vega 1996)

**Sources**: [Linares & Ponce 2014](https://doi.org/10.1007/978-1-4939-2181-2), *Introduction to Nonlinear Dispersive Equations*; [Angulo Pava 2009](https://doi.org/10.1090/surv/156), *Nonlinear Dispersive Equations*; [Colliander, Keel, Staffilani et al. 2003](https://doi.org/10.1090/s0894-0347-03-00421-1), *Sharp global well-posedness for KdV and modified KdV on ℝ and 𝕋*; [Bourgain 1993](https://doi.org/10.1007/bf01896020), *Fourier transform restriction phenomena for certain lattice subsets and applications to nonlinear evolution equations*; [Kenig, Ponce & Vega 1996](https://doi.org/10.1090/s0894-0347-96-00200-7), *A bilinear estimate with applications to the KdV equation*


### Periodic Airy Group, Smooth Temporal Cutoff, and Linear Bourgain Estimate

`PaperLib.Analysis.BourgainSpace.PeriodicAiryLinear` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BourgainSpace/PeriodicAiryLinear.lean) · 48 public theorems · 12 definitions · 990 lines

Flags: 1 formalization caveat

This module develops the unitary group, smooth temporal cutoff, and linear Bourgain space estimate for the periodic Airy equation on $H^s(\mathbb{T}_L)$ and $Y^s_{\alpha, L}$:

1. **Reusable Bourgain-space norm and CLM helpers**: slice-wise `ENNReal` bounds for `periodicXsbENorm` and `periodicL2L1ENorm`, together with the constructor `mkPeriodicYCLM` for continuous linear maps into `PeriodicY α L s`.
2. **Periodic Airy group**: the unitary $C_0$-group `airyGroup (α L s t : ℝ) : PeriodicSobolev L s →L[ℂ] PeriodicSobolev L s` together with mean-zero and real-valuedness preservation and strong continuity.
3. **Smooth cutoff and temporal Fourier transform**: `etaCutoff : ℝ → ℝ` ($\eta \in C^\infty_c$, $\eta \equiv 1$ on $[-1, 1]$, $\mathrm{supp}\,\eta \subseteq [-2, 2]$) and `fourierTime` with quadratic decay $|\widehat{\eta}(\tau)| \le C \langle \tau \rangle^{-2}$ and Fourier inversion.
4. **Linear Airy estimate**: `cutoffAiryCLM (α L s : ℝ) : PeriodicSobolev L s →L[ℂ] PeriodicY α L s` with universal bound `exists_linear_airy_bound` and exact time-slice identification `evalTimeAt_cutoffAiryCLM`.

**Main declarations**

- `MeasureTheory.periodicXsbENorm_le_of_slice`, `MeasureTheory.periodicXsbENorm_le_of_sobSlice`, `MeasureTheory.periodicL2L1ENorm_le_of_sobSlice`, `MeasureTheory.periodicL2L1ENorm_le_of_slice`, `MeasureTheory.mkPeriodicYCLM`, `MeasureTheory.fourier_mkPeriodicYCLM`, `MeasureTheory.norm_mkPeriodicYCLM_le`.
- `MeasureTheory.airyGroup`, `MeasureTheory.airyGroup_coeff`, `MeasureTheory.norm_airyGroup`, `MeasureTheory.airyGroup_zero`, `MeasureTheory.airyGroup_add`, `MeasureTheory.airyGroup_hasZeroMean`, `MeasureTheory.airyGroup_isRealValued`, `MeasureTheory.continuous_airyGroup_apply`.
- `MeasureTheory.etaCutoff`, `MeasureTheory.contDiff_etaCutoff`, `MeasureTheory.etaCutoff_eq_one_of_mem_Icc`, `MeasureTheory.etaCutoff_eq_zero_of_two_le_abs`, `MeasureTheory.hasCompactSupport_etaCutoff`, `MeasureTheory.fourierTime`, `MeasureTheory.exists_norm_fourierTime_etaCutoff_le`, `MeasureTheory.fourierTime_inv_eq`, `MeasureTheory.fourierTime_inv_shift_eq`, `MeasureTheory.exists_norm_fourierTime_pow_mul_etaCutoff_le`.
- `MeasureTheory.cutoffAiryCLM`, `MeasureTheory.evalTimeAt_cutoffAiryCLM`, `MeasureTheory.hasZeroMean_cutoffAiryCLM`, `MeasureTheory.isRealValued_cutoffAiryCLM`, `MeasureTheory.exists_linear_airy_bound`.

**Literature-linked results**

- *theorem, close match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.BourgainSpace.PeriodicAiryLinear: the unitary periodic Airy evolution group, smooth temporal bump cutoffs, and scale-uniform linear Bourgain-space estimates. (48 declarations; Bourgain 1993; Colliander, Keel, Staffilani et al. 2003)

**Sources**: [Linares & Ponce 2014](https://doi.org/10.1007/978-1-4939-2181-2), *Introduction to Nonlinear Dispersive Equations*; [Angulo Pava 2009](https://doi.org/10.1090/surv/156), *Nonlinear Dispersive Equations*; [Bourgain 1993](https://doi.org/10.1007/bf01896020), *Fourier transform restriction phenomena for certain lattice subsets and applications to nonlinear evolution equations*; [Colliander, Keel, Staffilani et al. 2003](https://doi.org/10.1090/s0894-0347-03-00421-1), *Sharp global well-posedness for KdV and modified KdV on ℝ and 𝕋*


### Periodic Airy Time-Translation Isometries and Interval Restriction Norms

`PaperLib.Analysis.BourgainSpace.PeriodicAiryShift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BourgainSpace/PeriodicAiryShift.lean) · 53 public theorems · 14 definitions · 949 lines

Time-translation linear isometries on $X^{s, b}_{\alpha, L}$, $Y^s_{\alpha, L}$, and $Z^s_{\alpha, L}$, together with time-interval restriction norms $\|u\|_{Y^s([a, b])}$ and $\|u\|_{X^{s, 1/2}([a, b])}$ on $[a, b] \subset \mathbb{R}$ and their positive non-vacuity witnesses.

**Main declarations**

- `MeasureTheory.timeShiftXsb`, `MeasureTheory.fourier_timeShiftXsb`, `MeasureTheory.timeShiftXsb_zero`, `MeasureTheory.timeShiftXsb_add`, `MeasureTheory.hasZeroMean_timeShiftXsb`, `MeasureTheory.isRealValued_timeShiftXsb`.
- `MeasureTheory.timeShiftY`, `MeasureTheory.evalTimeAt_timeShiftY`, `MeasureTheory.timeShiftY_zero`, `MeasureTheory.timeShiftY_add`, `MeasureTheory.hasZeroMean_timeShiftY`, `MeasureTheory.isRealValued_timeShiftY`.
- `MeasureTheory.timeShiftZ`, `MeasureTheory.fourier_timeShiftZ`, `MeasureTheory.timeShiftZ_zero`, `MeasureTheory.timeShiftZ_add`, `MeasureTheory.hasZeroMean_timeShiftZ`, `MeasureTheory.isRealValued_timeShiftZ`.
- `MeasureTheory.restrictNormY`, `MeasureTheory.restrictNormXHalf`, `MeasureTheory.norm_evalTimeAt_le_restrictNormY`, `MeasureTheory.restrictNormY_shift`, `MeasureTheory.restrictNormXHalf_shift`, `MeasureTheory.restrictNormXHalf_le_restrictNormY`, `MeasureTheory.exists_restrictNormY_pos`, `MeasureTheory.exists_restrictNormXHalf_pos`.

**Literature-linked results**

- *theorem, related* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.BourgainSpace.PeriodicAiryShift: time-translation linear isometries and compact-interval restriction seminorms on periodic Airy Bourgain Banach spaces. (53 declarations; Bourgain 1993; Colliander, Keel, Staffilani et al. 2003; Ginibre, Tsutsumi & Velo 1997)

**Sources**: [Linares & Ponce 2014](https://doi.org/10.1007/978-1-4939-2181-2), *Introduction to Nonlinear Dispersive Equations*; [Cazenave 2003](https://doi.org/10.1090/cln/010), *Semilinear Schrödinger Equations*; [Bourgain 1993](https://doi.org/10.1007/bf01896020), *Fourier transform restriction phenomena for certain lattice subsets and applications to nonlinear evolution equations*; [Colliander, Keel, Staffilani et al. 2003](https://doi.org/10.1090/s0894-0347-03-00421-1), *Sharp global well-posedness for KdV and modified KdV on ℝ and 𝕋*; [Ginibre, Tsutsumi & Velo 1997](https://doi.org/10.1006/jfan.1997.3148), *On the Cauchy Problem for the Zakharov System*


### Periodic Airy $X^{0, 1/3}$ Bilinear Spacetime Convolution Estimate

`PaperLib.Analysis.BourgainSpace.PeriodicL4Conv` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BourgainSpace/PeriodicL4Conv.lean) · 14 public theorems · 5 definitions · 1,403 lines

Flags: 2 formalization caveats

Fourier-side bilinear $L^2(\mathbb{Z}_L \times \mathbb{R})$ convolution estimate underlying Bourgain's periodic $L^4_{x,t}$ Airy Strichartz inequality on the scaled torus $\mathbb{T}_L = \mathbb{R}/(2\pi L\mathbb{Z})$ ($L \ge 1$), with constants depending only on $\alpha \ne 0$ and uniform in $L \ge 1$.

**Main declarations**

- `MeasureTheory.periodicXsbENormENN`, `MeasureTheory.periodicXsbENorm_eq_periodicXsbENormENN`, `MeasureTheory.periodicXsbENormENN_neg`.
- `MeasureTheory.spacetimeConvENN`, `MeasureTheory.spacetimeConv`, `MeasureTheory.spacetimeConvENN_comm`, `MeasureTheory.enorm_spacetimeConv_le`, `MeasureTheory.measurable_spacetimeConvENN`.
- `MeasureTheory.lintegral_enorm_sq_invFourierTime`, `MeasureTheory.invFourierTime_convolution`.
- `MeasureTheory.exists_eLpNorm_spacetimeConvENN_le_X013`, `MeasureTheory.exists_eLpNorm_spacetimeConv_le_X013`.

**Literature-linked results**

- *theorem, close match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.BourgainSpace.PeriodicL4Conv: spacetime frequency convolutions and dyadic bilinear L2 convolution bounds underlying periodic L4 Airy Strichartz estimates. (14 declarations; Bourgain 1993; Bourgain 1993; Colliander, Keel, Staffilani et al. 2003)

**Sources**: [Linares & Ponce 2014](https://doi.org/10.1007/978-1-4939-2181-2), *Introduction to Nonlinear Dispersive Equations*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Bourgain 1993](https://doi.org/10.1007/bf01895688), *Fourier transform restriction phenomena for certain lattice subsets and applications to nonlinear evolution equations*; [Bourgain 1993](https://doi.org/10.1007/bf01896020), *Fourier transform restriction phenomena for certain lattice subsets and applications to nonlinear evolution equations*; [Colliander, Keel, Staffilani et al. 2003](https://doi.org/10.1090/s0894-0347-03-00421-1), *Sharp global well-posedness for KdV and modified KdV on ℝ and 𝕋*


### Bourgain's Periodic $L^4_{x,t}$ Airy Strichartz Estimate

`PaperLib.Analysis.BourgainSpace.PeriodicL4Strichartz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BourgainSpace/PeriodicL4Strichartz.lean) · 3 public theorems · 1 definitions · 429 lines

Physical-space Bourgain periodic $L^4_{x,t}$ Airy Strichartz estimate $\|u\|_{L^4((0, 2\pi L] \times \mathbb{R})} \le C(\alpha) \|u\|_{X^{0, 1/3}_{\alpha, L}}$ uniform in the period $L \ge 1$, together with its four-fold (and reflected zero-sum) spacetime convolution pairings for possibly distinct nonzero dispersions $\rho_1, \rho_2 \ne 0$.

**Main declarations**

- `MeasureTheory.exists_L4_airy_strichartz`.
- `MeasureTheory.exists_lintegral_spacetimeConvENN_mul_le`, `MeasureTheory.exists_lintegral_spacetimeConvENN_mul_neg_le`.

**Literature-linked results**

- *theorem, close match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.BourgainSpace.PeriodicL4Strichartz: period-uniform physical-space L4 Airy Strichartz inequalities and four-fold spacetime convolution pairings on scaled tori. (3 declarations; Bourgain 1993; Bourgain 1993; Colliander, Keel, Staffilani et al. 2003)

**Sources**: [Linares & Ponce 2014](https://doi.org/10.1007/978-1-4939-2181-2), *Introduction to Nonlinear Dispersive Equations*; [Bahouri, Chemin & Danchin 2011](https://doi.org/10.1007/978-3-642-16830-7), *Fourier Analysis and Nonlinear Partial Differential Equations*; [Bourgain 1993](https://doi.org/10.1007/bf01895688), *Fourier transform restriction phenomena for certain lattice subsets and applications to nonlinear evolution equations*; [Bourgain 1993](https://doi.org/10.1007/bf01896020), *Fourier transform restriction phenomena for certain lattice subsets and applications to nonlinear evolution equations*; [Colliander, Keel, Staffilani et al. 2003](https://doi.org/10.1090/s0894-0347-03-00421-1), *Sharp global well-posedness for KdV and modified KdV on ℝ and 𝕋*


### 1D Fractional Sobolev Embeddings and Mixed-Norm Periodic Airy Strichartz Estimates

`PaperLib.Analysis.BourgainSpace.PeriodicMixedStrichartz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BourgainSpace/PeriodicMixedStrichartz.lean) · 30 public theorems · 3 definitions · 1,133 lines

Flags: 1 formalization caveat

One-dimensional fractional Sobolev embeddings and mixed-norm periodic Airy Strichartz estimates on the scaled torus $\mathbb{T}_L = \mathbb{R}/(2\pi L\mathbb{Z})$ ($L > 0$):

1. **1D fractional Sobolev embedding $H^s(\mathbb{R}) \hookrightarrow L^q(\mathbb{R})$** for $0 < s < 1/2$ and $q = 2/(1 - 2s)$, proved via the one-dimensional Bessel kernel $G_s(x) = \int_0^\infty t^{(s-1)/2 - 1} e^{-\pi t - \pi x^2/t}\,dt$, its pointwise Riesz domination $G_s(x) \le C_s |x|^{s-1}$, and the Hardy–Littlewood–Sobolev inequality.
2. **Mixed-norm periodic Airy Strichartz estimates** $L^q_t L^2_x(\mathbb{T}_L \times \mathbb{R}) \lesssim X^{0, s}_{\alpha, L}$ (in particular $L^4_t L^2_x$ at $s = 1/4$, $L^6_t L^2_x$ at $s = 1/3$, and $L^8_t L^2_x$ at $s = 3/8$), with universal constants independent of $\alpha \in \mathbb{R}$ and $L > 0$, via Minkowski's integral inequality and spatial Parseval.

**Main declarations**

- `MeasureTheory.besselKernel1D`, `MeasureTheory.integrable_besselKernel1D`, `MeasureTheory.besselKernel1D_le_riesz`, `MeasureTheory.fourier_besselKernel1D`.
- `MeasureTheory.invFourierTime`, `MeasureTheory.continuous_invFourierTime`, `MeasureTheory.exists_eLpNorm_fourierInv_le_Hs`, `MeasureTheory.exists_eLpNorm_invFourierTime_le_Hs`, `MeasureTheory.exists_eLpNorm_invFourierTime_L6_le_H13`, `MeasureTheory.exists_eLpNorm_invFourierTime_L8_le_H38`.
- `MeasureTheory.lintegral_scaledCountMeasure`, `MeasureTheory.periodicSpacetimeEval`, `MeasureTheory.lintegral_Ioc_enorm_sq_periodicEval`, `MeasureTheory.exists_mixed_airy_strichartz`, `MeasureTheory.exists_L4_L2_airy_strichartz`, `MeasureTheory.exists_L6_L2_airy_strichartz`, `MeasureTheory.exists_L8_L2_airy_strichartz`, `MeasureTheory.exists_L6_L2_physical_airy_strichartz`, `MeasureTheory.exists_L8_L2_physical_airy_strichartz`, `MeasureTheory.exists_mixed_evalTimeAt_le_Xs`, `MeasureTheory.exists_L6_evalTimeAt_le_X013`, `MeasureTheory.exists_L8_evalTimeAt_le_X038`.

**Literature-linked results**

- *theorem, close match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.BourgainSpace.PeriodicMixedStrichartz: one-dimensional Bessel kernels, fractional Sobolev embeddings, and mixed-norm periodic Airy Strichartz estimates on scaled tori. (30 declarations; Bourgain 1993; Bourgain 1993; Colliander, Keel, Staffilani et al. 2003)

**Sources**: [Linares & Ponce 2014](https://doi.org/10.1007/978-1-4939-2181-2), *Introduction to Nonlinear Dispersive Equations*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1230-8), *Modern Fourier Analysis*; [Bahouri, Chemin & Danchin 2011](https://doi.org/10.1007/978-3-642-16830-7), *Fourier Analysis and Nonlinear Partial Differential Equations*; [Bourgain 1993](https://doi.org/10.1007/bf01895688), *Fourier transform restriction phenomena for certain lattice subsets and applications to nonlinear evolution equations*; [Bourgain 1993](https://doi.org/10.1007/bf01896020), *Fourier transform restriction phenomena for certain lattice subsets and applications to nonlinear evolution equations*; [Colliander, Keel, Staffilani et al. 2003](https://doi.org/10.1090/s0894-0347-03-00421-1), *Sharp global well-posedness for KdV and modified KdV on ℝ and 𝕋*


### Scaled Periodic Sobolev Spaces and Admissible Frequency-Lattice Bounds

`PaperLib.Analysis.BourgainSpace.PeriodicSobolev` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BourgainSpace/PeriodicSobolev.lean) · 105 public theorems · 22 definitions · 1,441 lines

Flags: 7 formalization caveats

Scaled periodic Sobolev space $H^s(\mathbb{T}_\lambda)$ on $\mathbb{T}_\lambda = \mathbb{R}/(2\pi\lambda\mathbb{Z})$ with frequency lattice $\mathbb{Z}_\lambda = \lambda^{-1}\mathbb{Z}$ and normalized counting measure $\mu_\lambda = (2\pi\lambda)^{-1}\sum_{k \in \mathbb{Z}} \delta_k$, bridged to `TauCeti.CircleSobolev` at $\lambda = 1$ and paired with admissible frequency-band $\ell^2$ bounds.

**Main declarations**

- `MeasureTheory.japBracket`, `MeasureTheory.japBracket_add_rpow_le`, `MeasureTheory.posScale`, `MeasureTheory.scaledFreq`, `MeasureTheory.scaledFreqWeight`, `MeasureTheory.scaledCountMeasure`, `MeasureTheory.tsum_scaledFreqWeight_neg_two_le`, `MeasureTheory.exists_tsum_scaledFreqWeight_le`.
- `MeasureTheory.PeriodicSobolev`, `PeriodicSobolev.toℓ2ₗᵢ`, `PeriodicSobolev.hasSum_norm_sq`, `PeriodicSobolev.norm_sq_eq_tsum`, `PeriodicSobolev.inner_eq_tsum`, `PeriodicSobolev.single`, `PeriodicSobolev.hasSum_single`, `PeriodicSobolev.dense_finite_support_coeff`.
- `PeriodicSobolev.HasZeroMean`, `PeriodicSobolev.IsRealValued`, `PeriodicSobolev.inclusion`, `PeriodicSobolev.deriv`, `PeriodicSobolev.norm_H1_sq_eq_L2_add_deriv_sq`, `PeriodicSobolev.equivCircleSobolev`.
- `PeriodicSobolev.evalPeriodic`, `PeriodicSobolev.norm_evalPeriodic_le_norm_H1`, `PeriodicSobolev.integral_norm_sq_evalPeriodic`, `PeriodicSobolev.integral_mul_evalPeriodic`, `PeriodicSobolev.integral_mul_mul_evalPeriodic`, `MeasureTheory.freqConv`, `PeriodicSobolev.evalPeriodic_mul_eq`, `PeriodicSobolev.rescale`, `PeriodicSobolev.norm_rescale_L2`, `PeriodicSobolev.norm_rescale_le`, `PeriodicSobolev.evalPeriodic_rescale`.
- `MeasureTheory.tsum_sq_sum_mul_sub_le`, `MeasureTheory.admissibleSet`, `MeasureTheory.tsum_sq_sum_admissibleSet_le`, `MeasureTheory.scaled_tsum_sq_sum_admissibleSet_le`, `MeasureTheory.lintegral_scaledCountMeasure_admissibleSet_le`, `MeasureTheory.summable_and_tsum_mul_sum_admissibleSet_le`, `MeasureTheory.summable_and_tsum_sq_sum_admissibleSet_mul_sub_le`.

**Literature-linked results**

- *theorem, related* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.BourgainSpace.PeriodicSobolev: scaled periodic Sobolev spaces, normalized lattice counting measures, Fourier convolution, spatial rescaling, and admissible frequency-set bounds. (105 declarations; Colliander, Keel, Staffilani et al. 2003; Bourgain 1993; Tao 2001)

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Linares & Ponce 2014](https://doi.org/10.1007/978-1-4939-2181-2), *Introduction to Nonlinear Dispersive Equations*; [Colliander, Keel, Staffilani et al. 2003](https://doi.org/10.1090/s0894-0347-03-00421-1), *Sharp global well-posedness for KdV and modified KdV on ℝ and 𝕋*; [Bourgain 1993](https://doi.org/10.1007/bf01896020), *Fourier transform restriction phenomena for certain lattice subsets and applications to nonlinear evolution equations*; [Tao 2001](https://doi.org/10.1353/ajm.2001.0035), *Multilinear weighted convolution of L 2 functions, and applications to nonlinear dispersive equations*


### Periodic Airy Bourgain Spaces and Continuous Time-Slice Embeddings

`PaperLib.Analysis.BourgainSpace.PeriodicXsb` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BourgainSpace/PeriodicXsb.lean) · 82 public theorems · 31 definitions · 1,210 lines

Flags: 7 formalization caveats

Periodic Airy Bourgain spaces $X^{s,b}_{\alpha, L}$, $Y^s_{\alpha, L}$, and $Z^s_{\alpha, L}$ on $\mathbb{T}_L \times \mathbb{R}$ ($\mathbb{T}_L = \mathbb{R}/(2\pi L\mathbb{Z})$) with modulation $\tau - \alpha (k/L)^3$, together with the continuous time-slice evaluation $Y^s_{\alpha, L} \hookrightarrow C_b(\mathbb{R}; H^s(\mathbb{T}_L))$.

**Main declarations**

- `MeasureTheory.airyMod`, `MeasureTheory.periodicXsbWeight`, `MeasureTheory.spacetimeFreqMeasure`, `MeasureTheory.lintegral_spacetimeFreqMeasure`, `MeasureTheory.ae_spacetimeFreqMeasure_iff`.
- `MeasureTheory.periodicXsbENorm`, `MeasureTheory.periodicL2L1ENorm`, `MeasureTheory.periodicYENorm`, `MeasureTheory.periodicZENorm`.
- `MeasureTheory.PeriodicXsb`, `MeasureTheory.PeriodicBourgainL1`, `MeasureTheory.PeriodicY`, `MeasureTheory.PeriodicZ`, `PeriodicY.evalTimeAt`, `PeriodicY.evalTimeAtCLM`, `PeriodicY.norm_evalTimeAt_le`, `PeriodicY.continuous_evalTimeAt`.

**Literature-linked results**

- *theorem, close match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.BourgainSpace.PeriodicXsb: periodic Airy Bourgain spaces X^{s,b}, Y^s, and Z^s on scaled tori together with continuous time-slice Sobolev embeddings. (84 declarations; Bourgain 1993; Colliander, Keel, Staffilani et al. 2003; Ginibre, Tsutsumi & Velo 1997)

**Sources**: [Linares & Ponce 2014](https://doi.org/10.1007/978-1-4939-2181-2), *Introduction to Nonlinear Dispersive Equations*; [Angulo Pava 2009](https://doi.org/10.1090/surv/156), *Nonlinear Dispersive Equations*; [Bourgain 1993](https://doi.org/10.1007/bf01896020), *Fourier transform restriction phenomena for certain lattice subsets and applications to nonlinear evolution equations*; [Colliander, Keel, Staffilani et al. 2003](https://doi.org/10.1090/s0894-0347-03-00421-1), *Sharp global well-posedness for KdV and modified KdV on ℝ and 𝕋*; [Ginibre, Tsutsumi & Velo 1997](https://doi.org/10.1006/jfan.1997.3148), *On the Cauchy Problem for the Zakharov System*


### Trilinear Convolution-Multiplier Slicing and `L²` Self-Duality

`PaperLib.Analysis.BourgainSpace.TrilinearDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BourgainSpace/TrilinearDuality.lean) · 20 public theorems · 4 definitions · 813 lines

Measure-theoretic Cauchy–Schwarz slicing inequalities and Hilbert-space self-duality lifting weighted $L^2$ kernel slice bounds to continuous bilinear convolution-multiplier operators on $L^2(G, \mu)$ for an additive group $(G, \mu)$ with a translation- and negation-invariant measure.

**Main declarations**

- `MeasureTheory.lintegral_trilinear_neg_eq`, `MeasureTheory.lintegral_trilinear_swap_eq`: reflection $(z, w) \mapsto (-z, -w)$ and convolution-swap $(z, w) \mapsto (z, z - w)$ symmetries for `ENNReal` trilinear convolution-multiplier integrals.
- `MeasureTheory.lintegral_trilinear_output_slice_le`, `MeasureTheory.lintegral_trilinear_input1_slice_le`, `MeasureTheory.lintegral_trilinear_input2_slice_le`, `MeasureTheory.lintegral_trilinear_add_le`, `MeasureTheory.lintegral_trilinear_finset_sum_le`: output-, first-input-, and second-input-slice Cauchy–Schwarz bounds and finite-sum kernel decomposition bounds.
- `MeasureTheory.Lp.integrable_convMultiplier_prod`, `MeasureTheory.Lp.norm_integral_convMultiplier_le`, `MeasureTheory.Lp.convMultiplierBilinCLM`, `MeasureTheory.Lp.norm_convMultiplierBilinCLM_apply_le`, `MeasureTheory.Lp.norm_convMultiplierBilinCLM_le`, `MeasureTheory.Lp.inner_convMultiplierBilinCLM`, `MeasureTheory.Lp.convMultiplierBilinCLM_eq_iff`, `MeasureTheory.Lp.ae_integrable_convMultiplier`, `MeasureTheory.Lp.coeFn_convMultiplierBilinCLM`: $L^2(G, \mu)$ product integrability, Bochner norm estimate, continuous bilinear operator via Riesz representation, and a.e. integral formula.
- `MeasureTheory.Lp.unitStripConvKernel`, `MeasureTheory.Lp.exists_convMultiplierBilinCLM_unitStripConvKernel_ne_zero`, `MeasureTheory.not_exists_trilinear_bound_const_one`: concrete bounded-slice and unbounded-slice kernel examples on $(\mathbb{R}, \mathrm{volume})$.

**Literature-linked results**

- *theorem, close match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.BourgainSpace.TrilinearDuality: Cauchy-Schwarz trilinear kernel-slicing bounds and L2 self-duality lifting to continuous bilinear convolution-multiplier operators. (20 declarations; Tao 2001; Kenig, Ponce & Vega 1996; Colliander, Keel, Staffilani et al. 2003)

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Bahouri, Chemin & Danchin 2011](https://doi.org/10.1007/978-3-642-16830-7), *Fourier Analysis and Nonlinear Partial Differential Equations*; [Tao 2001](https://doi.org/10.1353/ajm.2001.0035), *Multilinear weighted convolution of L 2 functions, and applications to nonlinear dispersive equations*; [Kenig, Ponce & Vega 1996](https://doi.org/10.1090/s0894-0347-96-00200-7), *A bilinear estimate with applications to the KdV equation*; [Colliander, Keel, Staffilani et al. 2003](https://doi.org/10.1090/s0894-0347-03-00421-1), *Sharp global well-posedness for KdV and modified KdV on ℝ and 𝕋*


