# Star Algebra

Area `PaperLib.Analysis.StarAlgebra` of DeepMind's PaperLib: 14 modules, 647 public theorems, 115 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AdmissibleGNS/Basic` | 54 | Hilbert-Admissible Positive Functionals, Polarization, and GNS Uniqueness |
| `AdmissibleGNS/Irreducibility` | 14 | Segal's Pure-Functional Irreducibility Equivalence and Matrix Witnesses |
| `AdmissibleGNS/RadonNikodym` | 29 | GNS Commutant, Hereditary Admissibility, and Sakai–Radon–Nikodym Order Isomorphism |
| `AutomaticInvolution` | 43 | Automatic Involution Continuity on Semisimple Banach `⋆`-Algebras and Jacobson Quotients |
| `CStarSeminorm` | 119 | C⋆-seminorms, enveloping C⋆-completions, and spectral contractivity |
| `CharacterGenerating` | 17 | Touré–Schulz–Brits Character-Generating Theorem for Unital Hermitian Banach `⋆`-Algebras |
| `DerivationInverse` | 105 | Closed Symmetric Derivations, Higher-Order Domains, and Inverse-Closedness |
| `EnvelopingGNS` | 59 | Dixmier–Raikov Duality, the Universal GNS Representation, and Gelfand–Naimark |
| `FordSqrt` | 46 | Pták's Spectral Auxiliary Function and Ford's Square-Root Theorem |
| `Hulanicki` | 31 | Hulanicki's Lemma for Symmetric Banach `⋆`-Algebras |
| `LieTrotter` | 8 | Lie–Trotter Formula and Identity Component of Banach Algebras |
| `PositiveSquareRoot` | 30 | Commutative Bicommutant and Unconditional Positive Square Roots |
| `ShiraliFord` | 28 | Shirali–Ford Theorem, Spectral Order, and Pták `C⋆`-Seminorm |
| `SymmetricBanach` | 64 | Hermitian and Symmetric Banach `⋆`-Algebras and Raikov–Pták Theory |

### Hilbert-Admissible Positive Functionals, Polarization, and GNS Uniqueness

`PaperLib.Analysis.StarAlgebra.AdmissibleGNS.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/StarAlgebra/AdmissibleGNS/Basic.lean) · 54 public theorems · 11 definitions · 637 lines

Extending `TauCeti.Analysis.StarAlgebra.GNS.Basic` and `TauCeti.Analysis.StarAlgebra.GNS.Bounded`, this module develops convex-cone operations (`conj`) and square domination (`le_def`) on `TauCeti.StarPositiveFunctional`, non-unital failure of antisymmetry (`ZeroMulComplex`) versus unital polarization (`four_smul_eq_sum_star_mul_self`, `ext_star_mul_self`, `norm_apply_sq_le`, `apply_one_nonneg`), Hilbert admissibility (`IsAdmissible`, `IsAdmissibleQuasiState`, `IsAdmissibleState`) with the unbounded moment witness `geomStarPositiveFunctional` on `TauCeti.StarPolynomial ℂ Unit`, and unitary uniqueness of cyclic bounded GNS realizations (`gnsUnitaryEquiv`, `existsUnique_gnsUnitaryEquiv`).

**Main declarations**

- `TauCeti.StarPositiveFunctional.conj`, `TauCeti.StarPositiveFunctional.ZeroMulComplex`, `TauCeti.StarPositiveFunctional.four_smul_eq_sum_star_mul_self`, `TauCeti.StarPositiveFunctional.ext_star_mul_self`, `TauCeti.StarPositiveFunctional.norm_apply_sq_le`: cone, compression, order, and polarization.
- `TauCeti.StarPositiveFunctional.IsAdmissible`, `TauCeti.StarPositiveFunctional.IsAdmissibleState`, `TauCeti.StarPositiveFunctional.IsAdmissibleQuasiState`, `TauCeti.StarPositiveFunctional.IsPure`, `TauCeti.StarPositiveFunctional.geomStarPositiveFunctional`: admissibility, states, purity, and separation on `TauCeti.StarPolynomial ℂ Unit`.
- `TauCeti.StarPositiveFunctional.gnsUnitaryEquiv`, `TauCeti.StarPositiveFunctional.existsUnique_gnsUnitaryEquiv`: unitary uniqueness of GNS.

**Literature-linked results**

- *theorem, close match* — Positive functional cone order, conjugation identities, and inadmissibility counterexamples. (27 declarations; Segal 1947; Dales 2001)
- *theorem, close match* — Polarization identity, Cauchy-Schwarz admissibility characterizations, cone closure, and GNS unitary uniqueness. (27 declarations; Segal 1947; Palmer 2001)

**Sources**: [Bratteli & Robinson 1997](https://doi.org/10.1007/978-3-662-03444-6), *Operator Algebras and Quantum Statistical Mechanics*; [Takesaki 2003](https://doi.org/10.1007/978-3-662-10451-4), *Theory of Operator Algebras II*; [Segal 1947](https://doi.org/10.1090/s0002-9904-1947-08742-5), *Irreducible representations of operator algebras*; [Dales 2001](https://doi.org/10.1093/oso/9780198500131.001.0001), *Banach Algebras and Automatic Continuity*; [Palmer 2001](https://doi.org/10.1017/cbo9780511574757), *Banach Algebras and the General Theory of *-Algebras*


### Segal's Pure-Functional Irreducibility Equivalence and Matrix Witnesses

`PaperLib.Analysis.StarAlgebra.AdmissibleGNS.Irreducibility` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/StarAlgebra/AdmissibleGNS/Irreducibility.lean) · 14 public theorems · 2 definitions · 429 lines

Building on `PaperLib.Analysis.StarAlgebra.AdmissibleGNS.RadonNikodym`, this module proves Segal's three-way equivalence (`IsAdmissible.tfae_isPure`) for a nonzero Hilbert-admissible positive functional `φ` on a unital complex $*$-algebra: purity (`φ.IsPure`), triviality of the GNS commutant (`φ.gnsCommutant hφ = Set.range (algebraMap ℂ _)`), and topological irreducibility of `φ.boundedRepresentation hφ`.

**Main declarations**

- `TauCeti.StarPositiveFunctional.hilbertCyclicVector_ne_zero_of_ne_zero`, `TauCeti.StarPositiveFunctional.nontrivial_hilbertGNS_of_ne_zero`: nontriviality of the GNS Hilbert space for a nonzero positive functional.
- `TauCeti.StarPositiveFunctional.IsAdmissible.tfae_isPure`, `TauCeti.StarPositiveFunctional.IsAdmissible.isPure_iff_gnsCommutant_eq_range_algebraMap`, `TauCeti.StarPositiveFunctional.IsAdmissible.isPure_iff_forall_isClosed_invariant`: Segal's pure-functional irreducibility equivalence and its pairwise corollaries.
- `TauCeti.StarPositiveFunctional.isAdmissible_of_finiteDimensional`: automatic admissibility in finite dimensions.
- `TauCeti.StarPositiveFunctional.matrixVecZeroFunctional`, `TauCeti.StarPositiveFunctional.isPure_matrixVecZeroFunctional`, `TauCeti.StarPositiveFunctional.matrixNormTraceFunctional`, `TauCeti.StarPositiveFunctional.not_isPure_matrixNormTraceFunctional`: pure and faithful impure admissible states on $M_2(\mathbb{C})$.

**Literature-linked results**

- *theorem, close match* — Finite-dimensional admissibility and separating pure/non-pure matrix algebra witnesses. (8 declarations; Segal 1947; Shultz 1982)
- *theorem, close match* — Segal's three-way equivalence between purity, scalar GNS commutant, and topological irreducibility. (6 declarations; Segal 1947; Shultz 1982)

**Sources**: [Bratteli & Robinson 1997](https://doi.org/10.1007/978-3-662-03444-6), *Operator Algebras and Quantum Statistical Mechanics*; [Arveson 1976](https://doi.org/10.1007/978-1-4612-6371-5), *An Invitation to C*-Algebras*; [Segal 1947](https://doi.org/10.1090/s0002-9904-1947-08742-5), *Irreducible representations of operator algebras*; [Shultz 1982](https://doi.org/10.1007/bf01961237), *Pure states as a dual object for C*-algebras*


### GNS Commutant, Hereditary Admissibility, and Sakai–Radon–Nikodym Order Isomorphism

`PaperLib.Analysis.StarAlgebra.AdmissibleGNS.RadonNikodym` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/StarAlgebra/AdmissibleGNS/RadonNikodym.lean) · 29 public theorems · 4 definitions · 378 lines

For a Hilbert-admissible positive linear functional `φ` on a unital complex $*$-algebra `A`, this module constructs the GNS commutant `φ.gnsCommutant hφ` (closed under algebraic operations, adjoints, and continuous functional calculus `cfc` / `CFC.sqrt`), the forward functional map `φ.functionalOfCommutant hφ`, and the inverse Radon–Nikodym operator `φ.radonNikodymOperator ψ` for dominated functionals `ψ ≤ φ`.

**Main declarations**

- `TauCeti.StarPositiveFunctional.gnsCommutant`, `TauCeti.StarPositiveFunctional.cfc_mem_gnsCommutant`, `TauCeti.StarPositiveFunctional.sqrt_mem_gnsCommutant`: the GNS commutant and its closure under adjoints and continuous functional calculus.
- `TauCeti.StarPositiveFunctional.functionalOfCommutant`, `TauCeti.StarPositiveFunctional.radonNikodymOperator`: forward and backward Radon–Nikodym maps.
- `TauCeti.StarPositiveFunctional.IsAdmissible.of_le`, `TauCeti.StarPositiveFunctional.norm_boundedRepresentation_le_of_le`: automatic hereditary admissibility and GNS norm contraction under domination.
- `TauCeti.StarPositiveFunctional.commutantUnitIntervalOrderIso`: Sakai–Radon–Nikodym order isomorphism between the unit interval of the GNS commutant and dominated positive functionals.

**Literature-linked results**

- *theorem, close match* — Weakly closed C*-subalgebra and functional calculus closure properties of the GNS commutant. (15 declarations; Araki 1974)
- *theorem, close match* — Hereditary admissibility under majorization and the Sakai-Radon-Nikodym order isomorphism with [0, I] in the commutant. (14 declarations; Araki 1974; Palmer 2001)

**Sources**: [Takesaki 2003](https://doi.org/10.1007/978-3-662-10451-4), *Theory of Operator Algebras II*; [Kadison & Ringrose 1992](https://doi.org/10.1007/978-1-4612-2968-1), *Fundamentals of the Theory of Operator Algebras*; [Araki 1974](https://doi.org/10.2140/pjm.1974.50.309), *Some properties of modular conjugation operator of von Neumann algebras and a non-commutative Radon-Nikodym theorem with a chain rule*; [Palmer 2001](https://doi.org/10.1017/cbo9780511574757), *Banach Algebras and the General Theory of *-Algebras*


### Automatic Involution Continuity on Semisimple Banach `⋆`-Algebras and Jacobson Quotients

`PaperLib.Analysis.StarAlgebra.AutomaticInvolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/StarAlgebra/AutomaticInvolution.lean) · 43 public theorems · 7 definitions · 684 lines

