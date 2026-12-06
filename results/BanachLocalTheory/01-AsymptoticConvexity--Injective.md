# Banach Local Theory — AsymptoticConvexity – Injective

Area `PaperLib.Analysis.BanachLocalTheory` of DeepMind's PaperLib: 95 modules, 1,706 public theorems, 379 definitions. This file is part 1 of 2 (36 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AsymptoticConvexity` | 53 | Asymptotic Uniform Convexity, Power-Type Moduli, and Asymptotic Midpoint Uniform Convexity |
| `Auerbach` | 27 | Auerbach Biorthogonal Systems, Determinant Extremals, and Taylor–Foguel Projections |
| `BanachMazur` | 27 | Banach–Mazur Distance: Duality, Finite `ℓ_p` Geometry, Sharpness, and Local Reflexivity |
| `BasisSummability` | 19 | Unconditional Basis Summability Index and Cotype Domination |
| `BleiFractional` | 0 | Compatibility Forwarding Shim: `PaperLib.Analysis.BanachLocalTheory.BleiFractional` |
| `BleiMixedNorm` | 22 | Mixed-Norm Minkowski, Blei's Inequality, and Multilinear Bohnenblust--Hille |
| `BlockConcentration` | 5 | Block concentration for `(q, 1)`-summing spaces |
| `BlockSimplexVolume` | 10 | Volume of Block $\ell_1 / \ell_\infty$ Simplices |
| `BrunelSucheston` | 13 | Brunel--Sucheston Spreading Model Extraction and Difference Sequences |
| `BundleGraphEmbedding` | 33 | Good $\ell_p$-Trees and Bi-Lipschitz Embeddings of Countably Branching Bundle Graphs |
| `ChalmersLewicki` | 7 | Chalmers–Lewicki Trace Characterization for Maximal Relative Projection Constants |
| `ChalmersMetcalf` | 17 | Chalmers–Metcalf Trace Duality and $\ell_\infty$-Isometric Projection Formulas |
| `ComplexDvoretzky` | 2 | Complex/Real Dvoretzky Embeddings and Exponent-Limit Stability |
| `ComplexLpDistance` | 35 | Complex Finite-Dimensional Lp Banach-Mazur Distances, Matrix Riesz-Thorin, |
| `CotypeFactorization` | 16 | Maurey--Pisier Cotype Factorization and `(q, 1)`-Summing Identity Characterizations |
| `CrudeRepresentability` | 31 | Finite Crude Representability and Local Minimality |
| `DeregowskaLewandowska` | 11 | The Deręgowska–Lewandowska Upper Bound and Planar Maximal Projection Evaluation |
| `DiscreteConcentration` | 6 | Discrete Efron--Stein Concentration and Exact Lower Median |
| `DorDisjoint` | 0 | Compatibility Forwarding Shim: `PaperLib.Analysis.BanachLocalTheory.DorDisjoint` |
| `DorDualSeparation` | 5 | Dual Separation and Weak-* Compactness for Dor's Disjointness Lemma |
| `Dvoretzky` | 16 | Gaussian Lipschitz Concentration, Milman's Section Theorem, and Dvoretzky's Theorem |
| `DvoretzkySection` | 19 | Quantitative Dvoretzky Sections: Milman's `O(log N)`, `ℓ_∞^N` Sharpness, and Gordon–Schechtman |
| `GaussianChaining` | 4 | Schechtman's Gaussian Chaining for Optimal Dvoretzky Sections over `ℝ` and `ℂ` |
| `GaussianChainingT` | 3 | Martingale Chaining for Gaussian Blocks and Rademacher Comparison |
| `GaussianCotype` | 1 | Talagrand's Full Gaussian Cotype `q` Theorem |
| `GaussianTail` | 10 | Gaussian Tail Moments and Operator Contraction |
| `GreedyCotype` | 11 | Greedy Subspace Extraction and Equal-Norm Gaussian Cotype |
| `GreedyMaurey` | 0 | Compatibility Forwarding Shim: `PaperLib.Analysis.BanachLocalTheory.GreedyMaurey` |
| `GrunbaumProjection` | 15 | Grünbaum's Two-Dimensional Hilbert Projection Bound and the Chalmers–Lewicki Theorem |
| `HilbertEllipsoid` | 29 | Hilbert Ellipsoids and Non-Ellipsoidal Null Sequences in Banach Spaces |
| `Hitczenko` | 24 | Hitczenko's `L^p` Rademacher Sum Inequality |
| `Injective/Basic` | 55 | $\lambda$-Injective Banach Spaces and Complemented Subspaces |
| `Injective/HyperplaneProjection` | 36 | Hyperplane Projections and the Blatter–Cheney Formula on $\ell_\infty(\mathbb{N}, \mathbb{K})$ |
| `Injective/LinftyUnitInterval` | 19 | Metric Injectivity, Squareness, and $\ell_\infty$ Embeddings for $L^\infty([0, 1])$ |
| `Injective/NonAttainedHyperplane` | 32 | Closed Hyperplanes in $\ell_\infty(\mathbb{N}, \mathbb{K})$ with Unattained Projection Constants |
| `Injective/SeparableDualEmbedding` | 3 | Isometric Embedding of Strong Duals of Separable Normed Spaces into $\ell_\infty$ |

### Asymptotic Uniform Convexity, Power-Type Moduli, and Asymptotic Midpoint Uniform Convexity

`PaperLib.Analysis.BanachLocalTheory.AsymptoticConvexity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachLocalTheory/AsymptoticConvexity.lean) · 53 public theorems · 20 definitions · 1,014 lines

This module defines the one-sided asymptotic uniform convexity moduli (`aucModulus`, `weakStarAucModulus`), the symmetric asymptotic midpoint uniform convexity moduli (`amucModulus`, `weakStarAmucModulus`), and the totalization-free predicates (`IsAUC`, `IsAMUC`, `IsWeakStarAUC`, `IsPWeakStarAUC`, `IsWeakStarAMUC`, `IsUKKStar`, `IsSymmetricUKKStar`) on normed spaces and continuous dual spaces over `[RCLike 𝕜]` under standard Lean axioms.

**Main declarations**

- `AsymptoticConvexity.cofSubspaces`, `AsymptoticConvexity.weakStarCofSubspaces`, `AsymptoticConvexity.kerInterSubspace`, `AsymptoticConvexity.weakStarKerInterSubspace`: closed and weak$^*$-closed finite-codimensional subspace families and kernel intersections.
- `AsymptoticConvexity.aucModulusAt`, `AsymptoticConvexity.aucModulus`, `AsymptoticConvexity.IsAUC`, `AsymptoticConvexity.amucModulusAt`, `AsymptoticConvexity.amucModulus`, `AsymptoticConvexity.IsAMUC`: norm `AUC` and `AMUC` moduli and predicates.
- `AsymptoticConvexity.weakStarAucModulusAt`, `AsymptoticConvexity.weakStarAucModulus`, `AsymptoticConvexity.IsWeakStarAUC`, `AsymptoticConvexity.IsPWeakStarAUC`, `AsymptoticConvexity.weakStarAmucModulusAt`, `AsymptoticConvexity.weakStarAmucModulus`, `AsymptoticConvexity.IsWeakStarAMUC`: weak$^*$ `AUC^*`, `p`-`AUC^*`, and `AMUC^*` moduli and predicates.
- `AsymptoticConvexity.IsUKKStar`, `AsymptoticConvexity.IsSymmetricUKKStar`: weak$^*$ uniform Kadec--Klee and symmetric weak$^*$ uniform Kadec--Klee properties.
- `AsymptoticConvexity.isAUC_iff_modulus_pos`, `AsymptoticConvexity.isAMUC_iff_modulus_pos`, `AsymptoticConvexity.isWeakStarAUC_iff_modulus_pos`, `AsymptoticConvexity.isPWeakStarAUC_iff_modulus_ge`, `AsymptoticConvexity.isWeakStarAMUC_iff_modulus_pos`, `AsymptoticConvexity.IsPWeakStarAUC.isWeakStarAUC`, `AsymptoticConvexity.weakStarAucModulus_le_self`: modulus characterizations, implications, and upper bound.
- `AsymptoticConvexity.isPWeakStarAUC_lp_two`, `AsymptoticConvexity.isWeakStarAUC_lp_two`, `AsymptoticConvexity.not_isWeakStarAMUC_lp_one`: `2`-`AUC^*` on `ℓ₂(ℕ, ℝ)` and `ℓ₁(ℕ, ℝ)` sharpness.

**Literature-linked results**

- *theorem, close match* — Establishes basic lattice, monotonicity, duality, and equivalence relations among asymptotic uniform convexity moduli and weak-star Kadec-Klee properties. (53 declarations; Knaust, Odell & Schlumprecht 1999; Odell & Schlumprecht 1994)

**Sources**: [Fabian, Habala, Hájek et al. 2001](https://doi.org/10.1007/978-1-4757-3480-5), *Functional Analysis and Infinite-Dimensional Geometry*; [Albiac & Kalton 2016](https://doi.org/10.1007/978-3-319-31557-7), *Topics in Banach Space Theory*; [Knaust, Odell & Schlumprecht 1999](https://doi.org/10.1023/a:1009786603119), *On Asymptotic Structure, the Szlenk Index and UKK Properties in Banach Spaces*; [Odell & Schlumprecht 1994](https://doi.org/10.1007/bf02398436), *The distortion problem*


### Auerbach Biorthogonal Systems, Determinant Extremals, and Taylor–Foguel Projections

`PaperLib.Analysis.BanachLocalTheory.Auerbach` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachLocalTheory/Auerbach.lean) · 27 public theorems · 2 definitions · 531 lines

This module develops Auerbach biorthogonal systems and Auerbach bases in finite-dimensional normed spaces, together with their coordinate norm geometry, Hahn–Banach extension from subspaces to ambient normed spaces, and the Taylor–Foguel linear projection bound `‖P‖ ≤ dim M`.

**Main declarations**

- `TauCeti.IsAuerbachSystem`: Auerbach biorthogonal system `(x, f)` with unit vector norms, unit functional norms, and Kronecker pairing `f i (x j) = if i = j then 1 else 0`.
- `Module.Basis.IsAuerbach`: Auerbach basis predicate on `b : Module.Basis ι 𝕜 E` in a finite-dimensional normed space over a complete nontrivially normed field.
- `TauCeti.IsAuerbachSystem.linearIndependent`: linear independence of the primal family of an Auerbach system.
- `Module.Basis.IsAuerbach.norm_repr_le`, `Module.Basis.IsAuerbach.norm_le_sum_norm_repr`, `Module.Basis.IsAuerbach.norm_toLp_top_repr_le`, `Module.Basis.IsAuerbach.norm_le_norm_toLp_one_repr`: coordinate bounds and the `ℓ_∞`–`ℓ_1` (`PiLp ∞`–`PiLp 1`) coordinate norm sandwich.
- `TauCeti.IsAuerbachSystem.map`, `Module.Basis.IsAuerbach.map`: transport of Auerbach systems and Auerbach bases across linear isometric equivalences `E ≃ₗᵢ[𝕜] F`.
- `TauCeti.exists_isAuerbach_basis`: Auerbach's theorem giving an Auerbach basis indexed by `Fin (Module.finrank 𝕜 E)` for every finite-dimensional normed space over `[RCLike 𝕜]`.
- `Submodule.exists_isAuerbachSystem`: Hahn–Banach ambient Auerbach system for any finite-dimensional subspace `M` of a normed space `X`.
- `Submodule.exists_projection_norm_le_finrank`, `Submodule.exists_isIdempotentElem_range_eq_norm_le_finrank`: Taylor–Foguel finite-dimensional linear retraction and idempotent projection of operator norm at most `Module.finrank 𝕜 M`.
- `TauCeti.exists_orthonormal_fin_of_not_finiteDimensional`: every infinite-dimensional inner product space over `ℝ` or `ℂ` contains an orthonormal family of any finite length `n`.
- `TauCeti.exists_isAuerbach_euclideanSpace_fin_two`, `TauCeti.exists_not_isAuerbach_euclideanSpace_fin_two`: positive and negative non-vacuity witnesses on `EuclideanSpace ℝ (Fin 2)`.

**Literature-linked results**

- *theorem, close match* — Proves Auerbach's lemma guaranteeing normalized biorthogonal bases in every finite-dimensional normed space together with coordinate norm and projection bounds. (27 declarations; Taylor 1947; Pełczyński 1960)

**Sources**: [Lindenstrauss & Tzafriri 1977](https://doi.org/10.1007/978-3-642-66557-8), *Classical Banach Spaces I*; [Megginson 1998](https://doi.org/10.1007/978-1-4612-0603-3), *An Introduction to Banach Space Theory*; [Wojtaszczyk 1991](https://doi.org/10.1017/cbo9780511608735), *Banach Spaces for Analysts*; [Taylor 1947](https://doi.org/10.1090/s0002-9904-1947-08855-8), *A geometric theorem and its application to biorthogonal systems*; [Pełczyński 1960](https://doi.org/10.4064/sm-19-2-209-228), *Projections in certain Banach spaces*


### Banach–Mazur Distance: Duality, Finite `ℓ_p` Geometry, Sharpness, and Local Reflexivity

`PaperLib.Analysis.BanachLocalTheory.BanachMazur` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachLocalTheory/BanachMazur.lean) · 27 public theorems · 4 definitions · 777 lines

This module develops four structural pillars of Banach–Mazur geometry in the local theory of Banach spaces:

1. **Duality of the Banach–Mazur distance (`thm:blt-banach-mazur-dual`):** every continuous linear isomorphism `T : E ≃L[𝕜] F` induces the contravariant adjoint isomorphism `T.strongDualEquiv : StrongDual 𝕜 F ≃L[𝕜] StrongDual 𝕜 E` preserving both forward and inverse operator norms over `𝕜 ∈ {ℝ, ℂ}`, giving `d_BM(E*, F*) ≤ d_BM(E, F)` for isomorphic spaces and exact equality `d_BM(E*, F*) = d_BM(E, F)` (together with `Nonempty (E* ≃L[𝕜] F*) ↔ Nonempty (E ≃L[𝕜] F)`) for reflexive spaces, in particular for all finite-dimensional spaces.
2. **Exact operator norms and Banach–Mazur bounds between finite-dimensional `ℓ_p` spaces (`thm:blt-banach-mazur-lp`):** for the formal identity `PiLp.idCLM 𝕜 ι p q : PiLp p (fun _ : ι ↦ 𝕜) →L[𝕜] PiLp q (fun _ : ι ↦ 𝕜)` across `1 ≤ p, q ≤ ∞` on a nonempty finite index set `ι` of cardinality `n = Fintype.card ι`, `‖id_{p,q}‖ = 1` when `p ≤ q` and `‖id_{p,q}‖ = n^(q⁻¹.toReal - p⁻¹.toReal)` when `q < p`, yielding `d_BM(ℓ_p(ι, 𝕜), ℓ_q(ι, 𝕜)) ≤ n^|p⁻¹.toReal - q⁻¹.toReal|` and the Euclidean specialization `d_BM(ℓ_p(ι, 𝕜), EuclideanSpace 𝕜 ι) ≤ n^|p⁻¹.toReal - 2⁻¹| ≤ √n`.
3. **Exact planar evaluations witnessing sharpness of John's `√n` bound (`thm:blt-banach-mazur-two-dim`):** over `ℝ`, `d_BM(ℓ_∞^2(ℝ), ℓ_2^2(ℝ)) = √2` and `d_BM(ℓ_1^2(ℝ), ℓ_2^2(ℝ)) = √2` via the Euclidean parallelogram identity on extremal corner/coordinate pairs.
4. **Bidual subspace approximation via local reflexivity (`thm:blt-banach-mazur-local-reflexivity`):** if `E` is finitely representable in `X` over `𝕜 ∈ {ℝ, ℂ}`, then `E**` is finitely representable in `X` and every finite-dimensional subspace `S ⊆ E**` lies within Banach–Mazur distance `< 1 + ε` of an isomorphic subspace `G ⊆ X`.

**Main declarations**

- `ContinuousLinearEquiv.strongDualEquiv`: contravariant Banach adjoint equivalence `StrongDual 𝕜 F ≃L[𝕜] StrongDual 𝕜 E` induced by `T : E ≃L[𝕜] F`, with `@[simp]` evaluation, inverse, identity, composition, and norm preservation lemmas.
- `TauCeti.banachMazurDist_strongDual_le`, `TauCeti.nonempty_strongDual_equiv_iff_of_surjective`, `TauCeti.banachMazurDist_strongDual_eq_of_surjective`, `TauCeti.banachMazurDist_strongDual_eq`: duality inequality and exact reflexive / finite-dimensional duality invariance of `TauCeti.banachMazurDist`.
- `PiLp.idCLM`, `PiLp.idCLE`: continuous linear identity map and equivalence between finite `PiLp p` and `PiLp q` spaces, with `@[simp]` `_apply`, `_symm`, `idCLM_self`, `idCLM_comp`, `PiLp.norm_idCLM_of_le` (`= 1` for `p ≤ q`), and `PiLp.norm_idCLM_of_lt` (`= (Fintype.card ι : ℝ) ^ ((q⁻¹).toReal - (p⁻¹).toReal)` for `q < p`).
- `TauCeti.banachMazurDist_piLp_le`, `TauCeti.banachMazurDist_piLp_euclideanSpace_le`: power-law Banach–Mazur upper bounds between finite `ℓ_p` spaces and Euclidean specializations.
- `TauCeti.banachMazurDist_piLp_top_fin_two_euclideanSpace`, `TauCeti.banachMazurDist_piLp_one_fin_two_euclideanSpace`: exact evaluations `= √2` in dimension `2` over `ℝ`.
- `TauCeti.FinitelyRepresentable.doubleDual_left`, `TauCeti.FinitelyRepresentable.exists_submodule_banachMazurDist_lt_of_doubleDual`, `TauCeti.exists_submodule_banachMazurDist_lt_doubleDual`: local reflexivity consequences for finite representability and Banach–Mazur approximation of bidual subspaces.

**Literature-linked results**

- *theorem, close match* — Establishes duality symmetry of the Banach-Mazur distance on reflexive and finite-dimensional spaces and computes operator norms and distances between finite-dimensional Lp spaces. (27 declarations; Lindenstrauss & Pełczyński 1968; Gluskin 1981)

**Sources**: [Pisier 1989](https://doi.org/10.1017/cbo9780511662454), *The Volume of Convex Bodies and Banach Space Geometry*; [Wojtaszczyk 1991](https://doi.org/10.1017/cbo9780511608735), *Banach Spaces for Analysts*; [Albiac & Kalton 2016](https://doi.org/10.1007/978-3-319-31557-7), *Topics in Banach Space Theory*; [Lindenstrauss & Pełczyński 1968](https://doi.org/10.4064/sm-29-3-275-326), *Absolutely summing operators in Lp-spaces and their applications*; [Gluskin 1981](https://doi.org/10.1007/bf01082381), *Diameter of the Minkowski compactum is approximately equal to n*


### Unconditional Basis Summability Index and Cotype Domination

`PaperLib.Analysis.BanachLocalTheory.BasisSummability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachLocalTheory/BasisSummability.lean) · 19 public theorems · 2 definitions · 397 lines

