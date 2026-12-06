# Strong Maximal

Area `PaperLib.Analysis.StrongMaximal` of DeepMind's PaperLib: 9 modules, 291 public theorems, 37 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BlockTransfer` | 32 | Coordinate-Block Splitting and Recursive Coordinate-Pair Domination |
| `Centered` | 23 | Centered Strong Maximal Operator on `ℝ^d` |
| `DyadicGrid` | 109 | General Dyadic Grids, Axis-Parallel Rectangles, and Strong Maximal Operators |
| `Marcinkiewicz` | 10 | Quantitative Marcinkiewicz Interpolation from Weak Type `(r, r)` to `L^∞` |
| `Multilinear` | 18 | Multilinear Strong Maximal Operator |
| `SliceReverseHolder` | 11 | Coordinate-Block Slice Inheritance, Biparameter Reverse Hölder, and Left-Openness |
| `SliceTransfer` | 13 | Fubini Slice Lifting and Three-Lattice Transfer for Strong Maximal Operators |
| `StrongWeight` | 43 | Strong Muckenhoupt $A_p(\mathcal{R})$ Weights, Slice Reverse Hölder, and Block Iteration |
| `WeakOrlicz` | 32 | Jessen–Marcinkiewicz–Zygmund Weak-$L(\log^+ L)^{d-1}$ Inequality for the Strong Maximal Operator |

### Coordinate-Block Splitting and Recursive Coordinate-Pair Domination

`PaperLib.Analysis.StrongMaximal.BlockTransfer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/StrongMaximal/BlockTransfer.lean) · 32 public theorems · 4 definitions · 952 lines

This module develops the product coordinate splitting, coordinate-block dyadic maximal operators, and recursive two-dimensional coordinate-pair domination for the dyadic strong maximal operator on `Fin d → ℝ`:

1. **Product coordinate splitting (`piFinTwoProdEquiv`)**: measure-preserving measurable equivalence `(Fin (d + 2) → ℝ) ≃ᵐ (Fin 2 → ℝ) × (Fin d → ℝ)` splitting off the leading two coordinates, together with Tonelli factorization of dyadic rectangle averages (`setLAverage_dyadicRect_split_two`).
2. **Coordinate-block dyadic maximal operators (`dyadicCoordMaximal1D`, `dyadicCoordPairMaximal`)**: maximal operators acting along a single coordinate `i : Fin d` or a coordinate pair `(i, j) : Fin d × Fin d` while holding remaining coordinates fixed, with Borel measurability, monotonicity, `L^∞` non-expansiveness, subadditivity, and slice identities.
3. **Recursive coordinate-pair domination (`iteratedPairDyadicMaximal`, `dyadicStrongMaximal_le_iteratedPairDyadicMaximal`)**: recursive composition of two-dimensional dyadic strong maximal operators over consecutive coordinate pairs dominating `dyadicStrongMaximal` pointwise in every dimension `d : ℕ`.

**Main declarations**

- `MeasureTheory.piFinTwoProdEquiv`, `MeasureTheory.volume_preserving_piFinTwoProdEquiv`, `MeasureTheory.setLAverage_dyadicRect_split_two`.
- `MeasureTheory.dyadicCoordMaximal1D`, `MeasureTheory.dyadicCoordPairMaximal`, `MeasureTheory.measurable_dyadicCoordMaximal1D`, `MeasureTheory.measurable_dyadicCoordPairMaximal`.
- `MeasureTheory.iteratedPairDyadicMaximal`, `MeasureTheory.dyadicStrongMaximal_le_iteratedPairDyadicMaximal`.

**Literature-linked results**

- *theorem, close match* — Proves recursive pointwise domination of d-dimensional dyadic strong maximal operators by iterated 2D strong maximal operators. (32 declarations; Córdoba & Fefferman 1975; Fefferman 1987; Fefferman & Stein 1971)

**Sources**: [de Guzmán 1975](https://doi.org/10.1007/bfb0081986), *Differentiation of Integrals in Rn*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Córdoba & Fefferman 1975](https://doi.org/10.2307/1970976), *A Geometric Proof of the Strong Maximal Theorem*; [Fefferman 1987](https://doi.org/10.2307/1971346), *Harmonic Analysis on Product Spaces*; [Fefferman & Stein 1971](https://doi.org/10.2307/2373450), *Some Maximal Inequalities*


### Centered Strong Maximal Operator on `ℝ^d`

`PaperLib.Analysis.StrongMaximal.Centered` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/StrongMaximal/Centered.lean) · 23 public theorems · 1 definitions · 388 lines

This module defines the centered strong maximal operator `MeasureTheory.centeredStrongMaximal` on `Fin d → ℝ` (`ℝ^d`) and establishes its canonical API:

1. **Definition and box averages**: `centeredStrongMaximal` takes the supremum of integral averages of `‖f‖ₑ` over centered open coordinate boxes `∏ᵢ (xᵢ - rᵢ, xᵢ + rᵢ)` with `rᵢ > 0`, and coincides with the supremum over centered closed boxes `∏ᵢ [xᵢ - rᵢ, xᵢ + rᵢ]`.
2. **Lower semicontinuity and Borel measurability**: `lowerSemicontinuous_centeredStrongMaximal` and unconditional Borel measurability `measurable_centeredStrongMaximal` for every `f`.
3. **Order, `L^∞`, scaling, and sublinearity properties**: almost-everywhere monotonicity and congruence, `L^∞` non-expansiveness, evaluation on constants, homogeneity, and subadditivity.
4. **Comparison with `strongMaximal` and unit-box benchmark**: pointwise equivalence `centeredStrongMaximal f x ≤ strongMaximal f x ≤ 2 ^ d * centeredStrongMaximal f x` and exact evaluation on `1_{(-1, 1)^d}` at the origin.

**Main declarations**

- `MeasureTheory.centeredStrongMaximal`, `MeasureTheory.centeredStrongMaximal_def`.
- `MeasureTheory.setLAverage_centeredOpenBox_le_centeredStrongMaximal`, `MeasureTheory.setLAverage_centeredClosedBox_eq_openBox`, `MeasureTheory.setLAverage_centeredClosedBox_le_centeredStrongMaximal`, `MeasureTheory.centeredStrongMaximal_eq_iSup_closedBox`.
- `MeasureTheory.centeredStrongMaximal_le`, `MeasureTheory.lt_centeredStrongMaximal_iff`.
- `MeasureTheory.lowerSemicontinuous_centeredStrongMaximal`, `MeasureTheory.measurable_centeredStrongMaximal`.
- `MeasureTheory.centeredStrongMaximal_mono_ae`, `MeasureTheory.centeredStrongMaximal_congr_ae`, `MeasureTheory.centeredStrongMaximal_enorm`, `MeasureTheory.centeredStrongMaximal_le_eLpNormEssSup`, `MeasureTheory.centeredStrongMaximal_le_of_forall_le`, `MeasureTheory.centeredStrongMaximal_const`, `MeasureTheory.centeredStrongMaximal_const_smul_of_enorm_ne_top`, `MeasureTheory.centeredStrongMaximal_const_smul`, `MeasureTheory.centeredStrongMaximal_zero`, `MeasureTheory.centeredStrongMaximal_add_le`.
- `MeasureTheory.centeredStrongMaximal_le_strongMaximal`, `MeasureTheory.strongMaximal_le_two_pow_mul_centeredStrongMaximal`, `MeasureTheory.centeredStrongMaximal_indicator_unitBox_const`, `MeasureTheory.centeredStrongMaximal_indicator_unitBox_one`.

**Literature-linked results**

- *theorem, close match* — Proves equivalence of open and closed box suprema, lower semicontinuity, Borel measurability, L^infinity bounds, and two-sided comparison with the uncentered strong maximal operator. (23 declarations; Córdoba & Fefferman 1975; Fefferman & Stein 1971)

**Sources**: [de Guzmán 1975](https://doi.org/10.1007/bfb0081986), *Differentiation of Integrals in Rn*; [Duoandikoetxea 2000](https://doi.org/10.1090/gsm/029), *Fourier Analysis*; [Córdoba & Fefferman 1975](https://doi.org/10.2307/1970976), *A Geometric Proof of the Strong Maximal Theorem*; [Fefferman & Stein 1971](https://doi.org/10.2307/2373450), *Some Maximal Inequalities*


### General Dyadic Grids, Axis-Parallel Rectangles, and Strong Maximal Operators

`PaperLib.Analysis.StrongMaximal.DyadicGrid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/StrongMaximal/DyadicGrid.lean) · 109 public theorems · 13 definitions · 1,058 lines

