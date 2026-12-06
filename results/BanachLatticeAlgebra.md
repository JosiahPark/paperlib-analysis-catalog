# Banach Lattice Algebra

Area `PaperLib.Analysis.BanachLatticeAlgebra` of DeepMind's PaperLib: 8 modules, 631 public theorems, 109 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 80 | Banach Lattice Algebras, Lattice-Algebra Ideals, and the Kakutani–Martignon Theorem |
| `Center` | 123 | Central Operators, Orthomorphisms, and the Principal-Unit Ideal |
| `ComplexSpectrum` | 29 | Complex Lattice Homomorphisms and the Schaefer–Wolff–Arendt Theorem |
| `ComplexUnitIdeal` | 50 | Complex Order Ideals, the Complex Principal-Unit Ideal, and Wickstead's Representation Question |
| `Complexification` | 111 | Complexification of Banach Lattices, Complex Modulus, and Huijsmans's Inequality |
| `ConvolutionAlgebra` | 71 | Signed Measure Convolution and Group $L^1$ Banach Lattice Algebras |
| `DirectSum` | 51 | $\ell_p$-Direct Sums of Banach Lattice Algebras |
| `RegularOperator` | 116 | Regular Operators, the Regular Norm, and Band Projections on Banach Lattices |

### Banach Lattice Algebras, Lattice-Algebra Ideals, and the Kakutani–Martignon Theorem

