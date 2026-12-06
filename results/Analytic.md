# Analytic

Area `PaperLib.Analysis.Analytic` of DeepMind's PaperLib: 41 modules, 1,517 public theorems, 214 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CompactGerms` | 53 | Real-Analytic Germs on Compact Sets and Natural `(DFS)` Inductive-Limit Topology |
| `CompactGermsGluing` | 1 | Locally Connected Gluing and Uniform Cauchy Bounds for Real-Analytic Germs on Compact Sets |
| `Complexification` | 67 | Universal Complexification, Faithful Flatness, and Regularity and Factoriality of Analytic Germs |
| `DenjoyCarleman/BangDegree` | 32 | Multiplicity-Counted Zeros and Bang's Zero-Counting Theorem |
| `DenjoyCarleman/DenjoyWeights` | 47 | Iterated Exponential/Logarithm Towers and Denjoy Weights |
| `DenjoyCarleman/FlatPoint` | 31 | Bang's Flat-Point Decay Estimate and Tail Counting |
| `DenjoyCarleman/Weights` | 95 | Denjoy–Carleman Weights, Smoothness Classes, Bang Degree, and Associated Functions |
| `ExponentialDirichlet` | 29 | Analyticity and Uniqueness of Real Exponential Dirichlet Series |
| `ExponentialSeriesUniqueness` | 6 | Uniqueness of Real-Analytic Functions Along Exponential Curves and Quadratic Sums |
| `FaaDiBruno` | 39 | Inverse-Power Convolutions, Partition Faà di Bruno Formula, and Weighted Composition Bounds |
| `GeneralizedBudanFourier` | 59 | Generalized Budan–Fourier Theorem |
| `GermRing` | 63 | Local Commutative Algebra, Cotangent Duality, and One-Variable Valuation Theory of Analytic Germs |
| `Gevrey/Basic` | 20 | Spatial Gevrey Regularity, Closure Properties, and Second-Order Recursion |
| `Gevrey/MultiIndex` | 58 | Multi-Index Combinatorics, Gevrey Convolution, and Stechkin's Inequality |
| `Gevrey/Parametric` | 27 | Parametric Gevrey Maps and Abstract Dimension Truncation |
| `Gevrey/ParametricCalculus` | 53 | Parameter Cube, Product Measure, and Finite-Section Calculus |
| `Gevrey/PowerSeries` | 58 | Gevrey Formal Power Series and Shrinking-Radius Criteria |
| `GlobalLojasiewicz/Exponent` | 30 | Global Łojasiewicz Exponents at Infinity for Polynomial Maps |
| `HyperplaneDivision` | 15 | Division of Real-Analytic Functions Along Affine Coordinate Hyperplanes |
| `ImplicitPowerSeries` | 24 | Multivariate Analytic Implicit Power Series, Cauchy Bounds, and Algebraicity |
| `InverseSeries` | 67 | Formal Multilinear Reversion, Cauchy Majorants, and Banach-Space Inverse Born Series |
| `IsometricDescent` | 2 | Descent of Real Analyticity Along Closed Isometric Linear Embeddings |
| `Logarithmic` | 12 | Analytic--Logarithmic Independence, Punctured Domains, and Zero-Measure Pullbacks |
| `MultivariateChainRule` | 7 | Multivariate Faà di Bruno Formula and Touchard Polynomial Weight Identity |
| `MultivariateLeibniz` | 5 | Multivariate Pascal Recurrence and Coordinate Partial-Derivative Leibniz Rules |
| `MultivariatePolyExp` | 46 | Multivariate Leibniz Calculus, Polynomials, and Exponentials |
| `NemytskiiContinuousMap` | 7 | Real-Analytic Nemytskii Composition Operators on `C(K, ℝ)` |
| `PartialDeriv` | 44 | Scalar Complexification, Coordinate Partial Derivatives, and Constant-Rank Factorization |
| `ShiftUniqueness` | 32 | Analytic Shift Uniqueness and Non-Affine Translation Rigidity |
| `SquareRootPDE` | 33 | Analytic Poincaré Lemma and Compatible Square-Root First-Order PDE Systems |
| `StarShapedIntegral` | 35 | Parametric Pettis and Bochner Integration of Real-Analytic Maps on Star-Shaped Domains |
| `Submanifold` | 33 | Intrinsic Algebra, Regular Level Sets, Tangent Spaces, and Transversality on Submanifolds |
| `TaylorHadamard` | 30 | Taylor Series Calculus, Higher-Order Hadamard Remainders, and Root-of-Unity Decompositions |
| `WeightedPowerSeries/Basic` | 89 | Weighted Banach Algebras of Formal Power Series, Inductive Limits, DVRs, and Nuclear Embeddings |
| `WeightedPowerSeries/Calculus` | 75 | Differential Calculus, Substitution Bounds, and Quantitative Inversion in Weighted Power Series |
| `WeightedPowerSeries/Polydisk` | 82 | Polydisk-Weighted Power Series, Bivariate Banach Algebras, and Inductive Local Stalks |
| `WeightedPowerSeries/Weierstrass` | 31 | Weierstrass Division, Preparation, Sharpness Obstruction, and Algebraic Descent |
| `WhitneyApproximation` | 6 | Multivariable Whitney–Grauert real-analytic approximation and strong Whitney density |
| `Wronskian` | 44 | Wronskian Determinants, Sylvester Reduction, and Bôcher's Analytic Criterion |
| `WronskianDescartes` | 24 | Real-Analytic Wronskians, Frobenius–Pólya Identity, and Descartes' Rule of Signs |
| `ZeroSet` | 6 | Zero Sets of Real-Analytic Functions |

### Real-Analytic Germs on Compact Sets and Natural `(DFS)` Inductive-Limit Topology

`PaperLib.Analysis.Analytic.CompactGerms` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Analytic/CompactGerms.lean) · 53 public theorems · 9 definitions · 1,066 lines

This module constructs the canonical algebra of real-analytic function germs along a subset $K \subseteq \mathbb{R}^d$ with values in $\mathbb{K} \in \{\mathbb{R}, \mathbb{C}\}$, its Banach step spaces on open complex thickenings of $K$, and its natural compact-inductive-limit `(DFS)` locally convex topology when $K$ is compact.

**Main declarations**

- `analyticOnSetGerms`, `mem_analyticOnSetGerms_iff`, `analyticOnSetGerms.ofAnalyticOnK`, `analyticOnSetGerms.evalDeriv`, `analyticOnSetGerms.eval`, `analyticOnSetGerms.continuous_evalDeriv_on_K`, `analyticOnSetGerms.eq_zero_of_forall_evalDeriv_eq_zero`: real-analytic germ algebra on $K \subseteq \mathbb{R}^d$, jet evaluations, continuity on $K$, and jet-uniqueness identity.
- `complexThickening`, `mem_complexThickening_iff`, `analyticGermStepSubmodule`, `mem_analyticGermStepSubmodule_iff`, `isClosed_analyticGermStepSubmodule`, `analyticOnSetGerms.stepRestrict`, `analyticOnSetGerms.isCompactOperator_stepRestrict`, `analyticOnSetGerms.isWeaklyCompact_stepRestrict`, `analyticOnSetGerms.stepRestrict_injective`, `analyticOnSetGerms.stepToGerms`, `analyticOnSetGerms.stepToGerms_injective`, `analyticOnSetGerms.exists_stepToGerms_eq`, `analyticOnSetGerms.naturalTopology`, `analyticOnSetGerms.norm_evalDeriv_stepToGerms_le`, `analyticOnSetGerms.continuous_evalDeriv`, `analyticOnSetGerms.continuous_eval`, `analyticOnSetGerms.separatingDual_of_naturalTopology`, `analyticOnSetGerms.t2Space_of_naturalTopology`, `analyticOnSetGerms.continuousSMul_of_naturalTopology`, `analyticOnSetGerms.locallyConvexSpace_of_naturalTopology`, `analyticOnSetGerms.isVonNBounded_iff_exists_subset_image_closedBall`, `analyticOnSetGerms.isCompact_closure_of_isVonNBounded`: Banach step spaces, Montel compact bonding maps, natural `(DFS)` inductive-limit topology, regularity, and semi-Montel compactness.
- `analyticOnSetGerms.nontrivial_of_nonempty`, `analyticOnSetGerms.exists_coord_germ_evalDeriv_single_eq_one`, `analyticOnSetGerms.exists_notMem_range_stepToGerms`: non-vacuity and step-strictness witnesses.

**Literature-linked results**

- *theorem, close match* — Establishes closedness of complex-thickening Banach step submodules and continuity/embedding properties for germs of real-analytic functions on compact sets. (53 declarations; Hörmander 1973)

**Sources**: Trèves 1967, *Topological vector spaces, distributions and kernels*; [Hörmander 1973](https://doi.org/10.1016/s0924-6509(08)x7016-3), *An Introduction to Complex Analysis in Several Variables*


### Locally Connected Gluing and Uniform Cauchy Bounds for Real-Analytic Germs on Compact Sets

`PaperLib.Analysis.Analytic.CompactGermsGluing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Analytic/CompactGermsGluing.lean) · 1 public theorems · 1 definitions · 470 lines

This module establishes the uniform holomorphic gluing theorem for real-analytic germs on compact, locally connected subsets $K \subseteq \mathbb{R}^d$: given any uniform Cauchy derivative growth rate $k \ge 1$, there exist a single complex-thickening step index $n \in \mathbb{N}$ and a uniform constant $R \ge 0$ (independent of the germ $\varphi$ and scale $C \ge 0$) such that every germ $\varphi \in \mathcal{A}(K; \mathbb{K})$ satisfying $\|\partial^\alpha \varphi(x)\| \le C \, \alpha! \, k^{|\alpha|}$ for all $x \in K$ and $\alpha \in \mathbb{N}^d$ extends to a bounded holomorphic function in the step Banach space `analyticGermStepSubmodule d K 𝕜 n` of norm at most $C R$.

**Main declarations**

- `analyticOnSetGerms.exists_stepToGerms_norm_le_of_cauchy_bound_of_locallyConnected`: uniform locally connected gluing theorem converting uniform Cauchy derivative bounds on $K$ into uniform bounds in a single Banach step space.

**Literature-linked results**

- *theorem, close match* — Proves the uniform holomorphic gluing and Cauchy derivative-bound extension theorem for real-analytic germs on compact locally connected sets. (1 declaration; Trèves 1967)

**Sources**: [Hörmander 1973](https://doi.org/10.1016/s0924-6509(08)x7016-3), *An Introduction to Complex Analysis in Several Variables*; Trèves 1967, *Topological vector spaces, distributions and kernels*


### Universal Complexification, Faithful Flatness, and Regularity and Factoriality of Analytic Germs

`PaperLib.Analysis.Analytic.Complexification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Analytic/Complexification.lean) · 67 public theorems · 13 definitions · 1,061 lines

Flags: 1 formalization caveat

Universal tensor-product complexification, Schwarz Galois descent, multilinear operator-norm and convergence-radius comparisons, holomorphic stalk comparison, and Noetherianity, exact Krull dimension, regularity, and Auslander–Buchsbaum unique factorization for analytic germ rings.

**Main declarations**

- `PaperLib.AnalyticGerms.conjAut`, `PaperLib.AnalyticGerms.reGerm`, `PaperLib.AnalyticGerms.imGerm`, `PaperLib.AnalyticGerms.complexifyBasis`, `PaperLib.AnalyticGerms.tensorComplexAlgEquiv`
- `PaperLib.AnalyticGerms.instFaithfullyFlatComplexify`, `PaperLib.AnalyticGerms.map_maximalIdeal_complexify`
- `PaperLib.ContinuousMultilinearMap.hadamardBilinear`, `PaperLib.FormalMultilinearSeries.hadamardPowerSeries`
- `PaperLib.holomorphicStalkAlgEquiv`, `PaperLib.AnalyticGerms.instIsNoetherianRing`, `PaperLib.AnalyticGerms.ringKrullDim_eq_finrank`, `PaperLib.AnalyticGerms.instIsRegularLocalRing`, `PaperLib.AnalyticGerms.instUniqueFactorizationMonoid`

**Literature-linked results**

- *theorem, close match* — Proves Schwarz Galois descent, faithfully flat tensor complexification, Noetherianity, regularity, and unique factorization of real-analytic germ rings. (67 declarations; Bourbaki 1989)

**Sources**: [Hörmander 1973](https://doi.org/10.1016/s0924-6509(08)x7016-3), *An Introduction to Complex Analysis in Several Variables*; Bourbaki 1989, *Commutative algebra. Chapters 1–7*


### Multiplicity-Counted Zeros and Bang's Zero-Counting Theorem

`PaperLib.Analysis.Analytic.DenjoyCarleman.BangDegree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Analytic/DenjoyCarleman/BangDegree.lean) · 32 public theorems · 2 definitions · 1,283 lines

Flags: 1 formalization caveat

This module develops the order of vanishing `PaperLib.DenjoyCarleman.zeroOrderWithin`, the total number of zeros counted with multiplicity `PaperLib.DenjoyCarleman.zeroCountWithMult`, an iterated Rolle's theorem with multiplicities (`PaperLib.DenjoyCarleman.exists_antitone_iteratedDerivWithin_eq_zero`), and Bang's quantitative zero-counting theorem for $(\mu^{|N}, M_0)$-smooth functions on compact real intervals.

**Main definitions**

- **Order of vanishing**: `PaperLib.DenjoyCarleman.zeroOrderWithin`.
- **Zero count with multiplicity**: `PaperLib.DenjoyCarleman.zeroCountWithMult`.

**Main results**

- **Order of vanishing**: `PaperLib.DenjoyCarleman.zeroOrderWithin_def`, `PaperLib.DenjoyCarleman.zeroOrderWithin_eq_zero_iff`, `PaperLib.DenjoyCarleman.one_le_zeroOrderWithin_iff`, `PaperLib.DenjoyCarleman.zero_lt_zeroOrderWithin_iff`, `PaperLib.DenjoyCarleman.natCast_le_zeroOrderWithin_iff`, `PaperLib.DenjoyCarleman.zeroOrderWithin_le_natCast_iff`, `PaperLib.DenjoyCarleman.zeroOrderWithin_eq_top_iff`, `PaperLib.DenjoyCarleman.zeroOrderWithin_neg`, `PaperLib.DenjoyCarleman.zeroOrderWithin_const_mul`, `PaperLib.DenjoyCarleman.zeroOrderWithin_reflect_Icc`, `PaperLib.DenjoyCarleman.zeroOrderWithin_derivWithin_add_one`.
- **Zero count with multiplicity**: `PaperLib.DenjoyCarleman.zeroCountWithMult_def`, `PaperLib.DenjoyCarleman.zeroCountWithMult_eq_zero_iff`, `PaperLib.DenjoyCarleman.le_zeroCountWithMult_of_finset`, `PaperLib.DenjoyCarleman.zeroCountWithMult_eq_sum_of_subset`, `PaperLib.DenjoyCarleman.zeroCountWithMult_neg`, `PaperLib.DenjoyCarleman.zeroCountWithMult_const_mul`, `PaperLib.DenjoyCarleman.zeroCountWithMult_reflect_Icc`, `PaperLib.DenjoyCarleman.finite_zero_set_of_zeroCountWithMult_lt_top`, `PaperLib.DenjoyCarleman.ncard_zero_set_le_toNat`, `PaperLib.DenjoyCarleman.zeroCountWithMult_Icc_split`.
- **Iterated Rolle's theorem**: `PaperLib.DenjoyCarleman.exists_antitone_iteratedDerivWithin_eq_zero`.
- **Bang's zero-counting theorem**: `PaperLib.DenjoyCarleman.zeroCountWithMult_lt_of_sum_inv_ge`, `PaperLib.DenjoyCarleman.zeroCountWithMult_le_bangDegree_of_deriv_le`, `PaperLib.DenjoyCarleman.zeroCountWithMult_le_bangDegree_of_pos`, `PaperLib.DenjoyCarleman.zeroCountWithMult_le_bangDegree`, `PaperLib.DenjoyCarleman.zeroCountWithMult_le_bangDegree_of_sSup`.

**Literature-linked results**

- *theorem, close match* — Proved results on Denjoy-Carleman quasianalytic function classes, associated weight sequences, and Bang's zero-counting method in PaperLib.DenjoyCarleman.BangDegree (Multiplicity-Counted Zeros and Bang's Zero-Counting Theorem). (15 declarations; Thilliez 2007; Bierstone & Milman 2004; Childress 1976)
- *theorem, close match* — Proved results on Denjoy-Carleman quasianalytic function classes, associated weight sequences, and Bang's zero-counting method in PaperLib.DenjoyCarleman.BangDegree (Multiplicity-Counted Zeros and Bang's Zero-Counting Theorem). (15 declarations; Thilliez 2007; Bierstone & Milman 2004; Childress 1976)
- *theorem, close match* — Proved results on Denjoy-Carleman quasianalytic function classes, associated weight sequences, and Bang's zero-counting method in PaperLib.DenjoyCarleman.BangDegree (Multiplicity-Counted Zeros and Bang's Zero-Counting Theorem). (2 declarations; Thilliez 2007; Bierstone & Milman 2004; Childress 1976)

**Sources**: [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Krantz & Parks 2002](https://doi.org/10.1007/978-0-8176-8134-0), *A Primer of Real Analytic Functions*; [Thilliez 2007](https://doi.org/10.1016/j.exmath.2007.04.001), *On quasianalytic local rings*; [Bierstone & Milman 2004](https://doi.org/10.1007/s00029-004-0327-0), *Resolution of singularities in Denjoy-Carleman classes*; [Childress 1976](https://doi.org/10.4153/cjm-1976-091-7), *Weierstrass Division in Quasianalytic Local Rings*


### Iterated Exponential/Logarithm Towers and Denjoy Weights

`PaperLib.Analysis.Analytic.DenjoyCarleman.DenjoyWeights` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Analytic/DenjoyCarleman/DenjoyWeights.lean) · 47 public theorems · 4 definitions · 1,210 lines

Flags: 2 formalization caveats

This module develops the iterated exponential and logarithm towers $E_k, L_k$, the continuous scale of Denjoy weights $\mu_s$ ($s \ge 0$), exact two-sided tower bounds for $\eta_{a \mu_k}(m)$, the sharp polynomial growth threshold $s \le 1$ for $\eta_{a \mu_s}(m)$, and the associated-function growth properties $\omega_{M_s}(t) = o(t)$ and $\omega_{M_s}(2 t) = O(\omega_{M_s}(t))$ for $s > 0$.

**Main definitions**

- **Exponential & logarithm towers**: `PaperLib.DenjoyCarleman.expTower`, `PaperLib.DenjoyCarleman.logTower`, `PaperLib.DenjoyCarleman.expTowerOne`.
- **Denjoy weights**: `PaperLib.DenjoyCarleman.denjoyWeight`.

**Main results**

- **Exponential & logarithm towers**: `PaperLib.DenjoyCarleman.logTower_expTower`, `PaperLib.DenjoyCarleman.expTower_logTower`, `PaperLib.DenjoyCarleman.strictMono_expTower`, `PaperLib.DenjoyCarleman.hasDerivAt_logTower_mul_expTowerOne`.
- **Denjoy weights**: `PaperLib.DenjoyCarleman.denjoyWeight_zero`, `PaperLib.DenjoyCarleman.denjoyWeight_nat`, `PaperLib.DenjoyCarleman.isAdmissibleWeight_denjoyWeight`, `PaperLib.DenjoyCarleman.isQuasianalyticWeight_denjoyWeight`, `PaperLib.DenjoyCarleman.isAlmostIncreasingRoot_denjoyWeight`, `PaperLib.DenjoyCarleman.denjoyWeight_mono_left`.
- **Tower bounds & polynomial threshold**: `PaperLib.DenjoyCarleman.bangEta_denjoyWeight_nat_bounds`, `PaperLib.DenjoyCarleman.bangEta_denjoyWeight_zero_bounds`, `PaperLib.DenjoyCarleman.bangEta_denjoyWeight_one_bounds`, `PaperLib.DenjoyCarleman.bangEta_denjoyWeight_poly_bound_iff`.
- **Associated function growth**: `PaperLib.DenjoyCarleman.tendsto_denjoyWeight_div_atTop`, `PaperLib.DenjoyCarleman.tendsto_denjoyWeight_atTop`, `PaperLib.DenjoyCarleman.associatedFun_denjoyWeight_isLittleO_id`, `PaperLib.DenjoyCarleman.associatedFun_denjoyWeight_two_mul_isBigO`.

**Literature-linked results**

- *theorem, close match* — Proved results on Denjoy-Carleman quasianalytic function classes, associated weight sequences, and Bang's zero-counting method in PaperLib.DenjoyCarleman.DenjoyWeights (Iterated Exponential/Logarithm Towers and Denjoy Weights). (15 declarations; Thilliez 2007; Bierstone & Milman 2004; Childress 1976)
- *theorem, close match* — Proved results on Denjoy-Carleman quasianalytic function classes, associated weight sequences, and Bang's zero-counting method in PaperLib.DenjoyCarleman.DenjoyWeights (Iterated Exponential/Logarithm Towers and Denjoy Weights). (15 declarations; Thilliez 2007; Bierstone & Milman 2004; Childress 1976)
- *theorem, close match* — Proved results on Denjoy-Carleman quasianalytic function classes, associated weight sequences, and Bang's zero-counting method in PaperLib.DenjoyCarleman.DenjoyWeights (Iterated Exponential/Logarithm Towers and Denjoy Weights). (15 declarations; Thilliez 2007; Bierstone & Milman 2004; Childress 1976)
- *theorem, close match* — Proved results on Denjoy-Carleman quasianalytic function classes, associated weight sequences, and Bang's zero-counting method in PaperLib.DenjoyCarleman.DenjoyWeights (Iterated Exponential/Logarithm Towers and Denjoy Weights). (2 declarations; Thilliez 2007; Bierstone & Milman 2004; Childress 1976)

**Sources**: [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Krantz & Parks 2002](https://doi.org/10.1007/978-0-8176-8134-0), *A Primer of Real Analytic Functions*; [Thilliez 2007](https://doi.org/10.1016/j.exmath.2007.04.001), *On quasianalytic local rings*; [Bierstone & Milman 2004](https://doi.org/10.1007/s00029-004-0327-0), *Resolution of singularities in Denjoy-Carleman classes*; [Childress 1976](https://doi.org/10.4153/cjm-1976-091-7), *Weierstrass Division in Quasianalytic Local Rings*


### Bang's Flat-Point Decay Estimate and Tail Counting

`PaperLib.Analysis.Analytic.DenjoyCarleman.FlatPoint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Analytic/DenjoyCarleman/FlatPoint.lean) · 31 public theorems · 4 definitions · 1,026 lines

