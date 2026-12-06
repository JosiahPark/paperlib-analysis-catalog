# Fox Wright

Area `PaperLib.Analysis.FoxWright` of DeepMind's PaperLib: 14 modules, 416 public theorems, 67 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CriticalDisk` | 30 | Critical-Disk Convergence, Boundary Sharpness, and Divergence of ${}_p\Psi_q$ |
| `FoxH` | 29 | Single-Channel Fox $H_{1,1}^{1,0}$ Mellin–Barnes Integrals, Analyticity, and Mellin Transform |
| `FoxHContour` | 73 | General Fox $H$-Function Parameter Tuples, Mellin--Barnes Contours, and Transformations |
| `GeneralFoxH` | 29 | General Univariate Fox $H$-Function $H_{p,q}^{m,n}$ |
| `GeneralizedWright` | 19 | Generalized Wright Hypergeometric Function ${}_p\Psi_q$ |
| `Hypergeometric` | 22 | Fox--Wright, Wright--Maitland Bessel, and Hypergeometric Bridges |
| `Laplace` | 26 | Laplace Transforms and Fractional Calculus of Fox–Wright Kernels |
| `MainardiTransforms` | 32 | Integral Transforms, Subordination, and Sine Series of Mainardi's $M$-Wright Function |
| `MeijerG` | 33 | General Univariate Meijer $G$-Function $G_{p,q}^{m,n}$ |
| `MeijerGConvolutions` | 15 | Prudnikov Convolution Identities for Univariate Meijer $G$-Functions |
| `MeijerGIdentities` | 24 | Special-Function Identities for Univariate Meijer $G$-Functions |
| `Residue` | 6 | Residue Telescope and Wright Series Representation for Single-Channel Fox $H_{1,1}^{1,0}$ |
| `Subordination` | 35 | Stable-Beta Subordination Kernels and Schneider Complete Monotonicity |
| `Wright` | 43 | Two-Parameter Wright and Mainardi Special Functions |

### Critical-Disk Convergence, Boundary Sharpness, and Divergence of ${}_p\Psi_q$

`PaperLib.Analysis.FoxWright.CriticalDisk` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FoxWright/CriticalDisk.lean) · 30 public theorems · 9 definitions · 754 lines

Complements `PaperLib.Analysis.FoxWright.GeneralizedWright` with the fine convergence, analyticity, divergence, and symmetry theory of the generalized Wright hypergeometric function $${}_p\Psi_q\!\left[z \,\middle|\, \begin{array}{c}(a_i, \alpha_i)_{1,p}\\ (b_j, \beta_j)_{1,q}\end{array}\right] = \sum_{k=0}^{\infty} \frac{\prod_{i=1}^{p} \Gamma(a_i + \alpha_i k)} {\prod_{j=1}^{q} \Gamma(b_j + \beta_j k)} \frac{z^k}{k!}$$ through its step balance $\Delta = \sum_j \beta_j - \sum_i \alpha_i$, critical convergence radius $\rho = (\prod_i \alpha_i^{-\alpha_i})(\prod_j \beta_j^{\beta_j})$, and parameter excess $\mu = \sum_j b_j - \sum_i a_i + (p - q) / 2$.

**Main declarations**

- `Complex.genWrightTerm`, `Real.genWrightTerm`, `Complex.genWrightDelta`, `Complex.genWrightRadius`, `Complex.genWrightExcess`, `Complex.genWright_eq_tsum_genWrightTerm`, `Real.genWright_eq_tsum_genWrightTerm`, `Complex.ofReal_genWrightTerm`: general term, structural invariants, and termwise real coercion.
- `Complex.genWrightRadius_pos`, `Complex.log_genWrightRadius`, `Complex.genWrightTerm_conj`, `Complex.genWright_conj`, `Complex.genWrightTerm_comp_perm_upper`, `Complex.genWrightTerm_comp_perm_lower`, `Complex.genWright_comp_perm_upper`, `Complex.genWright_comp_perm_lower`: positivity and logarithm of $\rho$, Schwarz reflection, and upper/lower parameter permutation symmetries.
- `Complex.summable_norm_genWrightTerm_of_delta_eq_neg_one`, `Complex.hasSum_genWright_of_delta_eq_neg_one`, `Complex.analyticOnNhd_genWright_ball`, `Complex.summable_norm_genWrightTerm_of_delta_eq_neg_one_le`, `Complex.hasSum_genWright_of_delta_eq_neg_one_le`: critical-disk ($\Delta = -1$, $\|z\| < \rho$) analyticity and boundary-circle ($\|z\| \le \rho$, $\alpha_i, \beta_j > 0$, $\mathrm{Re}\,\mu > 1/2$) absolute convergence.
- `Complex.tendsto_norm_genWrightTerm_atTop_of_delta_lt_neg_one`, `Complex.not_summable_genWrightTerm_of_delta_lt_neg_one`, `Complex.tendsto_norm_genWrightTerm_atTop_of_radius_lt_norm`, `Complex.not_summable_genWrightTerm_of_radius_lt_norm`, `Complex.not_summable_genWrightTerm_boundary_counterexample`: sub-critical and exterior-disk divergence, plus a $(p, q) = (4, 1)$ boundary-circle sharpness witness for $\alpha_i > 0$.

**Literature-linked results**

- *theorem, close match* — Critical-disk absolute convergence, boundary behavior governed by parameter excess, divergence outside the critical disk, and parameter permutation symmetries. (30 declarations; Wright 1935; Wright 1940; Srivastava 2007)

**Sources**: [Gorenflo, Kilbas, Mainardi & Rogosin 2014](https://doi.org/10.1007/978-3-662-43930-2), *Mittag-Leffler Functions, Related Topics and Applications*; [Kilbas, Srivastava & Trujillo 2006](https://doi.org/10.1016/s0304-0208(06)x8001-5), *Theory and Applications of Fractional Differential Equations*; [Wright 1935](https://doi.org/10.1112/jlms/s1-10.40.286), *The Asymptotic Expansion of the Generalized Hypergeometric Function*; [Wright 1940](https://doi.org/10.1112/plms/s2-46.1.389), *The Asymptotic Expansion of the Generalized Hypergeometric Function*; [Srivastava 2007](https://doi.org/10.2298/aadm0701056s), *Some Fox-Wright generalized hypergeometric functions and associated families of convolution operators*


### Single-Channel Fox $H_{1,1}^{1,0}$ Mellin–Barnes Integrals, Analyticity, and Mellin Transform

`PaperLib.Analysis.FoxWright.FoxH` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FoxWright/FoxH.lean) · 29 public theorems · 4 definitions · 827 lines

Flags: 2 formalization caveats

Develops the single-channel Fox $H$-function $$H_{1,1}^{1,0}\!\left(x \,\middle|\, \genfrac{}{}{0pt}{}{(a_1, A_1)}{(b_1, B_1)}\right) = \frac{1}{2\pi i} \int_{c - i\infty}^{c + i\infty} \frac{\Gamma(b_1 + B_1 s)}{\Gamma(a_1 + A_1 s)}\, x^{-s}\,\mathrm{d}s$$ for $a_1, b_1 \in \mathbb{R}$ and $0 < A_1 < B_1$ directly from genuine Mellin–Barnes vertical line integrals (`mellinInv` and `MeasureTheory.holomorphicMellinInv`):

