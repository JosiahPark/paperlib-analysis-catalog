# Walsh Fourier

Area `PaperLib.Analysis.WalshFourier` of DeepMind's PaperLib: 10 modules, 318 public theorems, 52 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 68 | Walsh–Fourier Coefficients, Partial Sums, Dirichlet Kernels, and $L^1$ Density |
| `Basis` | 73 | Rademacher and Walsh–Paley Characters, Dirichlet Kernels, and Fejér Means |
| `Fejer` | 12 | Walsh–Fejér Kernel Formulas and Gát's Decomposition |
| `FejerBounds` | 8 | Binary Block Decomposition and Upper Bounds for Walsh–Fejér Kernels |
| `FejerEstimates` | 8 | Uniform $L^1(G)$ Bound and Pointwise Lower Estimates for Walsh–Fejér Kernels |
| `Group` | 58 | Walsh–Paley Dyadic Group, Haar Probability Measure, and Cylinder Partitions |
| `Kernel` | 36 | Paley's Walsh–Dirichlet Kernel Identity and Dyadic-XOR Averaging |
| `Rodin` | 3 | Rodin's Weak-Type $(1, 1)$ Inequality for Strong Cesàro Means of Walsh–Fourier Series |
| `ShiftedMaximal` | 18 | Calderón–Zygmund Decomposition on `[0, 1)` and Shifted Dyadic Maximal Operators |
| `StrongCesaro` | 34 | Walsh Strong Cesàro Maximal Operator, Dyadic Square Function, and Calderón–Zygmund Bad Series |

### Walsh–Fourier Coefficients, Partial Sums, Dirichlet Kernels, and $L^1$ Density

`PaperLib.Analysis.WalshFourier.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/WalshFourier/Basic.lean) · 68 public theorems · 6 definitions · 836 lines

Foundational Walsh–Fourier theory on `[0, 1)` equipped with normalized Lebesgue measure `volume.restrict (Set.Ico (0 : ℝ) 1)` (identified with `MeasureTheory.unitIntervalVolume`), built on top of `PaperLib.Analysis.HarmonicAnalysis.WalshRademacher`.

**Main declarations**

- `MeasureTheory.unitIntervalVolume_eq_restrict_Ico`, `MeasureTheory.integral_walshFun_mul_walshFun`, `MeasureTheory.walshFun_mul_rademacherFun_eq`: unit-interval Lebesgue measure identification, $L^2([0, 1))$ orthonormality on `[0, 1)`, and dyadic shift factorization.
- `MeasureTheory.dyadicBlock`, `MeasureTheory.mem_dyadicBlock_iff`, `MeasureTheory.mem_dyadicBlock_iff_rademacherFun`: the unique level-$m$ dyadic interval containing $x \in [0, 1)$ and its Rademacher-sign characterization.
- `MeasureTheory.walshCoeff`, `MeasureTheory.walshFunPartialSum`, `MeasureTheory.walshSpec`, `MeasureTheory.walshPoly`: Walsh–Fourier coefficients, partial sums, Walsh spectrum, and Walsh polynomials, including `MeasureTheory.walshFunPartialSum_eq_of_walshSpec_disjoint_Ico` and `MeasureTheory.walshFunPartialSum_eq_self_of_finset_sum_lt`.
- `MeasureTheory.walshFunDirichletKernel`, `MeasureTheory.walshFunPartialSum_eq_integral_dirichletKernel`, `MeasureTheory.walshFunDirichletKernel_two_pow`, `MeasureTheory.walshFunPartialSum_two_pow_eq_setAverage`: Walsh–Dirichlet kernel representation and exact $2^m$-th partial-sum dyadic average formula.
- `MeasureTheory.integral_sq_walshFunPartialSum`, `MeasureTheory.hasSum_sq_walshCoeff`, `MeasureTheory.bessel_walshCoeff_le`, `MeasureTheory.tendsto_eLpNorm_walshFunPartialSum_sub`, `MeasureTheory.exists_walshPoly_integral_abs_sub_lt`: Parseval/Bessel estimates, $L^2$ convergence, and $L^1([0, 1))$ density of Walsh polynomials.

**Sources**: [Golubov, Efimov & Skvortsov 1991](https://doi.org/10.1007/978-94-011-3288-6), *Walsh Series and Transforms*; [Walsh 1923](https://doi.org/10.2307/2387224), *A Closed Set of Normal Orthogonal Functions*; [Fine 1949](https://doi.org/10.1090/s0002-9947-1949-0032833-2), *On the Walsh functions*; [Paley 1932](https://doi.org/10.1112/plms/s2-34.1.241), *A Remarkable Series of Orthogonal Functions (I)*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*


### Rademacher and Walsh–Paley Characters, Dirichlet Kernels, and Fejér Means

`PaperLib.Analysis.WalshFourier.Basis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/WalshFourier/Basis.lean) · 73 public theorems · 11 definitions · 724 lines

