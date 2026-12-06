# Metric Measure

Area `PaperLib.Analysis.MetricMeasure` of DeepMind's PaperLib: 18 modules, 715 public theorems, 84 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AhlforsRegular` | 73 | Ahlfors–David Regularity, Hausdorff Measure Equivalence, and Dimension Coincidence |
| `AnnularDecay` | 66 | Boundedly Finite Measures, Annular Decay, and Continuous Maximal Operators |
| `ChartEqualPartition` | 23 | Bi-Lipschitz Chart and Symmetric-Sector Equal-Measure Partitions |
| `CurveModulus` | 51 | Curve Modulus, Fuglede's Theorem, and Weak Upper Gradients |
| `DoublingMeasure` | 44 | Globally Doubling Measures, Relative Volume Comparison, and Coifman–Weiss Dimension Theory |
| `DoublingSobolev/StrongSobolev` | 8 | Strong `(1, ν / (ν - 1))` and Saloff-Coste `(2, 2ν / (ν - 2))` Sobolev Inequalities on Balls |
| `DoublingSobolev/WeakSobolev` | 21 | Smooth Truncations, Dyadic Telescoping, and Weak-Type `(1, ν / (ν - 1))` Sobolev Estimates |
| `EqualMeasurePartition` | 25 | Equal-Measure Diameter-Bounded Partitions via Coordinate Box Splitting |
| `EssentialBoundary` | 11 | Quantitative Essential Boundaries, Borel Measurability, and Dyadic Density Jumps |
| `FinitePerimeter` | 40 | Properness of Doubling Spaces and Ambrosio's Metric Sets of Finite Perimeter |
| `HajlaszSobolev` | 64 | Hajłasz Upper Gradients and Hajłasz–Sobolev Spaces |
| `MaximalFunction` | 37 | Hardy–Littlewood Maximal Theory on Doubling Metric Measure Spaces |
| `MoserIteration` | 27 | Abstract $L^{q_0} \to L^\infty$ Moser Iteration on Metric Measure Balls |
| `PathInfimum` | 12 | Path-Infimum Potentials, Upper Gradients, Crossing Bounds, and Semicontinuity |
| `PoincareInequality` | 49 | Metric Poincaré Inequalities, Maximal Oscillation, and Sobolev–Morrey–BMO Embeddings |
| `QuasiMetric` | 100 | Quasi-Metric Spaces, Aoki–Rolewicz Power Metrization, and Spaces of Homogeneous Type |
| `ReverseDoubling` | 22 | Globally Reverse Doubling Measures and Dyadic Scale Integrals |
| `RieszPotential` | 42 | Metric Riesz Potentials and the Ahlfors `Q`-Regular Hardy–Littlewood–Sobolev Theorem |

### Ahlfors–David Regularity, Hausdorff Measure Equivalence, and Dimension Coincidence

`PaperLib.Analysis.MetricMeasure.AhlforsRegular` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MetricMeasure/AhlforsRegular.lean) · 73 public theorems · 8 definitions · 839 lines

This module formalizes upper, lower, and two-sided Ahlfors–David $Q$-regularity (`MeasureTheory.IsUpperAhlforsRegularWith`, `MeasureTheory.IsLowerAhlforsRegularWith`, `MeasureTheory.IsAhlforsRegularWith`, and typeclasses `MeasureTheory.IsUpperAhlforsRegular`, `MeasureTheory.IsLowerAhlforsRegular`, `MeasureTheory.IsAhlforsRegular`) on pseudometric and metric measure spaces, the Frostman measure bridge and bounded-set finiteness, unconditional global volume doubling across bounded and unbounded regimes, sharp two-sided equivalence with $Q$-dimensional Hausdorff measure $\mathcal{H}^Q$, exact coincidence $\dim_{\mathrm{H}}(X) = \dim_{\mathrm{A}}(X) = Q$, and domain-authentic positive and negative witnesses on $\mathbb{R}$.

**Main declarations**

- `MeasureTheory.IsUpperAhlforsRegularWith`, `MeasureTheory.isUpperAhlforsRegularWith_def`, `MeasureTheory.isUpperAhlforsRegularWith_iff`, `MeasureTheory.IsUpperAhlforsRegular`, `MeasureTheory.isUpperAhlforsRegular_iff`, `MeasureTheory.IsUpperAhlforsRegularWith.isUpperAhlforsRegular`, `MeasureTheory.upperAhlforsRegularConstant`, `MeasureTheory.isUpperAhlforsRegularWith_upperAhlforsRegularConstant`: upper Ahlfors $Q$-regular predicate, typeclass, chosen constant, monotonicity, restriction, and scalar scaling.
- `MeasureTheory.IsLowerAhlforsRegularWith`, `MeasureTheory.isLowerAhlforsRegularWith_def`, `MeasureTheory.isLowerAhlforsRegularWith_iff`, `MeasureTheory.IsLowerAhlforsRegular`, `MeasureTheory.isLowerAhlforsRegular_iff`, `MeasureTheory.IsLowerAhlforsRegularWith.isLowerAhlforsRegular`, `MeasureTheory.lowerAhlforsRegularConstant`, `MeasureTheory.isLowerAhlforsRegularWith_lowerAhlforsRegularConstant`: diameter-guarded lower Ahlfors $Q$-regular predicate, typeclass, chosen constant, antitonicity, and scalar scaling.
- `MeasureTheory.IsAhlforsRegularWith`, `MeasureTheory.isAhlforsRegularWith_def`, `MeasureTheory.isAhlforsRegularWith_iff`, `MeasureTheory.IsAhlforsRegular`, `MeasureTheory.isAhlforsRegular_iff`, `MeasureTheory.IsAhlforsRegularWith.isAhlforsRegular`, `MeasureTheory.isAhlforsRegularWith_constants`: two-sided Ahlfors–David $Q$-regular predicate and typeclass.
- `MeasureTheory.IsUpperAhlforsRegularWith.isFrostmanMeasure`, `MeasureTheory.IsUpperAhlforsRegularWith.isFrostmanMeasure_of_ne_top`, `MeasureTheory.IsUpperAhlforsRegularWith.measure_lt_top_of_isBounded`, `MeasureTheory.IsUpperAhlforsRegular.measure_lt_top_of_isBounded`, `MeasureTheory.IsUpperAhlforsRegularWith.isLocallyFiniteMeasure`, `MeasureTheory.IsUpperAhlforsRegular.isLocallyFiniteMeasure`: Frostman bridge, finiteness on bounded sets, and local finiteness.
- `MeasureTheory.IsAhlforsRegularWith.isDoublingMeasureWith`, `MeasureTheory.IsAhlforsRegularWith.isDoublingMeasure`, `MeasureTheory.IsAhlforsRegular.isDoublingMeasure`: unconditional global volume doubling with explicit constant $\max(1, 2^Q C_2 / C_1)$ across bounded, unbounded, and zero-diameter spaces.
- `MeasureTheory.IsUpperAhlforsRegularWith.measure_le_mul_hausdorffMeasure`, `MeasureTheory.IsLowerAhlforsRegularWith.mul_hausdorffMeasure_le_measure`, `MeasureTheory.IsLowerAhlforsRegularWith.mul_hausdorffMeasure_le_measure_of_ediam_pos`, `MeasureTheory.IsAhlforsRegularWith.hausdorffMeasure_bounds`, `MeasureTheory.IsAhlforsRegularWith.hausdorffMeasure_bounds_of_ediam_pos`, `MeasureTheory.IsAhlforsRegularWith.measure_eq_zero_iff_hausdorffMeasure_eq_zero`: sharp upper, lower, and two-sided comparison with $\mathcal{H}^Q$.
- `MeasureTheory.IsAhlforsRegularWith.isAssouadHomogeneous_univ`, `MeasureTheory.IsAhlforsRegularWith.assouadDim_univ_le`, `MeasureTheory.IsAhlforsRegular.assouadDim_univ_le`, `MeasureTheory.IsAhlforsRegular.dimH_univ_eq`, `MeasureTheory.IsAhlforsRegular.assouadDim_univ_eq`, `MeasureTheory.IsAhlforsRegular.dimH_univ_eq_and_assouadDim_univ_eq`: quantitative Assouad homogeneity and exact dimension coincidence $\dim_{\mathrm{H}}(X) = \dim_{\mathrm{A}}(X) = Q$.
- `MeasureTheory.isAhlforsRegularWith_one_volume_real`, `Real.instIsAhlforsRegularOneVolume`, `MeasureTheory.not_isUpperAhlforsRegular_two_volume_real`, `MeasureTheory.not_isLowerAhlforsRegular_two_volume_real`, `MeasureTheory.not_isAhlforsRegular_two_volume_real`, `MeasureTheory.exists_isAhlforsRegular_real`, `MeasureTheory.exists_not_isAhlforsRegular_real`: nontrivial positive and negative witnesses on $\mathbb{R}$.

**Literature-linked results**

- *theorem, exact match* — Metric doubling implication, Hausdorff dimension coincidence, and mutual equivalence of Ahlfors Q-regularity with H^Q. (73 declarations; David & Semmes 1993; Heinonen, Koskela, Shanmugalingam & Tyson 2015; Björn & Björn 2011)

**Sources**: [Heinonen 2001](https://doi.org/10.1007/978-1-4613-0131-8), *Lectures on Analysis on Metric Spaces*; [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [David & Semmes 1993](https://doi.org/10.1090/surv/038), *Analysis of and on Uniformly Rectifiable Sets*; [Heinonen, Koskela, Shanmugalingam & Tyson 2015](https://doi.org/10.1017/cbo9781316135914), *Sobolev Spaces on Metric Measure Spaces*; [Björn & Björn 2011](https://doi.org/10.4171/099), *Nonlinear Potential Theory on Metric Spaces*


### Boundedly Finite Measures, Annular Decay, and Continuous Maximal Operators

`PaperLib.Analysis.MetricMeasure.AnnularDecay` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MetricMeasure/AnnularDecay.lean) · 66 public theorems · 6 definitions · 889 lines

Flags: 1 formalization caveat