`PaperLib.Analysis.BanachLatticeAlgebra.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachLatticeAlgebra/Basic.lean) · 80 public theorems · 19 definitions · 1,486 lines

This module develops real Banach lattice algebras, lattice-algebra ideals and quotients, principal order-unit ideals, and the Kakutani–Martignon isometric representation theorem for `AM`-algebras with unit:

1. **Lattice-ordered rings and positivity of the identity**: `BanachLatticeAlgebra.IsLatticeOrderedRing`, `BanachLatticeAlgebra.abs_mul_le`, Bernau–Huijsmans identity positivity (`BanachLatticeAlgebra.one_nonneg_of_norm_one_le`, `BanachLatticeAlgebra.one_nonneg`), `BanachLatticeAlgebra.IsNonnegElem`, and `BanachLatticeAlgebra.IsAMAlgebraWithUnit` with `instIsAMAlgebraWithUnitContinuousMap`.
2. **Principal order-unit ideals (`BanachLatticeAlgebra.OrderUnitIdeal u`)**: order-unit gauge norm, `NormedAddCommGroup`, `NormedSpace ℝ`, `HasSolidNorm`, `HasAMNorm`, `CompleteSpace`, Riesz-homomorphism separation (`BanachLatticeAlgebra.OrderUnitIdeal.le_iff_forall_rieszHom`), and Kakutani's isometric Banach-lattice representation (`BanachLatticeAlgebra.OrderUnitIdeal.exists_linearIsometryEquiv_continuousMap`).
3. **Lattice-algebra ideals and quotients**: `BanachLatticeAlgebra.IsIdeal`, `BanachLatticeAlgebra.IsMaximalIdeal`, `BanachLatticeAlgebra.principalIdeal`, closure stability, unit-ball separation `1 ≤ ‖1 - x‖`, Zorn existence and closedness of maximal ideals, and the normed lattice-algebra quotient `BanachLatticeAlgebra.Quotient I`.
4. **Martignon uniqueness and Kakutani–Martignon representation**: `ContinuousMap.eq_mul_of_bilinear_nonneg_one`, `BanachLatticeAlgebra.exists_linearIsometryEquiv_continuousMap_mul`, `BanachLatticeAlgebra.exists_algEquiv_continuousMap`, and `BanachLatticeAlgebra.mul_comm`.

**Main declarations**

- `BanachLatticeAlgebra.IsLatticeOrderedRing`, `BanachLatticeAlgebra.isLatticeOrderedRing_iff`, `BanachLatticeAlgebra.abs_mul_le`, `BanachLatticeAlgebra.one_nonneg_of_norm_one_le`, `BanachLatticeAlgebra.one_nonneg`, `BanachLatticeAlgebra.IsNonnegElem`
- `BanachLatticeAlgebra.IsAMAlgebraWithUnit`, `BanachLatticeAlgebra.isAMAlgebraWithUnit_iff`, `BanachLatticeAlgebra.abs_le_norm_smul_one`, `BanachLatticeAlgebra.abs_le_smul_one_iff`, `BanachLatticeAlgebra.instIsAMAlgebraWithUnitContinuousMap`
- `BanachLatticeAlgebra.orderUnitSubmodule`, `BanachLatticeAlgebra.OrderUnitIdeal`, `BanachLatticeAlgebra.OrderUnitIdeal.unit`, `BanachLatticeAlgebra.OrderUnitIdeal.abs_val_le_norm_smul`, `BanachLatticeAlgebra.OrderUnitIdeal.norm_val_le`, `BanachLatticeAlgebra.OrderUnitIdeal.norm_unit`, `BanachLatticeAlgebra.OrderUnitIdeal.le_iff_forall_rieszHom`, `BanachLatticeAlgebra.OrderUnitIdeal.exists_linearIsometryEquiv_continuousMap`
- `BanachLatticeAlgebra.IsIdeal`, `BanachLatticeAlgebra.IsMaximalIdeal`, `BanachLatticeAlgebra.principalIdeal`, `BanachLatticeAlgebra.IsIdeal.topologicalClosure`, `BanachLatticeAlgebra.IsIdeal.exists_isMaximalIdeal_le`, `BanachLatticeAlgebra.IsMaximalIdeal.isClosed`, `BanachLatticeAlgebra.Quotient`
- `ContinuousMap.eq_mul_of_bilinear_nonneg_one`, `BanachLatticeAlgebra.exists_linearIsometryEquiv_continuousMap_mul`, `BanachLatticeAlgebra.exists_algEquiv_continuousMap`, `BanachLatticeAlgebra.mul_comm`

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for real Banach lattice algebras, lattice-algebra ideals and quotients, principal order-unit ideals, and AM-algebra representations. (80 declarations; Aliprantis & Burkinshaw 2006; Kakutani 1941)

**Sources**: [Meyer-Nieberg 1991](https://doi.org/10.1007/978-3-642-76724-1), *Banach Lattices*; [Schaefer 1974](https://doi.org/10.1007/978-3-642-65970-6), *Banach Lattices and Positive Operators*; [Aliprantis & Burkinshaw 2006](https://doi.org/10.1007/978-1-4020-5008-4), *Positive Operators*; [Kakutani 1941](https://doi.org/10.2307/1968778), *Concrete Representation of Abstract (M)-Spaces (A characterization of the Space of Continuous Functions)*


### Central Operators, Orthomorphisms, and the Principal-Unit Ideal

`PaperLib.Analysis.BanachLatticeAlgebra.Center` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachLatticeAlgebra/Center.lean) · 123 public theorems · 9 definitions · 1,443 lines

This module develops central operators, orthomorphisms, band-preserving operators, the principal order-unit ideal $A_e$ of a unital Banach lattice algebra, and Wickstead's theorem on the center $\mathcal{Z}(X)$ of a real Banach lattice:

1. **Abramovich–Veksler–Koldunov equivalence**: `IsCentral ↔ IsOrthomorphism ↔ IsBandPreserving` on any real normed Riesz space, with the sharp norm bound `|T x| ≤ ‖T‖ • |x|`.
2. **Principal-unit ideal `BanachLatticeAlgebra.OrderUnitIdeal (1 : A)`**: commutative `AM`-algebra structure, isometric `C(K, ℝ)` representation, `orderUnitSubmodule (1 : A) = principalBand (1 : A)` as a projection band in `A`, and inverse-closedness in `A`.
3. **Wickstead's theorem on `BanachLatticeAlgebra.CentralOperator X`**: modulus and Riesz lattice structure on any complete Banach lattice `X`, commutative `AM`-algebra structure, inverse-closedness, and Dedekind-complete identification with `BanachLatticeAlgebra.OrderUnitIdeal (1 : BanachLatticeAlgebra.RegularOperator X X)`.
4. **Non-vacuity and separation witnesses** on `Fin 2 → ℝ`.

**Main declarations**

- `ContinuousLinearMap.IsCentral`, `ContinuousLinearMap.IsOrthomorphism`, `ContinuousLinearMap.IsBandPreserving`, `ContinuousLinearMap.isCentral_iff_isOrthomorphism`, `ContinuousLinearMap.isOrthomorphism_iff_isBandPreserving`, `ContinuousLinearMap.isCentral_iff_isBandPreserving`, `ContinuousLinearMap.IsCentral.abs_apply_le_opNorm_smul`
- `BanachLatticeAlgebra.OrderUnitIdeal.instRing`, `BanachLatticeAlgebra.OrderUnitIdeal.instCommRing`, `BanachLatticeAlgebra.OrderUnitIdeal.instNormedRing`, `BanachLatticeAlgebra.OrderUnitIdeal.instNormedAlgebra`, `BanachLatticeAlgebra.OrderUnitIdeal.instIsAMAlgebraWithUnit`, `BanachLatticeAlgebra.OrderUnitIdeal.exists_algEquiv_continuousMap`, `BanachLatticeAlgebra.OrderUnitIdeal.isUnit_iff_isUnit_val`, `BanachLatticeAlgebra.mul_comm_of_mem_orderUnitSubmodule_one`, `BanachLatticeAlgebra.orderUnitSubmodule_one_eq_principalBand`, `BanachLatticeAlgebra.isProjectionBand_orderUnitSubmodule_one`, `BanachLatticeAlgebra.inv_mem_orderUnitSubmodule_one`
- `BanachLatticeAlgebra.CentralOperator`, `BanachLatticeAlgebra.CentralOperator.instLattice`, `BanachLatticeAlgebra.CentralOperator.instCommRing`, `BanachLatticeAlgebra.CentralOperator.instIsAMAlgebraWithUnit`, `BanachLatticeAlgebra.CentralOperator.instIsNonnegElemOne`, `BanachLatticeAlgebra.CentralOperator.abs_apply_of_nonneg`, `BanachLatticeAlgebra.CentralOperator.abs_apply_abs`, `BanachLatticeAlgebra.CentralOperator.exists_algEquiv_continuousMap`, `BanachLatticeAlgebra.CentralOperator.isUnit_toContinuousLinearMap_iff`, `BanachLatticeAlgebra.CentralOperator.isUnit_toRegularOperator_iff`, `BanachLatticeAlgebra.CentralOperator.range_toRegularOperator_eq_orderUnitSubmodule_one`, `BanachLatticeAlgebra.CentralOperator.equivOrderUnitIdealOne`

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for central operators, orthomorphisms, band-preserving operators, and the center of a real Banach lattice and unital Banach lattice algebra. (123 declarations; Duhoux & Meyer 1983; Wickstead 2015; Schaefer 1974)

**Sources**: [Meyer-Nieberg 1991](https://doi.org/10.1007/978-3-642-76724-1), *Banach Lattices*; [Aliprantis & Burkinshaw 2006](https://doi.org/10.1007/978-1-4020-5008-4), *Positive Operators*; [Duhoux & Meyer 1983](https://doi.org/10.1007/bf01766018), *Extended orthomorphisms on Archimedean Riesz spaces*; [Wickstead 2015](https://doi.org/10.1007/s11117-015-0387-8), *Banach lattice algebras: some questions, but very few answers*; [Schaefer 1974](https://doi.org/10.1007/978-3-642-65970-6), *Banach Lattices and Positive Operators*


### Complex Lattice Homomorphisms and the Schaefer–Wolff–Arendt Theorem

`PaperLib.Analysis.BanachLatticeAlgebra.ComplexSpectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachLatticeAlgebra/ComplexSpectrum.lean) · 29 public theorems · 12 definitions · 1,477 lines