This module establishes Johnson's automatic continuity of the involution on semisimple unital complex Banach `⋆`-algebras and transfers spectra and Hermiticity to `A ⧸ rad(A)`:

1. **Conjugate-opposite Banach algebra** (`StarAlgebra.ConjOpposite`): `B` with reversed multiplication `x * y = op (y.unop * x.unop)` and conjugate scalar action `c • x = op ((star c) • x.unop)`.
2. **Automatic continuity of `star` on semisimple Banach `⋆`-algebras** (`StarAlgebra.star_mem_jacobson_iff`, `StarAlgebra.continuousStar_of_jacobson_eq_bot`).
3. **Jacobson quotient Banach `⋆`-algebra** (`StarAlgebra.JacobsonQuotient`, `StarAlgebra.JacobsonQuotient.mkStarAlgHom`, `StarAlgebra.JacobsonQuotient.spectrum_mkRingHom_eq`), preserving spectra and Hermiticity while possessing a continuous involution.
4. **Unconditional Pták spectral radius inequality** (`StarAlgebra.IsHermitianStarAlgebra.norm_le_ptakRadius_of_mem_spectrum`, `StarAlgebra.IsHermitianStarAlgebra.spectralRadius_le_ofReal_ptakRadius`) without `[ContinuousStar A]`.

**Public declarations** (extracted from source; the module docstring lists none)

`ConjOpposite`, `unop_zero`, `unop_add`, `unop_neg`, `unop_sub`, `unop_one`, `unop_mul`, `norm_def`, `unop_smul`, `unop_algebraMap`, `starConjAlgHom`, `unop_starConjAlgHom`, `starConjAlgHom_surjective`, `jacobson_eq_bot_of_jacobson_eq_bot`, `star_mem_jacobson_iff`, `continuousStar_of_jacobson_eq_bot`, `JacobsonQuotient`, `toQuotient_zero`, `toQuotient_add`, `toQuotient_neg`, `toQuotient_sub`, `toQuotient_one`, `toQuotient_mul`, `mkRingHom`, `toQuotient_mkRingHom`, `mkRingHom_surjective`, `mkRingHom_eq_zero_iff`, `mkRingHom_eq_iff`, `isUnit_mkRingHom_iff`, `jacobson_eq_bot`, `starAddHom`, `starFun`, `star_mkRingHom`, `norm_def`, `norm_mkRingHom_le`, `continuous_mkRingHom`, `toQuotient_smul`, `algebraMap_eq_mkRingHom`, `spectrum_mkRingHom_eq`, `quasispectrum_mkRingHom_eq` …

**Literature-linked results**

- *theorem, close match* — Normed algebra operations and Jacobson radical correspondence on the conjugate-opposite algebra. (12 declarations; Dales 2001)
- *theorem, close match* — Jacobson-quotient transfer of Ptak spectral radius and Hermitian bounds. (6 declarations; Pták 1972; Palmer 2001)
- *theorem, close match* — Invariance of the Jacobson radical under involution and Johnson's automatic involution continuity theorem. (25 declarations; Johnson 1972; Dales 2001)