This module develops general one-dimensional dyadic grids on `ℝ`, product dyadic rectangle families and continuous axis-parallel rectangles on `ℝ^d` (`Fin d → ℝ`), and the associated one-dimensional, dyadic strong, and continuous strong maximal operators:

1. **One-dimensional dyadic grids (`DyadicGrid`)**: scale-origin sequences `origin : ℤ → ℝ` satisfying `origin (k + 1) - origin k ∈ ℤ · 2 ^ k`, encompassing `DyadicGrid.standard` and the shifted grids `DyadicGrid.shifted s` (`s : Fin 3`), with partition, volume, dyadic nestedness, countability, relative dyadic bisection closure (`DyadicGrid.dyadicSubinterval_mem_intervals`), scale-bounded maximal disjoint extraction (`DyadicGrid.exists_subset_pairwiseDisjoint_interval_of_le`), and one-dimensional three-lattice covering (`exists_shifted_interval_superset_Icc`).
2. **Product dyadic and continuous axis-parallel rectangles**: `dyadicRect`, `IsDyadicRect`, nondegenerate bounded intervals `IsInterval1D` (`Ioo a b ⊆ J ⊆ Icc a b`), and `IsAxisParallelRect` on `Fin d → ℝ`, with Borel measurability, positive finite volume, open-box almost-everywhere equivalence (`IsAxisParallelRect.exists_pi_Ioo_ae_eq`), and three-lattice rectangle covering (`exists_shifted_dyadicRect_superset`).
3. **Strong maximal operators**: `dyadicMaximal1D`, `dyadicStrongMaximal`, and `strongMaximal`, with open-rectangle characterization (`lt_strongMaximal_iff_open`), lower semicontinuity (`lowerSemicontinuous_strongMaximal`), unconditional Borel measurability, `L^∞` non-expansiveness, subadditivity, one-dimensional compatibility (`dyadicStrongMaximal_fin_one_eq`), pointwise **three-lattice domination** (`strongMaximal_le_six_pow_mul_sum_shifted`) with constant `6 ^ d`, and the unit-box boundary evaluation `strongMaximal_indicator_unitBox_zero`.

