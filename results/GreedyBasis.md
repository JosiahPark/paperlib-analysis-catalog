# Greedy Basis

Area `PaperLib.Analysis.GreedyBasis` of DeepMind's PaperLib: 14 modules, 739 public theorems, 170 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AlmostGreedy` | 55 | Almost Greedy Bases, Lattice Unconditionality, and Symmetry Characterizations |
| `ApproximationClass` | 74 | Weighted Nonlinear and Greedy Approximation Classes |
| `Basic` | 125 | Markushevich Bases, Greedy Sets, Approximation Errors, and Democracy Functions |
| `Biorthogonal` | 125 | Semi-Normalized Biorthogonal Bases, UL Property, and Enlarged Quasi-Greediness |
| `Characterizations` | 21 | Characterizations of Greedy, Partially Greedy, and Semi-Greedy Bases in Quasi-Banach Spaces |
| `DyadicHardy` | 4 | Discrete Dyadic Tail Hardy Inequality and Dyadic Power Sums |
| `DyadicSlice` | 14 | Greedy Dyadic Slices and Coordinate-Democracy Bounds |
| `EnlargedGreedy` | 42 | Enlargement Functions, Finite-Support Reduction, and Banach Level Truncation |
| `Lorentz` | 45 | Decreasing Coordinate Rearrangements and Discrete Lorentz Classes |
| `LorentzEmbedding` | 8 | Garrigós–Hernández–de Natividade Lorentz Embeddings for Unconditional Bases |
| `ReverseGreedy` | 36 | Conservative, Partially Greedy, and Reverse Partially Greedy Biorthogonal Bases |
| `SequenceCompletion` | 98 | Null-Solid Banach Sequence Spaces, Weight Families, and Schreier Space |
| `StrongPartiallyGreedy` | 37 | Strong Partially Greedy Bases, Partial Symmetry, and Reverse Conservativeness |
| `Truncation` | 55 | Truncation Operators and Uniform Boundedness for Quasi-Greedy Bases |

### Almost Greedy Bases, Lattice Unconditionality, and Symmetry Characterizations

`PaperLib.Analysis.GreedyBasis.AlmostGreedy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/GreedyBasis/AlmostGreedy.lean) · 55 public theorems · 9 definitions · 1,486 lines

Develops intrinsic properties of semi-normalized Markushevich bases, the best `m`-term projection error `projSigmaError` (`σ̃_m(x)`), lattice unconditionality and the Albiac–Wojtaszczyk same-sign lemma, almost greedy and equal-democratic bases, symmetry for largest coefficients (`SLC`), bounded-gap quasi-greediness, and the characterizations of Dilworth–Kalton–Kutzarova–Temlyakov, Dilworth–Kalton–Odell–Schlumprecht–Zsak, and Albiac–Ansorena in normed spaces over `𝕜 ∈ {ℝ, ℂ}`, with concrete witnesses on `C₀(ℕ, ℝ)` and `SchreierSpace 𝕜`.

**Main declarations**

- In `GreedyBasis.MarkushevichBasis`:
- `linearIndependent_basis`, `not_finiteDimensional_of_basis`, `coord_unique`
- `projSigmaError`, `projSigmaError_eq_sInf_card_le`, `projSigmaError_antitone`, `projSigmaError_le_partialSigmaError`, `IsUnconditionalWith.projSigmaError_le_mul_sigmaError`
- `IsLatticeUnconditionalWith`, `IsLatticeUnconditional`, `IsLatticeUnconditionalWith.norm_sum_le_mul_norm`, `IsUnconditionalWith.norm_sum_le_of_same_unitSign`, `IsUnconditionalWith.isLatticeUnconditionalWith_two_mul`, `IsUnconditionalWith.isLatticeUnconditionalWith_four_mul`
- `IsAlmostGreedyWith`, `IsAlmostGreedy`, `IsEqualDemocraticWith`, `IsEqualDemocratic`, `isEqualDemocratic_iff_isDemocratic_of_isQuasiGreedy`, `IsSymmetricForLargestCoeffsWith`, `IsSymmetricForLargestCoeffs`, `isSymmetricForLargestCoeffsWith_iff_card_le`, `isSymmetricForLargestCoeffsWith_iff_proj`
- `isQuasiGreedy_of_bounded_gap`, `isQuasiGreedy_of_gammaError_ceil_mul_le`, `IsGreedyWith.isUnconditionalWith_and_isSymmetricForLargestCoeffsWith`, `IsUnconditionalWith.isGreedyWith_of_isSymmetricForLargestCoeffsWith`, `isGreedyWith_one_iff`, `IsAlmostGreedyWith.isQuasiGreedyWith_and_isSymmetricForLargestCoeffsWith`, `IsQuasiGreedyWith.isAlmostGreedyWith_of_isSymmetricForLargestCoeffsWith`, `isAlmostGreedyWith_one_iff`, `isAlmostGreedy_tfae`
- Witnesses: `ZeroAtInftyContinuousMap.markushevichBasis_isAlmostGreedyWith_one`, `ZeroAtInftyContinuousMap.markushevichBasis_isSymmetricForLargestCoeffsWith_one`, `GreedyBasis.schreier_isAlmostGreedy`, `GreedyBasis.not_schreier_isAlmostGreedyWith_one`

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Almost Greedy Bases, Lattice Unconditionality, and Symmetry Characterizations. (25 declarations; Dilworth, Kalton, Kutzarova & Temlyakov 2003; Dilworth, Kalton & Kutzarova 2003; Wojtaszczyk 2000)
- *theorem, close match* — Theorems proved under standard Lean axioms in Almost Greedy Bases, Lattice Unconditionality, and Symmetry Characterizations. (25 declarations; Dilworth, Kalton, Kutzarova & Temlyakov 2003; Dilworth, Kalton & Kutzarova 2003; Wojtaszczyk 2000)
- *theorem, close match* — Theorems proved under standard Lean axioms in Almost Greedy Bases, Lattice Unconditionality, and Symmetry Characterizations. (5 declarations; Dilworth, Kalton, Kutzarova & Temlyakov 2003; Dilworth, Kalton & Kutzarova 2003; Wojtaszczyk 2000)

**Sources**: [Temlyakov 2008](https://doi.org/10.1017/cbo9780511762291), *Greedy Approximation*; [Megginson 1998](https://doi.org/10.1007/978-1-4612-0603-3), *An Introduction to Banach Space Theory*; [Dilworth, Kalton, Kutzarova & Temlyakov 2003](https://doi.org/10.1007/s00365-002-0525-y), *The Thresholding Greedy Algorithm, Greedy Bases, and Duality*; [Dilworth, Kalton & Kutzarova 2003](https://doi.org/10.4064/sm159-1-4), *On the existence of almost greedy bases in Banach spaces*; [Wojtaszczyk 2000](https://doi.org/10.1006/jath.2000.3512), *Greedy Algorithm for General Biorthogonal Systems*


### Weighted Nonlinear and Greedy Approximation Classes

`PaperLib.Analysis.GreedyBasis.ApproximationClass` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/GreedyBasis/ApproximationClass.lean) · 74 public theorems · 22 definitions · 793 lines

Weighted nonlinear approximation quasi-norms, approximation classes, and continuous embeddings for semi-normalized Markushevich bases in quasi-normed spaces over `𝕜 ∈ {ℝ, ℂ}`. Quasi-norms and integrability exponents `q ∈ (0, ∞]` are modeled in `ENNReal` (`ℝ≥0∞`) so divergent series and unbounded suprema are represented faithfully without finite-codomain junk values.

**Main declarations**

- `GreedyBasis.approxClassSemiNorm`, `GreedyBasis.approxClassNorm`, `GreedyBasis.approxClass`, `GreedyBasis.HasApproxEmbedding`, `GreedyBasis.HasApproxEquiv`, `GreedyBasis.hasApproxEmbedding_iff_subset`, `GreedyBasis.not_hasApproxEmbedding_of_ratio_unbounded`
- `GreedyBasis.approxClassSemiNorm_mono`, `GreedyBasis.approxClassNorm_le_of_pointwise`, `GreedyBasis.hasApproxEmbedding_of_pointwise`, `GreedyBasis.approxClassSemiNorm_ge_finset_sum`, `GreedyBasis.approxClassSemiNorm_eq_finset_sum`, `GreedyBasis.ofReal_mul_le_approxClassSemiNorm_top`, `GreedyBasis.approxClassSemiNorm_top_eq_finset_sup`
- `GreedyBasis.MarkushevichBasis.approxNorm`, `GreedyBasis.MarkushevichBasis.greedyNorm`, `GreedyBasis.MarkushevichBasis.chebyshevGreedyNorm`, `GreedyBasis.MarkushevichBasis.partiallyGreedyNorm`, `GreedyBasis.MarkushevichBasis.approxClass`, `GreedyBasis.MarkushevichBasis.greedyClass`, `GreedyBasis.MarkushevichBasis.chebyshevGreedyClass`, `GreedyBasis.MarkushevichBasis.partiallyGreedyClass`, and classical power-weight specializations (`classicalApproxNorm`, `classicalGreedyNorm`, `classicalChebyshevGreedyNorm`, `classicalPartiallyGreedyNorm`, and corresponding classes)
- `GreedyBasis.MarkushevichBasis.hasApproxEmbedding_greedy_chebyshevGreedy`, `GreedyBasis.MarkushevichBasis.hasApproxEmbedding_chebyshevGreedy_approx`, `GreedyBasis.MarkushevichBasis.hasApproxEmbedding_greedy_approx`, `GreedyBasis.MarkushevichBasis.IsSemiGreedy.hasApproxEquiv_approx_chebyshevGreedy`, `GreedyBasis.MarkushevichBasis.IsGreedy.hasApproxEquiv_approx_greedy`, `GreedyBasis.MarkushevichBasis.IsPartiallyGreedy.hasApproxEmbedding_partiallyGreedy_greedy`, `GreedyBasis.MarkushevichBasis.not_hasApproxEmbedding_greedy_partiallyGreedy`
- `ZeroAtInftyContinuousMap.markushevichBasis_hasApproxEquiv_powerWeight_one_one`, `ZeroAtInftyContinuousMap.markushevichBasis_hasApproxEquiv_powerWeight_one_top`, `ZeroAtInftyContinuousMap.markushevichBasis_not_hasApproxEmbedding_greedy_partiallyGreedy`

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Weighted Nonlinear and Greedy Approximation Classes. (25 declarations; Garrigós, Hernández & Oikhberg 2013; Dilworth, Soto-Bajo & Temlyakov 2012; Dilworth, Kalton, Kutzarova & Temlyakov 2003)
- *theorem, close match* — Theorems proved under standard Lean axioms in Weighted Nonlinear and Greedy Approximation Classes. (25 declarations; Garrigós, Hernández & Oikhberg 2013; Dilworth, Soto-Bajo & Temlyakov 2012; Dilworth, Kalton, Kutzarova & Temlyakov 2003)
- *theorem, close match* — Theorems proved under standard Lean axioms in Weighted Nonlinear and Greedy Approximation Classes. (24 declarations; Garrigós, Hernández & Oikhberg 2013; Dilworth, Soto-Bajo & Temlyakov 2012; Dilworth, Kalton, Kutzarova & Temlyakov 2003)

**Sources**: [Temlyakov 2008](https://doi.org/10.1017/cbo9780511762291), *Greedy Approximation*; [Megginson 1998](https://doi.org/10.1007/978-1-4612-0603-3), *An Introduction to Banach Space Theory*; [Garrigós, Hernández & Oikhberg 2013](https://doi.org/10.1007/s00365-013-9209-z), *Lebesgue-Type Inequalities for Quasi-greedy Bases*; [Dilworth, Soto-Bajo & Temlyakov 2012](https://doi.org/10.4064/sm211-1-3), *Quasi-greedy bases and Lebesgue-type inequalities*; [Dilworth, Kalton, Kutzarova & Temlyakov 2003](https://doi.org/10.1007/s00365-002-0525-y), *The Thresholding Greedy Algorithm, Greedy Bases, and Duality*


### Markushevich Bases, Greedy Sets, Approximation Errors, and Democracy Functions

`PaperLib.Analysis.GreedyBasis.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/GreedyBasis/Basic.lean) · 125 public theorems · 48 definitions · 1,436 lines

