# Frame Retrieval

Area `PaperLib.Analysis.FrameRetrieval` of DeepMind's PaperLib: 11 modules, 228 public theorems, 78 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 104 | Finite-Dimensional Frame Retrieval: Phase, Sign, Conjugate Phase, and Matrix Recovery |
| `GroupFourierRecovery` | 4 | General Finite-Group Fourier Matrix Recovery |
| `GroupFrame` | 50 | Group Frames, Conjugation Representations, Hierarchy, and Regular Obstruction |
| `GroupZariski` | 11 | Openness, Real-Polynomial Zariski Openness, and Full Measure for Group Frames |
| `Openness` | 4 | Topological Openness of Finite-Dimensional Frame Retrieval Loci |
| `ProjectiveLift` | 8 | Projective Unitary Representations and Finite Central-Extension Lifts |
| `SixPlanesRetrieval` | 6 | Six 2-Planes in `ℝ⁴` Performing Subspace Phase Retrieval |
| `SubspaceDimensionBounds` | 6 | Dimension Bounds for Real Subspace Phase Retrieval |
| `SubspaceDimensionExistence` | 6 | Subspace Phase Retrieval Existence and Minimal Counts |
| `SubspacePhaseRetrieval` | 21 | Subspace Phase Retrieval in Inner Product Spaces |
| `ZariskiMeasure` | 8 | Real-Polynomial Zariski Openness and Full Lebesgue Measure for Frame Retrieval |

### Finite-Dimensional Frame Retrieval: Phase, Sign, Conjugate Phase, and Matrix Recovery

