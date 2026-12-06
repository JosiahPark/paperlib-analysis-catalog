# Operator Semigroup

Area `PaperLib.Analysis.OperatorSemigroup` of DeepMind's PaperLib: 10 modules, 485 public theorems, 92 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Admissibility` | 39 | $\infty$-Admissible Control Operators on Extrapolation Spaces |
| `BoundaryControl` | 49 | Boundary Control Systems, Extrapolation Control Operators, and Impedance Passivity |
| `ComplexDual` | 42 | Complex Dual Semigroups, Adjoint Resolvents, and Reflexive Complex Duality |
| `ComplexExtrapolation/Basic` | 43 | Complex Extrapolation Spaces and Extended Semigroups |
| `ComplexExtrapolation/HilbertDuality` | 34 | Hilbert Extrapolation Duality and Diagonal Complex Multiplication Semigroups |
| `CoreChernoff` | 32 | Generator Cores, Watanabe's Theorem, and Chernoff's Product Formula |
| `Extrapolation` | 62 | Extrapolation Spaces and Positive Cones of Strongly Continuous Semigroups |
| `Favard` | 48 | Favard Spaces, Lipschitz Semigroup Orbits, Reflexive Saturation, and Operator-Norm Rigidity |
| `Regularity` | 74 | Eventual and Immediate Norm Continuity and Compactness of Operator Semigroups |
| `SunDual` | 62 | Dual Semigroups, the Sun-Dual Banach Space, and Phillips' Reflexive Adjoint Theory |

### $\infty$-Admissible Control Operators on Extrapolation Spaces

`PaperLib.Analysis.OperatorSemigroup.Admissibility` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorSemigroup/Admissibility.lean) · 39 public theorems · 5 definitions · 723 lines

Flags: 1 formalization caveat

For a strongly continuous semigroup `S` on a real Banach space `X`, a bounded linear control operator `B : U →L[ℝ] ExtrapolationSpace S` taking values in the first extrapolation space $X_{-1}$ defines an $X_{-1}$-valued Duhamel convolution `extDuhamel S B u t = ∫ s in Set.Ioc 0 t, (semigroup S).realOperator (t - s) (B (u s))` for essentially bounded inputs `u : Lp U ⊤ (volume.restrict (Set.Ici 0))`.

**Main declarations**

- `TauCeti.Semigroups.ExtrapolationSpace.extDuhamel`: $X_{-1}$-valued Duhamel integral.
- `TauCeti.Semigroups.ExtrapolationSpace.IsInftyAdmissible`: finite-time $\infty$-admissibility.
- `TauCeti.Semigroups.ExtrapolationSpace.liftDuhamel`: lifted $X$-valued Duhamel integral.
- `TauCeti.Semigroups.ExtrapolationSpace.IsInfiniteTimeInftyAdmissible`: infinite-time $\infty$-admissibility.
- `TauCeti.Semigroups.ExtrapolationSpace.InftyAdmissibleContinuousMildHypothesis`: continuity hypothesis for mild solutions of $\infty$-admissible linear systems.
- `TauCeti.Semigroups.ExtrapolationSpace.isInftyAdmissible_embed_comp`: every bounded input operator `B₀ : U →L[ℝ] X` yields an $\infty$-admissible control operator.
- `TauCeti.Semigroups.ExtrapolationSpace.isInfiniteTimeInftyAdmissible_embed_comp_of_isExpStable`: exponential stability plus bounded `B₀` implies infinite-time $\infty$-admissibility.
- `TauCeti.Semigroups.ExtrapolationSpace.exists_isInftyAdmissible_not_isInfiniteTime`: $\infty$-admissible control operator failing infinite-time $\infty$-admissibility.

**Sources**: [Curtain & Zwart 1995](https://doi.org/10.1007/978-1-4612-4224-6), *An Introduction to Infinite-Dimensional Linear Systems Theory*; [Pazy 1983](https://doi.org/10.1007/978-1-4612-5561-1), *Semigroups of Linear Operators and Applications to Partial Differential Equations*; [Tucsnak & Weiss 2009](https://doi.org/10.1007/978-3-7643-8994-9), *Observation and Control for Operator Semigroups*; [Weiss 1989](https://doi.org/10.1137/0327028), *Admissibility of Unbounded Control Operators*


### Boundary Control Systems, Extrapolation Control Operators, and Impedance Passivity

`PaperLib.Analysis.OperatorSemigroup.BoundaryControl` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorSemigroup/BoundaryControl.lean) · 49 public theorems · 21 definitions · 875 lines

