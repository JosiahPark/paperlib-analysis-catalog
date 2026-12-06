# Meromorphic Difference

Area `PaperLib.Analysis.MeromorphicDifference` of DeepMind's PaperLib: 17 modules, 454 public theorems, 54 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BirkhoffFactorization` | 2 | Birkhoff Factorization and Punctured-Plane Matrix Approximation |
| `BirkhoffReduction` | 9 | Algebraic-Analytic Reduction Steps for Birkhoff Factorization |
| `CartanSplitting` | 15 | Zero-Shrinkage Additive Splitting and Multiplicative Cartan Lemma |
| `CharacteristicShift` | 43 | Shifted Divisor Counting and Radial Nevanlinna Characteristic Bounds |
| `ChiangFeng` | 7 | Chiang--Feng Shift Proximity Estimates and Linear Difference Deficiency Bounds |
| `DiskApproximation` | 9 | Matrix Mercator Logarithm and Disk Homotopy-Exponential Runge Approximation |
| `EntireSystem` | 2 | Global Entire Fundamental Matrix Solutions |
| `GaugeDesingularization` | 1 | Meromorphic Gauge Desingularization of Invertible Difference Systems |
| `GrowthOrder` | 46 | Nevanlinna Order of Growth, Entire Equivalence, and Yanagihara's Theorem |
| `LocalFactorization` | 36 | Local Valuation-Ring Factorization for Meromorphic Matrices |
| `MatrixExponential` | 61 | Complex Matrix Logarithms, Meromorphic Matrix Exponentials, and Shifted Gamma Products |
| `MatrixSystem` | 43 | Fundamental Matrix Solutions, Difference Companion Matrices, and Linear Difference Closure |
| `Praagman` | 35 | Praagman's Fundamental Matrix Solution Theorem and Linear Closure of $\mathcal{M}(\mathbb{C})$ |
| `Shift` | 98 | Difference Fields of Meromorphic Functions, Periodic Subfields, and Casorati Determinants |
| `StripSolution` | 1 | Fundamental Matrix Solutions on Horizontal Strips |
| `Summability` | 30 | Euler's Gamma and Digamma Difference Equations and Rational Summability Obstructions |
| `Valiron` | 16 | Liouville Constancy and Valiron--Mohon'ko Rational Characteristic Identities |

### Birkhoff Factorization and Punctured-Plane Matrix Approximation

`PaperLib.Analysis.MeromorphicDifference.BirkhoffFactorization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MeromorphicDifference/BirkhoffFactorization.lean) · 2 public theorems · 1 definitions · 606 lines

This module proves the Birkhoff–Grothendieck factorization theorem for invertible holomorphic matrix functions on an annulus `{w : ℂ | r₁ < ‖w‖ ∧ ‖w‖ < r₂}` and deduces punctured-plane `GL_m`-approximation on compact subannuli.

**Main results**

- `TauCeti.RiemannSurface.MeromorphicFunction.exists_birkhoff_factorization_on_annulus`: Any holomorphic pointwise-invertible matrix function `G` on `{w | r₁ < ‖w‖ ∧ ‖w‖ < r₂}` factors as `G w = Gm w⁻¹ * diagonal (fun j ↦ w ^ k j) * Gp w` with `Gp` holomorphic and invertible on `ball 0 r₂` and `Gm` holomorphic and invertible on `ball 0 r₁⁻¹`.
- `TauCeti.RiemannSurface.MeromorphicFunction.exists_puncturedPlane_isUnit_approx_on_annulus`: Any holomorphic pointwise-invertible matrix function on `{w | r₁ < ‖w‖ ∧ ‖w‖ < r₂}` can be uniformly approximated on `{w | s₁ ≤ ‖w‖ ∧ ‖w‖ ≤ s₂}` (`r₁ < s₁ ≤ s₂ < r₂`) by a matrix function holomorphic and invertible on `{0}ᶜ`.

**Sources**: [Förster 1981](https://doi.org/10.1007/978-1-4612-5961-9), *Lectures on Riemann Surfaces*; [van der Put & Singer 1997](https://doi.org/10.1007/bfb0096118), *Galois Theory of Difference Equations*; [Clancey & Gohberg 1981](https://doi.org/10.1007/978-3-0348-5492-4), *Factorization of Matrix Functions and Singular Integral Operators*; [Birkhoff 1913](https://doi.org/10.2307/20025482), *The Generalized Riemann Problem for Linear Differential Equations and the Allied Problems for Linear Difference and q-Difference Equations*; [Praagman 1986](https://doi.org/10.1515/crll.1986.369.101), *Fundamental solutions for meromorphic linear difference equations in the complex plane, and related problems.*


### Algebraic-Analytic Reduction Steps for Birkhoff Factorization

`PaperLib.Analysis.MeromorphicDifference.BirkhoffReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MeromorphicDifference/BirkhoffReduction.lean) · 9 public theorems · 0 definitions · 1,100 lines

This module provides the three reduction and continuation stages used in the proof of Birkhoff–Grothendieck factorization on an annulus:

- `exists_zero_free_factorization_on_annulus`: clears finitely many determinant zeros of the outer factor `M` in `{w | t₁ < ‖w‖}` via `dslope` column division.
- `exists_grothendieck_reduction_at_zero`: performs Grothendieck column reduction at `ζ = 0` (infinity) to extract integer Birkhoff indices `k : Fin m → ℤ`.
- `extend_birkhoff_factorization_on_annulus`: analytically continues a Birkhoff factorization from a subannulus `{t₁ < ‖w‖ < t₂}` to the full annulus `{r₁ < ‖w‖ < r₂}`.

**Public declarations** (extracted from source; the module docstring lists none)

`differentiableOn_matrix_det`, `differentiableOn_matrix_comp_inv`, `differentiableOn_diagonal_zpow`, `isUnit_diagonal_zpow`, `diagonal_zpow_mul_neg`, `diagonal_zpow_neg_mul`, `exists_zero_free_factorization_on_annulus`, `exists_grothendieck_reduction_at_zero`, `extend_birkhoff_factorization_on_annulus`

