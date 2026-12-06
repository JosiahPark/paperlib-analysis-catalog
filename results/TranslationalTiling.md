# Translational Tiling

Area `PaperLib.Analysis.TranslationalTiling` of DeepMind's PaperLib: 15 modules, 319 public theorems, 60 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BandLimitedTiling` | 10 | Band-Limited Neumann Inversion and Laplace-Jump Convergence for FLC Tilings |
| `BoundedDiscrepancy` | 8 | One-Dimensional Bounded-Discrepancy Characterization for Scaled Lattices |
| `BoundedDistance` | 30 | Bounded-Distance Equivalence and One-Dimensional Scaled Integer Lattices |
| `CompactSupportTiling` | 5 | Structure of Compactly Supported 1D `L¹` Translational Tilings (`[KL96]`) |
| `CosetRingStructure` | 20 | Neumann Covering and Coset-Ring Locally Finite Structure |
| `CosetRingTiling` | 2 | Disjoint Arithmetic Progression Reduction for Coset-Ring Tilings |
| `ExponentialSumSpectrum` | 6 | Finite-Spectrum Exponential Sum Theorem for Bounded Continuous Functions |
| `FLCPeriodicity` | 1 | Periodicity of Finite-Local-Complexity `L¹` Translational Tilings |
| `FejerJensenSpectrum` | 18 | Fejér–Schwartz Kernel, Jensen Zero Bound, and Exponential-Sum Averages |
| `HolomorphicStripGlue` | 6 | Holomorphic Gluing Across the Real Axis in a Vertical Strip |
| `LocalWienerTiling` | 2 | Local Wiener Inversion and Laplace-Jump Analysis for FLC Translational Tilings |
| `PackingTilingEquiv` | 28 | Functional Packings and Packing–Tiling Equivalence |
| `Periodicity` | 60 | Periodic Sets, Kronecker Commensurability, Finite Local Complexity, and Fourier Zeros |
| `SubshiftPeriodicity` | 40 | Symbolic Subshift Periodicity and Finite Local Complexity Gap Sequences |
| `UniformDensity` | 83 | Uniform Density and Translational Tilings |

### Band-Limited Neumann Inversion and Laplace-Jump Convergence for FLC Tilings

`PaperLib.Analysis.TranslationalTiling.BandLimitedTiling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TranslationalTiling/BandLimitedTiling.lean) · 10 public theorems · 6 definitions · 1,383 lines

This module develops two analytic pillars for one-dimensional translational tilings along sets `S ⊆ ℝ` of finite local complexity (FLC), following the Iosevich--Kolountzakis and Kolountzakis--Lagarias framework without requiring nonnegativity of the tiling function `ψ`:

1. **Band-limited tiling identity via Neumann iteration**: If `ψ ∈ L¹(ℝ)` tiles `ℝ` a.e. at level `1` along an FLC set `S`, then there is a bandwidth radius `a > 0` such that every Schwartz function `f ∈ 𝓢(ℝ, ℂ)` whose Fourier transform is supported in `(-a, a)` tiles `ℝ` everywhere along `S` with constant sum `((∫ u, ψ u) : ℂ)⁻¹ * ∫ u, f u`.
2. **Laplace-jump functions, boundary convergence, and half-line uniqueness**: For a sequence `s : ℤ → ℝ` with uniform lower step bound `δ₀ > 0`, the half-plane Laplace--Dirichlet functions `laplaceTilingPlus` and `laplaceTilingMinus` are holomorphic on the upper and lower half-planes, obey `O(1 + |Im z|⁻¹)` growth near `ℝ`, have vanishing distributional jump across `(-a, a)` whenever `s` satisfies the band-limited tiling identity, and uniquely determine the positive and negative halves of `s` from their values on `± i (0, ∞)`.

**Main declarations**

- `MeasureTheory.exists_bandRadius_tsum_eq_inv_integral_mul_integral`
- `MeasureTheory.laplaceTilingPlus`, `MeasureTheory.laplaceTilingPlus_def`
- `MeasureTheory.laplaceTilingMinus`, `MeasureTheory.laplaceTilingMinus_def`
- `MeasureTheory.differentiableOn_laplaceTilingPlus`, `MeasureTheory.differentiableOn_laplaceTilingMinus`
- `MeasureTheory.norm_laplaceTilingPlus_le`, `MeasureTheory.norm_laplaceTilingMinus_le`
- `MeasureTheory.tendsto_integral_laplaceTiling_jump`
- `MeasureTheory.eq_on_nat_of_laplaceTilingPlus_eq`, `MeasureTheory.eq_on_negSucc_of_laplaceTilingMinus_eq`

**Literature-linked results**

- *theorem, exact match* — Band-limited Neumann inversion identities and holomorphy, growth, and boundary jump bounds for Laplace transforms of FLC tilings. (10 declarations; Iosevich & Kolountzakis 2013; Kolountzakis & Lagarias 1996; Kolountzakis & Lev 2016)

**Sources**: [Katznelson 2004](https://doi.org/10.1017/cbo9781139165372), *An Introduction to Harmonic Analysis*; [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Iosevich & Kolountzakis 2013](https://doi.org/10.2140/apde.2013.6.819), *Periodicity of the spectrum in dimension one*; [Kolountzakis & Lagarias 1996](https://doi.org/10.1215/s0012-7094-96-08227-7), *Structure of tilings of the line by a function*; [Kolountzakis & Lev 2016](https://doi.org/10.1093/imrn/rnv283), *On Non-Periodic Tilings of the Real Line by a Function*


### One-Dimensional Bounded-Discrepancy Characterization for Scaled Lattices

`PaperLib.Analysis.TranslationalTiling.BoundedDiscrepancy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TranslationalTiling/BoundedDiscrepancy.lean) · 8 public theorems · 2 definitions · 488 lines

