# Musielak Sobolev

Area `PaperLib.Analysis.MusielakSobolev` of DeepMind's PaperLib: 13 modules, 489 public theorems, 87 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BanachSpace` | 96 | Quotient Musielak--Orlicz Banach Spaces, Hölder Inequality, and Modular--Norm Equivalence |
| `BoundedEmbedding` | 8 | Fractional Musielak--Sobolev Embeddings on Bounded Lipschitz Domains |
| `BoundedEmbeddingWitnesses` | 12 | Fractional Musielak--Sobolev Bounded-Domain Witnesses and Sharpness |
| `ConjugateScaling` | 19 | Scaling Exponents and Slow-Growth Comparisons for Fractional Conjugates |
| `EuclideanPacking` | 24 | Euclidean Packing, Lattice Cube Tilings, and Interior Fractional `L¹` Precompactness |
| `FractionalCalculus` | 25 | Compactly Supported Functions, Interior Precompactness, and `C¹` / `(S_+)` Calculus |
| `FractionalConjugate` | 52 | Fractional Musielak--Sobolev Conjugates |
| `FractionalSpace` | 126 | Fractional Musielak--Sobolev Spaces |
| `FractionalTranslation` | 23 | Restriction, Lattice-Cube Splitting, and Translation Equivariance |
| `MusielakBrezisLieb` | 6 | Pratt's Lemma, Convexity-Scaling Bounds, and Musielak Brézis--Lieb Convergence |
| `MusielakCalculus` | 20 | Separability, Nemytskii Flux Continuity, `C^1` Modular Calculus, and `(S_+)` Monotonicity |
| `MusielakDuality` | 10 | Musielak--Orlicz Duality, Radon--Nikodym Riesz Representation, and Reflexivity |
| `MusielakFunction` | 68 | Generalized $N$-Functions, Musielak Domination, and Two-Point `(A1)` Regularity |

### Quotient Musielak--Orlicz Banach Spaces, Hölder Inequality, and Modular--Norm Equivalence

`PaperLib.Analysis.MusielakSobolev.BanachSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MusielakSobolev/BanachSpace.lean) · 96 public theorems · 9 definitions · 1,475 lines

Musielak--Orlicz modulars `genMusielakModular`, Bochner modular integrals `musielakIntegral`, extended/real Luxemburg norms `eMusielakLuxemburgNorm` / `musielakLuxemburgNorm`, the quotient Banach space `MusielakOrliczSpace E Φ μ` over `X →ₘ[μ] E` with unconditional Riesz--Fischer completeness, Hölder inequality against `genComplement Φ`, modular--norm comparisons under uniform scaling `(ℓ, m)`, and the variable-exponent power lemma.

**Main declarations**

- Modulars & norms: `genMusielakModular`, `musielakIntegral`, `eMusielakLuxemburgNorm`, `musielakLuxemburgNorm`, `eMusielakLuxemburgNorm_le_coe_iff`, `eMusielakLuxemburgNorm_le_one_iff`, `genMusielakModular_div_eMusielakLuxemburgNorm_le_one`, `eMusielakLuxemburgNorm_eq_zero_iff_ae_eq_zero`, `eMusielakLuxemburgNorm_add_le`, `eMusielakLuxemburgNorm_const_smul`, `eMusielakLuxemburgNorm_lt_top_of_genMusielakModular_lt_top`.
- Quotient Banach space: `MemGenMusielakOrlicz`, `MemGenMusielakOrlicz.of_integrable`, `MemGenMusielakOrlicz.of_bdd_support`, `MusielakOrliczSpace`, `MemGenMusielakOrlicz.toMusielakOrliczSpace`, `MusielakOrliczSpace.instNormedAddCommGroup`, `MusielakOrliczSpace.instNormedSpace`, `MusielakOrliczSpace.instCompleteSpace`, `fact_isGenNFunction_genComplement`, `MusielakOrliczSpace.norm_le_musielakIntegral_add_one`, `MusielakOrliczSpace.indicatorConstOfBdd`, `MusielakOrliczSpace.tendsto_norm_indicatorConstOfBdd_of_tendsto_measure`.
- Hölder, scaling, power lemma, witnesses: `MusielakOrliczSpace.integrable_inner`, `MusielakOrliczSpace.abs_integral_inner_le`, `MusielakOrliczSpace.integral_norm_mul_le`, `MusielakOrliczSpace.integrable_mul`, `MusielakOrliczSpace.abs_integral_mul_le`, `memGenMusielakOrlicz_iff_genMusielakModular_lt_top`, `integrable_of_memGenMusielakOrlicz`, `MusielakOrliczSpace.musielakIntegral_div_norm_eq_one`, `MusielakOrliczSpace.norm_le_one_iff_musielakIntegral_le_one`, `MusielakOrliczSpace.simonenkoLower_norm_le_musielakIntegral`, `MusielakOrliczSpace.musielakIntegral_le_simonenkoUpper_norm`, `MusielakOrliczSpace.tendsto_norm_zero_iff_tendsto_musielakIntegral_zero`, `MusielakOrliczSpace.bddAbove_range_norm_iff_bddAbove_range_musielakIntegral`, `rpow_memGenMusielakOrlicz`, `norm_rpow_le_add`, `nontrivial_musielakOrliczSpace_real`, `not_memGenMusielakOrlicz_const_one_volume`.

**Literature-linked results**

- *theorem, close match* — Riesz-Fischer completeness, generalized Holder inequality, and quantitative modular-norm equivalence under uniform scaling bounds. (96 declarations; Fan 2011; Fernández Bonder & Salort 2019; Azroul, Benkirane, Shimi & Srati 2021)

**Sources**: [Diening, Harjulehto, Hästö & Ruzicka 2011](https://doi.org/10.1007/978-3-642-18363-8), *Lebesgue and Sobolev Spaces with Variable Exponents*; [Harjulehto & Hästö 2019](https://doi.org/10.1007/978-3-030-15100-3), *Orlicz Spaces and Generalized Orlicz Spaces*; [Fan 2011](https://doi.org/10.1016/j.na.2011.09.045), *An imbedding theorem for Musielak–Sobolev spaces*; [Fernández Bonder & Salort 2019](https://doi.org/10.1016/j.jfa.2019.04.003), *Fractional order Orlicz-Sobolev spaces*; [Azroul, Benkirane, Shimi & Srati 2021](https://doi.org/10.1080/00036811.2021.1948019), *Embedding and extension results in fractional Musielak–Sobolev spaces*


### Fractional Musielak--Sobolev Embeddings on Bounded Lipschitz Domains

`PaperLib.Analysis.MusielakSobolev.BoundedEmbedding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MusielakSobolev/BoundedEmbedding.lean) · 8 public theorems · 4 definitions · 1,161 lines

Critical continuous embedding `W^{s, G}(Ω) ↪ L^{\widehat{G}_x^*}(Ω)` and subcritical compact embeddings `W^{s, G}(Ω) ↪ L^A(Ω)` (`A ≺≺_Ω \widehat{G}_x^*`) on bounded Lipschitz domains `Ω ⊆ ℝ^{n + 1}`, proved unconditionally under standard Lean axioms:

1. **Critical continuous embedding (`\label{thm:ms-be-critical}`)**: `fractionalMusielakSobolev_continuous_embedding_bounded` with uniform constant `C(n, Ω, s, ℓ, m, C₁, C₂, β) > 0` across all two-point generalized $N$-functions `G` satisfying uniform scaling `(ℓ, m)` (`1 < ℓ ≤ m`, `s * m < n + 1`), `(ℬ_f)`, and `TwoPointA1 (n + 1) Ω G β`, proved via uniform Ahlfors ball density, dyadic ball-average telescoping, the two-point `(A1)` key estimate at exponent `1 / θ` (`θ = (1 + ℓ) / 2`), dyadic Hedberg--Orlicz summation, and the Hardy--Littlewood maximal inequality on `ℝ^{n + 1}`, together with the continuous linear operator corollaries `criticalEmbeddingCLM` and `subcriticalEmbeddingCLM`.
2. **Subcritical compact embedding (`\label{thm:ms-be-compact}`)**: sequential precompactness `compactEmbedding_of_essentialSlowGrowthOn` and `isCompactOperator_subcriticalEmbeddingCLM` under `EssentialSlowGrowthOn Ω A \widehat{G}_x^*`, proved by combining weak reflexivity with interior `L¹` precompactness and slow-growth Vitali convergence.

**Public declarations** (extracted from source; the module docstring lists none)

`fractionalMusielakSobolev_continuous_embedding_bounded`, `exists_uniform_criticalEmbeddingCLM`, `criticalEmbeddingCLM`, `coeFn_criticalEmbeddingCLM`, `norm_criticalEmbeddingCLM_apply_le`, `criticalEmbeddingCLM_injective`, `subcriticalEmbeddingCLM`, `coeFn_subcriticalEmbeddingCLM`, `compactEmbedding_of_essentialSlowGrowthOn`, `isCompactOperator_subcriticalEmbeddingCLM`

**Literature-linked results**

- *theorem, exact match* — Critical continuous embedding of fractional Musielak-Sobolev spaces into spatial Donaldson-Trudinger conjugate Musielak-Orlicz spaces on bounded Lipschitz domains. (1 declaration; Azroul, Benkirane, Shimi & Srati 2021; Fernández Bonder & Salort 2019)
- *theorem, close match* — Consequence exists_uniform_criticalEmbeddingCLM of the bounded-domain fractional Musielak-Sobolev critical embedding theorem. (1 declaration; Azroul, Benkirane, Shimi & Srati 2021; Fernández Bonder & Salort 2019)
- *theorem, close match* — Consequence coeFn_criticalEmbeddingCLM of the bounded-domain fractional Musielak-Sobolev critical embedding theorem. (1 declaration; Azroul, Benkirane, Shimi & Srati 2021; Fernández Bonder & Salort 2019)
- *theorem, close match* — Consequence norm_criticalEmbeddingCLM_apply_le of the bounded-domain fractional Musielak-Sobolev critical embedding theorem. (1 declaration; Azroul, Benkirane, Shimi & Srati 2021; Fernández Bonder & Salort 2019)
- *theorem, close match* — Consequence criticalEmbeddingCLM_injective of the bounded-domain fractional Musielak-Sobolev critical embedding theorem. (1 declaration; Azroul, Benkirane, Shimi & Srati 2021; Fernández Bonder & Salort 2019)
- *theorem, close match* — Consequence coeFn_subcriticalEmbeddingCLM of the bounded-domain fractional Musielak-Sobolev critical embedding theorem. (1 declaration; Azroul, Benkirane, Shimi & Srati 2021; Fernández Bonder & Salort 2019)
- *theorem, close match* — Consequence compactEmbedding_of_essentialSlowGrowthOn of the bounded-domain fractional Musielak-Sobolev critical embedding theorem. (1 declaration; Azroul, Benkirane, Shimi & Srati 2021; Fernández Bonder & Salort 2019)
- *theorem, close match* — Consequence isCompactOperator_subcriticalEmbeddingCLM of the bounded-domain fractional Musielak-Sobolev critical embedding theorem. (1 declaration; Azroul, Benkirane, Shimi & Srati 2021; Fernández Bonder & Salort 2019)

**Sources**: [Harjulehto & Hästö 2019](https://doi.org/10.1007/978-3-030-15100-3), *Orlicz Spaces and Generalized Orlicz Spaces*; [Diening, Harjulehto, Hästö & Ruzicka 2011](https://doi.org/10.1007/978-3-642-18363-8), *Lebesgue and Sobolev Spaces with Variable Exponents*; [Azroul, Benkirane, Shimi & Srati 2021](https://doi.org/10.1080/00036811.2021.1948019), *Embedding and extension results in fractional Musielak–Sobolev spaces*; [Fernández Bonder & Salort 2019](https://doi.org/10.1016/j.jfa.2019.04.003), *Fractional order Orlicz-Sobolev spaces*


### Fractional Musielak--Sobolev Bounded-Domain Witnesses and Sharpness

`PaperLib.Analysis.MusielakSobolev.BoundedEmbeddingWitnesses` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MusielakSobolev/BoundedEmbeddingWitnesses.lean) · 12 public theorems · 1 definitions · 971 lines

Pure standard-axiom base cases, joint domain witnesses, and sharpness counterexamples for fractional Musielak--Sobolev embeddings on bounded domains `Ω ⊆ ℝ^d`:

1. **Empty-domain base case**: `empty_boundedEmbedding` verifies critical Musielak--Orlicz membership and norm control on `Ω = ∅`.
2. **Non-degenerate 3D joint witness**: `openUnitLatticeCube_boundedEmbedding_witness` exhibits a nontrivial fractional Musielak--Sobolev space on `openUnitLatticeCube 3` satisfying all scaling, unit, Lipschitz-domain, subcritical, and `TwoPointA1` hypotheses simultaneously.
3. **Necessity of `TwoPointA1` (`diagJumpKernel`)**: `diagJumpKernel` satisfies `IsGenNFunction`, uniform scaling `(2, 4)` with `(1 / 2) * 4 < 3`, and uniform unit bounds `(1 / 4, 1 / 2)` on `Metric.ball 0 1 ⊆ ℝ³`, yet violates `TwoPointA1` (`not_twoPointA1_diagJumpKernel`) and admits a uniformly bounded tent sequence diverging in `L^{\widehat{G}_x^*}` (`exists_not_continuous_embedding_without_twoPointA1`).
4. **Supercritical sharpness**: `not_fracDonaldsonTrudinger_of_supercritical` packages the failure of `FracDonaldsonTrudinger` when `s * ℓ > d`.

**Public declarations** (extracted from source; the module docstring lists none)

`empty_boundedEmbedding`, `openUnitLatticeCube_boundedEmbedding_witness`, `diagJumpKernel`, `diagJumpKernel_def`, `diagJumpKernel_diag`, `diagJumpKernel_of_ne`, `diagTrace_diagJumpKernel`, `isGenNFunction_diagJumpKernel`, `hasUniformScalingBounds_diagJumpKernel`, `uniformUnitBounds_diagJumpKernel`, `not_twoPointA1_diagJumpKernel`, `exists_not_continuous_embedding_without_twoPointA1`, `not_fracDonaldsonTrudinger_of_supercritical`

**Literature-linked results**

- *theorem, close match* — Base-case bounded-domain embedding witnesses and sharpness counterexample showing failure of critical embedding without two-point (A1) regularity. (12 declarations; Azroul, Benkirane, Shimi & Srati 2021; Fan 2011)

