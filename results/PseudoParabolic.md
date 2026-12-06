# Pseudo Parabolic

Area `PaperLib.Analysis.PseudoParabolic` of DeepMind's PaperLib: 9 modules, 226 public theorems, 49 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CauchyLocal1D` | 12 | Unconditional Local Well-Posedness in `W^{3,2}(ℝ)` for 1D Pseudo-Parabolic Equations |
| `CauchyParabolic1D` | 13 | Unconditional Parabolic (`γ > 0`) Local Well-Posedness in `W^{3,2}(ℝ)` |
| `Duhamel1D` | 13 | Pseudo-Parabolic Duhamel Integral on `W^{k,2}(ℝ)` |
| `DuhamelParabolic1D` | 6 | Parabolic Smoothing and Maximal `L²_t` Regularity for the 1D Pseudo-Parabolic Duhamel Operator |
| `EnergyIdentities1D` | 22 | Frequency-Truncation Bochner Energy Identities and Integral Gronwall in 1D |
| `FluxIdentity1D` | 21 | Integration by Parts, Convex-Flux Identities, and `L¹`-BV Decay in 1D |
| `Nemytskii1D` | 26 | Nemytskii Composition Operators on `W^{1,2}(ℝ)` and `W^{2,2}(ℝ)` |
| `Resolvent1D` | 62 | Helmholtz Resolvent and Pseudo-Parabolic Fourier Semigroups on `W^{k,2}(ℝ)` |
| `Sobolev1D` | 51 | One-Dimensional Whole-Line Sobolev Calculus on `W^{k,2}(ℝ)` |

### Unconditional Local Well-Posedness in `W^{3,2}(ℝ)` for 1D Pseudo-Parabolic Equations

`PaperLib.Analysis.PseudoParabolic.CauchyLocal1D` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PseudoParabolic/CauchyLocal1D.lean) · 12 public theorems · 2 definitions · 1,242 lines

This module establishes the unconditional local existence, `W^{3,2}(ℝ)` persistence, uniqueness, and strong-solution regularity for the one-dimensional pseudo-parabolic Cauchy problem `(1 - α ∂_x²) ∂_t φ - β ∂_x² φ + δ ∂_x³ φ + γ ∂_x⁴ φ = -∂_x(f(φ + U) - f(U)) + F` (`α > 0`, `β ≥ 0`, `γ ≥ 0`, `δ ∈ ℝ`, `f ∈ C²(ℝ)`), with lifespan `t₀ = t₀(M) > 0` independent of the initial time `τ ≥ 0`:

1. **Completeness of the `W^{3,2}`-bounded ball in `C⁰([τ, τ + t₀]; W^{2,2}(ℝ))`**:
- `TauCeti.isClosed_wkp3_ball_in_wkp2`: Fatou/Plancherel closedness of the `W^{3,2}` ball of radius `R` inside `W^{2,2}(ℝ)`.
- `TauCeti.isClosed_wkp3_ball_continuous`: closedness (hence completeness) of `Z_R` inside `C(Set.Icc τ T, W^{2,2}(ℝ))`.
2. **General unconditional mild fixed-point & uniqueness framework (`γ ≥ 0`, `δ ∈ ℝ`)**:
- `TauCeti.pseudoParabolicMildRHS`: the mild Duhamel map parameterized by a `W^{3,2}(ℝ)`-valued forcing Duhamel term `W_F`.
- `TauCeti.existsUnique_pseudoParabolicMild`: unconditional Banach contraction on `Z_{2M}` producing a unique mild solution `φ ∈ C⁰([τ, τ + t₀]; W^{3,2}(ℝ))` with `sup ‖φ‖ ≤ 2 M` and uniqueness among all continuous `W^{3,2}(ℝ)` mild solutions on `[τ, τ + t₀]`.
3. **Strong-solution differentiation and unconditional local well-posedness for `γ = δ = 0`**:
- `TauCeti.pseudoParabolicZeroDispStrongSol_of_mild`: differentiating the `W^{3,2}` mild Duhamel formula in time for `γ = δ = 0` yields `φ_t ∈ C⁰([τ, τ + t₀]; W^{3,2}(ℝ))`, the Bochner FTC identity, and `(1 - α ∂_x²) φ_t - β ∂_x² φ = -∂_x N(φ, U) + F`.
- `TauCeti.existsUnique_pseudoParabolic_local_zero_disp`: complete unconditional local well-posedness in `C⁰([τ, τ + t₀]; W^{3,2}(ℝ))` with `τ`-independent lifespan `t₀(M) > 0` for `γ = δ = 0`, ready to feed directly into `EnergyIdentities1D` and global continuation.

**Main declarations**

- `TauCeti.isClosed_wkp3_ball_in_wkp2`, `TauCeti.isClosed_wkp3_ball_continuous`
- `TauCeti.pseudoParabolicMildRHS`, `TauCeti.pseudoParabolicMildUnique`
- `TauCeti.existsUnique_pseudoParabolicMild`
- `TauCeti.pseudoParabolicZeroDispStrongSol_of_mild`
- `TauCeti.existsUnique_pseudoParabolic_local_zero_disp`

