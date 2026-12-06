# Gamma Radonifying

Area `PaperLib.Analysis.GammaRadonifying` of DeepMind's PaperLib: 21 modules, 323 public theorems, 74 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 71 | Circular complex Gaussian sums and `γ`-radonifying operators |
| `EvenKhintchine` | 1 | Even-Integer Noncommutative Khintchine Inequality |
| `GammaSchattenDuality` | 16 | Finite-Sequence and Topological Trace Duality for `γ(H, S_p(K))` |
| `GaussianCotype` | 20 | Gaussian Type, Gaussian Cotype, and Kwapień–Hoffmann-Jørgensen Coincidence |
| `GaussianKConvexity` | 26 | Gaussian `K`-Convexity, Complex Mehler Semigroup, and Pisier Lens Contour |
| `GaussianKahane` | 7 | Circular Complex Gaussians and Gaussian Kahane–Khintchine Equivalence |
| `GaussianWick` | 7 | Circular Complex Gaussian Integration by Parts and Spectral Young Inequalities |
| `HilbertFactorization` | 21 | Hilbert-Output Factorization, `1 < a ≤ 2` NCK Upper Bound, and `γ`-Tensor Extension |
| `NckDuality` | 14 | Infimal-Convolution Trace Duality and `1 < p ≤ 2` Noncommutative Khintchine Lower Bounds |
| `NoncommutativeKhintchine` | 9 | General Noncommutative Khintchine Inequalities (`1 < p < ∞`), Hilbert-Output Factorization, and |
| `QuarticKhintchine` | 9 | Quartic, Bessel, and Even-Integer Noncommutative Khintchine Inequalities |
| `RealKhintchine` | 5 | Real-Exponent Noncommutative Khintchine Inequalities for `p ≥ 2` |
| `RealResolventKernel` | 9 | Balakrishnan Resolvent Kernel and Spectral Trace Bounds |
| `ResolventKhintchine` | 9 | Resolvent Operators and Circular Gaussian Integration by Parts |
| `SchattenAnalyticFamily` | 15 | Finite-Rank Schatten Analytic Families and Three-Lines Pairing Bounds |
| `SchattenDuality` | 5 | Schatten Trace Duality and Bochner–Schatten `L²` Norming (`1 < p < ∞`) |
| `SchattenInterpolation` | 2 | Bochner–Schatten Riesz–Thorin Complex Interpolation |
| `SchattenKConvexity` | 1 | Pisier's Theorem: Gaussian `K`-Convexity of Schatten Classes (`1 < p < ∞`) |
| `SchattenMehler` | 7 | Holomorphic Mehler Semigroup on Finite-Rank Schatten Simple Functions |
| `SchattenSquareFunction` | 64 | Schatten Banach Carriers, Trace Duality, Quartic Pairings, and Row/Column Square Functions |
| `SchattenTypeCotype` | 5 | Gaussian Type and Cotype of Schatten Classes |

### Circular complex Gaussian sums and `γ`-radonifying operators

`PaperLib.Analysis.GammaRadonifying.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/GammaRadonifying/Basic.lean) · 71 public theorems · 17 definitions · 1,255 lines

This module constructs circular complex Gaussian second moments, the `γ_∞`-operator gauge, and the Banach operator ideal `TauCeti.GammaRadonifying H X` from a complex Hilbert space `H` into a complex Banach space `X`.

**Main declarations**

- `TauCeti.complexGaussianSecondMoment`: circular complex Gaussian second moment of a finite family.
- `TauCeti.complexGaussianSecondMoment_le_of_weakTwo_le`: complex weak-`L²` comparison.
- `TauCeti.gammaInftyGauge`, `TauCeti.lowerSemicontinuous_gammaInftyGauge`: the `γ_∞`-operator gauge on `H →L[ℂ] X` and its operator-norm lower semicontinuity.
- `TauCeti.finiteRankGammaSubmodule`, `TauCeti.GammaRadonifying`: finite-rank operators and their closure in `(gammaInftyGauge H X).Carrier`, forming a Banach space when `X` is complete.
- `TauCeti.GammaRadonifying.rankOne`, `TauCeti.GammaRadonifying.norm_sum_rankOne_orthonormal`: rank-one operators and the exact Gaussian norm identity on finite orthonormal sums.
- `TauCeti.GammaRadonifying.compLeft`, `TauCeti.GammaRadonifying.compRight`, `TauCeti.GammaRadonifying.comp`: the two-sided ideal property `‖B T A‖_γ ≤ ‖B‖ ‖T‖_γ ‖A‖`.
- `TauCeti.GammaRadonifying.hilbertSchmidtEquiv`: isometric identification with Hilbert--Schmidt operators for complex Hilbert targets.
- `TauCeti.GammaRadonifying.bochnerRankOne`: universal Bochner rank-one integral.

**Literature-linked results**

- *theorem, exact match* — Operator ideal, completeness, finite-rank approximation, and Hilbert-Schmidt coincidence properties for gamma-radonifying operators. (71 declarations; van Neerven & Weis 2005; van Neerven, Veraar & Weis 2007; Kalton & Weis 2001)

**Sources**: [Hytönen, Neerven, Veraar & Weis 2017](https://doi.org/10.1007/978-3-319-69808-3), *Analysis in Banach Spaces*; [Diestel, Jarchow & Tonge 1995](https://doi.org/10.1017/cbo9780511526138), *Absolutely Summing Operators*; [van Neerven & Weis 2005](https://doi.org/10.4064/sm166-2-2), *Stochastic integration of functions with values in a Banach space*; [van Neerven, Veraar & Weis 2007](https://doi.org/10.1214/009117906000001006), *Stochastic integration in UMD Banach spaces*; [Kalton & Weis 2001](https://doi.org/10.1007/s002080100231), *The H-infinity calculus and sums of closed operators*


### Even-Integer Noncommutative Khintchine Inequality

`PaperLib.Analysis.GammaRadonifying.EvenKhintchine` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/GammaRadonifying/EvenKhintchine.lean) · 1 public theorems · 0 definitions · 1,312 lines

This module proves the sharp even-integer noncommutative Khintchine upper bound (`TauCeti.nck_even_upper`) with constant `√m` for Schatten classes `S^{2m}(K)` (`m ≥ 1`), combining the circular complex Gaussian integration-by-parts formula and finite-rank spectral Young inequalities of `PaperLib.Analysis.GammaRadonifying.GaussianWick` with finite-rank density in `S^{2m}(K)`.

**Main declarations**

- `TauCeti.nck_even_upper`: for every integer `m ≥ 1` and finite family `x : ι → SchattenEnd ℂ K (2 * m)`, `(𝔼 ‖∑ i, γ_i x_i‖_{2m}^{2m})^{1/(2m)} ≤ √m * max ‖colSquare x‖_{2m} ‖rowSquare x‖_{2m}`.

**Literature-linked results**

- *theorem, exact match* — Even-exponent noncommutative Khintchine inequality in Schatten classes S_{2m}. (1 declaration; Lust-Piquard & Pisier 1991; Buchholz 2001)

**Sources**: [Pisier 2016](https://doi.org/10.1017/cbo9781316480588), *Martingales in Banach Spaces*; [Simon 2010](https://doi.org/10.1090/surv/120), *Trace Ideals and Their Applications*; [Lust-Piquard & Pisier 1991](https://doi.org/10.1007/bf02384340), *Non commutative Khintchine and Paley inequalities*; [Buchholz 2001](https://doi.org/10.1007/pl00004425), *Operator Khintchine inequality in non-commutative probability*


### Finite-Sequence and Topological Trace Duality for `γ(H, S_p(K))`

`PaperLib.Analysis.GammaRadonifying.GammaSchattenDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/GammaRadonifying/GammaSchattenDuality.lean) · 16 public theorems · 5 definitions · 1,330 lines

This module deduces finite-sequence Gaussian trace duality (`TauCeti.complexGaussianSecondMoment_le_mul_sSup_tracePairing`) from Pisier's theorem (`TauCeti.schatten_hasGaussianKConvexity`), defines the bounded sesquilinear trace pairing `TauCeti.gammaSchattenTracePairing` on `GammaRadonifying H (SchattenEnd ℂ K q hq)` and `GammaRadonifying H (SchattenEnd ℂ K p hp)`, and establishes the full topological trace duality `γ(H, S_p(K))* ≅ γ(H, S_q(K))` (`TauCeti.existsUnique_gammaSchattenTracePairing_representation`) with equivalence constant depending only on `p`, uniformly across all complex Hilbert spaces `H` and `K`.