`PaperLib.Analysis.FrameRetrieval.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FrameRetrieval/Basic.lean) · 104 public theorems · 14 definitions · 1,064 lines

Core theory of frame retrieval in real and complex inner product spaces: phase equivalence (`InnerProductSpace.phaseSetoid`), entrywise conjugation (`InnerProductSpace.entrywiseConj`), real-to-complex embedding (`InnerProductSpace.ofRealVec`), outer products (`InnerProductSpace.outerProduct`), quotient modulus map (`InnerProductSpace.modulusQuotientMap`), retrieval predicates (`PaperLib.InnerProductSpace.DoesPhaseRetrieval`, `InnerProductSpace.DoesSignRetrieval`, `InnerProductSpace.DoesConjugatePhaseRetrieval`, `InnerProductSpace.DoesMatrixRecovery`, `InnerProductSpace.HasComplementProperty`), the retrieval hierarchy and Balan–Casazza–Edidin complement-property characterization, full-spark sufficiency, submatrix determinant characterizations, and concrete finite-dimensional separation witnesses.

**Main declarations**

- Operators & predicates: `InnerProductSpace.phaseSetoid`, `InnerProductSpace.entrywiseConj`, `InnerProductSpace.ofRealVec`, `InnerProductSpace.outerProduct`, `InnerProductSpace.modulusQuotientMap`, `PaperLib.InnerProductSpace.DoesPhaseRetrieval`, `InnerProductSpace.DoesSignRetrieval`, `InnerProductSpace.DoesConjugatePhaseRetrieval`, `InnerProductSpace.DoesMatrixRecovery`, `InnerProductSpace.HasComplementProperty`.
- Hierarchy & spark: `InnerProductSpace.DoesMatrixRecovery.doesPhaseRetrieval`, `InnerProductSpace.DoesPhaseRetrieval.hasComplementProperty`, `InnerProductSpace.doesSignRetrieval_iff_hasComplementProperty`, `InnerProductSpace.DoesConjugatePhaseRetrieval.doesSignRetrieval_ofRealVec`, `InnerProductSpace.not_doesPhaseRetrieval_ofRealVec`, `InnerProductSpace.doesSignRetrieval_of_isFullSpark`, `Matrix.IsFullSpark.doesSignRetrieval_frameCol`.
- Submatrix determinants & witnesses: `InnerProductSpace.outerProdMatrix`, `InnerProductSpace.doesMatrixRecovery_iff_exists_det_ne_zero`, `InnerProductSpace.spanFinsetSubmatrix`, `InnerProductSpace.span_finset_eq_top_iff`, `InnerProductSpace.finTwoSignRetrievalWitness`, `InnerProductSpace.finTwoMatrixRecoveryWitness`, `InnerProductSpace.not_doesPhaseRetrieval_orthonormalBasis`.

**Literature-linked results**

- *theorem, close match* — Formalizes unimodular phase equivalence, entrywise conjugation, canonical real-to-complex Euclidean embeddings, rank-one outer products, and quotient modulus measurement maps. (57 declarations; Balan, Casazza & Edidin 2005; Waldron 2018)
- *theorem, exact match* — Establishes the Balan-Casazza-Edidin complement-property characterization of real sign retrieval, necessity for complex phase retrieval, and sufficiency of full-spark frames. (12 declarations; Balan, Casazza & Edidin 2005; Bandeira, Cahill, Mixon & Nelson 2013)
- *theorem, close match* — Develops phase, sign, conjugate-phase, and Hermitian matrix recovery predicates, outer-product determinant criteria, and finite-dimensional separation witnesses. (35 declarations; Wang & Xu 2019; Bandeira, Cahill, Mixon & Nelson 2013)

**Sources**: [Christensen 2016](https://doi.org/10.1007/978-3-319-25613-9), *An Introduction to Frames and Riesz Bases*; [Foucart & Rauhut 2013](https://doi.org/10.1007/978-0-8176-4948-7), *A Mathematical Introduction to Compressive Sensing*; [Balan, Casazza & Edidin 2005](https://doi.org/10.1016/j.acha.2005.07.001), *On signal reconstruction without phase*; [Waldron 2018](https://doi.org/10.1007/978-0-8176-4815-2), *An Introduction to Finite Tight Frames*; [Bandeira, Cahill, Mixon & Nelson 2013](https://doi.org/10.1016/j.acha.2013.10.002), *Saving phase: Injectivity and stability for phase retrieval*; [Wang & Xu 2019](https://doi.org/10.1016/j.acha.2017.09.003), *Generalized phase retrieval: Measurement number, matrix recovery and beyond*


### General Finite-Group Fourier Matrix Recovery

`PaperLib.Analysis.FrameRetrieval.GroupFourierRecovery` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FrameRetrieval/GroupFourierRecovery.lean) · 4 public theorems · 0 definitions · 274 lines

Operator-valued group Fourier recovery for unitary representations decomposed into left multiplication blocks over pairwise inequivalent irreducible representations of a finite group: the exact block recovery identity `B̂_i * Â_iᴴ = |G|⁻¹ * d_i • M_{F̂(ρ_i)}` (with `F(g) = ⟪ϱ(g) A, B⟫_ℂ`), the right-multiplication injectivity criterion for injectivity of the analysis map and cyclicity, and the Fourier inversion reconstruction identity.

**Main declarations**

- `Representation.block_mul_conjTranspose_eq_fourierTransform`
- `Representation.injective_analysisMap_groupFrame_iff_forall_injective_mul_conjTranspose`
- `Representation.isCyclicVector_iff_forall_injective_mul_conjTranspose`
- `Representation.analysisMap_groupFrame_eq_sum_trace_fourierTransform`

**Literature-linked results**

- *theorem, close match* — Establishes operator-valued finite-group Fourier block recovery, right-multiplication injectivity criteria for cyclic vectors, and trace Fourier reconstruction for group frames. (4 declarations; Vale & Waldron 2005; Balan, Casazza & Edidin 2005)

**Sources**: [Waldron 2018](https://doi.org/10.1007/978-0-8176-4815-2), *An Introduction to Finite Tight Frames*; [Christensen 2016](https://doi.org/10.1007/978-3-319-25613-9), *An Introduction to Frames and Riesz Bases*; [Vale & Waldron 2005](https://doi.org/10.1007/s00365-004-0560-y), *Tight Frames and Their Symmetries*; [Balan, Casazza & Edidin 2005](https://doi.org/10.1016/j.acha.2005.07.001), *On signal reconstruction without phase*


### Group Frames, Conjugation Representations, Hierarchy, and Regular Obstruction

`PaperLib.Analysis.FrameRetrieval.GroupFrame` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FrameRetrieval/GroupFrame.lean) · 50 public theorems · 12 definitions · 715 lines

Finite and general group frames generated by linear group representations, cyclic vectors, real-preserving complex representations and their real restrictions, representation-level retrieval predicates, conjugation representations on matrices, the representation retrieval hierarchy, unitary equivalence invariance, and the left regular representation phase-retrieval obstruction.

**Main declarations**

- Group frames, cyclicity, real preservation, and representation retrieval (`InnerProductSpace`, `Representation`): `InnerProductSpace.groupFrame`, `Representation.IsCyclicVector`, `Representation.isCyclicVector_iff_span_range_eq_top`, `Representation.isCyclicVector_iff_injective_analysisMap`, `Representation.IsRealPreserving`, `Representation.realRestriction`, `Representation.RepDoesPhaseRetrieval`, `Representation.RepDoesSignRetrieval`, `Representation.RepDoesConjugatePhaseRetrieval`, `Representation.RepDoesMatrixRecovery`, `Representation.IsCyclicRep`.
- Conjugation representation (`Representation`): `Representation.conjMatrixRep`, `Representation.conjMatrixRep_outerProduct`, `Representation.inner_conjMatrixRep`, `Representation.doesMatrixRecovery_groupFrame_iff_conjMatrixRep`, `Representation.conjMatrixEuclideanRep`, `Representation.isCyclicVector_conjMatrixRep_iff`.
- Hierarchy, unitary equivalence invariance, and left regular representation: `Representation.RepDoesMatrixRecovery.repDoesPhaseRetrieval`, `Representation.RepDoesPhaseRetrieval.isCyclicRep`, `Representation.RepDoesConjugatePhaseRetrieval.repDoesSignRetrieval`, `Representation.RepDoesSignRetrieval.isCyclicRep`, `Representation.doesPhaseRetrieval_groupFrame_of_linearIsometryEquiv`, `Representation.doesMatrixRecovery_groupFrame_of_linearIsometryEquiv`, `Representation.repDoesPhaseRetrieval_iff_of_linearIsometryEquiv`, `Representation.repDoesSignRetrieval_iff_of_linearIsometryEquiv`, `Representation.repDoesMatrixRecovery_iff_of_linearIsometryEquiv`, `Representation.isCyclicRep_iff_of_linearIsometryEquiv`, `InnerProductSpace.leftRegularEuclideanRep`, `InnerProductSpace.isCyclicVector_leftRegularEuclideanRep_single_one`, `InnerProductSpace.not_repDoesPhaseRetrieval_leftRegularEuclideanRep`, `InnerProductSpace.repDoesPhaseRetrieval_leftRegularEuclideanRep_unit`.

**Literature-linked results**

- *theorem, close match* — Defines group frames generated by group representations, cyclic vectors and representations, and real restrictions of real-preserving complex representations. (24 declarations; Vale & Waldron 2005; Waldron 2018)
- *theorem, close match* — Develops representation-level phase, sign, conjugate-phase, and matrix recovery via conjugation representations and proves the phase-retrieval obstruction for nontrivial left regular representations. (26 declarations; Waldron 2018; Balan, Casazza & Edidin 2005)

**Sources**: [Christensen 2016](https://doi.org/10.1007/978-3-319-25613-9), *An Introduction to Frames and Riesz Bases*; [Gröchenig 2001](https://doi.org/10.1007/978-1-4612-0003-1), *Foundations of Time-Frequency Analysis*; [Vale & Waldron 2005](https://doi.org/10.1007/s00365-004-0560-y), *Tight Frames and Their Symmetries*; [Waldron 2018](https://doi.org/10.1007/978-0-8176-4815-2), *An Introduction to Finite Tight Frames*; [Balan, Casazza & Edidin 2005](https://doi.org/10.1016/j.acha.2005.07.001), *On signal reconstruction without phase*


### Openness, Real-Polynomial Zariski Openness, and Full Measure for Group Frames

`PaperLib.Analysis.FrameRetrieval.GroupZariski` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FrameRetrieval/GroupZariski.lean) · 11 public theorems · 4 definitions · 281 lines

Euclidean openness of phase, sign, matrix recovery, and conjugate phase retrieval loci for finite group representations, real-polynomial Zariski openness and Lebesgue full-measure dichotomies for group-frame matrix recovery and sign retrieval, and almost-everywhere complex phase retrieval implied by representation matrix recovery.

**Main declarations**

- `Representation.isOpen_setOf_doesPhaseRetrieval_groupFrame`
- `Representation.isOpen_setOf_doesSignRetrieval_groupFrame`
- `Representation.isOpen_setOf_doesMatrixRecovery_groupFrame`
- `Representation.isOpen_setOf_doesConjugatePhaseRetrieval_groupFrame`
- `Representation.exists_finset_mvPolynomial_doesMatrixRecovery_groupFrame`
- `Representation.exists_finset_mvPolynomial_doesSignRetrieval_groupFrame`
- `Representation.volume_compl_doesMatrixRecovery_groupFrame_eq_zero_of_nonempty`
- `Representation.empty_or_volume_compl_doesMatrixRecovery_groupFrame_eq_zero`
- `Representation.volume_compl_doesSignRetrieval_groupFrame_eq_zero_of_nonempty`
- `Representation.empty_or_volume_compl_doesSignRetrieval_groupFrame_eq_zero`
- `Representation.RepDoesMatrixRecovery.volume_compl_doesPhaseRetrieval_groupFrame_eq_zero`

**Literature-linked results**

- *theorem, close match* — Proves Euclidean openness, real-polynomial Zariski openness, and Lebesgue full-measure dichotomies for group-frame sign retrieval, matrix recovery, and phase retrieval. (11 declarations; Balan, Casazza & Edidin 2005; Bandeira, Cahill, Mixon & Nelson 2013; Vale & Waldron 2005)

**Sources**: [Waldron 2018](https://doi.org/10.1007/978-0-8176-4815-2), *An Introduction to Finite Tight Frames*; [Foucart & Rauhut 2013](https://doi.org/10.1007/978-0-8176-4948-7), *A Mathematical Introduction to Compressive Sensing*; [Balan, Casazza & Edidin 2005](https://doi.org/10.1016/j.acha.2005.07.001), *On signal reconstruction without phase*; [Bandeira, Cahill, Mixon & Nelson 2013](https://doi.org/10.1016/j.acha.2013.10.002), *Saving phase: Injectivity and stability for phase retrieval*; [Vale & Waldron 2005](https://doi.org/10.1007/s00365-004-0560-y), *Tight Frames and Their Symmetries*


### Topological Openness of Finite-Dimensional Frame Retrieval Loci

`PaperLib.Analysis.FrameRetrieval.Openness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FrameRetrieval/Openness.lean) · 4 public theorems · 0 definitions · 501 lines

