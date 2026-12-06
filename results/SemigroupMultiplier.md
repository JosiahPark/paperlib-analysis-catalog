# Semigroup Multiplier

Area `PaperLib.Analysis.SemigroupMultiplier` of DeepMind's PaperLib: 34 modules, 512 public theorems, 96 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BadFunctionSmoothing` | 2 | Shifted Gaussian Maximal Domination and Heat-Smoothed `L²` Regularity |
| `Basic` | 51 | Self-Adjoint Semigroup Multipliers on Spaces of Homogeneous Type: Foundations |
| `CalderonZygmund` | 20 | Spectral Multiplier Calculus on `(0, ∞)` and Schur `L²` Bounds |
| `ComplexHeatKernel` | 12 | Complex Heat Kernel Estimates and Weighted `L²` Bounds |
| `ContractionTransference` | 2 | Coifman–Weiss Transference for Discrete Mellin Polynomials of Contractions on Measure Spaces |
| `CowlingImaginaryPower` | 3 | Cowling's Imaginary-Power Theorem for Symmetric Contraction Semigroups |
| `DiscreteMellinCZ` | 16 | Discrete 1D Calderón–Zygmund Decomposition and $\ell^q(\mathbb{Z})$ Mellin Bounds |
| `DiscreteMellinSymbol` | 36 | Fourier Symbol and $\ell^2(\mathbb{Z})$ Bounds for Truncated Mellin Difference Kernels |
| `GrandMaximal` | 2 | Uchiyama Grand Maximal Domination on Markov Heat Semigroups |
| `GrandMaximalOp` | 16 | $\alpha$-Hölder Grand Maximal Operator, Nets, and Lebesgue-Point Domination |
| `HardyAtom` | 40 | Semigroup Hardy Space `H¹(A)` and `(μ, ω)`-Atoms |
| `HardyMultiplier` | 5 | Sharp Spectral Multiplier Theorem on Semigroup Hardy Spaces `H¹(A)` |
| `HardySpace` | 10 | Atomic Decomposition of Semigroup Hardy Spaces `H¹(A)` |
| `HarmonicWeight` | 48 | Bounded `P`-Harmonic Weights, Doob `h`-Transform, and Hölder Kernel Estimates |
| `HeatMaximal` | 10 | Heat Semigroup Maximal Operator Estimates |
| `HeatOp` | 19 | Complex Heat Semigroup Integral Operator and Time Continuity |
| `HormanderEstimate` | 3 | Duong–McIntosh Semigroup Hörmander Exterior-Ball `L¹` Estimate |
| `KernelEstimate` | 6 | Exterior-Ball L¹ Kernel Estimates for Spectral Multipliers |
| `KernelMeasurability` | 7 | Proof-Free Heat Kernel Slices and Joint Kernel Measurability |
| `KernelRegularization` | 26 | Pointwise Chapman–Kolmogorov, Heat Mass, and Canonical Kernel Regularization |
| `LittlewoodPaleyKernel` | 15 | Littlewood–Paley Shells and Off-Ball Complex Heat Kernel Decay |
| `Oscillation` | 2 | Multiscale Dobrushin Oscillation Contraction for Gaussian Heat Kernels |
| `PhasedPermTransference` | 3 | Phased-Permutation Decomposition and Matrix Coifman–Weiss Transference |
| `PlancherelCondition` | 33 | Spectral Multiplier Kernels, Condition `(P_q)`, and Scale-Invariant Sobolev Norm `(S_q)` |
| `PolyDoubling` | 34 | Polynomial Volume Doubling, Bijective Ball Volume, and Gaussian Tail Integrals |
| `QuadrantBarrier` | 1 | Quadrant Holomorphic Barrier Estimate via Phragmén–Lindelöf |
| `RealKernelEstimates` | 11 | Real Heat Kernel `L²` Estimates and Polynomial-Tail Doubling Integrals |
| `SymmetricContraction` | 30 | Symmetric Contraction Semigroups and Spectral Imaginary Powers |
| `TangentialMaximal` | 9 | Tangential and Nontangential Heat Maximal Operators |
| `WeakTypeMultiplier` | 6 | Weak-Type `(1, 1)` and `Lᵖ` Spectral Multiplier Theorem |
| `WeightedKernelEstimate` | 6 | Weighted L² Off-Diagonal Kernel Estimates for Spectral Multipliers |
| `WhitneyAtomic` | 1 | Stein's Atomic Decomposition from the Grand Maximal Function |
| `WhitneyPartition` | 13 | Whitney Covering and Lipschitz Partition of Unity on Doubling Spaces |
| `WindowedKernel` | 14 | Windowed Dyadic Spectral Multiplier Kernels |

### Shifted Gaussian Maximal Domination and Heat-Smoothed `L²` Regularity

`PaperLib.Analysis.SemigroupMultiplier.BadFunctionSmoothing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SemigroupMultiplier/BadFunctionSmoothing.lean) · 2 public theorems · 0 definitions · 385 lines

This file establishes the shifted Gaussian kernel domination and uniform `L²` smoothing bound for sums of heat-smoothed Calderón–Zygmund bad functions `∑_{i ∈ s} P_{r_i²} b_i` on a space of homogeneous type `(Y, dist, μ)` satisfying polynomial volume doubling `(D)` and upper Gaussian heat kernel bounds `(UG)`.

**Main declarations**

- Shifted Gaussian kernel domination across any point `z ∈ ball y (2 * r)`: `PaperLib.MeasureTheory.HasUpperGaussianBound.lintegral_abs_mul_enorm_le_maximalFunction_of_dist_lt`
- `MeasureTheory.exists_eLpNorm_sum_semigroupOp_le`: uniform `L²` bound `eLpNorm (∑ i ∈ s, P_{r_i²} b_i) 2 μ ≤ C_sm · A · (μ Ω)^{1/2}` for finite pairwise disjoint families `E_i ⊆ ball x_i r_i` inside `Ω` with `∫⁻ y in E_i, ‖b_i y‖ₑ ∂μ ≤ A * μ (E_i)`.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for shifted Gaussian maximal domination and uniform L2 heat-smoothing bounds for Calderón-Zygmund bad functions. (2 declarations; Thinh Duong, Maati Ouhabaz & Sikora 2002; Duong & McIntosh 1999)

**Sources**: [Thinh Duong, Maati Ouhabaz & Sikora 2002](https://doi.org/10.1016/s0022-1236(02)00009-5), *Plancherel-type estimates and sharp spectral multipliers*; [Duong & McIntosh 1999](https://doi.org/10.4171/rmi/255), *Singular integral operators with non-smooth kernels on irregular domains*; [Davies 1989](https://doi.org/10.1017/cbo9780511566158), *Heat Kernels and Spectral Theory*; [Journé 1983](https://doi.org/10.1007/bfb0061458), *Calderón-Zygmund Operators, Pseudo-Differential Operators and the Cauchy Integral of Calderón*


### Self-Adjoint Semigroup Multipliers on Spaces of Homogeneous Type: Foundations

`PaperLib.Analysis.SemigroupMultiplier.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SemigroupMultiplier/Basic.lean) · 51 public theorems · 10 definitions · 773 lines

Flags: 3 formalization caveats

Core spectral semigroup and Gaussian heat kernel infrastructure modeled directly on `TauCeti.ProjValMeasure ℝ (Lp ℂ 2 μ)` without proxy bundling structures, building on `PaperLib.Analysis.SemigroupMultiplier.PolyDoubling`. All results are proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions and results**

- `PaperLib.Spectral.IsNonnegProjValMeasure`: spectral positivity `E.proj (Iio 0) = 0`.
- `PaperLib.Spectral.semigroupSymbol`, `PaperLib.Spectral.semigroupDerivSymbol`, `PaperLib.Spectral.semigroupOp`: holomorphic contraction semigroup `z ↦ ∫_{[0, ∞)} exp(-z λ) dE(λ)` on `{z : ℂ | 0 ≤ z.re}`, with semigroup law, contraction, adjoint identity, operator-norm holomorphicity on `{z : ℂ | 0 < z.re}`, and strong continuity on `{z : ℂ | 0 ≤ z.re}`.
- `PaperLib.Spectral.diracProjValMeasure`: Dirac projection-valued measure on a complex Hilbert space `H`.
- `PaperLib.MeasureTheory.IsSemigroupKernel`, `PaperLib.MeasureTheory.HasChapmanKolmogorov`: symmetric jointly measurable real integral kernels representing `semigroupOp E t` for `t > 0` with `μ`-a.e. Bochner integrability, and the Chapman–Kolmogorov semigroup identity with `μ`-a.e. Bochner integrability.
- `PaperLib.MeasureTheory.HasUpperGaussianBound`, `PaperLib.MeasureTheory.HasLowerGaussianBound`: upper `(UG)` and lower `(LG)` Gaussian heat kernel bounds, including ball-center symmetry under `(D)` and uniform `L¹` / `L²` kernel integrability.
- `PaperLib.MeasureTheory.realGaussianKernel`: concrete 1D Gaussian heat kernel on `(ℝ, volume)` with nontrivial positive and negative witnesses.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for projection-valued spectral semigroup operators, Chapman-Kolmogorov kernels, and Gaussian upper/lower bounds on metric measure spaces. (51 declarations; Thinh Duong, Maati Ouhabaz & Sikora 2002; Davies 1987)

**Sources**: [Thinh Duong, Maati Ouhabaz & Sikora 2002](https://doi.org/10.1016/s0022-1236(02)00009-5), *Plancherel-type estimates and sharp spectral multipliers*; [Davies 1987](https://doi.org/10.2307/2374577), *Explicit Constants for Gaussian Upper Bounds on Heat Kernels*; [Davies 1989](https://doi.org/10.1017/cbo9780511566158), *Heat Kernels and Spectral Theory*; [Weidmann 1980](https://doi.org/10.1007/978-1-4612-6027-1), *Linear Operators in Hilbert Spaces*


### Spectral Multiplier Calculus on `(0, ∞)` and Schur `L²` Bounds

`PaperLib.Analysis.SemigroupMultiplier.CalderonZygmund` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SemigroupMultiplier/CalderonZygmund.lean) · 20 public theorems · 3 definitions · 928 lines

Flags: 2 formalization caveats

This file constructs the canonical Borel functional calculus `spectralMultiplierOnPos E m` (`m(A) = ∫_{(0, ∞)} m(λ) dE_A(λ)`) on any complex Hilbert space `H` for Borel functions `m : ℝ → ℂ` that are `E`-essentially bounded on `(0, ∞)`, and proves that under `(D)`, `(UG)`, `(P_q)`, and `(S_q)` with `β > d / 2` (for any `d > 0`), `m` is automatically `E`-essentially bounded on `(0, ∞)` and satisfies the linear `L² → L²` bound `‖spectralMultiplierOnPos E m‖ ≤ C · (scaleSobolevNorm dyadicPartitionCutoff q β m).toReal`.

**Main definitions and results**

- `MeasureTheory.spectralEssSupOnPos`: essential supremum of `‖m‖ₑ` on `(0, ∞)` across `E.diag ξ`.
- `MeasureTheory.spectralMultiplierOnPos`: canonical Borel spectral multiplier `m(A)` on `H`.
- `MeasureTheory.exists_norm_integral_le_besselPotentialNorm`: Schur's test `L² → L²` bound for single-scale bounded Borel multipliers supported in `[R / 2, 2 R]`.
- `MeasureTheory.exists_mollified_approx_supported_Icc`: smooth compactly supported mollification contracting `besselPotentialNorm q β`.
- `MeasureTheory.exists_spectralEssSupOnPos_and_norm_spectralMultiplierOnPos_le`: automatic `E`-essential boundedness on `(0, ∞)` and linear `L² → L²` norm bound under `(S_q)` (`β > d / 2`).

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for canonical Borel spectral multiplier calculus on (0, ∞) and Schur L2 kernel bounds. (20 declarations; Duong & McIntosh 1999; Thinh Duong, Maati Ouhabaz & Sikora 2002)

