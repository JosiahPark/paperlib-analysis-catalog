# Cantor Dyadic Group

Area `PaperLib.Analysis.CantorDyadicGroup` of DeepMind's PaperLib: 7 modules, 270 public theorems, 52 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 109 | The Cantor Dyadic Group: Filtration, Pontryagin–Fine Metric, and Normalized Haar Measure |
| `DyadicAtomicDecomp` | 2 | Weisz's Dyadic Atomic Decomposition and Atomic Criterion on the Cantor Dyadic Group |
| `DyadicHardy` | 29 | Dyadic Martingales, Hardy Spaces `H_p(G)`, and Dyadic `p`-Atoms |
| `FejerKernel` | 37 | Rademacher Functions, Dirichlet Kernels, and Fejér Kernels on the Cantor Dyadic Group |
| `FejerMean` | 20 | Walsh–Fejér Means, Dyadic Kernel Formulae, and Localized `L¹` Estimates |
| `FejerSharp` | 2 | Toledo's Sharp `L¹` Bound and Supremum for Walsh–Fejér Kernels |
| `Walsh` | 71 | Paley–Walsh Characters, Dirichlet Kernels, and Measure Convolution on the Cantor Dyadic Group |

### The Cantor Dyadic Group: Filtration, Pontryagin–Fine Metric, and Normalized Haar Measure

`PaperLib.Analysis.CantorDyadicGroup.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CantorDyadicGroup/Basic.lean) · 109 public theorems · 15 definitions · 1,053 lines

Flags: 1 formalization caveat

This file develops the algebraic, metric-topological, and measure-theoretic foundations of the Cantor dyadic group `CantorDyadicGroup` (`∏_{n ∈ ℕ} (ℤ / 2ℤ)`), consisting of binary sequences `ℕ → ZMod 2` under coordinatewise addition modulo `2`.

**Main declarations**

- `CantorDyadicGroup`, `CantorDyadicGroup.toSeqAddEquiv`: the Cantor dyadic group of sequences `ℕ → ZMod 2` under coordinatewise addition modulo `2`, with its `DFunLike` and `AddCommGroup` structures and additive equivalence to `ℕ → ZMod 2`.
- `CantorDyadicGroup.pontryaginDist`, `CantorDyadicGroup.toSeqHomeomorph`, `CantorDyadicGroup.toSeqContinuousAddEquiv`: the Pontryagin–Fine metric, `MetricSpace` instance compatible with the product topology, topological additive group, compactness, completeness, total disconnectedness, and Borel `σ`-algebra.
- `CantorDyadicGroup.dyadicSubgroup`, `CantorDyadicGroup.dyadicCoset`, `CantorDyadicGroup.quotientDyadicSubgroupEquiv`: the strictly decreasing clopen filtration `G_n`, its cosets `K_n(x)`, and quotient isomorphism `G ⧸ G_n ≃+ (Fin n → ZMod 2)` of order `2^n`.
- `CantorDyadicGroup.dyadicEnumCoset`, `CantorDyadicGroup.dyadicFirstCoset`, `CantorDyadicGroup.dyadicSecondCoset`, `CantorDyadicGroup.firstNonzero`, `CantorDyadicGroup.existsUnique_mem_dyadicSecondCoset`: reverse-binary coset enumeration and the disjoint dyadic shell decomposition of `G \ {0}`.
- `CantorDyadicGroup.mem_dyadicCoset_of_dist_lt`, `CantorDyadicGroup.dist_le_of_mem_dyadicCoset`, `CantorDyadicGroup.dist_lt_iff_mem_dyadicCoset`, `CantorDyadicGroup.not_forall_dist_lt_iff_mem_dyadicCoset`, `CantorDyadicGroup.diam_dyadicCoset`, `CantorDyadicGroup.ediam_dyadicCoset`: exact metric-coset relations, sharpness counterexample at distance `2⁻ⁿ`, and coset diameter `2⁻ⁿ`.
- `CantorDyadicGroup.haar`, `CantorDyadicGroup.haar_dyadicCoset`, `CantorDyadicGroup.hausdorffMeasure_one_univ_le_one`, `CantorDyadicGroup.half_le_hausdorffMeasure_one_univ`, `CantorDyadicGroup.dimH_univ`: normalized atomless Haar probability measure, exact coset masses, `1`-dimensional Hausdorff measure bounds, and `dimH univ = 1`.

**Sources**: [Weisz 1994](https://doi.org/10.1007/bfb0073448), *Martingale Hardy Spaces and their Applications in Fourier Analysis*; [Golubov, Efimov & Skvortsov 1991](https://doi.org/10.1007/978-94-011-3288-6), *Walsh Series and Transforms*; [Weisz 2002](https://doi.org/10.1007/978-94-017-3183-6), *Summability of Multi-Dimensional Fourier Series and Hardy Spaces*; [Fine 1949](https://doi.org/10.1090/s0002-9947-1949-0032833-2), *On the Walsh functions*; [Fine 1950](https://doi.org/10.1090/s0002-9947-1950-0042535-2), *The generalized Walsh functions*; [Lang 1996](https://doi.org/10.1137/s0036141093248049), *Orthogonal Wavelets on the Cantor Dyadic Group*


### Weisz's Dyadic Atomic Decomposition and Atomic Criterion on the Cantor Dyadic Group

`PaperLib.Analysis.CantorDyadicGroup.DyadicAtomicDecomp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CantorDyadicGroup/DyadicAtomicDecomp.lean) · 2 public theorems · 10 definitions · 1,484 lines