Linear boundary control and observation systems on real Hilbert spaces following Curtain and Zwart (1995), Tucsnak and Weiss (2009), and Jacob and Zwart (2012): the real Hilbert-space Gearhart–Prüss–Huang theorem (via `TauCeti.Semigroups.StronglyContinuousSemigroup.complexifyL2`); `BoundaryControlNode`; `extrapolationGeneratorCLM` and `extrapolationControlOp`; elliptic boundary solution maps (`boundarySolutionCLM`) and transfer functions (`transferLinearMap`, `transferCLM`, `transferCLMOfGraphBounded`); impedance passivity (`IsImpedancePassive`, `IsImpedancePassiveStateSpace`); and `ℓ²(ℕ; ℝ)` witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`isUniformlyExponentiallyStable_iff_resolvent_bounded_imag_complexifyL2`, `contraction_isUniformlyExponentiallyStable_iff_resolvent_bounded_imag`, `embed_mem_extrapolationGenerator_domain`, `extrapolationGeneratorCLM`, `extrapolationGeneratorCLM_apply_eq_generator`, `extrapolationGeneratorCLM_apply_of_mem_domain`, `resolventEquiv_smul_embed_sub_extrapolationGeneratorCLM`, `clampedDomain`, `mem_clampedDomain_iff`, `clampedDomain_le`, `clampedOperator`, `clampedOperator_domain`, `clampedOperator_apply`, `BoundaryControlNode`, `clampedOp`, `clampedOp_def`, `semigroup_generator_eq`, `mem_clampedOp_domain_iff`, `clampedOp_domain_le`, `clampedOp_apply`, `bdryOp_eq_zero_of_mem_clampedOp`, `clampedObsOp`, `clampedObsOp_apply`, `IsGraphBoundedObs`, `isGraphBoundedObs_iff`, `extrapolatedGenCLM`, `extrapolatedGenCLM_def`, `extrapolatedGenCLM_apply_clampedOp`, `extrapolationControlOp`, `extrapolationControlOp_apply`, `embed_sysOp_eq_add_extrapolationControlOp`, `existsUnique_extrapolationControlOp`, `domain_le_complexifyL2`, `clampedOp_complexifyL2_domain_le`, `mem_clampedOp_complexifyL2_domain_iff`, `boundarySolutionDomainCLM`, `boundarySolutionCLM`, `boundarySolutionCLM_apply`, `coe_boundarySolutionDomainCLM`, `boundarySolutionCLM_mem_domain` …

**Sources**: [Tucsnak & Weiss 2009](https://doi.org/10.1007/978-3-7643-8994-9), *Observation and Control for Operator Semigroups*; [Jacob & Zwart 2012](https://doi.org/10.1007/978-3-0348-0399-1), *Linear Port-Hamiltonian Systems on Infinite-dimensional Spaces*; [Curtain & Zwart 1995](https://doi.org/10.1007/978-1-4612-4224-6), *An Introduction to Infinite-Dimensional Linear Systems Theory*; [Weiss 1989](https://doi.org/10.1137/0327028), *Admissibility of Unbounded Control Operators*


### Complex Dual Semigroups, Adjoint Resolvents, and Reflexive Complex Duality

`PaperLib.Analysis.OperatorSemigroup.ComplexDual` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorSemigroup/ComplexDual.lean) · 42 public theorems · 8 definitions · 985 lines

Flags: 1 formalization caveat

For a complex-linear strongly continuous semigroup `S` (`hS : S.IsComplexLinear`) on a complex normed or Banach space `X`, the continuous `ℂ`-linear Banach transposes `S.complexAdjointOp hS t := ContinuousLinearMap.precomp ℂ (S.complexLinearOperator hS t)` act on the complex dual `StrongDual ℂ X`. Unlike the Hilbert-space sesquilinear adjoint, the Banach transpose is `ℂ`-linear and preserves spectra without complex conjugation.

**Main declarations**