1. **Mellin–Barnes symbol and contour definitions**: `Complex.foxHKernel`, `Complex.foxH1110`, and `Real.foxH1110`, Schwarz reflection symmetry, and affine rescaling to the normalized $(b_1, B_1) = (0, 1)$ channel.
2. **Sectorial Stirling decay, abscissa invariance, analyticity, and forward Mellin transform**: vertical exponential decay $O(\mathrm{e}^{-\theta_0 |t|})$ for every $\theta_0 < \frac{\pi}{2}(B_1 - A_1)$, Cauchy contour invariance across $c > -b_1 / B_1$, principal-branch holomorphy on `Complex.slitPlane ∩ {|arg z| < π(B₁ - A₁)/2}`, real analyticity on $(0, \infty)$, and forward Mellin inversion $\mathcal{M}[H_{1,1}^{1,0}](z) = \Gamma(b_1 + B_1 z) / \Gamma(a_1 + A_1 z)$ on $\mathrm{Re}(z) > -b_1 / B_1$.

**Main declarations**

- `Complex.foxHKernel`, `Complex.foxH1110`, `Real.foxH1110`, `Complex.foxHKernel_conj`, `Complex.mellinInv_foxHKernel_eq_norm`, `Complex.ofReal_foxH1110`: Mellin–Barnes Gamma-ratio symbol, complex and real $H_{1,1}^{1,0}$ contour integrals, Schwarz symmetry, and channel normalization.
- `Complex.verticalIntegrable_foxHKernel`, `Real.foxH1110_eq_mellinInv`, `Complex.analyticOnNhd_foxH1110`, `Complex.analyticOnNhd_foxH1110_sector`, `Complex.analyticOnNhd_foxH1110_slitPlane`, `Real.analyticOnNhd_foxH1110`, `Real.continuousOn_foxH1110`, `Real.measurable_foxH1110`, `Real.hasMellin_foxH1110`, `Real.mellin_foxH1110`: vertical integrability, abscissa invariance on $c > -b_1 / B_1$, sectorial and real analyticity, Borel measurability, and forward Mellin transform.

**Literature-linked results**

- *theorem, close match* — Vertical-strip exponential decay, holomorphy in right-half-plane sectors, positive-axis real-analyticity, and Mellin inversion identities for single-channel Fox H-functions. (29 declarations; Fox 1961; Mainardi & Pagnini 2006)

**Sources**: [Mathai, Saxena & Haubold 2009](https://doi.org/10.1007/978-1-4419-0916-9), *The H-Function*; [Kilbas, Srivastava & Trujillo 2006](https://doi.org/10.1016/s0304-0208(06)x8001-5), *Theory and Applications of Fractional Differential Equations*; [Fox 1961](https://doi.org/10.1090/s0002-9947-1961-0131578-3), *The G and H functions as symmetrical Fourier kernels*; [Mainardi & Pagnini 2006](https://doi.org/10.1016/j.cam.2006.10.014), *The role of the Fox-Wright functions in fractional sub-diffusion of distributed order*


### General Fox $H$-Function Parameter Tuples, Mellin--Barnes Contours, and Transformations

`PaperLib.Analysis.FoxWright.FoxHContour` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FoxWright/FoxHContour.lean) · 73 public theorems · 25 definitions · 1,456 lines

Develops the general multi-parameter Fox $H$-function $$H_{p,q}^{m,n}\!\left(z \,\middle|\, \genfrac{}{}{0pt}{}{(a_i, \alpha_i)_{1 \le i \le p}} {(b_j, \beta_j)_{1 \le j \le q}}\right) = \frac{1}{2\pi i} \int_{\mathcal{L}} \frac{\prod_{j=1}^{m} \Gamma(b_j + \beta_j s) \prod_{i=1}^{n} \Gamma(1 - a_i - \alpha_i s)} {\prod_{j=m+1}^{q} \Gamma(1 - b_j - \beta_j s) \prod_{i=n+1}^{p} \Gamma(a_i + \alpha_i s)} \, z^{-s}\,\mathrm{d}s$$ on canonical Mellin--Barnes contour integrals (`Complex.mellinBarnesContourIntegral`, `Complex.mellinBarnesVertical`, `Complex.mellinBarnesLeftLoop`, `Complex.mellinBarnesRightLoop`):

1. **Parameter tuples, poles, separating strips, and algebraic invariants**: `Complex.FoxHParams` with left/right pole lattices `leftPole`/`rightPole`, `InSeparatingStrip`, `StripNonempty`, `PolesSeparated`, the classical invariants `deltaStar`, `smallDeltaStar`, `aParam`, `ypsilonParam`, `muParam`, `hParam`, and dual/shifted/scaled/single-channel constructors.
2. **Contour definitions, holomorphy, Stirling decay, and strip invariance**: `Complex.generalFoxHKernel`, `Complex.generalFoxHIntegrand`, `Complex.generalFoxHContour`, `Complex.generalFoxHVertical`, `Complex.generalFoxHLeftLoop`, `Complex.generalFoxHRightLoop`, and `Real.generalFoxHVertical`, together with pole-avoidance differentiability, uniform vertical exponential decay $O(\mathrm{e}^{-\theta_0 |t|})$ for $\theta_0 < \frac{\pi}{2} a^*$ inside any separating strip, vertical Mellin--Barnes integrability, and Cauchy abscissa invariance.
3. **Elementary transformation laws and single-channel reduction**: inversion $z \mapsto z^{-1}$ via `FoxHParams.dual`, complex power absorption $z^\sigma H(z)$ via `FoxHParams.shift`, positive power scaling $z \mapsto z^k$ ($k > 0$) via `FoxHParams.scale`, and exact identification of `FoxHParams.of1110` with `Complex.foxH1110` and `Real.foxH1110`.

**Main declarations**

- `Complex.FoxHParams`, `Complex.FoxHParams.leftPole`, `Complex.FoxHParams.rightPole`, `Complex.FoxHParams.IsLeftPole`, `Complex.FoxHParams.IsRightPole`, `Complex.FoxHParams.PolesSeparated`, `Complex.FoxHParams.InSeparatingStrip`, `Complex.FoxHParams.StripNonempty`, `Complex.FoxHParams.exists_inSeparatingStrip`, `Complex.FoxHParams.polesSeparated_of_stripNonempty`: Fox-$H$ parameter data, pole lattices, and separating-strip theory.
- `Complex.FoxHParams.deltaStar`, `Complex.FoxHParams.smallDeltaStar`, `Complex.FoxHParams.aParam`, `Complex.FoxHParams.ypsilonParam`, `Complex.FoxHParams.muParam`, `Complex.FoxHParams.hParam`, `Complex.FoxHParams.dual`, `Complex.FoxHParams.shift`, `Complex.FoxHParams.scale`, `Complex.FoxHParams.of1110`: classical algebraic invariants and parameter transformations.
- `Complex.generalFoxHKernel`, `Complex.generalFoxHIntegrand`, `Complex.generalFoxHContour`, `Complex.generalFoxHVertical`, `Complex.generalFoxHLeftLoop`, `Complex.generalFoxHRightLoop`, `Real.generalFoxHVertical`: general Mellin--Barnes Fox-$H$ kernel and contour integrals.
- `Complex.differentiableAt_generalFoxHKernel`, `Complex.differentiableAt_generalFoxHIntegrand`, `Complex.exists_norm_generalFoxHKernel_le_of_inSeparatingStrip`, `Complex.mellinBarnesIntegrable_generalFoxHVertical_of_aParam_pos`, `Complex.generalFoxHVertical_eq_of_inSeparatingStrip`: holomorphy, uniform Stirling decay, vertical integrability, and Cauchy strip invariance.
- `Complex.generalFoxHVertical_inv`, `Complex.generalFoxHVertical_shift`, `Complex.generalFoxHVertical_scale`, `Complex.generalFoxHVertical_of1110_eq_foxH1110`, `Real.generalFoxHVertical_of1110_eq_foxH1110`: elementary transformations and reduction to $H_{1,1}^{1,0}$.

**Literature-linked results**

- *theorem, close match* — Pole separation criteria, contour deformation equivalences, reciprocal argument duality, power-rescaling identities, and Mellin transform formulas for general Fox H-functions. (73 declarations; Fox 1961; Srivastava 2007)

