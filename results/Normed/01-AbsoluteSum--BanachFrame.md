# Normed — AbsoluteSum – BanachFrame

Area `PaperLib.Analysis.Normed` of DeepMind's PaperLib: 362 modules, 12,139 public theorems, 2,266 definitions. This file is part 1 of 6 (31 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AbsoluteSum/AbsoluteNorm` | 109 | Absolute norms on $\mathbb{R}^2$ |
| `AbsoluteSum/AbsoluteSum` | 86 | Absolute Sums of Normed Spaces, Duality, and Numerical Radius Extensions |
| `AbsoluteSum/Classification` | 65 | Payá's Classification of Absolute Norms on $\mathbb{R}^2$ |
| `AbsoluteSum/Conjectures` | 30 | Open Summand-Inheritance Conjectures for BPBp on Subsets and Numerical-Radius Density |
| `AbsoluteSum/Defs` | 116 | Bishop–Phelps–Bollobás Properties and Spatial Numerical Radius |
| `AbsoluteSum/Summands` | 55 | Absolute Summands of Normed Spaces and the Real $\ell_1$–$\ell_\infty$ Isometry |
| `AbsoluteSum/UnitBallGeometry` | 24 | Geometry of the Unit Ball: Norming States, Vertices, Smooth Points, and Extreme Points |
| `AbsoluteValue/Action` | 65 | Algebra Automorphism Actions on Absolute Values, Isometric Lifts, and Conjugate Orbits |
| `AbsoluteValue/Chevalley` | 21 | Chevalley's Extension Theorem and Algebraicity via Nonarchimedean Absolute Values |
| `AbsoluteValue/Equivalence` | 34 | Equivalence Invariants, Ostrowski's Canonical Classification on `ℚ`, and Weak Approximation |
| `AbsoluteValue/Extension` | 53 | Unique Extension of Absolute Values and Equivalence of Definite Seminorms |
| `AbsoluteValue/Nonarchimedean` | 46 | Concave Real Powers, Nonarchimedean Characterizations, and Valuation Subrings |
| `AffineCocycle` | 107 | Isometric Affine Actions, Linear-Isometric Cocycles, and Filter-Polymorphic Properness |
| `AffineTopology` | 72 | Operator-Norm Topology, Borel Structure, and Rigid-Motion Embeddings of Affine Isometries |
| `AmucBundleObstruction` | 10 | Quantitative Bundle-Graph Embedding Obstruction for AMUC Banach Spaces |
| `AnnulusInterpolation` | 32 | Radial Annulus Lipschitz Interpolation and Bounded-Set Frontiers |
| `AsymmetricNorm/Cone` | 36 | Normed Cones, Forward Cone Topologies, and Continuous Cone-Linear Maps |
| `AsymmetricNorm/DualCone` | 53 | Asymmetric Norm Dual Cones, Forward Topologies, and Hahn–Banach Norm Attainment |
| `AsymmetricNorm/FenchelConjugate` | 63 | Asymmetric Fenchel Conjugates, Preconjugates, and Right Cone Derivatives |
| `AsymptoticConvexity/Basic` | 32 | Moduli of Asymptotic Uniform and Midpoint Uniform Convexity |
| `AsymptoticConvexity/Daugavet` | 15 | The Daugavet Property, Shvydkoy's Diameter-$2$ Theorem, and the Schur Property |
| `AsymptoticConvexity/Fragmentability` | 19 | Point of Continuity Property, Weak Fragmentability, and Asymptotic Uniform Convexity |
| `AsymptoticConvexity/Sprawling` | 28 | Sprawling Uniform Convexity and Convergence in Measure on $L^p(\mu)$ |
| `BakerCampbellHausdorff` | 42 | Baker–Campbell–Hausdorff Series, Dynkin Bounds, and Cubic Asymptotics in Banach Algebras |
| `BallSimilarity` | 59 | Real-Affine Closed-Ball Similarity Rigidity |
| `BanachBasisCardinality` | 8 | Cardinality of Infinite-Dimensional Banach Spaces and Hamel Bases |
| `BanachFrame/ApproximationCounterexample` | 17 | Approximation Property Counterexamples and Non-Reconstruction for Series Expansions |
| `BanachFrame/Atomic` | 52 | Linear Atomic Decompositions, AK Equivalence with Banach Frames, and Direct Sums |
| `BanachFrame/Defs` | 98 | Banach Frames, Retro Banach Frames, and Canonical Sequence Spaces |
| `BanachFrame/Grunblum` | 46 | Grunblum's Basis Criterion and Coordinate BK/AK-Spaces of Schauder Bases |
| `BanachFrame/MinimalSpace` | 77 | Minimal Associated Sequence Space and Complemented Dilation of Schauder Frames |

### Absolute norms on $\mathbb{R}^2$

`PaperLib.Analysis.Normed.AbsoluteSum.AbsoluteNorm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Normed/AbsoluteSum/AbsoluteNorm.lean) · 109 public theorems · 14 definitions · 998 lines

This module introduces absolute norms on $\mathbb{R}^2$, the associated two-dimensional Banach space `WithAbsoluteNorm a`, the dual absolute norm `AbsoluteNorm.dual`, biduality, the isometric identification of `StrongDual ℝ (WithAbsoluteNorm a)` with `WithAbsoluteNorm a.dual`, and the concrete $\ell_p$ family ($1 \le p \le \infty$).

**Main declarations**

- `PaperLib.BishopPhelpsBollobas.AbsoluteNorm`: An absolute norm $|\cdot|_a$ on $\mathbb{R} \times \mathbb{R}$ normalized by $|(1, 0)|_a = |(0, 1)|_a = 1$ with $|(s, t)|_a = |(|s|, |t|)|_a$.
- `PaperLib.BishopPhelpsBollobas.AbsoluteNorm.mono`, `PaperLib.BishopPhelpsBollobas.AbsoluteNorm.apply_fst_zero_lt`, `PaperLib.BishopPhelpsBollobas.AbsoluteNorm.apply_lt_smul`, `PaperLib.BishopPhelpsBollobas.AbsoluteNorm.max_le`, `PaperLib.BishopPhelpsBollobas.AbsoluteNorm.le_add`: Coordinatewise/strict monotonicity and the bounds $\max(|s|, |t|) \le |(s, t)|_a \le |s| + |t|$.
- `PaperLib.BishopPhelpsBollobas.AbsoluteNorm.continuous`: Continuity (via 2-Lipschitzness) of any absolute norm on $\mathbb{R} \times \mathbb{R}$.
- `PaperLib.BishopPhelpsBollobas.WithAbsoluteNorm`: The Banach space $(\mathbb{R}^2, |\cdot|_a)$, endowed with `NormedAddCommGroup`, `NormedSpace ℝ`, `CompleteSpace`, and `FiniteDimensional ℝ`.
- `PaperLib.BishopPhelpsBollobas.AbsoluteNorm.dual`, `PaperLib.BishopPhelpsBollobas.AbsoluteNorm.dual_dual`, `PaperLib.BishopPhelpsBollobas.WithAbsoluteNorm.dualLinearIsometryEquiv`: The dual absolute norm $|\cdot|_{a^*}$, biduality $(a^*)^* = a$, and the canonical linear isometry equivalence $(\mathbb{R}^2, |\cdot|_{a^*}) \simeq_{\mathrm{li}} (\mathbb{R}^2, |\cdot|_a)^*$.
- `PaperLib.BishopPhelpsBollobas.AbsoluteNorm.l1`, `PaperLib.BishopPhelpsBollobas.AbsoluteNorm.l2`, `PaperLib.BishopPhelpsBollobas.AbsoluteNorm.linfty`, `PaperLib.BishopPhelpsBollobas.AbsoluteNorm.lp`: The $\ell_p$ family of absolute norms on $\mathbb{R}^2$, their dual identities, and distinctness witnesses.

**Literature-linked results**

- *theorem, close match* — Establishes monotonicity, Lipschitz continuity, duality, biduality, and l_1/l_2/l_infty comparisons for absolute norms on R^2. (109 declarations; Takahashi, Kato & Saito 2002)

**Sources**: [Albiac & Kalton 2016](https://doi.org/10.1007/978-3-319-31557-7), *Topics in Banach Space Theory*; [Takahashi, Kato & Saito 2002](https://doi.org/10.1155/s1025583402000115), *Strict convexity of absolute norms on and direct sums of banach spaces*


### Absolute Sums of Normed Spaces, Duality, and Numerical Radius Extensions

`PaperLib.Analysis.Normed.AbsoluteSum.AbsoluteSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Normed/AbsoluteSum/AbsoluteSum.lean) · 86 public theorems · 18 definitions · 977 lines

This module formalizes the absolute sum $W \oplus_a Z$ of two normed spaces $W$ and $Z$ with respect to an absolute norm $|\cdot|_a$ on $\mathbb{R}^2$, its Banach space structure and factorwise completeness characterization, canonical embeddings and projections, the canonical isometric duality isomorphism $(W \oplus_a Z)^* \cong W^* \oplus_{a^*} Z^*$, coordinate alignment for dual pairings on unit spheres, and norm and numerical radius preservation for zero-extensions $\widetilde{T}(w, z) = (Tw, 0)$.

**Main declarations**

- `PaperLib.BishopPhelpsBollobas.AbsoluteSum`: the direct sum $W \oplus_a Z$ equipped with the norm $\|(w, z)\|_a = |(\|w\|, \|z\|)|_a$, together with its `NormedAddCommGroup`, `NormedSpace`, `CompleteSpace` instance, and factor completeness characterizations (`completeSpace_left`, `completeSpace_right`, `completeSpace_iff`).
- `PaperLib.BishopPhelpsBollobas.AbsoluteSum.max_norm_le`, `PaperLib.BishopPhelpsBollobas.AbsoluteSum.norm_le_add`: the fundamental norm bounds $\max\{\|w\|, \|z\|\} \le \|(w, z)\|_a \le \|w\| + \|z\|$.
- `PaperLib.BishopPhelpsBollobas.AbsoluteSum.inlₗᵢ`, `PaperLib.BishopPhelpsBollobas.AbsoluteSum.inlL`, `PaperLib.BishopPhelpsBollobas.AbsoluteSum.inrₗᵢ`, `PaperLib.BishopPhelpsBollobas.AbsoluteSum.inrL`, `PaperLib.BishopPhelpsBollobas.AbsoluteSum.fstL`, `PaperLib.BishopPhelpsBollobas.AbsoluteSum.sndL`, `PaperLib.BishopPhelpsBollobas.AbsoluteSum.congrLinearIsometryEquiv`: canonical isometric embeddings, norm-one projections, and functorial linear isometric equivalences.
- `PaperLib.BishopPhelpsBollobas.AbsoluteSum.dualEquiv`: the canonical linear isometric equivalence $W^* \oplus_{a^*} Z^* \simeq_{\mathrm{li}} (W \oplus_a Z)^*$.
- `PaperLib.BishopPhelpsBollobas.AbsoluteSum.fst_apply_eq_mul_norm_of_mem_sphere`, `PaperLib.BishopPhelpsBollobas.AbsoluteSum.snd_apply_eq_mul_norm_of_mem_sphere`, `PaperLib.BishopPhelpsBollobas.AbsoluteSum.fst_apply_eq_mul_norm_of_dual_apply_eq`, `PaperLib.BishopPhelpsBollobas.AbsoluteSum.snd_apply_eq_mul_norm_of_dual_apply_eq`, `PaperLib.BishopPhelpsBollobas.AbsoluteSum.norm_mul_add_norm_mul_eq_one_of_mem_sphere`, `PaperLib.BishopPhelpsBollobas.AbsoluteSum.norm_fst_eq_one_of_mem_normingStates_mk_zero`, `PaperLib.BishopPhelpsBollobas.AbsoluteSum.fst_mem_normingStates_of_mem_normingStates_mk_zero`, `AbsoluteSum.dual_apply_one_norm_snd_eq_one_of_mem_normingStates_mk_zero`: coordinate alignment for dual pairings on unit spheres and norming states of $(w_0, 0)$.
- `PaperLib.BishopPhelpsBollobas.AbsoluteSum.extL`, `PaperLib.BishopPhelpsBollobas.AbsoluteSum.norm_extL`, `PaperLib.BishopPhelpsBollobas.AbsoluteSum.numericalRadius_extL`: zero-extension $\widetilde{T}(w, z) = (Tw, 0)$ preserving both the operator norm and the numerical radius.

**Literature-linked results**

- *theorem, close match* — Proves algebraic, completeness, compactness, dual-isometry, spatial-state, and numerical-radius extension theorems on absolute sums. (86 declarations; Mena-Jurado, Payá-Albert & Rodríguez-Palacios 1989)

**Sources**: Conway 1990, *A Course in Functional Analysis*; [Mena-Jurado, Payá-Albert & Rodríguez-Palacios 1989](https://doi.org/10.1093/qmath/40.1.43), *Absolute subspaces of Banach spaces*


### Payá's Classification of Absolute Norms on $\mathbb{R}^2$

`PaperLib.Analysis.Normed.AbsoluteSum.Classification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Normed/AbsoluteSum/Classification.lean) · 65 public theorems · 9 definitions · 807 lines

This module formalizes Payá's classification of absolute norms on $\mathbb{R}^2$ into type $1$, type $2$, and type $\infty$ according to the geometry of the unit ball at $(1, 0)$, establishes the mutual exclusivity and trichotomy of the three types, proves the characterizations and duality correspondences of types $1$, $2$, and $\infty$, records sharp geometric consequences for flat faces at $(1, 0)$, classifies the concrete $\ell_p$ family ($1 \le p \le \infty$), and develops polyhedral and quadratic ($C^{1,1}$) vertex-regularity refinements separated from general type $1$ norms by a concrete $C^{1,1/2}$ envelope norm.

**Main declarations**

- `PaperLib.BishopPhelpsBollobas.AbsoluteNorm.IsTypeOne`, `PaperLib.BishopPhelpsBollobas.AbsoluteNorm.IsTypeTwo`, `PaperLib.BishopPhelpsBollobas.AbsoluteNorm.IsTypeInfty`: Type $1$, type $2$, and type $\infty$ absolute norms on $\mathbb{R}^2$, with `@[simp]` unfolding lemmas `isTypeOne_iff`, `isTypeTwo_iff`, and `isTypeInfty_iff`.
- `PaperLib.BishopPhelpsBollobas.AbsoluteNorm.isTypeOne_or_isTypeTwo_or_isTypeInfty`, `PaperLib.BishopPhelpsBollobas.AbsoluteNorm.IsTypeOne.not_isTypeTwo`, `PaperLib.BishopPhelpsBollobas.AbsoluteNorm.IsTypeOne.not_isTypeInfty`, `PaperLib.BishopPhelpsBollobas.AbsoluteNorm.IsTypeTwo.not_isTypeInfty`: Trichotomy and mutual exclusivity of Payá's classification.
- `PaperLib.BishopPhelpsBollobas.AbsoluteNorm.isTypeOne_iff_exists_dual_eq_one`, `PaperLib.BishopPhelpsBollobas.AbsoluteNorm.dual_one_eq_one_iff_forall_add_mul_le`, `PaperLib.BishopPhelpsBollobas.AbsoluteNorm.isTypeOne_iff_exists_add_mul_le`: Algebraic and dual characterizations of type $1$ absolute norms.
- `PaperLib.BishopPhelpsBollobas.AbsoluteNorm.isTypeInfty_iff_exists_apply_one_eq_one`, `PaperLib.BishopPhelpsBollobas.AbsoluteNorm.apply_one_eq_one_of_le`, `PaperLib.BishopPhelpsBollobas.AbsoluteNorm.apply_one_eq_one_of_abs_le`: Flat-face characterization of type $\infty$ absolute norms.
- `PaperLib.BishopPhelpsBollobas.AbsoluteNorm.isTypeOne_iff_dual_isTypeInfty`, `PaperLib.BishopPhelpsBollobas.AbsoluteNorm.isTypeInfty_iff_dual_isTypeOne`, `PaperLib.BishopPhelpsBollobas.AbsoluteNorm.dual_isTypeTwo_iff`: Duality between types $1$, $\infty$, and $2$.
- `PaperLib.BishopPhelpsBollobas.AbsoluteNorm.le_one_of_apply_one_eq_one`, `PaperLib.BishopPhelpsBollobas.AbsoluteNorm.one_sub_inv_le_zero_of_apply_one_eq_one`, `PaperLib.BishopPhelpsBollobas.AbsoluteNorm.apply_one_one_eq_one_iff_eq_linfty`, `PaperLib.BishopPhelpsBollobas.AbsoluteNorm.dual_apply_one_one_eq_one_iff_eq_l1`, `PaperLib.BishopPhelpsBollobas.AbsoluteNorm.eq_one_of_apply_eq_one_of_lt_of_apply_one_eq_one`: Sharp geometric lemmas for unit vectors adjacent to a flat face at $(1, 0)$.
- `PaperLib.BishopPhelpsBollobas.AbsoluteNorm.isTypeOne_l1`, `PaperLib.BishopPhelpsBollobas.AbsoluteNorm.isTypeInfty_linfty`, `PaperLib.BishopPhelpsBollobas.AbsoluteNorm.isTypeTwo_l2`, `PaperLib.BishopPhelpsBollobas.AbsoluteNorm.isTypeTwo_lp`: Classification of the $\ell_p$ family ($1 \le p \le \infty$), together with negative witnesses `not_isTypeOne_l2`, `not_isTypeOne_linfty`, `not_isTypeTwo_l1`, `not_isTypeTwo_linfty`, `not_isTypeInfty_l1`, and `not_isTypeInfty_l2`.
- `PaperLib.BishopPhelpsBollobas.AbsoluteNorm.IsPolyhedralTypeOne`, `PaperLib.BishopPhelpsBollobas.AbsoluteNorm.HasQuadTypeOneBound`, `PaperLib.BishopPhelpsBollobas.AbsoluteNorm.HasQuadTypeInftyBound`: Polyhedral and quadratic ($C^{1,1}$) vertex-regularity refinements of type $1$ and type $\infty$ absolute norms, together with the non-$\ell_1$ polyhedral witness `hexNorm` ($\max(|s| + |t|/2, |s|/2 + |t|)$) and the $C^{1,1/2}$ witness `smoothTypeOneNorm` separating `IsTypeOne` from `HasQuadTypeOneBound`.

**Literature-linked results**

- *theorem, close match* — Proves trichotomy, duality, smoothness characterizations, l_p classifications, and polyhedral vs C^1,1 separation examples. (65 declarations; Takahashi, Kato & Saito 2002)

**Sources**: Conway 1990, *A Course in Functional Analysis*; [Mena-Jurado, Payá-Albert & Rodríguez-Palacios 1989](https://doi.org/10.1093/qmath/40.1.43), *Absolute subspaces of Banach spaces*; [Takahashi, Kato & Saito 2002](https://doi.org/10.1155/s1025583402000115), *Strict convexity of absolute norms on and direct sums of banach spaces*


### Open Summand-Inheritance Conjectures for BPBp on Subsets and Numerical-Radius Density

`PaperLib.Analysis.Normed.AbsoluteSum.Conjectures` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Normed/AbsoluteSum/Conjectures.lean) · 30 public theorems · 7 definitions · 546 lines

Flags: states conjecture(s)

This module formulates as canonical `Prop` predicates the two open summand-inheritance questions arising from Yun Sung Choi, Sheldon Dantas, Mingu Jung, and Miguel Martín, *The Bishop-Phelps-Bollobás property and absolute sums*, *Mediterr. J. Math.* **16** (2019), Paper No. 73, and Corrigendum, *Mediterr. J. Math.* **17** (2020), Paper No. 191:

1. **Global-norm BPBp on bounded closed convex subsets** (`BPBpOnSetSummandConjectureFor`, `BPBpOnSetSummandConjecture`): whether range-summand inheritance of `HasBPBpOn 𝕜 X Y D` (in the global operator norm on `X →L[𝕜] Y`) holds for arbitrary absolute summands `Y₁` of `Y` and arbitrary bounded, closed, convex subsets `D ⊆ Metric.closedBall 0 1` beyond the unconditionally established cases (seminorm distance `HasBPBpOnD`, type-$\infty$ summands, polyhedral type-$1$ summands, sets with nonempty interior or finite-dimensional span, and subsingleton summands).
2. **Numerical-radius density along general type-$1$ and type-$\infty$ summands** (`NRADensitySummandConjectureFor`, `NRADensitySummandConjecture`, `CompactNRADensitySummandConjectureFor`, `CompactNRADensitySummandConjecture`): whether density of $\mathrm{NRA}(X)$ in $\mathcal{L}(X)$ (resp. $\mathcal{K}(X) \subseteq \overline{\mathrm{NRA}(X) \cap \mathcal{K}(X)}$) passes to every nontrivial type-$1$ or type-$\infty$ absolute summand $W$ of $X$ beyond quadratic-vertex ($C^{1,1}$) type-$1$ and type-$\infty$ norms (such as smooth $C^{1,\alpha}$ type-$1$ norms with $\alpha < 1$).

**Main declarations**

- `PaperLib.BishopPhelpsBollobas.BPBpOnSetSummandConjectureFor`, `PaperLib.BishopPhelpsBollobas.BPBpOnSetSummandConjecture`, `PaperLib.BishopPhelpsBollobas.bpbpOnSetSummandConjectureFor_def`, `PaperLib.BishopPhelpsBollobas.bpbpOnSetSummandConjectureFor_iff`, `PaperLib.BishopPhelpsBollobas.bpbpOnSetSummandConjecture_def`, `PaperLib.BishopPhelpsBollobas.bpbpOnSetSummandConjecture_iff`.
- `PaperLib.BishopPhelpsBollobas.NRADensitySummandConjectureFor`, `PaperLib.BishopPhelpsBollobas.NRADensitySummandConjecture`, `PaperLib.BishopPhelpsBollobas.CompactNRADensitySummandConjectureFor`, `PaperLib.BishopPhelpsBollobas.CompactNRADensitySummandConjecture`, and their `_def`/`_iff` unfoldings.
- `PaperLib.BishopPhelpsBollobas.bpbpOnSetSummandConjectureFor_self`, `PaperLib.BishopPhelpsBollobas.bpbpOnSetSummandConjectureFor_of_subsingleton`, `PaperLib.BishopPhelpsBollobas.nraDensitySummandConjectureFor_self`, `PaperLib.BishopPhelpsBollobas.compactNRADensitySummandConjectureFor_self`: unconditional reflexive and subsingleton base cases.
- `PaperLib.BishopPhelpsBollobas.BPBpOnSetSummandConjectureFor.congr`, `PaperLib.BishopPhelpsBollobas.NRADensitySummandConjectureFor.congr`, `PaperLib.BishopPhelpsBollobas.CompactNRADensitySummandConjectureFor.congr`: invariance under linear isometric equivalences (transporting `D` to `eX '' D`).
- `PaperLib.BishopPhelpsBollobas.AbsoluteSum.subsingletonLeftChangeNorm`, `PaperLib.BishopPhelpsBollobas.AbsoluteSum.isCompactOperator_subsingleton_left_field`, `PaperLib.BishopPhelpsBollobas.AbsoluteSum.isNumericalRadiusAttaining_subsingleton_left_field`, `PaperLib.BishopPhelpsBollobas.AbsoluteSum.dense_nra_subsingleton_left_field`, `PaperLib.BishopPhelpsBollobas.AbsoluteSum.compact_subset_closure_nra_subsingleton_left_field`, `PaperLib.BishopPhelpsBollobas.exists_subsingleton_summand_dense_nra_not_dense_of_absoluteNorm`, `PaperLib.BishopPhelpsBollobas.exists_subsingleton_summand_dense_nra_not_dense`: sharpness counterexamples showing `[Nontrivial W]` is indispensable for numerical-radius density inheritance for every absolute norm `a`.

**Literature-linked results**

- *conjecture, close match* — States the parameterized summand-inheritance conjecture for the global-norm Bishop-Phelps-Bollobas property on bounded closed convex subsets. (1 declaration; Acosta, Aron, García & Maestre 2008)
- *conjecture, close match* — States the universal summand-inheritance conjecture for the Bishop-Phelps-Bollobas property on bounded closed convex subsets. (1 declaration; Acosta, Aron, García & Maestre 2008)
- *conjecture, close match* — States the parameterized summand-inheritance conjecture for density of numerical-radius-attaining bounded linear operators. (1 declaration; Kim, Lee & Martín 2014)
- *conjecture, close match* — States the universal summand-inheritance conjecture for density of numerical-radius-attaining operators on absolute summands. (1 declaration; Acosta 1993)
- *conjecture, close match* — States the parameterized summand-inheritance conjecture for density of numerical-radius-attaining compact operators. (1 declaration; Kim, Lee & Martín 2014)
- *conjecture, close match* — States the universal summand-inheritance conjecture for density of numerical-radius-attaining compact operators. (1 declaration; de Barra, Giles & Sims 1972)
- *theorem, close match* — Unfolds the summand-inheritance conjecture predicates and verifies self-summand, subsingleton, congruence, and NRA sharpness witnesses. (30 declarations; Acosta, Aron, García & Maestre 2008)

**Sources**: [Albiac & Kalton 2016](https://doi.org/10.1007/978-3-319-31557-7), *Topics in Banach Space Theory*; [Acosta, Aron, García & Maestre 2008](https://doi.org/10.1016/j.jfa.2008.02.014), *The Bishop–Phelps–Bollobás theorem for operators*; [Kim, Lee & Martín 2014](https://doi.org/10.1155/2014/479208), *On the Bishop-Phelps-Bollobás Property for Numerical Radius*; [Acosta 1993](https://doi.org/10.1007/bf02764831), *Every real Banach space can be renormed to satisfy the denseness of numerical radius attaining operators*; [de Barra, Giles & Sims 1972](https://doi.org/10.1112/jlms/s2-5.4.704), *On the Numerical Range of Compact Operators on Hilbert Spaces*; [Mena-Jurado, Payá-Albert & Rodríguez-Palacios 1989](https://doi.org/10.1093/qmath/40.1.43), *Absolute subspaces of Banach spaces*


### Bishop–Phelps–Bollobás Properties and Spatial Numerical Radius

`PaperLib.Analysis.Normed.AbsoluteSum.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Normed/AbsoluteSum/Defs.lean) · 116 public theorems · 31 definitions · 1,148 lines

