# Generalized Frame

Area `PaperLib.Analysis.GeneralizedFrame` of DeepMind's PaperLib: 8 modules, 426 public theorems, 44 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Defs` | 128 | Generalized Frames: Definitions and Basic Bridges |
| `DualCascade` | 54 | Exact Generalized Frames, Inverse Loewner Bounds, Dual Pairs, and Cascade Duals |
| `InducedFamily` | 42 | Induced Vector Families of Generalized Frames |
| `Operators` | 75 | Generalized Frame Operators and Canonical Duals |
| `Parameterization` | 38 | Frame-Operator Uniqueness and Orthonormal-Basis Parameterization of Generalized Frames |
| `Perturbation` | 23 | Generalized Frame Perturbation Stability and Positive Inverse Coercivity |
| `Pseudoinverse` | 21 | Operator Characterizations and Pseudoinverses for Generalized Frames |
| `Shift` | 45 | Vector-Valued Unilateral Shifts and Closed-Range Compactness Lemmas |

### Generalized Frames: Definitions and Basic Bridges

`PaperLib.Analysis.GeneralizedFrame.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/GeneralizedFrame/Defs.lean) · 128 public theorems · 18 definitions · 1,019 lines

Definitions and foundational operator-theoretic bridges for generalized frames (g-frames), g-Bessel sequences, tight and Parseval g-frames, g-complete families, g-Riesz sequences, g-Riesz bases, g-orthonormal bases, and g-biorthonormal pairs over an `RCLike` scalar field `𝕜` with arbitrary index type `ι` and dependent Hilbert-space fibers `K : ι → Type*`.

**Main declarations**

- Basic g-frame predicates (`InnerProductSpace`): `IsGBesselWithBound`, `IsGBessel`, `IsGFrameWithBounds`, `IsGFrame`, `IsTightGFrameWithBound`, `IsTightGFrame`, `IsParsevalGFrame`, `IsGComplete`, `isGComplete_iff_setOf_eq_singleton`.
- Adjoint-based predicates (`InnerProductSpace`): `IsGFinitelyLinearIndependent`, `IsGRieszSequenceWithBounds`, `IsGRieszSequence`, `IsGRieszBasisWithBounds`, `IsGRieszBasis`, `isGRieszBasis_iff_exists_bounds`, `IsGOrthonormalBasis`, `isGOrthonormalBasis_iff_const_ite`, `nontrivial_of_isGOrthonormalBasis`, `IsGBiorthonormal`, `isGBiorthonormal_iff_const_ite`.
- Transfers (`InnerProductSpace`): `isGBesselWithBound_comp_equiv_iff`, `isGBessel_comp_equiv_iff`, `isGFrameWithBounds_comp_equiv_iff`, `isGFrame_comp_equiv_iff`, `isGComplete_comp_equiv_iff`, `isGRieszBasis_const_continuousLinearEquiv`, `isGRieszBasis_const_unit`.
- Direct sum embedding (`InnerProductSpace`): `lpFiberInclusion`, `directSumGFamily`, `isGBesselWithBound_directSumGFamily_iff`, `isGFrameWithBounds_directSumGFamily_iff`, `isGFrame_directSumGFamily_iff`.
- Scalar g-family and frame bridges (`InnerProductSpace`): `scalarGFamily`, `adjoint_scalarGFamily_one`, `eq_scalarGFamily_adjoint_one`, `isGBesselWithBound_scalarGFamily_iff`, `isGFrameWithBounds_scalarGFamily_iff`, `isGFrame_scalarGFamily_iff`, `isTightGFrameWithBound_scalarGFamily_iff`, `isParsevalGFrame_scalarGFamily_iff`, `isGRieszSequenceWithBounds_scalarGFamily_iff`, `isGRieszBasisWithBounds_scalarGFamily_iff`, `isGRieszBasis_scalarGFamily_iff`, `isGOrthonormalBasis_scalarGFamily_iff`.
- Nontrivial witnesses (`InnerProductSpace`): `isGOrthonormalBasis_scalarGFamily_basisFun_finTwo`, `isTightGFrameWithBound_const_id_finTwo`, `not_isGRieszSequence_const_id_finTwo`, `not_isGComplete_zero_finTwo`, `not_isGBessel_const_id_nat`.

**Literature-linked results**

- *theorem, exact match* — Basic frame bound equivalences, Parseval characterizations, and Bessel/Riesz properties for operator-valued g-frames. (128 declarations; Sun 2006; Zhu 2008; Askari-Hemmat, Dehghan & Radjabalipour 2000)

**Sources**: [Christensen 2003](https://doi.org/10.1007/978-0-8176-8224-8), *An Introduction to Frames and Riesz Bases*; [Weidmann 1980](https://doi.org/10.1007/978-1-4612-6027-1), *Linear Operators in Hilbert Spaces*; [Sun 2006](https://doi.org/10.1016/j.jmaa.2006.03.043), *Stability of g-frames*; [Zhu 2008](https://doi.org/10.1007/s10114-008-6627-0), *Characterizations of g-frames and g-Riesz bases in Hilbert spaces*; [Askari-Hemmat, Dehghan & Radjabalipour 2000](https://doi.org/10.1090/s0002-9939-00-05689-6), *Generalized frames and their redundancy*


### Exact Generalized Frames, Inverse Loewner Bounds, Dual Pairs, and Cascade Duals

`PaperLib.Analysis.GeneralizedFrame.DualCascade` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/GeneralizedFrame/DualCascade.lean) · 54 public theorems · 5 definitions · 877 lines

Generalized frame (g-frame) operator extensions over `𝕜` (`[RCLike 𝕜]`): exact g-frames, Loewner operator characterizations and inverse frame bounds, dual frame and dual g-frame pairs, the Cascade Dual Frame Theorem, tight-fiber canonical dual identification, `EuclideanSpace ℂ (Fin 2)` witnesses, and a sharpness counterexample on `ℂ` with `ι = ℕ`.

**Main declarations**

- Exact g-frames: `IsExactGFrame`, `isExactGFrame_def`, `isExactGFrame_iff`, `IsExactGFrame.isGFrame`, `IsExactGFrame.not_isGFrame_erase`, `IsExactGFrame.ne_zero`, `isExactGFrame_comp_equiv_iff`, `IsGFrame.isExactGFrame_of_unique`, `IsGRieszBasis.isExactGFrame`, `IsGOrthonormalBasis.isExactGFrame`, `isExactGFrame_scalarGFamily_basisFun_finTwo`, `not_isExactGFrame_const_id_finTwo`, `exists_exact_and_redundant_tight_gframe_finTwo`.
- Loewner bounds & inverse: `isGFrameWithBounds_iff_gFrameCLM`, `isGFrameWithBounds_of_hasSum_gFrameCLM`, `smul_id_le_gFrameCLM_iff`, `gFrameCLM_le_smul_id_iff`, `isGFrameWithBounds_iff_smul_id_le_gFrameCLM`, `gFrameCLM_canonicalDualGFrame`, `re_inner_ringInverse_gFrameCLM_self`, `IsGFrameWithBounds.inv_smul_id_le_ringInverse_gFrameCLM`, `IsGFrameWithBounds.ringInverse_gFrameCLM_le_inv_smul_id`.
- Dual pairs: `IsDualFramePair`, `isDualFramePair_def`, `isDualFramePair_iff`, `IsDualFramePair.symm`, `IsHilbertFrame.isDualFramePair_dualFamily`, `IsDualFramePair.lower_frame_bound_of_isBesselFamily`, `IsDualGFramePair`, `isDualGFramePair_def`, `isDualGFramePair_iff`, `isDualGFramePair_iff_forall_hasSum`, `IsDualGFramePair.symm`, `IsGFrame.isDualGFramePair_canonicalDualGFrame`, `isDualGFramePair_scalarGFamily_iff`, `isDualGFramePair_comp_equiv_iff`.
- Cascade duals: `IsGBesselWithBound.cascade_isBesselFamily`, `IsGFrameWithBounds.cascade_isHilbertFrame`, `IsDualGFramePair.cascade_isDualFramePair`, `IsDualGFramePair.cascade_isDualFramePair_of_isHilbertFrame`, `IsTightFrame.frameCLM_eq_smul_id`, `IsTightFrame.dualFamily_eq_inv_smul`, `gFrameCLM_cascade_eq_smul_of_isTight`, `canonicalDual_cascade_eq_of_isTight`, `IsGFrameWithBounds.isDualFramePair_canonicalDual_cascade_of_isTight`.
- Witnesses & counterexample: `exists_cascade_dualFramePair_witness_euclideanFinTwo`, `exists_cascade_unbounded_dual_not_isBessel_complex_nat`.

**Literature-linked results**

- *theorem, exact match* — Characterizations of exact g-frames, excess/erasure behavior, and g-Riesz basis equivalence (Li-Zhu, Wang-Zhu). (54 declarations; Li & Zhu 2010; Wang & Zhu 2009; Xiao, Zhu, Shu & Ding 2015)

**Sources**: [Christensen 2003](https://doi.org/10.1007/978-0-8176-8224-8), *An Introduction to Frames and Riesz Bases*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Li & Zhu 2010](https://doi.org/10.1016/j.jmaa.2010.08.042), *Exact g-frames in Hilbert spaces*; [Khosravi & Azandaryani 2014](https://doi.org/10.1016/s0252-9602(14)60036-9), *Approximate duality of g-frames in Hilbert spaces*; [Wang & Zhu 2009](https://doi.org/10.1007/s10114-009-7615-8), *G-frames and g-frame sequences in Hilbert spaces*; [Xiao, Zhu, Shu & Ding 2015](https://doi.org/10.1216/rmj-2015-45-2-675), *G-frames with bounded linear operators*


### Induced Vector Families of Generalized Frames

`PaperLib.Analysis.GeneralizedFrame.InducedFamily` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/GeneralizedFrame/InducedFamily.lean) · 42 public theorems · 2 definitions · 662 lines

Sun's theorem bridging generalized frames (g-frames), g-Bessel families, tight and Parseval g-frames, g-complete families, g-Riesz sequences, g-Riesz bases, g-orthonormal bases, and g-biorthonormal pairs to classical Hilbert-space vector families via fiberwise orthonormal bases.

**Main declarations**

- Induced families (`InnerProductSpace`): `inducedVectorFamily`, `inducedVectorFamily_def`, `inducedVectorFamily_apply`, `inducedProdFamily`, `inducedProdFamily_def`, `inducedProdFamily_apply`, `inducedProdFamily_comp_sigmaEquivProd`.
- Inner-product and Parseval bridges (`InnerProductSpace`): `inner_inducedVectorFamily_left`, `hasSum_norm_inner_inducedVectorFamily_sq`, `tsum_norm_inner_inducedVectorFamily_sq_eq`, `hasSum_sigma_norm_inner_inducedVectorFamily_sq_iff`, `summable_norm_inner_inducedVectorFamily_sq_iff`, `tsum_norm_inner_inducedVectorFamily_sq_sigma_eq`.
- Sun's theorem for dependent fibers (`InnerProductSpace`): `isGBesselWithBound_iff_inducedVectorFamily`, `isGBessel_iff_inducedVectorFamily`, `isGFrameWithBounds_iff_inducedVectorFamily`, `isGFrame_iff_inducedVectorFamily`, `isTightGFrameWithBound_iff_inducedVectorFamily`, `isTightGFrame_iff_inducedVectorFamily`, `isParsevalGFrame_iff_inducedVectorFamily`, `isGComplete_iff_dense_span_inducedVectorFamily`, `isGRieszSequenceWithBounds_iff_inducedVectorFamily`, `isGRieszSequence_iff_inducedVectorFamily`, `isGRieszBasisWithBounds_iff_inducedVectorFamily`, `isGRieszBasis_iff_inducedVectorFamily`, `isGBiorthonormal_iff_inducedVectorFamily`, `isGOrthonormalBasis_iff_inducedVectorFamily`, `isGOrthonormalBasis_iff_exists_hilbertBasis_inducedVectorFamily`.
- Sun's theorem for constant codomain (`InnerProductSpace`): `isGBesselWithBound_iff_inducedProdFamily`, `isGBessel_iff_inducedProdFamily`, `isGFrameWithBounds_iff_inducedProdFamily`, `isGFrame_iff_inducedProdFamily`, `isTightGFrameWithBound_iff_inducedProdFamily`, `isTightGFrame_iff_inducedProdFamily`, `isParsevalGFrame_iff_inducedProdFamily`, `isGComplete_iff_dense_span_inducedProdFamily`, `isGRieszSequenceWithBounds_iff_inducedProdFamily`, `isGRieszSequence_iff_inducedProdFamily`, `isGRieszBasisWithBounds_iff_inducedProdFamily`, `isGRieszBasis_iff_inducedProdFamily`, `isGBiorthonormal_iff_inducedProdFamily`, `isGOrthonormalBasis_iff_inducedProdFamily`, `isGOrthonormalBasis_iff_exists_hilbertBasis_inducedProdFamily`.
- Nontrivial witnesses (`InnerProductSpace`): `exists_inducedFamily_witnesses_euclideanFinTwo`.

**Literature-linked results**

- *theorem, exact match* — Sun's correspondence theorem equating g-Bessel/g-frame/g-Riesz properties with those of the induced scalar frame. (42 declarations; Sun 2006; Zhu 2008; Wang & Zhu 2009)

**Sources**: [Christensen 2003](https://doi.org/10.1007/978-0-8176-8224-8), *An Introduction to Frames and Riesz Bases*; [Weidmann 1980](https://doi.org/10.1007/978-1-4612-6027-1), *Linear Operators in Hilbert Spaces*; [Sun 2006](https://doi.org/10.1016/j.jmaa.2006.03.043), *Stability of g-frames*; [Zhu 2008](https://doi.org/10.1007/s10114-008-6627-0), *Characterizations of g-frames and g-Riesz bases in Hilbert spaces*; [Wang & Zhu 2009](https://doi.org/10.1007/s10114-009-7615-8), *G-frames and g-frame sequences in Hilbert spaces*


### Generalized Frame Operators and Canonical Duals

`PaperLib.Analysis.GeneralizedFrame.Operators` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/GeneralizedFrame/Operators.lean) · 75 public theorems · 8 definitions · 1,009 lines

Flags: 5 formalization caveats

Operator theory for generalized frames (g-frames), g-Bessel sequences, g-orthonormal bases, g-Riesz sequences, and g-Riesz bases over an `RCLike` scalar field `𝕜` with arbitrary index type `ι` and dependent Hilbert-space fibers `K : ι → Type*`.

**Main declarations**

- Analysis operator (`InnerProductSpace`): `gAnalysisCLM`, `gAnalysisCLM_apply`, `gAnalysisCLM_of_not_isGBessel`, `norm_gAnalysisCLM_apply_sq`, `IsGBesselWithBound.opNorm_gAnalysisCLM_le`, `isGComplete_iff_ker_gAnalysisCLM_eq_bot`.
- Synthesis, frame, and mixed frame operators (`InnerProductSpace`): `gSynthesisCLM`, `gSynthesisCLM_def`, `adjoint_gSynthesisCLM`, `inner_gSynthesisCLM_left`, `gSynthesisCLM_single`, `gSynthesisCLM_sum_single`, `hasSum_gSynthesisCLM`, `IsGBesselWithBound.opNorm_gSynthesisCLM_le`, `isGComplete_iff_dense_range_gSynthesisCLM`, `gFrameCLM`, `gFrameCLM_def`, `gFrameCLM_apply`, `inner_gFrameCLM_left`, `re_inner_gFrameCLM_self`, `hasSum_gFrameCLM`, `isSelfAdjoint_gFrameCLM`, `isPositive_gFrameCLM`, `IsGBesselWithBound.opNorm_gFrameCLM_le`, `IsGFrameWithBounds.smul_id_le_gFrameCLM`, `IsGFrameWithBounds.gFrameCLM_le_smul_id`, `IsGFrameWithBounds.mul_norm_le_norm_gFrameCLM`, `isGFrame_iff_isUnit_gFrameCLM`, `IsGOrthonormalBasis.gFrameCLM_eq_id`, `IsGOrthonormalBasis.gSynthesisCLM_comp_gAnalysisCLM`, `IsGOrthonormalBasis.gAnalysisCLM_comp_gSynthesisCLM`, `IsGOrthonormalBasis.norm_gSynthesisCLM_apply`, `IsGOrthonormalBasis.norm_gAnalysisCLM_apply`, `gMixedFrameCLM`, `gMixedFrameCLM_def`, `gMixedFrameCLM_apply`, `adjoint_gMixedFrameCLM`, `gMixedFrameCLM_self`, `hasSum_gMixedFrameCLM`, `opNorm_gMixedFrameCLM_le`.
- Canonical dual g-frame (`InnerProductSpace`): `gFrameEquiv`, `coe_gFrameEquiv`, `coe_gFrameEquiv_symm_eq_ringInverse`, `isSelfAdjoint_ringInverse_gFrameCLM`, `isPositive_ringInverse_gFrameCLM`, `IsGFrameWithBounds.opNorm_ringInverse_gFrameCLM_le`, `canonicalDualGFrame`, `canonicalDualGFrame_def`, `canonicalDualGFrame_apply`, `IsGFrameWithBounds.canonicalDualGFrame`, `IsGFrame.canonicalDualGFrame`, `IsGFrameWithBounds.opNorm_canonicalDualGFrame_le`, `gAnalysisCLM_canonicalDualGFrame`, `gMixedFrameCLM_canonicalDualGFrame_right`, `gMixedFrameCLM_canonicalDualGFrame_left`, `hasSum_canonicalDualGFrame_right`, `hasSum_canonicalDualGFrame_left`.
- g-Riesz sequences, g-Riesz bases, and subspace canonical dual (`InnerProductSpace`): `IsGRieszSequenceWithBounds.le_norm_gSynthesisCLM_sq`, `IsGRieszSequence.injective_gSynthesisCLM`, `IsGRieszSequence.isClosed_range_gSynthesisCLM`, `IsGRieszBasisWithBounds.isGFrameWithBounds`, `IsGRieszBasis.isGFrame`, `IsGRieszBasis.bijective_gSynthesisCLM`, `IsGRieszBasis.bijective_gAnalysisCLM`, `IsGRieszBasis.isGBiorthonormal_canonicalDualGFrame`, `subspaceDualGFrame`, `IsGRieszSequenceWithBounds.isGRieszBasisWithBounds_domRestrict_range`, `IsGRieszSequenceWithBounds.isGBesselWithBound_subspaceDualGFrame`, `IsGRieszSequence.isGBessel_subspaceDualGFrame`, `IsGRieszSequenceWithBounds.opNorm_subspaceDualGFrame_le`, `IsGRieszSequence.subspaceDualGFrame_apply_adjoint_self`, `IsGRieszSequence.subspaceDualGFrame_apply_adjoint_ne`, `IsGRieszSequence.hasSum_subspaceDualGFrame_mem_range`, `subspaceDualGFrame_eq_canonicalDualGFrame`.

**Literature-linked results**

- *theorem, exact match* — Invertibility of the g-frame operator, adjoint duality, reconstruction formulas, and canonical dual g-frame minimality. (75 declarations; Sun 2006; Zhu 2008; Khosravi & Azandaryani 2014)

**Sources**: [Christensen 2003](https://doi.org/10.1007/978-0-8176-8224-8), *An Introduction to Frames and Riesz Bases*; [Conway 1985](https://doi.org/10.1007/978-1-4757-3828-5), *A Course in Functional Analysis*; [Sun 2006](https://doi.org/10.1016/j.jmaa.2006.03.043), *Stability of g-frames*; [Zhu 2008](https://doi.org/10.1007/s10114-008-6627-0), *Characterizations of g-frames and g-Riesz bases in Hilbert spaces*; [Xiao, Zhu, Shu & Ding 2015](https://doi.org/10.1216/rmj-2015-45-2-675), *G-frames with bounded linear operators*; [Khosravi & Azandaryani 2014](https://doi.org/10.1016/s0252-9602(14)60036-9), *Approximate duality of g-frames in Hilbert spaces*


### Frame-Operator Uniqueness and Orthonormal-Basis Parameterization of Generalized Frames

`PaperLib.Analysis.GeneralizedFrame.Parameterization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/GeneralizedFrame/Parameterization.lean) · 38 public theorems · 0 definitions · 646 lines

