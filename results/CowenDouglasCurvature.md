# Cowen Douglas Curvature

Area `PaperLib.Analysis.CowenDouglasCurvature` of DeepMind's PaperLib: 2 modules, 56 public theorems, 5 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 37 | Rank-One Cowen–Douglas Curvature, Holomorphic Eigensections, and Wirtinger Logarithmic Laplacians |
| `Rigidity` | 19 | Rank-One Cowen–Douglas Unitary Classification and Unilateral Shift Curvature Witnesses |

### Rank-One Cowen–Douglas Curvature, Holomorphic Eigensections, and Wirtinger Logarithmic Laplacians

`PaperLib.Analysis.CowenDouglasCurvature.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CowenDouglasCurvature/Basic.lean) · 37 public theorems · 3 definitions · 973 lines

Flags: 1 formalization caveat

Three-condition characterization of the Cowen–Douglas class $B_n(\Omega)$ for $n \ge 1$ and the empty-rank guard $T \notin B_0(\Omega)$ for $\Omega \ne \emptyset$, unitary equivalence `ContinuousLinearMap.AreUnitarilyEquivalent` of bounded Hilbert-space operators, planar Wirtinger logarithmic Laplacians bridged to `TauCeti.leviForm`, local Neumann power-series construction and holomorphic transition functions for rank-one eigensections, and the rank-one Cowen–Douglas curvature `ContinuousLinearMap.cowenDouglasCurvature` together with its Hermitian quotient formula, nonpositivity, and unitary invariance.

**Main declarations**

- `ContinuousLinearMap.not_isCowenDouglas_zero_of_nonempty`, `ContinuousLinearMap.isCowenDouglas_iff_of_pos`: empty-rank guard for $B_0(\Omega)$ on nonempty domains and equivalence between the four-condition and three-condition definitions of $B_n(\Omega)$ for $n \ge 1$.
- `ContinuousLinearMap.AreUnitarilyEquivalent`, `ContinuousLinearMap.areUnitarilyEquivalent_adjoint_iff`, `ContinuousLinearMap.AreUnitarilyEquivalent.isCowenDouglas_iff`: unitary equivalence of bounded operators, equivalence-relation laws, adjoint symmetry, and invariance of $B_n(\Omega)$.
- `Complex.planarWirtingerDeriv_planarWirtingerDerivBar_ofReal_eq_leviForm`, `Complex.planarWirtingerDeriv_planarWirtingerDerivBar_comp_conj`, `Complex.planarWirtingerDeriv_planarWirtingerDerivBar_log_one_add_norm_sq`, `Complex.planarWirtingerDeriv_planarWirtingerDerivBar_log_one_sub_norm_sq`, `Complex.planarWirtingerDeriv_planarWirtingerDerivBar_log_norm_sq_eq_zero`: Levi-form bridge, conjugation chain rule, and holomorphic logarithmic Laplacian identities.
- `ContinuousLinearMap.IsHolomorphicEigensection`, `ContinuousLinearMap.IsCowenDouglas.exists_hasFPowerSeriesOnBall_eigensection`, `ContinuousLinearMap.IsCowenDouglas.exists_isHolomorphicEigensection_nhds`, `ContinuousLinearMap.IsHolomorphicEigensection.exists_holomorphic_smul_nhds`, `ContinuousLinearMap.IsHolomorphicEigensection.exists_holomorphic_smul`: holomorphic eigensections, local Neumann power-series existence, and nonvanishing holomorphic transitions.
- `ContinuousLinearMap.cowenDouglasCurvature`, `ContinuousLinearMap.planarWirtingerDeriv_planarWirtingerDerivBar_log_norm_sq_hilbert`, `ContinuousLinearMap.cowenDouglasCurvature_eq_of_isHolomorphicEigensection`, `ContinuousLinearMap.cowenDouglasCurvature_eq_quotient_of_isHolomorphicEigensection`, `ContinuousLinearMap.cowenDouglasCurvature_nonpos`, `ContinuousLinearMap.AreUnitarilyEquivalent.cowenDouglasCurvature_eq`: rank-one Cowen–Douglas curvature, eigensection independence, Cauchy–Schwarz quotient formula, nonpositivity, and unitary invariance.

**Sources**: [Nikolski 1986](https://doi.org/10.1007/978-3-642-70151-1), *Treatise on the Shift Operator*; [Conway 1985](https://doi.org/10.1007/978-1-4757-3828-5), *A Course in Functional Analysis*; [Scheidemann 2005](https://doi.org/10.1007/3-7643-7491-8), *Introduction to Complex Analysis in Several Variables*; [Cowen & Douglas 1978](https://doi.org/10.1007/bf02545748), *Complex geometry and operator theory*; [Curto & Salinas 1984](https://doi.org/10.2307/2374310), *Generalized Bergman Kernels and the Cowen-Douglas Theory*; [Korányi & Misra 2011](https://doi.org/10.1016/j.aim.2011.01.012), *A classification of homogeneous operators in the Cowen–Douglas class*


### Rank-One Cowen–Douglas Unitary Classification and Unilateral Shift Curvature Witnesses

`PaperLib.Analysis.CowenDouglasCurvature.Rigidity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CowenDouglasCurvature/Rigidity.lean) · 19 public theorems · 2 definitions · 892 lines