Flags: 2 formalization caveats

Norm-attaining operators $\mathrm{NA}(X, Y)$, compact operators $\mathcal{K}(X, Y)$, isometric conjugation, Bishop–Phelps–Bollobás property variants (general, compact, pointwise, and restricted to subsets $D \subseteq B_X$), spatial states $\Pi(X)$, spatial numerical radius $v(T)$, numerical-radius-attaining operators $\mathrm{NRA}(X)$, and $\mathrm{BPBp}$-$\nu$ / weak $\mathrm{BPBp}$-$\nu$ variants.

**Main declarations**

- `conjCLM`, `conjLinearIsometryEquiv`, `IsNormAttaining`, `normAttainingSet`, `compactOperators`.
- `HasBPBp*`, `HasCompactBPBp*`, `HasPointwiseBPBp*`, `supNormOn`, `HasBPBpOn*`, `HasBPBpOnD*`, `HasBPBp.dense_normAttainingSet`, `HasCompactBPBp.compact_subset_closure_na_inter`, `forall_pos_exists_of_Ioo`.
- `spatialStates`, `numericalRadius`, `numericalRadiusSeminorm`, `IsNumericalRadiusAttaining`, `numericalRadiusAttainingSet`, `mapSpatialState`, `Has*BPBpNu*`, `HasWeakBPBpNu.dense_numericalRadiusAttainingSet`, `HasCompactWeakBPBpNu.compact_subset_closure_nra_inter`.
- Positive/negative witnesses: `*_field*`, `not_hasPointwiseBPBp_prod_real`, `l1DiagOp`.

**Literature-linked results**

- *theorem, close match* — Proves foundational equivalences, congruences, scalar-field base cases, and density corollaries for operator BPBp variants. (60 declarations; Acosta, Aron, García & Maestre 2008)
- *theorem, close match* — Establishes seminorm properties, invariance under conjugation, density, and l_1 diagonal counterexamples for spatial numerical radius. (56 declarations; Choi & Kim 1996)

**Sources**: Conway 1990, *A Course in Functional Analysis*; [Acosta, Aron, García & Maestre 2008](https://doi.org/10.1016/j.jfa.2008.02.014), *The Bishop–Phelps–Bollobás theorem for operators*; [de Barra, Giles & Sims 1972](https://doi.org/10.1112/jlms/s2-5.4.704), *On the Numerical Range of Compact Operators on Hilbert Spaces*; [Choi & Kim 1996](https://doi.org/10.1112/jlms/54.1.135), *Norm or Numerical Radius Attaining Multilinear Mappings and Polynomials*


### Absolute Summands of Normed Spaces and the Real $\ell_1$–$\ell_\infty$ Isometry

`PaperLib.Analysis.Normed.AbsoluteSum.Summands` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Normed/AbsoluteSum/Summands.lean) · 55 public theorems · 8 definitions · 507 lines

This module formalizes absolute summands of normed spaces—including general absolute summands, type $1$, type $2$, and type $\infty$ absolute summands, and $L$- and $M$-summands—together with their unfolding characterizations, transport under linear isometric equivalences, completeness transfer from ambient Banach spaces, canonical constructors, implication bridges, nontrivial positive and negative witnesses, and the canonical linear isometric equivalence $\mathbb{R} \oplus_1 \mathbb{R} \simeq_{\mathrm{li}} \mathbb{R} \oplus_\infty \mathbb{R}$.

**Main declarations**

- `PaperLib.BishopPhelpsBollobas.IsAbsoluteSummandWith`, `PaperLib.BishopPhelpsBollobas.IsAbsoluteSummand`, `PaperLib.BishopPhelpsBollobas.IsTypeOneAbsoluteSummand`, `PaperLib.BishopPhelpsBollobas.IsTypeTwoAbsoluteSummand`, `PaperLib.BishopPhelpsBollobas.IsTypeInftyAbsoluteSummand`, `PaperLib.BishopPhelpsBollobas.IsLSummand`, `PaperLib.BishopPhelpsBollobas.IsMSummand`: predicates expressing that a normed space $W$ is an absolute summand (of a specified norm, Payá type, or $L$/$M$-type) of a normed space $X$, together with unfolding lemmas, `.congr` / `_congr_iff` invariance under linear isometric equivalences, `.completeSpace_right` completeness transfer, and `.nonempty_linearIsometry` linear isometric embeddings.
- `PaperLib.BishopPhelpsBollobas.isAbsoluteSummandWith_absoluteSum`, `PaperLib.BishopPhelpsBollobas.isAbsoluteSummandWith_self`, `PaperLib.BishopPhelpsBollobas.isLSummand_self`, `PaperLib.BishopPhelpsBollobas.isMSummand_self`, `PaperLib.BishopPhelpsBollobas.isTypeOneAbsoluteSummand_self`, `PaperLib.BishopPhelpsBollobas.isTypeTwoAbsoluteSummand_self`, `PaperLib.BishopPhelpsBollobas.isTypeInftyAbsoluteSummand_self`, `PaperLib.BishopPhelpsBollobas.isAbsoluteSummand_self`, `PaperLib.BishopPhelpsBollobas.IsLSummand.isTypeOneAbsoluteSummand`, `PaperLib.BishopPhelpsBollobas.IsMSummand.isTypeInftyAbsoluteSummand`, `PaperLib.BishopPhelpsBollobas.IsTypeOneAbsoluteSummand.isAbsoluteSummand`, `PaperLib.BishopPhelpsBollobas.IsTypeTwoAbsoluteSummand.isAbsoluteSummand`, `PaperLib.BishopPhelpsBollobas.IsTypeInftyAbsoluteSummand.isAbsoluteSummand`: canonical constructors and implication bridges.
- `PaperLib.BishopPhelpsBollobas.isLSummand_l1_real`, `PaperLib.BishopPhelpsBollobas.isMSummand_linfty_real`, `PaperLib.BishopPhelpsBollobas.isTypeTwoAbsoluteSummand_l2_real`, `PaperLib.BishopPhelpsBollobas.not_isAbsoluteSummandWith_real_l1`, `PaperLib.BishopPhelpsBollobas.not_isAbsoluteSummand_real_l1`, `PaperLib.BishopPhelpsBollobas.not_isTypeOneAbsoluteSummand_real_l1`, `PaperLib.BishopPhelpsBollobas.not_isTypeTwoAbsoluteSummand_real_l1`, `PaperLib.BishopPhelpsBollobas.not_isTypeInftyAbsoluteSummand_real_l1`, `PaperLib.BishopPhelpsBollobas.not_isLSummand_real_l1`, `PaperLib.BishopPhelpsBollobas.not_isMSummand_real_l1`: nontrivial positive and negative witnesses on $\mathbb{R}$ and two-dimensional real absolute sums.
- `PaperLib.BishopPhelpsBollobas.AbsoluteSum.l1EquivLinftyReal`: the canonical linear isometric equivalence $\mathbb{R} \oplus_1 \mathbb{R} \simeq_{\mathrm{li}} \mathbb{R} \oplus_\infty \mathbb{R}$.

**Literature-linked results**

- *theorem, close match* — Proves congruence invariance, completeness transfer, L/M implications, self-summands, and non-summand examples. (53 declarations; Mena-Jurado, Payá-Albert & Rodríguez-Palacios 1989)

