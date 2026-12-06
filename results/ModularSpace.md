# Modular Space

Area `PaperLib.Analysis.ModularSpace` of DeepMind's PaperLib: 8 modules, 421 public theorems, 48 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 96 | Nakano–Musielak Modulars and Modular Vector Spaces |
| `FNorm` | 72 | F-Norms and β-Homogeneous Complex Banach Spaces |
| `FixedPoint` | 43 | Modular Quasi-Contractions, Khamsi's Fixed-Point Theorem, and Weighted Function-Space Modulars |
| `Instances` | 54 | Canonical Function Modular Instances and Separation Witnesses |
| `LuxemburgNorm` | 43 | Luxemburg Norm and Homogeneous Luxemburg F-Gauges on Modular Vector Spaces |
| `LuxemburgSpace` | 68 | Luxemburg Normed and Homogeneous F-Spaces on Modular Vector Spaces |
| `Sharpness` | 25 | $\Delta_2$ Convergence Consequences and Fatou Sharpness for Modular Quasi-Contractions |
| `UniformConvex` | 20 | Uniform Convexity of Type `(UUC1)` and Dehaish–Kozlowski's Lemma |

### Nakano–Musielak Modulars and Modular Vector Spaces

`PaperLib.Analysis.ModularSpace.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ModularSpace/Basic.lean) · 96 public theorems · 14 definitions · 1,007 lines

This module develops the foundational theory of Nakano–Musielak function modulars `ρ : Y → ℝ≥0∞` on vector spaces `Y` over `RCLike` scalar fields `𝕜` (`ℝ` or `ℂ`), together with convex modulars, finite real-valued constructors, the generated modular vector space `Y_ρ`, modular convergence, modular Cauchy sequences and completeness, the Fatou property, and the `Δ_k` / `Δ_2` growth conditions.

**Main declarations**

- `FunctionModular`: extended-nonnegative-real functional `ρ : Y → ℝ≥0∞` satisfying modular definiteness, balanced unit-sphere invariance, and pseudoconvexity on convex combinations.
- `FunctionModular.IsConvex`: mixin `Prop` class for convex modulars satisfying `ρ (a • u + b • v) ≤ a * ρ u + b * ρ v` when `a, b ≥ 0` and `a + b = 1`.
- `FunctionModular.ofRealFun`, `FunctionModular.isConvex_ofRealFun`: constructor lifting a finite nonnegative real-valued modular `ρ₀ : Y → ℝ` via `ENNReal.ofReal`.
- `FunctionModular.mono_smul`, `FunctionModular.smul_add_le_of_add_le_one`, `FunctionModular.smul_add_le_convex_of_add_le_one`, `FunctionModular.map_smul_le_of_norm_le_one`, `FunctionModular.map_sum_smul_le`: radial monotonicity, subconvex bounds, balanced scalar contraction, and finite Jensen inequality.
- `FunctionModular.space`, `FunctionModular.restrictSpace`, `FunctionModular.mem_space_iff_real`: the modular vector space `Y_ρ = {u : Y | ρ (c • u) → 0 as c → 0}` as a `𝕜`-submodule of `Y` and the restricted modular on `Y_ρ`.
- `FunctionModular.Tendsto`, `FunctionModular.tendsto_add_const_iff`, `FunctionModular.IsCauchySeq`, `FunctionModular.IsComplete`, `FunctionModular.IsCompleteSpace`: modular convergence, Cauchy sequences, and completeness.
- `FunctionModular.HasFatouProperty`, `FunctionModular.HasGlobalFatou`: sequential lower semicontinuity under modular convergence on `Y_ρ` and on `Y`.
- `FunctionModular.HasDeltaK`, `FunctionModular.HasDelta2`, `FunctionModular.hasDelta2_pow_two_smul_le`, `FunctionModular.hasDeltaK_le`, `FunctionModular.hasDeltaK_le_of_nontrivial`, `FunctionModular.hasDelta2_two_le`, `FunctionModular.hasDelta2_two_le_of_nontrivial`, `FunctionModular.eq_zero_of_hasDeltaK_lt`: the `Δ_k` and `Δ_2` conditions, iterated dyadic growth bounds, and the convex sharpness bound `k ≤ τ`.
- `FunctionModular.normModular`: canonical convex modular `u ↦ ENNReal.ofReal ‖u‖` on any normed `𝕜`-space.

**Sources**: [Musielak 1983](https://doi.org/10.1007/bfb0072210), *Orlicz Spaces and Modular Spaces*; [Khamsi & Kozlowski 2015](https://doi.org/10.1007/978-3-319-14051-3), *Fixed Point Theory in Modular Function Spaces*; [Nakano 1968](https://doi.org/10.4064/sm-31-5-439-449), *Generalized modular spaces*; [Khamsi, Kozlowski & Reich 1990](https://doi.org/10.1016/0362-546x(90)90111-s), *Fixed point theory in modular function spaces*


### F-Norms and β-Homogeneous Complex Banach Spaces

`PaperLib.Analysis.ModularSpace.FNorm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ModularSpace/FNorm.lean) · 72 public theorems · 9 definitions · 770 lines