**Literature-linked results**

- *theorem, close match* — Proves closedness and completeness of the W^(3,2) constraint ball, Banach contraction existence and uniqueness of W^(3,2) mild solutions, and strong time-differentiation for the zero-dispersion equation. (12 declarations; Showalter & Ting 1970; Benjamin, Bona & Mahony 1972; Cao, Yin & Wang 2009)

**Sources**: [Pazy 1983](https://doi.org/10.1007/978-1-4612-5561-1), *Semigroups of Linear Operators and Applications to Partial Differential Equations*; [Showalter 2013](https://doi.org/10.1090/surv/049), *Monotone Operators in Banach Space and Nonlinear Partial Differential Equations*; [Showalter & Ting 1970](https://doi.org/10.1137/0501001), *Pseudoparabolic Partial Differential Equations*; [Benjamin, Bona & Mahony 1972](https://doi.org/10.1098/rsta.1972.0032), *Model equations for long waves in nonlinear dispersive systems*; [Cao, Yin & Wang 2009](https://doi.org/10.1016/j.jde.2009.03.021), *Cauchy problems of semilinear pseudo-parabolic equations*


### Unconditional Parabolic (`γ > 0`) Local Well-Posedness in `W^{3,2}(ℝ)`

`PaperLib.Analysis.PseudoParabolic.CauchyParabolic1D` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PseudoParabolic/CauchyParabolic1D.lean) · 13 public theorems · 1 definitions · 1,451 lines

Flags: 1 formalization caveat

This module establishes the unconditional local existence, `C⁰_t W^{3,2} ∩ L²_t W^{4,2}` maximal regularity, time-differentiation, and uniqueness for the one-dimensional fourth-order dispersive-dissipative pseudo-parabolic Cauchy problem `(1 - α ∂_x²) ∂_t φ - β ∂_x² φ + δ ∂_x³ φ + γ ∂_x⁴ φ = -∂_x(f(φ + U) - f(U)) + F` (`α > 0`, `β ≥ 0`, `γ > 0`, `δ ∈ ℝ`, `f ∈ C²(ℝ)`), with lifespan `t₀ = t₀(M) ∈ (0, 1]` independent of the initial time `τ ≥ 0`:

1. **General Duhamel time-integration (FTC) for `γ ≥ 0`, `δ ∈ ℝ`**:
- `TauCeti.integral_lowerOrder_pseudoParabolicSemigroup1D_eq_integral_deriv`: Bochner Fubini FTC in `W^{k,2}(ℝ)` for `∫_τ^t S_{k+2}(t - s) (v s) ds` when `v ∈ C⁰([τ, T]; W^{k+2,2}(ℝ))`.
2. **Parabolic `L²(τ, T; W^{4,2}(ℝ))` lifts and `W^{2,2}` time-integration (`γ > 0`)**:
- `TauCeti.pseudoParabolicHomogLift1D`, `TauCeti.integral_norm_sq_pseudoParabolicHomogLift1D_le`, `TauCeti.lowerOrder_pseudoParabolicSemigroup1D_sub_eq_integral_homogLift`: `W^{4,2}` lift, `L²_t` trace bound, and `W^{2,2}` Bochner FTC for `S₃(t - τ) φ_τ` (`φ_τ ∈ W^{3,2}(ℝ)`).
- `TauCeti.lowerOrder_pseudoParabolicDuhamel1DSmooth_eq_integral`: `W^{2,2}` Bochner FTC for `pseudoParabolicDuhamel1DSmooth` with forcing `G ∈ L²(τ, T; W^{0,2}(ℝ))`.
3. **Strong-solution regularity and unconditional local well-posedness for `γ > 0`**:
- `TauCeti.pseudoParabolicParabolicStrongSol_of_mild`: upgrades any `C⁰([τ, T]; W^{3,2}(ℝ))` mild solution with `L²(τ, T; L²(ℝ))` forcing `F` to a strong solution `(φ, φ_t, φ4)` with `φ_t ∈ L²(τ, T; W^{2,2}(ℝ))`, `φ4 ∈ L²(τ, T; W^{4,2}(ℝ))` (`∂_x φ4 ∈ L²_t W^{3,2}`), Bochner FTC in `W^{2,2}(ℝ)`, and exact `W^{0,2}` and a.e. PDE equalities.
- `TauCeti.existsUnique_pseudoParabolic_local`: complete unconditional local well-posedness for `γ > 0` with `τ`-independent lifespan `t₀ = t₀(M) ∈ (0, 1]`.

**Main declarations**

- `TauCeti.integral_lowerOrder_pseudoParabolicSemigroup1D_eq_integral_deriv`
- `TauCeti.pseudoParabolicHomogLift1D`
- `TauCeti.integral_norm_sq_pseudoParabolicHomogLift1D_le`
- `TauCeti.lowerOrder_pseudoParabolicSemigroup1D_sub_eq_integral_homogLift`
- `TauCeti.lowerOrder_pseudoParabolicDuhamel1DSmooth_eq_integral`
- `TauCeti.pseudoParabolicParabolicStrongSol_of_mild`
- `TauCeti.existsUnique_pseudoParabolic_local`