**Main declarations**

- `MeasureTheory.DyadicGrid`, `MeasureTheory.DyadicGrid.standard`, `MeasureTheory.DyadicGrid.shifted`, `MeasureTheory.DyadicGrid.interval`, `MeasureTheory.DyadicGrid.index`, `MeasureTheory.DyadicGrid.intervals`: general one-dimensional dyadic grids and their intervals.
- `MeasureTheory.DyadicGrid.intervals_nested_or_disjoint`, `MeasureTheory.DyadicGrid.dyadicSubinterval_mem_intervals`, `MeasureTheory.DyadicGrid.exists_subset_pairwiseDisjoint_interval_of_le`, `MeasureTheory.exists_shifted_interval_superset_Icc`: grid geometry, relative bisection closure, maximal intervals, and one-dimensional three-lattice covering.
- `MeasureTheory.dyadicRect`, `MeasureTheory.IsDyadicRect`, `MeasureTheory.IsInterval1D`, `MeasureTheory.IsAxisParallelRect`, `MeasureTheory.isInterval1D_iff_Ioo_Icc`, `MeasureTheory.isAxisParallelRect_iff_Ioo_Icc`: product dyadic rectangles and continuous axis-parallel rectangles.
- `MeasureTheory.dyadicMaximal1D`, `MeasureTheory.dyadicStrongMaximal`, `MeasureTheory.strongMaximal`: one-dimensional dyadic, dyadic strong, and continuous strong maximal operators.
- `MeasureTheory.lt_strongMaximal_iff_open`, `MeasureTheory.lowerSemicontinuous_strongMaximal`, `MeasureTheory.measurable_strongMaximal`, `MeasureTheory.measurable_dyadicStrongMaximal`, `MeasureTheory.measurable_dyadicMaximal1D`: open-rectangle characterization, lower semicontinuity, and unconditional Borel measurability.
- `MeasureTheory.strongMaximal_le_six_pow_mul_sum_shifted`, `MeasureTheory.strongMaximal_indicator_unitBox_zero`: pointwise `6 ^ d` three-lattice domination and unit-box boundary benchmark.

**Literature-linked results**

- *theorem, close match* — Establishes nested grid partitions, three-lattice continuous-to-dyadic covering theorems, and pointwise domination of strong maximal operators. (109 declarations; Mei 2003; Beznosova & Reznikov 2014; Córdoba & Fefferman 1975)