Proves Weisz's dyadic atomic decomposition for the martingale Hardy spaces `H_p(G)` (`0 < p ≤ 1`) on `CantorDyadicGroup` via stopped dyadic martingales and dyadic level merging, together with Weisz's atomic boundedness criterion for sublinear operators from `H_p(G)` into `L^p(G, haar)`.

**Main declarations**

- `CantorDyadicGroup.exists_dyadicHardyAtom_decomp`: every dyadic martingale `F ∈ H_p(G)` (`0 < p ≤ 1`) decomposes as `F_n = ∑_{k=0}^∞ c_k S_{2^n}(a_k)` into dyadic `p`-atoms `(a_k)` with `∑_k |c_k|^p ≤ (2 * 9^p / (1 - 2^{-p})) ‖F‖_{H_p}^p`.
- `CantorDyadicGroup.lintegral_rpow_le_of_isDyadicHardyAtom`: Weisz's atomic boundedness criterion for sublinear operators `T` on `H_p(G)` (`0 < p ≤ 1`).

**Sources**: [Weisz 1994](https://doi.org/10.1007/bfb0073448), *Martingale Hardy Spaces and their Applications in Fourier Analysis*; [Golubov, Efimov & Skvortsov 1991](https://doi.org/10.1007/978-94-011-3288-6), *Walsh Series and Transforms*; [Weisz 2002](https://doi.org/10.1007/978-94-017-3183-6), *Summability of Multi-Dimensional Fourier Series and Hardy Spaces*; [Ho 2013](https://doi.org/10.1093/qmath/hat038), *Atomic decompositions, dual spaces and interpolations of martingale Hardy-Lorentz-Karamata spaces*; [Lang 1996](https://doi.org/10.1137/s0036141093248049), *Orthogonal Wavelets on the Cantor Dyadic Group*; [Fine 1949](https://doi.org/10.1090/s0002-9947-1949-0032833-2), *On the Walsh functions*


### Dyadic Martingales, Hardy Spaces `H_p(G)`, and Dyadic `p`-Atoms

`PaperLib.Analysis.CantorDyadicGroup.DyadicHardy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CantorDyadicGroup/DyadicHardy.lean) · 29 public theorems · 9 definitions · 621 lines

Flags: 1 formalization caveat

This file develops dyadic martingales adapted to the coset filtration of `CantorDyadicGroup`, martingale Walsh–Fourier partial sums and Walsh–Fejér means, the dyadic maximal function, the martingale Hardy spaces `H_p(G)` (`0 < p ≤ 1`), dyadic `p`-atoms, and `ℓ^p`-summable atomic series.

**Main declarations**

- `CantorDyadicGroup.IsDyadicMartingale`, `CantorDyadicGroup.isDyadicMartingale_def`, `CantorDyadicGroup.IsDyadicMartingale.setIntegral_dyadicCoset_eq`, `CantorDyadicGroup.IsDyadicMartingale.walshPartialSum_two_pow_eq`, `CantorDyadicGroup.IsDyadicMartingale.walshCoeff_eq`, `CantorDyadicGroup.isDyadicMartingale_walshPartialSum_two_pow`: dyadic martingales adapted to the coset filtration of `CantorDyadicGroup` and consistency across dyadic levels.
- `CantorDyadicGroup.martingaleWalshCoeff`, `CantorDyadicGroup.martingalePartialSum`, `CantorDyadicGroup.martingaleFejerMean`, `CantorDyadicGroup.IsDyadicMartingale.martingalePartialSum_eq`, `CantorDyadicGroup.IsDyadicMartingale.martingaleFejerMean_eq`, `CantorDyadicGroup.IsDyadicMartingale.martingalePartialSum_two_pow_eq`, `CantorDyadicGroup.martingaleWalshCoeff_walshPartialSum_two_pow`: Walsh–Fourier coefficients, partial sums, and Walsh–Fejér means of dyadic martingales.
- `CantorDyadicGroup.dyadicMaximal`, `CantorDyadicGroup.eDyadicHardyQuasiNorm`, `CantorDyadicGroup.MemDyadicHardy`, `CantorDyadicGroup.IsDyadicHardyAtom`, `CantorDyadicGroup.isDyadicHardyAtom_const_one`, `CantorDyadicGroup.IsDyadicHardyAtom.integrable`, `CantorDyadicGroup.eDyadicHardyQuasiNorm_atom_le_one`, `CantorDyadicGroup.IsDyadicHardyAtom.memDyadicHardy`, `CantorDyadicGroup.eDyadicHardyQuasiNorm_martingalePartialSum_two_pow_le`, `CantorDyadicGroup.memDyadicHardy_of_summable_atoms`: the dyadic maximal operator, the `H_p(G)` quasi-norm (`0 < p ≤ 1`), dyadic `p`-atoms, and `ℓ^p`-summable atomic series.

**Sources**: [Weisz 1994](https://doi.org/10.1007/bfb0073448), *Martingale Hardy Spaces and their Applications in Fourier Analysis*; [Golubov, Efimov & Skvortsov 1991](https://doi.org/10.1007/978-94-011-3288-6), *Walsh Series and Transforms*; [Weisz 2002](https://doi.org/10.1007/978-94-017-3183-6), *Summability of Multi-Dimensional Fourier Series and Hardy Spaces*; [Ho 2013](https://doi.org/10.1093/qmath/hat038), *Atomic decompositions, dual spaces and interpolations of martingale Hardy-Lorentz-Karamata spaces*; [Lang 1996](https://doi.org/10.1137/s0036141093248049), *Orthogonal Wavelets on the Cantor Dyadic Group*; [Fine 1949](https://doi.org/10.1090/s0002-9947-1949-0032833-2), *On the Walsh functions*


### Rademacher Functions, Dirichlet Kernels, and Fejér Kernels on the Cantor Dyadic Group

`PaperLib.Analysis.CantorDyadicGroup.FejerKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CantorDyadicGroup/FejerKernel.lean) · 37 public theorems · 4 definitions · 477 lines