**Literature-linked results**

- *theorem, close match* — Proves L^2_t(W^(4,2)) trace bounds, Bochner fundamental-theorem-of-calculus identities, strong parabolic regularity upgrades, and unconditional local well-posedness for positive fourth-order dissipation. (13 declarations; Showalter & Ting 1970; Xu & Su 2013; Gopala Rao & Ting 1972)

**Sources**: [Cazenave & Haraux 1998](https://doi.org/10.1093/oso/9780198502777.001.0001), *An Introduction to Semilinear Evolution Equations*; [Taylor 2010](https://doi.org/10.1007/978-1-4419-7055-8), *Partial Differential Equations I*; [Showalter & Ting 1970](https://doi.org/10.1137/0501001), *Pseudoparabolic Partial Differential Equations*; [Xu & Su 2013](https://doi.org/10.1016/j.jfa.2013.03.010), *Global existence and finite time blow-up for a class of semilinear pseudo-parabolic equations*; [Gopala Rao & Ting 1972](https://doi.org/10.1007/bf00281474), *Solutions of pseudo-heat equations in the whole space*


### Pseudo-Parabolic Duhamel Integral on `W^{k,2}(ℝ)`

`PaperLib.Analysis.PseudoParabolic.Duhamel1D` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PseudoParabolic/Duhamel1D.lean) · 13 public theorems · 1 definitions · 424 lines

This module develops the inhomogeneous Duhamel operator for the 1D dispersive-dissipative pseudo-parabolic equation `(1 - α ∂_x²) ∂_t φ - β ∂_x² φ + δ ∂_x³ φ + γ ∂_x⁴ φ = G` (`α > 0`, `β ≥ 0`, `γ ≥ 0`, `δ ∈ ℝ`):

- `TauCeti.pseudoParabolicDuhamel1D`: `W(t) = ∫ s in τ..t, S(t - s) (R_α G(s)) ∈ W^{k+2,2}(ℝ)`.
- Algebraic, contraction, continuity, and `γ = δ = 0` `W^{3,2}(ℝ)` bounds (`pseudoParabolicDuhamel1D_self`, `pseudoParabolicDuhamel1D_sub`, `norm_pseudoParabolicDuhamel1D_le`, `norm_pseudoParabolicDuhamel1D_le_of_bound`, `norm_integral_helmholtzDerivResolvent1D_le`, `continuousOn_pseudoParabolicDuhamel1D`, `norm_pseudoParabolicDuhamel1D_wkp3_zero_disp_le`).

**Main declarations**

- `TauCeti.pseudoParabolicDuhamel1D`, `TauCeti.norm_pseudoParabolicDuhamel1D_le`, `TauCeti.norm_pseudoParabolicDuhamel1D_le_of_bound`, `TauCeti.norm_integral_helmholtzDerivResolvent1D_le`, `TauCeti.continuousOn_pseudoParabolicDuhamel1D`, `TauCeti.norm_pseudoParabolicDuhamel1D_wkp3_zero_disp_le`

**Literature-linked results**

- *theorem, close match* — Proves initial vanishing, linearity, Bochner norm bounds via Helmholtz resolvent estimates, and continuity in time on W^(k+2,2)(R) and W^(3,2)(R). (13 declarations; Showalter & Ting 1970; Cao, Yin & Wang 2009; Chen & Tian 2015)

**Sources**: [Pazy 1983](https://doi.org/10.1007/978-1-4612-5561-1), *Semigroups of Linear Operators and Applications to Partial Differential Equations*; [Cazenave & Haraux 1998](https://doi.org/10.1093/oso/9780198502777.001.0001), *An Introduction to Semilinear Evolution Equations*; [Showalter & Ting 1970](https://doi.org/10.1137/0501001), *Pseudoparabolic Partial Differential Equations*; [Cao, Yin & Wang 2009](https://doi.org/10.1016/j.jde.2009.03.021), *Cauchy problems of semilinear pseudo-parabolic equations*; [Chen & Tian 2015](https://doi.org/10.1016/j.jde.2015.01.038), *Initial boundary value problem for a class of semilinear pseudo-parabolic equations with logarithmic nonlinearity*


### Parabolic Smoothing and Maximal `L²_t` Regularity for the 1D Pseudo-Parabolic Duhamel Operator

`PaperLib.Analysis.PseudoParabolic.DuhamelParabolic1D` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PseudoParabolic/DuhamelParabolic1D.lean) · 6 public theorems · 2 definitions · 1,441 lines

Flags: 1 formalization caveat

This module develops the parabolic `C⁰_t W^{k+3,2}(ℝ) ∩ L²_t W^{k+4,2}(ℝ)` regularity theory for the inhomogeneous 1D pseudo-parabolic Duhamel operator `W(t) = ∫ s in τ..t, S(t - s) (R_α G(s))` when `γ > 0` (`α > 0`, `β ≥ 0`, `δ ∈ ℝ`):

