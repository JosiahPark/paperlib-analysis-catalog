# Dirichlet Form

Area `PaperLib.Analysis.DirichletForm` of DeepMind's PaperLib: 23 modules, 726 public theorems, 220 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ActiveMainPart` | 24 | Active Main Part, Truncated Forms, and Killing Part of a Dirichlet Form |
| `AdmissiblePerturbation` | 3 | Admissible Measure Perturbations and Closability |
| `AlgebraProperty` | 17 | Resolvent Approximation and Algebra Property of Dirichlet Forms |
| `Basic` | 60 | Foundations of Beurling–Deny and Kigami Dirichlet Forms |
| `BeurlingDenyOuhabaz` | 26 | Beurling–Deny Criteria, Sub-Markovian Forms, and Ouhabaz Domination |
| `Capacity` | 33 | Regular Dirichlet Forms, Outer Capacity, Continuity, and Measure Domination |
| `ClosedSymmetricForm` | 66 | Closed Symmetric Forms, Associated Operators, and Contraction Semigroups |
| `Domination` | 13 | Semigroup Domination of Dirichlet Forms (Ouhabaz and Schmidt Criteria) |
| `Form` | 54 | Closed Markov Forms, Dirichlet Forms, Order Predicates, and Natural Order |
| `FormExtension` | 49 | Positive Local Forms on Compactly Supported Continuous Functions and Dense Sublattice Extensions |
| `FormRepresentation` | 9 | Radon Measure Representation of Positive Local Forms on Compactly Supported Continuous Functions |
| `GelfandBoundary` | 51 | Gelfand Boundary Representation for Regular Dirichlet Forms |
| `GelfandClosure` | 9 | Closed Ideals on the Gelfand Spectrum and Ambient Closure Identification |
| `MeasurePerturbation` | 31 | Measure Perturbations of Regular Dirichlet Forms |
| `OrderIdeal` | 15 | Order Ideals, Algebraic Ideals, and Lattice Stability of Dirichlet Forms |
| `PathGraph` | 79 | Path-Graph Dirichlet Energy, 3-Edge Harmonic Subdivision, and Spectral Decimation |
| `PerturbationDensity` | 7 | Core Density and Dirichlet Form Structure of Measure Perturbations |
| `PerturbationDomination` | 6 | Domination Characterization for Measure Perturbations of Regular Dirichlet Forms |
| `QuasiContinuous` | 20 | Choquet Inner Regularity, Compact Capacity, Equilibrium Potentials, and Quasi-Continuity |
| `Semigroup` | 60 | Complexification, Contraction Semigroup, and Second Beurling–Deny Criterion |
| `SubMarkovianLp` | 5 | Consistent Sub-Markovian $L^p$ Contraction Semigroups |
| `SymmetricFormConvergence` | 50 | Closed Convex Invariance, Monotone Form Convergence, and Closability |
| `TruncatedForm` | 39 | Truncated Pre-Forms and Resolvent Approximations of a Dirichlet Form |

### Active Main Part, Truncated Forms, and Killing Part of a Dirichlet Form

`PaperLib.Analysis.DirichletForm.ActiveMainPart` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DirichletForm/ActiveMainPart.lean) · 24 public theorems · 23 definitions · 1,236 lines

Closed truncated Dirichlet forms $Q_\varphi$ (`partForm`) as the Hilbert closure of `prePartForm` (`[S18, Prop 2.1]`), active main part $Q^{(M)}$ (`activeMainPart`) as the monotone supremum over $[0, 1]$-cutoffs $\varphi \in D(Q)$, domination $Q \preceq_{\mathrm{dom}} Q^{(M)}$ and maximality (`[S18, Thm 3.6 & 3.19]`), positivity, locality, and monotonicity of `killingPart` (`[S18, Lem 3.11 & Lem B.1]`), and `[Nontrivial]` `Bool` witnesses.

**Main declarations**

- `Analysis.DirichletForm.partForm` and bounded-domain / order / cutoff-antitonicity theorems (`mem_partForm_domain_iff_of_memLp_top`, `partForm_form_eq_of_memLp_top`, `le_partForm`, `partForm_antitone`).
- `Analysis.DirichletForm.Cutoff`, `Analysis.DirichletForm.activeMainPart`, domination (`dominates_activeMainPart`), and maximality (`le_activeMainPart_of_dominates`).
- `Analysis.DirichletForm.killingPart`, positivity/locality/monotonicity, and `Analysis.DirichletForm.HasZeroKillingPart`.
- `Bool` witnesses (`boolTwoPoint_activeMainPart`, `hasZeroKillingPart_boolTwoPoint`, `boolPureKilling_activeMainPart`, `not_hasZeroKillingPart_boolPureKilling`).

**Literature-linked results**

- *theorem, close match* — Proved results on closed symmetric bilinear forms, Beurling-Deny-Ouhabaz Markovian semigroups, measure perturbations, and discrete harmonic forms in DirichletForm.ActiveMainPart (Active Main Part, Truncated Forms, and Killing Part of a Dirichlet Form). (15 declarations; Stollmann & Voigt 1996; Ouhabaz 1996; Beurling & Deny 1959)
- *theorem, close match* — Proved results on closed symmetric bilinear forms, Beurling-Deny-Ouhabaz Markovian semigroups, measure perturbations, and discrete harmonic forms in DirichletForm.ActiveMainPart (Active Main Part, Truncated Forms, and Killing Part of a Dirichlet Form). (9 declarations; Stollmann & Voigt 1996; Ouhabaz 1996; Beurling & Deny 1959)

**Sources**: [Fukushima, Oshima & Takeda 2010](https://doi.org/10.1515/9783110218091), *Dirichlet Forms and Symmetric Markov Processes*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Stollmann & Voigt 1996](https://doi.org/10.1007/bf00396775), *Perturbation of Dirichlet forms by measures*; [Ouhabaz 1996](https://doi.org/10.1007/bf00275797), *Invariance of closed convex sets and domination criteria for semigroups*; [Beurling & Deny 1959](https://doi.org/10.1073/pnas.45.2.208), *Dirichlet Spaces*


### Admissible Measure Perturbations and Closability

`PaperLib.Analysis.DirichletForm.AdmissiblePerturbation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DirichletForm/AdmissiblePerturbation.lean) · 3 public theorems · 3 definitions · 983 lines

Hilbert-space Banach--Saks theorem (`hilbert_banach_saks`), weak-compactness closure criterion (`mem_topologicalClosure_of_bounded_tendsto_Lp`), and the characterization of admissibility by closability of $Q^c_{O,\mu}$ (`[Sto92, Thm 1.2]`, `isAdmissiblePair_iff_isClosableForm_prePerturbForm`).

**Main declarations**

- `Analysis.hilbert_banach_saks`: every bounded sequence in a real Hilbert space admits a subsequence whose Cesaro means converge in norm.
- `Analysis.DirichletForm.mem_topologicalClosure_of_bounded_tendsto_Lp`: weak-to-strong closure criterion in `ClosedMarkovForm.FormHilbert`.
- `Analysis.DirichletForm.isAdmissiblePair_iff_isClosableForm_prePerturbForm`: characterization of admissibility by closability of `prePerturbForm Q O μ`.

**Literature-linked results**

- *theorem, close match* — Proved results on closed symmetric bilinear forms, Beurling-Deny-Ouhabaz Markovian semigroups, measure perturbations, and discrete harmonic forms in DirichletForm.AdmissiblePerturbation (Admissible Measure Perturbations and Closability). (3 declarations; Stollmann & Voigt 1996; Ouhabaz 1996; Beurling & Deny 1959)

**Sources**: [Fukushima, Oshima & Takeda 2010](https://doi.org/10.1515/9783110218091), *Dirichlet Forms and Symmetric Markov Processes*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Stollmann & Voigt 1996](https://doi.org/10.1007/bf00396775), *Perturbation of Dirichlet forms by measures*; [Ouhabaz 1996](https://doi.org/10.1007/bf00275797), *Invariance of closed convex sets and domination criteria for semigroups*; [Beurling & Deny 1959](https://doi.org/10.1073/pnas.45.2.208), *Dirichlet Spaces*


### Resolvent Approximation and Algebra Property of Dirichlet Forms

`PaperLib.Analysis.DirichletForm.AlgebraProperty` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DirichletForm/AlgebraProperty.lean) · 17 public theorems · 3 definitions · 1,321 lines

Resolvent-approximating bilinear forms $\mathcal{E}^{(\beta)}(u, v) = \beta \langle u - \beta R_\beta u, v \rangle_{L^2(\mu)}$ (`[FOT11, Lem 1.3.4]`), the Kadison–Schwarz inequality for sub-Markovian resolvents, and the Fukushima–Oshima–Takeda algebra property and Leibniz square-root inequality on $D(Q) \cap L^\infty(\mu)$ (`[FOT11, Thm 1.4.2]`).

**Main declarations**

- `Analysis.DirichletForm.approxForm`, `Analysis.DirichletForm.approxForm_def`, `Analysis.DirichletForm.approxForm_apply`, `Analysis.DirichletForm.approxForm_symm`, `Analysis.DirichletForm.approxForm_nonneg`, `Analysis.DirichletForm.approxForm_mono`, `Analysis.DirichletForm.approxForm_le_form`, `Analysis.DirichletForm.tendsto_smul_resolvent_atTop`, `Analysis.DirichletForm.tendsto_approxForm_self`, `Analysis.DirichletForm.tendsto_approxForm`, `Analysis.DirichletForm.mem_domain_iff_bddAbove_approxForm`, `Analysis.DirichletForm.form_eq_iSup_approxForm`: resolvent approximation of Dirichlet forms (`[FOT11, Lem 1.3.4]`).
- `Analysis.mulLpOfMemLpTop`, `Analysis.mulLpOfMemLpTop_def`, `Analysis.mulLpOfMemLpTop_coeFn`, `Analysis.DirichletForm.kadison_schwarz_smul_resolvent`, `Analysis.DirichletForm.mul_mem_of_memLp_top`, `Analysis.DirichletForm.sqrt_form_mul_le`, `Analysis.DirichletForm.sq_mem_of_memLp_top`: Kadison–Schwarz inequality for sub-Markovian resolvents and the algebra property of $D(Q) \cap L^\infty(\mu)$ (`[FOT11, Thm 1.4.2]`).

**Literature-linked results**

- *theorem, close match* — Proved results on closed symmetric bilinear forms, Beurling-Deny-Ouhabaz Markovian semigroups, measure perturbations, and discrete harmonic forms in DirichletForm.AlgebraProperty (Resolvent Approximation and Algebra Property of Dirichlet Forms). (15 declarations; Beurling & Deny 1959; Sturm 1994; Fukushima 1971)
- *theorem, close match* — Proved results on closed symmetric bilinear forms, Beurling-Deny-Ouhabaz Markovian semigroups, measure perturbations, and discrete harmonic forms in DirichletForm.AlgebraProperty (Resolvent Approximation and Algebra Property of Dirichlet Forms). (2 declarations; Beurling & Deny 1959; Sturm 1994; Fukushima 1971)

**Sources**: [Fukushima, Oshima & Takeda 2010](https://doi.org/10.1515/9783110218091), *Dirichlet Forms and Symmetric Markov Processes*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Beurling & Deny 1959](https://doi.org/10.1073/pnas.45.2.208), *Dirichlet Spaces*; [Sturm 1994](https://doi.org/10.1515/crll.1994.456.173), *Analysis on local Dirichlet spaces. I. Recurrence, conservativeness and L^p-Liouville properties*; [Fukushima 1971](https://doi.org/10.1090/s0002-9947-1971-0295435-0), *Dirichlet Spaces and Strong Markov Processes*


### Foundations of Beurling–Deny and Kigami Dirichlet Forms

`PaperLib.Analysis.DirichletForm.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DirichletForm/Basic.lean) · 60 public theorems · 7 definitions · 637 lines

