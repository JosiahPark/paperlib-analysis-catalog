# Functional Equation

Area `PaperLib.Analysis.FunctionalEquation` of DeepMind's PaperLib: 38 modules, 1,248 public theorems, 143 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AdditiveMonomialIndependence` | 2 | Algebraic Independence of Monomials of Additive Functions |
| `AdditiveSubgradient` | 31 | Darboux Boundedness for Additive Maps and Rational Subgradients of Midpoint-Convex Functions |
| `AlmostAdditive` | 25 | Almost-Additive and Almost-Pexider Functional Equations |
| `Associativity` | 18 | Maksa's Special Associativity Equation on Positive Cones |
| `BiadditiveStability` | 24 | Local and Multivariate Stability of Biadditive Functional Equations |
| `CauchyDifference` | 62 | Cauchy Differences, Symmetric Two-Cocycles, and Dyadic Functional Inequalities |
| `CauchyStability` | 29 | Local and Multivariate Hyers–Skof–Kominek Stability |
| `CircleLinear` | 30 | Circle-Homogeneous Additive Mappings on Complex Vector Spaces |
| `ConeHom` | 88 | Positive Cone Homomorphisms, Projections, and Extensions |
| `DAlembert` | 22 | d'Alembert's Functional Equation |
| `DiscreteScaleInvariance` | 36 | Discrete Scale Invariance and Log-Periodic Functional Equations |
| `DyadicMidpoint` | 73 | The Dyadic Midpoint Functional Equation |
| `ExponentialCauchy` | 20 | Exponential Cauchy Functional Equations |
| `GroupPolynomial` | 31 | Cauchy Additive Maps, Jordan--von Neumann Parallelogram Maps, and Degree-$\le 2$ Group Polynomials |
| `GroupPolynomialBoundedness` | 10 | Székelyhidi's Boundedness and Pointwise-Continuity Theorems for Group Polynomials |
| `GroupPolynomialRegularity` | 8 | Measure-Theoretic Automatic Continuity of Group Polynomials |
| `HyersUlam` | 64 | Hyers–Ulam Stability of Additive and Logarithmic Functional Equations |
| `InfoEquation` | 22 | Fundamental Equation of Information of Multiplicative Type |
| `InfoRegularity` | 15 | Regularity of the Fundamental Equation of Information |
| `IntervalInvolution` | 37 | Involutions of Real Intervals |
| `JessenKarpfThorup` | 15 | Jessen–Karpf–Thorup Functional Equations on Positive Cones |
| `KannappanKurepa` | 16 | Kannappan–Kurepa Functional Equation and Real Additive Derivations |
| `LinearFormPolynomial` | 19 | Polynomial Classification for Linear-Form Functional Equations |
| `Multiadditive` | 31 | Multiadditive Functional Equations on `ℝ^p` |
| `MultiplicativeCauchy` | 18 | Multiplicative Cauchy Functional Equation on the Positive Real Axis |
| `Pexider` | 17 | Discrete Cauchy--Pexider Equations and Multiplicative Factorization |
| `PolynomialMap` | 9 | Fréchet–Djoković–Ger Polynomial Functional Equations on Rational Vector Spaces and Intervals |
| `Quadratic` | 70 | Quadratic Functional Equations and Three-Variable Forms |
| `QuadraticCauchy` | 18 | Pythagorean and Quadratic Cauchy Functional Equations |
| `QuadraticFunctional` | 19 | Quadratic Functional Equation |
| `SemigroupAddition` | 34 | Sine and Cosine Addition Laws on General Semigroups |
| `SemigroupCharacter` | 110 | Semigroup Characters, Central and Abelian Functions, and Ideal Layers |
| `SemigroupCharacterExt` | 68 | Semigroup Multiplicative Characters, Involution Parity, and $\chi$-Additivity |
| `SemigroupDAlembert` | 27 | Stetkær's d'Alembert Variant and Cosine–Sine Difference Equation on Semigroups |
| `SemigroupSine` | 22 | Sine Addition, Twisted Cosine–Sine, and Twisted d'Alembert Functional Equations on Semigroups |
| `SemigroupSineExt` | 61 | Semigroup Characters, Additive Maps, and Sine Addition Laws |
| `SemigroupSineSubtraction` | 37 | Sine Addition and Subtraction Laws on Semigroups |
| `SemigroupWilson` | 10 | Semigroup Variants of d'Alembert's and Wilson's Functional Equations |

### Algebraic Independence of Monomials of Additive Functions

`PaperLib.Analysis.FunctionalEquation.AdditiveMonomialIndependence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FunctionalEquation/AdditiveMonomialIndependence.lean) · 2 public theorems · 0 definitions · 269 lines

This module formalizes Székelyhidi's lemma on the algebraic and linear independence of monomials formed from linearly independent functions satisfying the Cauchy-type functional equation $a_i(xy) = a_i(x) + a_i(y)$ on a commutative group $G$ with values in a field $\mathbb{F}$ of characteristic zero (László Székelyhidi, *Convolution Type Functional Equations on Topological Abelian Groups*, World Scientific, 1991, Lemma 2.7).

**Main Results**

- `LinearIndependent.mvPolynomial_eval_eq_zero_of_mul_add`: If $a_1, \dots, a_n : G \to \mathbb{F}$ are $\mathbb{F}$-linearly independent functions satisfying $a_i(xy) = a_i(x) + a_i(y)$ and a multivariate polynomial $P \in \mathbb{F}[X_1, \dots, X_n]$ vanishes at $(a_1(x), \dots, a_n(x))$ for every $x \in G$, then $P = 0$.
- `LinearIndependent.mul_add_monomials`: Under the same hypotheses, the family of monomials $x \mapsto \prod_{i=1}^n a_i(x)^{\alpha_i}$ indexed by $\alpha : \mathrm{Fin}\,n \to_0 \mathbb{N}$ is $\mathbb{F}$-linearly independent.

**Literature-linked results**

- *theorem, close match* — Linear and algebraic independence of monomials composed with additive functions via finite-difference annihilation. (2 declarations; Székelyhidi 1985; Ebanks 2005)

**Sources**: [Kuczma 2009](https://doi.org/10.1007/978-3-7643-8749-5), *An Introduction to the Theory of Functional Equations and Inequalities*; [Aczel & Dhombres 1989](https://doi.org/10.1017/cbo9781139086578), *Functional Equations in Several Variables*; [Székelyhidi 1985](https://doi.org/10.1007/bf01955017), *Regularity properties of polynomials on groups*; [Ebanks 2005](https://doi.org/10.1007/s00010-004-2739-5), *Generalized Cauchy difference functional equations*


### Darboux Boundedness for Additive Maps and Rational Subgradients of Midpoint-Convex Functions

`PaperLib.Analysis.FunctionalEquation.AdditiveSubgradient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FunctionalEquation/AdditiveSubgradient.lean) · 31 public theorems · 2 definitions · 961 lines

Foundational real-analytic and convex-analytic theory of **Cauchy's additive functional equation** (`ℝ →+ ℝ`) and **midpoint-convex** (Jensen-convex) functions on intervals of `ℝ`:

1. **Darboux's one-sided boundedness theorem and Hamel discontinuity**: every additive map `A : ℝ →+ ℝ` bounded above or bounded below on a nonempty open subset `U ⊆ ℝ` satisfies `A x = A 1 * x` for all `x : ℝ` and is globally continuous; conversely, irrationality of `√2` and `ℚ`-linear extension yield a concrete discontinuous additive map sending `1 ↦ 0` and `√2 ↦ 1`, which is unbounded both above and below on every nonempty open set.
2. **Midpoint convexity and rational convex combinations**: definition and algebraic closure of `Real.IsMidpointConvexOn`, positive/negative witnesses, Cauchy's forward-backward equal-weight Jensen inequality, and the two-point rational convex-combination inequality for `q ∈ ℚ ∩ [0, 1]`.
3. **Rational Hahn–Banach extension and Rodé additive subgradients**: a self-contained Zorn-lemma Hahn–Banach extension theorem for `ℚ`-linear functionals into `ℝ` dominated by a `ℚ`-sublinear gauge, existence of additive subgradients `A : ℝ →+ ℝ` for midpoint-convex functions at interior points `p ∈ interior I` (valid across all `y ∈ I` including boundary endpoints), and sharpness at boundary points via `x ↦ -√x` on `[0, 1]`.
4. **Global convexity from interior linear subgradients, Bernstein–Doetsch regularity, and separation**: deducing `ConvexOn ℝ I g` on all of `I` (including endpoints) from linear subgradients on `interior I`, recovering the Bernstein–Doetsch theorem from Darboux's theorem, and separating `Real.IsMidpointConvexOn Set.univ` from `ConvexOn ℝ Set.univ` via a discontinuous additive homomorphism.

**Main declarations**

- `AddMonoidHom.eq_mul_of_bddAbove_on_open`, `AddMonoidHom.eq_mul_of_bddBelow_on_open`, `AddMonoidHom.continuous_of_bddAbove_on_open`, `AddMonoidHom.continuous_of_bddBelow_on_open`, `AddMonoidHom.eq_mul_of_continuous`, `AddMonoidHom.exists_gt_on_open_of_not_continuous`, `AddMonoidHom.exists_lt_on_open_of_not_continuous`: Darboux's automatic linearity and continuity under one-sided open-set bounds.
- `Real.exists_addMonoidHom_not_continuous`: existence of a discontinuous additive map `A : ℝ →+ ℝ` with `A 1 = 0` and `A (Real.sqrt 2) = 1`.
- `Real.IsMidpointConvexOn`, `Real.isMidpointConvexOn_def`, `Real.isMidpointConvexOn_iff`, `Real.IsMidpointConvexOn.subset`, `Real.IsMidpointConvexOn.add`, `Real.IsMidpointConvexOn.smul`, `Real.IsMidpointConvexOn.const_mul`, `Real.IsMidpointConvexOn.sub_affine`, `Real.isMidpointConvexOn_const`, `Real.isMidpointConvexOn_addMonoidHom`, `Real.isMidpointConvexOn_neg_affine`, `ConvexOn.isMidpointConvexOn`, `Real.isMidpointConvexOn_sq`, `Real.isMidpointConvexOn_abs`, `Real.not_isMidpointConvexOn_neg_sq`, `Real.isMidpointConvexOn_neg_sqrt_Icc`: definition, algebraic closure, and benchmark witnesses for midpoint convexity.
- `Real.IsMidpointConvexOn.apply_sum_div_le`, `Real.IsMidpointConvexOn.apply_rat_combo_le`: equal-weight finite Jensen inequality and rational convex-combination inequality.
- `Real.exists_ratLinear_extension_of_le_sublinear`, `Real.IsMidpointConvexOn.exists_addMonoidHom_subgradient_of_mem_interior`, `Real.not_exists_addMonoidHom_subgradient_neg_sqrt_zero`: `ℚ`-linear Hahn–Banach extension, interior additive subgradient existence, and boundary sharpness.
- `Real.convexOn_of_interior_linear_subgradient`, `Real.IsMidpointConvexOn.convexOn_of_bddAbove_on_open`, `Real.exists_addMonoidHom_isMidpointConvexOn_not_convexOn`: global convexity from interior linear subgradients, Bernstein–Doetsch theorem, and separation between midpoint convexity and real convexity.

**Literature-linked results**

- *theorem, close match* — Boundedness above or below on an open set implies continuity and linearity for additive maps, and unboundedness of discontinuous additive functions. (31 declarations; Kestelman 1947; Kormes 1926)

**Sources**: [Kuczma 2009](https://doi.org/10.1007/978-3-7643-8749-5), *An Introduction to the Theory of Functional Equations and Inequalities*; [Aczel & Dhombres 1989](https://doi.org/10.1017/cbo9781139086578), *Functional Equations in Several Variables*; [Kestelman 1947](https://doi.org/10.4064/fm-34-1-144-147), *On the functional equation f(x+y) =f(x) +f(y)*; [Kormes 1926](https://doi.org/10.1090/s0002-9904-1926-04297-x), *On the functional equation 𝑓(𝑥+𝑦)=𝑓(𝑥)+𝑓(𝑦)*


### Almost-Additive and Almost-Pexider Functional Equations

`PaperLib.Analysis.FunctionalEquation.AlmostAdditive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FunctionalEquation/AlmostAdditive.lean) · 25 public theorems · 0 definitions · 1,078 lines

Theory of almost-everywhere additive (Cauchy) and almost-everywhere Pexider functional equations on `ℝ` with respect to Lebesgue measure `volume` and the product measure `volume.prod volume`, together with exponential and multiplicative corollaries on `ℝ` and `(0, ∞)`.

**Main declarations**

- `Real.eq_of_add_mul_ae_eq_add_mul`, `Real.eq_of_mul_ae_eq_mul`, `Real.addMonoidHom_eq_of_ae_eq`: uniqueness of slope and intercept for affine functions and uniqueness of additive homomorphisms coinciding Lebesgue almost everywhere on `ℝ`.
- `Real.exists_addMonoidHom_ae_eq_of_ae_add`: Erdős–de Bruijn representation showing that any function satisfying `φ (x + y) = φ x + φ y` almost everywhere on `ℝ × ℝ` agrees almost everywhere with a unique additive homomorphism `ℝ →+ ℝ` (without measurability assumptions).
- `Real.exists_eq_mul_ae_of_ae_add`, `Real.existsUnique_eq_mul_ae_of_ae_add`, `Real.ae_add_aemeasurable_iff`: complete classification of Lebesgue almost-everywhere measurable almost-additive functions `ℝ → ℝ` as `φ =ᵐ[volume] fun x ↦ c * x`.
- `Real.exists_eq_add_mul_ae_of_ae_pexider`, `Real.exists_eq_add_mul_ae_of_ae_pexider_of_aemeasurable_right`, `Real.existsUnique_eq_add_mul_ae_of_ae_pexider`, `Real.ae_pexider_aemeasurable_iff`, `Real.exists_eq_add_mul_of_aemeasurable_pexider`, `Real.exists_eq_add_mul_of_continuous_pexider`: classification of almost-everywhere and globally Pexider-additive triples `A x + B y = C (x + y)`.
- `Real.exists_eq_exp_mul_ae_of_ae_mul_eq`, `Real.ae_exp_cauchy_aemeasurable_iff`, `Real.exists_eq_exp_mul_of_continuous_mul_eq`, `Real.exists_eq_exp_mul_of_continuous_mul_eq_self`, `Real.exists_eq_exp_mul_of_continuousOn_Ioi_add_mul_eq`, `Real.exists_eq_exp_mul_of_continuousOn_Ioi_add_mul_eq_self`, `Real.exists_eq_mul_rpow_of_continuousOn_Ioi_mul_eq`, `Real.exists_eq_rpow_of_continuousOn_Ioi_mul_eq_self`: almost-everywhere and continuous exponential and power Cauchy/Pexider classifications on `ℝ` and `(0, ∞)`.
- `Real.ae_pexider_witness_null_perturbation`, `Real.exp_pexider_witness`, `Real.exists_addMonoidHom_ae_add_not_aemeasurable_and_not_ae_eq_mul`, `Real.exists_pos_mul_eq_not_aemeasurable_and_not_ae_eq_exp_mul`: positive witnesses and measurability-sharpness counterexamples via Hamel additive pathologies.

**Literature-linked results**

- *theorem, close match* — Uniqueness and existence of true additive homomorphisms equal almost everywhere to almost-additive functions on locally compact groups and R. (25 declarations; Jurkat 1965; Ger 1975)

**Sources**: [Kuczma 2009](https://doi.org/10.1007/978-3-7643-8749-5), *An Introduction to the Theory of Functional Equations and Inequalities*; [Járai 2005](https://doi.org/10.1007/b105379), *Regularity Properties of Functional Equations in Several Variables*; [Jurkat 1965](https://doi.org/10.1090/s0002-9939-1965-0179496-8), *On Cauchy’s functional equation*; [Ger 1975](https://doi.org/10.4064/fm-89-2-131-149), *On some functional equations with a restricted domain*


### Maksa's Special Associativity Equation on Positive Cones

`PaperLib.Analysis.FunctionalEquation.Associativity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FunctionalEquation/Associativity.lean) · 18 public theorems · 2 definitions · 287 lines

This module develops the functional-equation theory of the **left-right associativity equation** $$A(u + v, w) = A(u, v + w)$$ on cones and subsets of `ι → ℝ`, focusing on Maksa's reduction theorem on the open positive orthant `Real.openPosOrthant ι` (for an arbitrary index type `ι`) and its application to symmetric functions satisfying the swap-add identity `H(x, y + z) = H(y, x + z)`.

**Main declarations**

- `Real.IsLeftRightAssocOn`, `Real.isLeftRightAssocOn_def`, `Real.isLeftRightAssocOn_iff`, `Real.isLeftRightAssocOn_congr`, `Real.isLeftRightAssocOn_openPosOrthant_congr`, `Real.isLeftRightAssocOn_comp_add`, `Real.not_isLeftRightAssocOn_fst_openPosOrthant`: left-right associativity predicate, congruence and sum-composition API, and first-coordinate negative witness.
- `Real.assocSumProfile`, `Real.assocSumProfile_def`, `Real.assocSumProfile_apply`, `Real.assocSumProfile_comp_add`, `Real.continuousOn_assocSumProfile`: the diagonal sum profile `s ↦ A (s / 2) (s / 2)` and its continuity on `Real.openPosOrthant ι`.
- `Real.eq_assocSumProfile_of_isLeftRightAssocOn_openPosOrthant`, `Real.exists_eq_add_of_isLeftRightAssocOn_openPosOrthant`, `Real.isLeftRightAssocOn_openPosOrthant_iff_exists_eq_add`, `Real.exists_continuousOn_eq_add_of_isLeftRightAssocOn_openPosOrthant`: Maksa's special associativity theorem on `Real.openPosOrthant ι` (for arbitrary `ι`) and its continuous refinement.
- `Real.isLeftRightAssocOn_of_symm_of_swap_add`, `Real.exists_eq_add_of_symm_of_swap_add_openPosOrthant`, `Real.exists_continuousOn_eq_add_of_symm_of_swap_add_openPosOrthant`: reduction of the symmetric swap-add equation `H x (y + z) = H y (x + z)` to left-right associativity and sum factorization on `Real.openPosOrthant ι`.
- `Real.exists_isLeftRightAssocOn_not_eq_middle`: sharpness witness refuting the middle-variable variant `A (u + v) v = A u (v + w)`.

**Literature-linked results**

- *theorem, close match* — Continuity and representation properties of diagonal sum profiles arising from left-right associative two-variable operations. (18 declarations; Jessen, Karpf & Thorup 1968; Ger 1975)