**Sources**: [Mathai, Saxena & Haubold 2009](https://doi.org/10.1007/978-1-4419-0916-9), *The H-Function*; [Kilbas, Srivastava & Trujillo 2006](https://doi.org/10.1016/s0304-0208(06)x8001-5), *Theory and Applications of Fractional Differential Equations*; [Fox 1961](https://doi.org/10.1090/s0002-9947-1961-0131578-3), *The G and H functions as symmetrical Fourier kernels*; [Srivastava 2007](https://doi.org/10.2298/aadm0701056s), *Some Fox-Wright generalized hypergeometric functions and associated families of convolution operators*


### General Univariate Fox $H$-Function $H_{p,q}^{m,n}$

`PaperLib.Analysis.FoxWright.GeneralFoxH` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FoxWright/GeneralFoxH.lean) · 29 public theorems · 8 definitions · 1,368 lines

Develops the general univariate Fox $H$-function $$H_{p,q}^{m,n}\!\left(z \,\middle|\, \begin{smallmatrix}(a_1,\alpha_1),\dots,(a_p,\alpha_p)\\ (b_1,\beta_1),\dots,(b_q,\beta_q)\end{smallmatrix}\right) = \frac{1}{2\pi i} \int_{c - i\infty}^{c + i\infty} \frac{\prod_{j=1}^m \Gamma(b_j + \beta_j s)\prod_{i=1}^n \Gamma(1 - a_i - \alpha_i s)} {\prod_{j=m+1}^q \Gamma(1 - b_j - \beta_j s)\prod_{i=n+1}^p \Gamma(a_i + \alpha_i s)} \, z^{-s}\,\mathrm{d}s$$ from genuine Mellin–Barnes vertical line integrals (`mellinInv` and `MeasureTheory.holomorphicMellinInv`) in the sectorially convergent regime $\Delta^* = \sum_{j=1}^m \beta_j + \sum_{i=1}^n \alpha_i - \sum_{j=m+1}^q \beta_j - \sum_{i=n+1}^p \alpha_i > 0$ with straight-line pole separation:

1. **Mellin–Barnes symbol, strip predicates, and contour definitions**: `Complex.foxHKernelGen`, `Complex.foxHDeltaStar`, `Complex.InFoxHStrip`, `Complex.SeparatesFoxHPoles`, `Complex.foxHAbscissa`, `Complex.FoxHValid`, `Complex.sectorialFoxH`, and `Real.sectorialFoxH`, together with Schwarz reflection symmetry, consistency with `Complex.foxH1110` / `Real.foxH1110`, and `Real`/`ℂ` coercion compatibility.
2. **Stirling vertical decay, abscissa invariance, analyticity, and forward Mellin transform**: holomorphy of `Complex.foxHKernelGen` on `{s : ℂ | InFoxHStrip ... s.re}`, uniform vertical exponential decay $O(\mathrm{e}^{-\theta_0 |t|})$ for every $\theta_0 < \frac{\pi}{2}\Delta^*$ on compact sub-intervals of the open convergence strip, Cauchy contour invariance across `InFoxHStrip`, power-law bounds `|Real.sectorialFoxH ... x| ≤ C * x ^ (-c)`, principal-branch holomorphy on `Complex.slitPlane ∩ {|arg z| < π Δ* / 2}`, real analyticity on `(0, ∞)`, Borel measurability, and forward Mellin inversion `Real.hasMellin_sectorialFoxH`.

**Main declarations**

- `Complex.foxHKernelGen`, `Complex.foxHDeltaStar`, `Complex.InFoxHStrip`, `Complex.SeparatesFoxHPoles`, `Complex.foxHAbscissa`, `Complex.FoxHValid`, `Complex.sectorialFoxH`, `Real.sectorialFoxH`, `Complex.foxHKernelGen_1011_eq_foxHKernel`, `Complex.sectorialFoxH_1011_eq_foxH1110`, `Real.sectorialFoxH_1011_eq_foxH1110`, `Complex.foxHKernelGen_conj`, `Complex.ofReal_sectorialFoxH`.
- `Complex.differentiableOn_foxHKernelGen`, `Complex.analyticOnNhd_foxHKernelGen`, `Complex.exists_norm_foxHKernelGen_le_exp`, `Complex.verticalIntegrable_foxHKernelGen`, `Real.sectorialFoxH_eq_mellinInv`, `Real.norm_sectorialFoxH_le_rpow`, `Complex.analyticOnNhd_sectorialFoxH_sector`, `Complex.analyticOnNhd_sectorialFoxH_slitPlane`, `Complex.analyticOnNhd_sectorialFoxH`, `Real.analyticOnNhd_sectorialFoxH`, `Real.continuousOn_sectorialFoxH`, `Real.measurable_sectorialFoxH`, `Real.hasMellin_sectorialFoxH`, `Real.mellin_sectorialFoxH`.

**Literature-linked results**

- *theorem, close match* — Strip nonemptiness under pole separation, Stirling vertical-line integrability, abscissa independence by Cauchy's theorem, and reduction to single-channel Fox H-functions. (29 declarations; Fox 1961; Srivastava 2007)

**Sources**: [Mathai, Saxena & Haubold 2009](https://doi.org/10.1007/978-1-4419-0916-9), *The H-Function*; [Kilbas, Srivastava & Trujillo 2006](https://doi.org/10.1016/s0304-0208(06)x8001-5), *Theory and Applications of Fractional Differential Equations*; [Fox 1961](https://doi.org/10.1090/s0002-9947-1961-0131578-3), *The G and H functions as symmetrical Fourier kernels*; [Srivastava 2007](https://doi.org/10.2298/aadm0701056s), *Some Fox-Wright generalized hypergeometric functions and associated families of convolution operators*


### Generalized Wright Hypergeometric Function ${}_p\Psi_q$

`PaperLib.Analysis.FoxWright.GeneralizedWright` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FoxWright/GeneralizedWright.lean) · 19 public theorems · 2 definitions · 792 lines

Develops the generalized Wright hypergeometric function $${}_p\Psi_q\!\left[z \,\middle|\, \begin{array}{c}(a_i, \alpha_i)_{1,p}\\ (b_j, \beta_j)_{1,q}\end{array}\right] = \sum_{k=0}^{\infty} \frac{\prod_{i=1}^{p} \Gamma(a_i + \alpha_i k)} {\prod_{j=1}^{q} \Gamma(b_j + \beta_j k)} \frac{z^k}{k!}$$ on $\mathbb{C}$ and $\mathbb{R}$: origin evaluation, real-to-complex coercion compatibility, reductions to the two-parameter Wright function $W_{\lambda, \mu}$, the three-parameter Prabhakar function $E_{\alpha, \beta}^\gamma$, and the two-parameter Mittag-Leffler function $E_{\alpha, \beta}$, as well as absolute convergence and entire holomorphy on $\mathbb{C}$ (and $C^\infty$ real analyticity on $\mathbb{R}$) under the Wright--Kilbas--Saigo--Trujillo balance condition $\sum_{j=1}^{q} \beta_j - \sum_{i=1}^{p} \alpha_i > -1$ for $\alpha_i \ge 0$.

**Main declarations**