Flags: 3 formalization caveats

This module defines the Rademacher functions $r_k : G \to \mathbb{R}$, the Walsh–Paley system $w_n : G \to \mathbb{R}$, binary representation characteristics (`leadingBit`, `trailingBit`, `bitSpan`, `binaryVariation`), orthonormality of $\{w_n\}_{n \in \mathbb{N}}$ in $L^2(G, \mu)$, Walsh–Fourier coefficients $\widehat{f}(n)$, partial sums $S_n f$, Fejér means $\sigma_n f$, Dirichlet kernels $D_n$, and Fejér kernels $K_n$, together with the closed form of $D_{2^n}$, shift/translation identities (`D_{j + 2^m}`), and convolution representations.

**Main declarations**

- `MeasureTheory.WalshFourier.leadingBit`, `MeasureTheory.WalshFourier.trailingBit`, `MeasureTheory.WalshFourier.bitSpan`, `MeasureTheory.WalshFourier.binaryVariation`: dyadic bit characteristics $|n|$, $[n]$, $\rho(n)$, and $V(n)$.
- `MeasureTheory.WalshFourier.rademacher`, `MeasureTheory.WalshFourier.walsh`: Rademacher functions $r_k$ and Walsh–Paley functions $w_n$ on `DyadicGroup`.
- `MeasureTheory.WalshFourier.integral_walsh_mul_walsh`: $L^2(G, \mu)$ orthonormality of $w_n$.
- `MeasureTheory.WalshFourier.walshCoeff`, `MeasureTheory.WalshFourier.partialSum`, `MeasureTheory.WalshFourier.fejerMean`, `MeasureTheory.WalshFourier.dirichletKernel`, `MeasureTheory.WalshFourier.fejerKernel`: $\widehat{f}(n)$, $S_n f$, $\sigma_n f$, $D_n$, and $K_n$.
- `MeasureTheory.WalshFourier.dirichletKernel_two_pow`: closed form $D_{2^n} = 2^n \mathbf{1}_{I_n}$.
- `MeasureTheory.WalshFourier.dirichletKernel_add_two_pow`: identity $D_{j + 2^m} = D_{2^m} + w_{2^m} D_j$ for $j \le 2^m$.
- `MeasureTheory.WalshFourier.partialSum_eq_integral_dirichletKernel`, `MeasureTheory.WalshFourier.fejerMean_eq_integral_fejerKernel`: convolution representations of $S_n f$ and $\sigma_n f$.