This module develops operator and spectral theory for complexified Banach lattices under standard Lean axioms:

1. **Complex lattice homomorphisms, isomorphisms, and complex center**: `IsComplexLatticeHom`, `IsComplexLatticeIso`, and `IsComplexCentral` on `BanachLatticeAlgebra.BanachLatticeComplexification`, with complete characterizations via Riesz homomorphisms, join-preserving continuous linear equivalences, and `rePart` / `imPart` central operators.
2. **Schaefer–Wolff–Arendt theorem (`schaefer_wolff_arendt`)**: a complex lattice isomorphism `T` on `BanachLatticeAlgebra.BanachLatticeComplexification X` is complex central if and only if `spectrum ℂ T ⊆ [0, ∞)`, proved without Dedekind completeness on `X` via inverse-closedness of `(BanachLatticeAlgebra.CentralOperator X)_ℂ`, order-dualization to `BanachLatticeAlgebra.RegularOperator X ℝ`, and Boolean-algebra orbit dichotomy on `BanachLatticeAlgebra.BandProjection`.

**Main declarations**

- `BanachLatticeAlgebra.BanachLatticeComplexification.IsComplexLatticeHom`, `BanachLatticeAlgebra.BanachLatticeComplexification.isComplexLatticeHom_iff_exists_map_sup`, `BanachLatticeAlgebra.BanachLatticeComplexification.IsComplexLatticeIso`, `BanachLatticeAlgebra.BanachLatticeComplexification.isComplexLatticeIso_iff_exists_equiv`, `BanachLatticeAlgebra.BanachLatticeComplexification.IsComplexCentral`, `BanachLatticeAlgebra.BanachLatticeComplexification.isComplexCentral_complexify_iff`, `BanachLatticeAlgebra.BanachLatticeComplexification.isComplexCentral_iff_rePart_and_imPart`
- `BanachLatticeAlgebra.BanachLatticeComplexification.schaefer_wolff_arendt`, `BanachLatticeAlgebra.BanachLatticeComplexification.schaefer_wolff_arendt_subset`, `BanachLatticeAlgebra.BanachLatticeComplexification.finTwoSwap_isComplexLatticeIso_not_central`

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for complex lattice homomorphisms, complex lattice isomorphisms, and the Schaefer–Wolff–Arendt spectral theorem. (29 declarations; Schaefer, Wolff & Arendt 1978; Arendt, Grabosch, Greiner et al. 1986)

