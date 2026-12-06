# Positive Homogeneous

Area `PaperLib.Analysis.PositiveHomogeneous` of DeepMind's PaperLib: 6 modules, 270 public theorems, 25 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Attractor` | 33 | Positive and Imaginary Homogeneous Attractors |
| `Basic` | 76 | Positive Homogeneous Functions, Symmetry Groups, and Homogeneous Order |
| `OneParameterGroup` | 54 | One-Parameter Contracting Groups of Linear Endomorphisms |
| `Oscillatory` | 17 | Van der Corput Lemma for $C^1$ Phases with Monotone Derivative |
| `PolarMeasure` | 51 | Generalized Polar Coordinates and Surface Radon Measure |
| `Subhomogeneous` | 39 | Subhomogeneous Functions, Strong Subhomogeneity, and Weighted Power Series |

### Positive and Imaginary Homogeneous Attractors

`PaperLib.Analysis.PositiveHomogeneous.Attractor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PositiveHomogeneous/Attractor.lean) · 33 public theorems · 3 definitions · 1,493 lines

Flags: 2 formalization caveats

This module develops additive Haar change-of-variables formulas for one-parameter dilation groups `E.rpowEnd t`, smooth/Schwartz positive homogeneous attractors `posHomAttractor`, and renormalized imaginary homogeneous attractors `imagHomAttractor`.

**Main declarations**

- `ContinuousLinearMap.integral_comp_rpowEnd`, `setIntegral_sublevelSet_comp_rpowEnd`, `setIntegral_sublevelSet_sdiff_comp_rpowEnd`, `absSublevelFamily`: Haar change of variables and sublevel family `{|Q ξ| < τ}`.
- `ContinuousLinearMap.posHomAttractor`, `contDiffOn_posHomAttractor`, `exists_schwartzMap_posHomAttractor`, `mvPolynomial_hasTemperateGrowth`, `posHomAttractor_scaling`, `posHomAttractor_zero_zero_eq`, `norm_posHomAttractor_le_gamma`.
- `ContinuousLinearMap.imagHomAttractor`, `norm_setIntegral_sublevelSet_sdiff_imagHom_le`, `renormIntegrableUniformlyOn_imagHom`, `continuousOn_imagHomAttractor`, `imagHomAttractor_scaling`, `re_imagHomAttractor_zero`, `re_imagHomAttractor_zero_pos`, `imagHomAttractor_zero_of_const_sign`.
- `ContinuousLinearMap.homogeneousOrder_mul_normSq_finTwo`, `setIntegral_sublevelSet_mul_normSq_finTwo`, `not_renormIntegrableOn_mul_normSq_finTwo`.

**Literature-linked results**

- *theorem, close match* — Theorems proved in PositiveHomogeneous.Attractor: Additive Haar dilation change of variables, smooth/Schwartz positive homogeneous attractors, and renormalized imaginary homogeneous attractors. (33 declarations; Christ & Geller 1984; Ruzhansky & Suragan 2017; Arendt & Batty 1988)

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Folland 2015](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*; [Christ & Geller 1984](https://doi.org/10.1215/s0012-7094-84-05127-5), *Singular integral characterizations of Hardy spaces on homogeneous groups*; [Ruzhansky & Suragan 2017](https://doi.org/10.1016/j.aim.2017.07.020), *Hardy and Rellich inequalities, identities, and sharp remainders on homogeneous groups*; [Arendt & Batty 1988](https://doi.org/10.1090/s0002-9947-1988-0933321-3), *Tauberian theorems and stability of one-parameter semigroups*


### Positive Homogeneous Functions, Symmetry Groups, and Homogeneous Order

`PaperLib.Analysis.PositiveHomogeneous.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PositiveHomogeneous/Basic.lean) · 76 public theorems · 9 definitions · 1,459 lines

Flags: 1 formalization caveat

This module develops the structural theory of positive homogeneous functions on real normed spaces relative to multiplicative one-parameter operator groups `r ^ E := E.rpowEnd r` (`r > 0`) from `PaperLib.Analysis.PositiveHomogeneous.OneParameterGroup`.

**Main declarations**