This module defines $F$-norms and $\beta$-homogeneous $F$-norms directly on canonical Mathlib vector spaces (`[NormedAddCommGroup Y] [Module 𝕜 Y]`), proves their structural and sequential continuity properties, connects them to Mathlib `NormedSpace`s (`β = 1`), and constructs the canonical $\beta$-power Banach carrier `BetaPowerSpace Y β` (`0 < β ≤ 1`) alongside concrete non-normable `β = 1 / 2` witnesses under standard Lean axioms.

**Main declarations**

- `ModularSpace.IsFNorm`, `ModularSpace.isFNorm_def`, `ModularSpace.isFNorm_iff`: predicate characterizing an $F$-norm on `[NormedAddCommGroup Y] [Module 𝕜 Y]`, accessors, `tendsto_const_smul`, `tendsto_smul_const`, `tendsto_of_tendsto_const_smul`, `IsFNorm.of_normedSpace`, and `not_isFNorm_discreteNormedComplex`.
- `ModularSpace.IsBetaHomogeneousFNorm`, `ModularSpace.isBetaHomogeneousFNorm_def`, `ModularSpace.isBetaHomogeneousFNorm_iff`: predicate `0 < β ∧ ∀ α u, ‖α • u‖ = ‖α‖ ^ β * ‖u‖`, accessors `.pos` and `.norm_smul`, `.le_one`, `.isFNorm`, `.smul_two`, `.smul_two_pow`, `.smul_inv_four`, `.smul_inv_four_pow`, `.of_normedSpace`, `not_isBetaHomogeneousFNorm_of_nonpos`, and `not_isBetaHomogeneousFNorm_of_gt_one`.
- `ModularSpace.IsConcaveExponent`, `ModularSpace.isConcaveExponent_iff`: typeclass certifying `0 < β` and `β ≤ 1` for concave power and Luxemburg gauges, with canonical instances at `1`, `1 / 2`, and `2⁻¹`.
- `ModularSpace.BetaPowerSpace`: wrapper carrier equipping `Y` with `‖x‖ = ‖x.val‖ ^ β` and `dist x y = ‖x.val - y.val‖ ^ β` for `[IsConcaveExponent β]`, bundled `valEquiv`, `valAddEquiv`, `valLinearEquiv`, `valHomeomorph`, `NormedAddCommGroup`, `CompleteSpace`, `isBetaHomogeneousFNorm_betaPowerSpace`, `not_normedSpace_betaPowerSpace`, and concrete `β = 1 / 2` witnesses on `ℂ` and `Fin 2 → ℂ`.

