# Continuous Frame

Area `PaperLib.Analysis.ContinuousFrame` of DeepMind's PaperLib: 14 modules, 1,101 public theorems, 166 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 51 | Continuous Parseval Frames, Multiplicative Entropy, and Uncertainty Principles |
| `Biframe` | 114 | Continuous K-Frames, Continuous Biframes, and Controlled Continuous Frames |
| `CStarAlgebra` | 34 | Continuous Frames in Ordered Star Algebras, Block-Matrix C*-Algebras, and Hilbert Modules |
| `Defs` | 96 | Continuous Frames, Continuous $L$-Frames, and Continuous Generalized Frames |
| `DirectIntegral` | 64 | Measurable Hilbert Bundles and Direct-Integral $L^2$ Spaces |
| `Dual` | 51 | Dual Continuous Frames, Canonical Duals, Cross-Gram Bounds, and Tensor Lifting |
| `Euclidean` | 106 | Euclidean Continuous Frames, Gramians, and Frame Topology |
| `Extended` | 79 | Extended Test-Space Pairings and Block-Diagonal Frame Operators |
| `FrameOperator` | 68 | Continuous Frame Operators, Loewner Bounds, and Spectral Trace Formulas |
| `Measurable` | 115 | Continuous Bessel Families, Continuous Frames, and Frame Operators |
| `Normalized` | 164 | Continuous Bessel Families and Continuous Frames |
| `Operators` | 54 | Continuous Generalized Frame Operators and Canonical Duals |
| `OptimalBounds` | 34 | Optimal Bounds, Dense Bessel Extensions, and Canonical Duals for Continuous Frames |
| `SymmetricTensor` | 71 | Hilbert Tensor Powers and Symmetric Tensor Subspaces for Continuous Frames |

### Continuous Parseval Frames, Multiplicative Entropy, and Uncertainty Principles

`PaperLib.Analysis.ContinuousFrame.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ContinuousFrame/Basic.lean) · 51 public theorems · 8 definitions · 822 lines

Flags: 2 formalization caveats

This module develops continuous Parseval frames in inner product spaces over `𝕜` (`[RCLike 𝕜]`, without any finite-dimensionality assumption), unit-bounded frame families, nonvanishing unit support sets, submultiplicative decreasing entropy kernels on `(0, 1]`, continuous frame `φ`-entropy (in both extended nonnegative `ℝ≥0∞` and real Bochner-integral `ℝ` formulations), continuous-frame mutual coherence, and the Buzano-based multiplicative entropic uncertainty principle (Ali–Antoine–Gazeau 1993, Kaiser 2011, Krishna 2024).

**Main declarations**

- `InnerProductSpace.IsContinuousParsevalFrame`, `isContinuousParsevalFrame_def`, `isContinuousParsevalFrame_iff`, `IsContinuousParsevalFrame.measurable_inner`, `IsContinuousParsevalFrame.integrable_norm_inner_sq`, `IsContinuousParsevalFrame.integral_norm_inner_sq`, `IsContinuousParsevalFrame.lintegral_norm_inner_sq`, `IsContinuousParsevalFrame.nonempty_of_norm_eq_one`, `isContinuousParsevalFrame_count_iff_isParseval`, `isContinuousParsevalFrame_orthonormalBasis`: continuous Parseval frames and counting-measure / orthonormal-basis bridges.
- `InnerProductSpace.IsOneBounded`, `isOneBounded_def`, `isOneBounded_iff`, `IsOneBounded.norm_le_one`, `IsOneBounded.norm_inner_sq_le_one`, `isOneBounded_orthonormalBasis`, `isOneBounded_of_isParseval`: `1`-bounded frame families.
- `InnerProductSpace.frameUnitSupport`, `frameUnitSupport_def`, `mem_frameUnitSupport_iff`, `mem_frameUnitSupport_norm_inner_sq_mem_Ioc`: unit vectors with everywhere-nonzero frame coefficients.
- `InnerProductSpace.IsSubmultiplicativeDecreasingOnIoc`, `isSubmultiplicativeDecreasingOnIoc_def`, `isSubmultiplicativeDecreasingOnIoc_iff`, `IsSubmultiplicativeDecreasingOnIoc.pos`, `IsSubmultiplicativeDecreasingOnIoc.continuousOn`, `IsSubmultiplicativeDecreasingOnIoc.antitoneOn`, `IsSubmultiplicativeDecreasingOnIoc.mul_le`, `isSubmultiplicativeDecreasingOnIoc_rpow_neg`, `isSubmultiplicativeDecreasingOnIoc_inv`, `isSubmultiplicativeDecreasingOnIoc_const`: submultiplicative decreasing entropy kernels on `(0, 1]`.
- `InnerProductSpace.framePhiEntropy`, `framePhiEntropy_def`, `InnerProductSpace.framePhiEntropyReal`, `framePhiEntropyReal_def`, `measurable_norm_inner_sq_mul_phi`, `framePhiEntropyReal_nonneg`, `framePhiEntropy_eq_ofReal_framePhiEntropyReal`, `framePhiEntropyReal_count`: continuous frame `φ`-entropy in `ℝ≥0∞` and `ℝ`.
- `InnerProductSpace.continuousFrameCoherence`, `continuousFrameCoherence_def`, `norm_inner_le_continuousFrameCoherence`, `continuousFrameCoherence_nonneg`, `continuousFrameCoherence_le_one`, `continuousFrameCoherence_symm`, `half_one_add_continuousFrameCoherence_sq_mem_Ioc`: mutual coherence of continuous frames.
- `InnerProductSpace.ofReal_phi_le_framePhiEntropy_mul`, `InnerProductSpace.phi_le_framePhiEntropyReal_mul`, `InnerProductSpace.phi_le_sum_mul_sum_of_isParseval`: multiplicative entropic uncertainty principles for continuous Parseval frames (`ℝ≥0∞` and `ℝ`) and finite Parseval frames.
- Concrete examples: `InnerProductSpace.continuousFrameCoherence_basisFun_hadamardBasisTwo`, `InnerProductSpace.dyadicParsevalFrame`, `InnerProductSpace.isContinuousParsevalFrame_dyadicParsevalFrame`, `InnerProductSpace.not_integrable_dyadicParsevalFrame_invSq`, `InnerProductSpace.framePhiEntropy_dyadicParsevalFrame_invSq_eq_top`.

**Literature-linked results**

- *theorem, close match* — Establishes measurability, L²-integrability, and discrete-to-continuous Parseval frame identities. (19 declarations; Ali, Antoine & Gazeau 1993; Ali, Antoine & Gazeau 2000)
- *theorem, close match* — Proves multiplicative φ-entropy uncertainty bounds via Buzano-type coherence estimates and exhibits Hadamard and dyadic sharpness witnesses. (36 declarations; Fujii & Kubo 1993; Rastegin 2023; Kaiser 2010)

**Sources**: [Christensen 2016](https://doi.org/10.1007/978-3-319-25613-9), *An Introduction to Frames and Riesz Bases*; [Ali, Antoine & Gazeau 1993](https://doi.org/10.1006/aphy.1993.1016), *Continuous Frames in Hilbert Space*; [Ali, Antoine & Gazeau 2000](https://doi.org/10.1007/978-1-4612-1258-4), *Coherent States, Wavelets and Their Generalizations*; [Fujii & Kubo 1993](https://doi.org/10.1090/s0002-9939-1993-1088441-x), *Buzano's Inequality and Bounds for Roots of Algebraic Equations*; [Rastegin 2023](https://doi.org/10.1098/rspa.2022.0546), *Entropic uncertainty relations from equiangular tight frames and their applications*; [Kaiser 2010](https://doi.org/10.1007/978-0-8176-8111-1), *A Friendly Guide to Wavelets*


### Continuous K-Frames, Continuous Biframes, and Controlled Continuous Frames

`PaperLib.Analysis.ContinuousFrame.Biframe` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ContinuousFrame/Biframe.lean) · 114 public theorems · 21 definitions · 1,013 lines

Weak measurability, continuous `K`-frames, continuous biframes, continuous `K`-biframes, and `P`- and `(P, Q)`-controlled continuous (`K`-)frames over `𝕜` (`[RCLike 𝕜]`) and an arbitrary measure space `(Ω, μ)`, building on the classical continuous Bessel and continuous frame predicates in `PaperLib.Analysis.ContinuousFrame.Defs`.

**Main declarations**

- Weak measurability: `IsWeaklyMeasurableInner`, `isWeaklyMeasurableInner_iff_inner_left`, `.aestronglyMeasurable_inner_right`, `.aestronglyMeasurable_inner_left`, `.comp_clm`.
- Continuous `K`-frames: `IsContinuousKFrameWithBounds`, `IsContinuousKFrame`, `.isContinuousBesselWithBound`, `.isContinuousLFrameWithBounds`.
- Continuous biframes & `K`-biframes: `IsContinuousKBiframeBesselWithBound`, `IsContinuousBiframeWithBounds`, `IsContinuousBiframe`, `IsTightContinuousBiframeWithBound`, `IsTightContinuousBiframe`, `IsParsevalContinuousBiframe`, `IsContinuousKBiframeWithBounds`, `IsContinuousKBiframe`, `IsTightContinuousKBiframeWithBound`, `IsTightContinuousKBiframe`, `IsParsevalContinuousKBiframe`.
- Controlled frames & bridges: `IsControlledContinuousFrameWithBounds`, `IsControlledContinuousFrame`, `IsTwoControlledContinuousFrameWithBounds`, `IsTwoControlledContinuousFrame`, `IsControlledContinuousKFrameWithBounds`, `IsTwoControlledContinuousKFrameWithBounds`, `isContinuousKBiframeWithBounds_self_iff`, `isContinuousBiframeWithBounds_self_iff`, `isContinuousKBiframeWithBounds_iff_complexOrder`, `IsContinuousKBiframeWithBounds.isContinuousFrameWithBounds_of_self_of_surjective`.
- Witnesses: `stdFinTwo`, `isParsevalContinuousFrame_stdFinTwo`, `isParsevalContinuousBiframe_stdFinTwo`, `exists_parsevalContinuousKBiframe_self_not_isContinuousFrame_finTwo`, `not_isContinuousBessel_const_volume_finTwo`.

**Literature-linked results**

- *theorem, close match* — Establishes measurability, Bessel-bound hierarchies, and continuous L-frame reductions for continuous K-frames. (29 declarations; Găvruţa 2011; Asgari & Rahimi 2014)
- *theorem, close match* — Proves equivalence between controlled continuous frames, continuous biframes, and surjective K-frame reductions with two-dimensional witnesses. (85 declarations; Balázs, Antoine & Gryboś 2010; Găvruţa 2011)

**Sources**: [Ali, Antoine & Gazeau 2000](https://doi.org/10.1007/978-1-4612-1258-4), *Coherent States, Wavelets and Their Generalizations*; [Găvruţa 2011](https://doi.org/10.1016/j.acha.2011.07.006), *Frames for operators*; [Asgari & Rahimi 2014](https://doi.org/10.1142/s0219025714500131), *Generalized frames for operators in Hilbert spaces*; [Balázs, Antoine & Gryboś 2010](https://doi.org/10.1142/s0219691310003377), *Weighted and Controlled Frames: Mutual Relationship and First Numerical Properties*


### Continuous Frames in Ordered Star Algebras, Block-Matrix C*-Algebras, and Hilbert Modules

`PaperLib.Analysis.ContinuousFrame.CStarAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ContinuousFrame/CStarAlgebra.lean) · 34 public theorems · 12 definitions · 944 lines

