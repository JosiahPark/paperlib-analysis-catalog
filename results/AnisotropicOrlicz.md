# Anisotropic Orlicz

Area `PaperLib.Analysis.AnisotropicOrlicz` of DeepMind's PaperLib: 9 modules, 290 public theorems, 44 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Duality` | 10 | Duality and Dual Norm Characterization in Anisotropic Orlicz Spaces |
| `GFunction` | 75 | Anisotropic Trudinger $G$-Functions, Fenchel Conjugates, and $\Delta_2$-Conditions |
| `Separability` | 1 | Separability of $E^\phi$ on Bounded Intervals |
| `SobolevCompactness` | 9 | Periodic Anisotropic Orlicz–Sobolev Subspaces and Uniform Compactness |
| `SobolevInterval` | 51 | Anisotropic Orlicz–Sobolev Spaces on Intervals and Poincaré–Wirtinger Inequality |
| `Space` | 70 | Anisotropic Orlicz–Luxemburg Banach Spaces, Hölder Duality, and $L^1$ Embedding |
| `SymplecticGFunction` | 61 | Symplectic and Semi-Symplectic Trudinger $G$-Functions |
| `SymplecticSobolev` | 11 | Symplectic Orlicz Embeddings and Quadratic Form Lower Bounds |
| `WeakStarCompactness` | 2 | Sequential Weak-Star Compactness in Dual Anisotropic Orlicz Spaces |

### Duality and Dual Norm Characterization in Anisotropic Orlicz Spaces

`PaperLib.Analysis.AnisotropicOrlicz.Duality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/AnisotropicOrlicz/Duality.lean) · 10 public theorems · 3 definitions · 775 lines

The finite-element submodule `E^φ` of bounded measurable functions in `AnisoOrliczSpace E φ μ` (`anisoOrliczFiniteSubmodule`), its coincidence with the full space under the anisotropic $\Delta_2$-condition, finiteness of the conjugate Trudinger $G$-function when both `φ` and `realGConj φ` are finite-valued $G$-functions, Ruf's dual Luxemburg norm characterization of `AnisoOrliczSpace E (realGConj φ) μ` via pairings against `MemLp · ∞ μ` test functions, and norm equivalence on periodic anisotropic Orlicz–Sobolev spaces `AnisoOrliczSobolevPeriodic E φ T`.

**Main declarations**

- `MeasureTheory.anisoOrliczFiniteSubmodule`, `MeasureTheory.anisoOrliczFiniteSubmodule_def`, `MeasureTheory.memAnisoOrlicz_of_memLp_top`, `MeasureTheory.mem_anisoOrliczFiniteSubmodule_of_memLp_top`, `MeasureTheory.mem_anisoOrliczFiniteSubmodule_iff`, `MeasureTheory.anisoOrliczFiniteSubmodule_eq_top_of_delta2`, `MeasureTheory.anisoOrliczFiniteSubmodule_half_norm_sq_eq_top`.
- `MeasureTheory.gConj_ne_top_of_isRealGFunction_realGConj`, `MeasureTheory.memAnisoOrlicz_realGConj_of_abs_integral_inner_le`, `MeasureTheory.anisoLuxemburgNorm_realGConj_le_of_abs_integral_inner_le`.
- `MeasureTheory.anisoOrliczSobolevPeriodic_norm_equiv`.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Duality and Dual Norm Characterization in Anisotropic Orlicz Spaces. (10 declarations; Donaldson & Trudinger 1971; Gossez 1982; Ahmida, Chlebicka, Gwiazda & Youssfi 2018)

**Sources**: [Musielak 1983](https://doi.org/10.1007/bfb0072210), *Orlicz Spaces and Modular Spaces*; [Diening, Harjulehto, Hästö & Ruzicka 2011](https://doi.org/10.1007/978-3-642-18363-8), *Lebesgue and Sobolev Spaces with Variable Exponents*; [Donaldson & Trudinger 1971](https://doi.org/10.1016/0022-1236(71)90018-8), *Orlicz-Sobolev spaces and imbedding theorems*; [Gossez 1982](https://doi.org/10.4064/sm-74-1-17-24), *Some approximation properties in Orlicz-Sobolev spaces*; [Ahmida, Chlebicka, Gwiazda & Youssfi 2018](https://doi.org/10.1016/j.jfa.2018.05.015), *Gossez's approximation theorems in Musielak–Orlicz–Sobolev spaces*


### Anisotropic Trudinger $G$-Functions, Fenchel Conjugates, and $\Delta_2$-Conditions

`PaperLib.Analysis.AnisotropicOrlicz.GFunction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/AnisotropicOrlicz/GFunction.lean) · 75 public theorems · 7 definitions · 946 lines

