# Quantitative Rates

Area `PaperLib.Analysis.QuantitativeRates` of DeepMind's PaperLib: 7 modules, 127 public theorems, 14 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 44 | Quantitative Convergence Rates, Cauchy Moduli, and Rates of Divergence |
| `FamilyAsymptoticRegularity` | 20 | Map and Family Asymptotic Regularity Rates and Product-Form Xu Lemma |
| `Metastability` | 18 | Quantitative Metastability and Finite-Increment Descent Bounds |
| `ProductDecay` | 11 | Quantitative Product-Decay Moduli and Xu's Product-Form Recurrence |
| `SabachShtern` | 3 | The Sabach--Shtern Linear-Rate Recurrence Lemma |
| `SeriesModuli` | 27 | Quantitative Series Moduli, Inverse-Square Bounds, and Divergence Shifts |
| `XuLemma` | 4 | Quantitative Forms of Xu's Contraction-Perturbation Recurrence |

### Quantitative Convergence Rates, Cauchy Moduli, and Rates of Divergence

`PaperLib.Analysis.QuantitativeRates.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/QuantitativeRates/Basic.lean) · 44 public theorems · 8 definitions · 627 lines

This module develops basic quantitative notions used in proof mining and quantitative nonlinear analysis over `Mathlib`:

- Sequence combinators `funPlus` ($\tilde{g}(n) = n + g(n)$) and `maxPrefix` ($g^+(n) = \max_{0 \le i \le n} g(i)$), with monotonicity and prefix bounds.
- Cauchy moduli (`IsCauchyModulus`), rates of convergence (`IsRateOfConvergence`), series Cauchy moduli (`IsSeriesCauchyModulus`), and rates of divergence (`IsRateOfDivergence`), together with bridges to `CauchySeq`, `Filter.Tendsto`, and `Summable`.
- Stability of rates of divergence under tail shifts (`IsRateOfDivergence.shift`, `IsRateOfDivergence.shift_of_mem_Icc`), positive scaling (`IsRateOfDivergence.const_mul`), and pointwise addition (`IsRateOfDivergence.add`), as well as linear-combination moduli for Cauchy sequences, convergent sequences, and series (`isCauchyModulus_linearComb`, `isRateOfConvergence_linearComb`, `isSeriesCauchyModulus_linearComb`).
- Asymptotic regularity (`IsAsymptoticallyRegular`) and rates of asymptotic regularity (`IsRateOfAsymptoticRegularity`).
- Concrete positive and sharpness witnesses (`isRateOfDivergence_harmonic_pow_four`, `isRateOfDivergence_const_pos`, `not_isRateOfDivergence_geom_half`, `isRateOfConvergence_inv_succ`).

**Main declarations**

- `funPlus`, `maxPrefix`
- `IsCauchyModulus`, `IsRateOfConvergence`, `IsSeriesCauchyModulus`, `IsRateOfDivergence`, `IsAsymptoticallyRegular`, `IsRateOfAsymptoticRegularity`
- `cauchySeq_of_isCauchyModulus`, `tendsto_of_isRateOfConvergence`, `isCauchyModulus_of_isRateOfConvergence`, `sum_Icc_le_of_isSeriesCauchyModulus`, `summable_of_isSeriesCauchyModulus`
- `IsRateOfDivergence.sub_one_le`, `IsRateOfDivergence.shift`, `IsRateOfDivergence.shift_of_mem_Icc`, `IsRateOfDivergence.const_mul`, `IsRateOfDivergence.add`, `tendsto_sum_atTop_of_isRateOfDivergence`
- `isCauchyModulus_linearComb`, `isRateOfConvergence_linearComb`, `isSeriesCauchyModulus_linearComb`
- `isAsymptoticallyRegular_of_isRateOfAsymptoticRegularity`
- `isRateOfDivergence_harmonic_pow_four`, `isRateOfDivergence_const_pos`, `not_isRateOfDivergence_geom_half`, `isRateOfConvergence_inv_succ`

**Sources**: [Heinonen 2001](https://doi.org/10.1007/978-1-4613-0131-8), *Lectures on Analysis on Metric Spaces*; [Hytönen, van Neerven, Veraar & Weis 2016](https://doi.org/10.1007/978-3-319-48520-1), *Analysis in Banach Spaces*; [Bauschke & Combettes 2011](https://doi.org/10.1007/978-1-4419-9467-7), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Kohlenbach 2008](https://doi.org/10.1007/978-3-540-77533-1), *Applied Proof Theory: Proof Interpretations and Their Use in Mathematics*; [Kohlenbach 2010](https://doi.org/10.1016/j.aim.2010.10.002), *On quantitative versions of theorems due to F.E. Browder and R. Wittmann*; [Tao 2008](https://doi.org/10.1017/s0143385708000011), *Norm convergence of multiple ergodic averages for commuting transformations*


### Map and Family Asymptotic Regularity Rates and Product-Form Xu Lemma

`PaperLib.Analysis.QuantitativeRates.FamilyAsymptoticRegularity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/QuantitativeRates/FamilyAsymptoticRegularity.lean) · 20 public theorems · 2 definitions · 423 lines