**Sources**: [Schaefer 1974](https://doi.org/10.1007/978-3-642-65970-6), *Banach Lattices and Positive Operators*; [Meyer-Nieberg 1991](https://doi.org/10.1007/978-3-642-76724-1), *Banach Lattices*; [Schaefer, Wolff & Arendt 1978](https://doi.org/10.1007/bf01174818), *On lattice isomorphisms with positive real spectrum and groups of positive operators*; [Arendt, Grabosch, Greiner et al. 1986](https://doi.org/10.1007/bfb0074922), *One-parameter Semigroups of Positive Operators*


### Complex Order Ideals, the Complex Principal-Unit Ideal, and Wickstead's Representation Question

`PaperLib.Analysis.BanachLatticeAlgebra.ComplexUnitIdeal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachLatticeAlgebra/ComplexUnitIdeal.lean) · 50 public theorems · 17 definitions · 1,167 lines

Flags: states conjecture(s)

This module develops solid complex order ideals, the structure and isometric Kakutani–Martignon representation of the complex principal-unit ideal `(A_ℂ)_1 = (A_1)_ℂ` of a unital Banach lattice algebra, and Wickstead's isometric regular-operator representation question under standard Lean axioms:

1. **Complex order ideals and disjoint complements**: `IsComplexOrderIdeal`, `realPartOrderIdeal`, `complexOrderIdeal`, and `complexDisjointComplement` on `BanachLatticeAlgebra.BanachLatticeComplexification X`, characterizing solid `ℂ`-subspaces as complexifications of real order ideals.
2. **Complex principal-unit ideal (`embedOrderUnitIdeal`, `norm_embedOrderUnitIdeal`)**: for any unital Banach lattice algebra `A`, `(A_ℂ)_1` coincides with `(A_1)_ℂ`, forms a direct-sum projection band `A_ℂ = (A_ℂ)_1 ⊕ ((A_ℂ)_1)^d` via `complexUnitBandProj`, is inverse-closed in `A_ℂ` with `spectrum ℂ (embedOrderUnitIdeal z) = spectrum ℂ z`, embeds isometrically onto `C(K, ℂ)`, and under `[NormOneClass A]` satisfies `‖embedOrderUnitIdeal z‖ = ‖z‖`, `ENNReal.ofReal ‖embedOrderUnitIdeal z‖ = spectralRadius ℂ (embedOrderUnitIdeal z)`, and the real ambient-norm identity `BanachLatticeAlgebra.OrderUnitIdeal.norm_val_eq_norm : ‖(x.val : A)‖ = ‖x‖`.
3. **Wickstead's isometric representation conjecture**: `HasIsometricRegularOperatorRepresentation`, `WicksteadRepresentationConjectureUniv`, and `WicksteadRepresentationConjecture` (Wickstead, *Positivity* 21 (2017), Question 5.3), together with unconditional positive proofs for `BanachLatticeAlgebra.RegularOperator X X` (Dedekind complete `X`) and every unital `AM`-algebra.

**Main declarations**

- `BanachLatticeAlgebra.BanachLatticeComplexification.IsComplexOrderIdeal`, `realPartOrderIdeal`, `isComplexOrderIdeal_iff_realPartOrderIdeal`, `complexOrderIdeal`, `complexDisjointComplement`, `mem_complexOrderIdeal_one_iff`, `embedOrderUnitIdeal`, `complexUnitBandProj`, `isCompl_complexOrderIdeal_one`, `inv_mem_complexOrderIdeal_one`, `isUnit_embedOrderUnitIdeal_iff`, `spectrum_embedOrderUnitIdeal`, `exists_algEquiv_continuousMap_orderUnitIdeal`, `ofReal_norm_eq_spectralRadius_orderUnitIdeal`, `norm_embedOrderUnitIdeal`, `ofReal_norm_eq_spectralRadius_embedOrderUnitIdeal`, `BanachLatticeAlgebra.OrderUnitIdeal.norm_val_eq_norm`, `BanachLatticeAlgebra.OrderUnitIdeal.exists_algEquiv_continuousMap_norm_val`
- `BanachLatticeAlgebra.HasIsometricRegularOperatorRepresentation`, `BanachLatticeAlgebra.WicksteadRepresentationConjectureUniv`, `BanachLatticeAlgebra.WicksteadRepresentationConjecture`, `BanachLatticeAlgebra.RegularOperator.hasIsometricRegularOperatorRepresentation`, `BanachLatticeAlgebra.IsAMAlgebraWithUnit.hasIsometricRegularOperatorRepresentation`

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for solid complex order ideals, the complex principal-unit ideal of a unital Banach lattice algebra, and isometric regular-operator representation predicates. (50 declarations; Wickstead 2015; Huijsmans 1988; Aliprantis & Burkinshaw 2006)
- *conjecture, exact match* — Open Wickstead representation question (universe-polymorphic statement): whether every Banach lattice algebra admits an isometric lattice-algebra representation into the regular operators on a Banach lattice. (1 declaration; Wickstead 2015; Huijsmans 1988)
- *conjecture, exact match* — Open Wickstead representation question: whether every Banach lattice algebra admits an isometric lattice-algebra representation into the regular operators on a Banach lattice. (1 declaration; Wickstead 2015; Huijsmans 1988)

**Sources**: [Meyer-Nieberg 1991](https://doi.org/10.1007/978-3-642-76724-1), *Banach Lattices*; [Schaefer 1974](https://doi.org/10.1007/978-3-642-65970-6), *Banach Lattices and Positive Operators*; [Wickstead 2015](https://doi.org/10.1007/s11117-015-0387-8), *Banach lattice algebras: some questions, but very few answers*; [Huijsmans 1988](https://doi.org/10.1016/1385-7258(88)90006-6), *Elements with unit spectrum in a Banach lattice algebra*; [Aliprantis & Burkinshaw 2006](https://doi.org/10.1007/978-1-4020-5008-4), *Positive Operators*


### Complexification of Banach Lattices, Complex Modulus, and Huijsmans's Inequality

`PaperLib.Analysis.BanachLatticeAlgebra.Complexification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachLatticeAlgebra/Complexification.lean) · 111 public theorems · 18 definitions · 1,454 lines

