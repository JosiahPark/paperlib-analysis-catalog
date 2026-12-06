# Subnormal Operator

Area `PaperLib.Analysis.SubnormalOperator` of DeepMind's PaperLib: 10 modules, 209 public theorems, 44 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 28 | Subnormal Operators, Minimal Normal Extensions, and Uniqueness |
| `CPD` | 24 | Conditionally Positive Definite Operators and Lévy–Khintchine Representation |
| `CPDSubnormality` | 17 | Subnormality, Power Defect Measures, and $m$-Isometries for CPD Operators |
| `EntirePositiveDefinite` | 15 | Entire Functions with Nonnegative Taylor Coefficients and Subnormality |
| `Lambert` | 6 | Embry's Subnormality Criterion and Lambert's Moment Characterization |
| `MomentSequence` | 31 | Positive Definite, Conditionally Positive Definite, and Stieltjes Moment Sequences |
| `Quasinormal` | 12 | Quasinormal Operators, Subnormal Extensions, and Embry's Criterion |
| `Semispectral` | 30 | Semispectral Measures, Norm Equality, and Strong Stability of Subnormal Operators |
| `Spectrum` | 9 | Spectral Inclusion, Hole Filling, and Rotational Invariance for Subnormal Operators |
| `WeightedShift` | 37 | Unilateral Weighted Shift Operators, Subnormality, and Polynomial `3`-Isometries |

### Subnormal Operators, Minimal Normal Extensions, and Uniqueness