Uniqueness characterizations of the generalized frame operator and the complete operator parameterization of g-Bessel families, g-complete families, g-frames, tight and Parseval g-frames, g-Riesz sequences, g-Riesz bases, and g-orthonormal bases relative to a reference g-orthonormal basis over an `RCLike` scalar field `𝕜` with arbitrary index type `ι` and dependent Hilbert-space fibers `K : ι → Type*`.

**Main declarations**

- Frame-operator and mixed-operator uniqueness (`InnerProductSpace`): `eq_gFrameCLM_of_forall_hasSum`, `existsUnique_forall_hasSum_adjoint_apply`, `existsUnique_gFrameCLM_of_isGFrame`, `existsUnique_gFrameCLM_of_isGFrameWithBounds`, `eq_gMixedFrameCLM_of_forall_hasSum`, `existsUnique_forall_hasSum_mixed_adjoint_apply`.
- Core mixed-operator identities relative to a reference g-orthonormal basis (`InnerProductSpace`): `gAnalysisCLM_comp_adjoint_gMixedFrameCLM`, `eq_comp_adjoint_gMixedFrameCLM`, `gFrameCLM_eq_gMixedFrameCLM_comp_adjoint`, `isGBesselWithBound_of_forall_eq_comp_adjoint`, `isGBessel_of_forall_eq_comp_adjoint`, `hasSum_norm_sq_eq_norm_adjoint_sq_of_eq_comp_adjoint`, `tsum_norm_sq_eq_norm_adjoint_sq_of_eq_comp_adjoint`, `gAnalysisCLM_eq_comp_adjoint_of_eq_comp_adjoint`, `gSynthesisCLM_eq_comp_gSynthesisCLM_of_eq_comp_adjoint`, `gFrameCLM_eq_comp_adjoint_of_eq_comp_adjoint`, `eq_gMixedFrameCLM_of_forall_eq_comp_adjoint`.
- g-Bessel, g-complete, and g-frame parameterizations (`InnerProductSpace`): `isGBessel_iff_exists_eq_comp_adjoint`, `isGBessel_iff_existsUnique_eq_comp_adjoint`, `isGComplete_iff_dense_range_of_eq_comp_adjoint`, `isGComplete_iff_dense_range_gMixedFrameCLM`, `isGFrame_iff_surjective_of_eq_comp_adjoint`, `isGFrame_iff_surjective_gMixedFrameCLM`, `isGFrame_iff_existsUnique_surjective_eq_comp_adjoint`, `isTightGFrameWithBound_iff_comp_adjoint_eq_smul_of_eq_comp_adjoint`, `isParsevalGFrame_iff_comp_adjoint_eq_one_of_eq_comp_adjoint`.
- g-Riesz sequence, g-Riesz basis, g-orthonormal basis, and canonical-dual parameterizations (`InnerProductSpace`): `isGRieszSequence_iff_exists_pos_mul_norm_le_of_eq_comp_adjoint`, `isGRieszBasis_iff_isUnit_of_eq_comp_adjoint`, `isGRieszBasis_iff_isUnit_gMixedFrameCLM`, `isGRieszBasis_iff_existsUnique_isUnit_eq_comp_adjoint`, `isGOrthonormalBasis_gMixedFrameCLM_mul_adjoint_eq_one`, `isGOrthonormalBasis_adjoint_mul_gMixedFrameCLM_eq_one`, `gMixedFrameCLM_mem_unitary`, `isGOrthonormalBasis_iff_mem_unitary_of_eq_comp_adjoint`, `isGOrthonormalBasis_iff_gMixedFrameCLM_mem_unitary`, `isGOrthonormalBasis_iff_existsUnique_unitary_eq_comp_adjoint`, `gMixedFrameCLM_canonicalDualGFrame`, `canonicalDualGFrame_eq_comp_inv_of_eq_comp_adjoint`.