This module formalizes measures finite on bounded sets (`MeasureTheory.IsFiniteMeasureOnBounded`), Buckley's $\delta$-annular decay (`MeasureTheory.HasAnnularDecayWith`, `MeasureTheory.HasAnnularDecay`), and Górka's continuity theorem showing `MeasureTheory.maximalBCF` maps `X →ᵇ E` $1$-Lipschitzly into `X →ᵇ ℝ` without doubling or properness assumptions.

**Main declarations**

- `MeasureTheory.IsFiniteMeasureOnBounded`, `MeasureTheory.measure_lt_top_of_isBounded`, `MeasureTheory.measure_ball_lt_top_of_bounded`, `MeasureTheory.measure_ball_ne_top_of_bounded`, `MeasureTheory.measure_closedBall_lt_top_of_bounded`, `MeasureTheory.measure_ball_pos_of_openPos`, `MeasureTheory.measureReal_ball_pos`, `MeasureTheory.separableSpace_of_isOpenPosMeasure`, `MeasureTheory.integrableOn_boundedContinuous_ball`, `MeasureTheory.integrableOn_norm_boundedContinuous_ball`: boundedly finite measures and ball API.
- `MeasureTheory.HasAnnularDecayWith`, `MeasureTheory.HasAnnularDecay`, `MeasureTheory.annularDecayConst`, `MeasureTheory.hasAnnularDecayWith_annularDecayConst`, `MeasureTheory.one_le_annularDecayConst`, `MeasureTheory.hasAnnularDecayWith_iff_measureReal`, `MeasureTheory.HasAnnularDecayWith.measureReal_ball_add_diff_le`, `MeasureTheory.HasAnnularDecayWith.mono_const`, `MeasureTheory.HasAnnularDecayWith.of_exponent_le`, `MeasureTheory.HasAnnularDecay.of_exponent_le`, `MeasureTheory.measure_sphere_eq_zero_of_hasAnnularDecay`: Buckley's $\delta$-annular decay API.
- `MeasureTheory.realMaximalFunction`, `MeasureTheory.nonempty_image_setAverage_abs_ball`, `MeasureTheory.bddAbove_image_setAverage_abs_ball`, `MeasureTheory.realMaximalFunction_eq_sSup_setAverage_abs`, `MeasureTheory.realMaximalFunction_eq_sSup_setAverage_norm`, `MeasureTheory.setAverage_norm_ball_le_realMaximalFunction`, `MeasureTheory.exists_pos_realMaximalFunction_le_setAverage_add`, `MeasureTheory.norm_apply_le_realMaximalFunction`, `MeasureTheory.realMaximalFunction_add_le`, `MeasureTheory.abs_realMaximalFunction_sub_le`, `MeasureTheory.abs_realMaximalFunction_sub_le_norm`, `MeasureTheory.realMaximalFunction_smul`, `MeasureTheory.continuous_realMaximalFunction_of_hasAnnularDecay`, `MeasureTheory.maximalBCF`, `MeasureTheory.lipschitzWith_maximalBCF`: real maximal calculus and Górka's continuity theorem.
- `MeasureTheory.hasAnnularDecayWith_one_volume_real`, `MeasureTheory.hasAnnularDecay_volume_real`, `MeasureTheory.instHasAnnularDecayOneVolumeReal`, `MeasureTheory.continuous_realMaximalFunction_volume_real`, `MeasureTheory.not_hasAnnularDecay_dirac_add_dirac_real`: positive and negative witnesses on `ℝ`.

**Literature-linked results**

- *theorem, close match* — Zero measure of metric spheres under annular decay and full continuity of centered/uncentered maximal functions. (66 declarations; Björn, Björn & Lehrbäck 2016; Aldaz, Colzani & Pérez Lázaro 2010; Coifman & Weiss 1977)

**Sources**: [Heinonen 2001](https://doi.org/10.1007/978-1-4613-0131-8), *Lectures on Analysis on Metric Spaces*; [Heinonen, Koskela, Shanmugalingam & Tyson 2015](https://doi.org/10.1017/cbo9781316135914), *Sobolev Spaces on Metric Measure Spaces*; [Björn, Björn & Lehrbäck 2016](https://doi.org/10.1007/s13348-016-0178-y), *The annular decay property and capacity estimates for thin annuli*; [Aldaz, Colzani & Pérez Lázaro 2010](https://doi.org/10.1007/s12220-010-9190-8), *Optimal Bounds on the Modulus of Continuity of the Uncentered Hardy–Littlewood Maximal Function*; [Coifman & Weiss 1977](https://doi.org/10.1090/s0002-9904-1977-14325-5), *Extensions of Hardy spaces and their use in analysis*


### Bi-Lipschitz Chart and Symmetric-Sector Equal-Measure Partitions

`PaperLib.Analysis.MetricMeasure.ChartEqualPartition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MetricMeasure/ChartEqualPartition.lean) · 23 public theorems · 8 definitions · 1,152 lines

This module provides general metric-measure infrastructure for constructing diameter-bounded equal-measure partitions via bi-Lipschitz charts from the unit cube `[-1, 1]^D`.

**Main declarations**

- `MetricMeasure.closedBall_bounds_of_zonal_integral`, `MetricMeasure.real_closedBall_of_zonal_integral`, `MetricMeasure.volume_unitCube_abs_eq_one_eq_zero`, `MetricMeasure.hasBoxVolumeBounds_of_zonal_ball_bounds`: transfer of two-sided zonal integral formulas to Ahlfors-type closed-ball bounds and `MetricMeasure.HasBoxVolumeBounds` via `D`-dimensional Hausdorff measure.
- `MetricMeasure.measurable_ite_of_continuousOn_isOpen`, `MetricMeasure.sector_partition_of_coords`, `MetricMeasure.exists_equalMeasure_partition_of_charts`, `MetricMeasure.exists_equalMeasure_partition_of_symm_chart`: gluing of coordinate-sector box partitions sharing a common top corner into global equal-measure `N`-partitions of diameter `O(N ^ (-1 / D))`, including symmetric chart transport.
- `MetricMeasure.cubeToKVec`, `MetricMeasure.KVecToCube`, `MetricMeasure.KVecToCube_cubeToKVec`, `MetricMeasure.cubeToKVec_KVecToCube`, `MetricMeasure.dist_cubeToKVec_le`, `MetricMeasure.dist_KVecToCube_le`, `MetricMeasure.swapMatrix`: explicit bi-Lipschitz homeomorphisms between `[-1, 1]^(β * n)` and closed unit polydiscs in `Fin n → K`, perturbation bounds, and coordinate swap matrices.

**Literature-linked results**

- *theorem, exact match* — Gigante-Leopardi bi-Lipschitz chart and symmetric-sector equal-measure diameter-bounded partition constructions. (23 declarations; Gigante & Leopardi 2016; Feige & Schechtman 2002)

**Sources**: [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Heinonen 2001](https://doi.org/10.1007/978-1-4613-0131-8), *Lectures on Analysis on Metric Spaces*; [Gigante & Leopardi 2016](https://doi.org/10.1007/s00454-016-9834-y), *Diameter Bounded Equal Measure Partitions of Ahlfors Regular Metric Measure Spaces*; [Feige & Schechtman 2002](https://doi.org/10.1002/rsa.10036), *On the optimality of the random hyperplane rounding technique for MAX CUT*


### Curve Modulus, Fuglede's Theorem, and Weak Upper Gradients

`PaperLib.Analysis.MetricMeasure.CurveModulus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MetricMeasure/CurveModulus.lean) · 51 public theorems · 4 definitions · 939 lines

This module develops the variational `p`-modulus `MeasureTheory.curveModulus` of curve families `Γ : Set (ℝ → X)` parameterized on `(0, 1]` in an extended pseudometric measure space, proves its outer-measure properties and Fuglede's `Lᵖ` characterizations of `p`-exceptional curve families, and introduces `p`-weak upper gradients `MeasureTheory.IsWeakUpperGradient` bridging `TauCeti.metricDerivative` and `TauCeti.IsStrongUpperGradient`.

**Main declarations**