Proves the one-dimensional bounded-discrepancy characterization for bounded-distance equivalence to a scaled integer lattice $\alpha\mathbb{Z}$ ($\alpha > 0$): a `Delone.DeloneSet ℝ` is bounded-distance equivalent to `Delone.scaledIntLattice α` if and only if its closed-interval discrepancy $|\#(D \cap [x, x + r]) - r/\alpha|$ is uniformly bounded over all $x \in \mathbb{R}$ and $r \ge 0$, together with half-open interval variants, unbounded-discrepancy obstructions, and domain witnesses, under standard Lean axioms.

**Main declarations**

- `Delone.BoundedDistanceEquiv.hasUniformDensityReal_scaledIntLattice`, `Delone.BoundedDistanceEquiv.exists_inter_Icc_discrepancy_le`, `Delone.BoundedDistanceEquiv.exists_inter_Ico_discrepancy_le`, `Delone.not_boundedDistanceEquiv_scaledIntLattice_of_unbounded_Ico`: necessity of uniform density $\alpha^{-1}$, uniform closed/half-open interval discrepancy bounds, and the unbounded half-open interval discrepancy obstruction.
- `Delone.boundedDistanceEquiv_scaledIntLattice_of_inter_Icc_discrepancy_le`, `Delone.boundedDistanceEquiv_scaledIntLattice_iff`: sufficiency via order-preserving signed rank enumeration and full iff characterization for `Delone.DeloneSet ℝ`.
- `Delone.boundedDistanceEquiv_scaledIntDeloneSet_self`, `Delone.not_boundedDistanceEquiv_scaledIntDeloneSet_one_two`: positive and negative witnesses on `Delone.DeloneSet ℝ`.

**Literature-linked results**

- *theorem, exact match* — One-dimensional bounded-discrepancy characterization of Delone sets bounded-distance equivalent to a scaled integer lattice αℤ. (8 declarations; Laczkovich 1992)

**Sources**: [Baake & Grimm 2013](https://doi.org/10.1017/cbo9781139025256), *Aperiodic Order*; [Katznelson 2004](https://doi.org/10.1017/cbo9781139165372), *An Introduction to Harmonic Analysis*; [Laczkovich 1992](https://doi.org/10.1112/jlms/s2-46.1.39), *Uniformly Spread Discrete Sets in R d*


### Bounded-Distance Equivalence and One-Dimensional Scaled Integer Lattices

`PaperLib.Analysis.TranslationalTiling.BoundedDistance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TranslationalTiling/BoundedDistance.lean) · 30 public theorems · 3 definitions · 481 lines

Bounded-distance equivalence between subsets of a metric space, invariance of one-dimensional uniform density `MeasureTheory.HasUniformDensityReal` under bounded-distance equivalence, and the scaled integer lattice `Delone.scaledIntLattice` with its canonical `Delone.DeloneSet ℝ` structure and interval discrepancy bound, proved under standard Lean axioms.

**Main declarations**

- `Delone.BoundedDistanceEquiv`, `Delone.boundedDistanceEquiv_def`, `Delone.boundedDistanceEquiv_iff`, `Delone.BoundedDistanceEquiv.refl`, `Delone.BoundedDistanceEquiv.symm`, `Delone.BoundedDistanceEquiv.trans`, `Delone.equivalence_boundedDistanceEquiv`, `Delone.boundedDistanceEquiv_vadd`: bounded-distance equivalence in metric spaces and translation invariance on normed additive commutative groups.
- `Delone.BoundedDistanceEquiv.image_mem_Icc_subset`, `Delone.BoundedDistanceEquiv.mem_Icc_subset_image`, `Delone.BoundedDistanceEquiv.ncard_inter_Icc_le`, `Delone.BoundedDistanceEquiv.finite_inter_Icc_iff`, `Delone.BoundedDistanceEquiv.hasUniformDensityReal`, `Delone.BoundedDistanceEquiv.hasUniformDensityReal_iff`, `Delone.BoundedDistanceEquiv.isUniformlyDistributedReal_iff`, `Delone.BoundedDistanceEquiv.uniformDensityReal_eq`: interval finiteness, cardinality transfer, and invariance of one-dimensional uniform density under bounded-distance equivalence on `ℝ`.
- `Delone.scaledIntLattice`, `Delone.scaledIntLattice_def`, `Delone.mem_scaledIntLattice_iff`, `Delone.isSeparated_scaledIntLattice`, `Delone.isCover_scaledIntLattice`, `Delone.scaledIntDeloneSet`, `Delone.coe_scaledIntDeloneSet`, `Delone.hasUniformDensityReal_scaledIntLattice`, `Delone.uniformDensityReal_scaledIntLattice`, `Delone.finite_scaledIntLattice_inter_Icc`, `Delone.abs_ncard_scaledIntLattice_inter_Icc_sub_le`: the scaled integer lattice $\alpha\mathbb{Z}$ as a `Delone.DeloneSet ℝ`, its uniform density $\alpha^{-1}$, and its exact interval discrepancy bound `≤ 1`.
- `Delone.boundedDistanceEquiv_scaledIntLattice_one_half_vadd`, `Delone.not_boundedDistanceEquiv_scaledIntLattice_one_two`: concrete positive and negative witnesses.

**Literature-linked results**

- *theorem, exact match* — Equivalence-relation properties of bounded-distance equivalence and invariance of one-dimensional uniform asymptotic density. (30 declarations; Laczkovich 1992)

**Sources**: [Baake & Grimm 2013](https://doi.org/10.1017/cbo9781139025256), *Aperiodic Order*; [Laczkovich 1992](https://doi.org/10.1112/jlms/s2-46.1.39), *Uniformly Spread Discrete Sets in R d*


### Structure of Compactly Supported 1D `L¹` Translational Tilings (`[KL96]`)

`PaperLib.Analysis.TranslationalTiling.CompactSupportTiling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TranslationalTiling/CompactSupportTiling.lean) · 5 public theorems · 0 definitions · 1,352 lines