- `TauCeti.Semigroups.StronglyContinuousSemigroup.complexRealOperator`: real-time `ℂ`-linear semigroup operator `S_ℂ(t) : X →L[ℂ] X`.
- `TauCeti.Semigroups.StronglyContinuousSemigroup.complexAdjointOp`, `TauCeti.Semigroups.StronglyContinuousSemigroup.complexAdjointRealOp`: `ℂ`-linear Banach transposes on `StrongDual ℂ X`.
- `TauCeti.Semigroups.StronglyContinuousSemigroup.complexDualDomain`, `TauCeti.Semigroups.StronglyContinuousSemigroup.complexDualGenerator`, `TauCeti.Semigroups.StronglyContinuousSemigroup.complexSunDualSubmodule`: complex dual domain `D(A*)`, closed unbounded complex dual generator `A*`, and complex sun-dual submodule.
- `TauCeti.Semigroups.StronglyContinuousSemigroup.isResolventAt_complexDualGenerator_precomp`, `TauCeti.Semigroups.StronglyContinuousSemigroup.mem_resolventSet_complexDualGenerator_iff`, `TauCeti.Semigroups.StronglyContinuousSemigroup.complexDualGenerator_resolvent_eq_precomp`, `TauCeti.Semigroups.StronglyContinuousSemigroup.complexDualGenerator_spectrum_eq`: exact complex resolvent duality `R(z, A*) = R(z, A)*` and spectral equality `σ(A*) = σ(A)`.
- `TauCeti.Semigroups.StronglyContinuousSemigroup.dense_complexDualDomain_of_reflexive`, `TauCeti.Semigroups.StronglyContinuousSemigroup.complexSunDualSubmodule_eq_top_of_reflexive`, `TauCeti.Semigroups.StronglyContinuousSemigroup.complexDualSemigroup_complexLinearOperator`, `TauCeti.Semigroups.StronglyContinuousSemigroup.complexDualSemigroup_realOperator`, `TauCeti.Semigroups.StronglyContinuousSemigroup.norm_complexDualSemigroup_realOperator`, `TauCeti.Semigroups.StronglyContinuousSemigroup.complexDualSemigroup_complexGenerator_eq`: Phillips–Davies reflexive complex dual semigroup compatibility and generator identification.
- `TauCeti.Semigroups.StronglyContinuousSemigroup.apply_vectorMeasure_setIntegral_realOperator`: Banach-transpose intertwining of vector-measure semigroup integrals over `[0, ∞)`.
- `TauCeti.Semigroups.exists_complexDualSemigroup_witness_lp_two`: concrete infinite-dimensional witness on `lp (fun _ : ℕ ↦ ℂ) 2`.

**Sources**: [Pazy 1983](https://doi.org/10.1007/978-1-4612-5561-1), *Semigroups of Linear Operators and Applications to Partial Differential Equations*; [Yosida 1965](https://doi.org/10.1007/978-3-642-52814-9), *Functional Analysis*; [van Neerven 1992](https://doi.org/10.1007/bfb0085008), *The Adjoint of a Semigroup of Linear Operators*; [Engel & Nagel 2000](https://doi.org/10.1007/b97696), *One-Parameter Semigroups for Linear Evolution Equations*; [Ball 1977](https://doi.org/10.1090/s0002-9939-1977-0442748-6), *Strongly continuous semigroups, weak solutions, and the variation of constants formula*


### Complex Extrapolation Spaces and Extended Semigroups

`PaperLib.Analysis.OperatorSemigroup.ComplexExtrapolation.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorSemigroup/ComplexExtrapolation/Basic.lean) · 43 public theorems · 9 definitions · 780 lines

Constructs the canonical first complex extrapolation Banach space $X_{-1}^{\mathbb{C}}$ associated to any complex-linear strongly continuous semigroup `S` (`hS : S.IsComplexLinear`) on a complex Banach space `X`, avoiding scalar-restriction typeclass diamonds by completing a dedicated complex pre-extrapolation wrapper `ComplexExtrapolationPre S hS`.

**Main declarations**

- **Complex resolvent & extrapolation space**: `TauCeti.Semigroups.StronglyContinuousSemigroup.resolvent_complexGenerator_injective`, `TauCeti.Semigroups.StronglyContinuousSemigroup.complexExtrapNorm_le_mul`, `TauCeti.Semigroups.StronglyContinuousSemigroup.complexExtrapNorm_equiv`, `TauCeti.Semigroups.StronglyContinuousSemigroup.apply_resolvent_complexGenerator_comm`, `TauCeti.Semigroups.StronglyContinuousSemigroup` `.extrapolationShift_mem_resolventSet_complexGenerator`, `OperatorSemigroup.ComplexExtrapolationPre`, `OperatorSemigroup.ComplexExtrapolationSpace`, `OperatorSemigroup.ComplexExtrapolationSpace.embedCLM`, `OperatorSemigroup.ComplexExtrapolationSpace.embed`, `OperatorSemigroup.ComplexExtrapolationSpace.canonicalResolventLiComplex`, `OperatorSemigroup.ComplexExtrapolationSpace.surjective_embedCLM_iff_domain_eq_top`, `OperatorSemigroup.ComplexExtrapolationSpace.complexResolventEquiv`.
- **Extended complex semigroup & generator**: `OperatorSemigroup.ComplexExtrapolationSpace.extSemigroup`, `OperatorSemigroup.ComplexExtrapolationSpace.extSemigroup_isComplexLinear`, `OperatorSemigroup.ComplexExtrapolationSpace.extSemigroup_apply_embedCLM`, `OperatorSemigroup.ComplexExtrapolationSpace.complexGenerator_extSemigroup_domain`, `OperatorSemigroup.ComplexExtrapolationSpace` `.complexGenerator_extSemigroup_apply_embedCLM_of_mem_domain`, `OperatorSemigroup.ComplexExtrapolationSpace.embedCLM_comp_complexResolventEquiv`, `OperatorSemigroup.ComplexExtrapolationSpace` `.complexGenerator_extSemigroup_apply_embedCLM_complexResolventEquiv`.

**Sources**: [Pazy 1983](https://doi.org/10.1007/978-1-4612-5561-1), *Semigroups of Linear Operators and Applications to Partial Differential Equations*; [Arendt, Batty, Hieber & Neubrander 2011](https://doi.org/10.1007/978-3-0348-0087-7), *Vector-valued Laplace Transforms and Cauchy Problems*; [Engel & Nagel 2000](https://doi.org/10.1007/b97696), *One-Parameter Semigroups for Linear Evolution Equations*; [Weiss 1989](https://doi.org/10.1137/0327028), *Admissibility of Unbounded Control Operators*; [Ball 1977](https://doi.org/10.1090/s0002-9939-1977-0442748-6), *Strongly continuous semigroups, weak solutions, and the variation of constants formula*


### Hilbert Extrapolation Duality and Diagonal Complex Multiplication Semigroups

`PaperLib.Analysis.OperatorSemigroup.ComplexExtrapolation.HilbertDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorSemigroup/ComplexExtrapolation/HilbertDuality.lean) · 34 public theorems · 10 definitions · 1,081 lines