`PaperLib.Analysis.SubnormalOperator.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SubnormalOperator/Basic.lean) · 28 public theorems · 3 definitions · 691 lines

Foundational theory of subnormal bounded linear operators on complex Hilbert spaces:

- Normal extensions (`ContinuousLinearMap.IsNormalExtension`), minimal normal extensions (`ContinuousLinearMap.IsMinimalNormalExtension`), and subnormality (`ContinuousLinearMap.IsSubnormal`), together with `_def` and `@[simp, grind =] _iff` APIs.
- Closed reducing minimal restriction (`IsNormalExtension.exists_minimal_restriction`) onto the closed linear span of `{(N.adjoint ^ j * N ^ k) (ι h)}`, and its converse density theorem (`IsMinimalNormalExtension.span_adjoint_pow_dense`).
- Bram–Halmos universe-lowering construction (`IsNormalExtension.exists_minimal_type_u`, `IsSubnormal.of_isNormalExtension`, `IsSubnormal.exists_isMinimalNormalExtension`) realizing any normal extension on a space in an arbitrary universe `Type v` as a minimal normal extension in the base universe `Type u`.
- Operator hierarchy inclusions: normal implies subnormal (`IsStarNormal.isSubnormal`), and subnormal implies hyponormal (`IsSubnormal.isHyponormal`), paranormal (`IsSubnormal.isParanormal`), normaloid (`IsSubnormal.isNormaloid`), completely normaloid (`IsSubnormal.isCompletelyNormaloid`), and power-closed (`IsSubnormal.pow`).
- Uniqueness of minimal normal extensions up to intertwining unitary equivalence across arbitrary universes (`IsMinimalNormalExtension.exists_linearIsometryEquiv`).

**Main declarations**

- `ContinuousLinearMap.IsNormalExtension`, `ContinuousLinearMap.isNormalExtension_def`, `ContinuousLinearMap.isNormalExtension_iff`, `ContinuousLinearMap.IsNormalExtension.pow`, `ContinuousLinearMap.IsNormalExtension.pow_extension`, `ContinuousLinearMap.IsNormalExtension.adjoint_eq`, `ContinuousLinearMap.IsNormalExtension.norm_le`.
- `ContinuousLinearMap.IsMinimalNormalExtension`, `ContinuousLinearMap.isMinimalNormalExtension_def`, `ContinuousLinearMap.isMinimalNormalExtension_iff`, `ContinuousLinearMap.IsMinimalNormalExtension.span_adjoint_pow_dense`, `ContinuousLinearMap.IsNormalExtension.exists_minimal_restriction`.
- `ContinuousLinearMap.IsSubnormal`, `ContinuousLinearMap.isSubnormal_def`, `ContinuousLinearMap.isSubnormal_iff`, `ContinuousLinearMap.IsNormalExtension.exists_minimal_type_u`, `ContinuousLinearMap.IsSubnormal.of_isNormalExtension`, `ContinuousLinearMap.IsSubnormal.exists_isMinimalNormalExtension`.
- `IsStarNormal.isMinimalNormalExtension_id`, `IsStarNormal.isSubnormal`, `ContinuousLinearMap.IsSubnormal.isHyponormal`, `ContinuousLinearMap.IsSubnormal.isParanormal`, `ContinuousLinearMap.IsSubnormal.isNormaloid`, `ContinuousLinearMap.IsSubnormal.isCompletelyNormaloid`, `ContinuousLinearMap.IsSubnormal.pow`.
- `ContinuousLinearMap.IsNormalExtension.inner_adjoint_pow_mul_pow`, `ContinuousLinearMap.IsMinimalNormalExtension.exists_linearIsometryEquiv`.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SubnormalOperator / Basic. (28 declarations; Bram 1955; Olin 1976; Putnam 1971; Trent 1981)

**Sources**: [Sz.-Nagy, Foias, Bercovici & Kérchy 2010](https://doi.org/10.1007/978-1-4419-6094-8), *Harmonic Analysis of Operators on Hilbert Space*; [Yosida 1965](https://doi.org/10.1007/978-3-642-52814-9), *Functional Analysis*; [Bram 1955](https://doi.org/10.1215/s0012-7094-55-02207-9), *Subnormal operators*; [Xia 2014](https://doi.org/10.1142/9419), *Analytic Theory of Subnormal Operators*; [Olin 1976](https://doi.org/10.2140/pjm.1976.63.221), *Functional relationships between a subnormal operator and its minimal normal extension*; [Putnam 1971](https://doi.org/10.1307/mmj/1029000584), *Ranges of normal and subnormal operators*; [Trent 1981](https://doi.org/10.2140/pjm.1981.93.459), *New conditions for subnormality*


### Conditionally Positive Definite Operators and Lévy–Khintchine Representation

`PaperLib.Analysis.SubnormalOperator.CPD` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SubnormalOperator/CPD.lean) · 24 public theorems · 11 definitions · 1,251 lines

Theory of conditionally positive definite (`CPD`) bounded linear operators on complex Hilbert spaces:

- `ContinuousLinearMap.IsCPD`: an operator `T : H →L[ℂ] H` is conditionally positive definite if every orbit norm-squared sequence `n ↦ ‖(T ^ n) h‖ ^ 2` is conditionally positive definite (`MomentSequence.IsCPDSeq`).
- Closure and scaling characterizations: every subnormal operator is CPD (`IsSubnormal.isCPD`), CPD operators are closed under powers (`IsCPD.pow`), and scaling stability `∀ α > 0, ((α : ℂ) • T).IsCPD` implies subnormality (`isSubnormal_of_forall_smul_isCPD`).
- Defect semispectral measure representation: `T` is CPD if and only if there exists a compactly supported semispectral measure `M` on `ℝ≥0` satisfying `(T.adjoint ^ n) ∘L aglerDefect 2 T ∘L (T ^ n) = integral M (fun x : ℝ≥0 ↦ (x : ℂ) ^ n)` for all `n : ℕ` (`isCPD_iff_exists_semispectralMeasure_aglerDefect`), with uniqueness (`semispectralMeasure_aglerDefect_eq_of_moments`, `IsCPD.existsUnique_aglerDefect_measure`) and canonical measure `IsCPD.aglerDefectMeasure` supported in `Set.Icc 0 ⟨‖T‖ ^ 2, sq_nonneg ‖T‖⟩`.
- Lévy–Khintchine representing triplet `(B, C, F)` (`CPDRepresentingTriplet`): `T` is CPD if and only if it admits a unique triplet `(B, C, F)` with `B` self-adjoint, `C` positive, and `F` compactly supported on `ℝ≥0` with `F({1}) = 0` representing `(T†)^n T^n` via `MomentSequence.cpdPolyQ` (`isCPD_iff_exists_cpdRepresentingTriplet`, `IsCPD.existsUnique_cpdRepresentingTriplet`, `IsCPD.representingTriplet`), together with exact linkage formulas relating `(B, C, F)` and `IsCPD.aglerDefectMeasure`.

**Main declarations**

- `ContinuousLinearMap.IsCPD`, `ContinuousLinearMap.isCPD_def`, `ContinuousLinearMap.isCPD_iff`, `ContinuousLinearMap.IsCPD.isCPDSeq`.
- `ContinuousLinearMap.IsSubnormal.isCPD`, `ContinuousLinearMap.IsCPD.pow`, `ContinuousLinearMap.isSubnormal_of_forall_smul_isCPD`.
- `ContinuousLinearMap.isCPD_iff_exists_semispectralMeasure_aglerDefect`, `ContinuousLinearMap.semispectralMeasure_aglerDefect_eq_of_moments`, `ContinuousLinearMap.IsCPD.existsUnique_aglerDefect_measure`, `ContinuousLinearMap.IsCPD.aglerDefectMeasure`, `ContinuousLinearMap.IsCPD.isSupportedIn_aglerDefectMeasure`, `ContinuousLinearMap.IsCPD.hasCompactSupport_aglerDefectMeasure`, `ContinuousLinearMap.IsCPD.adjoint_pow_comp_aglerDefect_two_comp_eq_integral`.
- `ContinuousLinearMap.CPDRepresentingTriplet`, `ContinuousLinearMap.isCPD_iff_exists_cpdRepresentingTriplet`, `ContinuousLinearMap.IsCPD.existsUnique_cpdRepresentingTriplet`, `ContinuousLinearMap.IsCPD.representingTriplet`, `ContinuousLinearMap.IsCPD.tripletB`, `ContinuousLinearMap.IsCPD.tripletC`, `ContinuousLinearMap.IsCPD.tripletF`, `ContinuousLinearMap.IsCPD.isSelfAdjoint_tripletB`, `ContinuousLinearMap.IsCPD.isPositive_tripletC`, `ContinuousLinearMap.IsCPD.hasCompactSupport_tripletF`, `ContinuousLinearMap.IsCPD.op_tripletF_singleton_one`, `ContinuousLinearMap.IsCPD.triplet_moment_eq`, `ContinuousLinearMap.IsCPD.tripletB_add_tripletC`, `ContinuousLinearMap.IsCPD.tripletC_eq`, `ContinuousLinearMap.IsCPD.aglerDefectMeasure_eq_tripletF_add_dirac`, `ContinuousLinearMap.IsCPD.tripletF_op_eq_diff_singleton`, `ContinuousLinearMap.IsCPD.tripletF_op_eq_sub_ite`.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SubnormalOperator / CPD. (24 declarations; Stochel & Szafraniec 1998; Athavale & Pedersen 1990; Trent 1981)

**Sources**: [Sz.-Nagy, Foias, Bercovici & Kérchy 2010](https://doi.org/10.1007/978-1-4419-6094-8), *Harmonic Analysis of Operators on Hilbert Space*; [Xia 2014](https://doi.org/10.1142/9419), *Analytic Theory of Subnormal Operators*; [Stochel & Szafraniec 1998](https://doi.org/10.1006/jfan.1998.3284), *The Complex Moment Problem and Subnormality: A Polar Decomposition Approach*; [Athavale & Pedersen 1990](https://doi.org/10.1016/0022-247x(90)90314-6), *Moment problems and subnormality*; [Schoenberg 1938](https://doi.org/10.2307/1968466), *Metric Spaces and Completely Monotone Functions*; [Trent 1981](https://doi.org/10.2140/pjm.1981.93.459), *New conditions for subnormality*


### Subnormality, Power Defect Measures, and $m$-Isometries for CPD Operators

`PaperLib.Analysis.SubnormalOperator.CPDSubnormality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SubnormalOperator/CPDSubnormality.lean) · 17 public theorems · 3 definitions · 1,166 lines