**Sources**: [Harjulehto & Hästö 2019](https://doi.org/10.1007/978-3-030-15100-3), *Orlicz Spaces and Generalized Orlicz Spaces*; [Chlebicka, Gwiazda, Świerczewska-Gwiazda & Wróblewska-Kamińska 2021](https://doi.org/10.1007/978-3-030-88856-5), *Partial Differential Equations in Anisotropic Musielak-Orlicz Spaces*; [Azroul, Benkirane, Shimi & Srati 2021](https://doi.org/10.1080/00036811.2021.1948019), *Embedding and extension results in fractional Musielak–Sobolev spaces*; [Fan 2011](https://doi.org/10.1016/j.na.2011.09.045), *An imbedding theorem for Musielak–Sobolev spaces*


### Scaling Exponents and Slow-Growth Comparisons for Fractional Conjugates

`PaperLib.Analysis.MusielakSobolev.ConjugateScaling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MusielakSobolev/ConjugateScaling.lean) · 19 public theorems · 0 definitions · 943 lines

Quantitative scaling bounds, uniform Donaldson--Trudinger control, Musielak slow-growth comparisons (`≺≺_S`), and concrete witnesses for fractional Musielak--Sobolev conjugates:

1. **Subcritical Donaldson--Trudinger criterion**: automatic `FracDonaldsonTrudinger` and `FracDonaldsonTrudingerOn` when `s * m < d`, and tail divergence on `[1, ∞)` whenever `s * m ≤ d`.
2. **Simonenko scaling of conjugates**: unconditional lower scaling `ℓ_*` whenever `s * ℓ < d` and `FracDonaldsonTrudinger d s Φ`, full two-sided scaling `(ℓ_*, m_*)` when `s * m < d`, and uniform unit bounds `(ℬ_f)` for `Φ^*`.
3. **Musielak slow-growth domination**: lower power growth `(|t| / max 1 K₀) ^ ℓ_* ≤ Φ^* t` from `UniformFracDTZeroBoundOn`, `Φ ≺≺_S Φ^*`, and superlinear variable-exponent composition `R_x ∘ Φ_x ≺≺_S Φ^*` whenever `1 < r⁻ ≤ p x ≤ r⁺ < ℓ_* / m`.
4. **Positive and sharpness witnesses**: concrete conjugate exponents in `d = 3`, a double-power example with `s * ℓ < d ≤ s * m` (`d = 3, s = 3/4, ℓ = 2, m = 4`) satisfying `FracDonaldsonTrudinger`, and failure of `FracDonaldsonTrudinger` for `p = 10` in `d = 3, s = 1/2`.

**Public declarations** (extracted from source; the module docstring lists none)

`HasScalingBounds.lintegral_Ici_fracConjugateIntegrand_eq_top`, `HasScalingBounds.fracDonaldsonTrudinger`, `HasScalingBounds.fracSobolevConjugateInv_mul_le_of_one_le`, `HasScalingBounds.fracSobolevConjugate_mul_ge_of_one_le`, `HasScalingBounds.fracSobolevConjugate_mul_le_of_le_one`, `HasScalingBounds.rpow_le_fracSobolevConjugate_of_inv_one_le`, `HasScalingBounds.fracSobolevConjugateInv_bounds`, `HasScalingBounds.fracSobolevConjugate`, `HasUniformScalingBoundsOn.fracDonaldsonTrudingerOn`, `HasUniformScalingBoundsOn.fracSobolevConjugate`, `HasUniformScalingBoundsOn.uniformFracDTZeroBoundOn`, `HasUniformScalingBoundsOn.fracSobolevConjugate_unitBoundsOn`, `essentialSlowGrowthOn_of_upperScaling_lt_rpow`, `HasUniformScalingBoundsOn.essentialSlowGrowthOn_fracSobolevConjugate`, `rpow_var_isGenNFunction`, `HasUniformScalingBoundsOn.rpow_comp_essentialSlowGrowthOn`, `fracSobolevConjugateExp_three_half_two`, `exists_fracDonaldsonTrudinger_of_supercritical_upper`, `not_fracDonaldsonTrudinger_rpow_ten`

**Literature-linked results**

- *theorem, close match* — Subcritical Donaldson-Trudinger divergence criteria, induced conjugate scaling exponents, and slow-growth domination bounds for fractional Musielak-Sobolev conjugates. (19 declarations; Azroul, Benkirane, Shimi & Srati 2021; Fernández Bonder & Salort 2019; Cianchi 1996)

**Sources**: [Harjulehto & Hästö 2019](https://doi.org/10.1007/978-3-030-15100-3), *Orlicz Spaces and Generalized Orlicz Spaces*; [Maz'ya 2011](https://doi.org/10.1007/978-3-642-15564-2), *Sobolev Spaces*; [Azroul, Benkirane, Shimi & Srati 2021](https://doi.org/10.1080/00036811.2021.1948019), *Embedding and extension results in fractional Musielak–Sobolev spaces*; [Fernández Bonder & Salort 2019](https://doi.org/10.1016/j.jfa.2019.04.003), *Fractional order Orlicz-Sobolev spaces*; [Cianchi 1996](https://doi.org/10.1512/iumj.1996.45.1958), *A sharp embedding theorem for Orlicz-Sobolev spaces*


### Euclidean Packing, Lattice Cube Tilings, and Interior Fractional `L¹` Precompactness

`PaperLib.Analysis.MusielakSobolev.EuclideanPacking` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MusielakSobolev/EuclideanPacking.lean) · 24 public theorems · 7 definitions · 1,354 lines

Geometric and measure-theoretic infrastructure on finite-dimensional Euclidean spaces `EuclideanSpace ℝ (Fin d)` supporting fractional Musielak--Sobolev spaces and embeddings:

1. **Hyperplane splitting & convex Lipschitz domains**: `EuclideanSpace.splitProdEquiv` gives a linear isometry equivalence `EuclideanSpace ℝ (Fin (n + 1)) ≃ₗᵢ[ℝ] WithLp 2 (ℝ × EuclideanSpace ℝ (Fin n))`, yielding `Set.IsLipschitzDomain` for every open convex set, open ball, and open lattice cube.
2. **Open lattice cube tilings (`MeasureTheory.openLatticeCube`)**: open cubes `{x | ∀ i, r * z i < x i ∧ x i < r * (z i + 1)}` for scale `r : ℝ` and lattice point `z : Fin d → ℤ`, together with `openUnitLatticeCube`, `openLatticeCubeShift`, pairwise disjointness, null-boundary coverage of `Set.univ`, countable `tsum` integral and double-integral decompositions, and ball containment `openLatticeCube d r z ⊆ Metric.ball c (r * √d)`.
3. **Orthogonal packing on spheres (`exists_disjoint_linearIsometry_balls`)**: for an inner product space `E` of dimension at least `2` and any vector `y : E` with `m * r ≤ ‖y‖`, explicit planar rotations construct `m` linear isometries whose images of `y` lie at the centres of pairwise disjoint open `r`-balls.
4. **Interior `L¹` precompactness (`exists_subseq_tendsto_L1_of_bounded_fractionalGagliardo`)**: any sequence bounded in `Lᵖ(Ω)` (`1 < p`) on a bounded open subset `Ω ⊆ ℝ^d` with uniformly bounded fractional `W^{s,p}(Ω)` Gagliardo seminorm (`0 < s < 1`) admits an `L¹(Ω)`-convergent subsequence, via compact interior sets `K_r`, Hölder tails on `Ω \ K_r`, ball-average Gagliardo approximation on `K_r`, and Arzelà--Ascoli finite nets.

**Main declarations**

- `EuclideanSpace.splitProdEquiv`, `Convex.isLipschitzDomain_euclideanSpace`, `Metric.isLipschitzDomain_ball_euclideanSpace`.
- `MeasureTheory.openLatticeCube`, `MeasureTheory.openUnitLatticeCube`, `MeasureTheory.openLatticeCubeShift`, `MeasureTheory.openLatticeCubeCenter`, `MeasureTheory.isOpen_openLatticeCube`, `MeasureTheory.convex_openLatticeCube`, `MeasureTheory.isBounded_openLatticeCube`, `MeasureTheory.isLipschitzDomain_openLatticeCube`, `MeasureTheory.pairwise_disjoint_openLatticeCube`, `MeasureTheory.volume_sdiff_iUnion_openLatticeCube_eq_zero`, `MeasureTheory.lintegral_eq_tsum_openLatticeCube`, `MeasureTheory.tsum_openLatticeCube_prod_lintegral_le`, `MeasureTheory.openLatticeCube_subset_ball`.
- `MeasureTheory.exists_disjoint_linearIsometry_balls`.
- `MeasureTheory.exists_subseq_tendsto_L1_of_bounded_fractionalGagliardo`.

**Literature-linked results**

- *theorem, close match* — Lipschitz-domain property of bounded convex sets, lattice-cube measure partitions, and interior L1 precompactness via fractional difference quotients. (24 declarations; Di Nezza, Palatucci & Valdinoci 2011; Fernández Bonder & Salort 2019)

**Sources**: [Maz'ya 2011](https://doi.org/10.1007/978-3-642-15564-2), *Sobolev Spaces*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Di Nezza, Palatucci & Valdinoci 2011](https://doi.org/10.1016/j.bulsci.2011.12.004), *Hitchhiker's guide to the fractional Sobolev spaces*; [Fernández Bonder & Salort 2019](https://doi.org/10.1016/j.jfa.2019.04.003), *Fractional order Orlicz-Sobolev spaces*


### Compactly Supported Functions, Interior Precompactness, and `C¹` / `(S_+)` Calculus

`PaperLib.Analysis.MusielakSobolev.FractionalCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MusielakSobolev/FractionalCalculus.lean) · 25 public theorems · 5 definitions · 1,296 lines

