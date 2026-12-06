# Fractional p-Laplacian

Area `PaperLib.Analysis.FractionalPLaplacian` of DeepMind's PaperLib: 8 modules, 203 public theorems, 30 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 95 | Pointwise Fractional $p$-Laplacian, Weighted Tail Space, and Hyperplane Reflection Geometry |
| `RenormalizedDirichlet` | 13 | Renormalized Dirichlet Solutions for the Fractional `p`-Laplacian with `L¹` Data |
| `RenormalizedEstimates` | 4 | Test-Function Extension, Truncation Estimates, and Nonnegativity for Renormalized Solutions |
| `RenormalizedExistence` | 3 | Existence of Nonnegative Renormalized Dirichlet Solutions for the Fractional `p`-Laplacian |
| `SmoothDensity` | 13 | Smooth Domains and Smooth Compact-Support Density in Homogeneous Fractional Sobolev Spaces |
| `WeakDirichlet` | 14 | Weak Dirichlet Problem, Comparison, and Truncation Bounds for the Fractional `p`-Laplacian |
| `WeakOperator` | 49 | Regional-Complement Fractional `p`-Laplacian Operator, Pairing, and Energy Monotonicity |
| `WspMollification` | 12 | Translation Continuity, Smooth Multipliers, and Mollification in Fractional Sobolev Spaces |

### Pointwise Fractional $p$-Laplacian, Weighted Tail Space, and Hyperplane Reflection Geometry