This module develops three structural theorems on conditionally positive definite (`CPD`) bounded linear operators on a complex Hilbert space `H`:

1. **Subnormality characterization via the Lévy–Khintchine triplet**: `T` is subnormal if and only if `T` is CPD and its canonical representing triplet `(B, C, F)` satisfies `(x - 1)⁻² ∈ L¹(F)` with `∫ (x - 1)⁻² dF ≤ 1`, `(x - 1)⁻¹ ∈ L¹(F)` with `B = ∫ (x - 1)⁻¹ dF`, and `C = 0`, in which case `F` coincides with the Agler defect semispectral measure `M` and the radial pushforward of the minimal-normal semispectral measure `G` satisfies `(G ∘ φ⁻¹)(Δ) = ∫_Δ (x - 1)⁻² dF + δ₁(Δ) (1 - ∫ (x - 1)⁻² dF)`.
2. **Power transformation law for Agler defect measures**: for every `n : ℕ` and CPD operator `T`, the Agler defect measure of `T ^ n` is the pushforward along `x ↦ x ^ n` of `(∑ j < n, x ^ j)^2 dM_T`.
3. **Reduction of `m`-isometric CPD operators to `3`-isometries**: every `3`-isometry is CPD with Agler defect measure `δ₁(aglerDefect 2 T)` supported in `{1}`, a CPD operator is a `3`-isometry if and only if its Agler defect measure is supported in `{1}`, and every `m`-isometric CPD operator is a `3`-isometry.

**Main declarations**

- `ContinuousLinearMap.IsCPD.isSubnormal_iff`, `ContinuousLinearMap.isSubnormal_iff_isCPD_triplet`, `ContinuousLinearMap.IsSubnormal.memL1_inv_sub_one_sq_tripletF`, `ContinuousLinearMap.IsSubnormal.integral_inv_sub_one_sq_tripletF_le_one`, `ContinuousLinearMap.IsSubnormal.memL1_inv_sub_one_tripletF`, `ContinuousLinearMap.IsSubnormal.tripletB_eq_integral_inv_sub_one`, `ContinuousLinearMap.IsSubnormal.tripletC_eq_zero`, `ContinuousLinearMap.IsSubnormal.tripletF_eq_aglerDefectMeasure`, `ContinuousLinearMap.IsSubnormal.radialSemispectralMeasure_op_eq_tripletF`.
- `ContinuousLinearMap.IsCPD.aglerDefectMeasure_pow`.
- `ContinuousLinearMap.IsMIsometry.isPositive_aglerDefect_two_of_three`, `ContinuousLinearMap.IsMIsometry.isCPD_of_three`, `ContinuousLinearMap.IsMIsometry.aglerDefectMeasure_of_three`, `ContinuousLinearMap.IsMIsometry.isSupportedIn_aglerDefectMeasure_singleton_one`, `ContinuousLinearMap.IsCPD.isMIsometry_three_iff_isSupportedIn_singleton_one`, `ContinuousLinearMap.IsCPD.isMIsometry_three_of_isMIsometry`, `ContinuousLinearMap.IsCPD.isSupportedIn_aglerDefectMeasure_singleton_one_of_isMIsometry`.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SubnormalOperator / CPDSubnormality. (17 declarations; Stochel & Szafraniec 1998; Agler & Stankus 1995; Athavale & Pedersen 1990)

**Sources**: [Sz.-Nagy, Foias, Bercovici & Kérchy 2010](https://doi.org/10.1007/978-1-4419-6094-8), *Harmonic Analysis of Operators on Hilbert Space*; [Xia 2014](https://doi.org/10.1142/9419), *Analytic Theory of Subnormal Operators*; [Stochel & Szafraniec 1998](https://doi.org/10.1006/jfan.1998.3284), *The Complex Moment Problem and Subnormality: A Polar Decomposition Approach*; [Agler & Stankus 1995](https://doi.org/10.1007/bf01261201), *m-isometric transformations of Hilbert space, II*; [Athavale & Pedersen 1990](https://doi.org/10.1016/0022-247x(90)90314-6), *Moment problems and subnormality*


### Entire Functions with Nonnegative Taylor Coefficients and Subnormality

`PaperLib.Analysis.SubnormalOperator.EntirePositiveDefinite` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SubnormalOperator/EntirePositiveDefinite.lean) · 15 public theorems · 3 definitions · 606 lines