- `ContinuousLinearMap.IsHomogeneousWith`, `ContinuousLinearMap.exponentSet`, `ContinuousLinearMap.IsPositiveDefinite`, `ContinuousLinearMap.IsPositiveDefinite.map_zero_of_mem_exponentSet`: one-parameter homogeneity, exponent sets, and positive definiteness.
- `ContinuousLinearMap.unitalLevelSet`, `ContinuousLinearMap.sublevelSet`, `ContinuousLinearMap.rpowEnd_image_sublevelSet`, `ContinuousLinearMap.rpowEnd_symm_mem_unitalLevelSet`: level sets and radial rescaling.
- `ContinuousLinearMap.IsPositiveHomogeneous`, `ContinuousLinearMap.isPositiveHomogeneous_tfae`, `ContinuousLinearMap.isContractingGroup_iff_forall_re_pos`: positive homogeneous functions and the 5-way characterization.
- `ContinuousLinearMap.IsPositiveHomogeneous.isBounded_sublevelSet`, `ContinuousLinearMap.IsPositiveHomogeneous.measurableSet_sublevelSet`, `ContinuousLinearMap.IsPositiveHomogeneous.volume_sublevelSet_pos`, `ContinuousLinearMap.IsPositiveHomogeneous.volume_sublevelSet_lt_top`, `ContinuousLinearMap.IsPositiveHomogeneous.volume_real_sublevelSet`: sublevel measure and homogeneous volume scaling.
- `ContinuousLinearMap.symSet`, `ContinuousLinearMap.symSubgroup`, `ContinuousLinearMap.IsPositiveHomogeneous.isCompact_symSet`, `ContinuousLinearMap.IsPositiveHomogeneous.abs_det_eq_one_of_mem_symSet`, `ContinuousLinearMap.IsPositiveHomogeneous.trace_eq_of_mem_exponentSet`, `ContinuousLinearMap.IsPositiveHomogeneous.trace_pos_of_mem_exponentSet`, `ContinuousLinearMap.homogeneousOrder`, `ContinuousLinearMap.IsPositiveHomogeneous.homogeneousOrder_eq_trace`, `ContinuousLinearMap.IsPositiveHomogeneous.homogeneousOrder_pos`: symmetry group and homogeneous order.
- `ContinuousLinearMap.exponentSet_abs`: equality of exponent sets of `Q` and `|Q|`.
- `ContinuousLinearMap.norm_rpow_isPositiveHomogeneous`, `ContinuousLinearMap.exponentSet_norm_rpow`, `ContinuousLinearMap.rpow_abs_real_isPositiveHomogeneous`, `ContinuousLinearMap.even_pow_real_isPositiveHomogeneous`, `ContinuousLinearMap.semiElliptic_isPositiveHomogeneous`, `ContinuousLinearMap.not_isPositiveHomogeneous_fst_sq`: canonical benchmarks and negative witness.

**Literature-linked results**

- *theorem, close match* — Theorems proved in PositiveHomogeneous.Basic: Positive homogeneous functions with respect to contracting one-parameter groups, symmetry groups, sublevel volumes, and homogeneous order. (76 declarations; Christ & Geller 1984; Ruzhansky & Suragan 2017; Arendt & Batty 1988)