Pure-proof under standard Lean axioms of the Kolountzakis--Lagarias structure theorem for one-dimensional compactly supported nonnegative `L¹` translational tilings (`HasCompactSupportL1TilingDisjointAP`): if `T ⊆ ℝ` is countable and `φ ∈ L¹(ℝ)` is compactly supported and nonnegative a.e. with `∑' t : T, φ (x - t) = 1` for a.e. `x ∈ ℝ`, then `T` is a finite disjoint union of arithmetic progressions `T = ⨆ j, (a_j ℤ + b_j)` (`a_j > 0`).

**Main declarations**

- `MeasureTheory.hasCompactSupportL1TilingDisjointAP`: pure-proof under standard Lean axioms of `HasCompactSupportL1TilingDisjointAP`.
- `MeasureTheory.isDisjointUnionArithProg_of_hasCompactSupport_tilesAtLevelAE`: direct theorem form.
- `MeasureTheory.isPeriodicSet_of_hasCompactSupport_tilesAtLevelAE_of_uniformlyDiscrete`: periodicity corollary under uniform discreteness.
- `MeasureTheory.compactSupportL1TilingDisjointAP_witness_indicator_Ico`, `MeasureTheory.not_isDisjointUnionArithProg_singleton_zero`: positive and negative witnesses.

**Literature-linked results**

- *theorem, exact match* — Kolountzakis-Lagarias structure theorem proving that compactly supported nonnegative L¹ translational tilings decompose into finitely many arithmetic progressions and are periodic when uniformly discrete. (5 declarations; Kolountzakis & Lagarias 1996; Lagarias & Wang 1996)

**Sources**: [Katznelson 2004](https://doi.org/10.1017/cbo9781139165372), *An Introduction to Harmonic Analysis*; [Baake & Grimm 2013](https://doi.org/10.1017/cbo9781139025256), *Aperiodic Order*; [Kolountzakis & Lagarias 1996](https://doi.org/10.1215/s0012-7094-96-08227-7), *Structure of tilings of the line by a function*; [Lagarias & Wang 1996](https://doi.org/10.1007/s002220050056), *Tiling the line with translates of one tile*


### Neumann Covering and Coset-Ring Locally Finite Structure

`PaperLib.Analysis.TranslationalTiling.CosetRingStructure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TranslationalTiling/CosetRingStructure.lean) · 20 public theorems · 2 definitions · 1,162 lines

Under standard Lean axioms, group-theoretic and order-theoretic infrastructure for one-dimensional translational tilings: B. H. Neumann's group-covering lemma for additive groups, a finite-interval Neumann covering lemma for dense additive subgroups of `ℝ`, and the structure theorem for locally finite sets in the Boolean algebra generated by additive cosets of `ℝ`.

**Main declarations**

- `AddCommGroup.exists_finite_quotient_of_iUnion_vadd_eq_univ`, `AddCommGroup.not_univ_subset_union_finite_iUnion_vadd_of_infinite_quotient`: B. H. Neumann's group-covering lemma for additive commutative groups.
- `MeasureTheory.not_dense_vadd_inter_Ioo_subset_union_finite_iUnion_vadd`: finite-interval Neumann covering lemma for dense additive subgroups of `ℝ`.
- `MeasureTheory.IsBoolCombAddCosets`, `MeasureTheory.isBoolCombAddCosets_def`, `MeasureTheory.isBoolCombAddCosets_iff`, `MeasureTheory.isBoolCombAddCosets_iff_mem_cosetRing`, `MeasureTheory.exists_indicator_eq_sum_arithProg_add_finsupp_of_isBoolCombAddCosets`, `MeasureTheory.exists_symmDiff_finite_arithProg_of_isBoolCombAddCosets`: Boolean algebra of additive cosets of `ℝ` and structure of its locally finite members.

**Literature-linked results**

- *theorem, exact match* — B. H. Neumann's finite-coset group covering lemma, dense-subgroup interval covering bounds, and structure of locally finite coset-ring sets in ℝ. (20 declarations; Neumann 1954; Cohen 1960)

**Sources**: [Rudin 1990](https://doi.org/10.1002/9781118165621), *Fourier Analysis on Groups*; [Folland 2015](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*; [Neumann 1954](https://doi.org/10.1112/jlms/s1-29.2.236), *Groups Covered By Permutable Subsets*; [Cohen 1960](https://doi.org/10.2307/2372731), *On a Conjecture of Littlewood and Idempotent Measures*


### Disjoint Arithmetic Progression Reduction for Coset-Ring Tilings

`PaperLib.Analysis.TranslationalTiling.CosetRingTiling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TranslationalTiling/CosetRingTiling.lean) · 2 public theorems · 0 definitions · 913 lines

Harmonic-analytic reduction for one-dimensional compactly supported `L¹` translational tilings: using Poisson summation on Schwartz test functions and Fourier-analytic continuation, any compactly supported nonnegative integrable function `φ : ℝ → ℝ` that tiles `ℝ` at level `1` a.e. along a countable translation set `T` lying in the Boolean algebra of additive cosets forces `T` to be a finite disjoint union of arithmetic progressions (`[KL96]` Part A).

**Main declarations**

- `MeasureTheory.isDisjointUnionArithProg_of_isBoolCombAddCosets_of_tilesAtLevelAE`: coset-ring to disjoint arithmetic progressions reduction for compactly supported `L¹` tilings.
- `MeasureTheory.isPeriodicSet_of_isBoolCombAddCosets_of_tilesAtLevelAE_of_uniformlyDiscrete`: uniformly discrete coset-ring tilings are periodic.