Flags: states conjecture(s)

Theory of nonconstant entire functions with nonnegative Taylor coefficients at the origin and Jan Stochel's open problem on subnormality of Hilbert space contractions, proved under standard Lean axioms:

- The class `ContinuousLinearMap.IsNonconstEntireNonnegTaylor` of nonconstant entire functions `Φ : ℂ → ℂ` whose iterated derivatives at `0` are real and nonnegative, together with its everywhere-convergent power-series characterization `isNonconstEntireNonnegTaylor_iff_exists_hasSum`, real-line nonnegativity, closure under addition and positive scaling, and membership of `Complex.exp` and positive-degree monomials `z ↦ z ^ d`.
- Stochel's open conjecture `ContinuousLinearMap.StochelEntireSubnormalConjecture` asking whether every Hilbert space contraction `T` for which `n ↦ Φ(‖T^n h‖²)` is positive definite for all `h` and some `Φ` in this class must be subnormal, together with its conditional specialization.
- The unconditional converse (`IsSubnormal.entire_norm_pow_sq_posSemidef`): for every bounded subnormal operator `T` (without any norm bound) and every `Φ` in the class, the sequence `n ↦ Φ(‖T^n h‖²)` is positive definite for every vector `h`.
- Sharpness of the contractivity hypothesis (`exists_not_isSubnormal_entire_posSemidef`): a bounded non-contractive unilateral weighted shift `T` on `ℓ²(ℕ)` (`w_n = √((n + 2)/(n + 1))`) such that `n ↦ exp(‖T^n h‖²)` is positive definite for every `h`, yet `T` is not subnormal.

**Main declarations**

- `ContinuousLinearMap.IsNonconstEntireNonnegTaylor`, `isNonconstEntireNonnegTaylor_def`, `isNonconstEntireNonnegTaylor_iff`, `isNonconstEntireNonnegTaylor_iff_exists_hasSum`.
- `ContinuousLinearMap.IsNonconstEntireNonnegTaylor.im_ofReal_eq_zero`, `ContinuousLinearMap.IsNonconstEntireNonnegTaylor.ofReal_re_ofReal`, `ContinuousLinearMap.IsNonconstEntireNonnegTaylor.re_ofReal_nonneg`.
- `ContinuousLinearMap.isNonconstEntireNonnegTaylor_exp`, `ContinuousLinearMap.isNonconstEntireNonnegTaylor_pow`, `ContinuousLinearMap.IsNonconstEntireNonnegTaylor.add`, `ContinuousLinearMap.IsNonconstEntireNonnegTaylor.const_mul`.
- `ContinuousLinearMap.StochelEntireSubnormalConjecture`, `stochelEntireSubnormalConjecture_def`, `stochelEntireSubnormalConjecture_iff`, `ContinuousLinearMap.IsSubnormal.of_stochelEntireSubnormalConjecture`.
- `ContinuousLinearMap.IsSubnormal.entire_norm_pow_sq_posSemidef`, `ContinuousLinearMap.exists_not_isSubnormal_entire_posSemidef`.

**Literature-linked results**

- *conjecture, close match* — Jan Stochel's open conjecture (1990) asking whether every Hilbert space contraction T for which n ↦ Φ(‖T^n h‖²) is positive definite for all h and some nonconstant entire function Φ with nonnegative Taylor coefficients at 0 must be subnormal. (1 declaration; Stochel 1990; Stochel & Szafraniec 1998)
- *theorem, close match* — Theorems and structural results for SubnormalOperator / EntirePositiveDefinite. (15 declarations; Stochel 1990; Stochel & Szafraniec 1998; Bram 1955)

**Sources**: [Sz.-Nagy, Foias, Bercovici & Kérchy 2010](https://doi.org/10.1007/978-1-4419-6094-8), *Harmonic Analysis of Operators on Hilbert Space*; [Xia 2014](https://doi.org/10.1142/9419), *Analytic Theory of Subnormal Operators*; [Stochel 1990](https://doi.org/10.4064/sm-97-3-227-238), *Characterizations of subnormal operators*; [Stochel & Szafraniec 1998](https://doi.org/10.1006/jfan.1998.3284), *The Complex Moment Problem and Subnormality: A Polar Decomposition Approach*; [Bram 1955](https://doi.org/10.1215/s0012-7094-55-02207-9), *Subnormal operators*


### Embry's Subnormality Criterion and Lambert's Moment Characterization

`PaperLib.Analysis.SubnormalOperator.Lambert` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SubnormalOperator/Lambert.lean) · 6 public theorems · 6 definitions · 1,256 lines

Embry's operator-valued radial moment characterization of subnormal operators on a complex Hilbert space `H` and Lambert's scalar positive-definiteness characterization of subnormality via the sequences `n ↦ ‖(T ^ n) x‖ ^ 2`.

**Main declarations**

