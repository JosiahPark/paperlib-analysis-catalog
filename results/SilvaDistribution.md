# Silva Distribution

Area `PaperLib.Analysis.SilvaDistribution` of DeepMind's PaperLib: 3 modules, 107 public theorems, 32 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Dual` | 28 | Sebastião e Silva Dual Spaces `𝒦_β'`, Embeddings, and Exponential Growth Criteria |
| `StructureTheorem` | 2 | Sebastião e Silva's Structure Theorem for Distributions of Exponential Type |
| `TestSpace` | 77 | Sebastião e Silva Test Spaces of Exponential and Power-Exponential Decay |

### Sebastião e Silva Dual Spaces `𝒦_β'`, Embeddings, and Exponential Growth Criteria

`PaperLib.Analysis.SilvaDistribution.Dual` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SilvaDistribution/Dual.lean) · 28 public theorems · 10 definitions · 1,086 lines

This module develops the dual spaces `PowerExpDistribution β F` (`𝒦_β'`) and `ExpDistribution F` (`𝒦'`) of Sebastião e Silva's test spaces `PowerExpTest β ℝ` and `ExpTest ℝ`, establishing their canonical embedding into classical distributions `𝓓'((⊤ : Opens ℝ), F)`, full derivative invariance (`0 < β`), bridges with tempered distributions, density of `𝒦'` in `𝓓'((⊤ : Opens ℝ), ℝ)`, exponential growth criteria for locally integrable functions and càdlàg half-line paths, and strict separation witnesses between `𝓢'`, `𝒦'`, and `𝒦_3'`.

**Main declarations**

- `Distribution.PowerExpDistribution`, `Distribution.ExpDistribution`, `Distribution.PowerExpDistribution.toDistributionLM`, `Distribution.PowerExpDistribution.toDistributionLM_injective`.
- `Distribution.IsPowerExpDistribution`, `Distribution.IsExpDistribution`, `Distribution.isPowerExpDistribution_iff_mem_range`.
- `Distribution.PowerExpDistribution.derivCLM`, `Distribution.PowerExpDistribution.toDistributionLM_derivCLM`, `Distribution.IsPowerExpDistribution.lineDerivOp`, `Distribution.isPowerExpDistribution_lineDerivOp_iff`.
- `PaperLib.ProbabilityTheory.IsTemperedDistribution.isPowerExpDistribution`, `PaperLib.ProbabilityTheory.IsTemperedDistribution.isExpDistribution`, `Distribution.IsPowerExpDistribution.mono`, `Distribution.dense_setOf_isExpDistribution`.
- `Distribution.isPowerExpDistribution_of_locallyIntegrable_exp_bound`, `Distribution.isPowerExpDistribution_cadlagHalfLineDistribution_of_exp_bound`.
- `Distribution.PowerExpDistribution.delta`, `Distribution.PowerExpDistribution.instNontrivial`, `Distribution.isExpDistribution_exp_two_abs`, `Distribution.not_isTemperedDistribution_exp_two_abs`, `Distribution.isPowerExpDistribution_three_exp_sq`, `Distribution.not_isExpDistribution_exp_sq`.

**Literature-linked results**

- *theorem, close match* — Establishes injectivity of dual embeddings and classifies exponential versus super-exponential growth criteria separating K', K_beta', and tempered distributions. (28 declarations; Sebastião e Silva 1958; Roumieu 1962)

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Sebastião e Silva 1958](https://doi.org/10.1007/bf01350287), *Les fonctions analytiques comme ultra-distributions dans le calcul opérationnel*; [Yosida 1965](https://doi.org/10.1007/978-3-642-52814-9), *Functional Analysis*; [Roumieu 1962](https://doi.org/10.1007/bf02790307), *Ultra-distributions définies surR n et sur certaines classes de variétés différentiables*


### Sebastião e Silva's Structure Theorem for Distributions of Exponential Type

`PaperLib.Analysis.SilvaDistribution.StructureTheorem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SilvaDistribution/StructureTheorem.lean) · 2 public theorems · 0 definitions · 966 lines

This module proves Sebastião e Silva's structure theorem (`Distribution.isExpDistribution_iff_exists_iterated_lineDerivCLM_ofFun`): a classical distribution `μ ∈ 𝓓'((⊤ : Opens ℝ), ℝ)` belongs to `𝒦'` (`Distribution.IsExpDistribution μ`) if and only if there exist a differentiation order `r : ℕ`, a growth rate `a : ℝ`, and a bounded continuous function `f : ℝ → ℝ` such that

**Main declarations**

- `Distribution.isExpDistribution_iff_exists_iterated_lineDerivCLM_ofFun`.
- `Distribution.exists_iterated_lineDerivCLM_ofFun_of_isExpDistribution`.

**Literature-linked results**

- *theorem, close match* — Proves that a real distribution lies in K' if and only if it is a finite-order distributional derivative of a continuous function of exponential growth. (2 declarations; Sebastião e Silva 1958; Brezis 2010)

**Sources**: [Yosida 1965](https://doi.org/10.1007/978-3-642-52814-9), *Functional Analysis*; [Sebastião e Silva 1958](https://doi.org/10.1007/bf01350287), *Les fonctions analytiques comme ultra-distributions dans le calcul opérationnel*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*


### Sebastião e Silva Test Spaces of Exponential and Power-Exponential Decay

`PaperLib.Analysis.SilvaDistribution.TestSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SilvaDistribution/TestSpace.lean) · 77 public theorems · 22 definitions · 1,455 lines