**Sources**: [Aczel & Dhombres 1989](https://doi.org/10.1017/cbo9781139086578), *Functional Equations in Several Variables*; [Kannappan 2009](https://doi.org/10.1007/978-0-387-89492-8), *Functional Equations and Inequalities with Applications*; [Jessen, Karpf & Thorup 1968](https://doi.org/10.7146/math.scand.a-10889), *Some Functional Equations in Groups and Rings*; [Ger 1975](https://doi.org/10.4064/fm-89-2-131-149), *On some functional equations with a restricted domain*


### Local and Multivariate Stability of Biadditive Functional Equations

`PaperLib.Analysis.FunctionalEquation.BiadditiveStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FunctionalEquation/BiadditiveStability.lean) · 24 public theorems · 4 definitions · 1,461 lines

Local and multivariate Hyers–Skof–Kominek stability theory for biadditive and symmetric biadditive functional equations with values in real Banach spaces, following Skof (1987), Hyers–Isac–Rassias (1998), and the multivariate box and $\ell_1$-ball reductions.

**Main declarations**

- `Analysis.IsThetaBiadditiveOn`, `Analysis.isThetaBiadditiveOn_def`, `Analysis.isThetaBiadditiveOn_iff`, `Analysis.IsThetaBiadditiveOn.fst`, `Analysis.IsThetaBiadditiveOn.snd`, `Analysis.IsThetaBiadditiveOn.mono`, `Analysis.IsThetaBiadditiveOn.mono_bound`, `Analysis.IsSymmOn`, `Analysis.isSymmOn_def`, `Analysis.isSymmOn_iff`, `Analysis.IsSymmOn.eq`, `Analysis.IsSymmOn.mono`: $\theta$-biadditivity and symmetry predicates on a subset `E` and API.
- `Analysis.skof_biadditive_stability_Ico`, `Analysis.skof_biadditive_stability_Ico_of_continuousAt`, `Analysis.skof_biadditive_stability_Icc`, `Analysis.biadditive_stability_univ`: Skof's local biadditive stability on `[-T, T) × [-T, T)` (`6 * θ`), symmetry, `ℝ`-bilinear upgrade, closed-square extension, and global uniqueness.
- `Analysis.multivariate_biadditive_stability_box`, `Analysis.multivariate_biadditive_stability_closed_l1Ball`, `Analysis.multivariate_biadditive_stability_l1Ball`, `EuclideanSpace.multivariate_biadditive_stability_box`, `EuclideanSpace.multivariate_biadditive_stability_closed_l1Ball`, `EuclideanSpace.multivariate_biadditive_stability_l1Ball`: multivariate symmetric biadditive stability on boxes `[-T, T)^d` and open/closed $\ell_1$-balls (`(7 * d ^ 2 - 1) * θ`, `0 < d`).
- `Analysis.multivariate_biadditive_stability_witness`, `Analysis.not_multivariate_biadditive_bound_zero_dim`, `Analysis.exists_nonSymm_biadditive_not_symm`, `Analysis.exists_zero_biadditive_not_bdd_from_continuousBilinear`: positive witness and `d = 0`, non-symmetry, and Hamel discontinuity sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Skof- and Găvruţa-type stability and domain-extension theorems for approximately biadditive maps. (24 declarations; Gavruta 1994; Jung 1998; Forti 1995)

**Sources**: [Hyers, Isac & Rassias 1998](https://doi.org/10.1007/978-1-4612-1790-9), *Stability of Functional Equations in Several Variables*; [Jung 2011](https://doi.org/10.1007/978-1-4419-9637-4), *Hyers-Ulam-Rassias Stability of Functional Equations in Nonlinear Analysis*; [Gavruta 1994](https://doi.org/10.1006/jmaa.1994.1211), *A Generalization of the Hyers-Ulam-Rassias Stability of Approximately Additive Mappings*; [Jung 1998](https://doi.org/10.1006/jmaa.1998.5916), *On the Hyers–Ulam Stability of the Functional Equations That Have the Quadratic Property*; [Forti 1995](https://doi.org/10.1007/bf01831117), *Hyers-Ulam stability of functional equations in several variables*


### Cauchy Differences, Symmetric Two-Cocycles, and Dyadic Functional Inequalities

`PaperLib.Analysis.FunctionalEquation.CauchyDifference` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FunctionalEquation/CauchyDifference.lean) · 62 public theorems · 7 definitions · 1,160 lines

Foundational theory of the **Cauchy difference** $\mathcal{C}f(x, y) = f(x + y) - f(x) - f(y)$, symmetric additive two-cocycles (including the converse direction of Jessen–Karpf–Thorup), biadditive maps, diagonal polarization, uniquely $2$-divisible abelian groups (`TauCeti.IsUniquelyTwoDivisible.divTwoEquiv`), the Jordan–von Neumann parallelogram-to-biadditivity polarization theorem, and Fechner's dyadic functional-inequality characterizations yielding subadditive and additive quadratic remainders.

**Main declarations**

- `Function.cauchyDiff`, `Function.cauchyDiffProd`, `Function.cauchyDiff_comm`, `Function.IsAddTwoCocycle`, `Function.IsAddTwoCocycleProd`, `Function.isAddTwoCocycle_cauchyDiff`, `Function.cauchyDiff_eq_zero_iff_isAdditiveMap`, `Function.cauchyDiff_half_diag_eq`: Cauchy differences, Jessen–Karpf–Thorup converse symmetry and two-cocycle identities, additivity characterization, and diagonal polarization for symmetric biadditive forms.
- `Function.IsBiadditive`, `Function.IsBiadditiveProd`, `Function.isBiadditiveProd_cauchyDiff_of_parallelogram`: biadditive maps and Jordan–von Neumann polarization.
- `TauCeti.IsUniquelyTwoDivisible.divTwoEquiv`, `TauCeti.IsUniquelyTwoDivisible.divTwoEquiv_symm_apply`, `TauCeti.IsUniquelyTwoDivisible.two_nsmul_divTwoEquiv`, `TauCeti.IsUniquelyTwoDivisible.divTwoEquiv_two_nsmul`, `TauCeti.IsUniquelyTwoDivisible.two_pow_nsmul_iterate_divTwoEquiv`, `TauCeti.IsUniquelyTwoDivisible.real_isUniquelyTwoDivisible`, `TauCeti.IsUniquelyTwoDivisible.iterate_divTwoEquiv_real`: halving automorphism on uniquely $2$-divisible abelian groups and its explicit identification on `ℝ`.
- `Function.exists_subadditive_and_biadditive_of_cauchyDiff_ge`: Fechner's 2004 theorem decomposing $f$ under $\mathcal{C}f \ge \phi$ and dyadic asymptotic hypotheses into $\tfrac{1}{2}\phi(x, x) - A(x)$ with $A$ subadditive and $\phi$ biadditive and symmetric.
- `Function.exists_additive_and_biadditive_of_cauchyDiff_ge`, `Real.exists_additive_and_biadditive_of_cauchyDiff_ge`: Fechner's 2005 theorem over uniquely $2$-divisible abelian groups and over `ℝ` yielding an additive remainder $a(x)$.
- `Real.sq_sub_abs_fechner_subadditive_witness`, `Real.sq_sub_abs_fechner_additive_sharpness`: positive subadditive benchmark and hypothesis-sharpness counterexample $f(x) = x^2 - |x|$.

**Literature-linked results**

- *theorem, close match* — Symmetric additive 2-cocycle identities, multiadditive structural decompositions, and coboundary characterizations of Cauchy differences. (62 declarations; Jessen, Karpf & Thorup 1968; Ebanks 2005)

**Sources**: [Kuczma 2009](https://doi.org/10.1007/978-3-7643-8749-5), *An Introduction to the Theory of Functional Equations and Inequalities*; [Aczel & Dhombres 1989](https://doi.org/10.1017/cbo9781139086578), *Functional Equations in Several Variables*; [Jessen, Karpf & Thorup 1968](https://doi.org/10.7146/math.scand.a-10889), *Some Functional Equations in Groups and Rings*; [Ebanks 2005](https://doi.org/10.1007/s00010-004-2739-5), *Generalized Cauchy difference functional equations*


### Local and Multivariate Hyers–Skof–Kominek Stability

`PaperLib.Analysis.FunctionalEquation.CauchyStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FunctionalEquation/CauchyStability.lean) · 29 public theorems · 2 definitions · 1,312 lines

Foundational stability theory for Cauchy's additive functional equation on global, half-line, bounded-interval, box, and $\ell_1$-ball domains with values in real Banach spaces, following Hyers (1941), Skof (1983), and Kominek (1989).

**Main declarations**

- `Analysis.IsThetaAdditiveOn`, `Analysis.isThetaAdditiveOn_def`, `Analysis.isThetaAdditiveOn_iff`, `Analysis.IsThetaAdditiveOn.mono`, `Analysis.IsThetaAdditiveOn.mono_bound`, `Analysis.IsThetaAdditiveOn.norm_zero_le`, `Analysis.IsThetaAdditiveOn.of_addMonoidHom`, `Analysis.IsThetaAdditiveOn.comp_addMonoidHom`: $\theta$-additivity predicate on a subset `E` of an additive domain and its functorial API.
- `Analysis.eq_smul_one_of_bddAbove_norm_Ioo`, `Analysis.continuousLinearMap_of_addMonoidHom_near_continuousAt`: Darboux–Hahn–Banach automatic `ℝ`-linearity for additive maps `ℝ →+ X` bounded on an open interval or near a continuity point of an approximating function.
- `Analysis.hyers_additive_stability_real`, `Analysis.skof_additive_stability_Ici`, `Analysis.skofExtension`, `Analysis.skofExtension_def`, `Analysis.skofExtension_apply`, `Analysis.norm_sub_skofExtension_le`, `Analysis.skofExtension_isThetaAdditiveOn`, `Analysis.skof_additive_stability_Ico`, `Analysis.skof_additive_stability_Icc`: Hyers stability on `ℝ`, Skof stability on `[0, ∞)`, Skof tiling extension and local stability on `[-T, T)` (with bound `3 * θ`), and closed-interval extension on `[-T, T]`.
- `Analysis.norm_sum_single_sub_le`, `Analysis.kominek_additive_stability_box`, `Analysis.kominek_additive_stability_univ`, `Analysis.kominek_additive_stability_closed_l1Ball`, `Analysis.kominek_additive_stability_l1Ball`, `EuclideanSpace.kominek_additive_stability_box`, `EuclideanSpace.kominek_additive_stability_univ`, `EuclideanSpace.kominek_additive_stability_closed_l1Ball`, `EuclideanSpace.kominek_additive_stability_l1Ball`: Kominek's multivariate stability on boxes `[-T, T)^d`, global `ℝ^d`, and open/closed $\ell_1$-balls (using `Convex.l1Norm` on `Fin d → ℝ` and `EuclideanSpace.l1Norm` on `EuclideanSpace ℝ (Fin d)`) with bound `(4 * d - 1) * θ` (`0 < d`).
- `Analysis.kominek_additive_stability_witness`, `Analysis.not_kominek_additive_bound_zero_dim`, `Analysis.exists_zero_additive_not_bdd_from_continuousLinear`: positive continuous witness, `d = 0` dimension-positivity sharpness witness, and Hamel discontinuity sharpness witness.
- - (`\label{sec:cauchy-stab:main}`):
- `\label{def:cauchy-stab:theta-additive}`: `Analysis.IsThetaAdditiveOn`, `Analysis.isThetaAdditiveOn_def`, `Analysis.isThetaAdditiveOn_iff`, `Analysis.IsThetaAdditiveOn.mono`, `Analysis.IsThetaAdditiveOn.mono_bound`, `Analysis.IsThetaAdditiveOn.norm_zero_le`, `Analysis.IsThetaAdditiveOn.of_addMonoidHom`, `Analysis.IsThetaAdditiveOn.comp_addMonoidHom`.
- `\label{lem:cauchy-stab:darboux-linearity}`: `Analysis.eq_smul_one_of_bddAbove_norm_Ioo`, `Analysis.continuousLinearMap_of_addMonoidHom_near_continuousAt` (Darboux, *Math. Ann.* 9 (1875), 563–571; Kuczma, *An Introduction to the Theory of Functional Equations and Inequalities*, 2nd ed., 2009).
- `\label{thm:cauchy-stab:hyers-real}`: `Analysis.hyers_additive_stability_real` (Hyers, *Proc. Nat. Acad. Sci. U.S.A.* 27 (1941), 222–224).
- `\label{thm:cauchy-stab:skof-half-line}`: `Analysis.skof_additive_stability_Ici` (Skof, *Atti Accad. Sci. Torino Cl. Sci. Fis. Mat. Natur.* 117 (1983), 377–389).
- `\label{thm:cauchy-stab:skof-interval}`: `Analysis.skofExtension`, `Analysis.skofExtension_def`, `Analysis.skofExtension_apply`, `Analysis.norm_sub_skofExtension_le`, `Analysis.skofExtension_isThetaAdditiveOn`, `Analysis.skof_additive_stability_Ico` (Skof, 1983).
- `\label{cor:cauchy-stab:skof-closed-interval}`: `Analysis.skof_additive_stability_Icc`.
- `\label{thm:cauchy-stab:kominek-box}`: `Analysis.norm_sum_single_sub_le`, `Analysis.kominek_additive_stability_box`, `Analysis.kominek_additive_stability_univ`, `EuclideanSpace.kominek_additive_stability_box`, `EuclideanSpace.kominek_additive_stability_univ` (Kominek, *Demonstratio Math.* 22 (1989), 499–507).
- `\label{thm:cauchy-stab:kominek-l1ball}`: `Analysis.kominek_additive_stability_closed_l1Ball`, `Analysis.kominek_additive_stability_l1Ball`, `EuclideanSpace.kominek_additive_stability_closed_l1Ball`, `EuclideanSpace.kominek_additive_stability_l1Ball` (Kominek, 1989).
- `\label{prop:cauchy-stab:witnesses}`: `Analysis.kominek_additive_stability_witness`, `Analysis.not_kominek_additive_bound_zero_dim`, `Analysis.exists_zero_additive_not_bdd_from_continuousLinear`.

**Literature-linked results**

- *theorem, close match* — Skof's theorem and generalized Găvruţa stability for approximately additive mappings defined on bounded intervals or restricted cones. (29 declarations; Hyers 1941; Gavruta 1994; Ger 1975)

**Sources**: [Hyers, Isac & Rassias 1998](https://doi.org/10.1007/978-1-4612-1790-9), *Stability of Functional Equations in Several Variables*; [Jung 2011](https://doi.org/10.1007/978-1-4419-9637-4), *Hyers-Ulam-Rassias Stability of Functional Equations in Nonlinear Analysis*; [Hyers 1941](https://doi.org/10.1073/pnas.27.4.222), *On the Stability of the Linear Functional Equation*; [Ger 1975](https://doi.org/10.4064/fm-89-2-131-149), *On some functional equations with a restricted domain*; [Gavruta 1994](https://doi.org/10.1006/jmaa.1994.1211), *A Generalization of the Hyers-Ulam-Rassias Stability of Approximately Additive Mappings*


### Circle-Homogeneous Additive Mappings on Complex Vector Spaces

`PaperLib.Analysis.FunctionalEquation.CircleLinear` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FunctionalEquation/CircleLinear.lean) · 30 public theorems · 5 definitions · 433 lines

Algebraic complex-linearity theory for **circle-homogeneous** mappings between arbitrary complex vector spaces (with no norm, metric, or topological assumptions), following C. Park (2005). A mapping `f : X → Y` between types carrying `ℂ`-scalar actions is circle-homogeneous (`Complex.IsCircleHomogeneous f`) if `f (μ • x) = μ • f x` for every `x : X` and every scalar `μ : ℂ` on the unit circle `‖μ‖ = 1`.

**Main declarations**

- `Complex.IsCircleHomogeneous`, `Complex.isCircleHomogeneous_def`, `Complex.isCircleHomogeneous_iff`, `Complex.isCircleHomogeneous_iff_circle`, `Complex.isCircleHomogeneous_congr`, `Complex.IsCircleHomogeneous.comp`: definition and equivalence/composition API for circle-homogeneous mappings.
- `LinearMap.isCircleHomogeneous`, `IsLinearMap.isCircleHomogeneous`: every `ℂ`-linear map is circle-homogeneous.
- `Complex.IsCircleHomogeneous.map_real_smul`, `Complex.IsCircleHomogeneous.map_smul`, `Complex.IsCircleHomogeneous.isLinearMap`, `Complex.forall_norm_eq_one_map_smul_add_iff_isLinearMap`: Park's circle-homogeneity criterion for `ℂ`-linearity on general complex vector spaces.
- `LinearMap.ofAddCircle`, `AddMonoidHom.toComplexLinearOfCircle`, `LinearMap.ofCircleAdd`: bundled `X →ₗ[ℂ] Y` constructors from additivity and circle-homogeneity.
- `Complex.map_real_smul_conj`, `Complex.not_isCircleHomogeneous_conj`, `Complex.not_isLinearMap_conj`, `Complex.circleHomogeneousNonAdditive`, `Complex.map_smul_circleHomogeneousNonAdditive`, `Complex.isCircleHomogeneous_circleHomogeneousNonAdditive`, `Complex.not_additive_circleHomogeneousNonAdditive`, `Complex.not_isLinearMap_circleHomogeneousNonAdditive`: sharpness counterexamples separating additivity and circle-homogeneity.

**Literature-linked results**

- *theorem, close match* — Characterization of C-linearity among additive circle-homogeneous operators and explicit non-additive circle-homogeneous functions. (30 declarations; Kormes 1926; Kestelman 1947)

**Sources**: [Kuczma 2009](https://doi.org/10.1007/978-3-7643-8749-5), *An Introduction to the Theory of Functional Equations and Inequalities*; [Aczel & Dhombres 1989](https://doi.org/10.1017/cbo9781139086578), *Functional Equations in Several Variables*; [Kormes 1926](https://doi.org/10.1090/s0002-9904-1926-04297-x), *On the functional equation 𝑓(𝑥+𝑦)=𝑓(𝑥)+𝑓(𝑦)*; [Kestelman 1947](https://doi.org/10.4064/fm-34-1-144-147), *On the functional equation f(x+y) =f(x) +f(y)*


### Positive Cone Homomorphisms, Projections, and Extensions

`PaperLib.Analysis.FunctionalEquation.ConeHom` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FunctionalEquation/ConeHom.lean) · 88 public theorems · 14 definitions · 1,469 lines

This module develops the Radó–Baker and Kuczma functional-equation theory on the nonnegative cone `Real.posOrthant ι = {x : ι → ℝ | ∀ i, 0 ≤ x i}`, the open positive cone `Real.openPosOrthant ι = {x : ι → ℝ | ∀ i, 0 < x i}`, and the open unit cube `Real.unitOpenBox ι = {x : ι → ℝ | ∀ i, x i ∈ Set.Ioo (0 : ℝ) 1}` under componentwise addition and multiplication.

**Main declarations**

- `Real.posOrthant`, `Real.openPosOrthant`, `Real.unitOpenBox`, `Real.div_add_mem_unitOpenBox`, `Real.one_sub_div_add_eq`: positive cones, open unit box, and fractional closure identities.
- `Real.additivePairs`, `Real.multiplicativePairs`, `Real.logarithmicPairs`, `Real.IsAdditiveOn`, `Real.IsMultiplicativeOn`, `Real.IsLogarithmicOn`, `Real.IsProjectionOn`: Radó–Baker partial-domain pair sets and functional-equation predicates, with congruence and witness API.
- `Real.extendMultiplicative`, `Real.existsUnique_isMultiplicativeOn_openPosOrthant`, `Real.not_exists_isMultiplicativeOn_openPosOrthant_nat`, `Real.exists_two_isMultiplicativeOn_posOrthant_eqOn_unitOpenBox`, `Real.extendLogarithmic`, `Real.existsUnique_isLogarithmicOn_openPosOrthant`: unique extension from `unitOpenBox ι` to `openPosOrthant ι`, sharpness of `[Finite ι]`, and boundary non-uniqueness on `posOrthant ι`.
- `Real.eq_zero_or_one_of_isMultiplicativeOn_sym`, `Real.eq_zero_of_isLogarithmicOn_sym`: symmetry cancellation lemmas for `x ↦ 1 - x` invariant multiplicative and logarithmic maps on `unitOpenBox ι`.
- `Real.isMultiplicativeOn_posOrthant_iff_prod`, `Real.isMultiplicativeOn_openPosOrthant_iff_prod`, `Real.isLogarithmicOn_openPosOrthant_iff_sum`, `Real.continuousOn_Ici_zero_multiplicative_iff`, `Real.continuousOn_Ioi_multiplicative_iff`, `Real.continuousOn_Ioi_logarithmic_iff`, `Real.continuousOn_openPosOrthant_logarithmic_iff`: coordinate factorizations and continuous classifications.
- `Real.isProjectionOn_openPosOrthant_iff`, `Real.isProjectionOn_unitOpenBox_iff`: complete algebraic classification of projections as identically zero or a coordinate projection `x ↦ x i₀`.