**Main declarations**

- `TauCeti.complexGaussianSecondMoment_le_mul_sSup_tracePairing`: finite-sequence Gaussian trace duality for `SchattenEnd ℂ K p` against `SchattenEnd ℂ K q` (`1 < p < ∞`, `1 / p + 1 / q = 1`) with constant `K_p > 0` depending only on `p`.
- `TauCeti.gammaSchattenTracePairing`, `TauCeti.gammaSchattenTracePairingCLM`, `TauCeti.norm_gammaSchattenTracePairing_le`, `TauCeti.gammaSchattenTracePairing_rankOne_left`, `TauCeti.gammaSchattenTracePairing_rankOne`, `TauCeti.gammaSchattenTracePairing_rankOne_right`, `TauCeti.gammaSchattenTracePairing_sum_rankOne_left`, `TauCeti.gammaSchattenTracePairing_sum_rankOne_orthonormal`, `TauCeti.gammaSchattenTracePairing_eq_iff_left`: bounded sesquilinear trace pairing on `GammaRadonifying H (SchattenEnd ℂ K q hq) × GammaRadonifying H (SchattenEnd ℂ K p hp)` with norm bound `‖gammaSchattenTracePairing hpq S T‖ ≤ ‖S‖ * ‖T‖`.
- `TauCeti.existsUnique_gammaSchattenTracePairing_representation`: full Riesz–trace representation and norm equivalence (`‖Λ‖ ≤ ‖S‖ ≤ K_p * ‖Λ‖`, `K_p > 0` depending only on `p`) for continuous linear functionals `Λ : GammaRadonifying H (SchattenEnd ℂ K p hp) →L[ℂ] ℂ`.

**Literature-linked results**

- *theorem, exact match* — Trace duality isomorphism gamma(H, S_p)^* ~ gamma(H, S_q) via K-convexity of Schatten classes 1 &lt; p &lt; infty. (16 declarations; Pisier 1982; van Neerven, Veraar & Weis 2007; Pisier & Xu 2003)

**Sources**: [Hytönen, Neerven, Veraar & Weis 2017](https://doi.org/10.1007/978-3-319-69808-3), *Analysis in Banach Spaces*; [Simon 2010](https://doi.org/10.1090/surv/120), *Trace Ideals and Their Applications*; [Pisier 1982](https://doi.org/10.2307/1971396), *Holomorphic Semi-Groups and the Geometry of Banach Spaces*; [van Neerven, Veraar & Weis 2007](https://doi.org/10.1214/009117906000001006), *Stochastic integration in UMD Banach spaces*; [Pisier & Xu 2003](https://doi.org/10.1016/s1874-5849(03)80041-4), *Non-Commutative L-Spaces*


### Gaussian Type, Gaussian Cotype, and Kwapień–Hoffmann-Jørgensen Coincidence

`PaperLib.Analysis.GammaRadonifying.GaussianCotype` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/GammaRadonifying/GaussianCotype.lean) · 20 public theorems · 3 definitions · 1,020 lines

This module defines complex Gaussian type and cotype predicates (`TauCeti.HasGaussianType` and `TauCeti.HasGaussianCotype`), establishes Hilbert-space and general normed-space witnesses, and proves the Kwapień–Hoffmann-Jørgensen coincidence theorem identifying finite-`γ_∞`-gauge operators with `γ`-radonifying operators whenever the target Banach space has finite Gaussian cotype.

**Main declarations**

- `TauCeti.HasGaussianType`, `TauCeti.HasGaussianCotype`: complex Gaussian type `p` and Gaussian cotype `q` predicates with constant `C`, together with Hilbert-space `2`-witnesses, normed-space `1`-witness, non-vacuity witnesses, and `Fintype` transfer lemmas.
- `TauCeti.GammaRadonifying.carrier`, `TauCeti.GammaRadonifying.mem_carrier_iff`: the `ℂ`-submodule of bounded operators `H →L[ℂ] E` realized by `TauCeti.GammaRadonifying H E`.
- `TauCeti.mem_gammaRadonifying_of_hasGaussianCotype`, `TauCeti.exists_gammaRadonifying_of_gammaInftyGauge_lt_top`: Kwapień–Hoffmann-Jørgensen coincidence `γ_∞(H, E) = γ(H, E)` under `HasGaussianCotype E q C` (`2 ≤ q`).

**Literature-linked results**

- *theorem, exact match* — Type/cotype equivalence and Kwapien's theorem characterizing Hilbert-isomorphic spaces via Gaussian type 2 and cotype 2. (20 declarations; Kwapień 1972; Maurey & Pisier 1976; Pisier 1982)

