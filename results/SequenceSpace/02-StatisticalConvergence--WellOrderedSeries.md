# Sequence Space — StatisticalConvergence – WellOrderedSeries

Area `PaperLib.Analysis.SequenceSpace` of DeepMind's PaperLib: 113 modules, 4,981 public theorems, 858 definitions. This file is part 2 of 2 (28 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `StatisticalConvergence/AlphaBeta` | 76 | $\alpha\beta$-Windows, $\alpha\beta$-Density, and $\alpha\beta$-Statistical Convergence |
| `StatisticalConvergence/Basic` | 35 | Classical 1D Statistical Convergence, Fast–Fridy Decomposition, and Beatty Exact-Density Sets |
| `StatisticalConvergence/Completeness` | 40 | Statistical Boundedness, Normed-Space Operations, and Fridy–Kolk Completeness |
| `StatisticalConvergence/ModulusDensity` | 79 | Modulus Functions, Modulus Density, and Density Ideals |
| `StatisticalConvergence/Pushforward` | 35 | Zero-Based Tuple Density Equivalence and Subsequence Pushforward |
| `StatisticalConvergence/TupleDensity` | 68 | Multidimensional Asymptotic Natural Density for `Fin`-Indexed Tuples |
| `Summability/LacunaryCesaro` | 70 | Strong Cesàro Convergence, Lacunary Sequences, and the Freedman–Sember–Raphael Theorem |
| `Summability/ModulusCesaro` | 36 | Modulus-Modulated Strong Cesàro and Statistical Convergence |
| `Summability/ModulusFunction` | 72 | Nakano–Maddox Modulus Functions and Compatible Moduli |
| `Symmetric/Basic` | 42 | Symmetric Sequence Spaces, Fundamental Functions, and Classical Models |
| `Symmetric/TensorStability` | 42 | Coordinate Tensor Stability, Plücker Summability, and Feldman's Converse Conjecture |
| `UnilateralShift/Basic` | 66 | Unilateral Weighted Shifts on `C₀(ℕ, 𝕜)` and `ℓ^p(ℕ, 𝕜)` |
| `UnilateralShift/StrictCyclicity` | 20 | WOT Strict Cyclicity, Shields' Invertibility, and the Kerlin–Lambert Criterion |
| `UnilateralShift/StrongHypercyclicity` | 12 | Strong Hypercyclicity of Unilateral Weighted Shifts |
| `UnilateralShift/UltraHypercyclicity` | 24 | Ultra Hypercyclicity and Hypermixing of Unilateral Weighted Shifts |
| `VectorSequence` | 14 | Vector-Valued Sequence Spaces: Canonical Instances and Duality |
| `VectorSequenceCore` | 50 | Vector-Valued Strong, Weak, and Weak-* Sequence Spaces |
| `WeightedBochnerLp` | 56 | Weighted Bochner Sequence Space Isometries, Density, and Duality |
| `WeightedC0` | 85 | Weighted Null Sequence Spaces $c_0(w)$ and Their Matrix Classes |
| `WeightedHardy` | 12 | Generalized Weighted Discrete Hardy Identities, Lower Bounds, and Optimality |
| `WeightedHilbert` | 25 | Weighted Hilbert Sequence Spaces $\ell^2_w(\iota, X)$ |
| `WeightedLp` | 73 | Weighted Sequence Spaces $\ell^p_w(\iota, X)$ |
| `WeightedNatConfig` | 35 | Weighted Integer Configuration Spaces and Arzelà–Ascoli Relative Compactness |
| `WeightedShift` | 49 | Bounded Weighted Shifts, Circular Symmetry, and Banach Duals on `ℓ^p` |
| `WellOrderedSeries/Basic` | 130 | Well-Ordered Series Foundations: Hypersequences, Partial Sums, and Convergence |
| `WellOrderedSeries/Comparison` | 77 | Well-Ordered Series: Direct Comparison, Unconditional Summability, and $\omega$-Bridge |
| `WellOrderedSeries/OrderedSeries` | 106 | Sequential Ordered Series, Indicator Splitting, and Rearrangement Basics |
| `WellOrderedSeries/Rearrangement` | 56 | Well-Ordered Series: Rearrangement Invariance and Dieudonné Equivalence |

### $\alpha\beta$-Windows, $\alpha\beta$-Density, and $\alpha\beta$-Statistical Convergence

`PaperLib.Analysis.SequenceSpace.StatisticalConvergence.AlphaBeta` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SequenceSpace/StatisticalConvergence/AlphaBeta.lean) · 76 public theorems · 13 definitions · 1,332 lines

Flags: 2 formalization caveats

This module develops $\alpha\beta$-windowed asymptotic densities and $\alpha\beta$-statistical convergence and divergence for sequences in pseudo-metric, metric, and normed spaces, proved under standard Lean axioms.

**Main declarations**

- `PaperLib.Filter.AlphaBetaWindow`, `PaperLib.Filter.AlphaBetaWindow.natWindow`, `PaperLib.Filter.AlphaBetaWindow.sqWindow`, `PaperLib.Filter.AlphaBetaWindow.dyadicEvenWindow`, `PaperLib.Filter.AlphaBetaWindow.windowLen`, `PaperLib.Filter.AlphaBetaWindow.windowCard`: monotone diverging integer window pairs $[\alpha(n), \beta(n)]$ with $\beta(n) - \alpha(n) \to \infty$, canonical windows, window lengths, and window counts.
- `PaperLib.Filter.HasAlphaBetaDensity`, `PaperLib.Filter.alphaBetaUpperDensity`, `PaperLib.Filter.exists_nat_ge_mem_of_alphaBetaUpperDensity_pos`: exact and upper $\alpha\beta$-densities, unit-interval bounds, complementation, subset/union permanence, finite-set vanishing, and unbounded-index extraction from positive upper $\alpha\beta$-density against density-zero sets.
- `PaperLib.Filter.hasAlphaBetaDensity_pow_two_zero_of_log_tendsto`, `PaperLib.Filter.hasAlphaBetaDensity_sqWindow_pow_two_zero`, `PaperLib.Filter.hasAlphaBetaDensity_sqWindow_sq_zero`, `PaperLib.Filter.exists_infinite_hasAlphaBetaDensity_zero`: sparse density-zero theorems for powers of $2$, squares, and arbitrary $\alpha\beta$-windows.
- `PaperLib.Filter.IsAlphaBetaStatConvergentTo`, `PaperLib.Filter.isAlphaBetaStatConvergentTo_natWindow_iff`, `PaperLib.Filter.isAlphaBetaStatConvergentTo_sqWindow_iff`, `PaperLib.Filter.powTwoSpikeSeq`, `PaperLib.Filter.dyadicGapSpikeSeq`: $\alpha\beta$-statistical convergence in pseudo-metric and normed spaces, bridges to classical statistical convergence for `natWindow` and `sqWindow`, and concrete separating witnesses against ordinary convergence and classical statistical convergence.
- `PaperLib.Filter.IsAlphaBetaStatDivergentAtTop`, `PaperLib.Filter.isAlphaBetaStatDivergentAtTop_iff_le`, `PaperLib.Filter.Tendsto.isAlphaBetaStatDivergentAtTop`, `PaperLib.Filter.not_isAlphaBetaStatDivergentAtTop_of_bddAbove`, `PaperLib.Filter.not_isAlphaBetaStatDivergentAtTop_const`: $\alpha\beta$-statistical divergence to $+\infty$.

**Literature-linked results**

- *theorem, close match* — Establishes density bounds, uniqueness and arithmetic of alpha-beta statistical limits, and lacunary spike separation witnesses. (76 declarations; Aktuğlu 2013)

**Sources**: Rudin 1987, *Real and Complex Analysis*; [Aktuğlu 2013](https://doi.org/10.1016/j.cam.2013.05.012), *Korovkin type approximation theorems proved via αβ-statistical convergence*


### Classical 1D Statistical Convergence, Fast–Fridy Decomposition, and Beatty Exact-Density Sets

`PaperLib.Analysis.SequenceSpace.StatisticalConvergence.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SequenceSpace/StatisticalConvergence/Basic.lean) · 35 public theorems · 4 definitions · 693 lines

This module develops classical one-dimensional statistical convergence and statistical Cauchyness in pseudo-metric and metric spaces, establishes the Fast–Fridy diagonalization and convergence-decomposition theorem, constructs the unbounded square-spike witness separating statistical convergence from ordinary convergence, and proves exact prefix counts, exact asymptotic natural densities, and disjoint splitting for Beatty/Sturmian sets, all under standard Lean axioms.

**Main definitions**

- `PaperLib.Filter.IsStatisticallyConvergentTo`, `PaperLib.Filter.IsStatisticallyCauchy`: statistical convergence and statistical Cauchyness of sequences in pseudo-metric spaces via asymptotic natural density `1`.
- `PaperLib.Filter.squareIndicatorSeq`: unbounded real witness taking value `k` on squares and `0` elsewhere.
- `PaperLib.ProbabilityTheory.beattySet`: Beatty/Sturmian jump set `{m : ℕ | 1 ≤ m ∧ ⌊m * p⌋ > ⌊(m - 1) * p⌋}` for slope `p : ℝ`.

**Main results**

- `PaperLib.ProbabilityTheory.HasAsymptoticDensity.mono_one`, `PaperLib.ProbabilityTheory.HasAsymptoticDensity.inter_one`, `PaperLib.ProbabilityTheory.HasAsymptoticDensity.biInter_one`: monotonicity and finite-intersection permanence of asymptotic natural density `1`.
- `PaperLib.Filter.isStatisticallyConvergentTo_iff_tendsto_prefixCardIcc`, `PaperLib.Filter.isStatisticallyConvergentTo_iff_compl_zero`, `PaperLib.Filter.isStatisticallyCauchy_iff_pos`, `PaperLib.Filter.isStatisticallyConvergentTo_const`, `PaperLib.Filter.Tendsto.isStatisticallyConvergentTo`, `PaperLib.Filter.IsStatisticallyConvergentTo.dist_eq_zero`, `PaperLib.Filter.IsStatisticallyConvergentTo.unique`, `PaperLib.Filter.IsStatisticallyConvergentTo.isStatisticallyCauchy`: core 1D statistical convergence API.
- `PaperLib.Filter.IsStatisticallyConvergentTo.exists_density_one_tendsto`, `PaperLib.Filter.isStatisticallyConvergentTo_iff_exists_density_one_tendsto`, `PaperLib.Filter.IsStatisticallyConvergentTo.exists_tendsto_eq_density_one`, `PaperLib.Filter.exists_tendsto_eq_density_one_imp`, `PaperLib.Filter.isStatisticallyConvergentTo_iff_exists_tendsto_eq_density_one`: the Fast–Fridy diagonalization and decomposition theorem.
- `PaperLib.Filter.isStatisticallyConvergentTo_squareIndicatorSeq_zero`, `PaperLib.Filter.not_tendsto_squareIndicatorSeq`, `PaperLib.Filter.not_exists_tendsto_squareIndicatorSeq`: concrete real witness converging statistically to `0` without converging ordinarily.
- `PaperLib.ProbabilityTheory.prefixCardIcc_beattySet`, `PaperLib.ProbabilityTheory.hasAsymptoticDensity_beattySet`, `PaperLib.ProbabilityTheory.beattySet_subset_mul_two`, `PaperLib.ProbabilityTheory.hasAsymptoticDensity_beattyDiff`, `PaperLib.ProbabilityTheory.disjoint_beattySet_beattyDiff`: exact prefix counts, exact densities, and disjoint splitting of Beatty/Sturmian difference sets.

**Literature-linked results**

- *theorem, close match* — Density-one intersection filter, uniqueness of statistical limits, and Fast-Fridy subsequence characterizations. (21 declarations; Fridy 1985; Miller 1995)
- *theorem, close match* — Statistical convergence without ordinary convergence for square indicators and exact density of Beatty sets. (14 declarations; Fridy 1985; Buck 1953)

**Sources**: [Boos & Cass 2000](https://doi.org/10.1093/oso/9780198501657.001.0001), *Classical and Modern Methods in Summability*; [Peyerimhoff 1969](https://doi.org/10.1007/bfb0060951), *Lectures on Summability*; [Fridy 1985](https://doi.org/10.1524/anly.1985.5.4.301), *On statistical convergence*; [Miller 1995](https://doi.org/10.1090/s0002-9947-1995-1260176-6), *A Measure Theoretical Subsequence Characterization of Statistical Convergence*; [Buck 1953](https://doi.org/10.2307/2372456), *Generalized Asymptotic Density*


### Statistical Boundedness, Normed-Space Operations, and Fridy–Kolk Completeness

`PaperLib.Analysis.SequenceSpace.StatisticalConvergence.Completeness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SequenceSpace/StatisticalConvergence/Completeness.lean) · 40 public theorems · 4 definitions · 726 lines

This module develops density-one congruence and ordinary Cauchy bridges for statistical convergence and statistical Cauchyness in pseudo-metric spaces, proves the Fridy–Kolk statistical completeness theorem characterizing complete pseudo-metric spaces via statistically Cauchy sequences, introduces statistical boundedness (`PaperLib.Filter.IsStatisticallyBounded`) and its submodule structure (`PaperLib.Filter.statisticallyBoundedSubmodule`) in seminormed groups and modules, establishes permanence of statistical convergence under normed-space operations and continuous linear maps, and constructs separating witnesses (`PaperLib.Filter.squareIndicatorSeq` and `PaperLib.Filter.dyadicOscillationSeq`), all under standard Lean axioms.

**Main definitions**

- `PaperLib.Filter.IsStatisticallyBounded`, `PaperLib.Filter.statisticallyBoundedSubmodule`: statistical boundedness and the `𝕜`-submodule of statistically bounded sequences in `ℕ → E`.
- `PaperLib.Filter.dyadicOscillationSeq`: lacunary dyadic oscillation witness taking value `y` on odd-exponent dyadic blocks `[2 ^ (2 * m), 2 ^ (2 * m + 1))` and `0` elsewhere.

**Main results**

- `PaperLib.Filter.IsStatisticallyConvergentTo.congr_density_one`, `PaperLib.Filter.IsStatisticallyCauchy.congr_density_one`, `PaperLib.Filter.isStatisticallyCauchy_of_cauchySeq`, `PaperLib.Filter.tendsto_of_cauchySeq_of_isStatisticallyConvergentTo`: density-`1` congruence and bridges between ordinary Cauchy sequences and statistical convergence.
- `PaperLib.Filter.IsStatisticallyCauchy.exists_isStatisticallyConvergentTo`, `PaperLib.Filter.isStatisticallyCauchy_iff_exists_isStatisticallyConvergentTo`, `PaperLib.Filter.completeSpace_iff_forall_isStatisticallyCauchy`: the Fridy–Kolk statistical completeness theorem and statistical characterization of metric completeness.
- `PaperLib.Filter.isStatisticallyBounded_iff_density_one_le`, `PaperLib.Filter.isStatisticallyBounded_iff_exists_norm_le_density_one`, `PaperLib.Filter.IsStatisticallyBounded.congr_density_one`, `PaperLib.Filter.isStatisticallyBounded_of_isBounded_range`, `PaperLib.Filter.isStatisticallyBounded_iff_exists_isBounded_eq_density_one`, `PaperLib.Filter.IsStatisticallyCauchy.isStatisticallyBounded`, `PaperLib.Filter.IsStatisticallyConvergentTo.isStatisticallyBounded`: statistical boundedness and its bounded-modification characterization.
- `PaperLib.Filter.IsStatisticallyConvergentTo.add`, `PaperLib.Filter.IsStatisticallyConvergentTo.neg`, `PaperLib.Filter.IsStatisticallyConvergentTo.sub`, `PaperLib.Filter.IsStatisticallyConvergentTo.norm`, `PaperLib.Filter.isStatisticallyConvergentTo_iff_sub_zero`, `PaperLib.Filter.IsStatisticallyConvergentTo.const_smul`, `PaperLib.Filter.IsStatisticallyConvergentTo.smul`, `PaperLib.Filter.IsStatisticallyConvergentTo.continuousLinearMap_comp`: normed-space algebraic and continuous-linear operations on statistical convergence.
- `PaperLib.Filter.isStatisticallyBounded_squareIndicatorSeq`, `PaperLib.Filter.not_isBounded_range_squareIndicatorSeq`, `PaperLib.Filter.isBounded_range_dyadicOscillationSeq`, `PaperLib.Filter.isStatisticallyBounded_dyadicOscillationSeq`, `PaperLib.Filter.not_isStatisticallyCauchy_dyadicOscillationSeq`, `PaperLib.Filter.not_exists_isStatisticallyConvergentTo_dyadicOscillationSeq`: concrete witnesses separating ordinary boundedness, statistical boundedness, and statistical Cauchyness.