Euclidean topological openness of finite-dimensional matrix recovery, real sign retrieval, complex/real phase retrieval, and real-embedded conjugate phase retrieval.

**Main declarations**

- `InnerProductSpace.isOpen_setOf_doesMatrixRecovery`
- `InnerProductSpace.isOpen_setOf_doesSignRetrieval`
- `InnerProductSpace.isOpen_setOf_doesPhaseRetrieval`
- `InnerProductSpace.isOpen_setOf_doesConjugatePhaseRetrieval`

**Literature-linked results**

- *theorem, close match* — Proves Euclidean topological openness of finite-dimensional matrix recovery, sign retrieval, phase retrieval, and conjugate-phase retrieval frame loci. (4 declarations; Bandeira, Cahill, Mixon & Nelson 2013; Balan, Casazza & Edidin 2005; Wang & Xu 2019)

**Sources**: [Waldron 2018](https://doi.org/10.1007/978-0-8176-4815-2), *An Introduction to Finite Tight Frames*; [Christensen 2016](https://doi.org/10.1007/978-3-319-25613-9), *An Introduction to Frames and Riesz Bases*; [Bandeira, Cahill, Mixon & Nelson 2013](https://doi.org/10.1016/j.acha.2013.10.002), *Saving phase: Injectivity and stability for phase retrieval*; [Balan, Casazza & Edidin 2005](https://doi.org/10.1016/j.acha.2005.07.001), *On signal reconstruction without phase*; [Wang & Xu 2019](https://doi.org/10.1016/j.acha.2017.09.003), *Generalized phase retrieval: Measurement number, matrix recovery and beyond*


### Projective Unitary Representations and Finite Central-Extension Lifts

`PaperLib.Analysis.FrameRetrieval.ProjectiveLift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FrameRetrieval/ProjectiveLift.lean) · 8 public theorems · 2 definitions · 389 lines

Projective unitary representations of finite groups on finite-dimensional complex Euclidean spaces with circle-valued 2-cocycles, their correspondence with normalized projective linear representations (`TauCeti.IsProjectiveRep`), and their Schur-style lift to ordinary unitary representations of finite central extensions preserving complex phase retrieval and matrix recovery for every generating vector.

**Main declarations**

- `Representation.ProjectiveUnitaryRep`
- `Representation.ProjectiveUnitaryRep.instCoeFun`
- `Representation.ProjectiveUnitaryRep.ext`
- `Representation.ProjectiveUnitaryRep.map_mul`
- `Representation.ProjectiveUnitaryRep.apply_one`
- `Representation.ProjectiveUnitaryRep.isProjectiveRep`
- `Representation.ProjectiveUnitaryRep.isProjectiveRep_iff`
- `Representation.ProjectiveUnitaryRep.ofIsProjectiveRep`
- `Representation.ProjectiveUnitaryRep.exists_finite_centralExtension_lift`

**Literature-linked results**

- *theorem, close match* — Formalizes projective unitary representations of finite groups with circle cocycles and their Schur lifts to ordinary unitary representations of finite central extensions preserving phase retrieval and matrix recovery. (8 declarations; Waldron 2018; Vale & Waldron 2005)

**Sources**: [Gröchenig 2001](https://doi.org/10.1007/978-1-4612-0003-1), *Foundations of Time-Frequency Analysis*; [Christensen 2016](https://doi.org/10.1007/978-3-319-25613-9), *An Introduction to Frames and Riesz Bases*; [Waldron 2018](https://doi.org/10.1007/978-0-8176-4815-2), *An Introduction to Finite Tight Frames*; [Vale & Waldron 2005](https://doi.org/10.1007/s00365-004-0560-y), *Tight Frames and Their Symmetries*


### Six 2-Planes in `ℝ⁴` Performing Subspace Phase Retrieval

`PaperLib.Analysis.FrameRetrieval.SixPlanesRetrieval` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FrameRetrieval/SixPlanesRetrieval.lean) · 6 public theorems · 16 definitions · 583 lines

General projection-energy criterion for subspace phase retrieval, explicit inner-product formula for orthogonal projection onto a two-dimensional span of orthogonal vectors, and an exact integer sum-of-squares certificate showing that six explicit 2-planes in `EuclideanSpace ℝ (Fin 4)` perform subspace phase retrieval (a construction due to Wang–Xu).

**Main declarations**

- `InnerProductSpace.doesSubspacePhaseRetrieval_of_sum_sq_inner_starProjection_ge`
- `InnerProductSpace.starProjection_span_pair_inner`
- `InnerProductSpace.finFourSixPlaneSubspaces`
- `InnerProductSpace.finFourSixPlaneSubspaces_def`
- `InnerProductSpace.finrank_finFourSixPlaneSubspaces`
- `InnerProductSpace.doesSubspacePhaseRetrieval_finFourSixPlaneSubspaces`
- `InnerProductSpace.exists_six_twoDim_subspace_phaseRetrieval_finFour`

**Literature-linked results**

- *theorem, close match* — Constructs an explicit family of six two-dimensional subspaces in four-dimensional real Euclidean space performing subspace phase retrieval. (6 declarations; Edidin 2017; Casazza, Ghoreishi, Jose & Tremain 2017)

**Sources**: [Waldron 2018](https://doi.org/10.1007/978-0-8176-4815-2), *An Introduction to Finite Tight Frames*; [Christensen 2016](https://doi.org/10.1007/978-3-319-25613-9), *An Introduction to Frames and Riesz Bases*; [Edidin 2017](https://doi.org/10.1016/j.acha.2015.12.004), *Projections and phase retrieval*; [Casazza, Ghoreishi, Jose & Tremain 2017](https://doi.org/10.3390/axioms6010006), *Norm Retrieval and Phase Retrieval by Projections*


### Dimension Bounds for Real Subspace Phase Retrieval

`PaperLib.Analysis.FrameRetrieval.SubspaceDimensionBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FrameRetrieval/SubspaceDimensionBounds.lean) · 6 public theorems · 0 definitions · 952 lines