Flags: 1 formalization caveat

This file develops the Rademacher system, the Paley–Walsh Dirichlet kernels, and the Walsh–Fejér kernels on the Cantor dyadic group `CantorDyadicGroup` (`∏_{n ∈ ℕ} (ℤ / 2ℤ)`), establishing Fine's nonnegativity theorem for dyadic-order Fejér kernels and Yano's uniform `L¹` bound.

**Main declarations**

- `CantorDyadicGroup.rademacher`: the `k`-th Rademacher function `walsh (2 ^ k)`, with character, sign, coset-constancy, continuity, measurability, and integrability properties.
- `CantorDyadicGroup.dirichletKernel`: the `n`-th Paley–Walsh Dirichlet kernel `∑ k ∈ Finset.range n, walsh k`, with Paley's localization formula `dirichletKernel_two_pow`, dyadic splitting `dirichletKernel_two_pow_add`, Haar integral `integral_dirichletKernel`, and uniform bound `abs_dirichletKernel_le`.
- `CantorDyadicGroup.fejerKernel`: the `n`-th Walsh–Fejér kernel `(n : ℝ)⁻¹ * ∑ k ∈ Finset.Icc 1 n, dirichletKernel k`, with Fine's nonnegativity theorem `fejerKernel_two_pow_nonneg`, `integral_abs_fejerKernel_two_pow`, and Yano's uniform bound `integral_abs_fejerKernel_le_two`.

