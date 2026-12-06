# Ultradifferentiable

Area `PaperLib.Analysis.Ultradifferentiable` of DeepMind's PaperLib: 19 modules, 591 public theorems, 120 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BMTBump` | 4 | Braun–Meise–Taylor Non-Quasianalytic Bump and Cutoff Functions |
| `BMTFourierLaplace` | 3 | BMT Quadratic Endpoint Reduction and Fourier–Laplace Decay |
| `BMTQuasianalytic` | 6 | Braun–Meise–Taylor Quasianalyticity Theorem and Isolated Sign Changes |
| `BMTWeight` | 64 | Braun–Meise–Taylor Weight Functions and Young Conjugate Calculus |
| `CarlemanTransform` | 15 | Quadratic Endpoint Reduction and Fourier–Laplace Transform on `[0, 1]` |
| `Class` | 48 | Denjoy–Carleman Function Classes, Weighted Norms, and Basic Stability |
| `Composition` | 30 | Multivariate Composition in Denjoy–Carleman Classes |
| `Division` | 11 | Coordinate Changes, Reciprocals, and Hadamard Division in Denjoy–Carleman Classes |
| `Germs` | 61 | Rings of Denjoy–Carleman Function Germs, Formal Taylor Jets, and Closed Ideals |
| `KomatsuAssoc` | 66 | Komatsu Weight Sequence Calculus, Integral Representation, and Weight Matrices |
| `LogWeight` | 27 | Logarithmic Denjoy–Carleman Weights and Canonical Witnesses |
| `PeriodicRoumieu/Banach` | 24 | Periodic Roumieu Banach Step Spaces and Compact Bonding Maps |
| `PeriodicRoumieu/Fourier` | 15 | Fourier Characterization and Series Convergence in `PeriodicRoumieu` |
| `PeriodicRoumieu/PartialFourier` | 10 | Partial Fourier Characterization on Product Tori $\mathbb{T}^{n+m}$ |
| `PeriodicRoumieu/Silva` | 21 | Periodic Roumieu Silva Space and Strong Dual Equivalence |
| `PeriodicRoumieu/Torus` | 46 | Periodic Torus Carrier, Haar Measure, Fourier Modes, and Complex Multi-Index Calculus |
| `Quasianalytic` | 4 | Carleman's Quasianalyticity Theorem in One and Several Variables |
| `RoumieuBeurling` | 67 | Roumieu and Beurling Ultradifferentiable Classes and Derivation Closedness |
| `Weight` | 69 | Denjoy–Carleman Weight Sequences, Associated Functions, and Scale-Growth Calculus |

### Braun–Meise–Taylor Non-Quasianalytic Bump and Cutoff Functions

`PaperLib.Analysis.Ultradifferentiable.BMTBump` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Ultradifferentiable/BMTBump.lean) · 4 public theorems · 4 definitions · 915 lines

Constructs compactly supported $C^\infty$ bump and cutoff functions in the Roumieu ultradifferentiable class defined by a non-quasianalytic BMT weight `ω` and its Young conjugate `φ^*(t) = youngConjugate ω t`:

1. `Ultradifferentiable.summable_exp_neg_youngConjugate_diff`: summability of `k ↦ exp(-(youngConjugate ω (k + 1) - youngConjugate ω k))` under `¬ IsQuasianalyticBMTWeight ω`.
2. `Ultradifferentiable.exists_bmt_unit_bump`: Hörmander infinite box-convolution BMT bump on `[-R, R]` with `∫ u = 1` and uniform `C^∞` convergence of partial convolutions.
3. `Ultradifferentiable.exists_bmt_bump_on_Ioo`, `Ultradifferentiable.exists_bmt_cutoff_on_Icc`: compactly supported BMT bump and cutoff functions on arbitrary real intervals.

**Public declarations** (extracted from source; the module docstring lists none)

`summable_exp_neg_youngConjugate_diff`, `exists_bmt_unit_bump`, `exists_bmt_bump_on_Ioo`, `exists_bmt_cutoff_on_Icc`

**Sources**: [Braun, Meise & Taylor 1990](https://doi.org/10.1007/bf03322459), *Ultradifferentiable functions and Fourier analysis*; [Kriegl, Michor & Rainer 2009](https://doi.org/10.1016/j.jfa.2009.03.003), *The convenient setting for non-quasianalytic Denjoy-Carleman differentiable mappings*; [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Rodino 1993](https://doi.org/10.1142/1550), *Linear Partial Differential Operators in Gevrey Spaces*


### BMT Quadratic Endpoint Reduction and Fourier–Laplace Decay

`PaperLib.Analysis.Ultradifferentiable.BMTFourierLaplace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Ultradifferentiable/BMTFourierLaplace.lean) · 3 public theorems · 1 definitions · 648 lines

Provides the Braun–Meise–Taylor quadratic endpoint folding (`quad_comp_bmt_properties`) and the Fourier–Laplace decay estimate in the closed lower half-plane (`norm_flTransform_le_exp_neg_bmt`) for `h ∈ C^∞([0, 1])` vanishing to infinite order at both endpoints.

**Main declarations**

- `Ultradifferentiable.quad_comp_bmt_properties`: precomposition by `quadMap t = t * (1 - t)` preserves BMT bounds while making all derivatives vanish at `0` and `1`.
- `Ultradifferentiable.pow_mul_flTransform_eq`: repeated integration by parts identity for `flTransform h z`.
- `Ultradifferentiable.norm_flTransform_le_exp_neg_bmt`: lower half-plane exponential-BMT decay `‖flTransform h z‖ ≤ A₁ exp(-(2 * h₀)⁻¹ * ω ‖z‖)`.

**Sources**: [Braun, Meise & Taylor 1990](https://doi.org/10.1007/bf03322459), *Ultradifferentiable functions and Fourier analysis*; [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*


### Braun–Meise–Taylor Quasianalyticity Theorem and Isolated Sign Changes

`PaperLib.Analysis.Ultradifferentiable.BMTQuasianalytic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Ultradifferentiable/BMTQuasianalytic.lean) · 6 public theorems · 1 definitions · 902 lines