**Sources**: [Douglas 1998](https://doi.org/10.1007/978-1-4612-1656-8), *Banach Algebra Techniques in Operator Theory*; [Müller 2003](https://doi.org/10.1007/978-3-0348-7788-6), *Spectral Theory of Linear Operators and Spectral Systems in Banach Algebras*; [Johnson 1972](https://doi.org/10.1090/memo/0127), *Cohomology in Banach algebras*; [Dales 2001](https://doi.org/10.1093/oso/9780198500131.001.0001), *Banach Algebras and Automatic Continuity*; [Pták 1972](https://doi.org/10.1007/bf01304613), *Banach algebras with involution*; [Palmer 2001](https://doi.org/10.1017/cbo9780511574757), *Banach Algebras and the General Theory of *-Algebras*


### C⋆-seminorms, enveloping C⋆-completions, and spectral contractivity

`PaperLib.Analysis.StarAlgebra.CStarSeminorm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/StarAlgebra/CStarSeminorm.lean) · 119 public theorems · 23 definitions · 1,211 lines

C⋆-seminorms on (possibly non-unital) complex ⋆-algebras, automatic involution invariance, null ⋆-ideals, unital dichotomy, bounded suprema, separated uniform C⋆-completions, universal enveloping C⋆-algebras, spectral domination, and automatic contractivity on Banach ⋆-algebras.

**Main declarations**

- `CStarSeminorm`, `CStarSeminorm.map_star`, `CStarSeminorm.kerSubmodule`, `CStarSeminorm.kerTwoSidedIdeal`, `CStarSeminorm.comp`, `CStarSeminorm.ofStarHom`, `CStarSeminorm.instSupSet`: C⋆-seminorms, automatic involution isometry, null ideals, suprema.
- `CStarSeminorm.WithSeminorm`, `CStarSeminorm.Completion`, `CStarSeminorm.toCompletion`, `CStarSeminorm.toCompletionAlgHom`, `CStarSeminorm.liftNonUnital`, `CStarSeminorm.lift`: separated C⋆-completion and universal lifting.
- `StarAlgebra.IsCStarBounded`, `StarAlgebra.envelopingSeminorm`, `StarAlgebra.EnvelopingCStarAlgebra`, `StarAlgebra.toEnvelopingNonUnital`, `StarAlgebra.toEnveloping`, `StarAlgebra.envelopingNonUnitalLiftEquiv`, `StarAlgebra.envelopingLiftEquiv`: enveloping C⋆-seminorm and universal enveloping C⋆-algebra.
- `StarAlgebra.nnnorm_starHom_sq_le_spectralRadius_star_mul_self`, `CStarSeminorm.ofReal_sq_le_spectralRadius_star_mul_self`, `StarAlgebra.instIsCStarBoundedOfCompleteSpace`, `StarAlgebra.norm_starHom_le_norm`, `StarAlgebra.continuous_starHom`, `CStarSeminorm.fstProdSeminorm`, `StarAlgebra.not_isCStarBounded_starPolynomial_unit`: spectral bounds, Banach contractivity, and nontrivial witnesses.

**Literature-linked results**

- *theorem, close match* — Lattice structure, automatic involution invariance, null two-sided *-ideals, bounded suprema, and unital norm dichotomy for C*-seminorms. (60 declarations; Dales 2001)
- *theorem, close match* — Universal C*-completions, enveloping C*-algebra universal property, and non-C*-bounded *-polynomial counterexamples. (41 declarations; Segal 1947; Palmer 2001)
- *theorem, close match* — Spectral radius contractivity, continuity of *-homomorphisms into C*-algebras, and normed-to-enveloping bounds. (18 declarations; Palmer 2001; Helemskii 1993)

**Sources**: [Paulsen 2003](https://doi.org/10.1017/cbo9780511546631), *Completely Bounded Maps and Operator Algebras*; [Rørdam, Larsen & Laustsen 2000](https://doi.org/10.1017/cbo9780511623806), *An Introduction to K-Theory for C*-Algebras*; [Palmer 2001](https://doi.org/10.1017/cbo9780511574757), *Banach Algebras and the General Theory of *-Algebras*; [Dales 2001](https://doi.org/10.1093/oso/9780198500131.001.0001), *Banach Algebras and Automatic Continuity*; [Helemskii 1993](https://doi.org/10.1093/oso/9780198535782.001.0001), *Banach and Locally Convex Algebras*; [Segal 1947](https://doi.org/10.1090/s0002-9904-1947-08742-5), *Irreducible representations of operator algebras*


### Touré–Schulz–Brits Character-Generating Theorem for Unital Hermitian Banach `⋆`-Algebras

`PaperLib.Analysis.StarAlgebra.CharacterGenerating` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/StarAlgebra/CharacterGenerating.lean) · 17 public theorems · 9 definitions · 1,446 lines

This module formalizes the Touré–Schulz–Brits character-generating theorem (`StarAlgebra.characterGeneratingAlgHom`) on unital Hermitian complex Banach `⋆`-algebras **without** assuming `[ContinuousStar A]`:

- `StarAlgebra.IsSpectrallyMultiplicative`: predicate asserting `φ x * φ y ∈ spectrum ℂ (x * y)` for all `x, y : A`.
- `StarAlgebra.characterGenerating`: the candidate functional `ψ x := φ (realPart x : A) + Complex.I * φ (imaginaryPart x : A)`.
- `StarAlgebra.characterGeneratingAlgHom`: for any continuous spectrally multiplicative function `φ : A → ℂ` with `φ 1 = 1` on a unital Hermitian complex Banach `⋆`-algebra (with possibly discontinuous involution), `characterGenerating φ` is a continuous character `A →ₐ[ℂ] ℂ`.
- `StarAlgebra.characterGeneratingAlgHom_eq_of_isSelfAdjoint` and `StarAlgebra.characterGeneratingAlgHom_eq_of_mem_connectedComponent`: agreement of `characterGeneratingAlgHom` with `φ` on all self-adjoint elements and on the identity component `connectedComponent (1 : Aˣ)`.

**Public declarations** (extracted from source; the module docstring lists none)

`IsSpectrallyMultiplicative`, `isSpectrallyMultiplicative_iff`, `isSpectrallyMultiplicative_neg`, `nontrivial_of_isSpectrallyMultiplicative`, `mem_spectrum_of_isSpectrallyMultiplicative`, `map_zero_of_isSpectrallyMultiplicative`, `mul_inv_eq_one_of_isSpectrallyMultiplicative`, `ne_zero_of_isSpectrallyMultiplicative_of_unit`, `im_eq_zero_of_isSpectrallyMultiplicative`, `characterGenerating`, `characterGenerating_add`, `characterGenerating_smul`, `characterGenerating_one`, `characterGenerating_mul`, `characterGeneratingAlgHom`, `coe_characterGeneratingAlgHom`, `characterGeneratingAlgHom_apply`, `continuous_characterGeneratingAlgHom`, `characterGeneratingAlgHom_eq_of_isSelfAdjoint`, `characterGeneratingAlgHom_eq_of_mem_connectedComponent`

**Literature-linked results**

- *theorem, close match* — Gleason-Kahane-Zelazko style reality, non-vanishing on units, and spectral consequences of spectral multiplicativity. (8 declarations; Żelazko 1968; Kowalski & Słodkowski 1980)
- *theorem, close match* — Linearity, multiplicativity, continuity, and connected-component invariance of character-generating homomorphisms on Hermitian Banach *-algebras. (9 declarations; Żelazko 1968; Palmer 2001)

**Sources**: [Kaniuth 2009](https://doi.org/10.1007/978-0-387-72476-8), *A Course in Commutative Banach Algebras*; [Douglas 1998](https://doi.org/10.1007/978-1-4612-1656-8), *Banach Algebra Techniques in Operator Theory*; [Żelazko 1968](https://doi.org/10.4064/sm-30-1-83-85), *A characterization of multiplicative linear functionals in complex Banach algebras*; [Kowalski & Słodkowski 1980](https://doi.org/10.4064/sm-67-3-215-223), *A characterization of multiplicative linear functionals in Banach algebras*; [Palmer 2001](https://doi.org/10.1017/cbo9780511574757), *Banach Algebras and the General Theory of *-Algebras*


### Closed Symmetric Derivations, Higher-Order Domains, and Inverse-Closedness

`PaperLib.Analysis.StarAlgebra.DerivationInverse` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/StarAlgebra/DerivationInverse.lean) · 105 public theorems · 24 definitions · 1,489 lines

Inverse-closedness and inherited symmetry for domains of closed unbounded `⋆`-derivations on symmetric unital complex Banach `⋆`-algebras (Gröchenig–Klotz 2010, *Constr. Approx.* 32, Theorem 3.4, Lemma 3.6, and Proposition 3.7). For `δ : ClosedStarDerivation A`, `δ.GraphDomain` with `‖a‖ = ‖(a : A)‖ + ‖δ a‖` satisfies `spectralRadius ℂ (a : A) = spectralRadius ℂ a` when `A` is complete, yielding inverse-closedness, spectral invariance, symmetry, `δ (u⁻¹) = -(u⁻¹ * δ u * u⁻¹)`, and `‖u⁻¹‖ ≤ ‖(u⁻¹ : A)‖ ^ 2 * ‖u‖` via Hulanicki's lemma, together with `lift` and higher-order multi-index domains `D.IterDomain α` under standard Lean axioms.

**Main declarations**

- `StarAlgebra.ClosedStarDerivation`, `StarAlgebra.ClosedStarDerivation.GraphDomain`, `StarAlgebra.ClosedStarDerivation.spectralRadius_coe`, `StarAlgebra.ClosedStarDerivation.isUnit_coe_iff`, `StarAlgebra.ClosedStarDerivation.instIsSymmetricStarAlgebraGraphDomain`, `StarAlgebra.ClosedStarDerivation.inv_mem_domain`, `StarAlgebra.ClosedStarDerivation.lift`
- `StarAlgebra.multiBinom`, `StarAlgebra.CommutingClosedStarDerivations`, `StarAlgebra.CommutingClosedStarDerivations.IterDomain`, `StarAlgebra.CommutingClosedStarDerivations.leibniz`, `StarAlgebra.CommutingClosedStarDerivations.isUnit_coe_iff`, `StarAlgebra.CommutingClosedStarDerivations.instIsSymmetricStarAlgebraIterDomain`, `StarAlgebra.diagCommutatorDerivation`, `StarAlgebra.diagCommutatorDerivationsTwo`, `StarAlgebra.swapComplexProd_zeroDerivation_not_isSymmetric`

**Literature-linked results**

- *theorem, close match* — Closedness, Leibniz rule, Banach graph norm estimates, and basic subalgebra properties of closed *-derivations. (45 declarations; Dales 2001; Johnson 1972)
- *theorem, close match* — Inverse-closedness and spectral invariance of first-order and iterated closed *-derivation graph domains. (15 declarations; Gröchenig & Klotz 2010; Hager 1969)
- *theorem, close match* — Diagonal matrix commutator witnesses and non-symmetric domain counterexample. (7 declarations; Gröchenig & Klotz 2010)
- *theorem, close match* — Iterated-domain algebra structure, graph norm estimates, and Leibniz rules for commuting closed *-derivations. (38 declarations; Gröchenig & Klotz 2010; Dales 2001)

**Sources**: [Bratteli & Robinson 1997](https://doi.org/10.1007/978-3-662-03444-6), *Operator Algebras and Quantum Statistical Mechanics*; [Sakai 1998](https://doi.org/10.1007/978-3-642-61993-9), *C*-Algebras and W*-Algebras*; [Gröchenig & Klotz 2010](https://doi.org/10.1007/s00365-010-9101-z), *Noncommutative Approximation: Inverse-Closed Subalgebras and Off-Diagonal Decay of Matrices*; [Dales 2001](https://doi.org/10.1093/oso/9780198500131.001.0001), *Banach Algebras and Automatic Continuity*; [Hager 1969](https://doi.org/10.1112/plms/s3-19.2.233), *On Inverse-Closed Subalgebras of C(X)*; [Johnson 1972](https://doi.org/10.1090/memo/0127), *Cohomology in Banach algebras*


### Dixmier–Raikov Duality, the Universal GNS Representation, and Gelfand–Naimark

`PaperLib.Analysis.StarAlgebra.EnvelopingGNS` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/StarAlgebra/EnvelopingGNS.lean) · 59 public theorems · 14 definitions · 895 lines

For a unital complex ⋆-algebra `A`, this module defines the Gelfand–Raikov ⋆-radical `StarAlgebra.starRadical A`, the ⋆-semisimplicity predicate `StarAlgebra.IsStarSemisimple A`, the universal GNS Hilbert space `StarAlgebra.UniversalGNSHilbert A` (the `ℓ²`-direct sum of `φ.1.HilbertGNS` over all admissible quasi-states `φ : StarAlgebra.AdmissibleQuasiState A`), and (when `[StarAlgebra.IsCStarBounded A]`) the universal GNS ⋆-representation `StarAlgebra.universalGNSRepresentation A`.

**Main declarations**

- `StarAlgebra.AdmissibleQuasiState`, `StarAlgebra.AdmissibleState`, `StarAlgebra.starRadical`, `StarAlgebra.IsStarSemisimple`, `StarAlgebra.UniversalGNSHilbert`, `StarAlgebra.universalGNSRepresentation`: admissible quasi-state/state types, ⋆-radical, ⋆-semisimplicity, universal GNS Hilbert space, and universal GNS representation.
- `StarAlgebra.sqrt_re_apply_star_mul_self_le_norm_boundedRepresentation`, `StarAlgebra.norm_boundedRepresentation_le_envelopingSeminorm`, `StarAlgebra.exists_isAdmissibleQuasiState_sqrt_eq_envelopingSeminorm`, `StarAlgebra.envelopingSeminorm_eq_norm_universalGNSRepresentation`, `StarAlgebra.envelopingSeminorm_eq_sSup_norm_boundedRepresentation`, `StarAlgebra.envelopingSeminorm_eq_sSup_sqrt_re_apply_star_mul_self`, `StarAlgebra.nonempty_admissibleState_iff_envelopingSeminorm_one_eq_one`, `StarAlgebra.envelopingSeminorm_eq_sSup_admissibleState_norm_boundedRepresentation`, `StarAlgebra.envelopingSeminorm_eq_sSup_admissibleState_sqrt`: Dixmier–Raikov enveloping supremum formulas.
- `StarAlgebra.tfae_mem_starRadical`, `StarAlgebra.mem_starRadical_iff_envelopingSeminorm_eq_zero`, `StarAlgebra.starRadical_eq_kerSubmodule_envelopingSeminorm`, `StarAlgebra.tfae_isStarSemisimple`, `StarAlgebra.isStarSemisimple_iff_injective_toEnveloping`, `StarAlgebra.isStarSemisimple_iff_injective_universalGNSRepresentation`, `StarAlgebra.isStarSemisimple_iff_forall_ne_zero_exists_admissibleQuasiState`: ⋆-radical and ⋆-semisimplicity equivalences.
- `StarAlgebra.norm_universalGNSRepresentation_eq_norm`, `StarAlgebra.isometry_universalGNSRepresentation`, `StarAlgebra.injective_universalGNSRepresentation`, `StarAlgebra.instIsStarSemisimpleOfCStarAlgebra`: noncommutative Gelfand–Naimark theorem.
- `StarAlgebra.GroupAlgZ2`, `StarAlgebra.GroupAlgZ2.fourierStarAlgEquiv`, `StarAlgebra.GroupAlgZ2.envelopingSeminorm_apply`, `StarAlgebra.GroupAlgZ2.instIsStarSemisimple`, `StarAlgebra.GroupAlgZ2.envelopingSeminorm_witness_lt_norm`: `ℓ¹(ℤ/2ℤ)` separation witness.

**Literature-linked results**

- *theorem, close match* — Universal GNS supremum realizations of the enveloping C*-seminorm over admissible states. (22 declarations; Segal 1947; Shultz 1982)
- *theorem, close match* — Gelfand-Naimark isometric embedding for C*-algebras and C[Z/2Z] enveloping norm drop witness. (17 declarations; Palmer 2001; Helemskii 1993)
- *theorem, close match* — Characterization of the Gelfand-Raikov *-radical and *-semisimplicity via the enveloping C*-algebra and universal GNS kernel. (20 declarations; Segal 1947; Palmer 2001)

**Sources**: [Kadison & Ringrose 1992](https://doi.org/10.1007/978-1-4612-2968-1), *Fundamentals of the Theory of Operator Algebras*; [Arveson 1976](https://doi.org/10.1007/978-1-4612-6371-5), *An Invitation to C*-Algebras*; [Segal 1947](https://doi.org/10.1090/s0002-9904-1947-08742-5), *Irreducible representations of operator algebras*; [Shultz 1982](https://doi.org/10.1007/bf01961237), *Pure states as a dual object for C*-algebras*; [Palmer 2001](https://doi.org/10.1017/cbo9780511574757), *Banach Algebras and the General Theory of *-Algebras*; [Helemskii 1993](https://doi.org/10.1093/oso/9780198535782.001.0001), *Banach and Locally Convex Algebras*


### Pták's Spectral Auxiliary Function and Ford's Square-Root Theorem

`PaperLib.Analysis.StarAlgebra.FordSqrt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/StarAlgebra/FordSqrt.lean) · 46 public theorems · 3 definitions · 782 lines