- `ContinuousLinearMap.isSubnormal_of_semispectralMeasure_nnreal`, `ContinuousLinearMap.isSubnormal_of_exists_semispectralMeasure_nnreal`, `ContinuousLinearMap.isSubnormal_iff_exists_semispectralMeasure_nnreal`: Embry's criterion characterizing subnormality of `T : H →L[ℂ] H` by the existence of a normalized compactly supported semispectral measure `G₀` on `ℝ≥0` satisfying `∀ n : ℕ, T.adjoint ^ n * T ^ n = integral G₀ (fun x : ℝ≥0 ↦ (x : ℂ) ^ n)`.
- `ContinuousLinearMap.semispectralMeasure_nnreal_eq_of_forall_adjoint_pow_mul_pow_eq`, `ContinuousLinearMap.exists_semispectralMeasure_nnreal_of_forall_isPDSeq`: construction and uniqueness of the compactly supported normalized radial semispectral measure `G₀` on `ℝ≥0` (supported in `Set.Icc 0 ⟨‖T‖ ^ 2, sq_nonneg ‖T‖⟩`) from positive definiteness of all orbit-norm sequences `n ↦ ‖(T ^ n) x‖ ^ 2`.
- `ContinuousLinearMap.isSubnormal_iff_forall_isPDSeq`: Lambert's theorem `T.IsSubnormal ↔ ∀ x : H, MomentSequence.IsPDSeq (fun n ↦ ‖(T ^ n) x‖ ^ 2)`.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SubnormalOperator / Lambert. (6 declarations; Lambert 1976; Bram 1955; Gellar & Wallen 1970)

**Sources**: [Sz.-Nagy, Foias, Bercovici & Kérchy 2010](https://doi.org/10.1007/978-1-4419-6094-8), *Harmonic Analysis of Operators on Hilbert Space*; [Paulsen 2003](https://doi.org/10.1017/cbo9780511546631), *Completely Bounded Maps and Operator Algebras*; [Lambert 1976](https://doi.org/10.1112/jlms/s2-14.3.476), *Subnormality and Weighted Shifts*; [Bram 1955](https://doi.org/10.1215/s0012-7094-55-02207-9), *Subnormal operators*; [Gellar & Wallen 1970](https://doi.org/10.3792/pja/1195520357), *Subnormal weighted shifts and the Halmos-Bram criterion*


### Positive Definite, Conditionally Positive Definite, and Stieltjes Moment Sequences

`PaperLib.Analysis.SubnormalOperator.MomentSequence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SubnormalOperator/MomentSequence.lean) · 31 public theorems · 5 definitions · 804 lines

Foundational scalar sequence theory for positive definiteness (`IsPDSeq`), conditional positive definiteness (`IsCPDSeq`), Stieltjes moment sequences on `ℝ≥0` (`IsStieltjesMomentSeq`), compact-support moment determinacy, exponential-growth support bounds, and the Lévy–Khintchine polynomials `Q_n` (`cpdPolyQ`).

**Main declarations**

- `MomentSequence.IsPDSeq`, `MomentSequence.IsCPDSeq`: positive definite and conditionally positive definite real sequences on `ℕ`, with real-scalar equivalences (`isPDSeq_iff_real`, `isCPDSeq_iff_real`).
- `MomentSequence.secondDiff`: second forward difference `γ (n + 2) - 2 * γ (n + 1) + γ n`, with the exact characterization `isCPDSeq_iff_isPDSeq_secondDiff`.
- `MomentSequence.isPDSeq_of_forall_isCPDSeq_mul_pow`: scaling criterion showing that if `n ↦ α ^ (2 * n) * γ n` is CPD for all `α > 0`, then `γ` is PD.
- `MomentSequence.IsStieltjesMomentSeq`: representation `γ n = ∫ x : ℝ≥0, (x : ℝ) ^ n ∂μ` by a finite Borel measure on `ℝ≥0`, Stieltjes's theorem `isStieltjesMomentSeq_iff_isPDSeq`, exponential-growth compact-support bound `measure_Ioi_eq_zero_of_integral_pow_le`, and compact determinacy `MeasureTheory.Measure.ext_of_forall_integral_pow_eq_of_support_nnreal`.
- `MomentSequence.cpdPolyQ`, `MomentSequence.mul_sq_sub_one_cpdPolyQ`, `MomentSequence.cpdPolyQ_eval_eq_div`, `MomentSequence.secondDiff_cpdPolyQ`, `MomentSequence.eq_add_mul_add_sum_cpdPolyQ_secondDiff`.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SubnormalOperator / MomentSequence. (31 declarations; Karlin & McGregor 1957; Jones, Thron & Waadeland 1980; Stochel & Szafraniec 1998)

**Sources**: [Xia 2014](https://doi.org/10.1142/9419), *Analytic Theory of Subnormal Operators*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Karlin & McGregor 1957](https://doi.org/10.1090/s0002-9947-1957-0091566-1), *The differential equations of birth-and-death processes, and the Stieltjes moment problem*; [Jones, Thron & Waadeland 1980](https://doi.org/10.1090/s0002-9947-1980-0580900-4), *A strong Stieltjes moment problem*; [Schoenberg 1938](https://doi.org/10.2307/1968466), *Metric Spaces and Completely Monotone Functions*; [Stochel & Szafraniec 1998](https://doi.org/10.1006/jfan.1998.3284), *The Complex Moment Problem and Subnormality: A Polar Decomposition Approach*


### Quasinormal Operators, Subnormal Extensions, and Embry's Criterion

`PaperLib.Analysis.SubnormalOperator.Quasinormal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SubnormalOperator/Quasinormal.lean) · 12 public theorems · 4 definitions · 742 lines

