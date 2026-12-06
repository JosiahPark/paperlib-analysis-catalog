# Invariant Subspace

Area `PaperLib.Analysis.InvariantSubspace` of DeepMind's PaperLib: 8 modules, 344 public theorems, 43 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `HalmosThirdProblem` | 44 | Hyperinvariant Subspaces, One-Sided Essential Spectra, and Halmos's Third Problem |
| `Localizing` | 38 | Strongly Compact and Localizing Operator Algebras |
| `Lomonosov` | 7 | Lomonosov's Invariant Subspace Theorem |
| `NearInvariance` | 93 | Almost-Invariant Subspaces, Near Invariance, and $\mathcal{N}$-Stability |
| `ScottBrown` | 7 | Scott Brown's Theorem on Essential Norms and Commutative Operator Algebras |
| `Solomjak` | 47 | Solomjak's Sectorial Hyperinvariant Subspace Theorem |
| `Universal` | 97 | Universal Operators, the Invariant Subspace Problem, and Caradus–Pozzi Criteria |
| `WienerDoublyInvariant` | 11 | Wiener's Doubly Invariant Subspace Theorem |

### Hyperinvariant Subspaces, One-Sided Essential Spectra, and Halmos's Third Problem

`PaperLib.Analysis.InvariantSubspace.HalmosThirdProblem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/InvariantSubspace/HalmosThirdProblem.lean) · 44 public theorems · 9 definitions · 882 lines

Flags: states conjecture(s)

This module develops hyperinvariant subspaces of bounded linear operators, left and right Calkin essential spectra, rich invariant-subspace lattices, and P. R. Halmos's third problem on complex Hilbert spaces under standard Lean axioms.

**Main declarations**

- `PaperLib.ContinuousLinearMap.IsHyperinvariantSubspace`, `PaperLib.ContinuousLinearMap.IsProperNonzeroHyperinvariant`, `PaperLib.ContinuousLinearMap.HasNontrivialHyperinvariantSubspace`: closed subspaces invariant under the commutant of `T`, similarity and affine-shift symmetries, implication `HasNontrivialHyperinvariantSubspace.isIntransitive`, inverse invariance under `Ring.inverse`, and bicommutant zero-divisor criteria (`isProperNonzeroHyperinvariant_topologicalClosure_range_of_bicommutant`, `isProperNonzeroHyperinvariant_ker_of_bicommutant`).
- `PaperLib.ContinuousLinearMap.leftEssentialSpectrum`, `PaperLib.ContinuousLinearMap.rightEssentialSpectrum`, `PaperLib.ContinuousLinearMap.HasRichInvariantSubspaceLattice`, `PaperLib.ContinuousLinearMap.essentialSpectrum_eq_left_union_right`, `hasNontrivialHyperinvariantSubspace_of_essentialSpectrum_ne_spectrum`, `hasRichInvariantSubspaceLattice_of_leftEssentialSpectrum_ne_right`: one-sided Calkin essential spectra, union decomposition of `essentialSpectrum`, Fredholm spectral hyperinvariance when `σ_ess(T) ≠ σ(T)`, and infinite-dimensional Banach lattice embeddings into `Lat(T)` when `σ_le(T) ≠ σ_re(T)`.
- `PaperLib.ContinuousLinearMap.isIntransitive_blockOp_upper`, `PaperLib.ContinuousLinearMap.HalmosThirdProblem`, `PaperLib.ContinuousLinearMap.halmosThirdProblem_of_finiteDimensional`: upper-triangular block-operator intransitivity, Halmos's third problem on a complex inner product space, and its unconditional validity in finite dimensions.

**Literature-linked results**

- *conjecture, exact match* — Formalizes P. R. Halmos's third open problem asking whether the inverse of every invertible intransitive bounded linear operator on a complex Hilbert space is again intransitive. (1 declaration; Halmos 1970)
- *theorem, close match* — Proves commutant zero-divisor hyperinvariance, Fredholm spectral hyperinvariance, rich lattice embeddings, upper-triangular block intransitivity, and the finite-dimensional Halmos third problem. (44 declarations; Halmos 1970; Kim, Pearcy & Shields 1976)

**Sources**: [Radjavi & Rosenthal 1973](https://doi.org/10.1007/978-3-642-65574-6), *Invariant Subspaces*; [Halmos 1982](https://doi.org/10.1007/978-1-4684-9330-6), *A Hilbert Space Problem Book*; [Halmos 1970](https://doi.org/10.1090/s0002-9904-1970-12502-2), *Ten problems in Hilbert space*; [Kim, Pearcy & Shields 1976](https://doi.org/10.1307/mmj/1029001517), *Rank-one commutators and hyperinvariant subspaces*


### Strongly Compact and Localizing Operator Algebras

`PaperLib.Analysis.InvariantSubspace.Localizing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/InvariantSubspace/Localizing.lean) · 38 public theorems · 4 definitions · 1,437 lines

