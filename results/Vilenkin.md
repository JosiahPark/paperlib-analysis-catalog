# Vilenkin

Area `PaperLib.Analysis.Vilenkin` of DeepMind's PaperLib: 25 modules, 958 public theorems, 139 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AtomicDecomposition` | 15 | Weisz Atomic Decomposition and $\sigma$-Sublinear Boundedness on Vilenkin Hardy Spaces |
| `Basic` | 81 | Vilenkin Groups, Mixed-Radix Numeration, Haar Measure, and Shell Partition |
| `CylinderHardy` | 52 | Vilenkin Cylinder Filtration, Martingale Hardy Spaces, and Martingale `p`-Atoms |
| `FejerBounds` | 12 | Uniform $L^1$ Bounds for Vilenkin Fejér Kernels |
| `FejerBoundsExt` | 23 | Dyadic-Radix Fejér Kernel Majorization and Uniform $L^1$ Bounds |
| `FejerKernel` | 27 | Vilenkin Fejér Kernels, Dirichlet Partial Sum Identities, and Lacunary Lower Bounds |
| `FejerKernelBound` | 27 | Fejér Kernels on Bounded Vilenkin Groups |
| `FejerMeanKernel` | 45 | Vilenkin Length, Fejér Kernels, Gát's Formula, and Jordan Lower Bounds |
| `Filtration` | 94 | Vilenkin Filtration, Martingales, Hardy Spaces, and $p$-Atoms |
| `Fourier` | 90 | Vilenkin Characters, Fourier Series, and Dirichlet and Fejér Kernels |
| `Group` | 75 | Vilenkin Groups, Haar Product Measure, Cylinders, and Generalized Radix Systems |
| `HardySpace` | 88 | Dyadic Partition Intervals, Vilenkin Atoms, and the Atomic Hardy Space $H_1(G_m)$ |
| `LebesgueConstants` | 29 | Vilenkin Lebesgue Constants, Cyclic Dirichlet Kernel Bounds, and Cesàro Averages |
| `MartingaleFourier` | 69 | Vilenkin Martingale Fourier Series, Fejér Means, and Atomic Commutation |
| `MartingaleHardy/Atomic` | 6 | Weisz's Atomic Decomposition for Vilenkin Martingale Hardy Spaces $H_p(G_m)$ |
| `MartingaleHardy/Basic` | 33 | Vilenkin Cylinder Filtration, Martingale Fourier Analysis, and Martingale Hardy Spaces |
| `MartingaleHardy/FejerMaximal` | 1 | Weisz's $(H_{1/2}, \mathrm{weak}\text{-}L_{1/2})$ Theorem for Vilenkin–Fejér Maximal Operators |
| `MartingaleHardy/FejerShells` | 22 | Vilenkin Fejér Coordinate Shells, $L_{3/4}$ Tail Estimates, and Extended Weak-$L_p$ Quasinorms |
| `MartingaleHardy/StoppingMartingale` | 1 | Dyadic Stopping-Time Martingale Decomposition for Fejér Maximal Weak-$L_{1/2}$ Bounds |
| `MaximalFejer` | 10 | Weisz's Weak-Type $(H_{1/2}, L_{1/2, \infty})$ Theorem for Vilenkin Maximal Fejér Operators |
| `ModulusContinuity` | 41 | Vilenkin Group Norm, Moduli of Continuity, Lipschitz Classes, and Shift-Integral Estimates |
| `ProductFourier` | 45 | Two-Dimensional Vilenkin Product Fourier Analysis, Square Cylinders, and Bessel Bounds |
| `ProductHardy` | 51 | Two-Dimensional Vilenkin Product Hardy Spaces and Atomic Decompositions |
| `WalshVariation` | 16 | Walsh-Dirichlet Lebesgue Constants, Binary Variation, and Fine's Asymptotic |
| `WeiszCriterion` | 5 | Weisz's Finite Stopping-Time Atomic Decomposition and $H_p \to L_p$ Criterion |

### Weisz Atomic Decomposition and $\sigma$-Sublinear Boundedness on Vilenkin Hardy Spaces

`PaperLib.Analysis.Vilenkin.AtomicDecomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Vilenkin/AtomicDecomposition.lean) · 15 public theorems · 8 definitions · 1,470 lines

Atomic decomposition of the Vilenkin martingale Hardy spaces $H_p(G_m)$ ($0 < p \le 1$) for bounded Vilenkin sequences $2 \le m_k \le B$, converse atomic synthesis for general nonzero Vilenkin sequences, and $\sigma$-sublinear $(H_p, L_p)$ boundedness criteria.

**Main declarations**

- `VilenkinHarmonic.tendstoUniformly_sum_vilenkinIntervalAvg_of_isSimpleVilenkinAtom`, `VilenkinHarmonic.martingale_tsum_vilenkinIntervalAvg_of_isSimpleVilenkinAtom`, `VilenkinHarmonic.eVilenkinHardyNorm_tsum_vilenkinIntervalAvg_le`, `VilenkinHarmonic.memVilenkinHardy_tsum_vilenkinIntervalAvg_of_isSimpleVilenkinAtom`, `VilenkinHarmonic.vilenkinHardyNorm_tsum_vilenkinIntervalAvg_le`: converse synthesis and $H_p$ quasi-norm bounds for $\ell^p$-weighted series of simple Vilenkin $p$-atoms ($0 < p \le 1$).
- `VilenkinHarmonic.vilenkinAtomicConst`, `VilenkinHarmonic.exists_isMeanZeroVilenkinAtom_tsum_of_memVilenkinHardy_eq_zero`, `VilenkinHarmonic.exists_isSimpleVilenkinAtom_tsum_of_memVilenkinHardy`, `VilenkinHarmonic.exists_real_isSimpleVilenkinAtom_tsum_of_memVilenkinHardy`, `VilenkinHarmonic.memVilenkinHardy_iff_exists_isSimpleVilenkinAtom_tsum`: Weisz's predictable look-ahead stopping-time atomic decomposition (mean-zero, general, and real-valued refinements) and atomic characterization of $H_p(G_m)$ for $0 < p \le 1$.
- `VilenkinHarmonic.eLpNorm_le_of_isSimpleVilenkinAtom_bound`, `VilenkinHarmonic.eLpNorm_le_of_l2_and_compl_atom_bound`, `VilenkinHarmonic.eLpNorm_le_of_onSupport_and_compl_atom_bound`: $\sigma$-sublinear $(H_p, L_p)$ boundedness criteria via uniform simple-$p$-atom bounds, $L^2$ plus off-support bounds, and pointwise on-support plus off-support bounds.
- `VilenkinHarmonic.walshPaley_const_one_atomic_benchmark`: Walsh–Paley benchmark witnessing simple-$p$-atom representability and non-representability by mean-zero $p$-atoms for the constant martingale $1$.

**Literature-linked results**

- *theorem, close match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.Vilenkin.AtomicDecomposition: atomic decomposition of Vilenkin martingale Hardy spaces H_p and sigma-sublinear operator interpolation bounds. (15 declarations; Coifman & Weiss 1977; Tephnadze 2013; Baramidze, Persson, Tephnadze & Wall 2016)

**Sources**: [Weisz 1994](https://doi.org/10.1007/bfb0073448), *Martingale Hardy Spaces and their Applications in Fourier Analysis*; [Persson, Tephnadze & Weisz 2022](https://doi.org/10.1007/978-3-031-14459-2), *Martingale Hardy Spaces and Summability of One-Dimensional Vilenkin-Fourier Series*; [Coifman & Weiss 1977](https://doi.org/10.1090/s0002-9904-1977-14325-5), *Extensions of Hardy spaces and their use in analysis*; [Tephnadze 2013](https://doi.org/10.7153/mia-16-23), *On the maximal operators of Vilenkin-Fejér means on Hardy spaces*; [Baramidze, Persson, Tephnadze & Wall 2016](https://doi.org/10.1186/s13660-016-1182-1), *Sharp Hp - Lp type inequalities of weighted maximal operators of Vilenkin-Norlund means*


### Vilenkin Groups, Mixed-Radix Numeration, Haar Measure, and Shell Partition

`PaperLib.Analysis.Vilenkin.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Vilenkin/Basic.lean) · 81 public theorems · 8 definitions · 915 lines

Flags: 1 formalization caveat

Foundational theory of compact Vilenkin groups $G_m = \prod_{k \in \mathbb{N}} \mathbb{Z}_{m_k}$ generated by a sequence $m : \mathbb{N} \to \mathbb{N}$ of moduli, together with mixed-radix numeration, normalized Haar probability measure, clopen Vilenkin intervals, and the exact pairwise-disjoint shell partition of $G_m \setminus I_M$.

**Main declarations**

- `VilenkinHarmonic.VilenkinGroup`, `VilenkinHarmonic.vilenkinModulus`, `VilenkinHarmonic.vilenkinDigit`: product group `∀ k : ℕ, ZMod (m k)`, mixed-radix place values $M_k$, digits, reconstruction, and uniqueness.
- `VilenkinHarmonic.vilenkinFactorMeasure`, `VilenkinHarmonic.vilenkinMeasure`, `VilenkinHarmonic.isAddHaarMeasure_vilenkinMeasure`: normalized counting factor measures and Haar probability measure on `VilenkinGroup m`.
- `VilenkinHarmonic.vilenkinInterval`, `VilenkinHarmonic.vilenkinZeroInterval`, `VilenkinHarmonic.vilenkinBasisElem`: clopen coset intervals $I_n(x)$, basic neighborhoods $I_n$, basis elements $e_n$, translation/nesting/child-partition API, and Haar measure formulas.
- `VilenkinHarmonic.compl_vilenkinZeroInterval_eq_biUnion`, `VilenkinHarmonic.disjoint_twoJumpShell_of_ne`, `VilenkinHarmonic.disjoint_singleJumpShell_of_ne`, `VilenkinHarmonic.disjoint_twoJumpShell_singleJumpShell`, `VilenkinHarmonic.setLIntegral_compl_vilenkinZeroInterval_eq_sum`: disjoint shell partition of $G_m \setminus I_M$ and additive Lebesgue integral decomposition.

**Literature-linked results**

- *theorem, exact match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.Vilenkin.Basic: compact Vilenkin product groups, mixed-radix numeration, Haar factor measures, and cylinder filtration basics. (87 declarations; Fine 1949; Chrestenson 1955; Watari 1958)