Flags: 3 formalization caveats

This module develops extended-real reciprocal tail sums (`PaperLib.DenjoyCarleman.weightTailSum`), the inverse tail-counting function (`PaperLib.DenjoyCarleman.weightTailIndex`), extended dyadic powers (`PaperLib.DenjoyCarleman.twoPowNeg`), Bang's one-dimensional flat-point decay lemma in both open-interval (`iteratedDeriv`) and within-interval (`iteratedDerivWithin`) forms, smooth zero-extension at a flat point, two-sided Denjoy–Carleman flat-point decay, and Bang quasianalyticity.

**Main definitions**

- **Tail sums, tail index, and extended dyadic powers**: `PaperLib.DenjoyCarleman.weightTailSum`, `PaperLib.DenjoyCarleman.weightTailIndex`, `PaperLib.DenjoyCarleman.twoPowNeg`.
- **Smooth zero-extension at a flat point**: `PaperLib.DenjoyCarleman.flatZeroExtend`.

**Main results**

- **Tail sums, tail index, and extended dyadic powers**: `PaperLib.DenjoyCarleman.weightTailSum_nat`, `PaperLib.DenjoyCarleman.lt_weightTailSum_nat_iff`, `PaperLib.DenjoyCarleman.weightTailSum_one_eq_top_iff_isQuasianalyticWeight`, `PaperLib.DenjoyCarleman.le_weightTailIndex_iff`, `PaperLib.DenjoyCarleman.twoPowNeg_zero`, `PaperLib.DenjoyCarleman.twoPowNeg_coe`, `PaperLib.DenjoyCarleman.twoPowNeg_top`, `PaperLib.DenjoyCarleman.twoPowNeg_antitone`.
- **Bang's flat-point decay lemma**: `PaperLib.DenjoyCarleman.abs_le_mul_twoPowNeg_of_flat_one_sided`, `PaperLib.DenjoyCarleman.abs_le_mul_twoPowNeg_of_flat_one_sided_within`.
- **Smooth zero-extension at a flat point**: `PaperLib.DenjoyCarleman.contDiffOn_flatZeroExtend_Icc`, `PaperLib.DenjoyCarleman.contDiffOn_flatZeroExtend_Ioo`, `PaperLib.DenjoyCarleman.iteratedDeriv_flatZeroExtend_eq`, `PaperLib.DenjoyCarleman.abs_iteratedDeriv_flatZeroExtend_le`.
- **Two-sided flat-point decay & Bang quasianalyticity**: `PaperLib.DenjoyCarleman.exists_abs_le_mul_twoPowNeg_of_zeroOrderWithin_eq_top`, `PaperLib.DenjoyCarleman.eq_zero_of_isQuasianalyticWeight_of_zeroOrderWithin_eq_top`, `PaperLib.DenjoyCarleman.eq_zero_of_isDenjoyCarlemanOn_id_of_zeroOrderWithin_eq_top`.

**Literature-linked results**

- *theorem, close match* — Proved results on Denjoy-Carleman quasianalytic function classes, associated weight sequences, and Bang's zero-counting method in PaperLib.DenjoyCarleman.FlatPoint (Bang's Flat-Point Decay Estimate and Tail Counting). (15 declarations; Thilliez 2007; Bierstone & Milman 2004; Childress 1976)
- *theorem, close match* — Proved results on Denjoy-Carleman quasianalytic function classes, associated weight sequences, and Bang's zero-counting method in PaperLib.DenjoyCarleman.FlatPoint (Bang's Flat-Point Decay Estimate and Tail Counting). (15 declarations; Thilliez 2007; Bierstone & Milman 2004; Childress 1976)
- *theorem, close match* — Proved results on Denjoy-Carleman quasianalytic function classes, associated weight sequences, and Bang's zero-counting method in PaperLib.DenjoyCarleman.FlatPoint (Bang's Flat-Point Decay Estimate and Tail Counting). (1 declaration; Thilliez 2007; Bierstone & Milman 2004; Childress 1976)

**Sources**: [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Krantz & Parks 2002](https://doi.org/10.1007/978-0-8176-8134-0), *A Primer of Real Analytic Functions*; [Thilliez 2007](https://doi.org/10.1016/j.exmath.2007.04.001), *On quasianalytic local rings*; [Bierstone & Milman 2004](https://doi.org/10.1007/s00029-004-0327-0), *Resolution of singularities in Denjoy-Carleman classes*; [Childress 1976](https://doi.org/10.4153/cjm-1976-091-7), *Weierstrass Division in Quasianalytic Local Rings*


### Denjoy–Carleman Weights, Smoothness Classes, Bang Degree, and Associated Functions

`PaperLib.Analysis.Analytic.DenjoyCarleman.Weights` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Analytic/DenjoyCarleman/Weights.lean) · 95 public theorems · 13 definitions · 1,355 lines

Flags: 4 formalization caveats

This module develops the foundational theory of Denjoy–Carleman weight sequences, quasianalyticity criteria, $(\mu^{|N}, M_0)$-smoothness and Denjoy–Carleman classes on real intervals, almost-increasing normalized root sequences, the Bang complexity degree $N(\mu, M_0, a, b)$, and the associated function $\omega_M(t)$.

**Main definitions**

- **Admissible & quasianalytic weights**: `PaperLib.DenjoyCarleman.IsAdmissibleWeight`, `PaperLib.DenjoyCarleman.weightSeq`, `PaperLib.DenjoyCarleman.IsQuasianalyticWeight`.
- **Smoothness classes**: `PaperLib.DenjoyCarleman.IsWeightSmoothOn`, `PaperLib.DenjoyCarleman.IsDenjoyCarlemanOn`.
- **Almost-increasing root sequences**: `PaperLib.DenjoyCarleman.factorialWeightSeq`, `PaperLib.DenjoyCarleman.normalizedRootSeq`, `PaperLib.DenjoyCarleman.IsAlmostIncreasingRoot`.
- **Bang degree & $\eta_\mu$**: `PaperLib.DenjoyCarleman.bangStartIndex`, `PaperLib.DenjoyCarleman.IsBangAdmissible`, `PaperLib.DenjoyCarleman.bangDegree`, `PaperLib.DenjoyCarleman.bangEta`.
- **Associated function $\omega_M$**: `PaperLib.DenjoyCarleman.associatedFun`.

**Main results**

- **Admissible & quasianalytic weights**: `PaperLib.DenjoyCarleman.weightSeq_sq_le`, `PaperLib.DenjoyCarleman.isQuasianalyticWeight_iff_not_summable`, `PaperLib.DenjoyCarleman.isQuasianalyticWeight_iff_unbounded`, `PaperLib.DenjoyCarleman.isQuasianalyticWeight_id`, `PaperLib.DenjoyCarleman.not_isQuasianalyticWeight_sq`.
- **Smoothness classes**: `PaperLib.DenjoyCarleman.isDenjoyCarlemanOn_iff`, `PaperLib.DenjoyCarleman.isDenjoyCarlemanOn_iff_one`.
- **Almost-increasing root sequences**: `PaperLib.DenjoyCarleman.prod_factorialWeightSeq_le`, `PaperLib.DenjoyCarleman.prod_factorialWeightSeq_le_of_one`, `PaperLib.DenjoyCarleman.prod_factorialWeightSeq_le_pow_card`, `PaperLib.DenjoyCarleman.exists_counterexample_prod_factorialWeightSeq_pow_card`, `PaperLib.DenjoyCarleman.isAlmostIncreasingRoot_one_of_monotone_div`.
- **Bang degree & $\eta_\mu$**: `PaperLib.DenjoyCarleman.isBangAdmissible_of_quasianalytic`, `PaperLib.DenjoyCarleman.bangDegree_eq_two_mul_iff`, `PaperLib.DenjoyCarleman.isBangAdmissible_scale_iff`, `PaperLib.DenjoyCarleman.bangDegree_scale`, `PaperLib.DenjoyCarleman.bangDegree_mono_a`, `PaperLib.DenjoyCarleman.bangDegree_anti_b`, `PaperLib.DenjoyCarleman.bangDegree_mono_M₀`, `PaperLib.DenjoyCarleman.bangDegree_mono_weight`, `PaperLib.DenjoyCarleman.bangEta_eq_ceil`, `PaperLib.DenjoyCarleman.bangEta_mono`, `PaperLib.DenjoyCarleman.bangEta_mono_weight`.
- **Associated function $\omega_M$**: `PaperLib.DenjoyCarleman.bddAbove_associatedFun_set`, `PaperLib.DenjoyCarleman.associatedFun_nonneg`, `PaperLib.DenjoyCarleman.pow_div_exp_associatedFun_le`, `PaperLib.DenjoyCarleman.associatedFun_mono`, `PaperLib.DenjoyCarleman.log_isLittleO_associatedFun`, `PaperLib.DenjoyCarleman.associatedFun_isBigO_id_of_analytic`, `PaperLib.DenjoyCarleman.associatedFun_isLittleO_id_of_tendsto_div`.

**Literature-linked results**

- *theorem, close match* — Proved results on Denjoy-Carleman quasianalytic function classes, associated weight sequences, and Bang's zero-counting method in PaperLib.DenjoyCarleman.Weights (Denjoy-Carleman Weights, Smoothness Classes, Bang Degree, and Associated Functions). (15 declarations; Thilliez 2007; Bierstone & Milman 2004; Childress 1976)
- *theorem, close match* — Proved results on Denjoy-Carleman quasianalytic function classes, associated weight sequences, and Bang's zero-counting method in PaperLib.DenjoyCarleman.Weights (Denjoy-Carleman Weights, Smoothness Classes, Bang Degree, and Associated Functions). (15 declarations; Thilliez 2007; Bierstone & Milman 2004; Childress 1976)
- *theorem, close match* — Proved results on Denjoy-Carleman quasianalytic function classes, associated weight sequences, and Bang's zero-counting method in PaperLib.DenjoyCarleman.Weights (Denjoy-Carleman Weights, Smoothness Classes, Bang Degree, and Associated Functions). (15 declarations; Thilliez 2007; Bierstone & Milman 2004; Childress 1976)
- *theorem, close match* — Proved results on Denjoy-Carleman quasianalytic function classes, associated weight sequences, and Bang's zero-counting method in PaperLib.DenjoyCarleman.Weights (Denjoy-Carleman Weights, Smoothness Classes, Bang Degree, and Associated Functions). (15 declarations; Thilliez 2007; Bierstone & Milman 2004; Childress 1976)
- *theorem, close match* — Proved results on Denjoy-Carleman quasianalytic function classes, associated weight sequences, and Bang's zero-counting method in PaperLib.DenjoyCarleman.Weights (Denjoy-Carleman Weights, Smoothness Classes, Bang Degree, and Associated Functions). (15 declarations; Thilliez 2007; Bierstone & Milman 2004; Childress 1976)
- *theorem, close match* — Proved results on Denjoy-Carleman quasianalytic function classes, associated weight sequences, and Bang's zero-counting method in PaperLib.DenjoyCarleman.Weights (Denjoy-Carleman Weights, Smoothness Classes, Bang Degree, and Associated Functions). (15 declarations; Thilliez 2007; Bierstone & Milman 2004; Childress 1976)
- *theorem, close match* — Proved results on Denjoy-Carleman quasianalytic function classes, associated weight sequences, and Bang's zero-counting method in PaperLib.DenjoyCarleman.Weights (Denjoy-Carleman Weights, Smoothness Classes, Bang Degree, and Associated Functions). (5 declarations; Thilliez 2007; Bierstone & Milman 2004; Childress 1976)

**Sources**: [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Krantz & Parks 2002](https://doi.org/10.1007/978-0-8176-8134-0), *A Primer of Real Analytic Functions*; [Thilliez 2007](https://doi.org/10.1016/j.exmath.2007.04.001), *On quasianalytic local rings*; [Bierstone & Milman 2004](https://doi.org/10.1007/s00029-004-0327-0), *Resolution of singularities in Denjoy-Carleman classes*; [Childress 1976](https://doi.org/10.4153/cjm-1976-091-7), *Weierstrass Division in Quasianalytic Local Rings*


### Analyticity and Uniqueness of Real Exponential Dirichlet Series

`PaperLib.Analysis.Analytic.ExponentialDirichlet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Analytic/ExponentialDirichlet.lean) · 29 public theorems · 2 definitions · 955 lines

Foundational theory of real exponential Dirichlet series $f(t) = \sum_{j=0}^{\infty} \alpha_j e^{-\lambda_j t}$ on $(0, \infty)$: algebraic identities and exponent shifting, Stirling exponential-monomial domination, Taylor coefficient asymptotics and power series convergence on $(0, 2\tau)$, real analyticity on $(0, \infty)$ under both absolute summability and polynomial-weighted summability, uniqueness from vanishing on intervals, and non-vacuity and sharpness witnesses.

**Main declarations**

- `PaperLib.Real.expDirichletSeries`, `PaperLib.Real.expDirichletSeries_def`, `PaperLib.Real.expDirichletSeries_zero`, `PaperLib.Real.expDirichletSeries_neg`, `PaperLib.Real.expDirichletSeries_smul`, `PaperLib.Real.expDirichletSeries_add`, `PaperLib.Real.expDirichletSeries_sub`, `PaperLib.Real.exp_mul_expDirichletSeries`: definition, linearity, and exponent shifting for real exponential Dirichlet series.
- `PaperLib.Real.expDirichletTaylorCoeff`, `PaperLib.Real.expDirichletTaylorCoeff_def`, `PaperLib.Real.expDirichletTaylorCoeff_zero`: Taylor coefficients at $\tau$ of a real exponential Dirichlet series.
- `PaperLib.Real.exp_neg_mul_pow_le`, `PaperLib.Real.exp_neg_mul_pow_div_factorial_le_of_pos`, `PaperLib.Real.isBigO_pow_div_exp_div_factorial_sqrt`: exponential-monomial upper bounds and Stirling square-root asymptotics.
- `PaperLib.Real.summable_norm_expDirichletSeries_of_abs_summable`, `PaperLib.Real.summable_expDirichletSeries_of_abs_summable`, `PaperLib.Real.summable_expDirichletTaylorCoeff_of_abs_summable`, `PaperLib.Real.isBigO_expDirichletTaylorCoeff_of_abs_summable`, `PaperLib.Real.hasSum_expDirichletSeries_taylor_of_abs_summable`, `PaperLib.Real.hasFPowerSeriesOnBall_expDirichletSeries_of_abs_summable`, `PaperLib.Real.analyticOnNhd_expDirichletSeries_of_abs_summable`, `PaperLib.Real.isBigO_expDirichletSeries_taylor_sub_partialSum`: convergence, Taylor expansion, power series representation, real analyticity on $(0, \infty)$, and remainder estimates under $\{j \mid \lambda_j \le 0\}$ finite and $\sum_j |\alpha_j| < \infty$.
- `PaperLib.Real.summable_abs_expDirichletSeries_of_div_rpow_summable`, `PaperLib.Real.summable_expDirichletSeries_of_div_rpow_summable`, `PaperLib.Real.iteratedDeriv_expDirichletSeries_div_pow_eq`, `PaperLib.Real.analyticOnNhd_expDirichletSeries_of_div_rpow_summable`: summability, termwise iterated derivatives, and real analyticity on $(0, \infty)$ under weighted summability $\sum_j |\alpha_j| / |\lambda_j|^k < \infty$.
- `PaperLib.Real.eq_zero_of_expDirichletSeries_eq_zero_on_Ioo`, `PaperLib.Real.eq_zero_of_expDirichletSeries_eq_zero_on_Ioc`, `PaperLib.Real.eq_zero_of_expDirichletSeries_eq_zero_on_Icc`: uniqueness of coefficients from vanishing on $(0, T)$, $(0, T]$, or $[0, T]$ when $\lambda$ is strictly increasing.
- `PaperLib.Real.not_summable_expDirichletSeries_zero_of_div_sq_summable`, `PaperLib.Real.exists_ne_zero_expDirichletSeries_eq_zero_without_strictMono`: non-vacuity and sharpness witnesses for $t = 0$ and the strict-monotonicity hypothesis.

**Literature-linked results**

- *theorem, close match* — Half-plane summability, local analyticity, coefficient uniqueness, and zero-free behavior of exponential Dirichlet series. (29 declarations; Bohnenblust & Hille 1931; Davenport & Heilbronn 1936; Leont'ev 1969; Hewitt & Williamson 1957)

**Sources**: [Arendt, Batty, Hieber & Neubrander 2001](https://doi.org/10.1007/978-3-0348-5075-9), *Vector-valued Laplace Transforms and Cauchy Problems*; [Doetsch 1974](https://doi.org/10.1007/978-3-642-65690-3), *Introduction to the Theory and Application of the Laplace Transformation*; [Korevaar 2010](https://doi.org/10.1007/978-3-662-10225-1), *Tauberian Theory: A Century of Developments*; [Bohnenblust & Hille 1931](https://doi.org/10.2307/1968255), *On the Absolute Convergence of Dirichlet Series*; [Leont'ev 1969](https://doi.org/10.1070/rm1969v024n02abeh001343), *Representation of Functions by Generalized Dirichlet Series*; [Hewitt & Williamson 1957](https://doi.org/10.1090/s0002-9939-1957-0090680-x), *Note on Absolutely Convergent Dirichlet Series*; [Davenport & Heilbronn 1936](https://doi.org/10.1112/jlms/s1-11.4.307), *On the Zeros of Certain Dirichlet Series*


### Uniqueness of Real-Analytic Functions Along Exponential Curves and Quadratic Sums

`PaperLib.Analysis.Analytic.ExponentialSeriesUniqueness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Analytic/ExponentialSeriesUniqueness.lean) · 6 public theorems · 1 definitions · 733 lines