**Sources**: [Albiac & Kalton 2016](https://doi.org/10.1007/978-3-319-31557-7), *Topics in Banach Space Theory*; [Mena-Jurado, Payá-Albert & Rodríguez-Palacios 1989](https://doi.org/10.1093/qmath/40.1.43), *Absolute subspaces of Banach spaces*


### Geometry of the Unit Ball: Norming States, Vertices, Smooth Points, and Extreme Points

`PaperLib.Analysis.Normed.AbsoluteSum.UnitBallGeometry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Normed/AbsoluteSum/UnitBallGeometry.lean) · 24 public theorems · 4 definitions · 393 lines

Reusable unit-ball geometry on normed spaces over `RCLike` scalar fields: norming states $D(X, x) = \{x^* \in S_{X^*} : x^*(x) = \|x\|\}$, vertices, smooth points, extreme points of the closed unit ball, linear isometric invariance, and boundary sharpness at $x = 0$ and on subsingleton spaces.

**Main declarations**

- `PaperLib.BishopPhelpsBollobas.normingStates`: the set $D(X, x) = \{x^* \in S_{X^*} : x^*(x) = \|x\|\}$ of norming states (support functionals) of $x \in X$, with `@[simp]` characterization `mem_normingStates_iff`, convexity `convex_normingStates`, and Hahn–Banach nonemptiness `normingStates_nonempty_of_norm_ne_zero` and `normingStates_nonempty`.
- `PaperLib.BishopPhelpsBollobas.normingStates_zero_eq_sphere`, `PaperLib.BishopPhelpsBollobas.not_convex_normingStates_zero`, `PaperLib.BishopPhelpsBollobas.normingStates_empty_of_subsingleton`: sharpness counterexamples showing that $D(X, x)$ fails to be convex at $x = 0$ in any nontrivial normed space and is empty in any subsingleton space.
- `PaperLib.BishopPhelpsBollobas.IsVertex`, `PaperLib.BishopPhelpsBollobas.IsSmoothPoint`, `PaperLib.BishopPhelpsBollobas.IsExtremeUnitBall`: vertices, smooth points, and extreme points of the closed unit ball $B_X$, with unfolding/characterization lemmas (`isVertex_iff`, `isVertex_iff_eq_of_forall_normingStates`, `isSmoothPoint_iff`, `isSmoothPoint_iff_subsingleton`, `isExtremeUnitBall_iff`) and the implication `IsVertex.isExtremeUnitBall`.
- `PaperLib.BishopPhelpsBollobas.comp_mem_normingStates_iff`, `PaperLib.BishopPhelpsBollobas.isVertex_map_iff`, `PaperLib.BishopPhelpsBollobas.isSmoothPoint_map_iff`, `PaperLib.BishopPhelpsBollobas.isExtremeUnitBall_map_iff`: invariance under linear isometric equivalences.
- `PaperLib.BishopPhelpsBollobas.isVertex_one_real`, `PaperLib.BishopPhelpsBollobas.isSmoothPoint_one_real`, `PaperLib.BishopPhelpsBollobas.isExtremeUnitBall_one_real`, `PaperLib.BishopPhelpsBollobas.not_isExtremeUnitBall_one_zero_prod`, `PaperLib.BishopPhelpsBollobas.not_isVertex_one_zero_prod`, `PaperLib.BishopPhelpsBollobas.isVertex_one_one_prod`, `PaperLib.BishopPhelpsBollobas.not_isSmoothPoint_one_one_prod`: nontrivial positive and negative witnesses on $\mathbb{R}$ and on $\mathbb{R} \times \mathbb{R}$ with the supremum norm.

**Literature-linked results**

- *theorem, close match* — Proves convexity of norming states, Hahn-Banach nonemptiness, vertex-extremality implications, isometry transfer, and finite-dimensional witnesses. (24 declarations; Rockafellar 1970)

**Sources**: Rudin 1991, *Functional Analysis*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*


### Algebra Automorphism Actions on Absolute Values, Isometric Lifts, and Conjugate Orbits

`PaperLib.Analysis.Normed.AbsoluteValue.Action` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Normed/AbsoluteValue/Action.lean) · 65 public theorems · 8 definitions · 731 lines

Building on `TauCeti.Analysis.AbsoluteValue.Action`, which defines the left action `(σ • w) x = w (σ.symm x)` of `F ≃ₐ[R] F` on `AbsoluteValue F S` together with `AbsoluteValue.under_smul` and `AbsoluteValue.liesOver_smul_iff`, this module develops the normed-algebra lifts, completion isometries, structural orbit invariants, conjugacy equivalence relation, stabilizer characterizations, and concrete stabilizer and separation witnesses for automorphism actions on absolute values:

1. **Normed-algebra and completion lifts**: `PaperLib.WithAbs.algEquivSmul` lifts each `σ : F ≃ₐ[R] F` to an `R`-algebra isomorphism `WithAbs w ≃ₐ[R] WithAbs (σ • w)` that is norm-preserving and isometric when `F` is a ring and `S = ℝ` (`PaperLib.WithAbs.norm_algEquivSmul`, `PaperLib.WithAbs.isometry_algEquivSmul`). Over a field `F`, uniform functoriality induces an isometric ring isomorphism `PaperLib.AbsoluteValue.Completion.ringEquivSmul` and bundled isometry equivalence `PaperLib.AbsoluteValue.Completion.isometryEquivSmul` between `w.Completion` and `(σ • w).Completion`.
2. **Base invariance, orbit invariants, and conjugacy**: `PaperLib.AbsoluteValue.IsConjugate` packages the orbit relation `∃ σ : F ≃ₐ[R] F, σ • v = w` as an equivalence relation (`PaperLib.AbsoluteValue.equivalence_isConjugate`). Automorphism actions fix values on `algebraMap R F` without faithfulness assumptions (`PaperLib.AbsoluteValue.smul_apply_algebraMap`), preserve `AbsoluteValue.IsNontrivial`, `AbsoluteValue.trivial`, `IsNonarchimedean`, `AbsoluteValue.IsEquiv`, and `AbsoluteValue.nonarchRpow`, characterize stabilizers pointwise (`PaperLib.AbsoluteValue.smul_eq_self_iff`, `PaperLib.AbsoluteValue.mem_stabilizer_iff`), and have finite orbits when `F ≃ₐ[R] F` is finite (`PaperLib.AbsoluteValue.finite_orbit`).
3. **Stabilizer and Galois separation witnesses**: Complex conjugation `Complex.conjAe` is a non-identity `ℝ`-automorphism fixing `NormedField.toAbsoluteValue ℂ` (`PaperLib.Complex.conjAe_ne_one`, `PaperLib.AbsoluteValue.smul_conjAe_toAbsoluteValue`), whereas on the quadratic field `QuadraticAlgebra ℚ 2 0` the Galois involution `QuadraticAlgebra.starAlgEquiv` swaps two archimedean nontrivial absolute values lying over `Rat.AbsoluteValue.real` that are neither equal nor equivalent (`PaperLib.QuadraticAlgebra.ratSqrtTwoPosAbs`, `PaperLib.QuadraticAlgebra.ratSqrtTwoNegAbs`, `PaperLib.AbsoluteValue.exists_field_aut_smul_ne_and_not_isEquiv`).

**Main declarations**

- `PaperLib.WithAbs.algEquivSmul`, `PaperLib.WithAbs.norm_algEquivSmul`, `PaperLib.WithAbs.isometry_algEquivSmul`: equivariant `R`-algebra isomorphism `WithAbs w ≃ₐ[R] WithAbs (σ • w)` and its norm/isometry laws.
- `PaperLib.AbsoluteValue.Completion.ringEquivSmul`, `PaperLib.AbsoluteValue.Completion.isometryEquivSmul`, `PaperLib.AbsoluteValue.Completion.isometry_ringEquivSmul`: isometric ring and metric equivalences between `w.Completion` and `(σ • w).Completion`.
- `PaperLib.AbsoluteValue.IsConjugate`, `PaperLib.AbsoluteValue.equivalence_isConjugate`, `PaperLib.AbsoluteValue.isConjugate_iff_mem_orbit`: `R`-conjugacy of absolute values and its equivalence and orbit characterizations.
- `PaperLib.AbsoluteValue.smul_apply_algebraMap`, `PaperLib.AbsoluteValue.isNontrivial_smul_iff`, `PaperLib.AbsoluteValue.smul_trivial`, `PaperLib.AbsoluteValue.isNonarchimedean_smul_iff`, `PaperLib.AbsoluteValue.isEquiv_smul_smul_iff`, `PaperLib.AbsoluteValue.isEquiv_smul_left_iff`, `PaperLib.AbsoluteValue.smul_nonarchRpow`, `PaperLib.AbsoluteValue.smul_eq_self_iff`, `PaperLib.AbsoluteValue.mem_stabilizer_iff`, `PaperLib.AbsoluteValue.finite_orbit`: structural invariance, stabilizer, and finiteness laws.
- `PaperLib.Complex.conjAe_ne_one`, `PaperLib.AbsoluteValue.smul_conjAe_toAbsoluteValue`, `PaperLib.AbsoluteValue.conjAe_ne_one_and_smul_toAbsoluteValue`: complex conjugation stabilizer witness.
- `PaperLib.QuadraticAlgebra.ratSqrtTwoPosAbs`, `PaperLib.QuadraticAlgebra.ratSqrtTwoNegAbs`, `PaperLib.AbsoluteValue.exists_field_aut_smul_ne_and_not_isEquiv`, `PaperLib.AbsoluteValue.not_isConjugate_real_padic`: Galois permutation of inequivalent archimedean places on `QuadraticAlgebra ℚ 2 0` and non-conjugacy witness on `ℚ`.

**Literature-linked results**

- *theorem, close match* — Proves orbit-conjugacy equivalences, lying-over invariance, finiteness of orbits, and distinct non-conjugate quadratic witnesses. (65 declarations; Cassels 1986)

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic number theory*; Cassels 1986, *Local Fields*


### Chevalley's Extension Theorem and Algebraicity via Nonarchimedean Absolute Values

`PaperLib.Analysis.Normed.AbsoluteValue.Chevalley` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Normed/AbsoluteValue/Chevalley.lean) · 21 public theorems · 8 definitions · 858 lines

This module establishes the real-valued nonarchimedean Chevalley extension theorem and the resulting absolute-value criterion for algebraicity in field extensions:

1. **Positive-characteristic nonarchimedean rigidity**: Every real-valued absolute value on a commutative semiring of positive characteristic `p > 0` is nonarchimedean (`PaperLib.AbsoluteValue.isNonarchimedean_of_charP`).
2. **Real-additive valuation dictionary**: Explicit inverse correspondence between nonarchimedean real-valued absolute values `AbsoluteValue K ℝ` on a field `K` and additive valuations `AddValuation K (WithTop ℝ)` via `v x = exp (-(w x).untop)`, preserving `LiesOver`.
3. **Gauss absolute value on multivariate polynomials and rational functions**: For any nonarchimedean real-valued absolute value `v` on a commutative ring `R` and any variable type `ι`, `PaperLib.MvPolynomial.gaussAbs v hv ι` is a nonarchimedean absolute value extending `v` along `MvPolynomial.C`; over any field `K`, `PaperLib.RatFunc.expDegreeAbs K` is the exponential-degree nonarchimedean absolute value `exp (intDegree x)` restricting trivially to `K` with `expDegreeAbs K RatFunc.X = exp 1 > 1`.
4. **Chevalley extension & algebraicity criterion**: Every nonarchimedean real-valued absolute value `v` on a field `K` extends to a nonarchimedean real-valued absolute value `w` on any field extension `L / K` (`PaperLib.AbsoluteValue.exists_liesOver_of_isNonarchimedean`). Consequently, an element `α : L` is algebraic over `K` if and only if `w α ≤ 1` for every nonarchimedean absolute value `w : AbsoluteValue L ℝ` restricting trivially to `K` (`PaperLib.isAlgebraic_iff_forall_isNonarchimedean_apply_le_one`).

**Main declarations**

- `PaperLib.AbsoluteValue.isNonarchimedean_of_charP`
- `PaperLib.AbsoluteValue.toAddValuation`, `PaperLib.AddValuation.toAbsoluteValue`, `PaperLib.AbsoluteValue.exists_liesOver_of_isAlgebraic_of_isNonarchimedean`
- `PaperLib.MvPolynomial.gaussAbs`, `PaperLib.RatFunc.expDegreeAbs`
- `PaperLib.AbsoluteValue.exists_liesOver_of_isNonarchimedean`, `PaperLib.isAlgebraic_iff_forall_isNonarchimedean_apply_le_one`, `PaperLib.isAlgebraic_iff_forall_isNonarchimedean_liesOver_trivial_apply_le_one`, and PaperLib.AbsoluteValue.exists_isNonarchimedean_apply_algebraMap_eq_one_and_gt_one_of_transcendental
- `PaperLib.Rat.AbsoluteValue.exists_extension_rat_sqrt_two_padic_two`, `PaperLib.RatFunc.not_isAlgebraic_X_via_expDegreeAbs`, `PaperLib.Rat.AbsoluteValue.isAlgebraic_sqrt_two_via_absoluteValue`: concrete non-vacuity and sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Establishes Chevalley extension for real-valued nonarchimedean absolute values and the resulting algebraicity characterization. (21 declarations; Bourbaki 1989)

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; Bourbaki 1989, *Commutative algebra. Chapters 1–7*


### Equivalence Invariants, Ostrowski's Canonical Classification on `ℚ`, and Weak Approximation

`PaperLib.Analysis.Normed.AbsoluteValue.Equivalence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Normed/AbsoluteValue/Equivalence.lean) · 34 public theorems · 2 definitions · 575 lines

This module develops structural invariants of equivalence of absolute values, refines Ostrowski's theorem on `ℚ` into unique canonical standard representatives and exact real-power parameterizations in both the nonarchimedean and archimedean regimes, and derives unconditional, nonzero, and simultaneous small-and-large weak approximation consequences over arbitrary fields.

**Main declarations**

- `PaperLib.AbsoluteValue.IsEquiv.under`, `PaperLib.AbsoluteValue.IsEquiv.of_liesOver`: restriction invariance of equivalence of absolute values along faithful algebra structure maps.
- `PaperLib.AbsoluteValue.IsEquiv.isNonarchimedean_iff`: equivalence invariance of `IsNonarchimedean` on arbitrary commutative semirings.
- `PaperLib.AbsoluteValue.IsEquiv.unitBallSubring_eq`, `PaperLib.AbsoluteValue.IsEquiv.image_val_openUnitBallIdeal_eq`, `PaperLib.AbsoluteValue.IsEquiv.openUnitBallIdeal_heq`, `PaperLib.AbsoluteValue.IsEquiv.toValuationSubring_eq`: invariance of closed unit-ball subrings, open unit-ball ideals, and valuation subrings under equivalence of nonarchimedean absolute values.
- `PaperLib.AbsoluteValue.rpow_eq_rpow_iff`, `PaperLib.AbsoluteValue.IsEquiv.existsUnique_rpow_eq`, `PaperLib.AbsoluteValue.IsEquiv.exponent`, `PaperLib.AbsoluteValue.IsEquiv.exponent_pos`, `PaperLib.AbsoluteValue.IsEquiv.rpow_exponent_apply`, `PaperLib.AbsoluteValue.IsEquiv.exponent_unique`: uniqueness and extraction of the positive real scaling exponent between equivalent nontrivial absolute values on a field.
- `PaperLib.Rat.AbsoluteValue.isStandard_iff`, `PaperLib.Rat.AbsoluteValue.not_isStandard_trivial`, `PaperLib.Rat.AbsoluteValue.padic_isEquiv_padic_iff`, `PaperLib.Rat.AbsoluteValue.padic_eq_padic_iff`, `PaperLib.Rat.AbsoluteValue.IsStandard.isNonarchimedean_iff`, `PaperLib.Rat.AbsoluteValue.IsStandard.not_isNonarchimedean_iff`, `PaperLib.Rat.AbsoluteValue.exists_isStandard_and_not_isStandard`: separation and archimedean vs. nonarchimedean classification of standard absolute values on `ℚ`.
- `PaperLib.Rat.AbsoluteValue.existsUnique_isStandard_isEquiv`, `PaperLib.Rat.AbsoluteValue.standardRepr`, `PaperLib.Rat.AbsoluteValue.isStandard_standardRepr`, `PaperLib.Rat.AbsoluteValue.isEquiv_standardRepr`, `PaperLib.Rat.AbsoluteValue.standardRepr_eq_of_isStandard_isEquiv`: unique canonical standard Ostrowski representative of any nontrivial real-valued absolute value on `ℚ`.
- `PaperLib.Rat.AbsoluteValue.existsUnique_prime_rpow_padic`, `PaperLib.Rat.AbsoluteValue.existsUnique_prime_nonarchRpow_padic`, `PaperLib.Rat.AbsoluteValue.existsUnique_rpow_real`, `PaperLib.Rat.AbsoluteValue.existsUnique_real_rpow_eq`: exact power parameterizations of all nontrivial nonarchimedean and archimedean absolute values on `ℚ`.
- `PaperLib.AbsoluteValue.isNontrivial_and_eq_and_exists_forall_apply_sub_lt_of_isStandard`, `PaperLib.AbsoluteValue.exists_forall_apply_sub_lt_of_isStandard`, `PaperLib.AbsoluteValue.exists_ne_zero_forall_apply_sub_lt`, `PaperLib.AbsoluteValue.exists_forall_lt_and_forall_gt`, `PaperLib.Rat.AbsoluteValue.exists_sub_lt_real_padic_two_padic_three`: unconditional weak approximation for places agreeing on `ℕ` with standard absolute values on `ℚ`, nonzero simultaneous approximation, simultaneous small-and-large separation, and a concrete three-place rational witness.

**Literature-linked results**

- *theorem, close match* — Proves exact real-power equivalence invariants, weak approximation, and Ostrowski canonical classification of absolute values on Q. (34 declarations; Neukirch 1999)

**Sources**: Cassels 1986, *Local Fields*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic number theory*


### Unique Extension of Absolute Values and Equivalence of Definite Seminorms

`PaperLib.Analysis.Normed.AbsoluteValue.Extension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Normed/AbsoluteValue/Extension.lean) · 53 public theorems · 8 definitions · 855 lines

This module formalizes the equivalence and completeness of positive-definite seminorms on finite-dimensional vector spaces and the unique extension of real-valued absolute values to finite and algebraic field extensions of any complete nontrivially normed field `K` (unifying both the archimedean and nonarchimedean regimes):

1. **Definite seminorms**: `PaperLib.Seminorm.IsPosDef` characterizes positive-definite seminorms (`p x = 0 → x = 0`). Over a complete nontrivially normed field `K` on a finite-dimensional vector space `V`, any seminorm is dominated by any definite seminorm (`PaperLib.Seminorm.exists_le_mul_of_finiteDimensional`), any two definite seminorms are equivalent (`PaperLib.Seminorm.equiv_of_finiteDimensional`), and every definite seminorm is complete (`PaperLib.Seminorm.IsPosDef.complete_of_finiteDimensional`). Combining equivalence with the power-root trick (`PaperLib.AbsoluteValue.le_of_le_const_mul`) proves uniqueness of extended absolute values on arbitrary finite-dimensional `K`-algebras and algebraic field extensions uniformly across the archimedean and nonarchimedean cases.
2. **Unique extension to algebraic and finite extensions**: For any algebraic extension `L/K` over a complete nontrivially normed field `K`, `PaperLib.NormedField.algebraicExtensionAbsoluteValue` is the unique real absolute value extending `‖·‖` on `K`, given explicitly by `α ↦ ‖(minpoly K α).coeff 0‖ ^ ((minpoly K α).natDegree : ℝ)⁻¹`. On any finite extension `E/K`, `PaperLib.NormedField.finiteExtensionAbsoluteValue K E` agrees with it and satisfies `α ↦ ‖Algebra.norm K α‖ ^ ((Module.finrank K E : ℝ)⁻¹)`, makes `WithAbs` complete, preserves `IsNonarchimedean`, respects towers and `K`-algebra homomorphisms, and is fixed by `E ≃ₐ[K] E` / `L ≃ₐ[K] L`. Existence uses Mathlib's `spectralNorm` in the nonarchimedean case and `NormedField.ostrowski_archimedean` with `Real.nonempty_algEquiv_or` and `PaperLib.AbsoluteValue.rpow` in the archimedean case.
3. **Witnesses**: Archimedean evaluation on `ℂ/ℝ`, nonarchimedean evaluations on `ℚ_[2]/ℚ_[2]` and `AlgebraicClosure ℚ_[2]/ℚ_[2]`, and a sharpness witness on `QuadraticAlgebra ℚ 2 0` over the incomplete field `ℚ` showing that completeness of `K` cannot be dropped.

**Main declarations**

- `PaperLib.Seminorm.IsPosDef`, `PaperLib.Seminorm.isPosDef_def`, `PaperLib.Seminorm.isPosDef_iff`, `PaperLib.Seminorm.IsPosDef.eq_zero_of_map_eq_zero`, `PaperLib.Seminorm.IsPosDef.map_eq_zero_iff`, `PaperLib.Seminorm.IsPosDef.map_ne_zero_iff`, `PaperLib.Seminorm.IsPosDef.pos_of_ne_zero`, `PaperLib.Seminorm.IsPosDef.map_pos_iff`, `PaperLib.Seminorm.not_isPosDef_zero`, `PaperLib.Seminorm.isPosDef_normSeminorm`: positive-definite seminorms and non-vacuity witnesses.
- `PaperLib.Seminorm.exists_le_mul_of_finiteDimensional`, `PaperLib.Seminorm.equiv_of_finiteDimensional`, `PaperLib.Seminorm.IsPosDef.complete_of_finiteDimensional`: equivalence and completeness in finite dimension.
- `PaperLib.AbsoluteValue.toSeminorm`, `PaperLib.AbsoluteValue.toSeminorm_def`, `PaperLib.AbsoluteValue.toSeminorm_apply`, `PaperLib.AbsoluteValue.isPosDef_toSeminorm`, `PaperLib.AbsoluteValue.le_of_le_const_mul`, `PaperLib.AbsoluteValue.eq_of_extends_finiteDimensional`, `PaperLib.AbsoluteValue.eq_of_extends_algebraic`: seminorm realization and unconditional uniqueness of extended absolute values.
- `PaperLib.NormedField.norm_algebraNorm_rpow_inv_finrank_eq_norm_minpoly`: pure-algebra identity linking field norms and minimal-polynomial constant terms.
- `PaperLib.NormedField.algebraicExtensionAbsoluteValue`, `PaperLib.NormedField.finiteExtensionAbsoluteValue`, their `_def`, `_apply`, `_apply_one_div`, `_minpoly`, `_algebraMap`, `_eq_of_extends`, `existsUnique_*`, `liesOver_*`, `isNonarchimedean_*_iff`, `_eq_finite`, `_tower`, `_map_algHom`, `_map_algEquiv`, `smul_*`, and `PaperLib.NormedField.completeSpace_withAbs_finiteExtensionAbsoluteValue`: unique extensions.
- `PaperLib.NormedField.finiteExtensionAbsoluteValue_self`, `PaperLib.NormedField.finiteExtensionAbsoluteValue_real_complex`, `PaperLib.NormedField.finiteExtensionAbsoluteValue_padic_two`, `PaperLib.NormedField.isNonarchimedean_algebraicExtensionAbsoluteValue_padic_two`, `PaperLib.NormedField.exists_two_absoluteValue_extensions_rat_quadratic`, `PaperLib.NormedField.not_existsUnique_absoluteValue_extension_rat_quadratic`: witnesses and sharpness.

**Literature-linked results**

- *theorem, close match* — Proves finite-dimensional seminorm equivalence, completeness, and unique extension of absolute values over complete fields. (53 declarations; Neukirch 1999)

**Sources**: Rudin 1991, *Functional Analysis*; Cassels 1986, *Local Fields*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic number theory*


### Concave Real Powers, Nonarchimedean Characterizations, and Valuation Subrings

`PaperLib.Analysis.Normed.AbsoluteValue.Nonarchimedean` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Normed/AbsoluteValue/Nonarchimedean.lean) · 46 public theorems · 7 definitions · 779 lines

This module develops the general theory of concave real powers of real-valued absolute values, characterizations of nonarchimedean absolute values on commutative semirings without nontriviality restrictions, and the correspondence between nonarchimedean absolute values, `ℝ≥0`-valued valuations, and integrally closed local valuation subrings.

**Main declarations**

- `PaperLib.AbsoluteValue.rpow`: concave power `x ↦ v x ^ t` (`0 < t ≤ 1`) of a real-valued absolute value on any semiring, with evaluation, composition, equivalence, nontriviality, nonarchimedean, restriction/`LiesOver`, and algebra automorphism action APIs (`PaperLib.AbsoluteValue.rpow_def`, `PaperLib.AbsoluteValue.rpow_apply`, `PaperLib.AbsoluteValue.rpow_one`, `PaperLib.AbsoluteValue.rpow_rpow`, `PaperLib.AbsoluteValue.rpow_eq_nonarchRpow`, `PaperLib.AbsoluteValue.isEquiv_rpow`, `PaperLib.AbsoluteValue.isNontrivial_rpow_iff`, `PaperLib.AbsoluteValue.isNontrivial_nonarchRpow_iff`, `PaperLib.AbsoluteValue.isNonarchimedean_rpow_iff`, `PaperLib.AbsoluteValue.under_rpow`, `PaperLib.AbsoluteValue.liesOver_rpow`, `PaperLib.AbsoluteValue.smul_rpow`).
- `PaperLib.AbsoluteValue.exists_absoluteValue_rpow_iff_le_one`, `PaperLib.Rat.AbsoluteValue.exists_absoluteValue_real_rpow_iff_le_one`: archimedean power dichotomy showing that when `v (1 + 1) = 2` and `0 < t`, `x ↦ v x ^ t` is an absolute value if and only if `t ≤ 1`.
- `PaperLib.AbsoluteValue.isNonarchimedean_of_forall_natCast_le_one_commSemiring`, `PaperLib.AbsoluteValue.isNonarchimedean_iff_forall_natCast_le_one_commSemiring`, `PaperLib.AbsoluteValue.isNonarchimedean_iff_exists_forall_natCast_le`, `PaperLib.AbsoluteValue.isNonarchimedean_iff_bddAbove_natCast`, `PaperLib.AbsoluteValue.apply_natCast_le_natLog_two_add_one`, `PaperLib.AbsoluteValue.isNonarchimedean_of_apply_two_le_one`, `PaperLib.AbsoluteValue.isNonarchimedean_iff_apply_two_le_one`, `PaperLib.AbsoluteValue.isNonarchimedean_tfae`: Artin's four-way characterization of nonarchimedean absolute values on arbitrary commutative semirings via boundedness on `ℕ` or `v 2 ≤ 1`.
- `PaperLib.NNReal.coeMonoidWithZeroHom`, `PaperLib.AbsoluteValue.toNNRealValuation`, `PaperLib.AbsoluteValue.toAbsoluteValue_toNNRealValuation`, `PaperLib.Valuation.toNNRealValuation_toAbsoluteValue`, `PaperLib.AbsoluteValue.nonarchimedeanEquivNNRealValuation`: canonical monoid-with-zero coercion `ℝ≥0 →*₀ ℝ` and realization of a nonarchimedean real absolute value on a nontrivial ring as a zero-reflecting `Valuation R ℝ≥0`, inverse to `TauCeti`'s `Valuation.toAbsoluteValue`.
- `PaperLib.IsNonarchimedean.unitBallSubring`, `PaperLib.IsNonarchimedean.openUnitBallIdeal`, `PaperLib.IsNonarchimedean.isUnit_unitBallSubring_iff`, `PaperLib.IsNonarchimedean.toValuationSubring`, `PaperLib.IsNonarchimedean.isLocalRing_unitBallSubring`, `PaperLib.IsNonarchimedean.openUnitBallIdeal_eq_maximalIdeal`, `PaperLib.IsNonarchimedean.isMaximal_openUnitBallIdeal`, `PaperLib.IsNonarchimedean.isIntegrallyClosed_unitBallSubring`: closed unit-ball subring, open unit-ball maximal ideal, unit sphere characterization, and local integrally closed valuation subring structure over a field.
- `PaperLib.Rat.AbsoluteValue.not_isNonarchimedean_real`, `PaperLib.Rat.AbsoluteValue.isNonarchimedean_padic`, `PaperLib.Rat.AbsoluteValue.exists_isNonarchimedean_and_not_isNonarchimedean`, `PaperLib.Rat.AbsoluteValue.two_mem_openUnitBallIdeal_padic_two_and_inv_notMem`: concrete separation and valuation-subring witnesses on `ℚ`.

**Literature-linked results**

- *theorem, close match* — Proves characterization of nonarchimedean absolute values via bounded integer images, power scaling, and valuation-subring correspondence. (46 declarations; Neukirch 1999)

**Sources**: Bourbaki 1989, *Commutative algebra. Chapters 1–7*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic number theory*


### Isometric Affine Actions, Linear-Isometric Cocycles, and Filter-Polymorphic Properness

`PaperLib.Analysis.Normed.AffineCocycle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Normed/AffineCocycle.lean) · 107 public theorems · 16 definitions · 890 lines