**Sources**: [Duong & McIntosh 1999](https://doi.org/10.4171/rmi/255), *Singular integral operators with non-smooth kernels on irregular domains*; [Thinh Duong, Maati Ouhabaz & Sikora 2002](https://doi.org/10.1016/s0022-1236(02)00009-5), *Plancherel-type estimates and sharp spectral multipliers*; [Haase 2006](https://doi.org/10.1007/3-7643-7698-8), *The Functional Calculus for Sectorial Operators*; [Journé 1983](https://doi.org/10.1007/bfb0061458), *Calderón-Zygmund Operators, Pseudo-Differential Operators and the Cauchy Integral of Calderón*


### Complex Heat Kernel Estimates and Weighted `L²` Bounds

`PaperLib.Analysis.SemigroupMultiplier.ComplexHeatKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SemigroupMultiplier/ComplexHeatKernel.lean) · 12 public theorems · 2 definitions · 753 lines

Complex-time integral-kernel estimates for self-adjoint semigroups satisfying polynomial volume doubling `(D)`, upper Gaussian bounds `(UG)`, and the Chapman–Kolmogorov semigroup identity, with zero logarithmic loss in the complex time parameter `z = (1 + i τ) R⁻¹`. Re-exports real kernel estimates (`Lemma s21` and `Lemma s44` from `RealKernelEstimates`) and heat maximal operator bounds (`HeatMaximal`).

**Main declarations**

- `MeasureTheory.complexKernelLp`, `MeasureTheory.complexKernel`, `MeasureTheory.complexKernel_ae_eq_complexKernelLp`: the complex-time heat kernel in `Lp ℂ 2 μ` and its pointwise representative `x ↦ ⟪P_{Re z / 2}(·, x), e^{-i Im z A} P_{Re z / 2}(·, y)⟫`.
- `PaperLib.MeasureTheory.HasChapmanKolmogorov.semigroupOp_realKernelLp_eq`, `PaperLib.MeasureTheory.HasChapmanKolmogorov.complexKernelLp_eq_semigroupOp_realKernelLp`: semigroup propagation and split-invariance under the Chapman–Kolmogorov identity.
- `MeasureTheory.setIntegral_sq_complexKernelLp_compl_ball_le`, `MeasureTheory.setLIntegral_sq_complexKernelLp_compl_ball_le`, `MeasureTheory.setIntegral_sq_complexKernel_compl_ball_le`: zero-log-loss off-ball exponential decay for `P_z` on `{z : ℂ | 0 < z.re}` via `Complex.norm_le_of_re_nonneg_of_segment_decay`.
- `MeasureTheory.lintegral_sq_complexKernelLp_mul_weight_le`, `MeasureTheory.integral_sq_complexKernelLp_mul_weight_le`, `MeasureTheory.lintegral_sq_complexKernel_mul_weight_le`, `MeasureTheory.integral_sq_complexKernel_mul_weight_le`: weighted `L²` complex heat kernel estimate (`Lemma s41`).

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for complex-time integral heat-kernel estimates and weighted L2 bounds with zero logarithmic loss. (12 declarations; Coulhon & Sikora 2008; Thinh Duong, Maati Ouhabaz & Sikora 2002)

**Sources**: [Coulhon & Sikora 2008](https://doi.org/10.1112/plms/pdm050), *Gaussian heat kernel upper bounds via the Phragmén-Lindelöf theorem*; [Thinh Duong, Maati Ouhabaz & Sikora 2002](https://doi.org/10.1016/s0022-1236(02)00009-5), *Plancherel-type estimates and sharp spectral multipliers*; [Davies 1989](https://doi.org/10.1017/cbo9780511566158), *Heat Kernels and Spectral Theory*; [Grigor’yan 2012](https://doi.org/10.1090/amsip/047), *Heat Kernel and Analysis on Manifolds*


### Coifman–Weiss Transference for Discrete Mellin Polynomials of Contractions on Measure Spaces

`PaperLib.Analysis.SemigroupMultiplier.ContractionTransference` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SemigroupMultiplier/ContractionTransference.lean) · 2 public theorems · 0 definitions · 943 lines

This module lifts the weighted finite-matrix Coifman–Weiss transference bound `MeasureTheory.norm_pow_mellinTotalConv_weightedMatrix_le` from `PaperLib.Analysis.SemigroupMultiplier.PhasedPermTransference` to arbitrary measure spaces `(α, μ)` for bounded operators `T : Lp ℂ 2 μ →L[ℂ] Lp ℂ 2 μ` that contract `L¹(μ)`, `L^q(μ)`, and `L^∞(μ)` ($1 < q \le 2$):

1. **Conditional expectation on finite disjoint measurable partitions**: proves $L^q(\mu)$ contractivity of the orthogonal projection onto simple functions adapted to a finite disjoint collection of positive finite-measure atoms `E : Fin K → Set α`.
2. **Simple-function transference**: approximates the finite trajectory $\{T^j g\}_{j=0}^N$ in $L^q(\mu)$ by simple functions, compresses `T` to `Q ∘L T ∘L Q` on their common finite measurable refinement, verifies the weighted row/column $\ell^1$ contractivity hypotheses of `norm_pow_mellinTotalConv_weightedMatrix_le`, and passes the approximation error to $0$.
3. **General $L^2(\mu)$ transference**: extends the bound from simple functions to every `f : Lp ℂ 2 μ` via `ContinuousLinearMap.eLpNorm_apply_le_of_forall_simpleFunc`.

**Main declarations**

- `MeasureTheory.eLpNorm_mellinTotalConv_contraction_simpleFunc`: discrete Mellin polynomial $L^q(\mu)$ bound on simple functions in $L^2(\mu)$ ($1 < q \le 2$).
- `MeasureTheory.eLpNorm_mellinTotalConv_contraction`: full $L^q(\mu)$ bound on `Lp ℂ 2 μ` ($1 < q \le 2$).

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for Coifman-Weiss transference for discrete Mellin polynomials of contractions on measure spaces. (2 declarations; Cowling 1983; Coifman & Weiss 1977)

**Sources**: [Cowling 1983](https://doi.org/10.2307/2007077), *Harmonic Analysis on Semigroups*; [Coifman & Weiss 1977](https://doi.org/10.1090/s0002-9904-1977-14325-5), *Extensions of Hardy spaces and their use in analysis*; [Coifman & Weiss 1971](https://doi.org/10.1007/bfb0058946), *Analyse Harmonique Non-Commutative sur Certains Espaces Homogenes*; [Hytönen, van Neerven, Veraar & Weis 2016](https://doi.org/10.1007/978-3-319-48520-1), *Analysis in Banach Spaces*


### Cowling's Imaginary-Power Theorem for Symmetric Contraction Semigroups

`PaperLib.Analysis.SemigroupMultiplier.CowlingImaginaryPower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SemigroupMultiplier/CowlingImaginaryPower.lean) · 3 public theorems · 2 definitions · 1,101 lines

This module proves Cowling's imaginary-power theorem (Cowling 1983, Corollary 1; cf. Stein 1970, Ch. IV, §6, Corollary 3) unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`) for symmetric contraction semigroups on $\sigma$-finite measure spaces:

1. **Gamma inverse bound**: `‖Complex.Gamma (1 - I * u)‖⁻¹ ≤ Real.exp ((π / 2) * |u|)` via Euler's reflection formula and `1 - e^{-2 y} ≤ 2 y`.
2. **Mellin summation-by-parts approximation**: defines `mellinApproxSymbol u δ N` as a finite combination of `semigroupSymbol ((k * δ : ℝ) : ℂ)` with `mellinTotalKernel u N` weights, establishes the uniform pointwise bound `‖mellinApproxSymbol u δ N lam‖ ≤ 1` (vanishing at `lam = 0`), and proves pointwise convergence on `[0, ∞)` to `Complex.Gamma (1 - I * u) * imaginaryPowerSymbol u lam` by Lebesgue dominated convergence.
3. **Intermediate `1 < q ≤ 2` bound**: transfers Coifman–Weiss transference (`eLpNorm_mellinTotalConv_contraction`) through strong $L^2$ convergence and Fatou's lemma.
4. **Riesz–Thorin & adjoint duality for full `1 < p < ∞`**: interpolates near `q → 1⁺` against the `p = 2` Hilbert contraction (`eLpNorm_spectralImaginaryPower_two_le`) for `1 < p < 2`, and passes to `2 < p` via `ContinuousLinearMap.eLpNorm_le_of_eLpNorm_adjoint_le` and `spectralImaginaryPower_adjoint`.

**Main declarations**

- `MeasureTheory.cowling_imaginaryPower_lp`: Cowling's universal $L^p(\mu)$ imaginary-power bound for symmetric contraction semigroups on $\sigma$-finite measure spaces ($1 < p < \infty$, $\varepsilon > 0$), with a measure- and semigroup-independent constant $C(p, \varepsilon) > 1$.
- `MeasureTheory.cowling_imaginaryPower_lp_one`: standard specialization at $\varepsilon = 1$, giving exponential growth $\exp((\pi |1/p - 1/2| + 1) |u|)$.
- `MeasureTheory.cowling_imaginaryPower_lp_of_semigroup`: specialization to a fixed symmetric contraction semigroup on a $\sigma$-finite measure space.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for Cowling's Lp imaginary-power boundedness theorem for symmetric contraction semigroups. (3 declarations; Cowling 1983; Prüss & Sohr 1990)

**Sources**: [Cowling 1983](https://doi.org/10.2307/2007077), *Harmonic Analysis on Semigroups*; [Prüss & Sohr 1990](https://doi.org/10.1007/bf02570748), *On operators with bounded imaginary powers in Banach spaces*; [Haase 2006](https://doi.org/10.1007/3-7643-7698-8), *The Functional Calculus for Sectorial Operators*; [Coifman & Weiss 1971](https://doi.org/10.1007/bfb0058946), *Analyse Harmonique Non-Commutative sur Certains Espaces Homogenes*


### Discrete 1D Calderón–Zygmund Decomposition and $\ell^q(\mathbb{Z})$ Mellin Bounds

`PaperLib.Analysis.SemigroupMultiplier.DiscreteMellinCZ` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SemigroupMultiplier/DiscreteMellinCZ.lean) · 16 public theorems · 9 definitions · 1,318 lines

Flags: 2 formalization caveats

Bounded linear realization `mellinDiffConvCLM` on $\ell^2(\mathbb{Z})$, non-recursive dyadic 1D Calderón–Zygmund decomposition with Hörmander kernel regularity estimate, weak type $(1, 1)$ via finite-support localization, and Marcinkiewicz interpolation to `eLpNorm_mellinTotalConv_le` for all $1 < q \le 2$ with polynomial-in-$|u|$ constant.

**Main declarations**

- `MeasureTheory.mellinDiffConvCLM`: `mellinDiffConv u N` as a continuous linear operator on `Lp ℂ 2 (Measure.count : Measure ℤ)` with operator norm bounded by `mellinDiffSymbolBound u`.
- `MeasureTheory.mellinWeakOneOneBound`, `MeasureTheory.weakType_one_mellinDiffConvCLM`: uniform weak $(1, 1)$ bound on `mellinDiffConvCLM u N`.
- `MeasureTheory.mellinTotalConvConst`, `MeasureTheory.eLpNorm_mellinTotalConv_le`: uniform $\ell^q(\mathbb{Z})$ bound ($1 < q \le 2$) for `mellinTotalConv u N` with polynomial-in-$|u|$ growth `mellinTotalConvConst_le`.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for discrete one-dimensional Calderón-Zygmund decomposition, weak type (1,1), and lq(Z) Mellin convolution bounds. (16 declarations; Cowling 1983; David & Journé 1984)

**Sources**: [Cowling 1983](https://doi.org/10.2307/2007077), *Harmonic Analysis on Semigroups*; [David & Journé 1984](https://doi.org/10.2307/2006946), *A Boundedness Criterion for Generalized Calderon-Zygmund Operators*; [Journé 1983](https://doi.org/10.1007/bfb0061458), *Calderón-Zygmund Operators, Pseudo-Differential Operators and the Cauchy Integral of Calderón*; [Coifman & Weiss 1971](https://doi.org/10.1007/bfb0058946), *Analyse Harmonique Non-Commutative sur Certains Espaces Homogenes*


### Fourier Symbol and $\ell^2(\mathbb{Z})$ Bounds for Truncated Mellin Difference Kernels

`PaperLib.Analysis.SemigroupMultiplier.DiscreteMellinSymbol` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SemigroupMultiplier/DiscreteMellinSymbol.lean) · 36 public theorems · 7 definitions · 1,389 lines

Piecewise-linear cutoff ramp $\eta(t) = \max(0, \min(1, 2 - 2 t))$, the discrete Mellin difference kernel $K_{u,N}(k) = \eta(k / N)\bigl((k + 1)^{-i u} - k^{-i u}\bigr)$ ($k \ge 1$), $K_{u,N}(0) = 1$, its total-summation partner $a_{u,N}$, the uniform $O((1 + |u|)^2)$ Fourier symbol bound on $[-\pi, \pi]$, and the resulting uniform $\ell^2(\mathbb{Z})$ convolution estimate.

**Main declarations**

