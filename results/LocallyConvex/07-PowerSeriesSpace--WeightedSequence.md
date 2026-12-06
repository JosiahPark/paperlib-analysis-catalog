# Locally Convex — PowerSeriesSpace – WeightedSequence

Area `PaperLib.Analysis.LocallyConvex` of DeepMind's PaperLib: 390 modules, 13,367 public theorems, 3,234 definitions. This file is part 7 of 7 (44 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `PowerSeriesSpace` | 69 | Power Series Spaces, Köthe Sequence Duals, and Nuclearity/Montel Criteria |
| `ProductBoxDual` | 38 | Weak-\* Transposes, Weak-\* Duals of Products, and Product-Box Support Functions |
| `ProductConstraintDual` | 76 | Continuous Dual of Arbitrary Real Products, Product Constraint Operators, and Normal Cones |
| `ProductDual` | 14 | Continuous Dual of Arbitrary Products of Topological Vector Spaces |
| `ProjectiveTensor` | 82 | Projective and Injective Cross-Seminorms and Locally Convex Projective Tensor Products |
| `ProjectiveTensorLift` | 6 | Bilinear Extensions on Completed Projective Tensor Products |
| `PseudoNorm` | 15 | Pseudo-Norms on Vector Spaces over Normed Fields |
| `QuasiLB` | 31 | Quasi-(LB) Spaces and Ordered Strict Webs |
| `Reflexive` | 74 | Semireflexive and Reflexive Locally Convex Spaces |
| `RiggedHilbert/PtakClosedGraph` | 52 | Pták's Closed-Graph Theorem, Barrelled Quadratic Seminorms, and Biorthogonal Projectors |
| `RiggedHilbert/RealSchwartz` | 39 | Real Schwartz Nuclearity, Montel Structure, and Canonical Gelfand Embeddings |
| `RosenthalProperty` | 17 | The Rosenthal Property, Ruess's Theorem, and Nicolescu's Complemented `ℓ¹` Theorem |
| `SCBS` | 33 | Locally Bounded Maps, the SCBS Property, and the Djakov–Yurdakul–Zakharyuta Theorem |
| `SaksCompleteness` | 32 | Completeness, Strong Dual Equivalence, Semi-Reflexivity, and Mazur Spaces on Saks Spaces |
| `SemiReflexive` | 47 | Sequential Completeness, Semi-Reflexivity, C-Sequential Spaces, and Mazur Spaces |
| `SeqCompleteIntegral` | 22 | Countable Summability and Weak Integrals in Sequentially Complete Locally Convex Spaces |
| `SequentialWeb` | 14 | Mackey Convergence Condition, Strictly Barrelled Spaces, and Sequential Webs |
| `SequentialWebConstructions` | 15 | Constructions and Permanence Properties for Sequential and Tight Webs |
| `SilvaSpace` | 16 | Compactness, Factoring, and Sequential Convergence in Silva Spaces |
| `SmoothDiffOp` | 22 | Smooth Linear Differential Operators, Formal Adjoints, and Weak Hypoellipticity |
| `StereotypeAlgebra` | 36 | Stereotype Algebras, Nilpotent Jet Extensions, and Envelope Test Classes |
| `StereotypeSpace` | 57 | Stereotype Dual Spaces, Biduality, and the Self-Dual Category of Stereotype Spaces |
| `StrictInductive/Basic` | 43 | Strict Countable Locally Convex Inductive Systems and Step Neighborhood Extension |
| `StrictInductive/DieudonneSchwartz` | 20 | The Dieudonné–Schwartz Theorem: Regularity, Completeness, Permanence, and Non-Baire |
| `StrictInductive/FinsuppRealization` | 20 | Direct-Sum Realization and Sharpness Witnesses for Strict Inductive Limits |
| `SubmixedTopology` | 43 | Submixed Topology on Saks Spaces |
| `SubspaceIntersection/Basic` | 39 | Permanence, Biorthogonal Obstructions, and Dual/Hilbert Equivalences for `(C₀)` |
| `SubspaceIntersection/Defs` | 44 | F-Spaces, LF-Spaces, Countable Subspace Intersection, and TVS Markushevich Bases |
| `SubspaceIntersection/Metrizable` | 10 | Countable Subspace Intersection for Metrizable and Separable Spaces |
| `SubspaceIntersection/OperatorAlgebra` | 7 | Positive Injective Operators in Norm-Closed `C*`-Subalgebras on Separable Hilbert Spaces |
| `SymmetricRTopology` | 26 | Symmetric Tensor $R$-Seminorms and Dual Polynomial Evaluation on Locally Convex Spaces |
| `TensorInterop/NormedProjectiveTensorBridge` | 42 | Normed Projective Tensor Product Interoperability Bridge |
| `TensorInterop/ProfiniteTensorObstruction` | 15 | Profinite Tensor Obstruction, Non-Bornologicity, and Sequential Continuity |
| `TopologicalHomology` | 18 | Topological Homology for Locally Convex and Fréchet Algebras |
| `UniformCone` | 36 | Uniform Cones (uc-Cones) and Their Associated Banach Space Structure |
| `ValdiviaClosedGraph` | 17 | Valdivia's Closed Graph Theorem, Quasi-(LB) Permanence, and Baire Strictly Barrelled Spaces |
| `WaveFrontLocalization` | 6 | Compact Support Localization and Microlocal Uniform Order Bounds on Wave Front Spaces |
| `WaveFrontWeb` | 3 | Tight Robertson Web, Mackey Convergence, and Sequential Web on Normal Wave Front Spaces |
| `WeakAngelic` | 37 | Weak Angelicity of Normed Spaces and Weak-$*$ Angelicity of Duals |
| `WeakContinuity` | 42 | Weakly Continuous Maps and Weak Arzelà–Ascoli Compactness |
| `WeakHypoelliptic` | 4 | Weak Hypoellipticity and Sequential Compactness of Smooth Solutions |
| `WeakSequence` | 112 | Weak and Strong `p`-Summability, `(q, p)`-Convergent Maps, `p`-Angelicity, and Compactness |
| `WeaklyNormalCone` | 11 | Normal Cones and Weakly Normal Decompositions in Locally Convex Spaces |
| `WeightedSequence/DualPairCompletion` | 45 | Weighted $\ell_w^\infty$ Sequence Spaces and Sesquilinear Dual-Pair Completions |

### Power Series Spaces, Köthe Sequence Duals, and Nuclearity/Montel Criteria

