# Banach Lattice

Area `PaperLib.Analysis.BanachLattice` of DeepMind's PaperLib: 26 modules, 1,300 public theorems, 196 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Complex/Basic` | 37 | Complex Banach Lattices, Real Parts, and Positive Decompositions |
| `Complex/Lp` | 12 | Complex Banach Lattice Structure on `Lᵖ(μ; ℂ)` and `ℓᵖ(ι; ℂ)` |
| `Complex/PrincipalIdeal` | 31 | Principal Order Ideals in Complex Banach Lattices |
| `KakutaniDuality` | 42 | Kakutani AM–AL Banach Lattice Duality and Meyer–Nieberg Order Continuity |
| `LatticeNormedSpace/KrengelOperator` | 36 | Coordinatewise Banach-Lattice Structure on `ℓᵖ` and Krengel's Compact Operator |
| `LatticeNormedSpace/UnboundedOrder` | 61 | Dedekind Completeness Bridges, Regular Riesz Sublattices, and Unbounded Order Convergence |
| `LocallySolid/Basic` | 68 | Locally Solid Vector Lattices, Solid Seminorms, and Convergence Properties |
| `LocallySolid/Completion` | 36 | Topological Completions of Locally Solid Vector Lattices and Kawai's Theorem |
| `LocallySolid/LatticeNormed` | 117 | Lattice-Normed Spaces and Lattice-Normed Vector Lattices |
| `LocallySolid/LebesgueTopology` | 43 | Locally Solid Vector Lattices, Lebesgue Topologies, and Unbounded Convergence |
| `LocallySolid/Metrizable` | 18 | Metrizable Locally Solid Vector Lattices and Upper Elements |
| `LocallySolid/RieszPseudonorm` | 96 | Riesz Pseudonorms, Aliprantis–Burkinshaw Generation, and Unbounded Topologies |
| `LocallySolid/Sublattice` | 67 | Vector Sublattices, Regular Sublattices, and Order Density |
| `Operators/BurkinshawDodds` | 12 | Burkinshaw–Dodds Duality, Dual Truncation Projections, and Lwc Witnesses |
| `Operators/GrothendieckSpace` | 12 | Grothendieck Banach Spaces and the Grothendieck Property of $\ell^\infty$ |
| `Operators/LimitedSets` | 62 | Limited Sets, Bi-Limited Sets, and the Bourgain–Diestel Property |
| `Operators/Lwc` | 42 | L-Weakly Compact Sets and Order-Continuous Ideals in Real Banach Lattices |
| `Operators/PhillipsLemma` | 11 | Phillips' Lemma and Sequence Banach Lattices |
| `Operators/RegularOperators` | 122 | Regular Operators, Operator Modulus, and the Regular-Norm Banach Lattice |
| `RieszSpace/Basic` | 112 | Order-Complete Riesz Spaces, Order Ideals, and Unit Components |
| `RieszSpace/ConditionalExpectation` | 20 | Conditional Expectations and Filtrations on Dedekind-Complete Riesz Spaces |
| `RieszSpace/ConditionalExpectationCalculus` | 6 | Functional Calculus and Algebraic Closure of Conditional Expectation Range |
| `RieszSpace/ExtendedContinuous` | 120 | Extended Continuous Functions `C^∞(K)` on Extremally Disconnected Spaces |
| `RieszSpace/ExtendedContinuousCalculus` | 38 | $f$-Algebra Functional Calculus and Lateral Completeness on `ExtendedContinuous K` |
| `RieszSpace/NaturalDomain` | 56 | Natural Domain and Unique Extension of a Conditional Expectation |
| `RieszSpace/UniversalCompletion` | 23 | Canonical Universal Completion and Order-Ideal Embedding for Dedekind-Complete Riesz Spaces |

### Complex Banach Lattices, Real Parts, and Positive Decompositions

`PaperLib.Analysis.BanachLattice.Complex.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachLattice/Complex/Basic.lean) · 37 public theorems · 2 definitions · 536 lines

This module defines the `PaperLib.OrderedComplexBanachLattice` typeclass for complex normed spaces equipped with a translation-invariant, real-cone-invariant, order-closed partial order, a lattice modulus `latticeModulus`, and continuous `ℝ`-linear real- and imaginary-part projections `rePart` and `imPart` (following Schaefer, *Banach Lattices and Positive Operators*, Ch. II §11, and Meyer-Nieberg, *Banach Lattices*, §2.2), together with its core calculus, $1$-Lipschitz continuity, four-part norm-controlled positive decomposition, and canonical `ℂ` instance.

**Main declarations**

- `PaperLib.OrderedComplexBanachLattice`: typeclass equipping an ordered complex normed space with `latticeModulus`, `rePart`, and `imPart`.
- `PaperLib.OrderedComplexBanachLattice.realPart`, `PaperLib.OrderedComplexBanachLattice.realPart_def`, `PaperLib.OrderedComplexBanachLattice.mem_realPart_iff`, `PaperLib.OrderedComplexBanachLattice.realPart_eq_coneSpanSubmodule`, `PaperLib.OrderedComplexBanachLattice.rePart_eq_self_iff`, `PaperLib.OrderedComplexBanachLattice.isClosed_realPart`, `PaperLib.OrderedComplexBanachLattice.instCompleteSpaceRealPart`: identification of `ker imPart` with `coneSpanSubmodule E`, closedness, and completeness when `[CompleteSpace E]`.
- `PaperLib.OrderedComplexBanachLattice.rePart_I_smul`, `PaperLib.OrderedComplexBanachLattice.imPart_I_smul`, `PaperLib.OrderedComplexBanachLattice.rePart_smul_complex`, `PaperLib.OrderedComplexBanachLattice.imPart_smul_complex`, `PaperLib.OrderedComplexBanachLattice.imPart_le_latticeModulus`, `PaperLib.OrderedComplexBanachLattice.latticeModulus_zero`, `PaperLib.OrderedComplexBanachLattice.latticeModulus_neg`, `PaperLib.OrderedComplexBanachLattice.latticeModulus_of_nonneg`, `PaperLib.OrderedComplexBanachLattice.latticeModulus_latticeModulus`, `PaperLib.OrderedComplexBanachLattice.latticeModulus_eq_zero_iff`, `PaperLib.OrderedComplexBanachLattice.latticeModulus_le_iff_of_mem_realPart`, `PaperLib.OrderedComplexBanachLattice.norm_le_norm_of_latticeModulus_le`, `PaperLib.OrderedComplexBanachLattice.latticeModulus_rePart_le`, `PaperLib.OrderedComplexBanachLattice.latticeModulus_imPart_le`: algebraic, order, and norm calculus.
- `PaperLib.OrderedComplexBanachLattice.lipschitzWith_latticeModulus`, `PaperLib.OrderedComplexBanachLattice.continuous_latticeModulus`, `PaperLib.OrderedComplexBanachLattice.exists_four_nonneg_decomp`: $1$-Lipschitz continuity of `latticeModulus` and four-part norm-controlled positive decomposition.
- `PaperLib.OrderedComplexBanachLattice.instComplex`, `PaperLib.OrderedComplexBanachLattice.complex_latticeModulus`, `PaperLib.OrderedComplexBanachLattice.complex_rePart`, `PaperLib.OrderedComplexBanachLattice.complex_imPart`, `PaperLib.OrderedComplexBanachLattice.exists_latticeModulus_ne_zero`, `PaperLib.OrderedComplexBanachLattice.complex_I_notMem_realPart`, `PaperLib.OrderedComplexBanachLattice.complex_latticeModulus_I`, `PaperLib.OrderedComplexBanachLattice.complex_not_zero_le_I`: canonical `ℂ` instance and separation witnesses.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for complex Banach lattices, real parts, positive decompositions, and lattice moduli. (37 declarations; Aliprantis & Burkinshaw 2006; Lindenstrauss & Tzafriri 1979)

**Sources**: [Meyer-Nieberg 1991](https://doi.org/10.1007/978-3-642-76724-1), *Banach Lattices*; [Schaefer 1974](https://doi.org/10.1007/978-3-642-65970-6), *Banach Lattices and Positive Operators*; [Aliprantis & Burkinshaw 2006](https://doi.org/10.1007/978-1-4020-5008-4), *Positive Operators*; [Lindenstrauss & Tzafriri 1979](https://doi.org/10.1007/978-3-662-35347-9), *Classical Banach Spaces II*


### Complex Banach Lattice Structure on `Lᵖ(μ; ℂ)` and `ℓᵖ(ι; ℂ)`

`PaperLib.Analysis.BanachLattice.Complex.Lp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachLattice/Complex/Lp.lean) · 12 public theorems · 7 definitions · 599 lines

This module constructs canonical `OrderedComplexBanachLattice` instances on Mathlib's Lebesgue spaces `MeasureTheory.Lp ℂ p μ` (`[Fact (1 ≤ p)]`, under `ComplexOrder`) and sequence spaces `lp (fun _ : ι ↦ ℂ) p` (`[Fact (1 ≤ p)]`, under `ComplexOrder`), building on the coordinatewise ordered structure on `lp E p` from `PaperLib.Analysis.Normed.BanachLattice.LpOrder`. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.MeasureTheory.Lp.lpRePartCLM`, `PaperLib.MeasureTheory.Lp.lpImPartCLM`, `PaperLib.MeasureTheory.Lp.lpModulus`: pointwise real-part, imaginary-part, and lattice-modulus operators on `MeasureTheory.Lp ℂ p μ`.
- `PaperLib.MeasureTheory.Lp.instPosSMulMonoRealComplex`, `PaperLib.MeasureTheory.Lp.instOrderedComplexBanachLattice`: nonnegative real scalar monotonicity and canonical `OrderedComplexBanachLattice` structure on `MeasureTheory.Lp ℂ p μ` (`1 ≤ p`).
- `PaperLib.OrderedComplexBanachLattice.lpRealPartLinearIsometryEquiv`: canonical isometric `ℝ`-linear equivalence `MeasureTheory.Lp ℝ p μ ≃ₗᵢ[ℝ] realPart (MeasureTheory.Lp ℂ p μ)`.
- `PaperLib.lp.instOrderClosedTopology`, `PaperLib.lp.instPosSMulMonoRealComplexSeq`, `PaperLib.lp.instOrderedComplexBanachLattice`: coordinatewise `OrderClosedTopology` on `lp E p` and canonical `OrderedComplexBanachLattice` structure on `lp (fun _ : ι ↦ ℂ) p` (`1 ≤ p`), together with `PaperLib.lp.lpSeqRePartCLM`, `PaperLib.lp.lpSeqImPartCLM`, and `PaperLib.lp.lpSeqModulus`.

**Main results**

- `PaperLib.MeasureTheory.Lp.lipschitzWith_complexNormOfReal`: `1`-Lipschitz continuity of `z ↦ (‖z‖ : ℂ)`.
- `PaperLib.MeasureTheory.Lp.coeFn_latticeModulus`, `PaperLib.MeasureTheory.Lp.coeFn_rePart`, `PaperLib.MeasureTheory.Lp.coeFn_imPart`: `@[simp]` almost-everywhere characterizations on `MeasureTheory.Lp ℂ p μ`, together with `PaperLib.MeasureTheory.Lp.nonneg_iff_ae`.
- `PaperLib.OrderedComplexBanachLattice.lpRealPartLinearIsometryEquiv_apply`, `PaperLib.OrderedComplexBanachLattice.lpRealPartLinearIsometryEquiv_symm_apply`: forward and inverse evaluation formulas for the real-part isometry.
- `PaperLib.lp.memℓp_rePart`, `PaperLib.lp.memℓp_imPart`, `PaperLib.lp.latticeModulus_apply`, `PaperLib.lp.rePart_apply`, `PaperLib.lp.imPart_apply`: `Memℓp` closure and `@[simp]` coordinatewise evaluation formulas on `lp (fun _ : ι ↦ ℂ) p`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for canonical complex Banach lattice structures on Lebesgue L^p and sequence l^p spaces. (12 declarations; Bogachev 2007; Hytönen, van Neerven, Veraar & Weis 2016)

**Sources**: [Meyer-Nieberg 1991](https://doi.org/10.1007/978-3-642-76724-1), *Banach Lattices*; [Lindenstrauss & Tzafriri 1979](https://doi.org/10.1007/978-3-662-35347-9), *Classical Banach Spaces II*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Hytönen, van Neerven, Veraar & Weis 2016](https://doi.org/10.1007/978-3-319-48520-1), *Analysis in Banach Spaces*


### Principal Order Ideals in Complex Banach Lattices

`PaperLib.Analysis.BanachLattice.Complex.PrincipalIdeal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachLattice/Complex/PrincipalIdeal.lean) · 31 public theorems · 5 definitions · 516 lines

This module develops the theory of principal order ideals `principalIdeal g` in an `OrderedComplexBanachLattice E` under standard Lean axioms, together with the gauge-normed Banach space `PrincipalIdeal g` (distinct from the ambient subspace norm to prevent typeclass diamonds), its continuous inclusion `inclCLM g`, and the Closed Graph lifting theorem for bounded real-linear operators taking values in `principalIdeal g`.

**Main definitions**

- `PaperLib.OrderedComplexBanachLattice.principalIdeal`: the `ℂ`-submodule of elements dominated in lattice modulus by a nonnegative real multiple of `latticeModulus g`.
- `PaperLib.OrderedComplexBanachLattice.PrincipalIdeal`: standalone structure equipping `principalIdeal g` with its gauge norm `PaperLib.OrderedComplexBanachLattice.PrincipalIdeal.instNorm` and gauge constraint set `PaperLib.OrderedComplexBanachLattice.PrincipalIdeal.gaugeSet`.
- `PaperLib.OrderedComplexBanachLattice.PrincipalIdeal.inclCLM`: the canonical continuous `ℂ`-linear inclusion `PrincipalIdeal g →L[ℂ] E`.
- `PaperLib.OrderedComplexBanachLattice.PrincipalIdeal.liftPrincipalIdealCLM`: Closed Graph lift `Y →L[ℝ] PrincipalIdeal g` of a continuous `ℝ`-linear map `J : Y →L[ℝ] E` taking values in `principalIdeal g`.

**Main results**

- `PaperLib.OrderedComplexBanachLattice.PrincipalIdeal.latticeModulus_val_le_norm_smul`, `PaperLib.OrderedComplexBanachLattice.PrincipalIdeal.norm_le_iff`, `PaperLib.OrderedComplexBanachLattice.PrincipalIdeal.norm_le_iff_of_nonneg`: gauge infimum attainment and characterization of norm bounds.
- `PaperLib.OrderedComplexBanachLattice.PrincipalIdeal.instNormedAddCommGroup`, `PaperLib.OrderedComplexBanachLattice.PrincipalIdeal.instNormedSpace`, `PaperLib.OrderedComplexBanachLattice.PrincipalIdeal.instCompleteSpace`: complex Banach space structure on `PrincipalIdeal g` when `[CompleteSpace E]`.
- `PaperLib.OrderedComplexBanachLattice.PrincipalIdeal.norm_val_le`, `PaperLib.OrderedComplexBanachLattice.PrincipalIdeal.inclCLM_injective`, `PaperLib.OrderedComplexBanachLattice.PrincipalIdeal.norm_inclCLM_le`: injectivity and operator-norm bound `‖inclCLM g‖ ≤ ‖g‖`.
- `PaperLib.OrderedComplexBanachLattice`: `exists_latticeModulus_le_mul_norm_smul_of_mem_principalIdeal` gives a quantitative lattice-modulus bound via Closed Graph lifting.

**Sources**: [Schaefer 1974](https://doi.org/10.1007/978-3-642-65970-6), *Banach Lattices and Positive Operators*; [Meyer-Nieberg 1991](https://doi.org/10.1007/978-3-642-76724-1), *Banach Lattices*


### Kakutani AM–AL Banach Lattice Duality and Meyer–Nieberg Order Continuity

`PaperLib.Analysis.BanachLattice.KakutaniDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachLattice/KakutaniDuality.lean) · 42 public theorems · 7 definitions · 1,362 lines