Foundations of greedy approximation theory for semi-normalized Markushevich bases in quasi-normed spaces over `𝕜 ∈ {ℝ, ℂ}` (`0`-indexed `ℕ`), reusing `NormedSpace.IsQuasiNormedSpace`, `NormedSpace.IsPSubadditiveNorm`, `SchauderBasis`, and `UnconditionalSchauderBasis`.

**Main declarations**

- `GreedyBasis.MarkushevichBasis`, `GreedyBasis.dualQuasiNorm`, `GreedyBasis.MarkushevichBasis.tendsto_coord_zero`, `GreedyBasis.MarkushevichBasis.dualQuasiNorm_coord_bounds`, `SchauderBasis.toMarkushevichBasis`, `UnconditionalSchauderBasis.toMarkushevichBasis`
- `GreedyBasis.FinsetLt`, `GreedyBasis.IsUnitSignOn`, `GreedyBasis.IsUnitSign`, `GreedyBasis.MarkushevichBasis.proj`, `GreedyBasis.MarkushevichBasis.projCLM`, `GreedyBasis.MarkushevichBasis.partialSum`, `GreedyBasis.MarkushevichBasis.indicatorSum`, `GreedyBasis.MarkushevichBasis.unsignedIndicatorSum`, `GreedyBasis.MarkushevichBasis.support`, `GreedyBasis.MarkushevichBasis.IsSchauderWith`, `GreedyBasis.MarkushevichBasis.IsSchauder`, `GreedyBasis.MarkushevichBasis.IsUnconditionalWith`, `GreedyBasis.MarkushevichBasis.IsUnconditional`
- `GreedyBasis.MarkushevichBasis.IsGreedySet`, `GreedyBasis.MarkushevichBasis.IsGreedyOrdering`, `GreedyBasis.MarkushevichBasis.exists_isGreedySet_card`, `GreedyBasis.MarkushevichBasis.isGreedySet_iff_exists_isGreedyOrdering`, `GreedyBasis.MarkushevichBasis.distToSpan`, `GreedyBasis.MarkushevichBasis.sigmaError`, `GreedyBasis.MarkushevichBasis.gammaError`, `GreedyBasis.MarkushevichBasis.thetaError`, `GreedyBasis.MarkushevichBasis.betaError`
- `GreedyBasis.MarkushevichBasis.IsGreedyWith`, `GreedyBasis.MarkushevichBasis.IsSemiGreedyWith`, `GreedyBasis.MarkushevichBasis.IsQuasiGreedyWith`, `GreedyBasis.MarkushevichBasis.IsPartiallyGreedyWith`, `GreedyBasis.MarkushevichBasis.IsSuperDemocraticWith`, `GreedyBasis.MarkushevichBasis.IsDemocraticWith`, `GreedyBasis.MarkushevichBasis.IsSuperConservativeWith`, `GreedyBasis.MarkushevichBasis.IsConservativeWith`
- `GreedyBasis.MarkushevichBasis.rightDemocracy`, `GreedyBasis.MarkushevichBasis.exactRightDemocracy`, `GreedyBasis.MarkushevichBasis.leftDemocracy`, `GreedyBasis.MarkushevichBasis.exactLeftDemocracy`, `GreedyBasis.MarkushevichBasis.leftRestrictedDemocracy`, `GreedyBasis.MarkushevichBasis.rightRestrictedDemocracy`, `GreedyBasis.MarkushevichBasis.unsignedLeftRestrictedDemocracy`, `GreedyBasis.MarkushevichBasis.isSuperDemocratic_iff_bddAbove_ratio`, `GreedyBasis.MarkushevichBasis.card_eq_superConservative_iff_bddAbove_restricted_ratio`, `GreedyBasis.MarkushevichBasis.IsSchauder.isSuperConservative_iff`, `GreedyBasis.MarkushevichBasis.IsSchauder.isSuperConservative_iff_card_eq`
- `ZeroAtInftyContinuousMap.markushevichBasis`, `ZeroAtInftyContinuousMap.markushevichBasis_isUnconditionalWith_one`, `ZeroAtInftyContinuousMap.markushevichBasis_isSchauderWith_one`, `ZeroAtInftyContinuousMap.markushevichBasis_isSuperDemocraticWith_one`, `ZeroAtInftyContinuousMap.markushevichBasis_isGreedyWith_one`

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Markushevich Bases, Greedy Sets, Approximation Errors, and Democracy Functions. (25 declarations; Dilworth, Kalton, Kutzarova & Temlyakov 2003; Dilworth, Kalton & Kutzarova 2003; Wojtaszczyk 2000)
- *theorem, close match* — Theorems proved under standard Lean axioms in Markushevich Bases, Greedy Sets, Approximation Errors, and Democracy Functions. (25 declarations; Dilworth, Kalton, Kutzarova & Temlyakov 2003; Dilworth, Kalton & Kutzarova 2003; Wojtaszczyk 2000)
- *theorem, close match* — Theorems proved under standard Lean axioms in Markushevich Bases, Greedy Sets, Approximation Errors, and Democracy Functions. (25 declarations; Dilworth, Kalton, Kutzarova & Temlyakov 2003; Dilworth, Kalton & Kutzarova 2003; Wojtaszczyk 2000)
- *theorem, close match* — Theorems proved under standard Lean axioms in Markushevich Bases, Greedy Sets, Approximation Errors, and Democracy Functions. (25 declarations; Dilworth, Kalton, Kutzarova & Temlyakov 2003; Dilworth, Kalton & Kutzarova 2003; Wojtaszczyk 2000)
- *theorem, close match* — Theorems proved under standard Lean axioms in Markushevich Bases, Greedy Sets, Approximation Errors, and Democracy Functions. (25 declarations; Dilworth, Kalton, Kutzarova & Temlyakov 2003; Dilworth, Kalton & Kutzarova 2003; Wojtaszczyk 2000)