Flags: 1 formalization caveat

Foundations of continuous Bessel families, continuous frames, continuous tight frames, and continuous Parseval frames in ordered star algebras, finite-dimensional block-matrix `C*`-algebras `∏ j : Fin r, Matrix (Fin (n j)) (Fin (n j)) 𝕜`, and Hilbert `C*`-modules over `RCLike` scalar fields `𝕜`.

**Main declarations**

- Ordered star algebras (`CStarAlgebra`): `CStarAlgebra.IsContinuousBesselFamily`, `CStarAlgebra.IsContinuousFrame`, `CStarAlgebra.IsContinuousTightFrame`, `CStarAlgebra.IsContinuousParsevalFrame`, `CStarAlgebra.IsContinuousFrame.isContinuousBesselFamily`, `CStarAlgebra.IsContinuousFrame.smul`, `CStarAlgebra.isContinuousFrame_iff_integral_star_mul`.
- Finite-dimensional block-matrix `C*`-algebras (`CStarAlgebra`): `CStarAlgebra.BlockMatrixAlgebra`, `CStarAlgebra.blockFrameIntegral`, `CStarAlgebra.memLp_blockMatrix_iff_integrable_star_mul`, `CStarAlgebra.integrable_star_mul_of_memLp`, `CStarAlgebra.blockMatrixContinuousFrame_iff_isUnit_integral`, `CStarAlgebra.blockMatrixContinuousFrame_iff_det_pos`, `CStarAlgebra.blockMatrixContinuousTightFrame_iff_integral_eq`.
- Hilbert `C*`-modules (`CStarModule`): `CStarModule.IsContinuousHilbertModuleBessel`, `CStarModule.IsContinuousHilbertModuleFrame`, `CStarModule.IsContinuousHilbertModuleFrame.isContinuousHilbertModuleBessel`, `CStarModule.IsContinuousHilbertModuleFrame.smul`.
- Concrete witnesses (`CStarAlgebra`): `CStarAlgebra.blockMatrixUnitWitness`, `CStarAlgebra.isContinuousParsevalFrame_blockMatrixUnitWitness`, `CStarAlgebra.not_isContinuousFrame_blockMatrixZeroWitness`.

**Literature-linked results**

- *theorem, close match* — Characterizes continuous C*-frames and block-matrix C*-frames via positive-semidefinite frame integrals, invertibility, and determinant criteria. (28 declarations; Paulsen 2003; Bhatia 1997)
- *theorem, close match* — Establishes scaling stability and Bessel bounds for continuous frames in Hilbert C*-modules. (6 declarations; Raeburn & Thompson 2002; Arambašić 2006)

**Sources**: [Lance 1995](https://doi.org/10.1017/cbo9780511526206), *Hilbert C*-Modules*; [Bhatia 1997](https://doi.org/10.1007/978-1-4612-0653-8), *Matrix Analysis*; [Paulsen 2003](https://doi.org/10.1017/cbo9780511546631), *Completely Bounded Maps and Operator Algebras*; [Han, Jing, Larson & Mohapatra 2008](https://doi.org/10.1016/j.jmaa.2008.01.013), *Riesz bases and their dual modular frames in Hilbert C*-modules*; [Raeburn & Thompson 2002](https://doi.org/10.1090/s0002-9939-02-06787-4), *Countably generated Hilbert modules, the Kasparov Stabilisation Theorem, and frames in Hilbert modules*; [Arambašić 2006](https://doi.org/10.1090/s0002-9939-06-08498-x), *On frames for countably generated Hilbert C*-modules*


### Continuous Frames, Continuous $L$-Frames, and Continuous Generalized Frames

`PaperLib.Analysis.ContinuousFrame.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ContinuousFrame/Defs.lean) · 96 public theorems · 21 definitions · 980 lines

Definitions, structural bridges, and domain-authentic infinite-dimensional witnesses for continuous Bessel families, continuous frames, tight and Parseval continuous frames, continuous $L$-frames, continuous $g$-Bessel families, continuous $g$-frames, tight and Parseval continuous $g$-frames, continuous $L$-$g$-frames, and Dixmier weakly measurable operator families over an `RCLike` scalar field `𝕜`.

**Main declarations**

- Classical continuous frames & continuous $L$-frames (`InnerProductSpace`): `IsContinuousBesselWithBound`, `IsContinuousBessel`, `IsContinuousFrameWithBounds`, `IsContinuousFrame`, `IsTightContinuousFrameWithBound`, `IsTightContinuousFrame`, `IsParsevalContinuousFrame`, `IsContinuousLFrameWithBounds`, `IsContinuousLFrame`.
- Continuous $g$-frames, continuous $L$-$g$-frames & measurability (`InnerProductSpace`): `IsContinuousGBesselWithBound`, `IsContinuousGBessel`, `IsContinuousGFrameWithBounds`, `IsContinuousGFrame`, `IsTightContinuousGFrameWithBound`, `IsTightContinuousGFrame`, `IsParsevalContinuousGFrame`, `IsContinuousLGFrameWithBounds`, `IsContinuousLGFrame`, `IsMeasurableGFamily`, `IsMeasurableContinuousGBessel`, `IsMeasurableGFamily.isSquareIntegrableFiberSection_apply`.
- Scalar, counting-measure, and operator bridges (`InnerProductSpace`): `isContinuousGBesselWithBound_scalarGFamily_iff`, `isContinuousGFrameWithBounds_scalarGFamily_iff`, `isContinuousLGFrameWithBounds_scalarGFamily_iff`, `isContinuousGBesselWithBound_count_iff`, `isContinuousGFrameWithBounds_count_iff`, `isTightContinuousGFrameWithBound_count_iff`, `isParsevalContinuousGFrame_count_iff`, `IsContinuousGFrameWithBounds.isContinuousLGFrameWithBounds_id`, `isContinuousLGFrameWithBounds_id_iff`, `IsContinuousLGFrameWithBounds.isContinuousGFrameWithBounds_of_bound_below`, `IsContinuousLGFrameWithBounds.isContinuousGFrameWithBounds_of_isUnit`.
- Non-degenerate infinite-dimensional continuous witness & negative witness (`InnerProductSpace`): `lpTailProj`, `isClosed_range_lpTailProj`, `not_isUnit_lpTailProj`, `exists_measurable_isContinuousLGFrameWithBounds_lp_Icc`, `not_isContinuousGFrame_zero`.

**Literature-linked results**

- *theorem, close match* — Proves foundational inequalities, monotonicity, and discrete/continuous equivalences for continuous frames and L-frames. (19 declarations; Ali, Antoine & Gazeau 1993; Gabardo & Han 2003; Christensen 2003)
- *theorem, close match* — Establishes scalar-family and countable specializations, Lg-frame equivalences, and closed-range witnesses for continuous g-frames. (77 declarations; Zhu 2008; Khosravi & Khosravi 2008; Askari-Hemmat, Dehghan & Radjabalipour 2000)

**Sources**: [Gröchenig 2001](https://doi.org/10.1007/978-1-4612-0003-1), *Foundations of Time-Frequency Analysis*; [Ali, Antoine & Gazeau 1993](https://doi.org/10.1006/aphy.1993.1016), *Continuous Frames in Hilbert Space*; [Gabardo & Han 2003](https://doi.org/10.1023/a:1021312429186), *Frames Associated with Measurable Spaces*; [Christensen 2003](https://doi.org/10.1007/978-0-8176-8224-8), *An Introduction to Frames and Riesz Bases*; [Zhu 2008](https://doi.org/10.1007/s10114-008-6627-0), *Characterizations of g-frames and g-Riesz bases in Hilbert spaces*; [Khosravi & Khosravi 2008](https://doi.org/10.1142/s0219691308002458), *Fusion Frames and g-Frames in Hilbert C*-Modules*; [Askari-Hemmat, Dehghan & Radjabalipour 2000](https://doi.org/10.1090/s0002-9939-00-05689-6), *Generalized frames and their redundancy*


### Measurable Hilbert Bundles and Direct-Integral $L^2$ Spaces

`PaperLib.Analysis.ContinuousFrame.DirectIntegral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ContinuousFrame/DirectIntegral.lean) · 64 public theorems · 11 definitions · 1,383 lines