- `Complex.genWright`, `Real.genWright`, `Complex.genWright_def`, `Real.genWright_def`, `Complex.ofReal_genWright`, `Complex.genWright_zero`, `Real.genWright_zero`: complex and real generalized Wright functions, coercion bridge, and origin evaluations.
- `Complex.genWright_zero_one_eq_wright`, `Real.genWright_zero_one_eq_wright`, `Complex.genWright_one_one_eq_mul_prabhakar`, `Real.genWright_one_one_eq_mul_prabhakar`, `Complex.genWright_one_one_one_eq_mittagLeffler`, `Real.genWright_one_one_one_eq_mittagLeffler`: reductions to `Wright`, `Prabhakar`, and `MittagLeffler`.
- `Complex.summable_norm_genWright_term`, `Complex.hasSum_genWright`, `Complex.analyticOnNhd_genWright`, `Complex.differentiable_genWright`, `Real.summable_norm_genWright_term`, `Real.hasSum_genWright`, `Real.analyticOnNhd_genWright`, `Real.contDiff_genWright`: global absolute convergence, entire holomorphy on $\mathbb{C}$, and real analyticity and $C^\infty$-smoothness on $\mathbb{R}$ when $\sum_{j=1}^{q} \beta_j - \sum_{i=1}^{p} \alpha_i > -1$ and $\alpha_i \ge 0$.

**Literature-linked results**

- *theorem, close match* — Entireness in positive-sum slope regimes, termwise complex and real differentiation shifts, and specializations to Mittag-Leffler and Prabhakar functions. (19 declarations; Wright 1935; Srivastava 2007)

**Sources**: [Gorenflo, Kilbas, Mainardi & Rogosin 2014](https://doi.org/10.1007/978-3-662-43930-2), *Mittag-Leffler Functions, Related Topics and Applications*; [Kilbas, Srivastava & Trujillo 2006](https://doi.org/10.1016/s0304-0208(06)x8001-5), *Theory and Applications of Fractional Differential Equations*; [Wright 1935](https://doi.org/10.1112/jlms/s1-10.40.286), *The Asymptotic Expansion of the Generalized Hypergeometric Function*; [Srivastava 2007](https://doi.org/10.2298/aadm0701056s), *Some Fox-Wright generalized hypergeometric functions and associated families of convolution operators*


### Fox--Wright, Wright--Maitland Bessel, and Hypergeometric Bridges

`PaperLib.Analysis.FoxWright.Hypergeometric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FoxWright/Hypergeometric.lean) · 22 public theorems · 2 definitions · 281 lines

Establishes exact bridges linking `Complex.genWright` (`GeneralizedWright`), `Complex.foxWright` (`IncompleteWright`), `Complex.wright` / `Real.wright` (`Wright`), the Wright--Maitland generalized Bessel function $J_\nu^\mu(z)$, classical Bessel functions `Complex.besselJ` and `Real.besselJ`, `Hypergeometric.generalized` (${}_p F_q$), and Gauss's ordinary hypergeometric function `₂F₁` via rising-Pochhammer duplication.

**Main declarations**

- `Complex.genWright_eq_foxWright`: equivalence between `GeneralizedWright.Complex.genWright` and `IncompleteWright.Complex.foxWright`.
- `Complex.wrightBessel`, `Real.wrightBessel`, `Complex.wrightBessel_def`, `Real.wrightBessel_def`, `Complex.ofReal_wrightBessel`, `Complex.wrightBessel_eq_wright`, `Real.wrightBessel_eq_wright`, `Complex.wrightBessel_eq_genWright`, `Real.wrightBessel_eq_genWright`, `Complex.wrightBessel_zero`, `Real.wrightBessel_zero`, `Complex.summable_norm_wrightBessel_term`, `Complex.hasSum_wrightBessel`, `Complex.analyticOnNhd_wrightBessel_univ`, `Complex.differentiable_wrightBessel`, `Complex.besselJ_eq_cpow_mul_wrightBessel`, `Real.besselJ_eq_rpow_mul_wrightBessel`: the complex and real Wright--Maitland generalized Bessel functions, entirety for $\mu > -1$, and Bessel $J_\nu$ specializations.
- `Complex.genWrightTerm_ones_eq_generalizedCoeff`, `Complex.genWright_ones_eq_generalized`, `Complex.ascPochhammer_eval_two_mul`, `Complex.genWright_two_one_eq_ordinaryHypergeometric`, `Complex.genWright_two_half_eq_ordinaryHypergeometric`, `Complex.genWright_two_three_halves_eq_ordinaryHypergeometric`: generalized hypergeometric ${}_p F_q$ reduction and Legendre-duplication ${}_1\Psi_1 \to {}_2 F_1$ bridges.

**Literature-linked results**

- *theorem, close match* — Exact bridges connecting generalized Fox-Wright functions, two-parameter Wright functions, Wright-Maitland Bessel functions, classical Bessel functions, and generalized hypergeometric series. (22 declarations; Wright 1935; Wright 1935; Srivastava 2007)

**Sources**: [Gorenflo, Kilbas, Mainardi & Rogosin 2014](https://doi.org/10.1007/978-3-662-43930-2), *Mittag-Leffler Functions, Related Topics and Applications*; [Olver 1974](https://doi.org/10.1016/c2013-0-11254-8), *Asymptotics and Special Functions*; [Wright 1935](https://doi.org/10.1112/plms/s2-38.1.257), *The Asymptotic Expansion of the Generalized Bessel Function*; [Wright 1935](https://doi.org/10.1112/jlms/s1-10.40.286), *The Asymptotic Expansion of the Generalized Hypergeometric Function*; [Srivastava 2007](https://doi.org/10.2298/aadm0701056s), *Some Fox-Wright generalized hypergeometric functions and associated families of convolution operators*


### Laplace Transforms and Fractional Calculus of Fox–Wright Kernels

`PaperLib.Analysis.FoxWright.Laplace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FoxWright/Laplace.lean) · 26 public theorems · 1 definitions · 1,323 lines

Flags: 1 formalization caveat

Develops the causal inverse-Laplace Fox–Wright kernel $$f_{\nu, \beta}(t; a) = t^{-(\nu + 1)} W_{-\beta, -\nu}(-a t^{-\beta}) \quad (t > 0),$$ its identification with $H_{1,1}^{1,0}$, small-time super-polynomial decay at $0^+$, global continuity on $\mathbb{R}$, exact partial derivatives in $t$ and $a$ (solving the 1D diffusion equation $\partial_t f_{\nu, 1/2} = \partial_a^2 f_{\nu, 1/2}$), complex Mellin transform, unilateral Laplace transform $\mathcal{L}[f_{\nu, \beta}(\cdot; a)](s) = s^\nu \mathrm{e}^{-a s^\beta}$, closed forms and Laplace transforms for $\mathrm{erfc}$ at $\beta = 1/2$, Riemann–Liouville fractional integral/derivative shifts, and large-time heavy-tail asymptotics at $\nu = 0$.

**Main declarations**

- `Real.wrightInvLaplace`, `Real.wrightInvLaplace_def`, `Real.wrightInvLaplace_of_pos`, `Real.wrightInvLaplace_of_nonpos`, `Real.wrightInvLaplace_eq_foxH1110`, `Real.wrightInvLaplace_zero_arg`
- `Real.continuousOn_wrightInvLaplace`, `Real.isBigO_wrightInvLaplace_atTop`, `Real.wrightInvLaplace_bound_zero`, `Real.tendsto_wrightInvLaplace_nhdsGT_zero`, `Real.continuous_wrightInvLaplace`
- `Real.hasDerivAt_wrightInvLaplace_t`, `Real.hasDerivAt_wrightInvLaplace_a`, `Real.hasDerivAt_two_a_wrightInvLaplace_half`
- `Real.hasMellin_wrightInvLaplace`, `Real.integrableOn_exp_neg_mul_wrightInvLaplace`, `Real.integral_exp_neg_mul_wrightInvLaplace`
- `Real.wrightInvLaplace_neg_half_half`, `Real.wrightInvLaplace_zero_half`, `Real.wrightInvLaplace_neg_one_half`, `Real.integral_exp_neg_mul_erfc_div_sqrt`, `Real.integral_exp_neg_mul_exp_mul_erfc_sqrt`, `Real.riemannLiouvilleIntegral_wrightInvLaplace`, `Real.riemannLiouvilleDeriv_wrightInvLaplace`, `Real.tendsto_rpow_mul_wrightInvLaplace_zero`, `Real.neg_div_gamma_neg_eq`, `Real.wrightInvLaplace_zero_half_one_one`