**Sources**: [Förster 1981](https://doi.org/10.1007/978-1-4612-5961-9), *Lectures on Riemann Surfaces*; [Conway 1978](https://doi.org/10.1007/978-1-4612-6313-5), *Functions of One Complex Variable I*; [van der Put & Singer 1997](https://doi.org/10.1007/bfb0096118), *Galois Theory of Difference Equations*; [Clancey & Gohberg 1981](https://doi.org/10.1007/978-3-0348-5492-4), *Factorization of Matrix Functions and Singular Integral Operators*; [Birkhoff 1913](https://doi.org/10.2307/20025482), *The Generalized Riemann Problem for Linear Differential Equations and the Allied Problems for Linear Difference and q-Difference Equations*


### Zero-Shrinkage Additive Splitting and Multiplicative Cartan Lemma

`PaperLib.Analysis.MeromorphicDifference.CartanSplitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MeromorphicDifference/CartanSplitting.lean) · 15 public theorems · 2 definitions · 1,271 lines

This module provides the analytic core for solving holomorphic matrix difference equations:

1. **Matrix normed-algebra and holomorphy helpers** under `Matrix.Norms.Operator`: entrywise characterization of `DifferentiableAt`/`DifferentiableOn`/`Differentiable`, holomorphy of matrix inversion, Neumann-series bounds on `(1 + X)⁻¹ - 1`, and uniform holomorphic limits of geometrically Cauchy matrix sequences.
2. **Zero-shrinkage additive splitting (`exists_additive_splitting_of_cutoff`)**: given open $U_1, U_2 \subseteq \mathbb{C}$ and a smooth cutoff $\chi$ transitioning inside a bounded part of $U_1 \cap U_2$, every bounded holomorphic $G$ on $U_1 \cap U_2$ splits as $G = T_1 - T_2$ with $T_i$ holomorphic on all of $U_i$ (zero shrinkage) and operator norm bounded by `additiveSplitConst R Md * B`, plus decay $T_2 \to 0$ along `cobounded ℂ` when $U_1 \cap U_2$ is bounded.
3. **Multiplicative Cartan lemma (`exists_cartan_splitting_of_cutoff`)**: Newton–Cartan iteration splitting any holomorphic $F$ on $U_1 \cap U_2$ sufficiently close to $1$ into $F = H_1 H_2^{-1}$ with $H_i$ holomorphic and invertible on all of $U_i$ (and $H_2 \to 1$ along `cobounded ℂ` when $U_1 \cap U_2$ is bounded and $U_2 \in \mathrm{cobounded}\,\mathbb{C}$).

**Public declarations** (extracted from source; the module docstring lists none)

`matrix_norm_le_of_entry_le`, `norm_one_matrix_le`, `differentiableWithinAt_matrix_iff`, `differentiableOn_matrix_iff`, `differentiable_matrix_iff`, `differentiableWithinAt_matrix_det`, `differentiableWithinAt_matrix_adjugate`, `differentiableOn_matrix_inv`, `continuousOn_matrix_inv`, `isUnit_one_add_of_norm_lt_one`, `exists_differentiableOn_of_norm_step_le`, `differentiableAt_cauchyTransform_of_eq_zero_on_ball`, `additiveSplitConst`, `one_le_additiveSplitConst`, `exists_additive_splitting_of_cutoff`, `exists_cartan_splitting_of_cutoff`

**Sources**: [Conway 1978](https://doi.org/10.1007/978-1-4612-6313-5), *Functions of One Complex Variable I*; [Lang 1999](https://doi.org/10.1007/978-1-4757-3083-8), *Complex Analysis*; [Förster 1981](https://doi.org/10.1007/978-1-4612-5961-9), *Lectures on Riemann Surfaces*; [Clancey & Gohberg 1981](https://doi.org/10.1007/978-3-0348-5492-4), *Factorization of Matrix Functions and Singular Integral Operators*; [Remmert 1998](https://doi.org/10.1007/978-1-4757-2956-6), *Classical Topics in Complex Function Theory*


### Shifted Divisor Counting and Radial Nevanlinna Characteristic Bounds

`PaperLib.Analysis.MeromorphicDifference.CharacteristicShift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MeromorphicDifference/CharacteristicShift.lean) · 43 public theorems · 5 definitions · 873 lines

This module develops translation automorphisms for locally finitely supported integer-valued divisors, establishes compatibility with global meromorphic divisors, and proves unconditional quantitative radial inequalities comparing the Nevanlinna counting function and characteristic function of a translated meromorphic function against those of the original function at any dilated radius `lam * r` (`1 < lam`), together with multi-increment forward difference bounds:

1. *Translated divisors and radial shift threshold*: The ordered additive group automorphism `Function.locallyFinsupp.translate` on `Function.locallyFinsupp E ℤ` sending `D` to `z ↦ D (z + c)`, its group-action and lattice identities (`translate_zero`, `translate_add`, `translate_symm`, `posPart_translate`, `negPart_translate`), unconditional compatibility with global meromorphic divisors (`MeromorphicOn.divisor_shift_univ`), and the radial shift threshold `ValueDistribution.shiftRadiusThreshold`.
2. *Quantitative radial shift inequality for counting functions*: For every proper normed additive commutative group `E`, every non-negative divisor `D : Function.locallyFinsupp E ℤ`, every shift `c : E`, every dilation factor `1 < lam`, and every radius `shiftRadiusThreshold lam c ≤ r`, `logCounting (translate c D) r ≤ logCounting D (lam * r) + logCounting (translate c D) r₀` (`Function.locallyFinsuppWithin.logCounting_translate_le`), and consequently the corresponding bound for `ValueDistribution.logCounting` at any target value `a : WithTop F` (`ValueDistribution.logCounting_shift_le`).
3. *Goldberg--Ostrovskii radial shift sandwich for the Nevanlinna characteristic*: The Cartan trailing-coefficient circle average `ValueDistribution.cartanConstant`, upper and lower radial shift bounds (`ValueDistribution.characteristic_shift_top_le`, `ValueDistribution.characteristic_top_le_shift`), asymptotic shift bounds (`ValueDistribution.exists_characteristic_shift_top_eventuallyLE`), and `2 ^ n` dilated bounds for multi-increment forward differences `TauCeti.fwdDiffList cs f` and iterated single-step forward differences `(Δ_[c])^[n] f` (`ValueDistribution.exists_characteristic_fwdDiffList_top_eventuallyLE`, `ValueDistribution.exists_characteristic_fwdDiff_iter_top_eventuallyLE`, `ValueDistribution.isBigO_posPart_characteristic_fwdDiff_iter_sub`).

**Main declarations**

- `Function.locallyFinsupp.translate`: translation automorphism `D ↦ (z ↦ D (z + c))` as an ordered additive group isomorphism `locallyFinsupp E ℤ ≃+o locallyFinsupp E ℤ`.
- `MeromorphicOn.divisor_shift_univ`: unconditional compatibility of global meromorphic divisors with argument translation `z ↦ z + c`.
- `ValueDistribution.shiftRadiusThreshold`: radial threshold `max 1 ((2 * lam - 1) / (lam - 1) * ‖c‖)` above which dilated disks cover shifted disks.
- `Function.locallyFinsuppWithin.logCounting_translate_le`: quantitative radial shift inequality for `Function.locallyFinsuppWithin.logCounting` of a non-negative divisor.
- `ValueDistribution.logCounting_shift_le`: quantitative radial shift inequality for `ValueDistribution.logCounting` of `z ↦ f (z + c)` at any `a : WithTop F`.
- `ValueDistribution.cartanConstant`: the Cartan trailing-coefficient circle average at the origin.
- `ValueDistribution.characteristic_shift_top_le`, `ValueDistribution.characteristic_top_le_shift`: Goldberg--Ostrovskii upper and lower radial shift inequalities for the Nevanlinna characteristic.
- `ValueDistribution.exists_characteristic_fwdDiffList_top_eventuallyLE`, `ValueDistribution.exists_characteristic_fwdDiff_iter_top_eventuallyLE`: asymptotic `2 ^ n` characteristic bounds for multi-increment and iterated forward differences.

**Sources**: [Conway 1978](https://doi.org/10.1007/978-1-4612-6313-5), *Functions of One Complex Variable I*; [Remmert 1998](https://doi.org/10.1007/978-1-4757-2956-6), *Classical Topics in Complex Function Theory*; [Chiang & Feng 2008](https://doi.org/10.1007/s11139-007-9101-1), *On the Nevanlinna characteristic of f(z+eta) and difference equations in the complex plane*; [Chiang & Feng 2009](https://doi.org/10.1090/s0002-9947-09-04663-7), *On the growth of logarithmic differences, difference quotients and logarithmic derivatives of meromorphic functions*


### Chiang--Feng Shift Proximity Estimates and Linear Difference Deficiency Bounds

`PaperLib.Analysis.MeromorphicDifference.ChiangFeng` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MeromorphicDifference/ChiangFeng.lean) · 7 public theorems · 0 definitions · 968 lines