This module develops strongly compact operator algebras (Lomonosov, 1980), localizing operator algebras, adjoint subalgebras (`precomp`), weak-\* operator closedness, and the Lomonosov–Radjavi–Troitsky invariant subspace theorem (2006) via the Fan–Glicksberg fixed-point theorem in the weak-\* topology, under standard Lean axioms.

**Main declarations**

- `Subalgebra.IsStronglyCompact`, `Subalgebra.isStronglyCompact_iff_isCompact_closure_eval`: strong-operator precompactness of the closed unit ball of a subalgebra, and its characterization via relative compactness of unit-ball orbits.
- `Subalgebra.isStronglyCompact_centralizer_of_isCompactOperator_denseRange` and `Subalgebra.ne_zero_of_isStronglyCompact_centralizer`: the commutant of a compact operator with dense range on a Banach space is strongly compact, while the commutant of `0` on an infinite-dimensional normed space fails to be strongly compact.
- `Subalgebra.IsLocalizing` and `Subalgebra.IsLocalizing.of_exists_isCompactOperator`: localizing operator algebras, and the criterion that every subalgebra containing a nonzero compact operator is localizing.
- `Subalgebra.adjointPrecomp` and `Subalgebra.IsWStarOTClosed`: the adjoint subalgebra under `ContinuousLinearMap.precomp`, weak-\* operator closedness (`ContinuousLinearMapPointwiseWeakStar`), and weak-\* operator closedness of commutants of adjoints (`isWStarOTClosed_centralizer_precomp`).
- `Subalgebra.exists_pos_inter_smul_closedBall_image_nonempty_of_isTransitive_of_isLocalizing`: the scaling lemma for operators commuting with a transitive localizing algebra.
- `Subalgebra.exists_precomp_comp_apply_eq_self_of_isStronglyCompact`, `Subalgebra.exists_proper_nonzero_closed_invariant_precomp_of_isStronglyCompact`, and `Subalgebra.exists_proper_nonzero_closed_invariant_of_isStronglyCompact`: the Lomonosov–Radjavi–Troitsky fixed-point and invariant-subspace theorems (both on `StrongDual` and on `E` itself) for strongly compact algebras whose adjoint subalgebra is transitive, localizing, and weak-\* operator closed.
- `Subalgebra.witness_stronglyCompact_localizing_lp2`, `Subalgebra.witness_sharpness_lp2`, and `Subalgebra.witness_localizing_prod`: concrete positive and sharpness witnesses on `lp (fun _ : ℕ ↦ ℂ) 2` and `ℂ × ℂ`.

**Literature-linked results**

- *theorem, close match* — Proves the Lomonosov-Radjavi-Troitsky invariant subspace theorem for adjoints of localizing operator algebras via Fan-Glicksberg fixed points. (38 declarations; Lomonosov 1973; Lacruz & Rodriguez-Piazza 2014; Lindström & Schlüchtermann 2000)