**Literature-linked results**

- *theorem, exact match* — Li-type and Zhu-type parameterization of all g-frames, Parseval g-frames, and dual g-frames via bounded/unitary operators. (38 declarations; Li 1995; Zhu 2008; Khosravi & Azandaryani 2014)

**Sources**: [Christensen 2003](https://doi.org/10.1007/978-0-8176-8224-8), *An Introduction to Frames and Riesz Bases*; [Conway 1985](https://doi.org/10.1007/978-1-4757-3828-5), *A Course in Functional Analysis*; [Li 1995](https://doi.org/10.1080/01630569508816668), *On general frame decompositions*; [Zhu 2008](https://doi.org/10.1007/s10114-008-6627-0), *Characterizations of g-frames and g-Riesz bases in Hilbert spaces*; [Khosravi & Azandaryani 2014](https://doi.org/10.1016/s0252-9602(14)60036-9), *Approximate duality of g-frames in Hilbert spaces*


### Generalized Frame Perturbation Stability and Positive Inverse Coercivity

`PaperLib.Analysis.GeneralizedFrame.Perturbation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/GeneralizedFrame/Perturbation.lean) · 23 public theorems · 1 definitions · 579 lines

Positive self-adjoint inverse-norm coercivity on inner product spaces, Hilding's power-sum inequality with sharp exponent characterization, and generalized frame stability under finite-partial-sum perturbations of frame terms and adjoint synthesis terms over an `RCLike` scalar field `𝕜` with arbitrary index type `ι` and dependent Hilbert-space fibers `K : ι → Type*`, building on `PaperLib.Analysis.NormedSpace.CasazzaChristensen`.

**Main declarations**

- Positive operator inverse-norm coercivity (`ContinuousLinearMap`): `ContinuousLinearMap.IsPositive.norm_sq_apply_le_opNorm_mul_re_inner`, `ContinuousLinearMap.IsPositive.ringInverse`, `ContinuousLinearMap.IsPositive.norm_sq_le_opNorm_ringInverse_mul_re_inner`.
- Hilding power-sum inequality and sharp exponent characterization (`Real`): `Real.hildingPowerConst`, `Real.hildingPowerConst_def`, `Real.hildingPowerConst_of_one_le`, `Real.hildingPowerConst_of_lt_one`, `Real.hildingPowerConst_of_le_one`, `Real.hildingPowerConst_one`, `Real.hildingPowerConst_zero`, `Real.hildingPowerConst_pos`, `Real.hildingPowerConst_nonneg`, `Real.rpow_inv_hildingPowerConst_mul_lt_one`, `Real.rpow_add_rpow_le_hildingPowerConst`, `Real.strictConvexOn_rpow_of_neg`, `Real.hildingPowerConst_mul_three_rpow_lt_of_neg`, `Real.forall_pos_rpow_add_rpow_le_hildingPowerConst_iff`, `Real.forall_nonneg_rpow_add_rpow_le_hildingPowerConst_iff`.
- Generalized frame perturbation stability (`InnerProductSpace`): `InnerProductSpace.IsGBesselWithBound.norm_sum_adjoint_apply_le`, `InnerProductSpace.IsGBesselWithBound.norm_sum_adjoint_self_le`, `InnerProductSpace.IsGFrameWithBounds.of_finset_frame_sub_le`, `InnerProductSpace.IsGFrame.of_finset_frame_sub_le`, `InnerProductSpace.IsGFrameWithBounds.of_finset_synthesis_sub_le`, `InnerProductSpace.IsGFrame.of_finset_synthesis_sub_le`.

**Literature-linked results**

- *theorem, exact match* — Paley-Wiener and Casazza-Christensen perturbation stability theorems for g-frames and g-Riesz bases (Sun 2006). (23 declarations; Casazza & Christensen 1997; Sun 2006)

**Sources**: [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Christensen 2003](https://doi.org/10.1007/978-0-8176-8224-8), *An Introduction to Frames and Riesz Bases*; [Casazza & Christensen 1997](https://doi.org/10.1007/bf02648883), *Perturbation of operators and applications to frame theory*; [Sun 2006](https://doi.org/10.1016/j.jmaa.2006.03.043), *Stability of g-frames*


### Operator Characterizations and Pseudoinverses for Generalized Frames

`PaperLib.Analysis.GeneralizedFrame.Pseudoinverse` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/GeneralizedFrame/Pseudoinverse.lean) · 21 public theorems · 2 definitions · 503 lines

Operator-theoretic characterizations of generalized Bessel families (g-Bessel), generalized frames (g-frames), and generalized Riesz bases (g-Riesz bases) via their bounded linear analysis and synthesis operators, together with closed-range properties, explicit Moore–Penrose pseudoinverse formulas, topological linear equivalences, and the frame-bound characterization of g-Riesz basis bounds. All results are proved under standard Lean axioms.

**Main declarations**

- Generalized Bessel operator characterizations (`InnerProductSpace`): `eq_gAnalysisCLM_of_apply`, `isGBessel_iff_exists_analysisCLM`, `eq_gSynthesisCLM_of_hasSum`, `isGBessel_iff_exists_synthesisCLM`.
- Generalized frame and g-Riesz basis operator characterizations (`InnerProductSpace`): `isGFrame_iff_isGBessel_and_surjective_gSynthesisCLM`, `isGFrame_iff_isGBessel_and_injective_closed_range_gAnalysisCLM`, `isGRieszBasis_iff_isGBessel_and_bijective_gSynthesisCLM`, `isGRieszBasis_iff_isGBessel_and_bijective_gAnalysisCLM`, `isClosed_range_gSynthesisCLM_of_isGFrame`, `isClosed_range_gAnalysisCLM_of_isGFrame`.
- Moore–Penrose pseudoinverses and g-Riesz basis equivalences (`InnerProductSpace`): `moorePenrose_gSynthesisCLM`, `moorePenrose_gSynthesisCLM_eq_gAnalysisCLM_canonicalDualGFrame`, `moorePenrose_gAnalysisCLM`, `moorePenrose_gAnalysisCLM_eq_gSynthesisCLM_canonicalDualGFrame`, `gSynthesisEquiv`, `coe_gSynthesisEquiv`, `gSynthesisEquiv_apply`, `gSynthesisEquiv_symm_toCLM`, `gAnalysisEquiv`, `coe_gAnalysisEquiv`, `gAnalysisEquiv_apply`, `gAnalysisEquiv_symm_toCLM`, `isGRieszBasisWithBounds_iff_isGRieszBasis_and_isGFrameWithBounds`.

**Literature-linked results**

- *theorem, exact match* — Pseudo-inverse identities, closed-range criteria, and Douglas range-factorization characterizations for g-frames. (21 declarations; Douglas 1966; Zhu 2008; Xiao, Zhu, Shu & Ding 2015)

**Sources**: [Christensen 2003](https://doi.org/10.1007/978-0-8176-8224-8), *An Introduction to Frames and Riesz Bases*; [Weidmann 1980](https://doi.org/10.1007/978-1-4612-6027-1), *Linear Operators in Hilbert Spaces*; [Douglas 1966](https://doi.org/10.1090/s0002-9939-1966-0203464-1), *On Majorization, Factorization, and Range Inclusion of Operators on Hilbert Space*; [Zhu 2008](https://doi.org/10.1007/s10114-008-6627-0), *Characterizations of g-frames and g-Riesz bases in Hilbert spaces*; [Xiao, Zhu, Shu & Ding 2015](https://doi.org/10.1216/rmj-2015-45-2-675), *G-frames with bounded linear operators*


### Vector-Valued Unilateral Shifts and Closed-Range Compactness Lemmas

`PaperLib.Analysis.GeneralizedFrame.Shift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/GeneralizedFrame/Shift.lean) · 45 public theorems · 8 definitions · 583 lines