This module formalizes the Chiang--Feng shift proximity theorem for meromorphic functions of finite Nevanlinna order on `ℂ` together with its linear difference zero-deficiency bound:

1. **Arbitrary-Exponent Negative-Power Circle Averages** (`ValueDistribution.circleAverage_norm_sub_rpow_neg_le`, `ValueDistribution.circleIntegrable_norm_sub_rpow_neg`): for any `0 < r`, any exponent `0 < α < 1`, and any center `u : ℂ`, `w ↦ ‖w - u‖ ^ (-α)` is circle-integrable on `sphere 0 r` with circle average at most `2 / (1 - α) * r ^ (-α)`.
2. **Chiang--Feng Shift Proximity Theorem** (`ValueDistribution.proximity_shift_div_shift_isBigO_rpow`, `ValueDistribution.proximity_shift_div_isBigO_rpow`): for any meromorphic function `f : ℂ → ℂ` of finite order `HasOrderLE f σ` (`0 ≤ σ`), any complex shifts `η₁, η₂ : ℂ`, and every `ε > 0`, `proximity (fun z ↦ f (z + η₁) / f (z + η₂)) ⊤ =O[atTop] fun r ↦ r ^ (σ - 1 + ε)` (and similarly `proximity (fun z ↦ f (z + c) / f z) ⊤ =O[atTop] fun r ↦ r ^ (σ - 1 + ε)`).
3. **Linear Difference Zero-Counting Deficiency Bound** (`ValueDistribution.characteristic_sub_logCounting_zero_isBigO_of_linear_shift_eq` and its `MeromorphicNFOn` and `Differentiable` specializations): if `∑ j : Fin (m + 1), a j z * f (z + c j) = F z` codiscretely on `ℂ` with `F` not codiscretely zero, coefficients `a j` and right-hand side `F` of order at most `β ≥ 0`, and `f` of order at most `σ ≥ 0`, then `characteristic f ⊤ r - logCounting f 0 r = O(r ^ (max β (σ - 1) + ε))` for every `ε > 0`.

**Main declarations**

- `ValueDistribution.circleAverage_norm_sub_rpow_neg_le`, `ValueDistribution.circleIntegrable_norm_sub_rpow_neg`
- `ValueDistribution.proximity_shift_div_shift_isBigO_rpow`, `ValueDistribution.proximity_shift_div_isBigO_rpow`
- `ValueDistribution.not_eventuallyEq_codiscrete_zero_of_meromorphicNFOn`, `ValueDistribution.not_eventuallyEq_codiscrete_zero_of_differentiable`, `ValueDistribution.characteristic_sub_logCounting_zero_isBigO_of_linear_shift_eq`, `ValueDistribution.characteristic_sub_logCounting_zero_isBigO_of_meromorphicNFOn`, `ValueDistribution.characteristic_sub_logCounting_zero_isBigO_of_differentiable`

**Sources**: [Conway 1978](https://doi.org/10.1007/978-1-4612-6313-5), *Functions of One Complex Variable I*; [Remmert 1998](https://doi.org/10.1007/978-1-4757-2956-6), *Classical Topics in Complex Function Theory*; [Chiang & Feng 2008](https://doi.org/10.1007/s11139-007-9101-1), *On the Nevanlinna characteristic of f(z+eta) and difference equations in the complex plane*; [Chiang & Feng 2009](https://doi.org/10.1090/s0002-9947-09-04663-7), *On the growth of logarithmic differences, difference quotients and logarithmic derivatives of meromorphic functions*


### Matrix Mercator Logarithm and Disk Homotopy-Exponential Runge Approximation

`PaperLib.Analysis.MeromorphicDifference.DiskApproximation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MeromorphicDifference/DiskApproximation.lean) · 9 public theorems · 1 definitions · 919 lines

This module proves:

1. **Matrix Mercator logarithm (`matrixLog`)**: convergent power series for `‖X‖ < 1`, holomorphy under composition (`differentiableOn_matrixLog_comp`), and the matrix identity `exp (log (1 + X)) = 1 + X` (`exp_matrixLog`).
2. **Disk homotopy-exponential Runge approximation (`exists_entire_isUnit_approx_on_closedBall`)**: any holomorphic pointwise-invertible matrix family `G` on an open disk `B(0, R)` can be approximated uniformly on any smaller closed disk `closedBall 0 r` (`0 ≤ r < R`) by an entire pointwise-invertible matrix family `H : ℂ → GL_m(ℂ)`.

**Public declarations** (extracted from source; the module docstring lists none)

`matrixLog`, `summable_matrixLog`, `differentiableOn_matrixLog_comp`, `exp_matrixLog`, `metric_uniform_of_continuousOn_compact`, `norm_exp_matrix_le`, `norm_exp_sub_exp_le`, `norm_list_prod_sub_le`, `exists_homotopy_log_factorization_of_starConvex`, `exists_entire_isUnit_approx_on_closedBall`

**Sources**: [Conway 1978](https://doi.org/10.1007/978-1-4612-6313-5), *Functions of One Complex Variable I*; [Horn & Johnson 1991](https://doi.org/10.1017/cbo9780511840371), *Topics in Matrix Analysis*; [Higham 2008](https://doi.org/10.1137/1.9780898717778), *Functions of Matrices*; [Förster 1981](https://doi.org/10.1007/978-1-4612-5961-9), *Lectures on Riemann Surfaces*; [Clancey & Gohberg 1981](https://doi.org/10.1007/978-3-0348-5492-4), *Factorization of Matrix Functions and Singular Integral Operators*


### Global Entire Fundamental Matrix Solutions

`PaperLib.Analysis.MeromorphicDifference.EntireSystem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MeromorphicDifference/EntireSystem.lean) · 2 public theorems · 0 definitions · 540 lines

This module glues horizontal-strip fundamental matrix solutions `Y_n` of `Y (z + 1) = F z * Y z` on `{z : ℂ | |z.im| < n + 2}` into a global entire pointwise-invertible fundamental matrix solution `Y : ℂ → Matrix (Fin m) (Fin m) ℂ`.

**Main results**

- `TauCeti.RiemannSurface.MeromorphicFunction.exists_entire_fundamental_solution`: For any entire pointwise-invertible matrix function `F : ℂ → Matrix (Fin m) (Fin m) ℂ`, there exists an entire pointwise-invertible matrix function `Y : ℂ → Matrix (Fin m) (Fin m) ℂ` solving `Y (z + 1) = F z * Y z` for all `z : ℂ`.