This module develops `BanachLatticeAlgebra.BanachLatticeComplexification X` ($X_{\mathbb{C}} = X \oplus i X$) for real Banach lattices and Banach lattice algebras without Dedekind completeness:

1. **Algebraic and star complexification**: additive group, `ℂ`-module (inheriting `Module ℝ`, `IsScalarTower ℝ ℂ`, `SMulCommClass ℝ ℂ` diamond-free), conjugation, `ofReal`, `reLM`, `imLM`, and `NonUnitalRing` / `Ring` / `CommRing` / `Algebra ℂ` structures.
2. **Complex modulus and Banach lattice norm (`complexAbs`)**: norm-convergent dyadic-angle supremum construction of $|z| = \sup_{\theta \in [0, 2\pi]} (\cos \theta \cdot x + \sin \theta \cdot y)$, `IsLUB`, homogeneity, subadditivity, complete Banach space norm $\|z\| = \||z|\|_X$, `complexify`, `equivComplex`, `equivContinuousMap`, `rePart`, `imPart`, and `IsComplexRegular`.
3. **Huijsmans's inequality (`complexAbs_mul_le`)**: $|z_1 z_2| \le |z_1|\,|z_2|$ via Kakutani representation of $I_{|z_1|}$ and continuous polar tent partitions of unity, yielding `NonUnitalNormedRing`, `NormedRing`, `NormedAlgebra ℂ`, and `NormOneClass`.
4. **Witnesses**: evaluations on `ℝ`, `Fin 2 → ℝ`, `PiLp 1`, and non-commutative `BanachLatticeAlgebra.RegularOperator`.

**Main declarations**

- `BanachLatticeAlgebra.BanachLatticeComplexification`, `ofReal`, `reLM`, `imLM`, `dyadicAngleSup`, `complexAbs`, `isLUB_complexAbs`, `complexAbs_smul`, `complexAbs_add_le`, `complexify`, `equivComplex`, `equivContinuousMap`, `rePart`, `imPart`, `IsComplexRegular`, `complexAbs_mul_le`, `norm_mul_le`, `instNonUnitalNormedRing`, `instNormedRing`, `instNormedAlgebra`, `complexAbs_one`, `instNormOneClass`

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for complexification of real Banach lattices and Banach lattice algebras, the complex modulus, and Huijsmans's inequality. (111 declarations; Huijsmans 1988; Wickstead 2015; Aliprantis & Burkinshaw 2006)