**Sources**: [Ledoux & Talagrand 1991](https://doi.org/10.1007/978-3-642-20212-4), *Probability in Banach Spaces*; [Diestel, Jarchow & Tonge 1995](https://doi.org/10.1017/cbo9780511526138), *Absolutely Summing Operators*; [Maurey & Pisier 1976](https://doi.org/10.4064/sm-58-1-45-90), *Séries de variables aléatoires vectorielles indépendantes et propriétés géométriques des espaces de Banach*; [Kwapień 1972](https://doi.org/10.4064/sm-44-6-583-595), *Isomorphic characterizations of inner product spaces by orthogonal series with vector valued coefficients*; [Pisier 1982](https://doi.org/10.2307/1971396), *Holomorphic Semi-Groups and the Geometry of Banach Spaces*


### Gaussian `K`-Convexity, Complex Mehler Semigroup, and Pisier Lens Contour

`PaperLib.Analysis.GammaRadonifying.GaussianKConvexity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/GammaRadonifying/GaussianKConvexity.lean) · 26 public theorems · 10 definitions · 1,442 lines

This module defines complex Gaussian `K`-convexity (`TauCeti.HasGaussianKConvexity`) via boundedness of the first circular Wiener chaos projection on `L²(Ω; X)`, proves the Hilbert-space `K = 1` theorem and non-vacuity witnesses, and builds the real and complex Mehler semigroup and Pisier Möbius/lens-contour machinery used in `GammaSchattenDuality.lean` to prove Pisier's holomorphic Mehler interpolation theorem for Schatten classes `SchattenEnd ℂ K p` (`1 < p < ∞`).

**Main declarations**

- `TauCeti.HasGaussianKConvexity`, `TauCeti.hasGaussianKConvexity_def`, `TauCeti.hasGaussianKConvexity_iff`, `TauCeti.HasGaussianKConvexity.mono`: complex Gaussian `K`-convexity predicate and monotonicity.
- `TauCeti.innerProductSpace_hasGaussianKConvexity`: every complex inner product space is Gaussian `K`-convex with sharp constant `1`, together with domain-authentic positive and negative witnesses (`TauCeti.exists_hasGaussianKConvexity_and_not`).
- `TauCeti.map_realMehler_stdGaussian`, `TauCeti.eLpNorm_realMehler_le`: rotation invariance of `(stdGaussian E).prod (stdGaussian E)` and real Mehler contraction on `L²(stdGaussian E; X)` for any normed space `X` and `|r| ≤ 1`.
- `TauCeti.stdGaussianHermiteBasis`, `TauCeti.coeFn_stdGaussianHermiteBasis`, `TauCeti.multiDeg`, `TauCeti.multiDeg_def`, `TauCeti.complexMehlerL2`, `TauCeti.norm_complexMehlerL2_le`, `TauCeti.complexMehlerL2_basis`, `TauCeti.inner_stdGaussianHermiteBasis_complexMehlerL2`, `TauCeti.coeFn_complexMehlerL2_ofReal`, `TauCeti.differentiableOn_inner_complexMehlerL2`: orthonormal multivariate Hermite Hilbert basis, spectral complex Mehler semigroup on `L²(stdGaussian)`, identification with the real Mehler integral for `r ∈ [-1, 1]`, and holomorphicity of matrix coefficients.
- `TauCeti.pisierMobius`, `TauCeti.pisierMobius_def`, `TauCeti.norm_pisierMobius_le`, `TauCeti.pisierMobius_re_zero_eq_real`, `TauCeti.differentiableOn_pisierMobius`, `TauCeti.pisierLensCurve`, `TauCeti.pisierLensCurve_def`, `TauCeti.pisierLensCurve_eq_pisierMobius`, `TauCeti.pisierLensCurve_bounds`, `TauCeti.pisierLensCurve_neg`, `TauCeti.pisierLensCurve_endpoints`, `TauCeti.hasDerivAt_pisierLensCurve`, `TauCeti.norm_deriv_pisierLensCurve_le`, `TauCeti.integral_pisierLensCurve_monomial`: Pisier's Möbius strip map, lens contour, derivative bounds, and 1D Fundamental Theorem of Calculus monomial extraction identity.

**Literature-linked results**

- *theorem, exact match* — Pisier's K-convexity criterion via analytic extension of the Ornstein-Uhlenbeck/Mehler semigroup. (26 declarations; Pisier 1982; Pisier 2016)

**Sources**: [Pisier 1989](https://doi.org/10.1017/cbo9780511662454), *The Volume of Convex Bodies and Banach Space Geometry*; [Hytönen, Neerven, Veraar & Weis 2017](https://doi.org/10.1007/978-3-319-69808-3), *Analysis in Banach Spaces*; [Pisier 1982](https://doi.org/10.2307/1971396), *Holomorphic Semi-Groups and the Geometry of Banach Spaces*; [Maurey & Pisier 1976](https://doi.org/10.4064/sm-58-1-45-90), *Séries de variables aléatoires vectorielles indépendantes et propriétés géométriques des espaces de Banach*; [Pisier 2016](https://doi.org/10.1017/cbo9781316480588), *Martingales in Banach Spaces*


### Circular Complex Gaussians and Gaussian Kahane–Khintchine Equivalence

`PaperLib.Analysis.GammaRadonifying.GaussianKahane` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/GammaRadonifying/GaussianKahane.lean) · 7 public theorems · 2 definitions · 715 lines

This module defines standard circular complex Gaussian coordinate variables `γ_i(g) = (g_{(i,0)} + i g_{(i,1)}) / √2` on `EuclideanSpace ℝ (ι × Fin 2)` under `stdGaussian`, proves their `L^2` orthonormality and circular Wick fourth-moment formula, and establishes the universal even-moment Gaussian Kahane–Khintchine comparison inequality via Lipschitz Gaussian concentration.

**Main declarations**

- `TauCeti.circGauss`, `TauCeti.circGauss_def`, `TauCeti.memLp_circGauss`: standard circular complex Gaussian coordinates and their `L^r` integrability.
- `TauCeti.integral_conj_circGauss_mul`: `𝔼[conj(γ_j) * γ_k] = δ_{jk}`.
- `TauCeti.integral_circGauss_wick_four`: `𝔼[conj(γ_j) * γ_k * conj(γ_l) * γ_m] = δ_{jk} δ_{lm} + δ_{jm} δ_{kl}`.
- `TauCeti.gaussian_kahane_even_le`, `TauCeti.gaussianKahaneConst`, `TauCeti.gaussianKahaneConst_pos`, `TauCeti.complexGaussian_kahane_even`: universal even-moment Gaussian Kahane–Khintchine moment comparison for Banach-valued Gaussian sums.

**Literature-linked results**

- *theorem, exact match* — Complex Gaussian Kahane-Khintchine inequalities comparing L^{2m} and L^2 Gaussian vector norms. (7 declarations; Hoffmann-Jørgensen 1974; van Neerven, Veraar & Weis 2007)

**Sources**: [Ledoux & Talagrand 1991](https://doi.org/10.1007/978-3-642-20212-4), *Probability in Banach Spaces*; [Hytönen, Neerven, Veraar & Weis 2017](https://doi.org/10.1007/978-3-319-69808-3), *Analysis in Banach Spaces*; [Hoffmann-Jørgensen 1974](https://doi.org/10.4064/sm-52-2-159-186), *Sums of independent Banach space valued random variables*; [Kwapień 1972](https://doi.org/10.4064/sm-44-6-583-595), *Isomorphic characterizations of inner product spaces by orthogonal series with vector valued coefficients*; [van Neerven, Veraar & Weis 2007](https://doi.org/10.1214/009117906000001006), *Stochastic integration in UMD Banach spaces*


### Circular Complex Gaussian Integration by Parts and Spectral Young Inequalities

`PaperLib.Analysis.GammaRadonifying.GaussianWick` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/GammaRadonifying/GaussianWick.lean) · 7 public theorems · 0 definitions · 1,155 lines

This module develops the operator-order, spectral, and Gaussian integration-by-parts tools underlying the noncommutative Khintchine inequalities for Schatten classes:

1. **Loewner monotonicity and square-function norms**: Loewner monotonicity of Schatten gauges on positive operators (`TauCeti.gauge_schatten_mono_of_nonneg`) and the `S^{p/2}` quadratic norm identities for `colSquare` and `rowSquare` (`TauCeti.gauge_schatten_colSquare_sq`, `TauCeti.gauge_schatten_rowSquare_sq`).
2. **Finite-rank spectral Young inequalities**: diagonal convexity of positive Schatten operators and the pointwise trace bound `TauCeti.re_operatorTrace_pow_middle_le` for alternating powers `(T† T)^{m - 1 - r}` and `(T T†)^r`.
3. **Circular complex Gaussian monomial integration by parts**: `TauCeti.integral_conj_circGauss_mul_prod` and `TauCeti.memLp_finset_prod_circGauss_factors`.

**Main declarations**

- `TauCeti.gauge_schatten_mono_of_nonneg`: Loewner monotonicity of Schatten `p`-gauges (`1 ≤ p`).
- `TauCeti.gauge_schatten_colSquare_sq`, `TauCeti.gauge_schatten_rowSquare_sq`: `S^{p/2}` Gram representation of `‖colSquare A‖_{S^p}^2` and `‖rowSquare A‖_{S^p}^2` (`2 ≤ p`).
- `TauCeti.exists_pos_eigenbasis_of_finite_range`: finite-support positive eigenbasis and integer Schatten-moment / trace identities for finite-rank positive operators.
- `TauCeti.re_operatorTrace_pow_middle_le`: spectral Young bound for `tr((T† T)^{m - 1 - r} ∑_j x_j† (T T†)^r x_j)`.
- `TauCeti.integral_conj_circGauss_mul_prod`: circular complex Gaussian monomial integration by parts (`∂ / ∂γ_j`).

**Literature-linked results**

- *theorem, exact match* — Isserlis/Wick pairing formulas for complex Gaussian products and trace expectations. (7 declarations; Buchholz 2001; Lust-Piquard & Pisier 1991)

**Sources**: [Simon 2010](https://doi.org/10.1090/surv/120), *Trace Ideals and Their Applications*; [Pisier 2016](https://doi.org/10.1017/cbo9781316480588), *Martingales in Banach Spaces*; [Buchholz 2001](https://doi.org/10.1007/pl00004425), *Operator Khintchine inequality in non-commutative probability*; [Lust-Piquard & Pisier 1991](https://doi.org/10.1007/bf02384340), *Non commutative Khintchine and Paley inequalities*


### Hilbert-Output Factorization, `1 < a ≤ 2` NCK Upper Bound, and `γ`-Tensor Extension

`PaperLib.Analysis.GammaRadonifying.HilbertFactorization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/GammaRadonifying/HilbertFactorization.lean) · 21 public theorems · 6 definitions · 1,050 lines

This module develops Hilbert-valued `L^q` tensorization (`2 ≤ q ≤ ∞`), Schatten column and row square-function `L^q` factorization bounds for `1 < a ≤ 2`, the full `1 < a ≤ 2` column/row noncommutative Khintchine upper bound, and the abstract continuous extension of tensor operators `GammaRadonifying H X →L[ℂ] Lp X q ν` from finite orthonormal sums.

**Main declarations**