- `MeasureTheory.IsAdmissibleModulusDensity`: measurability and unit lower line-integral bound `1 ≤ ∫⁻ t in Set.Ioc 0 1, ρ (γ t) * TauCeti.metricDerivative γ t` along every curve `γ ∈ Γ`.
- `MeasureTheory.curveModulus`: the `p`-modulus `Mod_p(Γ) = ⨅ ρ, ∫⁻ x, ρ x ^ p ∂μ` over measurable densities admissible for `Γ`.
- `MeasureTheory.curveModulus_mono`, `MeasureTheory.curveModulus_le_of_minorized`, `MeasureTheory.lintegral_metricDerivative_affineSubcurve_le`, `MeasureTheory.curveModulus_le_of_affineSubcurve`, `MeasureTheory.curveModulus_iUnion_le`, `MeasureTheory.curveModulusOuterMeasure`: monotonicity, curve-shortening and affine-subcurve minorization, countable subadditivity, and the bundled `OuterMeasure (ℝ → X)` for `1 ≤ p`.
- `MeasureTheory.curveModulus_eq_zero_iff`: Fuglede's characterization of `p`-exceptional curve families (`1 ≤ p`) via a measurable `Lᵖ(μ)` density `g` with infinite line integral along every curve in `Γ`.
- `MeasureTheory.curveModulus_pos_lintegral_indicator_eq_zero`: curves spending positive arc length inside a measurable `μ`-null set have `p`-modulus zero.
- `MeasureTheory.curveModulus_not_tendsto_lintegral_eq_zero`: Fuglede's summable `Lᵖ` convergence lemma showing line integrals along curves tend to `0` outside a `p`-exceptional family whenever `∑' k, (∫⁻ x, h k x ^ p ∂μ) ^ (1 / p) < ⊤`.
- `MeasureTheory.IsWeakUpperGradient`: `g : X → ℝ≥0∞` is a `p`-weak upper gradient of `u : X → ℝ` with respect to `μ` if the family of absolutely continuous curves on `[0, 1]` violating `edist (u (γ 0)) (u (γ 1)) ≤ ∫⁻ t in Set.Ioc 0 1, g (γ t) * TauCeti.metricDerivative γ t` has `p`-modulus zero.
- `TauCeti.IsStrongUpperGradient.isWeakUpperGradient`, `LocallyLipschitz.isWeakUpperGradient_descendingSlope`, `MeasureTheory.isWeakUpperGradient_const`, `MeasureTheory.IsWeakUpperGradient.mono`, `MeasureTheory.IsWeakUpperGradient.const_smul`, `MeasureTheory.IsWeakUpperGradient.add`, `MeasureTheory.IsWeakUpperGradient.congr_ae`: bridge from strong upper gradients and descending slopes, vector-lattice calculus, and `μ`-almost-everywhere invariance of weak upper gradients on Borel spaces.
- `MeasureTheory.curveModulus_singleton_const`, `MeasureTheory.curveModulus_singleton_id_real`, `MeasureTheory.isWeakUpperGradient_id_one_real`, `MeasureTheory.not_isWeakUpperGradient_id_zero_real`: exact modulus evaluations for constant curves and the unit segment on `ℝ`, together with nontrivial positive and negative witnesses for `IsWeakUpperGradient`.

**Literature-linked results**

- *theorem, exact match* — Outer measure axioms for curve p-modulus and Fuglede's theorem connecting a.e. exceptional curve families to weak upper gradients. (51 declarations; Fuglede 1957; Shanmugalingam 2000; Heinonen & Koskela 1998)

**Sources**: [Heinonen, Koskela, Shanmugalingam & Tyson 2015](https://doi.org/10.1017/cbo9781316135914), *Sobolev Spaces on Metric Measure Spaces*; [Björn & Björn 2011](https://doi.org/10.4171/099), *Nonlinear Potential Theory on Metric Spaces*; [Fuglede 1957](https://doi.org/10.1007/bf02404474), *Extremal length and functional completion*; [Shanmugalingam 2000](https://doi.org/10.4171/rmi/275), *Newtonian spaces: An extension of Sobolev spaces to metric measure spaces*; [Heinonen & Koskela 1998](https://doi.org/10.1007/bf02392747), *Quasiconformal maps in metric spaces with controlled geometry*


### Globally Doubling Measures, Relative Volume Comparison, and Coifman–Weiss Dimension Theory

`PaperLib.Analysis.MetricMeasure.DoublingMeasure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MetricMeasure/DoublingMeasure.lean) · 44 public theorems · 3 definitions · 911 lines

This module formalizes globally doubling measures (`MeasureTheory.IsDoublingMeasureWith` and `MeasureTheory.IsDoublingMeasure`) on pseudometric spaces, open-versus-closed ball volume comparisons, quantitative relative ball-volume comparison across centers and scales, the universal inequality $\dim_{\mathrm{H}}(A) \le \dim_{\mathrm{A}}(A)$ between Hausdorff and Assouad dimensions, the Coifman–Weiss metric doubling and Assouad–Hausdorff dimension theorem for doubling measures, reverse volume doubling on connected spaces, and nontrivial positive and negative witnesses on $\mathbb{R}$.

**Main declarations**

- `MeasureTheory.IsDoublingMeasureWith`, `MeasureTheory.isDoublingMeasureWith_def`, `MeasureTheory.isDoublingMeasureWith_iff`, `MeasureTheory.IsDoublingMeasure`, `MeasureTheory.isDoublingMeasure_iff`, `MeasureTheory.IsDoublingMeasureWith.isDoublingMeasure`, `MeasureTheory.doublingMeasureConstant`, `MeasureTheory.isDoublingMeasureWith_doublingMeasureConstant`: global closed-ball doubling predicate, typeclass, and chosen doubling constant.
- `MeasureTheory.IsDoublingMeasureWith.mono`, `MeasureTheory.isDoublingMeasureWith_zero`, `MeasureTheory.instIsDoublingMeasureZero`, `MeasureTheory.IsDoublingMeasureWith.smul`, `MeasureTheory.IsDoublingMeasure.smul`, `MeasureTheory.IsDoublingMeasureWith.measure_closedBall_two_pow_mul_le`: monotonicity, zero and scalar stability, and $k$-fold dyadic closed-ball scaling.
- `MeasureTheory.IsDoublingMeasureWith.measure_closedBall_le_mul_ball`, `MeasureTheory.IsDoublingMeasureWith.measure_ball_two_mul_le`, `MeasureTheory.IsDoublingMeasureWith.measure_closedBall_four_mul_le_ball`, `MeasureTheory.isDoublingMeasureWith_of_ball_two_mul_le`, `MeasureTheory.instIsUnifLocDoublingMeasureOfIsDoublingMeasure`: closed-to-open and open-ball doubling equivalence, and bridge to `IsUnifLocDoublingMeasure`.
- `MeasureTheory.IsDoublingMeasureWith.pos_of_exists_closedBall_pos`, `MeasureTheory.IsDoublingMeasureWith.one_le_of_exists_closedBall_pos_ne_top`, `MeasureTheory.IsDoublingMeasureWith.measure_ball_pos`, `MeasureTheory.IsDoublingMeasureWith.measure_closedBall_pos`, `MeasureTheory.IsDoublingMeasureWith.isOpenPosMeasure_of_exists_closedBall_pos`, `TauCeti.MetricMeasureSpace.isOpenPosMeasure_reference_of_isDoublingMeasure`, `TauCeti.MetricMeasureSpace.support_eq_univ_of_isDoublingMeasure`: full-support / open-positivity dichotomy and bridge to `TauCeti.MetricMeasureSpace`.
- `MeasureTheory.IsDoublingMeasureWith.measure_closedBall_le_mul_rpow`, `MeasureTheory.IsDoublingMeasureWith.measure_closedBall_le_mul_two_mul_rpow`, `MeasureTheory.IsDoublingMeasureWith.measure_closedBall_le_mul_rpow_log`: quantitative relative ball-volume comparison across centers and scales.
- `Metric.dimH_le_assouadDim`, `Metric.assouadDim_image_separationQuotient_mk`, `Metric.dimH_image_separationQuotient_mk_le_assouadDim`, `MeasureTheory.IsDoublingMeasureWith.isAssouadHomogeneous_univ`, `MeasureTheory.IsDoublingMeasureWith.isDoubling`, `MeasureTheory.IsDoublingMeasureWith.assouadDim_univ_le`, `MeasureTheory.IsDoublingMeasureWith.assouadDim_univ_le_log`, `MeasureTheory.IsDoublingMeasureWith.dimH_univ_le`, `MeasureTheory.IsDoublingMeasureWith.dimH_univ_le_log`, `MeasureTheory.IsDoublingMeasureWith.dimH_separationQuotient_univ_le`, `MeasureTheory.IsDoublingMeasureWith.dimH_separationQuotient_univ_le_log`: universal Hausdorff–Assouad inequality and Coifman–Weiss metric doubling and dimension bounds (on metric spaces and via `SeparationQuotient` on general pseudometric spaces).
- `MeasureTheory.IsDoublingMeasureWith.mul_measure_closedBall_le_diff_of_compl_nonempty`, `MeasureTheory.IsDoublingMeasureWith.one_add_inv_pow_mul_closedBall_le_of_compl_nonempty`, `MeasureTheory.IsDoublingMeasureWith.mul_measure_closedBall_le_diff_of_lt_ediam`, `MeasureTheory.IsDoublingMeasureWith.one_add_inv_pow_mul_closedBall_le_of_lt_ediam`: annular and ball reverse doubling on connected pseudometric spaces.
- `MeasureTheory.isDoublingMeasureWith_two_volume_real`, `Real.instIsDoublingMeasureVolume`, `MeasureTheory.not_isDoublingMeasureWith_dirac_real`, `MeasureTheory.not_isDoublingMeasure_dirac_real`, `MeasureTheory.exists_isDoublingMeasure_real`, `MeasureTheory.exists_not_isDoublingMeasure_real`: nontrivial positive and negative witnesses on $\mathbb{R}$.

**Literature-linked results**