Flags: 1 formalization caveat

This module develops the summability index `μ_b ∈ [0, ∞]` of an unconditional Schauder basis `b`, proves that the Rademacher cotype index dominates `μ_b` whenever the basis vectors are uniformly bounded away from zero in norm (in particular for every semi-normalized unconditional basis), evaluates `μ` on the canonical unit coordinate basis of `ℓ^p(ℕ, 𝕜)` (`1 ≤ p < ∞`), and constructs a dyadically rescaled unconditional basis of `ℓ^2(ℕ, 𝕜)` refuting the bound without a positive lower norm bound.

**Main declarations**

- `UnconditionalSchauderBasis.summabilityIndex`, `UnconditionalSchauderBasis.summabilityIndex_def`, `UnconditionalSchauderBasis.hasSum_smul_basis_iff_coord`, `UnconditionalSchauderBasis.summabilityIndex_eq_sInf_hasSum`, `UnconditionalSchauderBasis.summabilityIndex_le_of_forall_summable`, `UnconditionalSchauderBasis.summable_norm_coord_rpow_of_summabilityIndex_lt`, `UnconditionalSchauderBasis.summable_norm_coord_rpow_iff_memℓp`, `UnconditionalSchauderBasis.summabilityIndex_reindex`, `UnconditionalSchauderBasis.summabilityIndex_eq_of_isEquivalent`: the basis summability index, its core characterization and order API, and invariance under reindexing and equivalence.
- `UnconditionalSchauderBasis.tsum_norm_coord_rpow_le_of_hasCotype`, `UnconditionalSchauderBasis.summable_norm_coord_rpow_of_hasCotype`, `UnconditionalSchauderBasis.summabilityIndex_le_cotypeIndex_of_forall_le_norm`, `UnconditionalSchauderBasis.summabilityIndex_le_cotypeIndex`: cotype domination of basis coordinate summability under a uniform positive lower bound on `‖b i‖`.
- `UnconditionalSchauderBasis.summabilityIndex_lp`: exact evaluation `μ = p` on the canonical unconditional basis of `ℓ^p(ℕ, 𝕜)` (`1 ≤ p < ∞`).
- `lp.dyadicScaledUnconditionalBasis`, `lp.dyadicScaledUnconditionalBasis_apply`, `lp.dyadicScaledUnconditionalBasis_coord_apply`, `lp.norm_dyadicScaledUnconditionalBasis`, `lp.not_isSeminormalized_dyadicScaledUnconditionalBasis`, `lp.summabilityIndex_dyadicScaledUnconditionalBasis_eq_top`, `lp.cotypeIndex_lt_summabilityIndex_dyadicScaledUnconditionalBasis`: sharpness counterexample on `ℓ^2(ℕ, 𝕜)` showing that removing the uniform positive lower bound on `‖b i‖` breaks `b.summabilityIndex ≤ TauCeti.cotypeIndex X`.

**Literature-linked results**

- *theorem, close match* — Proves invariance of the unconditional basis summability index under reindexing and basis equivalence, and establishes that the summability index never exceeds the cotype index. (19 declarations; Maurey & Pisier 1976; Hoffmann-Jørgensen 1974)

**Sources**: [Lindenstrauss & Tzafriri 1977](https://doi.org/10.1007/978-3-642-66557-8), *Classical Banach Spaces I*; [Albiac & Kalton 2016](https://doi.org/10.1007/978-3-319-31557-7), *Topics in Banach Space Theory*; [Maurey & Pisier 1976](https://doi.org/10.4064/sm-58-1-45-90), *Séries de variables aléatoires vectorielles indépendantes et propriétés géométriques des espaces de Banach*; [Hoffmann-Jørgensen 1974](https://doi.org/10.4064/sm-52-2-159-186), *Sums of independent Banach space valued random variables*


### Compatibility Forwarding Shim: `PaperLib.Analysis.BanachLocalTheory.BleiFractional`

`PaperLib.Analysis.BanachLocalTheory.BleiFractional` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachLocalTheory/BleiFractional.lean) · 0 public theorems · 1 definitions · 20 lines

Backward-compatible forwarding shim re-exporting all public declarations from the canonical module `PaperLib.Analysis.Normed.BleiFractional`.

**Public declarations** (extracted from source; the module docstring lists none)

`bleiFractionalCompat`

**Sources**: [Ryan 2002](https://doi.org/10.1007/978-1-4471-3903-4), *Introduction to Tensor Products of Banach Spaces*; [Diestel, Jarchow & Tonge 1995](https://doi.org/10.1017/cbo9780511526138), *Absolutely Summing Operators*; [Blei 1979](https://doi.org/10.5802/aif.744), *Fractional cartesian products of sets*; [Defant, Frerick, Ortega-Cerdà et al. 2011](https://doi.org/10.4007/annals.2011.174.1.13), *The Bohnenblust-Hille inequality for homogeneous polynomials is hypercontractive*


### Mixed-Norm Minkowski, Blei's Inequality, and Multilinear Bohnenblust--Hille

`PaperLib.Analysis.BanachLocalTheory.BleiMixedNorm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachLocalTheory/BleiMixedNorm.lean) · 22 public theorems · 12 definitions · 981 lines

Flags: 1 formalization caveat

This module establishes the mixed-norm Minkowski inequality, Blei's mixed-norm inequality, and the multilinear Bohnenblust--Hille inequality with exponential constant `(√3) ^ (k - 1)`:

1. **Mixed-norm Minkowski inequality** (`Real.sum_rpow_sum_rpow_le_mixed`): for `1 ≤ p ≤ q` and nonnegative `a : α → β → ℝ`, `(∑ y ∈ t, (∑ x ∈ s, a x y ^ p) ^ (q / p)) ^ (1 / q) ≤` `(∑ x ∈ s, (∑ y ∈ t, a x y ^ q) ^ (p / q)) ^ (1 / p)`.
2. **`k`-fold Hölder inequality** (`Real.sum_prod_le_prod_sum_rpow`) and **Blei's mixed-norm inequality** (`Real.blei_mixed_norm_le`) at the Bohnenblust--Hille exponent `TauCeti.bhExponent k = 2 * k / (k + 1)`.
3. **Multilinear Bohnenblust--Hille inequality** (`TauCeti.bh_multilinear_rpow_le`) for real multilinear forms bounded on Boolean sign vectors, together with its `MultilinearMap` corollaries (`TauCeti.bh_multilinearMap_rpow_le_of_bool`, `TauCeti.bh_multilinearMap_rpow_le`).
4. **Non-vacuity and sharpness witnesses**: exact attainment of `Real.blei_mixed_norm_le` on the `2 × 2` Hadamard/Walsh bilinear tensor `x₀ y₀ + x₀ y₁ + x₁ y₀ - x₁ y₁`, active evaluation of the Bohnenblust--Hille bound at `k = 2`, strict separation in mixed-norm Minkowski, and failure of mixed-norm Minkowski when `p > q`.

**Main declarations**

- `Real.sum_rpow_sum_rpow_le_mixed`: finite mixed-norm Minkowski inequality for `1 ≤ p ≤ q`.
- `Real.sum_prod_le_prod_sum_rpow`: `k`-fold Hölder inequality for finite products.
- `TauCeti.bhExponent`, `TauCeti.bhExponent_def`, `TauCeti.one_le_bhExponent`, `TauCeti.bhExponent_lt_two`, `TauCeti.bhExponent_mono`: the Bohnenblust--Hille exponent `2 * k / (k + 1)` and its structural properties.
- `Real.blei_mixed_norm_le`: Blei's mixed-norm inequality for tensors on `Fin (m + 2) → Fin n`.
- `TauCeti.bh_multilinear_rpow_le`, `TauCeti.multilinearMap_apply_eq_sum`, `TauCeti.bh_multilinearMap_rpow_le_of_bool`, `TauCeti.bh_multilinearMap_rpow_le`: multilinear Bohnenblust--Hille inequality and its `MultilinearMap` corollaries.
- `TauCeti.hadamardBilinCoeff`, `TauCeti.hadamardBilinForm`, `TauCeti.hadamardBilinCoeff_witness`, `TauCeti.hadamardBilinForm_witness`, `Real.blei_mixed_norm_fin_two_eq`, `Real.sum_rpow_sum_rpow_mixed_strict_and_sharp`: active non-vacuity and sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Proves Blei's mixed-norm inequality, deduces the multilinear Bohnenblust-Hille inequality with explicit exponent bounds, and verifies sharpness via Hadamard bilinear forms. (22 declarations; Blei 1979; Bohnenblust & Hille 1931; Defant, Frerick, Ortega-Cerdà et al. 2011)

**Sources**: [Diestel, Jarchow & Tonge 1995](https://doi.org/10.1017/cbo9780511526138), *Absolutely Summing Operators*; [Ryan 2002](https://doi.org/10.1007/978-1-4471-3903-4), *Introduction to Tensor Products of Banach Spaces*; [Blei 1979](https://doi.org/10.5802/aif.744), *Fractional cartesian products of sets*; [Bohnenblust & Hille 1931](https://doi.org/10.2307/1968255), *On the Absolute Convergence of Dirichlet Series*; [Defant, Frerick, Ortega-Cerdà et al. 2011](https://doi.org/10.4007/annals.2011.174.1.13), *The Bohnenblust-Hille inequality for homogeneous polynomials is hypercontractive*


### Block concentration for `(q, 1)`-summing spaces

`PaperLib.Analysis.BanachLocalTheory.BlockConcentration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachLocalTheory/BlockConcentration.lean) · 5 public theorems · 5 definitions · 615 lines

Flags: 1 formalization caveat

**Public declarations** (extracted from source; the module docstring lists none)

`sign_sup_summing_of_isQPSumming_id`, `coordLinOp`, `coordLinOp_apply`, `blockExp`, `blockExp_pos`, `exists_blockExp_le`, `block_concentration_gaussian_rpow`

**Literature-linked results**

- *theorem, close match* — Establishes sign-supremum summing estimates from identity summing norms and proves Gaussian block-concentration moment bounds along the recursive exponent schedule. (5 declarations; Talagrand 1992; Gordon 1985)

**Sources**: [Diestel, Jarchow & Tonge 1995](https://doi.org/10.1017/cbo9780511526138), *Absolutely Summing Operators*; [Ledoux & Talagrand 1991](https://doi.org/10.1007/978-3-642-20212-4), *Probability in Banach Spaces*; [Talagrand 1992](https://doi.org/10.1007/bf01231344), *Cotype and (q, 1)-summing norm in a Banach space*; [Gordon 1985](https://doi.org/10.1007/bf02759761), *Some inequalities for Gaussian processes and applications*


### Volume of Block $\ell_1 / \ell_\infty$ Simplices

`PaperLib.Analysis.BanachLocalTheory.BlockSimplexVolume` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachLocalTheory/BlockSimplexVolume.lean) · 10 public theorems · 1 definitions · 453 lines

For integers $m, n \ge 0$ and radius $R \ge 0$, the **block $\ell_1$-of-$\ell_\infty$ simplex** in $(\mathbb{R}^n)^m \cong \mathrm{Fin}\, m \to \mathrm{Fin}\, n \to \mathbb{R}$ is the convex polytope \[ \Delta_{m, n}(R) \coloneqq \Bigl\{ x = (x_1, \dots, x_m) \in (\mathbb{R}^n)^m : \sum_{a=1}^m \|x_a\|_{\infty} \le R \Bigr\}. \] Under standard Lean axioms, this module computes its exact Lebesgue volume by induction on $m$ via Fubini's theorem and the polynomial Beta integral $\int_0^1 t^a (1 - t)^b \, dt = a! \, b! / (a + b + 1)!$, yielding $R^{mn} (2^n n!)^m / (mn)!$. For all integers $m, n \ge 1$ and $R \ge 0$, combining $n! \ge (n / e)^n$ with $(mn)! \le (mn)^{mn}$ and canceling $n$ yields the general normalized volume-radius lower bound $\mathrm{vol}(\Delta_{m, n}(R))^{1 / (mn)} \ge \frac{2}{e m} R$.

**Main definitions**

- `PaperLib.MeasureTheory.blockSupSimplex`: the block $\ell_1$-of-$\ell_\infty$ simplex `{x : Fin m → Fin n → ℝ | ∑ a : Fin m, ‖x a‖ ≤ R}`.

**Main results**