Extended-valued (`E → EReal`) and finite-valued (`E → ℝ`) anisotropic Trudinger $G$-functions on a real inner product space `E`, their Legendre–Fenchel complementary functions `gConj` and `realGConj`, elementary properties (P1)–(P5), biconjugation and conjugation stability, the anisotropic $\Delta_2$-condition, and canonical radial and quadratic witnesses.

**Main declarations**

- `MeasureTheory.IsGFunction`, `isGFunction_def`, `isGFunction_iff`, and projections (`nonneg`, `convex_epigraph`, `tendsto_cobounded`, `map_zero`, `map_neg`, `exists_bdd_nhds_zero`, `lowerSemicontinuous`, `ne_bot`, `smul_le_of_le_one`).
- `MeasureTheory.IsRealGFunction`, `isRealGFunction_def`, `isRealGFunction_iff`, `isRealGFunction_of_convexOn`, `IsRealGFunction.continuous`, `IsRealGFunction.isGFunction`, `IsRealGFunction.bddAbove_closedBall`, `IsRealGFunction.bddAbove_ball`.
- `MeasureTheory.gConj`, `gConj_def`, `gConj_apply`, `MeasureTheory.realGConj`, `realGConj_def`, `realGConj_apply`.
- Properties (P1)–(P5): `IsGFunction.smul_add_smul_le`, `IsRealGFunction.smul_add_smul_le`, `inner_le_add_gConj`, `IsGFunction.inner_le_add_gConj`, `IsRealGFunction.inner_le_add_gConj`, `mem_subdifferential_iff_inner_eq_add_gConj`, `IsGFunction.mem_subdifferential_gConj_iff`, `IsRealGFunction.mem_subdifferential_iff_inner_eq_add_realGConj`, `IsRealGFunction.mem_subdifferential_gConj_iff`, `IsGFunction.inner_le_two_smul_of_mem_subdifferential`, `IsRealGFunction.inner_gradient_le_two_smul`, `IsRealGFunction.inner_gradient_nonneg`, `IsGFunction.exists_pos_mul_norm_le_add_one`, `IsRealGFunction.exists_pos_mul_norm_le_add_one`.
- Conjugation stability & biconjugation: `IsGFunction.gConj_gConj`, `IsGFunction.gConj`, `IsRealGFunction.gConj_ne_top_iff_superlinear`, `IsRealGFunction.coe_realGConj_of_superlinear`, `IsRealGFunction.realGConj_of_superlinear`, `IsRealGFunction.realGConj_realGConj_of_superlinear`, `IsRealGFunction.differentiableAt_zero_gConj_pos`.
- $\Delta_2$-theory: `SatisfiesAnisoDelta2`, `SatisfiesRealAnisoDelta2`, `SatisfiesGlobalAnisoDelta2`, `SatisfiesAnisoDelta2.ne_top_of_isGFunction`, `IsRealGFunction.superlinear_of_realGConj_delta2`, `IsRealGFunction.realGConj_of_gConj_delta2`, `IsRealGFunction.satisfiesRealAnisoDelta2_realGConj`, `SatisfiesRealAnisoDelta2.smul_le`, `satisfiesRealAnisoDelta2_iff_exterior_of_pos`, `not_satisfiesRealAnisoDelta2_flatBall`.
- Witnesses: `IsNFunction.isRealGFunction_comp_norm`, `isRealGFunction_half_norm_sq`, `differentiable_half_norm_sq`, `gConj_half_norm_sq`, `realGConj_half_norm_sq`, `satisfiesGlobalAnisoDelta2_half_norm_sq`.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Anisotropic Trudinger G-Functions, Fenchel Conjugates, and Delta_2-Conditions. (25 declarations; Chmara & Maksymiuk 2017; Donaldson & Trudinger 1971; Chlebicka, Gwiazda & Zatorska-Goldstein 2018)
- *theorem, close match* — Theorems proved under standard Lean axioms in Anisotropic Trudinger G-Functions, Fenchel Conjugates, and Delta_2-Conditions. (25 declarations; Chmara & Maksymiuk 2017; Donaldson & Trudinger 1971; Chlebicka, Gwiazda & Zatorska-Goldstein 2018)
- *theorem, close match* — Theorems proved under standard Lean axioms in Anisotropic Trudinger G-Functions, Fenchel Conjugates, and Delta_2-Conditions. (25 declarations; Chmara & Maksymiuk 2017; Donaldson & Trudinger 1971; Chlebicka, Gwiazda & Zatorska-Goldstein 2018)