Uniqueness theorems for real-analytic functions vanishing along incommensurable exponential curves and symmetric quadratic sums, proved under standard Lean axioms.

**Main declarations**

- `AnalyticOnNhd.irrational_linear_comb_injective`: injectivity of `(m, n) ↦ q * m + n` on `ℕ × ℕ` for irrational `q`.
- `AnalyticOnNhd.finset_sum_exp_eq_zero_imp`: linear independence of distinct real exponentials.
- `AnalyticOnNhd.exp_series_eq_zero_imp_coeff_eq_zero`: uniqueness of coefficients for globally convergent bivariate exponential series with irrational frequency ratio.
- `AnalyticOnNhd.eq_zero_of_exp_pair_eq_zero`: vanishing of entire real-analytic `f : ℝ × ℝ → ℝ` along `u ↦ (exp (q * u), exp u)` for positive irrational `q`.
- `AnalyticOnNhd.eq_zero_of_exp_quad_eq_zero`: four-variable extension for `(s, t) ↦ ((exp (q * s), exp (q * t)), (exp s, exp t))`.
- `AnalyticOnNhd.eq_zero_of_quadratic_sum_eq_zero`: vanishing of entire real-analytic functions `f₁, f₂, f₃ : ℝ → ℝ` with `f₁ 0 = 0`, `f₃ 0 = 0`, and `f₁ (u₁ ^ 2) + f₂ ((u₁ ^ 2 + u₂ ^ 2) ^ 2) + f₃ (u₂ ^ 2) = 0`.

**Literature-linked results**

- *theorem, close match* — Proves uniqueness of real-analytic functions vanishing along incommensurable exponential sequences and symmetric quadratic index sets. (6 declarations; Pólya & Szegő 1998)

**Sources**: Rudin 1987, *Real and Complex Analysis*; [Pólya & Szegő 1998](https://doi.org/10.1007/978-3-642-61905-2), *Problems and Theorems in Analysis II*


### Inverse-Power Convolutions, Partition Faà di Bruno Formula, and Weighted Composition Bounds

`PaperLib.Analysis.Analytic.FaaDiBruno` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Analytic/FaaDiBruno.lean) · 39 public theorems · 5 definitions · 869 lines

Reusable real-analytic and formal power-series infrastructure for:

1. **Inverse-power discrete convolution inequalities**: telescoping bound `∑_{i=1}^N i⁻² ≤ 2`, bilinear convolution bounds for `∑_{i=1}^{M-1} i⁻ᵖ(M-i)⁻ᵠ` (`p, q ≥ 2`), specialized `(3,3)`, `(3,2)`, `(2,3)`, `(2,2)`, and triple-sum `(3,3,3)` corollaries, and a cubic-decay convolution algebra bound for powers of zero-constant-term series `PowerSeries.shiftSeries`.
2. **Integer-partition Faà di Bruno formula for real powers**: `PowerSeries.weightedPartitions`, `PowerSeries.partitionLength`, `PowerSeries.fallingProd`, and `PowerSeries.rpowCoeff θ a M`, its multinomial equivalence with powers of `shiftSeries`, and the real-analytic Taylor-series bridge to `TauCeti.taylorSeries (fun x ↦ (f x) ^ θ) x₀` for `f` analytic at `x₀` with `f x₀ > 0`.
3. **Weighted cubic-decay composition bounds**: uniform-in-degree estimates preserving `|a m| ≤ A * C ^ (m - β) / m ^ 3` (`β ∈ (1, 2)`, `C ≥ C₀`) under `rpowCoeff θ`.
4. **Concrete witnesses and sharpness**: degree-`2` coefficient of `(1 + x)^(1/2)`, degree-`3` vanishing of `(1 + x)^2`, and sharpness of `p, q ≥ 2` at `p = q = 1`.

**Main declarations**

- `PowerSeries.sum_inv_sq_le_two`, `PowerSeries.sum_inv_pow_mul_inv_pow_le`, `PowerSeries.sum_inv_cube_mul_inv_cube_le`, `PowerSeries.sum_inv_cube_mul_inv_sq_le`, `PowerSeries.sum_inv_sq_mul_inv_cube_le`, `PowerSeries.sum_inv_sq_mul_inv_sq_le`, `PowerSeries.sum_triple_inv_cube_le`
- `PowerSeries.shiftSeries`, `PowerSeries.coeff_pow_shiftSeries_of_lt`, `PowerSeries.abs_coeff_pow_le_of_cubic_bound`
- `PowerSeries.weightedPartitions`, `PowerSeries.partitionLength`, `PowerSeries.fallingProd`, `PowerSeries.fallingProd_eq_factorial_mul_choose`, `PowerSeries.abs_ring_choose_le`, `PowerSeries.rpowCoeff`, `PowerSeries.rpowCoeff_one`, `PowerSeries.rpowCoeff_two`
- `PowerSeries.coeff_pow_shiftSeries_eq_sum_weightedPartitions`, `PowerSeries.rpowCoeff_eq_sum_coeff_pow`, `PowerSeries.analyticAt_rpow_of_pos`, `PowerSeries.coeff_taylorSeries_rpow_eq_rpowCoeff`
- `PowerSeries.abs_rpowCoeff_le_of_cubic_weight`, `PowerSeries.abs_rpowCoeff_le_cubic_plus_quad`
- `PowerSeries.rpowCoeff_half_one_add_X_two`, `PowerSeries.rpowCoeff_two_one_add_X_three`, `PowerSeries.not_exists_inv_mul_inv_le_div`, `PowerSeries.not_exists_inv_mul_inv_le_div_sq`

**Literature-linked results**

- *theorem, close match* — Proves inverse-power discrete convolution inequalities, partition Faa di Bruno formulas, and weighted formal composition majorants. (39 declarations; Constantine & Savits 1996)

**Sources**: [Krantz & Parks 2002](https://doi.org/10.1007/978-0-8176-8134-0), *A Primer of Real Analytic Functions*; [Constantine & Savits 1996](https://doi.org/10.1090/s0002-9947-96-01501-2), *A Multivariate Faà di Bruno Formula with Applications*


### Generalized Budan–Fourier Theorem

`PaperLib.Analysis.Analytic.GeneralizedBudanFourier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Analytic/GeneralizedBudanFourier.lean) · 59 public theorems · 13 definitions · 1,455 lines

Flags: 2 formalization caveats

This module formalizes the generalized Budan–Fourier theorem of Coste, Lajous-Loaeza, Lombardi, and Roy (2005) together with its classical derivative specialization and generalized-polynomial (Descartes-type) application under standard Lean axioms.

**Main declarations**

- `BudanFourier.signVariations_append_singleton_of_ne_zero`, `BudanFourier.signVariations_parity_of_ne_zero`, `BudanFourier.signVariations_drop_le`, `BudanFourier.signVariations_eq_of_nonzero_same_sign`, `BudanFourier.signVariations_cons_sign_diff`, `BudanFourier.signVariations_parity_append`: reusable `List.signVariations` lemmas.
- `BudanFourier.fDerivOp`, `BudanFourier.iterFDeriv`, `BudanFourier.IsPositiveSmoothSeq`, `BudanFourier.HasFDegree`: generalized differential operators and `f`-degree.
- `BudanFourier.fDerivSeq`, `BudanFourier.fDerivSignVar`, `BudanFourier.fDerivDrop`, `BudanFourier.fMultiplicity`, `BudanFourier.fRootCount`: sign-variation sequence, `f`-multiplicity, and weighted root count.
- `BudanFourier.generalized_budan_fourier`: the generalized Budan–Fourier theorem.
- `BudanFourier.fDerivSeq_const_one`: specialization `f _ _ = 1` to classical iterated derivatives.
- `BudanFourier.generalized_polynomial_hasFDegree`, `BudanFourier.generalized_polynomial_fDerivSignVar_small`, `BudanFourier.generalized_polynomial_fDerivSignVar_large`: generalized polynomials on `(0, ∞)`.

**Literature-linked results**

- *theorem, close match* — Proves the generalized Budan-Fourier theorem relating root multiplicities to generalized derivative sign-variation drops on real intervals. (59 declarations; Coste, Lajous-Loaeza, Lombardi & Roy 2005)

**Sources**: [Pólya & Szegő 1998](https://doi.org/10.1007/978-3-642-61905-2), *Problems and Theorems in Analysis II*; [Coste, Lajous-Loaeza, Lombardi & Roy 2005](https://doi.org/10.1016/j.jco.2004.11.003), *Generalized Budan–Fourier theorem and virtual roots*


### Local Commutative Algebra, Cotangent Duality, and One-Variable Valuation Theory of Analytic Germs

`PaperLib.Analysis.Analytic.GermRing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Analytic/GermRing.lean) · 63 public theorems · 12 definitions · 857 lines

Scalar algebra, local ring, integral domain, cotangent space, and one-variable discrete valuation and meromorphic fraction-field theory of `TauCeti.analyticGerms 𝕜 a` at `a ∈ E` over a nontrivially normed field `𝕜`. Radial convergence establishes the local-ring and domain properties without completeness or finite-dimensionality; over `ℝ` or `ℂ` in finite dimensions, Hadamard's lemma gives coordinate generation of `𝔪` and `𝔪 / 𝔪² ≃ₗ[𝕜] StrongDual 𝕜 E`; for `E = 𝕜`, Taylor expansion, the uniformizer `z - a`, and punctured restriction yield the DVR and meromorphic fraction field.

**Main declarations**

- `TauCeti.analyticGerms.instAlgebra`, `TauCeti.analyticGerms.eval`, `TauCeti.analyticGerms.pullbackAlgHom`, `TauCeti.analyticGerms.germFDeriv`, `TauCeti.analyticGerms.coordGerm`: algebra structure, evaluation, differential, and coordinates.
- `TauCeti.analyticGerms.isUnit_iff`, `TauCeti.analyticGerms.instIsLocalRing`, `TauCeti.analyticGerms.residueFieldEquiv`, `TauCeti.analyticGerms.residueFieldAlgEquiv`: units, local ring, and residue field isomorphisms.
- `AnalyticAt.eventuallyEq_zero_iff_forall_line`, `TauCeti.analyticGerms.instIsDomain`: radial line-identity principle and integral-domain structure over any nontrivially normed field.
- `TauCeti.analyticGerms.maximalIdeal_eq_span_coordGerm`, `TauCeti.analyticGerms.mem_maximalIdeal_sq_iff`, `TauCeti.analyticGerms.cotangentLinearEquiv`, `TauCeti.analyticGerms.finrank_cotangent`: coordinate generation and cotangent duality.
- `TauCeti.analyticGerms.taylorSeriesAlgHom`, `TauCeti.analyticGerms.uniformizer`, `TauCeti.analyticGerms.instIsDiscreteValuationRing`, `TauCeti.analyticGerms.toMeromorphicGerms`, `TauCeti.analyticGerms.fractionRingAlgEquivMeromorphicGerms`: Taylor embedding, DVR, and meromorphic fraction field.

**Literature-linked results**

- *theorem, close match* — Establishes local-ring, integral-domain, cotangent-duality, and one-variable discrete valuation properties of analytic germ algebras. (63 declarations; Krantz & Parks 2002)

**Sources**: Bourbaki 1989, *Commutative algebra. Chapters 1–7*; [Krantz & Parks 2002](https://doi.org/10.1007/978-0-8176-8134-0), *A Primer of Real Analytic Functions*


### Spatial Gevrey Regularity, Closure Properties, and Second-Order Recursion

`PaperLib.Analysis.Analytic.Gevrey.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Analytic/Gevrey/Basic.lean) · 20 public theorems · 4 definitions · 727 lines

This module develops spatial Gevrey regularity on real intervals, closure properties under addition, scalar multiplication, products, and strictly positive reciprocals, the second-order Gevrey recursion for singularly perturbed asymptotic expansions, and nontrivial positive and negative witnesses under standard Lean axioms.

**Main definitions**

- `PaperLib.Gevrey.IsSpatialGevreyOn`: spatial Gevrey-`s` regularity on a subset `S ⊆ ℝ`.
- `PaperLib.Gevrey.gevreyInvRho`: explicit reciprocal Gevrey rate constant.
- `PaperLib.Gevrey.gevreyRecK1`, `PaperLib.Gevrey.gevreyRecK2`: explicit step-growth and derivative-growth constants for the second-order Gevrey recursion.

**Main results**

- `PaperLib.Gevrey.IsSpatialGevreyOn.eLpNorm_iteratedDerivWithin_le`: `L^∞` and `L^2` derivative norm bounds on `Set.Icc a b` (`a < b`).
- `PaperLib.Gevrey.IsSpatialGevreyOn.add`, `PaperLib.Gevrey.IsSpatialGevreyOn.const_smul`, `PaperLib.Gevrey.IsSpatialGevreyOn.mul`, `PaperLib.Gevrey.IsSpatialGevreyOn.inv_explicit`, `PaperLib.Gevrey.IsSpatialGevreyOn.inv`: Gevrey algebra and reciprocal closure on `Set.Icc a b` (`a < b`, `1 ≤ s`) with explicit uniform constants `gevreyInvRho`.
- `PaperLib.Gevrey.gevrey_recursion`: second-order Gevrey recursion `u_{j+1} = B * u_j''` with explicit constants `gevreyRecK1`, `gevreyRecK2`.
- `PaperLib.Gevrey.isSpatialGevreyOn_exp_Icc` and `PaperLib.Gevrey.not_isSpatialGevreyOn_abs_Icc`: positive and negative non-vacuity witnesses for `IsSpatialGevreyOn` on nontrivial intervals.

**Literature-linked results**

- *theorem, related* — Supporting lemmas for Spatial Gevrey Regularity, Closure Properties, and Second-Order Recursion. (9 declarations; Boutet De Monvel & Krée 1967; Ferrari & Titi 1998; Braun, Meise & Taylor 1990)
- *theorem, related* — Theorems proved under standard Lean axioms in Spatial Gevrey Regularity, Closure Properties, and Second-Order Recursion. (11 declarations; Boutet De Monvel & Krée 1967; Ferrari & Titi 1998; Braun, Meise & Taylor 1990)

**Sources**: [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Rodino 1993](https://doi.org/10.1142/1550), *Linear Partial Differential Operators in Gevrey Spaces*; [Boutet De Monvel & Krée 1967](https://doi.org/10.5802/aif.258), *Pseudo-differential operators and Gevrey classes*; [Ferrari & Titi 1998](https://doi.org/10.1080/03605309808821336), *Gevrey regularity for nonlinear analytic parabolic equations*; [Braun, Meise & Taylor 1990](https://doi.org/10.1007/bf03322459), *Ultradifferentiable functions and Fourier analysis*


### Multi-Index Combinatorics, Gevrey Convolution, and Stechkin's Inequality

`PaperLib.Analysis.Analytic.Gevrey.MultiIndex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Analytic/Gevrey/MultiIndex.lean) · 58 public theorems · 4 definitions · 990 lines

This module develops multi-index combinatorics on finitely supported sequences `ℕ →₀ ℕ`, the Gevrey convolution estimate, finite and infinite multinomial identities, exponential tail-sum bounds for no-singleton multi-indices, and Stechkin's tail-summability inequality for nonnegative non-increasing `ℓ^p` sequences under standard Lean axioms.

**Main definitions**

- `PaperLib.Gevrey.order`, `PaperLib.Gevrey.factorial`, `PaperLib.Gevrey.choose`, `PaperLib.Gevrey.weightPow`: multi-index order `|ν|`, factorial `ν!`, binomial coefficient `choose ν μ`, and weighted power `β^ν`.

**Main results**

- `PaperLib.Gevrey.sum_choose_filter_order_eq`: generalized Vandermonde identity on `ℕ →₀ ℕ`.
- `PaperLib.Gevrey.gevrey_convolution`: Gevrey convolution estimate for `1 ≤ s`, `1 < η`.
- `PaperLib.Gevrey.sum_weightPow_div_factorial_finsuppAntidiag` and `PaperLib.Gevrey.tsum_weightPow_div_factorial_tail`: finite and tail-infinite multinomial identities.
- `PaperLib.Gevrey.sum_noOne_weightPow_div_factorial_le`: exponential upper bound on multi-index sums with no unit coordinate (`ν j ≠ 1`).
- `PaperLib.Gevrey.stechkin_inequality`: Stechkin's tail `ℓ^q` bound for nonnegative non-increasing `ℓ^p` sequences (`0 < p < q`).

**Literature-linked results**

- *theorem, related* — Supporting lemmas for Multi-Index Combinatorics, Gevrey Convolution, and Stechkin's Inequality. (25 declarations; Boutet De Monvel & Krée 1967; Ferrari & Titi 1998; Braun, Meise & Taylor 1990)
- *theorem, related* — Supporting lemmas for Multi-Index Combinatorics, Gevrey Convolution, and Stechkin's Inequality. (21 declarations; Boutet De Monvel & Krée 1967; Ferrari & Titi 1998; Braun, Meise & Taylor 1990)
- *theorem, related* — Theorems proved under standard Lean axioms in Multi-Index Combinatorics, Gevrey Convolution, and Stechkin's Inequality. (12 declarations; Boutet De Monvel & Krée 1967; Ferrari & Titi 1998; Braun, Meise & Taylor 1990)