**Sources**: [Radjavi & Rosenthal 1973](https://doi.org/10.1007/978-3-642-65574-6), *Invariant Subspaces*; [Conway 1985](https://doi.org/10.1007/978-1-4757-3828-5), *A Course in Functional Analysis*; [Lomonosov 1973](https://doi.org/10.1007/bf01080698), *Invariant subspaces for the family of operators which commute with a completely continuous operator*; [Lacruz & Rodriguez-Piazza 2014](https://doi.org/10.7900/jot.2013may10.1995), *Localizing algebras and invariant subspaces*; [Lindström & Schlüchtermann 2000](https://doi.org/10.4153/cmb-2000-013-8), *Lomonosov's Techniques and Burnside's Theorem*


### Lomonosov's Invariant Subspace Theorem

`PaperLib.Analysis.InvariantSubspace.Lomonosov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/InvariantSubspace/Lomonosov.lean) · 7 public theorems · 0 definitions · 413 lines

This module proves Lomonosov's Lemma for transitive operator algebras and Lomonosov's Invariant Subspace Theorem (1973) under standard Lean axioms, using Schauder's fixed-point theorem (`TauCeti.schauderFixedPoint_closedConvex_continuousOn`), transitive operator algebras (`Subalgebra.IsTransitive`), and finite-dimensionality of nonzero eigenspaces of compact operators (`FiniteDimensional.of_isCompactOperator_id`).

**Main declarations**

- `Subalgebra.IsTransitive.exists_mul_apply_eq_self_of_isCompactOperator`: **Lomonosov's Lemma**. If `𝒜` is a transitive unital algebra of continuous linear operators on a real or complex normed space `E` and `K` is a nonzero compact operator on `E`, then there exist `A ∈ 𝒜` and `x₀ ≠ 0` such that `A (K x₀) = x₀`.
- `ContinuousLinearMap.exists_proper_nonzero_closed_hyperinvariant_of_commute_isCompactOperator`: **Lomonosov's Invariant Subspace Theorem (hyperinvariant form)**. Every non-scalar continuous linear operator on a complex normed space commuting with a nonzero compact operator admits a proper nonzero closed hyperinvariant subspace.
- `ContinuousLinearMap.exists_proper_nonzero_closed_invariant_of_commute_isCompactOperator`: every non-scalar continuous linear operator on a complex normed space commuting with a nonzero compact operator admits a proper nonzero closed invariant subspace.
- `ContinuousLinearMap.exists_proper_nonzero_closed_invariant_of_isCompactOperator_pow`: every non-scalar continuous linear operator on a complex normed space having a nonzero compact power admits a proper nonzero closed invariant subspace.
- `ContinuousLinearMap.witness_lomonosov_nonScalar_prod`, `ContinuousLinearMap.witness_lomonosov_scalar_complex`, and `ContinuousLinearMap.witness_lomonosov_scalar_prod_no_hyperinvariant`: positive and sharpness witnesses on `ℂ × ℂ` and `ℂ`.

**Literature-linked results**

- *theorem, exact match* — Proves Lomonosov's transitive-algebra lemma and Lomonosov's 1973 hyperinvariant/invariant subspace theorem. (7 declarations; Lomonosov 1973; Michaels 1977)

**Sources**: [Radjavi & Rosenthal 1973](https://doi.org/10.1007/978-3-642-65574-6), *Invariant Subspaces*; [Conway 1985](https://doi.org/10.1007/978-1-4757-3828-5), *A Course in Functional Analysis*; [Lomonosov 1973](https://doi.org/10.1007/bf01080698), *Invariant subspaces for the family of operators which commute with a completely continuous operator*; [Michaels 1977](https://doi.org/10.1016/0001-8708(77)90089-5), *Hilden's simple proof of Lomonosov's invariant subspace theorem*


### Almost-Invariant Subspaces, Near Invariance, and $\mathcal{N}$-Stability

`PaperLib.Analysis.InvariantSubspace.NearInvariance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/InvariantSubspace/NearInvariance.lean) · 93 public theorems · 9 definitions · 1,449 lines