**Literature-linked results**

- *theorem, exact match* — Harmonic-analytic reduction showing that compactly supported nonnegative L¹ tilings over coset-ring sets decompose into disjoint arithmetic progressions and are periodic when uniformly discrete. (2 declarations; Kolountzakis & Lagarias 1996; Cohen 1960)

**Sources**: [Rudin 1990](https://doi.org/10.1002/9781118165621), *Fourier Analysis on Groups*; [Katznelson 2004](https://doi.org/10.1017/cbo9781139165372), *An Introduction to Harmonic Analysis*; [Kolountzakis & Lagarias 1996](https://doi.org/10.1215/s0012-7094-96-08227-7), *Structure of tilings of the line by a function*; [Cohen 1960](https://doi.org/10.2307/2372731), *On a Conjecture of Littlewood and Idempotent Measures*


### Finite-Spectrum Exponential Sum Theorem for Bounded Continuous Functions

`PaperLib.Analysis.TranslationalTiling.ExponentialSumSpectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TranslationalTiling/ExponentialSumSpectrum.lean) · 6 public theorems · 5 definitions · 1,058 lines

This module proves the one-dimensional finite-spectrum distributional characterization of finite exponential sums on `ℝ`: if `g : ℝ → ℂ` is continuous, uniformly bounded, and orthogonal to every Schwartz test function `w ∈ 𝓢(ℝ, ℂ)` whose Fourier transform is compactly supported and disjoint from a finite set `F : Finset ℝ`, then `g` is a linear combination of the characters `x ↦ Real.fourierChar (-(lam * x))` for `lam ∈ F`.

**Main declarations**

- `MeasureTheory.eq_zero_of_integral_schwartz_eq_zero`: empty-spectrum uniqueness for bounded continuous functions orthogonal to all `w = 𝓕⁻ η` with compactly supported `η ∈ 𝓢(ℝ, ℂ)`.
- `MeasureTheory.forall_add_eq_of_integral_schwartz_eq_zero_singleton_zero`, `MeasureTheory.exists_const_of_integral_schwartz_eq_zero_singleton_zero`: singleton-`{0}` spectrum translation invariance and constancy via `dslope Complex.exp 0` cutoffs.
- `MeasureTheory.exists_eq_sum_fourierChar_of_integral_schwartz_eq_zero`: finite-spectrum exponential sum theorem.
- `MeasureTheory.exists_eq_sum_fourierChar_singleton_zero_witness`, `MeasureTheory.not_forall_integral_schwartz_eq_zero_of_exp_decay`: positive and negative witnesses.

**Literature-linked results**

- *theorem, exact match* — Characterization of bounded continuous functions orthogonal to Schwartz tests vanishing near a finite frequency set as finite linear combinations of exponential characters. (6 declarations; Wiener 1932; Kolountzakis & Lagarias 1996)

**Sources**: [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Katznelson 2004](https://doi.org/10.1017/cbo9781139165372), *An Introduction to Harmonic Analysis*; [Wiener 1932](https://doi.org/10.2307/1968102), *Tauberian Theorems*; [Kolountzakis & Lagarias 1996](https://doi.org/10.1215/s0012-7094-96-08227-7), *Structure of tilings of the line by a function*


### Periodicity of Finite-Local-Complexity `L¹` Translational Tilings

`PaperLib.Analysis.TranslationalTiling.FLCPeriodicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TranslationalTiling/FLCPeriodicity.lean) · 1 public theorems · 0 definitions · 444 lines

Pure-proof under standard Lean axioms of the Iosevich--Kolountzakis / Kolountzakis--Lev periodicity theorem for one-dimensional `L¹` translational tilings along sets of finite local complexity (`HasFLCL1TilingPeriodic`), combining:

1. **Neumann band-limited inversion** (`BandLimitedTiling`): every Schwartz function with Fourier support in `(-a, a)` tiles `ℝ` along `S` at constant level `D = (∫ ψ)⁻¹`.
2. **Orbit-closure stability**: every gap sequence `y ∈ orbitClosureGapSeq s` yields a cumulative enumeration `cumulEnumOfGapSeq y` satisfying the same band-limited tiling identity.
3. **Laplace–Dirichlet gluing and half-line uniqueness** (`HolomorphicStripGlue` + `BandLimitedTiling`): for any two sequences `y₁, y₂ ∈ orbitClosureGapSeq s`, agreeing on either `(-∞, 0)` or `[0, ∞)` forces their glued strip transforms to coincide identically, proving two-sided unique determination.
4. **Symbolic subshift periodicity** (`SubshiftPeriodicity`): two-sided unique determination on `orbitClosureGapSeq s` forces `S` to be periodic.

**Main declarations**

- `MeasureTheory.hasFLCL1TilingPeriodic`

**Literature-linked results**

- *theorem, exact match* — Iosevich-Kolountzakis / Kolountzakis-Lev periodicity theorem for one-dimensional L¹ translational tilings along sets of finite local complexity. (1 declaration; Iosevich & Kolountzakis 2013; Kolountzakis & Lev 2016; Kolountzakis & Lagarias 1996)