**Literature-linked results**

- *theorem, close match* — Identification with single-channel Fox H-functions, super-polynomial vanishing at zero, unilateral Laplace transforms to Mittag-Leffler functions, and Riemann-Liouville action. (26 declarations; Mainardi 1996; Mainardi & Pagnini 2006)

**Sources**: [Gorenflo, Kilbas, Mainardi & Rogosin 2014](https://doi.org/10.1007/978-3-662-43930-2), *Mittag-Leffler Functions, Related Topics and Applications*; [Kilbas, Srivastava & Trujillo 2006](https://doi.org/10.1016/s0304-0208(06)x8001-5), *Theory and Applications of Fractional Differential Equations*; [Mainardi 1996](https://doi.org/10.1016/0960-0779(95)00125-5), *Fractional relaxation-oscillation and fractional diffusion-wave phenomena*; [Mainardi & Pagnini 2006](https://doi.org/10.1016/j.cam.2006.10.014), *The role of the Fox-Wright functions in fractional sub-diffusion of distributed order*


### Integral Transforms, Subordination, and Sine Series of Mainardi's $M$-Wright Function

`PaperLib.Analysis.FoxWright.MainardiTransforms` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FoxWright/MainardiTransforms.lean) · 32 public theorems · 0 definitions · 892 lines

Establishes the analytic and probabilistic transform theory of Mainardi's auxiliary function `Real.mainardi` ($M_\nu(x) = W_{-\nu, 1 - \nu}(-x)$ for $0 \le \nu < 1$):

1. **Subordination identification and positivity**: `Real.mainardi_eq_wrightSubordKernel` identifies $M_\nu(x) = K_{\nu, 1 - \nu}(x)$ on $(0, \infty)$ for $0 < \nu < 1$ via Mellin vertical-line uniqueness (`MeasureTheory.eqOn_Ioi_of_mellin_vertical_eq`) at $\sigma = 1/2$, yielding strict positivity on $[0, \infty)$ (`Real.mainardi_pos`) and nonnegativity for $0 \le \nu < 1$ (`Real.mainardi_nonneg`).
2. **Real-power moments and normalization**: `Real.integrableOn_rpow_mul_mainardi`, `Real.integral_rpow_mul_mainardi` ($\int_0^\infty x^\delta M_\nu(x)\,\mathrm{d}x = \Gamma(\delta + 1) / \Gamma(\nu \delta + 1)$ for $\delta > -1$), unit half-line mass (`Real.integral_mainardi_Ioi`), and bilateral symmetric PDF mass `2` (`Real.integral_mainardi_abs`).
3. **Mellin, Laplace, and Fourier transforms**: `Real.hasMellin_mainardi`, `Real.mellin_mainardi` (and $\nu = 0$ specializations), `Real.integral_exp_neg_mul_mainardi`, `LaplaceTransform.realLaplaceTransform_mainardi` ($E_\nu(-s)$ for $s \ge 0$), `Real.integral_cos_mul_mainardi` ($E_{2\nu}(-k^2)$), `Real.fourierIntegral_mainardi_abs`, and `Real.fourier_mainardi_abs`.
4. **Euler-reflection sine series and stable-subordinator density laws**: `Real.mainardi_eq_tsum_sin`, `Real.mainardi_eq_tsum_sin_real`, `ProbabilityTheory.stableSubDensity_eq_mainardi` ($g_\nu(t) = \nu t^{-\nu - 1} M_\nu(t^{-\nu})$), `LaplaceTransform.realLaplaceTransform_inv_rpow_mul_mainardi` ($\mathrm{e}^{-s^\nu}$), and `LaplaceTransform.realLaplaceTransform_inv_rpow_mul_mainardi_div` ($\mathrm{e}^{-s^\nu} / s^{1 - \nu}$ via parametric differentiation under the integral sign).

**Main declarations**

- `Real.mainardi_eq_wrightSubordKernel`, `Real.mainardi_pos`, `Real.mainardi_nonneg`
- `Real.integrableOn_rpow_mul_mainardi`, `Real.integral_rpow_mul_mainardi`, `Real.integrableOn_mainardi`, `Real.integrable_mainardi_abs`, `Real.integral_mainardi_Ioi`, `Real.integral_mainardi_abs`
- `Real.hasMellin_mainardi`, `Real.mellin_mainardi`, `Real.hasMellin_mainardi_zero`, `Real.mellin_mainardi_zero`
- `Real.integrableOn_exp_neg_mul_mainardi`, `Real.integral_exp_neg_mul_mainardi`, `Real.integrableOn_exp_neg_mul_mainardi_zero`, `Real.integral_exp_neg_mul_mainardi_zero`
- `Real.integrableOn_cos_mul_mainardi`, `Real.integral_cos_mul_mainardi`, `Real.fourierIntegral_mainardi_abs`, `Real.fourier_mainardi_abs`
- `Real.mainardi_eq_tsum_sin`, `Real.mainardi_eq_tsum_sin_real`
- `ProbabilityTheory.stableSubDensity_eq_mainardi`
- `LaplaceTransform.realLaplaceTransform_mainardi`, `LaplaceTransform.realLaplaceTransform_mainardi_zero`, `LaplaceTransform.integrableOn_inv_rpow_mul_mainardi`, `LaplaceTransform.realLaplaceTransform_inv_rpow_mul_mainardi`, `LaplaceTransform.integrableOn_inv_rpow_mul_mainardi_div`, `LaplaceTransform.realLaplaceTransform_inv_rpow_mul_mainardi_div`
- `Real.mainardi_one_third_pos_witness`
- `LaplaceTransform.realLaplaceTransform_mainardi_half_witness`

**Literature-linked results**

- *theorem, close match* — Strict positivity, Laplace transform to single-parameter Mittag-Leffler functions, Mellin moments, probability-density normalization, and sine/cosine transform formulas for Mainardi's function. (32 declarations; Mainardi 1996; Mainardi & Pagnini 2006)

**Sources**: [Gorenflo, Kilbas, Mainardi & Rogosin 2014](https://doi.org/10.1007/978-3-662-43930-2), *Mittag-Leffler Functions, Related Topics and Applications*; [Meerschaert & Sikorskii 2011](https://doi.org/10.1515/9783110258165), *Stochastic Models for Fractional Calculus*; [Mainardi 1996](https://doi.org/10.1016/0960-0779(95)00125-5), *Fractional relaxation-oscillation and fractional diffusion-wave phenomena*; [Mainardi & Pagnini 2006](https://doi.org/10.1016/j.cam.2006.10.014), *The role of the Fox-Wright functions in fractional sub-diffusion of distributed order*


### General Univariate Meijer $G$-Function $G_{p,q}^{m,n}$

`PaperLib.Analysis.FoxWright.MeijerG` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FoxWright/MeijerG.lean) · 33 public theorems · 8 definitions · 687 lines

Develops the general univariate Meijer $G$-function $$G_{p,q}^{m,n}\!\left(z \,\middle|\, \begin{smallmatrix}a_1,\dots,a_p\\ b_1,\dots,b_q\end{smallmatrix}\right) = H_{p,q}^{m,n}\!\left(z \,\middle|\, \begin{smallmatrix}(a_1,1),\dots,(a_p,1)\\ (b_1,1),\dots,(b_q,1)\end{smallmatrix}\right) = \frac{1}{2\pi i} \int_{c - i\infty}^{c + i\infty} \frac{\prod_{j=1}^m \Gamma(b_j + s)\prod_{i=1}^n \Gamma(1 - a_i - s)} {\prod_{j=m+1}^q \Gamma(1 - b_j - s)\prod_{i=n+1}^p \Gamma(a_i + s)} \, z^{-s}\,\mathrm{d}s$$ by specialization of `PaperLib.Analysis.FoxWright.GeneralFoxH` to unit scaling parameters $\alpha_i = \beta_j = 1$, together with complex analyticity of general Mellin transforms across open vertical convergence strips and an analytic Mellin-strip uniqueness principle for `Real.sectorialMeijerG`:

1. **Meijer-$G$ kernel, strip predicates, and contour definitions**: `Complex.meijerGKernelReal`, `Complex.meijerGDeltaStar`, `Complex.InMeijerGStrip`, `Complex.SeparatesMeijerGPoles`, `Complex.meijerGAbscissa`, `Complex.MeijerGValid`, `Complex.sectorialMeijerG`, and `Real.sectorialMeijerG`, together with unit-scaling reductions to `Complex.sectorialFoxH` and `Real.sectorialFoxH`.
2. **Analyticity, vertical integrability, abscissa invariance, and Mellin transform**: Schwarz reflection symmetry, holomorphy of `Complex.meijerGKernelReal` on `{s : ℂ | InMeijerGStrip ... s.re}`, vertical integrability, Cauchy contour invariance, power-law bounds, sectorial holomorphy on `Complex.slitPlane ∩ {|arg z| < π Δ* / 2}`, real analyticity and continuity on `(0, ∞)`, Borel measurability, and forward Mellin inversion `Real.hasMellin_sectorialMeijerG`.
3. **Strip analyticity and Mellin-moment uniqueness on `(0, ∞)`**: `MeasureTheory.analyticOnNhd_mellin_of_mellinConvergent` proves complex analyticity of `mellin f` on `{s : ℂ | a < s.re ∧ s.re < b}` purely from `MellinConvergent f a` and `MellinConvergent f b`, yielding `Real.sectorialMeijerG_eqOn_Ioi_of_mellin_eqOn_Ioo`: any continuous function on `(0, ∞)` matching `Complex.meijerGKernelReal` on a nontrivial real interval inside the convergence strip agrees pointwise with `Real.sectorialMeijerG` on all of `(0, ∞)`.

**Main declarations**

- `Complex.meijerGKernelReal`, `Complex.meijerGDeltaStar`, `Complex.InMeijerGStrip`, `Complex.SeparatesMeijerGPoles`, `Complex.meijerGAbscissa`, `Complex.MeijerGValid`, `Complex.sectorialMeijerG`, `Real.sectorialMeijerG`, `Complex.sectorialMeijerG_eq_sectorialFoxH`, `Real.sectorialMeijerG_eq_sectorialFoxH`, `Complex.meijerGKernelReal_conj`, `Complex.ofReal_sectorialMeijerG`.
- `Complex.differentiableOn_meijerGKernelReal`, `Complex.analyticOnNhd_meijerGKernelReal`, `Complex.verticalIntegrable_meijerGKernelReal`, `Real.sectorialMeijerG_eq_mellinInv`, `Real.norm_sectorialMeijerG_le_rpow`, `Complex.analyticOnNhd_sectorialMeijerG_sector`, `Complex.analyticOnNhd_sectorialMeijerG_slitPlane`, `Complex.analyticOnNhd_sectorialMeijerG`, `Real.analyticOnNhd_sectorialMeijerG`, `Real.continuousOn_sectorialMeijerG`, `Real.measurable_sectorialMeijerG`, `Real.hasMellin_sectorialMeijerG`, `Real.mellin_sectorialMeijerG`.
- `MeasureTheory.analyticOnNhd_mellin_of_mellinConvergent`, `Real.sectorialMeijerG_eqOn_Ioi_of_mellin_eqOn_Ioo`.

**Literature-linked results**

- *theorem, close match* — Vertical-line decay, contour abscissa invariance, holomorphic sectorial continuation, reciprocal inversion, and reductions to elementary and Bessel functions. (33 declarations; Fox 1961; Srivastava 2007)

**Sources**: [Mathai, Saxena & Haubold 2009](https://doi.org/10.1007/978-1-4419-0916-9), *The H-Function*; [Olver 1974](https://doi.org/10.1016/c2013-0-11254-8), *Asymptotics and Special Functions*; [Fox 1961](https://doi.org/10.1090/s0002-9947-1961-0131578-3), *The G and H functions as symmetrical Fourier kernels*; [Srivastava 2007](https://doi.org/10.2298/aadm0701056s), *Some Fox-Wright generalized hypergeometric functions and associated families of convolution operators*


### Prudnikov Convolution Identities for Univariate Meijer $G$-Functions

`PaperLib.Analysis.FoxWright.MeijerGConvolutions` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FoxWright/MeijerGConvolutions.lean) · 15 public theorems · 0 definitions · 942 lines

Establishes Prudnikov Vol. 3 Eq. (2.25.1.1) Mellin-convolution evaluations, positivity, nonnegativity, monotonicity, small-argument limits, and global upper bounds for the Meijer $G$-functions $G_{1,3}^{3,1}$ and $G_{2,4}^{3,2}$:

1. **$G_{1,3}^{3,1}$ Mellin convolution (Prudnikov Vol. 3 Eq. (2.25.1.1))**: `Complex.meijerGValid_one_three_three_one`, `Complex.inMeijerGStrip_one_three_three_one_iff`, `Real.sectorialMeijerG_one_three_three_one_eq_integral`, `Real.integral_one_add_rpow_mul_sectorialMeijerG_zero_two_two_zero`, `Real.sectorialMeijerG_one_three_three_one_pos`, `Real.sectorialMeijerG_one_three_three_one_nonneg`.
2. **$G_{2,4}^{3,2}$ Mellin convolution (Prudnikov Vol. 3 Eq. (2.25.1.1))**: `Complex.meijerGValid_two_four_three_two`, `Complex.inMeijerGStrip_two_four_three_two_iff`, `Real.sectorialMeijerG_two_four_three_two_eq_integral`, `Real.integral_one_add_rpow_mul_sectorialMeijerG_one_three_two_one`, `Real.sectorialMeijerG_two_four_three_two_pos`, `Real.sectorialMeijerG_two_four_three_two_nonneg`, `Real.antitoneOn_sectorialMeijerG_two_four_three_two`, `Real.tendsto_sectorialMeijerG_two_four_three_two_nhdsGT_zero`, `Real.sectorialMeijerG_two_four_three_two_le`.

**Main declarations**

- `Complex.meijerGValid_one_three_three_one`, `Complex.inMeijerGStrip_one_three_three_one_iff`, `Real.sectorialMeijerG_one_three_three_one_eq_integral`, `Real.integral_one_add_rpow_mul_sectorialMeijerG_zero_two_two_zero`, `Real.sectorialMeijerG_one_three_three_one_pos`, `Real.sectorialMeijerG_one_three_three_one_nonneg`.
- `Complex.meijerGValid_two_four_three_two`, `Complex.inMeijerGStrip_two_four_three_two_iff`, `Real.sectorialMeijerG_two_four_three_two_eq_integral`, `Real.integral_one_add_rpow_mul_sectorialMeijerG_one_three_two_one`, `Real.sectorialMeijerG_two_four_three_two_pos`, `Real.sectorialMeijerG_two_four_three_two_nonneg`, `Real.antitoneOn_sectorialMeijerG_two_four_three_two`, `Real.tendsto_sectorialMeijerG_two_four_three_two_nhdsGT_zero`, `Real.sectorialMeijerG_two_four_three_two_le`.

**Literature-linked results**

- *theorem, close match* — Mellin-convolution evaluations, positivity, monotonicity, small-argument limits, and global upper bounds for specialized univariate Meijer G-functions. (15 declarations; Fox 1961; Butzer, Kilbas & Trujillo 2002)