General sum-of-dimensions and low-dimensional lower bounds for families of subspaces performing real subspace phase retrieval in finite-dimensional real inner product spaces.

**Main declarations**

- `InnerProductSpace.DoesSubspacePhaseRetrieval.two_mul_finrank_le_sum_finrank`: sum-of-dimensions lower bound `2 * finrank ℝ H ≤ (∑ i, finrank ℝ (W i)) + 1`.
- `InnerProductSpace.DoesSubspacePhaseRetrieval.two_mul_finrank_le_card_add_one_of_finrank_eq_one`: cardinality lower bound for 1-dimensional subspaces.
- `InnerProductSpace.DoesSubspacePhaseRetrieval.two_mul_finrank_le_mul_card_add_one`: cardinality lower bound when all subspaces have dimension at most `r`.
- `InnerProductSpace.DoesSubspacePhaseRetrieval.one_le_card_of_finrank_pos`: at least one subspace is required when `finrank ℝ H > 0`.
- `InnerProductSpace.DoesSubspacePhaseRetrieval.three_le_card_of_finrank_eq_two`: sharp lower bound of `3` proper nonzero subspaces in dimension `2`.
- `InnerProductSpace.DoesSubspacePhaseRetrieval.five_le_card_of_finrank_eq_three`: sharp lower bound of `5` proper nonzero subspaces in dimension `3`.