This module extends `PaperLib.Analysis.QuantitativeRates.Basic` with quantitative asymptotic regularity predicates for single mappings and families of mappings, partial-sum and nonnegative sequence rate characterizations, and the product-form quantitative Xu recurrence lemma:

- `QuantitativeRates.IsRateOfMapAsymptoticRegularity` and `QuantitativeRates.IsRateOfFamilyAsymptoticRegularity`, together with their definitional unfoldings (`_def`), characterizations (`_iff`, `_iff_le`), monotonicity (`.mono`), topological convergence corollaries (`.tendsto`), and identity-map lemmas.
- Nonnegative real rate characterization (`QuantitativeRates.isRateOfConvergence_nonneg_zero_iff`) and `Finset.Ioc` series Cauchy modulus characterization (`QuantitativeRates.isSeriesCauchyModulus_iff_sum_Ioc`).
- Product-form quantitative Xu lemma (`QuantitativeRates.isRateOfConvergence_zero_of_rec_prod`) and the `(n + d)⁻¹` and `(n + 2)⁻¹` decay rate lemmas (`QuantitativeRates.isRateOfConvergence_zero_of_le_div_add`, `QuantitativeRates.isRateOfConvergence_zero_of_le_div_add_two`).
- Concrete example and counterexamples.

**Main declarations**

- `QuantitativeRates.IsRateOfMapAsymptoticRegularity`, `QuantitativeRates.IsRateOfFamilyAsymptoticRegularity`
- `QuantitativeRates.IsRateOfMapAsymptoticRegularity.mono`, `QuantitativeRates.IsRateOfMapAsymptoticRegularity.tendsto`, `QuantitativeRates.IsRateOfFamilyAsymptoticRegularity.mono`, `QuantitativeRates.IsRateOfFamilyAsymptoticRegularity.tendsto`
- `QuantitativeRates.isRateOfConvergence_nonneg_zero_iff`, `QuantitativeRates.isSeriesCauchyModulus_iff_sum_Ioc`
- `QuantitativeRates.isRateOfConvergence_zero_of_rec_prod`, `QuantitativeRates.isRateOfConvergence_zero_of_le_div_add`, `QuantitativeRates.isRateOfConvergence_zero_of_le_div_add_two`
- Examples: `QuantitativeRates.isRateOfConvergence_xu_prod_example`, `QuantitativeRates.not_isRateOfMapAsymptoticRegularity_neg_id`, `QuantitativeRates.not_isRateOfFamilyAsymptoticRegularity_const_neg_id`