**Sources**: [Musielak 1983](https://doi.org/10.1007/bfb0072210), *Orlicz Spaces and Modular Spaces*; [Diening, Harjulehto, Hästö & Ruzicka 2011](https://doi.org/10.1007/978-3-642-18363-8), *Lebesgue and Sobolev Spaces with Variable Exponents*; [Chmara & Maksymiuk 2017](https://doi.org/10.1016/j.jmaa.2017.07.032), *Anisotropic Orlicz–Sobolev spaces of vector valued functions and Lagrange equations*; [Donaldson & Trudinger 1971](https://doi.org/10.1016/0022-1236(71)90018-8), *Orlicz-Sobolev spaces and imbedding theorems*; [Chlebicka, Gwiazda & Zatorska-Goldstein 2018](https://doi.org/10.1016/j.jde.2018.07.020), *Well-posedness of parabolic equations in the non-reflexive and anisotropic Musielak–Orlicz spaces in the class of renormalized solutions*


### Separability of $E^\phi$ on Bounded Intervals

`PaperLib.Analysis.AnisotropicOrlicz.Separability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/AnisotropicOrlicz/Separability.lean) · 1 public theorems · 5 definitions · 895 lines

Separability of `anisoOrliczFiniteSubmodule E φ (volume.restrict (Ioo 0 T))` for finite-dimensional `E` and `0 < T` via rational-endpoint step functions taking values in a countable dense sequence.

**Main declarations**

- `MeasureTheory.separableSpace_anisoOrliczFiniteSubmodule_Ioo`.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Separability of E^phi on Bounded Intervals. (1 declaration; Gossez 1982; Ahmida, Chlebicka, Gwiazda & Youssfi 2018; Donaldson & Trudinger 1971)

**Sources**: [Musielak 1983](https://doi.org/10.1007/bfb0072210), *Orlicz Spaces and Modular Spaces*; [Diening, Harjulehto, Hästö & Ruzicka 2011](https://doi.org/10.1007/978-3-642-18363-8), *Lebesgue and Sobolev Spaces with Variable Exponents*; [Gossez 1982](https://doi.org/10.4064/sm-74-1-17-24), *Some approximation properties in Orlicz-Sobolev spaces*; [Ahmida, Chlebicka, Gwiazda & Youssfi 2018](https://doi.org/10.1016/j.jfa.2018.05.015), *Gossez's approximation theorems in Musielak–Orlicz–Sobolev spaces*; [Donaldson & Trudinger 1971](https://doi.org/10.1016/0022-1236(71)90018-8), *Orlicz-Sobolev spaces and imbedding theorems*


### Periodic Anisotropic Orlicz–Sobolev Subspaces and Uniform Compactness

`PaperLib.Analysis.AnisotropicOrlicz.SobolevCompactness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/AnisotropicOrlicz/SobolevCompactness.lean) · 9 public theorems · 2 definitions · 531 lines

Closed periodic (`AnisoOrliczSobolevPeriodic`) and zero-mean periodic (`AnisoOrliczSobolevPeriodicZero`) subspaces of `W^{1,φ}([0, T], E)`, equivalence of the full Sobolev norm with the derivative Luxemburg norm on `AnisoOrliczSobolevPeriodicZero`, Arzelà–Ascoli uniform sequential compactness of norm-bounded sequences in `W^{1,φ}([0, T], E)` for superlinear $G$-functions (and in particular for `realGConj G`), and concrete nontriviality witnesses.

**Main declarations**