- `PaperLib.MeasureTheory.blockSupSimplex_def`, `PaperLib.MeasureTheory.mem_blockSupSimplex`, `PaperLib.MeasureTheory.mem_blockSupSimplex_iff_piLp_top`, `PaperLib.MeasureTheory.zero_mem_blockSupSimplex`, `PaperLib.MeasureTheory.isClosed_blockSupSimplex`, `PaperLib.MeasureTheory.measurableSet_blockSupSimplex`: unfolding, `PiLp ⊤` norm compatibility, nonemptiness, closedness, and measurability API.
- `PaperLib.MeasureTheory.volume_blockSupSimplex`, `PaperLib.MeasureTheory.volume_real_blockSupSimplex`, `PaperLib.MeasureTheory.volume_real_sum_supNorm_le`: exact Lebesgue measure and real volume formulas for `PaperLib.MeasureTheory.blockSupSimplex m n R`.
- `PaperLib.MeasureTheory.volume_real_blockSupSimplex_rpow_lower_bound`: the normalized $1 / (m * n)$-power volume lower bound `(2 / (Real.exp 1 * (m : ℝ))) * R ≤` `(volume.real (blockSupSimplex m n R)) ^ (1 / ((m * n : ℕ) : ℝ))` for `m ≥ 1`, `n ≥ 1`, and `R ≥ 0`.

**Literature-linked results**

- *theorem, close match* — Computes exact Lebesgue volumes of block-supremum simplices and derives factorial-power lower bounds for sums of block supremum norms. (10 declarations; Ball 1991; Bourgain & Milman 1987)

**Sources**: [Pisier 1989](https://doi.org/10.1017/cbo9780511662454), *The Volume of Convex Bodies and Banach Space Geometry*; [Schneider 2013](https://doi.org/10.1017/cbo9781139003858), *Convex Bodies: The Brunn-Minkowski Theory*; [Ball 1991](https://doi.org/10.1112/jlms/s2-44.2.351), *Volume Ratios and a Reverse Isoperimetric Inequality*; [Bourgain & Milman 1987](https://doi.org/10.1007/bf01388911), *New volume ratio properties for convex symmetric bodies in Rn*


### Brunel--Sucheston Spreading Model Extraction and Difference Sequences

`PaperLib.Analysis.BanachLocalTheory.BrunelSucheston` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachLocalTheory/BrunelSucheston.lean) · 13 public theorems · 1 definitions · 1,420 lines

This module develops the Ramsey-theoretic extraction of approximately spreading tuples and the Brunel--Sucheston difference-sequence symmetrization for spreading seminorms on finitely supported sequences `ℕ →₀ 𝕜`:

- `PaperLib.expect_rademacher_sum_sq`: Rademacher orthogonality `𝔼 ε : Fin n → ZMod 2, (∑ i, rademacherChar ℝ (ε i)) ^ 2 = n`.
- `PaperLib.diffEmbed`: the difference embedding `a ↦ ∑ i, a i • (e_{2i} - e_{2i+1})` together with its algebraic and support API (`diffEmbed_apply`, `diffEmbed_zero`, `diffEmbed_add`, `diffEmbed_smul`, `diffEmbed_single`, `diffEmbed_support_subset`).
- `PaperLib.exists_approx_spreading_tuple`: finite Ramsey extraction of a `δ`-approximately spreading order-preserving subtuple `e : Fin m ↪o Fin N` from any `C₀`-bounded tuple `x : Fin N → X`.
- `PaperLib.diff_seminorm_pos_of_rademacher_lt` and `PaperLib.diff_seminorm_pos`: positivity `0 < ν₀ (e₀ - e₁)` for any spreading seminorm `ν₀` with `0 < ν₀ (e₀)` and sub-Euclidean Rademacher second-moment growth `o(√(n j))`.
- `PaperLib.diff_spread_eq` and `PaperLib.diff_suppression_uncond`: spreading invariance and suppression `1`-unconditionality of the difference seminorm `a ↦ ν₀ (diffEmbed a)`.
- `PaperLib.exists_spreadingNorm_of_no_cotype`: combining Pisier pruning with the above tools to extract a spreading norm `μ₀` finitely representable in `X` with `μ₀ (constBlock 𝕜 m) ≤ C * m ^ (1 / q₀ + 2 * ε)` for all `m ≥ 1` whenever `X` has no Rademacher cotype `r < q₀` (`2 < q₀`).

**Public declarations** (extracted from source; the module docstring lists none)

`diffEmbed`, `exists_approx_spreading_tuple`, `diff_seminorm_pos_of_rademacher_lt`, `diff_seminorm_pos`, `diff_suppression_uncond`, `exists_spreadingNorm_of_no_cotype`

**Literature-linked results**

- *theorem, close match* — Proves Rademacher orthogonality, finite Ramsey approximate-spreading extraction, difference-sequence suppression 1-unconditionality and non-degeneracy, and Brunel-Sucheston extraction of an unconditional spreading model norm in Banach spaces failing finite cotype. (13 declarations; Brunel & Sucheston 1975; Beauzamy 1979; Krivine 1976)

**Sources**: [Diestel 1984](https://doi.org/10.1007/978-1-4612-5200-9), *Sequences and Series in Banach Spaces*; [Albiac & Kalton 2016](https://doi.org/10.1007/978-3-319-31557-7), *Topics in Banach Space Theory*; [Brunel & Sucheston 1975](https://doi.org/10.2307/1997350), *On J-Convexity and Some Ergodic Super-Properties of Banach Spaces*; [Beauzamy 1979](https://doi.org/10.7146/math.scand.a-11818), *Banach-Saks properties and spreading models*; [Krivine 1976](https://doi.org/10.2307/1971054), *Sous-Espaces de Dimension Finie Des Espaces de Banach Reticules*


### Good $\ell_p$-Trees and Bi-Lipschitz Embeddings of Countably Branching Bundle Graphs

`PaperLib.Analysis.BanachLocalTheory.BundleGraphEmbedding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachLocalTheory/BundleGraphEmbedding.lean) · 33 public theorems · 11 definitions · 690 lines

This module develops countably branching trees with compatible linear orderings, good $\ell_p$-trees in Banach spaces, equi-bi-Lipschitz embeddability of metric families, and the bi-Lipschitz embeddability theory of countably branching bundle graphs unconditionally under standard Lean axioms, proving the obstruction and embedding theorems of Baudier et al. (2017) and Swift (2018):

1. **Countably branching trees and good $\ell_p$-trees** (`namespace NormedSpace`): finite sequences `CountableTreeSeq n` of length at most `n` in `ℕ`, `rootTreeSeq`, `truncTreeSeq`, `childTreeSeq`, `IsTreeStrictAncestor`, `IsCompatibleTreeOrder` (with unconditional existence for `1 ≤ n`), `IsBasicSequenceWith`, `AreEquivTuples`, `IsGoodLpTree`, `HasAlmostIsometricGoodLpTrees` (verified on $c_0(\mathbb{N}, \mathbb{R})$ for $p = \infty$), and `EquiBiLipschitzEmbeds`.
2. **Unconditional base cases and sharpness witnesses** (`namespace SimpleGraph.BundleGraph`): explicit distortion-$2$ embedding of `diamondGraph` into $c_0(\mathbb{N}, \mathbb{R})$ (`exists_biLipschitz_diamondGraph_c0`), non-embeddability of non-trivial bundle graphs and their iterates into finite-dimensional spaces (`not_exists_biLipschitz_of_finiteDimensional`, `not_equiBiLipschitz_of_finiteDimensional`), and isometric equi-bi-Lipschitz embeddability of `((parallel edge).iterated n)` into $\ell_2(\mathbb{N}, \mathbb{R})$ (`exists_isometry_parallel_edge_lp_two`, `equiBiLipschitz_parallel_edge_lp_two`).
3. **Asymptotic midpoint obstruction and $\ell_\infty$-tree embeddings** (`namespace SimpleGraph.BundleGraph`): `not_equiBiLipschitz_iterated_of_isAMUC` (Baudier et al.,
2017. proved via `AmucBundleObstruction` and `exists_biLipschitz_lt_six_add_of_hasAlmostIsometricGoodLpTrees_top` (Swift, 2018) proved via `BundleTreeCoding`.

**Main declarations**

- `NormedSpace.CountableTreeSeq`, `NormedSpace.rootTreeSeq`, `NormedSpace.truncTreeSeq`, `NormedSpace.childTreeSeq`, `NormedSpace.IsTreeStrictAncestor`, `NormedSpace.IsCompatibleTreeOrder`, `NormedSpace.exists_isCompatibleTreeOrder`
- `NormedSpace.IsBasicSequenceWith`, `NormedSpace.AreEquivTuples`, `NormedSpace.IsGoodLpTree`, `NormedSpace.HasAlmostIsometricGoodLpTrees`, `NormedSpace.hasAlmostIsometricGoodLpTrees_top_c0`, `NormedSpace.EquiBiLipschitzEmbeds`
- `SimpleGraph.BundleGraph.exists_biLipschitz_diamondGraph_c0`, `SimpleGraph.BundleGraph.not_exists_biLipschitz_of_finiteDimensional`, `SimpleGraph.BundleGraph.not_equiBiLipschitz_of_finiteDimensional`, `SimpleGraph.BundleGraph.exists_isometry_parallel_edge_lp_two`, `SimpleGraph.BundleGraph.equiBiLipschitz_parallel_edge_lp_two`
- `SimpleGraph.BundleGraph.not_equiBiLipschitz_iterated_of_isAMUC`, `SimpleGraph.BundleGraph.exists_biLipschitz_lt_six_add_of_hasAlmostIsometricGoodLpTrees_top`

**Literature-linked results**

- *theorem, close match* — Establishes structural properties of finite tree sequences and proves bi-Lipschitz embedding obstructions and constructions in Banach spaces. (33 declarations; Bourgain 1986; Johnson & Schechtman 2009; James 1964)

**Sources**: [Albiac & Kalton 2016](https://doi.org/10.1007/978-3-319-31557-7), *Topics in Banach Space Theory*; [Lindenstrauss & Tzafriri 1977](https://doi.org/10.1007/978-3-642-66557-8), *Classical Banach Spaces I*; [Bourgain 1986](https://doi.org/10.1007/bf02766125), *The metrical interpretation of superreflexivity in banach spaces*; [Johnson & Schechtman 2009](https://doi.org/10.1142/s1793525309000114), *Diamond graphs and super-reflexivity*; [James 1964](https://doi.org/10.2307/1970663), *Uniformly Non-Square Banach Spaces*


### Chalmers–Lewicki Trace Characterization for Maximal Relative Projection Constants

`PaperLib.Analysis.BanachLocalTheory.ChalmersLewicki` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachLocalTheory/ChalmersLewicki.lean) · 7 public theorems · 2 definitions · 1,352 lines

This module proves the Chalmers–Lewicki / Foucart–Skrzypek variational characterizations of maximal relative projection constants (`NormedSpace.maxRelProjConst`, $\lambda(r, n)$) over $\mathbb{R}$ as the maxima of top-$r$ eigenvalue sums of weighted Seidel matrices `SimpleGraph.weightedSeidelMatrix` and Gram absolute sums `Matrix.gramAbsSum` over `Matrix.stiefelMatrixSet`, together with `r`-dimensional subspace attainment inside `PiLp ∞ (fun _ : Fin n ↦ ℝ)`.

**Main declarations**

- `NormedSpace.maxRelProjConst_eq_sSup_weightedSeidelMatrix`, `NormedSpace.maxRelProjConst_eq_sSup_gramAbsSum`, `NormedSpace.exists_submodule_piLp_top_attaining_maxRelProjConst`, `Matrix.exists_stiefel_feasibleWeight_attaining_maxRelProjConst`, `SimpleGraph.exists_graph_feasibleWeight_attaining_maxRelProjConst`, `Matrix.gramAbsSum_le_maxRelProjConst`, `SimpleGraph.sum_eigenvalues₀_weightedSeidelMatrix_le_maxRelProjConst`.

**Literature-linked results**

- *theorem, close match* — Proves variational formulas equating maximal relative projection constants in finite-dimensional l-infinity spaces to suprema over Gram absolute sums and weighted Seidel matrix eigenvalues. (7 declarations; Chalmers & Lewicki 2003; Chalmers & Lewicki 2009; Basso 2019)

**Sources**: [Wojtaszczyk 1991](https://doi.org/10.1017/cbo9780511608735), *Banach Spaces for Analysts*; [Diestel, Jarchow & Tonge 1995](https://doi.org/10.1017/cbo9780511526138), *Absolutely Summing Operators*; [Chalmers & Lewicki 2003](https://doi.org/10.1016/s0022-1236(02)00080-0), *Symmetric spaces with maximal projection constants*; [Chalmers & Lewicki 2009](https://doi.org/10.1016/j.jfa.2009.01.005), *Three-dimensional subspace of l-infinity(5) with maximal projection constant*; [Basso 2019](https://doi.org/10.1016/j.jfa.2019.05.011), *Computation of maximal projection constants*


### Chalmers–Metcalf Trace Duality and $\ell_\infty$-Isometric Projection Formulas

`PaperLib.Analysis.BanachLocalTheory.ChalmersMetcalf` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachLocalTheory/ChalmersMetcalf.lean) · 17 public theorems · 1 definitions · 986 lines

This module develops the Chalmers–Metcalf duality characterization of relative projection constants in $\ell_\infty$ spaces, exact formulas identifying the absolute projection constant $\lambda_{\mathbb{K}}(E)$ with the relative projection constant of any isometric copy of $E$ inside $\ell_\infty(I, \mathbb{K})$ (using metric $1$-injectivity of $\ell_\infty$ from `PaperLib.Analysis.BanachLocalTheory.MaximalProjection`), an explicit countable dual-unit-ball isometric embedding of finite-dimensional normed spaces into $\ell_\infty(\mathbb{N}, \mathbb{K})$, quotient trace invariance for operators annihilating a subspace, and exact planar and three-dimensional hexagonal witnesses under standard Lean axioms.

**Main declarations**

- `LinearMap.trace_liftQ_eq_trace`, `LinearMap.trace_mapQ_eq_trace_of_le_ker`: trace invariance $\mathrm{Tr}_{X / V}(\widetilde{E}) = \mathrm{Tr}_X(E)$ for any linear endomorphism $E$ of a finite-dimensional vector space $X$ vanishing on a subspace $V \subseteq \ker E$.
- `NormedSpace.projectionConstant_eq_relativeProjectionConstant_piLp_top`, `NormedSpace.projectionConstant_eq_relativeProjectionConstant_lp_top`: for every isometric embedding `j` of `E` into `PiLp ∞ (fun _ : ι ↦ 𝕜)` or `lp (fun _ : ι ↦ 𝕜) ∞`, the absolute projection constant `NormedSpace.projectionConstant 𝕜 E` equals the relative projection constant of `LinearMap.range j.toLinearMap`.
- `NormedSpace.exists_linearIsometry_lp_nat_top`, `NormedSpace.toLpNatTopLinearIsometry`, `NormedSpace.projectionConstant_eq_relativeProjectionConstant_toLpNatTop`: countable norming sequences in the dual unit ball of any finite-dimensional `𝕜`-normed space `E` and the induced isometric embedding `E →ₗᵢ[𝕜] lp (fun _ : ℕ ↦ 𝕜) ∞`.
- `Submodule.norm_trace_le_relativeProjectionConstant_piLp_top`, `Submodule.re_trace_le_relativeProjectionConstant_piLp_top`, `Submodule.exists_chalmersMetcalf_piLp_top`: the Chalmers–Metcalf trace duality theorem on `PiLp ∞ (fun _ : ι ↦ 𝕜)` characterizing `X.relativeProjectionConstant` as the maximum of `LinearMap.trace 𝕜 X (E.restrict hE)` over `X`-invariant operators `E` with unit column-norm sum `∑ i, ‖E (e_i)‖ = 1`.
- `Submodule.norm_trace_le_relativeProjectionConstant_lp_top_of_finset`, `Submodule.re_trace_le_relativeProjectionConstant_lp_top_of_finset`: finite-rank nuclear series trace upper bound for `X`-invariant operators on `lp (fun _ : ι ↦ 𝕜) ∞`.
- `NormedSpace.relativeProjectionConstant_span_diag_piLp_top_fin_two`, `NormedSpace.relativeProjectionConstant_zeroSumHyperplane_piLp_top_fin_three`, `NormedSpace.projectionConstant_zeroSumHyperplane_piLp_top_fin_three`: exact concrete evaluations giving `1` on the diagonal line in `ℓ_∞^2(ℝ)` and `4 / 3` on the zero-sum hexagonal plane in `ℓ_∞^3(ℝ)`.

**Literature-linked results**

- *theorem, close match* — Equates absolute projection constants with relative projection constants inside l-infinity spaces and proves the Chalmers-Metcalf trace-operator criterion for minimal projections. (17 declarations; Chalmers & Metcalf 1992; Lewicki & Skrzypek 2007; Grunbaum 1960)

**Sources**: [Wojtaszczyk 1991](https://doi.org/10.1017/cbo9780511608735), *Banach Spaces for Analysts*; [Diestel, Jarchow & Tonge 1995](https://doi.org/10.1017/cbo9780511526138), *Absolutely Summing Operators*; [Chalmers & Metcalf 1992](https://doi.org/10.1090/s0002-9947-1992-1034660-1), *The determination of minimal projections and extensions in L1*; [Lewicki & Skrzypek 2007](https://doi.org/10.1016/j.jat.2006.10.008), *Chalmers-Metcalf operator and uniqueness of minimal projections*; [Grunbaum 1960](https://doi.org/10.2307/1993567), *Projection Constants*


### Complex/Real Dvoretzky Embeddings and Exponent-Limit Stability

`PaperLib.Analysis.BanachLocalTheory.ComplexDvoretzky` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachLocalTheory/ComplexDvoretzky.lean) · 2 public theorems · 1 definitions · 836 lines

This module extends the (under standard Lean axioms) Dvoretzky theorem from `Dvoretzky.lean` to arbitrary `[RCLike 𝕜]` normed spaces (`ℝ` and `ℂ`), and proves stability of uniform `(1 ± ε)` embeddings of finite-dimensional `PiLp r (fun _ : Fin n ↦ 𝕜)` spaces under limits of the exponent `r`.

**Main declarations**

- `TauCeti.exists_almost_euclidean_embedding_rclike`: every infinite-dimensional normed space `X` over `𝕜` (`[RCLike 𝕜]`) admits `(1 ± ε)`-embeddings of `EuclideanSpace 𝕜 (Fin k)` for all `k` and `ε > 0`.
- `TauCeti.exists_piLp_embedding_of_approx`: if `PiLp (ENNReal.ofReal r) (Fin n → 𝕜)` embeds `(1 ± ε)`-isometrically into `X` for exponents `r` arbitrarily close to `p ≥ 1`, then so does `PiLp (ENNReal.ofReal p) (Fin n → 𝕜)`.

**Literature-linked results**

- *theorem, close match* — Extends Dvoretzky almost-Euclidean subspace embeddings uniformly across real and complex normed spaces. (2 declarations; Figiel, Lindenstrauss & Milman 1977; Milman 1992)

**Sources**: [Pisier 1989](https://doi.org/10.1017/cbo9780511662454), *The Volume of Convex Bodies and Banach Space Geometry*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability*; [Figiel, Lindenstrauss & Milman 1977](https://doi.org/10.1007/bf02392234), *The dimension of almost spherical sections of convex bodies*; [Milman 1992](https://doi.org/10.1007/bf01896663), *Dvoretzky's theorem - Thirty years later*


### Complex Finite-Dimensional Lp Banach-Mazur Distances, Matrix Riesz-Thorin,

`PaperLib.Analysis.BanachLocalTheory.ComplexLpDistance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachLocalTheory/ComplexLpDistance.lean) · 35 public theorems · 12 definitions · 1,271 lines