`PaperLib.Analysis.FractionalPLaplacian.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalPLaplacian/Basic.lean) · 95 public theorems · 17 definitions · 1,316 lines

Foundational analytical and geometric infrastructure on `EuclideanSpace ℝ (Fin n)` for the fractional $p$-Laplacian $(-\Delta)^s_p$ ($p \ge 2$, $s \in (0, 1)$) and the method of moving planes:

1. **Hyperplane reflection geometry (`planeReflect`, `dirReflect`)**: coordinate-0 hyperplane reflection `x ↦ (2 λ - x₀, x')` and general unit-direction reflection `x ↦ x + 2 (λ - ⟪x, e⟫) e`, isometric/measurable equivalences, volume preservation, distance reflection identities, orthogonal rotation aligning `e₀` with any unit vector `e`, radiality from reflection invariance, `leftHalfSpace`, `reflectedFun`, `antisymmDiff` (`IsAntisymmetricAbout`), `IsSymmetricInFirstCoord`, and `IsConvexInFirstCoord`.
2. **Signed $(p - 1)$-power monotonicity (`porosityPhi (p - 1)`)**: sharp lower monotonicity `2 ^ (2 - p) * (a - b) ^ (p - 1) ≤ porosityPhi (p - 1) a - porosityPhi (p - 1) b` (`2 ≤ p`), mean-value Lipschitz bound, and nonnegative homogeneity.
3. **Weighted tail space $\mathcal{L}_{sp}$ and local $C^{1,1}$ regularity**: `MemFracPTail` (bounded functions, scaling, isometry invariance, exterior kernel integrability) and `IsLocallyC11` (differentiability, quadratic Taylor bound via MVT, scaling, isometries, $C^2$).
4. **Pointwise Cauchy principal value fractional $p$-Laplacian**: `fracPLaplacianTrunc`, `HasFracPLaplacianPV`, `fracPLaplacianPV`, `fracPLaplacian`, PV convergence on `IsLocallyC11 Ω u ∩ MemFracPTail s p u` (`0 < s < 1`, `2 ≤ p`), scaling, isometry invariance, vanishing on constants, and non-vacuity/sharpness witnesses.

**Main declarations**

- `TauCeti.PDE.planeReflect`, `TauCeti.PDE.planeReflectIsometryEquiv`, `TauCeti.PDE.planeReflect_measurePreserving`, `TauCeti.PDE.norm_sub_planeReflect_sq_sub`, `TauCeti.PDE.inv_rpow_norm_sub_planeReflect_lt`.
- `TauCeti.PDE.dirReflect`, `TauCeti.PDE.dirReflectIsometryEquiv`, `TauCeti.PDE.dirReflect_measurePreserving`, `TauCeti.PDE.exists_linearIsometryEquiv_map_single_zero`, `TauCeti.PDE.eq_of_norm_eq_of_forall_dirReflect_eq`.
- `TauCeti.PDE.leftHalfSpace`, `TauCeti.PDE.reflectedFun`, `TauCeti.PDE.antisymmDiff`, `TauCeti.PDE.IsAntisymmetricAbout`, `TauCeti.PDE.IsConvexInFirstCoord`, `TauCeti.PDE.IsSymmetricInFirstCoord`, `TauCeti.PDE.planeReflect_mem_of_symmetric_convex`.
- `TauCeti.PDE.two_rpow_sub_mul_rpow_le_porosityPhi_sub`, `TauCeti.PDE.porosityPhi_sub_le_neg_two_rpow_mul`, `TauCeti.PDE.abs_porosityPhi_sub_le`, `TauCeti.PDE.porosityPhi_smul_of_nonneg`.
- `TauCeti.PDE.MemFracPTail`, `TauCeti.PDE.MemFracPTail.integrableOn_kernel_compl_ball`, `TauCeti.PDE.IsLocallyC11`, `TauCeti.PDE.IsLocallyC11.abs_sub_fderiv_le`.
- `TauCeti.PDE.fracPLaplacianTrunc`, `TauCeti.PDE.HasFracPLaplacianPV`, `TauCeti.PDE.fracPLaplacianPV`, `TauCeti.PDE.fracPLaplacian`, `TauCeti.PDE.hasFracPLaplacianPV_of_isLocallyC11`, `TauCeti.PDE.fracPLaplacian_comp_isometryEquiv`, `TauCeti.PDE.fracPLaplacian_smul_of_nonneg`, `TauCeti.PDE.fracPLaplacian_const`, `TauCeti.PDE.exists_isLocallyC11_memFracPTail_nonconst`, `TauCeti.PDE.exists_not_memFracPTail`.

**Literature-linked results**

- *theorem, close match* — Establishes isometric and measure-preserving properties of hyperplane reflections, signed power-nonlinearity monotonicity, principal-value convergence of the fractional p-Laplacian on locally C1,1 tail-integrable functions, and moving-planes reflection identities. (95 declarations; Chen, Li & Li 2017; Di Castro, Kuusi & Palatucci 2015; Iannizzotto, Mosconi & Squassina 2016)

**Sources**: [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Leoni 2017](https://doi.org/10.1090/gsm/181), *A First Course in Sobolev Spaces*; [Chen, Li & Li 2017](https://doi.org/10.1016/j.aim.2016.11.038), *A direct method of moving planes for the fractional Laplacian*; [Di Castro, Kuusi & Palatucci 2015](https://doi.org/10.1016/j.anihpc.2015.04.003), *Local behavior of fractional p-minimizers*; [Iannizzotto, Mosconi & Squassina 2016](https://doi.org/10.4171/rmi/921), *Global Hölder regularity for the fractional p-Laplacian*


### Renormalized Dirichlet Solutions for the Fractional `p`-Laplacian with `L¹` Data

`PaperLib.Analysis.FractionalPLaplacian.RenormalizedDirichlet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalPLaplacian/RenormalizedDirichlet.lean) · 13 public theorems · 2 definitions · 571 lines

Renormalized Dirichlet solutions for `(-Δ)_p^s u = f` in `Ω` (`1 < p < ∞`, `0 < s < 1`, `f ∈ L¹(Ω)`) on finite-dimensional real inner product spaces `E` equipped with Lebesgue `volume`, proved under standard Lean axioms. This module introduces the renormalized solution predicate, establishes basic measurability and exterior-vanishing properties, and proves the bounded `W_0^{s,p}(Ω)` test-function extension.

**Main declarations**

- `MeasureTheory.IsRenormalizedFracPLaplaceSol` (`_def`, `_iff`, `.memWspZero_symmTrunc`, `.integrableOn_levelJumpRegion`, `.tendsto_levelJumpRegion`, `.tendsto_gagliardoSeminorm_symmTrunc_diff`, `.aemeasurable`, `.ae_eq_zero_compl`): renormalized solution predicate and basic properties.
- `MeasureTheory.memWspZero_comp_symmTrunc`: `W_0^{s,p}(Ω)` closure under Lipschitz compositions factoring through symmetric truncations.
- `MeasureTheory.abs_fracPLaplaceIntegrand_le_of_abs_le`, `MeasureTheory.aestronglyMeasurable_fracPLaplaceIntegrand`, `MeasureTheory.measurableSet_levelJumpRegion`: measurability and bounded-test-function kernel bounds used across renormalized theory.
- `MeasureTheory.IsRenormalizedFracPLaplaceSol.integral_eq_mul_of_memWspZero`: test-function extension to bounded `S(u) φ ∈ W_0^{s,p}(Ω)` on bounded smooth domains.

**Literature-linked results**

- *theorem, close match* — Proves closure of homogeneous fractional Sobolev spaces under Lipschitz compositions factoring through symmetric truncations and extends the renormalized pairing identity to bounded Sobolev test functions on smooth domains. (13 declarations; Dal Maso, Murat, Orsina & Prignet 1997; Di Castro, Kuusi & Palatucci 2015; Fiscella, Servadei & Valdinoci 2015)

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Leoni 2017](https://doi.org/10.1090/gsm/181), *A First Course in Sobolev Spaces*; [Dal Maso, Murat, Orsina & Prignet 1997](https://doi.org/10.1016/s0764-4442(97)88893-3), *Definition and existence of renormalized solutions of elliptic equations with general measure data*; [Di Castro, Kuusi & Palatucci 2015](https://doi.org/10.1016/j.anihpc.2015.04.003), *Local behavior of fractional p-minimizers*; [Fiscella, Servadei & Valdinoci 2015](https://doi.org/10.5186/aasfm.2015.4009), *Density properties for fractional Sobolev spaces*


### Test-Function Extension, Truncation Estimates, and Nonnegativity for Renormalized Solutions

`PaperLib.Analysis.FractionalPLaplacian.RenormalizedEstimates` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalPLaplacian/RenormalizedEstimates.lean) · 4 public theorems · 1 definitions · 787 lines

Monotone Lipschitz test-function estimates, truncation-gap tail decay, uniform symmetric-truncation Gagliardo energy bounds, and nonnegativity for renormalized Dirichlet solutions of the fractional `p`-Laplacian `(-Δ)_p^s u = f` in bounded smooth domains `Ω ⊆ E` (`1 < p < ∞`, `0 < s < 1`, `f ∈ L¹(Ω)`), proved under standard Lean axioms.

**Main declarations**

- `MeasureTheory.IsRenormalizedFracPLaplaceSol.integral_eq_comp_of_monotone`: renormalized testing identity for bounded monotone Lipschitz compositions `φ(u)` with asymmetric plateaus `cLo ≤ 0 ≤ cHi`.
- `MeasureTheory.tendsto_integral_fracPLaplaceIntegrand_symmTrunc_gap`: `W_0^{s,p}(Ω)` membership, renormalized pairing identity, and vanishing large-level limit for truncation-gap test functions `T_δ(γ (u - T_h u))`.
- `MeasureTheory.gagliardoSeminorm_rpow_symmTrunc_le_of_isRenormalizedFracPLaplaceSol`: uniform Gagliardo energy bound `[T_k u]_{W^{s,p}(E)}^p ≤ k ∫_Ω |f|` for all `k > 0`.
- `MeasureTheory.IsRenormalizedFracPLaplaceSol.ae_nonneg`: nonnegativity `0 ≤ᵐ[volume] u` when `0 ≤ᵐ[volume.restrict Ω] f`.

**Literature-linked results**

- *theorem, close match* — Establishes the renormalized pairing identity for bounded monotone Lipschitz compositions, vanishing large-level truncation-gap limits, linear-in-level Gagliardo energy bounds for symmetric truncations, and almost-everywhere nonnegativity under nonnegative L1 data. (4 declarations; Dal Maso, Murat, Orsina & Prignet 1997; Di Castro, Kuusi & Palatucci 2015)

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Maz'ya 2011](https://doi.org/10.1007/978-3-642-15564-2), *Sobolev Spaces*; [Dal Maso, Murat, Orsina & Prignet 1997](https://doi.org/10.1016/s0764-4442(97)88893-3), *Definition and existence of renormalized solutions of elliptic equations with general measure data*; [Di Castro, Kuusi & Palatucci 2015](https://doi.org/10.1016/j.anihpc.2015.04.003), *Local behavior of fractional p-minimizers*


### Existence of Nonnegative Renormalized Dirichlet Solutions for the Fractional `p`-Laplacian

`PaperLib.Analysis.FractionalPLaplacian.RenormalizedExistence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalPLaplacian/RenormalizedExistence.lean) · 3 public theorems · 1 definitions · 1,381 lines

Existence of nonnegative renormalized Dirichlet solutions for `(-Δ)_p^s u = f` in bounded smooth domains `Ω ⊆ E` with `0 ≤ f ∈ L¹(Ω)` (`1 < p < ∞`, `0 < s < 1`), strong `W_0^{s,p}(Ω)` convergence of fixed-height truncations along monotone weak approximations, and non-vanishing renormalized unit-ball witnesses for `f = 1`, proved under standard Lean axioms.

**Main declarations**

- `MeasureTheory.tendsto_gagliardoSeminorm_symmTrunc_sub_zero`: strong `W_0^{s,p}` convergence of `T_k(vₙ) → T_k(u)` along monotone nonnegative weak approximations.
- `MeasureTheory.exists_isRenormalizedFracPLaplaceSol_nonneg`: existence of a measurable nonnegative renormalized solution vanishing on `Ωᶜ` for `0 ≤ f ∈ L¹(Ω)`.
- `MeasureTheory.exists_not_ae_eq_zero_isRenormalizedFracPLaplaceSol_ball`: concrete non-vanishing nonnegative renormalized solution on `Metric.ball (0 : E) 1` for `f = 1`.

**Literature-linked results**

- *theorem, close match* — Proves strong fractional Sobolev convergence of fixed-height truncations along monotone weak approximations and establishes existence of nonnegative renormalized Dirichlet solutions for nonnegative L1 forcing. (3 declarations; Dal Maso, Murat, Orsina & Prignet 1997; Di Castro, Kuusi & Palatucci 2015; Iannizzotto, Mosconi & Squassina 2016)

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Leoni 2017](https://doi.org/10.1090/gsm/181), *A First Course in Sobolev Spaces*; [Dal Maso, Murat, Orsina & Prignet 1997](https://doi.org/10.1016/s0764-4442(97)88893-3), *Definition and existence of renormalized solutions of elliptic equations with general measure data*; [Di Castro, Kuusi & Palatucci 2015](https://doi.org/10.1016/j.anihpc.2015.04.003), *Local behavior of fractional p-minimizers*; [Iannizzotto, Mosconi & Squassina 2016](https://doi.org/10.4171/rmi/921), *Global Hölder regularity for the fractional p-Laplacian*


### Smooth Domains and Smooth Compact-Support Density in Homogeneous Fractional Sobolev Spaces

`PaperLib.Analysis.FractionalPLaplacian.SmoothDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalPLaplacian/SmoothDensity.lean) · 13 public theorems · 2 definitions · 649 lines

Smooth (`C^∞`) Euclidean domains `MeasureTheory.IsSmoothOpenDomain`, smoothness of open balls, reduction of bounded smooth domains to bounded Lipschitz domains, and the Fiscella--Servadei--Valdinoci smooth compact-support density theorem in `W_0^{s,p}(Ω)` (with and without uniform `L^∞` bounds) together with the characterization of `W_0^{s,p}(Ω)` as the `W^{s,p}(E)`-closure of `C_c^∞(Ω)` on bounded smooth domains (`1 ≤ p`, `0 < s < 1`).

**Main declarations**

- `MeasureTheory.IsSmoothOpenDomain`, `MeasureTheory.isSmoothOpenDomain_def`, `MeasureTheory.isSmoothOpenDomain_iff`, `MeasureTheory.IsSmoothOpenDomain.isOpen`, `MeasureTheory.IsSmoothOpenDomain.measurableSet`, `MeasureTheory.isSmoothOpenDomain_empty`, `MeasureTheory.isSmoothOpenDomain_ball`, `MeasureTheory.IsSmoothOpenDomain.isLipschitzDomain`, `MeasureTheory.IsSmoothOpenDomain.exists_isLipschitzDomainWith_image`, `MeasureTheory.IsSmoothOpenDomain.exists_linearIsometryEquiv_isLipschitzDomainWith`.
- `MeasureTheory.exists_contDiff_tsupport_subset_tendsto_wspNorm`, `MeasureTheory.exists_contDiff_tsupport_subset_tendsto_wspNorm_of_ae_abs_le`, `MeasureTheory.memWspZero_iff_exists_contDiff_tsupport_subset_tendsto_wspNorm`, `MeasureTheory.exists_ne_zero_contDiff_tsupport_subset_ball_tendsto_wspNorm`.

**Literature-linked results**

- *theorem, close match* — Proves that smooth open domains are Lipschitz domains, includes open balls, and establishes the Fiscella-Servadei-Valdinoci density of smooth compactly supported functions in homogeneous fractional Sobolev spaces. (13 declarations; Fiscella, Servadei & Valdinoci 2015; Di Nezza, Palatucci & Valdinoci 2011)

**Sources**: [Leoni 2017](https://doi.org/10.1090/gsm/181), *A First Course in Sobolev Spaces*; [Maz'ya 2011](https://doi.org/10.1007/978-3-642-15564-2), *Sobolev Spaces*; [Fiscella, Servadei & Valdinoci 2015](https://doi.org/10.5186/aasfm.2015.4009), *Density properties for fractional Sobolev spaces*; [Di Nezza, Palatucci & Valdinoci 2011](https://doi.org/10.1016/j.bulsci.2011.12.004), *Hitchhiker's guide to the fractional Sobolev spaces*


### Weak Dirichlet Problem, Comparison, and Truncation Bounds for the Fractional `p`-Laplacian

`PaperLib.Analysis.FractionalPLaplacian.WeakDirichlet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalPLaplacian/WeakDirichlet.lean) · 14 public theorems · 1 definitions · 863 lines