Establishes the Braun–Meise–Taylor (BMT) Denjoy–Carleman quasianalyticity theorem on intervals and the isolated sign-change zero theorem for non-zero periodic quasianalytic BMT functions:

1. Cayley pullback and Jensen's formula reduction in the lower half-plane.
2. `Ultradifferentiable.eq_zero_on_Icc_of_bmt_iteratedDerivWithin_eq_zero`, `Ultradifferentiable.eq_zero_on_Icc_of_bmt_iteratedDeriv_eq_zero`, `Ultradifferentiable.eq_zero_on_Icc_of_bmt_iteratedDeriv_eq_zero'`: quasianalyticity on `[a, b]` in one-sided and two-sided forms.
3. `Ultradifferentiable.exists_finite_vanishing_order_of_bmt_quasianalytic`, `Ultradifferentiable.exists_signChange_zero_of_bmt_quasianalytic`, `Ultradifferentiable.exists_signChange_zero_of_quasianalytic_periodic`: isolated zeros and isolated sign-change zeros for periodic BMT functions.

**Public declarations** (extracted from source; the module docstring lists none)

`eq_zero_on_Icc_of_bmt_iteratedDerivWithin_eq_zero`, `eq_zero_on_Icc_of_bmt_iteratedDeriv_eq_zero`, `eq_zero_on_Icc_of_bmt_iteratedDeriv_eq_zero'`, `exists_finite_vanishing_order_of_bmt_quasianalytic`, `exists_signChange_zero_of_bmt_quasianalytic`, `exists_signChange_zero_of_quasianalytic_periodic`

**Sources**: [Braun, Meise & Taylor 1990](https://doi.org/10.1007/bf03322459), *Ultradifferentiable functions and Fourier analysis*; [Cohen 1968](https://doi.org/10.1080/00029890.1968.11970944), *A Simple Proof of the Denjoy-Carleman Theorem*; [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Rodino 1993](https://doi.org/10.1142/1550), *Linear Partial Differential Operators in Gevrey Spaces*


### Braun–Meise–Taylor Weight Functions and Young Conjugate Calculus

`PaperLib.Analysis.Ultradifferentiable.BMTWeight` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Ultradifferentiable/BMTWeight.lean) · 64 public theorems · 9 definitions · 1,478 lines

Braun–Meise–Taylor (BMT) weight functions `ω : ℝ → ℝ`, quasianalyticity, subadditivity, the weight preorder `σ ≼ ω`, the Young conjugate `φ^*(t) = sup_{s ≥ 0} (s t - ω(e^s))` (without assuming `ω|_{[0,1]} = 0`), Fenchel–Moreau biconjugation on `[0, ∞)`, weight-dilation absorption, Faà di Bruno bounds for `Complex.exp ∘ g`, and canonical Gevrey and analytic witnesses.

**Main declarations**

- `Ultradifferentiable.IsBMTWeight`, `Ultradifferentiable.IsSubadditiveOn`, `Ultradifferentiable.IsQuasianalyticBMTWeight`, `Ultradifferentiable.bmtWeightPreceq`: BMT weight axioms, subadditivity on `[0, ∞)`, the non-integrability quasianalyticity criterion `∫_1^∞ ω(t) / t^2 dt = ∞`, and the asymptotic comparison preorder `ω =O[atTop] σ`.
- `Ultradifferentiable.youngConjugate`: Young conjugate `φ^*(t)` of `φ(s) = ω(exp s)` on `[0, ∞)`, with boundedness, monotonicity, convexity, superadditivity, monotonicity of `φ^*(t)/t`, superlinear divergence `φ^*(t)/t → ∞`, 1D Fenchel–Moreau biconjugation `youngBiconjugate_eq`, polynomial/exponential bridge `rpow_mul_exp_neg_div_le_exp_youngConjugate`, scale-absorption `exists_const_mul_exp_youngConjugate_le`, and subadditive product estimate `exp_youngConjugate_mul_le_of_isSubadditiveOn`.
- `Ultradifferentiable.posCompositions`, `Ultradifferentiable.iteratedDeriv_cexp_comp`, `Ultradifferentiable.norm_iteratedDeriv_cexp_comp_le_bmt`: Faà di Bruno composition formula for `Complex.exp ∘ g` and BMT derivative bounds.
- `Ultradifferentiable.gevreyBMTWeight`, `Ultradifferentiable.analyticBMTWeight`: canonical non-quasianalytic Gevrey (`1 < s`) and quasianalytic linear BMT weight witnesses.

**Sources**: [Braun, Meise & Taylor 1990](https://doi.org/10.1007/bf03322459), *Ultradifferentiable functions and Fourier analysis*; [Rainer & Schindl 2014](https://doi.org/10.4064/sm224-2-1), *Composition in ultradifferentiable classes*; [Rodino 1993](https://doi.org/10.1142/1550), *Linear Partial Differential Operators in Gevrey Spaces*; [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*


### Quadratic Endpoint Reduction and Fourier–Laplace Transform on `[0, 1]`

`PaperLib.Analysis.Ultradifferentiable.CarlemanTransform` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Ultradifferentiable/CarlemanTransform.lean) · 15 public theorems · 4 definitions · 758 lines

This module provides the one-dimensional harmonic-analysis ingredients for Carleman's quasianalyticity theorem:

1. **Associated proper factorial weight (`facWeight`)**: For any Denjoy–Carleman weight sequence `M`, the sequence `N_k = k! M_k` is always a proper weight sequence (`N_k^{1/k} → ∞`) whose step quotients satisfy `weightQuot N (k + 1) = (k + 1) * weightQuot M (k + 1)`.
2. **Quadratic endpoint reduction (`quadMap`)**: Precomposing `g ∈ C^∞([0, 1])` with `q(t) = t (1 - t)` produces a smooth function vanishing to infinite order at **both** endpoints `0` and `1` whenever `g` vanishes to infinite order at `0`, while preserving `C^M` bounds using only monotonicity of `M`.
3. **Entire Fourier–Laplace transform (`flTransform`)**: For `h ∈ C^∞([0, 1])` vanishing to all orders at `0` and `1`, `H(z) = ∫_0^1 h(t) e^{-i z t} dt` is entire on `ℂ`, nontrivial whenever `h` is nontrivial on `[0, 1]`, and bounded by `A exp(-ω_N(‖z‖ / B))` in `{Im z ≤ 0}`.

**Main declarations**

- `Ultradifferentiable.facWeight`, `Ultradifferentiable.isWeightSeq_facWeight`, `Ultradifferentiable.isProperWeight_facWeight`: properness and quotient divergence of `k ↦ k! * M k`.
- `Ultradifferentiable.quadMap`, `Ultradifferentiable.quad_comp_properties`: closed-form quadratic endpoint reduction on `[0, 1]`.
- `Ultradifferentiable.flTransform`, `Ultradifferentiable.differentiable_flTransform`, `Ultradifferentiable.exists_flTransform_ne_zero`, `Ultradifferentiable.norm_flTransform_le_exp_neg_assocWeight`: entire Fourier–Laplace transform and its lower-half-plane Carleman decay estimate.

**Sources**: [Cohen 1968](https://doi.org/10.1080/00029890.1968.11970944), *A Simple Proof of the Denjoy-Carleman Theorem*; [Thilliez 2007](https://doi.org/10.1016/j.exmath.2007.04.001), *On quasianalytic local rings*; [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*


### Denjoy–Carleman Function Classes, Weighted Norms, and Basic Stability

`PaperLib.Analysis.Ultradifferentiable.Class` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Ultradifferentiable/Class.lean) · 48 public theorems · 4 definitions · 1,119 lines

This module develops the core theory of Denjoy–Carleman classes `C^M(U)` on open sets `U ⊆ Fin d → ℝ` for factorial-free weight sequences `M : ℕ → ℝ`.

**Main declarations**

- `Ultradifferentiable.HasDenjoyCarlemanBoundsOn`, `Ultradifferentiable.denjoyCarlemanNorm`, `Ultradifferentiable.IsDenjoyCarlemanOn`, `Ultradifferentiable.IsDenjoyCarlemanAt`: weighted Denjoy–Carleman derivative bounds, weighted seminorm `‖·‖_{M,B,K}`, and `C^M` regularity on open sets and at points, together with equivalence of `|α|!` and `α!` normalizations (`isDenjoyCarlemanOn_iff_multiIndexFactorial`).
- `Ultradifferentiable.sum_multiIndex_choose_of_degree_eq`, `Ultradifferentiable.partialDerivVec_mul`, `Ultradifferentiable.partialDerivVec_add_index`: multi-index Vandermonde identity, Leibniz rule, and iterated partial-derivative composition for `partialDerivVec`.
- Closure of `C^M` under constants, coordinate projections, polynomials, sums, negatives, differences, scalar multiples, products, partial differentiation (under `IsDiffStable`), and real-analytic inclusion (`isDenjoyCarlemanOn_of_analyticOnNhd`), plus non-vacuity witnesses.

**Sources**: [Thilliez 2007](https://doi.org/10.1016/j.exmath.2007.04.001), *On quasianalytic local rings*; [Bierstone & Milman 2004](https://doi.org/10.1007/s00029-004-0327-0), *Resolution of singularities in Denjoy-Carleman classes*; [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Rodino 1993](https://doi.org/10.1142/1550), *Linear Partial Differential Operators in Gevrey Spaces*


### Multivariate Composition in Denjoy–Carleman Classes

`PaperLib.Analysis.Ultradifferentiable.Composition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Ultradifferentiable/Composition.lean) · 30 public theorems · 10 definitions · 1,052 lines

This module proves stability of Denjoy–Carleman classes `C^M` under multivariate composition for any normalized, monotone, logarithmically convex weight sequence `M` (`IsWeightSeq M`), together with the formal multivariate Faà di Bruno chain-rule engine and Cauchy majorants used by the inverse/implicit function and ODE flow regularity theorems.

**Main declarations**

- `Ultradifferentiable.normWeight`, `Ultradifferentiable.IsWeightSeq.normWeight_mul_prod_le`: normalized weight `m_k = M_k / M_1^k` and its constant-one log-convexity composition inequality.
- `Ultradifferentiable.ChainMonomial`, `Ultradifferentiable.evalChainList`, `Ultradifferentiable.chainTermsOfList`, `Ultradifferentiable.partialDerivVec_comp_eq_evalChainList`, `Ultradifferentiable.chainTermsOfList_split_head`, `Ultradifferentiable.partialDerivVec_tail_majorant_bound`: formal multivariate chain-rule monomials, evaluation identity, head/tail splitting, and weighted majorant bounds.
- `Ultradifferentiable.invPowMajorant`, `Ultradifferentiable.partialDerivVec_invPowMajorant_zero`, `Ultradifferentiable.exists_deriv_bounds_of_analyticAt`: real-analytic Cauchy majorant `(1 - c ∑ x_j)⁻¹` and analytic-germ derivative bounds.
- `Ultradifferentiable.IsDenjoyCarlemanOn.comp`, `Ultradifferentiable.IsDenjoyCarlemanAt.comp`: multivariate composition stability of `C^M` on open sets and at points.

**Sources**: [Rainer & Schindl 2014](https://doi.org/10.4064/sm224-2-1), *Composition in ultradifferentiable classes*; [Bierstone & Milman 2004](https://doi.org/10.1007/s00029-004-0327-0), *Resolution of singularities in Denjoy-Carleman classes*; [Rodino 1993](https://doi.org/10.1142/1550), *Linear Partial Differential Operators in Gevrey Spaces*; [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*


### Coordinate Changes, Reciprocals, and Hadamard Division in Denjoy–Carleman Classes

`PaperLib.Analysis.Ultradifferentiable.Division` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Ultradifferentiable/Division.lean) · 11 public theorems · 3 definitions · 824 lines

This module proves stability of Denjoy–Carleman classes `C^M(U)` under affine coordinate changes, reciprocals of nonvanishing functions, and Hadamard coordinate and radial division at the origin.

**Main declarations**

- `Ultradifferentiable.IsDenjoyCarlemanOn.comp_affine`: stability of `C^M` under affine maps `y ↦ L y + b`.
- `Ultradifferentiable.IsDenjoyCarlemanOn.inv`: reciprocal stability `f⁻¹ ∈ C^M(U)` when `f ≠ 0` on `U`.
- `Ultradifferentiable.hadamardCoordQuot`, `Ultradifferentiable.hadamardRadialQuot`: Hadamard coordinate and radial integral quotients, their fundamental-theorem-of-calculus identities (`mul_hadamardCoordQuot_eq`, `sum_mul_hadamardRadialQuot_eq`), and `C^M` stability on balls and at the origin (`isDenjoyCarlemanOn_hadamardCoordQuot`, `isDenjoyCarlemanOn_hadamardRadialQuot`, `isDenjoyCarlemanAt_hadamardCoordQuot`, `isDenjoyCarlemanAt_hadamardRadialQuot`).

**Sources**: [Thilliez 2003](https://doi.org/10.1007/bf03322923), *Division by flat ultradifferentiable functions and sectorial extensions*; [Thilliez 2007](https://doi.org/10.1016/j.exmath.2007.04.001), *On quasianalytic local rings*; [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Rodino 1993](https://doi.org/10.1142/1550), *Linear Partial Differential Operators in Gevrey Spaces*


### Rings of Denjoy–Carleman Function Germs, Formal Taylor Jets, and Closed Ideals

`PaperLib.Analysis.Ultradifferentiable.Germs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Ultradifferentiable/Germs.lean) · 61 public theorems · 13 definitions · 1,254 lines