- *theorem, exact match* — Dyadic scale growth, relative ball-volume comparison (r / R)^s, open-positive support, and separable space consequences. (44 declarations; Coifman & Weiss 1977; Vol'berg & Konyagin 1988; Lott & Villani 2009)

**Sources**: [Heinonen 2001](https://doi.org/10.1007/978-1-4613-0131-8), *Lectures on Analysis on Metric Spaces*; [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Coifman & Weiss 1977](https://doi.org/10.1090/s0002-9904-1977-14325-5), *Extensions of Hardy spaces and their use in analysis*; [Vol'berg & Konyagin 1988](https://doi.org/10.1070/im1988v030n03abeh001034), *On Measures with the Doubling Condition*; [Lott & Villani 2009](https://doi.org/10.4007/annals.2009.169.903), *Ricci curvature for metric-measure spaces via optimal transport*


### Strong `(1, ν / (ν - 1))` and Saloff-Coste `(2, 2ν / (ν - 2))` Sobolev Inequalities on Balls

`PaperLib.Analysis.MetricMeasure.DoublingSobolev.StrongSobolev` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MetricMeasure/DoublingSobolev/StrongSobolev.lean) · 8 public theorems · 4 definitions · 1,318 lines

Flags: 1 formalization caveat

This module builds on `PaperLib.Analysis.MetricMeasure.DoublingSobolev.WeakSobolev` to establish the strong `(1, ν / (ν - 1))` Sobolev inequality via Maz'ya dyadic truncations, the local Saloff-Coste `(2, 2ν / (ν - 2))` Sobolev inequality via smooth power substitutions and height cutoffs, and a concrete non-vacuity witness on `(ℝ, volume)`.

**Main declarations**

- `MeasureTheory.strongSobolevOneConst`, `MeasureTheory.strongSobolevOneConst_def`, `MeasureTheory.strongSobolevOneConst_pos`, `MeasureTheory.strong_sobolev_one_of_doubling_poincare`: strong `(1, ν / (ν - 1))` Sobolev inequality on `Metric.ball z R` via Maz'ya dyadic truncation.
- `MeasureTheory.saloffCosteSobolevConst`, `MeasureTheory.saloffCosteSobolevConst_def`, `MeasureTheory.saloffCosteSobolevConst_pos`, `MeasureTheory.saloffCoste_sobolev_ball_of_doubling_poincare`, `MeasureTheory.exists_saloffCoste_sobolev_ball_const`: strong `(2, 2ν / (ν - 2))` Saloff-Coste Sobolev inequality on `Metric.ball z R` with a uniform constant independent of `X, μ, z, R, f, g`.
- `MeasureTheory.exists_saloffCoste_sobolev_witness_real`: concrete non-vacuity witness on `(ℝ, volume)` showing all hypotheses hold simultaneously with strictly positive `L^q` average.

**Literature-linked results**

- *theorem, exact match* — Strong L^1 and Saloff-Coste L^2 ball Sobolev inequalities on doubling metric measure spaces supporting a 1-Poincaré inequality. (8 declarations; Hajłasz & Koskela 2000; Maheux & Saloff-Coste 1995; Sturm 2006)

**Sources**: [Saloff-Coste 2001](https://doi.org/10.1017/cbo9780511549762), *Aspects of Sobolev-Type Inequalities*; [Heinonen, Koskela, Shanmugalingam & Tyson 2015](https://doi.org/10.1017/cbo9781316135914), *Sobolev Spaces on Metric Measure Spaces*; [Hajłasz & Koskela 2000](https://doi.org/10.1090/memo/0688), *Sobolev met Poincaré*; [Maheux & Saloff-Coste 1995](https://doi.org/10.1007/bf01461013), *Analyse sur les boules d'un opérateur sous-elliptique*; [Sturm 2006](https://doi.org/10.1007/s11511-006-0003-7), *On the geometry of metric measure spaces. II*


### Smooth Truncations, Dyadic Telescoping, and Weak-Type `(1, ν / (ν - 1))` Sobolev Estimates

`PaperLib.Analysis.MetricMeasure.DoublingSobolev.WeakSobolev` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MetricMeasure/DoublingSobolev/WeakSobolev.lean) · 21 public theorems · 4 definitions · 1,111 lines

Flags: 1 formalization caveat

This module develops smooth dyadic truncations, smooth height cutoffs, smooth positive-part power substitutions, dyadic telescoping oscillation bounds, and the weak-type `(1, ν / (ν - 1))` Sobolev estimate on a ball `Metric.ball z R` of a metric measure space `(X, d, μ)` satisfying local volume doubling, a relative volume lower bound of homogeneous dimension `ν > 2`, and a local weak `(1, 1)`-Poincaré inequality.

**Main declarations**

- `MeasureTheory.exists_smooth_truncation`: smooth dyadic truncation `T : ℝ → ℝ` on `[a, b]` with `0 ≤ deriv T t ≤ 4` and `deriv T` supported in `(a, b)`.
- `MeasureTheory.smoothCutoff`, `MeasureTheory.smoothCutoff_contDiff`, `MeasureTheory.deriv_smoothCutoff_bounds`, `MeasureTheory.smoothCutoff_le_self`, `MeasureTheory.smoothCutoff_le_two_mul`: smooth `C^1` monotone height cutoff `ψ_M` with `0 ≤ deriv (smoothCutoff M) t ≤ 1`.
- `MeasureTheory.hasDerivAt_posPart_rpow`, `MeasureTheory.contDiff_posPart_rpow`: `C^1` regularity and derivative formula for `t ↦ (max t 0) ^ s` (`2 < s`).
- `MeasureTheory.abs_setAverage_sub_const_le`, `MeasureTheory.integrableOn_of_le_const`, `MeasureTheory.integrable_of_integrableOn_ball_supp`: reusable set-average and integrability helpers on balls.
- `MeasureTheory.abs_sub_average_le_riesz_sum`: dyadic telescoping oscillation bound by an extended-real dyadic Riesz sum under local doubling and `(1, 1)`-Poincaré.
- `MeasureTheory.measure_real_oscillation_gt_le`: large-threshold oscillation measure bound via Hedberg scale-splitting and Vitali `5r`-covering.
- `MeasureTheory.weakSobolevOneConst`, `MeasureTheory.weakSobolevOneConst_def`, `MeasureTheory.weakSobolevOneConst_pos`, `MeasureTheory.weak_sobolev_one_of_doubling_poincare`: weak-type `(1, ν / (ν - 1))` estimate on `Metric.ball z R`.

**Literature-linked results**

- *theorem, close match* — Weak-type (1, nu / (nu - 1)) ball Sobolev estimates deduced from doubling volume growth and ball Poincaré inequalities. (21 declarations; Hajłasz & Koskela 2000; Maheux & Saloff-Coste 1995)

**Sources**: [Saloff-Coste 2001](https://doi.org/10.1017/cbo9780511549762), *Aspects of Sobolev-Type Inequalities*; [Björn & Björn 2011](https://doi.org/10.4171/099), *Nonlinear Potential Theory on Metric Spaces*; [Hajłasz & Koskela 2000](https://doi.org/10.1090/memo/0688), *Sobolev met Poincaré*; [Maheux & Saloff-Coste 1995](https://doi.org/10.1007/bf01461013), *Analyse sur les boules d'un opérateur sous-elliptique*


### Equal-Measure Diameter-Bounded Partitions via Coordinate Box Splitting

`PaperLib.Analysis.MetricMeasure.EqualMeasurePartition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MetricMeasure/EqualMeasurePartition.lean) · 25 public theorems · 5 definitions · 1,236 lines

Flags: 1 formalization caveat

This module constructs equal-measure, diameter-bounded Borel partitions of metric measure spaces covered by bi-Lipschitz coordinate charts from the unit cube `[-1, 1]^D`.

**Main declarations**

- `MetricMeasure.unitCube`, `MetricMeasure.coordBox`, `MetricMeasure.diam_coordBox_le`, `MetricMeasure.diam_unitCube_le`: closed unit cube `[-1, 1]^D`, coordinate boxes `∏ i, [a i, b i]`, measurability, compactness, and sup-metric diameter bounds.
- `MetricMeasure.HasBoxVolumeBounds`, `MetricMeasure.HasBoxVolumeBounds.measure_unitCube_lt_top`, `MetricMeasure.measureReal_slab_le_of_upper`, `MetricMeasure.measure_hyperplane_eq_zero_of_upper`, `MetricMeasure.continuous_measureReal_cut_of_upper`: two-sided comparability with Lebesgue box volume, slab estimates, hyperplane nullity, and Lipschitz continuity of 1D cuts.
- `MetricMeasure.boxSplitConst`, `MetricMeasure.boxSplitConst_pos`, `MetricMeasure.exists_boxPartition_of_weights`: explicit splitting constant and balanced recursive longest-side box splitting placing the final piece in a sub-box at the top corner.
- `MetricMeasure.sliceUnionIntoEqualParts_of_sum`, `MetricMeasure.sliceUnionIntoEqualParts`: slicing a finite disjoint union of charted sets into equal-measure pieces by one-dimensional intermediate-value cuts.

**Literature-linked results**

- *theorem, exact match* — Existence of diameter-bounded equal-measure finite partitions via iterative coordinate box splitting (Gigante-Leopardi). (25 declarations; Gigante & Leopardi 2016; Feige & Schechtman 2002)

**Sources**: [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Gigante & Leopardi 2016](https://doi.org/10.1007/s00454-016-9834-y), *Diameter Bounded Equal Measure Partitions of Ahlfors Regular Metric Measure Spaces*; [Feige & Schechtman 2002](https://doi.org/10.1002/rsa.10036), *On the optimality of the random hyperplane rounding technique for MAX CUT*


### Quantitative Essential Boundaries, Borel Measurability, and Dyadic Density Jumps

`PaperLib.Analysis.MetricMeasure.EssentialBoundary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MetricMeasure/EssentialBoundary.lean) · 11 public theorems · 1 definitions · 330 lines

This module formalizes quantitative essential boundaries `∂^*_η E` on pseudometric measure spaces, their agreement with `TauCeti.essentialBoundary` at `η = 0`, upper semicontinuity and right-continuity of closed-ball intersection measures, Borel measurability of `∂^*_η E` and `TauCeti.essentialBoundary E`, and the doubling dyadic density-jump lemma.

**Main declarations**

- `MeasureTheory.quantEssentialBoundary`, `MeasureTheory.quantEssentialBoundary_def`, `MeasureTheory.mem_quantEssentialBoundary_iff`, `MeasureTheory.quantEssentialBoundary_anti`, `MeasureTheory.quantEssentialBoundary_compl`, `MeasureTheory.quantEssentialBoundary_congr_ae`, `MeasureTheory.quantEssentialBoundary_zero_eq_essentialBoundary`.
- `MeasureTheory.upperSemicontinuous_measure_inter_closedBall`, `MeasureTheory.tendsto_measure_inter_closedBall_nhdsGT`, `MeasureTheory.measurableSet_quantEssentialBoundary`, `MeasureTheory.measurableSet_essentialBoundary`.
- `MeasureTheory.IsDoublingMeasureWith.exists_balanced_closedBall_of_mem_quantEssentialBoundary`.

**Literature-linked results**

- *theorem, exact match* — Upper semicontinuity of ball density, Borel measurability of essential boundaries, and balanced dyadic density-jump balls. (11 declarations; Ambrosio 2002; Miranda 2003)

**Sources**: [Ambrosio, Fusco & Pallara 2000](https://doi.org/10.1093/oso/9780198502456.001.0001), *Functions of Bounded Variation and Free Discontinuity Problems*; [Evans & Gariepy 2015](https://doi.org/10.1201/b18333), *Measure Theory and Fine Properties of Functions, Revised Edition*; [Ambrosio 2002](https://doi.org/10.1023/a:1016548402502), *Fine Properties of Sets of Finite Perimeter in Doubling Metric Measure Spaces*; [Miranda 2003](https://doi.org/10.1016/s0021-7824(03)00036-9), *Functions of bounded variation on “good” metric spaces*


### Properness of Doubling Spaces and Ambrosio's Metric Sets of Finite Perimeter

`PaperLib.Analysis.MetricMeasure.FinitePerimeter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MetricMeasure/FinitePerimeter.lean) · 40 public theorems · 3 definitions · 971 lines

This module formalizes properness of complete globally doubling metric measure spaces, localized strong upper gradients `PaperLib.MeasureTheory.IsStrongUpperGradientOn`, Ambrosio's localized metric perimeter relaxation `PaperLib.MeasureTheory.metricPerimeter` and finite metric perimeter predicate `PaperLib.MeasureTheory.HasMetricFinitePerimeter`, basic monotonicity, complement, almost-everywhere, locality, and disjoint open additivity laws, together with quantitative and localized witnesses on `(ℝ, volume)`.

**Main declarations**

- `MeasureTheory.IsDoublingMeasureWith.properSpace`, `MeasureTheory.IsDoublingMeasureWith.isCompact_closedBall`: properness and compactness of closed balls in complete locally finite open-positive globally doubling pseudometric measure spaces.
- `PaperLib.MeasureTheory.IsStrongUpperGradientOn`, `PaperLib.MeasureTheory.isStrongUpperGradientOn_def`, `PaperLib.MeasureTheory.isStrongUpperGradientOn_iff`, `PaperLib.MeasureTheory.IsStrongUpperGradientOn.le_add_lintegral`, `PaperLib.MeasureTheory.IsStrongUpperGradientOn.mono`, `PaperLib.MeasureTheory.IsStrongUpperGradientOn.mono_set`, `PaperLib.MeasureTheory.IsStrongUpperGradientOn.congr`, `PaperLib.MeasureTheory.IsStrongUpperGradientOn.edist_le_lintegral`, `PaperLib.MeasureTheory.isStrongUpperGradientOn_const`, `PaperLib.MeasureTheory.IsStrongUpperGradientOn.one_sub`, `PaperLib.MeasureTheory.isStrongUpperGradientOn_of_lipschitzOnWith`, `PaperLib.MeasureTheory.isStrongUpperGradientOn_union_of_isOpen`: localized strong upper gradients and their basic calculus.
- `PaperLib.MeasureTheory.metricPerimeter`, `PaperLib.MeasureTheory.metricPerimeter_def`, `PaperLib.MeasureTheory.HasMetricFinitePerimeter`, `PaperLib.MeasureTheory.hasMetricFinitePerimeter_iff`, `PaperLib.MeasureTheory.metricPerimeter_le_liminf`, `PaperLib.MeasureTheory.le_metricPerimeter_iff`, `PaperLib.MeasureTheory.exists_seq_of_metricPerimeter_lt`: Ambrosio's localized metric perimeter and extremal approximating sequences.
- `PaperLib.MeasureTheory.metricPerimeter_mono`, `PaperLib.MeasureTheory.metricPerimeter_empty`, `PaperLib.MeasureTheory.metricPerimeter_univ`, `PaperLib.MeasureTheory.metricPerimeter_compl`, `PaperLib.MeasureTheory.metricPerimeter_congr_ae_restrict`, `PaperLib.MeasureTheory.metricPerimeter_congr_ae`, `PaperLib.MeasureTheory.metricPerimeter_congr_inter`, `PaperLib.MeasureTheory.metricPerimeter_inter_self`, `PaperLib.MeasureTheory.metricPerimeter_eq_zero_of_disjoint`, `PaperLib.MeasureTheory.metricPerimeter_eq_zero_of_subset`, `PaperLib.MeasureTheory.hasMetricFinitePerimeter_empty`, `PaperLib.MeasureTheory.hasMetricFinitePerimeter_univ`, `PaperLib.MeasureTheory.hasMetricFinitePerimeter_compl`, `PaperLib.MeasureTheory.hasMetricFinitePerimeter_congr_ae`: monotonicity, trivial sets, complement invariance, almost-everywhere congruence, and locality.
- `PaperLib.MeasureTheory.metricPerimeter_union_le_of_isOpen`, `PaperLib.MeasureTheory.le_metricPerimeter_union`, `PaperLib.MeasureTheory.metricPerimeter_union_of_isOpen`: subadditivity, superadditivity, and finite additivity on disjoint open regions.
- `PaperLib.MeasureTheory.metricPerimeter_Ioi_volume_real_le_one`, `PaperLib.MeasureTheory.hasMetricFinitePerimeter_Ioi_volume_real`, `PaperLib.MeasureTheory.metricPerimeter_iUnion_even_Icc_volume_real`, `PaperLib.MeasureTheory.not_hasMetricFinitePerimeter_iUnion_even_Icc_volume_real`, `PaperLib.MeasureTheory.metricPerimeter_Ioo_union_Ioo_volume_real`: quantitative and localized witnesses on `(ℝ, volume)`.

**Literature-linked results**

- *theorem, exact match* — Properness of complete doubling spaces, localized strong upper gradients, monotonicity, complement symmetry, locality, finite additivity on disjoint open regions, and witnesses on (ℝ, volume). (40 declarations; Ambrosio 2002; Miranda 2003)

**Sources**: [Ambrosio, Fusco & Pallara 2000](https://doi.org/10.1093/oso/9780198502456.001.0001), *Functions of Bounded Variation and Free Discontinuity Problems*; [Ziemer 1989](https://doi.org/10.1007/978-1-4612-1015-3), *Weakly Differentiable Functions*; [Ambrosio 2002](https://doi.org/10.1023/a:1016548402502), *Fine Properties of Sets of Finite Perimeter in Doubling Metric Measure Spaces*; [Miranda 2003](https://doi.org/10.1016/s0021-7824(03)00036-9), *Functions of bounded variation on “good” metric spaces*


### Hajłasz Upper Gradients and Hajłasz–Sobolev Spaces

`PaperLib.Analysis.MetricMeasure.HajlaszSobolev` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MetricMeasure/HajlaszSobolev.lean) · 64 public theorems · 5 definitions · 909 lines

Let `(X, d, μ)` be an extended pseudometric (or pseudometric) measure space. Following Hajłasz (1996), `g : X → ℝ≥0∞` is a **Hajłasz upper gradient** (`MeasureTheory.IsHajlaszGradient`) of `u : X → Y` if outside a `μ`-null set `N ⊆ X` every pair of points satisfies `edist (u x) (u y) ≤ edist x y * (g x + g y)`. For an extended pseudometric target `Y` and `p ∈ [0, ∞]`, `MeasureTheory.hajlaszSeminorm` is the infimum of `eLpNorm g p μ` over `μ`-almost everywhere measurable Hajłasz gradients of `u`; for a seminormed target `E`, `MeasureTheory.MemHajlaszSobolev` defines membership in $M^{1,p}(X, \mu; E)$ with inhomogeneous norm `MeasureTheory.hajlaszNorm`. Unlike curve-based Newtonian spaces, this formulation needs neither curves nor doubling, is stable under sequential almost everywhere limits, enjoys vector-space, Lipschitz, lattice, and bounded Leibniz closure, and yields a universal $(1, p)$-Poincaré inequality on balls.

**Main declarations**

- `MeasureTheory.IsHajlaszGradient`, `MeasureTheory.isHajlaszGradient_ofReal_iff`: two-point Hajłasz upper gradient predicate on extended pseudometric targets and real-normed version.
- `MeasureTheory.hajlaszSeminorm`, `MeasureTheory.hajlaszNorm`, `MeasureTheory.MemHajlaszSobolev`, `MeasureTheory.memHajlaszSobolev_iff_hajlaszSeminorm_lt_top`, `MeasureTheory.memHajlaszSobolev_iff_hajlaszNorm_lt_top`: homogeneous seminorm on extended pseudometric targets and inhomogeneous $M^{1,p}(X, \mu; E)$ space.
- `LipschitzWith.isHajlaszGradient`, `LipschitzWith.hajlaszSeminorm_le`, `LipschitzWith.comp_isHajlaszGradient`, `LipschitzWith.comp_hajlaszSeminorm_le`: Lipschitz bounds.
- `MeasureTheory.IsHajlaszGradient.congr_ae`, `MeasureTheory.hajlaszSeminorm_congr_ae`, `MeasureTheory.hajlaszNorm_congr_ae`, `MeasureTheory.MemHajlaszSobolev.congr_ae`, `MeasureTheory.isHajlaszGradient_limsup_of_ae_tendsto`, `MeasureTheory.isHajlaszGradient_of_ae_tendsto`: a.e. congruence and sequential limit stability.
- `MeasureTheory.IsHajlaszGradient.neg`, `MeasureTheory.IsHajlaszGradient.add`, `MeasureTheory.IsHajlaszGradient.const_smul`, `MeasureTheory.hajlaszSeminorm_add_le`, `MeasureTheory.hajlaszNorm_add_le`, `MeasureTheory.hajlaszNorm_const_smul`, `MeasureTheory.MemHajlaszSobolev.add`, `MeasureTheory.MemHajlaszSobolev.const_smul`, `MeasureTheory.IsHajlaszGradient.sup`, `MeasureTheory.IsHajlaszGradient.inf`, `MeasureTheory.IsHajlaszGradient.abs`, `MeasureTheory.MemHajlaszSobolev.sup`, `MeasureTheory.MemHajlaszSobolev.inf`, `MeasureTheory.MemHajlaszSobolev.abs`, `MeasureTheory.IsHajlaszGradient.mul`, `MeasureTheory.MemHajlaszSobolev.mul_of_memLp_top`: vector-space, lattice, and bounded Leibniz calculus.
- `MeasureTheory.IsHajlaszGradient.setLAverage_enorm_sub_setAverage_ball_le`, `MeasureTheory.IsHajlaszGradient.setLAverage_enorm_sub_setAverage_ball_le_rpow`: universal $(1, 1)$ and $(1, p)$ Hajłasz–Poincaré inequalities on balls.
- `MeasureTheory.not_isHajlaszGradient_id_zero_real`, `MeasureTheory.tentReal`, `MeasureTheory.memHajlaszSobolev_tentReal`, `MeasureTheory.not_memHajlaszSobolev_indicator_Icc_zero_one`: witnesses on `(ℝ, volume)`.

**Literature-linked results**

- *theorem, exact match* — Completeness, lattice and cutoff properties, Lipschitz invariance, and universal ball Poincaré inequality for Hajłasz-Sobolev spaces. (64 declarations; Hajłasz 1996; Hajłasz & Koskela 2000)

**Sources**: [Heinonen, Koskela, Shanmugalingam & Tyson 2015](https://doi.org/10.1017/cbo9781316135914), *Sobolev Spaces on Metric Measure Spaces*; [Heinonen 2001](https://doi.org/10.1007/978-1-4613-0131-8), *Lectures on Analysis on Metric Spaces*; [Hajłasz 1996](https://doi.org/10.1007/bf00275475), *Sobolev spaces on an arbitrary metric space*; [Hajłasz & Koskela 2000](https://doi.org/10.1090/memo/0688), *Sobolev met Poincaré*


### Hardy–Littlewood Maximal Theory on Doubling Metric Measure Spaces

`PaperLib.Analysis.MetricMeasure.MaximalFunction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MetricMeasure/MaximalFunction.lean) · 37 public theorems · 0 definitions · 787 lines

This module extends `TauCeti.maximalFunction` and `TauCeti.uncenteredMaximalFunction` to general pseudometric spaces and globally doubling metric measure spaces (`MeasureTheory.IsDoublingMeasureWith` and `MeasureTheory.IsDoublingMeasure`). We establish the rational-radius reduction of the centered maximal operator, measurability under $s$-finite measures on second-countable opens-measurable spaces and without $s$-finiteness under globally doubling measures on separable opens-measurable spaces, sublinearity and $L^\infty$ endpoint bounds for the uncentered maximal operator, pointwise $C^3$-comparability between centered and uncentered maximal operators, the weak-type $(1, 1)$ Hardy–Littlewood maximal inequalities via bounded-radius Vitali $4r$-covering and monotone exhaustion, and the Marcinkiewicz strong-type $(p, p)$ integral, `eLpNorm`, and `MemLp` bounds for $1 < p \le \infty$.

**Main declarations**

- `TauCeti.maximalFunction_eq_iSup_rat`, `TauCeti.measurable_maximalFunction_of_sFinite`, `TauCeti.aemeasurable_maximalFunction_of_sFinite`: rational-radius supremum formula on arbitrary pseudometric measure spaces and measurability of `TauCeti.maximalFunction` for $s$-finite measures on second-countable opens-measurable spaces.
- `TauCeti.uncenteredMaximalFunction_mono_ae`, `TauCeti.uncenteredMaximalFunction_congr_ae`, `TauCeti.uncenteredMaximalFunction_enorm`, `TauCeti.uncenteredMaximalFunction_le_eLpNormEssSup`, `TauCeti.uncenteredMaximalFunction_const_smul`, `TauCeti.uncenteredMaximalFunction_zero`, `TauCeti.uncenteredMaximalFunction_add_le`: sublinearity, almost-everywhere invariance, and pointwise $L^\infty$ endpoint bound for `TauCeti.uncenteredMaximalFunction`.
- `MeasureTheory.IsDoublingMeasureWith.uncenteredMaximalFunction_le`, `MeasureTheory.IsDoublingMeasureWith.measurable_maximalFunction`, `MeasureTheory.IsDoublingMeasureWith.aemeasurable_maximalFunction`: pointwise comparability `M_μ^u f(x) ≤ C ^ 3 * M_μ f(x)` without local finiteness and $s$-finiteness-free measurability of `TauCeti.maximalFunction` on separable opens-measurable doubling spaces.
- `MeasureTheory.IsDoublingMeasureWith.mul_measure_lt_maximalFunction_le`, `MeasureTheory.IsDoublingMeasureWith.measure_lt_maximalFunction_le`, `MeasureTheory.IsDoublingMeasureWith.mul_measure_lt_uncenteredMaximalFunction_le`, `MeasureTheory.IsDoublingMeasureWith.measure_lt_uncenteredMaximalFunction_le`, `MeasureTheory.IsDoublingMeasureWith.ae_uncenteredMaximalFunction_lt_top`, `MeasureTheory.IsDoublingMeasureWith.ae_maximalFunction_lt_top`, `MeasureTheory.ae_uncenteredMaximalFunction_lt_top_of_isDoublingMeasure`, `MeasureTheory.ae_maximalFunction_lt_top_of_isDoublingMeasure`: weak-type $(1, 1)$ maximal inequalities and almost-everywhere finiteness on separable opens-measurable doubling spaces.
- `TauCeti.eLpNorm_uncenteredMaximalFunction_top_le`, `TauCeti.eLpNorm_maximalFunction_le_eLpNorm_uncenteredMaximalFunction`, `TauCeti.eLpNorm_maximalFunction_top_le`, `MeasureTheory.IsDoublingMeasureWith.eLpNorm_maximalFunction_le_eLpNorm_uncenteredMaximalFunction` and `MeasureTheory.IsDoublingMeasureWith.eLpNorm_maximalFunction_top_le`: `eLpNorm` monotonicity and $L^\infty$ seminorm endpoints on opens-measurable $s$-finite and doubling spaces.
- `MeasureTheory.IsDoublingMeasureWith.lintegral_rpow_uncenteredMaximalFunction_ennreal_le`, `MeasureTheory.IsDoublingMeasureWith.lintegral_rpow_uncenteredMaximalFunction_le`, `MeasureTheory.IsDoublingMeasureWith.lintegral_rpow_maximalFunction_le_of_opensMeasurable`, `MeasureTheory.IsDoublingMeasureWith.lintegral_rpow_maximalFunction_ennreal_le`, `MeasureTheory.IsDoublingMeasureWith.lintegral_rpow_maximalFunction_le`: strong-type $(p, p)$ lower Lebesgue integral inequalities for $1 < p < \infty$ on separable opens-measurable doubling spaces.
- `MeasureTheory.IsDoublingMeasureWith.eLpNorm_uncenteredMaximalFunction_le`, `MeasureTheory.IsDoublingMeasureWith.eLpNorm_uncenteredMaximalFunction_le_of_one_lt`, `MeasureTheory.IsDoublingMeasureWith.eLpNorm_maximalFunction_le`, `MeasureTheory.IsDoublingMeasureWith.eLpNorm_maximalFunction_le_of_one_lt`, `MeasureTheory.MemLp.uncenteredMaximalFunction`, `MeasureTheory.MemLp.maximalFunction`: strong-type $(p, p)$ `eLpNorm` bounds and `MemLp` preservation for $1 < p \le \infty$ on separable opens-measurable doubling spaces.

**Literature-linked results**

- *theorem, exact match* — Measurability, weak-type (1,1), L^p strong-type boundedness, and centered/uncentered comparison on doubling spaces. (37 declarations; Heinonen 2001; Coifman & Weiss 1977; Aldaz, Colzani & Pérez Lázaro 2010)

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Stein 1993](https://doi.org/10.1515/9781400883929), *Harmonic Analysis (PMS-43)*; [Heinonen 2001](https://doi.org/10.1007/978-1-4613-0131-8), *Lectures on Analysis on Metric Spaces*; [Coifman & Weiss 1977](https://doi.org/10.1090/s0002-9904-1977-14325-5), *Extensions of Hardy spaces and their use in analysis*; [Aldaz, Colzani & Pérez Lázaro 2010](https://doi.org/10.1007/s12220-010-9190-8), *Optimal Bounds on the Modulus of Continuity of the Uncentered Hardy–Littlewood Maximal Function*


### Abstract $L^{q_0} \to L^\infty$ Moser Iteration on Metric Measure Balls

`PaperLib.Analysis.MetricMeasure.MoserIteration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MetricMeasure/MoserIteration.lean) · 27 public theorems · 3 definitions · 1,454 lines

Flags: 1 formalization caveat

This module develops abstract $L^{q_0} \to L^\infty$ Moser iteration on balls `Metric.ball z R` of a Borel metric measure space `(X, d, μ)` of homogeneous dimension `ν > 2`, building on the local Saloff-Coste `(2, 2ν / (ν - 2))` Sobolev inequality `MeasureTheory.saloffCoste_sobolev_ball_of_doubling_poincare`.

**Main declarations**

- `MeasureTheory.moserExponentSeq`, `MeasureTheory.moserExponentSeq_def`, `MeasureTheory.moserExponentSeq_zero`, `MeasureTheory.moserExponentSeq_succ`, `MeasureTheory.moserExponentSeq_pos`: geometric Moser exponent sequence `q₀ * χ ^ k` and its summability API (`MeasureTheory.summable_inv_moserExponentSeq`, `MeasureTheory.tsum_inv_moserExponentSeq`, `MeasureTheory.summable_nat_div_pow`, `MeasureTheory.summable_log_one_add_div_moserExponentSeq`).
- `MeasureTheory.moserRadiusSeq`, `MeasureTheory.moserRadiusSeq_def`, `MeasureTheory.moserRadiusSeq_zero`, `MeasureTheory.moserRadiusSeq_succ`, `MeasureTheory.moserRadiusSeq_sub_succ`, `MeasureTheory.moserRadiusSeq_mem_Icc`, `MeasureTheory.moserRadiusSeq_strictAnti`: nested dyadic ball radius sequence `R / 2 + R / 2 ^ (k + 1)` shrinking from `R` to `R / 2`.
- `MeasureTheory.moserIterationConst`, `MeasureTheory.moserIterationConst_def`, `MeasureTheory.moserIterationConst_pos`: explicit positive constant bounding the infinite Moser product via the convergent series `∑' k, k / χ ^ k` and `∑' k, log (1 + β_k) / β_k`.
- `MeasureTheory.continuous_cutoff_mul_rpow_of_tsupport`: continuity helper for localized powers `η * u ^ p` from `ContinuousOn u (Metric.ball z R)` and `tsupport η ⊆ Metric.ball z R`.
- `MeasureTheory.moser_iteration_step`: single-step reverse Hölder / Sobolev gain from `Metric.ball z (moserRadiusSeq R k)` to `Metric.ball z (moserRadiusSeq R (k + 1))` using a cutoff `η` and gradient proxy `g` satisfying a Caccioppoli estimate.
- `MeasureTheory.moser_sup_le_lavg`: full $L^{q_0} \to L^\infty$ Moser iteration bound on `Metric.ball z (R / 2)` with the scale-invariant `(1 + A * R ^ 2) ^ (ν / (2 * q₀))` factor.
- `MeasureTheory.exists_moser_sup_le_lavg_witness_real`: concrete `[Nontrivial]` non-vacuity witness on `(ℝ, volume)` with `u = const 1` and `ν = 3`.

**Literature-linked results**

- *theorem, exact match* — Abstract Moser iteration convergence from reverse Hölder-Sobolev Caccioppoli inequalities to local L^inf sup-bounds on metric balls. (27 declarations; Björn & Marola 2006; Maheux & Saloff-Coste 1995)

**Sources**: [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Saloff-Coste 2001](https://doi.org/10.1017/cbo9780511549762), *Aspects of Sobolev-Type Inequalities*; [Björn & Marola 2006](https://doi.org/10.1007/s00229-006-0040-8), *Moser iteration for (quasi)minimizers on metric spaces*; [Maheux & Saloff-Coste 1995](https://doi.org/10.1007/bf01461013), *Analyse sur les boules d'un opérateur sous-elliptique*


### Path-Infimum Potentials, Upper Gradients, Crossing Bounds, and Semicontinuity

`PaperLib.Analysis.MetricMeasure.PathInfimum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MetricMeasure/PathInfimum.lean) · 12 public theorems · 1 definitions · 754 lines