**Sources**: [Golubov, Efimov & Skvortsov 1991](https://doi.org/10.1007/978-94-011-3288-6), *Walsh Series and Transforms*; [Folland 2015](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*; [Fine 1949](https://doi.org/10.1090/s0002-9947-1949-0032833-2), *On the Walsh functions*; [Chrestenson 1955](https://doi.org/10.2140/pjm.1955.5.17), *A class of generalized Walsh functions*; [Watari 1958](https://doi.org/10.2748/tmj/1178244661), *On generalized Walsh Fourier series*


### Vilenkin Cylinder Filtration, Martingale Hardy Spaces, and Martingale `p`-Atoms

`PaperLib.Analysis.Vilenkin.CylinderHardy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Vilenkin/CylinderHardy.lean) · 52 public theorems · 14 definitions · 712 lines

This module develops the cylinder filtration `\{\mathcal{F}_n\}_{n \in \mathbb{N}}` on `Vilenkin.Group m`, conditional expectations as radix-scale Fourier partial sums `S_{M_n}`, martingale maximal functions and Hardy spaces `H_p(G_m)`, stabilized martingale Vilenkin--Fourier coefficients, partial sums, Fejér means, maximal Fejér operators with `liminf` lower bounds, and Vilenkin martingale `p`-atoms.

**Main declarations**

- `Vilenkin.filtration`: the cylinder filtration `ℱ_n` of events depending only on coordinates `k < n`, with characterizations of `ℱ_n`-measurable sets (`Vilenkin.measurableSet_filtration_iff`), `ℱ_n`-strongly measurable maps (`Vilenkin.stronglyMeasurable_filtration_iff`), measurability and boundedness of finite-coordinate maps (`Vilenkin.measurable_of_dependsOn_range`, `Vilenkin.bounded_of_stronglyMeasurable_filtration`), and conditional expectations `Vilenkin.condExp_filtration_ae_eq`, `Vilenkin.martingale_partialSum`, `Vilenkin.partialSum_radix_martingale_eq`.
- `Vilenkin.martingaleMax`, `Vilenkin.martingaleHardyLinteg`, `Vilenkin.martingaleHardyNorm`, `Vilenkin.IsMartingaleHardy`: martingale maximal function `f^*`, `H_p` Lebesgue integral `∫⁻ (f^*)^p dμ`, Hardy quasi-norm `‖f‖_{H_p}`, and Hardy space membership `f ∈ H_p(G_m)`.
- `Vilenkin.fourierCoeffMg`, `Vilenkin.partialSumMg`, `Vilenkin.fejerMeanMg`, `Vilenkin.fejerMax`, `Vilenkin.fejerMaxMg`, `Vilenkin.logFejerMax`, `Vilenkin.logFejerMaxMg`: stabilized martingale Fourier coefficients, partial sums, Fejér means, and maximal Fejér operators with `liminf` lower bounds.
- `Vilenkin.IsMartingaleAtomOn`, `Vilenkin.IsMartingaleAtom`: Vilenkin martingale `p`-atoms on cylinders `I_N(x₀)`, translation invariance (`Vilenkin.isMartingaleAtomOn_translate`), integrability (`Vilenkin.integrable_of_isMartingaleAtomOn`), and cylinder `L^p` bounds (`Vilenkin.lintegral_cylinder_rpow_le_of_bound`).

**Literature-linked results**

- *theorem, close match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.Vilenkin.CylinderHardy: cylinder filtrations, martingale Hardy quasi-norms, and logarithmic maximal Vilenkin-Fejer operators. (52 declarations; Coifman & Weiss 1977; Fujii 1979; Tephnadze 2013)

**Sources**: [Weisz 1994](https://doi.org/10.1007/bfb0073448), *Martingale Hardy Spaces and their Applications in Fourier Analysis*; [Persson, Tephnadze & Weisz 2022](https://doi.org/10.1007/978-3-031-14459-2), *Martingale Hardy Spaces and Summability of One-Dimensional Vilenkin-Fourier Series*; [Coifman & Weiss 1977](https://doi.org/10.1090/s0002-9904-1977-14325-5), *Extensions of Hardy spaces and their use in analysis*; [Fujii 1979](https://doi.org/10.1090/s0002-9939-1979-0539641-9), *A maximal inequality for H1-functions on a generalized Walsh-Paley group*; [Tephnadze 2013](https://doi.org/10.7153/mia-16-23), *On the maximal operators of Vilenkin-Fejér means on Hardy spaces*


### Uniform $L^1$ Bounds for Vilenkin Fejér Kernels

`PaperLib.Analysis.Vilenkin.FejerBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Vilenkin/FejerBounds.lean) · 12 public theorems · 1 definitions · 626 lines

Flags: 1 formalization caveat

This module proves the uniform $L^1(G_m)$ boundedness of the Fejér kernels $K_n$ on any bounded Vilenkin group `PaperLib.Vilenkin.Group m` (`∀ k, 2 ≤ m k` and `PaperLib.Vilenkin.IsBounded m`).

**Main declarations**

- `Vilenkin.vilenkinSup`: the supremum `R_m = sSup (Set.range m)` of the defining base sequence, with `Vilenkin.vilenkinSup_def`, `Vilenkin.le_vilenkinSup`, `Vilenkin.two_le_vilenkinSup`, `Vilenkin.vilenkinSup_pos`, `Vilenkin.vilenkinSup_const`, and `Vilenkin.vilenkinSup_const_two`.
- `Vilenkin.integral_norm_sum_range_dirichletKernel_radix_le`: the radix-level $L^1$ estimate `∫ x, ‖∑ u ∈ Finset.range (radix m N), dirichletKernel m u x‖ ∂haarMeasure m hm ≤ (vilenkinSup m : ℝ) * (radix m N : ℝ)`.
- `Vilenkin.integral_norm_sum_range_dirichletKernel_le`: the general $L^1$ estimate `∫ x, ‖∑ u ∈ Finset.range n, dirichletKernel m u x‖ ∂haarMeasure m hm ≤ 3 * (vilenkinSup m : ℝ) * (n : ℝ)` for all `n : ℕ`.
- `Vilenkin.integral_norm_fejerKernel_le`, `Vilenkin.bddAbove_integral_norm_fejerKernel`: uniform $L^1$ boundedness `∫ x, ‖fejerKernel m n x‖ ∂haarMeasure m hm ≤ 3 * (vilenkinSup m : ℝ)` for all `n : ℕ`.
- `Vilenkin.sum_Icc_one_dirichletKernel`, `Vilenkin.integral_norm_sum_Icc_dirichletKernel_le`: identification of the 1-indexed Fejér sum `∑ k ∈ Finset.Icc 1 n, dirichletKernel m k x` and its normalized $L^1$ bound `(n : ℝ)⁻¹ * ∫ x, ‖∑ k ∈ Finset.Icc 1 n, D_k(x)‖ ≤ 6 * R_m` for `n ≥ 1`.

**Literature-linked results**

- *theorem, exact match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.Vilenkin.FejerBounds: uniform L^1(G_m) bounds for Vilenkin-Fejer kernels on bounded Vilenkin groups. (12 declarations; Gát 1999; Gát 2003; Simon 2000)

**Sources**: [Golubov, Efimov & Skvortsov 1991](https://doi.org/10.1007/978-94-011-3288-6), *Walsh Series and Transforms*; [Persson, Tephnadze & Weisz 2022](https://doi.org/10.1007/978-3-031-14459-2), *Martingale Hardy Spaces and Summability of One-Dimensional Vilenkin-Fourier Series*; [Fine 1950](https://doi.org/10.1090/s0002-9947-1950-0042535-2), *The generalized Walsh functions*; [Gát 1999](https://doi.org/10.1006/jath.1999.3346), *Pointwise Convergence of the Fejér Means of Functions on Unbounded Vilenkin Groups*; [Gát 2003](https://doi.org/10.1016/s0021-9045(03)00075-3), *Cesàro means of integrable functions with respect to unbounded Vilenkin systems*; [Simon 2000](https://doi.org/10.1006/jmaa.2000.6732), *Strong Convergence Theorem for Vilenkin-Fourier Series*


### Dyadic-Radix Fejér Kernel Majorization and Uniform $L^1$ Bounds

`PaperLib.Analysis.Vilenkin.FejerBoundsExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Vilenkin/FejerBoundsExt.lean) · 23 public theorems · 3 definitions · 823 lines

This module proves the dyadic-radix pointwise majorization of the Vilenkin--Fejér kernels `K_n` by radix-scale kernels `K_{M_A}` under a boundedness assumption `m_k ≤ M`, establishes uniform $L^1(G_m)$ bounds for both `K_{M_A}` and all `K_n`, and deduces uniform $L^\infty \to L^\infty$ boundedness of the Vilenkin--Fejér means `fejerMean`.

**Main declarations**

- `Vilenkin.upperTrunc`: upper radix truncations `n^{(A)} = ∑_{j ≥ A} n_j M_j` with unfolding, vanishing, step-recurrence, and divisibility lemmas.
- `Vilenkin.mul_fejerMeanKernel_eq_block_sum`: exact block decomposition of `n * K_n(x)` along the base-`m` expansion of `n`.
- `Vilenkin.fejerMajorantConst`, `Vilenkin.mul_norm_fejerMeanKernel_le_add_one`, `Vilenkin.mul_norm_fejerMeanKernel_le`: pointwise majorization of `n * ‖K_n(x)‖` by `∑_{A ≤ |n|} M_A * ‖K_{M_A}(x)‖`.
- `Vilenkin.integral_norm_fejerMeanKernel_radix_le`, `Vilenkin.lintegral_norm_fejerMeanKernel_radix_le`, `Vilenkin.fejerL1Const`, `Vilenkin.integral_norm_fejerMeanKernel_le`, `Vilenkin.lintegral_norm_fejerMeanKernel_le`, `Vilenkin.exists_integral_norm_fejerMeanKernel_le`: uniform $L^1(G_m)$ bounds for `K_{M_A}` and all `K_n`.
- `Vilenkin.norm_fejerMean_le_of_ae_bound`, `Vilenkin.norm_fejerMean_le_of_bound`: uniform $L^\infty \to L^\infty$ boundedness of `Vilenkin.fejerMean`.

**Literature-linked results**

- *theorem, close match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.Vilenkin.FejerBoundsExt: dyadic-radix Vilenkin-Fejer kernel majorization and quantitative L^1 norm bounds. (23 declarations; Gát 2003; Tephnadze 2012; Persson & Tephnadze 2015)

**Sources**: [Weisz 1994](https://doi.org/10.1007/bfb0073448), *Martingale Hardy Spaces and their Applications in Fourier Analysis*; [Golubov, Efimov & Skvortsov 1991](https://doi.org/10.1007/978-94-011-3288-6), *Walsh Series and Transforms*; [Gát 2003](https://doi.org/10.1016/s0021-9045(03)00075-3), *Cesàro means of integrable functions with respect to unbounded Vilenkin systems*; [Tephnadze 2012](https://doi.org/10.1556/sscmath.2011.1187), *Fejér means of Vilenkin-Fourier series*; [Persson & Tephnadze 2015](https://doi.org/10.1007/s00009-015-0565-8), *A Sharp Boundedness Result Concerning Some Maximal Operators of Vilenkin-Fejér Means*


### Vilenkin Fejér Kernels, Dirichlet Partial Sum Identities, and Lacunary Lower Bounds

`PaperLib.Analysis.Vilenkin.FejerKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Vilenkin/FejerKernel.lean) · 27 public theorems · 2 definitions · 654 lines

This module develops the Vilenkin Fej\'er kernel `K_n(x) = n^{-1} \sum_{k < n} D_k(x)` on `Vilenkin.Group m`, convolution representation of Fej\'er means `\sigma_n f`, exact shifting and one-step radix-block recurrences for partial sums of Dirichlet kernels `\sum_{u < n} D_u(x)`, and the Blahota--G\'at--Goginava pointwise lower bound along the lacunary index sequence `n_A = \sum_{j = 0}^A M_{2j}`.

**Main declarations**