Isometric affine actions `α : G →* (E ≃ᵃⁱ[𝕜] E)` of a monoid or group `G` on a seminormed `𝕜`-vector space `E`, built on `E ≃ᵃⁱ[𝕜] E` and `AffineIsometryEquiv.semidirectProductMulEquiv`. Every action decomposes into its linear isometric representation `linearPart α : G →* (E ≃ₗᵢ[𝕜] E)` and translation $1$-cocycle `cocycle α : G → E` (`g ↦ α g 0`), giving the bijection `affineIsometryActionEquiv` (whose cocycle equation coincides definitionally over `𝕜 = ℝ` with `Group.IsLinearIsometricCocycle`). Coboundaries (`IsCoboundary`) characterize global fixed points (`exists_fixedPoint_iff_isCoboundary`) and are uniformly bounded. Filter-polymorphic properness `IsProperAffineActionOn α l` (specializing to `IsProperAffineAction` at `Filter.cofinite`, to `Filter.cocompact G` on topological groups, and to `Filter.comap (dist (1 : G)) Filter.atTop` on metric groups) satisfies basepoint independence, eventual disjointness of bounded translates, fixed-point obstructions, and permanence under pullbacks, bounded perturbations, conjugation, nonzero cocycle scaling, and $\ell^p$-direct products.

**Main declarations**

- `AffineIsometryEquiv.linearPartHom`, `AffineIsometryEquiv.constVAddHom`, `AffineIsometryEquiv.linearPart`, `AffineIsometryEquiv.cocycle`, `AffineIsometryEquiv.apply_eq`, `AffineIsometryEquiv.cocycle_mul`, `AffineIsometryEquiv.cocycle_one`, `AffineIsometryEquiv.cocycle_inv`, `AffineIsometryEquiv.cocycle_inv_mul`, `AffineIsometryEquiv.norm_cocycle_inv`, `AffineIsometryEquiv.norm_cocycle_mul_le`, `AffineIsometryEquiv.ofLinearCocycle`, `AffineIsometryEquiv.affineIsometryActionEquiv`
- `AffineIsometryEquiv.IsCoboundary`, `AffineIsometryEquiv.isCoboundary_iff_exists_apply_sub`, `AffineIsometryEquiv.IsCoboundary.isBounded_range`, `AffineIsometryEquiv.fixedPoint_iff_cocycle_eq`, `AffineIsometryEquiv.exists_fixedPoint_iff_isCoboundary`
- `AffineIsometryEquiv.IsProperAffineActionOn`, `AffineIsometryEquiv.IsProperAffineAction`, `AffineIsometryEquiv.isProperAffineActionOn_tfae`, `AffineIsometryEquiv.isProperAffineActionOn_iff_forall_basepoint`, `AffineIsometryEquiv.isProperAffineActionOn_iff_forall_disjoint_isBounded`, `AffineIsometryEquiv.isProperAffineActionOn_cofinite_iff`, `AffineIsometryEquiv.isProperAffineActionOn_cocompact_iff`, `AffineIsometryEquiv.IsProperAffineActionOn.isCompact_sublevel`, `AffineIsometryEquiv.IsProperAffineActionOn.isCompact_closure_sublevel`, `AffineIsometryEquiv.isProperAffineActionOn_comap_dist_iff`
- `AffineIsometryEquiv.IsProperAffineActionOn.comp_hom`, `AffineIsometryEquiv.IsProperAffineAction.comp_injective`, `AffineIsometryEquiv.isProperAffineActionOn_iff_of_bounded_cocycle_sub`, `AffineIsometryEquiv.conjAction`, `AffineIsometryEquiv.isProperAffineActionOn_conj_iff`, `AffineIsometryEquiv.not_exists_fixedPoint_of_isProperAffineActionOn`, `AffineIsometryEquiv.finite_subgroup_of_fixedPoint_of_isProperAffineAction`, `AffineIsometryEquiv.scaleCocycle`, `AffineIsometryEquiv.isProperAffineActionOn_scaleCocycle_iff`, `AffineIsometryEquiv.prodLp`, `AffineIsometryEquiv.prodLpAction`, `AffineIsometryEquiv.prodGroupLpAction`, `AffineIsometryEquiv.IsProperAffineAction.prodGroupLp`, `AffineIsometryEquiv.IsProperAffineActionOn.prodGroupLp_cocompact`
- `AffineIsometryEquiv.intTranslationAction`, `AffineIsometryEquiv.intReflectionAction`, `AffineIsometryEquiv.isProperAffineAction_intTranslationAction`, `AffineIsometryEquiv.not_exists_fixedPoint_intTranslationAction`, `AffineIsometryEquiv.not_isProperAffineAction_one_int`, `AffineIsometryEquiv.exists_fixedPoint_intReflectionAction`, `AffineIsometryEquiv.isCoboundary_intReflectionAction`, `AffineIsometryEquiv.not_isProperAffineAction_intReflectionAction`

**Sources**: [Benyamini & Lindenstrauss 1999](https://doi.org/10.1090/coll/048), *Geometric Nonlinear Functional Analysis*; [Megginson 1998](https://doi.org/10.1007/978-1-4612-0603-3), *An Introduction to Banach Space Theory*; [Conway 1985](https://doi.org/10.1007/978-1-4757-3828-5), *A Course in Functional Analysis*; [Bader, Furman, Gelander & Monod 2007](https://doi.org/10.1007/s11511-007-0013-0), *Property (T) and rigidity for actions on Banach spaces*; [Glicksberg 1962](https://doi.org/10.4153/cjm-1962-017-3), *Uniform Boundedness for Groups*; [Väisälä 2003](https://doi.org/10.1080/00029890.2003.11920004), *A Proof of the Mazur-Ulam Theorem*; [Rassias & Šemrl 1993](https://doi.org/10.1090/s0002-9939-1993-1111437-6), *On the Mazur-Ulam theorem and the Aleksandrov problem for unit distance preserving mappings*


### Operator-Norm Topology, Borel Structure, and Rigid-Motion Embeddings of Affine Isometries

`PaperLib.Analysis.Normed.AffineTopology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Normed/AffineTopology.lean) · 72 public theorems · 12 definitions · 897 lines

This module completes the scoped operator-norm topological and Borel structure on linear and affine isometry equivalences (`LinearIsometryEquiv`, `AffineIsometryEquiv`) over normed fields and connects it to the topological semidirect product decomposition `E ≃ᵃⁱ[𝕜] E ≃ₜ* Multiplicative E ⋊ O(E)` and to Euclidean special orthogonal and rigid-motion embeddings.

**Main declarations**

- `LinearIsometryEquiv.secondCountableTopology_operatorNorm`, `LinearIsometryEquiv.isClosed_range_toContinuousLinearMap`, `LinearIsometryEquiv.isCompact_range_toContinuousLinearMap`, `LinearIsometryEquiv.compactSpace_operatorNorm`, `LinearIsometryEquiv.borelMeasurableSpace`, `LinearIsometryEquiv.borelSpace_operatorNorm`, `LinearIsometryEquiv.measurableMul₂_operatorNorm`, `LinearIsometryEquiv.measurableInv_operatorNorm`, `LinearIsometryEquiv.measurableSingletonClass_operatorNorm`, `LinearIsometryEquiv.measurable_eval`, `LinearIsometryEquiv.continuousAction_multiplicativeAutHom`: point-set, compactness, Borel, and semidirect-action completions for `E ≃ₗᵢ[𝕜] F`.
- `AffineIsometryEquiv.toProd`, `AffineIsometryEquiv.ofProd`, `AffineIsometryEquiv.toProdEquiv`, `AffineIsometryEquiv.operatorNormTopology`, `AffineIsometryEquiv.isEmbedding_toPair`, `AffineIsometryEquiv.toProdHomeomorph`, `AffineIsometryEquiv.continuous_operatorNorm_iff`, `AffineIsometryEquiv.continuousEval_operatorNorm`, `AffineIsometryEquiv.t2Space_operatorNorm`, `AffineIsometryEquiv.secondCountableTopology_operatorNorm`, `AffineIsometryEquiv.locallyCompactSpace_operatorNorm`, `AffineIsometryEquiv.semidirectProductContinuousMulEquiv`, `AffineIsometryEquiv.isTopologicalGroup_operatorNorm`, `AffineIsometryEquiv.isClosedEmbedding_constVAdd`, `AffineIsometryEquiv.isClosedEmbedding_toAffineIsometryEquiv`, `AffineIsometryEquiv.borelMeasurableSpace`, `AffineIsometryEquiv.borelSpace_operatorNorm`, `AffineIsometryEquiv.measurableMul₂_operatorNorm`, `AffineIsometryEquiv.measurableInv_operatorNorm`, `AffineIsometryEquiv.measurableSingletonClass_operatorNorm`, `AffineIsometryEquiv.toProdMeasurableEquiv`: operator-norm topology, topological-group semidirect splitting, and Borel measurable structure on `E ≃ᵃⁱ[𝕜] F`.
- `Matrix.SpecialOrthogonalGroup.continuous_toLinearIsometryEquiv`, `Matrix.SpecialOrthogonalGroup.isClosedEmbedding_toLinearIsometryEquiv`, `Matrix.SpecialOrthogonalGroup.toAffineIsometryEquiv`, `Matrix.SpecialOrthogonalGroup.continuous_toAffineIsometryEquiv`, `Matrix.SpecialOrthogonalGroup.isClosedEmbedding_toAffineIsometryEquiv`, `Matrix.SpecialOrthogonalGroup.specialEuclideanAction`, `Matrix.SpecialOrthogonalGroup.specialEuclideanHom`, `Matrix.SpecialOrthogonalGroup.isClosedEmbedding_specialEuclideanHom`: continuous, measurable, and closed embeddings of $SO(d)$ and $SE(d)$ into Euclidean affine isometries.
- `AffineIsometryEquiv.noncompactSpace_operatorNorm`, `AffineIsometryEquiv.exists_mul_ne_comm_euclidean_fin_three`, `Matrix.SpecialOrthogonalGroup.not_surjective_toAffineIsometryEquiv`: non-compactness, non-commutativity, and proper-subgroup witnesses.

**Sources**: [Benyamini & Lindenstrauss 1999](https://doi.org/10.1090/coll/048), *Geometric Nonlinear Functional Analysis*; [Conway 1985](https://doi.org/10.1007/978-1-4757-3828-5), *A Course in Functional Analysis*; [Megginson 1998](https://doi.org/10.1007/978-1-4612-0603-3), *An Introduction to Banach Space Theory*; [Bader, Furman, Gelander & Monod 2007](https://doi.org/10.1007/s11511-007-0013-0), *Property (T) and rigidity for actions on Banach spaces*; [Glicksberg 1962](https://doi.org/10.4153/cjm-1962-017-3), *Uniform Boundedness for Groups*; [Väisälä 2003](https://doi.org/10.1080/00029890.2003.11920004), *A Proof of the Mazur-Ulam Theorem*


### Quantitative Bundle-Graph Embedding Obstruction for AMUC Banach Spaces

`PaperLib.Analysis.Normed.AmucBundleObstruction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Normed/AmucBundleObstruction.lean) · 10 public theorems · 6 definitions · 1,311 lines

This module establishes the quantitative bi-Lipschitz embedding obstruction for countably branching bundle graphs into real normed spaces satisfying asymptotic midpoint uniform convexity (`AsymptoticConvexity.IsAMUC`), following Baudier--Gartland--Schlumprecht (2020) and Swift (2018), under standard Lean axioms:

1. **Separated approximate midpoints obstruction in `IsAMUC` spaces** (`AsymptoticConvexity.IsAMUC.exists_midpoint_separation_bound`): in any real `AMUC` normed space, for every `ε > 0` there exists `δ > 0` such that no unit vector admits an infinite `ε`-separated sequence `(seq k)` satisfying `max ‖x + seq k‖ ‖x - seq k‖ ≤ 1 + δ` for all `k : ℕ`, together with an asymmetric midpoint contraction lemma for `θ ∈ [1/3, 1/2]`.
2. **Pole embedding, edge-copy maps, and iterated stretch contraction** (`SimpleGraph.BundleGraph.replaceLeftVert`, `SimpleGraph.BundleGraph.dist_replaceLeftVert`, `SimpleGraph.BundleGraph.IsEdgeCopyMap`, `SimpleGraph.BundleGraph.IsEdgeCopyMap.isometry`, `SimpleGraph.BundleGraph.iterated_add_one_add`, and `SimpleGraph.BundleGraph.not_forall_biLipschitzDistortion_iterated_of_isAMUC`): replacing edges of `G` by `H` scales `G`-distances by `H.height`, contracts the maximal edge-copy pole stretch by a strict factor `contractionFactor G δ < 1` whenever `G` is non-trivial, and forces unbounded bi-Lipschitz distortion for `(G.iterated n)` as `n → ∞`.

**Public declarations** (extracted from source; the module docstring lists none)

`IsAMUC.exists_midpoint_separation_bound`, `replaceLeftVert`, `replaceLeftVert_bot`, `replaceLeftVert_top`, `dist_replaceLeftVert`, `IsEdgeCopyMap`, `isEdgeCopyMap_edge_iff`, `isEdgeCopyMap_series_iff`, `isEdgeCopyMap_parallel_iff`, `IsEdgeCopyMap.isometry`, `iterated_add_one_add`, `not_forall_biLipschitzDistortion_iterated_of_isAMUC`

**Sources**: [Benyamini & Lindenstrauss 1999](https://doi.org/10.1090/coll/048), *Geometric Nonlinear Functional Analysis*; [Fabian, Habala, Hájek et al. 2010](https://doi.org/10.1007/978-1-4419-7515-7), *Banach Space Theory*; [Lindenstrauss & Tzafriri 1979](https://doi.org/10.1007/978-3-662-35347-9), *Classical Banach Spaces II*; [Bourgain 1986](https://doi.org/10.1007/bf02766125), *The metrical interpretation of superreflexivity in banach spaces*; [James 1972](https://doi.org/10.4153/cjm-1972-089-7), *Super-Reflexive Banach Spaces*; [Finet 1986](https://doi.org/10.1007/bf02772671), *Uniform convexity properties of norms on a super-reflexive Banach space*; [James 1964](https://doi.org/10.2307/1970663), *Uniformly Non-Square Banach Spaces*


### Radial Annulus Lipschitz Interpolation and Bounded-Set Frontiers

`PaperLib.Analysis.Normed.AnnulusInterpolation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Normed/AnnulusInterpolation.lean) · 32 public theorems · 3 definitions · 526 lines

Flags: 1 formalization caveat

This module constructs an explicit radial interpolation `annulusInterp a b f₁ f₂` between two maps `f₁, f₂ : X → Z` across an annulus `a < ‖x‖ < b` (`0 < a < b`) in real seminormed spaces, establishes quantitative Lipschitz and uniform deviation bounds, provides canonical specializations interpolating between `0` and `id`, and records boundary nonemptiness for bounded nonempty subsets of nontrivial real normed spaces.

**Main declarations**

- `annulusInterp`: explicit radial interpolation between two maps across `a < ‖x‖ < b`, with API `annulusInterp_def`, `annulusInterp_of_norm_le`, `annulusInterp_of_le_norm`, `annulusInterp_of_mem_annulus`, `annulusInterp_of_le_norm_le`, `annulusInterp_zero`, and `continuous_annulusInterp`.
- `lipschitzWith_annulusInterp`, `lipschitzWith_annulusInterp_of_add_le_one`: quantitative global Lipschitz bounds on real seminormed spaces.
- `norm_annulusInterp_sub_le`, `norm_annulusInterp_le`: uniform deviation bounds when `f₁ = 0` or `f₂ = 0`.
- `exists_annulusInterp`: bundled existence theorem matching all five properties of radial annulus Lipschitz interpolation.
- `annulusZeroToId`, `annulusIdToZero`: canonical specializations interpolating between `0` and `id`, with evaluation, continuity, Lipschitz, and uniform deviation APIs.
- `Bornology.IsBounded.nonempty_frontier`: every nonempty bounded subset of a nontrivial real normed space has nonempty frontier, via `TauCeti.exists_mem_frontier_dist_le`.
- `frontier_univ_fin_zero_eq_empty`, `annulusZeroToId_one_two_witness`, `annulusIdToZero_one_two_witness`: sharpness and evaluation witnesses on `Fin 0 → ℝ` and `ℝ`.

**Sources**: [Benyamini & Lindenstrauss 1999](https://doi.org/10.1090/coll/048), *Geometric Nonlinear Functional Analysis*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Simon 2011](https://doi.org/10.1017/cbo9780511910135), *Convexity*; [Reich 1979](https://doi.org/10.1016/0022-247x(79)90024-6), *Weak convergence theorems for nonexpansive mappings in Banach spaces*; [Opial 1967](https://doi.org/10.1090/s0002-9904-1967-11761-0), *Weak convergence of the sequence of successive approximations for nonexpansive mappings*; [Väisälä 2003](https://doi.org/10.1080/00029890.2003.11920004), *A Proof of the Mazur-Ulam Theorem*


### Normed Cones, Forward Cone Topologies, and Continuous Cone-Linear Maps

`PaperLib.Analysis.Normed.AsymmetricNorm.Cone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Normed/AsymmetricNorm/Cone.lean) · 36 public theorems · 14 definitions · 613 lines