This module formalizes truncated path-infimum potentials `pathInfimum A g` associated to a base set `A` and extended-nonnegative weight `g` on a pseudometric space, establishes that `g` is a strong upper gradient of `pathInfimum A g`, proves annulus-crossing and ball-doubling weighted line-integral lower bounds along absolutely continuous curves, and proves Arzelà–Ascoli lower semicontinuity and Borel measurability of `pathInfimum K g` for compact `K` on proper spaces.

**Main declarations**

- `MeasureTheory.pathInfimum`, `MeasureTheory.pathInfimum_def`, `MeasureTheory.ofReal_pathInfimum`, `MeasureTheory.pathInfimum_nonneg`, `MeasureTheory.pathInfimum_le_one`, `MeasureTheory.pathInfimum_eq_zero_of_mem`, `MeasureTheory.ofReal_pathInfimum_le_lintegral`, `MeasureTheory.pathInfimum_eq_one_of_forall_one_le`.
- `MeasureTheory.isStrongUpperGradient_pathInfimum`.
- `MeasureTheory.one_le_lintegral_indicator_annulus_of_cross`, `MeasureTheory.one_le_lintegral_indicator_ball_two_mul_of_cross`.
- `MeasureTheory.lowerSemicontinuous_pathInfimum`, `MeasureTheory.measurable_pathInfimum`.