**Literature-linked results**

- *theorem, close match* — Density-one congruence and Fridy-Kolk statistical completeness theorem. (7 declarations; Fridy 1985; Kolk 1993)
- *theorem, close match* — Linear/normed operations on statistically convergent and bounded sequences plus dyadic oscillation witness. (33 declarations; Maddox 1988; Fridy & Orhan 1993)

**Sources**: [Boos & Cass 2000](https://doi.org/10.1093/oso/9780198501657.001.0001), *Classical and Modern Methods in Summability*; [Peyerimhoff 1969](https://doi.org/10.1007/bfb0060951), *Lectures on Summability*; [Maddox 1988](https://doi.org/10.1017/s0305004100065312), *Statistical convergence in a locally convex space*; [Fridy 1985](https://doi.org/10.1524/anly.1985.5.4.301), *On statistical convergence*; [Kolk 1993](https://doi.org/10.1524/anly.1993.13.12.77), *Matrix Summability of Statistically Convergent Sequences*; [Fridy & Orhan 1993](https://doi.org/10.2140/pjm.1993.160.43), *Lacunary statistical convergence*


### Modulus Functions, Modulus Density, and Density Ideals

`PaperLib.Analysis.SequenceSpace.StatisticalConvergence.ModulusDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SequenceSpace/StatisticalConvergence/ModulusDensity.lean) · 79 public theorems · 10 definitions · 1,015 lines

This module develops the order-ideal formulation of classical one-dimensional statistical convergence (`PaperLib.Order.Ideal.fin`, `PaperLib.Order.Ideal.statisticalIdeal`), the theory of Nakano–Ruckle–Maddox modulus functions and unbounded modulus functions (`PaperLib.Filter.IsModulusFunction`, `PaperLib.Filter.IsUnboundedModulus`) on `ℝ≥0` together with canonical examples and piecewise-linear interpolation of discrete subadditive sequences (`PaperLib.Filter.natLinearModulus`), and the Aizpuru–Listán-García–Rambla-Barreno modulus densities (`PaperLib.Filter.HasModulusDensity`) and modulus ideals (`PaperLib.Order.Ideal.modulusIdeal`) interpolating between the Fréchet ideal and the statistical ideal, all under standard Lean axioms.

**Main definitions**

- `PaperLib.Order.Ideal.fin`, `PaperLib.Order.Ideal.statisticalIdeal`: the Fréchet ideal of finite sets and the statistical ideal of asymptotic natural-density-zero sets on `ℕ`.
- `PaperLib.Filter.IsModulusFunction`, `PaperLib.Filter.IsUnboundedModulus`: Nakano–Ruckle–Maddox modulus functions and unbounded modulus functions on `ℝ≥0`.
- `PaperLib.Filter.boundedFracModulus`, `PaperLib.Filter.rpowModulus`, `PaperLib.Filter.logOneAddModulus`, `PaperLib.Filter.natLinearModulus`: canonical bounded and unbounded concrete moduli and piecewise-linear interpolation of discrete subadditive sequences.
- `PaperLib.Filter.HasModulusDensity`, `PaperLib.Order.Ideal.modulusIdeal`: Aizpuru–Listán-García–Rambla-Barreno $f$-density and the modulus density ideal $\mathcal{I}_f$.

**Main results**

- `PaperLib.Order.Ideal.instIsProperFin`, `PaperLib.Order.Ideal.mem_statisticalIdeal_iff_tendsto_prefixCardIcc`, `PaperLib.Order.Ideal.instIsProperStatisticalIdeal`, `PaperLib.Order.Ideal.fin_le_statisticalIdeal`, `PaperLib.Order.Ideal.fin_lt_statisticalIdeal`, `PaperLib.Filter.isStatisticallyConvergentTo_iff_mem_statisticalIdeal`: properness, strict Fréchet inclusion, and ideal characterization of one-dimensional statistical convergence.
- `PaperLib.Filter.IsModulusFunction.nsmul_le`, `PaperLib.Filter.IsModulusFunction.natCast_mul_le`, `PaperLib.Filter.IsModulusFunction.two_mul_le`, `PaperLib.Filter.IsModulusFunction.div_two_mul_bounds`, `PaperLib.Filter.IsModulusFunction.abs_coe_sub_le`, `PaperLib.Filter.IsModulusFunction.uniformContinuous`, `PaperLib.Filter.IsModulusFunction.continuous`, `PaperLib.Filter.isUnboundedModulus_iff_five`, `PaperLib.Filter.IsUnboundedModulus.tendsto_atTop`: integer sublinearity, doubling ratio bounds, global uniform continuity, and divergence of unbounded modulus functions.
- `PaperLib.Filter.isUnboundedModulus_id`, `PaperLib.Filter.isModulusFunction_boundedFracModulus`, `PaperLib.Filter.not_isUnboundedModulus_boundedFracModulus`, `PaperLib.Filter.isUnboundedModulus_rpowModulus`, `PaperLib.Filter.isUnboundedModulus_logOneAddModulus`, `PaperLib.Filter.continuous_natLinearModulus`, `PaperLib.Filter.monotone_natLinearModulus`, `PaperLib.Filter.natLinearModulus_add_le`, `PaperLib.Filter.isUnboundedModulus_natLinearModulus`: properties of standard concrete moduli and the piecewise-linear extension theorem.
- `PaperLib.Filter.hasModulusDensity_iff_tendsto_prefixCard`, `PaperLib.Filter.hasModulusDensity_zero_of_finite`, `PaperLib.Filter.hasModulusDensity_id_iff`, `PaperLib.Filter.HasModulusDensity.hasAsymptoticDensity_zero`, `PaperLib.Filter.hasModulusDensity_singleton_boundedFracModulus`, `PaperLib.Filter.not_hasModulusDensity_singleton_boundedFracModulus_zero`, `PaperLib.Order.Ideal.instIsProperModulusIdeal`, `PaperLib.Order.Ideal.fin_le_modulusIdeal`, `PaperLib.Order.Ideal.modulusIdeal_le_statisticalIdeal`, `PaperLib.Order.Ideal.modulusIdeal_id`: convention equivalence, sharpness of unboundedness on finite sets, inclusion in natural density zero, and the modulus ideal hierarchy.

**Literature-linked results**

- *theorem, close match* — Ideal characterization of statistical convergence. (10 declarations; Savas & Das 2011; Buck 1953)
- *theorem, close match* — Continuity, uniform continuity, unboundedness equivalences, f-density calculus, and modulus ideal hierarchy. (69 declarations; Connor 1989; Aizpuru, Listán-García & Rambla-Barreno 2014)

**Sources**: [Boos & Cass 2000](https://doi.org/10.1093/oso/9780198501657.001.0001), *Classical and Modern Methods in Summability*; [Peyerimhoff 1969](https://doi.org/10.1007/bfb0060951), *Lectures on Summability*; [Savas & Das 2011](https://doi.org/10.1016/j.aml.2010.12.022), *A generalized statistical convergence via ideals*; [Buck 1953](https://doi.org/10.2307/2372456), *Generalized Asymptotic Density*; [Connor 1989](https://doi.org/10.4153/cmb-1989-029-3), *On Strong Matrix Summability with Respect to a Modulus and Statistical Convergence*; [Aizpuru, Listán-García & Rambla-Barreno 2014](https://doi.org/10.2989/16073606.2014.981683), *Density by moduli and statistical convergence*


### Zero-Based Tuple Density Equivalence and Subsequence Pushforward

`PaperLib.Analysis.SequenceSpace.StatisticalConvergence.Pushforward` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SequenceSpace/StatisticalConvergence/Pushforward.lean) · 35 public theorems · 8 definitions · 515 lines

Defines zero-based $l$-dimensional box and strictly increasing tuple densities, proves $l = 0$ evaluations, $O(1/n)$ discrepancy bounds, and equivalence with `HasTupleDensity` and `HasIncreasingDensity`, and establishes positive-density subsequence pushforward/pullback laws, all proved under standard Lean axioms.

**Main definitions**

- `PaperLib.ProbabilityTheory.zeroBoxFinset`, `PaperLib.ProbabilityTheory.zeroTupleCount`, `PaperLib.ProbabilityTheory.zeroTupleDensity`, `PaperLib.ProbabilityTheory.HasZeroTupleDensity`: zero-based $l$-dimensional coordinate boxes $[0, n)^l$, tuple counts, empirical densities, and zero-based asymptotic box density.
- `PaperLib.ProbabilityTheory.zeroIncFinset`, `PaperLib.ProbabilityTheory.zeroIncCount`, `PaperLib.ProbabilityTheory.zeroIncDensity`, `PaperLib.ProbabilityTheory.HasZeroIncreasingDensity`: zero-based strictly increasing $l$-tuples in $[0, n)^l$, counts, factorial-normalized empirical density, and ordered asymptotic density.

**Main results**

- `PaperLib.ProbabilityTheory.tupleCount_zero_dim`, `PaperLib.ProbabilityTheory.zeroTupleCount_zero_dim`, `PaperLib.ProbabilityTheory.tupleDensity_zero_dim`, `PaperLib.ProbabilityTheory.zeroTupleDensity_zero_dim`, `PaperLib.ProbabilityTheory.abs_tupleDensity_sub_zeroTupleDensity_le`, `PaperLib.ProbabilityTheory.hasTupleDensity_iff_hasZeroTupleDensity`, `PaperLib.ProbabilityTheory.abs_incDensity_sub_zeroIncDensity_le`, `PaperLib.ProbabilityTheory.hasIncreasingDensity_iff_hasZeroIncreasingDensity`: dimension-$0$ evaluations, quantitative $O(1/n)$ discrepancy bounds, and equivalence with one-based `HasTupleDensity` and `HasIncreasingDensity`.
- `PaperLib.ProbabilityTheory.HasTupleDensity.comp_strictMono_iff`, `PaperLib.ProbabilityTheory.HasIncreasingDensity.comp_strictMono_iff`, `PaperLib.ProbabilityTheory.HasIncreasingDensity.mono_one`, `PaperLib.ProbabilityTheory.HasIncreasingDensity.of_comp_strictMono_of_density_one`: positive-density subsequence pushforward/pullback equivalences and density-$1$ monotonicity and pushforward laws.

**Literature-linked results**

- *theorem, close match* — Zero-based discrepancy O(1/n) bounds and exact equivalence with positive-based tuple densities. (29 declarations; Móricz 2003; Buck 1953)
- *theorem, close match* — Subsequence pushforward invariance of tuple and increasing densities along strict-monotone density-one maps. (6 declarations; Miller 1995; Móricz 2003)

**Sources**: [Peyerimhoff 1969](https://doi.org/10.1007/bfb0060951), *Lectures on Summability*; [Boos & Cass 2000](https://doi.org/10.1093/oso/9780198501657.001.0001), *Classical and Modern Methods in Summability*; [Móricz 2003](https://doi.org/10.1007/s00013-003-0506-9), *Statistical convergence of multiple sequences*; [Miller 1995](https://doi.org/10.1090/s0002-9947-1995-1260176-6), *A Measure Theoretical Subsequence Characterization of Statistical Convergence*; [Buck 1953](https://doi.org/10.2307/2372456), *Generalized Asymptotic Density*


### Multidimensional Asymptotic Natural Density for `Fin`-Indexed Tuples

`PaperLib.Analysis.SequenceSpace.StatisticalConvergence.TupleDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SequenceSpace/StatisticalConvergence/TupleDensity.lean) · 68 public theorems · 11 definitions · 999 lines

This module develops $l$-dimensional asymptotic natural density for subsets $A \subseteq \mathbb{N}^l$ (modeled as `Set (Fin l → ℕ)`), comparing full box counting (`boxFinset`, `tupleCount`, `tupleDensity`, `HasTupleDensity`) with strictly increasing tuple counting (`incFinset`, `incCount`, `incDensity`, `HasIncreasingDensity`) and factorial-normalized raw density (`rawTupleDensity`, `HasRawDensity`), proved under standard Lean axioms.

**Main definitions**

- `PaperLib.ProbabilityTheory.boxFinset`, `PaperLib.ProbabilityTheory.tupleCount`, `PaperLib.ProbabilityTheory.tupleDensity`, `PaperLib.ProbabilityTheory.HasTupleDensity`: $l$-dimensional positive boxes $\{1, \dots, n\}^l$, tuple counting, empirical tuple density, and $l$-dimensional asymptotic natural density.
- `PaperLib.ProbabilityTheory.incFinset`, `PaperLib.ProbabilityTheory.incCount`, `PaperLib.ProbabilityTheory.incDensity`, `PaperLib.ProbabilityTheory.HasIncreasingDensity`: strictly increasing $l$-tuple boxes, counts, factorial-normalized empirical density, and ordered asymptotic density.
- `PaperLib.ProbabilityTheory.rawTupleDensity`, `PaperLib.ProbabilityTheory.HasRawDensity`: factorial-weighted raw empirical and asymptotic box densities.

**Main results**

- `PaperLib.ProbabilityTheory.card_boxFinset`, `PaperLib.ProbabilityTheory.HasTupleDensity.unique`, `PaperLib.ProbabilityTheory.tupleDensity_nonneg`, `PaperLib.ProbabilityTheory.tupleDensity_le_one`, `PaperLib.ProbabilityTheory.HasTupleDensity.nonneg`, `PaperLib.ProbabilityTheory.HasTupleDensity.le_one`, `PaperLib.ProbabilityTheory.hasTupleDensity_empty`, `PaperLib.ProbabilityTheory.hasTupleDensity_univ`, `PaperLib.ProbabilityTheory.HasTupleDensity.compl`, `PaperLib.ProbabilityTheory.HasTupleDensity.inter_one`, `PaperLib.ProbabilityTheory.HasTupleDensity.mono_one`, `PaperLib.ProbabilityTheory.HasTupleDensity.mono_zero`, `PaperLib.ProbabilityTheory.HasTupleDensity.union_disjoint`: box cardinality, `[0, 1]` bounds, empty/univ, complement, monotonicity, finite intersection, and disjoint union laws.
- `PaperLib.ProbabilityTheory.card_incFinset`, `PaperLib.ProbabilityTheory.tendsto_factorial_mul_choose_div_pow`, `PaperLib.ProbabilityTheory.hasTupleDensity_iff_hasRawDensity`, `PaperLib.ProbabilityTheory.hasRawDensity_univ`, `PaperLib.ProbabilityTheory.hasTupleDensity_not_injective_zero`, `PaperLib.ProbabilityTheory.hasTupleDensity_iff_hasIncreasingDensity_of_perm`: factorial-binomial normalization, raw density equivalence, vanishing density of non-injective tuples, and equivalence of `HasTupleDensity` and `HasIncreasingDensity` on permutation-invariant sets.
- `PaperLib.ProbabilityTheory.hasTupleDensity_pi_univ`, `PaperLib.ProbabilityTheory.hasRawDensity_pi_univ`, `PaperLib.ProbabilityTheory.hasTupleDensity_pi_univ_one_iff`, `PaperLib.ProbabilityTheory.hasTupleDensity_pi_univ_Ici_one`, `PaperLib.ProbabilityTheory.hasIncreasingDensity_pi_univ_Ici_one`, `PaperLib.ProbabilityTheory.hasTupleDensity_one_iff`, `PaperLib.ProbabilityTheory.HasTupleDensity.of_comp_strictMono_of_density_one`, `PaperLib.ProbabilityTheory.hasTupleDensity_pi_univ_even`, `PaperLib.ProbabilityTheory.exists_hasTupleDensity`, `PaperLib.ProbabilityTheory.exists_not_hasTupleDensity`: Cartesian power density, tail-box density, one-dimensional density bridge, pushforward along density-one strictly monotone subsequences, and nontrivial density witnesses.