**Sources**: [Temlyakov 2008](https://doi.org/10.1017/cbo9780511762291), *Greedy Approximation*; [Megginson 1998](https://doi.org/10.1007/978-1-4612-0603-3), *An Introduction to Banach Space Theory*; [Dilworth, Kalton, Kutzarova & Temlyakov 2003](https://doi.org/10.1007/s00365-002-0525-y), *The Thresholding Greedy Algorithm, Greedy Bases, and Duality*; [Dilworth, Kalton & Kutzarova 2003](https://doi.org/10.4064/sm159-1-4), *On the existence of almost greedy bases in Banach spaces*; [Wojtaszczyk 2000](https://doi.org/10.1006/jath.2000.3512), *Greedy Algorithm for General Biorthogonal Systems*


### Semi-Normalized Biorthogonal Bases, UL Property, and Enlarged Quasi-Greediness

`PaperLib.Analysis.GreedyBasis.Biorthogonal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/GreedyBasis/Biorthogonal.lean) · 125 public theorems · 26 definitions · 1,479 lines

Develops semi-normalized biorthogonal bases (`GreedyBasis.BiorthogonalBasis`) in normed spaces over `𝕜 ∈ {ℝ, ℂ}` (`0`-indexed `ℕ`) without assuming totality (`total`) of the coordinate functionals:

1. `BiorthogonalBasis`, `CoeFun` coercion, `linearIndependent`, `infiniteDimensional`, and conversions with `MarkushevichBasis`.
2. Core API (`proj`, `projCLM`, `partialSum`, `indicatorSum`, `unsignedIndicatorSum`, `support`, `coordSupNorm`), disjoint finite-support approximation, extreme-point unit-sign convexity, greedy sets, Schauder/unconditional predicates, projection vs. suppression quasi-greediness (`IsQuasiGreedyProjWith`, `IsSuppressionQuasiGreedyWith`, `quasiGreedyProjConst`, `suppressionQuasiGreedyConst`), and automatic totality.
3. Algebraic finite-sum level truncation and coefficient-adding without `total`, sharp `2 * C_q` (`ℝ`) and `4 * C_q` (`𝕜 ∈ {ℝ, ℂ}`) UL and sign-equivalence bounds, enlarged quasi-greediness for `m ↦ ⌈λ m⌉₊` (`isSuppressionQuasiGreedy_of_enlarged_ceilMul`), and `C₀(ℕ, ℝ)` witnesses.

**Main declarations**

- `GreedyBasis.BiorthogonalBasis`, `GreedyBasis.BiorthogonalBasis.linearIndependent`, `GreedyBasis.BiorthogonalBasis.infiniteDimensional`, `GreedyBasis.MarkushevichBasis.toBiorthogonalBasis`, `GreedyBasis.BiorthogonalBasis.toMarkushevichBasis`
- `GreedyBasis.BiorthogonalBasis.proj`, `GreedyBasis.BiorthogonalBasis.projCLM`, `GreedyBasis.BiorthogonalBasis.partialSum`, `GreedyBasis.BiorthogonalBasis.indicatorSum`, `GreedyBasis.BiorthogonalBasis.unsignedIndicatorSum`, `GreedyBasis.BiorthogonalBasis.support`, `GreedyBasis.BiorthogonalBasis.coordSupNorm`, `GreedyBasis.BiorthogonalBasis.disjoint_coe_support_iff`, `GreedyBasis.BiorthogonalBasis.proj_eq_zero_of_disjoint_support`, `GreedyBasis.BiorthogonalBasis.support_sub_proj_eq`, `GreedyBasis.BiorthogonalBasis.proj_proj_of_subset`, `GreedyBasis.BiorthogonalBasis.proj_sub_proj`, `GreedyBasis.BiorthogonalBasis.exists_tendsto_finiteSupport_disjoint`, `GreedyBasis.BiorthogonalBasis.norm_add_sum_le_exists_unitSign`, `GreedyBasis.BiorthogonalBasis.norm_add_proj_le_exists_unitSign`
- `GreedyBasis.BiorthogonalBasis.IsGreedySet`, `GreedyBasis.BiorthogonalBasis.IsSchauderWith`, `GreedyBasis.BiorthogonalBasis.IsUnconditionalWith`, `GreedyBasis.BiorthogonalBasis.IsQuasiGreedyProjWith`, `GreedyBasis.BiorthogonalBasis.IsSuppressionQuasiGreedyWith`, `GreedyBasis.BiorthogonalBasis.quasiGreedyProjConst`, `GreedyBasis.BiorthogonalBasis.suppressionQuasiGreedyConst`, `GreedyBasis.BiorthogonalBasis.IsSuppressionQuasiGreedyWith.total`, `GreedyBasis.BiorthogonalBasis.IsQuasiGreedyProjWith.total`, `GreedyBasis.BiorthogonalBasis.IsSuppressionQuasiGreedy.toMarkushevichBasis`
- `GreedyBasis.BiorthogonalBasis.levelTruncation`, `GreedyBasis.BiorthogonalBasis.strictLevelSet`, `GreedyBasis.BiorthogonalBasis.truncationOp`, `GreedyBasis.BiorthogonalBasis.isSuppressionQuasiGreedyWith_one_of_norm_le_norm_add_basis`, `GreedyBasis.BiorthogonalBasis.IsQuasiGreedyProjWith.norm_sum_le_two_mul_of_real`, `GreedyBasis.BiorthogonalBasis.IsQuasiGreedyProjWith.norm_sum_le_four_mul`, `GreedyBasis.BiorthogonalBasis.IsQuasiGreedyProjWith.mul_norm_unsigned_le_of_isSuppression`, `GreedyBasis.BiorthogonalBasis.isSuppressionQuasiGreedy_of_enlarged_ceilMul`
- `ZeroAtInftyContinuousMap.biorthogonalBasis`, `ZeroAtInftyContinuousMap.biorthogonalBasis_isQuasiGreedyProjWith_one`, `ZeroAtInftyContinuousMap.biorthogonalBasis_isSuppressionQuasiGreedyWith_one`, `ZeroAtInftyContinuousMap.biorthogonalBasis_isUnconditionalWith_one`

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Semi-Normalized Biorthogonal Bases, UL Property, and Enlarged Quasi-Greediness. (25 declarations; Dilworth, Kalton, Kutzarova & Temlyakov 2003; Dilworth, Kalton & Kutzarova 2003; Wojtaszczyk 2000)
- *theorem, close match* — Theorems proved under standard Lean axioms in Semi-Normalized Biorthogonal Bases, UL Property, and Enlarged Quasi-Greediness. (25 declarations; Dilworth, Kalton, Kutzarova & Temlyakov 2003; Dilworth, Kalton & Kutzarova 2003; Wojtaszczyk 2000)
- *theorem, close match* — Theorems proved under standard Lean axioms in Semi-Normalized Biorthogonal Bases, UL Property, and Enlarged Quasi-Greediness. (25 declarations; Dilworth, Kalton, Kutzarova & Temlyakov 2003; Dilworth, Kalton & Kutzarova 2003; Wojtaszczyk 2000)
- *theorem, close match* — Theorems proved under standard Lean axioms in Semi-Normalized Biorthogonal Bases, UL Property, and Enlarged Quasi-Greediness. (25 declarations; Dilworth, Kalton, Kutzarova & Temlyakov 2003; Dilworth, Kalton & Kutzarova 2003; Wojtaszczyk 2000)
- *theorem, close match* — Theorems proved under standard Lean axioms in Semi-Normalized Biorthogonal Bases, UL Property, and Enlarged Quasi-Greediness. (25 declarations; Dilworth, Kalton, Kutzarova & Temlyakov 2003; Dilworth, Kalton & Kutzarova 2003; Wojtaszczyk 2000)

**Sources**: [Temlyakov 2008](https://doi.org/10.1017/cbo9780511762291), *Greedy Approximation*; [Megginson 1998](https://doi.org/10.1007/978-1-4612-0603-3), *An Introduction to Banach Space Theory*; [Dilworth, Kalton, Kutzarova & Temlyakov 2003](https://doi.org/10.1007/s00365-002-0525-y), *The Thresholding Greedy Algorithm, Greedy Bases, and Duality*; [Dilworth, Kalton & Kutzarova 2003](https://doi.org/10.4064/sm159-1-4), *On the existence of almost greedy bases in Banach spaces*; [Wojtaszczyk 2000](https://doi.org/10.1006/jath.2000.3512), *Greedy Algorithm for General Biorthogonal Systems*


### Characterizations of Greedy, Partially Greedy, and Semi-Greedy Bases in Quasi-Banach Spaces

`PaperLib.Analysis.GreedyBasis.Characterizations` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/GreedyBasis/Characterizations.lean) · 21 public theorems · 2 definitions · 1,081 lines

Proves the structural characterizations of greedy-type Markushevich bases in quasi-Banach spaces over `𝕜 ∈ {ℝ, ℂ}`: equivalent-norm transfer via `WithRenorm`, sign equivalence under quasi-greediness, the Konyagin–Temlyakov and Albiac–Ansorena–Berná–Wojtaszczyk greedy characterization, Berná's partially greedy characterization, and the semi-greedy Schauder characterization with sharp quantitative `p`-Banach and Banach (`p = 1`) bounds.

**Main declarations**

- `GreedyBasis.MarkushevichBasis.WithRenorm.isSchauder_iff`, `GreedyBasis.MarkushevichBasis.WithRenorm.isUnconditional_iff`, `GreedyBasis.MarkushevichBasis.WithRenorm.isQuasiGreedy_iff`, `GreedyBasis.MarkushevichBasis.WithRenorm.isPartiallyGreedy_iff`, `GreedyBasis.MarkushevichBasis.WithRenorm.isGreedy_iff`, `GreedyBasis.MarkushevichBasis.WithRenorm.isSemiGreedy_iff`, `GreedyBasis.MarkushevichBasis.WithRenorm.isSuperDemocratic_iff`, `GreedyBasis.MarkushevichBasis.WithRenorm.isDemocratic_iff`, `GreedyBasis.MarkushevichBasis.WithRenorm.isSuperConservative_iff`, `GreedyBasis.MarkushevichBasis.WithRenorm.isConservative_iff`
- `GreedyBasis.MarkushevichBasis.isDemocratic_iff_isSuperDemocratic_of_isQuasiGreedy`, `GreedyBasis.MarkushevichBasis.isConservative_iff_isSuperConservative_of_isQuasiGreedy`, `GreedyBasis.MarkushevichBasis.isGreedy_iff_isUnconditional_and_isSuperDemocratic`
- `GreedyBasis.MarkushevichBasis.IsSchauder.isPartiallyGreedy_iff`
- `GreedyBasis.MarkushevichBasis.IsStrongQuasiGreedyWith.isSemiGreedyWith_of_isSuperDemocraticWith`, `GreedyBasis.MarkushevichBasis.IsQuasiGreedyWith.isSemiGreedyWith_of_isSuperDemocraticWith`, `GreedyBasis.MarkushevichBasis.IsSchauderWith.isSuperDemocraticWith_of_isSemiGreedyWith`, `GreedyBasis.MarkushevichBasis.IsSchauderWith.isQuasiGreedyWith_of_isSemiGreedyWith`, `GreedyBasis.MarkushevichBasis.IsSchauderWith.isSuperDemocraticWith_of_isSemiGreedyWith_banach`, `GreedyBasis.MarkushevichBasis.IsSchauderWith.isQuasiGreedyWith_of_isSemiGreedyWith_banach`, `GreedyBasis.MarkushevichBasis.IsSchauder.isSemiGreedy_iff`

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Characterizations of Greedy, Partially Greedy, and Semi-Greedy Bases in Quasi-Banach Spaces. (21 declarations; Dilworth, Kalton, Kutzarova & Temlyakov 2003; Dilworth, Kalton & Kutzarova 2003; Wojtaszczyk 2000)

**Sources**: [Temlyakov 2008](https://doi.org/10.1017/cbo9780511762291), *Greedy Approximation*; [Megginson 1998](https://doi.org/10.1007/978-1-4612-0603-3), *An Introduction to Banach Space Theory*; [Dilworth, Kalton, Kutzarova & Temlyakov 2003](https://doi.org/10.1007/s00365-002-0525-y), *The Thresholding Greedy Algorithm, Greedy Bases, and Duality*; [Dilworth, Kalton & Kutzarova 2003](https://doi.org/10.4064/sm159-1-4), *On the existence of almost greedy bases in Banach spaces*; [Wojtaszczyk 2000](https://doi.org/10.1006/jath.2000.3512), *Greedy Algorithm for General Biorthogonal Systems*


### Discrete Dyadic Tail Hardy Inequality and Dyadic Power Sums

`PaperLib.Analysis.GreedyBasis.DyadicHardy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/GreedyBasis/DyadicHardy.lean) · 4 public theorems · 0 definitions · 552 lines

