# M Isometry

Area `PaperLib.Analysis.MIsometry` of DeepMind's PaperLib: 4 modules, 147 public theorems, 16 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 60 | Agler–Stankus Defect Operators, $m$-Isometries, and Quasi-$m$-Isometries |
| `MultiplicationSpectrum` | 30 | Essential Range and Spectrum of `L²` Multiplication Operators |
| `Normal` | 43 | Normal and $p$-Hyponormal Rigidity of $m$-Isometries |
| `SpectralRadius` | 14 | Spectral Radius, Norm Collapse, and Non-Normaloidity of $m$-Isometries |

### Agler–Stankus Defect Operators, $m$-Isometries, and Quasi-$m$-Isometries

`PaperLib.Analysis.MIsometry.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MIsometry/Basic.lean) · 60 public theorems · 10 definitions · 981 lines

This module develops the foundational operator-theoretic and discrete finite-difference calculus of Agler–Stankus hereditary defect operators, $m$-isometries, quasi-$m$-isometries, and quasi-isometries on Hilbert spaces over `RCLike` scalar fields (`ℝ` or `ℂ`).

**Main declarations**

- `ContinuousLinearMap.adjoint_pow`: `(T ^ k).adjoint = T.adjoint ^ k`.
- `ContinuousLinearMap.aglerDefect`: the Agler–Stankus hereditary defect operator $B_m(T)$, with self-adjointness (`isSelfAdjoint_aglerDefect`), low-order formulas (`aglerDefect_zero`, `aglerDefect_one`, `aglerDefect_two`), Pascal recurrence (`aglerDefect_succ`), and inner-product quadratic forms (`inner_aglerDefect_self`, `re_inner_aglerDefect_self`, `aglerDefect_eq_zero_iff_forall_norm_sq`).
- `ContinuousLinearMap.IsMIsometry`, `ContinuousLinearMap.IsQuasiMIsometry`, `ContinuousLinearMap.IsQuasiIsometryOp`: operator class predicates and characterizations (`isQuasiMIsometry_iff_sum`, `isQuasiMIsometry_two_iff`, `isQuasiIsometryOp_iff_isQuasiMIsometry_one`, `isMIsometry_one_iff_isometry`, `isMIsometry_iff_forall_norm_sq`, `isQuasiMIsometry_iff_forall_norm_sq`, `isQuasiIsometryOp_iff_forall_norm_sq`).
- Hierarchy, injectivity, expansivity, polynomials, and power closure: `IsMIsometry.succ`, `IsMIsometry.mono`, `Isometry.isMIsometry_one`, `Isometry.isMIsometry_two`, `Isometry.isMIsometry`, `IsQuasiMIsometry.succ`, `IsQuasiMIsometry.mono`, `IsMIsometry.isQuasiMIsometry`, `IsQuasiIsometryOp.isQuasiMIsometry_two`, `IsMIsometry.injective`, `IsMIsometry.norm_sq_pow_two`, `IsMIsometry.norm_le_norm_apply`, `isMIsometry_iff_exists_polynomial`, `isQuasiMIsometry_iff_exists_polynomial`, `IsMIsometry.pow`, `IsQuasiMIsometry.pow`.
- Concrete separation witnesses: `ContinuousLinearMap.dirichletShift`, `ContinuousLinearMap.quasiDirichletShift`, `ContinuousLinearMap.fstProj2Op`, and their separation theorems (`isMIsometry_two_dirichletShift`, `not_isometry_dirichletShift`, `not_isQuasiIsometryOp_dirichletShift`, `isQuasiMIsometry_two_quasiDirichletShift`, `not_isQuasiIsometryOp_quasiDirichletShift`, `not_isMIsometry_quasiDirichletShift`, `isQuasiIsometryOp_fstProj2Op`, `not_isMIsometry_fstProj2Op`).

**Literature-linked results**

- *theorem, close match* — Establishes Pascal defect recurrences, polynomial norm-squared characterizations via Gregory-Newton forward differences, closure under operator powers, injectivity, 2-isometry expansivity, and Dirichlet-shift separation witnesses. (60 declarations; Agler & Stankus 1995; Agler & Stankus 1995; Mecheri & Prasad 2016)

**Sources**: [Conway 1985](https://doi.org/10.1007/978-1-4757-3828-5), *A Course in Functional Analysis*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Agler & Stankus 1995](https://doi.org/10.1007/bf01222016), *m-Isometric transformations of Hilbert space, I*; [Mecheri & Prasad 2016](https://doi.org/10.1142/s179355711650073x), *On n-quasi-m-isometric operators*; [Agler & Stankus 1995](https://doi.org/10.1007/bf01261201), *m-isometric transformations of Hilbert space, II*


### Essential Range and Spectrum of `L²` Multiplication Operators

`PaperLib.Analysis.MIsometry.MultiplicationSpectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MIsometry/MultiplicationSpectrum.lean) · 30 public theorems · 4 definitions · 564 lines