This module develops the unified theory of abstract `M`-spaces (`IsAMBanachLattice`), abstract `L`-spaces (`IsALBanachLattice`), bidirectional Kakutani Banach-lattice duality on `OrderedDual E`, Kantorovich–Banach (`KB`) order continuity of `AL`-spaces, and Meyer–Nieberg's disjoint order-bounded criterion for order-continuous norms, entirely under standard Lean axioms.

**Main declarations**

- `PaperLib.Analysis.BanachLattice.IsAMBanachLattice`, `PaperLib.Analysis.BanachLattice.IsALBanachLattice`: bundled Banach-lattice `AM` and `AL` predicates with full API (`_def`, `_iff`, projections, finite joins/sums/differences, transport across order-preserving linear isometry equivalences, positive witnesses on `ℝ`, `Fin n → ℝ`, `C(K, ℝ)`, and `PiLp 1`, and negative two-dimensional separations).
- `PaperLib.Analysis.BanachLattice.isAMBanachLattice_iff_dual_isAL`, `PaperLib.Analysis.BanachLattice.isALBanachLattice_iff_dual_isAM_with_strongOrderUnit`, `PaperLib.Analysis.BanachLattice.amDual_isAL_and_alDual_isAM`: bidirectional Kakutani `AM`–`AL` duality characterizing `AM`- and `AL`-Banach lattices via their ordered dual `OrderedDual E`, including the canonical unit-norm strong order unit on the dual of an `AL`-space.
- `PaperLib.Analysis.BanachLattice.IsALBanachLattice.isKantorovichBanach`, `PaperLib.Analysis.BanachLattice.IsALBanachLattice.isOrderContinuousNorm`: every `AL`-Banach lattice is a `KB`-space and therefore has order-continuous norm.
- `PaperLib.Analysis.BanachLattice.orderContinuousNorm_iff_disjointOrderBddZero`: Meyer–Nieberg's characterization of order-continuous norms via norm-nullness of pairwise disjoint order-bounded nonnegative sequences, together with positive witnesses (`ℝ`, `PiLp 1`) and the explicit disjoint-indicator counterexample on `ℕ →ᵇ ℝ`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for Kakutani AM–AL Banach lattice duality and Meyer–Nieberg order continuity on ordered duals. (42 declarations; Kakutani 1941; Kakutani 1941; Davies 1968; Aliprantis & Burkinshaw 2006)

**Sources**: [Meyer-Nieberg 1991](https://doi.org/10.1007/978-3-642-76724-1), *Banach Lattices*; [Schaefer 1974](https://doi.org/10.1007/978-3-642-65970-6), *Banach Lattices and Positive Operators*; [Kakutani 1941](https://doi.org/10.2307/1968778), *Concrete Representation of Abstract (M)-Spaces (A characterization of the Space of Continuous Functions)*; [Kakutani 1941](https://doi.org/10.2307/1968915), *Concrete Representation of Abstract (L)-Spaces and the Mean Ergodic Theorem*; [Davies 1968](https://doi.org/10.1090/s0002-9947-1968-0222604-8), *The Structure and Ideal Theory of the Predual of a Banach Lattice*; [Aliprantis & Burkinshaw 2006](https://doi.org/10.1007/978-1-4020-5008-4), *Positive Operators*


### Coordinatewise Banach-Lattice Structure on `ℓᵖ` and Krengel's Compact Operator

`PaperLib.Analysis.BanachLattice.LatticeNormedSpace.KrengelOperator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachLattice/LatticeNormedSpace/KrengelOperator.lean) · 36 public theorems · 11 definitions · 945 lines

This module equips Mathlib's real sequence spaces `lp (fun _ : ι ↦ ℝ) p` with their canonical coordinatewise Dedekind-complete Riesz-space and Banach-lattice structures, proves order continuity of the `ℓᵖ` norm for finite exponents `1 ≤ p < ∞`, and constructs U. Krengel's classical example of a norm-compact continuous linear endomorphism on the separable Dedekind-complete order-continuous Banach lattice `PaperLib.KrengelSpace = ℓ²(Σ n : ℕ, (Fin (2 * n) → Bool), ℝ)` that is not order-bounded and admits no modulus operator.

**Main definitions**

- `PaperLib.lp.instRealPartialOrder`, `PaperLib.lp.instRealLattice`, `PaperLib.lp.instRealIsOrderedAddMonoid`, `PaperLib.lp.instRealPosSMulMono`, `PaperLib.lp.instRealIsArchimedeanLatticeGroup`, `PaperLib.lp.instRealHasSolidNorm`: coordinatewise Riesz-space and Banach-lattice instances on `lp (fun _ : ι ↦ ℝ) p`.
- `PaperLib.KrengelIndex`, `PaperLib.KrengelSpace`: dyadic block index type and `ℓ²` Banach lattice for Krengel's construction.
- `PaperLib.walshSign`: the Walsh–Hadamard sign kernel `(-1)^{⟨u, v⟩}` on `Fin m → Bool`.
- `PaperLib.krengelOperator`, `PaperLib.krengelTrunc`: Krengel's block-Hadamard operator on `PaperLib.KrengelSpace` and its finite-block truncations.

**Main results**

- `PaperLib.Memℓp.abs`, `PaperLib.Memℓp.sup`, `PaperLib.Memℓp.inf`: closure of `Memℓp · p` under coordinatewise absolute values, joins, and meets for all `p : ℝ≥0∞`.
- `PaperLib.lp.exists_isLUB_of_nonempty_bddAbove`, `PaperLib.lp.exists_isGLB_of_nonempty_bddBelow`: Dedekind completeness of `lp (fun _ : ι ↦ ℝ) p` for all `p : ℝ≥0∞`.
- `PaperLib.lp.hasOrderContinuousNorm`, `PaperLib.lp.isKBSpace`, `PaperLib.lp.isMonotonicallyComplete`: order-continuous norm, KB-space, and monotone completeness on `lp (fun _ : ι ↦ ℝ) p` for `1 ≤ p < ∞`.
- `PaperLib.sum_walshSign_mul_walshSign`, `PaperLib.sum_sq_sum_walshSign_mul`, `PaperLib.sum_sq_sum_walshSign_mul_two_mul`: Walsh–Hadamard orthogonality and Parseval identity.
- `PaperLib.norm_krengelOperator`, `PaperLib.isCompactOperator_krengelOperator`, `PaperLib.not_isOrderBounded_krengelOperator`, `PaperLib.not_isRegular_krengelOperator`, `PaperLib.not_exists_modulus_krengelOperator`: Krengel's operator has operator norm `1`, is norm-compact, yet is neither order-bounded nor regular and admits no modulus.

**Literature-linked results**

- *theorem, close match* — Order continuity of finite-p norms, compactness of Krengel's operator, and non-compactness of its lattice modulus. (36 declarations; Krengel 1966; Schaefer 1974)

**Sources**: [Aliprantis & Burkinshaw 2006](https://doi.org/10.1007/978-1-4020-5008-4), *Positive Operators*; [Zaanen 1997](https://doi.org/10.1007/978-3-642-60637-3), *Introduction to Operator Theory in Riesz Spaces*; [Schaefer 1974](https://doi.org/10.1007/978-3-642-65970-6), *Banach Lattices and Positive Operators*; [Meyer-Nieberg 1991](https://doi.org/10.1007/978-3-642-76724-1), *Banach Lattices*; [Krengel 1966](https://doi.org/10.1090/s0002-9904-1966-11452-0), *Remark on the modulus of compact operators*


### Dedekind Completeness Bridges, Regular Riesz Sublattices, and Unbounded Order Convergence

`PaperLib.Analysis.BanachLattice.LatticeNormedSpace.UnboundedOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachLattice/LatticeNormedSpace/UnboundedOrder.lean) · 61 public theorems · 6 definitions · 902 lines

Reusable Riesz-space completeness bridges, regular vector sublattices, unbounded order (`uo`-) convergence, and relatively uniform (`ru`-) convergence built on `PaperLib.Algebra.VectorLattice.OrderConvergence`, `PaperLib.Algebra.VectorLattice.OrderCauchy`, and `PaperLib.Algebra.VectorLattice.OrthogonallyAdditive`:

1. **Dedekind completeness and Dedekind $\sigma$-completeness bridges**: building on `PaperLib.VectorLattice.IsDedekindComplete` and `PaperLib.VectorLattice.IsDedekindSigmaComplete` from `PaperLib.Algebra.VectorLattice.OrderCauchy`, we provide the sequential characterization `PaperLib.VectorLattice.isDedekindSigmaComplete_iff_forall_nat`, dual greatest-lower-bound lemmas in ordered abelian groups (`PaperLib.VectorLattice.exists_isGLB_of_isDedekindComplete`, `PaperLib.VectorLattice.exists_isGLB_countable_of_isDedekindSigmaComplete`), Abramovich–Sirotkin strong order convergence equivalence (`PaperLib.VectorLattice.orderTendsto_iff_strongOrderTendsto_of_isDedekindComplete`), bridge from `ConditionallyCompleteLattice` (`PaperLib.VectorLattice.IsDedekindComplete.of_conditionallyCompleteLattice`), and the function space instance `PaperLib.VectorLattice.instIsDedekindCompletePi` on `X → E` (including `X → ℝ`).
2. **Riesz sublattices and regular vector sublattices**: bundled sublattices `PaperLib.VectorLattice.RieszSublattice` extending `Submodule ℝ E` (with `RieszSublattice.mkOfSup` and `RieszSublattice.ofIsOrderIdeal`), canonical vector-lattice and Archimedean instances on `↥L`, regularity (`PaperLib.VectorLattice.IsRegularSublattice`), lifting of suprema, infima, decreasing nets, and order convergence, the Azouzi / Gao–Troitsky–Xanthos sequential lifting theorem (`PaperLib.VectorLattice.IsRegularSublattice.orderTendsto_nat_iff_coe`), regularity of order ideals, and a non-regular sublattice witness in `(ℕ → ℝ) × ℝ`.
3. **Unbounded order (`UoTendsto`) and relatively uniform (`RuTendsto`) convergence**: definitions, uniqueness of limits, algebraic closure, equivalence of `UoTendsto` and `OrderTendsto` on eventually order-bounded nets and order-bounded sets, the Gao–Troitsky–Xanthos pointwise characterization on `X → ℝ` (`PaperLib.VectorLattice.uoTendsto_pi_real_iff`, `PaperLib.VectorLattice.exists_uoTendsto_pi_real_iff`), Archimedean implication `PaperLib.VectorLattice.RuTendsto.orderTendsto`, and non-Archimedean sharpness on `ℝ ×ₗ ℝ` (`PaperLib.VectorLattice.exists_ruTendsto_and_not_orderTendsto_realLexProd`).

**Main declarations**

- `PaperLib.VectorLattice.isDedekindSigmaComplete_iff_forall_nat`, `PaperLib.VectorLattice.exists_isGLB_of_isDedekindComplete`, `PaperLib.VectorLattice.exists_isGLB_countable_of_isDedekindSigmaComplete`, `PaperLib.VectorLattice.IsDedekindComplete.of_conditionallyCompleteLattice`, `PaperLib.VectorLattice.instIsDedekindCompletePi`, `PaperLib.VectorLattice.orderTendsto_iff_strongOrderTendsto_of_isDedekindComplete`
- `PaperLib.VectorLattice.RieszSublattice`, `PaperLib.VectorLattice.RieszSublattice.mkOfSup`, `PaperLib.VectorLattice.RieszSublattice.ofIsOrderIdeal`, `PaperLib.VectorLattice.IsRegularSublattice`, `PaperLib.VectorLattice.isRegularSublattice_iff_isGLB_zero`, `PaperLib.VectorLattice.IsRegularSublattice.isLUB_image_coe_of_nontrivial`, `PaperLib.VectorLattice.IsRegularSublattice.isGLB_image_coe`, `PaperLib.VectorLattice.IsRegularSublattice.tendstoDown_coe_iff`, `PaperLib.VectorLattice.IsRegularSublattice.orderTendsto_coe`, `PaperLib.VectorLattice.IsRegularSublattice.orderTendsto_nat_iff_coe`
- `PaperLib.VectorLattice.UoTendsto`, `PaperLib.VectorLattice.OrderTendsto.uoTendsto`, `PaperLib.VectorLattice.UoTendsto.unique`, `PaperLib.VectorLattice.uoTendsto_iff_orderTendsto_of_eventually_bdd`, `PaperLib.VectorLattice.uoTendsto_iff_orderTendsto_of_isOrderBoundedSet`, `PaperLib.VectorLattice.uoTendsto_pi_real_iff`, `PaperLib.VectorLattice.exists_uoTendsto_pi_real_iff`
- `PaperLib.VectorLattice.RuTendsto`, `PaperLib.VectorLattice.RuTendsto.orderTendsto`, `PaperLib.VectorLattice.exists_ruTendsto_and_not_orderTendsto_realLexProd`

**Literature-linked results**

- *theorem, close match* — Characterization of order completeness, regular sublattice closure under order limits, and uo/ru-convergence calculus. (61 declarations; Gao, Troitsky & Xanthos 2017; Gao & Xanthos 2014; Wickstead 1977)