- `MeasureTheory.AnisoOrliczSobolevPeriodic`, `MeasureTheory.mem_anisoOrliczSobolevPeriodic_iff`, `MeasureTheory.isClosed_anisoOrliczSobolevPeriodic`.
- `MeasureTheory.AnisoOrliczSobolevPeriodicZero`, `MeasureTheory.mem_anisoOrliczSobolevPeriodicZero_iff`, `MeasureTheory.isClosed_anisoOrliczSobolevPeriodicZero`.
- `MeasureTheory.anisoOrliczSobolevPeriodicZero_norm_equiv`.
- `MeasureTheory.anisoOrliczSobolev_tendsto_uniform_subseq`, `MeasureTheory.anisoOrliczSobolev_tendsto_uniform_subseq_conj`.
- `MeasureTheory.nontrivial_anisoOrliczSobolevPeriodicZero_quadratic`, `MeasureTheory.nontrivial_anisoOrliczSobolevPeriodic_const`.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Periodic Anisotropic Orlicz–Sobolev Subspaces and Uniform Compactness. (9 declarations; Cianchi 1996; Cianchi 2004; Donaldson & Trudinger 1971)

**Sources**: [Musielak 1983](https://doi.org/10.1007/bfb0072210), *Orlicz Spaces and Modular Spaces*; [Diening, Harjulehto, Hästö & Ruzicka 2011](https://doi.org/10.1007/978-3-642-18363-8), *Lebesgue and Sobolev Spaces with Variable Exponents*; [Cianchi 1996](https://doi.org/10.1512/iumj.1996.45.1958), *A sharp embedding theorem for Orlicz-Sobolev spaces*; [Cianchi 2004](https://doi.org/10.4171/rmi/396), *Optimal Orlicz-Sobolev embeddings*; [Donaldson & Trudinger 1971](https://doi.org/10.1016/0022-1236(71)90018-8), *Orlicz-Sobolev spaces and imbedding theorems*


### Anisotropic Orlicz–Sobolev Spaces on Intervals and Poincaré–Wirtinger Inequality

`PaperLib.Analysis.AnisotropicOrlicz.SobolevInterval` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/AnisotropicOrlicz/SobolevInterval.lean) · 51 public theorems · 7 definitions · 1,363 lines

Flags: 1 formalization caveat

Mean and oscillation decompositions on `[0, T]`, the anisotropic Poincaré–Wirtinger inequality `φ(ũ(t)) ≤ T⁻¹ ∫₀ᵀ φ(T u'(s)) ds` for finite-valued Trudinger $G$-functions `φ`, uniform `L^∞` oscillation bounds via coercivity `(P5)`, the Banach anisotropic Orlicz–Sobolev spaces `W^{1,φ}([0, T], E)` (`AnisoOrliczSobolev`), uniform pointwise bounds on `[0, T]`, and nontrivial concrete witnesses.

**Main declarations**

- `MeasureTheory.intervalMean`, `MeasureTheory.intervalOscillation`, `MeasureTheory.intervalMean_add`, `MeasureTheory.intervalMean_smul`, `MeasureTheory.intervalMean_const`, `MeasureTheory.integral_intervalOscillation_eq_zero`, `MeasureTheory.intervalMean_intervalOscillation_eq_zero`.
- `MeasureTheory.aniso_poincare_wirtinger_bochner`, `MeasureTheory.aniso_poincare_wirtinger`, `MeasureTheory.aniso_poincare_wirtinger_norm_le_explicit`, `MeasureTheory.aniso_poincare_wirtinger_norm_le`.
- `MeasureTheory.AnisoOrliczSobolev`, `MeasureTheory.AnisoOrliczSobolev.instNormedAddCommGroup`, `MeasureTheory.AnisoOrliczSobolev.instNormedSpace`, `MeasureTheory.AnisoOrliczSobolev.instCompleteSpace`, `MeasureTheory.AnisoOrliczSobolev.norm_apply_le`.
- `MeasureTheory.nontrivial_anisoOrliczSobolev_const`, `MeasureTheory.nontrivial_anisoOrliczSobolev_linear`.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Anisotropic Orlicz–Sobolev Spaces on Intervals and Poincaré–Wirtinger Inequality. (25 declarations; Cianchi 1996; Cianchi 2004; Donaldson & Trudinger 1971)
- *theorem, close match* — Theorems proved under standard Lean axioms in Anisotropic Orlicz–Sobolev Spaces on Intervals and Poincaré–Wirtinger Inequality. (25 declarations; Cianchi 1996; Cianchi 2004; Donaldson & Trudinger 1971)
- *theorem, close match* — Theorems proved under standard Lean axioms in Anisotropic Orlicz–Sobolev Spaces on Intervals and Poincaré–Wirtinger Inequality. (1 declaration; Cianchi 1996; Cianchi 2004; Donaldson & Trudinger 1971)