**Sources**: [Baake & Grimm 2013](https://doi.org/10.1017/cbo9781139025256), *Aperiodic Order*; [Katznelson 2004](https://doi.org/10.1017/cbo9781139165372), *An Introduction to Harmonic Analysis*; [Iosevich & Kolountzakis 2013](https://doi.org/10.2140/apde.2013.6.819), *Periodicity of the spectrum in dimension one*; [Kolountzakis & Lev 2016](https://doi.org/10.1093/imrn/rnv283), *On Non-Periodic Tilings of the Real Line by a Function*; [Kolountzakis & Lagarias 1996](https://doi.org/10.1215/s0012-7094-96-08227-7), *Structure of tilings of the line by a function*


### Fejér–Schwartz Kernel, Jensen Zero Bound, and Exponential-Sum Averages

`PaperLib.Analysis.TranslationalTiling.FejerJensenSpectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TranslationalTiling/FejerJensenSpectrum.lean) · 18 public theorems · 7 definitions · 791 lines

Harmonic-analytic and complex-analytic building blocks for one-dimensional translational tilings:

1. **Positive band-limited Fejér–Schwartz kernel**: a Schwartz function `fejerSchwartzKernel : 𝓢(ℝ, ℂ)` satisfying `fejerSchwartzKernel 0 = 1`, real nonnegativity `(fejerSchwartzKernel x).im = 0` and `0 ≤ (fejerSchwartzKernel x).re`, and Fourier support `tsupport (𝓕 (fejerSchwartzKernel : ℝ → ℂ)) ⊆ Set.Ioo (-1 : ℝ) 1`, together with dilated kernels `fejerSchwartzKernelScaled a ha` with Fourier support in `(-a, a)`.
2. **Jensen linear bound on real Fourier zeros**: for compactly supported `φ ∈ L¹(ℝ)` with `∫ x, φ x ≠ 0`, the real zero set `{ξ : ℝ | |ξ| ≤ R ∧ 𝓕 φ ξ = 0}` is finite for all `R ≥ 1` with cardinality bounded linearly by `C * R`.
3. **Cesàro averages and mean-square Parseval identity for finite exponential sums**: convergence of symmetric averages `⨍ x in Set.Icc (-R) R, ...` of finite linear combinations of `Real.fourierChar (ξ * x)` and of their squared norms to `∑ ξ ∈ F, ‖c ξ‖ ^ 2`.

**Main declarations**

- `MeasureTheory.fejerSchwartzKernel`, `MeasureTheory.fejerSchwartzKernel_zero`, `MeasureTheory.fejerSchwartzKernel_ne_zero`, `MeasureTheory.fejerSchwartzKernel_im`, `MeasureTheory.fejerSchwartzKernel_re_nonneg`, `MeasureTheory.tsupport_fourier_fejerSchwartzKernel_subset`, `MeasureTheory.fourier_fejerSchwartzKernel_eq_zero_of_notMem`
- `MeasureTheory.fejerSchwartzKernelScaled`, `MeasureTheory.fejerSchwartzKernelScaled_apply`, `MeasureTheory.fejerSchwartzKernelScaled_zero`, `MeasureTheory.fejerSchwartzKernelScaled_im`, `MeasureTheory.fejerSchwartzKernelScaled_re_nonneg`, `MeasureTheory.tsupport_fourier_fejerSchwartzKernelScaled_subset`
- `MeasureTheory.card_zeros_complexFourierIntegral_le`, `MeasureTheory.card_zeros_complexFourierIntegral_le_nonneg`, `MeasureTheory.card_zeros_indicator_Icc_zero_one`
- `MeasureTheory.tendsto_average_sum_fourierChar`, `MeasureTheory.tendsto_average_norm_sq_sum_fourierChar`, `MeasureTheory.tendsto_intervalAverage_sum_fourierChar`, `MeasureTheory.tendsto_intervalAverage_norm_sq_sum_fourierChar`

**Literature-linked results**

- *theorem, close match* — Nonnegativity, compact Fourier support, Jensen zero bounds, and exponential-sum average estimates for Fejér-Schwartz kernels. (18 declarations; Wiener 1932; Kolountzakis & Lagarias 1996)

**Sources**: [Katznelson 2004](https://doi.org/10.1017/cbo9781139165372), *An Introduction to Harmonic Analysis*; [Conway 1978](https://doi.org/10.1007/978-1-4612-6313-5), *Functions of One Complex Variable I*; [Wiener 1932](https://doi.org/10.2307/1968102), *Tauberian Theorems*; [Kolountzakis & Lagarias 1996](https://doi.org/10.1215/s0012-7094-96-08227-7), *Structure of tilings of the line by a function*


### Holomorphic Gluing Across the Real Axis in a Vertical Strip

`PaperLib.Analysis.TranslationalTiling.HolomorphicStripGlue` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TranslationalTiling/HolomorphicStripGlue.lean) · 6 public theorems · 0 definitions · 1,449 lines

This module proves a (under standard Lean axioms) complex-analytic gluing theorem across an open interval `(-a, a)` of the real axis inside the infinite vertical strip `Ω = {z : ℂ | |z.re| < a}`: if `HPlus` and `HMinus` are holomorphic on the upper and lower half-strips `{|z.re| < a ∧ 0 < z.im}` and `{|z.re| < a ∧ z.im < 0}`, satisfy the one-sided boundary growth bound `O(1 + |z.im|⁻¹)` near `ℝ`, and have zero distributional jump across `(-a, a)` against smooth compactly supported test functions, then they glue into a single holomorphic function `H` on `Ω`.

**Main declarations**

- `Complex.differentiableOn_of_continuousOn_of_differentiableOn_im_ne_zero`: Morera gluing across the real axis for a continuous function holomorphic off `ℝ`.
- `Complex.isExactOn_reProdIm`: Every holomorphic function on an open Cartesian product of real intervals admits a global complex primitive.
- `Complex.exists_differentiableOn_strip_of_tendsto_jump_zero`: Under standard Lean axioms, holomorphic strip gluing across `(-a, a) ⊆ ℝ` under `O(1 + |Im z|⁻¹)` growth and zero distributional jump.
- `Complex.stripGlue_witness_inv_sub_two`: Non-vacuity positive witness `(z - 2)⁻¹` on `{|z.re| < 1}`.
- `Complex.not_tendsto_jump_zero_const_one_neg_one`: Sharpness counterexample showing the `±1` jump across `ℝ` satisfies differentiability and growth but fails zero-jump and gluing.
- `Complex.not_exists_strip_glue_inv`: Sharpness counterexample showing `z⁻¹` satisfies differentiability on both half-strips and the `O(1 + |Im z|⁻¹)` bound yet admits no holomorphic gluing across `(-1, 1)` (and hence fails the zero-jump condition).

**Literature-linked results**

- *theorem, close match* — Holomorphic gluing across an open real interval inside a vertical strip from vanishing upper/lower boundary jump limits, with exactness and sharpness witnesses. (6 declarations; Iosevich & Kolountzakis 2013; Kolountzakis & Lagarias 1996)

**Sources**: [Conway 1978](https://doi.org/10.1007/978-1-4612-6313-5), *Functions of One Complex Variable I*; [Lang 1999](https://doi.org/10.1007/978-1-4757-3083-8), *Complex Analysis*; [Iosevich & Kolountzakis 2013](https://doi.org/10.2140/apde.2013.6.819), *Periodicity of the spectrum in dimension one*; [Kolountzakis & Lagarias 1996](https://doi.org/10.1215/s0012-7094-96-08227-7), *Structure of tilings of the line by a function*


### Local Wiener Inversion and Laplace-Jump Analysis for FLC Translational Tilings

`PaperLib.Analysis.TranslationalTiling.LocalWienerTiling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TranslationalTiling/LocalWienerTiling.lean) · 2 public theorems · 0 definitions · 993 lines