**Sources**: [Förster 1981](https://doi.org/10.1007/978-1-4612-5961-9), *Lectures on Riemann Surfaces*; [Remmert 1998](https://doi.org/10.1007/978-1-4757-2956-6), *Classical Topics in Complex Function Theory*; [van der Put & Singer 1997](https://doi.org/10.1007/bfb0096118), *Galois Theory of Difference Equations*; [Birkhoff 1913](https://doi.org/10.2307/20025482), *The Generalized Riemann Problem for Linear Differential Equations and the Allied Problems for Linear Difference and q-Difference Equations*; [Praagman 1986](https://doi.org/10.1515/crll.1986.369.101), *Fundamental solutions for meromorphic linear difference equations in the complex plane, and related problems.*


### Meromorphic Gauge Desingularization of Invertible Difference Systems

`PaperLib.Analysis.MeromorphicDifference.GaugeDesingularization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MeromorphicDifference/GaugeDesingularization.lean) · 1 public theorems · 7 definitions · 841 lines

This module proves that every invertible meromorphic matrix $A \in \mathrm{GL}_m(\mathcal{M}(\mathbb{C}))$ is meromorphically gauge-equivalent to an entire pointwise-invertible matrix $F : \mathbb{C} \to \mathrm{GL}_m(\mathbb{C})$: there exists $P \in \mathrm{GL}_m(\mathcal{M}(\mathbb{C}))$ such that $T_1(P) A P^{-1} = \mathrm{ofEntireMatrix}(F)$.

**Main declarations**

- `TauCeti.RiemannSurface.MeromorphicFunction.exists_gauge_entire_isUnit`: global meromorphic gauge desingularization of any $A \in \mathrm{GL}_m(\mathcal{M}(\mathbb{C}))$ to an entire pointwise-invertible matrix.

**Sources**: [Förster 1981](https://doi.org/10.1007/978-1-4612-5961-9), *Lectures on Riemann Surfaces*; [Horn & Johnson 1991](https://doi.org/10.1017/cbo9780511840371), *Topics in Matrix Analysis*; [van der Put & Singer 1997](https://doi.org/10.1007/bfb0096118), *Galois Theory of Difference Equations*; [Praagman 1986](https://doi.org/10.1515/crll.1986.369.101), *Fundamental solutions for meromorphic linear difference equations in the complex plane, and related problems.*; [Birkhoff 1913](https://doi.org/10.2307/20025482), *The Generalized Riemann Problem for Linear Differential Equations and the Allied Problems for Linear Difference and q-Difference Equations*


### Nevanlinna Order of Growth, Entire Equivalence, and Yanagihara's Theorem

`PaperLib.Analysis.MeromorphicDifference.GrowthOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MeromorphicDifference/GrowthOrder.lean) · 46 public theorems · 3 definitions · 935 lines

This module formalizes the Nevanlinna order of growth of meromorphic maps on `ℂ`, establishes its algebraic, rational-composition, shift, and difference stability properties, proves the Poisson--Jensen interior maximum inequality and equivalence with maximum-modulus growth order (`TauCeti.OrderLE`, `TauCeti.IsFiniteOrder`) for entire functions, and deduces Yanagihara's autonomous difference Malmquist theorem (`max (deg P) (deg Q) ≤ 1` for nonconstant finite-order meromorphic solutions of `f (z + c) = P(f z) / Q(f z)`).

**Main declarations**

- `ValueDistribution.HasOrderLE`, `ValueDistribution.IsFiniteNevanlinnaOrder`, `ValueDistribution.nevanlinnaOrder`: Nevanlinna order upper-bound predicate, finite-order predicate, and extended non-negative real Nevanlinna order `ρ(f) : ℝ≥0∞`.
- `ValueDistribution.hasOrderLE_shift_iff`, `ValueDistribution.nevanlinnaOrder_shift`, `ValueDistribution.nevanlinnaOrder_fwdDiff_le`, `ValueDistribution.nevanlinnaOrder_fwdDiff_div_le`, `ValueDistribution.nevanlinnaOrder_fwdDiffList_le`: shift invariance and difference bounds.
- `ValueDistribution.posLog_norm_le_proximity_of_differentiable`, `ValueDistribution.posLog_norm_le_characteristic_of_differentiable`, `ValueDistribution.hasOrderLE_iff_orderLE`, `ValueDistribution.isFiniteNevanlinnaOrder_iff_isFiniteOrder`: Poisson--Jensen interior maximum inequality and equivalence of Nevanlinna and maximum-modulus orders for entire functions.
- `ValueDistribution.nevanlinnaOrder_eq_top_of_autonomous_rat_diff`, `ValueDistribution.max_natDegree_le_one_of_isFiniteNevanlinnaOrder`: Yanagihara's autonomous difference Malmquist theorem and difference Riccati reduction.

**Sources**: [Conway 1978](https://doi.org/10.1007/978-1-4612-6313-5), *Functions of One Complex Variable I*; [Remmert 1998](https://doi.org/10.1007/978-1-4757-2956-6), *Classical Topics in Complex Function Theory*; [Chiang & Feng 2008](https://doi.org/10.1007/s11139-007-9101-1), *On the Nevanlinna characteristic of f(z+eta) and difference equations in the complex plane*; [Yanagihara 1986](https://doi.org/10.1007/bf00276862), *Meromorphic solutions of some difference equations of nth order*


### Local Valuation-Ring Factorization for Meromorphic Matrices

`PaperLib.Analysis.MeromorphicDifference.LocalFactorization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MeromorphicDifference/LocalFactorization.lean) · 36 public theorems · 7 definitions · 1,133 lines

This module develops entire lifts to `MeromorphicFunction ℂ`, local regularity predicates `IsRegularAt` and `IsGLRegularAt` at points of `ℂ`, local Smith-style diagonalization over the valuation ring $\mathcal{O}_w = \{f \in \mathcal{M}(\mathbb{C}) \mid \mathrm{ord}_w(f) \ge 0\}$, and uniform-length alternating unitriangular factorization of locally regular invertible matrices over $\mathcal{O}_w$.

**Main declarations**

- `TauCeti.RiemannSurface.MeromorphicFunction.ofEntire`, `TauCeti.RiemannSurface.MeromorphicFunction.ofEntireMatrix`: lifts of entire scalar and matrix functions to `MeromorphicFunction ℂ`.
- `TauCeti.RiemannSurface.MeromorphicFunction.IsRegularAt`, `TauCeti.RiemannSurface.MeromorphicFunction.IsGLRegularAt`: local holomorphy and local $\mathrm{GL}_m(\mathcal{O}_w)$ regularity predicates at $w \in \mathbb{C}$.
- `TauCeti.RiemannSurface.MeromorphicFunction.exists_diag_factor_at`: local diagonalization $M = L \cdot \mathrm{diag}((z - w)^{k_i}) \cdot R$ with $L, R \in \mathrm{GL}_m(\mathcal{O}_w)$.
- `TauCeti.RiemannSurface.MeromorphicFunction.exists_unitriangular_factor_at`: factorization $R = D \cdot \prod_{r=0}^{2m} E_r$ into a regular diagonal unit and $2m + 1$ alternating upper/lower unitriangular matrices over $\mathcal{O}_w$.

**Sources**: [Förster 1981](https://doi.org/10.1007/978-1-4612-5961-9), *Lectures on Riemann Surfaces*; [Remmert 1991](https://doi.org/10.1007/978-1-4612-0939-3), *Theory of Complex Functions*; [Clancey & Gohberg 1981](https://doi.org/10.1007/978-3-0348-5492-4), *Factorization of Matrix Functions and Singular Integral Operators*; [van der Put & Singer 1997](https://doi.org/10.1007/bfb0096118), *Galois Theory of Difference Equations*


### Complex Matrix Logarithms, Meromorphic Matrix Exponentials, and Shifted Gamma Products

`PaperLib.Analysis.MeromorphicDifference.MatrixExponential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MeromorphicDifference/MatrixExponential.lean) · 61 public theorems · 7 definitions · 949 lines