Core definitions, algebraic inequalities, weak Laplacian characterization, discrete-Laplacian bridges, and finite-dimensional realizations for Beurling–Deny Dirichlet forms on `Lp ℝ 2 μ` and Kigami finite Dirichlet forms on finite vertex sets.

**Main declarations**

- `Analysis.unitCutoff`, `Analysis.abs_unitCutoff_sub_le`, `Analysis.sq_unitCutoff_sub_le`, `Analysis.lipschitzWith_unitCutoff`, `Analysis.isNormalContraction_unitCutoff`: unit-interval normal contraction API.
- `Analysis.IsBeurlingDenyDirichletForm`, `Analysis.IsBeurlingDenyDirichletForm.polarization`, `Analysis.IsBeurlingDenyDirichletForm.sq_le_mul`, `Analysis.IsBeurlingDenyDirichletForm.abs_le_sqrt_mul_sqrt`, `Analysis.IsBeurlingDenyDirichletForm.energyOne_nonneg`, `Analysis.IsWeakDirichletLaplacian`, `Analysis.IsWeakDirichletLaplacian.unique_of_dense`: Beurling–Deny Dirichlet forms and weak Laplacians on `MeasureTheory.Lp ℝ 2 μ`.
- `Analysis.IsKigamiFiniteDirichletForm`, `Analysis.IsKigamiFiniteDirichletForm.smul`, `Analysis.IsKigamiFiniteDirichletForm.add`, `Analysis.levelZeroEnergyBilin`, `Analysis.isKigamiFiniteDirichletForm_levelZeroEnergyBilin`, `Analysis.toCountL2DirichletForm`, `Analysis.isBeurlingDenyDirichletForm_toCountL2`: Kigami finite Dirichlet forms and bridges to `Analysis.IsDiscreteLaplacian` and `Lp ℝ 2 Measure.count`.
- `Analysis.twoPointEnergyBilin`, `Analysis.isKigamiFiniteDirichletForm_twoPointEnergyBilin`, `Analysis.not_isKigamiFiniteDirichletForm_zero`, `Analysis.not_isKigamiFiniteDirichletForm_neg_twoPoint`, `Analysis.isBeurlingDenyDirichletForm_twoPointCount`, `Analysis.not_isBeurlingDenyDirichletForm_neg_twoPointCount`, `Analysis.isWeakDirichletLaplacian_twoPointCount_zero`, `Analysis.not_isWeakDirichletLaplacian_twoPointCount_one`: concrete `[Nontrivial]` witnesses.

**Literature-linked results**

- *theorem, close match* — Proved results on closed symmetric bilinear forms, Beurling-Deny-Ouhabaz Markovian semigroups, measure perturbations, and discrete harmonic forms in DirichletForm.Basic (Foundations of Beurling-Deny and Kigami Dirichlet Forms). (15 declarations; Beurling & Deny 1959; Sturm 1994; Fukushima 1971)
- *theorem, close match* — Proved results on closed symmetric bilinear forms, Beurling-Deny-Ouhabaz Markovian semigroups, measure perturbations, and discrete harmonic forms in DirichletForm.Basic (Foundations of Beurling-Deny and Kigami Dirichlet Forms). (15 declarations; Beurling & Deny 1959; Sturm 1994; Fukushima 1971)
- *theorem, close match* — Proved results on closed symmetric bilinear forms, Beurling-Deny-Ouhabaz Markovian semigroups, measure perturbations, and discrete harmonic forms in DirichletForm.Basic (Foundations of Beurling-Deny and Kigami Dirichlet Forms). (15 declarations; Beurling & Deny 1959; Sturm 1994; Fukushima 1971)
- *theorem, close match* — Proved results on closed symmetric bilinear forms, Beurling-Deny-Ouhabaz Markovian semigroups, measure perturbations, and discrete harmonic forms in DirichletForm.Basic (Foundations of Beurling-Deny and Kigami Dirichlet Forms). (15 declarations; Beurling & Deny 1959; Sturm 1994; Fukushima 1971)

**Sources**: [Fukushima, Oshima & Takeda 2010](https://doi.org/10.1515/9783110218091), *Dirichlet Forms and Symmetric Markov Processes*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Beurling & Deny 1959](https://doi.org/10.1073/pnas.45.2.208), *Dirichlet Spaces*; [Sturm 1994](https://doi.org/10.1515/crll.1994.456.173), *Analysis on local Dirichlet spaces. I. Recurrence, conservativeness and L^p-Liouville properties*; [Fukushima 1971](https://doi.org/10.1090/s0002-9947-1971-0295435-0), *Dirichlet Spaces and Strong Markov Processes*


### Beurling–Deny Criteria, Sub-Markovian Forms, and Ouhabaz Domination

`PaperLib.Analysis.DirichletForm.BeurlingDenyOuhabaz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DirichletForm/BeurlingDenyOuhabaz.lean) · 26 public theorems · 7 definitions · 910 lines

Order-theoretic criteria on $L^2(\mu)$ for closed symmetric nonnegative forms over an arbitrary measure space $(\alpha, \mu)$:

1. **First Beurling–Deny criterion**: positivity of the contraction semigroup is equivalent to form-domain stability and contraction under `u ↦ |u|` (and under `u ↦ u ⊔ 0`).
2. **Second Beurling–Deny criterion and Dirichlet forms**: for a positive semigroup, unit-interval contractivity (`0 ≤ f ≤ 1` a.e. implies `0 ≤ S(t)f ≤ 1` a.e.) is equivalent to form-domain stability and contraction under `u ↦ min u 1` on nonnegative elements of the form domain, and implies `L^∞`-contractivity on `L^2(μ) ∩ L^∞(μ)`.
3. **Ouhabaz's semigroup domination criterion**: for two closed symmetric forms on `L^2(μ)` with positive semigroups `S` and `T`, `0 ≤ S(t) ≤ T(t)` for all `t ≥ 0` holds if and only if `D(a)` is an order ideal of `D(b)` and `b(u, v) ≤ a(u, v)` for all `0 ≤ u, v ∈ D(a)`.

**Main declarations**

- `Analysis.lpUnitCap`, `Analysis.lpClamp01`: unit truncation `x ↦ min (f x) 1` and `[0, 1]`-clamp `x ↦ min (max (f x) 0) 1` on `Lp ℝ 2 μ`.
- `Analysis.ClosedSymmetricForm.IsPositiveSemigroup`, `Analysis.ClosedSymmetricForm.isPositiveSemigroup_iff_posPart`, `Analysis.ClosedSymmetricForm.isPositiveSemigroup_iff_abs`, `Analysis.ClosedSymmetricForm.resolvent_nonneg_of_isPositiveSemigroup`.
- `Analysis.ClosedSymmetricForm.IsSubMarkovian`, `Analysis.ClosedSymmetricForm.IsDirichletForm`, `Analysis.ClosedSymmetricForm.isSubMarkovian_iff_unitCap`, `Analysis.ClosedSymmetricForm.isSubMarkovian_iff_isDirichletForm`, `Analysis.ClosedSymmetricForm.eLpNorm_semigroup_top_le`, `Analysis.ClosedSymmetricForm.abs_smul_resolvent_ae_le`.
- `Analysis.IsFormIdeal`, `Analysis.ClosedSymmetricForm.resolvent_le_resolvent_iff_semigroup_le`, `Analysis.ClosedSymmetricForm.semigroup_le_semigroup_iff`.
- `Analysis.isDirichletForm_zeroSymmetricForm`, `Analysis.isDirichletForm_innerProductSymmetricForm`, `Analysis.semigroup_innerProduct_le_zeroSymmetricForm`.

**Literature-linked results**

- *theorem, close match* — Proved results on closed symmetric bilinear forms, Beurling-Deny-Ouhabaz Markovian semigroups, measure perturbations, and discrete harmonic forms in DirichletForm.BeurlingDenyOuhabaz (Beurling-Deny Criteria, Sub-Markovian Forms, and Ouhabaz Domination). (15 declarations; Ouhabaz 1996; Beurling & Deny 1959; Stollmann & Voigt 1996)
- *theorem, close match* — Proved results on closed symmetric bilinear forms, Beurling-Deny-Ouhabaz Markovian semigroups, measure perturbations, and discrete harmonic forms in DirichletForm.BeurlingDenyOuhabaz (Beurling-Deny Criteria, Sub-Markovian Forms, and Ouhabaz Domination). (11 declarations; Ouhabaz 1996; Beurling & Deny 1959; Stollmann & Voigt 1996)

**Sources**: [Fukushima, Oshima & Takeda 2010](https://doi.org/10.1515/9783110218091), *Dirichlet Forms and Symmetric Markov Processes*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Ouhabaz 1996](https://doi.org/10.1007/bf00275797), *Invariance of closed convex sets and domination criteria for semigroups*; [Beurling & Deny 1959](https://doi.org/10.1073/pnas.45.2.208), *Dirichlet Spaces*; [Stollmann & Voigt 1996](https://doi.org/10.1007/bf00396775), *Perturbation of Dirichlet forms by measures*


### Regular Dirichlet Forms, Outer Capacity, Continuity, and Measure Domination

`PaperLib.Analysis.DirichletForm.Capacity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DirichletForm/Capacity.lean) · 33 public theorems · 5 definitions · 884 lines

Lattice closure and strong submodularity of the squared form norm on a Beurling--Deny Dirichlet form domain, canonical embedding of compactly supported continuous functions `C_c(X, ℝ)` into `Lp ℝ 2 m`, regular Dirichlet forms, open-set capacity `openCap`, outer capacity `cap`, strong subadditivity, countable subadditivity, upward continuity along monotone sequences of open sets, downward continuity along antitone sequences of compact sets, and measure domination `m A ≤ cap Q A`.

**Main declarations**

- `Analysis.DirichletForm.form_abs_le`, `Analysis.DirichletForm.sup_mem_domain`, `Analysis.DirichletForm.inf_mem_domain`, `Analysis.DirichletForm.formNormSq_sup_add_inf_le`: lattice closure and strong submodularity of the squared form norm on `Q.domain`.
- `Analysis.DirichletForm.toLpOfCc`, `Analysis.DirichletForm.ccSubmodule`, `Analysis.IsRegularDirichletForm`, `Analysis.isRegularDirichletForm_iff_forall_lt`: embedding of `C_c(X, ℝ)` into `Lp ℝ 2 m` and regular Dirichlet forms.
- `Analysis.DirichletForm.openCap`, `Analysis.DirichletForm.cap`, `Analysis.DirichletForm.cap_eq_openCap`, `Analysis.DirichletForm.cap_mono`, `Analysis.DirichletForm.openCap_union_add_inter_le`, `Analysis.DirichletForm.openCap_iUnion_le`, `Analysis.DirichletForm.cap_iUnion_le`, `Analysis.DirichletForm.cap_iUnion_eq_iSup_of_isOpen`, `Analysis.DirichletForm.cap_iInter_eq_iInf_of_isCompact`, `Analysis.DirichletForm.measure_le_cap`: open capacity, outer capacity, strong subadditivity, continuity along monotone open and compact sequences, and measure domination.

**Literature-linked results**

