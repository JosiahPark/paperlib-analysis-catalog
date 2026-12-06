# Sine Type

Area `PaperLib.Analysis.SineType` of DeepMind's PaperLib: 2 modules, 53 public theorems, 4 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 29 | Sine-Type Entire Functions, Lagrange Kernels, and Separated Sampling Bounds |
| `Lagrange` | 24 | Band-Limited Products and Levin's Lagrange Interpolation for Simple Sine-Type Functions |

### Sine-Type Entire Functions, Lagrange Kernels, and Separated Sampling Bounds

`PaperLib.Analysis.SineType.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SineType/Basic.lean) · 29 public theorems · 3 definitions · 853 lines

Flags: 1 formalization caveat

An entire function $F : \mathbb{C} \to \mathbb{C}$ is of *sine type* $\delta > 0$ with real zero sequence $\lambda : \mathbb{Z} \to \mathbb{R}$ (`Complex.IsSineType δ F lam`) if its zeros are uniformly separated ($|\lambda_i - \lambda_j| \ge \mu > 0$ for $i \ne j$), $\{\lambda_j : j \in \mathbb{Z}\}$ is the exact zero set of $F$ in $\mathbb{C}$, $|F(z)| \le C_1 e^{\delta |\mathrm{Im} z|}$ globally, and for every $\eta > 0$ there exists $c_\eta > 0$ such that $|F(z)| \ge c_\eta e^{\delta |\mathrm{Im} z|}$ whenever $\inf_{j \in \mathbb{Z}} |z - \lambda_j| \ge \eta$. When all zeros are simple ($F'(\lambda_j) \ne 0$), $F$ is of *simple sine type* (`Complex.IsSimpleSineType δ F lam`), and the associated Lagrange interpolating kernels $$L_j(z) = \frac{F(z)}{F'(\lambda_j)(z - \lambda_j)} = \frac{\mathrm{dslope}\,F\,\lambda_j\,z}{ F'(\lambda_j)}$$ are entire functions satisfying $L_j(\lambda_k) = \delta_{jk}$.

**Main declarations**

- `Complex.IsSineType`, `Complex.isSineType_def`, `Complex.isSineType_iff`: sine-type entire function predicate and basic projections (`.pos`, `.differentiable`, `.separated`, `.injective`, `.zero_iff`, `.apply_eq_zero`, `.upper_bound`, `.lower_bound`).
- `Complex.IsSimpleSineType`, `Complex.isSimpleSineType_def`, `Complex.isSimpleSineType_iff`, `Complex.IsSimpleSineType.toIsSineType`, `Complex.IsSimpleSineType.deriv_ne_zero`: simple-zero refinement of `Complex.IsSineType`.
- `Complex.lagrangeKernel`, `Complex.lagrangeKernel_def`, `Complex.lagrangeKernel_of_ne`, `Complex.lagrangeKernel_self`, `Complex.lagrangeKernel_zero_of_ne`, `Complex.differentiable_lagrangeKernel`, `Complex.continuous_lagrangeKernel`: entire Lagrange cardinal kernels via `dslope`.
- `Complex.isSimpleSineType_sin_pi_mul`, `Complex.isSineType_sin_half_pi_sq`, `Complex.deriv_sin_half_pi_sq_eq_zero`, `Complex.not_isSimpleSineType_sin_half_pi_sq`: canonical witnesses and simple-zero sharpness.
- `Complex.IsSimpleSineType.exists_norm_inv_deriv_le`, `Complex.IsSimpleSineType.exists_norm_dslope_le`, `Complex.IsSimpleSineType.exists_tsum_norm_lagrangeKernel_sq_le`: Cauchy derivative, local slope, and uniform $\ell^2$ Lagrange kernel bounds.
- `MeasureTheory.IsBandLimited.exists_tsum_norm_eval_sq_le_of_separated`, `Complex.IsSimpleSineType.exists_tsum_norm_eval_sq_le`: separated Plancherel–Pólya / Bessel $L^2$ sampling inequalities.

**Literature-linked results**

- *theorem, close match* — Establishes divided-difference bounds, L^2 summability of Lagrange kernels, and Plancherel-Polya l^2 sampling inequalities on separated sequences. (29 declarations; Duffin & Schaeffer 1952; Kolountzakis 2014)

**Sources**: [Katznelson 2004](https://doi.org/10.1017/cbo9781139165372), *An Introduction to Harmonic Analysis*; [Duffin & Schaeffer 1952](https://doi.org/10.1090/s0002-9947-1952-0047179-6), *A Class of Nonharmonic Fourier Series*; [Russell 1967](https://doi.org/10.1016/0022-247x(67)90045-5), *Nonharmonic Fourier series in the control theory of distributed parameter systems*; [Kolountzakis 2014](https://doi.org/10.1090/s0002-9939-2014-12310-0), *Multiple lattice tiles and Riesz bases of exponentials*


### Band-Limited Products and Levin's Lagrange Interpolation for Simple Sine-Type Functions

`PaperLib.Analysis.SineType.Lagrange` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SineType/Lagrange.lean) · 24 public theorems · 1 definitions · 1,333 lines

Building on the sine-type entire function infrastructure of `PaperLib.Analysis.SineType.Basic`, the unitary angular-frequency Bochner–Plancherel framework of `PaperLib.Analysis.Fourier.BandLimited`, and the circular residue theorem `TauCeti.Contour.classicalResidueTheorem_circle_of_meromorphicOrderAt_neg`, this module proves:

1. **Product and truncated-filter bandwidth stability** (`MeasureTheory.IsBandLimited.mul`, `MeasureTheory.continuous_bochnerFourierInv_indicator_sub_left`, `MeasureTheory.isBandLimited_bochnerFourierInv_indicator_sub_left`, `MeasureTheory.IsBandLimited.mul_bochnerFourierInv_indicator_sub_left_add`, `MeasureTheory.IsBandLimited.mul_bochnerFourierInv_indicator_sub_left_of_bandwidth`): pointwise multiplication of angular band-limited functions adds bandwidths via the angular-frequency convolution identity `MeasureTheory.bochnerFourierInv_mul_convolution_eq`, and multiplying $f \in B_\delta$ by a reflected spectrally truncated $L^2$ kernel $x \mapsto G(t - x)$ supported in $[-\tau, \tau]$ (or $[\delta - \sigma, \sigma - \delta]$) produces a continuous function in $B_{\delta + \tau}(\mathbb{R})$ (respectively $B_\sigma(\mathbb{R})$), with the classical $\sigma = \pi$ specialization included.
2. **Angular-frequency Paley–Wiener entire extension** (`MeasureTheory.bochnerFourierExt`): the entire holomorphic continuation of any $f \in B_\delta(\mathbb{R})$ with exponential type $\delta$ and uniform circle decay $\int_0^{2\pi} e^{-\delta |R_k \sin\theta|} |F(R_k e^{i\theta})|\,d\theta \to 0$ as $R_k \to \infty$.
3. **Levin's Lagrange interpolation theorem** (`Complex.IsSimpleSineType.hasSum_lagrangeInterpolation` and `Complex.IsSimpleSineType.tsum_lagrangeInterpolation`): for every simple sine-type entire function $F$ of exponential type $\delta > 0$ with real zeros $(\lambda_j)_{j \in \mathbb{Z}}$ and every continuous function $f \in B_\delta(\mathbb{R})$, the Lagrange interpolation series $$f(x) = \sum_{j \in \mathbb{Z}} f(\lambda_j)\, \frac{F(x)}{F'(\lambda_j)(x - \lambda_j)}$$ converges unconditionally in $\mathbb{C}$ for every $x \in \mathbb{R}$, with uniform $\ell^1$ norm bound controlled by $\|f\|_{L^2(\mathbb{R})}$ (`Complex.IsSimpleSineType.exists_tsum_norm_mul_lagrangeKernel_le`).
4. **Classical Whittaker–Shannon–Kotelnikov theorem** (`Complex.hasSum_sin_pi_lagrangeKernel`): instantiation at $F(z) = \sin(\pi z)$ for continuous $\pi$-band-limited signals.

**Main declarations**

- `MeasureTheory.bochnerFourierInv_mul_convolution_eq`, `MeasureTheory.IsBandLimited.integrable_mul`, `MeasureTheory.IsBandLimited.memLp_two_mul`, `MeasureTheory.IsBandLimited.mul`, `MeasureTheory.continuous_bochnerFourierInv_indicator_sub_left`, `MeasureTheory.isBandLimited_bochnerFourierInv_indicator_sub_left`, `MeasureTheory.bochnerFourierInv_indicator_sub_left_continuous_and_isBandLimited`, `MeasureTheory.continuous_mul_bochnerFourierInv_indicator_sub_left`, `MeasureTheory.IsBandLimited.mul_bochnerFourierInv_indicator_sub_left_add`, `MeasureTheory.IsBandLimited.mul_bochnerFourierInv_indicator_sub_left_of_bandwidth`, `MeasureTheory.IsBandLimited.mul_bochnerFourierInv_indicator_sub_left`: angular-frequency convolution theorem, band-limited product stability, and reflected spectral truncation.
- `MeasureTheory.bochnerFourierExt`, `MeasureTheory.bochnerFourierExt_def`, `MeasureTheory.bochnerFourierExt_apply`, `MeasureTheory.bochnerFourierExt_eq`, `MeasureTheory.differentiable_bochnerFourierExt`, `MeasureTheory.IsBandLimited.eq_bochnerFourierExt_of_continuous`: entire extension of angular band-limited functions.
- `Complex.IsSineType.finite_abs_le`, `Complex.IsSineType.exists_circle_avoiding`: uniform zero finiteness and radius-avoidance lemma for separated real zero sequences.
- `Complex.IsSimpleSineType.summable_norm_mul_lagrangeKernel`, `Complex.IsSimpleSineType.exists_tsum_norm_mul_lagrangeKernel_le`, `Complex.IsSimpleSineType.hasSum_lagrangeInterpolation`, `Complex.IsSimpleSineType.tsum_lagrangeInterpolation`, `Complex.IsSimpleSineType.hasSum_lagrangeInterpolation_of_isRealBandLimited`: unconditional Lagrange interpolation for simple sine-type entire functions.
- `Complex.hasSum_sin_pi_lagrangeKernel`: Whittaker–Shannon–Kotelnikov interpolation theorem.

**Literature-linked results**

- *theorem, close match* — Proves Bochner-Plancherel convolution identities and derives Levin's unconditional Lagrange interpolation series for band-limited and real band-limited functions. (18 declarations; Russell 1967; Gröchenig, Romero & Stöckler 2017)

**Sources**: [Zygmund 2003](https://doi.org/10.1017/cbo9781316036587), *Trigonometric Series*; [Higgins 1985](https://doi.org/10.1090/s0273-0979-1985-15293-0), *Five short stories about the cardinal series*; [Stenger 1981](https://doi.org/10.1137/1023037), *Numerical Methods Based on Whittaker Cardinal, or Sinc Functions*; [Russell 1967](https://doi.org/10.1016/0022-247x(67)90045-5), *Nonharmonic Fourier series in the control theory of distributed parameter systems*; [Gröchenig, Romero & Stöckler 2017](https://doi.org/10.1007/s00222-017-0760-2), *Sampling theorems for shift-invariant spaces, Gabor frames, and totally positive functions*