**Sources**: [Edwards 1979](https://doi.org/10.1007/978-1-4612-6208-4), *Fourier Series*; [Walsh 1923](https://doi.org/10.2307/2387224), *A Closed Set of Normal Orthogonal Functions*; [Fine 1949](https://doi.org/10.1090/s0002-9947-1949-0032833-2), *On the Walsh functions*; [Paley 1932](https://doi.org/10.1112/plms/s2-34.1.241), *A Remarkable Series of Orthogonal Functions (I)*; [Golubov, Efimov & Skvortsov 1991](https://doi.org/10.1007/978-94-011-3288-6), *Walsh Series and Transforms*


### Walsh–Fejér Kernel Formulas and Gát's Decomposition

`PaperLib.Analysis.WalshFourier.Fejer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/WalshFourier/Fejer.lean) · 12 public theorems · 1 definitions · 491 lines

This module establishes the closed-form formula for the dyadic Fejér kernels $K_{2^n}$ (`lemma2`) together with Gát's recursive binary decomposition of $n K_n$.

**Main declarations**

- `MeasureTheory.WalshFourier.mul_fejerKernel_two_pow`, `MeasureTheory.WalshFourier.fejerKernel_two_pow`: closed form of $K_{2^n}$ (`lemma2`).
- `MeasureTheory.WalshFourier.fejerKernel_two_pow_nonneg`: nonnegativity of $K_{2^n}$.
- `MeasureTheory.WalshFourier.mul_fejerKernel_add_two_pow`: recursive splitting of $(2^m + j) K_{2^m + j}$ at the leading power of two.
- `MeasureTheory.WalshFourier.gatSignAbove`, `MeasureTheory.WalshFourier.mul_fejerKernel_eq_gat`: Gát's decomposition formula for $n K_n$.

**Sources**: [Weisz 2002](https://doi.org/10.1007/978-94-017-3183-6), *Summability of Multi-Dimensional Fourier Series and Hardy Spaces*; [Yano 1951](https://doi.org/10.2748/tmj/1178245527), *On Walsh-Fourier series*; [Fine 1955](https://doi.org/10.1073/pnas.41.8.588), *Cesàro summability of Walsh-Fourier series*; [Golubov, Efimov & Skvortsov 1991](https://doi.org/10.1007/978-94-011-3288-6), *Walsh Series and Transforms*; [Toledo 2017](https://doi.org/10.1016/j.jmaa.2017.07.075), *On the boundedness of the L1-norm of Walsh–Fejér kernels*


### Binary Block Decomposition and Upper Bounds for Walsh–Fejér Kernels

`PaperLib.Analysis.WalshFourier.FejerBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/WalshFourier/FejerBounds.lean) · 8 public theorems · 4 definitions · 1,256 lines

This module defines the maximal contiguous set-bit block decomposition (`BitBlock`, `bitBlocks`) of natural numbers and proves the sharp upper bound $|n K_n| \le 4 \sum_{b} \bigl(2^{l_b} K_{2^{l_b}} + 2^{t_b} K_{2^{t_b}} + 2^{l_b} \sum_{k=l_b}^{t_b} D_{2^k}\bigr)$ (`lemma5`).

**Main declarations**

- `MeasureTheory.WalshFourier.BitBlock`, `MeasureTheory.WalshFourier.bitBlocks`: decomposition of a positive integer $n$ into maximal contiguous set-bit intervals $[l_i, t_i]$.
- `MeasureTheory.WalshFourier.bitBlock_partition`, `MeasureTheory.WalshFourier.BitBlock.hi_le_leadingBit`: partition property and upper bit bound for maximal blocks.
- `MeasureTheory.WalshFourier.abs_mul_fejerKernel_le_four_mul`: upper bound on $|n K_n|$ with explicit constant $4$ (`lemma5`).

**Sources**: [Weisz 2002](https://doi.org/10.1007/978-94-017-3183-6), *Summability of Multi-Dimensional Fourier Series and Hardy Spaces*; [Toledo 2017](https://doi.org/10.1016/j.jmaa.2017.07.075), *On the boundedness of the L1-norm of Walsh–Fejér kernels*; [Yano 1951](https://doi.org/10.2748/tmj/1178245527), *On Walsh-Fourier series*; [Golubov, Efimov & Skvortsov 1991](https://doi.org/10.1007/978-94-011-3288-6), *Walsh Series and Transforms*; [Fine 1955](https://doi.org/10.1073/pnas.41.8.588), *Cesàro summability of Walsh-Fourier series*


### Uniform $L^1(G)$ Bound and Pointwise Lower Estimates for Walsh–Fejér Kernels

`PaperLib.Analysis.WalshFourier.FejerEstimates` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/WalshFourier/FejerEstimates.lean) · 8 public theorems · 0 definitions · 1,191 lines

This module proves the uniform $L^1(G)$ bound $\|K_n\|_{L^1(G)} \le 12$ on Walsh–Fejér kernels, the bottom-endpoint and top-endpoint pointwise lower bounds on $E_{l_i}$ (for $l_i \ge 1$) and $E_{t_i}$ (`corollary1`), and the explicit $n = 3$ counterexample showing why $l_i \ge 1$ is needed on $E_{l_i}$.

**Main declarations**