Flags: 2 formalization caveats · states conjecture(s)

**Main declarations**

- `PiLp.strongDualEquiv`, `PiLp.strongDualEquiv_apply`, `PiLp.strongDualEquiv_symm_apply`.
- `TauCeti.banachMazurDist_piLp_conj`.
- `Matrix.piLpCLM`, `Matrix.piLpCLM_def`, `Matrix.piLpCLM_apply`, `Matrix.piLpCLM_comp`, `Matrix.piLpCLM_one`, `Matrix.piLpCLE_of_mul_eq_one`.
- `Matrix.opNorm_piLpCLM_one_top_le`, `Matrix.opNorm_piLpCLM_two_two_of_conjTranspose_mul`, `Matrix.opNorm_piLpCLM_le_rpow_mul_rpow`, `Matrix.opNorm_piLpCLM_real_le_rpow_mul_rpow_of_one_top_two_two`.
- `Matrix.dftHadamardMatrix`, `Matrix.dftMatrixOneBased`, `Matrix.isHadamard_dftHadamardMatrix`, `Matrix.isHadamard_dftMatrixOneBased`.
- `TauCeti.banachMazurDist_piLp_le_of_isHadamard`, `TauCeti.banachMazurDist_complex_piLp_le`.
- `TauCeti.ComplexBanachMazurL1LInfConjectureAt`, `TauCeti.ComplexBanachMazurL1LInfConjecture`, `TauCeti.ComplexBanachMazurLpLqConjectureAt`, `TauCeti.ComplexBanachMazurLpLqConjecture`, `TauCeti.ComplexBanachMazurLpLqConjectureAt.toL1LInf`, `TauCeti.complexBanachMazurL1LInfConjectureAt_one`, `TauCeti.complexBanachMazurLpLqConjectureAt_one`.

**Literature-linked results**

- *conjecture, close match* — Formulates at a fixed dimension the open complex Banach-Mazur distance conjecture between complex l1 and complex l-infinity. (1 declaration; Gluskin 1981; König, Schütt & Tomczak-Jaegermann 1999)
- *conjecture, close match* — Formulates across all dimensions the open asymptotic complex Banach-Mazur distance conjecture between finite-dimensional complex l1 and l-infinity spaces. (1 declaration; Gluskin 1981; König, Schütt & Tomczak-Jaegermann 1999)
- *conjecture, close match* — Formulates at a fixed dimension the open complex Banach-Mazur distance conjecture between finite-dimensional complex Lp and Lq spaces across opposite sides of two. (1 declaration; Gluskin 1981; König, Schütt & Tomczak-Jaegermann 1999)
- *conjecture, close match* — Formulates the global open conjecture on optimal power-law Banach-Mazur distances between finite-dimensional complex Lp and Lq spaces. (1 declaration; Gluskin 1981; König, Schütt & Tomczak-Jaegermann 1999)
- *theorem, close match* — Establishes discrete Fourier transform operator-norm bounds and proves upper and lower estimates for complex Banach-Mazur distances between finite-dimensional Lp spaces. (35 declarations; Gluskin 1981; König, Schütt & Tomczak-Jaegermann 1999; Lindenstrauss & Pełczyński 1968)

**Sources**: [Pisier 1989](https://doi.org/10.1017/cbo9780511662454), *The Volume of Convex Bodies and Banach Space Geometry*; [Wojtaszczyk 1991](https://doi.org/10.1017/cbo9780511608735), *Banach Spaces for Analysts*; [Gluskin 1981](https://doi.org/10.1007/bf01082381), *Diameter of the Minkowski compactum is approximately equal to n*; [König, Schütt & Tomczak-Jaegermann 1999](https://doi.org/10.1515/crll.1999.511.1), *Projection constants of symmetric spaces and variants of Khintchine's inequality*; [Lindenstrauss & Pełczyński 1968](https://doi.org/10.4064/sm-29-3-275-326), *Absolutely summing operators in Lp-spaces and their applications*


### Maurey--Pisier Cotype Factorization and `(q, 1)`-Summing Identity Characterizations

`PaperLib.Analysis.BanachLocalTheory.CotypeFactorization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachLocalTheory/CotypeFactorization.lean) · 16 public theorems · 0 definitions · 191 lines

This module derives the Maurey--Pisier cotype factorization and `(q, 1)`-summing identity characterizations for arbitrary (not necessarily complete) normed spaces over `ℝ` or `ℂ` as consequences of `TauCeti.maurey_pisier_finitelyRepresentable` combined with the finite-representability bridge and obstructions in `SummingCotype`.

**Main declarations**

- **Maurey--Pisier cotype factorization**: `TauCeti.finitelyFactorsLpInftyWith_cotypeIndex`, `TauCeti.finitelyFactorsLpInfty_cotypeIndex`, `TauCeti.finitelyFactorsLpInfty_of_le_cotypeIndex`, `TauCeti.finitelyFactorsLpInfty_ofReal_of_le_cotypeIndex`, `TauCeti.exists_seq_bounds_of_le_cotypeIndex`, `TauCeti.isGreatest_finitelyFactorsLpInfty`, `TauCeti.cotypeIndex_eq_sSup_finitelyFactorsLpInfty`.
- **Maurey--Pisier `(q, 1)`-summing identity cotype characterizations**: `TauCeti.cotypeIndex_le_summingOneIdentityIndex`, `TauCeti.cotypeIndex_eq_summingOneIdentityIndex`, `TauCeti.cotypeIndex_eq_max_two_summingOneIdentityIndex`, `TauCeti.cotypeIndex_le_of_two_le_of_isQPSumming_id`, `TauCeti.cotypeIndex_le_of_isQPSumming_id`, `TauCeti.cotypeIndex_le_of_forall_pos_add_isQPSumming_id`, `TauCeti.cotypeIndex_eq_two_of_isQPSumming_id_two_one`, `TauCeti.exists_hasCotype_of_isQPSumming_id_lt`, `TauCeti.exists_finite_cotype_iff_exists_isQPSumming_id`.

**Literature-linked results**

- *theorem, close match* — Proves that a Banach space finitely factors l-infinity at its cotype index and equates the cotype index on non-cotype-two spaces with the critical identity summing index. (16 declarations; Maurey & Pisier 1976; Talagrand 1992; Kwapień 1968)

**Sources**: [Diestel, Jarchow & Tonge 1995](https://doi.org/10.1017/cbo9780511526138), *Absolutely Summing Operators*; [Albiac & Kalton 2016](https://doi.org/10.1007/978-3-319-31557-7), *Topics in Banach Space Theory*; [Maurey & Pisier 1976](https://doi.org/10.4064/sm-58-1-45-90), *Séries de variables aléatoires vectorielles indépendantes et propriétés géométriques des espaces de Banach*; [Talagrand 1992](https://doi.org/10.1007/bf01231344), *Cotype and (q, 1)-summing norm in a Banach space*; [Kwapień 1968](https://doi.org/10.4064/sm-29-3-327-337), *Some remarks on (p,q)-absolutely summing operators in lp-spaces*


### Finite Crude Representability and Local Minimality

`PaperLib.Analysis.BanachLocalTheory.CrudeRepresentability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachLocalTheory/CrudeRepresentability.lean) · 31 public theorems · 7 definitions · 786 lines

This module develops quantitative finite crude representability and local minimality for normed spaces:

- `NormedSpace.IsFinitelyCrudelyRepresentableWith`: every finite-dimensional subspace `E ≤ X` is linearly isomorphic to a subspace `F ≤ Y` with Banach--Mazur distortion `< C`.
- `NormedSpace.IsFinitelyCrudelyRepresentable`: existence of `C > 1` with `C`-finite crude representability.
- `NormedSpace.IsFinitelyCrudelyRepresentableInCof`: uniform `C`-finite crude representability in every closed finite-codimensional (`CoFG`) subspace of `Y`.
- `NormedSpace.IsLocallyMinimal`: `K`-finite crude representability in every closed infinite-dimensional subspace of `X`.

**Main declarations**

- `Submodule.CoFG.of_comap_subtype`, `Submodule.CoFG.map_subtype`, `Submodule.mapLinearIsometryEquiv`, `Submodule.coe_mapLinearIsometryEquiv_apply`.
- `NormedSpace.IsFinitelyCrudelyRepresentableWith`, `NormedSpace.isFinitelyCrudelyRepresentableWith_def`, `NormedSpace.isFinitelyCrudelyRepresentableWith_iff_banachMazurDist_lt`, `NormedSpace.IsFinitelyCrudelyRepresentableWith.mono`, `NormedSpace.IsFinitelyCrudelyRepresentableWith.trans`, `NormedSpace.IsFinitelyCrudelyRepresentableWith.of_linearIsometry_left`, `NormedSpace.IsFinitelyCrudelyRepresentableWith.of_linearIsometry_right`, `NormedSpace.isFinitelyCrudelyRepresentableWith_self`, `NormedSpace.IsFinitelyCrudelyRepresentableWith.submodule_left`, `NormedSpace.isFinitelyCrudelyRepresentableWith_refl_iff`, `NormedSpace.IsFinitelyCrudelyRepresentableWith.of_finitelyRepresentable`.
- `NormedSpace.IsFinitelyCrudelyRepresentable`, `NormedSpace.isFinitelyCrudelyRepresentable_def`, `NormedSpace.isFinitelyCrudelyRepresentable_iff`, `NormedSpace.isFinitelyCrudelyRepresentable_self`, `NormedSpace.IsFinitelyCrudelyRepresentable.trans`, `NormedSpace.finitelyRepresentable_iff_forall_fcr`.
- `NormedSpace.IsFinitelyCrudelyRepresentableInCof`, `NormedSpace.isFinitelyCrudelyRepresentableInCof_def`, `NormedSpace.isFinitelyCrudelyRepresentableInCof_iff`, `NormedSpace.IsFinitelyCrudelyRepresentableInCof.isFinitelyCrudelyRepresentable`, `NormedSpace.IsFinitelyCrudelyRepresentableInCof.cof_mono`, `NormedSpace.isFinitelyCrudelyRepresentableInCof_of_isLocallyMinimal_of_finitelyRepresentable`.
- `NormedSpace.IsLocallyMinimal`, `NormedSpace.isLocallyMinimal_def`, `NormedSpace.isLocallyMinimal_iff`, `NormedSpace.isLocallyMinimal_iff_all_infiniteDimensional`.
- `NormedSpace.isLocallyMinimal_l2`, `NormedSpace.isFinitelyCrudelyRepresentableInCof_l2`, `NormedSpace.not_isFinitelyCrudelyRepresentable_l1_l2`, `NormedSpace.not_isLocallyMinimal_l1_prod_l2`.

**Literature-linked results**

- *theorem, close match* — Establishes reflexivity, transitivity, duality, and finite-codimensional persistence of crude finite representability and characterizes locally minimal Banach spaces. (31 declarations; Krivine 1976; James 1964; Pełczyński 1960)

**Sources**: [Albiac & Kalton 2016](https://doi.org/10.1007/978-3-319-31557-7), *Topics in Banach Space Theory*; [Lindenstrauss & Tzafriri 1977](https://doi.org/10.1007/978-3-642-66557-8), *Classical Banach Spaces I*; [Krivine 1976](https://doi.org/10.2307/1971054), *Sous-Espaces de Dimension Finie Des Espaces de Banach Reticules*; [James 1964](https://doi.org/10.2307/1970663), *Uniformly Non-Square Banach Spaces*; [Pełczyński 1960](https://doi.org/10.4064/sm-19-2-209-228), *Projections in certain Banach spaces*


### The Deręgowska–Lewandowska Upper Bound and Planar Maximal Projection Evaluation

`PaperLib.Analysis.BanachLocalTheory.DeregowskaLewandowska` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachLocalTheory/DeregowskaLewandowska.lean) · 11 public theorems · 7 definitions · 1,048 lines

This module proves the Deręgowska–Lewandowska universal bound on the maximal absolute projection constant $\lambda(r)$ and evaluates the two-dimensional constant $\lambda(2, n) = \lambda(2) = 4/3$ for $n \ge 3$ with explicit separation witnesses:

1. **Deręgowska–Lewandowska upper bound** (`Matrix.gramAbsSum_le_deregowskaLewandowska`, `NormedSpace.maxRelProjConst_le_deregowskaLewandowska`, `NormedSpace.maxProjConst_le_deregowskaLewandowska`): finite-sum quartic-polynomial and 4-tensor Cauchy–Schwarz proof that $\lambda(r) \le (r + \sqrt{r + 2}) / (1 + \sqrt{r + 2})$.
2. **Planar evaluations and separation witnesses** (`Matrix.equilateralTriangleFrame`, `NormedSpace.maxRelProjConst_two`, `NormedSpace.maxProjConst_two`, `Matrix.orthonormalZeroFrame`): exact evaluation $\lambda(2, n) = \lambda(2) = 4 / 3$ for $n \ge 3$ via the regular triangle frame and separation from the orthonormal-plus-zero frame.