Flags: 1 formalization caveat

This module defines Sebastião e Silva's Banach spaces `Distribution.PowerExpBanach` (`𝒦_{p,β}`) and countably normed spaces `Distribution.PowerExpTest` (`𝒦_β`) of smooth test functions on `ℝ` with exponential (`β = 1`, `Distribution.ExpBanach` and `Distribution.ExpTest`) and power-exponential (`β > 0`) decay of all derivatives, establishes their locally convex and Fréchet/Banach completeness structures, constructs continuous differentiation and canonical embeddings between `𝓓(ℝ, F)`, `PowerExpTest β F`, and `𝓢(ℝ, F)` with density for `0 < β`, and records concrete non-vacuity and separation witnesses on `ℝ`.

**Main declarations**

- `Distribution.PowerExpBanach`, `Distribution.ExpBanach`: Banach spaces of `C^p(ℝ, F)` functions with finite `‖φ‖ = max_{q ≤ p} sup_x exp(p |x|^β) ‖φ^(q)(x)‖`, with `weightDerivNorm`, `NormedAddCommGroup`, `NormedSpace 𝕜`, and `CompleteSpace`.
- `Distribution.PowerExpTest`, `Distribution.ExpTest`: countably normed spaces of `C^∞(ℝ, F)` functions belonging to `PowerExpBanach β p F` for all `p : ℕ`.
- `Distribution.PowerExpTest.seminorm`, `Distribution.powerExpTestSeminormFamily`, `Distribution.PowerExpTest.withSeminorms`, `Distribution.PowerExpTest.seminorm_mono`: generating monotone countable seminorm family, locally convex, first-countable, Hausdorff, and complete uniform structures.
- `Distribution.PowerExpTest.toBanachCLM`, `Distribution.PowerExpTest.derivCLM`, `Distribution.PowerExpTest.seminorm_derivCLM_le`: injective Banach projections and continuous differentiation.
- `TestFunction.toPowerExpTestCLM`, `TestFunction.denseRange_toPowerExpTestCLM`, `Distribution.PowerExpTest.toSchwartzCLM`, `Distribution.PowerExpTest.denseRange_toSchwartzCLM`, `Distribution.PowerExpTest.ofLeCLM`: continuous injective embeddings `𝓓(ℝ, F) ↪ 𝒦_β ↪ 𝓢(ℝ, F)` (with dense range for `0 < β`) and parameter-monotonicity inclusions `𝒦_{β₂} ↪ 𝒦_{β₁}` for `0 < β₁ ≤ β₂`.
- `Distribution.PowerExpTest.ofContDiffBump`, `Distribution.PowerExpTest.instNontrivial`, `Distribution.ExpTest.gaussian`, `Distribution.PowerExpTest.not_exists_powerExpTest_three_eq_gaussian`: non-vacuity and strict separation witnesses (`exp (-x²)` belongs to `ExpTest ℝ` yet not to `PowerExpTest 3 ℝ`).

**Literature-linked results**

- *theorem, close match* — Establishes completeness, seminorm monotonicity, continuity of differentiation and Schwartz-to-Silva embeddings, and test-space membership separation. (77 declarations; Sebastião e Silva 1958; Brezis 2010)

**Sources**: [Yosida 1965](https://doi.org/10.1007/978-3-642-52814-9), *Functional Analysis*; [Sebastião e Silva 1958](https://doi.org/10.1007/bf01350287), *Les fonctions analytiques comme ultra-distributions dans le calcul opérationnel*; [Dudley 2002](https://doi.org/10.1017/cbo9780511755347), *Real Analysis and Probability*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*