Establishes the discrete dyadic tail Hardy inequality in `ℝ≥0∞` for arbitrary positive exponents `p, r₀, α > 0`, geometric tail majorants, and the dyadic block decomposition bound for weighted power sums of antitone sequences. These pure sequence inequalities underpin the Garrigós–Hernández–de Natividade Lorentz embeddings for unconditional Markushevich bases in `p`-Banach and quasi-Banach spaces.

**Main declarations**

- `GreedyBasis.sum_geom_le`: finite geometric partial-sum bound `∑ n ∈ s, ρ ^ n ≤ (1 - ρ)⁻¹`.
- `GreedyBasis.dyadic_tail_hardy_ennreal`: discrete dyadic tail Hardy inequality in `ℝ≥0∞` across both exponent regimes `r₀ ≤ p` (subadditivity) and `r₀ > p` (weighted convexity / Jensen).
- `GreedyBasis.dyadic_rpow_sum_split`: dyadic block upper bound for `∑_{k=1}^{2^R - 1} k^γ f(k) / k` when `f : ℕ → ℝ` is nonnegative and antitone.
- `GreedyBasis.dyadic_rpow_const_sum_le`: dyadic upper bound for `∑_{k=1}^{2^R - 1} k^γ / k`.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Discrete Dyadic Tail Hardy Inequality and Dyadic Power Sums. (4 declarations; Garrigós, Hernández & Oikhberg 2013; Dilworth, Soto-Bajo & Temlyakov 2012; Dilworth, Kalton, Kutzarova & Temlyakov 2003)

**Sources**: [Temlyakov 2008](https://doi.org/10.1017/cbo9780511762291), *Greedy Approximation*; [Megginson 1998](https://doi.org/10.1007/978-1-4612-0603-3), *An Introduction to Banach Space Theory*; [Garrigós, Hernández & Oikhberg 2013](https://doi.org/10.1007/s00365-013-9209-z), *Lebesgue-Type Inequalities for Quasi-greedy Bases*; [Dilworth, Soto-Bajo & Temlyakov 2012](https://doi.org/10.4064/sm211-1-3), *Quasi-greedy bases and Lebesgue-type inequalities*; [Dilworth, Kalton, Kutzarova & Temlyakov 2003](https://doi.org/10.1007/s00365-002-0525-y), *The Thresholding Greedy Algorithm, Greedy Bases, and Duality*


### Greedy Dyadic Slices and Coordinate-Democracy Bounds

`PaperLib.Analysis.GreedyBasis.DyadicSlice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/GreedyBasis/DyadicSlice.lean) · 14 public theorems · 2 definitions · 742 lines

Develops the dyadic greedy-slice decomposition and coordinate-times-left-democracy lower bounds for unconditional Markushevich bases in `p`-subadditive quasi-normed spaces (`p`-Banach spaces):

1. **Positive-integer intervals and greedy dyadic slices**: `GreedyBasis.pnatIcc`, `GreedyBasis.MarkushevichBasis.dyadicSlice`, `norm_proj_dyadicSlice_le`, `tail_norm_rpow_le_tsum_dyadicSlice`, `sigmaError_two_pow_sub_one_rpow_le`, and `dyadic_lorentz_block_sum_le`.
2. **Unit-sign convexity and left-democracy bounds**: `norm_unitSign_sum_le_four_rpow`, `decreasingCoord_mul_leftDemocracy_le_sigmaError`, `decreasingCoord_zero_mul_leftDemocracy_one_le`, and `decreasingCoord_mul_leftDemocracy_le_of_doubling`.

**Main declarations**

- `GreedyBasis.pnatIcc`, `GreedyBasis.sum_pnatIcc`
- `GreedyBasis.MarkushevichBasis.dyadicSlice`, `GreedyBasis.MarkushevichBasis.norm_proj_dyadicSlice_le`, `GreedyBasis.MarkushevichBasis.tail_norm_rpow_le_tsum_dyadicSlice`, `GreedyBasis.MarkushevichBasis.sigmaError_two_pow_sub_one_rpow_le`, `GreedyBasis.MarkushevichBasis.dyadic_lorentz_block_sum_le`
- `GreedyBasis.MarkushevichBasis.norm_unitSign_sum_le_four_rpow`, `GreedyBasis.MarkushevichBasis.decreasingCoord_mul_leftDemocracy_le_sigmaError`, `GreedyBasis.MarkushevichBasis.decreasingCoord_zero_mul_leftDemocracy_one_le`, `GreedyBasis.MarkushevichBasis.decreasingCoord_mul_leftDemocracy_le_of_doubling`

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Greedy Dyadic Slices and Coordinate-Democracy Bounds. (14 declarations; Garrigós, Hernández & Oikhberg 2013; Dilworth, Soto-Bajo & Temlyakov 2012; Dilworth, Kalton, Kutzarova & Temlyakov 2003)

**Sources**: [Temlyakov 2008](https://doi.org/10.1017/cbo9780511762291), *Greedy Approximation*; [Megginson 1998](https://doi.org/10.1007/978-1-4612-0603-3), *An Introduction to Banach Space Theory*; [Garrigós, Hernández & Oikhberg 2013](https://doi.org/10.1007/s00365-013-9209-z), *Lebesgue-Type Inequalities for Quasi-greedy Bases*; [Dilworth, Soto-Bajo & Temlyakov 2012](https://doi.org/10.4064/sm211-1-3), *Quasi-greedy bases and Lebesgue-type inequalities*; [Dilworth, Kalton, Kutzarova & Temlyakov 2003](https://doi.org/10.1007/s00365-002-0525-y), *The Thresholding Greedy Algorithm, Greedy Bases, and Duality*


### Enlargement Functions, Finite-Support Reduction, and Banach Level Truncation

`PaperLib.Analysis.GreedyBasis.EnlargedGreedy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/GreedyBasis/EnlargedGreedy.lean) · 42 public theorems · 3 definitions · 771 lines