Equips `ComplexExtrapolationSpace S hS` with its canonical complex Hilbert space structure when `X` is a complex Hilbert space, develops the Hilbert-adjoint generator `S.complexAdjointGenerator hS` and the continuous `ℂ`-linear extrapolation dual pairing `extrapDualPairing S hS ψ`, proves exponential evolution along adjoint eigenvectors, constructs diagonal complex multiplication semigroups `OperatorSemigroup.ofLpComplexMultiplication` on $\ell^p(\iota, \mathbb{C})$ ($1 \le p < \infty$), and establishes parabolic and oscillatory non-surjectivity and spectral dual-pairing witnesses on $\ell^2(\mathbb{N}, \mathbb{C})$.

**Main declarations**

- **Hilbert extrapolation inner product**: `OperatorSemigroup.ComplexExtrapolationPre.instInnerProductSpace`, `OperatorSemigroup.ComplexExtrapolationSpace.instInnerProductSpace`, `OperatorSemigroup.ComplexExtrapolationSpace.inner_embedCLM`.
- **Hilbert adjoint & extrapolation dual pairing**: `TauCeti.Semigroups.StronglyContinuousSemigroup.complexAdjointGenerator`, `TauCeti.Semigroups.StronglyContinuousSemigroup.mem_complexAdjointGenerator_domain_iff`, `TauCeti.Semigroups.StronglyContinuousSemigroup.complexAdjointGenerator_apply_eq`, `TauCeti.Semigroups.StronglyContinuousSemigroup.isClosed_complexAdjointGenerator`, `TauCeti.Semigroups.StronglyContinuousSemigroup.mem_resolventSet_complexAdjointGenerator_of_mem`, `TauCeti.Semigroups.StronglyContinuousSemigroup.resolvent_complexAdjointGenerator_eq_adjoint`, `TauCeti.Semigroups.StronglyContinuousSemigroup.inner_apply_eq_exp_mul_of_adjoint_eigenvector`, `OperatorSemigroup.ComplexExtrapolationSpace.extrapDualPairing`, `OperatorSemigroup.ComplexExtrapolationSpace.extrapDualPairing_embedCLM`, `OperatorSemigroup.ComplexExtrapolationSpace.extrapDualPairing_extSemigroup_of_eigenvector`, `OperatorSemigroup.ComplexExtrapolationSpace.extrapDualPairing_extSemigroup_of_apply_eq_smul`.
- **Diagonal $\ell^p$ complex multiplication semigroup & witnesses**: `OperatorSemigroup.ofLpComplexMultiplication`, `OperatorSemigroup.isComplexLinear_ofLpComplexMultiplication`, `OperatorSemigroup.ofLpComplexMultiplication_hasGrowthBound`, `OperatorSemigroup.ofLpComplexMultiplication_mem_complexDomain_iff`, `OperatorSemigroup.ofLpComplexMultiplication_complexGenerator_single`, `OperatorSemigroup.ofLpComplexMultiplication_mem_complexAdjointGenerator_domain_iff`, `OperatorSemigroup.ofLpComplexMultiplication_complexAdjointGenerator_single`, `OperatorSemigroup.exists_lp_two_parabolic_complex_extrapolation_witness`, `OperatorSemigroup.exists_lp_two_oscillatory_complex_extrapolation_witness`.