- `Vilenkin.fejerKernel`, `Vilenkin.fejerKernel_def`, `Vilenkin.fejerKernel_zero`, `Vilenkin.fejerKernel_one`, `Vilenkin.natCast_mul_fejerKernel`, `Vilenkin.norm_fejerKernel_le`, `Vilenkin.continuous_fejerKernel`, `Vilenkin.measurable_fejerKernel`, `Vilenkin.integrable_fejerKernel`, `Vilenkin.dependsOn_fejerKernel`, `Vilenkin.fejerMean_eq_integral_fejerKernel`: definition, regularity, finite-coordinate dependence, and convolution identity for the Vilenkin Fej\'er kernel.
- `Vilenkin.sum_dirichletKernel_add_radix`, `Vilenkin.sum_dirichletKernel_radix_succ`, `Vilenkin.sum_range_rademacher_eq_zero_of_ne`, `Vilenkin.one_sub_rademacher_mul_sum_geom`, `Vilenkin.sum_dirichletKernel_radix_eq_zero_of_ne`, `Vilenkin.one_sub_rademacher_mul_sum_dirichletKernel_radix`: radix-shifted and radix-block summation formulas for Vilenkin Dirichlet kernels.
- `Vilenkin.lacunaryIndex`, `Vilenkin.lacunaryIndex_def`, `Vilenkin.lacunaryIndex_zero`, `Vilenkin.lacunaryIndex_succ`, `Vilenkin.lacunaryIndex_pos`, `Vilenkin.three_mul_lacunaryIndex_le`, `Vilenkin.lacunaryIndex_lt_radix_succ`, `Vilenkin.lacunaryIndex_lt_radix_add_two`, `Vilenkin.lacunaryIndex_le_two_mul_radix`, `Vilenkin.lacunaryFejerKernel_lower`, `Vilenkin.lacunaryFejerKernel_lower_of_lt`: the lacunary index sequence `n_A` and the Blahota--G\'at--Goginava lower bound for `n_{A - 1} |K_{n_{A - 1}}(x)|`.

**Literature-linked results**

- *theorem, exact match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.Vilenkin.FejerKernel: Vilenkin-Dirichlet and Vilenkin-Fejer kernels, closed-form product identities, and L^1 bounds. (27 declarations; Paley 1932; Fine 1949; Watari 1958)

**Sources**: [Golubov, Efimov & Skvortsov 1991](https://doi.org/10.1007/978-94-011-3288-6), *Walsh Series and Transforms*; [Stein & Weiss 1972](https://doi.org/10.1515/9781400883899), *Introduction to Fourier Analysis on Euclidean Spaces (PMS-32)*; [Paley 1932](https://doi.org/10.1112/plms/s2-34.1.241), *A Remarkable Series of Orthogonal Functions (I)*; [Fine 1949](https://doi.org/10.1090/s0002-9947-1949-0032833-2), *On the Walsh functions*; [Chrestenson 1955](https://doi.org/10.2140/pjm.1955.5.17), *A class of generalized Walsh functions*; [Watari 1958](https://doi.org/10.2748/tmj/1178244661), *On generalized Walsh Fourier series*


### Fejér Kernels on Bounded Vilenkin Groups

`PaperLib.Analysis.Vilenkin.FejerKernelBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Vilenkin/FejerKernelBound.lean) · 27 public theorems · 1 definitions · 1,454 lines

Analytical theory of Vilenkin–Fejér kernels $K_n$ on compact Vilenkin groups $G_m = \prod_{k \in \mathbb{N}} \mathbb{Z}_{m_k}$: upper mixed-radix tails $n^{(A)}$, Gát's exact evaluation of $K_{M_A}$ on $I_A$ and on each shell $I_t \setminus I_{t+1}$, the master mixed-radix block decomposition of $n K_n$, uniform $L^1(G_m)$ boundedness of $(K_n)_{n \in \mathbb{N}}$ on bounded Vilenkin groups, $L^\infty$ boundedness of Fejér means, and sharp off-support translated tail integral bounds on two-jump and single-jump shells.

**Main declarations**

- `VilenkinHarmonic.vilenkinUpperTail`: upper mixed-radix tail $n^{(A)} = n - n \bmod M_A$, recurrence $n^{(A)} = n^{(A+1)} + n_A M_A$, divisibility $M_A \mid n^{(A)}$, and `Finset.Ico` expansion.
- `VilenkinHarmonic.vilenkinFejerKernel_vilenkinModulus_of_mem_vilenkinZeroInterval`, `VilenkinHarmonic.vilenkinFejerKernel_vilenkinModulus_of_mem_sdiff_of_mem`, `VilenkinHarmonic.vilenkinFejerKernel_vilenkinModulus_of_mem_sdiff_of_notMem`, `VilenkinHarmonic.vilenkinFejerKernel_vilenkinModulus_of_mem_sdiff`, `VilenkinHarmonic.walshPaley_vilenkinFejerKernel_two_pow_of_mem_vilenkinZeroInterval`, `VilenkinHarmonic.walshPaley_vilenkinFejerKernel_two_pow_of_mem_sdiff`: Gát's exact evaluation of $K_{M_A}$ and its Walsh–Paley specialization $K_{2^A}$.
- `VilenkinHarmonic.vilenkinFejerKernel_mul_natCast_eq_sum`, `VilenkinHarmonic.norm_one_sub_vilenkinRademacher`, `VilenkinHarmonic.four_div_le_norm_one_sub_vilenkinRademacher`, `VilenkinHarmonic.integrable_vilenkinFejerKernel`, `VilenkinHarmonic.integral_norm_vilenkinFejerKernel_vilenkinModulus_le`, `VilenkinHarmonic.integral_norm_vilenkinFejerKernel_le`, `VilenkinHarmonic.norm_vilenkinFejerMean_le_of_norm_le`: master block decomposition of $n K_n$, root-of-unity lower bound, uniform $L^1$ bound $\|K_n\|_{L^1} \le \frac{9}{4} B^2 + \frac{3}{2}$, and $L^\infty$ boundedness of $\sigma_n$.
- `VilenkinHarmonic.setIntegral_norm_vilenkinFejerKernel_sub_le_of_mem_twoJump`, `VilenkinHarmonic.setIntegral_norm_vilenkinFejerKernel_sub_le_of_mem_twoJump_level`, `VilenkinHarmonic.setIntegral_norm_vilenkinFejerKernel_sub_le_of_mem_singleJump`: off-support translated Fejér kernel tail integral bounds over $I_N$.

**Literature-linked results**

- *theorem, exact match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.Vilenkin.FejerKernelBound: upper-tail decompositions and pointwise majorization estimates for Vilenkin-Fejer kernels. (27 declarations; Gát 1999; Gát 2003; Tephnadze 2012)

**Sources**: [Persson, Tephnadze & Weisz 2022](https://doi.org/10.1007/978-3-031-14459-2), *Martingale Hardy Spaces and Summability of One-Dimensional Vilenkin-Fourier Series*; [Golubov, Efimov & Skvortsov 1991](https://doi.org/10.1007/978-94-011-3288-6), *Walsh Series and Transforms*; [Gát 1999](https://doi.org/10.1006/jath.1999.3346), *Pointwise Convergence of the Fejér Means of Functions on Unbounded Vilenkin Groups*; [Tephnadze 2012](https://doi.org/10.1556/sscmath.2011.1187), *Fejér means of Vilenkin-Fourier series*; [Gát 2003](https://doi.org/10.1016/s0021-9045(03)00075-3), *Cesàro means of integrable functions with respect to unbounded Vilenkin systems*


### Vilenkin Length, Fejér Kernels, Gát's Formula, and Jordan Lower Bounds

`PaperLib.Analysis.Vilenkin.FejerMeanKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Vilenkin/FejerMeanKernel.lean) · 45 public theorems · 2 definitions · 852 lines

This module defines the Vilenkin length `|n|` and Vilenkin--Fejér kernel `K_n` on `Vilenkin.Group m`, establishes convolution, symmetry, and finite-coordinate dependence properties for `K_n` and `fejerMean`, proves Gát's explicit formula for `K_{M_A}` off `I_A`, and derives Jordan's trigonometric lower bound and sharp pointwise estimates for `K_{M_A}`.

**Main declarations**

- `Vilenkin.length`: the Vilenkin length `|n| = max {k : digit m n k ≠ 0}` for `n ≥ 1` (and `0` at `n = 0`), with `Vilenkin.lt_radix_succ_length`, `Vilenkin.radix_length_le`, `Vilenkin.digit_length_ne_zero`, `Vilenkin.sum_digit_mul_radix_length`, and `Vilenkin.length_radix`.
- `Vilenkin.fejerMeanKernel`: the `n`-th Vilenkin--Fejér kernel `K_n(x) = n⁻¹ * ∑ k < n, D_k(x)`, together with `Vilenkin.fejerMeanKernel_zero`, `Vilenkin.fejerMeanKernel_one`, `Vilenkin.fejerMean_one`, `Vilenkin.dependsOn_fejerMeanKernel`, `Vilenkin.continuous_fejerMeanKernel`, `Vilenkin.measurable_fejerMeanKernel`, `Vilenkin.integrable_fejerMeanKernel`, `Vilenkin.fejerMeanKernel_neg`, `Vilenkin.norm_fejerMeanKernel_le`, `Vilenkin.fejerMeanKernel_eq_inv_mul_sum_weight`, `Vilenkin.fejerMean_eq_integral_fejerMeanKernel`, and `Vilenkin.fejerMean_eq_zero_of_subset_zeroCylinder`.
- `Vilenkin.fejerMeanKernel_radix_of_mem`, `Vilenkin.norm_fejerMeanKernel_radix_of_mem`, `Vilenkin.radix_sq_div_four_le_of_mem`, `Vilenkin.one_le_radix_mul_norm_fejerMeanKernel_of_mem`: diagonal evaluation `K_{M_A}(z) = (M_A - 1) / 2` on `zeroCylinder m A`.
- `Vilenkin.fejerMeanKernel_radix_gat`, `Vilenkin.fejerMeanKernel_radix_of_notMem_sub`, `Vilenkin.fejerMeanKernel_radix_of_mem_sub`: Gát's explicit formula for `K_{M_A}(z)` on `I_t \ I_{t + 1}` for `t < A`.
- `Vilenkin.norm_one_sub_rademacher_ge`, `Vilenkin.four_div_le_norm_one_sub_rademacher`, `Vilenkin.norm_fejerMeanKernel_radix_le_of_notMem`, `Vilenkin.norm_fejerMeanKernel_radix_le`, `Vilenkin.one_le_radix_one_mul_norm_fejerMeanKernel`: Jordan's lower bound on `‖1 - r_t(z)‖` and sharp pointwise bounds on `‖K_{M_A}(z)‖`.

**Literature-linked results**

- *theorem, exact match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.Vilenkin.FejerMeanKernel: Vilenkin mixed-radix index length and Gat's closed-form representation for Vilenkin-Fejer kernels. (45 declarations; Gát 1999; Gát 2003; Simon 2000)