- *theorem, close match* — Proved results on closed symmetric bilinear forms, Beurling-Deny-Ouhabaz Markovian semigroups, measure perturbations, and discrete harmonic forms in DirichletForm.Capacity (Regular Dirichlet Forms, Outer Capacity, Continuity, and Measure Domination). (15 declarations; Beurling & Deny 1959; Sturm 1994; Fukushima 1971)
- *theorem, close match* — Proved results on closed symmetric bilinear forms, Beurling-Deny-Ouhabaz Markovian semigroups, measure perturbations, and discrete harmonic forms in DirichletForm.Capacity (Regular Dirichlet Forms, Outer Capacity, Continuity, and Measure Domination). (15 declarations; Beurling & Deny 1959; Sturm 1994; Fukushima 1971)
- *theorem, close match* — Proved results on closed symmetric bilinear forms, Beurling-Deny-Ouhabaz Markovian semigroups, measure perturbations, and discrete harmonic forms in DirichletForm.Capacity (Regular Dirichlet Forms, Outer Capacity, Continuity, and Measure Domination). (3 declarations; Beurling & Deny 1959; Sturm 1994; Fukushima 1971)

**Sources**: [Fukushima, Oshima & Takeda 2010](https://doi.org/10.1515/9783110218091), *Dirichlet Forms and Symmetric Markov Processes*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Beurling & Deny 1959](https://doi.org/10.1073/pnas.45.2.208), *Dirichlet Spaces*; [Sturm 1994](https://doi.org/10.1515/crll.1994.456.173), *Analysis on local Dirichlet spaces. I. Recurrence, conservativeness and L^p-Liouville properties*; [Fukushima 1971](https://doi.org/10.1090/s0002-9947-1971-0295435-0), *Dirichlet Spaces and Strong Markov Processes*


### Closed Symmetric Forms, Associated Operators, and Contraction Semigroups

`PaperLib.Analysis.DirichletForm.ClosedSymmetricForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DirichletForm/ClosedSymmetricForm.lean) · 66 public theorems · 15 definitions · 916 lines

Flags: 2 formalization caveats

Hilbert-space theory of closed, densely defined, symmetric, nonnegative bilinear forms on a real Hilbert space `H`: form Hilbert space, weak sequential lower semicontinuity, Lax–Milgram resolvents, associated self-adjoint generators and symmetric contraction semigroups, and the resolvent-quotient characterization of the form domain.

**Main declarations**

- `Analysis.ClosedSymmetricForm`, `Analysis.ClosedSymmetricForm.ext`, `Analysis.ClosedSymmetricForm.ext_diag`, `Analysis.ClosedSymmetricForm.formNormSq`, `Analysis.ClosedSymmetricForm.formNorm`, `Analysis.FormHilbert`.
- `Analysis.ClosedSymmetricForm.exists_mem_domain_and_form_le_liminf`.
- `Analysis.ClosedSymmetricForm.resolvent`, `Analysis.ClosedSymmetricForm.resolventFun`, `Analysis.ClosedSymmetricForm.operator`, `Analysis.ClosedSymmetricForm.isSelfAdjoint_operator`, `Analysis.ClosedSymmetricForm.semigroup`, `Analysis.ClosedSymmetricForm.semigroup_symm`, `Analysis.ClosedSymmetricForm.mem_domain_of_bdd_resolvent_quotient`.

**Literature-linked results**

- *theorem, close match* — Proved results on closed symmetric bilinear forms, Beurling-Deny-Ouhabaz Markovian semigroups, measure perturbations, and discrete harmonic forms in DirichletForm.ClosedSymmetricForm (Closed Symmetric Forms, Associated Operators, and Contraction Semigroups). (15 declarations; Ouhabaz 1996; Beurling & Deny 1959; Stollmann & Voigt 1996)
- *theorem, close match* — Proved results on closed symmetric bilinear forms, Beurling-Deny-Ouhabaz Markovian semigroups, measure perturbations, and discrete harmonic forms in DirichletForm.ClosedSymmetricForm (Closed Symmetric Forms, Associated Operators, and Contraction Semigroups). (15 declarations; Ouhabaz 1996; Beurling & Deny 1959; Stollmann & Voigt 1996)
- *theorem, close match* — Proved results on closed symmetric bilinear forms, Beurling-Deny-Ouhabaz Markovian semigroups, measure perturbations, and discrete harmonic forms in DirichletForm.ClosedSymmetricForm (Closed Symmetric Forms, Associated Operators, and Contraction Semigroups). (15 declarations; Ouhabaz 1996; Beurling & Deny 1959; Stollmann & Voigt 1996)
- *theorem, close match* — Proved results on closed symmetric bilinear forms, Beurling-Deny-Ouhabaz Markovian semigroups, measure perturbations, and discrete harmonic forms in DirichletForm.ClosedSymmetricForm (Closed Symmetric Forms, Associated Operators, and Contraction Semigroups). (15 declarations; Ouhabaz 1996; Beurling & Deny 1959; Stollmann & Voigt 1996)
- *theorem, close match* — Proved results on closed symmetric bilinear forms, Beurling-Deny-Ouhabaz Markovian semigroups, measure perturbations, and discrete harmonic forms in DirichletForm.ClosedSymmetricForm (Closed Symmetric Forms, Associated Operators, and Contraction Semigroups). (6 declarations; Ouhabaz 1996; Beurling & Deny 1959; Stollmann & Voigt 1996)

**Sources**: [Fukushima, Oshima & Takeda 2010](https://doi.org/10.1515/9783110218091), *Dirichlet Forms and Symmetric Markov Processes*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Ouhabaz 1996](https://doi.org/10.1007/bf00275797), *Invariance of closed convex sets and domination criteria for semigroups*; [Beurling & Deny 1959](https://doi.org/10.1073/pnas.45.2.208), *Dirichlet Spaces*; [Stollmann & Voigt 1996](https://doi.org/10.1007/bf00396775), *Perturbation of Dirichlet forms by measures*


### Semigroup Domination of Dirichlet Forms (Ouhabaz and Schmidt Criteria)

`PaperLib.Analysis.DirichletForm.Domination` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DirichletForm/Domination.lean) · 13 public theorems · 9 definitions · 1,463 lines

Semigroup domination $Q \preceq_{\mathrm{dom}} Q'$ ($T_t f \le T'_t f$ for $t \ge 0$ and $f \ge 0$), Ouhabaz's order-ideal domination criterion (`[Ouh96, Thm 3.7]`), Schmidt's algebraic-ideal criterion (`[S18, Lem 2.2]`), antisymmetry and form-order consequences, and concrete `[Nontrivial]` domination witnesses on `Bool`.

**Main declarations**

- `Analysis.DirichletForm.Dominates`, `Analysis.DirichletForm.dominates_def`, `Analysis.DirichletForm.dominates_iff`, `Analysis.DirichletForm.Dominates.refl`, `Analysis.DirichletForm.Dominates.trans`, `Analysis.DirichletForm.Dominates.antisymm`, `Analysis.DirichletForm.Dominates.resolvent_le`, `Analysis.DirichletForm.domination_tfae`, `Analysis.DirichletForm.dominates_iff_isOrderIdeal`, `Analysis.DirichletForm.dominates_iff_isAlgebraicIdeal`, `Analysis.DirichletForm.Dominates.le_of_form_eq`: Ouhabaz's order-ideal domination criterion and Schmidt's algebraic-ideal criterion.
- `Analysis.boolPureKilling_dominates_boolTwoPoint`, `Analysis.not_boolPureKilling_le_boolTwoPoint`, `Analysis.not_boolTwoPoint_dominates_boolZero`: concrete `[Nontrivial]` witnesses on `Bool`.

**Literature-linked results**

- *theorem, close match* — Proved results on closed symmetric bilinear forms, Beurling-Deny-Ouhabaz Markovian semigroups, measure perturbations, and discrete harmonic forms in DirichletForm.Domination (Semigroup Domination of Dirichlet Forms (Ouhabaz and Schmidt Criteria)). (13 declarations; Ouhabaz 1996; Beurling & Deny 1959; Stollmann & Voigt 1996)

**Sources**: [Fukushima, Oshima & Takeda 2010](https://doi.org/10.1515/9783110218091), *Dirichlet Forms and Symmetric Markov Processes*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Ouhabaz 1996](https://doi.org/10.1007/bf00275797), *Invariance of closed convex sets and domination criteria for semigroups*; [Beurling & Deny 1959](https://doi.org/10.1073/pnas.45.2.208), *Dirichlet Spaces*; [Stollmann & Voigt 1996](https://doi.org/10.1007/bf00396775), *Perturbation of Dirichlet forms by measures*


### Closed Markov Forms, Dirichlet Forms, Order Predicates, and Natural Order

`PaperLib.Analysis.DirichletForm.Form` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DirichletForm/Form.lean) · 54 public theorems · 20 definitions · 806 lines

Order-theoretic predicates (`IsPositiveForm`, `IsLocalLpForm`, `IsMonotoneLpForm`) for bilinear forms on submodules of `Lp ℝ 2 μ`, bundled `ClosedMarkovForm` and `DirichletForm` structures with real form Hilbert space `FormHilbert`, 1-to-1 bridges to `Analysis.IsBeurlingDenyDirichletForm`, the natural order `PartialOrder` (`Q₁ ≤ Q₂`), and concrete `Bool` witnesses.

**Main declarations**

- `Analysis.IsPositiveForm`, `Analysis.IsLocalLpForm`, `Analysis.IsMonotoneLpForm`, `Analysis.isLocalLpForm_iff_abs_inf_eq_zero`, `Analysis.isPositiveForm_and_isLocalLpForm_iff_isMonotoneLpForm`, `Analysis.isMonotoneLpForm_iff_forall_ae_mul_nonneg`: positivity, locality, and monotonicity predicates for bilinear forms on `Lp ℝ 2 μ`.
- `Analysis.IsFormComplete`, `Analysis.ClosedMarkovForm`, `Analysis.ClosedMarkovForm.energy`, `Analysis.ClosedMarkovForm.formNormSq`, `Analysis.ClosedMarkovForm.formNorm`, `Analysis.ClosedMarkovForm.FormHilbert`, `Analysis.ClosedMarkovForm.FormHilbert.toLp`, `Analysis.ClosedMarkovForm.polarization`, `Analysis.ClosedMarkovForm.sq_le_mul`: bundled closed symmetric Markov bilinear forms and their real form Hilbert spaces.
- `Analysis.DirichletForm`, `Analysis.DirichletForm.toIsBeurlingDeny`, `Analysis.DirichletForm.ofIsBeurlingDeny`: densely defined closed Markov forms and 1-to-1 bridge to `Analysis.IsBeurlingDenyDirichletForm`.
- `Analysis.ClosedMarkovForm.instPartialOrder`, `Analysis.DirichletForm.instPartialOrder`: the natural order `Q₁ ≤ Q₂` (`Q₁.domain ≤ Q₂.domain` and `Q₂.form u u ≤ Q₁.form u u`).
- `Analysis.DirichletForm.boolTwoPoint`, `Analysis.DirichletForm.boolPureKilling`, `Analysis.DirichletForm.boolZero`, `Analysis.boolTwoPoint_toIsBeurlingDeny`, `Analysis.boolPureKilling_witness`, `Analysis.not_isPositiveForm_and_not_isMonotoneLpForm_boolTwoPoint`, `Analysis.boolTwoPoint_le_boolZero`, `Analysis.not_boolTwoPoint_le_boolPureKilling`: concrete `[Nontrivial]` witnesses on `Lp ℝ 2 (Measure.count : Measure Bool)`.

**Literature-linked results**

- *theorem, close match* — Proved results on closed symmetric bilinear forms, Beurling-Deny-Ouhabaz Markovian semigroups, measure perturbations, and discrete harmonic forms in DirichletForm.Form (Closed Markov Forms, Dirichlet Forms, Order Predicates, and Natural Order). (15 declarations; Beurling & Deny 1959; Sturm 1994; Fukushima 1971)
- *theorem, close match* — Proved results on closed symmetric bilinear forms, Beurling-Deny-Ouhabaz Markovian semigroups, measure perturbations, and discrete harmonic forms in DirichletForm.Form (Closed Markov Forms, Dirichlet Forms, Order Predicates, and Natural Order). (15 declarations; Beurling & Deny 1959; Sturm 1994; Fukushima 1971)
- *theorem, close match* — Proved results on closed symmetric bilinear forms, Beurling-Deny-Ouhabaz Markovian semigroups, measure perturbations, and discrete harmonic forms in DirichletForm.Form (Closed Markov Forms, Dirichlet Forms, Order Predicates, and Natural Order). (15 declarations; Beurling & Deny 1959; Sturm 1994; Fukushima 1971)
- *theorem, close match* — Proved results on closed symmetric bilinear forms, Beurling-Deny-Ouhabaz Markovian semigroups, measure perturbations, and discrete harmonic forms in DirichletForm.Form (Closed Markov Forms, Dirichlet Forms, Order Predicates, and Natural Order). (9 declarations; Beurling & Deny 1959; Sturm 1994; Fukushima 1971)

**Sources**: [Fukushima, Oshima & Takeda 2010](https://doi.org/10.1515/9783110218091), *Dirichlet Forms and Symmetric Markov Processes*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Beurling & Deny 1959](https://doi.org/10.1073/pnas.45.2.208), *Dirichlet Spaces*; [Sturm 1994](https://doi.org/10.1515/crll.1994.456.173), *Analysis on local Dirichlet spaces. I. Recurrence, conservativeness and L^p-Liouville properties*; [Fukushima 1971](https://doi.org/10.1090/s0002-9947-1971-0295435-0), *Dirichlet Spaces and Strong Markov Processes*


### Positive Local Forms on Compactly Supported Continuous Functions and Dense Sublattice Extensions

`PaperLib.Analysis.DirichletForm.FormExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DirichletForm/FormExtension.lean) · 49 public theorems · 11 definitions · 1,272 lines