On a general Banach `⋆`-algebra `A`, the algebra norm need not be directly tied to the spectrum. Following J. W. M. Ford (1967) and V. Pták (1970), the spectral theory of Banach `⋆`-algebras is governed instead by two analytic pillars:

1. **Pták's spectral auxiliary function** (`StarAlgebra.ptakRadius`): for `a : A`, `ptakRadius a = √(sSup ((‖·‖) '' quasispectrum ℂ (star a * a)))`. Without assuming continuity of the involution, `ptakRadius` satisfies `0 ≤ ptakRadius a`, `ptakRadius 0 = 0`, `ptakRadius (star a) = ptakRadius a` (via Jacobson's quasispectrum symmetry), `ptakRadius (-a) = ptakRadius a`, `ptakRadius (c • a) = ‖c‖ * ptakRadius a`, `ptakRadius a ^ 2 ≤ ‖star a * a‖ ≤ ‖star a‖ * ‖a‖` (hence `ptakRadius a ≤ ‖a‖` when `star` is isometric), automatic `C⋆`-representation domination `‖f a‖ ≤ ptakRadius a` for every algebraic non-unital `⋆`-homomorphism `f : A → B` into a `NonUnitalCStarAlgebra B`, and unital self-adjoint identification `ptakRadius h = sSup ((‖·‖) '' quasispectrum ℂ h)`. On `TrivSqZeroExt ℂ ℂ`, the self-adjoint square-zero generator `inr 1` separates `ptakRadius` from the Banach `⋆`-algebra norm (`ptakRadius (inr 1) = 0 < 1 = ‖inr 1‖`).
2. **Newton--Ford binomial coefficients** (`StarAlgebra.fordCoeff`): the recursive Taylor sequence of `√(1 - t)` defined by `fordCoeff 0 = 1`, `fordCoeff 1 = -1/2`, and `fordCoeff (n + 2) = -(1 / 2) * ∑ k ∈ range (n + 1), fordCoeff (k + 1) * fordCoeff (n - k + 1)`. Every coefficient `fordCoeff (n + 1)` is strictly negative, the partial sums of `-fordCoeff (k + 1)` are bounded above by `1` via an elementary algebraic induction, the Cauchy self-convolution vanishes in degrees `m ≥ 2`, and `∑' n, fordCoeff n = 0` (equivalently `∑' k, -fordCoeff (k + 1) = 1`).
3. **Ford's self-adjoint square-root theorem** (`StarAlgebra.fordSqrt`): for `x : A` in a unital complex Banach algebra with `spectralRadius ℂ x < 1`, the power series `fordSqrt x = ∑' n, fordCoeff n • x ^ n` converges absolutely in norm via Gelfand's spectral radius formula, satisfies `fordSqrt x * fordSqrt x = 1 - x`, is a two-sided unit, and commutes with every element commuting with `x`. When `A` carries a continuous `⋆`-involution, `fordSqrt h` is self-adjoint whenever `h` is self-adjoint, and every self-adjoint element `H : A` with strictly positive real spectrum admits an invertible self-adjoint square root `w` in the bicommutant of `H` (`StarAlgebra.exists_isUnit_isSelfAdjoint_sq_eq_of_spectrum_pos`).

**Main declarations**

- `StarAlgebra.ptakRadius`: Pták's spectral auxiliary function `√(sSup ((‖·‖) '' quasispectrum ℂ (star a * a)))`.
- `StarAlgebra.sq_ptakRadius`, `StarAlgebra.ennreal_ofReal_sq_ptakRadius`, `StarAlgebra.ptakRadius_lt_iff_spectralRadius_lt`, `StarAlgebra.ptakRadius_lt_one_iff`: exact bridge between `ptakRadius a ^ 2` and `spectralRadius ℂ (star a * a)`.
- `StarAlgebra.ptakRadius_zero`, `StarAlgebra.ptakRadius_star`, `StarAlgebra.ptakRadius_neg`, `StarAlgebra.ptakRadius_smul`, `StarAlgebra.ptakRadius_one`: algebraic symmetry and scaling laws of `ptakRadius`.
- `StarAlgebra.sq_ptakRadius_le_norm_star_mul_self`, `StarAlgebra.sq_ptakRadius_le_norm_star_mul_norm`, `StarAlgebra.ptakRadius_le_norm`, `StarAlgebra.norm_map_le_ptakRadius`, `StarAlgebra.ptakRadius_eq_of_isSelfAdjoint`, `StarAlgebra.ennreal_ofReal_ptakRadius_of_isSelfAdjoint`: norm bounds, `C⋆`-homomorphism domination without continuity hypotheses, and self-adjoint spectral radius coincidence.
- `StarAlgebra.exists_ne_zero_ptakRadius_eq_zero_lt_norm`: nontrivial Banach `⋆`-algebra separation witness on `TrivSqZeroExt ℂ ℂ` with `e ≠ 0`, `IsSelfAdjoint e`, and `ptakRadius e = 0 < ‖e‖`.
- `StarAlgebra.fordCoeff`, `StarAlgebra.fordCoeff_succ_neg`, `StarAlgebra.sum_neg_fordCoeff_le_one`, `StarAlgebra.abs_fordCoeff_le_one`, `StarAlgebra.sum_antidiagonal_fordCoeff`, `StarAlgebra.summable_fordCoeff`, `StarAlgebra.summable_abs_fordCoeff`, `StarAlgebra.tsum_neg_fordCoeff_succ`, `StarAlgebra.tsum_fordCoeff`: recursive Newton--Ford sequence, strict negativity, partial-sum bound, Cauchy convolution identity, and exact series evaluation.
- `StarAlgebra.fordSqrt`, `StarAlgebra.summable_norm_fordSqrt_term`, `StarAlgebra.summable_fordSqrt_term`, `StarAlgebra.fordSqrt_mul_self`, `StarAlgebra.isUnit_fordSqrt`, `StarAlgebra.commute_fordSqrt_of_commute`, `StarAlgebra.isSelfAdjoint_fordSqrt`, `StarAlgebra.star_fordSqrt_mul_self`: Ford's power-series square root of `1 - x` under `spectralRadius ℂ x < 1`.
- `StarAlgebra.exists_isUnit_isSelfAdjoint_sq_eq_of_spectrum_pos`: invertible self-adjoint square root of any self-adjoint element with strictly positive real spectrum, commuting with everything commuting with `H`.

**Literature-linked results**

- *theorem, close match* — Involution identities on trivial square-zero extensions used in non-commutative counterexamples. (4 declarations; Pták 1972; Dales 2001)
- *theorem, close match* — Subadditivity-free norm, scaling, quasispectrum, and nilpotent trivial-extension witnesses for Ptak's radius. (20 declarations; Pták 1970; Pták 1972)
- *theorem, close match* — Summability of binomial coefficients and Ford's self-adjoint invertible square-root existence lemma. (22 declarations; Ford 1967; Palmer 2001)

**Sources**: [Palmer 1994](https://doi.org/10.1017/cbo9781107325777), *Banach Algebras and the General Theory of *-Algebras*; [Conway 1985](https://doi.org/10.1007/978-1-4757-3828-5), *A Course in Functional Analysis*; [Pták 1970](https://doi.org/10.1112/blms/2.3.327), *On the Spectral Radius in Banach Algebras with Involution*; [Ford 1967](https://doi.org/10.1112/jlms/s1-42.1.521), *A Square Root Lemma for Banach (*)-Algebras*; [Pták 1972](https://doi.org/10.1007/bf01304613), *Banach algebras with involution*; [Dales 2001](https://doi.org/10.1093/oso/9780198500131.001.0001), *Banach Algebras and Automatic Continuity*; [Palmer 2001](https://doi.org/10.1017/cbo9780511574757), *Banach Algebras and the General Theory of *-Algebras*


### Hulanicki's Lemma for Symmetric Banach `⋆`-Algebras

`PaperLib.Analysis.StarAlgebra.Hulanicki` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/StarAlgebra/Hulanicki.lean) · 31 public theorems · 1 definitions · 620 lines

Spectral characterizations of Hermitian and symmetric unital complex `⋆`-algebras, spectral inclusion and inverse-closedness criteria for unital algebra homomorphisms, and **Hulanicki's lemma** (Hulanicki 1972): for any unital `⋆`-algebra homomorphism `φ : A →⋆ₐ[ℂ] B` from a unital complex `⋆`-algebra `A` into a symmetric unital complex Banach `⋆`-algebra `B` (with no injectivity or continuity assumption on `φ`), spectral-radius domination `∀ h : A, IsSelfAdjoint h → spectralRadius ℂ h ≤ spectralRadius ℂ (φ h)` on self-adjoint elements implies inverse-closedness `∀ a : A, IsUnit (φ a) → IsUnit a`, full spectral invariance `∀ a : A, spectrum ℂ (φ a) = spectrum ℂ a`, spectral-radius preservation on all elements of `A`, and inherited symmetry `IsSymmetricStarAlgebra A`.

**Main declarations**

- `StarAlgebra.isHermitianStarAlgebra_iff_spectrum_im_eq_zero`, `StarAlgebra.isHermitianStarAlgebra_iff_forall_mem_spectrum_eq_re`, `StarAlgebra.isSymmetricStarAlgebra_iff_spectrum_star_mul_self_nonneg`, `StarAlgebra.isSymmetricStarAlgebra_iff_forall_star_mul_self_mem_spectralNonnegCone`: spectral characterizations of Hermitian and symmetric unital complex `⋆`-algebras.
- `StarAlgebra.spectrum_subset_of_algHom`, `StarAlgebra.isUnit_imp_iff_spectrum_eq_of_algHom`, `StarAlgebra.spectralRadius_map_le_of_algHom`, `StarAlgebra.gelfandRadius_map_le_of_algHom`: spectral inclusion, inverse-closedness equivalence, and spectral/Gelfand radius monotonicity.
- `StarAlgebra.isUnit_of_isUnit_map_of_spectralRadius_le`, `StarAlgebra.isSymmetricStarAlgebra_of_isUnit_map`, `StarAlgebra.isSymmetricStarAlgebra_of_spectralRadius_le`, `StarAlgebra.spectrum_map_eq_of_spectralRadius_le`, `StarAlgebra.spectralRadius_map_eq_of_spectralRadius_le`, `StarAlgebra.hulanicki_lemma_tfae`: Hulanicki's lemma and its `TFAE` characterization.
- `StarAlgebra.isUnit_of_isUnit_map_of_gelfandRadius_le`, `StarAlgebra.isSymmetricStarAlgebra_of_gelfandRadius_le`, `StarAlgebra.spectrum_map_eq_of_gelfandRadius_le`, `StarAlgebra.hulanicki_lemma_gelfandRadius_tfae`, `StarSubalgebra.isUnit_coe_iff_of_spectralRadius_le`, `StarSubalgebra.spectrum_coe_eq_of_spectralRadius_le`, `StarSubalgebra.isSymmetricStarAlgebra_of_spectralRadius_le`, `StarSubalgebra.hulanicki_lemma_tfae`: Gelfand-radius Banach formulation and `⋆`-subalgebra specializations.
- `StarAlgebra.diagMatrixSubalgebra`, `StarAlgebra.diagMatrixSubalgebra_spectralRadius_le`, `StarAlgebra.diagMatrixSubalgebra_isUnit_coe_iff`, `StarAlgebra.diagMatrixSubalgebra_spectrum_coe`, `StarAlgebra.diagMatrixSubalgebra_isSymmetricStarAlgebra`, `StarAlgebra.diagMatrixSubalgebra_hulanicki_tfae_holds`, `StarAlgebra.swapComplexProd_id_spectralRadius_and_not_isSymmetric`, `StarAlgebra.fstProd_not_isUnit_imp_and_not_spectralRadius_le`: positive and sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Spectral radius equality, inverse-closedness, and Hulanicki symmetry of diagonal-decaying matrix algebras. (7 declarations; Gröchenig & Klotz 2010)
- *theorem, close match* — Non-symmetric and non-inverse-closed counterexamples when spectral radius dominance fails. (2 declarations; Shirali 1967; Pták 1972)
- *theorem, close match* — Hulanicki's lemma: equivalence of symmetry, spectral inclusion, spectral radius dominance, and inverse-closedness. (22 declarations; Hulanicki 1972; Palmer 2001)

**Sources**: [Kaniuth 2009](https://doi.org/10.1007/978-0-387-72476-8), *A Course in Commutative Banach Algebras*; [Müller 2003](https://doi.org/10.1007/978-3-0348-7788-6), *Spectral Theory of Linear Operators and Spectral Systems in Banach Algebras*; [Gröchenig & Klotz 2010](https://doi.org/10.1007/s00365-010-9101-z), *Noncommutative Approximation: Inverse-Closed Subalgebras and Off-Diagonal Decay of Matrices*; [Shirali 1967](https://doi.org/10.1215/s0012-7094-67-03476-x), *Symmetry in complex involutory Banach algebras*; [Pták 1972](https://doi.org/10.1007/bf01304613), *Banach algebras with involution*; [Hulanicki 1972](https://doi.org/10.1007/bf01418936), *On the spectrum of convolution operators on groups with polynomial growth*; [Palmer 2001](https://doi.org/10.1017/cbo9780511574757), *Banach Algebras and the General Theory of *-Algebras*


### Lie–Trotter Formula and Identity Component of Banach Algebras

`PaperLib.Analysis.StarAlgebra.LieTrotter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/StarAlgebra/LieTrotter.lean) · 8 public theorems · 1 definitions · 342 lines