**Sources**: [Golubov, Efimov & Skvortsov 1991](https://doi.org/10.1007/978-94-011-3288-6), *Walsh Series and Transforms*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Gát 1999](https://doi.org/10.1006/jath.1999.3346), *Pointwise Convergence of the Fejér Means of Functions on Unbounded Vilenkin Groups*; [Gát 2003](https://doi.org/10.1016/s0021-9045(03)00075-3), *Cesàro means of integrable functions with respect to unbounded Vilenkin systems*; [Simon 2000](https://doi.org/10.1006/jmaa.2000.6732), *Strong Convergence Theorem for Vilenkin-Fourier Series*


### Vilenkin Filtration, Martingales, Hardy Spaces, and $p$-Atoms

`PaperLib.Analysis.Vilenkin.Filtration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Vilenkin/Filtration.lean) · 94 public theorems · 11 definitions · 955 lines

Martingale theory on compact Vilenkin groups $G_m = \prod_{k \in \mathbb{N}} \mathbb{Z}_{m_k}$: the Vilenkin filtration $(\mathcal{F}_n)_{n \ge 0}$, interval-averaging conditional expectations, child-average martingale criteria, Hardy spaces $H_p(G_m)$, and Vilenkin $p$-atoms.

**Main declarations**

- `VilenkinHarmonic.vilenkinMeasurableSpace`, `VilenkinHarmonic.vilenkinFiltration`: level-`n` Vilenkin $\sigma$-algebra, prefix projection pullback, constancy iff, and filtration.
- `VilenkinHarmonic.vilenkinIntervalAvg`, `VilenkinHarmonic.condExp_vilenkinFiltration_ae_eq`, `VilenkinHarmonic.martingale_vilenkinIntervalAvg`, `VilenkinHarmonic.martingale_vilenkinFiltration_iff`: interval averages, conditional expectation bridge, and child-average martingale criterion.
- `VilenkinHarmonic.vilenkinMartingaleMax`, `VilenkinHarmonic.eVilenkinHardyNorm`, `VilenkinHarmonic.vilenkinHardyNorm`, `VilenkinHarmonic.MemVilenkinHardy`, `VilenkinHarmonic.IsMeanZeroVilenkinAtom`, `VilenkinHarmonic.IsSimpleVilenkinAtom`, `VilenkinHarmonic.eVilenkinHardyNorm_vilenkinIntervalAvg_le_one_of_isMeanZeroVilenkinAtom`, `VilenkinHarmonic.eVilenkinHardyNorm_vilenkinIntervalAvg_le_one_of_isSimpleVilenkinAtom`: maximal function, Hardy space $H_p(G_m)$, $p$-atoms, $H_p$ norm $\le 1$, and summability.

**Literature-linked results**

- *theorem, exact match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.Vilenkin.Filtration: dyadic-radix cylinder filtrations, conditional expectations, martingales, and Hardy spaces on Vilenkin groups. (94 declarations; Coifman & Weiss 1977; Fujii 1979; Young 1976)

**Sources**: [Weisz 1994](https://doi.org/10.1007/bfb0073448), *Martingale Hardy Spaces and their Applications in Fourier Analysis*; [Persson, Tephnadze & Weisz 2022](https://doi.org/10.1007/978-3-031-14459-2), *Martingale Hardy Spaces and Summability of One-Dimensional Vilenkin-Fourier Series*; [Coifman & Weiss 1977](https://doi.org/10.1090/s0002-9904-1977-14325-5), *Extensions of Hardy spaces and their use in analysis*; [Fujii 1979](https://doi.org/10.1090/s0002-9939-1979-0539641-9), *A maximal inequality for H1-functions on a generalized Walsh-Paley group*; [Young 1976](https://doi.org/10.1090/s0002-9947-1976-0394022-8), *Mean convergence of generalized Walsh-Fourier series*


### Vilenkin Characters, Fourier Series, and Dirichlet and Fejér Kernels

`PaperLib.Analysis.Vilenkin.Fourier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Vilenkin/Fourier.lean) · 90 public theorems · 9 definitions · 1,034 lines

Harmonic analysis on the compact Vilenkin group $G_m = \prod_{k \in \mathbb{N}} \mathbb{Z}_{m_k}$ with normalized Haar probability measure $\mu = \text{vilenkinMeasure } m$: generalized Rademacher functions $r_k$, mixed-radix Vilenkin characters $\psi_n$, completeness of the Vilenkin orthonormal basis in $L^2(G_m, \mu; \mathbb{C})$, Fourier coefficients, partial sums, Fejér means, Dirichlet and Fejér kernels, convolution formulas, conditional expectation at generalized moduli $M_n$, and Paley shifted Dirichlet kernel identities.

**Main declarations**

- `VilenkinHarmonic.vilenkinRademacher`, `VilenkinHarmonic.vilenkinChar`: generalized Rademacher functions $r_k(x)$ and Vilenkin characters $\psi_n(x) = \prod_{k \in \mathbb{N}} r_k(x)^{n_k}$.
- `VilenkinHarmonic.sum_zmod_exp_pow`, `VilenkinHarmonic.integral_vilenkinChar`, `VilenkinHarmonic.integral_vilenkinChar_mul_star`: cyclic root-of-unity orthogonality on `ZMod (m k)` and Haar orthogonality of the Vilenkin system.
- `VilenkinHarmonic.vilenkinCharL2`, `VilenkinHarmonic.orthonormal_vilenkinCharL2`, `VilenkinHarmonic.vilenkinHilbertBasis`: $L^2(G_m)$ character family, orthonormality, completeness, $L^2$ partial-sum convergence, and Parseval's identity.
- `VilenkinHarmonic.vilenkinFourierCoeff`, `VilenkinHarmonic.vilenkinPartialSum`, `VilenkinHarmonic.vilenkinFejerMean`, `VilenkinHarmonic.vilenkinDirichletKernel`, `VilenkinHarmonic.vilenkinFejerKernel`: Fourier operators and kernels, convolution formulas, exact evaluation $D_{M_n} = M_n \mathbf{1}_{I_n}$, interval averaging, and shifted identities.

**Literature-linked results**

- *theorem, exact match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.Vilenkin.Fourier: Vilenkin character orthogonality, Dirichlet partial sums, Fourier coefficients, and L^2 completeness. (90 declarations; Fine 1949; Young 1976; Gosselin 1973)

**Sources**: [Golubov, Efimov & Skvortsov 1991](https://doi.org/10.1007/978-94-011-3288-6), *Walsh Series and Transforms*; [Folland 2015](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*; [Fine 1949](https://doi.org/10.1090/s0002-9947-1949-0032833-2), *On the Walsh functions*; [Chrestenson 1955](https://doi.org/10.2140/pjm.1955.5.17), *A class of generalized Walsh functions*; [Watari 1958](https://doi.org/10.2748/tmj/1178244661), *On generalized Walsh Fourier series*; [Young 1976](https://doi.org/10.1090/s0002-9947-1976-0394022-8), *Mean convergence of generalized Walsh-Fourier series*; [Gosselin 1973](https://doi.org/10.1090/s0002-9947-1973-0352883-x), *Almost everywhere convergence of Vilenkin-Fourier series*


### Vilenkin Groups, Haar Product Measure, Cylinders, and Generalized Radix Systems

`PaperLib.Analysis.Vilenkin.Group` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Vilenkin/Group.lean) · 75 public theorems · 9 definitions · 1,006 lines

Flags: 1 formalization caveat

This module develops the foundational structure of Vilenkin groups $G_m = \prod_{k = 0}^\infty \mathbb{Z}/m_k\mathbb{Z}$ for a sequence of bases $m : \mathbb{N} \to \mathbb{N}$ satisfying $m_k \ge 2$, together with generalized radix representations, normalized Haar product measures, clopen cylinder neighborhoods, Vilenkin intervals, and finite-coordinate integration formulas.

**Main declarations**

- `Vilenkin.radix`, `Vilenkin.digit`, `Vilenkin.IsBounded`: generalized radix sequence $M_0 = 1$, $M_{k + 1} = m_k M_k$, base-$m$ digits $n_k = \lfloor n / M_k \rfloor \bmod m_k$, and boundedness of the defining sequence $m$.
- `Vilenkin.Group`: the compact abelian topological group $\prod_{k = 0}^\infty \mathbb{Z}/m_k\mathbb{Z}$.
- `Vilenkin.haarMeasure`, `Vilenkin.isProbabilityMeasure_haarMeasure`, `Vilenkin.isAddLeftInvariant_haarMeasure`, `Vilenkin.isNegInvariant_haarMeasure`, `Vilenkin.isOpenPosMeasure_haarMeasure`, `Vilenkin.isAddHaarMeasure_haarMeasure`: the normalized Haar product probability measure on `Vilenkin.Group m` and its translation-invariance integration lemmas `Vilenkin.integral_add_left_eq_self`, `Vilenkin.integral_sub_left_eq_self`, and `Vilenkin.integral_neg_eq_self`.
- `Vilenkin.cylinder`, `Vilenkin.zeroCylinder`, `Vilenkin.basisElem`, `Vilenkin.interval`: clopen cylinder neighborhoods $I_n(x)$ of Haar measure $M_n^{-1}$, zero-centered cylinders $I_n$, coordinate basis elements $e_n$, and Vilenkin intervals $I_n(x, U)$.
- `Vilenkin.integrable_of_dependsOn_range`, `Vilenkin.integral_of_dependsOn_range`, `Vilenkin.integral_eq_sum_succ_of_dependsOn_range`, `Vilenkin.setIntegral_cylinder_of_dependsOn_range`, `Vilenkin.setIntegral_zeroCylinder_of_dependsOn_range`: integrability and finite-sum integration identities for functions depending on finitely many coordinates.
- `Vilenkin.radix_const_two`, `Vilenkin.isBounded_const_two`: specialization to the Walsh--Paley sequence $m \equiv 2$.

**Literature-linked results**

- *theorem, exact match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.Vilenkin.Group: compact Vilenkin group structure, Haar product probability measures, and cylinder-set volume formulas. (80 declarations; Fine 1949; Watari 1958)