Flags: 1 formalization caveat

Order-theoretic form predicates (`IsPositiveOn`, `IsLocalOn`, `IsMonotoneOn`) and compact-slice continuity / unique positive extension (`extensionOfDenseSublattice`) for symmetric bilinear forms on uniformly dense sublattices `D ≤ C_c(X, ℝ)` over a locally compact Hausdorff space `X`:

1. **Uniform norms, sublattices, and form predicates on `C_c(X, ℝ)`**: `supNorm`, `IsSublattice`, `IsUniformlyDense`, `IsPositiveOn`, `IsLocalOn`, `IsMonotoneOn`, `IsPositiveBilin`, `IsLocalBilin`, `IsMonotoneBilin`, and the equivalence `(IsPositiveOn q ∧ IsLocalOn q) ↔ IsMonotoneOn q`.
2. **Compact-slice continuity and unique extension**: boundedness in `supNorm` on compact-support slices `C(K) ∩ D` (`norm_apply_le_of_tsupport_subset`), uniform continuity on each slice (`continuousOn_compactSlice_of_isPositiveOn`), and the unique positive symmetric bilinear extension `extensionOfDenseSublattice` to `C_c(X, ℝ)`, preserving nonnegativity and locality.

**Main declarations**

- `CompactlySupportedContinuousMap.supNorm`, `CompactlySupportedContinuousMap.IsSublattice`, `CompactlySupportedContinuousMap.IsUniformlyDense`, `CompactlySupportedContinuousMap.isUniformlyDense_iff_dense_toZeroAtInfty`: uniform norm, sublattices, and uniform density in `C_c(X, ℝ)`.
- `CompactlySupportedContinuousMap.IsPositiveOn`, `CompactlySupportedContinuousMap.IsLocalOn`, `CompactlySupportedContinuousMap.IsMonotoneOn`, `CompactlySupportedContinuousMap.IsPositiveBilin`, `CompactlySupportedContinuousMap.IsLocalBilin`, `CompactlySupportedContinuousMap.IsMonotoneBilin`, `CompactlySupportedContinuousMap.isPositiveOn_and_isLocalOn_iff_isMonotoneOn`: positivity, locality, monotonicity, and their equivalence on sublattices.
- `CompactlySupportedContinuousMap.norm_apply_le_of_tsupport_subset`, `CompactlySupportedContinuousMap.continuousOn_compactSlice_of_isPositiveOn`, `CompactlySupportedContinuousMap.extensionOfDenseSublattice`, `CompactlySupportedContinuousMap.extensionOfDenseSublattice_coe`, `CompactlySupportedContinuousMap.eq_extensionOfDenseSublattice_of_isPositiveBilin`, `CompactlySupportedContinuousMap.isLocalBilin_extensionOfDenseSublattice`: compact-slice continuity and unique positive extension from a dense sublattice.

**Literature-linked results**

- *theorem, close match* — Proved results on closed symmetric bilinear forms, Beurling-Deny-Ouhabaz Markovian semigroups, measure perturbations, and discrete harmonic forms in DirichletForm.FormExtension (Positive Local Forms on Compactly Supported Continuous Functions and Dense Sublattice Extensions). (15 declarations; Beurling & Deny 1959; Sturm 1994; Fukushima 1971)
- *theorem, close match* — Proved results on closed symmetric bilinear forms, Beurling-Deny-Ouhabaz Markovian semigroups, measure perturbations, and discrete harmonic forms in DirichletForm.FormExtension (Positive Local Forms on Compactly Supported Continuous Functions and Dense Sublattice Extensions). (15 declarations; Beurling & Deny 1959; Sturm 1994; Fukushima 1971)
- *theorem, close match* — Proved results on closed symmetric bilinear forms, Beurling-Deny-Ouhabaz Markovian semigroups, measure perturbations, and discrete harmonic forms in DirichletForm.FormExtension (Positive Local Forms on Compactly Supported Continuous Functions and Dense Sublattice Extensions). (15 declarations; Beurling & Deny 1959; Sturm 1994; Fukushima 1971)
- *theorem, close match* — Proved results on closed symmetric bilinear forms, Beurling-Deny-Ouhabaz Markovian semigroups, measure perturbations, and discrete harmonic forms in DirichletForm.FormExtension (Positive Local Forms on Compactly Supported Continuous Functions and Dense Sublattice Extensions). (4 declarations; Beurling & Deny 1959; Sturm 1994; Fukushima 1971)

**Sources**: [Fukushima, Oshima & Takeda 2010](https://doi.org/10.1515/9783110218091), *Dirichlet Forms and Symmetric Markov Processes*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Beurling & Deny 1959](https://doi.org/10.1073/pnas.45.2.208), *Dirichlet Spaces*; [Sturm 1994](https://doi.org/10.1515/crll.1994.456.173), *Analysis on local Dirichlet spaces. I. Recurrence, conservativeness and L^p-Liouville properties*; [Fukushima 1971](https://doi.org/10.1090/s0002-9947-1971-0295435-0), *Dirichlet Spaces and Strong Markov Processes*


### Radon Measure Representation of Positive Local Forms on Compactly Supported Continuous Functions

`PaperLib.Analysis.DirichletForm.FormRepresentation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DirichletForm/FormRepresentation.lean) · 9 public theorems · 3 definitions · 709 lines

Five-way equivalence and Riesz–Markov–Kakutani Radon measure representation for positive local bilinear forms on `C_c(X, ℝ)` and on uniformly dense sublattices `D ≤ C_c(X, ℝ)` over a locally compact Hausdorff space `X`:

1. **Five-way characterization & measure representation**: equivalence of (i) positivity and locality, (ii) `0 ≤ f * g → 0 ≤ q f g`, (iii) `f' * g' ≤ f * g → q f' g' ≤ q f g`, (iv) monotonicity `|f| ≤ |g| → q f f ≤ q g g`, and (v) unique representation by a `Regular` Borel measure `μ` via `q f f = ∫ x, f x ^ 2 ∂μ` (and `q f g = ∫ x, f x * g x ∂μ`).
2. **Densely defined sublattice corollary**: unique `Regular` Borel measure representation for any positive local symmetric bilinear form on a uniformly dense sublattice `D ≤ C_c(X, ℝ)`.
3. **Nontrivial `[Nontrivial]` witnesses on `ℝ`**: Dirac point-mass form `diracBilin` and nonlocal positive pair form `nonlocalPairBilin`.

**Main declarations**

- `CompactlySupportedContinuousMap.tfae_positive_local_monotone_measure`, `CompactlySupportedContinuousMap.existsUnique_regularMeasure_of_isPositiveBilin_isLocalBilin`, `CompactlySupportedContinuousMap.existsUnique_regularMeasure_of_isPositiveOn_isLocalOn`: five-way characterization and unique Radon measure representation theorems.
- `CompactlySupportedContinuousMap.diracBilin`, `CompactlySupportedContinuousMap.diracBilin_isPositive_isLocal_and_measure`, `CompactlySupportedContinuousMap.nonlocalPairBilin`, `CompactlySupportedContinuousMap.nonlocalPairBilin_positive_not_local_not_measure`: positive and negative witnesses on `ℝ`.

**Literature-linked results**

- *theorem, close match* — Proved results on closed symmetric bilinear forms, Beurling-Deny-Ouhabaz Markovian semigroups, measure perturbations, and discrete harmonic forms in DirichletForm.FormRepresentation (Radon Measure Representation of Positive Local Forms on Compactly Supported Continuous Functions). (9 declarations; Beurling & Deny 1959; Sturm 1994; Fukushima 1971)

**Sources**: [Fukushima, Oshima & Takeda 2010](https://doi.org/10.1515/9783110218091), *Dirichlet Forms and Symmetric Markov Processes*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Beurling & Deny 1959](https://doi.org/10.1073/pnas.45.2.208), *Dirichlet Spaces*; [Sturm 1994](https://doi.org/10.1515/crll.1994.456.173), *Analysis on local Dirichlet spaces. I. Recurrence, conservativeness and L^p-Liouville properties*; [Fukushima 1971](https://doi.org/10.1090/s0002-9947-1971-0295435-0), *Dirichlet Spaces and Strong Markov Processes*


### Gelfand Boundary Representation for Regular Dirichlet Forms

`PaperLib.Analysis.DirichletForm.GelfandBoundary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DirichletForm/GelfandBoundary.lean) · 51 public theorems · 25 definitions · 1,364 lines

Constructs the locally compact Polish Gelfand-spectrum compactification `GelfandSpace 𝒞` of a countably generated non-unital subalgebra `𝒞 ≤ (X →ᵇ ℝ)` with `ccInSubalgebra 𝒞` uniformly dense in `C_c(X, ℝ)`, proves `gelfandEmbed 𝒞` is an open dense embedding and `C₀(GelfandSpace 𝒞, ℝ) ≃ₙₐ[ℝ] 𝒞.topologicalClosure`, transfers Radon measures and Dirichlet forms to regular Dirichlet forms on `GelfandSpace 𝒞` (unique up to unitary order isomorphism), and gives a `[Nontrivial]` regularity witness on `Bool`.