Develops reusable infrastructure for enlarged greedy approximation and Banach-space greedy constants on semi-normalized Markushevich bases over `𝕜 ∈ {ℝ, ℂ}`:

1. **Enlargement functions** (`GreedyBasis.IsEnlargement`): strictly increasing maps `φ : ℕ → ℕ` fixing `0`, their three-way equivalence (`isEnlargement_tfae`) via monotone excess `φ m - m` and sub-translation inequalities `φ (n - k) ≤ m - k`, multiplicative ceiling enlargements `m ↦ ⌈r * m⌉₊` for `1 ≤ r`, and positive/negative witnesses.
2. **Coordinate supremum norm and finite-support reduction** (`GreedyBasis.MarkushevichBasis.coordSupNorm`, `exists_tendsto_finiteSupport_disjoint`): complete algebraic and projection API for `‖x‖_∞ = ⨆ n, ‖coord n x‖`, together with finite-support approximation disjoint from any prescribed finite set `F` simultaneously in quasi-norm and coordinate supremum norm.
3. **Banach-space extreme-point convexity and coefficient-adding** (`norm_add_sum_le_exists_unitSign`, `isQuasiGreedyWith_one_of_norm_le_norm_add_basis`): exact unit-sign extreme-point realization over `𝕜 ∈ {ℝ, ℂ}` and the finite-support coefficient-adding criterion for `1`-suppression quasi-greediness.
4. **Berná–Blasco–Garrigós level truncation bound and strict level sets** (`IsQuasiGreedyWith.norm_levelTruncation_le_of_normed`, `IsQuasiGreedyWith.norm_levelTruncation_le_one_of_normed`, `strictLevelSet`): the sharp Banach-space bound `‖T_α(x, A)‖ ≤ C * ‖x‖` for `C`-quasi-greedy bases, strict super-level sets `{n : ℕ | α < ‖coord n x‖}`, and concrete witnesses on `C₀(ℕ, ℝ)`.

**Main declarations**

- `GreedyBasis.IsEnlargement`, `GreedyBasis.isEnlargement_tfae`, `GreedyBasis.isEnlargement_id`, `GreedyBasis.isEnlargement_ceilMul`, `GreedyBasis.ceilMul_one_le_two_iff`, `GreedyBasis.not_isEnlargement_const_zero`, `GreedyBasis.not_isEnlargement_succ`
- `GreedyBasis.MarkushevichBasis.coordSupNorm`, `GreedyBasis.MarkushevichBasis.exists_tendsto_finiteSupport_disjoint`, `GreedyBasis.MarkushevichBasis.IsQuasiGreedyWith.one_le`
- `GreedyBasis.MarkushevichBasis.norm_add_sum_le_exists_unitSign`, `GreedyBasis.MarkushevichBasis.norm_add_proj_le_exists_unitSign`, `GreedyBasis.MarkushevichBasis.isQuasiGreedyWith_one_of_norm_le_norm_add_basis`
- `GreedyBasis.MarkushevichBasis.IsQuasiGreedyWith.norm_levelTruncation_le_of_isGreedySet_normed`, `GreedyBasis.MarkushevichBasis.IsQuasiGreedyWith.norm_levelTruncation_le_of_normed`, `GreedyBasis.MarkushevichBasis.IsQuasiGreedyWith.norm_levelTruncation_le_one_of_normed`, `GreedyBasis.MarkushevichBasis.strictLevelSet`, `GreedyBasis.MarkushevichBasis.IsQuasiGreedyWith.norm_levelTruncation_strictLevelSet_le`
- `ZeroAtInftyContinuousMap.coordSupNorm_markushevichBasis_eq_norm`, `ZeroAtInftyContinuousMap.markushevichBasis_levelTruncation_norm_le`

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Enlargement Functions, Finite-Support Reduction, and Banach Level Truncation. (25 declarations; Dilworth, Kalton, Kutzarova & Temlyakov 2003; Dilworth, Kalton & Kutzarova 2003; Wojtaszczyk 2000)
- *theorem, close match* — Theorems proved under standard Lean axioms in Enlargement Functions, Finite-Support Reduction, and Banach Level Truncation. (17 declarations; Dilworth, Kalton, Kutzarova & Temlyakov 2003; Dilworth, Kalton & Kutzarova 2003; Wojtaszczyk 2000)

**Sources**: [Temlyakov 2008](https://doi.org/10.1017/cbo9780511762291), *Greedy Approximation*; [Megginson 1998](https://doi.org/10.1007/978-1-4612-0603-3), *An Introduction to Banach Space Theory*; [Dilworth, Kalton, Kutzarova & Temlyakov 2003](https://doi.org/10.1007/s00365-002-0525-y), *The Thresholding Greedy Algorithm, Greedy Bases, and Duality*; [Dilworth, Kalton & Kutzarova 2003](https://doi.org/10.4064/sm159-1-4), *On the existence of almost greedy bases in Banach spaces*; [Wojtaszczyk 2000](https://doi.org/10.1006/jath.2000.3512), *Greedy Algorithm for General Biorthogonal Systems*


### Decreasing Coordinate Rearrangements and Discrete Lorentz Classes

`PaperLib.Analysis.GreedyBasis.Lorentz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/GreedyBasis/Lorentz.lean) · 45 public theorems · 5 definitions · 741 lines

Develops generic extended-norm class embeddings, the canonical decreasing coordinate rearrangement $c^*_i(x)$ along greedy orderings of a semi-normalized Markushevich basis in a quasi-Banach space, unconditional convergence of greedy projections, weighted discrete Lorentz quasi-norms and classes $\ell_w^q(\mathcal{B}, X)$ for $q \in (0, \infty]$, equivalent-norm transfer under `WithRenorm`, and democracy monotonicity and `p`-Banach doubling properties.

**Main declarations**

- `GreedyBasis.HasClassEmbedding`, `GreedyBasis.HasClassEquiv`, `GreedyBasis.hasClassEmbedding_iff_subset`, `GreedyBasis.hasApproxEmbedding_iff_hasClassEmbedding`, `GreedyBasis.hasApproxEquiv_iff_hasClassEquiv`
- `GreedyBasis.MarkushevichBasis.exists_isGreedyOrdering`, `GreedyBasis.MarkushevichBasis.norm_coord_greedyOrdering_eq`, `GreedyBasis.MarkushevichBasis.decreasingCoord`, `GreedyBasis.MarkushevichBasis.decreasingCoord_eq_of_isGreedyOrdering`, `GreedyBasis.MarkushevichBasis.decreasingCoord_antitone`, `GreedyBasis.MarkushevichBasis.decreasingCoord_zero_eq_zero_iff`, `GreedyBasis.MarkushevichBasis.IsUnconditionalWith.tendsto_proj_greedyOrdering`
- `GreedyBasis.MarkushevichBasis.lorentzNorm`, `GreedyBasis.MarkushevichBasis.lorentzClass`, `GreedyBasis.MarkushevichBasis.lorentzNorm_eq_zero_iff`, `GreedyBasis.MarkushevichBasis.lorentzNorm_mono_weight`, `GreedyBasis.MarkushevichBasis.leftDemocracy_mono`, `GreedyBasis.MarkushevichBasis.rightDemocracy_mono`, `GreedyBasis.MarkushevichBasis.rightDemocracy_two_mul_le`
- `GreedyBasis.MarkushevichBasis.WithRenorm.decreasingCoord_transferBasis`, `GreedyBasis.MarkushevichBasis.WithRenorm.lorentzNorm_transferBasis`
- `ZeroAtInftyContinuousMap.markushevichBasis_leftDemocracy_eq_one`, `ZeroAtInftyContinuousMap.markushevichBasis_rightDemocracy_eq_one`, `ZeroAtInftyContinuousMap.markushevichBasis_decreasingCoord_basis`, `ZeroAtInftyContinuousMap.markushevichBasis_lorentzNorm_basis`

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Decreasing Coordinate Rearrangements and Discrete Lorentz Classes. (25 declarations; Garrigós, Hernández & Oikhberg 2013; Dilworth, Soto-Bajo & Temlyakov 2012; Dilworth, Kalton, Kutzarova & Temlyakov 2003)
- *theorem, close match* — Theorems proved under standard Lean axioms in Decreasing Coordinate Rearrangements and Discrete Lorentz Classes. (20 declarations; Garrigós, Hernández & Oikhberg 2013; Dilworth, Soto-Bajo & Temlyakov 2012; Dilworth, Kalton, Kutzarova & Temlyakov 2003)

**Sources**: [Temlyakov 2008](https://doi.org/10.1017/cbo9780511762291), *Greedy Approximation*; [Megginson 1998](https://doi.org/10.1007/978-1-4612-0603-3), *An Introduction to Banach Space Theory*; [Garrigós, Hernández & Oikhberg 2013](https://doi.org/10.1007/s00365-013-9209-z), *Lebesgue-Type Inequalities for Quasi-greedy Bases*; [Dilworth, Soto-Bajo & Temlyakov 2012](https://doi.org/10.4064/sm211-1-3), *Quasi-greedy bases and Lebesgue-type inequalities*; [Dilworth, Kalton, Kutzarova & Temlyakov 2003](https://doi.org/10.1007/s00365-002-0525-y), *The Thresholding Greedy Algorithm, Greedy Bases, and Duality*


### Garrigós–Hernández–de Natividade Lorentz Embeddings for Unconditional Bases

`PaperLib.Analysis.GreedyBasis.LorentzEmbedding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/GreedyBasis/LorentzEmbedding.lean) · 8 public theorems · 2 definitions · 1,386 lines