**Sources**: [Meyer-Nieberg 1991](https://doi.org/10.1007/978-3-642-76724-1), *Banach Lattices*; [Schaefer 1974](https://doi.org/10.1007/978-3-642-65970-6), *Banach Lattices and Positive Operators*; [Huijsmans 1988](https://doi.org/10.1016/1385-7258(88)90006-6), *Elements with unit spectrum in a Banach lattice algebra*; [Wickstead 2015](https://doi.org/10.1007/s11117-015-0387-8), *Banach lattice algebras: some questions, but very few answers*; [Aliprantis & Burkinshaw 2006](https://doi.org/10.1007/978-1-4020-5008-4), *Positive Operators*


### Signed Measure Convolution and Group $L^1$ Banach Lattice Algebras

`PaperLib.Analysis.BanachLatticeAlgebra.ConvolutionAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachLatticeAlgebra/ConvolutionAlgebra.lean) · 71 public theorems · 17 definitions · 1,453 lines

This module constructs the signed-measure and group $L^1$ convolution Banach lattice algebras and characterizes their commutativity, multiplicative identities, and discrete/continuous parts:

1. **Signed measure convolution (`MeasureTheory.RadonSignedMeasure`)**: `HasALNorm` (scoped in `BanachLatticeAlgebra.Convolution`), Jordan-difference convolution, double-integral formulas, unital BLA structure with identity `dirac 1`, total-mass multiplicativity, commutativity iff commutative monoid, discrete/continuous decomposition, and ideal property of continuous measures.
2. **Group $L^1$ convolution (`MeasureTheory.HaarL1Algebra G`)**: the closed band and convolution ideal of Haar-a.c. signed measures on a locally compact group `G`, isometric embedding `ofLp` and (`SigmaFinite`) equivalence `equivLp` with `Lp ℝ 1 (Measure.haar)`, Bochner convolution formula, commutativity iff `G` is abelian, and identity existence iff `G` is discrete.

**Main declarations**

- `MeasureTheory.RadonSignedMeasure`: `instHasALNorm`, `instOne`, `instMul`, `ofMeasure_mul_ofMeasure`, `dirac_mul_dirac`, `instNormedRing`, `instNormOneClass`, `instNormedAlgebra`, `instIsLatticeOrderedRing`, `mul_apply_eq_integral`, `mul_apply_eq_integral_swap`, `mul_apply_univ`, `norm_mul_of_nonneg`, `mul_comm_iff`, `IsContinuous`, `IsDiscrete`, `discretePart`, `continuousPart`, `discretePart_add_continuousPart`, `eq_discretePart_and_continuousPart`, `discretePart_apply_eq_tsum_of_nonneg`, `isDiscrete_iff_eq_tsum_of_nonneg`, `IsContinuous.mul_left`, `IsContinuous.mul_right`, `IsContinuous.mul_self`
- `MeasureTheory.Lp.instOneHasALNorm`, `MeasureTheory.HaarL1Algebra`: `ofMeasureAc`, `ofLp`, `norm_ofLp`, `ofLp_le_iff`, `toLp`, `equivLp`, `equivLp_le_iff`, `toLp_mul_ae_of_nonneg`, `ae_integrable_toLp_mul`, `toLp_mul_ae`, `toLp_ofLp_mul_ae`, `mul_comm_iff`, `exists_isIdentity_iff_discreteTopology`

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for signed Radon measure convolution and group L^1 Banach lattice algebras. (71 declarations; Bogachev 2007; Kakutani 1941; Dales 2001)

**Sources**: [Meyer-Nieberg 1991](https://doi.org/10.1007/978-3-642-76724-1), *Banach Lattices*; [Kaniuth 2009](https://doi.org/10.1007/978-0-387-72476-8), *A Course in Commutative Banach Algebras*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Kakutani 1941](https://doi.org/10.2307/1968915), *Concrete Representation of Abstract (L)-Spaces and the Mean Ergodic Theorem*; [Dales 2001](https://doi.org/10.1093/oso/9780198500131.001.0001), *Banach Algebras and Automatic Continuity*


### $\ell_p$-Direct Sums of Banach Lattice Algebras

`PaperLib.Analysis.BanachLatticeAlgebra.DirectSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachLatticeAlgebra/DirectSum.lean) · 51 public theorems · 5 definitions · 538 lines

This module constructs the $\ell_p$-direct sum (`BanachLatticeAlgebra.DirectSumLp A p`, `1 ≤ p ≤ ∞`) of an indexed family of real Banach lattices and Banach lattice algebras, and characterizes its commutativity and multiplicative identities:

1. **Coordinatewise Banach-lattice structure (`1 ≤ p ≤ ∞`)**: `DirectSumLp A p` wraps Mathlib's `lp A p` with coordinatewise partial order and lattice operations (`BanachLatticeAlgebra.DirectSumLp.instLattice`), solid norm (`instHasSolidNorm`), completeness (`instCompleteSpace`), and linear isometric equivalence `linearIsometryEquivLp` with `lp A p`.
2. **Abstract `L`- and `M`-norms**: `BanachLatticeAlgebra.DirectSumLp.instOneHasALNorm` at `p = 1` when fibers carry `HasALNorm`, and `instTopHasAMNorm` at `p = ∞` when fibers carry `HasAMNorm`.
3. **Coordinatewise Banach-lattice-algebra structure (`1 ≤ p ≤ ∞`)**: non-unital normed ring and real normed algebra compatibility (`instNonUnitalNormedRing`, `instIsScalarTower`, `instSMulCommClass`), positive-cone subring multiplication (`instIsLatticeOrderedRing`), and commutativity iff every fiber algebra is commutative (`mul_comm_iff`).
4. **Unital $\ell_\infty$-direct sums and identity characterizations**: unital normed algebra instances (`instNormedRingInfty`, `instNormOneClassInfty`, `instNormedAlgebraInfty`) and characterizations of arbitrary, contractive, and uniformly norm-bounded identities (`exists_isIdentity_infty_iff`, `exists_norm_le_one_isIdentity_infty_iff`, `exists_isIdentity_infty_iff_of_norm_bound`).