**Sources**: [de Guzmán 1975](https://doi.org/10.1007/bfb0081986), *Differentiation of Integrals in Rn*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1230-8), *Modern Fourier Analysis*; [Mei 2003](https://doi.org/10.1016/s1631-073x(03)00234-6), *BMO is the intersection of two translates of dyadic BMO*; [Beznosova & Reznikov 2014](https://doi.org/10.4171/rmi/812), *Equivalent definitions of dyadic Muckenhoupt and reverse Hölder classes in terms of Carleson sequences, weak classes, and comparability of dyadic L log L and A_infinity constants*; [Córdoba & Fefferman 1975](https://doi.org/10.2307/1970976), *A Geometric Proof of the Strong Maximal Theorem*


### Quantitative Marcinkiewicz Interpolation from Weak Type `(r, r)` to `L^∞`

`PaperLib.Analysis.StrongMaximal.Marcinkiewicz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/StrongMaximal/Marcinkiewicz.lean) · 10 public theorems · 0 definitions · 529 lines

This module establishes quantitative Marcinkiewicz interpolation between weak type `(r, r)` and `L^∞` (`0 < r < p < ∞`) on arbitrary measure spaces `(α, μ)` and `(β, ν)` without any s-finiteness or σ-finiteness assumptions, tracking the exact `(p - r)⁻¹` constant required for reverse-Hölder self-improvement of maximal operators:

1. **Distributional interpolation at exponent `r`** (`MeasureTheory.lintegral_rpow_le_of_rpow_mul_meas_ofReal_lt_le`, `MeasureTheory.eLpNorm_le_of_rpow_mul_meas_ofReal_lt_le`): reducing `t ^ r * ν {u > t} ≤ A * ∫⁻_{f > c * t} f ^ r ∂μ` to weak type `(1, 1)` for `f ^ r` and `u ^ r` at exponent `p / r > 1` yields `∫⁻ u ^ p ∂ν ≤ (p * c ^ (r - p) / (p - r)) * A * ∫⁻ f ^ p ∂μ`.
2. **Indicator truncation and sublinear operator interpolation** (`MeasureTheory.rpow_mul_meas_ofReal_lt_le_setLIntegral`, `MeasureTheory.lintegral_rpow_le_of_weak_rpow_of_le_const`, `MeasureTheory.eLpNorm_le_of_eLorentzNorm_top_le`, `MeasureTheory.memLp_of_eLorentzNorm_top_le`): splitting `f : α → F` along a measurable representative of `‖f ·‖ₑ` augmented by the `μ`-null exceptional set upgrades indicator subadditivity, pointwise `L^∞` bounds, and `L^{r,∞}` bounds into strong `L^p` bounds.
3. **Concrete benchmarks and endpoint sharpness on `(ℝ, volume)`** (`MeasureTheory.enorm_volume_marcinkiewicz_benchmark`, `MeasureTheory.eLorentzNorm_weakLpPowerProfile_volume_top`, `MeasureTheory.memLorentz_weakLpPowerProfile_volume_and_not_memLp`, `MeasureTheory.lintegral_rpow_indicator_Ioi_weakLpPowerProfile`): `T f x = ‖f x‖ₑ` satisfies all hypotheses on `(ℝ, volume)` for `1 < r < p`, while `weakLpPowerProfile (ENNReal.ofReal r)` lies in `L^{r,∞}(ℝ) \ L^r(ℝ)` and its tail on `(1, ∞)` has `L^p` integral `r / (p - r)`.

**Main declarations**

- `MeasureTheory.lintegral_rpow_le_of_rpow_mul_meas_ofReal_lt_le`, `MeasureTheory.eLpNorm_le_of_rpow_mul_meas_ofReal_lt_le`.
- `MeasureTheory.rpow_mul_meas_ofReal_lt_le_setLIntegral`, `MeasureTheory.lintegral_rpow_le_of_weak_rpow_of_le_const`, `MeasureTheory.eLpNorm_le_of_eLorentzNorm_top_le`, `MeasureTheory.memLp_of_eLorentzNorm_top_le`.
- `MeasureTheory.enorm_volume_marcinkiewicz_benchmark`, `MeasureTheory.eLorentzNorm_weakLpPowerProfile_volume_top`, `MeasureTheory.memLorentz_weakLpPowerProfile_volume_and_not_memLp`, `MeasureTheory.lintegral_rpow_indicator_Ioi_weakLpPowerProfile`.

**Literature-linked results**

- *theorem, exact match* — Proves quantitative weak-(r, r) to L^infty Marcinkiewicz interpolation with explicit (p - r)^{-1} constant tracking on general measure spaces. (10 declarations; Hunt 1964; Strichartz 1969)

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Stein 1970](https://doi.org/10.1515/9781400881871), *Topics in Harmonic Analysis Related to the Littlewood-Paley Theory*; [Hunt 1964](https://doi.org/10.1090/s0002-9904-1964-11242-8), *An extension of the Marcinkiewicz interpolation theorem to Lorentz spaces*; [Strichartz 1969](https://doi.org/10.1090/s0002-9939-1969-0238070-9), *A multilinear version of the Marcinkiewicz interpolation theorem*


### Multilinear Strong Maximal Operator

`PaperLib.Analysis.StrongMaximal.Multilinear` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/StrongMaximal/Multilinear.lean) · 18 public theorems · 1 definitions · 360 lines

This module defines and establishes the basic API for the multilinear strong maximal operator of Grafakos–Liu–Pérez–Torres (2011) on `ℝ^d` (`Fin d → ℝ`). Given `m : ℕ` target spaces `F : Fin m → Type*` equipped with extended norms `[∀ j, ENorm (F j)]` and a tuple `f : ∀ j, (Fin d → ℝ) → F j`, the multilinear strong maximal function is `ℳ_{ℛ}(f)(x) = ⨆_{R ∈ ℛ, x ∈ R} ∏_{j = 0}^{m - 1} ⨍_R ‖f_j(y)‖ₑ dy`, where `ℛ` is the family of continuous axis-parallel rectangles (`IsAxisParallelRect d R`).

**Main declarations**

- `MeasureTheory.multilinearStrongMaximal`, `MeasureTheory.multilinearStrongMaximal_def`: definition of the multilinear strong maximal operator and its definitional unfolding lemma.
- `MeasureTheory.prod_setLAverage_le_multilinearStrongMaximal`, `MeasureTheory.multilinearStrongMaximal_le`, `MeasureTheory.lt_multilinearStrongMaximal_iff`: introduction, elimination, and strict superlevel characterizations.
- `MeasureTheory.lt_multilinearStrongMaximal_iff_open`, `MeasureTheory.lowerSemicontinuous_multilinearStrongMaximal`, `MeasureTheory.measurable_multilinearStrongMaximal`: open-rectangle superlevel characterization, lower semicontinuity, and unconditional Borel measurability.
- `MeasureTheory.multilinearStrongMaximal_mono_ae`, `MeasureTheory.multilinearStrongMaximal_congr_ae`, `MeasureTheory.multilinearStrongMaximal_enorm`: almost-everywhere monotonicity and norm congruence invariance.
- `MeasureTheory.multilinearStrongMaximal_le_prod_strongMaximal`, `MeasureTheory.multilinearStrongMaximal_le_prod_eLpNormEssSup`, `MeasureTheory.multilinearStrongMaximal_le_of_forall_le`: pointwise domination by the product of linear `strongMaximal` functions and `L^∞` bounds.
- `MeasureTheory.multilinearStrongMaximal_update_zero`, `MeasureTheory.multilinearStrongMaximal_add_le_of_update`: coordinate-wise zero annihilation and subadditivity.
- `MeasureTheory.multilinearStrongMaximal_one_eq_strongMaximal`, `MeasureTheory.multilinearStrongMaximal_two_le_mul`, `MeasureTheory.multilinearStrongMaximal_indicator_unitBox_zero`: specializations to `m = 1` and `m = 2`, together with the unit-box boundary benchmark at `0`.

**Literature-linked results**

- *theorem, exact match* — Establishes open-rectangle superlevel characterizations, Borel measurability, coordinate subadditivity, and product maximal domination. (18 declarations; Grafakos, Liu, Pérez & Torres 2010; Damián, Lerner & Pérez 2014; Grafakos & Torres 2002)

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1230-8), *Modern Fourier Analysis*; [Duoandikoetxea 2000](https://doi.org/10.1090/gsm/029), *Fourier Analysis*; [Grafakos, Liu, Pérez & Torres 2010](https://doi.org/10.1007/s12220-010-9174-8), *The Multilinear Strong Maximal Function*; [Damián, Lerner & Pérez 2014](https://doi.org/10.1007/s00041-014-9364-z), *Sharp Weighted Bounds for Multilinear Maximal Functions and Calderón–Zygmund Operators*; [Grafakos & Torres 2002](https://doi.org/10.1512/iumj.2002.51.2114), *Maximal operator and weighted norm inequalities for multilinear singular integrals*


### Coordinate-Block Slice Inheritance, Biparameter Reverse Hölder, and Left-Openness

`PaperLib.Analysis.StrongMaximal.SliceReverseHolder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/StrongMaximal/SliceReverseHolder.lean) · 11 public theorems · 4 definitions · 1,087 lines