Variational existence, weak comparison principle, uniqueness, symmetric truncation bounds, level-jump tail estimates, subgradient minimality, and unit-ball non-vanishing witnesses for the regional-complement fractional `p`-Laplacian `(-Δ)_p^s u = f` in `W_0^{s,p}(Ω)` (`1 < p < ∞`, `0 < s < 1`) on finite-dimensional real inner product spaces `E` equipped with Lebesgue volume `volume` (`n = Module.finrank ℝ E`), proved under standard Lean axioms.

**Main declarations**

- `MeasureTheory.exists_isWeakFracPLaplaceSol`: variational existence of measurable zero-extended weak solutions on bounded measurable domains `Ω ⊆ E` for `f ∈ L^∞(Ω)`.
- `MeasureTheory.memWspZero_posPart`, `MeasureTheory.ae_le_of_isWeakFracPLaplaceSol`, `MeasureTheory.isWeakFracPLaplaceSol_ae_eq`, `MeasureTheory.ae_nonneg_of_isWeakFracPLaplaceSol`: positive-part stability of `W_0^{s,p}(Ω)`, weak comparison principle, almost-everywhere uniqueness, and nonnegativity.
- `MeasureTheory.memWspZero_symmTrunc`, `MeasureTheory.gagliardoSeminorm_rpow_symmTrunc_le_of_isWeakFracPLaplaceSol`, `MeasureTheory.gagliardoEnergy_symmTrunc_le_of_isWeakFracPLaplaceSol`: symmetric truncation closure and `L¹`-data Gagliardo energy bounds `[T_k(u)]_{W^{s,p}(E)}^p ≤ k ∫_Ω |f|`.
- `MeasureTheory.levelJumpRegion`, `MeasureTheory.mem_levelJumpRegion`, `MeasureTheory.integrableOn_and_setIntegral_levelJumpRegion_le`: two-point level-jump region across `[h, h + 1]` and nonlocal tail bound controlled by `∫_{Ω ∩ {|u| > h}} |f|`.
- `MeasureTheory.subgradient_le_of_isWeakFracPLaplaceSol`, `MeasureTheory.not_ae_eq_zero_of_isWeakFracPLaplaceSol_const_one_ball`, `MeasureTheory.exists_not_ae_eq_zero_isWeakFracPLaplaceSol_ball`: Dirichlet energy minimality over `W_0^{s,p}(Ω)` and unit-ball non-vanishing witnesses for constant unit forcing `f = 1`.