This module develops the harmonic-analytic and distributional core of the Iosevich--Kolountzakis / Kolountzakis--Lagarias periodicity theorem for one-dimensional `L¹` translational tilings along sets `S ⊆ ℝ` of finite local complexity (without assuming nonnegativity of the tiling function `ψ`).

**Main declarations**

- `MeasureTheory.hasUniformDensityReal_of_flc_of_ae_tsum_eq_one`
- `MeasureTheory.integral_pos_of_flc_of_ae_tsum_eq_one`

**Literature-linked results**

- *theorem, exact match* — Positivity of the tile integral and uniform asymptotic density of the translation set for one-dimensional FLC L¹ tilings. (2 declarations; Wiener 1932; Iosevich & Kolountzakis 2013; Kolountzakis & Lev 2016)

**Sources**: [Katznelson 2004](https://doi.org/10.1017/cbo9781139165372), *An Introduction to Harmonic Analysis*; [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Wiener 1932](https://doi.org/10.2307/1968102), *Tauberian Theorems*; [Iosevich & Kolountzakis 2013](https://doi.org/10.2140/apde.2013.6.819), *Periodicity of the spectrum in dimension one*; [Kolountzakis & Lev 2016](https://doi.org/10.1093/imrn/rnv283), *On Non-Periodic Tilings of the Real Line by a Function*


### Functional Packings and Packing–Tiling Equivalence

`PaperLib.Analysis.TranslationalTiling.PackingTilingEquiv` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TranslationalTiling/PackingTilingEquiv.lean) · 28 public theorems · 8 definitions · 1,034 lines

Functional translational packings in $\mathbb{R}^d$ (`EuclideanSpace ℝ (Fin d)`) and $\mathbb{R}$, automatic countability of functional packings by nonnegative integrable profiles of positive integral, Kolountzakis' packing–tiling equivalence (`[K99]`), set-packing characterization via almost-everywhere pairwise disjointness, unit-interval tiling rigidity forcing $\Lambda = \mathbb{Z}$, and positive and sharpness witnesses under standard Lean axioms.

**Main declarations**

- `MeasureTheory.IsFunctionalPacking`, `MeasureTheory.isFunctionalPacking_def`, `MeasureTheory.isFunctionalPacking_iff`, `MeasureTheory.IsFunctionalPackingAE`, `MeasureTheory.isFunctionalPackingAE_def`, `MeasureTheory.isFunctionalPackingAE_iff`, `MeasureTheory.IsFunctionalPackingReal`, `MeasureTheory.isFunctionalPackingReal_def`, `MeasureTheory.isFunctionalPackingReal_iff`, `MeasureTheory.IsFunctionalPackingAEReal`, `MeasureTheory.isFunctionalPackingAEReal_def`, `MeasureTheory.isFunctionalPackingAEReal_iff`.
- `MeasureTheory.IsFunctionalPacking.isFunctionalPackingAE`, `MeasureTheory.IsFunctionalPackingReal.isFunctionalPackingAEReal`, `MeasureTheory.TilesAtLevel.isFunctionalPacking`, `MeasureTheory.TilesAtLevelAE.isFunctionalPackingAE`, `MeasureTheory.TilesAtLevelReal.isFunctionalPackingReal`, `MeasureTheory.TilesAtLevelAEReal.isFunctionalPackingAEReal`, `MeasureTheory.isFunctionalPacking_finOne_iff`, `MeasureTheory.isFunctionalPackingAE_finOne_iff`.
- `MeasureTheory.countable_of_isFunctionalPackingAE`, `MeasureTheory.countable_of_isFunctionalPackingAEReal`: automatic countability of functional packings.
- `MeasureTheory.tilesAtLevelAE_iff_of_isFunctionalPackingAE_of_countable`, `MeasureTheory.tilesAtLevelAE_iff_of_isFunctionalPackingAE`, `MeasureTheory.tilesAtLevelAEReal_iff_of_isFunctionalPackingAEReal_of_countable`, `MeasureTheory.tilesAtLevelAEReal_iff_of_isFunctionalPackingAEReal`: Kolountzakis' packing–tiling equivalence.
- `MeasureTheory.isFunctionalPackingAEReal_indicator_iff_pairwise_ae_disjoint`, `MeasureTheory.eq_int_of_zero_mem_of_unitInterval_tiles`, `MeasureTheory.eq_int_of_zero_mem_of_Icc_unit_tiles`: set packing and unit-interval tiling rigidity.
- `MeasureTheory.isFunctionalPackingReal_Ico_zero_one_int`, `MeasureTheory.isFunctionalPackingReal_Ico_zero_one_two_int_not_tiles`, `MeasureTheory.not_isFunctionalPackingAEReal_Ico_zero_two_int`: positive and sharpness witnesses.