Proves the Garrigós–Hernández–de Natividade Lorentz embedding theorem (G. Garrigós, E. Hernández, and M. de Natividade, *Adv. Comput. Math.* 37 (2012), 255–283): for any unconditional Markushevich basis $\mathcal{B}$ in a quasi-Banach space $X$ whose left democracy function $h_l(m)$ is doubling, any $\alpha > 0$, and any $q \in (0, \infty]$, $$\ell_{k^\alpha h_r(k)}^q(\mathcal{B}, X) \hookrightarrow \mathcal{A}_q^\alpha(\mathcal{B}, X) \hookrightarrow \ell_{k^\alpha h_l(k)}^q(\mathcal{B}, X).$$ Includes the quantitative `p`-Banach version, Aoki–Rolewicz transfer to arbitrary quasi-Banach spaces, exact equivalence for `C₀(ℕ, ℝ)`, and an exponent-sharpness counterexample showing that `\mathcal{A}_q^\alpha(C₀)` never embeds into `\ell_{k^\beta}^q(C₀)` for $\beta > \alpha$.

**Main declarations**

- `GreedyBasis.MarkushevichBasis.pBanach_hasClassEmbedding_lorentz_rightDemocracy_classicalApprox`
- `GreedyBasis.MarkushevichBasis.pBanach_hasClassEmbedding_classicalApprox_lorentz_leftDemocracy`
- `GreedyBasis.MarkushevichBasis.pBanach_ghn_lorentz_approx_embeddings`
- `GreedyBasis.MarkushevichBasis.hasClassEmbedding_lorentz_rightDemocracy_classicalApprox`
- `GreedyBasis.MarkushevichBasis.hasClassEmbedding_classicalApprox_lorentz_leftDemocracy`
- `GreedyBasis.MarkushevichBasis.ghn_lorentz_approx_embeddings`
- `ZeroAtInftyContinuousMap.markushevichBasis_ghn_lorentz_embeddings`
- `ZeroAtInftyContinuousMap.markushevichBasis_not_hasClassEmbedding_classicalApprox_lorentz_gt`

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Garrigós–Hernández–de Natividade Lorentz Embeddings for Unconditional Bases. (8 declarations; Garrigós, Hernández & Oikhberg 2013; Dilworth, Soto-Bajo & Temlyakov 2012; Dilworth, Kalton, Kutzarova & Temlyakov 2003)

**Sources**: [Temlyakov 2008](https://doi.org/10.1017/cbo9780511762291), *Greedy Approximation*; [Megginson 1998](https://doi.org/10.1007/978-1-4612-0603-3), *An Introduction to Banach Space Theory*; [Garrigós, Hernández & Oikhberg 2013](https://doi.org/10.1007/s00365-013-9209-z), *Lebesgue-Type Inequalities for Quasi-greedy Bases*; [Dilworth, Soto-Bajo & Temlyakov 2012](https://doi.org/10.4064/sm211-1-3), *Quasi-greedy bases and Lebesgue-type inequalities*; [Dilworth, Kalton, Kutzarova & Temlyakov 2003](https://doi.org/10.1007/s00365-002-0525-y), *The Thresholding Greedy Algorithm, Greedy Bases, and Duality*


### Conservative, Partially Greedy, and Reverse Partially Greedy Biorthogonal Bases

`PaperLib.Analysis.GreedyBasis.ReverseGreedy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/GreedyBasis/ReverseGreedy.lean) · 36 public theorems · 12 definitions · 561 lines

Develops conservative, reverse conservative, partially greedy, and reverse partially greedy predicates and constants for semi-normalized biorthogonal bases (`GreedyBasis.BiorthogonalBasis`) in normed spaces over `𝕜 ∈ {ℝ, ℂ}` (`0`-indexed `ℕ`), together with the Dilworth–Khurana characterizations:

1. `IsConservativeWith`, `IsConservative`, `conservativeConst`, and `IsReverseConservativeWith`, `IsReverseConservative`, `reverseConservativeConst`.
2. `IsPartiallyGreedyWith`, `IsPartiallyGreedy`, `partiallyGreedyConst`, and the characterization `isPartiallyGreedy_iff_isQuasiGreedyProj_and_isConservative`.
3. `IsReversePartiallyGreedyWith`, `IsReversePartiallyGreedy`, `reversePartiallyGreedyConst`, and the Dilworth–Khurana characterization `isReversePartiallyGreedy_iff_isQuasiGreedyProj_and_isReverseConservative`.
4. Concrete positive and negative witnesses on `C₀(ℕ, ℝ)`.

**Main declarations**

- `GreedyBasis.BiorthogonalBasis.IsConservativeWith`, `GreedyBasis.BiorthogonalBasis.IsConservative`, `GreedyBasis.BiorthogonalBasis.conservativeConst`, `GreedyBasis.BiorthogonalBasis.IsReverseConservativeWith`, `GreedyBasis.BiorthogonalBasis.IsReverseConservative`, `GreedyBasis.BiorthogonalBasis.reverseConservativeConst`
- `GreedyBasis.BiorthogonalBasis.IsPartiallyGreedyWith`, `GreedyBasis.BiorthogonalBasis.IsPartiallyGreedy`, `GreedyBasis.BiorthogonalBasis.partiallyGreedyConst`, `GreedyBasis.BiorthogonalBasis.IsPartiallyGreedyWith.isSuppressionQuasiGreedyWith`, `GreedyBasis.BiorthogonalBasis.IsPartiallyGreedyWith.isConservativeWith`, `BiorthogonalBasis.isPartiallyGreedyWith_of_isQuasiGreedyProjWith_and_isConservativeWith`, `GreedyBasis.BiorthogonalBasis.isPartiallyGreedy_iff_isQuasiGreedyProj_and_isConservative`
- `GreedyBasis.BiorthogonalBasis.IsReversePartiallyGreedyWith`, `GreedyBasis.BiorthogonalBasis.IsReversePartiallyGreedy`, `GreedyBasis.BiorthogonalBasis.reversePartiallyGreedyConst`, `GreedyBasis.BiorthogonalBasis.IsReversePartiallyGreedyWith.isSuppressionQuasiGreedyWith`, `GreedyBasis.BiorthogonalBasis.IsReversePartiallyGreedyWith.isReverseConservativeWith`, `isReversePartiallyGreedyWith_of_isQuasiGreedyProjWith_and_isReverseConservativeWith`, `isReversePartiallyGreedy_iff_isQuasiGreedyProj_and_isReverseConservative`
- `ZeroAtInftyContinuousMap.biorthogonalBasis_isConservativeWith_one`, `ZeroAtInftyContinuousMap.biorthogonalBasis_isReverseConservativeWith_one`, `ZeroAtInftyContinuousMap.biorthogonalBasis_isPartiallyGreedyWith_one`, `ZeroAtInftyContinuousMap.biorthogonalBasis_isReversePartiallyGreedyWith_one`

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Conservative, Partially Greedy, and Reverse Partially Greedy Biorthogonal Bases. (25 declarations; Dilworth, Kalton, Kutzarova & Temlyakov 2003; Dilworth, Kalton & Kutzarova 2003; Wojtaszczyk 2000)
- *theorem, close match* — Theorems proved under standard Lean axioms in Conservative, Partially Greedy, and Reverse Partially Greedy Biorthogonal Bases. (11 declarations; Dilworth, Kalton, Kutzarova & Temlyakov 2003; Dilworth, Kalton & Kutzarova 2003; Wojtaszczyk 2000)

**Sources**: [Temlyakov 2008](https://doi.org/10.1017/cbo9780511762291), *Greedy Approximation*; [Megginson 1998](https://doi.org/10.1007/978-1-4612-0603-3), *An Introduction to Banach Space Theory*; [Dilworth, Kalton, Kutzarova & Temlyakov 2003](https://doi.org/10.1007/s00365-002-0525-y), *The Thresholding Greedy Algorithm, Greedy Bases, and Duality*; [Dilworth, Kalton & Kutzarova 2003](https://doi.org/10.4064/sm159-1-4), *On the existence of almost greedy bases in Banach spaces*; [Wojtaszczyk 2000](https://doi.org/10.1006/jath.2000.3512), *Greedy Algorithm for General Biorthogonal Systems*


### Null-Solid Banach Sequence Spaces, Weight Families, and Schreier Space

`PaperLib.Analysis.GreedyBasis.SequenceCompletion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/GreedyBasis/SequenceCompletion.lean) · 98 public theorems · 18 definitions · 1,068 lines