**Sources**: [Pazy 1983](https://doi.org/10.1007/978-1-4612-5561-1), *Semigroups of Linear Operators and Applications to Partial Differential Equations*; [Curtain & Zwart 1995](https://doi.org/10.1007/978-1-4612-4224-6), *An Introduction to Infinite-Dimensional Linear Systems Theory*; [Engel & Nagel 2000](https://doi.org/10.1007/b97696), *One-Parameter Semigroups for Linear Evolution Equations*; [Tucsnak & Weiss 2009](https://doi.org/10.1007/978-3-7643-8994-9), *Observation and Control for Operator Semigroups*


### Generator Cores, Watanabe's Theorem, and Chernoff's Product Formula

`PaperLib.Analysis.OperatorSemigroup.CoreChernoff` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorSemigroup/CoreChernoff.lean) · 32 public theorems · 5 definitions · 960 lines

Flags: 2 formalization caveats

This module develops generator cores and Chernoff approximations for `StronglyContinuousSemigroup` and `ContractionSemigroup` on real Banach spaces:

1. **Watanabe's theorem & core uniqueness**: dense `S`-invariant submodules `D ≤ S.domain` are cores (`LinearPMap.HasCore`) for `S.generator`, including `S.smoothVectors` and `domainPow k`.
2. **Poisson exponential-to-power bound**: for `T : X →L[ℝ] X` with `∀ k, ‖T ^ k‖ ≤ M`, `‖exp (n • (T - id)) x - (T ^ n) x‖ ≤ M * √n * ‖(T - id) x‖`.
3. **Chernoff's product formula**: for `(ω, M)`-power-bounded `V` consistent with `S.generator` on a core `D`, `chernoffApprox V n t x → S.realOperator t x` uniformly on `Set.Icc 0 r`.
4. **Backward-Euler & Lie–Trotter formulas**: Post–Widder resolvent powers, Lie–Trotter products on cores, and domain-authentic nontrivial positive and negative witnesses.

**Main declarations**

- `StronglyContinuousSemigroup.hasCore_generator_of_dense_invariant`, `hasCore_generator_domainPow`, `hasCore_generator_smoothVectors`, `dense_of_hasCore_generator`, `generator_eq_of_hasCore`, `eq_of_hasCore_generator`: Watanabe's theorem and core uniqueness.
- `TauCeti.Semigroups.norm_exp_natCast_smul_sub_id_sub_pow_le`: Poisson exponential-power bound.
- `TauCeti.Semigroups.IsChernoffPowerBounded`, `TauCeti.Semigroups.IsChernoffConsistentOn`, `TauCeti.Semigroups.chernoffApprox`: Chernoff stability, derivative consistency, and approximants.
- `StronglyContinuousSemigroup.tendstoUniformlyOn_chernoffApprox`, `StronglyContinuousSemigroup.tendsto_chernoffApprox`: Chernoff's product theorem.
- `TauCeti.Semigroups.backwardEulerStep`, `ContractionSemigroup.tendsto_backwardEuler_pos`, `ContractionSemigroup.tendsto_lieTrotter_of_hasCore`: backward-Euler and Lie–Trotter formulas.