**Literature-linked results**

- *theorem, close match* — Boolean algebra properties, coordinate-projection product densities, and witnesses for multidimensional tuple density. (44 declarations; Móricz 2003; Buck 1953)
- *theorem, close match* — Combinatorial k! / n^k asymptotics and equivalence between box tuple density, raw density, and increasing-tuple density. (24 declarations; Móricz 2003; Miller 1995)

**Sources**: [Boos & Cass 2000](https://doi.org/10.1093/oso/9780198501657.001.0001), *Classical and Modern Methods in Summability*; [Peyerimhoff 1969](https://doi.org/10.1007/bfb0060951), *Lectures on Summability*; [Móricz 2003](https://doi.org/10.1007/s00013-003-0506-9), *Statistical convergence of multiple sequences*; [Buck 1953](https://doi.org/10.2307/2372456), *Generalized Asymptotic Density*; [Miller 1995](https://doi.org/10.1090/s0002-9947-1995-1260176-6), *A Measure Theoretical Subsequence Characterization of Statistical Convergence*


### Strong Cesàro Convergence, Lacunary Sequences, and the Freedman–Sember–Raphael Theorem

`PaperLib.Analysis.SequenceSpace.Summability.LacunaryCesaro` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SequenceSpace/Summability/LacunaryCesaro.lean) · 70 public theorems · 12 definitions · 1,388 lines

This module develops classical strong Cesàro convergence $N(X)$, asymptotic statistical convergence $S(X)$, Freedman–Sember–Raphael lacunary index sequences $\theta = (k_r)_{r \ge 0}$, strong lacunary Cesàro convergence $N_\theta(X)$, lacunary statistical convergence $S_\theta(X)$, and the Freedman–Sember–Raphael characterization of the inclusions $N(X) \subseteq N_\theta(X)$, $N_\theta(X) \subseteq N(X)$, and $N_\theta(X) = N(X)$ in terms of $\liminf_{r \to \infty} k_{r+1} / k_r$ and $\limsup_{r \to \infty} k_{r+1} / k_r$ in `ℝ≥0∞`.

**Main definitions**

- **Classical strong Cesàro and statistical convergence**: `PaperLib.SequenceSpace.TendstoStrongCesaro`, `PaperLib.SequenceSpace.strongCesaroSpace`, `PaperLib.SequenceSpace.TendstoStat`, `PaperLib.SequenceSpace.statSpace`.
- **Lacunary index sequences, blocks, and ratios**: `PaperLib.SequenceSpace.IsLacunaryNatSeq`, `PaperLib.SequenceSpace.lacunaryStep`, `PaperLib.SequenceSpace.lacunaryInterval`, `PaperLib.SequenceSpace.lacunaryRatio`.
- **Strong lacunary Cesàro and lacunary statistical convergence**: `PaperLib.SequenceSpace.TendstoLacunaryCesaro`, `PaperLib.SequenceSpace.lacunaryCesaroSpace`, `PaperLib.SequenceSpace.TendstoLacunaryStat`, `PaperLib.SequenceSpace.lacunaryStatSpace`.

**Main results**

- **Classical inclusions and limit uniqueness**: `PaperLib.SequenceSpace.TendstoStrongCesaro.of_tendsto`, `PaperLib.SequenceSpace.TendstoStrongCesaro.tendstoStat`, `PaperLib.SequenceSpace.strongCesaroSpace_subset_statSpace`, `PaperLib.SequenceSpace.TendstoStat.unique`, `PaperLib.SequenceSpace.TendstoStrongCesaro.unique`.
- **Block-partition and extended-real ratio lemmas**: `PaperLib.SequenceSpace.IsLacunaryNatSeq.card_lacunaryInterval`, `PaperLib.SequenceSpace.IsLacunaryNatSeq.disjoint_lacunaryInterval`, `PaperLib.SequenceSpace.IsLacunaryNatSeq.biUnion_range_lacunaryInterval`, `PaperLib.SequenceSpace.IsLacunaryNatSeq.existsUnique_mem_lacunaryInterval`, `PaperLib.SequenceSpace.IsLacunaryNatSeq.one_le_liminf_lacunaryRatio`, `PaperLib.SequenceSpace.IsLacunaryNatSeq.liminf_lacunaryRatio_le_limsup`, `PaperLib.SequenceSpace.IsLacunaryNatSeq.one_lt_liminf_lacunaryRatio_iff`, `PaperLib.SequenceSpace.IsLacunaryNatSeq.limsup_lacunaryRatio_lt_top_iff`.
- **Lacunary inclusions and uniqueness**: `PaperLib.SequenceSpace.TendstoLacunaryCesaro.of_tendsto`, `PaperLib.SequenceSpace.TendstoLacunaryCesaro.tendstoLacunaryStat`, `PaperLib.SequenceSpace.lacunaryCesaroSpace_subset_lacunaryStatSpace`, `PaperLib.SequenceSpace.TendstoLacunaryStat.unique`, `PaperLib.SequenceSpace.TendstoLacunaryCesaro.unique`.
- **Freedman–Sember–Raphael theorem**: `PaperLib.SequenceSpace.TendstoStrongCesaro.tendstoLacunaryCesaro`, `PaperLib.SequenceSpace.strongCesaroSpace_subset_lacunaryCesaroSpace_of_one_lt_liminf`, `PaperLib.SequenceSpace.one_lt_liminf_lacunaryRatio_of_strongCesaroSpace_subset`, `PaperLib.SequenceSpace.TendstoLacunaryCesaro.tendstoStrongCesaro`, `PaperLib.SequenceSpace.lacunaryCesaroSpace_subset_strongCesaroSpace_of_limsup_lt_top`, `PaperLib.SequenceSpace.limsup_lacunaryRatio_lt_top_of_lacunaryCesaroSpace_subset`, `PaperLib.SequenceSpace.lacunaryCesaroSpace_eq_strongCesaroSpace_iff`.
- **Domain-authentic lacunary witnesses**: `PaperLib.SequenceSpace.isLacunaryNatSeq_two_pow_sub_one`, `PaperLib.SequenceSpace.isLacunaryNatSeq_sq`, `PaperLib.SequenceSpace.isLacunaryNatSeq_two_pow_two_pow`, covering all three ratio regimes.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SequenceSpace / Summability / LacunaryCesaro. (70 declarations; Freedman, Sember & Raphael 1978; Fridy & Orhan 1993; Fridy 1985; Connor 1988)

**Sources**: [Boos & Cass 2000](https://doi.org/10.1093/oso/9780198501657.001.0001), *Classical and Modern Methods in Summability*; [Yosida 1965](https://doi.org/10.1007/978-3-642-52814-9), *Functional Analysis*; [Freedman, Sember & Raphael 1978](https://doi.org/10.1112/plms/s3-37.3.508), *Some Cesàro-Type Summability Spaces*; [Fridy & Orhan 1993](https://doi.org/10.2140/pjm.1993.160.43), *Lacunary statistical convergence*; [Fridy 1985](https://doi.org/10.1524/anly.1985.5.4.301), *On statistical convergence*; [Connor 1988](https://doi.org/10.1524/anly.1988.8.12.47), *The statistical and strong p-Cesaro convergence of sequences*


### Modulus-Modulated Strong Cesàro and Statistical Convergence

`PaperLib.Analysis.SequenceSpace.Summability.ModulusCesaro` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SequenceSpace/Summability/ModulusCesaro.lean) · 36 public theorems · 4 definitions · 811 lines

This module develops modulus-modulated strong Cesàro convergence $N^f(X)$ and Aizpuru–Listán-García– Rambla-Barreno $f$-statistical convergence $S^f(X)$ in seminormed and normed abelian groups, proves the general inclusion hierarchy $N^f(X) \subseteq N(X)$, $N^f(X) \subseteq S^f(X)$, and $S^f(X) \subseteq S(X)$ together with uniqueness of limits for arbitrary Nakano–Maddox modulus functions, and establishes the León-Saavedra–Listán-García–Pérez Fernández–Romero de la Rosa compatibility equivalence: in any non-trivial normed abelian group $X$, $N^f(X) = N(X)$ (and likewise $S^f(X) = S(X)$) holds if and only if $f$ is a compatible modulus function. Concrete non-compatible unbounded moduli (`Real.lambertW` and $t \mapsto \ln(t + 1)$) witness strict inclusions $N^{W_0}(\mathbb{R}) \subsetneq N(\mathbb{R})$ and $S^{\ln(\cdot + 1)}(\mathbb{R}) \subsetneq S(\mathbb{R})$.

**Main definitions**

- **Modulus-modulated convergence and sequence spaces**: `PaperLib.SequenceSpace.TendstoModulusCesaro`, `PaperLib.SequenceSpace.modulusCesaroSpace`, `PaperLib.SequenceSpace.TendstoModulusStat`, `PaperLib.SequenceSpace.modulusStatSpace`.

**Main results**

- **Unfolding and identity specializations**: `PaperLib.SequenceSpace.tendstoModulusCesaro_def`, `PaperLib.SequenceSpace.tendstoModulusCesaro_iff`, `PaperLib.SequenceSpace.modulusCesaroSpace_def`, `PaperLib.SequenceSpace.mem_modulusCesaroSpace_iff`, `PaperLib.SequenceSpace.tendstoModulusStat_def`, `PaperLib.SequenceSpace.tendstoModulusStat_iff`, `PaperLib.SequenceSpace.modulusStatSpace_def`, `PaperLib.SequenceSpace.mem_modulusStatSpace_iff`, `PaperLib.SequenceSpace.tendstoModulusCesaro_id_iff`, `PaperLib.SequenceSpace.modulusCesaroSpace_id`, `PaperLib.SequenceSpace.tendstoModulusStat_id_iff`, `PaperLib.SequenceSpace.modulusStatSpace_id`, `PaperLib.SequenceSpace.tendstoModulusCesaro_const`, `PaperLib.SequenceSpace.tendstoModulusStat_const`, `PaperLib.SequenceSpace.TendstoModulusStat.of_tendsto`, `PaperLib.SequenceSpace.TendstoModulusCesaro.of_tendsto`.
- **General inclusions and uniqueness of limits**: `PaperLib.SequenceSpace.TendstoModulusCesaro.tendstoStrongCesaro`, `PaperLib.SequenceSpace.modulusCesaroSpace_subset_strongCesaroSpace`, `PaperLib.SequenceSpace.TendstoModulusCesaro.tendstoModulusStat`, `PaperLib.SequenceSpace.modulusCesaroSpace_subset_modulusStatSpace`, `PaperLib.SequenceSpace.TendstoModulusStat.tendstoStat`, `PaperLib.SequenceSpace.modulusStatSpace_subset_statSpace`, `PaperLib.SequenceSpace.TendstoModulusStat.unique`, `PaperLib.SequenceSpace.TendstoModulusCesaro.unique`.
- **Compatibility equivalence and strict-inclusion witnesses**: `PaperLib.SequenceSpace.TendstoStrongCesaro.tendstoModulusCesaro`, `PaperLib.SequenceSpace.tendstoModulusCesaro_iff_tendstoStrongCesaro`, `PaperLib.SequenceSpace.modulusCesaroSpace_eq_strongCesaroSpace_of_isCompatibleModulus`, `PaperLib.SequenceSpace.TendstoStat.tendstoModulusStat`, `PaperLib.SequenceSpace.tendstoModulusStat_iff_tendstoStat`, `PaperLib.SequenceSpace.modulusStatSpace_eq_statSpace_of_isCompatibleModulus`, `PaperLib.SequenceSpace.isCompatibleModulus_of_modulusStatSpace_eq_statSpace`, `PaperLib.SequenceSpace.isCompatibleModulus_of_modulusCesaroSpace_eq_strongCesaroSpace`, `PaperLib.SequenceSpace.modulusStatSpace_eq_statSpace_iff`, `PaperLib.SequenceSpace.modulusCesaroSpace_eq_strongCesaroSpace_iff`, `PaperLib.SequenceSpace.modulusCesaroSpace_lambertW_ssubset_strongCesaroSpace`, `PaperLib.SequenceSpace.modulusStatSpace_log_add_one_ssubset_statSpace`.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SequenceSpace / Summability / ModulusCesaro. (36 declarations; Maddox 1986; Aizpuru, Listán-García & Rambla-Barreno 2014; Connor 1989; Fridy 1985)

**Sources**: [Boos & Cass 2000](https://doi.org/10.1093/oso/9780198501657.001.0001), *Classical and Modern Methods in Summability*; [Carothers 2004](https://doi.org/10.1017/cbo9780511614057), *A Short Course on Banach Space Theory*; [Maddox 1986](https://doi.org/10.1017/s0305004100065968), *Sequence spaces defined by a modulus*; [Aizpuru, Listán-García & Rambla-Barreno 2014](https://doi.org/10.2989/16073606.2014.894682), *Density by moduli and statistical convergence*; [Connor 1989](https://doi.org/10.4153/cmb-1989-029-3), *On Strong Matrix Summability with Respect to a Modulus and Statistical Convergence*; [Fridy 1985](https://doi.org/10.1524/anly.1985.5.4.301), *On statistical convergence*; [Miller 1995](https://doi.org/10.1090/s0002-9947-1995-1260176-6), *A Measure Theoretical Subsequence Characterization of Statistical Convergence*


### Nakano–Maddox Modulus Functions and Compatible Moduli

`PaperLib.Analysis.SequenceSpace.Summability.ModulusFunction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SequenceSpace/Summability/ModulusFunction.lean) · 72 public theorems · 4 definitions · 923 lines

This module develops the real-analytic theory of Nakano–Maddox modulus functions on $[0, \infty)$, their elementary calculus and cone/composition closure laws, concavity criteria, unbounded moduli, upper asymptotic dilation ratios $\varphi_f(\varepsilon) := \limsup_{n \to \infty} f(n \varepsilon) / f(n)$, and León-Saavedra–Listán-García–Pérez Fernández–Romero de la Rosa compatibility ($\lim_{\varepsilon \to 0^+} \varphi_f(\varepsilon) = 0$), together with the canonical compatible and non-compatible benchmark families ($t \mapsto t$, $t \mapsto t^p$, $t \mapsto t^p + t^q$, $t \mapsto t / (t + 1)$, $t \mapsto t + t / (t + 1)$, $t \mapsto \ln(t + 1)$, $t \mapsto t^p + \ln(t + 1)$, and the principal Lambert $W$ branch `Real.lambertW`).

**Main definitions**

- `PaperLib.SequenceSpace.IsModulusFunction`, `PaperLib.SequenceSpace.IsUnboundedModulus`, `PaperLib.SequenceSpace.modulusRatioLimsup`, `PaperLib.SequenceSpace.IsCompatibleModulus`: Nakano–Maddox modulus function predicate on `ℝ → ℝ`, unboundedness, guarded `ℝ`-valued upper asymptotic dilation ratio $\varphi_f(\varepsilon)$, and compatibility.

**Main results**

- `PaperLib.SequenceSpace.isModulusFunction_def`, `PaperLib.SequenceSpace.isModulusFunction_iff`, `PaperLib.SequenceSpace.IsModulusFunction.natMul_le`, `PaperLib.SequenceSpace.IsModulusFunction.div_nat_ge`, `PaperLib.SequenceSpace.IsModulusFunction.sum_le`, `PaperLib.SequenceSpace.IsModulusFunction.abs_sub_le`, `PaperLib.SequenceSpace.IsModulusFunction.continuousOn`, `PaperLib.SequenceSpace.IsModulusFunction.const_mul`, `PaperLib.SequenceSpace.IsModulusFunction.add`, `PaperLib.SequenceSpace.IsModulusFunction.comp`, `PaperLib.SequenceSpace.IsModulusFunction.of_concaveOn`: discrete dilation bounds, finite subadditivity, subadditive modulus of continuity on $[0, \infty)$, cone and composition closure, and the concavity criterion.
- `PaperLib.SequenceSpace.IsModulusFunction.isCompatibleModulus_iff_eventually`, `PaperLib.SequenceSpace.IsModulusFunction.isUnboundedModulus_of_isCompatibleModulus`: eventual $\varepsilon$–$\delta$ characterization and automatic unboundedness of compatible moduli.
- `PaperLib.SequenceSpace.isModulusFunction_id`, `PaperLib.SequenceSpace.isCompatibleModulus_id`, `PaperLib.SequenceSpace.isModulusFunction_rpow`, `PaperLib.SequenceSpace.modulusRatioLimsup_rpow`, `PaperLib.SequenceSpace.isCompatibleModulus_rpow`, `PaperLib.SequenceSpace.isModulusFunction_rpow_add_rpow`, `PaperLib.SequenceSpace.isCompatibleModulus_rpow_add_rpow`, `PaperLib.SequenceSpace.isModulusFunction_div_add_one`, `PaperLib.SequenceSpace.not_isUnboundedModulus_div_add_one`, `PaperLib.SequenceSpace.not_isCompatibleModulus_div_add_one`, `PaperLib.SequenceSpace.isModulusFunction_add_div_add_one`, `PaperLib.SequenceSpace.isCompatibleModulus_add_div_add_one`, `PaperLib.SequenceSpace.isModulusFunction_log_add_one`, `PaperLib.SequenceSpace.tendsto_log_one_add_mul_div_log_one_add`, `PaperLib.SequenceSpace.not_isCompatibleModulus_log_add_one`, `PaperLib.SequenceSpace.isModulusFunction_rpow_add_log_add_one`, `PaperLib.SequenceSpace.isCompatibleModulus_rpow_add_log_add_one`, `PaperLib.SequenceSpace.tendsto_add_log_div_add_log`, `PaperLib.SequenceSpace.isModulusFunction_lambertW`, `PaperLib.SequenceSpace.tendsto_lambertW_mul_div_lambertW`, `PaperLib.SequenceSpace.not_isCompatibleModulus_lambertW`: canonical compatible and non-compatible examples.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SequenceSpace / Summability / ModulusFunction. (72 declarations; Maddox 1986; Lascarides 1971; Aizpuru, Listán-García & Rambla-Barreno 2014; Connor 1989)

**Sources**: [Boos & Cass 2000](https://doi.org/10.1093/oso/9780198501657.001.0001), *Classical and Modern Methods in Summability*; [Carothers 2004](https://doi.org/10.1017/cbo9780511614057), *A Short Course on Banach Space Theory*; [Maddox 1986](https://doi.org/10.1017/s0305004100065968), *Sequence spaces defined by a modulus*; [Lascarides 1971](https://doi.org/10.2140/pjm.1971.38.487), *A study of certain sequence spaces of Maddox and a generalization of a theorem of Iyer*; [Aizpuru, Listán-García & Rambla-Barreno 2014](https://doi.org/10.2989/16073606.2014.894682), *Density by moduli and statistical convergence*; [Connor 1989](https://doi.org/10.4153/cmb-1989-029-3), *On Strong Matrix Summability with Respect to a Modulus and Statistical Convergence*


### Symmetric Sequence Spaces, Fundamental Functions, and Classical Models

`PaperLib.Analysis.SequenceSpace.Symmetric.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SequenceSpace/Symmetric/Basic.lean) · 42 public theorems · 8 definitions · 1,041 lines