This module provides two reusable operator-theoretic components:

1. **Vector-valued unilateral shifts** on the square-summable sequence space $\ell^2(\mathbb{N}; E)$ (`lp (fun _ : ℕ ↦ E) 2`): the isometric right shift `InnerProductSpace.lpRightShift` and contractive left shift `InnerProductSpace.lpLeftShift`, their coordinate formulas, powers, kernels, ranges, operator norms, and Hilbert-space adjoint duality.
2. **Closed-range and compact-operator structural lemmas** built directly on `TauCeti.Analysis.Fredholm.ClosedRange` and `TauCeti.Analysis.Fredholm.Adjoint`: automatic closedness of the range when supplemented by a finite-dimensional subspace, and finite-dimensionality of any closed range of a compact operator.

**Main declarations**

- `InnerProductSpace.lpRightShift`: the isometric unilateral right shift on `lp (fun _ : ℕ ↦ E) 2`.
- `InnerProductSpace.lpRightShift_def`, `InnerProductSpace.lpRightShift_apply_zero`, `InnerProductSpace.lpRightShift_apply_succ`, `InnerProductSpace.norm_lpRightShift_apply`, `InnerProductSpace.opNorm_lpRightShift_le`, `InnerProductSpace.opNorm_lpRightShift_of_nontrivial`, `InnerProductSpace.injective_lpRightShift`, `InnerProductSpace.lpRightShift_single`, `InnerProductSpace.lpRightShift_pow_apply_add`, `InnerProductSpace.lpRightShift_pow_apply_of_lt`, `InnerProductSpace.not_surjective_lpRightShift`, `InnerProductSpace.mem_range_lpRightShift_iff`, `InnerProductSpace.isClosed_range_lpRightShift`.
- `InnerProductSpace.lpLeftShift`: the contractive unilateral left shift on `lp (fun _ : ℕ ↦ E) 2`.
- `InnerProductSpace.lpLeftShift_def`, `InnerProductSpace.lpLeftShift_apply`, `InnerProductSpace.norm_lpLeftShift_apply_le`, `InnerProductSpace.opNorm_lpLeftShift_le`, `InnerProductSpace.opNorm_lpLeftShift_of_nontrivial`, `InnerProductSpace.surjective_lpLeftShift`, `InnerProductSpace.lpLeftShift_single_zero`, `InnerProductSpace.lpLeftShift_single_succ`, `InnerProductSpace.lpLeftShift_comp_lpRightShift`, `InnerProductSpace.lpLeftShift_lpRightShift`, `InnerProductSpace.lpRightShift_lpLeftShift_apply_zero`, `InnerProductSpace.lpRightShift_lpLeftShift_apply_succ`, `InnerProductSpace.not_injective_lpLeftShift`, `InnerProductSpace.mem_ker_lpLeftShift_iff`.
- `InnerProductSpace.inner_lpRightShift_left`, `InnerProductSpace.adjoint_lpRightShift`, `InnerProductSpace.adjoint_lpLeftShift`.
- `ContinuousLinearMap.isClosed_range_of_sup_eq_top_of_finiteDimensional`, `ContinuousLinearMap.isClosed_range_of_range_sup_eq_top`: closedness of the range of a bounded Banach-space operator whose range plus a finite-dimensional subspace spans the codomain.
- `ContinuousLinearMap.finiteDimensional_range_of_isCompact_of_isClosed_range`, `ContinuousLinearMap.isClosed_range_iff_finiteDimensional_of_isCompact`: a compact operator with closed range has finite-dimensional range.

**Literature-linked results**

- *theorem, close match* — Closed-range, Fredholm/co-isometry, and non-Riesz shift g-frame witnesses. (45 declarations; Douglas 1966; Xiao, Zhu, Shu & Ding 2015; Wang & Zhu 2009)

**Sources**: [Christensen 2003](https://doi.org/10.1007/978-0-8176-8224-8), *An Introduction to Frames and Riesz Bases*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Douglas 1966](https://doi.org/10.1090/s0002-9939-1966-0203464-1), *On Majorization, Factorization, and Range Inclusion of Operators on Hilbert Space*; [Xiao, Zhu, Shu & Ding 2015](https://doi.org/10.1216/rmj-2015-45-2-675), *G-frames with bounded linear operators*; [Wang & Zhu 2009](https://doi.org/10.1007/s10114-009-7615-8), *G-frames and g-frame sequences in Hilbert spaces*