**Main declarations**

- `Matrix.gramAbsSum_le_deregowskaLewandowska`, `NormedSpace.maxRelProjConst_le_deregowskaLewandowska`, `NormedSpace.maxProjConst_le_deregowskaLewandowska`.
- `Matrix.equilateralTriangleFrame`, `Matrix.equilateralTriangleFrame_def`, `Matrix.equilateralTriangleFrame_mem_stiefelMatrixSet`, `Matrix.gramAbsSum_equilateralTriangleFrame`, `NormedSpace.maxRelProjConst_two`, `NormedSpace.maxProjConst_two`.
- `Matrix.orthonormalZeroFrame`, `Matrix.orthonormalZeroFrame_def`, `Matrix.orthonormalZeroFrame_mem_stiefelMatrixSet`, `Matrix.gramAbsSum_orthonormalZeroFrame_le_one`.

**Literature-linked results**

- *theorem, close match* — Proves the Deregowska-Lewandowska upper bound on Gram absolute sums and maximal projection constants and verifies exact two-dimensional attainment via the equilateral triangle frame. (11 declarations; Chalmers & Lewicki 2009; Basso 2019; Grunbaum 1960)

**Sources**: [Wojtaszczyk 1991](https://doi.org/10.1017/cbo9780511608735), *Banach Spaces for Analysts*; [Pisier 1989](https://doi.org/10.1017/cbo9780511662454), *The Volume of Convex Bodies and Banach Space Geometry*; [Chalmers & Lewicki 2009](https://doi.org/10.1016/j.jfa.2009.01.005), *Three-dimensional subspace of l-infinity(5) with maximal projection constant*; [Basso 2019](https://doi.org/10.1016/j.jfa.2019.05.011), *Computation of maximal projection constants*; [Grunbaum 1960](https://doi.org/10.2307/1993567), *Projection Constants*


### Discrete Efron--Stein Concentration and Exact Lower Median

`PaperLib.Analysis.BanachLocalTheory.DiscreteConcentration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachLocalTheory/DiscreteConcentration.lean) · 6 public theorems · 3 definitions · 527 lines

This module provides elementary, measure-free concentration tools on finite product spaces `Fin M → Fin m` used by Krivine symmetrization (`KrivineSymmetry`):

1. Discrete Efron--Stein variance inequality (`efron_stein_fin`) via `Finset.expect`.
2. Hamming-distance concentration (`hamming_dist_concentration`) for sets of density `≥ 1/2`.
3. Coordinate-frequency concentration (`coordFreq_concentration`) around `M / m`.
4. Exact finite lower median (`lowerMedian`) with permutation invariance (`lowerMedian_comp_equiv`).

**Public declarations** (extracted from source; the module docstring lists none)

`hammingDist`, `coordFreq`, `lowerMedian`

**Literature-linked results**

- *theorem, close match* — Proves McDiarmid-style Hamming concentration inequalities on finite product spaces, empirical coordinate frequency tail bounds, and two-sided median quantile estimates. (6 declarations; Efron & Stein 1981; Talagrand 1992)

**Sources**: [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities*; [Ledoux & Talagrand 1991](https://doi.org/10.1007/978-3-642-20212-4), *Probability in Banach Spaces*; [Efron & Stein 1981](https://doi.org/10.1214/aos/1176345462), *The Jackknife Estimate of Variance*; [Talagrand 1992](https://doi.org/10.1007/bf01231344), *Cotype and (q, 1)-summing norm in a Banach space*


### Compatibility Forwarding Shim: `PaperLib.Analysis.BanachLocalTheory.DorDisjoint`

`PaperLib.Analysis.BanachLocalTheory.DorDisjoint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachLocalTheory/DorDisjoint.lean) · 0 public theorems · 1 definitions · 20 lines

Backward-compatible forwarding shim re-exporting all public declarations from the canonical module `PaperLib.Analysis.Normed.DorDisjoint`.

**Public declarations** (extracted from source; the module docstring lists none)

`dorDisjointCompat`

**Sources**: [Albiac & Kalton 2016](https://doi.org/10.1007/978-3-319-31557-7), *Topics in Banach Space Theory*; [Lindenstrauss & Tzafriri 1977](https://doi.org/10.1007/978-3-642-66557-8), *Classical Banach Spaces I*; [Dor 1975](https://doi.org/10.2307/1971039), *On Projections in L1*


### Dual Separation and Weak-* Compactness for Dor's Disjointness Lemma

`PaperLib.Analysis.BanachLocalTheory.DorDualSeparation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachLocalTheory/DorDualSeparation.lean) · 5 public theorems · 6 definitions · 955 lines

This module establishes the Hahn--Banach separation and weak-* compactness step of L. E. Dor's disjointness lemma in `MeasureTheory.lpUnitInterval ℝ 1` (`L¹([0, 1]; ℝ)`):

1. **The dual witness set `MeasureTheory.dorDualSet`**: for a family `f : ι → lpUnitInterval ℝ 1` and `θ : ℝ`, `dorDualSet f θ` consists of families `φ : ι → WeakDual ℝ (lpUnitInterval ℝ 1)` of nonnegative sub-Markov functionals (`0 ≤ φ i x` and `∑ i ∈ s, φ i x ≤ ∫₀¹ x` for `x ≥ 0` a.e.) satisfying `θ² ≤ φ i |f i|` for all `i`.
2. **Convexity and weak-* compactness**: `MeasureTheory.dorDualSet_convex` and `MeasureTheory.dorDualSet_isCompact` show that `dorDualSet f θ` is convex and compact in the product weak-* topology.
3. **Nonemptiness via Hahn--Banach separation**: for `‖f i‖₁ ≤ 1` and `θ > 0` satisfying the `ℓ¹`-lower bound `θ ∑ |aᵢ| ≤ ‖∑ aᵢ fᵢ‖₁`, `MeasureTheory.dorDualSet_fin_nonempty` separates `{y | ∫₀¹ maxᵢ yᵢ(t)⁺ dt < θ²}` from the convex hull of `{eⱼ ⊗ |fⱼ|}` to construct a finite witness, and `MeasureTheory.dorDualSet_nat_nonempty` extends it to `ι = ℕ` by intersecting nested weak-* compact approximations.

**Main declarations**

- `MeasureTheory.dorDualSet`, `MeasureTheory.dorDualSet_def`, `MeasureTheory.dorDualSet_convex`, `MeasureTheory.dorDualSet_isCompact`: dual sub-Markov witness set and its convexity and weak-* compactness.
- `MeasureTheory.dorDualSet_fin_nonempty`, `MeasureTheory.dorDualSet_nat_nonempty`: existence of dual witnesses for finite and countable `ℓ¹`-sequences in `MeasureTheory.lpUnitInterval ℝ 1`.

**Literature-linked results**

- *theorem, close match* — Proves convexity, weak-star compactness, and finite-to-infinite nonemptiness of Dor's dual multiplier set via separation and compactness. (5 declarations; Dor 1975)

**Sources**: [Albiac & Kalton 2016](https://doi.org/10.1007/978-3-319-31557-7), *Topics in Banach Space Theory*; [Lacey 1974](https://doi.org/10.1007/978-3-642-65762-7), *The Isometric Theory of Classical Banach Spaces*; [Dor 1975](https://doi.org/10.2307/1971039), *On Projections in L1*


### Gaussian Lipschitz Concentration, Milman's Section Theorem, and Dvoretzky's Theorem

`PaperLib.Analysis.BanachLocalTheory.Dvoretzky` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachLocalTheory/Dvoretzky.lean) · 16 public theorems · 1 definitions · 901 lines

Flags: 1 formalization caveat

This module develops Milman's probabilistic Gaussian theory of almost-Euclidean sections in high- and infinite-dimensional real normed spaces, building on `TauCeti`'s Maurey–Pisier smooth Gaussian concentration (`TauCeti.Probability.Distributions.Gaussian.Concentration`), smooth Lipschitz mollification (`TauCeti.Analysis.Calculus.BumpFunction.SmoothApprox`), logarithmic Gaussian seminorm expectations (`TauCeti.Probability.Distributions.Gaussian.Norm`), John's maximal-volume ellipsoid decomposition (`TauCeti.Analysis.InnerProductSpace.JohnEllipsoid`), volumetric sphere covering bounds (`TauCeti.Analysis.Normed.Module.CoveringNumber`), sphere net norm propagation (`TauCeti.Analysis.Normed.Operator.Basic`), and Banach–Mazur finite representability (`TauCeti.Analysis.Normed.Module.FinitelyRepresentable`).

**Main declarations**

- `LipschitzWith.integrable_stdGaussian`: every real-valued Lipschitz observable on a finite-dimensional real inner product space is integrable under `ProbabilityTheory.stdGaussian`.
- `TauCeti.Probability.measureReal_stdGaussian_setOf_le_abs_sub_integral_le_of_lipschitz`: Gaussian concentration `γ_E {x | t ≤ |f x - 𝔼 f|} ≤ 2 exp (-2 t² / (π² K²))` for arbitrary `K`-Lipschitz observables (`0 < K`, `0 ≤ t`) via smooth bump convolution regularization.
- `TauCeti.Probability.measureReal_stdGaussian_setOf_mul_lt_abs_sub_integral_le_of_lipschitz`: scale-free strict-tail Gaussian concentration `γ_E {x | K * s < |f x - 𝔼 f|} ≤ 2 exp (-2 s² / π²)` across all `K : ℝ≥0` and `0 ≤ s`.
- `TauCeti.Probability.measureReal_stdGaussian_setOf_mul_le_abs_norm_comp_sub_integral_le`: Gaussian concentration of `x ↦ ‖J x‖` around its Gaussian expectation `M = ∫ x, ‖J x‖ ∂γ_E` for any bounded linear operator `J : E →L[ℝ] F` into a real seminormed space.
- `TauCeti.Probability.exists_almost_euclidean_section_of_lt_one`: **Milman's Gaussian random operator theorem** producing `S : EuclideanSpace ℝ (Fin k) →L[ℝ] E` such that `J.comp S` has two-sided Euclidean distortion `1 ± ε` whenever the sphere-covering Gaussian union bound is `< 1`.
- `ContinuousLinearEquiv.IsMaxVolumeEllipsoid.exists_orthonormal_one_half_le_norm_apply`: **Dvoretzky–Rogers orthonormal contact lemma** extracting `m` orthonormal vectors in John's position with `‖J (v j)‖ ≥ 1 / 2` whenever `4 * m ≤ finrank ℝ E`.
- `TauCeti.dvoretzkyDimBound`, `TauCeti.dvoretzkyDimBound_def`, `TauCeti.dvoretzkyDimBound_pos`: explicit quantitative dimension threshold `N_Dv(k, ε)` for Dvoretzky's theorem.
- `TauCeti.exists_almost_euclidean_embedding_of_le_finrank`, `TauCeti.exists_submodule_banachMazurDist_lt_of_le_finrank`: **quantitative finite-dimensional Dvoretzky's theorem** and its Banach–Mazur subspace corollary.
- `TauCeti.exists_almost_euclidean_embedding_of_not_finiteDimensional`, `TauCeti.exists_submodule_banachMazurDist_lt_of_not_finiteDimensional`: infinite-dimensional almost-Euclidean embeddings and `k`-dimensional subspaces at Banach–Mazur distance `< 1 + ε`.
- `TauCeti.finitelyRepresentable_of_innerProductSpace`, `TauCeti.finitelyRepresentable_lp_two`: **Dvoretzky's finite representability theorem** that every real inner product space (and in particular `ℓ₂(ℕ, ℝ)`) is finitely representable in every infinite-dimensional real normed space.
- `TauCeti.finitelyRepresentable_lp_two_lp_one`, `TauCeti.not_finitelyRepresentable_lp_two_real`: concrete `[Nontrivial]` positive and negative finite-representability witnesses (`ℓ₂(ℕ, ℝ)` in `ℓ₁(ℕ, ℝ)`, and `ℓ₂(ℕ, ℝ)` not in `ℝ`).

**Literature-linked results**

- *theorem, close match* — Proves Gaussian concentration for Lipschitz seminorms and establishes Dvoretzky's theorem in both high-dimensional finite-dimensional and infinite-dimensional normed spaces. (16 declarations; Figiel, Lindenstrauss & Milman 1977; Gordon 1985; Milman 1992)

**Sources**: [Pisier 1989](https://doi.org/10.1017/cbo9780511662454), *The Volume of Convex Bodies and Banach Space Geometry*; [Ledoux & Talagrand 1991](https://doi.org/10.1007/978-3-642-20212-4), *Probability in Banach Spaces*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability*; [Figiel, Lindenstrauss & Milman 1977](https://doi.org/10.1007/bf02392234), *The dimension of almost spherical sections of convex bodies*; [Gordon 1985](https://doi.org/10.1007/bf02759761), *Some inequalities for Gaussian processes and applications*; [Milman 1992](https://doi.org/10.1007/bf01896663), *Dvoretzky's theorem - Thirty years later*


### Quantitative Dvoretzky Sections: Milman's `O(log N)`, `ℓ_∞^N` Sharpness, and Gordon–Schechtman

`PaperLib.Analysis.BanachLocalTheory.DvoretzkySection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachLocalTheory/DvoretzkySection.lean) · 19 public theorems · 3 definitions · 904 lines

This module complements `PaperLib.Analysis.BanachLocalTheory.Dvoretzky` with four components:

1. **Hilbert-space and 1-dimensional isometric base cases (`[RCLike 𝕜]`)**: finite-dimensional inner product spaces of positive dimension attain full dimension at Banach–Mazur distance `1`, every finite-dimensional normed space of positive dimension contains an isometric line, and zero- dimensional spaces contain no positive-dimensional subspace.
2. **Milman's quantitative `O(log N)` Dvoretzky theorem over `ℝ` (under standard Lean axioms)**: inverting `TauCeti.dvoretzkyDimBound` yields an explicit `TauCeti.dvoretzkyLogConst ε > 0` such that every `N`-dimensional real normed space (`N > 0`) contains a subspace `G` with `dim G ≥ c(ε) log N` and `d_BM(ℓ_2^{dim G}, G) < 1 + ε`.
3. **Asymptotic `O(log N)` sharpness on `ℓ_∞^N` and `ε = 0` obstruction (in Lean with standard axioms)**: via `PaperLib.BanachLocalTheory.rademacherMoment_two_mul_le`, every `D`-almost-Euclidean embedding `EuclideanSpace 𝕜 (Fin k) →L[𝕜] ℓ_∞^N(𝕜)` (`𝕜 ∈ {ℝ, ℂ}`) satisfies `k ≤ 2 e D² (log N + 1)`, refuting any power-law `c N^α` bound; moreover, no linear isometry `EuclideanSpace ℝ (Fin 2) →ₗᵢ[ℝ] ℓ_∞^N(ℝ)` exists for any `N`.
4. **Gordon–Schechtman optimal `ε² log N` theorem (`[RCLike 𝕜]`, under standard Lean axioms) and corollaries**: unified real/complex proof of `TauCeti.dvoretzky_gordon_schechtman` via Schechtman's dyadic Gaussian chaining (`PaperLib.Analysis.BanachLocalTheory.GaussianChaining`), together with arbitrary-`ε`, two-sided embedding, prescribed-dimension embedding, infinite-dimensional real/complex subspace, and unified real/complex finite-representability corollaries.

**Main declarations**