**Literature-linked results**

- *theorem, close match* — Establishes real subspace-dimension sum lower bounds and low-dimensional minimal subspace cardinality bounds for real subspace phase retrieval. (6 declarations; Edidin 2017; Casazza, Ghoreishi, Jose & Tremain 2017)

**Sources**: [Waldron 2018](https://doi.org/10.1007/978-0-8176-4815-2), *An Introduction to Finite Tight Frames*; [Foucart & Rauhut 2013](https://doi.org/10.1007/978-0-8176-4948-7), *A Mathematical Introduction to Compressive Sensing*; [Edidin 2017](https://doi.org/10.1016/j.acha.2015.12.004), *Projections and phase retrieval*; [Casazza, Ghoreishi, Jose & Tremain 2017](https://doi.org/10.3390/axioms6010006), *Norm Retrieval and Phase Retrieval by Projections*


### Subspace Phase Retrieval Existence and Minimal Counts

`PaperLib.Analysis.FrameRetrieval.SubspaceDimensionExistence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FrameRetrieval/SubspaceDimensionExistence.lean) · 6 public theorems · 18 definitions · 895 lines

Flags: 1 formalization caveat

Existence of real subspace phase-retrieving families of size `2 * n - 1` with prescribed subspace dimensions `0 < r i < n` via Sard's theorem, together with the minimal count function `InnerProductSpace.RealSubspacePhaseRetrievalMinCount` and low-dimensional exact values and bounds.

**Main declarations**

- `InnerProductSpace.RealSubspacePhaseRetrievalMinCount`: minimum proper nonzero subspace count.
- `InnerProductSpace.realSubspacePhaseRetrievalMinCount_def`: definitional equation.
- `InnerProductSpace.exists_doesSubspacePhaseRetrieval_finrank_eq`: `2 * n - 1` existence theorem.
- `InnerProductSpace.realSubspacePhaseRetrievalMinCount_le_two_mul_sub_one`: bound `≤ 2 * n - 1`.
- `InnerProductSpace.realSubspacePhaseRetrievalMinCount_two_eq_three`: exact value `3` in `ℝ^2`.
- `InnerProductSpace.realSubspacePhaseRetrievalMinCount_three_eq_five`: exact value `5` in `ℝ^3`.
- `InnerProductSpace.realSubspacePhaseRetrievalMinCount_four_le_six`: upper bound `≤ 6` in `ℝ^4`.

**Literature-linked results**

- *theorem, close match* — Defines minimal real subspace phase-retrieval counts, proves existence of subspace phase-retrieving families of prescribed rank, and determines exact low-dimensional values and bounds. (6 declarations; Edidin 2017; Casazza, Ghoreishi, Jose & Tremain 2017)

**Sources**: [Waldron 2018](https://doi.org/10.1007/978-0-8176-4815-2), *An Introduction to Finite Tight Frames*; [Christensen 2016](https://doi.org/10.1007/978-3-319-25613-9), *An Introduction to Frames and Riesz Bases*; [Edidin 2017](https://doi.org/10.1016/j.acha.2015.12.004), *Projections and phase retrieval*; [Casazza, Ghoreishi, Jose & Tremain 2017](https://doi.org/10.3390/axioms6010006), *Norm Retrieval and Phase Retrieval by Projections*


### Subspace Phase Retrieval in Inner Product Spaces

`PaperLib.Analysis.FrameRetrieval.SubspacePhaseRetrieval` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FrameRetrieval/SubspacePhaseRetrieval.lean) · 21 public theorems · 5 definitions · 594 lines

Flags: 2 formalization caveats · states conjecture(s)

Theory of subspace phase retrieval (phase retrieval by orthogonal projections) in real and complex inner product spaces, vector phase-retrieval dimension lower bounds, and minimal count problems.

**Main declarations**

- **Nonzero vector retrieval & dimension bounds**: `InnerProductSpace.DoesVectorPhaseRetrievalNonzero`, `InnerProductSpace.doesVectorPhaseRetrievalNonzero_def`, `InnerProductSpace.doesVectorPhaseRetrievalNonzero_iff`, `InnerProductSpace.doesVectorPhaseRetrievalNonzero_iff_doesPhaseRetrieval`, `InnerProductSpace.HasComplementProperty.two_mul_finrank_le`, `InnerProductSpace.DoesSignRetrieval.two_mul_finrank_le`, `InnerProductSpace.DoesPhaseRetrieval.two_mul_finrank_le`.
- **Subspace phase retrieval & characterizations**: `InnerProductSpace.DoesSubspacePhaseRetrieval`, `InnerProductSpace.doesSubspacePhaseRetrieval_def`, `InnerProductSpace.doesSubspacePhaseRetrieval_iff`, `InnerProductSpace.doesSubspacePhaseRetrieval_real_iff`, `InnerProductSpace.doesSubspacePhaseRetrieval_iff_orthogonalProjection`, `InnerProductSpace.doesSubspacePhaseRetrieval_span_singleton_of_doesPhaseRetrieval`, `InnerProductSpace.doesSubspacePhaseRetrieval_iff_span_starProjection` (Edidin), `InnerProductSpace.doesSubspacePhaseRetrieval_iff_forall_orthonormalBasis` (Cahill–Casazza–Peterson–Woodland), `InnerProductSpace.DoesSubspacePhaseRetrieval.two_mul_finrank_sub_two_le_of_hyperplanes` (Botelho-Andrade et al.), `InnerProductSpace.span_erase_starProjection_eq_top_or_hyperplane`, `InnerProductSpace.eq_or_eq_neg_of_span_erase_starProjection_eq`.
- **Minimal count problems**: `InnerProductSpace.SubspacePhaseRetrievalMinBoundProblem`, `InnerProductSpace.subspacePhaseRetrievalMinBoundProblem_def`, `InnerProductSpace.subspacePhaseRetrievalMinBoundProblem_iff`, `InnerProductSpace.ComplexVectorPhaseRetrievalMinCount`, `InnerProductSpace.complexVectorPhaseRetrievalMinCount_def`, `InnerProductSpace.ComplexSubspacePhaseRetrievalMinCount`, `InnerProductSpace.complexSubspacePhaseRetrievalMinCount_def`, `InnerProductSpace.complexSubspacePhaseRetrievalMinCount_le_vector`.

**Literature-linked results**

- *conjecture, close match* — Formalizes as an open problem predicate whether every finite family of proper nonzero subspaces performing real subspace phase retrieval satisfies the minimal measurement bound. (1 declaration; Edidin 2017; Casazza, Ghoreishi, Jose & Tremain 2017)
- *theorem, close match* — Characterizes nonzero-vector phase retrieval and establishes complement-property and hyperplane cardinality lower bounds. (6 declarations; Balan, Casazza & Edidin 2005; Cahill, Casazza & Daubechies 2016)
- *theorem, close match* — Characterizes subspace phase retrieval via orthogonal projections and orthonormal bases and relates complex subspace and vector minimal measurement counts. (15 declarations; Edidin 2017; Casazza, Ghoreishi, Jose & Tremain 2017; Wang & Xu 2019)

**Sources**: [Waldron 2018](https://doi.org/10.1007/978-0-8176-4815-2), *An Introduction to Finite Tight Frames*; [Foucart & Rauhut 2013](https://doi.org/10.1007/978-0-8176-4948-7), *A Mathematical Introduction to Compressive Sensing*; [Edidin 2017](https://doi.org/10.1016/j.acha.2015.12.004), *Projections and phase retrieval*; [Casazza, Ghoreishi, Jose & Tremain 2017](https://doi.org/10.3390/axioms6010006), *Norm Retrieval and Phase Retrieval by Projections*; [Balan, Casazza & Edidin 2005](https://doi.org/10.1016/j.acha.2005.07.001), *On signal reconstruction without phase*; [Cahill, Casazza & Daubechies 2016](https://doi.org/10.1090/btran/12), *Phase retrieval in infinite-dimensional Hilbert spaces*; [Wang & Xu 2019](https://doi.org/10.1016/j.acha.2017.09.003), *Generalized phase retrieval: Measurement number, matrix recovery and beyond*


### Real-Polynomial Zariski Openness and Full Lebesgue Measure for Frame Retrieval

`PaperLib.Analysis.FrameRetrieval.ZariskiMeasure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FrameRetrieval/ZariskiMeasure.lean) · 8 public theorems · 7 definitions · 242 lines