`PaperLib.Analysis.LocallyConvex.PowerSeriesSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LocallyConvex/PowerSeriesSpace.lean) · 69 public theorems · 17 definitions · 1,446 lines

This module develops the functional-analytic structure theory of $\ell^1$-Köthe sequence spaces `KotheSeqSpace 𝕜 A 1` over `[RCLike 𝕜]` and specializes it to finite-type and infinite-type power series spaces $\Lambda_1(\alpha)$ and $\Lambda_\infty(\alpha)$, following R. Meise & D. Vogt, *Introduction to Functional Analysis*, Oxford Graduate Texts in Mathematics, vol. 2, Clarendon Press, Oxford, 1997, §§27–29.

**Main declarations**

- `KotheSeqSpace.equivKoetheSpaceLpOne`, `KotheSeqSpace.isNuclearSpace_of_isGrothendieckPietsch`, `KotheSeqSpace.isNuclearSpace_iff_isGrothendieckPietsch`, `KotheSeqSpace.isNuclearSpace_iff_summable_div`: canonical topological linear isomorphism `KotheSeqSpace 𝕜 A 1 ≃L[𝕜] KoetheSpace 𝕜 (lp (fun _ : ℕ ↦ 𝕜) 1) A` preserving every seminorm, and the resulting Grothendieck–Pietsch nuclearity characterizations for $\lambda_1(A)$.
- `KotheSeqSpace.IsMontelMatrix`, `KotheSeqSpace.exists_l1_retraction_of_not_isMontelMatrix`, `KotheSeqSpace.montelSpace_iff_isMontelMatrix`: the Dieudonné–Gomes / Meise–Vogt Montel matrix criterion (`MontelSpace 𝕜 (KotheSeqSpace 𝕜 A 1) ↔ IsMontelMatrix A`) together with explicit complemented-$\ell^1$ factorization when `¬ IsMontelMatrix A`.
- `KotheSeqSpace.IsDualSeq`, `KotheSeqSpace.DualSeq`, `KotheSeqSpace.dualPairing`, `KotheSeqSpace.dualLinearEquiv`: the Köthe sequence dual $\lambda_1(A)^\times$ and its canonical `𝕜`-linear equivalence `DualSeq 𝕜 A ≃ₗ[𝕜] StrongDual 𝕜 (KotheSeqSpace 𝕜 A 1)`.
- `KotheSeqSpace.IsPowerSeriesExp`, `KotheSeqSpace.IsStableExp`, `KotheSeqSpace.le_mul_sub_of_two_mul_lt`, `KotheSeqSpace.le_mul_add_sub`: exponent sequences, stability via `kotheRatio`, and subadditivity-up-to-constant inequalities.
- `KotheSeqSpace.powerSeriesFiniteMatrix`, `KotheSeqSpace.powerSeriesInfiniteMatrix`, `KotheSeqSpace.PowerSeriesFinite`, `KotheSeqSpace.PowerSeriesInfinite`, `KotheSeqSpace.PowerSeriesFiniteDual`, `KotheSeqSpace.PowerSeriesInfiniteDual`: finite-type and infinite-type power series spaces $\Lambda_1(\alpha)$ and $\Lambda_\infty(\alpha)$ and their sequence duals.
- `KotheSeqSpace.montelSpace_powerSeriesFinite`, `KotheSeqSpace.montelSpace_powerSeriesInfinite`, `KotheSeqSpace.isNuclearSpace_powerSeriesInfinite_iff_exists_summable`, `KotheSeqSpace.isNuclearSpace_powerSeriesInfinite_iff_bddAbove_log_div`, `KotheSeqSpace.exists_sum_exp_le_of_isNuclearSpace_powerSeriesInfinite`, `KotheSeqSpace.isNuclearSpace_powerSeriesFinite_iff_forall_summable`, `KotheSeqSpace.isNuclearSpace_powerSeriesFinite_iff_tendsto_log_div`, `KotheSeqSpace.exists_nat_mul_exp_le_of_isNuclearSpace_powerSeriesFinite`: Montelness and series/logarithmic nuclearity criteria for $\Lambda_1(\alpha)$ and $\Lambda_\infty(\alpha)$.
- `KotheSeqSpace.natPowerExp`, `KotheSeqSpace.logPowerExp`: the standard nuclear stable exponent $\alpha_n = n + 1$ and the separating logarithmic exponent $\beta_n = \ln(n + 2)$.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for ell^1-Köthe sequence spaces, finite- and infinite-type power series spaces, Köthe sequence duals, and nuclearity and Montel criteria. (69 declarations; Ramanujan & Terzioğlu 1975; Vogt 2009; Bierstedt & Bonet 1988; Bellenot & Dubinsky 1982)

**Sources**: [Meise & Vogt 1997](https://doi.org/10.1093/oso/9780198514855.001.0001), *Introduction to Functional Analysis*; [Pietsch 1972](https://doi.org/10.1007/978-3-642-87665-3), *Nuclear Locally Convex Spaces*; [Ramanujan & Terzioğlu 1975](https://doi.org/10.4064/sm-53-1-1-13), *Power series spaces Lambda_k(a) of finite type and related nuclearities*; [Vogt 2009](https://doi.org/10.4064/sm193-2-5), *The tensor algebra of power series spaces*; [Bierstedt & Bonet 1988](https://doi.org/10.1002/mana.19881350115), *Stefan Heinrich's Density Condition for Fréchet Spaces and the Characterization of the Distinguished Köthe Echelon Spaces*; [Bellenot & Dubinsky 1982](https://doi.org/10.1090/s0002-9947-1982-0667161-4), *Fréchet spaces with nuclear Köthe quotients*


### Weak-\* Transposes, Weak-\* Duals of Products, and Product-Box Support Functions

`PaperLib.Analysis.LocallyConvex.ProductBoxDual` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LocallyConvex/ProductBoxDual.lean) · 38 public theorems · 4 definitions · 488 lines

This module complements `PaperLib.Analysis.LocallyConvex.ProductConstraintDual` and `PaperLib.Analysis.Convex.WeakStarEpigraph` with weak-\* functoriality, family evaluation, and closed-form support functions of Tychonoff product boxes under standard Lean axioms:

1. **Weak-\* continuous transpose (`ContinuousLinearMap.weakDualMap`)**: every continuous linear map `A : E →L[𝕜] F` between topological `𝕜`-modules induces a continuous linear map `A.weakDualMap : WeakDual 𝕜 F →L[𝕜] WeakDual 𝕜 E` for the weak-\* topologies, satisfying `(A.weakDualMap y') x = y' (A x)`, contravariant functoriality `(B.comp A).weakDualMap = A.weakDualMap.comp B.weakDualMap`, and full `𝕜`-linearity in `A`.
2. **Weak-\* dual of an arbitrary Cartesian product `ι → ℝ` (`LocallyConvex.finsuppWeakDualEquiv`)**: composing `LocallyConvex.finsuppEquivStrongDualPi ι` with `StrongDual.toWeakDual` yields `(ι →₀ ℝ) ≃ₗ[ℝ] WeakDual ℝ (ι → ℝ)`. Under this identification, the weak-\* transpose of the coordinate evaluation map `evalFamilyCLM a : E →L[ℝ] (ι → ℝ)` induced by `a : ι → WeakDual ℝ E` evaluates at `finsuppWeakDualEquiv ι μ` to `∑ i ∈ μ.support, μ i • a i`.
3. **Support functions of Tychonoff product boxes (`LocallyConvex.iSup_finsupp_sum_mem_pi_Icc`)**: for bounds `α β : ι → ℝ` with `∀ i, α i ≤ β i`, the product box `Set.pi Set.univ fun i ↦ Set.Icc (α i) (β i)` is nonempty, convex, and compact in `ι → ℝ`, and its extended-real support function at any `μ : ι →₀ ℝ` evaluates in closed form to `∑ i ∈ μ.support, (max (μ i) 0 * β i - max (-μ i) 0 * α i)`, equivalently `∑ i ∈ μ.support, (μ i * α i + (β i - α i) * max (μ i) 0)`.

**Main declarations**

- `ContinuousLinearMap.weakDualMap`: weak-\* continuous transpose `WeakDual 𝕜 F →L[𝕜] WeakDual 𝕜 E` of `A : E →L[𝕜] F`.
- `LocallyConvex.finsuppWeakDualEquiv`: linear isomorphism `(ι →₀ ℝ) ≃ₗ[ℝ] WeakDual ℝ (ι → ℝ)`.
- `LocallyConvex.evalFamilyCLM` and `LocallyConvex.weakDualMap_evalFamilyCLM_finsupp`: continuous linear evaluation of a family `a : ι → WeakDual ℝ E` and its weak-\* transpose on `ι →₀ ℝ`.
- `LocallyConvex.weakDualPairing_flip_surjective`, `LocallyConvex.supportFun_weakDualPairing_image`, and `LocallyConvex.piFinsuppPairing`: representation and image pullback for `(TauCeti.weakDualPairing ℝ E).flip`, plus the canonical pairing on `(ι → ℝ, ι →₀ ℝ)`.
- `LocallyConvex.iSup_finsupp_sum_mem_pi_Icc`, `LocallyConvex.supportFun_weakDualPairing_pi_Icc`, and `LocallyConvex.supportFun_piFinsuppPairing_pi_Icc`: closed-form support functions of compact Tychonoff product boxes in `ι → ℝ`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for weak-star transposes, weak-star duals of arbitrary topological products, and closed-form support functions of Tychonoff product boxes. (38 declarations; Rockafellar 1970; Zălinescu 2002; Bourbaki 2003)

**Sources**: [Schaefer & Wolff 1999](https://doi.org/10.1007/978-1-4612-1468-7), *Topological Vector Spaces*; [Köthe 1983](https://doi.org/10.1007/978-3-642-64988-2), *Topological Vector Spaces I*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Zălinescu 2002](https://doi.org/10.1142/5021), *Convex Analysis in General Vector Spaces*; [Bourbaki 2003](https://doi.org/10.1007/978-3-642-61715-7), *Topological Vector Spaces*


### Continuous Dual of Arbitrary Real Products, Product Constraint Operators, and Normal Cones

`PaperLib.Analysis.LocallyConvex.ProductConstraintDual` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LocallyConvex/ProductConstraintDual.lean) · 76 public theorems · 15 definitions · 1,167 lines

This module develops four connected components for infinite-index product constraints in locally convex and variational analysis:

1. **Bourbaki's dual characterization for arbitrary products**: `finsuppToStrongDualPi T : (T →₀ ℝ) →ₗ[ℝ] StrongDual ℝ (T → ℝ)` embeds finitely supported families into the continuous dual of the product space `T → ℝ` equipped with the product topology, and is a linear isomorphism (`finsuppEquivStrongDualPi` and `strongDualPiEquivFinsupp`), extending cleanly to products `F × (T → ℝ)` via `prodPiStrongDualEquiv`.
2. **Universal product constraint operators, differentiability, and adjoints**: `prodPiMap H g` and `prodPiCLM A g'` satisfy the categorical product characterizations `eq_prodPiMap_iff`, `continuous_prodPiMap_iff`, and `eq_prodPiCLM_iff`. In the product topology on `F × (T → ℝ)`, both TVS Fréchet differentiability (`hasFDerivAt_prodPiMap_iff`) and the norm-normalized and directional limit characterizations (`tendsto_inv_norm_prodPiMap_sub_iff`, `tendsto_inv_norm_prodPiMap_sub_iff_hasFDerivAt`, `tendsto_inv_smul_prodPiMap_sub_iff`, `HasFDerivAt.tendsto_inv_smul_prodPiMap_sub`, `eq_prodPiCLM_of_tendsto_inv_norm`) reduce exactly to componentwise differentiability of `H` and each `g t`. The adjoint `prodPiAdjoint` satisfies `prodPiAdjoint A g' (prodPiStrongDualEquiv F T (yStar, μ)) =` `yStar.comp A + μ.sum (fun t c ↦ c • g' t)`.
3. **Nonpositive orthant cone and convex normal-cone characterization**: `nonposOrthant T` and `eqNonposCone F T = {(0 : F)} ×ˢ nonposOrthant T` are convex and closed (when `T1Space F`). For `tvsNormalCone`, we prove the local seminormed equivalence `mem_tvsNormalCone_iff_eventually_norm_le_of_convex`, the exact complementarity characterization `mem_tvsNormalCone_eqNonposCone_iff`, and the adjoint normal-cone image formula `mem_image_prodPiAdjoint_tvsNormalCone_eqNonposCone_iff`.
4. **Non-vacuity and sharpness witnesses on `T = ℕ`**: explicit dual representation `2 * x 0 - 3 * x 5` on `ℕ → ℝ`, impossibility of a continuous functional evaluating to `1` on all unit basis vectors `Pi.single n 1` (`not_exists_strongDual_pi_nat_single_eq_one`), and a nonlinear infinite-constraint witness on `ℝ × ℝ → ℝ × (ℕ → ℝ)` with active constraint at `n = 3`.

**Main declarations**

- `LocallyConvex.finsuppToStrongDualPi`, `LocallyConvex.finsuppToStrongDualPi_injective`, `LocallyConvex.finsuppToStrongDualPi_surjective`, `LocallyConvex.finsuppEquivStrongDualPi`, `LocallyConvex.strongDualPiEquivFinsupp`, `LocallyConvex.prodPiStrongDualEquiv`.
- `LocallyConvex.prodPiMap`, `LocallyConvex.eq_prodPiMap_iff`, `LocallyConvex.continuous_prodPiMap_iff`, `LocallyConvex.prodPiCLM`, `LocallyConvex.eq_prodPiCLM_iff`, `LocallyConvex.hasFDerivAtFilter_prodPiMap_iff`, `LocallyConvex.hasFDerivAt_prodPiMap_iff`, `LocallyConvex.hasFDerivWithinAt_prodPiMap_iff`, `LocallyConvex.hasFDerivAt_prodPiMap_iff'`, `LocallyConvex.eq_prodPiCLM_of_hasFDerivAt`, `LocallyConvex.tendsto_inv_norm_prodPiMap_sub_iff`, `LocallyConvex.tendsto_inv_norm_prodPiMap_sub_iff_hasFDerivAt`, `LocallyConvex.tendsto_inv_smul_prodPiMap_sub_iff`, `LocallyConvex.HasFDerivAt.tendsto_inv_smul_prodPiMap_sub`, `LocallyConvex.eq_prodPiCLM_of_tendsto_inv_norm`, `LocallyConvex.prodPiAdjoint`, `LocallyConvex.prodPiAdjoint_prodPiStrongDualEquiv`.
- `LocallyConvex.nonposOrthant`, `LocallyConvex.eqNonposCone`, `LocallyConvex.convex_eqNonposCone`, `LocallyConvex.isClosed_eqNonposCone`, `LocallyConvex.tvsNormalCone`, `LocallyConvex.isClosed_tvsNormalCone`, `LocallyConvex.mem_tvsNormalCone_iff_eventually_norm_le_of_convex`, `LocallyConvex.mem_tvsNormalCone_eqNonposCone_iff`, `LocallyConvex.mem_tvsNormalCone_eqNonposCone_iff'`, `LocallyConvex.mem_tvsNormalCone_eqNonposCone_prodPiMap_iff`, `LocallyConvex.mem_image_prodPiAdjoint_tvsNormalCone_eqNonposCone_pair_iff`, `LocallyConvex.mem_image_prodPiAdjoint_tvsNormalCone_eqNonposCone_iff`.
- `LocallyConvex.natTwoZeroSubThreeFive`, `LocallyConvex.strongDualPiEquivFinsupp_natTwoZeroSubThreeFive`, `LocallyConvex.not_exists_strongDual_pi_nat_single_eq_one`, `LocallyConvex.hasFDerivAt_prodPiMap_sample`, `LocallyConvex.sampleNormalMultiplier_witness`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for Bourbaki's continuous dual characterization for arbitrary real product spaces, product constraint operators, and normal cones. (76 declarations; Schaefer & Wolff 1999; Köthe 1983; Ekeland & Témam 1976)

**Sources**: [Bourbaki 2003](https://doi.org/10.1007/978-3-642-61715-7), *Topological Vector Spaces*; [Zălinescu 2002](https://doi.org/10.1142/5021), *Convex Analysis in General Vector Spaces*; [Schaefer & Wolff 1999](https://doi.org/10.1007/978-1-4612-1468-7), *Topological Vector Spaces*; [Köthe 1983](https://doi.org/10.1007/978-3-642-64988-2), *Topological Vector Spaces I*; [Ekeland & Témam 1976](https://doi.org/10.1016/c2009-0-19672-1), *Convex Analysis and Variational Problems*


### Continuous Dual of Arbitrary Products of Topological Vector Spaces

`PaperLib.Analysis.LocallyConvex.ProductDual` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LocallyConvex/ProductDual.lean) · 14 public theorems · 5 definitions · 414 lines

This module establishes the algebraic isomorphism between the continuous dual space of an arbitrary product of topological modules over a nontrivially normed field `𝕜` and the algebraic direct sum of the individual continuous dual spaces, together with its specialization to Hausdorff finite-dimensional topological vector spaces over a complete nontrivially normed field.

**Main declarations**

- `StrongDual.singleCLM`: single-coordinate continuous linear inclusion `E i →L[𝕜] (∀ j, E j)`.
- `StrongDual.piEquivDirectSum`: canonical `𝕜`-linear equivalence `StrongDual 𝕜 (∀ i, E i) ≃ₗ[𝕜] ⨁ i, StrongDual 𝕜 (E i)`.
- `StrongDual.piEquivDirectSumDual`: finite-dimensional specialization `StrongDual 𝕜 (∀ i, E i) ≃ₗ[𝕜] ⨁ i, Module.Dual 𝕜 (E i)`.
- `StrongDual.piEquivDirectSum_comp_proj`: evaluates `piEquivDirectSum` on `ψ.comp (ContinuousLinearMap.proj i)`.
- `StrongDual.piEquivDirectSumDual_comp_proj`: evaluates `piEquivDirectSumDual` on `ψ.comp (ContinuousLinearMap.proj i)`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for algebraic isomorphism between the continuous dual of an arbitrary product of topological vector spaces and the direct sum of individual duals. (14 declarations; Köthe 1983; Jarchow 1981; Narici & Beckenstein 2010)

**Sources**: [Bourbaki 2003](https://doi.org/10.1007/978-3-642-61715-7), *Topological Vector Spaces*; [Schaefer 1971](https://doi.org/10.1007/978-1-4684-9928-5), *Topological Vector Spaces*; [Köthe 1983](https://doi.org/10.1007/978-3-642-64988-2), *Topological Vector Spaces I*; [Jarchow 1981](https://doi.org/10.1007/978-3-322-90559-8), *Locally Convex Spaces*; [Narici & Beckenstein 2010](https://doi.org/10.1201/9781584888673), *Topological Vector Spaces*


### Projective and Injective Cross-Seminorms and Locally Convex Projective Tensor Products

`PaperLib.Analysis.LocallyConvex.ProjectiveTensor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LocallyConvex/ProjectiveTensor.lean) · 82 public theorems · 15 definitions · 1,146 lines

This module develops projective and injective cross-seminorms on algebraic tensor products `E ⊗[𝕜] F`, the locally convex projective tensor product `LocallyConvex.ProjectiveTensor 𝕜 E F`, and its separated uniform completion `LocallyConvex.CompletedProjectiveTensor 𝕜 E F`.

**Main declarations**

- `Seminorm.projectiveTensor`, `Seminorm.injectiveTensor`: projective and injective cross-seminorms on `E ⊗[𝕜] F`, with `_def`, `_tmul`, `_le_sum`, `_mono`, `_le_of_le_smul`, `_map_le`, `injectiveTensor_le_projectiveTensor`, `apply_lift_le_mul_projectiveTensor`, and absorbing convex-hull ball characterizations (`projectiveTensor_ball_eq_absConvexHull`, `absConvexHull_closedBall_subset_projectiveTensor_closedBall`, `projectiveTensor_ball_subset_absConvexHull_closedBall`).
- `LocallyConvex.ProjectiveTensor`: locally convex projective tensor product (`equiv`, `tmul`, `seminorm`, `withSeminorms`, `map`), with `WithSeminorms.projectiveTensor`, `WithSeminorms.projectiveTensor_finsetSup`, `WithSeminorms.projectiveTensor_monotone`, and `IsNormableSpace.projectiveTensor`.
- `LocallyConvex.CompletedProjectiveTensor`: separated uniform completion (`tmul`, `seminorm`, `map`), with `WithSeminorms.completedProjectiveTensor`, `WithSeminorms.completedProjectiveTensor_monotone`, `IsFrechetSpace.completedProjectiveTensor`, `IsNormableSpace.completedProjectiveTensor`, complemented projection splitting (`isTopCompl_range_ker_map`, `rangeMapProjEquiv`, `isNormableSpace_and_completeSpace_range_map_proj`), 4-summand decomposition (`sub_map_proj_tmul`, `seminorm_sub_map_proj_tmul_le`), and nontrivial witness `nontrivial_completedProjectiveTensor_euclideanSpace_fin_two`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for projective and injective cross-seminorms on algebraic tensor products and separated completed locally convex projective tensor products. (82 declarations; Grothendieck 1955; Defant & Floret 1993; Ryan 2002)

**Sources**: [Jarchow 1981](https://doi.org/10.1007/978-3-322-90559-8), *Locally Convex Spaces*; [Köthe 1979](https://doi.org/10.1007/978-1-4684-9409-9), *Topological Vector Spaces II*; [Grothendieck 1955](https://doi.org/10.1090/memo/0016), *Produits tensoriels topologiques et espaces nucléaires*; [Defant & Floret 1993](https://doi.org/10.1016/s0304-0208(08)x7019-7), *Tensor Norms and Operator Ideals*; [Ryan 2002](https://doi.org/10.1007/978-1-4471-3903-4), *Introduction to Tensor Products of Banach Spaces*


### Bilinear Extensions on Completed Projective Tensor Products

`PaperLib.Analysis.LocallyConvex.ProjectiveTensorLift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LocallyConvex/ProjectiveTensorLift.lean) · 6 public theorems · 3 definitions · 364 lines

This module establishes seminorm boundedness for jointly continuous bilinear maps between polynormable locally convex spaces, continuous right bilinear parameter maps on `LocallyConvex.CompletedProjectiveTensor`, and universal continuous linear extensions `CompletedProjectiveTensor.liftOfBound` and `CompletedProjectiveTensor.liftContinuous`.

**Main declarations**

- `LocallyConvex.bilinear_seminorm_bound_of_continuous`: every continuous seminorm of a jointly continuous bilinear map between polynormable spaces is bounded by a product of continuous seminorms.
- `LocallyConvex.CompletedProjectiveTensor.continuous_map_right_bilinear`: joint continuity of `(z, y) ↦ CompletedProjectiveTensor.map id (B y) z` for a jointly continuous family `B`.
- `LocallyConvex.CompletedProjectiveTensor.liftOfBound`: universal continuous linear extension of a seminorm-bounded bilinear map.
- `LocallyConvex.CompletedProjectiveTensor.liftContinuous`: universal continuous linear extension of a jointly continuous bilinear map between polynormable spaces.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for seminorm bounds for jointly continuous bilinear maps and universal continuous linear extensions on completed projective tensor products. (6 declarations; Grothendieck 1955; Köthe 1979; Defant & Floret 1993)

**Sources**: [Ryan 2002](https://doi.org/10.1007/978-1-4471-3903-4), *Introduction to Tensor Products of Banach Spaces*; [Jarchow 1981](https://doi.org/10.1007/978-3-322-90559-8), *Locally Convex Spaces*; [Grothendieck 1955](https://doi.org/10.1090/memo/0016), *Produits tensoriels topologiques et espaces nucléaires*; [Köthe 1979](https://doi.org/10.1007/978-1-4684-9409-9), *Topological Vector Spaces II*; [Defant & Floret 1993](https://doi.org/10.1016/s0304-0208(08)x7019-7), *Tensor Norms and Operator Ideals*


### Pseudo-Norms on Vector Spaces over Normed Fields

`PaperLib.Analysis.LocallyConvex.PseudoNorm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LocallyConvex/PseudoNorm.lean) · 15 public theorems · 4 definitions · 211 lines

This module defines real-valued pseudo-norms (`PseudoNorm`) on vector spaces over a normed field `𝕜` (in the sense of Schaefer–Wolff, *Topological Vector Spaces*, Chapter I, also called F-norms), develops their basic triangle, symmetry, and unit-ball scalar-contraction API, and constructs standard examples:

1. **Core structure and API** (`PseudoNorm`): a function `p : X → ℝ` satisfying nonnegativity, definiteness `p x = 0 ↔ x = 0`, balanced contraction `‖c‖ ≤ 1 → p (c • x) ≤ p x`, and subadditivity `p (x + y) ≤ p x + p y`.
2. **Standard constructions**:
- `PseudoNorm.ofNorm`: the canonical pseudo-norm induced by a normed vector space structure.
- `PseudoNorm.sqrt`: concavity transformation `x ↦ √(p x)`, turning any pseudo-norm (and in particular any norm) into a non-homogeneous pseudo-norm.
- `PseudoNorm.divOneAdd`: bounded Fréchet transformation `x ↦ p x / (1 + p x)`.

**Main declarations**

- `PseudoNorm`, `PseudoNorm.instFunLike`, `PseudoNorm.coe_mk`, `PseudoNorm.toFun_eq_coe`, `PseudoNorm.ext`, `PseudoNorm.nonneg`, `PseudoNorm.eq_zero_iff`, `PseudoNorm.map_zero`, `PseudoNorm.pos_of_ne_zero`, `PseudoNorm.smul_le`, `PseudoNorm.map_neg`, `PseudoNorm.add_le`, `PseudoNorm.sub_le_add`, `PseudoNorm.abs_sub_le`.
- `PseudoNorm.ofNorm`, `PseudoNorm.ofNorm_apply`, `PseudoNorm.sqrt`, `PseudoNorm.sqrt_apply`, `PseudoNorm.divOneAdd`, `PseudoNorm.divOneAdd_apply`, `PseudoNorm.divOneAdd_lt_one`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for real-valued pseudo-norms (F-norms) on vector spaces over normed fields, unit-ball scalar contraction, and standard constructions. (15 declarations; Wong 2019; Osborne 2013; Köthe 1983)

**Sources**: [Schaefer & Wolff 1999](https://doi.org/10.1007/978-1-4612-1468-7), *Topological Vector Spaces*; [Narici & Beckenstein 2010](https://doi.org/10.1201/9781584888673), *Topological Vector Spaces*; [Wong 2019](https://doi.org/10.1201/9780203749807), *Introductory Theory of Topological Vector Spaces*; [Osborne 2013](https://doi.org/10.1007/978-3-319-02045-7), *Locally Convex Spaces*; [Köthe 1983](https://doi.org/10.1007/978-3-642-64988-2), *Topological Vector Spaces I*


### Quasi-(LB) Spaces and Ordered Strict Webs

`PaperLib.Analysis.LocallyConvex.QuasiLB` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LocallyConvex/QuasiLB.lean) · 31 public theorems · 12 definitions · 1,306 lines

This module develops Valdivia's theory of quasi-(LB) locally convex spaces (`[QLB]`), fast convergence, fast closed subspaces, fast (pre)compact subsets, and ordered strict webs:

1. **Fast convergence, fast closedness, and fast (pre)compactness** (`[QLB, p. 150]`, `[PCB, 5.1.29, 6.1.20]`): `PaperLib.FastTendsto`, `PaperLib.IsFastClosed`, `PaperLib.IsAmbientFastClosed`, `PaperLib.IsFastPrecompact`, `PaperLib.IsFastCompact`, together with topological and Mackey implications and closed-subspace stability.
2. **Quasi-(LB) representations and Valdivia's web equivalence (`[QLB, 4.1]`)**: `PaperLib.QuasiLBWeb`, `PaperLib.IsQuasiLB`, `PaperLib.QuasiLBWeb.strandSet`, the canonical ordered strict De Wilde réseaux web `PaperLib.QuasiLBWeb.toReseauWeb`, the canonical ordered tight Robertson web `PaperLib.QuasiLBWeb.toRobertsonWeb`, the converse `PaperLib.ReseauWeb.toQuasiLBWeb`, the full characterizations `PaperLib.isQuasiLB_iff_exists_strict_reseauWeb` and `PaperLib.isQuasiLB_iff_exists_tight_robertsonWeb`, and Cascales's sequence absorption lemma `PaperLib.QuasiLBWeb.exists_banachDisk_mem_of_seq` (`[Casc, 5.21]`).

**Main declarations**

- `PaperLib.FastTendsto`, `PaperLib.fastTendsto_iff`, `PaperLib.FastTendsto.tendsto`, `PaperLib.FastTendsto.mackeyTendsto`: fast convergence in the Banach span of a Banach disk.
- `PaperLib.IsFastClosed`, `PaperLib.isFastClosed_iff`, `PaperLib.IsFastClosed.isClosed_diskSpan`, `PaperLib.IsAmbientFastClosed`, `PaperLib.isAmbientFastClosed_iff`, `PaperLib.IsClosed.isAmbientFastClosed`, `PaperLib.IsAmbientFastClosed.isFastClosed`, `PaperLib.IsClosed.isFastClosed`, `PaperLib.IsClosed.completeSpace_inter_diskSpan`, `PaperLib.IsFastPrecompact`, `PaperLib.isFastPrecompact_iff`, `PaperLib.IsFastCompact`, `PaperLib.isFastCompact_iff`, `PaperLib.IsFastCompact.isFastPrecompact`, `PaperLib.IsFastCompact.isCompact`, `PaperLib.IsFastPrecompact.totallyBounded`: fast closed subspaces and fast (pre)compact subsets.
- `PaperLib.QuasiLBWeb`, `PaperLib.IsQuasiLB`, `PaperLib.isQuasiLB_iff`, `PaperLib.QuasiLBWeb.strandSet`, `PaperLib.QuasiLBWeb.toReseauWeb`, `PaperLib.QuasiLBWeb.toRobertsonWeb`, `PaperLib.ReseauWeb.toQuasiLBWeb`, `PaperLib.isQuasiLB_iff_exists_strict_reseauWeb`, `PaperLib.isQuasiLB_iff_exists_tight_robertsonWeb`, `PaperLib.QuasiLBWeb.exists_banachDisk_mem_of_seq`: quasi-(LB) spaces and Valdivia's ordered strict web equivalence.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for Valdivia's quasi-(LB) locally convex spaces, fast convergence, fast closed subspaces, fast compactness, and ordered strict webs. (31 declarations; Valdivia 1987; Gilsdorf 1991; Bosch & Kučera 2002)

**Sources**: [Kąkol, Kubiś & López-Pellicer 2011](https://doi.org/10.1007/978-1-4614-0529-0), *Descriptive Topology in Selected Topics of Functional Analysis*; [Wengenroth 2003](https://doi.org/10.1007/b80165), *Derived Functors in Functional Analysis*; [Valdivia 1987](https://doi.org/10.1112/jlms/s2-35.1.149), *Quasi-LB-Spaces*; [Gilsdorf 1991](https://doi.org/10.1155/s0161171291000029), *Mackey convergence and quasi-sequentially webbed spaces*; [Bosch & Kučera 2002](https://doi.org/10.1023/a:1021726628164), *Sequential completeness and regularity of inductive limits of webbed spaces*


### Semireflexive and Reflexive Locally Convex Spaces

`PaperLib.Analysis.LocallyConvex.Reflexive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LocallyConvex/Reflexive.lean) · 74 public theorems · 8 definitions · 1,471 lines

This module develops the duality theory of semireflexive and reflexive topological vector spaces over nontrivially normed fields and `RCLike` fields (`ℝ` and `ℂ`):

1. **Bourbaki–Alaoglu compactness, dual equicontinuity, and uniform convergence**: general proper-field Bourbaki–Alaoglu compactness (`WeakDual.isCompact_polar_of_mem_nhds_of_properSpace`), the equicontinuity predicate `WeakDual.isEquicontinuous` and its polar characterization `WeakDual.isEquicontinuous_iff_subset_polar`, relative weak-$*$ compactness of equicontinuous sets (`WeakDual.isCompact_closure_of_isEquicontinuous`, `WeakDual.isCompact_of_isEquicontinuous`), uniform convergence on compact sets for equicontinuous families (`Equicontinuous.tendstoUniformlyOn_of_isCompact`) and on von Neumann bounded sets in Montel spaces (`MontelSpace.tendstoUniformlyOn_of_isVonNBounded`), weak-$*$ boundedness characterization (`WeakDual.isVonNBounded_weakDual_iff`), and Banach–Steinhaus equicontinuity on barrelled spaces (`BarrelledSpace.isEquicontinuous_of_isVonNBounded_weakDual`).
2. **Canonical bidual evaluation, `SemiReflexiveSpace`, and `ReflexiveSpace`**: the canonical evaluation map `StrongDual.canonicalEval : E →ₗ[𝕜] StrongDual 𝕜 (StrongDual 𝕜 E)`, its injectivity under point separation (`StrongDual.canonicalEval_injective_iff`), continuity on barrelled spaces (`StrongDual.canonicalEvalL`), open-mapping property on locally convex spaces when bijective, and the classes `SemiReflexiveSpace 𝕜 E` and `ReflexiveSpace 𝕜 E` with `SemiReflexiveSpace.bidualEquiv` and `ReflexiveSpace.bidualStrongDualEquiv`.
3. **Strong-dual barrelledness and characterizations**: the strong dual of a semireflexive locally convex space is barrelled (`SemiReflexiveSpace.barrelledSpace_strongDual`); every reflexive locally convex space is barrelled (`ReflexiveSpace.barrelledSpace`); a Hausdorff locally convex space is reflexive iff it is semireflexive and barrelled (`reflexiveSpace_iff_semireflexiveSpace_and_barreled`), iff it is semireflexive and every `β(E', E)`-bounded set is equicontinuous; and a Hausdorff locally convex space is semireflexive iff every von Neumann bounded subset has weakly compact closure (`semiReflexiveSpace_iff_isCompact_closure_toWeakSpace`), identifying `σ(E', E)` with `σ(E', E'')` (`SemiReflexiveSpace.weakDualEquiv`) and `τ(E', E)` with `β(E', E)` (`SemiReflexiveSpace.mackeyTopology_strongDual_eq`).
4. **Permanence, Montel/Hilbert/Banach criteria, and separation witnesses**: closed subspaces and weak spaces of semireflexive spaces are semireflexive; strong duals and closed Fréchet/Banach subspaces of reflexive spaces are reflexive; every Hausdorff barrelled Montel space, Hilbert space, finite-dimensional Hausdorff space, and `ℓᵖ` (`1 < p < ∞`) is reflexive; and explicit witnesses separate barrelled non-semireflexive spaces (`C₀(ℕ, ℝ)`, `ℓ¹(ℕ, ℝ)`) and semireflexive non-barrelled spaces (`(ℓ²(ℕ, ℝ), σ(ℓ², ℓ²))`) from reflexive spaces.

**Main declarations**

- `WeakDual.isCompact_polar_of_mem_nhds_of_properSpace`, `WeakDual.isEquicontinuous`, `WeakDual.isEquicontinuous_iff_subset_polar`, `WeakDual.isCompact_closure_of_isEquicontinuous`, `WeakDual.isCompact_of_isEquicontinuous`, `Equicontinuous.tendstoUniformlyOn_of_isCompact`, `MontelSpace.tendstoUniformlyOn_of_isVonNBounded`, `WeakDual.isVonNBounded_weakDual_iff`, `BarrelledSpace.isEquicontinuous_of_isVonNBounded_weakDual`, `BarrelledSpace.isVonNBounded_strongDual_iff_isEquicontinuous`
- `StrongDual.canonicalEval`, `StrongDual.canonicalEval_apply`, `StrongDual.canonicalEval_injective`, `StrongDual.canonicalEvalL`, `SemiReflexiveSpace`, `SemiReflexiveSpace.bidualEquiv`, `ReflexiveSpace`, `ReflexiveSpace.bidualStrongDualEquiv`
- `SemiReflexiveSpace.barrelledSpace_strongDual`, `SemiReflexiveSpace.barreled_of_semireflexive`, `ReflexiveSpace.barrelledSpace`, `reflexiveSpace_iff_semireflexiveSpace_and_barreled`, `reflexiveSpace_iff_isEquicontinuous_of_isVonNBounded_strongDual`, `SemiReflexiveSpace.isCompact_closure_toWeakSpace`, `semiReflexiveSpace_iff_isCompact_closure_toWeakSpace`, `SemiReflexiveSpace.isCompact_of_isClosed_convex_isVonNBounded`, `SemiReflexiveSpace.weakDualEquiv`, `SemiReflexiveSpace.mackeyTopology_strongDual_eq`
- `SemiReflexiveSpace.submodule_of_isClosed`, `SemiReflexiveSpace.weakSpace`, `ReflexiveSpace.strongDual`, `ReflexiveSpace.of_isMontel`, `ReflexiveSpace.submodule_of_isClosed`, `ReflexiveSpace.of_normedSpace_completeSpace`, `ReflexiveSpace.of_innerProductSpace`, `ReflexiveSpace.of_finiteDimensional`, `ReflexiveSpace.lp_of_one_lt`
- `reflexiveSpace_euclideanSpace_real_fin_two`, `reflexiveSpace_euclideanSpace_complex_fin_two`, `reflexiveSpace_lp_two_real`, `barrelledSpace_c0_real`, `not_semiReflexiveSpace_c0_real`, `not_reflexiveSpace_c0_real`, `barrelledSpace_lp_one_real`, `not_semiReflexiveSpace_lp_one_real`, `not_reflexiveSpace_lp_one_real`, `semiReflexiveSpace_weakSpace_lp_two_real`, `not_reflexiveSpace_weakSpace_lp_two_real`

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for Bourbaki-Alaoglu polar compactness, dual equicontinuity, and duality theory of semireflexive and reflexive locally convex spaces. (74 declarations; Köthe 1983; Jarchow 1981; Dieudonné 1942; Meise & Vogt 1997)

**Sources**: [Bourbaki 2003](https://doi.org/10.1007/978-3-642-61715-7), *Topological Vector Spaces*; [Schaefer 1971](https://doi.org/10.1007/978-1-4684-9928-5), *Topological Vector Spaces*; [Köthe 1983](https://doi.org/10.1007/978-3-642-64988-2), *Topological Vector Spaces I*; [Jarchow 1981](https://doi.org/10.1007/978-3-322-90559-8), *Locally Convex Spaces*; [Dieudonné 1942](https://doi.org/10.24033/asens.895), *La dualité dans les espaces vectoriels topologiques*; [Meise & Vogt 1997](https://doi.org/10.1093/oso/9780198514855.001.0001), *Introduction to Functional Analysis*


### Pták's Closed-Graph Theorem, Barrelled Quadratic Seminorms, and Biorthogonal Projectors

`PaperLib.Analysis.LocallyConvex.RiggedHilbert.PtakClosedGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LocallyConvex/RiggedHilbert/PtakClosedGraph.lean) · 52 public theorems · 7 definitions · 998 lines

This module develops four reusable pillars for locally convex and Hilbert spaces under standard Lean axioms: Hilbert B-completeness (`PaperLib.InnerProductSpace.instPtakSpace`), Pták's closed-graph theorem and injective postcomposition criteria (`PaperLib.LinearMap.continuous_of_isClosed_graph_ptak`, `PaperLib.LinearMap.continuous_of_continuous_comp`), positive-semidefinite quadratic seminorms and their continuity on barrelled spaces (`PaperLib.WeakDual.quadraticSeminorm`, `PaperLib.WeakDual.continuous_quadraticSeminorm`), and finite-rank biorthogonal systems, complementary oblique projectors, and barrelled retracts (`PaperLib.WeakDual.IsBiorthogonal`, `PaperLib.WeakDual.obliqueProj`, `PaperLib.WeakDual.dualObliqueProj`, `PaperLib.BarrelledSpace.of_retract`).

**Main definitions**

- `PaperLib.WeakDual.quadraticSeminorm`: quadratic seminorm `x ↦ √(B x x)` on `E` induced by a positive-semidefinite continuous linear map `B : E →L[ℝ] WeakDual ℝ E`.
- `PaperLib.WeakDual.evalCLM`: pointwise evaluation at `x : E` as a continuous linear functional on `WeakDual 𝕜 E`.
- `PaperLib.WeakDual.IsBiorthogonal`: biorthogonality predicate for a dual family `p : ι → WeakDual 𝕜 E` and a primal family `φ : ι → E`.
- `PaperLib.WeakDual.rankSumDual`, `PaperLib.WeakDual.rankSumPrimal`: finite-rank dual and primal summation operators associated with families in `WeakDual 𝕜 E` and `E`.
- `PaperLib.WeakDual.obliqueProj`, `PaperLib.WeakDual.dualObliqueProj`: primal and dual continuous linear oblique projectors induced by `(p, φ)`.

**Main results**

- `PaperLib.StrongDual.IsAlmostWeakStarClosed.isClosed`, `PaperLib.InnerProductSpace.instPtakSpace`: norm-closedness of almost weak-$*$ closed subsets of `StrongDual 𝕜 E` and Pták B-completeness of Hilbert spaces.
- `PaperLib.LinearMap.continuous_of_isClosed_graph_ptak`, `PaperLib.LinearMap.isClosed_graph_of_continuous_comp`, `PaperLib.LinearMap.continuous_of_continuous_comp`: Pták's closed-graph theorem from a barrelled locally convex space into a Pták space and injective postcomposition criteria.
- `PaperLib.WeakDual.sq_add_apply_le_four_mul`, `PaperLib.WeakDual.abs_add_apply_le_two_mul_sqrt`, `PaperLib.WeakDual.abs_apply_le_sqrt_mul_sqrt`, `PaperLib.WeakDual.quadraticSeminorm_sq`, `PaperLib.WeakDual.quadraticSeminorm_polarization`, `PaperLib.WeakDual.quadraticSeminorm_polarization_of_symm`, `PaperLib.WeakDual.lowerSemicontinuous_quadraticSeminorm`, `PaperLib.WeakDual.continuous_quadraticSeminorm`: Cauchy–Schwarz inequalities, polarization, lower semicontinuity, and barrelled continuity of `PaperLib.WeakDual.quadraticSeminorm`.
- `PaperLib.WeakDual.IsBiorthogonal.linearIndependent_left`, `PaperLib.WeakDual.IsBiorthogonal.linearIndependent_right`, `PaperLib.WeakDual.exists_isBiorthogonal`, `PaperLib.WeakDual.obliqueProj_comp_self`, `PaperLib.WeakDual.dualObliqueProj_comp_self`, `PaperLib.WeakDual.ker_obliqueProj`, `PaperLib.WeakDual.range_obliqueProj`, `PaperLib.WeakDual.isCompl_obliqueProj`, `PaperLib.WeakDual.ker_dualObliqueProj`, `PaperLib.WeakDual.range_dualObliqueProj`, `PaperLib.WeakDual.isCompl_dualObliqueProj`: linear independence, existence of finite biorthogonal families, idempotence, and direct-sum decompositions.
- `PaperLib.BarrelledSpace.of_retract`, `PaperLib.WeakDual.IsBiorthogonal.barrelledSpace_iInf_ker`, `PaperLib.WeakDual.barrelledSpace_iInf_ker_of_linearIndependent`: retract permanence of barrelledness and barrelledness of finite-codimension annihilator subspaces.
- `PaperLib.PtakSpace.not_finiteDimensional_lp_two`, `PaperLib.WeakDual.exists_asymmetric_quadraticSeminorm_eq_norm_euclideanSpace`, `PaperLib.WeakDual.exists_nontrivial_obliqueProj_euclideanSpace`: infinite-dimensional Hilbert `PtakSpace` and finite-dimensional sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Ptak closed-graph continuity via almost weak-star closedness and finite-rank biorthogonal dual approximation theorems. (56 declarations; Pták 1958; Roberts 1966; Melsheimer 1974; Tsekanovskii & Shmul'yan 1977)

**Sources**: [Schaefer 1971](https://doi.org/10.1007/978-1-4684-9928-5), *Topological Vector Spaces*; [Köthe 1983](https://doi.org/10.1007/978-3-642-64988-2), *Topological Vector Spaces I*; [Köthe 1979](https://doi.org/10.1007/978-1-4684-9409-9), *Topological Vector Spaces II*; [Pták 1958](https://doi.org/10.24033/bsmf.1498), *Completeness and the open mapping theorem*; [Roberts 1966](https://doi.org/10.1007/bf01645448), *Rigged Hilbert spaces in quantum mechanics*; [Melsheimer 1974](https://doi.org/10.1063/1.1666769), *Rigged Hilbert space formalism as an extended mathematical formalism for quantum systems. I. General theory*; [Tsekanovskii & Shmul'yan 1977](https://doi.org/10.1070/rm1977v032n05abeh003864), *The theory of bi-extensions of operators on rigged Hilbert spaces. Unbounded operator colligations and characteristic functions*


### Real Schwartz Nuclearity, Montel Structure, and Canonical Gelfand Embeddings

`PaperLib.Analysis.LocallyConvex.RiggedHilbert.RealSchwartz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LocallyConvex/RiggedHilbert/RealSchwartz.lean) · 39 public theorems · 4 definitions · 813 lines

Retract and real-scalar restriction permanence for Schwartz (`IsSchwartzSpace`) and nuclear (`IsNuclearSpace`) locally convex spaces, the Fréchet–Schwartz Montel criterion, nuclear/Schwartz/ Montel/barrelled structure on real Schwartz spaces `𝓢(EuclideanSpace ℝ (Fin d), ℝ)` and `𝓢(ℝ, ℝ)` as well as finite-dimensional `EuclideanSpace ℝ (Fin N)`, weak-star density of separating dual embeddings, and canonical symmetric positive-definite Gelfand embeddings into `WeakDual`. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.StrongDual.precompWeakDualCLM`: weak-star transpose `StrongDual 𝕜 F →L[𝕜] WeakDual 𝕜 E` of a continuous linear map `j : E →L[𝕜] F`.
- `PaperLib.SchwartzMap.integralWeakDualCLM`: canonical integral Gelfand embedding `𝓢(E, ℝ) →L[ℝ] WeakDual ℝ 𝓢(E, ℝ)`.
- `PaperLib.EuclideanSpace.innerWeakDualCLM`: canonical Euclidean Gelfand embedding `EuclideanSpace ℝ (Fin N) →L[ℝ] WeakDual ℝ (EuclideanSpace ℝ (Fin N))`.

**Main results**

- `PaperLib.IsSchwartzSpace.of_retract`, `PaperLib.IsNuclearSpace.of_retract`: permanence of Schwartz and nuclear locally convex spaces under continuous linear retractions `r ∘ i = id`.
- `PaperLib.ContinuousLinearMap.mem_nuclearOperators_restrictScalars_real`, `PaperLib.IsSchwartzSpace.restrictScalars_real`, `PaperLib.IsNuclearSpace.of_restrictScalars_complex`: restriction of scalars from `ℂ` to `ℝ` preserves Banach nuclear operators, Schwartz spaces, and nuclear locally convex spaces.
- `PaperLib.MontelSpace.of_isFrechetSpace_of_isSchwartzSpace`, `PaperLib.MontelSpace.of_isFrechetSpace_of_isNuclearSpace`: every Fréchet–Schwartz (in particular every nuclear Fréchet) space over `[RCLike 𝕜]` is a `MontelSpace`.
- `PaperLib.SchwartzMap.isNuclearSpace_euclidean_real`, `PaperLib.SchwartzMap.isSchwartzSpace_euclidean_real`, `PaperLib.SchwartzMap.montelSpace_real`, `PaperLib.SchwartzMap.barrelledSpace_real`, `PaperLib.SchwartzMap.baireSpace`, `PaperLib.SchwartzMap.instIsNuclearSpaceReal`, `PaperLib.SchwartzMap.instIsSchwartzSpaceReal`, `PaperLib.SchwartzMap.instMontelSpaceReal`, `PaperLib.SchwartzMap.instBaireSpace`: nuclear, Schwartz, Montel, Baire, and barrelled properties of `𝓢(EuclideanSpace ℝ (Fin d), ℝ)`.
- `PaperLib.SchwartzMap.isNuclearSpace_real_line`, `PaperLib.SchwartzMap.isSchwartzSpace_real_line`, `PaperLib.SchwartzMap.montelSpace_real_line`, `PaperLib.SchwartzMap.barrelledSpace_real_line`, `PaperLib.SchwartzMap.instIsNuclearSpaceRealLine`, `PaperLib.SchwartzMap.instIsSchwartzSpaceRealLine`, `PaperLib.SchwartzMap.instMontelSpaceRealLine`, `PaperLib.SchwartzMap.nontrivial_real_euclideanSpace`, `PaperLib.SchwartzMap.nontrivial_real_line`: one-dimensional real Schwartz counterparts on `𝓢(ℝ, ℝ)` and non-vacuity witnesses, together with `PaperLib.EuclideanSpace.instIsNuclearSpace`, `PaperLib.EuclideanSpace.instIsSchwartzSpace`, `PaperLib.EuclideanSpace.instMontelSpace`, `PaperLib.EuclideanSpace.isNuclearSpace_real`, and `PaperLib.EuclideanSpace.montelSpace_real` on `EuclideanSpace ℝ (Fin N)`.
- `PaperLib.WeakDual.denseRange_of_separating`: weak-star density of any separating map into `WeakDual 𝕜 E`.
- `PaperLib.SchwartzMap.integralWeakDualCLM_def`, `PaperLib.SchwartzMap.integralWeakDualCLM_apply`, `PaperLib.SchwartzMap.integralWeakDualCLM_symm`, `PaperLib.SchwartzMap.integralWeakDualCLM_self_eq_norm_toLp_sq`, `PaperLib.SchwartzMap.integralWeakDualCLM_self_nonneg`, `PaperLib.SchwartzMap.integralWeakDualCLM_self_pos`, `PaperLib.SchwartzMap.injective_integralWeakDualCLM`, `PaperLib.SchwartzMap.denseRange_integralWeakDualCLM`, `PaperLib.EuclideanSpace.innerWeakDualCLM_def`, `PaperLib.EuclideanSpace.innerWeakDualCLM_apply`, `PaperLib.EuclideanSpace.innerWeakDualCLM_symm`, `PaperLib.EuclideanSpace.innerWeakDualCLM_self_eq_norm_sq`, `PaperLib.EuclideanSpace.innerWeakDualCLM_self_nonneg`, `PaperLib.EuclideanSpace.innerWeakDualCLM_self_pos`, `PaperLib.EuclideanSpace.injective_innerWeakDualCLM`, `PaperLib.EuclideanSpace.surjective_innerWeakDualCLM`, `PaperLib.EuclideanSpace.denseRange_innerWeakDualCLM`: Gelfand embedding APIs.

**Literature-linked results**

- *theorem, close match* — Inheritance of Schwartz, nuclear, and Montel properties under real scalar restriction and retracts for rigged Hilbert triples. (39 declarations; Madrid 2005; Böhm 1981; Parravicini, Gorini & Sudarshan 1980; Poerschke, Stolz & Weidmann 1989)

**Sources**: [Pietsch 1972](https://doi.org/10.1007/978-3-642-87665-3), *Nuclear Locally Convex Spaces*; [Schaefer & Wolff 1999](https://doi.org/10.1007/978-1-4612-1468-7), *Topological Vector Spaces*; [Schmüdgen 2012](https://doi.org/10.1007/978-94-007-4753-1), *Unbounded Self-adjoint Operators on Hilbert Space*; [Conway 1985](https://doi.org/10.1007/978-1-4757-3828-5), *A Course in Functional Analysis*; [Madrid 2005](https://doi.org/10.1088/0143-0807/26/2/008), *The role of the rigged Hilbert space in quantum mechanics*; [Böhm 1981](https://doi.org/10.1063/1.524871), *Resonance poles and Gamow vectors in the rigged Hilbert space formulation of quantum mechanics*; [Parravicini, Gorini & Sudarshan 1980](https://doi.org/10.1063/1.524655), *Resonances, scattering theory, and rigged Hilbert spaces*; [Poerschke, Stolz & Weidmann 1989](https://doi.org/10.1007/bf01159969), *Expansions in generalized eigenfunctions of selfadjoint operators*


### The Rosenthal Property, Ruess's Theorem, and Nicolescu's Complemented `ℓ¹` Theorem

`PaperLib.Analysis.LocallyConvex.RosenthalProperty` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LocallyConvex/RosenthalProperty.lean) · 17 public theorems · 5 definitions · 1,458 lines

This module develops the locally convex Rosenthal dichotomy, Ruess's theorem (2014), and Nicolescu's theorem (1981) on complemented `ℓ¹`-subsequences in `ℓ¹(ℕ, 𝕜)`:

1. **`LocallyConvex.HasRosenthalProperty`**: a TVS `E` over `𝕜 ∈ {ℝ, ℂ}` has the Rosenthal property if every von Neumann bounded sequence has a weakly Cauchy or `ℓ¹` subsequence (holding for all normed spaces via `LocallyConvex.hasRosenthalProperty_of_normed`).
2. **`ℓ¹`-sequences in convenient spaces**: every `ℓ¹`-sequence in a TVS has bounded range (`lp.IsEllOneSeq.isVonNBounded`), and in a Hausdorff locally convex convenient space its closed span is isomorphic to `ℓ¹(ℕ, 𝕜)` via `LocallyConvex.lpOneFamilyCLM` (`lp.IsEllOneSeq.submodule_eq_top_of_convenientSpace`, `lp.IsEllOneSeq.onto_of_convenientSpace`).
3. **Ruess's theorem (2014)**: a Hausdorff locally convex convenient (or locally complete) space whose separable bounded subsets are metrizable satisfies `LocallyConvex.HasRosenthalProperty 𝕜 E` and `S = ⊤`.
4. **Nicolescu's theorem (1981)**: every bounded subset of `ℓ¹(ℕ, 𝕜)` without compact closure contains an `ℓ¹`-sequence whose closed span is complemented in `ℓ¹(ℕ, 𝕜)`.
5. **`[Nontrivial]` witnesses** on `EuclideanSpace ℝ (Fin 2)`, `ℕ → ℝ`, `WeakSpace ℝ ℓ¹`, `LocallyConvex.finitelySupportedLpOne ℝ ℕ`, and `Metric.sphere (0 : lp _ 1) 1`.

**Main declarations**

- `LocallyConvex.HasRosenthalProperty`, `LocallyConvex.hasRosenthalProperty_def`, `LocallyConvex.hasRosenthalProperty_iff`, `LocallyConvex.hasRosenthalProperty_of_normed`
- `lp.IsEllOneSeq.isVonNBounded`, `lp.IsEllOneSeq.submodule_eq_top_of_convenientSpace`, `lp.IsEllOneSeq.onto_of_convenientSpace`
- `LocallyConvex.HasRosenthalProperty.of_convenientSpace_of_metrizable`, `LocallyConvex.HasRosenthalProperty.of_isLocallyComplete_of_metrizable`, `LocallyConvex.ruess_rosenthalProperty_of_convenientSpace`, `LocallyConvex.ruess_rosenthalProperty_of_isLocallyComplete`
- `lp.exists_isEllOneSeq_complemented_of_not_isCompact_closure`
- `LocallyConvex.hasRosenthalProperty_euclideanSpace_fin_two`, `LocallyConvex.hasRosenthalProperty_pi_nat_real`, `LocallyConvex.not_hasRosenthalProperty_weakSpace_lp_one`, `LocallyConvex.finitelySupportedLpOne_isEllOneSeq_ne_top`, `lp.not_isCompact_unitSphere`, `lp.nicolescu_witness_lp_one_sphere`

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for the locally convex Rosenthal ell^1-dichotomy, convenient-space extensions, and complemented ell^1-subsequences in ell^1. (17 declarations; Rosenthal 1974; Komisarchik & Megrelishvili 2023; Kriegl & Michor 1997)

**Sources**: [Diestel 1984](https://doi.org/10.1007/978-1-4612-5200-9), *Sequences and Series in Banach Spaces*; [Albiac & Kalton 2016](https://doi.org/10.1007/978-3-319-31557-7), *Topics in Banach Space Theory*; [Rosenthal 1974](https://doi.org/10.1073/pnas.71.6.2411), *A Characterization of Banach Spaces Containing l_1*; [Komisarchik & Megrelishvili 2023](https://doi.org/10.1007/s13398-023-01418-6), *Tameness and Rosenthal type locally convex spaces*; [Kriegl & Michor 1997](https://doi.org/10.1090/surv/053), *The Convenient Setting of Global Analysis*


### Locally Bounded Maps, the SCBS Property, and the Djakov–Yurdakul–Zakharyuta Theorem

`PaperLib.Analysis.LocallyConvex.SCBS` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LocallyConvex/SCBS.lean) · 33 public theorems · 3 definitions · 730 lines

This module develops locally bounded linear operators between topological vector spaces, the Djakov–Yurdakul–Zakharyuta smallness up to a complemented Banach subspace property (`HasSCBS`), and the Neumann-series invertibility theorem for `1 - π_F T i_F` on a Banach-complemented subspace under a locally bounded operator.

**Main declarations**

- `IsLocallyBoundedMap`, `isLocallyBoundedMap_def`, `isLocallyBoundedMap_iff`: maps sending a neighborhood of `0` into a von Neumann bounded set.
- `IsLocallyBoundedMap.continuous`, `IsLocallyBoundedMap.toContinuousLinearMap`, `IsLocallyBoundedMap.comp`, `ContinuousLinearMap.comp_isLocallyBoundedMap`, `IsLocallyBoundedMap.add`, `IsLocallyBoundedMap.smul`, `ContinuousLinearMap.isLocallyBoundedMap_of_isNormableSpace`, `not_isLocallyBoundedMap_id_pi_nat`: continuity, ideal/linear closure, normable sufficiency, and a non-normable Fréchet separation witness on `ℕ → 𝕜`.
- `HasSCBS`, `hasSCBS_iff`, `HasSCBS.exists_banach_compl_ball`, `HasSCBS.exists_banach_compl_closedBall`, `HasSCBS.exists_banach_compl_smul_closedBall`, `hasSCBS_of_withSeminorms_directed`, `hasSCBS_of_withSeminorms_monotone`, `hasSCBS_iff_withSeminorms_ball`, `hasSCBS_iff_withSeminorms_closedBall`: SCBS property and directed seminorm characterizations.
- `HasSCBS.of_continuousLinearEquiv`, `ContinuousLinearEquiv.hasSCBS_iff`, `HasSCBS.of_complete_normedSpace`, `CompleteSpace.of_normedSpace_hasSCBS`, `hasSCBS_euclideanSpace_fin_two`, `not_hasSCBS_finiteSupportL2`: topological invariance, Banach/normed equivalence with completeness, and nontrivial separation witnesses.
- `HasSCBS.exists_banach_complement_isUnit_sub`, `HasSCBS.exists_banach_complement_isUnit_sub_clm`: Djakov–Yurdakul–Zakharyuta Neumann-series complemented-automorphism theorem.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for locally bounded linear maps between topological vector spaces, smallness up to a complemented Banach subspace, and Neumann-series invertibility. (33 declarations; Pietsch 1972; Bellenot & Dubinsky 1982; Reinov 1982; Köthe 1979)

**Sources**: [Meise & Vogt 1997](https://doi.org/10.1093/oso/9780198514855.001.0001), *Introduction to Functional Analysis*; [Jarchow 1981](https://doi.org/10.1007/978-3-322-90559-8), *Locally Convex Spaces*; [Pietsch 1972](https://doi.org/10.1007/978-3-642-87665-3), *Nuclear Locally Convex Spaces*; [Bellenot & Dubinsky 1982](https://doi.org/10.1090/s0002-9947-1982-0667161-4), *Fréchet spaces with nuclear Köthe quotients*; [Reinov 1982](https://doi.org/10.1002/mana.19821090112), *Approximation properties of order p and the existence of non-p-nuclear operators with p-nuclear second adjoints*; [Köthe 1979](https://doi.org/10.1007/978-1-4684-9409-9), *Topological Vector Spaces II*


### Completeness, Strong Dual Equivalence, Semi-Reflexivity, and Mazur Spaces on Saks Spaces

`PaperLib.Analysis.LocallyConvex.SaksCompleteness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LocallyConvex/SaksCompleteness.lean) · 32 public theorems · 10 definitions · 1,402 lines

For a Saks space `S = (X, ‖·‖, τ)` over `𝕜` (`[RCLike 𝕜]`) with mixed topology `S.mixedTopology` (`γ[‖·‖, τ]`), we formalize:

- **Cooper's completeness and sequential completeness criteria**: `S.Mixed` is complete (resp. sequentially complete) iff `Metric.closedBall (0 : X) 1` is complete (resp. sequentially complete) in `S.Coarse`; in particular, `τ`-compactness of the closed unit ball implies `CompleteSpace S.Mixed`.
- **Strong dual norm equivalence (Cooper I.1.18)**: `StrongDualB 𝕜 S.Mixed` is topologically `𝕜`-linearly isomorphic to `StrongDual 𝕜 S.Mixed` and to the closed subspace `LinearMap.range S.mixedDualToNormDual.toLinearMap` of `StrongDual 𝕜 X`, so `StrongDual 𝕜 S.Mixed` is complete.
- **Cooper's semi-reflexivity and C-sequentiality criteria**: `S.Mixed` is semi-reflexive iff the closed unit ball is weakly compact in `S.Mixed` (equivalently in `S.Coarse`), and `S.Mixed` is C-sequential whenever `𝓝 0` restricted to the closed unit ball in `S.coarseTopology` is countably generated (in particular whenever `S.Coarse` is first-countable).
- **Wilansky–Cooper Mazur characterization (`X°`) and barrelled collapse**: defining `S.seqContDual : Submodule 𝕜 (StrongDual 𝕜 X)` of norm-continuous functionals sequentially `τ`-continuous on norm-bounded sets, `IsMazurSpace 𝕜 S.Mixed` holds iff `LinearMap.range S.mixedDualToNormDual.toLinearMap = S.seqContDual`; moreover, barrelledness of `S.Mixed` (or `S.Coarse`) collapses the corresponding topology to the Banach norm topology.
- **Non-degenerate `ℓ^∞` benchmark witnesses**: verifying all positive and negative separation phenomena on `ellInftyPointwiseSaks`.

**Main declarations**

- `LocallyConvex.SaksSpace.completeSpace_mixed_iff_isComplete_closedBall`, `LocallyConvex.SaksSpace.isSeqComplete_mixed_iff_isSeqCompleteSet_closedBall`, `LocallyConvex.SaksSpace.completeSpace_mixed_of_isCompact_closedBall_coarse`.
- `LocallyConvex.SaksSpace.boundedPolarSeminorm_closedBall_eq_norm_mixedDualToNormDual`, `LocallyConvex.SaksSpace.strongDualBMixedToNormDual`, `LocallyConvex.SaksSpace.strongDualBMixedEquivRange`, `LocallyConvex.SaksSpace.strongDualMixedEquivRange`, `LocallyConvex.SaksSpace.strongDualMixedEquivStrongDualB`, `LocallyConvex.SaksSpace.strongDualB_mixed_topology_eq_induced_norm`, `LocallyConvex.SaksSpace.completeSpace_strongDual_mixed`.
- `LocallyConvex.SaksSpace.isSemiReflexive_mixed_iff_weak_compact_closedBall`, `LocallyConvex.SaksSpace.isSemiReflexive_mixed_iff_weakCoarse_compact_closedBall`, `LocallyConvex.SaksSpace.isCSequential_mixed_of_isCountablyGenerated_nhds_zero_closedBall`, `LocallyConvex.SaksSpace.seqContDual`, `LocallyConvex.SaksSpace.isMazurSpace_mixed_iff_range_eq_seqContDual`, `LocallyConvex.SaksSpace.mixedTopology_eq_norm_of_barrelledSpace`.
- `LocallyConvex.ellInftyPointwiseSaks`, `LocallyConvex.ellInftyPointwiseSaks_witnesses`, `LocallyConvex.ellInftyPointwiseSaks_dual_witnesses`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for completeness and sequential completeness criteria for mixed topologies on Saks spaces, strong dual identifications, semi-reflexivity, and Mazur properties. (32 declarations; Wiweger 1961; Orlicz 1955; Wilansky 1981; Snipes 1973)

**Sources**: [Jarchow 1981](https://doi.org/10.1007/978-3-322-90559-8), *Locally Convex Spaces*; [Schaefer & Wolff 1999](https://doi.org/10.1007/978-1-4612-1468-7), *Topological Vector Spaces*; [Wiweger 1961](https://doi.org/10.4064/sm-20-1-47-68), *Linear spaces with mixed topology*; [Orlicz 1955](https://doi.org/10.4064/sm-15-1-1-25), *Linear operations in Saks spaces (II)*; [Wilansky 1981](https://doi.org/10.1155/s0161171281000021), *Mazur spaces*; [Snipes 1973](https://doi.org/10.1007/bf01433457), *C-sequential and S-bornological topological vector spaces*


### Sequential Completeness, Semi-Reflexivity, C-Sequential Spaces, and Mazur Spaces

`PaperLib.Analysis.LocallyConvex.SemiReflexive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LocallyConvex/SemiReflexive.lean) · 47 public theorems · 13 definitions · 843 lines

Flags: 1 formalization caveat

For uniform and locally convex spaces over `𝕜` (`[RCLike 𝕜]`), we develop sequential completeness (`LocallyConvex.IsSeqCompleteSet`, `LocallyConvex.IsSeqComplete`), the strong dual `β(E', E)` (`LocallyConvex.StrongDualB`), semi-reflexivity (`LocallyConvex.IsSemiReflexive`) and the Bourbaki–Meise–Vogt theorem, C-sequential and Mazur spaces (`LocallyConvex.IsCSequential`, `LocallyConvex.IsMazurSpace`), the Wilansky–Kalton theorem on `MackeySpace`, and concrete separation witnesses under standard Lean axioms.

**Main declarations**

- `LocallyConvex.IsSeqCompleteSet`, `LocallyConvex.IsSeqComplete`, `LocallyConvex.StrongDualB`, `LocallyConvex.boundedPolarSeminorm`, `LocallyConvex.IsSemiReflexive`, `LocallyConvex.isSemiReflexive_iff_weakCompact_bounded`, `LocallyConvex.strongDualBEquivNormed`.
- `LocallyConvex.IsSeqOpen`, `LocallyConvex.IsSeqContinuous`, `LocallyConvex.IsCSequential`, `LocallyConvex.isCSequential_iff_forall_seminorm`, `LocallyConvex.IsMazurSpace`, `LocallyConvex.MackeySpace.isCSequential_iff_isMazurSpace`, and separation witnesses.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for sequential completeness, strong duals beta(E', E), semi-reflexivity, C-sequential spaces, and Mazur spaces in locally convex duality. (47 declarations; Snipes 1973; Wilansky 1981; Jarchow 1981; Kąkol, Kubiś & López-Pellicer 2011)

**Sources**: [Bourbaki 2003](https://doi.org/10.1007/978-3-642-61715-7), *Topological Vector Spaces*; [Köthe 1983](https://doi.org/10.1007/978-3-642-64988-2), *Topological Vector Spaces I*; [Snipes 1973](https://doi.org/10.1007/bf01433457), *C-sequential and S-bornological topological vector spaces*; [Wilansky 1981](https://doi.org/10.1155/s0161171281000021), *Mazur spaces*; [Jarchow 1981](https://doi.org/10.1007/978-3-322-90559-8), *Locally Convex Spaces*; [Kąkol, Kubiś & López-Pellicer 2011](https://doi.org/10.1007/978-1-4614-0529-0), *Descriptive Topology in Selected Topics of Functional Analysis*


### Countable Summability and Weak Integrals in Sequentially Complete Locally Convex Spaces

`PaperLib.Analysis.LocallyConvex.SeqCompleteIntegral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LocallyConvex/SeqCompleteIntegral.lean) · 22 public theorems · 1 definitions · 931 lines

This module extends the weak Riemann, contour, and circle integral API of `PaperLib.Analysis.LocallyConvex.NuclearLF.SecC_5_3.WeakIntegral` from quasi-complete spaces (`QuasiCompleteSpace ℂ E`) to arbitrary sequentially complete Hausdorff locally convex complex spaces (`SeqCompleteSpace E`), and establishes countable seminorm summability together with dominated term-by-term scalar circle integration.

**Main results**

- `WithSeminorms.summable_of_countable_of_seminorm`: in a sequentially complete space defined by a family of seminorms, every countable series that is summable in every seminorm is unconditionally summable.
- `LocallyConvex.summable_of_countable_of_continuous_seminorm`: countable seminorm summability for sequentially complete locally convex complex vector spaces.
- `LocallyConvex.exists_weak_intervalIntegral_of_seqComplete`, `LocallyConvex.map_lcsIntervalIntegral_of_seqComplete`, `LocallyConvex.seminorm_lcsIntervalIntegral_le_of_seqComplete`: existence, weak characterization, linearity, and seminorm estimates for `LocallyConvex.lcsIntervalIntegral` under `[SeqCompleteSpace E]`.
- `LocallyConvex.exists_weak_contourIntegral_of_seqComplete`, `LocallyConvex.map_lcsContourIntegral_of_seqComplete`, `LocallyConvex.map_lcsContourIntegral_circleMap_of_seqComplete`, `LocallyConvex.seminorm_lcsContourIntegral_circleMap_le_of_seqComplete`, `LocallyConvex.lcsContourIntegral_circleMap_eq_lcsCircleIntegral`: existence, weak characterization, linearity, and seminorm estimates for `LocallyConvex.lcsContourIntegral` and circle contour integrals under `[SeqCompleteSpace E]`.
- `Complex.circleIntegral_tsum_of_norm_bound`: dominated term-by-term integration of countable series along circles in `ℂ`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for countable summability and weak Riemann, contour, and circle integrals valued in sequentially complete Hausdorff complex locally convex spaces. (22 declarations; Dineen 1999; Jarchow 1981; Bourbaki 2003)

**Sources**: [Kriegl & Michor 1997](https://doi.org/10.1090/surv/053), *The Convenient Setting of Global Analysis*; [Bogachev & Smolyanov 2017](https://doi.org/10.1007/978-3-319-57117-1), *Topological Vector Spaces and Their Applications*; [Dineen 1999](https://doi.org/10.1007/978-1-4471-0869-6), *Complex Analysis on Infinite Dimensional Spaces*; [Jarchow 1981](https://doi.org/10.1007/978-3-322-90559-8), *Locally Convex Spaces*; [Bourbaki 2003](https://doi.org/10.1007/978-3-642-61715-7), *Topological Vector Spaces*


### Mackey Convergence Condition, Strictly Barrelled Spaces, and Sequential Webs

`PaperLib.Analysis.LocallyConvex.SequentialWeb` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LocallyConvex/SequentialWeb.lean) · 14 public theorems · 16 definitions · 745 lines

This module formalizes Robertson webs, tight (strict) webs, De Wilde réseaux webs, strict réseaux, the Mackey convergence condition, strictly barrelled spaces, and Gilsdorf's sequential webs, including Gilsdorf's characterization of sequential webs via strict webs, local completeness, and Mackey convergence (`HasSequentialWeb.of_tightWeb_of_convenientSpace_of_mackeyConvergence`).

**Main declarations**

- `HasMackeyConvergenceCondition`: spaces in which every null sequence is Mackey null.
- `RobertsonWeb`, `RobertsonWeb.strand`, `RobertsonWeb.IsOrdered`, `RobertsonWeb.IsTypeC`, `RobertsonWeb.IsTight`, `RobertsonWeb.IsCompatible`, `RobertsonWeb.IsSequential`, `HasSequentialWeb`, `StrictlyBarrelledSpace`: Robertson webs, tight/compatible/sequential webs, and strictly barrelled spaces.
- `ReseauWeb`, `ReseauWeb.strand`, `ReseauWeb.IsOrdered`, `ReseauWeb.IsTypeC`, `ReseauWeb.IsStrict`: De Wilde réseaux webs and strict réseaux.
- `RobertsonWeb.IsTight.isCompatible`, `HasMackeyConvergenceCondition.of_hasSequentialWeb`, `RobertsonWeb.isSequential_of_isTight`, `HasSequentialWeb.of_tightWeb_of_convenientSpace_of_mackeyConvergence`: Gilsdorf's necessary and sufficient conditions for sequential webs.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for Robertson webs, tight webs, De Wilde réseaux, the Mackey convergence condition, strictly barrelled spaces, and sequential webs. (14 declarations; Gilsdorf 1991; Valdivia 1987; Wengenroth 2003)

**Sources**: [Kąkol, Kubiś & López-Pellicer 2011](https://doi.org/10.1007/978-1-4614-0529-0), *Descriptive Topology in Selected Topics of Functional Analysis*; [Husain 1965](https://doi.org/10.1007/978-3-322-96210-2), *The Open Mapping and Closed Graph Theorems in Topological Vector Spaces*; [Gilsdorf 1991](https://doi.org/10.1155/s0161171291000029), *Mackey convergence and quasi-sequentially webbed spaces*; [Valdivia 1987](https://doi.org/10.1112/jlms/s2-35.1.149), *Quasi-LB-Spaces*; [Wengenroth 2003](https://doi.org/10.1007/b80165), *Derived Functors in Functional Analysis*


### Constructions and Permanence Properties for Sequential and Tight Webs

`PaperLib.Analysis.LocallyConvex.SequentialWebConstructions` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LocallyConvex/SequentialWebConstructions.lean) · 15 public theorems · 8 definitions · 915 lines

This module provides first-countable and sequentially retractive inductive-limit constructions of sequential Robertson webs (`RobertsonWeb.ofFirstCountableTopology`, `RobertsonWeb.ofSeqRetractiveInductive`), and subspace and finite/countable product permanence for sequential and tight webs (`RobertsonWeb.comapSubmodule_isTight`, `HasSequentialWeb.submodule`, `HasSequentialWeb.prod`, `HasSequentialWeb.pi_fintype`, `RobertsonWeb.piNat_isTight`).

**Main declarations**

- `RobertsonWeb.ofFirstCountableTopology`, `HasSequentialWeb.of_firstCountableTopology`: sequential webs on first-countable locally convex spaces.
- `IsSeqRetractiveInductive`, `RobertsonWeb.ofSeqRetractiveInductive`, `HasSequentialWeb.of_seqRetractiveInductive`: Gilsdorf's Proposition 9 (`[TG, Prop. 9, p. 476]`) for sequentially retractive inductive limits.
- `RobertsonWeb.comapSubmodule`, `RobertsonWeb.comapSubmodule_isTight`, `HasSequentialWeb.submodule`: subspace permanence for tight and sequential webs.
- `RobertsonWeb.prod`, `HasSequentialWeb.prod`, `HasSequentialWeb.pi_fintype`, `RobertsonWeb.piNat`, `RobertsonWeb.piNat_isTight`: finite and countable product permanence (`[WR, Prop. 5, p. 720]`).

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for first-countable and sequentially retractive inductive-limit constructions and subspace/product permanence for sequential and tight Robertson webs. (15 declarations; Gilsdorf 1991; Bosch & Kučera 2002; Frerick, Kunkle & Wengenroth 2003)

**Sources**: [Kąkol, Kubiś & López-Pellicer 2011](https://doi.org/10.1007/978-1-4614-0529-0), *Descriptive Topology in Selected Topics of Functional Analysis*; [Wengenroth 2003](https://doi.org/10.1007/b80165), *Derived Functors in Functional Analysis*; [Gilsdorf 1991](https://doi.org/10.1155/s0161171291000029), *Mackey convergence and quasi-sequentially webbed spaces*; [Bosch & Kučera 2002](https://doi.org/10.1023/a:1021726628164), *Sequential completeness and regularity of inductive limits of webbed spaces*; [Frerick, Kunkle & Wengenroth 2003](https://doi.org/10.4064/sm158-2-2), *The projective limit functor for spectra of webbed spaces*


### Compactness, Factoring, and Sequential Convergence in Silva Spaces

`PaperLib.Analysis.LocallyConvex.SilvaSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LocallyConvex/SilvaSpace.lean) · 16 public theorems · 3 definitions · 707 lines

Let $B_0 \xrightarrow{T_0} B_1 \xrightarrow{T_1} B_2 \to \cdots$ be a sequence of normed spaces over $\mathbb{K} \in \{\mathbb{R}, \mathbb{C}\}$ with compact (or weakly compact) linear bonding maps $T_n \colon B_n \to B_{n+1}$, and let $L$ be an inductive limit of the spectrum via compatible continuous injective linear maps $\iota_n \colon B_n \to L$ ($\iota_{n+1} \circ T_n = \iota_n$) covering $L$, with separating continuous dual and the final functional property (every linear functional $\psi \colon L \to \mathbb{K}$ with all $\psi \circ \iota_n$ continuous is continuous). Such spaces are known as *Silva spaces*, *DFS spaces*, or *$(LN^\ast)$ spaces*.

**Main declarations**

- `LocallyConvex.isVonNBounded_weakSpace_iff_exists_subset_image_closedBall`, `LocallyConvex.isVonNBounded_weakSpace_iff_isVonNBounded`: weak regularity of weakly compact inductive limits.
- `LocallyConvex.isCompact_weakSpace_iff_exists_isCompact_step`, `LocallyConvex.isCompact_iff_exists_isCompact_step`, `LocallyConvex.isCompact_weakSpace_iff_isCompact`: step characterization and weak/strong coincidence of compact sets in Silva spaces.
- `LocallyConvex.continuousOn_weakSpace_of_isCompact_factors`, `LocallyConvex.continuousOn_of_isCompact_factors`, `LocallyConvex.continuous_weakSpace_of_compact_factors`, `LocallyConvex.continuous_of_compact_factors`, `LocallyConvex.continuousOn_weakSpace_iff_continuousOn`, `LocallyConvex.continuous_weakSpace_iff_continuous`: factoring and weak/strong equivalence of continuous maps on compact domains.
- `LocallyConvex.tendsto_weakSpace_iff_exists_tendsto_step`, `LocallyConvex.tendsto_iff_exists_tendsto_step`, `LocallyConvex.tendsto_weakSpace_iff_tendsto`: step lifting and weak-to-strong equivalence of sequential convergence in Silva spaces.
- `LocallyConvex.exists_infiniteDimensional_compactInductiveLimit`, `LocallyConvex.sharpness_noncompact_lp_two`: infinite-dimensional non-vacuity and sharpness witnesses over $\mathbb{K} \in \{\mathbb{R}, \mathbb{C}\}$.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for compactness, weak-versus-strong boundedness, step factoring, and sequential convergence in Silva spaces (inductive limits with compact bonding maps). (16 declarations; Komatsu 1967; Cooper 1969; Wengenroth 2003)

**Sources**: [Meise & Vogt 1997](https://doi.org/10.1093/oso/9780198514855.001.0001), *Introduction to Functional Analysis*; [Köthe 1983](https://doi.org/10.1007/978-3-642-64988-2), *Topological Vector Spaces I*; [Komatsu 1967](https://doi.org/10.2969/jmsj/01930366), *Projective and injective limits of weakly compact sequences of locally convex spaces*; [Cooper 1969](https://doi.org/10.1007/bf01350706), *On a generalisation of Silva spaces*; [Wengenroth 2003](https://doi.org/10.1007/b80165), *Derived Functors in Functional Analysis*


### Smooth Linear Differential Operators, Formal Adjoints, and Weak Hypoellipticity

`PaperLib.Analysis.LocallyConvex.SmoothDiffOp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LocallyConvex/SmoothDiffOp.lean) · 22 public theorems · 11 definitions · 583 lines

This module defines smooth-coefficient linear differential operators on open subsets $\Omega \subseteq \mathbb{R}^n$, their formal adjoints on test functions $\mathcal{D}(\Omega, F)$, integration-by-parts duality, weak solutions, weak hypoellipticity, the smooth classical solution kernel $\mathscr{H}(\Omega, P)$, and the fundamental lemma of the calculus of variations on $\Omega$.

**Main declarations**

- `MeasureTheory.coordIteratedDeriv`, `MeasureTheory.contDiffOn_coordIteratedDeriv`, `MeasureTheory.coordIteratedDeriv_congr_on`: iterated coordinate partial derivatives.
- `MeasureTheory.SmoothLinearDiffOp`, `MeasureTheory.SmoothLinearDiffOp.apply`, `MeasureTheory.SmoothLinearDiffOp.formalAdjoint`, `MeasureTheory.SmoothLinearDiffOp.integral_inner_apply_eq_integral_inner_formalAdjoint`: smooth-coefficient linear differential operators, formal adjoints, and duality.
- `MeasureTheory.IsWeakSolution`, `MeasureTheory.IsWeaklyHypoelliptic`, `MeasureTheory.hypoellipticKernel`: weak solutions, weak hypoellipticity, and smooth kernel.
- `MeasureTheory.ae_eq_zero_of_locallyIntegrableOn_of_forall_integral_inner_eq_zero`, `MeasureTheory.eq_zero_on_of_continuousOn_of_forall_integral_inner_eq_zero`: fundamental lemma of the calculus of variations against test functions.
- `MeasureTheory.SmoothLinearDiffOp.id`, `MeasureTheory.SmoothLinearDiffOp.formalAdjoint_id`, `MeasureTheory.SmoothLinearDiffOp.deriv1D`, `MeasureTheory.SmoothLinearDiffOp.formalAdjoint_deriv1D_apply`: identity and 1D derivative operators and their formal adjoint formulas.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for smooth-coefficient linear differential operators on open subsets of R^n, formal adjoints on test functions, weak solutions, and weak hypoellipticity. (22 declarations; Hörmander 2005; Hörmander 1967; Brezis 2010)

**Sources**: [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Trèves 1967](https://doi.org/10.1007/978-3-642-87371-3), *Locally Convex Spaces and Linear Partial Differential Equations*; [Hörmander 2005](https://doi.org/10.1007/b138375), *The Analysis of Linear Partial Differential Operators II*; [Hörmander 1967](https://doi.org/10.1007/bf02392081), *Hypoelliptic second order differential equations*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*


### Stereotype Algebras, Nilpotent Jet Extensions, and Envelope Test Classes

`PaperLib.Analysis.LocallyConvex.StereotypeAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LocallyConvex/StereotypeAlgebra.lean) · 36 public theorems · 21 definitions · 1,057 lines

A topological algebra `A` over `𝕜` (`[RCLike 𝕜]`) is a **stereotype algebra** (`Stereotype.IsStereotypeAlgebra 𝕜 A`) if its underlying topological vector space is a stereotype space (`Stereotype.IsStereotypeSpace 𝕜 A`) and its multiplication is hypocontinuous with respect to totally bounded subsets (`Stereotype.HasStereotypeMul A`): for every zero neighborhood `U ∈ 𝓝 0` and every totally bounded subset `S`, there exists `V ∈ 𝓝 0` such that `V * S ⊆ U` and `S * V ⊆ U`.

**Main declarations**

- `Stereotype.HasStereotypeMul`, `Stereotype.HasStereotypeMul.of_complete_continuousMul`, `Stereotype.HasStereotypeMul.of_finiteDimensional`, `Stereotype.continuous_mul_left_of_hasStereotypeMul`, `Stereotype.continuous_mul_right_of_hasStereotypeMul`, `Stereotype.instHasStereotypeMulProd`, `Stereotype.instHasStereotypeMulPi`: totally-bounded hypocontinuous multiplication, automatic validity on complete topological rings and Hausdorff finite-dimensional algebras, separate continuity, and product permanence.
- `Stereotype.IsStereotypeAlgebra`, `Stereotype.IsInvolutiveStereotypeAlgebra`, `Stereotype.instIsInvolutiveStereotypeAlgebraSelf`, `Stereotype.instIsInvolutiveStereotypeAlgebraProd`, `Stereotype.instIsInvolutiveStereotypeAlgebraPi`, `Stereotype.instIsInvolutiveStereotypeAlgebraMatrix`, `Stereotype.exists_noncomm_involutiveStereotypeAlgebra`: stereotype and involutive stereotype algebra classes with scalar, product, finite-function, and noncommutative matrix instances.
- `Stereotype.JetMultiIndex`, `Stereotype.NilpotentJetAlgebra`, `Stereotype.NilpotentJetAlgebra.constantStarAlgHom`, `Stereotype.NilpotentJetAlgebra.augmentationStarAlgHom`, `Stereotype.NilpotentJetAlgebra.generator`, `Stereotype.NilpotentJetAlgebra.isSelfAdjoint_generator`, `Stereotype.NilpotentJetAlgebra.generator_comm`, `Stereotype.NilpotentJetAlgebra.generator_pow_succ_eq_zero`: the truncated jet `⋆`-algebra `B[m]` with self-adjoint central nilpotent generators.
- `Stereotype.StereotypeAlgCat`, `Stereotype.InvStereotypeAlgCat`, `Stereotype.StereotypeAlgCat.denseMorphisms`, `Stereotype.InvStereotypeAlgCat.denseMorphisms`, `Stereotype.InvStereotypeAlgCat.cstarTestMorphisms`, `Stereotype.InvStereotypeAlgCat.smoothJetTestMorphisms`: bundled categories, dense extension morphisms, and continuous (`C⋆`) / smooth (`C⋆[m]`) envelope test classes.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for stereotype algebras, hypocontinuous multiplication on totally bounded sets, nilpotent jet extensions, and involutive stereotype algebra test classes. (36 declarations; Akbarov 2003; Akbarov 2000; Pirkovskii 2008)

**Sources**: [Helemskii 1993](https://doi.org/10.1093/oso/9780198535782.001.0001), *Banach and Locally Convex Algebras*; [Fragoulopoulou 2005](https://doi.org/10.1016/s0304-0208(05)x8023-9), *Topological Algebras with Involution*; [Akbarov 2003](https://doi.org/10.1023/a:1020929201133), *Pontryagin Duality in the Theory of Topological Vector Spaces and in Topological Algebra*; [Akbarov 2000](https://doi.org/10.1007/bf02467068), *Absolute homology theory of stereotype algebras*; [Pirkovskii 2008](https://doi.org/10.1090/s0077-1554-08-00169-6), *Arens–Michael envelopes, homological epimorphisms, and relatively quasi-free algebras*


### Stereotype Dual Spaces, Biduality, and the Self-Dual Category of Stereotype Spaces

`PaperLib.Analysis.LocallyConvex.StereotypeSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LocallyConvex/StereotypeSpace.lean) · 57 public theorems · 19 definitions · 918 lines

For a topological vector space `X` over `𝕜` (`[RCLike 𝕜]`), the **stereotype dual** `Stereotype.Dual 𝕜 X` is the space of continuous `𝕜`-linear functionals `X →L[𝕜] 𝕜` endowed with the topology of uniform convergence on totally bounded subsets of `X`. A space `X` is a **stereotype space** (`Stereotype.IsStereotypeSpace 𝕜 X`) if the canonical evaluation map `x ↦ (f ↦ f x)` lifts to a topological linear isomorphism `X ≃L[𝕜] Dual 𝕜 (Dual 𝕜 X)`.

**Main declarations**

- `Stereotype.totallyBoundedSets`: the bornology-like family of totally bounded subsets of a topological additive group `X` (with respect to its canonical right uniformity), together with covering, directedness, von Neumann boundedness, and continuous-linear image stability.
- `Stereotype.Dual`, `Stereotype.Dual.toUniformCLMEquiv`, `Stereotype.Dual.map`, `Stereotype.Dual.congr`: the stereotype dual `X⋆`, its locally convex Hausdorff topological module structure, and contravariant functoriality.
- `Stereotype.polar`, `Stereotype.prepolar`: polar and prepolar operations between `X` and `Dual 𝕜 X`, with union-to-intersection, scalar-inversion, convexity, balancedness, and closedness laws.
- `Stereotype.evalDual`, `Stereotype.evalLinear`, `Stereotype.IsStereotypeSpace`, `Stereotype.bidualEquiv`, `Stereotype.dualProdEquiv`, `Stereotype.dualPiEquiv`: canonical evaluation into the stereotype bidual, the stereotype space class, automatic Hausdorffness and local convexity, reflexivity of `Dual 𝕜 X`, ground-field instance `IsStereotypeSpace 𝕜 𝕜`, stability under continuous linear equivalences, binary products, finite products, and all finite-dimensional Hausdorff topological vector spaces.
- `Stereotype.StereotypeCat`, `Stereotype.dualFunctor`, `Stereotype.dualityEquivalence`: the bundled category `Ste_𝕜` of stereotype spaces and its contravariant Pontryagin-type self-duality `(StereotypeCat 𝕜)ᵒᵖ ≌ StereotypeCat 𝕜`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for stereotype duals equipped with uniform convergence on totally bounded sets, biduality reflexivity, and the self-dual category of stereotype spaces. (57 declarations; Akbarov 2003; Akbarov 2000; Akbarov 1995)

**Sources**: [Bogachev & Smolyanov 2017](https://doi.org/10.1007/978-3-319-57117-1), *Topological Vector Spaces and Their Applications*; [Jarchow 1981](https://doi.org/10.1007/978-3-322-90559-8), *Locally Convex Spaces*; [Akbarov 2003](https://doi.org/10.1023/a:1020929201133), *Pontryagin Duality in the Theory of Topological Vector Spaces and in Topological Algebra*; [Akbarov 2000](https://doi.org/10.1070/im2000v064n04abeh000294), *Stereotype locally convex spaces*; [Akbarov 1995](https://doi.org/10.1007/bf02303980), *Pontryagin duality in the theory of topological vector spaces*


### Strict Countable Locally Convex Inductive Systems and Step Neighborhood Extension

`PaperLib.Analysis.LocallyConvex.StrictInductive.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LocallyConvex/StrictInductive/Basic.lean) · 43 public theorems · 5 definitions · 781 lines

This module defines strict countable locally convex inductive systems, closed steps, and regularity, proves the Hahn–Banach step extension lemma for absolutely convex `0`-neighborhoods, and establishes Part (i) of the Dieudonné–Schwartz theorem (induced subspace topology, closedness of steps in the ambient limit, and Hausdorffness).

**Main declarations**

- `LocallyConvex.strictInductiveTopology`, `LocallyConvex.strictInductiveTopology_def`, and topological/seminorm API lemmas
- `LocallyConvex.IsStrictInductiveSystem`, `LocallyConvex.isStrictInductiveSystem_def`, `LocallyConvex.isStrictInductiveSystem_iff`
- `LocallyConvex.HasClosedSteps`, `LocallyConvex.hasClosedSteps_def`, `LocallyConvex.hasClosedSteps_iff`, `LocallyConvex.HasClosedSteps.of_completeSpace`
- `LocallyConvex.IsRegularInductiveLimit`, `LocallyConvex.isRegularInductiveLimit_def`, `LocallyConvex.isRegularInductiveLimit_iff`
- `LocallyConvex.exists_absConvex_nhds_zero_inter_eq_and_not_mem`, `LocallyConvex.exists_absConvex_nhds_zero_inter_eq`
- `LocallyConvex.IsStrictInductiveSystem.isInducing_subtype`, `LocallyConvex.IsStrictInductiveSystem.isEmbedding_subtype`, `LocallyConvex.IsStrictInductiveSystem.isInjectiveTopologicalHomomorphism_subtype`, `LocallyConvex.IsStrictInductiveSystem.isClosed_submodule`, `LocallyConvex.IsStrictInductiveSystem.isClosedEmbedding_subtype`, `LocallyConvex.IsStrictInductiveSystem.t2Space_of_t1Space_zero`, `LocallyConvex.IsStrictInductiveSystem.t2Space`

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for strict countable locally convex inductive systems, closed steps, Hahn-Banach step neighborhood extension, and induced subspace topologies. (43 declarations; Dieudonné & Schwartz 1949; Meise & Vogt 1997; Köthe 1983)

**Sources**: [Jarchow 1981](https://doi.org/10.1007/978-3-322-90559-8), *Locally Convex Spaces*; [Schaefer & Wolff 1999](https://doi.org/10.1007/978-1-4612-1468-7), *Topological Vector Spaces*; [Dieudonné & Schwartz 1949](https://doi.org/10.5802/aif.8), *La dualité dans les espaces (F) et (LF)*; [Meise & Vogt 1997](https://doi.org/10.1093/oso/9780198514855.001.0001), *Introduction to Functional Analysis*; [Köthe 1983](https://doi.org/10.1007/978-3-642-64988-2), *Topological Vector Spaces I*


### The Dieudonné–Schwartz Theorem: Regularity, Completeness, Permanence, and Non-Baire

`PaperLib.Analysis.LocallyConvex.StrictInductive.DieudonneSchwartz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LocallyConvex/StrictInductive/DieudonneSchwartz.lean) · 20 public theorems · 0 definitions · 629 lines

This module proves Parts (ii) and (iii) of the Dieudonné–Schwartz theorem on strict countable locally convex inductive limits with closed steps, building on `PaperLib.Analysis.LocallyConvex.StrictInductive.Basic`:

1. **Regularity** (`\label{thm:lc-si-ds-regular}`): `LocallyConvex.IsStrictInductiveSystem.isRegularInductiveLimit`, `LocallyConvex.IsStrictInductiveSystem.isVonNBounded_iff_exists_subset`.
2. **Real/`[RCLike 𝕜]` barrelled and bornological permanence** (`\label{prop:lc-si-ds-permanence}`): `BarrelledSpace.of_rclike_real`, `BarrelledSpace.to_real`, `BarrelledSpace.finalLocallyConvexTopology_rclike`, `BornologicalSpace.of_real`, `BornologicalSpace.finalLocallyConvexTopology_rclike`.
3. **Completeness, barrelled/bornological permanence, and non-Baire** (`\label{thm:lc-si-ds-three}`): `LocallyConvex.IsStrictInductiveSystem.completeSpace`, `LocallyConvex.IsStrictInductiveSystem.barrelledSpace_real`, `LocallyConvex.IsStrictInductiveSystem.barrelledSpace`, `LocallyConvex.IsStrictInductiveSystem.bornologicalSpace_real`, `LocallyConvex.IsStrictInductiveSystem.bornologicalSpace`, `LocallyConvex.IsStrictInductiveSystem.not_baireSpace`, `LocallyConvex.IsStrictInductiveSystem.not_isCompletelyMetrizableSpace`, `LocallyConvex.IsStrictInductiveSystem.not_firstCountableTopology`, `LocallyConvex.IsStrictInductiveSystem.not_metrizableSpace`.

**Main declarations**

- `LocallyConvex.IsStrictInductiveSystem.isRegularInductiveLimit`, `LocallyConvex.IsStrictInductiveSystem.isVonNBounded_iff_exists_subset`
- `BarrelledSpace.of_rclike_real`, `BarrelledSpace.to_real`, `BarrelledSpace.finalLocallyConvexTopology_rclike`, `BornologicalSpace.of_real`, `BornologicalSpace.finalLocallyConvexTopology_rclike`
- `LocallyConvex.IsStrictInductiveSystem.completeSpace`, `LocallyConvex.IsStrictInductiveSystem.barrelledSpace_real`, `LocallyConvex.IsStrictInductiveSystem.barrelledSpace`, `LocallyConvex.IsStrictInductiveSystem.bornologicalSpace_real`, `LocallyConvex.IsStrictInductiveSystem.bornologicalSpace`, `LocallyConvex.IsStrictInductiveSystem.not_baireSpace_of_ne_top`, `LocallyConvex.IsStrictInductiveSystem.not_baireSpace`, `LocallyConvex.IsStrictInductiveSystem.not_baireSpace_of_frequently_lt`, `LocallyConvex.IsStrictInductiveSystem.not_isCompletelyPseudoMetrizableSpace`, `LocallyConvex.IsStrictInductiveSystem.not_isCompletelyMetrizableSpace`, `LocallyConvex.IsStrictInductiveSystem.not_firstCountableTopology`, `LocallyConvex.IsStrictInductiveSystem.not_pseudoMetrizableSpace`, `LocallyConvex.IsStrictInductiveSystem.not_metrizableSpace`

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for the Dieudonné-Schwartz theorem establishing regularity, completeness, barrelledness, and bornological permanence of strict countable locally convex inductive limits. (20 declarations; Dieudonné & Schwartz 1949; Meise & Vogt 1997; Köthe 1983)

**Sources**: [Jarchow 1981](https://doi.org/10.1007/978-3-322-90559-8), *Locally Convex Spaces*; [Bourbaki 2003](https://doi.org/10.1007/978-3-642-61715-7), *Topological Vector Spaces*; [Dieudonné & Schwartz 1949](https://doi.org/10.5802/aif.8), *La dualité dans les espaces (F) et (LF)*; [Meise & Vogt 1997](https://doi.org/10.1093/oso/9780198514855.001.0001), *Introduction to Functional Analysis*; [Köthe 1983](https://doi.org/10.1007/978-3-642-64988-2), *Topological Vector Spaces I*


### Direct-Sum Realization and Sharpness Witnesses for Strict Inductive Limits

`PaperLib.Analysis.LocallyConvex.StrictInductive.FinsuppRealization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LocallyConvex/StrictInductive/FinsuppRealization.lean) · 20 public theorems · 10 definitions · 862 lines

This module establishes Part (iv) of the Dieudonné–Schwartz theorem on `ℕ →₀ ℝ`, together with counterexamples separating strictness, closed steps, and regularity, all proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.LocallyConvex.finsuppSupportedLt`: the `ℝ`-submodule of finitely supported real sequences supported on `{k : ℕ | k < n}`.
- `PaperLib.LocallyConvex.finsuppSupportedLtEquivFin`: the canonical `ℝ`-linear equivalence `finsuppSupportedLt n ≃ₗ[ℝ] (Fin n → ℝ)`.
- `PaperLib.LocallyConvex.finsuppSupportedLtTopology`: the Euclidean product topology on `finsuppSupportedLt n` induced via `finsuppSupportedLtEquivFin n`.
- `PaperLib.LocallyConvex.finsuppSupportedLtCLE`: the canonical continuous `ℝ`-linear equivalence `finsuppSupportedLt n ≃L[ℝ] (Fin n → ℝ)`.
- `PaperLib.LocallyConvex.disjointDyadicLp2`: disjointly supported dyadic vectors `∑' k, 2⁻ᵏ e_{pair(m, k)}` in `lp (fun _ : ℕ ↦ ℝ) 2`.

**Main results**

- `PaperLib.LocallyConvex.finsuppSupportedLt_zero`, `PaperLib.LocallyConvex.mem_finsuppSupportedLt_iff`, `PaperLib.LocallyConvex.single_mem_finsuppSupportedLt`, `PaperLib.LocallyConvex.finsuppSupportedLt_mono`, `PaperLib.LocallyConvex.finsuppSupportedLt_strictMono`, `PaperLib.LocallyConvex.finsuppSupportedLtEquivFin_apply`, `PaperLib.LocallyConvex.finsuppSupportedLtEquivFin_symm_apply_coe`, `PaperLib.LocallyConvex.finsuppSupportedLtCLE_apply`, `PaperLib.LocallyConvex.finsuppSupportedLtCLE_symm_apply_coe`: algebraic and topological API for prefix-supported finitely supported sequences.
- `PaperLib.LocallyConvex.isStrictInductiveSystem_finsuppSupportedLt`, `PaperLib.LocallyConvex.hasClosedSteps_finsuppSupportedLt`, `PaperLib.LocallyConvex.dieudonneSchwartz_finsupp_nat_real`: Part (iv) of the Dieudonné–Schwartz theorem on `ℕ →₀ ℝ`.
- `PaperLib.LocallyConvex.not_isStrictInductiveSystem_lp_two_norm_weak`: norm-to-weak counterexample on `lp (fun _ : ℕ ↦ ℝ) 2` having closed steps yet failing strictness.
- `PaperLib.LocallyConvex.norm_disjointDyadicLp2_le`, `PaperLib.LocallyConvex.disjointDyadicLp2_apply_pair`, `PaperLib.LocallyConvex.strict_nonClosed_nonRegular_lp_two_counterexample`: strict inductive system in `lp (fun _ : ℕ ↦ ℝ) 2` failing closed steps, ambient closedness, and regularity.

**Sources**: [Bourbaki 2003](https://doi.org/10.1007/978-3-642-61715-7), *Topological Vector Spaces*; Rudin 1991, *Functional Analysis*; Trèves 1967, *Topological vector spaces, distributions and kernels*


### Submixed Topology on Saks Spaces

`PaperLib.Analysis.LocallyConvex.SubmixedTopology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LocallyConvex/SubmixedTopology.lean) · 43 public theorems · 13 definitions · 1,184 lines

Flags: 1 formalization caveat

For a normed space `(X, ‖·‖)` over `𝕜` (`[RCLike 𝕜]`) equipped with a norm-bounded seminorm system `Γ`, we formalize the countable-supremum submixed seminorms `⨆ n, a n * p n x` with `0 ≤ a n → 0`, the unit-weight submixed seminorms (`0 ≤ a n ≤ 1`), and the induced submixed topology `γ_s[‖·‖, Γ]`. On a Saks space `S = (X, ‖·‖, τ)` with norming system `Γ` generating `τ`, we establish:

- the topology sandwich `S.mixedTopology ≤ S.submixedTopologyOf hΓ ≤ S.coarseTopology`;
- equivalence of von Neumann boundedness, bounded-set subspace topologies, and sequential convergence between `S.submixedTopologyOf hΓ` and `S.mixedTopology`; and
- Cooper–Wiweger sufficient criteria for `S.submixedTopologyOf hΓ = S.mixedTopology` under seminorm kernel-norm decomposition and under `τ`-compactness of the closed unit ball.

**Main declarations**

- `LocallyConvex.SubmixedSeqIndex`, `LocallyConvex.SubmixedUnitSeqIndex`, `LocallyConvex.submixedSeminorm`, `LocallyConvex.submixedSeminorms`, `LocallyConvex.submixedUnitSeminorms`, `LocallyConvex.submixedTopology`.
- `LocallyConvex.isNormingSeminormSystem_submixedUnitSeminorms`, `LocallyConvex.continuous_seminorm_submixedTopology_iff`, `LocallyConvex.continuous_seminorm_submixedTopology_unit_iff`.
- `LocallyConvex.SaksSpace.submixedTopologyOf`, `LocallyConvex.SaksSpace.submixedTopology`, `LocallyConvex.SaksSpace.mixed_le_submixedOf`, `LocallyConvex.SaksSpace.submixedOf_le_coarse`, `LocallyConvex.SaksSpace.isVonNBounded_submixedOf_iff_isBounded`, `LocallyConvex.SaksSpace.tendsto_submixedTopologyOf_iff`, `LocallyConvex.SaksSpace.toSubmixedSaksOf`, `LocallyConvex.SaksSpace.toSubmixedSaks`.
- `LocallyConvex.SaksSpace.submixedTopologyOf_eq_mixedTopology_of_decompose`, `LocallyConvex.SaksSpace.submixedTopologyOf_eq_mixedTopology_of_isCompact_closedBall`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for countable-supremum submixed seminorms, unit-weight submixed seminorm systems, and the submixed topology on Saks spaces. (43 declarations; Wiweger 1961; Orlicz 1950; Chilana 1973; Kraaij 2016)

**Sources**: [Jarchow 1981](https://doi.org/10.1007/978-3-322-90559-8), *Locally Convex Spaces*; [Bogachev & Smolyanov 2017](https://doi.org/10.1007/978-3-319-57117-1), *Topological Vector Spaces and Their Applications*; [Wiweger 1961](https://doi.org/10.4064/sm-20-1-47-68), *Linear spaces with mixed topology*; [Orlicz 1950](https://doi.org/10.4064/sm-11-1-237-272), *Linear operations in Saks spaces (I)*; [Chilana 1973](https://doi.org/10.2140/pjm.1973.48.29), *The space of bounded sequences with the mixed topology*; [Kraaij 2016](https://doi.org/10.1016/j.topol.2016.06.003), *A Banach–Dieudonné theorem for the space of bounded continuous functions on a separable metric space with the strict topology*


### Permanence, Biorthogonal Obstructions, and Dual/Hilbert Equivalences for `(C₀)`

`PaperLib.Analysis.LocallyConvex.SubspaceIntersection.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LocallyConvex/SubspaceIntersection/Basic.lean) · 39 public theorems · 3 definitions · 1,325 lines

This module establishes the permanence properties of `PaperLib.Submodule.HasSubspaceIntersectionCard` and `PaperLib.Submodule.HasCountableSubspaceIntersection`, the biorthogonal and Markushevich-basis obstructions in general topological vector spaces, Hahn–Banach dual separability and reflexivity obstructions, the Hilbert-space equivalence `SeparableSpace H ↔ PaperLib.Submodule.HasCountableSubspaceIntersection 𝕜 H`, and separable-step LF-space `(C₀)` permanence with a genuine non-metrizable strict LF-space witness:

1. **Permanence**: invariance under `ContinuousLinearEquiv`, hereditary permanence on closed (and general TVS) submodules, permanence under continuous linear surjections and quotients `E ⧸ F`, construction of `PaperLib.Submodule.complementEquivQuotient : G ≃L[𝕜] E ⧸ F` from topological complements, continuous complementary projections, or product decompositions `G × F ≃L[𝕜] E`, and countable-covering / LF-space inductive-limit permanence (`PaperLib.TVS.HasSeparableSteps.separableSpace` and `PaperLib.Submodule.HasCountableSubspaceIntersection.of_hasSeparableSteps`).
2. **Biorthogonal and Markushevich obstructions**: every continuous biorthogonal system in a separable first-countable TVS has countable index type, and any total continuous biorthogonal system (in particular, any `PaperLib.TVS.IsMarkushevichBasis`) of cardinality strictly exceeding `κ` refutes `(C_κ)` and `(C₀)`.
3. **Dual separability, reflexivity, and Hilbert spaces**: separability of `StrongDual 𝕜 E` implies separability of `E`, every non-separable reflexive normed space fails `(C₀)` under standard Lean axioms via Hahn–Banach, and a Hilbert space `H` is separable if and only if it satisfies `PaperLib.Submodule.HasCountableSubspaceIntersection 𝕜 H`.

**Main definitions**

- `PaperLib.Submodule.complementEquivQuotient`: canonical continuous linear equivalence `G ≃L[𝕜] E ⧸ F` for a topological complement `G` of `F`.
- `PaperLib.Submodule.complementEquivQuotientOfProjections`: equivalence `G ≃L[𝕜] E ⧸ F` induced by complementary continuous linear projections.
- `PaperLib.Submodule.complementEquivQuotientOfProdEquiv`: equivalence `G ≃L[𝕜] E ⧸ F` induced by a topological product decomposition `G × F ≃L[𝕜] E`.

**Main results**

- `PaperLib.Submodule.HasSubspaceIntersectionCard.of_continuousLinear_surjective`, `PaperLib.Submodule.HasSubspaceIntersectionCard.of_continuousLinearEquiv`, `PaperLib.ContinuousLinearEquiv.hasSubspaceIntersectionCard_iff`, `PaperLib.Submodule.HasCountableSubspaceIntersection.of_continuousLinear_surjective`, `PaperLib.Submodule.HasCountableSubspaceIntersection.of_continuousLinearEquiv`, `PaperLib.ContinuousLinearEquiv.hasCountableSubspaceIntersection_iff`
- `PaperLib.Submodule.HasSubspaceIntersectionCard.submodule_of_isClosed`, `PaperLib.Submodule.HasSubspaceIntersectionCard.submodule`, `PaperLib.Submodule.HasCountableSubspaceIntersection.submodule_of_isClosed`, `PaperLib.Submodule.HasCountableSubspaceIntersection.submodule`
- `PaperLib.Submodule.HasSubspaceIntersectionCard.quotient`, `PaperLib.Submodule.HasCountableSubspaceIntersection.quotient`, `PaperLib.Submodule.complementEquivQuotient_apply`, `PaperLib.Submodule.complementEquivQuotient_symm_apply`, `PaperLib.Submodule.isTopCompl_of_projections`, `PaperLib.Submodule.isTopCompl_of_prodEquiv`, `PaperLib.Submodule.HasSubspaceIntersectionCard.quotient_of_isTopCompl`, `PaperLib.Submodule.HasCountableSubspaceIntersection.quotient_of_isTopCompl`
- `PaperLib.Submodule.HasSubspaceIntersectionCard.of_countable_range_continuous`, `PaperLib.Submodule.HasCountableSubspaceIntersection.of_countable_range_continuous`, `PaperLib.TVS.HasSeparableSteps.separableSpace`, `PaperLib.Submodule.HasCountableSubspaceIntersection.of_hasSeparableSteps`, `PaperLib.IsFrechetSpace.hasSeparableSteps`
- `PaperLib.TVS.IsBiorthogonal.discreteTopology_range`, `PaperLib.TVS.IsBiorthogonal.countable_of_separableSpace_firstCountableTopology`, `PaperLib.TVS.IsBiorthogonal.not_hasSubspaceIntersectionCard_of_lt`, `PaperLib.TVS.IsMarkushevichBasis.not_hasSubspaceIntersectionCard_of_lt`, `PaperLib.TVS.IsMarkushevichBasis.not_hasCountableSubspaceIntersection_of_uncountable`
- `PaperLib.TopologicalSpace.SeparableSpace.of_strongDual`, `PaperLib.Reflexive.not_hasCountableSubspaceIntersection_of_not_separableSpace`, `PaperLib.Reflexive.separableSpace_iff_hasCountableSubspaceIntersection`, `PaperLib.InnerProductSpace.surjective_inclusionInDoubleDual'`, `PaperLib.InnerProductSpace.separableSpace_iff_hasCountableSubspaceIntersection`
- Witnesses: `PaperLib.TVS.exists_isMarkushevichBasis_euclideanSpace_fin_two`, `PaperLib.TVS.exists_forall_not_isBiorthogonal_euclideanSpace_fin_two`, `PaperLib.Submodule.hasCountableSubspaceIntersection_euclideanSpace_fin_two`, `PaperLib.Submodule.not_hasCountableSubspaceIntersection_lp_two_real_complex`, `PaperLib.TVS.hasSeparableSteps_euclideanSpace_fin_two`, `PaperLib.TVS.exists_strictLFSpace_hasSeparableSteps_not_firstCountable`

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SubspaceIntersection / Basic. (39 declarations; Ovsepian & Pełczyński 1975; Kalton 1974; Young 1981; Robertson 1958)

**Sources**: [Singer 1981](https://doi.org/10.1007/978-3-642-67844-8), *Bases in Banach Spaces II*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Ovsepian & Pełczyński 1975](https://doi.org/10.4064/sm-54-2-149-159), *On the existence of a fundamental total and bounded biorthogonal sequence in every separable Banach space, and related constructions of uniformly bounded orthonormal systems in L^2*; [Kalton 1974](https://doi.org/10.1017/s0013091500010282), *Basic sequences in F-spaces and their applications*; [Young 1981](https://doi.org/10.1090/s0002-9939-1981-0627686-9), *On complete biorthogonal systems*; [Robertson 1958](https://doi.org/10.1112/plms/s3-8.2.242), *Completions of Topological Vector Spaces*


### F-Spaces, LF-Spaces, Countable Subspace Intersection, and TVS Markushevich Bases

`PaperLib.Analysis.LocallyConvex.SubspaceIntersection.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LocallyConvex/SubspaceIntersection/Defs.lean) · 44 public theorems · 6 definitions · 941 lines

This module defines the foundational notions for countable intersection of closed linear subspaces (property `(C₀)`) in topological vector spaces:

1. **F-spaces (`PaperLib.TVS.IsFSpace`)**: complete, Hausdorff, first-countable (hence metrizable by a right-invariant complete metric via Birkhoff–Kakutani) topological vector spaces over a nontrivially normed field `𝕜`, without local convexity assumptions, together with normed and Fréchet embeddings, closed-subspace and countable-product permanence, and concrete separation witnesses (`EuclideanSpace 𝕜 (Fin 2)` vs. `TauCeti.finiteSupportL2 𝕜` and `ℝ → ℂ`).
2. **Separable-step LF-spaces (`PaperLib.TVS.HasSeparableSteps`)**: Hausdorff countable locally convex inductive limits `E = ⋃ n, step n` of separable Fréchet spaces equipped with `TauCeti.finalLocallyConvexTopology`, bridged directly to `IsLFSpace` from `PaperLib.Analysis.LocallyConvex.NuclearLF.SecC_1_5.StrictInductive`.
3. **Subspace intersection properties (`PaperLib.Submodule.HasSubspaceIntersectionCard` and `PaperLib.Submodule.HasCountableSubspaceIntersection`)**: the universe-polymorphic cardinal `(C_κ)` and countable `(C₀)` properties asserting that every intersection of closed linear subspaces reduces to a subcollection of bounded cardinality or countable size, together with monotonicity and indexed intersection characterizations `iff_iInter`.
4. **General TVS biorthogonal and Markushevich systems (`PaperLib.TVS.IsBiorthogonal` and `PaperLib.TVS.IsMarkushevichBasis`)**: topological vector space generalizations over arbitrary topological semirings without `[DecidableEq]` binders, bridged to `NormedSpace.IsMarkushevichBasis`.

**Main definitions**

- `PaperLib.TVS.IsFSpace`: complete, Hausdorff, first-countable uniform topological vector spaces.
- `PaperLib.TVS.HasSeparableSteps`: Hausdorff countable locally convex inductive limits of separable Fréchet spaces.
- `PaperLib.Submodule.HasSubspaceIntersectionCard`: cardinal subspace intersection property `(C_κ)`.
- `PaperLib.Submodule.HasCountableSubspaceIntersection`: countable subspace intersection property `(C₀)`.
- `PaperLib.TVS.IsBiorthogonal`: continuous biorthogonal systems in topological modules.
- `PaperLib.TVS.IsMarkushevichBasis`: Markushevich bases (M-bases) in topological modules.

**Main results**

- `PaperLib.TVS.isFSpace_iff`, `PaperLib.TVS.IsFSpace.exists_rightInvariant_complete_metricSpace`, `PaperLib.TVS.IsFSpace.of_rightInvariant_metricSpace`, `PaperLib.TVS.IsFSpace.of_normed`, `PaperLib.IsFrechetSpace.isFSpace`, `PaperLib.TVS.IsFSpace.submodule_of_isClosed`, `PaperLib.TVS.IsFSpace.prod`, `PaperLib.TVS.IsFSpace.pi`, `PaperLib.TVS.isFSpace_euclideanSpace_fin_two`, `PaperLib.TVS.not_isFSpace_finiteSupportL2`, `PaperLib.TVS.not_isFSpace_real_pi_complex`.
- `PaperLib.TVS.hasSeparableSteps_def`, `PaperLib.TVS.hasSeparableSteps_iff`, `PaperLib.TVS.HasSeparableSteps.t2Space`, `PaperLib.TVS.HasSeparableSteps.toIsLFSpace`, `PaperLib.TVS.HasSeparableSteps.of_finalLocallyConvexTopology`, `PaperLib.TVS.HasSeparableSteps.isTopologicalAddGroup`, `PaperLib.TVS.HasSeparableSteps.continuousSMul`, `PaperLib.TVS.HasSeparableSteps.locallyConvexSpace`, `PaperLib.TVS.HasSeparableSteps.polynormableSpace`.
- `PaperLib.Submodule.hasSubspaceIntersectionCard_def`, `PaperLib.Submodule.hasSubspaceIntersectionCard_iff`, `PaperLib.Submodule.hasCountableSubspaceIntersection_def`, `PaperLib.Submodule.hasCountableSubspaceIntersection_iff`, `PaperLib.Submodule.hasCountableSubspaceIntersection_iff_hasSubspaceIntersectionCard_aleph0`, `PaperLib.Submodule.HasSubspaceIntersectionCard.mono`, `PaperLib.Submodule.HasSubspaceIntersectionCard.iInter`, `PaperLib.Submodule.hasSubspaceIntersectionCard_iff_iInter`, `PaperLib.Submodule.HasCountableSubspaceIntersection.iInter`, `PaperLib.Submodule.hasCountableSubspaceIntersection_iff_iInter`.
- `PaperLib.TVS.isBiorthogonal_def`, `PaperLib.TVS.isBiorthogonal_iff`, `PaperLib.TVS.isMarkushevichBasis_def`, `PaperLib.TVS.isMarkushevichBasis_iff`, `PaperLib.TVS.isBiorthogonal_iff_normedSpace`, `PaperLib.TVS.isMarkushevichBasis_iff_normedSpace`.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SubspaceIntersection / Defs. (44 declarations; Ovsepian & Pełczyński 1975; Kalton 1974; Robertson 1958; Marti 1970)

**Sources**: [Singer 1970](https://doi.org/10.1007/978-3-642-51633-7), *Bases in Banach Spaces I*; [Yosida 1965](https://doi.org/10.1007/978-3-642-52814-9), *Functional Analysis*; [Ovsepian & Pełczyński 1975](https://doi.org/10.4064/sm-54-2-149-159), *On the existence of a fundamental total and bounded biorthogonal sequence in every separable Banach space, and related constructions of uniformly bounded orthonormal systems in L^2*; [Kalton 1974](https://doi.org/10.1017/s0013091500010282), *Basic sequences in F-spaces and their applications*; [Robertson 1958](https://doi.org/10.1112/plms/s3-8.2.242), *Completions of Topological Vector Spaces*; [Marti 1970](https://doi.org/10.2140/pjm.1970.35.707), *On some types of completeness in topological vector spaces*


### Countable Subspace Intersection for Metrizable and Separable Spaces

`PaperLib.Analysis.LocallyConvex.SubspaceIntersection.Metrizable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LocallyConvex/SubspaceIntersection/Metrizable.lean) · 10 public theorems · 0 definitions · 228 lines

This module proves the general density/weight theorem for `PaperLib.Submodule.HasSubspaceIntersectionCard` in pseudometrizable and metrizable topological vector spaces and derives the `(C₀)` property (`PaperLib.Submodule.HasCountableSubspaceIntersection`) for separable F-spaces, separable Fréchet spaces, and separable Banach spaces.

**Main results**

- `PaperLib.Submodule.HasSubspaceIntersectionCard.of_isTopologicalBasis_card_le`: any topological module admitting a topological basis of cardinality at most `Cardinal.lift κ` satisfies `(C_κ)`.
- `PaperLib.Submodule.HasSubspaceIntersectionCard.of_pseudoMetrizableSpace_dense`, `PaperLib.Submodule.HasSubspaceIntersectionCard.of_firstCountable_topologicalAddGroup_dense`, `PaperLib.Submodule.HasSubspaceIntersectionCard.of_metrizable_dense`, `PaperLib.Submodule.HasSubspaceIntersectionCard.of_metrizable_topologicalDensity_le`: for `ℵ₀ ≤ κ`, any first-countable Hausdorff (or pseudometrizable) topological vector space containing a dense subset of cardinality at most `Cardinal.lift κ` (equivalently `topologicalDensity E ≤ Cardinal.lift κ`) satisfies `HasSubspaceIntersectionCard 𝕜 E κ`.
- `PaperLib.Submodule.HasCountableSubspaceIntersection.of_separable_pseudoMetrizable`, `PaperLib.Submodule.HasCountableSubspaceIntersection.of_separable_isFSpace`, `PaperLib.Submodule.HasCountableSubspaceIntersection.of_separable_isFrechetSpace`, `PaperLib.Submodule.HasCountableSubspaceIntersection.of_separable_seminormed`, `PaperLib.Submodule.HasCountableSubspaceIntersection.of_separable_banach`: every separable F-space, Fréchet space, or Banach space satisfies `(C₀)`.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SubspaceIntersection / Metrizable. (10 declarations; Kalton 1974; Marti 1970; Robertson 1958)

**Sources**: [Carothers 2004](https://doi.org/10.1017/cbo9780511614057), *A Short Course on Banach Space Theory*; [Yosida 1965](https://doi.org/10.1007/978-3-642-52814-9), *Functional Analysis*; [Kalton 1974](https://doi.org/10.1017/s0013091500010282), *Basic sequences in F-spaces and their applications*; [Marti 1970](https://doi.org/10.2140/pjm.1970.35.707), *On some types of completeness in topological vector spaces*; [Robertson 1958](https://doi.org/10.1112/plms/s3-8.2.242), *Completions of Topological Vector Spaces*


### Positive Injective Operators in Norm-Closed `C*`-Subalgebras on Separable Hilbert Spaces

`PaperLib.Analysis.LocallyConvex.SubspaceIntersection.OperatorAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LocallyConvex/SubspaceIntersection/OperatorAlgebra.lean) · 7 public theorems · 2 definitions · 531 lines

This module applies the countable subspace intersection property `(C₀)` on separable complex Hilbert spaces to norm-closed `NonUnitalStarSubalgebra`s and Banach subspaces of bounded linear operators `H →L[ℂ] H`:

1. **Positive-operator kernel criterion**: for any positive operator `T : H →L[𝕜] H` (`T.IsPositive`), `RCLike.re ⟪T x, x⟫_𝕜 = 0` implies `T x = 0`, proved elementarily via quadratic variation along `x + t • T x`.
2. **Banach-subspace theorem**: if `H` is a nontrivial separable complex Hilbert space and `A : Submodule ℂ (H →L[ℂ] H)` is norm-closed with `(⨅ T ∈ {T ∈ A | T.IsPositive ∧ T ≠ 0}, LinearMap.ker (T : H →ₗ[ℂ] H)) = ⊥`, then `A` contains an injective positive operator `S ∈ A` (`S.IsPositive ∧ Function.Injective S`).
3. **Non-unital `C*`-subalgebra theorem**: if `H` is a separable complex Hilbert space and `A : NonUnitalStarSubalgebra ℂ (H →L[ℂ] H)` is norm-closed with `(⨅ T ∈ A, LinearMap.ker (T : H →ₗ[ℂ] H)) = ⊥`, then `A` contains an injective positive operator `S ∈ A` (obtained by extracting a countable kernel-determining family via `(C₀)` and forming a convergent weighted sum `∑' n, cₙ • (Tₙ† ∘L Tₙ)`).
4. **Sharpness witnesses**: positive witnesses on `EuclideanSpace ℂ (Fin 2)` and a concrete norm-closed `NonUnitalStarSubalgebra` on the non-separable Hilbert space `lp (fun _ : ℝ ↦ ℂ) 2` whose kernel infimum is `⊥` yet which contains no injective operator, demonstrating necessity of separability.

**Main results**

- `PaperLib.ContinuousLinearMap.IsPositive.eq_zero_of_re_inner_eq_zero`, `PaperLib.ContinuousLinearMap.IsPositive.eq_zero_of_inner_eq_zero`
- `PaperLib.Submodule.exists_injective_isPositive_of_iInf_ker_eq_bot`
- `PaperLib.NonUnitalStarSubalgebra.exists_injective_isPositive_of_iInf_ker_eq_bot`, `PaperLib.NonUnitalStarSubalgebra.exists_injective_isPositive_of_iInf_ker_pos_eq_bot`
- `PaperLib.NonUnitalStarSubalgebra.exists_injective_isPositive_euclideanSpace_fin_two`, `PaperLib.NonUnitalStarSubalgebra.exists_not_injective_of_iInf_ker_eq_bot_lp_two_real`

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SubspaceIntersection / OperatorAlgebra. (7 declarations; Fillmore & Williams 1971; Paulsen 2003)

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Davies 1995](https://doi.org/10.1017/cbo9780511623721), *Spectral Theory and Differential Operators*; [Fillmore & Williams 1971](https://doi.org/10.1016/s0001-8708(71)80006-3), *On operator ranges*; [Paulsen 2003](https://doi.org/10.1017/cbo9780511546631), *Completely Bounded Maps and Operator Algebras*


### Symmetric Tensor $R$-Seminorms and Dual Polynomial Evaluation on Locally Convex Spaces

`PaperLib.Analysis.LocallyConvex.SymmetricRTopology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LocallyConvex/SymmetricRTopology.lean) · 26 public theorems · 10 definitions · 337 lines

This module develops the topological-algebraic spine underlying $R$-topologies on tensor and symmetric algebras over locally convex spaces and their canonical realization as bounded Fréchet holomorphic functions on the strong dual:

- Factorial $R$-weights `LocallyConvex.rWeight R c n = c ^ n * (n! : ℝ) ^ R`, their positivity, monotonicity in the growth parameter $R$ (`T ≤ R`) and scale $c$, exact multiplicativity at $R = 0$, and weighted finite graded seminorm sums `LocallyConvex.gradedRSeminormVal`.
- Iterated projective tensor powers `LocallyConvex.IteratedTensorPower` and their projective power seminorms `Seminorm.iteratedProjectivePower`, proving the factorizing-tensor identity `Seminorm.iteratedProjectivePower_pureTensor`: $p^n(v_1 \otimes \dots \otimes v_n) = \prod_{i=1}^n p(v_i)$, as well as iterated injective tensor power comparison $p_\varepsilon^n \le p_\pi^n$.
- Canonical dual polynomial evaluation `LocallyConvex.dualEvalAlgHom` ($\iota : \mathrm{Sym}^\bullet(V) \to (V'_\beta \to \mathbb{C})$), point-evaluation characters `LocallyConvex.dualEvalChar` ($\delta_\varphi$), injectivity of the linear embedding on Hausdorff locally convex spaces, and `LocallyConvex.isBoundedLCFrechetHolomorphicOn_dualEvalAlgHom` showing $\iota(x) \in \mathcal{H}_\beta(V'_\beta, \mathbb{C})$ for all $x \in \mathrm{Sym}^\bullet(V)$.

**Public declarations** (extracted from source; the module docstring lists none)

`rWeight`, `rWeight_def`, `rWeight_zero_deg`, `rWeight_zero_param`, `rWeight_one_param`, `rWeight_nonneg`, `rWeight_mono_param`, `rWeight_mono_scale`, `rWeight_zero_add`, `gradedRSeminormVal`, `gradedRSeminormVal_def`, `gradedRSeminormVal_nonneg`, `gradedRSeminormVal_mono_param`, `iteratedTensorPowerCarrier`, `IteratedTensorPower`, `iteratedPureTensor`, `iteratedPureTensor_zero`, `iteratedPureTensor_succ`, `iteratedProjectivePower`, `iteratedInjectivePower`, `iteratedProjectivePower_zero`, `iteratedInjectivePower_zero`, `iteratedProjectivePower_pureTensor`, `iteratedInjectivePower_pureTensor`, `iteratedInjectivePower_le_iteratedProjectivePower`, `dualEvalLinear`, `dualEvalLinear_apply`, `dualEvalAlgHom`, `dualEvalAlgHom_def`, `dualEvalAlgHom_ι`, `dualEvalAlgHom_algebraMap`, `dualEvalChar`, `dualEvalChar_apply`, `dualEvalChar_ι`, `dualEvalLinear_injective_of_locallyConvex`, `isBoundedLCFrechetHolomorphicOn_dualEvalAlgHom`

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for factorial R-weights, symmetric tensor R-seminorms, and dual polynomial evaluations realizing R-topologies as bounded holomorphic functions. (26 declarations; Ghasemi, Infusino, Kuhlmann & Marshall 2018; Vogt 2009; Defant & Floret 1993)

**Sources**: [Dineen 1999](https://doi.org/10.1007/978-1-4471-0869-6), *Complex Analysis on Infinite Dimensional Spaces*; [Jarchow 1981](https://doi.org/10.1007/978-3-322-90559-8), *Locally Convex Spaces*; [Ghasemi, Infusino, Kuhlmann & Marshall 2018](https://doi.org/10.1007/s00020-018-2453-7), *Moment Problem for Symmetric Algebras of Locally Convex Spaces*; [Vogt 2009](https://doi.org/10.4064/sm193-2-5), *The tensor algebra of power series spaces*; [Defant & Floret 1993](https://doi.org/10.1016/s0304-0208(08)x7019-7), *Tensor Norms and Operator Ideals*


### Normed Projective Tensor Product Interoperability Bridge

`PaperLib.Analysis.LocallyConvex.TensorInterop.NormedProjectiveTensorBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LocallyConvex/TensorInterop/NormedProjectiveTensorBridge.lean) · 42 public theorems · 8 definitions · 813 lines

This module bridges the locally convex projective tensor product (`LocallyConvex.ProjectiveTensor` and `LocallyConvex.CompletedProjectiveTensor`) with the normed projective tensor product (`TauCeti.ProjectiveTensor` and `TauCeti.CompletedProjectiveTensor`) for seminormed vector spaces over normed fields.

**Main declarations**

- **Seminorm agreement and topology identification**:
- `LocallyConvex.TensorInterop.normedProjectiveSeminorm_eq_tauCeti`: `(normSeminorm 𝕜 E).projectiveTensor (normSeminorm 𝕜 F)` equals `TensorProduct.projectiveSeminorm 𝕜 E F`.
- `LocallyConvex.TensorInterop.locallyConvex_seminorm_eq_tauCeti_norm`: the locally convex projective cross-seminorm of `normSeminorm 𝕜 E` and `normSeminorm 𝕜 F` equals the norm on `TauCeti.ProjectiveTensor 𝕜 E F`.
- `LocallyConvex.TensorInterop.withSeminorms_projectiveTensor_norm`: for `[NontriviallyNormedField 𝕜]`, the locally convex projective topology on `LocallyConvex.ProjectiveTensor 𝕜 E F` is generated by the single projective norm seminorm.
- **Algebraic projective tensor equivalences**:
- `LocallyConvex.TensorInterop.normedProjectiveTensorLinearIsometryEquiv`: canonical linear isometry equivalence from `(LocallyConvex.ProjectiveTensor.seminorm (normSeminorm 𝕜 E) (normSeminorm 𝕜 F)).Pre` onto `TauCeti.ProjectiveTensor 𝕜 E F`.
- `LocallyConvex.TensorInterop.normedProjectiveTensorContinuousLinearEquiv`: canonical continuous linear equivalence `LocallyConvex.ProjectiveTensor 𝕜 E F ≃L[𝕜] TauCeti.ProjectiveTensor 𝕜 E F`, together with norm preservation, uniform continuity in both directions, and functoriality with `LocallyConvex.ProjectiveTensor.map` and `TauCeti.ProjectiveTensor.mapL`.
- **Completed projective tensor equivalences**:
- `LocallyConvex.TensorInterop.completedProjectiveTensorContinuousLinearEquiv`: canonical continuous linear equivalence `LocallyConvex.CompletedProjectiveTensor 𝕜 E F ≃L[𝕜] TauCeti.CompletedProjectiveTensor 𝕜 E F`, with exact norm/seminorm preservation and functoriality with `LocallyConvex.CompletedProjectiveTensor.map` and `TauCeti.CompletedProjectiveTensor.mapL`.
- `LocallyConvex.TensorInterop.completedProjectiveTensorLinearIsometryEquiv`: canonical linear isometry equivalence from the local Banach completion `(LocallyConvex.ProjectiveTensor.seminorm (normSeminorm 𝕜 E) (normSeminorm 𝕜 F))` `.LocalCompletion` onto `TauCeti.CompletedProjectiveTensor 𝕜 E F`.
- **Universal-property bilinear lift compatibility**:
- `LocallyConvex.TensorInterop.bilinearLift` and `LocallyConvex.TensorInterop.completedBilinearLift`,
- `LocallyConvex.TensorInterop.bilinearLift_compat_tauCeti` and `LocallyConvex.TensorInterop.completedBilinearLift_compat_tauCeti`,
- `LocallyConvex.TensorInterop.norm_bilinearLift_le` and `LocallyConvex.TensorInterop.norm_completedBilinearLift_le`.
- **Non-vacuity witness**:
- `LocallyConvex.TensorInterop.witness_euclideanSpace_fin_two`: explicit nonzero pure tensor `e₀ ⊗ₜ e₁` on `EuclideanSpace 𝕜 (Fin 2)` having projective norm `1` across both algebraic and completed bridges, together with nontrivial bilinear lift compatibility.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for isometric and topological interoperability between locally convex projective tensor products and normed projective tensor products. (42 declarations; Defant & Floret 1993; Grothendieck 1955; Köthe 1979)

**Sources**: [Ryan 2002](https://doi.org/10.1007/978-1-4471-3903-4), *Introduction to Tensor Products of Banach Spaces*; [Jarchow 1981](https://doi.org/10.1007/978-3-322-90559-8), *Locally Convex Spaces*; [Defant & Floret 1993](https://doi.org/10.1016/s0304-0208(08)x7019-7), *Tensor Norms and Operator Ideals*; [Grothendieck 1955](https://doi.org/10.1090/memo/0016), *Produits tensoriels topologiques et espaces nucléaires*; [Köthe 1979](https://doi.org/10.1007/978-1-4684-9409-9), *Topological Vector Spaces II*


### Profinite Tensor Obstruction, Non-Bornologicity, and Sequential Continuity

`PaperLib.Analysis.LocallyConvex.TensorInterop.ProfiniteTensorObstruction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LocallyConvex/TensorInterop/ProfiniteTensorObstruction.lean) · 15 public theorems · 12 definitions · 1,481 lines

This module proves non-Lie profinite projective-tensor obstruction, non-bornologicity, and sequential-continuity results for the Cantor strict LF-space $\mathcal{S}(\prod_{\mathbb{N}} \mathbb{Z}/2\mathbb{Z})$ and the non-normable Fréchet space $\mathcal{S}_E(\mathbb{R}_{>0})$:

1. **Grothendieck's non-commutation caveat (`grothendieck_caveat_cantor_expSchwartzPos`)**: the canonical inductive-limit map $\varinjlim_m (F_m \widehat{\otimes}_\pi \mathcal{S}_E(\mathbb{R}_{>0})) \to F \widehat{\otimes}_\pi \mathcal{S}_E(\mathbb{R}_{>0})$ fails to be a continuous linear equivalence for $F = \mathcal{S}(\prod_{\mathbb{N}} \mathbb{Z}/2\mathbb{Z})$.
2. **Cylinder projections and density (`cantorTruncProjCLM`, `cantorLayerCLM`, `continuous_tsum_cantorLayer_seminorm`, `exists_continuous_seminorm_sup_cantorTruncProj`, `tendsto_cantorTruncProj_completedProjectiveTensor`)**: continuous cylinder truncation projections on $\mathcal{S}(\prod_{\mathbb{N}} \mathbb{Z}/2\mathbb{Z})$, equicontinuity of truncations, and convergence of `(cantorTruncProjCLM n ⊗̂ id) u` to `u`.
3. **Single-step support of bounded sets and non-bornologicity (`exists_layer_vanish_of_isVonNBounded_completedProjectiveTensor`, `exists_step_fix_of_isVonNBounded_completedProjectiveTensor`, `not_bornologicalSpace_completedProjectiveTensor_cantor_expSchwartzPos`)**: every von Neumann bounded subset of $\mathcal{S}(\prod_{\mathbb{N}} \mathbb{Z}/2\mathbb{Z}) \widehat{\otimes}_\pi \mathcal{S}_E(\mathbb{R}_{>0})$ is supported on a single finite cylinder step, so the completed projective tensor product is **not** bornological.
4. **Sequential continuity of extended periodization (`seqContinuous_periodize_completedProjectiveTensor_cantor`)**: on $(\prod_{\mathbb{N}} \mathbb{Z}/2\mathbb{Z}) \times \mathbb{R}_{>0}$, the periodization operator $\Phi_\gamma$ extends to a sequentially continuous $\mathbb{C}$-linear map $\widetilde{\Phi}_\gamma : \mathcal{S}(\prod_{\mathbb{N}} \mathbb{Z}/2\mathbb{Z}) \widehat{\otimes}_\pi \mathcal{S}_E(\mathbb{R}_{>0}) \to \mathcal{S}(G/\gamma^{\mathbb{Z}})$.

**Public declarations** (extracted from source; the module docstring lists none)

`grothendieck_caveat_cantor_expSchwartzPos`, `cantorTruncProjCLM`, `cantorTruncProjCLM_toFun`, `cantorTruncProjCLM_mem`, `cantorTruncProjCLM_eq_self_of_mem`, `cantorTruncProjCLM_comp_of_le`, `cantorLayerCLM`, `cantorLayerCLM_eq_zero_of_mem`, `continuous_tsum_cantorLayer_seminorm`, `exists_continuous_seminorm_sup_cantorTruncProj`, `tendsto_cantorTruncProj_completedProjectiveTensor`, `cantorCoordTorusHom`, `cantorCylinderPoly`, `cantorCylinderCoordCLM`, `exists_layer_vanish_of_isVonNBounded_completedProjectiveTensor`, `exists_step_fix_of_isVonNBounded_completedProjectiveTensor`, `not_bornologicalSpace_completedProjectiveTensor_cantor_expSchwartzPos`, `cantorKerTorusHom`, `mulSmoothTorusReal_pointwise_bound`, `mulSmoothTorusRealCLM`, `cantorTruncToExpSchwartzCLM`, `cantorTruncToExpSchwartzCLM_tmul`, `seqContinuous_periodize_completedProjectiveTensor_cantor`

**Literature-linked results**

- *theorem, close match* — Grothendieck non-commutation phenomenon for strict LF and non-normable Fréchet projective tensor products, single-step support of bounded sets, non-bornologicity, and sequential continuity of extended periodization. (15 declarations; Grothendieck 1955; Taskinen 1988; Dieudonné & Schwartz 1949)

**Sources**: [Jarchow 1981](https://doi.org/10.1007/978-3-322-90559-8), *Locally Convex Spaces*; [Ryan 2002](https://doi.org/10.1007/978-1-4471-3903-4), *Introduction to Tensor Products of Banach Spaces*; [Grothendieck 1955](https://doi.org/10.1090/memo/0016), *Produits tensoriels topologiques et espaces nucléaires*; [Taskinen 1988](https://doi.org/10.4064/sm-91-1-17-30), *The projective tensor product of Fréchet-Montel spaces*; [Dieudonné & Schwartz 1949](https://doi.org/10.5802/aif.8), *La dualité dans les espaces (F) et (LF)*


### Topological Homology for Locally Convex and Fréchet Algebras

`PaperLib.Analysis.LocallyConvex.TopologicalHomology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LocallyConvex/TopologicalHomology.lean) · 18 public theorems · 42 definitions · 1,421 lines

Locally convex chain complexes `LCChainComplex`, `A`-module chain complexes `AModuleChainComplex`, balanced tensor product complexes `tensorComplex`, admissible free resolutions `AdmissibleFreeResolution`, the comparison theorem, the bar resolution `barResolution`, and topological `Tor` groups `tor` with independence of admissible free resolution `torEquivOfAdmissibleFree`.

**Main declarations**

- `LocallyConvex.LCChainComplex`, `LocallyConvex.LCChainMap`, `LocallyConvex.LCChainHomotopy`, `LocallyConvex.LCChainHomotopyEquiv`: topological chain complexes, chain maps, homotopies, and homotopy invariance of topological homology `LCChainComplex.H`.
- `LocallyConvex.AModuleChainComplex`, `LocallyConvex.tensorComplex`, `LocallyConvex.tensorHomotopyEquiv`: `A`-linear chain complexes and balanced completed tensor product functoriality on complexes and homotopies.
- `LocallyConvex.AdmissibleFreeResolution`, `LocallyConvex.AdmissibleFreeResolution.comparisonMap`, `LocallyConvex.AdmissibleFreeResolution.comparisonHomotopy`, `LocallyConvex.AdmissibleFreeResolution.comparisonHomotopyEquiv`: comparison theorem for admissible free resolutions.
- `LocallyConvex.BarFactor`, `LocallyConvex.barResolution`, `LocallyConvex.tor`, `LocallyConvex.torEquivOfAdmissibleFree`: bar resolution and topological `Tor`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for locally convex chain complexes, admissible free resolutions, the comparison theorem, the bar resolution, and topological Tor groups. (18 declarations; Schneiders 1999; Prosmans 2000; Helemskii 1993)

**Sources**: [Helemskii 1989](https://doi.org/10.1007/978-94-009-2354-6), *The Homology of Banach and Topological Algebras*; [Wengenroth 2003](https://doi.org/10.1007/b80165), *Derived Functors in Functional Analysis*; [Schneiders 1999](https://doi.org/10.24033/msmf.389), *Quasi-abelian categories and sheaves*; [Prosmans 2000](https://doi.org/10.2977/prims/1195143226), *Derived Categories for Functional Analysis*; [Helemskii 1993](https://doi.org/10.1093/oso/9780198535782.001.0001), *Banach and Locally Convex Algebras*


### Uniform Cones (uc-Cones) and Their Associated Banach Space Structure

`PaperLib.Analysis.LocallyConvex.UniformCone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LocallyConvex/UniformCone.lean) · 36 public theorems · 8 definitions · 722 lines

Flags: 1 formalization caveat

This module develops the theory of uniform cones (uc-cones) generated by a single strictly positive element `w`, together with the Minkowski-type symmetric gauge and induced Banach space structure when the cone carrier is simultaneously a separated, symmetrically complete real vector space, following Keimel–Roth (*Ordered Cones and Approximation*, LNM 1517, 1992) and Ayaseh–Ranjbari (*Bornological locally convex cones*, 2014).

**Main declarations**

- `ConvexCone.IsUcCone`, `ConvexCone.isUcCone_def`, `ConvexCone.isUcCone_iff`: characterization of a uniform cone (`V = {r • w | r > 0}` for a generator `w ∈ V`) with `IsUcCone.mem_of_pos`, `IsUcCone.exists_smul_eq`, `IsUcCone.isConeBounded_generator`, `IsUcCone.isConeBounded_of_mem`, and canonical instances `IsUcCone.real`, `IsUcCone.ennreal`, and `IsUcCone.extendedReal`.
- `ConvexCone.IsPreorderedCone.neg_mem_symmConeNhds_zero`, `ConvexCone.IsPreorderedCone.sub_mem_symmConeNhds_zero`, `ConvexCone.IsConeBounded.of_vectorSpace`: symmetric neighborhood and automatic boundedness API on real vector spaces carrying a compatible preordered cone structure.
- `ConvexCone.ucGaugeSet`, `ConvexCone.ucConeGauge`, `ConvexCone.ucConeGauge_nonneg`, `ConvexCone.ucConeGauge_le_of_mem`, `ConvexCone.mem_symmConeNhds_smul_of_ucConeGauge_lt`, `ConvexCone.ucConeGauge_zero`, `ConvexCone.ucConeGauge_neg`, `ConvexCone.ucConeGauge_smul`, `ConvexCone.ucConeGauge_add_le`, `ConvexCone.eq_zero_of_ucConeGauge_eq_zero`, `ConvexCone.ucConeGauge_le_of_mem_symmConeNhds_smul`: the uc-cone Minkowski gauge `q(a) = sInf {μ > 0 | μ⁻¹ • a ∈ symmConeNhds w 0}` and its seminorm/norm properties.
- `ConvexCone.UcConeSpace`, `ConvexCone.UcConeSpace.toOf`, `ConvexCone.UcConeSpace.ofTo`, `ConvexCone.UcConeSpace.instNormedAddCommGroup`, `ConvexCone.UcConeSpace.instNormedSpace`, `ConvexCone.UcConeSpace.mem_symmConeNhds_smul_of_dist_lt`, `ConvexCone.UcConeSpace.completeSpace`: the Banach space wrapper induced by the uc-cone gauge on a separated, sequentially symmetrically complete real vector-space uc-cone.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for uniform cones (uc-cones) generated by a single strictly positive element, Minkowski-type symmetric gauges, and induced Banach space structures. (36 declarations; Schaefer 1971; Holmes 1975)

**Sources**: [Keimel & Roth 1992](https://doi.org/10.1007/bfb0089190), *Ordered Cones and Approximation*; [Aliprantis & Tourky 2007](https://doi.org/10.1090/gsm/084), *Cones and Duality*; [Schaefer 1971](https://doi.org/10.1007/978-1-4684-9928-5), *Topological Vector Spaces*; [Holmes 1975](https://doi.org/10.1007/978-1-4684-9369-6), *Geometric Functional Analysis and its Applications*


### Valdivia's Closed Graph Theorem, Quasi-(LB) Permanence, and Baire Strictly Barrelled Spaces

`PaperLib.Analysis.LocallyConvex.ValdiviaClosedGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LocallyConvex/ValdiviaClosedGraph.lean) · 17 public theorems · 4 definitions · 744 lines

This module formalizes Valdivia's closed graph theorem for quasi-(LB) targets (`[QLB, 5.11]`, `[QLB, 6.1.5]`), permanence of quasi-(LB) spaces under fast closed subspaces and continuous linear surjections (`[QLB, 3.1]`), Restrepo's quotient graph equivalence (`[Rest, Lemma 3]`), the implication from strictly barrelled spaces to barrelled spaces, Valdivia's theorem that every Baire real topological vector space is strictly barrelled (`[QLB, 6.17]`), and the Baire property for arbitrary products of complete metric spaces.

**Main declarations**

- `isBanachDisk_preimage_submodule`, `QuasiLBWeb.comapSubmodule`, `QuasiLBWeb.comapSubmodule_sets`, `QuasiLBWeb.comapSubmodule_strandSet`, `IsQuasiLB.of_isFastClosed`: restriction of Banach disks and quasi-(LB) representations to fast closed linear subspaces.
- `QuasiLBWeb.mapQuotient`, `QuasiLBWeb.mapQuotient_sets`, `IsQuasiLB.of_continuousLinearSurjection`: pushforward of a quasi-(LB) representation along a continuous linear surjection onto a real TVS (`[QLB, 3.1]`).
- `HasPreimageStrandNhds`, `hasPreimageStrandNhds_iff`, `HasImageStrandNhds`, `hasImageStrandNhds_iff`: strand-neighborhood conditions for linear maps.
- `valdivia_interior_closure_preimage_strandSet_nonempty`, `valdivia_preimage_strandSet_mem_nhds`, `valdivia_interior_closure_preimage_strandSet_subset`, `valdivia_closed_graph_theorem`: Valdivia's closed graph theorem (`[QLB, 5.11, 6.1.5]`).
- `restrepo_isClosed_graph_liftQ_iff`: Restrepo's quotient graph lemma (`[Rest, Lemma 3]`).
- `BarrelledSpace.of_strictlyBarrelledSpace`, `StrictlyBarrelledSpace.of_baireSpace`, `BaireSpace.pi_of_completeMetric`, `baireSpace_pi_real`: barrelledness of strictly barrelled spaces, Baire strict barrelledness (`[QLB, 6.17]`), and Baire products of complete metric spaces.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for Valdivia's closed graph theorem for quasi-(LB) targets, permanence under fast closed subspaces and surjections, and Baire strictly barrelled spaces. (17 declarations; Valdivia 1987; Wengenroth 2003; Bosch & Kučera 2002)

**Sources**: [Kąkol, Kubiś & López-Pellicer 2011](https://doi.org/10.1007/978-1-4614-0529-0), *Descriptive Topology in Selected Topics of Functional Analysis*; [Husain 1965](https://doi.org/10.1007/978-3-322-96210-2), *The Open Mapping and Closed Graph Theorems in Topological Vector Spaces*; [Valdivia 1987](https://doi.org/10.1112/jlms/s2-35.1.149), *Quasi-LB-Spaces*; [Wengenroth 2003](https://doi.org/10.1007/b80165), *Derived Functors in Functional Analysis*; [Bosch & Kučera 2002](https://doi.org/10.1023/a:1021726628164), *Sequential completeness and regularity of inductive limits of webbed spaces*


### Compact Support Localization and Microlocal Uniform Order Bounds on Wave Front Spaces

`PaperLib.Analysis.LocallyConvex.WaveFrontLocalization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LocallyConvex/WaveFrontLocalization.lean) · 6 public theorems · 4 definitions · 885 lines

This module proves the localization and uniform microlocal decay bounds needed for the web and Mackey convergence structure of Dabrowski–Brouder's normal wave front distribution space `WaveFrontDistribution Ω Γ` (`PaperLib.Analysis.LocallyConvex.NormalWaveFront`):

1. **Exhausting compact supports and boundedness localization**: `exists_compactExhaustion_testFunction` constructs an exhausting sequence of compact subsets `K : ℕ → Compacts E` of `Ω` with `K m ⊆ interior (K (m + 1))`, and `exists_loc_of_isVonNBounded` proves that every von Neumann bounded subset of `𝓓(Ω, ℝ)` is supported and bounded in some Fréchet step `𝓓^{⊤}_{K m}(E, ℝ)`.
2. **Countable covering triples and uniform microlocal bounds**: `exists_countable_disjointWaveFrontTriples` extracts a countable family of disjoint wave front triples `(χ_j, V_j)` covering `(Ω × (E \ {0})) \ Γ`, and `exists_microlocal_bound_of_uniform_order` bounds any microlocal seminorm by a single Fréchet step norm plus a finite linear combination of microlocal seminorms from the countable family.

**Main declarations**

- `testDualBall`, `testDualBall_mem_nhds`: dyadic seminorm balls in `𝓓^{⊤}_{K}(E, ℝ)`.
- `exists_compactExhaustion_testFunction`: exhausting sequence of compact subsets of `Ω`.
- `exists_loc_of_isVonNBounded`: localization of von Neumann bounded subsets of `𝓓(Ω, ℝ)` to a single Fréchet step `𝓓^{⊤}_{K m}(E, ℝ)`.
- `exists_countable_disjointWaveFrontTriples`: countable covering family of disjoint wave front triples for closed conic wave front sets `Γ`.
- `exists_microlocal_bound_of_uniform_order`: domination of arbitrary microlocal seminorms by a Fréchet step and finitely many countable-family microlocal seminorms.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for compact-support test-function localization and uniform microlocal decay bounds for bounded sets in spaces of distributions with prescribed wave front set. (6 declarations; Hörmander 2005; Wengenroth 2003; Kąkol, Kubiś & López-Pellicer 2011)

**Sources**: [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Trèves 1967](https://doi.org/10.1007/978-3-642-87371-3), *Locally Convex Spaces and Linear Partial Differential Equations*; [Hörmander 2005](https://doi.org/10.1007/b138375), *The Analysis of Linear Partial Differential Operators II*; [Wengenroth 2003](https://doi.org/10.1007/b80165), *Derived Functors in Functional Analysis*; [Kąkol, Kubiś & López-Pellicer 2011](https://doi.org/10.1007/978-1-4614-0529-0), *Descriptive Topology in Selected Topics of Functional Analysis*


### Tight Robertson Web, Mackey Convergence, and Sequential Web on Normal Wave Front Spaces

`PaperLib.Analysis.LocallyConvex.WaveFrontWeb` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LocallyConvex/WaveFrontWeb.lean) · 3 public theorems · 8 definitions · 1,345 lines

This module proves that Dabrowski–Brouder's normal wave front distribution space `WaveFrontDistribution Ω Γ` (`PaperLib.Analysis.LocallyConvex.NormalWaveFront`) admits an ordered tight Robertson web, satisfies the Mackey convergence condition, and therefore admits a sequential Robertson web whenever `Γ` is closed and conic in `Ω × (E \ {0})`

**Main declarations**

- `WaveFrontDistribution.exists_tight_robertsonWeb`: existence of an ordered tight Robertson web on `WaveFrontDistribution Ω Γ` when `Γ` is closed and conic on `Ω`.
- `WaveFrontDistribution.hasMackeyConvergenceCondition`: Dabrowski–Brouder's Mackey convergence condition on `WaveFrontDistribution Ω Γ` (`[dab, Lemma 21, p. 1363]`).
- `WaveFrontDistribution.instHasSequentialWeb`: canonical `HasSequentialWeb` instance on `WaveFrontDistribution Ω Γ`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for existence of ordered tight Robertson webs, the Mackey convergence condition, and sequential webs on normal wave front distribution spaces. (3 declarations; Wengenroth 2003; Gilsdorf 1991; Frerick, Kunkle & Wengenroth 2003; Trèves 1967)

**Sources**: [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Kąkol, Kubiś & López-Pellicer 2011](https://doi.org/10.1007/978-1-4614-0529-0), *Descriptive Topology in Selected Topics of Functional Analysis*; [Wengenroth 2003](https://doi.org/10.1007/b80165), *Derived Functors in Functional Analysis*; [Gilsdorf 1991](https://doi.org/10.1155/s0161171291000029), *Mackey convergence and quasi-sequentially webbed spaces*; [Frerick, Kunkle & Wengenroth 2003](https://doi.org/10.4064/sm158-2-2), *The projective limit functor for spectra of webbed spaces*; [Trèves 1967](https://doi.org/10.1007/978-3-642-87371-3), *Locally Convex Spaces and Linear Partial Differential Equations*


### Weak Angelicity of Normed Spaces and Weak-$*$ Angelicity of Duals

`PaperLib.Analysis.LocallyConvex.WeakAngelic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LocallyConvex/WeakAngelic.lean) · 37 public theorems · 3 definitions · 762 lines

This module establishes the angelicity of weak topologies on normed spaces and weak-$*$ topologies on separable and reflexive duals (Eberlein, Šmulian, Grothendieck, Kaplansky, Whitley, Pryce, and Fremlin), without completeness or separability assumptions on the ambient normed space in the weak case:

1. **Regularity of weak topologies**: scoped instances `WeakBilin.instRegularSpace`, `WeakDual.instRegularSpace`, and `WeakSpace.instRegularSpace` over any regular topological scalar semiring.
2. **Separable predual-norming cluster-point reduction and weak angelicity of normed spaces**: `WeakSpace.exists_seq_inclusionInDoubleDualWeak_eq_of_mem_closure_mapClusterPt`, `WeakSpace.isBounded_preimage_of_isRelCountablyCompact`, `WeakSpace.isRelCompact_of_isRelCountablyCompact`, `WeakSpace.frechetUrysohnSpace_of_isCompact` (Kaplansky's theorem for weak compacta), `WeakSpace.instAngelicSpace`, `WeakSpace.isCompact_tfae`, `WeakSpace.isRelCompact_tfae`, and `WeakSpace.exists_seq_tendsto_of_isRelCountablyCompact`.
3. **Weak-$*$ angelicity over separable topological modules**: `WeakDual.instAngelicSpace_of_separableSpace` via Pryce's Angelic Theorem applied to evaluation along a countable dense sequence into `ℕ → 𝕜`, together with `WeakDual.isCompact_tfae_of_separableSpace` and `WeakDual.isRelCompact_tfae_of_separableSpace`.
4. **Weak-$*$-to-weak isomorphism and angelicity of reflexive duals**: `WeakDual.continuousLinearEquivWeakSpaceOfSurjective`, `WeakDual.homeomorphWeakSpaceOfSurjective`, and `WeakDual.angelicSpace_of_surjective_inclusionInDoubleDual` when `Function.Surjective (NormedSpace.inclusionInDoubleDual 𝕜 E)`.
5. **Weak-$*$ sequentially compact dual unit balls (`WeakDual.IsWeakStarSeqCompactBall`)**: equivalence with sequential compactness of all dual closed balls, invariance under continuous linear equivalences, and sufficient criteria from `TopologicalSpace.AngelicSpace (WeakDual 𝕜 E)`, `TopologicalSpace.SeparableSpace E`, and `Function.Surjective (NormedSpace.inclusionInDoubleDual 𝕜 E)`.
6. **Infinite-dimensional `[Nontrivial]` witnesses and hypothesis-sharpness counterexamples**: `lp (fun _ : ℕ ↦ ℝ) 2` (separable reflexive), `lp (fun _ : ℕ ↦ ℝ) 1` (separable non-reflexive), `lp (fun _ : ℝ ↦ ℝ) 2` (non-separable reflexive), and `lp (fun _ : ℕ ↦ ℝ) ∞` (whose weak space is angelic while its dual unit ball fails weak-$*$ sequential compactness and its weak-$*$ dual fails `TopologicalSpace.AngelicSpace`, alongside `Set ℕ → Bool`).

**Main declarations**

- `WeakBilin.instRegularSpace`, `WeakDual.instRegularSpace`, `WeakSpace.instRegularSpace`
- `WeakSpace.exists_seq_inclusionInDoubleDualWeak_eq_of_mem_closure_mapClusterPt`, `WeakSpace.isBounded_preimage_of_isRelCountablyCompact`, `WeakSpace.isRelCompact_of_isRelCountablyCompact`, `WeakSpace.frechetUrysohnSpace_of_isCompact`, `WeakSpace.instAngelicSpace`, `WeakSpace.isCompact_tfae`, `WeakSpace.isRelCompact_tfae`, `WeakSpace.exists_seq_tendsto_of_isRelCountablyCompact`
- `WeakDual.instAngelicSpace_of_separableSpace`, `WeakDual.isCompact_tfae_of_separableSpace`, `WeakDual.isRelCompact_tfae_of_separableSpace`
- `WeakDual.continuousLinearEquivWeakSpaceOfSurjective`, `WeakDual.homeomorphWeakSpaceOfSurjective`, `WeakDual.angelicSpace_of_surjective_inclusionInDoubleDual`, `WeakDual.isCompact_tfae_of_surjective_inclusionInDoubleDual`, `WeakDual.isRelCompact_tfae_of_surjective_inclusionInDoubleDual`
- `WeakDual.IsWeakStarSeqCompactBall`, `WeakDual.IsWeakStarSeqCompactBall.isSeqCompact_closedBall`, `WeakDual.isWeakStarSeqCompactBall_iff_forall_closedBall`, `ContinuousLinearEquiv.isWeakStarSeqCompactBall_iff`, `WeakDual.isWeakStarSeqCompactBall_of_angelicSpace`, `WeakDual.isWeakStarSeqCompactBall_of_separableSpace`, `WeakDual.isWeakStarSeqCompactBall_of_surjective_inclusionInDoubleDual`
- `lp.weakAngelic_witness_lp_two_real`, `lp.weakAngelic_witness_lp_one_real`, `lp.not_separableSpace_real_two`, `lp.weakAngelic_witness_lp_real_two`, `lp.not_isWeakStarSeqCompactBall_infty_real`, `lp.not_angelicSpace_weakDual_infty_real`, `lp.weakAngelic_counterexample_lp_infty_real`

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for angelicity of weak topologies on normed spaces and weak-star topologies on separable and reflexive duals via Eberlein-Šmulian and Pryce-Whitley arguments. (37 declarations; Pryce 1971; Whitley 1967; Fabian, Habala, Hájek et al. 2010)

**Sources**: [Floret 1980](https://doi.org/10.1007/bfb0091483), *Weakly Compact Sets*; [Kąkol, Kubiś & López-Pellicer 2011](https://doi.org/10.1007/978-1-4614-0529-0), *Descriptive Topology in Selected Topics of Functional Analysis*; [Pryce 1971](https://doi.org/10.1112/plms/s3-23.3.532), *A Device Of R. J. Whitley's Applied to Pointwise Compactness in Spaces of Continuous Functions*; [Whitley 1967](https://doi.org/10.1007/bf01350091), *An elementary proof of the Eberlein-Šmulian theorem*; [Fabian, Habala, Hájek et al. 2010](https://doi.org/10.1007/978-1-4419-7515-7), *Banach Space Theory*


### Weakly Continuous Maps and Weak Arzelà–Ascoli Compactness

`PaperLib.Analysis.LocallyConvex.WeakContinuity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LocallyConvex/WeakContinuity.lean) · 42 public theorems · 6 definitions · 829 lines

This module develops the general theory of weakly continuous maps $C^0_w(K; E) = C(K, \mathrm{WeakSpace}\,\mathbb{K}\,E)$ from a topological space $K$ into a normed or locally convex topological vector space $E$ over $\mathbb{K} \in \{\mathbb{R}, \mathbb{C}\}$ (and general topological semirings/fields where applicable).

**Main declarations**

- `WeakContinuity.WeakContinuousMap`, `WeakContinuity.weakEval`, `WeakContinuity.ofWeakContinuous`, `WeakContinuity.WeakContinuousMap.ext`: the space $C^0_w(K; E)$ and its evaluation and constructor API.
- `WeakContinuity.continuous_toWeakSpace_comp_iff`, `WeakContinuity.continuousOn_toWeakSpace_comp_iff`: characterization of weak continuity via continuity after composition with every continuous linear functional $\varphi \in E^*$.
- `WeakContinuity.isBounded_range_weakEval`, `WeakContinuity.exists_norm_weakEval_le_of_compactSpace`, `WeakContinuity.exists_norm_le_on_Icc`: uniform norm boundedness of weakly continuous maps on compact domains (including compact intervals $[a, b] \subseteq \mathbb{R}$) via the uniform boundedness principle.
- `WeakContinuity.norm_le_liminf_of_tendsto_toWeakSpace`, `WeakContinuity.norm_le_liminf_of_tendsto_toWeakSpace_seq`, `WeakContinuity.norm_le_norm_of_tendsto_toWeakSpace`: weak lower semicontinuity of the norm for general filters with eventual norm bounds and for sequences via Hahn–Banach.
- `WeakContinuity.compCLM`, `WeakContinuity.ofContinuousMap`: pushforward by continuous linear operators and the canonical embedding $C(K, E) \to C^0_w(K; E)$.
- `WeakContinuity.equicontinuous_toWeakSpace_iff`, `WeakContinuity.uniformEquicontinuous_toWeakSpace_iff`: weak equicontinuity with respect to the right uniformity on `WeakSpace 𝕜 E` characterized via equicontinuity under every dual functional.
- `WeakContinuity.exists_subseq_weakContinuousMap_of_isCompact_closure`, `WeakContinuity.exists_subseq_weakContinuousMap_of_isCompact`, `WeakContinuity.exists_subseq_weakContinuousMap_of_reflexive`: weak Arzelà–Ascoli sequential compactness for weakly equicontinuous families taking values in a weakly compact (or bounded in a reflexive space) set over a compact separable domain, yielding uniform convergence of $\varphi \circ u_{\sigma(n)}$ for every $\varphi \in E^*$ and pointwise weak convergence.
- `WeakContinuity.exists_nonconstant_weakContinuousMap_Icc_lp_two`, `WeakContinuity.tendsto_toWeakSpace_lp_single_two`, `WeakContinuity.exists_tendsto_toWeakSpace_norm_lt_liminf`, `WeakContinuity.exists_equicontinuous_weakContinuousMap_subseq_not_tendsto_norm`: non-vacuity and sharpness witnesses on $\ell^2(\mathbb{N}; \mathbb{R})$.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for weakly continuous maps from topological spaces into normed and locally convex spaces and weak Arzelà-Ascoli compactness criteria. (42 declarations; Schaefer 1971; Floret 1980; Aliprantis & Border 2006)

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Megginson 1998](https://doi.org/10.1007/978-1-4612-0603-3), *An Introduction to Banach Space Theory*; [Schaefer 1971](https://doi.org/10.1007/978-1-4684-9928-5), *Topological Vector Spaces*; [Floret 1980](https://doi.org/10.1007/bfb0091483), *Weakly Compact Sets*; [Aliprantis & Border 2006](https://doi.org/10.1007/3-540-29587-9), *Infinite Dimensional Analysis*


### Weak Hypoellipticity and Sequential Compactness of Smooth Solutions

`PaperLib.Analysis.LocallyConvex.WeakHypoelliptic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LocallyConvex/WeakHypoelliptic.lean) · 4 public theorems · 14 definitions · 1,032 lines

This module formalizes Christian Bär's interior $C^k$-by-$L^1$ estimate and sequential compactness theorem for smooth solutions of weakly hypoelliptic operators (Bär 2013, Lemma 2 and Theorem 4), together with base-case weak hypoellipticity proofs for the identity and one-dimensional derivative operators, all proved under standard Lean axioms.

**Main declarations**

- `MeasureTheory.IsWeaklyHypoelliptic.exists_c_k_bound_of_isCompact`, `MeasureTheory.IsWeaklyHypoelliptic.exists_subseq_tendsto_contDiff`: Bär's interior $C^k$-by-$L^1$ bound and sequential compactness in $C^\infty(\Omega, E)$.
- `MeasureTheory.isWeaklyHypoelliptic_id`, `MeasureTheory.isWeaklyHypoelliptic_deriv1D`: base-case weakly hypoelliptic operators.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for interior C^k-by-L^1 estimates, sequential compactness of smooth solutions for weakly hypoelliptic operators, and base-case differential operators. (4 declarations; Hörmander 1967; Trèves 1967; Brezis 2010)

**Sources**: [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Hörmander 2005](https://doi.org/10.1007/b138375), *The Analysis of Linear Partial Differential Operators II*; [Hörmander 1967](https://doi.org/10.1007/bf02392081), *Hypoelliptic second order differential equations*; [Trèves 1967](https://doi.org/10.1007/978-3-642-87371-3), *Locally Convex Spaces and Linear Partial Differential Equations*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*


### Weak and Strong `p`-Summability, `(q, p)`-Convergent Maps, `p`-Angelicity, and Compactness

`PaperLib.Analysis.LocallyConvex.WeakSequence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LocallyConvex/WeakSequence.lean) · 112 public theorems · 15 definitions · 1,432 lines

Sequence-space summability (`lp.IsSeqInLpOrC0`, `WeakSpace.IsWeaklyPSummable`, `WeakDual.IsWeakStarPSummable`, `LocallyConvex.IsStronglyPSummable`), `(q, p)`-convergent linear maps (`LinearMap.IsQPConvergent`), weak sequential `p`-compactness / `p`-angelicity, the Schur property (`LocallyConvex.HasSchurProperty`), weak-to-norm finite-rank rigidity, `ℓ_p` / `c₀` compactness criteria, and nontrivial witnesses on `EuclideanSpace ℝ (Fin 2)`, `ℓ²(ℕ, ℝ)`, and `ℓ¹(ℕ, ℝ)`.

**Main declarations**

- `lp.IsSeqInLpOrC0`, `lp.IsSeqInLpOrC0.mono`, `lp.IsSeqInLpOrC0.coord_of_basis`, `Finset.exists_sum_norm_ge`
- `WeakSpace.IsWeaklyPSummable`, `WeakSpace.IsWeaklyPConvergent`, `WeakSpace.IsWeaklyPCauchySeq`, `WeakDual.IsWeakStarPSummable`, `LocallyConvex.IsStronglyPSummable`, `LinearMap.IsQPConvergent`
- `WeakSpace.IsWeaklySeqPCompact`, `WeakSpace.IsRelWeaklySeqPCompact`, `WeakSpace.IsWeaklySeqPPrecompact`, `WeakSpace.IsWeaklySeqPComplete`, `WeakSpace.IsWeaklySeqPAngelic`, `WeakSpace.IsWeaklyPAngelic`
- `LocallyConvex.HasSchurProperty`, `LocallyConvex.hasSchurProperty_iff_isRelSeqCompact`, `LocallyConvex.IsSeqPrecompact`, `ContinuousLinearMap.finiteDimensional_range_of_le_weakSpace`, `lp.isCompact_closure_iff_tendsto_tail`, `ZeroAtInftyContinuousMap.isCompact_closure_iff_tendsto_coord`
- `LocallyConvex.weakSequence_witness_euclidean_fin_two`, `LocallyConvex.weakSequence_witness_lp_two`, `LocallyConvex.weakSequence_witness_lp_one`

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for weak, weak-star, and strong p-summability, (q, p)-convergent linear maps, weak sequential p-compactness, and p-angelicity. (112 declarations; Sinha & Karn 2002; Cohen 1973; Galicer, Lassalle & Turco 2012; Jameson 1987)

**Sources**: [Diestel, Jarchow & Tonge 1995](https://doi.org/10.1017/cbo9780511526138), *Absolutely Summing Operators*; [Diestel 1984](https://doi.org/10.1007/978-1-4612-5200-9), *Sequences and Series in Banach Spaces*; [Sinha & Karn 2002](https://doi.org/10.4064/sm150-1-3), *Compact operators whose adjoints factor through subspaces of lp*; [Cohen 1973](https://doi.org/10.1007/bf01427941), *Absolutely p-summing, p-nuclear operators and their conjugates*; [Galicer, Lassalle & Turco 2012](https://doi.org/10.4064/sm211-3-8), *The ideal of p-compact operators: a tensor product approach*; [Jameson 1987](https://doi.org/10.1017/cbo9780511569166), *Summing and Nuclear Norms in Banach Space Theory*


### Normal Cones and Weakly Normal Decompositions in Locally Convex Spaces

`PaperLib.Analysis.LocallyConvex.WeaklyNormalCone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LocallyConvex/WeaklyNormalCone.lean) · 11 public theorems · 4 definitions · 524 lines

This module proves Schaefer's theorem on weakly normal cones (Schaefer, *Topological Vector Spaces*, Chapter V, §3, Corollary 3.1): if `C` is a normal pointed convex cone in a real locally convex space `E`, then every continuous linear functional `L : E →L[ℝ] ℝ` can be written as a difference `L = L₁ - L₂` of two `C`-positive continuous linear functionals `L₁, L₂ : E →L[ℝ] ℝ`.

**Main declarations**

- `PointedCone.IsSeminormNormal`, `PointedCone.isSeminormNormal_def`, `PointedCone.isSeminormNormal_iff`, `PointedCone.IsSeminormNormal.of_withSeminorms`: normality of a pointed convex cone via generating `C`-monotone seminorms.
- `PointedCone.exists_sub_nonneg_continuousLinearMap_of_withSeminorms`, `PointedCone.IsSeminormNormal.exists_sub_nonneg_continuousLinearMap`: Schaefer's weak-normality decomposition theorem for seminorm-normal cones.
- `LocallyConvex.IsTopNormalCone.isSeminormNormal_positive`, `PointedCone.IsSeminormNormal.isTopNormalCone`, `LocallyConvex.IsTopNormalCone.exists_sub_nonneg_continuousLinearMap`: equivalence with topological normality in locally convex ordered spaces and the corresponding weak-normality decomposition.
- `PointedCone.exists_sub_nonneg_pi_fin_two_real_witness`, `PointedCone.lexConeProdReal`, `PointedCone.not_exists_sub_nonneg_lexConeProdReal`: non-vacuity and sharpness witnesses on `Fin 2 → ℝ` and `ℝ × ℝ`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for seminorm-normal pointed convex cones and Schaefer's theorem decomposing continuous linear functionals as differences of positive continuous functionals. (11 declarations; Aliprantis & Burkinshaw 2006; Klee 1955; Fremlin 1974)

**Sources**: [Schaefer 1971](https://doi.org/10.1007/978-1-4684-9928-5), *Topological Vector Spaces*; [Aliprantis & Tourky 2007](https://doi.org/10.1090/gsm/084), *Cones and Duality*; [Aliprantis & Burkinshaw 2006](https://doi.org/10.1007/978-1-4020-5008-4), *Positive Operators*; [Klee 1955](https://doi.org/10.1090/s0002-9939-1955-0068113-7), *Separation Properties of Convex Cones*; [Fremlin 1974](https://doi.org/10.1017/cbo9780511897207), *Topological Riesz Spaces and Measure Theory*


### Weighted $\ell_w^\infty$ Sequence Spaces and Sesquilinear Dual-Pair Completions

`PaperLib.Analysis.LocallyConvex.WeightedSequence.DualPairCompletion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LocallyConvex/WeightedSequence/DualPairCompletion.lean) · 45 public theorems · 20 definitions · 874 lines

Graduate-level locally convex and Banach sequence-space foundations for positive-weight sup-norm sequence spaces $\ell_w^\infty(X; \mathbb{K})$ and separated uniform completions of vector spaces equipped with a weak topology $\sigma(\mathcal{T}, V)$ induced by a sesquilinear dual pairing (see R. Meise & D. Vogt, *Introduction to Functional Analysis*, Oxford Graduate Texts in Mathematics, vol. 2, Clarendon Press, Oxford, 1997, Ch. 22–27, and H. H. Schaefer & M. P. Wolff, *Topological Vector Spaces*, 2nd ed., Springer, 1999, Ch. IV):

1. **Weighted sequence spaces $\ell_w^\infty(X; \mathbb{K})$ (`WeightedSequence`)**: Given a strictly positive weight function $w : X \to \mathbb{R}_{>0}$ (`WeightedSequence.IsPosWeight w`) and an archimedean scalar field `[RCLike 𝕜]`, we define the $\mathbb{K}$-vector space `WeightedSequence.WeightedLInfty 𝕜 w` of sequences $\alpha : X \to \mathbb{K}$ such that $(\alpha_k w(k))_{k \in X} \in \ell^\infty(X; \mathbb{K})$, construct its canonical linear isometric isomorphism `WeightedSequence.weightedLInftyEquivLp : WeightedLInfty 𝕜 w ≃ₗᵢ[𝕜] lp (fun _ : X ↦ 𝕜) ∞`, establish Banach space completeness (`CompleteSpace (WeightedLInfty 𝕜 w)`), and record sup-norm and coordinatewise bounds.
2. **Sesquilinear dual pairs and weak-topology completions (`LocallyConvex`)**: Given a $\mathbb{K}$-linear / conjugate-linear sesquilinear pairing $B : \mathcal{T} \to_{\mathbb{K}} V \to_{\mathbb{K}}^{\star} \mathbb{K}$, we define the dual-pair non-degeneracy predicate `LocallyConvex.SesqDualPair B`, equip $\mathcal{T}$ with the locally convex $\sigma(\mathcal{T}, V)$-topology generated by the seminorms $x \mapsto \|B(x, v)\|$ (`LocallyConvex.WeakSigma B`), prove that it is Hausdorff whenever $B$ is left-separating and metrizable whenever $V$ admits a countable Hamel basis, pass to its separated uniform completion `LocallyConvex.WeakSigmaCompletion B`, and construct the unique continuous linear extensions `LocallyConvex.extFunctional B v` together with the extended sesquilinear form `LocallyConvex.extSesqForm B` on `WeakSigmaCompletion B × V`, proving conjugate-linearity in the second slot and non-degeneracy in the first slot.

**Main declarations**

- `WeightedSequence.IsPosWeight`, `WeightedSequence.WeightedLInfty`, `WeightedSequence.weightedLInftySubmodule`, `WeightedSequence.weightedLInftyToLp`, `WeightedSequence.weightedLInftyOfLp`, `WeightedSequence.weightedLInftyLinearEquiv`, `WeightedSequence.weightedLInftyEquivLp`, `WeightedSequence.norm_weightedLInfty_eq_ciSup`, `WeightedSequence.norm_mul_weight_le_norm`, `WeightedSequence.norm_apply_le_norm_mul_inv`, `WeightedSequence.weightedLInftyOfBound`, `WeightedSequence.weightedLInftyOfBound_apply`, `WeightedSequence.norm_weightedLInftyOfBound_le`, `WeightedSequence.isPosWeight_const_one`, `WeightedSequence.not_isPosWeight_zero`
- `LocallyConvex.SesqDualPair`, `LocallyConvex.sesqLeftFunctional`, `LocallyConvex.weakSigmaSeminorm`, `LocallyConvex.weakSigmaSeminormFamily`, `LocallyConvex.WeakSigma`, `LocallyConvex.WeakSigma.equiv`, `LocallyConvex.WeakSigma.seminorm`, `LocallyConvex.WeakSigma.seminormFamily`, `LocallyConvex.WeakSigma.withSeminorms`, `LocallyConvex.WeakSigma.t2Space_of_separatingLeft`, `LocallyConvex.WeakSigma.tendsto_iff_forall_pairing_tendsto`, `LocallyConvex.WeakSigma.withSeminorms_basis`, `LocallyConvex.WeakSigma.firstCountableTopology_of_countable_basis`, `LocallyConvex.WeakSigma.metrizableSpace_of_countable_basis`, `LocallyConvex.WeakSigma.continuous_eval`, `LocallyConvex.WeakSigma.uniformContinuous_eval`, `LocallyConvex.WeakSigmaCompletion`, `LocallyConvex.completionSeminormFamily`, `LocallyConvex.completion_withSeminorms`, `LocallyConvex.WeakSigmaCompletion.metrizableSpace_of_countable_basis`, `LocallyConvex.extFunctional`, `LocallyConvex.extFunctional_coe`, `LocallyConvex.extFunctional_unique`, `LocallyConvex.extSesqForm`, `LocallyConvex.extSesqForm_apply`, `LocallyConvex.extSesqForm_coe`, `LocallyConvex.completionSeminormFamily_apply`, `LocallyConvex.WeakSigmaCompletion.tendsto_iff_forall_pairing_tendsto`, `LocallyConvex.extSesqForm_nondegenerate_left`, `LocallyConvex.sesqDualPair_inner_euclideanSpace_fin_two`, `LocallyConvex.not_sesqDualPair_zero_euclideanSpace_fin_two`

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for weighted sup-norm sequence spaces and separated uniform completions under weak topologies induced by sesquilinear dual pairs. (45 declarations; Köthe 1983; Jarchow 1981; Dieudonné 1942)

**Sources**: [Schaefer 1971](https://doi.org/10.1007/978-1-4684-9928-5), *Topological Vector Spaces*; [Meise & Vogt 1997](https://doi.org/10.1093/oso/9780198514855.001.0001), *Introduction to Functional Analysis*; [Köthe 1983](https://doi.org/10.1007/978-3-642-64988-2), *Topological Vector Spaces I*; [Jarchow 1981](https://doi.org/10.1007/978-3-322-90559-8), *Locally Convex Spaces*; [Dieudonné 1942](https://doi.org/10.24033/asens.895), *La dualité dans les espaces vectoriels topologiques*