**Literature-linked results**

- *theorem, close match* — Extension of cone-restricted Cauchy homomorphisms to global vector-space homomorphisms and uniqueness of orthant solutions. (88 declarations; Aczél & Erdős 2022; Ger 1975)

**Sources**: [Kuczma 2009](https://doi.org/10.1007/978-3-7643-8749-5), *An Introduction to the Theory of Functional Equations and Inequalities*; [Aczel & Dhombres 1989](https://doi.org/10.1017/cbo9781139086578), *Functional Equations in Several Variables*; [Aczél & Erdős 2022](https://doi.org/10.5486/pmd.1965.12.1-4.25), *The non-existence of a Hamel-basis and the general solution of Cauchy's functional equation for nonnegative numbers*; [Ger 1975](https://doi.org/10.4064/fm-89-2-131-149), *On some functional equations with a restricted domain*


### d'Alembert's Functional Equation

`PaperLib.Analysis.FunctionalEquation.DAlembert` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FunctionalEquation/DAlembert.lean) · 22 public theorems · 1 definitions · 579 lines

Foundational real-analytic theory of **d'Alembert's functional equation** (also known as the cosine functional equation) $$H(x + y) + H(x - y) = 2 H(x) H(y) \qquad (x, y \in \mathbb{R}),$$ following Aczél (1966). We prove elementary algebraic consequences, exhibit standard positive and negative witnesses on `ℝ`, bootstrap continuity to `C²` regularity via integral averaging and the Fundamental Theorem of Calculus, derive the second-order ODE `H''(x) = H''(0) * H(x)`, classify all continuous solutions into `1`, `cos (k * ·)`, and `cosh (k * ·)` (together with the zero solution), and establish calibrated uniqueness of `Real.cosh`.

**Main declarations**

- `Real.IsDAlembert`, `Real.isDAlembert_def`, `Real.isDAlembert_iff`, `Real.isDAlembert_congr`, `Real.IsDAlembert.comp_mul_left`, `Real.IsDAlembert.apply_zero_eq_zero_or_one`, `Real.IsDAlembert.eq_zero_of_apply_zero_eq_zero`, `Real.IsDAlembert.even_of_apply_zero_eq_one`, `Real.IsDAlembert.even`: definition and algebraic API for d'Alembert's functional equation.
- `Real.isDAlembert_const_zero`, `Real.isDAlembert_const_one`, `Real.isDAlembert_cos_mul`, `Real.isDAlembert_cosh_mul`, `Real.not_isDAlembert_exp`, `Real.not_isDAlembert_id`: positive and negative witnesses on `ℝ`.
- `Real.IsDAlembert.contDiff_two_of_continuous`, `Real.IsDAlembert.hasDerivAt_zero`, `Real.IsDAlembert.deriv_zero_eq_zero`, `Real.IsDAlembert.deriv_deriv_eq`: `C²` smoothness bootstrapping via integral averaging and derivation of the second-order ODE.
- `Real.IsDAlembert.eq_one_or_cos_or_cosh`, `Real.IsDAlembert.eq_zero_or_one_or_cos_or_cosh`: complete classification of continuous solutions of d'Alembert's functional equation.
- `Real.IsDAlembert.eq_cosh_of_second_deriv_zero_eq_one`, `Real.IsDAlembert.eq_cosh_of_tendsto_two_sub_one_div_sq`: calibrated uniqueness of `Real.cosh`.

**Literature-linked results**

- *theorem, close match* — Evenness, zero/one dichotomy at the identity, character decomposition, and continuous/bounded classification of d'Alembert solutions. (22 declarations; Kurepa 1960; Ebanks & Stetkær 2014; Davison 2009; Penney & Rukhin 1979)

**Sources**: [Stetkær 2013](https://doi.org/10.1142/8830), *Functional Equations on Groups*; [Kannappan 2009](https://doi.org/10.1007/978-0-387-89492-8), *Functional Equations and Inequalities with Applications*; [Kurepa 1960](https://doi.org/10.4153/cjm-1960-005-7), *A Cosine Functional Equation in Hilbert Space*; [Ebanks & Stetkær 2014](https://doi.org/10.1007/s00010-014-0303-5), *d’Alembert’s other functional equation on monoids with an involution*; [Davison 2009](https://doi.org/10.5486/pmd.2009.4440), *D'Alembert's functional equation on topological monoids*; [Penney & Rukhin 1979](https://doi.org/10.1090/s0002-9939-1979-0539634-1), *d’Alembert’s functional equation on groups*


### Discrete Scale Invariance and Log-Periodic Functional Equations

`PaperLib.Analysis.FunctionalEquation.DiscreteScaleInvariance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FunctionalEquation/DiscreteScaleInvariance.lean) · 36 public theorems · 5 definitions · 688 lines

Theory of the **discrete scale invariance** functional equation on `(0, ∞)`, $$g(\lambda x) = \mu\, g(x) \qquad (x > 0),$$ for fixed scaling ratios $\lambda > 1$ and $\mu > 0$ ($\mu > 1$ in the supercritical regime), together with discrete-spectrum iteration $g(\lambda^n x) = \mu^n g(x)$ ($n \in \mathbb{Z}$), complete classification via log-periodic modulations $g(x) = x^\alpha F(\ln x / \ln \lambda)$ with $\alpha = \ln \mu / \ln \lambda$ and $1$-periodic $F(z + 1) = F(z)$, continuity and critical-point vanishing as $x \to 0^+$, inhomogeneous renormalization-group decimation series $f(x) = \sum_{n=0}^\infty \mu^{-n} h_0(\lambda^n x)$, and bilateral log-periodic Fourier and harmonic identities with log-frequency $\omega = 2\pi / \ln \lambda$.

**Main declarations**

- `Real.IsDiscreteScaleInvariant`, `Real.isDiscreteScaleInvariant_def`, `Real.isDiscreteScaleInvariant_iff`, `Real.isDiscreteScaleInvariant_congr`: predicate and characterization for discrete scale invariance $g(\lambda x) = \mu g(x)$ on `(0, ∞)`.
- `Real.IsDiscreteScaleInvariant.zero`, `Real.IsDiscreteScaleInvariant.add`, `Real.IsDiscreteScaleInvariant.neg`, `Real.IsDiscreteScaleInvariant.sub`, `Real.IsDiscreteScaleInvariant.smul`, `Real.IsDiscreteScaleInvariant.mul`, `Real.IsDiscreteScaleInvariant.apply_pow_mul`, `Real.IsDiscreteScaleInvariant.apply_zpow_mul`: algebraic closure and discrete-spectrum scaling $g(\lambda^n x) = \mu^n g(x)$ for $n \in \mathbb{N}$ and $n \in \mathbb{Z}$.
- `Real.dsiExponent`, `Real.dsiPeriodicProfile`, `Real.dsiPeriodicProfile_add_one`, `Real.periodic_dsiPeriodicProfile`, `Real.eq_rpow_mul_dsiPeriodicProfile`, `Real.isDiscreteScaleInvariant_rpow_mul_periodic`, `Real.isDiscreteScaleInvariant_iff_exists_periodic`: critical exponent $\alpha = \ln \mu / \ln \lambda$, $1$-periodic log-profile $F(z)$, and complete classification of discretely scale-invariant functions on `(0, ∞)`.
- `Real.continuousOn_dsiPeriodicProfile_iff`, `Real.bounded_of_continuous_periodic`, `Real.tendsto_nhdsWithin_zero_of_isDiscreteScaleInvariant_of_continuousOn`: continuity transfer between $g$ and $F$, uniform boundedness of continuous $1$-periodic profiles, and critical-point limit $g(x) \to 0$ as $x \to 0^+$ for $\lambda, \mu > 1$.
- `Real.rgDecimation_telescoping`, `Real.rgDecimation_eq_tsum`, `Real.rgDecimation_asymptotic_error`: finite telescoping identity, infinite series solution, and asymptotic remainder bound for the inhomogeneous renormalization-group decimation equation $f(x) = h_0(x) + \mu^{-1} f(\lambda x)$.
- `Real.logFreq`, `Complex.cpow_I_mul_logFreq`, `Real.bilateralLogFourierCoeff`, `Complex.re_tsum_cpow_eq_bilateral`, `Real.cos_sub_sin_eq_sign_sqrt_cos_add_arctan`, `Real.isDiscreteScaleInvariant_rpow`, `Real.isDiscreteScaleInvariant_rpow_mul_cos`, `Real.not_isDiscreteScaleInvariant_const_one`: log-frequency $\omega = 2\pi / \ln \lambda$, Euler log-periodic expansion, bilateral real-part Fourier identity, phase-amplitude harmonic identity, and positive/negative witnesses.

**Literature-linked results**

- *theorem, close match* — Power-law times 1-periodic log-profile characterization of discrete scale invariance and harmonic/log-periodic Fourier decompositions. (36 declarations; Sornette 1998)

**Sources**: [Kuczma, Choczewski & Ger 1990](https://doi.org/10.1017/cbo9781139086639), *Iterative Functional Equations*; [Aczel & Dhombres 1989](https://doi.org/10.1017/cbo9781139086578), *Functional Equations in Several Variables*; [Sornette 1998](https://doi.org/10.1016/s0370-1573(97)00076-8), *Discrete-scale invariance and complex dimensions*


### The Dyadic Midpoint Functional Equation

`PaperLib.Analysis.FunctionalEquation.DyadicMidpoint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FunctionalEquation/DyadicMidpoint.lean) · 73 public theorems · 3 definitions · 940 lines

Foundational real-analytic theory of the **dyadic midpoint functional operator** (centered second-difference / Jensen midpoint defect at basepoint `a : ℝ`) $$\Delta_a(u)(x) = u(x) + u(a) - 2 u\!\left(\frac{x + a}{2}\right) \qquad (x \in \mathbb{R})$$ and its **telescoping dyadic inverse series** $$\mathcal{S}_a(T)(x) = \sum_{k = 0}^{\infty} 2^k T\!\left(a + \frac{x - a}{2^k}\right).$$

**Main declarations**

- `Real.dyadicMidpointOp`, `Real.dyadicMidpointLinearMap`, `Real.dyadicMidpointOp_self`, `Real.dyadicMidpointOp_affine`: definition and `ℝ`-linear API of the dyadic midpoint operator.
- `Real.two_pow_mul_dyadicMidpointOp`, `Real.sum_range_two_pow_mul_dyadicMidpointOp`: single-step dyadic difference identity and exact finite telescoping sum.
- `Real.tendsto_two_pow_mul_sub_atTop`, `Real.eq_add_mul_sub_of_dyadicMidpointOp_eq_zero_on`, `Real.eq_add_mul_sub_of_dyadicMidpointOp_eq_zero`, `Real.dyadicMidpointOp_eq_zero_iff_exists_affine`, `Real.hasDerivAt_dyadicMidpointOp_self`, `Real.deriv_dyadicMidpointOp_self`: kernel classification and basepoint tangency.
- `Real.dyadicMidpointSeries`, `Real.dyadicMidpointOp_dyadicMidpointSeries`, `Real.summable_dyadicMidpointSeries_of_abs_le_sq`, `Real.tsum_abs_dyadicMidpointSeries_le_of_abs_le_sq`, `Real.hasDerivAt_dyadicMidpointSeries_of_abs_le_sq`, `Real.eq_dyadicMidpointSeries_iff_of_abs_le_sq`, `Real.eq_dyadicMidpointSeries_iff_of_convex_of_abs_le_sq`: telescoping dyadic inverse series, quadratic bounds, tangency, and uniqueness.
- `Real.eq_integral_iteratedDeriv_two_mul_sub`, `Real.two_pow_mul_eq_integral_iteratedDeriv_two`, `Real.abs_le_half_mul_sub_sq_of_iteratedDeriv_two_le`, `Real.tsum_abs_dyadicMidpointSeries_le_of_iteratedDeriv_two_le`, `Real.exists_differentiableAt_dyadicMidpointOp_eq_iff`: $C^2$ Taylor integral remainder, sharp quadratic bounds, and complete solvability characterization on open intervals `Set.Ioo l r`.
- `Real.dyadicMidpointSeries_sub_sq`, `Real.continuous_abs_sub_and_dyadicMidpointOp_eq_zero_and_not_affine`, `Real.not_exists_differentiableAt_dyadicMidpointOp_eq_sub`, `Real.not_summable_two_pow_mul_sub_of_ne`: explicit positive witness, continuous non-differentiable kernel sharpness counterexample, and first-order tangency obstruction witness.

**Literature-linked results**

- *theorem, close match* — Algebraic midpoint invariance, additivity, convergence of dyadic midpoint series, and regularity implications for Jensen-type equations. (73 declarations; Cholewa 1984; Forti 1995)

**Sources**: [Kuczma 2009](https://doi.org/10.1007/978-3-7643-8749-5), *An Introduction to the Theory of Functional Equations and Inequalities*; [Sahoo & Riedel 1998](https://doi.org/10.1142/3857), *Mean Value Theorems and Functional Equations*; [Cholewa 1984](https://doi.org/10.1007/bf02192660), *Remarks on the stability of functional equations*; [Forti 1995](https://doi.org/10.1007/bf01831117), *Hyers-Ulam stability of functional equations in several variables*


### Exponential Cauchy Functional Equations

`PaperLib.Analysis.FunctionalEquation.ExponentialCauchy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FunctionalEquation/ExponentialCauchy.lean) · 20 public theorems · 1 definitions · 379 lines

Theory of the complex-valued **exponential Cauchy functional equation** on `ℝ`, $$\varphi(s + t) = \varphi(s)\,\varphi(t) \qquad (s, t \in \mathbb{R}),$$ together with neighborhood extension from a symmetric interval `[-ε, ε]`, differentiability bootstrapping via integral averaging, and complete classification of continuous and unit-bounded continuous solutions. In particular, every continuous unit-bounded solution with $\varphi(0) = 1$ has the form $\varphi(t) = \exp(i b t)$ for a real constant $b$.

**Main declarations**

- `Complex.IsExponentialCauchy`, `Complex.isExponentialCauchy_def`, `Complex.isExponentialCauchy_iff`, `Complex.isExponentialCauchy_congr`: predicate and characterization for the complex exponential Cauchy functional equation on `ℝ`.
- `Complex.IsExponentialCauchy.apply_zero_eq_zero_or_one`, `Complex.IsExponentialCauchy.eq_zero_of_apply_zero_eq_zero`, `Complex.IsExponentialCauchy.ne_zero_of_apply_zero_eq_one`, `Complex.IsExponentialCauchy.apply_neg_eq_inv`, `Complex.IsExponentialCauchy.apply_nat_mul_add`, `Complex.isExponentialCauchy_of_local_Icc`: elementary algebraic properties and extension from `[-ε, ε] × ℝ` to `ℝ × ℝ`.
- `Complex.isExponentialCauchy_const_zero`, `Complex.isExponentialCauchy_const_one`, `Complex.isExponentialCauchy_exp_mul`, `Complex.not_isExponentialCauchy_id`, `Complex.not_isExponentialCauchy_const_two`, `Complex.exists_isExponentialCauchy_continuous_not_unit_bounded`: positive, negative, and unit-boundedness sharpness witnesses.
- `Complex.IsExponentialCauchy.differentiable_of_continuous`, `Complex.IsExponentialCauchy.deriv_eq_deriv_zero_mul`, `Complex.IsExponentialCauchy.exists_eq_exp_of_continuous`, `Complex.IsExponentialCauchy.eq_zero_or_exists_eq_exp_of_continuous`, `Complex.IsExponentialCauchy.exists_eq_exp_real_mul_I_of_continuous`: differentiability via integral averaging and classification of continuous and unit-bounded solutions.

**Literature-linked results**

- *theorem, close match* — Zero-or-one dichotomy at zero, nonvanishing criterion, positivity on R, and exponential characterization under continuity or boundedness. (20 declarations; Sikorska 2009; Brzdęk & Sikorska 2009; Kominek & Sikorska 2015)

**Sources**: [Kuczma 2009](https://doi.org/10.1007/978-3-7643-8749-5), *An Introduction to the Theory of Functional Equations and Inequalities*; [Kannappan 2009](https://doi.org/10.1007/978-0-387-89492-8), *Functional Equations and Inequalities with Applications*; [Sikorska 2009](https://doi.org/10.1016/j.aml.2009.09.004), *Exponential functional equation on spheres*; [Brzdęk & Sikorska 2009](https://doi.org/10.1016/j.na.2009.11.036), *A conditional exponential functional equation and its stability*; [Kominek & Sikorska 2015](https://doi.org/10.1007/s00010-015-0362-2), *Alienation of the logarithmic and exponential functional equations*


### Cauchy Additive Maps, Jordan--von Neumann Parallelogram Maps, and Degree-$\le 2$ Group Polynomials

`PaperLib.Analysis.FunctionalEquation.GroupPolynomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FunctionalEquation/GroupPolynomial.lean) · 31 public theorems · 4 definitions · 484 lines

This module develops Cauchy additive maps, Jordan--von Neumann parallelogram-law maps, their relationship to canonical group polynomials (`GroupPolynomial.IsGroupPolynomialOfDegLe`, `GroupPolynomial.IsGroupPolynomial`, `GroupPolynomial.groupPolynomialDegree`, and `PaperLib.GroupPolynomial.IsGeneralizedPolynomialOfDegLe` from `PaperLib.Algebra.Group.DjokovicPolynomial`), and subgroup extensions of parallelogram-law maps into $\mathbb{Q}$-modules:

1. **Cauchy additive maps (`FiniteDifference.IsCauchyAdditive`)**: additive maps $l : X \to Y$ satisfy $l(0) = 0$, $l(-x) = -l(x)$, $l(m \cdot x) = m \cdot l(x)$, `GroupPolynomial.IsGroupPolynomialOfDegLe 1 l`, and the degree dichotomy $l = 0 \lor \mathrm{groupPolynomialDegree}(l) = 1$.
2. **Sharpness of $\mathbb{Q}$-divisibility over $\mathbb{Z}$ (`FiniteDifference.intChooseTwo`)**: the integer binomial map $x \mapsto x(x - 1)/2$ on $\mathbb{Z}$ satisfies `GroupPolynomial.IsGroupPolynomialOfDegLe 2 intChooseTwo` yet admits no representation $C_2(0) + l(x) + B(x, x)$ with $l$ Cauchy additive and $B$ biadditive over $\mathbb{Z}$.
3. **Jordan--von Neumann parallelogram maps (`FiniteDifference.IsParallelogramLaw`)**: maps $P : X \to Y$ satisfying $P(x + y) + P(x - y) = 2 \cdot (P(x) + P(y))$ satisfy $(\Delta_h^2 P)(x) = 2 \cdot P(h)$ and `GroupPolynomial.IsGroupPolynomialOfDegLe 2 P`; into a $\mathbb{Q}$-module $Y$, they coincide with diagonals $x \mapsto B(x, x)$ of symmetric biadditive maps, satisfy $P(0) = 0$, $P(-x) = P(x)$, $P(m \cdot x) = m^2 \cdot P(x)$, and the dichotomy $P = 0 \lor \mathrm{groupPolynomialDegree}(P) = 2$, and extend from any subgroup $G \le X$ to $X$.
4. **Degree-$\le 2$ group polynomial decomposition (`FiniteDifference.isGroupPolynomialOfDegLe_two_iff`)**: into a $\mathbb{Q}$-module $Y$, `GroupPolynomial.IsGroupPolynomialOfDegLe 2 T` holds if and only if $T(x) = P(x) + l(x) + r$ for a parallelogram-law map $P$, a Cauchy additive map $l$, and a constant $r \in Y$.