**Sources**: [Folland 2015](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Christ & Geller 1984](https://doi.org/10.1215/s0012-7094-84-05127-5), *Singular integral characterizations of Hardy spaces on homogeneous groups*; [Ruzhansky & Suragan 2017](https://doi.org/10.1016/j.aim.2017.07.020), *Hardy and Rellich inequalities, identities, and sharp remainders on homogeneous groups*; [Arendt & Batty 1988](https://doi.org/10.1090/s0002-9947-1988-0933321-3), *Tauberian theorems and stability of one-parameter semigroups*


### One-Parameter Contracting Groups of Linear Endomorphisms

`PaperLib.Analysis.PositiveHomogeneous.OneParameterGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PositiveHomogeneous/OneParameterGroup.lean) · 54 public theorems · 4 definitions · 829 lines

Flags: 1 formalization caveat

For a bounded linear endomorphism `E : V →L[ℝ] V` on a real normed space, the multiplicative one-parameter group generated by `E` is defined for `r > 0` by

**Main declarations**

- `ContinuousLinearMap.rpowEnd`: the multiplicative one-parameter family `r ^ E = exp (log r • E)`, with `rpowEnd_def`, `rpowEnd_one`, `rpowEnd_inv`, `rpowEnd_neg`, `rpowEnd_mul`, `rpowEnd_conj`, `rpowEnd_adjoint`, `det_rpowEnd`, `norm_rpowEnd_le`, `commute_rpowEnd`, `rpowEnd_sub_one`, `rpowEnd_add_of_commute`, `continuousOn_rpowEnd`, `contDiffOn_rpowEnd`, `hasDerivAt_rpowEnd`, `hasDerivAt_rpowEnd_apply`, and `hasDerivAt_rpowEnd_deriv_apply`.
- `ContinuousLinearMap.rpowEndEquiv` and `ContinuousLinearMap.rpowEndHom`: the continuous linear automorphism and the continuous group homomorphism `{ r : ℝ // 0 < r } →ₜ* (V →L[ℝ] V)ˣ`.
- `ContinuousLinearMap.IsContractingGroup`: the class asserting `‖r ^ E‖ → 0` as `r → 0+`, with `isContractingGroup_adjoint_iff`, `IsContractingGroup.tendsto_rpowEnd_apply_prod`, `IsContractingGroup.eventually_mem_of_isCompact`, `isContractingGroup_iff_tendsto_apply`, `isContractingGroup_smul_iff`, and canonical benchmark `isContractingGroup_smul_one`.
- `ContinuousLinearMap.IsContractingGroup.re_pos_of_mem_spectrum_complexify` and `ContinuousLinearMap.IsContractingGroup.re_le_trace_of_mem_spectrum_complexify`: spectral bounds for complex eigenvalues of `E.complexify`.
- `ContinuousLinearMap.IsContractingGroup.isLittleO_norm_rpowEnd`, `ContinuousLinearMap.IsContractingGroup.exists_norm_rpowEnd_le`, and `ContinuousLinearMap.IsContractingGroup.exists_norm_rpowEnd_inv_smul_le`: large-time asymptotic decay `‖r ^ E‖ = o(r)` when `tr E < 1` and its `α⁻¹`-rescaled form.
- *: `\label{def:ph-opg-one-param}`, `\label{prop:ph-opg-group}`, `\label{thm:ph-opg-large-time}` (following Engel–Nagel, *One-Parameter Semigroups for Linear Evolution Equations*, Springer, 2000; Bui–Randles, *J. Fourier Anal. Appl.* 28(19), 2022; and Randles, *J. Math. Anal. Appl.*, 2023).

**Literature-linked results**

- *theorem, close match* — Theorems proved in PositiveHomogeneous.OneParameterGroup: Multiplicative one-parameter operator groups generated by bounded endomorphisms, contracting generators, spectral bounds, and trace scaling. (54 declarations; Arendt & Batty 1988; Batty & Vù 1990)

**Sources**: [Pazy 1983](https://doi.org/10.1007/978-1-4612-5561-1), *Semigroups of Linear Operators and Applications to Partial Differential Equations*; [Arendt, Batty, Hieber & Neubrander 2001](https://doi.org/10.1007/978-3-0348-5075-9), *Vector-valued Laplace Transforms and Cauchy Problems*; [Arendt & Batty 1988](https://doi.org/10.1090/s0002-9947-1988-0933321-3), *Tauberian theorems and stability of one-parameter semigroups*; [Batty & Vù 1990](https://doi.org/10.1090/s0002-9947-1990-1022866-5), *Stability of individual elements under one-parameter semigroups*


### Van der Corput Lemma for $C^1$ Phases with Monotone Derivative

`PaperLib.Analysis.PositiveHomogeneous.Oscillatory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PositiveHomogeneous/Oscillatory.lean) · 17 public theorems · 1 definitions · 582 lines

This module establishes the first-derivative Van der Corput estimate under minimal $C^1$ regularity: $f, g \in C^1([a, b])$, $f'$ monotone (increasing or decreasing) on $[a, b]$, and $|f'(x)| \ge \lambda > 0$ on $[a, b]$, without assuming $f \in C^2$. We approximate $f'$ uniformly by rescaled Bernstein polynomials $p_n$, integrate $p_n$ to $F_n(x) = f(a) + \int_a^x p_n(t)\,dt$, apply `MeasureTheory.norm_oscillatoryIntervalIntegral_le_of_deriv_ge`, and let $n \to \infty$.

**Main declarations**

- `MeasureTheory.exists_polynomial_seq_monotoneOn`, `MeasureTheory.exists_polynomial_seq_antitoneOn`: Bernstein approximation preserving monotonicity and endpoint bounds on $[a, b]$.
- `MeasureTheory.norm_oscillatoryIntervalIntegral_le_of_monotoneOn_deriv`, `MeasureTheory.norm_oscillatoryIntervalIntegral_one_le_of_monotoneOn_deriv`: $C^1$ monotone-derivative bounds for `MeasureTheory.oscillatoryIntervalIntegral`.
- `MeasureTheory.norm_integral_cexp_neg_I_mul_le_of_monotoneOn_deriv`, `MeasureTheory.norm_integral_cexp_neg_I_mul_le_of_monotoneOn_deriv_of_continuousOn`, `MeasureTheory.norm_integral_cexp_neg_I_mul_le_sSup_of_monotoneOn_deriv`, `MeasureTheory.norm_integral_cexp_neg_I_mul_le_sSup_of_monotoneOn_deriv_of_continuousOn`, `MeasureTheory.norm_integral_cexp_I_mul_le_of_monotoneOn_deriv`, `MeasureTheory.norm_integral_cexp_I_mul_le_sSup_of_monotoneOn_deriv`, `MeasureTheory.norm_integral_cexp_neg_I_mul_le_of_monotoneOn_deriv_one`, `MeasureTheory.norm_integral_cexp_I_mul_le_of_monotoneOn_deriv_one`: explicit $e^{\mp i f(x)}$ ($2/\lambda$ and $4/\lambda$ supremum-norm) bounds and unit-amplitude specializations.
- `MeasureTheory.norm_integral_cexp_neg_I_mul_rpow_three_halves_le`, `MeasureTheory.not_differentiableAt_deriv_nonC2_witness`, `MeasureTheory.norm_integral_cexp_neg_I_mul_nonC2_le`, `MeasureTheory.norm_integral_cexp_neg_I_mul_zero_phase`, `MeasureTheory.not_tendsto_integral_cexp_neg_I_mul_zero_phase`: positive power, non-$C^2$, and flat-phase non-decay sharpness witnesses on $[1, 2]$.

**Literature-linked results**

- *theorem, close match* — Theorems proved in PositiveHomogeneous.Oscillatory: Bernstein-polynomial monotone approximation and the first-derivative Van der Corput oscillatory integral estimate for C^1 phases. (17 declarations; Carbery, Christ & Wright 1999; Grafakos 2014)

**Sources**: [Graham & Kolesnik 1991](https://doi.org/10.1017/cbo9780511661976), *Van der Corput's Method of Exponential Sums*; [DeVore & Lorentz 1993](https://doi.org/10.1007/978-3-662-02888-9), *Constructive Approximation*; [Carbery, Christ & Wright 1999](https://doi.org/10.1090/s0894-0347-99-00309-4), *Multidimensional van der Corput and sublevel set estimates*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*


### Generalized Polar Coordinates and Surface Radon Measure

`PaperLib.Analysis.PositiveHomogeneous.PolarMeasure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PositiveHomogeneous/PolarMeasure.lean) · 51 public theorems · 6 definitions · 1,167 lines

Flags: 1 formalization caveat

This module constructs the generalized polar-coordinate homeomorphism, the radial density measure, and the canonical generator-independent surface Radon measure associated to a positive homogeneous function `P : V → ℝ` on a finite-dimensional real normed space `V` equipped with an additive Haar measure `m`.

**Main declarations**

- `ContinuousLinearMap.IsPositiveHomogeneous.polarHomeomorph`: the homeomorphism `(Set.Ioi (0 : ℝ) × unitalLevelSet P) ≃ₜ ({ξ : V | ξ ≠ 0} : Set V)`, with `@[simp]` lemmas `polarHomeomorph_apply`, `polarHomeomorph_symm_apply_fst`, `polarHomeomorph_symm_apply_snd`, `measurable_coe_polarHomeomorph`, and `measurableEmbedding_coe_polarHomeomorph`.
- `ContinuousLinearMap.radialMeasure`: the radial measure on `Set.Ioi (0 : ℝ)` with density `r ^ (μ - 1)`, with `radialMeasure_Iio`, `radialMeasure_Ioc`, `sigmaFinite_radialMeasure`, `lintegral_radialMeasure`, and `integral_radialMeasure`.
- `ContinuousLinearMap.sectorSet`, `ContinuousLinearMap.surfaceMeasureWith`, and `ContinuousLinearMap.surfaceMeasure`: the generalized surface Radon measure, with `surfaceMeasureWith_apply`, `isFiniteMeasure_surfaceMeasureWith`, `IsPositiveHomogeneous.measurePreserving_polarHomeomorph_with`, generator independence `surfaceMeasureWith_eq_surfaceMeasureWith`, `surfaceMeasure_eq_surfaceMeasureWith`, `isFiniteMeasure_surfaceMeasure`, `surfaceMeasure_univ`, `surfaceMeasure_real_univ`, `surfaceMeasure_pos_of_isOpen`, and `IsPositiveHomogeneous.measurePreserving_polarHomeomorph`.
- `ContinuousLinearMap.IsPositiveHomogeneous.lintegral_eq_polar`, `ContinuousLinearMap.IsPositiveHomogeneous.integrable_iff_polar`, `ContinuousLinearMap.IsPositiveHomogeneous.integral_eq_polar`, `ContinuousLinearMap.IsPositiveHomogeneous.setIntegral_sublevelSet_eq`, and `ContinuousLinearMap.IsPositiveHomogeneous.setIntegral_sublevelSet_sdiff_eq`: generalized polar-coordinate integration formulas and `LocallyIntegrable` / `Continuous` specializations.
- `ContinuousLinearMap.surfaceMeasure_norm_rpow_univ`, `ContinuousLinearMap.surfaceMeasure_abs_sq_univ`, and `ContinuousLinearMap.setIntegral_sublevelSet_abs_sq`: concrete norm-power and one-dimensional benchmarks verifying exact constants.

**Literature-linked results**

- *theorem, close match* — Theorems proved in PositiveHomogeneous.PolarMeasure: Generalized polar-coordinate homeomorphism, radial density measure, and generator-independent surface Radon measure for positive homogeneous functions. (51 declarations; Monti & Morbidelli 2005; Ruzhansky & Suragan 2017)

**Sources**: [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Folland 2015](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*; [Monti & Morbidelli 2005](https://doi.org/10.1090/s0002-9947-05-03799-2), *Regular domains in homogeneous groups*; [Ruzhansky & Suragan 2017](https://doi.org/10.1016/j.aim.2017.07.020), *Hardy and Rellich inequalities, identities, and sharp remainders on homogeneous groups*


### Subhomogeneous Functions, Strong Subhomogeneity, and Weighted Power Series

`PaperLib.Analysis.PositiveHomogeneous.Subhomogeneous` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PositiveHomogeneous/Subhomogeneous.lean) · 39 public theorems · 2 definitions · 1,445 lines

This module develops subhomogeneity and strong subhomogeneity of order `l : ℕ` with respect to contracting one-parameter operator groups `r ^ E := E.rpowEnd r` (`r > 0`) on real normed spaces, following `PaperLib.Analysis.PositiveHomogeneous.Basic`.

**Main declarations**

- `ContinuousLinearMap.IsSubhomogeneousOn`, `ContinuousLinearMap.isSubhomogeneousOn_def`, `ContinuousLinearMap.isSubhomogeneousOn_iff`, `ContinuousLinearMap.IsSubhomogeneousOn.map_zero`, `ContinuousLinearMap.IsSubhomogeneousOn.mono_open`, `ContinuousLinearMap.IsSubhomogeneousOn.add`, `ContinuousLinearMap.IsSubhomogeneousOn.neg`, `ContinuousLinearMap.IsSubhomogeneousOn.sub`, `ContinuousLinearMap.IsSubhomogeneousOn.smul`, `ContinuousLinearMap.IsSubhomogeneousOn.norm`, `ContinuousLinearMap.IsSubhomogeneousOn.ofReal`, `ContinuousLinearMap.IsSubhomogeneousOn.of_isLittleO`, `ContinuousLinearMap.IsSubhomogeneousOn.rpow_norm_le`.
- `ContinuousLinearMap.isLittleO_tfae_isSubhomogeneousOn`, `ContinuousLinearMap.isLittleO_iff_isSubhomogeneousOn`, `ContinuousLinearMap.isLittleO_iff_forall_isSubhomogeneousOn`, `ContinuousLinearMap.isLittleO_iff_exists_isSubhomogeneousOn`.
- `ContinuousLinearMap.IsStronglySubhomogeneousOn`, `ContinuousLinearMap.isStronglySubhomogeneousOn_def`, `ContinuousLinearMap.isStronglySubhomogeneousOn_iff`, `ContinuousLinearMap.IsStronglySubhomogeneousOn.to_isSubhomogeneousOn`, `ContinuousLinearMap.IsStronglySubhomogeneousOn.mono`, `ContinuousLinearMap.IsStronglySubhomogeneousOn.mono_open`, `ContinuousLinearMap.IsStronglySubhomogeneousOn.add`, `ContinuousLinearMap.IsStronglySubhomogeneousOn.neg`, `ContinuousLinearMap.IsStronglySubhomogeneousOn.sub`, `ContinuousLinearMap.IsStronglySubhomogeneousOn.smul`, `ContinuousLinearMap.IsStronglySubhomogeneousOn.ofReal`, `ContinuousLinearMap.IsStronglySubhomogeneousOn.map_zero`, `ContinuousLinearMap.IsStronglySubhomogeneousOn.deriv_norm_le`, `ContinuousLinearMap.IsStronglySubhomogeneousOn.iteratedDeriv_two_norm_le`, `ContinuousLinearMap.deriv_rpowEnd_apply_eq_smul_inv_smul`, `ContinuousLinearMap.IsStronglySubhomogeneousOn.deriv_rpow_norm_le`.
- `ContinuousLinearMap.isStronglySubhomogeneousOn_of_weightedPowerSeries`, `ContinuousLinearMap.forall_isStronglySubhomogeneousOn_of_weightedPowerSeries`, `ContinuousLinearMap.forall_isStronglySubhomogeneousOn_of_weightedPowerSeries_open`.
- `ContinuousLinearMap.isStronglySubhomogeneousOn_pow_three`, `ContinuousLinearMap.isStronglySubhomogeneousOn_pow_four_add_pow_five`, `ContinuousLinearMap.isStronglySubhomogeneousOn_exp_pow_three_sub_one`, `ContinuousLinearMap.not_isSubhomogeneousOn_sq`, `ContinuousLinearMap.not_isSubhomogeneousOn_pow_four_add_pow_four`.

**Literature-linked results**

- *theorem, related* — Theorems proved in PositiveHomogeneous.Subhomogeneous: Subhomogeneous and strongly subhomogeneous functions near the origin under contracting one-parameter dilation groups. (39 declarations; Christ & Geller 1984; Ruzhansky & Suragan 2017; Arendt & Batty 1988)

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Folland 2015](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*; [Christ & Geller 1984](https://doi.org/10.1215/s0012-7094-84-05127-5), *Singular integral characterizations of Hardy spaces on homogeneous groups*; [Ruzhansky & Suragan 2017](https://doi.org/10.1016/j.aim.2017.07.020), *Hardy and Rellich inequalities, identities, and sharp remainders on homogeneous groups*; [Arendt & Batty 1988](https://doi.org/10.1090/s0002-9947-1988-0933321-3), *Tauberian theorems and stability of one-parameter semigroups*


