# Walsh Series

Area `PaperLib.Analysis.WalshSeries` of DeepMind's PaperLib: 9 modules, 449 public theorems, 69 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Atomic` | 19 | Atomic Synthesis, Predictable Stopping-Time Decomposition, and $H_p(G)$ Characterization |
| `AtomicCriterion` | 4 | Fejér Mean Atomic Subadditivity and Weisz Sublinear Operator Criterion |
| `Conjugate` | 16 | Burkholder–Gundy Square-Function Equivalence and Khintchine Averaging for Conjugate Transforms |
| `DyadicAtom` | 45 | Simple Dyadic Atoms and Dyadic $p$-Atom Benchmark Estimates |
| `GoodLambda` | 3 | Dyadic Good-$\lambda$ Distribution Inequalities on `CantorGroup` |
| `Group` | 95 | The Cantor Dyadic Group, Dyadic Cylinders, Rademacher Functions, and Binary Variation |
| `Kernels` | 96 | Walsh–Paley Characters, Hilbert Basis, and Dirichlet & Fejér Kernels on the Cantor Group |
| `Martingale` | 155 | Dyadic Martingales, Hardy Quasinorms, Stopping Times, and Conjugate Transforms on the Cantor Group |
| `RademacherKhintchine` | 16 | Rademacher–Khintchine $L^p$ Equivalence on the Cantor Dyadic Group |

### Atomic Synthesis, Predictable Stopping-Time Decomposition, and $H_p(G)$ Characterization

`PaperLib.Analysis.WalshSeries.Atomic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/WalshSeries/Atomic.lean) · 19 public theorems · 7 definitions · 1,295 lines

Flags: 2 formalization caveats

Atomic synthesis and Weisz's atomic decomposition for dyadic Hardy spaces $H_p(G)$ ($0 < p \le 1$) on the Cantor dyadic group $G = (\mathbb{Z}/2\mathbb{Z})^{\mathbb{N}}$:

1. **$\ell^p \hookrightarrow \ell^1$ & atomic synthesis**: `MeasureTheory.summable_abs_of_summable_rpow` and `atomicMartingale` synthesize a dyadic martingale in $H_p(G)$ from simple dyadic $p$-atoms and $\ell^p$ weights with sharp constant $C_p = 1$.
2. **Predictable stopping-time decomposition & Weisz characterization**: via the predictable stopping times `MeasureTheory.DyadicMartingale.predictableStoppingTime`, bounded $L^2$ stopped-martingale limits, and a dyadic layer-cake measure estimate, every $F \in H_p(G)$ admits an atomic decomposition with $\sum_k |\mu_k|^p \le C_p \|F\|_{H_p}^p$, yielding `MeasureTheory.DyadicMartingale.memHardy_iff_exists_atomic_decomp` and two-sided infimum quasinorm equivalence `MeasureTheory.DyadicMartingale.exists_atomic_sInf_bounds`.

**Main declarations**

- `MeasureTheory.summable_abs_of_summable_rpow`, `MeasureTheory.DyadicMartingale.atomicMartingale`, `MeasureTheory.DyadicMartingale.memHardy_atomicMartingale`, `MeasureTheory.DyadicMartingale.hardyENNorm_atomicMartingale_rpow_le`, `MeasureTheory.DyadicMartingale.predictableStoppingTime`, `MeasureTheory.DyadicMartingale.exists_atomic_decomp_of_memHardy`, `MeasureTheory.DyadicMartingale.memHardy_iff_exists_atomic_decomp`, `MeasureTheory.DyadicMartingale.atomicENNorm`, `MeasureTheory.DyadicMartingale.exists_atomic_sInf_bounds`.

**Sources**: [Weisz 1994](https://doi.org/10.1007/bfb0073448), *Martingale Hardy Spaces and their Applications in Fourier Analysis*; [Fefferman & Stein 1972](https://doi.org/10.1007/bf02392215), *Hp spaces of several variables*; [Burkholder 1973](https://doi.org/10.1214/aop/1176997023), *Distribution Function Inequalities for Martingales*; [Weisz 2002](https://doi.org/10.1007/978-94-017-3183-6), *Summability of Multi-Dimensional Fourier Series and Hardy Spaces*


### Fejér Mean Atomic Subadditivity and Weisz Sublinear Operator Criterion

`PaperLib.Analysis.WalshSeries.AtomicCriterion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/WalshSeries/AtomicCriterion.lean) · 4 public theorems · 0 definitions · 433 lines