**Sources**: [Aliprantis & Burkinshaw 2006](https://doi.org/10.1007/978-1-4020-5008-4), *Positive Operators*; [Zaanen 1997](https://doi.org/10.1007/978-3-642-60637-3), *Introduction to Operator Theory in Riesz Spaces*; [Gao, Troitsky & Xanthos 2017](https://doi.org/10.1007/s11856-017-1530-y), *Uo-convergence and its applications to Cesàro means in Banach lattices*; [Wickstead 1977](https://doi.org/10.1017/s1446788700020346), *Weak and unbounded order convergence in Banach lattices*; [Gao & Xanthos 2014](https://doi.org/10.1016/j.jmaa.2014.01.078), *Unbounded order convergence and application to martingales without probability*


### Locally Solid Vector Lattices, Solid Seminorms, and Convergence Properties

`PaperLib.Analysis.BanachLattice.LocallySolid.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachLattice/LocallySolid/Basic.lean) · 68 public theorems · 10 definitions · 1,082 lines

Foundational theory of locally solid vector lattices (locally solid Riesz spaces) on top of `PaperLib.Analysis.BanachLattice.LocallySolid.Sublattice` and Mathlib's `LatticeOrderedAddCommGroup.IsSolid`, `HasSolidNorm`, `WithSeminorms`, and `Bornology.IsVonNBounded`, proved under standard Lean axioms:

1. **Solid seminorms (`PaperLib.Seminorm.IsSolid`)**: monotonicity under modulus (`|x| ≤ |y| → p x ≤ p y`), invariance under `|·|`, solidity of zero-balls, finite-supremum closure, pullback along vector lattice homomorphisms, and compatibility with `HasSolidNorm`.
2. **Locally solid vector lattices (`PaperLib.IsLocallySolid`)**: neighborhood basis of solid sets at `0`, uniform continuity and continuity of `⊔`, `⊓`, `|·|`, `(·)⁺`, `(·)⁻` (`TopologicalLattice`), solidity of closures, closed solid neighborhood basis at `0`, closedness of the positive cone and order (`OrderClosedTopology`), and the Archimedean property in Hausdorff spaces.
3. **Seminorm generation & permanence**: locally solid topologies from `HasSolidNorm`, solid `SeminormFamily` (`WithSeminorms`), Hausdorff characterization via point separation, binary and indexed products, induced topologies under vector lattice homomorphisms, vector sublattices, and instances for `ZeroAtInftyContinuousMap` (`C₀(X, E)`) and `SequenceSpace.ConvergentSeq ℝ`.
4. **Lebesgue, pre-Lebesgue, `(B, i)`, `(A, 0)`, and generalized `(A, 0)` properties**: `PaperLib.IsSigmaLebesgue`, `PaperLib.IsLebesgue` (with universe-polymorphic lift), `PaperLib.IsPreLebesgue`, `PaperLib.HasPropertyBi`, `PaperLib.HasPropertyA0`, `PaperLib.HasGeneralizedA0` (with universe-polymorphic lift), topological Cauchy sequence/net characterizations, order-boundedness implies von Neumann boundedness, and implications among the convergence properties.
5. **Non-vacuity and separation witnesses**: positive and negative witnesses on `ℝ`, `ℝ × ℝ`, and `ℝ ×ₗ ℝ`.

**Main declarations**

- `PaperLib.Seminorm.IsSolid`, `PaperLib.Seminorm.isSolid_def`, `PaperLib.Seminorm.isSolid_iff`, `PaperLib.Seminorm.IsSolid.finset_sup`, `PaperLib.Seminorm.IsSolid.isSolid_ball`, `PaperLib.normSeminorm_isSolid`
- `PaperLib.IsLocallySolid`, `PaperLib.isLocallySolid_def`, `PaperLib.isLocallySolid_iff`, `PaperLib.IsLocallySolid.uniformContinuous_sup`, `PaperLib.IsLocallySolid.toTopologicalLattice`, `PaperLib.IsLocallySolid.isSolid_closure`, `PaperLib.IsLocallySolid.exists_isClosed_isSolid_nhds_zero`, `PaperLib.IsLocallySolid.isClosed_nonneg`, `PaperLib.IsLocallySolid.orderClosedTopology`, `PaperLib.IsLocallySolid.isArchimedeanLatticeGroup`
- `PaperLib.IsLocallySolid.of_hasSolidNorm`, `PaperLib.SeminormFamily.isLocallySolid`, `PaperLib.WithSeminorms.t2Space_iff_separating`, `PaperLib.IsLocallySolid.prod`, `PaperLib.IsLocallySolid.pi`, `PaperLib.IsLocallySolid.of_isInducing_latticeHom`, `PaperLib.IsLocallySolid.subtype_of_isVectorSublattice`, `PaperLib.ZeroAtInftyContinuousMap.instIsLocallySolid`, `PaperLib.SequenceSpace.ConvergentSeq.instIsLocallySolid`
- `PaperLib.IsTopCauchySeq`, `PaperLib.IsTopCauchyNet`, `PaperLib.isTopCauchySeq_iff_cauchySeq`, `PaperLib.isTopCauchyNet_iff_cauchy`
- `PaperLib.IsSigmaLebesgue`, `PaperLib.IsLebesgue`, `PaperLib.IsPreLebesgue`, `PaperLib.HasPropertyBi`, `PaperLib.HasPropertyA0`, `PaperLib.HasGeneralizedA0`, `PaperLib.Bornology.IsVonNBounded.of_abs_le`, `PaperLib.IsLebesgue.isPreLebesgue`, `PaperLib.IsLebesgue.isSigmaLebesgue`, `PaperLib.IsLebesgue.hasGeneralizedA0`, `PaperLib.HasGeneralizedA0.hasPropertyA0`, `PaperLib.HasPropertyBi.isPreLebesgue`

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for solid seminorms, locally solid vector lattices, Cauchy sequences and nets, Lebesgue and pre-Lebesgue topologies, and order-topological convergence properties. (68 declarations; Aliprantis & Burkinshaw 2006; Schaefer 1974; Meyer-Nieberg 1991)

**Sources**: [Aliprantis & Burkinshaw 2003](https://doi.org/10.1090/surv/105), *Locally Solid Riesz Spaces with Applications to Economics*; [Fremlin 1974](https://doi.org/10.1017/cbo9780511897207), *Topological Riesz Spaces and Measure Theory*; [Aliprantis & Burkinshaw 2006](https://doi.org/10.1007/978-1-4020-5008-4), *Positive Operators*; [Schaefer 1974](https://doi.org/10.1007/978-3-642-65970-6), *Banach Lattices and Positive Operators*; [Meyer-Nieberg 1991](https://doi.org/10.1007/978-3-642-76724-1), *Banach Lattices*


### Topological Completions of Locally Solid Vector Lattices and Kawai's Theorem

`PaperLib.Analysis.BanachLattice.LocallySolid.Completion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachLattice/LocallySolid/Completion.lean) · 36 public theorems · 3 definitions · 1,149 lines

Theory of topological completions of Hausdorff locally solid vector lattices on top of `PaperLib.Analysis.BanachLattice.LocallySolid.Basic`, `PaperLib.Analysis.LocallyConvex.Completion`, and Mathlib's `UniformSpace.Completion` / `AbstractCompletion`, proved under standard Lean axioms:

1. **Topological completion predicate & checklist**: `PaperLib.VectorLattice.IsCompletion`, its projection API, and the three-point completion checklist `PaperLib.VectorLattice.isCompletion_of_dense_nonneg` (completeness, vector-lattice embedding, and density of `J(X_+)` in `Y_+`).
2. **Canonical locally solid completion `UniformSpace.Completion`**: canonical uniformly continuous lattice operations `⊔`, `⊓`, partial order `≤`, ordered monoid and `PosSMulMono` structure, `PaperLib.IsLocallySolid (UniformSpace.Completion X)`, stability of solid seminorms under `Seminorm.completion`, `PaperLib.VectorLattice.isCompletion_uniformCompletion`, and uniqueness up to continuous linear homeomorphism and vector-lattice isomorphism (`PaperLib.VectorLattice.IsCompletion.continuousLinearEquiv` and `PaperLib.VectorLattice.IsCompletion.orderIso`).
3. **Aliprantis's Lebesgue permanence theorem**: if `X` has the Lebesgue property, then any topological completion `(Y, J)` of `X` also has the Lebesgue property (`PaperLib.VectorLattice.IsCompletion.isLebesgue`).
4. **Kawai–Aliprantis regularity criterion**: for any topological completion `(Y, J)` of a Hausdorff locally solid vector lattice `X`, `J(X)` is regular in `Y` if and only if every topologically Cauchy net in `X_+` that order converges to `0` converges to `0` topologically (`PaperLib.VectorLattice.IsCompletion.isRegularSublattice_range_iff` and `PaperLib.VectorLattice.IsCompletion.isRegularHom_iff`).
5. **Non-vacuity witnesses**: `UniformSpace.Completion ℝ` and the identity completion `(ℝ, id)`.

**Main declarations**

- `PaperLib.VectorLattice.IsCompletion`, `PaperLib.VectorLattice.isCompletion_def`, `PaperLib.VectorLattice.isCompletion_iff`, `PaperLib.VectorLattice.isCompletion_of_dense_nonneg`
- `PaperLib.VectorLattice.exists_closed_solid_nhds_seq`, `PaperLib.VectorLattice.sum_mem_of_nhds_seq`
- `PaperLib.UniformSpace.Completion.instLattice`, `PaperLib.UniformSpace.Completion.instIsOrderedAddMonoid`, `PaperLib.UniformSpace.Completion.instPosSMulMono`, `PaperLib.UniformSpace.Completion.instIsLocallySolid`, `PaperLib.Seminorm.IsSolid.completion`, `PaperLib.VectorLattice.isCompletion_uniformCompletion`
- `PaperLib.VectorLattice.IsCompletion.continuousLinearEquiv`, `PaperLib.VectorLattice.IsCompletion.orderIso`
- `PaperLib.VectorLattice.IsCompletion.isLebesgue`
- `PaperLib.VectorLattice.IsCompletion.isRegularSublattice_range_iff`, `PaperLib.VectorLattice.IsCompletion.isRegularHom_iff`

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for topological completions of Hausdorff locally solid vector lattices and Kawai's theorem on Dedekind completeness and regularity. (36 declarations; Kawai 1957; Aliprantis 1974; Zaanen 1983)

**Sources**: [Aliprantis & Burkinshaw 2003](https://doi.org/10.1090/surv/105), *Locally Solid Riesz Spaces with Applications to Economics*; [Fremlin 1974](https://doi.org/10.1017/cbo9780511897207), *Topological Riesz Spaces and Measure Theory*; [Kawai 1957](https://doi.org/10.2969/jmsj/00930281), *Locally convex lattices.*; [Aliprantis 1974](https://doi.org/10.1090/s0002-9947-1974-0350372-0), *On the Completion of Hausdorff Locally Solid Riesz Spaces*; [Zaanen 1983](https://doi.org/10.1016/s0924-6509(08)x7015-1), *Riesz Spaces II*


### Lattice-Normed Spaces and Lattice-Normed Vector Lattices

`PaperLib.Analysis.BanachLattice.LocallySolid.LatticeNormed` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachLattice/LocallySolid/LatticeNormed.lean) · 117 public theorems · 25 definitions · 1,449 lines

Flags: 1 formalization caveat

Vector-valued norms (`PaperLib.VectorLatticeNorm`), lattice-normed spaces (LNS), lattice-normed vector lattices (LNVL, `PaperLib.LatticeNorm`), $p$-boundedness, $p$-convergence, $p$-completeness, unbounded $p$-convergence ($up$-convergence), mixed-normed spaces (`PaperLib.MixedNormedSpace`), canonical constructions (`PaperLib.LatticeNorm.abs`, `PaperLib.LatticeNorm.ofNorm`, `PaperLib.LatticeNorm.dualBall`), and Dedekind-completion extension (`PaperLib.LatticeNorm.extendOfOrderCompletion`). All results are proved under standard Lean axioms.

**Main declarations**

- `PaperLib.VectorLatticeNorm`, `PaperLib.VectorLatticeNorm.IsDecomposable`, `PaperLib.VectorLatticeNorm.abs_sub_map_le`
- `PaperLib.LatticeNorm`, `PaperLib.LatticeNorm.map_abs`, `PaperLib.LatticeNorm.map_sup_sub_sup_le`, `PaperLib.LatticeNorm.map_inf_sub_inf_le`, `PaperLib.LatticeNorm.map_posPart_sub_posPart_le`, `PaperLib.LatticeNorm.map_negPart_sub_negPart_le`, `PaperLib.LatticeNorm.restrict`
- `PaperLib.VectorLatticeNorm.IsPBounded`, `PaperLib.VectorLatticeNorm.isPBounded_iff_isOrderBoundedSet_image`, `PaperLib.VectorLatticeNorm.PTendsto`, `PaperLib.VectorLatticeNorm.IsPCauchy`, `PaperLib.VectorLatticeNorm.IsPComplete`, `PaperLib.VectorLatticeNorm.IsPComplete.exists_pTendsto`, `PaperLib.VectorLatticeNorm.IsSeqPComplete`, `PaperLib.LatticeNorm.IsOPContinuous`, `PaperLib.LatticeNorm.UPTendsto`, `PaperLib.VectorLatticeNorm.PTendsto.upTendsto`
- `PaperLib.MixedNormedSpace`, `PaperLib.MixedNormedSpace.instNormedAddCommGroup`, `PaperLib.MixedNormedSpace.instNormedSpace`, `PaperLib.MixedNormedSpace.instHasSolidNorm`
- `PaperLib.LatticeNorm.abs`, `PaperLib.LatticeNorm.isDecomposable_abs`, `PaperLib.LatticeNorm.ofNorm`, `PaperLib.DualUnitBall`, `PaperLib.LatticeNorm.dualBall`, `PaperLib.LatticeNorm.extendOfOrderCompletion`, `PaperLib.LatticeNorm.extendOfOrderCompletion_apply_coe`

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for vector-valued lattice norms, lattice-normed spaces and vector lattices, p-boundedness, p-completeness, unbounded p-convergence, and mixed-normed spaces. (117 declarations; Aydın, Emelyanov, Erkurşun-Özcan & Marabeh 2019; Aliprantis & Burkinshaw 2006; Schaefer 1974)