This module establishes two general prerequisites on unital complex Banach algebras:

1. **Lie–Trotter product formula** (`NormedSpace.tendsto_exp_div_mul_exp_div_pow`): `lim_{n → ∞} (exp (n⁻¹ • x) * exp (n⁻¹ • y)) ^ n = exp (x + y)` in any unital complex Banach algebra, proved without `[NormOneClass A]` via `TauCeti.LeftRegularNorm`.
2. **Exponential description of the connected component of the identity** (`StarAlgebra.unitExp`, `StarAlgebra.mem_connectedComponent_one_iff_mem_closure_range_unitExp`): characterization of `connectedComponent (1 : Aˣ)` as the subgroup generated by `{unitExp a | a : A}`.

**Public declarations** (extracted from source; the module docstring lists none)

`tendsto_exp_div_mul_exp_div_pow`, `unitExp`, `coe_unitExp`, `unitExp_zero`, `coe_inv_unitExp`, `unitExp_add_of_commute`, `mem_connectedComponent_one_of_continuousOn_Icc`, `unitExp_mem_connectedComponent_one`, `mem_connectedComponent_one_iff_mem_closure_range_unitExp`

**Literature-linked results**

- *theorem, close match* — Lie-Trotter product formula exp(x + y) = lim (exp(x/n) exp(y/n))^n in unital Banach algebras. (1 declaration; Trotter 1959)
- *theorem, close match* — Unit-group algebra of exp and characterization of the connected component of the identity via finite products of exponentials. (7 declarations; Trotter 1959; Palmer 2001)