This module develops the theory of symmetric ($1$-unconditional, permutation-invariant, normalized) complete quasi-normed and Banach scalar sequence spaces over `𝕜` (`[RCLike 𝕜]`), their fundamental functions, Erdős's monotone completely multiplicative dichotomy, subsequence contraction under injective reindexing, and the canonical classical sequence space models $\ell^p(\mathbb{N}, \mathbb{K})$ ($0 < p < \infty$), $\ell^\infty(\mathbb{N}, \mathbb{K})$, and $c_0(\mathbb{N}, \mathbb{K})$.

**Main definitions**

- `PaperLib.SequenceSpace.SymmetricSequenceSpace`: bundled symmetric complete quasi-normed sequence space modeled as a `Submodule 𝕜 (ℕ → 𝕜)` with a $1$-unconditional, `Equiv.Perm ℕ`-invariant, normalized quasi-norm `qnorm`.
- `PaperLib.SequenceSpace.SymmetricSequenceSpace.IsBanach`: genuine triangle-inequality predicate `∀ x y, X.qnorm (x + y) ≤ X.qnorm x + X.qnorm y`.
- `PaperLib.SequenceSpace.SymmetricSequenceSpace.fundamentalFn`: the fundamental function $\varphi_X(m) = \|\mathbf{1}_{\{0, \dots, m - 1\}}\|_X$.
- `PaperLib.SequenceSpace.lpSymmetricSpace`, `PaperLib.SequenceSpace.lInftySymmetricSpace`, `PaperLib.SequenceSpace.c0SymmetricSpace`: the canonical symmetric sequence spaces $\ell^p$ ($0 < p < \infty$, including the quasi-Banach range $0 < p < 1$), $\ell^\infty$, and $c_0$.

**Main results**

- `PaperLib.SequenceSpace.SymmetricSequenceSpace.qnorm_single`, `PaperLib.SequenceSpace.SymmetricSequenceSpace.indicator_finset_mem`, `PaperLib.SequenceSpace.SymmetricSequenceSpace.finsupp_mem`, `PaperLib.SequenceSpace.SymmetricSequenceSpace.norm_apply_le_qnorm`: unit-vector normalization, finite support membership, and coordinate domination.
- `PaperLib.SequenceSpace.SymmetricSequenceSpace.comp_injective_mem`, `PaperLib.SequenceSpace.SymmetricSequenceSpace.IsBanach.qnorm_comp_injective_le`: closure under pulling back along arbitrary injective maps `ι : ℕ → ℕ`, with norm bound `1` in the Banach regime.
- `PaperLib.SequenceSpace.SymmetricSequenceSpace.qnorm_indicator_finset_eq_fundamentalFn`: invariance of the fundamental function across all finite subsets of cardinality $m$.
- `PaperLib.SequenceSpace.erdos_monotone_multiplicative`: a nondecreasing completely multiplicative function $\varphi : \mathbb{N} \to \mathbb{R}$ with $\varphi(1) = 1$ is either identically $1$ on $\mathbb{N}_{\ge 1}$ or a pure power $m^{1/p}$ for some $p > 0$.

**Literature-linked results**

- *theorem, exact match* — Erdős characterization of nondecreasing completely multiplicative arithmetic functions as constant one or pure real powers. (1 declaration; Erdős 1946)
- *theorem, close match* — Symmetric 1-unconditional quasi-normed and Banach sequence spaces, injective reindexing contraction, fundamental functions on finite indicators, and canonical lp, l-infinity, and c0 models. (41 declarations; Garling 1966; Zippin 1966)

**Sources**: [Lindenstrauss & Tzafriri 1977](https://doi.org/10.1007/978-3-642-66557-8), *Classical Banach Spaces I*; [Kalton, Peck & Roberts 1984](https://doi.org/10.1017/cbo9780511662447), *An F-space Sampler*; [Erdős 1946](https://doi.org/10.2307/1969031), *On the Distribution Function of Additive Functions*; [Garling 1966](https://doi.org/10.1112/plms/s3-16.1.85), *On Symmetric Sequence Spaces*; [Zippin 1966](https://doi.org/10.1007/bf02771642), *On perfectly homogeneous bases in Banach spaces*


### Coordinate Tensor Stability, Plücker Summability, and Feldman's Converse Conjecture

`PaperLib.Analysis.SequenceSpace.Symmetric.TensorStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SequenceSpace/Symmetric/TensorStability.lean) · 42 public theorems · 7 definitions · 1,002 lines

Flags: states conjecture(s)

This module develops isometric coordinate tensor stability for symmetric sequence spaces over `𝕜` (`[RCLike 𝕜]`), proves bijection independence across all pairings `ℕ ≃ ℕ × ℕ`, establishes tensor stability of the canonical models $\ell^p(\mathbb{N}, \mathbb{K})$ ($0 < p < \infty$), $\ell^\infty(\mathbb{N}, \mathbb{K})$, and $c_0(\mathbb{N}, \mathbb{K})$, deduces complete multiplicativity and the Ostrowski–Erdős power-law dichotomy for the fundamental function of any tensor-stable space, constructs a symmetric Banach counterexample on $\ell^2(\mathbb{N}, \mathbb{K})$ failing tensor stability, proves $n$-fold tensor stability and the $n!$ Plücker coordinate norm bound for frames in any tensor-stable symmetric Banach sequence space, and states Feldman's Tensor-Stability Converse Conjecture together with conditional invariant-classification corollaries.

**Main definitions**

- `PaperLib.SequenceSpace.SymmetricSequenceSpace.IsTensorStable`: isometric coordinate tensor stability along bijections `ψ : ℕ ≃ ℕ × ℕ`.
- `PaperLib.SequenceSpace.l2InfAvgSymmetricSpace`: symmetric Banach sequence space on $\ell^2(\mathbb{N}, \mathbb{K})$ with norm $(\|x\|_2 + \|x\|_\infty)/2$.
- `PaperLib.SequenceSpace.SymmetricSequenceSpace.IsIsometricToModel`: model isometry between symmetric sequence spaces.
- `PaperLib.SequenceSpace.TensorStabilityConjectureFor`, `PaperLib.SequenceSpace.TensorStabilityConjecture`: Feldman's Tensor-Stability Converse Conjecture.

**Main results**

- `PaperLib.SequenceSpace.SymmetricSequenceSpace.isTensorStable_iff_of_equiv`, `PaperLib.SequenceSpace.SymmetricSequenceSpace.isTensorStable_iff_pairEquiv`: equivalence between tensor stability at a single pairing bijection and tensor stability at all bijections `ℕ ≃ ℕ × ℕ`.
- `PaperLib.SequenceSpace.isTensorStable_lpSymmetricSpace`, `PaperLib.SequenceSpace.isTensorStable_lInftySymmetricSpace`, `PaperLib.SequenceSpace.isTensorStable_c0SymmetricSpace`: tensor stability of $\ell^p$ ($0 < p < \infty$), $\ell^\infty$, and $c_0$.
- `PaperLib.SequenceSpace.SymmetricSequenceSpace.IsTensorStable.fundamentalFn_mul`, `PaperLib.SequenceSpace.SymmetricSequenceSpace.IsTensorStable.fundamentalFn_eq_one_or_rpow`: multiplicativity $\varphi_X(mn) = \varphi_X(m)\varphi_X(n)$ and the power-law dichotomy for tensor-stable symmetric sequence spaces.
- `PaperLib.SequenceSpace.isBanach_l2InfAvgSymmetricSpace`, `PaperLib.SequenceSpace.not_isTensorStable_l2InfAvgSymmetricSpace`: refutation of automatic tensor stability ($\varphi(4) = 3/2 \neq (\sqrt{2} + 1)^2 / 4 = \varphi(2)^2$).
- `PaperLib.SequenceSpace.SymmetricSequenceSpace.IsTensorStable.prod_mem`, `PaperLib.SequenceSpace.SymmetricSequenceSpace.IsTensorStable.qnorm_prod`, `PaperLib.SequenceSpace.SymmetricSequenceSpace.IsTensorStable.plucker_mem`, `PaperLib.SequenceSpace.SymmetricSequenceSpace.IsTensorStable.qnorm_plucker_le`: $n$-fold coordinate tensor stability for $n \ge 1$ and the $n!$ Plücker coordinate bound along any bijection `ℕ ≃ Set.powersetCard ℕ n`.

**Literature-linked results**

- *conjecture, close match* — Open converse classification conjecture characterizing isometrically tensor-stable symmetric sequence spaces over a given scalar field as model-isometric to lp, l-infinity, or c0. (1 declaration; Zippin 1966; Garling 1966)
- *conjecture, close match* — Universe-polymorphic open converse classification conjecture for isometrically tensor-stable symmetric sequence spaces across all RCLike scalar fields. (1 declaration; Zippin 1966; Garling 1966)
- *theorem, close match* — Bijection-independent coordinate tensor stability, tensor stability of lp, l-infinity, and c0, multiplicative power-law dichotomy for fundamental functions, symmetric counterexample norm, and n-fold Plücker coordinate bounds. (24 declarations; Gelbaum & Gil de Lamadrid 1961; Fremlin 1974; Erdős 1946)
- *theorem, close match* — Model-isometry invariants among canonical symmetric sequence spaces and conditional isometric classification and automatic Banach subadditivity consequences. (18 declarations; Zippin 1966; Garling 1966)

**Sources**: [Lindenstrauss & Tzafriri 1977](https://doi.org/10.1007/978-3-642-66557-8), *Classical Banach Spaces I*; [Ryan 2002](https://doi.org/10.1007/978-1-4471-3903-4), *Introduction to Tensor Products of Banach Spaces*; [Defant & Floret 1993](https://doi.org/10.1016/s0304-0208(08)x7019-7), *Tensor Norms and Operator Ideals*; [Zippin 1966](https://doi.org/10.1007/bf02771642), *On perfectly homogeneous bases in Banach spaces*; [Garling 1966](https://doi.org/10.1112/plms/s3-16.1.85), *On Symmetric Sequence Spaces*; [Gelbaum & Gil de Lamadrid 1961](https://doi.org/10.2140/pjm.1961.11.1281), *Bases of tensor products of Banach spaces*; [Fremlin 1974](https://doi.org/10.1007/bf01344164), *Tensor products of Banach lattices*; [Erdős 1946](https://doi.org/10.2307/1969031), *On the Distribution Function of Additive Functions*


### Unilateral Weighted Shifts on `C₀(ℕ, 𝕜)` and `ℓ^p(ℕ, 𝕜)`

`PaperLib.Analysis.SequenceSpace.UnilateralShift.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SequenceSpace/UnilateralShift/Basic.lean) · 66 public theorems · 6 definitions · 991 lines

Canonical Fréchet sequence space and unilateral basis instances on `C₀(ℕ, 𝕜)` and `ℓ^p(ℕ, 𝕜)`, consecutive weight products `SequenceSpace.blockProd`, continuous unilateral weighted backward shifts `B_w` with exact continuity and surjectivity characterizations, weighted right-inverse forward shifts `S_w` with iterate formulas and disjoint-support norm bounds, and concrete sharpness witnesses.

**Main declarations**

- `SequenceSpace.instIsFrechetSequenceSpaceC0Nat`, `SequenceSpace.instHasCanonicalBasisNatC0`, `SequenceSpace.separableSpace_c0_nat`, `SequenceSpace.instSeparableSpaceC0Nat`, `SequenceSpace.instIsFrechetSequenceSpaceLpNat`, `SequenceSpace.hasCanonicalBasisNatLp`, `SequenceSpace.separableSpace_lp_nat`, `SequenceSpace.lp_nat_nontrivial`.
- `SequenceSpace.blockProd` and its product-splitting, monotonicity, and positivity API.
- `SequenceSpace.isUniBackwardInv_c0_iff`, `SequenceSpace.exists_c0UniBackwardShiftCLM_iff`, `SequenceSpace.c0UniBackwardShiftCLM`, `SequenceSpace.c0UniForwardShiftCLM`, `SequenceSpace.surjective_c0UniBackwardShiftCLM_iff`, `SequenceSpace.norm_c0UniForwardShiftCLM_pow_le_add_ker`, `SequenceSpace.norm_c0UniForwardShiftCLM_pow_apply_le`.
- `SequenceSpace.isUniBackwardInv_lp_iff`, `SequenceSpace.exists_lpUniBackwardShiftCLM_iff`, `SequenceSpace.lpUniBackwardShiftCLM`, `SequenceSpace.lpUniForwardShiftCLM`, `SequenceSpace.surjective_lpUniBackwardShiftCLM_iff`, `SequenceSpace.norm_lpUniForwardShiftCLM_pow_le_add_ker`, `SequenceSpace.norm_lpUniForwardShiftCLM_pow_apply_le`.

