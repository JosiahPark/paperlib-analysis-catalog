# Integral Operator

Area `PaperLib.Analysis.IntegralOperator` of DeepMind's PaperLib: 26 modules, 778 public theorems, 109 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CarlemanDiagonalization` | 13 | Boundedness and Spectral Diagonalization of the Finite Carleman Operator on $L^2(0, 1)$ |
| `CarlemanEigenfunction` | 34 | Katsevich–Tovbis Eigenfunctions: Complex Geometry and Euler Integral Representation |
| `CarlemanEigenfunctionAsymptotics` | 13 | Mehler–Dirichlet Representation and Large-Parameter Asymptotics of Carleman Eigenfunctions |
| `CompactKernel` | 47 | Atkinson–Fredholm Compact Integral Operators on `C(Ω, ℝ)` |
| `ContinuousKernel` | 46 | Continuous-Kernel Integral Operators, Drift-Integral Uniqueness, and Weak Operator Metrics |
| `ContractiveSchur` | 16 | Contractive Schur Tests and Endpoint Positive-Kernel Norms |
| `HarrisKernel` | 36 | Forward, Adjoint, and Iterated Kernel Calculus and Harris Positivity |
| `HarrisPerronFrobenius` | 25 | Harris's Perron–Frobenius Theorem for Uniformly Positive Iterated Kernels |
| `HilbertSchmidtAdjoint` | 14 | Hilbert–Schmidt Integral Operators on `L²` and Conjugate-Transpose Adjoints |
| `HilleTamarkinCompact` | 35 | Compactness of Hille–Tamarkin Integral Operators |
| `KernelCommutator` | 28 | Iterated Multiplication-Commutator Integral Kernels on `L²` |
| `MehlerFock` | 12 | Conical Legendre Functions and Mehler–Dirichlet Integrals |
| `MehlerFockTransform` | 16 | Mehler–Fock Inversion and Finite Carleman Eigenvalue Identity |
| `MehlerUnitEquiv` | 5 | Surjectivity and Unitary Equivalence of the Unit-Interval Mehler–Fock $u$-Transform |
| `MehlerUnitTransform` | 14 | Spectral Measure and Isometric Unit-Interval Mehler–Fock $u$-Transform |
| `MixedHilleTamarkin` | 55 | Off-Diagonal Mixed-Norm Hille–Tamarkin Integral Operators and Power Kernels |
| `MulSpectrum` | 39 | Essential Spectra of Multiplication Operators and Block-Diagonal Reductions |
| `Multiplier` | 43 | Multiplication Operators on `Lᵖ(μ)` Spaces and Two-Set Integral Equality |
| `RegularKernel` | 52 | Regular Integral Kernels, Hille–Tamarkin and Rank-One Operators, and Iterated Kernels |
| `SeparableKernel` | 27 | Separable-Kernel Integral Operators and $\sigma$-Finite Two-Set $L^p$ Uniqueness |
| `SkewSymmetricSpectral` | 16 | Spectral Decomposition and Optimal Approximation of Skew-Symmetric `L²` Integral Kernels |
| `StrongConvergence` | 15 | Strong Operator Convergence, Isometry Conjugation, and Lattice/Kernel Decay |
| `VolterraCompactness` | 14 | Compactness and Quasinilpotence of Volterra Integral Operators |
| `VolterraKernelSpace` | 141 | Volterra Kernel Banach Spaces and Trace Lemma |
| `VolterraLpBound` | 14 | Volterra Integral Operators on `L^p[0, ℓ]` |
| `WeightedSchur` | 8 | Weighted Off-Diagonal Schur's Test |

### Boundedness and Spectral Diagonalization of the Finite Carleman Operator on $L^2(0, 1)$

`PaperLib.Analysis.IntegralOperator.CarlemanDiagonalization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/IntegralOperator/CarlemanDiagonalization.lean) · 13 public theorems · 2 definitions · 652 lines

This module builds on `PaperLib.Analysis.IntegralOperator.MehlerUnitEquiv`, `PaperLib.Analysis.IntegralOperator.Multiplier`, and `PaperLib.Analysis.IntegralOperator.RegularKernel` to construct the bounded finite Carleman integral operator $$(K u)(x) = \int_0^1 \frac{u(y)}{x + y}\,dy, \qquad x \in (0, 1),$$ on $L^2(0, 1)$ and prove its exact unitary spectral diagonalization under standard Lean axioms:

1. **Weighted Schur $L^2$ regularity (`MeasureTheory.isRegularKernelLp_carlemanKernel`)**: using the power weight $w(x) = x^{-1/2}$ on $(0, 1)$, the integral estimate $\int_0^1 y^{-1/2} (x + y)^{-1}\,dy \le \pi x^{-1/2}$ and Schur's test on the weighted measure $x^{-1}\,dx$ establish Krasnosel'skii $L^2$ regularity of $(x, y) \mapsto (x + y)^{-1}$ on $(0, 1)$ with sharp constant $\pi$.
2. **Bounded Carleman operator (`MeasureTheory.carlemanCLM`)**: realizes $K$ as a continuous linear operator on $L^2(0, 1)$ acting a.e. by $\int_0^1 u(y) / (x + y)\,dy$ with operator norm $\|K\| \le \pi$.
3. **Unitary spectral diagonalization (`MeasureTheory.uTransformEquiv_carlemanCLM_apply`, `MeasureTheory.uTransformEquiv_carlemanCLM`)**: under `uTransformEquiv : L²(0, 1) ≃ₗᵢ[ℝ] L²((0, ∞), μ tanh(π μ) dμ)`, the Carleman operator intertwines with the bounded $L^\infty$ multiplication operator `Lp.mulOp carlemanSpectralSymbol` with strictly positive symbol $\mu \mapsto \pi / \cosh(\pi \mu)$. Consequently `carlemanCLM` is self-adjoint, positive (`ContinuousLinearMap.IsPositive`), injective, and nonzero.

**Main declarations**

- `MeasureTheory.isRegularKernelLp_carlemanKernel`
- `MeasureTheory.carlemanCLM`, `MeasureTheory.carlemanCLM_def`, `MeasureTheory.coeFn_carlemanCLM`, `MeasureTheory.norm_carlemanCLM_le`
- `MeasureTheory.carlemanSpectralSymbol`, `MeasureTheory.coeFn_carlemanSpectralSymbol`
- `MeasureTheory.uTransformEquiv_carlemanCLM_apply`, `MeasureTheory.coeFn_uTransformEquiv_carlemanCLM`, `MeasureTheory.uTransformEquiv_carlemanCLM`
- `MeasureTheory.isPositive_carlemanCLM`, `MeasureTheory.isSelfAdjoint_carlemanCLM`, `MeasureTheory.inner_carlemanCLM_nonneg`, `MeasureTheory.carlemanCLM_injective`, `MeasureTheory.carlemanCLM_ne_zero`

**Sources**: [Sakhnovich 1996](https://doi.org/10.1007/978-3-0348-8986-5), *Integral Equations with Difference Kernels on Finite Intervals*; [Partington 1989](https://doi.org/10.1017/cbo9780511623769), *An Introduction to Hankel Operators*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Rosenthal 1974](https://doi.org/10.2140/pjm.1974.52.539), *On an inversion theorem for the general Mehler-Fock transform pair*; [Estrada & Kanwal 1987](https://doi.org/10.1137/1029044), *The Carleman Type Singular Integral Equations*; [Srivastava 1998](https://doi.org/10.1093/qjmath/49.195.375), *A class of index transforms with Whittaker's function as the kernel*


### Katsevich–Tovbis Eigenfunctions: Complex Geometry and Euler Integral Representation

`PaperLib.Analysis.IntegralOperator.CarlemanEigenfunction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/IntegralOperator/CarlemanEigenfunction.lean) · 34 public theorems · 5 definitions · 925 lines

Develops the complex-analytic geometry of the auxiliary phase `α(z)` and amplitude `R(z)` on the open slit right half-plane `Ω = {z : ℂ | 0 < z.re ∧ z ∉ [0, 1]}`, together with Euler's integral representation and analytic continuation of the Katsevich–Tovbis eigenfunctions `u(z; μ)` associated with the finite Carleman integral operator `(K ψ)(x) = ∫_0^1 ψ(y) / (x + y) dy`.

**Main declarations**

- `Complex.slitRightHalfPlane`: the open slit right half-plane `Ω = {z : ℂ | 0 < z.re ∧ z ∉ [0, 1]}`, with openness, path-connectedness, and slit-plane membership lemmas.
- `Complex.carlemanPhase`, `Complex.carlemanAmp`: the phase `α(z) = i * log ((1 - i * (z^2 - 1)^(1/2)) / z)` and amplitude `R(z) = z ^ (-1/2) * (z^2 - 1) ^ (-1/4)`, with `cos (carlemanPhase z) = z⁻¹`, `sin (carlemanPhase z) = (z^2 - 1)^(1/2) / z`, real specializations for `x > 1`, the identity `carlemanAmp z = z⁻¹ * (sin (carlemanPhase z)) ^ (-1/2)`, the open-strip phase bound `0 < (carlemanPhase z).re < π / 2` (`Complex.re_carlemanPhase_mem_Ioo`), and the tighter sector bound `π / (2 * p) < (carlemanPhase ((I * y) ^ (1 / p))).re < π / 2` (`Complex.re_carlemanPhase_I_mul_cpow_mem_Ioo`).
- `Complex.carlemanEigenfun`: the Euler integral representation of `u(z; μ)` on `0 < z.re`, satisfying `carlemanEigenfun 1 μ = 1`, agreement with `z ^ (-1/2 + I * μ) * ₂F₁ (1/4 + I * μ / 2) (3/4 + I * μ / 2) 1 (1 - z^2)` on `‖1 - z^2‖ < 1`, holomorphicity on `{z : ℂ | 0 < z.re}`, continuity in `μ`, and conjugation symmetry `starRingEnd ℂ (carlemanEigenfun z μ) = carlemanEigenfun (starRingEnd ℂ z) (-μ)`.

**Sources**: [Sakhnovich 1996](https://doi.org/10.1007/978-3-0348-8986-5), *Integral Equations with Difference Kernels on Finite Intervals*; [Partington 1989](https://doi.org/10.1017/cbo9780511623769), *An Introduction to Hankel Operators*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Rosenthal 1974](https://doi.org/10.2140/pjm.1974.52.539), *On an inversion theorem for the general Mehler-Fock transform pair*; [Estrada & Kanwal 1987](https://doi.org/10.1137/1029044), *The Carleman Type Singular Integral Equations*; [Srivastava 1998](https://doi.org/10.1093/qjmath/49.195.375), *A class of index transforms with Whittaker's function as the kernel*


### Mehler–Dirichlet Representation and Large-Parameter Asymptotics of Carleman Eigenfunctions

`PaperLib.Analysis.IntegralOperator.CarlemanEigenfunctionAsymptotics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/IntegralOperator/CarlemanEigenfunctionAsymptotics.lean) · 13 public theorems · 3 definitions · 1,477 lines

Develops the Mehler–Dirichlet integral representation, Pfaff/Legendre hypergeometric equivalence, parameter symmetries, real-valuedness on `(0, ∞)`, and exact large-`μ` asymptotics on the open slit right half-plane `Ω = Complex.slitRightHalfPlane` for the Katsevich–Tovbis eigenfunctions `Complex.carlemanEigenfun` of the finite Carleman operator.

**Main declarations**

- `Complex.mehlerKernel`, `Complex.mehlerLegendre`: the Mehler–Dirichlet kernel and conical Legendre integral representation on `Complex.slitRightHalfPlane`, with evenness `Complex.mehlerLegendre_neg_param` and holomorphicity `Complex.differentiableOn_mehlerLegendre`.
- `Complex.mehlerLegendre_ofReal_eq_ordinaryHypergeometric`: on `1 < x < 3 / 2`, agreement of `mehlerLegendre (x : ℂ) μ` with `₂F₁(1/2 + I * μ, 1/2 - I * μ; 1; (1 - x⁻¹) / 2)`.
- `Complex.carlemanEigenfun_eq_ordinaryHypergeometric_inv_sub`: on `‖z - 1‖ < 1 / 3`, agreement of `carlemanEigenfun z μ` with `z⁻¹ * ₂F₁(1/2 + I * μ, 1/2 - I * μ; 1; (1 - z⁻¹) / 2)` via regular-singular ODE uniqueness at `z = 1`.
- `Complex.carlemanEigenfun_eq_inv_mul_mehlerLegendre`: for all `z ∈ slitRightHalfPlane` and `μ : ℝ`, `carlemanEigenfun z μ = z⁻¹ * mehlerLegendre z μ`.
- `Complex.carlemanEigenfun_neg_param`, `Complex.carlemanEigenfun_real_of_pos`: evenness in `μ` on `0 < z.re` and real-valuedness `(carlemanEigenfun (x : ℂ) μ).im = 0` for real `x > 0`.
- `Complex.integral_Ioi_exp_neg_mul_rpow_neg_half`: the complex half-integer Laplace integral `∫ u in Ioi 0, exp (-α * u) * u ^ (-1 / 2) = (π / α) ^ (1 / 2)` for `0 < α.re`.
- `Complex.tendsto_carlemanEigenfun_div_asymp`: for every `z ∈ slitRightHalfPlane`, `carlemanEigenfun z μ / (carlemanAmp z * exp (μ * carlemanPhase z) / √(2 * π * μ)) → 1` as `μ → +∞`.

**Sources**: [Sakhnovich 1996](https://doi.org/10.1007/978-3-0348-8986-5), *Integral Equations with Difference Kernels on Finite Intervals*; [Partington 1989](https://doi.org/10.1017/cbo9780511623769), *An Introduction to Hankel Operators*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Rosenthal 1974](https://doi.org/10.2140/pjm.1974.52.539), *On an inversion theorem for the general Mehler-Fock transform pair*; [Estrada & Kanwal 1987](https://doi.org/10.1137/1029044), *The Carleman Type Singular Integral Equations*; [Srivastava 1998](https://doi.org/10.1093/qjmath/49.195.375), *A class of index transforms with Whittaker's function as the kernel*


### Atkinson–Fredholm Compact Integral Operators on `C(Ω, ℝ)`

`PaperLib.Analysis.IntegralOperator.CompactKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/IntegralOperator/CompactKernel.lean) · 47 public theorems · 3 definitions · 957 lines

Flags: 1 formalization caveat