**Main declarations**

- Spectrum: `complexifyClosure`, `unitizedComplexClosure`, `ofRealUnitized`, `GelfandSpace`, `secondCountableTopology_gelfandSpace`, `polishSpace_gelfandSpace`.
- Embedding & extension: `ccInSubalgebra`, `gelfandEmbed`, `isOpenEmbedding_gelfandEmbed`, `denseRange_gelfandEmbed`, `gelfandExtendIso`, `gelfandBoundary`.
- Regularity transfer: `gelfandMeasure`, `gelfandRestrictLp`, `gelfandTransferForm`, `gelfandTransferForm_isRegular`, `gelfandTransferIntertwiner`.
- Concrete witness (`Analysis`): `boolTopSubalgebra`, `gelfandEmbedHomeoBool`, `gelfandBoundary_bool_eq_empty`, `isRegularDirichletForm_gelfandTransferForm_boolTwoPoint`.

**Literature-linked results**

- *theorem, close match* — Proved results on closed symmetric bilinear forms, Beurling-Deny-Ouhabaz Markovian semigroups, measure perturbations, and discrete harmonic forms in DirichletForm.GelfandBoundary (Gelfand Boundary Representation for Regular Dirichlet Forms). (15 declarations; Beurling & Deny 1959; Sturm 1994; Fukushima 1971)
- *theorem, close match* — Proved results on closed symmetric bilinear forms, Beurling-Deny-Ouhabaz Markovian semigroups, measure perturbations, and discrete harmonic forms in DirichletForm.GelfandBoundary (Gelfand Boundary Representation for Regular Dirichlet Forms). (15 declarations; Beurling & Deny 1959; Sturm 1994; Fukushima 1971)
- *theorem, close match* — Proved results on closed symmetric bilinear forms, Beurling-Deny-Ouhabaz Markovian semigroups, measure perturbations, and discrete harmonic forms in DirichletForm.GelfandBoundary (Gelfand Boundary Representation for Regular Dirichlet Forms). (15 declarations; Beurling & Deny 1959; Sturm 1994; Fukushima 1971)
- *theorem, close match* — Proved results on closed symmetric bilinear forms, Beurling-Deny-Ouhabaz Markovian semigroups, measure perturbations, and discrete harmonic forms in DirichletForm.GelfandBoundary (Gelfand Boundary Representation for Regular Dirichlet Forms). (6 declarations; Beurling & Deny 1959; Sturm 1994; Fukushima 1971)

**Sources**: [Fukushima, Oshima & Takeda 2010](https://doi.org/10.1515/9783110218091), *Dirichlet Forms and Symmetric Markov Processes*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Beurling & Deny 1959](https://doi.org/10.1073/pnas.45.2.208), *Dirichlet Spaces*; [Sturm 1994](https://doi.org/10.1515/crll.1994.456.173), *Analysis on local Dirichlet spaces. I. Recurrence, conservativeness and L^p-Liouville properties*; [Fukushima 1971](https://doi.org/10.1090/s0002-9947-1971-0295435-0), *Dirichlet Spaces and Strong Markov Processes*


### Closed Ideals on the Gelfand Spectrum and Ambient Closure Identification

`PaperLib.Analysis.DirichletForm.GelfandClosure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DirichletForm/GelfandClosure.lean) · 9 public theorems · 9 definitions · 317 lines

Classifies uniformly closed two-sided ideals of `C₀(GelfandSpace 𝒞, ℝ)` containing `C₀(X, ℝ)` via the Gelfand extension isomorphism `gelfandExtendIso` (characterizing them as zero-loci `idealOfSet` of open sets containing `Set.range (gelfandEmbed 𝒞 hdense)`), and identifies `GelfandSpace 𝒞` homeomorphically with `closure (Ω : Set F)` (sending `gelfandBoundary` onto `frontier Ω`) whenever `Ω : Opens F` in a locally compact Hausdorff space `F` satisfies `(𝒞.topologicalClosure : Set (Ω →ᵇ ℝ)) = Set.range (restrictToOpens Ω)`.

**Main declarations**

- `Analysis.DirichletForm.closedIdealOfDenseSubalgebraIdeal`: uniform closure of an invariant submodule in a dense subalgebra of `C₀(Y, ℝ)` is a closed two-sided ideal.
- `Analysis.DirichletForm.exists_opens_of_isClosed_ideal`: every closed ideal containing `C₀(X, ℝ)` via `gelfandExtendIso` equals `idealOfSet ℝ O` for an open set `O ⊇ j(X)`.
- `Analysis.DirichletForm.restrictToOpens`, `Analysis.DirichletForm.norm_restrictToOpens`: isometric restriction `C₀(closure Ω, ℝ) →ₙₐ[ℝ] (Ω →ᵇ ℝ)`.
- `Analysis.DirichletForm.gelfandHomeoClosure`, `Analysis.DirichletForm.gelfandHomeoClosure_gelfandEmbed`, `Analysis.DirichletForm.image_subtype_gelfandHomeoClosure_gelfandBoundary`: homeomorphism `GelfandSpace 𝒞 ≃ₜ closure Ω` mapping `j(x) ↦ x` and `∂Ω ↦ frontier Ω`.

**Literature-linked results**

- *theorem, close match* — Proved results on closed symmetric bilinear forms, Beurling-Deny-Ouhabaz Markovian semigroups, measure perturbations, and discrete harmonic forms in DirichletForm.GelfandClosure (Closed Ideals on the Gelfand Spectrum and Ambient Closure Identification). (9 declarations; Beurling & Deny 1959; Sturm 1994; Fukushima 1971)

**Sources**: [Fukushima, Oshima & Takeda 2010](https://doi.org/10.1515/9783110218091), *Dirichlet Forms and Symmetric Markov Processes*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Beurling & Deny 1959](https://doi.org/10.1073/pnas.45.2.208), *Dirichlet Spaces*; [Sturm 1994](https://doi.org/10.1515/crll.1994.456.173), *Analysis on local Dirichlet spaces. I. Recurrence, conservativeness and L^p-Liouville properties*; [Fukushima 1971](https://doi.org/10.1090/s0002-9947-1971-0295435-0), *Dirichlet Spaces and Strong Markov Processes*


### Measure Perturbations of Regular Dirichlet Forms

`PaperLib.Analysis.DirichletForm.MeasurePerturbation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DirichletForm/MeasurePerturbation.lean) · 31 public theorems · 11 definitions · 1,240 lines

Pre-form $Q^c_{O,\mu}$ on $D(Q) \cap C_c(O)$, admissibility (`ChargesNoPolarSets`, `IsAdmissiblePair`), quadratic-form closability (`IsClosableForm`), and the explicit closed Markov form `measurePerturbClosedForm` ($Q_{O,\mu}$) on the Hilbert space $L^2(X, m)$ (`[Sto92, Thm 1.2]`, `[SV96, Prop 1.1]`), together with reusable regular-cutoff and quasi-continuity tools (`exists_cc_cutoff_between`, `IsPolar.union`, `IsQuasiContinuous.comp₂`).

**Main declarations**

- `Analysis.DirichletForm.toLpOfCc_injective`, `Analysis.DirichletForm.toLpOfCc_compLeft_mem_domain`, `Analysis.DirichletForm.exists_cc_cutoff_between`: injectivity of `toLpOfCc m` under `[m.IsOpenPosMeasure]`, normal-contraction stability on `C_c(X, ℝ)`, and existence of `D(Q) ∩ C_c(X)` cutoffs between compact and open sets.
- `Analysis.DirichletForm.IsPolar.union`, `Analysis.DirichletForm.IsQuasiContinuous.comp`, `Analysis.DirichletForm.IsQuasiContinuous.comp₂`, `Analysis.DirichletForm.IsQuasiContinuous.add`, `Analysis.DirichletForm.IsQuasiContinuous.smul`: closure properties of polarity and quasi-continuity.
- `Analysis.DirichletForm.prePerturbDomain`, `Analysis.DirichletForm.prePerturbForm`: the pre-form $Q^c_{O,\mu}$ on $D(Q) \cap C_c(O)$.
- `Analysis.DirichletForm.ChargesNoPolarSets`, `Analysis.DirichletForm.IsAdmissiblePair`, `Analysis.DirichletForm.IsClosableForm`: admissibility and quadratic-form closability.
- `Analysis.DirichletForm.measurePerturbDomain`, `Analysis.DirichletForm.measurePerturbClosedForm`, `Analysis.DirichletForm.prePerturbForm_eq_measurePerturbClosedForm`, `Analysis.DirichletForm.measurePerturbClosedForm_normal_contraction`: the explicit closed Markov extension $Q_{O,\mu}$ and its normal-contraction stability.

**Literature-linked results**

- *theorem, close match* — Proved results on closed symmetric bilinear forms, Beurling-Deny-Ouhabaz Markovian semigroups, measure perturbations, and discrete harmonic forms in DirichletForm.MeasurePerturbation (Measure Perturbations of Regular Dirichlet Forms). (15 declarations; Stollmann & Voigt 1996; Ouhabaz 1996; Beurling & Deny 1959)
- *theorem, close match* — Proved results on closed symmetric bilinear forms, Beurling-Deny-Ouhabaz Markovian semigroups, measure perturbations, and discrete harmonic forms in DirichletForm.MeasurePerturbation (Measure Perturbations of Regular Dirichlet Forms). (15 declarations; Stollmann & Voigt 1996; Ouhabaz 1996; Beurling & Deny 1959)
- *theorem, close match* — Proved results on closed symmetric bilinear forms, Beurling-Deny-Ouhabaz Markovian semigroups, measure perturbations, and discrete harmonic forms in DirichletForm.MeasurePerturbation (Measure Perturbations of Regular Dirichlet Forms). (1 declaration; Stollmann & Voigt 1996; Ouhabaz 1996; Beurling & Deny 1959)