- `MeasureTheory.mellinRamp`: piecewise-linear cutoff ramp on $[1/2, 1]$.
- `MeasureTheory.mellinDiffRampKernel`: smoothly truncated discrete difference kernel on $\mathbb{Z}$.
- `MeasureTheory.mellinTotalKernel`: boundary-summation kernel whose difference with `mellinDiffRampKernel` has unit $\ell^1(\mathbb{Z})$ norm.
- `MeasureTheory.mellinDiffConv`, `MeasureTheory.mellinTotalConv`: discrete convolution operators on $\mathbb{Z} \to \mathbb{C}$.
- `MeasureTheory.norm_mellinDiffRampKernel_fourier_le`: uniform $O((1 + |u|)^2)$ symbol bound.
- `MeasureTheory.eLpNorm_mellinDiffConv_two_le`: uniform $\ell^2(\mathbb{Z})$ convolution bound.
- `MeasureTheory.eLpNorm_mellinRampDiffConv_le`: $\ell^q(\mathbb{Z})$ contraction ($1 \le q \le \infty$) for the ramp-difference remainder kernel.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for Fourier symbols and uniform l2(Z) operator bounds for smoothly truncated discrete Mellin difference kernels. (36 declarations; Cowling 1983; David & Journé 1984)

**Sources**: [Cowling 1983](https://doi.org/10.2307/2007077), *Harmonic Analysis on Semigroups*; [David & Journé 1984](https://doi.org/10.2307/2006946), *A Boundedness Criterion for Generalized Calderon-Zygmund Operators*; [Journé 1983](https://doi.org/10.1007/bfb0061458), *Calderón-Zygmund Operators, Pseudo-Differential Operators and the Cauchy Integral of Calderón*; [Coifman & Weiss 1971](https://doi.org/10.1007/bfb0058946), *Analyse Harmonique Non-Commutative sur Certains Espaces Homogenes*


### Uchiyama Grand Maximal Domination on Markov Heat Semigroups

`PaperLib.Analysis.SemigroupMultiplier.GrandMaximal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SemigroupMultiplier/GrandMaximal.lean) · 2 public theorems · 0 definitions · 1,181 lines

This module proves Uchiyama's pointwise domination of the $\alpha$-Hölder grand maximal function by the Hardy–Littlewood maximal function of $(\mathcal{N}_0 g)^\theta$ for a Markov heat semigroup satisfying polynomial doubling `(D)` and two-sided Gaussian bounds `(UG)+(LG)`, and deduces the corresponding $L^1$ and $L^2$ bounds by the radial heat maximal function.

**Main declarations**

- `grandMaximalOp_le_maximalFunction_of_markov`: Uchiyama's pointwise bound $\mathcal{M}_\alpha g(x) \le C\,(M_{\mathrm{HL}}((\mathcal{N}_0 g)^\theta)(x))^{1/\theta}$.
- `lintegral_grandMaximalOp_le_of_markov`: uniform $L^1$ and $L^2$ control of `grandMaximalOp μ α g` by `heatMaximalOp μ P g`.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for Uchiyama pointwise domination of the alpha-Hölder grand maximal function on Markov heat semigroups. (2 declarations; Wenming 1998; Coifman & Weiss 1977)

**Sources**: [Wenming 1998](https://doi.org/10.1007/bf02836925), *A maximal function characterization of Hardy spaces on spaces of homogeneous type*; [Coifman & Weiss 1977](https://doi.org/10.1090/s0002-9904-1977-14325-5), *Extensions of Hardy spaces and their use in analysis*; [Uchiyama 2001](https://doi.org/10.1007/978-4-431-67905-9), *Hardy Spaces on the Euclidean Space*; [Coifman & Weiss 1971](https://doi.org/10.1007/bfb0058946), *Analyse Harmonique Non-Commutative sur Certains Espaces Homogenes*


### $\alpha$-Hölder Grand Maximal Operator, Nets, and Lebesgue-Point Domination

`PaperLib.Analysis.SemigroupMultiplier.GrandMaximalOp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SemigroupMultiplier/GrandMaximalOp.lean) · 16 public theorems · 2 definitions · 835 lines

This module defines normalized $\alpha$-Hölder bump functions (`IsHolderBump`) and the uncentered $\alpha$-Hölder grand maximal operator `grandMaximalOp` on a pseudometric measure space, proves that its strict superlevel sets are open (hence it is Borel measurable), constructs countable maximal separated nets in separable spaces, proves the dyadic polynomial-tail bound against the Hardy–Littlewood maximal function, and establishes almost-everywhere Lebesgue-point domination $\|g(x)\|_e \le C\,\mathcal{M}_\alpha g(x)$ for $g \in L^1(\mu)$.

**Main declarations**