- `TauCeti.aestronglyMeasurable_sum_apply_smul`, `TauCeti.eLpNorm_sum_apply_smul_hilbert_le`, `TauCeti.memLp_sum_apply_smul_hilbert`, `TauCeti.eLpNorm_sum_smul_schattenTwo_le`, `TauCeti.complexGaussianSecondMoment_schattenTwo`: Hilbert- and `S^2`-target `L^q` tensorization.
- `TauCeti.gauge_schatten_colSquare_add_le`, `TauCeti.gauge_schatten_rowSquare_add_le`, `TauCeti.gauge_schatten_colSquare_le_sum`, `TauCeti.gauge_schatten_rowSquare_le_sum`: block-operator subadditivity and triangle bounds for discrete column and row square functions.
- `TauCeti.eLpNorm_sum_smul_le_colSquare`, `TauCeti.eLpNorm_sum_smul_le_rowSquare`, `TauCeti.eLpNorm_sum_smul_le_colSquare_add_rowSquare`: `1 < a ≤ 2` factorization bounds.
- `TauCeti.complexGaussianSecondMoment_le_colSquare`, `TauCeti.complexGaussianSecondMoment_le_rowSquare`, `TauCeti.nck_le_two_upper`: full `1 < a ≤ 2` noncommutative Khintchine upper bound.
- `TauCeti.gammaTensor`, `TauCeti.gammaTensor_rankOne`, `TauCeti.norm_gammaTensor_le`, `TauCeti.gammaTensor_unique`, `TauCeti.exists_gammaTensor_of_orthonormal_bound`, `TauCeti.hilbertOutputFactorization_two`, `TauCeti.hilbertOutputFactorization_of_nck_le_two`: abstract `γ`-tensor extension and `S^2` / `S^a` Hilbert-output factorization operators.

**Literature-linked results**

- *theorem, exact match* — Kwapien's Hilbert factorization theorem for linear operators from type-2 spaces into cotype-2 spaces. (21 declarations; Kwapień 1972; Maurey & Pisier 1976; Hytönen, Neerven, Veraar & Weis 2017)