**Sources**: [Fukushima, Oshima & Takeda 2010](https://doi.org/10.1515/9783110218091), *Dirichlet Forms and Symmetric Markov Processes*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Stollmann & Voigt 1996](https://doi.org/10.1007/bf00396775), *Perturbation of Dirichlet forms by measures*; [Ouhabaz 1996](https://doi.org/10.1007/bf00275797), *Invariance of closed convex sets and domination criteria for semigroups*; [Beurling & Deny 1959](https://doi.org/10.1073/pnas.45.2.208), *Dirichlet Spaces*


### Order Ideals, Algebraic Ideals, and Lattice Stability of Dirichlet Forms

`PaperLib.Analysis.DirichletForm.OrderIdeal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DirichletForm/OrderIdeal.lean) · 15 public theorems · 2 definitions · 478 lines

Order ideals and algebraic ideals in real $L^2(\mu; \mathbb{R})$ spaces, normal contraction and lattice stability ($u^+, u^-, |u| \in D(Q)$ with energy contraction), nonpositivity $\mathcal{E}(u, v) \le 0$ on disjointly supported nonnegative functions, and the passage from order ideals to algebraic ideals between Dirichlet form domains.

**Main declarations**

- `Analysis.IsOrderIdeal`, `Analysis.isOrderIdeal_def`, `Analysis.isOrderIdeal_iff`, `Analysis.IsOrderIdeal.refl`, `Analysis.IsOrderIdeal.trans`: order ideals in $L^2(\mu; \mathbb{R})$.
- `Analysis.IsAlgebraicIdeal`, `Analysis.isAlgebraicIdeal_def`, `Analysis.isAlgebraicIdeal_iff`, `Analysis.DirichletForm.isAlgebraicIdeal_self`: algebraic ideals in $L^2(\mu; \mathbb{R})$.
- `Analysis.DirichletForm.posPart_mem_domain`, `Analysis.DirichletForm.posPart_form_le`, `Analysis.DirichletForm.negPart_mem_domain`, `Analysis.DirichletForm.abs_mem_domain`, `Analysis.DirichletForm.abs_form_le`, `Analysis.DirichletForm.form_nonpos_of_ae_mul_eq_zero`, `Analysis.DirichletForm.isAlgebraicIdeal_of_isOrderIdeal_domain`: lattice stability, disjoint-support nonpositivity, and order-to-algebraic ideal implication for Dirichlet forms.

**Literature-linked results**

- *theorem, close match* — Proved results on closed symmetric bilinear forms, Beurling-Deny-Ouhabaz Markovian semigroups, measure perturbations, and discrete harmonic forms in DirichletForm.OrderIdeal (Order Ideals, Algebraic Ideals, and Lattice Stability of Dirichlet Forms). (15 declarations; Beurling & Deny 1959; Sturm 1994; Fukushima 1971)

**Sources**: [Fukushima, Oshima & Takeda 2010](https://doi.org/10.1515/9783110218091), *Dirichlet Forms and Symmetric Markov Processes*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Beurling & Deny 1959](https://doi.org/10.1073/pnas.45.2.208), *Dirichlet Spaces*; [Sturm 1994](https://doi.org/10.1515/crll.1994.456.173), *Analysis on local Dirichlet spaces. I. Recurrence, conservativeness and L^p-Liouville properties*; [Fukushima 1971](https://doi.org/10.1090/s0002-9947-1971-0295435-0), *Dirichlet Spaces and Strong Markov Processes*


### Path-Graph Dirichlet Energy, 3-Edge Harmonic Subdivision, and Spectral Decimation

`PaperLib.Analysis.DirichletForm.PathGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DirichletForm/PathGraph.lean) · 79 public theorems · 19 definitions · 943 lines

Flags: 2 formalization caveats

Discrete Dirichlet energy, summation-by-parts Green identity, 3-edge harmonic subdivision with exact ramification factor `1 / 3`, complete Dirichlet spectrum of the finite path-graph Laplacian, and 3-step cubic spectral decimation with its Zhukovsky conjugacy on `(4, ∞)`.

**Main declarations**

- `Analysis.pathGraphEnergy`, `Analysis.pathGraphEnergyBilin`, `Analysis.pathGraphEnergy_self_eq_zero_iff`, `Analysis.isKigamiFiniteDirichletForm_pathGraphEnergy`, `Analysis.pathGraphInteriorLaplacian`, `Analysis.pathGraphLaplacian`, `Analysis.pathGraphEnergy_green`, `Analysis.pathGraphEnergy_eq_neg_sum_pathGraphLaplacian`: path-graph Dirichlet energy, Kigami finite Dirichlet form verification, discrete Laplacian, and Green identities.
- `Analysis.threeEdgeEnergy`, `Analysis.harmonicLeftVal`, `Analysis.harmonicRightVal`, `Analysis.threeEdgeEnergy_eq_completion`, `Analysis.threeEdgeEnergy_harmonic`, `Analysis.threeEdgeEnergy_ge`, `Analysis.threeEdgeEnergy_eq_min_iff`, `Analysis.subdividePath3`, `Analysis.pathGraphEnergy_subdividePath3_left`, `Analysis.pathGraphEnergy_subdividePath3`, `Analysis.pathGraphEnergy_subdividePath3_le`, `Analysis.pathGraphEnergy_eq_subdividePath3_iff`, `Analysis.pathGraphLaplacian_subdividePath3_of_not_dvd`: 3-edge harmonic subdivision, exact `1 / 3` scaling, global variational minimization, and interior harmonicity.
- `Analysis.IsPathDirichletEigenpair`, `Analysis.pathDirichletEigenvec`, `Analysis.pathDirichletEigenval`, `Analysis.chebyshevPathSeq`, `Analysis.isPathDirichletEigenpair_sine`, `Analysis.strictMonoOn_pathDirichletEigenval`, `Analysis.pathDirichlet_recurrence_eq_chebyshevPathSeq`, `Analysis.isPathDirichletEigenpair_unique_smul`, `Analysis.exists_isPathDirichletEigenpair_iff`, `Analysis.not_exists_isPathDirichletEigenpair_two_of_odd`, `Analysis.exists_isPathDirichletEigenpair_one_of_three_dvd`, `Analysis.exists_isPathDirichletEigenpair_three_of_three_dvd`: exact path Dirichlet spectrum.
- `Analysis.cubicDecimationPoly`, `Analysis.cubicDecimationPoly_two_sub_two_cos`, `Analysis.cubicDecimationPoly_pathDirichletEigenval`, `Analysis.pathGraphLaplacian_coarse_of_eigen`, `Analysis.isPathDirichletEigenpair_coarse`, `Analysis.zhukovskyDiscriminant`, `Analysis.zhukovskyNegRoot`, `Analysis.zhukovskyPosMap`, `Analysis.zhukovskyInvMap`, `Analysis.zhukovskyEquiv`, `Analysis.zhukovskyInvMap_pow_three`, `Analysis.zhukovskyInvMap_zhukovskyPosMap_pow_three`, `Analysis.zhukovskyPosMap_cubicDecimationPoly`: 3-step decimation and Zhukovsky bijection.
- `Analysis.isPathDirichletEigenpair_two_witness`, `Analysis.not_isPathDirichletEigenpair_two_zero`, `Analysis.not_isPathDirichletEigenpair_three_two`: `[Nontrivial]` witnesses.

**Literature-linked results**

- *theorem, close match* — Proved results on closed symmetric bilinear forms, Beurling-Deny-Ouhabaz Markovian semigroups, measure perturbations, and discrete harmonic forms in DirichletForm.PathGraph (Path-Graph Dirichlet Energy, 3-Edge Harmonic Subdivision, and Spectral Decimation). (15 declarations; Kigami 1993; Beurling & Deny 1959)
- *theorem, close match* — Proved results on closed symmetric bilinear forms, Beurling-Deny-Ouhabaz Markovian semigroups, measure perturbations, and discrete harmonic forms in DirichletForm.PathGraph (Path-Graph Dirichlet Energy, 3-Edge Harmonic Subdivision, and Spectral Decimation). (15 declarations; Kigami 1993; Beurling & Deny 1959)
- *theorem, close match* — Proved results on closed symmetric bilinear forms, Beurling-Deny-Ouhabaz Markovian semigroups, measure perturbations, and discrete harmonic forms in DirichletForm.PathGraph (Path-Graph Dirichlet Energy, 3-Edge Harmonic Subdivision, and Spectral Decimation). (15 declarations; Kigami 1993; Beurling & Deny 1959)
- *theorem, close match* — Proved results on closed symmetric bilinear forms, Beurling-Deny-Ouhabaz Markovian semigroups, measure perturbations, and discrete harmonic forms in DirichletForm.PathGraph (Path-Graph Dirichlet Energy, 3-Edge Harmonic Subdivision, and Spectral Decimation). (15 declarations; Kigami 1993; Beurling & Deny 1959)
- *theorem, close match* — Proved results on closed symmetric bilinear forms, Beurling-Deny-Ouhabaz Markovian semigroups, measure perturbations, and discrete harmonic forms in DirichletForm.PathGraph (Path-Graph Dirichlet Energy, 3-Edge Harmonic Subdivision, and Spectral Decimation). (15 declarations; Kigami 1993; Beurling & Deny 1959)
- *theorem, close match* — Proved results on closed symmetric bilinear forms, Beurling-Deny-Ouhabaz Markovian semigroups, measure perturbations, and discrete harmonic forms in DirichletForm.PathGraph (Path-Graph Dirichlet Energy, 3-Edge Harmonic Subdivision, and Spectral Decimation). (4 declarations; Kigami 1993; Beurling & Deny 1959)