**Sources**: [Musielak 1983](https://doi.org/10.1007/bfb0072210), *Orlicz Spaces and Modular Spaces*; [Diening, Harjulehto, Hästö & Ruzicka 2011](https://doi.org/10.1007/978-3-642-18363-8), *Lebesgue and Sobolev Spaces with Variable Exponents*; [Cianchi 1996](https://doi.org/10.1512/iumj.1996.45.1958), *A sharp embedding theorem for Orlicz-Sobolev spaces*; [Cianchi 2004](https://doi.org/10.4171/rmi/396), *Optimal Orlicz-Sobolev embeddings*; [Donaldson & Trudinger 1971](https://doi.org/10.1016/0022-1236(71)90018-8), *Orlicz-Sobolev spaces and imbedding theorems*


### Anisotropic Orlicz–Luxemburg Banach Spaces, Hölder Duality, and $L^1$ Embedding

`PaperLib.Analysis.AnisotropicOrlicz.Space` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/AnisotropicOrlicz/Space.lean) · 70 public theorems · 7 definitions · 1,355 lines

Anisotropic Orlicz modulars `anisoModular φ u μ`, Luxemburg seminorms and norms `anisoELuxemburgNorm φ u μ` and `anisoLuxemburgNorm φ u μ` associated with a finite-valued Trudinger $G$-function `φ : E → ℝ` on a real inner product space `E`, the quotient Banach space `AnisoOrliczSpace E φ μ` over `α →ₘ[μ] E` with unconditional Riesz–Fischer completeness, anisotropic Orlicz–Hölder duality, continuous embedding into $L^1$ on finite-measure sets, and bounded finite-measure-support membership and indicator constructors.

**Main declarations**

- `MeasureTheory.anisoModular`, `MeasureTheory.anisoELuxemburgNorm`, `MeasureTheory.anisoLuxemburgNorm`, `MeasureTheory.MemAnisoOrlicz`, `MeasureTheory.anisoLuxemburgNorm_smul`, `MeasureTheory.anisoLuxemburgNorm_add_le`, `MeasureTheory.anisoLuxemburgNorm_eq_zero_iff_ae_eq_zero`, `MeasureTheory.anisoLuxemburgNorm_le_one_iff`, `MeasureTheory.anisoModular_div_anisoLuxemburgNorm_le_one`, `MeasureTheory.anisoLuxemburgNorm_le_integral_add_one`, `MeasureTheory.anisoLuxemburgNorm_le_of_ae_le_add`.
- `MeasureTheory.AnisoOrliczSpace`, `MeasureTheory.MemAnisoOrlicz.toAnisoOrliczSpace`, `MeasureTheory.AnisoOrliczSpace.instNormedAddCommGroup`, `MeasureTheory.AnisoOrliczSpace.instNormedSpace`, `MeasureTheory.AnisoOrliczSpace.instCompleteSpace`, `MeasureTheory.AnisoOrliczSpace.integrable_inner`, `MeasureTheory.AnisoOrliczSpace.abs_integral_inner_le`, `MeasureTheory.AnisoOrliczSpace.integrableOn_of_measure_ne_top`, `MeasureTheory.AnisoOrliczSpace.setIntegral_norm_le`, `MeasureTheory.memAnisoOrlicz_of_bdd_support`, `MeasureTheory.memAnisoOrlicz_indicatorConst`, `MeasureTheory.AnisoOrliczSpace.indicatorConst`, `MeasureTheory.nontrivial_anisoOrliczSpace_quadratic`, `MeasureTheory.not_memAnisoOrlicz_const_one_volume`.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Anisotropic Orlicz–Luxemburg Banach Spaces, Hölder Duality, and L^1 Embedding. (25 declarations; Chmara & Maksymiuk 2017; Donaldson & Trudinger 1971; Chlebicka, Gwiazda & Zatorska-Goldstein 2018)
- *theorem, close match* — Theorems proved under standard Lean axioms in Anisotropic Orlicz–Luxemburg Banach Spaces, Hölder Duality, and L^1 Embedding. (25 declarations; Chmara & Maksymiuk 2017; Donaldson & Trudinger 1971; Chlebicka, Gwiazda & Zatorska-Goldstein 2018)
- *theorem, close match* — Theorems proved under standard Lean axioms in Anisotropic Orlicz–Luxemburg Banach Spaces, Hölder Duality, and L^1 Embedding. (20 declarations; Chmara & Maksymiuk 2017; Donaldson & Trudinger 1971; Chlebicka, Gwiazda & Zatorska-Goldstein 2018)