**Literature-linked results**

- *theorem, close match* — Establishes variational existence, the weak comparison principle, almost-everywhere uniqueness, symmetric truncation Gagliardo energy bounds, and level-jump tail integrability for weak Dirichlet solutions of the fractional p-Laplacian. (14 declarations; Di Castro, Kuusi & Palatucci 2015; Iannizzotto, Mosconi & Squassina 2016; Dal Maso, Murat, Orsina & Prignet 1997)

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Leoni 2017](https://doi.org/10.1090/gsm/181), *A First Course in Sobolev Spaces*; [Di Castro, Kuusi & Palatucci 2015](https://doi.org/10.1016/j.anihpc.2015.04.003), *Local behavior of fractional p-minimizers*; [Iannizzotto, Mosconi & Squassina 2016](https://doi.org/10.4171/rmi/921), *Global Hölder regularity for the fractional p-Laplacian*; [Dal Maso, Murat, Orsina & Prignet 1997](https://doi.org/10.1016/s0764-4442(97)88893-3), *Definition and existence of renormalized solutions of elliptic equations with general measure data*


### Regional-Complement Fractional `p`-Laplacian Operator, Pairing, and Energy Monotonicity

`PaperLib.Analysis.FractionalPLaplacian.WeakOperator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalPLaplacian/WeakOperator.lean) · 49 public theorems · 4 definitions · 781 lines

Weak operator foundations for the regional-complement fractional `p`-Laplacian `(-Δ)_p^s` in `W_0^{s,p}(Ω)` (`1 < p < ∞`, `0 < s < 1`) on finite-dimensional real inner product spaces `E` equipped with Lebesgue volume `volume` (`n = Module.finrank ℝ E`), proved under standard Lean axioms.

**Main declarations**

- `MeasureTheory.nonlocalComplement`, `MeasureTheory.mem_nonlocalComplement`, `MeasureTheory.measurableSet_nonlocalComplement`, `MeasureTheory.setIntegral_nonlocalComplement_eq_integral`: nonlocal interaction domain `𝒞_Ω = (E × E) \ (Ωᶜ × Ωᶜ)` and whole-space integral reduction for `Ωᶜ`-vanishing pairs.
- `MeasureTheory.fracDiffQuot`, `MeasureTheory.fracPLaplaceIntegrand`, `MeasureTheory.fracPLaplaceIntegrand_eq_porosityPhi`, `MeasureTheory.fracPLaplaceIntegrand_eq_porosityPhi_fracDiffQuot`, `MeasureTheory.setIntegral_nonlocalComplement_fracPLaplaceIntegrand_eq_integral`: symmetric fractional `(s, p)` difference quotient and weak `(-Δ)_p^s` pairing kernel.
- `MeasureTheory.gagliardoEnergy_univ_eq_lintegral_fracDiffQuot`, `MeasureTheory.memLp_fracDiffQuot_iff`, `MeasureTheory.eLpNorm_fracDiffQuot_toReal`, `MeasureTheory.integrable_fracPLaplaceIntegrand`, `MeasureTheory.integral_abs_fracPLaplaceIntegrand_le`, `MeasureTheory.abs_setIntegral_fracPLaplaceIntegrand_le`, `MeasureTheory.integral_fracPLaplaceIntegrand_self`: `L^p(E × E)` Gagliardo seminorm identification and Hölder integrability/pairing bounds.
- `MeasureTheory.memWspZero_aemeasurable`, `MeasureTheory.memWspZero_congr_ae`, `MeasureTheory.IsWeakFracPLaplaceSol`, `MeasureTheory.isWeakFracPLaplaceSol_iff`, `MeasureTheory.IsWeakFracPLaplaceSol.integral_eq`, `MeasureTheory.IsWeakFracPLaplaceSol.congr_ae`, `MeasureTheory.isWeakFracPLaplaceSol_zero`, `MeasureTheory.IsWeakFracPLaplaceSol.neg`: weak Dirichlet solution predicate and invariance.
- `MeasureTheory.hasDerivAt_lp_norm_rpow_div`, `MeasureTheory.fracDiffQuot_rpow_div_add_fracPLaplaceIntegrand_sub_le`, `MeasureTheory.fracPLaplaceIntegrand_sub_posPart_nonneg`, `MeasureTheory.fracPLaplaceIntegrand_sub_posPart_eq_zero_iff`: Gateaux differentiability of the `L^p` energy, pointwise Young convexity, and strict two-point monotonicity on positive parts.

**Literature-linked results**

- *theorem, close match* — Proves whole-space integral reduction on the nonlocal interaction complement, Gagliardo seminorm Lp identification, Holder pairing bounds, convexity and subgradient inequalities, and positive-part monotonicity of the fractional p-Laplace integrand. (49 declarations; Di Nezza, Palatucci & Valdinoci 2011; Di Castro, Kuusi & Palatucci 2015; Iannizzotto, Mosconi & Squassina 2016)

**Sources**: [Leoni 2017](https://doi.org/10.1090/gsm/181), *A First Course in Sobolev Spaces*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Di Nezza, Palatucci & Valdinoci 2011](https://doi.org/10.1016/j.bulsci.2011.12.004), *Hitchhiker's guide to the fractional Sobolev spaces*; [Di Castro, Kuusi & Palatucci 2015](https://doi.org/10.1016/j.anihpc.2015.04.003), *Local behavior of fractional p-minimizers*; [Iannizzotto, Mosconi & Squassina 2016](https://doi.org/10.4171/rmi/921), *Global Hölder regularity for the fractional p-Laplacian*


### Translation Continuity, Smooth Multipliers, and Mollification in Fractional Sobolev Spaces

`PaperLib.Analysis.FractionalPLaplacian.WspMollification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalPLaplacian/WspMollification.lean) · 12 public theorems · 2 definitions · 790 lines