Calculus and compactness infrastructure for `FractionalMusielakSobolev d s G Ω`:

1. **Compactly supported Lipschitz and `C^n` membership (`\label{prop:ms-fc-lipschitz}`)**: every compactly supported Lipschitz (or `C^n`, `n ≠ 0`) function lies in `FractionalMusielakSobolev d s G Ω` under uniform scaling `(0 < ℓ ≤ m)` and `(ℬ_f)`.
2. **Interior `L¹` precompactness and slow-growth Vitali convergence (`\label{prop:ms-fc-compact}`)**: extraction of `L¹`-convergent subsequences from bounded families in `FractionalMusielakSobolev d s G Ω` on bounded open sets, and strong Musielak--Orlicz norm convergence under `EssentialSlowGrowthOn`.
3. **Global `C¹` regularity and unconditional `(S_+)` convergence (`\label{thm:ms-fc-c1-splus}`)**: `ContDiff ℝ 1` differentiability of `fracGagliardoIntegral` and `jointModular` with derivatives `fracGagliardoFDeriv` and `jointModularFDeriv`, unconditional `(S_+)` seminorm convergence, and unconditional `(S_+)` strong convergence for `jointModularFDeriv`.

**Public declarations** (extracted from source; the module docstring lists none)

`memFractionalMusielakSobolev_of_lipschitzWith_of_hasCompactSupport`, `memFractionalMusielakSobolev_of_contDiff_of_hasCompactSupport`, `FractionalMusielakSobolev.exists_subseq_tendsto_L1`, `tendsto_musielakLuxemburgNorm_sub_zero_of_ae_of_essentialSlowGrowthOn`, `tendsto_musielakLuxemburgNorm_zero_of_ae_of_essentialSlowGrowthOn`, `fracGagliardoFDeriv`, `fracGagliardoFDeriv_apply`, `fracGagliardoFDeriv_zero`, `continuous_fracGagliardoFDeriv`, `hasFDerivAt_fracGagliardoIntegral`, `differentiable_fracGagliardoIntegral`, `fderiv_fracGagliardoIntegral`, `contDiff_one_fracGagliardoIntegral`, `diagModularFDeriv`, `diagModularFDeriv_apply`, `diagModularFDeriv_zero`, `continuous_diagModularFDeriv`, `jointModularFDeriv`, `jointModularFDeriv_apply`, `jointModularFDeriv_zero`, `continuous_jointModularFDeriv`, `hasFDerivAt_jointModular`, `differentiable_jointModular`, `fderiv_jointModular`, `contDiff_one_jointModular`, `tendsto_diffQuotOrlicz_of_weak_tendsto_of_limsup_fracGagliardoFDeriv_le_zero`, `tendsto_of_weak_tendsto_of_limsup_jointModularFDeriv_le_zero`, `tendsto_of_weak_tendsto_of_limsup_fracGagliardoFDeriv_le_zero_of_tendsto_toMusielakOrlicz`

**Literature-linked results**

- *theorem, close match* — Compactly supported Lipschitz membership, Vitali modular convergence under slow growth, C1 modular differentiability, and strict (S+) monotonicity. (25 declarations; Fernández Bonder & Salort 2019; de Albuquerque, de Assis, Carvalho & Salort 2023; Azroul, Benkirane, Shimi & Srati 2020)

