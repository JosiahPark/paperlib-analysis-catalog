# Mean Inequalities

Area `PaperLib.Analysis.MeanInequalities` of DeepMind's PaperLib: 15 modules, 516 public theorems, 34 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BajraktarevicMean/Basic` | 54 | Open-Interval Inverse Calculus, Multivariate Means, and Generalized Bajraktarević Means |
| `BajraktarevicMean/DiagonalDerivatives` | 9 | Diagonal Partial Derivatives and Smoothness of Generalized Bajraktarević Means |
| `BajraktarevicMean/LocalCriterion` | 8 | Páles–Zakaria Local Comparison Criterion for Multivariate Means |
| `ENNRealInequalities` | 4 | Extended Nonnegative Real Inequalities, Dyadic Bands, and Geometric Telescoping |
| `GeneralizedMeans/Asymptotics` | 10 | Continuity, Strict Monotonicity, and Asymptotics of Generalized Means |
| `GeneralizedMeans/Basic` | 45 | Generalized Kolmogorov, Hölder, and Lehmer Means |
| `MajorizationSchur/HardyPolyaMuirhead` | 74 | Hardy–Littlewood–Pólya Majorization, Schur–Ostrowski Criterion, and Muirhead's Inequality |
| `MajorizationSchur/KantorovichPolyaGruss` | 69 | Kantorovich, Pólya–Szegő, Cassels, Chebyshev, Popoviciu, and Grüss Inequalities |
| `PowerMean/Basic` | 27 | Extended-Order Generalized Power Means |
| `RealClamp` | 12 | Symmetric Real Clamping and Tail-Truncation Inequalities |
| `RealInequalities` | 44 | Elementary Real, Power-Sum, and Cauchy–Schwarz Inequalities |
| `ReverseYoung/Basic` | 31 | Reverse Young Inequalities: Kittaneh–Manasrah and Kantorovich Bounds |
| `ReverseYoung/Conjugate` | 12 | Conjugate Reverse Young Inequalities and Exponential Corollaries |
| `SlopeMajorizationInterop/SlopeKaramataBridge` | 53 | Convex Slope Sequences, Majorization, and Karamata Product Inequalities |
| `StolarskyMean/Basic` | 64 | The Identric and Stolarsky One-Parameter Means |

### Open-Interval Inverse Calculus, Multivariate Means, and Generalized Bajraktarević Means