- `TauCeti.pseudoParabolicDuhamel1DSmooth`: canonical smooth lift of `W(t)` in `W^{k+3,2}(ℝ)`.
- `TauCeti.lowerOrder_pseudoParabolicDuhamel1DSmooth`: order-lowering compatibility with `TauCeti.pseudoParabolicDuhamel1D`.
- `TauCeti.pseudoParabolicDuhamel1DSmooth_self`, `TauCeti.pseudoParabolicDuhamel1DSmooth_sub`: initial vanishing and linearity in `G₁ - G₂`.
- `TauCeti.norm_pseudoParabolicDuhamel1DSmooth_le`: explicit `W^{k+3,2}(ℝ)` estimate in terms of `√(2 * (t - τ) + (1 + α) / (2 * γ)) * √(∫ s in τ..t, ‖G s‖ ^ 2)`.
- `TauCeti.continuousOn_pseudoParabolicDuhamel1DSmooth`: continuity in `t ∈ [τ, T]` in `W^{k+3,2}(ℝ)` for `G ∈ L²(τ, T; W^{k,2}(ℝ))`.
- `TauCeti.exists_pseudoParabolicDuhamel1D_lift4_and_L2_bound`: existence of an a.e. `W^{k+4,2}(ℝ)` lift `W4` with `Wkp.lowerOrder (k + 3) (W4 t) = pseudoParabolicDuhamel1DSmooth ... τ t G` a.e. and maximal `L²(τ, T; W^{k+3,2}(ℝ))` bound on `∂_x W4`.

**Main declarations**

- `TauCeti.pseudoParabolicDuhamel1DSmooth`
- `TauCeti.lowerOrder_pseudoParabolicDuhamel1DSmooth`
- `TauCeti.pseudoParabolicDuhamel1DSmooth_self`
- `TauCeti.pseudoParabolicDuhamel1DSmooth_sub`
- `TauCeti.norm_pseudoParabolicDuhamel1DSmooth_le`
- `TauCeti.continuousOn_pseudoParabolicDuhamel1DSmooth`
- `TauCeti.exists_pseudoParabolicDuhamel1D_lift4_and_L2_bound`

**Literature-linked results**

- *theorem, close match* — Proves order-lowering compatibility, W^(k+3,2) L^2_t forcing bounds, time continuity, and maximal L^2_t(W^(k+4,2)) derivative estimates for positive fourth-order diffusion. (6 declarations; Showalter & Ting 1970; Xu & Su 2013; Gopala Rao & Ting 1972)

**Sources**: [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Bahouri, Chemin & Danchin 2011](https://doi.org/10.1007/978-3-642-16830-7), *Fourier Analysis and Nonlinear Partial Differential Equations*; [Showalter & Ting 1970](https://doi.org/10.1137/0501001), *Pseudoparabolic Partial Differential Equations*; [Xu & Su 2013](https://doi.org/10.1016/j.jfa.2013.03.010), *Global existence and finite time blow-up for a class of semilinear pseudo-parabolic equations*; [Gopala Rao & Ting 1972](https://doi.org/10.1007/bf00281474), *Solutions of pseudo-heat equations in the whole space*


### Frequency-Truncation Bochner Energy Identities and Integral Gronwall in 1D

`PaperLib.Analysis.PseudoParabolic.EnergyIdentities1D` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PseudoParabolic/EnergyIdentities1D.lean) · 22 public theorems · 7 definitions · 1,478 lines

This module develops frequency-truncation operators on `TauCeti.Wkp (volume : Measure ℝ) ⊤ 2 k`, Bochner time-differentiation of squared Sobolev norms, the three canonical multiplier energy identities for `(1 - α ∂_x²) ∂_t φ - β ∂_x² φ + δ ∂_x³ φ + γ ∂_x⁴ φ = G`, and an integral Gronwall inequality.

**Main declarations**

- `TauCeti.wkpLowerOrder1D`, `TauCeti.wkpFreqCutoff1D`, `TauCeti.wkpFourier1D_wkpFreqCutoff1D_ae`
- `TauCeti.norm_wkpFreqCutoff1D_self_le`, `TauCeti.tendsto_wkpFreqCutoff1D_self`
- `TauCeti.wkpDeriv1D_wkpFreqCutoff1D`, `TauCeti.wkpIterDeriv1D_wkpFreqCutoff1D`
- `TauCeti.norm_sq_sub_eq_two_mul_integral_inner_of_bochner`
- `TauCeti.norm_sq_wkpIterDeriv1D_sub_eq_two_mul_integral`
- `TauCeti.norm_sq_wkpIterDeriv1D_three_sub_eq_neg_two_mul_integral`
- `TauCeti.pp_energy_identity_zero`, `TauCeti.pp_energy_identity_zero_convex_flux`
- `TauCeti.pp_energy_identity_one`, `TauCeti.pp_energy_identity_two`, `TauCeti.pp_energy_identity_two_deg`
- `TauCeti.energy_gronwall_le`

**Literature-linked results**