- `MeasureTheory.WalshFourier.integral_dirichletKernel_two_pow`, `MeasureTheory.WalshFourier.integral_fejerKernel_two_pow`: unit integral of $D_{2^k}$ and $K_{2^k}$ over `DyadicGroup`.
- `MeasureTheory.WalshFourier.integrable_fejerKernel`, `MeasureTheory.WalshFourier.integral_abs_fejerKernel_le`: uniform bound $\|K_n\|_{L^1(G)} \le 12$.
- `MeasureTheory.WalshFourier.mul_abs_fejerKernel_ge_on_blockTop`, `MeasureTheory.WalshFourier.mul_abs_fejerKernel_ge_on_blockBottom`: pointwise lower bounds on $E_{t_i}$ and $E_{l_i}$ (`corollary1`, for $l_i \ge 1$).
- `MeasureTheory.WalshFourier.counterexample_fejerKernel_three_bottom`: $n = 3$ counterexample at $l_1 = 0$ on $I_2(e_0 + e_1)$.

**Sources**: [Golubov, Efimov & Skvortsov 1991](https://doi.org/10.1007/978-94-011-3288-6), *Walsh Series and Transforms*; [Toledo 2017](https://doi.org/10.1016/j.jmaa.2017.07.075), *On the boundedness of the L1-norm of Walsh–Fejér kernels*; [Yano 1951](https://doi.org/10.2748/tmj/1178245527), *On Walsh-Fourier series*; [Fine 1955](https://doi.org/10.1073/pnas.41.8.588), *Cesàro summability of Walsh-Fourier series*; [Weisz 2002](https://doi.org/10.1007/978-94-017-3183-6), *Summability of Multi-Dimensional Fourier Series and Hardy Spaces*


### Walsh–Paley Dyadic Group, Haar Probability Measure, and Cylinder Partitions

`PaperLib.Analysis.WalshFourier.Group` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/WalshFourier/Group.lean) · 58 public theorems · 7 definitions · 706 lines

This module defines the Walsh–Paley dyadic group $G = (\mathbb{Z}_2)^{\mathbb{N}}$, its standard coordinate basis vectors $e_n$, its normalized Haar probability measure $\mu$ constructed as the infinite product of the uniform probability measure on $\mathbb{Z}_2$, dyadic cylinder neighborhoods $I_n(x)$ and $I_n = I_n(0)$, and the disjoint dyadic decompositions of $\overline{I_M} = G \setminus I_M$.

**Main declarations**

- `MeasureTheory.WalshFourier.DyadicGroup`: the compact Abelian group $(\mathbb{Z}_2)^{\mathbb{N}}$.
- `MeasureTheory.WalshFourier.basisVec`: the $n$-th standard unit vector $e_n \in G$.
- `MeasureTheory.WalshFourier.bitHaar`, `MeasureTheory.WalshFourier.haarMeasure`: uniform probability measure on $\mathbb{Z}_2$ and translation-invariant Haar probability measure on $G$.
- `MeasureTheory.WalshFourier.cylinder`, `MeasureTheory.WalshFourier.originCylinder`: dyadic cylinder neighborhoods $I_n(x)$ and $I_n = I_n(0)$.
- `MeasureTheory.WalshFourier.haarMeasure_cylinder`, `MeasureTheory.WalshFourier.haarMeasure_real_cylinder`: exact measure $2^{-n}$ of $I_n(x)$.
- `MeasureTheory.WalshFourier.measurePreserving_add_left`: translation invariance of `haarMeasure`.
- `MeasureTheory.WalshFourier.compl_originCylinder_eq_biUnion_diff`, `MeasureTheory.WalshFourier.compl_originCylinder_eq_biUnion_cylinder`: the disjoint cylinder decompositions of $\overline{I_M}$.