**Sources**: [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Rodino 1993](https://doi.org/10.1142/1550), *Linear Partial Differential Operators in Gevrey Spaces*; [Boutet De Monvel & Krée 1967](https://doi.org/10.5802/aif.258), *Pseudo-differential operators and Gevrey classes*; [Ferrari & Titi 1998](https://doi.org/10.1080/03605309808821336), *Gevrey regularity for nonlinear analytic parabolic equations*; [Braun, Meise & Taylor 1990](https://doi.org/10.1007/bf03322459), *Ultradifferentiable functions and Fourier analysis*


### Parametric Gevrey Maps and Abstract Dimension Truncation

`PaperLib.Analysis.Analytic.Gevrey.Parametric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Analytic/Gevrey/Parametric.lean) · 27 public theorems · 6 definitions · 1,067 lines

This module develops anisotropic parametric Gevrey regularity on the countable parameter cube `[-1/2, 1/2]^ℕ`, finite-dimensional multivariate tail Taylor expansion, and the abstract dimension truncation theorem achieving the rate `s^(-2 / p + 1)` in both weak (dual) and strong (Bochner norm) forms.

**Main definitions**

- `PaperLib.Gevrey.IsParametricGevrey`: anisotropic `(s, β)`-Gevrey regularity on `paramCube`.
- `PaperLib.Gevrey.tailRay`: linear interpolation ray from `truncateParam s y` to `truncateParam M y`.
- `PaperLib.Gevrey.dimTruncOrder`, `PaperLib.Gevrey.dimTruncConstI`, `PaperLib.Gevrey.dimTruncConstII`, `PaperLib.Gevrey.dimTruncConst`: explicit Taylor truncation order `⌈1 / (1 - p)⌉` and positive dimension truncation constants.

**Main results**

- `PaperLib.Gevrey.IsParametricGevrey.comp_continuousLinearMap`, `PaperLib.Gevrey.IsParametricGevrey.tendsto_truncateParam`, `PaperLib.Gevrey.IsParametricGevrey.integrable`, `PaperLib.Gevrey.IsParametricGevrey.integrable_truncateParam`: linear map composition, anchored convergence of truncations, and Bochner integrability under `paramMeasure`.
- `PaperLib.Gevrey.tail_taylor_expansion`: finite-dimensional multivariate tail Taylor expansion with integral remainder.
- `PaperLib.Gevrey.dimTruncConst_pos`, `PaperLib.Gevrey.abstract_dimension_truncation_dual`, `PaperLib.Gevrey.abstract_dimension_truncation`: positivity of the truncation constant and abstract dimension truncation bounds in dual and Bochner norm forms.
- `PaperLib.Gevrey.isParametricGevrey_coord_zero`, `PaperLib.Gevrey.not_isParametricGevrey_abs_coord_zero`: positive and negative non-vacuity witnesses for `IsParametricGevrey`.

**Literature-linked results**

- *theorem, close match* — Supporting lemmas for Parametric Gevrey Maps and Abstract Dimension Truncation. (17 declarations; Boutet De Monvel & Krée 1967; Ferrari & Titi 1998; Braun, Meise & Taylor 1990)
- *theorem, close match* — Theorems proved under standard Lean axioms in Parametric Gevrey Maps and Abstract Dimension Truncation. (10 declarations; Boutet De Monvel & Krée 1967; Ferrari & Titi 1998; Braun, Meise & Taylor 1990)

**Sources**: [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Rodino 1993](https://doi.org/10.1142/1550), *Linear Partial Differential Operators in Gevrey Spaces*; [Boutet De Monvel & Krée 1967](https://doi.org/10.5802/aif.258), *Pseudo-differential operators and Gevrey classes*; [Ferrari & Titi 1998](https://doi.org/10.1080/03605309808821336), *Gevrey regularity for nonlinear analytic parabolic equations*; [Braun, Meise & Taylor 1990](https://doi.org/10.1007/bf03322459), *Ultradifferentiable functions and Fourier analysis*


### Parameter Cube, Product Measure, and Finite-Section Calculus

`PaperLib.Analysis.Analytic.Gevrey.ParametricCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Analytic/Gevrey/ParametricCalculus.lean) · 53 public theorems · 11 definitions · 743 lines

This module builds the foundational measure-theoretic and differential-calculus infrastructure on the countable unit parameter cube `[-1/2, 1/2]^ℕ`.

**Main definitions**

- `PaperLib.Gevrey.paramCube`, `PaperLib.Gevrey.finParamCube`, `PaperLib.Gevrey.paramSection`, `PaperLib.Gevrey.truncateParam`: the countable parameter cube `[-1/2, 1/2]^ℕ`, its `m`-dimensional finite cube, finite-coordinate sections, and dimension-`s` coordinate truncation.
- `PaperLib.Gevrey.paramCoordMeasure`, `PaperLib.Gevrey.paramMeasure`: the uniform probability measure on `[-1/2, 1/2]` and its countable product probability measure on `[-1/2, 1/2]^ℕ`.
- `PaperLib.Gevrey.paramCoordDeriv`, `PaperLib.Gevrey.paramCoordIterDeriv`, `PaperLib.Gevrey.paramPartialDeriv`: coordinate and mixed partial derivatives on `paramCube`.
- `PaperLib.Gevrey.HasSmoothParamSections`: smooth finite-coordinate sections on `finParamCube m`.

**Main results**

- `PaperLib.Gevrey.paramMeasure_paramCube`, `PaperLib.Gevrey.integral_id_paramCoordMeasure`, `PaperLib.Gevrey.integral_coord_paramMeasure`, `PaperLib.Gevrey.integral_weightPow_mul_truncate_eq_zero`: full measure on `paramCube`, centeredness of the coordinate and product measures, and product-measure cancellation for multi-indices with a unit exponent in `[s, M)`.
- `PaperLib.Gevrey.HasSmoothParamSections.coordDeriv`, `PaperLib.Gevrey.HasSmoothParamSections.coordIterDeriv`, `PaperLib.Gevrey.HasSmoothParamSections.partialDeriv`: closure of smooth finite-coordinate sections under coordinate and mixed partial differentiation.
- `PaperLib.Gevrey.paramCoordDeriv_comm`, `PaperLib.Gevrey.paramPartialDeriv_add_single_one`, `PaperLib.Gevrey.paramPartialDeriv_comp_continuousLinearMap`: Schwarz commutativity, multi-index stepping, and commutation with continuous linear maps.

**Literature-linked results**

- *theorem, related* — Supporting lemmas for Parameter Cube, Product Measure, and Finite-Section Calculus. (25 declarations; Boutet De Monvel & Krée 1967; Ferrari & Titi 1998; Braun, Meise & Taylor 1990)
- *theorem, related* — Supporting lemmas for Parameter Cube, Product Measure, and Finite-Section Calculus. (16 declarations; Boutet De Monvel & Krée 1967; Ferrari & Titi 1998; Braun, Meise & Taylor 1990)
- *theorem, related* — Theorems proved under standard Lean axioms in Parameter Cube, Product Measure, and Finite-Section Calculus. (12 declarations; Boutet De Monvel & Krée 1967; Ferrari & Titi 1998; Braun, Meise & Taylor 1990)

**Sources**: [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Rodino 1993](https://doi.org/10.1142/1550), *Linear Partial Differential Operators in Gevrey Spaces*; [Boutet De Monvel & Krée 1967](https://doi.org/10.5802/aif.258), *Pseudo-differential operators and Gevrey classes*; [Ferrari & Titi 1998](https://doi.org/10.1080/03605309808821336), *Gevrey regularity for nonlinear analytic parabolic equations*; [Braun, Meise & Taylor 1990](https://doi.org/10.1007/bf03322459), *Ultradifferentiable functions and Fourier analysis*


### Gevrey Formal Power Series and Shrinking-Radius Criteria

`PaperLib.Analysis.Analytic.Gevrey.PowerSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Analytic/Gevrey/PowerSeries.lean) · 58 public theorems · 3 definitions · 1,154 lines

This module develops logarithmic growth equivalences for `Asymptotics.IsGevreySeries`, univariate and multivariate Gevrey formal power series over $\mathbb{C}$ (`PaperLib.PowerSeries.IsGevreyPowerSeries` and `PaperLib.MvPowerSeries.IsGevreyMvPowerSeries`), homogeneous slice supremum characterizations, algebraic and differential closure, coordinate permutation invariance, even-support invariance, shrinking-radius KAM criteria for weighted $\ell^1$ and polydisk $\ell^1$ approximations, and nontrivial sharpness and super-Gevrey witnesses.

**Main definitions**

- `PaperLib.PowerSeries.IsGevreyPowerSeries`: Gevrey-$\alpha$ predicate for univariate formal power series over $\mathbb{C}$.
- `PaperLib.MvPowerSeries.IsGevreyMvPowerSeries`: Gevrey-$\alpha$ predicate for multivariate formal power series over $\mathbb{C}$ in `Fin d` variables.
- `PaperLib.MvPowerSeries.homogSupNorm`: degree-$n$ homogeneous slice supremum norm $\sup_{|m| = n} \|f_m\|$ of a multivariate formal power series.

**Main results**

- **Logarithmic growth equivalences (`PaperLib.Asymptotics`)**: `PaperLib.Asymptotics.factorial_rpow_le_exp_mul_log`, `PaperLib.Asymptotics.exp_mul_log_le_exp_pow_mul_factorial_rpow`, `PaperLib.Asymptotics.isGevreySeries_iff_exp_mul_log`, `PaperLib.Asymptotics.isGevreySeries_iff_pow_exp_mul_log`, `PaperLib.Asymptotics.isGevreySeries_Add_one_factorial_smul_iff`.
- **Shrinking-radius sequence criterion (`PaperLib.Asymptotics`)**: `PaperLib.Asymptotics.mul_three_halves_pow_le_of_floor_rec`, `PaperLib.Asymptotics.three_halves_pow_le_of_floor_rec`, `PaperLib.Asymptotics.exists_pow_exp_mul_log_of_shrinking_radius`, `PaperLib.Asymptotics.isGevreySeries_of_shrinking_radius`.
- **Univariate Gevrey power series (`PaperLib.PowerSeries`)**: `PaperLib.PowerSeries.isGevreyPowerSeries_iff`, `PaperLib.PowerSeries.isGevreyPowerSeries_iff_exp_mul_log`, `PaperLib.PowerSeries.isGevreyPowerSeries_iff_pow_exp_mul_log`, `PaperLib.PowerSeries.isGevreySeries_constantCoeff_iterate_derivative_iff`, algebraic and differential closure (`mono`, `zero`, `C`, `X`, `polynomial`, `add`, `neg`, `sub`, `smul`, `mul`, `derivative`), `PaperLib.PowerSeries.isGevreyPowerSeries_even_iff_pow_exp_mul_log`, `PaperLib.PowerSeries.isGevreyPowerSeries_of_hasWeightedL1_shrinking`, and univariate sharpness / super-Gevrey witnesses.
- **Multivariate Gevrey power series (`PaperLib.MvPowerSeries`)**: `PaperLib.MvPowerSeries.isGevreyMvPowerSeries_iff`, `PaperLib.MvPowerSeries.isGevreyMvPowerSeries_iff_exp_mul_log`, `PaperLib.MvPowerSeries.isGevreyMvPowerSeries_iff_isGevreySeries_homogSupNorm`, `PaperLib.MvPowerSeries.isGevreyMvPowerSeries_iff_pow_exp_mul_log_of_norm_constantCoeff_le_one`, `PaperLib.MvPowerSeries.isGevreyMvPowerSeries_iff_pow_exp_mul_log_of_constantCoeff_eq_zero`, algebraic, differential, and coordinate-reindexing closure (`mono`, `zero`, `C`, `X`, `add`, `neg`, `sub`, `smul`, `pderiv`, `renameEquiv`), `PaperLib.MvPowerSeries.isGevreyMvPowerSeries_of_hasPolydiskL1_shrinking`, and multivariate sharpness / super-Gevrey witnesses.

**Literature-linked results**

- *theorem, close match* — Supporting lemmas for Gevrey Formal Power Series and Shrinking-Radius Criteria. (11 declarations; Boutet De Monvel & Krée 1967; Ferrari & Titi 1998; Braun, Meise & Taylor 1990)
- *theorem, close match* — Theorems proved under standard Lean axioms in Gevrey Formal Power Series and Shrinking-Radius Criteria. (25 declarations; Boutet De Monvel & Krée 1967; Ferrari & Titi 1998; Braun, Meise & Taylor 1990)
- *theorem, close match* — Theorems proved under standard Lean axioms in Gevrey Formal Power Series and Shrinking-Radius Criteria. (22 declarations; Boutet De Monvel & Krée 1967; Ferrari & Titi 1998; Braun, Meise & Taylor 1990)

**Sources**: [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Rodino 1993](https://doi.org/10.1142/1550), *Linear Partial Differential Operators in Gevrey Spaces*; [Boutet De Monvel & Krée 1967](https://doi.org/10.5802/aif.258), *Pseudo-differential operators and Gevrey classes*; [Ferrari & Titi 1998](https://doi.org/10.1080/03605309808821336), *Gevrey regularity for nonlinear analytic parabolic equations*; [Braun, Meise & Taylor 1990](https://doi.org/10.1007/bf03322459), *Ultradifferentiable functions and Fourier analysis*


### Global Łojasiewicz Exponents at Infinity for Polynomial Maps

`PaperLib.Analysis.Analytic.GlobalLojasiewicz.Exponent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Analytic/GlobalLojasiewicz/Exponent.lean) · 30 public theorems · 3 definitions · 777 lines

This module defines the total degree `PaperLib.MvPolynomial.polyMapDeg` of a finite family of multivariate polynomials, the global Łojasiewicz growth-at-infinity condition `PaperLib.MvPolynomial.HasLojasiewiczInfBound`, and the global Łojasiewicz exponent at infinity `PaperLib.MvPolynomial.lojasiewiczInfExponent`, and proves Płoski's exact formula for polynomially invertible mappings over nontrivially normed fields.

**Main declarations**