**Sources**: [Bauschke & Combettes 2011](https://doi.org/10.1007/978-1-4419-9467-7), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Hytönen, van Neerven, Veraar & Weis 2016](https://doi.org/10.1007/978-3-319-48520-1), *Analysis in Banach Spaces*; [Kohlenbach 2008](https://doi.org/10.1007/978-3-540-77533-1), *Applied Proof Theory: Proof Interpretations and Their Use in Mathematics*; [Kohlenbach 2003](https://doi.org/10.1016/s0022-247x(03)00028-3), *Uniform asymptotic regularity for Mann iterates*; [Xu 2002](https://doi.org/10.1112/s0024610702003332), *Iterative Algorithms for Nonlinear Operators*


### Quantitative Metastability and Finite-Increment Descent Bounds

`PaperLib.Analysis.QuantitativeRates.Metastability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/QuantitativeRates/Metastability.lean) · 18 public theorems · 3 definitions · 537 lines

This module develops quantitative metastability notions (Tao 2008; Kohlenbach 2008, 2011; Kohlenbach--Pinto 2022; Leu\c{s}tean--Pinto 2021) over `PaperLib.Analysis.QuantitativeRates.Basic`:

- Rates of metastability (`IsRateOfMetastability`, `IsRateOfMetastabilityEps`) and rates of $L$-metastability (`IsRateOfLMetastability`), together with their mutual translations (`isRateOfMetastabilityEps_of_isRateOfMetastability`, `isRateOfMetastability_of_isRateOfMetastabilityEps`), equivalence with Cauchyness (`cauchySeq_of_isRateOfMetastability`, `isRateOfMetastability_of_isCauchyModulus`), and derivation of $L$-metastability from asymptotic regularity (`isRateOfLMetastability_of_isAsymptoticallyRegular`).
- Shifted and prefix-monotone metastability wrappers (`exists_mem_Icc_of_isRateOfMetastability_plus`, `exists_mem_Icc_of_isRateOfMetastability_maxPrefix`) used in quantitative fixed-point translations.
- Sequence-perturbation transfer (`isRateOfMetastability_of_dist_tendsto`) computing a rate of metastability of $(y_n)$ from a rate of metastability of $(x_n)$ and a rate of convergence to $0$ of $d(x_n, y_n)$.
- Monotone bounded-potential metastability principles (`isRateOfMetastability_of_dist_sq_le_sub` and `isRateOfMetastability_of_dist_sq_le_sub_nonmonotone`) giving explicit $M^2 (k + 1)^2$ and $4 M^2 (k + 1)^2$ metastability bounds for sequences controlled by monotone or vanishing parameter schedules.
- Concrete positive and sharpness witnesses (`isRateOfMetastability_const`, `not_isRateOfMetastability_alt_bool`).

**Main declarations**

- `IsRateOfMetastability`, `IsRateOfMetastabilityEps`, `IsRateOfLMetastability`
- `cauchySeq_of_isRateOfMetastability`, `isRateOfMetastability_of_isCauchyModulus`
- `isRateOfMetastabilityEps_of_isRateOfMetastability`, `isRateOfMetastability_of_isRateOfMetastabilityEps`
- `exists_mem_Icc_of_isRateOfMetastability_plus`, `exists_mem_Icc_of_isRateOfMetastability_maxPrefix`
- `isRateOfMetastability_of_dist_tendsto`, `isRateOfLMetastability_of_isAsymptoticallyRegular`
- `isRateOfMetastability_of_dist_sq_le_sub`, `isRateOfMetastability_of_dist_sq_le_sub_nonmonotone`
- `isRateOfMetastability_const`, `not_isRateOfMetastability_alt_bool`

**Sources**: [Bauschke & Combettes 2011](https://doi.org/10.1007/978-1-4419-9467-7), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Heinonen 2001](https://doi.org/10.1007/978-1-4613-0131-8), *Lectures on Analysis on Metric Spaces*; [Kohlenbach 2008](https://doi.org/10.1007/978-3-540-77533-1), *Applied Proof Theory: Proof Interpretations and Their Use in Mathematics*; [Tao 2008](https://doi.org/10.1017/s0143385708000011), *Norm convergence of multiple ergodic averages for commuting transformations*; [Kohlenbach 2010](https://doi.org/10.1016/j.aim.2010.10.002), *On quantitative versions of theorems due to F.E. Browder and R. Wittmann*; [Körnlein 2015](https://doi.org/10.1016/j.jmaa.2015.03.020), *Quantitative results for Halpern iterations of nonexpansive mappings*


### Quantitative Product-Decay Moduli and Xu's Product-Form Recurrence

`PaperLib.Analysis.QuantitativeRates.ProductDecay` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/QuantitativeRates/ProductDecay.lean) · 11 public theorems · 1 definitions · 469 lines

This module develops quantitative product-decay moduli (Kohlenbach 2020; Pinto 2021; Kohlenbach--Pinto 2022; Dinis--Pinto 2023) over `PaperLib.Analysis.QuantitativeRates.Basic`:

- `QuantitativeRates.IsProductDecayModulus`: predicate characterizing maps $A : \mathbb{N} \times \mathbb{N} \to \mathbb{N}$ satisfying $A(m, k) \ge m$ and $\prod_{i=m}^{A(m, k)} (1 - a_i) \le (k + 1)^{-1}$ for all $m, k \in \mathbb{N}$.
- Qualitative equivalence (`QuantitativeRates.isProductDecayModulus_of_tendsto_prod_zero` and `QuantitativeRates.tendsto_prod_zero_of_isProductDecayModulus`) connecting product-decay moduli for $(a_n) \subseteq [0, 1]$ to tail convergence $\lim_{N \to \infty} \prod_{i=m}^{N} (1 - a_i) = 0$.
- `QuantitativeRates.isRateOfConvergence_xu_prod`: quantitative Xu contraction-perturbation lemma in product-decay form for $s_{n+1} \le (1 - a_n) s_n + c_n$, yielding the rate $\Sigma^*(k) = A(\chi(2k + 1) + 1, 2 L (k + 1) - 1) + 1$.
- `QuantitativeRates.isProductDecayModulus_div_add`: explicit polynomial product-decay modulus $A(m, k) = \lceil (m + J) (k + 1)^{1 / \gamma} \rceil - J$ for rational schedules $a_n = \gamma / (n + J)$ with $J \ge 1$ and $\gamma \in (0, 1]$.
- Concrete positive and sharpness witnesses.

**Main declarations**

- `QuantitativeRates.IsProductDecayModulus`
- `QuantitativeRates.isProductDecayModulus_of_tendsto_prod_zero`, `QuantitativeRates.tendsto_prod_zero_of_isProductDecayModulus`
- `QuantitativeRates.isRateOfConvergence_xu_prod`
- `QuantitativeRates.isProductDecayModulus_div_add`
- `QuantitativeRates.isProductDecayModulus_inv_add_two_witness`, `QuantitativeRates.not_isProductDecayModulus_geom_quarter`

**Sources**: [Bauschke & Combettes 2011](https://doi.org/10.1007/978-1-4419-9467-7), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Hytönen, van Neerven, Veraar & Weis 2016](https://doi.org/10.1007/978-3-319-48520-1), *Analysis in Banach Spaces*; [Kohlenbach 2008](https://doi.org/10.1007/978-3-540-77533-1), *Applied Proof Theory: Proof Interpretations and Their Use in Mathematics*; [Xu 2002](https://doi.org/10.1112/s0024610702003332), *Iterative Algorithms for Nonlinear Operators*; [Körnlein 2015](https://doi.org/10.1016/j.jmaa.2015.03.020), *Quantitative results for Halpern iterations of nonexpansive mappings*


### The Sabach--Shtern Linear-Rate Recurrence Lemma

`PaperLib.Analysis.QuantitativeRates.SabachShtern` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/QuantitativeRates/SabachShtern.lean) · 3 public theorems · 0 definitions · 182 lines

This module formalizes the Sabach--Shtern recurrence lemma (Sabach--Shtern 2017, Lemma 3; Leu\c{s}tean--Pinto 2024, Lemma 2.8) establishing $O(1 / (n + J))$ linear decay for nonnegative real sequences satisfying \[ s_{n+1} \le (1 - \gamma a_{n+1}) s_n + (a_n - a_{n+1}) c_n \qquad \text{with } a_n = \frac{N}{\gamma (n + J)}, \] together with concrete positive and hypothesis-sharpness witnesses illustrating why $J \ge N \ge 2$ is essential.

**Main declarations**

- `sabachShtern_le`: quantitative $O(1 / (n + J))$ upper bound $s_n \le \frac{J L}{\gamma (n + J)}$ for all $n \in \mathbb{N}$.
- `sabachShtern_positive_witness`: active witness with $N = 2$, $J = 2$, $\gamma = 1$, $L = 1$, $c_n = 1$, and $s_n = \frac{2}{n + 2}$ satisfying all hypotheses and attaining the bound with equality at every $n \in \mathbb{N}$.
- `sabachShtern_sharpness_n_one`: sharpness counterexample showing that for $N = 1$, $J = 2$, $\gamma = 1$, $L = 1$, $c_n = 1$, $s_0 = 1$, $s_1 = \frac{5}{6}$, and $s_n = 0$ ($n \ge 2$), the recurrence holds yet $s_1 = \frac{5}{6} > \frac{2}{3} = \frac{J L}{\gamma (1 + J)}$.

**Sources**: [Bauschke & Combettes 2011](https://doi.org/10.1007/978-1-4419-9467-7), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Hytönen, van Neerven, Veraar & Weis 2016](https://doi.org/10.1007/978-3-319-48520-1), *Analysis in Banach Spaces*; [Sabach & Shtern 2017](https://doi.org/10.1137/16m105592x), *A First Order Method for Solving Convex Bilevel Optimization Problems*; [Kohlenbach 2008](https://doi.org/10.1007/978-3-540-77533-1), *Applied Proof Theory: Proof Interpretations and Their Use in Mathematics*; [Xu 2002](https://doi.org/10.1112/s0024610702003332), *Iterative Algorithms for Nonlinear Operators*


### Quantitative Series Moduli, Inverse-Square Bounds, and Divergence Shifts

`PaperLib.Analysis.QuantitativeRates.SeriesModuli` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/QuantitativeRates/SeriesModuli.lean) · 27 public theorems · 0 definitions · 574 lines

This module extends `PaperLib.Analysis.QuantitativeRates.Basic` with reusable quantitative bounds on convergent and divergent real series and convergence rates:

- Monotonicity (`QuantitativeRates.isCauchyModulus_mono`, `QuantitativeRates.isRateOfConvergence_mono`, `QuantitativeRates.isSeriesCauchyModulus_mono`, `QuantitativeRates.isRateOfDivergence_mono`) and three-term additive series Cauchy moduli (`QuantitativeRates.isSeriesCauchyModulus_add_three`).
- Upper bounds on partial sums and infinite series (`QuantitativeRates.sum_range_le_of_isSeriesCauchyModulus`, `QuantitativeRates.tsum_le_of_isSeriesCauchyModulus`) and individual term convergence rates from a series Cauchy modulus (`QuantitativeRates.isRateOfConvergence_zero_of_isSeriesCauchyModulus`).
- Telescoping series Cauchy moduli for bounded monotone and antitone real sequences (`QuantitativeRates.isSeriesCauchyModulus_abs_sub_of_antitone`, `QuantitativeRates.isSeriesCauchyModulus_abs_sub_of_monotone_le_one`).
- Explicit series Cauchy moduli, infinite-sum upper bounds ($2\lceil t\rceil$), and convergence rates for the rational schedules $t / (n + L)$ and $t / (n + L)^2$ with $t \ge 0$ and $L \ge 1$.
- Shifted-and-scaled divergence rate for $\sum (c \cdot a_{n+1})$ (`QuantitativeRates.isRateOfDivergence_const_mul_shift_one`), strict-bound divergence lower bound $n \le \theta(n)$ (`QuantitativeRates.le_isRateOfDivergence_of_lt_one`), and boundary counterexample at $a_0 = 1$ (`QuantitativeRates.exists_isRateOfDivergence_lt_self_at_one`).
- Qualitative-to-quantitative bridges (`QuantitativeRates.exists_isSeriesCauchyModulus_of_summable`, `QuantitativeRates.exists_isRateOfDivergence_of_not_summable`, `QuantitativeRates.exists_isRateOfConvergence_of_tendsto`) and concrete witnesses.

**Main declarations**

- `QuantitativeRates.isCauchyModulus_mono`, `QuantitativeRates.isRateOfConvergence_mono`, `QuantitativeRates.isSeriesCauchyModulus_mono`, `QuantitativeRates.isRateOfDivergence_mono`
- `QuantitativeRates.isSeriesCauchyModulus_zero`, `QuantitativeRates.isSeriesCauchyModulus_add_three`
- `QuantitativeRates.sum_range_le_of_isSeriesCauchyModulus`, `QuantitativeRates.tsum_le_of_isSeriesCauchyModulus`, `QuantitativeRates.isRateOfConvergence_zero_of_isSeriesCauchyModulus`
- `QuantitativeRates.isSeriesCauchyModulus_abs_sub_of_antitone`, `QuantitativeRates.isSeriesCauchyModulus_abs_sub_of_monotone_le_one`
- `QuantitativeRates.isSeriesCauchyModulus_div_add_sq_sub`, `QuantitativeRates.isSeriesCauchyModulus_div_add_sq`, `QuantitativeRates.summable_div_add_sq`, `QuantitativeRates.tsum_div_add_sq_le`, `QuantitativeRates.isRateOfConvergence_div_add_sub`, `QuantitativeRates.isRateOfConvergence_div_add`, `QuantitativeRates.isRateOfConvergence_div_add_sq_sub`, `QuantitativeRates.isRateOfConvergence_div_add_sq`
- `QuantitativeRates.isRateOfDivergence_const_mul_shift_one`, `QuantitativeRates.le_isRateOfDivergence_of_lt_one`, `QuantitativeRates.exists_isRateOfDivergence_lt_self_at_one`
- `QuantitativeRates.exists_isSeriesCauchyModulus_of_summable`, `QuantitativeRates.exists_isRateOfDivergence_of_not_summable`, `QuantitativeRates.exists_isRateOfConvergence_of_tendsto`
- `QuantitativeRates.tsum_inv_succ_sq_le_two_witness`, `QuantitativeRates.not_isSeriesCauchyModulus_harmonic`

**Sources**: [Heinonen 2001](https://doi.org/10.1007/978-1-4613-0131-8), *Lectures on Analysis on Metric Spaces*; [Bauschke & Combettes 2011](https://doi.org/10.1007/978-1-4419-9467-7), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Kohlenbach 2008](https://doi.org/10.1007/978-3-540-77533-1), *Applied Proof Theory: Proof Interpretations and Their Use in Mathematics*; [Kohlenbach 2010](https://doi.org/10.1016/j.aim.2010.10.002), *On quantitative versions of theorems due to F.E. Browder and R. Wittmann*; [Kohlenbach 2003](https://doi.org/10.1016/s0022-247x(03)00028-3), *Uniform asymptotic regularity for Mann iterates*


### Quantitative Forms of Xu's Contraction-Perturbation Recurrence

`PaperLib.Analysis.QuantitativeRates.XuLemma` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/QuantitativeRates/XuLemma.lean) · 4 public theorems · 0 definitions · 267 lines

This module establishes the quantitative convergence-rate versions of Xu's contraction-perturbation lemma (Leu\c{s}tean--Pinto 2021, Proposition 4; Dinis--Pinto 2023, Lemma 2.9(1); Leu\c{s}tean--Pinto 2024, Proposition 2.7), built directly on the exponential decay estimates in `PaperLib.Analysis.FormalizedPaper.XuRecurrence` and the rate primitives in `PaperLib.Analysis.QuantitativeRates.Basic`:

- Multiplicative perturbation form (`isRateOfConvergence_xu_mul`): if $a_n \in [0, 1]$ has divergent series with rate $\theta$, $0 \le s_n \le L$ ($L \in \mathbb{N}^*$), $s_{n+1} \le (1 - a_n) s_n + a_n b_n$, and $b_n \le (k + 1)^{-1}$ for $n \ge \psi(k)$, then $s_n \to 0$ with explicit rate $\Sigma(k) = \theta(\psi(2k+1) + \lceil \ln(2L(k+1)) \rceil) + 1$.
- Additive summable-error form (`isRateOfConvergence_xu_add`): if $c_n \ge 0$ has convergent series with Cauchy modulus $\chi$ and $s_{n+1} \le (1 - a_n) s_n + c_n$, then $s_n \to 0$ with explicit rate $\Sigma(k) = \theta(\chi(2k+1) + 1 + \lceil \ln(2L(k+1)) \rceil) + 1$.
- Concrete positive and sharpness witnesses.

**Main declarations**

- `isRateOfConvergence_xu_mul`
- `isRateOfConvergence_xu_add`
- `xu_quantitative_positive_witness`
- `xu_quantitative_sharpness_witness`

**Sources**: [Bauschke & Combettes 2011](https://doi.org/10.1007/978-1-4419-9467-7), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Hytönen, van Neerven, Veraar & Weis 2016](https://doi.org/10.1007/978-3-319-48520-1), *Analysis in Banach Spaces*; [Xu 2002](https://doi.org/10.1112/s0024610702003332), *Iterative Algorithms for Nonlinear Operators*; [Kohlenbach 2008](https://doi.org/10.1007/978-3-540-77533-1), *Applied Proof Theory: Proof Interpretations and Their Use in Mathematics*; [Körnlein 2015](https://doi.org/10.1016/j.jmaa.2015.03.020), *Quantitative results for Halpern iterations of nonexpansive mappings*