This module constructs the local ℝ-algebra `DenjoyCarlemanGerm M d` (`A_{M, d} = C^M_0(ℝ^d)`) of Denjoy–Carleman function germs at the origin in `ℝ^d`, its formal Taylor series homomorphism into `MvPowerSeries (Fin d) ℝ` (`B_d = ℝ⟦x_1, …, x_d⟧`), and the theory of `𝔪`-adically closed ideals and sequential Denjoy–Carleman (Silva) convergence.

**Main declarations**

- `Ultradifferentiable.denjoyCarlemanGermSubring`, `Ultradifferentiable.DenjoyCarlemanGerm`: subring of `Filter.Germ (𝓝 (0 : Fin d → ℝ)) ℝ` consisting of germs represented by functions `IsDenjoyCarlemanAt M 0 f`, together with its `CommRing`, `Algebra ℝ`, and `Nontrivial` structures, coordinate germs `coordGerm`, and polynomial embedding `mvPolynomialToGerm`.
- `Ultradifferentiable.evalZero`, `Ultradifferentiable.evalDeriv`, `Ultradifferentiable.instIsLocalRing`: evaluation and partial-derivative functionals at `0`, unit characterization `IsUnit u ↔ evalZero u ≠ 0`, local ring structure, `maximalIdeal = RingHom.ker evalZero`, and coordinate generation `maximalIdeal = Ideal.span (Set.range coordGerm)` under `IsDiffStable M`.
- `Ultradifferentiable.formalTaylorHom`, `Ultradifferentiable.formalTaylorAlgHom`: formal Taylor homomorphism `A_{M, d} →+* ℝ⟦x_1, …, x_d⟧`, quasianalytic injectivity and `IsDomain` consequence, exact jet filtration comparison `u ∈ 𝔪 ^ k ↔ formalTaylorHom u ∈ 𝔫 ^ k` (`eq:algebra-jets`), and `⨅ k, 𝔪 ^ k = ⊥`.
- `Ultradifferentiable.IsClosedIdeal`, `Ultradifferentiable.IsDenjoyCarlemanSeqTendsto`: `𝔪`-adically closed ideals `⨅ k, (I ⊔ 𝔪 ^ k) = I`, equivalence with formal-extension contraction `Ideal.comap formalTaylorHom (Ideal.map formalTaylorHom I) = I` (`rem:ClosedIdealsDef`), automatic closedness in Noetherian local germ rings, and sequential closedness under weighted Denjoy–Carleman norm convergence (`rem:Silva`).

**Sources**: [Thilliez 2007](https://doi.org/10.1016/j.exmath.2007.04.001), *On quasianalytic local rings*; [Bierstone & Milman 2004](https://doi.org/10.1007/s00029-004-0327-0), *Resolution of singularities in Denjoy-Carleman classes*; [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Rodino 1993](https://doi.org/10.1142/1550), *Linear Partial Differential Operators in Gevrey Spaces*


### Komatsu Weight Sequence Calculus, Integral Representation, and Weight Matrices

`PaperLib.Analysis.Ultradifferentiable.KomatsuAssoc` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Ultradifferentiable/KomatsuAssoc.lean) · 66 public theorems · 9 definitions · 1,396 lines

This module extends the factorial-free weight-sequence calculus from `PaperLib.Analysis.Ultradifferentiable.Weight` to general positive log-convex sequences `M : ℕ → ℝ` without standing `M 0 = 1` or monotonicity normalization.

**Main declarations**