- `PaperLib.MvPolynomial.polyMapDeg`, `PaperLib.MvPolynomial.polyMapDeg_def`, `PaperLib.MvPolynomial.le_polyMapDeg`, `PaperLib.MvPolynomial.polyMapDeg_le_iff`, `PaperLib.MvPolynomial.exists_totalDegree_eq_polyMapDeg`: total degree of a finite polynomial family `F : ι → MvPolynomial σ K`.
- `PaperLib.MvPolynomial.HasLojasiewiczInfBound`, `PaperLib.MvPolynomial.hasLojasiewiczInfBound_def`, `PaperLib.MvPolynomial.HasLojasiewiczInfBound.mono`, `PaperLib.MvPolynomial.lojasiewiczInfExponent`, `PaperLib.MvPolynomial.lojasiewiczInfExponent_def`: Łojasiewicz growth bounds at infinity and the global Łojasiewicz exponent at infinity with respect to the product sup norm on `σ → K` and `ι → K`.
- `PaperLib.MvPolynomial.norm_eval_le`, `PaperLib.MvPolynomial.norm_eval_polyMap_le`: polynomial growth upper bounds in terms of coefficient `ℓ¹` norms and `PaperLib.MvPolynomial.polyMapDeg`.
- `PaperLib.MvPolynomial.one_le_polyMapDeg_of_isPolyInverse`, `PaperLib.MvPolynomial.hasLojasiewiczInfBound_inv_polyMapDeg_of_isPolyInverse`, `PaperLib.MvPolynomial.le_inv_polyMapDeg_of_hasLojasiewiczInfBound`, `PaperLib.MvPolynomial.lojasiewiczInfExponent_eq_inv_polyMapDeg_of_isPolyInverse`, `PaperLib.MvPolynomial.hasLojasiewiczInfBound_iff_le_inv_polyMapDeg_of_isPolyInverse`: Płoski's formula `lojasiewiczInfExponent F = ((polyMapDeg G : ℝ))⁻¹` for mutually inverse polynomial maps `F, G : Fin n → MvPolynomial (Fin n) K` (`n ≥ 1`) over any nontrivially normed field `K`.
- `PaperLib.MvPolynomial.lojasiewiczInfExponent_C_mul_X`, `PaperLib.MvPolynomial.lojasiewiczInfExponent_X`, `PaperLib.MvPolynomial.not_hasLojasiewiczInfBound_zero`, `PaperLib.MvPolynomial.lojasiewiczInfExponent_zero_eq_zero`, `PaperLib.MvPolynomial.hasLojasiewiczInfBound_fin_zero`, `PaperLib.MvPolynomial.not_bddAbove_setOf_hasLojasiewiczInfBound_fin_zero`, `PaperLib.MvPolynomial.lojasiewiczInfExponent_shear_fin2`, `PaperLib.MvPolynomial.not_hasLojasiewiczInfBound_shear_fin2_one`, `PaperLib.MvPolynomial.isPolyInverse_triangular_fin3`, `PaperLib.MvPolynomial.polyMapDeg_triangular_fin3_inv_eq_four`, `PaperLib.MvPolynomial.lojasiewiczInfExponent_triangular_fin3`: base cases, zero-dimensional sharpness, quadratic shear witness, and degree-asymmetric triangular witness.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Global Łojasiewicz Exponents at Infinity for Polynomial Maps. (25 declarations; D'Acunto & Kurdyka 2005; Cygan, Krasiński & Tworzewski 1999; Kurdyka & Spodzieja 2014)
- *theorem, close match* — Theorems proved under standard Lean axioms in Global Łojasiewicz Exponents at Infinity for Polynomial Maps. (5 declarations; D'Acunto & Kurdyka 2005; Cygan, Krasiński & Tworzewski 1999; Kurdyka & Spodzieja 2014)

**Sources**: [Bochnak, Coste & Roy 1998](https://doi.org/10.1007/978-3-662-03718-8), *Real Algebraic Geometry*; [Basu, Pollack & Roy 2003](https://doi.org/10.1007/978-3-662-05355-3), *Algorithms in Real Algebraic Geometry*; [D'Acunto & Kurdyka 2005](https://doi.org/10.4064/ap87-0-5), *Explicit bounds for the Łojasiewicz exponent in the gradient inequality for polynomials*; [Cygan, Krasiński & Tworzewski 1999](https://doi.org/10.1007/s002220050304), *Separation of algebraic sets and the Łojasiewicz exponent of polynomial mappings*; [Kurdyka & Spodzieja 2014](https://doi.org/10.1090/s0002-9939-2014-12061-2), *Separation of real algebraic sets and the Łojasiewicz exponent*


### Division of Real-Analytic Functions Along Affine Coordinate Hyperplanes

`PaperLib.Analysis.Analytic.HyperplaneDivision` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Analytic/HyperplaneDivision.lean) · 15 public theorems · 2 definitions · 424 lines

Flags: 1 formalization caveat

This module establishes the coordinate-hyperplane division theorem for real-analytic maps `h : E × ℝ → F` into a real Banach space `F` (with `E` an arbitrary real normed space, possibly infinite-dimensional). When `h` is real-analytic at `(x, y₀)` and vanishes along the slice `{(x', y₀)}` near `x`, the piecewise hyperplane quotient `RealAnalytic.hyperplaneQuot h y₀` (equal to `(p.2 - y₀)⁻¹ • h p` for `p.2 ≠ y₀` and to the vertical partial derivative `fderiv ℝ (fun t : ℝ ↦ h (p.1, t)) y₀ 1` on `p.2 = y₀`) is again real-analytic at `(x, y₀)` and factors `h` near `(x, y₀)` via `h p = (p.2 - y₀) • q p`.

**Main definitions**

- `RealAnalytic.hyperplaneQuot`: piecewise coordinate-hyperplane quotient of `h : E × ℝ → F` along `{p | p.2 = y₀}`.

**Main results**

- `RealAnalytic.hyperplaneQuot_def`, `RealAnalytic.hyperplaneQuot_self`, `RealAnalytic.hyperplaneQuot_of_eq`, `RealAnalytic.hyperplaneQuot_of_ne`: unfolding and piecewise evaluation API for `RealAnalytic.hyperplaneQuot`.
- `RealAnalytic.smul_hyperplaneQuot_of_eq_zero`, `RealAnalytic.eqOn_hyperplaneQuot_of_continuousOn`: pointwise factorization and uniqueness among continuous quotients on `U ×ˢ S`.
- `AnalyticAt.hyperplaneQuot_of_vanish`: local analyticity and factorization near `(x, y₀)`.
- `AnalyticOnNhd.hyperplaneQuot`, `AnalyticOnNhd.existsUnique_hyperplane_div`, `AnalyticOnNhd.existsUnique_hyperplane_div_Ioo`, `AnalyticOnNhd.hyperplane_div_iff`, `AnalyticOnNhd.hyperplane_div_iff_Ioo`: global analyticity, existence, uniqueness, and factorization equivalence on open product domains and open interval slabs `U ×ˢ Ioo L₁ L₃`.
- `RealAnalytic.existsUnique_hyperplane_div_x_mul_sin`, `RealAnalytic.not_exists_continuousOn_hyperplane_div_const_one`, `RealAnalytic.exists_discontinuous_hyperplane_div_ne_quot`: positive evaluation on `ℝ × ℝ` and sharpness counterexamples on `ℝ ×ˢ Ioo (-1) 1` and `ℝ × ℝ`.

**Literature-linked results**

- *theorem, close match* — Proves local and open-set real-analyticity and uniqueness of hyperplane-vanishing factorizations, together with discontinuous counterexamples. (15 declarations; Krantz & Parks 2002)

**Sources**: [Hörmander 1973](https://doi.org/10.1016/s0924-6509(08)x7016-3), *An Introduction to Complex Analysis in Several Variables*; [Krantz & Parks 2002](https://doi.org/10.1007/978-0-8176-8134-0), *A Primer of Real Analytic Functions*


### Multivariate Analytic Implicit Power Series, Cauchy Bounds, and Algebraicity

`PaperLib.Analysis.Analytic.ImplicitPowerSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Analytic/ImplicitPowerSeries.lean) · 24 public theorems · 6 definitions · 1,468 lines

This module develops the local analytic implicit function theorem in multivariate power series around `(0, 0)` and `(0, y₀)` over `ℂ`, together with Cauchy coefficient bounds, algebraicity propagation for polynomial and algebraic equations, and concrete witnesses.

**Main declarations**

- `Complex.mvSeriesEval`, `Complex.bivarSeriesEval`
- `Complex.summable_bivarSeries_of_norm_le`, `Complex.differentiableOn_bivarSeriesEval`, `Complex.differentiableAt_bivarSeriesEval_zero`, `Complex.analyticAt_bivarSeriesEval_zero`, `Complex.fderiv_bivarSeriesEval_zero_inr`, `Complex.fderiv_bivarSeriesEval_zero_inr_apply`, `Complex.isInvertible_fderiv_bivarSeriesEval_zero_inr`
- `Complex.exists_mvPowerSeries_implicit_zero`, `Complex.exists_mvPowerSeries_implicit_shifted`, `Complex.exists_mvPowerSeries_implicit_polynomial`
- `Complex.exists_mvPowerSeries_implicit_sqrt_two`, `Complex.expLinearCoeff`, `Complex.summable_norm_expLinearCoeff`, `Complex.bivarSeriesEval_expLinearCoeff`, `Complex.exists_rational_entire_implicit_transcendental`

**Literature-linked results**

- *theorem, close match* — Proves multivariate complex implicit power-series existence, Cauchy bounds, and algebraicity propagation for polynomial equations. (24 declarations; Krantz & Parks 2002)

**Sources**: [Hörmander 1973](https://doi.org/10.1016/s0924-6509(08)x7016-3), *An Introduction to Complex Analysis in Several Variables*; [Krantz & Parks 2002](https://doi.org/10.1007/978-0-8176-8134-0), *A Primer of Real Analytic Functions*


### Formal Multilinear Reversion, Cauchy Majorants, and Banach-Space Inverse Born Series

`PaperLib.Analysis.Analytic.InverseSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Analytic/InverseSeries.lean) · 67 public theorems · 10 definitions · 1,446 lines

Flags: 2 formalization caveats

Given `p : FormalMultilinearSeries 𝕜 E F` between normed spaces over a nontrivially normed field `𝕜` and `L : F →L[𝕜] E` acting as a linear inverse, left/right inverse, or regularized pseudoinverse of `p 1`, this module develops the algebraic reversion calculus and quantitative Banach-space convergence theory of the formal inverse (Born) series (Moskow--Schotland 2008, 2019; Hoskins--Schotland 2022):

1. `positiveTupleCompositions n m` enumerates positive `n`-tuples summing to `m`, in bijection (`compositionLengthEquiv`) with length-`n` elements of `Composition m`.
2. `p.inverseSeries L` recursively reverts `p` along `L`, and `p.inverseSeriesTerm L m y` satisfies the degreewise Moskow--Schotland recurrence.
3. `p.inverseSeries L` factors through `(L.compFormalMultilinearSeries p).inverseSeries id`, giving right-inverse, left-inverse, and two-sided formal composition identities.
4. `reversionMajorant C M` satisfies a sharp uniform partial-sum bound at `moskowSchotlandRadius C M > hoskinsSchotlandRadius C M > 0`, giving Banach-space summability, geometric tail bounds, forward-operator specializations, and local exact reconstruction.
5. Explicit scalar witnesses establish reversion of the centered geometric series on `(-1, 1)` and divergence of the extremal series for every `y > moskowSchotlandRadius C M`.

**Main declarations**

- `FormalMultilinearSeries.positiveTupleCompositions`, `FormalMultilinearSeries.compositionLengthEquiv`
- `FormalMultilinearSeries.inverseSeries`, `FormalMultilinearSeries.inverseSeriesTerm`, `FormalMultilinearSeries.inverseSeriesTerm_of_two_le`
- `FormalMultilinearSeries.inverseSeries_apply_eq_compFormalMultilinearSeries`, `FormalMultilinearSeries.comp_inverseSeries_of_right_inv`, `FormalMultilinearSeries.inverseSeries_id_comp_of_left_inv`
- `FormalMultilinearSeries.reversionMajorant`, `FormalMultilinearSeries.moskowSchotlandRadius`, `FormalMultilinearSeries.hoskinsSchotlandRadius`, `FormalMultilinearSeries.sum_reversionMajorant_mul_moskowSchotlandRadius_pow_le`, `FormalMultilinearSeries.summable_inverseSeriesTerm_of_le_moskowSchotlandRadius`, `FormalMultilinearSeries.norm_tsum_sub_sum_inverseSeriesTerm_le`, `FormalMultilinearSeries.tsum_inverseSeriesTerm_eq`
- `FormalMultilinearSeries.centeredGeometricSeries`, `FormalMultilinearSeries.extremalMajorantSeries`, `FormalMultilinearSeries.not_summable_extremalMajorantSeries_of_moskowSchotlandRadius_lt`

**Literature-linked results**

- *theorem, close match* — Proves positivity and strict radius improvements of hoskinsSchotlandRadius and establishes inverse-series summability below the Hoskins-Schotland threshold. (6 declarations; Hoskins & Schotland 2022)
- *theorem, close match* — Proves algebraic reversion composition identities, Cauchy majorant bounds, norm summability up to moskowSchotlandRadius, and extremal non-summability sharpness. (61 declarations; Moskow & Schotland 2008)

**Sources**: [Krantz & Parks 2002](https://doi.org/10.1007/978-0-8176-8134-0), *A Primer of Real Analytic Functions*; [Moskow & Schotland 2008](https://doi.org/10.1088/0266-5611/24/6/065005), *Convergence and stability of the inverse scattering series for diffuse waves*; [Hoskins & Schotland 2022](https://doi.org/10.1088/1361-6420/ac661f), *Analysis of the inverse Born series: an approach through geometric function theory*


### Descent of Real Analyticity Along Closed Isometric Linear Embeddings

`PaperLib.Analysis.Analytic.IsometricDescent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Analytic/IsometricDescent.lean) · 2 public theorems · 0 definitions · 131 lines

This module proves that real analyticity of a curve `F : ℝ → H` into a real Banach space `H` descends across any closed isometric linear embedding `ι : H →L[ℝ] C` whenever `ι (F ε) = G ε` holds locally for a real-analytic curve `G : ℝ → C`, under standard Lean axioms.

**Main declarations**

- `AnalyticAt.of_isometry_comp`: pointwise descent of real analyticity along `ι : H →L[ℝ] C`.
- `AnalyticOnNhd.of_isometry_comp`: open-set descent of real analyticity along `ι : H →L[ℝ] C`.

**Literature-linked results**

- *theorem, close match* — Proves descent of real-analyticity at a point and on open sets across closed isometric linear Banach-space embeddings. (2 declarations; Krantz & Parks 2002)

**Sources**: Trèves 1967, *Topological vector spaces, distributions and kernels*; [Krantz & Parks 2002](https://doi.org/10.1007/978-0-8176-8134-0), *A Primer of Real Analytic Functions*


### Analytic--Logarithmic Independence, Punctured Domains, and Zero-Measure Pullbacks

`PaperLib.Analysis.Analytic.Logarithmic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Analytic/Logarithmic.lean) · 12 public theorems · 0 definitions · 784 lines

This module establishes foundational analytic, topological, and measure-theoretic lemmas for functions combining real-analytic radial powers with logarithmic terms:

1. **Analytic--logarithmic linear independence at $0^+$**:
- `AnalyticAt.eventuallyEq_zero_of_sum_log_pow_eq_zero`: if $\sum_{j=0}^d P_j(h) (\log h)^j = 0$ on $(0, \varepsilon)$ with each $P_j$ real-analytic at $0$, then every $P_j$ vanishes identically in a neighborhood of $0$.
- `AnalyticAt.not_eventually_quadratic_log_abs`: non-cancellation of quadratic relations $W(h)^2 = C(h) W(h) + D(h)$ on right or left neighborhoods of $0$ for $W(h) = h^{2k}(A(h) \log |h| + B(h))$ with $A(0) \neq 0$.
2. **Punctured connected open domains and off-center radial analyticity**:
- `isConnected_open_sdiff_finite`: removing a finite set $S$ from a connected open set $O$ in a finite-dimensional real normed space of dimension at least $2$ leaves $O \setminus S$ connected.
- `analyticOnNhd_norm_sq_sub`, `AnalyticOnNhd.comp_norm_sq_sub`, `analyticOnNhd_polyharmonicKernel_even`, `analyticOnNhd_tpsLaplacian`: off-center real analyticity of $x \mapsto \|x - y\|^2$, radial compositions $x \mapsto g(\|x - y\|^2)$, even polyharmonic spline kernels, and their radial Laplacians on $E \setminus \{y\}$.
3. **Zero-measure pullbacks and product-measure helpers**:
- `AnalyticOnNhd.measure_setOf_eq_zero_sdiff_finite`: Haar-measure zero-set theorem on punctured connected open sets $O \setminus S$.
- `AnalyticOnNhd.finite_preimage_of_deriv_ne_zero` and `AnalyticOnNhd.volume_Ioo_preimage_eq_zero_of_component_ne_zero`: finiteness of point preimages and zero Lebesgue measure of pullbacks along regular real-analytic curves.
- `MeasureTheory.Measure.prod_null_of_ae_slice_null` and `MeasureTheory.Measure.absolutelyContinuous_pi_fin`: Fubini null-slice and finite product absolute-continuity helpers.

**Main declarations**

- `AnalyticAt.eventuallyEq_zero_of_sum_log_pow_eq_zero`
- `AnalyticAt.not_eventually_quadratic_log_abs`
- `isConnected_open_sdiff_finite`
- `analyticOnNhd_norm_sq_sub`
- `AnalyticOnNhd.comp_norm_sq_sub`
- `analyticOnNhd_polyharmonicKernel_even`
- `analyticOnNhd_tpsLaplacian`
- `AnalyticOnNhd.measure_setOf_eq_zero_sdiff_finite`
- `AnalyticOnNhd.finite_preimage_of_deriv_ne_zero`
- `AnalyticOnNhd.volume_Ioo_preimage_eq_zero_of_component_ne_zero`
- `MeasureTheory.Measure.prod_null_of_ae_slice_null`
- `MeasureTheory.Measure.absolutelyContinuous_pi_fin`

**Literature-linked results**

- *theorem, close match* — Proves linear independence of real-analytic radial powers against logarithmic terms, polyharmonic kernel analyticity, and zero-measure pullback lemmas. (12 declarations; Krantz & Parks 2002)

**Sources**: Taylor 2011, *Partial differential equations I. Basic theory*; [Krantz & Parks 2002](https://doi.org/10.1007/978-0-8176-8134-0), *A Primer of Real Analytic Functions*


### Multivariate Faà di Bruno Formula and Touchard Polynomial Weight Identity

`PaperLib.Analysis.Analytic.MultivariateChainRule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Analytic/MultivariateChainRule.lean) · 7 public theorems · 4 definitions · 1,344 lines

This module establishes the multivariate Faà di Bruno formula for higher coordinate partial derivatives of smooth compositions between finite-dimensional coordinate spaces over real or complex normed fields (`[NontriviallyNormedField 𝕜] [IsRCLikeNormedField 𝕜]`), together with the Touchard polynomial identity for Constantine--Savits factorial weights, under standard Lean axioms (Constantine and Savits, *Trans. Amer. Math. Soc.* 348 (1996), 503--520):

- **Multivariate Faà di Bruno Formula**: `MultiIndex.partialDerivVec_comp_faaTables` expands `partialDerivVec 𝕜 α (f ∘ g) x` over multiplicity tables `M ∈ faaTables α m`, while `MultiIndex.partialDerivVec_comp_constantineSavits` and `MultiIndex.partialDerivVec_comp_constantineSavits_scalar` transport the expansion across the support-sorting bijection to rectangular Constantine--Savits block partitions.
- **Touchard Polynomial Weight Identity and Rectangular Sharpness Witness**: `MultiIndex.sum_constantineSavits_eq_touchardBellPoly`, `MultiIndex.sum_constantineSavits_eq_touchardBellPoly_rat`, and `MultiIndex.sum_constantineSavits_eq_touchardBellPoly_algebra` evaluate the total Constantine--Savits factorial weight sum to `Combinatorics.touchardBellPoly α.degree m`, and `MultiIndex.exists_rectangular_constantineSavits_witness` exhibits a rectangular (`k = 2`, `m = 1`) mixed-partial witness demonstrating sharpness of the `Fin α.degree` block-index length and active threshold range.

**Main declarations**

- `MultiIndex.partialDerivVec_comp_faaTables`, `MultiIndex.partialDerivVec_comp_constantineSavits`, `MultiIndex.partialDerivVec_comp_constantineSavits_scalar`.
- `MultiIndex.sum_constantineSavits_eq_touchardBellPoly`, `MultiIndex.sum_constantineSavits_eq_touchardBellPoly_rat`, `MultiIndex.sum_constantineSavits_eq_touchardBellPoly_algebra`.
- `MultiIndex.exists_rectangular_constantineSavits_witness`.

**Literature-linked results**

- *theorem, close match* — Establishes the multivariate Faa di Bruno composition formula for higher partial derivatives and Touchard-Bell polynomial weight identities. (7 declarations; Constantine & Savits 1996)

**Sources**: [Krantz & Parks 2002](https://doi.org/10.1007/978-0-8176-8134-0), *A Primer of Real Analytic Functions*; [Constantine & Savits 1996](https://doi.org/10.1090/s0002-9947-96-01501-2), *A Multivariate Faà di Bruno Formula with Applications*


### Multivariate Pascal Recurrence and Coordinate Partial-Derivative Leibniz Rules

`PaperLib.Analysis.Analytic.MultivariateLeibniz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Analytic/MultivariateLeibniz.lean) · 5 public theorems · 0 definitions · 344 lines

This module establishes the coordinate multi-index Pascal recurrence and the multivariate Leibniz rule for continuous bilinear pairings, scalar-vector products, and scalar products on finite-dimensional coordinate spaces $\mathbb{K}^d$ over real or complex normed fields (`[NontriviallyNormedField 𝕜] [IsRCLikeNormedField 𝕜]`) under standard Lean axioms:

- `MultiIndex.choose_single_add`: coordinatewise Pascal recurrence splitting `MultiIndex.choose (Pi.single i 1 + α) β` into `α.choose β` plus (when `1 ≤ β i`) `α.choose (β - Pi.single i 1)`.
- `MultiIndex.partialDerivVec_clm2`: multivariate Leibniz rule for any continuous bilinear map `B : E₁ →L[𝕜] E₂ →L[𝕜] F` applied to $C^{|\alpha|}$ maps `f` and `g` at a point `x`.
- `MultiIndex.partialDerivVec_smul_fun` and `MultiIndex.partialDerivVec_mul`: specializations to pointwise scalar-vector multiplication `f y • g y` and scalar multiplication `f y * g y`, together with the bivariate mixed-partial witness `MultiIndex.exists_partialDerivVec_mul_witness`.

**Main declarations**

- `MultiIndex.choose_single_add`.
- `MultiIndex.partialDerivVec_clm2`, `MultiIndex.partialDerivVec_smul_fun`, `MultiIndex.partialDerivVec_mul`.
- `MultiIndex.exists_partialDerivVec_mul_witness`.

**Literature-linked results**

- *theorem, close match* — Proves multi-index Pascal recurrences and multivariate Leibniz rules for bilinear pairings, scalar-vector products, and pointwise products. (5 declarations; Constantine & Savits 1996)

**Sources**: Rudin 1991, *Functional Analysis*; [Constantine & Savits 1996](https://doi.org/10.1090/s0002-9947-96-01501-2), *A Multivariate Faà di Bruno Formula with Applications*


### Multivariate Leibniz Calculus, Polynomials, and Exponentials

`PaperLib.Analysis.Analytic.MultivariatePolyExp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Analytic/MultivariatePolyExp.lean) · 46 public theorems · 3 definitions · 1,278 lines

This module develops multivariate coordinate differentiation (`partialDerivVec`) for products, multivariate complex polynomials, and complex exponential plane waves over `ℝ`, `ℂ`, and general `[NontriviallyNormedField 𝕜]` / `[IsRCLikeNormedField 𝕜]` coordinate spaces under standard Lean axioms:

- Smoothness preservation (`ContDiffAt.partialDerivVec_of_le`, `ContDiffAt.partialDerivVec_add`, `ContDiffAt.partialDerivVec_top`, `ContDiff.partialDerivVec_of_le`, `ContDiff.partialDerivVec_top`), multi-index additivity (`MultiIndex.partialDerivVec_add_index`), and constant left/right multiplication (`MultiIndex.partialDerivVec_const_mul`, `MultiIndex.partialDerivVec_mul_const`).
- The multidimensional Leibniz rule (`MultiIndex.partialDerivVec_mul_alg`, `MultiIndex.partialDerivVec_fun_mul`) over any commutative normed algebra `[NormedCommRing 𝔸] [NormedAlgebra 𝕜 𝔸]`: `partialDerivVec 𝕜 α (f * g) x = ∑ β ∈ MultiIndex.iicFinset α, (α.choose β : 𝔸) * ...`.
- Coordinate evaluation `MvPolynomial.polyEvalFun` of `MvPolynomial (Fin d) ℂ` on `Fin d → 𝕜`, its `@[simp]` algebra, $C^\omega$-smoothness (`MvPolynomial.contDiff_polyEvalFun`), injectivity (`MvPolynomial.polyEvalFun_injective`), and exact differentiation in terms of `MvPolynomial.hasseDeriv` (`MvPolynomial.partialDerivVec_polyEvalFun`, `MvPolynomial.partialDerivVec_polyEvalFun_monomial`).
- The complex exponential plane wave `Complex.expDot x₀ 𝕜 x = exp (I * ∑ j, x₀ j * x j)`, its nonvanishing and smoothness (`Complex.expDot_ne_zero`, `Complex.expDot_zero`, `Complex.contDiff_expDot`), exact differentiation (`Complex.partialDerivVec_expDot`), and combined polynomial-exponential differentiation (`Complex.partialDerivVec_expDot_mul_polyEvalFun`).
- Concrete non-vacuity and regularity-sharpness witnesses on `Fin 2 → ℝ` and `Fin 2 → ℂ`.

**Main declarations**

- `ContDiffAt.partialDerivVec_of_le`, `ContDiffAt.partialDerivVec_add`, `ContDiffAt.partialDerivVec_top`, `ContDiff.partialDerivVec_of_le`, `ContDiff.partialDerivVec_top`
- `MultiIndex.partialDerivVec_sub`, `MultiIndex.partialDerivVec_add_index`, `MultiIndex.partialDerivVec_const_mul`, `MultiIndex.partialDerivVec_mul_const`, `MultiIndex.partialDerivVec_mul_alg`, `MultiIndex.partialDerivVec_fun_mul`
- `MvPolynomial.polyEvalFun`, `MvPolynomial.polyEvalFun_def`, `MvPolynomial.contDiff_polyEvalFun`, `MvPolynomial.polyEvalFun_injective`, `MvPolynomial.fderiv_polyEvalFun_single`, `MvPolynomial.partialDerivVec_polyEvalFun`, `MvPolynomial.partialDerivVec_polyEvalFun_monomial`, `MvPolynomial.partialDerivVec_polyEvalFun_monomial_equiv`
- `Complex.expDot`, `Complex.expDot_def`, `Complex.expDot_ne_zero`, `Complex.expDot_zero`, `Complex.expDot_zero_left`, `Complex.expDot_add`, `Complex.contDiff_expDot`, `Complex.fderiv_expDot_single`, `Complex.partialDerivVec_expDot`, `Complex.partialDerivVec_expDot_mul_polyEvalFun`
- `MultiIndex.leibniz_mul_coords_real`, `MultiIndex.leibniz_mul_coords_complex`, `MultiIndex.exists_not_leibniz_of_not_contDiffAt_real`, `Complex.partialDerivVec_expDot_witness_real`, `Complex.partialDerivVec_expDot_witness_complex`, `Complex.partialDerivVec_expDot_mul_poly_witness_complex`

**Literature-linked results**

- *theorem, close match* — Establishes multi-index coordinate partial derivative laws for smooth products, multivariate polynomials, and exponential plane waves. (46 declarations; Rudin 1991)

**Sources**: [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; Rudin 1991, *Functional Analysis*


### Real-Analytic Nemytskii Composition Operators on `C(K, ℝ)`

`PaperLib.Analysis.Analytic.NemytskiiContinuousMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Analytic/NemytskiiContinuousMap.lean) · 7 public theorems · 2 definitions · 534 lines

Flags: 1 formalization caveat

This module establishes real-analyticity and Fréchet differentiability of the Nemytskii (superposition) operator `v ↦ f ∘ v` on the Banach algebra `C(K, ℝ)` of continuous real-valued functions on any compact topological space `K`, together with the existence of a real-analytic antiderivative on an open interval enlarging a compact interval `[m, M]`.

**Main definitions**

- `PaperLib.ContinuousMap.nemytskii`: the Nemytskii operator `v ↦ f ∘ v` on `C(K, ℝ)`, falling back to `0` when `f ∘ v` is not continuous.

**Main results**

- `PaperLib.ContinuousMap.analyticAt_nemytskii`: if `f : ℝ → ℝ` is real-analytic at `w x` for every `x : K`, then `PaperLib.ContinuousMap.nemytskii f` is real-analytic at `w ∈ C(K, ℝ)`.
- `PaperLib.ContinuousMap.hasFDerivAt_nemytskii`: under the same hypothesis, the Fréchet derivative of `PaperLib.ContinuousMap.nemytskii f` at `w` is multiplication by `PaperLib.ContinuousMap.nemytskii (deriv f) w`.
- `PaperLib.AnalyticOnNhd.exists_open_Ioo_antideriv`: if `f : ℝ → ℝ` is real-analytic on an open set `U` containing `[m, M]`, then `s ↦ ∫ r in m..s, f r` is real-analytic on an open interval `(m - δ, M + δ) ⊆ U` with derivative `f`.
- All proofs use only the standard Lean axioms.

**Literature-linked results**

- *theorem, close match* — Proves real-analyticity and Frechet differentiability of the Nemytskii operator on C(K, R) and existence of open-interval analytic antiderivatives. (7 declarations; Deimling 1985)

**Sources**: Rudin 1991, *Functional Analysis*; [Deimling 1985](https://doi.org/10.1007/978-3-662-00547-7), *Nonlinear Functional Analysis*


### Scalar Complexification, Coordinate Partial Derivatives, and Constant-Rank Factorization

`PaperLib.Analysis.Analytic.PartialDeriv` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Analytic/PartialDeriv.lean) · 44 public theorems · 15 definitions · 1,428 lines

This module provides the finite-dimensional coordinate differentiation, scalar-embedding, real-analytic complexification, real-slice identity, and constant-rank holomorphic factorization tools used to pass between real-analytic maps on $\mathbb{R}^d$ and holomorphic maps on open neighborhoods in $\mathbb{C}^d$.

**Main definitions**

- `cplxEmbed`, `cplxEmbedCLM`, `cplxEmbedSymm`, `cplxEmbedSymmCLM`: canonical isometric ring embedding $\mathbb{K} \hookrightarrow \mathbb{C}$ for `[RCLike 𝕜]` together with its continuous $\mathbb{R}$-linear retraction $\mathbb{C} \to \mathbb{K}$.
- `ofRealPi`, `ofRealPiCLM`: isometric real-slice inclusion $\mathbb{R}^d \hookrightarrow \mathbb{C}^d$.
- `MultiIndex.coordList`, `MultiIndex.coordFun`, `partialDerivVec`: canonical coordinate index sequence of length `α.degree` and multi-index coordinate partial derivative $\partial^\alpha f = D^{|\alpha|} f(x)(e_{\sigma(0)}, \dots, e_{\sigma(|\alpha|-1)})$.

**Main results**

- `cplxEmbed_apply`, `cplxEmbed_re`, `cplxEmbed_im`, `cplxEmbed_ofReal`, `cplxEmbedCLM_apply`, `norm_cplxEmbed`, `cplxEmbed_injective`, `cplxEmbedSymm_apply`, `cplxEmbedSymmCLM_apply`, `cplxEmbedSymm_cplxEmbed`, `cplxEmbed_cplxEmbedSymm`, `norm_cplxEmbedSymm_le`, `cplxEmbedSymm_mul_cplxEmbed`, `cplxEmbedSymm_ofReal`: basic algebraic and norm API for `cplxEmbed` and `cplxEmbedSymm`.
- `ofRealPi_apply`, `ofRealPiCLM_apply`, `ofRealPi_zero`, `ofRealPi_add`, `ofRealPi_sub`, `ofRealPi_smul`, `ofRealPi_single`, `norm_ofRealPi`, `dist_ofRealPi`, `isometry_ofRealPi`, `continuous_ofRealPi`, `ofRealPi_injective`: algebraic and metric API for `ofRealPi`.
- `MultiIndex.card_coordFun_eq`, `partialDerivVec_def`, `partialDerivVec_zero`, `partialDerivVec_congr_of_eventuallyEq`, `partialDerivVec_zero_fun`, `partialDerivVec_add`, `partialDerivVec_neg`, `partialDerivVec_smul`, `partialDerivVec_single_add`, `partialDerivVec_eq_ofReal`: multiplicity, germ invariance, linearity, differentiation step, and holomorphic-extension compatibility of `partialDerivVec`.
- `partialDerivVec_eq_factorial_smul_holomorphicTaylorCoeff`, `norm_partialDerivVec_le_of_bound`, `norm_partialDerivVec_real_le_of_bound`: exact combinatorial bridge $\partial^\alpha F(c) = \alpha! \, c_\alpha(F, c)$ to `Complex.holomorphicTaylorCoeff` and Cauchy derivative bounds.
- `PaperLib.Analysis.Analytic.exists_complexification_of_analyticAt`, `PaperLib.Analysis.Analytic.exists_real_complexification_of_analyticAt`: complexification of real-analytic maps into a complex Banach space and into $\mathbb{C}^e$.
- `PaperLib.Analysis.Analytic.analyticOnNhd_eqOn_zero_of_realSlice`: multivariable identity theorem from the totally real slice $\mathbb{R}^d \subset \mathbb{C}^d$.
- `PaperLib.Analysis.Analytic.finrank_range_le_of_realSlice_finrank_le`, `PaperLib.Analysis.Analytic.holomorphic_constant_rank_factor`: complex Jacobian rank propagation from the real slice and local constant-rank holomorphic factorization.

**Literature-linked results**

- *theorem, close match* — Proves embedding isometries, holomorphic Taylor-coefficient identifications, and coordinate Cauchy bounds for partial derivatives. (39 declarations; Hörmander 1973)
- *theorem, exact match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.Analytic.PartialDeriv: real-analytic complexification, real-slice identity, and constant-rank holomorphic factorization. (5 declarations; Baouendi & Treves 1984; Diederich & Fornaess 1978)

**Sources**: [Krantz & Parks 2002](https://doi.org/10.1007/978-0-8176-8134-0), *A Primer of Real Analytic Functions*; [Hörmander 1973](https://doi.org/10.1016/s0924-6509(08)x7016-3), *An Introduction to Complex Analysis in Several Variables*; [Łojasiewicz 1991](https://doi.org/10.1007/978-3-0348-7617-9), *Introduction to Complex Analytic Geometry*; [Baouendi & Treves 1984](https://doi.org/10.1215/s0012-7094-84-05105-6), *About the holomorphic extension of CR functions on real hypersurfaces in complex space*; [Diederich & Fornaess 1978](https://doi.org/10.2307/1971120), *Pseudoconvex Domains with Real-Analytic Boundary*


### Analytic Shift Uniqueness and Non-Affine Translation Rigidity

`PaperLib.Analysis.Analytic.ShiftUniqueness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Analytic/ShiftUniqueness.lean) · 32 public theorems · 0 definitions · 691 lines

This module develops derivative and Taylor-coefficient characterizations of non-affine analytic functions on `ℝ` or `ℂ`, together with local and connected-domain translation rigidity theorems. If a real- or complex-analytic map `f : 𝕜 → F` on `𝕜` is non-affine, then `iteratedDeriv 2 f` vanishes nowhere identically, so `deriv f` is locally injective at some point `x₀`, forcing `0` to be an isolated point of the shift-invariance subgroup `{δ : 𝕜 | ∀ x, deriv f (x + δ) = deriv f x}`. Consequently, any two continuous shift maps `g, g' : E → 𝕜` on a connected set `U ⊆ E` that agree at one point `y₀ ∈ U` and make `x ↦ f (x + g y) - f (x + g' y)` locally constant in `x` for each `y ∈ U` must coincide identically on `U`.

**Main declarations**

- `AnalyticOnNhd.exists_affine_eqOn_iff_forall_iteratedDeriv_two_eq_zero`: on an open connected domain `U ⊆ 𝕜`, an analytic function `f : 𝕜 → F` is affine on `U` iff `iteratedDeriv 2 f = 0` on `U`.
- `AnalyticOnNhd.exists_affine_eq_iff_forall_iteratedDeriv_two_eq_zero`, `AnalyticOnNhd.not_exists_affine_eq_iff_exists_iteratedDeriv_two_ne_zero`: global affine and non-affine criteria via `iteratedDeriv 2 f`.
- `AnalyticOnNhd.eqOn_affine_of_isOpen_of_forall_iteratedDeriv_eq_zero`, `AnalyticOnNhd.eqOn_affine_of_forall_iteratedDeriv_eq_zero`, `AnalyticOnNhd.exists_affine_eqOn_iff_forall_iteratedDeriv_eq_zero`, `AnalyticOnNhd.exists_affine_eq_iff_forall_iteratedDeriv_eq_zero`, `AnalyticOnNhd.not_exists_affine_eq_iff_exists_iteratedDeriv_ne_zero`: single-point higher derivative characterizations of affine and non-affine analytic maps.
- `AnalyticOnNhd.exists_mul_add_eq_iff_forall_iteratedDeriv_two_eq_zero`, `AnalyticOnNhd.not_exists_mul_add_eq_iff_exists_iteratedDeriv_two_ne_zero`, `AnalyticOnNhd.exists_mul_add_eq_iff_forall_iteratedDeriv_eq_zero`, `AnalyticOnNhd.not_exists_mul_add_eq_iff_exists_iteratedDeriv_ne_zero`, `AnalyticOnNhd.not_exists_mul_eq_iff_not_exists_mul_add_eq`: scalar `a * x + b` and linear `a * x` (`f 0 = 0`) characterizations.
- `AnalyticAt.coeff_taylorSeries_eq_iteratedDeriv_div`, `AnalyticAt.coeff_taylorSeries_eq_zero_iff_iteratedDeriv_eq_zero`, `AnalyticOnNhd.exists_mul_add_eq_iff_forall_coeff_taylorSeries_eq_zero`, `AnalyticOnNhd.not_exists_mul_add_eq_iff_exists_coeff_taylorSeries_ne_zero`, `AnalyticOnNhd.not_exists_mul_eq_iff_exists_coeff_taylorSeries_ne_zero`: formal Taylor series (`TauCeti.taylorSeries`) non-affinity criteria.
- `AnalyticOnNhd.exists_point_eventually_deriv_add_ne`, `AnalyticOnNhd.exists_pos_eq_of_eventually_shift_sub_const`: local derivative separation and local shift rigidity for non-affine analytic functions.
- `AnalyticOnNhd.eqOn_of_eventually_shift_sub_const`, `AnalyticOnNhd.eqOn_of_shift_sub_const`, `AnalyticOnNhd.eqOn_of_isOpen_shift_sub_eq`, `AnalyticOnNhd.eq_of_shift_eq_add`, `AnalyticOnNhd.eq_and_eq_zero_of_shift_eq_add`, `AnalyticOnNhd.eq_of_shift_eq_add_of_not_mul_add`, `AnalyticOnNhd.eq_of_shift_eq_add_of_coeff_taylorSeries_ne_zero`: connected-domain and full-space shift uniqueness theorems.
- `AnalyticOnNhd.cubic_shift_rigidity_witness`, `AnalyticOnNhd.not_exists_cubic_shift_eq_add_witness`, `AnalyticOnNhd.affine_shift_nonunique_witness`, `AnalyticOnNhd.sin_shift_nonunique_without_anchor_witness`, `AnalyticOnNhd.sin_shift_nonunique_disconnected_witness`: positive cubic witness and negative sharpness witnesses for non-affinity, base-point agreement, and connectedness.

**Literature-linked results**

- *theorem, close match* — Proves higher-derivative characterizations of affine analytic maps and connected-domain translation rigidity under shift equations. (32 declarations; Rudin 1987)

**Sources**: [Krantz & Parks 2002](https://doi.org/10.1007/978-0-8176-8134-0), *A Primer of Real Analytic Functions*; Rudin 1987, *Real and Complex Analysis*


### Analytic Poincaré Lemma and Compatible Square-Root First-Order PDE Systems

`PaperLib.Analysis.Analytic.SquareRootPDE` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Analytic/SquareRootPDE.lean) · 33 public theorems · 8 definitions · 1,488 lines

Real-analytic local theory of two-dimensional closed $1$-forms, $\sigma$-odd potential factorizations, and compatible square-root PDE systems $\partial_x \alpha = F(x, \alpha)$, $(\partial_y \alpha)^2 = G(x, \alpha)$ near a singular point $(x_0, \alpha_0)$ with $F(x_0, \alpha_0) = G(x_0, \alpha_0) = 0$.

**Main declarations**

- `IsClosedOneForm2DOn`, `poincarePotential2D`, `hasDerivAt_poincarePotential2D_fst`, `hasDerivAt_poincarePotential2D_snd`, `analyticAt_poincarePotential2D`, `oddPotentialFactor`, `oddPotentialSq`, `analyticAt_oddPotentialFactor`, `analyticAt_oddPotentialSq`, `mul_oddPotentialFactor_eq_integral`
- `IsSquareRootPDESolOn`, `frobeniusIntegrabilityCoeff`, `IsCompatibleSquareRootPairAt`, `IsCompatibleSquareRootPairAt.exists_unique_analyticAt_sol`, `IsCompatibleSquareRootPairAt.yIndep_sol`, `IsCompatibleSquareRootPairAt.eventuallyEq_or_eventuallyEq_yIndep`
- `IsCompatibleSquareRootPairAt.deriv_fst_at_base`, `deriv_snd_at_base`, `deriv2_fst_at_base`, `deriv2_fst_snd_at_base`, `deriv2_snd_at_base`, `eventually_quadratic_bounds`, `isStrictLocalMin_at_base`, `not_isLocalExtr_of_G_pos`
- `isCompatibleSquareRootPairAt_quadratic_model`, `not_isCompatibleSquareRootPairAt_zero`, `not_isSquareRootPDESolOn_zero_const`

**Literature-linked results**

- *theorem, close match* — Proves local analytic Poincare potential existence, Frobenius integrability criteria, and unique analytic solutions for compatible square-root PDE systems. (33 declarations; Krantz & Parks 2002)

**Sources**: Taylor 2011, *Partial differential equations I. Basic theory*; [Krantz & Parks 2002](https://doi.org/10.1007/978-0-8176-8134-0), *A Primer of Real Analytic Functions*


### Parametric Pettis and Bochner Integration of Real-Analytic Maps on Star-Shaped Domains

`PaperLib.Analysis.Analytic.StarShapedIntegral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Analytic/StarShapedIntegral.lean) · 35 public theorems · 3 definitions · 553 lines

Flags: 1 formalization caveat

Banach-space parametric Pettis and Bochner integration of real-analytic maps along segments in domains star-shaped at `0`, under standard Lean axioms: Cauchy multilinear series characterization (`AnalyticAt.iff_exists_multilinear_series_bound`, `AnalyticOnNhd.iff_exists_multilinear_series_bound`, `AnalyticOnNhd.iff_exists_ball_subset_multilinear_series_bound`), compact Cauchy estimate (`AnalyticOnNhd.exists_uniform_iteratedFDeriv_bound_of_isCompact`), interval Pettis integral and Bochner–Pettis–Dunford bridge (`MeasureTheory.HasIntervalPettisIntegral`, `MeasureTheory.IsIntervalPettisIntegrable`, `MeasureTheory.intervalPettisIntegral`), star-shaped parametric analyticity (`AnalyticOnNhd.setIntegral_Ioo_smul`, `AnalyticOnNhd.intervalPettisIntegral_smul`), integral second-order Taylor remainders (`ContDiffOn.eq_taylor_two_add_integral_Ioo`, `ContDiffOn.eq_taylor_two_add_integral_Icc`), and a concrete witness on `(-3, 1)` beyond the origin disk of convergence.

**Public declarations** (extracted from source; the module docstring lists none)

`AnalyticAt.iff_exists_multilinear_series_bound`, `iff_exists_multilinear_series_bound`, `iff_exists_ball_subset_multilinear_series_bound`, `exists_uniform_iteratedFDeriv_bound_of_isCompact`, `HasIntervalPettisIntegral`, `hasIntervalPettisIntegral_def`, `hasIntervalPettisIntegral_iff`, `IsIntervalPettisIntegrable`, `isIntervalPettisIntegrable_def`, `isIntervalPettisIntegrable_iff`, `intervalPettisIntegral`, `intervalPettisIntegral_of_not_integrable`, `HasIntervalPettisIntegral.isIntervalPettisIntegrable`, `HasIntervalPettisIntegral.isDunfordIntegrable_restrict`, `isIntervalPettisIntegrable_iff_hasPettisExpectation_restrict`, `HasIntervalPettisIntegral.unique`, `IsIntervalPettisIntegrable.hasIntervalPettisIntegral`, `HasIntervalPettisIntegral.intervalPettisIntegral_eq`, `IsIntervalPettisIntegrable.apply_intervalPettisIntegral`, `intervalPettisIntegral_eq_pettisExpectation_restrict`, `IntegrableOn.hasIntervalPettisIntegral`, `IntegrableOn.isIntervalPettisIntegrable`, `IntegrableOn.intervalPettisIntegral_eq`, `integrableOn_smul_comp_line`, `integrableOn_Icc_smul_comp_line`, `hasIntervalPettisIntegral_smul_comp_line`, `isIntervalPettisIntegrable_smul_comp_line`, `intervalPettisIntegral_smul_comp_line_eq`, `setIntegral_Ioo_smul`, `setIntegral_Icc_smul`, `intervalPettisIntegral_smul`, `setIntegral_Ioo_smul_of_starConvex`, `intervalPettisIntegral_smul_of_starConvex`, `setIntegral_Ioo_one_sub_smul`, `setIntegral_Icc_one_sub_smul`, `ContDiffOn.eq_taylor_two_add_integral_Ioo`, `ContDiffOn.eq_taylor_two_add_integral_Icc`, `AnalyticOnNhd.analyticOnNhd_setIntegral_one_sub_smul_inv_sub`

**Literature-linked results**

- *theorem, close match* — Proves interval Pettis-Dunford integrability equivalences and Pettis integrability along line segments in star-shaped analytic domains. (21 declarations; Pettis 1938)
- *theorem, close match* — Proves Cauchy multilinear series bounds, Bochner star-shaped line-integral identities, and real-analyticity of parametric Taylor remainder integrals. (14 declarations; Krantz & Parks 2002)

**Sources**: Conway 1990, *A Course in Functional Analysis*; [Pettis 1938](https://doi.org/10.1090/s0002-9947-1938-1501970-8), *On Integration in Vector Spaces*; [Krantz & Parks 2002](https://doi.org/10.1007/978-0-8176-8134-0), *A Primer of Real Analytic Functions*


### Intrinsic Algebra, Regular Level Sets, Tangent Spaces, and Transversality on Submanifolds

`PaperLib.Analysis.Analytic.Submanifold` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Analytic/Submanifold.lean) · 33 public theorems · 2 definitions · 908 lines

We develop the intrinsic algebraic, differential, and intersection theory of coordinate analytic submanifolds `S ⊆ 𝕜ⁿ` of dimension `d ≤ n` over a nontrivially normed field `𝕜` (`TauCeti.IsAnalyticSubmanifold`):

1. Algebraic and coordinate closure laws for `TauCeti.AnalyticOnSubmanifold`, the scalar `𝕜`-subalgebra `TauCeti.IsAnalyticSubmanifold.subalgebra`, and the preconnected identity principle over `RCLike` fields.
2. The intrinsic tangent space `TauCeti.submanifoldTangentSpace 𝕜 d S x`, unconditional chart independence, the linear slice criterion, exact dimension `d`, and local set-germ invariance.
3. Over complete `𝕜`, the analytic regular-value submersion theorem, the kernel tangent-space formula on regular fibers, transverse intersections, and concrete witnesses in `ℝ²` and `ℝ³`.

**Main declarations**

- `TauCeti.IsAnalyticSubmanifold.analyticOnSubmanifold_const`, `analyticOnSubmanifold_id`, `analyticOnSubmanifold_proj`, `analyticOnSubmanifold_pi_iff`, `analyticOnSubmanifold_sum`, `analyticOnSubmanifold_prod`, `TauCeti.IsAnalyticSubmanifold.subalgebra`, `TauCeti.AnalyticOnSubmanifold.add`, `neg`, `sub`, `const_smul`, `smul`, `mul`, `pow`, `inv`, `div`: intrinsic algebraic operations and scalar `𝕜`-subalgebra.
- `TauCeti.IsAnalyticSubmanifold.eqOn_zero_of_isPreconnected_of_eventuallyEq`, `TauCeti.IsAnalyticSubmanifold.eqOn_of_isPreconnected_of_eventuallyEq`: preconnected identity principle.
- `TauCeti.submanifoldTangentSpace`, `TauCeti.IsAnalyticChart.submanifoldTangentSpace_eq_range`, `TauCeti.IsAnalyticChart.mem_submanifoldTangentSpace_iff`, `TauCeti.IsAnalyticSubmanifold.finrank_submanifoldTangentSpace`, `TauCeti.submanifoldTangentSpace_congr_of_eventuallyEq`: intrinsic tangent space API.
- `TauCeti.isAnalyticSubmanifold_setOf_eq_of_surjective_fderiv`, `TauCeti.submanifoldTangentSpace_setOf_eq_of_surjective_fderiv`: regular-value submersion theorem and kernel tangent-space formula.
- `TauCeti.IsAnalyticSubmanifold.le_add_of_sup_tangentSpace_eq_top`, `TauCeti.IsAnalyticSubmanifold.inter_of_sup_tangentSpace_eq_top`, `TauCeti.IsAnalyticSubmanifold.submanifoldTangentSpace_inter_of_sup_eq_top`, `TauCeti.exists_transverse_coordPlanes_finThree_real`, `TauCeti.exists_nontransverse_parabola_axis_finTwo_real`: transverse intersections and witnesses.

**Literature-linked results**

- *theorem, close match* — Proves algebraic closure, preconnected identity principles, regular-value submanifold criteria, and transverse intersection theorems. (33 declarations; Krantz & Parks 2002)

**Sources**: [Hörmander 1973](https://doi.org/10.1016/s0924-6509(08)x7016-3), *An Introduction to Complex Analysis in Several Variables*; [Krantz & Parks 2002](https://doi.org/10.1007/978-0-8176-8134-0), *A Primer of Real Analytic Functions*


### Taylor Series Calculus, Higher-Order Hadamard Remainders, and Root-of-Unity Decompositions

`PaperLib.Analysis.Analytic.TaylorHadamard` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Analytic/TaylorHadamard.lean) · 30 public theorems · 0 definitions · 804 lines

Extending `PaperLib.Analysis.Analytic.GermRing` and `TauCeti.Analysis.Analytic.{TaylorSeries,IntervalIntegral,Hadamard}`, this module proves:

1. **Formal Taylor series calculus**: linearity, finite sums/products, germ-injectivity, divided-difference shift, unit/reciprocal laws, and formal-vs-analytic derivative comparison for `TauCeti.taylorSeries f a` in `PowerSeries A`.
2. **Weighted parametric integrals and higher-order Hadamard remainders**: analyticity of bounded scalar-weighted segment integrals, order-`k` multivariate Taylor--Hadamard remainder factorizations over `ℝ` or `ℂ`, and the `k`-th power maximal-ideal jet criterion in `TauCeti.analyticGerms 𝕜 c`.
3. **Root-of-unity and reflection factorizations**: `List.TFAE` equivalence between cyclic equivariance, arithmetic-progression vanishing of Taylor coefficients, and lacunary monomial factorizations `f z = (z - a) ^ r • g ((z - a) ^ N)`, with parity `iff`s and `ℝ` examples.

**Main declarations**

- `TauCeti.taylorSeries_zero`, `TauCeti.taylorSeries_one`, `TauCeti.taylorSeries_neg`, `TauCeti.taylorSeries_sub`, `TauCeti.taylorSeries_smul`, `TauCeti.taylorSeries_sum`, `TauCeti.taylorSeries_prod`, `TauCeti.taylorSeries_eq_const_add_X_mul_dslope`
- `AnalyticAt.taylorSeries_eq_zero_iff`, `AnalyticAt.taylorSeries_eq_taylorSeries_iff`, `TauCeti.isUnit_taylorSeries_iff`, `AnalyticAt.isUnit_taylorSeries_iff_exists_analyticAt_mul_eq_one`, `AnalyticAt.taylorSeries_inv_mul`, `AnalyticAt.mul_taylorSeries_inv`, `AnalyticAt.taylorSeries_inv`
- `TauCeti.nsmul_coeff_succ_taylorSeries_eq_coeff_deriv_of_eventually`, `AnalyticAt.nsmul_coeff_succ_taylorSeries_eq_coeff_deriv`, `TauCeti.derivative_taylorSeries_of_eventually`, `AnalyticAt.derivative_taylorSeries`
- `HasFPowerSeriesOnBall.intervalIntegral_smul_comp`, `AnalyticAt.intervalIntegral_smul_comp`, `HasFPowerSeriesAt.exists_analyticAt_sub_partialSum_eq`, `AnalyticAt.ofAnalyticAt_mem_span_coord_pow_iff`, `AnalyticAt.ofAnalyticAt_mem_maximalIdeal_pow_iff`
- `AnalyticAt.tfae_rootOfUnity_equivariant`, `AnalyticAt.eventually_comp_two_mul_sub_eq_iff`, `AnalyticAt.eventually_comp_two_mul_sub_eq_neg_iff`

**Literature-linked results**

- *theorem, close match* — Proves formal Taylor-series algebra/unit criteria, higher-order Hadamard remainder bounds, and root-of-unity equivariant factorizations for analytic germs. (30 declarations; Krantz & Parks 2002)

**Sources**: Bourbaki 1989, *Commutative algebra. Chapters 1–7*; [Krantz & Parks 2002](https://doi.org/10.1007/978-0-8176-8134-0), *A Primer of Real Analytic Functions*


### Weighted Banach Algebras of Formal Power Series, Inductive Limits, DVRs, and Nuclear Embeddings

`PaperLib.Analysis.Analytic.WeightedPowerSeries.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Analytic/WeightedPowerSeries/Basic.lean) · 89 public theorems · 14 definitions · 1,446 lines

Flags: 3 formalization caveats

This module develops weighted $\ell^1$ Banach algebras of formal power series over $\mathbb{C}$, monotone inductive and projective subalgebras inside `PowerSeries ℂ`, local-ring and discrete valuation ring criteria via quasinilpotency of the indeterminate `X` and shift-division, and the nuclear Cauchy–Schwarz embedding from weighted $\ell^2$ spaces into weighted $\ell^1$ spaces.

**Main declarations**

- **Submultiplicative weight sequences**: `PaperLib.PowerSeries.IsSubmultiplicativeWeight`, `PaperLib.PowerSeries.weightRatio`, `PaperLib.PowerSeries.w_eq_prod_weightRatio`, and the ratio-to-root limit `PaperLib.PowerSeries.tendsto_rpow_inv_zero_of_tendsto_weightRatio_zero`.
- **Weighted $\ell^1$ Banach algebra**: `PaperLib.PowerSeries.HasWeightedL1`, `PaperLib.PowerSeries.weightedL1Norm`, `PaperLib.PowerSeries.weightedPowerSeriesSubalgebra`, `PaperLib.PowerSeries.WeightedPowerSeries`, its `NormedCommRing`, `NormOneClass`, `NormedAlgebra ℂ`, and `CompleteSpace` instances, Neumann-series invertibility `PaperLib.PowerSeries.WeightedPowerSeries.isUnit_of_norm_sub_one_lt_one`, continuous monotone inclusions `PaperLib.PowerSeries.WeightedPowerSeries.weightedPowerSeriesIncl`, and fixed-level locality `PaperLib.PowerSeries.WeightedPowerSeries.isUnit_of_constantCoeff_ne_zero_of_tendsto_root_zero` / `PaperLib.PowerSeries.WeightedPowerSeries.isLocalRing_weightedPowerSeries_of_tendsto_root_zero`.
- **Inductive and projective limit subalgebras & DVR structure**: `PaperLib.PowerSeries.inductiveWeightedSubalgebra`, `PaperLib.PowerSeries.projectiveWeightedSubalgebra`, `PaperLib.PowerSeries.inductiveWeightedSubalgebra_le_projectiveWeightedSubalgebra`, `PaperLib.PowerSeries.isLocalRing_inductiveWeightedSubalgebra`, `PaperLib.PowerSeries.exists_eq_X_mul_inductiveWeightedSubalgebra`, `PaperLib.PowerSeries.irreducible_X_inductiveWeightedSubalgebra`, `PaperLib.PowerSeries.exists_eq_X_pow_mul_unit_inductiveWeightedSubalgebra`, and `PaperLib.PowerSeries.isDiscreteValuationRing_inductiveWeightedSubalgebra`.
- **Weighted $\ell^2$ spaces and nuclear $\ell^2 \to \ell^1$ embedding**: `PaperLib.PowerSeries.HasWeightedL2`, `PaperLib.PowerSeries.weightedL2NormSq`, `PaperLib.PowerSeries.hasWeightedL1_of_hasWeightedL2`, and `PaperLib.PowerSeries.weightedL1Norm_le_sqrt_mul_sqrt_weightedL2NormSq`.
- **Concrete witnesses**: the factorial weight family `PaperLib.PowerSeries.factorialWeight` yielding a genuine DVR instance `PaperLib.PowerSeries.isDiscreteValuationRing_inductiveFactorialSubalgebra` and a nuclear $\ell^2 \to \ell^1$ witness, together with the constant-weight Wiener algebra counterexample `PaperLib.PowerSeries.not_isUnit_one_sub_X_constOne` and `PaperLib.PowerSeries.not_isLocalRing_weightedPowerSeries_constOne`.

**Sources**: [Kaniuth 2009](https://doi.org/10.1007/978-0-387-72476-8), *A Course in Commutative Banach Algebras*; [Dales 2001](https://doi.org/10.1093/oso/9780198500131.001.0001), *Banach Algebras and Automatic Continuity*; [Hibschweiler & MacGregor 2008](https://doi.org/10.1090/conm/454), *Banach Spaces of Analytic Functions*; [Grabiner 1975](https://doi.org/10.2307/2373659), *Weighted Shifts and Banach Algebras of Power Series*; [Bierstedt & Summers 1993](https://doi.org/10.1017/s1446788700036983), *Biduals of weighted Banach spaces of analytic functions*; [Bonet, Domański, Lindström & Taskinen 1998](https://doi.org/10.1017/s1446788700001336), *Composition operators between weighted Banach spaces of analytic functions*


### Differential Calculus, Substitution Bounds, and Quantitative Inversion in Weighted Power Series

`PaperLib.Analysis.Analytic.WeightedPowerSeries.Calculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Analytic/WeightedPowerSeries/Calculus.lean) · 75 public theorems · 3 definitions · 1,406 lines

Flags: 2 formalization caveats

This module develops formal differential calculus, shrinking-radius Cauchy derivative estimates, jet seminorms, order-$M$ tail decay and truncation contractivity, formal substitution norm estimates, and quantitative Neumann-series inversion on weighted $\ell^1$ and polydisk $\ell^1$ Banach algebras of formal power series under standard Lean axioms.

**Main declarations**

- **Formal chain rules and mixed partial derivatives (`PaperLib.MvPowerSeries`)**: `PaperLib.MvPowerSeries.pderiv_powerSeries_subst`, `PaperLib.MvPowerSeries.pderiv_mvPowerSeries_subst` (complementing `PowerSeries.pderiv_subst` and `MvPowerSeries.pderiv_subst`), `PaperLib.MvPowerSeries.mixedPartial`, `PaperLib.MvPowerSeries.coeff_mixedPartial`, `PaperLib.MvPowerSeries.constantCoeff_mixedPartial`, `PaperLib.MvPowerSeries.mixedPartial_zero`, `PaperLib.MvPowerSeries.mixedPartial_single_one`, `PaperLib.MvPowerSeries.mixedPartial_add_index`, `PaperLib.MvPowerSeries.mixedPartial_comm`, and linearity (`PaperLib.MvPowerSeries.mixedPartial_add`, `PaperLib.MvPowerSeries.mixedPartial_neg`, `PaperLib.MvPowerSeries.mixedPartial_sub`, `PaperLib.MvPowerSeries.mixedPartial_smul`).
- **Cauchy derivative estimates (`PaperLib.PowerSeries`)**: `PaperLib.PowerSeries.hasWeightedL1_iterate_derivative`, `PaperLib.PowerSeries.weightedL1Norm_iterate_derivative_le`, `PaperLib.PowerSeries.weightedL1Norm_iterate_derivative_le_succ`, `PaperLib.PowerSeries.hasWeightedL1_derivative`, `PaperLib.PowerSeries.weightedL1Norm_derivative_le`, `PaperLib.PowerSeries.hasPolydiskL1_mixedPartial`, `PaperLib.PowerSeries.polydiskL1Norm_mixedPartial_le`, `PaperLib.PowerSeries.polydiskL1Norm_mixedPartial_le_succ`, `PaperLib.PowerSeries.polydiskL1Norm_const_mixedPartial_le`, `PaperLib.PowerSeries.hasPolydiskL1_pderiv`, and `PaperLib.PowerSeries.polydiskL1Norm_pderiv_le`.
- **Jet norms (`PaperLib.PowerSeries`)**: `PaperLib.PowerSeries.jetWeightedL1Norm`, `PaperLib.PowerSeries.jetPolydiskL1Norm`, component bounds `PaperLib.PowerSeries.weightedL1Norm_iterate_derivative_le_jetWeightedL1Norm` and `PaperLib.PowerSeries.polydiskL1Norm_mixedPartial_le_jetPolydiskL1Norm`, monotonicity in radius and jet order, seminorm properties, and shrinking-radius Cauchy jet bounds `PaperLib.PowerSeries.jetWeightedL1Norm_scale_le`, `PaperLib.PowerSeries.jetPolydiskL1Norm_scale_le`, `PaperLib.PowerSeries.jetPolydiskL1Norm_scale_le_of_le`, and `PaperLib.PowerSeries.jetPolydiskL1Norm_const_scale_le`.
- **Order-$M$ tail decay and truncation contractivity (`PaperLib.PowerSeries`)**: `PaperLib.PowerSeries.HasWeightedL1.tTrunc`, `PaperLib.PowerSeries.weightedL1Norm_tTrunc_le`, `PaperLib.PowerSeries.weightedL1Norm_sub_tTrunc_le`, `PaperLib.PowerSeries.weightedL1Norm_geomWeight_scale_le_of_coeff_eq_zero`, `PaperLib.PowerSeries.weightedL1Norm_geomWeight_sub_tTrunc_scale_le`, `PaperLib.PowerSeries.hasPolydiskL1_truncTotal`, `PaperLib.PowerSeries.polydiskL1Norm_truncTotal_le`, `PaperLib.PowerSeries.polydiskL1Norm_sub_truncTotal_le`, `PaperLib.PowerSeries.polydiskL1Norm_scale_le_of_coeff_eq_zero`, and `PaperLib.PowerSeries.polydiskL1Norm_sub_truncTotal_scale_le`.
- **Formal substitution norm bounds (`PaperLib.PowerSeries`)**: `PaperLib.PowerSeries.hasPolydiskL1_pow`, `PaperLib.PowerSeries.polydiskL1Norm_pow_le`, `PaperLib.PowerSeries.hasPolydiskL1_subst_of_le`, `PaperLib.PowerSeries.polydiskL1Norm_subst_le`, `PaperLib.PowerSeries.hasPolydiskL1_mvSubst_of_le`, `PaperLib.PowerSeries.polydiskL1Norm_mvSubst_le`, `PaperLib.PowerSeries.hasWeightedL1_subst_of_le`, and `PaperLib.PowerSeries.weightedL1Norm_subst_le`.
- **Quantitative Neumann-series inversion and sharpness (`PaperLib.PowerSeries`)**: `PaperLib.PowerSeries.isUnit_and_weightedL1Norm_inverse_le`, `PaperLib.PowerSeries.isUnit_and_polydiskL1Norm_inverse_le`, and the equality-attaining witness `PaperLib.PowerSeries.polydiskL1Norm_inverse_one_sub_X_eq`.

**Sources**: [Balser 2000](https://doi.org/10.1007/b97608), *Formal Power Series and Linear Systems of Meromorphic Ordinary Differential Equations*; [Gunning & Rossi 2009](https://doi.org/10.1090/chel/368), *Analytic Functions of Several Complex Variables*; [Kaniuth 2009](https://doi.org/10.1007/978-0-387-72476-8), *A Course in Commutative Banach Algebras*; [Grabiner 1975](https://doi.org/10.2307/2373659), *Weighted Shifts and Banach Algebras of Power Series*; [Raney 1960](https://doi.org/10.1090/s0002-9947-1960-0114765-9), *Functional Composition Patterns and Power Series Reversion*


### Polydisk-Weighted Power Series, Bivariate Banach Algebras, and Inductive Local Stalks

`PaperLib.Analysis.Analytic.WeightedPowerSeries.Polydisk` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Analytic/WeightedPowerSeries/Polydisk.lean) · 82 public theorems · 12 definitions · 1,052 lines

Flags: 2 formalization caveats

Extends `PaperLib.Analysis.Analytic.WeightedPowerSeries.Basic` to polydisk-weighted multivariate formal power series over $\mathbb{C}$, bivariate weighted $\ell^1$ Banach algebras $B^w_r \subseteq \mathbb{C}\llbracket x_1, \dots, x_n \rrbracket\llbracket t \rrbracket$, fixed-weight spatial germ subalgebras, and monotone inductive local stalk subalgebras at the origin.

**Main declarations**

- **Polydisk-weighted multivariate power series**: `PaperLib.PowerSeries.polydiskWeight`, `PaperLib.PowerSeries.HasPolydiskL1`, `PaperLib.PowerSeries.polydiskL1Norm`, `PaperLib.PowerSeries.polydiskSubalgebra`, `PaperLib.PowerSeries.PolydiskPowerSeries` (`NormedCommRing`, `NormOneClass`, `NormedAlgebra ℂ`, `CompleteSpace`), `PaperLib.PowerSeries.polydiskL1Norm_scale_le_of_constantCoeff_eq_zero`, `PaperLib.PowerSeries.tendsto_polydiskL1Norm_scale_zero`, and `PaperLib.PowerSeries.polydiskGermSubalgebra`.
- **Bivariate weighted Banach algebras & local stalks**: `PaperLib.PowerSeries.HasBivariateWeightedL1`, `PaperLib.PowerSeries.bivariateWeightedNorm`, `PaperLib.PowerSeries.bivariateWeightedSubalgebra`, `PaperLib.PowerSeries.BivariateWeightedPowerSeries` (`NormedCommRing`, `NormOneClass`, `NormedAlgebra ℂ`, `CompleteSpace`, `isUnit_of_norm_sub_one_lt_one`), `PaperLib.PowerSeries.hasBivariateWeightedL1_mono_le`, `PaperLib.PowerSeries.hasBivariateWeightedL1_shrink`, `PaperLib.PowerSeries.bivariateGermSubalgebra`, `PaperLib.PowerSeries.bivariateInductiveSubalgebra`, `PaperLib.PowerSeries.isUnit_bivariateInductiveSubalgebra_of_constantCoeff_ne_zero`, `PaperLib.PowerSeries.isUnit_bivariateInductiveSubalgebra_iff`, `PaperLib.PowerSeries.isLocalRing_bivariateInductiveSubalgebra`, `PaperLib.PowerSeries.mem_maximalIdeal_bivariateInductiveSubalgebra_iff`, and `PaperLib.PowerSeries.exists_inv_one_sub_of_vanish_x0`.
- **Witnesses**: `PaperLib.PowerSeries.isLocalRing_bivariateInductiveSubalgebra_factorialWeight` and `PaperLib.PowerSeries.not_hasPolydiskL1_geomSeries`.

**Sources**: [Gunning & Rossi 2009](https://doi.org/10.1090/chel/368), *Analytic Functions of Several Complex Variables*; [Grauert & Remmert 1984](https://doi.org/10.1007/978-3-642-69582-7), *Coherent Analytic Sheaves*; [Hibschweiler & MacGregor 2008](https://doi.org/10.1090/conm/454), *Banach Spaces of Analytic Functions*; [Boas & Khavinson 1997](https://doi.org/10.1090/s0002-9939-97-04270-6), *Bohr’s power series theorem in several variables*; [Bohr 1914](https://doi.org/10.1112/plms/s2-13.1.1), *A Theorem Concerning Power Series*; [Aizenberg 1999](https://doi.org/10.1090/s0002-9939-99-05084-4), *Multidimensional analogues of Bohr’s theorem on power series*


### Weierstrass Division, Preparation, Sharpness Obstruction, and Algebraic Descent

`PaperLib.Analysis.Analytic.WeightedPowerSeries.Weierstrass` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Analytic/WeightedPowerSeries/Weierstrass.lean) · 31 public theorems · 5 definitions · 994 lines

Extends `PaperLib.Analysis.Analytic.WeightedPowerSeries.Polydisk` with $t$-truncation and shift decompositions, quantitative shift-norm bounds, the Grauert–Remmert Weierstrass division and preparation theorems in weighted bivariate germ algebras and the classical convergent germ ring $\mathcal{O}_{\mathbb{C}^{n+1}, 0}$, a sharpness obstruction showing failure of Weierstrass division for super-exponentially decaying weight families (including factorial weights), and algebraic Noetherianity and faithful flatness descent criteria.

**Main declarations**

- **$t$-truncation and shift bounds**: `PaperLib.PowerSeries.tTrunc`, `PaperLib.PowerSeries.tShift`, `PaperLib.PowerSeries.tTrunc_eq_sum_monomial`, `PaperLib.PowerSeries.eq_tTrunc_add_X_pow_mul_tShift`, `PaperLib.PowerSeries.HasBivariateWeightedL1.tTrunc`, `PaperLib.PowerSeries.HasBivariateWeightedL1.tShift_of_le_mul`, `PaperLib.PowerSeries.bivariateWeightedNorm_tShift_le_of_le_mul`, `PaperLib.PowerSeries.exists_iterated_shift_bound`, `PaperLib.PowerSeries.tShift_mem_bivariateInductiveSubalgebra`.
- **Weierstrass division, preparation, and sharpness**: `PaperLib.PowerSeries.IsTRegularOfOrder`, `PaperLib.PowerSeries.weierstrass_division_unique`, `PaperLib.PowerSeries.weierstrass_division_of_shift_bound`, `PaperLib.PowerSeries.weierstrass_preparation_of_shift_bound`, `PaperLib.PowerSeries.geomWeight`, `PaperLib.PowerSeries.convergentBivariateSubalgebra`, `PaperLib.PowerSeries.exists_unit_bivariateGermSubalgebra_geomWeight`, `PaperLib.PowerSeries.weierstrass_division_convergent`, `PaperLib.PowerSeries.weierstrass_preparation_convergent`, `PaperLib.PowerSeries.not_weierstrass_division_of_tendsto_root_zero`, `PaperLib.PowerSeries.not_weierstrass_division_factorialWeight`.
- **Algebraic Noetherianity and faithful flatness descent**: `PaperLib.PowerSeries.isNoetherianRing_of_quotient_span_isNoetherianRing`, `PaperLib.PowerSeries.moduleFinite_quotient_span_of_weierstrass_division`, `PaperLib.PowerSeries.isNoetherianRing_of_quotient_span_finite`, `PaperLib.PowerSeries.isNoetherianRing_of_faithfullyFlat`, `PaperLib.PowerSeries.faithfullyFlat_of_faithfullyFlat_of_isScalarTower`.

**Sources**: [Grauert & Remmert 1984](https://doi.org/10.1007/978-3-642-69582-7), *Coherent Analytic Sheaves*; [Gunning & Rossi 2009](https://doi.org/10.1090/chel/368), *Analytic Functions of Several Complex Variables*; [Balser 2000](https://doi.org/10.1007/b97608), *Formal Power Series and Linear Systems of Meromorphic Ordinary Differential Equations*; [Grabiner 1975](https://doi.org/10.2307/2373659), *Weighted Shifts and Banach Algebras of Power Series*; [Boas & Khavinson 1997](https://doi.org/10.1090/s0002-9939-97-04270-6), *Bohr’s power series theorem in several variables*; [Aizenberg 1999](https://doi.org/10.1090/s0002-9939-99-05084-4), *Multidimensional analogues of Bohr’s theorem on power series*


### Multivariable Whitney–Grauert real-analytic approximation and strong Whitney density

`PaperLib.Analysis.Analytic.WhitneyApproximation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Analytic/WhitneyApproximation.lean) · 6 public theorems · 2 definitions · 1,428 lines

Every `C^k` function `f : E → F` on an open subset `U` of a finite-dimensional real normed space `E`, taking values in a finite-dimensional real normed space `F`, can be approximated through derivative order `k` by a real-analytic function `h : E → F` on `U` within any positive continuous tolerance `ε : U → ℝ`. This is the multivariable, arbitrary-order Whitney–Grauert analytic approximation theorem on open subsets of Euclidean spaces, generalizing the one-variable `C¹` approximation on `ℝ` in `TauCeti.Analysis.Analytic.Approximation`.

**Main declarations**

- `ContDiffOn.exists_analyticOnNhd_norm_iteratedFDeriv_sub_lt`: variable-tolerance `C^k` real-analytic approximation of scalar functions on open subsets of `Fin d → ℝ`.
- `ContDiffOn.exists_analyticOnNhd_norm_iteratedFDeriv_sub_lt_normed`: variable-tolerance `C^k` real-analytic approximation between arbitrary finite-dimensional real normed spaces `E, F`.
- `TauCeti.dense_setOf_analyticOnNhd_manifoldStrongWhitney`: density of real-analytic maps in `C^∞⟮𝓘(ℝ, E), U; 𝓘(ℝ, F), F⟯` with `ContMDiffMap.manifoldStrongWhitneyTopology`.
- `TauCeti.isOpen_and_dense_preimage_analyticOnNhd_manifoldStrongWhitney`: open dense sets in the strong Whitney topology restrict to open dense sets in the subspace of real-analytic maps.

**Literature-linked results**

- *theorem, close match* — Proves finite-dimensional C^k approximation by real-analytic maps on open subsets. (2 declarations; Whitney 1934)
- *theorem, close match* — Establishes strong Whitney C^k-topology density of real-analytic maps on coordinate open sets and the unit interval. (4 declarations; Grauert 1958)

**Sources**: [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Whitney 1934](https://doi.org/10.1090/s0002-9947-1934-1501735-3), *Analytic extensions of differentiable functions defined in closed sets*; [Grauert 1958](https://doi.org/10.2307/1970257), *On Levi's Problem and the Imbedding of Real-Analytic Manifolds*


### Wronskian Determinants, Sylvester Reduction, and Bôcher's Analytic Criterion

`PaperLib.Analysis.Analytic.Wronskian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Analytic/Wronskian.lean) · 44 public theorems · 4 definitions · 784 lines

This module develops the Wronskian matrix and Wronskian determinant of finite families of one-variable functions over normed fields, establishes their algebraic and regularity properties together with the Leibniz lower-triangular factorization and Sylvester's multiplicative reduction, proves Bôcher's analytic Wronskian linear-independence criterion and compact zero-set finiteness over `ℝ` and `ℂ` (`[RCLike 𝕜]`), and records both the monomial family witness and Peano's `C²` counterexample showing sharpness of analyticity.

**Main declarations**

- `Wronskian.matrix`, `Wronskian.det`: the `n × n` Wronskian matrix `(Dⁱ φⱼ(x))_{0 ≤ i, j < n}` and its determinant over a nontrivially normed field `𝕜`.
- `Wronskian.det_zero`, `Wronskian.det_one`, `Wronskian.det_two`, `Wronskian.det_comp_perm`, `Wronskian.det_comp_perm_eq_zero_iff`: low-order evaluations and signed column-permutation equivariance.
- `Wronskian.mulVec_matrix_eq_zero`, `Wronskian.det_eq_zero_of_sum_smul_eventuallyEq_zero`, `Wronskian.det_eq_zero_of_not_linearIndependent`, `Wronskian.linearIndependent_of_det_ne_zero`: vanishing of the Wronskian on `C^{n-1}` linearly dependent families and the contrapositive linear-independence criterion.
- `Wronskian.continuousOn_det`, `Wronskian.contDiffOn_det`, `Wronskian.det_analyticOnNhd`, `Wronskian.det_analyticOnNhd_of_isOpen`: `C⁰`, `Cᵏ`, and analytic regularity of the Wronskian.
- `Wronskian.leibnizMatrix`, `Wronskian.matrix_mul_left`, `Wronskian.det_mul_left`, `Wronskian.det_cons_one`, `Wronskian.det_cons_mul`: lower-triangular Leibniz factorization, multiplicative scaling `W(g φ)(x) = g(x)ⁿ W(φ)(x)`, constant-head reduction `W(1, ψ)(x) = W(ψ')(x)`, and Sylvester's reduction `W(g, g ψ)(x) = g(x)^{n+1} W(ψ')(x)`.
- `AnalyticOnNhd.exists_wronskian_ne_zero_of_linearIndependent`, `AnalyticOnNhd.linearIndependent_iff_exists_wronskian_ne_zero`, `AnalyticOnNhd.finite_wronskian_eq_zero_of_isCompact`: Bôcher's analytic Wronskian criterion on connected open sets over `[RCLike 𝕜]` and finiteness of Wronskian zeros on compact subsets.
- `Wronskian.det_monomial`, `Wronskian.det_monomial_pos`, `Wronskian.peanoPair`, `Wronskian.peanoPair_sharpness`: constant factorial Wronskian of monomials and Peano's `C²` linearly independent pair `(x³, |x| x²)` with identically zero Wronskian on `ℝ`.

**Literature-linked results**

- *theorem, close match* — Proves algebraic/Sylvester determinant identities, Bochers analytic equivalence between linear independence and nonvanishing Wronskians, and Peanos sharpness witness. (44 declarations; Bôcher 1900)

**Sources**: [Pólya & Szegő 1998](https://doi.org/10.1007/978-3-642-61905-2), *Problems and Theorems in Analysis II*; [Bôcher 1900](https://doi.org/10.1090/s0002-9904-1900-00771-3), *On linear dependence of functions of one variable*


### Real-Analytic Wronskians, Frobenius–Pólya Identity, and Descartes' Rule of Signs

`PaperLib.Analysis.Analytic.WronskianDescartes` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Analytic/WronskianDescartes.lean) · 24 public theorems · 7 definitions · 1,478 lines

Flags: 1 formalization caveat

This module develops the real-analytic Wronskian calculus on `ℝ`, proves the Frobenius–Pólya derivative identity for quotient Wronskians (Pólya–Szegő, *Problems and Theorems in Analysis II*, Part V, p. 108), defines the multiplicity-weighted analytic root count `analyticRootCount`, and establishes the Pólya–Szegő characterization of analytic function sequences satisfying Descartes' rule of signs on an open connected interval (Vol. II, Part V, Nos. 87 and 90).

**Main declarations**

- `Analytic.wronskian`, `Analytic.wronskian_def`, `Analytic.wronskian_zero`, `Analytic.wronskian_one`: Wronskian determinant of a finite family of real functions via `iteratedDeriv`.
- `Analytic.wronskian_smul_const`, `Analytic.wronskian_reindex`, `Analytic.wronskian_update_sum`, `Analytic.wronskian_linear_comb_last`, `Analytic.wronskian_smul_fun`, `Analytic.wronskian_comp`, `Analytic.wronskian_cons_one`: algebraic and analytic transformation rules for Wronskians.
- `Analytic.wronskian_hasDerivAt`, `Analytic.wronskian_div_hasDerivAt`, `Analytic.wronskian_frobenius_polya`: bordered-row derivative formula and Frobenius–Pólya quotient differentiation identity.
- `Analytic.analyticRootCount`, `Analytic.analyticRootCount_def`, `Analytic.analyticRootCount_eq_sum`, `Analytic.analyticRootCount_le_iff`: multiplicity-weighted analytic root count on a set `I`.
- `Analytic.SatisfiesDescartesRule`, `Analytic.satisfiesDescartesRule_def`, `Analytic.polya_szego_descartes_iff`: Pólya–Szegő characterization of real-analytic sequences satisfying Descartes' rule of signs on an open preconnected subset of `ℝ`.

**Literature-linked results**

- *theorem, close match* — Proves the Frobenius-Polya quotient-Wronskian derivative identity and the Polya-Szego generalized Descartes rule of signs for analytic systems. (24 declarations; Pólya & Szegő 1998)

**Sources**: [Krantz & Parks 2002](https://doi.org/10.1007/978-0-8176-8134-0), *A Primer of Real Analytic Functions*; [Pólya & Szegő 1998](https://doi.org/10.1007/978-3-642-61905-2), *Problems and Theorems in Analysis II*


### Zero Sets of Real-Analytic Functions

`PaperLib.Analysis.Analytic.ZeroSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Analytic/ZeroSet.lean) · 6 public theorems · 2 definitions · 378 lines