**Sources**: [Lindenstrauss & Tzafriri 1979](https://doi.org/10.1007/978-3-662-35347-9), *Classical Banach Spaces II*; [Diestel, Jarchow & Tonge 1995](https://doi.org/10.1017/cbo9780511526138), *Absolutely Summing Operators*; [Kwapień 1972](https://doi.org/10.4064/sm-44-6-583-595), *Isomorphic characterizations of inner product spaces by orthogonal series with vector valued coefficients*; [Maurey & Pisier 1976](https://doi.org/10.4064/sm-58-1-45-90), *Séries de variables aléatoires vectorielles indépendantes et propriétés géométriques des espaces de Banach*; [Hytönen, Neerven, Veraar & Weis 2017](https://doi.org/10.1007/978-3-319-69808-3), *Analysis in Banach Spaces*


### Infimal-Convolution Trace Duality and `1 < p ≤ 2` Noncommutative Khintchine Lower Bounds

`PaperLib.Analysis.GammaRadonifying.NckDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/GammaRadonifying/NckDuality.lean) · 14 public theorems · 3 definitions · 883 lines

This module defines the noncommutative Khintchine infimal-convolution norm `nckInfConv` on finite families `x : ι → SchattenEnd ℂ K p hp`, proves its exact isometric trace duality against the column/row intersection norm `max(‖colSquare w‖_{S^q}, ‖rowSquare w‖_{S^q})` (`1 < p < ∞`, `p.HolderConjugate q`) via Hahn–Banach and `TauCeti.exists_schatten_dual_representation`, derives the dual-upper-to-primal-lower Gaussian NCK bridge `TauCeti.nckInfConv_le_mul_of_dual_upper` for `1 < p ≤ 2`, and instantiates it unconditionally at `p = 4 / 3` (`q = 4`) to obtain both the `p = 4 / 3` noncommutative Khintchine lower bound and unconditional `S^{4/3}` Hilbert-output factorization.

**Main declarations**

- `TauCeti.nckInfConv`, `TauCeti.nckInfConv_def`, `TauCeti.nckInfConv_add_le`, `TauCeti.nckInfConv_smul`: infimal-convolution norm on `ι → SchattenEnd ℂ K p hp`.
- `TauCeti.norm_sum_operatorTrace_le_max_mul_nckInfConv`, `TauCeti.exists_norming_of_nckInfConv`, `TauCeti.nckInfConv_eq_sSup_tracePairing`: exact isometric trace-pairing duality between `nckInfConv` and `max(‖colSquare w‖_{S^q}, ‖rowSquare w‖_{S^q})`.
- `TauCeti.nckInfConv_le_mul_of_dual_upper`, `TauCeti.exists_decomp_of_dual_upper`: conditional dual-upper-to-primal-lower Gaussian NCK bridge for `1 < p ≤ 2`.
- `TauCeti.nck_four_thirds_lower`, `TauCeti.hilbertOutputFactorization_four_thirds`: unconditional `p = 4 / 3` noncommutative Khintchine lower bound and `S^{4/3}` Hilbert-output factorization.

**Literature-linked results**

- *theorem, exact match* — Lust-Piquard-Pisier duality proving the noncommutative Khintchine inequality for 1 &lt;= p &lt; 2 via infimal convolution. (14 declarations; Lust-Piquard & Pisier 1991; Pisier & Xu 2003; Pisier 2008)

**Sources**: [Pisier 2003](https://doi.org/10.1017/cbo9781107360235), *Introduction to Operator Space Theory*; [Hytönen, Neerven, Veraar & Weis 2017](https://doi.org/10.1007/978-3-319-69808-3), *Analysis in Banach Spaces*; [Lust-Piquard & Pisier 1991](https://doi.org/10.1007/bf02384340), *Non commutative Khintchine and Paley inequalities*; [Pisier & Xu 2003](https://doi.org/10.1016/s1874-5849(03)80041-4), *Non-Commutative L-Spaces*; [Pisier 2008](https://doi.org/10.1016/j.jfa.2008.11.014), *Remarks on the non-commutative Khintchine inequalities for 0 &lt; p &lt; 2*


### General Noncommutative Khintchine Inequalities (`1 < p < ∞`), Hilbert-Output Factorization, and

`PaperLib.Analysis.GammaRadonifying.NoncommutativeKhintchine` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/GammaRadonifying/NoncommutativeKhintchine.lean) · 9 public theorems · 0 definitions · 582 lines

Schatten Gaussian Type/Cotype

**Main declarations**

- `TauCeti.complexGaussianSecondMoment_le_nckInfConv`, `TauCeti.nckInfConv_le_mul_secondMoment`, `TauCeti.nck_le_two_bounds`: unconditional two-sided `1 < p ≤ 2` noncommutative Khintchine inequalities with explicit dual constant `√(⌊(p / (p - 1)) / 2⌋₊ + 1)`.
- `TauCeti.hilbertOutputFactorization`: unconditional `γ(H, S^a(K)) →L[ℂ] L^q(ν; S^a(K))` factorization for all `1 < a ≤ 2` and `2 ≤ q ≤ ∞` with constant depending only on `a`.
- `TauCeti.schatten_hasGaussianType_two_of_ge_two`, `TauCeti.schatten_hasGaussianCotype_two_of_le_two`, `TauCeti.schatten_hasGaussianType_min`, `TauCeti.schatten_hasGaussianCotype_max`: optimal Gaussian type `min p 2` and Gaussian cotype `max p 2` of `SchattenEnd ℂ K p` across `1 < p < ∞`, together with non-vacuity and sharpness witness `TauCeti.exists_schatten_gaussianType_and_not`.

**Literature-linked results**

- *theorem, exact match* — Full Lust-Piquard-Pisier noncommutative Khintchine equivalence in Schatten spaces S^p across 1 &lt;= p &lt; infty. (9 declarations; Lust-Piquard & Pisier 1991; Buchholz 2001; Haagerup & Musat 2007; Pisier & Xu 2003)

**Sources**: [Pisier 2016](https://doi.org/10.1017/cbo9781316480588), *Martingales in Banach Spaces*; [Simon 2010](https://doi.org/10.1090/surv/120), *Trace Ideals and Their Applications*; [Lust-Piquard & Pisier 1991](https://doi.org/10.1007/bf02384340), *Non commutative Khintchine and Paley inequalities*; [Buchholz 2001](https://doi.org/10.1007/pl00004425), *Operator Khintchine inequality in non-commutative probability*; [Haagerup & Musat 2007](https://doi.org/10.1016/j.jfa.2007.05.014), *On the best constants in noncommutative Khintchine-type inequalities*; [Pisier & Xu 2003](https://doi.org/10.1016/s1874-5849(03)80041-4), *Non-Commutative L-Spaces*


### Quartic, Bessel, and Even-Integer Noncommutative Khintchine Inequalities

`PaperLib.Analysis.GammaRadonifying.QuarticKhintchine` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/GammaRadonifying/QuarticKhintchine.lean) · 9 public theorems · 0 definitions · 974 lines

This module establishes the quartic, first-chaos Bessel, and even-integer Gaussian noncommutative Khintchine inequalities for Schatten classes `S^p(K)` (`2 ≤ p < ∞`), including:

1. **Quartic noncommutative Khintchine and integral square functions**: the exact quartic Wick identity `TauCeti.complexGaussianFourthMoment_eq_colSquare_add_rowSquare`, the two-sided quartic Khintchine equivalence `TauCeti.nck_quartic_bounds`, and the integral `S^4` square-function equivalence `TauCeti.gammaNorm_eq_integralSquare_quartic` on `γ(L², S^4)`.
2. **First-chaos Bessel bounds and universal `p ≥ 2` lower bound**: Loewner Bessel bounds `TauCeti.firstChaos_colSquare_le_L2` and `TauCeti.firstChaos_rowSquare_le_L2` for first Wiener chaos coefficients, yielding `max ‖colSquare x‖_{S^p} ‖rowSquare x‖_{S^p} ≤ complexGaussianSecondMoment x` (`TauCeti.nck_ge_two_lower`) for all `2 ≤ p < ∞`.
3. **Full two-sided even-integer `2m` noncommutative Khintchine inequality**: `TauCeti.nck_even_bounds`, combining `TauCeti.nck_ge_two_lower`, `TauCeti.nck_even_upper` (from `PaperLib.Analysis.GammaRadonifying.EvenKhintchine`), and `L^2`–`L^{2m}` monotonicity on `stdGaussian`.

**Main declarations**

- `TauCeti.complexGaussianFourthMoment_eq_colSquare_add_rowSquare`: exact quartic circular complex Gaussian Wick identity `𝔼 ‖∑ j, γ_j x_j‖_{S^4}^4 = ‖colSquare x‖_{S^4}^4 + ‖rowSquare x‖_{S^4}^4`.
- `TauCeti.nck_quartic_bounds`: two-sided quartic noncommutative Khintchine equivalence `complexGaussianSecondMoment x ≍ max ‖colSquare x‖_{S^4} ‖rowSquare x‖_{S^4}`.
- `TauCeti.integralColSquare_sum_orthonormal`, `TauCeti.integralRowSquare_sum_orthonormal`, `TauCeti.gammaNorm_eq_integralSquare_quartic`: integral square-function identities and equivalence between the `γ(L²(μ), S^4(K))` norm and `max ‖integralColSquare G μ‖_{S^4} ‖integralRowSquare G μ‖_{S^4}` on finite orthonormal sums.
- `TauCeti.firstChaos_colSquare_le_L2`, `TauCeti.firstChaos_rowSquare_le_L2`, `TauCeti.nck_ge_two_lower`: Bessel first-chaos bounds and the universal `p ≥ 2` lower bound.
- `TauCeti.nck_even_bounds`: full two-sided even-integer `2m` noncommutative Khintchine inequalities for both the `(2 * m)`-th Gaussian moment and `complexGaussianSecondMoment x` with constant `√m`.

**Literature-linked results**

- *theorem, close match* — Explicit quartic (p = 4) noncommutative Khintchine inequalities for matrix Gaussian sums. (9 declarations; Lust-Piquard & Pisier 1991; Buchholz 2001)

**Sources**: [Pisier 2016](https://doi.org/10.1017/cbo9781316480588), *Martingales in Banach Spaces*; [Simon 2010](https://doi.org/10.1090/surv/120), *Trace Ideals and Their Applications*; [Lust-Piquard & Pisier 1991](https://doi.org/10.1007/bf02384340), *Non commutative Khintchine and Paley inequalities*; [Buchholz 2001](https://doi.org/10.1007/pl00004425), *Operator Khintchine inequality in non-commutative probability*


### Real-Exponent Noncommutative Khintchine Inequalities for `p ≥ 2`

`PaperLib.Analysis.GammaRadonifying.RealKhintchine` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/GammaRadonifying/RealKhintchine.lean) · 5 public theorems · 0 definitions · 1,232 lines

This module combines the Balakrishnan resolvent trace kernel bounds from `PaperLib.Analysis.GammaRadonifying.RealResolventKernel` with Gaussian integration by parts from `PaperLib.Analysis.GammaRadonifying.ResolventKhintchine`, even-integer noncommutative Khintchine bounds from `PaperLib.Analysis.GammaRadonifying.EvenKhintchine`, and finite-rank Schatten approximation on general complex Hilbert spaces `K` to establish the full two-sided real-exponent (`2 ≤ p < ∞`) noncommutative Khintchine inequalities on `S^p(K)`.

**Main declarations**

- `TauCeti.nck_frac_moment_step_finDim`: finite-dimensional fractional moment recurrence step `𝔼 ‖S‖_{S^p}^p ≤ (k + 2) * M^2 * 𝔼 ‖S‖_{S^p}^{p - 2}` for `p = 2 * (k + 1 + α)`, `α ∈ (0, 1)`.
- `TauCeti.nck_ge_two_rpow_upper_finDim`: finite-dimensional real-exponent (`2 ≤ p < ∞`) Gaussian `L^p(S^p)` upper bound with constant `√(⌊p / 2⌋₊ + 1)`.
- `TauCeti.nck_ge_two_rpow_upper`: general Hilbert-space real-exponent (`2 ≤ p < ∞`) Gaussian `L^p(S^p)` upper bound on `SchattenEnd ℂ K p`.
- `TauCeti.nck_ge_two_bounds`: full two-sided real-exponent (`2 ≤ p < ∞`) noncommutative Khintchine inequalities for both `(𝔼 ‖∑ i, γ_i x_i‖_{S^p}^p)^{1/p}` and `complexGaussianSecondMoment x`.
- `TauCeti.gammaNorm_eq_integralSquare_ge_two`: two-sided `γ(L^2(μ), S^p(K))` integral square-function equivalence for `2 ≤ p < ∞`.

**Literature-linked results**

- *theorem, close match* — Real-exponent noncommutative Khintchine inequalities for p >= 2 obtained by complex interpolation of Schatten norms. (5 declarations; Lust-Piquard & Pisier 1991; van Neerven, Veraar & Weis 2007; Pisier & Xu 2003)

**Sources**: [Hytönen, Neerven, Veraar & Weis 2017](https://doi.org/10.1007/978-3-319-69808-3), *Analysis in Banach Spaces*; [Pisier 2016](https://doi.org/10.1017/cbo9781316480588), *Martingales in Banach Spaces*; [Lust-Piquard & Pisier 1991](https://doi.org/10.1007/bf02384340), *Non commutative Khintchine and Paley inequalities*; [van Neerven, Veraar & Weis 2007](https://doi.org/10.1214/009117906000001006), *Stochastic integration in UMD Banach spaces*; [Pisier & Xu 2003](https://doi.org/10.1016/s1874-5849(03)80041-4), *Non-Commutative L-Spaces*


### Balakrishnan Resolvent Kernel and Spectral Trace Bounds

`PaperLib.Analysis.GammaRadonifying.RealResolventKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/GammaRadonifying/RealResolventKernel.lean) · 9 public theorems · 2 definitions · 1,093 lines

This module develops the Balakrishnan fractional-power resolvent integral representation and its deterministic spectral cancellation and Young inequality bounds on finite-dimensional complex Hilbert spaces, supporting the real-exponent (`2 ≤ p < ∞`) noncommutative Khintchine inequality in `PaperLib.Analysis.GammaRadonifying.RealKhintchine`.

**Main declarations**