**Literature-linked results**

- *theorem, exact match* — Lower semicontinuity, strong upper-gradient property, and annular crossing bounds for path-infimum potentials. (12 declarations; Cheeger 1999; Shanmugalingam 2000; Keith 2003)

**Sources**: [Heinonen, Koskela, Shanmugalingam & Tyson 2015](https://doi.org/10.1017/cbo9781316135914), *Sobolev Spaces on Metric Measure Spaces*; [Björn & Björn 2011](https://doi.org/10.4171/099), *Nonlinear Potential Theory on Metric Spaces*; [Cheeger 1999](https://doi.org/10.1007/s000390050094), *Differentiability of Lipschitz Functions on Metric Measure Spaces*; [Shanmugalingam 2000](https://doi.org/10.4171/rmi/275), *Newtonian spaces: An extension of Sobolev spaces to metric measure spaces*; [Keith 2003](https://doi.org/10.1007/s00209-003-0542-y), *Modulus and the Poincaré inequality on metric measure spaces*


### Metric Poincaré Inequalities, Maximal Oscillation, and Sobolev–Morrey–BMO Embeddings

`PaperLib.Analysis.MetricMeasure.PoincareInequality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MetricMeasure/PoincareInequality.lean) · 49 public theorems · 6 definitions · 965 lines

Flags: 1 formalization caveat

This module formalizes ball `(q, p)`-Poincaré pairs and spaces supporting a `(q, p)`-Poincaré inequality, proves exponent monotonicity with the `(ℝ, vol)` witness and `{0, 1} ⊆ ℝ` counterexample, establishes the Hajłasz–Koskela oscillation and $M^{1,p}$ Sobolev embedding on globally doubling spaces, and proves the critical $\mathrm{BMO}$ and supercritical Morrey–Hölder embeddings.

**Main declarations**

- `MeasureTheory.SatisfiesBallPoincareWith`, `MeasureTheory.SupportsPoincareInequalityWith`, `MeasureTheory.SupportsPoincareInequality`.
- `MeasureTheory.SatisfiesBallPoincareWith.mono`, `Real.instSupportsPoincareInequalityOneOneVolume`, `MeasureTheory.not_supportsPoincareInequalityWith_count_zero_one`.
- `MeasureTheory.IsOpenBallLebesguePoint`, `MeasureTheory.isOpenBallLebesguePoint_id_real`, `MeasureTheory.not_isOpenBallLebesguePoint_singleton_indicator_real`, `MeasureTheory.exists_isOpenBallLebesguePoint_and_not_real`, `MeasureTheory.hajlaszKoskelaConst`, `MeasureTheory.IsDoublingMeasureWith.enorm_sub_le_maximalFunction`, `MeasureTheory.IsDoublingMeasureWith.memHajlaszSobolev_of_satisfiesBallPoincareWith`.
- `MeasureTheory.bmoSeminorm_le_eLpNorm_of_satisfiesBallPoincareWith`, `MeasureTheory.memBMO_of_satisfiesBallPoincareWith`, `MeasureTheory.morreyHolderConst`, `MeasureTheory.IsDoublingMeasureWith.norm_sub_le_of_satisfiesBallPoincareWith`, `MeasureTheory.IsDoublingMeasureWith.holderWith_of_continuous`.

**Literature-linked results**

- *theorem, exact match* — Maximal oscillation chaining bounds, a.e. Lebesgue differentiation, BMO bounds, and Morrey-Hölder continuity above homogeneous dimension. (49 declarations; Hajłasz & Koskela 2000; Heinonen & Koskela 1998; Keith & Zhong 2008; Heinonen, Koskela, Shanmugalingam & Tyson 2015)

**Sources**: [Saloff-Coste 2001](https://doi.org/10.1017/cbo9780511549762), *Aspects of Sobolev-Type Inequalities*; [Björn & Björn 2011](https://doi.org/10.4171/099), *Nonlinear Potential Theory on Metric Spaces*; [Hajłasz & Koskela 2000](https://doi.org/10.1090/memo/0688), *Sobolev met Poincaré*; [Heinonen & Koskela 1998](https://doi.org/10.1007/bf02392747), *Quasiconformal maps in metric spaces with controlled geometry*; [Keith & Zhong 2008](https://doi.org/10.4007/annals.2008.167.575), *The Poincaré inequality is an open ended condition*; [Heinonen, Koskela, Shanmugalingam & Tyson 2015](https://doi.org/10.1017/cbo9781316135914), *Sobolev Spaces on Metric Measure Spaces*


### Quasi-Metric Spaces, Aoki–Rolewicz Power Metrization, and Spaces of Homogeneous Type

`PaperLib.Analysis.MetricMeasure.QuasiMetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MetricMeasure/QuasiMetric.lean) · 100 public theorems · 14 definitions · 1,376 lines