**Sources**: [Salas 1995](https://doi.org/10.1090/s0002-9947-1995-1249890-6), *Hypercyclic Weighted Shifts*; [Lambert 1971](https://doi.org/10.2140/pjm.1971.39.717), *Strictly cyclic operator algebras*; [Bayart & Matheron 2009](https://doi.org/10.1017/cbo9780511581113), *Dynamics of Linear Operators*; [Grosse-Erdmann & Peris 2011](https://doi.org/10.1007/978-1-4471-2170-1), *Linear Chaos*


### WOT Strict Cyclicity, Shields' Invertibility, and the Kerlin–Lambert Criterion

`PaperLib.Analysis.SequenceSpace.UnilateralShift.StrictCyclicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SequenceSpace/UnilateralShift/StrictCyclicity.lean) · 20 public theorems · 6 definitions · 768 lines

Weak-operator-topology singly generated operator algebras `ContinuousLinearMap.wotAdjoin`, strict cyclicity (`IsStrictlyCyclicFor`, `IsStrictlyCyclic`), Shields' injectivity and evaluation-map invertibility for unilateral forward weighted shifts on `ℓ^p(ℕ, ℂ)` (`p < ∞`), and the Kerlin–Lambert `r`-power summability criterion (`1 < p < ∞`), together with the harmonic-shift witness.

**Main declarations**

- `ContinuousLinearMap.wotAdjoin`, `ContinuousLinearMap.IsStrictlyCyclicFor`, `ContinuousLinearMap.IsStrictlyCyclic`, `ContinuousLinearMap.wotAdjoin_mul_comm`, `ContinuousLinearMap.isStrictlyCyclic_conj_iff`.
- `SequenceSpace.ne_zero_of_isStrictlyCyclic_lpForwardWeightedShiftCLM`, `SequenceSpace.injective_of_isStrictlyCyclic_lpForwardWeightedShiftCLM`, `SequenceSpace.exists_eval_single_zero_equiv`, `SequenceSpace.isStrictlyCyclicFor_single_zero_of_isStrictlyCyclic`, `SequenceSpace.exists_pos_mul_norm_le_apply_single_zero_of_isStrictlyCyclic`.
- `SequenceSpace.isStrictlyCyclic_lpForwardWeightedShiftCLM_of_antitone_summable_rpow`, `SequenceSpace.isStrictlyCyclic_harmonic_lpForwardWeightedShiftCLM`.

**Sources**: [Lambert 1971](https://doi.org/10.2140/pjm.1971.39.717), *Strictly cyclic operator algebras*; [Embry 1973](https://doi.org/10.2140/pjm.1973.45.443), *Strictly cyclic operator algebras on a Banach space*; [Dales 2001](https://doi.org/10.1093/oso/9780198500131.001.0001), *Banach Algebras and Automatic Continuity*; [Conway 1985](https://doi.org/10.1007/978-1-4757-3828-5), *A Course in Functional Analysis*


### Strong Hypercyclicity of Unilateral Weighted Shifts

`PaperLib.Analysis.SequenceSpace.UnilateralShift.StrongHypercyclicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SequenceSpace/UnilateralShift/StrongHypercyclicity.lean) · 12 public theorems · 0 definitions · 701 lines

Strong hypercyclicity characterizations, necessary and sufficient weight conditions, and positive/ negative dynamical witnesses for unilateral weighted backward shifts `B_w` on `C₀(ℕ, 𝕜)` and `ℓ^p(ℕ, 𝕜)` (`1 ≤ p < ∞`).

**Main declarations**

- `SequenceSpace.isStronglyHypercyclic_c0UniBackwardShiftCLM_iff_of_surj`, `SequenceSpace.isStronglyHypercyclic_lpUniBackwardShiftCLM_iff_of_surj`, `SequenceSpace.isStronglyHypercyclic_c0UniBackwardShiftCLM_iff`, `SequenceSpace.isStronglyHypercyclic_lpUniBackwardShiftCLM_iff`: strong hypercyclicity characterizations.
- `SequenceSpace.not_summable_iInf_blockProd_of_isStronglyHypercyclic_lp`, `SequenceSpace.pos_limsup_iInf_blockProd_of_isStronglyHypercyclic_c0`, `SequenceSpace.not_summable_blockProd_seq_of_isStronglyHypercyclic_lp`, `SequenceSpace.not_tendsto_zero_blockProd_seq_of_isStronglyHypercyclic_c0`, `SequenceSpace.isStronglyHypercyclic_c0UniBackwardShiftCLM_of_forall_lt`, `SequenceSpace.isStronglyHypercyclic_lpUniBackwardShiftCLM_of_forall_lt`: necessary and sufficient weight conditions for strong hypercyclicity.
- `SequenceSpace.const_two_uniBackwardShift_hypermixing`, `SequenceSpace.const_one_uniBackwardShift_not_stronglyHypercyclic`: positive (`w ≡ 2`) and negative (`w ≡ 1`) dynamical witnesses.

**Sources**: [Salas 1995](https://doi.org/10.1090/s0002-9947-1995-1249890-6), *Hypercyclic Weighted Shifts*; [Bayart & Matheron 2009](https://doi.org/10.1017/cbo9780511581113), *Dynamics of Linear Operators*; [Grosse-Erdmann & Peris 2011](https://doi.org/10.1007/978-1-4471-2170-1), *Linear Chaos*


### Ultra Hypercyclicity and Hypermixing of Unilateral Weighted Shifts

`PaperLib.Analysis.SequenceSpace.UnilateralShift.UltraHypercyclicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SequenceSpace/UnilateralShift/UltraHypercyclicity.lean) · 24 public theorems · 1 definitions · 991 lines

Weight characterizations for ultra hypercyclicity and hypermixing of unilateral weighted backward shifts `B_w` on `C₀(ℕ, 𝕜)` and `ℓ^p(ℕ, 𝕜)` (`1 ≤ p < ∞`), together with the guarded `EReal` `limsup` API, block-product bounds, basis-vector convergence equivalence, and the topological mixing necessary condition `blockProd w 1 n → ∞`.

**Main declarations**

- `SequenceSpace.pos_limsup_ereal_ofReal_iff`, `SequenceSpace.pos_limsup_ereal_ofReal_iff_not_tendsto_zero`: guarded `EReal` `limsup` API.
- `SequenceSpace.blockProd_pos_of_one_le`, `SequenceSpace.pow_iInf_le_blockProd`, `SequenceSpace.blockProd_le_pow_iSup`, `SequenceSpace.iInf_blockProd_pos`, `SequenceSpace.sum_lp_single_apply`, `SequenceSpace.norm_lp_shift_trunc_le`, `SequenceSpace.norm_c0_shift_trunc_le`: shared block-product and truncated-shift norm helpers.
- `SequenceSpace.tendsto_blockProd_iff_forall`, `SequenceSpace.tendsto_c0UniForwardShiftCLM_pow_single_iff_forall`, `SequenceSpace.tendsto_lpUniForwardShiftCLM_pow_single_iff_forall`: basis-vector convergence equivalence.
- `SequenceSpace.c0UniBackwardShiftCLM_isUltraHypercyclicFor_tfae`, `SequenceSpace.lpUniBackwardShiftCLM_isUltraHypercyclicFor_tfae`, `SequenceSpace.isUltraHypercyclicFor_c0UniBackwardShiftCLM_iff`, `SequenceSpace.isUltraHypercyclicFor_lpUniBackwardShiftCLM_iff`, `SequenceSpace.isUltraHypercyclic_c0UniBackwardShiftCLM_iff`, `SequenceSpace.isUltraHypercyclic_lpUniBackwardShiftCLM_iff`: ultra hypercyclicity characterizations.
- `SequenceSpace.c0UniBackwardShiftCLM_isHypermixing_tfae`, `SequenceSpace.lpUniBackwardShiftCLM_isHypermixing_tfae`, `SequenceSpace.isHypermixing_c0UniBackwardShiftCLM_iff`, `SequenceSpace.isHypermixing_lpUniBackwardShiftCLM_iff`, `SequenceSpace.tendsto_blockProd_of_isTopologicallyMixing_c0`, `SequenceSpace.tendsto_blockProd_of_isTopologicallyMixing_lp`: hypermixing characterization and topological mixing necessary condition.

**Sources**: [Salas 1995](https://doi.org/10.1090/s0002-9947-1995-1249890-6), *Hypercyclic Weighted Shifts*; [Bayart & Matheron 2009](https://doi.org/10.1017/cbo9780511581113), *Dynamics of Linear Operators*; [Grosse-Erdmann & Peris 2011](https://doi.org/10.1007/978-1-4471-2170-1), *Linear Chaos*


### Vector-Valued Sequence Spaces: Canonical Instances and Duality

`PaperLib.Analysis.SequenceSpace.VectorSequence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SequenceSpace/VectorSequence.lean) · 14 public theorems · 10 definitions · 911 lines

Convenience `Fact` instances for canonical sequence spaces (`ℓ^p`, `c_0`, and Köthe duals) together with the operator-space duality identifications for `SequenceSpace.WeakStarSeqSpace` and `SequenceSpace.WeakSeqSpace`, the AK-property of reflexive Köthe duals, and the equality $\lambda^w(X^*) = \lambda^{w^*}(X^*)$.

**Main declarations**

- **Canonical `Fact` instances**: `SequenceSpace.instFactIsBKSpaceOfIsAKSpace`, `SequenceSpace.instFactHasFinSpanSeqOfIsAKSpace`, `SequenceSpace.instFactIsBKSpaceLp`, `SequenceSpace.instFactIsAKSpaceLp`, `SequenceSpace.instFactIsNormalSeqSpaceLp`, `SequenceSpace.instFactIsMonotoneSeqNormLp`, `SequenceSpace.instFactIsKSymmetricSeqNormLp`, `SequenceSpace.instFactIsSymmetricSeqSpaceLp`, `SequenceSpace.instFactHasFinSpanSeqLp`, `SequenceSpace.instFactIsKoethePerfectLp`, `SequenceSpace.instFactIsBKSpaceC0`, `SequenceSpace.instFactIsAKSpaceC0`, `SequenceSpace.instFactIsNormalSeqSpaceC0`, `SequenceSpace.instFactIsMonotoneSeqNormC0`, `SequenceSpace.instFactIsKSymmetricSeqNormC0`, `SequenceSpace.instFactIsSymmetricSeqSpaceC0`, `SequenceSpace.instFactHasFinSpanSeqC0`, `SequenceSpace.isSymmetricSeqSpace_koetheDualSpace`, `SequenceSpace.instFactIsSymmetricSeqSpaceKoetheDualSpace`, `SequenceSpace.isKoethePerfect_koetheDualSpace`, `SequenceSpace.instFactIsKoethePerfectKoetheDualSpace`, `SequenceSpace.instFactIsNormalSeqSpaceKoetheDualSpace`, `SequenceSpace.instFactIsMonotoneSeqNormKoetheDualSpace`, `SequenceSpace.instFactIsAKSpaceKoetheDualSpace`.
- **Duality identifications**: `SequenceSpace.weakStarSeqSpaceEquivCLM`, `SequenceSpace.strongDualEquivKoetheDual`, `SequenceSpace.koetheDual_isAKSpace_of_reflexive`, `SequenceSpace.weakSeqSpaceEquivCLM`, `SequenceSpace.hasSum_weakSeqSpaceEquivCLM`, `SequenceSpace.weakSeqSpaceEquivCLM_apply`, `SequenceSpace.weakSeqSpaceStrongDualEquivWeakStarSeqSpace`, `SequenceSpace.norm_weakSeqSpace_strongDual_eq`, `SequenceSpace.weakSeqSpace_eq_weakStarSeqSpace`.

**Sources**: [Jacob 1977](https://doi.org/10.2140/pjm.1977.70.179), *Matrix transformations involving simple sequence spaces*; [Phillips 1940](https://doi.org/10.1090/s0002-9947-1940-0004094-3), *On Linear Transformations*; [Diestel 1984](https://doi.org/10.1007/978-1-4612-5200-9), *Sequences and Series in Banach Spaces*; [Köthe 1983](https://doi.org/10.1007/978-3-642-64988-2), *Topological Vector Spaces I*


### Vector-Valued Strong, Weak, and Weak-* Sequence Spaces

`PaperLib.Analysis.SequenceSpace.VectorSequenceCore` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SequenceSpace/VectorSequenceCore.lean) · 50 public theorems · 14 definitions · 937 lines

Core definitions, algebraic structure, operator/coordinate norms, completeness, finite-support embeddings, and section truncations for the vector-valued strong sequence space `SequenceSpace.StrongSeqSpace`, weak sequence space `SequenceSpace.WeakSeqSpace`, and weak-* sequence space `SequenceSpace.WeakStarSeqSpace` associated to a sequence space `(E, ι)` and a normed space `X`.

**Main declarations**

- **Strong vector sequence space $\lambda^s(X)$**: `SequenceSpace.StrongSeqSpace`, `SequenceSpace.StrongSeqSpace.normElem`, `SequenceSpace.StrongSeqSpace.ι_normElem`, `SequenceSpace.StrongSeqSpace.instNormedAddCommGroup`, `SequenceSpace.StrongSeqSpace.instNormedSpace`, `SequenceSpace.StrongSeqSpace.instCompleteSpace`, `SequenceSpace.StrongSeqSpace.norm_def`, `SequenceSpace.StrongSeqSpace.ofFin`, `SequenceSpace.StrongSeqSpace.prefixSeq`, `SequenceSpace.StrongSeqSpace.prefix_norm_le`, `SequenceSpace.StrongSeqSpace.tendsto_prefix`, `SequenceSpace.StrongSeqSpace.tendsto_prefix_norm`.
- **Weak vector sequence space $\lambda^w(X)$**: `SequenceSpace.WeakSeqSpace`, `SequenceSpace.WeakSeqSpace.evalCLM`, `SequenceSpace.WeakSeqSpace.ι_evalCLM`, `SequenceSpace.WeakSeqSpace.instNormedAddCommGroup`, `SequenceSpace.WeakSeqSpace.instNormedSpace`, `SequenceSpace.WeakSeqSpace.instCompleteSpace`, `SequenceSpace.WeakSeqSpace.norm_def`, `SequenceSpace.WeakSeqSpace.norm_eval_le`, `SequenceSpace.WeakSeqSpace.ofFin`, `SequenceSpace.WeakSeqSpace.prefixSeq`, `SequenceSpace.WeakSeqSpace.prefix_norm_le`.
- **Weak-* vector sequence space $\lambda^{w^*}(X^*)$**: `SequenceSpace.WeakStarSeqSpace`, `SequenceSpace.WeakStarSeqSpace.evalCLM`, `SequenceSpace.WeakStarSeqSpace.ι_evalCLM`, `SequenceSpace.WeakStarSeqSpace.instNormedAddCommGroup`, `SequenceSpace.WeakStarSeqSpace.instNormedSpace`, `SequenceSpace.WeakStarSeqSpace.instCompleteSpace`, `SequenceSpace.WeakStarSeqSpace.norm_def`, `SequenceSpace.WeakStarSeqSpace.norm_eval_le`, `SequenceSpace.WeakStarSeqSpace.ofFin`, `SequenceSpace.WeakStarSeqSpace.prefixSeq`, `SequenceSpace.WeakStarSeqSpace.prefix_norm_le`, `SequenceSpace.WeakStarSeqSpace.singleFunctional`, `SequenceSpace.WeakStarSeqSpace.norm_singleFunctional`.