- `TauCeti.balakrishnanConst`, `TauCeti.balakrishnanConst_def`, `TauCeti.balakrishnanConst_pos`, `TauCeti.rpow_add_eq_inv_balakrishnanConst_mul_integral`: Balakrishnan normalization constant and shifted scalar fractional-power integral identity `x ^ (m + α) = c_α⁻¹ ∫_{s > 0} s^{α-1} x^{m+1} (x + s)⁻¹ ds` for `m : ℕ`, `α ∈ (0, 1)`, and `x ≥ 0`.
- `TauCeti.resolventRHS`, `TauCeti.resolventRHS_def`, `TauCeti.integrableOn_and_integral_resolventRHS_le`: deterministic Balakrishnan–Young trace bound for the right-hand side of Gaussian resolvent integration by parts.
- `TauCeti.norm_schatten_rpow_eq_inv_balakrishnanConst_mul_integral`: left-hand side Balakrishnan resolvent trace representation of `‖T‖_{S^p}^p`.
- `TauCeti.continuousOn_posResolvent_uncurry`: joint continuity of `(g, s) ↦ (f(g) + s I)⁻¹` on `X ×ˢ (0, ∞)` for a continuous family of positive operators.

**Literature-linked results**

- *theorem, exact match* — Balakrishnan integral identity x^alpha = c * int s^{alpha-1} x/(x+s) ds and norm bounds for real-resolvent interpolation. (9 declarations; Balakrishnan 1960; Kalton & Weis 2001)

**Sources**: [Haase 2006](https://doi.org/10.1007/3-7643-7698-8), *The Functional Calculus for Sectorial Operators*; [Hytönen, Neerven, Veraar & Weis 2017](https://doi.org/10.1007/978-3-319-69808-3), *Analysis in Banach Spaces*; [Balakrishnan 1960](https://doi.org/10.2140/pjm.1960.10.419), *Fractional powers of closed operators and the semigroups generated by them*; [Kalton & Weis 2001](https://doi.org/10.1007/s002080100231), *The H-infinity calculus and sums of closed operators*


### Resolvent Operators and Circular Gaussian Integration by Parts

`PaperLib.Analysis.GammaRadonifying.ResolventKhintchine` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/GammaRadonifying/ResolventKhintchine.lean) · 9 public theorems · 7 definitions · 1,345 lines

Flags: 1 formalization caveat

This module constructs the canonical resolvent `(A + s I)⁻¹` (`TauCeti.posResolvent`) of a positive operator `A` on a finite-dimensional complex Hilbert space at parameter `s > 0`, establishes its inverse, norm, spectral, and differentiation identities, and proves the circular complex Gaussian resolvent trace integration-by-parts identity (`TauCeti.integral_resolvent_pow_trace_eq`).

**Main declarations**

- `TauCeti.posResolvent`: canonical resolvent `(A + s I)⁻¹` for a positive operator `A` on a finite-dimensional complex Hilbert space and `s > 0`.
- `TauCeti.posResolvent_comp_left`, `TauCeti.posResolvent_comp_right`, `TauCeti.norm_posResolvent_le`, `TauCeti.posResolvent_apply_eigen`, `TauCeti.posResolvent_comm_self`, `TauCeti.posResolvent_comm_pow`, `TauCeti.adjoint_posResolvent`: algebraic, norm, spectral, and self-adjointness properties of `TauCeti.posResolvent`.
- `TauCeti.integral_resolvent_pow_trace_eq`: circular complex Gaussian integration-by-parts trace identity for `A^{k+2} (A + s I)⁻¹`.

**Literature-linked results**

- *theorem, close match* — Operator resolvent identities, Loewner-type comparison, and fractional-moment Khintchine inequalities for 2 &lt;= p &lt; 4. (9 declarations; Balakrishnan 1960; Lust-Piquard & Pisier 1991; Pisier & Xu 2003)

**Sources**: [Haase 2006](https://doi.org/10.1007/3-7643-7698-8), *The Functional Calculus for Sectorial Operators*; [Pisier 2016](https://doi.org/10.1017/cbo9781316480588), *Martingales in Banach Spaces*; [Balakrishnan 1960](https://doi.org/10.2140/pjm.1960.10.419), *Fractional powers of closed operators and the semigroups generated by them*; [Lust-Piquard & Pisier 1991](https://doi.org/10.1007/bf02384340), *Non commutative Khintchine and Paley inequalities*; [Pisier & Xu 2003](https://doi.org/10.1016/s1874-5849(03)80041-4), *Non-Commutative L-Spaces*


### Finite-Rank Schatten Analytic Families and Three-Lines Pairing Bounds

`PaperLib.Analysis.GammaRadonifying.SchattenAnalyticFamily` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/GammaRadonifying/SchattenAnalyticFamily.lean) · 15 public theorems · 2 definitions · 1,345 lines

Flags: 1 formalization caveat

This module develops finite-rank singular-value decompositions, exact Schatten gauges for orthonormal finite rank-one sums, holomorphic singular-value interpolation families on `ℂ`, the `ℂ`-submodule of finite-rank integrable simple functions, weighted Ky Fan duality upper bounds, and the Hadamard three-lines pairing bound underlying Bochner–Schatten Riesz–Thorin complex interpolation.

**Main declarations**

- `TauCeti.hasFiniteRange_rankOne`: every rank-one continuous linear operator has finite range.
- `TauCeti.exists_fin_svd_of_hasFiniteRange`: every finite-rank operator `A : H →L[ℂ] H` on a complex Hilbert space admits a finite singular-value decomposition with positive singular values.
- `TauCeti.gauge_schatten_sum_rankOne_orthonormal`: exact Schatten `a`-gauge formula `(∑ k, ‖c k‖ₑ ^ a) ^ (1 / a)` for an orthonormal finite rank-one sum.
- `TauCeti.norm_sum_rankOne_orthonormal_le`: operator-norm bound by the supremum of coefficients for an orthonormal finite rank-one sum.
- `TauCeti.svdAnalyticFamily`, `TauCeti.svdAnalyticFamily_def`, `TauCeti.svdAnalyticFamily_at_theta`, `TauCeti.differentiable_svdAnalyticFamily`, `TauCeti.gauge_schatten_svdAnalyticFamily_re_zero`, `TauCeti.gauge_schatten_svdAnalyticFamily_re_one`: holomorphic finite-rank singular-value interpolation family on `ℂ`.
- `TauCeti.finiteRankSimpleFuncs`, `TauCeti.mem_finiteRankSimpleFuncs_iff`, `TauCeti.indicator_const_mem_finiteRankSimpleFuncs`, `TauCeti.exists_nontrivial_finiteRankSimpleFunc_and_not`: the `ℂ`-submodule of finite-rank integrable simple functions `(M →ₛ (H →L[ℂ] H))` with domain-authentic witnesses.
- `TauCeti.enorm_sum_mul_inner_le_schatten_mul_lp`: weighted Ky Fan–Hölder pairing bound by the Schatten `b`-gauge times the dual `ℓ^{b'}` norm of coefficients.
- `TauCeti.setLIntegral_le_rpow_mul_measure`: measurability-free `L¹`–`L^q` Hölder bound on a finite-measure set via Young's inequality.
- `TauCeti.schatten_bochner_pairing_bound`: Hadamard three-lines pairing bound for finite-rank integrable simple functions paired against disjoint finite-measure dual tests.

**Literature-linked results**

- *theorem, exact match* — Holomorphy, three-lines norm bounds, and finite-rank simple-function approximation for Schatten analytic families. (15 declarations; Stein 1956; Calderón 1964)