This module develops normed cones over the nonnegative reals $\mathbb{R}_{\ge 0}$, their intrinsic forward radial-ball topologies, and continuous cone-linear operators:

1. **Normed cones (`PaperLib.Metric.NormedCone`)**: positively homogeneous, subadditive, point-separating norm functionals $p : X \to \mathbb{R}$ on $\mathbb{R}_{\ge 0}$-modules, together with subcone restrictions (`PaperLib.Metric.NormedCone.restrictSubmodule`) and the induced cone norm on a $T_1$ asymmetric norm (`PaperLib.Metric.AsymmetricNorm.toNormedCone`).
2. **Forward cone topology (`PaperLib.Metric.NormedCone.toTopologicalSpace`)**: the topology generated by forward shifted unit balls $B_p^+(x, r) = \{x + r \cdot u : p(u) < 1\}$ ($r > 0$), proved to satisfy all topological space axioms, to be first-countable (`PaperLib.Metric.NormedCone.firstCountableTopology`), and to characterize sequence convergence both via shifted balls (`PaperLib.Metric.NormedCone.tendsto_nhds_iff`) and via differences on additive groups (`PaperLib.Metric.NormedCone.tendsto_nhds_iff_sub`).
3. **Cone-linear and continuous cone-linear maps (`PaperLib.Metric.IsConeLinear`, `PaperLib.Metric.ContinuousConeLinear`)**: equivalence between topological continuity of an $\mathbb{R}_{\ge 0}$-linear map $T : X \to_{\mathbb{R}_{\ge 0}} Y$ and uniform cone-norm boundedness $\exists C \ge 0,\ \forall x,\ q(T x) \le C \, p(x)$ (`PaperLib.Metric.continuous_coneLinearMap_iff_bounded`).
4. **Concrete benchmarks**: canonical normed cones on $\mathbb{R}_{\ge 0}$ (`PaperLib.Metric.nnrealNormedCone`) and $\iota \to \mathbb{R}_{\ge 0}$ (`PaperLib.Metric.l1NormedConePi`, `PaperLib.Metric.supNormedConePi`), together with open half-open intervals (`PaperLib.Metric.isOpen_Ico_nnrealNormedCone`) and the non-openness of $[0, 1]$ (`PaperLib.Metric.not_isOpen_Iic_one_nnrealNormedCone`) showing that the cone topology on $\mathbb{R}_{\ge 0}$ is the asymmetric lower-limit topology rather than the Euclidean subspace topology.

**Main definitions**

- `PaperLib.Metric.NormedCone`, `PaperLib.Metric.NormedCone.restrictSubmodule`, `PaperLib.Metric.AsymmetricNorm.toNormedCone`.
- `PaperLib.Metric.NormedCone.coneBall`, `PaperLib.Metric.NormedCone.toTopologicalSpace`.
- `PaperLib.Metric.IsConeLinear`, `PaperLib.Metric.IsConeLinear.toLinearMap`, `PaperLib.Metric.ContinuousConeLinear`, `PaperLib.Metric.ContinuousConeLinear.ofBounded`, `PaperLib.Metric.ContinuousConeLinear.id`, `PaperLib.Metric.ContinuousConeLinear.comp`.
- `PaperLib.Metric.nnrealNormedCone`, `PaperLib.Metric.l1NormedConePi`, `PaperLib.Metric.supNormedConePi`.

**Main results**

- `PaperLib.Metric.NormedCone.isOpen_coneBall`, `PaperLib.Metric.NormedCone.mem_nhds_iff`, `PaperLib.Metric.NormedCone.firstCountableTopology`, `PaperLib.Metric.NormedCone.tendsto_nhds_iff`, `PaperLib.Metric.NormedCone.tendsto_nhds_iff_sub`.
- `PaperLib.Metric.continuous_coneLinearMap_iff_bounded`, `PaperLib.Metric.ContinuousConeLinear.bounded`.
- `PaperLib.Metric.isOpen_Ico_nnrealNormedCone`, `PaperLib.Metric.not_isOpen_Iic_one_nnrealNormedCone`.

**Literature-linked results**

- *theorem, close match* — Establishes topological-space axioms, first-countability, sequential convergence characterizations, equivalence of continuity and norm boundedness for cone-linear maps, and asymmetry witnesses on R>=0. (36 declarations; Romaguera & Sanchis 2005; Romaguera & Sanchis 2000; García-Raffi, Romaguera & Sánchez-Pérez 2002)

**Sources**: [Cobzaș 2013](https://doi.org/10.1007/978-3-0348-0478-3), *Functional Analysis in Asymmetric Normed Spaces*; [Romaguera & Sanchis 2005](https://doi.org/10.1007/s10474-005-0208-9), *Properties of the normed cone of semi-Lipschitz functions*; [Romaguera & Sanchis 2000](https://doi.org/10.1006/jath.1999.3439), *Semi-Lipschitz Functions and Best Approximation in Quasi-Metric Spaces*; [García-Raffi, Romaguera & Sánchez-Pérez 2002](https://doi.org/10.1023/a:1020823326919), *The bicompletion of an asymmetric normed linear space*


### Asymmetric Norm Dual Cones, Forward Topologies, and Hahn–Banach Norm Attainment

`PaperLib.Analysis.Normed.AsymmetricNorm.DualCone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Normed/AsymmetricNorm/DualCone.lean) · 53 public theorems · 9 definitions · 1,107 lines

This module develops the dual cone theory, asymmetric forward topologies, Hahn–Banach norm attainment, and weak convergence for asymmetric norms on real vector spaces:

1. **Conjugate asymmetric norm (`PaperLib.Metric.AsymmetricNorm.conj`)**: the reversed functional $p^*(v) = p(-v)$, involution $p^{**} = p$, and invariance of the symmetrized norm $\|v\|_{p^*}^s = \|v\|_p^s$.
2. **Forward asymmetric-norm topology (`PaperLib.Metric.AsymmetricNorm.toTopologicalSpace`)**: the topology generated by forward open balls $B_p^+(x, r) = \{y \in E : p(y - x) < r\}$ ($r > 0$), proved to be first-countable (`PaperLib.Metric.AsymmetricNorm.firstCountableTopology`), coarser than the symmetrized norm topology (`PaperLib.Metric.AsymmetricNorm.continuous_toSymmNorm`), and to characterize sequential convergence via $p(u_n - x) \to 0$ (`PaperLib.Metric.AsymmetricNorm.tendsto_nhds_iff`).
3. **Dual cone and dual cone norm (`PaperLib.Metric.AsymmetricNorm.DualCone`, `PaperLib.Metric.AsymmetricNorm.dualConeNorm`)**: the $\mathbb{R}_{\ge 0}$-module of linear functionals $\varphi : E \to_{\mathbb{R}} \mathbb{R}$ admitting an upper bound $\varphi(x) \le C \, p(x)$, identified with $\tau_p$-upper semicontinuous linear functionals (`PaperLib.Metric.AsymmetricNorm.mem_dualCone_iff_upperSemicontinuous`), equipped with the canonical normed cone functional $\|\varphi\|_p^* = \sup\{\varphi(x) : p(x) < 1\}$, its canonical $\mathbb{R}_{\ge 0}$-linear embedding into the symmetrized strong dual (`PaperLib.Metric.AsymmetricNorm.DualCone.toStrongDual`), and the isometric negation isomorphism $\mathrm{DualCone}(p) \simeq_{\mathbb{R}_{\ge 0}} \mathrm{DualCone}(p^*)$ (`PaperLib.Metric.AsymmetricNorm.DualCone.negEquiv`).
4. **Hahn–Banach norm attainment (`PaperLib.Metric.AsymmetricNorm.exists_dualCone_norm_eq_one_apply_eq`)**: every point $x \in E$ with $p(x) > 0$ admits a supporting functional $\varphi \in \mathrm{DualCone}(p)$ of dual cone norm $1$ attaining $\varphi(x) = p(x)$, yielding the dual supremum representation $p(x) = \sup\{\varphi(x) : \|\varphi\|_p^* \le 1\}$ (`PaperLib.Metric.AsymmetricNorm.eq_iSup_dualCone`).
5. **Continuity of point evaluations (`PaperLib.Metric.AsymmetricNorm.continuous_eval_dualCone`, `PaperLib.Metric.AsymmetricNorm.continuous_eval_dualCone_conj`)**: for every $x \in E$, evaluation $\varphi \mapsto \varphi(x)$ is continuous with respect to the forward cone topology on $\mathrm{DualCone}(p)$ and $\mathrm{DualCone}(p^*)$.
6. **Weak convergence and sequential weak lower semicontinuity (`PaperLib.Metric.AsymmetricNorm.WeakTendsto`, `PaperLib.Metric.AsymmetricNorm.SeqWeakLowerSemicontinuousAt`)**: one-sided weak convergence $\limsup_{n \to \infty} \varphi(u_n - x) \le 0$ for all $\varphi \in \mathrm{DualCone}(p)$, implied by forward norm convergence (`PaperLib.Metric.AsymmetricNorm.WeakTendsto.of_tendsto_norm`), with sequential weak lower semicontinuity of negated dual functionals and of the conjugate norm $p^*$.
7. **Positive and negative benchmarks on $\mathbb{R}$**: for $p_+(t) = \max(t, 0)$ (`Metric.upperAsymmetricNorm`), the sequence $u_n = -n$ converges weakly to $0$ (`PaperLib.Metric.weakTendsto_upperAsymmetricNorm_neg_nat`), whereas $u_n = n$ fails to converge weakly to $0$ (`PaperLib.Metric.not_weakTendsto_upperAsymmetricNorm_nat`).

**Main definitions**

- `PaperLib.Metric.AsymmetricNorm.conj`.
- `PaperLib.Metric.AsymmetricNorm.ball`, `PaperLib.Metric.AsymmetricNorm.toTopologicalSpace`.
- `PaperLib.Metric.AsymmetricNorm.DualCone`, `PaperLib.Metric.AsymmetricNorm.dualConeNorm`, `PaperLib.Metric.AsymmetricNorm.DualCone.toStrongDual`, `PaperLib.Metric.AsymmetricNorm.DualCone.negEquiv`.
- `PaperLib.Metric.AsymmetricNorm.WeakTendsto`, `PaperLib.Metric.AsymmetricNorm.SeqWeakLowerSemicontinuousAt`.

**Main results**

- `PaperLib.Metric.AsymmetricNorm.conj_conj`, `PaperLib.Metric.AsymmetricNorm.symmNorm_conj`, `PaperLib.Metric.AsymmetricNorm.quasiMetric_conj`.
- `PaperLib.Metric.AsymmetricNorm.isOpen_iff`, `PaperLib.Metric.AsymmetricNorm.isOpen_ball`, `PaperLib.Metric.AsymmetricNorm.mem_nhds_iff`, `PaperLib.Metric.AsymmetricNorm.firstCountableTopology`, `PaperLib.Metric.AsymmetricNorm.tendsto_nhds_iff`, `PaperLib.Metric.AsymmetricNorm.continuous_toSymmNorm`.
- `PaperLib.Metric.AsymmetricNorm.mem_dualCone_iff_upperSemicontinuous`, `PaperLib.Metric.AsymmetricNorm.apply_le_dualConeNorm_mul`, `PaperLib.Metric.AsymmetricNorm.dualConeNorm_le_of_forall_le`, `PaperLib.Metric.AsymmetricNorm.DualCone.toStrongDual_injective`, `PaperLib.Metric.AsymmetricNorm.DualCone.abs_toStrongDual_le`, `PaperLib.Metric.AsymmetricNorm.dualConeNorm_negEquiv`.
- `PaperLib.Metric.AsymmetricNorm.exists_dualCone_norm_eq_one_apply_eq`, `PaperLib.Metric.AsymmetricNorm.eq_iSup_dualCone`.
- `PaperLib.Metric.AsymmetricNorm.continuous_eval_dualCone`, `PaperLib.Metric.AsymmetricNorm.continuous_eval_dualCone_conj`.
- `PaperLib.Metric.AsymmetricNorm.WeakTendsto.of_tendsto_norm`, `PaperLib.Metric.AsymmetricNorm.WeakTendsto.of_tendsto_topologicalSpace`, `PaperLib.Metric.AsymmetricNorm.seqWeakLowerSemicontinuousAt_neg_dualCone`, `PaperLib.Metric.AsymmetricNorm.seqWeakLowerSemicontinuousAt_conj_norm`, `PaperLib.Metric.AsymmetricNorm.seqWeakLowerSemicontinuousAt_norm_conj`.
- `PaperLib.Metric.weakTendsto_upperAsymmetricNorm_neg_nat`, `PaperLib.Metric.not_weakTendsto_upperAsymmetricNorm_nat`.

**Literature-linked results**

- *theorem, close match* — Proves first-countability of the forward topology, upper-semicontinuity characterization of the dual cone, Hahn-Banach norm attainment on the dual cone, and asymmetric weak lower-semicontinuity properties. (53 declarations; García-Raffi, Romaguera & Sánchez-Pérez 2003; Donjuán & Jonard-Pérez 2020)

**Sources**: [Cobzaș 2013](https://doi.org/10.1007/978-3-0348-0478-3), *Functional Analysis in Asymmetric Normed Spaces*; [García-Raffi, Romaguera & Sánchez-Pérez 2003](https://doi.org/10.2989/16073600309486046), *The Dual Space of an Asymmetric Normed Linear Space*; [Donjuán & Jonard-Pérez 2020](https://doi.org/10.2989/16073606.2019.1581298), *Separation axioms and covering dimension of asymmetric normed spaces*


### Asymmetric Fenchel Conjugates, Preconjugates, and Right Cone Derivatives

`PaperLib.Analysis.Normed.AsymmetricNorm.FenchelConjugate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Normed/AsymmetricNorm/FenchelConjugate.lean) · 63 public theorems · 8 definitions · 1,084 lines

This module develops convex conjugation and directional/Fréchet differentiation on normed cones and asymmetrically normed real vector spaces:

1. **Properness and epigraph convexity (`PaperLib.Metric.IsProperEReal`, `PaperLib.Metric.IsEpigraphConvex`)**: properness of extended-real functionals $f : \alpha \to \overline{\mathbb{R}}$ (never taking $-\infty$ and finite somewhere), $\mathbb{R}_{\ge 0}$-epigraph convexity on cones, and equivalence with standard $\mathbb{R}$-epigraph convexity on real vector spaces (`PaperLib.Metric.isEpigraphConvex_iff_convex_real`).
2. **Asymmetric Fenchel conjugate and preconjugate (`PaperLib.Metric.AsymmetricNorm.fenchelConj`, `PaperLib.Metric.AsymmetricNorm.fenchelPreconj`)**: the dual-cone Fenchel transform $f^*(\varphi) = \sup_{x \in E} (\varphi(x) - f(x))$ for $\varphi \in \mathrm{DualCone}(p^*)$ and preconjugate $g^*(x) = \sup_{\varphi \in \mathrm{DualCone}(p^*)} (\varphi(x) - g(\varphi))$, Fenchel–Young inequalities, the antitone Galois connection, biconjugate inequality $f^{**} \le f$, linear-shift and constant-shift formulas, and $\mathbb{R}_{\ge 0}$-epigraph convexity and lower semicontinuity of both $f^*$ and $g^*$ (`PaperLib.Metric.AsymmetricNorm.isEpigraphConvex_fenchelConj`, `PaperLib.Metric.AsymmetricNorm.lowerSemicontinuous_fenchelConj`, `PaperLib.Metric.AsymmetricNorm.isEpigraphConvex_fenchelPreconj`, `PaperLib.Metric.AsymmetricNorm.lowerSemicontinuous_fenchelPreconj`).
3. **Continuous cone-linear functionals and right cone derivatives (`PaperLib.Metric.IsContinuousConeLinearReal`, `PaperLib.Metric.NormedCone.HasRightGateauxDerivAt`, `PaperLib.Metric.NormedCone.HasRightFrechetDerivAt`)**: characterization of continuous $\mathbb{R}_{\ge 0}$-linear functionals $L : X \to \mathbb{R}$ via two-sided cone-norm boundedness (`PaperLib.Metric.isContinuousConeLinearReal_iff_abs_bounded`), evaluation functionals on dual cones (`PaperLib.Metric.AsymmetricNorm.DualCone.evalConeLinear`), real-quotient characterization of right Gâteaux derivatives (`PaperLib.Metric.NormedCone.hasRightGateauxDerivAt_iff_real`), sphere-supremum characterization of right Fréchet derivatives (`PaperLib.Metric.NormedCone.hasRightFrechetDerivAt_iff_sphere_sup`), and uniqueness of right derivatives (`PaperLib.Metric.NormedCone.HasRightGateauxDerivAt.unique`, `PaperLib.Metric.NormedCone.HasRightFrechetDerivAt.unique`).
4. **Concrete witness on $\mathbb{R}_{\ge 0}$ (`PaperLib.Metric.hasRightFrechetDerivAt_sq_nnrealNormedCone`)**: right Fréchet differentiability of $q \mapsto q^2$ on `PaperLib.Metric.nnrealNormedCone` with derivative $u \mapsto 2 x u$.

**Main definitions**

- `PaperLib.Metric.IsProperEReal`, `PaperLib.Metric.IsEpigraphConvex`.
- `PaperLib.Metric.AsymmetricNorm.fenchelConj`, `PaperLib.Metric.AsymmetricNorm.fenchelPreconj`.
- `PaperLib.Metric.IsContinuousConeLinearReal`, `PaperLib.Metric.AsymmetricNorm.DualCone.evalConeLinear`.
- `PaperLib.Metric.NormedCone.HasRightGateauxDerivAt`, `PaperLib.Metric.NormedCone.HasRightFrechetDerivAt`, `PaperLib.Metric.NormedCone.HasRightFrechetDerivAt.of_real`.

