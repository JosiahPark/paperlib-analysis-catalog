# C* Model Theory

Area `PaperLib.Analysis.CStarModelTheory` of DeepMind's PaperLib: 22 modules, 713 public theorems, 296 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Bidual` | 91 | Bidual of a C*-Algebra, Completely Positive Maps, and Weak-* Ultralimits |
| `CStarUltraproduct` | 66 | C*-Algebra Ultraproducts, Ultrapowers, and Matrix Ultraproducts |
| `ChangLosSuszko` | 25 | Existential Embeddings, Elementary Chains, and Continuous Chang–Łoś–Suszko |
| `ContinuousEmbeddings` | 53 | Quantifier Hierarchy, Elementary and Existential Embeddings, and Directed Subalgebra Closure |
| `ContinuousSyntax` | 67 | Continuous First-Order Syntax, Uniform Continuity, Łoś's Theorem, and Theories of $C^*$-Algebras |
| `EffrosLance` | 1 | Effros–Lance Injectivity for Unital CPAP $C^*$-Algebras |
| `FreeGroupGap` | 2 | Unique Trace and Murray–von Neumann Conjugation Gap for Free Group $C^*$-Algebras |
| `FreeGroupNuclearity` | 12 | Amenability from Group $C^*$-Algebra Nuclearity and Non-Nuclearity of Free Group $C^*$-Algebras |
| `FreeGroupPowers` | 31 | Rank-Two Free Subgroups, Canonical Trace, and Powers' Averaging |
| `FullGroupAlgebra` | 75 | Full Group C*-Algebras and Surjective Universality of $C^*(\mathbb{F})$ |
| `KeislerShelah` | 7 | Continuous Keisler–Shelah Isomorphism Theorem and Semantic Axiomatizability |
| `LocalLifting` | 55 | Unital CPAP, Choi–Effros Lifting, the Local Lifting Property, and Kirchberg's Factorization |
| `LpProduct` | 44 | Bounded $\ell^\infty$-Products of Unital C*-Algebras |
| `MatrixTraceGap` | 2 | Unique Tracial State and Uniform Spectral Gap for Matrix Ultraproducts |
| `NuclearSubmodel` | 19 | Downward Löwenheim–Skolem for Nuclear Unital $C^*$-Algebras |
| `ReducedGroupAlgebra` | 33 | Reduced Group $C^*$-Algebras and the Right Regular Commutant Property |
| `ShelahConsistency` | 18 | Shelah's Combinatorial `< μ`-Consistent Function Family |
| `SpatialWEPBridge` | 6 | Arveson Extension into $\mathcal{B}(\mathcal{H})$ and Equivalence of Spatial and Bidual WEP |
| `Subhomogeneous` | 44 | Finite, Subhomogeneous, and Purely Infinite Unital C*-Algebras |
| `TracialGNSInjectivity` | 4 | Unique-Trace GNS Factors, Property $\Gamma$, and Asymptotically Central Contractions |
| `UltrapowerWEP` | 20 | Ultrapower Weak Expectations, Matrix Ultraproduct QWEP, and Directed-Subalgebra Permanence |
| `WEP` | 38 | Weak Conditional Expectations, WEP, QWEP, Arveson Extension, and Injectivity of $\mathcal{B}(H)$ |

### Bidual of a C*-Algebra, Completely Positive Maps, and Weak-* Ultralimits

`PaperLib.Analysis.CStarModelTheory.Bidual` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CStarModelTheory/Bidual.lean) · 91 public theorems · 35 definitions · 1,014 lines

This module develops the Banach-space bidual $A^{**}$ of a complex normed space or unital C*-algebra $A$, the $2 \times 2$ Kadison–Schwarz matrix positivity criterion, unital and contractive completely positive maps between unital C*-algebras (`UCPMap`, `CCPMap`) bridging directly to Mathlib's `CompletelyPositiveMap`, matrix positivity on $M_k(A^{**})$ by duality with positive linear functionals on $M_k(A)$, and unital completely positive maps into the bidual (`UCPBidualMap`) together with normal composition and Banach–Alaoglu weak-* ultralimits.

**Main declarations**

- `CStarAlgebra.Bidual`, `CStarAlgebra.WeakBidual`, `CStarAlgebra.evalBidual`, `CStarAlgebra.dualMap`, `CStarAlgebra.bidualMap`: Banach double dual, weak-* topology, canonical isometric embedding, transpose, and double transpose.
- `CStarAlgebra.cstarMatrix_complex_nonneg_iff_posSemidef`, `CStarAlgebra.cstarMatrix_diag_nonneg`, `CStarAlgebra.twoByTwoContraction`, `CStarAlgebra.twoByTwoContraction_nonneg_iff_norm_le_one`: positivity of complex C*-matrices via `Matrix.PosSemidef`, diagonal positivity, and the $2 \times 2$ matrix contraction criterion.
- `CStarAlgebra.UCPMap`, `CStarAlgebra.UCPMap.norm_apply_le`, `CStarAlgebra.UCPMap.toCompletelyPositiveMap`, `CStarAlgebra.UCPMap.ofCompletelyPositiveMap`: unital completely positive maps without a redundant contractivity field, proving contractivity from $2$-positivity.
- `CStarAlgebra.CCPMap`: contractive completely positive maps.
- `CStarAlgebra.cstarMatrixSingle`, `CStarAlgebra.matrixEntryFunctional`, `CStarAlgebra.IsMatrixPositive`: matrix positivity on $M_k(A^{**})$.
- `CStarAlgebra.UCPBidualMap`, `CStarAlgebra.UCPBidualMap.compUCP`, `CStarAlgebra.UCPBidualMap.compUCPMap`, `CStarAlgebra.UCPBidualMap.ultralimit`: unital completely positive maps $B \to A^{**}$, normal composition, and pointwise weak-* ultralimits via Banach–Alaoglu compactness (`WeakDual.isCompact_closedBall`).

**Literature-linked results**

- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarModelTheory.Bidual (Bidual of a C*-Algebra, Completely Positive Maps, and Weak-* Ultralimits). (15 declarations; Kirchberg 1993; Choi & Effros 1976; Arveson 1969)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarModelTheory.Bidual (Bidual of a C*-Algebra, Completely Positive Maps, and Weak-* Ultralimits). (15 declarations; Kirchberg 1993; Choi & Effros 1976; Arveson 1969)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarModelTheory.Bidual (Bidual of a C*-Algebra, Completely Positive Maps, and Weak-* Ultralimits). (15 declarations; Kirchberg 1993; Choi & Effros 1976; Arveson 1969)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarModelTheory.Bidual (Bidual of a C*-Algebra, Completely Positive Maps, and Weak-* Ultralimits). (15 declarations; Kirchberg 1993; Choi & Effros 1976; Arveson 1969)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarModelTheory.Bidual (Bidual of a C*-Algebra, Completely Positive Maps, and Weak-* Ultralimits). (15 declarations; Kirchberg 1993; Choi & Effros 1976; Arveson 1969)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarModelTheory.Bidual (Bidual of a C*-Algebra, Completely Positive Maps, and Weak-* Ultralimits). (15 declarations; Kirchberg 1993; Choi & Effros 1976; Arveson 1969)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarModelTheory.Bidual (Bidual of a C*-Algebra, Completely Positive Maps, and Weak-* Ultralimits). (1 declaration; Kirchberg 1993; Choi & Effros 1976; Arveson 1969)