Multivariate real-polynomial Zariski characterizations and full-Lebesgue-measure dichotomies for finite-dimensional complex matrix recovery and real sign retrieval, together with concrete full- measure witnesses on `(Fin 2 → ℝ)^3` and `(Fin 2 → ℂ)^4`.

**Main declarations**

- `InnerProductSpace.exists_finset_mvPolynomial_doesMatrixRecovery`
- `InnerProductSpace.volume_compl_doesMatrixRecovery_eq_zero_of_nonempty`
- `InnerProductSpace.empty_or_volume_compl_doesMatrixRecovery_eq_zero`
- `InnerProductSpace.exists_finset_mvPolynomial_doesSignRetrieval`
- `InnerProductSpace.volume_compl_doesSignRetrieval_eq_zero_of_nonempty`
- `InnerProductSpace.empty_or_volume_compl_doesSignRetrieval_eq_zero`
- `InnerProductSpace.volume_compl_doesSignRetrieval_finTwo_finThree`
- `InnerProductSpace.volume_compl_doesMatrixRecovery_finTwo_finFour`

**Literature-linked results**

- *theorem, close match* — Establishes real-polynomial Zariski openness and Lebesgue full-measure dichotomies for finite-dimensional matrix recovery and real sign retrieval. (8 declarations; Balan, Casazza & Edidin 2005; Bandeira, Cahill, Mixon & Nelson 2013; Wang & Xu 2019)

**Sources**: [Waldron 2018](https://doi.org/10.1007/978-0-8176-4815-2), *An Introduction to Finite Tight Frames*; [Foucart & Rauhut 2013](https://doi.org/10.1007/978-0-8176-4948-7), *A Mathematical Introduction to Compressive Sensing*; [Balan, Casazza & Edidin 2005](https://doi.org/10.1016/j.acha.2005.07.001), *On signal reconstruction without phase*; [Bandeira, Cahill, Mixon & Nelson 2013](https://doi.org/10.1016/j.acha.2013.10.002), *Saving phase: Injectivity and stability for phase retrieval*; [Wang & Xu 2019](https://doi.org/10.1016/j.acha.2017.09.003), *Generalized phase retrieval: Measurement number, matrix recovery and beyond*