For a map `f : α → β` from a measurable space `(α, μ)` into a topological space `β`, the essential range `MeasureTheory.essRange f μ` is the set of points `y : β` every neighborhood of which has preimage of nonzero `μ`-measure. We develop the topological and measure-theoretic API of `MeasureTheory.essRange`, connect it to `MeasureTheory.Measure.support` of the pushforward measure `μ.map f`, establish conull membership and closed-set containment characterizations on second-countable spaces, and identify the complex algebra spectrum of both `a : Lp ℂ ∞ μ` and the associated `L²` multiplication operator `MeasureTheory.Lp.multiplicationOperator (E := ℂ) a` on a sigma-finite measure space with `MeasureTheory.essRange a μ`.

**Main declarations**

- `MeasureTheory.essRange`: the essential range `{y : β | ∀ U ∈ 𝓝 y, μ (f ⁻¹' U) ≠ 0}` of `f` with respect to `μ`.
- `MeasureTheory.essRange_def`, `MeasureTheory.mem_essRange_iff`, `MeasureTheory.notMem_essRange_iff`, `MeasureTheory.mem_essRange_iff_open`, `MeasureTheory.notMem_essRange_iff_open`, `MeasureTheory.mem_essRange_iff_ball`, `MeasureTheory.notMem_essRange_iff_ball`: neighborhood, open-set, and metric-ball characterizations of membership in `MeasureTheory.essRange`.
- `MeasureTheory.essRange_zero`, `MeasureTheory.essRange_congr_ae`, `MeasureTheory.isClosed_essRange`, `MeasureTheory.essRange_mono_measure`, `MeasureTheory.essRange_subset_of_ae`, `MeasureTheory.essRange_const`: basic properties of `MeasureTheory.essRange` valid on arbitrary topological targets.
- `MeasureTheory.essRange_eq_support_map`: identification `essRange f μ = (μ.map f).support` for almost-everywhere measurable maps into spaces with measurable open sets.
- `MeasureTheory.ae_mem_essRange`, `MeasureTheory.essRange_subset_iff_ae`, `MeasureTheory.essRange_nonempty`, `MeasureTheory.essRange_complex_ofReal`: conull membership, closed-set characterization, nonemptiness on nonzero measures, and real-to-complex compatibility.
- `MeasureTheory.Lp.spectrum_Infty_eq_essRange`, `MeasureTheory.Lp.spectrum_Infty_ofReal`, `MeasureTheory.Lp.spectrum_Infty_subset_iff_ae`: exact identification of `spectrum ℂ a` for `a : Lp ℂ ∞ μ` on arbitrary measure spaces.
- `MeasureTheory.Lp.multiplicationOperatorStarAlgHom`, `MeasureTheory.Lp.multiplicationOperatorStarAlgHom_apply`, `MeasureTheory.Lp.isometry_multiplicationOperatorStarAlgHom`: the unital `ℂ`-⋆-algebra homomorphism upgrading `Lp.multiplicationOperator (E := ℂ)` and its isometric property on sigma-finite measure spaces.
- `MeasureTheory.Lp.spectrum_multiplicationOperator`, `MeasureTheory.Lp.spectrum_multiplicationOperator_ofReal`, `MeasureTheory.Lp.spectrum_multiplicationOperator_subset_iff_ae`: exact spectrum `spectrum ℂ (Lp.multiplicationOperator (E := ℂ) a) = essRange a μ` on sigma-finite measure spaces and its real-symbol and closed-set corollaries.
- `MeasureTheory.Lp.boolIndicatorSymbol`, `MeasureTheory.Lp.boolIndicatorLinfty`, `MeasureTheory.Lp.essRange_boolIndicatorSymbol`, `MeasureTheory.Lp.spectrum_multiplicationOperator_boolIndicatorLinfty`, `MeasureTheory.Lp.spectrum_multiplicationOperator_one_count_bool`, `MeasureTheory.Lp.spectrum_multiplicationOperator_boolIndicatorLinfty_ne_one`: concrete two-point and constant-symbol spectral benchmarks on `(Bool, Measure.count)`.

**Literature-linked results**

- *theorem, close match* — Identifies the essential range with the pushforward measure support and proves that both the L-infinity algebra spectrum and the L2 multiplication-operator spectrum coincide with the essential range. (30 declarations; Agler & Stankus 1995; Agler & Stankus 1995)