**Sources**: [Kigami 2001](https://doi.org/10.1017/cbo9780511470943), *Analysis on Fractals*; [Fukushima, Oshima & Takeda 2010](https://doi.org/10.1515/9783110218091), *Dirichlet Forms and Symmetric Markov Processes*; [Kigami 1993](https://doi.org/10.1090/s0002-9947-1993-1076617-1), *Harmonic Calculus on P.C.F. Self-Similar Sets*; [Beurling & Deny 1959](https://doi.org/10.1073/pnas.45.2.208), *Dirichlet Spaces*


### Core Density and Dirichlet Form Structure of Measure Perturbations

`PaperLib.Analysis.DirichletForm.PerturbationDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DirichletForm/PerturbationDensity.lean) · 7 public theorems · 2 definitions · 1,180 lines

Density of the compactly supported pre-domain `prePerturbDomain Q O` inside the Hilbert space `(measurePerturbClosedForm Q hreg O μ hadm).FormHilbert` (`[SV96, Prop 1.1]`), characterization of when `measurePerturbDomain Q O μ` is dense in `Lp ℝ 2 m` (`m Oᶜ = 0`), and the resulting `DirichletForm m` bundle `measurePerturbForm`.

**Main declarations**

- `Analysis.DirichletForm.dense_prePerturbDomain_in_measurePerturbClosedForm`: core density of `prePerturbDomain Q O` in `(measurePerturbClosedForm Q hreg O μ hadm).FormHilbert`.
- `Analysis.DirichletForm.exists_prePerturbDomain_formNorm_lt`: quantitative form-norm approximation in `measurePerturbClosedForm.domain` by `prePerturbDomain Q O`.
- `Analysis.DirichletForm.dense_measurePerturbDomain_iff`: `measurePerturbDomain Q O μ` is dense in `Lp ℝ 2 m` iff `m (O : Set X)ᶜ = 0`.
- `Analysis.DirichletForm.measurePerturbForm`: the `DirichletForm m` structure when `measurePerturbDomain Q O μ` is dense in `Lp ℝ 2 m`.

**Literature-linked results**

- *theorem, close match* — Proved results on closed symmetric bilinear forms, Beurling-Deny-Ouhabaz Markovian semigroups, measure perturbations, and discrete harmonic forms in DirichletForm.PerturbationDensity (Core Density and Dirichlet Form Structure of Measure Perturbations). (7 declarations; Stollmann & Voigt 1996; Ouhabaz 1996; Beurling & Deny 1959)

**Sources**: [Fukushima, Oshima & Takeda 2010](https://doi.org/10.1515/9783110218091), *Dirichlet Forms and Symmetric Markov Processes*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Stollmann & Voigt 1996](https://doi.org/10.1007/bf00396775), *Perturbation of Dirichlet forms by measures*; [Ouhabaz 1996](https://doi.org/10.1007/bf00275797), *Invariance of closed convex sets and domination criteria for semigroups*; [Beurling & Deny 1959](https://doi.org/10.1073/pnas.45.2.208), *Dirichlet Spaces*


### Domination Characterization for Measure Perturbations of Regular Dirichlet Forms

`PaperLib.Analysis.DirichletForm.PerturbationDomination` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DirichletForm/PerturbationDomination.lean) · 6 public theorems · 0 definitions · 590 lines

Characterization of when one measure perturbation `Q_{O₁, μ₁}` of a regular Dirichlet form `Q` dominates another `Q_{O₂, μ₂}` (`[KLSSW25, Prop 3.3]`), together with concrete `Bool` witnesses.

**Main declarations**

- `Analysis.DirichletForm.measurePerturbClosedForm_orderIdeal_domination_iff`: order-ideal and bilinear-form characterization of domination between `measurePerturbClosedForm Q hreg O₁ μ₁` and `measurePerturbClosedForm Q hreg O₂ μ₂`.
- `Analysis.DirichletForm.measurePerturbForm_dominates_iff`: full semigroup-domination equivalence `(measurePerturbForm ...).Dominates (measurePerturbForm ...) ↔ IsPolar Q (O₁ \ O₂) ∧ ∀ A measurable ⊆ O₁ ∩ O₂, μ₂(A) ≤ μ₁(A)`.
- `Analysis.DirichletForm.isAdmissiblePair_boolTwoPoint`, `Analysis.DirichletForm.boolTwoPoint_measurePerturb_count_dominates_zero`: concrete non-degenerate domination and separation witnesses on `Bool`.

**Literature-linked results**

- *theorem, close match* — Proved results on closed symmetric bilinear forms, Beurling-Deny-Ouhabaz Markovian semigroups, measure perturbations, and discrete harmonic forms in DirichletForm.PerturbationDomination (Domination Characterization for Measure Perturbations of Regular Dirichlet Forms). (6 declarations; Stollmann & Voigt 1996; Ouhabaz 1996; Beurling & Deny 1959)

**Sources**: [Fukushima, Oshima & Takeda 2010](https://doi.org/10.1515/9783110218091), *Dirichlet Forms and Symmetric Markov Processes*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Stollmann & Voigt 1996](https://doi.org/10.1007/bf00396775), *Perturbation of Dirichlet forms by measures*; [Ouhabaz 1996](https://doi.org/10.1007/bf00275797), *Invariance of closed convex sets and domination criteria for semigroups*; [Beurling & Deny 1959](https://doi.org/10.1073/pnas.45.2.208), *Dirichlet Spaces*


### Choquet Inner Regularity, Compact Capacity, Equilibrium Potentials, and Quasi-Continuity

`PaperLib.Analysis.DirichletForm.QuasiContinuous` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DirichletForm/QuasiContinuous.lean) · 20 public theorems · 5 definitions · 1,445 lines

Choquet capacity theorem for Borel sets (`cap_eq_iSup_isCompact`), approximation of compact capacity by compactly supported continuous functions (`cap_isCompact_eq_iInf_cc`), polar sets (`IsPolar`), quasi-everywhere predicates (`QuasiEverywhere`), quasi-continuous functions (`IsQuasiContinuous`), existence of equilibrium potentials (`exists_equilibriumPotential`), existence and quasi-everywhere uniqueness of quasi-continuous representatives (`exists_quasiContinuous_rep`, `quasiEverywhere_eq_of_isQuasiContinuous`), and concrete `Bool` witnesses (`isRegularDirichletForm_boolTwoPoint`, `boolTwoPoint_cap_singleton_pos`).

**Main declarations**

- `Analysis.DirichletForm.cap_iUnion_eq_iSup_of_monotone`, `Analysis.DirichletForm.cap_eq_iSup_isCompact`: upward continuity along arbitrary monotone sequences and Choquet inner regularity on Borel sets (`[FOT11, Thm 2.1.1]`).
- `Analysis.DirichletForm.cap_isCompact_eq_iInf_cc`: compact capacity via `C_c(X, ℝ)` (`[FOT11, Lem 2.2.7]`).
- `Analysis.DirichletForm.IsPolar`, `Analysis.DirichletForm.QuasiEverywhere`, `Analysis.DirichletForm.IsQuasiContinuous`: polar sets, quasi-everywhere properties, and quasi-continuity.
- `Analysis.DirichletForm.exists_equilibriumPotential`: existence of equilibrium potentials for sets of finite capacity (`[FOT11, Thm 2.1.5]`).
- `Analysis.DirichletForm.exists_quasiContinuous_rep`, `Analysis.DirichletForm.quasiEverywhere_eq_of_isQuasiContinuous`: existence and quasi-everywhere uniqueness of quasi-continuous representatives (`[ChenFuku, Thm 2.3.4]`, `[FOT11, Lem 2.1.4, Thm 2.1.3]`).
- `Analysis.isRegularDirichletForm_boolTwoPoint`, `Analysis.boolTwoPoint_cap_singleton_pos`: concrete non-degenerate regularity and positive-capacity witness on `Bool`.

**Literature-linked results**

- *theorem, close match* — Proved results on closed symmetric bilinear forms, Beurling-Deny-Ouhabaz Markovian semigroups, measure perturbations, and discrete harmonic forms in DirichletForm.QuasiContinuous (Choquet Inner Regularity, Compact Capacity, Equilibrium Potentials, and Quasi-Continuity). (15 declarations; Beurling & Deny 1959; Sturm 1994; Fukushima 1971)
- *theorem, close match* — Proved results on closed symmetric bilinear forms, Beurling-Deny-Ouhabaz Markovian semigroups, measure perturbations, and discrete harmonic forms in DirichletForm.QuasiContinuous (Choquet Inner Regularity, Compact Capacity, Equilibrium Potentials, and Quasi-Continuity). (5 declarations; Beurling & Deny 1959; Sturm 1994; Fukushima 1971)

**Sources**: [Fukushima, Oshima & Takeda 2010](https://doi.org/10.1515/9783110218091), *Dirichlet Forms and Symmetric Markov Processes*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Beurling & Deny 1959](https://doi.org/10.1073/pnas.45.2.208), *Dirichlet Spaces*; [Sturm 1994](https://doi.org/10.1515/crll.1994.456.173), *Analysis on local Dirichlet spaces. I. Recurrence, conservativeness and L^p-Liouville properties*; [Fukushima 1971](https://doi.org/10.1090/s0002-9947-1971-0295435-0), *Dirichlet Spaces and Strong Markov Processes*


### Complexification, Contraction Semigroup, and Second Beurling–Deny Criterion

`PaperLib.Analysis.DirichletForm.Semigroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DirichletForm/Semigroup.lean) · 60 public theorems · 13 definitions · 1,356 lines

Complexification of closed symmetric nonnegative densely defined real forms on `Lp ℝ 2 μ` to `PaperLib.SectorialForm.ClosedAccretiveForm (Lp ℂ 2 μ)`, extraction of the real resolvent and real contraction semigroup, the Second Beurling–Deny Criterion (`[RS78, Thm XIII.51]`), positivity and sub-Markovianity for `DirichletForm μ`, and concrete `Bool` semigroup/resolvent witnesses.

**Main declarations**

- `Analysis.reLpCLM`, `Analysis.imLpCLM`, `Analysis.ofRealLpCLM`, `Analysis.inner_ofRealLpCLM`, `Analysis.inner_re_im`: real/imaginary projections and isometric real embedding `Lp ℝ 2 μ →L[ℝ] Lp ℂ 2 μ`.
- `Analysis.complexifyDomain`, `Analysis.complexifyForm`, `Analysis.complexifyForm_adjoint`, `Analysis.resolventOfForm`, `Analysis.semigroupOfForm`: complexification, adjoint symmetry, and real resolvent/semigroup extraction for closed symmetric nonnegative densely defined real forms.
- `Analysis.DirichletForm.complexify`, `Analysis.DirichletForm.complexify_adjoint`, `Analysis.DirichletForm.isSelfAdjoint_complexify_operator`, `Analysis.DirichletForm.resolvent`, `Analysis.DirichletForm.semigroup`, `Analysis.DirichletForm.form_resolvent_add_smul_inner`, `Analysis.DirichletForm.inner_resolvent_comm`, `Analysis.DirichletForm.inner_semigroup_comm`, `Analysis.DirichletForm.norm_smul_resolvent_le`, `Analysis.DirichletForm.resolvent_sub_resolvent`: complexification, self-adjoint associated operator, real resolvent, and real contraction semigroup for `DirichletForm μ`.
- `Analysis.unitCutoffLp`, `Analysis.lpUnitIntervalSet`, `Analysis.ofRealLpCLM_unitCutoffLp_eq_convexProj`, `Analysis.markov_iff_semigroup_mapsTo_unitInterval`, `Analysis.DirichletForm.semigroup_nonneg_and_le_one`, `Analysis.DirichletForm.semigroup_subMarkov`, `Analysis.DirichletForm.semigroup_nonneg`, `Analysis.DirichletForm.resolvent_subMarkov`, `Analysis.DirichletForm.resolvent_nonneg`: Second Beurling–Deny Criterion, positivity, and sub-Markovianity.
- `Analysis.boolTwoPoint_semigroup_nonneg`, `Analysis.boolTwoPoint_semigroup_subMarkov`, `Analysis.boolPureKilling_resolvent_nonneg`: concrete `[Nontrivial]` witnesses on `Lp ℝ 2 (Measure.count : Measure Bool)`.

**Literature-linked results**

- *theorem, close match* — Proved results on closed symmetric bilinear forms, Beurling-Deny-Ouhabaz Markovian semigroups, measure perturbations, and discrete harmonic forms in DirichletForm.Semigroup (Complexification, Contraction Semigroup, and Second Beurling-Deny Criterion). (15 declarations; Ouhabaz 1996; Beurling & Deny 1959; Stollmann & Voigt 1996)
- *theorem, close match* — Proved results on closed symmetric bilinear forms, Beurling-Deny-Ouhabaz Markovian semigroups, measure perturbations, and discrete harmonic forms in DirichletForm.Semigroup (Complexification, Contraction Semigroup, and Second Beurling-Deny Criterion). (15 declarations; Ouhabaz 1996; Beurling & Deny 1959; Stollmann & Voigt 1996)
- *theorem, close match* — Proved results on closed symmetric bilinear forms, Beurling-Deny-Ouhabaz Markovian semigroups, measure perturbations, and discrete harmonic forms in DirichletForm.Semigroup (Complexification, Contraction Semigroup, and Second Beurling-Deny Criterion). (15 declarations; Ouhabaz 1996; Beurling & Deny 1959; Stollmann & Voigt 1996)
- *theorem, close match* — Proved results on closed symmetric bilinear forms, Beurling-Deny-Ouhabaz Markovian semigroups, measure perturbations, and discrete harmonic forms in DirichletForm.Semigroup (Complexification, Contraction Semigroup, and Second Beurling-Deny Criterion). (15 declarations; Ouhabaz 1996; Beurling & Deny 1959; Stollmann & Voigt 1996)