Develops almost-invariant subspaces, minimal invariance defects, the finite-rank commutator theorem, nearly invariant subspaces with respect to an ambient subspace $\mathcal{N}$, $\mathcal{N}$-stability, and Hardy-space backward-shift and conjugate-multiplier near invariance.

**Main declarations**

- `ContinuousLinearMap.IsAlmostInvariant`, `ContinuousLinearMap.IsAlmostInvariantWithDefect`, `ContinuousLinearMap.IsAlmostInvariant.exists_defect`, `ContinuousLinearMap.IsAlmostInvariantWithDefect.unique`
- `ContinuousLinearMap.exists_finiteDimensional_disjoint_ker_of_hasFiniteRange_commutator`, `ContinuousLinearMap.exists_almostInvariantWithDefect_le_of_hasFiniteRange_commutator`, `ContinuousLinearMap.exists_orthogonal_almostInvariant_of_hasFiniteRange_commutator`
- `ContinuousLinearMap.IsNearlyInvariantWrt`, `ContinuousLinearMap.IsNearlyInvariantWrtWithDefect`, `ContinuousLinearMap.isNearlyInvariantWrtWithDefect_of_isAlmostInvariantWithDefect`, `ContinuousLinearMap.isNearlyInvariantWrt_iff_starProjection`
- `ContinuousLinearMap.IsSubspaceStableIn`, `ContinuousLinearMap.isSubspaceStableIn_ker_commute`
- `ContinuousLinearMap.IsNearlyBackwardShiftInvariant`, `ContinuousLinearMap.IsNearlyBackwardShiftInvariantWithDefect`, `ContinuousLinearMap.IsNearlyMultiplierInvariant`, `ContinuousLinearMap.IsNearlyMultiplierInvariantWithDefect`, `ContinuousLinearMap.isNearlyBackwardShiftInvariant_iff_isNearlyMultiplierInvariant_conj_z`, `ContinuousLinearMap.isNearlyBackwardShiftInvariant_iff_isNearlyInvariantWrt`

**Literature-linked results**

- *theorem, close match* — Proves the finite-rank commutator almost-invariance theorem and Hardy-space backward-shift and multiplier near-invariance equivalences. (93 declarations; Popov & Tcaciuc 2013; Marcoux, Popov & Radjavi 2012; Hayashi 1990; Crofoot 1994)

**Sources**: [Radjavi & Rosenthal 1973](https://doi.org/10.1007/978-3-642-65574-6), *Invariant Subspaces*; [Halmos 1982](https://doi.org/10.1007/978-1-4684-9330-6), *A Hilbert Space Problem Book*; [Popov & Tcaciuc 2013](https://doi.org/10.1016/j.jfa.2013.04.002), *Every operator has almost-invariant subspaces*; [Marcoux, Popov & Radjavi 2012](https://doi.org/10.1016/j.jfa.2012.11.010), *On almost-invariant subspaces and approximate commutation*; [Hayashi 1990](https://doi.org/10.1090/s0002-9939-1990-1019277-0), *Classification of nearly invariant subspaces of the backward shift*; [Crofoot 1994](https://doi.org/10.2140/pjm.1994.166.225), *Multipliers between invariant subspaces of the backward shift*


### Scott Brown's Theorem on Essential Norms and Commutative Operator Algebras

`PaperLib.Analysis.InvariantSubspace.ScottBrown` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/InvariantSubspace/ScottBrown.lean) · 7 public theorems · 0 definitions · 800 lines