**Sources**: [Katznelson 2004](https://doi.org/10.1017/cbo9781139165372), *An Introduction to Harmonic Analysis*; [Fine 1949](https://doi.org/10.1090/s0002-9947-1949-0032833-2), *On the Walsh functions*; [Morgenthaler 1957](https://doi.org/10.1090/s0002-9947-1957-0091370-4), *On Walsh-Fourier series*; [Golubov, Efimov & Skvortsov 1991](https://doi.org/10.1007/978-94-011-3288-6), *Walsh Series and Transforms*


### Paley's Walsh–Dirichlet Kernel Identity and Dyadic-XOR Averaging

`PaperLib.Analysis.WalshFourier.Kernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/WalshFourier/Kernel.lean) · 36 public theorems · 6 definitions · 1,473 lines

This module develops Paley's binary-digit expansion of the Walsh–Dirichlet kernel on `[0, 1)`, the dyadic-block decomposition and $L^2$ increment estimate for bounded functions, and the averaged squared Dirichlet kernel bound reduced to $m$-independent dyadic-XOR pairings.

**Main declarations**

- `MeasureTheory.walshFunDirichletKernel_eq_paley`: Paley's binary-digit representation of $D_k(x, y)$ for $k < 2^m$ and $x, y \in [0, 1)$.
- `MeasureTheory.walshDyadicDiff`: the $r$-th dyadic partial-sum increment $\Delta_r g = S_{2^{r+1}}(g) - S_{2^r}(g)$, with measurability and integrability lemmas.
- `MeasureTheory.walshCoeff_rademacherFun_mul_walshDyadicDiff`, `MeasureTheory.walshFunPartialSum_two_pow_add`: dyadic-block coefficient shift and partial-sum factorization $S_{2^r + v}(g; x) = S_{2^r}(g; x) + r_{r+1}(x) S_v(r_{r+1} \Delta_r g; x)$.
- `MeasureTheory.abs_walshFunPartialSum_two_pow_le_of_ae_le`, `MeasureTheory.inv_two_pow_mul_sum_sq_walshFunPartialSum_le_of_ae_le`: uniform bound $|S_{2^r}(g; x)| \le B$ and mean-square decomposition for essentially bounded functions.
- `MeasureTheory.inv_two_pow_mul_sum_integral_sq_walshDyadicDiff_le`, `MeasureTheory.sum_range_sum_Ico_walshCoeff_sq_le`: dyadic-block $L^2$ increment average bound and Bessel-type dyadic frequency-block bound for $g \in L^2([0, 1))$.
- `MeasureTheory.abs_inv_two_pow_sum_walshFunDirichletKernel_mul_le`: averaged squared Dirichlet kernel bound on $[0, 1)$.
- `MeasureTheory.dyadicXor1D_mul_two_pow_eq`, `MeasureTheory.walshPairingShift`, `MeasureTheory.walshPairingMap`: $m$-independent dyadic-XOR pairing involution and its measure-preservation and dyadic-interval preimage API.
- `MeasureTheory.mem_filter_dyadicBlock_iff`, `MeasureTheory.inv_two_pow_sum_sq_walshFunPartialSum_le_pairing`: dyadic-block containment characterization and reduction of $2^{-m} \sum_{k < 2^m} S_k(b; x)^2$ to dyadic-XOR pairings.

**Sources**: [Golubov, Efimov & Skvortsov 1991](https://doi.org/10.1007/978-94-011-3288-6), *Walsh Series and Transforms*; [Paley 1932](https://doi.org/10.1112/plms/s2-34.1.241), *A Remarkable Series of Orthogonal Functions (I)*; [Fine 1949](https://doi.org/10.1090/s0002-9947-1949-0032833-2), *On the Walsh functions*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Sjölin 1969](https://doi.org/10.1007/bf02590894), *An inequality of Paley and convergence a.e. of Walsh-Fourier series*


### Rodin's Weak-Type $(1, 1)$ Inequality for Strong Cesàro Means of Walsh–Fourier Series

`PaperLib.Analysis.WalshFourier.Rodin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/WalshFourier/Rodin.lean) · 3 public theorems · 1 definitions · 1,445 lines

This module proves Rodin's weak-type `(1, 1)` inequality (`MeasureTheory.mul_volume_walshStrongCesaroMaximal_gt_le`) for the strong Cesàro maximal operator `PaperLib.Analysis.WalshFourier.walshStrongCesaroMaximal` of Walsh–Fourier series on `[0, 1)` under standard Lean axioms, completing the bad-part Calderón–Zygmund dyadic-XOR pairing estimate on top of `PaperLib.Analysis.WalshFourier.StrongCesaro`.

**Main declarations**

- `MeasureTheory.mul_volume_walshStrongCesaroMaximal_gt_le`: Rodin's weak-type `(1, 1)` inequality `ENNReal.ofReal t * volume {x ∈ Set.Ico 0 1 | ENNReal.ofReal t < walshStrongCesaroMaximal f x} ≤ ENNReal.ofReal 1024 * ∫⁻ y in Set.Ico 0 1, ‖f y‖ₑ`.
- `MeasureTheory.walshStrongCesaroMaximal_walshFun_zero_eq_one`, `MeasureTheory.walshStrongCesaroMaximal_walshFun_zero_le_one`: concrete witnesses on `w_0 = 1`.