Further theory of subnormal and quasinormal bounded linear operators on complex Hilbert spaces:

- Closure of subnormality under restrictions to invariant subspaces (`IsSubnormal.restrict`) and finite `ℓ²` direct sums (`isSubnormal_piLp`).
- Simultaneous commuting unitary-and-self-adjoint dilation of an isometry commuting with a self-adjoint operator (`unitary_comm_extension_of_isometry_comm_selfAdjoint`), yielding Brown's theorem that every quasinormal operator is subnormal (`IsQuasinormal.commute_hyponormalIsometry_modulus`, `IsQuasinormal.isSubnormal`).
- Bundled semispectral measure `IsSubnormal.bundledSemispectralMeasure` on `ℂ` bridged to `IsSubnormal.semispectralMeasure` (`bundledSemispectralMeasure_op_eq`), with normalization, compact support, mixed-moment and radial-moment integral representations, and moment uniqueness.
- Embry's moment criterion for quasinormality (`isQuasinormal_iff_forall_adjoint_pow_mul_pow_eq`).

**Main declarations**

- `ContinuousLinearMap.IsSubnormal.restrict`, `ContinuousLinearMap.isSubnormal_piLp`.
- `ContinuousLinearMap.unitary_comm_extension_of_isometry_comm_selfAdjoint`, `ContinuousLinearMap.IsQuasinormal.commute_hyponormalIsometry_modulus`, `ContinuousLinearMap.IsQuasinormal.isSubnormal`.
- `ContinuousLinearMap.IsSubnormal.bundledSemispectralMeasure`, `ContinuousLinearMap.IsSubnormal.bundledSemispectralMeasure_op_eq`, `ContinuousLinearMap.IsSubnormal.isNormalized_bundledSemispectralMeasure`, `ContinuousLinearMap.IsSubnormal.hasCompactSupport_bundledSemispectralMeasure`, `ContinuousLinearMap.IsSubnormal.adjoint_pow_mul_pow_eq_integral_bundledSemispectralMeasure`, `ContinuousLinearMap.IsSubnormal.adjoint_pow_mul_pow_eq_integral_norm_sq`, `ContinuousLinearMap.IsSubnormal.bundledSemispectralMeasure_eq_of_moments`.
- `ContinuousLinearMap.isQuasinormal_iff_forall_adjoint_pow_mul_pow_eq`.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SubnormalOperator / Quasinormal. (12 declarations; Brown 1953; Bram 1955; Stinespring 1955)

**Sources**: [Sz.-Nagy, Foias, Bercovici & Kérchy 2010](https://doi.org/10.1007/978-1-4419-6094-8), *Harmonic Analysis of Operators on Hilbert Space*; [Holevo 2011](https://doi.org/10.1007/978-88-7642-378-9), *Probabilistic and Statistical Aspects of Quantum Theory*; [Brown 1953](https://doi.org/10.1090/s0002-9939-1953-0059483-2), *On a class of operators*; [Bram 1955](https://doi.org/10.1215/s0012-7094-55-02207-9), *Subnormal operators*; [Stinespring 1955](https://doi.org/10.1090/s0002-9939-1955-0069403-4), *Positive functions on C*-algebras*


### Semispectral Measures, Norm Equality, and Strong Stability of Subnormal Operators

`PaperLib.Analysis.SubnormalOperator.Semispectral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SubnormalOperator/Semispectral.lean) · 30 public theorems · 4 definitions · 748 lines

Semispectral measure theory and strong stability for subnormal operators on complex Hilbert spaces:

- Semispectral measure `IsMinimalNormalExtension.semispectralMeasure` of a minimal normal extension `(ι, N)` of `S` (`ι† ∘L E(Δ ∩ σ(N)) ∘L ι`), with `_def`, `_apply`, diagonal-measure evaluation, self-adjointness, positivity, empty/univ normalization, and Loewner monotonicity.
- Uniqueness across minimal normal extensions (`IsMinimalNormalExtension.semispectralMeasure_eq`), faithfulness (`IsMinimalNormalExtension.semispectralMeasure_eq_zero_iff`), and minimal normal extension norm equality (`IsMinimalNormalExtension.norm_eq`: `‖N‖ = ‖S‖`).
- Canonical semispectral measure `IsSubnormal.semispectralMeasure` with extension independence.
- Strong stability (`ContinuousLinearMap.IsStronglyStable`), contraction asymptotics, strong stability characterizations (`IsSubnormal.isStronglyStable_tfae`, `IsMinimalNormalExtension.isStronglyStable_iff`), and 2D witnesses on `WithLp 2 (ℂ × ℂ)`.

**Main declarations**

- `IsMinimalNormalExtension.semispectralMeasure`, `semispectralMeasure_def`, `semispectralMeasure_apply`, `inner_semispectralMeasure`, `inner_semispectralMeasure_self`, `isSelfAdjoint_semispectralMeasure`, `isPositive_semispectralMeasure`, `semispectralMeasure_empty`, `semispectralMeasure_univ`, `semispectralMeasure_congr`, `semispectralMeasure_mono`.
- `IsMinimalNormalExtension.semispectralMeasure_eq`, `IsMinimalNormalExtension.semispectralMeasure_eq_zero_iff`, `IsMinimalNormalExtension.norm_eq`.
- `IsSubnormal.semispectralMeasure`, `IsSubnormal.semispectralMeasure_eq_of_isMinimalNormalExtension`, `IsSubnormal.isSelfAdjoint_semispectralMeasure`, `IsSubnormal.isPositive_semispectralMeasure`, `IsSubnormal.semispectralMeasure_empty`, `IsSubnormal.semispectralMeasure_univ`, `IsSubnormal.semispectralMeasure_mono`.
- `IsStronglyStable`, `isStronglyStable_def`, `isStronglyStable_iff`, `IsMinimalNormalExtension.tendsto_norm_pow_sq_of_norm_le_one`, `IsSubnormal.tendsto_norm_pow_sq_of_norm_le_one`, `IsSubnormal.isStronglyStable_tfae`, `IsMinimalNormalExtension.isStronglyStable_iff`.
- `isSubnormal_reflection2Op`, `not_isStronglyStable_reflection2Op`, `isSubnormal_half_reflection2Op`, `isStronglyStable_half_reflection2Op`, `not_isSubnormal_shift2Op`.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SubnormalOperator / Semispectral. (30 declarations; Stinespring 1955; Sz.-Nagy, Foias, Bercovici & Kérchy 2010; Olin 1976)

**Sources**: [Paulsen 2003](https://doi.org/10.1017/cbo9780511546631), *Completely Bounded Maps and Operator Algebras*; [Holevo 2011](https://doi.org/10.1007/978-88-7642-378-9), *Probabilistic and Statistical Aspects of Quantum Theory*; [Stinespring 1955](https://doi.org/10.1090/s0002-9939-1955-0069403-4), *Positive functions on C*-algebras*; [Bartle, Dunford & Schwartz 1955](https://doi.org/10.4153/cjm-1955-032-1), *Weak Compactness and Vector Measures*; [Sz.-Nagy, Foias, Bercovici & Kérchy 2010](https://doi.org/10.1007/978-1-4419-6094-8), *Harmonic Analysis of Operators on Hilbert Space*; [Olin 1976](https://doi.org/10.2140/pjm.1976.63.221), *Functional relationships between a subnormal operator and its minimal normal extension*


### Spectral Inclusion, Hole Filling, and Rotational Invariance for Subnormal Operators

`PaperLib.Analysis.SubnormalOperator.Spectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SubnormalOperator/Spectrum.lean) · 9 public theorems · 0 definitions · 861 lines