`PaperLib.Analysis.MeanInequalities.BajraktarevicMean.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MeanInequalities/BajraktarevicMean/Basic.lean) · 54 public theorems · 6 definitions · 957 lines

Flags: 2 formalization caveats

This module establishes foundational real-analysis infrastructure for one-dimensional open-interval inverse functions, general `n`-variable means and mean-comparison predicates, and generalized **Bajraktarević means** on nonempty open real intervals:

1. **Open-interval inverse functions (`PaperLib.Real.intervalInv`) and derivative formulas**: Darboux sign permanence (`PaperLib.Real.IsOpenInterval.deriv_pos_or_neg`), strict monotonicity or antitonicity and injectivity on nonempty open intervals (`PaperLib.Real.IsOpenInterval.strictMonoOn_of_deriv_pos`, `PaperLib.Real.IsOpenInterval.strictAntiOn_of_deriv_neg`, `PaperLib.Real.IsOpenInterval.strictMonoOn_or_strictAntiOn`, `PaperLib.Real.injOn_of_strictMono_or_strictAnti`), openness and open-interval preservation of images (`PaperLib.Real.IsOpenInterval.isOpen_image`, `PaperLib.Real.IsOpenInterval.image`), left/right inverse and order-equivalence APIs (`PaperLib.Real.intervalInv_apply_eq`, `PaperLib.Real.apply_intervalInv_eq`, `PaperLib.Real.intervalInv_mem`, `PaperLib.Real.intervalInv_le_intervalInv_iff`, `PaperLib.Real.intervalInv_le_intervalInv_iff_of_strictAnti`), continuity (`PaperLib.Real.continuousOn_intervalInv`), first and second inverse derivative formulas (`PaperLib.Real.hasDerivAt_intervalInv`, `PaperLib.Real.hasDerivAt_deriv_intervalInv`), and `C^ℓ` inverse regularity (`PaperLib.Real.contDiffOn_intervalInv`).
2. **General `n`-variable means and comparison predicates**: `PaperLib.Real.IsMeanOn` (`_def`, `_iff`, `apply_mem`, `apply_diag`), `PaperLib.Real.IsStrictMeanOn` (`_def`, `_iff`, `isMeanOn`), `PaperLib.Real.LocallySmallerOn` (`_def`, `_iff`, `refl`, `trans`), and `PaperLib.Real.GloballySmallerOn` (`_def`, `_iff`, `locallySmallerOn`).
3. **Generalized Bajraktarević means (`PaperLib.Real.bajraktarevicMean`)**: definition `f⁻¹((∑ i, p i (x i) * f (x i)) / ∑ i, p i (x i))` via `PaperLib.Real.intervalInv`, weighted-average image membership (`PaperLib.Real.weightedAvg_mem_image`), range membership and functional inversion (`PaperLib.Real.bajraktarevicMean_mem`, `PaperLib.Real.apply_bajraktarevicMean`), diagonal idempotence (`PaperLib.Real.bajraktarevicMean_diag`), unary collapse (`PaperLib.Real.bajraktarevicMean_finOne`), domain congruence (`PaperLib.Real.bajraktarevicMean_congr`), weak and strict mean properties (`PaperLib.Real.isMeanOn_bajraktarevicMean`, `PaperLib.Real.isStrictMeanOn_bajraktarevicMean`), threshold comparison equivalences (`PaperLib.Real.bajraktarevicMean_le_iff`), and concrete arithmetic/geometric comparisons on `(0, ∞)`.

**Main definitions**

- `PaperLib.Real.intervalInv`
- `PaperLib.Real.IsMeanOn`
- `PaperLib.Real.IsStrictMeanOn`
- `PaperLib.Real.LocallySmallerOn`
- `PaperLib.Real.GloballySmallerOn`
- `PaperLib.Real.bajraktarevicMean`

**Main results**

- `PaperLib.Real.IsOpenInterval.deriv_pos_or_neg`, `PaperLib.Real.IsOpenInterval.strictMonoOn_of_deriv_pos`, `PaperLib.Real.IsOpenInterval.strictAntiOn_of_deriv_neg`, `PaperLib.Real.IsOpenInterval.strictMonoOn_or_strictAntiOn`, `PaperLib.Real.injOn_of_strictMono_or_strictAnti`, `PaperLib.Real.IsOpenInterval.isOpen_image`, `PaperLib.Real.IsOpenInterval.image`, `PaperLib.Real.intervalInv_apply_eq`, `PaperLib.Real.apply_intervalInv_eq`, `PaperLib.Real.intervalInv_mem`, `PaperLib.Real.intervalInv_le_intervalInv_iff`, `PaperLib.Real.intervalInv_lt_intervalInv_iff`, `PaperLib.Real.intervalInv_le_intervalInv_iff_of_strictAnti`, `PaperLib.Real.intervalInv_lt_intervalInv_iff_of_strictAnti`, `PaperLib.Real.continuousOn_intervalInv`, `PaperLib.Real.hasDerivAt_intervalInv`, `PaperLib.Real.hasDerivAt_deriv_intervalInv`, `PaperLib.Real.contDiffOn_intervalInv`.
- `PaperLib.Real.weightedAvg_mem_image`, `PaperLib.Real.bajraktarevicMean_mem`, `PaperLib.Real.apply_bajraktarevicMean`, `PaperLib.Real.bajraktarevicMean_diag`, `PaperLib.Real.bajraktarevicMean_finOne`, `PaperLib.Real.bajraktarevicMean_congr`, `PaperLib.Real.isMeanOn_bajraktarevicMean`, `PaperLib.Real.isStrictMeanOn_bajraktarevicMean`, `PaperLib.Real.bajraktarevicMean_le_iff`, `PaperLib.Real.le_bajraktarevicMean_iff`, `PaperLib.Real.bajraktarevicMean_le_iff_of_strictAnti`, `PaperLib.Real.le_bajraktarevicMean_iff_of_strictAnti`, `PaperLib.Real.bajraktarevicMean_le_bajraktarevicMean_iff`.
- `PaperLib.Real.arithBajraktarevicMean_Ioi_eq`, `PaperLib.Real.geomBajraktarevicMean_Ioi_two_eq`, `PaperLib.Real.isStrictMeanOn_geomBajraktarevicMean_Ioi`, `PaperLib.Real.isStrictMeanOn_arithBajraktarevicMean_Ioi`, `PaperLib.Real.geomBajraktarevicMean_globallySmallerOn_arith`.

**Literature-linked results**

- *theorem, close match* — Darboux sign permanence, smooth open-interval inverse calculus, reflexivity/idempotence and strict mean properties of Bajraktarevic means, and arithmetic-geometric comparison witnesses. (54 declarations; Matkowski 1999; Abramovich, Klaričić Bakula, Matić & Pečarić 2005)

**Sources**: [Bullen 2003](https://doi.org/10.1007/978-94-017-0399-4), *Handbook of Means and Their Inequalities*; [Matkowski 1999](https://doi.org/10.1007/s000100050072), *Invariant and complementary quasi-arithmetic means*; [Abramovich, Klaričić Bakula, Matić & Pečarić 2005](https://doi.org/10.1016/j.jmaa.2004.10.027), *A variant of Jensen–Steffensen's inequality and quasi-arithmetic means*


### Diagonal Partial Derivatives and Smoothness of Generalized Bajraktarević Means

`PaperLib.Analysis.MeanInequalities.BajraktarevicMean.DiagonalDerivatives` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MeanInequalities/BajraktarevicMean/DiagonalDerivatives.lean) · 9 public theorems · 0 definitions · 891 lines

This module establishes the first- and second-order diagonal partial derivative formulas and higher-order `C^ℓ` smoothness on `I ^ n` for generalized Bajraktarević means `PaperLib.Real.bajraktarevicMean I f p` on a nonempty open real interval `I`:

1. **First-order diagonal slice derivative (`PaperLib.Real.hasDerivAt_bajraktarevicMean_slice`)**: along any coordinate slice `t ↦ bajraktarevicMean I f p (Function.update (fun _ ↦ y) i t)` at `y ∈ I`, assuming only continuity of `p i` on `I` and positivity of all weights `p k`, the derivative at `y` equals `p i y / ∑ k, p k y`.
2. **Pure second-order diagonal slice derivative (`PaperLib.Real.hasDerivAt_deriv_bajraktarevicMean_slice`)**: when `p i` is `C^1` on `I` and `deriv f` is differentiable at `y ∈ I`, the first slice derivative `t ↦ deriv (fun s ↦ bajraktarevicMean I f p (Function.update (fun _ ↦ y) i s)) t` is differentiable at `y` with derivative `2 * deriv (p i) y * ((∑ k, p k y) - p i y) / (∑ k, p k y) ^ 2 + p i y * ((∑ k, p k y) - p i y) / (∑ k, p k y) ^ 2 * (deriv (deriv f) y / deriv f y)`.
3. **Mixed second-order diagonal slice derivative (`PaperLib.Real.hasDerivAt_mixed_bajraktarevicMean_slice`)**: for distinct coordinates `i ≠ j` with `p i` and `p j` differentiable on `I` and `deriv f` differentiable at `y ∈ I`, the mixed slice derivative `s ↦ deriv (fun t ↦ bajraktarevicMean I f p (Function.update (Function.update (fun _ ↦ y) i s) j t)) y` is differentiable at `y` with derivative `-(deriv (p i) y * p j y + p i y * deriv (p j) y) / (∑ k, p k y) ^ 2 - (p i y * p j y) / (∑ k, p k y) ^ 2 * (deriv (deriv f) y / deriv f y)`.
4. **`C^ℓ` regularity on `I ^ n` (`PaperLib.Real.contDiffOn_bajraktarevicMean`)**: for `1 ≤ ℓ`, if `f` and every `p k` are `C^ℓ` on `I`, `deriv f` is nonvanishing on `I`, and `0 < n`, then `bajraktarevicMean I f p` is `C^ℓ` on `Set.pi Set.univ fun _ : Fin n ↦ I`.
5. **Twice Fréchet differentiability along the diagonal and Hessian entries**: `PaperLib.Real.twiceFDerivAt_bajraktarevicMean_diag` proves that when `f` is differentiable on `I` with `deriv f` nonvanishing and differentiable on `I` and each `p k` is `C^1` on `I`, `bajraktarevicMean I f p` is differentiable on a neighborhood of `(y, …, y)` and `fderiv ℝ (bajraktarevicMean I f p)` is Fréchet differentiable at `(y, …, y)`; `PaperLib.Real.fderiv_bajraktarevicMean_diag_single`, `PaperLib.Real.fderiv_two_bajraktarevicMean_diag_single_self`, `PaperLib.Real.fderiv_two_bajraktarevicMean_diag_single_of_ne`, and `PaperLib.Real.fderiv_two_bajraktarevicMean_diag_single` evaluate the first- and second-order coordinate Fréchet derivatives at `(y, …, y)` on standard basis vectors `Pi.single i 1`.

**Main results**

- `PaperLib.Real.hasDerivAt_bajraktarevicMean_slice`
- `PaperLib.Real.hasDerivAt_deriv_bajraktarevicMean_slice`
- `PaperLib.Real.hasDerivAt_mixed_bajraktarevicMean_slice`
- `PaperLib.Real.contDiffOn_bajraktarevicMean`
- `PaperLib.Real.twiceFDerivAt_bajraktarevicMean_diag`
- `PaperLib.Real.fderiv_bajraktarevicMean_diag_single`
- `PaperLib.Real.fderiv_two_bajraktarevicMean_diag_single_self`
- `PaperLib.Real.fderiv_two_bajraktarevicMean_diag_single_of_ne`
- `PaperLib.Real.fderiv_two_bajraktarevicMean_diag_single`

**Literature-linked results**

- *theorem, close match* — First-order, pure second-order, and mixed second-order diagonal slice derivatives, higher-order smoothness, and diagonal Frechet Hessian formulas for generalized Bajraktarevic means. (9 declarations; Páles & Zakaria 2017; Páles & Zakaria 2019)

**Sources**: [Bullen 2003](https://doi.org/10.1007/978-94-017-0399-4), *Handbook of Means and Their Inequalities*; [Páles & Zakaria 2017](https://doi.org/10.1016/j.jmaa.2017.05.073), *On the local and global comparison of generalized Bajraktarević means*; [Páles & Zakaria 2019](https://doi.org/10.1007/s00025-019-1141-5), *On the Equality of Bajraktarević Means to Quasi-Arithmetic Means*


### Páles–Zakaria Local Comparison Criterion for Multivariate Means

`PaperLib.Analysis.MeanInequalities.BajraktarevicMean.LocalCriterion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MeanInequalities/BajraktarevicMean/LocalCriterion.lean) · 8 public theorems · 0 definitions · 722 lines

This module establishes the first- and second-order infinitesimal characterization of local dominance `PaperLib.Real.LocallySmallerOn` for smooth `n`-variable means on nonempty open real intervals, together with the Lagrange sum-of-squares positive definiteness criterion for the diagonal Hessian difference of generalized Bajraktarević means:

1. **Second-order Fréchet derivatives in standard basis directions**: `PaperLib.Real.fderiv_two_single_eq_add_smul`, `PaperLib.Real.fderiv_two_single_self`, `PaperLib.Real.fderiv_two_single_eq_iterated_partial`, and `PaperLib.Real.fderiv_two_single_eq_iterated_partial_symm`.
2. **Páles–Zakaria first- and second-order necessary conditions**: `PaperLib.Real.partialDeriv_diag_eq_of_locallySmallerOn` and `PaperLib.Real.hessianSubmatrix_posSemidef_of_locallySmallerOn`.
3. **Páles–Zakaria second-order sufficient condition**: `PaperLib.Real.locallySmallerOn_of_hessianSubmatrix_posDef`.
4. **Weighted rank-one perturbed diagonal Hessian positivity**: `PaperLib.Matrix.posDef_bajraktarevicHessianDiff`.

**Main results**

- `PaperLib.Real.fderiv_two_single_eq_add_smul`
- `PaperLib.Real.fderiv_two_single_self`
- `PaperLib.Real.fderiv_two_single_eq_iterated_partial`
- `PaperLib.Real.fderiv_two_single_eq_iterated_partial_symm`
- `PaperLib.Real.partialDeriv_diag_eq_of_locallySmallerOn`
- `PaperLib.Real.hessianSubmatrix_posSemidef_of_locallySmallerOn`
- `PaperLib.Real.locallySmallerOn_of_hessianSubmatrix_posDef`
- `PaperLib.Matrix.posDef_bajraktarevicHessianDiff`