**Main declarations**

- `FiniteDifference.IsCauchyAdditive`, `FiniteDifference.IsCauchyAdditive.isGroupPolynomialOfDegLe_one`, `FiniteDifference.IsCauchyAdditive.eq_zero_or_groupPolynomialDegree_eq_one`: Cauchy additive maps and their degree-`1` dichotomy.
- `FiniteDifference.intChooseTwo`, `FiniteDifference.isGroupPolynomialOfDegLe_two_intChooseTwo`, `FiniteDifference.not_exists_int_biadditive_intChooseTwo`: integer sharpness witness on `ℤ`.
- `FiniteDifference.IsParallelogramLaw`, `FiniteDifference.IsParallelogramLaw.fwdDiff_two_eq`, `FiniteDifference.IsParallelogramLaw.isGroupPolynomialOfDegLe_two`, `FiniteDifference.isParallelogramLaw_iff_exists_symm_biadditive`, `FiniteDifference.IsParallelogramLaw.eq_zero_or_groupPolynomialDegree_eq_two`: parallelogram-law maps, biadditive diagonal representation, and degree-`2` dichotomy.
- `FiniteDifference.exists_isParallelogramLaw_extends`: subgroup extension of parallelogram-law maps into `ℚ`-modules via Baer's criterion `Module.Baer ℤ`.
- `FiniteDifference.isGroupPolynomialOfDegLe_two_iff`, `FiniteDifference.exists_parallelogram_cauchy_of_groupPolynomialDegree_le_two`: decomposition of group polynomials of degree `≤ 2` into parallelogram, Cauchy additive, and constant terms.

**Literature-linked results**

- *theorem, close match* — Degree characterizations of generalized group polynomials, multiadditive polarizations, and connections with the Jordan–von Neumann identity. (31 declarations; Jordan & Neumann 1935; Székelyhidi 1985; Jung 1998)

**Sources**: [Székelyhidi 1991](https://doi.org/10.1142/1406), *Convolution Type Functional Equations on Topological Abelian Groups*; [Kuczma 2009](https://doi.org/10.1007/978-3-7643-8749-5), *An Introduction to the Theory of Functional Equations and Inequalities*; [Jordan & Neumann 1935](https://doi.org/10.2307/1968653), *On Inner Products in Linear, Metric Spaces*; [Székelyhidi 1985](https://doi.org/10.1007/bf01955017), *Regularity properties of polynomials on groups*; [Jung 1998](https://doi.org/10.1006/jmaa.1998.5916), *On the Hyers–Ulam Stability of the Functional Equations That Have the Quadratic Property*


### Székelyhidi's Boundedness and Pointwise-Continuity Theorems for Group Polynomials

`PaperLib.Analysis.FunctionalEquation.GroupPolynomialBoundedness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FunctionalEquation/GroupPolynomialBoundedness.lean) · 10 public theorems · 0 definitions · 978 lines

This module establishes **Székelyhidi's boundedness and pointwise-continuity theorems** for polynomial functions from abelian groups into real topological vector spaces:

1. **Boundedness theorem**: Every group polynomial `p : G → X` from an abelian group `G` into a Hausdorff real topological vector space `X` whose range is von Neumann bounded is constant (`GroupPolynomial.eq_const_of_isGeneralizedPolynomialOfDegLe_of_isVonNBounded_range`, `GroupPolynomial.eq_const_of_isVonNBounded_range`).
2. **Continuity from continuity at a point**: If `G` is a topological abelian group generated by every neighborhood of `0`, `X` is a locally convex real topological vector space, and `p : G → X` is a group polynomial continuous at a single point `x₀`, then `p` is continuous everywhere on `G` (`GroupPolynomial.IsMultiadditive.continuous_of_continuousAt_zero`, `GroupPolynomial.IsHomogeneousMonomial.continuous_of_continuousAt_zero`, `GroupPolynomial.IsGeneralizedPolynomialOfDegLe.continuous_of_continuousAt`, `GroupPolynomial.IsGroupPolynomialOfDegLe.continuous_of_continuousAt`, `GroupPolynomial.IsGroupPolynomial.continuous_of_continuousAt`). We also prove the local convexity-free variant when `G` is a topological `ℚ`-vector space (`GroupPolynomial.IsGroupPolynomial.continuous_of_continuousSMul_rat_of_continuousAt`).
3. **Examples and counterexamples**: A concrete continuous quadratic polynomial on `ℝ` (`GroupPolynomial.isContinuous_sq_add_three_real`) and an indiscrete-topology counterexample showing that `[T2Space X]` cannot be omitted in the boundedness theorem (`GroupPolynomial.not_const_polynomial_indiscrete_top`).

**Main declarations**

- `GroupPolynomial.eq_const_of_isGeneralizedPolynomialOfDegLe_of_isVonNBounded_range`, `GroupPolynomial.eq_const_of_isVonNBounded_range`: Székelyhidi's boundedness theorem.
- `GroupPolynomial.IsMultiadditive.continuous_of_continuousAt_zero`, `GroupPolynomial.IsHomogeneousMonomial.continuous_of_continuousAt_zero`, `GroupPolynomial.IsGeneralizedPolynomialOfDegLe.continuous_of_continuousAt`, `GroupPolynomial.IsGroupPolynomialOfDegLe.continuous_of_continuousAt`, `GroupPolynomial.IsGroupPolynomial.continuous_of_continuousAt`, `GroupPolynomial.IsGroupPolynomial.continuous_of_continuousSMul_rat_of_continuousAt`: automatic global continuity from continuity at one point.
- `GroupPolynomial.isContinuous_sq_add_three_real`, `GroupPolynomial.not_const_polynomial_indiscrete_top`: a continuous quadratic polynomial on `ℝ` and a counterexample showing necessity of `[T2Space X]` in the boundedness theorem.

**Literature-linked results**

- *theorem, close match* — Constancy of globally bounded group polynomials and continuity of locally bounded generalized polynomials in topological groups. (10 declarations; Székelyhidi 1985; Davison 2008)

**Sources**: [Székelyhidi 1991](https://doi.org/10.1142/1406), *Convolution Type Functional Equations on Topological Abelian Groups*; [Stetkær 2013](https://doi.org/10.1142/8830), *Functional Equations on Groups*; [Székelyhidi 1985](https://doi.org/10.1007/bf01955017), *Regularity properties of polynomials on groups*; [Davison 2008](https://doi.org/10.1007/s00010-007-2916-4), *D’Alembert’s functional equation on topological groups*


### Measure-Theoretic Automatic Continuity of Group Polynomials

`PaperLib.Analysis.FunctionalEquation.GroupPolynomialRegularity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FunctionalEquation/GroupPolynomialRegularity.lean) · 8 public theorems · 1 definitions · 706 lines

This module establishes **Székelyhidi's measure-theoretic regularity theorems** for polynomial functions on locally compact Hausdorff topological abelian groups:

1. **Compact generation implies `σ`-compactness**: Any topological abelian group `G` admitting a compact neighborhood of `0` and generated algebraically by every neighborhood of `0` is `σ`-compact (`GroupPolynomial.sigmaCompactSpace_of_exists_compact_mem_nhds_closure_eq_top`).
2. **Automatic continuity from boundedness on a positive-measure set**: If `G` is a locally compact Hausdorff topological abelian group generated by every neighborhood of `0`, equipped with an inner regular additive Haar measure `μ` (`IsAddHaarMeasure`, `InnerRegularCompactLTTop`), and `X` is a Hausdorff locally convex real topological vector space, then any group polynomial `p : G → X` whose image on a `μ`-measurable set `S` of strictly positive measure is von Neumann bounded is continuous on `G` (`GroupPolynomial.IsGroupPolynomialOfDegLe.continuous_of_isVonNBounded_image`, `GroupPolynomial.IsGroupPolynomial.continuous_of_isVonNBounded_image`).
3. **Automatic continuity from measurability on a positive-measure set**: If in addition `X` is locally bounded (admits a von Neumann bounded neighborhood of `0`) and equipped with an opens measurable structure (`OpensMeasurableSpace X`), then any group polynomial `p : G → X` that is `μ`-a.e. measurable on a `μ`-null-measurable set `S` of strictly positive measure (in particular, measurable on `S`, or `μ`-a.e. measurable on `ℝ` with values in `ℝ`) is continuous on `G` (`GroupPolynomial.IsGroupPolynomial.continuous_of_nullMeasurable_image`, `GroupPolynomial.IsGroupPolynomial.continuous_of_measurable_restrict`, `GroupPolynomial.IsGroupPolynomial.continuous_of_aemeasurable_real`).
4. **Base-case and sharpness witnesses**: A positive witness for `x ↦ x ^ 2` bounded on `[0, 1]` (`GroupPolynomial.isContinuous_of_isVonNBounded_image_real_sq`) and a sharpness witness on `ℝ × ℤ` (with usual topology on the first factor and discrete topology on the second) showing that the neighborhood-generation hypothesis `∀ U ∈ 𝓝 0, AddSubgroup.closure U = ⊤` cannot be omitted (`GroupPolynomial.not_continuous_of_isVonNBounded_image_without_closure_eq_top`).

**Main declarations**

- `GroupPolynomial.sigmaCompactSpace_of_exists_compact_mem_nhds_closure_eq_top`: `σ`-compactness of locally compact abelian groups generated by every neighborhood of `0`.
- `GroupPolynomial.IsGroupPolynomialOfDegLe.continuous_of_isVonNBounded_image`, `GroupPolynomial.IsGroupPolynomial.continuous_of_isVonNBounded_image`: automatic continuity from von Neumann boundedness on a positive-measure set.
- `GroupPolynomial.IsGroupPolynomial.continuous_of_nullMeasurable_image`, `GroupPolynomial.IsGroupPolynomial.continuous_of_measurable_restrict`, `GroupPolynomial.IsGroupPolynomial.continuous_of_aemeasurable_real`: automatic continuity from measurability on a positive-measure set into locally bounded spaces.
- `GroupPolynomial.isContinuous_of_isVonNBounded_image_real_sq`, `GroupPolynomial.not_continuous_of_isVonNBounded_image_without_closure_eq_top`: positive and sharpness witnesses under standard Lean axioms.

**Literature-linked results**

- *theorem, close match* — Automatic continuity of von Neumann bounded, measurable, and Haar-measurable generalized polynomials on topological groups. (8 declarations; Székelyhidi 1985; Jurkat 1965)

**Sources**: [Székelyhidi 1991](https://doi.org/10.1142/1406), *Convolution Type Functional Equations on Topological Abelian Groups*; [Járai 2005](https://doi.org/10.1007/b105379), *Regularity Properties of Functional Equations in Several Variables*; [Székelyhidi 1985](https://doi.org/10.1007/bf01955017), *Regularity properties of polynomials on groups*; [Jurkat 1965](https://doi.org/10.1090/s0002-9939-1965-0179496-8), *On Cauchy’s functional equation*


### Hyers–Ulam Stability of Additive and Logarithmic Functional Equations

`PaperLib.Analysis.FunctionalEquation.HyersUlam` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FunctionalEquation/HyersUlam.lean) · 64 public theorems · 9 definitions · 849 lines

Foundational Banach-space and real-analytic theory of **Hyers–Ulam stability** for additive, multiplicative-to-additive, and logarithmic functional equations following Hyers (1941) and Forti (1995). Working on arbitrary commutative semigroups without assuming an identity element or inverses, we construct the canonical Hyers dyadic limit map `NormedSpace.hyersLim`, establish its geometric convergence rate, additivity, uniform defect bound, and uniqueness among all additive maps at bounded distance, transfer the theory to multiplicative commutative semigroups, and specialize to real logarithmic functional equations on `(0, ∞)` (`Real.IsLogarithmicPos`) and `(0, 1)` (`Real.IsLogarithmicIoo`) together with unique domain extension (`Real.extendLogarithmicIoo`), boundedness rigidity, and sharpness witnesses.

**Main declarations**

- `NormedSpace.hyersDouble`, `NormedSpace.hyersSeq`, `NormedSpace.hyersLim`, `NormedSpace.hyersAddHom`, `NormedSpace.cauchySeq_hyersSeq`, `NormedSpace.tendsto_hyersSeq`, `NormedSpace.norm_hyersSeq_sub_hyersLim_le`, `NormedSpace.norm_sub_hyersLim_le`, `NormedSpace.hyersLim_add`, `NormedSpace.eq_of_add_of_norm_sub_le`, `NormedSpace.eq_zero_of_add_of_norm_le`, `NormedSpace.eq_hyersLim_of_add_of_norm_sub_le`, `NormedSpace.hyers_ulam_stability_add`, `NormedSpace.hyers_ulam_stability_addHom`, `NormedSpace.hyers_ulam_stability_mul`: dyadic doubling, Hyers's stability theorem and uniqueness on commutative semigroups into real Banach spaces, and its multiplicative-to-additive counterpart.
- `Real.IsLogarithmicPos`, `Real.IsLogarithmicIoo`, `Real.isLogarithmicPos_iff`, `Real.isLogarithmicIoo_iff`, `Real.IsLogarithmicPos.isLogarithmicIoo`, `Real.IsLogarithmicPos.apply_one`, `Real.IsLogarithmicPos.apply_inv`, `Real.IsLogarithmicPos.apply_div`, `Real.IsLogarithmicPos.apply_pow`, `Real.IsLogarithmicPos.apply_zpow`: logarithmic functional equations on `(0, ∞)` and `(0, 1)` and their algebraic laws.
- `Real.exists_isLogarithmicPos_of_abs_mul_sub_le`, `Real.exists_isLogarithmicIoo_of_abs_mul_sub_le`: Hyers–Ulam stability and uniqueness for real logarithmic functions on `(0, ∞)` and `(0, 1)`.
- `Real.IsLogarithmicIoo.apply_pow`, `Real.extendLogarithmicIoo`, `Real.IsLogarithmicIoo.extendLogarithmicIoo_eq_on_Ioo`, `Real.IsLogarithmicIoo.isLogarithmicPos_extendLogarithmicIoo`, `Real.IsLogarithmicIoo.extendLogarithmicIoo_inv`, `Real.IsLogarithmicIoo.extendLogarithmicIoo_sub_eq`, `Real.IsLogarithmicPos.eq_extendLogarithmicIoo`, `Real.IsLogarithmicIoo.existsUnique_extension`, `Real.IsLogarithmicIoo.eq_zero_of_bdd`, `Real.IsLogarithmicPos.eq_zero_of_bdd`: unique extension of logarithmic functions from `(0, 1)` to `(0, ∞)` and boundedness rigidity.
- `Real.isLogarithmicPos_mul_log`, `Real.isLogarithmicIoo_mul_log`, `Real.not_exists_abs_mul_log_le_on_Ioo`, `Real.not_exists_abs_mul_log_le_of_pos`, `Real.not_isLogarithmicIoo_id`, `Real.not_isLogarithmicPos_id`, `Real.abs_log_add_sin_mul_sub_le`, `Real.log_add_sin_apply_one_mul_one_ne`, `Real.not_isLogarithmicPos_log_add_sin`, `Real.not_isLogarithmicIoo_log_add_sin`: positive, negative, and approximate-logarithmic sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Hyers' direct stability theorem, Găvruţa generalization, and unique additive/logarithmic approximation bounds. (64 declarations; Hyers 1941; Gavruta 1994; Rassias 2000)

**Sources**: [Hyers, Isac & Rassias 1998](https://doi.org/10.1007/978-1-4612-1790-9), *Stability of Functional Equations in Several Variables*; [Jung 2011](https://doi.org/10.1007/978-1-4419-9637-4), *Hyers-Ulam-Rassias Stability of Functional Equations in Nonlinear Analysis*; [Hyers 1941](https://doi.org/10.1073/pnas.27.4.222), *On the Stability of the Linear Functional Equation*; [Gavruta 1994](https://doi.org/10.1006/jmaa.1994.1211), *A Generalization of the Hyers-Ulam-Rassias Stability of Approximately Additive Mappings*; [Rassias 2000](https://doi.org/10.1023/a:1006499223572), *On the Stability of Functional Equations and a Problem of Ulam*


### Fundamental Equation of Information of Multiplicative Type

`PaperLib.Analysis.FunctionalEquation.InfoEquation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FunctionalEquation/InfoEquation.lean) · 22 public theorems · 6 definitions · 878 lines

This module proves the general algebraic classification of solutions `(μ, h)` to the **Fundamental Equation of Information of Multiplicative Type (FEIM)** $$h(x) + \mu(1 - x)\, h\!\left(\frac{y}{1 - x}\right) = h(y) + \mu(1 - y)\, h\!\left(\frac{x}{1 - y}\right)$$ for `(x, y) ∈ Real.feimPairs ι`, where `x, y, x + y ∈ Real.unitOpenBox ι` and `μ` is multiplicative on `Real.unitOpenBox ι`, without any regularity hypotheses (continuity, measurability, or integrability).

**Main declarations**

- `Real.feimPairs`, `Real.feimPairs_def`, `Real.mem_feimPairs_iff`, `Real.feimPairs_symm`, `Real.div_one_sub_mem_unitOpenBox_of_mem_feimPairs`: admissible pairs `(x, y)` on `Real.unitOpenBox ι` and closure under `y / (1 - x)`.
- `Real.IsFEIMOn`, `Real.isFEIMOn_def`, `Real.isFEIMOn_iff`, `Real.isFEIMOn_unitOpenBox_iff`, `Real.isFEIMOn_congr`: FEIM predicate, unfolding equivalences, and congruence on `Real.unitOpenBox ι`.
- `Real.isFEIMOn_const_of_eq_zero`, `Real.isFEIMOn_of_isProjectionOn`, `Real.isFEIMOn_of_eq_one`, `Real.isFEIMOn_of_isMultiplicativeOn`, `Real.not_isFEIMOn_one_coord_fin1`: positive solution families and negative witness on `Fin 1`.
- `Real.exists_const_of_isFEIMOn_zero`, `Real.exists_log_of_isFEIMOn_proj`, `Real.exists_log_of_isFEIMOn_one`, `Real.exists_linear_of_isFEIMOn_other`: general algebraic solution theorems across the four regimes of `μ`.
- `Real.exists_log_of_isFEIMOn_proj_sym`, `Real.exists_const_of_isFEIMOn_one_sym`, `Real.exists_linear_of_isFEIMOn_other_sym`, `Real.exists_eq_of_isFEIMOn_sym`: specializations for symmetric solutions satisfying `h (1 - x) = h x` on `Real.unitOpenBox ι`.
- `Real.isFEIMOn_iff_of_isMultiplicativeOn`: complete `↔` characterization of FEIM solutions when `μ` is multiplicative on `Real.unitOpenBox ι`.

**Literature-linked results**

- *theorem, close match* — Symmetry, recursive reductions, and structural consequences of the fundamental equation of information. (22 declarations; Lee 1964; Mittal 1975; Sander 1987)

**Sources**: [Ebanks, Sahoo & Sander 1998](https://doi.org/10.1142/9789812817167), *Characterizations of Information Measures*; [Aczel & Dhombres 1989](https://doi.org/10.1017/cbo9781139086578), *Functional Equations in Several Variables*; [Lee 1964](https://doi.org/10.1214/aoms/1177703765), *On the Axioms of Information Theory*; [Sander 1987](https://doi.org/10.1007/bf01836160), *The fundamental equation of information and its generalizations*; [Mittal 1975](https://doi.org/10.1007/bf01899712), *On some functional equations concerning entropy, directed divergence and inaccuracy*


### Regularity of the Fundamental Equation of Information

`PaperLib.Analysis.FunctionalEquation.InfoRegularity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FunctionalEquation/InfoRegularity.lean) · 15 public theorems · 2 definitions · 1,161 lines