**Sources**: [Kusraev 2000](https://doi.org/10.1007/978-94-015-9349-6), *Dominated Operators*; [Meyer-Nieberg 1991](https://doi.org/10.1007/978-3-642-76724-1), *Banach Lattices*; [Aydın, Emelyanov, Erkurşun-Özcan & Marabeh 2019](https://doi.org/10.3103/s1055134419030027), *Unbounded p-Convergence in Lattice-Normed Vector Lattices*; [Aliprantis & Burkinshaw 2006](https://doi.org/10.1007/978-1-4020-5008-4), *Positive Operators*; [Schaefer 1974](https://doi.org/10.1007/978-3-642-65970-6), *Banach Lattices and Positive Operators*


### Locally Solid Vector Lattices, Lebesgue Topologies, and Unbounded Convergence

`PaperLib.Analysis.BanachLattice.LocallySolid.LebesgueTopology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachLattice/LocallySolid/LebesgueTopology.lean) · 43 public theorems · 4 definitions · 793 lines

Foundational theory of locally solid vector lattices (locally solid Riesz spaces), order-continuous (Lebesgue and $\sigma$-Lebesgue) topologies, and unbounded topological convergence ($u\tau$-convergence), built on `PaperLib.Algebra.VectorLattice`:

1. **Locally solid topologies, Lebesgue properties, and $u\tau$-convergence**: `PaperLib.LocallySolidTopology`, balancedness of solid subsets (`PaperLib.LatticeOrderedAddCommGroup.IsSolid.balanced`), `PaperLib.HasLebesgueTopology` (with universe-polymorphic lift `PaperLib.HasLebesgueTopology.tendsto_of_tendstoDown`), `PaperLib.HasSigmaLebesgueTopology`, and `PaperLib.VectorLattice.UTauTendsto` ($x_\alpha \xrightarrow{u\tau} a$).
2. **Modulus domination and uniform continuity of lattice operations**: `PaperLib.LocallySolidTopology.tendsto_zero_of_eventually_abs_le`, `PaperLib.LocallySolidTopology.tendsto_squeeze`, uniform continuity and continuity of `abs`, `⊔`, `⊓`, `posPart`, and `negPart`, and `TopologicalLattice` instances.
3. **Hausdorff consequences, boundedness, and Lebesgue equivalence**: Archimedean property (`PaperLib.LocallySolidTopology.isArchimedeanLatticeGroup`), closedness of the positive cone (`PaperLib.LocallySolidTopology.isClosed_positiveCone`, `OrderClosedTopology`), monotone/antitone limit theorems (`PaperLib.LocallySolidTopology.isLUB_of_monotone_tendsto`, `PaperLib.LocallySolidTopology.isGLB_of_antitone_tendsto`), closedness of bands (`PaperLib.LocallySolidTopology.isClosed_band`), order boundedness vs. von Neumann boundedness (`PaperLib.LocallySolidTopology.isVonNBounded_of_isOrderBoundedSet`, `PaperLib.LocallySolidTopology.isOrderBoundedSet_of_isVonNBounded`), and equivalence of `PaperLib.HasLebesgueTopology` with preservation of `PaperLib.VectorLattice.OrderTendsto` (`PaperLib.hasLebesgueTopology_iff_orderTendsto`, `PaperLib.HasLebesgueTopology.tendsto_of_orderTendsto`).
4. **Canonical instances and counterexample**: `PaperLib.instIsLocallySolidOfHasSolidNorm` (normed vector lattices), `PaperLib.instHasLebesgueTopologyReal`, product instances `PaperLib.Prod.instIsLocallySolid` and `PaperLib.Pi.instIsLocallySolid`, and the Fréchet sequence space witness `PaperLib.not_exists_nhds_zero_isOrderBoundedSet_nat_real` on `ℕ → ℝ`.

**Main declarations**

- `PaperLib.LocallySolidTopology`, `PaperLib.locallySolidTopology_iff`, `PaperLib.LocallySolidTopology.exists_solid_subset`, `PaperLib.LatticeOrderedAddCommGroup.IsSolid.balanced`
- `PaperLib.HasLebesgueTopology`, `PaperLib.hasLebesgueTopology_iff`, `PaperLib.HasLebesgueTopology.tendsto_of_tendstoDown`, `PaperLib.HasSigmaLebesgueTopology`, `PaperLib.hasSigmaLebesgueTopology_iff`, `PaperLib.HasLebesgueTopology.toHasSigmaLebesgueTopology`
- `PaperLib.VectorLattice.UTauTendsto`, `PaperLib.VectorLattice.UTauTendsto.of_tendsto`, `PaperLib.VectorLattice.UTauTendsto.tendsto_of_eventually_bdd`
- `PaperLib.LocallySolidTopology.tendsto_zero_of_eventually_abs_le`, `PaperLib.LocallySolidTopology.tendsto_zero_of_abs_le`, `PaperLib.LocallySolidTopology.tendsto_squeeze`
- `PaperLib.LocallySolidTopology.uniformContinuous_abs`, `PaperLib.LocallySolidTopology.uniformContinuous_sup`, `PaperLib.LocallySolidTopology.uniformContinuous_inf`, `PaperLib.LocallySolidTopology.uniformContinuous_posPart`, `PaperLib.LocallySolidTopology.uniformContinuous_negPart`, `PaperLib.LocallySolidTopology.instTopologicalLattice`
- `PaperLib.LocallySolidTopology.isArchimedeanLatticeGroup`, `PaperLib.LocallySolidTopology.isClosed_positiveCone`, `PaperLib.LocallySolidTopology.isLUB_of_monotone_tendsto`, `PaperLib.LocallySolidTopology.isGLB_of_antitone_tendsto`, `PaperLib.LocallySolidTopology.isClosed_band`
- `PaperLib.LocallySolidTopology.isVonNBounded_of_isOrderBoundedSet`, `PaperLib.LocallySolidTopology.isOrderBoundedSet_of_isVonNBounded`, `PaperLib.hasLebesgueTopology_iff_orderTendsto`, `PaperLib.HasLebesgueTopology.tendsto_of_orderTendsto`
- `PaperLib.instIsLocallySolidOfHasSolidNorm`, `PaperLib.instHasLebesgueTopologyReal`, `PaperLib.Prod.instIsLocallySolid`, `PaperLib.Pi.instIsLocallySolid`, `PaperLib.not_exists_nhds_zero_isOrderBoundedSet_nat_real`

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for locally solid vector lattice topologies, order-continuous Lebesgue and sigma-Lebesgue topologies, and unbounded topological convergence. (43 declarations; Taylor 2018; Gao, Troitsky & Xanthos 2017; Wickstead 1977)

**Sources**: [Aliprantis & Burkinshaw 2003](https://doi.org/10.1090/surv/105), *Locally Solid Riesz Spaces with Applications to Economics*; [Meyer-Nieberg 1991](https://doi.org/10.1007/978-3-642-76724-1), *Banach Lattices*; [Taylor 2018](https://doi.org/10.1016/j.jmaa.2018.11.060), *Unbounded topologies and uo-convergence in locally solid vector lattices*; [Gao, Troitsky & Xanthos 2017](https://doi.org/10.1007/s11856-017-1530-y), *Uo-convergence and its applications to Cesàro means in Banach lattices*; [Wickstead 1977](https://doi.org/10.1017/s1446788700020346), *Weak and unbounded order convergence in Banach lattices*


### Metrizable Locally Solid Vector Lattices and Upper Elements

`PaperLib.Analysis.BanachLattice.LocallySolid.Metrizable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachLattice/LocallySolid/Metrizable.lean) · 18 public theorems · 1 definitions · 1,077 lines

Theory of upper elements and Aliprantis's completion theorems for metrizable (more generally, first-countable) locally solid vector lattices on top of `PaperLib.Analysis.BanachLattice.LocallySolid.Completion`, proved under standard Lean axioms:

1. **Upper elements (`PaperLib.VectorLattice.IsUpperElement`)**: limits of increasing sequences in `J(X_+)` with closure under nonnegativity, binary and finite meets (`PaperLib.VectorLattice.IsUpperElement.inf`, `PaperLib.VectorLattice.IsUpperElement.finset_inf'`), and binary and finite joins (`PaperLib.VectorLattice.IsUpperElement.sup`, `PaperLib.VectorLattice.IsUpperElement.finset_sup'`).
2. **Countable solid neighborhood basis & Luxemburg–Aliprantis lemma**: every completion `(Y, J)` of a first-countable locally solid vector lattice admits a countable decreasing basis of closed solid zero-neighborhoods `V` with `V (k + 1) + V (k + 1) ⊆ V k` (`PaperLib.VectorLattice.IsCompletion.exists_countable_closed_solid_nhds_seq`), and every `y ∈ Y_+` is the limit of a decreasing sequence of upper elements (`PaperLib.VectorLattice.IsCompletion.exists_antitone_isUpperElement_tendsto`).
3. **Metrizable permanence of `σ`-Lebesgue and `(B, i)`**: for a first-countable Hausdorff locally solid vector lattice `X` and completion `(Y, J)`, `σ`-Lebesgue passes from `X` to `Y` (`PaperLib.VectorLattice.IsCompletion.isSigmaLebesgue`) and property `(B, i)` passes in both directions (`PaperLib.VectorLattice.IsCompletion.hasPropertyBi_iff`).
4. **Aliprantis's 5-way equivalence** (`PaperLib.VectorLattice.IsCompletion.tfae_regular_orderDense`): in the first-countable setting, property `(A, 0)` on `X`, order density of `J(X)` in `Y`, regularity of `J(X)` in `Y`, countable supremum preservation of `J`, and supremum approximation of `Y_+` by `J(X)_+` are all equivalent.
5. **Non-vacuity witnesses**: positive witnesses on `ℝ` and `UniformSpace.Completion ℝ`.

**Main declarations**

- `PaperLib.VectorLattice.IsUpperElement`, `PaperLib.VectorLattice.isUpperElement_def`, `PaperLib.VectorLattice.isUpperElement_iff`, `PaperLib.VectorLattice.IsUpperElement.nonneg`, `PaperLib.VectorLattice.IsUpperElement.of_nonneg`, `PaperLib.VectorLattice.IsUpperElement.inf`, `PaperLib.VectorLattice.IsUpperElement.sup`, `PaperLib.VectorLattice.IsUpperElement.finset_inf'`, `PaperLib.VectorLattice.IsUpperElement.finset_sup'`
- `PaperLib.VectorLattice.IsCompletion.exists_countable_closed_solid_nhds_seq`, `PaperLib.VectorLattice.IsCompletion.exists_antitone_isUpperElement_tendsto`
- `PaperLib.VectorLattice.IsCompletion.isSigmaLebesgue`
- `PaperLib.VectorLattice.IsCompletion.hasPropertyBi_of_completion`, `PaperLib.VectorLattice.IsCompletion.hasPropertyBi_iff`
- `PaperLib.VectorLattice.IsCompletion.tfae_regular_orderDense`
- `PaperLib.VectorLattice.isUpperElement_id_real`, `PaperLib.VectorLattice.hasPropertyBi_uniformCompletion_real`

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for upper elements and Aliprantis's completion and sigma-Lebesgue theorems for metrizable and first-countable locally solid vector lattices. (18 declarations; Aliprantis 1974; Kawai 1957; Zaanen 1997)

**Sources**: [Aliprantis & Burkinshaw 2003](https://doi.org/10.1090/surv/105), *Locally Solid Riesz Spaces with Applications to Economics*; [Fremlin 1974](https://doi.org/10.1017/cbo9780511897207), *Topological Riesz Spaces and Measure Theory*; [Aliprantis 1974](https://doi.org/10.1090/s0002-9947-1974-0350372-0), *On the Completion of Hausdorff Locally Solid Riesz Spaces*; [Kawai 1957](https://doi.org/10.2969/jmsj/00930281), *Locally convex lattices.*; [Zaanen 1997](https://doi.org/10.1007/978-3-642-60637-3), *Introduction to Operator Theory in Riesz Spaces*


### Riesz Pseudonorms, Aliprantis–Burkinshaw Generation, and Unbounded Topologies

`PaperLib.Analysis.BanachLattice.LocallySolid.RieszPseudonorm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachLattice/LocallySolid/RieszPseudonorm.lean) · 96 public theorems · 24 definitions · 1,364 lines

Theory of Riesz pseudonorms, topological generation of locally solid vector lattices, and the unbounded seminorm (`um`), unbounded norm (`un`), and unbounded absolute weak (`uaw`) topologies on real vector lattices and normed vector lattices:

1. **Riesz pseudonorms and generated topologies**: `PaperLib.RieszPseudonorm`, `PaperLib.RieszPseudonorm.GeneratesTopology`, `PaperLib.RieszPseudonorm.inducedTopology`, linear locally solid structure, net convergence, and Hausdorff criterion.
2. **Birkhoff–Kakutani converse, boundedness, and Fréchet sharpness**: `PaperLib.LatticeOrderedAddCommGroup.IsSolid.add`, `PaperLib.RieszPseudonorm.generatesTopology_continuous`, `PaperLib.locallySolidTopology_iff_exists_generatesTopology`, boundedness on von Neumann bounded sets, and `PaperLib.RieszPseudonorm.frechetReal` (`x ↦ |x| / (1 + |x|)`).
3. **Unbounded topologies (`um`, `un`, `uaw`)**: `PaperLib.RieszSeminorm`, `PaperLib.RieszSeminorm.truncatedPseudonorm`, `PaperLib.umTopology`, `PaperLib.unTopology`, coincidence with the norm topology under `Order.IsStrongOrderUnit`, metrizability via `PaperLib.quasiInteriorMetricSpace` under `PaperLib.IsQuasiInteriorPoint`, and `PaperLib.uawTopology`.

**Main declarations**

- `PaperLib.RieszPseudonorm`, `PaperLib.RieszPseudonorm.GeneratesTopology`, `PaperLib.RieszPseudonorm.inducedTopology`, `PaperLib.RieszPseudonorm.generatesTopology_inducedTopology`, `PaperLib.RieszPseudonorm.GeneratesTopology.tendsto_iff`, `PaperLib.RieszPseudonorm.GeneratesTopology.t2Space_iff`
- `PaperLib.LatticeOrderedAddCommGroup.IsSolid.add`, `PaperLib.RieszPseudonorm.generatesTopology_continuous`, `PaperLib.locallySolidTopology_iff_exists_generatesTopology`, `PaperLib.RieszPseudonorm.isBounded_image_of_isVonNBounded`, `PaperLib.RieszPseudonorm.inv_nat_mul_le_map_inv_nat_smul`, `PaperLib.RieszPseudonorm.frechetReal`, `PaperLib.RieszPseudonorm.frechetReal_generatesTopology`, `PaperLib.RieszPseudonorm.half_mul_frechetReal_one_lt`
- `PaperLib.RieszSeminorm`, `PaperLib.RieszSeminorm.truncatedPseudonorm`, `PaperLib.UMTendsto`, `PaperLib.umTopology`, `PaperLib.UNTendsto`, `PaperLib.unTopology`, `PaperLib.unTopology_eq_of_isStrongOrderUnit`, `PaperLib.IsQuasiInteriorPoint`, `PaperLib.quasiInteriorMetricSpace`, `PaperLib.UAWTendsto`, `PaperLib.uawTopology`, `PaperLib.tendsto_uawTopology_iff_uawTendsto`

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for Riesz pseudonorms, Aliprantis-Burkinshaw topological generation, and unbounded seminorm, unbounded norm, and unbounded absolute weak topologies. (96 declarations; Taylor 2018; Zabeti 2017; Gao, Troitsky & Xanthos 2017; Gao & Xanthos 2014)

**Sources**: [Aliprantis & Burkinshaw 2003](https://doi.org/10.1090/surv/105), *Locally Solid Riesz Spaces with Applications to Economics*; [Aliprantis & Burkinshaw 2006](https://doi.org/10.1007/978-1-4020-5008-4), *Positive Operators*; [Taylor 2018](https://doi.org/10.1016/j.jmaa.2018.11.060), *Unbounded topologies and uo-convergence in locally solid vector lattices*; [Zabeti 2017](https://doi.org/10.1007/s11117-017-0524-7), *Unbounded absolute weak convergence in Banach lattices*; [Gao, Troitsky & Xanthos 2017](https://doi.org/10.1007/s11856-017-1530-y), *Uo-convergence and its applications to Cesàro means in Banach lattices*; [Gao & Xanthos 2014](https://doi.org/10.1016/j.jmaa.2014.01.078), *Unbounded order convergence and application to martingales without probability*


### Vector Sublattices, Regular Sublattices, and Order Density

`PaperLib.Analysis.BanachLattice.LocallySolid.Sublattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachLattice/LocallySolid/Sublattice.lean) · 67 public theorems · 9 definitions · 838 lines

Foundational Riesz-space infrastructure for vector sublattices (`PaperLib.VectorLattice.IsVectorSublattice`), generated vector sublattices (`PaperLib.VectorLattice.sublatticeSpan`), vector lattice homomorphisms (`PaperLib.VectorLattice.IsLatticeHom`), regular sublattices (`PaperLib.VectorLattice.IsRegularVectorSublattice`), regular and countably sup-preserving maps (`PaperLib.VectorLattice.IsRegularHom`, `PaperLib.VectorLattice.PreservesCountableSup`), and order-dense sublattices (`PaperLib.VectorLattice.IsOrderDense`), proved under standard Lean axioms.

**Main declarations**

- `PaperLib.VectorLattice.IsVectorSublattice`, `PaperLib.VectorLattice.isVectorSublattice_iff`, `PaperLib.VectorLattice.isVectorSublattice_iff_abs_mem`, `PaperLib.VectorLattice.IsVectorSublattice.sup_of_isOrderIdeal`, `PaperLib.VectorLattice.sublatticeSpan`, `PaperLib.VectorLattice.sublatticeSpan_induction`, `PaperLib.VectorLattice.exists_finset_mem_sublatticeSpan`
- `PaperLib.VectorLattice.IsLatticeHom`, `PaperLib.VectorLattice.isLatticeHom_iff`, `PaperLib.VectorLattice.isLatticeHom_iff_map_abs`, `PaperLib.VectorLattice.isLatticeHom_iff_map_posPart`, `PaperLib.VectorLattice.IsLatticeHom.range_isVectorSublattice`, `PaperLib.VectorLattice.IsLatticeHom.le_iff_of_injective`
- `PaperLib.VectorLattice.IsRegularVectorSublattice`, `PaperLib.VectorLattice.isRegularVectorSublattice_iff_isGLB_zero`, `PaperLib.VectorLattice.IsRegularHom`, `PaperLib.VectorLattice.PreservesCountableSup`, `PaperLib.VectorLattice.isRegularHom_iff_isRegularVectorSublattice_range`, `PaperLib.VectorLattice.IsOrderDense`, `PaperLib.VectorLattice.IsOrderDense.isRegularVectorSublattice`, `PaperLib.VectorLattice.isOrderDense_iff_isLUB_setOf_le`
- `PaperLib.VectorLattice.diagSubmoduleRealProd`, `PaperLib.VectorLattice.isRegularVectorSublattice_diagSubmoduleRealProd`, `PaperLib.VectorLattice.not_isOrderDense_diagSubmoduleRealProd`

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for vector sublattices, generated sublattices, vector lattice homomorphisms, regular sublattices, and order density in Riesz spaces. (67 declarations; Zaanen 1997; Lindenstrauss & Tzafriri 1979; Schaefer 1974)