**Literature-linked results**

- *theorem, exact match* — Pales-Zakaria first- and second-order necessary and sufficient diagonal Hessian conditions for local dominance of smooth multivariate means and Bajraktarevic Hessian positivity. (8 declarations; Páles & Zakaria 2017; Páles & Zakaria 2019)

**Sources**: [Bullen 2003](https://doi.org/10.1007/978-94-017-0399-4), *Handbook of Means and Their Inequalities*; [Páles & Zakaria 2017](https://doi.org/10.1016/j.jmaa.2017.05.073), *On the local and global comparison of generalized Bajraktarević means*; [Páles & Zakaria 2019](https://doi.org/10.1007/s00025-019-1141-5), *On the Equality of Bajraktarević Means to Quasi-Arithmetic Means*


### Extended Nonnegative Real Inequalities, Dyadic Bands, and Geometric Telescoping

`PaperLib.Analysis.MeanInequalities.ENNRealInequalities` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MeanInequalities/ENNRealInequalities.lean) · 4 public theorems · 0 definitions · 211 lines

This module collects discrete analytic estimates over `ℝ≥0∞` and `ℝ` tailored for iteration and dyadic decomposition arguments: a dyadic band covering lemma over `ℝ`, discrete `ℓ²`–`ℓ^q` Hölder and Cauchy–Schwarz inequalities on finite sets in `ℝ≥0∞`, and an abstract geometric telescoping induction in `ℝ≥0∞`. All theorems are proved unconditionally under standard Lean axioms.

**Main results**

- `PaperLib.Analysis.MeanInequalities.dyadic_band_exists`: dyadic band covering lemma over `ℝ`.
- `PaperLib.Analysis.MeanInequalities.ennreal_finset_l2_le_lq`: discrete Hölder inequality in `ℝ≥0∞` from `ℓ²` to `ℓ^q` for `2 ≤ q` and `0 ≤ β`.
- `PaperLib.Analysis.MeanInequalities.ennreal_finset_mul_le_l2`: discrete Cauchy–Schwarz inequality on a finite set in `ℝ≥0∞`.
- `PaperLib.Analysis.MeanInequalities.telescoping_geom_induction`: abstract geometric telescoping induction in `ℝ≥0∞`.

**Literature-linked results**

- *theorem, close match* — Unconditional proofs under standard Lean axioms of dyadic band covering over ℝ, discrete l2-lq Holder and Cauchy-Schwarz inequalities on finite sets in ℝ≥0∞, and geometric telescoping induction. (4 declarations; Mitrinović 1970; Hardy, Littlewood & Pólya 1952)

**Sources**: [Mitrinović 1970](https://doi.org/10.1007/978-3-642-99970-3), *Analytic Inequalities*; Hardy, Littlewood & Pólya 1952, *Inequalities*


### Continuity, Strict Monotonicity, and Asymptotics of Generalized Means

`PaperLib.Analysis.MeanInequalities.GeneralizedMeans.Asymptotics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MeanInequalities/GeneralizedMeans/Asymptotics.lean) · 10 public theorems · 0 definitions · 615 lines

This module establishes the analytic regularity, strict order monotonicity, sharp strict Lehmer–Hölder comparisons, and extremal asymptotic limits (`α → ±∞`) for weighted Hölder power means (`PaperLib.Real.holderMean`) and weighted Lehmer means (`PaperLib.Real.lehmerMean`).

**Main results**

- `PaperLib.Real.continuous_holderMean`: continuity of `α ↦ holderMean s w x α` on all of `ℝ` (including the logarithmic limit at `α = 0`).
- `PaperLib.Real.continuous_lehmerMean`: continuity of `α ↦ lehmerMean s w x α` on all of `ℝ`.
- `PaperLib.Real.tendsto_holderMean_atTop`, `PaperLib.Real.tendsto_holderMean_atBot`: convergence of `PaperLib.Real.holderMean s w x α` to `s.sup' hs x` as `α → +∞` and to `s.inf' hs x` as `α → -∞`.
- `PaperLib.Real.tendsto_lehmerMean_atTop`, `PaperLib.Real.tendsto_lehmerMean_atBot`: convergence of `PaperLib.Real.lehmerMean s w x α` to `s.sup' hs x` as `α → +∞` and to `s.inf' hs x` as `α → -∞`.
- `PaperLib.Real.strictMono_lehmerMean`, `PaperLib.Real.strictMono_holderMean`: strict monotonicity in `α` under nonnegative weights with at least two distinct positive-weight sample values.
- `PaperLib.Real.lehmerMean_lt_holderMean_of_lt_one`, `PaperLib.Real.holderMean_lt_lehmerMean_of_one_lt`: strict separation `lehmerMean < holderMean` for `α < 1` and `holderMean < lehmerMean` for `1 < α`.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Continuity, Strict Monotonicity, and Asymptotics of Generalized Means. (10 declarations; Lin 1974; Zhao, Zhou, Wang & Chu 2019; Chu & Wang 2011)

**Sources**: [Bullen 2003](https://doi.org/10.1007/978-94-017-0399-4), *Handbook of Means and Their Inequalities*; [Mitrinović 1970](https://doi.org/10.1007/978-3-642-99970-3), *Analytic Inequalities*; [Lin 1974](https://doi.org/10.1080/00029890.1974.11993684), *The Power Mean and the Logarithmic Mean*; [Zhao, Zhou, Wang & Chu 2019](https://doi.org/10.1186/s13660-019-1991-0), *On approximating the quasi-arithmetic mean*; [Chu & Wang 2011](https://doi.org/10.1007/s00025-010-0090-9), *Optimal Lehmer Mean Bounds for the Toader Mean*


### Generalized Kolmogorov, Hölder, and Lehmer Means

`PaperLib.Analysis.MeanInequalities.GeneralizedMeans.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MeanInequalities/GeneralizedMeans/Basic.lean) · 45 public theorems · 5 definitions · 1,162 lines

This module develops the real-analytic theory of **Kolmogorov generalized `f`-means**, **weighted Hölder (power) means**, **weighted Lehmer means**, and their associated **value-selection `v`-weights** on finite datasets.

**Main definitions**

- `PaperLib.Real.kolmogorovMean`: Kolmogorov's quasi-arithmetic `f`-mean via `Function.invFunOn f (Set.Ici 0)`.
- `PaperLib.Real.holderMean`: weighted Hölder power mean of order `α ∈ ℝ`.
- `PaperLib.Real.lehmerMean`: weighted Lehmer mean `(∑ i ∈ s, w i * x i ^ α) / (∑ i ∈ s, w i * x i ^ (α - 1))`.
- `PaperLib.Real.lehmerWeight`, `PaperLib.Real.holderWeight`: value-selection `v`-weights.

**Main results**

- `PaperLib.Real.kolmogorovMean_eq_of_eq`, `PaperLib.Real.kolmogorovMean_const`, `PaperLib.Real.inf'_le_kolmogorovMean`, `PaperLib.Real.kolmogorovMean_le_sup'`: uniqueness, idempotence on constants, and internality bounds via the intermediate value theorem.
- `PaperLib.Real.holderMean_zero`, `PaperLib.Real.holderMean_apply_of_ne_zero`, `PaperLib.Real.holderMean_one`, `PaperLib.Real.holderMean_neg_one`, `PaperLib.Real.holderMean_const`, `PaperLib.Real.holderMean_pos`, `PaperLib.Real.holderMean_rpow_eq`, `PaperLib.Real.inf'_le_holderMean`, `PaperLib.Real.holderMean_le_sup'`, `PaperLib.Real.holderMean_eq_kolmogorovMean`: classical arithmetic (`α = 1`), geometric (`α = 0`), and harmonic (`α = -1`) specializations, power-sum identity, positivity, internality, and identification with `PaperLib.Real.kolmogorovMean` for unweighted positive orders.
- `PaperLib.Real.lehmerMean_one`, `PaperLib.Real.lehmerMean_zero`, `PaperLib.Real.lehmerMean_half_pair`, `PaperLib.Real.lehmerMean_const`, `PaperLib.Real.lehmerMean_pos`, `PaperLib.Real.inf'_le_lehmerMean`, `PaperLib.Real.lehmerMean_le_sup'`, `PaperLib.Real.lehmerMean_eq_holderMean_div`: arithmetic, harmonic, and binary geometric midpoint specializations, internality bounds, and the bridge identity `lehmerMean s w x α = holderMean s w x α ^ α / holderMean s w x (α - 1) ^ (α - 1)`.
- `PaperLib.Real.sum_lehmerWeight_eq_one`, `PaperLib.Real.sum_lehmerWeight_mul_eq_lehmerMean`, `PaperLib.Real.sum_holderWeight_eq_holderMean_rpow`, `PaperLib.Real.sum_holderWeight_mul_rpow_eq_holderMean`, `PaperLib.Real.strictMono_lehmerWeight_one`, `PaperLib.Real.strictAnti_lehmerWeight_zero`, `PaperLib.Real.strictAnti_holderWeight_of_lt_one`, `PaperLib.Real.strictMono_holderWeight_of_one_lt`: summation identities, binary Lehmer weight monotonicity, and threshold monotonicity of Hölder weights around `1`.
- `PaperLib.Real.holderMean_mono`, `PaperLib.Real.lehmerMean_mono`, `PaperLib.Real.lehmerMean_le_holderMean_of_le_one`, `PaperLib.Real.holderMean_le_lehmerMean_of_one_le`, `PaperLib.Real.lehmerMean_le_holderMean_one`, `PaperLib.Real.holderMean_one_le_lehmerMean`: monotonicity in `α` for both families and sharp comparisons across `α = 1`.