**Sources**: [Brown & Ozawa 2008](https://doi.org/10.1090/gsm/088), *C*-Algebras and Finite-Dimensional Approximations*; [Paulsen 2003](https://doi.org/10.1017/cbo9780511546631), *Completely Bounded Maps and Operator Algebras*; [Kirchberg 1993](https://doi.org/10.1007/bf01232444), *On non-semisplit extensions, tensor products and exactness of group C*-algebras*; [Effros & Lance 1977](https://doi.org/10.1016/0001-8708(77)90085-8), *Tensor products of operator algebras*; [Choi & Effros 1976](https://doi.org/10.2307/1970968), *The Completely Positive Lifting Problem for C ∗ -algebras*; [Arveson 1969](https://doi.org/10.1007/bf02392388), *Subalgebras of C*-algebras*


### C*-Algebra Ultraproducts, Ultrapowers, and Matrix Ultraproducts

`PaperLib.Analysis.CStarModelTheory.CStarUltraproduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CStarModelTheory/CStarUltraproduct.lean) · 66 public theorems · 17 definitions · 939 lines

This module constructs the C*-algebra ultraproduct $\prod_\omega A_i$ of an arbitrary indexed family $A : I \to \mathrm{Type}^*$ of unital C*-algebras along an ultrafilter $\omega$ on $I$, defined as the quotient of the bounded $\ell^\infty$-product `CStarAlgebra.CStarLpProduct A` by the closed two-sided $*$-ideal of families whose coordinate norms converge to $0$ along $\omega$. We prove that the quotient norm coincides with the ultralimit seminorm $\lim_{i \to \omega} \|x_i\|$, equip $\prod_\omega A_i$ with its canonical unital `CStarAlgebra` (and `CommCStarAlgebra`) structure, establish the unit-ball lifting lemma, functoriality, principal-ultrafilter identifications, the canonical matrix-ultraproduct $*$-isomorphism $M_k(\prod_\omega A_i) \cong \prod_\omega M_k(A_i)$, and specialize to C*-ultrapowers $A^\omega$ and matrix ultraproducts $\prod_\omega M_{n+1}(\mathbb{C})$.

**Main declarations**

- `CStarAlgebra.ultralimitNorm`: the ultralimit seminorm $\lim_{i \to \omega} \|x_i\|$ on `CStarLpProduct A`.
- `CStarAlgebra.vanishingIdeal`: the closed two-sided $*$-ideal $\{ x \in \prod^{\ell^\infty} A_i \mid \lim_{i \to \omega} \|x_i\| = 0 \}$.
- `CStarAlgebra.CStarUltraproduct`: the C*-algebra ultraproduct $\prod_\omega A_i := (\prod^{\ell^\infty} A_i) / I_\omega$, equipped with `CStarAlgebra` and `CommCStarAlgebra` instances.
- `CStarAlgebra.CStarUltrapower`: the C*-algebra ultrapower $A^\omega := \prod_\omega A$.
- `CStarAlgebra.CStarUltraproduct.mk`, `CStarAlgebra.CStarUltraproduct.norm_mk`: the quotient map and exact quotient norm formula $\|[x]_\omega\| = \lim_{i \to \omega} \|x_i\|$.
- `CStarAlgebra.CStarUltraproduct.quotientStarAlgHom`, `CStarAlgebra.CStarUltraproduct.quotientStarAlgHom_surjective`: the surjective canonical quotient unital $*$-homomorphism $\prod^{\ell^\infty} A_i \to \prod_\omega A_i$.
- `CStarAlgebra.CStarUltraproduct.norm_inv_max_norm_one_smul_le`, `CStarAlgebra.CStarUltraproduct.exists_rep_norm_le_one`: unit-ball rescaling bound and exact unit-ball lifting lemma for representatives in $\prod^{\ell^\infty} A_i$.
- `CStarAlgebra.CStarUltraproduct.mapStarAlgHom`, `CStarAlgebra.CStarUltraproduct.starAlgEquivCongr`: functoriality and isomorphism invariance of C*-ultraproducts.
- `CStarAlgebra.CStarUltrapower.diagStarAlgHom`, `CStarAlgebra.CStarUltrapower.norm_diagStarAlgHom`, `CStarAlgebra.CStarUltrapower.isometry_diagStarAlgHom`: isometric diagonal embedding $A \hookrightarrow A^\omega$.
- `CStarAlgebra.CStarUltraproduct.principalEquiv`: canonical unital $*$-isomorphism $\prod_{\mathrm{pure}\, i_0} A_i \cong A_{i_0}$.
- `CStarAlgebra.IsNonprincipal`, `CStarAlgebra.exists_isNonprincipal_nat`: nonprincipal ultrafilters and existence on $\mathbb{N}$.
- `CStarAlgebra.cstarMatrixUltraproductEquiv`, `CStarAlgebra.norm_cstarMatrix_ofMatrix_mk`: canonical unital $*$-isomorphism $M_k(\prod_\omega A_i) \cong \prod_\omega M_k(A_i)$ and the resulting matrix-norm ultralimit formula.
- `CStarAlgebra.MatrixUltraproduct`, `CStarAlgebra.matrixUltraproductPureEquiv`: matrix ultraproduct $\prod_\omega M_{n+1}(\mathbb{C})$ and principal-ultrafilter identification.

**Literature-linked results**

- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarModelTheory.CStarUltraproduct (C*-Algebra Ultraproducts, Ultrapowers, and Matrix Ultraproducts). (15 declarations; Ge & Hadwin 2001; Ando & Haagerup 2014; Ben Yaacov, Berenstein, Henson & Usvyatsov 2008)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarModelTheory.CStarUltraproduct (C*-Algebra Ultraproducts, Ultrapowers, and Matrix Ultraproducts). (15 declarations; Ge & Hadwin 2001; Ando & Haagerup 2014; Ben Yaacov, Berenstein, Henson & Usvyatsov 2008)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarModelTheory.CStarUltraproduct (C*-Algebra Ultraproducts, Ultrapowers, and Matrix Ultraproducts). (15 declarations; Ge & Hadwin 2001; Ando & Haagerup 2014; Ben Yaacov, Berenstein, Henson & Usvyatsov 2008)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarModelTheory.CStarUltraproduct (C*-Algebra Ultraproducts, Ultrapowers, and Matrix Ultraproducts). (15 declarations; Ge & Hadwin 2001; Ando & Haagerup 2014; Ben Yaacov, Berenstein, Henson & Usvyatsov 2008)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarModelTheory.CStarUltraproduct (C*-Algebra Ultraproducts, Ultrapowers, and Matrix Ultraproducts). (6 declarations; Ge & Hadwin 2001; Ando & Haagerup 2014; Ben Yaacov, Berenstein, Henson & Usvyatsov 2008)

**Sources**: [Brown & Ozawa 2008](https://doi.org/10.1090/gsm/088), *C*-Algebras and Finite-Dimensional Approximations*; [Takesaki 1979](https://doi.org/10.1007/978-1-4612-6188-9), *Theory of Operator Algebras I*; [Ge & Hadwin 2001](https://doi.org/10.1007/978-3-0348-8374-0_17), *Ultraproducts of C*-algebras*; [Ando & Haagerup 2014](https://doi.org/10.1016/j.jfa.2014.03.013), *Ultraproducts of von Neumann algebras*; [Ben Yaacov, Berenstein, Henson & Usvyatsov 2008](https://doi.org/10.1017/cbo9780511735219.011), *Model theory for metric structures*


### Existential Embeddings, Elementary Chains, and Continuous Chang–Łoś–Suszko

`PaperLib.Analysis.CStarModelTheory.ChangLosSuszko` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CStarModelTheory/ChangLosSuszko.lean) · 25 public theorems · 26 definitions · 1,433 lines

This module establishes the ultrapower characterization of existential embeddings of unital $C^*$-algebras, deduces relative weak injectivity of existential embeddings and Lance's weak expectation property (WEP) and QWEP for existentially closed unital $C^*$-algebras, constructs $C^*$-inductive limits of chains of injective unital $*$-homomorphisms inside $C^*$-ultraproducts, proves preservation of elementary embeddings along directed chains with dense union, and proves the continuous Chang–Łoś–Suszko preservation theorem characterizing $\forall\exists$-axiomatizable classes of unital $C^*$-algebras.

**Main declarations**

- `CStarAlgebra.CStarTerm.rename`, `CStarAlgebra.CStarFormula.rename`, `CStarAlgebra.CStarFormula.isExistential_sInfMany`, `CStarAlgebra.CStarFormula.IsExistential.exists_max_zero_sub_const`, `CStarAlgebra.CStarFormula.IsExistential.exists_min`: variable renaming, existentiality of iterated unit-ball infima, and closure of existential formulas under truncated subtraction and finite minima.
- `CStarAlgebra.exists_starAlgHom_cstarUltrapower_of_isExistentialCStarEmbedding`, `CStarAlgebra.isExistentialCStarEmbedding_of_exists_starAlgHom_cstarUltrapower`, `CStarAlgebra.isExistentialCStarEmbedding_iff_exists_starAlgHom_cstarUltrapower`: ultrapower characterization of `IsExistentialCStarEmbedding`.
- `CStarAlgebra.IsExistentialCStarEmbedding.isRelativelyWeaklyInjective`, `CStarAlgebra.IsExistentiallyClosedCStarAlgebra.hasWEP`, `CStarAlgebra.IsExistentiallyClosedCStarAlgebra.hasQWEP`: relative weak injectivity of existential embeddings and WEP / QWEP of existentially closed unital $C^*$-algebras.
- `CStarAlgebra.isElementaryCStarEmbedding_of_dense_iUnion_chain`, `CStarAlgebra.elementarilyEquivalent_of_dense_iUnion_chain`, `CStarAlgebra.exists_cstarInductiveLimit`, `CStarAlgebra.not_isElementaryCStarEmbedding_projStarAlgHom`: elementary preservation along chains with dense union, concrete $C^*$-inductive limits in `Type u`, and sharpness of injectivity.
- `CStarAlgebra.isForallExistsAxiomatizableClass_of_isClosedUnderDirectedSubalgebras`, `CStarAlgebra.isForallExistsAxiomatizableClass_iff_isClosedUnderDirectedSubalgebras`: the **continuous Chang–Łoś–Suszko theorem** for unital $C^*$-algebras.

**Literature-linked results**

- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarModelTheory.ChangLosSuszko (Existential Embeddings, Elementary Chains, and Continuous Chang-Łoś-Suszko). (13 declarations; Ben Yaacov, Berenstein, Henson & Usvyatsov 2008; Ge & Hadwin 2001; Kirchberg 1993)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarModelTheory.ChangLosSuszko (Existential Embeddings, Elementary Chains, and Continuous Chang-Łoś-Suszko). (12 declarations; Ben Yaacov, Berenstein, Henson & Usvyatsov 2008; Ge & Hadwin 2001; Kirchberg 1993)

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Brown & Ozawa 2008](https://doi.org/10.1090/gsm/088), *C*-Algebras and Finite-Dimensional Approximations*; [Ben Yaacov, Berenstein, Henson & Usvyatsov 2008](https://doi.org/10.1017/cbo9780511735219.011), *Model theory for metric structures*; [Ge & Hadwin 2001](https://doi.org/10.1007/978-3-0348-8374-0_17), *Ultraproducts of C*-algebras*; [Kirchberg 1993](https://doi.org/10.1007/bf01232444), *On non-semisplit extensions, tensor products and exactness of group C*-algebras*


### Quantifier Hierarchy, Elementary and Existential Embeddings, and Directed Subalgebra Closure

`PaperLib.Analysis.CStarModelTheory.ContinuousEmbeddings` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CStarModelTheory/ContinuousEmbeddings.lean) · 53 public theorems · 15 definitions · 718 lines

This module defines quantifier-free, existential, and $\forall\exists$ formulas in the continuous first-order logic of unital $C^*$-algebras, elementary embeddings, closed elementary subalgebras, existential embeddings, existentially closed unital $C^*$-algebras, closure of classes under directed unions of closed $*$-subalgebras, and concrete witnesses on $\mathbb{C}$ and $M_2(\mathbb{C})$.

**Main declarations**

- `CStarAlgebra.CStarFormula.IsQuantifierFree`, `CStarAlgebra.CStarFormula.IsExistential`, `CStarAlgebra.CStarFormula.IsForallExists`, `CStarAlgebra.IsForallExistsAxiomatizableClass`: quantifier hierarchy and $\forall\exists$-axiomatizability.
- `CStarAlgebra.IsElementaryCStarEmbedding`, `CStarAlgebra.IsElementarySubalgebra`, `CStarAlgebra.IsExistentialCStarEmbedding`, `CStarAlgebra.IsExistentiallyClosedCStarAlgebra`: elementary and existential embeddings, elementary subalgebras, and existentially closed unital $C^*$-algebras.
- `CStarAlgebra.IsCommutativeCStarAlgebra`, `CStarAlgebra.isForallExistsAxiomatizableClass_isCommutativeCStarAlgebra`, `CStarAlgebra.not_isExistentialCStarEmbedding_complexToCStarMatrixTwo`, `CStarAlgebra.not_isExistentiallyClosedCStarAlgebra_complex`: concrete witnesses.
- `CStarAlgebra.IsClosedUnderDirectedSubalgebras`, `CStarAlgebra.IsForallExistsAxiomatizableClass.isClosedUnderDirectedSubalgebras`, `CStarAlgebra.isClosedUnderDirectedSubalgebras_isCommutativeCStarAlgebra`: directed-subalgebra closure predicate, preservation for $\forall\exists$-axiomatizable classes, and witness.

**Literature-linked results**

- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarModelTheory.ContinuousEmbeddings (Quantifier Hierarchy, Elementary and Existential Embeddings, and Directed Subalgebra Closure). (15 declarations; Ben Yaacov, Berenstein, Henson & Usvyatsov 2008; Ge & Hadwin 2001; Kirchberg 1993)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarModelTheory.ContinuousEmbeddings (Quantifier Hierarchy, Elementary and Existential Embeddings, and Directed Subalgebra Closure). (15 declarations; Ben Yaacov, Berenstein, Henson & Usvyatsov 2008; Ge & Hadwin 2001; Kirchberg 1993)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarModelTheory.ContinuousEmbeddings (Quantifier Hierarchy, Elementary and Existential Embeddings, and Directed Subalgebra Closure). (15 declarations; Ben Yaacov, Berenstein, Henson & Usvyatsov 2008; Ge & Hadwin 2001; Kirchberg 1993)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarModelTheory.ContinuousEmbeddings (Quantifier Hierarchy, Elementary and Existential Embeddings, and Directed Subalgebra Closure). (8 declarations; Ben Yaacov, Berenstein, Henson & Usvyatsov 2008; Ge & Hadwin 2001; Kirchberg 1993)

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Brown & Ozawa 2008](https://doi.org/10.1090/gsm/088), *C*-Algebras and Finite-Dimensional Approximations*; [Ben Yaacov, Berenstein, Henson & Usvyatsov 2008](https://doi.org/10.1017/cbo9780511735219.011), *Model theory for metric structures*; [Ge & Hadwin 2001](https://doi.org/10.1007/978-3-0348-8374-0_17), *Ultraproducts of C*-algebras*; [Kirchberg 1993](https://doi.org/10.1007/bf01232444), *On non-semisplit extensions, tensor products and exactness of group C*-algebras*


### Continuous First-Order Syntax, Uniform Continuity, Łoś's Theorem, and Theories of $C^*$-Algebras

`PaperLib.Analysis.CStarModelTheory.ContinuousSyntax` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CStarModelTheory/ContinuousSyntax.lean) · 67 public theorems · 20 definitions · 1,079 lines

Flags: 1 formalization caveat

This module develops continuous first-order syntax (`Type 0` de Bruijn terms, formulas, and sentences) for unital $C^*$-algebras, uniform bounds and uniform continuity of formula evaluations over unit balls across all unital $C^*$-algebras, Łoś's theorem for $C^*$-ultraproducts, continuous theories and elementary equivalence, syntactic vs. semantic axiomatizability predicates, and compactness / ultraproduct realization for continuous theories.

**Main declarations**

- `CStarAlgebra.CStarTerm`, `CStarAlgebra.CStarFormula`, `CStarAlgebra.CStarSentence`: `Type 0` de Bruijn syntax for unital $C^*$-algebra terms, continuous formulas, and sentences.
- `CStarAlgebra.CStarTerm.eval`, `CStarAlgebra.CStarFormula.eval`, `CStarAlgebra.CStarFormula.sInfMany`, `CStarAlgebra.CStarSentence.eval`: evaluation of terms, iterated `sInf` quantifiers, formulas, and sentences.
- `CStarAlgebra.CStarTerm.bound`, `CStarAlgebra.CStarFormula.evalBound`, `CStarAlgebra.CStarFormula.exists_delta_eval_sub_lt`, `CStarAlgebra.CStarFormula.uniformContinuousOn_eval`: uniform bounds and uniform continuity.
- `CStarAlgebra.CStarFormula.tendsto_eval_cstarUltraproduct`, `CStarAlgebra.CStarFormula.eval_cstarUltraproduct`, `CStarAlgebra.CStarSentence.eval_cstarUltraproduct`: **Łoś's theorem** for $C^*$-ultraproducts.
- `CStarAlgebra.cstarTheory`, `CStarAlgebra.ElementarilyEquivalent`, `CStarAlgebra.CStarUltrapower.elementarilyEquivalent`, `CStarAlgebra.elementarilyEquivalent_of_cstarUltrapower_starAlgEquiv`: continuous theories and elementary equivalence.
- `CStarAlgebra.IsAxiomatizedBy`, `CStarAlgebra.IsAxiomatizableClass`, `CStarAlgebra.IsSemanticallyAxiomatizableClass`, `CStarAlgebra.IsAxiomatizableClass.isSemanticallyAxiomatizableClass`, `CStarAlgebra.exists_ultraproduct_elementarilyEquivalent_of_forall_eval_eq_zero`: axiomatizability predicates and ultraproduct theory realization.

**Literature-linked results**

- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarModelTheory.ContinuousSyntax (Continuous First-Order Syntax, Uniform Continuity, Łoś's Theorem, and Theories of C*-Algebras). (15 declarations; Ben Yaacov, Berenstein, Henson & Usvyatsov 2008; Ge & Hadwin 2001; Kirchberg 1993)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarModelTheory.ContinuousSyntax (Continuous First-Order Syntax, Uniform Continuity, Łoś's Theorem, and Theories of C*-Algebras). (25 declarations; Ben Yaacov, Berenstein, Henson & Usvyatsov 2008; Ge & Hadwin 2001; Kirchberg 1993)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarModelTheory.ContinuousSyntax (Continuous First-Order Syntax, Uniform Continuity, Łoś's Theorem, and Theories of C*-Algebras). (15 declarations; Ben Yaacov, Berenstein, Henson & Usvyatsov 2008; Ge & Hadwin 2001; Kirchberg 1993)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarModelTheory.ContinuousSyntax (Continuous First-Order Syntax, Uniform Continuity, Łoś's Theorem, and Theories of C*-Algebras). (12 declarations; Ben Yaacov, Berenstein, Henson & Usvyatsov 2008; Ge & Hadwin 2001; Kirchberg 1993)

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Brown & Ozawa 2008](https://doi.org/10.1090/gsm/088), *C*-Algebras and Finite-Dimensional Approximations*; [Ben Yaacov, Berenstein, Henson & Usvyatsov 2008](https://doi.org/10.1017/cbo9780511735219.011), *Model theory for metric structures*; [Ge & Hadwin 2001](https://doi.org/10.1007/978-3-0348-8374-0_17), *Ultraproducts of C*-algebras*; [Kirchberg 1993](https://doi.org/10.1007/bf01232444), *On non-semisplit extensions, tensor products and exactness of group C*-algebras*


### Effros–Lance Injectivity for Unital CPAP $C^*$-Algebras

`PaperLib.Analysis.CStarModelTheory.EffrosLance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CStarModelTheory/EffrosLance.lean) · 1 public theorems · 3 definitions · 1,006 lines