This module proves the one-dimensional Aczél–Daróczy regularity theorem for symmetric information functions `h : ℝ → ℝ` on `Set.Ioo (0 : ℝ) 1`, characterizing all regular solutions of `h x = h (1 - x)` and the fundamental equation of information $$h(x) + (1 - x)\, h\!\left(\frac{y}{1 - x}\right) = h(y) + (1 - y)\, h\!\left(\frac{x}{1 - y}\right) \qquad (x, y > 0,\ x + y &lt; 1)$$ as scalar multiples `c * Real.shannonInfo1D x` under four progressively weaker hypotheses:

1. **Interval integrability (`Real.eq_mul_shannonInfo1D_of_intervalIntegrable`)**: integrating against `y` over `[(1 - x)/4, (1 - x)/2]` expresses `h` in terms of primitives `F` and `G`, bootstrapping continuity to `C²` regularity on `(0, 1)` and yielding the second-order ODE `h'' t = C / (t * (1 - t))` on `(0, 1)`.
2. **Continuity (`Real.eq_mul_shannonInfo1D_of_continuousOn`)**: immediate corollary of interval integrability.
3. **Local boundedness on an open subinterval (`Real.eq_mul_shannonInfo1D_of_bddOn_Ioo`)**: given the logarithmic representation `h x = x * l x + (1 - x) * l (1 - x)`, boundedness on `(a, b)` forces uniform boundedness near `0` and on all of `(0, 1)`, which iterates via `H (x ^ 2)` to vanishing at `1⁻` and `0⁺`, continuity on `(0, 1)`, and reduction to the continuous case.
4. **Pointwise continuity (`Real.eq_mul_shannonInfo1D_of_continuousAt`)** and **almost-everywhere strong measurability (`Real.eq_mul_shannonInfo1D_of_aestronglyMeasurable`)**: deduced by establishing local boundedness on an open subinterval.

**Main declarations**

- `Real.shannonInfo1D`, `Real.shannonInfo1D_def`, `Real.shannonInfo1D_apply`, `Real.shannonInfo1D_symm`, `Real.shannonInfo1D_half`, `Real.shannonInfo1D_feim`: the 1D Shannon information function `x * Real.log x + (1 - x) * Real.log (1 - x)` and its symmetry, midpoint evaluation, and fundamental-equation identity.
- `Real.IsSymmInfoFun1D`, `Real.isSymmInfoFun1D_def`, `Real.isSymmInfoFun1D_iff`, `Real.isSymmInfoFun1D_congr`, `Real.isSymmInfoFun1D_mul_shannonInfo1D`, `Real.not_isSymmInfoFun1D_id`: predicate for symmetric 1D information functions, congruence, and positive/negative witnesses.
- `Real.eq_mul_shannonInfo1D_of_intervalIntegrable`: classification under interval integrability on closed subintervals of `(0, 1)`.
- `Real.eq_mul_shannonInfo1D_of_continuousOn`: classification under continuity on `(0, 1)`.
- `Real.eq_mul_shannonInfo1D_of_bddOn_Ioo`: classification under boundedness on a subinterval `(a, b) ⊆ (0, 1)` together with the logarithmic representation.
- `Real.eq_mul_shannonInfo1D_of_continuousAt`: classification under continuity at a single point in `(0, 1)` together with the logarithmic representation.
- `Real.eq_mul_shannonInfo1D_of_aestronglyMeasurable`: classification under almost-everywhere strong measurability on `(0, 1)` together with the logarithmic representation.

**Literature-linked results**

- *theorem, close match* — Lee's measurability and Daróczy–Maksa regularity theorems characterizing Shannon entropy on (0, 1) from symmetry and FEIM. (15 declarations; Lee 1964; Losonczi & Maksa 1982; Sander 1987)