**Literature-linked results**

- *theorem, related* — Theorems proved under standard Lean axioms in Generalized Kolmogorov, Hölder, and Lehmer Means. (25 declarations; Lin 1974; Zhao, Zhou, Wang & Chu 2019; Chu & Wang 2011)
- *theorem, related* — Theorems proved under standard Lean axioms in Generalized Kolmogorov, Hölder, and Lehmer Means. (20 declarations; Lin 1974; Zhao, Zhou, Wang & Chu 2019; Chu & Wang 2011)

**Sources**: [Bullen 2003](https://doi.org/10.1007/978-94-017-0399-4), *Handbook of Means and Their Inequalities*; [Mitrinović 1970](https://doi.org/10.1007/978-3-642-99970-3), *Analytic Inequalities*; [Lin 1974](https://doi.org/10.1080/00029890.1974.11993684), *The Power Mean and the Logarithmic Mean*; [Zhao, Zhou, Wang & Chu 2019](https://doi.org/10.1186/s13660-019-1991-0), *On approximating the quasi-arithmetic mean*; [Chu & Wang 2011](https://doi.org/10.1007/s00025-010-0090-9), *Optimal Lehmer Mean Bounds for the Toader Mean*


### Hardy–Littlewood–Pólya Majorization, Schur–Ostrowski Criterion, and Muirhead's Inequality

`PaperLib.Analysis.MeanInequalities.MajorizationSchur.HardyPolyaMuirhead` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MeanInequalities/MajorizationSchur/HardyPolyaMuirhead.lean) · 74 public theorems · 9 definitions · 1,233 lines

This module develops the classical finite-dimensional theory of majorization, doubly stochastic matrices, Schur convexity, Muirhead's symmetric-mean inequality, Schur's inequality, and weighted power means in `namespace PaperLib.Analysis.MajorizationEquicont` under standard Lean axioms:

1. **Nonincreasing rearrangement and majorization orders**: `nonincRearrangement`, `WeakSubmajorizes` (`x ≺_w y`), and `Majorizes` (`x ≺ y`, active-voice: `Majorizes y x` means `y` majorizes `x`), together with rearrangement invariance, `Fin 2` characterization, antisymmetry up to permutation, and constant-average majorization.
2. **Robin-Hood `T`-transforms and 4-way Hardy–Littlewood–Pólya equivalence**: `IsRobinHoodStep`, `IsRobinHoodChain`, `majorizes_iff_robinHoodChain`, `majorizes_iff_doublyStochastic`, `karamata_convexSum_le_of_majorizes`, `majorizes_iff_forall_convex_sum_le`, and `hardyLittlewoodPolya_tfae`.
3. **Schur convexity and the Schur–Ostrowski differential criterion**: `IsSchurConvexOn`, `IsSchurConcaveOn`, algebraic and monotone closure properties, Karamata separable sums, `schurOstrowski_derivCriterion`, and `schurOstrowski_fderivCriterion`.
4. **Muirhead's symmetric-sum theorem (both directions)**: `symmetricMean`, `muirhead_symmetricMean_le_of_majorizes`, and the full equivalence `muirhead_symmetricMean_le_iff_majorizes`.
5. **Schur's degree-`r` inequality and weighted power-mean monotonicity**: `schur_inequality_nonneg`, `schur_inequality_pos`, `weightedPowerMean`, and `weightedPowerMean_mono`.
6. **Non-vacuity and sharpness witnesses**: concrete separation and sharpness witnesses across majorization, weak submajorization, Schur convexity, Muirhead's inequality, Schur's inequality, and weighted power means.

**Public declarations** (extracted from source; the module docstring lists none)

`nonincRearrangement`, `nonincRearrangement_def`, `nonincRearrangement_antitone`, `nonincRearrangement_comp_perm`, `nonincRearrangement_sum_eq`, `nonincRearrangement_eq_self_of_antitone`, `nonincRearrangement_fin2`, `WeakSubmajorizes`, `weakSubmajorizes_def`, `weakSubmajorizes_iff`, `WeakSubmajorizes.refl`, `WeakSubmajorizes.trans`, `WeakSubmajorizes.comp_perm_left`, `WeakSubmajorizes.comp_perm_right`, `WeakSubmajorizes.of_le`, `Majorizes`, `majorizes_def`, `majorizes_iff`, `Majorizes.refl`, `Majorizes.trans`, `Majorizes.sum_eq`, `Majorizes.weakSubmajorizes`, `Majorizes.comp_perm_left`, `Majorizes.comp_perm_right`, `majorizes_antisymm_iff`, `majorizes_fin2_iff`, `majorizes_const_average`, `IsRobinHoodStep`, `isRobinHoodStep_iff`, `IsRobinHoodStep.swap`, `IsRobinHoodStep.majorizes`, `IsRobinHoodChain`, `isRobinHoodChain_def`, `IsRobinHoodChain.refl`, `IsRobinHoodChain.trans`, `IsRobinHoodChain.single`, `IsRobinHoodChain.perm`, `IsRobinHoodChain.majorizes`, `majorizes_iff_robinHoodChain`, `majorizes_iff_doublyStochastic` …

**Sources**: [Mitrinović 1970](https://doi.org/10.1007/978-3-642-99970-3), *Analytic Inequalities*; [Beckenbach & Bellman 1961](https://doi.org/10.1007/978-3-642-64971-4), *Inequalities*; [Marshall, Olkin & Arnold 2010](https://doi.org/10.1007/978-0-387-68276-1), *Inequalities: Theory of Majorization and Its Applications*; [Bhatia 1997](https://doi.org/10.1007/978-1-4612-0653-8), *Matrix Analysis*; [Pečarić, Proschan & Tong 1992](https://doi.org/10.1016/s0076-5392(08)x6162-4), *Convex Functions, Partial Orderings, and Statistical Applications*; [Steele 2004](https://doi.org/10.1017/cbo9780511817106), *The Cauchy-Schwarz Master Class*


### Kantorovich, Pólya–Szegő, Cassels, Chebyshev, Popoviciu, and Grüss Inequalities

`PaperLib.Analysis.MeanInequalities.MajorizationSchur.KantorovichPolyaGruss` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MeanInequalities/MajorizationSchur/KantorovichPolyaGruss.lean) · 69 public theorems · 4 definitions · 1,295 lines

This module develops classical reverse Cauchy–Schwarz, rearrangement, variance, and covariance inequalities for finite weighted sums, Hermitian positive-definite matrices, Lebesgue interval integrals, and general probability spaces, together with exact sharpness witnesses.

**Main declarations**