Spectral theory for normal extensions and minimal normal extensions of subnormal operators on complex Hilbert spaces:

- Boundary inclusion (`ContinuousLinearMap.IsNormalExtension.frontier_spectrum_subset`): for any normal extension `(ι, N)` of `S`, `frontier (spectrum ℂ S) ⊆ spectrum ℂ N`.
- Conway's spectral inclusion theorem (`ContinuousLinearMap.IsMinimalNormalExtension.spectrum_subset_spectrum`): for any minimal normal extension `(ι, N)` of `S`, `spectrum ℂ N ⊆ spectrum ℂ S`.
- Connected-component dichotomy and Conway's hole-filling theorem (`ContinuousLinearMap.IsMinimalNormalExtension.subset_or_disjoint_spectrum_of_isConnected`, `ContinuousLinearMap.IsMinimalNormalExtension.spectrum_eq_union_holes`): every connected component of `(spectrum ℂ N)ᶜ` either lies entirely inside `spectrum ℂ S` or is disjoint from it, and `spectrum ℂ S` equals the union of `spectrum ℂ N` with those components of `(spectrum ℂ N)ᶜ` contained in `spectrum ℂ S`, each of which is bounded.
- Rotational invariance (`ContinuousLinearMap.isConnectedComponent_circle_invariant`, `ContinuousLinearMap.IsMinimalNormalExtension.isRotationallyInvariant_spectrum`): connected components of circle-invariant subsets of `ℂ` are circle-invariant, and rotational invariance of `spectrum ℂ N` implies rotational invariance of `spectrum ℂ S`.
- Concrete witnesses: spectral equality for minimal normal extensions of normal operators (`ContinuousLinearMap.IsMinimalNormalExtension.spectrum_eq_of_isStarNormal`, `ContinuousLinearMap.reflection2Op_spectrum_witness`), and strict inclusion `spectrum ℂ N = Metric.sphere 0 1 ⊂ Metric.closedBall 0 1 = spectrum ℂ S` for the unilateral shift on `ℓ²(ℕ)` extending minimally to the bilateral shift on `ℓ²(ℤ)` (`ContinuousLinearMap.exists_isMinimalNormalExtension_spectrum_ssubset`).

**Main declarations**

- `ContinuousLinearMap.IsNormalExtension.frontier_spectrum_subset`
- `ContinuousLinearMap.IsMinimalNormalExtension.spectrum_subset_spectrum`
- `ContinuousLinearMap.IsMinimalNormalExtension.subset_or_disjoint_spectrum_of_isConnected`
- `ContinuousLinearMap.IsMinimalNormalExtension.spectrum_eq_union_holes`
- `ContinuousLinearMap.isConnectedComponent_circle_invariant`
- `ContinuousLinearMap.IsMinimalNormalExtension.isRotationallyInvariant_spectrum`
- `ContinuousLinearMap.IsMinimalNormalExtension.spectrum_eq_of_isStarNormal`
- `ContinuousLinearMap.reflection2Op_spectrum_witness`
- `ContinuousLinearMap.exists_isMinimalNormalExtension_spectrum_ssubset`

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SubnormalOperator / Spectrum. (9 declarations; Olin 1976; Putnam 1971; Bram 1955; Brown 1978)