This module develops Dixmier measurable Hilbert fields over an `RCLike` scalar field `𝕜`, almost-everywhere measurable and square-integrable sections, pointwise Gram–Schmidt measurability of fiberwise inner products and norms, completeness of the direct-integral $L^2$ Hilbert space `InnerProductSpace.FiberDirectIntegralL2`, restriction projections onto measurable subsets, product-bundle interleaving, and bounded decomposable operator fields.

**Main declarations**

- Measurable Hilbert fields & sections (`InnerProductSpace`): `IsMeasurableFiberSeq`, `isMeasurableFiberSeq_def`, `isMeasurableFiberSeq_iff`, `IsAEMeasurableFiberSection`, `isAEMeasurableFiberSection_def`, `isAEMeasurableFiberSection_iff`, `isAEMeasurableFiberSection_zero`, `IsAEMeasurableFiberSection.add`, `IsAEMeasurableFiberSection.neg`, `IsAEMeasurableFiberSection.sub`, `IsAEMeasurableFiberSection.smul`, `IsAEMeasurableFiberSection.congr`, `IsAEMeasurableFiberSection.fiberTrunc`, `IsAEMeasurableFiberSection.mono_measure`, `IsAEMeasurableFiberSection.restrict`, `IsMeasurableFiberSeq.isAEMeasurableFiberSection_apply`, `IsMeasurableFiberSeq.tendsto_sum_gramSchmidtNormed_inner`, `IsMeasurableFiberSeq.aestronglyMeasurable_inner`, `IsMeasurableFiberSeq.aestronglyMeasurable_norm`, `IsMeasurableFiberSeq.aestronglyMeasurable_norm_sq`.
- Separable constant fibers, product interleaving & witnesses (`InnerProductSpace`): `isMeasurableFiberSeq_const_field`, `exists_isMeasurableFiberSeq_const`, `isAEMeasurableFiberSection_const_iff`, `interleaveFiberSeq`, `IsMeasurableFiberSeq.prod`, `isAEMeasurableFiberSection_interleave_iff`, `not_isMeasurableFiberSeq_zero`.
- Direct-integral $L^2$ Hilbert space & operators (`InnerProductSpace`): `fiberTrunc`, `IsSquareIntegrableFiberSection`, `isSquareIntegrableFiberSection_def`, `isSquareIntegrableFiberSection_iff`, `isSquareIntegrableFiberSection_zero`, `IsSquareIntegrableFiberSection.add`, `IsSquareIntegrableFiberSection.neg`, `IsSquareIntegrableFiberSection.sub`, `IsSquareIntegrableFiberSection.smul`, `IsSquareIntegrableFiberSection.fiberTrunc`, `IsSquareIntegrableFiberSection.mono_measure`, `IsSquareIntegrableFiberSection.restrict`, `IsSquareIntegrableFiberSection.congr`, `IsMeasurableFiberSeq.integrable_inner`, `fiberDirectIntegralSetoid`, `FiberDirectIntegralL2`, `FiberDirectIntegralL2.mk`, `FiberDirectIntegralL2.mk_eq_mk_iff`, `FiberDirectIntegralL2.inner_mk_mk`, `FiberDirectIntegralL2.norm_mk`, `FiberDirectIntegralL2.norm_sq_mk`, `FiberDirectIntegralL2.instCompleteSpace`, `FiberDirectIntegralL2.restrictCLM`, `FiberDirectIntegralL2.restrictCLM_mk`, `FiberDirectIntegralL2.norm_restrictCLM_le`, `FiberDirectIntegralL2.inner_restrictCLM_mk`, `FiberDirectIntegralL2.adjoint_restrictCLM`, `IsBoundedMeasurableFiberOp`, `decomposableFiberOp`, `decomposableFiberOp_mk`, `norm_decomposableFiberOp_le`.

**Literature-linked results**

- *theorem, close match* — Establishes measurability, Hilbert-space inner products, restriction projections, and operator norm bounds on direct-integral L² spaces. (64 declarations; Takesaki 2003; Stratila & Zsido 2019; Folland 2015)

**Sources**: [Kadison & Ringrose 1992](https://doi.org/10.1007/978-1-4612-2968-1), *Fundamentals of the Theory of Operator Algebras*; [Takesaki 2003](https://doi.org/10.1007/978-3-662-10451-4), *Theory of Operator Algebras II*; [Stratila & Zsido 2019](https://doi.org/10.1017/9781108654975), *Lectures on von Neumann Algebras*; [Folland 2015](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*


### Dual Continuous Frames, Canonical Duals, Cross-Gram Bounds, and Tensor Lifting

`PaperLib.Analysis.ContinuousFrame.Dual` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ContinuousFrame/Dual.lean) · 51 public theorems · 3 definitions · 826 lines

Flags: 2 formalization caveats

Dual continuous frames, automatic lower frame bounds, canonical dual and canonical Parseval continuous frames, minimal `L²`-coefficient energy, finite-dimensional operator trace representation, dual diagonal trace and cross-Gram lower bounds, lifting of continuous Bessel families to `TensorPower.SymmetricHilbertTensor` with higher-order Gram bounds and tightness rigidity, and concrete witnesses on `([0, 2π], volume)`.

**Main declarations**

- Dual continuous frames (`InnerProductSpace`): `IsDualContinuousFrame`, `isDualContinuousFrame_def`, `isDualContinuousFrame_iff`, `isDualContinuousFrame_iff_inner`, `IsDualContinuousFrame.symm`, `isDualContinuousFrame_comm`, `IsDualContinuousFrame.le_integral_norm_inner_sq`, `IsDualContinuousFrame.isContinuousFrameWith_of_bessel`, `IsDualContinuousFrame.isWeaklyMeasurableContinuousFrame`.
- Canonical Parseval and canonical dual continuous frames (`InnerProductSpace`): `canonicalParsevalContinuousFrame`, `canonicalDualContinuousFrame`, `canonicalParsevalContinuousFrame_isContinuousBesselFamily`, `continuousAnalysisCLM_canonicalParsevalContinuousFrame`, `continuousFrameOp_canonicalParsevalContinuousFrame`, `isWeaklyMeasurableParsevalContinuousFrame_canonicalParsevalContinuousFrame`, `canonicalDualContinuousFrame_isContinuousBesselFamily`, `continuousAnalysisCLM_canonicalDualContinuousFrame`, `continuousFrameOp_canonicalDualContinuousFrame`, `isDualContinuousFrame_canonicalDualContinuousFrame`, `isContinuousFrameWith_canonicalDualContinuousFrame`, `canonicalParsevalContinuousFrame_count_eq`, `canonicalDualContinuousFrame_count_eq`.
- Minimal `L²`-energy, trace representation, and cross-Gram (`InnerProductSpace`): `integral_norm_inner_sq_eq_canonicalDual_add`, `integral_norm_inner_sq_canonicalDual_le`, `forall_integral_norm_inner_sq_eq_canonicalDual_iff`, `integrable_inner_canonicalParseval_apply`, `trace_eq_integral_canonicalParseval`, `integrable_inner_dual`, `integral_inner_dual_eq_finrank`, `integral_inner_dual_symm_eq_finrank`, `finrank_le_integral_integral_norm_inner_dual_sq`.
- Symmetric tensor lifting (`TensorPower`): `isContinuousBesselWith_pureSymHilbertTensor`, `isContinuousBesselFamily_pureSymHilbertTensor`, `integrable_norm_pow_two_mul_of_isNormalizedFamily`, `isContinuousBesselFamily_pureSymHilbertTensor_of_isNormalizedFamily`, `trace_continuousFrameOp_pureSymHilbertTensor`, `re_trace_continuousFrameOp_pureSymHilbertTensor`, `trace_continuousFrameOp_pureSymHilbertTensor_sq`, `re_trace_continuousFrameOp_pureSymHilbertTensor_sq`, `integral_integral_norm_inner_pow_ge`, `integral_integral_norm_inner_pow_eq_iff_isTightContinuousFrameWith`, `integral_integral_norm_inner_pow_eq_iff_isTightContinuousFrame`, `integral_integral_norm_inner_pow_ge_of_isNormalizedFamily`.
- Concrete non-vacuity witnesses (`InnerProductSpace`): `continuousFrameOp_circleContinuousFrame`, `trace_continuousFrameOp_circleContinuousFrame`, `canonicalParsevalContinuousFrame_circleContinuousFrame`.

**Literature-linked results**

- *theorem, close match* — Establishes dual synthesis-analysis reconstruction identities, optimality of the canonical dual in L²-norm, and trace-rank formulas. (39 declarations; Ali, Antoine & Gazeau 1993; Gabardo & Han 2003)
- *theorem, close match* — Proves tensor-power trace bounds and Welch-type frame potential lower bounds with equality characterizing tight continuous frames. (12 declarations; Renes, Blume-Kohout, Scott & Caves 2004; Welch 1974; Waldron 2018)