Atomic $H_p(G) \to L^p(G)$ ($0 < p \le 1$) boundedness tools for Walsh–Fejér means and general countably $p$-subadditive operators on `MeasureTheory.DyadicMartingale`:

1. **Fejér mean atomic commutation & $p$-subadditivity**: termwise `HasSum` commutation `MeasureTheory.DyadicMartingale.hasSum_fejerMean_of_atomic`, Lebesgue-integral $p$-subadditivity `MeasureTheory.DyadicMartingale.lintegral_fejerMean_rpow_le_of_atomic`, and Bochner-integral $p$-subadditivity `MeasureTheory.DyadicMartingale.integral_abs_fejerMean_rpow_le_of_atomic`.
2. **Weisz sublinear operator criterion**: `MeasureTheory.DyadicMartingale.exists_uniform_eLpNorm_le_hardyENNorm_of_atomic_subadditive` and `MeasureTheory.DyadicMartingale.exists_eLpNorm_le_hardyENNorm_of_atomic_subadditive`, showing that any Borel-measurable, countably $p$-subadditive operator controlled in $L^p$ on the constant atom, in $L^2$ on zero-mean atom supports, and in $L^p$ off atom supports is bounded from $H_p(G)$ to $L^p(G)$ for $0 < p \le 1$ with a uniform constant.

**Main declarations**

- `MeasureTheory.DyadicMartingale.hasSum_fejerMean_of_atomic`, `MeasureTheory.DyadicMartingale.lintegral_fejerMean_rpow_le_of_atomic`, `MeasureTheory.DyadicMartingale.integral_abs_fejerMean_rpow_le_of_atomic`, `MeasureTheory.DyadicMartingale.exists_uniform_eLpNorm_le_hardyENNorm_of_atomic_subadditive`, `MeasureTheory.DyadicMartingale.exists_eLpNorm_le_hardyENNorm_of_atomic_subadditive`.