**Sources**: [Hille & Phillips 1996](https://doi.org/10.1090/coll/031), *Functional Analysis and Semi-groups*; [Bratteli & Robinson 1997](https://doi.org/10.1007/978-3-662-03444-6), *Operator Algebras and Quantum Statistical Mechanics*; [Trotter 1959](https://doi.org/10.1090/s0002-9939-1959-0108732-6), *On the Product of Semi-Groups of Operators*; [Palmer 2001](https://doi.org/10.1017/cbo9780511574757), *Banach Algebras and the General Theory of *-Algebras*


### Commutative Bicommutant and Unconditional Positive Square Roots

`PaperLib.Analysis.StarAlgebra.PositiveSquareRoot` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/StarAlgebra/PositiveSquareRoot.lean) · 30 public theorems · 4 definitions · 822 lines

This module develops inverse-closed commutative bicommutants, canonical positive self-adjoint square roots, and equality of Pták and spectral radii modulo the Jacobson radical in unital complex Hermitian Banach `⋆`-algebras **without** assuming `[ContinuousStar A]`:

1. **Inverse-closed commutative bicommutant** (`Subalgebra.bicommutant`, `Subalgebra.CommBicommutant`, `Subalgebra.spectrum_coe_bicommutant_eq`): closed, inverse-closed, spectrum-preserving commutative Banach algebra wrapper for the bicommutant of any pairwise commuting subset.
2. **Unconditional positive self-adjoint square root** (`StarAlgebra.posSqrt`, `StarAlgebra.posSqrt_mul_self`, `StarAlgebra.isUnit_posSqrt`, `StarAlgebra.commute_posSqrt_of_commute`, `StarAlgebra.isSelfAdjoint_posSqrt`, `StarAlgebra.mem_spectralPosCone_posSqrt`, `StarAlgebra.eq_posSqrt_of_sq_eq`, `StarAlgebra.existsUnique_posSqrt`): unique self-adjoint positive square root for any `H ∈ spectralPosCone A` without continuity of `star`.
3. **Normal-modulo-radical spectral radius coincidence** (`StarAlgebra.ptakRadius_eq_gelfandRadius_of_star_mul_sub_mul_star_mem_jacobson`, `StarAlgebra.ennreal_ofReal_ptakRadius_of_star_mul_sub_mul_star_mem_jacobson`): `ptakRadius x = gelfandRadius x` whenever `star x * x - x * star x ∈ Ring.jacobson A`.