- `TauCeti.exists_isometric_euclidean_submodule_of_innerProductSpace`, `TauCeti.euclideanSpace_top_banachMazurDist_eq_one`, `TauCeti.exists_isometric_line_submodule_of_finrank_pos`, `TauCeti.not_exists_finrank_pos_submodule_of_finrank_zero`: base cases in Lean with standard axioms.
- `TauCeti.dvoretzkyLogConst`, `TauCeti.dvoretzkyLogConst_def`, `TauCeti.dvoretzkyLogConst_pos`, `TauCeti.exists_almost_euclidean_submodule_log_finrank`, `TauCeti.exists_milman_dvoretzky_real`: proved under standard Lean axioms, Milman `O(log N)` theorem over `ℝ`.
- `TauCeti.finrank_le_of_almost_euclidean_embedding_piLp_top`, `TauCeti.finrank_le_of_almost_euclidean_embedding_piLp_top_of_two_le`, `TauCeti.finrank_le_of_submodule_piLp_top_banachMazurDist_lt`, `TauCeti.not_forall_power_law_almost_euclidean_submodule_piLp_top`, `TauCeti.not_exists_linearIsometry_euclideanSpace_fin_two_piLp_top`: proved in Lean with standard axioms, `ℓ_∞^N` sharpness and `ε = 0` exact-isometry obstruction.
- `TauCeti.dvoretzky_gordon_schechtman`: proved under standard Lean axioms, Gordon–Schechtman `c ε² log N` theorem.
- `TauCeti.exists_almost_euclidean_submodule_optimal_eps_pos`, `TauCeti.exists_almost_euclidean_embedding_optimal_eps`, `TauCeti.exists_almost_euclidean_embedding_of_le_optimal_eps`, `TauCeti.exists_almost_euclidean_submodule_rclike_of_not_finiteDimensional`, `TauCeti.finitelyRepresentable_of_innerProductSpace_rclike`: consequences in Lean with standard axioms over `ℝ` and `ℂ`.

**Literature-linked results**

- *theorem, close match* — Proves Milman's logarithmic dimension bound for almost-Euclidean subspaces of finite-dimensional normed spaces and establishes sharpness up to constants in l-infinity. (19 declarations; Figiel, Lindenstrauss & Milman 1977; Milman 1992; Klartag & Vershynin 2007)

**Sources**: [Pisier 1989](https://doi.org/10.1017/cbo9780511662454), *The Volume of Convex Bodies and Banach Space Geometry*; [Albiac & Kalton 2016](https://doi.org/10.1007/978-3-319-31557-7), *Topics in Banach Space Theory*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability*; [Figiel, Lindenstrauss & Milman 1977](https://doi.org/10.1007/bf02392234), *The dimension of almost spherical sections of convex bodies*; [Klartag & Vershynin 2007](https://doi.org/10.1007/s11856-006-0007-1), *Small ball probability and Dvoretzky's Theorem*; [Milman 1992](https://doi.org/10.1007/bf01896663), *Dvoretzky's theorem - Thirty years later*


### Schechtman's Gaussian Chaining for Optimal Dvoretzky Sections over `ℝ` and `ℂ`

`PaperLib.Analysis.BanachLocalTheory.GaussianChaining` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachLocalTheory/GaussianChaining.lean) · 4 public theorems · 6 definitions · 1,329 lines

This module develops the unified real and complex (`[RCLike 𝕜]`) Gaussian chaining argument of Schechtman (1989) establishing optimal `O(ε² log N)` almost-Euclidean sections in finite-dimensional normed spaces over `ℝ` and `ℂ`.

**Main declarations**

- `ContinuousLinearEquiv.IsMaxVolumeEllipsoid.exists_orthonormal_one_half_le_norm_apply_rclike`: Dvoretzky–Rogers orthonormal contact extraction from John's ellipsoid over any `[RCLike 𝕜]`.
- `TauCeti.exists_finset_isCover_sphere_euclideanSpace_rclike`: volumetric covering bound `(1 + 2 / η) ^ (2 * k)` for the unit sphere of `EuclideanSpace 𝕜 (Fin k)`.
- `TauCeti.exists_almost_euclidean_embedding_schechtman`: Schechtman's dyadic Gaussian chaining producing a `𝕜`-linear `(1 ± δ)`-embedding `EuclideanSpace 𝕜 (Fin k) →L[𝕜] F` from a contraction `J₀ : EuclideanSpace 𝕜 (Fin m) →L[𝕜] F` with `1 / 2 ≤ ‖J₀ (e j)‖` whenever `24 * k * log 2 ≤ δ ^ 2 * log m / (131072 * π ^ 2)`.
- `TauCeti.exists_submodule_banachMazurDist_lt_of_embedding_rclike`: converts a two-sided `(1 ± ε / (ε + 3))`-embedding into a `k`-dimensional `𝕜`-submodule at Banach–Mazur distance `< 1 + ε` from `EuclideanSpace 𝕜 (Fin k)`.

**Literature-linked results**

- *theorem, close match* — Constructs metric coverings of Euclidean spheres over real or complex scalars and proves almost-Euclidean subspace embeddings via Gaussian comparison and net discretization. (4 declarations; Gordon 1985; Figiel, Lindenstrauss & Milman 1977; Klartag & Vershynin 2007)

**Sources**: [Pisier 1989](https://doi.org/10.1017/cbo9780511662454), *The Volume of Convex Bodies and Banach Space Geometry*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability*; [Gordon 1985](https://doi.org/10.1007/bf02759761), *Some inequalities for Gaussian processes and applications*; [Figiel, Lindenstrauss & Milman 1977](https://doi.org/10.1007/bf02392234), *The dimension of almost spherical sections of convex bodies*; [Klartag & Vershynin 2007](https://doi.org/10.1007/s11856-006-0007-1), *Small ball probability and Dvoretzky's Theorem*


### Martingale Chaining for Gaussian Blocks and Rademacher Comparison

`PaperLib.Analysis.BanachLocalTheory.GaussianChainingT` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachLocalTheory/GaussianChainingT.lean) · 3 public theorems · 0 definitions · 372 lines

**Public declarations** (extracted from source; the module docstring lists none)

`martingale_chaining_sup_sign_rpow_le`, `rademacher_contraction_rpow_le`, `gaussianMoment_le_sqrt_log_mul_rademacherMoment`

**Literature-linked results**

- *theorem, close match* — Proves dyadic martingale chaining bounds, Rademacher contraction inequalities, and the square-root-logarithmic comparison bound of Gaussian moments by Rademacher moments. (3 declarations; Talagrand 1992; Maurey & Pisier 1976)

**Sources**: [Ledoux & Talagrand 1991](https://doi.org/10.1007/978-3-642-20212-4), *Probability in Banach Spaces*; [Diestel, Jarchow & Tonge 1995](https://doi.org/10.1017/cbo9780511526138), *Absolutely Summing Operators*; [Talagrand 1992](https://doi.org/10.1007/bf01231344), *Cotype and (q, 1)-summing norm in a Banach space*; [Maurey & Pisier 1976](https://doi.org/10.4064/sm-58-1-45-90), *Séries de variables aléatoires vectorielles indépendantes et propriétés géométriques des espaces de Banach*


### Talagrand's Full Gaussian Cotype `q` Theorem

`PaperLib.Analysis.BanachLocalTheory.GaussianCotype` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachLocalTheory/GaussianCotype.lean) · 1 public theorems · 0 definitions · 289 lines

Proves `TauCeti.full_gaussian_cotype_of_sign_sup_summing`.

**Public declarations** (extracted from source; the module docstring lists none)

`full_gaussian_cotype_of_sign_sup_summing`

**Literature-linked results**

- *theorem, close match* — Deduces full Gaussian cotype of a Banach space from sign-supremum summing bounds on the identity operator. (1 declaration; Talagrand 1992; Maurey & Pisier 1976)

**Sources**: [Diestel, Jarchow & Tonge 1995](https://doi.org/10.1017/cbo9780511526138), *Absolutely Summing Operators*; [Ledoux & Talagrand 1991](https://doi.org/10.1007/978-3-642-20212-4), *Probability in Banach Spaces*; [Talagrand 1992](https://doi.org/10.1007/bf01231344), *Cotype and (q, 1)-summing norm in a Banach space*; [Maurey & Pisier 1976](https://doi.org/10.4064/sm-58-1-45-90), *Séries de variables aléatoires vectorielles indépendantes et propriétés géométriques des espaces de Banach*


### Gaussian Tail Moments and Operator Contraction

`PaperLib.Analysis.BanachLocalTheory.GaussianTail` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachLocalTheory/GaussianTail.lean) · 10 public theorems · 0 definitions · 381 lines

Sub-Gaussian MGF and `L^q` maximum bounds for Lipschitz observables on `(E, stdGaussian E)`, Gaussian projection contraction, operator-norm moment bounds, and `L^q` Minkowski inequalities.

**Public declarations** (extracted from source; the module docstring lists none)

`hasSubgaussianMGF_sub_integral_stdGaussian_of_lipschitz`, `integral_max_pos_rpow_le_of_hasSubgaussianMGF`, `integral_max_pos_rpow_le_of_lipschitz`, `norm_rpow_le_half_add_sub`, `map_coisometry_stdGaussian`, `integrable_norm_comp_rpow_stdGaussian`, `integral_norm_comp_starProjection_rpow_le`, `opNorm_le_sqrt_pi_div_two_mul_gaussianMoment`, `lp_integral_add_le`, `lp_integral_finsetSum_le`

**Literature-linked results**

- *theorem, close match* — Proves subgaussian moment-generating-function and Lp deviation bounds for Lipschitz functions of standard Gaussian vectors together with coisometry invariance and operator-norm bounds. (10 declarations; Gordon 1985; Figiel, Lindenstrauss & Milman 1977)

**Sources**: [Ledoux & Talagrand 1991](https://doi.org/10.1007/978-3-642-20212-4), *Probability in Banach Spaces*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities*; [Gordon 1985](https://doi.org/10.1007/bf02759761), *Some inequalities for Gaussian processes and applications*; [Figiel, Lindenstrauss & Milman 1977](https://doi.org/10.1007/bf02392234), *The dimension of almost spherical sections of convex bodies*


### Greedy Subspace Extraction and Equal-Norm Gaussian Cotype

`PaperLib.Analysis.BanachLocalTheory.GreedyCotype` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachLocalTheory/GreedyCotype.lean) · 11 public theorems · 2 definitions · 390 lines

Greedy subspace extraction and equal-norm Gaussian cotype `q` (`q > 2`).

**Public declarations** (extracted from source; the module docstring lists none)

`sqrt_pi_div_two_le_two`, `coordLinOp_basisFun`, `norm_le_opNorm_coordLinOp`, `integral_coordLinOp_orthonormal_rpow_le`, `subsetEmbed`, `coordLinOp_subsetEmbed`, `subsetEmbed_inner_eq_zero_of_disjoint`, `opNorm_map_linearIsometry_eq`, `integral_starProjection_map_linearIsometry_eq`, `sum_norm_starProjection_basis_sq`, `exists_greedy_subspace_opNorm_le`, `equal_norm_gaussian_cotype`

**Literature-linked results**

- *theorem, close match* — Establishes orthogonal projection norm identities, greedy low-norm subspace extraction, and equal-norm Gaussian cotype estimates. (11 declarations; Talagrand 1992; Gordon 1985)

**Sources**: [Diestel, Jarchow & Tonge 1995](https://doi.org/10.1017/cbo9780511526138), *Absolutely Summing Operators*; [Ledoux & Talagrand 1991](https://doi.org/10.1007/978-3-642-20212-4), *Probability in Banach Spaces*; [Talagrand 1992](https://doi.org/10.1007/bf01231344), *Cotype and (q, 1)-summing norm in a Banach space*; [Gordon 1985](https://doi.org/10.1007/bf02759761), *Some inequalities for Gaussian processes and applications*


### Compatibility Forwarding Shim: `PaperLib.Analysis.BanachLocalTheory.GreedyMaurey`

`PaperLib.Analysis.BanachLocalTheory.GreedyMaurey` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachLocalTheory/GreedyMaurey.lean) · 0 public theorems · 1 definitions · 20 lines

Backward-compatible forwarding shim re-exporting all public declarations from the canonical module `PaperLib.Analysis.Normed.GreedyMaurey`.

**Public declarations** (extracted from source; the module docstring lists none)

`greedyMaureyCompat`