**Sources**: [Golubov, Efimov & Skvortsov 1991](https://doi.org/10.1007/978-94-011-3288-6), *Walsh Series and Transforms*; [Taibleson 2015](https://doi.org/10.1515/9781400871339), *Fourier Analysis on Local Fields*; [Fine 1949](https://doi.org/10.1090/s0002-9947-1949-0032833-2), *On the Walsh functions*; [Chrestenson 1955](https://doi.org/10.2140/pjm.1955.5.17), *A class of generalized Walsh functions*; [Watari 1958](https://doi.org/10.2748/tmj/1178244661), *On generalized Walsh Fourier series*


### Dyadic Partition Intervals, Vilenkin Atoms, and the Atomic Hardy Space $H_1(G_m)$

`PaperLib.Analysis.Vilenkin.HardySpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Vilenkin/HardySpace.lean) · 88 public theorems · 14 definitions · 1,342 lines

This module develops dyadic subintervals of `{0, ..., M - 1}`, Vilenkin intervals on `Vilenkin.Group m`, Vilenkin $(1, \infty)$-atoms `IsAtom`, atomic decompositions `IsHardyDecomp`, membership `MemHardyOne`, the extended atomic Hardy norm `eHardyOneNorm`, the complex Banach space `HardyOne m hm`, boundedness of radix-scale Fourier partial sums `S_{M_k}` on `HardyOne m hm`, and non-vacuity witnesses.

**Main declarations**

- `Vilenkin.IsDyadicSubinterval`, `Vilenkin.iterateHalf`, `Vilenkin.iterate_half_dyadicSubinterval`, `Vilenkin.exists_dyadicSubinterval_prefix_len`: inductive dyadic partition intervals of `{0, ..., M - 1}` and prefix-bisection bounds.
- `Vilenkin.IsVilenkinInterval`, `Vilenkin.isVilenkinInterval_cylinder`, `Vilenkin.isVilenkinInterval_zeroCylinder`, `Vilenkin.isVilenkinInterval_cylinder_dichotomy`: Vilenkin intervals `I_n(x, [a, b))`, measurability, positive finite Haar measure, and the cylinder dichotomy at smaller and larger scales.
- `Vilenkin.IsAtom`, `Vilenkin.IsAtom.eLpNorm_one_le`, `Vilenkin.IsAtom.integral_norm_le_one`, `Vilenkin.isAtom_rademacher_mul_dirichletKernel_radix`, `Vilenkin.IsAtom.partialSum_radix`: Vilenkin atoms (`a ≡ 1` or mean-zero `L^∞`-normalized interval atoms), uniform `L¹` bounds, elementary Rademacher–Dirichlet atoms, and atom preservation under `S_{M_k}`.
- `Vilenkin.IsHardyDecomp`, `Vilenkin.MemHardyOne`, `Vilenkin.eHardyOneNorm`, `Vilenkin.eLpNorm_one_le_eHardyOneNorm`, `Vilenkin.memHardyOne_tsum_of_summable`, `Vilenkin.partialSum_radix_memHardyOne`, `Vilenkin.eHardyOneNorm_partialSum_radix_le`: complex countable atomic decompositions, `L¹` embedding, series completeness, and radix partial-sum contraction.
- `Vilenkin.HardyOne`, `Vilenkin.HardyOne.toLpCLM`, `Vilenkin.HardyOne.partialSumRadix`, `Vilenkin.HardyOne.tsum_of_summable`, `Vilenkin.HardyOne.constOne`, `Vilenkin.HardyOne.rademacherZero`: the complex Banach space `H_1(G_m)` with `CompleteSpace`, continuous `S_{M_k}` operators, and unit-norm witnesses.

**Literature-linked results**

- *theorem, exact match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.Vilenkin.HardySpace: dyadic partition intervals, Vilenkin H^1 atoms, and atomic decomposition of Vilenkin Hardy spaces. (88 declarations; Coifman & Weiss 1977; Fujii 1979; Simon 2000)

**Sources**: [Weisz 1994](https://doi.org/10.1007/bfb0073448), *Martingale Hardy Spaces and their Applications in Fourier Analysis*; [Stein & Weiss 1972](https://doi.org/10.1515/9781400883899), *Introduction to Fourier Analysis on Euclidean Spaces (PMS-32)*; [Coifman & Weiss 1977](https://doi.org/10.1090/s0002-9904-1977-14325-5), *Extensions of Hardy spaces and their use in analysis*; [Fujii 1979](https://doi.org/10.1090/s0002-9939-1979-0539641-9), *A maximal inequality for H1-functions on a generalized Walsh-Paley group*; [Simon 2000](https://doi.org/10.1006/jmaa.2000.6732), *Strong Convergence Theorem for Vilenkin-Fourier Series*


### Vilenkin Lebesgue Constants, Cyclic Dirichlet Kernel Bounds, and Cesàro Averages

`PaperLib.Analysis.Vilenkin.LebesgueConstants` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Vilenkin/LebesgueConstants.lean) · 29 public theorems · 4 definitions · 1,326 lines

This module develops the theory of Lebesgue constants $L_n = \|D_n\|_{L^1(G_m)}$ for the Vilenkin Dirichlet kernels on `Vilenkin.Group m`, cyclic Dirichlet kernel estimates on `ZMod M`, the uniform logarithmic upper bound $L_n \le C \log n$, and the two-sided Cesàro average estimate $c_1 \log n \le \frac{1}{n} \sum_{k = 1}^n L_k \le c_2 \log n$ for $n \ge 2$.

**Main declarations**

- `Vilenkin.lebesgueConst`: the $n$-th Vilenkin Lebesgue constant `∫ x, ‖dirichletKernel m n x‖ ∂haarMeasure m hm`, with `lebesgueConst_def`, `lebesgueConst_zero`, `lebesgueConst_one`, `lebesgueConst_radix`, `lebesgueConst_nonneg`, `one_le_lebesgueConst`, `eLpNorm_dirichletKernel`, and `integral_norm_partialSum_le_lebesgueConst`.
- `Vilenkin.cyclicDirichletKernel`: the 1D cyclic Dirichlet kernel on `ZMod M`, together with `Vilenkin.norm_sum_rademacher_pow_integral` and the uniform 1D logarithmic upper bounds `Vilenkin.inv_mul_sum_norm_sum_stdAddChar_le_log` and `Vilenkin.inv_mul_sum_norm_cyclicDirichletKernel_le_log`.
- `Vilenkin.lebesgueConstUpperConst`, `Vilenkin.lebesgueConst_le_upperConst_mul_log`, `Vilenkin.lebesgueConst_le_log`: uniform logarithmic upper bound $L_n \le C \log n$ for all bases `m` (`∀ k, 2 ≤ m k`) and `n ≥ 2`.
- `Vilenkin.lebesgueConstCesaroLowerConst`, `Vilenkin.lebesgueConst_cesaro_lower`, `Vilenkin.lebesgueConst_cesaro_bounds`: uniform two-sided Cesàro average bounds for `n⁻¹ * ∑ k ∈ Finset.Icc 1 n, lebesgueConst m hm k` (`n ≥ 2`).

**Literature-linked results**

- *theorem, exact match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.Vilenkin.LebesgueConstants: cyclic Dirichlet kernels and sharp logarithmic growth and Cesaro lower bounds for Vilenkin Lebesgue constants. (29 declarations; Fine 1949; Paley 1932; Watari 1958; Gát 1993)

**Sources**: [Golubov, Efimov & Skvortsov 1991](https://doi.org/10.1007/978-94-011-3288-6), *Walsh Series and Transforms*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Fine 1949](https://doi.org/10.1090/s0002-9947-1949-0032833-2), *On the Walsh functions*; [Paley 1932](https://doi.org/10.1112/plms/s2-34.1.241), *A Remarkable Series of Orthogonal Functions (I)*; [Watari 1958](https://doi.org/10.2748/tmj/1178244661), *On generalized Walsh Fourier series*; [Gát 1993](https://doi.org/10.1007/bf01872107), *Investigations of certain operators with respect to the Vilenkin system*


### Vilenkin Martingale Fourier Series, Fejér Means, and Atomic Commutation

`PaperLib.Analysis.Vilenkin.MartingaleFourier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Vilenkin/MartingaleFourier.lean) · 69 public theorems · 4 definitions · 823 lines

Harmonic analysis of Vilenkin martingales on the compact Vilenkin group $G_m = \prod_{k \in \mathbb{N}} \mathbb{Z}_{m_k}$ equipped with normalized Haar probability measure `vilenkinMeasure m` and the Vilenkin filtration `vilenkinFiltration m`: identification of modulus partial sums $S_{M_n} f$ with interval averages, stabilization of Fourier coefficients along Vilenkin martingales, martingale partial sums $S_n f$, Fejér means $\sigma_n f$, and maximal Fejér operator $\sigma^* f$, exact recovery $S_{M_k} f = f^{(k)}$, $L^1$ agreement, low-frequency vanishing and translation equivariance for Vilenkin $p$-atoms, and termwise commutation on simple $p$-atomic series.

**Main declarations**

- `VilenkinHarmonic.vilenkinPartialSum_vilenkinModulus_eq_vilenkinIntervalAvg`, `VilenkinHarmonic.martingale_vilenkinPartialSum_vilenkinModulus`: bridge identifying $S_{M_n} f$ with `vilenkinIntervalAvg m n f` and its martingale property.
- `VilenkinHarmonic.measurable_vilenkinMeasurableSpace_vilenkinChar_of_lt`, `VilenkinHarmonic.vilenkinFourierCoeff_vilenkinIntervalAvg_eq_of_lt`, `VilenkinHarmonic.vilenkinMartingale_vilenkinFourierCoeff_eq_of_lt`: $\mathcal{F}_k$-measurability of $\psi_i$ for $i < M_k$ and stabilization of martingale Fourier coefficients.
- `VilenkinHarmonic.vilenkinMartingaleFourierCoeff`, `VilenkinHarmonic.vilenkinMartingalePartialSum`, `VilenkinHarmonic.vilenkinMartingaleFejerMean`, `VilenkinHarmonic.vilenkinMartingaleFejerMax`: martingale Fourier coefficients $\widehat{f}(i)$, partial sums $S_n f$, Fejér means $\sigma_n f$, and maximal Fejér operator $\sigma^* f$, together with stabilization, exact recovery $S_{M_k} f = f^{(k)}$, linearity, $L^1$ agreement, and constant-martingale evaluations.
- `VilenkinHarmonic.vilenkinFourierCoeff_eq_zero_of_lt_of_support_vilenkinInterval`, `VilenkinHarmonic.vilenkinPartialSum_eq_zero_of_le_of_support_vilenkinInterval`, `VilenkinHarmonic.vilenkinFejerMean_eq_zero_of_le_succ_of_support_vilenkinInterval`, `VilenkinHarmonic.vilenkinPartialSum_comp_add_right`, `VilenkinHarmonic.vilenkinFejerMean_comp_add_right`, `VilenkinHarmonic.isMeanZeroVilenkinAtom_comp_add_of_support`: low-frequency vanishing and translation equivariance of Fourier operators and mean-zero $p$-atoms.
- `VilenkinHarmonic.summable_mul_vilenkinPartialSum_of_isSimpleVilenkinAtom`, `VilenkinHarmonic.vilenkinMartingalePartialSum_eq_tsum_of_isSimpleVilenkinAtom`, `VilenkinHarmonic.summable_mul_vilenkinFejerMean_of_isSimpleVilenkinAtom`, `VilenkinHarmonic.vilenkinMartingaleFejerMean_eq_tsum_of_isSimpleVilenkinAtom`, `VilenkinHarmonic.vilenkinMartingaleFejerMax_le_tsum_of_isSimpleVilenkinAtom`: termwise commutation and $\sigma$-sublinearity on simple $p$-atomic series ($0 < p \le 1$).

**Literature-linked results**

- *theorem, close match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.Vilenkin.MartingaleFourier: Vilenkin martingale Fourier partial sums, Fejer means, and maximal Hardy-space boundedness estimates. (69 declarations; Tephnadze 2012; Tephnadze 2013; Persson & Tephnadze 2015)