**Sources**: [Davies 1995](https://doi.org/10.1017/cbo9780511623721), *Spectral Theory and Differential Operators*; [Xia 2014](https://doi.org/10.1142/9419), *Analytic Theory of Subnormal Operators*; [Olin 1976](https://doi.org/10.2140/pjm.1976.63.221), *Functional relationships between a subnormal operator and its minimal normal extension*; [Putnam 1971](https://doi.org/10.1307/mmj/1029000584), *Ranges of normal and subnormal operators*; [Bram 1955](https://doi.org/10.1215/s0012-7094-55-02207-9), *Subnormal operators*; [Brown 1978](https://doi.org/10.1007/bf01682842), *Some invariant subspaces for subnormal operators*


### Unilateral Weighted Shift Operators, Subnormality, and Polynomial `3`-Isometries

`PaperLib.Analysis.SubnormalOperator.WeightedShift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SubnormalOperator/WeightedShift.lean) · 37 public theorems · 5 definitions · 1,277 lines

Operator theory of unilateral weighted shifts `lp.weightedShift` on the sequence Hilbert space `lp (fun _ : ℕ ↦ ℂ) 2`: coordinate, basis, power, norm, and adjoint formulas; the monotonicity characterization of hyponormality; normaloidity and unit spectral radius of eventually-unit contractive shifts; the unitary `PiLp` direct-sum decomposition of `n`-th powers; Stampfli's two theorems characterizing subnormality of `1`-step and multi-step eventually-unit weighted shifts; and Abdullah–Le's theorem that unilateral shifts with square-root degree-`1` or degree-`2` polynomial weights are non-isometric `3`-isometries.

**Main declarations**

- `lp.weightedShift`, `lp.weightedShift_def`, `lp.weightedShift_apply_zero`, `lp.weightedShift_apply_succ`, `lp.weightedShift_single`, `lp.weightedShift_pow_single`, `lp.norm_weightedShift`, `lp.adjoint_weightedShift_apply`, `lp.adjoint_weightedShift_single`: unilateral weighted shift operator on `lp (fun _ : ℕ ↦ ℂ) 2`, power action, operator norm, and Hilbert adjoint.
- `lp.isHyponormal_weightedShift_iff`, `lp.isHyponormal_weightedShift_ofReal_iff`, `lp.bddAbove_of_eventually_const`, `lp.isNormaloid_weightedShift_of_le_one_of_eventually_one`: monotonicity criterion for hyponormality, and normaloidity plus unit spectral radius of contractive eventually-unit shifts.
- `lp.modPiLpEquiv`, `lp.weightedShift_pow_conj_equiv`, `lp.isSubnormal_weightedShift_pow_iff`: unitary residue-class decomposition of `(weightedShift w hw) ^ n` (`1 ≤ n`) and equivalence of subnormality of `(weightedShift w hw) ^ n` with subnormality of its `n` arithmetic-progression shift summands.
- `lp.isSubnormal_weightedShift_head_ones_iff`, `lp.not_isSubnormal_weightedShift_tail_ones`: Stampfli's subnormality theorem for `(α, 1, 1, …)` (`α ≤ 1`) via explicit bilateral-shift normal extension and non-subnormality of `(α_0, …, α_κ, 1, 1, …)` whenever some `α_j ≠ 1` with `1 ≤ j ≤ κ`.
- `lp.polyShiftWeight`, `lp.bddAbove_polyShiftWeight`, `lp.isMIsometry_three_weightedShift_poly`, `lp.not_isometry_weightedShift_poly`, `lp.not_isNormaloid_weightedShift_poly`: Abdullah–Le polynomial unilateral shifts (`1 ≤ deg p ≤ 2`, `p(n) > 0` on `ℕ`) as non-isometric, non-normaloid `3`-isometries with spectral radius `1`.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SubnormalOperator / WeightedShift. (37 declarations; Stampfli 1966; Gellar & Wallen 1970; Lambert 1976; Abdullah & Le 2016)

**Sources**: [Sz.-Nagy, Foias, Bercovici & Kérchy 2010](https://doi.org/10.1007/978-1-4419-6094-8), *Harmonic Analysis of Operators on Hilbert Space*; [Xia 2014](https://doi.org/10.1142/9419), *Analytic Theory of Subnormal Operators*; [Stampfli 1966](https://doi.org/10.2140/pjm.1966.17.367), *Which weighted shifts are subnormal*; [Gellar & Wallen 1970](https://doi.org/10.3792/pja/1195520357), *Subnormal weighted shifts and the Halmos-Bram criterion*; [Abdullah & Le 2016](https://doi.org/10.7153/oam-10-17), *The structure of m-isometric weighted shift operators*; [Lambert 1976](https://doi.org/10.1112/jlms/s2-14.3.476), *Subnormality and Weighted Shifts*; [Bermúdez, Martinón & Negrín 2010](https://doi.org/10.1007/s00020-010-1801-z), *Weighted Shift Operators Which are m-Isometries*