Develops the theory of compact linear integral operators on `C(Ω, ℝ)` induced by `L¹`-continuous kernels on a compact metric measure space `(Ω, μ)` (following Atkinson's framework for Fredholm integral equations and projection methods):

1. **`L¹`-continuous kernels and kernel norm**: `MeasureTheory.IsL1ContinuousKernel` requires slice integrability `∀ x, Integrable (w x) μ`, uniform boundedness of the `L¹`-row norms `∫ y, |w x y| ∂μ`, and vanishing of the uniform `L¹`-continuity modulus as `h → 0⁺`. On compact metric `Ω`, this is equivalent (`isL1ContinuousKernel_iff_forall_continuous`) to slice integrability together with pointwise `L¹`-continuity of `x ↦ w x`. The supremum kernel norm `MeasureTheory.l1ContinuousKernelNorm` is attained at some `x₀ : Ω` whenever `Ω` is nonempty.
2. **Compact integral operator on `C(Ω, ℝ)`**: `MeasureTheory.l1ContinuousKernelCLM` defines the bounded linear operator `(T u) x = ∫ y, w x y * u y ∂μ` on `C(Ω, ℝ)` with linearity in `w`, agreement with `IntegralEquation.fredholmIntegralCLM` for continuous kernels `w : C(Ω × Ω, ℝ)`, operator norm bound `‖T‖ ≤ l1ContinuousKernelNorm μ w`, and compactness (`isCompactOperator_l1ContinuousKernelCLM`) via Arzelà–Ascoli.
3. **Exact operator norm identity**: on a compact metric Borel space with `[IsFiniteMeasure μ]`, approximating the sign of `w x₀` in `L¹(μ)` by continuous functions bounded in `[-1, 1]` yields the exact identity `‖l1ContinuousKernelCLM μ w hw‖ = l1ContinuousKernelNorm μ w` (including the empty-space case) and attainment `∃ x₀, ‖T‖ = ∫ y, |w x₀ y| ∂μ` when `Ω` is nonempty.
4. **Lagrange-projected residual kernels**: composing `IntegralEquation.lagrangeProjectorCLM x L` with `l1ContinuousKernelCLM μ w hw` yields the kernel `fun z y ↦ ∑ j, L j z * w (x j) y`, so `W - P ∘L W` has exact operator norm `l1ContinuousKernelNorm μ (fun z y ↦ w z y - ∑ j, L j z * w (x j) y)`.
5. **Examples on `[0, 1]`**: explicit positive (`isL1ContinuousKernel_const_unitIcc`) and negative (`not_isL1ContinuousKernel_step_unitIcc`) examples on `Set.Icc (0 : ℝ) 1` equipped with Lebesgue measure.

**Main declarations**

- `MeasureTheory.IsL1ContinuousKernel`, `MeasureTheory.isL1ContinuousKernel_def`, `MeasureTheory.isL1ContinuousKernel_iff`, `MeasureTheory.IsL1ContinuousKernel.integrable`, `MeasureTheory.IsL1ContinuousKernel.bddAbove_integral_abs`, `MeasureTheory.IsL1ContinuousKernel.tendsto_modulus`, `MeasureTheory.isL1ContinuousKernel_iff_forall_continuous`, `MeasureTheory.IsL1ContinuousKernel.continuous_integral_abs`, `MeasureTheory.IsL1ContinuousKernel.congr`, `MeasureTheory.IsL1ContinuousKernel.zero`, `MeasureTheory.IsL1ContinuousKernel.neg`, `MeasureTheory.IsL1ContinuousKernel.add`, `MeasureTheory.IsL1ContinuousKernel.sub`, `MeasureTheory.IsL1ContinuousKernel.smul`, `MeasureTheory.IsL1ContinuousKernel.sum`, `MeasureTheory.IsL1ContinuousKernel.separable`, `MeasureTheory.IsL1ContinuousKernel.const_left`, `MeasureTheory.IsL1ContinuousKernel.const`, `MeasureTheory.IsL1ContinuousKernel.continuous`.
- `MeasureTheory.l1ContinuousKernelNorm`, `MeasureTheory.l1ContinuousKernelNorm_def`, `MeasureTheory.l1ContinuousKernelNorm_nonneg`, `MeasureTheory.l1ContinuousKernelNorm_zero`, `MeasureTheory.l1ContinuousKernelNorm_le_of_forall`, `MeasureTheory.IsL1ContinuousKernel.integral_abs_le`, `MeasureTheory.IsL1ContinuousKernel.exists_eq_integral_abs`.
- `MeasureTheory.IsL1ContinuousKernel.integrable_mul`, `MeasureTheory.IsL1ContinuousKernel.continuous_integral_mul`, `MeasureTheory.l1ContinuousKernelCLM`, `MeasureTheory.l1ContinuousKernelCLM_def`, `MeasureTheory.l1ContinuousKernelCLM_apply`, `MeasureTheory.l1ContinuousKernelCLM_zero`, `MeasureTheory.l1ContinuousKernelCLM_neg`, `MeasureTheory.l1ContinuousKernelCLM_add`, `MeasureTheory.l1ContinuousKernelCLM_sub`, `MeasureTheory.l1ContinuousKernelCLM_smul`, `MeasureTheory.l1ContinuousKernelCLM_sum`, `MeasureTheory.l1ContinuousKernelCLM_eq_fredholmIntegralCLM`, `MeasureTheory.norm_l1ContinuousKernelCLM_le`, `MeasureTheory.norm_l1ContinuousKernelCLM_apply_le`, `MeasureTheory.isCompactOperator_l1ContinuousKernelCLM`.
- `MeasureTheory.norm_l1ContinuousKernelCLM_eq`, `MeasureTheory.exists_norm_l1ContinuousKernelCLM_eq_integral_abs`.
- `MeasureTheory.IsL1ContinuousKernel.lagrangeProjector`, `MeasureTheory.IsL1ContinuousKernel.sub_lagrangeProjector`, `MeasureTheory.lagrangeProjectorCLM_comp_l1ContinuousKernelCLM`, `MeasureTheory.l1ContinuousKernelCLM_sub_lagrangeProjectorCLM_comp`, `MeasureTheory.norm_l1ContinuousKernelCLM_sub_lagrangeProjectorCLM_comp`.
- `MeasureTheory.isL1ContinuousKernel_const_unitIcc`, `MeasureTheory.not_isL1ContinuousKernel_step_unitIcc`.

**Sources**: [Kress 1999](https://doi.org/10.1007/978-1-4612-0559-3), *Linear Integral Equations*; [Atkinson 1997](https://doi.org/10.1017/cbo9780511626340), *The Numerical Solution of Integral Equations of the Second Kind*; [Krasnoselskii, Zabreiko, Pustylnik & Sbolevskii 1976](https://doi.org/10.1007/978-94-010-1542-4), *Integral operators in spaces of summable functions*; [Oinarov 2007](https://doi.org/10.1007/s11202-007-0091-4), *Boundedness and compactness of Volterra type integral operators*; [Ferreira & Menegatto 2009](https://doi.org/10.1007/s00020-009-1680-3), *Eigenvalues of Integral Operators Defined by Smooth Positive Definite Kernels*; [Mallet-Paret & Nussbaum 2010](https://doi.org/10.1007/s11784-010-0010-3), *Generalizing the Krein–Rutman theorem, measures of noncompactness and the fixed point index*


### Continuous-Kernel Integral Operators, Drift-Integral Uniqueness, and Weak Operator Metrics

`PaperLib.Analysis.IntegralOperator.ContinuousKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/IntegralOperator/ContinuousKernel.lean) · 46 public theorems · 10 definitions · 975 lines

Develops three functional-analytic results for bounded linear operators on `C(X, ℝ)`:

1. **Weighted continuous-kernel integral and drift operators**: for `ρ ∈ L¹(μ)` and `K : C(X × X, ℝ)` on a compact first-countable space `X`, `(T f) x = ∫ y, K (x, y) * f y * ρ y ∂μ` and `(L f) x = ∫ y, K (x, y) * (f x - f y) * ρ y ∂μ` define bounded operators on `C(X, ℝ)` with explicit norm and bilinear perturbation bounds.
2. **Atomless diagonal-minus-integral separation and `C(X, ℝ)`-integral uniqueness**: on a `T₁` space with `HasOuterApproxClosed`, outer-approximation spikes separate `a * f x` from an atomless integral (sharp by a Dirac counterexample on `ℝ`). Combined with Borel uniqueness, this characterizes equality of finite Borel measures, `L¹` densities, and weighted integral and drift operators under `[NullSingletonClass μ]`.
3. **Countable pointwise-dense weak operator metric on `C(X, ℝ) →L[ℝ] C(X, ℝ)`**: `weakEvalDist` equips `WeakEvalCLM fSeq zSeq` with a bounded pseudometric dominated by `min 1 ‖S - T‖` when `‖fSeq m‖ ≤ 1`, upgrading to a `MetricSpace` for a separating `WeakEvalBasis X` (existing on every nonempty compact metrizable space). Its topology equals the product topology of countable evaluation coordinates, yielding second-countability, Borel measurability iff coordinatewise measurability, and compact topological embedding transfer.

**Main declarations**

- `MeasureTheory.integrable_weightedContinuousKernel_mul`, `MeasureTheory.continuous_weightedContinuousKernel_integral`, `MeasureTheory.weightedContinuousKernelCLM`, `MeasureTheory.weightedContinuousKernelCLM_apply`, `MeasureTheory.norm_weightedContinuousKernelCLM_le`, `MeasureTheory.weightedContinuousKernelCLM_sub_kernel`, `MeasureTheory.weightedContinuousKernelCLM_sub_density`, `MeasureTheory.norm_weightedContinuousKernelCLM_sub_le`, `MeasureTheory.weightedKernelDriftCLM`, `MeasureTheory.weightedKernelDriftCLM_apply`, `MeasureTheory.weightedKernelDriftCLM_apply_eq_sub`, `MeasureTheory.weightedKernelDriftCLM_one`, `MeasureTheory.norm_weightedKernelDriftCLM_le`, `MeasureTheory.norm_weightedKernelDriftCLM_sub_le`.
- `MeasureTheory.eq_of_forall_continuousMap_sub_integral_eq`, `MeasureTheory.eq_of_forall_continuousMap_sub_integral_mul_eq`, `MeasureTheory.exists_dirac_diagonal_integral_collision`, `MeasureTheory.measure_eq_iff_forall_continuousMap_integral_eq`, `MeasureTheory.ae_eq_iff_forall_continuousMap_integral_mul_eq`, `MeasureTheory.weightedContinuousKernelCLM_eq_iff`, `MeasureTheory.weightedKernelDriftCLM_eq_iff_weightedContinuousKernelCLM_eq`, `MeasureTheory.weightedKernelDriftCLM_eq_iff`, `MeasureTheory.unitIccWeightedKernel_witness`.
- `ContinuousLinearMap.WeakEvalBasis`, `ContinuousLinearMap.WeakEvalBasis.exists_of_compact`, `ContinuousLinearMap.weakEvalDist`, `ContinuousLinearMap.weakEvalDist_def`, `ContinuousLinearMap.summable_weakEvalTerm_prod`, `ContinuousLinearMap.weakEvalDist_eq_tsum_prod`, `ContinuousLinearMap.weakEvalDist_nonneg`, `ContinuousLinearMap.weakEvalDist_le_one`, `ContinuousLinearMap.weakEvalDist_self`, `ContinuousLinearMap.weakEvalDist_comm`, `ContinuousLinearMap.weakEvalDist_triangle`, `ContinuousLinearMap.weakEvalTerm_le_weakEvalDist`, `ContinuousLinearMap.tendsto_weakEvalDist_zero_iff`, `ContinuousLinearMap.weakEvalDist_le_min_one_norm`, `ContinuousLinearMap.weakEvalDist_le_norm`, `ContinuousLinearMap.weakEvalDist_eq_zero_iff`, `ContinuousLinearMap.WeakEvalCLM`, `ContinuousLinearMap.WeakEvalCLM.equiv`, `ContinuousLinearMap.WeakEvalCLM.coordMap`, `ContinuousLinearMap.WeakEvalCLM.dist_eq`, `ContinuousLinearMap.WeakEvalCLM.metricSpaceOfDense`, `ContinuousLinearMap.WeakEvalCLM.topologicalSpace_eq_induced`, `ContinuousLinearMap.WeakEvalCLM.measurable_iff_coords`, `ContinuousLinearMap.WeakEvalCLM.continuous_mk`, `ContinuousLinearMap.WeakEvalCLM.lipschitzWith_one_mk`, `ContinuousLinearMap.WeakEvalCLM.isClosedEmbedding_mk_comp`, `ContinuousLinearMap.WeakEvalCLM.isEmbedding_mk_comp`, `ContinuousLinearMap.unitIccWeakEvalBasis_witness`.

**Sources**: [Kress 1999](https://doi.org/10.1007/978-1-4612-0559-3), *Linear Integral Equations*; [Atkinson 1997](https://doi.org/10.1017/cbo9780511626340), *The Numerical Solution of Integral Equations of the Second Kind*; [Krasnoselskii, Zabreiko, Pustylnik & Sbolevskii 1976](https://doi.org/10.1007/978-94-010-1542-4), *Integral operators in spaces of summable functions*; [Oinarov 2007](https://doi.org/10.1007/s11202-007-0091-4), *Boundedness and compactness of Volterra type integral operators*; [Ferreira & Menegatto 2009](https://doi.org/10.1007/s00020-009-1680-3), *Eigenvalues of Integral Operators Defined by Smooth Positive Definite Kernels*; [Mallet-Paret & Nussbaum 2010](https://doi.org/10.1007/s11784-010-0010-3), *Generalizing the Krein–Rutman theorem, measures of noncompactness and the fixed point index*


### Contractive Schur Tests and Endpoint Positive-Kernel Norms

`PaperLib.Analysis.IntegralOperator.ContractiveSchur` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/IntegralOperator/ContractiveSchur.lean) · 16 public theorems · 0 definitions · 898 lines

Establishes Sinnamon's contractive Schur test ($1 < q \le p < \infty$) for nonnegative integral kernels on $s$-finite measure spaces, exact endpoint operator-norm characterizations ($L^p \to L^1$ and $L^\infty \to L^q$), and concrete positive and hypothesis-sharpness witnesses:

1. **Sinnamon's contractive Schur test** (`1 < q ≤ p < ∞`): if $0 < u < \infty$ $\nu$-a.e. obeys $(\int_\alpha K(x, y) (\int_\beta K(x, z) u(z)\,d\nu(z))^{q - 1} d\mu(x))^{1 / (p - 1)} \le C_2 u(y)$ $\nu$-a.e., then $\|T_K g\|_{L^q(\mu)} \le C_2^{(p - 1)/q} \|u\|_{L^p(\nu)}^{(p - q)/q} \|g\|_{L^p(\nu)}$ (dropping $\|u\|_{L^p(\nu)}$ when $p = q$), with real Bochner counterparts.
2. **Endpoint positive-kernel norms**: Tonelli's theorem and $L^p$–$L^{p'}$ duality on $\sigma$-finite $\nu$ give $\|T_K\|_{L^p \to L^1} = \|y \mapsto \int_\alpha K(x, y)\,d\mu(x) \|_{L^{p'}(\nu)}$, while testing $g \equiv 1$ gives $\|T_K\|_{L^\infty \to L^q} = \|x \mapsto \int_\beta K(x, y)\,d\nu(y)\|_{L^q(\mu)}$.
3. **Witnesses**: a positive witness on $(\mathbb{R}, dx)$ at $(p, q) = (3, 2)$ with $u(y) = (1 + y^2)^{-1} \in L^3(\mathbb{R})$, and a unit-tile sharpness counterexample on $((0, \infty), dx) \times (\mathbb{N}, \mathrm{count})$ showing $\|u\|_{L^\infty(\nu)} \le 1$ cannot replace $u \in L^p(\nu)$ when $1 < q < p < \infty$.

**Main declarations**

- `MeasureTheory.lintegral_rpow_lintegral_mul_le_contractive_diag`, `MeasureTheory.lintegral_rpow_lintegral_mul_le_contractive`, `MeasureTheory.eLpNorm_lintegral_mul_le_contractive`, `MeasureTheory.eLpNorm_lintegral_mul_le_contractive_diag`, `MeasureTheory.memLp_lintegral_mul_contractive`: extended-real Sinnamon Schur tests.
- `MeasureTheory.ae_integrable_integral_mul_contractive`, `MeasureTheory.eLpNorm_integral_mul_le_contractive`, `MeasureTheory.memLp_integral_mul_contractive`: real-valued Bochner counterparts.
- `MeasureTheory.eLpNorm_lintegral_mul_one_le`, `MeasureTheory.col_eLpNorm_le_of_forall_lintegral_mul_one_le`, `MeasureTheory.iSup_eLpNorm_lintegral_mul_one_eq`, `MeasureTheory.eLpNorm_lintegral_mul_top_le`, `MeasureTheory.row_eLpNorm_le_of_lintegral_mul_top_le`, `MeasureTheory.iSup_eLpNorm_lintegral_mul_top_eq`: endpoint positive-kernel operator norms.
- `MeasureTheory.contractiveSchur_indicator_unitIcc_witness`, `MeasureTheory.not_contractiveSchur_of_bounded_weight_witness`: positive and sharpness witnesses.

**Sources**: [Halmos 1982](https://doi.org/10.1007/978-1-4684-9330-6), *A Hilbert Space Problem Book*; [Conway 1985](https://doi.org/10.1007/978-1-4757-3828-5), *A Course in Functional Analysis*; [Krasnoselskii, Zabreiko, Pustylnik & Sbolevskii 1976](https://doi.org/10.1007/978-94-010-1542-4), *Integral operators in spaces of summable functions*; [Stepanov 1992](https://doi.org/10.1112/jlms/s2-45.2.232), *Weighted Inequalities for a Class of Volterra Convolution Operators*; [Oinarov 2007](https://doi.org/10.1007/s11202-007-0091-4), *Boundedness and compactness of Volterra type integral operators*; [Ferreira & Menegatto 2009](https://doi.org/10.1007/s00020-009-1680-3), *Eigenvalues of Integral Operators Defined by Smooth Positive Definite Kernels*


### Forward, Adjoint, and Iterated Kernel Calculus and Harris Positivity

`PaperLib.Analysis.IntegralOperator.HarrisKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/IntegralOperator/HarrisKernel.lean) · 36 public theorems · 3 definitions · 410 lines

Develops the pointwise forward and adjoint integral operators `MeasureTheory.kernelOp` and `MeasureTheory.kernelAdjointOp`, the iterated-kernel calculus for bounded nonnegative measurable kernels on finite-measure spaces (measurability, uniform bounds, monotonicity, Fubini duality, operator-power representations, Chapman–Kolmogorov composition, and reversal symmetry), and Harris's uniform iterated positivity predicate `MeasureTheory.IsHarrisKernel`.

**Main declarations**

- `MeasureTheory.kernelOp`, `MeasureTheory.kernelOp_def`, `MeasureTheory.kernelOp_apply`, `MeasureTheory.kernelAdjointOp`, `MeasureTheory.kernelAdjointOp_def`, `MeasureTheory.kernelAdjointOp_apply`, `MeasureTheory.kernelAdjointOp_eq_kernelOp_flip`, `MeasureTheory.kernelOp_zero`, `MeasureTheory.kernelAdjointOp_zero`, `MeasureTheory.kernelOp_const_mul`, `MeasureTheory.kernelAdjointOp_const_mul`, `MeasureTheory.kernelOp_add`, `MeasureTheory.kernelOp_sub`, `MeasureTheory.kernelOp_nonneg`, `MeasureTheory.kernelOp_mono`, `MeasureTheory.kernelAdjointOp_add`, `MeasureTheory.kernelAdjointOp_sub`, `MeasureTheory.kernelAdjointOp_nonneg`, `MeasureTheory.kernelAdjointOp_mono`.
- `MeasureTheory.measurable_iteratedKernel`, `MeasureTheory.iteratedKernel_nonneg`, `MeasureTheory.iteratedKernel_le`, `MeasureTheory.iteratedKernel_mono`, `MeasureTheory.integral_mul_kernelOp`, `MeasureTheory.kernelOp_iterate_succ`, `MeasureTheory.kernelOp_iterate_iteratedKernel`, `MeasureTheory.iteratedKernel_add`, `MeasureTheory.iteratedKernel_succ_right`, `MeasureTheory.iteratedKernel_flip`, `MeasureTheory.kernelAdjointOp_iterate_succ`.
- `MeasureTheory.IsHarrisKernel`, `MeasureTheory.isHarrisKernel_iff`, `MeasureTheory.IsHarrisKernel.measurable`, `MeasureTheory.IsHarrisKernel.nonneg`, `MeasureTheory.IsHarrisKernel.bdd`, `MeasureTheory.IsHarrisKernel.exists_pos_iteratedKernel`, `MeasureTheory.IsHarrisKernel.flip`, `MeasureTheory.IsHarrisKernel.mono`, `MeasureTheory.isHarrisKernel_of_pos_bdd`.

**Sources**: [Harris 1963](https://doi.org/10.1007/978-3-642-51866-9), *The Theory of Branching Processes*; [Meyn & Tweedie 1993](https://doi.org/10.1007/978-1-4471-3267-7), *Markov Chains and Stochastic Stability*; [Meyn, Tweedie & Glynn 2009](https://doi.org/10.1017/cbo9780511626630), *Markov Chains and Stochastic Stability*; [Hairer, Mattingly & Scheutzow 2009](https://doi.org/10.1007/s00440-009-0250-6), *Asymptotic coupling and a general form of Harris’ theorem with applications to stochastic delay equations*; [Bansaye, Cloez, Gabriel & Marguet 2022](https://doi.org/10.1112/jlms.12639), *A non-conservative Harris ergodic theorem*; [Eberle, Guillin & Zimmer 2018](https://doi.org/10.1090/tran/7576), *Quantitative Harris-type theorems for diffusions and McKean–Vlasov processes*; [Mallet-Paret & Nussbaum 2010](https://doi.org/10.1007/s11784-010-0010-3), *Generalizing the Krein–Rutman theorem, measures of noncompactness and the fixed point index*


### Harris's Perron–Frobenius Theorem for Uniformly Positive Iterated Kernels

`PaperLib.Analysis.IntegralOperator.HarrisPerronFrobenius` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/IntegralOperator/HarrisPerronFrobenius.lean) · 25 public theorems · 2 definitions · 1,346 lines

Establishes Harris's Theorem 10.1 (1963, *The Theory of Branching Processes*, Chapter III, pp. 67–68) for bounded nonnegative measurable integral kernels `m : T → T → ℝ` on a finite-measure space `(T, μ)` with `0 < μ Set.univ` whose `(k₀ + 1)`-th iterate `iteratedKernel μ m k₀` is uniformly bounded above and below by positive constants `0 < aMin ≤ aMax` (`MeasureTheory.IsHarrisKernel`).

**Main declarations**

- `kernelOp_ratio_contraction`.
- `harris_perron_frobenius`, `harris_perron_frobenius_ae_unique_right`, `harris_perron_frobenius_ae_unique_left`, `harrisEigenvalue`, `harrisEigenvalue_def`, `harrisEigenvalue_pos`, `harrisEigenvalue_eq_of_right_eigenfunction`, `harrisEigenvalue_eq_of_left_eigenfunction`, `harrisEigenvalue_flip`, `harrisEigenvalue_mono`, `harrisEigenvalue_mono_of_le`, `harrisEigenvalue_strictMono`.
- `continuous_eigenfunction_of_continuous_iteratedKernel`, `continuous_adjoint_eigenfunction_of_continuous_iteratedKernel`.
- `isRegularKernelLp_of_bdd`, `isRegularKernelLp_two_of_bdd`, `norm_regularKernelCLM_le_of_bdd`, `regularKernelCLM_toLp_eigenfunction`, `gelfandRadius_regularKernelCLM_eq`, `regularKernelCLM_two_harris_spectral`.
- `isHarrisKernel_const_one_unitIcc`, `harrisEigenvalue_const_one_unitIcc`, `gelfandRadius_regularKernelCLM_const_one_unitIcc`, `not_isHarrisKernel_zero`, `not_isHarrisKernel_zero_unitIcc`.

**Sources**: [Harris 1963](https://doi.org/10.1007/978-3-642-51866-9), *The Theory of Branching Processes*; [Meyn & Tweedie 1993](https://doi.org/10.1007/978-1-4471-3267-7), *Markov Chains and Stochastic Stability*; [Meyn, Tweedie & Glynn 2009](https://doi.org/10.1017/cbo9780511626630), *Markov Chains and Stochastic Stability*; [Hairer, Mattingly & Scheutzow 2009](https://doi.org/10.1007/s00440-009-0250-6), *Asymptotic coupling and a general form of Harris’ theorem with applications to stochastic delay equations*; [Bansaye, Cloez, Gabriel & Marguet 2022](https://doi.org/10.1112/jlms.12639), *A non-conservative Harris ergodic theorem*; [Eberle, Guillin & Zimmer 2018](https://doi.org/10.1090/tran/7576), *Quantitative Harris-type theorems for diffusions and McKean–Vlasov processes*; [Mallet-Paret & Nussbaum 2010](https://doi.org/10.1007/s11784-010-0010-3), *Generalizing the Krein–Rutman theorem, measures of noncompactness and the fixed point index*


### Hilbert–Schmidt Integral Operators on `L²` and Conjugate-Transpose Adjoints

`PaperLib.Analysis.IntegralOperator.HilbertSchmidtAdjoint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/IntegralOperator/HilbertSchmidtAdjoint.lean) · 14 public theorems · 2 definitions · 397 lines

Constructs the canonical linear isometric equivalence `MeasureTheory.lpTwoEquivOfReal` between `Lp 𝕜 2 μ` and `Lp 𝕜 (ENNReal.ofReal 2) μ`, transports Hille–Tamarkin integral operators to bounded Hilbert–Schmidt operators `MeasureTheory.hilleTamarkinTwoCLM` between `L²` Hilbert spaces, establishes compactness, the Hilbert–Schmidt operator-norm bound, and the conjugate-transpose adjoint formula `(hilleTamarkinTwoCLM K hK).adjoint = hilleTamarkinTwoCLM K* _`, and exhibits a concrete non-self-adjoint rank-one indicator kernel on `L²(ℝ)` attaining unit norm.

**Main declarations**

- `MeasureTheory.lpTwoEquivOfReal`, `MeasureTheory.coeFn_lpTwoEquivOfReal`, `MeasureTheory.coeFn_lpTwoEquivOfReal_symm`: linear isometric equivalence between `Lp 𝕜 2 μ` and `Lp 𝕜 (ENNReal.ofReal 2) μ` preserving almost-everywhere representatives.
- `MeasureTheory.hilleTamarkinTwoCLM`, `MeasureTheory.hilleTamarkinTwoCLM_def`, `MeasureTheory.coeFn_hilleTamarkinTwoCLM`, `MeasureTheory.hilleTamarkinTwoCLM_eq_iff`, `MeasureTheory.hilleTamarkinTwoCLM_congr_ae`, `MeasureTheory.hilleTamarkinTwoCLM_eq_regularKernelCLM`, `MeasureTheory.isCompactOperator_hilleTamarkinTwoCLM`: `L²` Hilbert–Schmidt integral operator, almost-everywhere integral action, congruence, `regularKernelCLM` compatibility, and compactness.
- `MeasureTheory.norm_hilleTamarkinTwoCLM_le`, `MeasureTheory.norm_hilleTamarkinTwoCLM_sq_le`: Hilbert–Schmidt operator-norm bounds `‖T_K‖ ≤ ‖K‖_{L²}` and `‖T_K‖² ≤ ∫ ‖K‖²`.
- `MeasureTheory.memLp_conj_swap`, `MeasureTheory.adjoint_hilleTamarkinTwoCLM`, `MeasureTheory.isSelfAdjoint_hilleTamarkinTwoCLM_of_ae`: square-integrability of the conjugate-transpose kernel, Hilbert-space adjoint identification, and Hermitian self-adjointness.
- `MeasureTheory.exists_hilleTamarkinTwoCLM_adjoint_ne_and_norm_eq_one`: concrete asymmetric indicator kernel on `(ℝ, volume)` whose Hilbert–Schmidt operator is nonzero, non-self-adjoint, and has exact operator norm `1`.

**Sources**: [Simon 2010](https://doi.org/10.1090/surv/120), *Trace Ideals and Their Applications*; [Kress 1999](https://doi.org/10.1007/978-1-4612-0559-3), *Linear Integral Equations*; [Conway 1985](https://doi.org/10.1007/978-1-4757-3828-5), *A Course in Functional Analysis*; [Birman & Solomyak 2003](https://doi.org/10.1007/s00020-003-1157-8), *Double Operator Integrals in a Hilbert Space*; [Ferreira & Menegatto 2009](https://doi.org/10.1007/s00020-009-1680-3), *Eigenvalues of Integral Operators Defined by Smooth Positive Definite Kernels*; [Reade 1983](https://doi.org/10.1137/0514012), *Eigenvalues of Positive Definite Kernels*


### Compactness of Hille–Tamarkin Integral Operators

`PaperLib.Analysis.IntegralOperator.HilleTamarkinCompact` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/IntegralOperator/HilleTamarkinCompact.lean) · 35 public theorems · 1 definitions · 1,450 lines

Establishes norm-density of finite linear combinations of separable rectangle-indicator kernels and compactness of Hille–Tamarkin integral operators `MeasureTheory.hilleTamarkinCLM` (and `MeasureTheory.regularKernelCLM`) on `Lᵖ` (`1 < p < ∞`) over `σ`-finite measure spaces, together with the `L²` Hilbert–Schmidt equivalence, Hermitian self-adjointness, and nontrivial positive and negative witnesses on `(ℝ, volume)`.

**Main declarations**

- `IsHilleTamarkinKernel.congr_ae`, `IsHilleTamarkinKernel.zero`, `IsHilleTamarkinKernel.neg`, `IsHilleTamarkinKernel.smul`, `IsHilleTamarkinKernel.add`, `IsHilleTamarkinKernel.sub`, `IsHilleTamarkinKernel.sum`, `isHilleTamarkinKernel_mul`, `isHilleTamarkinKernel_indicator_prod`.
- `hilleTamarkinCLM_congr_ae`, `hilleTamarkinCLM_zero`, `hilleTamarkinCLM_neg`, `hilleTamarkinCLM_smul`, `hilleTamarkinCLM_add`, `hilleTamarkinCLM_sub`, `hilleTamarkinCLM_sum`, `norm_hilleTamarkinCLM_sub_le`, `hilleTamarkinCLM_mul`.
- `isCompactOperator_rankOneKernelCLM`, `exists_sum_rect_hilleTamarkin_lt`, `isCompactOperator_hilleTamarkinCLM`, `regularKernelCLM_eq_hilleTamarkinCLM`, `isCompactOperator_regularKernelCLM_of_isHilleTamarkinKernel`, `isCompactOperator_regularKernelCLM_of_toReal`.
- `isHilleTamarkinKernel_two_iff_memLp`, `isRegularKernelLp_two_of_memLp`, `isCompactOperator_regularKernelCLM_two`, `isSelfAdjoint_regularKernelCLM_two_ae`, `isSelfAdjoint_regularKernelCLM_two`.
- `isCompactOperator_hilleTamarkinCLM_indicator_unitIcc`, `isCompactOperator_regularKernelCLM_indicator_unitIcc`, `isSelfAdjoint_regularKernelCLM_indicator_unitIcc`, `regularKernelCLM_indicator_unitIcc_ne_zero`, `not_isCompactOperator_id_lp_two_volume`, `not_exists_hilleTamarkinKernel_eq_id_volume`.

**Sources**: [Krasnoselskii, Zabreiko, Pustylnik & Sbolevskii 1976](https://doi.org/10.1007/978-94-010-1542-4), *Integral operators in spaces of summable functions*; [Simon 2010](https://doi.org/10.1090/surv/120), *Trace Ideals and Their Applications*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Oinarov 2007](https://doi.org/10.1007/s11202-007-0091-4), *Boundedness and compactness of Volterra type integral operators*; [Stepanov 1992](https://doi.org/10.1112/jlms/s2-45.2.232), *Weighted Inequalities for a Class of Volterra Convolution Operators*; [Reade 1983](https://doi.org/10.1137/0514012), *Eigenvalues of Positive Definite Kernels*


### Iterated Multiplication-Commutator Integral Kernels on `L²`

`PaperLib.Analysis.IntegralOperator.KernelCommutator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/IntegralOperator/KernelCommutator.lean) · 28 public theorems · 1 definitions · 675 lines

Theory of iterated multiplication-commutator kernels `K_k(x, y) = (f(y) - f(x))^k K(x, y)` associated to a real multiplication operator `M_f` and a scalar integral operator `T_K` on `Lp ℂ 2 μ`, together with metric/Lipschitz Schur commutator bounds and radial convolution kernels on Euclidean space `ℝ^d`.

**Main declarations**

- `MeasureTheory.mulCommKernel`, `MeasureTheory.mulCommKernel_def`, `MeasureTheory.mulCommKernel_zero`, `MeasureTheory.mulCommKernel_zero_eq`, `MeasureTheory.mulCommKernel_one`, `MeasureTheory.mulCommKernel_succ`, `MeasureTheory.mulCommKernel_zero_kernel`, `MeasureTheory.mulCommKernel_add_order`, `MeasureTheory.mulCommKernel_add`, `MeasureTheory.mulCommKernel_smul`, `MeasureTheory.mulCommKernel_neg_fn`, `MeasureTheory.enorm_mulCommKernel`, `MeasureTheory.aestronglyMeasurable_mulCommKernel`: iterated commutator kernels `((f y - f x : ℝ) : ℂ) ^ k * K x y`, algebraic identities, and product-measure strong measurability.
- `MeasureTheory.norm_scalarKernelCLM_two_le`, `MeasureTheory.inner_scalarKernelCLM_mulRealLp_sub`, `MeasureTheory.inner_scalarKernelCLM_mulRealLp_sub_zero`, `MeasureTheory.scalarKernelCLM_comp_mulRealLp_sub`, `MeasureTheory.scalarKernelCLM_comp_mulRealLp_sub_zero`: sharp `L²` Schur bound `√(A B)` and quadratic-form and operator commutator identities `[T_{K_k}, M_f] = T_{K_{k+1}}`.
- `MeasureTheory.ae_lintegral_enorm_mulCommKernel_row_le`, `MeasureTheory.ae_lintegral_enorm_mulCommKernel_col_le`, `MeasureTheory.norm_scalarKernelCLM_mulCommKernel_le`, `MeasureTheory.norm_scalarKernelCLM_mulCommKernel_le_of_lipschitzWith`: metric/Lipschitz Schur bounds `‖T_{K_k}‖ ≤ L^k √(A_k B_k)` under moment Schur bounds on `K`.
- `MeasureTheory.aestronglyMeasurable_sub_kernel`, `MeasureTheory.lintegral_enorm_sub_kernel_moment_row`, `MeasureTheory.lintegral_enorm_sub_kernel_moment_col`, `MeasureTheory.radialConvolution_moment_schur`, `MeasureTheory.norm_scalarKernelCLM_radialConvolution_mulComm_le`, `MeasureTheory.integrable_japaneseBracket_rpow_moment`, `MeasureTheory.norm_scalarKernelCLM_japaneseBracket_mulComm_le`: product measurability, translation-invariant moment Schur bounds for radial convolution kernels `K(x, y) = J(x - y)` on `EuclideanSpace ℝ (Fin d)`, and concrete Japanese-bracket witnesses `J(z) = (1 + ‖z‖^2)^{-a/2}`.

**Sources**: [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Simon 2010](https://doi.org/10.1090/surv/120), *Trace Ideals and Their Applications*; [Bhatia 1997](https://doi.org/10.1007/978-1-4612-0653-8), *Matrix Analysis*; [de Pagter, Witvliet & Sukochev 2002](https://doi.org/10.1006/jfan.2001.3898), *Double Operator Integrals*; [Birman & Solomyak 2003](https://doi.org/10.1007/s00020-003-1157-8), *Double Operator Integrals in a Hilbert Space*; [Potapov & Sukochev 2010](https://doi.org/10.1051/mmnp/20105414), *Double Operator Integrals and Submajorization*


### Conical Legendre Functions and Mehler–Dirichlet Integrals

`PaperLib.Analysis.IntegralOperator.MehlerFock` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/IntegralOperator/MehlerFock.lean) · 12 public theorems · 4 definitions · 1,288 lines

This module develops the real and complex analytic foundations of conical Legendre functions and Mehler–Dirichlet integrals:

1. **Conical Legendre functions** $P_{-1/2 + i\mu}(\cosh t)$ (`Real.conicalLegendre`): defined via the nonsingular Mehler–Dirichlet trigonometric integral on $(0, \pi/2)$, establishing parity, uniform bound $|P_{-1/2 + i\mu}(\cosh t)| \le 1$, logarithmic decay bound in $\sinh(t/2)$, joint continuity on $\mathbb{R} \times \mathbb{R}$, and the hyperbolic Mehler–Dirichlet representation on $(0, t)$.
2. **Second Mehler–Dirichlet and hyperbolic-sum integrals**: proved via Cauchy's rectangle theorem on the strip $0 < \mathrm{Im}\, z \le \pi$ for $e^{i\mu z} / (\sqrt{\sinh((z - r)/2)}\sqrt{\sinh((z + r)/2)})$, evaluating both $\int_r^\infty \sin(\mu s) (\cosh s - \cosh r)^{-1/2}\,ds$ and $\int_0^\infty \cos(\mu s) (\cosh s + \cosh r)^{-1/2}\,ds$ for $r \ge 0$, $\mu \in \mathbb{R}$.

**Main declarations**

- `Real.conicalLegendre`, `Real.conicalLegendre_def`, `Real.conicalLegendre_zero_right`, `Real.conicalLegendre_zero_left`, `Real.conicalLegendre_neg_left`, `Real.conicalLegendre_neg_right`, `Real.abs_conicalLegendre_le_one`, `Real.abs_conicalLegendre_le_log_div`, `Real.continuous_conicalLegendre`, `Real.conicalLegendre_eq_integral_Ioo`, `Real.conicalLegendre_zero_zero`
- `Real.integral_Ioi_cos_div_sqrt_cosh_add`, `Real.integral_Ioi_sin_div_sqrt_cosh_sub`

**Sources**: [Sakhnovich 1996](https://doi.org/10.1007/978-3-0348-8986-5), *Integral Equations with Difference Kernels on Finite Intervals*; [Gohberg & Krein 2004](https://doi.org/10.1090/mmono/024), *Theory and Applications of Volterra Operators in Hilbert Space*; [Partington 1989](https://doi.org/10.1017/cbo9780511623769), *An Introduction to Hankel Operators*; [Rosenthal 1974](https://doi.org/10.2140/pjm.1974.52.539), *On an inversion theorem for the general Mehler-Fock transform pair*; [González & Negrín 2019](https://doi.org/10.1215/17358787-2019-0002), *Abelian theorems for distributional Kontorovich–Lebedev and Mehler–Fock transforms of general order*; [Prasad, Verma & Mandal 2018](https://doi.org/10.1080/10652469.2017.1420067), *The convolution for zero-order Mehler–Fock transform and pseudo-differential operator*; [Srivastava 1998](https://doi.org/10.1093/qjmath/49.195.375), *A class of index transforms with Whittaker's function as the kernel*


### Mehler–Fock Inversion and Finite Carleman Eigenvalue Identity

`PaperLib.Analysis.IntegralOperator.MehlerFockTransform` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/IntegralOperator/MehlerFockTransform.lean) · 16 public theorems · 3 definitions · 1,391 lines

Flags: 1 formalization caveat

This module builds on `PaperLib.Analysis.IntegralOperator.MehlerFock` to establish the unit-interval Carleman eigenvalue identity and the hyperbolic Mehler–Fock transform inversion and Plancherel theorems under standard Lean axioms:

1. **Finite Carleman unit-interval eigenfunctions** (`Real.carlemanUnitEigenfun`): defined on $x \in (0, 1]$ by $u(x; \mu) = x^{-1} P_{-1/2 + i\mu}(x^{-1}) = x^{-1} P_{-1/2 + i\mu}(\cosh(\mathrm{arcosh}(x^{-1})))$, satisfying the logarithmic bound $|u(x; \mu)| \le \sqrt{2} x^{-1} \log(1 + \sinh(\tfrac{1}{2}\mathrm{arcosh}(x^{-1}))) / \sinh(\tfrac{1}{2}\mathrm{arcosh}(x^{-1}))$ (hence $u(\cdot; \mu) \in L^p(0, 1)$ for every $1 \le p < 2$, though $u(\cdot; \mu) \notin L^2(0, 1)$) and the exact eigenvalue identity $\int_0^1 u(y; \mu) (x + y)^{-1}\,dy = (\pi / \cosh(\pi \mu)) u(x; \mu)$.
2. **Hyperbolic Abel factorization, Mehler–Fock inversion, and Plancherel** (`Real.abelTransform`, `Real.mehlerTransform`): for $g \in C_c^\infty((0, \infty))$, the Mehler–Fock transform equals the Fourier cosine transform of the hyperbolic Abel transform, yielding pointwise inversion $g(r) = \int_0^\infty \widehat{g}(\mu) P_{-1/2 + i\mu}(\cosh r) \mu \tanh(\pi \mu)\,d\mu$ and the Plancherel identity $\int_0^\infty g(t)^2 \sinh t\,dt = \int_0^\infty \widehat{g}(\mu)^2 \mu \tanh(\pi \mu)\,d\mu$.

**Main declarations**

- `Real.carlemanUnitEigenfun`, `Real.carlemanUnitEigenfun_def`, `Real.carlemanUnitEigenfun_one`, `Real.carlemanUnitEigenfun_neg_right`, `Real.abs_carlemanUnitEigenfun_le_inv`, `Real.abs_carlemanUnitEigenfun_le_log`, `Real.continuousOn_carlemanUnitEigenfun`, `Real.integral_Ioo_carlemanUnitEigenfun_div_add`, `Real.integral_Ioo_carlemanUnitEigenfun_one_zero`
- `Real.abelTransform`, `Real.abelTransform_def`, `Real.abelTransform_neg`, `Real.mehlerTransform`, `Real.mehlerTransform_def`, `Real.mehlerTransform_neg`, `Real.mehlerTransform_eq_fourierCos_abelTransform`, `Real.mehlerTransform_inversion`, `Real.integral_sq_mul_sinh_eq_mehler`, `Real.integrableOn_sq_mehlerTransform_mul_tanh`

**Sources**: [Sakhnovich 1996](https://doi.org/10.1007/978-3-0348-8986-5), *Integral Equations with Difference Kernels on Finite Intervals*; [Gohberg & Krein 2004](https://doi.org/10.1090/mmono/024), *Theory and Applications of Volterra Operators in Hilbert Space*; [Partington 1989](https://doi.org/10.1017/cbo9780511623769), *An Introduction to Hankel Operators*; [Rosenthal 1974](https://doi.org/10.2140/pjm.1974.52.539), *On an inversion theorem for the general Mehler-Fock transform pair*; [González & Negrín 2019](https://doi.org/10.1215/17358787-2019-0002), *Abelian theorems for distributional Kontorovich–Lebedev and Mehler–Fock transforms of general order*; [Prasad, Verma & Mandal 2018](https://doi.org/10.1080/10652469.2017.1420067), *The convolution for zero-order Mehler–Fock transform and pseudo-differential operator*; [Srivastava 1998](https://doi.org/10.1093/qjmath/49.195.375), *A class of index transforms with Whittaker's function as the kernel*


### Surjectivity and Unitary Equivalence of the Unit-Interval Mehler–Fock $u$-Transform

`PaperLib.Analysis.IntegralOperator.MehlerUnitEquiv` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/IntegralOperator/MehlerUnitEquiv.lean) · 5 public theorems · 1 definitions · 1,324 lines

This module builds on `PaperLib.Analysis.IntegralOperator.MehlerUnitTransform` to prove the surjectivity of `MeasureTheory.uTransformIsometry` and package the unitary Mehler–Fock $u$-transform equivalence on $L^2(0, 1)$ under standard Lean axioms:

1. **Hyperbolic Euler Beta identity**: for $0 \le r < s$, $\int_r^s \sinh t / (\sqrt{\cosh t - \cosh r}\,\sqrt{\cosh s - \cosh t})\,dt = \pi$.
2. **Dual Abel–Mehler preimage construction**: for every smooth compactly supported spectral profile $\psi \in C_c^\infty((0, \infty))$, the hyperbolic Abel inverse of the Fourier cosine transform $\Psi(s) = 2 \int_0^\infty \psi(\mu) \cos(\mu s)\,d\mu$ pushes forward to a function $f_\psi \in L^2(0, 1)$ satisfying `uTransformIsometry (toLp fψ) =ᵐ[mehlerMeasure] ψ`.
3. **Unitary equivalence and resolvent kernel transform** (`MeasureTheory.uTransformEquiv`, `MeasureTheory.uTransformEquiv_toLp_ae_eq`, `MeasureTheory.uTransformFun_one_div_add`): testing orthogonality against $C_c^\infty((0, \infty))$ proves that the closed range of `uTransformIsometry` has trivial orthogonal complement, yielding `uTransformEquiv : Lp ℝ 2 (volume.restrict (Ioo 0 1)) ≃ₗᵢ[ℝ] Lp ℝ 2 mehlerMeasure`, together with the explicit transform of $y \mapsto (x + y)^{-1}$ for $x \in (0, 1)$.

**Main declarations**

- `MeasureTheory.uTransformEquiv`, `MeasureTheory.norm_uTransformEquiv`, `MeasureTheory.inner_uTransformEquiv`, `MeasureTheory.uTransformEquiv_toLp_ae_eq`
- `MeasureTheory.uTransformFun_one_div_add`, `MeasureTheory.uTransformEquiv_one_div_add_ae_eq`

**Sources**: [Sakhnovich 1996](https://doi.org/10.1007/978-3-0348-8986-5), *Integral Equations with Difference Kernels on Finite Intervals*; [Gohberg & Krein 2004](https://doi.org/10.1090/mmono/024), *Theory and Applications of Volterra Operators in Hilbert Space*; [Partington 1989](https://doi.org/10.1017/cbo9780511623769), *An Introduction to Hankel Operators*; [Rosenthal 1974](https://doi.org/10.2140/pjm.1974.52.539), *On an inversion theorem for the general Mehler-Fock transform pair*; [González & Negrín 2019](https://doi.org/10.1215/17358787-2019-0002), *Abelian theorems for distributional Kontorovich–Lebedev and Mehler–Fock transforms of general order*; [Prasad, Verma & Mandal 2018](https://doi.org/10.1080/10652469.2017.1420067), *The convolution for zero-order Mehler–Fock transform and pseudo-differential operator*; [Srivastava 1998](https://doi.org/10.1093/qjmath/49.195.375), *A class of index transforms with Whittaker's function as the kernel*


### Spectral Measure and Isometric Unit-Interval Mehler–Fock $u$-Transform

`PaperLib.Analysis.IntegralOperator.MehlerUnitTransform` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/IntegralOperator/MehlerUnitTransform.lean) · 14 public theorems · 6 definitions · 756 lines

This module builds on `PaperLib.Analysis.IntegralOperator.MehlerFockTransform` to establish the spectral Plancherel measure and the isometric extension of the unit-interval Mehler–Fock $u$-transform on $L^2(0, 1)$ under standard Lean axioms:

1. **$L^1(0, 1)$ integrability of unit-interval Carleman eigenfunctions** (`Real.integrableOn_carlemanUnitEigenfun`): although $u(x; \mu) = x^{-1} P_{-1/2 + i\mu}(x^{-1})$ has an $x^{-1} \log(x^{-1})$ singularity at $0$ and therefore fails to belong to $L^2(0, 1)$, it belongs to $L^1(0, 1)$ for every $\mu \in \mathbb{R}$.
2. **Spectral measure and isometric $u$-transform extension** (`MeasureTheory.mehlerWeight`, `MeasureTheory.mehlerMeasure`, `MeasureTheory.uTransformFun`, `MeasureTheory.uTransformIsometry`, `MeasureTheory.uTransformIsometry_toLp_ae_eq_of_bdd`): the Plancherel density $\mu \tanh(\pi \mu)\,d\mu$ on $(0, \infty)$ defines a $\sigma$-finite locally finite measure `mehlerMeasure`, and $(U f)(\mu) = \int_0^1 f(x) u(x; \mu)\,dx$ extends by Plancherel and test-function density from $C_c^\infty((0, 1))$ to a linear isometry `uTransformIsometry : Lp ℝ 2 (volume.restrict (Ioo 0 1)) →ₗᵢ[ℝ] Lp ℝ 2 mehlerMeasure` agreeing almost everywhere with `uTransformFun f` for every bounded measurable $f$ on $(0, 1)$.

**Main declarations**

- `Real.bijOn_inv_cosh`, `Real.exp_half_div_four_le_sinh_half`, `Real.integrableOn_carlemanUnitEigenfun`
- `MeasureTheory.mehlerWeight`, `MeasureTheory.mehlerWeight_def`, `MeasureTheory.mehlerWeight_zero`, `MeasureTheory.mehlerMeasure`, `MeasureTheory.mehlerMeasure_def`
- `MeasureTheory.uTransformFun`, `MeasureTheory.uTransformFun_def`, `MeasureTheory.uTransformFun_zero`, `MeasureTheory.denseRange_ambientToLp_restrict`, `MeasureTheory.exists_Icc_subset_Ioo_of_tsupport_subset`
- `MeasureTheory.uTransformIsometry`, `MeasureTheory.uTransformIsometry_toLp_ae_eq_of_bdd`

**Sources**: [Sakhnovich 1996](https://doi.org/10.1007/978-3-0348-8986-5), *Integral Equations with Difference Kernels on Finite Intervals*; [Gohberg & Krein 2004](https://doi.org/10.1090/mmono/024), *Theory and Applications of Volterra Operators in Hilbert Space*; [Partington 1989](https://doi.org/10.1017/cbo9780511623769), *An Introduction to Hankel Operators*; [Rosenthal 1974](https://doi.org/10.2140/pjm.1974.52.539), *On an inversion theorem for the general Mehler-Fock transform pair*; [González & Negrín 2019](https://doi.org/10.1215/17358787-2019-0002), *Abelian theorems for distributional Kontorovich–Lebedev and Mehler–Fock transforms of general order*; [Prasad, Verma & Mandal 2018](https://doi.org/10.1080/10652469.2017.1420067), *The convolution for zero-order Mehler–Fock transform and pseudo-differential operator*; [Srivastava 1998](https://doi.org/10.1093/qjmath/49.195.375), *A class of index transforms with Whittaker's function as the kernel*


### Off-Diagonal Mixed-Norm Hille–Tamarkin Integral Operators and Power Kernels

`PaperLib.Analysis.IntegralOperator.MixedHilleTamarkin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/IntegralOperator/MixedHilleTamarkin.lean) · 55 public theorems · 2 definitions · 1,300 lines

Theory of off-diagonal $(p_1, q_1, p_2)$ Hille–Tamarkin integral kernels and operators mapping $L^{p_1}(\nu; \mathbb{K})$ into $L^{p_2}(\mu; \mathbb{K})$ for Hölder conjugate exponents $1 < p_1, q_1 < \infty$ ($1 / p_1 + 1 / q_1 = 1$) and arbitrary target exponent $1 \le p_2 < \infty$ (including the contracting regime $p_2 < p_1$), together with one-dimensional Japanese-bracket and shifted power-decay integral identities on $(\mathbb{R}, \mathrm{volume})$, mixed-norm boundedness and everywhere fiberwise integrability for polynomially weighted power kernels, and concrete positive and critical-exponent sharpness witnesses on $L^4(\mathbb{R}) \to L^2(\mathbb{R})$.

**Main declarations**

- `IsMixedHilleTamarkinKernel`, `isMixedHilleTamarkinKernel_iff`, `IsMixedHilleTamarkinKernel.holderConjugate`, `IsMixedHilleTamarkinKernel.one_le_target`, `IsMixedHilleTamarkinKernel.aestronglyMeasurable`, `IsMixedHilleTamarkinKernel.lintegral_lt_top`, `IsMixedHilleTamarkinKernel.fact_one_le_ofReal_source`, `IsMixedHilleTamarkinKernel.fact_one_le_ofReal_target`, `isMixedHilleTamarkinKernel_self_iff`, `isMixedHilleTamarkinKernel_of_integrable_rpow`, `lintegral_mixedHilleTamarkin_le_of_ae_norm_le`, `rpow_lintegral_mixedHilleTamarkin_le_of_ae_norm_le`, `IsMixedHilleTamarkinKernel.mono`.
- `IsMixedHilleTamarkinKernel.congr_ae`, `IsMixedHilleTamarkinKernel.zero`, `IsMixedHilleTamarkinKernel.neg`, `IsMixedHilleTamarkinKernel.smul`, `IsMixedHilleTamarkinKernel.add`, `IsMixedHilleTamarkinKernel.sub`, `IsMixedHilleTamarkinKernel.sum`, `rpow_lintegral_mixedHilleTamarkin_mul_eq`, `toReal_rpow_lintegral_mixedHilleTamarkin_mul_eq`, `isMixedHilleTamarkinKernel_mul`.
- `eLpNorm_lintegral_mul_le_mixedHilleTamarkin`, `ae_integrable_mixedHilleTamarkin_mul`, `eLpNorm_integral_mul_le_mixedHilleTamarkin`, `memLp_integral_mul_mixedHilleTamarkin`, `mixedHilleTamarkinCLM`, `coeFn_mixedHilleTamarkinCLM`, `mixedHilleTamarkinCLM_eq_iff`, `norm_mixedHilleTamarkinCLM_le`, `mixedHilleTamarkinCLM_congr_ae`, `mixedHilleTamarkinCLM_zero`, `mixedHilleTamarkinCLM_neg`, `mixedHilleTamarkinCLM_smul`, `mixedHilleTamarkinCLM_add`, `mixedHilleTamarkinCLM_sub`, `mixedHilleTamarkinCLM_sum`, `norm_mixedHilleTamarkinCLM_sub_le`, `mixedHilleTamarkinCLM_mul_apply`, `mixedHilleTamarkinCLM_self_eq_hilleTamarkinCLM`.
- `integrable_one_add_abs_rpow_iff`, `integral_one_add_abs_rpow`, `integrable_one_add_abs_add_abs_rpow_iff`, `integral_one_add_abs_add_abs_rpow`, `isMixedHilleTamarkinKernel_weighted_power_of_bound`, `isMixedHilleTamarkinKernel_mul_weighted_power_of_bound`, `integrable_power_kernel_mul_of_le`.
- `isMixedHilleTamarkinKernel_one_add_abs_add_abs_rpow_iff`, `isMixedHilleTamarkinKernel_inv_sq_four_two`, `memLp_four_inv_sqrt_one_add_abs`, `not_memLp_two_inv_sqrt_one_add_abs`, `mixedHilleTamarkinCLM_inv_sq_four_two_apply_ne_zero`, `mixedHilleTamarkinCLM_inv_sq_four_two_ne_zero`, `memLp_row_critical_four_two`, `not_isMixedHilleTamarkinKernel_critical_four_two`, `not_memLp_two_integral_critical_mul_indicator`.

**Sources**: [Krasnoselskii, Zabreiko, Pustylnik & Sbolevskii 1976](https://doi.org/10.1007/978-94-010-1542-4), *Integral operators in spaces of summable functions*; [Simon 2010](https://doi.org/10.1090/surv/120), *Trace Ideals and Their Applications*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Oinarov 2007](https://doi.org/10.1007/s11202-007-0091-4), *Boundedness and compactness of Volterra type integral operators*; [Stepanov 1992](https://doi.org/10.1112/jlms/s2-45.2.232), *Weighted Inequalities for a Class of Volterra Convolution Operators*; [Reade 1983](https://doi.org/10.1137/0514012), *Eigenvalues of Positive Definite Kernels*


### Essential Spectra of Multiplication Operators and Block-Diagonal Reductions

`PaperLib.Analysis.IntegralOperator.MulSpectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/IntegralOperator/MulSpectrum.lean) · 39 public theorems · 3 definitions · 1,252 lines

This module develops four connected components of Fredholm and essential spectral theory for bounded operators, orthogonal reducing decompositions, and $L^\infty$ multiplication operators:

1. **Separated approximate-eigenvector obstruction to Fredholmness**: `ContinuousLinearMap.not_isFredholm_of_exists_separated_tendsto` and `ContinuousLinearMap.mem_essentialSpectrum_of_exists_separated_tendsto` establish via Atkinson's theorem and precompactness of compact operators on bounded sets that any bounded, uniformly separated sequence along which $T$ (or $T - \mu I$) tends to $0$ prevents Fredholmness and forces $\mu \in \sigma_{\mathrm{ess}}(T)$.
2. **Block-diagonal, conjugation, and reducing-subspace spectral decomposition**: `ContinuousLinearMap.isFredholm_blockOp_diag_iff`, `ContinuousLinearMap.essentialSpectrum_blockOp_diag`, `ContinuousLinearMap.spectrum_blockOp_diag`, conjugation invariance under continuous linear equivalences and linear isometry equivalences (`ContinuousLinearMap.isFredholm_conj_continuousLinearEquiv_iff`, `ContinuousLinearMap.isFredholm_conj_linearIsometryEquiv_iff`), and reducing-subspace splittings (`ContinuousLinearMap.isFredholm_iff_restrict_of_isReducing`, `ContinuousLinearMap.essentialSpectrum_eq_union_restrict_of_isReducing`, `ContinuousLinearMap.spectrum_eq_union_restrict_of_isReducing`, `IsSelfAdjoint.restrict_of_forall_mem`, `IsSelfAdjoint.isReducing_of_forall_mem`).
3. **Essential image and essential spectrum of bounded multiplication operators**: `MeasureTheory.Lp.essentialImage` (with `_def` and `mem_essentialImage_iff`), closedness (`isClosed_essentialImage`), range-closure characterizations (`essentialImage_subset_closure_range`, `essentialImage_eq_closure_image_of_continuousOn`, `essentialImage_eq_closure_range_of_ae_eq`, `essentialImage_eq_closure_range`), exact spectrum identification (`spectrum_mulOp_eq_essentialImage`), general essential-spectrum inclusion (`essentialSpectrum_mulOp_subset_essentialImage`), and full essential-spectrum equality for continuous symbols on atomless open-positive $\sigma$-finite Hausdorff spaces (`essentialImage_subset_essentialSpectrum_mulOp_of_continuousOn`, `essentialSpectrum_mulOp_eq_essentialImage_of_continuousOn`, `essentialImage_subset_essentialSpectrum_mulOp_of_ae_eq`, `essentialSpectrum_mulOp_eq_essentialImage_of_ae_eq`, `essentialImage_subset_essentialSpectrum_mulOp`, `essentialSpectrum_mulOp_eq_essentialImage`).
4. **Concrete positive and sharpness witnesses**: continuous multiplication on $(0, 1)$, piecewise-constant multiplication `Lp.unitIccIndicatorLinfty` on $(\mathbb{R}, \mathrm{volume})$, a block-diagonal and reducing-subspace separation witness on `WithLp 2 (ℝ × Lp ℝ 2 volume)`, and sharpness witnesses showing that `[NullSingletonClass μ]` cannot be dropped (`Measure.dirac 0` and `Measure.count` on `Unit`).

**Main declarations**

- `ContinuousLinearMap.not_isFredholm_of_exists_separated_tendsto`, `ContinuousLinearMap.mem_essentialSpectrum_of_exists_separated_tendsto`
- `ContinuousLinearMap.isFredholm_blockOp_diag_iff`, `ContinuousLinearMap.essentialSpectrum_blockOp_diag`, `ContinuousLinearMap.spectrum_blockOp_diag`, `ContinuousLinearMap.isFredholm_conj_continuousLinearEquiv_iff`, `ContinuousLinearMap.isFredholm_conj_linearIsometryEquiv_iff`, `ContinuousLinearMap.isFredholm_iff_restrict_of_isReducing`, `ContinuousLinearMap.essentialSpectrum_eq_union_restrict_of_isReducing`, `ContinuousLinearMap.spectrum_eq_union_restrict_of_isReducing`, `IsSelfAdjoint.restrict_of_forall_mem`, `IsSelfAdjoint.isReducing_of_forall_mem`
- `MeasureTheory.Lp.essentialImage`, `MeasureTheory.Lp.essentialImage_def`, `MeasureTheory.Lp.mem_essentialImage_iff`, `MeasureTheory.Lp.isClosed_essentialImage`, `MeasureTheory.Lp.mem_essentialImage_iff_of_ae_eq`, `MeasureTheory.Lp.essentialImage_subset_closure_range_of_ae_eq`, `MeasureTheory.Lp.essentialImage_subset_closure_range`, `MeasureTheory.Lp.essentialImage_eq_closure_image_of_continuousOn`, `MeasureTheory.Lp.essentialImage_eq_closure_range_of_ae_eq`, `MeasureTheory.Lp.essentialImage_eq_closure_range`, `MeasureTheory.Lp.spectrum_mulOp_subset_essentialImage`, `MeasureTheory.Lp.spectrum_mulOp_eq_essentialImage`, `MeasureTheory.Lp.essentialSpectrum_mulOp_subset_essentialImage`, `MeasureTheory.Lp.essentialImage_subset_essentialSpectrum_mulOp_of_continuousOn`, `MeasureTheory.Lp.essentialSpectrum_mulOp_eq_essentialImage_of_continuousOn`, `MeasureTheory.Lp.essentialImage_subset_essentialSpectrum_mulOp_of_ae_eq`, `MeasureTheory.Lp.essentialSpectrum_mulOp_eq_essentialImage_of_ae_eq`, `MeasureTheory.Lp.essentialImage_subset_essentialSpectrum_mulOp`, `MeasureTheory.Lp.essentialSpectrum_mulOp_eq_essentialImage`
- `MeasureTheory.Lp.iooMeasure`, `MeasureTheory.Lp.iooMeasure_def`, `MeasureTheory.Lp.iooValLinfty`, `MeasureTheory.Lp.iooValLinfty_def`, `MeasureTheory.Lp.essentialSpectrum_mulOp_iooValLinfty`, `MeasureTheory.Lp.spectrum_mulOp_iooValLinfty`, `MeasureTheory.Lp.essentialSpectrum_mulOp_unitIccIndicatorLinfty`, `MeasureTheory.Lp.spectrum_mulOp_unitIccIndicatorLinfty`, `ContinuousLinearMap.blockOp_reducing_spectral_witness`, `MeasureTheory.Lp.exists_essentialSpectrum_mulOp_ne_essentialImage_unit_count`, `MeasureTheory.Lp.essentialSpectrum_mulOp_one_dirac_ne`

**Sources**: [Aiena 2004](https://doi.org/10.1007/1-4020-2525-4), *Fredholm and Local Spectral Theory, with Applications to Multipliers*; [Conway 1985](https://doi.org/10.1007/978-1-4757-3828-5), *A Course in Functional Analysis*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Stepanov 1992](https://doi.org/10.1112/jlms/s2-45.2.232), *Weighted Inequalities for a Class of Volterra Convolution Operators*; [Oinarov 2007](https://doi.org/10.1007/s11202-007-0091-4), *Boundedness and compactness of Volterra type integral operators*; [Mallet-Paret & Nussbaum 2010](https://doi.org/10.1007/s11784-010-0010-3), *Generalizing the Krein–Rutman theorem, measures of noncompactness and the fixed point index*


### Multiplication Operators on `Lᵖ(μ)` Spaces and Two-Set Integral Equality

`PaperLib.Analysis.IntegralOperator.Multiplier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/IntegralOperator/Multiplier.lean) · 43 public theorems · 3 definitions · 631 lines

An essentially bounded symbol `a : Lp 𝕜 ∞ μ` over a nontrivially normed field `𝕜` acts on `Lp E p μ` (`1 ≤ p ≤ ∞`) by pointwise scalar multiplication via Mathlib's Hölder bilinear map `ContinuousLinearMap.holderL`. This file develops the general `Lᵖ` multiplication operator API, its exact operator norm and automatic `L∞` boundedness converse on sigma-finite measure spaces with nontrivial target, and a general two-set `Lᵖ` integral equality characterization valid for all exponents `0 ≤ p ≤ ∞`.

**Main declarations**

- `MeasureTheory.Lp.coeFn_aeval_lpInfty`: polynomial functional calculus `Polynomial.aeval a F` in `Lp 𝕜 ∞ μ` acts pointwise almost everywhere as `t ↦ Polynomial.eval (a t) F`.
- `MeasureTheory.Lp.mulOp`: the bounded `𝕜`-linear multiplication operator on `Lp E p μ` (`1 ≤ p ≤ ∞`) induced by a symbol `a : Lp 𝕜 ∞ μ`.
- `MeasureTheory.Lp.mulOp_def`, `MeasureTheory.Lp.coeFn_mulOp`, `MeasureTheory.Lp.mulOp_apply_eq_smul`, `MeasureTheory.Lp.mulOp_eq_iff`: definitional and evaluation API for `Lp.mulOp`.
- `MeasureTheory.Lp.norm_mulOp_apply_le`, `MeasureTheory.Lp.norm_mulOp_le`, `MeasureTheory.Lp.mulOp_zero`, `MeasureTheory.Lp.mulOp_add`, `MeasureTheory.Lp.mulOp_sub`, `MeasureTheory.Lp.mulOp_neg`, `MeasureTheory.Lp.mulOp_smul`, `MeasureTheory.Lp.mulOp_one`, `MeasureTheory.Lp.mulOp_mul`, `MeasureTheory.Lp.mulOp_comp_mulOp`, `MeasureTheory.Lp.mulOp_pow`, `MeasureTheory.Lp.mulOp_algebraMap`, `MeasureTheory.Lp.commute_mulOp`: norm bounds and algebraic properties of `Lp.mulOp`.
- `MeasureTheory.Lp.mulOpAlgHom`, `MeasureTheory.Lp.mulOpAlgHom_apply`, `MeasureTheory.Lp.aeval_mulOp`, `MeasureTheory.Lp.coeFn_aeval_mulOp`, `MeasureTheory.Lp.coeFn_aeval_mulOp_self`: the unital `𝕜`-algebra homomorphism from `Lp 𝕜 ∞ μ` into `Lp E p μ →L[𝕜] Lp E p μ` and polynomial functional calculus.
- `MeasureTheory.eLpNorm_le_ofReal_opNorm_of_ae_eq_smul`, `MeasureTheory.memLp_top_of_ae_eq_smul`, `MeasureTheory.eq_mulOp_of_ae_eq_smul`, `MeasureTheory.norm_eq_eLpNorm_top_of_ae_eq_smul`, `MeasureTheory.eq_zero_iff_ae_eq_zero_of_ae_eq_smul`, `MeasureTheory.memLp_top_of_ae_eq_mul`, `MeasureTheory.eq_mulOp_of_ae_eq_mul`: automatic `L∞` boundedness converse for bounded operators acting as pointwise scalar multiplication on `Lp E p μ` for all `1 ≤ p ≤ ∞` on a sigma-finite measure space with nontrivial `E`.
- `MeasureTheory.Lp.norm_mulOp`, `MeasureTheory.Lp.mulOp_eq_zero_iff`, `MeasureTheory.Lp.mulOp_injective`, `MeasureTheory.Lp.mulOp_eq_mulOp_iff`: exact operator norm `‖mulOp a‖ = ‖a‖` and injectivity for all `1 ≤ p ≤ ∞` on `[SigmaFinite μ] [Nontrivial E]`.
- `MeasureTheory.integrableOn_of_forall_lp_mul`, `MeasureTheory.forall_lp_setIntegral_eq_iff`: integrability extraction and two-set `Lᵖ(μ)` integral equality characterization for all `0 ≤ p ≤ ∞`.
- `MeasureTheory.Lp.unitIccIndicatorLinfty`, `MeasureTheory.Lp.norm_mulOp_unitIccIndicatorLinfty`, `MeasureTheory.Lp.mulOp_unitIccIndicatorLinfty_ne_zero`, `MeasureTheory.not_memLp_top_id_volume`, `MeasureTheory.not_exists_clm_ae_eq_id_mul_volume`: concrete positive and negative witnesses on `(ℝ, volume)`.

**Sources**: [Aiena 2004](https://doi.org/10.1007/1-4020-2525-4), *Fredholm and Local Spectral Theory, with Applications to Multipliers*; [Conway 1985](https://doi.org/10.1007/978-1-4757-3828-5), *A Course in Functional Analysis*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Stepanov 1992](https://doi.org/10.1112/jlms/s2-45.2.232), *Weighted Inequalities for a Class of Volterra Convolution Operators*; [Oinarov 2007](https://doi.org/10.1007/s11202-007-0091-4), *Boundedness and compactness of Volterra type integral operators*; [Mallet-Paret & Nussbaum 2010](https://doi.org/10.1007/s11784-010-0010-3), *Generalizing the Krein–Rutman theorem, measures of noncompactness and the fixed point index*


### Regular Integral Kernels, Hille–Tamarkin and Rank-One Operators, and Iterated Kernels

`PaperLib.Analysis.IntegralOperator.RegularKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/IntegralOperator/RegularKernel.lean) · 52 public theorems · 9 definitions · 987 lines

Unified $L^p$ theory of scalar-valued integral operators over $\mathbb{K} \in \{\mathbb{R}, \mathbb{C}\}$ (`[RCLike 𝕜]`) on $s$-finite measure spaces, built on `TauCeti` (`TauCeti.MeasureTheory.Integral.SchurTest` and `TauCeti.MeasureTheory.Function.Lp.Operator.Integral.Basic`). Covers scalar Schur/Folland operators with `essSup` bridges, Hille–Tamarkin mixed-norm operators, rank-one separable operators, iterated Bochner kernels, Krasnosel'skii regular kernels, permanence under iteration, the Fubini power identity $(A^{m+1} u)(t) = \int_\Omega K_m(t, s) u(s)\,d\mu(s)$, and nontrivial witnesses on $(\mathbb{R}, \mathrm{volume})$.

**Main declarations**

- `ae_lintegral_enorm_le_of_essSup_le`, `ae_lintegral_enorm_le_of_essSup_integral_norm_le`, `ae_integrable_scalarKernel_mul`, `scalarKernelCLM`, `coeFn_scalarKernelCLM`, `scalarKernelCLM_eq_iff`, `norm_scalarKernelCLM_le`, `norm_scalarKernelCLM_le_max`.
- `IsHilleTamarkinKernel`, `isHilleTamarkinKernel_iff`, `isHilleTamarkinKernel_of_integrable_rpow`, `eLpNorm_lintegral_mul_le_hilleTamarkin`, `ae_integrable_hilleTamarkin_mul`, `hilleTamarkinCLM`, `coeFn_hilleTamarkinCLM`, `hilleTamarkinCLM_eq_iff`, `norm_hilleTamarkinCLM_le`.
- `integrable_rankOne_mul`, `ae_integrable_rankOne_mul`, `rankOneKernelCLM`, `rankOneKernelCLM_apply`, `coeFn_rankOneKernelCLM`, `norm_rankOneKernelCLM_le`.
- `iteratedKernel`, `iteratedKernel_zero`, `iteratedKernel_succ`, `iteratedKernel_zero_kernel`, `enorm_iteratedKernel_succ_le`, `iteratedKernel_indicator_right`, `iteratedKernel_mul`.
- `IsRegularKernelLp`, `isRegularKernelLp_iff`, `isRegularKernelLp_of_schur`, `isRegularKernelLp_of_hilleTamarkin`, `isRegularKernelLp_of_mul`, `IsRegularKernelLp.indicator_right`, `isRegularKernelLp_indicator_right`, `isRegularKernelLp_of_continuousOn_compact`, `IsRegularKernelLp.ae_integrable_mul`, `regularKernelCLM`, `coeFn_regularKernelCLM`, `regularKernelCLM_eq_iff`, `norm_regularKernelCLM_le`, `IsRegularKernelLp.aestronglyMeasurable_iteratedKernel`, `IsRegularKernelLp.enorm_iteratedKernel_le`, `IsRegularKernelLp.eLpNorm_lintegral_iteratedKernel_le`, `IsRegularKernelLp.isRegularKernelLp_iteratedKernel`, `IsRegularKernelLp.ae_integrable_iteratedKernel_mul`, `IsRegularKernelLp.coeFn_pow_succ_ae_eq_iteratedKernel`.
- `isRegularKernelLp_indicator_unitIcc`, `isHilleTamarkinKernel_indicator_unitIcc`, `not_isRegularKernelLp_const_one`, `not_isHilleTamarkinKernel_const_one`.

**Sources**: [Krasnoselskii, Zabreiko, Pustylnik & Sbolevskii 1976](https://doi.org/10.1007/978-94-010-1542-4), *Integral operators in spaces of summable functions*; [Simon 2010](https://doi.org/10.1090/surv/120), *Trace Ideals and Their Applications*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Oinarov 2007](https://doi.org/10.1007/s11202-007-0091-4), *Boundedness and compactness of Volterra type integral operators*; [Stepanov 1992](https://doi.org/10.1112/jlms/s2-45.2.232), *Weighted Inequalities for a Class of Volterra Convolution Operators*; [Reade 1983](https://doi.org/10.1137/0514012), *Eigenvalues of Positive Definite Kernels*


### Separable-Kernel Integral Operators and $\sigma$-Finite Two-Set $L^p$ Uniqueness

`PaperLib.Analysis.IntegralOperator.SeparableKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/IntegralOperator/SeparableKernel.lean) · 27 public theorems · 7 definitions · 910 lines

This module develops finite-rank separable integral operators on $L^p$ spaces across all Hölder conjugate exponents $1 \le p, q \le \infty$ together with $\sigma$-finite two-set $L^p$–$L^q$ uniqueness and separability tools:

1. **$\sigma$-finite two-set $L^p$–$L^q$ integral equality and product/separability helpers**: Hölder integrability on restricted sets (`integrableOn_mul_of_memLp`, `integrableOn_mul_of_memLp'`), characterization of $\int_{G_1} f x\,d\mu = \int_{G_2} g x\,d\mu$ for all $x \in L^p(\mu; \mathbb{R})$ on $\sigma$-finite spaces across all $1 \le p, q \le \infty$ including $p = \infty$ (`forall_lp_setIntegral_eq_iff_of_sigmaFinite`, `forall_lp_setIntegral_eq_zero_iff_of_sigmaFinite`), Fubini slice equivalence for a.e. strongly measurable product kernels (`ae_eq_prod_iff_ae_ae`), and countable-dense reduction for continuous finite-coordinate families (`ae_forall_of_forall_ae_of_fin_coords`).
2. **Continuous $L^p$ restriction norm bound and finite-rank separable integral operators**: the contractive norm bound `norm_LpToLpRestrictCLM_le` for `MeasureTheory.LpToLpRestrictCLM` onto $L^p(\mu|_G)$, finite-rank separable integral operators `separableKernelCLM` and domain-restricted separable operators `restrictedSeparableKernelCLM` with sum/integral representations and operator-norm bounds, Fubini composition (`coeFn_restrictedSeparableKernelCLM_comp`), recursive iterated coefficients `iteratedSepCoeff`, power representation (`coeFn_restrictedSeparableKernelCLM_pow_succ`), and polynomial functional calculus (`coeFn_aeval_restrictedSeparableKernelCLM`, `coeFn_aeval_sum_monomial_restrictedSeparableKernelCLM`).
3. **Concrete positive and negative witnesses on $(\mathbb{R}, \mathrm{volume})$**: an explicit rank-2 idempotent separable integral operator on $[0, 1]$ satisfying $A^2 = A \neq 0$ (`rankTwoProjectionUnitIcc_idempotent`, `rankTwoProjectionUnitIcc_ne_zero`), and a sharp counterexample showing that `forall_lp_setIntegral_eq_iff_of_sigmaFinite` fails without `[SigmaFinite μ]` (`not_forall_lp_setIntegral_eq_iff_top_measure`).

**Main declarations**

- `MeasureTheory.integrableOn_mul_of_memLp`, `MeasureTheory.integrableOn_mul_of_memLp'`: Hölder integrability on a restricted set $G$.
- `MeasureTheory.forall_lp_setIntegral_eq_iff_of_sigmaFinite`, `MeasureTheory.forall_lp_setIntegral_eq_zero_iff_of_sigmaFinite`: two-set and one-set $L^p$–$L^q$ integral equality characterizations on $\sigma$-finite spaces.
- `MeasureTheory.ae_eq_prod_iff_ae_ae`: product a.e. equality iff $\mu$-a.e. slice $\nu$-a.e. equality for a.e. strongly measurable maps.
- `MeasureTheory.ae_forall_of_forall_ae_of_fin_coords`: swapping $\forall x \in \iota$ inside $\forall^{\mathrm{a.e.}} t$ for continuous functions of finite coordinates $\Phi \colon \iota \to \mathbb{R}^M$.
- `MeasureTheory.norm_LpToLpRestrictCLM_le`: contractive operator-norm bound `‖LpToLpRestrictCLM α E 𝕜 μ p G‖ ≤ 1`.
- `MeasureTheory.separableKernelCLM`, `MeasureTheory.separableKernelCLM_def`, `MeasureTheory.coeFn_separableKernelCLM_sum`, `MeasureTheory.coeFn_separableKernelCLM`, `MeasureTheory.norm_separableKernelCLM_le`: finite-rank separable integral operators $L^p(\nu; \mathbb{K}) \to L^p(\mu; \mathbb{K})$.
- `MeasureTheory.restrictedSeparableKernelCLM`, `MeasureTheory.restrictedSeparableKernelCLM_def`, `MeasureTheory.coeFn_restrictedSeparableKernelCLM_sum`, `MeasureTheory.coeFn_restrictedSeparableKernelCLM`, `MeasureTheory.norm_restrictedSeparableKernelCLM_le`, `MeasureTheory.coeFn_restrictedSeparableKernelCLM_comp`, `MeasureTheory.iteratedSepCoeff`, `MeasureTheory.iteratedSepCoeff_zero`, `MeasureTheory.iteratedSepCoeff_succ`, `MeasureTheory.coeFn_restrictedSeparableKernelCLM_pow_succ`, `MeasureTheory.coeFn_aeval_restrictedSeparableKernelCLM`, `MeasureTheory.coeFn_aeval_sum_monomial_restrictedSeparableKernelCLM`: domain-restricted separable integral operators, composition, powers, and polynomial calculus.
- `MeasureTheory.rankTwoProjectionUnitIcc`, `MeasureTheory.rankTwoProjectionUnitIcc_idempotent`, `MeasureTheory.rankTwoProjectionUnitIcc_ne_zero`, `MeasureTheory.not_forall_lp_setIntegral_eq_iff_top_measure`: concrete positive and negative witnesses on $\mathbb{R}$.

**Sources**: [Kress 1999](https://doi.org/10.1007/978-1-4612-0559-3), *Linear Integral Equations*; [Halmos 1982](https://doi.org/10.1007/978-1-4684-9330-6), *A Hilbert Space Problem Book*; [Zemyan 2012](https://doi.org/10.1007/978-0-8176-8349-8), *The Classical Theory of Integral Equations*; [Guoqiang & Jiong 2001](https://doi.org/10.1016/s0377-0427(00)00553-7), *Extrapolation of Nystrom solution for two dimensional nonlinear Fredholm integral equations*; [Kumar & Sloan 1987](https://doi.org/10.1090/s0025-5718-1987-0878692-4), *A new collocation-type method for Hammerstein integral equations*; [Ferreira & Menegatto 2009](https://doi.org/10.1007/s00020-009-1680-3), *Eigenvalues of Integral Operators Defined by Smooth Positive Definite Kernels*


### Spectral Decomposition and Optimal Approximation of Skew-Symmetric `L²` Integral Kernels

`PaperLib.Analysis.IntegralOperator.SkewSymmetricSpectral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/IntegralOperator/SkewSymmetricSpectral.lean) · 16 public theorems · 3 definitions · 1,033 lines

Develops the Hilbert–Schmidt spectral theory for skew-symmetric integral kernels $K \in L^2(\nu \otimes \nu)$ on $\sigma$-finite measure spaces: skew-adjointness of the induced integral operator `regularKernelCLM K 2`, exact Hilbert–Schmidt norm identity $\|T_K\|_{\mathrm{HS}}^2 = \int \|K\|^2\,d(\nu \otimes \nu)$, canonical countable antitone `2`-plane spectral expansion in $L^2(\nu \otimes \nu)$ with pointwise canonical integral eigenfunction representatives, best rank-at-most-$2r$ $L^2$ approximation among both finite-rank integral operators and separable kernels, a Bessel-type row continuity bound, continuous/support a.e.-to-everywhere uniqueness lemmas, and concrete examples on $(\mathbb{R}, \mathrm{volume})$.

**Main declarations**

- `MeasureTheory.adjoint_regularKernelCLM_two_ae`, `MeasureTheory.adjoint_regularKernelCLM_two`, `MeasureTheory.hilbertSchmidtNorm_sq_regularKernelCLM_two`.
- `MeasureTheory.skewPairKernel`, `MeasureTheory.skewPairKernel_def`, `MeasureTheory.skewPairKernel_apply`, `MeasureTheory.memLp_skewPairKernel`, `MeasureTheory.exists_skewSymmetricKernel_spectralPairs`, `MeasureTheory.l2_sq_sub_evenRankTrunc_of_pairs`, `MeasureTheory.exists_evenRankTrunc_l2_bestApprox_of_skewSymmetric`.
- `MeasureTheory.skewSymmetricKernel_row_bessel_bound`, `MeasureTheory.eqOn_of_continuousOn_of_ae_eq_restrict`, `MeasureTheory.prod_support_subset_support_prod`.
- `MeasureTheory.unitIccSkewKernel`, `MeasureTheory.adjoint_regularKernelCLM_unitIccSkewKernel`, `MeasureTheory.hilbertSchmidtNorm_sq_regularKernelCLM_unitIccSkewKernel`, `MeasureTheory.not_adjoint_eq_neg_regularKernelCLM_indicator_unitIcc`.

**Sources**: [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Halmos 1982](https://doi.org/10.1007/978-1-4684-9330-6), *A Hilbert Space Problem Book*; [Conway 1985](https://doi.org/10.1007/978-1-4757-3828-5), *A Course in Functional Analysis*; [Ferreira & Menegatto 2009](https://doi.org/10.1007/s00020-009-1680-3), *Eigenvalues of Integral Operators Defined by Smooth Positive Definite Kernels*; [Reade 1983](https://doi.org/10.1137/0514012), *Eigenvalues of Positive Definite Kernels*; [Birman & Solomyak 2003](https://doi.org/10.1007/s00020-003-1157-8), *Double Operator Integrals in a Hilbert Space*


### Strong Operator Convergence, Isometry Conjugation, and Lattice/Kernel Decay

`PaperLib.Analysis.IntegralOperator.StrongConvergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/IntegralOperator/StrongConvergence.lean) · 15 public theorems · 0 definitions · 669 lines

This module collects four reusable analytical tools frequently combined in operator convergence, lattice approximation, and decay estimates for integral operators:

1. **Conjugation invariance of operator norms** under linear isometry equivalences $S_2^{-1} \circ T \circ S_1$ on seminormed vector spaces over a nontrivially normed field.
2. **Strong operator convergence from uniform boundedness and density**: if a family of bounded linear operators $(T_i)_{i}$ is eventually uniformly bounded in operator norm and converges pointwise to $S$ on a dense subset $D \subseteq E$, then $T_i x \to S x$ for every $x \in E$; moreover, $T_i(u_i) \to S x$ whenever $u_i \to x$, yielding convergence of bilinear and quadratic forms $\langle u_i, T_i v_i \rangle \to \langle x, S y \rangle$ on inner product spaces.
3. **One- and two-dimensional integer-lattice $p$-series summability and tail decay**: summability of $|n|^{-p}$ ($p > 1$) and $|n|^{-k}$ ($k \ge 2$) over $\mathbb{Z}$, summability of anisotropic quadratic-form powers $(a m^2 + b n^2)^{-p/2}$ ($a, b > 0$, $p > 2$) over $\mathbb{Z}^2$, and vanishing of horizontal lattice tails $\sum_{|m| \ge R} f(m, n) \to 0$ as $R \to \infty$ in any Banach space.
4. **Polynomial decay kernels on finite-dimensional real normed spaces with Haar measure**: integrability of $C_1 / (C_2 + \|x\|^p)$ for $C_2 > 0$ and $p > \dim_{\mathbb{R}} E$, vanishing of exterior-ball set integrals as $R \to \infty$, and translation-invariant extended-real domination bounds for functions bounded by shifted polynomial decay kernels.

**Main declarations**

- `LinearIsometryEquiv.opNorm_conj_left_right`, `LinearIsometryEquiv.opNorm_conj`: operator-norm invariance under two-sided and same-space conjugation by linear isometry equivalences.
- `ContinuousLinearMap.tendsto_of_dense_of_eventually_norm_le`: strong operator convergence on the whole space from eventual uniform norm boundedness and pointwise convergence on a dense subset.
- `ContinuousLinearMap.tendsto_apply_of_tendsto_of_eventually_norm_le`: joint convergence `T i (u i) → S x` from eventual norm boundedness, strong convergence at `x`, and `u i → x`.
- `ContinuousLinearMap.tendsto_inner_apply_of_tendsto`, `ContinuousLinearMap.tendsto_quadForm_of_tendsto`: bilinear and quadratic-form convergence on inner product spaces over `RCLike` scalars.
- `Real.summable_abs_int_rpow_inv`, `Real.summable_int_pow_inv`, `Real.summable_int_prod_quad_rpow_inv`: 1D and 2D integer-lattice $p$-series summability.
- `tendsto_tsum_compl_Ioo_fst_zero`: vanishing horizontal-tail sums over `ℤ × ℤ` in a Banach space.
- `MeasureTheory.integrable_div_add_norm_rpow`, `MeasureTheory.tendsto_setIntegral_div_add_norm_rpow_atTop`, `MeasureTheory.lintegral_enorm_le_of_le_div_add_norm_rpow`: Haar integrability, exterior-ball tail decay, and translation-invariant `lintegral` bounds for polynomial decay kernels.
- `ContinuousLinearMap.strongConvergence_euclidean_fin2_witness`: concrete positive witness on `EuclideanSpace ℝ (Fin 2)` with explicit quadratic-form limit.
- `ContinuousLinearMap.not_tendsto_of_dense_without_norm_bound`: concrete negative/sharpness witness on `lp (fun _ : ℕ ↦ ℝ) 2` showing that dropping the uniform norm bound destroys strong convergence off the dense subset.

**Sources**: [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Conway 1985](https://doi.org/10.1007/978-1-4757-3828-5), *A Course in Functional Analysis*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Birman & Solomyak 2003](https://doi.org/10.1007/s00020-003-1157-8), *Double Operator Integrals in a Hilbert Space*; [de Pagter, Witvliet & Sukochev 2002](https://doi.org/10.1006/jfan.2001.3898), *Double Operator Integrals*; [Oinarov 2007](https://doi.org/10.1007/s11202-007-0091-4), *Boundedness and compactness of Volterra type integral operators*


### Compactness and Quasinilpotence of Volterra Integral Operators

`PaperLib.Analysis.IntegralOperator.VolterraCompactness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/IntegralOperator/VolterraCompactness.lean) · 14 public theorems · 6 definitions · 1,488 lines

This module establishes compactness, trivial spectrum `{0}`, and quasinilpotence for Volterra integral operators on `L^p[0, ℓ]` (`1 ≤ p ≤ ∞`) whose kernels lie in the intersection `X₁,₀(ℓ) ∩ X∞,₀(ℓ)` of the closures of continuous kernels in the mixed-norm spaces `X₁(ℓ)` and `X∞(ℓ)`.

**Main definitions and results**

- `ContinuousLinearMap.IsVolterraOperator`: predicate asserting that a bounded endomorphism of a normed space is compact with spectrum contained in `{0}`.
- `MeasureTheory.isCompactOperator_volterraKernelOp`: compactness of `volterraKernelOp` on `L^p[0, ℓ]` (`1 ≤ p ≤ ∞`) for kernels in `X₁,₀(ℓ) ∩ X∞,₀(ℓ)`.
- `MeasureTheory.spectrum_volterraKernelOp_subset_zero` and `MeasureTheory.spectrum_volterraKernelOp_eq_zero`: absence of nonzero spectrum (and equality `spectrum ℂ ℛ = {0}` when `0 < ℓ`).
- `MeasureTheory.isVolterraOperator_volterraKernelOp`, `MeasureTheory.isQuasinilpotent_volterraKernelOp`, `MeasureTheory.isUnit_one_add_volterraKernelOp`, and `MeasureTheory.isUnit_one_sub_volterraKernelOp`: Volterra operator property, quasinilpotence, and invertibility of `1 ± ℛ`.
- `MeasureTheory.isVolterraOperator_const_one_unitIcc` and `MeasureTheory.not_isVolterraOperator_id_euclideanFin2`: positive and negative witnesses.
- All results are proved under standard Lean axioms.

**Sources**: [Gohberg & Krein 2004](https://doi.org/10.1090/mmono/024), *Theory and Applications of Volterra Operators in Hilbert Space*; [Gripenberg, Londen & Staffans 1990](https://doi.org/10.1017/cbo9780511662805), *Volterra Integral and Functional Equations*; [Krasnoselskii, Zabreiko, Pustylnik & Sbolevskii 1976](https://doi.org/10.1007/978-94-010-1542-4), *Integral operators in spaces of summable functions*; [Oinarov 2007](https://doi.org/10.1007/s11202-007-0091-4), *Boundedness and compactness of Volterra type integral operators*; [Stepanov 1992](https://doi.org/10.1112/jlms/s2-45.2.232), *Weighted Inequalities for a Class of Volterra Convolution Operators*; [Miller 1968](https://doi.org/10.1016/0022-247x(68)90176-5), *On Volterra integral equations with nonnegative integrable resolvents*


### Volterra Kernel Banach Spaces and Trace Lemma

`PaperLib.Analysis.IntegralOperator.VolterraKernelSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/IntegralOperator/VolterraKernelSpace.lean) · 141 public theorems · 27 definitions · 1,490 lines

Flags: 4 formalization caveats

This module develops the mixed-norm Banach spaces `X₁(ℓ)` and `X∞(ℓ)` of complex-valued Volterra kernels on the lower triangle `Ω_ℓ = {(x, t) ∈ ℝ² | 0 ≤ t ≤ x ≤ ℓ}`, their closed subspaces `X₁,₀(ℓ)` and `X∞,₀(ℓ)` generated by continuous kernels on `Ω_ℓ`, density of smooth (`C^n`) kernels in `X₁,₀(ℓ)` and `X∞,₀(ℓ)`, and the continuous surjective trace map on `X∞,₀(ℓ)`.

**Main definitions and results**

- `MeasureTheory.volterraTriangle`, `MeasureTheory.volterraFlip`: lower triangle and flip.
- `MeasureTheory.volterraX1ENorm`, `MeasureTheory.volterraXInftyENorm`, `MeasureTheory.volterraX1Norm`, `MeasureTheory.volterraXInftyNorm`, `MeasureTheory.MemVolterraX1`, `MeasureTheory.MemVolterraXInfty`.
- `MeasureTheory.VolterraX1`, `MeasureTheory.VolterraXInfty`: complete normed spaces with isometric duality `MeasureTheory.VolterraXInfty.toVolterraX1Equiv`.
- `MeasureTheory.VolterraX1.ofContinuous`, `MeasureTheory.VolterraXInfty.ofContinuous`, `MeasureTheory.VolterraX1Zero`, `MeasureTheory.VolterraXInftyZero`, and smooth density `MeasureTheory.dense_contDiff_volterraX1Zero`, `MeasureTheory.dense_contDiff_volterraXInftyZero`.
- Trace lemma: `MeasureTheory.volterraTrace`, `MeasureTheory.volterraTrace_ofContinuous`, `MeasureTheory.norm_volterraTrace_le`, `MeasureTheory.volterraTraceSection`, `MeasureTheory.volterraTrace_volterraTraceSection`, and `MeasureTheory.surjective_volterraTrace`.
- All results are proved under standard Lean axioms.

**Sources**: [Gohberg & Krein 2004](https://doi.org/10.1090/mmono/024), *Theory and Applications of Volterra Operators in Hilbert Space*; [Gripenberg, Londen & Staffans 1990](https://doi.org/10.1017/cbo9780511662805), *Volterra Integral and Functional Equations*; [Krasnoselskii, Zabreiko, Pustylnik & Sbolevskii 1976](https://doi.org/10.1007/978-94-010-1542-4), *Integral operators in spaces of summable functions*; [Oinarov 2007](https://doi.org/10.1007/s11202-007-0091-4), *Boundedness and compactness of Volterra type integral operators*; [Stepanov 1992](https://doi.org/10.1112/jlms/s2-45.2.232), *Weighted Inequalities for a Class of Volterra Convolution Operators*; [Miller 1968](https://doi.org/10.1016/0022-247x(68)90176-5), *On Volterra integral equations with nonnegative integrable resolvents*


### Volterra Integral Operators on `L^p[0, ℓ]`

`PaperLib.Analysis.IntegralOperator.VolterraLpBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/IntegralOperator/VolterraLpBound.lean) · 14 public theorems · 3 definitions · 1,129 lines

This module defines the Volterra integral operator `(ℛ f)(x) = ∫ t in [0, x], R(x, t) f(t)` on `L^p[0, ℓ]` (`1 ≤ p ≤ ∞`) for kernels `R ∈ X₁(ℓ) ∩ X∞(ℓ)` and establishes:

- `MeasureTheory.volterraKernelOpFun`, `MeasureTheory.volterraKernelOp`, and `MeasureTheory.coeFn_volterraKernelOp`: well-defined bounded linear operator on `L^p[0, ℓ]`.
- `MeasureTheory.norm_volterraKernelOp_le`, `MeasureTheory.norm_volterraKernelOp_one_le`, `MeasureTheory.norm_volterraKernelOp_top_le`: Schur–Hölder operator-norm bound `‖ℛ‖_p ≤ ‖R‖_{X₁}^{1/p} ‖R‖_{X∞}^{1 - 1/p}` for every `1 ≤ p ≤ ∞`.
- `MeasureTheory.norm_volterraKernelOp_one` and `MeasureTheory.norm_volterraKernelOp_top`: exact operator norms `‖ℛ‖₁ = ‖R‖_{X₁}` and `‖ℛ‖_∞ = ‖R‖_{X∞}`.

**Public declarations** (extracted from source; the module docstring lists none)

`volterraKernelOpFun`, `volterraKernelOpFun_def`, `volterraKernelOpFun_apply`, `aestronglyMeasurable_volterraKernelOpFun`, `eLpNorm_volterraKernelOpFun_le`, `volterraKernelOp`, `coeFn_volterraKernelOp`, `norm_volterraKernelOp_le`, `norm_volterraKernelOp_one_le`, `norm_volterraKernelOp_top_le`, `volterraKernelOp_congr_ae`, `volterraKernelOp_add`, `volterraKernelOp_sub`, `volterraKernelOp_zero`, `norm_volterraKernelOp_top`, `norm_volterraKernelOp_one`

**Sources**: [Gohberg & Krein 2004](https://doi.org/10.1090/mmono/024), *Theory and Applications of Volterra Operators in Hilbert Space*; [Gripenberg, Londen & Staffans 1990](https://doi.org/10.1017/cbo9780511662805), *Volterra Integral and Functional Equations*; [Krasnoselskii, Zabreiko, Pustylnik & Sbolevskii 1976](https://doi.org/10.1007/978-94-010-1542-4), *Integral operators in spaces of summable functions*; [Oinarov 2007](https://doi.org/10.1007/s11202-007-0091-4), *Boundedness and compactness of Volterra type integral operators*; [Stepanov 1992](https://doi.org/10.1112/jlms/s2-45.2.232), *Weighted Inequalities for a Class of Volterra Convolution Operators*; [Miller 1968](https://doi.org/10.1016/0022-247x(68)90176-5), *On Volterra integral equations with nonnegative integrable resolvents*


### Weighted Off-Diagonal Schur's Test

`PaperLib.Analysis.IntegralOperator.WeightedSchur` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/IntegralOperator/WeightedSchur.lean) · 8 public theorems · 0 definitions · 625 lines

Weighted off-diagonal Schur's test for integral operators from $L^p(\nu)$ to $L^q(\mu)$ with $1 < p \le q < \infty$ on $s$-finite measure spaces: given a nonnegative kernel $K(x, y)$, a splitting $\delta_1, \delta_2 \ge 0$ with $\delta_1 + \delta_2 = 1$, and measurable weight functions $h_1 \colon \beta \to [0, \infty]$ ($0 < h_1 < \infty$ $\nu$-a.e.) and $h_2 \colon \alpha \to [0, \infty]$ satisfying \[ \int_\beta K(x, y)^{\delta_1 p'} h_1(y)^{p'}\,d\nu(y) \le C_1 h_2(x)^{p'} \quad (\mu\text{-a.e.}), \qquad \int_\alpha K(x, y)^{\delta_2 q} h_2(x)^q\,d\mu(x) \le C_2 h_1(y)^q \quad (\nu\text{-a.e.}), \] the integral operator $g \mapsto \bigl(x \mapsto \int_\beta K(x, y) g(y)\,d\nu(y)\bigr)$ satisfies \[ \|T_K g\|_{L^q(\mu)} \le C_1^{1 / p'}\,C_2^{1 / q}\,\|g\|_{L^p(\nu)}. \] The proof splits $K(x, y) g(y) = \bigl(K(x, y)^{\delta_1} h_1(y)\bigr) \cdot \bigl(K(x, y)^{\delta_2} g(y) h_1(y)^{-1}\bigr)$ $\nu$-a.e., applies Hölder's inequality with conjugate exponents $(p', p)$ on $\nu$, substitutes the row bound, and applies Minkowski's integral inequality (`TauCeti.lintegral_Lp_lintegral_le`) with exponent $q / p \ge 1$ to exchange the outer $L^{q / p}(\mu)$ and inner $L^1(\nu)$ norms before applying the column bound.

**Main declarations**

- `MeasureTheory.lintegral_rpow_lintegral_mul_le_weighted`: extended-real weighted off-diagonal Schur's test in `rpow`-lintegral form for real exponents `1 < p ≤ q`.
- `MeasureTheory.eLpNorm_lintegral_mul_le_weighted`: `eLpNorm` form for `p q : ℝ≥0∞` with `1 < p ≤ q < ∞`.
- `MeasureTheory.memLp_lintegral_mul_weighted`: `MemLp` conclusion when `C₁ < ∞` and `C₂ < ∞`.
- `MeasureTheory.ae_integrable_integral_mul_weighted`: fiberwise a.e. Bochner integrability for real-valued nonnegative kernels and real weights.
- `MeasureTheory.eLpNorm_integral_mul_le_weighted`, `MeasureTheory.memLp_integral_mul_weighted`: real-valued Bochner `L^p → L^q` norm bound and `MemLp` membership.
- `MeasureTheory.weightedSchur_indicator_unitIcc_witness`: concrete positive witness on `(ℝ, volume)` for `p = 2`, `q = 4`, `δ₁ = δ₂ = 1 / 2` with nonconstant weights and an explicit test function.
- `MeasureTheory.not_weightedSchur_const_one`: concrete negative/sharpness witness showing that the constant kernel `K = 1` with unit weights `h₁ = h₂ = 1` on `(ℝ, volume)` fails the weighted Schur hypotheses and is unbounded from `Lᵖ` to `L^q`.

**Sources**: [Halmos 1982](https://doi.org/10.1007/978-1-4684-9330-6), *A Hilbert Space Problem Book*; [Conway 1985](https://doi.org/10.1007/978-1-4757-3828-5), *A Course in Functional Analysis*; [Krasnoselskii, Zabreiko, Pustylnik & Sbolevskii 1976](https://doi.org/10.1007/978-94-010-1542-4), *Integral operators in spaces of summable functions*; [Stepanov 1992](https://doi.org/10.1112/jlms/s2-45.2.232), *Weighted Inequalities for a Class of Volterra Convolution Operators*; [Oinarov 2007](https://doi.org/10.1007/s11202-007-0091-4), *Boundedness and compactness of Volterra type integral operators*; [Ferreira & Menegatto 2009](https://doi.org/10.1007/s00020-009-1680-3), *Eigenvalues of Integral Operators Defined by Smooth Positive Definite Kernels*