- `isDoublingMetricMeasure_of_isPolyDoubling`: bridges `IsPolyDoublingMeasure` + positive finite balls to `IsDoublingMetricMeasure`, yielding `SeparableSpace` and `SecondCountableTopology`.
- `IsHolderBump`, `isHolderBump_def`, `isHolderBump_iff`, `IsHolderBump.continuous`: normalized $\alpha$-Hölder test functions supported in an open ball $B(z, r)$.
- `grandMaximalOp`, `grandMaximalOp_def`, `le_grandMaximalOp`, `isOpen_lt_grandMaximalOp`, `measurable_grandMaximalOp`, `grandMaximalOp_congr_ae`, `grandMaximalOp_zero`, `grandMaximalOp_const_smul`: the uncentered $\alpha$-Hölder grand maximal operator.
- `tsum_rpow_le`: subadditivity $(\sum'_i a_i)^\theta \le \sum'_i a_i^\theta$ on $\mathbb{R}_{\ge 0}^\infty$ for $0 < \theta \le 1$.
- `exists_maximal_separated_net`: countable maximal $\delta$-separated nets in separable spaces.
- `lintegral_inv_poly_mul_le_maximalFunction`: dyadic annulus polynomial-tail bound against `TauCeti.maximalFunction`.
- `ae_enorm_le_grandMaximalOp`: almost-everywhere domination $\|g(x)\|_e \le C\,\mathcal{M}_\alpha g(x)$ for $g \in L^1(\mu)$ via radial tent functions and Lebesgue differentiation.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for normalized alpha-Hölder bump functions, the grand maximal operator, Borel measurability, and Lebesgue-point domination. (16 declarations; Macías & Segovia 1979; Macías & Segovia 1979)

**Sources**: [Macías & Segovia 1979](https://doi.org/10.1016/0001-8708(79)90013-6), *A decomposition into atoms of distributions on spaces of homogeneous type*; [Macías & Segovia 1979](https://doi.org/10.1016/0001-8708(79)90012-4), *Lipschitz functions on spaces of homogeneous type*; [Uchiyama 2001](https://doi.org/10.1007/978-4-431-67905-9), *Hardy Spaces on the Euclidean Space*; [Heinonen 2001](https://doi.org/10.1007/978-1-4613-0131-8), *Lectures on Analysis on Metric Spaces*


### Semigroup Hardy Space `H¹(A)` and `(μ, ω)`-Atoms

`PaperLib.Analysis.SemigroupMultiplier.HardyAtom` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SemigroupMultiplier/HardyAtom.lean) · 40 public theorems · 3 definitions · 1,387 lines

This module defines the semigroup Hardy space `H¹(A)` associated with a heat kernel `P_t(x, y)` on a metric measure space `(Y, dist, μ)`, together with the weighted `(μ, ω)`-atoms for an `A`-harmonic weight `ω`, the Doob `h`-transform bridge between `(μ, P)` and the Markov semigroup `(doobMeasure μ ω, doobKernel P ω)`, and the uniform `H¹(A)` bound on `(μ, ω)`-atoms.

**Main definitions**

- `MeasureTheory.eSemigroupHardyNorm`: extended Hardy norm `‖f‖_{H¹(A)} = ∫⁻ x, heatMaximalOp μ P f x ∂μ`.
- `MeasureTheory.MemSemigroupHardy`: membership predicate `f ∈ H¹(A) ↔ Integrable f μ ∧ eSemigroupHardyNorm μ P f < ⊤`.
- `MeasureTheory.IsWeightedHardyAtom`: weighted `(μ, ω)`-atom predicate requiring support in a ball `B = ball y₀ r` of positive finite measure, `eLpNorm a ∞ μ ≤ (μ B)⁻¹`, and weighted cancellation `∫ x, a x * (ω x : ℂ) ∂μ = 0`.

**Main results**

- Complete API for `eSemigroupHardyNorm`, `MemSemigroupHardy`, and `IsWeightedHardyAtom` (`_def`, `_iff`, `congr_ae`, `zero`, `neg`, `const_smul`, `add`, `sub`, `eLpNorm_one_le_one`, `memLp_two`, `eLpNorm_two_le`, `of_doobAtom`).
- `MeasureTheory.isBorelRegularMetricMeasure_doobMeasure`, `MeasureTheory.heatMaximalOp_doob`, `MeasureTheory.eSemigroupHardyNorm_doob_bounds`, `MeasureTheory.aemeasurable_heatMaximalOp_of_harmonicWeight`: Doob `h`-transform bridge.
- `MeasureTheory.eSemigroupHardyNorm_le_of_isWeightedHardyAtom`: every `(μ, ω)`-atom lies in `H¹(A)` with a uniform bound `eSemigroupHardyNorm μ P a ≤ ENNReal.ofReal C_atom` depending only on the structural constants `(d, C_d, C₁, c₁, C₂, c₂)` and the bounds `(c_ω, C_ω)` of `ω`.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for semigroup Hardy spaces H1(A), weighted (μ, ω)-atoms, and Doob h-transform Markov reductions. (40 declarations; Duong & Yan 2005; Hofmann & Mayboroda 2008)

**Sources**: [Duong & Yan 2005](https://doi.org/10.1090/s0894-0347-05-00496-0), *Duality of Hardy and BMO spaces associated with operators with heat kernel bounds*; [Hofmann & Mayboroda 2008](https://doi.org/10.1007/s00208-008-0295-3), *Hardy and BMO spaces associated to divergence form elliptic operators*; [Yang, Yang & Hu 2013](https://doi.org/10.1007/978-3-319-00825-7), *The Hardy Space H1 with Non-doubling Measures and Their Applications*; [Uchiyama 2001](https://doi.org/10.1007/978-4-431-67905-9), *Hardy Spaces on the Euclidean Space*


### Sharp Spectral Multiplier Theorem on Semigroup Hardy Spaces `H¹(A)`

`PaperLib.Analysis.SemigroupMultiplier.HardyMultiplier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SemigroupMultiplier/HardyMultiplier.lean) · 5 public theorems · 2 definitions · 1,478 lines

This file establishes the weighted Hölder exterior-ball kernel estimate, the uniform `(μ, ω)`-atom `H¹(A)` bound, and the sharp spectral multiplier theorem on semigroup Hardy spaces `H¹(A)`.

**Main declarations**

- `MeasureTheory.exists_setLIntegral_iSup_enorm_heatMultiplierKernel_div_sub_le`, `MeasureTheory.exists_setIntegral_iSup_heatMultiplierKernel_div_sub_le`: weighted `L¹` Hölder kernel difference estimate for `M_t(x, y) / ω(y) - M_t(x, z) / ω(z)` (`lintegral` and Bochner `integral` forms).
- `MeasureTheory.exists_eSemigroupHardyNorm_spectralMultiplierOnPos_atom_le`: uniform `H¹(A)` bound on `(μ, ω)`-atoms for spectral multipliers `m(A)` satisfying `(S_q)` with `β > d / 2`.
- `MeasureTheory.exists_eSemigroupHardyNorm_spectralMultiplierOnPos_le`, `MeasureTheory.exists_eSemigroupHardyNorm_spectralMultiplierOnPos_le_of_bijectiveBallVolume`: boundedness of `m(A)` on `H¹(A) ∩ L²(μ)` with linear dependence on `scaleSobolevNorm`.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for weighted Hölder exterior-ball kernel estimates, uniform atomic bounds, and sharp spectral multipliers on H1(A). (5 declarations; Duong & Yan 2005; Thinh Duong, Maati Ouhabaz & Sikora 2002)

**Sources**: [Duong & Yan 2005](https://doi.org/10.1090/s0894-0347-05-00496-0), *Duality of Hardy and BMO spaces associated with operators with heat kernel bounds*; [Thinh Duong, Maati Ouhabaz & Sikora 2002](https://doi.org/10.1016/s0022-1236(02)00009-5), *Plancherel-type estimates and sharp spectral multipliers*; [Yang, Yang & Hu 2013](https://doi.org/10.1007/978-3-319-00825-7), *The Hardy Space H1 with Non-doubling Measures and Their Applications*; [Davies 1989](https://doi.org/10.1017/cbo9780511566158), *Heat Kernels and Spectral Theory*


### Atomic Decomposition of Semigroup Hardy Spaces `H¹(A)`

`PaperLib.Analysis.SemigroupMultiplier.HardySpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SemigroupMultiplier/HardySpace.lean) · 10 public theorems · 1 definitions · 856 lines

This module establishes the full atomic characterization of the semigroup Hardy space `H¹(A)` associated with a symmetric heat semigroup `(P_t)_{t > 0}` on a polynomial doubling metric measure space `(Y, dist, μ)` satisfying upper and lower Gaussian bounds `(D)`, `(UG)`, `(LG)` and admitting a strictly positive bounded `A`-harmonic weight `ω` (`IsHarmonicWeight μ P ω`).

**Main Declarations**

- `MeasureTheory.exists_weightedAtomicDecomp_of_memSemigroupHardy`: **Theorem 2.4** (Dziubański–Preisner 2017, Theorem 1) — atomic decomposition of `H¹(A)` into `(μ, ω)`-atoms with simultaneous `μ`-a.e., `L¹(μ)`, and (for `f ∈ H¹(A) ∩ L²(μ)`) `L²(μ)` convergence and two-sided norm equivalence `C⁻¹ * ‖f‖_{H¹(A)} ≤ ∑' n, ‖λ_n‖ₑ ≤ C * ‖f‖_{H¹(A)}`.
- `MeasureTheory.exists_weightedAtomicDecomp_of_bijectiveBallVolume`: convenience form under the bijective-ball-volume condition `(Y)` (`HasBijectiveBallVolume μ`).
- `MeasureTheory.eLpNorm_one_le_mul_eSemigroupHardyNorm`: continuous embedding `H¹(A) ↪ L¹(μ)`.
- `MeasureTheory.MemSemigroupHardy.integral_mul_eq_zero`: weighted cancellation `∫ x, f x * (ω x : ℂ) ∂μ = 0` for every `f ∈ H¹(A)`.
- `MeasureTheory.eSemigroupHardyNorm_map_le_of_atoms` and `MeasureTheory.eSemigroupHardyNorm_map_le_of_atoms_integrable`: uniform-atom-bound criterion extending a bounded `L²(μ)` linear operator with uniform `H¹(A)` control on `(μ, ω)`-atoms to all of `H¹(A) ∩ L²(μ)`.
- `MeasureTheory.haarAtom`, `MeasureTheory.isWeightedHardyAtom_haarAtom`, `MeasureTheory.memSemigroupHardy_realGaussianKernel_haarAtom`, `MeasureTheory.not_memSemigroupHardy_realGaussianKernel_unitIndicator`: concrete positive and negative witnesses on `(ℝ, volume)` with `realGaussianKernel` and `ω ≡ 1`.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for full atomic characterization of semigroup Hardy spaces H1(A) under Gaussian heat-kernel bounds. (10 declarations; Duong & Yan 2005; Hofmann & Mayboroda 2008; Wilson 1985)

**Sources**: [Duong & Yan 2005](https://doi.org/10.1090/s0894-0347-05-00496-0), *Duality of Hardy and BMO spaces associated with operators with heat kernel bounds*; [Hofmann & Mayboroda 2008](https://doi.org/10.1007/s00208-008-0295-3), *Hardy and BMO spaces associated to divergence form elliptic operators*; [Wilson 1985](https://doi.org/10.2140/pjm.1985.116.201), *On the atomic decomposition for Hardy spaces*; [Uchiyama 2001](https://doi.org/10.1007/978-4-431-67905-9), *Hardy Spaces on the Euclidean Space*; [Yang, Yang & Hu 2013](https://doi.org/10.1007/978-3-319-00825-7), *The Hardy Space H1 with Non-doubling Measures and Their Applications*


### Bounded `P`-Harmonic Weights, Doob `h`-Transform, and Hölder Kernel Estimates

`PaperLib.Analysis.SemigroupMultiplier.HarmonicWeight` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SemigroupMultiplier/HarmonicWeight.lean) · 48 public theorems · 4 definitions · 1,470 lines

Flags: 1 formalization caveat

Existence and uniqueness of a bounded positive `P`-harmonic weight `ω` for symmetric heat kernels satisfying polynomial volume doubling, upper and lower Gaussian bounds, joint measurability, a.e. Chapman–Kolmogorov `HasChapmanKolmogorov`, and positive finite ball volumes, together with the Doob `h`-transform Markov kernel, weighted pointwise and `L¹` Hölder regularity estimates, and concrete examples and sharpness counterexamples on `(ℝ, volume)`.

**Main declarations**

- `MeasureTheory.IsHarmonicWeight`: predicate for a measurable function `ω : Y → ℝ` bounded above and away from `0` satisfying `∫ y, P t x y * ω y ∂μ = ω x` for all `t > 0` and `x : Y`.
- `MeasureTheory.exists_isHarmonicWeight_normalized`, `MeasureTheory.exists_isHarmonicWeight`: direct Cauchy construction `ω(x) = lim_{t → ∞} heatMass μ P t x / heatMass μ P t x₀` using `oscillation_decay_holder` (no Arzelà–Ascoli, compactness, or separability required).
- `MeasureTheory.isHarmonic_ratio_eq_const`, `MeasureTheory.isHarmonicWeight_unique_up_to_pos_scalar`, `MeasureTheory.isHarmonicWeight_unique_of_eq_at`: Liouville rigidity and uniqueness of `ω` up to positive scaling.
- `MeasureTheory.doobMeasure`, `MeasureTheory.doobKernel`: Doob `h`-transform weighted measure `dμ̃ = ω² dμ` and Markov kernel `P̃_t(x, y) = P_t(x, y) / (ω(x) ω(y))`, preserving symmetry, joint measurability, Markov property (`∫ P̃_t(x, y) dμ̃(y) = 1`), `(D)`, `(UG)`, `(LG)`, and both a.e. and pointwise Chapman–Kolmogorov.
- `MeasureTheory.regKernel` propagation, `MeasureTheory.IsHarmonicWeight.holder_regKernel_div`, `MeasureTheory.IsHarmonicWeight.holder_kernel_div_ae`, `MeasureTheory.IsHarmonicWeight.holder_kernel_div`: pointwise weighted Hölder regularity for `regKernel μ P t x y / ω y` everywhere (and for `P t x y / ω y` a.e. under `HasChapmanKolmogorov` and everywhere under `HasPointwiseChapmanKolmogorov`).
- `MeasureTheory.IsHarmonicWeight.lintegral_abs_sub_kernel_div_le`, `MeasureTheory.IsHarmonicWeight.integral_abs_sub_kernel_div_le`: `L¹` Hölder continuity `∫ |P_t(x, y)/ω(y) - P_t(x, z)/ω(z)| dμ(x) ≤ C (dist y z / √t)^γ` under only a.e. `HasChapmanKolmogorov`.
- `MeasureTheory.perturbedGaussianKernel`: concrete counterexample on `(ℝ, volume)` showing that pointwise `holder_kernel_div` fails if `HasPointwiseChapmanKolmogorov` is weakened to a.e. `HasChapmanKolmogorov`.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for bounded A-harmonic weights, Doob h-transforms, and Hölder heat-kernel regularity on homogeneous-type spaces. (48 declarations; Davies 1987; van den Berg 1990)

**Sources**: [Davies 1987](https://doi.org/10.2307/2374577), *Explicit Constants for Gaussian Upper Bounds on Heat Kernels*; [van den Berg 1990](https://doi.org/10.1016/0022-1236(90)90106-u), *Gaussian bounds for the Dirichlet heat kernel*; [Davies 1989](https://doi.org/10.1017/cbo9780511566158), *Heat Kernels and Spectral Theory*; [Saloff-Coste 2001](https://doi.org/10.1017/cbo9780511549762), *Aspects of Sobolev-Type Inequalities*


### Heat Semigroup Maximal Operator Estimates

`PaperLib.Analysis.SemigroupMultiplier.HeatMaximal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SemigroupMultiplier/HeatMaximal.lean) · 10 public theorems · 1 definitions · 470 lines

Pointwise domination, weak-type `(1, 1)`, and strong-type `(p, p)` (`1 < p ≤ ∞`) bounds for the maximal operator associated with a heat kernel satisfying polynomial volume doubling `(D)` and the upper Gaussian bound `(UG)`, deduced from `TauCeti.maximalFunction` and `PaperLib.Analysis.MetricMeasure.MaximalFunction`.

**Main declarations**

- `MeasureTheory.heatMaximalOp`: the extended-nonnegative maximal operator `x ↦ ⨆ t > 0, ‖∫ y, (P t x y : ℂ) * f y ∂μ‖ₑ`.
- `PaperLib.MeasureTheory.HasUpperGaussianBound.lintegral_abs_mul_enorm_le_maximalFunction`: uniform dyadic annuli domination of `∫⁻ y, |P t x y| * ‖f y‖ₑ ∂μ` by `C_m * TauCeti.maximalFunction μ f x`.
- `PaperLib.MeasureTheory.HasUpperGaussianBound.heatMaximalOp_le_maximalFunction`: pointwise domination `heatMaximalOp μ P f x ≤ ENNReal.ofReal C_m * TauCeti.maximalFunction μ f x`.
- `PaperLib.MeasureTheory.HasUpperGaussianBound.mul_measure_lt_heatMaximalOp_le`: weak-type `(1, 1)` inequality on separable opens-measurable spaces.
- `PaperLib.MeasureTheory.HasUpperGaussianBound.lintegral_rpow_heatMaximalOp_le`: strong-type `(p, p)` lower Lebesgue integral bound for `1 < p < ∞`.
- `PaperLib.MeasureTheory.HasUpperGaussianBound.heatMaximalOp_le_eLpNormEssSup`: `L^∞` endpoint bound.
- `PaperLib.MeasureTheory.HasUpperGaussianBound.eLpNorm_heatMaximalOp_le`: strong-type `(p, p)` `eLpNorm` bound for `1 < p ≤ ∞` under `AEStronglyMeasurable (heatMaximalOp μ P f) μ`.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for pointwise, weak-type (1,1), and strong-type (p,p) bounds for heat semigroup maximal operators. (10 declarations; Davies 1987; Sawyer 1986)

**Sources**: [Davies 1987](https://doi.org/10.2307/2374577), *Explicit Constants for Gaussian Upper Bounds on Heat Kernels*; [Sawyer 1986](https://doi.org/10.1090/s0002-9947-1986-0849466-0), *Weighted inequalities for the one-sided Hardy-Littlewood maximal functions*; [Davies 1989](https://doi.org/10.1017/cbo9780511566158), *Heat Kernels and Spectral Theory*; [Grigor’yan 2012](https://doi.org/10.1090/amsip/047), *Heat Kernel and Analysis on Manifolds*


### Complex Heat Semigroup Integral Operator and Time Continuity

`PaperLib.Analysis.SemigroupMultiplier.HeatOp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SemigroupMultiplier/HeatOp.lean) · 19 public theorems · 1 definitions · 767 lines

Foundational operator-level properties of the complex heat integral operator `heatOp μ P t f x = ∫ y, (P t x y : ℂ) * f y ∂μ` for symmetric heat kernels satisfying polynomial volume doubling `(D)`, upper and lower Gaussian bounds `(UG)` and `(LG)`, joint measurability, a.e. Chapman–Kolmogorov `HasChapmanKolmogorov`, and positive finite ball volumes.

**Main declarations**

- `MeasureTheory.IsPolyDoublingMeasure.isDoublingMetricMeasureWith`, `MeasureTheory.IsPolyDoublingMeasure.isDoublingMetricMeasure`.
- `MeasureTheory.heatOp`, `MeasureTheory.heatOp_eq_regKernel`, `MeasureTheory.heatMaximalOp_eq_regKernel`, `MeasureTheory.integral_regKernel_eq_one_of_markov`, `MeasureTheory.norm_heatOp_le`, `MeasureTheory.integrable_heatOp`, `MeasureTheory.heatOp_add`, `MeasureTheory.integrable_regKernel_mul`.
- `MeasureTheory.holder_regKernel_left_of_markov`, `MeasureTheory.lintegral_regKernel_mul_poly_le`, `MeasureTheory.continuousWithinAt_Ioi_heatOp_of_markov`, `MeasureTheory.heatMaximalOp_eq_iSup_rat_of_markov`, `MeasureTheory.aemeasurable_heatMaximalOp_of_markov`.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for complex heat semigroup integral operators, L2-norm contractions, and time continuity. (19 declarations; Davies 1987; Duong & McIntosh 1999)

**Sources**: [Davies 1987](https://doi.org/10.2307/2374577), *Explicit Constants for Gaussian Upper Bounds on Heat Kernels*; [Duong & McIntosh 1999](https://doi.org/10.4171/rmi/255), *Singular integral operators with non-smooth kernels on irregular domains*; [Davies 1989](https://doi.org/10.1017/cbo9780511566158), *Heat Kernels and Spectral Theory*; [Pazy 1983](https://doi.org/10.1007/978-1-4612-5561-1), *Semigroups of Linear Operators and Applications to Partial Differential Equations*


### Duong–McIntosh Semigroup Hörmander Exterior-Ball `L¹` Estimate

`PaperLib.Analysis.SemigroupMultiplier.HormanderEstimate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SemigroupMultiplier/HormanderEstimate.lean) · 3 public theorems · 0 definitions · 854 lines

This file establishes the Duong–McIntosh semigroup Hörmander exterior-ball `L¹` estimate for the spectral multiplier `m(A) = spectralMultiplierOnPos E m` on a space of homogeneous type `(Y, dist, μ)` satisfying polynomial volume doubling `(D)`, upper Gaussian heat kernel bounds `(UG)`, and the scale-invariant Plancherel condition `(P_q)`: for `β > d / 2`, there exists `C_DM > 0` depending only on `(d, C_d, C, c, C_P, q, β)` such that for every measurable `m : ℝ → ℂ` satisfying `(S_q)`, every ball `ball y r` (`r > 0`), and every `b : Lp ℂ 2 μ` vanishing a.e. outside `ball y r`, `∫⁻ x in (ball y (2 * r))ᶜ, ‖m(A) (b - P_{r²} b) x‖ₑ ∂μ ≤ C_DM · M · ∫⁻ z, ‖b z‖ₑ ∂μ`.

**Main declarations**

- `MeasureTheory.semigroupOp_integral_eq_heatMultiplierKernel_ae`: kernel representation of `semigroupOp E (t : ℂ) (E.integral m f)` via `heatMultiplierKernel E P R m t`.
- `MeasureTheory.exists_setLIntegral_integral_sub_semigroupOp_le`: single-scale Duong–McIntosh exterior-ball `L¹` bound for bounded Borel multipliers supported in `[R / 2, 2 R]`.
- `MeasureTheory.exists_setLIntegral_spectralMultiplierOnPos_sub_semigroupOp_le`: global Duong–McIntosh semigroup Hörmander exterior-ball `L¹` estimate under `(S_q)` (`β > d / 2`).

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for Duong-McIntosh semigroup Hörmander exterior-ball L1 kernel estimates for spectral multipliers. (3 declarations; Duong & McIntosh 1999; Thinh Duong, Maati Ouhabaz & Sikora 2002)

**Sources**: [Duong & McIntosh 1999](https://doi.org/10.4171/rmi/255), *Singular integral operators with non-smooth kernels on irregular domains*; [Thinh Duong, Maati Ouhabaz & Sikora 2002](https://doi.org/10.1016/s0022-1236(02)00009-5), *Plancherel-type estimates and sharp spectral multipliers*; [Journé 1983](https://doi.org/10.1007/bfb0061458), *Calderón-Zygmund Operators, Pseudo-Differential Operators and the Cauchy Integral of Calderón*; [Coifman & Weiss 1971](https://doi.org/10.1007/bfb0058946), *Analyse Harmonique Non-Commutative sur Certains Espaces Homogenes*


### Exterior-Ball L¹ Kernel Estimates for Spectral Multipliers

`PaperLib.Analysis.SemigroupMultiplier.KernelEstimate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SemigroupMultiplier/KernelEstimate.lean) · 6 public theorems · 0 definitions · 502 lines

This file proves the `L¹` exterior-ball decay estimates (Proposition 2.8, part 1, and `(2.15)`) for the maximal heat-multiplier kernels `M_t(x, y)` and `M̃_{t, R}(x, y)` from the weighted `L²` estimate in `WeightedKernelEstimate.lean`.

**Main results**

- `MeasureTheory.setLIntegral_compl_ball_poly_decay_le`: polynomial-decay exterior-ball integral on a polynomial doubling metric measure space.
- `MeasureTheory.exists_setLIntegral_iSup_enorm_weighted_compl_ball_le`, `MeasureTheory.exists_setLIntegral_iSup_enorm_heatMultiplierKernel_compl_ball_le`, `MeasureTheory.exists_setIntegral_iSup_heatMultiplierKernel_compl_ball_le`, `MeasureTheory.exists_setLIntegral_iSup_enorm_tildeMultiplierKernel_compl_ball_le`, `MeasureTheory.exists_setIntegral_iSup_tildeMultiplierKernel_compl_ball_le`: `L¹` exterior-ball decay estimates for `M_t` and `M̃_{t, R}` (`\label{prop:sm-main1}`, `\label{est_Mtilde}`).

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for exterior-ball L1 decay estimates for maximal heat-multiplier kernels M_t and tilde-M_{t, R}. (6 declarations; Thinh Duong, Maati Ouhabaz & Sikora 2002; Duong & McIntosh 1999)

**Sources**: [Thinh Duong, Maati Ouhabaz & Sikora 2002](https://doi.org/10.1016/s0022-1236(02)00009-5), *Plancherel-type estimates and sharp spectral multipliers*; [Duong & McIntosh 1999](https://doi.org/10.4171/rmi/255), *Singular integral operators with non-smooth kernels on irregular domains*; [Davies 1989](https://doi.org/10.1017/cbo9780511566158), *Heat Kernels and Spectral Theory*; [Saloff-Coste 2001](https://doi.org/10.1017/cbo9780511549762), *Aspects of Sobolev-Type Inequalities*


### Proof-Free Heat Kernel Slices and Joint Kernel Measurability

`PaperLib.Analysis.SemigroupMultiplier.KernelMeasurability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SemigroupMultiplier/KernelMeasurability.lean) · 7 public theorems · 2 definitions · 649 lines

Flags: 1 formalization caveat

Provides the proof-free `Lp ℂ 2 μ` heat kernel slice `MeasureTheory.kernelSliceLp` and proves exact joint measurability on `Y × Y` of `(x, y) ↦ ⟪kernelSliceLp μ P s x, T (kernelSliceLp μ P s y)⟫_ℂ` for any bounded linear operator `T` on `Lp ℂ 2 μ` under `(D)`, `(UG)`, and `IsSemigroupKernel`, without assuming `[BorelSpace Y]` or `[SeparableSpace Y]`.

**Main definitions and results**

- `MeasureTheory.kernelSliceLp`: canonical `Lp ℂ 2 μ` slice `x ↦ (P t x y : ℂ)` (defaulting to `0` when not in `L²(μ)`), agreeing with `realKernelLp` under `(D)`, `(UG)`, and `IsSemigroupKernel`.
- `MeasureTheory.measurable_uncurry_inner_kernelSliceLp`: exact joint measurability of `(x, y) ↦ ⟪kernelSliceLp μ P s x, T (kernelSliceLp μ P s y)⟫_ℂ` on `Y × Y`.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for L2 heat-kernel slices and joint measurability of heat-multiplier kernel pairings. (7 declarations; Thinh Duong, Maati Ouhabaz & Sikora 2002; Duong & McIntosh 1999)

**Sources**: [Thinh Duong, Maati Ouhabaz & Sikora 2002](https://doi.org/10.1016/s0022-1236(02)00009-5), *Plancherel-type estimates and sharp spectral multipliers*; [Duong & McIntosh 1999](https://doi.org/10.4171/rmi/255), *Singular integral operators with non-smooth kernels on irregular domains*; [Davies 1989](https://doi.org/10.1017/cbo9780511566158), *Heat Kernels and Spectral Theory*; [Weidmann 1980](https://doi.org/10.1007/978-1-4612-6027-1), *Linear Operators in Hilbert Spaces*


### Pointwise Chapman–Kolmogorov, Heat Mass, and Canonical Kernel Regularization

`PaperLib.Analysis.SemigroupMultiplier.KernelRegularization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SemigroupMultiplier/KernelRegularization.lean) · 26 public theorems · 3 definitions · 763 lines

Kernel regularization and semigroup propagation infrastructure for symmetric integral kernels satisfying polynomial volume doubling `(D)`, upper and lower Gaussian bounds `(UG)` and `(LG)`, and the a.e. Chapman–Kolmogorov identity `HasChapmanKolmogorov`.

**Main declarations**

- `MeasureTheory.HasPointwiseChapmanKolmogorov`: pointwise everywhere Chapman–Kolmogorov identity `P (s + t) x y = ∫ w, P s x w * P t w y ∂μ`, together with its bridge to `HasChapmanKolmogorov`.
- `MeasureTheory.heatMass`: total heat kernel mass `t x ↦ ∫ y, P t x y ∂μ`, with uniform positive lower bound `le_heatMass`, finite upper bound `exists_heatMass_le`, measurability `measurable_heatMass`, and pointwise semigroup propagation `heatMass_add` under only a.e. `HasChapmanKolmogorov`.
- `MeasureTheory.integral_kernel_mul_integral_kernel_mul`: Fubini–Chapman–Kolmogorov identity `∫ w, P s x w * (∫ y, P t w y * v y ∂μ) ∂μ = ∫ y, P (s + t) x y * v y ∂μ` for bounded measurable `v`.
- `MeasureTheory.regKernel`: canonical regularized kernel `t x y ↦ ∫ w, P (t / 2) x w * P (t / 2) w y ∂μ`, which is symmetric, nonnegative, split-invariant, equals `P` `μ`-almost everywhere in `x` (and everywhere under `HasPointwiseChapmanKolmogorov`), obeys pointwise semigroup propagation `regKernel_add`, and satisfies a pointwise upper Gaussian bound `regKernel_le_gaussian`.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for pointwise Chapman-Kolmogorov identities, total heat mass bounds, and canonical heat-kernel regularization. (26 declarations; Davies 1987; van den Berg 1990)

**Sources**: [Davies 1987](https://doi.org/10.2307/2374577), *Explicit Constants for Gaussian Upper Bounds on Heat Kernels*; [van den Berg 1990](https://doi.org/10.1016/0022-1236(90)90106-u), *Gaussian bounds for the Dirichlet heat kernel*; [Davies 1989](https://doi.org/10.1017/cbo9780511566158), *Heat Kernels and Spectral Theory*; [Grigor’yan 2012](https://doi.org/10.1090/amsip/047), *Heat Kernel and Analysis on Manifolds*


### Littlewood–Paley Shells and Off-Ball Complex Heat Kernel Decay

`PaperLib.Analysis.SemigroupMultiplier.LittlewoodPaleyKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SemigroupMultiplier/LittlewoodPaleyKernel.lean) · 15 public theorems · 5 definitions · 1,044 lines

Analytical infrastructure supporting the weighted `L²` spectral multiplier kernel estimates (`KernelEstimate`) and the Duong–Ouhabaz–Sikora weak-type `(1, 1)` multiplier theorem (`WeakTypeMultiplier`):

- `MeasureTheory.lintegral_sq_complexKernel_compl_ball_mul_weight_le`: super-exponential off-ball weighted `L²` complex heat kernel decay for frequencies `|ξ| ≤ 4 · 2^{l (1 + α) / 2}` outside `B(y, 2^{l α} / √R)`.
- `TemperedDistribution.besselPotentialNorm_conj`: invariance of `besselPotentialNorm` under pointwise complex conjugation for all `1 ≤ q ≤ ∞` and `β : ℝ`.
- `TemperedDistribution.lpBump`, `TemperedDistribution.lpFreqSchwartz`, `TemperedDistribution.lpShell`: smooth inhomogeneous Littlewood–Paley frequency shells on `ℝ`, with `L^q` geometric decay (`exists_eLpNorm_lpShell_le_besselPotentialNorm`), `L^q` embedding (`exists_eLpNorm_le_besselPotentialNorm`), `L^q` convergence of partial sums (`tendsto_eLpNorm_sum_lpShell_sub`), `L¹` Fourier norm bounds (`exists_lintegral_enorm_fourier_lpShell_le`), and uniform-norm smooth approximations (`exists_lpSmoothApprox_besselPotentialNorm_le`).

**Public declarations** (extracted from source; the module docstring lists none)

`lintegral_sq_complexKernel_compl_ball_mul_weight_le`, `besselPotentialNorm_conj`, `lpBump`, `lpFreqSchwartz`, `lpFreqSchwartz_apply`, `lpFreqSchwartz_eq_zero_of_le_abs`, `lpShell`, `lpShell_def`, `lpShell_continuous`, `lpShell_bounded`, `lpShell_integrable`, `fourier_lpShell_eq`, `fourier_lpShell_eq_zero_of_le_abs`, `exists_eLpNorm_lpShell_le_besselPotentialNorm`, `tendsto_eLpNorm_sum_lpShell_sub`, `exists_eLpNorm_le_besselPotentialNorm`, `exists_lintegral_enorm_fourier_lpShell_le`, `exists_lpSmoothApprox_besselPotentialNorm_le`

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for Littlewood-Paley frequency shells and super-exponential off-ball complex heat-kernel decay estimates. (15 declarations; Han & Sawyer 1994; Gong & Yan 2012)

**Sources**: [Han & Sawyer 1994](https://doi.org/10.1090/memo/0530), *Littlewood-Paley theory on spaces of homogeneous type and the classical function spaces*; [Gong & Yan 2012](https://doi.org/10.1007/s12220-012-9359-4), *Littlewood–Paley and Spectral Multipliers on Weighted L p Spaces*; [Davies 1989](https://doi.org/10.1017/cbo9780511566158), *Heat Kernels and Spectral Theory*; [Coifman & Weiss 1971](https://doi.org/10.1007/bfb0058946), *Analyse Harmonique Non-Commutative sur Certains Espaces Homogenes*


### Multiscale Dobrushin Oscillation Contraction for Gaussian Heat Kernels

`PaperLib.Analysis.SemigroupMultiplier.Oscillation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SemigroupMultiplier/Oscillation.lean) · 2 public theorems · 0 definitions · 884 lines

This file establishes multiscale oscillation contraction for ratios `f t / g t` of caloric solutions propagated by a symmetric heat kernel `P` satisfying polynomial volume doubling `(D)`, upper and lower Gaussian bounds `(UG)` and `(LG)`, joint measurability, and positive finite ball volumes.

**Main declarations**

- `MeasureTheory.oscillation_decay_dyadic`: dyadic multiscale oscillation contraction `|f t x / g t x - f t y / g t y| ≤ ρ ^ k * G` for `x, y ∈ ball z₀ (L⁻¹ ^ k * √t)`, proved via strong induction on `k` and the Dobrushin coupling inequality for normalized probability densities `q_s(x, w) = P s x w * g τ w / ∫ P s x u * g τ u dμ`, requiring neither separability nor Arzelà–Ascoli compactness.
- `MeasureTheory.oscillation_decay_holder`: continuous Hölder oscillation modulus `|f t x / g t x - f t y / g t y| ≤ C_osc * (dist x y / √t) ^ γ * G` for all `t > 0` and all `x, y : Y`, with constants `γ, C_osc > 0` depending only on `d, C_d, C₁, c₁, C₂, c₂, a_lo, a_hi`.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for multiscale Dobrushin oscillation contraction for caloric solution ratios under two-sided Gaussian bounds. (2 declarations; Stroock & Zegarlinski 1992; Davies 1987)

**Sources**: [Stroock & Zegarlinski 1992](https://doi.org/10.1007/bf02101094), *The equivalence of the logarithmic Sobolev inequality and the Dobrushin-Shlosman mixing condition*; [Davies 1987](https://doi.org/10.2307/2374577), *Explicit Constants for Gaussian Upper Bounds on Heat Kernels*; [Saloff-Coste 2001](https://doi.org/10.1017/cbo9780511549762), *Aspects of Sobolev-Type Inequalities*; [Grigor’yan 2012](https://doi.org/10.1090/amsip/047), *Heat Kernel and Analysis on Manifolds*


### Phased-Permutation Decomposition and Matrix Coifman–Weiss Transference

`PaperLib.Analysis.SemigroupMultiplier.PhasedPermTransference` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SemigroupMultiplier/PhasedPermTransference.lean) · 3 public theorems · 13 definitions · 1,069 lines

This module proves Birkhoff-type phased-permutation decompositions for complex doubly substochastic matrices and unweighted and weighted Coifman–Weiss transference bounds for the total discrete Mellin kernel `mellinTotalKernel u N` ($1 < q \le 2$):

1. **Phased-permutation decomposition**: padding a complex $n \times n$ matrix $M$ with $\sum_j |M_{ij}| \le 1$ and $\sum_i |M_{ij}| \le 1$ into a real doubly stochastic block matrix on $n \oplus n$, applying `exists_eq_sum_perm_of_mem_doublyStochastic`, extending each partial match to a permutation $\pi \in \mathrm{Perm}(n)$, and splitting unmatched rows with $\pm 1$ diagonal phases.
2. **Unweighted matrix Coifman–Weiss transference**: propagating a finite cocycle on $\mathrm{Fin}\,(R + N) \to \Gamma$, applying Jensen's inequality in $\ell^q$, and letting $R \to \infty$ transfers `eLpNorm_mellinTotalConv_le` to $\sum_{k=0}^N a_{u,N}(k) M^k$.
3. **Weighted matrix transference**: replicating rationalized positive weights $w_i > 0$ and passing to the limit $\delta \to 0^+$ extends the matrix bound to weighted $\ell^q(n, w)$.

**Main declarations**

- `Matrix.exists_convex_phasedPerm_of_doublySubstochastic`: convex combination of phased permutation matrices representing any complex doubly substochastic matrix.
- `MeasureTheory.norm_pow_mellinTotalConv_matrix_le`: unweighted $\ell^q(n)$ polynomial bound for `mellinTotalKernel u N` ($1 < q \le 2$).
- `MeasureTheory.norm_pow_mellinTotalConv_weightedMatrix_le`: weighted $\ell^q(n, w)$ matrix polynomial bound ($1 < q \le 2$).

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for Birkhoff-type phased-permutation decompositions and weighted matrix Coifman-Weiss transference. (3 declarations; Landau & Streater 1993; Brualdi & Gibson 1977; Horn 1954)

**Sources**: [Landau & Streater 1993](https://doi.org/10.1016/0024-3795(93)90274-r), *On Birkhoff's theorem for doubly stochastic completely positive maps of matrix algebras*; [Brualdi & Gibson 1977](https://doi.org/10.1016/0097-3165(77)90051-6), *Convex polyhedra of doubly stochastic matrices. I. Applications of the permanent function*; [Horn 1954](https://doi.org/10.2307/2372705), *Doubly Stochastic Matrices and the Diagonal of a Rotation Matrix*; [Coifman & Weiss 1971](https://doi.org/10.1007/bfb0058946), *Analyse Harmonique Non-Commutative sur Certains Espaces Homogenes*; [Hytönen, van Neerven, Veraar & Weis 2016](https://doi.org/10.1007/978-3-319-48520-1), *Analysis in Banach Spaces*


### Spectral Multiplier Kernels, Condition `(P_q)`, and Scale-Invariant Sobolev Norm `(S_q)`

`PaperLib.Analysis.SemigroupMultiplier.PlancherelCondition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SemigroupMultiplier/PlancherelCondition.lean) · 33 public theorems · 9 definitions · 1,205 lines

Flags: 2 formalization caveats

Develops the canonical pointwise spectral multiplier heat kernels `M_t(x, y)` and `M̃_{t, R}(x, y)`, their exact pointwise factorization and Fourier / time-derivative representations, the scale-invariant Plancherel condition `(P_q)`, and the scale-invariant Sobolev condition `(S_q)`.

**Main definitions and results**

- `MeasureTheory.weightedMultiplierSymbol`, `MeasureTheory.multiplierDampSymbol`, `MeasureTheory.multiplierKernelLp`, `MeasureTheory.scaledHeatKernel`, `MeasureTheory.heatMultiplierKernel`, `MeasureTheory.tildeMultiplierKernel`: canonical proof-free `L²` and continuous-in-`t ≥ 0` pointwise spectral multiplier kernels, exact joint measurability (`measurable_iSup_enorm_scaledHeatKernel`), exact pointwise factorization `M_t(x, y) = ∫ u, M̃_{t, R}(x, u) P_{R⁻¹}(u, y) dμ(u)` (`heatMultiplierKernel_eq_integral_tildeMultiplierKernel`), Fourier representation (`scaledHeatKernel_eq_integral_fourier`), and time-derivative integral formula (`heatMultiplierKernel_zero_sub_eq_integral`).
- `MeasureTheory.HasScalePlancherelBound`: scale-invariant Plancherel condition `(P_q)` (`\label{def:sm-plancherel-cond}`), implying absolute continuity of `E` on `(0, ∞)` (`HasScalePlancherelBound.proj_eq_zero_of_volume_eq_zero`) and the `L²` maximal kernel bound (`HasScalePlancherelBound.lintegral_sq_iSup_enorm_heatMultiplierKernel_le`).
- `MeasureTheory.scaleSobolevNorm`, `MeasureTheory.HasScaleSobolevBound`: scale-invariant Sobolev condition `(S_q)`.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for pointwise spectral multiplier heat kernels, scale-invariant Plancherel condition (P_q), and Sobolev norms (S_q). (33 declarations; Thinh Duong, Maati Ouhabaz & Sikora 2002; Alexopoulos 1994)

**Sources**: [Thinh Duong, Maati Ouhabaz & Sikora 2002](https://doi.org/10.1016/s0022-1236(02)00009-5), *Plancherel-type estimates and sharp spectral multipliers*; [Alexopoulos 1994](https://doi.org/10.1090/s0002-9939-1994-1172944-4), *Spectral multipliers on Lie groups of polynomial growth*; [Davies 1989](https://doi.org/10.1017/cbo9780511566158), *Heat Kernels and Spectral Theory*; [Saloff-Coste 2001](https://doi.org/10.1017/cbo9780511549762), *Aspects of Sobolev-Type Inequalities*


### Polynomial Volume Doubling, Bijective Ball Volume, and Gaussian Tail Integrals

`PaperLib.Analysis.SemigroupMultiplier.PolyDoubling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SemigroupMultiplier/PolyDoubling.lean) · 34 public theorems · 2 definitions · 588 lines

Foundational metric-measure estimates for spaces of homogeneous type supporting semigroup multiplier theory:

- `MeasureTheory.IsPolyDoublingMeasure`: polynomial volume doubling `(D)` with homogeneous dimension `d > 0` and constant `C > 0`, bridged in both directions with `MeasureTheory.IsDoublingMeasureWith` and quantitative relative ball-volume comparison across centers and scales.
- `MeasureTheory.HasBijectiveBallVolume`: condition `(Y)` asserting that `r ↦ μ(B(x, r))` is a bijection `(0, ∞) → (0, ∞)` in `ℝ≥0∞`, yielding `μ univ = ∞`, `NullSingletonClass μ`, and finite positive ball volumes.
- `MeasureTheory.poly_mul_exp_neg_sq_le`: universal bound `(1 + u)^α exp(-a u²) ≤ M`.
- `MeasureTheory.lintegral_poly_mul_exp_le`, `MeasureTheory.setLIntegral_compl_ball_exp_le`: dyadic-annuli Gaussian tail integrals and off-ball exponential decay.
- Concrete nontrivial witnesses and non-examples on `(ℝ, volume)` and `Measure.dirac 0`.

**Public declarations** (extracted from source; the module docstring lists none)

`IsPolyDoublingMeasure`, `isPolyDoublingMeasure_def`, `isPolyDoublingMeasure_iff`, `IsPolyDoublingMeasure.dim_pos`, `IsPolyDoublingMeasure.const_pos`, `IsPolyDoublingMeasure.measure_ball_mul_le`, `IsPolyDoublingMeasure.measure_ball_le_one_add`, `IsPolyDoublingMeasure.measure_ball_le_mul`, `IsPolyDoublingMeasure.measure_ball_le_mul_of_radius`, `IsPolyDoublingMeasure.measure_ball_eq_zero_iff`, `IsPolyDoublingMeasure.measure_ball_eq_top_iff`, `IsPolyDoublingMeasure.measure_univ_eq_zero_of_ball_eq_zero`, `IsPolyDoublingMeasure.sigmaFinite_of_ball_ne_top`, `IsPolyDoublingMeasure.toReal_ball_le_mul`, `IsPolyDoublingMeasure.inv_toReal_ball_le_mul`, `IsPolyDoublingMeasure.isDoublingMeasureWith`, `IsPolyDoublingMeasure.isDoublingMeasure`, `IsDoublingMeasureWith.isPolyDoublingMeasure`, `HasBijectiveBallVolume`, `hasBijectiveBallVolume_def`, `hasBijectiveBallVolume_iff`, `HasBijectiveBallVolume.measure_ball_pos`, `HasBijectiveBallVolume.measure_ball_lt_top`, `HasBijectiveBallVolume.measure_ball_ne_zero`, `HasBijectiveBallVolume.measure_ball_ne_top`, `HasBijectiveBallVolume.nullSingletonClass`, `HasBijectiveBallVolume.measure_univ_eq_top`, `HasBijectiveBallVolume.properties`, `poly_mul_exp_neg_sq_le`, `summable_dyadic_gaussian`, `lintegral_poly_mul_exp_le`, `setLIntegral_compl_ball_exp_le`, `isPolyDoublingMeasure_volume_real`, `hasBijectiveBallVolume_volume_real`, `not_isPolyDoublingMeasure_dirac_real`, `not_hasBijectiveBallVolume_dirac_real`

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for polynomial volume doubling, bijective ball volumes, and Gaussian tail integrals on spaces of homogeneous type. (34 declarations; Macías & Segovia 1979; Thinh Duong, Maati Ouhabaz & Sikora 2002)

**Sources**: [Macías & Segovia 1979](https://doi.org/10.1016/0001-8708(79)90012-4), *Lipschitz functions on spaces of homogeneous type*; [Thinh Duong, Maati Ouhabaz & Sikora 2002](https://doi.org/10.1016/s0022-1236(02)00009-5), *Plancherel-type estimates and sharp spectral multipliers*; [Heinonen 2001](https://doi.org/10.1007/978-1-4613-0131-8), *Lectures on Analysis on Metric Spaces*; [Coifman & Weiss 1971](https://doi.org/10.1007/bfb0058946), *Analyse Harmonique Non-Commutative sur Certains Espaces Homogenes*


### Quadrant Holomorphic Barrier Estimate via Phragmén–Lindelöf

`PaperLib.Analysis.SemigroupMultiplier.QuadrantBarrier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SemigroupMultiplier/QuadrantBarrier.lean) · 1 public theorems · 0 definitions · 514 lines

An elementary, zero-logarithmic-loss Phragmén–Lindelöf interpolation lemma on the right half-plane: a bounded holomorphic function `F : ℂ → ℂ` on `{ζ | 0 ≤ ζ.re}` that obeys `‖F ζ‖ ≤ M` globally and `‖F x‖ ≤ M exp(-A)` on the real segment `[0, 2 (s₀ + |u|)]` satisfies `‖F (s₀ + u * I)‖ ≤ M * exp(-(A / π) * (s₀ / (15 * (s₀ + |u|))))` for every `s₀ > 0` and `u : ℝ`.

**Main declarations**

- `Complex.norm_le_of_re_nonneg_of_segment_decay`: the sharp off-axis decay estimate for all `s₀ > 0` and `u : ℝ` (including `u = 0` and `u < 0` via Schwarz reflection).

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for quadrant holomorphic barrier interpolation on the right half-plane via the Phragmén-Lindelöf principle. (1 declaration; Coulhon & Sikora 2008; Ahlfors & Heins 1949)

**Sources**: [Coulhon & Sikora 2008](https://doi.org/10.1112/plms/pdm050), *Gaussian heat kernel upper bounds via the Phragmén-Lindelöf theorem*; [Ahlfors & Heins 1949](https://doi.org/10.2307/1969459), *Questions of Regularity Connected with the Phragmen-Lindelof Principle*; [Conway 1978](https://doi.org/10.1007/978-1-4612-6313-5), *Functions of One Complex Variable I*; [Davies 1989](https://doi.org/10.1017/cbo9780511566158), *Heat Kernels and Spectral Theory*


### Real Heat Kernel `L²` Estimates and Polynomial-Tail Doubling Integrals

`PaperLib.Analysis.SemigroupMultiplier.RealKernelEstimates` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SemigroupMultiplier/RealKernelEstimates.lean) · 11 public theorems · 1 definitions · 521 lines

Real-time integral-kernel infrastructure for self-adjoint semigroups satisfying polynomial volume doubling `(D)` and upper Gaussian bounds `(UG)`:

- `MeasureTheory.lp_norm_sq_eq_integral`: `‖f‖ ^ 2 = ∫ x, ‖f x‖ ^ 2 ∂μ` for `f : Lp ℂ 2 μ`.
- `MeasureTheory.realKernelLp`: canonical `Lp ℂ 2 μ` representative of `x ↦ (P t x y : ℂ)`.
- `PaperLib.MeasureTheory.IsSemigroupKernel.semigroupOp_eq_integral_ae`: extension of `IsSemigroupKernel` from `L¹(μ) ∩ L²(μ)` to every `v : Lp ℂ 2 μ` without requiring `SigmaFinite μ`.
- `PaperLib.MeasureTheory.HasUpperGaussianBound.setLIntegral_sq_kernel_compl_ball_le`, `PaperLib.MeasureTheory.HasUpperGaussianBound.setIntegral_sq_kernel_compl_ball_le`, `PaperLib.MeasureTheory.HasUpperGaussianBound.integral_sq_kernel_le`, `PaperLib.MeasureTheory.HasUpperGaussianBound.norm_sq_realKernelLp_le`: Sikora–Ouhabaz off-ball `L²` bound for real heat kernels (`Lemma s21`, preserving the exact exponential constant `c`).
- `MeasureTheory.IsPolyDoublingMeasure.setLIntegral_compl_ball_poly_decay_le`, `MeasureTheory.IsPolyDoublingMeasure.setIntegral_compl_ball_poly_decay_le`: polynomial-tail doubling integral outside a ball (`Lemma s44`).

**Public declarations** (extracted from source; the module docstring lists none)

`exists_two_pow_le_lt_of_one_le`, `lp_norm_sq_eq_integral`, `realKernelLp`, `realKernelLp_coe_ae`, `inner_realKernelLp`, `IsSemigroupKernel.semigroupOp_eq_integral_ae`, `HasUpperGaussianBound.setLIntegral_sq_kernel_compl_ball_le`, `HasUpperGaussianBound.setIntegral_sq_kernel_compl_ball_le`, `HasUpperGaussianBound.integral_sq_kernel_le`, `HasUpperGaussianBound.norm_sq_realKernelLp_le`, `IsPolyDoublingMeasure.setLIntegral_compl_ball_poly_decay_le`, `IsPolyDoublingMeasure.setIntegral_compl_ball_poly_decay_le`

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for real heat-kernel L2 off-ball decay and polynomial-tail volume-doubling integral bounds. (11 declarations; Thinh Duong, Maati Ouhabaz & Sikora 2002; Davies 1987)

**Sources**: [Thinh Duong, Maati Ouhabaz & Sikora 2002](https://doi.org/10.1016/s0022-1236(02)00009-5), *Plancherel-type estimates and sharp spectral multipliers*; [Davies 1987](https://doi.org/10.2307/2374577), *Explicit Constants for Gaussian Upper Bounds on Heat Kernels*; [Davies 1989](https://doi.org/10.1017/cbo9780511566158), *Heat Kernels and Spectral Theory*; [Saloff-Coste 2001](https://doi.org/10.1017/cbo9780511549762), *Aspects of Sobolev-Type Inequalities*


### Symmetric Contraction Semigroups and Spectral Imaginary Powers

`PaperLib.Analysis.SemigroupMultiplier.SymmetricContraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SemigroupMultiplier/SymmetricContraction.lean) · 30 public theorems · 8 definitions · 840 lines

This module develops the functional-calculus foundation (under standard Lean axioms) for symmetric contraction semigroups (Stein–Cowling diffusion semigroups without positivity assumptions) and spectral imaginary powers $A^{i u}$ associated with a projection-valued measure `E : TauCeti.ProjValMeasure ℝ H`, together with finite-spectrum projection-valued measures, the unconditional $L^2$ imaginary-power base case, and hypothesis-sharpness counterexamples showing both $C \ge 1$ and the necessity of $L^q(\mu)$-contractivity when $p \ne 2$.

**Main declarations**

- `MeasureTheory.integral_mul_proj_singleton`: singleton spectral-eigenvalue identity `(E.integral φ) * E.proj {x} _ = φ x • E.proj {x} _`.
- `MeasureTheory.finiteSpectrumPVM`, `MeasureTheory.integral_finiteSpectrumPVM`: canonical projection-valued measure associated with a complete orthogonal family of projections and real eigenvalues, and its finite-sum functional calculus.
- `MeasureTheory.IsSymmetricContractionSemigroup`: Stein–Cowling symmetric contraction semigroup predicate requiring `IsNonnegProjValMeasure E` and uniform `L^q(μ)` contractivity of `semigroupOp E (t : ℂ)` on `L²(μ)` for all `t ≥ 0` and `1 ≤ q ≤ ∞`.
- `MeasureTheory.imaginaryPowerSymbol`, `MeasureTheory.spectralImaginaryPower`: bounded Borel symbol `λ ↦ 1_{(0, ∞)}(λ) λ^{i u}` and the associated spectral imaginary-power operator `A^{i u} = ∫_{(0, ∞)} λ^{i u} dE(λ)`, with group law on `(0, ∞)`, adjoint law, and unit `L²` operator-norm bound.
- `MeasureTheory.eLpNorm_spectralImaginaryPower_two_le`, `MeasureTheory.cowling_imaginaryPower_lp_two`: unconditional $p = 2$ base cases under standard Lean axioms.
- `MeasureTheory.isSymmetricContractionSemigroup_dirac_one_real`, `MeasureTheory.not_cowling_bound_of_lt_one`: sharpness witness on `(ℝ, volume)` refuting $C < 1$.
- `MeasureTheory.exists_nonnegPVM_not_cowling_bound_of_ne_two`: weighted two-point Hilbert-space counterexample proving that `IsNonnegProjValMeasure E` alone (without $L^q$ contractivity) cannot yield any measure-independent $L^p$ imaginary-power bound when $1 < p < \infty$ and $p \ne 2$.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for projection-valued functional calculus for symmetric contraction semigroups and spectral imaginary powers. (30 declarations; Cowling 1983; Prüss & Sohr 1990)

**Sources**: [Cowling 1983](https://doi.org/10.2307/2007077), *Harmonic Analysis on Semigroups*; [Prüss & Sohr 1990](https://doi.org/10.1007/bf02570748), *On operators with bounded imaginary powers in Banach spaces*; [Haase 2006](https://doi.org/10.1007/3-7643-7698-8), *The Functional Calculus for Sectorial Operators*; [Arendt, Grabosch, Greiner et al. 1986](https://doi.org/10.1007/bfb0074922), *One-parameter Semigroups of Positive Operators*


### Tangential and Nontangential Heat Maximal Operators

`PaperLib.Analysis.SemigroupMultiplier.TangentialMaximal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SemigroupMultiplier/TangentialMaximal.lean) · 9 public theorems · 2 definitions · 834 lines

Stage 1 of the (under standard Lean axioms) atomic decomposition of semigroup Hardy spaces `H¹(A)` for symmetric Markov heat kernels `P` satisfying polynomial volume doubling `(D)`, upper and lower Gaussian bounds `(UG)` and `(LG)`, joint measurability, a.e. Chapman–Kolmogorov `HasChapmanKolmogorov`, and positive finite ball volumes.

**Main declarations**

- `MeasureTheory.tangentialMaximalOp`, `MeasureTheory.nontangentialMaximalOp`, `MeasureTheory.nontangentialMaximalOp_le_tangentialMaximalOp`, `MeasureTheory.measurable_tangentialMaximalOp`, `MeasureTheory.isOpen_lt_nontangentialMaximalOp`, `MeasureTheory.measurable_nontangentialMaximalOp`.
- `MeasureTheory.tangentialMaximalOp_le_maximalFunction_of_markov`, `MeasureTheory.lintegral_nontangentialMaximalOp_le_of_markov`, `MeasureTheory.lintegral_sq_nontangentialMaximalOp_le_of_markov`.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for tangential and nontangential heat maximal operator estimates for Markov heat semigroups. (9 declarations; Duong & Yan 2005; Wenming 1998)

**Sources**: [Duong & Yan 2005](https://doi.org/10.1090/s0894-0347-05-00496-0), *Duality of Hardy and BMO spaces associated with operators with heat kernel bounds*; [Wenming 1998](https://doi.org/10.1007/bf02836925), *A maximal function characterization of Hardy spaces on spaces of homogeneous type*; [Uchiyama 2001](https://doi.org/10.1007/978-4-431-67905-9), *Hardy Spaces on the Euclidean Space*; [Yang, Yang & Hu 2013](https://doi.org/10.1007/978-3-319-00825-7), *The Hardy Space H1 with Non-doubling Measures and Their Applications*


### Weak-Type `(1, 1)` and `Lᵖ` Spectral Multiplier Theorem

`PaperLib.Analysis.SemigroupMultiplier.WeakTypeMultiplier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SemigroupMultiplier/WeakTypeMultiplier.lean) · 6 public theorems · 0 definitions · 1,267 lines

This file establishes the Duong–Ouhabaz–Sikora spectral multiplier theorem on a space of homogeneous type `(Y, dist, μ)` satisfying polynomial volume doubling `(D)`, upper Gaussian heat kernel bounds `(UG)`, Chapman–Kolmogorov composition, and the scale-invariant Plancherel condition `(P_q)` (`1 ≤ q ≤ ∞`) with smoothness `β > d / 2`:

1. **Weak-type `(1, 1)` endpoint**: `spectralMultiplierOnPos E m` satisfies a weak-type `(1, 1)` inequality on `L²(μ)` with constant proportional to `scaleSobolevNorm dyadicPartitionCutoff q β m`, proved via a Calderón–Zygmund decomposition on the superlevel set of the uncentered Hardy–Littlewood maximal function, Whitney disjointification, heat-smoothed `L²` regularity (`BadFunctionSmoothing`), and the Duong–McIntosh exterior-ball `L¹` estimate (`HormanderEstimate`).
2. **Sharp Marcinkiewicz interpolation (`1 < p < 2`)**: for any bounded `ℂ`-linear operator `T : Lp ℂ 2 μ →L[ℂ] Lp ℂ 2 μ` with weak-type `(1, 1)` constant `A` and `‖T‖ ≤ B`, rescaled Marcinkiewicz interpolation gives the geometric-mean `Lᵖ` bound with constant `C_p · A ^ ((2 - p) / p) · B ^ (2 * (p - 1) / p)`.
3. **Full `Lᵖ` (`1 < p < ∞`) boundedness and unique `Lᵖ` extension**: combining `1 < p < 2`, `p = 2`, and `2 < p < ∞` via Hilbert-space adjoint duality yields uniform `Lᵖ` estimates and a unique continuous `ℂ`-linear extension `Lp ℂ (ENNReal.ofReal p) μ →L[ℂ] Lp ℂ (ENNReal.ofReal p) μ`.

**Main declarations**

- `MeasureTheory.exists_weakType_spectralMultiplierOnPos`: weak-type `(1, 1)` spectral multiplier bound on `L²(μ)` in `ℝ≥0∞`.
- `MeasureTheory.exists_weakType_spectralMultiplierOnPos_ofReal`: real-level weak-type `(1, 1)` bound in terms of `t > 0` and `eLpNorm f 1 μ`.
- `MeasureTheory.eLpNorm_le_interpolated_of_weakType_and_L2`: sharp geometric-mean Marcinkiewicz interpolation between weak `(1, 1)` and strong `(2, 2)` for `1 < p < 2`.
- `MeasureTheory.exists_eLpNorm_spectralMultiplierOnPos_le_of_lt_two`: `Lᵖ` spectral multiplier bound for `1 < p < 2`.
- `MeasureTheory.exists_eLpNorm_spectralMultiplierOnPos_le`: full `Lᵖ` spectral multiplier bound for all `1 < p < ∞`.
- `MeasureTheory.exists_strongTypeExtension_spectralMultiplierOnPos`: unique continuous `ℂ`-linear extension of `spectralMultiplierOnPos E m` to `Lp ℂ (ENNReal.ofReal p) μ` for `1 < p < ∞`.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for Duong-Ouhabaz-Sikora weak-type (1,1) and Lp spectral multiplier theorem under (D), (UG), and (P_q). (6 declarations; Thinh Duong, Maati Ouhabaz & Sikora 2002; Duong & McIntosh 1999)

**Sources**: [Thinh Duong, Maati Ouhabaz & Sikora 2002](https://doi.org/10.1016/s0022-1236(02)00009-5), *Plancherel-type estimates and sharp spectral multipliers*; [Duong & McIntosh 1999](https://doi.org/10.4171/rmi/255), *Singular integral operators with non-smooth kernels on irregular domains*; [Davies 1989](https://doi.org/10.1017/cbo9780511566158), *Heat Kernels and Spectral Theory*; [Saloff-Coste 2001](https://doi.org/10.1017/cbo9780511549762), *Aspects of Sobolev-Type Inequalities*


### Weighted L² Off-Diagonal Kernel Estimates for Spectral Multipliers

`PaperLib.Analysis.SemigroupMultiplier.WeightedKernelEstimate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SemigroupMultiplier/WeightedKernelEstimate.lean) · 6 public theorems · 1 definitions · 1,269 lines

This file proves the weighted `L²` off-diagonal estimate (Lemma 2.11) for the maximal heat-multiplier kernels `M_t(x, y)` and `M̃_{t, R}(x, y)` under `(D)`, `(UG)`, `(P_q)`, and compactly supported Bessel–Sobolev regularity.

**Main results**

- `MeasureTheory.scaledHeatKernel_eq_zero_of_measure_ball_eq_top`: vanishing of the kernel when the reference ball has infinite measure.
- `MeasureTheory.exists_lintegral_sq_iSup_enorm_weighted_mul_weight_le`: weighted `L²` maximal kernel estimate for any smooth weight `w` (`\label{lem:sm-s43}`).
- `MeasureTheory.exists_lintegral_sq_iSup_enorm_heatMultiplierKernel_mul_weight_le`, `MeasureTheory.exists_integral_sq_iSup_heatMultiplierKernel_mul_weight_le`: specializations to `M_t(x, y)` (`\label{lem:sm-s43}`).
- `MeasureTheory.exists_lintegral_sq_iSup_enorm_tildeMultiplierKernel_mul_weight_le`: specialization to `M̃_{t, R}(x, y)`.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for weighted L2 off-diagonal decay estimates for maximal heat-multiplier kernels under Bessel-Sobolev regularity. (6 declarations; Thinh Duong, Maati Ouhabaz & Sikora 2002; Gong & Yan 2012)

**Sources**: [Thinh Duong, Maati Ouhabaz & Sikora 2002](https://doi.org/10.1016/s0022-1236(02)00009-5), *Plancherel-type estimates and sharp spectral multipliers*; [Gong & Yan 2012](https://doi.org/10.1007/s12220-012-9359-4), *Littlewood–Paley and Spectral Multipliers on Weighted L p Spaces*; [Davies 1989](https://doi.org/10.1017/cbo9780511566158), *Heat Kernels and Spectral Theory*; [Grigor’yan 2012](https://doi.org/10.1090/amsip/047), *Heat Kernel and Analysis on Manifolds*


### Stein's Atomic Decomposition from the Grand Maximal Function

`PaperLib.Analysis.SemigroupMultiplier.WhitneyAtomic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SemigroupMultiplier/WhitneyAtomic.lean) · 1 public theorems · 0 definitions · 1,405 lines

This module constructs the constructive atomic decomposition of functions `g ∈ L¹(μ)` whose grand maximal function `grandMaximalOp μ α g` lies in `L¹(μ)`, on any Borel-regular polynomial doubling metric measure space `(Y, dist, μ)` of infinite total measure `μ univ = ⊤`.

**Main results**

- `MeasureTheory.exists_atomicDecomp_of_grandMaximal`: constructive `(μ, 1)`-atomic decomposition of any `g ∈ L¹(μ)` with `∫⁻ grandMaximalOp μ α g ∂μ < ⊤`, with simultaneous `μ`-a.e., `L¹(μ)`, and (when `grandMaximalOp μ α g ∈ L²(μ)`) `L²(μ)` convergence.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for constructive Stein-Uchiyama atomic decomposition in L1(μ) from grand maximal functions on doubling spaces. (1 declaration; Macías & Segovia 1979; Bownik 2005; Wilson 1985)

**Sources**: [Macías & Segovia 1979](https://doi.org/10.1016/0001-8708(79)90013-6), *A decomposition into atoms of distributions on spaces of homogeneous type*; [Bownik 2005](https://doi.org/10.1090/s0002-9939-05-07892-5), *Boundedness of operators on Hardy spaces via atomic decompositions*; [Wilson 1985](https://doi.org/10.2140/pjm.1985.116.201), *On the atomic decomposition for Hardy spaces*; [Uchiyama 2001](https://doi.org/10.1007/978-4-431-67905-9), *Hardy Spaces on the Euclidean Space*; [Coifman & Weiss 1971](https://doi.org/10.1007/bfb0058946), *Analyse Harmonique Non-Commutative sur Certains Espaces Homogenes*


### Whitney Covering and Lipschitz Partition of Unity on Doubling Spaces

`PaperLib.Analysis.SemigroupMultiplier.WhitneyPartition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SemigroupMultiplier/WhitneyPartition.lean) · 13 public theorems · 1 definitions · 905 lines

This module constructs a Whitney covering and associated Lipschitz partition of unity on any proper nonempty open subset `Ω` of a metric measure space `(Y, dist, μ)` satisfying polynomial doubling `(D)` and positive finite ball measures. It also establishes the cross-level geometric and Lipschitz product estimates for nested open sets `Ω' ⊆ Ω`, used in Stein's atomic decomposition of `H¹` from the grand maximal function.

**Main definitions and results**

- `MeasureTheory.WhitneyPartition`: bundled Whitney covering and Lipschitz partition of unity on an open set `Ω`.
- `MeasureTheory.exists_whitneyPartition`: existence of a `WhitneyPartition Ω` for every proper nonempty open set `Ω` with uniform overlap constant depending only on `(d, C_d)`.
- `MeasureTheory.isHolderBump_of_lipschitz`: Lipschitz functions supported in a ball rescale into `IsHolderBump μ α z₀ R` test functions for every `α ∈ (0, 1]`.
- `MeasureTheory.WhitneyPartition.integral_φ_ge`: lower bound on `∫ φ_i ∂μ` in terms of `μ (ball x_i (15 * r_i))`.
- `MeasureTheory.WhitneyPartition.tsum_measure_fifteen_ball_le`: volume packing bound `∑' i, μ (ball x_i (15 * r_i)) ≤ ENNReal.ofReal (C_d * 30 ^ d) * μ Ω`.
- `MeasureTheory.WhitneyPartition.cross_ball_subset`, `MeasureTheory.WhitneyPartition.mul_φ_lipschitz`, `MeasureTheory.WhitneyPartition.cross_overlap_finite`: cross-level inclusion, Lipschitz product, and uniform finite overlap estimates for nested open sets `Ω' ⊆ Ω`.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for Whitney coverings and Lipschitz partitions of unity on open subsets of polynomial doubling metric measure spaces. (13 declarations; Fefferman 2005; Macías & Segovia 1979)

**Sources**: [Fefferman 2005](https://doi.org/10.4007/annals.2005.161.509), *A sharp form of Whitney’s extension theorem*; [Macías & Segovia 1979](https://doi.org/10.1016/0001-8708(79)90012-4), *Lipschitz functions on spaces of homogeneous type*; [Heinonen 2001](https://doi.org/10.1007/978-1-4613-0131-8), *Lectures on Analysis on Metric Spaces*; [Coifman & Weiss 1971](https://doi.org/10.1007/bfb0058946), *Analyse Harmonique Non-Commutative sur Certains Espaces Homogenes*


### Windowed Dyadic Spectral Multiplier Kernels

`PaperLib.Analysis.SemigroupMultiplier.WindowedKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SemigroupMultiplier/WindowedKernel.lean) · 14 public theorems · 2 definitions · 977 lines

Provides the smooth wide dyadic window `wideDyadicWindow`, Carathéodory joint measurability, super-exponential decay domination, the Fourier convolution formula for products, and the `L²` maximal bound for `windowedSymbol R w hw g` via three-scale dyadic splitting under `(P_q)`.

**Main definitions and results**

- `MeasureTheory.wideDyadicWindow`: smooth compactly supported window `ψ ∈ C_c^∞((1/4, 4))` equal to `1` on `[1/2, 2]`.
- `MeasureTheory.windowedSymbol`: bounded Borel symbol `λ ↦ 1_{0 < R ∧ λ ∈ [R/4, 4R]} · exp(λ/R) · w(λ/R) · ψ(λ/R) · g(λ/R)`.
- `MeasureTheory.exists_lintegral_sq_iSup_enorm_windowed_le`: `L²` maximal kernel bound for `windowedSymbol R w hw g` under `(D)`, `(UG)`, `IsSemigroupKernel`, `HasChapmanKolmogorov`, and `(P_q)`.
- `MeasureTheory.fourier_mul_eq_integral`: Fourier transform of a product as convolution.
- `MeasureTheory.measurable_uncurry_of_measurable_of_continuous`: Carathéodory joint measurability.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for smooth wide dyadic frequency windows, Fourier convolutions, and L2 maximal multiplier kernel bounds. (14 declarations; Thinh Duong, Maati Ouhabaz & Sikora 2002; Han & Sawyer 1994)

**Sources**: [Thinh Duong, Maati Ouhabaz & Sikora 2002](https://doi.org/10.1016/s0022-1236(02)00009-5), *Plancherel-type estimates and sharp spectral multipliers*; [Han & Sawyer 1994](https://doi.org/10.1090/memo/0530), *Littlewood-Paley theory on spaces of homogeneous type and the classical function spaces*; [Journé 1983](https://doi.org/10.1007/bfb0061458), *Calderón-Zygmund Operators, Pseudo-Differential Operators and the Cauchy Integral of Calderón*; [Saloff-Coste 2001](https://doi.org/10.1017/cbo9780511549762), *Aspects of Sobolev-Type Inequalities*


