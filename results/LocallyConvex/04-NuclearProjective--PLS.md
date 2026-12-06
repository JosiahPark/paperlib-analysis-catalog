# Locally Convex — NuclearProjective – PLS

Area `PaperLib.Analysis.LocallyConvex` of DeepMind's PaperLib: 390 modules, 13,367 public theorems, 3,234 definitions. This file is part 4 of 7 (10 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `NuclearProjective` | 3 | Nuclear Projective Tensor Products: SCBS Stability |
| `NuclearSeparable` | 15 | Separability, Hilbert Seminorm Sequences, and Dual Compactness for Nuclear Spaces |
| `OpenMapping/DeWilde` | 15 | De Wilde's Closed Graph and Open Mapping Theorems and Separation Witnesses |
| `OpenMapping/NonmeagreRange` | 14 | Nonmeagre-Range Open Mapping Theorem for Webbed and Fréchet Spaces |
| `OpenMapping/Ptak` | 15 | Pták B-Completeness and the Pták Open Mapping Theorem |
| `OpenMapping/StrictWeb` | 19 | Strict De Wilde Webs, Permanence, and W. Robertson's Localization Theorem |
| `OpenMapping/Webbed` | 12 | De Wilde Completing Webs and Permanence of Webbed Spaces |
| `OperatorMeasureSaks` | 18 | Operator and Compact Radon-Measure Saks Spaces |
| `OrderedTVS` | 23 | Topologically Normal Cones and Klee's Open-Cone Decomposition in Ordered TVSs |
| `PLS` | 22 | DFS-Spaces, PLS-Spaces, and Tight Web Permanence |

### Nuclear Projective Tensor Products: SCBS Stability

`PaperLib.Analysis.LocallyConvex.NuclearProjective` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LocallyConvex/NuclearProjective.lean) · 3 public theorems · 0 definitions · 205 lines

This module establishes the Kızgut–Yurdakul stability theorem for the smallness up to a complemented Banach subspace property (`HasSCBS`) under completed projective tensor products `LocallyConvex.CompletedProjectiveTensor 𝕜 E F` with a nuclear Fréchet first factor `E` over `[RCLike 𝕜]`, together with a concrete nontrivial example on `EuclideanSpace 𝕜 (Fin 2) ⊗̂_π EuclideanSpace 𝕜 (Fin 2)`.

**Main declarations**

- `HasSCBS.completedProjectiveTensor_decomposition`: explicit 2-subspace topological complement `B ⊕ E₀` with `B` Banach on `LocallyConvex.CompletedProjectiveTensor 𝕜 E F` for any continuous factor seminorms and radius `ε > 0`.
- `HasSCBS.completedProjectiveTensor`: stability of `HasSCBS` under completed projective tensor products with a nuclear Fréchet factor.
- `hasSCBS_completedProjectiveTensor_euclideanSpace_fin_two`: nontriviality and `HasSCBS 𝕜` for `CompletedProjectiveTensor 𝕜 (EuclideanSpace 𝕜 (Fin 2)) (EuclideanSpace 𝕜 (Fin 2))`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for stability of smallness up to a complemented Banach subspace under completed projective tensor products with a nuclear Fréchet factor. (3 declarations; Jarchow 1981; Grothendieck 1955; Bellenot & Dubinsky 1982; Reinov 1982)