**Sources**: [Weisz 1994](https://doi.org/10.1007/bfb0073448), *Martingale Hardy Spaces and their Applications in Fourier Analysis*; [Persson, Tephnadze & Weisz 2022](https://doi.org/10.1007/978-3-031-14459-2), *Martingale Hardy Spaces and Summability of One-Dimensional Vilenkin-Fourier Series*; [Tephnadze 2012](https://doi.org/10.1556/sscmath.2011.1187), *Fejér means of Vilenkin-Fourier series*; [Tephnadze 2013](https://doi.org/10.7153/mia-16-23), *On the maximal operators of Vilenkin-Fejér means on Hardy spaces*; [Persson & Tephnadze 2015](https://doi.org/10.1007/s00009-015-0565-8), *A Sharp Boundedness Result Concerning Some Maximal Operators of Vilenkin-Fejér Means*


### Weisz's Atomic Decomposition for Vilenkin Martingale Hardy Spaces $H_p(G_m)$

`PaperLib.Analysis.Vilenkin.MartingaleHardy.Atomic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Vilenkin/MartingaleHardy/Atomic.lean) · 6 public theorems · 5 definitions · 1,251 lines

This module proves Weisz's atomic decomposition theorem for Vilenkin martingale Hardy spaces `H_p(G_m)` (`0 < p ≤ 1`) on bounded Vilenkin groups:

- Sufficiency: every `\ell^p`-summable combination of `p`-atoms defines a martingale in `MemMartingaleHardy m hm p` with `\int (f^*)^p\,d\mu \le \sum_k \|\mu_k\|^p`.
- Necessity: via the predictable majorant and stopped martingales along dyadic level sets, every `f ∈ H_p(G_m)` admits a `p`-atomic decomposition `f_n = \sum_k \mu_k S_{M_n} a_k` with `\sum_k \|\mu_k\|^p \le C \int (f^*)^p\,d\mu` (and mean-zero `p`-atoms when `f_0 = 0`).

**Main declarations**

- `Vilenkin.lintegral_martingaleMaximal_partialSum_radix_le_one`, `Vilenkin.memMartingaleHardy_of_atomic`, `Vilenkin.memMartingaleHardy_of_meanZeroAtomic`: atomic `H_p(G_m)` quasinorm bounds and sufficiency of `p`-atomic decompositions.
- `Vilenkin.exists_meanZeroAtomicDecomp_of_fzero`, `Vilenkin.exists_atomicDecomp_of_memMartingaleHardy`, `Vilenkin.memMartingaleHardy_iff_atomic`: Weisz's atomic decomposition theorem and characterization for $H_p(G_m)$ ($0 < p \le 1$).

**Literature-linked results**

- *theorem, close match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.Vilenkin.MartingaleHardy.Atomic: atomic decomposition of Vilenkin martingale Hardy spaces via predictable stopping times. (6 declarations; Coifman & Weiss 1977; Tephnadze 2013; Baramidze, Persson, Tephnadze & Wall 2016)

**Sources**: [Weisz 1994](https://doi.org/10.1007/bfb0073448), *Martingale Hardy Spaces and their Applications in Fourier Analysis*; [Persson, Tephnadze & Weisz 2022](https://doi.org/10.1007/978-3-031-14459-2), *Martingale Hardy Spaces and Summability of One-Dimensional Vilenkin-Fourier Series*; [Coifman & Weiss 1977](https://doi.org/10.1090/s0002-9904-1977-14325-5), *Extensions of Hardy spaces and their use in analysis*; [Tephnadze 2013](https://doi.org/10.7153/mia-16-23), *On the maximal operators of Vilenkin-Fejér means on Hardy spaces*; [Baramidze, Persson, Tephnadze & Wall 2016](https://doi.org/10.1186/s13660-016-1182-1), *Sharp Hp - Lp type inequalities of weighted maximal operators of Vilenkin-Norlund means*


### Vilenkin Cylinder Filtration, Martingale Fourier Analysis, and Martingale Hardy Spaces

`PaperLib.Analysis.Vilenkin.MartingaleHardy.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Vilenkin/MartingaleHardy/Basic.lean) · 33 public theorems · 10 definitions · 490 lines

This module defines the canonical cylinder filtration `\mathcal{F}_n` on Vilenkin groups `Vilenkin.Group m`, identifies conditional expectations `\mathbb{E}[\,\cdot \mid \mathcal{F}_n]` with radix partial sums `S_{M_n}`, develops martingale Vilenkin--Fourier coefficients, partial sums, and Fej\'er means, and defines the martingale Hardy spaces `H_p(G_m)` and Vilenkin `p`-atoms.

**Main declarations**

- `Vilenkin.cylinderFiltration`, `Vilenkin.cylinderFiltration_le`, `Vilenkin.stronglyMeasurable_cylinderFiltration_iff_dependsOn`, `Vilenkin.measurableSet_cylinder_fil`, `Vilenkin.condExp_cylinderFiltration_eq_partialSum_radix`, `Vilenkin.isMartingale_partialSum_radix`, `Vilenkin.eq_of_ae_eq_of_dependsOn`, `Vilenkin.martingale_partialSum_radix_eq`: the cylinder filtration `\mathcal{F}_n` and martingale characterization via radix partial sums.
- `Vilenkin.martingaleFourierCoeff`, `Vilenkin.martingaleFourierCoeff_eq_of_lt_radix`, `Vilenkin.tendsto_fourierCoeff_martingale`, `Vilenkin.martingaleFourierCoeff_partialSum_radix`, `Vilenkin.martingalePartialSum`, `Vilenkin.martingaleFejerMean`, `Vilenkin.fejerMaximal`, `Vilenkin.martingalePartialSum_eq_partialSum`: martingale Vilenkin--Fourier coefficients, partial sums, Fej\'er means, and Fej\'er maximal function.
- `Vilenkin.martingaleMaximal`, `Vilenkin.eMartingaleHardyNorm`, `Vilenkin.MemMartingaleHardy`, `Vilenkin.IsMeanZeroPAtom`, `Vilenkin.IsPAtom`: martingale maximal function $f^*$, martingale Hardy spaces $H_p(G_m)$, and $p$-atoms.

**Literature-linked results**

- *theorem, exact match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.Vilenkin.MartingaleHardy.Basic: cylinder filtrations, Vilenkin martingale partial sums, Fejer means, and H_p martingale Hardy quasi-norms. (33 declarations; Coifman & Weiss 1977; Fine 1949; Young 1976)

**Sources**: [Weisz 1994](https://doi.org/10.1007/bfb0073448), *Martingale Hardy Spaces and their Applications in Fourier Analysis*; [Golubov, Efimov & Skvortsov 1991](https://doi.org/10.1007/978-94-011-3288-6), *Walsh Series and Transforms*; [Coifman & Weiss 1977](https://doi.org/10.1090/s0002-9904-1977-14325-5), *Extensions of Hardy spaces and their use in analysis*; [Fine 1949](https://doi.org/10.1090/s0002-9947-1949-0032833-2), *On the Walsh functions*; [Young 1976](https://doi.org/10.1090/s0002-9947-1976-0394022-8), *Mean convergence of generalized Walsh-Fourier series*


### Weisz's $(H_{1/2}, \mathrm{weak}\text{-}L_{1/2})$ Theorem for Vilenkin–Fejér Maximal Operators

`PaperLib.Analysis.Vilenkin.MartingaleHardy.FejerMaximal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Vilenkin/MartingaleHardy/FejerMaximal.lean) · 1 public theorems · 0 definitions · 154 lines

Weisz's $(H_{1/2}, \mathrm{weak}\text{-}L_{1/2})$ boundedness theorem for the Vilenkin--Fejér maximal operator `Vilenkin.fejerMaximal` on bounded Vilenkin groups (`Vilenkin.fejerMaximal_weakLp_half_le`).

**Main declarations**

- `Vilenkin.fejerMaximal_weakLp_half_le`: Weisz's $(H_{1/2}, \mathrm{weak}\text{-}L_{1/2})$ theorem for all martingales $f \in H_{1/2}(G_m)$ on bounded Vilenkin groups.

**Literature-linked results**

- *theorem, exact match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.Vilenkin.MartingaleHardy.FejerMaximal: Weisz weak-type (H_{1/2}, weak-L_{1/2}) maximal inequality for Vilenkin-Fejer means. (1 declaration; Tephnadze 2013; Persson & Tephnadze 2015; Baramidze, Persson, Tephnadze & Wall 2016)

**Sources**: [Weisz 1994](https://doi.org/10.1007/bfb0073448), *Martingale Hardy Spaces and their Applications in Fourier Analysis*; [Persson, Tephnadze & Weisz 2022](https://doi.org/10.1007/978-3-031-14459-2), *Martingale Hardy Spaces and Summability of One-Dimensional Vilenkin-Fourier Series*; [Tephnadze 2013](https://doi.org/10.7153/mia-16-23), *On the maximal operators of Vilenkin-Fejér means on Hardy spaces*; [Persson & Tephnadze 2015](https://doi.org/10.1007/s00009-015-0565-8), *A Sharp Boundedness Result Concerning Some Maximal Operators of Vilenkin-Fejér Means*; [Baramidze, Persson, Tephnadze & Wall 2016](https://doi.org/10.1186/s13660-016-1182-1), *Sharp Hp - Lp type inequalities of weighted maximal operators of Vilenkin-Norlund means*


### Vilenkin Fejér Coordinate Shells, $L_{3/4}$ Tail Estimates, and Extended Weak-$L_p$ Quasinorms

`PaperLib.Analysis.Vilenkin.MartingaleHardy.FejerShells` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Vilenkin/MartingaleHardy/FejerShells.lean) · 22 public theorems · 2 definitions · 730 lines

Pointwise off-origin bounds for Vilenkin Dirichlet and Fejér kernels, coordinate shell measure estimates, mean-zero cylinder-supported $L_{3/4}$ tail bounds for `Vilenkin.fejerMaximal`, and the extended $\mathrm{weak}\text{-}L_p(G_m)$ quasinorm `Vilenkin.eWeakLpNorm`.

**Main declarations**

- `Vilenkin.norm_dirichletKernel_le_radix_of_notMem_zeroCylinder`, `Vilenkin.norm_fejerKernel_le_radix_of_notMem_zeroCylinder`, `Vilenkin.sum_dirichletKernel_radix_succ_eq_zero_of_notMem_of_ne`, `Vilenkin.dirichletKernel_add_mul_radix_of_notMem_zeroCylinder`, `Vilenkin.norm_sum_dirichletKernel_le_radix_mul_radix`, `Vilenkin.norm_fejerKernel_le_radix_mul_radix_div`: Paley and off-origin shell kernel bounds.
- `Vilenkin.fejerShell`, `Vilenkin.fejerShell_def`, `Vilenkin.mem_fejerShell_iff`, `Vilenkin.measurableSet_fejerShell`, `Vilenkin.notMem_zeroCylinder_of_mem_fejerShell`, `Vilenkin.haarMeasure_fejerShell_le`: Fejér coordinate shells and their Haar measures.
- `Vilenkin.eWeakLpNorm`, `Vilenkin.eWeakLpNorm_def`, `Vilenkin.le_eWeakLpNorm`, `Vilenkin.eWeakLpNorm_le_iff`, `Vilenkin.eWeakLpNorm_mono`, `Vilenkin.eWeakLpNorm_const_mul_le`, `Vilenkin.eWeakLpNorm_rpow`: extended $\mathrm{weak}\text{-}L_p$ quasinorm API.
- `Vilenkin.martingaleFejerMean_partialSum_radix`, `Vilenkin.fejerMean_eq_zero_of_support_subset_cylinder`, `Vilenkin.norm_fejerMean_le_of_sub_mem_fejerShell`, `Vilenkin.norm_fejerMean_le_of_sub_mem_fejerShell_of_ne`, `Vilenkin.setLIntegral_fejerMaximal_rpow_compl_cylinder_le`: mean-zero cylinder-supported $L_{3/4}$ tail estimate.

**Literature-linked results**

- *theorem, close match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.Vilenkin.MartingaleHardy.FejerShells: Vilenkin-Fejer coordinate shell decompositions and L_{3/4} off-origin kernel bounds. (22 declarations; Tephnadze 2012; Blahota & Tephnadze 2014; Persson, Tephnadze & Wall 2014)

**Sources**: [Persson, Tephnadze & Weisz 2022](https://doi.org/10.1007/978-3-031-14459-2), *Martingale Hardy Spaces and Summability of One-Dimensional Vilenkin-Fourier Series*; [Golubov, Efimov & Skvortsov 1991](https://doi.org/10.1007/978-94-011-3288-6), *Walsh Series and Transforms*; [Tephnadze 2012](https://doi.org/10.1556/sscmath.2011.1187), *Fejér means of Vilenkin-Fourier series*; [Blahota & Tephnadze 2014](https://doi.org/10.5486/pmd.2014.5896), *Strong convergence theorem for Vilenkin--Fejer means*; [Persson, Tephnadze & Wall 2014](https://doi.org/10.1007/s00041-014-9345-2), *Maximal Operators of Vilenkin-Nörlund Means*


### Dyadic Stopping-Time Martingale Decomposition for Fejér Maximal Weak-$L_{1/2}$ Bounds

`PaperLib.Analysis.Vilenkin.MartingaleHardy.StoppingMartingale` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Vilenkin/MartingaleHardy/StoppingMartingale.lean) · 1 public theorems · 5 definitions · 788 lines

Dyadic level-set stopping-time martingale decomposition and Weisz's $(H_{1/2}, \mathrm{weak}\text{-}L_{1/2})$ inequality for martingales vanishing at $0$ on bounded Vilenkin groups (`Vilenkin.fejerMaximal_weakLp_half_of_zero`).

**Main declarations**

- `Vilenkin.fejerMaximal_weakLp_half_of_zero`: Weisz's $(H_{1/2}, \mathrm{weak}\text{-}L_{1/2})$ inequality for martingales $g$ with $g^{(0)} = 0$.

**Literature-linked results**

- *theorem, close match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.Vilenkin.MartingaleHardy.StoppingMartingale: dyadic level-set stopping-time martingale decompositions for Vilenkin Hardy spaces. (1 declaration; Coifman & Weiss 1977; Tephnadze 2013; Fujii 1979)

**Sources**: [Weisz 1994](https://doi.org/10.1007/bfb0073448), *Martingale Hardy Spaces and their Applications in Fourier Analysis*; [Persson, Tephnadze & Weisz 2022](https://doi.org/10.1007/978-3-031-14459-2), *Martingale Hardy Spaces and Summability of One-Dimensional Vilenkin-Fourier Series*; [Coifman & Weiss 1977](https://doi.org/10.1090/s0002-9904-1977-14325-5), *Extensions of Hardy spaces and their use in analysis*; [Tephnadze 2013](https://doi.org/10.7153/mia-16-23), *On the maximal operators of Vilenkin-Fejér means on Hardy spaces*; [Fujii 1979](https://doi.org/10.1090/s0002-9939-1979-0539641-9), *A maximal inequality for H1-functions on a generalized Walsh-Paley group*


### Weisz's Weak-Type $(H_{1/2}, L_{1/2, \infty})$ Theorem for Vilenkin Maximal Fejér Operators

`PaperLib.Analysis.Vilenkin.MaximalFejer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Vilenkin/MaximalFejer.lean) · 10 public theorems · 2 definitions · 986 lines