**Sources**: [Zaanen 1983](https://doi.org/10.1016/s0924-6509(08)x7015-1), *Riesz Spaces II*; [Aliprantis & Burkinshaw 2006](https://doi.org/10.1007/978-1-4020-5008-4), *Positive Operators*; [Zaanen 1997](https://doi.org/10.1007/978-3-642-60637-3), *Introduction to Operator Theory in Riesz Spaces*; [Lindenstrauss & Tzafriri 1979](https://doi.org/10.1007/978-3-662-35347-9), *Classical Banach Spaces II*; [Schaefer 1974](https://doi.org/10.1007/978-3-642-65970-6), *Banach Lattices and Positive Operators*


### Burkinshaw–Dodds Duality, Dual Truncation Projections, and Lwc Witnesses

`PaperLib.Analysis.BanachLattice.Operators.BurkinshawDodds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachLattice/Operators/BurkinshawDodds.lean) · 12 public theorems · 2 definitions · 1,410 lines

This module builds on `PaperLib.Analysis.BanachLattice.Operators.Lwc`, developing:

1. **Dual truncation projections and meet/modulus formulas on `OrderedDual E`**:
- `PaperLib.OrderedDual.inf_apply_of_nonneg`: the dual Riesz–Kantorovich meet formula `ofOrderedDual (φ ⊓ ψ) u = sInf {ofOrderedDual φ y + ofOrderedDual ψ (u - y) | 0 ≤ y ≤ u}`.
- `PaperLib.OrderedDual.truncProj`: the band-like projection `P_x^* f` for `0 ≤ x : E` and `0 ≤ f : OrderedDual E`, defined on `z ≥ 0` by `sSup (range fun n ↦ ofOrderedDual f (z ⊓ n • x))`, satisfying `0 ≤ truncProj x hx f hf ≤ f`, `truncProj x hx f hf x = f x`, and `VectorLattice.Disjoint (truncProj x₁ hx₁ f₁ hf₁) (truncProj x₂ hx₂ f₂ hf₂)` whenever `VectorLattice.Disjoint x₁ x₂`.
- `PaperLib.OrderedDual.abs_apply_eq_sSup`, `PaperLib.OrderedDual.abs_apply_le_abs_apply`, `PaperLib.OrderedDual.exists_lt_abs_of_le_abs`: the dual Kantorovich modulus identity and bounds.
- `PaperLib.exists_disjoint_splitting_of_pairwise_disjoint_orderedDual`: finite disjoint splitting of `0 ≤ u : E` along pairwise disjoint `0 ≤ f_i : OrderedDual E`.
2. **Burkinshaw–Dodds Duality**:
- `PaperLib.NormedSpace.burkinshaw_dodds`: for nonempty bounded `A : Set E` and `B : Set (OrderedDual E)`, every disjoint sequence in `solidClosure A` is uniformly null on `B` if and only if every disjoint sequence in `solidClosure B` is uniformly null on `A`.
- `PaperLib.NormedSpace.burkinshaw_dodds_strongDual`: `StrongDual ℝ E` corollary via `toOrderedDual`.

**Main declarations**

- `PaperLib.OrderedDual.inf_apply_of_nonneg`, `PaperLib.OrderedDual.truncProj`, `PaperLib.OrderedDual.truncProj_apply_of_nonneg`, `PaperLib.OrderedDual.truncProj_nonneg`, `PaperLib.OrderedDual.truncProj_le`, `PaperLib.OrderedDual.truncProj_self`, `PaperLib.OrderedDual.disjoint_truncProj_of_disjoint`, `PaperLib.OrderedDual.abs_apply_le_abs_apply`, `PaperLib.OrderedDual.abs_apply_eq_sSup`, `PaperLib.OrderedDual.exists_lt_abs_of_le_abs`, `PaperLib.exists_disjoint_splitting_of_pairwise_disjoint_orderedDual`
- `PaperLib.NormedSpace.burkinshaw_dodds`, `PaperLib.NormedSpace.burkinshaw_dodds_strongDual`

**Literature-linked results**

- *theorem, close match* — Establishes algebraic, lattice-disjointness, and norm properties of dual truncation projections and proves the Burkinshaw-Dodds uniform convergence theorem on pairwise disjoint sequences. (12 declarations; Dodds & Fremlin 1979; Chen & Wickstead 1999)

**Sources**: [Meyer-Nieberg 1991](https://doi.org/10.1007/978-3-642-76724-1), *Banach Lattices*; [Aliprantis & Burkinshaw 2006](https://doi.org/10.1007/978-1-4020-5008-4), *Positive Operators*; [Dodds & Fremlin 1979](https://doi.org/10.1007/bf02760610), *Compact operators in Banach lattices*; [Chen & Wickstead 1999](https://doi.org/10.1016/s0019-3577(99)80025-1), *L-weakly and M-weakly compact operators*


### Grothendieck Banach Spaces and the Grothendieck Property of $\ell^\infty$

`PaperLib.Analysis.BanachLattice.Operators.GrothendieckSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachLattice/Operators/GrothendieckSpace.lean) · 12 public theorems · 2 definitions · 649 lines

This module introduces the Grothendieck property for normed spaces (`PaperLib.NormedSpace.IsGrothendieckSpace`), establishes its permanence properties (surjective bounded linear images, linear homeomorphisms, complemented subspaces, finite-codimensional closed subspaces, binary products, and finite-dimensional spaces), proves that nontrivial $c_0$-direct sums $c_0(\mathbb{N}, E)$ and $C_0(\mathbb{N}, E)$ fail to be Grothendieck, and proves Grothendieck's theorem that $\ell^\infty(\mathbb{N}, \mathbb{R})$ is a Grothendieck space (`PaperLib.lp.isGrothendieckSpace_nat_infty`) via Phillips' lemma, Burkinshaw–Dodds duality, and Meyer–Nieberg's weak compactness theorem.

**Main declarations**

- `PaperLib.NormedSpace.IsGrothendieckSpace`, `PaperLib.NormedSpace.isGrothendieckSpace_def`, `PaperLib.NormedSpace.isGrothendieckSpace_iff`: a normed space `E` over `𝕜` is a *Grothendieck space* if every continuous linear operator `E →L[𝕜] C₀(ℕ, 𝕜)` is weakly compact.
- `PaperLib.NormedSpace.IsGrothendieckSpace.isWeaklyCompact`, `PaperLib.NormedSpace.IsGrothendieckSpace.of_surjective`, `PaperLib.NormedSpace.IsGrothendieckSpace.congr`, `PaperLib.NormedSpace.IsGrothendieckSpace.of_closedComplemented`, `PaperLib.NormedSpace.IsGrothendieckSpace.of_finiteDimensional_quot`, `PaperLib.NormedSpace.IsGrothendieckSpace.prod`, `PaperLib.NormedSpace.IsGrothendieckSpace.of_finiteDimensional`: permanence and stability results.
- `PaperLib.NormedSpace.not_isGrothendieckSpace_zeroAtInfty_nat`, `PaperLib.NormedSpace.not_isGrothendieckSpace_c0DirectSum_nat`: non-Grothendieck counterexamples for $C_0(\mathbb{N}, \mathbb{R})$ and $c_0(\mathbb{N}, E)$ with `[Nontrivial E]`.
- `PaperLib.lp.isGrothendieckSpace_nat_infty`: Grothendieck's theorem for `lp (fun _ : ℕ ↦ ℝ) ∞`.

**Literature-linked results**

- *theorem, close match* — Proves permanence properties of Grothendieck spaces under quotients, products, and complemented subspaces, confirms bounded sequence spaces are Grothendieck, and refutes the property for null sequence spaces. (12 declarations; Grothendieck 1953; Phillips 1940; Bourgain & Diestel 1984)

**Sources**: [Meyer-Nieberg 1991](https://doi.org/10.1007/978-3-642-76724-1), *Banach Lattices*; [Diestel 1984](https://doi.org/10.1007/978-1-4612-5200-9), *Sequences and Series in Banach Spaces*; [Grothendieck 1953](https://doi.org/10.4153/cjm-1953-017-4), *Sur Les Applications Lineaires Faiblement Compactes D'Espaces Du Type C(K)*; [Bourgain & Diestel 1984](https://doi.org/10.1002/mana.19841190105), *Limited Operators and Strict Cosingularity*; [Phillips 1940](https://doi.org/10.1090/s0002-9947-1940-0004094-3), *On Linear Transformations*


### Limited Sets, Bi-Limited Sets, and the Bourgain–Diestel Property

`PaperLib.Analysis.BanachLattice.Operators.LimitedSets` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachLattice/Operators/LimitedSets.lean) · 62 public theorems · 4 definitions · 990 lines

Limited sets, bi-limited sets, the Bourgain–Diestel property, and Bourgain–Diestel operators on real and complex normed spaces, together with the separable and reflexive Gelfand–Phillips theorems.

**Main declarations**

- `PaperLib.NormedSpace.IsLimited`, `PaperLib.NormedSpace.isLimited_def`, `PaperLib.NormedSpace.isLimited_iff`, `PaperLib.NormedSpace.isLimited_iff_forall_tendsto`, `PaperLib.NormedSpace.isLimited_empty`, `PaperLib.NormedSpace.isLimited_singleton`, `PaperLib.NormedSpace.IsLimited.subset`, `PaperLib.NormedSpace.IsLimited.isBounded`, `PaperLib.NormedSpace.IsLimited.image`, `PaperLib.NormedSpace.IsLimited.isBiLimited`, `PaperLib.NormedSpace.isLimited_of_totallyBounded`, `PaperLib.NormedSpace.isLimited_of_isCompact_closure`, `PaperLib.NormedSpace.isLimited_of_isCompact`, `PaperLib.NormedSpace.IsLimited.closure`, `PaperLib.NormedSpace.IsLimited.union`, `PaperLib.NormedSpace.IsLimited.add`, `PaperLib.NormedSpace.IsLimited.smul`, `PaperLib.NormedSpace.IsLimited.neg`.
- `PaperLib.NormedSpace.IsBiLimited`, `PaperLib.NormedSpace.isBiLimited_def`, `PaperLib.NormedSpace.isBiLimited_iff`, `PaperLib.NormedSpace.isBiLimited_iff_forall_tendsto`, `PaperLib.NormedSpace.isBiLimited_iff_isLimited_inclusionInDoubleDual`, `PaperLib.NormedSpace.isBiLimited_empty`, `PaperLib.NormedSpace.isBiLimited_singleton`, `PaperLib.NormedSpace.IsBiLimited.subset`, `PaperLib.NormedSpace.IsBiLimited.isBounded`, `PaperLib.NormedSpace.IsBiLimited.image`, `PaperLib.NormedSpace.isBiLimited_of_totallyBounded`, `PaperLib.NormedSpace.isBiLimited_of_isCompact_closure`, `PaperLib.NormedSpace.isBiLimited_of_isCompact`, `PaperLib.NormedSpace.IsBiLimited.closure`, `PaperLib.NormedSpace.IsBiLimited.union`, `PaperLib.NormedSpace.IsBiLimited.add`, `PaperLib.NormedSpace.IsBiLimited.smul`, `PaperLib.NormedSpace.IsBiLimited.neg`, `PaperLib.NormedSpace.IsBiLimited.isLimited_of_surjective_inclusionInDoubleDual`.
- `PaperLib.NormedSpace.HasBourgainDiestelProperty`, `PaperLib.NormedSpace.hasBourgainDiestelProperty_def`, `PaperLib.NormedSpace.hasBourgainDiestelProperty_iff`, `PaperLib.ContinuousLinearMap.IsBourgainDiestelOp`, `PaperLib.ContinuousLinearMap.isBourgainDiestelOp_def`, `PaperLib.ContinuousLinearMap.isBourgainDiestelOp_iff`, `PaperLib.ContinuousLinearMap.isBourgainDiestelOp_comp_left`, `PaperLib.ContinuousLinearMap.isBourgainDiestelOp_comp_right`, `PaperLib.ContinuousLinearMap.isBourgainDiestelOp_add`, `PaperLib.ContinuousLinearMap.isBourgainDiestelOp_smul`, `PaperLib.ContinuousLinearMap.isBourgainDiestelOp_neg`, `PaperLib.ContinuousLinearMap.isBourgainDiestelOp_zero`, `PaperLib.ContinuousLinearMap.isBourgainDiestelOp_of_hasBourgainDiestelProperty_dom`, `PaperLib.ContinuousLinearMap.isBourgainDiestelOp_of_hasBourgainDiestelProperty_codom`, `PaperLib.ContinuousLinearMap.isBourgainDiestelOp_id_iff_hasBourgainDiestelProperty`.
- **Separable Gelfand–Phillips theorem**: `PaperLib.NormedSpace.IsLimited.isCompact_closure_of_separableSpace`, `PaperLib.NormedSpace.hasBourgainDiestelProperty_of_separableSpace`.
- **Reflexive Gelfand–Phillips theorem**: `PaperLib.NormedSpace.IsBiLimited.isCompact_closure_of_reflexive`, `PaperLib.NormedSpace.IsLimited.isCompact_closure_of_reflexive`, `PaperLib.NormedSpace.hasBourgainDiestelProperty_of_surjective_inclusionInDoubleDual`.
- Concrete non-vacuity and sharpness witnesses over `ℝ`: `PaperLib.NormedSpace.hasBourgainDiestelProperty_real`, `PaperLib.NormedSpace.isLimited_closedBall_real`, `PaperLib.NormedSpace.isBiLimited_closedBall_real`, `PaperLib.ContinuousLinearMap.isBourgainDiestelOp_id_real`, `PaperLib.NormedSpace.hasBourgainDiestelProperty_lp_two`, `PaperLib.NormedSpace.isLimited_nullSeq_range_lp_two`, `PaperLib.NormedSpace.not_isLimited_closedBall_lp_two`, `PaperLib.NormedSpace.not_isBiLimited_closedBall_lp_two`, `PaperLib.NormedSpace.exists_isCompact_not_isLimited_finiteSupportL2`.

**Literature-linked results**

- *theorem, close match* — Establishes closure properties of limited sets under linear operations, images, and closures, characterizes limitedness via uniform convergence of weak-star null dual sequences, and develops Bourgain-Diestel operator theory. (62 declarations; Bourgain & Diestel 1984; Phillips 1940)