This module develops coordinate-block slice inheritance for dyadic strong Muckenhoupt weights $A_p(\mathcal{R}_d)$ (`1 < p < ∞`) on `Fin d → ℝ`, together with the biparameter dyadic Reverse Hölder inequality and quantitative left-openness on `Fin 2 → ℝ`:

1. **Coordinate-block splitting and almost-everywhere slice inheritance**:
- `MeasureTheory.IsDyadicStrongMuckenhouptWeight.ae_restrict_piSubtype`: for any decidable coordinate predicate `P : Fin d → Prop`, Lebesgue-almost every complementary slice `y : {i // ¬ P i} → ℝ` induces a dyadic strong $A_p$ weight on `Fin (Fintype.card {i // P i}) → ℝ` with characteristic bounded by `dyadicStrongMuckenhouptConst 𝒟 p w`.
- `MeasureTheory.IsDyadicStrongMuckenhouptWeight.ae_slice_one` and `MeasureTheory.IsDyadicStrongMuckenhouptWeight.ae_slice_two`: almost-everywhere inheritance for one-dimensional coordinate slices `t ↦ w (Function.update x i t)` and two-dimensional coordinate-pair slices `z ↦ w (Function.update (Function.update x i (z 0)) j (z 1))` (`i ≠ j`).
2. **Biparameter dyadic Reverse Hölder and quantitative left-openness on `Fin 2 → ℝ`**:
- `MeasureTheory.IsDyadicStrongMuckenhouptWeight.dyadicMuckenhouptConst1D_setLAverage_fst_le` and `MeasureTheory.IsDyadicStrongMuckenhouptWeight.isDyadicMuckenhouptWeight1D_setLAverage_fst`: horizontal dyadic interval averages `y ↦ ⨍⁻ s in (𝒟 0).interval k₀ m₀, w ![s, y] ∂volume` belong to `IsDyadicMuckenhouptWeight1D (𝒟 1) p` with characteristic at most `K`.
- `MeasureTheory.IsDyadicStrongMuckenhouptWeight.rpow_setLAverage_dyadicRect2_le_four_mul`: iterated one-dimensional dyadic Reverse Hölder on `Fin 2 → ℝ` with exponent `reverseHolderExponent p K` and constant `4`.
- `MeasureTheory.leftOpenLowerConst`, `MeasureTheory.leftOpenUpperConst`, and `MeasureTheory.IsDyadicStrongMuckenhouptWeight.exists_left_open_two`: quantitative left-openness `w ∈ A_r(ℛ₂)` for `r = 1 + (p - 1) / (1 + δ) < p` with explicit constant `4 ^ ((p - 1) / (1 + δ)) * K` and two-sided asymptotic `p - r ~_p K ^ (-(1 / (p - 1)))`.

**Main declarations**

- `MeasureTheory.IsDyadicStrongMuckenhouptWeight.ae_restrict_piSubtype`: general coordinate-block almost-everywhere slice inheritance for dyadic strong $A_p$ weights.
- `MeasureTheory.IsDyadicStrongMuckenhouptWeight.ae_slice_one`, `MeasureTheory.IsDyadicStrongMuckenhouptWeight.ae_slice_two`: one-dimensional and two-dimensional coordinate slice inheritance.
- `MeasureTheory.IsDyadicStrongMuckenhouptWeight.dyadicMuckenhouptConst1D_setLAverage_fst_le`, `MeasureTheory.IsDyadicStrongMuckenhouptWeight.isDyadicMuckenhouptWeight1D_setLAverage_fst`: one-dimensional dyadic $A_p$ property of horizontal dyadic interval averages.
- `MeasureTheory.IsDyadicStrongMuckenhouptWeight.rpow_setLAverage_dyadicRect2_le_four_mul`: biparameter dyadic Reverse Hölder inequality on `Fin 2 → ℝ`.
- `MeasureTheory.leftOpenLowerConst`, `MeasureTheory.leftOpenUpperConst`, `MeasureTheory.IsDyadicStrongMuckenhouptWeight.exists_left_open_two`: quantitative two-dimensional left-openness with explicit constants.