Weak-type $(H_{1/2}(G_m), L_{1/2, \infty}(G_m))$ boundedness of the maximal Vilenkin martingale Fejér operator $\sigma^* f = \sup_{n \in \mathbb{N}} |\sigma_n f|$ on bounded compact Vilenkin groups $G_m = \prod_{k \in \mathbb{N}} \mathbb{Z}_{m_k}$ ($2 \le m_k \le B$): uniform single-atom tail estimates via the disjoint single-jump / two-jump shell partition of $G_m \setminus I_N$ and translated Fejér kernel tail bounds, followed by Weisz stopping-time atomic height splitting and weak-Lorentz quasi-norm boundedness.

**Main declarations**

- `VilenkinHarmonic.vilenkinAtomFejerConst`, `VilenkinHarmonic.vilenkinWeiszFejerConst`: explicit positive constants $C_1(B)$ and $C_{\mathrm{W}}(B)$ governing single simple $(1/2)$-atom tail decay and the global $(H_{1/2}, L_{1/2, \infty})$ bound on bounded Vilenkin groups.
- `VilenkinHarmonic.vilenkinMeasure_vilenkinMartingaleFejerMax_gt_le_of_isSimpleVilenkinAtom`: uniform weak-$(1/2, \infty)$ superlevel bound $\mu(\{\sigma^* a > t\}) \le C_1(B)\,t^{-1/2}$ for every simple Vilenkin $(1/2)$-atom $a$ and $t > 0$.
- `VilenkinHarmonic.mul_vilenkinMeasure_vilenkinMartingaleFejerMax_gt_le`, `VilenkinHarmonic.eLorentzNorm_vilenkinMartingaleFejerMax_le`, `VilenkinHarmonic.memLorentz_vilenkinMartingaleFejerMax`: Weisz's weak-type $(H_{1/2}(G_m), L_{1/2, \infty}(G_m))$ tail inequality, Lorentz $(1/2, \infty)$ quasi-norm inequality $\|\sigma^* f\|_{L_{1/2, \infty}} \le C_{\mathrm{W}}(B)^2\,\|f\|_{H_{1/2}}$, and Lorentz space membership for every $f \in H_{1/2}(G_m)$.
- `VilenkinHarmonic.ternary_weisz_maximalFejer_check`: concrete non-vacuity benchmark on the ternary Vilenkin group $G_{(3, 3, \dots)}$ verifying mean-zero $(1/2)$-atom membership, $H_{1/2}$ membership, $L_{1/2, \infty}$ membership, explicit quasi-norm bound, and nontriviality of $\sigma^*$ on $\psi_1$.

**Literature-linked results**

- *theorem, exact match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.Vilenkin.MaximalFejer: weak-type (H_{1/2}, L_{1/2, infty}) boundedness of the maximal Vilenkin-Fejer operator on bounded Vilenkin groups. (10 declarations; Tephnadze 2013; Persson & Tephnadze 2015; Baramidze, Persson, Tephnadze & Wall 2016)