Flags: 1 formalization caveat

General theory of $\kappa$-quasi-metrics, open quasi-balls, topology-compatible metrics, distance-Lipschitz maps, quasi-metric doubling measures and their minimal doubling constant, Coifman–Weiss spaces of homogeneous type, the unconditional Aoki–Rolewicz–Macías–Segovia power-metrization theorem (abstract, topology-compatible, and left-invariant group forms), power-equivalence and bi-Lipschitz transfer, and nontrivial witnesses on $\mathbb{R}$.

**Main declarations**

- `MeasureTheory.QuasiMetric.IsQuasiMetric`, `MeasureTheory.QuasiMetric.qball`, `MeasureTheory.QuasiMetric.qballFamily`, `MeasureTheory.QuasiMetric.qball_mulLeft`, `MeasureTheory.QuasiMetric.qball_addLeft`, `Metric.IsCompatibleMetric`, `MeasureTheory.QuasiMetric.IsDistLipschitzWith`: quasi-metrics, quasi-balls, compatible metrics, and distance-Lipschitz maps.
- `MeasureTheory.QuasiMetric.IsDoublingMeasure`, `MeasureTheory.QuasiMetric.doublingOrder`, `MeasureTheory.QuasiMetric.minDoublingConst`, `MeasureTheory.QuasiMetric.isDoublingMeasure_minDoublingConst`, `MeasureTheory.QuasiMetric.IsDoublingMeasure.measure_qball_mul_le_of_one_le`, `MeasureTheory.QuasiMetric.IsHomogeneousSpace`, `MeasureTheory.QuasiMetric.separableSpace_of_isHomogeneousSpace`: quasi-metric doubling measures, scaling formula $(D)$, spaces of homogeneous type, separability, and two-way bridge to `MeasureTheory.IsDoublingMeasureWith`.
- `MeasureTheory.QuasiMetric.exists_rpow_equiv_metric_of_isQuasiMetric`, `MeasureTheory.QuasiMetric.exists_rpow_equiv_isCompatibleMetric_of_isQuasiMetric`, `MeasureTheory.QuasiMetric.exists_rpow_equiv_mulLeft_isCompatibleMetric_of_isQuasiMetric`, `MeasureTheory.QuasiMetric.isDoublingMeasure_of_rpow_equiv`, `MeasureTheory.QuasiMetric.isHomogeneousSpace_of_rpow_equiv`, `MeasureTheory.QuasiMetric.exists_rpow_equiv_isHomogeneousSpace`, `MeasureTheory.QuasiMetric.exists_rpow_equiv_mulLeft_isHomogeneousSpace`, `MeasureTheory.QuasiMetric.isDoublingMeasure_of_biLipschitz`, `MeasureTheory.QuasiMetric.isHomogeneousSpace_of_biLipschitz`: Aoki–Rolewicz power metrization and power-equivalence / bi-Lipschitz transfer.
- `MeasureTheory.QuasiMetric.isDoublingMeasure_real`, `MeasureTheory.QuasiMetric.minDoublingConst_real`, `MeasureTheory.QuasiMetric.isHomogeneousSpace_real`, `MeasureTheory.QuasiMetric.not_exists_isDoublingMeasure_of_bdd_of_measure_univ_eq_top`, `MeasureTheory.QuasiMetric.not_exists_isDoublingMeasure_min_abs_sub_one_real`: positive and negative witnesses on $\mathbb{R}$.