**Sources**: [Christensen 2016](https://doi.org/10.1007/978-3-319-25613-9), *An Introduction to Frames and Riesz Bases*; [Ali, Antoine & Gazeau 1993](https://doi.org/10.1006/aphy.1993.1016), *Continuous Frames in Hilbert Space*; [Gabardo & Han 2003](https://doi.org/10.1023/a:1021312429186), *Frames Associated with Measurable Spaces*; [Renes, Blume-Kohout, Scott & Caves 2004](https://doi.org/10.1063/1.1737053), *Symmetric informationally complete quantum measurements*; [Welch 1974](https://doi.org/10.1109/tit.1974.1055219), *Lower bounds on the maximum cross correlation of signals (Corresp.)*; [Waldron 2018](https://doi.org/10.1007/978-0-8176-4815-2), *An Introduction to Finite Tight Frames*


### Euclidean Continuous Frames, Gramians, and Frame Topology

`PaperLib.Analysis.ContinuousFrame.Euclidean` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ContinuousFrame/Euclidean.lean) · 106 public theorems · 17 definitions · 1,486 lines

Flags: 3 formalization caveats

Coordinate isomorphism `Lp (EuclideanSpace 𝕜 (Fin n)) 2 μ ≃ₗᵢ[𝕜] PiLp 2 (fun _ : Fin n ↦ Lp 𝕜 2 μ)`, Gramian representations of Euclidean and extended Rayleigh quotients, Richter PSD trace bounds, characterizations of Euclidean continuous frames and Parseval frames, diagonal dominance in `Fin 2`, Hilbert-space tuple topology, Euclidean frame-set topology, and `Fin 2` witnesses.

**Main declarations**

- Coordinate isomorphism & Gramians (`InnerProductSpace`): `lpEuclideanEquiv`, `lpEuclideanEquiv_apply`, `lpEuclideanEquiv_symm_apply`, `coeFn_lpEuclideanEquiv_apply`, `coeFn_lpEuclideanEquiv_symm`, `lpCoord`, `continuous_lpCoord`, `lpGram`, `continuous_lpGram`, `isHermitian_lpGram`, `posSemidef_lpGram`, `continuous_det_lpGram`.
- Rayleigh quotients & Richter trace bounds (`InnerProductSpace`): `continuousFrameQuotient`, `lpFrameQuotient`, `lpExtendedFrameQuotient`, `lpFrameQuotient_eq_sum_div`, `lpFrameQuotient_eq_re_trace_div`, `ofReal_lpFrameQuotient_eq_trace_div`, `lpFrameQuotient_eq_norm_sum_conj_smul_sq_div`, `lpExtendedFrameQuotient_eq_sum_div`, `lpExtendedFrameQuotient_eq_re_trace_div`, `ofReal_lpExtendedFrameQuotient_eq_trace_div`, `minEigenvalue`, `maxEigenvalue`, `re_trace_mul_nonneg_of_posSemidef`, `minEigenvalue_mul_re_trace_le_re_trace_mul`, `re_trace_mul_le_maxEigenvalue_mul_re_trace`, `minEigenvalue_le_lpFrameQuotient`, `minEigenvalue_le_lpExtendedFrameQuotient`, `minEigenvalue_pos_of_posSemidef_of_det_ne_zero`.
- Characterizations of Euclidean frames (`InnerProductSpace`): `forall_measurable_inner_euclidean_iff_measurable`, `isMeasurableContinuousBessel_euclidean_iff_memLp`, `isMeasurableContinuousFrame_euclidean_iff_memLp_and_quotient`, `isMeasurableContinuousFrame_euclidean_iff_linearIndependent`, `isMeasurableContinuousFrame_coeFn_iff_linearIndependent`, `isMeasurableContinuousFrame_coeFn_iff_det_ne_zero`, `isMeasurableContinuousFrame_coeFn_iff_re_det_pos`, `isMeasurableContinuousParsevalFrame_euclidean_iff_gram_eq_one`, `isMeasurableContinuousParsevalFrame_coeFn_iff_lpGram_eq_one`, `isMeasurableContinuousFrame_finTwo_of_norm_inner_lt_min`.
- Topology & witnesses (`InnerProductSpace`): `exists_linearIndependent_of_le_rank`, `exists_orthonormal_of_le_rank`, `exists_orthonormal_mem_orthogonal_of_add_le_rank`, `continuous_gram`, `isOpen_setOf_linearIndependent_fin`, `isClosed_setOf_orthonormal_fin`, `dense_setOf_linearIndependent_fin_of_le_rank`, `polygonal_connected_setOf_linearIndependent_fin_of_three_mul_le_rank`, `joinedIn_polygonal_setOf_linearIndependent_fin_of_three_mul_le_rank`, `isPathConnected_setOf_linearIndependent_fin_of_three_mul_le_rank`, `isPathConnected_setOf_orthonormal_fin_of_three_mul_le_rank`, `continuousFrameSetLp`, `continuousParsevalFrameSetLp`, `isOpen_continuousFrameSetLp`, `nonempty_continuousFrameSetLp_of_le_rank`, `dense_continuousFrameSetLp_of_le_rank`, `polygonal_connected_continuousFrameSetLp_of_three_mul_le_rank`, `isPathConnected_continuousFrameSetLp_of_three_mul_le_rank`, `isClosed_continuousParsevalFrameSetLp`, `isBounded_continuousParsevalFrameSetLp`, `nonempty_continuousParsevalFrameSetLp_of_le_rank`, `isPathConnected_continuousParsevalFrameSetLp_of_three_mul_le_rank`, `continuousParsevalUnitLp`, `continuousParsevalUnitLp_mem_continuousParsevalFrameSetLp`, `finTwoSharpFrame`, `finTwoSharpFrame_mem_continuousFrameSetLp`, `not_norm_inner_lt_min_finTwoSharpFrame`, `continuousFrameSetLp_unit_eq_empty`, `not_isConnected_continuousFrameSetLp_finTwo_count`, `not_isConnected_continuousParsevalFrameSetLp_finTwo_count`.

**Literature-linked results**

- *theorem, close match* — Relates Euclidean continuous frames and tight frames to Gramian eigenvalues, Rayleigh quotients, and positive-definiteness. (68 declarations; Horn & Johnson 1985; Benedetto & Fickus 2003)
- *theorem, close match* — Proves topological openness, density, and path-connectivity criteria for Euclidean continuous and Parseval frame manifolds along with disconnectedness counterexamples. (38 declarations; Cahill, Mixon & Strawn 2017; Benedetto & Fickus 2003)

**Sources**: [Waldron 2018](https://doi.org/10.1007/978-0-8176-4815-2), *An Introduction to Finite Tight Frames*; [Horn & Johnson 1985](https://doi.org/10.1017/cbo9780511810817), *Matrix Analysis*; [Benedetto & Fickus 2003](https://doi.org/10.1023/a:1021323312367), *Finite Normalized Tight Frames*; [Cahill, Mixon & Strawn 2017](https://doi.org/10.1137/16m1068773), *Connectivity and Irreducibility of Algebraic Varieties of Finite Unit Norm Tight Frames*


### Extended Test-Space Pairings and Block-Diagonal Frame Operators

`PaperLib.Analysis.ContinuousFrame.Extended` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ContinuousFrame/Extended.lean) · 79 public theorems · 14 definitions · 1,120 lines

Extended test-space pairings and block-diagonal operator factorizations for discrete Hilbert frames on `ℓ²(J; H)` (`lp (fun _ : J ↦ H) 2`) and continuous frames on `L²(Y, ν; H)` (`Lp H 2 ν`) over `𝕜` (`RCLike 𝕜`), without separability or countability hypotheses on the underlying Hilbert space.

**Main declarations**

- Discrete `J`-extended (`InnerProductSpace`): `lpProdEquiv` (`lpProdEquiv_apply_apply`, `lpProdEquiv_symm_apply_apply`), `IsExtendedBesselWithBound`, `IsExtendedHilbertFrame`, `isBesselFamily_iff_isExtendedBesselWithBound`, `isHilbertFrame_iff_isExtendedHilbertFrame`, `isHilbertFrame_tfae_extended`, `IsBesselFamily.extendedAnalysisCLM`, `IsBesselFamily.extendedSynthesisCLM`, `IsBesselFamily.hasSum_extendedSynthesisCLM`, `IsBesselFamily.extendedFrameCLM`, `IsBesselFamily.extendedFrameCLM_eq_ampliation`, `IsHilbertFrame.extendedFrameEquiv`, `IsHilbertFrame.extendedFrameEquiv_symm_eq_ampliation`, `IsHilbertFrame.re_inner_extendedFrameCLM_self_bounds`, `IsHilbertFrame.antilipschitz_extendedAnalysisCLM`, `IsHilbertFrame.isClosed_range_extendedAnalysisCLM`, `IsHilbertFrame.surjective_extendedSynthesisCLM`.
- Continuous `(Y, ν)`-extended (`InnerProductSpace`): `aestronglyMeasurable_inner_lp_prod`, `exists_measurableSet_zero_lt_measure_lt_top`, `IsLpExtendedBesselWithBound`, `IsLpExtendedContinuousFrame`, `isMeasurableContinuousBesselWithBound_iff_isLpExtendedBesselWithBound`, `isMeasurableContinuousFrameWithBounds_iff_isLpExtendedContinuousFrame`, `isMeasurableContinuousFrame_tfae_lpExtended`.
- Continuous `(Y, ν)`-extended dot-API (`PaperLib.InnerProductSpace`): `IsMeasurableContinuousBesselWithBound.isLpExtendedBesselWithBound`, `IsMeasurableContinuousFrameWithBounds.isLpExtendedContinuousFrame`, `IsMeasurableContinuousBesselWithBound.extendedAnalysisCLM`, `IsMeasurableContinuousBesselWithBound.extendedSynthesisCLM` (`inner_extendedSynthesisCLM_left`, `extendedSynthesisCLM_eq_integral`), `IsMeasurableContinuousBesselWithBound.extendedFrameCLM` (`extendedFrameCLM_eq_compLpL`), `IsMeasurableContinuousFrameWithBounds.extendedFrameEquiv` (`extendedFrameEquiv_symm_eq_compLpL`, `re_inner_extendedFrameCLM_self_bounds`, `antilipschitz_extendedAnalysisCLM`, `isClosed_range_extendedAnalysisCLM`, `surjective_extendedSynthesisCLM`).
- Witnesses: `isExtendedHilbertFrame_mercedesBenzFrame_finTwo`, `extendedFrameCLM_mercedesBenzFrame_finTwo_apply`, `isLpExtendedContinuousFrame_continuousParsevalUnit_unitInterval`, `extendedFrameCLM_continuousParsevalUnit_unitInterval`.