**Sources**: [Harjulehto & Hästö 2019](https://doi.org/10.1007/978-3-030-15100-3), *Orlicz Spaces and Generalized Orlicz Spaces*; [Chlebicka, Gwiazda, Świerczewska-Gwiazda & Wróblewska-Kamińska 2021](https://doi.org/10.1007/978-3-030-88856-5), *Partial Differential Equations in Anisotropic Musielak-Orlicz Spaces*; [Fernández Bonder & Salort 2019](https://doi.org/10.1016/j.jfa.2019.04.003), *Fractional order Orlicz-Sobolev spaces*; [de Albuquerque, de Assis, Carvalho & Salort 2023](https://doi.org/10.1007/s12220-023-01211-2), *On Fractional Musielak–Sobolev Spaces and Applications to Nonlocal Problems*; [Azroul, Benkirane, Shimi & Srati 2020](https://doi.org/10.1080/00036811.2020.1789601), *On a class of nonlocal problems in new fractional Musielak-Sobolev spaces*


### Fractional Musielak--Sobolev Conjugates

`PaperLib.Analysis.MusielakSobolev.FractionalConjugate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MusielakSobolev/FractionalConjugate.lean) · 52 public theorems · 7 definitions · 855 lines

Flags: 2 formalization caveats

Pointwise and spatial Donaldson--Trudinger fractional Sobolev conjugate $N$-functions in dimension `d ≥ 1` with fractional order `s > 0` (`s ∈ (0, 1)` in applications):

1. **Fractional conjugate exponent (`fracSobolevConjugateExp d s p`)**: `d * p / (d - s * p)`, reciprocal identity `(fracSobolevConjugateExp d s p)⁻¹ = p⁻¹ - s / d`, and strict monotonicity on `(0, d / s)`.
2. **Fractional Donaldson--Trudinger condition (`FracDonaldsonTrudinger`, `FracDonaldsonTrudingerOn`, `UniformFracDTZeroBoundOn`)**: local integrability on `(0, 1]` and divergence on `[1, ∞)` of `Φ⁻¹(τ) * τ ^ (-((d + s) / d))`, inverse conjugate `fracSobolevConjugateInv d s Φ`, and forward conjugate `fracSobolevConjugate d s Φ`, together with `IsNFunction` and `IsGenNFunction` stability (concavity of the inverse conjugate via `AntitoneOn.concaveOn_of_deriv` and convexity of epigraph via `convexOn_of_convex_epigraph`, without requiring scaling hypotheses).

**Public declarations** (extracted from source; the module docstring lists none)

`fracSobolevConjugateExp`, `fracSobolevConjugateExp_def`, `fracSobolevConjugateExp_zero`, `fracSobolevConjugateExp_pos`, `lt_fracSobolevConjugateExp`, `one_lt_fracSobolevConjugateExp`, `fracSobolevConjugateExp_strictMono`, `fracSobolevConjugateExp_mono`, `inv_fracSobolevConjugateExp_eq`, `fracConjugateIntegrand`, `fracConjugateIntegrand_def`, `FracDonaldsonTrudinger`, `fracDonaldsonTrudinger_iff`, `FracDonaldsonTrudingerOn`, `fracDonaldsonTrudingerOn_iff`, `FracDonaldsonTrudingerOn.mono`, `fracSobolevConjugateInv`, `fracSobolevConjugateInv_def`, `fracSobolevConjugateInv_zero`, `fracSobolevConjugateInv_neg`, `fracSobolevConjugateInv_abs`, `fracSobolevConjugateInv_of_nonneg`, `UniformFracDTZeroBoundOn`, `uniformFracDTZeroBoundOn_iff`, `UniformFracDTZeroBoundOn.mono`, `fracSobolevConjugate`, `fracSobolevConjugate_def`, `fracSobolevConjugate_zero`, `fracSobolevConjugate_neg`, `fracSobolevConjugate_even`, `fracSobolevConjugate_abs`, `IsNFunction.nFunctionInv_pos`, `continuousOn_fracConjugateIntegrand`, `fracConjugateIntegrand_nonneg`, `fracConjugateIntegrand_pos`, `intervalIntegrable_fracConjugateIntegrand`, `hasDerivAt_fracSobolevConjugateInv`, `concaveOn_fracSobolevConjugateInv`, `continuous_fracSobolevConjugateInv`, `fracSobolevConjugateInv_nonneg` …

**Literature-linked results**

- *theorem, close match* — N-function regularity, inverse integral formulas, and monotonicity properties of Donaldson-Trudinger fractional Orlicz-Sobolev conjugates. (52 declarations; Donaldson & Trudinger 1971; Cianchi 1996; Fernández Bonder & Salort 2019; Azroul, Benkirane, Shimi & Srati 2021)

**Sources**: [Harjulehto & Hästö 2019](https://doi.org/10.1007/978-3-030-15100-3), *Orlicz Spaces and Generalized Orlicz Spaces*; [Maz'ya 2011](https://doi.org/10.1007/978-3-642-15564-2), *Sobolev Spaces*; [Donaldson & Trudinger 1971](https://doi.org/10.1016/0022-1236(71)90018-8), *Orlicz-Sobolev spaces and imbedding theorems*; [Cianchi 1996](https://doi.org/10.1512/iumj.1996.45.1958), *A sharp embedding theorem for Orlicz-Sobolev spaces*; [Fernández Bonder & Salort 2019](https://doi.org/10.1016/j.jfa.2019.04.003), *Fractional order Orlicz-Sobolev spaces*; [Azroul, Benkirane, Shimi & Srati 2021](https://doi.org/10.1080/00036811.2021.1948019), *Embedding and extension results in fractional Musielak–Sobolev spaces*


### Fractional Musielak--Sobolev Spaces

`PaperLib.Analysis.MusielakSobolev.FractionalSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MusielakSobolev/FractionalSpace.lean) · 126 public theorems · 25 definitions · 1,488 lines

Flags: 2 formalization caveats

Canonical fractional Musielak--Sobolev Banach spaces `FractionalMusielakSobolev d s G Ω` ($W^{s, G_{x,y}}(\Omega)$) on Euclidean domains $\Omega \subseteq \mathbb{R}^d$, built from the two-point Gagliardo measure `fracGagliardoMeasure d Ω` and fractional difference quotient `fracDiffQuot s u`:

1. **Two-point Gagliardo measure and difference quotient (`\label{def:ms-fs-measure}`)**: `twoPointGagliardoKernel`, `fracGagliardoMeasure` (`SigmaFinite` and `IsSeparable`), off-diagonal Lebesgue integral identities, `fracDiffQuot`, and diagonal trace transfer (`uncurryTwoPoint`, `diagTrace`).
2. **Modulars, seminorms, and Banach space `FractionalMusielakSobolev` (`\label{def:ms-fs-space}`)**: `fracGagliardoModular`, `fracGagliardoIntegral`, `eFracGagliardoSeminorm`, `fracGagliardoSeminorm`, `MemFractionalMusielakSobolev`, the Banach space `FractionalMusielakSobolev d s G Ω`, closed graph embedding `graphCLM`, unconditional completeness, and Simonenko seminorm--modular bounds.
3. **Joint modular and joint Luxemburg norm (`\label{prop:ms-fs-joint}`)**: `eJointModular`, `jointModular`, `jointLuxemburgNorm` (`sInf` characterization, norm equivalence `1 / 2 * ‖u‖ ≤ jointLuxemburgNorm u ≤ 2 * ‖u‖`, unit-threshold Fatou attainment, and Simonenko modular--norm bounds).
4. **Separability, reflexivity, and weak sequential compactness (`\label{thm:ms-fs-refl}`)**: under uniform scaling `(ℓ, m)` (`1 < ℓ ≤ m`), `SecondCountableTopology`, `SeparableSpace`, `surjective_inclusionInDoubleDual`, and `exists_subseq_weak_tendsto`.

**Public declarations** (extracted from source; the module docstring lists none)