**Sources**: [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability*; [Albiac & Kalton 2016](https://doi.org/10.1007/978-3-319-31557-7), *Topics in Banach Space Theory*; [Barron 1993](https://doi.org/10.1109/18.256500), *Universal approximation bounds for superpositions of a sigmoidal function*; [Maurey & Pisier 1976](https://doi.org/10.4064/sm-58-1-45-90), *Séries de variables aléatoires vectorielles indépendantes et propriétés géométriques des espaces de Banach*


### Grünbaum's Two-Dimensional Hilbert Projection Bound and the Chalmers–Lewicki Theorem

`PaperLib.Analysis.BanachLocalTheory.GrunbaumProjection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachLocalTheory/GrunbaumProjection.lean) · 15 public theorems · 1 definitions · 861 lines

This module develops projection-constant bounds and extremal witnesses in low dimensions under standard Lean axioms, culminating in the Chalmers–Lewicki two-dimensional maximal projection constant theorem:

1. **Dimension-`≤ 1` projection constants**: Over `𝕜 ∈ {ℝ, ℂ}`, every subspace or normed space of dimension at most `1` has relative and absolute projection constant at most `1`, with exact equality `= 1` in dimension `1`.
2. **Grünbaum two-dimensional real Hilbert projection bound (`1960`)**: Using discrete `N`-point Fourier frames on the unit semicircle, Hahn–Banach coordinate functional extensions, polar angle representation, and `1`-Lipschitz Riemann-sum comparison against the `π`-periodic integral `∫_0^π |cos(t - α)| dt = 2`, every isometric copy of `EuclideanSpace ℝ (Fin 2)` in an arbitrary real normed space `X` has relative projection constant `≤ 4 / π`, and every real inner product space `E` of dimension `≤ 2` satisfies `λ_ℝ(E) ≤ 4 / π`.
3. **Zero-sum `ℓ_1^{n+1}(ℝ)` hyperplanes and dimension-`3` sharpness**: For every `n : ℕ`, the `n`-dimensional zero-sum hyperplane `H_n = ker(∑_{i=0}^n x_i)` inside `ℓ_1^{n+1}(ℝ)` has exact relative projection constant `2n / (n + 1)`. Specializing to `n = 2` gives a `2`-dimensional space with `λ_ℝ(H_2) ≥ 4 / 3`, while `n = 3` gives a `3`-dimensional space with `λ_ℝ(H_3) ≥ 3 / 2 > 4 / 3`, proving sharpness of `dim_ℝ E ≤ 2`.
4. **Chalmers–Lewicki maximal two-dimensional projection constant theorem and consequences**: Combining universal `ℓ_∞` reduction, the Chalmers–Lewicki / Foucart–Skrzypek Gram-sum trace characterization, and the Deręgowska–Lewandowska planar evaluation `maxProjConst 2 = 4 / 3`, `NormedSpace.chalmers_lewicki_projectionConstant_le_four_thirds` establishes `λ_ℝ(E) ≤ 4 / 3` for `dim_ℝ E ≤ 2`, yielding `λ_ℝ(M, X) ≤ 4 / 3`, existence of projections of norm `< c` for every `c > 4 / 3`, and exact attainment `λ_ℝ(H_2) = 4 / 3`.

**Main declarations**

- `Submodule.relativeProjectionConstant_le_one_of_finrank_le_one`, `Submodule.relativeProjectionConstant_eq_one_of_finrank_eq_one`, `NormedSpace.projectionConstant_le_one_of_finrank_le_one`, `NormedSpace.projectionConstant_eq_one_of_finrank_eq_one`: dimension-`≤ 1` bounds and exact dimension-`1` evaluations.
- `Submodule.exists_retraction_range_euclidean_fin_two`, `Submodule.relativeProjectionConstant_le_four_div_pi_of_linearIsometry_euclidean_fin_two`, `NormedSpace.projectionConstant_le_four_div_pi_of_innerProductSpace_finrank_le_two`: Grünbaum's `4 / π` bound for isometric copies of `ℓ_2^2(ℝ)` and real inner product spaces of dimension `≤ 2`.
- `Submodule.exists_finrank_eq_and_relativeProjectionConstant_eq_two_mul_div_add_one`, `NormedSpace.exists_finrank_two_four_thirds_le_projectionConstant`, `NormedSpace.exists_finrank_three_three_halves_le_projectionConstant`, `NormedSpace.exists_finrank_three_four_thirds_lt_projectionConstant`: `ℓ_1^{n+1}(ℝ)` zero-sum hyperplane evaluations, `4 / 3` lower witness in dimension `2`, and `3 / 2 > 4 / 3` dimension-`3` counterexample.
- `NormedSpace.chalmers_lewicki_projectionConstant_le_four_thirds`: Chalmers–Lewicki theorem (`λ_ℝ(E) ≤ 4 / 3` for `Module.finrank ℝ E ≤ 2`).
- `Submodule.relativeProjectionConstant_le_four_thirds_of_finrank_le_two`, `Submodule.exists_projection_norm_lt_of_finrank_le_two`, `NormedSpace.exists_finrank_two_projectionConstant_eq_four_thirds`: relative projection bounds, existence of `< c` retractions for `c > 4 / 3`, and exact attainment `= 4 / 3` in dimension `2`.

**Literature-linked results**

- *theorem, close match* — Computes exact projection constants of one-dimensional and two-dimensional Euclidean spaces, constructs extremal two-dimensional and three-dimensional examples, and proves the four-thirds planar projection bound. (15 declarations; Grunbaum 1960; Chalmers & Lewicki 2003; Chalmers & Lewicki 2009)

**Sources**: [Wojtaszczyk 1991](https://doi.org/10.1017/cbo9780511608735), *Banach Spaces for Analysts*; [Diestel, Jarchow & Tonge 1995](https://doi.org/10.1017/cbo9780511526138), *Absolutely Summing Operators*; [Grunbaum 1960](https://doi.org/10.2307/1993567), *Projection Constants*; [Chalmers & Lewicki 2003](https://doi.org/10.1016/s0022-1236(02)00080-0), *Symmetric spaces with maximal projection constants*; [Chalmers & Lewicki 2009](https://doi.org/10.1016/j.jfa.2009.01.005), *Three-dimensional subspace of l-infinity(5) with maximal projection constant*


### Hilbert Ellipsoids and Non-Ellipsoidal Null Sequences in Banach Spaces

`PaperLib.Analysis.BanachLocalTheory.HilbertEllipsoid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachLocalTheory/HilbertEllipsoid.lean) · 29 public theorems · 3 definitions · 722 lines

This module develops the theory of **Hilbert ellipsoids** (`NormedSpace.IsHilbertEllipsoid`) in real normed spaces and proves the classical result of Fonf–Johnson–Plichko–Shevchyk (2006) that in `ℓ¹(ℕ, ℝ)` there exists an injective null sequence converging to `0` that is not contained in any Hilbert ellipsoid.

**Main declarations**

- `NormedSpace.IsHilbertEllipsoid`: predicate asserting that `C : Set E` is the image `T '' Metric.closedBall x₀ r` of a closed ball in a real Hilbert space `H : Type u` under a continuous linear operator `T : H →L[ℝ] E`.
- `NormedSpace.isHilbertEllipsoid_def`, `NormedSpace.isHilbertEllipsoid_iff`, `NormedSpace.isHilbertEllipsoid_of_image_closedBall`, `NormedSpace.isHilbertEllipsoid_image_closedBall`: definitional API and universe-independent construction from any real Hilbert space `H : Type v` via the orthogonal complement `(LinearMap.ker T.toLinearMap)ᗮ` and `Shrink.{u}`.
- `NormedSpace.IsHilbertEllipsoid.isCompact_toWeakSpace`, `NormedSpace.IsHilbertEllipsoid.isClosed`, `NormedSpace.IsHilbertEllipsoid.isBounded`, `NormedSpace.IsHilbertEllipsoid.convex`, `NormedSpace.IsHilbertEllipsoid.subset_image_closedBall_zero_one`, `NormedSpace.IsHilbertEllipsoid.image`, `ContinuousLinearEquiv.isHilbertEllipsoid_image`: weak compactness, norm closedness, boundedness, convexity, centered unit-ball domination, and stability under continuous linear maps and topological linear equivalences.
- `NormedSpace.isHilbertEllipsoid_closedBall_of_innerProductSpace`, `NormedSpace.exists_isHilbertEllipsoid_superset_of_isBounded_innerProductSpace`, `NormedSpace.exists_isHilbertEllipsoid_superset_of_isCompact_innerProductSpace`: closed balls in Hilbert spaces are Hilbert ellipsoids, and every bounded or compact subset of a real Hilbert space is contained in a Hilbert ellipsoid.
- `NormedSpace.nonEllipsoidSeq`, `NormedSpace.nonEllipsoidSeq_def`, `NormedSpace.nonEllipsoidSeq_apply`, `NormedSpace.norm_nonEllipsoidSeq`, `NormedSpace.nonEllipsoidSeq_ne_zero`, `NormedSpace.nonEllipsoidSeq_injective`, `NormedSpace.tendsto_nonEllipsoidSeq_zero`, `NormedSpace.not_subset_isHilbertEllipsoid_nonEllipsoidSeq`, `NormedSpace.not_insert_zero_subset_isHilbertEllipsoid_nonEllipsoidSeq`, `NormedSpace.exists_banach_nullSequence_not_subset_isHilbertEllipsoid`: explicit injective null sequence `(n + 1)^(-1/4) • e_n` in `ℓ¹(ℕ, ℝ)` not contained in any Hilbert ellipsoid (via the Rademacher / parallelogram-law averaging identity).
- `lp.diagonalMulCLM`, `lp.diagonalMulCLM_def`, `lp.diagonalMulCLM_apply`, `lp.norm_diagonalMulCLM_le`, `NormedSpace.exists_isHilbertEllipsoid_superset_sq_inv_single`: bounded diagonal multiplier `ℓ²(ι, ℝ) →L[ℝ] ℓ¹(ι, ℝ)` and positive witness showing that `n ↦ ((n + 1 : ℝ) ^ 2)⁻¹ • e_n` is contained in a Hilbert ellipsoid in `ℓ¹(ℕ, ℝ)`.

**Literature-linked results**

- *theorem, close match* — Establishes convexity, weak compactness, and linear-image invariance of Hilbert ellipsoids and characterizes when compact sets in Banach spaces lie inside Hilbert ellipsoids. (29 declarations; Lindenstrauss & Pełczyński 1968; Pełczyński 1960; Kwapień 1968)

**Sources**: [Diestel, Jarchow & Tonge 1995](https://doi.org/10.1017/cbo9780511526138), *Absolutely Summing Operators*; [Pisier 1989](https://doi.org/10.1017/cbo9780511662454), *The Volume of Convex Bodies and Banach Space Geometry*; [Lindenstrauss & Pełczyński 1968](https://doi.org/10.4064/sm-29-3-275-326), *Absolutely summing operators in Lp-spaces and their applications*; [Pełczyński 1960](https://doi.org/10.4064/sm-19-2-209-228), *Projections in certain Banach spaces*; [Kwapień 1968](https://doi.org/10.4064/sm-29-3-327-337), *Some remarks on (p,q)-absolutely summing operators in lp-spaces*


### Hitczenko's `L^p` Rademacher Sum Inequality

`PaperLib.Analysis.BanachLocalTheory.Hitczenko` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachLocalTheory/Hitczenko.lean) · 24 public theorems · 2 definitions · 981 lines

Building on `PaperLib.Analysis.BanachLocalTheory.Kahane` and `PaperLib.Analysis.Interpolation.SequenceCouple`, this module establishes Hitczenko's dimension-free, exponent-uniform two-sided `L^p` Rademacher sum equivalence (`1 ≤ p < ∞`) between the Rademacher `p`-th moment `rademacherMomentKhintchine p a` and Peetre's `K`-functional `seqKFunctional 1 2 (Real.sqrt p) a` (equivalently Holmstedt's head-`ℓ¹` plus tail-`ℓ²` formula `holmstedtOneTwoExpr p a`).

**Main declarations**

- `TauCeti.hitczenkoLowerConst`, `TauCeti.hitczenkoLowerConst_def`, `TauCeti.hitczenkoLowerConst_pos`, `TauCeti.hitczenkoUpperConst`, `TauCeti.hitczenkoUpperConst_def`, `TauCeti.hitczenkoUpperConst_pos`: universal positive Hitczenko constants `1 / 218` and `√2`.
- `TauCeti.rademacherMoment_add_le_hitczenko`, `TauCeti.rademacherMoment_smul_units`, `TauCeti.rademacherMoment_neg_hitczenko`, `TauCeti.rademacherMoment_abs`, `TauCeti.rademacherMoment_absDescSort`, `TauCeti.cosh_ge_exp_sq_div_three`: subadditivity of Rademacher `p`-th moments (`1 ≤ p`), sign-flip and decreasing-rearrangement invariance, and the hyperbolic cosine lower bound `exp (u ^ 2 / 3) ≤ cosh u` for `|u| ≤ 1`.
- `TauCeti.rademacherMoment_le_norm_toLp_one`, `TauCeti.khintchineUpperConst_le_sqrt_two_mul_sqrt`, `TauCeti.rademacherMoment_le_hitczenko`: universal upper bound `R_p(a) ≤ √2 * seqKFunctional 1 2 (√p) a`.
- `TauCeti.hitczenkoLowerConst_mul_seqKFunctional_le_rademacherMoment`, `TauCeti.hitczenko_rademacherMoment_bounds`, `TauCeti.hitczenko_rademacherMoment_fintype`: universal lower bound and two-sided Hitczenko equivalence on `Fin m → ℝ` and arbitrary `[Fintype ι]` index types.
- `TauCeti.rademacherMoment_fin_succ_cons`, `TauCeti.expect_abs_add_rademacher_rpow_eq_rademacherMoment`, `TauCeti.expect_abs_add_mul_rademacher_rpow_eq_rademacherMoment`: symmetric sign-splitting and constant-shift equivalence for `a₀ + ∑ i, ε_i a_i`.
- `TauCeti.hitczenko_fin4_witness_p2`, `TauCeti.hitczenko_fin4_witness_p4`, `TauCeti.not_exists_const_norm_toLp_one_le_mul_rademacherMoment_two`, `TauCeti.rademacherMoment_zero_zero`, `TauCeti.not_rademacherMoment_le_hitczenko_at_zero`: active `Fin 4 → ℝ` non-vacuity witnesses and sharpness counterexamples.

**Literature-linked results**

- *theorem, close match* — Proves rearrangement invariance of Rademacher moments, subgaussian square-root-p Khintchine upper bounds, and Hitczenko's sharp two-sided equivalence between Rademacher moments and partitioned l1-plus-l2 norms. (24 declarations; Hitczenko 1990; Hitczenko 1990; Montgomery-Smith 1990)

**Sources**: [Ledoux & Talagrand 1991](https://doi.org/10.1007/978-3-642-20212-4), *Probability in Banach Spaces*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability*; [Hytönen, van Neerven, Veraar & Weis 2016](https://doi.org/10.1007/978-3-319-48520-1), *Analysis in Banach Spaces*; [Hitczenko 1990](https://doi.org/10.1214/aop/1176990639), *Best Constants in Martingale Version of Rosenthal's Inequality*; [Hitczenko 1990](https://doi.org/10.1007/bf01474643), *Upper bounds for the Lp-norms of martingales*; [Montgomery-Smith 1990](https://doi.org/10.1090/s0002-9939-1990-1013975-0), *The Distribution of Rademacher Sums*


### $\lambda$-Injective Banach Spaces and Complemented Subspaces

`PaperLib.Analysis.BanachLocalTheory.Injective.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachLocalTheory/Injective/Basic.lean) · 55 public theorems · 7 definitions · 932 lines

This module develops the foundational metric extension and complementation theory of $\lambda$-injective and $\lambda^+$-injective normed and Banach spaces, isometric $\ell_\infty$-sum stability, coordinatewise Hahn–Banach $1$-injectivity of $\ell_\infty(I, \mathbb{K})$, isometric squareness ($X \simeq_{\mathrm{iso}} X \oplus_\infty X$) with its canonical instance on $\ell_\infty(\mathbb{N}, E)$, $\lambda$-complemented subspaces, attainment of relative projection constants, and the bridge from unattained relative projection constants inside $1$-injective ambient Banach spaces to $\lambda^+$-injective spaces that are not $\lambda$-injective.

**Main declarations**

- `NormedSpace.IsBanachInjective`: $\lambda$-injectivity of a normed $\mathbb{K}$-space `X : Type v` with respect to arbitrary subspaces of Banach spaces `Z : Type v`, together with monotonicity `NormedSpace.IsBanachInjective.mono`, isometric invariance `LinearIsometryEquiv.isBanachInjective_iff`, unit lower bound `NormedSpace.IsBanachInjective.one_le` on nontrivial complete spaces, and equivalence with extension from closed subspaces `NormedSpace.isBanachInjective_iff_forall_isClosed`.
- `NormedSpace.IsBanachPlusInjective`: $\lambda^+$-injectivity (`∀ ε > 0, IsBanachInjective 𝕜 (lam + ε) X`), with monotonicity, isometric invariance, and unit lower bound `NormedSpace.IsBanachPlusInjective.one_le`.
- `NormedSpace.IsBanachInjective.piLp_infty`, `NormedSpace.isBanachInjective_one_piLp_infty`, `NormedSpace.exists_extension_lp_infty_norm_eq`, `NormedSpace.isBanachInjective_lp_infty`, `NormedSpace.isBanachInjective_self`: finite $\ell_\infty$-product stability of $\lambda$-injectivity and coordinatewise Hahn–Banach $1$-injectivity of $\ell_\infty(I, \mathbb{K})$ and $\mathbb{K}$.
- `NormedSpace.withLpInftyProdEquiv`, `NormedSpace.IsIsometricallySquare`, `NormedSpace.isIsometricallySquare_lp_infty_nat`: canonical linear isometric equivalence `WithLp ∞ (X × Y) ≃ₗᵢ[𝕜] X × Y`, the isometric squareness predicate `Nonempty (X ≃ₗᵢ[𝕜] WithLp ∞ (X × X))`, and isometric squareness of `lp (fun _ : ℕ ↦ E) ∞`.
- `Submodule.IsLambdaComplemented`, `Submodule.IsContractiveComplemented`, `Submodule.isLambdaComplemented_iff_exists_isIdempotentElem`, `Submodule.IsLambdaComplemented.isClosed`, `NormedSpace.IsBanachInjective.isLambdaComplemented_range_linearIsometry`, `NormedSpace.IsBanachInjective.isContractiveComplemented_range_linearIsometry`: $\lambda$- and $1$-complemented subspaces, idempotent projection characterizations, closedness, and complementation of isometric copies of $\lambda$-injective spaces inside Banach spaces.
- `Submodule.IsRelativeProjConstAttained`, `Submodule.nontrivial_of_not_isRelativeProjConstAttained`, `Submodule.one_le_relativeProjectionConstant_of_not_attained`, `Submodule.one_le_toReal_relativeProjectionConstant_of_not_attained`, `Submodule.relativeProjectionConstant_lt_enorm_of_not_attained`, `Submodule.toReal_relativeProjectionConstant_lt_norm_of_not_attained`, `Submodule.isBanachPlusInjective_of_isBanachInjective_one`, `Submodule.isBanachPlusInjective_of_eq_ofReal`, `Submodule.not_isBanachInjective_of_not_isRelativeProjConstAttained`, `Submodule.not_isBanachInjective_of_eq_ofReal`, `Submodule.isBanachPlusInjective_and_not_isBanachInjective_of_not_attained`, `Submodule.isBanachPlusInjective_and_not_isBanachInjective_of_eq_ofReal`: attainment of relative projection constants and the projection-constant-to-injectivity bridge in both guarded `.toReal` and explicit `ENNReal.ofReal` forms.
- `NormedSpace.isBanachInjective_lp_infty_nat_real`, `NormedSpace.exists_nontrivial_banach_not_isBanachInjective_one`: positive and negative non-vacuity benchmark witnesses on nontrivial Banach spaces.

**Literature-linked results**

- *theorem, close match* — Establishes equivalences between operator extension and projection properties, permanence under complemented subspaces and l-infinity products, and 1-injectivity of bounded function spaces. (55 declarations; Nachbin 1950; Kelley 1952; Phillips 1940)

**Sources**: [Lindenstrauss & Tzafriri 1977](https://doi.org/10.1007/978-3-642-66557-8), *Classical Banach Spaces I*; [Megginson 1998](https://doi.org/10.1007/978-1-4612-0603-3), *An Introduction to Banach Space Theory*; [Albiac & Kalton 2016](https://doi.org/10.1007/978-3-319-31557-7), *Topics in Banach Space Theory*; [Nachbin 1950](https://doi.org/10.1090/s0002-9947-1950-0032932-3), *A theorem of the Hahn-Banach type for linear transformations*; [Kelley 1952](https://doi.org/10.1090/s0002-9947-1952-0045940-5), *Banach Spaces with the Extension Property*; [Phillips 1940](https://doi.org/10.1090/s0002-9947-1940-0004094-3), *On Linear Transformations*


### Hyperplane Projections and the Blatter–Cheney Formula on $\ell_\infty(\mathbb{N}, \mathbb{K})$

`PaperLib.Analysis.BanachLocalTheory.Injective.HyperplaneProjection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachLocalTheory/Injective/HyperplaneProjection.lean) · 36 public theorems · 5 definitions · 781 lines

This module develops the rank-one parametrization of bounded linear retractions onto closed hyperplanes $\ker f$ of a normed $\mathbb{K}$-space, the universal upper bound $\lambda_{\mathbb{K}}(\ker f, X) \le 2$, the canonical $\ell_1 \oplus_1 \mathcal{S}$ decomposition of the dual space $\ell_\infty(\mathbb{N}, \mathbb{K})^*$ into $\ell_1$-functionals and singular functionals vanishing on $c_0$, the Blatter–Cheney norm-additivity identity $\|\iota(g) + \varphi\| = \|g\|_1 + \|\varphi\|$, and the exact Blatter–Cheney formula for the operator norm of a hyperplane retraction in $\ell_\infty(\mathbb{N}, \mathbb{K})$.

**Main declarations**

- `Submodule.hyperplaneRetraction`, `Submodule.hyperplaneRetraction_coe`, `Submodule.hyperplaneRetraction_fix`, `Submodule.norm_hyperplaneRetraction_le`, `Submodule.exists_unique_hyperplaneRetraction_eq`, `Submodule.relativeProjectionConstant_ker_le_two`: rank-one parametrization of bounded retractions onto $\ker f$ by normalized transverse vectors $z$ ($f(z) = 1$), uniqueness of the parametrizing vector, and the universal upper bound $\lambda_{\mathbb{K}}(\ker f, X) \le 2$.
- `lp.stdUnitVec`, `lp.l1ToDualInfty`, `lp.norm_l1ToDualInfty`, `lp.IsSingularFunctional`: canonical unit vectors $e_k \in \ell_\infty(\mathbb{N}, \mathbb{K})$, isometric embedding $\ell_1(\mathbb{N}, \mathbb{K}) \hookrightarrow \ell_\infty(\mathbb{N}, \mathbb{K})^*$, and singular functionals vanishing on every $e_k$.
- `lp.exists_unique_l1_singular_decomp`, `lp.norm_l1ToDualInfty_add_singular`: unique $\ell_1$–singular decomposition of $\ell_\infty(\mathbb{N}, \mathbb{K})^*$ and exact $\ell_1$-sum norm additivity.
- `lp.bddAbove_range_hyperplaneRetraction_lp_infty`, `lp.norm_hyperplaneRetraction_lp_infty`, `lp.norm_hyperplaneRetraction_lp_infty_of_singular`: exact Blatter–Cheney norm formula for hyperplane retractions in $\ell_\infty(\mathbb{N}, \mathbb{K})$ and its purely singular specialization $\|P\| = 1 + \|z\|_\infty$.

**Literature-linked results**

- *theorem, close match* — Proves exact operator-norm formulas for hyperplane projections, establishes the universal upper bound of two for hyperplane relative projection constants, and decomposes duals of l-infinity into l1 and singular parts. (36 declarations; Blatter & Cheney 1974; Phillips 1940; Isbell & Semadeni 1963)

**Sources**: [Megginson 1998](https://doi.org/10.1007/978-1-4612-0603-3), *An Introduction to Banach Space Theory*; [Wojtaszczyk 1991](https://doi.org/10.1017/cbo9780511608735), *Banach Spaces for Analysts*; [Blatter & Cheney 1974](https://doi.org/10.1007/bf02417105), *Minimal projections on hyperplanes in sequence spaces*; [Phillips 1940](https://doi.org/10.1090/s0002-9947-1940-0004094-3), *On Linear Transformations*; [Isbell & Semadeni 1963](https://doi.org/10.1090/s0002-9947-1963-0146649-7), *Projection constants and spaces of continuous functions*


### Metric Injectivity, Squareness, and $\ell_\infty$ Embeddings for $L^\infty([0, 1])$

`PaperLib.Analysis.BanachLocalTheory.Injective.LinftyUnitInterval` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachLocalTheory/Injective/LinftyUnitInterval.lean) · 19 public theorems · 14 definitions · 934 lines

This module establishes the metric Banach-space geometry of $L^\infty([0, 1], \mathbb{K})$ over $\mathbb{K} \in \{\mathbb{R}, \mathbb{C}\}$ (in both the `unitInterval` and `volume.restrict (Set.Icc (0 : ℝ) 1)` models):

1. Since $C([0, 1], \mathbb{K})$ is separable and dense in $L^1([0, 1], \mathbb{K})$, the predual $L^1([0, 1], \mathbb{K})$ is separable; combining this with the isometric duality $L^\infty([0, 1], \mathbb{K}) \simeq_{\mathrm{iso}} L^1([0, 1], \mathbb{K})^*$ yields a linear isometric embedding $L^\infty([0, 1], \mathbb{K}) \hookrightarrow \ell_\infty(\mathbb{N}, \mathbb{K})$.
2. Partitioning $(0, 1]$ into the disjoint positive-measure geometric shells $(2^{-(n+1)}, 2^{-n}]$ gives an explicit linear isometric embedding $\ell_\infty(\mathbb{N}, \mathbb{K}) \hookrightarrow L^\infty([0, 1], \mathbb{K})$.
3. Bisecting $[0, 1]$ into $[0, 1/2]$ and $(1/2, 1]$ gives a surjective linear isometry $L^\infty([0, 1], \mathbb{K}) \simeq_{\mathrm{iso}} L^\infty([0, 1], \mathbb{K}) \oplus_\infty L^\infty([0, 1], \mathbb{K})$, so $L^\infty([0, 1], \mathbb{K})$ is isometrically square.
4. Extending dyadic cell averages by Hahn–Banach, taking a weak-$*$ cluster point along a nonprincipal ultrafilter on $\mathbb{N}$ via $L^\infty([0, 1]) \simeq L^1([0, 1])^*$, and applying $L^1$-convergence of dyadic conditional expectations proves $1$-injectivity of $L^\infty([0, 1], \mathbb{K})$.
5. Transporting along `LInftyUnitIntervalEquivRestrictIcc` yields the corresponding results on `volume.restrict (Set.Icc (0 : ℝ) 1)` and mutual $1$-complemented isometric copies between $\ell_\infty(\mathbb{N}, \mathbb{K})$ and $L^\infty([0, 1], \mathbb{K})$.

**Main declarations**

- `MeasureTheory.Lp.separableSpace_one_unitInterval`, `MeasureTheory.Lp.nonempty_linearIsometry_LInfty_unitInterval_lp_infty`: separability of `Lp 𝕜 1 (volume : Measure unitInterval)` and isometric embedding of `Lp 𝕜 ∞ (volume : Measure unitInterval)` into `lp (fun _ : ℕ ↦ 𝕜) ∞`.
- `MeasureTheory.Lp.lpInftyToLInftyUnitInterval`, `MeasureTheory.Lp.coeFn_lpInftyToLInftyUnitInterval`, `MeasureTheory.Lp.ae_lpInftyToLInftyUnitInterval_eq_of_mem`: explicit dyadic-shell linear isometric embedding `lp (fun _ : ℕ ↦ 𝕜) ∞ →ₗᵢ[𝕜] Lp 𝕜 ∞ (volume : Measure unitInterval)`.
- `MeasureTheory.Lp.LInftyUnitIntervalSquareEquiv`, `MeasureTheory.Lp.coeFn_LInftyUnitIntervalSquareEquiv_fst`, `MeasureTheory.Lp.coeFn_LInftyUnitIntervalSquareEquiv_snd`, `MeasureTheory.Lp.isIsometricallySquare_LInfty_unitInterval`: bisection linear isometric equivalence and isometric squareness of `Lp 𝕜 ∞ (volume : Measure unitInterval)`.
- `MeasureTheory.Lp.isBanachInjective_one_LInfty_unitInterval`: $1$-injectivity of `Lp 𝕜 ∞ (volume : Measure unitInterval)`.
- `MeasureTheory.Lp.LInftyUnitIntervalEquivRestrictIcc`, `MeasureTheory.Lp.isIsometricallySquare_LInfty_Icc`, `MeasureTheory.Lp.isBanachInjective_one_LInfty_Icc`, `MeasureTheory.Lp.exists_oneComplemented_lp_infty_equiv_LInfty_unitInterval`, `MeasureTheory.Lp.exists_oneComplemented_LInfty_unitInterval_equiv_lp_infty`, `MeasureTheory.Lp.exists_oneComplemented_lp_infty_equiv_LInfty_Icc`, `MeasureTheory.Lp.exists_oneComplemented_LInfty_Icc_equiv_lp_infty`: transport to `volume.restrict (Set.Icc (0 : ℝ) 1)` and mutual $1$-complemented isometric embeddings.

**Literature-linked results**

- *theorem, close match* — Proves 1-injectivity and isometric squareness of L-infinity on the unit interval and deduces via Pełczyński's decomposition method that it is linearly isomorphic to sequence l-infinity. (19 declarations; Pełczyński 1960; Phillips 1940; Nachbin 1950)

**Sources**: [Lindenstrauss & Tzafriri 1977](https://doi.org/10.1007/978-3-642-66557-8), *Classical Banach Spaces I*; [Albiac & Kalton 2016](https://doi.org/10.1007/978-3-319-31557-7), *Topics in Banach Space Theory*; [Lacey 1974](https://doi.org/10.1007/978-3-642-65762-7), *The Isometric Theory of Classical Banach Spaces*; [Pełczyński 1960](https://doi.org/10.4064/sm-19-2-209-228), *Projections in certain Banach spaces*; [Phillips 1940](https://doi.org/10.1090/s0002-9947-1940-0004094-3), *On Linear Transformations*; [Nachbin 1950](https://doi.org/10.1090/s0002-9947-1950-0032932-3), *A theorem of the Hahn-Banach type for linear transformations*


### Closed Hyperplanes in $\ell_\infty(\mathbb{N}, \mathbb{K})$ with Unattained Projection Constants

`PaperLib.Analysis.BanachLocalTheory.Injective.NonAttainedHyperplane` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachLocalTheory/Injective/NonAttainedHyperplane.lean) · 32 public theorems · 10 definitions · 1,461 lines

This module constructs explicit closed hyperplanes $Y_0 = \ker f \subseteq \ell_\infty(\mathbb{N}, \mathbb{K})$ ($\mathbb{K} \in \{\mathbb{R}, \mathbb{C}\}$) whose relative projection constant equals any prescribed value $\alpha \in (1, 2]$ yet is never attained by any bounded linear retraction onto $Y_0$, established under standard Lean axioms:

- **Isbell–Semadeni ($\alpha = 2$):** $\varphi = \frac{1}{2}(L - \delta_U)$ from a Cesàro ultrafilter mean $L$ and an ultrafilter $U$ extending the $L$-density-$1$ filter gives a singular unit-norm functional not attaining its norm on the unit ball, so $\ker \varphi$ has unattained relative projection constant $2$.
- **Kania–Lewicki ($\alpha \in (1, 2)$):** combining an explicit positive $\ell_1$-sequence $g$ with a balanced ultrafilter difference $\varphi$ yields $f = \iota g + \varphi$ of norm $1$ whose kernel $\ker f$ has unattained relative projection constant $\alpha$, giving $(\alpha^+)$-injective non-$\alpha$-injective hyperplanes in $\ell_\infty(\mathbb{N}, \mathbb{K})$ for all $\alpha \in (1, 2]$.

**Main declarations**

- `lp.indicatorLp`, `lp.ultrafilterEvalDual`, `lp.cesaroUltrafilterDual`, `lp.densityOneFilter`, `lp.isbellSemadeniFunctional`, `NormedSpace.exists_closed_hyperplane_lp_infty_two_not_attained`.
- `NormedSpace.exists_closed_hyperplane_lp_infty_relativeProjectionConstant_not_attained`, `NormedSpace.exists_closed_hyperplane_lp_infty_isBanachPlusInjective_not_isBanachInjective`.

**Literature-linked results**

- *theorem, close match* — Proves that kernels of suitable combinations of point-evaluation and ultrafilter singular functionals in l-infinity have relative projection constant one without admitting any norm-one projection. (32 declarations; Isbell & Semadeni 1963; Blatter & Cheney 1974)

**Sources**: [Lacey 1974](https://doi.org/10.1007/978-3-642-65762-7), *The Isometric Theory of Classical Banach Spaces*; [Wojtaszczyk 1991](https://doi.org/10.1017/cbo9780511608735), *Banach Spaces for Analysts*; [Isbell & Semadeni 1963](https://doi.org/10.1090/s0002-9947-1963-0146649-7), *Projection constants and spaces of continuous functions*; [Blatter & Cheney 1974](https://doi.org/10.1007/bf02417105), *Minimal projections on hyperplanes in sequence spaces*


### Isometric Embedding of Strong Duals of Separable Normed Spaces into $\ell_\infty$

`PaperLib.Analysis.BanachLocalTheory.Injective.SeparableDualEmbedding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachLocalTheory/Injective/SeparableDualEmbedding.lean) · 3 public theorems · 1 definitions · 129 lines

This module constructs the canonical evaluation linear isometry from the continuous dual $V^*$ of a separable seminormed $\mathbb{K}$-vector space ($\mathbb{K} \in \{\mathbb{R}, \mathbb{C}\}$) into the bounded sequence space $\ell_\infty(\mathbb{N}, \mathbb{K})$ by evaluating functionals on a countable dense subset of the closed unit ball of $V$.

**Main declarations**

- `NormedSpace.strongDualToLpInfty`: given a sequence `v : ℕ → V` in the closed unit ball whose range is dense in `Metric.closedBall (0 : V) 1`, the linear isometric embedding `StrongDual 𝕜 V →ₗᵢ[𝕜] lp (fun _ : ℕ ↦ 𝕜) ∞` sending `φ ↦ (φ (v n))_{n ∈ ℕ}`, together with `NormedSpace.strongDualToLpInfty_def` and `NormedSpace.strongDualToLpInfty_apply`.
- `NormedSpace.nonempty_linearIsometry_strongDual_lp_infty`: for every separable seminormed $\mathbb{K}$-space $V$, there exists a linear isometric embedding `StrongDual 𝕜 V →ₗᵢ[𝕜] lp (fun _ : ℕ ↦ 𝕜) ∞`.

**Literature-linked results**

- *theorem, close match* — Proves that the countable dense evaluation map is a linear isometry from the strong dual of any separable normed space into sequence l-infinity. (3 declarations; Phillips 1940; Pełczyński 1960)

**Sources**: [Megginson 1998](https://doi.org/10.1007/978-1-4612-0603-3), *An Introduction to Banach Space Theory*; [Fabian, Habala, Hájek et al. 2001](https://doi.org/10.1007/978-1-4757-3480-5), *Functional Analysis and Infinite-Dimensional Geometry*; [Phillips 1940](https://doi.org/10.1090/s0002-9947-1940-0004094-3), *On Linear Transformations*; [Pełczyński 1960](https://doi.org/10.4064/sm-19-2-209-228), *Projections in certain Banach spaces*


