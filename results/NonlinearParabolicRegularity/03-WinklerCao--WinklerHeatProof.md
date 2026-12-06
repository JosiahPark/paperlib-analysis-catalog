# Nonlinear Parabolic Regularity — WinklerCao – WinklerHeatProof

Area `PaperLib.Analysis.NonlinearParabolicRegularity` of DeepMind's PaperLib: 227 modules, 3,000 public theorems, 897 definitions. This file is part 3 of 3 (3 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `WinklerCao/Defs` | 42 | Homogeneous Neumann Heat-Semigroup Dispersive Definitions, Kernels, and `C^0`-Core Bridges |
| `WinklerCao/Witnesses` | 4 | Base-Case Witnesses and Sharpness Counterexamples for Winkler–Cao Estimates |
| `WinklerHeatProof` | 3 | Assembly of Winkler–Cao Neumann Heat Dispersive Bounds |

### Homogeneous Neumann Heat-Semigroup Dispersive Definitions, Kernels, and `C^0`-Core Bridges

`PaperLib.Analysis.NonlinearParabolicRegularity.WinklerCao.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/NonlinearParabolicRegularity/WinklerCao/Defs.lean) · 42 public theorems · 12 definitions · 876 lines

Flags: 4 formalization caveats

This module provides (under standard Lean axioms) the canonical definitions, modular semigroup and dispersive-estimate structures, projection API, Euler Gamma Duhamel kernel theorems, and `C^0`-core convergence bridges for homogeneous Neumann heat-semigroup dispersive estimates on bounded Euclidean domains `Ω ⊆ ℝⁿ`.

**Main definitions**

- `PaperLib.Analysis.NonlinearParabolicRegularity.continuousOnClosureToLp`, `PaperLib.Analysis.NonlinearParabolicRegularity.continuousOnClosureVecToLp`: canonical embeddings of scalar and vector functions continuous on `closure Ω` into `Lp`.
- `PaperLib.Analysis.NonlinearParabolicRegularity.IsClassicalNeumannHeatSolution`: classical smooth solution predicate for the homogeneous Neumann heat IBVP on `closure Ω × [0, ∞)` using `ContDiffWithinAt` on `closure Ω × (0, ∞)` and the intrinsic inward-ray boundary derivative condition.
- `PaperLib.Analysis.NonlinearParabolicRegularity.IsLpSemigroup`, `PaperLib.Analysis.NonlinearParabolicRegularity.IsScalarNeumannDispersive`, `PaperLib.Analysis.NonlinearParabolicRegularity.IsGradHeatSmoothing`, `PaperLib.Analysis.NonlinearParabolicRegularity.IsGradPropDispersive`, `PaperLib.Analysis.NonlinearParabolicRegularity.IsDivHeatSmoothing`, `PaperLib.Analysis.NonlinearParabolicRegularity.IsNeumannClassicalCompat`, `PaperLib.Analysis.NonlinearParabolicRegularity.IsNeumannDispersiveFamily`: modular `Lp` semigroup, dispersive, smoothing, duality, and classical-compatibility structures.
- `PaperLib.Analysis.NonlinearParabolicRegularity.smoothingExponent`, `PaperLib.Analysis.NonlinearParabolicRegularity.duhamelKernelIntegral`: critical temporal singularity exponent `1 / 2 + n / (2 * p₀)` and closed-form Euler Gamma Duhamel kernel integral `ν⁻¹ + Γ(1 - β) * ν ^ (β - 1)`.

**Main results**

- `PaperLib.Analysis.NonlinearParabolicRegularity.memLp_of_continuousOn_closure`, `PaperLib.Analysis.NonlinearParabolicRegularity.coeFn_continuousOnClosureToLp`, `PaperLib.Analysis.NonlinearParabolicRegularity.continuousOnClosureToLp_const`, `PaperLib.Analysis.NonlinearParabolicRegularity.coeFn_continuousOnClosureVecToLp`, `PaperLib.Analysis.NonlinearParabolicRegularity.continuousOnClosureVecToLp_const`.
- `PaperLib.Analysis.NonlinearParabolicRegularity.IsLpSemigroup.comp_add_self` and the projection API on `IsNeumannDispersiveFamily`.
- `PaperLib.Analysis.NonlinearParabolicRegularity.duhamelKernelIntegral_pos`, `PaperLib.Analysis.NonlinearParabolicRegularity.smoothingExponent_lt_one`, `PaperLib.Analysis.NonlinearParabolicRegularity.integrableOn_one_add_rpow_neg_mul_exp_neg`, `PaperLib.Analysis.NonlinearParabolicRegularity.integral_Ioi_one_add_rpow_neg_mul_exp_neg`, `PaperLib.Analysis.NonlinearParabolicRegularity.integral_Icc_duhamelKernel_le`, `PaperLib.Analysis.NonlinearParabolicRegularity.tendsto_integral_Ioi_duhamelKernel_tail`.
- `PaperLib.Analysis.NonlinearParabolicRegularity.tendsto_heatOp_zero_of_isNeumannDispersiveFamily`, `PaperLib.Analysis.NonlinearParabolicRegularity` `.tendsto_gradPropOp_zero_of_isNeumannDispersiveFamily`.

**Literature-linked results**

- *theorem, close match* — Embedding lemmas, semigroup composition, and domain/constant projections in WinklerCao.Defs. (18 declarations; Winkler 2010; Xiang 2015; Alikakos 1979)
- *theorem, close match* — Operator norm, semigroup, intertwining, Green duality, and classical-compatibility projections in WinklerCao.Defs. (14 declarations; Winkler 2010; Xiang 2015; Alikakos 1979)
- *theorem, close match* — Euler Gamma Duhamel kernel theorems and C^0-core convergence bridges in WinklerCao.Defs. (10 declarations; Winkler 2010; Xiang 2015; Alikakos 1979)

**Sources**: [Davies 1989](https://doi.org/10.1017/cbo9780511566158), *Heat Kernels and Spectral Theory*; [Ladyzhenskaya, Solonnikov & Ural'tseva 1968](https://doi.org/10.1090/mmono/023), *Linear and Quasi-linear Equations of Parabolic Type*; [Winkler 2010](https://doi.org/10.1016/j.jde.2010.02.008), *Aggregation vs. global diffusive behavior in the higher-dimensional Keller–Segel model*; [Xiang 2015](https://doi.org/10.1016/j.jde.2015.01.032), *Boundedness and global existence in the higher-dimensional parabolic-parabolic chemotaxis system with/without growth source*; [Alikakos 1979](https://doi.org/10.1080/03605307908820113), *L^p Bounds of solutions of reaction-diffusion equations*


### Base-Case Witnesses and Sharpness Counterexamples for Winkler–Cao Estimates

`PaperLib.Analysis.NonlinearParabolicRegularity.WinklerCao.Witnesses` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/NonlinearParabolicRegularity/WinklerCao/Witnesses.lean) · 4 public theorems · 0 definitions · 640 lines

This module establishes base cases under standard Lean axioms and hypothesis-sharpness counterexamples for homogeneous Neumann heat solutions (`PaperLib.Analysis.NonlinearParabolicRegularity.IsClassicalNeumannHeatSolution`) and the Winkler–Cao dispersive family predicate (`PaperLib.Analysis.NonlinearParabolicRegularity.IsNeumannDispersiveFamily`):

1. Constant functions `(x, t) ↦ c` solve the homogeneous Neumann heat IBVP on any set `Ω ⊆ ℝⁿ`.
2. On the open coordinate cube `(0, π)ⁿ` (`n ≥ 2`), the explicit Fourier–Neumann cosine mode `u(x, t) = c₀ + c₁ * exp (-t) * cos (x 0)` is a classical solution with globally continuous gradient and zero spatial mean on the decaying mode.
3. On the open unit disk `B(0, 1) ⊂ ℝ²`, the harmonic coordinate `u(x, t) = x 0` violates the homogeneous Neumann boundary condition.
4. On the disconnected union of two disjoint open unit disks `B(0, 1) ∪ B(4 e₀, 1) ⊂ ℝ²`, no operator family satisfies `IsNeumannDispersiveFamily`, showing that connectedness is essential for a positive spectral gap `λ₁ > 0`.

**Main declarations**

- `PaperLib.Analysis.NonlinearParabolicRegularity.isClassicalNeumannHeatSolution_const`: constant classical solution witness.
- `PaperLib.Analysis.NonlinearParabolicRegularity.isClassicalNeumannHeatSolution_cube_cosineMode`: two-mode Fourier–Neumann cosine solution on `(0, π)ⁿ`.
- `PaperLib.Analysis.NonlinearParabolicRegularity` `.not_isClassicalNeumannHeatSolution_coord_unitBall_fin2`: boundary-condition sharpness counterexample on `B(0, 1) ⊂ ℝ²`.
- `PaperLib.Analysis.NonlinearParabolicRegularity` `.not_isNeumannDispersiveFamily_twoDisjointBalls_fin2`: connectedness sharpness counterexample on `B(0, 1) ∪ B(4 e₀, 1) ⊂ ℝ²`.

**Literature-linked results**

- *theorem, close match* — Proved regularity, maximum principle, continuation, and energy estimates in WinklerCao.Witnesses (Base-Case Witnesses and Sharpness Counterexamples for Winkler-Cao Estimates). (4 declarations; Winkler 2010; Xiang 2015; Alikakos 1979)

**Sources**: [Davies 1989](https://doi.org/10.1017/cbo9780511566158), *Heat Kernels and Spectral Theory*; [Ladyzhenskaya, Solonnikov & Ural'tseva 1968](https://doi.org/10.1090/mmono/023), *Linear and Quasi-linear Equations of Parabolic Type*; [Winkler 2010](https://doi.org/10.1016/j.jde.2010.02.008), *Aggregation vs. global diffusive behavior in the higher-dimensional Keller–Segel model*; [Xiang 2015](https://doi.org/10.1016/j.jde.2015.01.032), *Boundedness and global existence in the higher-dimensional parabolic-parabolic chemotaxis system with/without growth source*; [Alikakos 1979](https://doi.org/10.1080/03605307908820113), *L^p Bounds of solutions of reaction-diffusion equations*


### Assembly of Winkler–Cao Neumann Heat Dispersive Bounds

`PaperLib.Analysis.NonlinearParabolicRegularity.WinklerHeatProof` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/NonlinearParabolicRegularity/WinklerHeatProof.lean) · 3 public theorems · 1 definitions · 693 lines

This module combines (under standard Lean axioms) the scalar Neumann heat, gradient-heat, Hodge gradient-propagator, and divergence-heat estimates under a common positive spectral gap `lam₁ := min S.gap H.gap > 0`, supplying the combined norm-bound and `t = 0` identity clauses for homogeneous Neumann heat dispersive estimates, together with the `L^p → L^r` semigroup composition laws for `neumannHeatOp` and `hodgeGradPropOp`.

**Main declarations**

- `PaperLib.Analysis.NonlinearParabolicRegularity.exists_winklerCao_norm_bounds`: extracts `lam₁, k₁, k₂, k₃, k₄ > 0` such that `neumannHeatOp S`, `neumannGradHeatOp S`, `hodgeGradPropOp H`, and `neumannDivHeatOp S` satisfy all dispersive, gradient-smoothing, diagonal-decay, `t = 0` identity, and divergence-smoothing estimates with the common decay rate `lam₁`.
- `PaperLib.Analysis.NonlinearParabolicRegularity.neumannHeatOp_comp_add`: semigroup composition law `neumannHeatOp S p r (t + s) = (neumannHeatOp S q r t).comp (neumannHeatOp S p q s)`.
- `PaperLib.Analysis.NonlinearParabolicRegularity.hodgeGradPropOp_comp_add`: semigroup composition law `hodgeGradPropOp H p r (t + s) = (hodgeGradPropOp H q r t).comp (hodgeGradPropOp H p q s)`.

**Literature-linked results**

- *theorem, close match* — Theorems proved in WinklerHeatProof: Assembly of Winkler-Cao Neumann heat dispersive bounds and multi-exponent semigroup composition laws under a uniform positive spectral gap. (3 declarations; Winkler 2010; Cao 2015; Cao 2016)

**Sources**: [Pazy 1983](https://doi.org/10.1007/978-1-4612-5561-1), *Semigroups of Linear Operators and Applications to Partial Differential Equations*; [Lunardi 1995](https://doi.org/10.1007/978-3-0348-0557-5), *Analytic Semigroups and Optimal Regularity in Parabolic Problems*; [Winkler 2010](https://doi.org/10.1016/j.jde.2010.02.008), *Aggregation vs. global diffusive behavior in the higher-dimensional Keller–Segel model*; [Cao 2015](https://doi.org/10.3934/dcds.2015.35.1891), *Global bounded solutions of the higher-dimensional Keller-Segel system under smallness conditions in optimal spaces*; [Cao 2016](https://doi.org/10.1016/j.jde.2016.09.007), *Global classical solutions in chemotaxis(-Navier)-Stokes system with rotational flux term*