**Sources**: [Conway 1985](https://doi.org/10.1007/978-1-4757-3828-5), *A Course in Functional Analysis*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Agler & Stankus 1995](https://doi.org/10.1007/bf01222016), *m-Isometric transformations of Hilbert space, I*; [Agler & Stankus 1996](https://doi.org/10.1007/bf01191619), *m-Isometric transformations of Hilbert space, III*; [Agler & Stankus 1995](https://doi.org/10.1007/bf01261201), *m-isometric transformations of Hilbert space, II*


### Normal and $p$-Hyponormal Rigidity of $m$-Isometries

`PaperLib.Analysis.MIsometry.Normal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MIsometry/Normal.lean) · 43 public theorems · 1 definitions · 928 lines

This module establishes the algebraic, spectral, and fractional-power rigidity theory of $m$-isometries, quasi-$m$-isometries, and $p$-hyponormal operators on Hilbert spaces.

**Main declarations**

- Normal defect factorization and nilpotency collapse: `ContinuousLinearMap.adjoint_pow_comp_pow_of_isStarNormal`, `ContinuousLinearMap.aglerDefect_of_isStarNormal`, `ContinuousLinearMap.adjoint_comp_aglerDefect_comp_of_isStarNormal`, `IsSelfAdjoint.eq_zero_of_pow_eq_zero`, `IsSelfAdjoint.mul_sub_one_pow_eq_zero_iff`, `IsSelfAdjoint.mul_sub_one_pow_eq_zero_iff_sq_eq_self`, `ContinuousLinearMap.isMIsometry_iff_adjoint_comp_self_eq_one_of_isStarNormal`, `ContinuousLinearMap.isMIsometry_iff_isometry_of_isStarNormal`, `ContinuousLinearMap.IsMIsometry.mem_unitary_of_isStarNormal`, `ContinuousLinearMap.isMIsometry_iff_mem_unitary_of_isStarNormal`, `ContinuousLinearMap.IsQuasiMIsometry.sq_adjoint_comp_self_of_isStarNormal`, `ContinuousLinearMap.isQuasiMIsometry_iff_sq_adjoint_comp_self_of_isStarNormal`, `ContinuousLinearMap.isQuasiMIsometry_iff_isQuasiIsometryOp_of_isStarNormal`, `ContinuousLinearMap.IsQuasiMIsometry.isStarNormal_of_isStarNormal_pow`, `ContinuousLinearMap.IsMIsometry.isStarNormal_of_isStarNormal_pow`, `ContinuousLinearMap.IsMIsometry.mem_unitary_of_isStarNormal_pow`.
- Complex spectral localization: `ContinuousLinearMap.spectrum_adjoint_comp_self_of_isStarNormal`, `ContinuousLinearMap.IsMIsometry.spectrum_adjoint_comp_self_subset_one_of_isStarNormal`, `ContinuousLinearMap.IsMIsometry.spectrum_subset_circle_of_isStarNormal`, `ContinuousLinearMap.IsQuasiMIsometry.spectrum_adjoint_comp_self_subset_zero_one_of_isStarNormal`, `ContinuousLinearMap.IsQuasiMIsometry.spectrum_subset_zero_union_circle_of_isStarNormal`, `ContinuousLinearMap.IsMIsometry.spectrum_subset_one_of_nonneg`, `ContinuousLinearMap.IsQuasiMIsometry.spectrum_subset_zero_one_of_nonneg`, `ContinuousLinearMap.isMIsometry_iff_eq_one_of_nonneg`, `ContinuousLinearMap.isQuasiMIsometry_iff_sq_eq_self_of_nonneg`.
- $p$-hyponormal operators, Hölder–McCarthy inequalities, and Chō–Itoh power-normality: `ContinuousLinearMap.IsPHyponormal`, `ContinuousLinearMap.isPHyponormal_one_iff_isHyponormal`, `IsStarNormal.isPHyponormal`, `ContinuousLinearMap.IsPHyponormal.mono`, `ContinuousLinearMap.rpow_mul_star_mul_self`, `ContinuousLinearMap.star_mul_rpow_mul_star_mul`, `ContinuousLinearMap.re_inner_rpow_le_rpow_re_inner`, `ContinuousLinearMap.rpow_re_inner_le_re_inner_rpow`, `ContinuousLinearMap.IsPHyponormal.isParanormal`, `ContinuousLinearMap.IsPHyponormal.isNormaloid`, `ContinuousLinearMap.IsPHyponormal.restrict_isReducing`, `ContinuousLinearMap.IsPHyponormal.isCompletelyNormaloid`, `ContinuousLinearMap.IsPHyponormal.isStarNormal_of_isStarNormal_pow`, `ContinuousLinearMap.IsPHyponormal.mem_unitary_of_isStarNormal_pow_of_isMIsometry`, `ContinuousLinearMap.IsPHyponormal.isQuasiIsometryOp_of_isStarNormal_pow`, `ContinuousLinearMap.IsPHyponormal.spectrum_subset_circle_of_isStarNormal_pow`, `ContinuousLinearMap.IsPHyponormal.spectrum_subset_zero_circle_of_isStarNormal_pow`.

**Literature-linked results**

- *theorem, close match* — Proves collapse of normal m-isometries to unitaries and normal quasi-m-isometries to quasi-isometries, paranormality and normaloidity of p-hyponormal operators, and power-normality rigidity. (43 declarations; Agler & Stankus 1995; Aluthge 1990; Aluthge 1996; Mecheri & Prasad 2016)

**Sources**: [Conway 1985](https://doi.org/10.1007/978-1-4757-3828-5), *A Course in Functional Analysis*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Aluthge 1990](https://doi.org/10.1007/bf01199886), *On p-hyponormal operators for 0 &lt; p &lt; 1*; [Aluthge 1996](https://doi.org/10.1007/bf01191623), *Some generalized theorems on p-hyponormal operators*; [Agler & Stankus 1995](https://doi.org/10.1007/bf01222016), *m-Isometric transformations of Hilbert space, I*; [Mecheri & Prasad 2016](https://doi.org/10.1142/s179355711650073x), *On n-quasi-m-isometric operators*


### Spectral Radius, Norm Collapse, and Non-Normaloidity of $m$-Isometries

`PaperLib.Analysis.MIsometry.SpectralRadius` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MIsometry/SpectralRadius.lean) · 14 public theorems · 1 definitions · 557 lines

This module develops the binomial power expansion, asymptotic orbit behavior, spectral-radius rigidity, and normaloid obstruction for $m$-isometries on Hilbert spaces, together with a finite-dimensional `3`-isometry separation witness.

**Main declarations**

- `ContinuousLinearMap.adjoint_pow_comp_pow_eq_sum_aglerDefect`: exact binomial expansion of `(T.adjoint ^ n) ∘L (T ^ n)` in terms of `aglerDefect j T`.
- `ContinuousLinearMap.IsMIsometry.adjoint_pow_comp_pow_eq_sum`: truncated binomial expansion of `(T.adjoint ^ n) ∘L (T ^ n)` for an $m$-isometry `T`.
- `ContinuousLinearMap.IsMIsometry.norm_pow_apply_sq_eq_sum`: binomial norm-squared expansion for `‖(T ^ n) x‖ ^ 2`.
- `ContinuousLinearMap.IsMIsometry.isometry_of_norm_le_one`: every $m$-isometry with `‖T‖ ≤ 1` is an `Isometry`.
- `ContinuousLinearMap.exists_tendsto_norm_sq_atTop_of_isMIsometry_not_isometry`: orbit divergence for non-isometric $m$-isometries.
- `ContinuousLinearMap.spectralRadius_eq_one_of_isMIsometry`: `spectralRadius ℂ T = 1` for every $m$-isometry on a nontrivial complex Hilbert space.
- `ContinuousLinearMap.IsMIsometry.not_isNormaloid_of_not_isometry`: no non-isometric $m$-isometry is normaloid.
- `ContinuousLinearMap.IsMIsometry.eq_one_of_smul`: non-scalability of $m$-isometries.
- `ContinuousLinearMap.threeIsometry2Op`, `ContinuousLinearMap.threeIsometry2Op_def`, `ContinuousLinearMap.threeIsometry2Op_apply`, `ContinuousLinearMap.isMIsometry_three_threeIsometry2Op`, `ContinuousLinearMap.not_isMIsometry_two_threeIsometry2Op`, `ContinuousLinearMap.not_isometry_threeIsometry2Op`, `ContinuousLinearMap.not_isNormaloid_threeIsometry2Op`: finite-dimensional `3`-isometry witness on `EuclideanSpace ℂ (Fin 2)`.

**Literature-linked results**

- *theorem, close match* — Proves the truncated binomial defect expansion of T*^n T^n, isometric collapse of contractive m-isometries, Agler and Stankus's unit spectral-radius theorem, non-normaloidity of non-isometric m-isometries, and strict 3-isometry separation. (14 declarations; Agler & Stankus 1995; Agler & Stankus 1995)

**Sources**: [Conway 1985](https://doi.org/10.1007/978-1-4757-3828-5), *A Course in Functional Analysis*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Agler & Stankus 1995](https://doi.org/10.1007/bf01222016), *m-Isometric transformations of Hilbert space, I*; [Agler & Stankus 1995](https://doi.org/10.1007/bf01261201), *m-isometric transformations of Hilbert space, II*