**Main results**

- `PaperLib.Metric.IsProperEReal.iInf_lt_top`, `PaperLib.Metric.IsProperEReal.of_iInf_ne_top`, `PaperLib.Metric.IsProperEReal.of_min_eq_iInf`, `PaperLib.Metric.isEpigraphConvex_iff_convex_real`, `PaperLib.Metric.IsEpigraphConvex.le_coe`, `PaperLib.Metric.IsEpigraphConvex.convex_dom`, `PaperLib.Metric.isEpigraphConvex_iSup`.
- `PaperLib.Metric.AsymmetricNorm.sub_le_fenchelConj`, `PaperLib.Metric.AsymmetricNorm.fenchelConj_le_iff`, `PaperLib.Metric.AsymmetricNorm.sub_le_fenchelPreconj`, `PaperLib.Metric.AsymmetricNorm.fenchelPreconj_le_iff`, `PaperLib.Metric.AsymmetricNorm.le_add_fenchelConj`, `PaperLib.Metric.AsymmetricNorm.le_toReal_add_toReal_fenchelConj`, `PaperLib.Metric.AsymmetricNorm.fenchelConj_le_iff_fenchelPreconj_le`, `PaperLib.Metric.AsymmetricNorm.fenchelConj_antitone`, `PaperLib.Metric.AsymmetricNorm.fenchelPreconj_antitone`, `PaperLib.Metric.AsymmetricNorm.fenchelPreconj_fenchelConj_le`, `PaperLib.Metric.AsymmetricNorm.fenchelConj_fenchelPreconj_fenchelConj`, `PaperLib.Metric.AsymmetricNorm.coe_add_le_fenchelPreconj_fenchelConj`, `PaperLib.Metric.AsymmetricNorm.fenchelConj_sub_linear`, `PaperLib.Metric.AsymmetricNorm.fenchelConj_add_const`, `PaperLib.Metric.AsymmetricNorm.fenchelPreconj_add_const`, `PaperLib.Metric.AsymmetricNorm.isEpigraphConvex_fenchelConj`, `PaperLib.Metric.AsymmetricNorm.lowerSemicontinuous_fenchelConj`, `PaperLib.Metric.AsymmetricNorm.isEpigraphConvex_fenchelPreconj`, `PaperLib.Metric.AsymmetricNorm.lowerSemicontinuous_fenchelPreconj`.
- `PaperLib.Metric.isContinuousConeLinearReal_iff_abs_bounded`, `PaperLib.Metric.AsymmetricNorm.isContinuousConeLinearReal_evalConeLinear`.
- `PaperLib.Metric.NormedCone.hasRightGateauxDerivAt_iff_real`, `PaperLib.Metric.NormedCone.HasRightGateauxDerivAt.unique`, `PaperLib.Metric.NormedCone.hasRightFrechetDerivAt_iff_sphere_sup`, `PaperLib.Metric.NormedCone.HasRightFrechetDerivAt.unique`, `PaperLib.Metric.IsEpigraphConvex.le_sub_of_hasRightGateauxDerivAt`.
- `PaperLib.Metric.hasRightFrechetDerivAt_sq_nnrealNormedCone`.

**Literature-linked results**

- *theorem, close match* — Establishes the asymmetric Fenchel-Young inequality, triple-conjugation and lower-semicontinuity laws, uniqueness and Frechet-to-Gateaux implication for right cone derivatives, and subgradient inequalities for epigraph-convex functionals. (63 declarations; García-Raffi, Romaguera & Sánchez-Pérez 2003; Romaguera & Sanchis 2005)

**Sources**: [Cobzaș 2013](https://doi.org/10.1007/978-3-0348-0478-3), *Functional Analysis in Asymmetric Normed Spaces*; [García-Raffi, Romaguera & Sánchez-Pérez 2003](https://doi.org/10.2989/16073600309486046), *The Dual Space of an Asymmetric Normed Linear Space*; [Romaguera & Sanchis 2005](https://doi.org/10.1007/s10474-005-0208-9), *Properties of the normed cone of semi-Lipschitz functions*


### Moduli of Asymptotic Uniform and Midpoint Uniform Convexity

`PaperLib.Analysis.Normed.AsymptoticConvexity.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Normed/AsymptoticConvexity/Basic.lean) · 32 public theorems · 5 definitions · 1,033 lines

Flags: 2 formalization caveats

This module defines the moduli of asymptotic uniform convexity (`PaperLib.NormedSpace.AsymptoticConvexity.aucModulus`, $\overline{\delta}_X$) and asymptotic midpoint uniform convexity (`PaperLib.NormedSpace.AsymptoticConvexity.amucModulus`, $\tilde{\delta}_X$) on a normed space $X$ over $\mathbb{K} \in \{\mathbb{R}, \mathbb{C}\}$, together with the corresponding geometric classes `PaperLib.NormedSpace.AsymptoticConvexity.IsAsymptoticallyUniformlyConvex` (`AUC`) and `PaperLib.NormedSpace.AsymptoticConvexity.IsAsymptoticallyMidpointUniformlyConvex` (`AMUC`).

**Main definitions**

- `PaperLib.NormedSpace.AsymptoticConvexity.IsClosedFiniteCodim`: predicate asserting that a submodule $Y \le X$ is topologically closed and has finite-dimensional quotient $X / Y$.
- `PaperLib.NormedSpace.AsymptoticConvexity.aucModulus`, `PaperLib.NormedSpace.AsymptoticConvexity.amucModulus`: the moduli $\overline{\delta}_X(t)$ and $\tilde{\delta}_X(t)$ for $t \ge 0$, capped at $t$ on empty unit spheres so they agree with the classical infimum--supremum--infimum formulas on every infinite-dimensional space and equal $t$ on every finite-dimensional space.
- `PaperLib.NormedSpace.AsymptoticConvexity.IsAsymptoticallyUniformlyConvex`, `PaperLib.NormedSpace.AsymptoticConvexity.IsAsymptoticallyMidpointUniformlyConvex`: typeclasses asserting positivity of $\overline{\delta}_X(t)$ and $\tilde{\delta}_X(t)$ for all $t > 0$.

**Main results**

- `PaperLib.NormedSpace.AsymptoticConvexity.aucModulus_le_amucModulus` and `IsAsymptoticallyUniformlyConvex.toIsAsymptoticallyMidpointUniformlyConvex`: monotonicity $\overline{\delta}_X \le \tilde{\delta}_X$ and the implication `AUC → AMUC`.
- `PaperLib.NormedSpace.AsymptoticConvexity.FiniteDimensional.toIsAsymptoticallyUniformlyConvex`, `UniformConvexSpace.toIsAsymptoticallyUniformlyConvex`, `PaperLib.NormedSpace.AsymptoticConvexity.LinearIsometryEquiv.aucModulus_eq`, `PaperLib.NormedSpace.AsymptoticConvexity.LinearIsometryEquiv.amucModulus_eq`: finite-dimensional and uniformly convex spaces are `AUC`, and both moduli are invariant under linear isometric equivalences.

**Literature-linked results**

- *theorem, close match* — Establishes finite-intersection closure of finite-codimensional subspaces, the comparison bound aucModulus &lt;= amucModulus, exact agreement with classical unit-sphere formulas in infinite dimension, and linear-isometric invariance. (32 declarations; Odell & Schlumprecht 1998; Johnson, Lindenstrauss, Preiss & Schechtman 2002)

**Sources**: [Albiac & Kalton 2016](https://doi.org/10.1007/978-3-319-31557-7), *Topics in Banach Space Theory*; [Hytönen, van Neerven, Veraar & Weis 2016](https://doi.org/10.1007/978-3-319-48520-1), *Analysis in Banach Spaces*; [Odell & Schlumprecht 1998](https://doi.org/10.1090/s0894-0347-98-00251-3), *Asymptotic properties of Banach spaces under renormings*; [Johnson, Lindenstrauss, Preiss & Schechtman 2002](https://doi.org/10.1112/s0024611502013400), *Almost Fréchet differentiability of Lipschitz mappings between infinite-dimensional Banach spaces*


### The Daugavet Property, Shvydkoy's Diameter-$2$ Theorem, and the Schur Property

`PaperLib.Analysis.Normed.AsymptoticConvexity.Daugavet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Normed/AsymptoticConvexity/Daugavet.lean) · 15 public theorems · 4 definitions · 1,457 lines

This module defines the Daugavet property (`PaperLib.NormedSpace.AsymptoticConvexity.IsDaugavet`) and the Schur property (`PaperLib.NormedSpace.AsymptoticConvexity.HasSchurProperty`), establishes their invariance under linear isometric and continuous linear equivalences, proves the KSSW slice lemma, Bourgain's convex-combination-of-slices lemma, and Shvydkoy's theorem that every nonempty relatively weakly open subset of the closed unit ball of a nontrivial real Banach space with the Daugavet property has norm diameter $2$, and deduces failure of `PCP` and of any equivalent `AUC` norm together with concrete witnesses.

**Main definitions**

- `PaperLib.NormedSpace.AsymptoticConvexity.IsDaugavet`: typeclass asserting that `‖ContinuousLinearMap.id 𝕜 E + ContinuousLinearMap.smulRight f y‖ = ‖ContinuousLinearMap.id 𝕜 E‖ + ‖ContinuousLinearMap.smulRight f y‖` for all `f : StrongDual 𝕜 E` and `y : E`.
- `PaperLib.NormedSpace.AsymptoticConvexity.HasSchurProperty`: typeclass asserting that every weakly convergent sequence in `E` converges in norm.

**Main results**

- `PaperLib.NormedSpace.AsymptoticConvexity.isDaugavet_def`, `PaperLib.NormedSpace.AsymptoticConvexity.isDaugavet_iff`, `PaperLib.NormedSpace.AsymptoticConvexity.LinearIsometryEquiv.isDaugavet_iff`: characterizations and isometric invariance of the Daugavet property.
- `PaperLib.NormedSpace.AsymptoticConvexity.hasSchurProperty_def`, `PaperLib.NormedSpace.AsymptoticConvexity.hasSchurProperty_iff`, `PaperLib.NormedSpace.AsymptoticConvexity.hasSchurProperty_iff_tendsto_zero`, `AsymptoticConvexity.ContinuousLinearMap.isDunfordPettis_of_hasSchurProperty`, `PaperLib.NormedSpace.AsymptoticConvexity.ContinuousLinearEquiv.hasSchurProperty_congr`: characterizations, Dunford--Pettis implication, and isomorphic invariance of the Schur property.
- `PaperLib.NormedSpace.AsymptoticConvexity.diam_weaklyOpen_closedBall_eq_two_of_isDaugavet`: Shvydkoy's theorem that every nonempty relatively weakly open subset of the closed unit ball of a nontrivial real normed space with the Daugavet property has norm diameter `2`.
- `PaperLib.NormedSpace.AsymptoticConvexity.not_hasPointOfContinuityProperty_of_isDaugavet`, `PaperLib.NormedSpace.AsymptoticConvexity.not_isAsymptoticallyUniformlyConvex_of_isDaugavet`, `AsymptoticConvexity.not_continuousLinearEquiv_of_isDaugavet_of_isAsymptoticallyUniformlyConvex`, `PaperLib.NormedSpace.AsymptoticConvexity.not_finiteDimensional_of_isDaugavet`: failure of `PCP`, `AUC` (when complete), equivalent `AUC` Banach renorming, and finite-dimensionality for nontrivial real normed spaces with the Daugavet property.
- `PaperLib.NormedSpace.AsymptoticConvexity.FiniteDimensional.toHasSchurProperty`, `PaperLib.NormedSpace.AsymptoticConvexity.lp.hasSchurProperty_one`, `PaperLib.NormedSpace.AsymptoticConvexity.not_hasSchurProperty_c0`, `PaperLib.NormedSpace.AsymptoticConvexity.not_isAsymptoticallyMidpointUniformlyConvex_c0`, `PaperLib.NormedSpace.AsymptoticConvexity.Lp.isDaugavet_one_unitInterval`: concrete finite- and infinite-dimensional Schur, AMUC, and Daugavet witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves Shvydkoy's theorem that every nonempty relatively weakly open subset of the closed unit ball of a nontrivial Daugavet Banach space has diameter 2, deducing failure of PCP and non-existence of equivalent AUC norms. (15 declarations; Kadets, Shvidkoy, Sirotkin & Werner 1999; Shvydkoy 2000)

**Sources**: [Albiac & Kalton 2016](https://doi.org/10.1007/978-3-319-31557-7), *Topics in Banach Space Theory*; [Hytönen, van Neerven, Veraar & Weis 2016](https://doi.org/10.1007/978-3-319-48520-1), *Analysis in Banach Spaces*; [Kadets, Shvidkoy, Sirotkin & Werner 1999](https://doi.org/10.1090/s0002-9947-99-02377-6), *Banach spaces with the Daugavet property*; [Shvydkoy 2000](https://doi.org/10.1006/jfan.2000.3626), *Geometric Aspects of the Daugavet Property*


### Point of Continuity Property, Weak Fragmentability, and Asymptotic Uniform Convexity

`PaperLib.Analysis.Normed.AsymptoticConvexity.Fragmentability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Normed/AsymptoticConvexity/Fragmentability.lean) · 19 public theorems · 5 definitions · 1,006 lines

This module develops weak fragmentability (`IsWeaklyFragmentable`), the Point of Continuity Property (`HasPointOfContinuityProperty`, `PCP`), the Baire--Banach--Alaoglu characterization of `PCP` via weak fragmentability of nonempty bounded closed subsets on real Banach spaces, renorming invariance of `PCP` under continuous linear equivalences on real seminormed spaces, the small relatively weakly open subsets characterization of asymptotic uniform convexity (`AUC`) on the closed unit ball, the implication `AUC → PCP` on real Banach spaces together with non-isomorphism obstructions, and concrete positive and negative witnesses on `ℓ²(ℕ; ℝ)`, `∅`, and `C₀(ℕ, ℝ)` under standard Lean axioms. All public declarations live in `namespace PaperLib.NormedSpace.AsymptoticConvexity`.

**Main definitions**

- `IsWeaklyFragmentable`: predicate asserting that a subset $C \subseteq E$ admits nonempty norm-bounded relatively weakly open subsets of arbitrarily small norm diameter.
- `weakToNormSubtype`: the canonical identity map $(C, \mathrm{weak}) \to (C, \mathrm{norm})$ on a subset $C \subseteq E$.
- `HasPointOfContinuityProperty`: typeclass asserting that every nonempty bounded closed subset of $E$ admits a point of continuity for `weakToNormSubtype`.

**Main results**

- `IsWeaklyFragmentable.mono`, `isWeaklyFragmentable_of_closure`: dense-subset monotonicity and inheritance of weak fragmentability from the norm closure.
- `coe_weakToNormSubtype`, `continuousAt_weakToNormSubtype_iff`: basic API and continuity characterization for `weakToNormSubtype`.
- `hasPointOfContinuityProperty_iff_forall_isWeaklyFragmentable`: a real Banach space has `PCP` if and only if every nonempty bounded closed subset is weakly fragmentable.
- `HasPointOfContinuityProperty.of_continuousLinearEquiv`, `hasPointOfContinuityProperty_congr`: preservation and invariance of `PCP` under continuous linear equivalences between real seminormed spaces.
- `isAsymptoticallyUniformlyConvex_iff_small_weaklyOpen_closedBall`: a real normed space is `AUC` if and only if points of the closed unit ball sufficiently close to the unit sphere admit relatively weakly open neighborhoods in the closed unit ball of arbitrarily small diameter.
- `IsAsymptoticallyUniformlyConvex.toHasPointOfContinuityProperty`, `not_isAsymptoticallyUniformlyConvex_of_not_hasPointOfContinuityProperty`, `not_continuousLinearEquiv_of_not_hasPointOfContinuityProperty_of_isAsymptoticallyUniformlyConvex` : every `AUC` real Banach space has `PCP`, and no real normed space failing `PCP` is continuously linearly isomorphic to an `AUC` real Banach space.
- `hasPointOfContinuityProperty_lp_two_nat`, `not_isWeaklyFragmentable_empty`, `not_isWeaklyFragmentable_univ`, `not_isWeaklyFragmentable_closedBall_c0`, `not_hasPointOfContinuityProperty_c0`: concrete `PCP` witness on `ℓ²(ℕ; ℝ)` and negative witnesses on `∅`, `Set.univ` (in infinite dimensions), and `C₀(ℕ, ℝ)`.

**Literature-linked results**

- *theorem, close match* — Proves the Baire equivalence between PCP and weak fragmentability of bounded closed subsets, isomorphism invariance of PCP, the small weakly open unit-ball characterization of AUC, and the implication AUC -> PCP. (19 declarations; Edgar & Wheeler 1984; Johnson, Lindenstrauss, Preiss & Schechtman 2002; Odell & Schlumprecht 1998)

**Sources**: [Albiac & Kalton 2016](https://doi.org/10.1007/978-3-319-31557-7), *Topics in Banach Space Theory*; [Hytönen, van Neerven, Veraar & Weis 2016](https://doi.org/10.1007/978-3-319-48520-1), *Analysis in Banach Spaces*; [Edgar & Wheeler 1984](https://doi.org/10.2140/pjm.1984.115.317), *Topological properties of Banach spaces*; [Johnson, Lindenstrauss, Preiss & Schechtman 2002](https://doi.org/10.1112/s0024611502013400), *Almost Fréchet differentiability of Lipschitz mappings between infinite-dimensional Banach spaces*; [Odell & Schlumprecht 1998](https://doi.org/10.1090/s0894-0347-98-00251-3), *Asymptotic properties of Banach spaces under renormings*


### Sprawling Uniform Convexity and Convergence in Measure on $L^p(\mu)$

`PaperLib.Analysis.Normed.AsymptoticConvexity.Sprawling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Normed/AsymptoticConvexity/Sprawling.lean) · 28 public theorems · 9 definitions · 1,062 lines

This module develops the Basset–Lancien–Procházka $\varepsilon$-spider characterization of asymptotic midpoint uniform convexity (`AMUC`), the linear modulus lower bound from $\varepsilon$-spider separation, the almost-everywhere norm-splitting identity in $L^1(\mu; E)$ (Brézis–Lieb without $L^1$-boundedness), and the Ky Fan extended metric topology of convergence in measure and relative compactness in measure on $L^p(\mu; E)$ ($0 \le p \le \infty$). All public declarations live in `namespace PaperLib.NormedSpace.AsymptoticConvexity`.

**Main definitions**

- `PaperLib.NormedSpace.AsymptoticConvexity.IsSpiderRoot`: predicate asserting that `x` in the closed unit ball of a real normed space `E` is the midpoint of two unit-ball sequences `(y n)` and `(z n)` with `ε ≤ ‖y m - y n‖` for all `m ≠ n`.
- `PaperLib.NormedSpace.AsymptoticConvexity.IsAsymptoticallySprawlingUniformlyConvex`: typeclass (`ASUC`) asserting that for every `ε > 0`, `ε`-spider roots are uniformly bounded away from the unit sphere (`‖x‖ ≤ 1 - δ`).
- `PaperLib.NormedSpace.AsymptoticConvexity.InMeasureLp`, `PaperLib.NormedSpace.AsymptoticConvexity.IsRelativelyCompactInMeasure`: Ky Fan extended metrization of convergence in measure on `Lp E p μ` and relative compactness in measure.

**Main results**