- `Ultradifferentiable.IsPosWeightSeq`, `Ultradifferentiable.IsNormalizedWeight`, `Ultradifferentiable.IsLogConvexWeight`: positive, normalized (`1 = M 0 ≤ M 1`), and log-convex weight sequences, with bridges to `IsWeightSeq`.
- `Ultradifferentiable.WeightDom`, `Ultradifferentiable.WeightEquiv`: exponential-shift domination `M ⪯ N` and equivalence `M ≈ N` for general positive sequences.
- `Ultradifferentiable.exists_lc_tail_eq`: normalization-tail matching for proper log-convex sequences (`N j = M j` for large `j` with `IsWeightSeq N` and `IsProperWeight N`).
- `Ultradifferentiable.normAssocWeight`: normalized associated weight function `ω_M(t) = sup_{j ≥ 0} log (M 0 * t^j / M j)`.
- `Ultradifferentiable.normAssocWeight_eq_intervalIntegral`, `Ultradifferentiable.normAssocWeight_eq_intervalIntegral_quot`: Mandelbrojt–Komatsu integral representation `ω_M(t) = ∫ u in 0..t, Σ_M(u) / u = ∫ u in μ_1..t, Σ_M(u) / u`.
- `Ultradifferentiable.komatsu_weight_duality`: Komatsu reconstruction formula `M j = M 0 * sup_{t > 0} t^j / exp (ω_M(t))`.
- `Ultradifferentiable.bmtMatrixSeq`, `Ultradifferentiable.bmtLogPowerWeight`: Braun–Meise–Taylor associated weight matrices and exact closed forms for `(max 0 (log t)) ^ s`.

**Sources**: [Rainer & Schindl 2014](https://doi.org/10.4064/sm224-2-1), *Composition in ultradifferentiable classes*; [Kriegl, Michor & Rainer 2009](https://doi.org/10.1016/j.jfa.2009.03.003), *The convenient setting for non-quasianalytic Denjoy-Carleman differentiable mappings*; [Rodino 1993](https://doi.org/10.1142/1550), *Linear Partial Differential Operators in Gevrey Spaces*; [Hörmander 2005](https://doi.org/10.1007/b138375), *The Analysis of Linear Partial Differential Operators II*


### Logarithmic Denjoy–Carleman Weights and Canonical Witnesses

`PaperLib.Analysis.Ultradifferentiable.LogWeight` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Ultradifferentiable/LogWeight.lean) · 27 public theorems · 3 definitions · 731 lines

This module constructs the canonical logarithmic family of quasianalytic Denjoy–Carleman weight sequences `logWeight a k = (log (k + e)) ^ (a * k)` and verifies all standing weight hypotheses, properness, moderate growth, and the full subcritical scale-growth hierarchy `(G_β)` for `0 < a ≤ 1`. It also supplies nontrivial positive and negative witnesses separating the weight predicates: the constant weight `fun _ ↦ 1` (analytic, non-proper), the factorial Gevrey weight `fun k ↦ (k ! : ℝ)` (proper, moderate growth, non-quasianalytic), and the super-exponential weight `fun k ↦ 2 ^ (k ^ 2)` (proper and differentiation-stable, yet lacking moderate growth and `(G_0)`).

**Main declarations**

- `Ultradifferentiable.logWeight`: logarithmic weight sequence `(log (k + e)) ^ (a * k)`.
- `Ultradifferentiable.isWeightSeq_logWeight`: `IsWeightSeq (logWeight a)` for `0 ≤ a`.
- `Ultradifferentiable.isProperWeight_logWeight`: `IsProperWeight (logWeight a)` for `0 < a`.
- `Ultradifferentiable.isQuasianalyticWeight_logWeight`: `IsQuasianalyticWeight (logWeight a)` for `0 ≤ a ≤ 1`.
- `Ultradifferentiable.hasScaleGrowth_logWeight_inv`, `Ultradifferentiable.hasScaleGrowth_logWeight`: scale-growth condition `(G_{1/a})` for `0 < a` and `(G_β)` for `0 < a ≤ 1`, `β < 1`.
- `Ultradifferentiable.hasModerateGrowth_logWeight`, `Ultradifferentiable.isDiffStable_logWeight`: moderate growth and differentiation stability of `logWeight a` for `0 < a`.
- Constant-weight, factorial Gevrey-weight, and super-exponential-weight witnesses separating `IsWeightSeq`, `IsProperWeight`, `IsQuasianalyticWeight`, `IsDiffStable`, and `HasModerateGrowth`.

**Sources**: [Thilliez 2007](https://doi.org/10.1016/j.exmath.2007.04.001), *On quasianalytic local rings*; [Cohen 1968](https://doi.org/10.1080/00029890.1968.11970944), *A Simple Proof of the Denjoy-Carleman Theorem*; [Rodino 1993](https://doi.org/10.1142/1550), *Linear Partial Differential Operators in Gevrey Spaces*; [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*


### Periodic Roumieu Banach Step Spaces and Compact Bonding Maps

`PaperLib.Analysis.Ultradifferentiable.PeriodicRoumieu.Banach` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Ultradifferentiable/PeriodicRoumieu/Banach.lean) · 24 public theorems · 4 definitions · 686 lines

Banach step spaces `RoumieuBanach ω n k` at scale `λ_k = k + 1` on `PeriodicTorus n`, completeness (`CompleteSpace`), superlinear Young conjugate step separation `tendsto_youngConjugate_step_diff_atTop`, and compactness of the canonical inclusion `roumieuStepMap hω n k` via Arzelà–Ascoli (`isCompactOperator_roumieuStepMap`).

**Public declarations** (extracted from source; the module docstring lists none)