**Main declarations**

- `BanachLatticeAlgebra.DirectSumLp`, `BanachLatticeAlgebra.DirectSumLp.ofLp`, `BanachLatticeAlgebra.DirectSumLp.single`, `BanachLatticeAlgebra.DirectSumLp.isometryEquivLp`, `BanachLatticeAlgebra.DirectSumLp.linearIsometryEquivLp`
- `BanachLatticeAlgebra.DirectSumLp.instNormedAddCommGroup`, `BanachLatticeAlgebra.DirectSumLp.instNormedSpace`, `BanachLatticeAlgebra.DirectSumLp.instCompleteSpace`, `BanachLatticeAlgebra.DirectSumLp.instLattice`, `BanachLatticeAlgebra.DirectSumLp.instHasSolidNorm`, `BanachLatticeAlgebra.DirectSumLp.instOneHasALNorm`, `BanachLatticeAlgebra.DirectSumLp.instTopHasAMNorm`
- `BanachLatticeAlgebra.DirectSumLp.instNonUnitalNormedRing`, `BanachLatticeAlgebra.DirectSumLp.instIsLatticeOrderedRing`, `BanachLatticeAlgebra.DirectSumLp.mul_comm_iff`
- `BanachLatticeAlgebra.DirectSumLp.instNormedRingInfty`, `BanachLatticeAlgebra.DirectSumLp.instNormOneClassInfty`, `BanachLatticeAlgebra.DirectSumLp.instNormedAlgebraInfty`, `BanachLatticeAlgebra.DirectSumLp.exists_isIdentity_infty_iff`, `BanachLatticeAlgebra.DirectSumLp.exists_norm_le_one_isIdentity_infty_iff`, `BanachLatticeAlgebra.DirectSumLp.exists_isIdentity_infty_iff_of_norm_bound`

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for l_p-direct sums of indexed families of real Banach lattices and Banach lattice algebras. (51 declarations; Aliprantis & Burkinshaw 2006; Avilés, Rodríguez & Tradacete 2018)