**Sources**: [Weisz 1994](https://doi.org/10.1007/bfb0073448), *Martingale Hardy Spaces and their Applications in Fourier Analysis*; [Weisz 2002](https://doi.org/10.1007/978-94-017-3183-6), *Summability of Multi-Dimensional Fourier Series and Hardy Spaces*; [Weisz 1996](https://doi.org/10.1007/bf02205221), *Cesàro summability of one- and two-dimensional Walsh-Fourier series*; [Simon & Weisz 2007](https://doi.org/10.1016/j.jat.2007.05.004), *Weak inequalities for Cesàro and Riesz summability of Walsh–Fourier series*


### Burkholder–Gundy Square-Function Equivalence and Khintchine Averaging for Conjugate Transforms

`PaperLib.Analysis.WalshSeries.Conjugate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/WalshSeries/Conjugate.lean) · 16 public theorems · 2 definitions · 986 lines

Flags: 2 formalization caveats

Two-sided $L^p$ and Hardy-space equivalences ($0 < p < \infty$) for dyadic martingales and their conjugate martingale transforms on the Cantor dyadic group $G = (\mathbb{Z}/2\mathbb{Z})^{\mathbb{N}}$:

1. **Dyadic Burkholder–Gundy square-function equivalence ($0 < p < \infty$)**: layer-cake absorption at finite horizon $N$ and monotone horizon passage yielding $\alpha_p \|S(F)\|_p \le \|F\|_{H_p} \le \beta_p \|S(F)\|_p$.
2. **Uniform $H_p(G)$ invariance and Khintchine–Hardy averaging**: uniform Hardy quasinorm bounds for `DyadicMartingale.conjTransform`, two-sided averaging equivalence for $\sup_N \int_G \|\widetilde{F^{(t)}}_N\|_p^p \, d\mu(t)$, and specialized Fejér-mean averaging bounds comparing $\int_G \|\sigma_m(\widetilde{F^{(t)}})\|_p^p \, d\mu(t)$ with $\|\mathrm{regular}(\sigma_m F)\|_{H_p}^p$.

**Main declarations**

- `MeasureTheory.dyadicBurkholderLowerConst`, `MeasureTheory.dyadicBurkholderUpperConst`, `MeasureTheory.DyadicMartingale.hardyENNorm_ge_eLpNorm_quadVar`, `MeasureTheory.DyadicMartingale.hardyENNorm_le_eLpNorm_quadVar`, `MeasureTheory.DyadicMartingale.memHardy_iff_eLpNorm_quadVar_lt_top`, `MeasureTheory.DyadicMartingale.exists_dyadic_burkholder_gundy`.
- `MeasureTheory.DyadicMartingale.hardyENNorm_conjTransform_le`, `MeasureTheory.DyadicMartingale.le_hardyENNorm_conjTransform`, `MeasureTheory.DyadicMartingale.memHardy_conjTransform_iff`, `MeasureTheory.DyadicMartingale.iSup_lintegral_eLpNorm_conjTransform_bounds`, `MeasureTheory.DyadicMartingale.exists_burkholder_khintchine_conjTransform`, `MeasureTheory.DyadicMartingale.exists_conjTransform_fejerMean_equiv`, `MeasureTheory.DyadicMartingale.exists_integral_conjTransform_fejerMean_equiv`.

**Sources**: [Hytönen, van Neerven, Veraar & Weis 2016](https://doi.org/10.1007/978-3-319-48520-1), *Analysis in Banach Spaces*; [Burkholder 1966](https://doi.org/10.1214/aoms/1177699141), *Martingale Transforms*; [Burkholder 1973](https://doi.org/10.1214/aop/1176997023), *Distribution Function Inequalities for Martingales*; [Burkholder 1984](https://doi.org/10.1214/aop/1176993220), *Boundary Value Problems and Sharp Inequalities for Martingale Transforms*; [Weisz 1994](https://doi.org/10.1007/bfb0073448), *Martingale Hardy Spaces and their Applications in Fourier Analysis*


### Simple Dyadic Atoms and Dyadic $p$-Atom Benchmark Estimates

`PaperLib.Analysis.WalshSeries.DyadicAtom` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/WalshSeries/DyadicAtom.lean) · 45 public theorems · 3 definitions · 524 lines

Simple dyadic $p$-atoms on the Cantor dyadic group $G = (\mathbb{Z}/2\mathbb{Z})^{\mathbb{N}}$:

1. **Predicates & basic properties (`IsZeroMeanDyadicAtom`, `IsSimpleDyadicAtom`)**: zero-mean atoms supported in dyadic cylinders $I_m(x_0)$ with bound $\|a\|_\infty \le \mu(I_m(x_0))^{-1/p} = 2^{m/p}$, translation invariance, low-frequency vanishing of Walsh–Fourier coefficients, partial sums, and Fejér means, maximal-function domination, and unit $H_p(G)$ norm bound.
2. **Dirichlet-difference benchmark atoms (`dyadicDirichletAtom`)**: explicit atoms $a_{p, m}(x) = 2^{m(1 / p - 1)} (D_{2^{m + 1}}(x) - D_{2^m}(x))$ achieving exact unit Hardy quasinorm $\| \mathrm{regular}(a_{p, m}) \|_{H_p} = 1$.

**Main declarations**

- `MeasureTheory.IsZeroMeanDyadicAtom`, `MeasureTheory.IsSimpleDyadicAtom`, `MeasureTheory.isZeroMeanDyadicAtom_iff_measureReal`, `MeasureTheory.IsZeroMeanDyadicAtom.dyadicMaximalFun_le`, `MeasureTheory.IsSimpleDyadicAtom.hardyENNorm_regular_le`, `MeasureTheory.dyadicDirichletAtom`, `MeasureTheory.isZeroMeanDyadicAtom_dyadicDirichletAtom`, `MeasureTheory.hardyENNorm_regular_dyadicDirichletAtom`.

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1230-8), *Modern Fourier Analysis*; [Fefferman & Stein 1972](https://doi.org/10.1007/bf02392215), *Hp spaces of several variables*; [Weisz 1994](https://doi.org/10.1007/bfb0073448), *Martingale Hardy Spaces and their Applications in Fourier Analysis*; [Weisz 2002](https://doi.org/10.1007/978-94-017-3183-6), *Summability of Multi-Dimensional Fourier Series and Hardy Spaces*


### Dyadic Good-$\lambda$ Distribution Inequalities on `CantorGroup`

`PaperLib.Analysis.WalshSeries.GoodLambda` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/WalshSeries/GoodLambda.lean) · 3 public theorems · 1 definitions · 980 lines

Stopping-time good-$\lambda$ distribution bounds for the truncated dyadic martingale maximal function $F^{(N)*}$ and truncated quadratic variation $S_N(F)$ on $G = (\mathbb{Z}/2\mathbb{Z})^{\mathbb{N}}$.

**Main declarations**

- `MeasureTheory.DyadicMartingale.cantorMeasure_real_maximalFunN_goodLambda`
- `MeasureTheory.DyadicMartingale.cantorMeasure_real_quadVarN_goodLambda`
- `MeasureTheory.DyadicMartingale.cantorMeasure_real_quadVarN_two_mul_goodLambda`

**Sources**: [Weisz 1994](https://doi.org/10.1007/bfb0073448), *Martingale Hardy Spaces and their Applications in Fourier Analysis*; [Burkholder 1973](https://doi.org/10.1214/aop/1176997023), *Distribution Function Inequalities for Martingales*; [Burkholder 1966](https://doi.org/10.1214/aoms/1177699141), *Martingale Transforms*; [Stein 1971](https://doi.org/10.1515/9781400883882), *Singular Integrals and Differentiability Properties of Functions*


### The Cantor Dyadic Group, Dyadic Cylinders, Rademacher Functions, and Binary Variation

`PaperLib.Analysis.WalshSeries.Group` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/WalshSeries/Group.lean) · 95 public theorems · 20 definitions · 1,451 lines

Foundational harmonic-analytic, measure-theoretic, and binary-combinatorial infrastructure on the Cantor dyadic group $G = (\mathbb{Z}/2\mathbb{Z})^{\mathbb{N}}$ for Walsh-Fourier analysis:

1. **Cantor dyadic group & coordinate vectors**: `MeasureTheory.CantorGroup`, characteristic-$2$ laws, and coordinate unit vectors `MeasureTheory.cantorBitVec`.
2. **Dyadic cylinders $I_n(x)$ and $I_n$**: clopen measurable cylinders `MeasureTheory.dyadicCylinder` and `MeasureTheory.originDyadicCylinder`, nestedness, dichotomy, dyadic halving, and translation preimages.
3. **Normalized Haar probability measure $\mu$**: `MeasureTheory.cantorBitMeasure`, `MeasureTheory.cantorMeasure`, cylinder masses $2^{-n}$, and translation invariance.
4. **Complement cylinder decomposition**: pairwise-disjoint partition of $(I_M)^c$ into cylinders $I_{l+1}(e_k + e_l)$ ($0 \le k < l < M$) and $I_M(e_k)$ ($0 \le k < M$), with `lintegral` and `setIntegral` splitting formulas.
5. **Rademacher functions**: `MeasureTheory.walshRademacher`, character law, continuity, measurability, integrability, zero mean, and mutual independence.
6. **Binary expansion, Fine's variation $V(n)$, run decomposition, and asymptotics**: `MeasureTheory.natBinDigit`, `MeasureTheory.natHighBit`, `MeasureTheory.natBitSupport`, `MeasureTheory.natBinVariation`, `MeasureTheory.IsBinRunDecomp` (`binRunCount`, `binRunLower`, `binRunUpper`), exact dyadic sum $\sum_{k=1}^{2^m-1} V(k) = (m+1)2^{m-1}$, and Fine's asymptotic $\lim_{n \to \infty} (n \log n)^{-1} \sum_{k=1}^n V(k) = (2 \log 2)^{-1}$.

**Main declarations**

- `MeasureTheory.CantorGroup`, `MeasureTheory.cantorBitVec`, `MeasureTheory.dyadicCylinder`, `MeasureTheory.originDyadicCylinder`, `MeasureTheory.cantorBitMeasure`, `MeasureTheory.cantorMeasure`, `MeasureTheory.measurePreserving_add_left_cantorMeasure`, `MeasureTheory.compl_originDyadicCylinder_eq_union`, `MeasureTheory.lintegral_compl_originDyadicCylinder`, `MeasureTheory.setIntegral_compl_originDyadicCylinder`.
- `MeasureTheory.walshRademacher`, `MeasureTheory.walshRademacher_add`, `MeasureTheory.integral_walshRademacher`, `MeasureTheory.iIndepFun_walshRademacher`.
- `MeasureTheory.natBinDigit`, `MeasureTheory.natHighBit`, `MeasureTheory.natBitSupport`, `MeasureTheory.natBinVariation`, `MeasureTheory.IsBinRunDecomp`, `MeasureTheory.binRunCount`, `MeasureTheory.binRunLower`, `MeasureTheory.binRunUpper`, `MeasureTheory.isBinRunDecomp_canonical`, `MeasureTheory.IsBinRunDecomp.unique`, `MeasureTheory.IsBinRunDecomp.natBinVariation_eq_two_mul`, `MeasureTheory.sum_Ico_natBinVariation_two_pow`, `MeasureTheory.tendsto_sum_natBinVariation_div_mul_log`.

**Sources**: [Golubov, Efimov & Skvortsov 1991](https://doi.org/10.1007/978-94-011-3288-6), *Walsh Series and Transforms*; [Fine 1949](https://doi.org/10.1090/s0002-9947-1949-0032833-2), *On the Walsh functions*; [Lang 1996](https://doi.org/10.1137/s0036141093248049), *Orthogonal Wavelets on the Cantor Dyadic Group*; [Katznelson 2004](https://doi.org/10.1017/cbo9781139165372), *An Introduction to Harmonic Analysis*


### Walsh–Paley Characters, Hilbert Basis, and Dirichlet & Fejér Kernels on the Cantor Group

`PaperLib.Analysis.WalshSeries.Kernels` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/WalshSeries/Kernels.lean) · 96 public theorems · 8 definitions · 1,382 lines

Flags: 2 formalization caveats

Harmonic analysis of the Walsh–Paley character system, Walsh–Fourier partial sums and Cesàro–Fejér means, and the Walsh–Dirichlet and Walsh–Fejér kernels on the Cantor dyadic group $G = (\mathbb{Z}/2\mathbb{Z})^{\mathbb{N}}$ equipped with Haar probability measure $\mu$:

1. **Walsh–Paley characters and $L^2(G)$ Hilbert basis**: `MeasureTheory.walshPaley`, binary product and sign-power formulas, character law $w_n(x + y) = w_n(x) w_n(y)$, Paley XOR law $w_m(x) w_n(x) = w_{m \oplus n}(x)$, cylinder constancy, orthonormality, discrete cylinder inversion, and the complete Hilbert basis `MeasureTheory.walshPaleyHilbertBasis`.
2. **Walsh–Fourier series, Dirichlet kernels, and Fejér kernels**: `MeasureTheory.walshDirichletKernel`, `MeasureTheory.walshFejerKernel`, `MeasureTheory.walshFourierCoeff`, `MeasureTheory.walshPartialSum`, `MeasureTheory.walshFejerMean`, group convolution, translation commutation, and exact Fourier coefficients of characters, kernels, and Walsh polynomials.
3. **Paley, Gát, and Yano kernel identities and $L^1(G)$ bounds**: Paley's dyadic Dirichlet formula $D_{2^n} = 2^n \mathbf{1}_{I_n}$, cylinder averaging for $S_{2^n} f$, dyadic shift recursion, modified Dirichlet expansion, two-sided $L^1$ bounds $\frac{1}{8} V(n) \le \|D_n\|_1 \le V(n)$, Gát's closed-form $K_{2^n}$ formula, binary block expansion of $n K_n$, and Yano's uniform bound $\|K_n\|_1 \le 2$.

**Main declarations**

- `MeasureTheory.walshPaley`, `MeasureTheory.walshPaley_add`, `MeasureTheory.walshPaley_mul`, `MeasureTheory.walshPaley_const_on_dyadicCylinder`, `MeasureTheory.integral_walshPaley_mul`, `MeasureTheory.walshPaleyL2`, `MeasureTheory.orthonormal_walshPaleyL2`, `MeasureTheory.walshPaleyHilbertBasis`.
- `MeasureTheory.walshDirichletKernel`, `MeasureTheory.walshFejerKernel`, `MeasureTheory.walshFourierCoeff`, `MeasureTheory.walshPartialSum`, `MeasureTheory.walshFejerMean`, `MeasureTheory.walshPartialSum_eq_integral_dirichlet`, `MeasureTheory.walshFejerMean_eq_integral_fejer`, `MeasureTheory.walshPartialSum_comp_add`, `MeasureTheory.walshFejerMean_comp_add`.
- `MeasureTheory.walshDirichletKernel_two_pow`, `MeasureTheory.walshPartialSum_two_pow_eq_average`, `MeasureTheory.walshDirichletKernel_add_two_pow`, `MeasureTheory.walshDirichletKernel_L1_bounds`, `MeasureTheory.walshFejerKernel_two_pow_succ`, `MeasureTheory.walshFejerKernel_two_pow`, `MeasureTheory.mul_walshFejerKernel_add_two_pow`, `MeasureTheory.mul_walshFejerKernel_eq_sum_bits`, `MeasureTheory.integral_abs_walshFejerKernel_le_two`.

**Sources**: [Golubov, Efimov & Skvortsov 1991](https://doi.org/10.1007/978-94-011-3288-6), *Walsh Series and Transforms*; [Walsh 1923](https://doi.org/10.2307/2387224), *A Closed Set of Normal Orthogonal Functions*; [Fine 1949](https://doi.org/10.1090/s0002-9947-1949-0032833-2), *On the Walsh functions*; [Paley 1932](https://doi.org/10.1112/plms/s2-34.1.241), *A Remarkable Series of Orthogonal Functions (I)*; [Yano 1951](https://doi.org/10.2748/tmj/1178245527), *On Walsh-Fourier series*; [Toledo 2017](https://doi.org/10.1016/j.jmaa.2017.07.075), *On the boundedness of the L1-norm of Walsh–Fejér kernels*


### Dyadic Martingales, Hardy Quasinorms, Stopping Times, and Conjugate Transforms on the Cantor Group

`PaperLib.Analysis.WalshSeries.Martingale` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/WalshSeries/Martingale.lean) · 155 public theorems · 26 definitions · 1,382 lines

Flags: 4 formalization caveats

Dyadic martingale and Hardy-space infrastructure on $G = (\mathbb{Z}/2\mathbb{Z})^{\mathbb{N}}$:

1. **Dyadic filtration $\mathcal{F}_n$ and conditional expectation $E_n$**: `MeasureTheory.dyadicMeasurableSpace`, `MeasureTheory.dyadicFiltration`, cylinder constancy, and `MeasureTheory.dyadicCondExp` ($E_n f = S_{2^n} f$) with averaging, tower law, and `condExp`.
2. **Dyadic martingales, stopping times, maximal functions, and $H_p(G)$ / weak-$L^p$ quasinorms**: `MeasureTheory.DyadicMartingale`, `MeasureTheory.IsDyadicStoppingTime`, `stoppedAt`, maximal functions, `hardyENNorm` / `MemHardy` / `hardyNorm`, and `weakLpENNorm` / `weakLpNorm`.
3. **Martingale Walsh–Fourier series, commutation, and Abel identity**: `DyadicMartingale.fourierCoeff`, `DyadicMartingale.partialSum`, `DyadicMartingale.fejerMean`, commutation $E_N(\sigma_m F) = \sigma_m(F_N)$, and `walshPartialSum_two_pow_walshFejerMean`.
4. **Martingale differences, predictability, Doob $(2, 2)$, quadratic variation, and conjugate transforms**: `DyadicMartingale.diff`, predictability, $L^2$ orthogonality, Doob's weak-$(2, 2)$ bound, `quadVarN` / `quadVar`, and `DyadicMartingale.conjTransform`.

**Main declarations**

- `MeasureTheory.dyadicMeasurableSpace`, `MeasureTheory.dyadicFiltration`, `MeasureTheory.dyadicCondExp`, `MeasureTheory.ae_eq_condexp_dyadicFiltration`.
- `MeasureTheory.DyadicMartingale`, `MeasureTheory.IsDyadicStoppingTime`, `MeasureTheory.DyadicMartingale.stoppedAt`, `MeasureTheory.DyadicMartingale.maximalFun`, `MeasureTheory.dyadicMaximalFun`, `MeasureTheory.DyadicMartingale.hardyENNorm`, `MeasureTheory.DyadicMartingale.MemHardy`, `MeasureTheory.DyadicMartingale.hardyNorm`, `MeasureTheory.weakLpENNorm`, `MeasureTheory.weakLpNorm`.
- `MeasureTheory.DyadicMartingale.fourierCoeff`, `MeasureTheory.DyadicMartingale.partialSum`, `MeasureTheory.DyadicMartingale.fejerMean`, `MeasureTheory.DyadicMartingale.dyadicCondExp_fejerMean`, `MeasureTheory.walshPartialSum_two_pow_walshFejerMean`.
- `MeasureTheory.DyadicMartingale.diff`, `MeasureTheory.DyadicMartingale.mul_cantorMeasure_lt_maximalFunN_le_integral_sq`, `MeasureTheory.DyadicMartingale.quadVarN`, `MeasureTheory.DyadicMartingale.quadVar`, `MeasureTheory.DyadicMartingale.conjTransform`, `MeasureTheory.DyadicMartingale.conjTransform_regular_fejerMean`.

**Sources**: [Weisz 1994](https://doi.org/10.1007/bfb0073448), *Martingale Hardy Spaces and their Applications in Fourier Analysis*; [Burkholder 1966](https://doi.org/10.1214/aoms/1177699141), *Martingale Transforms*; [Burkholder 1973](https://doi.org/10.1214/aop/1176997023), *Distribution Function Inequalities for Martingales*; [Burkholder 1984](https://doi.org/10.1214/aop/1176993220), *Boundary Value Problems and Sharp Inequalities for Martingale Transforms*; [Hytönen, van Neerven, Veraar & Weis 2016](https://doi.org/10.1007/978-3-319-48520-1), *Analysis in Banach Spaces*


### Rademacher–Khintchine $L^p$ Equivalence on the Cantor Dyadic Group

`PaperLib.Analysis.WalshSeries.RademacherKhintchine` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/WalshSeries/RademacherKhintchine.lean) · 16 public theorems · 2 definitions · 631 lines

Flags: 1 formalization caveat

Two-sided $L^p(G, \mu)$ Rademacher–Khintchine equivalence ($0 < p < \infty$) for finite Rademacher sums $\sum_{n=0}^N a_n r_n$ on $G = (\mathbb{Z}/2\mathbb{Z})^{\mathbb{N}}$ and Tonelli-integrated finite-horizon bounds for conjugate dyadic martingale transforms:

1. Exact second-moment identity (`integral_sum_walshRademacher_sq`) and even-moment upper bounds (`integral_sum_walshRademacher_pow_four_le`, `integral_sum_walshRademacher_even_pow_le`) derived by binary sign symmetrization.
2. Explicit Khintchine constants (`walshKhintchineLowerConst`, `walshKhintchineUpperConst`) and two-sided $L^p$ equivalences (`eLpNorm_sum_walshRademacher_ge`, `eLpNorm_sum_walshRademacher_le`, `integral_abs_sum_walshRademacher_rpow_bounds`, `exists_walshRademacher_khintchine`) via Hölder interpolation between $L^p$ and $L^4$ for $0 < p < 2$ and even-moment domination for $p \ge 2$.
3. Finite-horizon Tonelli averaging bounds (`DyadicMartingale.lintegral_eLpNorm_conjTransform_ge`, `DyadicMartingale.lintegral_eLpNorm_conjTransform_le`) comparing $\int_G \|\widetilde{F^{(t)}}_N\|_p^p \, d\mu(t)$ with $\|S_N(F)\|_p^p$.

**Main declarations**

- `MeasureTheory.walshKhintchineLowerConst`, `MeasureTheory.walshKhintchineUpperConst`, `MeasureTheory.integral_sum_walshRademacher_sq`, `MeasureTheory.integral_sum_walshRademacher_even_pow_le`, `MeasureTheory.eLpNorm_sum_walshRademacher_ge`, `MeasureTheory.eLpNorm_sum_walshRademacher_le`, `MeasureTheory.integral_abs_sum_walshRademacher_rpow_bounds`, `MeasureTheory.exists_walshRademacher_khintchine`.
- `MeasureTheory.DyadicMartingale.lintegral_eLpNorm_conjTransform_ge`, `MeasureTheory.DyadicMartingale.lintegral_eLpNorm_conjTransform_le`.

**Sources**: [Albiac & Kalton 2016](https://doi.org/10.1007/978-3-319-31557-7), *Topics in Banach Space Theory*; [Haagerup 1981](https://doi.org/10.4064/sm-70-3-231-283), *The best constants in the Khintchine inequality*; [Paley 1932](https://doi.org/10.1112/plms/s2-34.1.241), *A Remarkable Series of Orthogonal Functions (I)*; [Zygmund 2003](https://doi.org/10.1017/cbo9781316036587), *Trigonometric Series*