**Sources**: [Mathai, Saxena & Haubold 2009](https://doi.org/10.1007/978-1-4419-0916-9), *The H-Function*; [Kilbas, Srivastava & Trujillo 2006](https://doi.org/10.1016/s0304-0208(06)x8001-5), *Theory and Applications of Fractional Differential Equations*; [Fox 1961](https://doi.org/10.1090/s0002-9947-1961-0131578-3), *The G and H functions as symmetrical Fourier kernels*; [Butzer, Kilbas & Trujillo 2002](https://doi.org/10.1016/s0022-247x(02)00066-5), *Mellin transform analysis and integration by parts for Hadamard-type fractional integrals*


### Special-Function Identities for Univariate Meijer $G$-Functions

`PaperLib.Analysis.FoxWright.MeijerGIdentities` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FoxWright/MeijerGIdentities.lean) · 24 public theorems · 0 definitions · 934 lines

Establishes classical closed-form reductions and Prudnikov's incomplete Mellin–Barnes integral identity for the univariate `Real.sectorialMeijerG` functions from `PaperLib.Analysis.FoxWright.MeijerG`:

1. **$G_{0,2}^{2,0}$ and modified Bessel $K$ (Gradshteyn–Ryzhik Eq. (9.34.3))**: `Real.sectorialMeijerG_zero_two_two_zero_eq_besselK`, positivity, nonnegativity, small-argument limit $\Gamma(\nu)$, antitonicity, and global upper bound $\le \Gamma(\nu)$.
2. **$G_{1,1}^{1,1}$, Fox $H_{1,1}^{1,1}$, and rational powers (Prudnikov Vol. 3 Ch. 8.4 & Eq. (8.3.2.21))**: `Real.sectorialMeijerG_one_one_one_one_eq_Gamma_mul_one_add_rpow_neg`, `Real.sectorialFoxH_one_one_one_one_eq_sectorialMeijerG`, `Real.one_add_rpow_neg_eq_sectorialMeijerG`, and `Real.one_add_rpow_neg_eq_sectorialFoxH`.
3. **$G_{1,3}^{2,1}$ incomplete Mellin–Barnes transform (Prudnikov Vol. 3 Eq. (1.16.4.1))**: `Real.sectorialMeijerG_one_three_two_one_eq_integral`, `Real.integral_Ioc_rpow_mul_sectorialMeijerG_zero_two_two_zero`, `Real.integral_Icc_rpow_mul_sectorialMeijerG_zero_two_two_zero`, positivity, nonnegativity, antitonicity, small-argument limit $\Gamma(\nu)/\alpha$, and global upper bound $\le \Gamma(\nu)/\alpha$.

**Main declarations**

- `Complex.meijerGValid_zero_two_two_zero`, `Complex.inMeijerGStrip_zero_two_two_zero_iff`, `Real.sectorialMeijerG_zero_two_two_zero_eq_besselK`, `Real.sectorialMeijerG_zero_two_two_zero_pos`, `Real.sectorialMeijerG_zero_two_two_zero_nonneg`, `Real.tendsto_sectorialMeijerG_zero_two_two_zero_nhdsGT_zero`, `Real.antitoneOn_sectorialMeijerG_zero_two_two_zero`, `Real.sectorialMeijerG_zero_two_two_zero_le_Gamma`.
- `Complex.meijerGValid_one_one_one_one`, `Complex.inMeijerGStrip_one_one_one_one_iff`, `Real.sectorialMeijerG_one_one_one_one_eq_Gamma_mul_one_add_rpow_neg`, `Real.sectorialFoxH_one_one_one_one_eq_sectorialMeijerG`, `Real.one_add_rpow_neg_eq_sectorialMeijerG`, `Real.one_add_rpow_neg_eq_sectorialFoxH`.
- `Complex.meijerGValid_one_three_two_one`, `Complex.inMeijerGStrip_one_three_two_one_iff`, `Real.sectorialMeijerG_one_three_two_one_eq_integral`, `Real.integral_Ioc_rpow_mul_sectorialMeijerG_zero_two_two_zero`, `Real.integral_Icc_rpow_mul_sectorialMeijerG_zero_two_two_zero`, `Real.sectorialMeijerG_one_three_two_one_pos`, `Real.sectorialMeijerG_one_three_two_one_nonneg`, `Real.antitoneOn_sectorialMeijerG_one_three_two_one`, `Real.tendsto_sectorialMeijerG_one_three_two_one_nhdsGT_zero`, `Real.sectorialMeijerG_one_three_two_one_le`.

**Literature-linked results**

- *theorem, close match* — Closed-form identifications of sectorial Meijer G-functions with modified Bessel functions, exponential/power kernels, and incomplete Mellin-Barnes integrals. (24 declarations; Fox 1961; Wright 1935)

**Sources**: [Mathai, Saxena & Haubold 2009](https://doi.org/10.1007/978-1-4419-0916-9), *The H-Function*; [Olver 1974](https://doi.org/10.1016/c2013-0-11254-8), *Asymptotics and Special Functions*; [Fox 1961](https://doi.org/10.1090/s0002-9947-1961-0131578-3), *The G and H functions as symmetrical Fourier kernels*; [Wright 1935](https://doi.org/10.1112/plms/s2-38.1.257), *The Asymptotic Expansion of the Generalized Bessel Function*


### Residue Telescope and Wright Series Representation for Single-Channel Fox $H_{1,1}^{1,0}$

`PaperLib.Analysis.FoxWright.Residue` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FoxWright/Residue.lean) · 6 public theorems · 1 definitions · 1,069 lines

Establishes the residue-series reduction of the Mellin–Barnes single-channel Fox $H$-function `Real.foxH1110` (defined in `PaperLib.Analysis.FoxWright.FoxH`) to the two-parameter Wright function `Real.wright` and Mainardi kernel `Real.mainardi`:

1. **Simple-pole residue shift**: `dslope` holomorphicity and rectangular Cauchy–Goursat contour shifting across each negative-integer pole $s = -k$ ($k \in \mathbb{N}$) of $\Gamma(s)$ in the normalized $(b_1, B_1) = (0, 1)$ channel.
2. **Shifted vertical-line vanishing**: Euler reflection and uniform sectorial Stirling decay showing that the residual vertical integral along $\mathrm{Re}(s) = -N - 1/2$ vanishes as $N \to \infty$.
3. **Wright series representation and specializations**: `Real.foxH1110_eq_wright`, `Real.foxH1110_eq_tsum`, `Real.foxH1110_unit_lower`, `Real.foxH1110_inv_lower`, `Real.foxH1110_mainardi`, and the Gaussian witness `Real.foxH1110_one_half_zero_one`.

**Main declarations**

- `Real.foxH1110_eq_wright`, `Real.foxH1110_eq_tsum`: exact Wright-function and infinite-series representations of `Real.foxH1110` for $0 < A_1 < B_1$ and $x > 0$.
- `Real.foxH1110_unit_lower`, `Real.foxH1110_inv_lower`, `Real.foxH1110_mainardi`: unit-lower, generalized-gamma, and Mainardi specializations.
- `Real.foxH1110_one_half_zero_one`: explicit evaluation $H_{1,1}^{1,0}(x \mid (1/2, 1/2); (0, 1)) = \pi^{-1/2} \mathrm{e}^{-x^2 / 4}$ for $x > 0$.

**Literature-linked results**

- *theorem, close match* — Left-pole Cauchy residue summation reducing single-channel Fox H-functions to two-parameter Wright and Mainardi power series. (6 declarations; Fox 1961; Mainardi & Pagnini 2006)