- *theorem, close match* — Proves Plancherel cutoff approximation, Bochner differentiation identities for squared Sobolev norms, the zeroth-, first-, and second-order energy identities, and an integral Gronwall inequality. (22 declarations; Barenblatt, Zheltov & Kochina 1960; Benjamin, Bona & Mahony 1972; Showalter & Ting 1970)

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Barenblatt, Zheltov & Kochina 1960](https://doi.org/10.1016/0021-8928(60)90107-6), *Basic concepts in the theory of seepage of homogeneous liquids in fissured rocks [strata]*; [Benjamin, Bona & Mahony 1972](https://doi.org/10.1098/rsta.1972.0032), *Model equations for long waves in nonlinear dispersive systems*; [Showalter & Ting 1970](https://doi.org/10.1137/0501001), *Pseudoparabolic Partial Differential Equations*


### Integration by Parts, Convex-Flux Identities, and `L¹`-BV Decay in 1D

`PaperLib.Analysis.PseudoParabolic.FluxIdentity1D` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PseudoParabolic/FluxIdentity1D.lean) · 21 public theorems · 2 definitions · 669 lines

This module develops integration-by-parts identities on the one-dimensional whole-line Sobolev spaces `TauCeti.Wkp (volume : Measure ℝ) ⊤ 2 k`, the convex-flux (Bregman divergence) identity for scalar conservation laws with smooth background profiles, and an `L¹`-BV Barbalat decay lemma on `[0, ∞)`:

1. **Integration by parts on `W^{k,2}(ℝ)`**:
- `TauCeti.integral_wkpEval1D_mul_wkpIterDeriv1D_eq_neg`: for `u, v ∈ W^{1,2}(ℝ)`, `∫ u(x) v'(x) dx = - ∫ u'(x) v(x) dx`.
- `TauCeti.integral_wkpValue1D_mul_wkpIterDeriv1D_eq_neg`: `L²`-representative form `∫ u v' = - ∫ u' v`.
- `TauCeti.integral_wkpIterDeriv1D_mul_succ_eq_neg`: general higher-order step `∫ (∂_x^j u)(∂_x^{m+1} v) = - ∫ (∂_x^{j+1} u)(∂_x^m v)`.
- Explicit higher-order and dispersive-cancellation corollaries: `TauCeti.integral_wkpIterDeriv1D_one_mul_two_eq_neg`, `TauCeti.integral_wkpIterDeriv1D_one_mul_three_eq_neg`, `TauCeti.integral_wkpIterDeriv1D_two_mul_two_eq_zero_mul_four`, `TauCeti.integral_wkpValue1D_mul_wkpIterDeriv1D_self_eq_zero`, `TauCeti.integral_wkpValue1D_mul_wkpIterDeriv1D_three_eq_zero`, `TauCeti.integral_wkpIterDeriv1D_two_mul_three_eq_zero`, `TauCeti.integral_wkpIterDeriv1D_four_mul_three_eq_zero`.
2. **Relative flux potential (Bregman divergence) and convex-flux identity**:
- `TauCeti.relativeFluxPotential`: `Φ(f, u, v) = ∫ η in 0..v, (f'(η + u) - f'(u))`.
- `TauCeti.relativeFluxPotential_eq_sub`, `TauCeti.relativeFluxPotential_nonneg`, `TauCeti.quadratic_le_relativeFluxPotential`.
- `TauCeti.integral_convex_flux_identity`: for `f ∈ C²`, `φ ∈ W^{1,2}(ℝ)`, and bounded `C¹` background `U` with bounded `U'`, `∫ φ (f'(φ + U) φ' + (f'(φ + U) - f'(U)) U') = ∫ Φ(f, U, φ) U'`.
3. **`L¹`-BV Barbalat decay lemma**:
- `TauCeti.tendsto_zero_of_integrableOn_of_abs_sub_le_integral`: if `E : ℝ → ℝ` is nonnegative and integrable on `[0, ∞)`, and `|E t - E s| ≤ ∫ τ in s..t, g τ` for an integrable `g` on `[0, ∞)`, then `E t → 0` as `t → ∞`.

**Main declarations**

- `TauCeti.integral_wkpEval1D_mul_wkpIterDeriv1D_eq_neg`, `TauCeti.integral_wkpValue1D_mul_wkpIterDeriv1D_eq_neg`, `TauCeti.integral_wkpIterDeriv1D_mul_succ_eq_neg`
- `TauCeti.integral_wkpIterDeriv1D_one_mul_two_eq_neg`, `TauCeti.integral_wkpIterDeriv1D_one_mul_three_eq_neg`, `TauCeti.integral_wkpIterDeriv1D_two_mul_two_eq_zero_mul_four`, `TauCeti.integral_wkpValue1D_mul_wkpIterDeriv1D_self_eq_zero`, `TauCeti.integral_wkpValue1D_mul_wkpIterDeriv1D_three_eq_zero`, `TauCeti.integral_wkpIterDeriv1D_two_mul_three_eq_zero`, `TauCeti.integral_wkpIterDeriv1D_four_mul_three_eq_zero`
- `TauCeti.relativeFluxPotential`, `TauCeti.relativeFluxPotential_eq_sub`, `TauCeti.relativeFluxPotential_nonneg`, `TauCeti.quadratic_le_relativeFluxPotential`, `TauCeti.integral_convex_flux_identity`
- `TauCeti.tendsto_zero_of_integrableOn_of_abs_sub_le_integral`