**Sources**: [Bergh & Löfström 1976](https://doi.org/10.1007/978-3-642-66451-9), *Interpolation Spaces*; [Simon 2010](https://doi.org/10.1090/surv/120), *Trace Ideals and Their Applications*; [Calderón 1964](https://doi.org/10.4064/sm-24-2-113-190), *Intermediate spaces and interpolation, the complex method*; [Stein 1956](https://doi.org/10.1090/s0002-9947-1956-0082586-0), *Interpolation of linear operators*


### Schatten Trace Duality and Bochner–Schatten `L²` Norming (`1 < p < ∞`)

`PaperLib.Analysis.GammaRadonifying.SchattenDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/GammaRadonifying/SchattenDuality.lean) · 5 public theorems · 0 definitions · 990 lines

This module develops Bochner–Schatten `L²(μ)` trace-pairing bounds, finite-rank simple-function trace norming in `L²(μ; S^q(K))`, and Riesz–Schatten trace representation of continuous linear functionals on rectangular Schatten spaces `SchattenSpace ℂ E F p hp` (`1 < p < ∞`).

**Main declarations**

- `TauCeti.integrable_and_norm_integral_operatorTrace_le_L2`, `TauCeti.norm_integral_operatorTrace_le_L2`: integrability and `L²(μ)` Cauchy–Schwarz bound for the pointwise Schatten trace pairing `g ↦ tr((Y g)† (F g))`.
- `TauCeti.norm_L2_schatten_le_of_trace_pairing`: finite-rank simple-function trace norming in `L²(μ; S^q(K))` (`1 < p < ∞`, `p.HolderConjugate q`).
- `TauCeti.norm_operatorTrace_adjoint_comp_rect_le`: rectangular Schatten–Hölder trace pairing bound `‖tr(W† A)‖ ≤ ‖W‖_{S^q} * ‖A‖_{S^p}` for `W, A : E →L[ℂ] F`.
- `TauCeti.exists_schatten_dual_representation`: Riesz–Schatten representation of every continuous linear functional `φ : StrongDual ℂ (SchattenSpace ℂ E F p hp)` (`1 < p < ∞`, `p.HolderConjugate q`) by an operator `W : SchattenSpace ℂ E F q hq` with `‖W‖ ≤ ‖φ‖`.

**Literature-linked results**

- *theorem, exact match* — Trace duality and Holder pairing inequalities on Schatten operator classes S^p. (5 declarations; Yeadon 1975; Kosaki 1984; Pisier & Xu 2003)

**Sources**: [Simon 2010](https://doi.org/10.1090/surv/120), *Trace Ideals and Their Applications*; [Schatten 1960](https://doi.org/10.1007/978-3-642-87652-3), *Norm Ideals of Completely Continuous Operators*; [Yeadon 1975](https://doi.org/10.1017/s0305004100049434), *Non-commutative L P -spaces*; [Kosaki 1984](https://doi.org/10.1016/0022-1236(84)90025-9), *Applications of the complex interpolation method to a von Neumann algebra: Non-commutative Lp-spaces*; [Pisier & Xu 2003](https://doi.org/10.1016/s1874-5849(03)80041-4), *Non-Commutative L-Spaces*


### Bochner–Schatten Riesz–Thorin Complex Interpolation

`PaperLib.Analysis.GammaRadonifying.SchattenInterpolation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/GammaRadonifying/SchattenInterpolation.lean) · 2 public theorems · 0 definitions · 1,051 lines

This module proves finite-rank density in Schatten classes `S^b` (`1 ≤ b < ∞`), pointwise log-convexity of Schatten gauges, finite-rank dual attainment, and the **Bochner–Schatten Riesz–Thorin complex interpolation theorem** (`TauCeti.schatten_bochner_riesz_thorin`) together with its fixed-`L²` specialization (`TauCeti.schatten_bochner_riesz_thorin_L2`), building on the analytic families and Hadamard three-lines pairing bound in `PaperLib.Analysis.GammaRadonifying.SchattenAnalyticFamily`.

**Main declarations**

- `TauCeti.schatten_bochner_riesz_thorin`: the Bochner–Schatten Riesz–Thorin complex interpolation theorem for `ℂ`-linear maps from finite-rank integrable simple functions to measurable Schatten-valued functions.
- `TauCeti.schatten_bochner_riesz_thorin_L2`: the fixed-`L²` specialization (`p₀ = p₁ = q₀ = q₁ = 2`) for interpolating `L²(μ₁; S^{a₀}) ∩ L²(μ₁; S^{a₁}) → L²(μ₂; S^{b₀}) ∩ L²(μ₂; S^{b₁})`.

**Literature-linked results**

- *theorem, exact match* — Bochner-Schatten Riesz-Thorin complex interpolation theorem for vector-valued L^p(mu; S^p) operators. (2 declarations; Calderón 1964; Stein 1956; Kosaki 1984)