This module develops the (under standard Lean axioms) analytic and algebraic infrastructure underlying unconditional meromorphic fundamental solutions of constant-matrix and rank-one rational linear difference equations over `TauCeti.RiemannSurface.MeromorphicFunction ℂ`:

- **Complex matrix logarithm and exponential surjectivity (`Matrix.unipotentLog`, `Matrix.exp_unipotentLog`, `Matrix.exists_exp_eq_of_isUnit_complex`)**: truncated Mercator logarithm on unipotent matrices inverted by `NormedSpace.exp` via `PowerSeries.subst_exp_log ℚ`, combined with the Jordan–Chevalley spectral-projector decomposition over $\mathbb{C}$ to prove surjectivity of $\exp : M_\iota(\mathbb{C}) \to \mathrm{GL}_\iota(\mathbb{C})$.
- **Complex dilation biholomorphisms and rescaling automorphisms (`Diffeomorph.scale`, `TauCeti.RiemannSurface.MeromorphicFunction.scaleAlgEquiv`)**: biholomorphic dilations $z \mapsto c z$ ($c \neq 0$) intertwining arbitrary-step shifts $T_c$ with the unit shift $T_1$.
- **Scalar and matrix exponential meromorphic elements (`expConst`, `expMatrix`, `exists_expMatrix_shiftAlgEquiv_eq`)**: global entire lifts $z \mapsto \exp(c z)$ and $z \mapsto \exp(z B)$ in `MeromorphicFunction ℂ`, their additivity, invertibility, shift laws, Jacobi determinant formula $\det(\exp(z B)) = \exp(\mathrm{tr}(B)\, z)$ via `Matrix.det_exp`, and unconditional constant-matrix difference solutions for every $A \in \mathrm{GL}_\iota(\mathbb{C})$ and $c \neq 0$.
- **Shifted Euler Gamma products and rank-one rational difference solutions (`gammaShift`, `gammaShiftProd`, `exists_unit_shiftAlgEquiv_eq_ofPlaneRatFunc_mul`)**: translates $\Gamma(z - \zeta)$, finite products thereof with ascending Pochhammer shift formulas, and unconditional unit solutions of $T_c u = \iota(R)\, u$ for every nonzero step $c \neq 0$ and every nonzero rational function $R \in \mathbb{C}(X) \setminus \{0\}$.

**Main declarations**

- `Matrix.unipotentLog`, `Matrix.unipotentLog_pow_eq_zero`, `Matrix.isNilpotent_unipotentLog`, `Matrix.exp_unipotentLog`, `Matrix.exists_exp_eq_of_isUnit_complex`.
- `Diffeomorph.scale`, `TauCeti.RiemannSurface.MeromorphicFunction.scaleAlgEquiv`, `TauCeti.RiemannSurface.MeromorphicFunction.scaleAlgEquiv_symm`, `TauCeti.RiemannSurface.MeromorphicFunction.scaleAlgEquiv_planeCoordinate`, `TauCeti.RiemannSurface.MeromorphicFunction.scaleAlgEquiv_shiftAlgEquiv`, `TauCeti.RiemannSurface.MeromorphicFunction.scaleAlgEquiv_comp_shiftAlgEquiv`.
- `TauCeti.RiemannSurface.MeromorphicFunction.expConst`, `TauCeti.RiemannSurface.MeromorphicFunction.expMatrix`, `TauCeti.RiemannSurface.MeromorphicFunction.scaleAlgEquiv_expMatrix`, `TauCeti.RiemannSurface.MeromorphicFunction.det_expMatrix`, `TauCeti.RiemannSurface.MeromorphicFunction.exists_expMatrix_shiftAlgEquiv_eq`.
- `TauCeti.RiemannSurface.MeromorphicFunction.gammaShift`, `TauCeti.RiemannSurface.MeromorphicFunction.gammaShiftProd`, `TauCeti.RiemannSurface.MeromorphicFunction.exists_unit_shiftAlgEquiv_one_eq_aeval_mul`, `TauCeti.RiemannSurface.MeromorphicFunction.exists_unit_shiftAlgEquiv_one_eq_rat_mul`, `TauCeti.RiemannSurface.MeromorphicFunction.exists_unit_shiftAlgEquiv_one_eq_ofPlaneRatFunc_mul`, `TauCeti.RiemannSurface.MeromorphicFunction.exists_unit_shiftAlgEquiv_eq_aeval_mul`, `TauCeti.RiemannSurface.MeromorphicFunction.exists_unit_shiftAlgEquiv_eq_rat_mul`, `TauCeti.RiemannSurface.MeromorphicFunction.exists_unit_shiftAlgEquiv_eq_ofPlaneRatFunc_mul`.