`bmtMatrixSeq_eq_exp_youngConjugate`, `HasRoumieuBound`, `hasRoumieuBound_def`, `hasRoumieuBound_iff`, `roumieu_exp_mono`, `HasRoumieuBound.mono_lam`, `hasRoumieuBound_zero`, `HasRoumieuBound.add`, `HasRoumieuBound.neg`, `HasRoumieuBound.smul`, `roumieuNorm`, `roumieuNorm_nonneg`, `hasRoumieuBound_roumieuNorm`, `roumieuNorm_le_of_bound`, `roumieuNorm_zero`, `roumieuNorm_smul`, `RoumieuBanach`, `ext`, `coe_neg`, `coe_sub`, `hasRoumieuBound_norm`, `norm_partialDerivVec_le`, `norm_apply_le`, `tendsto_youngConjugate_step_diff_atTop`, `roumieuStepMap`, `coe_roumieuStepMap`, `roumieuStepMap_injective`, `isCompactOperator_roumieuStepMap`

**Sources**: [Braun, Meise & Taylor 1990](https://doi.org/10.1007/bf03322459), *Ultradifferentiable functions and Fourier analysis*; [Rainer & Schindl 2014](https://doi.org/10.4064/sm224-2-1), *Composition in ultradifferentiable classes*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Rodino 1993](https://doi.org/10.1142/1550), *Linear Partial Differential Operators in Gevrey Spaces*


### Fourier Characterization and Series Convergence in `PeriodicRoumieu`

`PaperLib.Analysis.Ultradifferentiable.PeriodicRoumieu.Fourier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Ultradifferentiable/PeriodicRoumieu/Fourier.lean) · 15 public theorems · 2 definitions · 882 lines

Full Fourier-series characterization of the periodic Roumieu space $\mathcal{E}_{\{\omega\}}(\mathbb{T}^n)$, Young–Legendre Fourier decay estimates, summability of BMT exponential weights on $\mathbb{Z}^n$, and norm and Silva-topology convergence of Fourier expansions.

**Main declarations**

- `Ultradifferentiable.pow_mul_norm_torusFourierCoeff_le`, `Ultradifferentiable.torusFourierCoeff_partialDerivVec`: Fourier coefficients of partial derivatives and coordinate-wise decay bounds on `PeriodicTorus n`.
- `Ultradifferentiable.summable_exp_neg_mul_bmt_sum_abs`: summability of `ξ ↦ exp (-ε * ω (∑ i, |ξ i|))` over `Fin n → ℤ`.
- `Ultradifferentiable.isPeriodicRoumieu_iff_fourierDecay`: exact equivalence between `IsPeriodicRoumieu ω f` and sub-exponential BMT Fourier decay on `Fin n → ℤ`.
- `Ultradifferentiable.hasSum_torusFourier_roumieuBanach`, `Ultradifferentiable.hasSum_torusFourier_periodicRoumieu`: norm and Silva-topology convergence of the Fourier series `∑' ξ, torusFourierCoeff f.1 ξ • torusFourierElement ω ξ` to `f`.

**Sources**: [Braun, Meise & Taylor 1990](https://doi.org/10.1007/bf03322459), *Ultradifferentiable functions and Fourier analysis*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Rodino 1993](https://doi.org/10.1142/1550), *Linear Partial Differential Operators in Gevrey Spaces*


### Partial Fourier Characterization on Product Tori $\mathbb{T}^{n+m}$

`PaperLib.Analysis.Ultradifferentiable.PeriodicRoumieu.PartialFourier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Ultradifferentiable/PeriodicRoumieu/PartialFourier.lean) · 10 public theorems · 8 definitions · 1,211 lines

Splitting homeomorphism $\mathbb{T}^{n+m} \simeq \mathbb{T}^n \times \mathbb{T}^m$, partial Fourier coefficients $\hat{\psi}(t, \xi)$ with respect to the second block of variables, commutation of partial differentiation in $t$ under the torus integral, and the mixed partial-derivative / sub-exponential Fourier-decay characterization of $\mathcal{E}_{\{\omega\}}(\mathbb{T}^{n+m})$.

**Main declarations**

- `Ultradifferentiable.torusSplitHomeo`: canonical homeomorphism `PeriodicTorus (n + m) ≃ₜ PeriodicTorus n × PeriodicTorus m`.
- `Ultradifferentiable.partialTorusFourierCoeff`: partial Fourier coefficient $\hat{\psi}(t, \xi)$ in the second torus block.
- `Ultradifferentiable.HasPartialFourierRoumieuDecay`: joint derivative/decay predicate $|\partial_t^\alpha \hat{\psi}(t, \xi)| \le C \exp(\lambda^{-1} \varphi^*(|\alpha|\lambda)) \exp(-\varepsilon \omega(\sum |\xi_j|))$.
- `Ultradifferentiable.isPeriodicRoumieu_split_iff_partialFourierDecay`: exact equivalence between `IsPeriodicRoumieu ω ψ` and continuity together with `HasPartialFourierRoumieuDecay`.

**Sources**: [Braun, Meise & Taylor 1990](https://doi.org/10.1007/bf03322459), *Ultradifferentiable functions and Fourier analysis*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Rodino 1993](https://doi.org/10.1142/1550), *Linear Partial Differential Operators in Gevrey Spaces*


### Periodic Roumieu Silva Space and Strong Dual Equivalence

`PaperLib.Analysis.Ultradifferentiable.PeriodicRoumieu.Silva` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Ultradifferentiable/PeriodicRoumieu/Silva.lean) · 21 public theorems · 6 definitions · 378 lines

The periodic Roumieu algebra `PeriodicRoumieu ω n` equipped with its DFS inductive-limit locally convex topology over the compact Banach steps `RoumieuBanach ω n k`, point-evaluation separation (`SeparatingDual`, `T2Space`), bounded-set regularity (`isVonNBounded_periodicRoumieu_iff`), and canonical strong-dual projective-limit equivalence (`periodicRoumieuStrongDualEquiv`).

**Public declarations** (extracted from source; the module docstring lists none)

`IsPeriodicRoumieu`, `isPeriodicRoumieu_def`, `isPeriodicRoumieu_iff`, `IsPeriodicRoumieu.isSmoothTorus`, `IsPeriodicRoumieu.continuous`, `isPeriodicRoumieu_iff_exists_nat`, `isPeriodicRoumieu_zero`, `isPeriodicRoumieu_one`, `IsPeriodicRoumieu.add`, `IsPeriodicRoumieu.neg`, `IsPeriodicRoumieu.sub`, `IsPeriodicRoumieu.smul`, `HasRoumieuBound.mul`, `IsPeriodicRoumieu.mul`, `PeriodicRoumieu`, `ext`, `roumieuIncl`, `inclCLM`, `inclCLM_apply`, `evalCLM`, `evalCLM_apply`, `inclCLM_comp`, `inclCLM_injective`, `inclCLM_cover`, `final_continuous`, `isVonNBounded_periodicRoumieu_iff`, `periodicRoumieuStrongDualEquiv`

**Sources**: [Braun, Meise & Taylor 1990](https://doi.org/10.1007/bf03322459), *Ultradifferentiable functions and Fourier analysis*; [Kriegl, Michor & Rainer 2009](https://doi.org/10.1016/j.jfa.2009.03.003), *The convenient setting for non-quasianalytic Denjoy-Carleman differentiable mappings*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Rodino 1993](https://doi.org/10.1142/1550), *Linear Partial Differential Operators in Gevrey Spaces*


### Periodic Torus Carrier, Haar Measure, Fourier Modes, and Complex Multi-Index Calculus

`PaperLib.Analysis.Ultradifferentiable.PeriodicRoumieu.Torus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Ultradifferentiable/PeriodicRoumieu/Torus.lean) · 46 public theorems · 12 definitions · 605 lines

Foundational torus carrier `PeriodicTorus n = Fin n → AddCircle (2 * Real.pi)`, normalized Haar probability measure `torusMeasure n`, rescaling identification with `UnitAddTorus (Fin n)`, orthonormal Fourier basis `torusFourier`, Fourier coefficients `torusFourierCoeff`, and complex multi-index calculus helpers (`partialDerivVec_comp_clm`, `partialDerivVec_mul_complex`, `norm_iteratedFDeriv_le_of_partialDerivVec`).

**Public declarations** (extracted from source; the module docstring lists none)

`PeriodicTorus`, `torusCoe`, `torusCoe_apply`, `torusCoe_add`, `continuous_torusCoe`, `surjective_torusCoe`, `isOpenQuotientMap_torusCoe`, `torusLift`, `torusLift_apply`, `periodic_torusLift`, `torusCoe_eq_iff`, `torusMeasure`, `integral_torusMeasure_add_right`, `volume_periodicTorus_eq`, `integral_torusMeasure_eq_volume`, `circleToUnitAddEquiv`, `circleToUnitHomeo`, `circleToUnitHomeo_apply_mk`, `circleToUnitHomeo_symm_apply_mk`, `torusToUnitHomeo`, `torusToUnitMeasurableEquiv`, `torusToUnitHomeo_apply`, `torusToUnitHomeo_symm_apply`, `measurePreserving_torusToUnitMeasurableEquiv`, `IsSmoothTorus`, `isSmoothTorus_def`, `isSmoothTorus_iff`, `IsSmoothTorus.continuous`, `isSmoothTorus_zero`, `isSmoothTorus_one`, `IsSmoothTorus.add`, `IsSmoothTorus.neg`, `IsSmoothTorus.smul`, `IsSmoothTorus.mul`, `exists_continuous_descend_of_periodic`, `torusFourier`, `norm_torusFourier_apply`, `torusFourier_eq_mFourier`, `torusFourier_lift`, `torusFourier_continuous` …

**Sources**: [Braun, Meise & Taylor 1990](https://doi.org/10.1007/bf03322459), *Ultradifferentiable functions and Fourier analysis*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*


### Carleman's Quasianalyticity Theorem in One and Several Variables

`PaperLib.Analysis.Ultradifferentiable.Quasianalytic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Ultradifferentiable/Quasianalytic.lean) · 4 public theorems · 1 definitions · 984 lines

This module proves the forward direction of the Denjoy–Carleman quasianalyticity theorem under standard Lean axioms : if `M` is a quasianalytic weight sequence (`∑_k M_k / ((k + 1) M_{k + 1}) = ∞`), then any `C^M` function vanishing to infinite order at a point vanishes identically on a connected domain.

**Main declarations**

- `Ultradifferentiable.eq_zero_on_Icc_of_iteratedDerivWithin_eq_zero`: 1D Carleman quasianalyticity on `[a, b]` (`a < b`) using intrinsic `iteratedDerivWithin` on `Set.Icc a b`.
- `Ultradifferentiable.eq_zero_on_Icc_of_iteratedDeriv_eq_zero`: 1D Carleman quasianalyticity on `[a, b]` for functions smooth at every point of `Set.Icc a b` (`ContDiffAt ℝ ∞ f x`).
- `Ultradifferentiable.IsDenjoyCarlemanOn.eq_zero_of_forall_partialDerivVec_eq_zero`: `d`-dimensional Carleman quasianalyticity on preconnected open sets `U ⊆ Fin d → ℝ`.
- `Ultradifferentiable.IsDenjoyCarlemanAt.eventuallyEq_zero_of_forall_partialDerivVec_eq_zero`: germ-level quasianalyticity at a point `x₀`.

**Sources**: [Cohen 1968](https://doi.org/10.1080/00029890.1968.11970944), *A Simple Proof of the Denjoy-Carleman Theorem*; [Thilliez 2007](https://doi.org/10.1016/j.exmath.2007.04.001), *On quasianalytic local rings*; [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Rodino 1993](https://doi.org/10.1142/1550), *Linear Partial Differential Operators in Gevrey Spaces*


### Roumieu and Beurling Ultradifferentiable Classes and Derivation Closedness

`PaperLib.Analysis.Ultradifferentiable.RoumieuBeurling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Ultradifferentiable/RoumieuBeurling.lean) · 67 public theorems · 14 definitions · 1,356 lines

This module defines the factorial-free Roumieu `E_{M}(U)` and Beurling `E_{(M)}(U)` classes of ultradifferentiable functions on open sets `U ⊆ Fin d → ℝ`, their mixed/weight-matrix counterparts `E_{ℳ}(U)` and `E_{(ℳ)}(U)`, bridges to `IsDenjoyCarlemanOn` via `facWeight`, and full characterizations of derivation closedness under standard Lean axioms.

**Main declarations**

- `Ultradifferentiable.HasWeightBoundsOn`, `Ultradifferentiable.IsRoumieuOn`, `Ultradifferentiable.IsBeurlingOn`: uniform Komatsu-style weight bounds on compact subsets and Roumieu/Beurling classes `E_{M}(U)` and `E_{(M)}(U)`.
- `Ultradifferentiable.IsRoumieuDiffClosed`, `Ultradifferentiable.IsBeurlingDiffClosed`: closedness of Roumieu and Beurling classes under coordinate partial derivatives.
- `Ultradifferentiable.IsMixedDiffStable`: mixed condition `(M, N)_{dc}` (`M (k + 1) ≤ D^(k + 1) N k`).
- `Ultradifferentiable.IsMatrixRoumieuOn`, `Ultradifferentiable.IsMatrixBeurlingOn`, `Ultradifferentiable.IsMatrixRoumieuDiffClosed`, `Ultradifferentiable.IsMatrixBeurlingDiffClosed`, `Ultradifferentiable.IsMatrixRoumieuDiffStable`, `Ultradifferentiable.IsMatrixBeurlingDiffStable`: weight-matrix classes and their Roumieu/Beurling derivation-closedness conditions.
- `Ultradifferentiable.isDenjoyCarlemanOn_iff_isRoumieuOn_facWeight`, `Ultradifferentiable.isDiffStable_facWeight_iff`: bridges to factorial Denjoy–Carleman classes.
- `Ultradifferentiable.isRoumieuDiffClosed_iff_isDiffStable`, `Ultradifferentiable.isBeurlingDiffClosed_iff_isDiffStable`: full derivation-closedness characterizations for proper log-convex sequences (`IsLogConvexWeight`, `IsProperWeight`).
- `Ultradifferentiable.isMatrixRoumieuDiffClosed_iff_isMatrixRoumieuDiffStable`, `Ultradifferentiable.isMatrixBeurlingDiffClosed_iff_isMatrixBeurlingDiffStable`: weight-matrix derivation-closedness characterizations.

**Sources**: [Kriegl, Michor & Rainer 2009](https://doi.org/10.1016/j.jfa.2009.03.003), *The convenient setting for non-quasianalytic Denjoy-Carleman differentiable mappings*; [Kriegl, Michor & Rainer 2011](https://doi.org/10.1016/j.jfa.2011.05.019), *The convenient setting for quasianalytic Denjoy-Carleman differentiable mappings*; [Rainer & Schindl 2014](https://doi.org/10.4064/sm224-2-1), *Composition in ultradifferentiable classes*; [Rodino 1993](https://doi.org/10.1142/1550), *Linear Partial Differential Operators in Gevrey Spaces*; [Hörmander 2005](https://doi.org/10.1007/b138375), *The Analysis of Linear Partial Differential Operators II*


### Denjoy–Carleman Weight Sequences, Associated Functions, and Scale-Growth Calculus

`PaperLib.Analysis.Ultradifferentiable.Weight` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Ultradifferentiable/Weight.lean) · 69 public theorems · 12 definitions · 1,037 lines

Weight-sequence calculus for factorial-free Denjoy–Carleman weights `M : ℕ → ℝ`, their associated functions `h_M`, `ω_M`, and `Λ_M = log ∘ ω_M`, and the scale-growth hierarchy `(G_β)`.

**Main declarations**

- `Ultradifferentiable.IsWeightSeq`, `Ultradifferentiable.weightQuot`: normalized (`M 0 = 1`), monotone, logarithmically convex weights; monotonicity of quotients `μ_k = M_k / M_{k-1}`, product formula, and supermultiplicativity `M j * M k ≤ M (j + k)`.
- `Ultradifferentiable.IsDiffStable`, `Ultradifferentiable.IsQuasianalyticWeight`, `Ultradifferentiable.IsProperWeight`, `Ultradifferentiable.HasModerateGrowth`, `Ultradifferentiable.ExpEquiv`: standing stability, quasianalyticity, properness, moderate growth, and exponential equivalence.
- `Ultradifferentiable.assocInf`, `Ultradifferentiable.assocWeight`, `Ultradifferentiable.logAssocWeight`, `Ultradifferentiable.quotCount`: associated functions `h_M`, `ω_M`, `Λ_M`, and quotient counting function `N_M(T) = #{k ≥ 1 : μ_k ≤ T}`, with attainment, below-minimum bound, little-o decay, weight duality, and `ω_M(T) = ∑_{1 ≤ k ≤ N_M(T)} log (T / μ_k)`.
- `Ultradifferentiable.HasScaleGrowth`: condition `(G_β)`, `h_M`-equivalence, `(G_0) ↔ HasModerateGrowth`, monotonicity in `β`, `ExpEquiv` invariance, fixed-loss absorption, and continuation-loss absorption.

**Sources**: [Thilliez 2007](https://doi.org/10.1016/j.exmath.2007.04.001), *On quasianalytic local rings*; [Kriegl, Michor & Rainer 2011](https://doi.org/10.1016/j.jfa.2011.05.019), *The convenient setting for quasianalytic Denjoy-Carleman differentiable mappings*; [Rodino 1993](https://doi.org/10.1142/1550), *Linear Partial Differential Operators in Gevrey Spaces*; [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*