`uncurryTwoPoint`, `uncurryTwoPoint_def`, `uncurryTwoPoint_apply`, `twoPointNFunctionOfDensity`, `twoPointNFunctionOfDensity_def`, `uncurryTwoPoint_twoPointNFunctionOfDensity`, `diagTrace_twoPointNFunctionOfDensity`, `IsGenNFunction.diagTrace`, `IsGenNFunctionDensity.diagTrace`, `HasUniformScalingBoundsOn.diagTrace`, `HasUniformScalingBoundsOn.diagTrace_univ`, `UniformUnitBoundsOn.diagTrace`, `UniformUnitBoundsOn.diagTrace_univ`, `HasUniformSimonenkoBoundsOn.diagTrace_univ`, `twoPointGagliardoKernel`, `twoPointGagliardoKernel_def`, `twoPointGagliardoKernel_diag`, `twoPointGagliardoKernel_of_ne`, `twoPointGagliardoKernel_symm`, `measurable_twoPointGagliardoKernel`, `twoPointGagliardoKernel_ne_top`, `fracGagliardoMeasure`, `fracGagliardoMeasure_def`, `sigmaFinite_fracGagliardoMeasure`, `isSeparable_fracGagliardoMeasure`, `fracGagliardoMeasure_diag_eq_zero`, `fracGagliardoMeasure_mono`, `lintegral_fracGagliardoMeasure`, `lintegral_fracGagliardoMeasure_eq_setLIntegral`, `integral_fracGagliardoMeasure_eq_setIntegral`, `fracDiffQuot`, `fracDiffQuot_def`, `fracDiffQuot_diag`, `fracDiffQuot_zero`, `fracDiffQuot_add`, `fracDiffQuot_neg`, `fracDiffQuot_sub`, `fracDiffQuot_const_smul`, `abs_fracDiffQuot_abs_le`, `aestronglyMeasurable_fracDiffQuot` …

**Literature-linked results**

- *theorem, close match* — Banach-space completeness, isometric product embedding into Musielak-Orlicz spaces, reflexivity, and separability of fractional Musielak-Sobolev spaces. (126 declarations; Azroul, Benkirane, Shimi & Srati 2021; Fernández Bonder & Salort 2019; de Albuquerque, de Assis, Carvalho & Salort 2023)

**Sources**: [Harjulehto & Hästö 2019](https://doi.org/10.1007/978-3-030-15100-3), *Orlicz Spaces and Generalized Orlicz Spaces*; [Diening, Harjulehto, Hästö & Ruzicka 2011](https://doi.org/10.1007/978-3-642-18363-8), *Lebesgue and Sobolev Spaces with Variable Exponents*; [Azroul, Benkirane, Shimi & Srati 2021](https://doi.org/10.1080/00036811.2021.1948019), *Embedding and extension results in fractional Musielak–Sobolev spaces*; [Fernández Bonder & Salort 2019](https://doi.org/10.1016/j.jfa.2019.04.003), *Fractional order Orlicz-Sobolev spaces*; [Di Nezza, Palatucci & Valdinoci 2011](https://doi.org/10.1016/j.bulsci.2011.12.004), *Hitchhiker's guide to the fractional Sobolev spaces*; [de Albuquerque, de Assis, Carvalho & Salort 2023](https://doi.org/10.1007/s12220-023-01211-2), *On Fractional Musielak–Sobolev Spaces and Applications to Nonlocal Problems*


### Restriction, Lattice-Cube Splitting, and Translation Equivariance

`PaperLib.Analysis.MusielakSobolev.FractionalTranslation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MusielakSobolev/FractionalTranslation.lean) · 23 public theorems · 4 definitions · 725 lines

Domain-operation infrastructure for `FractionalMusielakSobolev d s G Ω`:

1. **Restriction and lattice-cube splitting (`\label{prop:ms-ft-restrict}`)**: continuous linear restriction `FractionalMusielakSobolev.restrict` for `U ⊆ Ω`, modular/norm monotonicity, and countable `tsum` decompositions over `openLatticeCube d r z`.
2. **Translation equivariance (`\label{prop:ms-ft-translate}`)**: `translateTwoPoint`, linear isometric equivalences `MusielakOrliczSpace.translateEquiv` and `FractionalMusielakSobolev.translateEquiv` from `v +ᵥ Ω` to `Ω`, and transfer of scaling, unit, and `(A1)` bounds.

**Public declarations** (extracted from source; the module docstring lists none)

`restrict`, `coeFn_restrict`, `norm_restrict_le`, `eJointModular_restrict_le`, `jointLuxemburgNorm_restrict_le`, `jointModular_restrict_le`, `tsum_eJointModular_restrict_openLatticeCube_le`, `summable_and_tsum_jointModular_restrict_openLatticeCube_le`, `tsum_genMusielakModular_openLatticeCube_eq`, `tsum_musielakIntegral_openLatticeCube_eq`, `translateTwoPoint`, `translateTwoPoint_def`, `translateTwoPoint_apply`, `diagTrace_translateTwoPoint`, `IsGenNFunction.translate`, `IsGenNFunction.translateTwoPoint`, `HasUniformScalingBoundsOn.translateTwoPoint`, `HasUniformScalingBoundsOn.translateTwoPoint_univ`, `UniformUnitBoundsOn.translateTwoPoint`, `UniformUnitBoundsOn.translateTwoPoint_univ`, `TwoPointA1.translateTwoPoint`, `TwoPointA1.mono`, `MusielakOrliczSpace.translateEquiv`, `MusielakOrliczSpace.coeFn_translateEquiv`, `translateEquiv`, `coeFn_translateEquiv`, `jointLuxemburgNorm_translateEquiv`

**Literature-linked results**

- *theorem, close match* — Subdomain modular monotonicity, countable lattice-cube modular decompositions, and isometric translation equivariance. (23 declarations; Azroul, Benkirane, Shimi & Srati 2021; Fernández Bonder & Salort 2019)

**Sources**: [Harjulehto & Hästö 2019](https://doi.org/10.1007/978-3-030-15100-3), *Orlicz Spaces and Generalized Orlicz Spaces*; [Diening, Harjulehto, Hästö & Ruzicka 2011](https://doi.org/10.1007/978-3-642-18363-8), *Lebesgue and Sobolev Spaces with Variable Exponents*; [Azroul, Benkirane, Shimi & Srati 2021](https://doi.org/10.1080/00036811.2021.1948019), *Embedding and extension results in fractional Musielak–Sobolev spaces*; [Fernández Bonder & Salort 2019](https://doi.org/10.1016/j.jfa.2019.04.003), *Fractional order Orlicz-Sobolev spaces*


### Pratt's Lemma, Convexity-Scaling Bounds, and Musielak Brézis--Lieb Convergence

`PaperLib.Analysis.MusielakSobolev.MusielakBrezisLieb` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MusielakSobolev/MusielakBrezisLieb.lean) · 6 public theorems · 0 definitions · 585 lines

Measure-theoretic and modular convergence tools for generalized $N$-functions `Φ : X → ℝ → ℝ` and Musielak--Orlicz spaces `MusielakOrliczSpace E Φ μ`:

1. `pratt_tendsto_integral`: Pratt's generalized dominated convergence lemma with moving majorants.
2. `musielak_add_sub_le_eps`: convexity-scaling ε-growth inequality under uniform scaling `(ℓ, m)`.
3. `tendsto_integral_abs_musielak_sub`, `tendsto_integral_musielak_sub`, and `MusielakOrliczSpace.tendsto_of_ae_of_tendsto_musielakIntegral`: the Musielak--Orlicz Brézis--Lieb theorem upgrading a.e. convergence and modular convergence to norm/modular convergence of `u n - u₀`.
4. `tendsto_musielakIntegral_of_tendsto`: continuity of `musielakIntegral Φ · μ` on `MusielakOrliczSpace E Φ μ` under uniform scaling `(ℓ, m)`.

**Public declarations** (extracted from source; the module docstring lists none)

`pratt_tendsto_integral`, `musielak_add_sub_le_eps`, `tendsto_integral_abs_musielak_sub`, `tendsto_integral_musielak_sub`, `tendsto_musielakIntegral_of_tendsto`, `MusielakOrliczSpace.tendsto_of_ae_of_tendsto_musielakIntegral`

**Literature-linked results**

- *theorem, exact match* — Pratt's moving-majorant convergence theorem, Delta2 epsilon-convexity bounds, and Brezis-Lieb modular and norm convergence in Musielak-Orlicz spaces. (6 declarations; Pratt 1960; Brézis & Lieb 1983; Fernández Bonder & Salort 2019)

**Sources**: [Harjulehto & Hästö 2019](https://doi.org/10.1007/978-3-030-15100-3), *Orlicz Spaces and Generalized Orlicz Spaces*; [Musielak 1983](https://doi.org/10.1007/bfb0072210), *Orlicz Spaces and Modular Spaces*; [Pratt 1960](https://doi.org/10.1214/aoms/1177705988), *On Interchanging Limits and Integrals*; [Brézis & Lieb 1983](https://doi.org/10.1090/s0002-9939-1983-0699419-3), *A Relation Between Pointwise Convergence of Functions and Convergence of Functionals*; [Fernández Bonder & Salort 2019](https://doi.org/10.1016/j.jfa.2019.04.003), *Fractional order Orlicz-Sobolev spaces*


### Separability, Nemytskii Flux Continuity, `C^1` Modular Calculus, and `(S_+)` Monotonicity

`PaperLib.Analysis.MusielakSobolev.MusielakCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MusielakSobolev/MusielakCalculus.lean) · 20 public theorems · 2 definitions · 946 lines