**Literature-linked results**

- *theorem, close match* — Proves TFAE characterizations, closed-range bounds, and ampliation factorizations for extended discrete and continuous Hilbert frames. (79 declarations; Fornasier & Rauhut 2005; Duffin & Schaeffer 1952; Gabardo & Han 2003)

**Sources**: [Gröchenig 2001](https://doi.org/10.1007/978-1-4612-0003-1), *Foundations of Time-Frequency Analysis*; [Fornasier & Rauhut 2005](https://doi.org/10.1007/s00041-005-4053-6), *Continuous Frames, Function Spaces, and the Discretization Problem*; [Gabardo & Han 2003](https://doi.org/10.1023/a:1021312429186), *Frames Associated with Measurable Spaces*; [Duffin & Schaeffer 1952](https://doi.org/10.1090/s0002-9947-1952-0047179-6), *A Class of Nonharmonic Fourier Series*


### Continuous Frame Operators, Loewner Bounds, and Spectral Trace Formulas

`PaperLib.Analysis.ContinuousFrame.FrameOperator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ContinuousFrame/FrameOperator.lean) · 68 public theorems · 4 definitions · 1,034 lines

Bounded analysis (`continuousAnalysisCLM`), synthesis (`continuousSynthesisCLM`), and continuous frame operators (`continuousFrameOp`) on `MeasureTheory.Lp 𝕜 2 μ` for continuous Bessel families and continuous frames over `𝕜` (`[RCLike 𝕜]`), finite-dimensional Bochner integral representations, Loewner-order characterizations, invertibility (`continuousFrameEquiv`, `Ring.inverse`) and inverse bounds, counting-measure bridges to `FiniteFrame.frameOp`, and finite-dimensional spectral trace identities and Jensen trace power bounds.

**Public declarations** (extracted from source; the module docstring lists none)

`continuousAnalysisCLM`, `continuousAnalysisCLM_def`, `continuousAnalysisCLM_apply`, `continuousAnalysisCLM_apply_ae`, `norm_continuousAnalysisCLM_apply_sq`, `continuousAnalysisCLM_sub`, `norm_continuousAnalysisCLM_le`, `integrable_inner_mul_inner`, `inner_continuousAnalysisCLM`, `continuousSynthesisCLM`, `continuousSynthesisCLM_def`, `adjoint_continuousSynthesisCLM`, `inner_continuousSynthesisCLM_left`, `inner_continuousSynthesisCLM_left_eq_integral`, `norm_continuousSynthesisCLM_eq`, `norm_continuousSynthesisCLM_le`, `continuousFrameOp`, `continuousFrameOp_def`, `continuousFrameOp_apply`, `inner_continuousFrameOp_left`, `inner_continuousFrameOp_right`, `inner_continuousFrameOp_self`, `re_inner_continuousFrameOp_self`, `norm_continuousFrameOp_eq`, `norm_continuousFrameOp_le`, `isSelfAdjoint_continuousFrameOp`, `adjoint_continuousFrameOp`, `isPositive_continuousFrameOp`, `continuousAnalysisCLM_map_continuousLinearMap`, `continuousSynthesisCLM_map_continuousLinearMap`, `continuousFrameOp_map_continuousLinearMap`, `continuousSynthesisCLM_eq_integral`, `continuousFrameOp_eq_integral`, `isContinuousBesselFamily_count`, `continuousSynthesisCLM_count_apply`, `continuousFrameOp_count_eq_frameOp`, `continuousFrameOp_nonneg`, `continuousFrameOp_le_smul_one_of_isContinuousBesselWith`, `isContinuousBesselWith_iff_le_smul_one`, `isContinuousFrameWith_iff_loewner` …

**Literature-linked results**

- *theorem, close match* — Establishes adjointness, positivity, Loewner bounds, invertibility, and inverse frame bounds for continuous frame operators. (52 declarations; Ali, Antoine & Gazeau 1993; Balázs, Bayer & Rahimi 2012; Christensen 2003)
- *theorem, close match* — Proves trace formulas, Hilbert–Schmidt norm estimates, and power-trace inequalities via functional calculus on continuous frame operators. (16 declarations; Bhatia 1997; Christensen 2003)

**Sources**: [Weidmann 1980](https://doi.org/10.1007/978-1-4612-6027-1), *Linear Operators in Hilbert Spaces*; [Ali, Antoine & Gazeau 1993](https://doi.org/10.1006/aphy.1993.1016), *Continuous Frames in Hilbert Space*; [Balázs, Bayer & Rahimi 2012](https://doi.org/10.1088/1751-8113/45/24/244023), *Multipliers for continuous frames in Hilbert spaces*; [Christensen 2003](https://doi.org/10.1007/978-0-8176-8224-8), *An Introduction to Frames and Riesz Bases*; [Bhatia 1997](https://doi.org/10.1007/978-1-4612-0653-8), *Matrix Analysis*


### Continuous Bessel Families, Continuous Frames, and Frame Operators

`PaperLib.Analysis.ContinuousFrame.Measurable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ContinuousFrame/Measurable.lean) · 115 public theorems · 16 definitions · 1,479 lines

Flags: 1 formalization caveat

Foundations of continuous Bessel families, continuous Hilbert frames, continuous tight frames, and continuous Parseval frames indexed by a measure space `(X, μ)` in an inner product or Hilbert space `H` over `𝕜` (`RCLike 𝕜`), formalized under standard Lean axioms, including Lebesgue-integral and counting-measure characterizations, completeness (density of linear span), `μ`-null-set modification invariance, the continuous analysis, synthesis, and frame operators on `Lp 𝕜 2 μ`, invertibility of the frame operator, five-way frame characterizations, tight/Parseval operator characterizations, and concrete non-vacuity and sharpness witnesses on `EuclideanSpace ℂ (Fin 2)`.

**Main declarations**