**Sources**: [Jacob 1977](https://doi.org/10.2140/pjm.1977.70.179), *Matrix transformations involving simple sequence spaces*; [Sargent 1966](https://doi.org/10.1112/jlms/s1-41.1.79), *On Compact Matrix Transformations between Sectionally Bounded BK-Spaces*; [Köthe 1983](https://doi.org/10.1007/978-3-642-64988-2), *Topological Vector Spaces I*; [Wilansky 1984](https://doi.org/10.1016/s0304-0208(08)x7133-6), *Summability through Functional Analysis*


### Weighted Bochner Sequence Space Isometries, Density, and Duality

`PaperLib.Analysis.SequenceSpace.WeightedBochnerLp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SequenceSpace/WeightedBochnerLp.lean) · 56 public theorems · 13 definitions · 1,156 lines

This module extends the positively weighted sequence space `SequenceSpace.WeightedLp p w hw B` (`ℓ^p_w(ι, B)`) with weighted scalar norm-profile maps, coordinate-scaling linear isometric equivalences onto unweighted Bochner spaces `lp (fun _ : ι ↦ B) p`, unconditional coordinate series expansions, contractive inclusions and density across exponents `1 ≤ p ≤ q ≤ ∞`, and weighted scalar and Bochner Hölder duality `(ℓ^q_w(ι, B))* ≃ₗᵢ[𝕜] ℓ^p_{w⁻¹}(ι, B*)` for `q ≠ ∞`.

**Main declarations**

- `SequenceSpace.WeightedLp.memℓp_weighted`, `SequenceSpace.WeightedLp.toNormLp`, `SequenceSpace.WeightedLp.toUnitNormLp`, `SequenceSpace.WeightedLp.sum_rpow_le_norm_rpow`, `SequenceSpace.WeightedLp.norm_le_of_forall_sum_le`, `SequenceSpace.WeightedLp.uniformContinuous_coe`: 1-Lipschitz weighted norm profiles, partial-sum bounds, and uniform coordinate continuity.
- `SequenceSpace.WeightedLp.linearIsometryEquiv`, `SequenceSpace.WeightedLp.rclikeLinearIsometryEquiv`: coordinate-scaling isometric equivalences `WeightedLp p w hw B ≃ₗᵢ[𝕜] lp (fun _ : ι ↦ B) p`.
- `SequenceSpace.WeightedLp.norm_sum_single`, `SequenceSpace.WeightedLp.ofMemℓp_finsupp_sum_single`, `SequenceSpace.WeightedLp.hasSum_single`: finite-sum norm identity, finite-support decomposition, and unconditional coordinate series for `p ≠ ∞`.
- `SequenceSpace.WeightedLp.inclusionCLM`, `SequenceSpace.WeightedLp.denseRange_inclusionCLM_of_le`, `SequenceSpace.WeightedLp.denseRange_inclusionCLM_one`, `SequenceSpace.WeightedLp.dense_span_single`, `SequenceSpace.WeightedLp.dense_finSupport`: contractive embeddings across exponents `p ≤ q` and density for `p ≠ ∞`.
- `SequenceSpace.WeightedLp.dualPairing`, `SequenceSpace.WeightedLp.dualEquiv`, `SequenceSpace.WeightedLp.bochnerDualPairing`, `SequenceSpace.WeightedLp.bochnerDualEquiv`: weighted Hölder pairings and isometric continuous duals in both scalar and Bochner settings.
- `SequenceSpace.WeightedLp.polyWeight_witness_nontrivial_and_norm_single`, `SequenceSpace.WeightedLp.polyWeight_strict_inclusion_one_two`, `SequenceSpace.WeightedLp.polyWeight_not_hasSum_single_top`: concrete polynomial-weight separation and sharpness witnesses.

**Sources**: [Schur 1921](https://doi.org/10.1515/crll.1921.151.79), *Über lineare Transformationen in der Theorie der unendlichen Reihen.*; [Maddox 1968](https://doi.org/10.1017/s0305004100042894), *Paranormed sequence spaces generated by infinite matrices*; [García-Cuerva & Rubio de Francia 1985](https://doi.org/10.1016/s0304-0208(08)x7154-3), *Weighted Norm Inequalities and Related Topics*; [Diestel 1984](https://doi.org/10.1007/978-1-4612-5200-9), *Sequences and Series in Banach Spaces*


### Weighted Null Sequence Spaces $c_0(w)$ and Their Matrix Classes

`PaperLib.Analysis.SequenceSpace.WeightedC0` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SequenceSpace/WeightedC0.lean) · 85 public theorems · 19 definitions · 1,468 lines

This module defines the positively weighted vector-valued null sequence space `SequenceSpace.WeightedC0 w hw X` over an arbitrary index type $\iota$, strictly positive weight $w : \iota \to (0, \infty)$, and normed additive commutative group $X$, consisting of families $f : \iota \to X$ satisfying $w(i) \|f(i)\|_X \to 0$ along the cofinite filter.

**Main declarations**

- **Carrier and Banach structure**: `SequenceSpace.WeightedC0`, `WeightedC0.ext`, `WeightedC0.toFun_eq_coe`, `WeightedC0.tendsto_mul_norm`, `WeightedC0.ofTendsto`, `WeightedC0.memℓp_infty_of_tendsto`, `WeightedC0.toWeightedLp`, `WeightedC0.toWeightedLpLI`, diamond-free `NormedAddCommGroup`, `NormedSpace 𝕜`, and `CompleteSpace`.
- **Coordinate and norm API**: `coe_zero`, `coe_add`, `coe_neg`, `coe_sub`, `coe_nsmul`, `coe_zsmul`, `coe_smul`, `coe_sum`, `zero_apply`, `add_apply`, `neg_apply`, `sub_apply`, `smul_apply`, `sum_apply`, `norm_mul_apply_le_norm`, `norm_apply_le_div`, `norm_eq_ciSup_mul`, `norm_le_of_forall_mul_le`, `bddAbove_range_mul_norm`.
- **Operators, basis, and diagonal isometry**: `WeightedC0.evalCLM`, `WeightedC0.norm_evalCLM`, `WeightedC0.single`, `WeightedC0.norm_single`, `WeightedC0.singleCLM`, `WeightedC0.norm_singleCLM`, `WeightedC0.changeWeight`, `WeightedC0.norm_changeWeight_le`, `WeightedC0.hasSum_single`, `WeightedC0.hasSum_smul_single`, `WeightedC0.toC0Equiv`.
- **Isometric dual $c_0(w)^* \simeq_{\mathrm{li}} \ell^1_{w^{-1}}$**: `WeightedC0.invPos`, `WeightedC0.sum_inv_mul_norm_apply_single_one_le`, `WeightedC0.summable_inv_mul_norm_apply_single_one`, `WeightedC0.dualEquiv`, `WeightedC0.dualEquiv_apply`, `WeightedC0.dualEquiv_symm_apply`, `WeightedC0.norm_strongDual_eq_tsum_inv`.
- **BK/AK structure and weighted matrix classes on $\mathbb{N}$**: `SequenceSpace.weightedC0ToSeqLM`, `SequenceSpace.weightedLpToSeqLM`, `SequenceSpace.isBKSpace_weightedC0`, `SequenceSpace.isAKSpace_weightedC0`, `SequenceSpace.weightedC0SchauderBasis`, `SequenceSpace.diagConjMatrix`, `SequenceSpace.HasBoundedWeightedRowL1`, `SequenceSpace.mem_betaDual_weightedC0_iff`, `SequenceSpace.betaDualNorm_weightedC0_eq_tsum`, `SequenceSpace.memMatrixClass_weightedC0_lInfty_iff`, `SequenceSpace.memMatrixClass_weightedC0_weightedC0_iff`, `SequenceSpace.norm_matrixTransformCLM_weightedC0`, `SequenceSpace.hausdorffNoncompactness_matrixTransformCLM_weightedC0`, `SequenceSpace.isCompactOperator_matrixTransformCLM_weightedC0_iff`.
- **Vanishing-infimum separation witnesses**: `SequenceSpace.decayInvWeight`, `SequenceSpace.geomHalfWeight`, `SequenceSpace.iInf_decayInvWeight`, `SequenceSpace.decayInvSqrtWitness`, `SequenceSpace.not_memLInftySeq_decayInvSqrtWitness`, `SequenceSpace.not_memC0Seq_decayInvSqrtWitness`.

**Sources**: [Mursaleen & Noman 2011](https://doi.org/10.7153/oam-05-35), *The Hausdorff measure of noncompactness of matrix operators on some BK spaces*; [Djolović & Malkowsky 2007](https://doi.org/10.1016/j.jmaa.2007.08.021), *A note on compact operators on matrix domains*; [Banaś & Mursaleen 2014](https://doi.org/10.1007/978-81-322-1886-9), *Sequence Spaces and Measures of Noncompactness with Applications to Differential and Integral Equations*; [Wilansky 1984](https://doi.org/10.1016/s0304-0208(08)x7133-6), *Summability through Functional Analysis*


### Generalized Weighted Discrete Hardy Identities, Lower Bounds, and Optimality

`PaperLib.Analysis.SequenceSpace.WeightedHardy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SequenceSpace/WeightedHardy.lean) · 12 public theorems · 2 definitions · 901 lines

Flags: 1 formalization caveat

This module develops the generalized weighted discrete Hardy inequality in one dimension over `[RCLike 𝕜]` for arbitrary positive weights `(λ_n, g_n)`:

- **Remainder identity and Hardy inequality**: exact finite-horizon identity expressing `∑_{n=1}^N ‖A n - A (n - 1)‖^2 / λ_n - ∑_{n=1}^N w_n(λ, g) ‖A n‖^2` as a sum of squares plus a boundary term, yielding the weighted discrete Hardy inequality for `A ∈ C_c(ℕ₀)` with `A 0 = 0`.
- **Pointwise cutoff optimality criterion**: if `wtilde ≥ w(λ, g)` satisfies the weighted Hardy inequality and `(γ^N)` is a finitely supported cutoff sequence tending pointwise to `1` with vanishing weighted gradient energy, then `wtilde = w(λ, g)`.
- **Power weights (`g_n = n^β`)**: when `0 < β < 1` and `0 < λ_n ≤ λ_{n+1}`, we obtain the strict quadratic lower bound `(β (1 - β) / (2 n^2)) (1/λ_n + 1/λ_{n+1}) < w_n(λ, n^β)`, and for `0 < β ≤ 1 / 2` and `1 ≤ λ_n`, optimality of `w_n(λ, n^β)` via an unweighted logarithmic cutoff.

**Main declarations**

- `SequenceSpace.hardyPotentialWeight`, `SequenceSpace.discrete_weighted_hardy_eq`, `SequenceSpace.discrete_weighted_hardy_le_finset`, `SequenceSpace.discrete_weighted_hardy_le_finsupp`, `SequenceSpace.discrete_weighted_hardy_optimal`.
- `SequenceSpace.hardyPotentialWeight_power_gt`, `SequenceSpace.discrete_weighted_hardy_power_lt`, `SequenceSpace.hardyPotentialWeight_power_optimal`.

**Sources**: [Keller, Pinchover & Pogorzelski 2018](https://doi.org/10.1007/s00220-018-3107-y), *Optimal Hardy inequalities for Schrödinger operators on graphs*; [Keller, Pinchover & Pogorzelski 2018](https://doi.org/10.1080/00029890.2018.1420995), *An Improved Discrete Hardy Inequality*; [Balinsky, Evans & Lewis 2015](https://doi.org/10.1007/978-3-319-22870-9), *The Analysis and Geometry of Hardy's Inequality*; [Grosse-Erdmann 1998](https://doi.org/10.1007/bfb0093486), *The Blocking Technique, Weighted Mean Operators and Hardy's Inequality*


### Weighted Hilbert Sequence Spaces $\ell^2_w(\iota, X)$

`PaperLib.Analysis.SequenceSpace.WeightedHilbert` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SequenceSpace/WeightedHilbert.lean) · 25 public theorems · 7 definitions · 451 lines

This module equips `SequenceSpace.ScaledNorm r hr E` and `SequenceSpace.WeightedLp 2 w hw E` with their canonical `InnerProductSpace 𝕜` structures whenever `E` is a `𝕜`-inner product space (`𝕜 ∈ {ℝ, ℂ}`), yielding a Hilbert space whenever `E` is complete.

**Main declarations**

- `SequenceSpace.ScaledNorm.instInner`, `SequenceSpace.ScaledNorm.instInnerProductSpace`, `SequenceSpace.ScaledNorm.inner_def`: scaled inner product `r ^ 2 * ⟪x.val, y.val⟫_𝕜`.
- `SequenceSpace.WeightedLp.instInner`, `SequenceSpace.WeightedLp.instInnerProductSpace`, `SequenceSpace.WeightedLp.inner_def`, `SequenceSpace.WeightedLp.hasSum_inner`, `SequenceSpace.WeightedLp.summable_inner`, `SequenceSpace.WeightedLp.inner_eq_tsum`, `SequenceSpace.WeightedLp.inner_single_left`, `SequenceSpace.WeightedLp.inner_single_right`, `SequenceSpace.WeightedLp.norm_sq_eq_tsum`: weighted $\ell^2$ inner product API.
- `SequenceSpace.WeightedLp.weightedUnitVec`, `SequenceSpace.WeightedLp.orthonormal_weightedUnitVec`, `SequenceSpace.WeightedLp.hilbertBasis`, `SequenceSpace.WeightedLp.coe_hilbertBasis`, `SequenceSpace.WeightedLp.hilbertBasis_repr_apply`, `SequenceSpace.WeightedLp.hasSum_weightedUnitVec`: canonical orthonormal Hilbert basis of `WeightedLp 2 w hw 𝕜`.
- `SequenceSpace.WeightedLp.finSupportLinearIsometry`, `SequenceSpace.WeightedLp.finSupportLinearIsometry_apply`, `SequenceSpace.WeightedLp.range_finSupportLinearIsometry`, `SequenceSpace.WeightedLp.finSupportEquiv`: isometric embedding of `EuclideanSpace 𝕜 (Fin n)` into `WeightedLp 2 w hw 𝕜` when `∀ i < n, w i = 1`.
- `SequenceSpace.WeightedLp.ofUnitIntervalSeq`, `SequenceSpace.WeightedLp.norm_sq_ofUnitIntervalSeq_le`, `SequenceSpace.WeightedLp.geomHalfWeight`, `SequenceSpace.WeightedLp.summable_geomHalfWeight_sq`, `SequenceSpace.WeightedLp.not_memℓp_constOneWeight_two`: Hilbert-cube inclusion and summability-weight sharpness witnesses.