**Sources**: [Weisz 1994](https://doi.org/10.1007/bfb0073448), *Martingale Hardy Spaces and their Applications in Fourier Analysis*; [Golubov, Efimov & Skvortsov 1991](https://doi.org/10.1007/978-94-011-3288-6), *Walsh Series and Transforms*; [Weisz 2002](https://doi.org/10.1007/978-94-017-3183-6), *Summability of Multi-Dimensional Fourier Series and Hardy Spaces*; [Toledo 2017](https://doi.org/10.1016/j.jmaa.2017.07.075), *On the boundedness of the L1-norm of Walsh–Fejér kernels*; [Goginava 2007](https://doi.org/10.1007/s10474-007-5268-6), *Maximal operators of Fejér means of double Walsh-Fourier series*; [Yano 1951](https://doi.org/10.1090/s0002-9939-1951-0045235-4), *On approximation by Walsh functions*


### Walsh–Fejér Means, Dyadic Kernel Formulae, and Localized `L¹` Estimates

`PaperLib.Analysis.CantorDyadicGroup.FejerMean` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CantorDyadicGroup/FejerMean.lean) · 20 public theorems · 3 definitions · 1,010 lines

Flags: 1 formalization caveat

Extends `PaperLib.Analysis.CantorDyadicGroup.FejerKernel` with the binary-splitting recurrence and explicit piecewise-constant formula of Gát for `fejerKernel (2 ^ n)`, the Rademacher-product expansion and pointwise domination for `fejerKernel (2 ^ n - 1)`, Goginava–Tephnadze's localized `L¹(haar)` estimate on dyadic subgroups, and Walsh–Fourier partial sums `walshPartialSum` and Walsh–Fejér means `walshFejerMean` with their convolution representations and `L^∞` bound.

**Main declarations**

- `CantorDyadicGroup.dirichletKernel_two_pow_nonneg`: nonnegativity of `dirichletKernel (2 ^ n)`.
- `CantorDyadicGroup.natCast_mul_fejerKernel`, `CantorDyadicGroup.fejerKernel_add_two_pow`, `CantorDyadicGroup.fejerKernel_two_pow_succ_step`: binary-splitting decomposition and dyadic recurrence for `fejerKernel`.
- `CantorDyadicGroup.fejerKernel_two_pow_of_mem_dyadicSubgroup`, `CantorDyadicGroup.fejerKernel_two_pow_of_mem_dyadicCoset_single`, `CantorDyadicGroup.fejerKernel_two_pow`, `CantorDyadicGroup.fejerKernel_two_pow_le`: Gát's explicit piecewise-constant formula for `fejerKernel (2 ^ n)` and pointwise upper bound.
- `CantorDyadicGroup.fejerKernel_two_pow_sub_one`, `CantorDyadicGroup.abs_mul_fejerKernel_two_pow_sub_one_le`: Rademacher-product expansion and domination for `fejerKernel (2 ^ n - 1)`.
- `CantorDyadicGroup.integral_dyadicSubgroup_abs_fejerKernel_le`: Goginava–Tephnadze's localized `L¹(haar)` estimate on `dyadicSubgroup M`.
- `CantorDyadicGroup.walshPartialSum`, `CantorDyadicGroup.walshFejerMean`, `CantorDyadicGroup.walshPartialSum_eq_integral`, `CantorDyadicGroup.walshFejerMean_eq_integral`, `CantorDyadicGroup.abs_walshFejerMean_le_of_bdd`: Walsh–Fourier partial sums and Cesàro means.