- Predicates, bounds & properties (`PaperLib.InnerProductSpace`): `IsMeasurableContinuousBesselWithBound`, `isMeasurableContinuousBesselWithBound_iff`, `IsMeasurableContinuousBessel`, `isMeasurableContinuousBessel_iff`, `isMeasurableContinuousBessel_iff_exists_pos`, `forall_measurable_inner_left_iff_right`, `IsMeasurableContinuousFrameWithBounds`, `isMeasurableContinuousFrameWithBounds_iff`, `IsMeasurableContinuousFrame`, `isMeasurableContinuousFrame_iff`, `IsMeasurableContinuousTightFrameWithBound`, `isMeasurableContinuousTightFrameWithBound_iff`, `IsMeasurableContinuousTightFrame`, `isMeasurableContinuousTightFrame_iff`, `IsMeasurableContinuousParsevalFrame`, `isMeasurableContinuousParsevalFrame_iff`, `IsMeasurableContinuousFrameWithBounds.eq_zero_of_ae_inner_eq_zero`, `IsMeasurableContinuousFrameWithBounds.eq_zero_of_forall_inner_eq_zero`, `IsMeasurableContinuousFrameWithBounds.dense_span`, `IsMeasurableContinuousFrame.dense_span`, `integral_norm_inner_sq_congr_ae`, `IsMeasurableContinuousBesselWithBound.congr_ae`, `isMeasurableContinuousBesselWithBound_congr_ae`, `isMeasurableContinuousBessel_congr_ae`, `IsMeasurableContinuousFrameWithBounds.congr_ae`, `isMeasurableContinuousFrameWithBounds_congr_ae`, `isMeasurableContinuousFrameWithBounds_congr_nullSet`, `isMeasurableContinuousFrame_congr_ae`, `isMeasurableContinuousTightFrameWithBound_congr_ae`, `isMeasurableContinuousTightFrame_congr_ae`, `isMeasurableContinuousParsevalFrame_congr_ae`.
- Integral & counting-measure bridges (`PaperLib.InnerProductSpace`): `isMeasurableContinuousBesselWithBound_iff_lintegral`, `isMeasurableContinuousFrameWithBounds_iff_lintegral`, `isMeasurableContinuousBesselWithBound_count_iff`, `isMeasurableContinuousBessel_count_iff`, `isMeasurableContinuousFrameWithBounds_count_iff`, `isMeasurableContinuousFrame_count_iff`, `isMeasurableContinuousTightFrameWithBound_count_iff`, `isMeasurableContinuousTightFrame_count_iff`, `isMeasurableContinuousParsevalFrame_count_iff`.
- Analysis, synthesis, frame operators & characterizations (`PaperLib.InnerProductSpace`): `IsMeasurableContinuousBesselWithBound.memLp`, `IsMeasurableContinuousBesselWithBound.analysisCLM`, `IsMeasurableContinuousBesselWithBound.coeFn_analysisCLM`, `IsMeasurableContinuousBesselWithBound.norm_analysisCLM_apply_sq`, `IsMeasurableContinuousBesselWithBound.norm_analysisCLM_le`, `IsMeasurableContinuousBesselWithBound.synthesisCLM`, `IsMeasurableContinuousBesselWithBound.inner_synthesisCLM_left`, `IsMeasurableContinuousBesselWithBound.adjoint_synthesisCLM`, `IsMeasurableContinuousBesselWithBound.norm_synthesisCLM_eq`, `IsMeasurableContinuousBesselWithBound.norm_synthesisCLM_le`, `IsMeasurableContinuousBesselWithBound.synthesisCLM_eq_integral`, `IsMeasurableContinuousBesselWithBound.frameCLM`, `IsMeasurableContinuousBesselWithBound.inner_frameCLM_left`, `IsMeasurableContinuousBesselWithBound.inner_frameCLM_self`, `IsMeasurableContinuousBesselWithBound.re_inner_frameCLM_self`, `IsMeasurableContinuousBesselWithBound.isSelfAdjoint_frameCLM`, `IsMeasurableContinuousBesselWithBound.isPositive_frameCLM`, `IsMeasurableContinuousBesselWithBound.norm_frameCLM_le`, `IsMeasurableContinuousBesselWithBound.frameCLM_eq_integral`, `IsMeasurableContinuousFrameWithBounds.frameEquiv`, `IsMeasurableContinuousFrameWithBounds.coe_frameEquiv`, `IsMeasurableContinuousFrameWithBounds.isSelfAdjoint_frameEquiv_symm`, `IsMeasurableContinuousFrameWithBounds.isPositive_frameEquiv_symm`, `IsMeasurableContinuousFrameWithBounds.norm_frameEquiv_symm_le`, `IsMeasurableContinuousFrameWithBounds.re_inner_frameEquiv_symm_bounds`, `IsMeasurableContinuousFrameWithBounds.re_inner_frameCLM_self_bounds`, `IsMeasurableContinuousFrameWithBounds.isPositive_frameCLM_sub_smul`, `IsMeasurableContinuousFrameWithBounds.isPositive_smul_sub_frameCLM`, `IsMeasurableContinuousFrameWithBounds.lower_mul_norm_le_norm_frameCLM_apply`, `IsMeasurableContinuousFrameWithBounds.antilipschitz_analysisCLM`, `IsMeasurableContinuousFrameWithBounds.sqrt_lower_mul_norm_le_norm_analysisCLM_apply`, `IsMeasurableContinuousFrameWithBounds.injective_analysisCLM`, `IsMeasurableContinuousFrameWithBounds.isClosed_range_analysisCLM`, `IsMeasurableContinuousFrameWithBounds.synthesisCLM_comp_analysisCLM_comp_frameEquiv_symm`, `IsMeasurableContinuousFrameWithBounds.surjective_synthesisCLM`, `IsMeasurableContinuousBesselWithBound.isMeasurableContinuousFrame_tfae`, `IsMeasurableContinuousBesselWithBound.isTightFrameWithBound_iff_frameCLM_eq_smul`, `IsMeasurableContinuousBesselWithBound.isTightFrame_iff_exists_frameCLM_eq_smul`, `IsMeasurableContinuousBesselWithBound.isParsevalFrame_iff_frameCLM_eq_id`, `IsMeasurableContinuousBesselWithBound.isParsevalFrame_iff_isometry_analysisCLM`, `norm_analysisCLM_of_isMeasurableContinuousParsevalFrame`, `frameCLM_eq_id_of_isMeasurableContinuousParsevalFrame`.
- Concrete witnesses (`PaperLib.InnerProductSpace.Examples`): `continuousParsevalUnit`, `isMeasurableContinuousParsevalFrame_continuousParsevalUnit`, `rankOneUnit`, `isMeasurableContinuousBesselWithBound_rankOneUnit`, `not_isMeasurableContinuousFrame_rankOneUnit`, `invSqrtUnit`, `not_isMeasurableContinuousBessel_invSqrtUnit`, `isMeasurableContinuousTightFrameWithBound_mercedesBenz_count`, `not_isMeasurableContinuousBessel_constNat_count`.

**Literature-linked results**

- *theorem, close match* — Proves boundedness, self-adjointness, invertibility, and countable specialization criteria for measurable continuous frames and concrete test families. (115 declarations; Gabardo & Han 2003; Daubechies, Grossmann & Meyer 1986; Duffin & Schaeffer 1952)

**Sources**: [Ali, Antoine & Gazeau 2013](https://doi.org/10.1007/978-1-4614-8535-3), *Coherent States, Wavelets, and Their Generalizations*; [Gabardo & Han 2003](https://doi.org/10.1023/a:1021312429186), *Frames Associated with Measurable Spaces*; [Ali, Antoine & Gazeau 1993](https://doi.org/10.1006/aphy.1993.1016), *Continuous Frames in Hilbert Space*; [Duffin & Schaeffer 1952](https://doi.org/10.1090/s0002-9947-1952-0047179-6), *A Class of Nonharmonic Fourier Series*; [Daubechies, Grossmann & Meyer 1986](https://doi.org/10.1063/1.527388), *Painless nonorthogonal expansions*


### Continuous Bessel Families and Continuous Frames

`PaperLib.Analysis.ContinuousFrame.Normalized` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ContinuousFrame/Normalized.lean) · 164 public theorems · 12 definitions · 1,458 lines

Domain-agnostic foundations for continuous Bessel families and continuous frames over `𝕜` (`[RCLike 𝕜]`) indexed by a measure space `(Ω, μ)` (Ali--Antoine--Gazeau, Kaiser), together with extended Lebesgue-integral and `L²(Ω, μ)` characterizations, scaling and equivalence transport, finite-dimensional strong measurability, squared-norm integrability, finiteness of measure for normalized families, synthesis Bochner integrability, discrete counting-measure bridges to `FiniteFrame`, and explicit separation witnesses on `([0, 2π], volume)` in `ℝ²`.

**Main declarations**

- Core predicates (`InnerProductSpace`): `IsContinuousBesselWith`, `IsContinuousBesselFamily`, `IsContinuousFrameWith`, `IsWeaklyMeasurableContinuousFrame`, `IsTightContinuousFrameWith`, `IsWeaklyMeasurableTightContinuousFrame`, `IsWeaklyMeasurableParsevalContinuousFrame`, `IsNormalizedFamily`.
- Characterizations & symmetries (`InnerProductSpace`): `isContinuousBesselWith_iff_lintegral`, `isContinuousBesselWith_iff_memLp`, `isContinuousFrameWith_iff_lintegral`, `isContinuousFrameWith_iff_memLp`, `isTightContinuousFrameWith_iff_eq`, `isWeaklyMeasurableParsevalContinuousFrame_iff_eq`, `isContinuousFrameWith_smul_iff`, `isContinuousFrameWith_map_linearIsometryEquiv_iff`, `isContinuousFrameWith_comp_measurePreserving_iff`.
- Finite-dimensional measurability, norm integrability & synthesis (`InnerProductSpace`): `stronglyMeasurable_of_measurable_inner`, `aestronglyMeasurable_of_measurable_inner`, `measurable_of_measurable_inner`, `IsContinuousBesselWith.integrable_norm_sq`, `IsContinuousBesselWith.integral_norm_sq_le`, `IsContinuousBesselWith.isFiniteMeasure`, `IsContinuousBesselWith.measure_univ_lt_top`, `IsContinuousBesselWith.measureReal_univ_le`, `IsContinuousBesselWith.measure_univ_le`, `IsNormalizedFamily.finrank_pos`, `IsWeaklyMeasurableContinuousFrame.measure_ne_zero`, `IsWeaklyMeasurableContinuousFrame.measureReal_univ_pos`, `IsContinuousBesselFamily.integrable_smul`, `IsContinuousBesselFamily.integrable_inner_smul`.
- Counting-measure bridges (`InnerProductSpace`): `isContinuousBesselWith_count_iff`, `isContinuousFrameWith_count_iff_hasBounds`, `isWeaklyMeasurableContinuousFrame_count_iff_isFrame`, `isTightContinuousFrameWith_count_iff_isTight`, `isWeaklyMeasurableParsevalContinuousFrame_count_iff_isParseval`.
- Explicit continuous-measure witnesses (`InnerProductSpace`): `circleContinuousFrame`, `parsevalCircleContinuousFrame`, `ellipticContinuousFrame`, `rankOneContinuousBessel`.

**Literature-linked results**

- *theorem, close match* — Proves measure finiteness, measure-preserving invariance, Pettis-type strong measurability, and measurable equivalence theorems for continuous frames. (164 declarations; Ali, Antoine & Gazeau 1993; Gabardo & Han 2003; Benedetto & Fickus 2003)