This module establishes the topological and measure-theoretic smallness of zero sets of non-identically-zero analytic functions (Mityagin's theorem and its Haar-measure generalization):

1. Over any nontrivially normed field `𝕜`, the zero set of an analytic function on a preconnected set that does not vanish identically has empty interior (`AnalyticOnNhd.interior_setOf_eq_zero_eq_empty`).
2. In one variable over any second-countable nontrivially normed field `𝕜`, the zero set is countable (`AnalyticOnNhd.countable_setOf_eq_zero`).
3. On `Fin n → ℝ` with Lebesgue measure (`AnalyticOnNhd.volume_setOf_eq_zero_pi`) and, more generally, on any finite-dimensional real normed space equipped with an additive Haar measure (`AnalyticOnNhd.measure_setOf_eq_zero`), the zero set of a non-identically-zero real-analytic function on a preconnected set has measure zero.
4. Concrete witnesses in `Fin 2 → ℝ` verify the positive conclusion for `(x 0) ^ 2 - (x 1) ^ 2` and sharpness of the non-identically-zero hypothesis on the open unit square.

**Main declarations**

- `AnalyticOnNhd.interior_setOf_eq_zero_eq_empty`: the zero set of a non-identically-zero analytic function on a preconnected set has empty interior.
- `AnalyticOnNhd.countable_setOf_eq_zero`: in one variable over a second-countable nontrivially normed field, the zero set of a non-identically-zero analytic function on a preconnected set is countable.
- `AnalyticOnNhd.volume_setOf_eq_zero_pi`: Mityagin's theorem on `Fin n → ℝ` with Lebesgue measure.
- `AnalyticOnNhd.measure_setOf_eq_zero`: Haar-measure zero-set theorem on finite-dimensional real normed spaces.
- `AnalyticOnNhd.volume_and_interior_setOf_sq_sub_sq_eq_zero`: positive witness in `ℝ²`.
- `AnalyticOnNhd.volume_and_interior_setOf_zero_fun_unitBox`: negative sharpness witness in `ℝ²`.

**Literature-linked results**

- *theorem, close match* — Proves empty interior, countability, and Lebesgue/Haar zero-measure theorems (Mityagin) for nontrivial real-analytic zero sets. (6 declarations; Mityagin 2020)

**Sources**: Bogachev 2007, *Measure theory. Vol. I, II*; [Mityagin 2020](https://doi.org/10.1134/s0001434620030189), *The Zero Set of a Real Analytic Function*