**Sources**: [Horn & Johnson 1991](https://doi.org/10.1017/cbo9780511840371), *Topics in Matrix Analysis*; [Conway 1978](https://doi.org/10.1007/978-1-4612-6313-5), *Functions of One Complex Variable I*; [Higham 2008](https://doi.org/10.1137/1.9780898717778), *Functions of Matrices*; [van der Put & Singer 1997](https://doi.org/10.1007/bfb0096118), *Galois Theory of Difference Equations*


### Fundamental Matrix Solutions, Difference Companion Matrices, and Linear Difference Closure

`PaperLib.Analysis.MeromorphicDifference.MatrixSystem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MeromorphicDifference/MatrixSystem.lean) · 43 public theorems · 4 definitions · 907 lines

This module develops (under standard Lean axioms) algebraic foundations for first-order matrix difference systems and higher-order linear difference operators over difference rings and difference fields modeled on canonical ring endomorphisms $\tau : R \to R$ and shift Ore extensions $K[X; \tau, 0]$ (`TauCeti.OreExtension τ.toEqLocusFieldAlgHom 0`):

- **Fundamental matrix solutions (`RingHom.HasFundamentalMatrixSolution`)**: solvability of $\tau(Y) = A Y$ with $Y \in \mathrm{GL}_\iota(R)$, identity and empty-index cases, bijective reindexing invariance, difference gauge equivalence $A \mapsto \tau(P) A P^{-1}$ and constant-matrix similarity over `τ.eqLocusS (RingHom.id R)` and `τ.eqLocus (RingHom.id R)`, difference-homomorphism functoriality and ring-isomorphism invariance, diagonal and block-diagonal closure, field-level invertibility necessity, and the characteristic-zero $2 I_2$ obstruction over $(F, \mathrm{id}_F)$.
- **Difference companion matrices and Casorati bridge (`RingHom.diffCompanionMatrix`)**: the $n \times n$ companion matrix of an Ore difference operator $P \in K[X; \tau, 0]$, its determinant $(-1)^{m+1} p_0 / p_{m+1}$ and invertibility criterion, identification of a companion fundamental matrix with the Casorati matrix `τ.casoratiMatrix` of its top row, explicit sum-of-iterates evaluation of `AlgHom.shiftEndAlgHom`, and identification of `LinearMap.ker (τ.toEqLocusFieldAlgHom.shiftEndAlgHom P)` with `τ.linearDiffKer`.
- **Linear difference closure (`RingHom.IsNontrivialDiffEq`, `RingHom.IsLinearlyDifferenceClosed`)**: general deductions over any difference field $(K, \tau)$ in which every invertible square matrix admits a fundamental matrix solution, yielding arbitrary finite-index solvability, finite-dimensionality (`finite_ker_shiftEndAlgHom`) and exact homogeneous kernel rank/dimension $\dim_{K^\tau} \ker(P) = \deg(P)$ (and $\dim_{K^\tau} \mathrm{linearDiffKer}(a) = m$), linear difference closure when $\tau$ is inversive, surjectivity of every nonzero scalar operator, solvability of inhomogeneous vector systems $\tau(v) = A v + b$, and a negative witness over $(\mathbb{Q}, \mathrm{id})$.

**Main declarations**

- `RingHom.HasFundamentalMatrixSolution`, `RingHom.hasFundamentalMatrixSolution_iff_generalLinearGroup`, `RingHom.hasFundamentalMatrixSolution_reindex_iff`, `RingHom.hasFundamentalMatrixSolution_gauge_iff`, `RingHom.hasFundamentalMatrixSolution_conj_of_map_eq`, `RingHom.hasFundamentalMatrixSolution_conj_of_mem_eqLocusS`, `RingHom.hasFundamentalMatrixSolution_conj_of_mem_eqLocus`, `RingHom.HasFundamentalMatrixSolution.map_hom`, `RingHom.hasFundamentalMatrixSolution_iff_of_ringEquiv`, `RingHom.hasFundamentalMatrixSolution_diagonal`, `RingHom.HasFundamentalMatrixSolution.fromBlocks_zero`, `RingHom.HasFundamentalMatrixSolution.isUnit_of_field`, `RingHom.not_hasFundamentalMatrixSolution_id_two_smul_one`, `RingHom.exists_isUnit_not_hasFundamentalMatrixSolution`: fundamental matrix solution API.
- `RingHom.diffCompanionMatrix`, `RingHom.det_diffCompanionMatrix`, `RingHom.isUnit_diffCompanionMatrix`, `RingHom.casoratiMatrix_row_zero_eq_of_mapMatrix_eq_diffCompanionMatrix_mul`, `RingHom.shiftEndAlgHom_apply_eq_sum`, `RingHom.shiftEndAlgHom_apply_eq_sum_range`, `RingHom.shiftEndAlgHom_row_zero_eq_zero_of_mapMatrix_eq_diffCompanionMatrix_mul`, `RingHom.ker_shiftEndAlgHom_eq_linearDiffKer`, `RingHom.finite_ker_shiftEndAlgHom`: difference companion matrices and Casorati bridge.
- `RingHom.IsNontrivialDiffEq`, `RingHom.IsLinearlyDifferenceClosed`, `RingHom.hasFundamentalMatrixSolution_of_fintype`, `RingHom.rank_ker_shiftEndAlgHom_eq_of_hasFundamentalMatrixSolution`, `RingHom.finrank_ker_shiftEndAlgHom_eq_of_hasFundamentalMatrixSolution`, `RingHom.finrank_linearDiffKer_eq_of_hasFundamentalMatrixSolution`, `RingHom.isLinearlyDifferenceClosed_of_isInversive_of_hasFundamentalMatrixSolution`, `RingHom.IsLinearlyDifferenceClosed.exists_shiftEndAlgHom_eq`, `RingHom.exists_map_vec_eq_mulVec_add_of_isInversive_of_hasFundamentalMatrixSolution`, `RingHom.not_isLinearlyDifferenceClosed_id_rat`: linear difference closure and general deductions.

**Sources**: [Conway 1978](https://doi.org/10.1007/978-1-4612-6313-5), *Functions of One Complex Variable I*; [Horn & Johnson 1991](https://doi.org/10.1017/cbo9780511840371), *Topics in Matrix Analysis*; [van der Put & Singer 1997](https://doi.org/10.1007/bfb0096118), *Galois Theory of Difference Equations*; [Levin 2008](https://doi.org/10.1007/978-1-4020-6947-5), *Difference Algebra*; [Birkhoff 1913](https://doi.org/10.2307/20025482), *The Generalized Riemann Problem for Linear Differential Equations and the Allied Problems for Linear Difference and q-Difference Equations*


### Praagman's Fundamental Matrix Solution Theorem and Linear Closure of $\mathcal{M}(\mathbb{C})$

`PaperLib.Analysis.MeromorphicDifference.Praagman` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MeromorphicDifference/Praagman.lean) · 35 public theorems · 0 definitions · 597 lines

This module proves Praagman's fundamental matrix solution theorem over `TauCeti.RiemannSurface.MeromorphicFunction ℂ` under standard Lean axioms, separated into two sections:

1. **Rescaling, unconditional base cases, and sharpness obstructions**: rescaling equivalence reducing arbitrary nonzero step $c \neq 0$ to unit step $c = 1$; unconditional constant-matrix (`expMatrix`) and rational-diagonal (shifted Gamma) fundamental matrix solutions with a nonconstant $2 \times 2$ witness; and sharpness counterexamples for singular matrices, zero step $c = 0$, and the rational difference field $\mathbb{C}(X)$.
2. **Praagman's fundamental matrix solution theorem and structural consequences** (C. Praagman, *Compositio Math.* **59** (1986), 203–211, Theorem 2): universal unit-step solvability for invertible $m \times m$ meromorphic matrices (proved by global meromorphic gauge desingularization to an entire invertible system, horizontal-strip annular Cartan splitting, and Birkhoff exhaustion gluing), extended to arbitrary finite index sets and nonzero steps $c \neq 0$, sharp `↔ IsUnit A` characterization, companion fundamental solutions equal to their top-row Casorati matrix, linear difference closure of $(\mathcal{M}(\mathbb{C}), T_c)$, exact periodic-subfield kernel dimensions, global meromorphic antidifferences $\Delta_c y = b$, and inhomogeneous vector systems $T_c(v) = A v + b$.

**Main declarations**

- Base cases and obstructions: `hasFundamentalMatrixSolution_shiftAlgEquiv_iff_one`, `hasFundamentalMatrixSolution_algebraMap_of_isUnit`, `hasFundamentalMatrixSolution_algebraMap_one_of_isUnit`, `hasFundamentalMatrixSolution_diagonal_rat`, `hasFundamentalMatrixSolution_diagonal_rat_of_ne_zero`, `hasFundamentalMatrixSolution_diagonal_ofPlaneRatFunc_of_ne_zero`, `hasFundamentalMatrixSolution_diagonal_ofPlaneRatFunc`, `exists_nontrivial_nonconst_hasFundamentalMatrixSolution`, `not_hasFundamentalMatrixSolution_of_not_isUnit`, `not_hasFundamentalMatrixSolution_diagonal_one_zero`, `not_hasFundamentalMatrixSolution_shiftAlgEquiv_zero`, `finite_ker_shiftEndAlgHom`, `not_hasFundamentalMatrixSolution_ratFunc`, `not_hasFundamentalMatrixSolution_ratFunc_one`.
- Main theorem: `TauCeti.RiemannSurface.MeromorphicFunction.praagman_fundamental_solution`.
- Corollaries: `hasFundamentalMatrixSolution_shiftAlgEquiv_one`, `exists_isUnit_shiftAlgEquiv_one`, `exists_generalLinearGroup_shiftAlgEquiv_one`, `hasFundamentalMatrixSolution_shiftAlgEquiv_one_iff_isUnit`, `hasFundamentalMatrixSolution_shiftAlgEquiv`, `exists_isUnit_shiftAlgEquiv`, `exists_generalLinearGroup_shiftAlgEquiv`, `hasFundamentalMatrixSolution_shiftAlgEquiv_iff_isUnit`, `exists_diffCompanionMatrix_fundamental`, `isLinearlyDifferenceClosed_shiftAlgEquiv`, `isLinearlyDifferenceClosed_shiftAlgEquiv_one`, `rank_ker_shiftEndAlgHom_eq`, `finrank_ker_shiftEndAlgHom_eq`, `finrank_ker_shiftEndAlgHom_eq_of_natDegree_eq`, `finrank_linearDiffKer_eq`, `exists_casorati_ne_zero_mem_linearDiffKer`, `exists_shiftEndAlgHom_eq`, `exists_ne_zero_shiftEndAlgHom_eq`, `exists_fwdDiffMap_eq`, `exists_shiftAlgEquiv_vec_eq_mulVec_add`.

**Sources**: [Förster 1981](https://doi.org/10.1007/978-1-4612-5961-9), *Lectures on Riemann Surfaces*; [Remmert 1998](https://doi.org/10.1007/978-1-4757-2956-6), *Classical Topics in Complex Function Theory*; [Praagman 1986](https://doi.org/10.1515/crll.1986.369.101), *Fundamental solutions for meromorphic linear difference equations in the complex plane, and related problems.*; [van der Put & Singer 1997](https://doi.org/10.1007/bfb0096118), *Galois Theory of Difference Equations*; [Levin 2008](https://doi.org/10.1007/978-1-4020-6947-5), *Difference Algebra*


### Difference Fields of Meromorphic Functions, Periodic Subfields, and Casorati Determinants

`PaperLib.Analysis.MeromorphicDifference.Shift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MeromorphicDifference/Shift.lean) · 98 public theorems · 11 definitions · 910 lines