- `PaperLib.NormedSpace.AsymptoticConvexity.half_mul_le_amucModulus_of_isSpiderRoot`: if every `ε`-spider root (`ε > 0`) has norm at most `1 - ε / 2`, then `(1 / 2 : ℝ) * t ≤ amucModulus ℝ E t` for all `t ≥ 0`.
- `isAsymptoticallySprawlingUniformlyConvex_iff_isAsymptoticallyMidpointUniformlyConvex`: equivalence (`ASUC ↔ AMUC`) between asymptotic sprawling and midpoint uniform convexity.
- `PaperLib.NormedSpace.AsymptoticConvexity.Lp.tendsto_norm_sub_norm_sub_of_tendsto_ae`: almost-everywhere norm-splitting identity `‖f n‖ - ‖f n - g‖ → ‖g‖` in `Lp E 1 μ` without requiring $L^1$-boundedness.
- `isRelativelyCompactInMeasure_iff_forall_seq_exists_subseq_tendstoInMeasure`, `PaperLib.NormedSpace.AsymptoticConvexity.isRelativelyCompactInMeasure_iff_kyFanInMeasure`: sequential and `KyFanInMeasure` characterizations of relative compactness in measure on $L^p$-bounded subsets.

**Literature-linked results**

- *theorem, close match* — Proves equivalence between sprawling uniform convexity and asymptotic midpoint uniform convexity, the Brezis-Lieb norm-splitting limit in L1(mu; E), and sequential compactness in measure characterizations under the Ky Fan metric. (28 declarations; Dilworth, Kutzarova, Randrianarivony et al. 2015; Odell & Schlumprecht 1998; Brézis & Lieb 1983)

**Sources**: [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Albiac & Kalton 2016](https://doi.org/10.1007/978-3-319-31557-7), *Topics in Banach Space Theory*; [Dilworth, Kutzarova, Randrianarivony et al. 2015](https://doi.org/10.1016/j.jmaa.2015.11.061), *Lenses and asymptotic midpoint uniform convexity*; [Odell & Schlumprecht 1998](https://doi.org/10.1090/s0894-0347-98-00251-3), *Asymptotic properties of Banach spaces under renormings*; [Brézis & Lieb 1983](https://doi.org/10.1090/s0002-9939-1983-0699419-3), *A Relation Between Pointwise Convergence of Functions and Convergence of Functionals*


### Baker–Campbell–Hausdorff Series, Dynkin Bounds, and Cubic Asymptotics in Banach Algebras

`PaperLib.Analysis.Normed.BakerCampbellHausdorff` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Normed/BakerCampbellHausdorff.lean) · 42 public theorems · 20 definitions · 1,488 lines

This module develops the Baker–Campbell–Hausdorff (BCH) formula in complete normed algebras under standard Lean axioms: `NormOneClass`-free Mercator logarithm convergence and `log (exp x) = x` on `‖x‖ < Real.log 2`, full joint absolute convergence and sharp majorants for the BCH multi-index and Dynkin nested-commutator series, homogeneous degree decomposition `bchHomog` (degrees `0`–`3`), and the degree-`≤ 3` truncation `bchCubicTrunc` with `O(‖(x, y)‖ ^ 4)` logarithmic, `localBCH`, and multiplicative product asymptotics.

**Main definitions**

- `PaperLib.NormedSpace.BchPair`, `PaperLib.NormedSpace.BchIndex`, `PaperLib.NormedSpace.bchPairTerm`, `PaperLib.NormedSpace.bchMultiTerm`, `PaperLib.NormedSpace.bchOuterTerm`, `PaperLib.NormedSpace.bchSeries`: BCH multi-index expansion.
- `PaperLib.NormedSpace.bchDegree`, `PaperLib.NormedSpace.bchDegFinset`, `PaperLib.NormedSpace.bchHomog`: total degree and homogeneous BCH components.
- `PaperLib.NormedSpace.rightNestedComm`, `PaperLib.NormedSpace.bchWord`, `PaperLib.NormedSpace.dynkinMultiTerm`: right-nested commutators and Dynkin terms.
- `PaperLib.NormedSpace.bchCubicTrunc`: degree-`≤ 3` BCH truncation `x + y + 2⁻¹ • [x, y] + 12⁻¹ • [x, [x, y]] - 12⁻¹ • [y, [x, y]]`.

**Main results**

- `PaperLib.NormedSpace.summable_norm_log_term`, `PaperLib.NormedSpace.hasSum_log`, `PaperLib.NormedSpace.norm_log_le`, `PaperLib.NormedSpace.norm_exp_sub_one_le`, `PaperLib.NormedSpace.norm_exp_mul_exp_sub_one_le`, `PaperLib.NormedSpace.log_exp`.
- `PaperLib.NormedSpace.summable_norm_bchMultiTerm`, `PaperLib.NormedSpace.bchOuterTerm_eq`, `PaperLib.NormedSpace.summable_norm_bchMultiTerm_sigma`, `PaperLib.NormedSpace.tsum_norm_bchMultiTerm_le`, `PaperLib.NormedSpace.bchSeries_eq_log_exp_mul_exp`, `PaperLib.NormedSpace.exp_bchSeries`, `PaperLib.NormedSpace.bchSeries_rossmann`, `PaperLib.NormedSpace.bchSeries_of_commute`, `PaperLib.NormedSpace.bchSeries_eq_add_half_comm_of_nilpotent`.
- `PaperLib.NormedSpace.mem_bchDegFinset`, `PaperLib.NormedSpace.bchHomog_zero`, `PaperLib.NormedSpace.bchHomog_one`, `PaperLib.NormedSpace.bchHomog_two`, `PaperLib.NormedSpace.bchHomog_three`, `PaperLib.NormedSpace.hasSum_bchHomog`.
- `PaperLib.NormedSpace.summable_norm_dynkinMultiTerm_sigma`, `PaperLib.NormedSpace.tsum_norm_dynkinMultiTerm_le`.
- `PaperLib.NormedSpace.expSeries_partialSum_four`, `PaperLib.NormedSpace.logSeries_partialSum_four`, `PaperLib.NormedSpace.isBigO_exp_sub_cubic`, `PaperLib.NormedSpace.isBigO_log_one_add_sub_cubic`, `PaperLib.NormedSpace.bchCubicTrunc_eq_cubic_poly`, `PaperLib.NormedSpace.bchCubicTrunc_eq_sum_bchHomog`, `PaperLib.NormedSpace.isBigO_exp_mul_exp_sub_one_sub_cubic`, `PaperLib.NormedSpace.isBigO_log_exp_mul_exp_sub_bchCubicTrunc`, `PaperLib.NormedSpace.isBigO_sub_bchCubicTrunc_of_coe_eq_localBCH`, `PaperLib.NormedSpace.isBigO_exp_mul_exp_sub_exp_bchCubicTrunc`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for Mercator logarithm convergence, Baker–Campbell–Hausdorff and Dynkin series absolute convergence, homogeneous degree decomposition, and cubic BCH asymptotics in complete normed algebras. (42 declarations; Magnus 1954; Bonsall & Duncan 1973; Blanes & Casas 2003; Wojtyński 1998)

**Sources**: [Hall 2015](https://doi.org/10.1007/978-3-319-13467-3), *Lie Groups, Lie Algebras, and Representations*; [Varadarajan 1984](https://doi.org/10.1007/978-1-4612-1126-6), *Lie Groups, Lie Algebras, and Their Representations*; [de la Harpe 1972](https://doi.org/10.1007/bfb0071306), *Classical Banach-Lie Algebras and Banach-Lie Groups of Operators in Hilbert Space*; [Dales 2001](https://doi.org/10.1093/oso/9780198500131.001.0001), *Banach Algebras and Automatic Continuity*; [Magnus 1954](https://doi.org/10.1002/cpa.3160070404), *On the exponential solution of differential equations for a linear operator*; [Bonsall & Duncan 1973](https://doi.org/10.1007/978-3-642-65669-9), *Complete Normed Algebras*; [Blanes & Casas 2003](https://doi.org/10.1016/j.laa.2003.09.010), *On the convergence and optimization of the Baker–Campbell–Hausdorff formula*; [Wojtyński 1998](https://doi.org/10.1006/jfan.1997.3202), *Quasinilpotent Banach–Lie Algebras Are Baker–Campbell–Hausdorff*


### Real-Affine Closed-Ball Similarity Rigidity

`PaperLib.Analysis.Normed.BallSimilarity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Normed/BallSimilarity.lean) · 59 public theorems · 6 definitions · 638 lines

If a real-affine map `f : E →ᵃ[ℝ] F` from a real seminormed space `E` to a real normed space `F` carries `Metric.closedBall c₁ r₁` onto `Metric.closedBall c₂ r₂` (`0 < r₁`, `0 < r₂`), then `f` preserves the center (`f c₁ = c₂`), satisfies `‖f.linear v‖ ≤ (r₂ / r₁) * ‖v‖`, and has surjective linear part with lifts `‖v‖ ≤ (r₁ / r₂) * ‖w‖`. Under `Function.Injective f`, `f` is a bijective affine similarity with factor `r₂ / r₁`, canonical `AffineEquiv` and `LinearIsometryEquiv`, and preservation of all open and closed balls. When `E` and `F` are finite-dimensional with equal real dimension (in particular `E = F`, covering `ℂ`), injectivity and similarity hold automatically.

**Main declarations**

- `AffineMap.map_center_of_image_closedBall`, `AffineMap.linear_image_closedBall_zero_of_image_closedBall`, `AffineMap.norm_linear_le_of_image_closedBall`, `AffineMap.dist_le_of_image_closedBall`, `AffineMap.exists_linear_eq_and_norm_le_of_image_closedBall`, `AffineMap.surjective_linear_of_image_closedBall`, `AffineMap.surjective_of_image_closedBall`.
- `AffineMap.bijective_linear_of_image_closedBall`, `AffineMap.bijective_of_image_closedBall`, `AffineMap.norm_linear_of_image_closedBall`, `AffineMap.dist_eq_of_image_closedBall`, `AffineMap.affineEquivOfImageClosedBall`, `AffineMap.linearIsometryEquivOfImageClosedBall`, `AffineMap.image_closedBall_of_image_closedBall`, `AffineMap.preimage_closedBall_of_image_closedBall`, `AffineMap.image_ball_of_image_closedBall`, `AffineMap.preimage_ball_of_image_closedBall`.
- `AffineMap.injective_linear_of_image_closedBall_of_finrank_eq`, `AffineMap.injective_of_image_closedBall_of_finrank_eq`, `AffineMap.dist_eq_of_image_closedBall_of_finrank_eq`, `AffineMap.affineEquivOfImageClosedBallOfFinrankEq`, `AffineMap.linearIsometryEquivOfImageClosedBallOfFinrankEq`, `AffineMap.injective_of_image_closedBall_self`, `AffineMap.dist_eq_of_image_closedBall_self`, `AffineMap.affineEquivOfImageClosedBallSelf`, `AffineMap.linearIsometryEquivOfImageClosedBallSelf`.
- `AffineMap.complexConjScale_closedBall_witness`, `AffineMap.fst_image_closedBall_zero_one`, `AffineMap.fst_not_dist_scaling_of_image_closedBall`, `AffineMap.id_image_closedBall_neg_radius_witness`.

**Sources**: [Benyamini & Lindenstrauss 1999](https://doi.org/10.1090/coll/048), *Geometric Nonlinear Functional Analysis*; [Lacey 1974](https://doi.org/10.1007/978-3-642-65762-7), *The Isometric Theory of Classical Banach Spaces*; [Megginson 1998](https://doi.org/10.1007/978-1-4612-0603-3), *An Introduction to Banach Space Theory*; [Väisälä 2003](https://doi.org/10.1080/00029890.2003.11920004), *A Proof of the Mazur-Ulam Theorem*; [Rassias & Šemrl 1993](https://doi.org/10.1090/s0002-9939-1993-1111437-6), *On the Mazur-Ulam theorem and the Aleksandrov problem for unit distance preserving mappings*; [Cheng & Dong 2010](https://doi.org/10.1016/j.jmaa.2010.11.025), *On a generalized Mazur–Ulam question: Extension of isometries between unit spheres of Banach spaces*


### Cardinality of Infinite-Dimensional Banach Spaces and Hamel Bases

`PaperLib.Analysis.Normed.BanachBasisCardinality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Normed/BanachBasisCardinality.lean) · 8 public theorems · 6 definitions · 635 lines

This module establishes classical cardinality and algebraic-isomorphism theorems for infinite-dimensional normed and Banach spaces over `ℝ` or `ℂ` (`RCLike 𝕜`), using standard Lean axioms:

- `NormedSpace.card_eq_continuum_of_separable_of_nontrivial` and `NormedSpace.card_eq_continuum_of_separable`: every nontrivial (in particular, infinite-dimensional) separable normed space over `𝕜` has cardinality `𝔠`.
- `NormedSpace.continuum_le_rank_of_complete` and `NormedSpace.continuum_le_card_basis_of_complete`: every infinite-dimensional Banach space over `𝕜` has algebraic dimension (`Module.rank`) and every Hamel basis of cardinality at least `𝔠` (via a biorthogonal sequence and Vandermonde independence of geometric power vectors).
- `NormedSpace.card_basis_eq_card_of_complete`: every Hamel basis of an infinite-dimensional Banach space over `𝕜` has the same cardinality as the space itself (Halbeisen–Hungerbühler).
- `NormedSpace.linearEquivOfCardEqOfComplete`: any two infinite-dimensional Banach spaces over `𝕜` of equal cardinality are linearly isomorphic (`E ≃ₗ[𝕜] F`).
- `lp.not_separableSpace_top`, `lp.card_top_eq_continuum`, `lp.not_finiteDimensional_top`: the bounded sequence space `ℓ^∞(ℕ, 𝕜)` is non-separable, has cardinality `𝔠`, and is infinite-dimensional.

**Public declarations** (extracted from source; the module docstring lists none)

`card_eq_continuum_of_separable_of_nontrivial`, `card_eq_continuum_of_separable`, `continuum_le_rank_of_complete`, `continuum_le_card_basis_of_complete`, `card_basis_eq_card_of_complete`, `linearEquivOfCardEqOfComplete`, `not_separableSpace_top`, `card_top_eq_continuum`, `not_finiteDimensional_top`

**Sources**: [Singer 1970](https://doi.org/10.1007/978-3-642-51633-7), *Bases in Banach Spaces I*; [Megginson 1998](https://doi.org/10.1007/978-1-4612-0603-3), *An Introduction to Banach Space Theory*; [Albiac & Kalton 2016](https://doi.org/10.1007/978-3-319-31557-7), *Topics in Banach Space Theory*; [Holub 1994](https://doi.org/10.1090/s0002-9939-1994-1204376-4), *Pre-Frame Operators, Besselian Frames, and Near-Riesz Bases in Hilbert Spaces*; [Christensen 1995](https://doi.org/10.1090/s0002-9939-1995-1246520-x), *A Paley-Wiener Theorem for Frames*; [Davis, Figiel, Johnson & Pełczyński 1974](https://doi.org/10.1016/0022-1236(74)90044-5), *Factoring weakly compact operators*


### Approximation Property Counterexamples and Non-Reconstruction for Series Expansions

`PaperLib.Analysis.Normed.BanachFrame.ApproximationCounterexample` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Normed/BanachFrame/ApproximationCounterexample.lean) · 17 public theorems · 0 definitions · 901 lines

Proves Davie's counterexample to Grothendieck's approximation property on the separable Banach spaces `davieZ α` (`α ∈ (3, 4)`), transports the counterexample to `ℂ` via Taylor-norm complexification and to every scalar field `𝕜 : Type u` satisfying `[RCLike 𝕜]`, constructs universal `{0, 1}`-coefficient greedy series expansions in arbitrary separable seminormed spaces, and deduces the Casazza--Christensen non-reconstruction theorem: there exist infinite-dimensional separable Banach spaces admitting series expansions for every vector from a fixed sequence while admitting no Schauder frame.

**Main definitions**

- `PaperLib.NormedSpace.JohnsonSzankowski.instIsClosedDavieZ`: `davieZ α` is a closed subspace of `lp (davieG α) 1` (hence complete).
- `PaperLib.NormedSpace.JohnsonSzankowski.instSeparableSpaceDavieZ`: `davieZ α` is separable.
- `PaperLib.NormedSpace.Complexification.instSeparableSpace`: scoped separability instance for the Taylor-seminormed complexification `TauCeti.Complexification E`.
- `PaperLib.NormedSpace.JohnsonSzankowski.instSeparableSpaceComplexificationDavieZ`: separability of `TauCeti.Complexification (davieZ α)`.

**Main results**

- `PaperLib.NormedSpace.JohnsonSzankowski.davieTrace_def`: defining formula for `davieTrace`.
- `PaperLib.NormedSpace.JohnsonSzankowski.tendsto_davieTrace_of_hasFiniteRange`: for every bounded finite-rank operator `T` on `davieZ α`, `davieTrace α n T → 0` as `n → ∞`.
- `PaperLib.NormedSpace.JohnsonSzankowski.not_hasApproximationProperty_davieZ`: `davieZ α` fails `TauCeti.HasApproximationProperty ℝ`.
- `PaperLib.NormedSpace.JohnsonSzankowski.not_hasBoundedApproximationProperty_davieZ`, `PaperLib.NormedSpace.JohnsonSzankowski.not_finiteDimensional_davieZ`: `davieZ α` fails the bounded approximation property and is infinite-dimensional.
- `PaperLib.NormedSpace.Complexification.finiteDimensional_iff`, `PaperLib.NormedSpace.Complexification.not_finiteDimensional`: finite- and infinite-dimensionality transfer between any real seminormed space `E` and its Taylor complexification `TauCeti.Complexification E`.
- `PaperLib.NormedSpace.JohnsonSzankowski.not_hasApproximationProperty_complexification_davieZ`, `PaperLib.NormedSpace.JohnsonSzankowski.not_finiteDimensional_complexification_davieZ`: `TauCeti.Complexification (davieZ α)` is an infinite-dimensional separable `ℂ`-Banach space failing `TauCeti.HasApproximationProperty ℂ`.
- `PaperLib.NormedSpace.exists_separable_banach_not_hasApproximationProperty`: for every `𝕜 : Type u` with `[RCLike 𝕜]`, there exists an infinite-dimensional separable Banach space `E : Type u` over `𝕜` failing `TauCeti.HasApproximationProperty 𝕜 E`.
- `PaperLib.NormedSpace.hasFiniteRange_schauderFramePartialSum`, `PaperLib.NormedSpace.IsSchauderFrame.hasBoundedApproximationPropertyWith`, `PaperLib.NormedSpace.IsSchauderFrame.hasBoundedApproximationProperty`, `PaperLib.NormedSpace.IsSchauderFrame.hasApproximationProperty`: every Schauder frame partial sum operator has finite rank, and every Banach space admitting a Schauder frame has the bounded approximation property (and hence the approximation property).
- `PaperLib.NormedSpace.exists_zero_one_series_expansion_of_separableSpace`, `PaperLib.NormedSpace.exists_dense_series_expansion_of_separableSpace`: every separable seminormed space admits a sequence `f : ℕ → E` such that every vector has a `{0, 1}`-valued series expansion `∑ k < n, c k • f k → x`.
- `PaperLib.NormedSpace.exists_separable_banach_series_expansion_not_isSchauderFrame`: for every `𝕜 : Type u` with `[RCLike 𝕜]`, there exists an infinite-dimensional separable Banach space over `𝕜` admitting universal series expansions from a fixed sequence while admitting no Schauder frame.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for Davie's counterexample to Grothendieck's approximation property and non-reconstruction for series expansions in Banach spaces. (17 declarations; Davie 1973; Szankowski 1976; Grothendieck 1955)