This module proves Scott Brown's essential-norm functional-representation theorem for commutative unital algebras of bounded linear operators on an infinite-dimensional complex Hilbert space `H` via Lomonosov's compact-perturbation fixed-point method (Tychonoff's fixed-point theorem in the weak topology on a norm ball together with finite-rank weak-to-norm continuity of compact operators), under standard Lean axioms.

**Main declarations**

- `ContinuousLinearMap.surjective_inclusionInDoubleDual_hilbert`: every Hilbert space over `ℝ` or `ℂ` is reflexive (`NormedSpace.inclusionInDoubleDual` is surjective via Fréchet–Riesz duality).
- `ContinuousLinearMap.continuous_comp_toWeakSpace_symm_of_finiteDimensional`: every bounded linear operator of finite-dimensional range is weakly-to-norm continuous.
- `IsCompactOperator.continuousOn_toWeakSpace_closedBall`: every compact operator from a normed space into an inner product space is weakly-to-norm continuous on every closed ball.
- `ContinuousLinearMap.exists_ne_zero_norm_inner_le_essentialNorm_of_commute`: **Scott Brown's theorem**. If `H` is an infinite-dimensional complex Hilbert space and `ℛ` is a commutative unital subalgebra of `H →L[ℂ] H`, then there exist nonzero vectors `x, y : H` such that `‖⟪y, R x⟫_ℂ‖ ≤ R.essentialNorm` for all `R ∈ ℛ`.
- `ContinuousLinearMap.witness_scottBrown_lp2`, `ContinuousLinearMap.witness_scottBrown_finiteDim_counterexample`, and `ContinuousLinearMap.witness_scottBrown_nonCommutative_counterexample`: positive witness on `lp (fun _ : ℕ ↦ ℂ) 2` and sharpness witnesses for infinite-dimensionality and commutativity.

**Literature-linked results**

- *theorem, close match* — Proves Scott Brown's essential-norm functional representation theorem for commutative Banach operator algebras via Lomonosov's fixed-point method. (7 declarations; Brown 1978; Brown 1987; Lomonosov 1973)

**Sources**: [Radjavi & Rosenthal 1973](https://doi.org/10.1007/978-3-642-65574-6), *Invariant Subspaces*; [Simon 2010](https://doi.org/10.1090/surv/120), *Trace Ideals and Their Applications*; [Brown 1978](https://doi.org/10.1007/bf01682842), *Some invariant subspaces for subnormal operators*; [Brown 1987](https://doi.org/10.2307/1971289), *Hyponormal Operators with Thick Spectra have Invariant Subspaces*; [Lomonosov 1973](https://doi.org/10.1007/bf01080698), *Invariant subspaces for the family of operators which commute with a completely continuous operator*


### Solomjak's Sectorial Hyperinvariant Subspace Theorem

`PaperLib.Analysis.InvariantSubspace.Solomjak` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/InvariantSubspace/Solomjak.lean) · 47 public theorems · 3 definitions · 1,281 lines

This module develops circular sectors and sectorial resolvent growth predicates, proves under standard Lean axioms the hyperinvariant subspace theorems and resolvent bounds for nilpotent and finite-dimensional quasinilpotent operators together with Hahn–Banach sharpness obstructions for scalar operators on arbitrary complex Banach spaces, proves Solomjak's (1983) sectorial hyperinvariant subspace theorem via sector resolvent calculus, and derives its singleton-spectrum and power-bounded corollaries.

**Main declarations**

- `Complex.openCircularSector`, `Complex.isOpen_openCircularSector`, `Complex.mem_openCircularSector_iff_exists_polar`, `Complex.nonempty_openCircularSector`: open circular sectors `{z : ℂ | z ≠ 0 ∧ ‖z‖ < R ∧ |(z / ζ₀).arg| < β}` around a direction `ζ₀ ∈ ℂ`, with openness, monotonicity, radial scaling, and polar parameterization.
- `ContinuousLinearMap.HasSectorExponentialResolventBound`, `ContinuousLinearMap.HasComplementSectorPolynomialResolventBound`: sectorial exponential resolvent growth of critical Phragmén–Lindelöf order `π / (2β)` and complementary polynomial resolvent growth of degree `N`, with polar and Cartesian characterizations and monotonicity lemmas.
- `ContinuousLinearMap.exists_proper_nonzero_closed_hyperinvariant_of_pow_eq_zero`, `ContinuousLinearMap.hasComplementSectorPolynomialResolventBound_of_pow_eq_zero`, `ContinuousLinearMap.hasSectorExponentialResolventBound_of_pow_eq_zero`, `ContinuousLinearMap.solomjak_nilpotent_prod_witness`: hyperinvariant subspaces and sectorial/complementary resolvent bounds for nilpotent operators under standard Lean axioms, plus a concrete non-vacuity witness on `ℂ × ℂ`.
- `ContinuousLinearMap.pow_finrank_eq_zero_of_spectrum_eq_singleton_zero` and (in `ContinuousLinearMap`) `exists_proper_nonzero_closed_hyperinvariant_of_finiteDimensional_quasinilpotent`: nilpotency (`T ^ finrank ℂ H = 0`) and existence of proper nonzero closed hyperinvariant subspaces for nonzero finite-dimensional quasinilpotent operators under standard Lean axioms.
- `ContinuousLinearMap.not_exists_proper_nonzero_hyperinvariant_smul_id`, `ContinuousLinearMap.solomjak_bounds_zero_and_not_exists_hyperinvariant`, `ContinuousLinearMap.solomjak_bounds_id_and_not_exists_hyperinvariant`: Hahn–Banach sharpness theorems under standard Lean axioms on every nontrivial complex Banach space certifying that `T ≠ 0` and `T ≠ id` cannot be omitted.
- `ContinuousLinearMap.solomjak_exists_hyperinvariantSubspace`, `ContinuousLinearMap.solomjak_exists_invariantSubspace`: **Solomjak's Sectorial Hyperinvariant Subspace Theorem** (Solomjak 1983, *J. Operator Theory* 9, 341–370, Theorem A; Atzmon 1980, *Acta Math.* 144, 27–63 for `β = π`).
- `ContinuousLinearMap.solomjak_exists_hyperinvariantSubspace_of_spectrum_eq_singleton`, `ContinuousLinearMap.hasComplementSectorPolynomialResolventBound_sub_id_of_pow_norm_bdd`, `ContinuousLinearMap.solomjak_exists_hyperinvariantSubspace_of_pow_norm_bdd`: singleton-spectrum shift corollary, quadratic complementary resolvent bound for power-bounded operators under standard Lean axioms, and power-bounded hyperinvariant subspace corollary for `σ(T) = {1}`.

**Literature-linked results**

- *theorem, close match* — Proves hyperinvariant subspace theorems for nilpotent operators and Solomjak's sectorial resolvent-growth hyperinvariant subspace theorem. (47 declarations; Atzmon 1980; Domar 1983; Wermer 1952; Aronszajn & Smith 1954)

**Sources**: [Radjavi & Rosenthal 1973](https://doi.org/10.1007/978-3-642-65574-6), *Invariant Subspaces*; [Putnam 1967](https://doi.org/10.1007/978-3-642-85938-0), *Commutation Properties of Hilbert Space Operators and Related Topics*; [Atzmon 1980](https://doi.org/10.1007/bf02392120), *Operators which are annihilated by analytic functions and invariant subspaces*; [Domar 1983](https://doi.org/10.1112/plms/s3-46.2.288), *Extensions of the Titchmarsh Convolution Theorem with Applications in the Theory of Invariant Subspaces*; [Wermer 1952](https://doi.org/10.1090/s0002-9939-1952-0048700-x), *On invariant subspaces of normal operators*; [Aronszajn & Smith 1954](https://doi.org/10.2307/1969637), *Invariant Subspaces of Completely Continuous Operators*


### Universal Operators, the Invariant Subspace Problem, and Caradus–Pozzi Criteria

`PaperLib.Analysis.InvariantSubspace.Universal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/InvariantSubspace/Universal.lean) · 97 public theorems · 15 definitions · 1,433 lines

Flags: states conjecture(s)

This module develops closed and minimal invariant subspaces, the open Hilbert-space invariant subspace problem (`HilbertSpaceISP`), Rota universal operators, Rota's infinite-multiplicity backward shift, and the Caradus and Pozzi universality criteria on separable infinite-dimensional complex Hilbert spaces:

1. **Separable Hilbert space classification** (`exists_hilbertBasis_nat`, `exists_linearIsometryEquiv_l2`, `exists_linearIsometryEquiv_of_separable`, `exists_linearIsometryEquiv_lp_nat`).
2. **Closed invariant subspaces, restrictions, cyclic subspaces, and minimality** (`IsClosedInvariantSubspace`, `IsProperNonzeroClosedInvariant`, `IsMinimalInvariantSubspace`, `restrictInvariant`, `closedCyclicSubspace`).
3. **The Hilbert-space invariant subspace problem** (`HilbertSpaceISP`, `hilbertSpaceISP_iff_forall_separable`, (under standard Lean axioms) `Prop` with conditional equivalences).
4. **Rota universal operators, inheritance, and obstructions** (`IsUniversal`, `hilbertSpaceISP_iff_minimal_finrank_one`, `not_hilbertSpaceISP_iff_exists_infinite_minimal`, `IsUniversal.of_restrictInvariant`, `IsUniversal.not_finiteDimensional_ker`, `IsUniversal.not_isCompactOperator`, `IsUniversal.not_isUpperSemiFredholm`).
5. **Rota's backward shift and Caradus–Pozzi criteria** (`rotaBackwardShift`, `rotaForwardShift`, `InCaradusClass`, `InCaradusPozziClass`, `InCaradusClass.isUniversal`, `InCaradusPozziClass.isUniversal`, `isUniversal_rotaBackwardShift`).

**Main declarations**

- `ContinuousLinearMap.exists_hilbertBasis_nat`, `ContinuousLinearMap.exists_linearIsometryEquiv_l2`, `ContinuousLinearMap.exists_linearIsometryEquiv_of_separable`, `ContinuousLinearMap.exists_linearIsometryEquiv_lp_nat`
- `ContinuousLinearMap.IsClosedInvariantSubspace`, `ContinuousLinearMap.IsProperNonzeroClosedInvariant`, `ContinuousLinearMap.IsMinimalInvariantSubspace`, `ContinuousLinearMap.restrictInvariant`, `ContinuousLinearMap.closedCyclicSubspace`
- `ContinuousLinearMap.HilbertSpaceISP`, `ContinuousLinearMap.hilbertSpaceISP_iff_forall_separable`
- `ContinuousLinearMap.IsUniversal`, `ContinuousLinearMap.hilbertSpaceISP_iff_minimal_finrank_one`, `ContinuousLinearMap.not_hilbertSpaceISP_iff_exists_infinite_minimal`, `ContinuousLinearMap.IsUniversal.of_restrictInvariant`
- `ContinuousLinearMap.rotaBackwardShift`, `ContinuousLinearMap.rotaForwardShift`, `ContinuousLinearMap.InCaradusClass`, `ContinuousLinearMap.InCaradusPozziClass`, `ContinuousLinearMap.InCaradusClass.isUniversal`, `ContinuousLinearMap.InCaradusPozziClass.isUniversal`

**Literature-linked results**

- *conjecture, exact match* — Formalizes the open Hilbert-space Invariant Subspace Problem asking whether every bounded linear operator on separable infinite-dimensional l^2 has a nontrivial proper closed invariant subspace. (1 declaration; Halmos 1970; Lomonosov 1973; Rota 1960)
- *theorem, close match* — Proves equivalence of the Invariant Subspace Problem across separable Hilbert spaces, obstruction theorems, and the Caradus and Pozzi universality criteria. (97 declarations; Rota 1960; Caradus 1969; Cowen & Gallardo-Gutiérrez 2016)

**Sources**: [Radjavi & Rosenthal 1973](https://doi.org/10.1007/978-3-642-65574-6), *Invariant Subspaces*; [Conway 1985](https://doi.org/10.1007/978-1-4757-3828-5), *A Course in Functional Analysis*; [Rota 1960](https://doi.org/10.1002/cpa.3160130309), *On models for linear operators*; [Caradus 1969](https://doi.org/10.1090/s0002-9939-1969-0250104-4), *Universal operators and invariant subspaces*; [Cowen & Gallardo-Gutiérrez 2016](https://doi.org/10.1515/conop-2016-0006), *An introduction to Rota's universal operators: properties, old and new examples and future issues*; [Halmos 1970](https://doi.org/10.1090/s0002-9904-1970-12502-2), *Ten problems in Hilbert space*; [Lomonosov 1973](https://doi.org/10.1007/bf01080698), *Invariant subspaces for the family of operators which commute with a completely continuous operator*


### Wiener's Doubly Invariant Subspace Theorem

`PaperLib.Analysis.InvariantSubspace.WienerDoublyInvariant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/InvariantSubspace/WienerDoublyInvariant.lean) · 11 public theorems · 3 definitions · 677 lines

This module develops basic theory for doubly invariant (reducing) subspaces of bounded linear operators on complex Hilbert spaces, range and uniqueness properties of indicator multiplication operators $M_{\mathbf{1}_\sigma}$ on $L^2_\mu$, Wiener's characterization of subspaces invariant under a dense $*$-subalgebra of $C(\alpha, \mathbb{C})$, and Wiener's doubly invariant subspace theorem for the bilateral shift $M_z$ on $L^2_\mu(\mathbb{T})$. All proofs use only the standard Lean axioms.

**Main declarations**

- `ContinuousLinearMap.IsDoublyInvariant`, `ContinuousLinearMap.isDoublyInvariant_def`, `ContinuousLinearMap.isDoublyInvariant_iff`, `ContinuousLinearMap.isDoublyInvariant_iff_image_eq_of_unitary`: doubly invariant subspaces and characterization for unitary operators.
- `MeasureTheory.range_multiplicationOperator_indicatorConstLp_eq`, `MeasureTheory.indicatorConstLp_ae_eq_of_range_eq`: range and $\mu$-a.e. support uniqueness of indicator multiplication operators on $L^2_\mu$.
- `MeasureTheory.doublyInvariant_of_starSubalgebra_dense`: Wiener representation of closed subspaces invariant under a uniformly dense $*$-subalgebra of $C(\alpha, \mathbb{C})$.
- `MeasureTheory.shiftCircleOp`, `MeasureTheory.shiftCircleOp_def`, `MeasureTheory.adjoint_shiftCircleOp`, `MeasureTheory.isDoublyInvariant_shiftCircleOp_iff`, `MeasureTheory.wiener_doublyInvariant_circle`, `MeasureTheory.wiener_doublyInvariant_circle_doublyInvariant`: bilateral shift on $L^2_\mu(\mathbb{T})$ and Wiener's doubly invariant subspace theorem on the unit circle.

**Literature-linked results**

- *theorem, close match* — Proves Wiener's characterization of doubly invariant subspaces under multiplication operators and the bilateral shift on the unit circle. (11 declarations; Srinivasan 1964; Wermer 1952)

**Sources**: [Radjavi & Rosenthal 1973](https://doi.org/10.1007/978-3-642-65574-6), *Invariant Subspaces*; [Halmos 1982](https://doi.org/10.1007/978-1-4684-9330-6), *A Hilbert Space Problem Book*; [Srinivasan 1964](https://doi.org/10.2140/pjm.1964.14.701), *Doubly invariant subspaces*; [Wermer 1952](https://doi.org/10.1090/s0002-9939-1952-0048700-x), *On invariant subspaces of normal operators*