Separability of Bochner Musielak--Orlicz spaces, continuity of the scalar Nemytskii flux operator, global `C^1` Fréchet differentiability of the Musielak modular integral, and unconditional `(S_+)` monotonicity of its Fréchet derivative:

1. **Separability (`\label{thm:ms-calc-separable}`)**: for `σ`-finite separable `μ`, separable `E`, and uniform scaling `(ℓ, m)` (`0 < ℓ ≤ m`), `MusielakOrliczSpace E Φ μ` is separable (`MusielakOrliczSpace.separableSpace_of_uniformScalingBounds`, `MusielakOrliczSpace.separableSpace_rpow_var`).
2. **Nemytskii flux and `C^1` modular calculus (`\label{def:ms-calc-flux}`, `\label{thm:ms-calc-c1}`)**: for a generalized $N$-function density `a` with uniform Simonenko bounds `(ℓ, m)` (`1 < ℓ ≤ m`) and `Φ = genNFunctionOfDensity a`, `musielakFluxMap` is continuous (`continuous_musielakFluxMap`) and `musielakIntegral Φ · μ` is globally `C^1` (`hasFDerivAt_musielakIntegral`, `contDiff_one_musielakIntegral`, `contDiff_one_musielakIntegral_rpow_var`) with derivative `musielakModularFDeriv`.
3. **Strict monotonicity and `(S_+)` (`\label{thm:ms-calc-splus}`)**: `musielakModularFDeriv` is strictly monotone (`musielakModularFDeriv_sub_apply_sub_eq_zero_iff`) and satisfies `(S_+)` on arbitrary measure spaces (`tendsto_of_limsup_musielakModularFDeriv_sub_le_zero`, `tendsto_of_weak_tendsto_of_limsup_musielakModularFDeriv_le_zero`).

**Public declarations** (extracted from source; the module docstring lists none)

`MusielakOrliczSpace.separableSpace_of_uniformScalingBounds`, `musielakFluxMap`, `coeFn_musielakFluxMap`, `musielakFluxMap_zero`, `musielakFluxMap_neg`, `musielakIntegral_musielakFluxMap_le`, `continuous_musielakFluxMap`, `musielakModularFDeriv`, `musielakModularFDeriv_apply`, `musielakModularFDeriv_zero`, `continuous_musielakModularFDeriv`, `hasFDerivAt_musielakIntegral`, `differentiable_musielakIntegral`, `fderiv_musielakIntegral`, `contDiff_one_musielakIntegral`, `musielakModularFDeriv_sub_apply_sub_nonneg`, `musielakModularFDeriv_sub_apply_sub_eq_zero_iff`, `tendsto_of_limsup_musielakModularFDeriv_sub_le_zero`, `tendsto_of_weak_tendsto_of_limsup_musielakModularFDeriv_le_zero`, `MusielakOrliczSpace.separableSpace_rpow_var`, `isGenNFunctionDensity_rpow_var`, `contDiff_one_musielakIntegral_rpow_var`

**Literature-linked results**

- *theorem, close match* — Separability under uniform scaling, continuity of the Nemytskii flux operator, global C1 modular differentiability, and (S+) monotonicity. (20 declarations; Fernández Bonder & Salort 2019; de Albuquerque, de Assis, Carvalho & Salort 2023; Fan 2011)