**Sources**: [Fukushima, Oshima & Takeda 2010](https://doi.org/10.1515/9783110218091), *Dirichlet Forms and Symmetric Markov Processes*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Ouhabaz 1996](https://doi.org/10.1007/bf00275797), *Invariance of closed convex sets and domination criteria for semigroups*; [Beurling & Deny 1959](https://doi.org/10.1073/pnas.45.2.208), *Dirichlet Spaces*; [Stollmann & Voigt 1996](https://doi.org/10.1007/bf00396775), *Perturbation of Dirichlet forms by measures*


### Consistent Sub-Markovian $L^p$ Contraction Semigroups

`PaperLib.Analysis.DirichletForm.SubMarkovianLp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DirichletForm/SubMarkovianLp.lean) · 5 public theorems · 4 definitions · 859 lines

Davies' theorem (Theorem 1.4.1) for symmetric sub-Markovian semigroups over an arbitrary measure space $(\alpha, \mu)$: every closed symmetric sub-Markovian form `a` on `L^2(μ)` satisfies `L^1`-contractivity on `L^2(μ)` and `L^p`-contractivity on `L^2(μ) ∩ L^∞(μ)` for all `1 ≤ p < ∞`, and its semigroup extends uniquely from simple functions to a consistent family of strongly continuous contraction semigroups `a.lpSemigroup hsub p hp_top` on `L^p(μ)` (`1 ≤ p < ∞`) agreeing with `a.semigroup` at `p = 2`.

**Main declarations**

- `Analysis.ClosedSymmetricForm.eLpNorm_semigroup_one_le`, `Analysis.ClosedSymmetricForm.eLpNorm_semigroup_le`: `L^1` and `L^p` (`1 ≤ p < ∞`) contraction estimates on `L^2(μ)`.
- `Analysis.ClosedSymmetricForm.lpSemigroup`, `Analysis.ClosedSymmetricForm.lpSemigroup_consistent_ae`, `Analysis.ClosedSymmetricForm.lpSemigroup_two_eq`: consistent $C_0$-contraction semigroups on `L^p(μ)` (`1 ≤ p < ∞`) and generator/semigroup identification at `p = 2`.
- `Analysis.lpSemigroup_zeroSymmetricForm_apply`: concrete witness on `zeroSymmetricForm`.

**Literature-linked results**

- *theorem, close match* — Proved results on closed symmetric bilinear forms, Beurling-Deny-Ouhabaz Markovian semigroups, measure perturbations, and discrete harmonic forms in DirichletForm.SubMarkovianLp (Consistent Sub-Markovian Contraction Semigroups). (5 declarations; Ouhabaz 1996; Beurling & Deny 1959; Stollmann & Voigt 1996)

**Sources**: [Fukushima, Oshima & Takeda 2010](https://doi.org/10.1515/9783110218091), *Dirichlet Forms and Symmetric Markov Processes*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Ouhabaz 1996](https://doi.org/10.1007/bf00275797), *Invariance of closed convex sets and domination criteria for semigroups*; [Beurling & Deny 1959](https://doi.org/10.1073/pnas.45.2.208), *Dirichlet Spaces*; [Stollmann & Voigt 1996](https://doi.org/10.1007/bf00396775), *Perturbation of Dirichlet forms by measures*


### Closed Convex Invariance, Monotone Form Convergence, and Closability

`PaperLib.Analysis.DirichletForm.SymmetricFormConvergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DirichletForm/SymmetricFormConvergence.lean) · 50 public theorems · 16 definitions · 1,142 lines

Flags: 1 formalization caveat

Ouhabaz closed convex set invariance for the semigroup of a closed symmetric form, variational Dirichlet principles, monotone increasing and decreasing form convergence (with a core), closability and canonical form closure via Hilbert completion, and concrete non-closability witnesses.

**Main declarations**

- `Analysis.realConvexProj`, `Analysis.eq_realConvexProj_iff`, `Analysis.ClosedSymmetricForm.mapsTo_semigroup_iff_form_nonneg`.
- `Analysis.ClosedSymmetricForm.dirichletEnergy`, `Analysis.ClosedSymmetricForm.variationalFunctional`, `Analysis.ClosedSymmetricForm.instPartialOrder`, `Analysis.ClosedSymmetricForm.inner_resolvent_le_of_le`, `Analysis.ClosedSymmetricForm.tendsto_resolvent_of_monotone_increasing`, `Analysis.ClosedSymmetricForm.tendsto_resolvent_of_monotone_decreasing_of_core`.
- `Analysis.IsClosableForm`, `Analysis.ClosedSymmetricForm.isClosableForm`, `Analysis.closureForm`, `Analysis.eq_closureForm_of_dense`.
- `Analysis.innerProductSymmetricForm`, `Analysis.zeroSymmetricForm`, `Analysis.zeroSymmetricForm_lt_innerProductSymmetricForm_fin2`, `Analysis.pointEvalForm`, `Analysis.not_isClosableForm_pointEvalForm`.

**Literature-linked results**

- *theorem, close match* — Proved results on closed symmetric bilinear forms, Beurling-Deny-Ouhabaz Markovian semigroups, measure perturbations, and discrete harmonic forms in DirichletForm.SymmetricFormConvergence (Closed Convex Invariance, Monotone Form Convergence, and Closability). (15 declarations; Ouhabaz 1996; Beurling & Deny 1959; Stollmann & Voigt 1996)
- *theorem, close match* — Proved results on closed symmetric bilinear forms, Beurling-Deny-Ouhabaz Markovian semigroups, measure perturbations, and discrete harmonic forms in DirichletForm.SymmetricFormConvergence (Closed Convex Invariance, Monotone Form Convergence, and Closability). (15 declarations; Ouhabaz 1996; Beurling & Deny 1959; Stollmann & Voigt 1996)
- *theorem, close match* — Proved results on closed symmetric bilinear forms, Beurling-Deny-Ouhabaz Markovian semigroups, measure perturbations, and discrete harmonic forms in DirichletForm.SymmetricFormConvergence (Closed Convex Invariance, Monotone Form Convergence, and Closability). (15 declarations; Ouhabaz 1996; Beurling & Deny 1959; Stollmann & Voigt 1996)
- *theorem, close match* — Proved results on closed symmetric bilinear forms, Beurling-Deny-Ouhabaz Markovian semigroups, measure perturbations, and discrete harmonic forms in DirichletForm.SymmetricFormConvergence (Closed Convex Invariance, Monotone Form Convergence, and Closability). (5 declarations; Ouhabaz 1996; Beurling & Deny 1959; Stollmann & Voigt 1996)

**Sources**: [Fukushima, Oshima & Takeda 2010](https://doi.org/10.1515/9783110218091), *Dirichlet Forms and Symmetric Markov Processes*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Ouhabaz 1996](https://doi.org/10.1007/bf00275797), *Invariance of closed convex sets and domination criteria for semigroups*; [Beurling & Deny 1959](https://doi.org/10.1073/pnas.45.2.208), *Dirichlet Spaces*; [Stollmann & Voigt 1996](https://doi.org/10.1007/bf00396775), *Perturbation of Dirichlet forms by measures*


### Truncated Pre-Forms and Resolvent Approximations of a Dirichlet Form

`PaperLib.Analysis.DirichletForm.TruncatedForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DirichletForm/TruncatedForm.lean) · 39 public theorems · 8 definitions · 1,451 lines

Truncated pre-domains $D_{\mathrm{pre}}(Q_\varphi) = \{f \in L^2(\mu) \cap L^\infty(\mu) : \varphi f \in D(Q)\}$ (`prePartDomain`), truncated pre-forms $\mathcal{E}_{\mathrm{pre},\varphi}(f, g) = \mathcal{E}_Q(\varphi f, \varphi g) - \mathcal{E}_Q(\varphi fg, \varphi)$ (`prePartForm`), resolvent approximations $B_{\beta,\varphi}(f, g)$ (`approxPartForm`), normal contraction and product estimates, bounded-product `Lp` helpers, and strong form convergence along energy-bounded `L²` limits.

**Main declarations**

- `Analysis.memLp_top_of_nonneg_le_one`, `Analysis.memLp_top_mul_of_memLp_top`, `Analysis.mulLpOfMemLpTop_comm`, `Analysis.mulLpOfMemLpTop_add_left`, `Analysis.mulLpOfMemLpTop_smul_left`: bounded-product helpers in `Lp ℝ 2 μ`.
- `Analysis.lipLp`, `Analysis.lipLp_coeFn`, `Analysis.norm_lipLp_sub_le`, `Analysis.tendsto_lipLp`, `Analysis.clampReal`, `Analysis.clampReal_zero`, `Analysis.clampReal_lip`, `Analysis.clampReal_abs_le`, `Analysis.clampLp`, `Analysis.clampLp_coeFn`, `Analysis.memLp_top_clampLp`, `Analysis.clampLp_eq_self`, `Analysis.tendsto_clampLp`: normal contraction and symmetric clamping on `Lp ℝ 2 μ`.
- `Analysis.DirichletForm.tendsto_form_of_bounded_tendsto_Lp`, `Analysis.DirichletForm.tendsto_form_sub_of_le`, `Analysis.DirichletForm.tendsto_form_bilin_of_le`, `Analysis.DirichletForm.mem_domain_and_form_le_of_tendsto_Lp`: strong form convergence and lower semicontinuity along `L²`-convergent energy-bounded sequences.
- `Analysis.DirichletForm.prePartDomain`, `Analysis.DirichletForm.mem_prePartDomain_iff`, `Analysis.DirichletForm.memLp_top_of_mem_prePartDomain`, `Analysis.DirichletForm.sq_mem_prePartDomain`, `Analysis.DirichletForm.mul_mem_prePartDomain`, `Analysis.DirichletForm.prePartForm`, `Analysis.DirichletForm.prePartForm_def`, `Analysis.DirichletForm.prePartForm_apply`, `Analysis.DirichletForm.prePartForm_symm`: truncated pre-domain, algebra stability, and truncated pre-form.
- `Analysis.DirichletForm.approxPartForm`, `Analysis.DirichletForm.approxPartForm_def`, `Analysis.DirichletForm.approxPartForm_apply`, `Analysis.DirichletForm.approxPartForm_symm`, `Analysis.DirichletForm.approxPartForm_nonneg`, `Analysis.DirichletForm.approxPartForm_mono_cutoff`, `Analysis.DirichletForm.approxPartForm_le_approxForm_of_dominates`, `Analysis.DirichletForm.approxPartForm_unitCutoff_le`, `Analysis.DirichletForm.tendsto_approxPartForm`, `Analysis.DirichletForm.mem_prePartDomain_iff_bddAbove_approxPartForm`, `Analysis.DirichletForm.prePartForm_nonneg`, `Analysis.DirichletForm.prePartForm_contraction_le`, `Analysis.DirichletForm.prePartForm_sq_le`, `Analysis.DirichletForm.form_mul_le_prePartForm`: resolvent approximations of `prePartForm` and contraction/energy bounds.

**Literature-linked results**

- *theorem, close match* — Proved results on closed symmetric bilinear forms, Beurling-Deny-Ouhabaz Markovian semigroups, measure perturbations, and discrete harmonic forms in DirichletForm.TruncatedForm (Truncated Pre-Forms and Resolvent Approximations of a Dirichlet Form). (15 declarations; Beurling & Deny 1959; Sturm 1994; Fukushima 1971)
- *theorem, close match* — Proved results on closed symmetric bilinear forms, Beurling-Deny-Ouhabaz Markovian semigroups, measure perturbations, and discrete harmonic forms in DirichletForm.TruncatedForm (Truncated Pre-Forms and Resolvent Approximations of a Dirichlet Form). (15 declarations; Beurling & Deny 1959; Sturm 1994; Fukushima 1971)
- *theorem, close match* — Proved results on closed symmetric bilinear forms, Beurling-Deny-Ouhabaz Markovian semigroups, measure perturbations, and discrete harmonic forms in DirichletForm.TruncatedForm (Truncated Pre-Forms and Resolvent Approximations of a Dirichlet Form). (9 declarations; Beurling & Deny 1959; Sturm 1994; Fukushima 1971)

**Sources**: [Fukushima, Oshima & Takeda 2010](https://doi.org/10.1515/9783110218091), *Dirichlet Forms and Symmetric Markov Processes*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Beurling & Deny 1959](https://doi.org/10.1073/pnas.45.2.208), *Dirichlet Spaces*; [Sturm 1994](https://doi.org/10.1515/crll.1994.456.173), *Analysis on local Dirichlet spaces. I. Recurrence, conservativeness and L^p-Liouville properties*; [Fukushima 1971](https://doi.org/10.1090/s0002-9947-1971-0295435-0), *Dirichlet Spaces and Strong Markov Processes*