**Sources**: [Diestel 1984](https://doi.org/10.1007/978-1-4612-5200-9), *Sequences and Series in Banach Spaces*; [Meyer-Nieberg 1991](https://doi.org/10.1007/978-3-642-76724-1), *Banach Lattices*; [Bourgain & Diestel 1984](https://doi.org/10.1002/mana.19841190105), *Limited Operators and Strict Cosingularity*; [Phillips 1940](https://doi.org/10.1090/s0002-9947-1940-0004094-3), *On Linear Transformations*


### L-Weakly Compact Sets and Order-Continuous Ideals in Real Banach Lattices

`PaperLib.Analysis.BanachLattice.Operators.Lwc` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachLattice/Operators/Lwc.lean) · 42 public theorems · 5 definitions · 1,455 lines

This module develops L-weakly compact (`Lwc`) subsets and operators on real Banach lattices, the disjoint-sequence characterization of order-continuous norms, the order-continuous ideal $F^a$, and Meyer-Nieberg's weak compactness theorem for bounded L-weakly compact sets. Burkinshaw–Dodds duality is developed in `PaperLib.Analysis.BanachLattice.Operators.BurkinshawDodds`.

**Main declarations**

- **L-weakly compact sets and operators**:
- `PaperLib.NormedSpace.IsLwcSet`, `PaperLib.NormedSpace.isLwcSet_def`, `PaperLib.NormedSpace.isLwcSet_iff`, `PaperLib.NormedSpace.isLwcSet_iff_nonneg`, `PaperLib.NormedSpace.IsLwcSet.subset`, `PaperLib.NormedSpace.isLwcSet_empty`, `PaperLib.NormedSpace.isLwcSet_singleton_zero`, `PaperLib.NormedSpace.IsLwcSet.solidClosure`, `PaperLib.NormedSpace.IsLwcSet.neg`, `PaperLib.NormedSpace.IsLwcSet.smul`, `PaperLib.NormedSpace.IsLwcSet.add`, `PaperLib.NormedSpace.IsLwcSet.union`, `PaperLib.NormedSpace.IsLwcSet.closure`.
- `PaperLib.ContinuousLinearMap.IsLwcOp`, `PaperLib.ContinuousLinearMap.isLwcOp_def`, `PaperLib.ContinuousLinearMap.isLwcOp_iff`, `PaperLib.ContinuousLinearMap.IsLwcOp.image_isBounded`, `PaperLib.ContinuousLinearMap.isLwcOp_zero`, `PaperLib.ContinuousLinearMap.IsLwcOp.add`, `PaperLib.ContinuousLinearMap.IsLwcOp.smul`, `PaperLib.ContinuousLinearMap.IsLwcOp.neg`, `PaperLib.ContinuousLinearMap.IsLwcOp.comp_right`.
- **Disjoint-sequence characterization of order continuity and $F^a$**:
- `PaperLib.exists_disjointify_seq`, `PaperLib.tendsto_norm_of_pairwise_disjoint_bddAbove_of_hasOrderContinuousNorm`, `PaperLib.hasOrderContinuousNorm_iff_forall_disjoint_bddAbove`, `PaperLib.NormedSpace.isLwcSet_of_isCompact_closure_of_hasOrderContinuousNorm`, `PaperLib.NormedSpace.isLwcSet_singleton_of_hasOrderContinuousNorm`, `PaperLib.NormedSpace.isLwcSet_Icc_of_hasOrderContinuousNorm`.
- `PaperLib.NormedSpace.orderContinuousPart`, `PaperLib.NormedSpace.mem_orderContinuousPart_iff`, `PaperLib.NormedSpace.isLwcSet_singleton_iff_mem_orderContinuousPart`, `PaperLib.NormedSpace.IsLwcSet.subset_orderContinuousPart`, `PaperLib.NormedSpace.isOrderIdeal_orderContinuousPart`, `PaperLib.NormedSpace.isClosed_orderContinuousPart`, `PaperLib.NormedSpace.instCompleteSpaceOrderContinuousPart`, `PaperLib.NormedSpace.instLatticeOrderContinuousPart`, `PaperLib.NormedSpace.instPosSMulMonoOrderContinuousPart`, `PaperLib.NormedSpace.instHasSolidNormOrderContinuousPart`, `PaperLib.NormedSpace.hasOrderContinuousNorm_orderContinuousPart`, `PaperLib.NormedSpace.mem_orderContinuousPart_iff_forall_monotone`, `PaperLib.NormedSpace.mem_orderContinuousPart_iff_forall_antitone`, `PaperLib.NormedSpace.tendsto_norm_of_mem_orderContinuousPart_of_antitone_isGLB`, `PaperLib.NormedSpace.mem_orderContinuousPart_iff_antitone_isGLB`.
- **Meyer-Nieberg weak compactness and Banach-lattice products**:
- `PaperLib.NormedSpace.IsLwcSet.isCompact_closure_toWeakSpace_of_isBounded`, `PaperLib.ContinuousLinearMap.IsLwcOp.isCompact_closure_toWeakSpace_image_of_isBounded`, `PaperLib.Prod.instHasSolidNorm`.

**Literature-linked results**

- *theorem, close match* — Proves disjointification characterizations, solid-hull and vector-space stability of L-weakly compact sets and operators, and duality relations with order-continuous norms. (42 declarations; Dodds & Fremlin 1979; Chen & Wickstead 1999)

**Sources**: [Meyer-Nieberg 1991](https://doi.org/10.1007/978-3-642-76724-1), *Banach Lattices*; [Aliprantis & Burkinshaw 2006](https://doi.org/10.1007/978-1-4020-5008-4), *Positive Operators*; [Dodds & Fremlin 1979](https://doi.org/10.1007/bf02760610), *Compact operators in Banach lattices*; [Chen & Wickstead 1999](https://doi.org/10.1016/s0019-3577(99)80025-1), *L-weakly and M-weakly compact operators*


### Phillips' Lemma and Sequence Banach Lattices

`PaperLib.Analysis.BanachLattice.Operators.PhillipsLemma` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachLattice/Operators/PhillipsLemma.lean) · 11 public theorems · 2 definitions · 816 lines

This module develops Dedekind completeness of `lp (fun _ : ι ↦ ℝ) p` (`1 ≤ p`), order continuity of `ℓᵖ(ι, ℝ)` (`1 ≤ p < ∞`) and its failure on `ℓ^∞(ℕ, ℝ)`, separability of `C₀(ι, E)` on countable discrete domains and of `SequenceSpace.ConvergentSeq 𝕜`, and Phillips' lemma on $(\ell^\infty)^*$ together with its bi-limited and weak-compactness consequences for $B_{c_0}$.

**Main declarations**

- **Dedekind completeness and order continuity on `lp`**:
- `PaperLib.lp.memℓp_csSup_real`, `PaperLib.lp.lpConditionallyCompleteLattice`, `PaperLib.lp.instConditionallyCompleteLattice`: Dedekind completeness of `lp (fun _ : ι ↦ ℝ) p` for `[Fact (1 ≤ p)]`.
- `PaperLib.lp.isKBSpace_of_ne_top`, `PaperLib.lp.hasOrderContinuousNorm_of_ne_top`, `PaperLib.lp.not_hasOrderContinuousNorm_top`: `ℓᵖ(ι, ℝ)` (`1 ≤ p < ∞`) is a KB-space with order-continuous norm, whereas `ℓ^∞(ℕ, ℝ)` fails order continuity.
- **Separability of `c` and `C₀(ι, E)`**:
- `PaperLib.SequenceSpace.separableSpace_convergentSeq`, `PaperLib.SequenceSpace.instSeparableSpaceConvergentSeq`.
- `PaperLib.ZeroAtInftyContinuousMap.separableSpace_discrete`.
- **Phillips' lemma and consequences**:
- `PaperLib.lp.phillips_lemma`: every weak-$*$ null sequence `(φ n)` in `(ℓ^∞(ℕ, ℝ))^*` satisfies `∑' k, |φ n (lp.single ∞ k 1)| → 0`.
- `PaperLib.ZeroAtInftyContinuousMap.tendsto_uniform_toLpInfty_closedBall_of_weakStar_tendsto_zero` (every weak-$*$ null sequence in `(ℓ^∞(ℕ, ℝ))^*` converges uniformly to `0` on `toLpInfty ℝ '' closedBall 0 1`).
- `PaperLib.ZeroAtInftyContinuousMap.tendsto_uniform_closedBall_of_weakStar_tendsto_zero`: every weak-$*$ null sequence in `c₀***` converges uniformly to `0` on `inclusionInDoubleDual ℝ C₀(ℕ, ℝ)` evaluated on `closedBall 0 1`.
- `PaperLib.ZeroAtInftyContinuousMap.not_tendsto_uniform_closedBall_evalCLM`: `evalCLM ℝ n → 0` weak-$*$ while failing uniform convergence on `closedBall (0 : C₀(ℕ, ℝ)) 1`.
- `PaperLib.ZeroAtInftyContinuousMap.not_isCompact_closure_toWeakSpace_toLpInfty_closedBall`: `toLpInfty ℝ '' closedBall (0 : C₀(ℕ, ℝ)) 1` does not have weakly compact closure in `ℓ^∞(ℕ, ℝ)`.

**Literature-linked results**

- *theorem, close match* — Proves Kantorovich-Banach and order-continuity properties for finite-exponent sequence spaces and establishes Phillips's lemma showing weak-star null dual sequences converge uniformly on compact subsets. (11 declarations; Phillips 1940; Grothendieck 1953)

**Sources**: [Schaefer 1974](https://doi.org/10.1007/978-3-642-65970-6), *Banach Lattices and Positive Operators*; [Diestel 1984](https://doi.org/10.1007/978-1-4612-5200-9), *Sequences and Series in Banach Spaces*; [Phillips 1940](https://doi.org/10.1090/s0002-9947-1940-0004094-3), *On Linear Transformations*; [Grothendieck 1953](https://doi.org/10.4153/cjm-1953-017-4), *Sur Les Applications Lineaires Faiblement Compactes D'Espaces Du Type C(K)*


### Regular Operators, Operator Modulus, and the Regular-Norm Banach Lattice

`PaperLib.Analysis.BanachLattice.Operators.RegularOperators` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachLattice/Operators/RegularOperators.lean) · 122 public theorems · 19 definitions · 1,438 lines

Regular bounded linear operators `𝓛_r(E, F)` between real Banach lattices, operator moduli in the cone order on `E →L[ℝ] F`, the Dedekind-complete Banach-lattice structure on `PaperLib.RegularOp E F` under the regular norm `‖T‖_r = ‖|T|‖`, the unital Banach-algebra structure on `PaperLib.RegularOp E E` under composition, and regular-norm completeness of dominated ideals `r-𝒫(E, F)`.

**Main declarations**

- `PaperLib.ContinuousLinearMap.IsRegularOp`, `PaperLib.ContinuousLinearMap.isRegularOp_def`, `PaperLib.ContinuousLinearMap.isRegularOp_iff`, `PaperLib.ContinuousLinearMap.isRegularOp_iff_linearMap_isRegular`, `PaperLib.ContinuousLinearMap.isRegularOp_iff_isOrderBounded`
- `PaperLib.ContinuousLinearMap.IsOpModulus`, `PaperLib.ContinuousLinearMap.isOpModulus_def`, `PaperLib.ContinuousLinearMap.isOpModulus_iff`, `PaperLib.ContinuousLinearMap.HasModulus`, `PaperLib.ContinuousLinearMap.hasModulus_def`, `PaperLib.ContinuousLinearMap.hasModulus_iff`, `PaperLib.ContinuousLinearMap.IsOpModulus.eq`, `PaperLib.ContinuousLinearMap.IsOpModulus.nonneg`, `PaperLib.ContinuousLinearMap.IsOpModulus.abs_apply_le`, `PaperLib.ContinuousLinearMap.IsOpModulus.posPart`, `PaperLib.ContinuousLinearMap.IsOpModulus.negPart`, `PaperLib.ContinuousLinearMap.IsOpModulus.posPart_le`, `PaperLib.ContinuousLinearMap.IsOpModulus.negPart_le`, `PaperLib.ContinuousLinearMap.HasModulus.isRegularOp`, `PaperLib.ContinuousLinearMap.HasModulus.of_isRegularOp`, `PaperLib.ContinuousLinearMap.hasModulus_iff_isRegularOp`
- `PaperLib.RegularOp`, `PaperLib.RegularOp.toOrderBoundedEquiv`, `PaperLib.RegularOp.toOrderBoundedOrderIso`, `PaperLib.RegularOp.regularLattice`, `PaperLib.RegularOp.regularConditionallyCompleteLattice`, `PaperLib.RegularOp.isOpModulus_abs`, `PaperLib.RegularOp.toContinuousLinearMap_abs`, `PaperLib.RegularOp.norm_toContinuousLinearMap_le`, `PaperLib.RegularOp.norm_eq_opNorm_of_nonneg`, `PaperLib.RegularOp.instNormedAddCommGroup`, `PaperLib.RegularOp.instNormedSpace`, `PaperLib.RegularOp.instHasSolidNorm`, `PaperLib.RegularOp.instCompleteSpace`
- `PaperLib.RegularOp.comp`, `PaperLib.RegularOp.id`, `PaperLib.RegularOp.instRing`, `PaperLib.RegularOp.instAlgebra`, `PaperLib.RegularOp.abs_comp_le`, `PaperLib.RegularOp.norm_comp_le`, `PaperLib.RegularOp.abs_mul_le`, `PaperLib.RegularOp.norm_mul_le`, `PaperLib.RegularOp.norm_one_le`, `PaperLib.RegularOp.norm_one`, `PaperLib.RegularOp.instNormedRing`, `PaperLib.RegularOp.instNormOneClass`, `PaperLib.RegularOp.instNormedAlgebra`
- `PaperLib.RegularOp.inIdeal`, `PaperLib.RegularOp.mem_inIdeal_iff_abs_mem`, `PaperLib.RegularOp.isOrderIdeal_inIdeal`, `PaperLib.RegularOp.isClosed_inIdeal`, `PaperLib.RegularOp.completeSpace_inIdeal`

**Literature-linked results**

- *theorem, close match* — Establishes the Riesz-Kantorovich lattice isomorphism between regular and order-bounded linear operators, automatic continuity on Banach lattices, and Dedekind completeness properties. (122 declarations; Dodds & Fremlin 1979; Chen & Wickstead 1999)