**Sources**: [Pazy 1983](https://doi.org/10.1007/978-1-4612-5561-1), *Semigroups of Linear Operators and Applications to Partial Differential Equations*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Engel & Nagel 2000](https://doi.org/10.1007/b97696), *One-Parameter Semigroups for Linear Evolution Equations*; [Chernoff 1968](https://doi.org/10.1016/0022-1236(68)90020-7), *Note on product formulas for operator semigroups*; [Engel & Nagel 2001](https://doi.org/10.1007/s002330010042), *One-parameter semigroups for linear evolution equations*


### Extrapolation Spaces and Positive Cones of Strongly Continuous Semigroups

`PaperLib.Analysis.OperatorSemigroup.Extrapolation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorSemigroup/Extrapolation.lean) · 62 public theorems · 14 definitions · 1,240 lines

Constructs the canonical first extrapolation Banach space $X_{-1}$ associated to any strongly continuous semigroup `S` on a real Banach space `X`, establishes norm equivalence across all resolvent points $\mu \in \rho(A)$, builds the dense continuous embedding $X \hookrightarrow X_{-1}$, the extended $C_0$-semigroup $S_{-1}$, the extended resolvent isomorphisms $(\mu - A_{-1})^{-1} : X_{-1} \xrightarrow{\sim} X$, Yosida strong convergence $n (n - A_{-1})^{-1} z \to z$ in $X_{-1}$, the closed proper positive cone $X_{-1,+} = \overline{X_+}^{X_{-1}}$ for positive semigroups on ordered Banach spaces with closed cone (including $X_{-1,+} \cap X = X_+$ and positivity of $(\mu - A_{-1})^{-1}$ and $S_{-1}$), and the continuous dual identification $(X_{-1})^* \simeq \mathcal{G}(A^*)$ with the graph of the dual generator.

**Main declarations**

- **Semigroup positivity**: `TauCeti.Semigroups.StronglyContinuousSemigroup.IsPositive`, `StronglyContinuousSemigroup.IsPositive.resolvent_nonneg`, `StronglyContinuousSemigroup.isPositive_of_resolvent_nonneg`, `StronglyContinuousSemigroup.isPositive_iff_resolvent_nonneg`.
- **Extrapolation norm & space**: `StronglyContinuousSemigroup.extrapolationShift`, `StronglyContinuousSemigroup.extrapolationNorm_le_mul`, `StronglyContinuousSemigroup.extrapolationNorm_equiv`, `TauCeti.Semigroups.ExtrapolationPre`, `TauCeti.Semigroups.ExtrapolationSpace`, `ExtrapolationSpace.embed`, `ExtrapolationSpace.norm_embed`, `ExtrapolationSpace.embed_injective`, `ExtrapolationSpace.denseRange_embed`.
- **Extended resolvent, semigroup, and Yosida convergence**: `ExtrapolationSpace.canonicalResolventLi`, `ExtrapolationSpace.resolventEquiv`, `ExtrapolationSpace.resolventEquiv_embed`, `ExtrapolationSpace.semigroup`, `ExtrapolationSpace.semigroup_apply_embed`, `ExtrapolationSpace.embed_comp_resolventEquiv`, `ExtrapolationSpace.tendsto_smul_resolvent_atTop`, `ExtrapolationSpace.tendsto_nat_smul_embed_resolventEquiv_atTop`.
- **Extrapolation cone & order structure**: `ExtrapolationSpace.nonnegCone`, `ExtrapolationSpace.mem_nonnegCone_iff_forall_resolventEquiv_nonneg`, `ExtrapolationSpace.mem_nonnegCone_iff_eventually_resolventEquiv_nonneg`, `ExtrapolationSpace.embed_mem_nonnegCone_iff`, `ExtrapolationSpace.instPartialOrder`, `ExtrapolationSpace.instIsOrderedAddMonoid`, `ExtrapolationSpace.instPosSMulMono`, `ExtrapolationSpace.instOrderClosedTopology`, `ExtrapolationSpace.embed_nonneg_iff`, `ExtrapolationSpace.resolventEquiv_nonneg`, `ExtrapolationSpace.semigroup_isPositive`.
- **Dual identification, reflexivity, and witnesses**: `ExtrapolationSpace.surjective_inclusionInDoubleDual_iff`, `ExtrapolationSpace.dualPrecompEmbed`, `ExtrapolationSpace.dualGraphEquiv`, `ExtrapolationSpace.dualPrecompEmbed_range`, `ExtrapolationSpace.dualPrecompEmbed_nonneg_iff`, `ExtrapolationSpace.dualPrecompEmbed_range_eq_dualSemigroup_domain`, `TauCeti.Semigroups.exists_positive_semigroup_extrapolation_witness_real`, `TauCeti.Semigroups.exists_not_isPositive_semigroup_finTwo`.

**Sources**: [Pazy 1983](https://doi.org/10.1007/978-1-4612-5561-1), *Semigroups of Linear Operators and Applications to Partial Differential Equations*; [Schaefer 1974](https://doi.org/10.1007/978-3-642-65970-6), *Banach Lattices and Positive Operators*; [Engel & Nagel 2000](https://doi.org/10.1007/b97696), *One-Parameter Semigroups for Linear Evolution Equations*; [Arendt, Grabosch, Greiner et al. 1986](https://doi.org/10.1007/bfb0074922), *One-parameter Semigroups of Positive Operators*; [Weiss 1989](https://doi.org/10.1137/0327028), *Admissibility of Unbounded Control Operators*


### Favard Spaces, Lipschitz Semigroup Orbits, Reflexive Saturation, and Operator-Norm Rigidity

`PaperLib.Analysis.OperatorSemigroup.Favard` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorSemigroup/Favard.lean) · 48 public theorems · 4 definitions · 965 lines

Flags: 1 formalization caveat

Favard saturation spaces, Lipschitz orbit regularity, weak Yosida cluster criteria, reflexive saturation `F₁(S) = D(A)`, and operator-norm difference-quotient / small-jump rigidity for `StronglyContinuousSemigroup` and `ContractionSemigroup` on real normed and Banach spaces, together with separation and small-jump witnesses on `lp (fun _ : ℕ ↦ ℝ) 2`.

**Main declarations**

- `StronglyContinuousSemigroup.HasLocallyLipschitzOrbit`, `StronglyContinuousSemigroup.favardSubmodule`, `StronglyContinuousSemigroup.eFavardSeminorm`, `StronglyContinuousSemigroup.favardSeminorm`, `StronglyContinuousSemigroup.mem_favardSubmodule_iff_eFavardSeminorm_lt_top`
- `StronglyContinuousSemigroup.domain_le_favardSubmodule`, `StronglyContinuousSemigroup.map_mem_favardSubmodule`, `StronglyContinuousSemigroup.norm_realOperator_sub_self_le_of_mem_domain`, `StronglyContinuousSemigroup.eFavardSeminorm_zero_le_of_mem_domain`, `StronglyContinuousSemigroup.mem_favardSubmodule_tfae`
- `StronglyContinuousSemigroup.mem_domain_and_generator_eq_of_weak_tendsto_yosidaApproximation`, `StronglyContinuousSemigroup.favardSubmodule_eq_domain_of_reflexive`
- `StronglyContinuousSemigroup.eq_id_of_forall_pos_exists_norm_realOperator_sub_id_lt`, `StronglyContinuousSemigroup.eq_id_of_tendsto_inv_mul_norm_sub_id_zero`, `StronglyContinuousSemigroup.domain_eq_top_of_norm_sub_id_le`, `StronglyContinuousSemigroup.continuous_of_norm_sub_id_le`, `StronglyContinuousSemigroup.exists_le_and_lt_norm_sub_id_of_not_continuous`, `TauCeti.Semigroups.exists_mem_and_exists_notMem_favardSubmodule_lp_two`

**Sources**: [Pazy 1983](https://doi.org/10.1007/978-1-4612-5561-1), *Semigroups of Linear Operators and Applications to Partial Differential Equations*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Engel & Nagel 2000](https://doi.org/10.1007/b97696), *One-Parameter Semigroups for Linear Evolution Equations*; [van Neerven 1992](https://doi.org/10.1007/bfb0085008), *The Adjoint of a Semigroup of Linear Operators*; [Engel & Nagel 2001](https://doi.org/10.1007/s002330010042), *One-parameter semigroups for linear evolution equations*


### Eventual and Immediate Norm Continuity and Compactness of Operator Semigroups

`PaperLib.Analysis.OperatorSemigroup.Regularity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorSemigroup/Regularity.lean) · 74 public theorems · 6 definitions · 953 lines