**Literature-linked results**

- *theorem, close match* — Establishes a.e. coordinate-block slice inheritance for dyadic strong A_p weights, biparameter Reverse Holder bounds, and left-openness. (11 declarations; Fefferman 1987; Buckley 1993; Hytönen & Pérez 2013)

**Sources**: [García-Cuerva & Rubio de Francia 1985](https://doi.org/10.1016/s0304-0208(08)x7154-3), *Weighted Norm Inequalities and Related Topics*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Fefferman 1987](https://doi.org/10.2307/1971346), *Harmonic Analysis on Product Spaces*; [Buckley 1993](https://doi.org/10.1090/s0002-9947-1993-1124164-0), *Estimates for operator norms on weighted spaces and reverse Jensen inequalities*; [Hytönen & Pérez 2013](https://doi.org/10.2140/apde.2013.6.777), *Sharp weighted bounds involving A_infty*


### Fubini Slice Lifting and Three-Lattice Transfer for Strong Maximal Operators

`PaperLib.Analysis.StrongMaximal.SliceTransfer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/StrongMaximal/SliceTransfer.lean) · 13 public theorems · 0 definitions · 698 lines

This module develops the coordinate-slice Fubini lifting lemmas and the continuous-to-dyadic three-lattice transfer theorems on `Fin d → ℝ` with respect to weighted measures `volume.withDensity w`:

1. **One-coordinate Fubini slice lifting (`lintegral_withDensity_piFinSuccAbove`, `eLpNorm_withDensity_le_of_piFinSuccAbove`, `rpow_mul_withDensity_lt_le_of_piFinSuccAbove`, `eLpNorm_dyadicCoordMaximal1D_withDensity_le_of_slice`, `rpow_mul_withDensity_lt_dyadicCoordMaximal1D_le_of_slice`)**: lifting weighted strong-type `(p, p)` and weak-type `(p, p)` bounds from `1`-coordinate slices along `i : Fin (d + 1)` to `Fin (d + 1) → ℝ`.
2. **Two-coordinate Fubini slice lifting (`lintegral_withDensity_piFinTwoProd`, `eLpNorm_withDensity_le_of_piFinTwoProd`, `rpow_mul_withDensity_lt_le_of_piFinTwoProd`, `eLpNorm_dyadicCoordPairMaximal_withDensity_le_of_slice`, `rpow_mul_withDensity_lt_dyadicCoordPairMaximal_le_of_slice`)**: lifting weighted strong-type `(p, p)` and weak-type `(p, p)` bounds from `2`-coordinate slices along `(0, 1)` to `Fin (d + 2) → ℝ`.
3. **Three-lattice transfer (`eLpNorm_strongMaximal_withDensity_le_of_dyadic`, `rpow_mul_withDensity_lt_strongMaximal_le_of_dyadic`, `rpow_mul_withDensity_le_strongMaximal_le_of_dyadic`): transferring uniform weighted strong-type and weak-type `(p, p)` estimates across all product dyadic grids `𝒟 : Fin d → DyadicGrid` with `dyadicStrongMuckenhouptConst 𝒟 p w ≤ K` to the continuous strong maximal operator `strongMaximal` under `strongMuckenhouptConst d p w ≤ K`.

**Main declarations**

- `MeasureTheory.lintegral_withDensity_piFinSuccAbove`, `MeasureTheory.eLpNorm_withDensity_le_of_piFinSuccAbove`, `MeasureTheory.rpow_mul_withDensity_lt_le_of_piFinSuccAbove`, `MeasureTheory.eLpNorm_dyadicCoordMaximal1D_withDensity_le_of_slice`, `MeasureTheory.rpow_mul_withDensity_lt_dyadicCoordMaximal1D_le_of_slice`.
- `MeasureTheory.lintegral_withDensity_piFinTwoProd`, `MeasureTheory.eLpNorm_withDensity_le_of_piFinTwoProd`, `MeasureTheory.rpow_mul_withDensity_lt_le_of_piFinTwoProd`, `MeasureTheory.eLpNorm_dyadicCoordPairMaximal_withDensity_le_of_slice`, `MeasureTheory.rpow_mul_withDensity_lt_dyadicCoordPairMaximal_le_of_slice`.
- `MeasureTheory.eLpNorm_strongMaximal_withDensity_le_of_dyadic`, `MeasureTheory.rpow_mul_withDensity_lt_strongMaximal_le_of_dyadic`, `MeasureTheory.rpow_mul_withDensity_le_strongMaximal_le_of_dyadic`.

**Literature-linked results**

- *theorem, close match* — Proves 1-coordinate and 2-coordinate weighted slice lifting and three-lattice weighted transfer principles on R^d. (13 declarations; Fefferman 1987; Córdoba & Fefferman 1975; Buckley 1993)

**Sources**: [García-Cuerva & Rubio de Francia 1985](https://doi.org/10.1016/s0304-0208(08)x7154-3), *Weighted Norm Inequalities and Related Topics*; [de Guzmán 1975](https://doi.org/10.1007/bfb0081986), *Differentiation of Integrals in Rn*; [Fefferman 1987](https://doi.org/10.2307/1971346), *Harmonic Analysis on Product Spaces*; [Córdoba & Fefferman 1975](https://doi.org/10.2307/1970976), *A Geometric Proof of the Strong Maximal Theorem*; [Buckley 1993](https://doi.org/10.1090/s0002-9947-1993-1124164-0), *Estimates for operator norms on weighted spaces and reverse Jensen inequalities*


### Strong Muckenhoupt $A_p(\mathcal{R})$ Weights, Slice Reverse Hölder, and Block Iteration

`PaperLib.Analysis.StrongMaximal.StrongWeight` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/StrongMaximal/StrongWeight.lean) · 43 public theorems · 8 definitions · 1,305 lines

This module develops strong Muckenhoupt weights $A_p(\mathcal{R})$ and dyadic strong weights $A_p(\mathcal{R}_d)$ (`1 < p < ∞`) on `Fin d → ℝ`, together with sharp one-dimensional dyadic weighted bounds, dyadic Reverse Hölder inequalities, and Buckley's strong-type `(p, p)` bound:

1. **Strong and dyadic strong Muckenhoupt weights**: `strongMuckenhouptConst`, `IsStrongMuckenhouptWeight`, `dyadicStrongMuckenhouptConst`, `IsDyadicStrongMuckenhouptWeight`, `dyadicMuckenhouptConst1D`, and `IsDyadicMuckenhouptWeight1D`, with dimension-`1` bridges, grid comparison, unit lower bounds, positive finite rectangle mass, conjugate duality, and subset concentration.
2. **One-dimensional dyadic weighted bounds**: sharp weak-type `(p, p)` bounds (`rpow_mul_withDensity_lt_dyadicMaximal1D_le`, `rpow_mul_withDensity_le_dyadicMaximal1D_le`), dyadic Reverse Hölder (`IsDyadicMuckenhouptWeight1D.rpow_setLAverage_interval_le_two_mul`), and Buckley's strong-type `(p, p)` bound (`buckleyDyadicBound1D`, `eLpNorm_dyadicMaximal1D_withDensity_le`).

**Public declarations** (extracted from source; the module docstring lists none)

`strongMuckenhouptConst`, `strongMuckenhouptConst_def`, `mul_rpow_setLAverage_le_strongMuckenhouptConst`, `strongMuckenhouptConst_le_iff`, `strongMuckenhouptConst_congr_ae`, `IsStrongMuckenhouptWeight`, `isStrongMuckenhouptWeight_def`, `isStrongMuckenhouptWeight_iff`, `IsStrongMuckenhouptWeight.congr_ae`, `dyadicStrongMuckenhouptConst`, `dyadicStrongMuckenhouptConst_def`, `mul_rpow_setLAverage_dyadicRect_le`, `dyadicStrongMuckenhouptConst_le_iff`, `dyadicStrongMuckenhouptConst_congr_ae`, `IsDyadicStrongMuckenhouptWeight`, `isDyadicStrongMuckenhouptWeight_def`, `isDyadicStrongMuckenhouptWeight_iff`, `IsDyadicStrongMuckenhouptWeight.congr_ae`, `dyadicMuckenhouptConst1D`, `dyadicMuckenhouptConst1D_def`, `mul_rpow_setLAverage_interval_le`, `dyadicMuckenhouptConst1D_le_iff`, `dyadicMuckenhouptConst1D_congr_ae`, `IsDyadicMuckenhouptWeight1D`, `isDyadicMuckenhouptWeight1D_def`, `isDyadicMuckenhouptWeight1D_iff`, `IsDyadicMuckenhouptWeight1D.congr_ae`, `dyadicStrongMuckenhouptConst_fin_one_eq`, `isDyadicStrongMuckenhouptWeight_fin_one_iff`, `dyadicStrongMuckenhouptConst_le_strongMuckenhouptConst`, `IsStrongMuckenhouptWeight.isDyadicStrongMuckenhouptWeight`, `one_le_dyadicMuckenhouptConst1D`, `one_le_dyadicStrongMuckenhouptConst`, `IsDyadicMuckenhouptWeight1D.withDensity_interval_pos`, `IsDyadicMuckenhouptWeight1D.withDensity_interval_lt_top`, `IsDyadicStrongMuckenhouptWeight.withDensity_dyadicRect_pos`, `IsDyadicStrongMuckenhouptWeight.withDensity_dyadicRect_lt_top`, `dyadicMuckenhouptConst1D_dual_eq`, `isDyadicMuckenhouptWeight1D_dual_iff`, `dyadicStrongMuckenhouptConst_dual_eq` …

**Literature-linked results**

- *theorem, exact match* — Proves 1D dyadic weighted weak/strong-type bounds, Reverse Holder self-improvement, and Buckley's quantitative L^p(w) strong maximal theorem. (43 declarations; Buckley 1993; Muckenhoupt 1972; Coifman & Fefferman 1974; Liu & Luque 2014)

**Sources**: [García-Cuerva & Rubio de Francia 1985](https://doi.org/10.1016/s0304-0208(08)x7154-3), *Weighted Norm Inequalities and Related Topics*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Buckley 1993](https://doi.org/10.1090/s0002-9947-1993-1124164-0), *Estimates for operator norms on weighted spaces and reverse Jensen inequalities*; [Muckenhoupt 1972](https://doi.org/10.1090/s0002-9947-1972-0293384-6), *Weighted norm inequalities for the Hardy maximal function*; [Coifman & Fefferman 1974](https://doi.org/10.4064/sm-51-3-241-250), *Weighted norm inequalities for maximal functions and singular integrals*; [Liu & Luque 2014](https://doi.org/10.1090/s0002-9947-2014-05956-4), *A Bp condition for the strong maximal function*


### Jessen–Marcinkiewicz–Zygmund Weak-$L(\log^+ L)^{d-1}$ Inequality for the Strong Maximal Operator

`PaperLib.Analysis.StrongMaximal.WeakOrlicz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/StrongMaximal/WeakOrlicz.lean) · 32 public theorems · 6 definitions · 1,369 lines