**Sources**: [Schaefer 1974](https://doi.org/10.1007/978-3-642-65970-6), *Banach Lattices and Positive Operators*; [Aliprantis & Burkinshaw 2006](https://doi.org/10.1007/978-1-4020-5008-4), *Positive Operators*; [Meyer-Nieberg 1991](https://doi.org/10.1007/978-3-642-76724-1), *Banach Lattices*; [Dodds & Fremlin 1979](https://doi.org/10.1007/bf02760610), *Compact operators in Banach lattices*; [Chen & Wickstead 1999](https://doi.org/10.1016/s0019-3577(99)80025-1), *L-weakly and M-weakly compact operators*


### Order-Complete Riesz Spaces, Order Ideals, and Unit Components

`PaperLib.Analysis.BanachLattice.RieszSpace.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachLattice/RieszSpace/Basic.lean) · 112 public theorems · 11 definitions · 1,431 lines

Foundational theory of Dedekind-complete (order-complete) Riesz spaces, weak order units, Boolean algebras of components of a unit, order ideals, regular sublattices, and order density:

1. **Dedekind-complete Riesz space calculus**:
- The Archimedean property for lattice-ordered groups and real vector lattices (`eq_zero_of_nsmul_le`, `eq_zero_of_smul_le`).
- Infinite distributivity of `⊓`, `⊔`, `+`, and nonnegative scalar multiplication over nonempty bounded `sSup`, `sInf`, `iSup`, and `iInf` (`inf_csSup_eq`, `csSup_inf_eq`, `inf_ciSup_eq`, `sup_csInf_eq`, `sup_ciInf_eq`, `smul_ciSup_of_nonneg`, `add_ciSup`).
2. **Weak units (`IsWeakUnit`)**: nonnegative elements `e` such that `|x| ⊓ e = 0` implies `x = 0`, together with their characterization on the positive cone.
3. **Components of a unit (`UnitComponent`)**: elements `p` with `0 ≤ p ≤ e` and `p ⊓ (e - p) = 0`, component arithmetic via Riesz decomposition (`inf_add_le_add_inf`, `add_inf_le_add_inf`), the `BooleanAlgebra (UnitComponent e)` instance in any Riesz space with a weak unit `e`, and the `CompleteBooleanAlgebra (UnitComponent e)` instance when the ambient space is Dedekind-complete.
4. **Order ideals, regular sublattices, and order density (`OrderIdeal`, `IsRegularSublattice`, `IsOrderDense`)**: solid real linear subspaces with `SetLike`, `AddSubgroupClass`, `SMulMemClass`, and `CompleteLattice (OrderIdeal E)` structure; induced `Lattice`, `IsOrderedAddMonoid`, `PosSMulMono ℝ`, and `ConditionallyCompleteLattice` instances on `(I : OrderIdeal E)` with coercion preservation lemmas; proof that every order ideal is a regular sublattice (`OrderIdeal.isRegularSublattice`) and that any order ideal containing a weak unit is order dense (`OrderIdeal.isOrderDense_of_weakUnit_mem`).
5. **Non-degenerate witnesses**: concrete instantiations of `IsWeakUnit`, a nontrivial strict unit component `⊥ < c < ⊤`, and a proper nonzero `OrderIdeal` on `Fin 2 → ℝ` with unit `e = 1`.

**Main declarations**

- `PaperLib.RieszSpace.eq_zero_of_nsmul_le`, `PaperLib.RieszSpace.eq_zero_of_smul_le`, `PaperLib.RieszSpace.isLUB_image_inf_left`, `PaperLib.RieszSpace.isLUB_image_inf_right`, `PaperLib.RieszSpace.isGLB_image_sup_left`, `PaperLib.RieszSpace.isGLB_image_sup_right`, `PaperLib.RieszSpace.inf_csSup_eq`, `PaperLib.RieszSpace.csSup_inf_eq`, `PaperLib.RieszSpace.inf_ciSup_eq`, `PaperLib.RieszSpace.ciSup_inf_eq`, `PaperLib.RieszSpace.sup_csInf_eq`, `PaperLib.RieszSpace.csInf_sup_eq`, `PaperLib.RieszSpace.sup_ciInf_eq`, `PaperLib.RieszSpace.ciInf_sup_eq`, `PaperLib.RieszSpace.add_csSup_eq`, `PaperLib.RieszSpace.csSup_add_eq`, `PaperLib.RieszSpace.add_csInf_eq`, `PaperLib.RieszSpace.csInf_add_eq`, `PaperLib.RieszSpace.add_ciSup`, `PaperLib.RieszSpace.smul_csSup_of_nonneg`, `PaperLib.RieszSpace.smul_ciSup_of_nonneg`, `PaperLib.RieszSpace.smul_csInf_of_nonneg`, `PaperLib.RieszSpace.smul_ciInf_of_nonneg`
- `PaperLib.RieszSpace.IsWeakUnit`, `PaperLib.RieszSpace.isWeakUnit_iff`, `PaperLib.RieszSpace.IsWeakUnit.inf_eq_zero_iff`, `PaperLib.RieszSpace.IsWeakUnit.eq_zero_of_inf_eq_zero`, `PaperLib.RieszSpace.IsWeakUnit.abs_inf_eq_zero_iff`
- `PaperLib.RieszSpace.inf_add_le_add_inf`, `PaperLib.RieszSpace.add_inf_le_add_inf`, `PaperLib.RieszSpace.UnitComponent`, `PaperLib.RieszSpace.UnitComponent.instBooleanAlgebra`, `PaperLib.RieszSpace.UnitComponent.instCompleteBooleanAlgebra`
- `PaperLib.RieszSpace.OrderIdeal`, `PaperLib.RieszSpace.OrderIdeal.instCompleteLattice`, `PaperLib.RieszSpace.OrderIdeal.instLattice`, `PaperLib.RieszSpace.OrderIdeal.instIsOrderedAddMonoid`, `PaperLib.RieszSpace.OrderIdeal.instPosSMulMono`, `PaperLib.RieszSpace.OrderIdeal.instConditionallyCompleteLattice`, `PaperLib.RieszSpace.IsOrderDense`, `PaperLib.RieszSpace.IsRegularSublattice`, `PaperLib.RieszSpace.OrderIdeal.isRegularSublattice`, `PaperLib.RieszSpace.OrderIdeal.isOrderDense_of_weakUnit_mem`
- `PaperLib.RieszSpace.instIsWeakUnitOneFinTwo`, `PaperLib.RieszSpace.finTwoFirstComponent`, `PaperLib.RieszSpace.bot_lt_finTwoFirstComponent`, `PaperLib.RieszSpace.finTwoFirstComponent_lt_top`, `PaperLib.RieszSpace.finTwoFirstIdeal`, `PaperLib.RieszSpace.bot_lt_finTwoFirstIdeal`, `PaperLib.RieszSpace.finTwoFirstIdeal_lt_top`

**Literature-linked results**

- *theorem, close match* — Archimedean property, infinite lattice distributivity, component projection calculus, and order-ideal structural theorems in Dedekind-complete Riesz spaces. (112 declarations; Kuo, Labuschagne & Watson 2004; Watson 2008)

**Sources**: [Schaefer 1974](https://doi.org/10.1007/978-3-642-65970-6), *Banach Lattices and Positive Operators*; [Zaanen 1983](https://doi.org/10.1016/s0924-6509(08)x7015-1), *Riesz Spaces II*; [Kuo, Labuschagne & Watson 2004](https://doi.org/10.1016/j.jmaa.2004.08.050), *Conditional expectations on Riesz spaces*; [Watson 2008](https://doi.org/10.1007/s11117-008-2239-2), *An Andô-Douglas type theorem in Riesz spaces with a conditional expectation*


### Conditional Expectations and Filtrations on Dedekind-Complete Riesz Spaces

`PaperLib.Analysis.BanachLattice.RieszSpace.ConditionalExpectation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachLattice/RieszSpace/ConditionalExpectation.lean) · 20 public theorems · 6 definitions · 603 lines

This module introduces the foundational interfaces for conditional expectation operators, conditional Riesz triples, and filtrations on Dedekind-complete real Riesz spaces:

1. **Order continuity on directed sets**:
- `PaperLib.RieszSpace.isLUB_of_directedOn_of_isOrderContinuous`, `PaperLib.RieszSpace.isGLB_of_directedOn_of_isOrderContinuous`.
2. **Conditional expectation operators and conditional Riesz triples**:
- `PaperLib.RieszSpace.IsConditionalExpectation`: strictly positive, order-continuous real-linear projection `F : E →ₗ[ℝ] E` fixing a weak order unit `e`.
- `PaperLib.RieszSpace.ConditionalRieszTriple`: bundled triple `(E, e, F)` with `IsWeakUnit e` and `IsConditionalExpectation e F`.
- Automatic Dedekind completeness and lattice closure of `LinearMap.range F` (`IsConditionalExpectation.sSup_mem_range`, `IsConditionalExpectation.sInf_mem_range`, `sup_mem_range`, `inf_mem_range`, `abs_mem_range`, `posPart_mem_range`, `negPart_mem_range`).
3. **Filtrations**:
- `PaperLib.RieszSpace.ConditionalFiltration`: preordered family of conditional expectations `(F_i)` on `(E, e)` satisfying the tower laws `F_i ∘ F_j = F_j ∘ F_i = F_i` for `i ≤ j`, with monotonicity of ranges `LinearMap.range (F i) ≤ LinearMap.range (F j)`.
4. **Non-degenerate concrete witnesses**:
- Coordinate-averaging conditional expectation `PaperLib.RieszSpace.finTwoAvgCondExp` on `Fin 2 → ℝ` and a three-level dyadic filtration `PaperLib.RieszSpace.finFourDyadicFiltration` on `Fin 4 → ℝ`.

**Main declarations**

- `PaperLib.RieszSpace.isLUB_of_directedOn_of_isOrderContinuous`, `PaperLib.RieszSpace.isGLB_of_directedOn_of_isOrderContinuous`
- `PaperLib.RieszSpace.IsConditionalExpectation`, `PaperLib.RieszSpace.ConditionalRieszTriple`, `PaperLib.RieszSpace.IsConditionalExpectation.mono`, `PaperLib.RieszSpace.IsConditionalExpectation.abs_map_le`, `PaperLib.RieszSpace.IsConditionalExpectation.sSup_mem_range`, `PaperLib.RieszSpace.IsConditionalExpectation.sInf_mem_range`
- `PaperLib.RieszSpace.ConditionalFiltration`, `PaperLib.RieszSpace.ConditionalFiltration.range_mono`
- `PaperLib.RieszSpace.finTwoAvgCondExp`, `PaperLib.RieszSpace.isConditionalExpectation_finTwoAvgCondExp`, `PaperLib.RieszSpace.finTwoAvgCondExp_nontrivial`, `PaperLib.RieszSpace.finFourDyadicFiltration`

**Literature-linked results**

- *theorem, close match* — Order continuity on upward/downward directed sets, averaging identities, and projection range invariance for Riesz-space conditional expectations. (20 declarations; Kuo, Labuschagne & Watson 2004; Watson 2008)

**Sources**: [Aliprantis & Burkinshaw 2006](https://doi.org/10.1007/978-1-4020-5008-4), *Positive Operators*; [Zaanen 1997](https://doi.org/10.1007/978-3-642-60637-3), *Introduction to Operator Theory in Riesz Spaces*; [Kuo, Labuschagne & Watson 2004](https://doi.org/10.1016/j.jmaa.2004.08.050), *Conditional expectations on Riesz spaces*; [Watson 2008](https://doi.org/10.1007/s11117-008-2239-2), *An Andô-Douglas type theorem in Riesz spaces with a conditional expectation*


### Functional Calculus and Algebraic Closure of Conditional Expectation Range

`PaperLib.Analysis.BanachLattice.RieszSpace.ConditionalExpectationCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachLattice/RieszSpace/ConditionalExpectationCalculus.lean) · 6 public theorems · 0 definitions · 1,029 lines

This module develops the functional calculus and algebraic closure properties on the extended range `PaperLib.RieszSpace.condExpRange` of a conditional expectation operator `F : E →ₗ[ℝ] E` in the universal completion `PaperLib.RieszSpace.UniversalCompletion E`:

- **Principal band units**: `PaperLib.RieszSpace.extendedContinuousPrincipalBandUnit_mem_condExpRange` shows that `1 ⊓ (⨆ n : ℕ, n • h⁺)` lies in `PaperLib.RieszSpace.condExpRange e F hF`.
- **Component multiplication**: `PaperLib.RieszSpace.condExpRange_mul_mem_of_component` shows that if `p` is a unit component in `PaperLib.RieszSpace.condExpRange e F hF` and `u ∈ condExpRange e F hF`, then `p * u ∈ condExpRange e F hF`.
- **Continuous functional calculus and algebraic operations**: `PaperLib.RieszSpace.condExpRange_compReal_mem` shows closure of `PaperLib.RieszSpace.condExpRange e F hF` under `ExtendedContinuous.compReal φ` for any continuous `φ : ℝ → ℝ`, yielding closure under multiplication (`PaperLib.RieszSpace.condExpRange_mul_mem`), truncated reciprocals (`PaperLib.RieszSpace.condExpRange_invOfGeOne_mem`), and positive real powers (`PaperLib.RieszSpace.condExpRange_rpowPos_mem`).

**Main declarations**

- `PaperLib.RieszSpace.extendedContinuousPrincipalBandUnit_mem_condExpRange`
- `PaperLib.RieszSpace.condExpRange_mul_mem_of_component`
- `PaperLib.RieszSpace.condExpRange_compReal_mem`
- `PaperLib.RieszSpace.condExpRange_mul_mem`
- `PaperLib.RieszSpace.condExpRange_invOfGeOne_mem`
- `PaperLib.RieszSpace.condExpRange_rpowPos_mem`

**Literature-linked results**

- *theorem, close match* — f-algebra functional calculus and algebraic/lattice subalgebra closure of extended conditional expectation ranges in the universal completion. (6 declarations; Kuo, Labuschagne & Watson 2004; Watson 2008)

**Sources**: [Zaanen 1997](https://doi.org/10.1007/978-3-642-60637-3), *Introduction to Operator Theory in Riesz Spaces*; [Meyer-Nieberg 1991](https://doi.org/10.1007/978-3-642-76724-1), *Banach Lattices*; [Kuo, Labuschagne & Watson 2004](https://doi.org/10.1016/j.jmaa.2004.08.050), *Conditional expectations on Riesz spaces*; [Watson 2008](https://doi.org/10.1007/s11117-008-2239-2), *An Andô-Douglas type theorem in Riesz spaces with a conditional expectation*


### Extended Continuous Functions `C^∞(K)` on Extremally Disconnected Spaces

`PaperLib.Analysis.BanachLattice.RieszSpace.ExtendedContinuous` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachLattice/RieszSpace/ExtendedContinuous.lean) · 120 public theorems · 15 definitions · 1,420 lines

This module develops extended-real-valued continuous functions `C^∞(K)` on a topological space `K` and the Dedekind-complete Riesz algebra structure when `K` is extremally disconnected, proved under standard Lean axioms:

1. **Complete lattice `C(K, EReal)`**: Under `[ExtremallyDisconnected K]`, any `S : Set C(K, EReal)` has a continuous supremum via `C_t = closure (⋃ f ∈ S, {ω | (t : EReal) < f ω})` and infimum via `-(sSup (Neg.neg '' S))`, reusing `ContinuousMap.instLattice` without diamonds, with `(⨆ f ∈ S, f ω) ≤ (sSup S) ω` everywhere and equality on a residual set.
2. **Dense continuous extension (`PaperLib.ContinuousMap.extendFromDense`)**: Every continuous `EReal`-valued map on a dense subset `U ⊆ K` extends uniquely to `C(K, EReal)`.
3. **Extended continuous functions `PaperLib.ExtendedContinuous K` (`C^∞(K)`)**: Continuous maps `K → EReal` finite on a dense open locus, carrying `CommRing`, `Module ℝ`, `Lattice`, `IsOrderedRing`, `IsOrderedModule ℝ`, and `ConditionallyCompleteLattice`, together with `ofDenseRealFun`, `ofContinuousMap`, clopen `indicator` (and global `mul_indicator_apply`), `compReal`, `compPiReal`, and `isLUB_compPiReal_of_monotone`.
4. **Non-vacuity and separation witnesses**: Nontriviality of `ExtendedContinuous (Fin 2)` and an unbounded element of `ExtendedContinuous (StoneCech ℕ)` attaining `⊤`.

**Main definitions**

- `PaperLib.ContinuousMap.erealCutSet`, `PaperLib.ContinuousMap.erealSupFun`, `PaperLib.ContinuousMap.erealSup`, `PaperLib.ContinuousMap.instCompleteLatticeEReal`, `PaperLib.ContinuousMap.extendFromDense`
- `PaperLib.ExtendedContinuous`, `PaperLib.ExtendedContinuous.instFunLike`, `PaperLib.ExtendedContinuous.instContinuousMapClass`, `PaperLib.ExtendedContinuous.finiteLocus`, `PaperLib.ExtendedContinuous.instPartialOrder`, `PaperLib.ExtendedContinuous.instLattice`, `PaperLib.ExtendedContinuous.instZero`, `PaperLib.ExtendedContinuous.instOne`, `PaperLib.ExtendedContinuous.instNeg`, `PaperLib.ExtendedContinuous.indicator`, `PaperLib.ExtendedContinuous.ofDenseRealFun`, `PaperLib.ExtendedContinuous.liftBinaryReal`, `PaperLib.ExtendedContinuous.instCommRing`, `PaperLib.ExtendedContinuous.compReal`, `PaperLib.ExtendedContinuous.instModuleReal`, `PaperLib.ExtendedContinuous.instIsOrderedRing`, `PaperLib.ExtendedContinuous.instIsOrderedModuleReal`, `PaperLib.ExtendedContinuous.instConditionallyCompleteLattice`, `PaperLib.ExtendedContinuous.ofContinuousMap`, `PaperLib.ExtendedContinuous.ofContinuousMapLinear`, `PaperLib.ExtendedContinuous.compPiReal`, `PaperLib.ExtendedContinuous.instExtremallyDisconnectedStoneCech`, `PaperLib.ExtendedContinuous.stoneCechNatUnbounded`

**Main results**

- `PaperLib.ContinuousMap.ereal_isLUB_of_eventually_residual`, `PaperLib.ContinuousMap.eventually_residual_ereal_sSup_apply`, `PaperLib.ContinuousMap.eventually_residual_ereal_sInf_apply`, `PaperLib.ContinuousMap.extendFromDense_apply_mem`, `PaperLib.ContinuousMap.extendFromDense_unique`, `PaperLib.ContinuousMap.extendFromDense_mono`
- `PaperLib.ExtendedContinuous.isOpen_finiteLocus`, `PaperLib.ExtendedContinuous.dense_finiteLocus`, `PaperLib.ExtendedContinuous.ext_on_dense`, `PaperLib.ExtendedContinuous.ext_on_residual`, `PaperLib.ExtendedContinuous.le_of_dense`, `PaperLib.ExtendedContinuous.le_of_residual`, `PaperLib.ExtendedContinuous.ofDenseRealFun_apply_of_mem`, `PaperLib.ExtendedContinuous.subset_finiteLocus_ofDenseRealFun`, `PaperLib.ExtendedContinuous.coe_sSup_of_bddAbove`, `PaperLib.ExtendedContinuous.coe_sInf_of_bddBelow`, `PaperLib.ExtendedContinuous.eventually_residual_csSup_apply`, `PaperLib.ExtendedContinuous.eventually_residual_csInf_apply`, `PaperLib.ExtendedContinuous.mul_indicator_apply`, `PaperLib.ExtendedContinuous.isLUB_compPiReal_of_monotone`, `PaperLib.ExtendedContinuous.not_bounded_stoneCechNatUnbounded`, `PaperLib.ExtendedContinuous.exists_unbounded_stoneCech`, `PaperLib.ExtendedContinuous.exists_stoneCechNatUnbounded_eq_top`
- `PaperLib.extendedContinuous_fin_two_nontrivial`, `PaperLib.exists_extendedContinuous_eq_top`

**Literature-linked results**

- *theorem, close match* — Dedekind-complete Riesz space, lattice group, and commutative unital f-algebra structure on C^infty(K). (120 declarations; Zaanen 1983; Kuo, Labuschagne & Watson 2004)
- *theorem, close match* — Continuous extension of real functions from dense open subsets to EReal-valued functions on Stonean spaces and vector-lattice and ring laws on C_infinity(K). (35 declarations; Bernau 1965)

**Sources**: [Zaanen 1983](https://doi.org/10.1016/s0924-6509(08)x7015-1), *Riesz Spaces II*; [Fremlin 1974](https://doi.org/10.1017/cbo9780511897207), *Topological Riesz Spaces and Measure Theory*; [Zaanen 1983](https://doi.org/10.1016/s1385-7258(83)80020-1), *The universal completion of an Archimedean Riesz space*; [Kuo, Labuschagne & Watson 2004](https://doi.org/10.1016/j.jmaa.2004.08.050), *Conditional expectations on Riesz spaces*; [Henriksen & Johnson 1961](https://doi.org/10.4064/fm-50-1-73-94), *On the structure of a class of archimedean lattice-ordered algebras*; [Bernau 1965](https://doi.org/10.1112/plms/s3-15.1.599), *Unique Representation of Archimedean Lattice Groups and Normal Archimedean Lattice Rings*; [Vulikh 1967](https://openalex.org/W1604218605), *Introduction to the Theory of Partially Ordered Spaces*


### $f$-Algebra Functional Calculus and Lateral Completeness on `ExtendedContinuous K`

`PaperLib.Analysis.BanachLattice.RieszSpace.ExtendedContinuousCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachLattice/RieszSpace/ExtendedContinuousCalculus.lean) · 38 public theorems · 5 definitions · 855 lines