**Sources**: [Kalton, Peck & Roberts 1984](https://doi.org/10.1017/cbo9780511662447), *An F-space Sampler*; [Musielak 1983](https://doi.org/10.1007/bfb0072210), *Orlicz Spaces and Modular Spaces*; [Nakano 1968](https://doi.org/10.4064/sm-31-5-439-449), *Generalized modular spaces*; [Khamsi, Kozlowski & Reich 1990](https://doi.org/10.1016/0362-546x(90)90111-s), *Fixed point theory in modular function spaces*


### Modular Quasi-Contractions, Khamsi's Fixed-Point Theorem, and Weighted Function-Space Modulars

`PaperLib.Analysis.ModularSpace.FixedPoint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ModularSpace/FixedPoint.lean) · 43 public theorems · 6 definitions · 973 lines

This module develops fixed-point theory for nonlinear self-maps in Nakano–Musielak modular spaces without convexity or the `Δ_2` doubling condition, together with Sadeghi's Luxemburg-type weighted function-space modular lifting modular structure to spaces of maps `X → ρ.space`.

**Main declarations**

- `FunctionModular.orbitDiam`, `FunctionModular.tailOrbitDiam`, `FunctionModular.le_orbitDiam`, `FunctionModular.tailOrbitDiam_zero`, `FunctionModular.tailOrbitDiam_antitone`: modular orbit diameter and tail orbit diameters of Picard iterates in `ℝ≥0∞`.
- `FunctionModular.IsQuasiContractionOn`, `FunctionModular.IsStrictContractionOn`, `FunctionModular.IsStrictContractionOn.isQuasiContractionOn`: modular Ćirić-type quasi-contractions and strict contractions on subsets `C ⊆ Y`.
- `FunctionModular.tailOrbitDiam_succ_le`, `FunctionModular.tailOrbitDiam_le_pow_mul_orbitDiam`, `FunctionModular.isCauchySeq_iterate_of_isQuasiContractionOn`: geometric contraction of tail orbit diameters and the modular Cauchy property of Picard iterates.
- `FunctionModular.exists_tendsto_of_isQuasiContractionOn`, `FunctionModular.iterate_sub_tendsto_le_of_isQuasiContractionOn`, `FunctionModular.isFixedPt_of_tendsto_isQuasiContractionOn`, `FunctionModular.eq_of_isFixedPt_isQuasiContractionOn`, `FunctionModular.khamsi_quasiContraction_fixedPoint`, `FunctionModular.khamsi_quasiContraction_fixedPoint_of_hasGlobalFatou`, `FunctionModular.khamsi_quasiContraction_fixedPoint_restrictSpace`, `FunctionModular.khamsi_quasiContraction_fixedPoint_subtype`: Khamsi's modular quasi-contraction fixed-point theorem on `ρ.space`, under `HasGlobalFatou`, on `ρ.restrictSpace`, and for subtype self-maps `T : C → C`.
- `FunctionModular.strictContraction_fixedPoint`, `FunctionModular.strictContraction_fixedPoint_of_hasGlobalFatou`, `FunctionModular.strictContraction_fixedPoint_restrictSpace`: modular strict contraction fixed-point theorem bypassing auxiliary finiteness assumptions at the limit.
- `FunctionModular.mem_space_of_tendsto`: sequential `ρ`-closedness of `ρ.space` for arbitrary function modulars (without convexity).
- `FunctionModular.weightedFunModular`, `FunctionModular.weightedFunModular_le_ofReal_iff`, `FunctionModular.map_le_weightedFunModular_mul`, `FunctionModular.instIsConvexWeightedFunModular`, `FunctionModular.hasGlobalFatou_weightedFunModular`, `FunctionModular.hasFatouProperty_weightedFunModular`, `FunctionModular.isComplete_univ_weightedFunModular`, `FunctionModular.isCompleteSpace_weightedFunModular`: Sadeghi's Luxemburg-type weighted function-space modular on `X → ρ.space` and preservation of convexity, the Fatou property, and completeness.

**Sources**: [Khamsi & Kozlowski 2015](https://doi.org/10.1007/978-3-319-14051-3), *Fixed Point Theory in Modular Function Spaces*; [Musielak 1983](https://doi.org/10.1007/bfb0072210), *Orlicz Spaces and Modular Spaces*; [Khamsi 2008](https://doi.org/10.1155/2008/916187), *Quasicontraction Mappings in Modular Spaces without Delta2-Condition*; [Khamsi, Kozlowski & Reich 1990](https://doi.org/10.1016/0362-546x(90)90111-s), *Fixed point theory in modular function spaces*


### Canonical Function Modular Instances and Separation Witnesses

`PaperLib.Analysis.ModularSpace.Instances` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ModularSpace/Instances.lean) · 54 public theorems · 5 definitions · 986 lines

This module constructs four canonical Nakano–Musielak function modulars separating homogeneity, global versus small-scale doubling (`Δ_k` / `Δ_2`), and the Fatou property:

1. **Power-of-norm modulars (`powerNormModular`)**: `u ↦ ENNReal.ofReal (‖u‖ ^ p)` on a normed `𝕜`-space `E` for `1 ≤ p`, which is convex, satisfies global Fatou and `HasDelta2 (2 ^ p)`, coincides topologically and Cauchy-wise with the norm of `E` (`IsCompleteSpace ↔ CompleteSpace E`), and fails positive `1`-homogeneity whenever `1 < p` and `Nontrivial E`.
2. **Exponential Orlicz sequence modular (`expOrliczSeqModular`)**: `u ↦ ∑' n : ℕ, ENNReal.ofReal (Real.exp |u n| - 1)` on `ℕ → ℝ`, which is convex, satisfies global Fatou and completeness (`IsCompleteSpace`), has modular space `ℓ¹(ℕ)` (`u ∈ space ↔ Summable (fun n ↦ |u n|)`), and fails global `Δ_2`.
3. **Nakano variable-exponent sequence modular (`nakanoVarSeqModular`)**: `u ↦ ∑' n : ℕ, ENNReal.ofReal (|u n| ^ (n + 1))` on `ℕ → ℝ`, which is convex, satisfies global Fatou and completeness (`IsCompleteSpace`), strictly separates `C_ρ` from `space`, fails `Δ_k` for every `1 < k`, and exhibits a sequence `Pi.single k (3 / 4 : ℝ)` converging to `0` whose double fails to converge to `0`.
4. **Piecewise real jump modular (`jumpModular`)**: `u ↦ ENNReal.ofReal (if |u| < 1 then |u| else 2 * |u|)` on `ℝ`, which has `space = ⊤`, coincides with Euclidean convergence and completeness, satisfies optimal `HasDelta2 4`, is non-convex, and fails the Fatou property.

**Main declarations**

- `FunctionModular.powerNormModular`: power-of-norm modular `‖u‖ ^ p` (`1 ≤ p`), with convexity, `space_powerNormModular`, `tendsto_powerNormModular_iff`, `isCauchySeq_powerNormModular_iff`, `isCompleteSpace_powerNormModular_iff`, `tendsto_apply_of_tendsto_powerNormModular`, `hasGlobalFatou_powerNormModular`, `hasDelta2_powerNormModular`, `two_mul_powerNormModular_lt_powerNormModular_two_smul`, and `not_posHomogeneous_powerNormModular`.
- `FunctionModular.expOrliczSeqModular`: exponential Orlicz sequence modular on `ℕ → ℝ`, with convexity, `hasGlobalFatou_expOrliczSeqModular`, `mem_space_expOrliczSeqModular_iff`, `isCompleteSpace_expOrliczSeqModular`, and `not_hasDelta2_expOrliczSeqModular`.
- `FunctionModular.nakanoVarSeqModular`: Nakano variable-exponent sequence modular on `ℕ → ℝ`, with convexity, `hasGlobalFatou_nakanoVarSeqModular`, `isCompleteSpace_nakanoVarSeqModular`, `not_hasDeltaK_nakanoVarSeqModular`, `not_hasDelta2_nakanoVarSeqModular`, and convergence without doubling on `Pi.single k (3 / 4 : ℝ)`.
- `FunctionModular.jumpModular`: jump-discontinuous modular on `ℝ`, with `space_jumpModular`, `tendsto_jumpModular_iff`, `isCompleteSpace_jumpModular`, `hasDelta2_jumpModular`, `not_isConvex_jumpModular`, and `not_hasFatouProperty_jumpModular`.

**Sources**: [Musielak 1983](https://doi.org/10.1007/bfb0072210), *Orlicz Spaces and Modular Spaces*; [Diening, Harjulehto, Hästö & Ruzicka 2011](https://doi.org/10.1007/978-3-642-18363-8), *Lebesgue and Sobolev Spaces with Variable Exponents*; [Nakano 1968](https://doi.org/10.4064/sm-31-5-439-449), *Generalized modular spaces*; [Khamsi 2008](https://doi.org/10.1155/2008/916187), *Quasicontraction Mappings in Modular Spaces without Delta2-Condition*


### Luxemburg Norm and Homogeneous Luxemburg F-Gauges on Modular Vector Spaces

`PaperLib.Analysis.ModularSpace.LuxemburgNorm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ModularSpace/LuxemburgNorm.lean) · 43 public theorems · 2 definitions · 730 lines

Flags: 2 formalization caveats

This module develops the Luxemburg gauge norm `FunctionModular.luxemburgNorm` and the `k`-homogeneous Luxemburg `F`-gauge `FunctionModular.luxemburgFGauge` natively on extended-real Nakano–Musielak function modulars `ρ : FunctionModular 𝕜 Y` over `RCLike` scalar fields `𝕜`.

**Main declarations**

- `FunctionModular.luxemburgNorm`, `FunctionModular.exists_pos_inv_smul_le_one`, `FunctionModular.luxemburgNorm_smul`, `FunctionModular.modular_le_luxemburgNorm_of_lt_one`, `FunctionModular.luxemburgNorm_eq_zero_iff`, `FunctionModular.luxemburgNorm_add_le`.
- `FunctionModular.HasFatouProperty.luxemburgNorm_le_iff`, `FunctionModular.continuous_smul_of_ne_top`, `FunctionModular.luxemburgNorm_le_iff_of_ne_top`.
- `FunctionModular.luxemburgFGauge`, `FunctionModular.luxemburgFGauge_eq_luxemburgNorm_rpow`, `FunctionModular.luxemburgFGauge_smul`, `FunctionModular.luxemburgFGauge_eq_zero_iff`, `FunctionModular.luxemburgFGauge_add_le`.
- `FunctionModular.luxemburgNorm_normModular`, `FunctionModular.luxemburgNorm_powerNormModular`, `FunctionModular.luxemburgNorm_expOrliczSeqModular_single`, `FunctionModular.luxemburgNorm_nakanoVarSeqModular_single`, `FunctionModular.luxemburgNorm_nakanoVarSeqModular_const_one`, `FunctionModular.not_subadditive_luxemburgFGauge_two`, `FunctionModular.luxemburgFGauge_normModular_zero_zero`, `FunctionModular.luxemburgFGauge_normModular_neg_one_one`.

**Sources**: [Musielak 1983](https://doi.org/10.1007/bfb0072210), *Orlicz Spaces and Modular Spaces*; [Diening, Harjulehto, Hästö & Ruzicka 2011](https://doi.org/10.1007/978-3-642-18363-8), *Lebesgue and Sobolev Spaces with Variable Exponents*; [Nakano 1968](https://doi.org/10.4064/sm-31-5-439-449), *Generalized modular spaces*; [Khamsi, Kozlowski & Reich 1990](https://doi.org/10.1016/0362-546x(90)90111-s), *Fixed point theory in modular function spaces*


### Luxemburg Normed and Homogeneous F-Spaces on Modular Vector Spaces

`PaperLib.Analysis.ModularSpace.LuxemburgSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ModularSpace/LuxemburgSpace.lean) · 68 public theorems · 7 definitions · 711 lines

This module constructs the Luxemburg space carrier `FunctionModular.LuxemburgSpace ρ k` equipping the modular vector space `ρ.space` of an extended-real Nakano–Musielak function modular `ρ : FunctionModular 𝕜 Y` with the `k`-homogeneous Luxemburg `F`-gauge `‖x‖ = ρ.luxemburgFGauge k x.val`.

**Main declarations**

- `FunctionModular.LuxemburgSpace`: bundled carrier on `ρ.space` with `val`, `mem_space`, `ofMem`, `subEquiv`, `subAddEquiv`, `subLinearEquiv`, `topLinearEquiv`, `AddCommGroup`, `Module 𝕜`, and `Norm` (`‖x‖ = ρ.luxemburgFGauge k x.val`).
- `FunctionModular.LuxemburgSpace.instNormedAddCommGroup`, `FunctionModular.LuxemburgSpace.instNormedSpaceOne`: `NormedAddCommGroup` structure for convex `ρ` and `0 < k ≤ 1`, and `NormedSpace 𝕜` structure at `k = 1`.
- `FunctionModular.isBetaHomogeneousFNorm_luxemburgSpace`, `FunctionModular.isFNorm_luxemburgSpace`, `FunctionModular.not_normedSpace_luxemburgSpace`: `k`-homogeneous `F`-norm structure for `0 < k ≤ 1` and non-normability for `0 < k < 1`.
- `FunctionModular.tendsto_luxemburgSpace_iff`, `FunctionModular.cauchySeq_luxemburgSpace_iff`, `FunctionModular.HasDelta2.tendsto_luxemburgSpace_iff`, `FunctionModular.HasDelta2.cauchySeq_luxemburgSpace_iff`, `FunctionModular.completeSpace_luxemburgSpace`: ray-scaling characterizations, `Δ_2` equivalence, and unconditional metric completeness from `ρ.IsCompleteSpace`.
- `FunctionModular.completeSpace_luxemburgSpace_expOrlicz`, `FunctionModular.completeSpace_luxemburgSpace_nakanoVar`, `FunctionModular.nontrivial_luxemburgSpace_expOrlicz`, `FunctionModular.nontrivial_luxemburgSpace_nakanoVar`, `FunctionModular.not_normedSpace_luxemburgSpace_expOrlicz_half`, `FunctionModular.not_normedSpace_luxemburgSpace_nakanoVar_half`, `FunctionModular.not_tendsto_luxemburgSpace_single_three_fourths_nakanoVar`.

**Sources**: [Musielak 1983](https://doi.org/10.1007/bfb0072210), *Orlicz Spaces and Modular Spaces*; [Kalton, Peck & Roberts 1984](https://doi.org/10.1017/cbo9780511662447), *An F-space Sampler*; [Nakano 1968](https://doi.org/10.4064/sm-31-5-439-449), *Generalized modular spaces*; [Khamsi, Kozlowski & Reich 1990](https://doi.org/10.1016/0362-546x(90)90111-s), *Fixed point theory in modular function spaces*


### $\Delta_2$ Convergence Consequences and Fatou Sharpness for Modular Quasi-Contractions

`PaperLib.Analysis.ModularSpace.Sharpness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ModularSpace/Sharpness.lean) · 25 public theorems · 2 definitions · 440 lines

This module establishes the topological consequences of the $\Delta_2$ doubling condition on a Nakano–Musielak modular space `ρ.space` (finiteness of `ρ` on `ρ.space`, continuity of addition and arbitrary scalar multiplication under `ρ`-convergence, and the `ρ`-Cauchy property of `ρ`-convergent sequences) together with Khamsi's dyadic counterexample on `jumpModular` proving that the Fatou hypothesis in Khamsi's modular quasi-contraction fixed-point theorem cannot be omitted even when `ρ` is everywhere finite, complete, and satisfies `HasDelta2`.

**Main declarations**

- `FunctionModular.HasDelta2.ne_top_of_mem_space`, `FunctionModular.HasDelta2.mem_space_iff_ne_top`, `FunctionModular.HasDelta2.tendsto_add`, `FunctionModular.HasDelta2.tendsto_smul`, `FunctionModular.HasDelta2.isCauchySeq_of_tendsto`: finiteness on `ρ.space`, algebraic stability of `ρ`-limits, and the `ρ`-Cauchy property of `ρ`-convergent sequences under `HasDelta2`.
- `FunctionModular.khamsiCounterexampleSet`, `FunctionModular.khamsiCounterexampleMap`: the compact dyadic subset `{0} ∪ {(1 / 2) ^ n | n : ℕ} ⊆ ℝ` and fixed-point-free map sending `0` to `1` and `x ≠ 0` to `x / 2`.
- `FunctionModular.zero_mem_khamsiCounterexampleSet`, `FunctionModular.one_mem_khamsiCounterexampleSet`, `FunctionModular.khamsiCounterexampleSet_subset_space`, `FunctionModular.mapsTo_khamsiCounterexampleMap`, `FunctionModular.iterate_khamsiCounterexampleMap_one`, `FunctionModular.khamsiCounterexampleMap_ne_self`: invariance, Picard iterates `T^[n] 1 = 2⁻ⁿ`, and absence of fixed points on `khamsiCounterexampleSet`.
- `FunctionModular.isComplete_khamsiCounterexampleSet`, `FunctionModular.isQuasiContractionOn_khamsiCounterexampleMap`, `FunctionModular.orbitDiam_khamsiCounterexampleMap_one`, `FunctionModular.orbitDiam_khamsiCounterexampleMap_one_lt_top`, `FunctionModular.tendsto_iterate_khamsiCounterexampleMap_one`: `jumpModular`-completeness, the `(1 / 2)`-quasi-contraction bound, exact orbit diameter `1 < ⊤`, and `jumpModular`-convergence of `T^[n] 1` to `0`.
- `FunctionModular.khamsiCounterexample_sharpness`, `FunctionModular.exists_quasiContraction_not_fixedPt_without_fatou`: combined sharpness theorems showing that all non-Fatou hypotheses of `khamsi_quasiContraction_fixedPoint` hold on `jumpModular` while the Picard limit `0` is not a fixed point and `T` is fixed-point free on `C`.

**Sources**: [Khamsi & Kozlowski 2015](https://doi.org/10.1007/978-3-319-14051-3), *Fixed Point Theory in Modular Function Spaces*; [Musielak 1983](https://doi.org/10.1007/bfb0072210), *Orlicz Spaces and Modular Spaces*; [Khamsi 2008](https://doi.org/10.1155/2008/916187), *Quasicontraction Mappings in Modular Spaces without Delta2-Condition*; [Khamsi, Kozlowski & Reich 1990](https://doi.org/10.1016/0362-546x(90)90111-s), *Fixed point theory in modular function spaces*


### Uniform Convexity of Type `(UUC1)` and Dehaish–Kozlowski's Lemma

`PaperLib.Analysis.ModularSpace.UniformConvex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ModularSpace/UniformConvex.lean) · 20 public theorems · 3 definitions · 719 lines

This module defines the Dehaish–Kozlowski / Khamsi–Kozlowski modular uniform convexity property `(UUC1)` (`FunctionModular.IsUUC1`) and its strong scale-uniform variant (`FunctionModular.IsUUC1Strong`), defines the canonical Lebesgue–Bochner `Lᵖ(μ)` modular `FunctionModular.lpModular`, proves `(UUC1Strong)` for `powerNormModular` on uniformly convex normed spaces, `normModular ℝ ℝ` on `(ℝ, |·|)`, and `lpModular` (`1 < p < ∞`), exhibits the failure of `(UUC1)` on `L¹([0, 1])`, proves Dehaish–Kozlowski's convergence lemma (`FunctionModular.IsUUC1.tendsto_sub_zero_of_limsup_le`) together with `EReal` and guarded real `toReal` variants, and proves sharpness when the limit hypothesis is weakened to `limsup`.

**Main declarations**

- `FunctionModular.IsUUC1`, `FunctionModular.IsUUC1Strong`, `FunctionModular.IsUUC1Strong.toIsUUC1`: uniform convexity properties `(UUC1)` and strong `(UUC1)` for function modulars.
- `FunctionModular.lpModular`, `FunctionModular.lpModular_def`, `FunctionModular.lpModular_apply`, `FunctionModular.lpModular_apply_eq_integral`, `FunctionModular.instIsConvexLpModular`: the convex `Lᵖ(μ)` modular `f ↦ ENNReal.ofReal (‖f‖ ^ p.toReal)` on `MeasureTheory.Lp E p μ`.
- `FunctionModular.isUUC1Strong_powerNormModular`, `FunctionModular.isUUC1_powerNormModular`: power modulars `x ↦ ‖x‖ ^ p` (`1 < p`) on uniformly convex real normed spaces satisfy `(UUC1Strong)` and `(UUC1)`.
- `FunctionModular.isUUC1Strong_normModular_real`, `FunctionModular.isUUC1_normModular_real`: `(ℝ, |·|)` satisfies `(UUC1Strong)` and `(UUC1)`.
- `FunctionModular.isUUC1Strong_lpModular`, `FunctionModular.isUUC1_lpModular`: `Lᵖ(μ)` modulars (`1 < p < ∞`) with values in a uniformly convex normed space satisfy `(UUC1Strong)` and `(UUC1)`.
- `FunctionModular.not_isUUC1_lpModular_one_Icc`: negative witness showing `L¹([0, 1])` fails `(UUC1)`.
- `FunctionModular.IsUUC1.tendsto_sub_zero_of_limsup_le`, `FunctionModular.IsUUC1.tendsto_sub_zero_of_limsup_ereal_le`, `FunctionModular.IsUUC1.tendsto_sub_zero_of_limsup_toReal_le`: Dehaish–Kozlowski's convergence lemma in `ℝ≥0∞`, `EReal`, and guarded finite `ℝ` forms.
- `FunctionModular.tendsto_lpModular_sub_zero_of_limsup_le`, `FunctionModular.not_tendsto_sub_zero_of_limsup_eq_lpModular_two_Icc`: `Lᵖ(μ)` specialization and sharpness counterexample on `L²([0, 1])`.

**Sources**: [Khamsi & Kozlowski 2015](https://doi.org/10.1007/978-3-319-14051-3), *Fixed Point Theory in Modular Function Spaces*; [Diening, Harjulehto, Hästö & Ruzicka 2011](https://doi.org/10.1007/978-3-642-18363-8), *Lebesgue and Sobolev Spaces with Variable Exponents*; [Dehaish & Kozlowski 2012](https://doi.org/10.1186/1687-1812-2012-118), *Fixed point iteration processes for asymptotic pointwise nonexpansive mapping in modular function spaces*; [Kozlowski 2010](https://doi.org/10.1016/j.jmaa.2010.10.026), *Fixed point iteration processes for asymptotic pointwise nonexpansive mappings in Banach spaces*