Constructs a quotient-free Banach sequence space carrier `GreedyBasis.NullSolidSeq 𝕜 Φ` modeling the completion of `c_{00}(ℕ, 𝕜)` under the supremum norm `‖x‖_Φ = sup_{w ∈ Φ} ∑' n, w n * ‖x n‖` generated by an admissible family `Φ` of nonnegative finitely supported weight sequences (`GreedyBasis.WeightFamily`), establishes its canonical `1`-unconditional, `1`-Schauder, `1`-quasi-greedy, `1`-lattice-monotone `MarkushevichBasis` over `𝕜 ∈ {ℝ, ℂ}`, and instantiates the classical Schreier space `GreedyBasis.SchreierSpace 𝕜` with sharp democracy witnesses (`2`-super-democratic, not `1`-democratic).

**Main declarations**

- `GreedyBasis.ValidWeightFamily`, `GreedyBasis.WeightFamily`, `GreedyBasis.weightPair`, `GreedyBasis.summable_weight_mul_norm`, `GreedyBasis.weightPair_eq_sum_of_support_subset`, `GreedyBasis.IsBoundedWeightSeq`, `GreedyBasis.supWeightNorm`, `GreedyBasis.supWeightNorm_mono`, `GreedyBasis.supWeightNorm_single`, `GreedyBasis.supWeightNorm_single_one_bounds`
- `GreedyBasis.tailSeq`, `GreedyBasis.truncSeq`, `GreedyBasis.NullSolidSeq`, `GreedyBasis.NullSolidSeq.instNormedAddCommGroup`, `GreedyBasis.NullSolidSeq.instNormedSpace`, `GreedyBasis.NullSolidSeq.instCompleteSpace`, `GreedyBasis.NullSolidSeq.ofFiniteSupport`, `GreedyBasis.NullSolidSeq.mask`, `GreedyBasis.NullSolidSeq.single`, `GreedyBasis.NullSolidSeq.evalCLM`
- `GreedyBasis.NullSolidSeq.markushevichBasis`, `GreedyBasis.NullSolidSeq.not_finiteDimensional`, `GreedyBasis.NullSolidSeq.markushevichBasis_isUnconditionalWith_one`, `GreedyBasis.NullSolidSeq.markushevichBasis_isSchauderWith_one`, `GreedyBasis.NullSolidSeq.markushevichBasis_isQuasiGreedyWith_one`, `GreedyBasis.NullSolidSeq.norm_sum_le_of_norm_le`
- `GreedyBasis.IsSchreierSet`, `GreedyBasis.schreierWeightFamily`, `GreedyBasis.SchreierSpace`, `GreedyBasis.norm_schreier_basis_eq_one`, `GreedyBasis.schreier_isUnconditionalWith_one`, `GreedyBasis.norm_schreier_unsignedIndicatorSum_Ico`, `GreedyBasis.schreier_isSuperDemocraticWith_two`, `GreedyBasis.not_schreier_isDemocraticWith_one`, `GreedyBasis.not_schreier_isQuasiGreedyWith_half`

**Literature-linked results**

- *theorem, related* — Theorems proved under standard Lean axioms in Null-Solid Banach Sequence Spaces, Weight Families, and Schreier Space. (25 declarations; Garrigós, Hernández & Oikhberg 2013; Dilworth, Soto-Bajo & Temlyakov 2012; Dilworth, Kalton, Kutzarova & Temlyakov 2003)
- *theorem, related* — Theorems proved under standard Lean axioms in Null-Solid Banach Sequence Spaces, Weight Families, and Schreier Space. (25 declarations; Garrigós, Hernández & Oikhberg 2013; Dilworth, Soto-Bajo & Temlyakov 2012; Dilworth, Kalton, Kutzarova & Temlyakov 2003)
- *theorem, related* — Theorems proved under standard Lean axioms in Null-Solid Banach Sequence Spaces, Weight Families, and Schreier Space. (25 declarations; Garrigós, Hernández & Oikhberg 2013; Dilworth, Soto-Bajo & Temlyakov 2012; Dilworth, Kalton, Kutzarova & Temlyakov 2003)
- *theorem, related* — Theorems proved under standard Lean axioms in Null-Solid Banach Sequence Spaces, Weight Families, and Schreier Space. (23 declarations; Garrigós, Hernández & Oikhberg 2013; Dilworth, Soto-Bajo & Temlyakov 2012; Dilworth, Kalton, Kutzarova & Temlyakov 2003)