**Sources**: [Kaiser 2010](https://doi.org/10.1007/978-0-8176-8111-1), *A Friendly Guide to Wavelets*; [Ali, Antoine & Gazeau 1993](https://doi.org/10.1006/aphy.1993.1016), *Continuous Frames in Hilbert Space*; [Gabardo & Han 2003](https://doi.org/10.1023/a:1021312429186), *Frames Associated with Measurable Spaces*; [Benedetto & Fickus 2003](https://doi.org/10.1023/a:1021323312367), *Finite Normalized Tight Frames*


### Continuous Generalized Frame Operators and Canonical Duals

`PaperLib.Analysis.ContinuousFrame.Operators` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ContinuousFrame/Operators.lean) · 54 public theorems · 7 definitions · 788 lines

Flags: 2 formalization caveats

Operator theory for continuous $g$-Bessel families and continuous $g$-frames on Hilbert spaces over an `RCLike` scalar field `𝕜`: the continuous $g$-analysis operator `contGAnalysisCLM`, the continuous $g$-synthesis operator `contGSynthesisCLM` (with weak-integral evaluation and Bochner integral agreement), the continuous $g$-frame operator `contGFrameCLM`, the mixed continuous $g$-frame operator `contGMixedFrameCLM` and its measurable-subset restriction `contGMixedFrameOnCLM`, Loewner-order bounds, frame-operator invertibility, and canonical dual continuous $g$-frame reconstruction.

**Main declarations**

- Analysis & synthesis operators (`InnerProductSpace`): `contGAnalysisCLM`, `contGAnalysisCLM_apply`, `contGAnalysisCLM_of_not`, `norm_contGAnalysisCLM_apply_sq`, `IsContinuousGBesselWithBound.opNorm_contGAnalysisCLM_le`, `contGSynthesisCLM`, `contGSynthesisCLM_def`, `adjoint_contGSynthesisCLM`, `inner_contGSynthesisCLM_left`, `inner_contGSynthesisCLM_right`, `inner_contGSynthesisCLM_mk`, `inner_contGSynthesisCLM_mk_left`, `contGSynthesisCLM_mk_eq_integral`, `IsContinuousGBesselWithBound.opNorm_contGSynthesisCLM_le`, `contGAnalysisCLM_comp_right`, `contGSynthesisCLM_comp_adjoint`.
- Frame, mixed frame, and restricted mixed frame operators (`InnerProductSpace`): `contGFrameCLM`, `contGFrameCLM_def`, `contGFrameCLM_apply`, `inner_contGFrameCLM_left`, `re_inner_contGFrameCLM_self`, `isSelfAdjoint_contGFrameCLM`, `isPositive_contGFrameCLM`, `IsContinuousGBesselWithBound.opNorm_contGFrameCLM_le`, `contGMixedFrameCLM`, `contGMixedFrameCLM_def`, `contGMixedFrameCLM_apply`, `adjoint_contGMixedFrameCLM`, `contGMixedFrameCLM_self`, `inner_contGMixedFrameCLM_left`, `contGMixedFrameCLM_eq_integral`, `opNorm_contGMixedFrameCLM_le`, `comp_contGMixedFrameCLM`, `contGMixedFrameOnCLM`, `contGMixedFrameOnCLM_def`, `adjoint_contGMixedFrameOnCLM`, `inner_contGMixedFrameOnCLM`, `opNorm_contGMixedFrameOnCLM_le`, `re_inner_contGMixedFrameOnCLM_self`.
- Invertibility & canonical dual continuous $g$-frame (`InnerProductSpace`): `IsContinuousGFrameWithBounds.smul_id_le_contGFrameCLM`, `IsContinuousGFrameWithBounds.contGFrameCLM_le_smul_id`, `IsContinuousGFrameWithBounds.mul_norm_le_norm_contGFrameCLM`, `isContinuousGFrame_iff_isUnit_contGFrameCLM`, `contGFrameEquiv`, `contGFrameEquiv_apply`, `contGFrameEquiv_symm_apply`, `contGFrameCLM_comp_ringInverse`, `ringInverse_comp_contGFrameCLM`, `IsContinuousGFrameWithBounds.opNorm_ringInverse_contGFrameCLM_le`, `canonicalDualContinuousGFrame`, `IsContinuousGFrameWithBounds.canonicalDualContinuousGFrame`, `contGMixedFrameCLM_canonicalDual_right`, `contGMixedFrameCLM_canonicalDual_left`.

**Literature-linked results**

- *theorem, close match* — Proves operator norm estimates, adjoint duality, Loewner invertibility characterizations, and canonical dual reconstruction for continuous g-frames. (54 declarations; Zhu 2008; Khosravi & Khosravi 2008; Balázs, Bayer & Rahimi 2012)

**Sources**: [Conway 2007](https://doi.org/10.1007/978-1-4757-4383-8), *A Course in Functional Analysis*; [Zhu 2008](https://doi.org/10.1007/s10114-008-6627-0), *Characterizations of g-frames and g-Riesz bases in Hilbert spaces*; [Khosravi & Khosravi 2008](https://doi.org/10.1142/s0219691308002458), *Fusion Frames and g-Frames in Hilbert C*-Modules*; [Xiao & Zeng 2009](https://doi.org/10.1016/j.jmaa.2009.08.043), *Some properties of g-frames in Hilbert C*-modules*; [Balázs, Bayer & Rahimi 2012](https://doi.org/10.1088/1751-8113/45/24/244023), *Multipliers for continuous frames in Hilbert spaces*


### Optimal Bounds, Dense Bessel Extensions, and Canonical Duals for Continuous Frames

`PaperLib.Analysis.ContinuousFrame.OptimalBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ContinuousFrame/OptimalBounds.lean) · 34 public theorems · 1 definitions · 746 lines

Extends `PaperLib.Analysis.ContinuousFrame.Defs` and `PaperLib.Analysis.ContinuousFrame.Measurable` with structural bridges between weak-measurability and abstract continuous frame predicates, Fatou dense-subset Bessel extension, bound-independence of `analysisCLM`/`frameCLM`/`frameEquiv`, optimal upper and lower operator-norm formulas, bounded invertibility characterizations, and the scalar canonical dual continuous frame over an arbitrary measure space `(X, μ)` in a Hilbert space `H` over `𝕜` (`[RCLike 𝕜]`).

**Main declarations**

- **Bridges and Fatou dense-subset extension** (`PaperLib.InnerProductSpace`, `InnerProductSpace`): `IsMeasurableContinuousBesselWithBound.isContinuousBesselWithBound`, `isMeasurableContinuousBesselWithBound_iff_isContinuousBesselWithBound`, `IsMeasurableContinuousBessel.isContinuousBessel`, `IsMeasurableContinuousFrameWithBounds.isContinuousFrameWithBounds`, `isMeasurableContinuousFrameWithBounds_iff_isContinuousFrameWithBounds`, `IsMeasurableContinuousFrame.isContinuousFrame`, `isMeasurableContinuousFrame_iff_isContinuousFrame`, `isMeasurableContinuousFrame_iff_exists_bessel_and_lower`, `isMeasurableContinuousBesselWithBound_of_dense`, `isMeasurableContinuousBesselWithBound_of_dense_ofReal`, `isMeasurableContinuousBesselWithBound_of_dense_integral`.
- **Bound-independence, optimal norms, and invertibility** (`InnerProductSpace`, `PaperLib.InnerProductSpace`): `analysisCLM_eq_of_isMeasurableContinuousBesselWithBound`, `frameCLM_eq_of_isMeasurableContinuousBesselWithBound`, `frameEquiv_eq_of_isMeasurableContinuousFrameWithBounds`, `IsMeasurableContinuousBesselWithBound.opNorm_frameCLM_eq_sq`, `IsMeasurableContinuousBesselWithBound.besselWithBound_opNorm_analysisCLM_sq`, `IsMeasurableContinuousBesselWithBound.besselWithBound_opNorm_frameCLM`, `IsMeasurableContinuousBesselWithBound.norm_frameCLM_le_of_bessel`, `IsMeasurableContinuousBesselWithBound.opNorm_frameCLM`, `IsMeasurableContinuousBesselWithBound.opNorm_analysisCLM_sq`, `IsMeasurableContinuousBesselWithBound.isUnit_frameCLM_iff_exists_pos`, `IsMeasurableContinuousBesselWithBound.isUnit_frameCLM_iff`, `IsMeasurableContinuousFrameWithBounds.frameWithBounds_optimal`, `IsMeasurableContinuousFrameWithBounds.opNorm_frameEquiv_symm`.
- **Canonical dual continuous frame and resolution of identity** (`PaperLib.InnerProductSpace`): `IsMeasurableContinuousFrameWithBounds.canonicalDual`, `IsMeasurableContinuousFrameWithBounds.canonicalDual_def`, `IsMeasurableContinuousFrameWithBounds.canonicalDual_apply`, `IsMeasurableContinuousFrameWithBounds.inner_eq_integral_canonicalDual`, `IsMeasurableContinuousFrameWithBounds.frameWithBounds_canonicalDual`, `IsMeasurableContinuousFrameWithBounds.frame_canonicalDual`.
- **Concrete non-vacuity and sharpness lemmas** (`InnerProductSpace`): `isUnit_frameCLM_continuousParsevalUnit`, `opNorm_frameCLM_continuousParsevalUnit`, `not_isUnit_frameCLM_rankOneUnit`, `opNorm_frameCLM_mercedesBenz_count`, `opNorm_frameEquiv_symm_anisotropic_two`.
- Following S. T. Ali, J.-P. Antoine, and J.-P. Gazeau, *Coherent States, Wavelets and Their Generalizations* (Springer, 2000), Chapter 5, and H. Führ, *Abstract Harmonic Analysis of Continuous Wavelet Transforms* (Springer LNM 1863, 2005), Section 2.2:
- `\label{cf-optimal:bridges-dense}`: in `PaperLib.InnerProductSpace`: `IsMeasurableContinuousBesselWithBound.isContinuousBesselWithBound`, `IsMeasurableContinuousBessel.isContinuousBessel`, `IsMeasurableContinuousFrameWithBounds.isContinuousFrameWithBounds`, `IsMeasurableContinuousFrame.isContinuousFrame`; in `InnerProductSpace`: `isMeasurableContinuousBesselWithBound_iff_isContinuousBesselWithBound`, `isMeasurableContinuousFrameWithBounds_iff_isContinuousFrameWithBounds`, `isMeasurableContinuousFrame_iff_isContinuousFrame`, `isMeasurableContinuousFrame_iff_exists_bessel_and_lower`, `isMeasurableContinuousBesselWithBound_of_dense`, `isMeasurableContinuousBesselWithBound_of_dense_ofReal`, `isMeasurableContinuousBesselWithBound_of_dense_integral`.
- `\label{cf-optimal:optimal-bounds}`: in `InnerProductSpace`: `analysisCLM_eq_of_isMeasurableContinuousBesselWithBound`, `frameCLM_eq_of_isMeasurableContinuousBesselWithBound`, `frameEquiv_eq_of_isMeasurableContinuousFrameWithBounds`; in `PaperLib.InnerProductSpace`: `IsMeasurableContinuousBesselWithBound.opNorm_frameCLM_eq_sq`, `IsMeasurableContinuousBesselWithBound.besselWithBound_opNorm_analysisCLM_sq`, `IsMeasurableContinuousBesselWithBound.besselWithBound_opNorm_frameCLM`, `IsMeasurableContinuousBesselWithBound.norm_frameCLM_le_of_bessel`, `IsMeasurableContinuousBesselWithBound.opNorm_frameCLM`, `IsMeasurableContinuousBesselWithBound.opNorm_analysisCLM_sq`, `IsMeasurableContinuousBesselWithBound.isUnit_frameCLM_iff_exists_pos`, `IsMeasurableContinuousBesselWithBound.isUnit_frameCLM_iff`, `IsMeasurableContinuousFrameWithBounds.frameWithBounds_optimal`, `IsMeasurableContinuousFrameWithBounds.opNorm_frameEquiv_symm`.
- `\label{cf-optimal:canonical-dual}` (`PaperLib.InnerProductSpace`): `IsMeasurableContinuousFrameWithBounds.canonicalDual`, `IsMeasurableContinuousFrameWithBounds.canonicalDual_def`, `IsMeasurableContinuousFrameWithBounds.canonicalDual_apply`, `IsMeasurableContinuousFrameWithBounds.inner_eq_integral_canonicalDual`, `IsMeasurableContinuousFrameWithBounds.frameWithBounds_canonicalDual`, `IsMeasurableContinuousFrameWithBounds.frame_canonicalDual`.
- `\label{cf-optimal:witnesses}` (`InnerProductSpace`): `isUnit_frameCLM_continuousParsevalUnit`, `opNorm_frameCLM_continuousParsevalUnit`, `not_isUnit_frameCLM_rankOneUnit`, `opNorm_frameCLM_mercedesBenz_count`, `opNorm_frameEquiv_symm_anisotropic_two`.

**Literature-linked results**

- *theorem, close match* — Proves dense-subspace Bessel extension, exact operator norm characterizations of optimal continuous frame bounds, and canonical dual identities. (34 declarations; Christensen 2003; Fornasier & Rauhut 2005; Gabardo & Han 2003)

**Sources**: [Christensen 2016](https://doi.org/10.1007/978-3-319-25613-9), *An Introduction to Frames and Riesz Bases*; [Christensen 2003](https://doi.org/10.1007/978-0-8176-8224-8), *An Introduction to Frames and Riesz Bases*; [Gabardo & Han 2003](https://doi.org/10.1023/a:1021312429186), *Frames Associated with Measurable Spaces*; [Fornasier & Rauhut 2005](https://doi.org/10.1007/s00041-005-4053-6), *Continuous Frames, Function Spaces, and the Discretization Problem*


### Hilbert Tensor Powers and Symmetric Tensor Subspaces for Continuous Frames

`PaperLib.Analysis.ContinuousFrame.SymmetricTensor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ContinuousFrame/SymmetricTensor.lean) · 71 public theorems · 19 definitions · 985 lines