This module develops the Archimedean property of Dedekind-complete lattice groups, the semiprime $f$-algebra calculus, continuous functional calculus, order continuity, principal band unit projections, and lateral/universal completeness of `ExtendedContinuous K` (`C^∞(K)`) for any extremally disconnected topological space `K`:

1. **Archimedean property of Dedekind-complete lattice groups**: `PaperLib.RieszSpace.isArchimedeanLatticeGroup_of_conditionallyComplete` derives `IsArchimedeanLatticeGroup E` from `ConditionallyCompleteLattice E` via `PaperLib.RieszSpace.eq_zero_of_nsmul_le`.
2. **$f$-algebra and functional calculus on `ExtendedContinuous K`**:
- `extendedContinuous_isFAlgebra`, `extendedContinuous_isSemiprimeFAlgebra`, `extendedContinuous_mul_eq_sup_mul_inf`, `extendedContinuous_inf_eq_zero_of_mul_eq_zero`, `extendedContinuous_mul_posPart`, and `extendedContinuous_mul_negPart`.
- Reciprocals of elements bounded below by `1` (`extendedContinuousInvOfGeOne`) and positive real powers (`extendedContinuousRpowPos`) via `ExtendedContinuous.compReal`.
- Order-continuity of real functional calculus (`extendedContinuous_compReal_isLUB`), upward truncation (`extendedContinuous_isLUB_truncate_nat`), order-continuity of multiplication by nonnegative elements (`extendedContinuous_mul_isLUB_of_nonneg`), and principal band unit projections (`extendedContinuousPrincipalBandUnit`).
3. **Lateral and universal completeness of `ExtendedContinuous K`**: `extendedContinuous_isLaterallyComplete` and `extendedContinuous_isUniversallyComplete` prove that every nonempty pairwise disjoint subset of the positive cone has a supremum in `ExtendedContinuous K`.

**Main declarations**

- `PaperLib.RieszSpace.isArchimedeanLatticeGroup_of_conditionallyComplete`
- `PaperLib.RieszSpace.extendedContinuous_isFAlgebra`, `PaperLib.RieszSpace.extendedContinuous_isSemiprimeFAlgebra`, `PaperLib.RieszSpace.extendedContinuous_mul_eq_sup_mul_inf`, `PaperLib.RieszSpace.extendedContinuous_inf_eq_zero_of_mul_eq_zero`, `PaperLib.RieszSpace.extendedContinuous_mul_posPart`, `PaperLib.RieszSpace.extendedContinuous_mul_negPart`
- `PaperLib.RieszSpace.extendedContinuousInvOfGeOne`, `PaperLib.RieszSpace.extendedContinuousRpowPos`, `PaperLib.RieszSpace.extendedContinuous_compReal_isLUB`, `PaperLib.RieszSpace.extendedContinuous_isLUB_truncate_nat`, `PaperLib.RieszSpace.extendedContinuous_mul_isLUB_of_nonneg`, `PaperLib.RieszSpace.extendedContinuousPrincipalBandUnit`, `PaperLib.RieszSpace.extendedContinuous_isLaterallyComplete`, `PaperLib.RieszSpace.extendedContinuous_isUniversallyComplete`

**Literature-linked results**

- *theorem, close match* — Semiprime f-algebra calculus, continuous functional calculus, order continuity, and lateral completeness of C^infty(K). (38 declarations; Zaanen 1983; Watson 2008)

**Sources**: [Zaanen 1983](https://doi.org/10.1016/s0924-6509(08)x7015-1), *Riesz Spaces II*; [Aliprantis & Burkinshaw 2003](https://doi.org/10.1090/surv/105), *Locally Solid Riesz Spaces with Applications to Economics*; [Zaanen 1983](https://doi.org/10.1016/s1385-7258(83)80020-1), *The universal completion of an Archimedean Riesz space*; [Watson 2008](https://doi.org/10.1007/s11117-008-2239-2), *An Andô-Douglas type theorem in Riesz spaces with a conditional expectation*


### Natural Domain and Unique Extension of a Conditional Expectation

`PaperLib.Analysis.BanachLattice.RieszSpace.NaturalDomain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachLattice/RieszSpace/NaturalDomain.lean) · 56 public theorems · 7 definitions · 1,271 lines

This module constructs the canonical natural domain `L¹(F)` (`PaperLib.RieszSpace.condExpDomain e F`) inside the universal completion `Eᵘ` (`PaperLib.RieszSpace.UniversalCompletion E`) of a Dedekind-complete real Riesz space `E` with weak order unit `e`, extends any conditional expectation `F : E →ₗ[ℝ] E` uniquely to `PaperLib.RieszSpace.condExpExt` on `L¹(F)`, and establishes Dedekind completeness and lateral completeness of the extended range `R(F̂)`.

**Main declarations**

- `PaperLib.RieszSpace.condExpPosDomain`, `PaperLib.RieszSpace.condExpPosExtFun`
- `PaperLib.RieszSpace.condExpDomain`, `PaperLib.RieszSpace.condExpExtFun`, `PaperLib.RieszSpace.condExpExt`, `PaperLib.RieszSpace.condExpExtTriple`, `PaperLib.RieszSpace.condExpPosDomain_sSup_of_disjoint_bdd`
- `PaperLib.RieszSpace.condExpRange`, `PaperLib.RieszSpace.condExpRange_sSup_mem`, `PaperLib.RieszSpace.condExpRange_sInf_mem`, `PaperLib.RieszSpace.condExpRange_sSup_mem_of_disjoint`

**Literature-linked results**

- *theorem, close match* — Order-ideal natural domain completeness, unique order-continuous extension of F to L1(F), and range invariance. (56 declarations; Kuo, Labuschagne & Watson 2004; Watson 2008)

**Sources**: [Aliprantis & Burkinshaw 2006](https://doi.org/10.1007/978-1-4020-5008-4), *Positive Operators*; [Zaanen 1997](https://doi.org/10.1007/978-3-642-60637-3), *Introduction to Operator Theory in Riesz Spaces*; [Kuo, Labuschagne & Watson 2004](https://doi.org/10.1016/j.jmaa.2004.08.050), *Conditional expectations on Riesz spaces*; [Watson 2008](https://doi.org/10.1007/s11117-008-2239-2), *An Andô-Douglas type theorem in Riesz spaces with a conditional expectation*


### Canonical Universal Completion and Order-Ideal Embedding for Dedekind-Complete Riesz Spaces

`PaperLib.Analysis.BanachLattice.RieszSpace.UniversalCompletion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachLattice/RieszSpace/UniversalCompletion.lean) · 23 public theorems · 4 definitions · 1,056 lines

This module constructs the canonical universal completion and order-ideal embedding of any Dedekind-complete real Riesz space admitting a weak order unit:

1. **Canonical universal completion and weak-unit embedding**:
- `UniversalCompletion E := ExtendedContinuous (VectorLattice.OgasawaraSpace E)`, which is both Dedekind complete and laterally complete (`universalCompletion_isUniversallyComplete`).
- For a weak unit `e`, `principalBandElem_eq_top_of_isWeakUnit` and `dense_localDomain_of_isWeakUnit` yield the canonical real-linear Riesz embedding `universalEmbedding e : E →ₗ[ℝ] UniversalCompletion E`, sending `e` to `1` and band projections of `e` to clopen indicators (`universalEmbedding_bandProj_unit`).
2. **Order-continuity, order density, and the order-ideal theorem**:
- Order-continuity (`universalEmbedding_isLUB`, `universalEmbedding_isGLB`), truncation membership (`truncate_mem_range_universalEmbedding`), and the Maeda–Ogasawara order-ideal theorem (`mem_range_universalEmbedding_of_abs_le`, `universalEmbeddingOrderIdeal`, `range_universalEmbedding_isOrderDense`).
3. **Non-degenerate concrete witnesses**: instantiations on `ℝ` with unit `1` and `Fin 2 → ℝ` with unit `1`.

**Main declarations**

- `PaperLib.RieszSpace.UniversalCompletion`, `PaperLib.RieszSpace.universalCompletion_isLaterallyComplete`, `PaperLib.RieszSpace.universalCompletion_isUniversallyComplete`, `PaperLib.RieszSpace.principalBandElem_eq_top_of_isWeakUnit`, `PaperLib.RieszSpace.dense_localDomain_of_isWeakUnit`, `PaperLib.RieszSpace.universalEmbedding`, `PaperLib.RieszSpace.universalEmbedding_unit`, `PaperLib.RieszSpace.universalEmbedding_sup`, `PaperLib.RieszSpace.universalEmbedding_inf`, `PaperLib.RieszSpace.universalEmbedding_abs`, `PaperLib.RieszSpace.universalEmbedding_posPart`, `PaperLib.RieszSpace.universalEmbedding_negPart`, `PaperLib.RieszSpace.universalEmbedding_le_iff`, `PaperLib.RieszSpace.universalEmbedding_injective`, `PaperLib.RieszSpace.universalEmbedding_bandProj_unit`, `PaperLib.RieszSpace.universalEmbedding_isLUB`, `PaperLib.RieszSpace.universalEmbedding_isGLB`, `PaperLib.RieszSpace.truncate_mem_range_universalEmbedding`, `PaperLib.RieszSpace.mem_range_universalEmbedding_of_abs_le`, `PaperLib.RieszSpace.range_universalEmbedding_isOrderDense`, `PaperLib.RieszSpace.universalEmbeddingOrderIdeal`
- Concrete witnesses: `PaperLib.RieszSpace.universalEmbedding_real_bijective`, `PaperLib.RieszSpace.universalEmbedding_fin_two_nontrivial_bandProj`

**Literature-linked results**

- *theorem, close match* — Ogasawara-Maeda-Vulikh representation embedding any Dedekind-complete Riesz space with weak unit as an order-dense ideal of its universal completion. (23 declarations; Zaanen 1983; Kuo, Labuschagne & Watson 2004)

**Sources**: [Zaanen 1983](https://doi.org/10.1016/s0924-6509(08)x7015-1), *Riesz Spaces II*; [Fremlin 1974](https://doi.org/10.1017/cbo9780511897207), *Topological Riesz Spaces and Measure Theory*; [Zaanen 1983](https://doi.org/10.1016/s1385-7258(83)80020-1), *The universal completion of an Archimedean Riesz space*; [Kuo, Labuschagne & Watson 2004](https://doi.org/10.1016/j.jmaa.2004.08.050), *Conditional expectations on Riesz spaces*