Whole-space fractional Sobolev calculus on finite-dimensional real inner product spaces `E` equipped with Lebesgue measure `volume`: Minkowski's triangle inequality for `TauCeti.wspNorm` (`1 ≤ p`), translation invariance and strong continuity of translations in `W^{s,p}(E)`, stability under multiplication by smooth compactly supported functions (`0 < s < 1`), membership of test functions `C_c^∞(E) ⊆ W^{s,p}(E)`, and smooth normalized bump-convolution mollification preserving compact support inside open domains and uniform `L^∞` bounds.

**Main declarations**

- `MeasureTheory.wspNorm_univ_add_le`, `MeasureTheory.wspNorm_univ_sub_le`: Minkowski's triangle inequality for `TauCeti.wspNorm` on `Set.univ` (`1 ≤ p`).
- `MeasureTheory.gagliardoEnergy_comp_sub_right`, `MeasureTheory.wspNorm_comp_sub_right`, `MeasureTheory.memWsp_comp_sub_right`, `MeasureTheory.tendsto_wspNorm_comp_sub_sub`: translation invariance and strong `W^{s,p}(E)` continuity of right translations `x ↦ u (x - h)`.
- `MeasureTheory.memWsp_mul_of_contDiff_hasCompactSupport`, `MeasureTheory.memWsp_univ_of_contDiff_hasCompactSupport`: `C_c^∞(E)` multiplier stability and inclusion `C_c^∞(E) ⊆ W^{s,p}(E)` for `1 ≤ p` and `0 < s < 1`.
- `MeasureTheory.memWsp_normed_convolution`, `MeasureTheory.tendsto_wspNorm_normed_convolution_sub`, `MeasureTheory.exists_shrinking_normed_convolution_tendsto_wspNorm`: normalized smooth bump convolution in `W^{s,p}(E)`, approximate-identity convergence as the outer radius tends to `0`, and shrinking mollification of compactly supported `W^{s,p}(E)` functions inside an open domain.
- `MeasureTheory.exists_ne_zero_shrinking_normed_convolution_tendsto_wspNorm`: concrete non-vacuity witness on the Euclidean unit ball `Metric.ball (0 : E) 1`.

**Literature-linked results**

- *theorem, close match* — Proves Minkowski's triangle inequality, translation invariance and strong continuity of translations, stability under compactly supported smooth multipliers, and norm convergence of shrinking smooth bump convolutions in fractional Sobolev spaces. (12 declarations; Di Nezza, Palatucci & Valdinoci 2011; Fiscella, Servadei & Valdinoci 2015)

**Sources**: [Leoni 2017](https://doi.org/10.1090/gsm/181), *A First Course in Sobolev Spaces*; [Maz'ya 2011](https://doi.org/10.1007/978-3-642-15564-2), *Sobolev Spaces*; [Di Nezza, Palatucci & Valdinoci 2011](https://doi.org/10.1016/j.bulsci.2011.12.004), *Hitchhiker's guide to the fractional Sobolev spaces*; [Fiscella, Servadei & Valdinoci 2015](https://doi.org/10.5186/aasfm.2015.4009), *Density properties for fractional Sobolev spaces*