**Literature-linked results**

- *theorem, close match* — Proves integration by parts and dispersive skew-symmetry identities on W^(k,2)(R), the convex-flux energy identity with relative flux potentials, and an L^1-BV Barbalat decay lemma on [0, infinity). (21 declarations; Benjamin, Bona & Mahony 1972; Barenblatt, Zheltov & Kochina 1960; Xu & Su 2013)

**Sources**: [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Showalter 2013](https://doi.org/10.1090/surv/049), *Monotone Operators in Banach Space and Nonlinear Partial Differential Equations*; [Benjamin, Bona & Mahony 1972](https://doi.org/10.1098/rsta.1972.0032), *Model equations for long waves in nonlinear dispersive systems*; [Barenblatt, Zheltov & Kochina 1960](https://doi.org/10.1016/0021-8928(60)90107-6), *Basic concepts in the theory of seepage of homogeneous liquids in fissured rocks [strata]*; [Xu & Su 2013](https://doi.org/10.1016/j.jfa.2013.03.010), *Global existence and finite time blow-up for a class of semilinear pseudo-parabolic equations*


### Nemytskii Composition Operators on `W^{1,2}(ℝ)` and `W^{2,2}(ℝ)`

`PaperLib.Analysis.PseudoParabolic.Nemytskii1D` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PseudoParabolic/Nemytskii1D.lean) · 26 public theorems · 4 definitions · 1,210 lines

This module develops the nonlinear Nemytskii superposition operators `φ ↦ f(φ + U) - f(U)` on the one-dimensional whole-line Sobolev spaces `TauCeti.Wkp (volume : Measure ℝ) ⊤ 2 k` (`k = 1, 2`) using ONLY `ContDiff ℝ 2 f` (never `C³` regularity):

1. **First-order Nemytskii operator on `W^{1,2}(ℝ)`**:
- `TauCeti.nemytskiiH1`: maps `φ ∈ W^{1,2}(ℝ)` to `f(φ + U) - f(U) ∈ W^{1,2}(ℝ)` for `f ∈ C²` and `U ∈ C¹` with bounded `U, U'`.
- `TauCeti.wkpValue1D_nemytskiiH1_ae`, `TauCeti.wkpEval1D_nemytskiiH1`, `TauCeti.wkpIterDeriv1D_one_nemytskiiH1_ae`, `TauCeti.nemytskiiH1_zero`.
- `TauCeti.norm_nemytskiiH1_sub_le`, `TauCeti.norm_nemytskiiH1_le`: explicit local Lipschitz and ball bounds using ONLY `ContDiff ℝ 2 f`.
- `TauCeti.exists_lipschitz_nemytskiiH1_uniform`: uniform-in-time local Lipschitz constant for uniformly bounded families of backgrounds `U(t, ·)`.
- `TauCeti.nemytskiiH1Const`: specialization to a constant background `U = fun _ ↦ ũ`.
2. **Second-order Nemytskii operator on `W^{2,2}(ℝ)`**:
- `TauCeti.nemytskiiH2`: maps `φ ∈ W^{2,2}(ℝ)` to `f(φ + U) - f(U) ∈ W^{2,2}(ℝ)` for `f ∈ C²` and `U ∈ C²` with bounded `U, U', U''` and `U' ∈ L²(ℝ)`.
- `TauCeti.lowerOrder_nemytskiiH2`, `TauCeti.wkpValue1D_nemytskiiH2_ae`, `TauCeti.wkpIterDeriv1D_two_nemytskiiH2_ae`, `TauCeti.nemytskiiH2_zero`.
- `TauCeti.norm_nemytskiiH2_le`: explicit norm bound on bounded subsets of `W^{2,2}(ℝ)`.
- `TauCeti.continuous_nemytskiiH2` and `TauCeti.continuous_nemytskiiH2_uncurry`: continuity and joint continuity in `(t, φ)` using ONLY `ContDiff ℝ 2 f`.
- `TauCeti.nemytskiiH2Const`: specialization to a constant background `U = fun _ ↦ ũ`.

**Main declarations**

- `TauCeti.nemytskiiH1`, `TauCeti.wkpValue1D_nemytskiiH1_ae`, `TauCeti.wkpEval1D_nemytskiiH1`, `TauCeti.wkpIterDeriv1D_one_nemytskiiH1_ae`, `TauCeti.norm_nemytskiiH1_sub_le`, `TauCeti.norm_nemytskiiH1_le`, `TauCeti.exists_lipschitz_nemytskiiH1_uniform`, `TauCeti.nemytskiiH1Const`
- `TauCeti.nemytskiiH2`, `TauCeti.lowerOrder_nemytskiiH2`, `TauCeti.wkpValue1D_nemytskiiH2_ae`, `TauCeti.wkpIterDeriv1D_two_nemytskiiH2_ae`, `TauCeti.norm_nemytskiiH2_le`, `TauCeti.continuous_nemytskiiH2`, `TauCeti.continuous_nemytskiiH2_uncurry`, `TauCeti.nemytskiiH2Const`