**Sources**: [Ebanks, Sahoo & Sander 1998](https://doi.org/10.1142/9789812817167), *Characterizations of Information Measures*; [Járai 2005](https://doi.org/10.1007/b105379), *Regularity Properties of Functional Equations in Several Variables*; [Lee 1964](https://doi.org/10.1214/aoms/1177703765), *On the Axioms of Information Theory*; [Losonczi & Maksa 1982](https://doi.org/10.1007/bf01895217), *On some functional equations of the information theory*; [Sander 1987](https://doi.org/10.1007/bf01836160), *The fundamental equation of information and its generalizations*


### Involutions of Real Intervals

`PaperLib.Analysis.FunctionalEquation.IntervalInvolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FunctionalEquation/IntervalInvolution.lean) · 37 public theorems · 2 definitions · 709 lines

Foundational real-analytic and order-topological theory of **Babbage's involutive functional equation** $$\varphi(\varphi(x)) = x \qquad (x \in I)$$ on subsets and intervals (order-connected subsets) of the real line `ℝ`, following Aczél (1966) and Zampieri's rotated-graph construction. We develop the set-theoretic API of involutions on subsets of `ℝ`, monotonicity of continuous injective maps and pasting of continuous functions on overlapping order-connected sets (together with sharpness of nonemptiness of the overlap), the Aczél–Zampieri dichotomy (`φ = id` or `StrictAntiOn φ I`) and continuity-sharpness witnesses, existence and uniqueness of the fixed point of a continuous strictly decreasing interval involution together with its strict sign partition, and Zampieri's rotated-graph parametrization `x ↦ x - 2 * g⁻¹(x)` for `g(u) = u + ψ(u)` with `ψ` even and `|ψ'| < 1`, establishing continuity, strict antitonicity, differentiability, and real-analyticity on the open interior.

**Main declarations**

- `Real.IsInvolutionOn`, `Real.isInvolutionOn_def`, `Real.isInvolutionOn_iff`, `Real.IsInvolutionOn.mapsTo`, `Real.IsInvolutionOn.apply_mem`, `Real.IsInvolutionOn.apply_apply`, `Real.IsInvolutionOn.injOn`, `Real.IsInvolutionOn.surjOn`, `Real.IsInvolutionOn.image_eq`, `Real.IsInvolutionOn.bijOn`, `Real.isInvolutionOn_congr`, `Real.IsInvolutionOn.union`: definition and set-theoretic API for involutions on subsets of `ℝ`.
- `Real.ordConnected_image_of_continuousOn`, `Real.strictMonoOn_or_strictAntiOn_of_continuousOn_injOn`, `Real.ordConnected_union_of_inter_nonempty`, `Real.continuousOn_union_of_ordConnected_inter_nonempty`, `Real.exists_ordConnected_union_continuousOn_not_continuousOn_union`: order-connectedness of continuous images, strict monotonicity/antitonicity of continuous injective maps on intervals, overlapping interval pasting, and sharpness of `I ∩ J ≠ ∅`.
- `Real.IsInvolutionOn.eq_id_or_strictAntiOn`, `Real.isInvolutionOn_id`, `Real.isInvolutionOn_const_sub`, `Real.isInvolutionOn_inv_Ioi`, `Real.not_isInvolutionOn_mul_two_univ`, `Real.exists_isInvolutionOn_univ_not_eq_id_not_strictAntiOn`: Aczél–Zampieri dichotomy for continuous interval involutions together with positive, negative, and discontinuous counterexample witnesses.
- `Real.IsInvolutionOn.existsUnique_fixed_of_strictAntiOn`, `Real.IsInvolutionOn.lt_apply_of_lt_fixed`, `Real.IsInvolutionOn.apply_lt_of_fixed_lt`: unique fixed point and strict sign partition for decreasing interval involutions.
- `Real.zampieriInvolution`, `Real.zampieriInvolution_def`, `Real.image_id_add_eq_Icc`, `Real.zampieriInvolution_apply_add`, `Real.zampieriInvolution_fixed`, `Real.isInvolutionOn_zampieriInvolution`, `Real.strictAntiOn_zampieriInvolution`, `Real.continuousOn_zampieriInvolution`, `Real.strictMonoOn_id_add_of_abs_deriv_lt_one`, `Real.differentiableOn_zampieriInvolution`, `Real.analyticAt_zampieriInvolution`, `Real.isInvolutionOn_zampieriInvolution_quarter_sq`, `Real.analyticAt_zampieriInvolution_quarter_sq`: Zampieri's rotated-graph construction of continuous, differentiable, and real-analytic strictly decreasing interval involutions, together with an explicit nonlinear quadratic witness.

**Literature-linked results**

- *theorem, close match* — Injectivity, bijectivity, monotonicity, fixed-point structure, and normal-form properties of continuous interval involutions. (37 declarations; Olbryś 2004; Ger 1975)

**Sources**: [Kuczma, Choczewski & Ger 1990](https://doi.org/10.1017/cbo9781139086639), *Iterative Functional Equations*; [Aczel & Dhombres 1989](https://doi.org/10.1017/cbo9781139086578), *Functional Equations in Several Variables*; [Olbryś 2004](https://doi.org/10.1007/s00010-003-2718-2), *On the measurability and the Baire property of t-Wright-convex functions*; [Ger 1975](https://doi.org/10.4064/fm-89-2-131-149), *On some functional equations with a restricted domain*


### Jessen–Karpf–Thorup Functional Equations on Positive Cones

`PaperLib.Analysis.FunctionalEquation.JessenKarpfThorup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FunctionalEquation/JessenKarpfThorup.lean) · 15 public theorems · 8 definitions · 987 lines

This module develops the homological and differential-algebraic theory of **Jessen–Karpf–Thorup functional equations** on the open positive orthant `Real.openPosOrthant ι` without any regularity assumptions:

1. **Symmetric 2-cocycles on cones (`Real.IsSymmetricCocycleOn`)**: every symmetric real-valued 2-cocycle on `Real.openPosOrthant ι` is the Cauchy difference `φ u + φ v - φ (u + v)` of a map `φ : (ι → ℝ) → ℝ`, proved by forming the abelian extension monoid on `({0} ∪ openPosOrthant ι) × ℝ`, passing to `Algebra.GrothendieckAddGroup`, and splitting the kernel embedding via divisibility of `ℝ` over `ℤ`.
2. **1D Jessen–Karpf–Thorup theorem (`Real.exists_log_addMonoidHom_of_cauchyDiff_homog`)**: every function `g : ℝ → ℝ` whose Cauchy difference on `(0, ∞)` is positively homogeneous of degree `1` decomposes on `(0, ∞)` as `g x = x * l x + a x` for a logarithmic map `l` on `(0, ∞)` and an additive homomorphism `a : ℝ →+ ℝ`. The proof establishes `Algebra.FormallySmooth ℚ ℝ` via transcendence bases and lifts `ℝ →ₐ[ℚ] (ℝ × ℝ) ⧸ I` across a square-zero extension twisted by the multiplicative Hochschild cocycle `Δ x y = f (x * y) - x * f y - y * f x`.
3. **Vector Jessen–Karpf–Thorup theorem (`Real.exists_isLogarithmicOn_eq_of_isSymmetricCocycleOn_proj`)**: on a finite open positive orthant `Real.openPosOrthant ι` with distinguished coordinate `i₀ : ι`, every symmetric 2-cocycle `G` satisfying the coordinate-`i₀` homogeneity `G (t * u) (t * v) = t i₀ * G u v` has the form `G u v = u i₀ * l u + v i₀ * l v - (u i₀ + v i₀) * l (u + v)` for a logarithmic map `l` on `Real.openPosOrthant ι`.

**Main declarations**

- `Real.IsSymmetricCocycleOn`, `Real.isSymmetricCocycleOn_def`, `Real.isSymmetricCocycleOn_iff`, `Real.isSymmetricCocycleOn_congr`, `Real.isSymmetricCocycleOn_cauchyDiff`: symmetric 2-cocycles on subsets of `ι → ℝ`, with congruence and coboundary lemmas.
- `Real.isSymmetricCocycleOn_zero`, `Real.isSymmetricCocycleOn_shannon`, `Real.not_isSymmetricCocycleOn_sub_openPosOrthant`, `Real.not_isSymmetricCocycleOn_add_sq_openPosOrthant`: positive and negative witnesses.
- `Real.exists_cauchyDiff_of_isSymmetricCocycleOn_openPosOrthant`: triviality of symmetric 2-cocycles on `Real.openPosOrthant ι`.
- `Real.exists_log_addMonoidHom_of_cauchyDiff_homog`: 1D Jessen–Karpf–Thorup representation theorem on `(0, ∞)`.
- `Real.exists_isLogarithmicOn_eq_of_isSymmetricCocycleOn_proj`, `Real.isSymmetricCocycleOn_proj_of_isLogarithmicOn`, `Real.isSymmetricCocycleOn_proj_iff`, `Real.exists_nontrivial_isSymmetricCocycleOn_proj_fin2`, `Real.exists_isSymmetricCocycleOn_not_proj_fin2`: vector Jessen–Karpf–Thorup characterization on `Real.openPosOrthant ι`, non-vacuity, and sharpness witnesses on `Fin 2`.

**Literature-linked results**

- *theorem, close match* — Jessen–Karpf–Thorup coboundary theorem expressing symmetric 2-cocycles as Cauchy differences, with applications to Shannon entropy. (15 declarations; Jessen, Karpf & Thorup 1968; Ebanks 2005)

**Sources**: [Aczel & Dhombres 1989](https://doi.org/10.1017/cbo9781139086578), *Functional Equations in Several Variables*; [Ebanks, Sahoo & Sander 1998](https://doi.org/10.1142/9789812817167), *Characterizations of Information Measures*; [Jessen, Karpf & Thorup 1968](https://doi.org/10.7146/math.scand.a-10889), *Some Functional Equations in Groups and Rings*; [Ebanks 2005](https://doi.org/10.1007/s00010-004-2739-5), *Generalized Cauchy difference functional equations*


### Kannappan–Kurepa Functional Equation and Real Additive Derivations

`PaperLib.Analysis.FunctionalEquation.KannappanKurepa` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FunctionalEquation/KannappanKurepa.lean) · 16 public theorems · 3 definitions · 970 lines

This module develops the theory of real additive derivations and proves the **Kannappan–Kurepa theorem** (1970) characterizing pairs of additive endomorphisms `f, g : ℝ →+ ℝ` satisfying $$f(x^n) = x^{n - m} g(x^m) \qquad (x \in \mathbb{R} \setminus \{0\})$$ for distinct nonzero integers `n, m ∈ ℤ \ {0}`, across all four sign regimes (`n, m > 0`, `n, m < 0`, `n = -m`, and `n.sign ≠ m.sign` with `n ≠ -m`).

**Main declarations**

- `Real.IsAdditiveDerivation`, `Real.isAdditiveDerivation_def`, `Real.isAdditiveDerivation_iff`, `Real.IsAdditiveDerivation.map_zero`, `Real.IsAdditiveDerivation.map_one`, `Real.IsAdditiveDerivation.map_ratCast`, `Real.IsAdditiveDerivation.map_zpow`, `Real.IsAdditiveDerivation.toDerivation`, `Real.IsAdditiveDerivation.toDerivation_apply`, `Real.isAdditiveDerivation_iff_exists_derivation`: predicate, algebraic properties, and equivalence with `Derivation ℚ ℝ ℝ`.
- `Derivation.map_zpow_real`: integer-power Leibniz rule `D (x ^ k) = k * x ^ (k - 1) * D x`.
- `Real.exists_derivation_ne_zero`: existence of a nonzero `ℚ`-derivation of `ℝ` sending `liouvilleNumber 2` to `1`.
- `Real.kannappan_kurepa`: the Kannappan–Kurepa classification theorem for all nonzero `n ≠ m`.
- `Real.derivation_of_pow_eq`, `Real.jurkat_kurepa_linear_of_inv`, `Real.maksa_inset_derivation_of_inv_neg`: corollaries for single-function power equations and reciprocal functional equations.
- `Real.exists_derivation_ne_zero_pow_eq`, `Real.exists_addMonoidHom_not_pow_two_eq`: positive nontrivial derivation witness and negative Hamel additive witness.

**Literature-linked results**

- *theorem, close match* — Equivalence of Jordan–Kurepa additive inversion identities on R with real additive derivations vanishing on rational scalars. (16 declarations; Kurepa 1960; Jurkat 1965)

**Sources**: [Kuczma 2009](https://doi.org/10.1007/978-3-7643-8749-5), *An Introduction to the Theory of Functional Equations and Inequalities*; [Aczel & Dhombres 1989](https://doi.org/10.1017/cbo9781139086578), *Functional Equations in Several Variables*; [Kurepa 1960](https://doi.org/10.4153/cjm-1960-005-7), *A Cosine Functional Equation in Hilbert Space*; [Jurkat 1965](https://doi.org/10.1090/s0002-9939-1965-0179496-8), *On Cauchy’s functional equation*


### Polynomial Classification for Linear-Form Functional Equations

`PaperLib.Analysis.FunctionalEquation.LinearFormPolynomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FunctionalEquation/LinearFormPolynomial.lean) · 19 public theorems · 1 definitions · 624 lines

This module develops bivariate shift-difference calculus and the polynomial classification theorem for continuous complex-valued solutions of linear-form functional equations on `ℝ`:

1. *Bivariate shift-difference calculus* (`GroupPolynomial`): The multi-step bivariate shift-difference operator `GroupPolynomial.diffPairList` along a list of increment pairs in `R × R`, its linearity and coordinate-annihilation rules (`GroupPolynomial.diffPairList_fst_eq_zero_of_mem`, `GroupPolynomial.diffPairList_snd_eq_zero_of_mem`), intertwining with linear forms (`GroupPolynomial.diffPairList_linearForm`), and the algebraic finite-difference theorem (`GroupPolynomial.fwdDiff_iter_succ_eq_zero_of_sum_linearForm_eq_add`) showing that any solution of $$\sum_{j=0}^{n-1} \psi_j(a_j u + b_j v) = A(u) + B(v)$$ over a field `F` with nonvanishing coefficients and pairwise linearly independent forms (`a_i b_j ≠ a_j b_i` for `i ≠ j`) satisfies `Δ_[h₀]^[n + 1] (ψ j) y = 0` for all `j, y, h₀`.
2. *Continuous real-to-complex polynomial classification* (`Real`): Classification of continuous generalized polynomials `f : ℝ → ℂ` of degree at most `n` as complex polynomials `P : Polynomial ℂ` of `natDegree ≤ n` (`Real.exists_polynomial_natDegree_le_of_isGeneralizedPolynomialOfDegLe`), the iterated forward-difference corollary (`Real.exists_polynomial_natDegree_le_of_continuous_fwdDiff_iter_eq_zero`), and the full polynomial classification for continuous solutions of `∑ j, ψ j (a j * u + b j * v) = A u + B v` (`Real.exists_polynomial_natDegree_le_of_sum_linearForm_eq_add`, `Real.exists_polynomial_natDegree_le_add_of_sum_linearForm_eq_add`).
3. *Positive and sharpness witnesses* (`Real`): Concrete non-degenerate quadratic witness (`Real.linearFormPolynomial_positive_witness`) and exponential sharpness witness (`Real.linearFormPolynomial_sharpness_witness`, `Real.linearFormPolynomial_sharpness_witness_of_det_eq`) showing necessity of pairwise non-proportionality `a_i b_j ≠ a_j b_i`.

**Main declarations**

- `GroupPolynomial.diffPairList`, `GroupPolynomial.diffPairList_nil`, `GroupPolynomial.diffPairList_cons`, `GroupPolynomial.diffPairList_zero`, `GroupPolynomial.diffPairList_add`, `GroupPolynomial.diffPairList_sub`, `GroupPolynomial.diffPairList_finset_sum`: bivariate shift-difference operator along a list of pairs and its algebraic linearity laws.
- `GroupPolynomial.diffPairList_fst_eq_zero_of_mem`, `GroupPolynomial.diffPairList_snd_eq_zero_of_mem`, `GroupPolynomial.diffPairList_linearForm`, `GroupPolynomial.fwdDiffList_eq_zero_of_zero_mem`, `GroupPolynomial.fwdDiff_iter_succ_eq_zero_of_sum_linearForm_eq_add`: univariate projection, linear-form intertwining, and `(n + 1)`-st forward-difference annihilation.
- `Real.exists_polynomial_natDegree_le_of_isGeneralizedPolynomialOfDegLe`, `Real.exists_polynomial_natDegree_le_of_continuous_fwdDiff_iter_eq_zero`, `Real.exists_polynomial_natDegree_le_of_sum_linearForm_eq_add`, `Real.exists_polynomial_natDegree_le_add_of_sum_linearForm_eq_add`: polynomial representation of continuous real-to-complex generalized polynomials and linear-form functional-equation solutions.
- `Real.not_exists_polynomial_eval_complex_exp`, `Real.linearFormPolynomial_positive_witness`, `Real.linearFormPolynomial_sharpness_witness`, `Real.linearFormPolynomial_sharpness_witness_of_det_eq`: domain-authentic positive and negative witnesses.

**Literature-linked results**

- *theorem, close match* — Degree annihilation and explicit finite-difference expansions for compositions with linear forms and multivariate polynomials. (19 declarations; Székelyhidi 1985; Ebanks 2005)

**Sources**: [Székelyhidi 1991](https://doi.org/10.1142/1406), *Convolution Type Functional Equations on Topological Abelian Groups*; [Kuczma 2009](https://doi.org/10.1007/978-3-7643-8749-5), *An Introduction to the Theory of Functional Equations and Inequalities*; [Székelyhidi 1985](https://doi.org/10.1007/bf01955017), *Regularity properties of polynomials on groups*; [Ebanks 2005](https://doi.org/10.1007/s00010-004-2739-5), *Generalized Cauchy difference functional equations*


### Multiadditive Functional Equations on `ℝ^p`

`PaperLib.Analysis.FunctionalEquation.Multiadditive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FunctionalEquation/Multiadditive.lean) · 31 public theorems · 0 definitions · 742 lines

This module develops multiadditive difference-operator identities and the automatic regularity and classification theory of `p`-additive functions `f : (Fin p → ℝ) → ℝ` and `f : EuclideanSpace ℝ (Fin p) → ℝ`:

1. *Multiadditive algebra and forward-difference identities* (`GroupPolynomial`): Closure of `GroupPolynomial.IsMultiadditive` under zero, addition, negation, subtraction, and scalar multiplication, coordinate-slicing via `Fin.cons`, and mixed forward-difference polarization and annihilation identities along `List.ofFn` and arbitrary `List V` (`GroupPolynomial.IsMultiadditive.fwdDiffList_ofFn_diag`, `GroupPolynomial.IsMultiadditive.fwdDiffList_ofFn_diag_eq_zero_of_lt`, `GroupPolynomial.IsMultiadditive.fwdDiffList_diag`, `GroupPolynomial.IsMultiadditive.fwdDiffList_diag_eq_zero_of_lt`).
2. *Continuous `p`-additive functions on `ℝ^p` and `EuclideanSpace ℝ (Fin p)`* (`Real`): Classification of continuous `p`-additive functions as scalar multiples of the coordinate product `x ↦ c * ∏ i : Fin p, x i` (`Real.isMultiadditive_eq_mul_prod_of_continuous`, `Real.exists_eq_mul_prod_of_isMultiadditive_of_continuous`) together with the Euclidean `L²` transfer via `WithLp.equiv 2 (Fin p → ℝ)`.
3. *Positive-measure one-sided boundedness implies continuity* (`Real`): Multidimensional Ostrowski theorem: any `p`-additive map on `ℝ^p` (or `EuclideanSpace ℝ (Fin p)`) bounded above or below on a Lebesgue null-measurable set of strictly positive measure is continuous and therefore equals `x ↦ f (fun _ ↦ 1) * ∏ i : Fin p, x i` (`Real.continuous_of_isMultiadditive_of_bddAbove_nullMeasurableSet_volume_pos`, `Real.continuous_of_isMultiadditive_of_bddBelow_nullMeasurableSet_volume_pos`, `Real.isMultiadditive_eq_mul_prod_of_bddAbove_nullMeasurableSet_volume_pos`, `Real.isMultiadditive_eq_mul_prod_of_bddBelow_nullMeasurableSet_volume_pos`, `Real.isMultiadditive_eq_mul_prod_of_bddAbove_or_bddBelow`).
4. *Examples and counterexamples* (`Real`): The continuous `2`-additive map `x ↦ 3 * x 0 * x 1` and the discontinuous `2`-additive map `x ↦ φ (x 0) * φ (x 1)` built from a dense-graph Hamel additive endomorphism, proving that it is `2`-additive, discontinuous, and unbounded above on every positive-measure null-measurable set.

**Main declarations**

- `GroupPolynomial.IsMultiadditive.zero`, `GroupPolynomial.IsMultiadditive.add`, `GroupPolynomial.IsMultiadditive.neg`, `GroupPolynomial.IsMultiadditive.sub`, `GroupPolynomial.IsMultiadditive.smul`: algebraic closure of `GroupPolynomial.IsMultiadditive`.
- `GroupPolynomial.IsMultiadditive.fwdDiffList_ofFn_diag`, `GroupPolynomial.IsMultiadditive.fwdDiffList_ofFn_diag_eq_zero_of_lt`, `GroupPolynomial.IsMultiadditive.fwdDiffList_diag`, `GroupPolynomial.IsMultiadditive.fwdDiffList_diag_eq_zero_of_lt`: mixed forward-difference identities on diagonals of multiadditive maps.
- `Real.isMultiadditive_eq_mul_prod_of_continuous`, `Real.exists_eq_mul_prod_of_isMultiadditive_of_continuous`, `Real.isMultiadditive_eq_mul_prod_of_continuous_euclideanSpace`, `Real.exists_eq_mul_prod_of_continuous_euclideanSpace`: classification of continuous `p`-additive functions on `ℝ^p` and `EuclideanSpace ℝ (Fin p)`.
- `Real.continuous_of_isMultiadditive_of_bddAbove_nullMeasurableSet_volume_pos`, `Real.continuous_of_isMultiadditive_of_bddBelow_nullMeasurableSet_volume_pos`, `Real.isMultiadditive_eq_mul_prod_of_bddAbove_nullMeasurableSet_volume_pos`, `Real.isMultiadditive_eq_mul_prod_of_bddBelow_nullMeasurableSet_volume_pos`, `Real.isMultiadditive_eq_mul_prod_of_bddAbove_or_bddBelow`, `Real.continuous_of_isMultiadditive_bddAbove_euclideanSpace`, `Real.continuous_of_isMultiadditive_bddBelow_euclideanSpace`, `Real.isMultiadditive_eq_mul_prod_bddAbove_euclideanSpace`, `Real.isMultiadditive_eq_mul_prod_bddBelow_euclideanSpace`, `Real.isMultiadditive_eq_mul_prod_bddAbove_or_bddBelow_euclideanSpace`: positive-measure one-sided boundedness implies continuity and product form.
- `Real.isMultiadditive_and_continuous_three_mul_finTwo`, `Real.exists_isMultiadditive_not_continuous_unbounded_finTwo`: continuous and discontinuous unbounded `2`-additive examples.

**Literature-linked results**

- *theorem, close match* — Algebraic operations on multiadditive maps, Fin-cons induction, and Haar-measurability/regularity properties of multiadditive functions. (31 declarations; Székelyhidi 1985; Jurkat 1965)

**Sources**: [Kuczma 2009](https://doi.org/10.1007/978-3-7643-8749-5), *An Introduction to the Theory of Functional Equations and Inequalities*; [Székelyhidi 1991](https://doi.org/10.1142/1406), *Convolution Type Functional Equations on Topological Abelian Groups*; [Székelyhidi 1985](https://doi.org/10.1007/bf01955017), *Regularity properties of polynomials on groups*; [Jurkat 1965](https://doi.org/10.1090/s0002-9939-1965-0179496-8), *On Cauchy’s functional equation*


### Multiplicative Cauchy Functional Equation on the Positive Real Axis

`PaperLib.Analysis.FunctionalEquation.MultiplicativeCauchy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FunctionalEquation/MultiplicativeCauchy.lean) · 18 public theorems · 1 definitions · 251 lines

Theory of the real-valued **multiplicative Cauchy functional equation** on `(0, ∞)`, $$\psi(s t) = \psi(s)\,\psi(t) \qquad (s, t > 0),$$ covering its algebraic rigidity (`ψ 1 = 0 ∨ ψ 1 = 1`, automatic strict positivity on `(0, ∞)` without continuity whenever `ψ 1 = 1`, and integer-power equivariance), the complete classification of continuous solutions on `(0, ∞)` via logarithmic pull-back to `Complex.IsExponentialCauchy.exists_eq_exp_of_continuous`, and the nonnegativity of the exponent for continuous normalized solutions bounded by `1` on `(0, 1]`.

**Main declarations**

- `Real.IsMultiplicativeCauchy`, `Real.isMultiplicativeCauchy_def`, `Real.isMultiplicativeCauchy_iff`, `Real.isMultiplicativeCauchy_congr`: predicate and characterization for the multiplicative Cauchy functional equation on `(0, ∞)`.
- `Real.IsMultiplicativeCauchy.apply_one_eq_zero_or_one`, `Real.IsMultiplicativeCauchy.eq_zero_of_apply_one_eq_zero`, `Real.IsMultiplicativeCauchy.ne_zero_of_apply_one_eq_one`, `Real.IsMultiplicativeCauchy.pos_of_apply_one_eq_one`, `Real.IsMultiplicativeCauchy.apply_inv_eq_inv`, `Real.IsMultiplicativeCauchy.apply_pow`, `Real.IsMultiplicativeCauchy.apply_zpow`: elementary algebraic rigidity, strict positivity, reciprocal law, and power laws on `(0, ∞)`.
- `Real.isMultiplicativeCauchy_const_zero`, `Real.isMultiplicativeCauchy_const_one`, `Real.isMultiplicativeCauchy_rpow`, `Real.not_isMultiplicativeCauchy_add_one`: positive and negative witnesses.
- `Real.IsMultiplicativeCauchy.exists_eq_rpow_of_continuousOn`, `Real.IsMultiplicativeCauchy.eq_zero_or_exists_eq_rpow_of_continuousOn`, `Real.IsMultiplicativeCauchy.exists_nonneg_eq_rpow_of_continuousOn_of_le_one`, `Real.exists_isMultiplicativeCauchy_continuousOn_not_bounded_Ioc`: continuous classification on `(0, ∞)`, nonnegativity of the exponent under boundedness on `(0, 1]`, and the sharpness witness `t ↦ t⁻¹`.

**Literature-linked results**

- *theorem, close match* — Dichotomy f(1) in (0, 1), positivity/power-law solutions on R_+, and regularity criteria for multiplicative functions. (18 declarations; Kominek & Sikorska 2015; Aczél & Erdős 2022)

**Sources**: [Kuczma 2009](https://doi.org/10.1007/978-3-7643-8749-5), *An Introduction to the Theory of Functional Equations and Inequalities*; [Kannappan 2009](https://doi.org/10.1007/978-0-387-89492-8), *Functional Equations and Inequalities with Applications*; [Kominek & Sikorska 2015](https://doi.org/10.1007/s00010-015-0362-2), *Alienation of the logarithmic and exponential functional equations*; [Aczél & Erdős 2022](https://doi.org/10.5486/pmd.1965.12.1-4.25), *The non-existence of a Hamel-basis and the general solution of Cauchy's functional equation for nonnegative numbers*


### Discrete Cauchy--Pexider Equations and Multiplicative Factorization

`PaperLib.Analysis.FunctionalEquation.Pexider` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FunctionalEquation/Pexider.lean) · 17 public theorems · 0 definitions · 550 lines

Discrete theory of the Cauchy--Pexider functional equations on `ℕ` and multiplicative rectangle factorization on `ℕ × ℕ`:

1. **Discrete Cauchy--Pexider equations on `ℕ`**: a single discrete Pexider relation `n₁ (θ + s) - n₃ θ = f s` on an additive commutative group forces `n₁`, `n₃`, and `f` to be affine arithmetic progressions with common step `n₁ 1 - n₁ 0` (`Function.cauchyPexider_single`, `Function.cauchyPexider_single_commRing`, `Function.cauchyPexider_single_real`), and a coupled pair `n₁ (θ + s) - n₃ θ = f s` and `n₄ (σ + s) - n₂ σ = f s` over a commutative ring forces a common slope `q` together with the boundary balance `n₁ 0 + n₂ 0 = n₃ 0 + n₄ 0` (`Function.cauchyPexider_affine_system`, `Function.cauchyPexider_affine_system_iff`).
2. **Additive separation and multiplicative rectangle factorization on `ℕ × ℕ`**: a bivariate function `H : ℕ → ℕ → G` separates additively as `a θ + b σ` with `a 0 = 0` if and only if it satisfies the discrete mixed-difference / rectangle identity `H θ σ + H (θ + 1) (σ + 1) = H (θ + 1) σ + H θ (σ + 1)` (`Function.add_separation_iff`). For nowhere-vanishing `h : ℕ → ℕ → K` over a field `K`, a normalized product factorization `h θ σ = A θ * B σ` with `A 0 = 1` exists (and is unique) if and only if the multiplicative cross-ratio identity `h θ σ * h (θ + 1) (σ + 1) = h (θ + 1) σ * h θ (σ + 1)` holds everywhere (`Function.prod_factorization_iff`, `Function.prod_factorization_unique`), with strictly positive versions over strictly ordered fields and `ℝ` (`Function.prod_factorization_pos_iff`, `Function.exists_pos_prod_factorization_iff`).
3. **Positive and negative benchmark witnesses**: explicit affine and product witnesses together with quadratic, boundary-mismatch, and additive counterexamples demonstrating sharpness (`Function.cauchyPexider_affine_witness`, `Function.not_cauchyPexider_single_sq`, `Function.not_cauchyPexider_affine_system_mismatch`, `Function.prod_factorization_pos_witness`, `Function.not_crossRatio_add_witness`, `Function.not_exists_prod_factorization_add_witness`).

**Main declarations**

- `Function.cauchyPexider_single`, `Function.cauchyPexider_single_iff`, `Function.cauchyPexider_single_commRing`, `Function.cauchyPexider_single_real`, `Function.cauchyPexider_affine_system`, `Function.cauchyPexider_affine_system_iff`: affine rigidity for single and coupled discrete Cauchy--Pexider functional equations on `ℕ`.
- `Function.add_separation_iff`, `Function.prod_factorization_iff`, `Function.prod_factorization_unique`, `Function.prod_factorization_pos_iff`, `Function.exists_pos_prod_factorization_iff`: discrete rectangle separation and multiplicative factorization criteria on `ℕ × ℕ`.
- `Function.cauchyPexider_affine_witness`, `Function.not_cauchyPexider_single_sq`, `Function.not_cauchyPexider_affine_system_mismatch`, `Function.prod_factorization_pos_witness`, `Function.not_crossRatio_add_witness`, `Function.not_exists_prod_factorization_add_witness`: positive and negative benchmark witnesses.

**Literature-linked results**

- *theorem, close match* — Single-equation and affine-system Pexider decompositions factoring solutions into homomorphisms plus translation or scaling constants. (17 declarations; Deeba & Koh 1990; Kim 2008; Brzdęk & Sikorska 2009)

**Sources**: [Aczel & Dhombres 1989](https://doi.org/10.1017/cbo9781139086578), *Functional Equations in Several Variables*; [Kannappan 2009](https://doi.org/10.1007/978-0-387-89492-8), *Functional Equations and Inequalities with Applications*; [Deeba & Koh 1990](https://doi.org/10.4153/cjm-1990-017-6), *The Pexider Functional Equations in Distributions*; [Kim 2008](https://doi.org/10.1016/j.amc.2008.04.011), *On the stability of the pexiderized trigonometric functional equation*; [Brzdęk & Sikorska 2009](https://doi.org/10.1016/j.na.2009.11.036), *A conditional exponential functional equation and its stability*


### Fréchet–Djoković–Ger Polynomial Functional Equations on Rational Vector Spaces and Intervals

`PaperLib.Analysis.FunctionalEquation.PolynomialMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FunctionalEquation/PolynomialMap.lean) · 9 public theorems · 0 definitions · 1,194 lines

Algebraic and real-analytic theory of **polynomial functional equations** (`Δ_h^n f = 0`) and their representation as finite sums of diagonals of symmetric multi-additive maps (`MultilinearMap.IsSymmetric` from `PaperLib.Algebra.Group.SymmetricMultilinear`):

1. **Polynomial-sum annihilation**: annihilation of generalized polynomial sums `A₀ + ∑ k ∈ Finset.Ico 1 n, A k (fun _ ↦ y)` by mixed forward differences of length `≥ n` (`MultilinearMap.fwdDiffList_polySum_eq_zero`) and constant-step `n`-th forward differences (`MultilinearMap.fwdDiff_iter_polySum_eq_zero`).
2. **Global Fréchet–Djoković–Mazur–Orlicz characterization on `ℚ`-vector spaces**: equivalence between vanishing constant-step `n`-th differences `(fwdDiff h)^[n] f x = 0`, vanishing mixed `n`-increment differences `TauCeti.fwdDiffList (List.ofFn h) f x = 0`, and representation as `A₀ + ∑ k ∈ Finset.Ico 1 n, A k (fun _ ↦ x)` with symmetric `ℤ`-multilinear `A k`, together with translation invariance (`MultilinearMap.exists_isSymm_polySum_shift`).
3. **Interval Fréchet–Djoković–Ger characterization on convex subsets `I ⊆ ℝ`**: extension of vanishing forward differences on an arbitrary convex set `I : Set ℝ` (open, half-open, closed, or degenerate) to a global representation on `I` as `A₀ + ∑ k ∈ Finset.Ico 1 n, A k (fun _ ↦ x)` with symmetric `ℤ`-multilinear `A k : (Fin k → ℝ) →ₘₗ[ℤ] ℝ`, and equivalence with mixed positive-increment differences on `I`.
4. **Non-vacuity and sharpness witnesses**: discontinuous `n`-polynomial functions on every nontrivial convex subset `I ⊆ ℝ` for `2 ≤ n`, and an everywhere nonnegative (bounded-below) discontinuous solution of `(fwdDiff h)^[3] f x = 0` on `ℝ`.

**Main declarations**

- `MultilinearMap.fwdDiffList_polySum_eq_zero`, `MultilinearMap.fwdDiff_iter_polySum_eq_zero`: annihilation of finite polynomial sums by mixed and constant-step forward differences.
- `MultilinearMap.forall_fwdDiff_iter_eq_zero_iff_fwdDiffList`, `MultilinearMap.forall_fwdDiff_iter_eq_zero_iff_exists_isSymm_polySum`, `MultilinearMap.exists_isSymm_polySum_shift`: global Fréchet–Djoković–Mazur–Orlicz characterization and shift closure on `ℚ`-vector spaces.
- `Real.fwdDiff_iter_eq_zero_on_convex_iff`, `Real.fwdDiffList_eq_zero_on_convex_iff`: Fréchet–Djoković–Ger representation on arbitrary convex subsets of `ℝ`.
- `Real.exists_fwdDiff_iter_eq_zero_on_convex_not_continuousOn`, `Real.exists_fwdDiff_iter_three_eq_zero_nonneg_not_continuous`: discontinuous polynomial-equation and nonnegative cubic-difference-free witnesses on `ℝ`.

**Literature-linked results**

- *theorem, close match* — Equivalence between vanishing iterated forward differences and symmetric multiadditive polynomial-sum representations on convex sets. (9 declarations; Székelyhidi 1985; Lee, Im & Hwang 2005)

**Sources**: [Székelyhidi 1991](https://doi.org/10.1142/1406), *Convolution Type Functional Equations on Topological Abelian Groups*; [Kuczma 2009](https://doi.org/10.1007/978-3-7643-8749-5), *An Introduction to the Theory of Functional Equations and Inequalities*; [Székelyhidi 1985](https://doi.org/10.1007/bf01955017), *Regularity properties of polynomials on groups*; [Lee, Im & Hwang 2005](https://doi.org/10.1016/j.jmaa.2004.12.062), *Quartic functional equations*


### Quadratic Functional Equations and Three-Variable Forms

`PaperLib.Analysis.FunctionalEquation.Quadratic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FunctionalEquation/Quadratic.lean) · 70 public theorems · 3 definitions · 687 lines

Foundational algebraic theory of Cauchy's **quadratic functional equation** (also known as the Jordan–von Neumann parallelogram equation) $$f(x + y) + f(x - y) = 2 f(x) + 2 f(y) \qquad (x, y \in X)$$ and the **three-variable quadratic functional equation** $$f(x + y - z) + f(x + z - y) + f(y + z - x) = f(x - y) + f(x - z) + f(z - y) + f(x) + f(y) + f(z)$$ on additive commutative groups `X` and `Y`, proved under standard Lean axioms.

**Main declarations**

- `FunctionalEquation.IsQuadraticMap`, `FunctionalEquation.isQuadraticMap_def`, `FunctionalEquation.isQuadraticMap_iff`, `FunctionalEquation.isQuadraticMap_congr`, `FunctionalEquation.IsQuadraticMap.congr`: definition and extensionality API for the quadratic functional equation.
- `FunctionalEquation.IsQuadraticMap.two_smul_map_zero`, `FunctionalEquation.IsQuadraticMap.map_zero`, `FunctionalEquation.IsQuadraticMap.map_neg`, `FunctionalEquation.IsQuadraticMap.map_sub`, `FunctionalEquation.IsQuadraticMap.map_nsmul`, `FunctionalEquation.IsQuadraticMap.map_zsmul`, `FunctionalEquation.IsQuadraticMap.map_two_pow_smul`, `FunctionalEquation.IsQuadraticMap.map_two_pow_smul_of_module`, `FunctionalEquation.IsQuadraticMap.map_cast_two_pow_smul`, `FunctionalEquation.IsQuadraticMap.map_inv_two_pow_smul`: elementary algebraic identities and scaling laws for quadratic maps.
- `FunctionalEquation.IsThreeVarQuadratic`, `FunctionalEquation.isThreeVarQuadratic_def`, `FunctionalEquation.isThreeVarQuadratic_iff`, `FunctionalEquation.threeVarQuadraticResidual`, `FunctionalEquation.threeVarQuadraticResidual_def`, `FunctionalEquation.threeVarQuadraticResidual_apply`, `FunctionalEquation.isThreeVarQuadratic_iff_residual_eq_zero`: three-variable quadratic functional equation, residual operator, specializations, and even/odd part formulas.
- `FunctionalEquation.isThreeVarQuadratic_iff_isQuadraticMap`, `FunctionalEquation.isThreeVarQuadratic_iff_isQuadraticMap_of_module`, `FunctionalEquation.IsQuadraticMap.exists_symmetric_biadditive`, `FunctionalEquation.IsQuadraticMap.exists_symmetric_biadditive_of_module`, `FunctionalEquation.IsThreeVarQuadratic.exists_symmetric_biadditive`, `FunctionalEquation.IsThreeVarQuadratic.exists_symmetric_biadditive_of_module`, `FunctionalEquation.isQuadraticMap_of_symmetric_biadditive`, `FunctionalEquation.isThreeVarQuadratic_of_symmetric_biadditive`: equivalence of the two forms and representation by symmetric biadditive maps.
- `FunctionalEquation.isQuadraticMap_sq_real`, `FunctionalEquation.isThreeVarQuadratic_sq_real`, `FunctionalEquation.isQuadraticMap_normSq_complex`, `FunctionalEquation.isThreeVarQuadratic_normSq_complex`, `FunctionalEquation.not_isQuadraticMap_id_real`, `FunctionalEquation.not_isThreeVarQuadratic_id_real`: positive and negative witnesses on `ℝ` and `ℂ`.

**Literature-linked results**

- *theorem, close match* — Evenness, n-scaling by quadratic factor n-squared, polarization to biadditive maps, three-variable identities, and quadratic stability. (70 declarations; Jung 1998; Park, Cho & Han 2007; Cholewa 1984)

**Sources**: [Kannappan 2009](https://doi.org/10.1007/978-0-387-89492-8), *Functional Equations and Inequalities with Applications*; [Jung 2011](https://doi.org/10.1007/978-1-4419-9637-4), *Hyers-Ulam-Rassias Stability of Functional Equations in Nonlinear Analysis*; [Jung 1998](https://doi.org/10.1006/jmaa.1998.5916), *On the Hyers–Ulam Stability of the Functional Equations That Have the Quadratic Property*; [Park, Cho & Han 2007](https://doi.org/10.1155/2007/41820), *Functional Inequalities Associated with Jordan‐von Neumann‐Type Additive Functional Equations*; [Cholewa 1984](https://doi.org/10.1007/bf02192660), *Remarks on the stability of functional equations*


### Pythagorean and Quadratic Cauchy Functional Equations

`PaperLib.Analysis.FunctionalEquation.QuadraticCauchy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FunctionalEquation/QuadraticCauchy.lean) · 18 public theorems · 3 definitions · 438 lines

Theory of Cauchy's additive functional equation on `[0, ∞)` and the associated Pythagorean / quadratic Cauchy functional equations on `ℝ` and `NNReal`:

1. Non-negative additive maps on `[0, ∞)` and `NNReal` are linear (`Real.eq_mul_one_of_nonneg_add_on_nonneg`, `Real.exists_nonneg_mul_eq_of_add_on_nonneg`, `NNReal.exists_mul_eq_of_add`).
2. Non-negative solutions of `g √(r₁ ^ 2 + r₂ ^ 2) = g r₁ + g r₂` on `[0, ∞)` are quadratic (`Real.eq_mul_sq_of_pythagorean_add`, `Real.exists_nonneg_mul_sq_of_pythagorean_add`).
3. Continuity on `[0, ∞)` together with dense Pythagorean splits `g s = g t + g √(s ^ 2 - t ^ 2)` on `A ⊆ [0, s]` forces `g r = c * r ^ 2` (`Real.eq_mul_sq_of_dense_pythagorean_add`, `Real.exists_nonneg_mul_sq_of_dense_pythagorean_add`, `NNReal.exists_mul_sq_of_dense_pythagorean_add`).
4. `Real.equalSplitOscillation ε` is continuous and satisfies `g s = 2 * g (s / √2)` on `[0, ∞)` without being quadratic for `ε > 0`.

**Main declarations**

- `Real.eq_mul_one_of_nonneg_add_on_nonneg`, `Real.exists_nonneg_mul_eq_of_add_on_nonneg`, `NNReal.exists_mul_eq_of_add`: linearity of non-negative additive maps on `[0, ∞)` and `NNReal`.
- `Real.eq_mul_sq_of_pythagorean_add`, `Real.exists_nonneg_mul_sq_of_pythagorean_add`: quadratic rigidity for non-negative solutions of the Pythagorean functional equation.
- `Real.eq_mul_sq_of_dense_pythagorean_add`, `Real.exists_nonneg_mul_sq_of_dense_pythagorean_add`, `NNReal.exists_mul_sq_of_dense_pythagorean_add`: dense-split Pythagorean rigidity under continuity.
- `Real.equalSplitOscillation`, `Real.equalSplitOscillation_def`, `Real.equalSplitOscillation_nonpos`, `Real.equalSplitOscillation_pos_arg`, `Real.equalSplitOscillation_zero`, `Real.equalSplitOscillation_one`, `Real.equalSplitOscillation_nonneg`, `Real.equalSplitOscillation_pos`, `Real.continuous_equalSplitOscillation`, `Real.equalSplitOscillation_self_eq_two_mul`, `Real.not_exists_mul_sq_equalSplitOscillation`: continuous log-periodic equal-split witness.

**Literature-linked results**

- *theorem, close match* — Nonnegative and Pythagorean-restricted Cauchy characterizations yielding quadratic scalar multiples f(x) = c x*x. (18 declarations; Aczél & Erdős 2022; Rätz & Szabó 1989)

**Sources**: [Kuczma 2009](https://doi.org/10.1007/978-3-7643-8749-5), *An Introduction to the Theory of Functional Equations and Inequalities*; [Kannappan 2009](https://doi.org/10.1007/978-0-387-89492-8), *Functional Equations and Inequalities with Applications*; [Aczél & Erdős 2022](https://doi.org/10.5486/pmd.1965.12.1-4.25), *The non-existence of a Hamel-basis and the general solution of Cauchy's functional equation for nonnegative numbers*; [Rätz & Szabó 1989](https://doi.org/10.1007/bf01839496), *On orthogonally additive mappings, IV*


### Quadratic Functional Equation

`PaperLib.Analysis.FunctionalEquation.QuadraticFunctional` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FunctionalEquation/QuadraticFunctional.lean) · 19 public theorems · 1 definitions · 265 lines

Foundational algebraic and normed-space theory of the **quadratic functional equation** (Euler–Lagrange / parallelogram identity; Skof 1983, Cholewa 1984) $$f(x + y) + f(x - y) = 2 f(x) + 2 f(y)$$ for mappings $f \colon G \to H$ between additive commutative groups.

**Main declarations**

- `IsQuadraticFunctional`, `isQuadraticFunctional_def`, `isQuadraticFunctional_iff`: predicate characterizing solutions of $f(x + y) + f(x - y) = 2 f(x) + 2 f(y)$.
- `IsQuadraticFunctional.map_zero`, `IsQuadraticFunctional.even`, `IsQuadraticFunctional.map_two_nsmul`, `IsQuadraticFunctional.map_nsmul`, `IsQuadraticFunctional.map_zsmul`, `IsQuadraticFunctional.map_rat_smul`, `IsQuadraticFunctional.map_div_two`, `IsQuadraticFunctional.map_div_three`: algebraic and rational-homogeneity identities for quadratic mappings.
- `IsQuadraticFunctional.zero`, `IsQuadraticFunctional.add`, `IsQuadraticFunctional.neg`, `IsQuadraticFunctional.sub`, `IsQuadraticFunctional.smul`: closure of quadratic mappings under pointwise operations.
- `isQuadraticFunctional_norm_sq`, `isQuadraticFunctional_complex_normSq_ofReal`, `not_isQuadraticFunctional_id_real`: positive Hilbert-space and complex norm-squared witnesses and a negative real identity witness.

**Literature-linked results**

- *theorem, close match* — Jordan–von Neumann theorem constructing a continuous inner product from any norm satisfying the parallelogram identity. (19 declarations; Jordan & Neumann 1935; Park, Cho & Han 2007)

**Sources**: [Kannappan 2009](https://doi.org/10.1007/978-0-387-89492-8), *Functional Equations and Inequalities with Applications*; [Czerwik 2002](https://doi.org/10.1142/9789812778116), *Functional Equations and Inequalities in Several Variables*; [Jordan & Neumann 1935](https://doi.org/10.2307/1968653), *On Inner Products in Linear, Metric Spaces*; [Jung 1998](https://doi.org/10.1006/jmaa.1998.5916), *On the Hyers–Ulam Stability of the Functional Equations That Have the Quadratic Property*; [Park, Cho & Han 2007](https://doi.org/10.1155/2007/41820), *Functional Inequalities Associated with Jordan‐von Neumann‐Type Additive Functional Equations*


### Sine and Cosine Addition Laws on General Semigroups

`PaperLib.Analysis.FunctionalEquation.SemigroupAddition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FunctionalEquation/SemigroupAddition.lean) · 34 public theorems · 3 definitions · 1,089 lines

Complete algebraic and topological classification of Ebanks' sine and cosine addition laws on an arbitrary semigroup `S`, built on the multiplicative character and ideal-layer framework of `PaperLib.Analysis.FunctionalEquation.SemigroupCharacter`.

**Main declarations**

- `Semigroup.exists_idealLayerExt_of_mul_eq_add_mul`: reconstruction of every solution of the character-sine equation `f (x * y) = f x * χ y + f y * χ x` as a piecewise ideal-layer extension `χ.idealLayerExt A ρ`.
- `Semigroup.IsSineAddition`, `Semigroup.isSineAddition_def`, `Semigroup.isSineAddition_iff`, `Semigroup.isSineAddition_iff_cases`, `Semigroup.IsSineAddition.isAbelian`, `Semigroup.IsSineAddition.continuous_right`, `Semigroup.continuous_char_of_eq_const_mul`, `Semigroup.continuous_chars_of_eq_sub`, `Semigroup.IsSineAddition.continuous_idealLayerExt`: definition, five-family classification, abelianness, disjointness helpers, and automatic continuity for the sine addition law `f (x * y) = f x * g y + f y * g x`.
- `Semigroup.IsCosineAddition`, `Semigroup.isCosineAddition_def`, `Semigroup.isCosineAddition_iff`, `Semigroup.IsCosinePlusAddition`, `Semigroup.isCosinePlusAddition_def`, `Semigroup.isCosinePlusAddition_iff`, `Semigroup.isCosinePlusAddition_iff_isCosineAddition_mul_I`, `Semigroup.isCosineAddition_iff_cases`, `Semigroup.isCosinePlusAddition_iff_cases`, `Semigroup.IsCosineAddition.isAbelian`, `Semigroup.IsCosinePlusAddition.isAbelian`, `Semigroup.IsCosineAddition.continuous_right`, `Semigroup.IsCosinePlusAddition.continuous_right`, `Semigroup.continuous_chars_of_eq_div`, `Semigroup.IsCosineAddition.continuous_idealLayerExt`, `Semigroup.IsCosinePlusAddition.continuous_idealLayerExt`: definitions, `i`-substitution equivalence, five-family classifications, abelianness, disjointness helpers, and automatic continuity for the cosine addition laws `g (x * y) = g x * g y ∓ l x * l y`.

**Literature-linked results**

- *theorem, close match* — General solution formulas for sine and cosine addition laws on non-abelian semigroups via multiplicative characters and additive maps. (34 declarations; Ebanks 2021; Chung, Kannappan & Ng 1985; Perkins & Sahoo 2014)

**Sources**: [Stetkær 2013](https://doi.org/10.1142/8830), *Functional Equations on Groups*; [Székelyhidi 1991](https://doi.org/10.1142/1406), *Convolution Type Functional Equations on Topological Abelian Groups*; [Ebanks 2021](https://doi.org/10.1007/s00025-021-01548-6), *Around the Sine Addition Law and d’Alembert’s Equation on Semigroups*; [Chung, Kannappan & Ng 1985](https://doi.org/10.1016/0024-3795(85)90137-5), *A generalization of the cosine-sine functional equation on groups*; [Perkins & Sahoo 2014](https://doi.org/10.1007/s00010-014-0309-z), *On two functional equations with involution on groups related to sine and cosine functions*


### Semigroup Characters, Central and Abelian Functions, and Ideal Layers

`PaperLib.Analysis.FunctionalEquation.SemigroupCharacter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FunctionalEquation/SemigroupCharacter.lean) · 110 public theorems · 17 definitions · 1,127 lines

Algebraic and topological theory of multiplicative characters, central and abelian functions, additive maps, and ideal-layer piecewise extensions on a semigroup `S`.

**Main declarations**

- `Semigroup.sqSet`, `Semigroup.IsCentral`, `Semigroup.IsAbelian`, `Semigroup.IsAdditive`, `MulHom.isCentral`, `MulHom.isAbelian`: square set, central, abelian, and additive predicates.
- `MulHom.linearIndependent_of_ne_zero`, `MulHom.eq_comp_of_add_comp_eq_add_comp`, `MulHom.continuous_of_continuous_sum`: linear independence and automatic continuity of semigroup characters.
- `MulHom.nullIdeal`, `MulHom.nonNullSubsemigroup`, `MulHom.primeLayer`, `MulHom.nonNullEquiv`, `MulHom.primeLayerEquiv`: ideal layers and automorphism invariance.
- `MulHom.IsPrimeLayerMultiplier`, `MulHom.IsNonPrimeAnnihilated`, `MulHom.idealLayerExt`, `MulHom.idealLayerExt_mul_eq_iff`, `MulHom.isAbelian_idealLayerExt`, `MulHom.continuous_of_continuous_idealLayerExt`: piecewise ideal-layer extension theory.
- `Semigroup.TruncAddThree`, `Semigroup.TruncAddThree.indicatorChar`: concrete 3-element commutative semigroup witness with nonempty prime layer and zero non-null additive maps.

**Literature-linked results**

- *theorem, close match* — Structural lemmas for multiplicative characters, null-ideal factorization, and extension of additive maps on semigroup ideal layers. (110 declarations; Stetkær 1997; Stetkær 2015; Ebanks 2021)

**Sources**: [Stetkær 2013](https://doi.org/10.1142/8830), *Functional Equations on Groups*; [Kannappan 2009](https://doi.org/10.1007/978-0-387-89492-8), *Functional Equations and Inequalities with Applications*; [Stetkær 1997](https://doi.org/10.1007/bf02755452), *Functional equations on abelian groups with involution*; [Stetkær 2015](https://doi.org/10.1007/s00233-015-9756-7), *Kannappan’s functional equation on semigroups with involution*; [Ebanks 2021](https://doi.org/10.1007/s00025-021-01548-6), *Around the Sine Addition Law and d’Alembert’s Equation on Semigroups*


### Semigroup Multiplicative Characters, Involution Parity, and $\chi$-Additivity

`PaperLib.Analysis.FunctionalEquation.SemigroupCharacterExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FunctionalEquation/SemigroupCharacterExt.lean) · 68 public theorems · 8 definitions · 1,082 lines

Foundational theory of multiplicative, additive, central, involution-even, involution-odd, and $\chi$-additive functions on semigroups, together with Dedekind's linear independence of nonzero semigroup characters (Stetkær 2013, Theorem 3.18(b)), agreement on $S^2$, Stetkær Corollary 3.19, Stetkær Exercise 1.1(b), and the vanishing of $\chi$-additive linear combinations of multiplicative functions.

**Main declarations**

- `Function.IsSemigroupMultiplicative`, `Function.isSemigroupMultiplicative_def`, `Function.isSemigroupMultiplicative_iff`, `Function.isSemigroupMultiplicative_congr`: multiplicative functions on a magma/semigroup.
- `Function.IsSemigroupAdditive`, `Function.isSemigroupAdditive_def`, `Function.isSemigroupAdditive_iff`, `Function.isSemigroupAdditive_congr`: additive functions on a magma/semigroup.
- `Function.IsCentralMap`, `Function.isCentralMap_def`, `Function.isCentralMap_iff`: central functions satisfying `f (x * y) = f (y * x)`.
- `Function.IsInvolutionEven`, `Function.IsInvolutionOdd`, `Function.involutionEvenPart`, `Function.involutionOddPart`: even/odd predicates and projections with respect to an involution `σ`.
- `Function.IsChiAdditive`, `Function.isChiAdditive_def`, `Function.isChiAdditive_iff`, `Function.IsChiAdditive.eq_zero_of_eq_sum_isSemigroupMultiplicative`: $\chi$-additive functions solving the special sine addition law $\varphi(xy) = \varphi(x)\chi(y) + \chi(x)\varphi(y)$ and vanishing of character combinations.
- `Function.linearIndependent_isSemigroupMultiplicative`, `Function.eq_of_isSemigroupMultiplicative_eq_on_mul`, `Function.add_eq_add_of_isSemigroupMultiplicative`, `Function.eq_zero_of_mul_add_mul_symm_eq_zero`: Dedekind's character independence on semigroups, uniqueness from $S^2$, and bilateral annihilation.
- `Function.isSemigroupMultiplicative_unit_witness`, `Function.not_linearIndependent_isSemigroupMultiplicative_with_zero`: positive and hypothesis-sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Artin–Dedekind linear independence of semigroup characters and algebraic properties of involution-parity decompositions. (68 declarations; Stetkær 1997; Stetkær 2015; Ebanks & Stetkær 2014)

**Sources**: [Stetkær 2013](https://doi.org/10.1142/8830), *Functional Equations on Groups*; [Székelyhidi 1991](https://doi.org/10.1142/1406), *Convolution Type Functional Equations on Topological Abelian Groups*; [Stetkær 1997](https://doi.org/10.1007/bf02755452), *Functional equations on abelian groups with involution*; [Stetkær 2015](https://doi.org/10.1007/s00233-015-9756-7), *Kannappan’s functional equation on semigroups with involution*; [Ebanks & Stetkær 2014](https://doi.org/10.1007/s00010-014-0303-5), *d’Alembert’s other functional equation on monoids with an involution*


### Stetkær's d'Alembert Variant and Cosine–Sine Difference Equation on Semigroups

`PaperLib.Analysis.FunctionalEquation.SemigroupDAlembert` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FunctionalEquation/SemigroupDAlembert.lean) · 27 public theorems · 2 definitions · 983 lines

Algebraic and topological classification of Stetkær's variant of d'Alembert's functional equation `f (x * y) + f (σ y * x) = 2 * f x * f y` for an involutive semigroup automorphism `σ : S ≃* S`, and of the Stetkær–Ebanks cosine–sine difference specialization `f (x * y) = f x * g y + f y * g x - g x * g y` on an arbitrary semigroup `S`.

**Main declarations**

- `Semigroup.IsAbelian.apply_mul_four`: four-factor middle swap invariance under an abelian map.
- `Semigroup.IsStetkaerDAlembert`, `Semigroup.isStetkaerDAlembert_def`, `Semigroup.isStetkaerDAlembert_iff`, `Semigroup.isStetkaerDAlembert_const_zero`, `Semigroup.isStetkaerDAlembert_half_add_comp`, `Semigroup.IsStetkaerDAlembert.isAbelian`, `Semigroup.isStetkaerDAlembert_iff_exists_mulHom`, `Semigroup.continuous_mulHom_of_eq_half_add`, `Semigroup.isStetkaerDAlembert_continuous_exists_mulHom`: Stetkær's d'Alembert equation, abelianness, character average theorem, and continuity.
- `Semigroup.IsCosineSineDiff`, `Semigroup.isCosineSineDiff_def`, `Semigroup.isCosineSineDiff_iff`, `Semigroup.IsCosineSineDiff.eq_zero_or_two_smul_of_sqSet`, `Semigroup.exists_idealLayerExt_of_mul_add_eq`, `Semigroup.isCosineSineDiff_iff_phi_cases`, `Semigroup.isCosineSineDiff_iff_cases`, `Semigroup.isCosineSineDiff_cases_disjoint`, `Semigroup.IsCosineSineDiff.isAbelian`, `Semigroup.IsCosineSineDiff.continuous_right`, `Semigroup.continuous_mulHom_pair_of_eq_linComb`, `Semigroup.continuous_character_sine_of_eq_half_add`, `Semigroup.continuous_character_sine_of_eq_add`, `Semigroup.continuous_idealLayerExt_of_eq_half_add`, `Semigroup.continuous_idealLayerExt_of_eq_add`, `Semigroup.IsCosineSineDiff.continuous_cases`: cosine–sine difference specialization, seven-family classifications, disjointness, abelianness, and automatic continuity.

**Literature-linked results**

- *theorem, close match* — Centrality, abelianity reductions, and complete solution formulas for d'Alembert's other equation and cosine–sine subtraction equations. (27 declarations; Ebanks & Stetkær 2014; Stetkær 2014; Perkins & Sahoo 2014; Fadli, Zeglami & Kabbaj 2015)

**Sources**: [Stetkær 2013](https://doi.org/10.1142/8830), *Functional Equations on Groups*; [Székelyhidi 1991](https://doi.org/10.1142/1406), *Convolution Type Functional Equations on Topological Abelian Groups*; [Ebanks & Stetkær 2014](https://doi.org/10.1007/s00010-014-0303-5), *d’Alembert’s other functional equation on monoids with an involution*; [Stetkær 2014](https://doi.org/10.1007/s00010-014-0253-y), *A variant of d’Alembert’s functional equation*; [Perkins & Sahoo 2014](https://doi.org/10.1007/s00010-014-0309-z), *On two functional equations with involution on groups related to sine and cosine functions*; [Fadli, Zeglami & Kabbaj 2015](https://doi.org/10.5486/pmd.2015.7243), *A variant of Wilson's functional equation*


### Sine Addition, Twisted Cosine–Sine, and Twisted d'Alembert Functional Equations on Semigroups

`PaperLib.Analysis.FunctionalEquation.SemigroupSine` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FunctionalEquation/SemigroupSine.lean) · 22 public theorems · 5 definitions · 671 lines

Foundational theory of the sine addition law $\varphi(xy) = \varphi(x)\psi(y) + \psi(x)\varphi(y)$, the cosine–sine addition law $f(xy) = f(x)g(y) + g(x)f(y) + h(x)h(y)$, the special $(\chi, \sigma, \varphi)$-cosine–sine equation $\psi(x\sigma(y)) = \psi(x)\chi(y) + \chi(x)\psi(y) + \varphi(x)\varphi(y)$, and the twisted d'Alembert functional equation $f(xy) + f(\sigma(y)x) = 2f(x)f(y)$ on semigroups.

**Main declarations**

- `Function.IsSineAddition`, `Function.isSineAddition_def`, `Function.isSineAddition_iff`, `Function.isSineAddition_congr`, `Function.IsSineAddition.isCentralMap`: predicate and basic properties for the sine addition law on a magma/semigroup.
- `Function.IsCosineSineAddition`, `Function.isCosineSineAddition_def`, `Function.isCosineSineAddition_iff`, `Function.isCosineSineAddition_congr`, `Function.IsCosineSineAddition.isCentralMap`: predicate and centrality for the ordinary cosine–sine functional equation on a magma.
- `Function.IsTwistedCosineSine`, `Function.isTwistedCosineSine_def`, `Function.isTwistedCosineSine_iff`, `Function.isTwistedCosineSine_congr`, `Function.IsCosineSineType`, `Function.isCosineSineType_def`, `Function.isCosineSineType_iff`, `Function.isTwistedCosineSine_id_iff`: special $(\chi, \sigma, \varphi)$- and $(\chi, \varphi)$-cosine–sine types.
- `Function.IsTwistedDAlembert`, `Function.isTwistedDAlembert_def`, `Function.isTwistedDAlembert_iff`, `Function.isTwistedDAlembert_congr`: twisted d'Alembert functional equation on a magma with self-map `σ`.
- `Function.IsSineAddition.exists_isSemigroupMultiplicative`: Stetkær (2013), Theorem 4.1(b) decomposing nonzero complex solutions of the sine addition law into multiplicative characters.
- `Function.IsTwistedDAlembert.exists_isSemigroupMultiplicative`: Elqorachi–Redouani (2018), Lemma 3.2 representing complex solutions of the twisted d'Alembert equation via a multiplicative character $m$ as $(m + m \circ \sigma)/2$.
- `Function.isSineAddition_add_nat_witness`, `Function.exists_isSineAddition_zero_not_multiplicative`: positive and hypothesis-sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Reduction of twisted cosine–sine and sine-addition equations on semigroups to characters and symmetric combinations. (22 declarations; Chung, Kannappan & Ng 1985; Stetkær 1997; Perkins & Sahoo 2014)

**Sources**: [Stetkær 2013](https://doi.org/10.1142/8830), *Functional Equations on Groups*; [Székelyhidi 1991](https://doi.org/10.1142/1406), *Convolution Type Functional Equations on Topological Abelian Groups*; [Chung, Kannappan & Ng 1985](https://doi.org/10.1016/0024-3795(85)90137-5), *A generalization of the cosine-sine functional equation on groups*; [Stetkær 1997](https://doi.org/10.1007/bf02755452), *Functional equations on abelian groups with involution*; [Perkins & Sahoo 2014](https://doi.org/10.1007/s00010-014-0309-z), *On two functional equations with involution on groups related to sine and cosine functions*


### Semigroup Characters, Additive Maps, and Sine Addition Laws

`PaperLib.Analysis.FunctionalEquation.SemigroupSineExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FunctionalEquation/SemigroupSineExt.lean) · 61 public theorems · 9 definitions · 895 lines

This module develops foundational algebraic theory for functional equations on semigroups `S` taking values in a field or domain `K` (typically `K = ℂ`), without requiring an identity element:

1. **Dedekind independence for semigroup multiplicative maps (`MulHom.linearIndepOn_ne_zero`)**: nonzero multiplicative homomorphisms `S →ₙ* L` into an integral domain `L` are linearly independent, giving weighted finite-sum coefficient uniqueness (`MulHom.sum_smul_apply_eq_iff`, `MulHom.sum_smul_apply_eq_zero_iff`) and two-character independence (`MulHom.smul_add_smul_eq_zero_iff`, `MulHom.smul_add_smul_eq_iff`). Unlike monoid homomorphisms, the zero homomorphism `0 : S →ₙ* L` can exist on any semigroup and must be excluded (`MulHom.not_linearIndependent_with_zero`).
2. **Semigroup structural predicates and involutive splitting**: `FunctionalEquation.IsMultiplicative`, `FunctionalEquation.IsAdditive`, `FunctionalEquation.IsCentral`, `FunctionalEquation.IsAbelian`, `FunctionalEquation.IsSpecialSineAddition`, `FunctionalEquation.evenPart`, and `FunctionalEquation.oddPart`, together with closure and invariance lemmas.
3. **Separation, proportionality, and linear-dependence lemmas**: Stetkær's cross-symmetry vanishing lemma `FunctionalEquation.eq_zero_or_eq_zero_of_mul_add_mul_comm_eq_zero`, proportionality lemmas, and `FunctionalEquation.exists_nontrivial_linear_comb_eq_zero_of_apply_mul_eq_sub` for `F (x * y) = F x * G y - F y * G x`.
4. **General semigroup sine addition and odd sine subtraction laws**: complete two-way classifications (`FunctionalEquation.sineAddition_classification` and `FunctionalEquation.odd_sineSubtraction_classification`), abelianness of nonzero solutions, and sharpness witnesses showing that zero characters cannot be ruled out in general semigroups (`FunctionalEquation.odd_sineSubtraction_zero_char_witness`).

**Main declarations**

- `MulHom.linearIndepOn_ne_zero`, `MulHom.sum_smul_apply_eq_iff`, `MulHom.sum_smul_apply_eq_zero_iff`, `MulHom.smul_add_smul_eq_zero_iff`, `MulHom.smul_add_smul_eq_iff`, `MulHom.add_comp_involutive_ne_zero`, `MulHom.not_linearIndependent_with_zero`
- `FunctionalEquation.IsMultiplicative`, `FunctionalEquation.IsAdditive`, `FunctionalEquation.IsCentral`, `FunctionalEquation.IsAbelian`, `FunctionalEquation.IsSpecialSineAddition`, `FunctionalEquation.evenPart`, `FunctionalEquation.oddPart`
- `FunctionalEquation.eq_zero_or_eq_zero_of_mul_add_mul_comm_eq_zero`, `FunctionalEquation.exists_fun_eq_smul_of_bilinear_mul_eq`, `FunctionalEquation.exists_eq_smul_of_mul_eq_mul`, `FunctionalEquation.exists_nontrivial_linear_comb_eq_zero_of_apply_mul_eq_sub`, `FunctionalEquation.not_linearIndependent_pair_of_apply_mul_eq_sub`
- `FunctionalEquation.sineAddition_classification`, `FunctionalEquation.sineAddition_abelian`, `FunctionalEquation.odd_sineSubtraction_classification`, `FunctionalEquation.odd_sineSubtraction_abelian`, `FunctionalEquation.odd_sineSubtraction_zero_char_witness`

**Literature-linked results**

- *theorem, close match* — Linear independence of nonzero characters and involution-composition identities solving special sine addition laws on semigroups. (61 declarations; Stetkær 2015; Ebanks 2021; Ebanks & Stetkær 2014)

**Sources**: [Stetkær 2013](https://doi.org/10.1142/8830), *Functional Equations on Groups*; [Kannappan 2009](https://doi.org/10.1007/978-0-387-89492-8), *Functional Equations and Inequalities with Applications*; [Stetkær 2015](https://doi.org/10.1007/s00233-015-9756-7), *Kannappan’s functional equation on semigroups with involution*; [Ebanks 2021](https://doi.org/10.1007/s00025-021-01548-6), *Around the Sine Addition Law and d’Alembert’s Equation on Semigroups*; [Ebanks & Stetkær 2014](https://doi.org/10.1007/s00010-014-0287-1), *On Wilson’s functional equations*


### Sine Addition and Subtraction Laws on Semigroups

`PaperLib.Analysis.FunctionalEquation.SemigroupSineSubtraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FunctionalEquation/SemigroupSineSubtraction.lean) · 37 public theorems · 7 definitions · 999 lines

Algebraic and topological theory of complex-valued multiplicative (`MulHom`), additive, and sine addition/subtraction functional equations on an arbitrary semigroup `S` equipped with an involutive automorphism `σ : S ≃* S`: $$F(x\,\sigma(y)) = F(x)\,G(y) - F(y)\,G(x) \qquad (x, y \in S).$$

**Main declarations**

- `SemigroupFunctionalEquation.IsExponential`: predicate asserting that a multiplicative map `χ : S →ₙ* ℂ` is nonzero (`∃ x, χ x ≠ 0`).
- `SemigroupFunctionalEquation.IsAddHomOn`: predicate asserting that `A : S → ℂ` satisfies `A (x * y) = A x + A y` on a subset `T : Set S`.
- `SemigroupFunctionalEquation.nullSpace`, `SemigroupFunctionalEquation.mulSq`, `SemigroupFunctionalEquation.ebanksPrimeSet`: the null space $I_\chi = \{x \in S \mid \chi(x) = 0\}$, the product square $T^2$, and Ebanks's prime-like subset $P_\chi \subseteq I_\chi \setminus I_\chi^2$.
- `SemigroupFunctionalEquation.ebanksPrimeSet_mul_mem`: stability of $P_\chi$ under left, right, and two-sided multiplication by elements of $S \setminus I_\chi$.
- `SemigroupFunctionalEquation.mulEquiv_mem_ebanksPrimeSet`: invariance of $I_\chi$, $I_\chi^2$, $S \setminus I_\chi$, $P_\chi$, and $I_\chi \setminus P_\chi$ under an involutive automorphism $\sigma$ satisfying $\chi \circ \sigma = \chi$.
- `SemigroupFunctionalEquation.linearIndependent_exponentials`: Artin–Dedekind linear independence of pairwise distinct exponential maps on a semigroup `S`.
- `SemigroupFunctionalEquation.linearIndependent_mul_addHom_on_compl_nullSpace`: linear independence of `χ * A` and `χ` on $S \setminus I_\chi$ when $A$ is nonzero and additive on $S \setminus I_\chi$.
- `SemigroupFunctionalEquation.ebanksPsi`: Ebanks's piecewise sine-addition extension $\Psi_{A\chi, \rho} : S \to \mathbb{C}$ combining $A\chi$ on $S \setminus I_\chi$, $\rho$ on $P_\chi$, and $0$ on $I_\chi \setminus P_\chi$.
- `SemigroupFunctionalEquation.sineSubtraction_classification`: complete classification of linearly independent solutions `(F, G)` of the sine subtraction law $F(x\sigma(y)) = F(x)G(y) - F(y)G(x)$ on a semigroup `S` with involutive automorphism $\sigma$.

**Literature-linked results**

- *theorem, close match* — Ebanks' characterization of the sine subtraction law f(x tau(y)) = f(x) g(y) - g(x) f(y) on semigroups with involution. (37 declarations; Ebanks 2021; Perkins & Sahoo 2014; Badora 1992)

**Sources**: [Stetkær 2013](https://doi.org/10.1142/8830), *Functional Equations on Groups*; [Székelyhidi 1991](https://doi.org/10.1142/1406), *Convolution Type Functional Equations on Topological Abelian Groups*; [Ebanks 2021](https://doi.org/10.1007/s00025-021-01548-6), *Around the Sine Addition Law and d’Alembert’s Equation on Semigroups*; [Perkins & Sahoo 2014](https://doi.org/10.1007/s00010-014-0309-z), *On two functional equations with involution on groups related to sine and cosine functions*; [Badora 1992](https://doi.org/10.1007/bf01840476), *On a joint generalization of Cauchy's and d'Alembert's functional equations*


### Semigroup Variants of d'Alembert's and Wilson's Functional Equations

`PaperLib.Analysis.FunctionalEquation.SemigroupWilson` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FunctionalEquation/SemigroupWilson.lean) · 10 public theorems · 2 definitions · 574 lines

This module establishes the complete two-way classifications over an algebraically closed field `K` with `(2 : K) ≠ 0` of Stetkær's semigroup variant of d'Alembert's functional equation \[ f(xy) + f(\sigma(y)x) = 2 f(x) f(y) \] and its Wilson generalization (Aserrar–Chahbi–Elqorachi) \[ f(xy) + f(\sigma(y)x) = 2 f(x) g(y) \] on an arbitrary semigroup `S` (not assumed commutative or unital) equipped with an involutive endomorphism `σ : S →ₙ* S`.

**Main declarations**

- `FunctionalEquation.IsSemigroupDAlembert`, `FunctionalEquation.isSemigroupDAlembert_def`, `FunctionalEquation.isSemigroupDAlembert_iff`
- `FunctionalEquation.IsSemigroupWilson`, `FunctionalEquation.isSemigroupWilson_def`, `FunctionalEquation.isSemigroupWilson_iff`, `FunctionalEquation.isSemigroupWilson_self_iff_isSemigroupDAlembert`
- `FunctionalEquation.dAlembertVariant_classification`, `FunctionalEquation.dAlembertVariant_abelian`
- `FunctionalEquation.wilsonVariant_classification`, `FunctionalEquation.wilsonVariant_abelian`
- `FunctionalEquation.nonAbelianNonMonoidal_wilson_witnesses`: concrete non-abelian, non-monoidal semigroup `Equiv.Perm (Fin 3) × Multiplicative (ℕ+ × ℕ+)` admitting nonzero solutions in both nontrivial Wilson families alongside a non-abelian map solving neither equation.

**Literature-linked results**

- *theorem, close match* — Classification of solutions to Wilson's equation and variants of d'Alembert's equation on monoids and semigroups with involution. (10 declarations; Ebanks & Stetkær 2014; Stetkaer 1995; Badora 2000; Fadli, Zeglami & Kabbaj 2015)

**Sources**: [Stetkær 2013](https://doi.org/10.1142/8830), *Functional Equations on Groups*; [Kannappan 2009](https://doi.org/10.1007/978-0-387-89492-8), *Functional Equations and Inequalities with Applications*; [Ebanks & Stetkær 2014](https://doi.org/10.1007/s00010-014-0287-1), *On Wilson’s functional equations*; [Stetkaer 1995](https://doi.org/10.1007/bf01827944), *Wilson's functional equations on groups*; [Badora 2000](https://doi.org/10.1007/s000100050147), *On Hyers–Ulam stability of Wilson's functional equation*; [Fadli, Zeglami & Kabbaj 2015](https://doi.org/10.5486/pmd.2015.7243), *A variant of Wilson's functional equation*