This module establishes the Effros–Lance theorem that every unital complex $C^*$-algebra $B$ with the unital completely positive approximation property (`CStarAlgebra.HasUnitalCPAP`) generates an injective enveloping von Neumann algebra $\pi(B)''$ in every unital $\ast$-representation $\pi$ on a complex Hilbert space.

**Main declarations**

- `CStarAlgebra.isInjective_vonNeumannAlgebra_of_hasUnitalCPAP`: Effros–Lance injectivity of `π.toNonUnitalStarAlgHom.vonNeumannAlgebra` under `HasUnitalCPAP B`.

**Literature-linked results**

- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarModelTheory.EffrosLance (Effros-Lance Injectivity for Unital CPAP C*-Algebras). (1 declaration; Kirchberg 1993; Choi & Effros 1976; Arveson 1969)

**Sources**: [Brown & Ozawa 2008](https://doi.org/10.1090/gsm/088), *C*-Algebras and Finite-Dimensional Approximations*; [Paulsen 2003](https://doi.org/10.1017/cbo9780511546631), *Completely Bounded Maps and Operator Algebras*; [Kirchberg 1993](https://doi.org/10.1007/bf01232444), *On non-semisplit extensions, tensor products and exactness of group C*-algebras*; [Choi & Effros 1976](https://doi.org/10.2307/1970968), *The Completely Positive Lifting Problem for C ∗ -algebras*; [Arveson 1969](https://doi.org/10.1007/bf02392388), *Subalgebras of C*-algebras*


### Unique Trace and Murray–von Neumann Conjugation Gap for Free Group $C^*$-Algebras

`PaperLib.Analysis.CStarModelTheory.FreeGroupGap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CStarModelTheory/FreeGroupGap.lean) · 2 public theorems · 7 definitions · 1,482 lines

This module builds on `PaperLib.Analysis.CStarModelTheory.FreeGroupPowers` to transfer Powers' tracial evaluation and the Murray–von Neumann conjugation spectral gap via continuous first-order sentences (`CStarSentence`) to every unital $C^*$-algebra `B₀` elementarily equivalent to `ReducedGroupCStarAlgebra (FreeGroup S)` (`2 ≤ ENat.card S`), establishing existence and uniqueness of the tracial state `τ`, infinite-dimensionality of its GNS Hilbert space `τ.GNS`, and a finite obstruction set `F : Finset B₀` with threshold `ε > 0` refuting approximately central contractions in `(B₀, τ)`.

**Main declarations**

- `existsUnique_tracialState_of_elementarilyEquivalent_reducedGroupCStarAlgebra_freeGroup`: existence and uniqueness of `τ : B₀ →ₚ[ℂ] ℂ` and infinite-dimensionality of `τ.GNS` when `B₀` is elementarily equivalent to `ReducedGroupCStarAlgebra (FreeGroup S)` (`2 ≤ ENat.card S`).
- `not_approxCentral_contraction_of_elementarilyEquivalent_reducedGroupCStarAlgebra_freeGroup`: failure of approximately central contractions in `(B₀, τ)` (in `namespace CStarAlgebra`).

**Literature-linked results**

- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarModelTheory.FreeGroupGap (Unique Trace and Murray-von Neumann Conjugation Gap for Free Group C*-Algebras). (2 declarations; Powers 1975; Lance 1973; Haagerup & Thorbjørnsen 2005)

**Sources**: [Brown & Ozawa 2008](https://doi.org/10.1090/gsm/088), *C*-Algebras and Finite-Dimensional Approximations*; [Davidson 1996](https://doi.org/10.1090/fim/006), *C*-Algebras by Example*; [Powers 1975](https://doi.org/10.1215/s0012-7094-75-04213-1), *Simplicity of the C∗-algebra associated with the free group on two generators*; [Lance 1973](https://doi.org/10.1016/0022-1236(73)90021-9), *On nuclear C*-algebras*; [Haagerup & Thorbjørnsen 2005](https://doi.org/10.4007/annals.2005.162.711), *A new application of random matrices: Ext(C*_red(F_2)) is not a group*


### Amenability from Group $C^*$-Algebra Nuclearity and Non-Nuclearity of Free Group $C^*$-Algebras

`PaperLib.Analysis.CStarModelTheory.FreeGroupNuclearity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CStarModelTheory/FreeGroupNuclearity.lean) · 12 public theorems · 7 definitions · 863 lines

This module proves that for any group `Γ`, nuclearity of either the full group $C^*$-algebra `GroupCStarAlgebra Γ` ($C^*(\Gamma)$) or the reduced group $C^*$-algebra `ReducedGroupCStarAlgebra Γ` ($C^*_r(\Gamma)$) produces a right-invariant finitely additive probability measure on $\mathcal{P}(\Gamma)$ via unital CPAP perturbation, Choi-matrix square-root factorization on $\bigoplus_{r,j < k}^{\ell^2} \ell^2(\Gamma)$, commutation of $C^*_r(\Gamma)$ with the right regular representation, and a pointwise ultralimit along finite subsets of `Γ`. Combining this with the reduced-word paradoxical partition of `FreeGroup S` when `2 ≤ ENat.card S` yields the non-nuclearity of $C^*(\mathbf{F}_S)$ and $C^*_r(\mathbf{F}_S)$ (and in particular $C^*(\mathbb{F})$ and $C^*_r(\mathbb{F})$), contrasted with nuclearity for subsingleton groups.

**Main declarations**

- `CStarAlgebra.IsRightInvariantFinitelyAdditiveProb`: predicate that `μ : Set Γ → ℝ` is a right-invariant finitely additive probability measure on $\mathcal{P}(\Gamma)$
- `CStarAlgebra.exists_rightInvariantFinitelyAdditiveProb_of_approx_ucp_group`: approximate u.c.p. matrix factorizations of the canonical quotient $C^*(\Gamma) \to C^*_r(\Gamma)$ on group elements yield a right-invariant finitely additive probability measure on `Γ`
- `CStarAlgebra.exists_rightInvariantFinitelyAdditiveProb_of_isNuclear_groupCStarAlgebra`, `CStarAlgebra.exists_rightInvariantFinitelyAdditiveProb_of_isNuclear_reducedGroupCStarAlgebra`: nuclearity of $C^*(\Gamma)$ or $C^*_r(\Gamma)$ implies existence of a right-invariant finitely additive probability measure on `Γ`
- `CStarAlgebra.not_exists_rightInvariantFinitelyAdditiveProb_freeGroup`: no free group `FreeGroup S` on at least two generators (`2 ≤ ENat.card S`) admits a right-invariant finitely additive probability measure
- `CStarAlgebra.not_isNuclearCStarAlgebra_groupCStarAlgebra_freeGroup`, `CStarAlgebra.not_isNuclearCStarAlgebra_reducedGroupCStarAlgebra_freeGroup`, `CStarAlgebra.not_isNuclearCStarAlgebra_countableFreeGroup`, `CStarAlgebra.not_isNuclearCStarAlgebra_reducedFreeGroupCStarAlgebra`: non-nuclearity of full and reduced group $C^*$-algebras of nonabelian free groups
- `CStarAlgebra.isNuclearCStarAlgebra_groupCStarAlgebra_of_subsingleton`, `CStarAlgebra.isNuclearCStarAlgebra_reducedGroupCStarAlgebra_of_subsingleton`: sharp boundary witnesses establishing nuclearity when `Γ` is a subsingleton group

**Literature-linked results**

- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarModelTheory.FreeGroupNuclearity (Amenability from Group C*-Algebra Nuclearity and Non-Nuclearity of Free Group C*-Algebras). (12 declarations; Powers 1975; Lance 1973; Haagerup & Thorbjørnsen 2005)

**Sources**: [Brown & Ozawa 2008](https://doi.org/10.1090/gsm/088), *C*-Algebras and Finite-Dimensional Approximations*; [Davidson 1996](https://doi.org/10.1090/fim/006), *C*-Algebras by Example*; [Powers 1975](https://doi.org/10.1215/s0012-7094-75-04213-1), *Simplicity of the C∗-algebra associated with the free group on two generators*; [Lance 1973](https://doi.org/10.1016/0022-1236(73)90021-9), *On nuclear C*-algebras*; [Haagerup & Thorbjørnsen 2005](https://doi.org/10.4007/annals.2005.162.711), *A new application of random matrices: Ext(C*_red(F_2)) is not a group*


### Rank-Two Free Subgroups, Canonical Trace, and Powers' Averaging

`PaperLib.Analysis.CStarModelTheory.FreeGroupPowers` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CStarModelTheory/FreeGroupPowers.lean) · 31 public theorems · 21 definitions · 1,210 lines

Flags: 1 formalization caveat

This module extracts a rank-two free subgroup `FreeGroup (Fin 2) →* FreeGroup S` whenever `2 ≤ ENat.card S`, defines the canonical tracial vector state `canonicalReducedGroupTrace` on `ReducedGroupCStarAlgebra Γ`, proves uniform and quantitative **Powers' unitary averaging** on `ReducedGroupCStarAlgebra (FreeGroup S)` (`2 ≤ ENat.card S`), and packages Powers' averaging as a continuous first-order formula (`powersDistFormula`, `powersReFormula`, `powersImFormula`) ready for model-theoretic transfer across elementary equivalence.

**Main declarations**

- `CStarAlgebra.exists_freeGenerators_of_two_le_card`: extraction of two distinct generators `s₁ ≠ s₂` in `S` (`2 ≤ ENat.card S`) and a faithful group embedding `FreeGroup (Fin 2) →* FreeGroup S` onto `Subgroup.closure {FreeGroup.of s₁, FreeGroup.of s₂}`.
- `CStarAlgebra.canonicalReducedGroupTrace`, `CStarAlgebra.canonicalReducedGroupTrace_apply`, `CStarAlgebra.canonicalReducedGroupTrace_one`, `CStarAlgebra.canonicalReducedGroupTrace_ofGroup_one`, `CStarAlgebra.canonicalReducedGroupTrace_ofGroup_of_ne_one`, `CStarAlgebra.canonicalReducedGroupTrace_conj_ofGroup`, `CStarAlgebra.isTracialState_canonicalReducedGroupTrace`, `CStarAlgebra.norm_toGNS_canonicalReducedGroupTrace`: the canonical vector tracial state on `ReducedGroupCStarAlgebra Γ` and its basic API.
- `CStarAlgebra.powers_averaging_uniform_reducedGroupCStarAlgebra_freeGroup`, `CStarAlgebra.powers_averaging_reducedGroupCStarAlgebra_freeGroup`: uniform and quantitative Powers' unitary averaging contraction for trace-zero elements of `ReducedGroupCStarAlgebra (FreeGroup S)` (`2 ≤ ENat.card S`).
- `CStarAlgebra.powersDistFormula`, `CStarAlgebra.powersReFormula`, `CStarAlgebra.powersImFormula`, `CStarAlgebra.powersReOf`, `CStarAlgebra.powersImOf`: continuous first-order formulas for Powers' averaging distance and trace real/imaginary part evaluation on the closed unit ball.
- `CStarAlgebra.powersDist_eval_freeGroup_abs`, `CStarAlgebra.powersReIm_eval_freeGroup_abs`, `CStarAlgebra.norm_trace_le_powersDist`, `CStarAlgebra.norm_toGNS_sq_eq_re`: uniform approximation bounds for continuous-logic trace formulas in `ReducedGroupCStarAlgebra (FreeGroup S)` and general tracial $C^*$-algebras.

**Literature-linked results**

- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarModelTheory.FreeGroupPowers (Rank-Two Free Subgroups, Canonical Trace, and Powers' Averaging). (15 declarations; Powers 1975; Lance 1973; Haagerup & Thorbjørnsen 2005)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarModelTheory.FreeGroupPowers (Rank-Two Free Subgroups, Canonical Trace, and Powers' Averaging). (15 declarations; Powers 1975; Lance 1973; Haagerup & Thorbjørnsen 2005)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarModelTheory.FreeGroupPowers (Rank-Two Free Subgroups, Canonical Trace, and Powers' Averaging). (1 declaration; Powers 1975; Lance 1973; Haagerup & Thorbjørnsen 2005)

**Sources**: [Brown & Ozawa 2008](https://doi.org/10.1090/gsm/088), *C*-Algebras and Finite-Dimensional Approximations*; [Davidson 1996](https://doi.org/10.1090/fim/006), *C*-Algebras by Example*; [Powers 1975](https://doi.org/10.1215/s0012-7094-75-04213-1), *Simplicity of the C∗-algebra associated with the free group on two generators*; [Lance 1973](https://doi.org/10.1016/0022-1236(73)90021-9), *On nuclear C*-algebras*; [Haagerup & Thorbjørnsen 2005](https://doi.org/10.4007/annals.2005.162.711), *A new application of random matrices: Ext(C*_red(F_2)) is not a group*


### Full Group C*-Algebras and Surjective Universality of $C^*(\mathbb{F})$

`PaperLib.Analysis.CStarModelTheory.FullGroupAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CStarModelTheory/FullGroupAlgebra.lean) · 75 public theorems · 24 definitions · 1,004 lines

Flags: 1 formalization caveat

This module constructs the complex group $*$-algebra `GroupAlgebra Γ` ($\mathbb{C}[\Gamma]$) and the full (universal) group C*-algebra `GroupCStarAlgebra Γ` ($C^*(\Gamma)$) of an arbitrary group `Γ`, proves its universal property with respect to unitary representations in unital C*-algebras, proves unconditional nontriviality of $C^*(\Gamma)$, establishes that any unital $*$-homomorphism between unital C*-algebras with dense range is surjective, and deduces the surjective universality of $C^*(\mathbb{F})$ for the countably generated free group $\mathbb{F} = \mathrm{FreeGroup}(\mathbb{N})$.

**Main declarations**

- `CStarAlgebra.GroupAlgebra`: the complex group $*$-algebra $\mathbb{C}[\Gamma]$ with involution $(\sum_g c_g g)^* = \sum_g \overline{c_g} g^{-1}$, $\ell^1$-norm `l1Norm`, unitary embedding `GroupAlgebra.ofGroup`, and universal property `GroupAlgebra.lift`
- `CStarAlgebra.IsCStarSeminorm`: predicate characterizing C*-seminorms on a complex $*$-algebra
- `CStarAlgebra.fullGroupCStarSeminorm`: maximal C*-seminorm on `GroupAlgebra Γ`
- `CStarAlgebra.fullGroupCStarKernel`: two-sided kernel ideal of `fullGroupCStarSeminorm`
- `CStarAlgebra.SeparatedGroupAlgebra`: separated quotient of `GroupAlgebra Γ` modulo the kernel
- `CStarAlgebra.GroupCStarAlgebra`: full group C*-algebra $C^*(\Gamma)$ with `CStarAlgebra`, unconditional `Nontrivial`, `ofGroup`, `ofGroupAlgebra`, `denseRange_ofGroupAlgebra`, `lift`, `hom_ext`, `map`, and `mapEquiv`
- `CStarAlgebra.surjective_of_denseRange_starAlgHom`: every unital $*$-algebra homomorphism between unital C*-algebras with dense range is surjective
- `CStarAlgebra.CountableFreeGroup`: countably generated free group $\mathrm{FreeGroup}(\mathbb{N})$
- `CStarAlgebra.GroupCStarAlgebra.instSeparableSpace`: separability of $C^*(\Gamma)$ for countable $\Gamma$
- `CStarAlgebra.exists_surjective_starAlgHom_from_countableFreeGroup`: surjective universality of $C^*(\mathbb{F})$ for separable unital C*-algebras

**Literature-linked results**

- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarModelTheory.FullGroupAlgebra (Full Group C*-Algebras and Surjective Universality of C*). (15 declarations; Powers 1975; Lance 1973; Haagerup & Thorbjørnsen 2005)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarModelTheory.FullGroupAlgebra (Full Group C*-Algebras and Surjective Universality of C*). (15 declarations; Powers 1975; Lance 1973; Haagerup & Thorbjørnsen 2005)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarModelTheory.FullGroupAlgebra (Full Group C*-Algebras and Surjective Universality of C*). (15 declarations; Powers 1975; Lance 1973; Haagerup & Thorbjørnsen 2005)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarModelTheory.FullGroupAlgebra (Full Group C*-Algebras and Surjective Universality of C*). (15 declarations; Powers 1975; Lance 1973; Haagerup & Thorbjørnsen 2005)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarModelTheory.FullGroupAlgebra (Full Group C*-Algebras and Surjective Universality of C*). (15 declarations; Powers 1975; Lance 1973; Haagerup & Thorbjørnsen 2005)

**Sources**: [Brown & Ozawa 2008](https://doi.org/10.1090/gsm/088), *C*-Algebras and Finite-Dimensional Approximations*; [Davidson 1996](https://doi.org/10.1090/fim/006), *C*-Algebras by Example*; [Powers 1975](https://doi.org/10.1215/s0012-7094-75-04213-1), *Simplicity of the C∗-algebra associated with the free group on two generators*; [Lance 1973](https://doi.org/10.1016/0022-1236(73)90021-9), *On nuclear C*-algebras*; [Haagerup & Thorbjørnsen 2005](https://doi.org/10.4007/annals.2005.162.711), *A new application of random matrices: Ext(C*_red(F_2)) is not a group*


### Continuous Keisler–Shelah Isomorphism Theorem and Semantic Axiomatizability

`PaperLib.Analysis.CStarModelTheory.KeislerShelah` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CStarModelTheory/KeislerShelah.lean) · 7 public theorems · 13 definitions · 1,463 lines

This module proves the continuous-logic Keisler–Shelah ultrapower isomorphism theorem for unital $C^*$-algebras from standard Lean axioms together with its characterization of syntactically axiomatizable classes via semantic closure:

1. **Continuous Keisler–Shelah isomorphism theorem (under standard Lean axioms)**:
- `CStarAlgebra.exists_cstarUltrapower_starAlgEquiv_of_elementarilyEquivalent`: any two elementarily equivalent unital $C^*$-algebras in `Type u` admit unital $*$-isomorphic $C^*$-ultrapowers $A^\omega \simeq⋆ₐ[\mathbb{C}] B^\omega$ over some index type `I : Type u` and ultrafilter `ω : Ultrafilter I`.
- `CStarAlgebra.cstarUltrapower_starAlgEquiv_iff_elementarilyEquivalent`: exact biconditional between elementary equivalence and existence of unital $*$-isomorphic ultrapowers.
2. **Semantic characterization of axiomatizability (under standard Lean axioms)**:
- `CStarAlgebra.isAxiomatizableClass_of_isSemanticallyAxiomatizableClass`, `CStarAlgebra.isAxiomatizableClass_iff_isSemanticallyAxiomatizableClass`: a class of unital $C^*$-algebras in `Type u` is syntactically axiomatizable if and only if it is semantically axiomatizable.
3. **Explicit base cases and hypothesis-sharpness witness (under standard Lean axioms)**:
- `CStarAlgebra.exists_cstarUltrapower_starAlgEquiv_self`, `CStarAlgebra.exists_cstarUltrapower_starAlgEquiv_of_starAlgEquiv`: ultrapower isomorphism for unital $*$-isomorphic algebras over `PUnit`.
- `CStarAlgebra.not_exists_cstarUltrapower_starAlgEquiv_complex_cstarMatrix_two`: sharpness witness showing that dropping elementary equivalence fails for $\mathbb{C}$ and $M_2(\mathbb{C})$.

**Main declarations**

- `CStarAlgebra.exists_cstarUltrapower_starAlgEquiv_of_elementarilyEquivalent`
- `CStarAlgebra.cstarUltrapower_starAlgEquiv_iff_elementarilyEquivalent`
- `CStarAlgebra.isAxiomatizableClass_of_isSemanticallyAxiomatizableClass`
- `CStarAlgebra.isAxiomatizableClass_iff_isSemanticallyAxiomatizableClass`
- `CStarAlgebra.exists_cstarUltrapower_starAlgEquiv_self`
- `CStarAlgebra.exists_cstarUltrapower_starAlgEquiv_of_starAlgEquiv`
- `CStarAlgebra.not_exists_cstarUltrapower_starAlgEquiv_complex_cstarMatrix_two`

**Literature-linked results**

- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarModelTheory.KeislerShelah (Continuous Keisler-Shelah Isomorphism Theorem and Semantic Axiomatizability). (7 declarations; Shelah 1971; Ben Yaacov, Berenstein, Henson & Usvyatsov 2008; Ge & Hadwin 2001)

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Brown & Ozawa 2008](https://doi.org/10.1090/gsm/088), *C*-Algebras and Finite-Dimensional Approximations*; [Shelah 1971](https://doi.org/10.1007/bf02771574), *Every two elementarily equivalent models have isomorphic ultrapowers*; [Ben Yaacov, Berenstein, Henson & Usvyatsov 2008](https://doi.org/10.1017/cbo9780511735219.011), *Model theory for metric structures*; [Ge & Hadwin 2001](https://doi.org/10.1007/978-3-0348-8374-0_17), *Ultraproducts of C*-algebras*


### Unital CPAP, Choi–Effros Lifting, the Local Lifting Property, and Kirchberg's Factorization

`PaperLib.Analysis.CStarModelTheory.LocalLifting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CStarModelTheory/LocalLifting.lean) · 55 public theorems · 7 definitions · 997 lines

Flags: states conjecture(s)

This module establishes the equivalence between contractive nuclearity (`CStarAlgebra.IsNuclearCStarAlgebra`) and the unital completely positive approximation property (`CStarAlgebra.HasUnitalCPAP`) for unital $C^*$-algebras, proves that every nuclear unital $C^*$-algebra has the weak expectation property (WEP) and quotient weak expectation property (QWEP), exhibits the principal-ultrafilter matrix ultraproduct nuclearity witness, formalizes operator subsystems and Kirchberg's local lifting property (LLP), proves the Choi–Effros contractive completely positive lifting theorem for matrix algebras $M_k(\mathbb{C})$, proves Kirchberg's factorization theorem ($\mathrm{QWEP} + \mathrm{LLP} \implies \mathrm{WEP}$), and states Kirchberg's weak QWEP conjecture.

**Main declarations**

- `CStarAlgebra.HasUnitalCPAP`, `CStarAlgebra.isNuclearCStarAlgebra_iff_hasUnitalCPAP`: unital completely positive approximation property through $M_k(\mathbb{C})$ and its equivalence with canonical contractive nuclearity `CStarAlgebra.IsNuclearCStarAlgebra`.
- `CStarAlgebra.IsNuclearCStarAlgebra.hasWEP`, `CStarAlgebra.IsNuclearCStarAlgebra.hasQWEP`, `CStarAlgebra.isNuclearCStarAlgebra_of_subsingleton`, `CStarAlgebra.isNuclearCStarAlgebra_cstarMatrix_complex`, `CStarAlgebra.isNuclearCStarAlgebra_complex`, `CStarAlgebra.isNuclearCStarAlgebra_matrixUltraproduct_pure`: WEP and QWEP of nuclear unital $C^*$-algebras and nuclearity witnesses including principal-ultrafilter matrix ultraproducts.
- `CStarAlgebra.IsOperatorSubsystem`, `CStarAlgebra.IsLocalCCPLift`, `CStarAlgebra.HasLLP`: operator subsystems, local contractive completely positive lifts, and Kirchberg's LLP.
- `CStarAlgebra.exists_ccpLift_cstarMatrix_complex`, `CStarAlgebra.hasLLP_cstarMatrix_complex`, `CStarAlgebra.hasLLP_complex`, `CStarAlgebra.hasLLP_of_subsingleton`: Choi–Effros contractive completely positive lifting theorem for $M_k(\mathbb{C})$ and LLP witnesses.
- `CStarAlgebra.hasWEP_of_hasQWEP_of_hasLLP`: Kirchberg's factorization of WEP into QWEP and LLP.
- `CStarAlgebra.IsWeakQWEPWitness`, `CStarAlgebra.WeakQWEPConjecture`, `CStarAlgebra.not_isWeakQWEPWitness_of_isNuclear`, `CStarAlgebra.not_isWeakQWEPWitness_matrixUltraproduct_pure`: Kirchberg's weak QWEP conjecture and nuclear non-witness theorems.

**Literature-linked results**

- *conjecture, close match* — Open Kirchberg weak QWEP conjecture asserting the existence of a non-nuclear unital C*-algebra having both Lance's weak expectation property (WEP) and Kirchberg's local lifting property (LLP). (1 declaration; Kirchberg 1993; Ozawa 2004)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarModelTheory.LocalLifting (Unital CPAP, Choi-Effros Lifting, the Local Lifting Property, and Kirchberg's Factorization). (15 declarations; Kirchberg 1993; Choi & Effros 1976; Arveson 1969)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarModelTheory.LocalLifting (Unital CPAP, Choi-Effros Lifting, the Local Lifting Property, and Kirchberg's Factorization). (15 declarations; Kirchberg 1993; Choi & Effros 1976; Arveson 1969)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarModelTheory.LocalLifting (Unital CPAP, Choi-Effros Lifting, the Local Lifting Property, and Kirchberg's Factorization). (15 declarations; Kirchberg 1993; Choi & Effros 1976; Arveson 1969)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarModelTheory.LocalLifting (Unital CPAP, Choi-Effros Lifting, the Local Lifting Property, and Kirchberg's Factorization). (10 declarations; Kirchberg 1993; Choi & Effros 1976; Arveson 1969)

**Sources**: [Brown & Ozawa 2008](https://doi.org/10.1090/gsm/088), *C*-Algebras and Finite-Dimensional Approximations*; [Paulsen 2003](https://doi.org/10.1017/cbo9780511546631), *Completely Bounded Maps and Operator Algebras*; [Kirchberg 1993](https://doi.org/10.1007/bf01232444), *On non-semisplit extensions, tensor products and exactness of group C*-algebras*; [Ozawa 2004](https://doi.org/10.1142/s0129167x04002417), *About the QWEP conjecture*; [Effros & Lance 1977](https://doi.org/10.1016/0001-8708(77)90085-8), *Tensor products of operator algebras*; [Choi & Effros 1976](https://doi.org/10.2307/1970968), *The Completely Positive Lifting Problem for C ∗ -algebras*; [Arveson 1969](https://doi.org/10.1007/bf02392388), *Subalgebras of C*-algebras*


### Bounded $\ell^\infty$-Products of Unital C*-Algebras

`PaperLib.Analysis.CStarModelTheory.LpProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CStarModelTheory/LpProduct.lean) · 44 public theorems · 9 definitions · 518 lines

This module defines `CStarAlgebra.CStarLpProduct`, a diamond-free type synonym for the $\ell^\infty$-product $\prod_{i \in I}^{\ell^\infty} A_i$ of an arbitrary indexed family of unital C*-algebras $A : I \to \mathrm{Type}^*$. Unlike Mathlib's `NormedRing (lp A ∞)` instance in `Mathlib.Analysis.CStarAlgebra.lpSpace`, which requires `[∀ i, Nontrivial (A i)]` via `NormOneClass`, `CStarLpProduct A` carries a full unital `CStarAlgebra` (and `CommCStarAlgebra` when each $A_i$ is commutative) structure for every family of unital C*-algebras, including families with trivial factors.

**Main declarations**

- `CStarAlgebra.CStarLpProduct`: diamond-free type synonym for `lp A ∞` for any family of unital C*-algebras.
- `CStarAlgebra.CStarLpProduct.toLp`, `CStarAlgebra.CStarLpProduct.ofLp`, `CStarAlgebra.CStarLpProduct.toLpLi`: canonical equivalences and $\mathbb{C}$-linear isometry equivalence with `lp A ∞`.
- `CStarAlgebra.CStarLpProduct.instCStarAlgebra`, `CStarAlgebra.CStarLpProduct.instCommCStarAlgebra`: unital (commutative) C*-algebra structures on `CStarLpProduct A` without nontriviality hypotheses.
- `CStarAlgebra.CStarLpProduct.ofFun`: constructor from uniformly bounded dependent families.
- `CStarAlgebra.CStarLpProduct.projStarAlgHom`: coordinate projection $\prod_{i \in I}^{\ell^\infty} A_i \to A_i$, proved surjective in `CStarAlgebra.CStarLpProduct.projStarAlgHom_surjective`.
- `CStarAlgebra.CStarLpProduct.diagStarAlgHom`: diagonal embedding $A \to \prod_{i \in I}^{\ell^\infty} A$, proved isometric for nonempty $I$ in `CStarAlgebra.CStarLpProduct.diagStarAlgHom_isometry`.
- `CStarAlgebra.CStarLpProduct.prodStarAlgHom`: universal product unital $*$-homomorphism $B \to \prod_{i \in I}^{\ell^\infty} A_i$ induced by a family $\varphi_i : B \to A_i$.
- `CStarAlgebra.CStarLpProduct.mapStarAlgHom`: functorial product unital $*$-homomorphism $\prod_{i \in I}^{\ell^\infty} A_i \to \prod_{i \in I}^{\ell^\infty} B_i$, proved surjective for families of surjective unital $*$-homomorphisms in `CStarAlgebra.CStarLpProduct.mapStarAlgHom_surjective`.

**Literature-linked results**

- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarModelTheory.LpProduct (Bounded C*-Products of Unital C*-Algebras). (15 declarations; Ge & Hadwin 2001; Ando & Haagerup 2014; Ben Yaacov, Berenstein, Henson & Usvyatsov 2008)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarModelTheory.LpProduct (Bounded C*-Products of Unital C*-Algebras). (15 declarations; Ge & Hadwin 2001; Ando & Haagerup 2014; Ben Yaacov, Berenstein, Henson & Usvyatsov 2008)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarModelTheory.LpProduct (Bounded C*-Products of Unital C*-Algebras). (14 declarations; Ge & Hadwin 2001; Ando & Haagerup 2014; Ben Yaacov, Berenstein, Henson & Usvyatsov 2008)

**Sources**: [Brown & Ozawa 2008](https://doi.org/10.1090/gsm/088), *C*-Algebras and Finite-Dimensional Approximations*; [Takesaki 1979](https://doi.org/10.1007/978-1-4612-6188-9), *Theory of Operator Algebras I*; [Ge & Hadwin 2001](https://doi.org/10.1007/978-3-0348-8374-0_17), *Ultraproducts of C*-algebras*; [Ando & Haagerup 2014](https://doi.org/10.1016/j.jfa.2014.03.013), *Ultraproducts of von Neumann algebras*; [Ben Yaacov, Berenstein, Henson & Usvyatsov 2008](https://doi.org/10.1017/cbo9780511735219.011), *Model theory for metric structures*


### Unique Tracial State and Uniform Spectral Gap for Matrix Ultraproducts

`PaperLib.Analysis.CStarModelTheory.MatrixTraceGap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CStarModelTheory/MatrixTraceGap.lean) · 2 public theorems · 19 definitions · 1,470 lines

This module proves two structural results for any unital $C^*$-algebra $B_0$ elementarily equivalent to a nonprincipal matrix ultraproduct $\prod_\omega M_{n+1}(\mathbb{C})$:

1. **Unique tracial state and infinite-dimensional GNS space** (`CStarAlgebra.existsUnique_tracialState_of_elementarilyEquivalent_matrixUltraproduct`): $B_0$ admits a unique tracial state $\tau$, and $L^2(B_0, \tau)$ is infinite-dimensional.
2. **Uniform quantum spectral gap** (`CStarAlgebra.not_approxCentral_contraction_of_elementarilyEquivalent_matrixUltraproduct`): combining 3D Fourier, clock, and $\mathrm{SL}_3$ transvection unitaries on $(\mathbb{Z}/p)^3$, the Margulis–Gabber–Galil spectral gap on $(\mathbb{Z}/p)^2$, and cyclic block shifts ($p \ge 13$ prime, $p^3 \le N < 8 p^3$, $N \ge 10648$) yields a $17$-unitary spectral gap in $M_N(\mathbb{C})$ transferring via continuous logic to refute approximately central contractions in $B_0$.

**Main declarations**

- `CStarAlgebra.existsUnique_tracialState_of_elementarilyEquivalent_matrixUltraproduct`
- `CStarAlgebra.not_approxCentral_contraction_of_elementarilyEquivalent_matrixUltraproduct`

**Literature-linked results**

- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarModelTheory.MatrixTraceGap (Unique Tracial State and Uniform Spectral Gap for Matrix Ultraproducts). (2 declarations; Ge & Hadwin 2001; Ando & Haagerup 2014; Ben Yaacov, Berenstein, Henson & Usvyatsov 2008)

**Sources**: [Brown & Ozawa 2008](https://doi.org/10.1090/gsm/088), *C*-Algebras and Finite-Dimensional Approximations*; [Takesaki 1979](https://doi.org/10.1007/978-1-4612-6188-9), *Theory of Operator Algebras I*; [Ge & Hadwin 2001](https://doi.org/10.1007/978-3-0348-8374-0_17), *Ultraproducts of C*-algebras*; [Ando & Haagerup 2014](https://doi.org/10.1016/j.jfa.2014.03.013), *Ultraproducts of von Neumann algebras*; [Ben Yaacov, Berenstein, Henson & Usvyatsov 2008](https://doi.org/10.1017/cbo9780511735219.011), *Model theory for metric structures*


### Downward Löwenheim–Skolem for Nuclear Unital $C^*$-Algebras

`PaperLib.Analysis.CStarModelTheory.NuclearSubmodel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CStarModelTheory/NuclearSubmodel.lean) · 19 public theorems · 10 definitions · 1,053 lines

This module develops a countable dense rational-polynomial fragment of continuous first-order logic for unital $C^*$-algebras (`CountableTerm`, `CountableFormula`), the continuous Tarski–Vaught criterion (`isElementarySubalgebra_of_tarskiVaught`), and a downward Löwenheim–Skolem theorem preserving `HasUnitalCPAP` (`exists_separable_elementarySubalgebra_hasUnitalCPAP`, `exists_separable_elementarySubalgebra_cpap`): every unital $C^*$-algebra `B : Type u` satisfying `HasUnitalCPAP B` admits a separable norm-closed elementary $*$-subalgebra `S : StarSubalgebra ℂ B` that also satisfies `HasUnitalCPAP S`.

**Main declarations**

- `CStarAlgebra.NuclearSubmodel.CountableTerm`, `CStarAlgebra.NuclearSubmodel.CountableTerm.toCStarTerm`: countable Gaussian-rational $*$-algebra terms and their embedding into `CStarTerm`.
- `CStarAlgebra.NuclearSubmodel.CountableFormula`, `CStarAlgebra.NuclearSubmodel.CountableFormula.toCStarFormula`: countable rational-polynomial continuous formulas and their embedding into `CStarFormula`.
- `CStarAlgebra.NuclearSubmodel.exists_countableFormula_approx`: uniform approximation of arbitrary continuous formulas by `CountableFormula` across all unital $C^*$-algebras.
- `CStarAlgebra.NuclearSubmodel.isElementarySubalgebra_of_tarskiVaught`: continuous Tarski–Vaught test via the countable dense fragment.
- `CStarAlgebra.NuclearSubmodel.exists_separable_elementarySubalgebra_hasUnitalCPAP`, `CStarAlgebra.NuclearSubmodel.exists_separable_elementarySubalgebra_cpap`: downward Löwenheim–Skolem producing a separable elementary subalgebra satisfying `HasUnitalCPAP`.
- `CStarAlgebra.NuclearSubmodel.nontrivial_of_elementarilyEquivalent`: preservation of nontriviality under elementary equivalence.

**Literature-linked results**

- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarModelTheory.NuclearSubmodel (Downward Löwenheim-Skolem for Nuclear Unital C*-Algebras). (15 declarations; Ben Yaacov, Berenstein, Henson & Usvyatsov 2008; Ge & Hadwin 2001; Kirchberg 1993)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarModelTheory.NuclearSubmodel (Downward Löwenheim-Skolem for Nuclear Unital C*-Algebras). (4 declarations; Ben Yaacov, Berenstein, Henson & Usvyatsov 2008; Ge & Hadwin 2001; Kirchberg 1993)

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Brown & Ozawa 2008](https://doi.org/10.1090/gsm/088), *C*-Algebras and Finite-Dimensional Approximations*; [Ben Yaacov, Berenstein, Henson & Usvyatsov 2008](https://doi.org/10.1017/cbo9780511735219.011), *Model theory for metric structures*; [Ge & Hadwin 2001](https://doi.org/10.1007/978-3-0348-8374-0_17), *Ultraproducts of C*-algebras*; [Kirchberg 1993](https://doi.org/10.1007/bf01232444), *On non-semisplit extensions, tensor products and exactness of group C*-algebras*


### Reduced Group $C^*$-Algebras and the Right Regular Commutant Property

`PaperLib.Analysis.CStarModelTheory.ReducedGroupAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CStarModelTheory/ReducedGroupAlgebra.lean) · 33 public theorems · 12 definitions · 524 lines

This module constructs the left and right regular unitary representations of an arbitrary group `Γ` on $\ell^2(\Gamma) = \mathrm{lp}(\lambda \_ : \Gamma \mapsto \mathbb{C}, 2)$, defines the reduced group $C^*$-algebra `CStarAlgebra.ReducedGroupCStarAlgebra Γ` ($C^*_r(\Gamma)$) as the norm-closed $*$-subalgebra of bounded operators on $\ell^2(\Gamma)$ generated by the image of the full group $C^*$-algebra under the left regular representation, establishes its fundamental properties (including canonical isomorphisms with $\mathbb{C}$ for trivial groups), and proves that every operator in $C^*_r(\Gamma)$ commutes with the right regular representation.

**Main declarations**

- `CStarAlgebra.L2Group`: the Hilbert space $\ell^2(\Gamma)$ of square-summable functions on `Γ`
- `CStarAlgebra.leftRegularEquiv`, `CStarAlgebra.rightRegularEquiv`: left and right translation by $g \in \Gamma$ as linear isometric equivalences `L2Group Γ ≃ₗᵢ[ℂ] L2Group Γ`
- `CStarAlgebra.leftRegularEquiv_comm_rightRegularEquiv`, `CStarAlgebra.leftRegularEquiv_single_one`: commutation of left and right regular translations and agreement on $\delta_1$ via inversion
- `CStarAlgebra.leftRegularUnitary`, `CStarAlgebra.leftRegularHom`: the left regular unitary representation and its lifted unital $*$-homomorphism from `GroupCStarAlgebra Γ`
- `CStarAlgebra.ReducedGroupCStarAlgebra`: the reduced group $C^*$-algebra $C^*_r(\Gamma)$ with `CStarAlgebra`, unconditional `Nontrivial`, and `SeparableSpace` for countable `Γ`
- `CStarAlgebra.canonicalQuotient`, `CStarAlgebra.denseRange_canonicalQuotient`, `CStarAlgebra.surjective_canonicalQuotient`, `CStarAlgebra.injective_canonicalQuotient_ofGroup`: canonical quotient $C^*(\Gamma) \twoheadrightarrow C^*_r(\Gamma)$ and faithful group embedding
- `CStarAlgebra.GroupCStarAlgebra.equivComplexOfSubsingleton`, `CStarAlgebra.ReducedGroupCStarAlgebra.equivComplexOfSubsingleton`: canonical unital $*$-isomorphisms $C^*(\Gamma) \cong \mathbb{C}$ and $C^*_r(\Gamma) \cong \mathbb{C}$ when `Γ` is a subsingleton group
- `CStarAlgebra.commute_rightRegular_of_mem_reducedGroupCStarAlgebra`: every operator in $C^*_r(\Gamma)$ commutes with every right regular translation operator on $\ell^2(\Gamma)$
- `CStarAlgebra.ReducedFreeGroupCStarAlgebra`: the reduced group $C^*$-algebra $C^*_r(\mathbb{F})$ of the countably generated free group `CountableFreeGroup`

**Literature-linked results**

- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarModelTheory.ReducedGroupAlgebra (Reduced Group C*-Algebras and the Right Regular Commutant Property). (15 declarations; Powers 1975; Lance 1973; Haagerup & Thorbjørnsen 2005)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarModelTheory.ReducedGroupAlgebra (Reduced Group C*-Algebras and the Right Regular Commutant Property). (15 declarations; Powers 1975; Lance 1973; Haagerup & Thorbjørnsen 2005)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarModelTheory.ReducedGroupAlgebra (Reduced Group C*-Algebras and the Right Regular Commutant Property). (3 declarations; Powers 1975; Lance 1973; Haagerup & Thorbjørnsen 2005)

**Sources**: [Brown & Ozawa 2008](https://doi.org/10.1090/gsm/088), *C*-Algebras and Finite-Dimensional Approximations*; [Davidson 1996](https://doi.org/10.1090/fim/006), *C*-Algebras by Example*; [Powers 1975](https://doi.org/10.1215/s0012-7094-75-04213-1), *Simplicity of the C∗-algebra associated with the free group on two generators*; [Lance 1973](https://doi.org/10.1016/0022-1236(73)90021-9), *On nuclear C*-algebras*; [Haagerup & Thorbjørnsen 2005](https://doi.org/10.4007/annals.2005.162.711), *A new application of random matrices: Ext(C*_red(F_2)) is not a group*


### Shelah's Combinatorial `< μ`-Consistent Function Family

`PaperLib.Analysis.CStarModelTheory.ShelahConsistency` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CStarModelTheory/ShelahConsistency.lean) · 18 public theorems · 13 definitions · 1,060 lines

Flags: 2 formalization caveats

This module formalizes the set-theoretic core of Shelah's GCH-free ultrapower isomorphism method (Shelah, *Every two elementarily equivalent models have isomorphic ultrapowers*, Israel J. Math. 10 (1971), 224–233, §2, Lemmas 1–3) under standard Lean axioms:

1. **Shelah's cardinal parameters and index carrier**:
- Given an infinite cardinal `θ : Cardinal.{u}`, `CStarAlgebra.shelahLam θ := 2 ^ θ` and `CStarAlgebra.shelahMu θ := sInf { ρ | shelahLam θ < 2 ^ ρ }` satisfy `ℵ₀ ≤ θ < shelahMu θ ≤ shelahLam θ < 2 ^ shelahMu θ`, `(shelahLam θ) ^ ρ ≤ shelahLam θ` for every `ρ < shelahMu θ`, and closure of `< shelahMu θ` under `< shelahMu θ`-indexed cardinal sums.
- `CStarAlgebra.ShelahIndex θ : Type u` has cardinality at most `shelahLam θ`, while `CStarAlgebra.ShelahTag θ` has cardinality `2 ^ shelahLam θ`, `CStarAlgebra.ShelahTarget θ` has cardinality `shelahMu θ`, and `CStarAlgebra.ShelahSmall θ` has cardinality `θ`.
2. **Shelah's `< μ`-consistency predicate and preservation theorems**:
- `CStarAlgebra.IsShelahConsistent`: `< shelahMu θ`-consistency of a tag family `F : Set (ShelahTag θ)`, a bounded-range witness family `G : Set (ShelahIndex θ → ShelahSmall θ)`, and a filter `D : Filter (ShelahIndex θ)`.
- `CStarAlgebra.isShelahConsistent_univ` (**Shelah's Lemma 1**): `(Set.univ, ∅, ⊤)` is `< shelahMu θ`-consistent.
- `CStarAlgebra.isShelahConsistent_directed`: preservation of `< shelahMu θ`-consistency along directed intersections of `F`, unions of `G`, and infima of `D`.
- `CStarAlgebra.isShelahConsistent_sdiff_singleton` (**Shelah's Lemma 2**): specializing one tag `B_star ∈ F₁` to realize a new filter subbase `E_new` via witness functions in `G`.
- `CStarAlgebra.exists_isShelahConsistent_insert` and `CStarAlgebra.exists_isShelahConsistent_union` (**Shelah's Lemma 3**): adjoining up to `κ` bounded-range witness functions removes at most `κ` tags from `F` via maximal pairwise disjoint failure supports.

**Main declarations**

- `CStarAlgebra.shelahLam`
- `CStarAlgebra.shelahMu`
- `CStarAlgebra.ShelahIndex`
- `CStarAlgebra.ShelahTag`
- `CStarAlgebra.ShelahTarget`
- `CStarAlgebra.ShelahSmall`
- `CStarAlgebra.shelahEmbed`
- `CStarAlgebra.shelahEval`
- `CStarAlgebra.IsShelahConsistent`
- `CStarAlgebra.isShelahConsistent_univ`
- `CStarAlgebra.isShelahConsistent_directed`
- `CStarAlgebra.isShelahConsistent_sdiff_singleton`
- `CStarAlgebra.exists_isShelahConsistent_insert`
- `CStarAlgebra.exists_isShelahConsistent_union`

**Literature-linked results**

- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarModelTheory.ShelahConsistency (Shelah's Combinatorial &lt; -Consistent Function Family). (15 declarations; Shelah 1971; Ben Yaacov, Berenstein, Henson & Usvyatsov 2008; Ge & Hadwin 2001)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarModelTheory.ShelahConsistency (Shelah's Combinatorial &lt; -Consistent Function Family). (3 declarations; Shelah 1971; Ben Yaacov, Berenstein, Henson & Usvyatsov 2008; Ge & Hadwin 2001)

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Brown & Ozawa 2008](https://doi.org/10.1090/gsm/088), *C*-Algebras and Finite-Dimensional Approximations*; [Shelah 1971](https://doi.org/10.1007/bf02771574), *Every two elementarily equivalent models have isomorphic ultrapowers*; [Ben Yaacov, Berenstein, Henson & Usvyatsov 2008](https://doi.org/10.1017/cbo9780511735219.011), *Model theory for metric structures*; [Ge & Hadwin 2001](https://doi.org/10.1007/978-3-0348-8374-0_17), *Ultraproducts of C*-algebras*


### Arveson Extension into $\mathcal{B}(\mathcal{H})$ and Equivalence of Spatial and Bidual WEP

`PaperLib.Analysis.CStarModelTheory.SpatialWEPBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CStarModelTheory/SpatialWEPBridge.lean) · 6 public theorems · 10 definitions · 1,121 lines

This module proves Arveson's extension theorem for unital completely positive maps into $\mathcal{B}(\mathcal{H}) = (\mathcal{H} \toL[\mathbb{C}] \mathcal{H})$ for an arbitrary complex Hilbert space $\mathcal{H}$, establishes descent of the bidual weak expectation property (`HasWEP`) along relatively weakly injective unital $*$-homomorphisms, and proves under standard Lean axioms that the Banach-bidual formulations `HasWEP` and `HasQWEP` are equivalent to Lance's spatial bicommutant weak expectation property `HasLanceWEP` and Kirchberg's quotient weak expectation property `HasKirchbergQWEP`, respectively.

**Main declarations**

- `CStarAlgebra.arveson_extension_boundedOperators`: every unital completely positive map $\psi : C \to \mathcal{B}(\mathcal{H})$ extends along any injective unital $*$-homomorphism $j : C \hookrightarrow B$ to a unital completely positive map $E : B \to \mathcal{B}(\mathcal{H})$.
- `CStarAlgebra.hasWEP_of_isRelativelyWeaklyInjective_of_hasWEP`, `CStarAlgebra.HasWEP.of_isRelativelyWeaklyInjective`: descent of `HasWEP` along relatively weakly injective unital $*$-homomorphisms.
- `CStarAlgebra.hasWEP_iff_hasLanceWEP`: equivalence between Banach-bidual `HasWEP` and Lance's spatial `HasLanceWEP`.
- `CStarAlgebra.hasQWEP_iff_hasKirchbergQWEP`: equivalence between surjective-homomorphic `HasQWEP` and ideal-quotient `HasKirchbergQWEP`.
- `CStarAlgebra.kirchbergQWEPConjecture_iff_forall_hasQWEP`: characterization of `KirchbergQWEPConjecture` in terms of `HasQWEP` on separable unital $C^*$-algebras.

**Literature-linked results**

- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarModelTheory.SpatialWEPBridge (Arveson Extension into C* and Equivalence of Spatial and Bidual WEP). (6 declarations; Kirchberg 1993; Choi & Effros 1976; Arveson 1969)

**Sources**: [Brown & Ozawa 2008](https://doi.org/10.1090/gsm/088), *C*-Algebras and Finite-Dimensional Approximations*; [Paulsen 2003](https://doi.org/10.1017/cbo9780511546631), *Completely Bounded Maps and Operator Algebras*; [Kirchberg 1993](https://doi.org/10.1007/bf01232444), *On non-semisplit extensions, tensor products and exactness of group C*-algebras*; [Choi & Effros 1976](https://doi.org/10.2307/1970968), *The Completely Positive Lifting Problem for C ∗ -algebras*; [Arveson 1969](https://doi.org/10.1007/bf02392388), *Subalgebras of C*-algebras*


### Finite, Subhomogeneous, and Purely Infinite Unital C*-Algebras

`PaperLib.Analysis.CStarModelTheory.Subhomogeneous` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CStarModelTheory/Subhomogeneous.lean) · 44 public theorems · 9 definitions · 673 lines

This module formalizes finite unital C*-algebras, subhomogeneous unital C*-algebras, and purely infinite simple unital C*-algebras, together with the unconditional structural results needed for the non-existence of a model companion for unital C*-algebras:

1. Every commutative unital C*-algebra and every complex matrix C*-algebra $M_n(\mathbb{C})$ is finite, and finiteness passes to $C(X, M_n(\mathbb{C}))$ for compact spaces $X$ and to C*-subalgebras along injective unital $*$-algebra homomorphisms.
2. On $\ell^2(\mathbb{N}, H)$ for any nontrivial complex Hilbert space $H$, the unilateral shift $S$ is a non-unitary isometry with $S^* S = 1$ and $\|1 - S S^*\| = 1$; in particular, $\mathcal{B}(\ell^2(\mathbb{N}))$ is neither finite nor subhomogeneous. Moreover, the diagonal action embeds $\mathcal{B}(H)$ faithfully into $\mathcal{B}(\ell^2(\mathbb{N}, H))$.
3. Every subhomogeneous unital C*-algebra embeds into $C(X, M_n(\mathbb{C}))$ for some $n$ and compact space $X$, and is therefore finite.
4. Under Cuntz's algebraic characterization of purely infinite simple unital C*-algebras (every nonzero $x$ satisfies $a x b = 1$ for some $a, b$, and the algebra is not scalar), the continuous functional calculus yields a non-unitary isometry, proving unconditionally that no purely infinite simple unital C*-algebra is finite or subhomogeneous.

**Main declarations**

- `CStarAlgebra.IsFiniteCStarAlgebra`: finiteness of a unital C*-algebra ($s^* s = 1 \implies s s^* = 1$).
- `CStarAlgebra.isFiniteCStarAlgebra_cstarMatrix_complex`: $M_n(\mathbb{C})$ is finite.
- `CStarAlgebra.isFiniteCStarAlgebra_continuousMap_cstarMatrix`: $C(X, M_n(\mathbb{C}))$ is finite.
- `CStarAlgebra.L2Seq`, `CStarAlgebra.L2Nat`: $\ell^2(\mathbb{N}, H)$ and $\ell^2(\mathbb{N})$.
- `CStarAlgebra.unilateralShiftOn`, `CStarAlgebra.unilateralShift`: the unilateral shift operator.
- `CStarAlgebra.diagActionOnL2Seq`: the injective diagonal $*$-homomorphism $\mathcal{B}(H) \to \mathcal{B}(\ell^2(\mathbb{N}, H))$.
- `CStarAlgebra.not_isFiniteCStarAlgebra_boundedOperators_l2Nat`: $\mathcal{B}(\ell^2(\mathbb{N}))$ is not finite.
- `CStarAlgebra.IsSubhomogeneous`: embeddability into $C(X, M_n(\mathbb{C}))$ for compact $X$.
- `CStarAlgebra.IsSubhomogeneous.isFiniteCStarAlgebra`: every subhomogeneous C*-algebra is finite.
- `CStarAlgebra.not_isSubhomogeneous_boundedOperators_l2Nat`: $\mathcal{B}(\ell^2(\mathbb{N}))$ is not subhomogeneous.
- `CStarAlgebra.IsPurelyInfiniteCStarAlgebra`: Cuntz's characterization of purely infinite simple unital C*-algebras.
- `CStarAlgebra.IsPurelyInfiniteCStarAlgebra.not_isFiniteCStarAlgebra`: no purely infinite simple unital C*-algebra is finite.
- `CStarAlgebra.IsPurelyInfiniteCStarAlgebra.not_isSubhomogeneous`: no purely infinite simple unital C*-algebra is subhomogeneous.

**Literature-linked results**

- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarModelTheory.Subhomogeneous (Finite, Subhomogeneous, and Purely Infinite Unital C*-Algebras). (15 declarations; Ge & Hadwin 2001; Ando & Haagerup 2014; Ben Yaacov, Berenstein, Henson & Usvyatsov 2008)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarModelTheory.Subhomogeneous (Finite, Subhomogeneous, and Purely Infinite Unital C*-Algebras). (15 declarations; Ge & Hadwin 2001; Ando & Haagerup 2014; Ben Yaacov, Berenstein, Henson & Usvyatsov 2008)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarModelTheory.Subhomogeneous (Finite, Subhomogeneous, and Purely Infinite Unital C*-Algebras). (14 declarations; Ge & Hadwin 2001; Ando & Haagerup 2014; Ben Yaacov, Berenstein, Henson & Usvyatsov 2008)

**Sources**: [Brown & Ozawa 2008](https://doi.org/10.1090/gsm/088), *C*-Algebras and Finite-Dimensional Approximations*; [Takesaki 1979](https://doi.org/10.1007/978-1-4612-6188-9), *Theory of Operator Algebras I*; [Ge & Hadwin 2001](https://doi.org/10.1007/978-3-0348-8374-0_17), *Ultraproducts of C*-algebras*; [Ando & Haagerup 2014](https://doi.org/10.1016/j.jfa.2014.03.013), *Ultraproducts of von Neumann algebras*; [Ben Yaacov, Berenstein, Henson & Usvyatsov 2008](https://doi.org/10.1017/cbo9780511735219.011), *Model theory for metric structures*


### Unique-Trace GNS Factors, Property $\Gamma$, and Asymptotically Central Contractions

`PaperLib.Analysis.CStarModelTheory.TracialGNSInjectivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CStarModelTheory/TracialGNSInjectivity.lean) · 4 public theorems · 4 definitions · 915 lines

This module analyzes the GNS von Neumann algebra $\pi_\tau(B)''$ associated to the unique tracial state $\tau$ of a unital complex $C^*$-algebra $B$. It establishes factoriality and Type $\mathrm{II}_1$ structure when the GNS Hilbert space $\mathcal{H}_\tau$ is infinite-dimensional, and combines Effros–Lance injectivity (`PaperLib.Analysis.CStarModelTheory.EffrosLance`) with Connes–Murray–von Neumann Property $\Gamma$ to produce asymptotically central contractions of near-unit $L^2(\tau)$-norm and vanishing trace in separable unital CPAP $C^*$-algebras.

**Main declarations**

- `CStarAlgebra.gnsVonNeumannAlgebra`, `CStarAlgebra.gnsVonNeumannAlgebraTrace`: the GNS von Neumann algebra $\pi_\tau(B)''$ on `τ.GNS` and its GNS vector state.
- `CStarAlgebra.isFactor_gnsVonNeumannAlgebra_of_unique_tracialState`, `CStarAlgebra.isTypeII1Factor_gnsVonNeumannAlgebra_of_unique_tracialState`: factoriality and Type $\mathrm{II}_1$ structure when `τ` is the unique tracial state and `τ.GNS` is infinite-dimensional.
- `CStarAlgebra.hasPropertyGamma_gnsVonNeumannAlgebra_of_hasUnitalCPAP`, `CStarAlgebra.exists_approxCentral_contraction_of_hasUnitalCPAP`: Property $\Gamma$ and asymptotically central contractions for separable unital CPAP $C^*$-algebras with unique trace.

**Literature-linked results**

- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarModelTheory.TracialGNSInjectivity (Unique-Trace GNS Factors, Property C*, and Asymptotically Central Contractions). (4 declarations; Ge & Hadwin 2001; Ando & Haagerup 2014; Ben Yaacov, Berenstein, Henson & Usvyatsov 2008)

**Sources**: [Brown & Ozawa 2008](https://doi.org/10.1090/gsm/088), *C*-Algebras and Finite-Dimensional Approximations*; [Takesaki 1979](https://doi.org/10.1007/978-1-4612-6188-9), *Theory of Operator Algebras I*; [Ge & Hadwin 2001](https://doi.org/10.1007/978-3-0348-8374-0_17), *Ultraproducts of C*-algebras*; [Ando & Haagerup 2014](https://doi.org/10.1016/j.jfa.2014.03.013), *Ultraproducts of von Neumann algebras*; [Ben Yaacov, Berenstein, Henson & Usvyatsov 2008](https://doi.org/10.1017/cbo9780511735219.011), *Model theory for metric structures*


### Ultrapower Weak Expectations, Matrix Ultraproduct QWEP, and Directed-Subalgebra Permanence

`PaperLib.Analysis.CStarModelTheory.UltrapowerWEP` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CStarModelTheory/UltrapowerWEP.lean) · 20 public theorems · 5 definitions · 559 lines

This module develops the canonical weak-$*$ ultralimit map from a $C^*$-ultrapower $A^\omega$ into the Banach-space bidual $A^{**}$, establishes the ultrapower criterion for relative weak injectivity together with ultraroot stability of WEP, proves unconditionally that every $C^*$-ultraproduct of finite-dimensional complex matrix algebras—in particular $\prod_\omega M_{n+1}(\mathbb{C})$—has Kirchberg's QWEP, and proves the Brown–Ozawa permanence principle that any class of unital $C^*$-algebras closed under $C^*$-ultraproducts and under descent along relatively weakly injective unital $*$-homomorphisms is closed under directed unions of closed $*$-subalgebras.

**Main declarations**

- `CStarAlgebra.ultrapowerToBidual`: canonical weak-$*$ ultralimit u.c.p. bidual map $A^\omega \to A^{**}$ sending $[x]_\omega \mapsto \lim_{i \to \omega} \widehat{x_i}$.
- `CStarAlgebra.ultrapowerToBidual_mk_tendsto`, `CStarAlgebra.ultrapowerToBidual_mk_eval_tendsto`, `CStarAlgebra.ultrapowerToBidual_mk_apply`, `CStarAlgebra.ultrapowerToBidual_diag`: weak-$*$ convergence, scalar limit formula, and diagonal-restriction API for `ultrapowerToBidual`.
- `CStarAlgebra.isRelativelyWeaklyInjective_of_ucpMap_to_cstarUltrapower`, `CStarAlgebra.isRelativelyWeaklyInjective_of_ucpBidualMap_to_cstarUltrapower`, `CStarAlgebra.isRelativelyWeaklyInjective_ultrapowerDiag`: ultrapower criteria for relative weak injectivity and relative weak injectivity of $A \hookrightarrow A^\omega$.
- `CStarAlgebra.isometry_cstarUltraproduct_mapStarAlgHom`, `CStarAlgebra.injective_cstarUltraproduct_mapStarAlgHom`: functorial ultraproduct maps of injective unital $*$-homomorphisms are isometric and hence injective.
- `CStarAlgebra.hasWEP_of_cstarUltrapower_hasWEP`: WEP descends from $A^\omega$ to $A$.
- `CStarAlgebra.hasQWEP_cstarUltraproduct_cstarMatrix_complex`, `CStarAlgebra.hasQWEP_matrixUltraproduct`, `CStarAlgebra.hasQWEP_cstarUltrapower_cstarMatrix_complex`: unconditional QWEP of ultraproducts and ultrapowers of complex matrix $C^*$-algebras and of $\prod_\omega M_{n+1}(\mathbb{C})$.
- `CStarAlgebra.isClosedUnderDirectedSubalgebras_of_cstarUltraproduct_of_rwi`: closure under directed unions of closed $*$-subalgebras from closure under $C^*$-ultraproducts and descent along relatively weakly injective unital $*$-homomorphisms.

**Literature-linked results**

- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarModelTheory.UltrapowerWEP (Ultrapower Weak Expectations, Matrix Ultraproduct QWEP, and Directed-Subalgebra Permanence). (15 declarations; Junge & Pisier 1995; Ozawa 2004; Kirchberg 1993)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarModelTheory.UltrapowerWEP (Ultrapower Weak Expectations, Matrix Ultraproduct QWEP, and Directed-Subalgebra Permanence). (5 declarations; Junge & Pisier 1995; Ozawa 2004; Kirchberg 1993)

**Sources**: [Brown & Ozawa 2008](https://doi.org/10.1090/gsm/088), *C*-Algebras and Finite-Dimensional Approximations*; [Pisier 2003](https://doi.org/10.1017/cbo9781107360235), *Introduction to Operator Space Theory*; [Junge & Pisier 1995](https://doi.org/10.1007/bf01895670), *Bilinear forms on exact operator spaces and B(H) x B(H)*; [Ozawa 2004](https://doi.org/10.1142/s0129167x04002417), *About the QWEP conjecture*; [Kirchberg 1993](https://doi.org/10.1007/bf01232444), *On non-semisplit extensions, tensor products and exactness of group C*-algebras*


### Weak Conditional Expectations, WEP, QWEP, Arveson Extension, and Injectivity of $\mathcal{B}(H)$

`PaperLib.Analysis.CStarModelTheory.WEP` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CStarModelTheory/WEP.lean) · 38 public theorems · 10 definitions · 960 lines

This module formalizes weak conditional expectations, relative weak injectivity, Lance's weak expectation property (WEP), and Kirchberg's QWEP for unital C*-algebras, together with three unconditional injectivity theorems:

1. **Arveson's Extension Theorem for $M_k(\mathbb{C})$** (`CStarAlgebra.arveson_extension_cstarMatrix`), proved via the Choi state and Hahn–Banach.
2. **WEP of $\ell^\infty$-products of matrix algebras** (`CStarAlgebra.hasWEP_cstarLpProduct_cstarMatrix_complex`).
3. **Injectivity and WEP of $\mathcal{B}(H)$** (`CStarAlgebra.hasWEP_boundedOperators`), proved by finite-dimensional compressions, Arveson extension, and weak-operator ultralimits.

**Main declarations**

- `CStarAlgebra.IsWeakConditionalExpectation`, `CStarAlgebra.IsRelativelyWeaklyInjective`, `CStarAlgebra.HasWEP`, `CStarAlgebra.HasQWEP`: core predicates and functorial API.
- `CStarAlgebra.arveson_extension_cstarMatrix`, `CStarAlgebra.hasWEP_cstarMatrix_complex`, `CStarAlgebra.hasQWEP_cstarMatrix_complex`, `CStarAlgebra.hasWEP_complex`, `CStarAlgebra.hasQWEP_complex`, `CStarAlgebra.hasWEP_punit`.
- `CStarAlgebra.cstarLpProduct_nonneg_iff`, `CStarAlgebra.cstarMatrix_cstarLpProduct_nonneg_iff`, `CStarAlgebra.hasWEP_cstarLpProduct_cstarMatrix_complex`.
- `CStarAlgebra.hasWEP_boundedOperators`, `CStarAlgebra.hasQWEP_boundedOperators`.

**Literature-linked results**

- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarModelTheory.WEP (Weak Conditional Expectations, WEP, QWEP, Arveson Extension, and Injectivity of C*). (15 declarations; Kirchberg 1993; Choi & Effros 1976; Arveson 1969)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarModelTheory.WEP (Weak Conditional Expectations, WEP, QWEP, Arveson Extension, and Injectivity of C*). (15 declarations; Kirchberg 1993; Choi & Effros 1976; Arveson 1969)
- *theorem, close match* — Proved C*-algebraic, Hilbert C*-module, and model-theoretic results in CStarModelTheory.WEP (Weak Conditional Expectations, WEP, QWEP, Arveson Extension, and Injectivity of C*). (8 declarations; Kirchberg 1993; Choi & Effros 1976; Arveson 1969)

**Sources**: [Brown & Ozawa 2008](https://doi.org/10.1090/gsm/088), *C*-Algebras and Finite-Dimensional Approximations*; [Paulsen 2003](https://doi.org/10.1017/cbo9780511546631), *Completely Bounded Maps and Operator Algebras*; [Kirchberg 1993](https://doi.org/10.1007/bf01232444), *On non-semisplit extensions, tensor products and exactness of group C*-algebras*; [Effros & Lance 1977](https://doi.org/10.1016/0001-8708(77)90085-8), *Tensor products of operator algebras*; [Choi & Effros 1976](https://doi.org/10.2307/1970968), *The Completely Positive Lifting Problem for C ∗ -algebras*; [Arveson 1969](https://doi.org/10.1007/bf02392388), *Subalgebras of C*-algebras*