**Sources**: [Meise & Vogt 1997](https://doi.org/10.1093/oso/9780198514855.001.0001), *Introduction to Functional Analysis*; [Pietsch 1972](https://doi.org/10.1007/978-3-642-87665-3), *Nuclear Locally Convex Spaces*; [Jarchow 1981](https://doi.org/10.1007/978-3-322-90559-8), *Locally Convex Spaces*; [Grothendieck 1955](https://doi.org/10.1090/memo/0016), *Produits tensoriels topologiques et espaces nucléaires*; [Bellenot & Dubinsky 1982](https://doi.org/10.1090/s0002-9947-1982-0667161-4), *Fréchet spaces with nuclear Köthe quotients*; [Reinov 1982](https://doi.org/10.1002/mana.19821090112), *Approximation properties of order p and the existence of non-p-nuclear operators with p-nuclear second adjoints*


### Separability, Hilbert Seminorm Sequences, and Dual Compactness for Nuclear Spaces

`PaperLib.Analysis.LocallyConvex.NuclearSeparable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LocallyConvex/NuclearSeparable.lean) · 15 public theorems · 2 definitions · 771 lines

Properties of nuclear locally convex spaces and nuclear Fréchet spaces proved from local Banach completions `Seminorm.LocalCompletion`, Hilbert seminorms `Seminorm.IsHilbert`, and Banach-space nuclear operators `TauCeti.nuclearOperators`:

**Main definitions**

- `PaperLib.Seminorm.strongDualPrecompCLM`: continuous linear precomposition embedding `StrongDual ℝ p.LocalCompletion →L[ℝ] StrongDual ℝ E` for a continuous seminorm `p`.

**Main results**

- `PaperLib.IsNuclearSpace.separableSpace_localCompletion` and `PaperLib.IsNuclearSpace.secondCountableTopology_localCompletion`: every local Banach completion of a nuclear space over `[RCLike 𝕜]` is separable and second-countable.
- `PaperLib.IsNuclearSpace.secondCountableTopology_of_isFrechetSpace` and `PaperLib.IsNuclearSpace.separableSpace_of_isFrechetSpace`: every nuclear Fréchet space over `[RCLike 𝕜]` is second-countable and separable.
- `PaperLib.IsNuclearSpace.exists_monotone_hilbert_nuclear_seminorms_of_isFrechetSpace`: every nuclear Fréchet space admits a monotone generating sequence of Hilbert seminorms with nuclear linking maps.
- `PaperLib.Seminorm.exists_orthonormal_hilbertBasis_localCompletion`: Gram–Schmidt orthonormalization along a dense sequence constructs a countable Hilbert basis in the local Hilbert completion together with finite Parseval expansions up to the seminorm kernel.
- `PaperLib.LocallyConvex.precomp_mem_nuclearOperators`, `PaperLib.LocallyConvex.isCompactOperator_precomp_of_mem_nuclearOperators`, and `PaperLib.LocallyConvex.isCompact_closure_precomp_image_closedBall`: transpose functoriality for nuclear and compact operators on Banach-space strong duals.
- `PaperLib.Seminorm.strongDualPrecompCLM_apply`, `PaperLib.Seminorm.strongDualPrecompCLM_injective`, and `PaperLib.Seminorm.exists_mem_closedBall_strongDualPrecompCLM_eq`: injectivity and closed-ball lifting for the local dual precomposition map.
- `PaperLib.Seminorm.sum_rademacher_sq_eq_of_isHilbert`: Rademacher second-moment identity for real Hilbert seminorms.
- `PaperLib.LocallyConvex.isCompact_closure_precomp_id_closedBall_euclideanSpace_fin_two` and `PaperLib.LocallyConvex.not_isCompactOperator_precomp_id_lp_two`: positive and negative nontrivial witnesses.
- All declarations are proved under standard Lean axioms.

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Separability, Hilbert Seminorm Sequences, and Dual Compactness for Nuclear Spaces. (15 declarations; Grothendieck 1955; Pietsch 1972; Trèves 1967)

**Sources**: [Pietsch 1972](https://doi.org/10.1007/978-3-642-87665-3), *Nuclear Locally Convex Spaces*; Trèves 1967, *Topological vector spaces, distributions and kernels*; [Grothendieck 1955](https://doi.org/10.1090/memo/0016), *Produits tensoriels topologiques et espaces nucléaires*


### De Wilde's Closed Graph and Open Mapping Theorems and Separation Witnesses

`PaperLib.Analysis.LocallyConvex.OpenMapping.DeWilde` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LocallyConvex/OpenMapping/DeWilde.lean) · 15 public theorems · 1 definitions · 529 lines

This module proves De Wilde's closed graph theorem (both for first-countable Baire domains and for locally convex inductive limits of first-countable Baire domains) and De Wilde's open mapping theorem for webbed locally convex spaces, together with `TauCeti.finestLocallyConvexTopology` and nontrivial separation witnesses on $\mathbb{R}^2$ and $\ell^2(\mathbb{N}; \mathbb{R})$ separating Pták B-completeness, webbedness, near openness, and almost weak-$*$ closedness.

**Main declarations**

- `LinearMap.continuous_of_isClosed_graph_webbed`, `TauCeti.FinalLocallyConvexTopology.continuous_of_isClosed_graph_webbed`: De Wilde's closed graph theorem and its final locally convex inductive-limit form.
- `LinearMap.isOpenMap_of_webbedSpace`, `ContinuousLinearMap.isOpenMap_of_webbedSpace`: De Wilde's open mapping theorem for webbed locally convex spaces.
- `TauCeti.finestLocallyConvexTopology`, `TauCeti.finestLocallyConvexTopology_def`, `TauCeti.FinestLocallyConvexTopology.continuous`, `TauCeti.FinestLocallyConvexTopology.le`: the finest locally convex real vector topology.
- `separation_ptak_webbed_euclideanSpace_fin_two`, `exists_isNearlyOpen_euclideanSpace`, `exists_not_isNearlyOpen_lp_two`, `exists_isAlmostWeakStarClosed_euclideanSpace`, `exists_not_isAlmostWeakStarClosed_euclideanSpace`, `nontrivial_t2_locallyConvex_finest_lp_two`, `not_ptakSpace_finestLocallyConvex_lp_two`, `not_webbedSpace_finestLocallyConvex_lp_two`: separation witnesses on $\mathbb{R}^2$ and $\ell^2(\mathbb{N}; \mathbb{R})$.

**Literature-linked results**

- *theorem, close match* — Proves De Wilde's closed graph and open mapping theorems for webbed spaces, extends to inductive limits, and separates Pták from webbed spaces. (15 declarations; Köthe 1979; Pérez Carreras & Bonet 1987; Robertson 1972; Kalton 1971)

**Sources**: [Jarchow 1981](https://doi.org/10.1007/978-3-322-90559-8), *Locally Convex Spaces*; [Schaefer & Wolff 1999](https://doi.org/10.1007/978-1-4612-1468-7), *Topological Vector Spaces*; [Köthe 1979](https://doi.org/10.1007/978-1-4684-9409-9), *Topological Vector Spaces II*; [Pérez Carreras & Bonet 1987](https://doi.org/10.1016/s0304-0208(08)x7089-6), *Barrelled Locally Convex Spaces*; [Robertson 1972](https://doi.org/10.1112/plms/s3-24.4.692), *On the Closed Graph Theorem and Spaces with Webs*; [Kalton 1971](https://doi.org/10.1017/s0305004100050039), *Some forms of the closed graph theorem*


### Nonmeagre-Range Open Mapping Theorem for Webbed and Fréchet Spaces

`PaperLib.Analysis.LocallyConvex.OpenMapping.NonmeagreRange` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LocallyConvex/OpenMapping/NonmeagreRange.lean) · 14 public theorems · 0 definitions · 393 lines

This module proves the nonmeagre-range open mapping theorem (generalizing Rudin's open mapping theorem to webbed locally convex domains and specializing to Fréchet domains): any continuous $\mathbb{K}$-linear map $S \colon E \to F$ from a webbed (in particular, Fréchet) locally convex space $E$ into a Hausdorff first-countable topological vector space $F$ over $\mathbb{K} \in \{\mathbb{R}, \mathbb{C}\}$ whose range is nonmeagre in $F$ is automatically surjective and an open mapping (and forces $F$ to be a Baire space). In particular, the range of any such continuous linear map is either all of $F$ or meagre in $F$.

**Main declarations**

- `baireSpace_of_not_isMeagre_univ`: a real topological vector space that is nonmeagre in itself is a Baire space.
- `IsFrechetSpace.webbedSpace`: every Fréchet space over $\mathbb{K} \in \{\mathbb{R}, \mathbb{C}\}$ is webbed.
- `LinearMap.surjective_of_not_isMeagre_range_webbed`, `LinearMap.isOpenMap_of_not_isMeagre_range_webbed`, `ContinuousLinearMap.surjective_of_not_isMeagre_range_webbed`, `ContinuousLinearMap.isOpenMap_of_not_isMeagre_range_webbed`, `ContinuousLinearMap.range_eq_top_or_isMeagre_webbed`: nonmeagre-range surjectivity, openness, and surjective-or-meagre dichotomy for webbed domains.
- `LinearMap.surjective_of_not_isMeagre_range_frechet`, `LinearMap.isOpenMap_of_not_isMeagre_range_frechet`, `ContinuousLinearMap.surjective_of_not_isMeagre_range_frechet`, `ContinuousLinearMap.isOpenMap_of_not_isMeagre_range_frechet`, `ContinuousLinearMap.range_eq_top_or_isMeagre_frechet`: Fréchet-domain specializations.
- `exists_not_isMeagre_range_surjective_isOpenMap_frechet`, `exists_isMeagre_range_not_surjective_frechet`: nontrivial positive and sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Proves Baire criteria from non-meagreness and establishes surjectivity and openness for continuous linear maps with nonmeagre range into webbed or Fréchet targets. (14 declarations; Jarchow 1981; Brezis 2010; Pettis 1950; Brown 1971)

**Sources**: [Schaefer 1971](https://doi.org/10.1007/978-1-4684-9928-5), *Topological Vector Spaces*; [Conway 1985](https://doi.org/10.1007/978-1-4757-3828-5), *A Course in Functional Analysis*; [Jarchow 1981](https://doi.org/10.1007/978-3-322-90559-8), *Locally Convex Spaces*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Pettis 1950](https://doi.org/10.2307/1969471), *On Continuity and Openness of Homomorphisms in Topological Groups*; [Brown 1971](https://doi.org/10.2140/pjm.1971.38.25), *Note on the open mapping theorem*; [Robertson 1972](https://doi.org/10.1112/plms/s3-24.4.692), *On the Closed Graph Theorem and Spaces with Webs*; [Pták 1958](https://doi.org/10.24033/bsmf.1498), *Completeness and the open mapping theorem*


### Pták B-Completeness and the Pták Open Mapping Theorem

`PaperLib.Analysis.LocallyConvex.OpenMapping.Ptak` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LocallyConvex/OpenMapping/Ptak.lean) · 15 public theorems · 5 definitions · 427 lines

This module formalizes nearly open linear maps, almost weak-$*$ closed subsets of the continuous dual, Pták (B-complete) topological vector spaces, the general topological vector space Banach--Alaoglu compactness theorem for polars of $0$-neighborhoods, quotient permanence of Pták spaces, and Pták's open mapping theorem (both in nearly open and barrelled-target forms).

**Main declarations**

- `LinearMap.IsNearlyOpen`, `LinearMap.isNearlyOpen_iff_of_surjective`, `LinearMap.IsNearlyOpen.of_isOpenMap`: nearly open linear maps and characterizations.
- `StrongDual.IsAlmostWeakStarClosed`, `StrongDual.IsAlmostWeakStarClosed.of_isClosed`, `PtakSpace`, `ptakSpace_iff`: almost $\sigma(E', E)$-closed dual subsets and Pták B-complete spaces.
- `WeakDual.isCompact_polar_of_mem_nhds`: general topological vector space Banach--Alaoglu compactness of polars of $0$-neighborhoods.
- `LinearMap.isNearlyOpen_of_barrelledSpace`, `PtakSpace.quotient`: barrelled near-openness and quotient permanence of Pták spaces.
- `LinearMap.isOpenMap_of_isNearlyOpen`, `ContinuousLinearMap.isOpenMap_of_isNearlyOpen`, `LinearMap.isOpenMap_of_barrelledSpace`, `ContinuousLinearMap.isOpenMap_ptak`: Pták's open mapping theorem in nearly open and barrelled-target forms.

**Literature-linked results**

- *theorem, close match* — Proves Krein-Šmulian/Banach-Dieudonné characterizations, openness of nearly open closed maps onto Pták spaces, and Pták's closed graph theorem. (15 declarations; Pták 1953; Pták 1958; Husain 1965; Robertson & Robertson 1956)

**Sources**: [Schaefer 1971](https://doi.org/10.1007/978-1-4684-9928-5), *Topological Vector Spaces*; [Kelley, Namioka, Donoghue et al. 1963](https://doi.org/10.1007/978-3-662-41914-4), *Linear Topological Spaces*; [Pták 1953](https://doi.org/10.21136/cmj.1953.100088), *On complete topological linear spaces*; [Pták 1958](https://doi.org/10.24033/bsmf.1498), *Completeness and the open mapping theorem*; [Husain 1965](https://doi.org/10.1007/978-3-322-96210-2), *The Open Mapping and Closed Graph Theorems in Topological Vector Spaces*; [Robertson & Robertson 1956](https://doi.org/10.1017/s2040618500033372), *On The Closed Graph Theorem*; [Mahowald 1961](https://doi.org/10.1112/jlms/s1-36.1.108), *Barrelled Spaces and the Closed Graph Theorem*; [Pták 1974](https://doi.org/10.21136/cmj.1974.101265), *A quantitative refinement of the closed graph theorem*


### Strict De Wilde Webs, Permanence, and W. Robertson's Localization Theorem

`PaperLib.Analysis.LocallyConvex.OpenMapping.StrictWeb` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LocallyConvex/OpenMapping/StrictWeb.lean) · 19 public theorems · 7 definitions · 594 lines

This module defines strict absolutely convex De Wilde webs (`LocallyConvex.StrictWeb`) and strictly webbed topological vector spaces (`LocallyConvex.StrictlyWebbedSpace`), establishes permanence under complete countably seminormed (Fréchet and Banach) spaces, closed subspaces, continuous linear surjections, and countable unions of continuous linear images, proves topological compatibility of strict strands, and proves W. Robertson's localization theorem for linear maps with closed graph from first-countable Baire spaces into strictly webbed spaces.

**Main declarations**

- `LocallyConvex.StrictWeb`, `LocallyConvex.StrictWeb.strand`, `LocallyConvex.StrictWeb.strand_apply`, `LocallyConvex.StrictWeb.strand_succ_subset`, `LocallyConvex.StrictlyWebbedSpace`, `LocallyConvex.strictlyWebbedSpace_iff`, `LocallyConvex.StrictlyWebbedSpace.webbedSpace`: strict completing webs and strictly webbed spaces.
- `LocallyConvex.StrictWeb.ofCountableSeminorms`, `LocallyConvex.StrictWeb.ofCountableSeminorms_sets`, `LocallyConvex.StrictlyWebbedSpace.of_complete_firstCountable_polynormable`, `LocallyConvex.StrictlyWebbedSpace.of_isFrechetSpace`, `LocallyConvex.StrictlyWebbedSpace.of_normed_complete`: strict webs on Fréchet and Banach spaces.
- `LocallyConvex.StrictWeb.comapSubmodule`, `LocallyConvex.StrictWeb.comapSubmodule_sets`, `LocallyConvex.StrictlyWebbedSpace.submodule_of_isClosed`, `LocallyConvex.StrictWeb.mapSurjective`, `LocallyConvex.StrictWeb.mapSurjective_sets`, `LocallyConvex.StrictlyWebbedSpace.of_continuous_surjective`, `LocallyConvex.StrictWeb.ofCountableUnion`, `LocallyConvex.StrictWeb.ofCountableUnion_sets`, `LocallyConvex.StrictlyWebbedSpace.of_iUnion_range_eq_univ`: permanence of strict webs.
- `LocallyConvex.StrictWeb.exists_smul_strand_subset_nhds`, `LocallyConvex.StrictWeb.exists_strand_preimage_mem_nhds`, `LocallyConvex.StrictWeb.exists_strand_image_subset_smul`: topological compatibility and W. Robertson's localization theorem.
- `LocallyConvex.strictlyWebbedSpace_euclideanSpace_fin_two`, `LocallyConvex.not_strictlyWebbedSpace_finestLocallyConvex_lp_two`: nontrivial positive and negative witnesses.

**Literature-linked results**

- *theorem, close match* — Proves every strict web is completing, stability under closed subspaces/products/unions, and Robertson's localization theorem inside strict webs. (19 declarations; Köthe 1979; Robertson 1972; Pérez Carreras & Bonet 1987; Kalton 1971)

**Sources**: [Jarchow 1981](https://doi.org/10.1007/978-3-322-90559-8), *Locally Convex Spaces*; [Schaefer & Wolff 1999](https://doi.org/10.1007/978-1-4612-1468-7), *Topological Vector Spaces*; [Köthe 1979](https://doi.org/10.1007/978-1-4684-9409-9), *Topological Vector Spaces II*; [Robertson 1972](https://doi.org/10.1112/plms/s3-24.4.692), *On the Closed Graph Theorem and Spaces with Webs*; [Pérez Carreras & Bonet 1987](https://doi.org/10.1016/s0304-0208(08)x7089-6), *Barrelled Locally Convex Spaces*; [Kalton 1971](https://doi.org/10.1017/s0305004100050039), *Some forms of the closed graph theorem*


### De Wilde Completing Webs and Permanence of Webbed Spaces

`PaperLib.Analysis.LocallyConvex.OpenMapping.Webbed` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LocallyConvex/OpenMapping/Webbed.lean) · 12 public theorems · 7 definitions · 345 lines

This module defines absolutely convex completing webs (`CompletingWeb`), strands along index sequences, and webbed topological vector spaces (`WebbedSpace`), and establishes permanence of webbedness under complete first-countable polynormable (Fréchet) spaces, closed subspaces, continuous linear surjections, countable unions of continuous linear images, and countable locally convex inductive limits.

**Main declarations**

- `CompletingWeb`, `CompletingWeb.strand`, `CompletingWeb.strand_apply`, `CompletingWeb.strand_succ_subset`, `WebbedSpace`, `webbedSpace_iff`: absolutely convex completing webs, nested strands, and webbed spaces.
- `CompletingWeb.ofCountableSeminorms`, `CompletingWeb.ofCountableSeminorms_sets`, `WebbedSpace.of_complete_firstCountable_polynormable`: completing webs on complete first-countable polynormable (Fréchet) spaces.
- `CompletingWeb.comapSubmodule`, `CompletingWeb.comapSubmodule_sets`, `WebbedSpace.submodule_of_isClosed`: closed-subspace permanence of webbed spaces.
- `CompletingWeb.mapSurjective`, `CompletingWeb.mapSurjective_sets`, `WebbedSpace.of_continuous_surjective`: continuous-surjection permanence of webbed spaces.
- `CompletingWeb.ofCountableUnion`, `CompletingWeb.ofCountableUnion_sets`, `WebbedSpace.of_iUnion_range_eq_univ`, `TauCeti.FinalLocallyConvexTopology.webbedSpace_nat`: countable-union and countable locally convex inductive-limit permanence of webbed spaces.

**Literature-linked results**

- *theorem, close match* — Proves Fréchet and complete polynormable spaces are webbed and verifies closure of webbed spaces under closed subspaces, quotients, and inductive unions. (12 declarations; Köthe 1979; Pérez Carreras & Bonet 1987; Robertson 1972; Kalton 1971)

**Sources**: [Jarchow 1981](https://doi.org/10.1007/978-3-322-90559-8), *Locally Convex Spaces*; [Meise & Vogt 1997](https://doi.org/10.1093/oso/9780198514855.001.0001), *Introduction to Functional Analysis*; [Köthe 1979](https://doi.org/10.1007/978-1-4684-9409-9), *Topological Vector Spaces II*; [Pérez Carreras & Bonet 1987](https://doi.org/10.1016/s0304-0208(08)x7089-6), *Barrelled Locally Convex Spaces*; [Robertson 1972](https://doi.org/10.1112/plms/s3-24.4.692), *On the Closed Graph Theorem and Spaces with Webs*; [Kalton 1971](https://doi.org/10.1017/s0305004100050039), *Some forms of the closed graph theorem*


### Operator and Compact Radon-Measure Saks Spaces

`PaperLib.Analysis.LocallyConvex.OperatorMeasureSaks` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LocallyConvex/OperatorMeasureSaks.lean) · 18 public theorems · 7 definitions · 1,117 lines

We construct and analyze three canonical operator and measure-theoretic classes of Saks spaces over `𝕜` (`[RCLike 𝕜]`) or `ℝ`, establishing completeness, semi-reflexivity, submixed coincidence (`γ_s = γ`), mixed-topology identifications, and C-sequentiality:

1. **Strong operator topology Saks spaces `(ℒ(X; Y), ‖·‖, τ_sot)`**: completeness of the mixed space, compactness of the closed unit ball, `γ_s = γ`, and semi-reflexivity when `Y` is finite-dimensional, and C-sequentiality when `X` is separable.
2. **Symmetric strong operator topology Saks spaces `(ℒ(H), ‖·‖, τ_{sot*})`**: completeness, C-sequentiality for separable Hilbert spaces `H`, isometric predual identification `ℒ(H) ≃ₗᵢ[𝕜] StrongDual 𝕜 S₁(H)` via the trace-class pairing, and semi-reflexivity for every Hilbert space `H`.
3. **Compact Radon signed-measure Saks spaces `(RadonSignedMeasure K, ‖·‖, σ(M_t(K), C(K)))`**: transport of the weak\* Saks structure along the signed Riesz–Markov isometric isomorphism for compact metric spaces `K`, yielding compactness of the unit ball, completeness, semi-reflexivity, `γ_s = γ`, compact-convergence identification, and C-sequentiality.

**Main declarations**

- `LocallyConvex.sotSaks`, `LocallyConvex.completeSpace_sotSaks_mixed`, `LocallyConvex.isCompact_closedBall_sotSaks`, `LocallyConvex.submixedTopology_eq_mixedTopology_sotSaks`, `LocallyConvex.isSemiReflexive_sotSaks_mixed`, `LocallyConvex.isCSequential_sotSaks_mixed`.
- `LocallyConvex.sotStarSaks`, `LocallyConvex.completeSpace_sotStarSaks_mixed`, `LocallyConvex.isCSequential_sotStarSaks_mixed`, `LocallyConvex.traceClassDualEquiv`, `LocallyConvex.isSemiReflexive_sotStarSaks_mixed`.
- `LocallyConvex.radonMeasureSaks`, `LocallyConvex.isCompact_closedBall_radonMeasureSaks`, `LocallyConvex.completeSpace_radonMeasureSaks_mixed`, `LocallyConvex.isSemiReflexive_radonMeasureSaks_mixed`, `LocallyConvex.submixedTopology_eq_mixedTopology_radonMeasureSaks`, `LocallyConvex.mixedTopology_radonMeasureSaks_eq_compactConvergence`, `LocallyConvex.isCSequential_radonMeasureSaks_mixed`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for strong operator, strong-star operator, and compact Radon-measure Saks spaces, completeness, semi-reflexivity, and trace-class duality. (18 declarations; Wiweger 1961; Orlicz 1955; Buck 1958; Chilana 1973)

**Sources**: [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Jarchow 1981](https://doi.org/10.1007/978-3-322-90559-8), *Locally Convex Spaces*; [Wiweger 1961](https://doi.org/10.4064/sm-20-1-47-68), *Linear spaces with mixed topology*; [Orlicz 1955](https://doi.org/10.4064/sm-15-1-1-25), *Linear operations in Saks spaces (II)*; [Buck 1958](https://doi.org/10.1307/mmj/1028998054), *Bounded continuous functions on a locally compact space.*; [Chilana 1973](https://doi.org/10.2140/pjm.1973.48.29), *The space of bounded sequences with the mixed topology*


### Topologically Normal Cones and Klee's Open-Cone Decomposition in Ordered TVSs

`PaperLib.Analysis.LocallyConvex.OrderedTVS` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LocallyConvex/OrderedTVS.lean) · 23 public theorems · 3 definitions · 837 lines

This module develops foundational topological vector space theory for ordered real vector spaces (following Aliprantis and Tourky, *Cones and Duality*, Sections 2.2–2.3) under standard Lean axioms:

- **Order-convex (full) sets and full hulls**: `IsFullSet` and `fullHull`, together with order-interval containment, idempotence, and preservation of balancedness and convexity.
- **Topologically normal cones**: `IsTopNormalCone`, the existence of a neighborhood basis at `0` consisting of balanced full sets, equivalence with norm normality `IsNormalCone` on ordered real seminormed spaces, von Neumann boundedness of order intervals, Hausdorff order-limit uniqueness and the Archimedean property for antitone nets converging to `0`, and strong convergence of weakly null antitone nets in locally convex spaces.
- **Klee's open-cone decomposition theorem**: in an ordered real Fréchet space with a closed generating cone, `(U ∩ X_+) - (U ∩ X_+)` is a neighborhood of `0` for every neighborhood `U` of `0`.

**Main declarations**

- `LocallyConvex.IsFullSet`, `LocallyConvex.isFullSet_def`, `LocallyConvex.isFullSet_iff`, `LocallyConvex.fullHull`, `LocallyConvex.fullHull_def`, `LocallyConvex.mem_fullHull_iff`, `LocallyConvex.isFullSet_fullHull`, `LocallyConvex.subset_fullHull`, `LocallyConvex.IsFullSet.fullHull_eq`, `LocallyConvex.IsFullSet.Icc_subset`, `LocallyConvex.fullHull_balanced`, `LocallyConvex.fullHull_convex`: order-convex sets and full hulls.
- `LocallyConvex.IsTopNormalCone`, `LocallyConvex.isTopNormalCone_def`, `LocallyConvex.isTopNormalCone_iff`, `LocallyConvex.IsTopNormalCone.exists_balanced_isFullSet_nhds`, `LocallyConvex.isTopNormalCone_iff_isNormalCone`: topologically normal cones, balanced full neighborhood bases, and equivalence with norm normality.
- `Bornology.IsVonNBounded.Icc_of_isTopNormalCone`, `Bornology.IsVonNBounded.of_orderBounded_of_isTopNormalCone`: von Neumann boundedness of order intervals and order-bounded sets.
- `LocallyConvex.IsTopNormalCone.eq_zero_of_nonneg_le_antitone_tendsto`, `LocallyConvex.IsTopNormalCone.isGLB_zero_of_antitone_tendsto`, `LocallyConvex.IsTopNormalCone.archimedean`, `LocallyConvex.IsTopNormalCone.tendsto_nhds_of_antitone_tendsto_toWeakSpace`: order-limit uniqueness, Archimedean property, and Dini-type weak-to-strong convergence of antitone nets.
- `IsFrechetSpace.nhds_zero_sub_nonneg_of_isClosed_isGeneratingCone`: Klee's open-cone decomposition theorem in ordered real Fréchet spaces.
- `LocallyConvex.isTopNormalCone_real`, `LocallyConvex.exists_partialOrder_not_isTopNormalCone_prod_real`: positive and negative separation witnesses on `ℝ` and `ℝ × ℝ`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for order-convex full sets, full hulls, topologically normal cones, and Klee's open-cone decomposition in ordered real topological vector spaces. (23 declarations; Klee 1955; Aliprantis & Burkinshaw 2006; Fremlin 1974)

**Sources**: [Aliprantis & Tourky 2007](https://doi.org/10.1090/gsm/084), *Cones and Duality*; [Schaefer 1971](https://doi.org/10.1007/978-1-4684-9928-5), *Topological Vector Spaces*; [Klee 1955](https://doi.org/10.1090/s0002-9939-1955-0068113-7), *Separation Properties of Convex Cones*; [Aliprantis & Burkinshaw 2006](https://doi.org/10.1007/978-1-4020-5008-4), *Positive Operators*; [Fremlin 1974](https://doi.org/10.1017/cbo9780511897207), *Topological Riesz Spaces and Measure Theory*


### DFS-Spaces, PLS-Spaces, and Tight Web Permanence

`PaperLib.Analysis.LocallyConvex.PLS` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LocallyConvex/PLS.lean) · 22 public theorems · 5 definitions · 1,496 lines

This module formalizes normed-space and Fréchet-space tight Robertson webs, **DFS-spaces** (Silva spaces / duals of Fréchet–Schwartz spaces, defined as Hausdorff countable locally convex inductive limits of sequences of real Banach spaces with compact connecting operators; `[Sil]`, `[Kom, Sec. 4]`, `[Dom, Sec. 1]`), and **PLS-spaces** (projective limits of countable spectra of DFS-spaces, characterized as closed linear subspaces of countable products of Hausdorff locally convex DFS-spaces; `[Dom, Def. 1.1, p. 52]`), together with their completeness, convenience, tight Robertson webs, and sequential webs.

**Main declarations**

- `PaperLib.RobertsonWeb.ofNormedSpace`, `PaperLib.RobertsonWeb.ofNormedSpace_sets`, `PaperLib.RobertsonWeb.ofNormedSpace_isOrdered_and_isTight`, `PaperLib.RobertsonWeb.ofNormedSpace_isSequential`: the canonical dyadic closed-ball Robertson web on a real normed space, which is ordered and sequential, and tight when complete.
- `PaperLib.exists_layer_indep_tight_robertsonWeb_of_frechet`: layer-independent tight Robertson webs on Fréchet spaces.
- `PaperLib.IsDFSSpace`, `PaperLib.isDFSSpace_iff`, `PaperLib.IsDFSSpace.isTopologicalAddGroup`, `PaperLib.IsDFSSpace.continuousSMul`, `PaperLib.IsDFSSpace.locallyConvexSpace`, `PaperLib.IsDFSSpace.completeSpace`, `PaperLib.IsDFSSpace.convenientSpace`, `PaperLib.IsDFSSpace.exists_tight_robertsonWeb`, `PaperLib.IsDFSSpace.hasSequentialWeb`, `PaperLib.IsDFSSpace.isPLSSpace`: DFS-spaces and their completeness, convenience, ordered tight webs, sequential webs (via Silva step-lifting and sequentially retractive inductive limits), and inclusion in PLS-spaces.
- `PaperLib.IsPLSSpace`, `PaperLib.isPLSSpace_iff`, `PaperLib.IsPLSSpace.completeSpace`, `PaperLib.IsPLSSpace.convenientSpace`, `PaperLib.IsPLSSpace.exists_tight_robertsonWeb`, `PaperLib.IsPLSSpace.hasSequentialWeb_of_hasMackeyConvergenceCondition`: PLS-spaces, their completeness, convenience, ordered tight Robertson webs, and sequential webs under the Mackey convergence condition.
- `PaperLib.isDFSSpace_real`, `PaperLib.isPLSSpace_pi_nat_real`, `PaperLib.isDFSSpace_finsupp_nat_real`, `PaperLib.isPLSSpace_finsupp_nat_real`: finite-dimensional and infinite-dimensional non-metrizable witnesses on `ℝ`, `ℕ → ℝ`, and `ℕ →₀ ℝ`.

**Literature-linked results**

- *theorem, close match* — Theorems for normed-space and Fréchet-space tight Robertson webs, completeness, convenience, ordered tight webs, and sequential webs on DFS-spaces and PLS-spaces, together with concrete witnesses on ℝ, ℕ → ℝ, and ℕ →₀ ℝ. (22 declarations; Domański 2004; Bonet & Domański 2007; Komatsu 1967; Frerick, Kunkle & Wengenroth 2003)

**Sources**: [Wengenroth 2003](https://doi.org/10.1007/b80165), *Derived Functors in Functional Analysis*; [Kąkol, Kubiś & López-Pellicer 2011](https://doi.org/10.1007/978-1-4614-0529-0), *Descriptive Topology in Selected Topics of Functional Analysis*; [Domański 2004](https://doi.org/10.4064/bc64-0-5), *Classical PLS-spaces: spaces of distributions, real analytic functions and their relatives*; [Bonet & Domański 2007](https://doi.org/10.1016/j.aim.2007.07.010), *The splitting of exact sequences of PLS-spaces and smooth dependence of solutions of linear partial differential equations*; [Komatsu 1967](https://doi.org/10.2969/jmsj/01930366), *Projective and injective limits of weakly compact sequences of locally convex spaces*; [Frerick, Kunkle & Wengenroth 2003](https://doi.org/10.4064/sm158-2-2), *The projective limit functor for spectra of webbed spaces*