- **Kantorovich inequalities**: `PaperLib.Analysis.MajorizationEquicont.kantorovich_reverseCauchySchwarz`, `PaperLib.Analysis.MajorizationEquicont.kantorovich_reverseCauchySchwarz_unweighted`, `PaperLib.Analysis.MajorizationEquicont.kantorovich_reverseCauchySchwarz_mean_unweighted`, `PaperLib.Analysis.MajorizationEquicont.kantorovich_reverseCauchySchwarz_sharpness`.
- **Matrix Kantorovich inequalities**: `PaperLib.Analysis.MajorizationEquicont.kantorovich_hermitianPosDef_euclidean_of_bounds`, `PaperLib.Analysis.MajorizationEquicont.kantorovich_hermitianPosDef_euclidean`, `PaperLib.Analysis.MajorizationEquicont.kantorovich_hermitianPosDef_dotProduct`, `PaperLib.Analysis.MajorizationEquicont.kantorovich_hermitianPosDef_fin2_sharpness`.
- **Cassels & Pólya–Szegő inequalities**: `PaperLib.Analysis.MajorizationEquicont.cassels_reverseCauchySchwarz`, `PaperLib.Analysis.MajorizationEquicont.polyaSzego_reverseCauchySchwarz`, `PaperLib.Analysis.MajorizationEquicont.polyaSzego_reverseCauchySchwarz_unweighted`, `PaperLib.Analysis.MajorizationEquicont.polyaSzego_reverseCauchySchwarz_sharpness`, `PaperLib.Analysis.MajorizationEquicont.polyaSzego_reverseCauchySchwarz_unweighted_sharpness`.
- **Chebyshev rearrangement**: `PaperLib.Analysis.MajorizationEquicont.chebyshev_weighted_sum_identity`, `PaperLib.Analysis.MajorizationEquicont.chebyshev_weighted_sum_le`, `PaperLib.Analysis.MajorizationEquicont.chebyshev_weighted_sum_ge`, `PaperLib.Analysis.MajorizationEquicont.chebyshev_sum_le`, `PaperLib.Analysis.MajorizationEquicont.chebyshev_sum_ge`, `PaperLib.Analysis.MajorizationEquicont.chebyshev_normalized_sum_le`, `PaperLib.Analysis.MajorizationEquicont.chebyshev_normalized_sum_ge`.
- **Discrete moments, Bhatia–Davis & Popoviciu**: `PaperLib.Analysis.MajorizationEquicont.discreteMean`, `PaperLib.Analysis.MajorizationEquicont.discreteCovariance`, `PaperLib.Analysis.MajorizationEquicont.discreteVariance`, `PaperLib.Analysis.MajorizationEquicont.bhatiaDavis_discreteVariance_le`, `PaperLib.Analysis.MajorizationEquicont.popoviciu_discreteVariance_le`, `PaperLib.Analysis.MajorizationEquicont.bhatiaDavis_intervalIntegral_variance_le`, `PaperLib.Analysis.MajorizationEquicont.popoviciu_intervalIntegral_variance_le`, `PaperLib.Analysis.MajorizationEquicont.popoviciu_intervalIntegral_variance_le_of_continuousOn`.
- **Grüss covariance bounds & sharpness**: `PaperLib.Analysis.MajorizationEquicont.gruss_discreteChebyshev_covBound`, `PaperLib.Analysis.MajorizationEquicont.gruss_intervalIntegral_covBound`, `PaperLib.Analysis.MajorizationEquicont.gruss_intervalIntegral_covBound_of_continuousOn`, `PaperLib.Analysis.MajorizationEquicont.gruss_probabilityMeasure_covBound`, `PaperLib.Analysis.MajorizationEquicont.gruss_probabilityMeasure_integral_covBound`, `PaperLib.Analysis.MajorizationEquicont.popoviciu_discreteVariance_sharpness`, `PaperLib.Analysis.MajorizationEquicont.popoviciu_intervalIntegral_variance_sharpness`, `PaperLib.Analysis.MajorizationEquicont.gruss_discreteChebyshev_sharpness`, `PaperLib.Analysis.MajorizationEquicont.gruss_intervalIntegral_sharpness`.

**Sources**: [Beckenbach & Bellman 1961](https://doi.org/10.1007/978-3-642-64971-4), *Inequalities*; [Mitrinović 1970](https://doi.org/10.1007/978-3-642-99970-3), *Analytic Inequalities*; [Pólya & Szegö 1972](https://doi.org/10.1007/978-3-642-61983-0), *Problems and Theorems in Analysis I*; [Bhatia & Davis 2000](https://doi.org/10.1080/00029890.2000.12005203), *A Better Bound on the Variance*; [Trif 2002](https://doi.org/10.1016/s0022-247x(02)00181-6), *On the stability of a functional equation deriving from an inequality of Popoviciu for convex functions*; [Diaz & Metcalf 1963](https://doi.org/10.1090/s0002-9904-1963-10953-2), *Stronger forms of a class of inequalities of G. Pólya-G. Szegö, and L. V. Kantorovich*


### Extended-Order Generalized Power Means

`PaperLib.Analysis.MeanInequalities.PowerMean.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MeanInequalities/PowerMean/Basic.lean) · 27 public theorems · 2 definitions · 955 lines

Flags: 1 formalization caveat

This module defines the Hardy–Littlewood–Pólya generalized power mean `PaperLib.Real.powerMean r hk a` of order `r : EReal` (`r ∈ [-∞, +∞]`) for finite real families `a : Fin k → ℝ` (`0 < k`), and establishes its algebraic identities, singular limits (`r → 0`, `r → +∞`, `r → -∞`), and full monotonicity and equality characterization across all extended real orders `r < s`.

**Main declarations**

- `PaperLib.Real.powerMean`, `PaperLib.Real.powerMean_def`, `PaperLib.Real.powerMean_bot`, `PaperLib.Real.powerMean_top`, `PaperLib.Real.powerMean_zero`, `PaperLib.Real.powerMean_coe_ne_zero`, `PaperLib.Real.powerMean_coe_of_pos`, `PaperLib.Real.powerMean_coe_of_pos_order`, `PaperLib.Real.powerMean_one`, `PaperLib.Real.powerMean_neg_one`, `PaperLib.Real.powerMean_const`, `PaperLib.Real.powerMean_pos`, `PaperLib.Real.powerMean_nonneg`, `PaperLib.Real.powerMean_le_top`, `PaperLib.Real.bot_le_powerMean`, `PaperLib.Real.powerMean_le_sum_of_nonneg`, `PaperLib.Real.powerMean_smul`, `PaperLib.Real.powerMean_inv`, `PaperLib.Real.log_powerMean_zero`, `PaperLib.Real.log_powerMean_coe`, `PaperLib.Real.log_powerMean_coe_eq_logsumexp`: extended-order power mean definition and algebraic API.
- `PaperLib.Real.tendsto_powerMean_zero`, `PaperLib.Real.tendsto_powerMean_top`, `PaperLib.Real.tendsto_powerMean_bot`: continuity at `0` and convergence to the maximum and minimum at `±∞`.
- `PaperLib.Real.powerMean_le_powerMean`, `PaperLib.Real.powerMean_le_powerMean_of_nonneg`, `PaperLib.Real.powerMean_eq_iff`, `PaperLib.Real.powerMean_lt_of_ne`: Hardy–Littlewood–Pólya extended power mean inequality and strict equality characterization for all `r < s` in `EReal`.

**Literature-linked results**

- *theorem, close match* — Theorems proved in PowerMean.Basic: Extended-order Hardy-Littlewood-Polya generalized power means, singular endpoint and geometric mean limits, monotonicity, and equality characterization. (27 declarations; Wu 2005; Pečarić 1991; Mitrinović 1970)

**Sources**: [Bullen 2003](https://doi.org/10.1007/978-94-017-0399-4), *Handbook of Means and Their Inequalities*; [Bullen, Mitrinović & Vasić 1988](https://doi.org/10.1007/978-94-017-2226-1), *Means and Their Inequalities*; [Wu 2005](https://doi.org/10.1016/j.jmaa.2005.03.050), *Generalization and sharpness of the power means inequality and their applications*; [Pečarić 1991](https://doi.org/10.1016/0022-247x(91)90339-2), *Generalization of the power means and their inequalities*; [Mitrinović 1970](https://doi.org/10.1007/978-3-642-99970-3), *Analytic Inequalities*


### Symmetric Real Clamping and Tail-Truncation Inequalities

`PaperLib.Analysis.MeanInequalities.RealClamp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MeanInequalities/RealClamp.lean) · 12 public theorems · 1 definitions · 244 lines