This module develops operator-norm continuity and compactness regularity classes for strongly continuous one-parameter semigroups (`TauCeti.Semigroups.StronglyContinuousSemigroup`) and contraction semigroups (`TauCeti.Semigroups.ContractionSemigroup`) on real normed and Banach spaces:

1. **Regularity classes**: `IsNormContinuousAfter`, `IsEventuallyNormContinuous`, `IsImmediatelyNormContinuous`, `IsCompactAfter`, `IsEventuallyCompact`, and `IsImmediatelyCompact`, with `ℝ`, `ℝ≥0`, and `ContinuousOn` `(0, ∞)` characterizations.
2. **Persistence, Ascoli upgrade, and functorial invariance**: single-time compactness persistence, F. Riesz characterization at `0`, right-continuity at `t ≥ t₀` and two-sided norm continuity at `t > t₀` from compactness at `t₀` via Ascoli's theorem, and invariance under `expShift` and `similar`.
3. **Pazy's characterization**: operator-valued Bochner Laplace integral formula for `R(λ, A)`, Hahn–Banach Bochner permanence of compact operators, compactness of local operator orbit integrals, and the three-way equivalence `isImmediatelyCompact_tfae`.
4. **Infinite-dimensional `ℓ²(ℕ)` separation witnesses**: the diagonal heat semigroup with multiplier `m n = n + 1` is immediately compact yet discontinuous in operator norm at `0`, while `StronglyContinuousSemigroup.id` on `ℓ²(ℕ)` is uniformly continuous yet not eventually compact.

**Main declarations**

- `StronglyContinuousSemigroup.IsNormContinuousAfter`, `IsEventuallyNormContinuous`, `IsImmediatelyNormContinuous`, `IsCompactAfter`, `IsEventuallyCompact`, `IsImmediatelyCompact`.
- `StronglyContinuousSemigroup.isCompactOperator_of_le`, `isCompactOperator_zero_iff_finiteDimensional`, `tendsto_sub_id_comp_of_isCompactOperator`, `continuousWithinAt_Ici_realOperator_of_isCompactOperator`, `continuousAt_realOperator_of_isCompactOperator`, `IsCompactAfter.isNormContinuousAfter`, `IsEventuallyCompact.isEventuallyNormContinuous`, `IsImmediatelyCompact.isImmediatelyNormContinuous`.
- `StronglyContinuousSemigroup.isNormContinuousAfter_expShift_iff`, `isNormContinuousAfter_similar_iff`, `isCompactAfter_expShift_iff`, `isCompactAfter_similar_iff`, `hasCompactResolvent_generator_expShift_iff`, `hasCompactResolvent_generator_similar_iff`.
- `StronglyContinuousSemigroup.IsImmediatelyNormContinuous.generator_resolvent_eq_integral`, `isCompactOperator_intervalIntegral_realOperator`, `isImmediatelyCompact_tfae`, `isImmediatelyCompact_iff`, `isImmediatelyCompact_iff_forall_resolventSet`.
- `ContractionSemigroup.ofLpMultiplication_nat_isImmediatelyCompact`, `StronglyContinuousSemigroup.not_id_lp_two_nat_isEventuallyCompact`, `exists_isImmediatelyCompact_and_not_continuousAt_zero_lp_two`, `exists_continuous_and_not_isEventuallyCompact_lp_two`.