**Sources**: [Harjulehto & Hästö 2019](https://doi.org/10.1007/978-3-030-15100-3), *Orlicz Spaces and Generalized Orlicz Spaces*; [Chlebicka, Gwiazda, Świerczewska-Gwiazda & Wróblewska-Kamińska 2021](https://doi.org/10.1007/978-3-030-88856-5), *Partial Differential Equations in Anisotropic Musielak-Orlicz Spaces*; [Fernández Bonder & Salort 2019](https://doi.org/10.1016/j.jfa.2019.04.003), *Fractional order Orlicz-Sobolev spaces*; [de Albuquerque, de Assis, Carvalho & Salort 2023](https://doi.org/10.1007/s12220-023-01211-2), *On Fractional Musielak–Sobolev Spaces and Applications to Nonlocal Problems*; [Fan 2011](https://doi.org/10.1016/j.na.2011.09.045), *An imbedding theorem for Musielak–Sobolev spaces*


### Musielak--Orlicz Duality, Radon--Nikodym Riesz Representation, and Reflexivity

`PaperLib.Analysis.MusielakSobolev.MusielakDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MusielakSobolev/MusielakDuality.lean) · 10 public theorems · 6 definitions · 1,153 lines

Bilinear duality, Radon--Nikodym representation of continuous linear functionals, reflexivity, and weak sequential compactness for Musielak--Orlicz Banach spaces `MusielakOrliczSpace E Φ μ`:

1. **Duality pairing and unconditional injectivity**: the continuous bilinear pairing `MusielakOrliczSpace.dualityPairing` (`‖dualityPairing u v‖ ≤ 2 * ‖u‖ * ‖v‖`) and canonical map `MusielakOrliczSpace.dualityCLM : L^Φ(μ; E) →L[ℝ] StrongDual ℝ (L^{\tilde{Φ}}(μ; E))`, proved injective on any `σ`-finite measure space without scaling or finite-dimensionality assumptions (`MusielakOrliczSpace.dualityCLM_injective`).
2. **Radon--Nikodym Riesz representation**: under `[FiniteDimensional ℝ E]`, `[SigmaFinite μ]`, and uniform scaling bounds `(ℓ, m)` (`1 < ℓ ≤ m`), every continuous linear functional `Λ` on `L^{\tilde{Φ}}(μ; E)` is represented by a unique `u ∈ L^Φ(μ; E)` with `‖u‖ ≤ ‖Λ‖` (`MusielakOrliczSpace.exists_dualityCLM_eq`).
3. **Isometric congruence, reflexivity, and weak sequential compactness**: isometric equivalence under kernel equality (`MusielakOrliczSpace.congrEquiv`), surjectivity of the canonical double dual inclusion (`MusielakOrliczSpace.surjective_inclusionInDoubleDual`), and weak sequential compactness of norm-bounded sequences (`MusielakOrliczSpace.exists_subseq_weak_tendsto`).

**Public declarations** (extracted from source; the module docstring lists none)

`MusielakOrliczSpace.dualityPairing`, `MusielakOrliczSpace.dualityPairing_apply`, `MusielakOrliczSpace.dualityCLM`, `MusielakOrliczSpace.dualityCLM_apply`, `MusielakOrliczSpace.norm_dualityCLM_le`, `MusielakOrliczSpace.dualityCLM_injective`, `MusielakOrliczSpace.exists_dualityCLM_eq`, `MusielakOrliczSpace.congrEquiv`, `MusielakOrliczSpace.coeFn_congrEquiv`, `MusielakOrliczSpace.coeFn_congrEquiv_symm`, `MusielakOrliczSpace.surjective_inclusionInDoubleDual`, `MusielakOrliczSpace.exists_subseq_weak_tendsto`, `MusielakOrliczSpace.surjective_inclusionInDoubleDual_rpow_var`

**Literature-linked results**

- *theorem, close match* — Radon-Nikodym representation of continuous linear functionals, reflexivity, and Eberlein-Smulian weak sequential compactness for Musielak-Orlicz spaces. (10 declarations; Fan 2011; Fernández Bonder & Salort 2019)

**Sources**: [Harjulehto & Hästö 2019](https://doi.org/10.1007/978-3-030-15100-3), *Orlicz Spaces and Generalized Orlicz Spaces*; [Musielak 1983](https://doi.org/10.1007/bfb0072210), *Orlicz Spaces and Modular Spaces*; [Fan 2011](https://doi.org/10.1016/j.na.2011.09.045), *An imbedding theorem for Musielak–Sobolev spaces*; [Fernández Bonder & Salort 2019](https://doi.org/10.1016/j.jfa.2019.04.003), *Fractional order Orlicz-Sobolev spaces*


### Generalized $N$-Functions, Musielak Domination, and Two-Point `(A1)` Regularity

`PaperLib.Analysis.MusielakSobolev.MusielakFunction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MusielakSobolev/MusielakFunction.lean) · 68 public theorems · 17 definitions · 1,291 lines

Flags: 1 formalization caveat

Spatial- and two-point-dependent Krasnosel'skii--Rutickii $N$-functions on measurable spaces `(X, Σ)` and open domains `Ω ⊆ EuclideanSpace ℝ (Fin d)` (`d ≥ 1`), building directly on the pointwise real $N$-function API in `PaperLib.MeasureTheory.Function.NFunction`:

1. **Generalized $N$-functions & densities (`IsGenNFunction`, `IsGenNFunctionDensity`)**: measurable families `Φ : X → ℝ → ℝ`, density-generated families `genNFunctionOfDensity`, flux `genFlux`, Carathéodory superposition measurability, uniform Simonenko/scaling/unit bounds on `S ⊆ X`, and symmetric two-point families `IsSymTwoPointNFunction` with diagonal trace `diagTrace`.
2. **Duality, reversed conjugate indices, and uniform Orlicz minorants**: Legendre--Fenchel complements `genComplement`, involutivity `genComplement_genComplement`, uniform scaling with reversed exponents `m / (m - 1) ≤ ℓ / (ℓ - 1)`, uniform unit bounds for complements, and explicit spatially independent minorants `uniformMinorant`.
3. **Musielak domination and growth comparisons**: uniform domination `UniformDomOn`, essentially slower growth at infinity `EssentialSlowGrowthOn`, near-zero vanishing `UniformVanishAtZeroOn`, and near-zero boundedness `UniformBoundedAtZeroOn`.
4. **Harjulehto--Hästö condition `(A1)` (`TwoPointA1`) & benchmark families**: homogeneous Orlicz, log-Hölder variable exponent, and `α`-Hölder double phase (`q / p ≤ 1 + α / d`), plus positive and negative witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`IsGenNFunction`, `isGenNFunction_iff`, `IsGenNFunction.measurable_eval`, `IsGenNFunction.isNFunction`, `IsGenNFunction.measurable_uncurry`, `IsGenNFunction.measurable_comp`, `IsGenNFunction.aestronglyMeasurable_comp`, `IsNFunction.isGenNFunction_const`, `IsGenNFunction.const_mul`, `genNFunctionOfDensity`, `genNFunctionOfDensity_def`, `genNFunctionOfDensity_apply`, `genFlux`, `genFlux_def`, `genFlux_zero`, `genFlux_neg`, `genFlux_of_ne_zero`, `genFlux_of_pos`, `IsGenNFunctionDensity`, `isGenNFunctionDensity_iff`, `IsGenNFunctionDensity.measurable_eval`, `IsGenNFunctionDensity.isNFunctionDensity`, `IsGenNFunctionDensity.strictMonoOn_mul`, `IsGenNFunctionDensity.isGenNFunction`, `IsGenNFunctionDensity.continuous_flux`, `IsGenNFunctionDensity.hasDerivAt`, `IsGenNFunctionDensity.measurable_flux_eval`, `IsGenNFunctionDensity.aestronglyMeasurable_flux_comp`, `IsGenNFunctionDensity.strictMono_flux`, `HasUniformSimonenkoBoundsOn`, `hasUniformSimonenkoBoundsOn_iff`, `HasUniformScalingBoundsOn`, `hasUniformScalingBoundsOn_iff`, `HasUniformScalingBoundsOn.mono`, `HasUniformSimonenkoBoundsOn.hasUniformScalingBoundsOn`, `genComplement`, `genComplement_def`, `genComplement_apply`, `UniformUnitBoundsOn`, `uniformUnitBoundsOn_iff` …

**Literature-linked results**

- *theorem, close match* — Caratheodory measurability, Young's inequality, conjugate scaling duality, and two-point (A1) stability for generalized N-functions. (68 declarations; Azroul, Benkirane, Shimi & Srati 2021; Fan 2011; Fernández Bonder & Salort 2019)

**Sources**: [Harjulehto & Hästö 2019](https://doi.org/10.1007/978-3-030-15100-3), *Orlicz Spaces and Generalized Orlicz Spaces*; [Diening, Harjulehto, Hästö & Ruzicka 2011](https://doi.org/10.1007/978-3-642-18363-8), *Lebesgue and Sobolev Spaces with Variable Exponents*; [Azroul, Benkirane, Shimi & Srati 2021](https://doi.org/10.1080/00036811.2021.1948019), *Embedding and extension results in fractional Musielak–Sobolev spaces*; [Fan 2011](https://doi.org/10.1016/j.na.2011.09.045), *An imbedding theorem for Musielak–Sobolev spaces*; [Fernández Bonder & Salort 2019](https://doi.org/10.1016/j.jfa.2019.04.003), *Fractional order Orlicz-Sobolev spaces*