This module defines the symmetric clamping operator `clampR R u = max (-R) (min R u)` onto `[-R, R] ⊆ ℝ` and establishes its basic pointwise identities, uniform bound, continuity, Borel measurability, `1`-Lipschitz contraction property, and power-law tail-truncation bounds. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.Real.clampR`: symmetric clamping `u ↦ max (-R) (min R u)` onto `[-R, R]`.

**Main results**

- `PaperLib.Real.clampR_def`, `PaperLib.Real.clampR_eq_self`, `PaperLib.Real.clampR_eq_of_le`, `PaperLib.Real.clampR_eq_of_ge`, `PaperLib.Real.abs_clampR_le`: pointwise evaluation on the interior and outer rays, plus the uniform bound `|clampR R u| ≤ R` for `0 ≤ R`.
- `PaperLib.Real.continuous_clampR`, `PaperLib.Real.measurable_clampR`, `PaperLib.Real.abs_clampR_sub_le`, `PaperLib.Real.lipschitzWith_clampR`: continuity, Borel measurability, and the global `1`-Lipschitz bound `|clampR R u - clampR R v| ≤ |u - v|`.
- `PaperLib.Real.rpow_abs_sub_clampR_le_div_rpow`: real-exponent tail-truncation bound `|u - clampR R u| ^ p ≤ |u| ^ (p + q) / R ^ q` for `0 < R`, `0 < p`, and `0 ≤ q`.
- `PaperLib.Real.sq_sub_clampR_le_abs_pow_div`, `PaperLib.Real.sq_sub_clampR_le_pow_div_of_even`: quadratic tail-truncation corollaries `(u - clampR R u) ^ 2 ≤ |u| ^ (k + 2) / R ^ k` and (for even `k`) `u ^ (k + 2) / R ^ k`.

**Literature-linked results**

- *theorem, exact match* — Unconditional proofs under standard Lean axioms of symmetric real clamping identities, continuity, Borel measurability, 1-Lipschitz contraction, and real-exponent and quadratic tail-truncation bounds. (13 declarations; Mitrinović 1970; Boyd & Vandenberghe 2004)

**Sources**: [Mitrinović 1970](https://doi.org/10.1007/978-3-642-99970-3), *Analytic Inequalities*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*


### Elementary Real, Power-Sum, and Cauchy–Schwarz Inequalities

`PaperLib.Analysis.MeanInequalities.RealInequalities` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MeanInequalities/RealInequalities.lean) · 44 public theorems · 0 definitions · 793 lines

This module collects ready-to-use plain-`ℝ` analytic inequalities tailored for PDE, probability, optimization, and harmonic analysis proofs without requiring callers to route through `ℝ≥0` or `ℝ≥0∞` coercions. All theorems are proved unconditionally under standard Lean axioms.

**Main results**

- ### 1. ε-Young and Peter–Paul Absorption
- `PaperLib.Analysis.MeanInequalities.eps_young_sq`, `PaperLib.Analysis.MeanInequalities.abs_mul_le_eps_young_sq`, `PaperLib.Analysis.MeanInequalities.abs_mul_le_half_eps_young_sq`, `PaperLib.Analysis.MeanInequalities.two_mul_le_eps_young_sq`: quadratic ε-Young inequalities.
- `PaperLib.Analysis.MeanInequalities.eps_young_rpow`, `PaperLib.Analysis.MeanInequalities.eps_young_rpow_of_inv_add_inv`, `PaperLib.Analysis.MeanInequalities.abs_mul_le_eps_young_rpow`: general `L^p` ε-Young bounds for Hölder conjugate exponents.
- `PaperLib.Analysis.MeanInequalities.absorb_linear_of_sq`, `PaperLib.Analysis.MeanInequalities.add_sq_le_eps`, `PaperLib.Analysis.MeanInequalities.sub_sq_ge_eps`, `PaperLib.Analysis.MeanInequalities.absorb_rpow`: Peter–Paul absorption and ε-perturbation inequalities.
- ### 2. Two-Sided `(a + b)^p` and Finite Power-Sum Inequalities
- `PaperLib.Analysis.MeanInequalities.add_rpow_le_two_rpow_mul_of_one_le`, `PaperLib.Analysis.MeanInequalities.add_rpow_le_two_rpow_mul`, `PaperLib.Analysis.MeanInequalities.two_rpow_mul_le_add_rpow_of_le_one`, `PaperLib.Analysis.MeanInequalities.min_rpow_mul_le_add_rpow`, `PaperLib.Analysis.MeanInequalities.abs_add_rpow_le_two_rpow_mul`: sharp two-sided power-sum comparisons for `(a + b) ^ p`.
- `PaperLib.Analysis.MeanInequalities.abs_sum_rpow_le_card_mul_sum_rpow`, `PaperLib.Analysis.MeanInequalities.sum_rpow_le_sum_rpow_of_le_one`, `PaperLib.Analysis.MeanInequalities.sum_rpow_le_sum_rpow_of_nonempty`, `PaperLib.Analysis.MeanInequalities.sum_rpow_le_rpow_sum_of_one_le`: signed and sub/superadditive finite power-sum inequalities.
- ### 3. Weighted Finite and Integral Cauchy–Schwarz Inequalities
- `PaperLib.Analysis.MeanInequalities.weighted_cauchy_schwarz_sq`, `PaperLib.Analysis.MeanInequalities.weighted_cauchy_schwarz`: weighted finite Cauchy–Schwarz inequalities.
- `PaperLib.Analysis.MeanInequalities.integrable_mul_of_integrable_sq`, `PaperLib.Analysis.MeanInequalities.sq_integral_mul_le_integral_sq_mul`, `PaperLib.Analysis.MeanInequalities.integral_mul_le_sqrt_integral_sq`, `PaperLib.Analysis.MeanInequalities.integral_abs_mul_le_sqrt_integral_sq`: plain-`ℝ` Bochner integral Cauchy–Schwarz inequalities.
- `PaperLib.Analysis.MeanInequalities.sq_setIntegral_mul_le`, `PaperLib.Analysis.MeanInequalities.sq_setIntegral_le_meas_mul_integral_sq`, `PaperLib.Analysis.MeanInequalities.sq_intervalIntegral_mul_le`, `PaperLib.Analysis.MeanInequalities.intervalIntegral_mul_le_sqrt_integral_sq`, `PaperLib.Analysis.MeanInequalities.sq_intervalIntegral_le_sub_mul_integral_sq`: set-integral and interval-integral Cauchy–Schwarz inequalities.
- ### 4. Sharp `log(1 + x)` and `1 - exp(-x)` Bounds
- `PaperLib.Analysis.MeanInequalities.div_one_add_le_log_one_add`, `PaperLib.Analysis.MeanInequalities.log_one_add_le`, `PaperLib.Analysis.MeanInequalities.log_one_add_sandwich`, `PaperLib.Analysis.MeanInequalities.sub_sq_div_two_le_log_one_add`, `PaperLib.Analysis.MeanInequalities.log_one_add_le_sub_sq_div_two_add_cube`, `PaperLib.Analysis.MeanInequalities.log_one_sub_le_neg`: rational and Taylor bounds for `Real.log (1 + x)` and `Real.log (1 - x)`.
- `PaperLib.Analysis.MeanInequalities.one_sub_exp_neg_le`, `PaperLib.Analysis.MeanInequalities.sub_sq_div_two_le_one_sub_exp_neg`, `PaperLib.Analysis.MeanInequalities.div_one_add_le_one_sub_exp_neg`, `PaperLib.Analysis.MeanInequalities.one_sub_exp_neg_sandwich`: rational and Taylor bounds for `1 - Real.exp (-x)`.
- `PaperLib.Analysis.MeanInequalities.exists_pos_rpow_lt`, `PaperLib.Analysis.MeanInequalities.abs_log_div_le_of_sq_bounds`, `PaperLib.Analysis.MeanInequalities.abs_log_sub_le_of_one_le`: small-argument power bound and logarithmic ratio/Lipschitz perturbation bounds.

**Literature-linked results**

- *theorem, exact match* — Unconditional proofs under standard Lean axioms of quadratic and rpow epsilon-Young absorption, two-sided power-sum bounds, weighted finite and Bochner/set/interval Cauchy-Schwarz inequalities, and sharp rational/Taylor bounds for log(1+x) and 1-exp(-x). (44 declarations; Mitrinović 1970; Boyd & Vandenberghe 2004)

**Sources**: [Mitrinović 1970](https://doi.org/10.1007/978-3-642-99970-3), *Analytic Inequalities*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*


### Reverse Young Inequalities: Kittaneh–Manasrah and Kantorovich Bounds

`PaperLib.Analysis.MeanInequalities.ReverseYoung.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MeanInequalities/ReverseYoung/Basic.lean) · 31 public theorems · 1 definitions · 843 lines