This module proves the classical Jessen–Marcinkiewicz–Zygmund (1935) weak-$L(\log^+ L)^{d-1}$ inequality for `MeasureTheory.strongMaximal` on `Fin d → ℝ` (`1 ≤ d`) under standard Lean axioms, following the iterated one-dimensional method (Jessen–Marcinkiewicz–Zygmund 1935; Córdoba–Fefferman 1975):

1. **Orlicz profile `jmzPhi`**: `jmzPhi k t = t * (1 + (log^+ t)^k)` on `ℝ≥0∞` (`jmzPhi k ∞ = ∞`), with monotonicity, Borel measurability, `t ≤ jmzPhi k t`, dyadic doubling `jmzPhi_two_mul_le`, and rescaling `jmzPhi_div_le_of_one_le`.
2. **One-coordinate uncentered maximal operator (`coordMaximal1D`)**: rational interval representation `uncenteredMaximalFunction_real_eq_iSup_rat`, Borel measurability, sharp constant-`2` one-dimensional weak-$(1, 1)$ inequality for `TauCeti.uncenteredMaximalFunction`, Fubini slice weak-$(1, 1)$, and truncated weak-$(1, 1)$ `measure_ofReal_lt_coordMaximal1D_le`.
3. **Layer-cake $L(\log^+ L)^m$ coordinate propagation**: exact 1D layer-cake formula `setLIntegral_jmzPhi_eq` via the fundamental theorem of calculus on `t * (Real.log t) ^ m`, upgrading truncated weak-$(1, 1)$ to `setLIntegral_jmzPhi_coordMaximal1D_le`.
4. **Iterated domination and JMZ theorem**: `iteratedCoordMaximal` dominates `strongMaximal` pointwise (`strongMaximal_le_iteratedCoordMaximal`), yielding `strongMaximal_weak_logPow` and almost-everywhere finiteness `strongMaximal_ae_lt_top_of_lintegral_jmzPhi_lt_top`.