**Public declarations** (extracted from source; the module docstring lists none)

`bicommutant`, `mem_bicommutant_iff`, `subset_bicommutant`, `bicommutant_le_centralizer`, `commute_of_mem_bicommutant`, `isClosed_bicommutant`, `isUnit_coe_bicommutant_iff`, `spectrum_coe_bicommutant_eq`, `CommBicommutant`, `val_zero`, `val_add`, `val_neg`, `val_sub`, `val_one`, `val_mul`, `val_pow`, `norm_def`, `val_smul`, `val_algebraMap`, `isUnit_iff`, `spectrum_eq`, `isSelfAdjoint_bicommutant_of_star_mem`, `posSqrt`, `posSqrt_mul_self`, `isUnit_posSqrt`, `commute_posSqrt_of_commute`, `isSelfAdjoint_posSqrt`, `star_posSqrt_mul_self`, `mem_spectralPosCone_posSqrt`, `eq_posSqrt_of_sq_eq`, `existsUnique_posSqrt`, `ptakRadius_eq_gelfandRadius_of_star_mul_sub_mul_star_mem_jacobson`, `ennreal_ofReal_ptakRadius_of_star_mul_sub_mul_star_mem_jacobson`

**Literature-linked results**

- *theorem, close match* — Spectral permanence, closure, and involution stability of commutative bicommutants. (20 declarations; Dales 2001; Ford 1967)
- *theorem, close match* — Existence, uniqueness, commutativity, and spectral-cone positivity of the positive square root. (8 declarations; Ford 1967; Pták 1970)
- *theorem, close match* — Equality of Ptak radius and Gelfand spectral radius modulo the Jacobson radical. (2 declarations; Pták 1972; Shirali & Ford 1970)

**Sources**: [Palmer 1994](https://doi.org/10.1017/cbo9781107325777), *Banach Algebras and the General Theory of *-Algebras*; [Conway 1985](https://doi.org/10.1007/978-1-4757-3828-5), *A Course in Functional Analysis*; [Ford 1967](https://doi.org/10.1112/jlms/s1-42.1.521), *A Square Root Lemma for Banach (*)-Algebras*; [Pták 1970](https://doi.org/10.1112/blms/2.3.327), *On the Spectral Radius in Banach Algebras with Involution*; [Dales 2001](https://doi.org/10.1093/oso/9780198500131.001.0001), *Banach Algebras and Automatic Continuity*; [Pták 1972](https://doi.org/10.1007/bf01304613), *Banach algebras with involution*; [Shirali & Ford 1970](https://doi.org/10.1215/s0012-7094-70-03735-x), *Symmetry in complex involutory Banach algebras II*


### Shirali–Ford Theorem, Spectral Order, and Pták `C⋆`-Seminorm

`PaperLib.Analysis.StarAlgebra.ShiraliFord` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/StarAlgebra/ShiraliFord.lean) · 28 public theorems · 4 definitions · 912 lines

This module develops the unconditional spectral and order theory of unital complex Hermitian Banach `⋆`-algebras **without** assuming continuity of the involution (`[ContinuousStar A]`):

1. **Shirali–Ford theorem and Pták `C⋆`-seminorm** (`StarAlgebra.IsHermitianStarAlgebra.toIsSymmetricStarAlgebra`, `StarAlgebra.IsHermitianStarAlgebra.add_mem_spectralNonnegCone`, `StarAlgebra.IsHermitianStarAlgebra.star_mul_self_mem_spectralNonnegCone`, `StarAlgebra.IsHermitianStarAlgebra.ptakRadius_mul_le`, `StarAlgebra.IsHermitianStarAlgebra.ptakRadius_add_le`, `StarAlgebra.IsHermitianStarAlgebra.ptakCStarSeminorm`): via the self-adjoint product spectral radius inequality `ρ(a * b) ≤ ρ(a) * ρ(b)`, Cayley transform sum invertibility, and Shirali–Ford polynomial spectral domination, every unital Hermitian Banach `⋆`-algebra is symmetric without continuity of `star`.
2. **Strictly positive cone and spectral partial order** (`StarAlgebra.spectralPosCone`, `StarAlgebra.spectralLe`, `StarAlgebra.spectralLt`, `StarAlgebra.star_mul_conjugate_mem_spectralNonnegCone`, `StarAlgebra.gelfandRadius_le_of_spectralLe`, `StarAlgebra.spectralRadius_le_of_spectralLe`): strict positivity, congruence invariance of `spectralNonnegCone A`, and spectral order monotonicity.