**Sources**: [Weisz 2002](https://doi.org/10.1007/978-94-017-3183-6), *Summability of Multi-Dimensional Fourier Series and Hardy Spaces*; [Rodin 1990](https://doi.org/10.1007/bf02630362), *The space BMO and strong means of Fourier series*; [Weisz 1996](https://doi.org/10.4064/sm-117-2-173-194), *Strong convergence theorems for two-parameter Walsh-Fourier and trigonometric-Fourier series*; [Simon & Weisz 2007](https://doi.org/10.1016/j.jat.2007.05.004), *Weak inequalities for Cesàro and Riesz summability of Walsh–Fourier series*


### Calderón–Zygmund Decomposition on `[0, 1)` and Shifted Dyadic Maximal Operators

`PaperLib.Analysis.WalshFourier.ShiftedMaximal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/WalshFourier/ShiftedMaximal.lean) · 18 public theorems · 9 definitions · 846 lines

This module bridges the Euclidean dyadic Calderón–Zygmund decomposition from `TauCeti.MeasureTheory.Integral.CalderonZygmund.Decomposition` to one-dimensional dyadic blocks on `[0, 1)`, defines the one-parameter family of shifted dyadic maximal operators `walshShiftedDyadicMaximal` and their weighted sum `weightedWalshShiftedDyadicMaximal`, and proves their weak-type `(1, 1)` inequalities under standard Lean axioms.

**Main declarations**

- `MeasureTheory.unitCZCubes`, `MeasureTheory.unitCZLevel`, `MeasureTheory.unitCZIndex`, `MeasureTheory.unitCZInterval`, `MeasureTheory.unitCZGood`, `MeasureTheory.unitCZBad`: one-dimensional dyadic Calderón–Zygmund decomposition on `[0, 1)` at height `t > ∫ x in [0, 1), |h x|`.
- `MeasureTheory.unitCZCube_props`, `MeasureTheory.pairwiseDisjoint_unitCZInterval`, `MeasureTheory.mul_volume_biUnion_unitCZInterval_le`, `MeasureTheory.integral_abs_dyadicBlock_le_of_notMem_biUnion`: cube localization, pairwise disjointness, exceptional-set measure bound, and off-exceptional dyadic block bound.
- `MeasureTheory.walshShiftedDyadicMaximal`, `MeasureTheory.weightedWalshShiftedDyadicMaximal`: shifted dyadic maximal operators along bitwise-XOR dyadic blocks on `[0, 1)`.
- `MeasureTheory.mul_volume_walshShiftedDyadicMaximal_gt_le`: individual weak-type `(1, 1)` bound with constant `p + 1`.
- `MeasureTheory.mul_volume_weightedWalshShiftedDyadicMaximal_gt_le`: uniform weak-type `(1, 1)` bound for `weightedWalshShiftedDyadicMaximal` with constant `24`.

**Sources**: [Stein 1971](https://doi.org/10.1515/9781400883882), *Singular Integrals and Differentiability Properties of Functions*; [Rodin 1990](https://doi.org/10.1007/bf02630362), *The space BMO and strong means of Fourier series*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Weisz 1994](https://doi.org/10.1007/bfb0073448), *Martingale Hardy Spaces and their Applications in Fourier Analysis*; [Golubov, Efimov & Skvortsov 1991](https://doi.org/10.1007/978-94-011-3288-6), *Walsh Series and Transforms*


### Walsh Strong Cesàro Maximal Operator, Dyadic Square Function, and Calderón–Zygmund Bad Series

`PaperLib.Analysis.WalshFourier.StrongCesaro` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/WalshFourier/StrongCesaro.lean) · 34 public theorems · 7 definitions · 955 lines

Flags: 1 formalization caveat

This module defines the strong Cesàro maximal operator `PaperLib.Analysis.WalshFourier.walshStrongCesaroMaximal` and the dyadic Walsh–Littlewood–Paley square function `PaperLib.Analysis.WalshFourier.walshDyadicSquareFun` on `[0, 1)`, proves the good-part weak-type `(1, 1)` estimate for the Calderón–Zygmund decomposition (`PaperLib.Analysis.WalshFourier.mul_volume_walshStrongCesaroMaximal_unitCZGood_gt_le`), and develops the convergent series and level-truncated partial-sum API for the Calderón–Zygmund bad part `PaperLib.Analysis.WalshFourier.unitCZBadSum` under standard Lean axioms.

**Main declarations**

- `PaperLib.Analysis.WalshFourier.walshStrongCesaroMaximal`, `PaperLib.Analysis.WalshFourier.measurable_walshStrongCesaroMaximal`, `PaperLib.Analysis.WalshFourier.walshStrongCesaroMaximal_zero_fun`, `PaperLib.Analysis.WalshFourier.walshStrongCesaroMaximal_add_le`, `PaperLib.Analysis.WalshFourier.walshStrongCesaroMaximal_sub_le`, `PaperLib.Analysis.WalshFourier.sq_inv_mul_sum_Icc_abs_walshFunPartialSum_le`, `PaperLib.Analysis.WalshFourier.exists_dyadicBlock_sq_gt_of_lt_walshStrongCesaroMaximal`: strong Cesàro maximal operator of Walsh–Fourier partial sums and its $2^m$-block $L^2$ reduction.
- `PaperLib.Analysis.WalshFourier.walshDyadicSquareFun`, `PaperLib.Analysis.WalshFourier.measurable_walshDyadicSquareFun`, `PaperLib.Analysis.WalshFourier.ofReal_inv_two_pow_sum_sq_le_walshDyadicSquareFun`, `PaperLib.Analysis.WalshFourier.setLIntegral_walshDyadicSquareFun_le`, `PaperLib.Analysis.WalshFourier.mul_volume_walshStrongCesaroMaximal_unitCZGood_gt_le`: dyadic Walsh square function and the weak-type `(1, 1)` bound on the Calderón–Zygmund good part.
- `PaperLib.Analysis.WalshFourier.unitCZBadCubesLt`, `PaperLib.Analysis.WalshFourier.unitCZBadSum`, `PaperLib.Analysis.WalshFourier.unitCZBadTrunc`, `PaperLib.Analysis.WalshFourier.unitCZBadSum_eq_indicator_sub_unitCZGood`, `PaperLib.Analysis.WalshFourier.integrable_unitCZBad`, `PaperLib.Analysis.WalshFourier.integrable_unitCZBadSum`, `PaperLib.Analysis.WalshFourier.enorm_unitCZBadSum_eq_tsum`, `PaperLib.Analysis.WalshFourier.abs_unitCZBadTrunc_le_abs_unitCZBadSum`, `PaperLib.Analysis.WalshFourier.lintegral_enorm_unitCZBad_le`, `PaperLib.Analysis.WalshFourier.lintegral_enorm_unitCZBad_le_four_mul`, `PaperLib.Analysis.WalshFourier.setLIntegral_Ico_enorm_unitCZBad_eq`, `PaperLib.Analysis.WalshFourier.tsum_lintegral_enorm_unitCZBad_le`, `PaperLib.Analysis.WalshFourier.walshCoeff_unitCZBadSum_eq`, `PaperLib.Analysis.WalshFourier.walshCoeff_unitCZBad_eq_zero_of_lt`, `PaperLib.Analysis.WalshFourier.walshFunPartialSum_unitCZBadSum_eq_trunc`: integrability, $L^1$ estimates, mean-zero Walsh cancellation, and dyadic truncation of the Calderón–Zygmund bad series on `[0, 1)`.

**Sources**: [Weisz 2002](https://doi.org/10.1007/978-94-017-3183-6), *Summability of Multi-Dimensional Fourier Series and Hardy Spaces*; [Rodin 1990](https://doi.org/10.1007/bf02630362), *The space BMO and strong means of Fourier series*; [Weisz 1996](https://doi.org/10.4064/sm-117-2-173-194), *Strong convergence theorems for two-parameter Walsh-Fourier and trigonometric-Fourier series*; [Simon & Weisz 2007](https://doi.org/10.1016/j.jat.2007.05.004), *Weak inequalities for Cesàro and Riesz summability of Walsh–Fourier series*; [Wilson 1987](https://doi.org/10.1215/s0012-7094-87-05502-5), *Weighted inequalities for the dyadic square function without dyadic A∞*