Unitary classification of rank-one Cowen–Douglas operators on connected open planar domains (Cowen–Douglas 1978) via sesqui-analytic Gram polarization, harmonic gauge alignment of local holomorphic eigensections, connected-domain totality of local eigensection spans, and the Kolmogorov reproducing-kernel feature isometry, together with explicit curvature and non-equivalence witnesses for unilateral forward, backward, and scaled backward shifts on `ℓ²(ℕ, ℂ)`.

**Main declarations**

- `ContinuousLinearMap.inner_eq_of_differentiableOn_ball_of_norm_eq`, `ContinuousLinearMap.inner_eq_of_hasFPowerSeriesOnBall_of_norm_eq`: sesqui-analytic polarization recovering off-diagonal inner products `⟪γ₁ z, γ₁ w⟫_ℂ = ⟪γ₂ z, γ₂ w⟫_ℂ` on an open disk from equality of norms `‖γ₁ ω‖ = ‖γ₂ ω‖`.
- `ContinuousLinearMap.exists_differentiableOn_ball_norm_exp_smul_eq`: harmonic gauge alignment producing a holomorphic scalar gauge `g` on an open disk such that `‖Complex.exp (g ω) • γ₂ ω‖ = ‖γ₁ ω‖` whenever `log ‖γ₁‖²` and `log ‖γ₂‖²` have equal mixed planar Wirtinger derivatives.
- `ContinuousLinearMap.IsHolomorphicEigensection.topologicalClosure_span_image_eq_top`, `ContinuousLinearMap.IsHolomorphicEigensection.dense_span_image`: density in `H` of the linear span of values of any local holomorphic eigensection of `T ∈ B_1(Ω)` on a nonempty open subset of a connected open domain `Ω`.
- `ContinuousLinearMap.areUnitarilyEquivalent_iff_cowenDouglasCurvature_eq`: rank-one Cowen–Douglas unitary classification theorem showing `T₁.AreUnitarilyEquivalent T₂` if and only if `T₁.cowenDouglasCurvature ω = T₂.cowenDouglasCurvature ω` for all `ω ∈ Ω`.
- `ContinuousLinearMap.backwardShiftEigensection`, `ContinuousLinearMap.cowenDouglasCurvature_backwardShift`, `ContinuousLinearMap.isCowenDouglas_smul_backwardShift`, `ContinuousLinearMap.cowenDouglasCurvature_smul_backwardShift`, `ContinuousLinearMap.areUnitarilyEquivalent_smul_backwardShift_of_norm_eq_one`, `ContinuousLinearMap.not_areUnitarilyEquivalent_backwardShift_smul_of_one_lt_norm`, `ContinuousLinearMap.isCowenDouglas_two_smul_backwardShift`, `ContinuousLinearMap.not_areUnitarilyEquivalent_backwardShift_two_smul`, `ContinuousLinearMap.not_isCowenDouglas_forwardShift`, `ContinuousLinearMap.not_areUnitarilyEquivalent_forwardShift_backwardShift`: explicit curvature `-((1 - ‖ω‖ ^ 2) ^ 2)⁻¹` of the unilateral backward shift on `Metric.ball 0 1`, scaled backward shift classification on `Metric.ball 0 1`, and non-equivalence witnesses.

**Sources**: [Nikolski 1986](https://doi.org/10.1007/978-3-642-70151-1), *Treatise on the Shift Operator*; [Conway 1985](https://doi.org/10.1007/978-1-4757-3828-5), *A Course in Functional Analysis*; [Scheidemann 2005](https://doi.org/10.1007/3-7643-7491-8), *Introduction to Complex Analysis in Several Variables*; [Cowen & Douglas 1978](https://doi.org/10.1007/bf02545748), *Complex geometry and operator theory*; [Curto & Salinas 1984](https://doi.org/10.2307/2374310), *Generalized Bergman Kernels and the Cowen-Douglas Theory*; [Korányi & Misra 2011](https://doi.org/10.1016/j.aim.2011.01.012), *A classification of homogeneous operators in the Cowen–Douglas class*