**Literature-linked results**

- *theorem, exact match* — Automatic countability of functional packings and Kolountzakis's equivalence between maximal-density packings and a.e. translational tilings. (28 declarations; Kolountzakis 2000; Kolountzakis & Lagarias 1996)

**Sources**: [Baake & Grimm 2013](https://doi.org/10.1017/cbo9781139025256), *Aperiodic Order*; [Katznelson 2004](https://doi.org/10.1017/cbo9781139165372), *An Introduction to Harmonic Analysis*; [Kolountzakis 2000](https://doi.org/10.1112/s0024609300007281), *Packing, Tiling, Orthogonality and Completeness*; [Kolountzakis & Lagarias 1996](https://doi.org/10.1215/s0012-7094-96-08227-7), *Structure of tilings of the line by a function*


### Periodic Sets, Kronecker Commensurability, Finite Local Complexity, and Fourier Zeros

`PaperLib.Analysis.TranslationalTiling.Periodicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TranslationalTiling/Periodicity.lean) · 60 public theorems · 7 definitions · 1,188 lines

Structural and harmonic-analytic foundations for periodicity of translational tilings on `ℝ`: periodic sets (`T = a ℤ + F`), Kronecker commensurability of uniformly discrete unions of progressions, the difference-set characterization of finite local complexity (`HasBoundedGaps S ∧ IsClosed (S - S) ∧ DiscreteTopology ↥(S - S)`), and discreteness of real Fourier zeros of compactly supported `L¹` functions via entire Fourier--Laplace extension and `L¹` Fourier uniqueness.

**Main declarations**

- `MeasureTheory.IsPeriodicSet`, `MeasureTheory.IsDisjointUnionArithProg`, `MeasureTheory.isPeriodicSet_iff_exists_pos_add_mem_of_finite_inter_Icc`, `MeasureTheory.exists_rat_eq_div_of_arithProg_subset_of_uniformlyDiscrete`, `MeasureTheory.isPeriodicSet_of_isDisjointUnionArithProg_of_uniformlyDiscrete`.
- `MeasureTheory.HasFiniteLocalComplexity`, `MeasureTheory.HasBoundedGaps`, `MeasureTheory.hasFiniteLocalComplexity_iff_boundedGaps_and_discrete_closed`, `MeasureTheory.complexFourierIntegral`, `MeasureTheory.differentiable_complexFourierIntegral`, `MeasureTheory.isClosed_and_discreteTopology_setOf_fourier_eq_zero`, `MeasureTheory.isClosed_and_discreteTopology_of_subset_insert_zero`, `MeasureTheory.isClosed_and_discreteTopology_setOf_fourier_norm_sq_eq_zero`.
- `MeasureTheory.HasCompactSupportL1TilingDisjointAP`, `MeasureTheory.HasFLCL1TilingPeriodic`, `HasCompactSupportL1TilingDisjointAP.isDisjointUnionArithProg_of_forall_tsum_eq_one`, `MeasureTheory.HasCompactSupportL1TilingDisjointAP.isPeriodicSet_of_uniformlyDiscrete`, `MeasureTheory.HasFLCL1TilingPeriodic.isPeriodicSet_of_forall_tsum_eq_one`, `MeasureTheory.HasFLCL1TilingPeriodic.isPeriodicSet_of_boundedGaps_and_discrete_closed`, `MeasureTheory.integral_pos_of_ae_tsum_eq_one`, `MeasureTheory.tiling_baseCase_indicator_Ico_zero_one_range_intCast`, `MeasureTheory.not_ae_tsum_indicator_Ico_zero_one_int_sdiff_zero`, `MeasureTheory.tiling_counterexample_indicator_singleton_zero_univ`.

**Literature-linked results**

- *theorem, exact match* — Affine invariances, Kronecker commensurability of uniformly discrete unions of arithmetic progressions, and difference-set characterizations of finite local complexity. (60 declarations; Kolountzakis & Lagarias 1996; Lagarias & Wang 1996; Iosevich & Kolountzakis 2013)

**Sources**: [Baake & Grimm 2013](https://doi.org/10.1017/cbo9781139025256), *Aperiodic Order*; [Katznelson 2004](https://doi.org/10.1017/cbo9781139165372), *An Introduction to Harmonic Analysis*; [Kolountzakis & Lagarias 1996](https://doi.org/10.1215/s0012-7094-96-08227-7), *Structure of tilings of the line by a function*; [Lagarias & Wang 1996](https://doi.org/10.1007/s002220050056), *Tiling the line with translates of one tile*; [Iosevich & Kolountzakis 2013](https://doi.org/10.2140/apde.2013.6.819), *Periodicity of the spectrum in dimension one*


### Symbolic Subshift Periodicity and Finite Local Complexity Gap Sequences

`PaperLib.Analysis.TranslationalTiling.SubshiftPeriodicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TranslationalTiling/SubshiftPeriodicity.lean) · 40 public theorems · 4 definitions · 763 lines

Under standard Lean axioms, symbolic dynamics and finite local complexity (FLC) gap-sequence infrastructure for one-dimensional translational tilings:

1. **Two-sided unique determination implies periodicity**: for any two-sided sequence `d : ℤ → α` taking values in a finite discrete space `α`, its shift orbit closure `orbitClosureSeq d` in `ℤ → α` satisfies forward and backward unique determination if and only if `d` is periodic.
2. **FLC gap-sequence bridge**: consecutive gaps `gapSeq s`, shift orbit closure `orbitClosureGapSeq s` in `ℤ → ℝ`, cumulative enumeration `cumulEnumOfGapSeq x` with `s̃ 0 = 0` and `s̃ (n + 1) = s̃ n + x n`, uniform positive FLC gap bounds, finite-window matching between `cumulEnumOfGapSeq x` and translated enumerations `s (· + k) - s k`, and reduction of `IsPeriodicSet S` to periodic gaps or two-sided unique determination on `orbitClosureGapSeq s`.
3. **Positive and negative witnesses**: nontrivial period-`2` binary shift, integer lattice `ℤ`, and single-defect counterexamples on `Bool` and `ℤ \ {0}` failing unique determination and periodicity.

**Main declarations**

- `MeasureTheory.orbitClosureSeq`, `MeasureTheory.mem_orbitClosureSeq_iff`, `MeasureTheory.exists_window_backwardDetermination`, `MeasureTheory.exists_period_of_twoSidedDetermination`, `MeasureTheory.exists_period_iff_twoSidedDetermination`.
- `MeasureTheory.isPeriodicSet_of_periodic_gap_enumeration`, `MeasureTheory.gapSeq`, `MeasureTheory.orbitClosureGapSeq`, `MeasureTheory.cumulEnumOfGapSeq`, `MeasureTheory.exists_uniform_bounds_of_mem_orbitClosureGapSeq`, `MeasureTheory.exists_shift_window_eq_of_mem_orbitClosureGapSeq`, `MeasureTheory.isPeriodicSet_of_twoSidedDetermination_orbitClosureGapSeq`.
- `MeasureTheory.twoSidedDetermination_alternating_bool`, `MeasureTheory.isPeriodicSet_range_intCast_via_gapSeq`, `MeasureTheory.not_twoSidedDetermination_singleDefect_bool`, `MeasureTheory.not_twoSidedDetermination_orbitClosureGapSeq_int_sdiff_zero`.

**Literature-linked results**

- *theorem, exact match* — Two-sided unique-determination periodicity criterion for finite-alphabet subshifts and reconstruction of periodic FLC sets from periodic gap sequences. (40 declarations; Morse & Hedlund 1938; Iosevich & Kolountzakis 2013)

**Sources**: [Lind & Marcus 1995](https://doi.org/10.1017/9781108899727), *An Introduction to Symbolic Dynamics and Coding*; [Baake & Grimm 2013](https://doi.org/10.1017/cbo9781139025256), *Aperiodic Order*; [Morse & Hedlund 1938](https://doi.org/10.2307/2371264), *Symbolic Dynamics*; [Iosevich & Kolountzakis 2013](https://doi.org/10.2140/apde.2013.6.819), *Periodicity of the spectrum in dimension one*


### Uniform Density and Translational Tilings

`PaperLib.Analysis.TranslationalTiling.UniformDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TranslationalTiling/UniformDensity.lean) · 83 public theorems · 16 definitions · 1,256 lines

Flags: 2 formalization caveats

Uniform asymptotic density for point sets in $\mathbb{R}^d$ (`EuclideanSpace ℝ (Fin d)`) and $\mathbb{R}$, positive and negative witnesses, functional translational tilings at level $w$, and the Kolountzakis–Lagarias density theorem relating tiling level to uniform density and $L^1$ norm.

**Main declarations**

- `MeasureTheory.closedCube`, `MeasureTheory.HasUniformDensity`, `MeasureTheory.IsUniformlyDistributed`, `MeasureTheory.uniformDensity`: closed cubes $[0, r]^d$ and uniform density in $\mathbb{R}^d$.
- `MeasureTheory.HasUniformDensityReal`, `MeasureTheory.IsUniformlyDistributedReal`, `MeasureTheory.uniformDensityReal`, `MeasureTheory.hasUniformDensity_image_finOne_iff`, `MeasureTheory.HasUniformDensityReal.exists_nonempty_Icc`: 1D uniform density and bounded gaps.
- `MeasureTheory.hasUniformDensity_range_zLatticeVec`, `MeasureTheory.hasUniformDensityReal_mul_int`, `MeasureTheory.not_isUniformlyDistributed_inv_natSucc_single`, `MeasureTheory.isUniformlyDiscrete_halfLattice`, `MeasureTheory.not_isUniformlyDistributed_halfLattice`: positive and negative witnesses.
- `MeasureTheory.TilesAtLevel`, `MeasureTheory.TilesAtLevelAE`, `MeasureTheory.TilesAtLevelReal`, `MeasureTheory.TilesAtLevelAEReal`, `MeasureTheory.hasUniformDensity_of_tilesAtLevelAE`, `MeasureTheory.integrable_of_tilesAtLevelAE_of_hasUniformDensity`: translational tiling and Kolountzakis–Lagarias theorem.

**Literature-linked results**

- *theorem, exact match* — Uniqueness, monotonicity, and affine scaling of uniform density and the Kolountzakis-Lagarias density identity relating tiling level, uniform density, and L¹ norm. (83 declarations; Kolountzakis & Lagarias 1996; Laczkovich 1992; Kolountzakis 2000)

**Sources**: [Baake & Grimm 2013](https://doi.org/10.1017/cbo9781139025256), *Aperiodic Order*; [Katznelson 2004](https://doi.org/10.1017/cbo9781139165372), *An Introduction to Harmonic Analysis*; [Kolountzakis & Lagarias 1996](https://doi.org/10.1215/s0012-7094-96-08227-7), *Structure of tilings of the line by a function*; [Laczkovich 1992](https://doi.org/10.1112/jlms/s2-46.1.39), *Uniformly Spread Discrete Sets in R d*; [Kolountzakis 2000](https://doi.org/10.1112/s0024609300007281), *Packing, Tiling, Orthogonality and Completeness*