**Literature-linked results**

- *theorem, close match* — Proves weak derivative formulas, local Lipschitz continuity and polynomial norm bounds on bounded Sobolev balls, uniform-in-time Lipschitz bounds, and joint continuity under C^2 flux assumptions. (26 declarations; Xu & Su 2013; Chen & Tian 2015; Cao, Yin & Wang 2009)

**Sources**: [Runst & Sickel 1996](https://doi.org/10.1515/9783110812411), *Sobolev Spaces of Fractional Order, Nemytskij Operators, and Nonlinear Partial Differential Equations*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Xu & Su 2013](https://doi.org/10.1016/j.jfa.2013.03.010), *Global existence and finite time blow-up for a class of semilinear pseudo-parabolic equations*; [Chen & Tian 2015](https://doi.org/10.1016/j.jde.2015.01.038), *Initial boundary value problem for a class of semilinear pseudo-parabolic equations with logarithmic nonlinearity*; [Cao, Yin & Wang 2009](https://doi.org/10.1016/j.jde.2009.03.021), *Cauchy problems of semilinear pseudo-parabolic equations*


### Helmholtz Resolvent and Pseudo-Parabolic Fourier Semigroups on `W^{k,2}(ℝ)`

`PaperLib.Analysis.PseudoParabolic.Resolvent1D` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PseudoParabolic/Resolvent1D.lean) · 62 public theorems · 14 definitions · 1,315 lines

Flags: 4 formalization caveats

This module constructs the Helmholtz resolvent `R_α = (1 - α ∂_x²)⁻¹`, the regularized derivative resolvent `R_α ∂_x`, and the dispersive-dissipative pseudo-parabolic Fourier semigroup `S(t)` associated with `(1 - α ∂_x²) ∂_t φ - β ∂_x² φ + δ ∂_x³ φ + γ ∂_x⁴ φ = 0` (`α > 0`, `β ≥ 0`, `γ ≥ 0`, `δ ∈ ℝ`) directly on `TauCeti.Wkp (volume : Measure ℝ) ⊤ 2 k` using `TauCeti.wkpFourierMultiplier` and the `2πξ` Fourier convention of `PaperLib.Analysis.PseudoParabolic.Sobolev1D`.

**Main declarations**

- `TauCeti.wkpZeroEquivLp1D`: isometric equivalence `W^{0,2}(ℝ) ≃ₗᵢ[ℝ] L²(ℝ)`.
- `TauCeti.helmholtzSymbol`, `TauCeti.helmholtzOp1D`, `TauCeti.helmholtzResolvent1D`, `TauCeti.helmholtzResolvent1DMap`, `TauCeti.helmholtzDerivResolvent1D`.
- `TauCeti.pseudoParabolicSymbol`, `TauCeti.pseudoParabolicSemigroupSymbol`, `TauCeti.pseudoParabolicSemigroup1D`: strongly continuous contraction semigroup on `W^{k,2}(ℝ)`.
- `TauCeti.pseudoParabolicGenerator0`, `TauCeti.pseudoParabolicDampingRemainder1D`, `TauCeti.pseudoParabolicSemigroup1D_eq_exp_add_remainder`: bounded generator and `e^{-(β/α)t}` damping decomposition when `γ = δ = 0`.
- `TauCeti.pseudoParabolicGenerator1D`, `TauCeti.hasDerivAt_lowerOrder_pseudoParabolicSemigroup1D`, `TauCeti.helmholtzOp1D_pseudoParabolicGenerator1D`: general generator and homogeneous PDE.
- `TauCeti.pseudoParabolicSemigroup1DSmooth`, `TauCeti.pseudoParabolicSemigroup1DDeriv`, `TauCeti.integral_norm_sq_pseudoParabolicSemigroup1DDeriv_le`: parabolic smoothing and homogeneous `L²_t` trace bound when `γ > 0` (the inhomogeneous Duhamel operator and regularity live in `PaperLib.Analysis.PseudoParabolic.Duhamel1D`).

**Literature-linked results**

- *theorem, close match* — Proves resolvent operator norm bounds, strong continuity and contractivity of S(t), exponential damping decomposition when gamma = delta = 0, semigroup PDE identities, and L^2_t parabolic trace bounds. (62 declarations; Showalter & Ting 1970; Gopala Rao & Ting 1972; Benjamin, Bona & Mahony 1972)

**Sources**: [Pazy 1983](https://doi.org/10.1007/978-1-4612-5561-1), *Semigroups of Linear Operators and Applications to Partial Differential Equations*; [Taylor 2010](https://doi.org/10.1007/978-1-4419-7055-8), *Partial Differential Equations I*; [Showalter & Ting 1970](https://doi.org/10.1137/0501001), *Pseudoparabolic Partial Differential Equations*; [Gopala Rao & Ting 1972](https://doi.org/10.1007/bf00281474), *Solutions of pseudo-heat equations in the whole space*; [Benjamin, Bona & Mahony 1972](https://doi.org/10.1098/rsta.1972.0032), *Model equations for long waves in nonlinear dispersive systems*


### One-Dimensional Whole-Line Sobolev Calculus on `W^{k,2}(ℝ)`

`PaperLib.Analysis.PseudoParabolic.Sobolev1D` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PseudoParabolic/Sobolev1D.lean) · 51 public theorems · 16 definitions · 1,308 lines