**Sources**: [Jabłoński, Jung & Stochel 2011](https://doi.org/10.1090/s0065-9266-2011-00644-1), *Weighted shifts on directed trees*; [Bennett 1996](https://doi.org/10.1090/memo/0576), *Factorizing the classical inequalities*; [Conway 1985](https://doi.org/10.1007/978-1-4757-3828-5), *A Course in Functional Analysis*; [Yosida 1965](https://doi.org/10.1007/978-3-642-52814-9), *Functional Analysis*


### Weighted Sequence Spaces $\ell^p_w(\iota, X)$

`PaperLib.Analysis.SequenceSpace.WeightedLp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SequenceSpace/WeightedLp.lean) · 73 public theorems · 22 definitions · 981 lines

This module defines positively weighted Banach sequence spaces `SequenceSpace.WeightedLp p w hw X` for arbitrary exponent $p \in [0, \infty]$, index type $\iota$, strictly positive weight $w : \iota \to (0, \infty)$, and normed additive commutative group $X$, without requiring any real scalar multiplication on $X$.

**Main declarations**

- **Scaled norm wrapper**: `SequenceSpace.ScaledNorm`, diamond-free `NormedAddCommGroup`, `NormedSpace 𝕜`, `CompleteSpace`, and `@[simp]` coordinate lemmas (`val_zero`, `val_add`, `val_neg`, `val_sub`, `val_nsmul`, `val_zsmul`, `val_smul`, `norm_def`).
- **Weighted $\ell^p$ space and Banach structure**: `SequenceSpace.WeightedLp`, `FunLike`, `WeightedLp.ext`, diamond-free `NormedAddCommGroup`, `NormedSpace 𝕜`, `WeightedLp.toLpEquiv`, `CompleteSpace`, and `@[simp, grind =]` coordinate lemmas (`coe_zero`, `coe_add`, `coe_neg`, `coe_sub`, `coe_nsmul`, `coe_zsmul`, `coe_smul`, `coe_sum`).
- **Element constructors and norm/summability API**: `WeightedLp.ofMemℓp`, `WeightedLp.ofBddAbove`, `WeightedLp.ofForallMulLe`, `WeightedLp.ofSummableOne`, `WeightedLp.ofSummableRpow`, `WeightedLp.norm_mul_apply_le_norm`, `WeightedLp.norm_apply_le_div`, `WeightedLp.bddAbove_range_mul_norm`, `WeightedLp.norm_eq_ciSup_mul`, `WeightedLp.norm_le_of_forall_mul_le`, `WeightedLp.hasSum_mul_norm_one`, `WeightedLp.summable_mul_norm_one`, `WeightedLp.norm_eq_tsum_mul_norm_one`, `WeightedLp.hasSum_mul_norm_rpow`, and `WeightedLp.norm_eq_tsum_rpow_mul`.
- **Operators and closed coordinate subspaces**: `WeightedLp.evalCLM`, `WeightedLp.norm_evalCLM_le`, `WeightedLp.single`, `WeightedLp.norm_single`, `WeightedLp.singleCLM`, `WeightedLp.norm_singleCLM_le`, `WeightedLp.changeWeight`, `WeightedLp.norm_changeWeight_le`, `WeightedLp.coordSubmodule`, `WeightedLp.isClosed_coordSubmodule`, `WeightedLp.completeSpace_coordSubmodule`, `WeightedLp.supportSubmodule`, `WeightedLp.isClosed_supportSubmodule`, and `WeightedLp.completeSpace_supportSubmodule`.
- **Infinite-dimensional Hilbert-valued witnesses**: `SequenceSpace.linWeight`, `SequenceSpace.sqWeight`, `SequenceSpace.constOneWeight`, `SequenceSpace.linWeightInftyWitness`, `SequenceSpace.linWeightOneWitness`, `SequenceSpace.norm_single_linWeight_hilbert`, `SequenceSpace.sqToLinInclusion`, `SequenceSpace.constOneInftyReciprocalWitness`, and `SequenceSpace.not_exists_sqWeight_infty_reciprocalShiftSeq`.

**Sources**: [Maddox 1968](https://doi.org/10.1017/s0305004100042894), *Paranormed sequence spaces generated by infinite matrices*; [Bennett 1996](https://doi.org/10.1090/memo/0576), *Factorizing the classical inequalities*; [Lindenstrauss & Tzafriri 1977](https://doi.org/10.1007/978-3-642-66557-8), *Classical Banach Spaces I*; [García-Cuerva & Rubio de Francia 1985](https://doi.org/10.1016/s0304-0208(08)x7154-3), *Weighted Norm Inequalities and Related Topics*


### Weighted Integer Configuration Spaces and Arzelà–Ascoli Relative Compactness

`PaperLib.Analysis.SequenceSpace.WeightedNatConfig` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SequenceSpace/WeightedNatConfig.lean) · 35 public theorems · 5 definitions · 822 lines

Given an index set `ι` of spatial sites and a strictly positive site weight `w : ι → (0, ∞)`, this module defines `SequenceSpace.WeightedNatConfig w hw`, the metric space of countably-typed nonnegative integer particle configurations `ξ : ι → ℕ → ℕ` satisfying `∑' i, w i * (∑' k, (ξ i k : ℝ)) < ∞`, endowed with the weighted $\ell^1(\iota; \ell^1(\mathbb{N}))$ distance:

1. **Carrier, isometric Banach embedding, and completeness**: `WeightedNatConfig.toWeightedLp` embeds `WeightedNatConfig w hw` isometrically onto the closed integer-coordinate cone inside the Banach space `SequenceSpace.WeightedLp 1 w hw (lp (fun _ : ℕ ↦ ℝ) 1)`, yielding `MetricSpace`, `CompleteSpace`, `AddCommMonoid`, single-particle configurations `WeightedNatConfig.single`, and boundedness/continuity of site and coordinate evaluations.
2. **Separability and Polishness on countable site sets**: when `[Countable ι]`, finite sums of single-particle configurations form a countable dense subset, giving `SeparableSpace`, `SecondCountableTopology`, and `PolishSpace`.
3. **Exact relative-compactness characterization**: on an arbitrary site set `ι`, a subset `K : Set (WeightedNatConfig w hw)` has compact closure if and only if it is weighted-norm bounded, has uniformly small spatial tails outside finite subsets of `ι`, and has sitewise uniformly bounded active type indices.

**Main declarations**

- `SequenceSpace.WeightedNatConfig`, `SequenceSpace.WeightedNatConfig.siteL1`, `SequenceSpace.WeightedNatConfig.toWeightedLp`, `SequenceSpace.WeightedNatConfig.instMetricSpace`, `SequenceSpace.WeightedNatConfig.isometry_toWeightedLp`, `SequenceSpace.WeightedNatConfig.weightNorm`, `SequenceSpace.WeightedNatConfig.dist_eq_tsum`, `SequenceSpace.WeightedNatConfig.instAddCommMonoid`, `SequenceSpace.WeightedNatConfig.single`: weighted integer configuration carrier, isometric embedding, norm/distance formulas, additive monoid, and single-particle configurations.
- `SequenceSpace.WeightedNatConfig.isClosed_range_toWeightedLp`, `SequenceSpace.WeightedNatConfig.isClosedEmbedding_toWeightedLp`, `SequenceSpace.WeightedNatConfig.instCompleteSpace`, `SequenceSpace.WeightedNatConfig.instSeparableSpace`, `SequenceSpace.WeightedNatConfig.instPolishSpace`: closedness in `WeightedLp`, completeness, separability, and Polishness.
- `SequenceSpace.WeightedNatConfig.isCompact_closure_iff`: three-condition characterization of relative compactness in `WeightedNatConfig w hw`.
- `SequenceSpace.WeightedNatConfig.polishSpace_int_quadraticWeight`, `SequenceSpace.WeightedNatConfig.not_isCompact_closure_unitTypeSweep`: concrete Polishness and sharpness examples on `ℤ`.

**Sources**: [Mursaleen & Noman 2011](https://doi.org/10.7153/oam-05-35), *The Hausdorff measure of noncompactness of matrix operators on some BK spaces*; [Amir & Lindenstrauss 1968](https://doi.org/10.2307/1970554), *The Structure of Weakly Compact Sets in Banach Spaces*; [Liggett 1985](https://doi.org/10.1007/978-1-4613-8542-4), *Interacting Particle Systems*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities*


### Bounded Weighted Shifts, Circular Symmetry, and Banach Duals on `ℓ^p`

`PaperLib.Analysis.SequenceSpace.WeightedShift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SequenceSpace/WeightedShift.lean) · 49 public theorems · 9 definitions · 864 lines

Bounded forward (`lpForwardWeightedShiftCLM`), backward (`lpBackwardWeightedShiftCLM`), and bilateral (`lpBilateralWeightedShiftCLM`) weighted shifts on `ℓ^p(ℕ, 𝕜)` and `ℓ^p(ℤ, 𝕜)` (`1 ≤ p`, `[RCLike 𝕜]`), diagonal isometric equivalences (`lpDiagonalLinearIsometryEquiv`), complex circular symmetry of resolvents, and Banach dual conjugation via `lp.dualEquiv`.

**Main declarations**

- `SequenceSpace.lpForwardWeightedShiftCLM`, `SequenceSpace.norm_lpForwardWeightedShiftCLM_pow_eq_iSup`, `SequenceSpace.injective_lpForwardWeightedShiftCLM_iff`, `SequenceSpace.isQuasinilpotent_lpForwardWeightedShiftCLM_of_tendsto_zero`.
- `SequenceSpace.lpBackwardWeightedShiftCLM`, `SequenceSpace.norm_lpBackwardWeightedShiftCLM_pow_eq_iSup`, `SequenceSpace.isQuasinilpotent_lpBackwardWeightedShiftCLM_of_tendsto_zero`.
- `SequenceSpace.lpBilateralWeightedShiftCLM`, `SequenceSpace.norm_lpBilateralWeightedShiftCLM_pow_eq_iSup`, `SequenceSpace.isQuasinilpotent_lpBilateralWeightedShiftCLM_of_tendsto_zero`.
- `SequenceSpace.lpDiagonalLinearIsometryEquiv`, `SequenceSpace.lpForwardWeightedShiftCLM_conj_norm`, `SequenceSpace.lpForwardWeightedShiftCLM_conj_unit`, `SequenceSpace.norm_resolvent_lpForwardWeightedShiftCLM_eq_norm` (and backward/bilateral peers).
- `SequenceSpace.dualEquiv_single_eq_evalCLM`, `SequenceSpace.dualEquiv_precomp_lpBackwardWeightedShiftCLM`, `SequenceSpace.norm_resolvent_precomp_eq`.

**Sources**: [Salas 1995](https://doi.org/10.1090/s0002-9947-1995-1249890-6), *Hypercyclic Weighted Shifts*; [Lambert 1971](https://doi.org/10.2140/pjm.1971.39.717), *Strictly cyclic operator algebras*; [Embry 1973](https://doi.org/10.2140/pjm.1973.45.443), *Strictly cyclic operator algebras on a Banach space*; [Bayart & Matheron 2009](https://doi.org/10.1017/cbo9780511581113), *Dynamics of Linear Operators*; [Conway 1985](https://doi.org/10.1007/978-1-4757-3828-5), *A Course in Functional Analysis*


### Well-Ordered Series Foundations: Hypersequences, Partial Sums, and Convergence

`PaperLib.Analysis.SequenceSpace.WellOrderedSeries.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SequenceSpace/WellOrderedSeries/Basic.lean) · 130 public theorems · 18 definitions · 1,006 lines

Flags: 1 formalization caveat

Foundational theory of transfinite hypersequences, partial sum hypersequences, and well-ordered series $\Sigma a = (a, \sigma a)$ over ordinals in seminormed and normed additive commutative groups.

**Main definitions**

- `PaperLib.Ordinal.IsCountablyInfinite`: countably infinite ordinals ($\omega \le \beta < \omega_1$).
- `PaperLib.Hypersequence`, `PaperLib.Hypersequence.ofFun`, `PaperLib.Hypersequence.restrict`, `PaperLib.Hypersequence.instPartialOrder`, `PaperLib.Hypersequence.extendSucc`: ordinal-indexed hypersequences with restriction partial order and one-step successor extension.
- `PaperLib.HasOrdinalLimit`: limit of a hypersequence at an ordinal $\lambda$.
- `PaperLib.IsPartialSumHypersequence`, `PaperLib.trivialPartialSumHypersequence`, `PaperLib.partialSumDomSet`, `PaperLib.largestPartialSum`: partial sum hypersequences and the largest partial sum hypersequence $\sigma a$.
- `PaperLib.WellOrderedSeries.series`, `PaperLib.WellOrderedSeries.Converges`, `PaperLib.WellOrderedSeries.Diverges`, `PaperLib.WellOrderedSeries.sum`, `PaperLib.WellOrderedSeries.AbsConverges`, `PaperLib.restrictHyperseq`, `PaperLib.WellOrderedSeries.singleZeroHyperseq`: well-ordered series, convergence, divergence, sum, absolute convergence, and initial-segment restrictions.

**Main results**

- `PaperLib.Order.IsSuccLimit.ne_succ`, `PaperLib.Ordinal.eq_zero_or_succ_or_isSuccLimit`, `PaperLib.Ordinal.isCountablyInfinite_iff_card_eq_aleph0`, `PaperLib.Ordinal.IsCountablyInfinite.nonempty_equiv_nat`, `PaperLib.Ordinal.IsCountablyInfinite.of_bijective_nat`.
- `PaperLib.HasOrdinalLimit.pos`, `PaperLib.hasOrdinalLimit_iff_tendsto_atTop`, `PaperLib.HasOrdinalLimit.unique`.
- `PaperLib.IsPartialSumHypersequence.eq_on_inter`, `PaperLib.isGreatest_largestPartialSum`, `PaperLib.largestPartialSum_dom_eq_succ_or_isSuccLimit`.
- `PaperLib.WellOrderedSeries.converges_or_diverges`, `PaperLib.WellOrderedSeries.diverges_iff_not_converges`, `PaperLib.largestPartialSum_restrictHyperseq_eq`, `PaperLib.WellOrderedSeries.converges_restrictHyperseq_iff`, `PaperLib.WellOrderedSeries.converges_succ_iff`, `PaperLib.WellOrderedSeries.converges_of_isSuccLimit_iff`, `PaperLib.WellOrderedSeries.not_converges_const_of_omega0_le`.

**Sources**: [Kadets & Kadets 1996](https://doi.org/10.1007/978-3-0348-9196-7), *Series in Banach Spaces*; [Kadets & Kadets 1991](https://doi.org/10.1090/mmono/086), *Rearrangements of Series in Banach Spaces*; [Diestel 1984](https://doi.org/10.1007/978-1-4612-5200-9), *Sequences and Series in Banach Spaces*; [Cantor 1895](https://doi.org/10.1007/bf02124929), *Beiträge zur Begründung der transfiniten Mengenlehre*; [Cantor 1897](https://doi.org/10.1007/bf01444205), *Beiträge zur Begründung der transfiniten Mengenlehre*; [Bessaga & Pełczyński 1958](https://doi.org/10.4064/sm-17-2-151-164), *On bases and unconditional convergence of series in Banach spaces*


### Well-Ordered Series: Direct Comparison, Unconditional Summability, and $\omega$-Bridge

`PaperLib.Analysis.SequenceSpace.WellOrderedSeries.Comparison` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SequenceSpace/WellOrderedSeries/Comparison.lean) · 77 public theorems · 3 definitions · 968 lines

Monotonicity, bounded-limit convergence, and the direct comparison test for well-ordered series over arbitrary ordinals; canonical unification with Mathlib `Summable`/`tsum`, countable support, and Banach-space convergence of absolutely convergent well-ordered series for all ordinals $\beta : \mathrm{Ordinal}$; and the universe-polymorphic $\beta = \omega$ bridge to sequential series (`PaperLib.HasSeqSum`, `PaperLib.IsSeqSummable`, `PaperLib.seqTsum`, `PaperLib.IsSeqAbsSummable`) with canonical `Set.indicator`, `PaperLib.puncturedSeq`, and `Nat.nth` splitting identities.

**Main definitions**

- `PaperLib.WellOrderedSeries.initialSegmentSumSet`: the set of proper initial-segment sums $\{\sum_{i \in \gamma} u_i : \gamma < \alpha\}$ of a real hypersequence.
- `PaperLib.Ordinal.omegaIioOrderIso`: canonical universe-polymorphic order isomorphism `Set.Iio ω ≃o ℕ`.
- `PaperLib.omegaHyperseq`: lift of a sequence $a : \mathbb{N} \to X$ to a hypersequence $\omega \to X$.

**Main results**

- Direct comparison: `PaperLib.IsPartialSumHypersequence.mono_of_nonneg`, `PaperLib.IsPartialSumHypersequence.nonneg_of_nonneg`, `PaperLib.WellOrderedSeries.sum_nonneg`, `PaperLib.WellOrderedSeries.sum_mono_restrict`, `PaperLib.WellOrderedSeries.sum_norm_nonneg`, `PaperLib.WellOrderedSeries.sum_norm_mono_restrict`, `PaperLib.WellOrderedSeries.converges_and_sum_eq_sSup_of_isSuccLimit_bddAbove`, `PaperLib.WellOrderedSeries.converges_and_sum_le_of_isSuccLimit_bddAbove`, `PaperLib.WellOrderedSeries.Converges.of_nonneg_le`, `PaperLib.WellOrderedSeries.sum_le_of_nonneg_le`, `PaperLib.WellOrderedSeries.AbsConverges.of_norm_le`, `PaperLib.WellOrderedSeries.sum_norm_le_of_norm_le`.
- Unconditional summability & Banach convergence: `PaperLib.WellOrderedSeries.Converges.finset_sum_le_sum`, `PaperLib.WellOrderedSeries.Converges.summable_of_nonneg`, `PaperLib.WellOrderedSeries.Converges.tsum_le_sum_of_nonneg`, `PaperLib.WellOrderedSeries.converges_of_summable_of_nonneg`, `PaperLib.WellOrderedSeries.sum_le_tsum_of_nonneg`, `PaperLib.WellOrderedSeries.converges_iff_summable_of_nonneg`, `PaperLib.WellOrderedSeries.sum_eq_tsum_of_nonneg`, `PaperLib.WellOrderedSeries.absConverges_iff_summable_norm`, `PaperLib.WellOrderedSeries.sum_norm_eq_tsum_norm`, `PaperLib.WellOrderedSeries.Converges.countable_support_of_nonneg`, `PaperLib.WellOrderedSeries.AbsConverges.countable_support`, `PaperLib.WellOrderedSeries.AbsConverges.summable`, `PaperLib.WellOrderedSeries.converges_of_summable`, `PaperLib.WellOrderedSeries.sum_eq_tsum_of_summable`, `PaperLib.WellOrderedSeries.AbsConverges.converges`, `PaperLib.WellOrderedSeries.AbsConverges.sum_eq_tsum`, `PaperLib.WellOrderedSeries.AbsConverges.norm_sum_le`.
- $\omega$-bridge & splitting: `PaperLib.WellOrderedSeries.converges_restrictHyperseq_omegaHyperseq`, `PaperLib.WellOrderedSeries.sum_restrictHyperseq_omegaHyperseq`, `PaperLib.largestPartialSum_omegaHyperseq_dom_eq_omega0_or_succ`, `PaperLib.WellOrderedSeries.hasOrdinalLimit_omegaHyperseq_iff_hasSeqSum`, `PaperLib.WellOrderedSeries.converges_omegaHyperseq_iff`, `PaperLib.WellOrderedSeries.diverges_omegaHyperseq_iff`, `PaperLib.WellOrderedSeries.sum_omegaHyperseq_eq_seqTsum`, `PaperLib.WellOrderedSeries.absConverges_omegaHyperseq_iff`, `PaperLib.WellOrderedSeries.Converges.omegaHyperseq_of_indicator_compl`, `PaperLib.WellOrderedSeries.sum_omegaHyperseq_eq_add_indicator_compl`, `PaperLib.WellOrderedSeries.absConverges_omegaHyperseq_iff_indicator_and_compl`, `PaperLib.WellOrderedSeries.AbsConverges.sum_omegaHyperseq_eq_add_indicator_compl`, `PaperLib.WellOrderedSeries.AbsConverges.sum_omegaHyperseq_eq_puncturedSeq_add`, `PaperLib.WellOrderedSeries.AbsConverges.sum_omegaHyperseq_indicator_eq_natNth`.

**Sources**: [Kadets & Kadets 1996](https://doi.org/10.1007/978-3-0348-9196-7), *Series in Banach Spaces*; [Kadets & Kadets 1991](https://doi.org/10.1090/mmono/086), *Rearrangements of Series in Banach Spaces*; [Megginson 1998](https://doi.org/10.1007/978-1-4612-0603-3), *An Introduction to Banach Space Theory*; [Bessaga & Pełczyński 1958](https://doi.org/10.4064/sm-17-2-151-164), *On bases and unconditional convergence of series in Banach spaces*; [Pettis 1938](https://doi.org/10.1090/s0002-9947-1938-1501970-8), *On Integration in Vector Spaces*; [Elton 1981](https://doi.org/10.1007/bf02761366), *Extremely weakly unconditionally convergent series*


### Sequential Ordered Series, Indicator Splitting, and Rearrangement Basics

`PaperLib.Analysis.SequenceSpace.WellOrderedSeries.OrderedSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SequenceSpace/WellOrderedSeries/OrderedSeries.lean) · 106 public theorems · 9 definitions · 950 lines