Flags: 3 formalization caveats

Difference-algebraic and divisor-orbit structure of `TauCeti.RiemannSurface.MeromorphicFunction ℂ` under complex translations $z \mapsto z + c$ ($c \in \mathbb{C}$), building on `TauCeti.RiemannSurface.MeromorphicFunction`, `RingHom.casorati`, and `AlgHom.diffLinearMap`: translation biholomorphisms (`Diffeomorph.translate`), shift automorphisms (`shiftAlgEquiv`), forward differences (`fwdDiffMap`), shift ratios (`shiftRatio`), logarithmic differences (`logDiff`), periodic subfields (`periodicSubfield`, `periodicExp`), rational shift equivariance and rigidity (`ofPlaneRatFunc`, `RatFunc.shiftAlgEquiv`, `range_ofPlaneRatFunc_inter_periodicSubfield`), and the meromorphic Casorati criterion and linear difference kernel dimension bounds (`casorati_ne_zero_iff_linearIndependent`, `finrank_linearDiffKer_le`, `finrank_linearDiffKer_eq_iff`).

**Main declarations**

- `Diffeomorph.translate`, `TauCeti.RiemannSurface.MeromorphicFunction.planeCoordinate`, `shiftAlgEquiv`, `fwdDiffMap`, `shiftRatio`, `logDiff`, `periodicSubfield`, `periodicExp`.
- `RatFunc.shiftAlgHom`, `RatFunc.shiftAlgEquiv`, `TauCeti.RiemannSurface.MeromorphicFunction.ofPlaneRatFunc`, `range_ofPlaneRatFunc_inter_periodicSubfield`.
- `TauCeti.RiemannSurface.MeromorphicFunction.casorati_ne_zero_iff_linearIndependent`, `rank_linearDiffKer_le`, `rank_linearDiffKer_eq_iff`, `finrank_linearDiffKer_le`, `finrank_linearDiffKer_eq_iff`.

**Sources**: [Conway 1978](https://doi.org/10.1007/978-1-4612-6313-5), *Functions of One Complex Variable I*; [Förster 1981](https://doi.org/10.1007/978-1-4612-5961-9), *Lectures on Riemann Surfaces*; [van der Put & Singer 1997](https://doi.org/10.1007/bfb0096118), *Galois Theory of Difference Equations*; [Levin 2008](https://doi.org/10.1007/978-1-4020-6947-5), *Difference Algebra*


### Fundamental Matrix Solutions on Horizontal Strips

`PaperLib.Analysis.MeromorphicDifference.StripSolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MeromorphicDifference/StripSolution.lean) · 1 public theorems · 3 definitions · 1,097 lines

This module constructs holomorphic pointwise-invertible fundamental matrix solutions `Y` of `Y (z + 1) = F z * Y z` on any horizontal strip `{z : ℂ | |z.im| < R}` for an entire pointwise-invertible matrix function `F : ℂ → Matrix (Fin m) (Fin m) ℂ`.

**Main results**

- `TauCeti.RiemannSurface.MeromorphicFunction.exists_strip_fundamental_solution`: For any entire pointwise-invertible matrix function `F` and any `R > 0`, there exists a holomorphic pointwise-invertible matrix function `Y` on `{z : ℂ | |z.im| < R}` satisfying `Y (z + 1) = F z * Y z` for all `z` with `|z.im| < R`.

**Sources**: [Förster 1981](https://doi.org/10.1007/978-1-4612-5961-9), *Lectures on Riemann Surfaces*; [Conway 1978](https://doi.org/10.1007/978-1-4612-6313-5), *Functions of One Complex Variable I*; [van der Put & Singer 1997](https://doi.org/10.1007/bfb0096118), *Galois Theory of Difference Equations*; [Praagman 1986](https://doi.org/10.1515/crll.1986.369.101), *Fundamental solutions for meromorphic linear difference equations in the complex plane, and related problems.*; [Birkhoff 1913](https://doi.org/10.2307/20025482), *The Generalized Riemann Problem for Linear Differential Equations and the Allied Problems for Linear Difference and q-Difference Equations*


### Euler's Gamma and Digamma Difference Equations and Rational Summability Obstructions

`PaperLib.Analysis.MeromorphicDifference.Summability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MeromorphicDifference/Summability.lean) · 30 public theorems · 3 definitions · 545 lines

Flags: 1 formalization caveat

This module formalizes Euler's Gamma and digamma elements inside the meromorphic difference field `TauCeti.RiemannSurface.MeromorphicFunction ℂ`, classifies all meromorphic solutions of the unit-step Gamma functional equation as the periodic subfield line generated by `gamma`, proves a degree-discrepancy irrationality theorem for multiplicative rational difference equations, and establishes the Abramov--Gosper finite-pole dispersion obstruction for isolated polar powers in contrast to rational antidifferences of reciprocal rising factorials:

- **Gamma and digamma meromorphic elements (`gamma`, `digamma`)**: global lifts of `Complex.Gamma` and `Complex.digamma` to `MeromorphicFunction ℂ` with evaluation formulas off nonpositive integers and exact local valuations of `gamma`.
- **Multiplicative Gamma difference equations and periodic coset classification**: $T_1 \Gamma_{\mathcal{M}} = z_{\mathcal{M}} \Gamma_{\mathcal{M}}$, $\Delta_1 \Gamma_{\mathcal{M}} = (z_{\mathcal{M}} - 1) \Gamma_{\mathcal{M}}$, $Q_1(\Gamma_{\mathcal{M}}) = z_{\mathcal{M}}$, $L_1(\Gamma_{\mathcal{M}}) = z_{\mathcal{M}} - 1$, iterated Pochhammer product formulas, and unique classification of solutions to $T_1 f = z_{\mathcal{M}} f$ as $p \cdot \Gamma_{\mathcal{M}}$ ($p \in \mathcal{P}_1$).
- **Degree-discrepancy irrationality**: nonexistence of nonzero rational solutions to $T_c(\iota(R)) = \iota(U / V) \iota(R)$ whenever $\deg U \neq \deg V$, implying $\Gamma_{\mathcal{M}} \notin \mathrm{im}(\iota)$.
- **Digamma additive difference equation, reciprocal rising antidifferences, and finite-pole obstruction**: $\Delta_1 \psi_{\mathcal{M}} = z_{\mathcal{M}}^{-1}$, harmonic telescoping, explicit rational antidifferences `reciprocalRisingAntidiff` for reciprocal rising factorials of length $\ge 2$, and the Abramov--Gosper obstruction excluding $(z_{\mathcal{M}} - z_0)^{-k}$ ($k \ge 1$, $c \neq 0$) from $\Delta_c$ of any finite-pole meromorphic function, implying $\psi_{\mathcal{M}} \notin \mathrm{im}(\iota)$.

**Main declarations**

- `TauCeti.RiemannSurface.MeromorphicFunction.gamma`, `TauCeti.RiemannSurface.MeromorphicFunction.digamma`: Euler's Gamma and digamma functions in `MeromorphicFunction ℂ`.
- `TauCeti.RiemannSurface.MeromorphicFunction.shiftAlgEquiv_one_gamma`, `TauCeti.RiemannSurface.MeromorphicFunction.shiftAlgEquiv_one_iterate_gamma`, `TauCeti.RiemannSurface.MeromorphicFunction.shiftAlgEquiv_one_eq_planeCoordinate_mul_iff`, `TauCeti.RiemannSurface.MeromorphicFunction.existsUnique_mem_periodicSubfield_one_mul_gamma`: functional equations, Pochhammer products, and $\mathcal{P}_1$-coset classification for `gamma`.
- `TauCeti.RiemannSurface.MeromorphicFunction.not_exists_ratFunc_shiftAlgEquiv_eq_mul`, `TauCeti.RiemannSurface.MeromorphicFunction.gamma_notMem_range_ofPlaneRatFunc`: degree-discrepancy obstruction and irrationality of `gamma`.
- `TauCeti.RiemannSurface.MeromorphicFunction.fwdDiffMap_one_digamma`, `TauCeti.RiemannSurface.MeromorphicFunction.reciprocalRisingAntidiff`, `TauCeti.RiemannSurface.MeromorphicFunction.fwdDiffMap_reciprocalRisingAntidiff`, `TauCeti.RiemannSurface.MeromorphicFunction.not_exists_finite_poles_fwdDiffMap_eq_zpow_neg`, `TauCeti.RiemannSurface.MeromorphicFunction.digamma_notMem_range_ofPlaneRatFunc`: digamma difference equations, rational rising-factorial antidifferences, finite-pole obstruction, and irrationality of `digamma`.

**Sources**: [Conway 1978](https://doi.org/10.1007/978-1-4612-6313-5), *Functions of One Complex Variable I*; [Remmert 1998](https://doi.org/10.1007/978-1-4757-2956-6), *Classical Topics in Complex Function Theory*; [van der Put & Singer 1997](https://doi.org/10.1007/bfb0096118), *Galois Theory of Difference Equations*; [Levin 2008](https://doi.org/10.1007/978-1-4020-6947-5), *Difference Algebra*


### Liouville Constancy and Valiron--Mohon'ko Rational Characteristic Identities

`PaperLib.Analysis.MeromorphicDifference.Valiron` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MeromorphicDifference/Valiron.lean) · 16 public theorems · 0 definitions · 899 lines

This file formalizes Liouville's boundedness characterization of codiscrete constancy for the Nevanlinna characteristic together with Valiron's polynomial and rational characteristic theorems for meromorphic functions on the complex plane.

**Main declarations**

- `ValueDistribution.exists_log_sub_le_characteristic_top`: every meromorphic function on `ℂ` that is not codiscretely constant satisfies `Real.log r - C ≤ characteristic f ⊤ r` for all `1 ≤ r`.
- `ValueDistribution.tendsto_characteristic_top_atTop`: for every meromorphic function on `ℂ` that is not codiscretely constant, `characteristic f ⊤` tends to `+∞` as `r → +∞`.
- `ValueDistribution.isBigO_characteristic_top_one_iff`: for a meromorphic function `f : ℂ → ℂ`, `characteristic f ⊤ =O[Filter.atTop] (1 : ℝ → ℝ)` if and only if `f` agrees with a constant outside a discrete subset of `ℂ`.
- `ValueDistribution.meromorphic_polynomial_comp`: postcomposing a meromorphic function `f : ℂ → ℂ` with a complex polynomial `P` preserves global meromorphy.
- `ValueDistribution.logCounting_polynomial_comp_top`: for `P ≠ 0` and meromorphic `f`, `logCounting (fun z ↦ P.eval (f z)) ⊤ r = (P.natDegree : ℝ) * logCounting f ⊤ r`.
- `ValueDistribution.exists_abs_posLog_polynomial_eval_sub_le`: for `P ≠ 0`, there exists `C ≥ 0` depending only on `P` such that `|log⁺ ‖P.eval w‖ - P.natDegree * log⁺ ‖w‖| ≤ C` for all `w : ℂ`.
- `ValueDistribution.exists_abs_proximity_and_characteristic_polynomial_comp_sub_le`: uniform `O(1)` bounds depending only on `P ≠ 0` for both `proximity (fun z ↦ P.eval (f z)) ⊤ r` and `characteristic (fun z ↦ P.eval (f z)) ⊤ r`.
- `ValueDistribution.meromorphicOrderAt_polynomial_comp_ne_top` and `ValueDistribution.codiscrete_polynomial_comp_ne_zero`: when `f` is meromorphic and not codiscretely constant and `Q ≠ 0`, `Q ∘ f` has finite meromorphic order everywhere and is nonzero on a codiscrete subset of `ℂ`.
- `ValueDistribution.meromorphic_polynomial_div_comp`, `ValueDistribution.isBigO_characteristic_polynomial_div_comp_sub`, and `ValueDistribution.isBigO_characteristic_polynomial_div_comp_sub_of_coprime`: Valiron--Mohon'ko rational characteristic theorem `T(r, (P ∘ f)/(Q ∘ f)) - max (deg P) (deg Q) * T(r, f) = O(1)` for nonzero coprime polynomials `P, Q`.

**Sources**: [Conway 1978](https://doi.org/10.1007/978-1-4612-6313-5), *Functions of One Complex Variable I*; [Remmert 1998](https://doi.org/10.1007/978-1-4757-2956-6), *Classical Topics in Complex Function Theory*; [Chiang & Feng 2008](https://doi.org/10.1007/s11139-007-9101-1), *On the Nevanlinna characteristic of f(z+eta) and difference equations in the complex plane*; [Chiang & Feng 2009](https://doi.org/10.1090/s0002-9947-09-04663-7), *On the growth of logarithmic differences, difference quotients and logarithmic derivatives of meromorphic functions*; [Yanagihara 1986](https://doi.org/10.1007/bf00276862), *Meromorphic solutions of some difference equations of nth order*