**Sources**: [Lindenstrauss & Tzafriri 1977](https://doi.org/10.1007/978-3-642-66557-8), *Classical Banach Spaces I*; [Christensen 2008](https://doi.org/10.1007/978-0-8176-4678-3), *Frames and Bases*; [Davie 1973](https://doi.org/10.1112/blms/5.3.261), *The Approximation Problem for Banach Spaces*; [Szankowski 1976](https://doi.org/10.1007/bf02834763), *A Banach lattice without the approximation property*; [Grothendieck 1955](https://doi.org/10.1090/memo/0016), *Produits tensoriels topologiques et espaces nucléaires*


### Linear Atomic Decompositions, AK Equivalence with Banach Frames, and Direct Sums

`PaperLib.Analysis.Normed.BanachFrame.Atomic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Normed/BanachFrame/Atomic.lean) · 52 public theorems · 7 definitions · 972 lines

This module develops linear atomic decompositions for normed and Banach spaces relative to a BK-space `(M_d, ι)` following Casazza, Han, and Larson, their AK-space equivalence and Banach–Steinhaus synthesis criterion with Gröchenig Banach frames (`PaperLib.NormedSpace.IsBanachFrameWithBounds`), direct-sum product interlacing on `M_d × N_d`, and concrete witnesses on `ℓ^p` and `c₀`.

**Main definitions**

- `PaperLib.NormedSpace.IsAtomicDecomposition`, `PaperLib.NormedSpace.IsAtomicDecompositionOf`: linear atomic decompositions with explicit or existential bounds relative to a BK-space.
- `PaperLib.NormedSpace.IsAtomicDecomposition.analysisCLM`: bounded bi-Lipschitz analysis operator `X →L[𝕜] M_d` associated with an atomic decomposition.
- `PaperLib.NormedSpace.interlaceSeqLM`, `PaperLib.NormedSpace.interlaceProdDual`, `PaperLib.NormedSpace.interlaceProdVec`: even–odd coordinate interlacing on `M_d × N_d` and `X × Y`.

**Main results**

- **Analysis operator, Schauder frame link, and transport**: `PaperLib.NormedSpace.IsAtomicDecomposition.isSchauderFrame`, `PaperLib.NormedSpace.IsAtomicDecomposition.opNorm_analysisCLM_le`, `PaperLib.NormedSpace.IsAtomicDecomposition.antilipschitzWith_analysisCLM`, `PaperLib.NormedSpace.IsAtomicDecomposition.isClosedEmbedding_analysisCLM`, `PaperLib.NormedSpace.IsAtomicDecomposition.map_equiv`.
- **AK-space / `SchauderBasis` equivalence and synthesis criterion**: `PaperLib.NormedSpace.isBanachFrameWithBounds_iff_isAtomicDecomposition_of_isAKSpace`, `PaperLib.NormedSpace.isBanachFrameWithBounds_iff_isAtomicDecomposition`, `PaperLib.NormedSpace.existsUnique_banachFrame_synthesis_iff`, `PaperLib.SchauderBasis.isAtomicDecomposition`, `PaperLib.SchauderBasis.isAtomicDecompositionOf`, `PaperLib.SchauderBasis.isAtomicDecomposition_coordToSeqLM`.
- **Direct-sum product interlacing**: `PaperLib.NormedSpace.isBKSpace_interlaceSeqLM`, `PaperLib.NormedSpace.isAKSpace_interlaceSeqLM`, `PaperLib.NormedSpace.sum_range_interlaceProd`, `PaperLib.NormedSpace.IsAtomicDecomposition.prod`, `PaperLib.NormedSpace.IsAtomicDecompositionOf.prod`.
- **Concrete `ℓ^p` and `c₀` witnesses and separating counterexamples**: `PaperLib.NormedSpace.isAtomicDecomposition_lp`, `PaperLib.NormedSpace.isAtomicDecomposition_lp_two_real`, `PaperLib.NormedSpace.isAtomicDecomposition_c0`, `PaperLib.NormedSpace.isAtomicDecomposition_lp_two_prod_lp_one`, `PaperLib.NormedSpace.not_isAtomicDecomposition_zero_dual`, `PaperLib.NormedSpace.exists_isAtomicDecomposition_lp_two_not_exists_synthesis`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for linear atomic decompositions in Banach spaces relative to BK-spaces, AK-space equivalence with Banach frames, and direct sums. (52 declarations; Casazza, Han & Larson 1999; Gröchenig 1991; Verma, Vashisht & Singh 2019)

**Sources**: [Christensen 2008](https://doi.org/10.1007/978-0-8176-4678-3), *Frames and Bases*; [Gröchenig 2001](https://doi.org/10.1007/978-1-4612-0003-1), *Foundations of Time-Frequency Analysis*; [Casazza, Han & Larson 1999](https://doi.org/10.1090/conm/247/03801), *Frames for Banach spaces*; [Gröchenig 1991](https://doi.org/10.1007/bf01321715), *Describing functions: Atomic decompositions versus frames*; [Verma, Vashisht & Singh 2019](https://doi.org/10.3103/s1068362319030026), *On Excess of Retro Banach Frames*


### Banach Frames, Retro Banach Frames, and Canonical Sequence Spaces

`PaperLib.Analysis.Normed.BanachFrame.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Normed/BanachFrame/Defs.lean) · 98 public theorems · 20 definitions · 1,075 lines

This module develops the foundational theory of Gröchenig Banach frames, tight and exact Banach frames, the canonical sequence space isometry for total dual sequences, retro Banach frames on strong duals, and pre-shrinking and shrinking Schauder frames, together with concrete positive and negative witnesses on `ℓ²(ℕ)` and `ℓ¹(ℕ)`.

**Main definitions**

- **Gröchenig Banach frames**: `PaperLib.NormedSpace.IsBanachFrameWithBounds`, `PaperLib.NormedSpace.IsBanachFrameWithBounds.analysisCLM`, `PaperLib.NormedSpace.IsBanachFrame`, `PaperLib.NormedSpace.IsTightBanachFrameWithBound`, `PaperLib.NormedSpace.IsTightBanachFrame`, `PaperLib.NormedSpace.IsNormalizedTightBanachFrame`, `PaperLib.NormedSpace.evalSeqLM`, `PaperLib.NormedSpace.AdmitsBanachFrame`, `PaperLib.NormedSpace.deleteSeqAt`, and `PaperLib.NormedSpace.IsExactBanachFrame`.
- **Canonical sequence space**: `PaperLib.NormedSpace.CanonicalSeqSpace`, `PaperLib.NormedSpace.CanonicalSeqSpace.toVec`, `PaperLib.NormedSpace.canonicalSeqToSeqLM`, and `PaperLib.NormedSpace.canonicalSeqLinearIsometryEquiv`.
- **Retro Banach frames**: `PaperLib.NormedSpace.IsRetroBanachFrameWithBounds`, `PaperLib.NormedSpace.IsRetroBanachFrame`, and `PaperLib.NormedSpace.AdmitsRetroBanachFrame`.
- **Pre-shrinking and shrinking Schauder frames**: `PaperLib.NormedSpace.IsPreShrinkingSchauderFrame` and `PaperLib.NormedSpace.IsShrinkingSchauderFrame`.

**Main results**

- `PaperLib.NormedSpace.isBKSpace_canonicalSeqSpace`, `PaperLib.NormedSpace.isNormalizedTightBanachFrame_canonicalSeqSpace`, `PaperLib.NormedSpace.IsBanachFrame.admitsBanachFrame`, `PaperLib.NormedSpace.admitsBanachFrame_iff_forall_eq_zero`, `PaperLib.NormedSpace.isExactBanachFrame_iff_exists_ne_zero`, `PaperLib.NormedSpace.IsSchauderFrame.eq_zero_of_forall_dual_eq_zero`, and `PaperLib.NormedSpace.IsSchauderFrame.admitsBanachFrame`: canonical sequence space isometry, totality characterization, and Schauder frame Banach frame existence.
- `PaperLib.NormedSpace.IsRetroBanachFrame.admitsRetroBanachFrame`, `PaperLib.NormedSpace.admitsRetroBanachFrame_iff_forall_dual_eq_zero`, `PaperLib.NormedSpace.admitsRetroBanachFrame_iff_dense_span`, `PaperLib.NormedSpace.admitsRetroBanachFrame_iff_topologicalClosure_span_eq_top`, and `PaperLib.NormedSpace.IsSchauderFrame.admitsRetroBanachFrame`: annihilator and Hahn–Banach density characterizations for retro Banach frames.
- `PaperLib.NormedSpace.IsShrinkingSchauderFrame.isPreShrinkingSchauderFrame`: shrinking Schauder frames are pre-shrinking.
- **Concrete sequence-space witnesses**: `PaperLib.NormedSpace.isNormalizedTightBanachFrame_lp_two`, `PaperLib.NormedSpace.isExactBanachFrame_lp_two`, `PaperLib.NormedSpace.isShrinkingSchauderFrame_lp_two`, `PaperLib.NormedSpace.isRetroBanachFrame_lp_two`, `PaperLib.NormedSpace.isUnconditionalSchauderFrame_lp_one`, `PaperLib.NormedSpace.isSchauderFrame_lp_one`, `PaperLib.NormedSpace.not_isPreShrinkingSchauderFrame_lp_one`, and their `ℝ`-specializations.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for Gröchenig Banach frames, tight and exact Banach frames, retro Banach frames on strong duals, and canonical sequence spaces. (98 declarations; Gröchenig 1991; Casazza, Han & Larson 1999; Alaifari & Grohs 2017)

**Sources**: [Christensen 2008](https://doi.org/10.1007/978-0-8176-4678-3), *Frames and Bases*; [Gröchenig 2001](https://doi.org/10.1007/978-1-4612-0003-1), *Foundations of Time-Frequency Analysis*; [Gröchenig 1991](https://doi.org/10.1007/bf01321715), *Describing functions: Atomic decompositions versus frames*; [Casazza, Han & Larson 1999](https://doi.org/10.1090/conm/247/03801), *Frames for Banach spaces*; [Alaifari & Grohs 2017](https://doi.org/10.1137/16m1071481), *Phase Retrieval In The General Setting Of Continuous Frames For Banach Spaces*


### Grunblum's Basis Criterion and Coordinate BK/AK-Spaces of Schauder Bases

`PaperLib.Analysis.Normed.BanachFrame.Grunblum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Normed/BanachFrame/Grunblum.lean) · 46 public theorems · 9 definitions · 763 lines

This module proves Grunblum's intrinsic partial-sum characterization of classical Schauder bases and constructs both the direct coordinate BK/AK-space embedding on `X` and the genuine sequence-subspace carrier `PaperLib.SchauderBasis.CoordSeqSpace B` associated with any `SchauderBasis 𝕜 X`.

**Main definitions**

- `PaperLib.SchauderBasis.ofGrunblum`: construction of a `SchauderBasis 𝕜 X` from Grunblum's partial-sum norm estimate and dense linear span.
- `PaperLib.SchauderBasis.coordToSeqLM`: linear coordinate map `X →ₗ[𝕜] (ℕ → 𝕜)` associated with a Schauder basis.
- `PaperLib.SchauderBasis.CoordSeqSpace`, `PaperLib.SchauderBasis.CoordSeqSpace.toVec`: genuine coordinate sequence space `M_B = range (coordToSeqLM B) ⊆ (ℕ → 𝕜)` with transported norm.
- `PaperLib.SchauderBasis.coordSeqLinearIsometryEquiv`: canonical linear isometry `X ≃ₗᵢ[𝕜] CoordSeqSpace B`.
- `PaperLib.SchauderBasis.coordSeqToSeqLM`, `PaperLib.SchauderBasis.coordSeqSchauderBasis`: forgetful sequence inclusion `CoordSeqSpace B →ₗ[𝕜] (ℕ → 𝕜)` and transported Schauder basis.

**Main results**

- **Grunblum's characterization of `SchauderBasis`**: `PaperLib.SchauderBasis.linearIndependent_of_grunblum`, `PaperLib.SchauderBasis.ne_zero`, `PaperLib.SchauderBasis.exists_partialSum_norm_le`, `PaperLib.SchauderBasis.topologicalClosure_span_range`, `PaperLib.SchauderBasis.coe_ofGrunblum`, `PaperLib.SchauderBasis.norm_proj_ofGrunblum_le`, `PaperLib.SchauderBasis.exists_eq_iff_grunblum`.
- **Canonical coordinate BK- and AK-spaces**: `PaperLib.SchauderBasis.coordToSeqLM_injective`, `PaperLib.SchauderBasis.isBKSpace_coordToSeqLM`, `PaperLib.SchauderBasis.isAKSpace_coordToSeqLM`, `PaperLib.SchauderBasis.coordSeqToSeqLM_injective`, `PaperLib.SchauderBasis.tendsto_norm_sum_coordSeqSpace`, `PaperLib.SchauderBasis.isBKSpace_coordSeqToSeqLM`, `PaperLib.SchauderBasis.isAKSpace_coordSeqToSeqLM`.
- **Hypothesis-sharpness witnesses on `C₀(ℕ, ℝ)`**: `PaperLib.SchauderBasis.not_exists_schauderBasis_c0_insert_zero`, `PaperLib.SchauderBasis.not_exists_schauderBasis_c0_shift`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for Grunblum's partial-sum criterion for Schauder bases and coordinate BK/AK-space embeddings. (46 declarations; Megginson 1998; Christensen 2003)

**Sources**: [Lindenstrauss & Tzafriri 1977](https://doi.org/10.1007/978-3-642-66557-8), *Classical Banach Spaces I*; [Albiac & Kalton 2016](https://doi.org/10.1007/978-3-319-31557-7), *Topics in Banach Space Theory*; [Megginson 1998](https://doi.org/10.1007/978-1-4612-0603-3), *An Introduction to Banach Space Theory*; [Christensen 2003](https://doi.org/10.1007/978-0-8176-8224-8), *An Introduction to Frames and Riesz Bases*


### Minimal Associated Sequence Space and Complemented Dilation of Schauder Frames

`PaperLib.Analysis.Normed.BanachFrame.MinimalSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Normed/BanachFrame/MinimalSpace.lean) · 77 public theorems · 14 definitions · 1,013 lines

This module develops the Casazza–Han–Larson minimal associated Banach sequence space $\mathcal{U}(f)$ (`PaperLib.NormedSpace.ConvergentSeriesSpace`) of a nonvanishing sequence `f : ℕ → E` in a normed or Banach space `E`, together with its BK/AK structure, canonical monotone `SchauderBasis`, bounded synthesis and analysis operators for a Schauder frame `(f, fDual)`, topological direct-sum complement $\mathcal{U}(f) = \Gamma(E) \oplus \ker \widetilde{\Theta}$, dilation recovery of `f` from the canonical unit vectors, and complemented embedding of any infinite-dimensional Banach space admitting a Schauder frame into a Banach space with a `SchauderBasis`.

**Main definitions**

- `PaperLib.NormedSpace.MemConvergentSeriesSeq`: predicate that `∑ i, γ i • f i` converges.
- `PaperLib.NormedSpace.convergentSeriesSubmodule`: linear subspace of convergent-series scalar sequences.
- `PaperLib.NormedSpace.ConvergentSeriesSpace`: minimal associated Banach sequence space $\mathcal{U}(f)$ under the supremum partial-sum norm.
- `PaperLib.NormedSpace.convergentSeriesToSeqLM`: canonical linear injection into `ℕ → 𝕜`.
- `PaperLib.NormedSpace.convergentSeriesUnitVec`: canonical unit vectors in $\mathcal{U}(f)$.
- `PaperLib.NormedSpace.convergentSeriesSchauderBasis`: monotone Schauder basis of $\mathcal{U}(f)$.
- `PaperLib.NormedSpace.seriesSynthesisCLM`: bounded synthesis operator $\widetilde{\Theta} : \mathcal{U}(f) \to E$.
- `PaperLib.NormedSpace.seriesAnalysisCLM`: bounded analysis operator $\Gamma : E \to \mathcal{U}(f)$.
- `PaperLib.NormedSpace.seriesAnalysisRangeEquiv`: continuous linear equivalence $E \simeq_L \Gamma(E)$.
- `PaperLib.NormedSpace.seriesRangeProjCLM`: continuous projection $V : \mathcal{U}(f) \to \Gamma(E)$.
- `PaperLib.NormedSpace.dupLpTwoVec`, `PaperLib.NormedSpace.dupLpTwoDual`: duplicated $\ell^2(\mathbb{N})$ frame witness with nontrivial synthesis kernel.

**Main results**

- `PaperLib.NormedSpace.norm_coord_le`: explicit coordinate bound in $\mathcal{U}(f)$.
- `PaperLib.NormedSpace.isBKSpace_convergentSeriesSpace`, `PaperLib.NormedSpace.instCompleteSpaceConvergentSeriesSpace`, `PaperLib.NormedSpace.isAKSpace_convergentSeriesSpace`: completeness, BK-space, and AK-space structure of $\mathcal{U}(f)$.
- `PaperLib.NormedSpace.opNorm_convergentSeriesSchauderBasis_proj_eq`, `PaperLib.NormedSpace.monotone_norm_convergentSeriesSchauderBasis_proj`: monotonicity and unit operator norms of the canonical basis projections on $\mathcal{U}(f)$.
- `PaperLib.NormedSpace.opNorm_seriesSynthesisCLM_le`, `PaperLib.NormedSpace.opNorm_seriesSynthesisCLM_eq`, `PaperLib.NormedSpace.norm_le_norm_seriesAnalysisCLM`, `PaperLib.NormedSpace.norm_seriesAnalysisCLM_le`: frame and synthesis norm bounds.
- `PaperLib.NormedSpace.seriesSynthesisCLM_comp_seriesAnalysisCLM`, `PaperLib.NormedSpace.isCompl_range_seriesAnalysisCLM_ker_seriesSynthesisCLM`: left inverse and topological direct-sum complement $\mathcal{U}(f) = \Gamma(E) \oplus \ker \widetilde{\Theta}$.
- `PaperLib.NormedSpace.seriesAnalysisRangeEquiv_symm_seriesRangeProjCLM_unitVec`: dilation recovery formula $\Gamma^{-1}(V(e_k)) = f_k$.
- `PaperLib.NormedSpace.IsSchauderFrame.exists_ne_zero_subseq`, `PaperLib.NormedSpace.IsSchauderFrame.exists_complemented_schauderBasis`: Casazza–Han–Larson complemented basis dilation for infinite-dimensional Banach spaces with a Schauder frame.
- `PaperLib.NormedSpace.not_memConvergentSeriesSeq_constOneSeq`, `PaperLib.NormedSpace.isSchauderFrame_dupLpTwo`, `PaperLib.NormedSpace.ker_seriesSynthesisCLM_dupLpTwo_ne_bot`: non-membership benchmark and nontrivial synthesis kernel witness.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for the Casazza–Han–Larson minimal associated Banach sequence space and complemented dilations of Schauder frames. (77 declarations; Casazza, Han & Larson 1999; Gröchenig 1991; Verma, Vashisht & Singh 2019)

**Sources**: [Christensen 2008](https://doi.org/10.1007/978-0-8176-4678-3), *Frames and Bases*; [Christensen 2003](https://doi.org/10.1007/978-0-8176-8224-8), *An Introduction to Frames and Riesz Bases*; [Casazza, Han & Larson 1999](https://doi.org/10.1090/conm/247/03801), *Frames for Banach spaces*; [Gröchenig 1991](https://doi.org/10.1007/bf01321715), *Describing functions: Atomic decompositions versus frames*; [Verma, Vashisht & Singh 2019](https://doi.org/10.3103/s1068362319030026), *On Excess of Retro Banach Frames*