**Literature-linked results**

- *theorem, exact match* — Macías-Segovia / Paluszyński-Stempak power metrization theorem producing equivalent genuine metrics d ^ p and homogeneous-space separability. (100 declarations; Macías & Segovia 1979; Paluszyński & Stempak 2009; Schroeder 2006; Coifman & Weiss 1977)

**Sources**: [Stein 1993](https://doi.org/10.1515/9781400883929), *Harmonic Analysis (PMS-43)*; [Alvarado & Mitrea 2015](https://doi.org/10.1007/978-3-319-18132-5), *Hardy Spaces on Ahlfors-Regular Quasi Metric Spaces*; [Coifman & Weiss 1977](https://doi.org/10.1090/s0002-9904-1977-14325-5), *Extensions of Hardy spaces and their use in analysis*; [Macías & Segovia 1979](https://doi.org/10.1016/0001-8708(79)90012-4), *Lipschitz functions on spaces of homogeneous type*; [Wilson 1931](https://doi.org/10.2307/2371174), *On Quasi-Metric Spaces*; [Paluszyński & Stempak 2009](https://doi.org/10.1090/s0002-9939-09-10058-8), *On quasi-metric and metric spaces*; [Schroeder 2006](https://doi.org/10.1090/s1088-4173-06-00155-x), *Quasi-metric and metric spaces*


### Globally Reverse Doubling Measures and Dyadic Scale Integrals

`PaperLib.Analysis.MetricMeasure.ReverseDoubling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MetricMeasure/ReverseDoubling.lean) · 22 public theorems · 3 definitions · 675 lines

This module formalizes globally reverse doubling measures on pseudometric spaces (`MeasureTheory.IsReverseDoublingMeasureWith` and `MeasureTheory.IsReverseDoublingMeasure`), iterated reverse doubling volume bounds across scales below the diameter, annular volume lower bounds and atomlessness, open-ball iterated doubling lower bounds across centers, the dyadic scale-invariant integral equivalence for doubling measures, and concrete positive and negative witnesses on $\mathbb{R}$.

**Main declarations**

- `MeasureTheory.IsReverseDoublingMeasureWith`, `MeasureTheory.isReverseDoublingMeasureWith_def`, `MeasureTheory.isReverseDoublingMeasureWith_iff`, `MeasureTheory.IsReverseDoublingMeasure`, `MeasureTheory.isReverseDoublingMeasure_iff`, `MeasureTheory.reverseDoublingMeasureConstant`, `MeasureTheory.isReverseDoublingMeasureWith_reverseDoublingMeasureConstant`: global open-ball reverse doubling predicate, typeclass, and chosen constant.
- `MeasureTheory.IsReverseDoublingMeasureWith.measure_ball_le_pow`, `MeasureTheory.IsReverseDoublingMeasureWith.exists_iterated_bound`, `MeasureTheory.IsReverseDoublingMeasureWith.measure_annulus_ge`, `MeasureTheory.IsReverseDoublingMeasureWith.measure_singleton_eq_zero`: dyadic iteration, quantitative reverse doubling across scales, annular lower bounds, and atomlessness.
- `MeasureTheory.IsDoublingMeasureWith.exists_iterated_ball_lower_bound`, `MeasureTheory.IsDoublingMeasureWith.integral_rpow_ball_div_le`, `MeasureTheory.IsDoublingMeasureWith.integral_rpow_ball_div_ge`: open-ball quantitative doubling across centers and scales, and dyadic scale-interval integral bounds.
- `MeasureTheory.isReverseDoublingMeasureWith_half_volume_real`, `MeasureTheory.instIsReverseDoublingMeasureVolumeReal`, `MeasureTheory.not_isReverseDoublingMeasure_dirac_real`, `MeasureTheory.exists_isReverseDoublingMeasure_real`, `MeasureTheory.exists_not_isReverseDoublingMeasure_real`: positive and negative witnesses on $\mathbb{R}$.

**Literature-linked results**

- *theorem, exact match* — Power decay across scales, positivity of lower exponent, and dyadic scale-integral convergence under reverse doubling. (22 declarations; Coifman & Weiss 1977; Heinonen, Koskela, Shanmugalingam & Tyson 2015; Vol'berg & Konyagin 1988)

**Sources**: [Heinonen 2001](https://doi.org/10.1007/978-1-4613-0131-8), *Lectures on Analysis on Metric Spaces*; [Björn & Björn 2011](https://doi.org/10.4171/099), *Nonlinear Potential Theory on Metric Spaces*; [Coifman & Weiss 1977](https://doi.org/10.1090/s0002-9904-1977-14325-5), *Extensions of Hardy spaces and their use in analysis*; [Heinonen, Koskela, Shanmugalingam & Tyson 2015](https://doi.org/10.1017/cbo9781316135914), *Sobolev Spaces on Metric Measure Spaces*; [Vol'berg & Konyagin 1988](https://doi.org/10.1070/im1988v030n03abeh001034), *On Measures with the Doubling Condition*


### Metric Riesz Potentials and the Ahlfors `Q`-Regular Hardy–Littlewood–Sobolev Theorem

`PaperLib.Analysis.MetricMeasure.RieszPotential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MetricMeasure/RieszPotential.lean) · 42 public theorems · 6 definitions · 1,168 lines

Flags: 3 formalization caveats

This module develops the extended-real and Bochner Riesz potential operators on pseudometric measure spaces, proves dyadic inner and exterior estimates under upper Ahlfors `Q`-regularity, establishes Hedberg's pointwise inequality controlling the metric Riesz potential by a geometric mean of the Hardy–Littlewood maximal function and the `L^p` seminorm, and derives the full Ahlfors `Q`-regular Hardy–Littlewood–Sobolev (HLS) theorem, its signed Bochner `L^p → L^q` version, and the symmetric bilinear HLS inequality.

**Main declarations**

- `MeasureTheory.metricRieszPotential` (with `_def`, `_apply`, monotonicity, sublinearity, measurability, and `IsUpperAhlforsRegularWith.sigmaFinite`).
- `MeasureTheory.IsUpperAhlforsRegularWith.measure_singleton_eq_zero`, `MeasureTheory.rieszInnerConst`, `MeasureTheory.lintegral_ball_rieszKernel_mul_le`: vanishing point masses (`Q > 0`) and dyadic shell inner bound on `Metric.ball x R`.
- `MeasureTheory.rieszExtKernelConst`, `MeasureTheory.lintegral_compl_ball_dist_rpow_le`, `MeasureTheory.rieszOuterConst`, `MeasureTheory.lintegral_compl_ball_rieszKernel_mul_le`: exterior kernel integral bound and exterior Hölder bound on `(Metric.ball x R)ᶜ`.
- `MeasureTheory.rieszHedbergConst`, `MeasureTheory.metricRieszPotential_le_hedberg`: Hedberg pointwise inequality.
- `MeasureTheory.exists_eLpNorm_metricRieszPotential_ennreal_le`, `MeasureTheory.exists_eLpNorm_metricRieszPotential_le`, `MeasureTheory.ae_metricRieszPotential_ne_top`: Ahlfors `Q`-regular HLS theorem and a.e. finiteness.
- `MeasureTheory.metricRieszBochner`, `MeasureTheory.ae_integrable_metricRieszKernel_mul`, `MeasureTheory.exists_eLpNorm_metricRieszBochner_le`, `MeasureTheory.memLp_metricRieszBochner`, `MeasureTheory.exists_hls_bilinear_metricRieszBochner`, `MeasureTheory.integral_mul_metricRieszBochner_symm`: signed Bochner Riesz potential, `L^p → L^q` HLS, symmetric bilinear HLS inequality, and Fubini symmetry.
- `MeasureTheory.metricRieszPotential_indicator_ball_pos_real`, `MeasureTheory.integral_indicator_mul_metricRieszBochner_pos_real`, `MeasureTheory.metricRieszPotential_zero_indicator_ball_eq_top_real`, `MeasureTheory.not_exists_eLpNorm_metricRieszPotential_zero_real`: positive and endpoint-failure witnesses on `ℝ`.

**Literature-linked results**

- *theorem, exact match* — Hedberg's pointwise maximal-operator interpolation and the Ahlfors Q-regular / upper-regular Hardy-Littlewood-Sobolev L^p -> L^q theorem. (42 declarations; Hardy & Littlewood 1928; Adams 1975; Hedberg 1972; García-Cuerva & Gatto 2004)

**Sources**: [Stein 1971](https://doi.org/10.1515/9781400883882), *Singular Integrals and Differentiability Properties of Functions*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1230-8), *Modern Fourier Analysis*; [Hardy & Littlewood 1928](https://doi.org/10.1007/bf01171116), *Some properties of fractional integrals. I.*; [Hedberg 1972](https://doi.org/10.1090/s0002-9939-1972-0312232-4), *On Certain Convolution Inequalities*; [Adams 1975](https://doi.org/10.1215/s0012-7094-75-04265-9), *A note on Riesz potentials*; [García-Cuerva & Gatto 2004](https://doi.org/10.4064/sm162-3-5), *Boundedness properties of fractional integral operators associated to non-doubling measures*