**Sources**: [Musielak 1983](https://doi.org/10.1007/bfb0072210), *Orlicz Spaces and Modular Spaces*; [Diening, Harjulehto, Hästö & Ruzicka 2011](https://doi.org/10.1007/978-3-642-18363-8), *Lebesgue and Sobolev Spaces with Variable Exponents*; [Chmara & Maksymiuk 2017](https://doi.org/10.1016/j.jmaa.2017.07.032), *Anisotropic Orlicz–Sobolev spaces of vector valued functions and Lagrange equations*; [Donaldson & Trudinger 1971](https://doi.org/10.1016/0022-1236(71)90018-8), *Orlicz-Sobolev spaces and imbedding theorems*; [Chlebicka, Gwiazda & Zatorska-Goldstein 2018](https://doi.org/10.1016/j.jde.2018.07.020), *Well-posedness of parabolic equations in the non-reflexive and anisotropic Musielak–Orlicz spaces in the class of renormalized solutions*


### Symplectic and Semi-Symplectic Trudinger $G$-Functions

`PaperLib.Analysis.AnisotropicOrlicz.SymplecticGFunction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/AnisotropicOrlicz/SymplecticGFunction.lean) · 61 public theorems · 9 definitions · 958 lines

Canonical symplectic operators, symplectic Banach spaces, symplectic transformations, symplectic and semi-symplectic anisotropic Trudinger $G$-functions on `EuclideanSpace ℝ (Fin n ⊕ Fin n)`, the quadratic characterization via the symplectic group `Matrix.symplecticGroup (Fin n) ℝ`, and concrete block-diagonal, separable, and semi-symplectic witnesses.

**Main declarations**

- `MeasureTheory.symplecticJ`, `symplecticJ_def`, `symplecticJ_apply`, `symplecticJ_apply_inl`, `symplecticJ_apply_inr`, `symplecticJ_symplecticJ`, `symplecticJ_symm_apply`, `symplecticJ_symm_toLinearMap`, `norm_symplecticJ`, `inner_symplecticJ_left`, `inner_symplecticJ_right`, `inner_symplecticJ_self`, `inner_symplecticJ_self_right`, `inner_symplecticJ_symplecticJ`.
- `MeasureTheory.IsSymplecticBanachSpace`, `isSymplecticBanachSpace_def`, `isSymplecticBanachSpace_iff`, `IsSymplecticBanachSpace.skew`, `IsSymplecticBanachSpace.nondegenerate`, `IsSymplecticBanachSpace.self_eq_zero`, `MeasureTheory.canonicalSymplecticForm`, `canonicalSymplecticForm_def`, `canonicalSymplecticForm_apply`, `isSymplecticBanachSpace_canonicalSymplecticForm`.
- `MeasureTheory.symplecticJacobianMatrix`, `symplecticJacobianMatrix_def`, `symplecticJacobianMatrix_apply`, `MeasureTheory.IsSymplecticTransformation`, `isSymplecticTransformation_def`, `isSymplecticTransformation_iff`, `isSymplecticTransformation_id`, `isSymplecticTransformation_symplecticJ`.
- `MeasureTheory.IsSymplecticGFunction`, `isSymplecticGFunction_def`, `isSymplecticGFunction_iff`, `IsSymplecticGFunction.isRealGFunction`, `IsSymplecticGFunction.gConj_symplecticJ`, `IsSymplecticGFunction.realGConj_symplecticJ`, `IsSymplecticGFunction.gConj_ne_top`, `IsSymplecticGFunction.coe_realGConj`, `IsSymplecticGFunction.realGConj`, `IsSymplecticGFunction.realGConj_realGConj`, `IsSymplecticGFunction.isSymplecticGFunction_realGConj`.
- `MeasureTheory.IsSemiSymplecticGFunction`, `isSemiSymplecticGFunction_def`, `isSemiSymplecticGFunction_iff`, `IsSemiSymplecticGFunction.isRealGFunction`, `IsSymplecticGFunction.isSemiSymplecticGFunction`, `IsSemiSymplecticGFunction.gConj_ne_top`, `IsSemiSymplecticGFunction.coe_realGConj`, `IsSemiSymplecticGFunction.realGConj`, `IsSemiSymplecticGFunction.realGConj_symplecticJ_le`.
- `MeasureTheory.quadG`, `quadG_def`, `quadG_apply`, `isRealGFunction_quadG`, `gConj_quadG`, `realGConj_quadG`, `isSymplecticGFunction_quadratic_iff`.
- `MeasureTheory.isSymplecticGFunction_blockDiag`, `MeasureTheory.sepSymplecticG`, `sepSymplecticG_def`, `sepSymplecticG_apply`, `MeasureTheory.isSymplecticGFunction_prod_add_realGConj`, `MeasureTheory.isSymplecticGFunction_half_norm_sq`, `MeasureTheory.isRealGFunction_norm_sq`, `MeasureTheory.gConj_norm_sq`, `MeasureTheory.realGConj_norm_sq`, `MeasureTheory.isSemiSymplecticGFunction_norm_sq`, `MeasureTheory.not_isSymplecticGFunction_two_mul_half_norm_sq`.

**Literature-linked results**

- *theorem, related* — Theorems proved under standard Lean axioms in Symplectic and Semi-Symplectic Trudinger G-Functions. (25 declarations; Weinstein 1977; Chmara & Maksymiuk 2017; Donaldson & Trudinger 1971)
- *theorem, related* — Theorems proved under standard Lean axioms in Symplectic and Semi-Symplectic Trudinger G-Functions. (25 declarations; Weinstein 1977; Chmara & Maksymiuk 2017; Donaldson & Trudinger 1971)
- *theorem, related* — Theorems proved under standard Lean axioms in Symplectic and Semi-Symplectic Trudinger G-Functions. (11 declarations; Weinstein 1977; Chmara & Maksymiuk 2017; Donaldson & Trudinger 1971)

**Sources**: [Musielak 1983](https://doi.org/10.1007/bfb0072210), *Orlicz Spaces and Modular Spaces*; [Diening, Harjulehto, Hästö & Ruzicka 2011](https://doi.org/10.1007/978-3-642-18363-8), *Lebesgue and Sobolev Spaces with Variable Exponents*; [Weinstein 1977](https://doi.org/10.1002/cpa.3160300207), *Symplectic v‐manifolds, periodic orbits of hamiltonian systems, and the volume of certain riemannian manifolds*; [Chmara & Maksymiuk 2017](https://doi.org/10.1016/j.jmaa.2017.07.032), *Anisotropic Orlicz–Sobolev spaces of vector valued functions and Lagrange equations*; [Donaldson & Trudinger 1971](https://doi.org/10.1016/0022-1236(71)90018-8), *Orlicz-Sobolev spaces and imbedding theorems*


### Symplectic Orlicz Embeddings and Quadratic Form Lower Bounds

`PaperLib.Analysis.AnisotropicOrlicz.SymplecticSobolev` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/AnisotropicOrlicz/SymplecticSobolev.lean) · 11 public theorems · 3 definitions · 730 lines

Continuous symplectic embedding `J : L^G((0, T), ℝ^{2n}) →L[ℝ] L^{G⋆}((0, T), ℝ^{2n})` for semi-symplectic Trudinger $G$-functions `G` (`symplecticEmbedding`), the induced weak symplectic Banach structure `(L^G((0, T), ℝ^{2n}), ω)` (`symplecticBilForm`, `isSymplecticBanachSpace_anisoOrlicz`), and the quadratic form lower bound `∫₀ᵀ ⟪J u'(t), u(t)⟫ dt ≥ -C₁ ∫₀ᵀ G(T u'(t)) dt - C₂` on periodic Orlicz–Sobolev paths (`exists_integral_inner_symplecticJ_deriv_ge`).

**Main declarations**

- `MeasureTheory.symplecticEmbedding`, `MeasureTheory.symplecticEmbedding_apply`, `MeasureTheory.symplecticEmbedding_norm_le`.
- `MeasureTheory.symplecticBilForm`, `MeasureTheory.symplecticBilForm_apply`, `MeasureTheory.isSymplecticBanachSpace_anisoOrlicz`.
- `MeasureTheory.symplecticQuadConst₁`, `MeasureTheory.symplecticQuadConst₁_def`, `MeasureTheory.symplecticQuadConst₁_pos`, `MeasureTheory.integral_inner_symplecticJ_deriv_ge_of_const`, `MeasureTheory.exists_integral_inner_symplecticJ_deriv_ge`.
- `MeasureTheory.nontrivial_symplecticEmbedding_quadratic`, `MeasureTheory.isSymplecticBanachSpace_anisoOrlicz_quadratic`.

**Literature-linked results**

- *theorem, related* — Theorems proved under standard Lean axioms in Symplectic Orlicz Embeddings and Quadratic Form Lower Bounds. (11 declarations; Weinstein 1977; Chmara & Maksymiuk 2017; Cianchi 1996)

**Sources**: [Musielak 1983](https://doi.org/10.1007/bfb0072210), *Orlicz Spaces and Modular Spaces*; [Diening, Harjulehto, Hästö & Ruzicka 2011](https://doi.org/10.1007/978-3-642-18363-8), *Lebesgue and Sobolev Spaces with Variable Exponents*; [Weinstein 1977](https://doi.org/10.1002/cpa.3160300207), *Symplectic v‐manifolds, periodic orbits of hamiltonian systems, and the volume of certain riemannian manifolds*; [Chmara & Maksymiuk 2017](https://doi.org/10.1016/j.jmaa.2017.07.032), *Anisotropic Orlicz–Sobolev spaces of vector valued functions and Lagrange equations*; [Cianchi 1996](https://doi.org/10.1512/iumj.1996.45.1958), *A sharp embedding theorem for Orlicz-Sobolev spaces*


### Sequential Weak-Star Compactness in Dual Anisotropic Orlicz Spaces

`PaperLib.Analysis.AnisotropicOrlicz.WeakStarCompactness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/AnisotropicOrlicz/WeakStarCompactness.lean) · 2 public theorems · 1 definitions · 858 lines