**Sources**: [Temlyakov 2008](https://doi.org/10.1017/cbo9780511762291), *Greedy Approximation*; [Megginson 1998](https://doi.org/10.1007/978-1-4612-0603-3), *An Introduction to Banach Space Theory*; [Garrigós, Hernández & Oikhberg 2013](https://doi.org/10.1007/s00365-013-9209-z), *Lebesgue-Type Inequalities for Quasi-greedy Bases*; [Dilworth, Soto-Bajo & Temlyakov 2012](https://doi.org/10.4064/sm211-1-3), *Quasi-greedy bases and Lebesgue-type inequalities*; [Dilworth, Kalton, Kutzarova & Temlyakov 2003](https://doi.org/10.1007/s00365-002-0525-y), *The Thresholding Greedy Algorithm, Greedy Bases, and Duality*


### Strong Partially Greedy Bases, Partial Symmetry, and Reverse Conservativeness

`PaperLib.Analysis.GreedyBasis.StrongPartiallyGreedy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/GreedyBasis/StrongPartiallyGreedy.lean) · 37 public theorems · 9 definitions · 806 lines

Develops the best `m`-step partial-sum approximation error `partialSigmaError` (`σ̂_m(x)`), strong partially greedy Markushevich bases, reverse and super-reverse conservative bases, partial symmetry for largest coefficients (`PSLC`) together with its projection formulation, and the quantitative and qualitative characterizations of Berasategui–Berná–Lassalle and Berná in normed spaces over `𝕜 ∈ {ℝ, ℂ}`.

**Main declarations**

- `GreedyBasis.MarkushevichBasis.partialSigmaError`, `GreedyBasis.MarkushevichBasis.partialSigmaError_nonneg`, `GreedyBasis.MarkushevichBasis.partialSigmaError_le_norm_sub_partialSum`, `GreedyBasis.MarkushevichBasis.partialSigmaError_le_betaError`, `GreedyBasis.MarkushevichBasis.partialSigmaError_le_norm`, `GreedyBasis.MarkushevichBasis.partialSigmaError_antitone`, `GreedyBasis.MarkushevichBasis.sigmaError_le_partialSigmaError`
- `GreedyBasis.MarkushevichBasis.IsStrongPartiallyGreedyWith`, `GreedyBasis.MarkushevichBasis.IsStrongPartiallyGreedy`, `GreedyBasis.MarkushevichBasis.IsStrongPartiallyGreedyWith.one_le`, `GreedyBasis.MarkushevichBasis.IsStrongPartiallyGreedyWith.isQuasiGreedyWith`, `GreedyBasis.MarkushevichBasis.IsStrongPartiallyGreedyWith.isPartiallyGreedyWith`, `GreedyBasis.MarkushevichBasis.IsGreedyWith.isStrongPartiallyGreedyWith`
- `GreedyBasis.MarkushevichBasis.IsReverseConservativeWith`, `GreedyBasis.MarkushevichBasis.IsReverseConservative`, `GreedyBasis.MarkushevichBasis.IsSuperReverseConservativeWith`, `GreedyBasis.MarkushevichBasis.IsSuperReverseConservative`, `MarkushevichBasis.isReverseConservative_iff_isSuperReverseConservative_of_isQuasiGreedy`
- `GreedyBasis.MarkushevichBasis.IsPartiallySymmetricForLargestCoeffsWith`, `GreedyBasis.MarkushevichBasis.IsPartiallySymmetricForLargestCoeffs`, `GreedyBasis.MarkushevichBasis.IsPartiallySymmetricForLargestCoeffsWith.one_le`, `GreedyBasis.MarkushevichBasis.isPartiallySymmetricForLargestCoeffsWith_iff_proj`
- In `GreedyBasis.MarkushevichBasis`: `IsStrongPartiallyGreedyWith.isQuasiGreedyWith_and_isPartiallySymmetricForLargestCoeffsWith`, `IsQuasiGreedyWith.isStrongPartiallyGreedyWith_of_isPartiallySymmetricForLargestCoeffsWith`, `isStrongPartiallyGreedyWith_one_iff`, `IsQuasiGreedyWith.isPartiallySymmetricForLargestCoeffsWith_of_isSuperConservativeWith`, `isStrongPartiallyGreedy_tfae`, `IsSchauder.isStrongPartiallyGreedy_iff_isPartiallyGreedy`
- `ZeroAtInftyContinuousMap.markushevichBasis_isStrongPartiallyGreedyWith_one`, `ZeroAtInftyContinuousMap.markushevichBasis_isPartiallySymmetricForLargestCoeffsWith_one`, `ZeroAtInftyContinuousMap.markushevichBasis_isSuperReverseConservativeWith_one`, `ZeroAtInftyContinuousMap.not_markushevichBasis_isStrongPartiallyGreedyWith_half`

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Strong Partially Greedy Bases, Partial Symmetry, and Reverse Conservativeness. (25 declarations; Dilworth, Kalton, Kutzarova & Temlyakov 2003; Dilworth, Kalton & Kutzarova 2003; Wojtaszczyk 2000)
- *theorem, close match* — Theorems proved under standard Lean axioms in Strong Partially Greedy Bases, Partial Symmetry, and Reverse Conservativeness. (12 declarations; Dilworth, Kalton, Kutzarova & Temlyakov 2003; Dilworth, Kalton & Kutzarova 2003; Wojtaszczyk 2000)

**Sources**: [Temlyakov 2008](https://doi.org/10.1017/cbo9780511762291), *Greedy Approximation*; [Megginson 1998](https://doi.org/10.1007/978-1-4612-0603-3), *An Introduction to Banach Space Theory*; [Dilworth, Kalton, Kutzarova & Temlyakov 2003](https://doi.org/10.1007/s00365-002-0525-y), *The Thresholding Greedy Algorithm, Greedy Bases, and Duality*; [Dilworth, Kalton & Kutzarova 2003](https://doi.org/10.4064/sm159-1-4), *On the existence of almost greedy bases in Banach spaces*; [Wojtaszczyk 2000](https://doi.org/10.1006/jath.2000.3512), *Greedy Algorithm for General Biorthogonal Systems*


### Truncation Operators and Uniform Boundedness for Quasi-Greedy Bases

`PaperLib.Analysis.GreedyBasis.Truncation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/GreedyBasis/Truncation.lean) · 55 public theorems · 12 definitions · 1,104 lines

Flags: 1 formalization caveat

Develops the unit sign scalar `unitSign`, restricted/full/level truncation operators `U(x, A)`, `T(x, A)`, `T_α(x, A)`, the sharp `p`-Banach truncation constant `etaP p u`, equivalent-norm transfer via `WithRenorm`, and the Albiac–Ansorena–Berná–Wojtaszczyk uniform boundedness theorem for truncation operators of quasi-greedy bases in `p`-Banach and general quasi-Banach spaces over `𝕜 ∈ {ℝ, ℂ}`.

**Main declarations**

- `GreedyBasis.unitSign`, `GreedyBasis.norm_unitSign`, `GreedyBasis.unitSign_mul_norm`
- `GreedyBasis.etaPIntegrand`, `GreedyBasis.etaP`, `GreedyBasis.one_le_etaP`, `GreedyBasis.etaP_pos`, `GreedyBasis.exists_isMinOn_etaP`
- `GreedyBasis.MarkushevichBasis.restrictedTruncation`, `GreedyBasis.MarkushevichBasis.truncation`, `GreedyBasis.MarkushevichBasis.levelTruncation`, `GreedyBasis.MarkushevichBasis.restrictedTruncationNorm`, `GreedyBasis.MarkushevichBasis.truncationNorm`, `GreedyBasis.MarkushevichBasis.IsStrongQuasiGreedyWith`, `GreedyBasis.MarkushevichBasis.IsQuasiGreedyWith.isStrongQuasiGreedyWith_of_isPSubadditiveNorm`
- `GreedyBasis.MarkushevichBasis.norm_restrictedTruncation_le_of_isPSubadditiveNorm`, `GreedyBasis.MarkushevichBasis.IsStrongQuasiGreedyWith.restrictedTruncationNorm_le`, `GreedyBasis.MarkushevichBasis.IsQuasiGreedyWith.restrictedTruncationNorm_le`, `GreedyBasis.MarkushevichBasis.IsQuasiGreedyWith.restrictedTruncationNorm_le_banach`, `GreedyBasis.MarkushevichBasis.IsQuasiGreedyWith.truncationNorm_le`, `GreedyBasis.MarkushevichBasis.IsStrongQuasiGreedyWith.truncationNorm_le`, `GreedyBasis.MarkushevichBasis.IsQuasiGreedyWith.norm_levelTruncation_le`, `GreedyBasis.MarkushevichBasis.IsStrongQuasiGreedyWith.norm_levelTruncation_le`, `GreedyBasis.MarkushevichBasis.IsStrongQuasiGreedyWith.norm_levelTruncation_le_two_rpow`
- `GreedyBasis.MarkushevichBasis.WithRenorm`, `GreedyBasis.MarkushevichBasis.WithRenorm.isQuasiNormedSpace`, `GreedyBasis.MarkushevichBasis.WithRenorm.transferBasis`, `GreedyBasis.MarkushevichBasis.WithRenorm.aokiRolewiczNorm`, `GreedyBasis.MarkushevichBasis.IsQuasiGreedy.exists_truncation_bound`
- `ZeroAtInftyContinuousMap.markushevichBasis_isStrongQuasiGreedyWith_one`, `ZeroAtInftyContinuousMap.markushevichBasis_restrictedTruncationNorm_eq_one`

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Truncation Operators and Uniform Boundedness for Quasi-Greedy Bases. (25 declarations; Dilworth, Kalton, Kutzarova & Temlyakov 2003; Dilworth, Kalton & Kutzarova 2003; Wojtaszczyk 2000)
- *theorem, close match* — Theorems proved under standard Lean axioms in Truncation Operators and Uniform Boundedness for Quasi-Greedy Bases. (25 declarations; Dilworth, Kalton, Kutzarova & Temlyakov 2003; Dilworth, Kalton & Kutzarova 2003; Wojtaszczyk 2000)
- *theorem, close match* — Theorems proved under standard Lean axioms in Truncation Operators and Uniform Boundedness for Quasi-Greedy Bases. (5 declarations; Dilworth, Kalton, Kutzarova & Temlyakov 2003; Dilworth, Kalton & Kutzarova 2003; Wojtaszczyk 2000)

**Sources**: [Temlyakov 2008](https://doi.org/10.1017/cbo9780511762291), *Greedy Approximation*; [Megginson 1998](https://doi.org/10.1007/978-1-4612-0603-3), *An Introduction to Banach Space Theory*; [Dilworth, Kalton, Kutzarova & Temlyakov 2003](https://doi.org/10.1007/s00365-002-0525-y), *The Thresholding Greedy Algorithm, Greedy Bases, and Duality*; [Dilworth, Kalton & Kutzarova 2003](https://doi.org/10.4064/sm159-1-4), *On the existence of almost greedy bases in Banach spaces*; [Wojtaszczyk 2000](https://doi.org/10.1006/jath.2000.3512), *Greedy Algorithm for General Biorthogonal Systems*