This module constructs the canonical `InnerProductSpace 𝕜` infrastructure on finite-fold tensor powers and permutation-invariant symmetric tensors over an `RCLike` scalar field `𝕜` (`ℝ` or `ℂ`), establishes exact dimension formulas, and proves measurability and Bessel integrability lifting for pure symmetric tensor powers:

1. **Iterated Hilbert tensor powers (`TensorPower.IteratedHilbertTensor`)**: recursive binary Hilbert tensor products (`0 ↦ EuclideanSpace 𝕜 PUnit` and `m + 1 ↦ H ⊗[𝕜] IteratedHilbertTensor 𝕜 m H`) carrying diamond-free `NormedAddCommGroup`, `InnerProductSpace 𝕜`, and (when `[FiniteDimensional 𝕜 H]`) `FiniteDimensional 𝕜` and `CompleteSpace` instances, together with the canonical linear equivalence `TensorPower.iteratedHilbertTensorEquivPiTensor : IteratedHilbertTensor 𝕜 m H ≃ₗ[𝕜] ⨂[𝕜]^m H`.
2. **Wrapped Hilbert tensor powers and symmetric Hilbert subspace**: transfers the inner product and norm cleanly onto the wrapper `TensorPower.HilbertTensorPower 𝕜 H m` of `⨂[𝕜]^m H` (leaving `PiTensorProduct` free of orphan instances), defines the permutation-invariant submodule `TensorPower.symmetricHilbertSubmodule 𝕜 H m` and subtype `TensorPower.SymmetricHilbertTensor 𝕜 H m`, and provides canonical `𝕜`-linear equivalences to `TensorPower.symmetricTensors 𝕜 H m` and `Sym[𝕜]^m H`.
3. **Exact dimension formulas**: proves `Module.finrank K (Sym[K]^m V) = (Module.finrank K V + m - 1).choose m` over any field `K`, `Module.finrank K (TensorPower.symmetricTensors K V m) = (Module.finrank K V + m - 1).choose m` in characteristic zero, and `Module.finrank 𝕜 (TensorPower.SymmetricHilbertTensor 𝕜 H m) = (Module.finrank 𝕜 H + m - 1).choose m`.
4. **Pure symmetric power map, spanning, measurability, and Bessel lifting**: defines `TensorPower.pureSymHilbertTensor 𝕜 m v`, proves inner product (`⟪u, v⟫_𝕜 ^ m`), norm (`‖v‖ ^ m`), homogeneity (`c ^ m • ...`), and pure-power spanning, lifts weak measurability of `α ↦ ⟪τ α, h⟫_𝕜` to every `W : SymmetricHilbertTensor 𝕜 H m`, and proves Bessel integrability and the Cauchy--Schwarz integral bound for `∫ α, ‖⟪pureSymHilbertTensor 𝕜 m (τ α), W⟫_𝕜‖ ^ 2 ∂μ`.
5. **Concrete witnesses**: verifies the dimension `3` and explicit inner products on `EuclideanSpace ℝ (Fin 2)` and `EuclideanSpace ℂ (Fin 2)` at degree `m = 2`, together with zero-dimensional edge cases.

**Main declarations**

- `TensorPower.IteratedHilbertTensor`, `TensorPower.iteratedHilbertTensorEquivPiTensor`
- `TensorPower.HilbertTensorPower`, `TensorPower.symmetricHilbertSubmodule`, `TensorPower.SymmetricHilbertTensor`, `TensorPower.symmetricHilbertTensorEquivSymmetricTensors`, `TensorPower.symmetricHilbertTensorEquivSymmetricPower`
- `SymmetricPower.finrank_eq_choose`, `TensorPower.finrank_symmetricTensors`, `TensorPower.finrank_symmetricHilbertTensor`
- `TensorPower.pureSymHilbertTensor`, `TensorPower.inner_pureSymHilbertTensor`, `TensorPower.norm_pureSymHilbertTensor`, `TensorPower.norm_inner_pureSymHilbertTensor`, `TensorPower.pureSymHilbertTensor_smul`, `TensorPower.span_range_pureSymHilbertTensor_eq_top`
- `TensorPower.measurable_inner_pureSymHilbertTensor_right`, `TensorPower.measurable_inner_pureSymHilbertTensor_left`, `TensorPower.integrable_norm_inner_pureSymHilbertTensor_sq`, `TensorPower.integral_norm_inner_pureSymHilbertTensor_sq_le`

**Literature-linked results**

- *theorem, close match* — Proves isometric embeddings, multichoose dimension formulas, spanning density, and inner-product measurability on symmetric Hilbert tensor powers. (71 declarations; Bhatia 1997; Waldron 2018; Renes, Blume-Kohout, Scott & Caves 2004)

**Sources**: [Weidmann 1980](https://doi.org/10.1007/978-1-4612-6027-1), *Linear Operators in Hilbert Spaces*; [Bhatia 1997](https://doi.org/10.1007/978-1-4612-0653-8), *Matrix Analysis*; [Waldron 2018](https://doi.org/10.1007/978-0-8176-4815-2), *An Introduction to Finite Tight Frames*; [Renes, Blume-Kohout, Scott & Caves 2004](https://doi.org/10.1063/1.1737053), *Symmetric informationally complete quantum measurements*