**Sources**: [Bergh & Löfström 1976](https://doi.org/10.1007/978-3-642-66451-9), *Interpolation Spaces*; [Hytönen, Neerven, Veraar & Weis 2017](https://doi.org/10.1007/978-3-319-69808-3), *Analysis in Banach Spaces*; [Calderón 1964](https://doi.org/10.4064/sm-24-2-113-190), *Intermediate spaces and interpolation, the complex method*; [Stein 1956](https://doi.org/10.1090/s0002-9947-1956-0082586-0), *Interpolation of linear operators*; [Kosaki 1984](https://doi.org/10.1016/0022-1236(84)90025-9), *Applications of the complex interpolation method to a von Neumann algebra: Non-commutative Lp-spaces*


### Pisier's Theorem: Gaussian `K`-Convexity of Schatten Classes (`1 < p < ∞`)

`PaperLib.Analysis.GammaRadonifying.SchattenKConvexity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/GammaRadonifying/SchattenKConvexity.lean) · 1 public theorems · 0 definitions · 1,215 lines

This module proves Pisier's theorem establishing dimension-free Gaussian `K`-convexity of Schatten classes `SchattenEnd ℂ K p` (`1 < p < ∞`) uniformly across all complete complex Hilbert spaces `K`.

**Main declarations**

- `TauCeti.schatten_hasGaussianKConvexity`: Pisier's theorem — for every `1 < p < ∞`, there exists `K_p > 0` depending only on `p` (uniform across all complete complex Hilbert spaces `K`) such that `HasGaussianKConvexity (SchattenEnd ℂ K p hp.le) K_p`.

**Literature-linked results**

- *theorem, exact match* — K-convexity theorem for all Schatten ideals S^p with 1 &lt; p &lt; infty. (1 declaration; Pisier 1982; Maurey & Pisier 1976; Pisier & Xu 1997)

**Sources**: [Pisier 1989](https://doi.org/10.1017/cbo9780511662454), *The Volume of Convex Bodies and Banach Space Geometry*; [Hytönen, Neerven, Veraar & Weis 2017](https://doi.org/10.1007/978-3-319-69808-3), *Analysis in Banach Spaces*; [Pisier 1982](https://doi.org/10.2307/1971396), *Holomorphic Semi-Groups and the Geometry of Banach Spaces*; [Maurey & Pisier 1976](https://doi.org/10.4064/sm-58-1-45-90), *Séries de variables aléatoires vectorielles indépendantes et propriétés géométriques des espaces de Banach*; [Pisier & Xu 1997](https://doi.org/10.1007/s002200050224), *Non-Commutative Martingale Inequalities*


### Holomorphic Mehler Semigroup on Finite-Rank Schatten Simple Functions

`PaperLib.Analysis.GammaRadonifying.SchattenMehler` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/GammaRadonifying/SchattenMehler.lean) · 7 public theorems · 2 definitions · 1,399 lines

This module extends the scalar complex Mehler semigroup `TauCeti.complexMehlerL2` on `L²(stdGaussian (EuclideanSpace ℝ ι))` to vector-valued simple functions (`PaperLib.complexMehlerSimpleFunc`) and proves its `L²(stdGaussian; S^p(K))` contraction along Pisier's lens curves (`1 < p < ∞`) via analytic singular-value interpolation (`TauCeti.svdAnalyticFamily`), Bochner–Schatten `L²` trace norming (`TauCeti.norm_L2_schatten_le_of_trace_pairing`), and Hadamard's three-lines theorem. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.complexMehlerSimpleFunc`: action of the scalar complex Mehler semigroup on vector-valued simple functions taking values in a complex normed space `E`.

**Main results**

- `PaperLib.coeFn_stdGaussianHermiteBasis_single`: single-coordinate Hermite basis vector equals the linear coordinate `g ↦ (g idx : ℂ)` almost everywhere.
- `PaperLib.integral_pisierLensCurve_inner_complexMehlerL2`: lens-contour integral of radius `r ∈ (0, 1)` extracting the degree-1 Hermite projection in `L²(stdGaussian)`.
- `PaperLib.complexMehlerSimpleFunc_def`: definitional unfolding of `PaperLib.complexMehlerSimpleFunc`.
- `PaperLib.exists_schattenEnd_memLp_complexMehlerSimpleFunc`: `L²(stdGaussian; S^b(K))` lift of `PaperLib.complexMehlerSimpleFunc` for finite-rank operator-valued simple functions.
- `PaperLib.integral_sq_gauge_schatten_complexMehlerSimpleFunc_ofReal_le`: real Mehler `L²(stdGaussian; S^b(K))` contraction for `|r| ≤ 1` and `b ≥ 1`.
- `PaperLib.integral_sq_gauge_schatten_two_complexMehlerSimpleFunc_le`: complex Mehler `L²(stdGaussian; S^2(K))` contraction for `‖w‖ ≤ 1`.
- `PaperLib.L2_complexMehlerSimpleFunc_lens_le`: Hadamard three-lines `L²(stdGaussian; S^p(K))` contraction along Pisier's lens curves `TauCeti.pisierLensCurve ε (π θ / 2) φ`.

**Literature-linked results**

- *theorem, close match* — Contraction and spectral properties of the complex Mehler semigroup on L^2(gamma; S^p). (7 declarations; Bogachev, Röckner & Schmuland 1996; Röckner & Wang 2003; Pisier 1982)

**Sources**: [Simon 2010](https://doi.org/10.1090/surv/120), *Trace Ideals and Their Applications*; [Hytönen, Neerven, Veraar & Weis 2017](https://doi.org/10.1007/978-3-319-69808-3), *Analysis in Banach Spaces*; [Kibble 1945](https://doi.org/10.1017/s0305004100022313), *An extension of a theorem of Mehler's on Hermite polynomials*; [Bogachev, Röckner & Schmuland 1996](https://doi.org/10.1007/bf01203835), *Generalized Mehler semigroups and applications*; [Röckner & Wang 2003](https://doi.org/10.1016/s0022-1236(03)00165-4), *Harnack and functional inequalities for generalized Mehler semigroups*; [Pisier 1982](https://doi.org/10.2307/1971396), *Holomorphic Semi-Groups and the Geometry of Banach Spaces*


### Schatten Banach Carriers, Trace Duality, Quartic Pairings, and Row/Column Square Functions

`PaperLib.Analysis.GammaRadonifying.SchattenSquareFunction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/GammaRadonifying/SchattenSquareFunction.lean) · 64 public theorems · 15 definitions · 1,258 lines

Hilbert-space Schatten Banach infrastructure: canonical carriers and matrix bridge, Schatten–Hölder trace duality and finite-rank norming witnesses, Hilbert–Schmidt quartic identities and cyclic trace pairings, discrete/integral row and column square functions, and exact finite-rank spectral factorizations for $1 < a < 2$.

**Main declarations**

- `TauCeti.SchattenSpace`, `TauCeti.SchattenEnd`, `TauCeti.IsSchatten`, `TauCeti.SchattenSpace.{norm_def, enorm_eq_gauge, norm_adjoint, norm_modulus, norm_le_of_le, norm_rankOne, exists_finiteRank_norm_sub_lt}`, `TauCeti.schatten_gauge_toEuclideanLin`, `TauCeti.schattenSpaceOfMatrix`.
- `TauCeti.adjoint_comp_mem_traceClass_of_holder`, `TauCeti.norm_operatorTrace_adjoint_comp_le`, `TauCeti.norm_operatorTrace_adjoint_comp_le_opNorm_mul`, `TauCeti.operatorTrace_comp_comm_of_holder`, `TauCeti.exists_finiteRank_norming_schatten`.
- `TauCeti.mem_schatten_two_iff_isHilbertSchmidt`, `TauCeti.gauge_schatten_adjoint_comp_self`, `TauCeti.hilbertSchmidtNorm_comp_adjoint_sq_eq_operatorTrace`, `TauCeti.norm_operatorTrace_quartic_le_column`, `TauCeti.norm_operatorTrace_quartic_le_row`.
- `TauCeti.colSquare`, `TauCeti.rowSquare`, `TauCeti.norm_colSquare_schatten_four_pow_four`, `TauCeti.norm_rowSquare_schatten_four_pow_four`, `TauCeti.integralColSquare`, `TauCeti.integralRowSquare`, `TauCeti.integral_colSquare_quartic_energy`, `TauCeti.integral_rowSquare_quartic_energy`, `TauCeti.exists_finiteRank_colSquare_factorization`, `TauCeti.exists_finiteRank_rowSquare_factorization`.

**Literature-linked results**

- *theorem, exact match* — Fundamental upper/lower Schatten norm inequalities for column and row operator square functions. (64 declarations; Lust-Piquard & Pisier 1991; Pisier & Xu 2003; Pisier 2008)

**Sources**: [Hytönen, Neerven, Veraar & Weis 2017](https://doi.org/10.1007/978-3-319-69808-3), *Analysis in Banach Spaces*; [Simon 2010](https://doi.org/10.1090/surv/120), *Trace Ideals and Their Applications*; [Pisier & Xu 2003](https://doi.org/10.1016/s1874-5849(03)80041-4), *Non-Commutative L-Spaces*; [Lust-Piquard & Pisier 1991](https://doi.org/10.1007/bf02384340), *Non commutative Khintchine and Paley inequalities*; [Pisier & Xu 1997](https://doi.org/10.1007/s002200050224), *Non-Commutative Martingale Inequalities*; [Pisier 2008](https://doi.org/10.1016/j.jfa.2008.11.014), *Remarks on the non-commutative Khintchine inequalities for 0 &lt; p &lt; 2*


### Gaussian Type and Cotype of Schatten Classes

`PaperLib.Analysis.GammaRadonifying.SchattenTypeCotype` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/GammaRadonifying/SchattenTypeCotype.lean) · 5 public theorems · 0 definitions · 678 lines

This module establishes the optimal complex Gaussian type and cotype exponents of Schatten classes `SchattenEnd ℂ K p` (type `p` for `1 ≤ p ≤ 2` via Bochner–Schatten Riesz–Thorin interpolation, and cotype `p` for `2 ≤ p < ∞` via Schatten–Hölder trace duality), together with finite-rank Schatten norm comparison bounds and exact Schatten `a`-norms of orthogonal rank-one projection sums.

**Main declarations**

- `TauCeti.schatten_hasGaussianType_of_le_two`: Gaussian type `p` (`1 ≤ p ≤ 2`) of `SchattenEnd ℂ K p` with sharp constant `1`.
- `TauCeti.schatten_hasGaussianCotype_of_ge_two`: Gaussian cotype `p` (`2 ≤ p < ∞`) of `SchattenEnd ℂ K p` with sharp constant `1`.
- `TauCeti.gauge_schatten_le_rpow_finrank_mul`: finite-rank Schatten norm comparison `‖A‖_{S^a} ≤ N ^ (1 / a - 1 / b) * ‖A‖_{S^b}` for `1 ≤ a ≤ b` and `finrank (range A) ≤ N`.
- `TauCeti.gauge_schatten_diagonal_orthonormal`, `TauCeti.norm_schattenEnd_diagonal_orthonormal`: exact Schatten `a`-gauge and norm of sums of orthogonal rank-one projections.

**Literature-linked results**

- *theorem, exact match* — Nontrivial Gaussian type and cotype of Schatten spaces S^p for 1 &lt; p &lt; infty. (5 declarations; Pisier 1982; Maurey & Pisier 1976; Pisier & Xu 2003)

**Sources**: [Diestel, Jarchow & Tonge 1995](https://doi.org/10.1017/cbo9780511526138), *Absolutely Summing Operators*; [Pisier 2003](https://doi.org/10.1017/cbo9781107360235), *Introduction to Operator Space Theory*; [Pisier 1982](https://doi.org/10.2307/1971396), *Holomorphic Semi-Groups and the Geometry of Banach Spaces*; [Maurey & Pisier 1976](https://doi.org/10.4064/sm-58-1-45-90), *Séries de variables aléatoires vectorielles indépendantes et propriétés géométriques des espaces de Banach*; [Pisier & Xu 2003](https://doi.org/10.1016/s1874-5849(03)80041-4), *Non-Commutative L-Spaces*