**Sources**: [Pazy 1983](https://doi.org/10.1007/978-1-4612-5561-1), *Semigroups of Linear Operators and Applications to Partial Differential Equations*; [Arendt, Batty, Hieber & Neubrander 2011](https://doi.org/10.1007/978-3-0348-0087-7), *Vector-valued Laplace Transforms and Cauchy Problems*; [Engel & Nagel 2000](https://doi.org/10.1007/b97696), *One-Parameter Semigroups for Linear Evolution Equations*; [Engel & Nagel 2001](https://doi.org/10.1007/s002330010042), *One-parameter semigroups for linear evolution equations*; [Komatsu 1966](https://doi.org/10.2140/pjm.1966.19.285), *Fractional powers of operators*


### Dual Semigroups, the Sun-Dual Banach Space, and Phillips' Reflexive Adjoint Theory

`PaperLib.Analysis.OperatorSemigroup.SunDual` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorSemigroup/SunDual.lean) · 62 public theorems · 10 definitions · 1,008 lines

For a strongly continuous semigroup `S` on a real normed space `X`, the dual transposes `S.adjointOp t` satisfy `S.adjointOp 0 = id`, `S.adjointOp (s + t) = S.adjointOp s ∘L S.adjointOp t`, and `‖S.adjointOp t‖ = ‖S t‖`, yet `t ↦ S.adjointOp t φ` need only be weak-$^*$ continuous. Following R. S. Phillips, this module defines the **sun-dual submodule** `S.sunDualSubmodule` of functionals with norm-continuous adjoint orbits at `0`, constructs the **sun-dual semigroup** `S.sunDual`, proves `S.dualDomain.topologicalClosure = S.sunDualSubmodule` on Banach spaces, and establishes `S.sunDualSubmodule = ⊤` and `(S.dualSemigroup hrefl).generator = S.dualGenerator` on reflexive Banach spaces.

**Main declarations**

- `StronglyContinuousSemigroup.adjointOp`, `StronglyContinuousSemigroup.adjointRealOp`, `StronglyContinuousSemigroup.dualDomain`, `StronglyContinuousSemigroup.dualGenerator`, `StronglyContinuousSemigroup.sunDualSubmodule`: continuous dual transposes, dual generator `A*`, and Phillips' sun-dual submodule `X^⊙(S)`.
- `StronglyContinuousSemigroup.sunDual`, `ContractionSemigroup.sunDual`: restricted sun-dual semigroups on `X^⊙(S)`.
- `StronglyContinuousSemigroup.isResolventAt_dualGenerator_precomp_resolvent`, `StronglyContinuousSemigroup.norm_adjointRealOp_sub_self_le`, `StronglyContinuousSemigroup.tendsto_smul_precomp_resolvent_atTop`, `StronglyContinuousSemigroup.topologicalClosure_dualDomain_eq_sunDualSubmodule`: adjoint resolvent duality, Lipschitz dual-orbit bound, and `closure D(A*) = X^⊙(S)`.
- `StronglyContinuousSemigroup.dense_dualDomain_of_reflexive`, `StronglyContinuousSemigroup.sunDualSubmodule_eq_top_of_reflexive`, `StronglyContinuousSemigroup.dualSemigroup`, `ContractionSemigroup.dualSemigroup`, `StronglyContinuousSemigroup.dualSemigroup_generator_eq_dualGenerator`, `exists_mem_sunDualSubmodule_notMem_dualDomain_lp_two`: reflexive duality and `ℓ²(ℕ)` witness.

**Sources**: [Pazy 1983](https://doi.org/10.1007/978-1-4612-5561-1), *Semigroups of Linear Operators and Applications to Partial Differential Equations*; [Yosida 1965](https://doi.org/10.1007/978-3-642-52814-9), *Functional Analysis*; [van Neerven 1992](https://doi.org/10.1007/bfb0085008), *The Adjoint of a Semigroup of Linear Operators*; [Engel & Nagel 2000](https://doi.org/10.1007/b97696), *One-Parameter Semigroups for Linear Evolution Equations*; [Ball 1977](https://doi.org/10.1090/s0002-9939-1977-0442748-6), *Strongly continuous semigroups, weak solutions, and the variation of constants formula*