**Sources**: [Meyer-Nieberg 1991](https://doi.org/10.1007/978-3-642-76724-1), *Banach Lattices*; [Lindenstrauss & Tzafriri 1979](https://doi.org/10.1007/978-3-662-35347-9), *Classical Banach Spaces II*; [Aliprantis & Burkinshaw 2006](https://doi.org/10.1007/978-1-4020-5008-4), *Positive Operators*; [Avilés, Rodríguez & Tradacete 2018](https://doi.org/10.1016/j.jfa.2018.03.001), *The free Banach lattice generated by a Banach space*


### Regular Operators, the Regular Norm, and Band Projections on Banach Lattices

`PaperLib.Analysis.BanachLatticeAlgebra.RegularOperator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachLatticeAlgebra/RegularOperator.lean) · 116 public theorems · 12 definitions · 1,452 lines

This module develops regular operators, the Riesz–Kantorovich Banach lattice and unital Banach algebra structures under the regular norm, and the Boolean algebra of band projections on real normed Riesz spaces and Banach lattices:

1. **Regular operators (`ContinuousLinearMap.IsRegular`, `BanachLatticeAlgebra.RegularOperator`)**: decompositions `T = P - Q` into continuous positive linear maps (`IsPositiveLinearMap`), algebraic/cone-order structures on `RegularOperator X Y`, positive-majorant characterization via automatic continuity, and canonical order-linear isomorphism onto `OrderBoundedLinearMap ℝ X Y`.
2. **Riesz–Kantorovich Banach lattice and Banach algebra (`‖T‖ = ‖|T|‖`)**: Dedekind complete lattice operations with explicit formulas on `{x | 0 ≤ x}`, regular norm `‖T‖`, solidity, Riesz–Fischer completeness when `[CompleteSpace Y]`, `NormedRing` / `NormedAlgebra ℝ` / `NormOneClass`, and `BanachLatticeAlgebra.IsLatticeOrderedRing` on `BanachLatticeAlgebra.RegularOperator X X`.
3. **Band projections (`VectorLattice.bandProjCLM`, `ContinuousLinearMap.IsBandProjection`, `BanachLatticeAlgebra.BandProjection`)**: algebraic–order characterization `P * P = P ∧ 0 ≤ P ≤ 1` on any real normed Riesz space, automatic commutativity, `BooleanAlgebra (BanachLatticeAlgebra.BandProjection X)`, and lattice-operation compatibility of `BanachLatticeAlgebra.BandProjection.toRegularOperator` when `X` is Dedekind complete.
4. **Non-vacuity and separation witnesses** on `Fin 2 → ℝ`: proper complementary band projections, signed non-positive regular operators with explicit modulus, and non-commuting positive regular operators.

**Main declarations**

- `ContinuousLinearMap.IsRegular`, `ContinuousLinearMap.isRegular_iff_exists_pos_majorant`
- `BanachLatticeAlgebra.RegularOperator`, `BanachLatticeAlgebra.RegularOperator.toOrderBoundedLinearEquiv`, `BanachLatticeAlgebra.RegularOperator.toOrderBoundedOrderIso`, `BanachLatticeAlgebra.RegularOperator.instLattice`, `BanachLatticeAlgebra.RegularOperator.instConditionallyCompleteLattice`, `BanachLatticeAlgebra.RegularOperator.sup_apply_of_nonneg`, `BanachLatticeAlgebra.RegularOperator.inf_apply_of_nonneg`, `BanachLatticeAlgebra.RegularOperator.abs_apply_of_nonneg`, `BanachLatticeAlgebra.RegularOperator.posPart_apply_of_nonneg`, `BanachLatticeAlgebra.RegularOperator.negPart_apply_of_nonneg`, `BanachLatticeAlgebra.RegularOperator.abs_apply_le_abs_abs`, `BanachLatticeAlgebra.RegularOperator.csSup_apply_of_directed`
- `BanachLatticeAlgebra.RegularOperator.instNorm`, `BanachLatticeAlgebra.RegularOperator.norm_def`, `BanachLatticeAlgebra.RegularOperator.opNorm_toContinuousLinearMap_le_norm`, `BanachLatticeAlgebra.RegularOperator.norm_eq_opNorm_of_nonneg`, `BanachLatticeAlgebra.RegularOperator.instNormedAddCommGroup`, `BanachLatticeAlgebra.RegularOperator.instNormedSpace`, `BanachLatticeAlgebra.RegularOperator.instHasSolidNorm`, `BanachLatticeAlgebra.RegularOperator.instCompleteSpace`, `BanachLatticeAlgebra.RegularOperator.mul_nonneg`, `BanachLatticeAlgebra.RegularOperator.abs_mul_le`, `BanachLatticeAlgebra.RegularOperator.norm_mul_le`, `BanachLatticeAlgebra.RegularOperator.instNormedRing`, `BanachLatticeAlgebra.RegularOperator.instNormedAlgebra`, `BanachLatticeAlgebra.RegularOperator.instNormOneClass`, `BanachLatticeAlgebra.RegularOperator.instIsLatticeOrderedRing`, `BanachLatticeAlgebra.RegularOperator.instIsNonnegElemOne`
- `VectorLattice.bandProjCLM`, `ContinuousLinearMap.IsBandProjection`, `ContinuousLinearMap.isBandProjection_iff_idem_and_le`, `ContinuousLinearMap.IsBandProjection.commute`, `BanachLatticeAlgebra.BandProjection`, `BanachLatticeAlgebra.BandProjection.instBooleanAlgebra`, `BanachLatticeAlgebra.RegularOperator.IsBandProjection`, `BanachLatticeAlgebra.RegularOperator.isBandProjection_iff_idem_and_le`, `BanachLatticeAlgebra.BandProjection.toRegularOperator`, `BanachLatticeAlgebra.BandProjection.toRegularOperator_inf`, `BanachLatticeAlgebra.BandProjection.toRegularOperator_sup`

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for regular operators, Riesz–Kantorovich Banach lattice and Banach algebra structures under the regular norm, and band projections. (116 declarations; Dodds & Fremlin 1979; Wickstead 2015; Schaefer 1974)

**Sources**: [Aliprantis & Burkinshaw 2006](https://doi.org/10.1007/978-1-4020-5008-4), *Positive Operators*; [Meyer-Nieberg 1991](https://doi.org/10.1007/978-3-642-76724-1), *Banach Lattices*; [Dodds & Fremlin 1979](https://doi.org/10.1007/bf02760610), *Compact operators in Banach lattices*; [Wickstead 2015](https://doi.org/10.1007/s11117-015-0387-8), *Banach lattice algebras: some questions, but very few answers*; [Schaefer 1974](https://doi.org/10.1007/978-3-642-65970-6), *Banach Lattices and Positive Operators*