Flags: 1 formalization caveat

Sequential ($\mathbb{N}$-ordered) partial sums, convergence, summability, and absolute summability in topological additive monoids and seminormed groups, together with bridges to Mathlib's unconditional `HasSum`/`Summable`/`tsum` API, Banach completeness, canonical `Set.indicator` splittings, punctured-index shifts, iterative minimum removal (`iterRemoveMin`) and `Nat.nth`/ `Nat.count` compression, and invariance under bijective rearrangements of $\mathbb{N}$.

**Main definitions**

- `PaperLib.seqPartialSum`, `PaperLib.HasSeqSum`, `PaperLib.IsSeqSummable`, `PaperLib.seqTsum`, `PaperLib.IsSeqAbsSummable`: sequential partial sums, ordered convergence, sequential summability, sequential sum via `Filter.limUnder`, and sequential absolute summability.
- `PaperLib.puncturedSeq`, `PaperLib.puncturedIndex`, `PaperLib.puncturedEquiv`: sequence and index-shift equivalence obtained by deleting a single index `k₀ : ℕ`.
- `PaperLib.iterRemoveMin`: iterative minimum-removal sequence on `Set ℕ`.

**Main results**

- Unconditional bridges (`PaperLib.HasSum.hasSeqSum`, `PaperLib.Summable.isSeqSummable`, `PaperLib.Summable.seqTsum_eq_tsum`, `PaperLib.HasSeqSum.unique`, `PaperLib.HasSeqSum.seqTsum_eq`, `PaperLib.IsSeqSummable.hasSeqSum_seqTsum`) and linearity rules (`PaperLib.HasSeqSum.*`, `PaperLib.IsSeqSummable.*`, `PaperLib.IsSeqSummable.seqTsum_*` for `0`, `+`, `-`, `c • ·`).
- Non-negative comparison, Banach completeness, and `Set.Ici` tail bounds (`PaperLib.monotone_seqPartialSum_of_nonneg`, `PaperLib.isSeqSummable_iff_summable_of_nonneg`, `PaperLib.isSeqSummable_of_bddAbove_seqPartialSum`, `PaperLib.isSeqAbsSummable_iff_summable_norm`, `PaperLib.IsSeqAbsSummable.of_norm_le`, `PaperLib.IsSeqAbsSummable.summable`, `PaperLib.IsSeqAbsSummable.norm_seqTsum_le`, `PaperLib.tsum_indicator_Ici_eq_tsum_add`, `PaperLib.IsSeqAbsSummable.exists_tsum_norm_Ici_lt`).
- Canonical `Set.indicator` splitting lemmas (`PaperLib.seqPartialSum_indicator_add_compl`, `PaperLib.HasSeqSum.of_indicator_compl`, `PaperLib.IsSeqSummable.of_indicator_compl`, `PaperLib.seqTsum_eq_add_indicator_compl`, `PaperLib.isSeqAbsSummable_iff_indicator_and_compl`, `PaperLib.IsSeqAbsSummable.seqTsum_eq_add_indicator_compl`, `PaperLib.IsSeqAbsSummable.tsum_indicator_norm_le_of_subset`).
- Single-index deletion identities (`PaperLib.hasSeqSum_indicator_singleton`, `PaperLib.seqTsum_indicator_singleton`, `PaperLib.seqTsum_pi_single`, `PaperLib.isSeqAbsSummable_puncturedSeq_iff`, `PaperLib.seqTsum_indicator_compl_singleton`, `PaperLib.seqTsum_eq_seqTsum_puncturedSeq_add`).
- Iterative minimum removal and compression (`PaperLib.Set.Infinite.iterRemoveMin`, `PaperLib.iterRemoveMin_eq_setOf_forall_natNth_lt`, `PaperLib.sInf_iterRemoveMin_eq_natNth`, `PaperLib.eq_sInf_iterRemoveMin_iff`, `PaperLib.natCount_eq_ncard_lt`, `PaperLib.hasSum_indicator_iff_hasSum_natNth`, `PaperLib.tsum_indicator_eq_tsum_natNth`, `PaperLib.IsSeqAbsSummable.comp_natNth`, `PaperLib.seqTsum_indicator_eq_seqTsum_natNth`).
- $\mathbb{N}$-rearrangements (`PaperLib.IsSeqAbsSummable.comp_equiv`, `PaperLib.IsSeqAbsSummable.comp_bijective`, `PaperLib.IsSeqAbsSummable.seqTsum_comp_equiv`, `PaperLib.IsSeqAbsSummable.seqTsum_comp_bijective`, `PaperLib.IsSeqAbsSummable.even`, `PaperLib.IsSeqAbsSummable.odd`, `PaperLib.IsSeqAbsSummable.seqTsum_eq_even_add_odd`) and non-vacuity / conditional-convergence sharpness witnesses.

**Sources**: [Kadets & Kadets 1996](https://doi.org/10.1007/978-3-0348-9196-7), *Series in Banach Spaces*; [Diestel 1984](https://doi.org/10.1007/978-1-4612-5200-9), *Sequences and Series in Banach Spaces*; [Kadets & Kadets 1991](https://doi.org/10.1090/mmono/086), *Rearrangements of Series in Banach Spaces*; [Bessaga & Pełczyński 1958](https://doi.org/10.4064/sm-17-2-151-164), *On bases and unconditional convergence of series in Banach spaces*; [Pettis 1938](https://doi.org/10.1090/s0002-9947-1938-1501970-8), *On Integration in Vector Spaces*; [Elton 1981](https://doi.org/10.1007/bf02761366), *Extremely weakly unconditionally convergent series*


### Well-Ordered Series: Rearrangement Invariance and Dieudonné Equivalence

`PaperLib.Analysis.SequenceSpace.WellOrderedSeries.Rearrangement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SequenceSpace/WellOrderedSeries/Rearrangement.lean) · 56 public theorems · 3 definitions · 729 lines

Universe-polymorphic rearrangement theory for absolutely convergent well-ordered series in normed and complete normed additive commutative groups: invariance under arbitrary ordinal bijections across distinct universes, symmetric $\omega$-reordering theorems to and from $\mathbb{N}$ and $\omega$, Dieudonné's countable-bijection characterization and bijection-independence of sequential sums, canonical universe-polymorphic equivalences for $\omega \cdot 2$ and $\omega^2$, and the conditional-convergence sharpness counterexample on $\omega \cdot 2$.

**Main definitions**

- `PaperLib.Ordinal.omegaMulTwoEquivNat`: canonical universe-polymorphic bijection `Set.Iio (ω * 2) ≃ ℕ` sending $n \mapsto 2n$ and $\omega + n \mapsto 2n + 1$.
- `PaperLib.Ordinal.omegaSqEquivProd`: canonical universe-polymorphic bijection `Set.Iio (ω ^ 2) ≃ ℕ × ℕ` sending $\omega \cdot c + r \mapsto (r, c)$.
- `PaperLib.Ordinal.omegaSqEquivNat`: canonical universe-polymorphic bijection `Set.Iio (ω ^ 2) ≃ ℕ` via `Nat.pairEquiv`.

**Main results**

- General bijection invariance (`α : _root_.Ordinal.{u}`, `β : _root_.Ordinal.{v}`): `PaperLib.WellOrderedSeries.absConverges_comp_equiv_iff`, `PaperLib.WellOrderedSeries.absConverges_comp_bijective_iff`, `PaperLib.WellOrderedSeries.AbsConverges.comp_equiv`, `PaperLib.WellOrderedSeries.AbsConverges.comp_bijective`, `PaperLib.WellOrderedSeries.AbsConverges.sum_norm_comp_equiv_eq`, `PaperLib.WellOrderedSeries.AbsConverges.sum_norm_comp_bijective_eq`, `PaperLib.WellOrderedSeries.AbsConverges.converges_comp_equiv`, `PaperLib.WellOrderedSeries.AbsConverges.converges_comp_bijective`, `PaperLib.WellOrderedSeries.AbsConverges.sum_comp_equiv_eq`, `PaperLib.WellOrderedSeries.AbsConverges.sum_comp_bijective_eq`.
- Reordering to and from $\mathbb{N}$ / $\omega$: `PaperLib.WellOrderedSeries.AbsConverges.comp_bijective_to_nat`, `PaperLib.WellOrderedSeries.AbsConverges.converges_comp_bijective_to_nat`, `PaperLib.WellOrderedSeries.AbsConverges.sum_comp_bijective_to_nat_eq_sum_omegaHyperseq`, `PaperLib.WellOrderedSeries.AbsConverges.sum_comp_bijective_to_nat_eq_seqTsum`, `PaperLib.WellOrderedSeries.AbsConverges.sum_comp_bijective_to_nat_eq_tsum`, `PaperLib.WellOrderedSeries.AbsConverges.sum_norm_comp_bijective_to_nat_eq`, `PaperLib.IsSeqAbsSummable.absConverges_comp_bijective_to_nat`, `PaperLib.IsSeqAbsSummable.sum_comp_bijective_to_nat_eq_seqTsum`, `PaperLib.WellOrderedSeries.AbsConverges.comp_equiv_to_nat`, `PaperLib.WellOrderedSeries.AbsConverges.sum_comp_equiv_to_nat_eq_sum_omegaHyperseq`, `PaperLib.WellOrderedSeries.AbsConverges.comp_bijective_to_omega0`, `PaperLib.WellOrderedSeries.AbsConverges.sum_comp_bijective_to_omega0_eq_sum_omegaHyperseq`, `PaperLib.WellOrderedSeries.AbsConverges.isSeqAbsSummable_comp_bijective_from_nat`, `PaperLib.WellOrderedSeries.AbsConverges.omegaHyperseq_comp_bijective_from_nat`, `PaperLib.WellOrderedSeries.AbsConverges.summable_norm_comp_bijective_from_nat`, `PaperLib.WellOrderedSeries.AbsConverges.sum_norm_omegaHyperseq_comp_bijective_from_nat_eq`, `PaperLib.WellOrderedSeries.AbsConverges.sum_omegaHyperseq_comp_bijective_from_nat_eq`, `PaperLib.WellOrderedSeries.AbsConverges.seqTsum_comp_bijective_from_nat_eq`, `PaperLib.WellOrderedSeries.AbsConverges.tsum_comp_bijective_from_nat_eq`, `PaperLib.WellOrderedSeries.AbsConverges.omegaHyperseq_comp_equiv_from_nat`, `PaperLib.WellOrderedSeries.AbsConverges.sum_omegaHyperseq_comp_equiv_from_nat_eq`, `PaperLib.WellOrderedSeries.AbsConverges.comp_bijective_from_omega0`, `PaperLib.WellOrderedSeries.AbsConverges.sum_comp_bijective_from_omega0_eq`.
- Dieudonné characterization: `PaperLib.isSeqAbsSummable_comp_iff_of_bijective`, `PaperLib.WellOrderedSeries.absConverges_iff_forall_bijective_isSeqAbsSummable`, `PaperLib.WellOrderedSeries.absConverges_iff_exists_bijective_isSeqAbsSummable`, `PaperLib.seqTsum_comp_eq_of_bijective`, `PaperLib.WellOrderedSeries.AbsConverges.sum_eq_seqTsum_comp_bijective`.
- Canonical equivalences ($\omega \cdot 2$, $\omega^2$) and sharpness counterexample: `PaperLib.Ordinal.natCast_lt_omega0_mul_two`, `PaperLib.Ordinal.omega0_add_natCast_lt_omega0_mul_two`, `PaperLib.Ordinal.isCountablyInfinite_omega0_mul_two`, `PaperLib.Ordinal.omega0_le_omega0_sq`, `PaperLib.Ordinal.omega0_mul_add_lt_omega0_sq`, `PaperLib.Ordinal.isCountablyInfinite_omega0_sq`, `PaperLib.WellOrderedSeries.exists_converges_omegaHyperseq_and_diverges_omegaMulTwo`.

**Sources**: [Kadets & Kadets 1991](https://doi.org/10.1090/mmono/086), *Rearrangements of Series in Banach Spaces*; [Kadets & Kadets 1996](https://doi.org/10.1007/978-3-0348-9196-7), *Series in Banach Spaces*; [Diestel 1984](https://doi.org/10.1007/978-1-4612-5200-9), *Sequences and Series in Banach Spaces*; [Bessaga & Pełczyński 1958](https://doi.org/10.4064/sm-17-2-151-164), *On bases and unconditional convergence of series in Banach spaces*; [Elton 1981](https://doi.org/10.1007/bf02761366), *Extremely weakly unconditionally convergent series*; [Cantor 1895](https://doi.org/10.1007/bf02124929), *Beiträge zur Begründung der transfiniten Mengenlehre*