Sequential weak-star compactness of norm-bounded sequences in `AnisoOrliczSpace E (realGConj φ) (volume.restrict (Set.Ioo 0 T))` via weak-star metrizability of dual closed balls of the separable finite-element predual `anisoOrliczFiniteSubmodule E φ` and vector-measure Radon–Nikodym representation.

**Main declarations**

- `MeasureTheory.exists_anisoOrlicz_realGConj_rep_strongDual_Ioo`, `MeasureTheory.exists_subseq_weakStar_tendsto_anisoOrlicz_Ioo`.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Sequential Weak-Star Compactness in Dual Anisotropic Orlicz Spaces. (2 declarations; Donaldson & Trudinger 1971; Gossez 1982; Ahmida, Chlebicka, Gwiazda & Youssfi 2018)

**Sources**: [Musielak 1983](https://doi.org/10.1007/bfb0072210), *Orlicz Spaces and Modular Spaces*; [Diening, Harjulehto, Hästö & Ruzicka 2011](https://doi.org/10.1007/978-3-642-18363-8), *Lebesgue and Sobolev Spaces with Variable Exponents*; [Donaldson & Trudinger 1971](https://doi.org/10.1016/0022-1236(71)90018-8), *Orlicz-Sobolev spaces and imbedding theorems*; [Gossez 1982](https://doi.org/10.4064/sm-74-1-17-24), *Some approximation properties in Orlicz-Sobolev spaces*; [Ahmida, Chlebicka, Gwiazda & Youssfi 2018](https://doi.org/10.1016/j.jfa.2018.05.015), *Gossez's approximation theorems in Musielak–Orlicz–Sobolev spaces*