This module develops the canonical one-dimensional whole-line Sobolev calculus directly on `TauCeti.Wkp (volume : Measure ℝ) ⊤ 2 k` without introducing proxy carriers:

1. **Spatial weak derivatives and norm-squared decomposition**:
- `TauCeti.wkpValue1D`: continuous linear map `W^{k,2}(ℝ) →L[ℝ] L²(ℝ)` casting `volume.restrict ⊤` to `volume`.
- `TauCeti.wkpDeriv1D`: spatial weak derivative `W^{k+1,2}(ℝ) →L[ℝ] W^{k,2}(ℝ)`.
- `TauCeti.wkpIterDeriv1D`: `j`-th spatial derivative `W^{k,2}(ℝ) →L[ℝ] L²(ℝ)` for `j ≤ k`.
- `TauCeti.norm_sq_wkp_eq_sum_iterDeriv1D` and explicit specializations for `k = 1, 2, 3, 4`.
- `TauCeti.wkpEval1D`, `TauCeti.hasDerivAt_wkpEval1D`, `TauCeti.contDiff_two_wkpEval1D`: canonical `C₀(ℝ, ℝ)` representative for `1 ≤ k` and classical derivative compatibility.
2. **Exact Plancherel / Fourier characterization & Hermitian Fourier multipliers**:
- `TauCeti.wkpFourier1D`, `TauCeti.wkpFourier1D_wkpDeriv1D_ae`, `TauCeti.norm_sq_wkpIterDeriv1D_eq_integral`.
- `TauCeti.existsUnique_wkp_of_memLp_fourier_weight`, `TauCeti.existsUnique_wkp_of_forall_integrable_fourier`: Fourier reconstruction of `W^{k,2}(ℝ)`.
- `TauCeti.wkpFourierMultiplier`: bounded real-linear Fourier multiplier `W^{k,2}(ℝ) →L[ℝ] W^{k',2}(ℝ)` for Hermitian-symmetric symbols of polynomial growth order `d`, with explicit operator norm bound.
3. **Sharp 1D Gagliardo–Nirenberg interpolation chains**:
- `TauCeti.abs_wkpEval1D_sq_le_mul`, `TauCeti.norm_wkpEval1D_le_sqrt_two_mul`, `TauCeti.norm_wkpEval1D_le_norm`, `TauCeti.norm_wkpIterDeriv1D_one_sq_le`.
- `TauCeti.norm_wkpEval1D_wkp2_le`, `TauCeti.norm_wkpEval1D_wkp3_le`, `TauCeti.norm_wkpEval1D_wkp4_le`.

**Main declarations**

- `TauCeti.wkpValue1D`, `TauCeti.wkpDeriv1D`, `TauCeti.wkpIterDeriv1D`, `TauCeti.wkpEval1D`
- `TauCeti.norm_sq_wkp_eq_sum_iterDeriv1D`, `TauCeti.hasDerivAt_wkpEval1D`, `TauCeti.contDiff_two_wkpEval1D`
- `TauCeti.wkpFourier1D`, `TauCeti.wkpFourier1D_wkpDeriv1D_ae`, `TauCeti.norm_sq_wkpIterDeriv1D_eq_integral`, `TauCeti.existsUnique_wkp_of_memLp_fourier_weight`, `TauCeti.wkpFourierMultiplier`
- `TauCeti.abs_wkpEval1D_sq_le_mul`, `TauCeti.norm_wkpEval1D_le_sqrt_two_mul`, `TauCeti.norm_wkpIterDeriv1D_one_sq_le`, `TauCeti.norm_wkpEval1D_wkp2_le`, `TauCeti.norm_wkpEval1D_wkp3_le`, `TauCeti.norm_wkpEval1D_wkp4_le`

**Literature-linked results**

- *theorem, close match* — Proves Sobolev norm decompositions, exact Fourier derivative identities and reconstruction criteria, multiplier norm bounds, and sharp 1D Gagliardo-Nirenberg interpolation inequalities. (51 declarations; Bahouri, Chemin & Danchin 2011; Leoni 2009; Showalter & Ting 1970)

**Sources**: [Leoni 2017](https://doi.org/10.1090/gsm/181), *A First Course in Sobolev Spaces*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Bahouri, Chemin & Danchin 2011](https://doi.org/10.1007/978-3-642-16830-7), *Fourier Analysis and Nonlinear Partial Differential Equations*; [Leoni 2009](https://doi.org/10.1090/gsm/105), *A First Course in Sobolev Spaces*; [Showalter & Ting 1970](https://doi.org/10.1137/0501001), *Pseudoparabolic Partial Differential Equations*