**Sources**: [Mathai, Saxena & Haubold 2009](https://doi.org/10.1007/978-1-4419-0916-9), *The H-Function*; [Gorenflo, Kilbas, Mainardi & Rogosin 2014](https://doi.org/10.1007/978-3-662-43930-2), *Mittag-Leffler Functions, Related Topics and Applications*; [Fox 1961](https://doi.org/10.1090/s0002-9947-1961-0131578-3), *The G and H functions as symmetrical Fourier kernels*; [Mainardi & Pagnini 2006](https://doi.org/10.1016/j.cam.2006.10.014), *The role of the Fox-Wright functions in fractional sub-diffusion of distributed order*


### Stable-Beta Subordination Kernels and Schneider Complete Monotonicity

`PaperLib.Analysis.FoxWright.Subordination` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FoxWright/Subordination.lean) · 35 public theorems · 3 definitions · 1,015 lines

Flags: 3 formalization caveats

Constructs the nonnegative one-sided stable-subordinator and power-stretched Beta Mellin convolution kernels underlying negative-slope Wright and $H_{1,1}^{1,0}$ densities, computes their complex Mellin transforms, real-power moments, and unilateral Laplace transforms on $[0, \infty)$, and proves Schneider's complete monotonicity theorem for $s \mapsto E_{\alpha, \beta}(-s)$ ($0 < \alpha \le 1$, $\beta \ge \alpha$).

**Main declarations**

- `Real.stableInvKernel`, `Real.stableInvKernel_pos`, `Real.continuousOn_stableInvKernel`, `Real.hasMellin_stableInvKernel`, `Real.integral_exp_neg_mul_stableInvKernel`
- `Real.betaStretchKernel`, `Real.betaStretchKernel_nonneg`, `Real.hasMellin_betaStretchKernel`
- `Real.wrightSubordKernel`, `Real.wrightSubordKernel_pos`, `Real.continuousOn_wrightSubordKernel`, `Real.ofReal_wrightSubordKernel_eq_mellinMulConv`, `Real.hasMellin_wrightSubordKernel`, `Real.integral_rpow_mul_wrightSubordKernel`, `Real.integral_wrightSubordKernel_one_sub`, `Real.integrableOn_exp_neg_mul_wrightSubordKernel`, `Real.integral_exp_neg_mul_wrightSubordKernel`
- `Real.completelyMonotoneOn_mittagLeffler_neg`, `Real.isCompletelyMonotone_mittagLeffler_neg`, `Real.mittagLeffler_neg_nonneg_of_le`, `Real.not_completelyMonotoneOn_mittagLeffler_two_one_neg`

**Literature-linked results**

- *theorem, close match* — Nonnegativity, Mellin moment formulas, unilateral Laplace transforms, and complete monotonicity of negative-slope Wright subordination densities. (35 declarations; Mainardi 1996; Mainardi & Pagnini 2006)

**Sources**: [Meerschaert & Sikorskii 2011](https://doi.org/10.1515/9783110258165), *Stochastic Models for Fractional Calculus*; [Schilling, Song & Vondracek 2012](https://doi.org/10.1515/9783110269338), *Bernstein Functions*; [Mainardi 1996](https://doi.org/10.1016/0960-0779(95)00125-5), *Fractional relaxation-oscillation and fractional diffusion-wave phenomena*; [Mainardi & Pagnini 2006](https://doi.org/10.1016/j.cam.2006.10.014), *The role of the Fox-Wright functions in fractional sub-diffusion of distributed order*


### Two-Parameter Wright and Mainardi Special Functions

`PaperLib.Analysis.FoxWright.Wright` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FoxWright/Wright.lean) · 43 public theorems · 4 definitions · 997 lines

Develops the classical two-parameter Wright function $$W_{\lambda, \mu}(z) = \sum_{n=0}^{\infty} \frac{z^n}{n!\,\Gamma(\lambda n + \mu)}$$ for all real slope parameters $\lambda > -1$ (including the negative-order strip $-1 < \lambda < 0$) and Mainardi's auxiliary function $M_\beta(z) = W_{-\beta, 1 - \beta}(-z)$ for $\beta < 1$: origin and zero-slope reductions, compatibility with the integer-order Wright seed $W_m$, Euler-reflection and factorial-growth absolute convergence on $\mathbb{C}$ and $\mathbb{R}$, entire holomorphy and $C^\infty$ smoothness, parameter continuity and the $\beta \to 0$ exponential limit, termwise derivatives, the three-term parameter recurrence, critical divergence at $\lambda = -1$, and closed-form evaluations of $M_0$, $M_{1/2}$, and $M_{1/3}$.

**Main declarations**

- `Complex.wright`, `Real.wright`, `Complex.ofReal_wright`, `Complex.wright_zero`, `Real.wright_zero`, `Complex.wright_zero_lam`, `Real.wright_zero_lam`, `Real.wright_natCast_zero_eq_wrightSeed`: complex and real two-parameter Wright functions, coercion compatibility, origin evaluations, and $\lambda = 0$ and integer-seed reductions.
- `Complex.summable_norm_wright_term`, `Complex.hasSum_wright`, `Real.summable_norm_wright_term`, `Real.hasSum_wright`, `Complex.analyticOnNhd_wright`, `Complex.differentiable_wright`, `Real.analyticOnNhd_wright`, `Real.contDiff_wright`, `Real.continuous_wright`: absolute convergence, entire holomorphy on $\mathbb{C}$, and real analyticity and $C^\infty$-smoothness on $\mathbb{R}$ for $\lambda > -1$.
- `Real.continuous_wright_mu`, `Real.continuousOn_mainardi_param`, `Real.tendsto_mainardi_nhds_zero`: continuity in the shift parameter $\mu$ and locally uniform parameter continuity of $M_\beta(x)$ on $(-\infty, 1)$ with limit $e^{-x}$ as $\beta \to 0$.
- `Complex.hasDerivAt_wright`, `Real.hasDerivAt_wright`, `Complex.wright_recurrence`, `Real.wright_recurrence`, `Real.wright_neg_zero_eq_mul_mainardi`: termwise differentiation $W_{\lambda, \mu}'(z) = W_{\lambda, \lambda + \mu}(z)$ and three-term parameter recurrence $\lambda z W_{\lambda, \lambda + \mu}(z) + (\mu - 1) W_{\lambda, \mu}(z) = W_{\lambda, \mu - 1}(z)$.
- `Complex.mainardi`, `Real.mainardi`, `Complex.ofReal_mainardi`, `Complex.mainardi_zero`, `Real.mainardi_zero`, `Complex.mainardi_zero_param`, `Real.mainardi_zero_param`, `Complex.analyticOnNhd_mainardi`, `Real.contDiff_mainardi`, `Complex.mainardi_one_half`, `Real.mainardi_one_half`, `Real.mainardi_one_third`: Mainardi $M$-Wright functions, regularity for $\beta < 1$, and closed-form evaluations at $\beta \in \{0, 1/2, 1/3\}$.
- `Real.not_summable_wright_term_neg_one`: divergence counterexample at the critical slope $\lambda = -1$.

**Literature-linked results**

- *theorem, exact match* — Entireness for all slope parameters greater than minus one, origin values, three-term recurrence relations, differentiation identities, and exponential/Bessel specializations. (43 declarations; Wright 1935; Wright 1940; Mainardi 1996)

**Sources**: [Gorenflo, Kilbas, Mainardi & Rogosin 2014](https://doi.org/10.1007/978-3-662-43930-2), *Mittag-Leffler Functions, Related Topics and Applications*; [Kilbas, Srivastava & Trujillo 2006](https://doi.org/10.1016/s0304-0208(06)x8001-5), *Theory and Applications of Fractional Differential Equations*; [Wright 1935](https://doi.org/10.1112/plms/s2-38.1.257), *The Asymptotic Expansion of the Generalized Bessel Function*; [Wright 1940](https://doi.org/10.1112/plms/s2-46.1.389), *The Asymptotic Expansion of the Generalized Hypergeometric Function*; [Mainardi 1996](https://doi.org/10.1016/0960-0779(95)00125-5), *Fractional relaxation-oscillation and fractional diffusion-wave phenomena*