This module develops real-analytic infrastructure for **reverse Young inequalities**, providing both the additive quadratic-remainder refinements of **Kittaneh–Manasrah** (and their interval-bounded form) and the multiplicative **Kantorovich** reverse Young inequalities, proved directly from `Real.young_inequality_of_nonneg` under standard Lean axioms.

**Main definitions**

- `PaperLib.Real.kantorovichRatio`: the classical Kantorovich ratio `(h + 1) ^ 2 / (4 * h)` for `h : ℝ`.

**Main results**

- `PaperLib.Real.kantorovichRatio_def`, `PaperLib.Real.kantorovichRatio_one`, `PaperLib.Real.kantorovichRatio_pos`, `PaperLib.Real.kantorovichRatio_sub_one`, `PaperLib.Real.one_le_kantorovichRatio`, `PaperLib.Real.one_lt_kantorovichRatio_of_ne_one`, `PaperLib.Real.one_lt_kantorovichRatio_iff`, `PaperLib.Real.kantorovichRatio_eq_one_iff`, `PaperLib.Real.kantorovichRatio_inv`, `PaperLib.Real.kantorovichRatio_sub_kantorovichRatio`, `PaperLib.Real.kantorovichRatio_le_of_inv_le_le`, `PaperLib.Real.kantorovichRatio_lt_of_inv_lt_lt`, `PaperLib.Real.monotoneOn_kantorovichRatio`, `PaperLib.Real.strictMonoOn_kantorovichRatio`: algebraic and monotonicity API for the Kantorovich ratio.
- `PaperLib.Real.kittaneh_manasrah_reverse_young_left_nonneg`, `PaperLib.Real.kittaneh_manasrah_reverse_young_right_nonneg`, `PaperLib.Real.kittaneh_manasrah_reverse_young_nonneg`, `PaperLib.Real.kittaneh_manasrah_reverse_young`, `PaperLib.Real.kittaneh_manasrah_reverse_young_strict`, `PaperLib.Real.kittaneh_manasrah_reverse_young_eq_of_eq`, `PaperLib.Real.kittaneh_manasrah_reverse_young_eq_of_half`: Kittaneh–Manasrah reverse Young inequalities for nonnegative and positive reals, strict separation off the diagonal when `δ ≠ 1 / 2`, and equality cases.
- `PaperLib.Real.bounded_reverse_young_nonneg`, `PaperLib.Real.bounded_reverse_young`: interval-bounded reverse Young upper bounds on `Set.Icc m M` (`0 ≤ m` and `0 < m`).
- `PaperLib.Real.kantorovich_reverse_young_self`, `PaperLib.Real.kantorovich_reverse_young`, `PaperLib.Real.kantorovich_reverse_young_of_lt`, `PaperLib.Real.kantorovich_reverse_young_lt`, `PaperLib.Real.kantorovich_reverse_young_of_mem_Icc`: multiplicative Kantorovich reverse Young inequalities (self-ratio, `L`-bounded, `1 < L` specialization, strict interior ratio, and `Set.Icc m M` specialization).
- `PaperLib.Real.kantorovich_reverse_young_half_eq_attained`, `PaperLib.Real.kantorovich_reverse_young_not_le_one`, `PaperLib.Real.kantorovich_reverse_young_one_counterexample`: exact attainment and constant sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Additive Kittaneh-Manasrah quadratic refinements and multiplicative Kantorovich-type reverse Young inequalities. (31 declarations; Kittaneh & Manasrah 2009; Kittaneh & Manasrah 2011)

**Sources**: [Bhatia 1997](https://doi.org/10.1007/978-1-4612-0653-8), *Matrix Analysis*; [Horn & Johnson 1991](https://doi.org/10.1017/cbo9780511840371), *Topics in Matrix Analysis*; [Kittaneh & Manasrah 2009](https://doi.org/10.1016/j.jmaa.2009.08.059), *Improved Young and Heinz inequalities for matrices*; [Kittaneh & Manasrah 2011](https://doi.org/10.1080/03081087.2010.551661), *Reverse Young and Heinz inequalities for matrices*


### Conjugate Reverse Young Inequalities and Exponential Corollaries

`PaperLib.Analysis.MeanInequalities.ReverseYoung.Conjugate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MeanInequalities/ReverseYoung/Conjugate.lean) · 12 public theorems · 0 definitions · 258 lines

This module develops classical **conjugate reverse Young inequalities** for real exponent pairs satisfying `1 / p - 1 / q = 1` (equivalently `1 / p + 1 / q' = 1` with `q' = -q < 0`), complementing the Kittaneh--Manasrah and Kantorovich reverse Young bounds in `PaperLib.Analysis.MeanInequalities.ReverseYoung.Basic`. All results are proved under standard Lean axioms from `Real.young_inequality_of_nonneg`.

**Main results**

- `PaperLib.Real.lt_one_of_inv_sub_inv_eq_one`, `PaperLib.Real.holderConjugate_inv_div_of_inv_sub_inv_eq_one`: exponent range `0 < p < 1` and Hölder conjugacy of `(p⁻¹, q / p)` when `p⁻¹ - q⁻¹ = 1`.
- `PaperLib.Real.reverse_young_of_inv_sub_inv_eq_one`: for `0 ≤ a`, `0 < b`, `0 < p`, `0 < q`, and `1 / p - 1 / q = 1`, `a ^ p / p - b ^ (-q) / q ≤ a * b`.
- `PaperLib.Real.reverse_young_neg_conj`: standard negative-exponent form `a ^ p / p + b ^ q' / q' ≤ a * b` for `0 < p < 1`, `q' < 0`, `1 / p + 1 / q' = 1`, `0 ≤ a`, and `0 < b`.
- `PaperLib.Real.reverse_young_of_neg_inv_sub_inv_eq_one`: symmetric negative-exponent branch (`p < 0`, `q < 0`, `1 / p - 1 / q = 1`, `0 < a`, `0 ≤ b`).
- `PaperLib.Real.reverse_young_half_one`, `PaperLib.Real.reverse_young_sqrt_sub_inv`: `(p, q) = (1 / 2, 1)` forms `2 * a ^ (1 / 2 : ℝ) - b ^ (-(1 : ℝ)) ≤ a * b` and `2 * √a - b⁻¹ ≤ a * b`.
- `PaperLib.Real.two_mul_exp_half_sub_exp_le`, `PaperLib.Real.two_mul_exp_div_two_sub_exp_le`: exponential reverse Young inequalities `2 * exp (u / 2) - exp v ≤ exp (u - v)` and scaled `D > 0` variant.
- `PaperLib.Real.reverse_young_sqrt_eq_iff`, `PaperLib.Real.two_mul_exp_half_sub_exp_eq_iff`, `PaperLib.Real.not_reverse_young_at_zero_right`: equality locus characterizations and boundary sharpness at `b = 0`.

**Literature-linked results**

- *theorem, close match* — Conjugate reverse Young inequalities for dual exponents 1/p - 1/q = 1 and sharpened exponential corollaries. (12 declarations; Zuo, Shi & Fujii 2011; Furuichi & Minculete 2011)

**Sources**: [Bhatia 1997](https://doi.org/10.1007/978-1-4612-0653-8), *Matrix Analysis*; [Horn & Johnson 1985](https://doi.org/10.1017/cbo9780511810817), *Matrix Analysis*; [Zuo, Shi & Fujii 2011](https://doi.org/10.7153/jmi-05-47), *Refined Young inequality with Kantorovich constant*; [Furuichi & Minculete 2011](https://doi.org/10.7153/jmi-05-51), *Alternative reverse inequalities for Young's inequality*


### Convex Slope Sequences, Majorization, and Karamata Product Inequalities

`PaperLib.Analysis.MeanInequalities.SlopeMajorizationInterop.SlopeKaramataBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MeanInequalities/SlopeMajorizationInterop/SlopeKaramataBridge.lean) · 53 public theorems · 4 definitions · 1,137 lines

This module builds a bridge between finite convex slope presentations (`TauCeti.FiniteSlopeData` and `TauCeti.IntFiniteSlopeData`), majorization orders on real tuples (`TauCeti.WeaklySupermajorizedBy`, `TauCeti.MajorizedBy`), and Karamata product and strict convex inequalities (`PaperLib.Analysis.Convex.Karamata`, `PaperLib.Analysis.Convex.SchurConcave`, `PaperLib.Analysis.Convex.StrictMajorization`). All results are proved under standard Lean axioms.