**Main declarations**

- `MeasureTheory.jmzPhi`, `MeasureTheory.jmzPhi_def`, `MeasureTheory.jmzPhi_zero`, `MeasureTheory.jmzPhi_top`, `MeasureTheory.jmzPhi_ofReal`, `MeasureTheory.jmzPhi_mono`, `MeasureTheory.measurable_jmzPhi`, `MeasureTheory.self_le_jmzPhi`, `MeasureTheory.jmzPhi_two_mul_le`.
- `MeasureTheory.coordMaximal1D`, `MeasureTheory.coordMaximal1D_def`, `MeasureTheory.measurable_coordMaximal1D`, `MeasureTheory.mul_measure_lt_uncenteredMaximalFunction_real_le`, `MeasureTheory.mul_measure_lt_coordMaximal1D_le`, `MeasureTheory.measure_ofReal_lt_coordMaximal1D_le`.
- `MeasureTheory.setLIntegral_jmzPhi_eq`, `MeasureTheory.setLIntegral_jmzPhi_coordMaximal1D_le`.
- `MeasureTheory.iteratedCoordMaximal`, `MeasureTheory.strongMaximal_le_iteratedCoordMaximal`, `MeasureTheory.strongMaximal_weak_logPow`, `MeasureTheory.strongMaximal_ae_lt_top_of_lintegral_jmzPhi_lt_top`.

**Literature-linked results**

- *theorem, exact match* — Proves the Jessen-Marcinkiewicz-Zygmund weak-L(log^+ L)^{d-1} inequality for the continuous strong maximal operator on R^d. (32 declarations; Jessen, Marcinkiewicz & Zygmund 1935; Córdoba & Fefferman 1975; Zygmund 1934)

**Sources**: [de Guzmán 1975](https://doi.org/10.1007/bfb0081986), *Differentiation of Integrals in Rn*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1230-8), *Modern Fourier Analysis*; [Jessen, Marcinkiewicz & Zygmund 1935](https://doi.org/10.4064/fm-25-1-217-234), *Note on the differentiability of multiple integrals*; [Córdoba & Fefferman 1975](https://doi.org/10.2307/1970976), *A Geometric Proof of the Strong Maximal Theorem*; [Zygmund 1934](https://doi.org/10.4064/fm-23-1-143-149), *On the differentiability of multiple integrals*