**Sources**: [Weisz 1994](https://doi.org/10.1007/bfb0073448), *Martingale Hardy Spaces and their Applications in Fourier Analysis*; [Persson, Tephnadze & Weisz 2022](https://doi.org/10.1007/978-3-031-14459-2), *Martingale Hardy Spaces and Summability of One-Dimensional Vilenkin-Fourier Series*; [Tephnadze 2013](https://doi.org/10.7153/mia-16-23), *On the maximal operators of Vilenkin-Fejér means on Hardy spaces*; [Persson & Tephnadze 2015](https://doi.org/10.1007/s00009-015-0565-8), *A Sharp Boundedness Result Concerning Some Maximal Operators of Vilenkin-Fejér Means*; [Baramidze, Persson, Tephnadze & Wall 2016](https://doi.org/10.1186/s13660-016-1182-1), *Sharp Hp - Lp type inequalities of weighted maximal operators of Vilenkin-Norlund means*


### Vilenkin Group Norm, Moduli of Continuity, Lipschitz Classes, and Shift-Integral Estimates

`PaperLib.Analysis.Vilenkin.ModulusContinuity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Vilenkin/ModulusContinuity.lean) · 41 public theorems · 7 definitions · 1,330 lines

Flags: 3 formalization caveats

This module develops the Vilenkin group norm `groupNorm` on `Vilenkin.Group m`, $L^p$ and uniform moduli of continuity `modContLp` and `modContC`, the corresponding Lipschitz classes `IsLipLp` and `IsLipC`, finite-order Vilenkin polynomials `IsVilenkinPoly`, and the Blahota--Nagy shift-integral estimate for `∫ u, r_n(u)^q * g(u) * (f(x - u) - f(x)) dμ(u)` when `g` is a Vilenkin polynomial of order `radix m n`.

**Main declarations**

- `Vilenkin.groupNorm`: the Vilenkin ultrametric group norm `∑' k, (x k).val / radix m (k + 1)` on `Vilenkin.Group m`, together with summability, nonnegativity, cylinder characterizations, and the a.e. strict bound inside `zeroCylinder m n` via `Vilenkin.haarMeasure_singleton_eq_zero`.
- `Vilenkin.lpNorm`: the real-valued $L^p$ norm `(eLpNorm f (ENNReal.ofReal p) μ).toReal` on `Vilenkin.Group m`, with the Bochner--Minkowski integral inequality `Vilenkin.lpNorm_integral_le` proved from `TauCeti.lintegral_Lp_lintegral_le`.
- `Vilenkin.modContLp`, `Vilenkin.modContC`, `Vilenkin.IsLipLp`, `Vilenkin.IsLipC`: $L^p$ and continuous moduli of continuity and Lipschitz classes.
- `Vilenkin.IsVilenkinPoly`, `Vilenkin.isVilenkinPoly_dirichletKernel`, `Vilenkin.isVilenkinPoly_fejerKernel`: finite-order Vilenkin polynomials and membership of Dirichlet and Fej\'er kernels.
- `Vilenkin.lpNorm_integral_rademacher_mul_poly_le`, `Vilenkin.norm_integral_rademacher_mul_poly_le`: Blahota--Nagy $L^p$ and uniform shift-integral estimates against moduli of continuity.

**Literature-linked results**

- *theorem, close match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.Vilenkin.ModulusContinuity: Vilenkin group norms, L^p and uniform moduli of continuity, and quantitative Fejer approximation rates. (41 declarations; Quek & Yap 1980; Gát 2001; Blahota & Gát 2008)

**Sources**: [Golubov, Efimov & Skvortsov 1991](https://doi.org/10.1007/978-94-011-3288-6), *Walsh Series and Transforms*; [Persson, Tephnadze & Weisz 2022](https://doi.org/10.1007/978-3-031-14459-2), *Martingale Hardy Spaces and Summability of One-Dimensional Vilenkin-Fourier Series*; [Quek & Yap 1980](https://doi.org/10.1016/0022-247x(80)90110-9), *Absolute convergence of Vilenkin-Fourier series*; [Gát 2001](https://doi.org/10.4064/sm144-2-1), *On (C,1) summability for Vilenkin-like systems*; [Blahota & Gát 2008](https://doi.org/10.1007/s10496-008-0001-z), *Norm summability of Nörlund logarithmic means on unbounded Vilenkin groups*


### Two-Dimensional Vilenkin Product Fourier Analysis, Square Cylinders, and Bessel Bounds

`PaperLib.Analysis.Vilenkin.ProductFourier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Vilenkin/ProductFourier.lean) · 45 public theorems · 5 definitions · 791 lines

Two-dimensional product Fourier analysis on `Vilenkin.Group m × Group m` with normalized product Haar probability measure `Vilenkin.haarProd m hm`: square cylinders `I_n(x) × I_n(y)`, 2D Vilenkin--Fourier coefficients, rectangular partial sums `S_{M, N}`, Dirichlet kernel convolution, radix-scale conditional averages, $L^2$ orthogonality, and diagonal radix-frequency Bessel inequalities on square cylinders. Following F. Schipp, W. R. Wade, P. Simon, and J. Pál, *Walsh Series: An Introduction to Dyadic Harmonic Analysis* (1990), and F. Weisz, *Summability of Multi-Dimensional Fourier Series and Hardy Spaces* (2002).

**Main declarations**

- `Vilenkin.haarProd`, `Vilenkin.squareCylinder`, `Vilenkin.integral_prod_add_left_eq_self`, `Vilenkin.integral_prod_sub_left_eq_self`.
- `Vilenkin.fourierCoeff2D`, `Vilenkin.fourierCoeff2D_tsum`, `Vilenkin.fourierCoeff2D_prod_vilenkinFun`, `Vilenkin.fourierCoeff2D_eq_zero_of_subset_squareCylinder`.
- `Vilenkin.partialSum2D`, `Vilenkin.partialSum2D_eq_integral_dirichletKernel`, `Vilenkin.partialSum2D_radix_eq_setAverage`, `Vilenkin.integral_norm_partialSum2D_radix_le`, `Vilenkin.partialSum2D_translate`, `Vilenkin.integral_norm_partialSum2D_translate`.
- `Vilenkin.integral_vilenkinFun2D_mul_conj`, `Vilenkin.integral_norm_partialSum2D_sq_le`, `Vilenkin.setIntegral_zeroCylinder_vilenkinFun_mul_conj`, `Vilenkin.bessel_diag_radix_squareCylinder`.

**Literature-linked results**

- *theorem, close match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.Vilenkin.ProductFourier: two-dimensional product Vilenkin-Fourier series, bivariate Dirichlet/Fejer kernels, and L^1 bounds. (48 declarations; Blahota, Gát & Goginava 2007; Gát 2001; Simon 2000)

**Sources**: [Persson, Tephnadze & Weisz 2022](https://doi.org/10.1007/978-3-031-14459-2), *Martingale Hardy Spaces and Summability of One-Dimensional Vilenkin-Fourier Series*; [Golubov, Efimov & Skvortsov 1991](https://doi.org/10.1007/978-94-011-3288-6), *Walsh Series and Transforms*; [Blahota, Gát & Goginava 2007](https://doi.org/10.4064/cm107-2-8), *Maximal operators of Fejér means of double Vilenkin-Fourier series*; [Gát 2001](https://doi.org/10.4064/sm144-2-1), *On (C,1) summability for Vilenkin-like systems*; [Simon 2000](https://doi.org/10.1006/jmaa.2000.6732), *Strong Convergence Theorem for Vilenkin-Fourier Series*


### Two-Dimensional Vilenkin Product Hardy Spaces and Atomic Decompositions

`PaperLib.Analysis.Vilenkin.ProductHardy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Vilenkin/ProductHardy.lean) · 51 public theorems · 8 definitions · 1,459 lines

Flags: 1 formalization caveat

This module develops two-dimensional product Hardy spaces $H_p(G_m \times G_m)$ over Vilenkin groups `Vilenkin.Group m`: the product-base equivalence `(Group m × Group m) ≃ᵐ Group (prodBase m)`, radix-splitting and Bessel helpers, the 2D dyadic maximal function `dyadicMaximal2D`, the extended and real Hardy quasinorms `eHardyNorm2D` and `hardyNorm2D`, Weisz's $H_1$ maximal identity and $L^1 \hookrightarrow H_1$ embedding, and the 2D atomic decomposition for $H_p(G_m \times G_m)$ ($0 < p \le 1$) on bounded Vilenkin groups. Following F. Weisz, *Summability of Multi-Dimensional Fourier Series and Hardy Spaces* (2002), and F. Schipp, W. R. Wade, P. Simon, and J. Pál, *Walsh Series: An Introduction to Dyadic Harmonic Analysis* (1990).

**Main declarations**

- `Vilenkin.prodBase`, `Vilenkin.prodGroupEquiv`, `Vilenkin.prodGroupEquiv_preimage_cylinder`, `Vilenkin.measurePreserving_prodGroupEquiv`, `Vilenkin.measurePreserving_prodGroupEquiv_symm`: measure-preserving isomorphism between `(Group m × Group m, haarProd m hm)` and `(Group (prodBase m), haarMeasure (prodBase m) (two_le_prodBase hm))`.
- `Vilenkin.vilenkinFun_add_mul_radix_general`, `Vilenkin.dirichletKernel_mul_radix_add_of_lt`, `Vilenkin.dirichletKernel_sub_of_mem_zeroCylinder_of_notMem`, `Vilenkin.integral_norm_partialSum_sq_le`, `Vilenkin.bessel_radix_zeroCylinder`, `Vilenkin.fourierCoeff2D_partialSum2D`: radix splitting and Bessel bounds.
- `Vilenkin.dyadicMaximal2D`, `Vilenkin.eHardyNorm2D`, `Vilenkin.hardyNorm2D`, `Vilenkin.MemHardy2D`, `Vilenkin.hardyNorm2D_one_eq_integral_sup_partialSum2D`, `Vilenkin.tendsto_integral_norm_partialSum2D_radix_sub`, `Vilenkin.integral_norm_le_hardyNorm2D_one`: 2D dyadic maximal function and $H_p$ spaces.
- `Vilenkin.IsPAtom2D`, `Vilenkin.IsPAtom2D.memHardy2D_of_bounded`, `Vilenkin.exists_atomicDecomp_of_memHardy2D`, `Vilenkin.exists_atomicDecomp2D_one`: two-dimensional $p$-atoms and Weisz's atomic decomposition for $H_p(G_m \times G_m)$.

**Literature-linked results**

- *theorem, close match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.Vilenkin.ProductHardy: two-dimensional product Vilenkin Hardy spaces H_p(G_m x G_m) and biproduct dyadic maximal inequalities. (51 declarations; Blahota, Gát & Goginava 2007; Persson, Tephnadze & Wall 2014; Tephnadze 2013)

**Sources**: [Persson, Tephnadze & Weisz 2022](https://doi.org/10.1007/978-3-031-14459-2), *Martingale Hardy Spaces and Summability of One-Dimensional Vilenkin-Fourier Series*; [Weisz 1994](https://doi.org/10.1007/bfb0073448), *Martingale Hardy Spaces and their Applications in Fourier Analysis*; [Blahota, Gát & Goginava 2007](https://doi.org/10.4064/cm107-2-8), *Maximal operators of Fejér means of double Vilenkin-Fourier series*; [Coifman & Weiss 1977](https://doi.org/10.1090/s0002-9904-1977-14325-5), *Extensions of Hardy spaces and their use in analysis*; [Persson, Tephnadze & Wall 2014](https://doi.org/10.1007/s00041-014-9345-2), *Maximal Operators of Vilenkin-Nörlund Means*; [Tephnadze 2013](https://doi.org/10.7153/mia-16-23), *On the maximal operators of Vilenkin-Fejér means on Hardy spaces*


### Walsh-Dirichlet Lebesgue Constants, Binary Variation, and Fine's Asymptotic

`PaperLib.Analysis.Vilenkin.WalshVariation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Vilenkin/WalshVariation.lean) · 16 public theorems · 3 definitions · 778 lines

This module develops the binary variation `V(n)` of a natural number `n`, establishes the Schipp--Wade--Simon--Pál two-sided equivalence `V(n) / 4 ≤ L_n ≤ V(n)` for the Walsh--Dirichlet Lebesgue constants `L_n = lebesgueConst (fun _ ↦ 2) hm n` (from Schipp, Wade, Simon, and Pál, *Walsh Series: An Introduction to Dyadic Harmonic Analysis*, 1990), and proves N. J. Fine's (1949) exact dyadic block summation formula and Cesàro asymptotic `1 / (2 * log 2)` for `V(n)`.

**Main declarations**

- `Vilenkin.binaryVariation`: the binary variation `V(n)` of `n : ℕ`, together with `binaryVariation_def`, `binaryVariation_eq_sum_range`, `binaryVariation_zero`, `binaryVariation_one`, `binaryVariation_two_pow`, `binaryVariation_le_of_lt_two_pow`, `even_binaryVariation`, and `binaryVariation_pos`.
- `Vilenkin.dirichletKernel_two_pow_sub`, `Vilenkin.dirichletKernel_two_pow_sub_add`: dyadic subtraction and shifted decomposition identities for Walsh--Dirichlet kernels.
- `Vilenkin.lebesgueConst_two_le_binaryVariation`, `Vilenkin.binaryVariation_div_four_le_lebesgueConst_two`, `Vilenkin.binaryVariation_div_eight_le_lebesgueConst_two`: the Schipp--Wade--Simon--Pál two-sided bounds relating Walsh--Dirichlet Lebesgue constants and `binaryVariation`.
- `Vilenkin.sum_range_two_pow_binaryVariation`, `Vilenkin.sum_Icc_two_pow_binaryVariation`, `Vilenkin.tendsto_cesaro_binaryVariation`: Fine's dyadic block sums and Cesàro asymptotic.

**Literature-linked results**

- *theorem, exact match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.Vilenkin.WalshVariation: binary variation of indices and exact Fine-Paley evaluation of Walsh-Dirichlet Lebesgue constants. (16 declarations; Fine 1949; Paley 1932; Gát 1993)

**Sources**: [Golubov, Efimov & Skvortsov 1991](https://doi.org/10.1007/978-94-011-3288-6), *Walsh Series and Transforms*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Fine 1949](https://doi.org/10.1090/s0002-9947-1949-0032833-2), *On the Walsh functions*; [Paley 1932](https://doi.org/10.1112/plms/s2-34.1.241), *A Remarkable Series of Orthogonal Functions (I)*; [Gát 1993](https://doi.org/10.1007/bf01872107), *Investigations of certain operators with respect to the Vilenkin system*


### Weisz's Finite Stopping-Time Atomic Decomposition and $H_p \to L_p$ Criterion

`PaperLib.Analysis.Vilenkin.WeiszCriterion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Vilenkin/WeiszCriterion.lean) · 5 public theorems · 2 definitions · 970 lines

This module constructs the predictable stopping times `stoppingTime`, establishes Weisz's finite atomic decomposition of finite-level Vilenkin martingales into `Vilenkin.IsMartingaleAtomOn` pieces (`Vilenkin.exists_martingaleAtom_decomp_of_dependsOn`), and derives Weisz's boundedness criterion from `H_p(G_m)` to `L_p(G_m)` (`0 < p ≤ 1`) first on finite-rank cylinder-constant functions (`Vilenkin.weisz_levelwise_Lp_bound`) and then for arbitrary martingales in `IsMartingaleHardy m hm p` (`Vilenkin.weisz_martingale_Lp_bound`).

**Main declarations**

- `Vilenkin.stoppingTime`, `Vilenkin.isStoppingTime_stoppingTime`: the predictable stopping time `ν_k(x) = inf {n ∈ ℕ : ∃ y ∈ I_n(x), ‖S_{M_{n+1}} g(y)‖ > 2^k}` adapted to `Vilenkin.filtration m`.
- `Vilenkin.exists_martingaleAtom_decomp_of_dependsOn`: finite stopping-time decomposition of a mean-zero finite-coordinate function into Vilenkin martingale `p`-atoms with sharp `ℓ^p` coefficient bound.
- `Vilenkin.weisz_levelwise_Lp_bound`, `Vilenkin.weisz_martingale_Lp_bound`: Weisz's levelwise and general martingale `H_p(G_m) → L_p(G_m)` (`0 < p ≤ 1`) boundedness criteria on bounded Vilenkin groups.

**Literature-linked results**

- *theorem, exact match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.Vilenkin.WeiszCriterion: predictable stopping times and finite stopping-time atomic decomposition criterion for Vilenkin Hardy spaces. (5 declarations; Tephnadze 2013; Persson & Tephnadze 2015; Coifman & Weiss 1977)

**Sources**: [Weisz 1994](https://doi.org/10.1007/bfb0073448), *Martingale Hardy Spaces and their Applications in Fourier Analysis*; [Persson, Tephnadze & Weisz 2022](https://doi.org/10.1007/978-3-031-14459-2), *Martingale Hardy Spaces and Summability of One-Dimensional Vilenkin-Fourier Series*; [Tephnadze 2013](https://doi.org/10.7153/mia-16-23), *On the maximal operators of Vilenkin-Fejér means on Hardy spaces*; [Coifman & Weiss 1977](https://doi.org/10.1090/s0002-9904-1977-14325-5), *Extensions of Hardy spaces and their use in analysis*; [Persson & Tephnadze 2015](https://doi.org/10.1007/s00009-015-0565-8), *A Sharp Boundedness Result Concerning Some Maximal Operators of Vilenkin-Fejér Means*