**Sources**: [Weisz 1994](https://doi.org/10.1007/bfb0073448), *Martingale Hardy Spaces and their Applications in Fourier Analysis*; [Golubov, Efimov & Skvortsov 1991](https://doi.org/10.1007/978-94-011-3288-6), *Walsh Series and Transforms*; [Weisz 2002](https://doi.org/10.1007/978-94-017-3183-6), *Summability of Multi-Dimensional Fourier Series and Hardy Spaces*; [Toledo 2017](https://doi.org/10.1016/j.jmaa.2017.07.075), *On the boundedness of the L1-norm of Walsh–Fejér kernels*; [Goginava 2007](https://doi.org/10.1007/s10474-007-5268-6), *Maximal operators of Fejér means of double Walsh-Fourier series*; [Yano 1951](https://doi.org/10.1090/s0002-9939-1951-0045235-4), *On approximation by Walsh functions*


### Toledo's Sharp `L¹` Bound and Supremum for Walsh–Fejér Kernels

`PaperLib.Analysis.CantorDyadicGroup.FejerSharp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CantorDyadicGroup/FejerSharp.lean) · 2 public theorems · 7 definitions · 1,463 lines

This file establishes Toledo's sharp `L¹(haar)` upper bound `17 / 15` and exact supremum `sSup_{n ≥ 1} ∫ x, |fejerKernel n x| ∂haar = 17 / 15` for the Walsh–Fejér kernels on `CantorDyadicGroup`.

**Main declarations**

- `CantorDyadicGroup.integral_abs_fejerKernel_le_seventeen_div_fifteen`: Toledo's sharp uniform `L¹` upper bound `∫ x, |fejerKernel n x| ∂haar ≤ 17 / 15` for all `n : ℕ`.
- `CantorDyadicGroup.sSup_integral_abs_fejerKernel`: exact supremum `sSup {r : ℝ | ∃ n : ℕ, 1 ≤ n ∧ r = ∫ x, |fejerKernel n x| ∂haar} = 17 / 15`.

**Sources**: [Weisz 1994](https://doi.org/10.1007/bfb0073448), *Martingale Hardy Spaces and their Applications in Fourier Analysis*; [Golubov, Efimov & Skvortsov 1991](https://doi.org/10.1007/978-94-011-3288-6), *Walsh Series and Transforms*; [Weisz 2002](https://doi.org/10.1007/978-94-017-3183-6), *Summability of Multi-Dimensional Fourier Series and Hardy Spaces*; [Toledo 2017](https://doi.org/10.1016/j.jmaa.2017.07.075), *On the boundedness of the L1-norm of Walsh–Fejér kernels*; [Goginava 2007](https://doi.org/10.1007/s10474-007-5268-6), *Maximal operators of Fejér means of double Walsh-Fourier series*; [Yano 1951](https://doi.org/10.1090/s0002-9939-1951-0045235-4), *On approximation by Walsh functions*


### Paley–Walsh Characters, Dirichlet Kernels, and Measure Convolution on the Cantor Dyadic Group

`PaperLib.Analysis.CantorDyadicGroup.Walsh` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CantorDyadicGroup/Walsh.lean) · 71 public theorems · 4 definitions · 880 lines

This file constructs the Paley–Walsh character system `(walsh k)_{k ∈ ℕ}` on the Cantor dyadic group `CantorDyadicGroup` (`∏_{n ∈ ℕ} (ℤ / 2ℤ)`), establishes its multiplicative character and bitwise exclusive-or identities, characterizes `dyadicSubgroup n`-coset-constant functions (`IsCosetConst`), proves dyadic shell sign splitting and `L²(haar)` orthonormality together with the localized dyadic Dirichlet kernel and exact finite Walsh inversion on coset-constant functions, and develops Walsh–Fourier–Stieltjes coefficients (`measureWalshCoeff`) and finite-sum measure convolution, multiplier, and quadratic energy identities for finite Borel measures.

**Main declarations**

- `CantorDyadicGroup.walsh`: the `k`-th Paley–Walsh character `walsh k x = (-1) ^ (∑ i ≤ log₂ k, ((k / 2 ^ i) % 2) * (x i).val)`, together with arbitrary binary-prefix evaluations `walsh_eq_neg_one_pow_sum_of_lt_two_pow`, `walsh_eq_neg_one_pow_sum_of_eq_sum_two_pow`, and character identities `walsh_add`, `walsh_sub`, `walsh_xor`, `walsh_mul_self`, `walsh_sq`, and `abs_walsh`.
- `CantorDyadicGroup.IsCosetConst`: functions constant on level-`n` dyadic cosets `dyadicCoset n x`, closed under algebraic operations and implying local constancy, continuity, measurability, and integrability under any finite Borel measure, with `isCosetConst_walsh`, `walsh_eq_one_of_mem_dyadicFirstCoset`, `walsh_eq_neg_one_of_mem_dyadicSecondCoset`, and `setIntegral_dyadicCoset_walsh_eq_zero`.
- `CantorDyadicGroup.integral_walsh`, `CantorDyadicGroup.integral_walsh_mul_walsh`, `CantorDyadicGroup.sum_range_two_pow_walsh`, `CantorDyadicGroup.sum_range_two_pow_walsh_mul`: Haar expectation, `L²(haar)` orthonormality, and localized dyadic Dirichlet kernel formulas.
- `CantorDyadicGroup.walshCoeff`, `CantorDyadicGroup.IsCosetConst.walshCoeff_eq_zero`, `CantorDyadicGroup.IsCosetConst.eq_sum_walshCoeff_mul_walsh`: Walsh–Fourier coefficients with respect to `haar`, high-frequency vanishing for `k ≥ 2 ^ n`, and exact finite Walsh inversion on `IsCosetConst n` functions.
- `CantorDyadicGroup.measureWalshCoeff`, `CantorDyadicGroup.IsCosetConst.isCosetConst_conv_measure`, `CantorDyadicGroup.IsCosetConst.integral_sub_eq_sum_walsh`, `CantorDyadicGroup.IsCosetConst.walshCoeff_conv_measure`, `CantorDyadicGroup.IsCosetConst.double_integral_sub_eq_sum_walsh`: Walsh–Fourier–Stieltjes coefficients of finite Borel measures and the pointwise convolution expansion, multiplier formula, and bilinear quadratic energy identity.

**Sources**: [Weisz 1994](https://doi.org/10.1007/bfb0073448), *Martingale Hardy Spaces and their Applications in Fourier Analysis*; [Golubov, Efimov & Skvortsov 1991](https://doi.org/10.1007/978-94-011-3288-6), *Walsh Series and Transforms*; [Weisz 2002](https://doi.org/10.1007/978-94-017-3183-6), *Summability of Multi-Dimensional Fourier Series and Hardy Spaces*; [Fine 1949](https://doi.org/10.1090/s0002-9947-1949-0032833-2), *On the Walsh functions*; [Fine 1950](https://doi.org/10.1090/s0002-9947-1950-0042535-2), *The generalized Walsh functions*; [Lang 1996](https://doi.org/10.1137/s0036141093248049), *Orthogonal Wavelets on the Cantor Dyadic Group*