**Public declarations** (extracted from source; the module docstring lists none)

`spectralRadius_mul_le_of_isSelfAdjoint`, `isUnit_add_of_isSelfAdjoint_of_spectrum_pos`, `add_mem_spectralNonnegCone`, `toIsSymmetricStarAlgebra`, `star_mul_self_mem_spectralNonnegCone`, `ptakRadius_mul_le`, `ptakRadius_add_le`, `ptakCStarSeminorm`, `ptakCStarSeminorm_apply`, `spectralPosCone`, `spectralPosCone_def`, `mem_spectralPosCone_iff`, `spectralPosCone_subset_spectralNonnegCone`, `one_mem_spectralPosCone`, `smul_mem_spectralPosCone`, `isUnit_of_mem_spectralPosCone`, `add_smul_one_mem_spectralPosCone`, `add_spectralPos_mem_spectralPosCone`, `spectralLe`, `spectralLt`, `spectralLe_iff`, `spectralLt_iff`, `spectralLe_of_spectralLt`, `spectralLe_refl`, `spectralLe_trans`, `spectralLt_of_spectralLe_of_spectralLt`, `spectralLt_of_spectralLt_of_spectralLe`, `star_mul_conjugate_mem_spectralNonnegCone`, `star_mul_conjugate_spectralLe`, `spectralLe_gelfandRadius_smul_one`, `gelfandRadius_le_of_spectralLe`, `spectralRadius_le_of_spectralLe`

**Literature-linked results**

- *theorem, close match* — Shirali-Ford theorem (Hermitian implies symmetric), subadditivity and submultiplicativity of Ptak's radius. (8 declarations; Shirali & Ford 1970; Shirali 1967)
- *theorem, close match* — Order cone structure of spectral positivity, congruence, and Gelfand-spectral radius dominance. (20 declarations; Pták 1970; Palmer 2001)

**Sources**: [Palmer 1994](https://doi.org/10.1017/cbo9781107325777), *Banach Algebras and the General Theory of *-Algebras*; [Douglas 1998](https://doi.org/10.1007/978-1-4612-1656-8), *Banach Algebra Techniques in Operator Theory*; [Shirali & Ford 1970](https://doi.org/10.1215/s0012-7094-70-03735-x), *Symmetry in complex involutory Banach algebras II*; [Shirali 1967](https://doi.org/10.1215/s0012-7094-67-03476-x), *Symmetry in complex involutory Banach algebras*; [Pták 1970](https://doi.org/10.1112/blms/2.3.327), *On the Spectral Radius in Banach Algebras with Involution*; [Palmer 2001](https://doi.org/10.1017/cbo9780511574757), *Banach Algebras and the General Theory of *-Algebras*


### Hermitian and Symmetric Banach `⋆`-Algebras and Raikov–Pták Theory

`PaperLib.Analysis.StarAlgebra.SymmetricBanach` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/StarAlgebra/SymmetricBanach.lean) · 64 public theorems · 8 definitions · 1,018 lines

Hermitian and symmetric unital complex `⋆`-algebras, the swap-involution counterexample on `ℂ × ℂ`, Pták's fundamental spectral radius inequality `r(a) ≤ ρ_*(a)` on Hermitian Banach `⋆`-algebras with continuous involution, the nonnegative-spectrum cone, Raikov's theorem `envelopingSeminorm = ρ_*` on symmetric Banach `⋆`-algebras, and the Raikov–Pták `TFAE` characterization of `C⋆`-algebras.

**Main declarations**

- `StarAlgebra.IsHermitianStarAlgebra`, `StarAlgebra.IsSymmetricStarAlgebra`, `StarAlgebra.isSymmetricStarAlgebra_iff_forall_isUnit_one_add_star_mul_self`, `StarAlgebra.IsSymmetricStarAlgebra.toIsHermitianStarAlgebra`, `StarAlgebra.im_eq_zero_and_re_nonneg_of_mem_spectrum_star_mul_self`, `StarAlgebra.instIsSymmetricStarAlgebraOfCStarAlgebra`: Hermitian and symmetric `⋆`-algebras.
- `StarAlgebra.SwapComplexProd`, `StarAlgebra.SwapComplexProd.swapSkewElem`, `StarAlgebra.SwapComplexProd.not_isHermitianStarAlgebra`, `StarAlgebra.SwapComplexProd.not_isSymmetricStarAlgebra`, `StarAlgebra.SwapComplexProd.envelopingSeminorm_apply`: swap-involution separation witness.
- `StarAlgebra.norm_le_ptakRadius_of_mem_spectrum`, `StarAlgebra.norm_le_ptakRadius_of_mem_quasispectrum`, `StarAlgebra.sSup_norm_quasispectrum_le_ptakRadius`, `StarAlgebra.spectralRadius_le_ofReal_ptakRadius`: Pták's fundamental inequality.
- `StarAlgebra.spectralNonnegCone`, `StarAlgebra.add_mem_spectralNonnegCone`, `StarAlgebra.ptakRadius_add_le_of_isSelfAdjoint`, `StarAlgebra.ptakRadius_mul_le`, `StarAlgebra.ptakRadius_add_le`, `StarAlgebra.ptakCStarSeminorm`, `StarAlgebra.envelopingSeminorm_eq_ptakCStarSeminorm`, `StarAlgebra.envelopingSeminorm_apply_eq_ptakRadius`: Raikov's enveloping `C⋆`-seminorm formula.
- `StarAlgebra.raikov_ptak_cstar_tfae`, `StarAlgebra.cstar_identity_iff_norm_le_ptakRadius`, `StarAlgebra.cstar_identity_iff_isSymmetric_and_norm_eq_envelopingSeminorm`, `StarAlgebra.cstar_identity_iff_isometry_toEnveloping`: Raikov–Pták characterization.

**Literature-linked results**

- *theorem, close match* — Swap-involution Banach *-algebra counterexample failing symmetry, Hermitianness, and *-semisimplicity. (26 declarations; Palmer 1972; Shirali 1967)
- *theorem, close match* — Definitions, isomorphism invariance, and real-spectrum equivalence for Hermitian and symmetric *-algebras. (10 declarations; Palmer 1972; Shirali 1967)
- *theorem, close match* — Ptak's fundamental inequality, subadditivity/submultiplicativity of Ptak's seminorm, and Raikov-Ptak C*-norm equivalence. (28 declarations; Pták 1972; Pták 1970; Palmer 2001)

**Sources**: [Palmer 1994](https://doi.org/10.1017/cbo9781107325777), *Banach Algebras and the General Theory of *-Algebras*; [Müller 2003](https://doi.org/10.1007/978-3-0348-7788-6), *Spectral Theory of Linear Operators and Spectral Systems in Banach Algebras*; [Palmer 1972](https://doi.org/10.1090/s0002-9904-1972-12980-x), *Hermitian Banach *-algebras*; [Shirali 1967](https://doi.org/10.1215/s0012-7094-67-03476-x), *Symmetry in complex involutory Banach algebras*; [Pták 1972](https://doi.org/10.1007/bf01304613), *Banach algebras with involution*; [Pták 1970](https://doi.org/10.1112/blms/2.3.327), *On the Spectral Radius in Banach Algebras with Involution*; [Palmer 2001](https://doi.org/10.1017/cbo9780511574757), *Banach Algebras and the General Theory of *-Algebras*