**Main contents**

- **Active height vector API (`finiteHeightVec*`)**: extracts the finite active height tuple `finiteHeightVec d : Fin (d.length + 1) → Γ` from `d : TauCeti.FiniteSlopeData Γ`, with endpoint evaluation, coercion to `d.heights`, one-step recurrence, functoriality under order-preserving additive maps, monotonicity/antitonicity criteria, and injectivity.
- **Discrete first/second differences and log-convexity (`finiteSlopeData_*`)**: exact formulas for discrete first and second differences of `d.heights`, nonnegativity (`finiteSlopeData_heights_secondDiff_nonneg`), strict positivity characterization, discrete midpoint convexity, telescoping sum of second differences, `WithTop`-valued additive convexity, and discrete log-convexity of `Real.exp ∘ heights`.
- **Slope majorization, Newton polygon comparison, and Karamata inequalities (`slopeData_*`)**: equivalence between weak supermajorization of monotone slopes and pointwise Newton polygon height comparison (`slopeData_weaklySupermajorizedBy_iff_heights_le`, `slopeData_majorizedBy_iff_heights_le_and_endpoint_eq`, `slopeData_majorized_heights_le`), Karamata product bounds and equality characterizations for slopes and exponential heights (`slopeData_slope_karamataProd_le`, `slopeData_expHeights_karamataProd_le`, `slopeData_expHeights_karamataProd_lt`, `slopeData_expHeights_karamataProd_eq_iff`, `slopeData_heights_karamataProd_le_of_majorizedBy`), strict convex sum and convex-hull membership consequences, and nonnegative scaling functoriality.
- **Integer-anchored affine shifts and translations (`intSlopeData*`)**: affine modification `intSlopeDataAddAffine`, translation formula `intSlopeData_translate_heights_affine`, invariance of discrete second differences, and integer-anchored majorization height comparison.

**Sources**: [Beckenbach & Bellman 1961](https://doi.org/10.1007/978-3-642-64971-4), *Inequalities*; [Borwein & Vanderwerff 2009](https://doi.org/10.1017/cbo9781139087322), *Convex Functions: Constructions, Characterizations and Counterexamples*; [Marshall, Olkin & Arnold 2010](https://doi.org/10.1007/978-0-387-68276-1), *Inequalities: Theory of Majorization and Its Applications*; [Niculescu & Persson 2018](https://doi.org/10.1007/978-3-319-78337-6), *Convex Functions and Their Applications*; [Pečarić, Proschan & Tong 1992](https://doi.org/10.1016/s0076-5392(08)x6162-4), *Convex Functions, Partial Orderings, and Statistical Applications*


### The Identric and Stolarsky One-Parameter Means

`PaperLib.Analysis.MeanInequalities.StolarskyMean.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MeanInequalities/StolarskyMean/Basic.lean) · 64 public theorems · 2 definitions · 1,151 lines

Flags: 2 formalization caveats

This module develops the real-analytic theory of the binary **identric mean** `I(a, b) = (exp 1)⁻¹ * exp ((b * log b - a * log a) / (b - a))` and **Stolarsky's one-parameter mean** `S_α(a, b)` on `(0, ∞) × (0, ∞)` (extended continuously by `a` on the diagonal `a = b` and by `0` outside `(0, ∞) × (0, ∞)`).

**Main declarations**

- `PaperLib.Real.identricMean`, `PaperLib.Real.stolarskyMean`: canonical definitions with explicit positivity guards against totalized division, logarithm, and power defaults, together with `_def`, `@[simp, grind =]` diagonal, boundary-guard, and `α = 0, 1` specialization APIs.
- `PaperLib.Real.identricMean_comm`, `PaperLib.Real.stolarskyMean_comm`, `PaperLib.Real.identricMean_pos`, `PaperLib.Real.identricMean_nonneg`, `PaperLib.Real.stolarskyMean_pos`, `PaperLib.Real.stolarskyMean_nonneg`, `PaperLib.Real.identricMean_smul`, `PaperLib.Real.stolarskyMean_smul`: symmetry, positivity, nonnegativity, and positive `1`-homogeneity.
- `PaperLib.Real.stolarskyMean_rpow_sub_one`, `PaperLib.Real.stolarskyMean_rpow_sub_one_mul`, `PaperLib.Real.stolarskyMean_rpow_sub_one_mul'`, `PaperLib.Real.stolarskyMean_zero_mul_sub_log`, `PaperLib.Real.stolarskyMean_zero_inv_mul`, `PaperLib.Real.log_identricMean`, `PaperLib.Real.identricMean_log_add_one_mul`, `PaperLib.Real.stolarskyMean_one_log_add_one_mul`: mean-value divided-difference characterizations across all parameter regimes.
- `PaperLib.Real.stolarskyMean_two`, `PaperLib.Real.stolarskyMean_neg_one`, `PaperLib.Real.stolarskyMean_one_half`: exact identifications with the arithmetic mean, geometric mean, and power mean of order `1 / 2`.
- `PaperLib.Real.identricMean_eq_exp_integral`, `PaperLib.Real.log_identricMean_eq_integral`, `PaperLib.Real.stolarskyMean_rpow_sub_one_eq_integral`, `PaperLib.Real.stolarskyMean_eq_integral`: affine-segment integral representations.
- `PaperLib.Real.min_lt_logarithmicMean`, `PaperLib.Real.logarithmicMean_lt_max`, `PaperLib.Real.min_lt_identricMean`, `PaperLib.Real.identricMean_lt_max`, `PaperLib.Real.min_le_identricMean`, `PaperLib.Real.identricMean_le_max`, `PaperLib.Real.min_lt_stolarskyMean`, `PaperLib.Real.stolarskyMean_lt_max`, `PaperLib.Real.min_le_stolarskyMean`, `PaperLib.Real.stolarskyMean_le_max`: strict and non-strict mean betweenness bounds.
- `PaperLib.Real.identricMean_strictMonoOn_left`, `PaperLib.Real.identricMean_strictMonoOn_right`, `PaperLib.Real.identricMean_mono`, `PaperLib.Real.stolarskyMean_strictMonoOn_left`, `PaperLib.Real.stolarskyMean_strictMonoOn_right`, `PaperLib.Real.stolarskyMean_mono`: coordinatewise strict monotonicity on `(0, ∞)` and joint weak monotonicity on `[0, ∞) × [0, ∞)`.
- `PaperLib.Real.continuousAt_identricMean`, `PaperLib.Real.continuousOn_identricMean`, `PaperLib.Real.tendsto_identricMean_self`, `PaperLib.Real.continuousAt_stolarskyMean`, `PaperLib.Real.continuousOn_stolarskyMean`, `PaperLib.Real.tendsto_stolarskyMean_self`: joint continuity on `(0, ∞) × (0, ∞)` across the diagonal and diagonal limit convergence.
- Concrete evaluations: `PaperLib.Real.identricMean_one_exp`, `PaperLib.Real.stolarskyMean_neg_one_one_four`, `PaperLib.Real.stolarskyMean_one_half_one_four`, `PaperLib.Real.stolarskyMean_two_one_four`, and `PaperLib.Real.stolarskyMean_one_four_separation`.

**Literature-linked results**

- *theorem, exact match* — Establishes symmetry, positive homogeneity, special parameter values, integral representations, monotonicity, and classical inequalities for Stolarsky and identric means. (64 declarations; Stolarsky 1975; Leach & Sholander 1978; Páles 1988; Carlson 1972)

**Sources**: [Bullen 2003](https://doi.org/10.1007/978-94-017-0399-4), *Handbook of Means and Their Inequalities*; [Mitrinović, Pečarić & Fink 1993](https://doi.org/10.1007/978-94-017-1043-5), *Classical and New Inequalities in Analysis*; [Stolarsky 1975](https://doi.org/10.1080/0025570x.1975.11976447), *Generalizations of the Logarithmic Mean*; [Leach & Sholander 1978](https://doi.org/10.1080/00029890.1978.11994526), *Extended Mean Values*; [Leach & Sholander 1983](https://doi.org/10.1016/0022-247x(83)90280-9), *Extended mean values II*; [Páles 1988](https://doi.org/10.1016/0022-247x(88)90204-1), *Inequalities for sums of powers*; [Carlson 1972](https://doi.org/10.1080/00029890.1972.11993095), *The Logarithmic Mean*


